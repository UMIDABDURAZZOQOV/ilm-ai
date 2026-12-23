"""Geografiya: loader, pictures, number grading, attempt rules and the release switch."""

import re
from uuid import uuid4

import pytest
from fastapi import HTTPException

from test_release_hardening import setup as setup  # noqa: F401,PLC0414 - pytest fixture export
from tests.test_reviewed_mobile_release import released  # noqa: F401
from tests.test_integrated_beta import beta_api  # noqa: F401

from services import beta_curriculum, geografiya_runtime as runtime
from services.models import StudySession, User
from services.geografiya_curriculum import lesson_grades, load_course
from services.geografiya_models import GeografiyaAnswer, GeografiyaBase, GeografiyaLesson, GeografiyaProgress


def answer_for(q, right=True):
    spec = q["grading_spec"]
    if spec["kind"] == "choice":
        return {"choice_id": spec["expected_choice"] if right else next(
            i for i in spec["choice_ids"] if i != spec["expected_choice"])}
    return {"value": spec["answer"]["value"] if right else "-987654"}


@pytest.fixture
def geo_db(setup):  # noqa: F811
    _, factory = setup
    with factory() as db:
        GeografiyaBase.metadata.create_all(db.get_bind())
        assert runtime.import_lessons(db) > 0
        db.commit()
    return factory


def first_keys(grade=5, count=2):
    return [k for k, g in lesson_grades().items() if g == grade][:count]


def test_every_grade_is_loaded_in_order_with_pictures_and_no_leaked_answers():
    sequences, questions, sources = {}, 0, set()
    for d in load_course():
        sequences.setdefault(d["grade"], []).append(d["sequence"])
        text = str(d["content"]) + str([q["public"] for q in d["assessments"]])
        assert "**" not in text
        # Every topic carries a picture, map or filled table; never a book caption.
        shown = [f for item in d["content"]["cards"] + d["content"]["examples"] + [q["public"] for q in d["assessments"]]
                 for f in ([item["figure"]] if item.get("figure") else []) + item.get("figures", [])]
        assert shown, d["key"]
        for figure in shown:
            assert figure["kind"] in {"image", "table"} and "id" not in figure
            if figure["kind"] == "image":
                assert re.fullmatch(r"geografiya-\d+b?/[\w-]+\.webp", figure["src"]) and figure["width"] and figure["height"]
                sources.add(figure["src"])
            else:
                assert figure["rows"]
        refs = d["content"]["source_refs"]
        assert refs and all(r["chapter_id"] == d["content"]["chapter"]["id"] for r in refs)
        for q in d["assessments"]:
            questions += 1
            assert q["response_kind"] in {"concept_selection", "math_value"}
            assert not {"answer", "expected", "solution", "grading_spec"} & set(q["public"])
            # The right answer grades as right, a wrong one as wrong.
            assert runtime.grade(q["grading_spec"], answer_for(q)) == "correct"
            assert runtime.grade(q["grading_spec"], answer_for(q, right=False)) == "incorrect"
    assert set(sequences) == set(range(5, 11))
    assert all(s == list(range(1, len(s) + 1)) for s in sequences.values())
    assert sum(map(len, sequences.values())) == 427 and questions == 2430 and len(sources) > 900


@pytest.mark.parametrize("given,code", [
    ("1500", "correct"), ("1 500", "correct"), ("1500 km", "correct"), ("1500,0", "correct"),
    ("1501", "incorrect"), ("", "answer_required"), ("ko‘p", "not_a_number"), ("1" * 200, "too_long"),
])
def test_numbers_are_graded_exactly_with_or_without_the_unit(given, code):
    spec = {"kind": "math_value", "answer": {"type": "number", "value": "1500", "unit": "km"}}
    assert runtime.grade(spec, {"value": given}) == code


def test_degrees_are_shown_without_a_gap():
    spec = {"kind": "math_value", "answer": {"type": "number", "value": "90", "unit": "°"}}
    assert runtime.expected_answer({"grading_spec": spec}) == "90°"


def run_lesson(factory, key, right=True):
    with factory() as db:
        attempt = runtime.start(db, 1, key, str(uuid4()))
        assert "grading_spec" not in str(attempt)
        for q in db.get(StudySession, attempt["attempt_id"]).questions["assessments"]:
            result = runtime.submit(db, 1, attempt["attempt_id"], q["key"], answer_for(q, right))
            assert result["is_correct"] is right and result["solution"] and result["correct_answer"]
            if not right:
                again = runtime.review(db, 1, attempt["attempt_id"], q["key"], answer_for(q))
                assert again["is_correct"] is True
        return runtime.complete(db, 1, attempt["attempt_id"])


