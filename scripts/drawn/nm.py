"""New Mexico's plates, drawn against the pictures on the MVD's plate pages
(mvd.newmexico.gov, Dec 2026); references are in reference-images/new-mexico/.
This module holds the shared frame and the wildlife and cause plates;
nm_service.py has the veteran, police, fire and college plates.

The frame: tall round-cornered dies, two to four small dies stacked at one
side, a heavy slab "New Mexico USA" over a green condensed "Land of
Enchantment", four bolt slots, and a debossed border that steps round the
sticker panel at the lower right. The older issue adds green stepped bands in
the top corners and a yucca at the lower left."""

import math

import dies
from fitted import fit
from greatlakes import INK, WHITE, ribbon
from insignia import arc_text
from kit import OLDSERIF, SANS, circle, drawn, ellipse, g, line, path, rect
from lettering import lab
from newengland import stack

SLAB = "'Rockwell','Clarendon','Roboto Slab',Georgia,serif"
NARROW = "'Rockwell Condensed','Rockwell','Arial Narrow',Georgia,serif"
IMPACT = "Impact,'Haettenschweiler','Arial Narrow','Helvetica Neue',sans-serif"
SCRIPT = "'Snell Roundhand','Apple Chancery',cursive"
CHANCERY = "'Apple Chancery','Lucida Calligraphy','Snell Roundhand',cursive"
YELLOW, GOLDEN, RED, GREEN = "#fbec12", "#efdf3f", "#cf1f27", "#1f9a3c"
SLOTS = ((62.5, 15.5), (237, 15.5), (62.5, 134.5), (237, 134.5))


def nm(design):
    return drawn("New Mexico", design)


def zia(cx, cy, r, c, arm=1.0, w=.2, gap=.44, core=None, n=4):
    """The Zia sun: a disc or ring with four groups of rays; `r` is the ring's radius."""
    o = ""
    for a in (0, 90, 180, 270):
        rays = "".join(rect(round(r * 1.12, 2), round((i - (n - 1) / 2) * r * gap - r * w / 2, 2), round(r * arm * (1 if 0 < i < n - 1 else .68), 2), round(r * w, 2), c, rx=round(r * w * .4, 2)) for i in range(n))
        o += g(rays, rotate=a) if a else rays
    return g(o + (circle(0, 0, r, core) if core else "") + circle(0, 0, round(r * .88, 2), "none", stroke=c, sw=round(r * .24, 2)), cx, cy)


def outline(x, y, h, fill="none", **kw):
    """The state's outline, h tall and .9h wide, its top left at (x, y)."""
    s = h / 100
    pts = [(3, 0), (89, 1), (87, 88), (36, 87), (36.5, 91), (12, 90.5), (11, 100), (0, 99)]
    return path("M" + "L".join(f"{x + a * s:.1f} {y + b * s:.1f}" for a, b in pts) + "Z", fill, join="round", **kw)


def band(x0, x1, c=GREEN, lt="#9fd47a"):
    """A stepped Pueblo band across a top corner: two stepped zigzags between ruled lines."""
    w, o = x1 - x0, rect(x0, 3.2, x1 - x0, 18, lt, opacity=.3) + rect(x0, 3.2, x1 - x0, 1.8, c) + rect(x0, 19.6, x1 - x0, 1.8, c)
    n, st, up = 5, w / 20, 1.7
    for y0, sw in ((17.6, 3), (11.6, 1.8)):
        d, x, y = "", x0, y0
        for leg in range(4):
            for _ in range(n):
                d += f"{'L' if d else 'M'}{x:.1f} {y:.1f}"
                x += st
                d += f"L{x:.1f} {y:.1f}"
                y += (-up if leg % 2 == 0 else up) * (1 if sw == 3 else .7)
        o += path(d, "none", stroke=c, sw=sw)
    return o


def yucca(x=31, y=141, s=1.0, c="#1fa044", dk="#137a34"):
    """A clump of yucca with two flower stalks, 30 wide and 36 tall, its foot at (x, y)."""
    o = "".join(path(f"M-1.4 0L{math.sin(math.radians(a)) * n:.1f} {-math.cos(math.radians(a)) * n:.1f}L1.4 0Z", c if i % 2 else dk) for i, (a, n) in
                enumerate(((-78, 13), (-62, 15), (-46, 15), (-30, 16), (-14, 15), (4, 15), (18, 16), (34, 16), (50, 15), (66, 14), (82, 12))))
    for x1, y1, _ in ((7, -34, 5), (13, -27, 9)):
        o += path(f"M0 -4C1 -14 {x1 - 1} -22 {x1} {y1}", "none", stroke=dk, sw=1)
        o += "".join(ellipse(round(x1 * (.6 + t * .085) + (1 if t % 2 else -.8), 1), round(y1 * (.6 + t * .085), 1), 1, 2.2, c, rotate=(34 if t % 2 else -4)) for t in range(6))
    return g(o, x, y, s)


def notch(k, c="#8a7a1c", fill=None, dash=RED, op=.75, inset=3.6, label=None):
    """The debossed border, stepping in round the sticker panel; `fill` paints the panel."""
    a, b, e = inset, 300 - inset, 150 - inset
    if fill:
        k.add(path(f"M{b} 117H255Q248 117 248 124V{e}H{b - 3}Q{b} {e} {b} {e - 4}Z", fill))
    k.add(path(f"M{a + 5} {a}H{b - 5}Q{b} {a} {b} {a + 5}V113Q{b} 117 {b - 4} 117H255Q248 117 248 124V{e - 5}Q248 {e} 243 {e}H{a + 5}Q{a} {e} {a} {e - 5}V{a + 5}Q{a} {a} {a + 5} {a}Z", "none", stroke=c, sw=.9, opacity=op))
    if dash:
        k.over(rect(262, 129.6, 13, 4.4, dash))
    if label:
        k.over(lab(269, 134, label, 5.4, RED, 38, SLAB))


def slots(k, c="#8b8f94", fill="#fbfbf9"):
    k.over("".join(rect(x - 6.4, y - 3.4, 12.8, 6.8, fill, rx=3.2, stroke=c, sw=.7) for x, y in SLOTS))


def foot(k, top=RED, low=GREEN, y=123.5, cx=151.5, words=("New Mexico USA", "Land of Enchantment"), w=(168, 117)):
    """The two printed lines along the bottom."""
    k.over(lab(cx, y, words[0], 15.6, top, w[0], SLAB, "800", stroke=top, sw=.5))
    if words[1]:
        k.over(lab(cx - 1, y + 15.6, words[1], 14.4, low, w[1], NARROW, "700"))


def number(k, chars="0000", x0=96, x1=243, y=33.5, h=67, s=6.9, fill=RED, edge=None, ratio=.76, edge_w=.7):
    k.over(dies.fit(chars, x0, x1, y, h, s, fill, ratio, edge=edge, edge_w=edge_w))


def side(k, letters, fill=RED, x=267.5, y0=34, y1=101, w=20, s=4.8, ratio=.86):
    stack(k, letters, x, y0, y1, w, s, fill, ratio)


def yellow(k, letters="", title="", art="", chars=None, bands=False, face=None, title_kw=None, edge="#7a1218", dash=None, foot_kw=None, num=None, plant=None, side_kw=None, blank=False):
    """A plate on the state's yellow base."""
    k.face = face or (GOLDEN if bands else YELLOW)
    if bands:
        k.add(band(4, 79), band(221, 296))
    if bands if plant is None else plant:
        k.add(yucca())
    notch(k, dash=dash or (RED if bands else None))
    if title:
        t = dict(size=11.6, fill=RED, w=136, y=18.6, family=SANS)
        t.update(title_kw or {})
        k.add(lab(150, t.pop("y"), title, t.pop("size"), t.pop("fill"), **t))
    k.add(art(k) if callable(art) else art)
    if not blank:
        number(k, **{"chars": chars or k.number(4), "edge": edge, **(num or {})})
    if letters:
        side(k, letters, **(side_kw or {}))
    foot(k, **(foot_kw or {}))
    slots(k)


