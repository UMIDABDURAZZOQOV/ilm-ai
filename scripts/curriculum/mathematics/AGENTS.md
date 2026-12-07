# Matematika lessons — instructions for the authoring agent

You write ILM AI’s **Matematika** lessons for Uzbek school students (grades 5–11).
ILM AI is a Duolingo-style learning app. Every lesson must be built **only from the
official school textbook**. The app shows "Maktab darsliklari asosida tuzilgan" on every
lesson, and that promise must be literally true.

## Scope: what you may touch

- Write only inside `scripts/curriculum/mathematics/grade*/` (grade5, grade6, grade7, ...),
  `scripts/curriculum/mathematics/PROGRESS.md`, and the picture folder `../ilm-ai-media/`
  (files written by `tools/pictures.py`).
- The book PDFs are in `../ilm-ai-math-sources/oliygoh/`, under the `file_name` that
  `books.json` gives. Pass that path to `pictures.py`.
- Never edit `tools/`, `books.json`, `AGENTS.md`, `services/`, the app, or any other
  subject. If a tool seems wrong, write the problem in `PROGRESS.md` and stop.
- Commit your work on the current branch (`content/mathematics`) with a clear message,
  one commit per chapter. Never push, merge, rebase or switch branches.

## Sources

The books are registered in `books.json`. Read them **only** through the tool, so the text
you quote is exactly the text the validator checks:

```
python scripts/curriculum/mathematics/tools/mathsrc.py books
python scripts/curriculum/mathematics/tools/mathsrc.py toc math-uz-g5-p1
python scripts/curriculum/mathematics/tools/mathsrc.py pages math-uz-g5-p1 8 12
python scripts/curriculum/mathematics/tools/mathsrc.py find math-uz-g5-p1 "1 million = 1 000 000"
```

Page numbers are **PDF page numbers**: the first page of the file is 1. They are not the
numbers printed on the pages.

## The textbook-only rule (most important)

1. Every definition, rule, method, example and task comes from the book's pages for that
   topic. Do not add methods, facts, formulas, history or real-world data that the book
   does not have, even if they are correct.
2. You may rephrase in simpler, friendly Uzbek for a student of that grade, and split long text
   into short cards. Meaning, numbers and method must stay the book's.
3. Every card, worked example and question has `evidence`: one or more
   `{"pdf_page": N, "quote": "..."}` objects. Each quote is copied **character for character**
   from `mathsrc.py pages` output: at least 12 non-space characters, from a page that
   really supports that item. The validator rejects any quote that is not on that page.
4. Questions come from the book's exercises and tasks for the topic: "Mashq qiling",
   "Amaliy topshiriq", numbered tasks and "Qarang va o‘rganing" examples.
   - You may change the numbers of a book task to make a fresh variant. The method must
     stay the same. Mark the question `"variant_of_book_task": true`, and quote the
     original book task as its evidence.
   - Never invent a new task type the book does not practise.
5. If the PDF text of a page is unreadable, for example a picture-only table, skip that
   material rather than guess. Note it in `PROGRESS.md`.
6. **Every question must be answerable from the app screen alone.** The learner has the
   lesson in the app, not the textbook's pictures.
   - Mentioning the textbook is fine: the lessons openly follow it.
   - Every number and fact the learner needs must be in the prompt, or drawn in a figure
     attached to that question.
   - A question that says "rasmdagi" or "chizmadagi" must have a figure. The validator
     checks this.
   - Never let a figure or table simply show the answer to the question it sits next to.

## Lesson plan

- **One file per chapter (bob) of a book part:**
  `grade5/g5p1-ch01-natural-sonlar.json`, `grade5/g5p1-ch02-...json`, and so on.
- **One lesson per topic in the book's MUNDARIJA, in book order.**
  - Fold an "Eslang" review section into the first lesson of its chapter.
  - "O‘ylab ko‘ring. Muammoli topshiriq" becomes the chapter's last lesson.
  - "TAKRORLASH" becomes a review lesson that only reuses tasks from those review pages.
