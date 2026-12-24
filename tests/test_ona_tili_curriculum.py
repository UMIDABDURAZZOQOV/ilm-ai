"""Ona tili: loader, typed-word grading, attempt rules and the release switch."""

import re
from uuid import uuid4

import pytest
from fastapi import HTTPException

from test_release_hardening import setup as setup  # noqa: F401,PLC0414 - pytest fixture export
from tests.test_reviewed_mobile_release import released  # noqa: F401
from tests.test_integrated_beta import beta_api  # noqa: F401

from services import beta_curriculum, ona_tili_runtime as runtime
from services.models import StudySession, User
from services.ona_tili_curriculum import lesson_grades, load_course
from services.ona_tili_models import OnaTiliAnswer, OnaTiliBase, OnaTiliLesson, OnaTiliProgress


def answer_for(q, right=True):
    spec = q["grading_spec"]
    if spec["kind"] == "choice":
        return {"choice_id": spec["expected_choice"] if right else next(
            i for i in spec["choice_ids"] if i != spec["expected_choice"])}
    return {"value": spec["expected"] if right else "butunlay boshqa javob"}


@pytest.fixture
def ona_db(setup):  # noqa: F811
    _, factory = setup
    with factory() as db:
        OnaTiliBase.metadata.create_all(db.get_bind())
        assert runtime.import_lessons(db) > 0
        db.commit()
    return factory


def first_keys(grade=5, count=2):
    return [k for k, g in lesson_grades().items() if g == grade][:count]


def test_every_grade_is_loaded_in_order_without_pictures_or_leaked_answers():
    sequences, questions = {}, 0
    for d in load_course():
        sequences.setdefault(d["grade"], []).append(d["sequence"])
        text = str(d["content"]) + str([q["public"] for q in d["assessments"]])
        assert "'figure" not in text and "**" not in text
        refs = d["content"]["source_refs"]
        assert refs and all(r["chapter_id"] == d["content"]["chapter"]["id"] for r in refs)
        for q in d["assessments"]:
            questions += 1
            assert not re.search(r"\b(rasmda|rasmdagi|chizmada|jadvalda)\b", q["public"]["prompt"], re.I), q["key"]
            assert not {"answer", "expected", "solution", "grading_spec"} & set(q["public"])
            # The right answer grades as right, a wrong one as wrong.
            assert runtime.grade(q["grading_spec"], answer_for(q)) == "correct"
            assert runtime.grade(q["grading_spec"], answer_for(q, right=False)) == "incorrect"
    assert set(sequences) == set(range(1, 12))
    assert all(s == list(range(1, len(s) + 1)) for s in sequences.values())
    assert sum(map(len, sequences.values())) == 788 and questions == 4855


@pytest.mark.parametrize("given,code", [
    ("O‘qituvchi", "correct"), ("o'qituvchi", "correct"), ("  OʻQITUVCHI. ", "correct"), ("ustoz", "correct"),
    ("oqituvchi", "incorrect"), ("", "answer_required"), ("a" * 121, "too_long"),
])
def test_typed_words_ignore_only_typing_differences(given, code):
    spec = {"kind": "short_text", "expected": "o‘qituvchi", "accept": ["ustoz"]}
    assert runtime.grade(spec, {"value": given}) == code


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


def test_lessons_unlock_in_order_and_xp_is_awarded_once(ona_db):
    first, second = first_keys()
    with ona_db() as db:
        states = {l["key"]: l["state"] for l in runtime.catalog(db, 1, 5)["lessons"]}
        assert states[first] == "available" and states[second] == "locked"
        with pytest.raises(HTTPException) as locked:
            runtime.start(db, 1, second, str(uuid4()))
        assert locked.value.status_code == 403
    assert run_lesson(ona_db, first, right=False)["xp_awarded"] == 0
    assert run_lesson(ona_db, first)["xp_awarded"] == 20
    assert run_lesson(ona_db, first)["xp_awarded"] == 0
    with ona_db() as db:
        assert db.get(User, 1).xp_total == 20
        assert db.get(OnaTiliProgress, (1, first)).attempts == 3
        states = {l["key"]: l["state"] for l in runtime.catalog(db, 1, 5)["lessons"]}
        assert states[first] == "completed" and states[second] == "available"
        assert db.query(OnaTiliProgress).filter_by(user_id=2).count() == 0


