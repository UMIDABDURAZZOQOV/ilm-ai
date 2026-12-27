"""Read-only, source-bounded study help. A model may select evidence, never invent it.

Provider credentials are explicit private server configuration, never environment
fallbacks, mobile configuration, prompts, logs or public response fields.
"""
import logging
import threading
import time

from fastapi import HTTPException
from pydantic import BaseModel, ConfigDict, Field, model_validator

from services import beta_curriculum as beta


class HelpRequest(BaseModel):
    model_config = ConfigDict(extra='forbid')
    subject: str = Field(max_length=40)
    grade: int | None = Field(default=None, ge=5, le=11)
    lesson_key: str | None = Field(default=None, max_length=100)
    attempt_id: str | None = Field(default=None, max_length=96)
    question_key: str | None = Field(default=None, max_length=140)
    language: str = Field(default='uz', pattern='^(uz|ru|en)$')
    message: str = Field(default='', max_length=1000)
    # Biology v1 checks locally. These advisory fields cannot award XP or change
    # a session. V2 always derives feedback from its acknowledged server answer.
    checked: bool = False
    selected_answer: str | None = Field(default=None, max_length=2000)

    @model_validator(mode='after')
    def context(self):
        if self.subject not in beta.SUBJECTS:
            raise ValueError('subject_not_available')
        if self.question_key and not self.attempt_id:
            raise ValueError('issued_attempt_required')
        if not self.question_key and self.grade is None:
            raise ValueError('grade_required')
        return self


_provider = None
_lock = threading.Lock()
_requests = {}


_key_status = {'at': None, 'value': None}
KEY_STATUS_TTL_SECONDS = 600
GEMINI_MODELS_URL = 'https://generativelanguage.googleapis.com/v1beta/models'


def ai_key_status(now=None):
    """Public, secret-free health of the configured AI provider key.

    Lists models with the key (free; no generation quota). The result is cached
    for ten minutes so this public route cannot be used to spam Google.
    """
    import requests
    now = time.monotonic() if now is None else now
    with _lock:
        at, cached = _key_status['at'], _key_status['value']
        if at is not None and cached is not None and now - at < KEY_STATUS_TTL_SECONDS:
            return dict(cached)
    provider = _provider
    if provider is None:
        value = {'configured': False, 'provider': None, 'key_ok': None}
    elif getattr(provider, 'provider_name', None) != 'gemini':
        value = {'configured': True, 'provider': getattr(provider, 'provider_name', None), 'key_ok': None}
    else:
        try:
            response = requests.get(GEMINI_MODELS_URL, params={'pageSize': 1}, timeout=10,
                                    headers={'x-goog-api-key': provider._keys[0]})
            ok = response.status_code == 200
        except requests.RequestException:
            ok = False
        value = {'configured': True, 'provider': 'gemini', 'key_ok': ok}
    with _lock:
        _key_status.update(at=now, value=value)
    return dict(value)


def configure_provider(filename=None):
    global _provider
    _key_status.update(at=None, value=None)
    _provider = None
    if filename is None:
        return
    from services.study_help_provider import load_provider
    _provider = load_provider(filename)


def configure_from_environment(env=None):
    """Normal server opt-in: a private filename, never a secret in an env value."""
    import os
    env = os.environ if env is None else env
    filename = env.get('STUDY_HELP_CONFIG_FILE') or None
    if filename:
        from pathlib import Path
        if not Path(filename).is_absolute():
            raise ValueError('absolute_private_explanation_config_required')
    configure_provider(filename)
    if filename:
        from services.gemini_explanations import GeminiExplanationProvider
        from services.nvidia_explanations import NvidiaExplanationProvider
        # AI Studio's audience restriction applies to the whole client app.
        # An individual adult profile cannot opt ILM AI's mixed audience in.
        # Subclasses (for example the OpenAI adapter) reuse Gemini's prompt
        # plumbing but not Google's terms; block Google's own endpoint only.
        if (isinstance(_provider, GeminiExplanationProvider) and _provider.provider_name == 'gemini'
                and not getattr(_provider, 'owner_accepted_mixed_audience', False)) and (
            env.get('ENVIRONMENT') == 'production' or env.get('DEPLOYMENT_STAGE') == 'staging'
        ):
            configure_provider()
            raise ValueError('gemini_not_available_for_hosted_mixed_audience_app')
        if not isinstance(_provider, NvidiaExplanationProvider):
            configure_provider()
            raise ValueError('hosted_explanation_provider_required')


