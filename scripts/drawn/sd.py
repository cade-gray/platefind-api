"""South Dakota's plates, drawn against the Dept. of Revenue's plate pages
(dor.sd.gov, Dec 2026); references are in reference-images/south-dakota/. All
carry the brushed South Dakota wordmark; `plate()` draws the white sheet, `sky()`
the blue service sheet with Mount Rushmore along the foot."""

import math

import medals
from greatlakes import INK, NARROW, WHITE, WIDE, ring, rows, seal, spread
from insignia import arc_text, minuteman, wave
from kit import BRUSH, OLDSERIF, SANS, circle, drawn, ellipse, g, line, path, poly, rect, star
from lettering import lab
from newengland import clip

RED, BLUE = "#c81f2b", "#23409a"
CAPS = "'DIN Condensed','Oswald','Arial Narrow','Helvetica Neue',Arial,sans-serif"


def sodak(design):
    return drawn("South Dakota", design)


def mark(k, c, x=150, y=27, w=112, edge=None):
    """The wordmark: brushed letters over a quick underline."""
    s = w / 112
    k.over(g(lab(0, 0, "SouthDakota", 28, c, 108, BRUSH, "700", style="italic", stroke=edge, sw=1.6 if edge else None) +
             path("M-14 7.6C8 4.4 30 3 60 2.4C36 4.4 12 6.4 -2 9.6C-8 10.4 -12 9 -14 7.6Z", c) + path("M-56 -3C-54 3 -46 4 -40 0", "none", stroke=c, sw=1.8, cap="round"), x, y, round(s, 3)))


def holes(k, y0=16, y1=134, c=WHITE):
    k.over("".join(circle(x, y, 3.6, c, stroke="#7d828a", sw=.7) for x in (61, 239) for y in (y0, y1)))


def sticker(k, c=INK, x=252, y=117, fill=WHITE):
    k.over(rect(x, y, 34, 22, fill, rx=1.6, stroke=c, sw=1), rows(x + 17, ("PLACE", y + 7.4, 5.4, 15), ("STICKER", y + 13.4, 5.4, 20), ("HERE", y + 19.4, 5.4, 12), fill=c, family=NARROW))


def digits(k, chars, x0, x1, c, y=39, h=66, s=9.4, **kw):
    spread(k, chars, x0, x1, y, h, s, c, .82, **kw)


def rushmore(c="#ffffff", dk="#aab4c0", o=1):
    """The four heads of Mount Rushmore, 104 wide and 34 tall."""
    face = "M1 16C-1 6 5 0 12 0C19 0 23 5 22 11L21.4 14L25 21L21.6 22.4L22 25L20.6 26.4L21 30C17 33 12 32 8 29C4 26 2 21 1 16Z"
    shade = "M13 11.6C15 10.4 17 10.6 19 11.8M14.4 14.4L18.4 14.8M16 25.4L21 25M12 22C12 26 14 29 17 30.6M1.6 12C5 12 7 8 8 4M4 20C7 19 8 14 8 11"
    out = path("M0 38C2 24 4 14 14 10C24 2 40 6 50 6C64 6 80 4 92 12C100 18 106 28 110 38Z", c, stroke=dk, sw=.7)
    for x, y, s, extra in ((4, 0, 1, "M0 16C-3 20 -2 26 2 29"), (30, 5, .92, "M1 10C-3 14 -2 22 2 26"), (55, 10, .82, "M14 14A3 3 0 1 0 20 14M16 22L23 22"), (76, 5, .95, "M8 24C10 32 16 36 21 32L20 26M2 8C0 14 0 20 4 24")):
        out += g(path(face, c, stroke=dk, sw=1) + path(shade + extra, "none", stroke=dk, sw=1.1, cap="round"), x, y, s)
    return g(out, opacity=o)


# ------------------------------------------------------------------ white sheet

def plate(design, art=None, head=BLUE, ink=RED, chars=None, x0=108, x1=246, words="", wc=None, wy=134, ws=15, ww=None, box=INK, more=None, n=4, hx=150, fam=CAPS, style=None, weight="700", mid=151):
    @sodak(design)
    def paint(k):
        k.face = "#fdfdfd"
        if art:
            k.add(art(k) if callable(art) else art)
        mark(k, head, hx)
        digits(k, chars or k.number(n), x0, x1, ink)
        if words:
            k.over(lab(mid, wy, words, ws, wc or ink, ww, fam, weight, style=style))
        holes(k)
        if box:
            sticker(k, box)
        if more:
            more(k)
    return paint


