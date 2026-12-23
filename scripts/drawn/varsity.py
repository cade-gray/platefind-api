"""Block letters and mascots for school and team plates. Schools' own marks are
never traced: a plate gets its letters in a plain varsity block, in the school's
colours, or a generic animal of the right kind.

word("GT", x, y, w, h, fill, edge)   letters in a w by h box, top left at (x, y)
MASCOTS: each function draws in about a 100-unit box round the origin."""

import math

from insignia import arc_text
from kit import circle, ellipse, g, path, rect

# Centre lines in a unit box, corners cut like a jersey letter: c marks a cut corner.
# "stem" ends that carry a slab foot are listed after the bar as (u, v).
_L = {
    "A": ("M.08 1 L.38 0 L.62 0 L.92 1 M.22 .66 L.78 .66", ((.06, 1), (.94, 1))),
    "B": ("M.14 0 L.8 0 L1 .14 L1 .38 L.84 .49 L.14 .49 M.84 .49 L1 .62 L1 .86 L.8 1 L.14 1 M.14 0 L.14 1", ((.08, 0), (.08, 1))),
    "C": ("M1 .32 L1 .16 L.78 0 L.22 0 L0 .16 L0 .84 L.22 1 L.78 1 L1 .84 L1 .68", ()),
    "D": ("M.14 0 L.76 0 L1 .18 L1 .82 L.76 1 L.14 1 M.14 0 L.14 1", ((.08, 0), (.08, 1))),
    "E": ("M.12 0 L1 0 L1 .2 M.12 .49 L.72 .49 M.12 1 L1 1 L1 .8 M.12 0 L.12 1", ((.06, 0), (.06, 1))),
    "F": ("M.12 0 L1 0 L1 .22 M.12 .49 L.72 .49 M.12 0 L.12 1", ((.06, 0), (.12, 1))),
    "G": ("M1 .3 L1 .16 L.78 0 L.22 0 L0 .16 L0 .84 L.22 1 L.78 1 L1 .84 L1 .56 L.58 .56", ()),
    "H": ("M.12 0 L.12 1 M.88 0 L.88 1 M.12 .5 L.88 .5", ((.12, 0), (.12, 1), (.88, 0), (.88, 1))),
    "I": ("M.5 0 L.5 1", ((.5, 0), (.5, 1))),
    "J": ("M.74 0 L.74 .84 L.54 1 L.2 1 L0 .84 L0 .66", ((.74, 0),)),
    "K": ("M.12 0 L.12 1 M.88 0 L.14 .6 M.4 .42 L.9 1", ((.12, 0), (.12, 1), (.86, 0), (.9, 1))),
    "L": ("M.16 0 L.16 1 L1 1 L1 .74", ((.16, 0), (.08, 1))),
    "M": ("M.1 1 L.1 0 M.13 .05 L.5 .62 L.87 .05 M.9 0 L.9 1", ((.1, 1), (.9, 1), (.06, 0), (.94, 0))),
    "N": ("M.12 1 L.12 0 M.17 .06 L.83 .94 M.88 1 L.88 0", ((.12, 1), (.06, 0), (.88, 0))),
    "O": ("M.22 0 L.78 0 L1 .16 L1 .84 L.78 1 L.22 1 L0 .84 L0 .16 Z", ()),
    "P": ("M.14 1 L.14 0 L.8 0 L1 .14 L1 .42 L.8 .56 L.14 .56", ((.08, 0), (.14, 1))),
    "Q": ("M.22 0 L.78 0 L1 .16 L1 .84 L.78 1 L.22 1 L0 .84 L0 .16 Z M.6 .7 L1 1.08", ()),
    "R": ("M.14 1 L.14 0 L.8 0 L1 .14 L1 .38 L.8 .52 L.14 .52 M.6 .52 L.92 1", ((.08, 0), (.14, 1), (.94, 1))),
    "S": ("M1 .3 L1 .16 L.78 0 L.22 0 L0 .16 L0 .36 L.2 .5 L.8 .5 L1 .64 L1 .84 L.78 1 L.22 1 L0 .84 L0 .7", ()),
    "T": ("M0 .26 L0 0 L1 0 L1 .26 M.5 0 L.5 1", ((.5, 1),)),
    "U": ("M.1 0 L.1 .84 L.3 1 L.7 1 L.9 .84 L.9 0", ((.1, 0), (.9, 0))),
    "V": ("M.08 0 L.4 1 L.6 1 L.92 0", ((.06, 0), (.94, 0))),
    "W": ("M.04 0 L.24 1 L.34 1 L.5 .3 L.66 1 L.76 1 L.96 0", ((.04, 0), (.96, 0))),
    "X": ("M.1 0 L.9 1 M.9 0 L.1 1", ((.1, 0), (.9, 0), (.1, 1), (.9, 1))),
    "Y": ("M.08 0 L.5 .54 L.92 0 M.5 .5 L.5 1", ((.08, 0), (.92, 0), (.5, 1))),
    "Z": ("M.04 .22 L.04 0 L.98 0 L.04 1 L1 1 L1 .78", ()),
    "&": ("M1 1 L.24 .3 L.24 .12 L.4 0 L.62 0 L.76 .12 L.76 .26 L.04 .66 L.04 .86 L.22 1 L.56 1 L.98 .58", ()),
    " ": ("", ()),
}