def supports_generation(capability):
    """Old NVIDIA-only clients must never receive an unknown Gemini envelope."""
    return capability in getattr(_provider, 'capabilities', {'nvidia-text-v1'})


def attach_provider_eligibility(db, uid, context):
    """Conservative temporary upstream eligibility; no new account architecture.

    This is a deployment safeguard, not a claim that NVIDIA universally bans
    under18 end users. Children/unknown ages retain verified on-server help
    pending the separately approved audience/consent implementation.
    """
    if getattr(_provider, 'requires_adult_profile', False):
        from services.models import User
        user = db.get(User, uid)
        age = user.age if user else None
        minimum = getattr(_provider, 'minimum_age', 18)
        context['external_ai_eligible'] = type(age) is int and minimum <= age <= 120


def throttle(uid):
    with _lock:
        now = time.monotonic()
        for key in list(_requests):
            _requests[key] = [t for t in _requests[key] if t > now-60]
            if not _requests[key]:
                del _requests[key]
        times = _requests.setdefault(uid, [])
        if len(times) >= 20 or len(_requests) > 1000:
            raise HTTPException(429, 'study_help_try_again_later')
        times.append(now)


def evidence_context(db, uid, data):
    """Only already issued questions or prerequisite-accessible lessons are read."""
    if data.subject == 'biologiya':
        return biology_context(db, uid, data)
    runtime, model, _, _ = beta.adapter(db, data.subject)
    feedback = None
    question = None
    if data.attempt_id:
        row = runtime.get_session(db, uid, data.attempt_id)
        lesson = db.get(model, row.scope)
        if lesson is None or lesson.subject != data.subject:
            raise HTTPException(409, 'study_help_source_unavailable')
        issued = runtime.public_attempt(db, row)
        content, title = issued['content'], issued['title']
        if data.question_key:
            question = next((q for q in issued['questions'] if q['key'] == data.question_key), None)
            if question is None:
                raise HTTPException(404, 'issued_question_not_found')
            feedback = issued['answers'].get(data.question_key)
        key, grade = row.scope, lesson.grade
    else:
        catalog = runtime.catalog(db, uid, data.grade)
        available = [entry for entry in catalog['lessons'] if entry['state'] in {'available', 'completed'}]
        entry = next((item for item in available if item['key'] == data.lesson_key), None) if data.lesson_key else next((item for item in available if item['state'] == 'available'), available[-1] if available else None)
        if entry is None:
            raise HTTPException(403, 'study_help_lesson_locked')
        lesson = db.get(model, entry['key'])
        content, title, key, grade = lesson.content, lesson.title, lesson.key, lesson.grade
    if data.grade is not None and data.grade != grade or data.lesson_key and data.lesson_key != key:
        raise HTTPException(409, 'study_help_context_mismatch')
    refs = question['source_refs'] if question else content.get('source_refs', [])
    option_reviews = []
    if feedback and question and question['response_kind'] == 'concept_selection':
        original = next(q for q in row.questions['assessments'] if q['key'] == data.question_key)
        spec = original['grading_spec']
        expected = spec.get('expected', spec.get('expected_choice'))
        for option in question.get('options', []):
            if isinstance(option, dict):
                option_reviews.append(dict(label=option['label'], matches_key=option['id'] == expected))
    snippets = []
    if feedback:
        add(snippets, 'feedback', feedback.get('feedback'), feedback.get('source_refs') or refs)
        for step in feedback.get('solution', []):
            add(snippets, 'solution', step.get('body'), step.get('source_refs') or refs)
        add(snippets, 'answer', feedback.get('correct_answer'), feedback.get('source_refs') or refs)
    for section in ('cards', 'formulas', 'examples'):
        for item in content.get(section, []):
            item_refs = item.get('source_refs') or refs
            add(snippets, section, '\n'.join(str(item[x]) for x in ('title', 'expression', 'body') if item.get(x)), item_refs)
            for step in item.get('steps', []):
                add(snippets, 'step', step.get('body'), step.get('source_refs') or item_refs)
    return dict(subject=data.subject, grade=grade, lesson_key=key, title=title,
                question=question.get('prompt') if question else None,
                options=(question.get('choices', question.get('options', [])) if question else []),
                option_reviews=option_reviews,
                answered=feedback is not None, is_correct=feedback.get('is_correct') if feedback else None,
                source_refs=refs, evidence=snippets)


