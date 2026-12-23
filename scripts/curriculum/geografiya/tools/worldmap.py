"""Our own labelled maps from Natural Earth (public domain), drawn with Pillow.

draw("name.webp", center=(lon, lat), span=(w_deg, h_deg), ...) for a region
(Lambert azimuthal equal-area) or world=True for the whole world (Equal Earth).
Marks: (kind, lon, lat, text[, dx, dy]) with kind in peak, city, sea, land, river, dot, num.
fills: {ISO_A3 code: color}. Coordinates in degrees; nothing is guessed by the tool."""
import json, math, functools
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from shapely.geometry import shape, box, LineString
from shapely.ops import transform

DATA = Path(__file__).resolve().parents[5] / "ilm-ai-geografiya-sources" / "naturalearth"
MEDIA = Path(__file__).resolve().parents[5] / "ilm-ai-media"
SEA, LAND, EDGE, WATER = "#cfe6f5", "#f3ecd6", "#a89f88", "#5a9bd0"
SS = 2


@functools.lru_cache(None)
def layer(name):
    data = json.loads((DATA / f"{name}.geojson").read_text(encoding="utf8"))
    return [(shape(f["geometry"]).buffer(0) if "Poly" in f["geometry"]["type"] else shape(f["geometry"]),
             f["properties"]) for f in data["features"] if f["geometry"]]


@functools.lru_cache(None)
def caspian(detail):
    from shapely.geometry import Point
    from shapely.ops import unary_union
    window = box(44, 34, 58, 50)
    near = unary_union([g for g, _ in layer(f"ne_{detail}_admin_0_countries") if g.intersects(window)])
    gap = window.difference(near)
    return [g for g in getattr(gap, "geoms", [gap]) if g.contains(Point(50.5, 42))]


def font(size, style=""):
    return ImageFont.truetype(f"C:/Windows/Fonts/{ {'b': 'arialbd', 'i': 'ariali'}.get(style, 'arial')}.ttf", int(size * SS))


def laea(lon0, lat0):
    l0, p0 = math.radians(lon0), math.radians(lat0)
    def f(lon, lat):
        l, p = math.radians(lon) - l0, math.radians(lat)
        c = 1 + math.sin(p0) * math.sin(p) + math.cos(p0) * math.cos(p) * math.cos(l)
        k = math.sqrt(2 / max(c, 1e-6))
        return (k * math.cos(p) * math.sin(l),
                k * (math.cos(p0) * math.sin(p) - math.sin(p0) * math.cos(p) * math.cos(l)))
    return f


def equal_earth(lon, lat):
    A = (1.340264, -0.081106, 0.000893, 0.003796)
    t = math.asin(math.sqrt(3) / 2 * math.sin(math.radians(lat)))
    t2, t6 = t * t, t ** 6
    x = 2 * math.sqrt(3) * math.radians(lon) * math.cos(t) / (3 * (9 * A[3] * t6 * t2 + 7 * A[2] * t6 + 3 * A[1] * t2 + A[0]))
    return x, t * (A[3] * t6 * t2 + A[2] * t6 + A[1] * t2 + A[0])


