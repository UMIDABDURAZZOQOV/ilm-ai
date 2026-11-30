"""Opt-in Chemistry v2 adapter, based on Physics 07f748b: authoritative, immutable, transactional attempts.

Separate namespace and tables. Never invoked by legacy Biology/web endpoints.
The authenticated account, not a submitted user_id, owns every operation.
"""

import os
from copy import deepcopy
from datetime import timedelta

from fastapi import HTTPException
from sqlalchemy import inspect, update
from sqlalchemy.exc import IntegrityError

from services.lab_policy import is_withheld
from services import intro_policy
from services.chemistry_grading import grade_answer, normalized_text
from services.chemistry_models import (
    ChemistryBase,
    ChemistryAnswer,
    ChemistryProgress,
    ChemistryAssessment,
    ChemistryLesson,
)
from services.models import StudyEvent, StudySession, User
from services.chemistry_validation import fingerprint
from services.study import aware, iso_utc, record_activity, utcnow

KIND = "chemistry_assessment_v2"
SOURCE_SECTIONS = {7: 74, 8: 59, 9: 61, 10: 41, 11: 33}


def preview_gate(db):
    url = db.get_bind().url
    local = (url.get_backend_name() == "sqlite" and "chemistry_staging" in (url.database or "")) or (
        url.get_backend_name() == "postgresql"
        and url.host in {"localhost", "127.0.0.1", "::1"}
        and "staging" in (url.database or "")
    )
    if (
        os.getenv("CHEMISTRY_PREVIEW_ENABLED", "").lower() != "true"
        or os.getenv("ENVIRONMENT", "development") not in {"development", "test"}
        or not local
    ):
        raise HTTPException(404, "chemistry_preview_disabled")
    if not set(ChemistryBase.metadata.tables) <= set(
        inspect(db.get_bind()).get_table_names()
    ):
        raise HTTPException(503, "chemistry_preview_schema_not_installed")


def lessons(db, grade=7):
    return (
        db.query(ChemistryLesson)
        .filter_by(subject="kimyo", grade=grade)
        .order_by(ChemistryLesson.sequence)
        .all()
    )


def catalog(db, uid, grade=7):
    from services.chemistry_validation import load_catalog, source_review_issues
    if grade not in SOURCE_SECTIONS:
        raise HTTPException(422, "unsupported_chemistry_grade")
    source_book = next(b for b in load_catalog()['books'] if b['grade'] == grade)
    review_issues = source_review_issues(source_book)
    progress = {
        p.lesson_key: p for p in db.query(ChemistryProgress).filter_by(user_id=uid)
    }
    ready = True
    result = []
    imported = []
    for expected, lesson in enumerate(lessons(db, grade), start=1):
        # A missing imported prerequisite must never unlock a later section.
        ready = ready and lesson.sequence == expected
        imported.append(lesson.sequence)
        if is_withheld(lesson.topic_id, db):
            # Laboratory work is withheld (services/lab_policy.py): it is not
            # listed, cannot be started and never blocks the next lesson.
            continue
        done = bool(progress.get(lesson.key) and progress[lesson.key].completed_at)
        result.append(
            {
                "key": lesson.key,
                "sequence": lesson.sequence,
                "title": lesson.title,
                "state": "completed" if done else ("available" if ready else "locked"),
                "best_score_pct": progress[lesson.key].best_score_pct
                if lesson.key in progress
                else 0,
                "source_refs": lesson.content["source_refs"],
            }
        )
        ready = ready and done
    # The scientists part of a split first lesson (services/intro_policy.py).
    # It is not a textbook section, so the section counts below ignore it.
    sections = len(result)
    result += intro_policy.v2_part_entries(db, uid, KIND, result)
    return {
        "assessment_version": 2,
        "subject": "kimyo",
        "grade": grade,
        "language": "uz",
        "publication": "local_test_preview_only",
        "source_sections": SOURCE_SECTIONS[grade],
        "implemented_sections": sections,
        "course_complete": False,
        "source_review_pending": bool(review_issues),
        "source_review_issue_count": len(review_issues),
        "grade_content_complete": imported
        == list(range(1, SOURCE_SECTIONS[grade] + 1)) and not review_issues,
        "available_grades": [
            g
            for g in SOURCE_SECTIONS
            if db.query(ChemistryLesson.key)
            .filter_by(subject="kimyo", grade=g, sequence=1)
            .first()
        ],
        "lessons": result,
    }


