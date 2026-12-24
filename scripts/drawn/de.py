"""Delaware's background plates, drawn against the DMV's specialty plate pages
(citizen.dmv.de.gov, Dec 2026); references are in reference-images/delaware/.
The pictures are original drawings of each plate's subject in the plate's own
colours, and marks are plain lettering. The navy and gold organization, school
and military plates share `org()` here and are listed in de_orgs.py, de_schools.py
and de_military.py."""

import math

import dies
import fauna
import honors as hon
import insignia as ins
from kit import SANS, circle, drawn, ellipse, g, line, path, rect
from lettering import lab
from newengland import INK, WHITE, blob, put

DE = "Delaware"
NAVY, GOLD = "#050b3a", "#b3963a"            # the newer sheets
SLATE, BUFF = "#25364d", "#b99a5c"           # the older ones
WIDE = "'Arial Black','Helvetica Neue',Arial,sans-serif"
ROUND = "'Avenir Next','Gill Sans','Trebuchet MS',sans-serif"


def de(design):
    return drawn(DE, design)


def number(k, letters, n, x0, x1, fill, y=38, h=63, s=7.6, ratio=.74, gap=.42):
    """Serial letters, a part-width gap, then n digits, filling x0 to x1."""
    d = k.number(n) if n else ""
    if letters[-1:] != " ":
        gap = 0
    a = letters.strip()
    units = len(a) + n - 1 + ratio + gap
    p = (x1 - x0) / units
    w = round(p * ratio, 2)
    k.over((dies.run(a, x0, y, w, h, s, round(p, 2), fill) if a else "") + dies.run(d, round(x0 + p * (len(a) + gap), 2), y, w, h, s, round(p, 2), fill))


def holes(k, y=(18, 135), c=WHITE, edge="#9aa0aa"):
    k.over("".join(circle(x, yy, 3.3, c, stroke=edge, sw=.5) for x in (64, 238) for yy in y))


def sticker(k, fill, ink, x=262, y=115, w=29, h=29, edge=None):
    if fill:
        k.over(rect(x, y, w, h, fill, stroke=edge, sw=.8 if edge else None))
    k.over("".join(lab(x + w / 2, y + 9.4 + i * 6.8, t, 5, ink, v, SANS, "700") for i, (t, v) in enumerate((("PLACE", 14), ("STICKER", 19), ("HERE", 12)))))


def delaware(k, fill, y=139, w=130, x=152, size=21):
    k.over(lab(x, y, "DELAWARE", size, fill, w, WIDE, "900"))


def org(design, letters, n, x0, x1, emblem, sub=None, sub_w=130, old=False, top="THE FIRST STATE", top_w=150, stacked=False, family=SANS, sub_kw=None, extra=None):
    """A navy plate with a gold rim: `emblem(gold, navy)` at the left, the number, a small line, DELAWARE."""
    @de(design)
    def paint(k):
        navy, gold = (SLATE, BUFF) if old else (NAVY, GOLD)
        k.face = gold
        k.add(rect(9, 8.5, 282, 133, navy, rx=7), rect(4.4, 4, 291.2, 142, "none", rx=8, stroke=navy, sw=.5))
        k.over(lab(153, 25.4, top, 14 if top == "THE FIRST STATE" else 11, gold, top_w, "'Avenir Next',Avenir,'Century Gothic',Futura,sans-serif", "600").replace("spacingAndGlyphs", "spacing"))
        delaware(k, gold, 137.4, 130, 152, 21)
        holes(k)
        sticker(k, gold, navy, 262, 113, 29.4, 29)
        if stacked:
            for i, c in enumerate(letters):
                k.over(dies.run(c, x0, 36 + i * (36 if sub else 40), 19, 32 if sub else 36, 5, 19, gold))
            number(k, "", n, x0 + 38, x1, gold, y=39)
        else:
            number(k, letters, n, x0, x1, gold)
        if emblem:
            k.add(emblem(gold, navy))
        if sub:
            k.over(lab(152, 116.4, sub, 10, gold, sub_w, family, "700", **(sub_kw or {})))
        if extra:
            extra(k, gold, navy)
    return paint


def big(k, fill=WHITE, n=7, x0=24, x1=280, y=36, h=68, s=9.4, letters="", ratio=.74):
    number(k, letters, n, x0, x1, fill, y, h, s, ratio)


def rim(k, c=WHITE, edge="#8a9098"):
    k.over(rect(1.6, 1.6, 296.8, 146.8, "none", rx=9, stroke=c, sw=4), rect(4, 4, 292, 142, "none", rx=7, stroke=edge, sw=.6))


def heading(k, body, w, fill=WHITE, y=26, size=13, x=152, family=ROUND, weight="700", **kw):
    k.over(lab(x, y, body, size, fill, w, family, weight, **kw))


SHAPE = "M10 1C6 -1 2 2 1 6L4 9L5 16L4 22L7 30L6 38L9 46L8 52L10 58L9 74H33L32 66L28 58L23 50L18 42L15 33L11 26L10 18L7 12L9 7Z"


def state(x, y, h, fill, **kw):
    """Delaware's outline, h tall."""
    return g(path(SHAPE, fill, **kw), x, y, round(h / 74, 4))


