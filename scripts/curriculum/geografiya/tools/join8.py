"""Grade 8: textbook maps printed over two pages, joined into one picture."""
import io, sys
from pathlib import Path
import pymupdf
from PIL import Image
ROOT = Path(__file__).resolve().parents[5]
PDF = ROOT / "ilm-ai-geografiya-sources/books/clean/orta-osiyo-ozbekiston-tabiiy-geografiyasi-2017.pdf"
OUT = ROOT / "ilm-ai-media/geografiya-8"
doc = pymupdf.open(PDF)
def big(page):
    info = max(doc[page - 1].get_image_info(xrefs=True), key=lambda i: i["width"] * i["height"])
    return pymupdf.Rect(info["bbox"])
def shot(page, box):
    p = doc[page - 1].get_pixmap(dpi=200, clip=box)
    return Image.open(io.BytesIO(p.tobytes("png"))).convert("RGB")
for name, a, b in (("fargona", 116, 117), ("mirzachol", 122, 123), ("zarafshon", 128, 129), ("qashqadaryo", 134, 135), ("qizilqum", 154, 155)):
    parts = [shot(p, big(p) + (1, 1, -1, -1)) for p in (a, b)]
    h = min(i.height for i in parts)
    parts = [i.resize((round(i.width * h / i.height), h), Image.LANCZOS) for i in parts]
    out = Image.new("RGB", (sum(i.width for i in parts), h), "white")
    out.paste(parts[0], (0, 0)); out.paste(parts[1], (parts[0].width, 0))
    out.thumbnail((1700, 1700), Image.LANCZOS)
    out.save(OUT / f"p{a}-{name}-xaritasi.webp", quality=84, method=6); print(name, out.size)
