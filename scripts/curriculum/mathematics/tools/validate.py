"""Validate Matematika lesson files against the schema and the textbooks.

usage (from the repo root):
  python scripts/curriculum/mathematics/tools/validate.py scripts/curriculum/mathematics/grade5/*.json
  python scripts/curriculum/mathematics/tools/validate.py --fill-refs FILE...   # compute source_refs

Every card, example and question carries `evidence`: quotes copied from the
textbook with their PDF page. A file passes only if every quote is really on
that page of a registered book, every answer is well formed and consistent,
every formula is valid KaTeX-style LaTeX and every figure is a supported kind.
`--fill-refs` writes the `source_refs` (file and page-text hashes) derived from
the evidence; without it the stored refs must already match.
"""
from __future__ import annotations

import json
import re
import sys
import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[3]))

import graph_expr  # noqa: E402
import mathsrc  # noqa: E402
from services.math_answers import AnswerError, parse_expression, parse_number  # noqa: E402

LATEX_COMMANDS = {
    "frac", "dfrac", "tfrac", "sqrt", "cdot", "times", "div", "pm", "mp", "le", "ge", "leq", "geq",
    "ne", "neq", "approx", "pi", "angle", "triangle", "circ", "degree", "overline", "underline",
    "left", "right", "text", "mathrm", "mathbf", "infty", "in", "notin", "cup", "cap", "subset",
    "emptyset", "varnothing", "parallel", "perp", "cong", "sim", "alpha", "beta", "gamma",
    "Delta", "delta", "quad", "qquad", "dots", "ldots", "cdots", "%", ",", ";", " ", "{", "}",
    "lt", "gt", "overrightarrow", "vec", "widehat", "hat", "bar", "square", "boxed", "colon",
    "begin", "end", "hline", "\\", "Rightarrow", "Leftrightarrow", "to", "mid", "nmid", "lvert",
    "rvert", "vert", "lfloor", "rfloor", "sin", "cos", "tan", "cot", "log", "ln", "lg", "max", "min",
    # Grade 10: tg/ctg as \operatorname{tg}, inverse trigonometry, angle letters.
    # All checked to parse in the released app's renderer (flutter_math_fork).
    "operatorname", "arcsin", "arccos", "arctan", "exp", "theta", "phi", "varphi", "omega",
    "sigma", "lambda", "mu", "rho", "epsilon", "varepsilon", "tau", "psi",
}
LATEX_ENVIRONMENTS = {"array", "cases", "aligned", "matrix", "pmatrix"}
FIGURE_KINDS = {"number_line", "fraction_model", "bar_chart", "table", "graph", "geometry", "place_value", "cubes", "image"}
MEDIA_DIR = Path(os.environ.get("ILM_MEDIA_DIR") or (HERE.parents[4] / "ilm-ai-media")).resolve()
# Mentioning the textbook is fine (the owner wants lessons to follow it openly), but the
# learner cannot see its pictures: a question that points at a picture needs a figure.
RELEASED_WITH_LOST_BACKSLASH = ("math-7-p1-01-r1.cards[0].body",)
PICTURE_REFERENCE = re.compile(r"\b(rasm\w*|chizmadagi|chizmada\b)", re.I)
PHASES = {"guided", "independent"}
KINDS = {"choice", "number", "expression"}
MIN_QUOTE = 12
# o\u2018/g\u2018 use \u2018 (U+2018) and the tutuq belgisi uses \u2019 (U+2019), like the other subjects.
ASCII_APOSTROPHE = re.compile(r"[a-zA-Z](['\u02bb\u02bc`])[a-zA-Z]")


class Problems:
    def __init__(self, name: str):
        self.name, self.items = name, []

    def add(self, where: str, message: str) -> None:
        self.items.append(f"{self.name}: {where}: {message}")


