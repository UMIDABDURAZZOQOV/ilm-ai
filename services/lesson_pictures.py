"""Textbook pictures shown on lesson cards, kept outside the frozen lessons.

``lesson_pictures.json`` maps a reviewed lesson key to the pictures of its
cards. They are added when a lesson is served, so a picture can be added or
corrected without a new lesson revision: learners' progress, issued attempts
and grading are untouched, and no app update is needed.

A card is found by its title, because a split first lesson
(services/intro_policy.py) serves only some of its cards. The stored position
is used only for a whole lesson whose titles were translated.
"""
from __future__ import annotations

import json
from functools import lru_cache
from pathlib import Path

_FILE = Path(__file__).with_name("lesson_pictures.json")


@lru_cache(maxsize=1)
def _pictures() -> dict:
    return json.loads(_FILE.read_text(encoding="utf-8"))


def with_pictures(key: str | None, cards: list) -> list:
    """A copy of `cards` with the pictures of lesson `key` added."""
    from services.intro_policy import PART
    base = (key or "").removesuffix(PART)
    entries = _pictures().get(base)
    if not entries or not cards:
        return cards
    titles = {card.get("title") for card in cards if isinstance(card, dict)}
    by_position = not any(title in titles for _, title, _ in entries)
    if by_position and len(cards) != max(len(cards), 1 + max(i for i, _, _ in entries)):
        return cards
    out = list(cards)
    for position, title, pictures in entries:
        at = position if by_position else next(
            (i for i, card in enumerate(cards) if isinstance(card, dict) and card.get("title") == title), None)
        if at is None or not isinstance(out[at], dict):
            continue
        card = out[at]
        present = list(card.get("figures") or [])
        seen = {f.get("src") for f in [card.get("figure"), *present] if isinstance(f, dict)}
        added = [dict(kind="image", src=src, width=width, height=height, alt=title)
                 for src, width, height in pictures if src not in seen]
        out[at] = dict(card, figures=present + added)
    return out


def with_biology_pictures(db, lesson_id: int, theory: list) -> list:
    """Pictures for a Biology lesson, which is addressed by its table id."""
    from services.lesson_media import with_media_urls
    from services.models import CurriculumLessonSource
    source = db.get(CurriculumLessonSource, lesson_id)
    return with_media_urls(with_pictures(source.content_key if source else None, theory))
