"""Matematika runtime: the v2 attempt contract over Matematika's own tables.

Same public contract as the other reviewed subjects (catalog, start, answer,
complete under /v2/matematika), so the app reuses its lesson screen. Answers
are graded exactly by services.math_answers: 1/2 = 0,5 = 2/4, and 2(a+3) =
2a+6. The authenticated account owns every operation; expected answers and
solutions are only returned after an answer is submitted.
"""

import os
from copy import deepcopy
from datetime import timedelta

from fastapi import HTTPException
from sqlalchemy import inspect, update
from sqlalchemy.exc import IntegrityError

from services import math_answers
from services.math_curriculum import KEY, SUBJECT, fingerprint, load_course, public_book, repair_tex
from services.math_models import MathAnswer, MathAssessment, MathBase, MathLesson, MathProgress
from services.models import StudyEvent, StudySession, User
from services.study import aware, iso_utc, record_activity, utcnow

KIND = "math_v1"
SESSION_PREFIX = "m1"
FORMAT_ERRORS = {
    "not_a_number": "Javobni son ko‘rinishida yozing, masalan: 12, 0,75, 3/4 yoki 2 1/3.",
    "invalid_expression": "Ifodani tekshiring: ko‘paytirish uchun *, bo‘lish uchun / va qavslardan foydalaning.",
    "unknown_symbol": "Faqat topshiriqdagi harflardan foydalaning.",
    "too_long": "Javob juda uzun. Qisqaroq yozing.",
    "division_by_zero": "Nolga bo‘lish mumkin emas.",
    "answer_required": "Javobni kiriting.",
}


def release_enabled() -> bool:
    """MATH_RELEASE=true publishes Matematika; unset keeps it fully hidden."""
    return os.getenv("MATH_RELEASE", "").strip().lower() == "true"


def preview_gate(db):
    url = db.get_bind().url
    local = url.get_backend_name() == "sqlite" or (
        url.get_backend_name() == "postgresql"
        and url.host in {"localhost", "127.0.0.1", "::1"}
        and "staging" in (url.database or "")
    )
    if (
        os.getenv("MATH_PREVIEW_ENABLED", "").lower() != "true"
        or os.getenv("ENVIRONMENT", "development") not in {"development", "test"}
        or not local
    ):
        raise HTTPException(404, "math_preview_disabled")
    if not set(MathBase.metadata.tables) <= set(inspect(db.get_bind()).get_table_names()):
        raise HTTPException(503, "math_schema_not_installed")


def published_keys():
    """Lesson keys this code publishes; newer imported rows stay unseen."""
    return {d["key"] for d in load_course()}


def lessons(db, grade):
    return (
        db.query(MathLesson)
        .filter(MathLesson.subject == SUBJECT, MathLesson.grade == grade,
                MathLesson.key.in_(published_keys()))
        .order_by(MathLesson.sequence)
        .all()
    )


def catalog(db, uid, grade):
    rows = lessons(db, grade)
    if not rows:
        raise HTTPException(404, "grade_not_available")
    progress = {p.lesson_key: p for p in db.query(MathProgress).filter_by(user_id=uid)}
    expected = sum(1 for d in load_course() if d["grade"] == grade)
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
    answers = {a.assessment_key: a.response for a in db.query(MathAnswer).filter_by(session_id=row.id)}
    return {
        "assessment_version": 2,
        "attempt_id": row.id,
        "lesson_key": row.scope,
        "expires_at": iso_utc(aware(row.started_at) + timedelta(hours=24)),
        "title": snap["title"],
        "content": repair_tex(snap["content"]),
        # Explicit allowlist: never the grading spec, expected answer or solution.
        "questions": [
            dict(key=q["key"], response_kind=q["kind"], **repair_tex(q["public"]), source_refs=q["source_refs"])
            for q in snap["assessments"]
        ],
        "answers": repair_tex(answers),
        "result": row.response,
    }