def text_fields(where: str, value: str, problems: Problems) -> None:
    """Check prose: Uzbek apostrophe and balanced, whitelisted LaTeX."""
    if not isinstance(value, str) or not value.strip():
        problems.add(where, "empty text")
        return
    outside = re.sub(r"\$\$.*?\$\$|\$.*?\$", "", value, flags=re.S)
    if ASCII_APOSTROPHE.search(outside):
        problems.add(where, "use ‘ (U+2018) in o‘/g‘ and ’ (U+2019) for tutuq belgisi, never ' ʻ ʼ `")
    if (value.count("$") - value.count("\\$")) % 2:
        problems.add(where, "unbalanced $ … $")
        return
    for math in re.findall(r"\$\$(.*?)\$\$|\$(.*?)\$", value, flags=re.S):
        latex = math[0] or math[1]
        if latex.count("{") - latex.count("\\{") != latex.count("}") - latex.count("\\}"):
            problems.add(where, f"unbalanced braces in ${latex}$")
        for command in re.findall(r"\\([A-Za-z]+|.)", latex):
            if command not in LATEX_COMMANDS:
                problems.add(where, f"LaTeX \\{command} is not supported by the app renderer")
        lost = re.search("[\t\f\b\r\x0b]([A-Za-z]*)", latex)
        if lost and where.endswith(RELEASED_WITH_LOST_BACKSLASH):
            # Released row; the server restores the backslash when serving it.
            # Editing this text would break the frozen release, so leave it.
            lost = None
        if lost:
            # JSON read "\times" as TAB + "imes": the backslash must be doubled in the file.
            name = {"\t": "t", "\f": "f", "\b": "b", "\r": "r", "\x0b": "v"}[lost[0][0]] + lost[1]
            problems.add(where, f"write \\\\{name} with two backslashes in JSON; \\{name[0]} became a control character")
        if re.search(r"(?<!\^)(?<!\^\{)\\circ", latex):
            problems.add(where, f"write degrees as 60^\\circ (with ^), not 60\\circ: ${latex}$")
        if "\\begin" not in latex and re.search(r"\\\\[A-Za-z]", latex):
            # "\\frac" outside a cases/array row break renders as a line break
            # followed by the letters "frac": the backslash was doubled twice.
            problems.add(where, f"doubled backslash outside an environment (write one \\ in the string): ${latex}$")
        for env in re.findall(r"\\begin\{(\w+)\}", latex):
            if env not in LATEX_ENVIRONMENTS:
                problems.add(where, f"LaTeX environment {env} is not supported")


def evidence(where: str, item: dict, default_book: str, problems: Problems, pages_used: dict) -> None:
    quotes = item.get("evidence")
    if not isinstance(quotes, list) or not quotes:
        problems.add(where, "needs evidence: [{pdf_page, quote}] copied from the textbook")
        return
    for index, quote in enumerate(quotes):
        spot = f"{where}.evidence[{index}]"
        book_id = quote.get("book_id", default_book)
        page, text = quote.get("pdf_page"), quote.get("quote", "")
        if not isinstance(page, int):
            problems.add(spot, "pdf_page must be an integer")
            continue
        if len(re.sub(r"\s", "", text)) < MIN_QUOTE:
            problems.add(spot, f"quote too short (min {MIN_QUOTE} non-space characters)")
            continue
        try:
            found = mathsrc.quote_on_page(book_id, page, text)
        except SystemExit as error:
            problems.add(spot, str(error))
            continue
        if not found:
            hits = [i + 1 for i, page_text in enumerate(mathsrc.pages(book_id))
                    if mathsrc.match_key(text) in mathsrc.match_key(page_text)]
            hint = f" (it is on PDF page(s) {hits})" if hits else " (not in this book at all)"
            problems.add(spot, f"quote not found on {book_id} PDF page {page}{hint}")
            continue
        pages_used.setdefault(book_id, set()).add(page)


def refs_for(pages_used: dict) -> list[dict]:
    return [mathsrc.source_ref(book_id, sorted(pages)) for book_id, pages in sorted(pages_used.items())]


def check_refs(where: str, item: dict, pages_used: dict, fill: bool, problems: Problems) -> None:
    expected = refs_for(pages_used)
    if fill:
        item["source_refs"] = expected
    elif item.get("source_refs") != expected:
        problems.add(where, "source_refs missing or stale; run validate.py --fill-refs")