def _letter(ch, x, y, w, h, s, foot):
    """(bars, slab feet) for one letter in its box, each a list of (points, closed)."""
    bar, feet = _L[ch]
    t, runs = s * .62, []
    for part in bar.split("M")[1:]:
        shut = part.strip().endswith("Z")
        pts = [tuple(float(v) for v in q.split()) for q in part.replace("Z", "").split("L")]
        runs.append(([(x + s / 2 + u * (w - s), y + s / 2 + v * (h - s)) for u, v in pts], shut))
    # stems that end on the top or bottom edge run out to it
    ft = []
    for pts, shut in runs:
        if not shut:
            for i, j in ((0, 1), (-1, -2)):
                (px, py), (qx, qy) = pts[i], pts[j]
                if abs(py - qy) > abs(px - qx) * .5 and (abs(py - y - s / 2) < .01 or abs(py - y - h + s / 2) < .01):
                    k = s / 2 / abs(py - qy) * (.45 if abs(px - qx) > abs(py - qy) * .15 else 1)
                    pts[i] = (px + (px - qx) * k, py + (py - qy) * k)
    if foot:
        for u, v in feet:
            cx, yy = x + s / 2 + u * (w - s), y + (t / 2 if v == 0 else h - t / 2)
            ft.append(([(max(x - s * .15, cx - s * .92), yy), (min(x + w + s * .15, cx + s * .92), yy)], False))
    return runs, ft


def _trace(runs, ext):
    """Path data, open ends pushed out by ext so an outline closes round them."""
    d = ""
    for pts, shut in runs:
        pts = list(pts)
        if ext and not shut:
            for i, j in ((0, 1), (-1, -2)):
                (px, py), (qx, qy) = pts[i], pts[j]
                n = ((px - qx) ** 2 + (py - qy) ** 2) ** .5 or 1
                pts[i] = (px + (px - qx) / n * ext, py + (py - qy) / n * ext)
        d += "M" + "L".join(f"{a:.1f} {b:.1f}" for a, b in pts) + ("Z" if shut else "")
    return d


def word(body, x, y, w, h, fill, edge=None, s=None, ew=1.2, gap=None, foot=True, edge2=None, ew2=1.0, skew=0, lift=None):
    """Varsity letters filling a box; `edge` outlines them, `edge2` outlines
    that. `lift` drops each letter by a number of units (a stepped monogram)."""
    n = len(body)
    wide = {"I": .5, "M": 1.2, "W": 1.3, " ": .5}
    tot = sum(wide.get(c, 1) for c in body)
    s = s or min(h * .24, w / tot * .27)
    gap = s * .42 + 1.6 * ew * bool(edge) if gap is None else gap
    unit = (w - gap * (n - 1)) / tot
    bars, feet, px = [], [], x
    for i, c in enumerate(body):
        cw = unit * wide.get(c, 1)
        a, b = _letter(c, px, y + (lift[i] if lift else 0), cw, h, s, foot)
        bars += a
        feet += b
        px += cw + gap
    out, t = "", s * .62
    for col, e in ((edge2, ew + ew2), (edge, ew), (fill, 0)):
        if col:
            out += path(_trace(bars, e), "none", stroke=col, sw=round(s + 2 * e, 2))
            if feet:
                out += path(_trace(feet, e), "none", stroke=col, sw=round(t + 2 * e, 2))
    out = out.replace("<path ", '<path stroke-miterlimit="1.6" ')      # no spikes on N and M
    if skew:
        out = f'<g transform="translate({x + w / 2:.1f} {y + h / 2:.1f}) skewX({-skew}) translate({-(x + w / 2):.1f} {-(y + h / 2):.1f})">{out}</g>'
    return out


def banner(cx, cy, w, h, body, fill, edge, ink, size, tails=True):
    """An arched name banner with folded tails."""
    x0, x1, up = cx - w / 2, cx + w / 2, h * .42
    out = ""
    if tails:
        for s, x in ((-1, x0), (1, x1)):
            out += path(f"M{x - s * 4} {cy - h * .24} L{x + s * 6} {cy - h * .1} L{x + s * 3} {cy + h * .32} L{x + s * 7} {cy + h * .72} L{x - s * 4} {cy + h * .58} Z", fill, stroke=edge, sw=1.2, join="round")
    out += path(f"M{x0} {cy - h / 2} C{cx - w / 6} {cy - h / 2 - up} {cx + w / 6} {cy - h / 2 - up} {x1} {cy - h / 2} L{x1} {cy + h / 2} C{cx + w / 6} {cy + h / 2 - up} "
                f"{cx - w / 6} {cy + h / 2 - up} {x0} {cy + h / 2} Z", fill, stroke=edge, sw=1.3, join="round")
    r = w * w / (8 * up * .8)
    span = math.degrees(w * .8 / r)
    return out + arc_text(body, r, 0, size, ink, span=span, family="Rockwell,'Roboto Slab',Georgia,serif", weight="800", cx=cx, cy=cy + r + size * .36 - up * .62)


