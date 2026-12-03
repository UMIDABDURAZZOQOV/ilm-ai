"""Matematika lessons from the committed, textbook-validated lesson files.

The files under scripts/curriculum/mathematics/grade*/ were checked against the
school textbooks by tools/validate.py (every quote on its cited PDF page, page
text hashes in source_refs). The PDFs are not in Git, so this loader does not
re-read them; it rebuilds the same rows deterministically and checks only what
it can without the books: structure, unique keys and well-formed answers.

Public and private parts are separated here: a question's expected answer,
accepted forms, feedback and solution only ever live in `grading_spec`.
"""

from __future__ import annotations

import hashlib
import json
import re
from functools import lru_cache
from pathlib import Path

from services.math_answers import AnswerError, parse_expression, parse_number

SUBJECT = "matematika"
DIRECTORY = Path(__file__).resolve().parents[1] / "scripts/curriculum/mathematics"
KEY = re.compile(r"math-(\d+)-p(\d)-(\d\d)-r(\d+)")


# No backslash commands: inside JSON strings "\f" of "\frac" is a form feed,
# so the model writes plain forms the app's renderer understands.
AI_STYLE = (
    " MATEMATIKA: har bir ifoda, kasr, daraja va tenglamani $...$ ichida yozing, "
    "masalan $3/4$, $x^2$, $2x + 1 = 7$, $(8 - 3) * 4$. Teskari chiziq (\\) "
    "ishlatmang. Burchakni 60° ko'rinishida yozing. Ilova $...$ ni formula qilib "
    "chizadi. Iqtiboslarni (quotes) esa evidence dagi kabi aynan, o'zgartirmasdan "
    "ko'chiring. Yechimni qadamma-qadam, darslik usulida tushuntiring; yangi usul "
    "qo'shmang. Dalilda yoki savolda yo'q har bir son faqat $...$ ichidagi to'liq "
    "va to'g'ri tenglikda bo'lsin, masalan $720 = 2 * 360$ yoki "
    "$720 = 2^4 * 3^2 * 5$: server har bir tenglikni hisoblab tekshiradi, "
    "tekshirilmagan son bo'lsa javob qabul qilinmaydi."
)


def ai_style(context) -> str:
    """Extra AI instruction for Matematika so formulas render, else nothing."""
    return AI_STYLE if isinstance(context, dict) and context.get("subject") == SUBJECT else ""


# A TeX command written with one backslash in JSON loses it to a JSON escape:
# "\times" arrives as TAB + "imes", "\frac" as form feed + "rac". Lesson rows
# are frozen byte for byte (fingerprint, import check), so the stored text
# stays and the served copy gets its backslash back.
# "\n" is left alone: a real line break inside $$...$$ is legitimate.
_ESCAPED = {"\t": "t", "\f": "f", "\b": "b", "\r": "r", "\x0b": "v"}
_MATH_SPAN = re.compile(r"\$\$.+?\$\$|\$.+?\$", re.S)
_LOST_COMMAND = re.compile("([\t\f\b\r\x0b])(?=[A-Za-z])")


def repair_tex(value):
    """A copy of `value` with JSON-eaten backslashes restored inside $...$."""
    if isinstance(value, dict):
        return {k: repair_tex(v) for k, v in value.items()}
    if isinstance(value, list):
        return [repair_tex(v) for v in value]
    if not isinstance(value, str) or "$" not in value:
        return value
    fix = lambda span: _LOST_COMMAND.sub(lambda m: "\\" + _ESCAPED[m[1]], span[0])
    return _MATH_SPAN.sub(fix, value)


def fingerprint(document) -> str:
    return hashlib.sha256(
        json.dumps(document, sort_keys=True, ensure_ascii=False).encode()
    ).hexdigest()


_FILE = re.compile(r"g(\d+)p(\d)-ch(\d+)-")


