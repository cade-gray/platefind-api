"""Alaska's plates, drawn against the pictures on the Division of Motor Vehicles'
license plate page (dmv.alaska.gov, Dec 2026); references are in
reference-images/alaska/. Most share a wide slab-serif ALASKA across the top and
six tall dies; the "Last Frontier" designs add a small state flag beside the
name and a white range on blue."""

import math
import random

import dies
import insignia as ins
import medals
from clubs import fire_union, mono, ring
from fitted import fit
from kit import OLDSERIF, SANS, circle, drawn, ellipse, g, line, path, rect, star
from mt import MY, T, oval
from newengland import blob, clip, pen
from northwest import WHITE, clouds, flag, peaks, spires

NAVY, RED, BLUE, INK = "#1f2850", "#c8342c", "#2a5fa8", "#17171c"
SLAB = "'Clarendon','Superclarendon','Rockwell','Georgia',serif"
GOLD = "#f2c81c"


def ak(design):
    return drawn("Alaska", design)


def head(c=NAVY, w=160, x=150, y=33, size=28, family=SLAB, weight="700", **kw):
    return T("ALASKA", size, c, w, x=x, y=y, family=family, weight=weight, **kw)


def F(body, c=INK, w=None, x=150, size=13, y=141, family=SLAB, weight="700", **kw):
    return T(body, size, c, w, x=x, y=y, family=family, weight=weight, **kw)


def num(k, c=NAVY, x0=60, x1=292, y=46, h=70, s=7.4, chars=None, ratio=.74, **kw):
    return dies.fit(chars or dies.letters(k.slug, 3) + k.number(3), x0, x1, y, h, s, c, ratio, **kw)


def split(k, a, b, c=NAVY, xs=((14, 128), (180, 290)), y=46, h=70, s=7.4, ratio=.76, **kw):
    """Three dies on each side of a picture in the middle."""
    return "".join(dies.fit(t, *x, y, h, s, c, ratio, **kw) for t, x in zip((a, b), xs))


def dots(c="#3a3a40", low=True):
    return "".join(circle(x, y, 3, c) for x, y in ((62, 15), (240, 15), *(((62, 138), (240, 138)) if low else ())))


DIPPER = ((8, 24), (17, 30), (28, 35), (39, 40), (43, 52), (58, 50), (59, 37))


def dipper(s=1.0, r=3.4, c=GOLD, pole=(78, 10)):
    """The flag's eight stars: the Big Dipper and the North Star."""
    return "".join(star(x * s, y * s, r, c) for x, y in DIPPER) + star(pole[0] * s, pole[1] * s, r * 1.45, c)


def ak_flag(x, y, w=22, blue="#2458a4", rotate=8):
    """A small waving state flag."""
    b = path("M0 3C8 -2 14 6 24 1C30 -2 36 2 40 0L38 26C30 30 24 22 16 27C10 30 4 26 1 29Z", blue)
    return g(line(0, 1, 1, 36, "#5a6a8a", 1.6) + b + g(dipper(.36, 1.7), 3, 3), x, y, round(w / 40, 3), rotate=rotate)


RANGE = "M0 62L14 52L24 56L38 44L50 50L66 38L82 47L98 41L112 52L128 49L146 60L168 66L184 58L200 63L216 50L236 44L252 53L268 47L284 56L300 52V150H0Z"


def frontier(k, sky, snow=WHITE, trees=None, base=112, low=WHITE):
    """The white range with a hazy line of spruce below it."""
    k.face = k.lin(sky)
    out = path(RANGE, k.lin([(0, snow), (.55, snow), (1, low)]))
    if trees:
        out += rect(0, 70, 300, 60, k.lin([(0, trees, 0), (1, trees, .85)])) + spires(-4, 304, base + 18, 14, 34, low, 7, 5, 150)
    return out


# --------------------------------------------------------------- existing rows

def grizzly(c="#6e3f24", dk="#38190c", hi="#8f5c38"):
    """A brown bear standing upright, forepaws hanging. Box 0,0,60,112."""
    o = blob([(17, 30), (11, 44), (10, 62), (11, 80), (9, 96), (7, 107), (22, 109), (27, 96), (33, 96), (38, 109), (53, 107), (51, 96), (49, 80), (50, 62), (49, 44), (43, 30), (30, 24)], c)
    o += blob([(29, 40), (22, 56), (21, 76), (26, 92), (34, 92), (39, 76), (38, 56), (31, 40)], hi, opacity=.55)
    o += circle(19.6, 6.4, 3.4, c) + circle(40.4, 6.4, 3.4, c) + circle(19.6, 6.8, 1.6, dk) + circle(40.4, 6.8, 1.6, dk)
    o += blob([(30, 2), (19, 6), (17, 17), (22, 28), (30, 32), (38, 28), (43, 17), (41, 6)], c)
    o += oval(30, 20, 5, 7, "#a87a50") + oval(30, 16.6, 2.8, 2, dk) + path("M30 18V21.6M26.8 24Q30 22 33.2 24", "none", stroke=dk, sw=1)
    o += circle(24.4, 12, 1.1, "#150c08") + circle(35.6, 12, 1.1, "#150c08")
    for sgn, x in ((1, 0), (-1, 60)):
        o += g(blob([(16, 34), (9, 46), (7, 58), (12, 68), (20, 72), (24, 66), (20, 58), (21, 46), (22, 36)], c, stroke=dk, sw=1) + path("M13 69l-1 5M16.4 71.4l-.4 5M20 71.4l.8 5", "none", stroke="#1a100a", sw=1.3, cap="round"), x, 0, sgn, 1)
    r = random.Random(4)
    o += path("".join(f"M{(x := r.uniform(13, 46)):.1f} {(y := r.uniform(74, 104)):.1f}l{r.uniform(-1.4, 1.4):.1f} {r.uniform(3, 6):.1f}" for _ in range(46)), "none", stroke=dk, sw=.8, opacity=.7)
    return o


@ak("Grizzly bear standard option")
def standard_grizzly(k):
    k.face = k.lin([(0, "#8fbfe0"), (.34, "#c8dcea"), (.6, "#f4d69a"), (.84, "#f4e6cc"), (1, "#f4f2f0")])
    k.add(ellipse(170, 74, 90, 34, "#f6c86a", .55), path("M0 98L12 90L24 96L38 88L52 98L70 104L96 112L120 108L150 116L186 110L214 104L236 98L254 90L268 96L284 88L300 94V150H0Z", "#f6f7fb"), path("M12 90L20 100L10 108M38 88L46 102L36 110M254 90L262 104M284 88L278 104L290 112", "none", stroke="#c4d0e0", sw=1.4), head("#2c3f7a", 132, y=32, size=26))
    k.add(ellipse(154, 141, 34, 4, "#c8a078", .6))
    k.over(split(k, "KTN", "482", "#a8322c", ((11, 128), (182, 292)), 45, 71, 7.2), g(grizzly(), 128, 42, .9))