def profile_roundel(g_="#7a2536", gold="#c8ae72", sk="#f6f1e8"):
    """An anonymous profile in a garnet and black roundel, a plain feathered spear
    below; radius 28 round (40, 76)."""
    return "".join((circle(40, 76, 27, "#17171b"), path("M40 49A27 27 0 0 1 40 103Z", g_), circle(40, 76, 27, "none", stroke=gold, sw=2.2), circle(40, 76, 28.4, "none", stroke="#17171b", sw=1),
          path("M32 62C35 55 48 54 52 60C55 64 54 67 53 69L57 75L54 77C55 80 54 82 52 83C53 88 49 90 44 88L43 97C36 97 32 92 32 86C28 82 28 70 32 62Z", sk, stroke="#17171b", sw=1),
          path("M30 64C32 54 46 50 53 57C46 57 40 61 38 67L36 78C32 77 29 72 30 64Z", "#17171b"), path("M45 67C48 65 51 66 52 68M46 70H50", "none", stroke="#17171b", sw=1.4), path("M42 74L50 71M41.6 78L49.4 75.4", "none", stroke="#c8303a", sw=1.8), path("M47 84L53 83", "none", stroke="#17171b", sw=1),
          path("M22 82L56 100", "none", stroke=gold, sw=2.4), path("M26 82C36 82 48 90 60 103C46 102 34 96 26 82Z", "#a8424e", stroke=gold, sw=1.2), path("M28 84L56 101M36 86L38 92M43 89L46 97", "none", stroke="#f0e0b0", sw=.9), circle(22, 81.4, 4.4, "#b8604a", stroke=gold, sw=1.2)))


# ------------------------------------------------------------------ mascots

def both(body):
    """A right half and its mirror image."""
    return body + g(body, s=-1, sy=1)


def paw(c="#f56600", edge=None):
    """A big cat's or dog's paw print, tilted as if mid-stride."""
    toes = ((-27, -14, 10.5, 14.5, -28), (-9, -31, 10.5, 15.5, -8), (14, -29, 10.5, 15.5, 14), (32, -9, 10, 14, 34))
    out = "".join(ellipse(x, y, a, b, c, rotate=r) for x, y, a, b, r in toes)
    out += path("M2 -8 C14 -8 18 2 25 9 C33 18 30 32 18 33 C10 34 8 29 1 29 C-6 29 -10 35 -19 33 C-30 30 -31 17 -22 8 C-14 1 -10 -8 2 -8 Z", c)
    return g(out, rotate=8)


def gator(green="#1c7a3a", dark="#0d3d1e", belly="#e9d9a0", mouth="#b8342c"):
    """An alligator's head from the side, jaws open, facing right."""
    out = path("M-22 2 L44 -9 L46 6 L-12 14 Z", mouth)
    out += path("M-50 -4 C-50 -16 -42 -22 -34 -22 C-32 -30 -20 -32 -15 -24 C-10 -18 0 -18 12 -20 C24 -22 32 -26 38 -29 C44 -32 50 -28 50 -21 C50 -15 46 -11 40 -10 "
                "C26 -8 8 -3 -14 4 C-20 8 -30 8 -34 4 Z", green, stroke=dark, sw=2, join="round")
    out += path("M-50 -4 L-34 4 C-28 9 -18 10 -10 12 C8 16 28 10 44 3 C49 2 50 7 47 11 C36 24 10 32 -14 30 C-36 29 -50 16 -50 -4 Z", green, stroke=dark, sw=2, join="round")
    out += path("M-46 10 C-36 24 -10 28 10 24 C24 21 36 16 44 9 C36 22 10 31 -14 29 C-30 28 -42 20 -46 10 Z", belly)
    top = [(-8, 2), (2, -1), (12, -4), (22, -6.4), (31, -8.4), (40, -10)]
    out += "".join(path(f"M{x - 3.4} {y} L{x + .4} {y + 9.4} L{x + 3.4} {y - .8} Z", "#ffffff", stroke=dark, sw=.7) for x, y in top)
    low = [(-1, 13.6), (9, 13.6), (19, 12), (29, 9), (38, 5.6)]
    out += "".join(path(f"M{x - 3.2} {y + .6} L{x + .6} {y - 8} L{x + 3.4} {y - .6} Z", "#ffffff", stroke=dark, sw=.7) for x, y in low)
    out += ellipse(-24, -21, 5.6, 4.6, "#f2d23c") + ellipse(-22.6, -21, 1.6, 4.2, "#14100c") + path("M-31 -23 C-28 -30 -20 -30 -17 -23", "none", stroke=dark, sw=2.2)
    out += ellipse(44, -24, 2.4, 1.6, dark) + path("M-4 -16 C2 -13 8 -14 14 -16 M10 -13 C16 -11 22 -13 28 -16 M-42 -10 C-38 -14 -34 -14 -30 -12 M-38 -2 C-34 -6 -28 -6 -24 -4",
                                                   "none", stroke=dark, sw=1.5, cap="round")
    return out


