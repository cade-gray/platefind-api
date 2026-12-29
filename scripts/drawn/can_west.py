"""Specialty plates of Alberta, British Columbia, Saskatchewan, Quebec, Yukon
and the Northwest Territories, drawn against each registry's own images
(reference-images/<province>)."""

import random

import build_plate_svgs as bp
import dies
import insignia as ins
import motifs
import newengland as ne
from can import INK, WHITE, aribbon, cflag, circle, ellipse, g, holes, lab, line, memorial_cross, mleaf, path, pol, poly, poppy, rect, spray
from kit import CONDENSED, SANS, SERIF, drawn, hills, pine
from newengland import blob

GARA = "'EB Garamond',Garamond,'Hoefler Text',Georgia,serif"
MINION = "'Minion Pro','Crimson Text',Georgia,serif"


def crags(ridge, floor, seed, dark, light, n=3, drop=(14, 46)):
    """Broken rock and snow below a ridge line: slivers falling away from its points."""
    rnd, o = random.Random(seed), ""
    for (x0, y0), (x1, y1) in zip(ridge, ridge[1:]):
        for i in range(n):
            t = (i + rnd.random()) / n
            x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
            for _ in range(2):
                d, lean, w = rnd.uniform(*drop), rnd.uniform(-6, 16), rnd.uniform(3, 9)
                yy = y + rnd.uniform(0, max(2, (floor - y) * .5))
                o += poly(((x, yy), (x + w, yy + d * .35), (x + lean + w * .4, min(floor, yy + d)), (x + lean * .4 - 1, yy + d * .45)), rnd.choice((dark, light, dark)), opacity=round(rnd.uniform(.35, .85), 2))
    return o


def rim(k, c, x=4, w=1.2, r=10, **kw):
    k.over(rect(x, x, 300 - 2 * x, 150 - 2 * x, "none", r, stroke=c, sw=w, **kw))


# ------------------------------------------------------------------ Alberta
AB = "Alberta"


def signature(k, c, x=151, y=39, w=96):
    """The province's name as a flowing signature with its small square."""
    s = w / 104
    o = path("M-52 3C-44 5 -36 -3 -28 -14C-22 -22 -17 -28 -14 -28C-15 -18 -17 -6 -18 2M-34 -6C-26 -9 -18 -10 -10 -10", "none", stroke=c, sw=3, cap="round", join="round")
    o += path("M-10 1C-6 -8 -1 -20 0 -27C-5 -20 -9 -6 -9 1C-6 3 -3 0 -1 -3M2 1C5 -8 9 -19 10 -25C6 -18 2 -6 2 1C6 -8 12 -8 12 -4C12 0 6 3 2 1", "none", stroke=c, sw=2.8, cap="round", join="round")
    o += path("M15 -4C20 -5 22 -9 19 -9C15 -9 13 1 18 1C22 1 25 -5 27 -9C26 -5 25 -1 25 1C27 -6 30 -9 33 -8M39 -18C37 -10 35 -3 36 0C37 2 40 1 42 -2M32 -11H44M53 -7C48 -10 43 -4 44 0C46 3 51 -2 54 -8C52 -3 52 1 54 1C58 1 62 -1 66 -3", "none", stroke=c, sw=2.6, cap="round", join="round")
    k.over(g(o + path("M66 -10H76V3H66ZM69 1C71 -1 72 -5 71 -8", c), x - 10 * s, y, round(s, 3)))


def ab(k, chars, c, x0, x1=290, y=50, h=62, s=7.8):
    k.over(dies.fit(chars, x0, x1, y, h, s, c, .76))


def wrose(r, c="#e8707c", leaf="#2f8a5a", face=None):
    """The wild rose in outline, with a bud and leaves."""
    o = "".join(g(path("M0 2C-26 -10 -30 -44 -12 -52C-4 -54 -2 -48 0 -46C2 -48 4 -54 12 -52C30 -44 26 -10 0 2Z", face or "#fdf0f1", stroke=c, sw=5), rotate=a) for a in range(0, 360, 72))
    o += circle(0, 0, 9, "none", stroke=c, sw=4) + "".join(line(*pol(11, a), *pol(20, a), c, 3) for a in range(0, 360, 45))
    o += path("M-30 34C-50 42 -72 50 -88 64M-52 44C-58 30 -72 26 -82 28C-76 40 -64 46 -52 44Z", leaf, stroke=leaf, sw=5) + path("M-60 10C-78 -4 -84 -30 -70 -44C-56 -32 -54 -10 -60 10Z", "#f6c0c6", stroke=c, sw=5) + path("M20 48C34 60 54 60 64 50C50 40 34 40 20 48Z", leaf)
    return g(o, 0, 0, round(r / 60, 4))


