"""A subject's first lesson teaches the subject; scientists close the chapter."""

from uuid import uuid4

from services import intro_policy
from tests.test_integrated_beta import beta_api, correct_answer  # noqa: F401
from tests.test_reviewed_mobile_release import released  # noqa: F401


def _finish_v2(client, factory, slug, key):
    from services.models import StudySession

    issued = client.post(
        f"/mobile/v2/{slug}/lessons/{key}/start",
        json={"assessment_version": 2, "request_id": str(uuid4())},
    )
    assert issued.status_code == 200, issued.text
    payload = issued.json()
    with factory() as db:
        questions = db.get(StudySession, payload["attempt_id"]).questions["assessments"]
    for q in questions:
        answer = client.post(
            f"/mobile/v2/{slug}/attempts/{payload['attempt_id']}/answers",
            json={"assessment_version": 2, "assessment_key": q["key"], "answer": correct_answer(q)},
        )
        assert answer.status_code == 200, answer.text
    result = client.post(
        f"/mobile/v2/{slug}/attempts/{payload['attempt_id']}/complete",
        json={"assessment_version": 2},
    )
    assert result.status_code == 200, result.text
    return payload, result.json()


def _states(client, slug, grade):
    lessons = client.get(f"/mobile/v2/{slug}/catalog", params={"grade": grade}).json()["lessons"]
    return {lesson["key"]: lesson["state"] for lesson in lessons}


def test_chemistry_first_lesson_teaches_chemistry_and_scientists_close_the_chapter(released):  # noqa: F811
    client, factory, account = released
    base, part = "chemistry-7-p01-r1", "chemistry-7-p01-r1~olimlar"
    states = _states(client, "kimyo", 7)
    assert states[base] == "available" and states[part] == "locked"

    main, result = _finish_v2(client, factory, "kimyo", base)
    assert [q["key"] for q in main["questions"]] == [
        "chemistry-7-p01-r1-q01", "chemistry-7-p01-r1-q10"]
    assert [c["title"] for c in main["content"]["cards"]] == [
        "Kimyo qanday savollarga javob beradi?", "Bilimdan foydali materialgacha"]
    assert result["passed"] and result["xp_awarded"] == 20

    states = _states(client, "kimyo", 7)
    # The scientists lesson opens, and never blocks the next textbook lesson.
    assert states[part] == "available" and states["chemistry-7-p02-r1"] == "available"
    tree = client.get(f"/mobile/skills/{account['user_id']}/tree",
                      params={"subject": "kimyo", "grade": 7}).json()
    chapter = next(u for u in tree["units"]
                   if any(l["assessment_key"] == base for l in u["lessons"]))
    assert chapter["lessons"][-1]["assessment_key"] == part
    assert chapter["lessons"][-1]["title_uz"] == intro_policy.PART_TITLE
    assert chapter["lessons"][0]["assessment_key"] == base

    olimlar, result = _finish_v2(client, factory, "kimyo", part)
    assert olimlar["title"] == intro_policy.PART_TITLE
    assert len(olimlar["questions"]) == 10
    assert "chemistry-7-p01-r1-q02" in [q["key"] for q in olimlar["questions"]]
    assert result["passed"] and result["xp_awarded"] == intro_policy.PART_XP
    assert _states(client, "kimyo", 7)[part] == "completed"
    # Practising it again earns no new first-completion XP.
    assert _finish_v2(client, factory, "kimyo", part)[1]["xp_awarded"] == 0


def test_physics_history_lessons_follow_the_introduction_without_blocking(released):  # noqa: F811
    client, factory, account = released
    tree = client.get(f"/mobile/skills/{account['user_id']}/tree",
                      params={"subject": "fizika", "grade": 6}).json()
    order = [l["assessment_key"] for l in tree["units"][0]["lessons"]]
    assert order[:7] == [f"physics-6-section-{n}-r1" for n in (1, 4, 5, 6, 7, 2, 3)]

    def complete(*sections):
        # Physics answers are numeric; their grading is covered elsewhere.
        from services.assessment_models import AssessmentV2Progress
        from services.study import utcnow
        with factory.begin() as db:
            for n in sections:
                db.add(AssessmentV2Progress(
                    user_id=account["user_id"], lesson_key=f"physics-6-section-{n}-r1",
                    completed_at=utcnow(), best_score_pct=100, attempts=1, xp_earned=10))

    complete(1)
    states = _states(client, "fizika", 6)
    assert states["physics-6-section-4-r1"] == "available"
    assert states["physics-6-section-2-r1"] == "locked"
    complete(4, 5, 6, 7)
    states = _states(client, "fizika", 6)
    assert states["physics-6-section-2-r1"] == "available"
    assert states["physics-6-section-3-r1"] == "available"
    assert states["physics-6-section-8-r1"] == "available"