def plate(design, *a, **kw):
    @nm(design)
    def paint(k):
        yellow(k, *a, **kw)
    return paint


# ------------------------------------------------------------------ wildlife

def quail():
    """A Gambel's quail standing, facing right; 44 wide and 66 tall from the top left."""
    o = path("M4 60C14 57 30 57 42 60C34 63 12 63 4 60Z", "#c9862c")
    o += path("M17 48L14 60M14 60L9 61M14 60L18 62M25 48L27 60M27 60L22 61M27 60L32 62", "none", stroke="#8a6a3a", sw=1.5, cap="round")
    o += path("M9 50C2 40 2 24 11 17C18 11 30 13 33 24C37 38 31 50 23 52C17 53 12 53 9 50Z", "#8d97a3", stroke=INK, sw=.8)
    o += path("M14 31C22 27 30 28 34 33C35 42 30 50 22 51C16 47 13 39 14 31Z", "#f3e6c2") + path("M18 37C23 34 28 36 28 40C27 46 23 49 20 47C17 44 16 40 18 37Z", INK)
    o += path("M4 42C4 32 8 26 14 24C16 32 15 42 12 50C8 50 4 47 4 42Z", "#6f7a86", stroke=INK, sw=.6) + path("M28 34L36 36M28 38L35 41M27 43L33 46", "none", stroke="#a0542a", sw=2.6, cap="round")
    o += path("M16 17C16 8 22 4 28 6C33 8 35 13 33 18C29 21 21 22 16 17Z", INK) + path("M15 13C18 5 25 3 30 6L27 8C22 8 19 11 17 17Z", "#a8502a") + path("M17 17C20 11 25 9 30 10", "none", stroke=WHITE, sw=1.4) + path("M18 20C24 23 30 22 34 18", "none", stroke=WHITE, sw=1.3)
    o += path("M33 12L38 14L33 16Z", "#4a4a4a") + circle(29.4, 12.6, 1, WHITE) + path("M25 6C24 0 30 -6 38 -3C41 -1 41 3 38 4C36 0 31 0 28 6Z", INK)
    return o


def roadrunner():
    """A roadrunner facing right, tail cocked; 62 wide and 82 tall from the top left."""
    o = path("M14 40L0 2L7 0L15 24L12 4L18 6L25 38Z", "#2a2420", stroke="#17120f", sw=.6) + path("M4 6L16 34M9 4L18 34", "none", stroke="#8a7a62", sw=.8)
    o += path("M24 66L20 78M20 78L13 79M20 78L25 81M36 66L38 80M38 80L31 82M38 80L44 82", "none", stroke="#4a3a2a", sw=1.8, cap="round")
    o += path("M12 44C14 36 22 32 30 30C34 24 34 18 38 14L50 20C48 32 48 44 44 54C40 66 28 70 20 62C14 58 11 50 12 44Z", "#f0e2c4", stroke="#3a2c1e", sw=.8)
    o += path("M12 44C16 35 26 32 34 32C38 42 32 56 22 62C15 59 11 52 12 44Z", "#6a4a2e") + path("M16 44L30 36M17 49L33 40M19 54L33 46M22 58L31 52", "none", stroke="#e8d3a4", sw=1.3)
    o += path("M37 24L45 26M36 29L46 31M36 34L46 36M36 39L45 41M35 44L44 46", "none", stroke="#6a4a2e", sw=1.1)
    o += path("M34 16C32 8 28 6 26 4C34 2 46 4 50 11C54 16 50 22 44 22C40 22 36 20 34 16Z", "#4a3424", stroke="#17120f", sw=.7) + path("M29 4L38 9M33 3L41 9", "none", stroke="#c9a878", sw=.9)
    o += path("M50 12L63 14L62 18L50 17Z", "#3a3a3e") + circle(45.6, 13, 1.8, "#f0c23a", stroke=INK, sw=.6) + path("M40 13L43 13.4M48 13L50 13", "none", stroke="#d8542a", sw=1.4)
    return o


def gila():
    """A Gila monster curling up the plate, beaded in black and orange; 66 wide and 74 tall."""
    body = "M58 10C50 6 44 12 34 15C20 20 8 30 7 44C7 60 22 70 44 66C50 65 52 62 48 60C34 62 24 58 24 46C24 38 34 34 44 28C52 24 62 18 60 13Z"
    o = path("M44 14L42 5L48 2M52 22L60 30L66 28M14 28L6 23L2 27M24 50L32 52L38 47", "none", stroke="#2a201a", sw=3.4, cap="round", join="round")
    o += "".join(path(f"M{x} {y}l{a} {b}M{x} {y}l{c} {d}", "none", stroke="#2a201a", sw=1.2, cap="round") for x, y, a, b, c, d in ((48, 2, 5, 1, 4, -3), (66, 28, 4, -2, 4, 3), (2, 27, -2, 4, 2, 5), (38, 47, 4, -2, 5, 1)))
    o += path(body, "#e29a72", stroke="#2a201a", sw=1.2)
    for x, y, r, rot in ((50, 13, 3.4, 20), (42, 17, 4, -20), (33, 21, 4.4, -30), (24, 26, 4.6, -40), (16, 33, 5, -60), (12, 42, 5, 80), (14, 52, 5, 60), (21, 60, 4.8, 30), (31, 63, 4.4, 10), (40, 63, 3, 0), (36, 30, 3.4, -30), (27, 35, 3.6, -50), (20, 44, 3.4, 80), (22, 52, 3, 50), (52, 20, 2.6, 0)):
        o += ellipse(x, y, r, r * .52, "#2a201a", rotate=rot)
    return o + circle(55, 11, 1.1, "#f6e6c8")


def cutthroat():
    """A Rio Grande cutthroat leaping, head up at the right; 70 wide and 74 tall."""
    o = path("M8 72C0 66 -2 58 2 52C8 54 12 58 14 62Z", "#c96a3a", stroke="#3a2a1c", sw=.7) + path("M24 14L14 10C14 20 18 26 24 28Z", "#8a9a5a", stroke="#3a2a1c", sw=.7)
    o += path("M8 64C4 46 14 26 34 14C44 7 56 2 66 6C72 9 70 14 64 17C68 20 64 24 56 26C38 34 26 48 18 66C16 71 10 70 8 64Z", "#d9b45a", stroke="#3a2a1c", sw=.9)
    o += path("M8 60C5 44 15 26 34 14C44 7 56 2 66 6C52 12 34 24 22 40C16 48 12 56 8 60Z", "#6f8a4a") + path("M14 62C22 44 38 28 58 20", "none", stroke="#d8603a", sw=3.4, opacity=.8)
    o += path("M44 30L48 42L38 38ZM24 50L34 54L24 58Z", "#d8703a", stroke="#3a2a1c", sw=.6) + path("M54 23C58 24 62 23 64 20", "none", stroke="#d8202a", sw=2.6, cap="round")
    o += "".join(circle(round(12 + 46 * t + 5 * math.sin(i * 2.4), 1), round(56 - 46 * t ** .8 + 3 * math.cos(i * 1.9), 1), .95, "#26321c") for i, t in ((i, ((i * .618) % 1) * .95) for i in range(34)))
    return o + circle(60, 9.4, 2, "#f2d23a", stroke=INK, sw=.6) + circle(60.3, 9.4, .9, INK)