@drawn(AB, "Strong and Free")
def strong_free(k):
    k.face = k.lin([(0, "#a9cfec"), (.5, "#dcebf4"), (1, "#e8f1f4")])
    k.add(poly(((0, 60), (16, 40), (34, 56), (48, 34), (66, 58), (86, 66), (108, 46), (126, 40), (146, 62), (160, 72), (186, 52), (204, 36), (222, 52), (240, 40), (262, 58), (300, 44), (300, 122), (0, 122)), "#a9c0d4"))
    k.add("".join(poly(p, c, opacity=o) for p, c, o in (
        (((48, 34), (66, 58), (60, 84), (44, 66)), "#8ba9c4", .8), (((16, 40), (34, 56), (24, 82)), "#8ba9c4", .7), (((126, 40), (146, 62), (138, 90), (122, 66)), "#8ba9c4", .8), (((204, 36), (222, 52), (214, 84), (200, 62)), "#f0dcb0", .8), (((240, 40), (262, 58), (250, 82)), "#f0dcb0", .7),
        (((108, 46), (126, 40), (118, 58), (100, 62)), WHITE, .8), (((186, 52), (204, 36), (196, 62)), WHITE, .7), (((0, 84), (60, 72), (120, 108), (0, 118)), "#7d9ab4", .55), (((130, 112), (200, 84), (300, 92), (300, 120)), "#8fa8b8", .6))))
    k.add(crags(((16, 40), (48, 34), (86, 66), (126, 40), (160, 72), (204, 36), (240, 40), (300, 50)), 112, 4, "#93aec6", "#eef4f8", 3, (12, 34)))
    k.add(rect(0, 118, 300, 32, k.lin([(0, "#8fc8d0"), (.5, "#5aacb8"), (1, "#3a8ea0")])), path("M0 116C60 112 120 120 180 116L300 112V121H0Z", "#5a7a72"))
    k.add("".join(pine(x, 122 + (x % 7), h, c) for x, h, c in ((248, 44, "#8a9a4a"), (258, 58, "#6a8a4a"), (268, 48, "#a49a48"), (277, 66, "#5a7a42"), (287, 58, "#8a943e"), (296, 70, "#56743c"), (238, 28, "#7a9050"), (4, 26, "#5a7a5a"), (13, 20, "#6a8a62"))))
    k.add(path("M214 150C236 134 268 128 300 126V150Z", "#8a8a58", opacity=.9))
    b = "#1d4a9c"
    signature(k, "#14295c")
    k.over(dies.fit(dies.letters(k.slug), 17, 107, 50, 62, 7.4, b, .74), dies.fit(k.number(4), 160, 286, 50, 62, 7.4, b, .74), g(wrose(12, "#e0506a"), 136, 82))
    k.over(path("M86 129H213L209 136.5L213 144H86L90 136.5Z", "#1a4a94"), lab(149.5, 141, "STRONG AND FREE", 12, WHITE, 110, SANS, "700"))
    rim(k, WHITE, 3, 5)


def ram(s=1, hide="#7a5a3e", dk="#2c2018", horn="#a89272"):
    """A bighorn ram's head from the front, horns curling to the cheeks; about 56 wide."""
    half = path("M-3 -16C-14 -26 -29 -18 -28 -2C-27 11 -14 14 -12 5C-13 -2 -20 1 -19 -4C-17 -11 -8 -11 -4 -6Z", horn, stroke=dk, sw=1.3)
    half += path("M-24 -10L-17 -8M-27 -2L-20 -2M-24 7L-18 3M-17 -18L-13 -11", "none", stroke=dk, sw=.8, opacity=.7) + path("M-7 -6L-15 -4L-9 0Z", hide, stroke=dk, sw=.8)
    face = path("M-7 -14C-3 -17 3 -17 7 -14L8 -2L5 12C4 17 -4 17 -5 12L-8 -2Z", hide, stroke=dk, sw=1) + path("M-5 9C-5 17 5 17 5 9C3 7 -3 7 -5 9Z", "#d8c8b0") + circle(-5, -4, 1.3, dk) + circle(5, -4, 1.3, dk) + path("M-2.6 10L0 12L2.6 10M0 12V14", "none", stroke=dk, sw=1)
    return g(face + half + g(half, 0, 0, -1, 1), 0, 0, s)


@drawn(AB, "Conservation")
def conservation(k):
    k.face = k.lin([(0, "#1c3a5c"), (.6, "#24425e"), (1, "#1a2a3a")])
    k.add(poly(((0, 60), (60, 44), (110, 62), (150, 40), (172, 22), (190, 12), (212, 14), (236, 24), (262, 36), (300, 46), (300, 130), (0, 130)), "#34506c"))
    k.add(crags(((112, 60), (150, 40), (172, 22), (190, 12), (212, 14), (236, 24), (262, 36), (300, 46)), 96, 11, "#24405c", "#8fa6be", 4, (8, 22)))
    k.add(path("M0 96C60 78 120 100 170 84C220 72 260 96 300 82V150H0Z", "#1c3044"), path("M200 130C240 112 270 106 300 104V150H200Z", "#2a4a3c"), path("M0 124C80 116 200 128 300 126V150H0Z", "#3a3426"))
    k.add("".join(line(x, 150, x + (x % 5) - 2, 137 - x % 6, "#6a5c3a", .8) for x in range(2, 300, 5)))
    dk, md, lt = "#2e2016", "#5a3f2a", "#7c5a3c"
    k.add(path("M4 66C10 58 40 58 50 72C54 84 52 108 48 128H4Z", md), path("M30 62C44 66 48 80 46 96L36 92C30 82 28 72 30 62Z", lt, opacity=.8), path("M4 74C14 80 18 100 12 126", "none", stroke=dk, sw=2, opacity=.6), g(ram(.86, "#8a6644"), 37, 50))
    k.add(path("M12 128C12 112 26 104 46 104C58 100 74 104 82 114C88 122 88 134 84 142H12Z", lt), path("M46 104C40 112 40 128 46 142M22 114C18 122 18 132 22 140M74 122C78 130 78 136 76 142", "none", stroke=dk, sw=1.8, opacity=.5), g(ram(.92, "#8f6c4a"), 62, 94), path("M94 140C94 130 104 126 114 128C122 130 126 136 126 142H94Z", md), g(ram(.5, "#7a5a40"), 107, 122))
    signature(k, WHITE, 152)
    ab(k, "CN" + k.number(4), WHITE, 84, 288)
    k.over(lab(151, 142, "WILD STRONG FREE", 15, WHITE, 148, SANS, "700"))
    rim(k, WHITE, 3, 5)