def test_biology_first_lesson_has_its_scientists_in_a_separate_lesson(released):  # noqa: F811
    client, factory, account = released
    uid = account["user_id"]

    def tree():
        return client.get(f"/mobile/skills/{uid}/tree",
                          params={"subject": "biologiya", "grade": 5}).json()

    first = tree()["units"][0]["lessons"]
    base = first[0]["id"]
    part = first[-1]
    assert part["id"] == -base and part["status"] == "locked"
    assert part["title_uz"] == intro_policy.PART_TITLE

    def finish(lesson_id):
        issued = client.post(f"/mobile/skills/lessons/{lesson_id}/start", json={"user_id": uid})
        assert issued.status_code == 200, issued.text
        body = issued.json()
        results = [{"question_id": q["id"], "answer_index": q["options"].index(q["correct_answer"])}
                   for q in body["questions"]]
        done = client.post(f"/mobile/skills/lessons/{lesson_id}/complete",
                           json={"user_id": uid, "attempt_id": body["attempt_id"], "results": results})
        assert done.status_code == 200, done.text
        return body, done.json()

    assert client.post(f"/mobile/skills/lessons/{-base}/start", json={"user_id": uid}).status_code == 403
    main, result = finish(base)
    assert [c["title"] for c in main["theory"]] == [
        "Hayotga savol beramiz", "Obyektni toping — sohani tanlang", "Tuzilish, jarayon va munosabat"]
    assert len(main["questions"]) == 9 and result["passed"]

    lessons = tree()["units"][0]["lessons"]
    assert lessons[1]["status"] == "unlocked"  # the next lesson is not blocked
    assert lessons[-1]["status"] == "unlocked"
    olimlar, result = finish(-base)
    assert [c["title"] for c in olimlar["theory"]] == [
        "Biologiya tabiat va tadqiqotda", "Yurtimiz olimlari va ularning sohalari"]
    assert len(olimlar["questions"]) == 3
    assert result["passed"] and result["xp_awarded"] == intro_policy.PART_XP
    assert tree()["units"][0]["lessons"][-1]["status"] == "completed"
    assert finish(-base)[1]["xp_awarded"] == 0


def test_an_earlier_whole_lesson_counts_for_its_scientists_part():
    base = "chemistry-7-p01-r1"
    whole = [(base, ["chemistry-7-p01-r1-q01", "chemistry-7-p01-r1-q02"], {"passed": True})]
    main_only = [(base, ["chemistry-7-p01-r1-q01", "chemistry-7-p01-r1-q10"], {"passed": True})]
    failed = [(base + intro_policy.PART, [], {"passed": False})]
    assert intro_policy.part_completed(whole, base)
    assert not intro_policy.part_completed(main_only, base)
    assert not intro_policy.part_completed(failed, base)


def test_every_split_keeps_teaching_and_questions_together():
    """A question stays in the part whose cards teach its fact."""
    from services.chemistry_validation import load_lessons
    from services.curriculum_validation import load_lesson_set

    lessons = {l["key"]: l for l in load_lessons()}
    lessons.update({l["key"]: l for l in load_lesson_set()})
    for base, spec in intro_policy.SPLITS.items():
        lesson = lessons[base]
        cards = lesson.get("theory") or lesson["content"]["cards"]
        questions = lesson.get("questions") or lesson["assessments"]
        assert set(spec["cards"]) < set(range(len(cards))), base
        keys = {q["key"] for q in questions}
        assert set(spec["questions"]) < keys, base
        for part in ("main", "olimlar"):
            taught = {f for i, c in enumerate(cards)
                      if intro_policy.keeps(base, part, card_index=i) for f in c["fact_ids"]}
            for q in questions:
                if intro_policy.keeps(base, part, question_key=q["key"]):
                    facts = q.get("fact_ids") or [q["fact_id"]]
                    assert set(facts) <= taught, (base, part, q["key"])