def fireweed(x, base, h, c="#d4489a", stem="#5a6a4a", seed=1, lean=0):
    """A tall spike of pink florets over narrow leaves."""
    r = random.Random(seed)
    o = path(f"M{x} {base}Q{x + lean * .3:.1f} {base - h * .5:.1f} {x + lean} {base - h}", "none", stroke=stem, sw=1.1)
    for i in range(5):
        y = base - h * (.05 + i * .07)
        o += path(f"M{x} {y:.1f}q{-7} {-2} {-10} {-7}q7 1 10 7q4 -6 10 -7q-3 6 -10 7", stem)
    n = int(h / 3.4)
    for i in range(n):
        t = i / n
        y, q = base - h * (.36 + .64 * t), (1 - t) * 6 + .6
        cx = x + lean * (.36 + .64 * t)
        for sgn in (-1, 1):
            o += circle(round(cx + sgn * q * r.uniform(.5, 1), 1), round(y + r.uniform(-1, 1), 1), round(1.7 * (1 - t) + .7, 1), c if r.random() < .7 else "#e87ab8")
    return o


@ak("Artistic License standard option")
def arts(k):
    k.face = k.lin([(0, "#b49ad8"), (.4, "#dcb8dc"), (.7, "#e8a8b8")])
    k.add(clouds(((40, 40, 34), (250, 46, 40), (150, 36, 30)), "#e4cbe8", .6))
    k.add(peaks(20, 290, 104, 40, 9, 12, "#e8a58c", "#fbd9b4", "#b888b0"), path("M0 108Q60 92 120 104T220 100T300 104V150H0Z", "#6a7a8a", .8), path("M0 122Q80 108 160 118T300 114V150H0Z", "#41606a"))
    for i, (x, b, h) in enumerate(((14, 136, 40), (30, 142, 34), (62, 134, 34), (84, 140, 40), (108, 144, 60), (128, 140, 34), (168, 142, 38), (186, 144, 66), (206, 142, 46), (232, 144, 58), (252, 142, 36), (272, 144, 50), (288, 140, 42))):
        k.add(fireweed(x, b, h, seed=i, lean=(-1) ** i * 2))
    k.add(rect(0, 128, 300, 22, "#3c5a5c", opacity=.75), head(INK, 138, y=35, size=28, family=OLDSERIF, weight="500"))
    mark = path("M2 20V12L1 9L4 7L5 3L7 7L18 8L20 11V20H18V13L8 13V20H6V13H4V20Z", WHITE) + g(path("M0 20C2 14 8 14 11 16L16 20Z", WHITE), 21, 0)
    k.over(dies.fit("482 6FW", 31, 270, 42, 72, 7.2, INK, .74), g(mark, 139, 115.6, .8), F("ALASKA STATE COUNCIL ON THE ARTS", WHITE, 148, size=8.4, y=143.4, family=MY))


@ak("University")
def uas(k):
    k.face = "#7a1c6c"
    k.add(rect(0, 0, 300, 50, "#3ab4b8"), path("M0 30L16 40L30 26L46 38L62 28L80 44L300 44V50H0Z", "#2a8e9c", .5))
    k.add(path("M0 24L18 34L40 22L58 36L84 30L104 42L130 36L156 44L184 34L206 42L226 28L246 38L268 24L284 32L300 22V150H0Z", "#7e1f70"))
    deep, lt = "#3a2470", "#8a5ab8"
    fl = path("M34 14C46 24 62 24 78 32C104 46 122 70 150 84C172 74 188 60 214 60C240 58 254 72 282 68C272 92 246 104 218 104C194 104 178 108 168 122L148 134C140 114 122 104 96 98C62 90 36 56 34 14Z", deep)
    fl += path("M46 32C52 58 70 78 96 86C82 68 64 60 46 32ZM100 60C112 74 124 84 142 94C132 98 116 94 104 84C98 78 96 68 100 60ZM190 80C206 70 226 72 246 78C234 88 210 94 190 80Z", "none", stroke=lt, sw=1.6, join="round")
    fl += "".join(oval(x, y, a, b, "none", stroke=lt, sw=1.5, rotate=r) + oval(x, y, a * .45, b * .4, lt, rotate=r) for x, y, a, b, r in ((82, 58, 9, 5, 40), (216, 81, 10, 4.4, 4), (154, 106, 6, 8, 14), (120, 82, 6, 3.6, 36)))
    k.add(fl)
    waves = "".join(path(f"M{x} 126C{x + 8} 112 {x + 24} 112 {x + 26} 122C{x + 22} 118 {x + 16} 120 {x + 18} 126C{x + 24} 132 {x + 34} 130 {x + 40} 126V150H{x}Z", "#2a9cc4") + path(f"M{x + 2} 130C{x + 12} 120 {x + 22} 122 {x + 24} 130", "none", stroke="#8fdce6", sw=1.4) for x in range(-20, 320, 36))
    k.add(waves, rect(0, 132, 300, 18, "#1c6a9c"), path("M0 140Q30 132 60 140T120 140T180 140T240 140T300 140", "none", stroke="#46b8d0", sw=2), head("#2c2350", 138, y=34, size=28, family=OLDSERIF, weight="500"))
    tail = path("M10 14C9 8 4 6 0 1C5 0 9 2 11 5C13 2 17 0 22 1C18 6 13 8 12 14Z", "none", stroke=WHITE, sw=1)
    k.over(dies.fit("KTS482", 50, 252, 42, 70, 7.4, WHITE, .74), g(tail, 139, 117), F("UNIVERSITY of ALASKA SOUTHEAST", WHITE, 120, size=8, y=139.6, family=MY))


# ------------------------------------------------------- the state's own designs

@ak("Mountain")
def mountain(k):
    k.add(frontier(k, [(0, "#dfe8f4"), (.12, "#9fbede"), (.32, "#4a86c0"), (.5, "#3f78b4")], "#eef0f4", "#4a80b4", 98, "#e9ebf0"))
    k.add(head(NAVY, 132, x=144, y=30, size=24), ak_flag(212, 9, 22), F("The Last Frontier", "#4a5f8c", 62, x=174, size=7, y=38.5, weight="600"))
    k.over(num(k, NAVY, 34, 274, 46, 70, 7.6))


CARIBOU = (0, 0, 60, 62)


def caribou(c=INK):
    """A bull caribou in profile, facing left."""
    o = blob([(14, 26), (10, 28), (3, 34), (4, 37), (12, 36), (17, 42), (22, 46), (34, 46), (48, 45), (54, 40), (54, 32), (48, 28), (34, 29), (24, 28)], c)
    o += path("M20 44L18 61H21L25 46ZM27 45L27 61H30L31 46ZM45 44L44 52L46 61H49L48 52L51 42ZM51 42L52 52L55 61H57L55 50L55 38Z", c)
    return o + path("M15 27C16 16 26 12 22 2M18 18L10 14L6 8M22 11L15 6M14 25L6 22L2 25M22 3L28 1M17 26C22 22 30 20 30 9M28 16L34 13", "none", stroke=c, sw=1.9, cap="round", join="round")


