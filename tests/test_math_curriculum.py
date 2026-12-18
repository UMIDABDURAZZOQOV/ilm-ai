"""Matematika: loader, exact grading, attempt rules and the release switch."""

from uuid import uuid4

import pytest
from fastapi import HTTPException

from test_release_hardening import setup as setup  # noqa: F401,PLC0414 - pytest fixture export
from tests.test_reviewed_mobile_release import released  # noqa: F401
from tests.test_integrated_beta import beta_api  # noqa: F401

from services import beta_curriculum, math_runtime
from services.math_curriculum import load_course, repair_tex
from services.math_models import MathAnswer, MathBase, MathLesson, MathProgress
from services.models import StudySession, User


def correct_answer(q):
    spec = q["grading_spec"]
    if spec["kind"] == "choice":
        return {"choice_id": spec["expected_choice"]}
    return {"value": spec["answer"]["value"]}


@pytest.fixture
def math_db(setup):  # noqa: F811
    _, factory = setup
    with factory() as db:
        MathBase.metadata.create_all(db.get_bind())
        assert math_runtime.import_lessons(db) > 0
        db.commit()
    return factory


def first_keys(grade=5, count=2):
    return [d["key"] for d in load_course() if d["grade"] == grade][:count]


def test_loader_keeps_answers_private_and_numbers_lessons_in_book_order():
    documents = load_course()
    grade5 = [d for d in documents if d["grade"] == 5]
    assert [d["sequence"] for d in grade5] == list(range(1, len(grade5) + 1))
    assert grade5[0]["key"].startswith("math-5-p1-01-r")
    assert len(grade5) >= 78
    for document in documents:
        for q in document["assessments"]:
            text = str(q["public"])
            assert "grading_spec" not in q["public"] and "solution" not in text
            if q["response_kind"] == "math_value":
                assert q["grading_spec"]["answer"]["value"] not in ("", None)
                assert "answer" not in q["public"]
            else:
                assert "expected_choice" not in text
        refs = document["content"]["source_refs"]
        assert refs and all(r["chapter_id"] == document["content"]["chapter"]["id"] for r in refs)


@pytest.mark.parametrize("given,expected", [
    ("0,5", True), ("0.5", True), ("2/4", True), ("1/2", True), ("1/3", False),
])
def test_number_answers_are_compared_exactly(given, expected):
    spec = {"kind": "math_value", "answer": {"type": "number", "value": "1/2"}}
    assert math_runtime.grade(spec, {"value": given}) == ("correct" if expected else "incorrect")


def test_expression_and_format_codes():
    spec = {"kind": "math_value", "answer": {"type": "expression", "value": "2*(a+3)", "variables": ["a"]}}
    assert math_runtime.grade(spec, {"value": "2a+6"}) == "correct"
    assert math_runtime.grade(spec, {"value": "2a+5"}) == "incorrect"
    assert math_runtime.grade(spec, {"value": "2b+6"}) == "unknown_symbol"
    assert math_runtime.grade(spec, {"value": "__import__('os')"}) == "invalid_expression"
    assert math_runtime.grade(spec, {"value": "  "}) == "answer_required"
    number = {"kind": "math_value", "answer": {"type": "number", "value": "12"}}
    assert math_runtime.grade(number, {"value": "o‘n ikki"}) == "not_a_number"


@pytest.mark.parametrize("given,expected", [
    ("к/7", "correct"),   # Cyrillic k on a Russian keyboard
    ("k:7=", "correct"),  # notebook style with a trailing equals sign
    ("k ÷ 7 =", "correct"),
    ("7/к", "incorrect"),
    ("к/7=8", "invalid_expression"),
])
def test_expression_accepts_cyrillic_letters_and_trailing_equals(given, expected):
    spec = {"kind": "math_value", "answer": {"type": "expression", "value": "k/7", "variables": ["k"]}}
    assert math_runtime.grade(spec, {"value": given}) == expected


