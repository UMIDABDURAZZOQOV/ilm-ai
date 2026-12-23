"""Geografiya lessons from the committed, textbook-validated lesson files.

The files under scripts/curriculum/geografiya/grade*/ were checked against the
school textbooks by tools/validate.py (every quote on its cited PDF page, page
text hashes in source_refs). The PDFs are not in Git, so this loader rebuilds
the rows deterministically and checks only structure and keys.

Questions use Matematika's public shapes (a choice, or a number with an optional
unit), so the app shows them on the same screens. Expected answers, accepted
forms, feedback and solutions live only in `grading_spec`.
"""

from __future__ import annotations

import hashlib
import json
import re
from functools import lru_cache
from pathlib import Path

from services.math_answers import AnswerError, parse_number

SUBJECT = "geografiya"
DIRECTORY = Path(__file__).resolve().parents[1] / "scripts/curriculum/geografiya"
KEY = re.compile(r"geo-(\d+)-p(\d)-(\d\d)-r(\d+)")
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
            raise ValueError(f"geografiya_bad_file:{path.name}")
        order.append((data["grade"], data["book_id"], data["chapter"]["order"], path))
        del data
    for *_, path in sorted(order):
        yield json.loads(path.read_text(encoding="utf-8"))


@lru_cache(maxsize=1)
def registry() -> dict:
    return json.loads((DIRECTORY / "books.json").read_text(encoding="utf-8"))


def _refs(refs, chapter_id, topic_id):
    return [dict(ref, chapter_id=chapter_id, topic_id=topic_id, printed_pages=[]) for ref in refs]


def _with_figures(item, source, figures):
    """Copy a card's, example's or question's pictures and tables onto `item`."""
    for field in ("figure", "figures"):
        if not source.get(field):
            continue
        idents = source[field] if field == "figures" else [source[field]]
        if any(ident not in figures for ident in idents):
            raise ValueError(f"geografiya_unknown_figure:{idents}")
        shown = [{k: v for k, v in figures[ident].items() if k != "id"} for ident in idents]
        item[field] = shown if field == "figures" else shown[0]
    return item


def _question(q, figures):
    public = _with_figures({"phase": q["phase"], "prompt": plain(q["prompt"])}, q, figures)
    grading = {
        "feedback": {k: plain(q["feedback"][k]) for k in ("correct", "incorrect")},
        "solution": [{"body": plain(step)} for step in q["solution"]],
    }
    if q["kind"] == "choice":
        public["options"] = [{"id": o["id"], "label": plain(o["label"])} for o in q["options"]]
        ids = [o["id"] for o in q["options"]]
        if q["answer"]["choice"] not in ids:
            raise ValueError(f"geografiya_choice_answer_not_an_option:{q['key']}")
        return "concept_selection", public, dict(
            grading, kind="choice", choice_ids=ids, expected_choice=q["answer"]["choice"])
    answer = q["answer"]
    if q["kind"] != "number" or answer["type"] != "number":
        raise ValueError(f"geografiya_bad_answer:{q['key']}")
    try:
        for form in (answer["value"], *answer.get("accept", [])):
            parse_number(form, unit=answer.get("unit"))
    except AnswerError as error:
        raise ValueError(f"geografiya_invalid_answer:{q['key']}:{error}") from None
    public["answer_format"] = "number"
    if answer.get("unit"):
        public["unit"] = answer["unit"]
    return "math_value", public, dict(
        grading, kind="math_value",
        answer={k: answer[k] for k in ("type", "value", "accept", "unit") if k in answer})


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
                raise ValueError(f"geografiya_bad_lesson_key:{key}")
            keys.add(key)
            figures = {f["id"]: f for f in lesson.get("figures", [])}
            sequences[grade] = sequences.get(grade, 0) + 1

            def refs(item):
                return _refs(item["source_refs"], chapter["id"], key)

            assessments = []
            for q in lesson["assessments"]:
                if q["key"] in question_keys or not q["key"].startswith(key + ":q"):
                    raise ValueError(f"geografiya_bad_question_key:{q['key']}")
                question_keys.add(q["key"])
                kind, public, grading = _question(q, figures)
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
                    "cards": [_with_figures({"title": plain(c["title"]), "body": plain(c["body"]),
                                             "rule": bool(c.get("rule")), "source_refs": refs(c)}, c, figures)
                              for c in lesson["cards"]],
                    "examples": [_with_figures({"title": plain(e["title"]), "body": plain(e["problem"]),
                                                "steps": [{"body": plain(s)} for s in e["steps"]]
                                                + [{"body": "Javob: " + plain(e["answer"])}],
                                                "source_refs": refs(e)}, e, figures)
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
            "id": f"geo-uz-g{grade}",
            "grade": grade,
            "title": f"Geografiya {grade}-sinf",
            "authors": "; ".join(dict.fromkeys(b["authors"] for b in parts)),
            "publisher": parts[0]["publisher"],
            "year": parts[0]["edition_year"],
            "file_name": ", ".join(b["file_name"] for b in parts),
            "chapters": [{"id": ident, "title": title} for ident, title in rows.items()],
        })
    return {"books": books}


def public_book(grade: int) -> dict:
    return next((b for b in sources_document()["books"] if b["grade"] == grade), {})