def _files():
    """Lesson files in learning order: by chapter number, then book part.

    Grades 5-7 number chapters on across parts (part 2 starts at chapter 7),
    so this is their book order. Grade 10 has two books, Algebra (p1) and
    Geometriya (p2), taught side by side: their chapters interleave instead
    of every geometry lesson waiting behind the whole algebra book."""
    def order(path):
        match = _FILE.match(path.name)
        if not match:
            raise ValueError(f"math_bad_file_name:{path.name}")
        grade, part, chapter = (int(group) for group in match.groups())
        return grade, chapter, part, path.name
    return sorted(DIRECTORY.glob("grade*/g*p*-ch*.json"), key=order)


@lru_cache(maxsize=1)
def registry() -> dict:
    return json.loads((DIRECTORY / "books.json").read_text(encoding="utf-8"))


def _book(book_id: str) -> dict:
    return next(b for b in registry()["books"] if b["book_id"] == book_id)


def _figure(figures: dict, ident):
    if ident is None:
        return None
    if ident not in figures:
        raise ValueError(f"math_unknown_figure:{ident}")
    return {k: v for k, v in figures[ident].items() if k != "id"}


def _refs(refs, chapter_id):
    # tree/outline read chapter_id and printed_pages; math refs cite PDF pages.
    return [dict(ref, chapter_id=chapter_id, printed_pages=[]) for ref in refs]


def _question(q, figures, chapter_id):
    public = {"phase": q["phase"], "prompt": q["prompt"]}
    figure = _figure(figures, q.get("figure"))
    if figure:
        public["figure"] = figure
    if q.get("figures"):
        public["figures"] = [_figure(figures, ident) for ident in q["figures"]]
    solution = [{"body": step} for step in q["solution"]]
    feedback = {"correct": q["feedback"]["correct"], "incorrect": q["feedback"]["incorrect"]}
    if q["kind"] == "choice":
        options = [{"id": o["id"], "label": o["label"]} for o in q["options"]]
        public["options"] = options
        ids = [o["id"] for o in options]
        if q["answer"]["choice"] not in ids:
            raise ValueError(f"math_choice_answer_not_an_option:{q['key']}")
        return "concept_selection", public, {
            "kind": "choice", "choice_ids": ids, "expected_choice": q["answer"]["choice"],
            "feedback": feedback, "solution": solution,
        }
    answer = dict(q["answer"])
    try:
        if answer["type"] == "number":
            value = parse_number(answer["value"], unit=answer.get("unit"))
            if any(parse_number(f, unit=answer.get("unit")) != value for f in answer.get("accept", [])):
                raise ValueError(f"math_accepted_form_differs:{q['key']}")
        elif answer["type"] == "expression":
            parse_expression(answer["value"], answer["variables"])
        else:
            raise ValueError(f"math_unknown_answer_type:{q['key']}")
    except AnswerError as error:
        raise ValueError(f"math_invalid_answer:{q['key']}:{error}") from None
    public["answer_format"] = answer["type"]
    if answer.get("unit"):
        public["unit"] = answer["unit"]
    if answer["type"] == "expression":
        public["variables"] = list(answer["variables"])
    return "math_value", public, {
        "kind": "math_value",
        "answer": {k: answer[k] for k in ("type", "value", "accept", "unit", "variables") if k in answer},
        "feedback": feedback, "solution": solution,
    }