def figure(where: str, fig: dict, problems: Problems) -> None:
    kind = fig.get("kind")
    if kind not in FIGURE_KINDS:
        problems.add(where, f"figure kind {kind!r} not in {sorted(FIGURE_KINDS)}")
        return
    need = {
        "number_line": ["min", "max", "step"],
        "fraction_model": ["shape", "parts", "shaded"],
        "bar_chart": ["bars"],
        "table": ["header", "rows"],
        "graph": ["x_range", "y_range"],
        "geometry": ["points"],
        "place_value": ["columns", "digits"],
        "cubes": ["cubes"],
        "image": ["src", "width", "height"],
    }[kind]
    for key in need:
        if key not in fig:
            problems.add(where, f"{kind} figure needs {key!r}")
    if kind == "image":
        # A textbook picture cut by tools/pictures.py: the file must exist in
        # the media folder with the size the lesson states.
        src = str(fig.get("src", ""))
        path = MEDIA_DIR / src
        if not re.fullmatch(r"[a-z0-9\-]+(/[a-z0-9\-]+)*\.webp", src) or not path.is_file():
            problems.add(where, f"image {src!r} not found in {MEDIA_DIR}; cut it with tools/pictures.py")
        else:
            from PIL import Image

            with Image.open(path) as picture:
                if (picture.width, picture.height) != (fig.get("width"), fig.get("height")):
                    problems.add(where, f"image {src!r} is {picture.width}x{picture.height}, not "
                                        f"{fig.get('width')}x{fig.get('height')}")
    if kind == "fraction_model" and not (0 <= fig.get("shaded", -1) <= fig.get("parts", 0) <= 24):
        problems.add(where, "fraction_model needs 0 <= shaded <= parts <= 24")
    if kind == "graph":
        for function in fig.get("functions", []):
            # The app's own reading of the formula, not SymPy's (graph_expr.py).
            for problem in graph_expr.check(function.get("expr", "")):
                problems.add(where, f"graph function: {problem}")
    if kind == "cubes":
        cubes = fig.get("cubes", [])
        if not cubes or not all(isinstance(c, list) and len(c) == 3 and all(isinstance(v, int) and 0 <= v < 8 for v in c) for c in cubes):
            problems.add(where, "cubes needs a list of [x, y, z] integer cells, each 0..7")
        elif len({tuple(c) for c in cubes}) != len(cubes):
            problems.add(where, "cubes lists the same cell twice")
    if kind == "geometry":
        points = fig.get("points", {})
        for group in ("segments", "polygons"):
            for shape in fig.get(group, []):
                for name in shape:
                    if name not in points:
                        problems.add(where, f"{group} uses unknown point {name!r}")
        for angle in fig.get("angles", []):
            for name in (angle.get("vertex"), angle.get("from"), angle.get("to")):
                if name not in points:
                    problems.add(where, f"angle uses unknown point {name!r}")