def draw(src, center=(0, 0), span=(60, 60), world=False, width=1000, borders=True, rivers=True, fills=None,
         lines=(), areas=(), marks=(), legend=(), detail="50m", river_rank=5, lakes=True, bounds=None, text=None, arrows=(), on_land=False, polar=None, fine=False):
    text_scale = text or (1.75 if world else 1.35) * width / 1000
    west, east, south, north = bounds or (
        (-180, 180, -89, 89) if world else
        (center[0] - span[0] / 2, center[0] + span[0] / 2, center[1] - span[1] / 2, center[1] + span[1] / 2))
    project = equal_earth if world else laea(*center)
    edge = [project(lo, la) for lo, la in
            [(west + (east - west) * i / 60, y) for i in range(61) for y in (south, north)] +
            [(x, south + (north - south) * i / 60) for i in range(61) for x in (west, east)]]
    if not world:  # frame through the middle of each side, so the map fills the picture
        midx, midy = (west + east) / 2, (south + north) / 2
        edge = [project(west, midy), project(east, midy), project(midx, south), project(midx, north)]
    if polar:  # a pole in the middle; polar = the latitude reached at the frame
        west, east = -180, 180
        south, north = (polar, 90) if center[1] > 0 else (-90, polar)
        edge = [project(lo, polar) for lo in (0, 90, 180, -90)]
    x0, x1 = min(p[0] for p in edge), max(p[0] for p in edge)
    y0, y1 = min(p[1] for p in edge), max(p[1] for p in edge)
    W = width * SS
    k = W / (x1 - x0)
    H = int((y1 - y0) * k)
    # the key must be readable on a phone: as large as fits, one column if two would be small
    key = cols = row = 0
    for cols in (2, 1):
        key = int(29 * width / 1000)
        while key > 10 and any(font(key).getlength(t) > (width / cols - (30 + key * 1.9 if c else 26)) * SS for c, t in legend):
            key -= 1
        if key >= 24 * width / 1000:
            break
    row = int(key * 1.5)
    leg_h = int((len(legend) + cols - 1) // cols * row * SS + (14 * SS if legend else 0))
    img = Image.new("RGB", (W, H + leg_h), "white" if world else SEA)
    d = ImageDraw.Draw(img)
    def xy(lon, lat):
        x, y = project(lon, lat)
        return (x - x0) * k, (y1 - y) * k
    if world:
        rim = [xy(-180, la) for la in range(-89, 90, 2)] + [xy(180, la) for la in range(89, -90, -2)]
        d.polygon(rim, fill=SEA)
    pad = 25
    clips = []
    if not world:  # the box may cross the 180° line: then also take the shifted copies
        from shapely.affinity import translate
        whole = box(west - pad, max(-90, south - pad), east + pad, min(90, north + pad))
        for shift in (0,) if polar else (-360, 0, 360):
            part = translate(whole, shift).intersection(box(-180, -90, 180, 90))
            if not part.is_empty and part.area > 0:
                clips.append(part)

    def pieces(geom):
        for one in ([geom] if world else [geom.intersection(c) for c in clips]):
            yield from getattr(one, "geoms", [one])

    def polygons(geom, fill, line=None, w=1):
        for part in pieces(geom):
            if part.geom_type != "Polygon" or part.is_empty:
                continue
            ring = [xy(*c[:2]) for c in part.exterior.segmentize(2).coords]
            if fill:
                d.polygon(ring, fill=fill)
            if line:
                d.line(ring, fill=line, width=int(w * SS))

    def polyline(geom, color, w, dash=False):
        for part in pieces(geom):
            if part.geom_type != "LineString" or part.is_empty:
                continue
            pts = [xy(*c[:2]) for c in part.segmentize(1).coords]
            if not dash:
                d.line(pts, fill=color, width=int(w * SS), joint="curve")
            else:
                run = 0
                for a, b in zip(pts, pts[1:]):
                    if int(run / (9 * SS)) % 2 == 0:
                        d.line([a, b], fill=color, width=int(w * SS))
                    run += math.dist(a, b)

    fills = fills or {}
    for geom, _ in layer(f"ne_{detail}_land"):
        polygons(geom, LAND, "#7d8f9c", 1)
    for geom, p in layer(f"ne_{detail}_admin_0_countries"):
        color = fills.get(p["ADM0_A3"])
        if color or borders:
            polygons(geom, color, EDGE if borders else None, .8)
    for ring in caspian(detail):  # Natural Earth's land layer has no hole for it
        polygons(ring, SEA, WATER, .8)
    if on_land:
        from shapely.ops import unary_union
        land = unary_union([g for g, q in layer(f"ne_{detail}_admin_0_countries") if on_land is True or q["CONTINENT"] == on_land])
    for points, color in areas:
        from shapely.geometry import Polygon
        overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
        r = .5 if x1 - x0 > .4 else .15
        zone = Polygon(points).buffer(-r).buffer(2 * r).buffer(-r) if fine else Polygon(points)
        if on_land:
            zone = zone.buffer(0).intersection(land)
        for part in getattr(zone, "geoms", [zone]):
            if part.geom_type == "Polygon" and not part.is_empty:
                ImageDraw.Draw(overlay).polygon([xy(*c) for c in part.exterior.segmentize(2).coords], fill=color)
        img.paste(overlay, (0, 0), overlay)
    if lakes and not world:
        for geom, p in layer("ne_10m_lakes" if fine else "ne_50m_lakes"):
            if p.get("scalerank", 0) <= (6 if fine else 3):
                polygons(geom, SEA, WATER, .8)
    if rivers and not world:
        for geom, p in layer("ne_10m_rivers_lake_centerlines" if fine else "ne_50m_rivers_lake_centerlines"):
            if p.get("scalerank", 9) <= river_rank:
                polyline(geom, WATER, 1.6)
    for points, color, w, *dash in lines:
        polyline(LineString(points), color, w, bool(dash and dash[0]))
    for points, color, *w in arrows:
        pts = [xy(*c) for c in LineString(points).segmentize(1).coords]
        # smooth the corners a little
        for _ in range(3):
            pts = [pts[0]] + [((a[0] + b[0] + c[0]) / 3, (a[1] + b[1] + c[1]) / 3) for a, b, c in zip(pts, pts[1:], pts[2:])] + [pts[-1]]
        width_ = int((w[0] if w else 5) * text_scale * SS)
        d.line(pts, fill=color, width=width_, joint="curve")
        (ax, ay), (bx, by) = pts[-3 if len(pts) > 2 else 0], pts[-1]
        n = math.dist((ax, ay), (bx, by)) or 1
        ux, uy, h = (bx - ax) / n, (by - ay) / n, width_ * 2.6
        d.polygon([(bx + ux * h, by + uy * h), (bx - uy * h * .7, by + ux * h * .7), (bx + uy * h * .7, by - ux * h * .7)], fill=color)
    styles = {"peak": ("#5a3a1a", "b", 15), "city": ("#222222", "", 15), "sea": ("#1b5e94", "i", 13 if world else 18), "land": ("#6b3f10", "b", 17),
              "river": ("#1b5e94", "i", 14), "dot": ("#222222", "", 15), "big": ("#444444", "b", 22), "ocean": ("#1b5e94", "i", 15 if world else 24)}
    for kind, lon, lat, label, *off in marks:
        x, y = xy(lon, lat)
        dx, dy = (off + [0, 0])[:2] if off else (0, 0)
        if kind == "num":
            r = 12 * text_scale * SS
            d.ellipse((x - r, y - r, x + r, y + r), fill="#d02020", outline="white", width=2 * SS)
            d.text((x, y), label, font=font(14 * text_scale, "b"), fill="white", anchor="mm")
            continue
        color, style, size = styles[kind]
        r = 5 * SS
        if kind == "peak":
            d.polygon([(x, y - 1.6 * r), (x - 1.3 * r, y + r), (x + 1.3 * r, y + r)], fill="#8a4b14")
        elif kind in ("city", "dot"):
            d.ellipse((x - r, y - r, x + r, y + r), fill="#c02020", outline="white", width=SS)
        anchor, tx, ty = "mm", x + dx * SS, y + dy * SS
        if kind in ("peak", "city", "dot"):
            anchor, tx = ("lm", x + (8 + 3 * text_scale + dx) * SS) if dx >= 0 else ("rm", x + (dx - 0) * SS)
        x_0, y_0, x_1, y_1 = d.multiline_textbbox((tx, ty), label, font=font(size * text_scale, style), anchor=anchor)
        gap = 8 * SS
        tx += max(0, gap - x_0) - max(0, x_1 - (W - gap))
        ty += max(0, gap - y_0) - max(0, y_1 - (H - gap))
        d.multiline_text((tx, ty), label, font=font(size * text_scale, style), fill=color, anchor=anchor, align="center",
                         stroke_width=int(2.2 * SS), stroke_fill="#ffffff")
    if legend:
        d.rectangle((0, H, W, H + leg_h), fill="white")
        for i, (color, label) in enumerate(legend):
            x, y = (12 + (i % cols) * width / cols) * SS, H + (8 + i // cols * row) * SS
            if color:
                d.rectangle((x, y, x + key * 1.5 * SS, y + key * 1.05 * SS), fill=color, outline="#555")
            d.text((x + (key * 1.9 if color else 0) * SS, y + key * .52 * SS), label, font=font(key), fill="#222", anchor="lm")
    if not world:
        d.rectangle((0, 0, W - 1, H + leg_h - 1), outline="#555", width=2 * SS)
    out = MEDIA / src
    out.parent.mkdir(parents=True, exist_ok=True)
    img.resize((width, img.height // SS), Image.LANCZOS).save(out, quality=88, method=6)
    return out
