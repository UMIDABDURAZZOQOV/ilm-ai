"""Cut the textbook's own pictures out of a PDF page for the lesson cards.

Every subject shows the book's pictures in each topic, as the book does. This
tool finds the picture regions on a page and cuts them to WebP files under the
media folder, without the "eduportal.uz" watermark printed over the pages. A
picture region is an embedded image or a vector drawing, together with the
short labels around it ("Nerv hujayrasi", "A", "18-rasm").

usage (run from the repo root):
  python scripts/curriculum/tools/pictures.py scan BOOK.pdf 34
      lists the picture regions of PDF page 34 and writes a preview PNG with
      numbered boxes; open the preview to see which number is which picture
  python scripts/curriculum/tools/pictures.py cut BOOK.pdf 34 2 biologiya-9/p034-hujayra-shakllari.webp
      cuts region 2 (or an explicit box "x0,y0,x1,y1" in PDF points) and
      prints the figure JSON to put in the lesson:
      {"id": "...", "kind": "image", "src": "biologiya-9/p034-....webp", "width": 1180, "height": 890}
      The cut is made whole: it grows over any drawing or label the box cuts
      through, paints out body-text lines that fall inside it (found by OCR
      when the page has no text layer) and trims the white margin.
  python scripts/curriculum/tools/pictures.py recut BOOK.pdf 34 biologiya-9/p034-hujayra-shakllari.webp
      finds an existing crop on page 34 and cuts it again with those rules
      (same file; update width/height in the lesson from the printed JSON)

Files go under ILM_MEDIA_DIR (default: ../ilm-ai-media next to the repository).
"""
from __future__ import annotations

import functools
import io
import json
import os
import re
import sys
from pathlib import Path

import pymupdf

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
MEDIA = Path(os.environ.get("ILM_MEDIA_DIR") or (REPO.parent / "ilm-ai-media")).resolve()
WATERMARKS = re.compile(r"eduportal|idum\.uz|infoedu|oliygoh", re.I)
DPI = 200
MAX_WIDTH = 1400


def _is_watermark(line):
    text = "".join(c["c"] for s in line["spans"] for c in s["chars"])
    return bool(WATERMARKS.search(text)) or (abs(line["dir"][1]) > 0.2 and len(text.strip()) > 8)


def clean_page(doc, number):
    """A copy of the page with the watermark text redacted.

    Redaction also removes real text whose box the big rotated watermark
    glyphs overlap, so this copy is only used through `render_clean`, which
    takes the real text back from the original page."""
    page = doc[number - 1]
    raw = page.get_text("rawdict")
    for block in raw["blocks"]:
        for line in block.get("lines", []):
            if _is_watermark(line):
                for span in line["spans"]:
                    for char in span["chars"]:
                        page.add_redact_annot(pymupdf.Rect(char["bbox"]))
    page.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE,
                          graphics=pymupdf.PDF_REDACT_LINE_ART_NONE)
    return page