@ak("Caribou")
def caribou_plate(k):
    k.face = "#eef1f6"
    k.add(rect(26, 20, 250, 120, k.lin([(0, "#4a96d4"), (1, "#8fc4e8")])))
    for x, y, r in ((52, 36, 9), (80, 55, 9), (110, 74, 9), (118, 99, 9), (124, 126, 8), (178, 100, 11), (246, 54, 10)):
        k.add(star(x, y, r, GOLD), star(x, y, r, "none", stroke="#b8920c", sw=.5))
    k.add(path("M0 120L40 118L90 122L130 112L160 104L186 112L210 106L240 116L262 110L300 112V150H0Z", "#f4f6fa"), path("M0 128C60 122 110 138 160 137C210 137 250 134 300 128V150H0Z", "#101116"), spires(0, 92, 132, 12, 32, "#101116", 6, 9), head(NAVY, 132, x=144, y=28, size=24), ak_flag(212, 7, 22), F("The Last Frontier", "#4a5f8c", 62, x=174, size=6.6, y=36, weight="600"))
    k.over(num(k, NAVY, 42, 262, 42, 72, 7.6), g(caribou(), 204, 114, .38))


@ak("In God We Trust")
def in_god(k):
    k.face = "#262f68"
    k.add(g(ins.wave(-8, 0, 330, 70, .16, 2.4, .9, "#b8343c", "#e4dee4", "#141a3c", .46), 0, 120, 1, rotate=1), rect(0, 100, 300, 50, k.lin([(0, "#262f68", .5), (.45, "#262f68", 0), (1, "#0c1030", .5)])), head("#e0343c", 156, y=34, size=27), dots("#c9cede"))
    k.over("".join(T(b, s, WHITE, w, x=34, y=y, family=OLDSERIF, style="italic") for b, s, w, y in (("IN", 15, 17, 58), ("GOD", 15, 36, 74), ("WE", 15, 26, 90), ("TRUST", 15, 50, 108))), num(k, WHITE, 67, 288, 44, 72, 7.8))


@ak("Honoring Fallen Police Officers")
def fallen(k):
    k.face = "#08080a"
    r = random.Random(8)
    gy = "#77777c"
    k.add("".join(star(48 + c * 11.4 + (5.7 if q % 2 else 0), 16 + q * 9.4, 3.5, gy) for q in range(8) for c in range(6 - q % 2)))
    for i, y in enumerate((14, 30, 46, 62, 78, 94, 116, 130, 140)):
        x0 = 116 if y < 90 else 42
        c = "#3d56c0" if y == 94 else gy
        k.add(rect(x0, y, 262 - x0, 9, c, opacity=.95))
    k.add(path("".join(f"M{r.uniform(40, 262):.0f} {r.uniform(12, 148):.0f}l{r.uniform(3, 15):.1f} {r.uniform(-1.4, 1.4):.1f}" for _ in range(240)), "none", stroke="#08080a", sw=1.3))
    k.add(rect(76, 9, 152, 28, "#08080a", opacity=.55), T("ALASKA", 27, WHITE, 136, y=34, family=OLDSERIF, weight="500"))
    k.over(num(k, WHITE, 50, 254, 40, 70, 7.8), F("HONORING FALLEN OFFICERS", WHITE, 142, size=10.6, y=135, family="'DIN Condensed','Arial Narrow','Helvetica Neue',Arial,sans-serif", stroke="#08080a", sw=2.6))


def angler_kid():
    """A child in yellow rain gear fishing from two alphabet blocks. Box 0,0,56,100."""
    y, d = "#f2c62a", "#7a5a10"
    o = "".join(rect(x, 72, 20, 26, "#f4ecc8", stroke="#6a5a20", sw=1) + rect(x + 3, 76, 14, 18, "none", stroke="#c89a1c", sw=1.4) + T(c, 15, "#3a5aa8", x=x + 10, y=90, family=SLAB) for x, c in ((6, "A"), (26, "K")))
    o += blob([(15, 38), (9, 52), (8, 66), (20, 72), (34, 70), (34, 56), (30, 40), (22, 36)], y, stroke=d, sw=1) + blob([(20, 62), (34, 60), (44, 64), (44, 70), (36, 72), (20, 73)], "#3f6ab0", stroke="#1c3468", sw=1) + path("M42 64h7v13h-9v-5z", y, stroke=d, sw=1)
    o += circle(23, 27, 9, "#f4cba4", stroke="#8a5a3a", sw=.8) + circle(27.5, 27, 1.2, INK) + path("M25 31.6q3 1.6 5 -.4", "none", stroke="#8a3a2a", sw=1)
    o += blob([(2, 28), (10, 21), (13, 12), (22, 8), (31, 12), (34, 20), (41, 23), (30, 24), (16, 25)], y, stroke=d, sw=1)
    o += path("M17 46C22 54 30 54 35 48", "none", stroke=y, sw=5.4, cap="round") + circle(36, 47, 2.6, "#f4cba4") + path("M33 52L50 4", "none", stroke="#6a4a2a", sw=1.4) + line(50, 4, 53, 58, "#5a6a7a", .6)
    return o + g(path("M0 0C3 -4 9 -4 12 0L16 -3V3L12 0C9 4 3 4 0 0Z", "#4a90a8", stroke="#1c4a5a", sw=.6), 53, 58, .8, rotate=90)


@ak("Alaska Children's Trust")
def childrens(k):
    k.face = k.lin([(0, "#f0c828"), (.16, "#f6e27a"), (.3, "#f6f6f2"), (.62, "#eef2f4"), (.8, "#5fa0b8"), (1, "#1c5a78")])
    k.add(head("#1c5262", 134, y=31, size=25, family="'Arial Black','Helvetica Neue',Arial,sans-serif", weight="900"), F("Help Keep Alaska's Children Safe and Healthy", "#1c5262", 264, size=11, y=47.6, family="'Optima','Gill Sans','Helvetica Neue',Arial,sans-serif", style="italic"))
    k.over(split(k, "482", "KTN", "#2a3560", ((22, 124), (182, 288)), 55, 67, 6.6), g(angler_kid(), 126, 55, .76), F("Support the Alaska Children's Trust", WHITE, 156, size=9, y=141, family="'Optima','Gill Sans','Helvetica Neue',Arial,sans-serif", style="italic"))


# --------------------------------------------------------------------- causes

