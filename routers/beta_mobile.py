"""Normal mobile contracts composed over reviewed engines, opt-in staging only."""
import copy as _copy
import os as _os
import threading as _threading
import time as _time
from contextlib import asynccontextmanager
from typing import Annotated

from fastapi import APIRouter, Body, Depends, HTTPException, Request
from pydantic import ConfigDict, ValidationError
from sqlalchemy.orm import Session
from starlette.concurrency import run_in_threadpool as _thread

from services import beta_curriculum as beta
from services.auth_deps import get_authenticated_user_id, verify_user_access
from services.db import get_db
from services.lab_policy import withholding
from services.mobile_publication import mobile_publication
from services.models import User, UserStudyPreferences
from routers import skills, physics_preview, chemistry_preview, world_history_preview, uzbekistan_history_preview



from services.study_help import HelpRequest
from services.subject_tutor import ChatRequest
from services.certificate_tutor import ExplainRequest as CertificateExplain
from services.certificate_essay import EssayRequest as CertificateEssay
from services.ai_answer_reports import AnswerReport, reportable, save as save_answer_report

UID = Annotated[int, Depends(get_authenticated_user_id)]
OWNER = Annotated[int, Depends(verify_user_access)]
bio_scope = asynccontextmanager(mobile_publication)
# Provider budget is 34 s for Gemini (two tries); the app waits 60 s.
EXPLANATION_RESPONSE_DEADLINE_SECONDS = 37
# Certificate solving thinks longer (provider deadline 55 s); answers are cached.
CERTIFICATE_RESPONSE_DEADLINE_SECONDS = 58

# The subject catalogue and grade lists are the same for every learner and
# change only when content is imported, yet each request recomputed them with
# dozens of cross-region database queries (~2.5 s). CATALOG_CACHE_SECONDS
# (unset = off, e.g. in tests) keeps a per-process copy for that long.
_catalog_cache = {}
_catalog_lock = _threading.Lock()


def _catalog_ttl():
    try:
        return max(0, int(_os.getenv('CATALOG_CACHE_SECONDS', '0')))
    except ValueError:
        return 0


def _cache_get(key):
    if not _catalog_ttl():
        return None
    with _catalog_lock:
        hit = _catalog_cache.get(key)
        if hit and hit[0] > _time.monotonic():
            return _copy.deepcopy(hit[1])
    return None


def _cache_put(key, value):
    ttl = _catalog_ttl()
    if ttl:
        with _catalog_lock:
            _catalog_cache[key] = (_time.monotonic() + ttl, _copy.deepcopy(value))
    return value
SCHEMAS = dict(fizika=physics_preview, kimyo=chemistry_preview, jahon_tarixi=world_history_preview, ozbekiston_tarixi=uzbekistan_history_preview)
# Matematika answers are a choice_id or a typed value: the same request shapes.
SCHEMAS['matematika'] = physics_preview
SCHEMAS['geografiya'] = physics_preview
SCHEMAS['ona_tili'] = physics_preview

def beta_db(db: Session = Depends(get_db)):
    beta.gate(db)
    return db


class Preferences(skills.StudyPreferencesRequest):
    model_config = ConfigDict(extra='forbid')


def validated(slug, operation, data):
    if slug not in SCHEMAS:
        raise HTTPException(404, 'subject_not_available')
    model = getattr(SCHEMAS[slug], operation)
    try:
        return model.model_validate(data)
    except ValidationError:
        raise HTTPException(422, 'invalid_assessment_request') from None


async def _is_guest(db, uid):
    from services import guest_accounts
    return guest_accounts.enabled() and await _thread(guest_accounts.is_guest, db, uid)


async def _require_signed_in(db, uid):
    """Guests learn freely, but the AI tutor chat needs a Google account."""
    if await _is_guest(db, uid):
        raise HTTPException(403, 'login_required_for_ai')


def completion_presentation(db, result):
    from services.models import StudySession
    from services.study import aware
    row = db.get(StudySession, result['attempt_id'])
    pct = result['score_pct']
    return dict(result, stars=3 if pct >= 90 else 2 if pct >= 80 else 1 if pct >= 60 else 0,
                elapsed_seconds=max(0, int((aware(row.completed_at)-aware(row.started_at)).total_seconds())))