@de("Delaware 250 anniversary")
def fireworks(k):
    k.face = "#232a68"
    for x, y, r, c, n in ((52, 48, 40, "#d8485c", 26), (112, 66, 46, "#eef0f8", 30), (92, 34, 30, "#7f94e0", 22), (30, 92, 26, "#eef0f8", 18), (146, 40, 26, "#d8485c", 20)):
        k.add("".join(line(round(x + r * .2 * math.cos(a), 1), round(y + r * .2 * math.sin(a), 1), round(x + r * (.7 + .3 * (i % 2)) * math.cos(a), 1), round(y + r * (.7 + .3 * (i % 2)) * math.sin(a), 1), c, .8) for i, a in enumerate(2 * math.pi * j / n for j in range(n))))
    big(k)
    heading(k, "250 YEARS OF INDEPENDENCE", 164)
    delaware(k, WHITE)
    k.over(lab(29, 126, "DE", 16, WHITE, 22, "Georgia,serif", "700"), lab(29, 140, "250", 16, WHITE, 26, "Georgia,serif", "700"))
    holes(k)
    sticker(k, None, WHITE)
    rim(k)


@de("Animal Welfare")
def animals(k):
    k.face = k.lin([(0, "#a4ecec"), (.6, "#c4f4ee"), (.74, "#8ed86a"), (1, "#3f9a34")])
    k.add(path("M0 116C60 104 130 112 190 108C240 104 270 110 300 106V150H0Z", "#6cc44c"), rect(262, 70, 7, 40, "#5a4a3c"), "".join(circle(x, y, r, c) for x, y, r, c in ((250, 46, 18, "#4fb044"), (276, 40, 22, "#3f9a3c"), (264, 62, 20, "#58b84c"), (290, 62, 16, "#4fb044"))))
    o, d = "#d8862c", "#4a2a10"
    k.add(path("M34 132C30 110 32 84 40 66H56C64 84 66 110 62 132Z", o, stroke=d, sw=.8), path("M34 34C36 24 60 24 62 34C66 44 62 58 48 62C34 58 30 44 34 34Z", o, stroke=d, sw=.8), path("M34 32C26 34 26 50 32 56C36 48 36 40 38 34ZM62 32C70 34 70 50 64 56C60 48 60 40 58 34Z", "#b0661c", stroke=d, sw=.7), circle(42, 42, 1.8, INK), circle(54, 42, 1.8, INK), ellipse(48, 49, 4, 3, INK), path("M46 53C46 61 51 61 51 53Z", "#e0607c"))
    k.add(path("M12 136C10 120 14 106 18 98L17 88L22 93L27 88L28 99C32 108 32 124 30 136Z", "#1d1d24"), circle(20.6, 95.6, 1, "#c8dc4c"), circle(25, 95.6, 1, "#c8dc4c"), path("M30 134C38 136 38 124 34 120", "none", stroke="#1d1d24", sw=2.6))
    k.add(path("M246 136C242 124 248 118 254 116L252 104L256 104L258 114L261 104L264 105L262 117C268 122 270 130 266 136Z", "#f4f4f2", stroke="#8a8a88", sw=.8), circle(256, 121, 1.1, INK))
    big(k, x0=30, x1=276)
    heading(k, "SUPPORTING ANIMAL WELFARE", 156, "#1f4a8c")
    delaware(k, WHITE)
    holes(k)
    sticker(k, None, "#1d3a24")
    rim(k)


def puzzle(x, y, s, c, rot=0):
    return g(path("M0 0H4C2 -5 10 -5 8 0H12V4C17 2 17 10 12 8V12H8C10 7 2 7 4 12H0V8C5 10 5 2 0 4Z", c, stroke="#5a5414", sw=.7), x, y, s, rotate=rot)


@de("Autism Awareness and Acceptance")
def autism(k):
    k.face = "#f2ec8c"
    k.add("".join(blob(((x, y), (x + a, y - b), (x + 2 * a, y + 2), (x + a * 1.6, y + b), (x + a * .5, y + b * 1.2)), "#e8d92c") for x, y, a, b in ((20, 60, 24, 14), (96, 40, 20, 12), (140, 92, 26, 14), (206, 60, 22, 16), (70, 112, 24, 10), (240, 104, 20, 12), (6, 108, 16, 12))))
    k.add("".join(puzzle(*p) for p in ((12, 12, 1.05, "#d8342c", -10), (28, 24, 1.05, "#2f7ac8", 12), (12, 30, .95, "#3f9a44", 30), (252, 14, 1.05, "#3f9a44", 8), (268, 26, 1.05, "#e88a2c", -14), (272, 10, .95, "#2f7ac8", 20), (252, 32, .9, "#d8342c", -20))))
    big(k, "#262a5c", 6, 32, 268)
    heading(k, "AUTISM ACCEPTANCE", 132, "#262a5c", 21, 11.4)
    heading(k, "& INCLUSION", 84, "#262a5c", 32, 11)
    delaware(k, "#262a5c")
    holes(k)
    sticker(k, None, "#262a5c")
    rim(k, "#f6f4d8")


@de("Bicycle Friendly Delaware")
def bicycle(k):
    k.face = "#5c1442"
    c = "#e6e4ee"
    k.add(ellipse(56, 114, 44, 4, "#3a0a28"), "".join(circle(x, 92, 15, "none", stroke=c, sw=3) + circle(x, 92, 2, c) for x in (26, 62)), path("M26 92L38 72H56L44 90H26M56 72L44 90M54 64L62 92M50 64H58M35 68H42", "none", stroke=c, sw=2.6, join="round"), circle(52, 36, 7.6, c), path("M39 66C38 54 42 46 50 46C54 46 55 50 54 54L62 60L60 63L49 58L48 66L52 78L47 90L43 88L45 78L38 70Z", c), rect(60, 54, 14, 11, "none", rx=1, stroke=c, sw=2.2))
    big(k, n=6, x0=74, x1=286)
    heading(k, "BICYCLE FRIENDLY", 152, y=27, size=14, family=WIDE, weight="900")
    delaware(k, WHITE)
    holes(k)
    sticker(k, None, WHITE)
    rim(k)


