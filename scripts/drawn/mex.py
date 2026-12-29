"""Pieces shared by Mexico's modules (mex_cup, mex_border, mex_eco, mex_new):
the tall thin serial dies, the QR square, the national seal, the ecological
leaf that the federal plate norm (NOM-001-SCT-2-2016, figure 33) puts on every
state's electric and hybrid plates, a football and the ribbons that several
states print. Government and tournament logos are plain lettering."""

import math
import random

import dies
from kit import SANS, circle, ellipse, g, path, poly, rect, star
from lettering import lab

INK, WHITE, MAROON = "#17181b", "#ffffff", "#8a1c2e"
AUTO = "TRANSPORTE PRIVADO AUTOMÓVIL"
BORDER = "TRANSPORTE PRIVADO FRONTERIZO AUTOMÓVIL"
LEAF_GREEN = "#1fa35a"


def pol(r, a, cx=0, cy=0):
    """The point r from (cx, cy) at a degrees, clockwise from the top."""
    t = math.radians(a - 90)
    return round(cx + r * math.cos(t), 2), round(cy + r * math.sin(t), 2)


def serial(k, chars, x0=20, x1=280, y=40, h=64, s=6.4, fill=INK, dash=.62, ratio=.77, **kw):
    """The number between two outer edges. The dashes take less room than the
    letters, as they do on the real dies."""
    units = sum(dash if c == "-" else 1 for c in chars)
    pitch = (x1 - x0) / (units - 1 + ratio)
    x, out = x0, ""
    for c in chars:
        if c == "-":
            w = pitch * dash
            out += rect(round(x + w * .06, 2), round(y + h / 2 - s * .55, 2), round(w * .66, 2), round(s * 1.1, 2),
                        kw.get("edge") or fill, rx=1.6)
            if kw.get("edge"):
                out += rect(round(x + w * .06 + 1, 2), round(y + h / 2 - s * .55 + 1, 2), round(w * .66 - 2, 2), round(s * 1.1 - 2, 2), fill, rx=1)
            x += w
        else:
            out += dies.run(c, round(x, 2), y, round(pitch * ratio, 2), h, s, 0, fill, **kw)
            x += pitch
    k.over(out)
    return k


def qr(x, y, s, ink=INK, paper=WHITE, seed=7, n=15):
    """A QR square: three finder marks and a stable scatter of modules (it encodes nothing)."""
    rnd = random.Random(seed)
    c = s / (n + 2)

    def finder(i, j):
        return (i < 5 or i > n - 6) and j < 5 or i < 5 and j > n - 6

    d = ""
    for j in range(n):
        for i in range(n):
            if not finder(i, j) and rnd.random() < .48:
                d += f"M{x + (i + 1) * c:.2f} {y + (j + 1) * c:.2f}h{c:.2f}v{c:.2f}h-{c:.2f}z"
    o = rect(x, y, s, s, paper, rx=.6) + path(d, ink)
    for i, j in ((0, 0), (n - 4, 0), (0, n - 4)):
        fx, fy = x + (i + 1) * c, y + (j + 1) * c
        o += rect(round(fx + c / 2, 2), round(fy + c / 2, 2), round(c * 3, 2), round(c * 3, 2), "none", stroke=ink, sw=round(c, 2))
        o += rect(round(fx + c * 1.5, 2), round(fy + c * 1.5, 2), round(c, 2), round(c, 2), ink)
    return o


def seal(cx, cy, r, ink=INK, paper=None):
    """The national seal, reduced to its rings and an eagle on a cactus."""
    o = circle(cx, cy, r, paper or "none", stroke=ink, sw=round(r * .09, 2))
    o += (f'<circle cx="{cx}" cy="{cy}" r="{r * .84:.2f}" fill="none" stroke="{ink}" stroke-width="{r * .16:.2f}" '
          f'stroke-dasharray="{r * .09:.2f} {r * .08:.2f}"/>')
    bird = ("M-30 -8C-26 -30 -8 -40 8 -36C14 -46 28 -44 30 -34L38 -30L29 -27C28 -16 22 -10 16 -6C26 2 24 16 14 22L18 30H-18L-8 20"
            "C-22 18 -32 6 -30 -8ZM-34 34C-20 44 20 44 34 34L30 44C16 54 -16 54 -30 44Z")
    return o + g(path(bird, ink), cx, cy, round(r / 72, 4))


