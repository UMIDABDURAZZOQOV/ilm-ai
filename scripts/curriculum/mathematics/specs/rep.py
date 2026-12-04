"""Shared helpers for the grade 1-4 specs (Repyova books): the book's pictures by page.

Each part has a manifest specs/g<grade>p<part>_pictures.json:
{"5": [[x0, y0, x1, y1], ...], ...} in PDF points. Picture k of page p is cut once
(exactly the box, raw; or {"box": [...], "clean": true} to paint out text lines inside) to matematika-<grade>-p<part>/pNNN-k.webp.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import pic  # noqa: E402


class Book:
    def __init__(self, grade, part):
        self.key = f"math-uz-g{grade}-p{part}"
        self.folder = f"matematika-{grade}-p{part}"
        self.man = json.loads(Path(__file__).with_name(f"g{grade}p{part}_pictures.json").read_text(encoding="utf8"))

    def fig(self, page, k):
        e = self.man[str(page)][k - 1]
        box, clean = (e["box"], e.get("clean", False)) if isinstance(e, dict) else (e, False)
        # raw: exactly the box. clean: pictures.py cut, which paints out the text lines inside
        return pic(f"{self.folder}/p{page:03d}-{k}.webp", page, ",".join(map(str, box)), book=self.key, raw=not clean)

    def figs(self, *pages):
        """Every picture cut from these pages, in page order."""
        return [self.fig(p, k) for p in pages for k in range(1, len(self.man.get(str(p), [])) + 1)]

    @staticmethod
    def one(page, k):
        return f"p{page:03d}-{k}"