def flame_c(c=INK, gold="#f2b440"):
    """A capital C trailing flames; 64 wide, 54 tall, round the origin."""
    d = "M30 -8H17C15 -14 10 -15 4 -14C-4 -12 -8 -4 -8 4C-7 12 0 14 6 12C11 10 14 7 16 4H28C24 18 12 26 -2 26C-12 26 -20 22 -24 16C-20 17 -17 16 -16 14C-24 14 -30 10 -32 4C-28 6 -24 6 -21 4C-27 1 -30 -4 -30 -9C-26 -5 -22 -4 -18 -5C-22 -9 -23 -14 -21 -18C-18 -14 -15 -13 -12 -14C-12 -20 -8 -26 -2 -27C-3 -24 -2 -22 1 -22C8 -26 16 -27 23 -24L32 -27Z"
    return path(d, gold, stroke=gold, sw=5, join="round") + path(d, WHITE, stroke=WHITE, sw=2.4, join="round") + path(d, c)


@drawn(AB, "Calgary Flames")
def flames(k):
    k.face = "#cf202e"
    signature(k, INK)
    k.over(g(flame_c(), 47, 79, .96))
    ab(k, "FA" + k.number(4), WHITE, 87, 288, 47, 63)
    k.over(g(flame_c(WHITE, "#cf202e"), 95, 127, .3), lab(113, 131.4, "OF", 8.6, WHITE, 11, SANS, "800"), lab(136, 131.6, "RED", 14, WHITE, 28, SANS, "900", style="italic"), lab(184, 131, "LIVES HERE", 10, WHITE, 62, SANS, "400", ls=1))
    rim(k, WHITE, 3, 5)


@drawn(AB, "Edmonton Oilers")
def oilers(k):
    n, o = "#0f2244", "#f05424"
    k.face = o
    k.add(rect(0, 0, 80, 150, n), rect(80, 0, 1.6, 150, WHITE))
    m = circle(0, 0, 31, WHITE) + circle(0, 0, 28.6, n) + circle(0, 0, 26.4, WHITE) + path("M-25 -8H25V8H-25Z", WHITE)
    m += "".join(rect(x, 6, 3.4, h, n) for x, h in ((-19, 9), (-12.6, 14), (-6.2, 17), (.2, 18), (6.6, 16), (13, 12), (18.6, 7))) + lab(0, 7.6, "OILERS", 20, n, 47, "'Rockwell Condensed','Roboto Slab',Georgia,serif", "800")
    m += circle(0, -23, 9, n) + path("M0 -35C-3 -29 -7 -26 -7 -21.6C-7 -13 7 -13 7 -21.6C7 -26 3 -29 0 -35Z", o, stroke=WHITE, sw=1.4)
    k.over(g(m, 42, 79))
    signature(k, INK)
    ab(k, "DA" + k.number(4), WHITE, 87, 288, 47, 63)
    k.over(lab(160, 134, "LET'S GO OILERS", 18, WHITE, 142, CONDENSED, "700"))
    rim(k, WHITE, 3, 5)


def battle_cross(x, base, h):
    """A rifle, bayonet down, under a helmet with boots at its foot."""
    return g(path("M-7 4C-7 -3 7 -3 7 4L9 6H-9Z", INK) + path("M-1.6 5H1.6L2.4 24L1 40H-1L-2.4 24Z", INK) + path("M2 18L6 24M-5 16H5", "none", stroke=INK, sw=2) + path("M-6 35H-1V41H-8ZM1 35H6L8 41H1Z", INK), x, base - h, round(h / 41, 3))


@drawn(AB, "Support Our Troops")
def ab_troops(k):
    k.face = k.lin([(0, "#3f86c4"), (.35, "#a8cce4"), (.62, "#f2f4f0"), (.8, "#c4d0d4"), (1, "#8a9a9c")])
    k.add("".join(blob(((x, y), (x + w * .3, y - 6), (x + w * .7, y - 4), (x + w, y + 1), (x + w * .6, y + 5), (x + w * .2, y + 5)), WHITE, opacity=o) for x, y, w, o in ((60, 26, 90, .6), (170, 18, 120, .55), (110, 52, 130, .7), (0, 44, 80, .6), (200, 60, 110, .6))))
    k.add(hills(114, "#6a8494", 7, 4), hills(122, "#33464e", 6, 1), path("M0 118C60 112 120 126 300 128V150H0Z", "#1c2626"))
    k.add(line(11, 10, 11, 130, INK, 1.6), cflag(12, 32, 36, 22, amp=.14))
    k.add(path("M29 58C30 52 40 51 42 58L43 61L41 62L41 66L37 68L36 71C42 73 45 78 45 86L46 96L43 98L40 88L39 97L41 130H34L31 106L29 130H21L24 100L20 94C15 92 14 82 17 74C20 69 26 67 30 67Z", INK), path("M13 72C12 66 20 63 25 67L27 88C24 96 15 95 13 88Z", INK), path("M44 90L49 112M46 92L41 100", "none", stroke=INK, sw=2.4), "".join(battle_cross(x, 116 + i, h) for i, (x, h) in enumerate(((53, 34), (61, 33), (69, 32), (77, 34)))))
    signature(k, INK, 152)
    ab(k, "AA" + k.number(4), "#1b1c20", 88)
    k.over(g(aribbon(34, "#f0d878", "#a8842c", 17, True), 272, 25, rotate=22), lab(154, 139, "Support Our Troops", 17, "#d8202c", 154, SANS, "800", stroke=WHITE, sw=2.4))
    rim(k, WHITE, 3, 5)