def add(snippets, kind, text, refs):
    if isinstance(refs, dict):
        refs = [refs]
    if isinstance(text, str) and text.strip() and refs:
        snippets.append(dict(id=f'e{len(snippets)+1}', kind=kind, text=text, source_refs=refs))


def biology_context(db, uid, data):
    from services.models import (CurriculumChapter, CurriculumCourse, CurriculumLessonSource,
                                 CurriculumTopic, SkillLesson, SkillQuestion, StudySession)
    from services.study import resolve_session
    from routers.skills import lesson_status
    question = None
    if data.attempt_id:
        row = db.query(StudySession).filter_by(id=data.attempt_id, user_id=uid).first()
        if row is None or not isinstance(row.questions, list):
            raise HTTPException(404, 'attempt_not_found')
        row = resolve_session(db, uid, row.kind, row.scope, row.id)
        question = next((q for q in row.questions if str(q['id']) == data.question_key), None)
        if question is None:
            raise HTTPException(404, 'issued_question_not_found')
        live = db.get(SkillQuestion, question['id'])
        lesson_id = live.lesson_id if live else None
    else:
        # Use the same mobile policy and prerequisite function as the Learn path.
        candidates = db.query(SkillLesson, CurriculumLessonSource, CurriculumCourse).join(
            CurriculumLessonSource, CurriculumLessonSource.lesson_id == SkillLesson.id).join(
            CurriculumTopic, CurriculumTopic.id == CurriculumLessonSource.topic_id).join(
            CurriculumChapter, CurriculumChapter.id == CurriculumTopic.chapter_id).join(
            CurriculumCourse, CurriculumCourse.id == CurriculumChapter.course_id).filter(
            CurriculumCourse.grade == data.grade).order_by(SkillLesson.id).all()
        available = [(item,lesson_status(db,uid,item)) for item,source,_course in candidates if not data.lesson_key or source.content_key == data.lesson_key]
        chosen = next((item for item,state in available if state == 'unlocked'),
                      next((item for item,state in reversed(available) if state == 'completed'), None))
        if chosen is None:
            raise HTTPException(403, 'study_help_lesson_locked')
        lesson_id = chosen.id
    lesson = db.get(SkillLesson, lesson_id)
    source = db.get(CurriculumLessonSource, lesson_id)
    if lesson is None or source is None:
        raise HTTPException(409, 'study_help_source_unavailable')
    course = db.query(CurriculumCourse).join(CurriculumChapter).join(CurriculumTopic).filter(CurriculumTopic.id == source.topic_id).first()
    if course is None or data.grade is not None and course.grade != data.grade or data.lesson_key and data.lesson_key != source.content_key:
        raise HTTPException(409, 'study_help_context_mismatch')
    refs = (question.get('source') or source.question_references.get(str(question['id']))) if question else source.references
    if isinstance(refs, dict):
        refs = [refs]
    snippets = []
    answered = bool(question and data.checked and data.selected_answer in question['options'])
    if answered:
        add(snippets, 'answer', question['correct_answer'], refs)
        add(snippets, 'feedback', question.get('explanation'), refs)
    for item in lesson.theory or []:
        add(snippets, 'cards', '\n'.join(str(item[x]) for x in ('title', 'body', 'text') if item.get(x)), item.get('source') or source.references)
    return dict(subject='biologiya', grade=course.grade, lesson_key=source.content_key,
                title=lesson.title_uz, question=question.get('question_text') if question else None,
                options=question['options'] if question else [], answered=answered,
                option_reviews=[dict(label=o,matches_key=o==question['correct_answer']) for o in question['options']] if answered else [],
                is_correct=data.selected_answer == question['correct_answer'] if answered else None,
                source_refs=refs, evidence=snippets)