def assessment(where: str, q: dict, lesson_key: str, figures: set, problems: Problems) -> None:
    if not str(q.get("key", "")).startswith(lesson_key + ":q"):
        problems.add(where, f"key must look like {lesson_key}:q1")
    if q.get("phase") not in PHASES:
        problems.add(where, f"phase must be one of {sorted(PHASES)}")
    kind = q.get("kind")
    if kind not in KINDS:
        problems.add(where, f"kind must be one of {sorted(KINDS)}")
        return
    text_fields(f"{where}.prompt", q.get("prompt", ""), problems)
    prompt = q.get("prompt", "")
    if PICTURE_REFERENCE.search(prompt) and not (q.get("figure") or q.get("figures")):
        problems.add(where, "prompt refers to a picture/shape but has no figure; attach a figure or describe it fully")
    if q.get("figure") and q["figure"] not in figures:
        problems.add(where, f"unknown figure {q['figure']!r}")
    for ident in q.get("figures") or []:
        if ident not in figures:
            problems.add(where, f"unknown figure {ident!r}")
    answer = q.get("answer", {})
    if kind == "choice":
        options = q.get("options", [])
        ids = [option.get("id") for option in options]
        if not 3 <= len(options) <= 4 or len(set(ids)) != len(ids):
            problems.add(where, "choice needs 3-4 options with unique ids")
        labels = [option.get("label", "") for option in options]
        if len(set(labels)) != len(labels):
            problems.add(where, "choice option labels must differ")
        for option in options:
            text_fields(f"{where}.option {option.get('id')}", option.get("label", ""), problems)
        if answer.get("choice") not in ids:
            problems.add(where, "answer.choice must be one of the option ids")
    elif kind == "number":
        if answer.get("type") != "number":
            problems.add(where, "number question needs answer.type = 'number'")
        try:
            value = parse_number(answer.get("value", ""), unit=answer.get("unit"))
            for form in answer.get("accept", []):
                if parse_number(form, unit=answer.get("unit")) != value:
                    problems.add(where, f"accepted form {form!r} differs from value")
        except AnswerError as error:
            problems.add(where, f"answer.value not a number: {error}")
    elif kind == "expression":
        variables = answer.get("variables", [])
        if answer.get("type") != "expression" or not variables:
            problems.add(where, "expression question needs answer.type='expression' and variables")
        else:
            try:
                parse_expression(answer.get("value", ""), variables)
            except AnswerError as error:
                problems.add(where, f"answer.value not a valid expression: {error}")
    feedback = q.get("feedback", {})
    for key in ("correct", "incorrect"):
        text_fields(f"{where}.feedback.{key}", feedback.get(key, ""), problems)
    steps = q.get("solution", [])
    if not steps:
        problems.add(where, "solution needs at least one step")
    for index, step in enumerate(steps):
        text_fields(f"{where}.solution[{index}]", step if isinstance(step, str) else "", problems)


def lesson(path: Path, data: dict, index: int, les: dict, fill: bool, problems: Problems) -> None:
    key = les.get("key", "")
    where = f"lessons[{index}] {key}"
    if not re.fullmatch(rf"math-{data.get('grade')}-p\d-\d\d-r\d", key):
        problems.add(where, f"key must look like math-{data.get('grade')}-p1-01-r1")
    text_fields(f"{where}.title", les.get("title", ""), problems)
    if les.get("xp_reward") != 20:
        problems.add(where, "xp_reward must be 20")
    book_id = data.get("book_id")
    lesson_pages: dict = {}
    figures = {}
    for f_index, fig in enumerate(les.get("figures", [])):
        if not fig.get("id") or fig["id"] in figures:
            problems.add(f"{where}.figures[{f_index}]", "figure needs a unique id")
        figures[fig.get("id")] = fig
        figure(f"{where}.figure {fig.get('id')}", fig, problems)
        for caption in ("title", "caption"):
            if fig.get(caption):
                text_fields(f"{where}.figure {fig.get('id')}.{caption}", fig[caption], problems)

    cards = les.get("cards", [])
    if not 2 <= len(cards) <= 6:
        problems.add(where, "needs 2-6 cards")
    for c_index, card in enumerate(cards):
        spot = f"{where}.cards[{c_index}]"
        text_fields(f"{spot}.title", card.get("title", ""), problems)
        text_fields(f"{spot}.body", card.get("body", ""), problems)
        if card.get("figure") and card["figure"] not in figures:
            problems.add(spot, f"unknown figure {card['figure']!r}")
        for ident in card.get("figures") or []:
            if ident not in figures:
                problems.add(spot, f"unknown figure {ident!r}")
        used: dict = {}
        evidence(spot, card, book_id, problems, used)
        check_refs(spot, card, used, fill, problems)
        for book, pages in used.items():
            lesson_pages.setdefault(book, set()).update(pages)

    examples = les.get("examples", [])
    if not 1 <= len(examples) <= 4:
        problems.add(where, "needs 1-4 worked examples")
    for e_index, example in enumerate(examples):
        spot = f"{where}.examples[{e_index}]"
        for field in ("title", "problem", "answer"):
            text_fields(f"{spot}.{field}", example.get(field, ""), problems)
        if PICTURE_REFERENCE.search(example.get("problem", "")) and not (example.get("figure") or example.get("figures")):
            problems.add(spot, "problem refers to a picture but has no figure")
        steps = example.get("steps", [])
        if not steps:
            problems.add(spot, "needs steps")
        for s_index, step in enumerate(steps):
            text_fields(f"{spot}.steps[{s_index}]", step if isinstance(step, str) else "", problems)
        if example.get("figure") and example["figure"] not in figures:
            problems.add(spot, f"unknown figure {example['figure']!r}")
        for ident in example.get("figures") or []:
            if ident not in figures:
                problems.add(spot, f"unknown figure {ident!r}")
        used = {}
        evidence(spot, example, book_id, problems, used)
        check_refs(spot, example, used, fill, problems)
        for book, pages in used.items():
            lesson_pages.setdefault(book, set()).update(pages)

    questions = les.get("assessments", [])
    if not 5 <= len(questions) <= 10:
        problems.add(where, "needs 5-10 assessments")
    typed = [q for q in questions if q.get("kind") in {"number", "expression"}]
    if len(typed) < 2:
        problems.add(where, "at least 2 assessments must be typed answers (number or expression)")
    keys = [q.get("key") for q in questions]
    if len(set(keys)) != len(keys):
        problems.add(where, "assessment keys must be unique")
    for q_index, q in enumerate(questions):
        spot = f"{where}.assessments[{q_index}]"
        assessment(spot, q, key, set(figures), problems)
        used = {}
        evidence(spot, q, book_id, problems, used)
        check_refs(spot, q, used, fill, problems)
        for book, pages in used.items():
            lesson_pages.setdefault(book, set()).update(pages)
    check_refs(where, les, lesson_pages, fill, problems)