def start(db, uid, key, request_id):
    sid = f"{SESSION_PREFIX}:{uid}:{request_id}"
    if db.get(StudySession, sid):
        row = get_session(db, uid, sid)
        if row.scope != key:
            raise HTTPException(409, "request_id_reused_for_different_lesson")
        return public_attempt(db, row)
    lesson = db.get(MathLesson, key) if key in published_keys() else None
    if not lesson or lesson.subject != SUBJECT:
        raise HTTPException(404, "lesson_not_found")
    state = next((l["state"] for l in catalog(db, uid, lesson.grade)["lessons"] if l["key"] == key), "locked")
    if state == "locked":
        raise HTTPException(403, "finish_previous_lesson")
    if db.get(User, uid) is None:
        raise HTTPException(404, "user_not_found")
    questions = db.query(MathAssessment).filter_by(lesson_key=key).order_by(MathAssessment.order_index).all()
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


def display_answer(answer) -> str:
    """The expected answer as the textbook writes it: 3/4 as a fraction,
    0.75 as 0,75, 1500000 as 1 500 000, with its unit."""
    value = answer["value"].strip()
    if answer["type"] == "expression":
        text = "$" + value.replace("**", "^").replace("*", r" \cdot ") + "$"
    else:
        parts = value.split(" ")
        mixed = len(parts) == 2 and "/" in parts[1] and parts[0].lstrip("-").isdigit()
        if "/" in value and (mixed or len(parts) == 1):
            whole = parts[0] if mixed else ""
            top, bottom = (parts[1] if mixed else value).split("/")
            sign = "-" if top.startswith("-") else ""
            text = "$" + sign + whole + r"\frac{" + top.lstrip("-") + "}{" + bottom + "}$"
        else:
            number = value.replace(" ", "")
            whole, _, fraction = number.partition(".")
            sign = "−" if whole.startswith("-") else ""
            digits = whole.lstrip("-")
            grouped = digits if len(digits) <= 4 else f"{int(digits):,}".replace(",", " ")
            text = sign + grouped + ("," + fraction if fraction else "")
    unit = answer.get("unit")
    return text + ((" " if unit != "%" else "") + unit if unit else "")


def grade(spec, answer) -> str:
    """Return a feedback code: correct, incorrect, or a format problem."""
    if spec["kind"] == "choice":
        choice = answer.get("choice_id")
        if choice not in spec["choice_ids"]:
            return "answer_required"
        return "correct" if choice == spec["expected_choice"] else "incorrect"
    value = (answer.get("value") or "").strip()
    if not value:
        return "answer_required"
    correct, reason = math_answers.grade(spec["answer"], value)
    return reason if not correct else "correct"


def submit(db, uid, sid, key, answer):
    row = get_session(db, uid, sid, lock=True)
    digest = fingerprint(answer)
    old = db.get(MathAnswer, (sid, key))
    if old:
        if old.fingerprint != digest:
            raise HTTPException(409, "answer_already_submitted")
        db.commit()
        return repair_tex(old.response)
    if row.completed_at:
        raise HTTPException(409, "attempt_already_completed")
    done = {a.assessment_key for a in db.query(MathAnswer).filter_by(session_id=sid)}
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
        "solution": deepcopy(spec["solution"]),
        "source_refs": q["source_refs"],
    }
    # The right answer is shown only after an answer was submitted, as the
    # lesson screen does for every subject.
    if spec["kind"] == "choice":
        options = {o["id"]: o["label"] for o in q["public"]["options"]}
        result["correct_answer"] = options[spec["expected_choice"]]
    else:
        result["correct_answer"] = display_answer(spec["answer"])
    result = repair_tex(result)
    db.add(MathAnswer(session_id=sid, assessment_key=key, fingerprint=digest, response=result))
    db.commit()
    return result


def review(db, uid, sid, key, answer):
    """Re-check a question the learner missed, for the end-of-lesson review round.

    Nothing is recorded: the first answer stays the graded one, so the score,
    progress and XP are unchanged. Only a question answered wrongly can be
    reviewed, after its correct answer was already shown.
    """
    row = get_session(db, uid, sid)
    old = db.get(MathAnswer, (sid, key))
    if old is None:
        raise HTTPException(409, "answer_before_review")
    if old.response.get("is_correct"):
        raise HTTPException(409, "review_only_missed_questions")
    q = next(q for q in row.questions["assessments"] if q["key"] == key)
    spec = q["grading_spec"]
    code = grade(spec, answer)
    if code in FORMAT_ERRORS:
        raise HTTPException(422, {"code": code, "feedback": FORMAT_ERRORS[code]})
    return repair_tex({
        "assessment_version": 2,
        "assessment_key": key,
        "review": True,
        "is_correct": code == "correct",
        "code": code,
        "feedback": spec["feedback"]["correct" if code == "correct" else "incorrect"],
        "correct_answer": (
            {o["id"]: o["label"] for o in q["public"]["options"]}[spec["expected_choice"]]
            if spec["kind"] == "choice" else display_answer(spec["answer"])
        ),
        "solution": deepcopy(spec["solution"]),
        "source_refs": q["source_refs"],
    })