def select_evidence(context, message, language):
    """Structured output contains IDs only: unverified model prose cannot escape."""
    if _provider is None:
        return context['evidence'], 'unconfigured'
    try:
        ids = _provider.select(context)
        lookup = {s['id']:s for s in context['evidence']}
        if not isinstance(ids,list) or len(ids)>12 or any(not isinstance(i,str) or i not in lookup for i in ids) or len(set(ids)) != len(ids):
            raise ValueError('invalid_evidence_selection')
        # Grader feedback is always visible even if the provider omits it.
        required = [s for s in context['evidence'] if s['kind'] in {'answer','feedback','solution'}]
        return required + [lookup[i] for i in ids if lookup[i] not in required], 'selected'
    except Exception:
        # No exception text: provider errors can contain credentials/request data.
        return context['evidence'], 'unavailable'


def reviewed_fallback(context, data, status='unavailable'):
    """Return already verified evidence without invoking any external provider."""
    if not context.get('source_refs') or not context.get('evidence'):
        raise HTTPException(409, 'study_help_reviewed_evidence_missing')
    public_context = {k:v for k,v in context.items() if k != 'external_ai_eligible'}
    return dict(public_context, evidence=context['evidence'], provider_status=status,
                attempt_id=data.attempt_id, question_key=data.question_key,
                mode='reviewed_evidence', content_language='uz',
                scope='current_reviewed_lesson', internet_enabled=False)


def _respond_log_reason(status):
    """Closed reason code for the study_help status log line."""
    if status == 'audience_unavailable':
        return 'audience'
    if status == 'daily_limit':
        return 'daily_limit'
    if status == 'unavailable':
        return 'router_none'
    return '-'


def _log_respond(status, started):
    logging.getLogger(__name__).info(
        'study_help status=%s reason=%s ms=%d', status,
        _respond_log_reason(status), int((time.monotonic() - started) * 1000))


def respond(context, data, allow_generation=False, user_id=None):
    started = time.monotonic()
    if not context['source_refs'] or not context['evidence']:
        raise HTTPException(409, 'study_help_reviewed_evidence_missing')
    public_context = {k:v for k,v in context.items() if k != 'external_ai_eligible'}
    if callable(getattr(_provider, 'explain', None)):
        if not allow_generation:
            # Old Android versions only understand reviewed_evidence. A new
            # provider config must never break their existing fallback contract.
            status = 'client_upgrade_required'
        elif not data.question_key or context.get('answered') is not True:
            status = 'answer_required'
        elif context.get('external_ai_eligible') is not True:
            status = 'audience_unavailable'
        else:
            from services import ai_router
            generation = ai_router.route_explain(context, fallback_provider=_provider,
                                                 user_id=user_id)
            if generation is ai_router.DAILY_LIMIT:
                status = 'daily_limit'
            elif generation is not None:
                _log_respond('generated', started)
                return dict(public_context, provider_status='generated', generation=generation,
                            attempt_id=data.attempt_id, question_key=data.question_key,
                            mode='generated_explanation', content_language='uz',
                            scope='current_reviewed_lesson', internet_enabled=False)
            else:
                # No provider exception/envelope/reasoning/credential is public.
                status = 'unavailable'
        evidence = context['evidence']
    else:
        evidence, status = select_evidence(context, data.message, data.language)
    reply = dict(public_context, evidence=evidence, provider_status=status,
                attempt_id=data.attempt_id, question_key=data.question_key,
                mode='reviewed_evidence', content_language='uz',
                scope='current_reviewed_lesson', internet_enabled=False)
    if status == 'daily_limit':
        # Normal reply shape with a friendly Uzbek message, never an HTTP error.
        reply['message'] = ('Bugun AI yordamidan yetarlicha foydalandingiz. '
                            'Javoblaringiz saqlanib turibdi — ertaga yana davom etamiz!')
    _log_respond(status, started)
    return reply
