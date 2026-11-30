"""A subject's first lesson teaches the subject, not a list of scientists.

Owner decision, 2026-11-30: when a learner opens a subject, the first lesson
must be "what does this subject study" with everyday examples, Duolingo
style. The textbook's history and scientist sections (names, institutes,
years) stay in the course, but move to a separate short lesson at the end of
the same chapter, and that lesson never blocks the next one.

Like ``services/lab_policy.py`` this is presentation only, on the published
app routes (the same session flag). Reviewed lesson files, imported rows and
learner progress are untouched, so emptying ``SPLITS`` and ``OPTIONAL``
restores the textbook order.

* ``SPLITS``: a first lesson that mixes both. Its scientist cards and the
  questions about them are served as a separate lesson, ``<key>~olimlar``.
  The main lesson keeps the rest. A question only moves together with the
  cards that teach it.
* ``OPTIONAL``: a whole lesson that is history/scientists. It is listed at
  the end of its chapter and does not block later lessons.

The separate lesson has no progress row of its own (those rows reference real
lessons). Its completion is a passed attempt of it, or an earlier attempt of
the whole lesson that already contained its questions.
"""

from functools import lru_cache

PART = "~olimlar"
PART_TITLE = "Fan rivojiga hissa qo‘shgan olimlar"
PART_XP = 10

# base lesson key -> what the main (first) lesson keeps. Everything else of
# that lesson moves to the ``~olimlar`` lesson. Cards are 0-based positions in
# the reviewed lesson; questions are the reviewed question keys.
SPLITS = {
    # Kimyo 7, §1: what chemistry studies, then Dalton/Mendeleyev/Butlerov and
    # eleven Uzbek chemists with their institutes.
    "chemistry-7-p01-r1": dict(
        cards=(0, 1),
        questions=("chemistry-7-p01-r1-q01", "chemistry-7-p01-r1-q10"),
    ),
    # Kimyo 10, §1: Wöhler and "match the scientist to the product" open the
    # lesson; the organic chemistry itself follows.
    "chemistry-10-p01-r1": dict(
        cards=(2, 3, 4, 5, 6, 7),
        questions=(
            "chemistry-10-p01-r1-q03", "chemistry-10-p01-r1-q04",
            "chemistry-10-p01-r1-q07", "chemistry-10-p01-r1-q08",
            "chemistry-10-p01-r1-q09", "chemistry-10-p01-r1-q10",
            "chemistry-10-p01-r1-q11",
        ),
    ),
    # Biologiya 5, §1: the branches of biology stay; "Biologiya tabiat va
    # tadqiqotda" and "Yurtimiz olimlari" (with the nature question taught on
    # the same card) move.
    "biology-5-paragraph-1-v1": dict(
        cards=(0, 1, 2),
        questions=tuple(f"p1-q{i}" for i in range(1, 10)),
    ),
    # Biologiya 8, §1: Hippocrates, Ibn Sino and Zufarov move; the card on
    # Zufarov also teaches vaccination, so its question moves with it.
    "biology-8-paragraph-1-v1": dict(
        cards=(0, 4),
        questions=("p1-q1", "p1-q2", "p1-q7"),
    ),
}

# Fizika 6: §2 "Fizika taraqqiyoti tarixidan" and §3 "... O‘zbekistonda fizika
# taraqqiyoti" sit between §1 and the rest of the introduction. Each optional
# lesson -> the lesson it is listed after; it opens once that one is done.
OPTIONAL = {
    "physics-6-section-2-r1": "physics-6-section-7-r1",
    "physics-6-section-3-r1": "physics-6-section-7-r1",
}


def active(db):
    from services.lab_policy import FLAG
    return bool(db.info.get(FLAG))


def part_key(base):
    return base + PART


def split_base(key):
    """``(base, part)``: part is "olimlar" for the separate lesson, "main" for a
    split first lesson and None for every other lesson."""
    if key.endswith(PART) and key[: -len(PART)] in SPLITS:
        return key[: -len(PART)], "olimlar"
    return key, ("main" if key in SPLITS else None)