@ak("Blood Bank of Alaska")
def blood(k):
    c = "#d8242c"
    k.face = k.lin([(0, WHITE), (.18, "#fbdcdc"), (.5, "#f08a8a")])
    k.add(path(RANGE, WHITE), head("#2f2fc4", 158, y=31, size=27))
    knot = circle(0, 0, 26, c) + circle(-7, 4, 8, "none", stroke=WHITE, sw=3.4) + circle(7, 4, 8, "none", stroke=WHITE, sw=3.4) + path("M-13 19C-6 12 -10 -4 -9 -8C-8 -20 8 -20 9 -8C10 -4 6 12 13 19", "none", stroke=WHITE, sw=3.4, cap="round")
    k.over(num(k, INK, 58, 290, 43, 71, 7.8), g(knot, 30, 80), F("Blood Bank of Alaska", c, 140, size=14, y=130, weight="600"), F("Helping Alaska patients in need", c, 128, size=8, y=143, weight="500"))


def ribbon(x, y, h, c, dk):
    return g(path("M22 2C8 2 6 22 14 38L36 92L48 84L28 38C24 26 22 16 24 14C27 14 27 26 22 40L2 86L15 93L34 42C42 20 38 2 22 2Z", c, stroke=dk, sw=1.2, join="round") + path("M14 38C18 30 22 40 28 38L22 52Z", dk, .45), x, y, round(h / 95, 3))


@ak("Breast Cancer Awareness")
def breast(k):
    k.face = WHITE
    k.add(rect(0, 30, 300, 60, k.lin([(0, "#ee7aa8"), (1, "#f8c4d8")])), path(RANGE, WHITE), head(INK, 130, x=142, y=29, size=24), ak_flag(209, 7, 24), F("The Last Frontier", INK, 60, x=172, size=6.6, y=37, weight="600"))
    k.over(num(k, INK, 60, 294, 46, 70, 7.8), ribbon(5, 48, 96, "#f4a0ac", "#d8788c"), F("Mammograms Save Lives", INK, 146, size=11.6, y=139, style="italic"))


@ak("Choose Life")
def choose(k):
    y, sk = "#eed024", "#f0d890"
    k.face = y
    a = circle(0, 0, 16, sk, stroke=INK, sw=1.2) + "".join(circle(round(16 * math.cos(math.radians(t)), 1), round(-15 * math.sin(math.radians(t)) - 1, 1), 4.6, "none", stroke=INK, sw=1.5) for t in range(-10, 200, 21))
    a += circle(-5.4, -1, 1.8, INK) + circle(5.4, -1, 1.8, INK) + path("M-6 6Q0 11 6 6M0 1v3", "none", stroke=INK, sw=1.2)
    b = "".join(path(f"M{x} -12C{x * 1.5} -4 {x * 1.4} 8 {x * 1.5} 15", "none", stroke=INK, sw=3.4, cap="round") for x in (-12, -9, 9, 12)) + circle(0, 0, 14, sk, stroke=INK, sw=1.2) + path("M-13 -4C-8 -16 8 -16 13 -4C6 -9 -6 -9 -13 -4Z", INK)
    b += circle(-5, 1, 1.7, INK) + circle(5, 1, 1.7, INK) + path("M-5 6Q0 11 5 6", "none", stroke=INK, sw=1.2) + g(path("M0 0L-9 -5V5ZM0 0L9 -5V5Z", "#d8342c") + circle(0, 0, 2, "#a81c1c"), 6, -14, rotate=14)
    k.add(head(NAVY, 148, y=33, size=27), dots())
    k.over(num(k, NAVY, 64, 290, 44, 72, 7.6), g(a, 30, 62), g(b, 38, 99), F("Choose Life", "#c8342c", 132, size=24, y=140, family="'Comic Sans MS','Chalkboard SE','Marker Felt',cursive"))


def rifle_eagle(c, dk, band):
    """A plain spread eagle over two crossed rifles."""
    rif = "".join(g(path("M-26 -1.4H8L12 -2.6L26 1V5L13 3L9 2H-26Z", band), 0, 8, rotate=a) for a in (26,)) + g(g(path("M-26 -1.4H8L12 -2.6L26 1V5L13 3L9 2H-26Z", band), 0, 0, rotate=26), 0, 8, -1, 1)
    return rif + g(ins.eagle_up(c, dk, "#ffffff", shield=False), 0, -2, .36)


@ak("National Rifle Association")
def rifle(k):
    k.face = k.lin([(0, "#5c5c60"), (.12, "#a4a4a8"), (.42, "#e4e4e6"), (.62, "#dcdcde"), (.86, "#8c8c90"), (1, "#4c4c50")])
    big = ring("NATIONAL RIFLE ASSOCIATION", "", 62, 44, "none", "none", "#9a9aa0", size=11, spans=(210, None), sw=1.4) + g(mono(rifle_eagle("#222222", "#222222", "#222222"), "#a4a4aa", "#d0d0d4"), 0, 4, 1.5)
    k.add(g(big, 226, 76, opacity=.75), head(NAVY, 156, y=31, size=26))
    s = circle(0, 0, 33, "#c8242c") + circle(0, 0, 31.6, "none", stroke=WHITE, sw=.8) + ins.arc_text("NATIONAL RIFLE ASSOCIATION", 25.4, 0, 6.2, WHITE, span=250, family=SANS) + circle(0, 0, 22.6, "#e03038", stroke=WHITE, sw=.8) + ins.arc_text("OF AMERICA", 25.4, 180, 6, WHITE, span=60, family=SANS, inside=True) + g(rifle_eagle("#1c1a1c", "#e8b8b8", "#1c1a1c"), 0, 1, .84)
    k.over(g(s, 38, 68), num(k, NAVY, 82, 288, 46, 70, 7.4), F("NATIONAL RIFLE ASSOCIATION", NAVY, 168, size=11.4, y=137, family=OLDSERIF))


@ak("Pro-Family, Pro-Choice")
def pro_family(k):
    k.face = k.lin([(0, "#8fc0d0"), (.5, "#a8d0da"), (1, "#a4c8d8")])
    k.add(path("M0 60C60 40 100 56 160 40C210 30 250 40 300 24V60C240 60 200 74 140 72C90 74 40 84 0 80Z", "#d8ecf0", .7), path("M0 92C50 84 120 98 180 86C230 78 270 88 300 76V108C250 116 180 108 120 120C70 128 30 118 0 124Z", "#cfe6ec", .7), path("M10 128L60 104L90 118L140 96L170 112L230 88L300 112", "none", stroke="#e6f4f6", sw=2, opacity=.7), head(NAVY, 160, x=152, y=33, size=27))
    c = "#2a357c"
    who = lambda s, x, y, r=0: g(circle(0, -23, 5.6, c) + path("M-2 -15C-8 -17 -13 -22 -16 -30L-12 -31C-9 -25 -5 -21 0 -19C5 -21 9 -25 12 -31L16 -30C13 -22 8 -17 3 -15C6 -4 5 4 8 14L12 30L7 31L0 12L-7 31L-12 30L-7 12C-5 4 -6 -4 -2 -15Z", c), x, y, s, rotate=r)
    k.over(num(k, NAVY, 64, 290, 45, 72, 7.6), who(.7, 20, 64, -8) + who(1, 15, 96, -6) + who(1.04, 42, 90, 8), F("PRO-FAMILY PRO-CHOICE", "#d8303c", 164, size=16, y=139, family="'Chalkboard SE','Comic Sans MS',cursive"))