WILD = ("New Mexico USA", "Land of Enchantment")
plate("Share with Wildlife: Mule Deer", "WL", "SHARE WITH WILDLIFE", fit("ky_causes.buck_head", 32, 66, h=52), chars="DA417", bands=True, face="#fbf02a", title_kw=dict(size=11.8, fill="#22b43c", w=134, y=17), num=dict(x0=57))
plate("Share with Wildlife: Quail", "WL", "Share With Wildlife", g(quail(), 10, 40, .92), chars="QA583", bands=True, face="#fbf02a", title_kw=dict(size=11.6, fill="#b0522a", w=134, y=21, family=SLAB, weight="800"), num=dict(x0=57))


def square(design, face, border, art, title, main, low, num, letters, chars="", box=None, title_c=WHITE, rim=2.6, num_x0=84, upper=True, words="NEW MEXICO USA", edge=None, label="", ww=None):
    """The newer wildlife layout: a coloured border, squared capitals, a decal box."""
    @nm(design)
    def paint(k):
        k.face = face
        if border:
            k.add(rect(4.4, 4.4, 291.2, 141.2, "none", stroke=border, sw=rim, rx=6))
        k.add(lab(149, 24, title, 13, title_c, 150), art)
        if chars:
            number(k, chars, num_x0, 246, 34, 66, 6.8, num, edge)
            side(k, letters, num, x=269, y0=34, y1=101, w=21)
        fam = "'Eurostile','Bank Gothic','Michroma','Helvetica Neue',Arial,sans-serif" if upper else SLAB
        k.over(lab(148, 123, words, 15.5, main, ww or (204 if upper else 168), fam, "700", stroke=main, sw=.7), lab(149, 135.4 if upper else 138.6, "LAND OF ENCHANTMENT" if upper else WILD[1], 9.4 if upper else 13.4, low, 148 if upper else 120, fam if upper else SLAB, "700"))
        if box:
            k.over(rect(253, 117, 25, 18, "none", stroke=box, sw=.8), lab(265.5, 125, "PLACE DECAL", 3.4, box, 21), lab(265.5, 130, "HERE", 3.4, box, 9))
        slots(k)
    return paint


square("Share with Wildlife: Gila Monster", "#fdf212", "#a5181c", g(gila(), 13, 27, .98) + lab(16, 95, "Gila", 4, INK, 8, anchor="start") + lab(16, 100, "Monster", 4, INK, 17, anchor="start"), "Share with Wildlife", "#b0141a", "#22b43c", "#a8141a", "WL", "GA294", INK, "#22b43c")
square("Share with Wildlife: Roadrunner", "#f8b62a", "#c0341f", g(roadrunner(), 14, 21, .99) + path("M18 98C34 94 56 94 70 99L40 102Z", "#c9861c", .8), "SHARE WITH WILDLIFE", WHITE, "#b5281e", "#c22a26", "WL", "RA630", WHITE)
square("Share with Wildlife: Cutthroat Trout", "#2fe0b0", "#e6d84a", g(cutthroat(), 11, 31, .98) + lab(46, 76, "Rio Grande", 4.6, INK, 27, anchor="start") + lab(46, 82.6, "Cutthroat", 4.6, INK, 23, anchor="start") + lab(46, 89.2, "Trout", 4.6, INK, 13, anchor="start"), "Share with Wildlife", WHITE, WHITE, WHITE, "", "", "#a9f4dc", upper=False, rim=1.6)


@nm("Bass Fishing")
def bass_fishing(k):
    cp = k.id("st")
    k.defs.append(f'<clipPath id="{cp}">{outline(20, 32, 76, WHITE)}</clipPath>')
    k.face = "#0fa9d2"
    k.add(rect(5, 5, 290, 140, "none", stroke="#d7dc6a", sw=2.4, rx=6))
    scene = (rect(18, 30, 74, 42, "#4aa3d8") + "".join(path(f"M32 41L{32 + 10 * math.cos(a):.1f} {41 + 10 * math.sin(a):.1f}", "none", stroke="#f2c81c", sw=1.6) for a in (i * math.pi / 5 for i in range(10))) + circle(32, 41, 5.4, "#f6d81c") +
             path("M40 42C42 37 48 38 50 40C54 37 58 40 58 43ZM64 46C66 41 72 41 76 44C80 42 84 44 85 47Z", WHITE) + path("M18 62L32 50L42 58L56 47L68 58L80 49L92 58V74H18Z", "#6a4a8a") + path("M56 47L50 53L56 52L61 54ZM80 49L75 54L81 53L85 55Z", WHITE) + path("M18 70C40 62 60 66 92 62V80H18Z", "#7a3a5a") +
             rect(18, 74, 74, 36, "#1c7a9c") + "".join(path(f"M18 {y}C26 {y - 3} 30 {y + 3} 38 {y}S52 {y + 3} 60 {y}S74 {y + 3} 92 {y}", "none", stroke=c, sw=1.4) for y, c in ((78, "#7fd0dc"), (84, "#0f4f74"), (90, "#7fd0dc"), (96, "#0f4f74"), (102, "#7fd0dc"))))
    k.add(f'<g clip-path="url(#{cp})">{scene}</g>', outline(20, 32, 76, stroke="#e8c93a", sw=1.8), fit("fauna.bass_leap", 54, 62, h=50, back="#3f6a2c", belly="#dfe6b4"), path("M36 88L40 78L44 86L50 76L54 87L60 80L62 89Z", WHITE, .9))
    k.add(lab(148, 22, "FISH NEW MEXICO", 11.6, WHITE, 127))
    number(k, k.number(4), 101, 227, 34, 64, 6.4, "#f2cf3a", "#c79a1c")
    side(k, "GF", "#f2cf3a", x=249, y0=35, y1=98, w=20)
    k.over(lab(148, 113.6, "NEW MEXICO", 15, WHITE, 145, "'Eurostile','Bank Gothic','Helvetica Neue',Arial,sans-serif", stroke=WHITE, sw=.8), lab(148, 127, "LAND OF ENCHANTMENT", 9, "#f2dc5a", 145, "'Eurostile','Bank Gothic','Helvetica Neue',Arial,sans-serif"),
           rect(249, 110, 26, 19, "none", stroke="#6fd0e4", sw=.8), lab(262, 119, "PLACE DECAL", 3.2, "#6fd0e4", 20), lab(262, 124, "HERE", 3.2, "#6fd0e4", 9))
    slots(k)


# ------------------------------------------------------------------ causes

def ranger_bear():
    """A brown bear's face under a campaign hat; 70 wide and 76 tall from the top left."""
    o = "".join(circle(x, 34, 8, "#5a2a18", stroke="#2a130c", sw=1.2) + circle(x, 35, 4, "#a8603a") for x in (13, 57))
    o += path("M8 44C8 30 20 24 35 24C50 24 62 30 62 44C64 58 54 74 35 76C16 74 6 58 8 44Z", "#6e2f1a", stroke="#2a130c", sw=1.2)
    o += "".join(path(f"M{35 + 25 * math.cos(math.radians(a)):.1f} {50 + 24 * math.sin(math.radians(a)):.1f}L{35 + 31 * math.cos(math.radians(a + 5)):.1f} {50 + 28 * math.sin(math.radians(a + 5)):.1f}L{35 + 25 * math.cos(math.radians(a + 13)):.1f} {50 + 24 * math.sin(math.radians(a + 13)):.1f}Z", "#2a130c") for a in range(-10, 190, 14))
    o += path("M20 50C20 42 28 40 35 46C42 40 50 42 50 50C54 60 46 71 35 71C24 71 16 60 20 50Z", "#d99a5a") + path("M27 53C29 50 41 50 43 53C43 57 38 60 35 60C32 60 27 57 27 53Z", "#17110f") + path("M35 60V64M27 64C31 67 39 67 43 64", "none", stroke="#17110f", sw=1.4, cap="round")
    o += "".join(circle(x, 43.6, 2.9, WHITE) + circle(x, 43.8, 1.9, "#1d130e") + path(f"M{x - 5} 39.6C{x - 2} 37 {x + 2} 37 {x + 5} 39.6", "none", stroke="#17110f", sw=1.7) for x in (25, 45))
    o += path("M17 24C16 12 22 2 28 3C31 5 32 7 35 7C38 7 39 5 42 3C48 2 54 12 53 24Z", "#d9b06a", stroke="#5a3a1c", sw=1) + path("M17 18H53V25H17Z", "#8a5a2c")
    return o + path("M0 24C12 32 58 32 70 24C64 38 6 38 0 24Z", "#c9985a", stroke="#5a3a1c", sw=1)


