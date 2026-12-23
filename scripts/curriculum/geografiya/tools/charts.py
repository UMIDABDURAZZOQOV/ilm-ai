"""Our own simple charts, for book charts whose fills are missing in the PDF.

bars(out, rows, unit, hi=...)  horizontal bars, one hue, value at the bar end.
lines(out, xs, {name: ys}, unit)  one or two series, named at the line end.
Numbers always come from the textbook page named next to the call (tools/ourcharts9.py)."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

MEDIA = Path(__file__).resolve().parents[5] / "ilm-ai-media"
INK, SOFT, GRID, BASE = "#191919", "#666666", "#e7e7e7", "#c2c2c2"
BLUE, PALE, ORANGE = "#257de0", "#84b9f3", "#f47230"
plt.rcParams["font.family"] = ["Segoe UI", "DejaVu Sans"]


def text(v):
    s = f"{v:,}".replace(",", " ").replace(".", ",")
    return s


def save(fig, out):
    target = MEDIA / out
    target.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(target, dpi=200, facecolor="white", pil_kwargs={"quality": 88, "method": 6})
    plt.close(fig)
    print(out)


def bars(out, rows, unit="", hi=None, title=""):
    """rows = [(name, value)]; hi = name drawn in full blue, the rest pale."""
    n = len(rows)
    fig, ax = plt.subplots(figsize=(5.6, 0.42 * n + (0.75 if title else 0.25)))
    top = max(v for _, v in rows)
    for i, (name, v) in enumerate(rows):
        color = BLUE if hi is None or name == hi or name in (hi or ()) else PALE
        ax.barh(i, v, height=0.56, color=color, linewidth=0)
        ax.text(v + top * 0.015, i, f"{text(v)}{unit}", va="center", fontsize=12.5, color=INK,
                fontweight="bold" if color == BLUE and hi else "normal")
    ax.set_yticks(range(n), [r[0] for r in rows], fontsize=12.5, color=INK)
    ax.invert_yaxis()
    ax.set_xlim(0, top * 1.24)
    ax.set_xticks([])
    ax.tick_params(length=0)
    for side in ("top", "right", "bottom"):
        ax.spines[side].set_visible(False)
    ax.spines["left"].set_color(BASE)
    if title:
        fig.suptitle(title, x=0.02, ha="left", fontsize=13, color=SOFT)
    fig.tight_layout()
    save(fig, out)


def lines(out, xs, series, unit="", title="", ymin=None):
    fig, ax = plt.subplots(figsize=(5.6, 3.5))
    for (name, ys), color in zip(series.items(), (BLUE, ORANGE)):
        ax.plot(xs, ys, color=color, lw=2.2, marker="o", ms=6, mec="white", mew=1.2)
        ax.annotate(f"{name}" if len(series) > 1 else "", (xs[-1], ys[-1]), xytext=(8, 0),
                    textcoords="offset points", va="center", fontsize=12, color=INK)
        for x, y in zip(xs, ys):
            ax.annotate(text(y), (x, y), xytext=(0, 9), textcoords="offset points", ha="center", fontsize=11, color=INK)
    ax.set_xticks(xs, [str(x) for x in xs], fontsize=11.5, color=SOFT)
    ax.set_yticks([])
    lo = min(min(v) for v in series.values()); hi = max(max(v) for v in series.values())
    ax.set_ylim(lo - (hi - lo) * 0.2 if ymin is None else ymin, hi + (hi - lo) * 0.2)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color(BASE)
    ax.tick_params(length=0)
    if title:
        fig.suptitle(title, x=0.02, ha="left", fontsize=13, color=SOFT)
    fig.tight_layout()
    save(fig, out)


def groups(out, cats, series, unit="", title=""):
    """Two or three named series side by side, horizontal, values at the ends."""
    colors = (BLUE, ORANGE, "#00b894")
    k, n = len(series), len(cats)
    fig, ax = plt.subplots(figsize=(5.6, 0.34 * k * n + 0.95))
    top = max(max(v) for v in series.values())
    h = 0.8 / k
    for j, (name, vals) in enumerate(series.items()):
        for i, v in enumerate(vals):
            y = i + (j - (k - 1) / 2) * h
            ax.barh(y, v, height=h * 0.86, color=colors[j], linewidth=0, label=name if i == 0 else None)
            ax.text(v + top * 0.015, y, f"{text(v)}{unit}", va="center", fontsize=11.5, color=INK)
    ax.set_yticks(range(n), [str(c) for c in cats], fontsize=12.5, color=INK)
    ax.invert_yaxis()
    ax.set_xlim(0, top * 1.24)
    ax.set_xticks([])
    ax.tick_params(length=0)
    for side in ("top", "right", "bottom"):
        ax.spines[side].set_visible(False)
    ax.spines["left"].set_color(BASE)
    ax.legend(loc="lower center", bbox_to_anchor=(0.45, 1.0), ncol=k, frameon=False, fontsize=12, labelcolor=INK, handlelength=1, handleheight=1)
    if title:
        fig.suptitle(title, x=0.02, ha="left", fontsize=13, color=SOFT)
    fig.tight_layout()
    save(fig, out)


def pyramid(out, ages, left, right, names, title=""):
    """ages from oldest to youngest; left and right in thousands of people."""
    fig, (a, b) = plt.subplots(1, 2, figsize=(5.6, 0.31 * len(ages) + 1.0), sharey=True)
    top = max(max(left), max(right)) * 1.36
    for ax, vals, color, name in ((a, left, ORANGE, names[0]), (b, right, BLUE, names[1])):
        ax.barh(range(len(ages)), vals, height=0.74, color=color, linewidth=0)
        ax.set_xticks([]); ax.tick_params(length=0)
        for side in ax.spines.values():
            side.set_visible(False)
        ax.set_title(name, fontsize=12.5, color=INK)
        for i, v in enumerate(vals):
            ax.text(v + top * 0.02, i, text(round(v)), va="center", ha="right" if ax is a else "left", fontsize=10, color=INK)
    a.set_xlim(top, 0); b.set_xlim(0, top)
    a.invert_yaxis()
    a.set_yticks([])
    fig.tight_layout(rect=(0, 0, 1, 0.96 if title else 1))
    fig.subplots_adjust(wspace=0.26)
    x = (a.get_position().x1 + b.get_position().x0) / 2
    for i, age in enumerate(ages):
        y = a.transData.transform((0, i))[1] / fig.bbox.height
        fig.text(x, y, age, ha="center", va="center", fontsize=10.5, color=INK)
    if title:
        fig.suptitle(title, x=0.02, ha="left", fontsize=13, color=SOFT)
    save(fig, out)


def rings(out, names, title=""):
    """Rings around a town, from the centre outwards (Thunen)."""
    from matplotlib.patches import Circle
    shades = ["#0f4a96", "#257de0", "#6aabf1", "#b6d5f8"]
    fig, ax = plt.subplots(figsize=(5.6, 5.2 if title else 4.9))
    n = len(names)
    for i in range(n - 1, -1, -1):
        ax.add_patch(Circle((0, 0), i + 1, color=shades[i], ec="white", lw=2))
    for i, name in enumerate(names):
        y = 0 if i == 0 else i + 0.5
        ax.text(0, y, name, ha="center", va="center", fontsize=11.5 if i else 10.5, color="white" if i < 2 else INK, fontweight="bold")
    ax.set_xlim(-n - 0.1, n + 0.1); ax.set_ylim(-n - 0.1, n + 0.1)
    ax.set_aspect("equal"); ax.axis("off")
    if title:
        fig.suptitle(title, x=0.02, ha="left", fontsize=13, color=SOFT)
    fig.tight_layout()
    save(fig, out)