def render_clean(pdf, number, box, dpi=DPI):
    """The box rendered without the watermark, keeping every real label.

    Two renders: the original page and the redacted copy. The redacted one is
    used everywhere (no faint watermark over pictures or paper) except where
    the original is clearly darker: that is real text the redaction lost."""
    import numpy as np
    from PIL import Image

    def shot(page):
        pix = page.get_pixmap(dpi=dpi, clip=box)
        return np.asarray(Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")).astype(np.int16)

    source = pymupdf.open(pdf)[number - 1]
    original = shot(source)
    cleaned = shot(clean_page(pymupdf.open(pdf), number))
    lum_o = original.mean(axis=2)
    lum_c = cleaned.mean(axis=2)
    # Removing a watermark only ever lightens a pixel. Where the redacted copy
    # is darker, it is redaction reflow ("ghost" letters): keep the original.
    keep_original = ((lum_o < lum_c - 80) & (lum_o < 140)) | (lum_c < lum_o - 10)
    # Running heads printed sideways in the margin ("G E O M E T R I Y A 10")
    # are dark like real text but belong to the page, not the picture: inside
    # their letters always take the cleaned copy.
    scale = dpi / 72
    for block in source.get_text("rawdict")["blocks"]:
        for line in block.get("lines", []):
            text = "".join(c["c"] for s in line["spans"] for c in s["chars"])
            if abs(line["dir"][1]) > 0.2 and not WATERMARKS.search(text):
                for span in line["spans"]:
                    for char in span["chars"]:
                        r = pymupdf.Rect(char["bbox"]) & box
                        if r.is_empty:
                            continue
                        x0, y0 = int((r.x0 - box.x0) * scale), int((r.y0 - box.y0) * scale)
                        x1, y1 = int((r.x1 - box.x0) * scale) + 1, int((r.y1 - box.y0) * scale) + 1
                        keep_original[y0:y1, x0:x1] = False
    merged = np.where(keep_original[..., None], original, cleaned).astype(np.uint8)
    return Image.fromarray(merged)


def _decoration(raw_rect, page, area):
    """Page design rather than a picture: margin strips, headers, footers and
    backgrounds touch or cross the page edge, or cover much of the page."""
    w, h = page.rect.width, page.rect.height
    r = pymupdf.Rect(raw_rect)
    touches = r.x0 <= 3 or r.y0 <= 3 or r.x1 >= w - 3 or r.y1 >= h - 3
    clipped = r & page.rect
    return touches or clipped.width * clipped.height > 0.45 * area


def regions(page):
    """Picture regions on a page, one per picture.

    Each embedded image is its own region (photos side by side stay apart).
    Vector drawings form diagram regions; lines drawn over a photo join that
    photo. Page decoration is ignored. Short labels next to a region join it."""
    area = page.rect.width * page.rect.height
    # Text blocks: short ones are picture labels ("1", "b", "Nerv hujayrasi");
    # long ones are body text, titles or captions of the page.
    labels, prose = [], []
    for block in page.get_text("rawdict")["blocks"]:
        lines = [line for line in block.get("lines", []) if not _is_watermark(line)]
        text = " ".join("".join(c["c"] for s in line["spans"] for c in s["chars"]).strip() for line in lines).strip()
        if not text:
            continue
        sizes = [s["size"] for line in lines for s in line["spans"]]
        if len(text) <= 40 and max(sizes) <= 14:
            # Each span is its own label: "13      14      15" printed as one
            # line under three figures must not join them.
            for line in lines:
                for span in line["spans"]:
                    r = pymupdf.Rect(span["bbox"])
                    span_text = "".join(c["c"] for c in span["chars"]).strip()
                    if span_text and r.width < 140 and r.height < 40:
                        labels.append(r)
        else:
            rect = pymupdf.Rect(lines[0]["bbox"])
            for line in lines[1:]:
                rect |= pymupdf.Rect(line["bbox"])
            prose.append(rect)
    images = []
    for info in page.get_image_info():
        r = pymupdf.Rect(info["bbox"]) & page.rect
        if r.width <= 40 or r.height <= 30 or _decoration(info["bbox"], page, area):
            continue
        # A banner or panel with body text printed on it is layout, not a picture.
        if any((r & p).get_area() > 0.6 * p.get_area() for p in prose):
            continue
        images.append(r)
    strokes = []
    for drawing in page.get_drawings():
        raw = pymupdf.Rect(drawing["rect"])
        r = raw & page.rect
        if _decoration(raw, page, area):
            continue
        # A long thin rule or a big filled panel behind text is layout, not a diagram.
        if min(r.width, r.height) < 2 and max(r.width, r.height) > 0.5 * page.rect.width:
            continue
        if drawing.get("fill") is not None and r.width * r.height > 0.08 * area:
            continue
        if r.width > 3 or r.height > 3:
            strokes.append(r)
    # Text boxes, highlight panels and table grids are strokes that frame body
    # text: drop them first, so a diagram inside a table cell stands alone.
    def framing(r):
        covered = sum((r & p).get_area() for p in prose)
        return covered > 0.4 * max(r.get_area(), 1)

    strokes = [s for s in strokes if not (framing(s) and s.get_area() > 2000)]
    diagrams = []
    for cluster in _merge(strokes, gap=8):
        if framing(cluster) and cluster.get_area() > 2000:
            continue
        host = next((img for img in images if (cluster & img).get_area() > 0.6 * cluster.get_area()), None)
        if host is not None:
            host |= cluster  # lines drawn over a photo belong to it
        elif cluster.width >= 50 and cluster.height >= 35:
            diagrams.append(cluster)
    found = [r for r in images + _merge(diagrams, gap=4) if r.width >= 50 and r.height >= 35]
    def gap(label, box):
        dx = max(box.x0 - label.x1, label.x0 - box.x1, 0)
        dy = max(box.y0 - label.y1, label.y0 - box.y1, 0)
        return (dx * dx + dy * dy) ** 0.5

    # Each label joins only the picture nearest to it, so labels between two
    # side-by-side figures ("13", "14", "C") never chain them into one region.
    owned = {i: pymupdf.Rect(r) for i, r in enumerate(found)}
    for _ in range(2):  # a label next to a label ("A", then "Nerv hujayrasi")
        for label in labels:
            if not owned:
                break
            index = min(owned, key=lambda i: gap(label, owned[i]))
            box = owned[index]
            if gap(label, box) <= 12 and label.get_area() < 0.5 * box.get_area():
                owned[index] = box | label
    grown = [box & page.rect for box in owned.values()]
    # A part inside a bigger region (the shaded plane image of a line diagram)
    # is that region; keep the whole picture once.
    grown.sort(key=lambda r: -r.get_area())
    unique = []
    for box in grown:
        if not any((box & u).get_area() > 0.85 * box.get_area() for u in unique):
            unique.append(box)
    return sorted(unique, key=lambda r: (round(r.y0 / 20), r.x0))


def _merge(rects, gap):
    rects = [pymupdf.Rect(r) for r in rects]
    changed = True
    while changed:
        changed = False
        out = []
        while rects:
            r = rects.pop()
            for other in list(rects):
                near = pymupdf.Rect(r.x0 - gap, r.y0 - gap, r.x1 + gap, r.y1 + gap)
                if near.intersects(other):
                    r |= other
                    rects.remove(other)
                    changed = True
            out.append(r)
        rects = out
    return rects


def scan(pdf, number):
    from PIL import ImageDraw

    page = pymupdf.open(pdf)[number - 1]
    found = regions(page)
    preview = Path(pdf).with_name(f".preview-{Path(pdf).stem}-p{number:03d}.png")
    image = render_clean(pdf, number, page.rect, dpi=90)
    draw = ImageDraw.Draw(image)
    scale = 90 / 72
    for index, r in enumerate(found, start=1):
        draw.rectangle([r.x0 * scale, r.y0 * scale, r.x1 * scale, r.y1 * scale], outline=(230, 0, 0), width=3)
        draw.text((r.x0 * scale + 5, r.y0 * scale + 3), str(index), fill=(230, 0, 0))
    image.save(str(preview))
    for index, r in enumerate(found, start=1):
        print(f"{index}: {round(r.x0)},{round(r.y0)},{round(r.x1)},{round(r.y1)}  ({round(r.width)}x{round(r.height)} pt)")
    print("preview:", preview)


TESSERACT = os.environ.get("TESSERACT_EXE", r"C:\Program Files\Tesseract-OCR\tesseract.exe")
TESSDATA = os.environ.get("TESSDATA_DIR", str(Path.home() / "tessdata"))


@functools.lru_cache(maxsize=8)
def _ocr_lines(pdf, number):
    """Text line boxes of a page whose text is drawn as outlines (no text
    layer, e.g. Algebra 8 and 9), read by Tesseract: (prose, other lines)."""
    import csv
    import subprocess
    import tempfile

    dpi = 200
    page = pymupdf.open(pdf)[number - 1]
    with tempfile.TemporaryDirectory() as folder:
        image = Path(folder) / "page.png"
        page.get_pixmap(dpi=dpi, colorspace=pymupdf.csGRAY).save(str(image))
        out = subprocess.run([TESSERACT, str(image), "stdout", "--tessdata-dir", TESSDATA,
                              "-l", "uzb+eng", "--psm", "3", "-c", "tessedit_create_tsv=1"],
                             capture_output=True, text=True, encoding="utf-8")
    if out.returncode != 0:
        raise SystemExit(f"tesseract failed on page {number}: {out.stderr[-200:]}")
    lines = {}
    for row in csv.DictReader(io.StringIO(out.stdout), delimiter="\t", quoting=csv.QUOTE_NONE):
        word = (row.get("text") or "").strip()
        if row.get("level") != "5" or float(row.get("conf") or -1) < 40 or not word:
            continue
        key = (row["block_num"], row["par_num"], row["line_num"])
        left, top = int(row["left"]), int(row["top"])
        rect = pymupdf.Rect(left, top, left + int(row["width"]), top + int(row["height"])) * (72 / dpi)
        words, box = lines.get(key, (0, None))
        readable = sum(ch.isalpha() for ch in word) >= 2
        lines[key] = (words + readable, rect if box is None else box | rect)
    # Prose: four or more readable words across a good part of a column.
    prose = [box for words, box in lines.values() if words >= 4 and box.width > 110]
    other = [box for words, box in lines.values() if words >= 1 and box not in prose]
    return prose, other


def _text_lines(pdf, page):
    """(prose lines, other text lines) of a page, watermark left out."""
    prose, other, has_text = [], [], False
    for block in page.get_text("rawdict")["blocks"]:
        kept = [line for line in block.get("lines", []) if not _is_watermark(line)]
        text = " ".join("".join(c["c"] for s in line["spans"] for c in s["chars"]).strip() for line in kept).strip()
        if not text:
            continue
        has_text = True
        sizes = [s["size"] for line in kept for s in line["spans"]]
        target = other if len(text) <= 40 and max(sizes) <= 14 else prose
        target += [pymupdf.Rect(line["bbox"]) for line in kept]
    return (prose, other, True) if has_text else (*_ocr_lines(str(pdf), page.number + 1), False)


def _gap(a, b):
    dx = max(b.x0 - a.x1, a.x0 - b.x1, 0)
    dy = max(b.y0 - a.y1, a.y0 - b.y1, 0)
    return (dx * dx + dy * dy) ** 0.5


def tidy(pdf, page, box):
    """Make a picture box whole and clean; returns (box, rectangles to paint white).

    - grows over every drawing, image and label the box cuts through, so a
      picture is never cut off;
    - pulls back from a neighbouring picture that only pokes into the edge;
    - stays out of the running head and footer (page number, rules);
    - paints out body text, headings and stray words that are not next to
      the picture, and layout rules that run on past the picture."""
    area = page.rect.width * page.rect.height
    W, H = page.rect.width, page.rect.height
    prose, other, has_text = _text_lines(pdf, page)
    images = [pymupdf.Rect(i["bbox"]) & page.rect for i in page.get_image_info()
              if not _decoration(i["bbox"], page, area)]
    images = [r for r in images if r.width > 40 and r.height > 30
              and not any((r & p).get_area() > 0.6 * p.get_area() for p in prose)]
    strokes, rules, glyphs = [], [], []
    for drawing in page.get_drawings():
        raw = pymupdf.Rect(drawing["rect"])
        # Straight lines have zero width or height: give them half a point.
        r = pymupdf.Rect(raw.x0 - 0.5, raw.y0 - 0.5, raw.x1 + 0.5, raw.y1 + 0.5) & page.rect
        if r.is_empty or _decoration(raw, page, area):
            continue
        if min(r.width, r.height) < 2.5 and max(r.width, r.height) > 0.3 * W:
            rules.append(r)  # a long rule: layout, unless it is inside the picture
            continue
        if drawing.get("fill") is not None and r.get_area() > 0.08 * area:
            continue
        # A panel or box framing body text (a theorem, a rule) is layout.
        if r.get_area() > 2000 and sum((r & p).get_area() for p in prose) > 0.25 * r.get_area():
            continue
        # Letters drawn as outlines inside a body-text line are text, not picture.
        if any((r & p).get_area() > 0.6 * max(r.get_area(), 0.01) for p in prose):
            continue
        # Letter-sized outlines (labels, or text OCR missed) never join the
        # picture clusters: chained together they would pull in a paragraph.
        if max(r.width, r.height) < 14:
            glyphs.append(r)
            continue
        strokes.append(r)

    def share(piece, frame):
        inner = piece & frame
        if inner.is_empty:
            return 0.0, 0.0
        fx = inner.width / max(piece.width, 1)
        fy = inner.height / max(piece.height, 1)
        thin = min(piece.width, piece.height) < 3
        return (max(fx, fy) if thin else fx * fy), max(inner.width, inner.height)

    start = pymupdf.Rect(box) & page.rect
    big = images + strokes
    # Pictures are connected drawings. The cluster the box mostly shows is
    # the picture: take all of it, so a picture is never cut off. Clusters
    # wholly or mostly inside the box (a second line, a separate key) stay.
    # A neighbouring picture that only pokes into an edge is cut away.
    # An embedded image often holds several pictures side by side (scanned
    # books): a box inside one keeps its own bounds there and only an image
    # mostly inside the box joins it.
    clusters = [c for c in _merge(strokes, gap=3) if c.intersects(start)]
    keep = [c for c in clusters if share(c, start)[0] >= 0.6]
    on_image = any((img & start).get_area() > 0.5 * start.get_area() for img in images)
    if clusters and not on_image:
        main = max(clusters, key=lambda c: (c & start).get_area())
        if main not in keep:
            keep.append(main)
    keep += [img for img in images if img.intersects(start) and share(img, start)[0] >= 0.6]
    clusters += [img for img in images if img.intersects(start)]
    box = pymupdf.Rect(start)
    for c in keep:
        box |= c
    if has_text:  # a label the box cuts through ("18-ra|sm")
        for label in other:
            if label.intersects(box) and label not in box and (label & box).get_area() > 0.3 * label.get_area():
                box |= label
    box &= page.rect
    whole = pymupdf.Rect()
    for c in keep:
        whole |= c
    if not has_text and not whole.is_empty:
        # Labels drawn as outlines ("38-rasm", axis numbers): a word the box
        # cuts through joins whole when it sits next to the picture.
        near = [g for g in glyphs if g.intersects(box) and _gap(g, whole) <= 14]
        for _ in range(6):
            for g in near:
                box |= g
            extra = [g for g in glyphs if g not in near and _gap(g, box) <= 3
                     and any(_gap(g, n) <= 3 for n in near)]
            if not extra:
                break
            near += extra
        box &= page.rect
    for c in clusters:
        if c in keep or not c.intersects(box):
            continue
        trial = pymupdf.Rect(box)
        inner = c & box
        if inner.y1 >= box.y1 - 1 and c.y0 > whole.y1 - 2:
            trial.y1 = c.y0 - 1
        elif inner.y0 <= box.y0 + 1 and c.y1 < whole.y0 + 2:
            trial.y0 = c.y1 + 1
        elif inner.x1 >= box.x1 - 1 and c.x0 > whole.x1 - 2:
            trial.x1 = c.x0 - 1
        elif inner.x0 <= box.x0 + 1 and c.x1 < whole.x0 + 2:
            trial.x0 = c.x1 + 1
        if trial != box and not trial.is_empty and trial.contains(whole & page.rect):
            box = trial
    # Running head and footer zones stay out unless the picture started there.
    top, bottom = 0.06 * H, 0.94 * H
    if start.y0 > top:
        box.y0 = max(box.y0, top)
    if start.y1 < bottom:
        box.y1 = min(box.y1, bottom)
    inside = [p for p in big if (p & box).get_area() > 0.5 * max(p.get_area(), 1)]
    figure = _merge(inside, gap=8)
    erase = []
    for line in prose:
        if line.intersects(box) and not any((line & f).get_area() > 0.6 * line.get_area()
                                            for f in figure if f.get_area() > 4 * line.get_area()):
            erase.append(line)
    for line in other:
        if not line.intersects(box) or not figure:
            continue
        gap = min(_gap(line, f) for f in figure)
        # Page numbers and running heads sit in the top or bottom band of
        # the page, a little apart from the picture.
        in_band = line.y0 > 0.86 * H or line.y1 < 0.08 * H
        if gap > 14 or (in_band and gap > 4):
            erase.append(line)
    for rule in rules:
        if rule.intersects(box) and (rule.x0 < box.x0 - 20 or rule.x1 > box.x1 + 20):
            erase.append(rule)
    return box, erase


def render_tidy(pdf, number, box):
    """The picture in `box` made whole, with body text painted out and the
    white margin trimmed; returns (image, final box)."""
    import numpy as np
    from PIL import Image

    page = pymupdf.open(pdf)[number - 1]
    box, erase = tidy(pdf, page, box)
    image = render_clean(pdf, number, box)
    pixels = np.asarray(image).copy()
    scale = DPI / 72
    for r in erase:
        r = r & box
        x0, y0 = max(int((r.x0 - box.x0) * scale) - 2, 0), max(int((r.y0 - box.y0) * scale) - 2, 0)
        x1, y1 = int((r.x1 - box.x0) * scale) + 3, int((r.y1 - box.y0) * scale) + 3
        pixels[y0:y1, x0:x1] = 255
    ink = np.argwhere(pixels.mean(axis=2) < 235)
    if len(ink):
        margin = 12
        (top, left), (bottom, right) = ink.min(axis=0), ink.max(axis=0)
        top, left = max(top - margin, 0), max(left - margin, 0)
        bottom, right = min(bottom + margin + 1, pixels.shape[0]), min(right + margin + 1, pixels.shape[1])
        pixels = pixels[top:bottom, left:right]
    return Image.fromarray(pixels), box


def _save(image, out_rel):
    from PIL import Image

    if image.width > MAX_WIDTH:
        image = image.resize((MAX_WIDTH, round(image.height * MAX_WIDTH / image.width)), Image.LANCZOS)
    if not re.fullmatch(r"[a-z0-9\-]+(/[a-z0-9\-]+)*\.webp", out_rel):
        raise SystemExit("name the file like biologiya-9/p034-hujayra-shakllari.webp (lower case, -, .webp)")
    target = MEDIA / out_rel
    target.parent.mkdir(parents=True, exist_ok=True)
    image.save(target, "WEBP", quality=82, method=6)
    spec = {"id": Path(out_rel).stem, "kind": "image", "src": out_rel,
            "width": image.width, "height": image.height}
    print(json.dumps(spec, ensure_ascii=False))
    print(f"saved {target} ({target.stat().st_size // 1024} KB)", file=sys.stderr)
    return spec


def locate(pdf, number, out_rel):
    """Where an existing crop sits on its page (PDF points), by template
    matching; returns (box, score)."""
    import cv2
    import numpy as np
    from PIL import Image

    crop = np.asarray(Image.open(MEDIA / out_rel).convert("L"))
    page = pymupdf.open(pdf)[number - 1]
    pix = page.get_pixmap(dpi=DPI, colorspace=pymupdf.csGRAY)
    full = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width)
    factors = [1.0]
    if crop.shape[1] == MAX_WIDTH:  # downscaled when cut: try the original sizes
        factors = list(np.arange(1.0, full.shape[1] / MAX_WIDTH + 0.01, 0.01))
    best = (-1.0, None)
    for f in factors:
        t = crop if f == 1.0 else cv2.resize(crop, (round(crop.shape[1] * f), round(crop.shape[0] * f)))
        if t.shape[0] > full.shape[0] or t.shape[1] > full.shape[1]:
            continue
        result = cv2.matchTemplate(full, t, cv2.TM_CCOEFF_NORMED)
        _, score, _, (x, y) = cv2.minMaxLoc(result)
        if score > best[0]:
            best = (score, (x, y, t.shape[1], t.shape[0]))
    score, (x, y, w, h) = best
    s = 72 / DPI
    return pymupdf.Rect(x * s, y * s, (x + w) * s, (y + h) * s), score