plate("Smokey Bear", "SB", "Only You Can Prevent Wildfires", g(ranger_bear(), 15, 30, .98), title_kw=dict(size=10.6, fill="#9a1f1c", w=154, y=22.6), side_kw=dict(w=21, s=5.4), edge="#8a1a1c")


@nm("Amateur Radio Operator")
def amateur_radio(k):
    k.face = k.lin([(0, "#0f8f9a"), (.5, "#0c8290"), (1, "#087a8a")])
    k.add(rect(4.2, 4.2, 291.6, 141.6, "none", stroke="#e3dc6a", sw=1.8, rx=5), lab(149, 21, "LAND OF ENCHANTMENT", 11, "#efe04a", 153, "'Eurostile','Bank Gothic','Helvetica Neue',Arial,sans-serif", ))
    call = dies.letters(k.slug, 2)
    number(k, f"K5{call[0]}{call[1]}{dies.letters(k.slug + '/2', 1)}", 62, 238, 31, 62, 6.8, "#efe04a")
    k.over(lab(151, 110, "AMATEUR RADIO OPERATOR", 14, "#efe04a", 265, "'Eurostile','Bank Gothic','Helvetica Neue',Arial,sans-serif", "400"), lab(150, 127, "NEW MEXICO USA", 16, WHITE, 208, "'Eurostile','Bank Gothic','Helvetica Neue',Arial,sans-serif", stroke=WHITE, sw=.7),
           zia(31, 127, 4.2, "#d8343a", core="#efe04a"), rect(255, 115, 25, 19, "none", stroke="#6fc4c8", sw=.8), lab(267.5, 123.6, "PLACE DECAL", 3.2, "#8fd4d6", 20), lab(267.5, 128.6, "HERE", 3.2, "#8fd4d6", 9))
    slots(k)


def piece(s=1.0, c="#22a0b4"):
    """A jigsaw piece about 20 across, centred."""
    return g(path("M-8 -8H-3C-5 -12 5 -12 3 -8H8V-3C12 -5 12 5 8 3V8H3C5 12 -5 12 -3 8H-8V3C-12 5 -12 -5 -8 -3Z", c), 0, 0, s)


@nm("Autism Awareness")
def autism(k):
    k.face = k.lin([(0, "#eef2f5"), (1, "#dfe5ea")])
    notch(k, "#5a6068", dash=None)
    k.add(zia(52, 64, 15, "#d9404a", arm=1.05, w=.13, gap=.32), g("".join(rect(17, round(-6.6 + i * 4.4, 1), 15 if i in (1, 2) else 10, 1.8, "#22a0b4") for i in range(4)), 52, 64, rotate=90), circle(52, 64, 18, "#e6ebef"), g(piece(1.55), 52, 64, rotate=10))
    k.add(lab(150, 24, "AUTISM", 17, "#1f9cb0", 126, "'Eurostile','Bank Gothic','Helvetica Neue',Arial,sans-serif", stroke="#1f9cb0", sw=.5))
    number(k, k.number(4), 100, 238, 34, 62, 6.6, "#5f6a74")
    side(k, "AU", "#9c2330", x=266, y0=34, y1=101, w=21, s=5.6)
    wide = "'Eurostile','Bank Gothic','Helvetica Neue',Arial,sans-serif"
    k.over(lab(151, 110.5, "ACCEPTANCE  UNDERSTANDING  AWARENESS", 7.4, "#1f9cb0", 262, wide), lab(150, 126, "NEW MEXICO USA", 15.6, "#1f9cb0", 186, wide, stroke="#1f9cb0", sw=.7))
    slots(k)


@nm("Pet Care: Spay/Neuter")
def spay_neuter(k):
    art = g(outline(-32, -35, 70, "#cf2430", stroke="#7a141a", sw=1.4) + g(fit("motifs.heart", 0, 4, w=30, c="#5f86d8") + "".join(ellipse(x, y, 4.4, 6.2, "#5f86d8", rotate=r) for x, y, r in ((-17, -6, -30), (-7, -16, -8), (7, -16, 8), (17, -6, 30))), -2, 1, .92, rotate=24), 47, 65, rotate=-5)
    yellow(k, "SN", "Don't Litter, Spay - Neuter", art, bands=True, title_kw=dict(size=9.6, w=138, y=17, family=OLDSERIF, style="italic"), side_kw=dict(w=20))


plate("Breast Cancer Awareness", "BC", "", ribbon(48, 69, 84, "#f23a94", "#b81f66", "#fbb0d4") + lab(148, 14.6, "Screening Saves Lives.", 10.4, "#d42a30", 126, CHANCERY) + lab(148, 27.6, "1-800-227-2345", 10.6, "#d42a30", 88, CHANCERY),
      num=dict(y=36, h=64), dash=RED)


def shield66(cx, cy, w, words="NEW MEXICO"):
    """A U.S. route shield, w wide."""
    d = "M-26 -30C-22 -26 -18 -27 -14 -31C-10 -28 -4 -28 0 -32C4 -28 10 -28 14 -31C18 -27 22 -26 26 -30L34 -20C30 -12 34 -2 34 6C34 22 14 26 0 34C-14 26 -34 22 -34 6C-34 -2 -30 -12 -34 -20Z"
    return g(path(d, WHITE, stroke=INK, sw=2.6, join="round") + path("M-32 -14H32", "none", stroke=INK, sw=2) + lab(0, -17, words, 9, INK, 48) + lab(0, -3, "U S", 10, INK, 20) + lab(0, 20, "66", 24, INK, 30, stroke=INK, sw=.6), cx, cy, round(w / 68, 3))


plate("Route 66", "RT", "", lab(150, 16, "GET YOUR KICKS ON ROUTE 66", 9.4, "#a8322a", 136, IMPACT, "400") + lab(150, 26, "www.newmexico.org", 8.6, GREEN, 94) + shield66(49, 66, 66), bands=True)
plate("Organ Donor", "LFE", "“Organ Donors Save Lives”", fit("clubs.donate_life", 48, 67, h=72, sky="#6fa8c8", grass="#5a9a54", ink="#2f3f5c"), bands=True, title_kw=dict(size=9.6, w=138, y=17, family=OLDSERIF, style="italic"), side_kw=dict(s=2.6, w=15, ratio=.8))


