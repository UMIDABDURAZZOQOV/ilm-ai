"""Grade 8 part 2, page 107: the book stacks six regions in one narrow column.
Lay the overview map and the six regions out side by side so labels stay readable on a phone."""
import io, sys
import pymupdf
from PIL import Image
pdf, out = sys.argv[1:3]
page = pymupdf.open(pdf)[106]
def cut(y0, y1, z):
    m = page.get_pixmap(matrix=pymupdf.Matrix(z, z), clip=pymupdf.Rect(338, 42 + y0 / 2.2, 431, 42 + y1 / 2.2))
    return Image.open(io.BytesIO(m.tobytes("png"))).convert("RGB")
bg = (255, 250, 214)
W, H = 1200, 1330
im = Image.new("RGB", (W, H), bg)
top = cut(8, 152, 8)
im.paste(top, ((W - top.width) // 2, 10))
rows = [[(155, 325), (336, 466), (480, 608)], [(618, 778), (788, 900), (903, 1057)]]
y = top.height + 30
for row in rows:
    for i, (a, b) in enumerate(row):
        c = cut(a, b, 4.2)
        im.paste(c, (i * 400 + (400 - c.width) // 2, y + (330 - c.height) // 2))
    y += 350
im = im.crop((0, 0, W, y + 5))
im.save(out, "WEBP", quality=88)
print(im.size)
