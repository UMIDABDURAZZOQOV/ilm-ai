"""Region boxes of a book page: boxes.py BOOK_ID PAGE [PAGE...] (for pic(..., "x0,y0,x1,y1", raw=True))"""
import sys
from pathlib import Path
import pymupdf
H = Path(__file__).resolve().parent
sys.path[:0] = [str(H), str(H.parents[1] / "tools")]
import cleanpdf, geosrc, pictures  # noqa: E402
doc = pymupdf.open(cleanpdf.clean_path(geosrc.book(sys.argv[1])))
for n in map(int, sys.argv[2:]):
    for k, r in enumerate(pictures.regions(doc[n - 1]), 1):
        print(f"{n}:{k}", ",".join(f"{v:.0f}" for v in pymupdf.Rect(getattr(r, "rect", r))))
