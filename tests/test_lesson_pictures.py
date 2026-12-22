"""Textbook pictures are added when a lesson is served, never stored in it."""

import json
import re
from pathlib import Path
from uuid import uuid4

from services.lesson_media import DEFAULT_MEDIA_BASE_URL
from services.lesson_pictures import _pictures, with_pictures
from tests.test_integrated_beta import beta_api  # noqa: F401
from tests.test_reviewed_mobile_release import released  # noqa: F401


def test_every_picture_names_a_file_and_has_a_size():
    for key, cards in _pictures().items():
        assert cards, key
        for position, title, pictures in cards:
            assert position >= 0 and title and pictures, key
            for src, width, height in pictures:
                assert re.fullmatch(r"[a-z0-9\-]+/[a-z0-9\-]+\.webp", src), src
                assert width > 0 and height > 0, src


def test_pictures_follow_the_card_title_and_leave_the_lesson_unchanged():
    key, entries = next((k, e) for k, e in _pictures().items() if e[0][0] == 0)
    _, title, pictures = entries[0]
    cards = [{"title": "Boshqa karta", "body": "a"}, {"title": title, "body": "b"}]
    served = with_pictures(key, cards)
    assert "figures" not in served[0] and "figures" not in cards[1]
    assert [f["src"] for f in served[1]["figures"]] == [p[0] for p in pictures]
    # Pictures are never doubled, and an existing one stays first.
    assert with_pictures(key, served) == served
    own = {"kind": "graph", "id": "g"}
    kept = with_pictures(key, [{"title": title, "figures": [own]}])[0]["figures"]
    assert kept[0] == own and len(kept) == 1 + len(pictures)
    # The scientists part of a split lesson uses the pictures of its lesson.
    assert with_pictures(key + "~olimlar", cards) == served


def test_unknown_lessons_and_empty_cards_are_served_as_they_are():
    cards = [{"title": "Karta"}]
    assert with_pictures("no-such-lesson", cards) is cards
    assert with_pictures(None, cards) is cards
    assert with_pictures(next(iter(_pictures())), []) == []


def test_translated_whole_lessons_use_the_card_position():
    key, entries = next((k, e) for k, e in _pictures().items() if len(e) > 1)
    size = 1 + max(e[0] for e in entries)
    served = with_pictures(key, [{"title": f"Card {i}"} for i in range(size)])
    assert [i for i, card in enumerate(served) if card.get("figures")] == [e[0] for e in entries]


def test_pictures_match_the_cards_of_the_reviewed_lessons():
    """Titles in the picture list are titles of real cards."""
    titles = {}

    def visit(value):
        if isinstance(value, dict):
            cards = value.get("cards") or value.get("theory")
            key = value.get("key") or value.get("content_key") or value.get("lesson_key")
            if isinstance(key, str) and isinstance(cards, list):
                titles.setdefault(key, set()).update(
                    c.get("title") for c in cards if isinstance(c, dict))
            for item in value.values():
                visit(item)
        elif isinstance(value, list):
            for item in value:
                visit(item)

    for path in (Path(__file__).resolve().parents[1] / "scripts/curriculum").rglob("*.json"):
        visit(json.loads(path.read_text(encoding="utf-8")))
    checked = 0
    for key, cards in _pictures().items():
        if key in titles:
            checked += 1
            assert {title for _, title, _ in cards} <= titles[key], key
    assert checked > 800


def test_served_lessons_carry_full_picture_urls(released):  # noqa: F811
    client, factory, account = released
    uid = account["user_id"]
    shown = 0
    for slug, grade in (("kimyo", 7), ("fizika", 6), ("jahon_tarixi", 6),
                        ("ozbekiston_tarixi", 7)):
        catalog = client.get(f"/mobile/v2/{slug}/catalog", params={"grade": grade})
        if catalog.status_code != 200:
            continue
        first = next(x for x in catalog.json()["lessons"] if x["state"] == "available")
        issued = client.post(f"/mobile/v2/{slug}/lessons/{first['key']}/start",
                             json={"assessment_version": 2, "request_id": str(uuid4())})
        assert issued.status_code == 200, issued.text
        figures = [f for card in issued.json()["content"]["cards"] for f in card.get("figures") or []]
        assert figures, first["key"]
        assert all(f["src"].startswith(DEFAULT_MEDIA_BASE_URL) for f in figures)
        shown += 1
    assert shown >= 2
    tree = client.get(f"/mobile/skills/{uid}/tree", params={"subject": "biologiya", "grade": 5}).json()
    lesson = tree["units"][0]["lessons"][0]["id"]
    issued = client.post(f"/mobile/skills/lessons/{lesson}/start", json={"user_id": uid})
    assert issued.status_code == 200, issued.text
    figures = [f for card in issued.json()["theory"] for f in card.get("figures") or []]
    assert figures and all(f["src"].startswith(DEFAULT_MEDIA_BASE_URL) for f in figures)
