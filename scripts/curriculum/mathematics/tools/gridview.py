"""Find picture boxes on scanned grade 1-4 pages (text layer present).

usage: python detect.py BOOK.pdf OUTDIR PAGE [PAGE ...]
writes OUTDIR/pNNN.png previews with numbered boxes and prints JSON
{page: [[x0,y0,x1,y1], ...]} in PDF points.
"""
import json
import re
import sys

import cv2
import numpy as np
import pymupdf

Z = 2.0  # render scale (144 dpi)


def boxes_for(page):
    pix = page.get_pixmap(matrix=pymupdf.Matrix(Z, Z))
    img = np.frombuffer(pix.samples, np.uint8).reshape(pix.h, pix.w, pix.n)[:, :, :3].copy()
    gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
    gx = cv2.Sobel(gray, cv2.CV_32F, 1, 0, ksize=3)
    gy = cv2.Sobel(gray, cv2.CV_32F, 0, 1, ksize=3)
    mag = cv2.magnitude(gx, gy)
    edge = (mag > 40).astype(np.uint8)
    H, W = edge.shape
    # header, footer, page number
    edge[: int(36 * Z)] = 0
    edge[int(550 * Z):] = 0
    # text lines
    for b in page.get_text("dict")["blocks"]:
        for l in b.get("lines", []):
            x0, y0, x1, y1 = l["bbox"]
            t = "".join(s["text"] for s in l["spans"]).strip()
            if not t:
                continue
            # keep short labels next to pictures (numbers, single words) only if tiny? mask all
            if re.match(r"\d+\.", t):
                edge[max(0, int((y0 - 14) * Z)): int((y1 + 14) * Z), int(28 * Z): int(x0 * Z)] = 0
            edge[max(0, int((y0 - 2) * Z)): int((y1 + 2) * Z), max(0, int((x0 - 2) * Z)): int((x1 + 2) * Z)] = 0
    edge = cv2.morphologyEx(edge, cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))
    rows = edge.sum(1)
    on = rows >= 3
    out = []
    y = 0
    gap = int(7 * Z)
    while y < H:
        if not on[y]:
            y += 1; continue
        s = y; last = y
        while y < H and (on[y] or y - last <= gap):
            if on[y]: last = y
            y += 1
        e = last + 1
        if (e - s) / Z < 14:
            continue
        cols = edge[s:e].sum(0) >= 2
        xs = np.where(cols)[0]
        # split on wide column gaps
        segs = []; a = xs[0]; p = xs[0]
        for x in xs[1:]:
            if x - p > 40 * Z:
                segs.append((a, p)); a = x
            p = x
        segs.append((a, p))
        for a, b in segs:
            if (b - a) / Z < 18: continue
            sub = edge[s:e, a:b + 1]
            r = np.where(sub.sum(1) >= 2)[0]
            out.append([a / Z, (s + r[0]) / Z, (b + 1) / Z, (s + r[-1] + 1) / Z])
    out = [[round(v, 1) for v in b] for b in out]
    out.sort(key=lambda b: (round(b[1] / 40), b[0]))
    return img, out


def main():
    pdf, outdir, pages = sys.argv[1], sys.argv[2], [int(p) for p in sys.argv[3:]]
    doc = pymupdf.open(pdf)
    res = {}
    for p in pages:
        img, bx = boxes_for(doc[p - 1])
        res[p] = bx
        im = cv2.cvtColor(img, cv2.COLOR_RGB2BGR)
        for g in range(0, 620, 25):
            c = (255, 160, 0) if g % 50 == 0 else (255, 220, 160)
            cv2.line(im, (int(g * Z), 0), (int(g * Z), im.shape[0]), c, 1)
            cv2.line(im, (0, int(g * Z)), (im.shape[1], int(g * Z)), c, 1)
            if g % 50 == 0:
                cv2.putText(im, str(g), (int(g * Z) + 2, 22), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (200, 0, 0), 2)
                cv2.putText(im, str(g), (2, int(g * Z) - 3), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (200, 0, 0), 2)
        for k, b in enumerate(bx, 1):
            p0 = (int(b[0] * Z), int(b[1] * Z)); p1 = (int(b[2] * Z), int(b[3] * Z))
            cv2.rectangle(im, p0, p1, (0, 0, 255), 3)
            cv2.putText(im, str(k), (p0[0] + 4, p0[1] + 34), cv2.FONT_HERSHEY_SIMPLEX, 1.3, (0, 0, 255), 3)
        im = cv2.resize(im, (int(im.shape[1] * 0.75), int(im.shape[0] * 0.75)), interpolation=cv2.INTER_AREA)
        cv2.imwrite(f"{outdir}/p{p:03d}.png", im)
    for p, bx in res.items():
        print(p, " ".join(",".join(f"{v:g}" for v in b) for b in bx))


main()