def maltese(cx, cy, s, words=("FIRE", "RESCUE")):
    """The fire service cross with axe, hook and helmet on a tan disc; 70 across."""
    r, gold = "#d8232b", "#d9c088"
    arm = path("M-17 -34C-8 -37 8 -37 17 -34L9.6 -17H-9.6Z", r, stroke=INK, sw=1.2, join="round")
    o = "".join(g(arm, rotate=a) for a in (0, 90, 180, 270)) + circle(0, 0, 25.4, r, stroke=INK, sw=1) + circle(0, 0, 18.6, gold, stroke=INK, sw=1)
    o += path("M-12 12L11 -13M12 12L-10 -13", "none", stroke="#5a5d62", sw=2.4, cap="round") + path("M6 -16L15 -11L12 -5L8 -9Z", "#c9ccd1", stroke=INK, sw=.7) + path("M-8 -15L-15 -12L-13 -8", "none", stroke="#5a5d62", sw=2)
    o += path("M-10 3C-9 -7 7 -8 9 1L14 5C6 8 -6 8 -14 6Z", r, stroke=INK, sw=.8) + rect(-1.4, -16, 2.8, 32, "#8d9096", stroke=INK, sw=.4)
    o += arc_text(words[0], 26.8, 0, 7, WHITE, family=SANS, span=42) + arc_text(words[1], 25.6, 180, 5.4, WHITE, family=SANS, inside=True, span=46)
    o += rect(-32.6, -4.4, 4.4, 8.8, WHITE, rx=1) + rect(-34, -1.4, 7.2, 2.2, WHITE) + "".join(g(rect(-1.2, -4.6, 2.4, 9.2, WHITE), 30.4, 0, rotate=a) for a in (0, 60, 120))
    return g(o, cx, cy, s)


def fire(k):
    flames = lambda y0, y1: clip(k, rect(0, y0, 300, y1 - y0, "#a81d17") + "".join(path(f"M{x} {y1 + 4}C{x - 12} {y1 - 14} {x + 8} {y1 - 18} {x - 2} {y0 - 2}C{x + 16} {y0 + 12} {x + 12} {y1 - 12} {x + 22} {y1 + 4}Z", c, opacity=o)
                                                                                           for i, x in enumerate(range(-8, 306, 17)) for c, o in ((("#e2571f", .62), ("#d43a1c", .7), ("#f08a2c", .5))[i % 3],)), f"M0 {y0}H300V{y1}H0Z")
    return flames(0, 36) + flames(116, 150) + maltese(48, 76, 1.02)


@sodak("Firefighter")
def firefighter(k):
    k.face = "#fdfdfd"
    k.add(fire(k))
    mark(k, WHITE, 144, edge=INK)
    k.over(rows(108, ("F", 70, 34, 13), ("F", 103, 34, 13)))
    digits(k, k.number(4), 142, 278, INK)
    k.over(lab(148, 137, "FIREFIGHTER", 18, WHITE, 152, SANS, "900", stroke="#5a100c", sw=1))
    holes(k)
    sticker(k, "#f0b9a8", 254, 122, "none")


plate("Retired Firefighter", lambda k: rect(6, 6, 288, 138, "none", rx=9, stroke=RED, sw=3) + maltese(46, 78, .98) + rows(115, ("R", 71, 34, 15), ("F", 105, 34, 13)),
      RED, INK, None, 140, 288, "Retired Firefighter", RED, 136, 18, 134, fam=OLDSERIF, style="italic", more=None)


@sodak("EMS")
def ems(k):
    k.face = "#fdfdfd"
    k.add(path("M10 142C60 112 120 112 150 112C190 112 250 122 288 142Z", BLUE), path("M10 142C60 112 120 112 150 112C190 112 250 122 288 142", "none", stroke=WHITE, sw=.6))
    arms = "".join(f"M{75 + a * x - b * y:.1f} {74 + b * x + a * y:.1f}" + "".join(f"L{75 + a * p - b * q:.1f} {74 + b * p + a * q:.1f}" for p, q in ((9, -34), (9, 34), (-9, 34))) + "Z" for t in (0, 60, 120) for a, b in ((math.cos(math.radians(t)), math.sin(math.radians(t))),) for x, y in ((-9, -34),))
    k.add(clip(k, rect(40, 38, 70, 72, WHITE) + wave(38, 42, 74, 66, .08, .4, 1, red="#b3202b", blue="#1d2a55"), arms), path(arms, "none", stroke="#8a8f9c", sw=.5))
    k.add(rect(74, 44, 2.2, 60, WHITE, stroke=INK, sw=.5), path("M76 50C66 50 67 60 75 62C84 65 84 73 75 76C67 79 68 86 75 89C80 91 79 97 75 100", "none", stroke=INK, sw=3.6), path("M76 50C66 50 67 60 75 62C84 65 84 73 75 76C67 79 68 86 75 89C80 91 79 97 75 100", "none", stroke=WHITE, sw=2.2))
    k.over(rows(32, ("E", 50, 38, 15), ("M", 86, 38, 16), ("S", 122, 38, 16), family=CAPS))
    mark(k, BLUE)
    digits(k, k.number(4), 114, 262, INK)
    holes(k)
    sticker(k)