def create_router(prefix, db_dependency):
    # The published app withholds laboratory work in every subject.
    router = APIRouter(prefix=prefix, dependencies=[
        Depends(db_dependency), Depends(withholding(db_dependency))])
    DB = Annotated[Session, Depends(db_dependency)]

    def accepts_any_gemini(request):
        # App 1.0.3 validates one exact model name; 1.0.4+ declares it can
        # take any Gemini model so a busy model is not a dead end.
        return (request.headers.get('x-ilm-ai-models') if request else None) == 'gemini-any'

    @router.get('/ai-status')
    def ai_status():
        # Secret-free: whether the configured AI key still works (cached 10 min).
        from services.study_help import ai_key_status
        return ai_key_status()

    @router.post('/ai-answer-report')
    def report_ai_answer(data: AnswerReport, db: DB, uid: UID):
        return save_answer_report(db, uid, data)

    @router.post('/subject-chat')
    async def subject_chat(data: ChatRequest, request: Request, db: DB, uid: UID):
        from services import subject_tutor as tutor, study_help as help_service
        from services.reliability import release_read_transaction
        import anyio
        from functools import partial
        from starlette.concurrency import run_in_threadpool
        help_service.throttle(uid)
        await _require_signed_in(db, uid)
        report_capability = request.headers.get('x-ilm-ai-report') if request else None
        row, cached = tutor.begin(uid, data)
        if cached is not None:
            return reportable(cached, uid, report_capability)
        try:
            if data.subject == 'biologiya':
                async with bio_scope(request, db):
                    context = await run_in_threadpool(tutor.retrieve, db, uid, data, row)
            else:
                context = await run_in_threadpool(tutor.retrieve, db, uid, data, row)
            context['any_gemini_model'] = accepts_any_gemini(request)
            await run_in_threadpool(release_read_transaction, db)
        except BaseException:
            # Retrieval still owns this turn until it hands off to respond().
            # Client cancellation must also release it so the same message can retry.
            tutor.release(row)
            raise
        # The worker releases its conversation lock even if the client times
        # out. A retry with the same request ID can retrieve its completed turn.
        try:
            with anyio.fail_after(EXPLANATION_RESPONSE_DEADLINE_SECONDS):
                reply = await anyio.to_thread.run_sync(
                    partial(tutor.respond, row, data, context), abandon_on_cancel=True)
            return reportable(reply, uid, report_capability)
        except TimeoutError:
            raise HTTPException(503, 'tutor_timeout') from None

    async def certificate_reply(context, request, db, uid):
        from services import certificate_tutor, study_help as help_service
        import anyio
        from functools import partial
        await _thread(help_service.attach_provider_eligibility, db, uid, context)
        context['any_gemini_model'] = accepts_any_gemini(request)
        # Return the pooled connection before a slow (up to 58 s) Gemini call,
        # as study-help and subject-chat do; otherwise 5 waits drain the pool.
        from services.reliability import release_read_transaction
        await _thread(release_read_transaction, db)
        try:
            with anyio.fail_after(CERTIFICATE_RESPONSE_DEADLINE_SECONDS):
                reply = await anyio.to_thread.run_sync(
                    partial(certificate_tutor.explain, context, help_service._provider),
                    abandon_on_cancel=True)
        except TimeoutError:
            raise HTTPException(503, 'tutor_timeout') from None
        return reportable(reply, uid, request.headers.get('x-ilm-ai-report'))

    @router.post('/certificate-explain')
    async def certificate_explain(data: CertificateExplain, request: Request, db: DB, uid: UID):
        """Ilmo solves one Milliy sertifikat question; signed-in learners only."""
        from services import certificate_tutor, study_help as help_service
        help_service.throttle(uid)
        await _require_signed_in(db, uid)
        return await certificate_reply(certificate_tutor.context_for(data), request, db, uid)

    @router.post('/certificate-essay')
    async def certificate_essay(data: CertificateEssay, request: Request, db: DB, uid: UID):
        """Ilmo marks the essay of an Ona tili mock; signed-in learners only."""
        from services import certificate_essay as essay, study_help as help_service
        help_service.throttle(uid)
        await _require_signed_in(db, uid)
        context = essay.context_for(data)
        return essay.without_ai(data) or await certificate_reply(context, request, db, uid)

    @router.post('/study-help')
    async def study_help(data: HelpRequest, request: Request, db: DB, uid: UID):
        from services import study_help as help_service
        from starlette.concurrency import run_in_threadpool
        help_service.throttle(uid)
        # Guests still get the reviewed textbook explanation, never AI generation.
        guest = await _is_guest(db, uid)
        # Database work is synchronous: keep it off the event loop (see _thread).
        if data.subject == 'biologiya':
            async with bio_scope(request, db):
                context = await _thread(help_service.evidence_context, db, uid, data)
        else:
            context = await _thread(help_service.evidence_context, db, uid, data)
        await _thread(help_service.attach_provider_eligibility, db, uid, context)
        context['any_gemini_model'] = accepts_any_gemini(request)
        # All DB ownership/source checks finish before optional external inference.
        # Return the read-only connection before a slow provider can hold the pool.
        from services.reliability import release_read_transaction
        await _thread(release_read_transaction, db)
        allow_generation = not guest and help_service.supports_generation(request.headers.get('x-ilm-study-help'))
        if allow_generation:
            # Socket timeouts do not bound every resolver/driver stall. Stop
            # waiting for optional inference, without cancelling grading or
            # using the released DB session in the abandoned worker. The
            # provider's two slots remain held until its real work finishes.
            import anyio
            from functools import partial
            try:
                with anyio.fail_after(EXPLANATION_RESPONSE_DEADLINE_SECONDS):
                    reply = await anyio.to_thread.run_sync(
                        partial(help_service.respond, context, data, True, uid),
                        abandon_on_cancel=True)
                return reportable(reply, uid, request.headers.get('x-ilm-ai-report'))
            except TimeoutError:
                return help_service.reviewed_fallback(context, data)
        return await run_in_threadpool(help_service.respond, context, data, False, uid)


    @router.get('/skills/subjects')
    async def subjects(request: Request, db: DB, grade: int | None = None):
        if grade is not None and grade not in range(5,12):
            raise HTTPException(422, 'grade_out_of_range')
        key = (prefix, 'grade-rows')
        grade_rows = _cache_get(key)
        if grade_rows is None:
            async with bio_scope(request, db):
                bio_grades = (await _thread(skills.list_curriculum_grades, 'biologiya', db))['grades']
            grade_rows = _cache_put(key, await _thread(lambda: {
                slug: bio_grades if slug == 'biologiya' else beta.grades(db, slug)['grades']
                for slug in beta.SUBJECTS}))
        result = []
        for slug in beta.SUBJECTS:
            rows = grade_rows[slug]
            available_grades = [g['grade'] for g in rows if g['ready_lessons'] > 0]
            result.append(dict(beta.metadata(slug), grades=available_grades,
                               available=grade is None or grade in available_grades,
                               ready_lessons=sum(g['ready_lessons'] for g in rows)))
        for slug, names in [('matematika', ('Matematika', 'Математика', 'Mathematics')),
                            ('ona_tili', ('Ona tili', 'Родной язык', 'Native language'))]:
            if slug in beta.SUBJECTS:
                continue  # released subjects are listed above with real grades
            result.append(dict(id=-len(result)-1, slug=slug, name_uz=names[0], name_ru=names[1], name_en=names[2],
                               color='#8D879F', icon='menu_book', grades=[], available=False, ready_lessons=0))
        return result


    @router.get('/skills/subjects/{subject_slug}/grades')
    async def grades(subject_slug: str, request: Request, db: DB):
        key = (prefix, 'grades', subject_slug)
        cached = _cache_get(key)
        if cached is not None:
            return cached
        if subject_slug == 'biologiya':
            async with bio_scope(request, db):
                return _cache_put(key, await _thread(skills.list_curriculum_grades, subject_slug, db))
        return _cache_put(key, await _thread(beta.grades, db, subject_slug))


    @router.get('/skills/{user_id}/tree')
    async def tree(subject: str, grade: int, request: Request, db: DB, user_id: OWNER):
        if subject == 'biologiya':
            async with bio_scope(request, db):
                result = await _thread(skills.get_tree, subject, grade, user_id, db)
                # Scientists parts of split first lessons (services/intro_policy.py).
                from services.intro_policy import bio_add_parts
                return await _thread(bio_add_parts, db, user_id, result)
        return await _thread(beta.tree, db, user_id, subject, grade)


    @router.get('/skills/{user_id}/curriculum')
    async def outline(subject: str, grade: int, request: Request, db: DB, user_id: OWNER):
        if subject == 'biologiya':
            async with bio_scope(request, db):
                return await _thread(skills.get_curriculum, subject, grade, user_id, db)
        return await _thread(beta.outline, db, user_id, subject, grade)


    @router.get('/skills/{user_id}/profile')
    async def profile(request: Request, db: DB, user_id: OWNER):
        async with bio_scope(request, db):
            result = await _thread(skills.get_profile, user_id, db)
        return await _thread(beta.append_progress, db, user_id, result)


    @router.get('/skills/{user_id}/preferences')
    def preferences(db: DB, user_id: OWNER):
        return skills.get_study_preferences(user_id, db)


    @router.get('/skills/{user_id}/achievements')
    async def achievements(request: Request, db: DB, user_id: OWNER):
        async with bio_scope(request, db):
            result = await _thread(skills.get_achievements, user_id, db)
        return await _thread(beta.append_achievements, db, user_id, result)


    @router.post('/skills/{user_id}/preferences')
    def save_preferences(data: Preferences, db: DB, user_id: OWNER):
        values = data.model_dump(exclude_unset=True, exclude_none=True)
        if values.get('subject') is not None and values['subject'] not in beta.SUBJECTS:
            raise HTTPException(422, 'subject_not_available')
        if values.get('grade') is not None and values['grade'] not in ['all', *map(str, range(5,12))]:
            raise HTTPException(422, 'grade_out_of_range')
        if 'daily_goal_xp' in values and values['daily_goal_xp'] not in (10,20,30,50):
            raise HTTPException(422, 'invalid_daily_goal')
        if 'level' in values and values['level'] not in range(1,6):
            raise HTTPException(422, 'invalid_level')
        if any(isinstance(v,str) and len(v) > (500 if k=='reason' else 100) for k,v in values.items()):
            raise HTTPException(422, 'preference_too_long')
        if db.query(User).filter_by(id=user_id).with_for_update().first() is None:
            raise HTTPException(404, 'user_not_found')
        row = db.get(UserStudyPreferences, user_id)
        if row is None:
            row = UserStudyPreferences(user_id=user_id)
            db.add(row)
        for field, value in values.items():
            setattr(row, field, value)
        db.commit()
        return {'preferences': skills._preference_payload(row)}


    @router.get('/v2/{subject}/catalog')
    def catalog(subject: str, db: DB, uid: UID, grade: int):
        result = beta.adapter(db,subject)[0].catalog(db,uid,grade)
        fields = ('id','title','authors','publisher','year','edition','file_name')
        result['source_books'] = [{k:book[k] for k in fields if k in book} for book in
            (beta.book(subject,g['grade']) for g in beta.grades(db,subject)['grades'])]
        return result


    @router.post('/v2/{subject}/lessons/{key}/start')
    def start(subject: str, key: str, db: DB, uid: UID, data: dict = Body(...)):
        runtime = beta.adapter(db, subject)[0]
        parsed = validated(subject, 'Start', data)
        result = runtime.start(db, uid, key, str(parsed.request_id))
        # Preserve all public teaching sections from the immutable issued snapshot.
        # Older History preview responses omitted examples/formulas from their view.
        # Never copy the session's assessments/grading specs into a public response.
        from copy import deepcopy
        from services.models import StudySession
        snapshot = db.get(StudySession,result['attempt_id']).questions['content']
        # repair_tex: a TeX backslash that a JSON escape ate is served back.
        from services.math_curriculum import repair_tex
        result = dict(result, content=dict(result['content'], **{
            field:repair_tex(deepcopy(snapshot.get(field,[]))) for field in ('cards','formulas','examples','reflections')}))
        if result.get('result') is not None:
            result = dict(result, result=completion_presentation(db, result['result']))
        # Textbook pictures name a path in the media repository; serve full URLs.
        from services.lesson_media import with_media_urls
        from services.lesson_pictures import with_pictures
        result = dict(result, content=with_media_urls(dict(
            result['content'], cards=with_pictures(key, result['content']['cards']))))
        if 'questions' in result:
            result['questions'] = with_media_urls(result['questions'])
        return result


    @router.post('/v2/{subject}/attempts/{sid}/answers')
    def answer(subject: str, sid: str, db: DB, uid: UID, data: dict = Body(...)):
        runtime = beta.adapter(db, subject)[0]
        parsed = validated(subject, 'Submission', data)
        return runtime.submit(db, uid, sid, parsed.assessment_key, parsed.answer.model_dump(exclude_none=True))


    @router.post('/v2/{subject}/attempts/{sid}/review')
    def review(subject: str, sid: str, db: DB, uid: UID, data: dict = Body(...)):
        """Missed-question review round; grades without recording (Matematika, Geografiya, Ona tili)."""
        runtime = beta.adapter(db, subject)[0]
        if not hasattr(runtime, 'review'):
            raise HTTPException(404, 'review_not_available')
        parsed = validated(subject, 'Submission', data)
        return runtime.review(db, uid, sid, parsed.assessment_key, parsed.answer.model_dump(exclude_none=True))


    @router.post('/v2/{subject}/attempts/{sid}/complete')
    def complete(subject: str, sid: str, db: DB, uid: UID, data: dict = Body(...)):
        runtime = beta.adapter(db, subject)[0]
        validated(subject, 'Completion', data)
        return completion_presentation(db, runtime.complete(db, uid, sid))


    # Biology's split first lessons (services/intro_policy.py). Registered
    # before the shared skills routes, which stay byte-identical: lesson id is
    # served without its scientists part, and lesson -id is that part.
    @router.post('/skills/lessons/{lesson_id}/start', dependencies=[Depends(mobile_publication)])
    def bio_lesson_start(lesson_id: int, data: skills.StartLessonRequest, db: DB,
                         auth_user_id: int = Depends(get_authenticated_user_id)):
        from services import intro_policy
        from services.lesson_pictures import with_biology_pictures
        content_key = intro_policy.bio_content_key(db, abs(lesson_id))
        if lesson_id >= 0:
            result = skills.start_lesson(lesson_id, data, auth_user_id, db)
            if content_key is not None:
                result = _bio_main_part(db, lesson_id, content_key, result)
        elif content_key is None:
            raise HTTPException(404, 'Lesson not found')
        else:
            result = _bio_start_part(db, data, auth_user_id, -lesson_id, content_key)
        return dict(result, theory=with_biology_pictures(db, abs(lesson_id), result['theory']))

    @router.post('/skills/lessons/{lesson_id}/complete', dependencies=[Depends(mobile_publication)])
    def bio_lesson_complete(lesson_id: int, data: skills.CompleteLessonRequest, db: DB,
                            auth_user_id: int = Depends(get_authenticated_user_id)):
        if lesson_id >= 0:
            return skills.complete_lesson(lesson_id, data, auth_user_id, db)
        from services.auth_deps import ensure_own_user
        from services.intro_policy import BIO_KIND
        from services.study import complete as complete_study
        ensure_own_user(data.user_id, auth_user_id)
        return complete_study(db, data.user_id, BIO_KIND, data.results,
                              scope=str(-lesson_id), attempt_id=f'olimlar:{data.attempt_id}')

    router.include_router(skills.router, dependencies=[Depends(mobile_publication)])
    return router