def keeps(base, part, card_index=None, question_key=None):
    spec = SPLITS[base]
    if card_index is not None:
        inside = card_index in spec["cards"]
    else:
        inside = question_key in spec["questions"]
    return inside if part == "main" else not inside


def split_content(base, part, content):
    """The teaching cards of one part; other sections stay with the main part."""
    cards = [c for i, c in enumerate(content.get("cards", [])) if keeps(base, part, card_index=i)]
    if part == "main":
        return dict(content, cards=cards)
    return dict(content, cards=cards, formulas=[], examples=[], reflections=[],
                xp_reward=PART_XP)


def is_part(key):
    return split_base(key)[1] == "olimlar"


def v2_snapshot(base, part, content, assessments):
    """The issued content and questions of one part of a v2 lesson."""
    if part is None:
        return content, assessments
    return split_content(base, part, content), [
        a for a in assessments if keeps(base, part, question_key=a["key"])
    ]


def v2_sessions(db, uid, kind, base, exclude=None):
    from services.models import StudySession
    rows = db.query(
        StudySession.id, StudySession.scope, StudySession.questions, StudySession.response
    ).filter(
        StudySession.user_id == uid, StudySession.kind == kind,
        StudySession.scope.in_([base, part_key(base)]),
        StudySession.completed_at.isnot(None),
    )
    return [
        (scope, [a["key"] for a in (questions or {}).get("assessments", [])], response)
        for sid, scope, questions, response in rows if sid != exclude
    ]


def v2_part_entries(db, uid, kind, entries):
    """Catalog entries of the separate scientists lessons of these lessons."""
    if not active(db):
        return []
    result = []
    for entry in entries:
        if entry["key"] not in SPLITS:
            continue
        sessions = v2_sessions(db, uid, kind, entry["key"])
        done = part_completed(sessions, entry["key"])
        best = max((r.get("score_pct", 0) for scope, _, r in sessions
                    if scope == part_key(entry["key"]) and isinstance(r, dict)), default=0)
        result.append(dict(
            entry, key=part_key(entry["key"]), title=PART_TITLE, best_score_pct=best,
            state="completed" if done else (
                "available" if entry["state"] == "completed" else "locked"),
        ))
    return result


def arrange(lessons, key_of):
    """One chapter's lessons in presentation order: an OPTIONAL lesson right
    after its anchor, a scientists part at the end of the chapter."""
    keys = {key_of(lesson) for lesson in lessons}
    moved = [l for l in lessons if is_part(key_of(l))
             or (key_of(l) in OPTIONAL and OPTIONAL[key_of(l)] in keys)]
    if not moved:
        return lessons
    result = [l for l in lessons if l not in moved]
    for lesson in moved:
        key = key_of(lesson)
        if key in OPTIONAL:
            after = OPTIONAL[key]
            index = next(i for i, l in enumerate(result) if key_of(l) == after)
            # Keep several lessons with one anchor in their textbook order.
            while index + 1 < len(result) and OPTIONAL.get(key_of(result[index + 1])) == after:
                index += 1
            result.insert(index + 1, lesson)
    result += [l for l in moved if is_part(key_of(l))]
    return result


def optional_state(db, key, done, states):
    """State of an OPTIONAL lesson; None when the policy does not apply."""
    if not active(db) or key not in OPTIONAL:
        return None
    if done:
        return "completed"
    return "available" if states.get(OPTIONAL[key]) == "completed" else "locked"


# Biology lessons are integer SkillLesson rows. Their scientists part is
# presented as lesson ``-id`` and recorded as StudySession kind "olimlar".
BIO_KIND = "olimlar"


@lru_cache(maxsize=1)
def _bio_manifests():
    from services.curriculum_validation import load_lesson_set
    return {l["key"]: l for l in load_lesson_set() if l["key"] in SPLITS}