@drawn(AB, "Veteran")
def ab_veteran(k):
    n, r = "#26357c", "#c8242c"
    k.face = "#f4f0e8"
    k.over(lab(118, 40, "Alberta", 32, n, 86, "'Avant Garde','Century Gothic',Futura,sans-serif", "500"), g(wrose(12, r, r, "#f4f0e8"), 206, 25))
    k.over(mleaf(42, 82, 56, r), g(poppy(31, r), 60, 90))
    k.over(dies.fit("VHP", 98, 200, 50, 64, 8, r, .82), dies.fit(k.number(2), 210, 284, 50, 64, 8, r, .82), lab(152, 134, "Veteran", 18, n, 68, "'Avant Garde','Century Gothic',Futura,sans-serif", "500"))
    rim(k, "#c9c4b8", 5, 1.4)


# --------------------------------------------------------- British Columbia
BC = "British Columbia"


def bcparks(k):
    k.over(lab(154, 37, "Beautiful British Columbia", 23, INK, 246, GARA, "500"))
    k.over(dies.fit("PA" + k.number(3) + dies.letters(k.slug, 1), 59, 278, 43, 65, 5.4, INK, .8))
    k.over(lab(56, 127, "Discover", 15.6, INK, 58, GARA, "500"), lab(253, 127, "BC Parks", 15.6, INK, 63, GARA, "500"))
    k.over(rect(95, 114, 37, 30, "none", stroke=WHITE, sw=.8), rect(137, 114, 68, 30, "none", stroke=WHITE, sw=.8))
    rim(k, WHITE, 4, 1)
    rim(k, INK, 1, 2, 11)


@drawn(BC, "BC Parks: Kermode Bear")
def kermode(k):
    k.face = k.lin([(0, "#6f8a4c"), (.3, "#9ab86c"), (.7, "#8fb45c"), (1, "#5c8f3a")])
    r = random.Random(8)
    k.add("".join(rect(x, 0, w, 60, "#7a7458", opacity=.5) for x, w in ((62, 7), (92, 10), (150, 6), (178, 12), (226, 8), (262, 10))))
    k.add("".join(ellipse(r.uniform(0, 300), r.uniform(4, 88), r.uniform(10, 26), r.uniform(6, 15), r.choice(("#b4cc84", "#86a858", "#a4c474", "#6f9448")), opacity=.5) for _ in range(34)))
    k.add("".join(path(f"M{x:.0f} 150Q{x + 2:.0f} {y + 12:.0f} {x + d:.0f} {y:.0f}", "none", stroke=c, sw=1.2) for x, y, d, c in ((r.uniform(0, 300), r.uniform(100, 128), r.uniform(-6, 6), r.choice(("#6fa844", "#4c8430", "#96c468"))) for _ in range(120))))
    k.add("".join(circle(r.uniform(60, 296), r.uniform(108, 144), r.uniform(1.2, 2.2), "#f4d838") for _ in range(34)))
    c, d, l = "#e6d5b8", "#a88e68", "#f7eedb"
    o = path("M-4 74C8 62 44 62 54 78C60 94 58 124 54 152H-6Z", c) + path("M38 72C54 76 60 98 54 152H42C46 126 46 98 38 72Z", "#cdb792", opacity=.8)
    fur = random.Random(2)
    o += "".join(path(f"M{x:.0f} {y:.0f}q{fur.uniform(-2, 2):.1f} 5 {fur.uniform(-1, 3):.1f} 10", "none", stroke=fur.choice((d, l, l)), sw=1.1, opacity=.6) for x, y in ((fur.uniform(0, 54), fur.uniform(84, 140)) for _ in range(60)))
    for x, s in ((8, 1), (53, -1)):
        o += circle(x, 44, 8, c, stroke=d, sw=1.2) + circle(x + s, 45, 4.4, "#b89478")
    o += path("M8 50C10 38 22 33 30 33C40 33 50 38 53 50C56 60 50 68 44 74C40 82 34 86 30 86C26 86 20 82 16 74C10 68 5 60 8 50Z", l, stroke=d, sw=1.2) + path("M8 52C10 64 14 70 20 76C16 64 16 56 20 46ZM53 52C51 64 47 70 41 76C45 64 45 56 41 46Z", c)
    o += path("M24 58C24 52 37 52 37 58L40 72C40 80 21 80 21 72Z", "#fdf8ec") + path("M25 66C25 62 36 62 36 66C36 70 32 72 30.5 72C29 72 25 70 25 66Z", "#6a4a44") + path("M30.5 72V76M25 78C28 80.6 33 80.6 36 78", "none", stroke="#8a6a54", sw=1.3) + path("M18 54.6L23 53.6M43 54.6L38 53.6", "none", stroke="#b89a74", sw=1.4) + circle(21.4, 58, 1.9, "#2c1f16") + circle(39.6, 58, 1.9, "#2c1f16")
    k.add(o)
    bcparks(k)


@drawn(BC, "BC Parks: Purcell Mountains")
def purcell(k):
    k.face = k.lin([(0, "#c0b4d4"), (.35, "#dcc0cc"), (.65, "#f2c4b0"), (1, "#e8b4a4")])
    k.add("".join(ellipse(x, y, w, h, "#f8dccc", opacity=.45) for x, y, w, h in ((210, 30, 90, 6), (120, 52, 70, 5), (250, 66, 70, 7), (60, 22, 60, 5))))
    k.add(poly(((0, 52), (14, 46), (24, 38), (32, 26), (44, 34), (52, 44), (64, 62), (78, 76), (92, 90), (108, 102), (122, 100), (136, 106), (154, 118), (174, 122), (200, 124), (222, 128), (250, 112), (268, 104), (284, 92), (300, 80), (300, 150), (0, 150)), "#7a9ccc"))
    ridge = ((0, 52), (14, 46), (24, 38), (32, 26), (44, 34), (52, 44), (64, 62), (78, 76), (92, 90), (108, 102))
    k.add(crags(ridge, 104, 5, "#3a5a90", "#dce7f5", 3, (12, 34)), crags(((122, 100), (136, 106), (154, 118), (200, 124)), 134, 6, "#4a6aa0", "#e4edf8", 3, (6, 16)))
    k.add(path("M0 92C20 84 44 92 60 104C84 116 120 122 160 134C200 142 220 146 230 150H0Z", "#c8d9ef", opacity=.92), path("M10 100C30 98 50 110 70 122C60 128 40 124 20 114ZM100 124C130 128 160 138 180 146H120C110 140 104 132 100 124Z", "#eef4fb"), path("M0 118C24 122 44 132 60 150H0Z", "#9db9de"))
    k.add(poly(((300, 80), (284, 92), (268, 104), (250, 112), (222, 128), (206, 150), (300, 150)), "#56749f"), crags(((222, 128), (250, 112), (268, 104), (284, 92), (300, 80)), 148, 9, "#38568a", "#c4d5ea", 3, (12, 30)))
    bcparks(k)