- **Lesson keys:** `math-<grade>-p<part>-<nn>-r1`, for example `math-5-p1-01-r1`. Number the
  lessons `nn` = 01, 02, … continuously across the whole book part, not per chapter.
- **Size of each lesson.** The validator's minimums are a floor, not a target. A
  Duolingo-style lesson needs enough practice. Aim for:
  - 3–4 `cards`: short theory, one idea per card, 1–3 sentences each.
  - 2 worked `examples`, with `steps`.
  - 7–8 `assessments`.
    - Use a mix of `"phase": "guided"` (first) and `"independent"`.
    - At least 2 must be typed answers (`number` or `expression`).
    - At most half may be `choice`, but include at least 1–2 `choice` questions per lesson
      so the practice is varied. Good uses: spotting the right method, a common mistake,
      or the right rule.
- **xp_reward:** always 20.

## File format

```json
{
  "schema_version": 1,
  "subject": "matematika",
  "language": "uz",
  "grade": 5,
  "book_id": "math-uz-g5-p1",
  "chapter": {"id": "math-5-p1-ch01", "order": 1, "title": "Natural sonlar"},
  "lessons": [
    {
      "key": "math-5-p1-01-r1",
      "sequence": 1,
      "title": "1 milliongacha bo‘lgan sonlar",
      "xp_reward": 20,
      "figures": [ ... ],
      "cards": [
        {"title": "...", "body": "...", "figure": "f1",
         "evidence": [{"pdf_page": 8, "quote": "..."}]}
      ],
      "examples": [
        {"title": "...", "problem": "...", "steps": ["...", "..."], "answer": "...",
         "evidence": [{"pdf_page": 9, "quote": "..."}]}
      ],
      "assessments": [ ... see below ... ]
    }
  ]
}
```

Do not write `source_refs` by hand. After writing, run:

```
python scripts/curriculum/mathematics/tools/validate.py --fill-refs scripts/curriculum/mathematics/grade5/g5p1-ch01-natural-sonlar.json
```

It fills `source_refs`, the file hash and page-text hashes, but only once every check
passes. Fix every reported problem and run it again until it prints `OK`. A chapter is
done only when the validator prints `OK`.

### Questions (`assessments`)

The `key` is `<lesson key>:q<n>`. Each question has `phase`, `kind`, `prompt`, an optional
`figure`, `answer`, `feedback {correct, incorrect}`, `solution` (a list of step strings)
and `evidence`.

```json
{"key": "math-5-p1-01-r1:q1", "phase": "guided", "kind": "choice",
 "prompt": "Bir millionda nechta yuz ming bor?",
 "options": [{"id": "o1", "label": "10 ta"}, {"id": "o2", "label": "100 ta"}, {"id": "o3", "label": "1000 ta"}],
 "answer": {"choice": "o1"},
 "feedback": {"correct": "To‘g‘ri! ...", "incorrect": "Yana bir bor qarang: ..."},
 "solution": ["10 ta yuz ming = 1 000 000."],
 "evidence": [{"pdf_page": 8, "quote": "10 ta yuz ming = 1000 ta ming = 1 million"}]}

{"kind": "number", "answer": {"type": "number", "value": "3/4", "accept": ["0,75"]}}
{"kind": "number", "answer": {"type": "number", "value": "25", "unit": "%"}}
{"kind": "expression", "answer": {"type": "expression", "value": "3*a + 2", "variables": ["a"]}}
```

- **`number`** answers are checked exactly. The app already accepts `1/2`, `0,5`, `0.5`, `2/4`,
  mixed numbers like `2 1/3`, and `1 000 000`. Give one canonical `value`.
  - Use `unit` only when the learner should type it, such as `%`, `cm` or `kg`.
  - If the answer is a whole number of things, ask for the number only.
- **`expression`** answers are checked symbolically, so `2a+6` equals `2(a+3)`.
  - List every letter the learner may use in `variables`.
  - Variables are single letters only.