def ram(horn="#e8c21c", face="#e8c21c", line="#1a7cc0", eye="#1a7cc0"):
    """A ram's head from the side, a full curled horn, facing right."""
    out = path("M10 -30 C24 -24 28 -8 34 4 C40 12 46 20 46 30 C46 38 40 44 32 44 C26 44 22 40 16 36 C6 30 -2 18 -4 6 Z", face, stroke=line, sw=3.6, join="round")
    out += path("M46 31 C42 30 39 32 38 36 M32 43 C32 40 34 38 37 38", "none", stroke=line, sw=2, cap="round")
    out += path("M20 -4 C26 -6 29 -2 30 3 C25 4 21 1 20 -4 Z", "#ffffff", stroke=line, sw=1.8) + circle(26.4, -.4, 1.9, eye)
    # the horn sweeps back, down and forward to a point under the eye
    out += path("M12 -34 C-10 -48 -44 -36 -48 -4 C-51 26 -24 46 0 38 C18 32 24 12 12 0 C4 -8 -12 -6 -14 6 C-15 14 -8 19 -2 16 C-6 12 -5 6 0 7 C6 8 7 17 0 21 "
                "C-12 28 -28 18 -28 0 C-28 -20 -4 -28 14 -14 C20 -20 18 -30 12 -34 Z", "#ffffff", stroke=line, sw=3.4, join="round")
    out += path("M10 -30 C-10 -42 -40 -32 -44 -4 C-46 22 -24 41 -1 34 C14 29 19 13 9 4 C3 -2 -9 -1 -10 7 C-10 11 -7 13 -4 13 C-7 4 4 1 9 9 C13 18 4 25 -4 26 "
                "C-20 27 -32 14 -32 0 C-32 -22 -8 -32 12 -19 C15 -23 14 -27 10 -30 Z", horn)
    ribs = "M-6 -37 L-7 -26 M-21 -33 L-17 -22 M-34 -23 L-26 -15 M-42 -8 L-32 -4 M-43 8 L-32 8 M-37 22 L-27 17 M-25 33 L-18 24 M-9 37 L-7 27"
    return out + path(ribs, "none", stroke=line, sw=1.6, cap="round")


def panther_face(c="#1f4aa8", hi="#ffffff", edge="#1f4aa8", eye="#ffffff"):
    """A panther's face from the front, snarling."""
    half = path("M0 -34 C10 -38 18 -40 24 -40 C30 -46 42 -48 50 -46 C50 -32 46 -20 40 -14 C40 0 36 12 28 20 C24 34 14 46 0 48 Z", c)
    half += path("M29 -38 C34 -42 41 -43 45 -42 C44 -32 41 -24 37 -20 C36 -28 33 -34 29 -38 Z", hi)
    half += path("M5 -30 C10 -34 16 -35 21 -34 C17 -26 11 -20 5 -17 Z", hi)
    half += path("M7 -8 C14 -14 22 -17 32 -17 C28 -9 20 -4 11 -4 Z", hi) + circle(18.5, -10, 3, c)
    half += path("M34 -10 C36 0 32 10 25 15 L30 4 L24 7 L29 -2 L22 0 C27 -4 31 -7 34 -10 Z", hi)
    half += path("M3 9 C10 4 20 8 23 15 C20 19 14 20 10 18 C7 17 4 15 3 9 Z", hi)
    half += path("M0 22 C6 23 13 23 18 20 C18 31 12 41 0 43 Z", "#10204a") + path("M4 23 L7.6 34 L12 22 Z M4 40.6 L6 33 L9.6 38 Z", "#ffffff")
    return both(half) + path("M-8 -2 L8 -2 C8 5 3 9 0 10 C-3 9 -8 5 -8 -2 Z", hi) + path("M-5 0 L5 0 C5 4 2 6.6 0 7 C-2 6.6 -5 4 -5 0 Z", c) + path("M-7 38 C-3 35 3 35 7 38 L0 43 Z", "#d8646c")


def cat_profile(c="#12325c", mid="#a9b4be", hi="#ffffff"):
    """A jaguar's head and neck from the side, jaws open, facing right."""
    out = path("M-50 -34 L-42 -26 C-32 -34 -16 -36 -4 -30 L12 -18 C26 -14 40 -8 48 2 C50 8 48 14 44 18 L38 20 L34 27 L30 20 L22 19 C16 22 14 28 18 33 L28 32 L31 25 L36 34 "
                "C38 42 32 50 22 50 C8 50 2 42 -8 40 C-18 42 -24 50 -26 60 L-50 60 Z", hi, stroke=hi, sw=7, join="round")
    out += path("M-50 -34 L-42 -26 C-32 -34 -16 -36 -4 -30 L12 -18 C26 -14 40 -8 48 2 C50 8 48 14 44 18 L38 20 L34 27 L30 20 L22 19 C16 22 14 28 18 33 L28 32 L31 25 L36 34 "
                "C38 42 32 50 22 50 C8 50 2 42 -8 40 C-18 42 -24 50 -26 60 L-50 60 Z", c)
    out += path("M-46 -16 C-36 -30 -14 -32 0 -24 L10 -14 C22 -10 34 -6 42 2 L30 6 C16 4 2 10 -4 22 C-8 32 -18 32 -26 24 C-34 14 -44 4 -50 6 L-50 -10 Z", mid)
    out += path("M44 4 C46 9 44 14 40 16 L22 15 C16 16 10 20 10 28 C12 38 20 44 28 44 C22 48 10 46 2 38 C-4 30 0 14 14 9 C24 6 34 8 44 4 Z", hi)
    out += path("M36 -1 L48 2 C49 6 48 9 45 10 C41 8 38 4 36 -1 Z", c) + path("M6 -10 C14 -12 21 -9 25 -3 C18 -1 10 -3 6 -10 Z", hi) + circle(17, -5.6, 2.4, c)
    out += path("M2 -14 C12 -16 22 -12 28 -5", "none", stroke=c, sw=2.6, cap="round")
    out += path("M-44 -28 C-46 -38 -40 -44 -34 -42 C-28 -40 -24 -34 -24 -28 C-30 -26 -38 -24 -44 -28 Z", c, stroke=hi, sw=2) + path("M-38 -30 C-38 -36 -34 -38 -30 -30 Z", mid)
    for x, y, r in ((-16, -24, 3), (-8, -20, 2.4), (-22, -14, 3), (-12, -10, 2.6), (-32, -6, 3), (-20, 0, 3), (-36, 6, 2.6), (-26, 12, 2.6), (-2, -14, 2)):
        out += ellipse(x, y, r, r * .7, c, rotate=-20)
    return out + path("M24 10 L6 6 M24 13 L4 14", "none", stroke=c, sw=1.2, cap="round") + path("M20 34 C24 30 30 34 28 40 C24 42 20 40 20 34 Z", "#c8505a")