@drawn(BC, "BC Parks: Porteau Cove")
def porteau(k):
    k.face = k.lin([(0, "#8fa4ac"), (.25, "#d8d4bc"), (.55, "#f6dc9c"), (.72, "#eec070"), (1, "#a8844c")])
    k.add(path("M130 92C160 72 190 78 214 62C240 56 268 74 300 82V112H130Z", "#e0b070", opacity=.8), path("M170 100C210 88 260 92 300 90V112H170Z", "#c8954c", opacity=.7))
    r = random.Random(3)
    k.add(path("M0 44C20 34 44 44 62 56C86 70 104 88 128 100L150 112H0Z", "#6a6a34"))
    k.add("".join(pine(x, y, h, c) for x, y, h, c in ((r.uniform(0, 120), 0, r.uniform(18, 34), r.choice(("#4c5a2c", "#7a7430", "#b4983c", "#5e6a30"))) for _ in range(46)) for y in (56 + x * .46 + (h % 5) * 4,)))
    k.add("".join(ellipse(x, 100 + (x * 7) % 9, 9, 6, c, opacity=.9) for x, c in ((6, "#e0b83c"), (22, "#c89c30"), (40, "#d8b040"), (60, "#a88c34"), (78, "#c4a03c"), (98, "#98843a"))))
    k.add(rect(0, 112, 300, 38, k.lin([(0, "#b8904c"), (.4, "#c8a468"), (1, "#7a7058")])), "".join(line(x, y, x + 22, y, c, .9) for x, y, c in ((r.uniform(0, 280), r.uniform(114, 146), r.choice(("#f2d694", "#8a7450", "#e4c07c"))) for _ in range(60))))
    k.add(poly(((286, 112), (290, 90), (296, 84), (300, 76), (300, 114)), "#7a6a2c"), path("M176 113H204L200 117H181ZM188 113V106H190V113Z", "#4a3c24"))
    bcparks(k)


@drawn(BC, "Veteran")
def bc_veteran(k):
    k.face = k.lin([(0, "#8fd2ea"), (.5, "#a8dff0"), (1, "#c8ecf6")])
    d, m = "#26282e", "#5c6470"
    k.add(path("M4 28C8 22 18 20 24 28L26 36L23 42L30 46L42 34C40 28 50 26 54 33L56 42L50 48L56 58L52 78L46 92L44 116L54 132L70 146H0V34Z", d), path("M2 30C4 20 22 18 26 30C18 27 10 27 2 30ZM38 35C40 25 54 24 58 35C52 32 44 32 38 35Z", m) + path("M14 52L24 74L20 100M38 52L42 72L34 84", "none", stroke=m, sw=2.2), path("M2 118L40 122L64 146H0Z", "#f4f8fa"), path("M0 128L22 122L40 132L56 146H0Z", "#c4d8e4"))
    k.over(g(poppy(17, "#f0602c"), 33, 94))
    k.over(lab(146, 35, "VETERAN", 19, INK, 94, "Optima,'Gill Sans',Candara,sans-serif", "500"), cflag(254, 15, 29, 15, wave=False))
    k.over(dies.fit(k.number(3) + "V" + dies.letters(k.slug, 2), 57, 284, 43, 65, 6, INK, .8), lab(67, 128, "British", 15, INK, 43, MINION, "400"), lab(248, 128, "Columbia", 15, INK, 66, MINION, "400"))
    holes(k, ((64, 13), (235, 13), (64, 142), (235, 142)), "#2c3034", None, 8, 2.6)
    rim(k, "#d8dde0", 3, 5)


@drawn(BC, "Memorial Cross")
def bc_cross(k):
    p = "#5c4a86"
    k.face = "#fdfdfe"
    k.over(lab(150, 32, "Memorial Cross Recipient", 18, p, 183, MINION, "700", style="italic"), cflag(257, 18, 29, 14, wave=False), g(memorial_cross(64), 42, 74))
    k.over(dies.fit("MC" + k.number(3) + "R", 80, 283, 43, 64, 8, p, .8), lab(49, 127, "British", 16, p, 46, MINION, "600"), lab(249, 127, "Columbia", 16, p, 70, MINION, "600"))
    k.over(rect(95, 115, 37, 30, "none", 2, stroke="#d0d3da", sw=1), rect(137, 115, 68, 30, "none", 2, stroke="#d0d3da", sw=1))
    rim(k, "#c4c8d0", 4, 1.4)


@drawn(BC, "Ham Radio")
def bc_ham(k):
    b = "#2456b4"
    k.face = "#f6f9f4"
    k.over(lab(150, 38, "Beautiful British Columbia", 23, b, 250, MINION, "400"), dies.fit("VE7" + dies.letters(k.slug), 34, 268, 44, 64, 5.4, b, .84), g(bp.bc_flag(0, 0, 25), 13, 117))
    holes(k, ((63, 12), (236, 12), (63, 134), (236, 134)), "#2c3034", None, 9, 3)
    rim(k, "#c9d0c9", 3, 3)


