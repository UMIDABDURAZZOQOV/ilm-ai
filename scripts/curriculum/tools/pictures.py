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

Files go under ILM_MEDIA_DIR (default: ../ilm-ai-media next to the repository).
"""
from __future__ import annotations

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


def cut(pdf, number, which, out_rel, pad=4.0):
    from PIL import Image

    page = pymupdf.open(pdf)[number - 1]
    if re.fullmatch(r"\d+", which):
        found = regions(page)
        box = found[int(which) - 1]
    else:
        box = pymupdf.Rect(*[float(v) for v in which.split(",")])
    box = pymupdf.Rect(box.x0 - pad, box.y0 - pad, box.x1 + pad, box.y1 + pad) & page.rect
    image = render_clean(pdf, number, box)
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


def main(argv):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if len(argv) < 3 or argv[0] not in {"scan", "cut"}:
        print(__doc__)
        return
    if argv[0] == "scan":
        scan(argv[1], int(argv[2]))
    else:
        cut(argv[1], int(argv[2]), argv[3], argv[4])


if __name__ == "__main__":
    main(sys.argv[1:])
