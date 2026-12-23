"""grid.py BOOK OUT.png COLS PAGE... : pages with a 50-point grid, for reading raw picture boxes."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import pymupdf, geosrc, cleanpdf
from PIL import Image, ImageDraw

book, out, cols = sys.argv[1], sys.argv[2], int(sys.argv[3])
doc = pymupdf.open(cleanpdf.clean_path(geosrc.book(book)))
Z, ims = 1.25, []
for p in map(int, sys.argv[4:]):
    pm = doc[p - 1].get_pixmap(matrix=pymupdf.Matrix(Z, Z))
    im = Image.frombytes("RGB", (pm.width, pm.height), pm.samples)
    d = ImageDraw.Draw(im)
    for v in range(0, 1000, 50):
        for line, at in (((v * Z, 0, v * Z, im.height), (v * Z + 1, 0)), ((0, v * Z, im.width, v * Z), (0, v * Z + 1))):
            d.line(line, fill="#e08080" if v % 100 else "#d00000")
            d.text(at, str(v), fill="#d00000")
    d.text((im.width - 60, 12), f"[{p}]", fill="blue")
    ims.append(im)
w, h = max(i.width for i in ims) + 6, max(i.height for i in ims) + 6
sheet = Image.new("RGB", (w * cols, h * -(-len(ims) // cols)), "#444")
for i, im in enumerate(ims):
    sheet.paste(im, (i % cols * w, i // cols * h))
sheet.save(out)