# -------------------------------------------------------------- Saskatchewan
SK, SKG = "Saskatchewan", "#128a58"


def sask(k, x=157, w=162, flag=False, tag=None, tx=150, tw=None, tc=SKG, size=17):
    k.face = "#dfe5e3"
    k.over(lab(x, 34, "Saskatchewan", 24, SKG, w, MINION, "400"))
    if flag:
        k.over(rect(257.6, 21.4, 30, 15, "#33363a"), cflag(256.4, 20, 30, 15, wave=False))
    if tag:
        k.over(lab(tx, 134, tag, size, tc, tw, MINION, "500", style="italic"))
    holes(k, ((60, 14), (241, 14), (60, 135), (241, 135)), "#fbfcfc", None, 3.4)
    rim(k, "#aab2b0", .8, 1, 12)


def sk_serial(k, chars, x0, x1, y=53, h=62, s=8.2):
    k.over(dies.fit(chars, round(x0 + .9, 2), round(x1 + .9, 2), y + 1.2, h, s, "#f8fbfa", .8), dies.fit(chars, x0, x1, y, h, s, SKG, .8))


def retro(k, foot, fw):
    c = "#149462"
    k.face = c
    rim(k, WHITE, 6, 3, 9)
    rim(k, "#0c6a44", 9, 1, 7)
    f = "'Eurostile','Bank Gothic','Helvetica Neue',Arial,sans-serif"
    k.over(lab(154, 36, "SASKATCHEWAN", 17, WHITE, 214, f, "400"), lab(154 if foot == "COLLECTOR" else 151, 127, foot, 17, WHITE, fw, f, "400"))
    holes(k, ((62, 16), (237, 16), (62, 134), (237, 134)), "#f4f7f5", None, 3.4)


@drawn(SK, "Collector")
def collector(k):
    retro(k, "COLLECTOR", 162)
    n = k.number(6)
    n = ("1" + n[1:])
    k.over(dies.fit(n[:3], 26, 122, 44, 60, 7.4, WHITE, .8), rect(134, 71, 20, 6, WHITE), dies.fit(n[3:], 165, 278, 44, 60, 7.4, WHITE, .8))


@drawn(SK, "Memorial Cross")
def sk_cross(k):
    sask(k, 153, 162, True, "Memorial Cross Recipient", 151, 162, "#6a3a94", 17)
    k.over(g(memorial_cross(62), 42, 82))
    sk_serial(k, "M" + k.number(4), 88, 264, 53)


@drawn(SK, "Rider Pride")
def rider(k):
    sask(k, 150, 158, tag="Pride Lives Here", tx=154, tw=126, tc="#1c5a3c", size=18)
    d = "M-26 -20H40L24 18H-40Z"
    o = path(d, INK, stroke=WHITE, sw=1.4) + path("M-14 -17H26L12 15H-26Z", "#12784c") + "".join(path(f"M{-15 - i * 3:.1f} {-10 + i * 7.4:.1f}H{23 - i * 3.2:.1f}l-.8 2H{-15.8 - i * 3:.1f}Z", WHITE) for i in range(4))
    for x in (-27, 26):
        o += "".join(g(path("M0 0C-4 -2 -4 -6 -1 -8C0 -5 0 -3 0 0ZM0 0C4 -2 5 -5 4 -8C1 -6 0 -3 0 0Z", WHITE), x + 4 - i * 3.6, -8 + i * 8.6, .9, rotate=20) for i in range(4))
    s = lab(0, 19, "S", 56, WHITE, 36, "Georgia,'Bodoni 72',serif", "700", stroke=INK, sw=3, style="italic")
    k.over(g(o + s, 53, 82))
    sk_serial(k, "R" + k.number(4), 106, 283, 46)


@drawn(SK, "Vintage Rider")
def vintage_rider(k):
    retro(k, "RIDER NATION", 184)
    d = "#12613f"
    o = circle(0, 0, 33, WHITE) + circle(0, 0, 30.6, d) + circle(0, 0, 28.6, WHITE) + spray(24.6, 12, d, WHITE, 172, 24, 4.6, 8) + spray(24.6, 12, d, WHITE, -172, -24, 4.6, 8)
    k.over(g(o + lab(0, 14, "S", 40, d, 25, "Georgia,'Bodoni 72',serif", "700", style="italic"), 52, 75), dies.fit(k.number(5), 99, 281, 45, 58, 7.6, WHITE, .78))


@drawn(SK, "Saskatchewan Rush")
def rush(k):
    sask(k, 150, 164, tag="Rush Nation", tx=154, tw=113, size=20)
    l = "#8ac83c"
    o = path("M-42 14L-34 -16L-20 -22L4 -16L38 -24L42 -18L14 -4L10 14L-14 18L-36 20Z", INK, stroke=INK, sw=4, join="round") + path("M-40 13L-33 -15L-20 -20L4 -14L37 -22L39 -18L12 -5L8 12L-14 16L-35 18Z", l)
    o += lab(-12, 9, "Rush", 27, INK, 48, "'Brush Script MT','Snell Roundhand',cursive", "900", stroke=INK, sw=1.4, rotate=-7) + lab(-5, 14.6, "LACROSSE CLUB", 4.6, INK, 30, SANS, "800", rotate=-5) + path("M12 -11L36 -19", "none", stroke=INK, sw=1.4)
    k.over(g(o, 50, 77, .96))
    sk_serial(k, "RUSH1", 93, 279, 46)


