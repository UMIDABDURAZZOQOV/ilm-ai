"""Ona tili lessons from the committed, textbook-validated lesson files.

The files under scripts/curriculum/ona_tili/grade*/ were checked against the
school textbooks by tools/validate.py (every quote on its cited PDF page, page
text hashes in source_refs). The PDFs are not in Git, so this loader rebuilds
the rows deterministically and checks only structure and keys.

Ona tili lessons carry no pictures (owner's decision, 2026-12-23). Expected
answers, accepted forms, feedback and solutions live only in `grading_spec`.
"""

from __future__ import annotations

import hashlib
import json
import re
from functools import lru_cache
from pathlib import Path

SUBJECT = "ona_tili"
DIRECTORY = Path(__file__).resolve().parents[1] / "scripts/curriculum/ona_tili"
KEY = re.compile(r"ona-(\d+)-p(\d)-(\d\d)-r(\d+)")
_BOLD = re.compile(r"\*\*(.+?)\*\*")
_ITALIC = re.compile(r"\*([^*\n]+?)\*")


def fingerprint(document) -> str:
    return hashlib.sha256(
        json.dumps(document, sort_keys=True, ensure_ascii=False).encode()
    ).hexdigest()


def plain(text: str) -> str:
    """Lesson text without Markdown emphasis: the app shows plain text."""
    return _ITALIC.sub(r"\1", _BOLD.sub(r"\1", text))


def _documents():
    """Lesson files in book order: grade, book part, chapter."""
    order = []
    for path in DIRECTORY.glob("grade*/*.json"):
        data = json.loads(path.read_text(encoding="utf-8"))
        if data.get("schema_version") != 1 or data.get("subject") != SUBJECT:
            raise ValueError(f"ona_tili_bad_file:{path.name}")
        order.append((data["grade"], data["book_id"], data["chapter"]["order"], path))
        del data
    for *_, path in sorted(order):
        yield json.loads(path.read_text(encoding="utf-8"))


@lru_cache(maxsize=1)
def registry() -> dict:
    return json.loads((DIRECTORY / "books.json").read_text(encoding="utf-8"))


def _refs(refs, chapter_id, topic_id):
    return [dict(ref, chapter_id=chapter_id, topic_id=topic_id, printed_pages=[]) for ref in refs]


def _question(q):
    public = {"phase": q["phase"], "prompt": plain(q["prompt"])}
    grading = {
        "feedback": {k: plain(q["feedback"][k]) for k in ("correct", "incorrect")},
        "solution": [{"body": plain(step)} for step in q["solution"]],
    }
    if q["kind"] == "choice":
        public["options"] = [{"id": o["id"], "label": plain(o["label"])} for o in q["options"]]
        ids = [o["id"] for o in q["options"]]
        if q["answer"]["choice"] not in ids:
            raise ValueError(f"ona_tili_choice_answer_not_an_option:{q['key']}")
        return "concept_selection", public, dict(
            grading, kind="choice", choice_ids=ids, expected_choice=q["answer"]["choice"])
    if q["kind"] != "text" or not q["answer"]["value"].strip():
        raise ValueError(f"ona_tili_bad_answer:{q['key']}")
    public.update(input_hint="Javobingiz", max_length=120)
    return "short_text", public, dict(
        grading, kind="short_text", expected=q["answer"]["value"], accept=list(q["answer"].get("accept", [])))


def load_course():
    """Yield every lesson as an import document, numbered per grade in book order.

    A generator on purpose: the parsed course is large and the server runs in
    512 MB, so nothing keeps the whole of it in memory.
    """
    books = {b["book_id"]: b for b in registry()["books"]}
    keys, question_keys, sequences = set(), set(), {}
    for data in _documents():
        grade, chapter, book = data["grade"], data["chapter"], books[data["book_id"]]
        for lesson in data["lessons"]:
            key = lesson["key"]
            match = KEY.fullmatch(key)
            if not match or int(match[1]) != grade or key in keys:
                raise ValueError(f"ona_tili_bad_lesson_key:{key}")
            keys.add(key)
            if lesson.get("figures"):
                raise ValueError(f"ona_tili_lessons_have_no_pictures:{key}")
            sequences[grade] = sequences.get(grade, 0) + 1

            def refs(item):
                return _refs(item["source_refs"], chapter["id"], key)

            assessments = []
            for q in lesson["assessments"]:
                if q["key"] in question_keys or not q["key"].startswith(key + ":q"):
                    raise ValueError(f"ona_tili_bad_question_key:{q['key']}")
                question_keys.add(q["key"])
                kind, public, grading = _question(q)
                assessments.append({
                    "key": q["key"], "phase": q["phase"], "response_kind": kind,
                    "public": public, "grading_spec": grading, "source_refs": refs(q),
                })
            yield {
                "key": key,
                "grade": grade,
                "sequence": sequences[grade],
                "revision": int(match[4]),
                "topic_id": key,
                "title": plain(lesson["title"]),
                "content": {
                    "cards": [{"title": plain(c["title"]), "body": plain(c["body"]),
                               "rule": bool(c.get("rule")), "source_refs": refs(c)}
                              for c in lesson["cards"]],
                    "examples": [{"title": plain(e["title"]), "body": plain(e["problem"]),
                                  "steps": [{"body": plain(s)} for s in e["steps"]]
                                  + [{"body": "Javob: " + plain(e["answer"])}],
                                  "source_refs": refs(e)}
                                 for e in lesson["examples"]],
                    "formulas": [],
                    "source_refs": refs(lesson),
                    "xp_reward": lesson["xp_reward"],
                    "chapter": {"id": chapter["id"], "title": chapter["title"]},
                    "book": {"title": book["title"], "part": book["part"]},
                },
                "assessments": assessments,
            }


@lru_cache(maxsize=1)
def lesson_grades() -> dict:
    """Published lesson key -> grade. The only part of the course kept in memory."""
    return {d["key"]: d["grade"] for d in load_course()}


@lru_cache(maxsize=1)
def sources_document() -> dict:
    """The shape services.beta_curriculum.book() reads for every subject."""
    chapters: dict = {}
    for data in _documents():
        rows = chapters.setdefault(data["grade"], {})
        rows.setdefault(data["chapter"]["id"], data["chapter"]["title"])
    books = []
    for grade, rows in sorted(chapters.items()):
        parts = [b for b in registry()["books"] if b["grade"] == grade]
        books.append({
            "id": f"ona-uz-g{grade}",
            "grade": grade,
            "title": f"Ona tili {grade}-sinf",
            "authors": "; ".join(dict.fromkeys(b["authors"] for b in parts)),
            "publisher": parts[0]["publisher"],
            "year": parts[0]["edition_year"],
            "file_name": ", ".join(b["file_name"] for b in parts),
            "chapters": [{"id": ident, "title": title} for ident, title in rows.items()],
        })
    return {"books": books}


def public_book(grade: int) -> dict:
    return next((b for b in sources_document()["books"] if b["grade"] == grade), {})
