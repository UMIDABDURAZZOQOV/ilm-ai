"""Shared helpers for the Geometriya 9 specs: the book's pictures by page."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import pic  # noqa: E402

_MAN = json.loads(Path(__file__).with_name("geo9_pictures.json").read_text(encoding="utf8"))


def figs(*pages):
    """Every picture cut from these pages, in page order."""
    out = []
    for p in pages:
        for e in _MAN.get(str(p), []):
            out.append(pic(e["src"], p, ",".join(map(str, e["box"])), book="math-uz-g9-p2", raw=True))
    return out


def ids(*pages):
    return [f["id"] for f in figs(*pages)]


def one(page, k):
    return f"p{page:03d}-{k}"