@drawn(SK, "Saskatchewan SPCA")
def spca(k):
    b = "#1a4f9c"
    sask(k, 149, 163, tag="Respect for Animals", tx=150, tw=123, size=16)
    o = path("M0 -20L22 -4L14 19H-14L-22 -4Z", b) + path("M-15 -5C-8 -13 2 -13 12 -11L17 -5L8 -3C-2 -7 -8 -5 -13 -2Z", "#dfe5e3") + path("M-12 17V4L-15 1L-12 -2L-6 0L-3 5L3 9L4 17ZM5 17C4 12 6 9 8 8L8 3L10.6 5L13 3L13 9L13 17Z", "#dfe5e3")
    k.over(g(o, 55, 70), lab(52, 94.4, "SASKATCHEWAN", 5.6, b, 42, SANS, "800"), lab(52, 107, "SPCA", 14, b, 43, "Verdana,'Helvetica Neue',Arial,sans-serif", "800"))
    sk_serial(k, "S" + k.number(4), 98, 268, 47, 59)


@drawn(SK, "Support Our Troops")
def sk_troops(k):
    sask(k, 146, 134)
    r = "#d23a4a"
    k.add(ne.clip(k, path("M0 0H96C70 30 60 44 40 58C24 66 10 66 0 70Z", "#f4eeee") + path("M0 0H26C18 24 10 40 0 46Z", r, opacity=.55) + g(mleaf(0, 0, 82, r), 40, 28, rotate=-14, opacity=.92) + path("M0 74C30 70 52 62 84 40C74 66 52 84 0 92Z", r, opacity=.7) + path("M96 0H168C140 14 118 22 100 40C98 24 96 12 96 0Z", r, opacity=.22), "M0 0H170L90 96H0Z"))
    k.add(path("M0 88L14 86L20 78L15 70L16 62L36 60L35 72L33 80L46 88L46 82L50 78L46 72V66L58 64L62 72L60 80L62 88L74 90L78 84L74 80L70 74L92 72L88 82L87 88L98 94L102 120C160 126 230 124 300 136V150H0Z", INK))
    k.over(g(aribbon(46, "#eec64a", "#a8842c", 17, True), 27, 118, rotate=12), lab(156, 139, "Support Our Troops", 17, WHITE, 132, MINION, "500", style="italic"))
    k.over(circle(62, 135, 3.4, "#fbfcfc"), circle(243, 135, 3.4, "#fbfcfc"))
    k.over(dies.fit("T" + k.number(3), 106, 282, 40, 76, 9.6, SKG, .82))


@drawn(SK, "Veteran")
def sk_veteran(k):
    sask(k, 153, 162, True, "Veteran", 150, 59, "#2c3034", 19)
    a, b, c, d = "#c4c7c9", "#94989b", "#66696d", "#34373b"
    o = path("M0 60C10 50 22 47 34 48C50 48 60 58 64 72L74 104L90 150H0Z", b) + path("M30 92L58 90L66 150H34Z", c, opacity=.55) + path("M0 96C10 100 20 118 22 150H0Z", c, opacity=.7)
    o += path("M20 26C20 38 24 46 34 48C44 46 47 36 46 24Z", a, stroke=d, sw=.9) + path("M20 28C21 40 25 46 30 48L26 52L16 50C20 44 19 34 20 28Z", c)
    o += path("M16 20C17 11 24 7 34 7C44 7 50 12 51 19C40 15 27 15 16 20Z", a, stroke=d, sw=1) + path("M9 25C16 15 46 11 57 21C54 27 44 24 33 25C24 26 14 29 9 25Z", b, stroke=d, sw=1) + path("M12 25C24 20 44 18 55 21", "none", stroke=d, sw=.8)
    o += path("M27 32H33M39 31H44M36 32L38 38L34 39M31 43C35 41 39 41 42 42", "none", stroke=d, sw=1.4) + path("M26 50L34 56L43 49", "none", stroke=d, sw=1.4)
    o += path("M6 62C14 56 26 60 28 70L30 78L54 72L58 80L34 90C24 92 14 88 8 78Z", a, stroke=d, sw=1) + path("M60 62C68 70 70 78 64 84L54 80Z", a, stroke=d, sw=1) + path("M46 72C52 67 64 69 65 75C65 82 54 85 48 82Z", a, stroke=d, sw=1) + path("M50 76H62M50 79H61", "none", stroke=d, sw=.8)
    o += path("M52 84L49 132L54 142H59L61 132L60 84Z", c, stroke=d, sw=1) + path("M34 58V72M20 92L14 150M38 92L36 150M70 100L78 150", "none", stroke=d, sw=.9, opacity=.7)
    k.add(o)
    k.over(g(poppy(18), 77, 86), circle(60, 135, 3.4, "#fbfcfc"))
    sk_serial(k, "V" + k.number(4), 99, 290, 54, 60)


# ------------------------------------------------------------------- Quebec
QC = "Quebec"


def quebec(k, c, x, square=None):
    k.over(rect(x, 9, 25, 25, square or c), motifs.tall_fleur(x + 12.5, 21.5, 19, WHITE), lab(x + 29.5, 33, "Québec", 25, c, 97 if square else 89, SANS, "500" if square else "700", anchor="start"))