- **`choice`**: 3–4 options. Wrong options must be plausible mistakes a student makes,
  such as a misplaced digit, the wrong operation, or a numerator and denominator swapped.
  They must never be silly.
- **Feedback and solutions** explain the book's method step by step. Use a warm tone. No
  sarcasm, no "Noto‘g‘ri!!!".

## Formulas: LaTeX inside `$…$`

All maths in any text field is written as LaTeX between `$…$`, or `$$…$$` for a centred
line. The app renders it.

- Fractions: `$\frac{3}{4}$`. Mixed numbers: `$2\frac{1}{3}$`.
- Operations: `$\times$`, `$\div$`, `$\cdot$`.
- Powers and roots: `$a^2$`, `$\sqrt{16}$`.
- Relations: `$\le$`, `$\ge$`, `$\ne$`, `$\approx$`.
- Degrees: `$60^\circ$`. Angles: `$\angle ABC$`. Triangles: `$\triangle ABC$`.
- Big numbers: keep the book's spaced form in text, for example "1 000 000".

Only the commands listed in `tools/validate.py` (`LATEX_COMMANDS`) are supported. Plain
numbers inside sentences do not need `$`.

## Uzbek text

- Use the Latin alphabet with **‘ (U+2018)** in o‘ and g‘ (`o‘rganing`, `g‘isht`) and
  **’ (U+2019)** for the tutuq belgisi (`ma’lumot`, `e’tibor`). Never use ASCII `'`, `ʻ` or `ʼ`.
- Short sentences. Talk to the student as "siz".

## Figures (drawn by the app, never images)

Use a figure whenever the book uses a picture to teach, such as a number line, a fraction
bar, a place-value table or a shape. Put it in the lesson's `figures` list and reference
it by `id` from a card, example or question.

```json
{"id": "f1", "kind": "number_line", "min": 0, "max": 1000000, "step": 100000,
 "marks": [{"value": 300000, "label": "300 000"}], "caption": "..."}
{"id": "f2", "kind": "fraction_model", "shape": "bar", "parts": 4, "shaded": 3}
{"id": "f3", "kind": "place_value", "columns": ["Yuz minglar", "O‘n minglar", "Minglar", "Yuzlar", "O‘nlar", "Birlar"], "digits": [3, 2, 5, 1, 4, 6]}
{"id": "f4", "kind": "table", "header": ["Son", "Yuzliklargacha"], "rows": [["43 029", "43 000"]]}
{"id": "f5", "kind": "bar_chart", "bars": [{"label": "Dushanba", "value": 12}], "y_label": "..."}
{"id": "f6", "kind": "graph", "x_range": [-5, 5], "y_range": [-5, 5],
 "functions": [{"expr": "2*x + 1", "label": "$y = 2x + 1$"}], "points": [{"x": 0, "y": 1, "label": "A"}]}
{"id": "f7", "kind": "geometry", "points": {"A": [0, 0], "B": [4, 0], "C": [1, 3], "O": [2, 1]},
 "segments": [["A", "B"]], "polygons": [["A", "B", "C"]], "circles": [{"center": "O", "radius": 1}],
 "angles": [{"vertex": "A", "from": "B", "to": "C", "label": "$60^\\circ$"}],
 "lengths": [{"from": "A", "to": "B", "label": "4 cm"}]}
```

```json
{"id": "f8", "kind": "cubes", "cubes": [[0, 0, 0], [1, 0, 0], [2, 0, 0], [0, 1, 0], [0, 0, 1]],
 "caption": "5 ta birlik kubdan tuzilgan jism"}
```

The fraction model `shape` is `bar` or `circle`. Geometry coordinates are free units,
and the app scales them to fit.

`cubes` draws a solid made of unit cubes in 3D (isometric).
- Each cell is `[x, y, z]`: x to the right, y towards the viewer, z up. Integers 0–7,
  no duplicates.