@de("Delaware Equine Council")
def equine(k):
    k.face = k.lin([(0, "#e8543c"), (.5, "#f08068"), (1, "#f8b4a0")], 0, 0, .3, 1)
    k.add("".join(circle(40 + (i * 53) % 230, 14 + (i * 37) % 118, 1 + i % 3 * .7, ("#7fd0c8", "#f0d05c", "#f8e8dc")[i % 3]) for i in range(60)))
    d = "#22181a"
    k.add(put(hon.rearing_horse(d, "#f08068"), (18, 45, 51, 63), 62, 76, h=122))
    big(k, x0=20, x1=284)
    k.over(lab(152, 28, "DELAWARE", 19, WHITE, 128, WIDE, "900", stroke=d, sw=1.4))
    heading(k, "DELAWARE EQUINE COUNCIL", 158, "#2a1a1c", 138, 11, family=WIDE, weight="900")
    holes(k)
    sticker(k, None, "#7a2a20")
    rim(k)


@de("Delaware State Education Association Centennial")
def dsea(k):
    k.face = "#b0923f"
    k.add("".join(circle(70 + (i * 71) % 170, 24 + (i * 43) % 100, 1.4 + (i * 7) % 5, "#e8dcae", opacity=.5) for i in range(56)))
    k.add(circle(38, 72, 22, WHITE, stroke="#24508c", sw=2.6), circle(38, 72, 18, "none", stroke="#24508c", sw=.7), lab(38, 77, "DSEA", 14, "#24508c", 30, ROUND, "700"), lab(38, 85, "CENTENNIAL", 4.4, "#c8862c", 24, SANS, "700"))
    number(k, "", 5, 88, 256, "#1d1d1c", 40, 62)
    heading(k, "THE FIRST STATE", 146, "#2a2820", 27, 15)
    delaware(k, "#2a2820")
    holes(k)
    sticker(k, WHITE, "#2a2820")
    rim(k, "#dcdcd8")


@de("Delaware State University")
def dsu(k):
    k.face = k.rad([(0, "#1c84a4"), (.7, "#12587a"), (1, "#0c3f5c")])
    r, y = "#d8342c", "#f0c43c"
    k.add(g(ellipse(0, 10, 7, 12, y) + path("M-7 6H7M-7 11H7M-5 16H5M-3 20H3", "none", stroke=INK, sw=2.2) + path("M0 22L-1.6 28L1.6 28Z", INK) + circle(0, -5, 6, r, stroke=INK, sw=.8) + path("M-5 -7L-1 -5M5 -7L1 -5", "none", stroke=WHITE, sw=1.4) + path("M-3 -10L-7 -15M3 -10L7 -15", "none", stroke=INK, sw=1.2) + path("M-6 2C-20 -8 -26 2 -20 8C-14 12 -8 10 -6 6ZM6 2C20 -8 26 2 20 8C14 12 8 10 6 6Z", "#d8eaf0", stroke=INK, sw=.7), 30, 26, 1))
    big(k, x0=26, x1=280)
    heading(k, "DELAWARE STATE UNIVERSITY", 150, y=27)
    delaware(k, WHITE)
    holes(k)
    sticker(k, None, WHITE)
    rim(k)


@de("Delaware Sport Fishing – I Fish")
def i_fish(k):
    k.face = "#c2d29c"
    d = "#2a3418"
    k.add(put(fauna.bass_leap("#5c7038", "#eceed0", d, "#8a945c"), (0, 0, 92, 90), 58, 74, h=106))
    big(k, "#17170f", x0=62, x1=284)
    heading(k, "I FISH", 50, "#17170f", 28, 19, family="Impact,'Arial Black',sans-serif", weight="400")
    k.over(lab(152, 140, "DELAWARE", 19, "#17170f", 92, "Impact,'Arial Black',sans-serif", "400"))
    holes(k)
    sticker(k, WHITE, "#22221a")
    rim(k, WHITE, INK)


@de("Delaware Sport Fishing – Sport Fishing")
def sport_fishing(k):
    k.face = k.rad([(0, "#eef6f8"), (.45, "#a4cad6"), (1, "#1f6484")])
    d = "#2c3a42"
    k.add(path("M28 70C48 46 100 38 160 46C196 52 216 62 232 66L262 48L254 70L262 94L232 78C212 88 180 98 140 100C92 102 50 94 28 70Z", k.lin([(0, "#6f8a94"), (.45, "#c4d2d4"), (1, "#f4f6f4")]), stroke=d, sw=1.2), path("M96 44L108 24L140 44ZM150 46L164 30L186 52ZM116 99L122 116L140 100ZM172 96L184 110L194 90Z", "#8fa4aa", stroke=d, sw=1), "".join(path(f"M66 {58 + i * 6}C120 {50 + i * 7} 180 {54 + i * 6} 234 {68 + i * 2}", "none", stroke=d, sw=1.4) for i in range(6)), circle(46, 64, 3.6, "#e8d05c", stroke=d, sw=1.2), path("M64 50Q56 70 66 90M28 72L42 74", "none", stroke=d, sw=1.4))
    big(k, x0=28, x1=264)
    k.over(lab(152, 28, "DELAWARE", 20, INK, 128, "'Cooper Black',Rockwell,Georgia,serif", "900"), lab(148, 139, "Sport Fishing", 24, INK, 162, "'Cooper Black',Rockwell,Georgia,serif", "900"))
    holes(k)
    sticker(k, WHITE, "#1f4a64")
    rim(k, WHITE, INK)