def engine(c="#2b2c30", hi="#6a6d74"):
    """A steam engine and tender side on, 166 wide and 36 tall from the top left."""
    o = path("M0 32L6 26H14V20H16L15 6L13 2H21L19 6V13H30L31 7H36L37 13H46L47 8H53L54 13H66V8L70 6H100V9H97L96 26H100V31H12Z", c) + rect(71, 11, 8, 8, hi) + rect(83, 11, 8, 8, hi)
    o += path("M104 31V12H107V9H128L130 4H140V9H154V12H160V29H164V31Z", c) + rect(100, 26, 6, 3, c) + lab(133, 21, "C & T S", 4.4, "#b9bcc2", 24)
    o += "".join(circle(x, 30, r, c, stroke=hi, sw=.9) + circle(x, 30, r * .3, hi) for x, r in ((15, 3.4), (24, 3.4), (38, 5.4), (50, 5.4), (62, 5.4), (74, 5.4), (88, 3.4), (110, 3.6), (119, 3.6), (142, 3.6), (151, 3.6)))
    return o + path("M34 31L76 28", "none", stroke=hi, sw=1.8) + rect(18, 14, 48, 1.2, hi)


def engine_front(cx, cy):
    """A steam engine head on before snowy peaks, in an oval; 44 wide and 66 tall."""
    o = path("M-21 0A21 31 0 1 1 21 0A21 31 0 1 1 -21 0Z", "#3f8fd0", stroke=INK, sw=1.6) + path("M-19 -10L-10 -20L-4 -14L4 -22L18 -8V8H-19Z", WHITE) + path("M-10 -20L-6 -10L-13 -8ZM4 -22L9 -10L1 -8Z", "#8a93a0")
    o += path("M-14 30V4H14V30Z", "#2b2c30") + circle(0, 2, 14.4, "#2b2c30", stroke="#8a8d94", sw=1) + circle(0, 2, 10, "#17181b", stroke="#6a6d74", sw=1) + circle(0, 2, 3, "#8a8d94") + rect(-4, -21, 8, 11, "#2b2c30") + circle(0, -9, 3.6, "#fdf0b0", stroke="#8a8d94", sw=.8)
    o += rect(-18, 18, 36, 5, "#17181b") + "".join(path(f"M{x} 23L{x * 1.25:.1f} 33", "none", stroke="#8a8d94", sw=1.6) for x in (-14, -9, -4, 1, 6, 11)) + "".join(path(f"M{math.cos(a) * 11.4:.1f} {2 + math.sin(a) * 11.4:.1f}h.1", "none", stroke="#b9bcc2", sw=1.6, cap="round") for a in (i * math.pi / 5 for i in range(10)))
    return g(o, cx, cy)


@nm("Cumbres and Toltec Railway")
def cumbres(k):
    k.face = k.lin([(0, "#7f98dc"), (.5, "#b4c2ec"), (.84, "#f4f6fb"), (.9, "#ffffff"), (.905, "#7d8434"), (1, "#8f9640")])
    notch(k, "#7a828c", dash=None)
    k.add(lab(149, 19, "NEW MEXICO USA", 13, "#c22a36", 130, SANS, "400"), engine_front(34, 57), g(engine(), 62, 92, 1.06, 1.0))
    number(k, k.number(5), 91, 282, 25, 66, 7, "#c0202c", "#e6b4bc")
    stack(k, "CT", 70, 25, 90, 21, 5.4, "#c0202c", .86)
    k.over(lab(148, 138, "Cumbres & Toltec Railway", 11.6, "#2b2c30", 156, SANS, "700", style="italic"))
    slots(k)


def windmill(c="#1d1512"):
    """A farm windmill on its tower, 76 wide and 116 tall; the hub at (34, 34)."""
    o = "".join(g(path("M4 -1.4L30 -5.6V5L4 1.4Z", c), 34, 34, rotate=a) for a in range(0, 360, 24)) + circle(34, 34, 22, "none", stroke=c, sw=1.2) + circle(34, 34, 5, c)
    o += path("M38 33L58 36L74 28L72 54L56 44L38 37Z", c) + path("M33 38L22 116M37 38L52 116M35 60V116M31 60L40 70M39 60L29 74M28 76L43 90M42 78L25 96M26 92L48 112M46 94L23 112", "none", stroke=c, sw=1.8) + rect(23, 66, 24, 4.4, c)
    return o


@nm("Farm and Ranch Heritage")
def farm_ranch(k):
    k.face = k.lin([(0, "#e0261f"), (.3, "#ee5a24"), (.62, "#f79a2c"), (1, "#f9e23a")])
    k.add(lab(148, 25, "NEW MEXICO", 16, "#2fa6b4", 141, SANS, stroke="#7a3a24", sw=.4), g(windmill(), 15, 10, .92), path("M0 100L64 124M0 112L60 134", "none", stroke="#1d1512", sw=3), path("M12 98V130M40 108V140", "none", stroke="#1d1512", sw=3.4), path("M0 122C34 120 62 134 92 150H0Z", "#1d1512"))
    number(k, k.number(4), 100, 234, 34, 61, 6.4, "#1b1614")
    side(k, "FR", "#1b1614", x=258, y0=34, y1=94, w=21, s=5.4)
    k.over(lab(148, 114, "FARM & RANCH", 13.6, "#1f9cae", 142, SANS, stroke="#1f9cae", sw=.5), lab(148, 128, "HERITAGE", 13.6, "#1f9cae", 142, SANS, stroke="#1f9cae", sw=.5), rect(247, 108, 38, 30, "#a7a9b2", stroke="#4a4c54", sw=1), lab(253, 119, "1", 11, INK, 5, OLDSERIF), lab(253, 131, "1", 11, INK, 5, OLDSERIF), lab(270, 119, "MAR", 10, INK, 24, OLDSERIF), lab(267, 135, "NEW MEXICO", 4, INK, 26))
    slots(k)


def two_kids():
    """Two crayon children side by side, 34 wide and 52 tall from the top left."""
    def kid(x, shirt, legs, hair, tall=0):
        return (circle(x, 8 - tall, 5.6, "#f0c4a0", stroke="#5a2a2a", sw=.8) + path(f"M{x - 6} {7 - tall}C{x - 6} {-1 - tall} {x + 6} {-1 - tall} {x + 6} {7 - tall}C{x + 2} {4 - tall} {x - 2} {4 - tall} {x - 6} {7 - tall}Z", hair) + path(f"M{x - 7} {15 - tall}H{x + 7}L{x + 6} 32H{x - 6}Z", shirt, stroke="#5a2a2a", sw=.8) +
                path(f"M{x - 5} 32H{x + 5}L{x + 5} 50H{x + 1}V38H{x - 1}V50H{x - 5}Z", legs, stroke="#5a2a2a", sw=.8) + circle(x - 2, 8 - tall, .7, INK) + circle(x + 2, 8 - tall, .7, INK) + path(f"M{x - 2} {10.6 - tall}Q{x} {12.4 - tall} {x + 2} {10.6 - tall}", "none", stroke="#a8303a", sw=.8))
    return kid(10, "#c8323a", "#3a4a8a", "#6a3a1c", 2) + kid(24, "#d8703a", "#8a3a3a", "#c8862c")


HAND = "'Bradley Hand','Chalkboard SE','Comic Sans MS','Marker Felt',cursive"


@nm("Adopt a Child")
def adopt(k):
    k.face = GOLDEN
    notch(k, dash=None)
    k.add(lab(151, 22, "WWW.CYFD.ORG", 17, "#4a4a2a", 156, HAND, "700"), g(outline(-38, -40, 84, "#6f9cc8", stroke="#4a3a2a", sw=1.6), 54, 70, rotate=2), lab(53, 45, "Adopt A", 12, "#2a2a4a", 58, HAND), lab(64, 101, "CHILD", 12, "#2a2a4a", 42, HAND), g(two_kids(), 24, 50, .92), fit("shapes.heart", 76, 72, w=20))
    side(k, "AC", "#b0323a", x=266, w=19)
    number(k, k.number(4), 108, 243, 34, 62, 6.4, "#b0323a", "#6a1218")
    k.over(lab(154, 122, "New Mexico USA", 13, "#b0323a", 114, HAND), lab(154, 136.6, "Land of Enchantment", 13, "#b0323a", 148, HAND))
    slots(k)