@ak("Support Our Troops")
def troops(k):
    r, b = "#c02a34", "#26306c"
    k.face = "#dcd9dc"
    k.add(path("M150 0H300V34C270 40 240 34 210 24C190 16 170 10 150 6Z", b), path("M0 2C80 4 130 6 178 20C220 34 260 40 300 34V24C262 28 226 18 190 6L176 0H0Z", r), path("M0 10C80 10 130 14 178 26C220 40 262 46 300 40V44C258 50 214 44 172 30C126 18 70 14 0 16Z", WHITE), path("M0 16C70 14 126 18 172 30C214 44 258 50 300 44V49C256 55 212 48 168 35C122 22 70 19 0 20Z", r))
    k.add("".join(star(x, y, s, WHITE, stroke="#8a8a96", sw=.5) for x, y, s in ((146, 27, 4.6), (166, 34, 5), (188, 38, 5), (206, 36, 5.6), (228, 34, 6.2), (256, 24, 7.6), (286, 18, 6.6))), head(r, 136, y=25, size=26, family="'Arial Black','Helvetica Neue',Arial,sans-serif", weight="900", stroke=INK, sw=1.6))
    pic = flag(0, 0, 78, 66, r, WHITE, b, canton=.5) + path("M24 66V52C24 44 28 40 34 38C30 34 30 28 32 25H27C26 15 32 8 41 8C50 8 55 15 54 25L50 26C50 32 49 36 46 38C54 40 58 46 58 54V66Z", "#141a3c") + path("M56 66C56 60 59 57 62 56C57 54 56 44 62 42C70 40 74 48 70 55C75 57 78 61 78 66Z", "#141a3c") + path("M24 66V20L21 14L24 6L26 14V66Z", "#141a3c")
    k.over(g(clip(k, pic, "M0 0H78V66H0Z"), 14, 46), T("SupportOurTroops.org", 6, b, 58, x=44, y=119), num(k, INK, 112, 293, 42, 70, 7.2, chars=k.number(5)), F("Support Our Troops!", r, 168, size=19, y=137, family="'Arial Black','Helvetica Neue',Arial,sans-serif", weight="900", stroke=INK, sw=1))


@ak("Disabled Veteran")
def disabled_vet(k):
    r, b = "#d02a30", "#2a45a8"
    k.face = "#eceaec"
    k.add(rect(0, 0, 300, 33, r), rect(0, 113, 300, 37, b), T("ALASKA", 27, WHITE, 132, y=29, family=SANS, weight="800"))
    us = flag(0, 0, 32, 22, "#c8303a", WHITE, "#2a3a7c", bars=9)
    st = rect(0, 0, 32, 22, "#1c2a6c") + g(dipper(.34, 1.8), 2, 1)
    x = line(140, 146, 172, 106, "#c8a85a", 1.6) + line(160, 146, 128, 106, "#c8a85a", 1.6)
    k.over(split(k, "DBK", "783", INK, ((10, 124), (178, 290)), 40, 69, 7.2), x, g(us, 112, 128, rotate=-42), g(st, 164, 106, rotate=42), T("DISABLED", 12, WHITE, 64, x=52, y=130, weight="600"), T("VETERAN", 12, WHITE, 62, x=249, y=130, weight="600"))


# ------------------------------------------------------------------- colleges

@ak("University of Alaska Anchorage")
def uaa(k):
    dk, gd = "#16202c", "#f4b81c"
    k.face = k.lin([(0, "#f6ecd2"), (.5, "#f8e2a0"), (.85, "#f2b42c")])
    k.add(rect(0, 0, 300, 31, dk), rect(0, 131, 300, 19, dk), T("ALASKA", 25, "#e8d28a", 104, y=28, family=OLDSERIF, weight="600"))
    # a generic wolf's head before a gold disc
    wolf = circle(26, 17, 17, gd) + path("M58 26L55 21L40 15L33 13L29 1L22 11L12 5L15 13L2 13L11 20L0 25L12 27L4 35L18 32L16 40L30 35L40 39L51 34L42 32L38 28L50 29L57 29Z", dk, join="round")
    wolf += path("M36 19L42 20L38 22Z", gd) + path("M14 17L30 20L20 22ZM12 24L28 25L18 28ZM20 32L31 29L36 33L29 33Z", "#e8e4d4") + path("M41 29.4L43 32L45 29.4L47 32L49 29.6", "none", stroke=WHITE, sw=1.3)
    k.over(split(k, "UAA", "729", dk, ((13, 122), (186, 284)), 41, 70, 7.6), g(wolf, 125, 56, .98), rect(32, 114, 38, 14, dk) + T("UAA", 12.6, WHITE, 32, x=51, y=125.6, family=SLAB, weight="900"), T("UNIVERSITY of ALASKA ANCHORAGE", 12, dk, 188, x=177, y=125.4, family=OLDSERIF))


@ak("University of Alaska Fairbanks")
def uaf(k):
    b = "#1a63ac"
    k.face = k.lin([(0, "#f6f6f8"), (.4, "#fdf4d4"), (.75, "#fbd45c"), (1, "#f8cc48")])
    k.add(rect(0, 0, 300, 31, b), rect(0, 134, 300, 16, b), T("ALASKA", 26, WHITE, 116, y=27, family="'Optima','Gill Sans','Helvetica Neue',Arial,sans-serif", weight="600"))
    bear = pen([(41, 8), (32, 1), (20, 2), (10, 9), (3, 22), (0, 27)], b, 1.8) + pen([(3, 18), (0, 26), (6, 34), (4, 46), (2, 58), (0, 66), (3, 71), (10, 71), (11, 62), (14, 50), (19, 42), (22, 32), (27, 28)], b, 1.8) + pen([(8, 21), (12, 24), (18, 24), (22, 19)], b, 1.6) + path("M6 14L5 9L10 10M20 12L25 10L23 16", "none", stroke=b, sw=1.6) + circle(9, 20, 1.2, b) + circle(17, 20, 1.2, b) + ellipse(13, 28, 2.6, 1.8, b)
    k.over(split(k, "UAF", "236", b, ((13, 126), (178, 288)), 36, 74, 7.6), g(bear, 134, 34, 1.02), T("UAF", 15, b, 34, x=78, y=127, family="'Arial Black','Helvetica Neue',Arial,sans-serif", weight="900"), T("UNIVERSITY OF ALASKA FAIRBANKS", 8.4, b, 140, x=170, y=125, weight="500"))