@de("Delaware Greenwing")
def greenwing(k):
    k.face = k.lin([(0, "#a07844"), (.55, "#8a6644"), (.7, "#7a6450"), (1, "#5c4a40")])
    k.add("".join(line(4 + i * 6, 106 - (i * 13) % 20, 10 + i * 6 + (i % 3) * 3, 20 + (i * 29) % 44, ("#d8b46c", "#b48a4c", "#6a4a28")[i % 3], 1.3) for i in range(49)), rect(0, 104, 300, 46, "#6a5648"), "".join(path(f"M{(i * 47) % 270} {110 + (i * 11) % 34}q12 -3 26 0", "none", stroke="#a08c78", sw=1) for i in range(20)))
    for x, y, s in ((30, 30, .8), (52, 16, .55)):
        k.add(g(path("M-26 6C-14 0 4 -2 20 2L34 -2L42 2L34 6C22 12 0 14 -14 12Z", "#a8a49a", stroke=INK, sw=.8) + path("M20 2L34 -4C40 -4 42 0 40 4L30 7Z", "#7a3a20") + path("M28 0C32 -3 38 -2 38 1L30 4Z", "#2f8a54") + path("M-6 2C-10 -14 -4 -26 8 -32C10 -18 10 -8 8 2ZM-2 8C-10 18 -8 28 0 34C8 24 10 16 8 9Z", "#6a5c50", stroke=INK, sw=.8) + path("M-8 -6L8 -8L8 -2L-7 0Z", "#2f9a5c"), x, y, s, rotate=-16))
    pair(k, "PC", 14)
    big(k, n=6, x0=50, x1=280)
    heading(k, "Ducks Unlimited", 150, y=26, size=17)
    delaware(k, WHITE)
    holes(k)
    sticker(k, None, WHITE)
    rim(k)


def pair(k, letters, x, fill=WHITE):
    for i, c in enumerate(letters):
        k.over(dies.run(c, x, 36 + i * 37, 28, 32, 7, 28, fill))


@de("Delaware Pride Council")
def pride(k):
    k.face = "#1f8a3a"
    cols = ("#5a2a9c", "#2f4fd0", "#2f9ad8", "#3fae4c", "#f0e03c", "#f09a2c", "#e0302c")
    k.add("".join(path(f"M0 {i * 21.4 - 4:.1f}C50 {i * 21.4 - 12:.1f} 110 {i * 21.4 + 8:.1f} 170 {i * 21.4 - 2:.1f}S260 {i * 21.4 - 10:.1f} 300 {i * 21.4:.1f}V{i * 21.4 + 24:.1f}C250 {i * 21.4 + 12:.1f} 200 {i * 21.4 + 30:.1f} 140 {i * 21.4 + 20:.1f}S50 {i * 21.4 + 14:.1f} 0 {i * 21.4 + 24:.1f}Z", c) for i, c in enumerate(cols)), "".join(path(f"M{(i * 59) % 250} {8 + (i * 31) % 136}q24 -4 50 0", "none", stroke=WHITE, sw=1.2, opacity=.25) for i in range(30)))
    for x in (34, 267):
        k.add(path(f"M{x} 28C{x - 14} 18 {x - 9} 8 {x} 14C{x + 9} 8 {x + 14} 18 {x} 28Z", WHITE, stroke=INK, sw=.8), path(f"M{x} 27C{x - 10} 19 {x - 8} 12 {x} 15Z", "#e05a9c"), path(f"M{x} 27C{x + 10} 19 {x + 8} 12 {x} 15Z", "#4fa8d8"))
    big(k, INK, x0=26, x1=276)
    k.over(lab(152, 27, "LOVE IS LOVE", 18, "#f4e44c", 146, "'Marker Felt','Chalkboard SE',cursive", "700", stroke=INK, sw=1))
    delaware(k, WHITE)
    holes(k)
    sticker(k, None, WHITE)
    rim(k)


@de("Environmental - Horseshoe Crab")
def horseshoe(k):
    k.face = k.lin([(0, "#8fc8ec"), (.4, "#d8eef4"), (.62, "#eadcb4"), (1, "#eab870")])
    k.add(path("M0 106C40 98 90 102 130 106C170 112 130 122 90 124C60 126 30 134 0 146Z", "#6cbcd4"), "".join(path(f"M{4 + i * 6} {108 + (i % 4) * 2}l-1 -12M{4 + i * 6} {108 + (i % 4) * 2}l3 -10", "none", stroke="#5a9a4c", sw=1.3) for i in range(34)))
    c, d = "#a8765a", "#4a2c1c"
    k.add(g(path("M-26 10C-30 -20 -14 -34 0 -34C14 -34 30 -20 26 10C16 4 8 2 0 2C-8 2 -16 4 -26 10Z", c, stroke=d, sw=1.4) + path("M-18 6C-10 1 10 1 18 6L14 24L8 30H-8L-14 24Z", "#94634a", stroke=d, sw=1.3) + path("M-2 30L0 66L2 30Z", d) + path("M-10 -26C-14 -14 -12 -6 -9 0M10 -26C14 -14 12 -6 9 0M0 -34V2M0 4V28", "none", stroke=d, sw=1) + circle(-13, -12, 1.8, d) + circle(13, -12, 1.8, d), 258, 62, 1.02, rotate=24))
    k.add("".join(path(f"M{x} {y}C{x + 5 * s} {y - 5 * s} {x + 8 * s} {y - 3 * s} {x + 10 * s} {y}C{x + 13 * s} {y - 5 * s} {x + 18 * s} {y - 6 * s} {x + 22 * s} {y - 5 * s}C{x + 16 * s} {y - 1 * s} {x + 13 * s} {y + 3 * s} {x + 10 * s} {y + 4 * s}C{x + 7 * s} {y + 1 * s} {x + 4 * s} {y} {x} {y}Z", "#1f3a7c") for x, y, s in ((14, 16, .9), (34, 26, .8), (12, 32, .7))))
    big(k, "#1a2a6c", x0=14, x1=268)
    heading(k, "PRESERVE, PROTECT, RESTORE", 156, "#1a2a6c", 23, 11.4)
    delaware(k, "#1a2a6c", y=138)
    holes(k)
    sticker(k, "#1a2a6c", WHITE)
    rim(k)