@drawn(QC, "Veterans")
def qc_veteran(k):
    b = "#17467f"
    k.face = k.lin([(0, "#f0e8dc"), (.45, "#ead8c6"), (.72, "#e6bea4"), (1, "#dc9c84")], 0, 0, 1, 0)
    r = random.Random(5)
    k.add("".join(line(x, 150, x + r.uniform(-4, 4), y, "#8a7a4a", .8) for x, y in ((r.uniform(214, 298), r.uniform(70, 110)) for _ in range(28))))
    def face(skin, shade):
        """A head in profile looking left, brow to collar; 44 wide."""
        o = path("M6 6C2 12 1 18 2 23L-5 34C-6 36 -3 37 -1 37L-2 41L1 43L-1 47C0 50 0 52 -1 55C0 60 6 61 12 59L18 57C20 66 20 74 16 84H52C46 70 46 50 48 34C50 14 40 0 24 0C14 0 9 2 6 6Z", skin, stroke=d, sw=1)
        return o + path("M18 57C28 52 34 44 36 30L48 28C46 50 46 70 52 84H30C34 72 30 62 18 57Z", shade, opacity=.75) + path("M5 24L13 22M6 28C9 26 12 27 13 29M-1 43L7 43M2 50C5 51 8 50 9 48M20 30C24 34 22 46 16 50", "none", stroke=d, sw=1.4) + path("M34 28C39 26 41 32 38 38C36 42 33 40 33 36Z", skin, stroke=d, sw=1)
    d = "#4e3c38"
    k.add(path("M150 150C156 128 176 116 204 112C232 116 246 132 250 150Z", "#7d6458"))
    k.add(g(face("#c49e86", "#94705e"), 164, 34, 1.1), path("M160 44C158 20 178 6 200 7C224 9 236 26 233 44C214 34 186 36 160 44Z", "#6e584e", stroke=d, sw=1), path("M156 46C176 34 214 32 237 44L236 48C212 40 180 42 158 50Z", d))
    k.add(g(face("#e2c4ac", "#b89480"), 143, 46, .92), path("M137 52C138 36 152 28 166 30C178 32 184 42 182 52C168 46 152 46 137 52Z", "#8a7264", stroke=d, sw=1), path("M130 54C144 46 166 44 184 52L183 55C166 50 148 52 133 58Z", d))
    k.add("".join(g(poppy(z, "#e2452e", "#a02a20"), x, y, opacity=.92) for x, y, z in ((212, 74, 7), (228, 96, 9), (252, 66, 6), (268, 92, 10), (286, 74, 7), (244, 118, 10), (284, 118, 11), (262, 136, 8), (222, 126, 6), (293, 98, 6))))
    quebec(k, "#1a5a94", 88, "#1a5a94")
    k.over(lab(49, 34, "VÉTÉRANS", 11.4, "#d8242c", 63, SANS, "800"), dies.fit("123" if k.number(3) == "000" else k.number(3), 26, 128, 43, 65, 9, b, .8), dies.fit(dies.letters(k.slug), 172, 284, 43, 65, 9, b, .8))
    k.over(g(poppy(13), 32, 127), lab(150, 137, "Je me souviens", 20, "#1a5a94", 151, SANS, "500"))
    rim(k, WHITE, 3, 5)
    rim(k, "#1a4a84", 5.5, 2, 9)


@drawn(QC, "Electric Vehicle")
def qc_electric(k):
    c, l = "#17601f", "#7ab84a"
    k.face = "#ffffff"
    k.over(rect(4.5, 4.5, 291, 141, "none", 10, stroke=c, sw=6))
    quebec(k, c, 93)
    k.over("".join(rect(x, y, 39, 22, WHITE, 3, stroke="#c4c8c4", sw=1.2) for x, y in ((12.5, 12), (248, 12), (248, 114))), rect(12.5, 114, 39, 22, "#eef6e6", 3, stroke=l, sw=1.4))
    k.over(g(path("M7 -5.6A9 9 0 1 1 0 -9", "none", stroke=l, sw=1.8) + path("M0 -12V-6", "none", stroke=l, sw=1.8) + path("M-6 1L-4 -3H4L6 1V5H4V6.4H2.4V5H-2.4V6.4H-4V5H-6Z", l) + rect(-3, -1.8, 6, 2.4, "#eef6e6"), 32, 125, .98))
    k.over(dies.fit("L" + k.number(2), 17, 127, 42, 65, 9, c, .82), dies.fit("VE" + dies.letters(k.slug, 1), 174, 286, 42, 65, 9, c, .82), lab(151, 133, "Je me souviens", 17, c, 128, SANS, "700"))


# ------------------------------------------------------------------ the North
@drawn("Yukon", "Veteran")
def yukon(k):
    r = "#d0262b"
    k.face = "#fbfbf9"
    k.add(bp.klondike_rules(), rect(0, 113, 300, 37, "#4a9ae0"), rect(0, 115.6, 300, 1.6, WHITE), bp.prospector(9, 28, .66))
    k.over(lab(154, 29, "The Klondike", 21, r, 118, SERIF, "700"), dies.fit(k.number(4), 80, 230, 39, 64, 6.4, "#141414", .8))
    k.over(g(poppy(21), 268, 72), ins.arc_text("LEST WE FORGET", 25.5, 0, 6.4, INK, span=136, family=SANS, cx=268, cy=72), ins.arc_text("VETERAN", 25.5, 180, 6.4, INK, span=88, family=SANS, inside=True, cx=268, cy=72))
    k.over(lab(151.8, 138.6, "Yukon", 32, WHITE, 78, SERIF, "700", style="italic"), lab(150, 137, "Yukon", 32, r, 78, SERIF, "700", style="italic"))
    rim(k, "#1a1a1a", 1.4, 2, 11)


@drawn("Northwest Territories", "Veteran")
def nwt(k):
    r = "#7c1f22"
    k.face = "#eceef0"
    k.shape = bp.BEAR_NWT
    f = CONDENSED
    k.over(path(bp.BEAR_NWT, "none", stroke=r, sw=5), rect(190, 16, 26, 17, "none", stroke="#c4c8cc", sw=.8))
    k.over(lab(105, 40, "LEST WE FORGET", 18, r, 138, f, "700"), dies.fit("VET" + k.number(3), 28, 228, 46, 50, 7, r, .8), lab(127, 112, "NORTHWEST TERRITORIES", 14.6, r, 176, f, "700"))
    k.over(g(poppy(12, "#a8262c"), 137, 126))