@sodak("Amateur Radio")
def radio(k):
    k.face = k.lin([(0, "#5cb6e4"), (.35, "#a9d8f0"), (.8, "#e6f3f8"), (1, "#eef5f8")])
    k.add("".join(ellipse(x, y, w, 5, WHITE, opacity=.4) for x, y, w in ((44, 34, 40), (240, 52, 46), (180, 30, 30), (110, 92, 60))))
    k.add(path("M0 150V146C24 142 44 132 66 126C80 118 96 112 108 114L150 116L190 112C220 110 236 118 252 124C274 128 290 134 300 138V150Z", "#b3a892"), g(rushmore("#cfc6b4", "#7c7361"), 66, 111, 1.55, 1.18))
    k.add(path("M8 148L40 136L58 146M210 146L236 130L262 142L288 136M108 150L120 140L146 148", "none", stroke="#847a66", sw=1.6))
    mark(k, BLUE)
    spread(k, "KD0SDR", 60, 240, 40, 66, 9.4, INK, .82)
    k.over(lab(150, 139, "GREAT FACES. GREAT PLACES.", 12, BLUE, 158, CAPS, "700", stroke="#e9e4d8", sw=1.4))
    holes(k)
    sticker(k)


@sodak("Habitat Conservation")
def habitat(k):
    k.face = k.lin([(0, "#8fb2c4"), (.3, "#c9dade"), (.55, "#e6e8d8"), (.7, "#b9b264"), (1, "#8d8a34")])
    k.add(ellipse(70, 44, 70, 9, WHITE, opacity=.45), ellipse(230, 34, 60, 8, WHITE, opacity=.35))
    blades = ["", "", ""]
    for i in range(330):
        x = (i * 185.41) % 300
        h = 26 + (i * 13) % 44
        lean = (i * 7) % 11 - 5
        blades[i % 3] += f"M{x:.0f} 150Q{x + lean * .3:.1f} {150 - h * .6:.0f} {x + lean:.0f} {150 - h - (14 if x < 90 else 0)}"
    k.add(*(path(d, "none", stroke=c, sw=w) for d, c, w in zip(blades, ("#6f7d2c", "#a8a243", "#4f6a26"), (1.2, 1, 1))))
    k.add("".join(ellipse(x, y, 1.1, 5, "#c2a45a", rotate=8) for x, y in ((14, 74), (30, 68), (47, 78), (63, 70), (84, 80), (278, 78), (291, 72))))
    mark(k, INK, 150, 27, 86)
    digits(k, "Z" + k.number(4), 95, 285, INK)
    k.over(lab(150, 139, "HABITAT CONSERVATION", 13.4, INK, 152, CAPS, "500"))
    holes(k)
    sticker(k, INK, fill="none")


@sodak("Dignity Sculpture")
def dignity(k):
    k.face = k.lin([(0, "#2f62cf"), (.5, "#4f8ae4"), (.85, "#a9c9f2"), (1, "#c3d8f4")])
    k.add(path("M160 128L225 120L222 150H150Z", "#3a4048"))
    st, dk, hi = "#bfc3c0", "#4c5258", "#eceeea"
    k.add(path("M6 150C8 134 14 124 28 116L46 106L78 110L104 122L170 124L186 134L180 150Z", st), path("M96 122L118 150M128 123L152 150M60 116L74 150M34 118L30 150", "none", stroke=dk, sw=2.2), path("M100 126L176 128M108 138L180 138", "none", stroke=hi, sw=2))
    k.add(path("M22 26C28 12 50 10 58 24C62 32 61 40 60 46C62 52 60 58 57 62C56 72 50 80 42 82C32 82 25 72 23 62C18 52 18 36 22 26Z", st, stroke=dk, sw=1), path("M30 78L28 104L44 116L58 106L54 74Z", "#a8adab"))
    k.add(path("M22 28C28 12 50 10 58 24C52 20 48 20 44 22C34 24 28 34 26 46C26 60 24 66 20 72C16 58 16 40 22 28Z", "#8c9290"), path("M24 60C18 74 18 92 22 108M57 60C62 74 58 92 60 108", "none", stroke=dk, sw=6, cap="round"), path("M24 60C18 74 18 92 22 108M57 60C62 74 58 92 60 108", "none", stroke="#7e8583", sw=3.4, cap="round"))
    k.add(path("M31 42C34 40 37 40 40 42M46 42C49 40 53 40 56 42", "none", stroke=dk, sw=2, cap="round"), path("M43 40C44 48 47 52 46 56L41 57", "none", stroke=dk, sw=1.5), path("M36 66C40 64 46 64 50 66", "none", stroke=dk, sw=2, cap="round"), path("M32 48C34 56 34 62 37 72", "none", stroke=hi, sw=2.4, cap="round", opacity=.7))
    mark(k, "#b3202c", 152, 29, 134, "#3a1a2a")
    digits(k, "Y" + k.number(4), 96, 280, "#1f35d6", 43, 66)
    k.over(lab(148, 141, "Great Faces. Great Places.", 13, "#c5283a", 114, BRUSH, "700", style="italic", stroke=WHITE, sw=.8))
    sticker(k, "#3f5fa8", fill="none")