@de("Environmental - Lighthouse")
def lighthouse(k):
    k.face = k.lin([(0, "#3fb4e0"), (.6, "#7fd0e8"), (.72, "#5cc4c4"), (1, "#8fd8cc")])
    k.add("".join(ellipse(x, y, rx, ry, WHITE) for x, y, rx, ry in ((66, 76, 26, 14), (50, 68, 14, 12), (74, 66, 14, 11), (88, 78, 14, 8))), path("M150 120C190 108 250 112 300 106V150H60C90 134 120 130 150 120Z", "#2fa8b4"), path("M60 150C100 132 160 130 200 140L190 150Z", "#ece0c0"), path("M0 112C20 104 50 104 90 116C110 122 100 126 60 126H0Z", INK), path("M36 108L39 70H51L54 108Z", INK), rect(35, 66, 20, 4, INK), rect(40, 56, 10, 10, INK), rect(42, 58, 6, 6, "#f4e44c"), path("M38 56L45 48L52 56Z", INK), rect(16, 98, 18, 12, INK), path("M14 98L25 90L36 98Z", INK))
    k.add("".join(path(f"M{x} {y}q5 -5 8 0q4 -5 8 0", "none", stroke=INK, sw=1.2) for x, y in ((22, 22), (30, 36), (210, 24), (246, 20), (268, 36))))
    number(k, "", 7, 86, 280, "#f0ec2c", 44, 58, 7.4)
    k.over(lab(152, 32, "DELAWARE", 25, "#f0ec2c", 156, "'Cooper Black','Arial Black',sans-serif", "900"))
    k.over(rect(248, 112, 38, 26, WHITE, stroke=INK, sw=1))
    holes(k)
    rim(k)


@de("Farmland Preservation")
def farmland(k):
    k.face = k.lin([(0, "#6a4a9c"), (.3, "#c4487c"), (.55, "#e87868"), (.75, "#f0a868"), (.86, "#8a4a4c"), (1, "#5a3f5c")])
    s = "#2a1c28"
    k.add(path("M0 116C40 108 80 114 110 112C150 108 200 114 240 106C270 104 290 108 300 106V150H0Z", s, opacity=.92), path("M104 114V98L116 88L128 98V114ZM132 114V84A6 6 0 0 1 144 84V114ZM148 114V90A5 5 0 0 1 158 90V114Z", s), path("M28 114L33 82L38 114M30 100H36", "none", stroke=s, sw=1.4), "".join(g(path("M0 0L-2 -9H2Z", s), 33, 80, 1, rotate=a) for a in range(0, 360, 45)), "".join(ellipse(x, 104, r, r * .8, s) for x, r in ((196, 9), (208, 11), (226, 8), (276, 10), (64, 7))))
    number(k, "", 8, 30, 266, "#f8e8ec", 38, 60, 6.8)
    k.over(lab(152, 32, "DELAWARE", 24, "#e4c8d8", 138, "Georgia,'Times New Roman',serif", "700"))
    heading(k, "SAVE OUR FARMERS & FARMLAND", 160, "#d8b0c8", 136, 9.6, 150, SANS, "400")
    k.over(rect(250, 114, 36, 23, "#c8c8d0", stroke=INK, sw=.8))
    holes(k)
    rim(k, "#b8bac0")


@de("Keep Delaware Beautiful")
def beautiful(k):
    y = "#d8a83c"
    k.face = "#b41414"
    k.add("".join(path(f"M{x} 62V{t + 8}", "none", stroke=y, sw=1.4) + circle(x, t, r, "none", stroke=y, sw=1.6) + path(f"M{x} {t + 5}L{x - 3} {t}M{x} {t + 3}L{x + 3} {t - 2}", "none", stroke=y, sw=.9) for x, t, r in ((32, 48, 7), (44, 43, 9), (56, 48, 7))))
    k.add(lab(44, 71, "KEEP DELAWARE", 6, y, 64, SANS, "400"), lab(44, 82, "BEAUTIFUL", 11, y, 68, ROUND, "700"), line(12, 86, 76, 86, y, .8))
    number(k, "", 6, 84, 276, y, 38, 64, 8.4)
    k.over(lab(152, 28, "DELAWARE", 19, y, 130, WIDE, "900"))
    heading(k, "#DoBeautifulThings", 184, y, 126, 18)
    holes(k)
    sticker(k, None, y)
    rim(k, "#b8902c", "#7a0c0c")


