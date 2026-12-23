"""Our own simple drawings for grade 8: python tools/draw8.py"""
import math, random
from PIL import Image, ImageDraw
from worldmap import MEDIA, font, SS
def layers():
    W, H = 900 * SS, 560 * SS
    im = Image.new("RGB", (W, H), "#dff0fa"); d = ImageDraw.Draw(im); random.seed(4)
    tops = [90, 210, 330, 450]
    cols = ["#e8cf8f", "#b98f63", "#c9ccd0", "#8d7b74"]
    names = ["Qum", "Gil", "Ohaktosh", "Granit"]
    def edge(y, k): return [(x, (y + 14 * math.sin(x / (120 * SS) + k)) * SS) for x in range(0, W + 9 * SS, 8 * SS)]
    for i, y in enumerate(tops):
        d.polygon(edge(y, i * .6) + [(W, H), (0, H)], fill=cols[i])
        d.line(edge(y, i * .6), fill="#5c4a3a", width=2 * SS)
        for _ in range(170):
            x, yy = random.randint(0, W), random.randint((y + 26) * SS, (y + 104) * SS)
            if i == 0: d.ellipse((x, yy, x + 3 * SS, yy + 3 * SS), fill="#b8954c")
            elif i == 1: d.line((x, yy, x + 22 * SS, yy), fill="#9c7349", width=SS)
            elif i == 2: d.arc((x, yy, x + 16 * SS, yy + 12 * SS), 180, 360, fill="#8f9399", width=SS)
            else: d.line((x, yy, x + 6 * SS, yy + 6 * SS), fill="#5f504a", width=2 * SS)
        d.text((60 * SS, (y + 62) * SS), names[i], font=font(28, "b"), fill="#2b2119", anchor="lm", stroke_width=3 * SS, stroke_fill="white")
    x = 770 * SS
    d.line((x, 500 * SS, x, 150 * SS), fill="#c0392b", width=7 * SS)
    d.polygon([(x, 118 * SS), (x - 16 * SS, 152 * SS), (x + 16 * SS, 152 * SS)], fill="#c0392b")
    for y, t in ((130, "yosh"), (505, "qari")):
        d.text((x - 24 * SS, y * SS), t, font=font(28, "b"), fill="#c0392b", anchor="rm", stroke_width=3 * SS, stroke_fill="white")
    im.resize((900, 560), Image.LANCZOS).save(MEDIA / "geografiya-8/m-qatlamlar.webp", quality=88)
def save(im, name): im.resize((im.width // SS, im.height // SS), Image.LANCZOS).save(MEDIA / f"geografiya-8/{name}.webp", quality=88)
def label(d, x, y, t, size=24, fill="#2b2119", anchor="mm", style="b"):
    d.multiline_text((x * SS, y * SS), t, font=font(size, style), fill=fill, anchor=anchor, align="center", stroke_width=3 * SS, stroke_fill="white")
def artesian():
    """Mountain on the right feeds a tilted water layer between two clays; a well in the plain."""
    W, H = 900, 520
    im = Image.new("RGB", (W * SS, H * SS), "#dff0fa"); d = ImageDraw.Draw(im)
    def band(top, bottom, color):
        d.polygon([(x * SS, y * SS) for x, y in top + bottom[::-1]], fill=color)
    def curve(y0, rise, start=430):  # flat plain, then up to the mountain
        return [(x, y0 - (0 if x < start else rise * ((x - start) / (900 - start)) ** 1.6)) for x in range(0, 901, 10)]
    ground, clay1, water, clay2 = curve(190, 150), curve(250, 175), curve(330, 215), curve(410, 200)
    floor = [(0, 520), (900, 520)]
    band(ground, floor, "#e3cf9a"); band(clay1, floor, "#b98f63"); band(water, floor, "#7db9e2"); band(clay2, floor, "#b98f63")
    # the water layer reaches the surface on the slope
    d.line([(x * SS, y * SS) for x, y in ground], fill="#5c4a3a", width=3 * SS)
    for x in (640, 720, 800): 
        for k in range(3): d.line(((x + k * 18) * SS, 20 * SS, (x + k * 18 - 8) * SS, 46 * SS), fill="#3f8fd0", width=3 * SS)
    d.rectangle((196 * SS, 190 * SS, 212 * SS, 372 * SS), fill="#ffffff", outline="#444444", width=2 * SS)
    d.rectangle((199 * SS, 170 * SS, 209 * SS, 372 * SS), fill="#3f8fd0")
    for dx in (-1, 1): d.arc(((204 + dx * 16 - 16) * SS, 140 * SS, (204 + dx * 16 + 16) * SS, 200 * SS), 180, 360, fill="#3f8fd0", width=5 * SS)
    label(d, 204, 112, "Artezian quduq")
    label(d, 420, 222, "Tuproq, qum", 22); label(d, 420, 290, "Suv o‘tkazmas gil", 22); label(d, 420, 368, "Suvli qatlam", 24, "#1b5e94"); label(d, 420, 460, "Suv o‘tkazmas gil", 22)
    label(d, 500, 60, "Yomg‘ir va qor suvi\ntog‘da singadi", 20, "#1b5e94")
    d.line((790 * SS, 215 * SS, 640 * SS, 292 * SS), fill="#1b5e94", width=6 * SS)
    d.polygon([(622 * SS, 302 * SS), (644 * SS, 278 * SS), (654 * SS, 298 * SS)], fill="#1b5e94")
    save(im, "m-artezian")
def zones():
    """Height belts of the Central Asian mountains (heights: grade 8 book, pages 69-70)."""
    W, H = 900, 640
    im = Image.new("RGB", (W * SS, H * SS), "#e6f3fb"); d = ImageDraw.Draw(im)
    peak, base, ground = (470, 40), (40, 860), 600
    belts = [(3600, 4500, "#ffffff", "Qor va muz"), (2700, 3600, "#cfe39a", "Subalp va alp o‘tloqlari"), (2000, 2700, "#5f9b56", "O‘rmon"), (1200, 2000, "#c8cf6c", "Dasht"), (500, 1200, "#dcc57c", "Chalacho‘l (adir)"), (0, 500, "#ecd9a0", "Cho‘l")]
    Y = lambda m: ground - (ground - peak[1]) * m / 4500
    def xs(y):
        t = (y - peak[1]) / (ground - peak[1])
        return peak[0] - (peak[0] - base[0]) * t, peak[0] + (base[1] - peak[0]) * t
    for lo, hi, c, name in belts:
        (a, b), (e, f) = xs(Y(lo)), xs(Y(hi))
        d.polygon([(a * SS, Y(lo) * SS), (b * SS, Y(lo) * SS), (f * SS, Y(hi) * SS), (e * SS, Y(hi) * SS)], fill=c, outline="#7a6a4c")
        if lo < 3600: label(d, 470 if lo < 2700 else 470, (Y(lo) + Y(hi)) / 2, name, 23)
        else: label(d, 640, Y(hi) + 50, name, 23)
    for m in (500, 1200, 2000, 2700): label(d, xs(Y(m))[0] - 12, Y(m), f"{m} m".replace("1200", "1 200").replace("2000", "2 000").replace("2700", "2 700"), 19, "#7a3b12", "rm")
    d.rectangle((0, ground * SS, W * SS, H * SS), fill="#ecd9a0")
    save(im, "m-balandlik")
if __name__ == "__main__": layers(); artesian(); zones()