def test_lessons_unlock_in_order_and_xp_is_awarded_once(geo_db):
    first, second = first_keys()
    with geo_db() as db:
        states = {l["key"]: l["state"] for l in runtime.catalog(db, 1, 5)["lessons"]}
        assert states[first] == "available" and states[second] == "locked"
        with pytest.raises(HTTPException) as locked:
            runtime.start(db, 1, second, str(uuid4()))
        assert locked.value.status_code == 403
    assert run_lesson(geo_db, first, right=False)["xp_awarded"] == 0
    assert run_lesson(geo_db, first)["xp_awarded"] == 20
    assert run_lesson(geo_db, first)["xp_awarded"] == 0
    with geo_db() as db:
        assert db.get(User, 1).xp_total == 20
        assert db.get(GeografiyaProgress, (1, first)).attempts == 3
        states = {l["key"]: l["state"] for l in runtime.catalog(db, 1, 5)["lessons"]}
        assert states[first] == "completed" and states[second] == "available"
        assert db.query(GeografiyaProgress).filter_by(user_id=2).count() == 0


def test_answers_go_in_order_and_belong_to_their_learner(geo_db):
    with geo_db() as db:
        attempt = runtime.start(db, 1, first_keys(count=1)[0], str(uuid4()))
        sid = attempt["attempt_id"]
        one, two = db.get(StudySession, sid).questions["assessments"][:2]
        for uid, q, status in ((1, two, 409), (2, one, 404)):
            with pytest.raises(HTTPException) as refused:
                runtime.submit(db, uid, sid, q["key"], answer_for(q))
            assert refused.value.status_code == status
        assert db.query(GeografiyaAnswer).count() == 0


def test_import_is_repeatable_and_refuses_changed_content(geo_db):
    with geo_db() as db:
        assert runtime.import_lessons(db) == 0
        db.get(GeografiyaLesson, first_keys(count=1)[0]).title = "boshqa"
        db.flush()
        with pytest.raises(ValueError, match="geografiya_existing_content_requires_review"):
            runtime.import_lessons(db)
        db.rollback()


def test_release_switch_and_closed_preview(geo_db, monkeypatch):
    monkeypatch.delenv("GEOGRAFIYA_RELEASE", raising=False)
    monkeypatch.delenv("GEOGRAFIYA_PREVIEW_ENABLED", raising=False)
    beta_curriculum.sync_geografiya_release()
    assert "geografiya" not in beta_curriculum.SUBJECTS
    with geo_db() as db:
        with pytest.raises(HTTPException) as closed:
            runtime.preview_gate(db)
        assert closed.value.status_code == 404


def test_released_api_lists_and_runs_geografiya_and_fails_closed_without_rows(released, monkeypatch, request):  # noqa: F811
    """Whole /mobile flow, as the app calls it, once GEOGRAFIYA_RELEASE is on."""
    from services import reviewed_mobile_release

    client, factory, account = released
    before = {s["slug"]: s for s in client.get("/mobile/skills/subjects").json()}
    assert "geografiya" not in before

    monkeypatch.setenv("GEOGRAFIYA_RELEASE", "true")
    beta_curriculum.sync_geografiya_release()
    reviewed_mobile_release.expected_checks.cache_clear()

    def restore():
        monkeypatch.delenv("GEOGRAFIYA_RELEASE", raising=False)
        beta_curriculum.sync_geografiya_release()
        reviewed_mobile_release.expected_checks.cache_clear()
        beta_curriculum.book.cache_clear()

    request.addfinalizer(restore)
    with factory() as db:
        GeografiyaBase.metadata.create_all(db.get_bind())
    assert client.get("/mobile/skills/subjects").status_code == 503
    with factory() as db:
        runtime.import_lessons(db)
        db.commit()
    subjects = {s["slug"]: s for s in client.get("/mobile/skills/subjects").json()}
    assert subjects["geografiya"]["grades"] == list(range(5, 11))
    # Releasing Geografiya changes no other subject's entry except its position.
    for slug in ("biologiya", "fizika", "kimyo", "jahon_tarixi", "ozbekiston_tarixi"):
        assert subjects[slug] == before[slug]
    for grade in range(5, 11):
        tree = client.get(f"/mobile/skills/{account['user_id']}/tree", params={"subject": "geografiya", "grade": grade})
        assert tree.status_code == 200, tree.text
        assert len({l["assessment_key"] for u in tree.json()["units"] for l in u["lessons"]}) == \
            sum(g == grade for g in lesson_grades().values())
    key = first_keys(count=1)[0]
    issued = client.post(f"/mobile/v2/geografiya/lessons/{key}/start",
                         json={"assessment_version": 2, "request_id": str(uuid4())})
    assert issued.status_code == 200, issued.text
    assert "grading_spec" not in issued.text and "expected" not in issued.text and "**" not in issued.text
    payload = issued.json()
    with factory() as db:
        questions = db.get(StudySession, payload["attempt_id"]).questions["assessments"]
    for q in questions:
        answer = client.post(f"/mobile/v2/geografiya/attempts/{payload['attempt_id']}/answers",
                             json={"assessment_version": 2, "assessment_key": q["key"], "answer": answer_for(q)})
        assert answer.status_code == 200 and answer.json()["is_correct"] is True, answer.text
    result = client.post(f"/mobile/v2/geografiya/attempts/{payload['attempt_id']}/complete",
                         json={"assessment_version": 2})
    assert result.status_code == 200 and result.json()["xp_awarded"] == 20, result.text
    profile = client.get(f"/mobile/skills/{account['user_id']}/profile").json()
    assert next(s for s in profile["subjects"] if s["slug"] == "geografiya")["completed"] == 1
