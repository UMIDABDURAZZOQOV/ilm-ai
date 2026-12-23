"""Ona tili runtime: the v2 attempt contract over Ona tili's own tables.

Same public contract as the other reviewed subjects (catalog, start, answer,
review, complete under /v2/ona_tili). Answers are a choice or a short typed
word; typing differences that are not mistakes (letter case, apostrophe shape,
extra spaces, a closing full stop) are ignored. The authenticated account owns
every operation; expected answers and solutions follow a submitted answer.
"""

import os
import unicodedata
from copy import deepcopy
from datetime import timedelta

from fastapi import HTTPException
from sqlalchemy import inspect, update
from sqlalchemy.exc import IntegrityError

from services.models import StudyEvent, StudySession, User
from services.ona_tili_curriculum import KEY, SUBJECT, fingerprint, lesson_grades, load_course, public_book
from services.ona_tili_models import OnaTiliAnswer, OnaTiliAssessment, OnaTiliBase, OnaTiliLesson, OnaTiliProgress
from services.study import aware, iso_utc, record_activity, utcnow

KIND = "ona_tili_v1"
SESSION_PREFIX = "o1"
FORMAT_ERRORS = {
    "too_long": "Javob juda uzun. Qisqaroq yozing.",
    "answer_required": "Javobni kiriting.",
}
MAX_ANSWER = 120
_APOSTROPHES = str.maketrans({ch: "'" for ch in "‘’ʻʼ`´′"})


def release_enabled() -> bool:
    """ONA_TILI_RELEASE=true publishes Ona tili; unset keeps it fully hidden."""
    return os.getenv("ONA_TILI_RELEASE", "").strip().lower() == "true"


def preview_gate(db):
    url = db.get_bind().url
    local = url.get_backend_name() == "sqlite" or (
        url.get_backend_name() == "postgresql"
        and url.host in {"localhost", "127.0.0.1", "::1"}
        and "staging" in (url.database or "")
    )
    if (
        os.getenv("ONA_TILI_PREVIEW_ENABLED", "").lower() != "true"
        or os.getenv("ENVIRONMENT", "development") not in {"development", "test"}
        or not local
    ):
        raise HTTPException(404, "ona_tili_preview_disabled")
    if not set(OnaTiliBase.metadata.tables) <= set(inspect(db.get_bind()).get_table_names()):
        raise HTTPException(503, "ona_tili_schema_not_installed")


def published_keys():
    """Lesson keys this code publishes; newer imported rows stay unseen."""
    return lesson_grades().keys()


def lessons(db, grade):
    return (
        db.query(OnaTiliLesson)
        .filter(OnaTiliLesson.subject == SUBJECT, OnaTiliLesson.grade == grade,
                OnaTiliLesson.key.in_(published_keys()))
        .order_by(OnaTiliLesson.sequence)
        .all()
    )


def catalog(db, uid, grade):
    rows = lessons(db, grade)
    if not rows:
        raise HTTPException(404, "grade_not_available")
    progress = {p.lesson_key: p for p in db.query(OnaTiliProgress).filter_by(user_id=uid)}
    expected = sum(1 for g in lesson_grades().values() if g == grade)
    ready, result = True, []
    for number, lesson in enumerate(rows, start=1):
        # A missing imported lesson never unlocks the lessons after it.
        ready = ready and lesson.sequence == number
        done = bool(progress.get(lesson.key) and progress[lesson.key].completed_at)
        result.append({
            "key": lesson.key,
            "sequence": lesson.sequence,
            "title": lesson.title,
            "state": "completed" if done else ("available" if ready else "locked"),
            "best_score_pct": progress[lesson.key].best_score_pct if lesson.key in progress else 0,
            "source_refs": lesson.content["source_refs"],
        })
        ready = ready and done
    return {
        "assessment_version": 2,
        "subject": SUBJECT,
        "grade": grade,
        "book": public_book(grade),
        "language": "uz",
        "publication": "reviewed",
        "source_sections": expected,
        "implemented_sections": len(result),
        "grade_content_complete": len(result) == expected,
        "lessons": result,
    }