# ------------------------------------------------------------------ tribal sheets: the emblem, four figures and the name below

def arrow_ring(n, r, body):
    return "".join(g(body, rotate=i * 360 / n) for i in range(n))


def tipi(x, y, s, c=RED):
    return g(path("M0 -6L6 6H-6Z", WHITE, stroke=c, sw=1.4, join="round") + path("M0 -6L-2 -9M0 -6L2 -9", "none", stroke=c, sw=1) + path("M0 1L1.8 6H-1.8Z", c), x, y, s)


def cheyenne():
    """A rainbow of eagle feathers over a small thunderbird."""
    o = "".join(path(f"M{-34 + i} {4 - i * .3}A{34 - i * 1.6:.1f} {24 - i * 1.6:.1f} 0 0 1 {34 - i} {4 - i * .3}", "none", stroke=c, sw=4) for i, c in ((0, INK), (3.4, "#2f55b4"), (6.8, "#d8322c"), (10.2, "#f2b62a"), (13.6, "#f4f08a"), (17, "#8fd44a")))
    o += "".join(g(path("M-2 0H2L1.4 9L0 12L-1.4 9Z", WHITE, stroke=INK, sw=.8) + path("M-1.4 8L0 12L1.4 8Z", INK), x, y, 1, rotate=r) for x, y, r in ((-34, 3, 6), (-28, 2, 2), (28, 2, -2), (34, 3, -6)))
    o += "".join(line(0, 2, x, y, c, 2.6) for x, y, c in ((-15, -6, "#f2d22a"), (-8, -11, "#5cb23a"), (0, -13, "#f2d22a"), (8, -11, "#5cb23a"), (15, -6, "#f2d22a")))
    return o + star(0, 5, 6.4, "#2d3238", points=6) + circle(0, 13, 4.6, "#3ea04a", stroke=INK, sw=.6) + path("M-5 20H5", "none", stroke=INK, sw=2)


def crow_creek():
    o = ring(0, 0, 33, "#f4d51f", "#4fb4dc", INK, "CROW CREEK SIOUX TRIBE", "GREAT 1863 SEAL", 21, 6.4, rim=INK, sw=1.4)
    return o + "".join(g(line(0, 0, 0, 20, INK, 1.8) + path("M-3 14L0 21L3 14Z", INK), rotate=a) for a in (0, 60, 120, 180, 240, 300)) + poly([(-19, 6), (0, -2), (19, 6), (0, 20)], WHITE, .5) + circle(0, 0, 3.4, "#2d3238")


def lower_brule():
    o = "".join(path(f"M{33 * math.cos(a):.1f} {33 * math.sin(a):.1f}A33 33 0 0 1 {33 * math.cos(a + 1.5):.1f} {33 * math.sin(a + 1.5):.1f}L{26 * math.cos(a + 1.5):.1f} {26 * math.sin(a + 1.5):.1f}A26 26 0 0 0 {26 * math.cos(a):.1f} {26 * math.sin(a):.1f}Z", c, stroke=INK, sw=.8)
                for a, c in ((-math.pi / 2 + .03, "#cf2430"), (.03, "#f2d322"), (math.pi / 2 + .03, WHITE), (math.pi + .03, INK)))
    o += circle(0, 0, 24, "#3f8fc6", stroke=INK, sw=.8) + arc_text("KUL WICASA OYATE", 27.4, 0, 6.4, WHITE, span=150, family=SANS)
    o += path("M-13 -12C-8 -18 -4 -10 0 -15C4 -10 8 -18 13 -12L11 6L14 14H-14L-11 6Z", "#a4703c", stroke=INK, sw=.8) + path("M0 -8L9 14H-9Z", WHITE, stroke=INK, sw=.9) + path("M0 4L3 14H-3Z", INK) + path("M-6 4H6", "none", stroke="#cf2430", sw=1.4)
    return o + path("M-20 -2L-17 4M20 -2L17 4", "none", stroke=WHITE, sw=1.8)