def get_session(db, uid, sid, lock=False):
    # A no-op UPDATE acquires a row/SQLite writer lock before reading answers.
    # Same ordering for answer/complete avoids a lost simultaneous submission.
    if lock:
        db.execute(
            update(StudySession)
            .where(
                StudySession.id == sid,
                StudySession.user_id == uid,
                StudySession.kind == KIND,
            )
            .values(started_at=StudySession.started_at)
            .execution_options(synchronize_session=False)
        )
    row = (
        db.query(StudySession)
        .filter_by(id=sid, user_id=uid, kind=KIND)
        .populate_existing()
        .first()
    )
    if not row:
        raise HTTPException(404, "attempt_not_found")
    if row.completed_at is None and utcnow() - aware(row.started_at) > timedelta(
        hours=24
    ):
        raise HTTPException(409, "attempt_expired")
    return row


def public_attempt(db, row):
    snap = row.questions
    answers = {
        a.assessment_key: a.response
        for a in db.query(ChemistryAnswer).filter_by(session_id=row.id)
    }
    # Explicit allowlist: never serialize an ORM row, rubric, expected answer,
    # tolerance, or formula alternatives. Solutions only follow submitted answers.
    return {
        "assessment_version": 2,
        "attempt_id": row.id,
        "lesson_key": row.scope,
        "expires_at": iso_utc(aware(row.started_at) + timedelta(hours=24)),
        "title": snap["title"],
        "content": deepcopy(snap["content"]),
        "questions": [
            dict(
                key=q["key"],
                response_kind=q["kind"],
                **deepcopy(q["public"]),
                source_refs=q["source_refs"],
            )
            for q in snap["assessments"]
        ],
        "answers": answers,
        "result": row.response,
    }


def start(db, uid, key, request_id):
    sid = f"chv2:{uid}:{request_id}"
    existing = db.get(StudySession, sid)
    if existing:
        row = get_session(db, uid, sid)
        if row.scope != key:
            raise HTTPException(409, "request_id_reused_for_different_lesson")
        return public_attempt(db, row)
    # A split first lesson is served in two parts (services/intro_policy.py).
    base, part = intro_policy.split_base(key)
    if not intro_policy.active(db):
        base, part = key, None
    lesson = db.get(ChemistryLesson, base)
    if not lesson or lesson.subject != "kimyo" or lesson.grade not in SOURCE_SECTIONS:
        raise HTTPException(404, "lesson_not_found")
    state = next(
        (
            l["state"]
            for l in catalog(db, uid, lesson.grade)["lessons"]
            if l["key"] == key
        ),
        "locked",
    )
    if state == "locked":
        raise HTTPException(403, "finish_previous_lesson")
    if db.get(User, uid) is None:
        raise HTTPException(404, "user_not_found")
    questions = (
        db.query(ChemistryAssessment)
        .filter_by(lesson_key=base)
        .order_by(ChemistryAssessment.order_index)
        .all()
    )
    if not questions:
        raise HTTPException(409, "lesson_not_imported")
    content, assessments = intro_policy.v2_snapshot(base, part, deepcopy(lesson.content), [
        {
            "key": q.key,
            "kind": q.response_kind,
            "public": deepcopy(q.public_prompt),
            "grading_spec": deepcopy(q.grading_spec),
            "source_refs": q.source_refs,
        }
        for q in questions
    ])
    row = StudySession(
        id=sid,
        user_id=uid,
        kind=KIND,
        scope=key,
        started_at=utcnow(),
        questions={
            "revision": lesson.revision,
            "content_sha256": lesson.content_sha256,
            "title": intro_policy.PART_TITLE if part == "olimlar" else lesson.title,
            "content": content,
            "assessments": assessments,
        },
    )
    db.add(row)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        row = get_session(db, uid, sid)
        if row.scope != key:
            raise HTTPException(409, "request_id_reused_for_different_lesson")
    return public_attempt(db, row)