def eagle_head(c="#12264c", white="#ffffff", grey="#a9b2bd", beak="#e0a63a", edge=None):
    """An eagle's head from the side, feathers streaming left, facing right."""
    d = ("M-50 -30 L-10 -28 C6 -34 24 -32 32 -20 L35 -10 C36 0 28 8 18 10 C8 14 2 20 0 30 L-12 20 L-16 32 L-28 16 L-34 24 L-40 6 L-30 6 L-50 -8 L-30 -10 Z")
    out = path(d, white, stroke=c, sw=5, join="round") + path(d, white)
    out += path("M-46 -28 L-12 -26 L-26 -18 Z M-44 -7 L-20 -8 L-28 2 Z M-36 9 L-14 4 L-26 14 Z M-15 27 L-4 10 L4 12 C0 17 -1 22 -1 26 L-11 16 Z", grey)
    out += path("M26 -24 C40 -28 54 -20 54 -4 C54 2 52 8 49 10 C48 3 44 -2 37 -3 L25 -4 C21 -12 21 -19 26 -24 Z", beak, stroke=c, sw=2.4, join="round")
    out += path("M27 -4 L41 -2 C42 3 38 6 33 6 C29 6 26 2 27 -4 Z", beak, stroke=c, sw=2, join="round") + path("M26 -5 C34 -7 40 -6 45 -2", "none", stroke=c, sw=1.8)
    out += path("M2 -18 C10 -22 20 -20 26 -14 L20 -9 C13 -8 6 -11 2 -18 Z", c) + path("M9 -17 C14 -18 19 -16 21 -13 C17 -10 12 -12 9 -17 Z", "#f2d23c") + circle(16, -14.4, 1.7, "#14100c")
    return out + circle(36, -17, 1.3, c)


def bear_face(c="#1d1a1c", hi="#ffffff", mouth="#c8303a"):
    """A bear's face from the front, growling."""
    half = circle(30, -32, 13, c) + circle(30, -32, 6.4, hi)
    half += path("M0 -42 C18 -42 32 -32 36 -16 C42 -4 40 10 34 18 L36 28 L27 26 L24 38 L15 34 C12 44 6 50 0 52 Z", c)
    half += path("M4 -34 C12 -34 20 -28 24 -20 L12 -16 C8 -20 5 -26 4 -34 Z M28 -14 C34 -6 34 6 29 13 C29 4 26 -4 20 -8 Z", hi)
    half += path("M6 -12 C12 -16 18 -14 22 -9 C17 -5 10 -6 6 -12 Z", "#f2b83c") + circle(14.6, -10, 2.2, c)
    half += path("M0 -4 C10 -4 20 2 22 12 C20 18 12 19 0 16 Z", hi)
    half += path("M0 19 C8 21 16 20 19 16 C20 28 14 40 0 43 Z", mouth) + path("M6 20 L10 32 L15 19 Z M5 42 L8 33 L12 38 Z", "#ffffff")
    return both(half) + path("M-10 -4 C-6 -8 6 -8 10 -4 C10 3 4 7 0 7 C-4 7 -10 3 -10 -4 Z", c) + path("M0 7 L0 17", "none", stroke=c, sw=2)