def bio_content_key(db, lesson_id):
    """Reviewed content key of a split Biology lesson, otherwise None."""
    if not active(db):
        return None
    from services.models import CurriculumLessonSource
    source = db.get(CurriculumLessonSource, lesson_id)
    key = source.content_key if source else None
    return key if key in SPLITS and key in _bio_manifests() else None


def bio_question_keys(db, lesson_id, content_key):
    """SkillQuestion id -> reviewed question key; the importer keeps the
    reviewed question order in ``order_index``."""
    from services.models import SkillQuestion
    ids = [row[0] for row in db.query(SkillQuestion.id)
           .filter(SkillQuestion.lesson_id == lesson_id)
           .order_by(SkillQuestion.order_index)]
    keys = [q["key"] for q in _bio_manifests()[content_key]["questions"]]
    if len(ids) != len(keys):
        raise ValueError("biology_split_question_count_mismatch")
    return dict(zip(ids, keys))


def bio_split(db, lesson_id, content_key, part, theory, questions):
    """Theory cards and issued questions (dicts with "id") of one part."""
    keys = bio_question_keys(db, lesson_id, content_key)
    cards = [c for i, c in enumerate(theory) if keeps(content_key, part, card_index=i)]
    return cards, [q for q in questions if keeps(content_key, part, question_key=keys[q["id"]])]


def bio_sessions(db, uid, lesson_id, content_key, exclude=None):
    from services.models import StudySession
    keys = bio_question_keys(db, lesson_id, content_key)
    rows = db.query(
        StudySession.id, StudySession.kind, StudySession.questions, StudySession.response
    ).filter(
        StudySession.user_id == uid, StudySession.kind.in_(["lesson", BIO_KIND]),
        StudySession.scope == str(lesson_id), StudySession.completed_at.isnot(None),
    )
    return [
        (content_key if kind == "lesson" else part_key(content_key),
         [keys.get(q.get("id")) for q in questions or [] if isinstance(q, dict)], response)
        for sid, kind, questions, response in rows if sid != exclude
    ]


def bio_part_node(db, uid, lesson_id, order_index, base_done):
    """Tree node of a split Biology lesson's scientists part, or None."""
    content_key = bio_content_key(db, lesson_id)
    if content_key is None:
        return None
    sessions = bio_sessions(db, uid, lesson_id, content_key)
    done = part_completed(sessions, content_key)
    best = max((r.get("score_pct", 0) for scope, _, r in sessions
                if scope == part_key(content_key) and isinstance(r, dict)), default=None)
    stars = 0 if best is None else 3 if best >= 90 else 2 if best >= 80 else 1 if best >= 60 else 0
    return {
        "id": -lesson_id, "slug": part_key(content_key),
        "title_uz": PART_TITLE, "title_ru": PART_TITLE, "title_en": PART_TITLE,
        "order_index": order_index, "xp_reward": PART_XP,
        "status": "completed" if done else ("unlocked" if base_done else "locked"),
        "stars": stars, "best_score_pct": best,
    }


def bio_add_parts(db, uid, tree):
    """Close each chapter with the scientists part of its split first lesson.
    The part never blocks a lesson or the chapter checkpoint."""
    if tree.get("grade") is None:
        return tree
    for unit in tree.get("units", []):
        parts = [bio_part_node(db, uid, l["id"], l["order_index"], l["status"] == "completed")
                 for l in unit["lessons"] if l["id"] > 0]
        unit["lessons"] = unit["lessons"] + [p for p in parts if p]
    return tree


def part_completed(sessions, base):
    """Completed sessions of this learner: the part's own passed attempt, or an
    earlier whole-lesson attempt that already asked its questions."""
    for scope, questions, response in sessions:
        if not isinstance(response, dict):
            continue
        if scope == part_key(base) and response.get("passed"):
            return True
        if scope == base and response.get("passed") and any(
            not keeps(base, "main", question_key=key) for key in questions
        ):
            return True
    return False