def submit(db, uid, sid, key, answer):
    row = get_session(db, uid, sid, lock=True)
    question = next((q for q in row.questions["assessments"] if q["key"] == key), None)
    if question is None:
        raise HTTPException(409, "answer_questions_in_order")
    spec = question["grading_spec"]
    code = grade_answer(spec, answer)
    if code in {"invalid_answer", "answer_required"}:
        raise HTTPException(422, {"code": code, "feedback": spec["feedback"][code]})
    # Equivalent authored aliases are the same server answer for replay. Other
    # changed answers still conflict. Never derive a fingerprint from client flags.
    canonical = answer
    if question["kind"] == "short_text":
        canonical = {"value": normalized_text(spec["expected"] if code == "correct" else answer["value"])}
    elif question['kind'] == 'numeric_value':
        from services.chemistry_grading import canonical_number
        canonical = {'value': canonical_number(answer['value'])}
    elif question['kind'] in {'chemical_formula', 'chemical_equation'}:
        from services.chemistry_notation import formula, equation
        canonical = {'value': (formula(answer['value'])[0] if question['kind']=='chemical_formula'
                               else equation(answer['value'])[2])}
    digest = fingerprint(canonical)
    old = db.get(ChemistryAnswer, (sid, key))
    if old:
        if old.fingerprint != digest:
            raise HTTPException(409, "answer_already_submitted")
        db.commit()  # release the writer lock even for a replay
        return old.response
    if row.completed_at:
        raise HTTPException(409, "attempt_already_completed")
    done = {
        a.assessment_key for a in db.query(ChemistryAnswer).filter_by(session_id=sid)
    }
    q = next((q for q in row.questions["assessments"] if q["key"] not in done), None)
    if q is None or q["key"] != key:
        raise HTTPException(409, "answer_questions_in_order")
    spec = q["grading_spec"]
    code = grade_answer(spec, answer)
    feedback = spec["feedback"].get(code, spec["feedback"]["incorrect"])
    if code in {
        "invalid_answer",
        "answer_required",
        "invalid_expression",
        "domain_error",
    }:
        # Format problems may be corrected. No solution/expected value disclosed.
        raise HTTPException(422, {"code": code, "feedback": feedback})
    result = {
        "assessment_version": 2,
        "assessment_key": key,
        "is_correct": code == "correct",
        "code": code,
        "feedback": feedback,
        "correct_answer": spec["verified_answer"],
        "solution": deepcopy(spec["solution"]),
        "source_refs": q["source_refs"],
    }
    db.add(
        ChemistryAnswer(
            session_id=sid, assessment_key=key, fingerprint=digest, response=result
        )
    )
    db.commit()
    return result


def complete(db, uid, sid):
    row = get_session(db, uid, sid, lock=True)
    if row.response is not None:
        db.commit()
        return row.response
    responses = db.query(ChemistryAnswer).filter_by(session_id=sid).all()
    if len(responses) != len(row.questions["assessments"]):
        raise HTTPException(409, "finish_all_questions")
    # Row lock also serializes different attempts by the same learner, so two
    # successful parallel attempts cannot award the first-completion XP twice.
    user = db.query(User).filter_by(id=uid).with_for_update().populate_existing().one()
    score = sum(a.response["is_correct"] for a in responses)
    total = len(responses)
    passed = score * 100 >= total * 60
    now = utcnow()
    pct = score * 100 / total
    base, part = intro_policy.split_base(row.scope)
    if part == "olimlar":
        # The scientists part has no progress row (services/intro_policy.py):
        # its completion is this passed session. XP only for the first pass,
        # and none if the whole lesson was already done with these questions.
        earlier = intro_policy.v2_sessions(db, uid, KIND, base, exclude=sid)
        first_pass = passed and not intro_policy.part_completed(earlier, base)
        xp = int(row.questions["content"]["xp_reward"]) if first_pass else 0
    else:
        progress = db.get(ChemistryProgress, (uid, row.scope))
        if progress is None:
            progress = ChemistryProgress(
                user_id=uid, lesson_key=row.scope, attempts=0, best_score_pct=0, xp_earned=0
            )
            db.add(progress)
        first_pass = passed and progress.completed_at is None
        xp = int(row.questions["content"]["xp_reward"]) if first_pass else 0
        if first_pass:
            progress.completed_at = now
            progress.xp_earned += xp
        progress.attempts += 1
        progress.best_score_pct = max(progress.best_score_pct, pct)
    user.xp_total = int(user.xp_total or 0) + xp
    record_activity(db, user, now)
    db.add(
        StudyEvent(
            source_key=f"chv2:{sid}", user_id=uid, kind=KIND, xp=xp, created_at=now
        )
    )
    result = {
        "assessment_version": 2,
        "attempt_id": sid,
        "lesson_key": row.scope,
        "score": score,
        "total": total,
        "score_pct": pct,
        "passed": passed,
        "xp_awarded": xp,
        "xp_total": user.xp_total,
        "stars": 3 if pct >= 90 else 2 if pct >= 80 else 1 if pct >= 60 else 0,
        "streak_days": user.streak_days,
        "completion_threshold_pct": 60,
        "elapsed_seconds": max(0, int((now - aware(row.started_at)).total_seconds())),
    }
    row.completed_at, row.response = now, result
    db.commit()
    return result