def flandreau():
    """A water bird in a hoop, its tail a fan of blue and yellow, over a red pipe."""
    o = path("M-37 -34L32 30", "none", stroke=INK, sw=6.4) + path("M-37 -34L32 30", "none", stroke="#8a3b2a", sw=4) + path("M24 30L36 24L38 34L28 38Z", "#a8402c", stroke=INK, sw=1)
    o += "".join(line(12 + 4 * math.cos(a), -4 + 4 * math.sin(a), 12 + 26 * math.cos(a), -4 + 26 * math.sin(a), c, 4.4, cap="butt") for i, a in enumerate((-1.75, -1.4, -1.05, -.7, -.35, 0, .35, .7)) for c in (("#5fc6d8", "#f2e23a")[i % 2],))
    o += path("M22 -34C42 -26 46 8 34 26", "none", stroke=INK, sw=2.2) + path("M-24 -4C-14 -20 6 -22 18 -8C24 2 16 18 0 20C-8 20 -14 14 -18 6L-30 2Z", "#fdfdfd", stroke=INK, sw=1.6, join="round")
    o += path("M-12 6C-2 10 12 6 18 -6C22 8 10 20 -2 19C-8 18 -10 12 -12 6Z", "#f2e23a", stroke=INK, sw=1.2) + path("M-22 -5C-12 -16 6 -18 14 -8C4 -12 -8 -8 -22 -5Z", "#5fc6d8", stroke=INK, sw=1) + circle(-17, 0, 1.4, INK)
    o += path("M-6 34C2 26 10 28 16 34C8 32 2 38 -6 34Z", INK) + arc_text("FLANDREAU SANTEE", 40, 246, 5.4, INK, span=74, family=SANS)
    return o


def oglala():
    return rect(-35, -26, 70, 52, "#cf2430", stroke=BLUE, sw=2.4) + arrow_ring(9, 0, path("M0 -11L-4.4 -18L0 -23L4.4 -18Z", WHITE) + path("M-3 -11H3", "none", stroke=WHITE, sw=1.6)) + circle(0, 0, 10.4, "none", stroke=WHITE, sw=1.4)


def rosebud():
    b = "#3fb0dc"
    o = rect(-48, -25, 96, 50, WHITE, stroke=RED, sw=2) + rect(-46, -23, 92, 46, "none", stroke=RED, sw=1) + "".join(circle(31 * math.cos(i * math.pi / 10), 19 * math.sin(i * math.pi / 10), 3.1, "none", stroke=RED, sw=1.6) for i in range(20))
    o += path("M-17 0L0 -12L17 0L0 12Z", "none", stroke=b, sw=1.6) + path("M-10 0L0 -7L10 0L0 7Z", b) + path("M-4 0L0 -3L4 0L0 3Z", RED)
    return o + lab(0, -27.6, "SICANGU OYATE", 7.4, b, 74, OLDSERIF, "900") + lab(0, 32.6, "A SOVEREIGN NATION", 7.4, b, 98, OLDSERIF, "900")


def sisseton():
    return path("M-29 -36L31 -28C30 -20 26 -12 18 -4L0 36Z", "#36b4e0") + "".join(tipi(x, y, .62) for x, y in ((-15, -24), (2, -23), (18, -20), (-8, -10), (6, -8), (-3, 4), (4, 14)))


def standing_rock():
    b = "#3fb0dc"
    o = ring(0, 0, 34, WHITE, b, RED, "STANDING ROCK SIOUX TRIBE", "JULY 1873", 25, 5.6, rim=RED, sw=1.6)
    return o + arrow_ring(8, 0, path("M-6 -12L0 -23L6 -12Z", WHITE, stroke=RED, sw=.8)) + circle(0, 0, 12.6, RED) + circle(0, 0, 9.6, "#f2d322") + path("M-4 6V-1L-2 -6H2L4 -1V6Z", RED)