def blanketflower():
    """A blanketflower's head-on bloom, 80 across, centred."""
    petal = "M-4 -8L-13 -31L-9 -37L-5 -34L0 -39L5 -34L9 -37L13 -31L4 -8Z"
    o = "".join(g(path(petal, "#f3e64a", stroke="#c9862c", sw=.7), rotate=a) for a in range(0, 360, 36))
    o += "".join(g(path("M-3.6 -8L-9 -27C-5 -24 5 -24 9 -27L3.6 -8Z", "#ea5f8c") + path("M0 -10V-28M-3 -10L-6 -25M3 -10L6 -25", "none", stroke="#b8305c", sw=.6), rotate=a) for a in range(0, 360, 36))
    return o + circle(0, 0, 10, "#e06a3a") + circle(0, 0, 8, "none", stroke="#f3d03a", sw=2) + circle(0, 0, 4, "#c8a02c")


def sweat_bee():
    """A green sweat bee, 28 wide and 22 tall from the top left."""
    return (path("M12 7C6 -2 18 -4 19 6ZM15 7C18 -4 28 -2 20 8Z", "#dfe8d6", stroke="#4a5a4a", sw=.7, opacity=.9) + ellipse(5, 9, 4.4, 4, "#3f9a4a") + ellipse(12, 10, 5, 4.6, "#4aa84a") + path("M16 7C24 6 29 12 28 19C22 19 16 16 15 12Z", "#e8d23a", stroke=INK, sw=.6) + path("M19 7L17 14M23 9L20 17M26 12L24 18", "none", stroke=INK, sw=1.6) +
            path("M3 5L0 1M6 5L5 0M9 14L6 19M12 15L11 21", "none", stroke=INK, sw=.8) + circle(3, 9, 1.2, INK))


plate("Pollinator Protection", "PP", "Protect Pollinators", g(blanketflower(), 43, 66, .99) + g(sweat_bee(), 64, 57, .94) + lab(37, 112, "Blanketflower", 4.8, INK, 36, SLAB) + lab(37, 117.4, "and Sweat Bee", 4.8, INK, 36, SLAB), title_kw=dict(size=12.4, w=134, y=18.6, family=SLAB, weight="800"), side_kw=dict(s=5.6))


@nm("Childhood Cancer Awareness")
def childhood_cancer(k):
    k.face = k.lin([(0, "#8a3aa8"), (.16, "#a06ab0"), (.34, "#e6c878"), (.46, "#f8d63a"), (.62, "#f8e08a"), (.8, "#eef0f2"), (1, "#e6eaee")])
    notch(k, "#5a6068", dash=None)
    gold = "#f0b01c"
    k.add(path("M24 30C28 6 74 6 78 30C82 52 46 84 14 100L22 112C62 92 84 78 88 66C96 104 200 128 280 84C196 104 116 100 62 74C40 62 28 48 24 30Z", gold), path("M34 32C38 18 64 18 68 32C70 46 60 58 51 66C40 56 34 44 34 32Z", k.lin([(0, "#b07ab0"), (1, "#e8cf6a")])))
    k.add(zia(51, 46, 14.6, "#d8262c", arm=1.7, w=.24, gap=.5, core="#f3c41c"), fit("motifs.heart", 51, 47, w=16, c="#5a2a9c"))
    cols = ("#e8303a", "#3fa0e8", "#3fc05a", "#f8b02c", "#c86ae8")
    word = lambda body, y, x0, x1, sz: "".join(lab(round(x0 + (x1 - x0) * i / (len(body) - 1), 1), y, ch, sz, cols[i % 5], None, HAND) for i, ch in enumerate(body) if ch != " ")
    k.add(word("New Mexico USA", 22, 84, 206, 15), lab(145, 34, "Land of Enchantment", 9, "#f3dc5a", 90, HAND))
    side(k, "CC", "#a03a2c", x=106, y0=40, y1=100, w=20, s=5.6)
    number(k, k.number(4), 130, 262, 40, 58, 6.4, "#a03a2c")
    k.over(word("Childhood Cancer Awareness", 114.5, 60, 226, 12))
    slots(k)


@nm("Look Twice for Motorcycles")
def motorcycles(k):
    k.face = "#e6ee1c"
    cp = k.id("b")
    k.defs.append(f'<clipPath id="{cp}">{rect(3.6, 3.6, 292.8, 142.8, WHITE, rx=5)}</clipPath>')
    k.add(f'<g clip-path="url(#{cp})">{g(zia(0, 0, 25, "#e02a28", arm=2.3, w=.27, gap=.44), 27, 70, rotate=-14)}</g>')
    notch(k, "#6f7a1c", dash=None)
    k.add(fit("motifs.moto", 56, 84, w=98, c="#141216"), lab(149, 17, "LOOK TWICE FOR", 9.6, "#1f2a4a", 108, "'Arial Black','Helvetica Neue',Arial,sans-serif", "900"), lab(151, 36, "MOTORCYCLES", 19, "#1f2a4a", 157, IMPACT, "400", stroke="#1f2a4a", sw=.5))
    side(k, "MCY", "#cf2a26", x=278, y0=44, y1=107, w=15, s=3.8, ratio=.82)
    number(k, k.number(4), 118, 256, 44, 56, 6.2, "#cf2a26")
    foot(k, "#cf2a26", "#128a3c")
    slots(k)


plate("Future Farmers of America", "FFA", "Future Farmers of America", fit("badges.corn_seal", 51, 68, h=84, gold="#e6c81c", dk="#22408a", ink="#1f3f94"), title_kw=dict(size=14, w=140, y=20.4, family=IMPACT, weight="400"), side_kw=dict(s=5.2, w=14, ratio=.8, y0=43, y1=107), num=dict(x0=102, y=38, h=62))


@nm("Acequias Sangre Viva")
def acequias(k):
    art = (outline(12, 31, 72, "#f6dc1c", stroke=WHITE, sw=2.2) + zia(43, 64, 9.6, "#8a2a22", arm=1.35, w=.3, gap=.55, core="#f0c81c") + path("M35 55L51 55L51 40H46V34H40V40H35Z", "#8a2a22") + rect(41, 30, 4, 5, "#8a2a22") + rect(36, 29, 14, 2, "#8a2a22") + path("M36 68C42 60 40 66 46 60C48 57 44 58 48 57C52 58 46 66 42 72Z", "#3fa0c8") +
           path("M13 101L20 90L36 84L60 74L71 73L72 92L40 91V95L24 94L23 102Z", "#4a4a44") + "".join(line(24 + i * 6, 92 - i * 1.4, 28 + i * 6, 82 - i * 1.6, "#c9c4b0", 1) for i in range(8)) + path("M14 80h5v3h3l-2 -2h2M15 83v3M19 83v3", "none", stroke=INK, sw=1.4) +
           "".join(path(f"M{x} {y}l3 -5l3 4l-2 2l2 6h-2l-2 -4l-2 5h-2Z", INK) for x, y in ((19, 95), (28, 92), (36, 88))) + lab(27, 53, "N", 13, INK, 9, SANS, "400") + lab(62, 53, "M", 13, INK, 11, SANS, "400") + lab(27, 84, "A", 13, INK, 10, SANS, "400") + lab(60, 84, "C", 13, INK, 10, SANS, "400"))
    yellow(k, "AQ", "ACEQUIAS SANGRE VIVA", art, title_kw=dict(size=11.6, fill="#8a2a1f", w=158, y=19), side_kw=dict(s=5.2, w=21))


