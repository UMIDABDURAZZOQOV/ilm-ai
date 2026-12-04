"""usage: boxview.py out.png PDF MANIFEST page [page] — pages side by side, 25pt grid (labels every 50), manifest boxes in red with index."""
import sys, json, pymupdf
from PIL import Image, ImageDraw, ImageFont
out, pdf, man, pages = sys.argv[1], sys.argv[2], sys.argv[3], [int(x) for x in sys.argv[4:]]
d = pymupdf.open(pdf); m = json.load(open(man, encoding='utf8')); Z = 1.15
f = ImageFont.truetype('arial.ttf', 12); fb = ImageFont.truetype('arialbd.ttf', 18)
ims = []
for p in pages:
    pg = d[p-1]; pix = pg.get_pixmap(matrix=pymupdf.Matrix(Z, Z))
    im = Image.frombytes('RGB', (pix.w, pix.h), pix.samples); dr = ImageDraw.Draw(im)
    W, H = pg.rect.width, pg.rect.height
    for v in range(0, int(max(W, H)) + 1, 25):
        c = (230, 120, 120) if v % 50 == 0 else (150, 190, 240)
        if v <= W: dr.line([(v*Z, 0), (v*Z, H*Z)], fill=c, width=1)
        if v <= H: dr.line([(0, v*Z), (W*Z, v*Z)], fill=c, width=1)
        if v % 50 == 0:
            if v <= W: dr.text((v*Z+2, 2), str(v), fill=(200, 0, 0), font=f)
            if v <= H: dr.text((2, v*Z+2), str(v), fill=(200, 0, 0), font=f)
    for i, b in enumerate(m.get(str(p), []), 1):
        b = b['box'] if isinstance(b, dict) else b
        dr.rectangle([b[0]*Z, b[1]*Z, b[2]*Z, b[3]*Z], outline=(255, 0, 0), width=3)
        dr.text((b[0]*Z+4, b[1]*Z+2), str(i), fill=(255, 0, 0), font=fb)
    dr.text((W*Z-60, H*Z-20), f'p{p}', fill=(0, 0, 0), font=fb)
    ims.append(im)
o = Image.new('RGB', (sum(i.width for i in ims) + 10*(len(ims)-1), max(i.height for i in ims)), 'grey')
x = 0
for i in ims: o.paste(i, (x, 0)); x += i.width + 10
o.save(out)
