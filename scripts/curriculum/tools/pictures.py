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

    original = shot(pymupdf.open(pdf)[number - 1])
    cleaned = shot(clean_page(pymupdf.open(pdf), number))
    lum_o = original.mean(axis=2)
    lum_c = cleaned.mean(axis=2)
    # Removing a watermark only ever lightens a pixel. Where the redacted copy
    # is darker, it is redaction reflow ("ghost" letters): keep the original.
    keep_original = ((lum_o < lum_c - 80) & (lum_o < 140)) | (lum_c < lum_o - 10)
    merged = np.where(keep_original[..., None], original, cleaned).astype(np.uint8)
    return Image.fromarray(merged)


def regions(page):
    """Picture regions: images and drawings grown to take in nearby short labels."""
    area = page.rect.width * page.rect.height
    rects = []
    for info in page.get_image_info():
        r = pymupdf.Rect(info["bbox"]) & page.rect
        if r.width > 40 and r.height > 30 and r.width * r.height < 0.92 * area:
            rects.append(r)
    for drawing in page.get_drawings():
        r = pymupdf.Rect(drawing["rect"]) & page.rect
        # Skip page frames and long rules; keep shapes and diagrams.
        if r.width * r.height > 0.6 * area or (min(r.width, r.height) < 2 and max(r.width, r.height) > 0.5 * page.rect.width):
            continue
        if r.width > 6 or r.height > 6:
            rects.append(r)
    merged = _merge(rects, gap=10)
    labels = []
    for block in page.get_text("rawdict")["blocks"]:
        for line in block.get("lines", []):
            text = "".join(c["c"] for s in line["spans"] for c in s["chars"]).strip()
            if text and len(text) <= 45 and not _is_watermark(line):
                labels.append(pymupdf.Rect(line["bbox"]))
    grown = []
    for r in merged:
        if r.width < 60 or r.height < 40:
            continue
        box = pymupdf.Rect(r)
        for _ in range(3):  # labels next to labels ("A", then "Nerv hujayrasi")
            for label in labels:
                near = pymupdf.Rect(box.x0 - 14, box.y0 - 14, box.x1 + 14, box.y1 + 14)
                if near.intersects(label):
                    box |= label
        grown.append(box & page.rect)
    return sorted(_merge(grown, gap=4), key=lambda r: (round(r.y0 / 20), r.x0))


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