def yankton():
    y = "#f2de1c"
    o = "".join(line(0, -30, x, -48, INK, 1) for x in (-10, -5, 0, 5, 10)) + rect(-47, -32, 94, 64, RED)
    o += path("M-46 -31H-32L-20 -14L-6 -31H1L-14 -4V31H-38L-46 20V12L-31 -6Z", y) + path("M8 -20H44V-12H16V-4H44V20H8V12H36V4H8Z", y)
    return o + "".join(rect(x, yy, w, 2.6, INK) for x, yy, w in ((12, -17.4, 26), (18, -1.6, 24), (12, 14.6, 20))) + path("M4 25C12 22 18 28 26 25S38 26 44 25", "none", stroke=y, sw=2)


TRIBES = {
    "Cheyenne River Sioux Tribe": (cheyenne, 48, 68, 1.08), "Crow Creek Sioux Tribe": (crow_creek, 54, 64, 1.02), "Lower Brule Sioux Tribe": (lower_brule, 55, 67, 1.04), "Flandreau Santee Sioux Tribe": (flandreau, 49, 67, .98),
    "Oglala Lakota Sioux Tribe": (oglala, 58, 70, 1), "Rosebud Sioux Tribe": (rosebud, 54, 70, .98), "Sisseton-Wahpeton Sioux Tribe": (sisseton, 48, 67, 1), "Standing Rock Sioux Tribe": (standing_rock, 55, 67, 1), "Yankton Sioux Tribe": (yankton, 54, 70, 1),
}
SMALL = {"Cheyenne River Sioux Tribe", "Oglala Lakota Sioux Tribe"}
for name, (art, ax, ay, sc) in TRIBES.items():
    low = name.upper().replace("-", " ")
    if name in SMALL:
        plate(name, g(art(), ax, ay, sc), RED, RED, None, 116 if name[0] == "O" else 110, 262, low, None, 124, 15, 176, mid=148, box=INK if name[0] == "O" else None)
    else:
        plate(name, g(art(), ax, ay, sc), RED, RED, None, 122, 262, low, None, 127, 25, min(292, 13.6 * len(low)), box=None, mid=150)
for name in ("Cheyenne River Sioux Tribe", "Crow Creek Sioux Tribe", "Flandreau Santee Sioux Tribe", "Lower Brule Sioux Tribe", "Oglala Lakota Sioux Tribe", "Rosebud Sioux Tribe", "Sisseton-Wahpeton Sioux Tribe", "Standing Rock Sioux Tribe"):
    art, ax, ay, sc = TRIBES[name]
    low = "SISSETON WAHPETON OYATE" if name[:3] == "Sis" else name.upper()
    side = "".join(lab(13, 36 + i * 13.4, ch, 13, RED, 5.6, CAPS, "700") for i, ch in enumerate("VETERAN"))
    plate(name + " Veteran", side + g(art(), 62, 70, round(sc * .92, 3)), RED, RED, None, 122, 264, low, None, 125, 14.5, min(182, 7.4 * len(low)), mid=150)


# ------------------------------------------------------------------ the blue service sheet

def sky(design, art, words, chars=None, ww=80, x0=102, x1=276, wx=196, wc=BLUE, deep=False, n=4, tail="A", more=None):
    @sodak(design)
    def paint(k):
        k.face = k.lin([(0, "#1f8fd4" if deep else "#4aa9dc"), (.38, "#5fb3e2" if deep else "#8cc8e8"), (.76, "#f4fafd"), (1, "#ffffff")])
        k.add(rect(0, 120, 126, 26, k.lin([(0, "#cfd3d8"), (1, "#e9ebee")])), g(rushmore("#ffffff", "#b3bac2"), 64, 118, .62, .8), path("M4 146H296", "none", stroke=BLUE, sw=2), rect(3, 3, 294, 144, "none", rx=9, stroke=BLUE, sw=2.6))
        k.add(art(k) if callable(art) else art)
        mark(k, RED, 153, 27, 122, INK if deep else None)
        digits(k, chars or k.number(n) + tail, x0, x1, BLUE)
        k.over(lab(wx, 137, words, 20, wc, ww, CAPS, "700"))
        holes(k)
        sticker(k, "#c8303a", 258, 118)
        if more:
            more(k)
    return paint


BRANCH = {"Air Force": "air", "Army": "army", "Coast Guard": "coast", "Marine": "marine", "Navy": "navy"}
for b, kind in BRANCH.items():
    sky(b + " Veteran", seal(kind, 49, 68, 37), "VETERAN", ww=86, wx=188)
    sky(b + " Woman Veteran", seal(kind, 49, 68, 37), "WOMAN VETERAN", ww=112, wx=178, deep=True, x0=98)
    sky(b + " Active Duty", seal(kind, 49, 68, 37), "ACTIVE DUTY", ww=112, wx=180, tail="E")


