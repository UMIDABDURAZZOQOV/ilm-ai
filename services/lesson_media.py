"""Where lesson pictures are served from.

Lesson files name a textbook picture by its path in the media repository
(`biologiya-9/p034-hujayra-shakllari.webp`). Lessons are frozen row by row, so
the host is not stored in them: it is added when a lesson is served, from
MEDIA_BASE_URL (GitHub Pages by default). Moving the pictures to another host
then needs no lesson change and no app update.
"""
from __future__ import annotations

import os
import re

DEFAULT_MEDIA_BASE_URL = "https://umidabdurazzoqov.github.io/ilm-ai-media/"
_RELATIVE = re.compile(r"[a-z0-9\-]+(/[a-z0-9\-]+)*\.(webp|png|jpg)")


def media_base_url() -> str:
    base = os.environ.get("MEDIA_BASE_URL") or DEFAULT_MEDIA_BASE_URL
    return base if base.endswith("/") else base + "/"


def with_media_urls(value):
    """A copy of `value` where every image figure's relative `src` is a full URL."""
    if isinstance(value, list):
        return [with_media_urls(item) for item in value]
    if not isinstance(value, dict):
        return value
    out = {key: with_media_urls(item) for key, item in value.items()}
    src = out.get("src")
    if out.get("kind") == "image" and isinstance(src, str) and _RELATIVE.fullmatch(src):
        out["src"] = media_base_url() + src
    return out
