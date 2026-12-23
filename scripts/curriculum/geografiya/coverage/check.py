"""Every textbook topic (topics.json: topic -> first PDF page) must have a lesson citing its pages."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
lessons, keys = {}, set()
for path in ROOT.glob("grade*/*.json"):
    data = json.loads(path.read_text(encoding="utf8"))
    for lesson in data["lessons"]:
        if lesson["key"] in keys:
            sys.exit(f"duplicate key {lesson['key']}")
        keys.add(lesson["key"])
        pages = {p for ref in lesson["source_refs"] for p in ref["pdf_pages"]}
        lessons.setdefault(data["book_id"], []).append((lesson["key"], pages))
bad = 0
for book, topics in json.loads((HERE / "topics.json").read_text(encoding="utf8")).items():
    items = list(topics.items())
    for (name, first), (_, after) in zip(items, items[1:]):
        # A topic often starts in the middle of the page where the previous one ends.
        span = set(range(first, max(after, first + 1)))
        if not any(len(pages & span) for _, pages in lessons.get(book, [])):
            bad += 1
            print(f"MISSING {book} {name} (PDF {first}-{after})")
    print(book, len(items) - 1, "topics,", len(lessons.get(book, [])), "lessons")
sys.exit(bad > 0)