- Use it for "Hajm", counting cubes, and views from the top, front and side.
- The book's cube pictures are not in the PDF text, so build a solid with the same task
  type, mark the question `"variant_of_book_task": true`, and quote the book's task as
  evidence.
- Work the answer out from your cells: count the cubes, or count the squares seen from
  the top, front or side.

## The textbook's own pictures (every topic)

The owner wants every topic to show **all** of the pictures its textbook pages have, as
in the book: photos, drawings, diagrams, maps. These are pictures the app cannot draw.
Draw formulas, graphs, number lines, tables and geometry with the figure kinds above.

1. For each page of the topic, list the picture regions:
   ```
   python scripts/curriculum/tools/pictures.py scan <book pdf> <pdf page>
   ```
   It prints numbered regions and the path of a preview PNG. Open the preview to see which
   number is which picture.
2. Cut each picture the topic uses:
   ```
   python scripts/curriculum/tools/pictures.py cut <book pdf> <pdf page> <number> <folder>/p<page>-<short-name>.webp
   ```
   - The folder is the book in lower case, for example `matematika-10` or `geometriya-10`.
   - The name uses `a-z`, `0-9` and `-` only.
   - If the region misses a label, give the box yourself as `x0,y0,x1,y1` in PDF points
     instead of the number.
   - The tool removes the "eduportal.uz" watermark.
   - The cut is made whole and clean by the tool: it grows over any part of the drawing the
     box cuts through, pulls back from a neighbouring picture, paints out body text,
     headings and the page footer, and trims the white margin. On books without a text
     layer (Algebra 8 and 9, Matematika 11 part 1) it finds the text lines by OCR, so a cut
     takes 5–20 seconds. Still open each new crop and look at it: no sliver of a paragraph,
     no half of a neighbouring picture, nothing cut off. If one is wrong, give the box
     yourself, or re-cut an existing file in place with
     `pictures.py recut <book pdf> <pdf page> <folder>/<file>.webp` and copy the new
     width and height into the lesson.
3. Put the printed JSON in the lesson's `figures` list, and reference its `id` from the card
   or question that teaches with it: `"figure": "p034-hujayra-shakllari"`. A card may also
   list several pictures as `"figures": ["id1", "id2"]`.
   ```json
   {"id": "p034-hujayra-shakllari", "kind": "image", "src": "biologiya-9/p034-hujayra-shakllari.webp", "width": 1085, "height": 821}
   ```
4. Do not write any source or page caption ("Darslik, 23-bet"). The lesson already says
   "Maktab darsliklari asosida tuzilgan". A short `alt` text describing the picture for
   screen readers is welcome.
5. Up to 4 extra pictures per topic are allowed, for example a closer crop of a book picture.
   Every picture still comes from the book.
6. Never use a picture to give away the answer to the question it sits next to.

`validate.py` checks that each picture file exists in the media folder
(`../ilm-ai-media`) with the stated size. Commit the new picture files in that folder too:
```
git -C ../ilm-ai-media add -A
git -C ../ilm-ai-media commit -m "Add <book> pictures"
```
Never push either repository.

## Workflow for each chapter

1. Run `mathsrc.py toc <book>` and `pages` for the chapter's page range. Read every page.
2. Write the chapter file following the plan above.
3. Run `validate.py --fill-refs <file>` until it prints `OK`.
4. Re-read your lessons against the pages once more and check:
   - every number in an example or answer is right;
   - every answer is mathematically correct (work it out yourself);
   - nothing in the lesson is missing from the book.
5. Commit the chapter. Add one line to `PROGRESS.md`: the chapter, the lesson count, the
   PDF pages covered, and anything skipped and why.

Start with `math-uz-g5-p1`, chapter 1, and continue in book order. `grade5/` already holds a
reviewed sample lesson: match its style and level of detail.

## Grade 10 (done: 59 lessons, 12 chapters)

Grades 5, 6 and 7 (chapters 1–3) are done and published. Grade 10 has **two books**, taught
side by side at school:

| book_id | Book | Files | Lesson keys |
|---|---|---|---|
| `math-uz-g10-p1` | Algebra va analiz asoslari 10 (2022) | `grade10/g10p1-chNN-....json` | `math-10-p1-NN-r1` |
| `math-uz-g10-p2` | Geometriya 10 (2022, stereometriya) | `grade10/g10p2-chNN-....json` | `math-10-p2-NN-r1` |

- **Chapter numbers (`chNN`) are the book's own bob numbers.** Algebra starts with
  "0-BOB. TAKRORLASH" as `ch00`. The app interleaves the two books by chapter number
  (algebra ch01, geometry ch01, algebra ch02, …), so keep each book's own numbering.
  Lesson numbers `NN` run on continuously within one book.
- **Read formulas from the page picture.** The algebra book sets formulas as objects whose
  PDF text is scrambled (`2 5 6x x− +` instead of $x^2 - 5x + 6$). For every page with
  formulas or drawings, run:
  ```
  python scripts/curriculum/mathematics/tools/mathsrc.py render math-uz-g10-p1 12
  ```
  It prints the path of a PNG of that page; open the image and read the formulas,
  graphs and drawings from it.
  - **Quotes (`evidence`) must still be prose from the `pages` text**, character for
    character, never a scrambled formula. Pick a sentence near the formula, such as the
    task wording ("Tengsizliklarni yeching.") or a definition sentence.
  - Every formula you copy from a picture must be exactly what the picture shows. Check
    signs, powers and brackets twice. If a formula is unreadable, skip that item.
- **Answers the app can check.** Typed answers are an exact number (`3`, `-1/2`, `0,25`) or
  a polynomial `expression` in single-letter variables.
  - The app cannot check intervals, sets of several roots, $\sqrt{2}$, $\pi$, logarithms or
    angles in radians as typed answers. Ask for them as `choice` questions, with the
    options written in LaTeX, for example `$(-\infty; -3) \cup (6; +\infty)$` or
    `$\frac{\pi}{6}$`.
  - Or ask for one number the book itself asks for: the sum of the roots, the number of
    integer solutions, the length of the solution interval, the value at a point.
  - Every typed answer must be a single exact rational number or a polynomial.
- **Notation as in the book:** `$\operatorname{tg} x$`, `$\operatorname{ctg} x$`, `$\arcsin x$`,
  `$\log_2 8$`, `$\lg x$`, `$\ln x$`, `$\sqrt[3]{27}$`, systems with `\begin{cases} … \end{cases}`,
  intervals with `;` as the book writes them: `$(-\infty; 2]$`.
- **Graphs of functions** use the `graph` figure. `expr` is written in the app's syntax,
  which `validate.py` checks exactly as the app reads it:
  - `x`, numbers, `pi`, `e`, `+ - * / ^ ( )`;
  - implicit multiplication (`2x`, `3sin(x)`);
  - functions `sqrt abs sin cos tan ln lg exp arcsin arccos arctan`, with brackets: `sin(x)`,
    `lg(x)`, `2^x`, `arcsin(x)`. There is no arcctg: write `pi/2 - arctan(x)`.
  - Write `tan(x)`, never `tg(x)`, inside `expr`; the `label` shows the book's notation:
    `"label": "$y = \\operatorname{tg} x$"`.
  - Draw every function graph the book draws, with the book's ranges and marked points.
- **Stereometry (geometry book)** uses the `geometry` figure with 3D solids drawn as in the
  book's pictures: visible faces as `polygons`, edges as `segments`. A box drawn as three
  visible faces gets its hidden back edges dashed by the app automatically when the back
  corner is a point not used by anything else.
- Proof tasks ("isbotlang") have no single checkable answer. Turn the proof into cards and
  worked examples, and ask questions about its steps, such as which axiom or theorem is
  used, as `choice`.

Work order for grade 10: `math-uz-g10-p1` ch00, ch01, then `math-uz-g10-p2` ch01, then
algebra ch02, geometry ch02, and so on, one chapter per commit, each validated `OK`.