def test_lessons_unlock_in_order_and_xp_is_awarded_once(math_db):
    first, second = first_keys()
    with math_db() as db:
        states = {l["key"]: l["state"] for l in math_runtime.catalog(db, 1, 5)["lessons"]}
        assert states[first] == "available" and states[second] == "locked"
        with pytest.raises(HTTPException) as locked:
            math_runtime.start(db, 1, second, str(uuid4()))
        assert locked.value.status_code == 403

    def run_lesson(right=True):
        with math_db() as db:
            attempt = math_runtime.start(db, 1, first, str(uuid4()))
            assert "grading_spec" not in str(attempt)
            questions = db.get(StudySession, attempt["attempt_id"]).questions["assessments"]
            for q in questions:
                answer = correct_answer(q) if right else (
                    {"choice_id": next(i for i in q["grading_spec"]["choice_ids"]
                                       if i != q["grading_spec"]["expected_choice"])}
                    if q["grading_spec"]["kind"] == "choice" else {"value": "999999"})
                result = math_runtime.submit(db, 1, attempt["attempt_id"], q["key"], answer)
                assert result["is_correct"] is right
                assert result["solution"]
            return math_runtime.complete(db, 1, attempt["attempt_id"])

    failed = run_lesson(right=False)
    assert failed["passed"] is False and failed["xp_awarded"] == 0
    passed = run_lesson()
    assert passed["passed"] is True and passed["xp_awarded"] == 20
    again = run_lesson()
    assert again["xp_awarded"] == 0
    with math_db() as db:
        assert db.get(User, 1).xp_total == 20
        assert db.get(MathProgress, (1, first)).attempts == 3
        states = {l["key"]: l["state"] for l in math_runtime.catalog(db, 1, 5)["lessons"]}
        assert states[first] == "completed" and states[second] == "available"
        # Another learner's progress is untouched.
        assert db.query(MathProgress).filter_by(user_id=2).count() == 0


def test_format_errors_are_not_recorded_and_answers_go_in_order(math_db):
    first = first_keys(count=1)[0]
    with math_db() as db:
        attempt = math_runtime.start(db, 1, first, str(uuid4()))
        questions = db.get(StudySession, attempt["attempt_id"]).questions["assessments"]
        typed = next(q for q in questions if q["grading_spec"]["kind"] == "math_value")
        for q in questions[: questions.index(typed)]:
            math_runtime.submit(db, 1, attempt["attempt_id"], q["key"], correct_answer(q))
        with pytest.raises(HTTPException) as bad:
            math_runtime.submit(db, 1, attempt["attempt_id"], typed["key"], {"value": "abc"})
        assert bad.value.status_code == 422 and bad.value.detail["code"] == "not_a_number"
        assert db.get(MathAnswer, (attempt["attempt_id"], typed["key"])) is None
        later = questions[questions.index(typed) + 1]
        with pytest.raises(HTTPException) as order:
            math_runtime.submit(db, 1, attempt["attempt_id"], later["key"], correct_answer(later))
        assert order.value.status_code == 409
        with pytest.raises(HTTPException) as other:
            math_runtime.submit(db, 2, attempt["attempt_id"], typed["key"], correct_answer(typed))
        assert other.value.status_code == 404


def test_import_refuses_changed_content(math_db):
    with math_db() as db:
        assert math_runtime.import_lessons(db) == 0  # idempotent
        row = db.get(MathLesson, first_keys(count=1)[0])
        row.title = "boshqa"
        db.flush()
        with pytest.raises(ValueError, match="math_existing_content_requires_review"):
            math_runtime.import_lessons(db)
        db.rollback()


def test_release_switch_controls_the_subject_list(monkeypatch):
    monkeypatch.delenv("MATH_RELEASE", raising=False)
    beta_curriculum.sync_math_release()
    assert "matematika" not in beta_curriculum.SUBJECTS
    monkeypatch.setenv("MATH_RELEASE", "true")
    beta_curriculum.sync_math_release()
    try:
        assert "matematika" in beta_curriculum.ADAPTERS
        book = beta_curriculum.book("matematika", 5)
        assert book["chapters"][0]["title"] == "Natural sonlar"
    finally:
        monkeypatch.delenv("MATH_RELEASE")
        beta_curriculum.sync_math_release()
        beta_curriculum.book.cache_clear()
    assert "matematika" not in beta_curriculum.SUBJECTS


def test_preview_is_closed_without_its_flag(math_db, monkeypatch):
    monkeypatch.delenv("MATH_PREVIEW_ENABLED", raising=False)
    with math_db() as db:
        with pytest.raises(HTTPException) as closed:
            math_runtime.preview_gate(db)
        assert closed.value.status_code == 404