@ak("Prince William Sound Community College")
def pws(k):
    b, y = "#2350b4", "#f2ec2c"
    k.face = b
    s = circle(0, 0, 21, "none", stroke=y, sw=1.2) + ins.arc_text("THE SEAL OF THE STATE OF ALASKA", 16, 0, 4.6, y, span=310, family=SANS) + circle(0, 0, 13.6, "none", stroke=y, sw=.8)
    s += path("M-12 2L-7 -4L-3 0L2 -7L7 -1L12 3M-13 4H13M-11 8H11M-8 11H8", "none", stroke=y, sw=1) + "".join(line(0, -5, round(12 * math.cos(math.radians(a)), 1), round(-5 - 8 * math.sin(math.radians(a)), 1), y, .6) for a in range(20, 170, 22))
    k.add(head(y, 158, y=34, size=28, weight="900"))
    k.over(split(k, "PWS", "100", y, ((14, 126), (184, 288)), 45, 72, 7.8), g(s, 153, 82, 1.06), T("Prince William Sound", 11, y, 142, y=132, family=SLAB, weight="800"), T("Community College", 11, y, 120, y=143, family=SLAB, weight="800"))


# ------------------------------------------------------------------- military

SILVER = "#e9e8ec"


def veteran(design, art, chars=None, x=(64, 290), foot="VETERAN", face=SILVER, over=None):
    """Red ALASKA and VETERAN over silver, a red emblem at the left."""
    @ak(design)
    def fn(k):
        k.face = face
        k.add(head(RED, 160, y=33, size=28), art, dots("#6a6a72"))
        k.over(num(k, NAVY, *x, 44, 72, 7.6, chars=chars) if over is None else over(k), F(foot, RED, 158, size=24 if foot == "VETERAN" else 14, y=143 if foot == "VETERAN" else 137))
    return fn


ONE = lambda b, cut=.5: mono(b, "#d0544c", "#f0e4e6", cut)
AIR = "".join(star(round(24 * math.cos(math.radians(a * 360 / 13 - 90)), 1), round(24 * math.sin(math.radians(a * 360 / 13 - 90)), 1), 2, "#d0544c") for a in range(13)) + g(ONE(ins.eagle_up("#222222", "#222222", "#ffffff", shield=False)), 0, -9, .2) + path("M-9 -2H9V7C9 12 4 15 0 17C-4 15 -9 12 -9 7Z", "#f0e4e6", stroke="#d0544c", sw=1.4) + path("M0 1V13M-5 4L5 9M5 4L-5 9", "none", stroke="#d0544c", sw=1.2)
veteran("Air Force Veteran", g(AIR, 33, 78, 1.05), "VEK354", (66, 290))
veteran("Army Veteran", circle(33, 54, 6.4, "#d0544c") + circle(33, 54, 3.4, "#f0e4e6") + g(medals.spread_eagle(1, "#d0544c", "#f0e4e6", shield="#d0544c", arrows=True), 33, 79, 2.8), "VBH459")
veteran("Marine Corps Veteran", fit("insignia.egA", 31, 74, w=52, c="#d0544c", dk="#d0544c", globe="#f0e4e6", sea="#d0544c"), "VGB847")
ANCHOR = path("M0 -18V26M-11 -10H11M-22 8C-20 22 -8 28 0 30C8 28 20 22 22 8M-22 8L-26 15M-22 8L-15 13M22 8L26 15M22 8L15 13", "none", stroke="#d0544c", sw=5, join="round") + circle(0, -23, 5, "none", stroke="#d0544c", sw=3.4) + path("M4 -22C16 -18 14 -8 2 -6C-12 -3 -14 6 0 9C14 12 12 20 2 24", "none", stroke="#d0544c", sw=2.6) + path("M4 -22C16 -18 14 -8 2 -6C-12 -3 -14 6 0 9C14 12 12 20 2 24", "none", stroke="#f0e4e6", sw=.9)
veteran("Navy Veteran", g(ANCHOR, 33, 74, .98), "VFD392")
veteran("Coast Guard Veteran", fit("honors.crossed_anchors", 153, 79, w=44, c="#d0544c", shield=("#d0544c", "#d0544c"), paper="#f0f0ea"), face="#e6e8e2", over=lambda k: split(k, "VCB", "265", NAVY, ((14, 126), (180, 290)), 44, 72, 7.4))
veteran("Alaska National Guard", fit("honors.minuteman", 154, 81, h=70, hat="#b82c28", skin="#f3dcdc", coat="#d0544c", vest="#f3dcdc", legs="#d0544c", ink="#b82c28"), foot="NATIONAL GUARD", over=lambda k: split(k, "VHA", "132", NAVY, ((14, 128), (190, 290)), 46, 70, 7.2))


def modern(design, art, chars):
    """The flat printed layout of the newer military plates."""
    @ak(design)
    def fn(k):
        k.face = "#fdfdfe"
        k.add(T("ALASKA", 27, "#b03a3c", 126, x=155, y=37, family=OLDSERIF, weight="500"), art(k))
        k.over(num(k, "#2f3f7c", 78, 263, 43, 67, 7.6, chars=chars), T("VETERAN", 14, "#b8383a", 64, x=155, y=130, family=MY, weight="600"))
    return fn


def patch_11(k):
    w = path("M-2 6C-6 -2 -10 -8 -18 -14C-19 -8 -18 -4 -16 0C-17 1 -16 4 -14 5C-14 8 -12 10 -10 10C-8 13 -5 13 -2 12Z", WHITE)
    s = path("M-22 -20C-10 -28 10 -28 22 -20V-6C22 14 10 24 0 32C-10 24 -22 14 -22 -6Z", "#2c3f96", stroke=INK, sw=1.4)
    return g(path("M-23 -34C-10 -42 10 -42 23 -34V-24C10 -31 -10 -31 -23 -24Z", INK) + ins.arc_text("AIRBORNE", 70, 0, 6.6, WHITE, span=30, family=SANS, cy=37.4) + s + w + g(w, s=-1, sy=1) + circle(0, 8, 9.4, "#c8303a") + T("11", 12, WHITE, 11, x=0, y=12.4, weight="800"), 27, 79)


modern("Unit Designator", patch_11, "4827KT")
modern("Space Force Veteran", lambda k: g(path("M0 -20L13 18L0 8L-13 18Z", INK) + path("M0 -9L7 12L0 6L-7 12Z", WHITE) + path("M0 -3L4 9L0 5.4L-4 9Z", INK) + star(0, 11.6, 3, INK, .3, points=4), 33, 70) + T("SPACE FORCE", 6, "#5a5a62", 42, x=33, y=98, weight="500"), "482736")


@ak("Former Prisoner of War")
def pow_plate(k):
    k.face = "#e8a410"
    k.add(head(NAVY, 162, y=35, size=28), "".join(T(b, 5.6, "#8a5a10", x=x, y=31) for b, x in (("MO", 28), ("YR", 276))))
    k.over(split(k, "POW", k.number(3), "#d8241c", ((16, 134), (176, 278)), 46, 72, 7.2), F("EX-PRISONER OF WAR", "#c82c1c", 230, x=155, size=14, y=141, family=SANS, weight="600"))