## Grades 8, 9 and 11 (current work)

Each of these grades has two books. Write them interleaved by chapter, as in grade 10:
part 1 ch01, part 2 ch01, part 1 ch02, and so on. A grade is published only when both of
its books are done.

| book_id | Book | PDF (`../ilm-ai-math-sources/oliygoh/`) | Lesson keys |
|---|---|---|---|
| `math-uz-g8-p1` | Algebra 8 (Alimov va boshq., 2019) — **scan, OCR** | `algebra-8-sinf-infoedu.pdf` | `math-8-p1-NN-r1` |
| `math-uz-g8-p2` | Geometriya 8 (4-nashr, 2019) | `geometriya-8-sinf-infoedu.pdf` | `math-8-p2-NN-r1` |
| `math-uz-g9-p1` | Algebra 9 (Alimov va boshq., 2019) — **scan, OCR** | `algebra-9-sinf-infoedu.pdf` | `math-9-p1-NN-r1` |
| `math-uz-g9-p2` | Geometriya 9 (4-nashr) | `geometriya-9-sinf-infoedu.pdf` | `math-9-p2-NN-r1` |
| `math-uz-g11-p1` | Matematika 11, 1-qism (2018) — **scan, OCR** | `matematika-11-sinf-1-qism-infoedu.pdf` | `math-11-p1-NN-r1` |
| `math-uz-g11-p2` | Matematika 11, 2-qism (2018) | `matematika-11-sinf-2-qism-infoedu.pdf` | `math-11-p2-NN-r1` |

Files go in `grade8/`, `grade9/` and `grade11/` as `g<grade>p<part>-chNN-....json`. `chNN` is
the book's own chapter (bob) number.

- **Scanned books (OCR).**
  - `mathsrc.py pages`, `find` and `toc` give their text, read once by Tesseract and cached.
  - Prose reads well; formulas do not. Always read formulas, tables and drawings from
    `mathsrc.py render`.
  - Quote only prose, exactly as `pages` prints it, OCR slips included. The validator
    compares against that same text.
  - If a sentence is too garbled to quote, quote a nearby clean sentence of the same item.
- **Geometriya 8** uses an old font that `mathsrc.py` already decodes ("to‘rtburchak",
  "∠C=90°", "12 cm").
  - The triangle sign is printed as the letter `r`: "rABC" means $\triangle ABC$.
  - Copy quotes exactly as `pages` prints them, and write $\triangle ABC$ in your own text.
- **Same rules as grade 10:**
  - formulas from `render`;
  - every textbook picture through `tools/pictures.py`;
  - checkable typed answers, `choice` for the rest;
  - one commit per chapter, validated `OK`.
- **Work order:** grade 8 (both books, interleaved), then grade 9, then grade 11.

## Grades 1-4 (after grades 8, 9 and 11)

The books are by I.V. Repyova (Novda Edutainment, 2023). Each grade has four parts:
`math-uz-g1-p1` … `math-uz-g4-p4`.
- PDFs: `../ilm-ai-math-sources/oliygoh/matematika-<grade>-sinf-<part>-qism-infoedu.pdf`.
- Files: `grade<grade>/g<grade>p<part>-chNN-....json`.
- Keys: `math-<grade>-p<part>-NN-r1`.

The learners are 6 to 10 years old:
- **Wording.** Very short sentences and everyday words, as the book uses them. One idea per
  card.
- **Pictures.** The book teaches with pictures (objects to count, number lines, shapes), so
  almost every card and many questions show a textbook picture or an app figure.
- **Questions.** A question that counts objects must show the picture it counts, so the
  learner never needs the book.
- **Answers.** Typed answers are small whole numbers or simple expressions. Use `choice`
  questions often, with pictures where the book has them.
- **Lesson size.** Lessons may be shorter: 2–3 cards, 1–2 worked examples and 5–6 questions.