def test_released_api_lists_and_runs_math_and_fails_closed_without_rows(released, monkeypatch, request):  # noqa: F811
    """Whole /mobile flow, as the app calls it, once MATH_RELEASE is on."""
    from services import reviewed_mobile_release

    monkeypatch.setenv("MATH_RELEASE", "true")
    beta_curriculum.sync_math_release()
    reviewed_mobile_release.expected_checks.cache_clear()

    def restore():
        monkeypatch.delenv("MATH_RELEASE", raising=False)
        beta_curriculum.sync_math_release()
        reviewed_mobile_release.expected_checks.cache_clear()
        beta_curriculum.book.cache_clear()

    request.addfinalizer(restore)
    client, factory, account = released
    # Flag on but Matematika rows not imported yet: every /mobile request fails closed.
    with factory() as db:
        MathBase.metadata.create_all(db.get_bind())
    assert client.get("/mobile/skills/subjects").status_code == 503
    with factory() as db:
        math_runtime.import_lessons(db)
        db.commit()
    subjects = {s["slug"]: s for s in client.get("/mobile/skills/subjects").json()}
    assert subjects["matematika"]["available"] is True and 5 in subjects["matematika"]["grades"]
    tree = client.get(f"/mobile/skills/{account['user_id']}/tree", params={"subject": "matematika", "grade": 5})
    assert tree.status_code == 200, tree.text
    units = tree.json()["units"]
    assert units[0]["title_uz"] == "Natural sonlar"
    key = units[0]["lessons"][0]["assessment_key"]
    issued = client.post(f"/mobile/v2/matematika/lessons/{key}/start",
                         json={"assessment_version": 2, "request_id": str(uuid4())})
    assert issued.status_code == 200, issued.text
    payload = issued.json()
    assert "grading_spec" not in issued.text and "expected_choice" not in issued.text
    assert payload["content"]["cards"] and payload["questions"][0]["response_kind"] in {
        "concept_selection", "math_value"}
    with factory() as db:
        questions = db.get(StudySession, payload["attempt_id"]).questions["assessments"]
    for q in questions:
        answer = client.post(f"/mobile/v2/matematika/attempts/{payload['attempt_id']}/answers",
                             json={"assessment_version": 2, "assessment_key": q["key"],
                                   "answer": correct_answer(q)})
        assert answer.status_code == 200 and answer.json()["is_correct"] is True, answer.text
    result = client.post(f"/mobile/v2/matematika/attempts/{payload['attempt_id']}/complete",
                         json={"assessment_version": 2})
    assert result.status_code == 200 and result.json()["xp_awarded"] == 20, result.text
    profile = client.get(f"/mobile/skills/{account['user_id']}/profile").json()
    math_row = next(s for s in profile["subjects"] if s["slug"] == "matematika")
    assert math_row["completed"] == 1
    # The released grade 7 card whose "\times" lost its backslash to JSON is
    # served repaired through the real route (which re-reads the snapshot).
    seventh = client.post("/mobile/v2/matematika/lessons/math-7-p1-01-r1/start",
                          json={"assessment_version": 2, "request_id": str(uuid4())})
    assert seventh.status_code == 200, seventh.text
    card = seventh.json()["content"]["cards"][0]["body"]
    assert card.startswith("$12=3" + "\\" + "times4$") and "\t" not in card, card
    # Next grade imported ahead of its code: the app keeps working and hides it.
    with factory() as db:
        db.add(MathLesson(key="math-12-p1-01-r1", subject="matematika", grade=12, sequence=1,
                          revision=1, topic_id="math-12-p1-01-r1", content_sha256="0" * 64,
                          title="Kelajak darsi", content={"source_refs": []}))
        db.commit()
    later = client.get("/mobile/skills/subjects")
    assert later.status_code == 200, later.text
    math_now = next(s for s in later.json() if s["slug"] == "matematika")
    assert 12 not in math_now["grades"] and 7 in math_now["grades"]