def test_answers_go_in_order_and_belong_to_their_learner(ona_db):
    with ona_db() as db:
        attempt = runtime.start(db, 1, first_keys(count=1)[0], str(uuid4()))
        sid = attempt["attempt_id"]
        one, two = db.get(StudySession, sid).questions["assessments"][:2]
        for uid, q, status in ((1, two, 409), (2, one, 404)):
            with pytest.raises(HTTPException) as refused:
                runtime.submit(db, uid, sid, q["key"], answer_for(q))
            assert refused.value.status_code == status
        assert db.query(OnaTiliAnswer).count() == 0


def test_import_is_repeatable_and_refuses_changed_content(ona_db):
    with ona_db() as db:
        assert runtime.import_lessons(db) == 0
        db.get(OnaTiliLesson, first_keys(count=1)[0]).title = "boshqa"
        db.flush()
        with pytest.raises(ValueError, match="ona_tili_existing_content_requires_review"):
            runtime.import_lessons(db)
        db.rollback()


def test_release_switch_and_closed_preview(ona_db, monkeypatch):
    monkeypatch.delenv("ONA_TILI_RELEASE", raising=False)
    monkeypatch.delenv("ONA_TILI_PREVIEW_ENABLED", raising=False)
    beta_curriculum.sync_ona_tili_release()
    assert "ona_tili" not in beta_curriculum.SUBJECTS
    with ona_db() as db:
        with pytest.raises(HTTPException) as closed:
            runtime.preview_gate(db)
        assert closed.value.status_code == 404


def test_released_api_lists_and_runs_ona_tili_and_fails_closed_without_rows(released, monkeypatch, request):  # noqa: F811
    """Whole /mobile flow, as the app calls it, once ONA_TILI_RELEASE is on."""
    from services import reviewed_mobile_release

    client, factory, account = released
    before = {s["slug"]: s for s in client.get("/mobile/skills/subjects").json()}
    assert before["ona_tili"]["available"] is False

    monkeypatch.setenv("ONA_TILI_RELEASE", "true")
    beta_curriculum.sync_ona_tili_release()
    reviewed_mobile_release.expected_checks.cache_clear()

    def restore():
        monkeypatch.delenv("ONA_TILI_RELEASE", raising=False)
        beta_curriculum.sync_ona_tili_release()
        reviewed_mobile_release.expected_checks.cache_clear()
        beta_curriculum.book.cache_clear()

    request.addfinalizer(restore)
    with factory() as db:
        OnaTiliBase.metadata.create_all(db.get_bind())
    assert client.get("/mobile/skills/subjects").status_code == 503
    with factory() as db:
        runtime.import_lessons(db)
        db.commit()
    subjects = {s["slug"]: s for s in client.get("/mobile/skills/subjects").json()}
    assert subjects["ona_tili"]["grades"] == list(range(1, 12))
    # Releasing Ona tili changes no other subject's entry except its position.
    for slug in ("biologiya", "fizika", "kimyo", "jahon_tarixi", "ozbekiston_tarixi"):
        assert subjects[slug] == before[slug]
    for grade in range(1, 12):
        tree = client.get(f"/mobile/skills/{account['user_id']}/tree", params={"subject": "ona_tili", "grade": grade})
        assert tree.status_code == 200, tree.text
        assert len({l["assessment_key"] for u in tree.json()["units"] for l in u["lessons"]}) == \
            sum(g == grade for g in lesson_grades().values())
    key = first_keys(count=1)[0]
    issued = client.post(f"/mobile/v2/ona_tili/lessons/{key}/start",
                         json={"assessment_version": 2, "request_id": str(uuid4())})
    assert issued.status_code == 200, issued.text
    assert "grading_spec" not in issued.text and "expected" not in issued.text and "**" not in issued.text
    payload = issued.json()
    with factory() as db:
        questions = db.get(StudySession, payload["attempt_id"]).questions["assessments"]
    for q in questions:
        answer = client.post(f"/mobile/v2/ona_tili/attempts/{payload['attempt_id']}/answers",
                             json={"assessment_version": 2, "assessment_key": q["key"], "answer": answer_for(q)})
        assert answer.status_code == 200 and answer.json()["is_correct"] is True, answer.text
    result = client.post(f"/mobile/v2/ona_tili/attempts/{payload['attempt_id']}/complete",
                         json={"assessment_version": 2})
    assert result.status_code == 200 and result.json()["xp_awarded"] == 20, result.text
    profile = client.get(f"/mobile/skills/{account['user_id']}/profile").json()
    assert next(s for s in profile["subjects"] if s["slug"] == "ona_tili")["completed"] == 1