def get_session(db, uid, sid, lock=False):
    if lock:
        # A no-op UPDATE takes the row lock before answers are read, so two
        # simultaneous submissions for one attempt are serialized.
        db.execute(
            update(StudySession)
            .where(StudySession.id == sid, StudySession.user_id == uid, StudySession.kind == KIND)
            .values(started_at=StudySession.started_at)
            .execution_options(synchronize_session=False)
        )
    row = db.query(StudySession).filter_by(id=sid, user_id=uid, kind=KIND).populate_existing().first()
    if not row:
        raise HTTPException(404, "attempt_not_found")
    if row.completed_at is None and utcnow() - aware(row.started_at) > timedelta(hours=24):
        raise HTTPException(409, "attempt_expired")
    return row


def public_attempt(db, row):
    snap = row.questions
    answers = {a.assessment_key: a.response for a in db.query(OnaTiliAnswer).filter_by(session_id=row.id)}
    return {
        "assessment_version": 2,
        "attempt_id": row.id,
        "lesson_key": row.scope,
        "expires_at": iso_utc(aware(row.started_at) + timedelta(hours=24)),
        "title": snap["title"],
        "content": snap["content"],
        # Explicit allowlist: never the grading spec, expected answer or solution.
        "questions": [
            dict(key=q["key"], response_kind=q["kind"], **q["public"], source_refs=q["source_refs"])
            for q in snap["assessments"]
        ],
        "answers": answers,
        "result": row.response,
    }