def test_rows_imported_ahead_of_their_code_stay_unpublished(math_db, monkeypatch):
    """Next grade's rows can be imported before the code that publishes them."""
    from services import math_curriculum

    first = first_keys(count=1)[0]
    published = math_runtime.published_keys() - {first}
    monkeypatch.setattr(math_runtime, "published_keys", lambda: published)
    with math_db() as db:
        keys = [l["key"] for l in math_runtime.catalog(db, 1, 5)["lessons"]]
        assert first not in keys and keys
        with pytest.raises(HTTPException) as hidden:
            math_runtime.start(db, 1, first, str(uuid4()))
        assert hidden.value.status_code == 404
    assert math_curriculum  # the loader itself is unchanged


def test_tex_commands_eaten_by_json_escapes_are_restored_when_served():
    # A TeX command written with one backslash in JSON loses it to an escape.
    tab, form_feed, vertical_tab, backslash = "\t", "\f", "\x0b", "\\"
    assert repair_tex({"b": ["$12=3" + tab + "imes4$ va 5" + tab + "soni"]}) == {
        "b": ["$12=3" + backslash + "times4$ va 5" + tab + "soni"]
    }
    assert repair_tex("$$" + form_feed + "rac{1}{2}$$ va $" + vertical_tab + "ec a$") == (
        "$$" + backslash + "frac{1}{2}$$ va $" + backslash + "vec a$"
    )
    assert repair_tex("$$a=1\nb=2$$") == "$$a=1\nb=2$$"


def test_served_lessons_carry_no_control_characters_in_formulas():
    import re

    lost = re.compile("[\t\f\b\r\x0b]")

    def strings(value):
        if isinstance(value, dict):
            value = list(value.values())
        if isinstance(value, list):
            return [s for item in value for s in strings(item)]
        return [value] if isinstance(value, str) else []

    corrupted = []
    for document in load_course():
        parts = [document["content"], document["assessments"]]
        corrupted += [s for s in strings(parts) if lost.search(s)]
        for text in strings(repair_tex(parts)):
            for span in re.findall(r"\$\$.+?\$\$|\$.+?\$", text, re.S):
                assert not lost.search(span), (document["key"], span)
    # Frozen in the released rows: g7 ch1 lesson 1, card 1 ("$12=3" TAB "imes4$").
    # New lesson files are stopped by tools/validate.py instead.
    assert len(corrupted) <= 1, corrupted


def test_textbook_pictures_are_served_with_the_media_host(monkeypatch):
    from services.lesson_media import DEFAULT_MEDIA_BASE_URL, with_media_urls
    content = {"cards": [{"title": "t", "body": "b",
                          "figure": {"kind": "image", "src": "biologiya-9/p034-hujayra-shakllari.webp",
                                     "width": 1085, "height": 821},
                          "figures": [{"kind": "image", "src": "biologiya-9/p023-lishaynik.webp"},
                                      {"kind": "graph", "src": "not-an-image.webp"}]}]}
    served = with_media_urls(content)
    card = served["cards"][0]
    assert card["figure"]["src"] == DEFAULT_MEDIA_BASE_URL + "biologiya-9/p034-hujayra-shakllari.webp"
    assert card["figures"][0]["src"].startswith(DEFAULT_MEDIA_BASE_URL)
    assert card["figures"][1]["src"] == "not-an-image.webp"  # only image figures
    assert content["cards"][0]["figure"]["src"].startswith("biologiya-9/")  # stored rows untouched
    monkeypatch.setenv("MEDIA_BASE_URL", "https://cdn.example/ilm")
    assert with_media_urls(content)["cards"][0]["figure"]["src"] == \
        "https://cdn.example/ilm/biologiya-9/p034-hujayra-shakllari.webp"
    already = {"kind": "image", "src": "https://elsewhere.example/x.webp"}
    assert with_media_urls(already) == already


def test_two_book_grades_interleave_by_chapter_and_old_grades_keep_book_order(tmp_path, monkeypatch):
    from services import math_curriculum
    names = ["grade5/g5p2-ch07-a.json", "grade5/g5p1-ch01-a.json", "grade5/g5p1-ch06-a.json",
             "grade10/g10p2-ch01-a.json", "grade10/g10p1-ch00-a.json", "grade10/g10p1-ch02-a.json",
             "grade10/g10p1-ch01-a.json", "grade10/g10p2-ch02-a.json"]
    for name in names:
        (tmp_path / name).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / name).write_text("{}", encoding="utf-8")
    monkeypatch.setattr(math_curriculum, "DIRECTORY", tmp_path)
    order = [p.name for p in math_curriculum._files()]
    assert [n for n in order if n.startswith("g5")] == ["g5p1-ch01-a.json", "g5p1-ch06-a.json", "g5p2-ch07-a.json"]
    assert [n for n in order if n.startswith("g10")] == [
        "g10p1-ch00-a.json", "g10p1-ch01-a.json", "g10p2-ch01-a.json",
        "g10p1-ch02-a.json", "g10p2-ch02-a.json"]


