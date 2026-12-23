"""Write a chapter file from a short Python spec, then validate it.

A spec is a small Python file per chapter:

    from lessonspec import *
    start("ona-uz-g5-p1", 1, "O‘zbekiston — Vatanim manim!", "grade5/g5p1-ch01-vatan.json", first=1)
    lesson("Uchburchaklar va to‘rtburchaklar",
        figures=[pic("geometriya-9/p006-balandlik.webp", 6, "1"),
                 geo("f1", points={"A": [0, 0], ...}, polygons=[["A", "B", "C"]])],
        cards=[card("Ichki burchaklar", "Uchburchak ... $180^\\circ$.", 6, "ichki bur - chaklarining yig‘indisi 180°", fig="f1")],
        examples=[ex("Balandlik", "...", ["...", "..."], "$50^\\circ$, $85^\\circ$", 6, "uchburchakning A va B uchidagi")],
        qs=[num("...", "50", ["...", "..."], 6, "quote"),
            ch("...", ["right", "wrong 1", "wrong 2"], ["..."], 6, "quote")])
    finish()

- `num(prompt, value, solution, page, quote, ...)` is a typed number answer;
  `expr(...)` a polynomial with `variables`; `ch(prompt, options, ...)` a
  choice whose FIRST option is the right one (it is placed by a stable hash
  of the question key, so the right answer is not always first).
- The first three questions of a lesson are "guided", the rest "independent".
- Feedback is written from the solution: the last step for a right answer,
  the first step as a hint for a wrong one; pass `right=`/`hint=` to override.
- `pic(src, page, region)` cuts a textbook picture with tools/pictures.py
  the first time (region = number from `pictures.py scan`, or "x0,y0,x1,y1")
  and reuses the file after that.
- `finish()` writes the JSON and runs `validate.py --fill-refs` on it.
"""
from __future__ import annotations

import contextlib
import hashlib
import io
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ONA = HERE.parent
CURRICULUM_TOOLS = ONA.parent / "tools"
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(CURRICULUM_TOOLS))
import onasrc as mathsrc  # noqa: E402

_state: dict = {}


def start(book_id: str, chapter_no: int, title: str, out: str, first: int) -> None:
    """Begin a chapter: lesson numbers start at `first` (continuous within a book)."""
    grade = mathsrc.book(book_id)["grade"]
    part = mathsrc.book(book_id)["part"]
    _state.clear()
    _state.update(book=book_id, grade=grade, part=part, out=ONA / out, next=first, lessons=[],
                  chapter={"id": f"ona-{grade}-p{part}-ch{chapter_no:02d}", "order": chapter_no, "title": title})


def _ev(page, quote, book=None):
    pairs = [(page, quote)] if isinstance(page, int) else list(zip(page, quote))
    out = []
    for p, q in pairs:
        item = {"pdf_page": p, "quote": q}
        if book:
            item["book_id"] = book
        out.append(item)
    return out


def card(title, body, page, quote, fig=None, figs=None, rule=False):
    c = {"title": title, "body": body, "evidence": _ev(page, quote)}
    if rule:
        c["rule"] = True
    if fig:
        c["figure"] = fig
    if figs:
        c["figures"] = list(figs)
    return c


def ex(title, problem, steps, answer, page, quote, fig=None):
    e = {"title": title, "problem": problem, "steps": list(steps), "answer": answer, "evidence": _ev(page, quote)}
    if fig:
        e["figure"] = fig
    return e


def _q(kind, prompt, answer, solution, page, quote, fig, variant, right, hint, extra):
    q = {"kind": kind, "prompt": prompt}
    if fig:
        q["figure"] = fig
    q.update(extra)
    q["answer"] = answer
    solution = [solution] if isinstance(solution, str) else list(solution)
    q["feedback"] = {"correct": right or ("To‘g‘ri! " + solution[-1]),
                     "incorrect": hint or ("Yana bir bor qarang: " + solution[0])}
    q["solution"] = solution
    q["evidence"] = _ev(page, quote)
    if variant:
        q["variant_of_book_task"] = True
    return q


def rule(title, body, page, quote, fig=None, figs=None):
    """A card stating the book's rule ("Yodda tuting" / "Qoida" box), quoted."""
    return card(title, body, page, quote, fig=fig, figs=figs, rule=True)