def tiger_face(c="#f59a23", dark="#1a1a1a", white="#ffffff", eye="#f7e04a"):
    """A tiger's face from the front."""
    half = path("M0 -42 C10 -44 20 -42 27 -37 C31 -47 44 -47 46 -37 C47 -29 44 -23 40 -19 C46 -8 47 4 43 13 L49 22 L39 23 C34 36 20 46 0 49 Z", c, stroke=dark, sw=2, join="round")
    half += path("M32 -36 C35 -41 41 -41 42 -36 C42 -31 40 -27 37 -25 Z", dark)
    half += path("M25 12 C34 8 42 12 41 18 C36 32 22 42 0 45 L0 34 C14 34 25 26 25 12 Z", white) + path("M6 -20 C12 -26 22 -25 27 -18 C21 -17 14 -14 9 -12 Z", white)
    half += path("M0 12 C8 6 20 8 24 17 C24 27 14 33 0 32 Z", white)
    half += path("M0 -40 L3.4 -40 L1.8 -22 L0 -20 Z M8 -41 C13 -36 13 -30 5 -23 C8 -30 8 -36 8 -41 Z M17 -39 C22 -34 22 -29 13 -26 C17 -31 18 -35 17 -39 Z", dark)
    half += path("M43 -12 L28 -9 L45 -4 Z M46 0 L30 2 L45 8 Z M42 14 L31 11 L38 22 Z M33 29 L27 21 L24 37 Z", dark)
    half += path("M7 -5 C13 -14 22 -13 28 -8 C22 -2 13 0 7 -5 Z", eye, stroke=dark, sw=2.4, join="round") + circle(18, -7, 2.8, dark)
    half += path("M0 22 C5 29 13 28 17 22", "none", stroke=dark, sw=2.2, cap="round") + circle(11, 18, 1, dark) + circle(15, 15, 1, dark) + circle(17, 20, 1, dark)
    seam = rect(-1.4, -21, 2.8, 28, c) + rect(-1.4, 24, 2.8, 7.6, white) + rect(-1.4, 34.4, 2.8, 10.4, white)
    return both(half) + seam + path("M-9 7 C-5 4 5 4 9 7 C8 13 3 16 0 17 C-3 16 -8 13 -9 7 Z", "#e88a8a", stroke=dark, sw=1.8) + path("M0 17 L0 23", "none", stroke=dark, sw=2)


def bulldog_face(c="#ffffff", shade="#b9c2cc", dark="#1b2a4a", collar=None):
    """A bulldog's face from the front: rose ears, heavy jowls, underbite."""
    half = path("M0 -38 C12 -40 22 -38 28 -32 C32 -40 44 -42 48 -36 C48 -28 44 -22 38 -20 C42 -10 42 0 40 6 C46 14 46 30 36 38 C28 44 12 46 0 46 Z", c, stroke=dark, sw=2.6, join="round")
    half += path("M32 -32 C36 -38 42 -38 45 -34 C43 -28 40 -24 36 -23 Z", shade) + path("M0 -34 C5 -32 6 -24 4 -16 L0 -14 Z M36 -8 C38 2 34 8 28 8 C32 4 34 -2 36 -8 Z", shade)
    half += path("M8 -12 C14 -18 24 -18 30 -11 C25 -5 14 -4 8 -12 Z", dark) + circle(19, -10.6, 3.6, "#ffffff") + circle(18, -10.4, 1.9, dark)
    half += path("M7 -19 C14 -25 26 -24 32 -17", "none", stroke=dark, sw=2.8, cap="round")
    half += path("M0 4 C10 2 24 6 32 16 C36 24 34 32 28 34 C22 33 18 28 15 25 C10 29 4 30 0 30 Z", c, stroke=dark, sw=2.2, join="round")
    half += path("M26 17 C30 22 30 28 27 31 C24 28 23 22 26 17 Z", shade) + path("M0 31 C6 31 12 29 15 26 L22 33 C16 40 8 41 0 41 Z", "#8a2f36", stroke=dark, sw=1.6)
    half += path("M10 36 L12.4 26.6 L16.4 34 Z", "#ffffff", stroke=dark, sw=1) + circle(16, 14, 1, dark) + circle(20, 17, 1, dark) + circle(15, 19, 1, dark)
    seam = rect(-1.6, -36, 3.2, 30, shade) + rect(-1.4, 42.2, 2.8, 2.6, c)
    return both(half) + seam + path("M-12 -2 C-8 -8 8 -8 12 -2 C12 5 5 9 0 9 C-5 9 -12 5 -12 -2 Z", dark) + path("M0 9 L0 30", "none", stroke=dark, sw=2.2)