@pytest.mark.parametrize("text, true", [
    (r"$720 = 2^4 \cdot 3^2 \cdot 5$", True),
    ("$720 = 2 * 360 = 4 * 180$", True),
    (r"$\frac{3}{4} + \frac{1}{4} = 1$", True),
    ("$1 000 000 = 1000 * 1000$", True),
    ("$0,5 = 1/2$", True),
    (r"$180^\circ - 60^\circ = 120^\circ$", True),
    ("$12 : 3 = 4$", True),
    ("$720 = 2 * 361$", False),       # false arithmetic proves nothing
    ("$720 = 2 * 360 = 4 * 181$", False),
    ("$2x + 1 = 7$", False),          # letters are not evaluated
    ("$9^9^9 = 1$", False),           # huge powers are refused, not computed
    ("$1/0 = 1$", False),
    ("$5 > 3$", False),
    # Written as prose, without $...$:
    ("Demak 720 = 2 · 360 bo‘ladi.", True),
    ("2⁴ · 3² · 5 = 720", True),
    ("2⁴ · 3² · 5 = 721", False),
    ("Avval 720 : 2 = 360, keyin 360 : 2 = 181.", True),  # the first is true
    ("Javob 16 ta.", False),
])
def test_tutor_equalities_are_checked_exactly(text, true):
    from services.math_answers import checked_equality_spans
    assert bool(checked_equality_spans(text)) is true


def test_math_tutor_may_state_numbers_only_from_evidence_or_true_equalities():
    from services.nvidia_explanations import supported_numbers
    import re as _re

    def numbers(text):
        return set(_re.findall(r"[+-]?\d+(?:[.,]\d+)?", text))

    facts = ["Murakkab sonni tub sonlar ko‘paytmasigacha ajrating."]
    reply = "Ketma-ket bo‘lamiz: $720 = 2 * 360$, so‘ng $720 = 2^4 * 3^2 * 5$."
    math = dict(subject="matematika", question="720 ni tub ko‘paytuvchilarga ajrating")
    assert numbers(reply) <= supported_numbers(numbers, reply, facts, math)
    wrong = "Ketma-ket bo‘lamiz: $720 = 2 * 361$."
    assert not numbers(wrong) <= supported_numbers(numbers, wrong, facts, math)
    loose = "Natija 16 ga teng."
    assert not numbers(loose) <= supported_numbers(numbers, loose, facts, math)
    # Other subjects keep the strict rule: a true equality adds nothing there.
    biology = dict(math, subject="biologiya")
    assert not numbers(reply) <= supported_numbers(numbers, reply, facts, biology)