def txt(prompt, value, solution, page, quote, fig=None, accept=None, variant=False, right=None, hint=None):
    """A typed answer: a word or short phrase, compared after normalising case,
    apostrophes (o‘ g‘ ’), spaces and end punctuation. `accept` lists other
    spellings that are also right (e.g. both orders of two words)."""
    answer = {"type": "text", "value": str(value)}
    if accept:
        answer["accept"] = list(accept)
    return _q("text", prompt, answer, solution, page, quote, fig, variant, right, hint, {})


def num(prompt, value, solution, page, quote, fig=None, accept=None, unit=None, variant=False, right=None, hint=None):
    answer = {"type": "number", "value": str(value)}
    if unit:
        answer["unit"] = unit
    if accept:
        answer["accept"] = list(accept)
    return _q("number", prompt, answer, solution, page, quote, fig, variant, right, hint, {})


def expr(prompt, value, variables, solution, page, quote, fig=None, variant=False, right=None, hint=None):
    answer = {"type": "expression", "value": value, "variables": list(variables)}
    return _q("expression", prompt, answer, solution, page, quote, fig, variant, right, hint, {})


def ch(prompt, options, solution, page, quote, fig=None, variant=False, right=None, hint=None):
    q = _q("choice", prompt, {"choice": None}, solution, page, quote, fig, variant, right, hint,
           {"options": list(options)})
    return q


def pic(src, page, region, book=None, raw=False):
    """A textbook picture: cut once with pictures.py, then reused.

    raw=True cuts exactly the box "x0,y0,x1,y1" with no growing or erasing;
    use it where the automatic cut pulls in a neighbour or drops a stroke."""
    import pictures
    from PIL import Image

    target = pictures.MEDIA / src
    if not target.exists():
        item = mathsrc.book(book or _state["book"])
        pdf = str(mathsrc.sources_dir() / item["file_name"])
        with contextlib.redirect_stdout(io.StringIO()):
            if raw:
                import pymupdf
                box = pymupdf.Rect(*map(float, str(region).split(",")))
                pictures._save(pictures.render_clean(pdf, page, box), src)
            else:
                pictures.cut(pdf, page, str(region), src)
    w, h = Image.open(target).size
    return {"id": Path(src).stem, "kind": "image", "src": src, "width": w, "height": h}


def geo(fid, **spec):
    return {"id": fid, "kind": "geometry", **spec}


def graph(fid, x_range, y_range, functions, points=None, **more):
    return {"id": fid, "kind": "graph", "x_range": list(x_range), "y_range": list(y_range),
            "functions": [f if isinstance(f, dict) else {"expr": f[0], "label": f[1]} for f in functions],
            "points": points or [], **more}


def table(fid, header, rows, **more):
    return {"id": fid, "kind": "table", "header": header, "rows": rows, **more}


def lesson(title, figures=(), cards=(), examples=(), qs=()):
    n = _state["next"]
    _state["next"] += 1
    key = f"ona-{_state['grade']}-p{_state['part']}-{n:02d}-r1"
    out_qs = []
    for i, q in enumerate(qs, start=1):
        q = dict(q)
        qkey = f"{key}:q{i}"
        body = {"key": qkey, "phase": "guided" if i <= 3 else "independent"}
        if q["kind"] == "choice":
            options = q.pop("options")
            others = options[1:]
            pos = int(hashlib.sha256(qkey.encode()).hexdigest(), 16) % len(options)
            ordered = others[:pos] + [options[0]] + others[pos:]
            q["options"] = [{"id": f"o{j + 1}", "label": label} for j, label in enumerate(ordered)]
            q["answer"] = {"choice": f"o{pos + 1}"}
            # keep the documented key order: options before answer
            q = {k: q[k] for k in ["kind", "prompt", *(["figure"] if "figure" in q else []), "options", "answer",
                                     "feedback", "solution", "evidence",
                                     *(["variant_of_book_task"] if "variant_of_book_task" in q else [])]}
        body.update(q)
        out_qs.append(body)
    les = {"key": key, "sequence": n, "title": title, "xp_reward": 20}
    if figures:
        les["figures"] = list(figures)
    les["cards"] = list(cards)
    les["examples"] = list(examples)
    les["assessments"] = out_qs
    _state["lessons"].append(les)
    return les


def finish() -> int:
    data = {"schema_version": 1, "subject": "ona_tili", "language": "uz", "grade": _state["grade"],
            "book_id": _state["book"], "chapter": _state["chapter"], "lessons": _state["lessons"]}
    out = _state["out"]
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    result = subprocess.run([sys.executable, str(HERE / "validate.py"), "--fill-refs", str(out)],
                            capture_output=True, text=True, encoding="utf-8")
    print(result.stdout + result.stderr)
    return result.returncode