def ecoleaf(cx, cy, h, c=LEAF_GREEN, sw=None):
    """The ecological emblem: an outlined leaf whose veins make an E."""
    s = h / 100
    o = path("M4 -50C-20 -34 -38 -12 -34 12C-31 30 -16 40 2 40C22 38 36 22 34 2C32 -18 18 -36 4 -50Z", "none", stroke=c, sw=sw or 5.4, join="round")
    o += path("M2 -18C-2 2 -4 26 -10 50M0 -10H18M-3 9H20M-6 26C2 25 10 24 16 21M-3 6L-19 -5", "none", stroke=c, sw=sw or 5.4, cap="round")
    return g(o, cx, cy, round(s * .93, 4))


def ball(cx, cy, r, ink=INK, paper=WHITE, edge=None):
    """A football: a pentagon, its five seams and the patches cut by the edge."""
    o = circle(cx, cy, r, paper, stroke=edge or ink, sw=round(r * .07, 2))
    o += poly([pol(r * .36, a, cx, cy) for a in range(0, 360, 72)], ink)
    seams = ""
    for a in range(0, 360, 72):
        x1, y1 = pol(r * .36, a, cx, cy)
        x2, y2 = pol(r * .7, a, cx, cy)
        seams += f"M{x1} {y1}L{x2} {y2}"
        o += poly([pol(r * .7, a, cx, cy), pol(r * .86, a - 20, cx, cy), pol(r * .98, a - 16, cx, cy), pol(r * .98, a + 16, cx, cy),
                   pol(r * .86, a + 20, cx, cy)], ink)
        xa, ya = pol(r * .86, a + 20, cx, cy)
        xb, yb = pol(r * .86, a + 52, cx, cy)
        seams += f"M{xa} {ya}L{xb} {yb}"
    return o + path(seams, "none", stroke=ink, sw=round(r * .07, 2))


def axolotl(shirt="#1f7a4a", skin="#f2a79a", gill="#d9566a", crown=True, shorts="#4a5a3a", word=None, ball_=True):
    """A cartoon axolotl footballer, in a box 60 wide and 84 tall from (0, 0)."""
    o = path("M20 58C10 62 6 72 0 74C8 80 20 76 25 68Z", skin)
    for sx in (1, -1):
        for a, l in ((-28, 21), (-6, 24), (16, 20)):
            x, y = 30 + sx * (13 + l * math.cos(math.radians(a))), 25 + l * math.sin(math.radians(a))
            o += path(f"M{30 + sx * 12} 25Q{30 + sx * 22} {(25 + y) / 2 - 3:.1f} {x:.1f} {y:.1f}", "none", stroke=gill, sw=4.6, cap="round")
            o += path(f"M{30 + sx * 14} 25Q{30 + sx * 22} {(25 + y) / 2 - 3:.1f} {x:.1f} {y:.1f}", "none", stroke="#f7c3b8", sw=1.3, cap="round")
    if crown:
        for i, a in enumerate((-62, -38, -14, 14, 38, 62)):
            o += g(path("M0 0C-6 -8 -4 -18 0 -22C4 -18 6 -8 0 0Z", ("#1f7a4a", "#2fa06a", "#6a4aa8")[i % 3]), 30, 15, rotate=a)
    o += ellipse(30, 25, 17, 13.5, skin)
    if crown:
        o += path("M15 17C22 10 38 10 45 17L43 20C36 15 24 15 17 20Z", "#d9a23a") + circle(30, 13.6, 2.2, "#c8402e")
    for x in (22, 38):
        o += circle(x, 23, 3.1, WHITE) + circle(x, 23.4, 1.9, INK) + circle(x - .6, 22.6, .6, WHITE)
    o += path("M21 29C25 36 35 36 39 29C33 31 27 31 21 29Z", "#8a2434")
    o += path("M20 40C14 44 11 50 12 55M40 40C46 43 49 48 48 53", "none", stroke=skin, sw=4.6, cap="round")
    o += path("M19 38C26 41 34 41 41 38L42 45L38 46V58H22V46L18 45Z", shirt)
    if word:
        o += lab(30, 52, word, 6, WHITE)
    o += path("M22 57H38L40 67H31L30 62L29 67H20Z", shorts)
    o += path("M24 67V77M36 66L42 73", "none", stroke=skin, sw=4.4, cap="round")
    o += path("M20 80C20 76 28 76 28 80ZM39 77C41 73 47 74 47 77Z", INK) + (ball(46, 81, 5.4) if ball_ else "")
    return o