@nm("Concerns of Police Survivors")
def cops(k):
    art = zia(48, 72, 19, INK, arm=.94, w=.13, gap=.32) + "".join(g(rect(21, -1.8, 18, 3.6, "#2f55b8"), 48, 72, rotate=a) for a in (0, 180)) + circle(48, 72, 21, INK) + circle(48, 72, 19, WHITE) + circle(48, 72, 12.6, "#2f55b8", stroke=INK, sw=.8)
    art += arc_text("CONCERNS OF POLICE SURVIVORS", 14.6, 0, 3.6, INK, span=200, cx=48, cy=72, family=SANS) + arc_text("NEW MEXICO CHAPTER", 14.6, 180, 3.6, INK, span=112, inside=True, cx=48, cy=72, family=SANS) + lab(48, 70, "C.O.P.S.", 5.6, WHITE, 19) + path("M39 73H57L48 83Z", WHITE) + "".join(circle(x, y, .9, "#2f55b8") for x, y in ((44, 75.6), (48, 75.6), (52, 75.6), (46, 78.4), (50, 78.4)))
    yellow(k, "COP", "", art + lab(148, 21, "CONCERNS OF", 13, "#1f2a6a", 108) + lab(150, 37, "POLICE SURVIVORS", 13, "#1f2a6a", 143), num=dict(y=42, h=66), side_kw=dict(fill="#1f2a6a", s=5, w=15, ratio=.78, y0=43, y1=111))


@nm("4-H")
def four_h(k):
    k.face = "#f6ef82"
    notch(k, "#a89a3c", dash=None)
    k.add(lab(150, 21, "Land of Enchantment", 14.6, "#7a7a5a", 156, SANS, "700"), zia(270, 21, 5.4, "#8a8a5a", arm=.9, w=.16, gap=.4), fit("motifs.clover", 48, 73, h=68, c="#1f8a4a"))
    number(k, k.number(4), 136, 282, 38, 66, 7, "#1f3444", "#c8c86a")
    k.over(lab(151, 121, "To Make the Best Better", 11, "#5a8a4a", 116, OLDSERIF, "400", style="italic"), lab(151, 136, "New Mexico USA", 14, "#e0606a", 143, SLAB, "800", stroke="#e0606a", sw=.4))
    slots(k)


@nm("Blood Donor")
def blood_donor(k):
    art = g(outline(-32, -36, 74, "none", stroke="#8a2f2c", sw=1.8), 48, 66, rotate=2) + fit("motifs.heart", 29, 65, w=15, c="#d84a6a") + path("M27 62C24 67 25 71 28 71C31 71 32 67 29 62Z", WHITE) + path("M30 71C31 75 30 77 31 80", "none", stroke="#d84a6a", sw=1.2) + "".join(lab(41, y, t, 8, "#3a4048", w, SANS, anchor="start", style="italic") for t, y, w in (("United", 62, 25), ("Blood", 70.6, 22), ("Services", 79, 33)))
    yellow(k, "UB", "Donors are Heroes", art, bands=True, title_kw=dict(size=12.4, w=134, y=18.6, family=SANS), side_kw=dict(s=4.8))


@nm("New Mexico Amigos")
def amigos(k):
    k.face = "#1d3a72"
    k.add(path("M0 0H54L125 77L53 150H0Z", WHITE))
    notch(k, "#0f1f42", dash=None)
    gold = "#f0b82c"
    k.add(lab(148, 22, "NEW MEXICO", 14.6, gold, 124, "'Avenir Next','Gill Sans','Helvetica Neue',Arial,sans-serif", "700"), path("M22 76C40 68 62 66 78 68C90 70 92 62 98 60L97 56L101 60L107 62L101 64C98 72 92 78 80 78C74 78 70 80 66 80C70 74 60 72 48 72C38 72 28 74 22 76ZM44 80C54 76 62 78 70 84C62 80 54 80 44 80ZM76 78L82 86L78 86", "none", stroke=gold, sw=1.3, cap="round", join="round"),
          g(lab(0, 0, "New Mexico", 11.6, "#1d2f6a", 46, "'Bradley Hand','Snell Roundhand',cursive", "700"), 30, 96, rotate=-11), g(lab(0, 0, "Amigos", 22, "#1d2f6a", 58, "'Bradley Hand','Snell Roundhand',cursive", "700"), 80, 96, rotate=-9), path("M54 109C70 104 92 98 110 90", "none", stroke="#1d2f6a", sw=1.2))
    number(k, k.number(4), 134, 272, 36, 64, 6.8, WHITE)
    k.over(lab(150, 128, "OFFICIAL GOODWILL", 7.6, gold, 87, "'Avenir Next','Gill Sans','Helvetica Neue',Arial,sans-serif", "700"), lab(150, 137, "AMBASSADORS OF NEW MEXICO", 7.6, gold, 134, "'Avenir Next','Gill Sans','Helvetica Neue',Arial,sans-serif", "700"))
    slots(k)


@nm("Children's Trust Fund")
def childrens_trust(k):
    k.face = k.lin([(0, "#3a4fc0"), (.14, "#6f9fd8"), (.3, "#cfdce6"), (1, "#dfe2e6")], 0, 0, 1, 0)
    k.add(path("M0 66L18 58L30 68L48 58L66 70L84 62L120 80C104 110 90 130 80 150H0Z", k.lin([(0, "#3fb08a"), (.6, "#7fcfb4"), (1, "#dfe6e6", 0)], 0, 0, 1, 0)), path("M0 60L16 52L30 62L48 52L66 64L84 57L104 70L84 64L66 70L48 58L30 68L16 58L0 66Z", WHITE, .8))
    notch(k, "#6a8a8a", dash=None)
    k.add(path("M27 16L36 26L25 38L15 27Z", "#f4d8e0", stroke="#2a2a5a", sw=1.2), path("M27 16L25 38M15 27L36 26M25 38C30 42 20 44 26 48C30 51 22 53 25 56", "none", stroke="#d84a8a", sw=1.3), path("M36 27C48 36 56 34 68 42", "none", stroke="#3a3a5a", sw=.8))
    k.add(circle(48, 56, 8.6, "#f6e2c8", stroke=INK, sw=1.4), path("M39 52C41 45 55 45 57 51L62 51", "#d8303a", stroke="#8a1a22", sw=1.2), path("M40 66H57L60 84H38Z", WHITE, stroke=INK, sw=1.4), path("M57 68L68 58L70 46M67 58L73 56M40 68L30 80L28 90", "none", stroke=INK, sw=2, cap="round"), path("M38 84H60L62 98H51L49 90L46 100H34Z", WHITE, stroke=INK, sw=1.4),
          path("M37 100L28 114H20M58 98L68 112H76", "none", stroke=INK, sw=2.2, cap="round", join="round"), circle(45, 55, .9, INK), circle(51, 55, .9, INK), path("M44 59Q48 62 52 59", "none", stroke=INK, sw=1), path("M14 118C30 112 60 116 84 112", "none", stroke="#2a8a5a", sw=1.4))
    k.add(lab(148, 19, "New Mexico USA", 9.4, "#cf2a33", 102, SLAB, "800"))
    k.over("".join(lab(94, y, c, 14, "#c8404a", None, CHANCERY, style="italic") for c, y in (("K", 45), ("I", 64), ("D", 83))))
    number(k, k.number(4), 132, 274, 26, 60, 6.6, "#e01f2a", "#f2a0a0")
    k.over(lab(148, 104, "Children's", 14, "#c8506a", 70, CHANCERY), lab(208, 104, "Trust", 14, "#2a4a9c", 36, CHANCERY), lab(249, 104, "Fund", 14, "#2a9a9a", 38, CHANCERY), lab(148, 129, "Never Abuse...Never Neglect", 8.6, "#22408c", 148, SLAB, "800"))
    slots(k)