def bulldog_standing(c="#b7bfc8", hi="#ffffff", dark="#142a4e"):
    """A bulldog on all fours, chest out, looking right; 92 wide and 96 tall."""
    body = ("M-44 -8 C-46 -14 -40 -14 -36 -10 C-24 -16 -12 -20 -4 -24 C-4 -36 4 -46 14 -48 L20 -48 C28 -52 40 -50 44 -42 C48 -36 48 -26 44 -20 C42 -14 36 -12 32 -10 "
            "C38 0 38 12 34 22 L36 38 L42 42 L42 48 L24 48 L22 26 C16 30 10 30 6 28 L8 40 L13 44 L13 48 L-6 48 L-7 26 C-14 26 -20 24 -24 20 C-28 28 -30 34 -29 40 L-24 44 "
            "L-24 48 L-42 48 L-42 40 C-44 30 -40 22 -38 14 C-42 8 -44 0 -44 -8 Z")
    out = path(body, c, stroke=dark, sw=3, join="round")
    out += path("M-24 20 C-20 24 -14 26 -7 26 L-8 36 C-14 40 -18 44 -16 48 L-24 48 L-24 44 L-29 40 C-30 34 -28 28 -24 20 Z", dark)
    out += path("M14 -10 C20 -4 24 6 22 18 C28 14 33 4 32 -8 C26 -6 18 -6 14 -10 Z M-34 12 C-32 4 -26 0 -20 0 C-28 6 -32 16 -36 28 Z M-4 28 L-3 40 L2 40 L0 28 Z", hi)
    out += path("M-4 -22 C-2 -8 4 0 -4 10 C-10 4 -12 -8 -4 -22 Z", dark, .25)
    # head, three quarters on: rose ears, heavy brow, pushed-in muzzle, hanging jowls
    out += path("M-2 -34 C-6 -42 0 -50 10 -50 C20 -54 34 -53 40 -47 C46 -42 47 -34 45 -28 C46 -20 42 -13 34 -11 C24 -8 10 -9 4 -16 C-2 -20 -4 -28 -2 -34 Z", c, stroke=dark, sw=2.8, join="round")
    out += path("M14 -36 C20 -42 36 -42 42 -36 C46 -28 44 -16 36 -13 C28 -11 16 -11 12 -17 C8 -24 9 -31 14 -36 Z", hi) + path("M20 -50 C24 -52 30 -52 33 -50 L30 -40 L24 -40 Z", hi)
    out += path("M8 -50 C2 -58 -8 -57 -11 -49 C-8 -46 -5 -40 1 -38 C2 -44 4 -47 8 -50 Z M36 -50 C40 -56 47 -54 48 -47 C46 -44 44 -42 42 -41 C41 -45 39 -48 36 -50 Z", c, stroke=dark, sw=2.2, join="round")
    out += path("M10 -38 C13 -42 19 -42 22 -38 C19 -35 13 -35 10 -38 Z M32 -39 C35 -42 40 -42 42 -38 C39 -35 35 -36 32 -39 Z", hi, stroke=dark, sw=1.6) + circle(17, -38.2, 1.9, dark) + circle(37, -38.6, 1.8, dark)
    out += path("M7 -43 L23 -40.6 M31 -41.4 L43 -44", "none", stroke=dark, sw=2.4, cap="round") + path("M22 -35 C25 -37.4 32 -37.4 34 -35 C34 -31 31 -29 28 -29 C25 -29 22 -31 22 -35 Z", dark)
    out += path("M28 -29 L28 -24 M28 -24 C22 -22 15 -20 12 -14 M28 -24 C34 -22 40 -20 43 -15 M16 -17 C22 -21 34 -21 40 -17", "none", stroke=dark, sw=1.8, cap="round") + path("M19 -18.6 L20.6 -23 L22.6 -19.4 Z M34 -19.4 L36 -23 L37.6 -18.6 Z", hi, stroke=dark, sw=.9)
    return out + path("M-38 43 L-38 48 M-32 43 L-32 48 M-1 43 L-1 48 M6 43 L6 48 M29 43 L29 48 M35 43 L35 48", "none", stroke=dark, sw=1.6)


def spartan(c="#18735c", eye="#ffffff"):
    """A crested Greek helmet from the side, facing right."""
    out = path("M-36 46 C-50 20 -50 -14 -28 -34 C-10 -50 18 -52 40 -42 L30 -24 C14 -32 -6 -30 -18 -18 C-32 -2 -30 20 -26 38 Z", c)
    out += "".join(path(f"M{x} {y} L{x + a} {y + b}", "none", stroke=c, sw=3.4) for x, y, a, b in
                   ((-27, 8, 8, 2), (-26, -2, 9, 5), (-22, -11, 8, 8), (-15, -18, 6, 9), (-6, -23, 4, 10), (4, -25, 2, 10), (14, -25, -1, 9)))
    out += path("M-14 34 C-20 12 -18 -8 0 -14 C20 -18 36 -6 40 12 L46 24 L32 20 L28 14 C24 14 18 14 15 10 C20 8 26 8 30 9 C28 4 18 2 10 8 C8 16 16 20 24 20 L27 24 L30 50 "
                "C20 46 12 40 8 30 Z", c)
    return out


def rooster(c="#73000a", dark="#1a1a1a", hi="#ffffff"):
    """A gamecock springing right, tail plumes arched behind."""
    out = "".join(path(d, col, stroke=dark, sw=1.6, join="round") for d, col in (
        ("M-10 6 C-22 -8 -30 -28 -18 -44 C-34 -40 -44 -18 -30 6 C-24 14 -14 14 -10 6 Z", c), ("M-12 8 C-30 0 -40 -14 -34 -34 C-48 -20 -48 4 -28 16 Z", dark),
        ("M-12 12 C-30 10 -44 0 -46 -14 C-54 6 -40 22 -18 22 Z", c), ("M-12 16 C-26 20 -40 16 -48 6 C-46 26 -28 32 -10 24 Z", dark)))
    out += path("M-16 8 C-6 -2 4 -6 10 -16 C10 -28 18 -36 28 -34 C34 -32 36 -28 36 -24 L46 -20 L36 -17 C36 -6 34 8 24 18 C14 28 -4 30 -16 22 C-22 18 -22 12 -16 8 Z", c, stroke=dark, sw=2,
                join="round")
    out += path("M14 -30 C10 -38 14 -44 18 -40 C18 -48 25 -48 26 -41 C30 -46 36 -42 33 -34 C28 -36 20 -36 14 -30 Z", "#d8262c", stroke=dark, sw=1.4, join="round")
    out += path("M33 -18 C38 -14 38 -6 33 -4 C29 -8 30 -14 33 -18 Z", "#d8262c", stroke=dark, sw=1.2) + path("M35 -26 L47 -20 L35 -17 Z", "#e8b83a", stroke=dark, sw=1.2)
    out += circle(28, -26, 2.6, hi) + circle(28.6, -26, 1.2, dark)
    out += path("M-12 10 C0 4 10 6 18 0 C16 12 4 20 -10 18 Z", dark) + path("M-6 13 C2 10 8 9 14 6 M-6 16 C0 15 6 14 11 11", "none", stroke=hi, sw=1.2)
    out += path("M12 -14 C16 -10 22 -10 28 -14 M10 -8 C16 -3 24 -3 31 -9", "none", stroke=dark, sw=1.4)
    return out + path("M8 26 L22 36 L36 32 M22 36 L34 42 M22 36 L28 46 M-4 28 L2 42 L16 46 M2 42 L6 52 M2 42 L-8 48", "none", stroke="#e8b83a", sw=3, cap="round", join="round")