def space(design, words, ww, tail="A", ink="#2f2c2e"):
    @sodak(design)
    def paint(k):
        k.face = k.lin([(0, "#a5d3ec"), (.3, "#cfe8f4"), (.6, "#fbfdfe"), (1, "#ffffff")])
        delta = path("M0 -24L15 20L0 10L-15 20Z", "#3d3b3f") + path("M0 -15L8.4 11L0 5.4L-8.4 11Z", WHITE) + path("M0 -12L6.4 8L0 3.6L-6.4 8Z", ink) + star(0, 0, 3, WHITE, .3, points=4)
        k.add(rect(5, 5, 290, 140, "none", rx=9, stroke=ink, sw=2.6), g(delta, 48, 78), rows(48, ("UNITED STATES", 106, 3.8, 34), ("SPACE FORCE", 113, 7, 50), fill="#8a8d93", family=SANS, weight="400"))
        mark(k, BLUE, 150, 28, 122)
        digits(k, k.number(4) + tail, 96, 280, ink)
        k.over(lab(150, 129, words, 17, BLUE, ww, CAPS, "700"))
        holes(k)
        sticker(k, ink, 256, 118)
    return paint


space("Space Force Veteran", "VETERAN", 62)
space("Space Force Woman Veteran", "WOMAN VETERAN", 96, ink="#141414")
space("Space Force Active Duty", "ACTIVE DUTY", 74, "E")


def wreath():
    import emblems
    return emblems.laurel(0, 0, 33, BLUE, BLUE, 196, 344, 11, 1) + emblems.laurel(0, 0, 33, BLUE, BLUE, 16, 164, 11, 1)


def gold_star(k):
    leaf = ellipse(0, -36, 2.4, 5, BLUE)
    w = "".join(g(leaf + ellipse(4, -31, 2, 4, BLUE, rotate=40), rotate=a) for a in range(-162, 163, 18) if abs(a) > 14 or a == 0)
    return g(w + circle(0, 0, 25.4, BLUE, stroke="#d9cf9a", sw=2) + star(0, 1, 22, "#e6dca8", stroke=WHITE, sw=1.4) + path("M-7 36C-2 32 2 32 7 36M-5 40L5 33M5 40L-5 33", "none", stroke=BLUE, sw=1.6), 49, 68)


sky("Gold Star Family", gold_star, "GOLD STAR FAMILY", "GS" + "482", 112, wx=182, wc="#77714a")


def guard_art(k):
    bear = rect(-15, -14, 30, 28, "#5f7fc4", rx=2, stroke="#8d9098", sw=1) + path("M-11 6V-1C-12 -5 -8 -6 -4 -5H5L10 -8L11 -3L8 0V6H5.6V1H-5V6Z", WHITE, stroke="#4a5a8a", sw=.6)
    fighter = path("M-15 -14H15V4C15 10 8 14 0 17C-8 14 -15 10 -15 4Z", "#26407e", stroke="#b9822c", sw=1.6) + path("M-13 -5L13 5M-13 5L13 -5", "none", stroke="#c8303a", sw=4) + path("M-13 -5L13 5", "none", stroke=WHITE, sw=1) + circle(0, 0, 5, "#d9a92c")
    return g(minuteman(INK, "#f6f6f4", INK, "#d8d8d4"), 27, 74, .64) + g(bear, 272, 50) + g(fighter, 272, 92)


sky("National Guard", guard_art, "NATIONAL GUARD", None, 136, 104, 244, 147, RED, tail="",
    more=lambda k: k.over(rows(64, ("N", 71, 31, 15), ("G", 104, 31, 15), fill=BLUE, family=CAPS)))


# ------------------------------------------------------------------ medals

def award(design, name, letter, words=None, ink=RED, wc=BLUE, n=5, x0=76, x1=288, box=None, sc=1.44, my=32, v=False, chars=None, head=BLUE, size=16, two=None, ww=None, sp=0, fam=OLDSERIF):
    words = words or design
    low = [(words, 137 if not two else 129)] + ([(two, 142)] if two else [])
    plate(design, medals.medal(name, 27 + sp, my, sc, v=v), head, ink, chars, x0, x1, box=box, n=n,
          more=lambda k: k.over("".join(lab(150, y, t, size if not two else 14, wc, (ww or 8.4 * len(t)) if not two else 7.6 * len(t), fam, "700", style="italic") for t, y in low)))


def lettered(design, name, letter, *a, digits_=5, **kw):
    import kit
    slug = "south-dakota-" + design.lower().replace(" ", "-")
    award(design, name, letter, *a, chars=letter + kit.Kit(slug, "South Dakota", design).number(digits_), **kw)