@nm("Boy Scouts Centennial")
def scouts(k):
    k.face = k.lin([(0, "#f7edcf"), (.45, "#f6dfae"), (1, "#f0c08c")])
    k.add(rect(4, 4, 292, 142, "none", stroke=WHITE, sw=5, rx=7))
    notch(k, "#a88a5a", dash=None, inset=8)
    k.add(lab(149, 22, "BOY SCOUTS OF AMERICA", 8.4, "#4a5a7a", 146, OLDSERIF, "700"), fit("badges.scout_fleur", 52, 66, h=70, line_c="#c0303a", eagle="#2f5a9c"))
    number(k, "2010", 97, 239, 34, 62, 6.8, "#c5262e", "#e8a08a")
    side(k, "BSA", "#8a5a5a", x=258, y0=34, y1=97, w=14, s=3.2, ratio=.82)
    k.over(lab(139, 113, "100 YEARS OF SCOUTING", 13.4, "#3f6a94", 197, "'Copperplate','Copperplate Gothic Light',Georgia,serif", "700"), lab(147, 129, "NEW MEXICO", 9.4, "#a83a34", 84, SANS))
    slots(k)


@nm("Patriot")
def patriot(k):
    import insignia as ins
    k.face = k.lin([(0, "#e8d9b0"), (.4, "#f2c21c"), (.75, "#f6d23a"), (1, "#f7e9a8")], 0, 0, 1, .3)
    k.add(ins.wave(-34, 2, 176, 128, amp=.1, phase=.8, cycles=.9, red="#c8332f", white="#f4efe6", blue="#28306a", canton=.5, skew=-.1), path("M120 0C104 40 110 90 150 150H300V0Z", k.lin([(0, "#f0b81c"), (.6, "#f6d02c"), (1, "#f8ecb0")])))
    k.add(g(zia(0, 0, 25, "#d23a26", arm=1.5, w=.26, gap=.46), 262, 70, rotate=-8), fit("va_military.bald_eagle", 146, 78, h=150, flip=True, dk="#4a2414"))
    k.add(path("M0 128C60 120 120 134 200 126C240 122 280 124 300 120V150H0Z", "#f3e6c0", .6))
    number(k, "0001", 92, 240, 28, 72, 7.2, "#2d2f8c", "#d8c8e4")
    side(k, "US", "#2d2f8c", x=266, y0=32, y1=98, w=21, s=5.4)
    k.over(lab(150, 117, "Support Our Troops", 14.6, "#1f1f3a", 180, SANS, style="italic", stroke="#1f1f3a", sw=.4), lab(148, 135, "New Mexico USA", 9.4, "#5a2a2a", 92, SLAB, "800"))
    slots(k)


@nm("Santa Fe 400th Anniversary")
def santa_fe(k):
    """Cream shading to gold, a black Pueblo-pottery design sweeping along the foot."""
    k.face = k.lin([(0, "#fdfbf4"), (.45, "#fbeccb"), (.8, "#eeb84e"), (1, "#dd9a26")])
    bk, cr = "#1b1713", "#f3dba4"
    k.add(path("M0 60C22 74 42 90 56 104C66 116 78 120 92 119C104 117 112 111 122 108C116 116 118 124 126 127C134 129 142 124 142 116C152 122 158 118 164 113L176 122L194 111L204 118C222 112 238 106 252 101C238 120 216 136 192 150H0Z", bk))
    k.add(path("M0 70C16 80 30 92 42 104C36 114 32 130 32 150H24C24 132 28 114 34 105C24 97 12 90 0 84Z", cr), "".join(path(f"M{3 + i * 6} {92 + i * 3}C{1 + i * 6} {110 + i * 2} {i * 6 - 3} 130 {i * 5 - 8} 150", "none", stroke=cr, sw=1.5) for i in range(5)),
          path("M46 114C58 126 74 132 92 130C100 129 106 126 111 122C114 132 124 137 136 134C142 132 147 128 149 125C160 128 164 124 166 121L170 126C160 138 120 146 70 146H42C42 134 43 124 46 114Z", "#e6a93a"), "".join(path(f"M{50 + i * 7} 147L{52 + i * 7} {128 + i * 1.2:.1f}", "none", stroke=bk, sw=2) for i in range(8)),
          path("M176 129L194 119L203 125L232 113C218 126 204 136 188 146H168Z", "#e6a93a"), "".join(path(f"M{178 + i * 8} {130 - i * 2}L{176 + i * 7} 146", "none", stroke=bk, sw=2) for i in range(5)))
    notch(k, "#a88a4a", fill="#e2a83c", dash=None, inset=5)
    k.add(rect(28, 14, 17, 26, "#e09a1c"), path("M31 34L36 22L42 34ZM31 18H42", WHITE, stroke=WHITE, sw=1), lab(37, 50, "Santa Fe", 11, "#c03a2a", 46, SCRIPT), lab(35, 62, "400", 15, bk, 31, OLDSERIF), lab(37, 68.6, "ANNIVERSARY", 5, bk, 36, SANS), lab(148, 25, "www.SantaFe400th.com", 11.6, "#4a4038", 124, "'Copperplate',Georgia,serif", "700"))
    number(k, k.number(5), 60, 236, 34, 62, 6.8, "#c4262c", "#eec0b0")
    side(k, "SF", "#c4262c", x=258, y0=36, y1=96, w=19, s=5.2)
    k.over(lab(148, 107.6, "NEW MEXICO", 10.4, "#b0522a", 82, "'Copperplate',Georgia,serif", "700"))
    slots(k)


# ------------------------------------------------------------------ state plates

@nm("Turquoise Centennial")
def centennial(k):
    k.face = k.lin([(0, "#27a9b1"), (.5, "#1ba0a8"), (1, "#1a9aa2")])
    k.add(rect(3.4, 3.4, 293.2, 143.2, "none", rx=8, stroke="#e8cf4a", sw=1.2), rect(5.6, 5.6, 288.8, 138.8, "none", rx=7, stroke="#0f7f88", sw=.7))
    gold, wide = "#f7c51c", "'Eurostile Extended','Michroma','Avenir Next Heavy','Arial Black',Arial,sans-serif"
    ray = "".join(rect(14.4, round(-9.6 + i * 5.6, 1), 24 if 0 < i < 3 else 15, 2.4, gold) for i in range(4))
    k.add(g("".join(g(ray, rotate=a) for a in (0, 90, 180, 270)) + circle(0, 0, 13, "#d8472a", stroke=gold, sw=2), 151, 67.4))
    k.over(dies.fit("NM", 25.5, 91, 28.5, 78, 6.6, gold, .8, edge="#b48a10", edge_w=.6), dies.fit("100", 200, 273, 28.5, 78, 6.6, gold, .8, edge="#b48a10", edge_w=.6))
    k.over(lab(150.5, 20.6, "CENTENNIAL 1912-2012", 10.6, WHITE, 143, wide, "700"), lab(148.6, 126.6, "NEW MEXICO", 17.4, WHITE, 150, wide, "800", stroke=WHITE, sw=.4), lab(148.6, 138, "LAND OF ENCHANTMENT", 9.8, gold, 150, wide, "700"))
    k.over(rect(250.6, 114.4, 37, 24.6, "#1c5a66", rx=1.2), lab(273, 124, "JUN", 9, WHITE, 20), lab(269, 137.4, "NEW MEXICO", 4.6, WHITE, 33), lab(256.4, 124, "1", 7.4, WHITE), lab(256.4, 131.4, "3", 7.4, WHITE))
    k.over("".join(rect(x - 6.6, y - 3.7, 13.2, 7.4, "#17171b", rx=3.4) for x, y in ((63, 16.4), (236, 16.4), (61, 133.6), (236, 133.6))))