def rattler(c="#ee8a2c", dark="#1c1a18", mouth="#1c8a50"):
    """A rattlesnake's raised head from the side, striking right."""
    d = ("M-44 48 C-48 24 -40 6 -30 -4 C-28 -24 -10 -38 10 -40 C24 -42 38 -38 46 -30 C47 -24 45 -20 41 -18 L30 -16 C18 -12 6 -8 0 0 C8 8 18 14 26 22 C32 28 32 36 26 38 "
         "C12 40 -4 32 -14 24 C-18 32 -14 42 -12 48 Z")
    out = path(d, c, stroke=dark, sw=2.6, join="round")
    out += path("M41 -18 L30 -16 C18 -12 6 -8 0 0 C8 8 18 14 26 22 L29 28 C20 26 6 18 -4 8 C-10 0 -6 -8 2 -12 C14 -18 28 -22 41 -18 Z", mouth, stroke=dark, sw=1.6, join="round")
    out += path("M27 -17 C28 -8 30 -2 34 4 C36 -4 36 -12 34 -18 Z M20 -14 C20 -7 22 -2 25 2 C27 -4 27 -10 26 -16 Z", "#ffffff", stroke=dark, sw=1.1)
    out += path("M4 10 C16 8 28 10 36 8 M36 8 L46 4 M36 8 L47 11", "none", stroke="#c8303a", sw=2, cap="round")
    out += path("M8 -28 C14 -33 22 -32 26 -27 C20 -23 13 -23 8 -28 Z", "#f7e04a", stroke=dark, sw=1.8) + ellipse(18, -27.6, 1.4, 3.6, dark) + circle(40, -29, 1.4, dark)
    out += path("M4 -32 C12 -40 22 -38 30 -31", "none", stroke=dark, sw=3, cap="round")
    dia = ((-22, -14), (-12, -24), (-28, 2), (-14, -4), (-36, 16), (-24, 16), (-38, 32), (-26, 32), (-2, -30))
    return out + "".join(path(f"M{x} {y - 5} L{x + 5} {y} L{x} {y + 5} L{x - 5} {y} Z", dark) for x, y in dia)


def tiger_eye(gold="#fdb827", purple="#4b2683"):
    """Fur and one eye of a tiger, cropped close; 100 wide, 60 tall."""
    d = "M-48 -26 C-34 -34 -10 -28 6 -30 C20 -32 32 -22 36 -8 C48 0 52 12 44 22 C30 30 10 28 -6 26 C-26 24 -44 12 -48 -4 Z"
    out = path(d, gold)
    out += path("M-48 -10 C-36 -4 -24 2 -14 2 C-26 8 -38 6 -46 0 Z M-36 -30 C-34 -20 -26 -12 -16 -8 C-22 -18 -24 -26 -24 -31 Z M-10 -30 C-10 -24 -6 -18 2 -14 C2 -22 0 -28 -2 -30 Z "
                "M12 -30 C12 -22 16 -16 24 -13 C24 -22 22 -28 20 -30 Z M-34 12 C-22 14 -12 18 -4 26 C-16 26 -28 22 -34 12 Z M34 24 C32 16 36 8 46 4 C49 10 47 18 42 23 Z", purple)
    out += path("M-22 -8 C-8 -18 18 -16 34 -2 C22 12 -4 14 -22 -8 Z", "#ffffff", stroke=purple, sw=3.4, join="round")
    return out + circle(8, -3, 8, gold, stroke=purple, sw=1.6) + circle(9, -3, 3.8, purple) + path("M-14 10 C2 18 20 16 32 8", "none", stroke="#ffffff", sw=3, cap="round")


MASCOTS = dict(paw=paw, gator=gator, ram=ram, panther_face=panther_face, cat_profile=cat_profile, eagle_head=eagle_head, bear_face=bear_face, tiger_face=tiger_face,
               bulldog_face=bulldog_face, bulldog_standing=bulldog_standing, spartan=spartan, rooster=rooster, rattler=rattler, tiger_eye=tiger_eye)