def complete(db, uid, sid):
    row = get_session(db, uid, sid, lock=True)
    if row.response is not None:
        db.commit()
        return row.response
    responses = db.query(MathAnswer).filter_by(session_id=sid).all()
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
    progress = db.get(MathProgress, (uid, lesson_key))
    if progress is None:
        progress = MathProgress(user_id=uid, lesson_key=lesson_key, attempts=0, best_score_pct=0, xp_earned=0)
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
    """math-5-p1-35-r2 -> (math-5-p1-35, 2); None for anything else."""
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
    for row in db.query(MathProgress).filter_by(lesson_key=old).all():
        target = db.get(MathProgress, (row.user_id, new))
        if target is None:
            db.add(MathProgress(user_id=row.user_id, lesson_key=new, completed_at=row.completed_at,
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
    """Insert missing Matematika rows; existing rows must match exactly.

    A reviewed revision (…-r2) replaces its older row (…-r1): the old row is
    kept for past attempts and answers but moved off its sequence number, and
    every learner's progress on it moves to the new key, so nobody loses a
    completed lesson. Caller owns the transaction. Never touches answers or any
    other subject's tables. Returns the number of lesson and question rows inserted.
    """
    if not set(MathBase.metadata.tables) <= set(inspect(db.get_bind()).get_table_names()):
        raise ValueError("math_schema_migration_required")
    lessons_expected, questions_expected = expected_rows()
    existing_lessons = {row.key: row for row in db.query(MathLesson).all()}
    retired = superseded_by(set(existing_lessons) - set(lessons_expected), lessons_expected)
    if set(existing_lessons) - set(lessons_expected) - set(retired):
        raise ValueError("math_unknown_content_requires_review")
    for key in retired:
        row = existing_lessons[key]
        if row.sequence > 0:
            # Frees (subject, grade, sequence) for the new revision.
            row.sequence = -(row.revision * 100000 + row.sequence)
    db.flush()
    inserted = 0
    for model, expected in ((MathLesson, lessons_expected), (MathAssessment, questions_expected)):
        existing = {row.key: row for row in db.query(model).all()}
        unknown = set(existing) - set(expected)
        if model is MathAssessment:
            unknown = {k for k in unknown if existing[k].lesson_key not in retired}
        else:
            unknown -= set(retired)
        if unknown:
            raise ValueError("math_unknown_content_requires_review")
        for key, fields in expected.items():
            row = existing.get(key)
            if row is None:
                db.add(model(**deepcopy(fields)))
                inserted += 1
            elif any(getattr(row, name) != value for name, value in fields.items()):
                raise ValueError("math_existing_content_requires_review")
        db.flush()
    for old, new in retired.items():
        carry_progress(db, old, new)
    return inserted


def expected_rows():
    """Every lesson and question row exactly as the committed files define them."""
    lessons_out, questions_out = {}, {}
    for document in load_course():
        lessons_out[document["key"]] = dict(
            key=document["key"], subject=SUBJECT, grade=document["grade"],
            sequence=document["sequence"], revision=document["revision"],
            topic_id=document["topic_id"], content_sha256=fingerprint(document),
            title=document["title"], content=document["content"],
        )
        for number, q in enumerate(document["assessments"]):
            questions_out[q["key"]] = dict(
                key=q["key"], lesson_key=document["key"], order_index=number,
                response_kind=q["response_kind"], public_prompt=q["public"],
                grading_spec=q["grading_spec"], source_refs=q["source_refs"],
            )
    return lessons_out, questions_out