@ak("Laos Veteran")
def laos(k):
    k.face = k.lin([(0, "#dfe6f8"), (.16, "#a8c0ea"), (.36, "#4a6cc8"), (.5, "#4a6cc8")])
    c = "#3a36c0"
    man = path("M-5 -14C-6 -20 5 -20 5 -14L4 -11C9 -10 10 -5 10 2L7 4L6 0L6 24H1L0 8L-1 24H-6L-6 0L-8 4L-10 2C-10 -5 -9 -10 -4 -11Z", c)
    k.add(path(RANGE, "#fbfbfe"), head("#c83a50", 156, y=31, size=27))
    k.over(num(k, "#23235c", 64, 290, 45, 71, 7.6), g(man, 22, 80, .92) + g(man, 41, 80, .92), ins.arc_text("COMBAT", 28, 0, 7, INK, span=70, family=SANS, cx=31, cy=78), T("IN LAOS", 7, INK, 32, x=31, y=113), T("1961 - 1975", 6.4, INK, 38, x=31, y=121), F("VETERAN", "#c83a50", 130, size=20, y=142))


@ak("Pearl Harbor Survivor")
def pearl(k):
    k.face = "#fcc808"
    m = path("M0 6C10 9 30 11 50 11S90 9 100 6V20C70 24 30 24 0 20Z", WHITE) + "".join(rect(28 + i * 6.6, 13, 4, 6, "#e8b408") for i in range(7)) + line(50, 11, 50, -12, WHITE, 1.4) + rect(50, -12, 9, 6, WHITE)
    k.add(head("#26306c", 160, y=35, size=28), g(m, 20, 74), "".join(T(b, 5.6, "#8a6a10", x=x, y=20) for b, x in (("MO", 24), ("YR", 276))))
    k.over(T("P", 32, "#26306c", x=149, y=68, family=OLDSERIF, weight="600"), T("H", 32, "#26306c", x=149, y=108, family=OLDSERIF, weight="600"), num(k, "#26306c", 176, 284, 46, 68, 7, chars=k.number(3)), F("Pearl Harbor Survivor", "#26306c", 162, size=15, y=136, family=OLDSERIF, weight="600"))


def faded(red="#f4c0b8", blue="#a9bfe4", white="#fbfafc"):
    return ins.wave(0, 10, 300, 130, .1, 0, 1.0, red, white, blue, .46)


@ak("Purple Heart")
def purple(k):
    p = "#5a3a94"
    k.face = "#ecebf0"
    k.add(faded("#f0cdc4", "#8fa8dc", "#ecebf0"), head(p, 162, y=33, size=28))
    k.over(num(k, NAVY, 10, 242, 43, 73, 7.8, chars="VPB" + k.number(3)), g(ins.medal("purple_heart", 0, 0, 1.24), 272, 41), T("Purple Heart", 6.4, p, 38, x=272, y=127, family=OLDSERIF), F("COMBAT WOUNDED", p, 134, size=12, y=140))


@ak("Gold Star Family")
def goldstar(k):
    k.face = "#fdfcfd"
    k.add(faded("#f8cdc4", "#a4c0e8"), head("#c8303c", 160, y=33, size=28))
    ban = rect(0, 0, 40, 62, "#b8202c") + rect(8, 8, 24, 46, WHITE) + star(20, 31, 7, "#d8a42c")
    k.over(num(k, NAVY, 28, 240, 42, 74, 7.8), g(ban, 253, 46), F("GOLD STAR FAMILY", "#c84048", 138, size=15, y=136, family=OLDSERIF, weight="500"))


@ak("Veteran Commemorative")
def commemorative(k):
    k.face = "#fdfcfd"
    k.add(faded("#f8cdc8", "#aec0e6"), T("ALASKA", 27, "#c04a4c", 134, y=33, family=OLDSERIF, weight="500"))
    k.over(num(k, "#33437c", 46, 250, 39, 70, 7.8, chars="4827KT"), T("I SUPPORT OUR VETERANS", 12.6, "#c04a4c", 158, y=130, family=MY, weight="600", stroke="#fdfcfd", sw=2))


# --------------------------------------------------------------------- groups

@ak("International Association of Fire Fighters")
def iaff(k):
    k.face = k.lin([(0, "#6f86b4"), (.4, "#97a6c8"), (.7, "#c4bcc8"), (1, "#cbb8a4")])
    k.add(path("M190 0C196 26 206 50 214 72C222 50 214 24 222 0Z", "#d8a8c0", .45), path("M246 0C242 24 254 44 250 66C264 44 262 20 272 0Z", "#a8c4d8", .5), peaks(90, 330, 104, 58, 7, 5, "#5f78a8", None, "#54699a"), path("M0 86L20 78L40 88L70 82L96 94L130 88L170 98L210 90L250 100L300 92V150H0Z", "#cdbfb6"), T("ALASKA", 24, INK, 134, y=28, family="'Copperplate','Optima','Helvetica Neue',Arial,sans-serif", weight="600"))
    k.over(num(k, INK, 64, 290, 42, 72, 7.6), g(fire_union("#c0282c", "#5a1214", "#c0282c", ink=WHITE), 30, 77, .82), F("SERVING THE LAST FRONTIER", "#c04038", 166, size=11.6, y=138, family=MY))


@ak("Freemason")
def freemason(k):
    t = "#1f5a70"
    k.face = k.lin([(0, "#1f78c0"), (.16, "#5a9cd4"), (.34, "#e6eef8"), (.6, "#fbf4e8"), (.82, "#f6bc6a"), (1, "#f09a2c")])
    k.add(head("#26506e", 158, y=34, size=28, weight="500"))
    k.over(fit("clubs.freemason", 36, 78, h=70, c=t), num(k, "#23466a", 74, 288, 45, 70, 7.4), F("FREEMASON", t, 146, size=20, y=136, family=MY))


@ak("Knights of Columbus")
def kofc(k):
    k.face = k.lin([(0, "#5a5c8c"), (.18, "#b0b0cc"), (.36, "#fbfbfd"), (.66, "#fbf8f2"), (.88, "#cda868"), (1, "#a87c30")])
    p = "#8c90ac"
    priest = pen([(34, 14), (26, 20), (24, 32), (22, 42), (18, 48), (22, 52), (22, 58), (25, 62), (26, 70), (34, 76), (46, 74), (54, 68)], p, 1.2) + pen([(34, 14), (48, 6), (66, 8), (78, 20), (78, 38), (74, 48)], p, 1.2) + pen([(34, 16), (46, 22), (60, 20), (66, 30), (66, 40)], p, 1) + pen([(66, 40), (72, 36), (74, 44), (68, 52), (62, 52)], p, 1.1) + path("M27 34Q32 30 38 33M29 39Q33 36.4 37 39.4M26 62H35M54 66V82L44 96M66 52V80L88 92M20 104C28 94 40 90 44 96L58 104L88 92L104 100M46 82H64V90H46Z", "none", stroke=p, sw=1.1, cap="round")
    hair = path("M34 14C46 22 58 20 66 30L68 40L74 46C80 36 80 20 70 10C58 2 42 4 34 14Z", "#c4c6d8", .8)
    k.add(g(hair + priest, 200, 10, 1.14), head("#26264c", 156, y=32, size=27))
    k.over(fit("clubs.knights_of_columbus", 32, 76, h=48), num(k, "#26264c", 62, 206, 48, 64, 6.4), T("KNIGHTS OF COLUMBUS", 12, "#3a3030", 146, y=136, family=OLDSERIF))