@de("Marine Education, Research & Rehabilitation Institute")
def merr(k):
    k.face = k.lin([(0, "#f4fcfa"), (.2, "#a4ecdc"), (.55, "#4fc4ac"), (1, "#1f7a74")])
    k.add(path("M0 0H300V26Q290 34 280 26T260 26T240 26T220 26T200 26T180 26T160 26T140 26T120 26T100 26T80 26T60 26T40 26T20 26T0 26Z", WHITE))
    k.add(g(ellipse(0, 0, 16, 11, "#3fa47c", rotate=-10) + path("M-10 -2L-2 -8L8 -6L10 2L2 7L-8 5ZM-2 -8L2 7M-10 -2L10 2", "none", stroke="#1f6a54", sw=1) + ellipse(20, -4, 6, 4, "#5cc49c", rotate=-16) + path("M8 6C12 16 20 20 24 18C20 12 16 8 12 4ZM-12 6C-16 12 -20 14 -24 12C-20 8 -18 4 -14 2Z", "#5cc49c") + circle(22, -5, 1, INK), 48, 98, 1))
    k.add(path("M22 60C30 46 48 46 56 58C50 56 46 56 42 60C36 58 28 58 22 60ZM54 56L62 50L60 60Z", "none", stroke="#d8a83c", sw=1.8), lab(39, 72, "MERR", 9, "#d8a83c", 30, ROUND, "700"))
    k.add("".join(path(f"M{x} 146C{x - 4} {134} {x + 2} {130} {x} 122M{x} 136L{x + 7} 128M{x} 138L{x - 6} 130", "none", stroke=c, sw=3, cap="round") for x, c in ((18, "#d8486c"), (34, "#8a4ac0"), (50, "#e8785c"))), path("M250 134C254 124 268 124 274 132L280 128L279 138C270 142 258 142 250 134Z", "#d8e8e8", stroke="#4a7a7c", sw=.8))
    number(k, "", 7, 82, 282, "#0f1816", 40, 58, 7.8)
    heading(k, "THE FIRST STATE", 146, "#0f1816", 25, 14.6)
    k.over(lab(158, 114, "MARINE MAMMAL & SEA TURTLE RESCUE & CONSERVATION", 6.4, "#0f2a26", 176, SANS, "700"))
    delaware(k, "#0f1816", y=138)
    holes(k)
    sticker(k, None, WHITE)
    rim(k)


@de("Migratory Shorebirds")
def shorebirds(k):
    k.face = k.lin([(0, "#8cc0dc"), (.24, "#b4d8e4"), (.26, "#2f6a9c"), (.42, "#3f7cac"), (.46, "#d8c49c"), (1, "#a88a5c")])
    k.add("".join(circle(8 + i * 10, 138 - (i * 7) % 12, 2.2, "#4f8a6c") for i in range(9)), "".join(path(f"M{230 + i * 12} 66C{232 + i * 12} 46 {238 + i * 12} 34 {246 + i * 10} 24", "none", stroke="#8a6a34", sw=1.4) + ellipse(246 + i * 10, 24, 2.4, 6, "#a4804a", rotate=30) for i in range(5)))
    r, b, d = "#c86a3c", "#8a7a68", "#3a2c20"
    k.add(path("M60 120V104M70 120V102", "none", stroke=d, sw=2), path("M34 28C42 20 56 24 58 36C60 46 72 52 88 60C104 68 118 78 126 84C108 92 88 102 68 104C46 104 28 92 26 70C26 56 28 38 34 28Z", b, stroke=d, sw=1.2), path("M34 28C42 20 54 24 56 36C56 46 58 58 58 74C58 90 62 100 68 104C46 104 28 92 26 70C26 56 28 38 34 28Z", r), path("M34 34L12 38L34 39Z", d), circle(42, 33, 2.2, INK), "".join(path(f"M{66 + i * 10} {62 + i * 5}q8 2 14 8M{66 + i * 9} {74 + i * 4}q8 2 14 8", "none", stroke="#e0d4c0", sw=1.4) for i in range(5)))
    big(k, n=6, x0=30, x1=268)
    heading(k, "SAVE SHOREBIRDS", 126, WHITE, 26, 12.6)
    delaware(k, WHITE)
    holes(k)
    sticker(k, "#6f6a64", INK)
    rim(k, "#d8cfc0")


@de("Plastic Free DE")
def plastic(k):
    k.face = k.lin([(0, "#2f8ad0"), (.3, "#1a4aa0"), (.7, "#102a6c"), (1, "#0a1a44")])
    k.add("".join(path(f"M{(i * 67) % 240 - 20} {8 + i * 4.6:.1f}q30 -5 60 0t60 0", "none", stroke="#5cb4e8", sw=1.1, opacity=.55) for i in range(30)))
    gr = "#4fd87c"
    k.add(state(18, 88, 50, gr), lab(36, 25, "zero", 13, WHITE, 25, "'Bradley Hand','Marker Felt',cursive", "700"), lab(37, 36, "waste", 13, WHITE, 32, "'Bradley Hand','Marker Felt',cursive", "700"))
    k.over(lab(33, 128, "FIRST", 11, "#8ff0f0", 34, WIDE, "900", stroke="#0a1a44", sw=1), lab(33, 139, "STATE", 11, "#8ff0f0", 40, WIDE, "900", stroke="#0a1a44", sw=1))
    pair(k, "PC", 36)
    big(k, n=6, x0=70, x1=268)
    heading(k, "RETHINK - REDUCE - REUSE -", 132, WHITE, 19, 8.8)
    heading(k, "REPAIR - REPURPOSE - RECYCLE", 150, WHITE, 29, 8.8)
    delaware(k, "#9ce8f4", x=140)
    k.over("".join(g(path("M-6 5L0 -6L3 -1M0 -6L-4 -4M3 -1L4 -5", "none", stroke=gr, sw=2), 219, 134, 1, rotate=a) for a in (0, 120, 240)))
    holes(k)
    sticker(k, None, WHITE)
    rim(k)