def validate(path: Path, fill: bool) -> list[str]:
    problems = Problems(path.name)
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as error:
        return [f"{path.name}: invalid JSON: {error}"]
    for key, expected in (("schema_version", 1), ("subject", "matematika"), ("language", "uz")):
        if data.get(key) != expected:
            problems.add("top", f"{key} must be {expected!r}")
    if not isinstance(data.get("grade"), int):
        problems.add("top", "grade must be an integer")
    try:
        registered = mathsrc.book(data.get("book_id", ""))
        if registered["grade"] != data.get("grade"):
            problems.add("top", "book_id grade differs from file grade")
    except SystemExit as error:
        problems.add("top", str(error))
        return problems.items
    chapter = data.get("chapter", {})
    if not chapter.get("id") or not isinstance(chapter.get("order"), int):
        problems.add("chapter", "needs id, title and integer order")
    text_fields("chapter.title", chapter.get("title", ""), problems)
    keys = []
    for index, les in enumerate(data.get("lessons", [])):
        keys.append(les.get("key"))
        lesson(path, data, index, les, fill, problems)
    if not keys:
        problems.add("top", "no lessons")
    if len(set(keys)) != len(keys):
        problems.add("top", "lesson keys must be unique")
    # The right option must not sit in the same place every time, or the
    # learner picks the position instead of the answer.
    positions = []
    for les in data.get("lessons", []):
        for q in les.get("assessments", []):
            ids = [o.get("id") for o in q.get("options", [])] if q.get("kind") == "choice" else []
            if q.get("answer", {}).get("choice") in ids:
                positions.append(ids.index(q["answer"]["choice"]))
    if len(positions) >= 12:
        common = max(positions.count(p) for p in set(positions))
        if common > 0.7 * len(positions):
            problems.add("top", f"the right option is in the same position in {common} of {len(positions)} "
                                "choice questions: vary where it stands")
    if fill and not problems.items:
        path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return problems.items


def main(argv: list[str]) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    fill = "--fill-refs" in argv
    files = [Path(arg) for arg in argv if not arg.startswith("--")]
    if not files:
        print(__doc__)
        return 2
    failed = 0
    for path in files:
        problems = validate(path, fill)
        if problems:
            failed += 1
            print(f"FAIL {path}")
            for problem in problems:
                print("  -", problem)
        else:
            print(f"OK   {path}" + (" (source_refs written)" if fill else ""))
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