@lru_cache(maxsize=1)
def load_course() -> tuple:
    """Every lesson as an import document, numbered per grade in book order."""
    documents, keys, question_keys = [], set(), set()
    next_sequence: dict[int, int] = {}
    for path in _files():
        data = json.loads(path.read_text(encoding="utf-8"))
        if data.get("schema_version") != 1 or data.get("subject") != SUBJECT:
            raise ValueError(f"math_bad_file:{path.name}")
        grade, chapter = data["grade"], data["chapter"]
        book = _book(data["book_id"])
        for lesson in data["lessons"]:
            match = KEY.fullmatch(lesson["key"])
            if not match or int(match[1]) != grade or lesson["key"] in keys:
                raise ValueError(f"math_bad_lesson_key:{lesson['key']}")
            keys.add(lesson["key"])
            figures = {f["id"]: f for f in lesson.get("figures", [])}
            sequence = next_sequence.get(grade, 0) + 1
            next_sequence[grade] = sequence
            # Same shape as the other subjects' teaching cards, so the app's
            # lesson screen shows them unchanged: title, body, steps, sources.
            cards = []
            for card in lesson["cards"]:
                item = {"title": card["title"], "body": card["body"],
                        "source_refs": _refs(card["source_refs"], chapter["id"])}
                if card.get("figure"):
                    item["figure"] = _figure(figures, card["figure"])
                if card.get("figures"):  # several textbook pictures
                    item["figures"] = [_figure(figures, ident) for ident in card["figures"]]
                cards.append(item)
            examples = []
            for example in lesson["examples"]:
                steps = [{"body": step} for step in example["steps"]]
                steps.append({"body": "Javob: " + example["answer"]})
                item = {"title": example["title"], "body": example["problem"], "steps": steps,
                        "source_refs": _refs(example["source_refs"], chapter["id"])}
                if example.get("figure"):
                    item["figure"] = _figure(figures, example["figure"])
                if example.get("figures"):
                    item["figures"] = [_figure(figures, ident) for ident in example["figures"]]
                examples.append(item)
            assessments = []
            for q in lesson["assessments"]:
                if q["key"] in question_keys or not q["key"].startswith(lesson["key"] + ":q"):
                    raise ValueError(f"math_bad_question_key:{q['key']}")
                question_keys.add(q["key"])
                kind, public, grading = _question(q, figures, chapter["id"])
                assessments.append({
                    "key": q["key"], "phase": q["phase"], "response_kind": kind,
                    "public": public, "grading_spec": grading,
                    "source_refs": _refs(q["source_refs"], chapter["id"]),
                })
            documents.append({
                "key": lesson["key"],
                "grade": grade,
                "sequence": sequence,
                "revision": int(match[4]),
                "topic_id": lesson["key"],
                "title": lesson["title"],
                "content": {
                    "cards": cards,
                    "examples": examples,
                    "formulas": [],
                    "source_refs": _refs(lesson["source_refs"], chapter["id"]),
                    "xp_reward": lesson["xp_reward"],
                    "chapter": {"id": chapter["id"], "title": chapter["title"]},
                    "book": {"title": book["title"], "part": book["part"]},
                },
                "assessments": assessments,
            })
    return tuple(documents)


@lru_cache(maxsize=16)
def public_book(grade: int) -> dict:
    """Textbook metadata and chapter list for one grade (both parts)."""
    books = [b for b in registry()["books"] if b["grade"] == grade]
    if not books:
        return {}
    chapters, seen = [], set()
    for path in _files():
        data = json.loads(path.read_text(encoding="utf-8"))
        if data["grade"] == grade and data["chapter"]["id"] not in seen:
            seen.add(data["chapter"]["id"])
            chapters.append({"id": data["chapter"]["id"], "title": data["chapter"]["title"]})
    first = books[0]
    # Grades 5-7: one textbook in parts. Grade 10: two textbooks (Algebra and
    # Geometriya) by different authors, so both are named.
    authors = list(dict.fromkeys(b["authors"] for b in books))
    title = (f"Matematika {grade}-sinf" if len(authors) == 1
             else ", ".join(re.sub(rf"\s*{grade}-sinf.*$", "", b["title"]) for b in books) + f" {grade}-sinf")
    return {
        "id": f"math-uz-g{grade}",
        "grade": grade,
        "title": title,
        "authors": "; ".join(authors),
        "publisher": first["publisher"],
        "year": first["edition_year"],
        "file_name": ", ".join(b["file_name"] for b in books),
        "chapters": chapters,
    }


def sources_document() -> dict:
    """The shape services.beta_curriculum.book() reads for every subject."""
    grades = sorted({d["grade"] for d in load_course()})
    return {"books": [public_book(g) for g in grades]}