lettered("Air Force Cross", "af_cross", "A")
lettered("Bronze Star", "bronze_star", "G")
lettered("Bronze Star with Valor", "bronze_star", "F", v=True, ww=168)
lettered("Distinguished Flying Cross", "dfc", "B", "Distinguished Flying", two="Cross")
lettered("Distinguished Service Cross", "dsc", "D", "Distinguished Service", two="Cross")
lettered("Navy Cross", "navy_cross", "C")
lettered("Silver Star", "silver_star", "E")
lettered("Legion of Merit", "legion_of_merit", "A", "Legion Of Merit", INK, digits_=4, x0=82, x1=268, box=INK, my=42, sp=10)
lettered("Purple Heart", "purple_heart", "P", "Combat Wounded", digits_=3, x0=118, x1=260, my=34, sp=7)
award("Medal of Honor", "moh_army", "", "Medal Of Honor", BLUE, RED, chars="CMH46", x0=80, x1=268, my=46, head=RED, sp=9, fam="'Brush Script MT','Snell Roundhand',cursive", size=20, ww=134)


@sodak("Disabled Veteran")
def disabled(k):
    k.face = "#fdfdfd"
    k.add(rect(0, 0, 38, 150, BLUE), "".join(star(19, y, 14.6, WHITE) for y in (20, 56, 93, 129)), "".join(rect(260, y, 40, 14, RED) for y in range(0, 150, 28)))
    for x, w in ((58, "DISABLED"), (239, "VETERAN")):
        k.over("".join(lab(x, y0 + i * p, ch, 15, BLUE, None, SANS, "700") for y0, p in (((30, 14) if w[0] == "D" else (32, 16)),) for i, ch in enumerate(w)))
    digits(k, k.number(4), 80, 220, RED, 26, 68)
    mark(k, BLUE, 148, 134)
    holes(k, 12, 140)


@sodak("Pearl Harbor Survivor")
def pearl(k):
    k.face = "#fdfdfd"
    r = "#c5303a"
    k.over(lab(19, 20, "19", 20, BLUE, 24, SANS), lab(280, 20, "87", 20, BLUE, 24, SANS), rows(108, ("PEARL HARBOR", 44, 24, 200), fill=RED, family=WIDE, weight="900"), rows(108, ("SURVIVOR", 70, 24, 138), fill=RED, family=WIDE, weight="900"))
    k.add(circle(34, 105, 30, "#e99a94", stroke=r, sw=1.4), path("M4 105A30 30 0 0 0 64 105C54 102 48 108 40 104C30 100 20 108 4 105Z", r, opacity=.55))
    k.add(path("M22 100C24 88 26 72 32 60C36 72 40 82 44 92L58 94L50 98L58 102L46 104C40 112 34 116 26 114L14 122L18 110Z", "#8c1f28", stroke="#5a1016", sw=.8), path("M28 72L36 96M26 82L36 102", "none", stroke="#e99a94", sw=1.4))
    mark(k, BLUE, 144, 107, 140)
    digits(k, "46", 228, 294, RED, 30, 68)
    k.over(lab(212, 128, "REMEMBER PEARL HARBOR", 11.4, r, 140, SANS, "400"), lab(34, 143, "DEC. 7, 1941", 6.6, r, 34, SANS, "700"))
    holes(k, 12, 139)


@sodak("Prisoner of War")
def pow_(k):
    k.face = "#fdfdfd"
    k.add(line(21, 18, 40, 92, "#1c2c62", 2), circle(21, 17, 2.2, "#1c2c62"), g(wave(0, 0, 74, 48, .1, .3, 1.1, red="#d02a34", blue=BLUE), 24, 22, rotate=-4))
    k.add(path("M34 78C24 74 16 82 26 84C36 86 44 72 40 80C54 74 66 74 74 70C68 80 56 84 48 84C52 92 48 98 40 102C42 94 40 88 36 86C36 92 34 96 30 98C32 90 30 84 34 78Z", "#f4e636", stroke="#b9a81c", sw=.6))
    k.over(lab(148, 15, "Prisoner of War", 13, BLUE, 102, "'Bookman Old Style','Cooper Black',Georgia,serif", "900"))
    k.over("".join(lab(x, y, c, 30, RED, w, NARROW, "700") for x, y, c, w in ((133, 46, "P", 15), (144, 74, "O", 16), (162, 105, "W", 21))))
    digits(k, k.number(3), 185, 290, RED, 27, 68)
    mark(k, BLUE, 90, 130, 120)
    k.add(g(rushmore(WHITE, BLUE), 220, 100, .62, 1.0), path("M220 134C240 128 262 138 284 132V136H220Z", BLUE))
    holes(k, 12, 139)