def start(db, uid, key, request_id):
    sid = f"{SESSION_PREFIX}:{uid}:{request_id}"
    if db.get(StudySession, sid):
        row = get_session(db, uid, sid)
        if row.scope != key:
            raise HTTPException(409, "request_id_reused_for_different_lesson")
        return public_attempt(db, row)
    lesson = db.get(OnaTiliLesson, key) if key in published_keys() else None
    if not lesson or lesson.subject != SUBJECT:
        raise HTTPException(404, "lesson_not_found")
    state = next((l["state"] for l in catalog(db, uid, lesson.grade)["lessons"] if l["key"] == key), "locked")
    if state == "locked":
        raise HTTPException(403, "finish_previous_lesson")
    if db.get(User, uid) is None:
        raise HTTPException(404, "user_not_found")
    questions = db.query(OnaTiliAssessment).filter_by(lesson_key=key).order_by(OnaTiliAssessment.order_index).all()
    if not questions:
        raise HTTPException(409, "lesson_not_imported")
    row = StudySession(
        id=sid, user_id=uid, kind=KIND, scope=key, started_at=utcnow(),
        questions={
            "revision": lesson.revision,
            "content_sha256": lesson.content_sha256,
            "title": lesson.title,
            "content": deepcopy(lesson.content),
            "assessments": [
                {"key": q.key, "kind": q.response_kind, "public": deepcopy(q.public_prompt),
                 "grading_spec": deepcopy(q.grading_spec), "source_refs": q.source_refs}
                for q in questions
            ],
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


def normalized(value) -> str:
    value = unicodedata.normalize("NFC", value).translate(_APOSTROPHES)
    return " ".join(value.split()).rstrip(".").rstrip().casefold()


def grade(spec, answer) -> str:
    """Return a feedback code: correct, incorrect, or a format problem."""
    if spec["kind"] == "choice":
        choice = answer.get("choice_id")
        if choice not in spec["choice_ids"]:
            return "answer_required"
        return "correct" if choice == spec["expected_choice"] else "incorrect"
    value = answer.get("value") or ""
    if len(value) > MAX_ANSWER:
        return "too_long"
    if not normalized(value):
        return "answer_required"
    accepted = {normalized(form) for form in (spec["expected"], *spec["accept"])}
    return "correct" if normalized(value) in accepted else "incorrect"


def expected_answer(q) -> str:
    """The right answer as shown after an answer was submitted."""
    spec = q["grading_spec"]
    if spec["kind"] == "choice":
        return {o["id"]: o["label"] for o in q["public"]["options"]}[spec["expected_choice"]]
    return spec["expected"]


def submit(db, uid, sid, key, answer):
    row = get_session(db, uid, sid, lock=True)
    digest = fingerprint(answer)
    old = db.get(OnaTiliAnswer, (sid, key))
    if old:
        if old.fingerprint != digest:
            raise HTTPException(409, "answer_already_submitted")
        db.commit()
        return old.response
    if row.completed_at:
        raise HTTPException(409, "attempt_already_completed")
    done = {a.assessment_key for a in db.query(OnaTiliAnswer).filter_by(session_id=sid)}
    q = next((q for q in row.questions["assessments"] if q["key"] not in done), None)
    if q is None or q["key"] != key:
        raise HTTPException(409, "answer_questions_in_order")
    spec = q["grading_spec"]
    code = grade(spec, answer)
    if code in FORMAT_ERRORS:
        # A format problem can be corrected; nothing is recorded or revealed.
        db.commit()
        raise HTTPException(422, {"code": code, "feedback": FORMAT_ERRORS[code]})
    result = {
        "assessment_version": 2,
        "assessment_key": key,
        "is_correct": code == "correct",
        "code": code,
        "feedback": spec["feedback"]["correct" if code == "correct" else "incorrect"],
        # Shown only now that an answer was submitted.
        "correct_answer": expected_answer(q),
        "solution": deepcopy(spec["solution"]),
        "source_refs": q["source_refs"],
    }
    db.add(OnaTiliAnswer(session_id=sid, assessment_key=key, fingerprint=digest, response=result))
    db.commit()
    return result


def review(db, uid, sid, key, answer):
    """Re-check a question the learner missed, for the end-of-lesson review round.

    Nothing is recorded: the first answer stays the graded one, so the score,
    progress and XP are unchanged. Only a question answered wrongly can be
    reviewed, after its correct answer was already shown.
    """
    row = get_session(db, uid, sid)
    old = db.get(OnaTiliAnswer, (sid, key))
    if old is None:
        raise HTTPException(409, "answer_before_review")
    if old.response.get("is_correct"):
        raise HTTPException(409, "review_only_missed_questions")
    q = next(q for q in row.questions["assessments"] if q["key"] == key)
    spec = q["grading_spec"]
    code = grade(spec, answer)
    if code in FORMAT_ERRORS:
        raise HTTPException(422, {"code": code, "feedback": FORMAT_ERRORS[code]})
    return {
        "assessment_version": 2,
        "assessment_key": key,
        "review": True,
        "is_correct": code == "correct",
        "code": code,
        "feedback": spec["feedback"]["correct" if code == "correct" else "incorrect"],
        "correct_answer": expected_answer(q),
        "solution": deepcopy(spec["solution"]),
        "source_refs": q["source_refs"],
    }


def complete(db, uid, sid):
    row = get_session(db, uid, sid, lock=True)
    if row.response is not None:
        db.commit()
        return row.response
    responses = db.query(OnaTiliAnswer).filter_by(session_id=sid).all()
    if len(responses) != len(row.questions["assessments"]):
        raise HTTPException(409, "finish_all_questions")
    # The user row lock serializes a learner's attempts, so first-completion XP
    # is awarded once even for two parallel successful attempts.
    user = db.query(User).filter_by(id=uid).with_for_update().populate_existing().one()
    score = sum(a.response["is_correct"] for a in responses)
    total = len(responses)
    passed = score * 100 >= total * 60
    # An attempt started before its lesson was revised counts for the revision.
    lesson_key = current_key(row.scope)
    progress = db.get(OnaTiliProgress, (uid, lesson_key))
    if progress is None:
        progress = OnaTiliProgress(user_id=uid, lesson_key=lesson_key, attempts=0, best_score_pct=0, xp_earned=0)
        db.add(progress)
    first_pass = passed and progress.completed_at is None
    now = utcnow()
    xp = int(row.questions["content"]["xp_reward"]) if first_pass else 0
    if first_pass:
        progress.completed_at = now
        progress.xp_earned += xp
    progress.attempts += 1
    pct = score * 100 / total
    progress.best_score_pct = max(progress.best_score_pct, pct)
    user.xp_total = int(user.xp_total or 0) + xp
    record_activity(db, user, now)
    db.add(StudyEvent(source_key=f"{SESSION_PREFIX}:{sid}", user_id=uid, kind=KIND, xp=xp, created_at=now))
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
        "streak_days": user.streak_days,
        "completion_threshold_pct": 60,
    }
    row.completed_at, row.response = now, result
    db.commit()
    return result


def lesson_base(key):
    """ona-5-p1-35-r2 -> (ona-5-p1-35, 2); None for anything else."""
    match = KEY.fullmatch(key)
    return (key[: key.rindex("-r")], int(match[4])) if match else None


def superseded_by(keys, expected):
    """Old revision key -> the expected key with the same base and a higher revision."""
    newest = {}
    for key in expected:
        base, revision = lesson_base(key)
        if revision > newest.get(base, ("", 0))[1]:
            newest[base] = (key, revision)
    out = {}
    for key in keys:
        parsed = lesson_base(key)
        if parsed and parsed[0] in newest and newest[parsed[0]][1] > parsed[1]:
            out[key] = newest[parsed[0]][0]
    return out


def current_key(key):
    """The published key a lesson key now stands for (itself, or its newer revision)."""
    published = published_keys()
    return key if key in published else superseded_by([key], published).get(key, key)


def carry_progress(db, old, new):
    """Move every learner's progress on an old revision to its replacement."""
    for row in db.query(OnaTiliProgress).filter_by(lesson_key=old).all():
        target = db.get(OnaTiliProgress, (row.user_id, new))
        if target is None:
            db.add(OnaTiliProgress(user_id=row.user_id, lesson_key=new, completed_at=row.completed_at,
                                best_score_pct=row.best_score_pct, attempts=row.attempts,
                                xp_earned=row.xp_earned))
        else:
            done = [d for d in (target.completed_at, row.completed_at) if d is not None]
            target.completed_at = min(done) if done else None
            target.best_score_pct = max(target.best_score_pct, row.best_score_pct)
            target.attempts += row.attempts
            target.xp_earned += row.xp_earned
        db.delete(row)
        db.flush()


def import_lessons(db):
    """Insert missing Ona tili rows; existing rows must match exactly.

    A reviewed revision (…-r2) replaces its older row (…-r1): the old row is
    kept for past attempts and answers but moved off its sequence number, and
    every learner's progress on it moves to the new key, so nobody loses a
    completed lesson. Caller owns the transaction. Never touches answers or any
    other subject's tables. Returns the number of lesson and question rows inserted.
    """
    if not set(OnaTiliBase.metadata.tables) <= set(inspect(db.get_bind()).get_table_names()):
        raise ValueError("ona_tili_schema_migration_required")
    lessons_expected, questions_expected = expected_rows()
    existing_lessons = {row.key: row for row in db.query(OnaTiliLesson).all()}
    retired = superseded_by(set(existing_lessons) - set(lessons_expected), lessons_expected)
    if set(existing_lessons) - set(lessons_expected) - set(retired):
        raise ValueError("ona_tili_unknown_content_requires_review")
    for key in retired:
        row = existing_lessons[key]
        if row.sequence > 0:
            # Frees (subject, grade, sequence) for the new revision.
            row.sequence = -(row.revision * 100000 + row.sequence)
    db.flush()
    inserted = 0
    for model, expected in ((OnaTiliLesson, lessons_expected), (OnaTiliAssessment, questions_expected)):
        existing = {row.key: row for row in db.query(model).all()}
        unknown = set(existing) - set(expected)
        if model is OnaTiliAssessment:
            unknown = {k for k in unknown if existing[k].lesson_key not in retired}
        else:
            unknown -= set(retired)
        if unknown:
            raise ValueError("ona_tili_unknown_content_requires_review")
        for key, fields in expected.items():
            row = existing.get(key)
            if row is None:
                db.add(model(**deepcopy(fields)))
                inserted += 1
            elif any(getattr(row, name) != value for name, value in fields.items()):
                raise ValueError("ona_tili_existing_content_requires_review")
        db.flush()
    for old, new in retired.items():
        carry_progress(db, old, new)
    return inserted


def expected_rows(keep=lambda row: row):
    """Every lesson and question row exactly as the committed files define them.

    `keep` can shrink each row as it is built (the coverage check keeps digests),
    so the whole course is never held in memory for that check.
    """
    lessons_out, questions_out = {}, {}
    for document in load_course():
        lessons_out[document["key"]] = keep(dict(
            key=document["key"], subject=SUBJECT, grade=document["grade"],
            sequence=document["sequence"], revision=document["revision"],
            topic_id=document["topic_id"], content_sha256=fingerprint(document),
            title=document["title"], content=document["content"],
        ))
        for number, q in enumerate(document["assessments"]):
            questions_out[q["key"]] = keep(dict(
                key=q["key"], lesson_key=document["key"], order_index=number,
                response_kind=q["response_kind"], public_prompt=q["public"],
                grading_spec=q["grading_spec"], source_refs=q["source_refs"],
            ))
    return lessons_out, questions_out