@de("Stop Child Abuse")
def child(k):
    navy, gold = "#1a2342", "#b8955c"
    k.face = gold
    k.add(rect(6, 5, 288, 140, navy, rx=8))
    k.add(lab(49, 44, "STOP", 14, WHITE, 60, ROUND, "700"), lab(49, 68, "CHILD", 21, gold, 62, "'Marker Felt','Chalkboard SE',cursive", "700"), lab(49, 88, "ABUSE", 15, WHITE, 62, ROUND, "700"), lab(49, 97, "SEE THE SIGNS,", 6, WHITE, 62, SANS, "400"), lab(49, 104.6, "MAKE THE CALL.", 6, WHITE, 62, SANS, "400"))
    k.over(lab(55, 115, "iseethesigns.delaware.gov", 7.6, gold, 92, SANS, "400"))
    number(k, "", 6, 95, 282, gold, 38, 62, 8)
    k.over(lab(148, 27, "DELAWARE", 18, gold, 130, WIDE, "900"))
    heading(k, "1-800-292-9582", 150, gold, 137, 14.6, 150)
    holes(k)
    sticker(k, gold, navy)


@de("Suicide Prevention, Awareness & Support")
def suicide(k):
    k.face = k.lin([(0, "#1f56b0"), (.5, "#2a86b0"), (1, "#4fb49c")], 0, 0, 1, .4)
    for x in (30, 270):
        k.add(circle(x, 21, 8, "none", stroke=WHITE, sw=4), "".join(g(rect(-1.6, -10.4, 3.2, 5, "#2a78b0"), x, 21, 1, rotate=a) for a in (45, 135, 225, 315)))
    big(k, x0=14, x1=286)
    heading(k, "American Foundation", 118, WHITE, 19, 11)
    heading(k, "for Suicide Prevention", 126, WHITE, 31, 11)
    delaware(k, WHITE)
    holes(k)
    sticker(k, None, WHITE)
    rim(k)


def flower(x, y, r, c, mid="#7a4a1c", n=10):
    return "".join(g(ellipse(0, -r * .62, r * .2, r * .42, c), x, y, 1, rotate=round(i * 360 / n, 1)) for i in range(n)) + circle(x, y, r * .28, mid)


def butterfly(x, y, s, c="#e87a1c", rot=0):
    w = path("M0 0C6 -14 20 -18 22 -10C24 -2 12 3 0 3ZM0 3C10 4 18 8 14 15C8 20 1 10 0 5Z", c, stroke=INK, sw=1.8) + path("M4 -2L18 -10M4 1L18 -4M3 6L12 12", "none", stroke=INK, sw=.9)
    return g(w + g(w, 0, 0, -1, 1) + ellipse(0, 2, 1.4, 8, INK), x, y, s, rotate=rot)


@de("Support Pollinators")
def pollinators(k):
    k.face = k.rad([(0, "#9ccc5c"), (.6, "#6a9a3c"), (1, "#456a2c")])
    k.add("".join(path(f"M{x} 150C{x + 4} {130} {x - 4} {110} {x + 2} {y}", "none", stroke="#3a6a2c", sw=1.6) for x, y in ((14, 70), (36, 100), (68, 124), (232, 124), (262, 96), (286, 66))))
    k.add(flower(14, 66, 13, "#e08ac0"), flower(40, 100, 11, "#e8a4d0"), flower(16, 112, 14, "#c86ab0"), flower(66, 128, 17, "#f0cc2c"), flower(236, 128, 13, "#a06ac8"), flower(262, 98, 11, "#c890d8"), flower(286, 66, 12, "#e8a4d0"), butterfly(30, 88, .9, rot=-24), butterfly(226, 112, .62, rot=20))
    k.add(g(ellipse(0, 0, 9, 6, "#e8b82c", rotate=-20) + path("M-6 -4L-3 6M-1 -6L2 5M4 -7L6 2", "none", stroke=INK, sw=1.8) + ellipse(-2, -9, 7, 3.6, "#e4eef0", rotate=30), 276, 26, 1), g(path("M-14 4C-6 -4 6 -6 12 -2L30 -5L13 2C8 8 -2 9 -10 8L-20 14Z", "#3f8a5c") + path("M-2 -2C-8 -16 -18 -20 -24 -18C-20 -8 -12 0 -4 4Z", "#8ab49c") + path("M10 0C8 6 2 8 0 8L6 1Z", "#c8303c") + circle(10, -2, 1, INK), 34, 26, .9))
    big(k, n=6, x0=24, x1=270)
    heading(k, "SUPPORT POLLINATORS", 148, WHITE, 21, 12.6)
    heading(k, "PLANT NATIVE SPECIES", 104, WHITE, 115, 8.6)
    delaware(k, WHITE, w=138)
    holes(k)
    sticker(k, None, WHITE)
    rim(k, "#7aa04c", "#456a2c")


@de("University of Delaware Athletics")
def ud(k):
    k.face = k.lin([(0, "#f4dc8c"), (.14, "#fdf8e4"), (.3, "#b4d4f8"), (.55, "#2f6ae8"), (1, "#0f3cc8")], 0, 0, 1, 0)
    k.add(circle(34, 74, 22, "#0f3cc8", stroke="#f0c42c", sw=3), lab(34, 82, "UD", 23, "#f0c42c", 30, "Georgia,serif", "700"))
    number(k, "", 7, 68, 286, WHITE, 42, 62, 8)
    k.over(lab(152, 29, "DELAWARE", 19, WHITE, 78, "Impact,'Arial Black',sans-serif", "400", style="italic", stroke="#0f3cc8", sw=1.4), lab(152, 137, "BLUE HENS", 19, WHITE, 76, "Impact,'Arial Black',sans-serif", "400", style="italic", stroke="#0f3cc8", sw=1.4))
    holes(k)
    sticker(k, None, WHITE)
    rim(k)