@ak("Lions Club")
def lions(k):
    k.add(frontier(k, [(0, "#d8eef4"), (.16, "#5fb0cc"), (.4, "#2a8cb4"), (.5, "#2a8cb4")], WHITE, "#2a90b8", 96))
    k.add(head("#1f4a80", 132, x=144, y=30, size=24), ak_flag(210, 9, 22, "#2a78b0"), F("The Last Frontier", "#2a7aa0", 62, x=174, size=7, y=38, weight="600"))
    k.over(fit("clubs.lions", 32, 78, w=58), num(k, "#1f3a70", 72, 288, 46, 68, 7.2), F("WE SERVE", "#1f5a9c", 158, size=23, y=138))


@ak("Pioneers of Alaska")
def pioneers(k):
    k.add(frontier(k, [(0, "#e6f4f8"), (.16, "#8fc8dc"), (.4, "#2a94b8"), (.5, "#2a94b8")]))
    k.add(head("#3a30c0", 158, y=33, size=27))
    shoe = path("M0 -20C7 -20 8 -8 5 0C3 6 1 10 0 18C-1 10 -3 6 -5 0C-8 -8 -7 -20 0 -20Z", "none", stroke="#d8a83c", sw=2) + path("M-5 -12L5 -4M5 -12L-5 -4M-4 -2H4M-5 -8H5", "none", stroke="#d8a83c", sw=.9)
    seal = circle(0, 0, 29, "#1f3f78") + circle(0, 0, 27, "none", stroke="#8fb8dc", sw=.8) + circle(0, 0, 22, "#bcdcee") + path("M-20 9L-10 2L-4 8L4 1L12 8L20 6C16 18 8 22 0 22S-16 18 -20 9Z", WHITE) + g(shoe, 0, 1, .86, rotate=36) + g(shoe, 0, 1, .86, rotate=-36) + "".join(T(c, 8, "#1f3f78", x=x, y=y, family=OLDSERIF) for c, x, y in (("P", -15, -3), ("O", 0, -12), ("A", 15, -3)))
    k.over(g(seal, 34, 84), num(k, "#26266c", 74, 288, 47, 68, 7.2), F("Pioneers of Alaska", "#2c28c4", 162, size=17, y=138, family=OLDSERIF))


@ak("Amateur Radio")
def radio(k):
    k.face = "#e09a14"
    k.add(rect(5, 5, 290, 140, "none", rx=8, stroke=NAVY, sw=2.4), head(NAVY, 156, y=33, size=27))
    k.over(num(k, NAVY, 44, 258, 48, 71, 7.8, chars="KL7QXZ"))


@ak("Firefighter/EMS")
def firefighter(k):
    k.face = "#eceaec"
    f = ""
    for i, (x, h) in enumerate(((56, 60), (74, 78), (96, 66), (120, 82), (146, 72), (168, 86), (194, 62), (214, 80), (240, 70), (262, 58), (284, 74))):
        w = 15
        for c, q in (("#f4b03c", 1), ("#ee7a24", .72), ("#dc4a1c", .4)):
            f += path(f"M{x - w * q:.0f} 150C{x - w * q * 1.1:.0f} {150 - h * q * .5:.0f} {x + 4 * q:.0f} {150 - h * q * .6:.0f} {x - 3 * q:.0f} {150 - h * q:.0f}C{x + w * q:.0f} {150 - h * q * .7:.0f} {x + w * q * 1.3:.0f} {150 - h * q * .4:.0f} {x + w * q:.0f} 150Z", c, .8)
    k.add(f, head(INK, 154, y=33, size=27))
    b = fit("badges.fire_cross", 30, 69, w=48, fill="#a83034", edge="#2a5a80", centre="#5a94b8", letter="")
    k.over(b, "".join(T(t, 7.4, INK, w, x=30, y=y, weight="800") for t, w, y in (("FIRE", 18, 103), ("RESCUE", 32, 111), ("EMS", 17, 119))), num(k, INK, 64, 290, 42, 71, 7.8), F("PROTECTING THE LAST FRONTIER", INK, 204, x=176, size=10.4, y=127, family=SANS, weight="800"))


def husky():
    """A white sled dog's head in profile, looking right. Box 0,0,62,120."""
    w, s, d = "#eef4f8", "#a4c0d0", "#26323e"
    o = blob([(-14, 120), (-14, 44), (4, 30), (18, 24), (32, 30), (42, 44), (58, 54), (60, 61), (54, 66), (44, 72), (38, 82), (40, 100), (48, 122)], w)
    o += path("M4 34C2 18 6 8 12 0C20 8 25 18 26 30Z", w) + path("M8 28C8 18 10 12 13 8C17 14 19 20 20 28Z", s) + path("M24 27C27 18 31 12 34 9C36 16 36 24 35 32Z", s)
    o += path("M-14 60C0 66 8 80 6 96L14 120H-14ZM22 74C28 84 28 100 36 118L24 120C22 104 18 88 22 74Z", s, .55) + path("M43 69C48 69 54 67 58 62", "none", stroke=d, sw=1.4)
    return o + blob([(54, 52), (60, 52), (62, 57), (57, 60), (53, 57)], d) + path("M30 43Q35 40 39 45Q34 47 30 43Z", d) + circle(35, 43.6, 1.1, "#8fc4e4")


@ak("Iditarod Finisher")
def iditarod(k):
    n = "#26304c"
    k.face = "#e4e8ee"
    k.add(path("M60 60C120 50 200 66 300 54V80C220 84 140 74 60 86Z", "#f6f8fa", .7), rect(0, 0, 300, 35, n), rect(70, 111, 230, 39, n), g(husky(), 0, 30, 1.02))
    k.add(T("ALASKA", 27, "#eef0f4", 154, x=149, y=30, family=OLDSERIF, weight="500"))
    k.over(num(k, "#9c1c2c", 64, 288, 40, 70, 8.4), T("IDITAROD", 9, "#dfe4ec", 112, x=152, y=125, weight="500"), T("FINISHER", 14, WHITE, 116, x=152, y=138.6, weight="900"))