def cut(pdf, number, which, out_rel, pad=4.0):
    page = pymupdf.open(pdf)[number - 1]
    if re.fullmatch(r"\d+", which):
        found = regions(page)
        box = found[int(which) - 1]
    else:
        box = pymupdf.Rect(*[float(v) for v in which.split(",")])
    box = pymupdf.Rect(box.x0 - pad, box.y0 - pad, box.x1 + pad, box.y1 + pad) & page.rect
    image, _ = render_tidy(pdf, number, box)
    return _save(image, out_rel)


def recut(pdf, number, out_rel):
    """Re-cut an existing crop in place with the whole-picture rules."""
    box, score = locate(pdf, number, out_rel)
    if score < 0.6:
        raise SystemExit(f"{out_rel}: not found on page {number} (match {score:.2f})")
    image, _ = render_tidy(pdf, number, box)
    return _save(image, out_rel)


def main(argv):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if len(argv) < 3 or argv[0] not in {"scan", "cut", "recut"}:
        print(__doc__)
        return
    if argv[0] == "scan":
        scan(argv[1], int(argv[2]))
    elif argv[0] == "recut":
        recut(argv[1], int(argv[2]), argv[3])
    else:
        cut(argv[1], int(argv[2]), argv[3], argv[4])


if __name__ == "__main__":
    main(sys.argv[1:])