def _bio_main_part(db, lesson_id, content_key, result):
    """Serve, and grade, a split first lesson without its scientists part."""
    from services import intro_policy
    from services.models import StudySession
    theory, questions = intro_policy.bio_split(
        db, lesson_id, content_key, 'main', result['theory'], result['questions'])
    row = db.get(StudySession, f"lesson:{result['attempt_id']}")
    keep = {q['id'] for q in questions}
    row.questions = [q for q in row.questions if q['id'] in keep]
    db.commit()
    return dict(result, theory=theory, questions=questions)


def _bio_start_part(db, data, auth_user_id, lesson_id, content_key):
    """Start the scientists part of a split first Biology lesson."""
    from services import intro_policy
    from services.auth_deps import ensure_own_user
    from services.models import (CurriculumLessonSource, SkillLesson, SkillLessonAttempt,
                                 SkillQuestion)
    from services.study import issue
    ensure_own_user(data.user_id, auth_user_id)
    if db.get(User, data.user_id) is None:
        raise HTTPException(404, 'User not found')
    lesson = db.get(SkillLesson, lesson_id)
    if lesson is None:
        raise HTTPException(404, 'Lesson not found')
    from services.models import UserLessonProgress
    base_done = db.query(UserLessonProgress).filter(
        UserLessonProgress.user_id == data.user_id, UserLessonProgress.lesson_id == lesson_id,
        UserLessonProgress.completed_at.isnot(None)).first() is not None
    if intro_policy.bio_part_node(db, data.user_id, lesson_id, lesson.order_index, base_done)['status'] == 'locked':
        raise HTTPException(403, 'locked')
    # Borrow an attempt id of the base lesson that is never completed: the
    # part earns its own XP once, never the lesson's.
    attempt = SkillLessonAttempt(user_id=data.user_id, lesson_id=lesson_id)
    db.add(attempt)
    db.commit()
    db.refresh(attempt)
    source = db.get(CurriculumLessonSource, lesson_id)
    questions = [
        dict(id=q.id, question_text=q.question_text, options=q.options,
             correct_answer=q.correct_answer, explanation=q.explanation,
             order_index=q.order_index, source=source.question_references.get(str(q.id)))
        for q in db.query(SkillQuestion).filter(SkillQuestion.lesson_id == lesson_id)
        .order_by(SkillQuestion.order_index)
    ]
    theory, questions = intro_policy.bio_split(
        db, lesson_id, content_key, 'olimlar', lesson.theory or [], questions)
    issue(db, data.user_id, intro_policy.BIO_KIND, str(lesson_id), questions,
          f'olimlar:{attempt.id}')
    return {'attempt_id': attempt.id, 'theory': theory, 'questions': questions,
            'content_language': 'uz', 'sources': source.references}

router = create_router("/beta", beta_db)