@de("William Penn High School")
def penn(k):
    k.face = "#d81c1c"
    k.add(path("M214 0H300V150H92Z", "#0f0f12"))
    k.add(path("M10 118C24 112 32 108 34 98C36 92 58 92 60 98C62 108 70 112 84 118C62 126 32 126 10 118Z", INK, stroke=WHITE, sw=1.6), path("M34 108Q47 113 60 108", "none", stroke=WHITE, sw=2.4), lab(47, 139, "PENN", 13, WHITE, 40, "Impact,'Arial Black',sans-serif", "400"))
    big(k, x0=22, x1=276)
    k.over(lab(152, 28, "WILLIAM PENN HIGH SCHOOL", 19, WHITE, 164, "Impact,'Arial Black',sans-serif", "400"))
    delaware(k, WHITE, x=156)
    holes(k)
    sticker(k, None, WHITE)
    rim(k)


@de("Delaware State Fair")
def fair(k):
    k.face = "#2848a4"
    y, r = "#f0a83c", "#d8342c"
    k.add(circle(52, 74, 36, "#5a6ab4", opacity=.45), "".join(g(path("M-2 -14L0 -32L2 -14Z", y), 50, 66, 1, rotate=a) for a in range(-80, 81, 20)), path("M26 66A24 24 0 0 1 74 66Z", r, stroke=y, sw=1.4), "".join(path(f"M50 66L{50 + 23 * math.sin(math.radians(a)):.1f} {66 - 23 * math.cos(math.radians(a)):.1f}", "none", stroke=y, sw=1) for a in (-54, -27, 0, 27, 54)), rect(16, 68, 68, 12, "#1a2a6c", stroke=y, sw=1), lab(50, 77.6, "STATE FAIR", 9, WHITE, 56, ROUND, "700"), rect(24, 82, 52, 9, r), lab(50, 89, "CENTENNIAL", 6.4, WHITE, 42, SANS, "700"), lab(50, 102, "DELAWARE", 9, y, 46, ROUND, "700"))
    for i, c in enumerate("SF"):
        k.over(dies.run(c, 98, 38 + i * 38, 25, 34, 6.4, 25, "#d4dcf0"))
    number(k, "", 4, 136, 280, WHITE, 40, 64, 8.4)
    k.over(lab(152, 29, "DELAWARE", 18, WHITE, 130, WIDE, "900"))
    heading(k, "State Fair", 88, WHITE, 136, 18)
    holes(k)
    sticker(k, None, WHITE)
    rim(k, "#d8dce8")


def arms(cx, cy, h):
    """The arms of Delaware, simplified: a farmer and a rifleman beside the shield, a ship above, the motto below."""
    s, gr = "#e0a878", "#2f7a34"
    shield = path("M-15 -14C-8 -18 8 -18 15 -14V8C15 18 6 23 0 26C-6 23 -15 18 -15 8Z", WHITE, stroke="#c8902c", sw=2.4) + path("M-14 -14C-8 -17 8 -17 14 -14V-6H-14Z", "#f0b43c") + path("M-10 -6V-13M-7 -6V-13M6 -6L7 -14L10 -6", "none", stroke=gr, sw=2) + rect(-14, -5, 28, 7, "#6fb4e0") + path("M-14 12H14C13 18 6 22 0 25C-6 22 -13 18 -14 12Z", gr) + path("M-8 13V7C-8 4 -4 4 0 4C4 4 7 3 9 5L11 8L8 9V13H6V9H-5V13Z", "#4a2c18")
    ship = path("M-11 -23H11L8 -18H-8Z", "#5a3a20") + path("M-6 -24V-36M0 -24V-39M6 -24V-36", "none", stroke="#5a3a20", sw=.9) + "".join(path(f"M{x - 2.6} {y}Q{x + 1} {y + 3} {x - 2.6} {y + 7}H{x + 3}V{y}Z", "#f4f2e8", stroke="#8a8474", sw=.4) for x, y in ((-6, -34), (0, -37), (6, -34), (-6, -29), (0, -29.4), (6, -29)))
    def man(x, coat, legs, hat, tool):
        return g(path("M-4 26L-3 6H4L5 26H1.4L.6 12L-.6 26Z", legs) + path("M-5 -10H5L6 7H-5.6Z", coat) + path("M-5 -9L-9 2L-6 3L-3 -4M5 -9L9 1L6 3L3 -4", coat) + circle(0, -14, 3.6, s) + path("M-6.4 -16H6.4L4 -18L3 -21H-3L-4 -18Z", hat) + tool, x, 0)
    left = man(-28, "#a82c3c", "#a49a84", "#6a4a2c", path("M-9 -14V26M-13 -13L-7 -17", "none", stroke="#5a3a20", sw=1.4))
    right = man(28, gr, "#2a6a30", "#3a4a24", path("M9 -10L6 26", "none", stroke="#3a2a1c", sw=1.6))
    motto = path("M-36 27C-20 38 20 38 36 27L38 33C20 44 -20 44 -38 33Z", "#f4f0e4", stroke="#c8303c", sw=.9) + ins.arc_text("LIBERTY AND INDEPENDENCE", 80, 180, 4.2, "#c8303c", cx=0, cy=-41, family=SANS, weight="700", span=40, inside=True)
    return g(shield + ship + left + right + motto, cx, cy, round(h / 82, 3))