def jaguar_face(c="#e08a2e", dk="#3a2212", lt="#f8e2bc"):
    """A cartoon jaguar's face, about 40 wide, centred."""
    o = "".join(circle(x, -13, 7, c, stroke=dk, sw=1.2) + circle(x, -12, 3.6, "#a8502a") for x in (-14, 14))
    o += path("M-20 -2C-20 -18 -10 -21 0 -21C10 -21 20 -18 20 -2C21 12 12 19 0 19C-12 19 -21 12 -20 -2Z", c, stroke=dk, sw=1.2)
    o += ellipse(-6, 10, 8, 6.6, lt) + ellipse(6, 10, 8, 6.6, lt)
    for x, y, r in ((-4, -17, 1.7), (4, -17, 1.7), (0, -13, 1.5), (-9, -14, 1.7), (9, -14, 1.7), (-17, 2, 1.6), (17, 2, 1.6), (-16, 7, 1.4), (16, 7, 1.4)):
        o += circle(x, y, r, dk)
    for x in (-8, 8):
        o += ellipse(x, -3.4, 4.6, 5.2, WHITE) + circle(x, -2.8, 2.9, "#3f7a4a") + circle(x, -2.8, 1.7, INK) + circle(x - 1, -4, .8, WHITE)
    o += path("M-4.6 3.4H4.6L0 8.4Z", "#b8344a") + path("M0 8.4V11.4M-6 12.6C-3 15.4 -1 14.2 0 11.4C1 14.2 3 15.4 6 12.6", "none", stroke=dk, sw=1.2, cap="round")
    return o


def confetti(x, y, w, h, colors, cell=9, seed=3):
    """The slanted-tile ribbon round San Luis Potosí's World Cup plates."""
    rnd = random.Random(seed)
    o = rect(x, y, w, h, colors[0])
    rows = max(1, round(h / cell))
    ch = h / rows
    d = {}
    for r in range(rows):
        i = -2
        while i * cell < w + cell:
            c = rnd.choice(colors)
            run = rnd.choice((1, 1, 2))
            slant = cell * (.8 if r % 2 else -.8)
            x0 = x + i * cell
            d.setdefault(c, []).append(f"M{x0:.1f} {y + r * ch:.1f}h{cell * run}l{slant:.1f} {ch:.1f}h-{cell * run}z")
            i += run
    for c, parts in d.items():
        if c != colors[0]:
            o += path("".join(parts), c)
    return o


def corner(k, letter="T", x=20, y=24, size=11, fill=INK, family=SANS, weight="700"):
    """The T (trasera, rear) or F (front) in the upper left corner."""
    k.add(lab(x, y, letter, size, fill, family=family, weight=weight))


def sct(cx, cy, r, c=INK):
    """The transport ministry's small outlined star."""
    return star(cx, cy, r, "none", inner=.62, stroke=c, sw=.7)


def auto(k, x, y, size, fill, body=AUTO, w=None, weight="700"):
    k.add(lab(x, y, body, size, fill, w, weight=weight))