def test_a_revised_lesson_replaces_its_old_row_and_keeps_learner_progress(math_db, monkeypatch):
    """r2 of a published lesson: old row retired, progress and stale attempts carried over."""
    from copy import deepcopy

    old, second = first_keys()
    base, rev = old.rsplit("-r", 1)
    new_rev = int(rev) + 1
    new = f"{base}-r{new_rev}"

    def finish(db, attempt):
        for q in db.get(StudySession, attempt["attempt_id"]).questions["assessments"]:
            math_runtime.submit(db, 1, attempt["attempt_id"], q["key"], correct_answer(q))
        return math_runtime.complete(db, 1, attempt["attempt_id"])

    with math_db() as db:
        assert finish(db, math_runtime.start(db, 1, old, str(uuid4())))["xp_awarded"] == 20
        stale = math_runtime.start(db, 1, old, str(uuid4()))  # open when the revision lands
        xp_before = db.get(User, 1).xp_total

    documents = []
    for document in load_course():
        document = deepcopy(document)
        if document["key"] == old:
            document.update(key=new, topic_id=new, revision=new_rev, title=document["title"] + " (tuzatilgan)")
            for q in document["assessments"]:
                q["key"] = new + q["key"][len(old):]
        documents.append(document)
    monkeypatch.setattr(math_runtime, "load_course", lambda: tuple(documents))

    with math_db() as db:
        inserted = math_runtime.import_lessons(db)
        db.commit()
        assert inserted == 1 + len(next(d for d in documents if d["key"] == new)["assessments"])
        assert math_runtime.import_lessons(db) == 0  # idempotent after the replacement
        assert db.get(MathProgress, (1, old)) is None
        carried = db.get(MathProgress, (1, new))
        assert carried.completed_at is not None and carried.attempts == 1 and carried.xp_earned == 20
        assert db.get(MathLesson, old).sequence < 0 and db.get(MathLesson, new).sequence == 1
        states = {item["key"]: item["state"] for item in math_runtime.catalog(db, 1, 5)["lessons"]}
        assert states[new] == "completed" and states[second] == "available" and old not in states
        with pytest.raises(HTTPException) as gone:
            math_runtime.start(db, 1, old, str(uuid4()))
        assert gone.value.status_code == 404
        # The attempt opened on r1 still finishes and counts for r2, with no second XP.
        result = finish(db, stale)
        assert result["passed"] and result["xp_awarded"] == 0
        assert db.get(MathProgress, (1, new)).attempts == 2
        assert db.get(MathProgress, (1, old)) is None
        assert db.get(User, 1).xp_total == xp_before


def test_import_still_refuses_rows_no_revision_explains(math_db):
    with math_db() as db:
        db.add(MathLesson(key="math-5-p9-99-r1", subject="matematika", grade=5, sequence=999,
                          revision=1, topic_id="math-5-p9-99-r1", content_sha256="0" * 64,
                          title="Begona", content={"source_refs": []}))
        db.flush()
        with pytest.raises(ValueError, match="math_unknown_content_requires_review"):
            math_runtime.import_lessons(db)
        db.rollback()


def test_a_missed_question_can_be_reviewed_without_changing_the_result(math_db):
    """The end-of-lesson review round re-checks a missed question; nothing is recorded."""
    key = first_keys(count=1)[0]
    with math_db() as db:
        attempt = math_runtime.start(db, 1, key, str(uuid4()))
        questions = db.get(StudySession, attempt["attempt_id"]).questions["assessments"]
        first, rest = questions[0], questions[1:]
        with pytest.raises(HTTPException) as early:
            math_runtime.review(db, 1, attempt["attempt_id"], first["key"], correct_answer(first))
        assert early.value.status_code == 409
        wrong = ({"choice_id": next(i for i in first["grading_spec"]["choice_ids"]
                                    if i != first["grading_spec"]["expected_choice"])}
                 if first["grading_spec"]["kind"] == "choice" else {"value": "987654321"})
        assert math_runtime.submit(db, 1, attempt["attempt_id"], first["key"], wrong)["is_correct"] is False
        for q in rest:
            math_runtime.submit(db, 1, attempt["attempt_id"], q["key"], correct_answer(q))
        again = math_runtime.review(db, 1, attempt["attempt_id"], first["key"], wrong)
        fixed = math_runtime.review(db, 1, attempt["attempt_id"], first["key"], correct_answer(first))
        assert again["is_correct"] is False and fixed["is_correct"] is True and fixed["review"] is True
        assert "grading_spec" not in fixed and fixed["correct_answer"]
        # The app validates review replies with the answer shape: sources included.
        first_reply = db.get(MathAnswer, (attempt["attempt_id"], first["key"])).response
        assert fixed["source_refs"] == first_reply["source_refs"]
        assert fixed["correct_answer"] == first_reply["correct_answer"]
        # A question answered correctly the first time is not a review question.
        with pytest.raises(HTTPException) as solved:
            math_runtime.review(db, 1, attempt["attempt_id"], rest[0]["key"], correct_answer(rest[0]))
        assert solved.value.status_code == 409
        recorded = db.get(MathAnswer, (attempt["attempt_id"], first["key"])).response
        assert recorded["is_correct"] is False
        result = math_runtime.complete(db, 1, attempt["attempt_id"])
        assert result["score"] == len(questions) - 1
        # Review still works after completion and leaves the result alone.
        assert math_runtime.review(db, 1, attempt["attempt_id"], first["key"], correct_answer(first))["is_correct"]
        assert math_runtime.complete(db, 1, attempt["attempt_id"]) == result
