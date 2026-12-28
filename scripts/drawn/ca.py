"""California's plates, drawn against the pictures on the DMV's special interest
and license plate pages (dmv.ca.gov, Dec 2026); references are in
reference-images/california/. Special interest plates share a red brush-script
California between two small sticker boxes, a dark navy serial in tall dies, a
picture at the left or behind the number, and the cause along the foot. The
older standard designs, still on the road and renewable, are at the end."""

import math
import random

import dies
import insignia as ins
from kit import OLDSERIF, SANS, circle, drawn, ellipse, g, line, path, rect, star
from mt import CON, T
from newengland import blob, clip
from northwest import WHITE, blooms, clouds

RED, NAVY, BLUE = "#c8202e", "#17214c", "#2c3596"
BRUSH = "'Brush Script MT','Segoe Script','Snell Roundhand',cursive"
SILVER = "#eceded"


def ca(design):
    return drawn("California", design)


def script(c=RED, w=160, x=148, y=37.6, size=44):
    """The signature California, its last stroke run out to the right."""
    s = T("California", size, c, w, x=x, y=y, family=BRUSH, weight="400", stroke=c, sw=.7)
    return g(s + path(f"M{x + w / 2 - 6} {y - 1}q8 2.4 20 1.4", "none", stroke=c, sw=3, cap="round"), 0, 0)


def boxes(c="#d89aa0"):
    return "".join(rect(x, 11, 40, 21, "none", stroke=c, sw=.9) + T(t, 5.4, c, 9, x=x + 20, y=y) for t, x, y in (("MO", 14, 23.5), ("YR", 246, 20.5))) + rect(262, 23, 11, 2.6, c)


def bolts(c="#e2e3e4", edge="#a8abb0"):
    return "".join(circle(x, y, 3, c, stroke=edge, sw=.7) for x in (64, 236) for y in (12, 138))


def num(k, x0=66, x1=286, c=NAVY, chars=None, y=48, h=70, s=8.4, ratio=.78):
    return dies.fit(chars or dies.letters(k.slug, 3) + k.number(3), x0, x1, y, h, s, c, ratio)


def F(body, c=RED, w=None, size=10.6, y=142, x=150, family=SANS, weight="800", **kw):
    return T(body, size, c, w, x=x, y=y, family=family, weight=weight, **kw)


def base(k, face=SILVER, name=RED, box="#d89aa0", bolt=("#e2e3e4", "#a8abb0"), **kw):
    k.face = k.lin(face) if isinstance(face, list) else face
    if box:
        k.add(boxes(box))
    k.add(bolts(*bolt), script(name, **kw))


def caps(c=RED, w=158, y=36, size=21, weight="600"):
    """The spaced capitals of the block-letter plates."""
    return T("CALIFORNIA", size, c, w, x=150, y=y, weight=weight)


# ------------------------------------------------------------ special interest

@ca("1960s Legacy")
def legacy_1960s(k):
    gold = "#ecb92c"
    k.face = "#121214"
    k.add(bolts("#d8d8d8", "#5a5a5c"), rect(4, 4, 292, 142, "none", rx=8, stroke="#2a2a2c", sw=1.4), caps(gold, 164, 40, 24))
    k.over(num(k, 38, 264, gold, chars="KRB" + k.number(3), y=54, h=68, s=8.2, ratio=.74))


@ca("Coastal Commission Whale Tail")
def whale_tail(k):
    base(k, [(0, "#5a9ce0"), (.35, "#a8d0f0"), (.62, "#e4f2fa"), (.68, "#e4f2fa")], box="#b8506a", bolt=(WHITE, "#7a9ac0"))
    sea = rect(0, 100, 300, 50, k.lin([(0, "#6aa8dc"), (.35, "#2f72c4"), (1, "#1f56a8")]))
    r = random.Random(3)
    sea += path("".join(f"M{r.uniform(0, 290):.0f} {r.uniform(103, 146):.0f}q6 -3 {r.uniform(9, 20):.0f} 0" for _ in range(70)), "none", stroke="#a8d0f4", sw=1.1, opacity=.8)
    tail = path("M142 124C146 112 146 98 140 88C128 74 100 72 82 66C64 60 52 46 48 32C60 38 78 40 98 40C120 40 140 46 151 57C162 46 182 40 200 40C218 40 236 34 246 24C246 42 236 58 220 66C202 74 176 74 164 88C158 98 158 112 163 124Z", k.lin([(0, "#8a8e96"), (.5, "#63676f"), (1, "#4c5058")]))
    tail += path("M151 58C152 76 151 100 152 122M100 46C116 48 134 54 144 64M204 46C186 48 168 54 158 64", "none", stroke="#3f434a", sw=1.4, opacity=.6) + "".join(circle(round(r.uniform(64, 234), 1), round(r.uniform(44, 62), 1), round(r.uniform(.5, 1.3), 1), "#d4d8de") for _ in range(40))
    k.layers.insert(0, clouds(((40, 78, 34), (90, 90, 40), (250, 74, 40), (214, 90, 36), (280, 92, 30)), WHITE, .85) + sea + tail + "".join(circle(round(152 + r.gauss(0, 14), 1), round(r.uniform(108, 126), 1), round(r.uniform(1.4, 5), 1), WHITE, .85) for _ in range(46)))
    k.over(num(k, 46, 262, y=50, h=66), F("PROTECT OUR COAST & OCEAN", WHITE, 166, 9.6, 141, stroke="#1c4a94", sw=1.4))


@ca("Arts Council")
def arts_council(k):
    base(k)
    hues = ("#e8c43c", "#d8843c", "#3a7ac8", "#8a5a34", "#e8c43c")
    for i, (x, top) in enumerate(((16, 22), (26, 34), (35, 46), (44, 52), (52, 60))):
        k.add(path(f"M{x - 2} 134L{x - 1} {top}h3L{x + 3} 134Z", hues[i]), line(x + 3, 134, x + 2, top, "#2a3f8a", .8))
        for a in range(-150, 60, 34):
            t = math.radians(a)
            ex, ey = 13 * math.cos(t), 9 * math.sin(t)
            k.add(path(f"M{x} {top}Q{x + ex * .5:.1f} {top + ey - 4:.1f} {x + ex:.1f} {top + ey + 4:.1f}Q{x + ex * .5:.1f} {top + ey + 1:.1f} {x} {top + 2}Z", ("#2a9a6a", "#2f8ad0", "#1c6a4a", "#3ab0a8")[(i + a) % 4]))
    k.add(path("M0 108C24 106 48 116 66 132H0Z", "#c8dc4a"), path("M0 114C22 112 44 122 58 134H0Z", "#4ab08a"), circle(254, 108, 21, "#f0921c"), path("M233 108A21 21 0 0 0 275 108Z", "#e86a24"), rect(58, 127, 242, 4, "#f2d03c"), rect(0, 131, 300, 12, "#2a56b8"), rect(0, 136, 300, 2, "#8ac4e8"), rect(0, 143, 300, 7, "#f2d03c"), path("M236 139H272M244 134H264", "none", stroke="#f0b43c", sw=1.6))
    k.over(num(k, 64, 282, y=50, h=68))


@ca("Breast Cancer Awareness")
def breast_cancer(k):
    base(k, "#e2a4d0", box="#c8305a", bolt=(WHITE, "#b87aa8"))
    rays = "".join(path(f"M28 76L{28 + 340 * math.cos(math.radians(a)):.0f} {76 + 340 * math.sin(math.radians(a)):.0f}L{28 + 340 * math.cos(math.radians(a + 9)):.0f} {76 + 340 * math.sin(math.radians(a + 9)):.0f}Z", "#f4d0ea", .6) for a in range(0, 360, 20))
    p, d = "#c83a94", "#9a2070"
    rib = path("M23 2C11 2 10 14 15 26L36 74L47 66L30 30C26 20 25 13 26 12C28 13 27 20 22 32L5 68L16 75L36 32C42 14 36 2 23 2Z", p, stroke=d, sw=.8, join="round") + path("M16 27L30 28L23 44Z", d, .4)
    k.layers.insert(0, rays + ellipse(28, 76, 34, 46, "#fae6f4", .5))
    k.over(g(rib, 3, 46, 1.08), num(k, 55, 288, "#161f42", y=52, h=68, s=9), F("EARLY DETECTION SAVES LIVES", "#c81c7c", 174, 11, 142))


@ca("California Agriculture")
def agriculture(k):
    base(k, "#fbfbfb", box="#e8b4bc")
    f = rect(0, 0, 46, 66, k.lin([(0, "#5cc8d8"), (.4, "#c8ecc8")])) + "".join(line(23, 25, round(23 + 24 * math.cos(math.radians(a)), 1), round(25 - 22 * math.sin(math.radians(a)), 1), "#f4e44a", 1.6) for a in range(5, 180, 17)) + circle(23, 25, 9, "#f4e02c") + rect(0, 25, 46, 41, "#3f9a34") + path("M0 25C8 20 16 24 23 25S38 20 46 25V29H0Z", "#2a6a2c")
    f += "".join(path(f"M{21.6 + i * .5:.1f} 29L{-14 + i * 16} 66H{-6 + i * 16}L{22.4 + i * .5:.1f} 29Z", "#b8dc5a") for i in range(5))
    k.add(g(clip(k, f, "M3 0H43Q46 0 46 3V63Q46 66 43 66H3Q0 66 0 63V3Q0 0 3 0Z"), 13, 54))
    k.over(num(k, 68, 286), F("A G R I C U L T U R E", "#d42a48", 142, 10, 140, weight="900"))


@ca("California Museums")
def museums(k):
    k.face = "#fefefe"
    k.add(rect(16, 16, 41, 22, WHITE, stroke="#5a5e66", sw=.9), T("MAY", 12.6, NAVY, 31, x=36.5, y=31.4), rect(243, 16, 41, 22, "#f28a1e", stroke="#8a5a1c", sw=.6), T("2014", 11, NAVY, 26, x=265, y=31), bolts("#1a1a1e", "#1a1a1e"), script(RED, 158, 148, 40, 47))
    b = "#141418"
    # a plain cartoon beagle dancing with its ears up
    dog = blob([(20, 20), (14, 30), (16, 38), (28, 42), (40, 40), (46, 33), (45, 26), (36, 24), (32, 18)], WHITE, stroke=b, sw=1.5) + blob([(20, 22), (10, 18), (2, 8), (6, 4), (16, 10), (24, 18)], b) + blob([(27, 18), (28, 8), (36, 0), (39, 5), (36, 14), (31, 20)], b) + ellipse(45, 28, 2.6, 2.2, b) + path("M24 27Q26 25 28 27M31 26Q33 24 35 26M22 34Q32 40 42 34", "none", stroke=b, sw=1.2, cap="round")
    dog += blob([(24, 42), (17, 52), (16, 64), (22, 72), (34, 72), (41, 64), (40, 52), (36, 42)], WHITE, stroke=b, sw=1.5) + path("M20 48C12 46 8 50 4 46M39 48C46 50 50 46 54 50M22 71C18 78 12 80 8 78M34 71C36 80 42 84 50 82", "none", stroke=b, sw=1.6, cap="round") + path("M22 43Q30 47 37 43", "none", stroke="#c8202e", sw=2.4) + blob([(17, 54), (14, 60), (17, 66), (21, 62)], b)
    k.add(g(dog, 8, 46, .86), rect(29, 121, 15, 14, "#f4d01c"), rect(31, 125, 11, 2, b), rect(31, 129, 11, 2, b))
    k.over(num(k, 68, 278, c=NAVY, chars=k.number(3) + dies.letters(k.slug, 3), y=55, h=65, s=6, ratio=.76), F("museums are for everyone", RED, 154, 12.4, 138, weight="700"))


@ca("Collegiate")
def collegiate(k):
    base(k)
    bear = blob([(2, 10), (6, 4), (16, 2), (28, 4), (36, 2), (44, 5), (47, 10), (40, 13), (37, 16), (38, 24), (32, 24), (30, 17), (18, 17), (15, 24), (8, 24), (9, 16), (4, 15)], "#eab42a")
    k.add(g(bear, 11, 62, .92), rect(11, 87, 45, 26, WHITE, stroke="#9ab4cc", sw=.8), T("UCLA", 17, "#2774ae", 40, x=33.5, y=106.4, family=CON), rect(66, 126, 162, 14, "#e8c02c"))
    k.over(num(k, 68, 284, y=52, h=68), F("U C L A\u00a0\u00a0\u00a0A L U M N I", NAVY, 124, 9.6, 136.6, x=147, weight="900"))


@ca("Firefighters")
def firefighters(k):
    base(k)
    p = rect(0, 0, 44, 92, k.lin([(0, "#7a140c"), (.25, "#d8401c"), (.55, "#f0961c"), (1, "#a8280c")])) + path("M4 92C-4 60 10 50 6 24C16 36 14 48 20 56C18 36 28 28 26 8C36 26 32 42 38 54C42 44 40 36 42 28C50 50 42 74 44 92Z", "#f8c83c", .6) + path("M8 92C2 70 12 62 12 46C20 58 20 66 24 74C26 62 34 54 34 42C42 60 36 76 40 92Z", "#c8280c", .5)
    man = path("M15 24C16 15 28 15 29 24L33 27H11ZM17 27H27V33H17ZM13 35C16 31 28 31 31 35L35 56L31 60L30 50L31 90H24L22 64L20 90H13L14 50L13 60L9 56Z", "#1a0c08")
    k.add(g(clip(k, p + man, "M0 0H44V92H0Z"), 14, 36), rect(14, 128, 286, 12, "#141416"))
    k.over(num(k, 68, 284, y=52, h=68), F("CALIFORNIA FIREFIGHTER", "#e0303c", 146, 8.4, 137.2, weight="900"))


@ca("Lake Tahoe")
def lake_tahoe(k):
    base(k, [(0, "#f6a02c"), (.26, "#fcd48a"), (.5, "#f6fafc"), (.58, "#f6fafc"), (.76, "#5ab4e4"), (1, "#1c86c8")], name="#e8503a", box="#e8804a", bolt=(WHITE, "#8aa8b8"), y=39)
    ridge = path("M0 62L22 46L34 54L58 34L76 52L92 44L112 60L134 50L156 62L182 46L200 56L226 36L246 52L262 42L282 56L300 46V90H0Z", "#fbfdff")
    shade = path("M58 34L64 50L56 62L72 74L88 66L76 52ZM22 46L28 58L22 70L40 72L34 54ZM226 36L232 52L224 64L242 74L254 66L246 52ZM182 46L188 58L182 70L200 72L200 56ZM134 50L140 60L134 70L152 70L156 62ZM262 42L268 56L264 66L284 70L282 56Z", "#7ea6d8", opacity=.8)
    k.layers.insert(0, ridge + shade)
    k.over(num(k, 24, 276, "#15161c", chars=k.number(4)[:1] + dies.letters(k.slug, 3) + k.number(3), y=54, h=68), F("PROTECT LAKE TAHOE", "#cfe8f8", 118, 10, 141, family=OLDSERIF, weight="700"))


@ca("Memorial")
def memorial(k):
    k.face = k.lin([(0, "#7a9ee0"), (.6, "#bcd0f0"), (1, "#e8eef8")])
    r = "#ee6a52"
    s = "".join(path(f"M124 {y}C180 {y - 6} 240 {y + 8} 300 {y - 2}V{y + 11}C240 {y + 21} 180 {y + 7} 124 {y + 13}Z", r, .85) for y in (4, 30, 56, 82, 108)) + rect(0, 0, 124, 104, "#4a70cc", opacity=.55)
    k.add(s, "".join(star(14 + c * 24 + (12 if j % 2 else 0), 48 + j * 17, 6, WHITE, opacity=.55) for j in range(4) for c in range(5 - j % 2)), path("M0 112C60 104 90 120 130 112V126C90 134 60 118 0 126Z", r, .7), clouds(((40, 36, 46), (100, 96, 44), (230, 74, 44), (180, 128, 50), (278, 120, 40), (30, 134, 40)), WHITE, .6), boxes("#d85a5a"), bolts("#1a1a1e", "#1a1a1e"), T("CALIFORNIA", 25, "#e0282c", 164, x=150, y=36, family="'Eurostile','Futura','Helvetica Neue',Arial,sans-serif", weight="700"))
    k.over(num(k, 34, 262, y=52, h=70), F("WE WILL NEVER FORGET", "#3a5ac8", 158, 10.6, 142))


@ca("Pet Lovers")
def pet_lovers(k):
    base(k, "#fcfcfc", box="#e4a8b0")
    r = "#d8303c"
    p = rect(0, 0, 44, 94, WHITE) + "".join(path(f"M22 46L{22 + 70 * math.cos(math.radians(a)):.0f} {46 + 70 * math.sin(math.radians(a)):.0f}L{22 + 70 * math.cos(math.radians(a + 11)):.0f} {46 + 70 * math.sin(math.radians(a + 11)):.0f}Z", r) for a in range(0, 360, 22))
    v, d = "#c4b4dc", "#4a3a6a"
    p += blob([(2, 96), (4, 78), (12, 70), (32, 70), (40, 78), (42, 96)], v, stroke=d, sw=1) + blob([(10, 32), (5, 44), (6, 58), (11, 62), (14, 48)], "#9a86bc", stroke=d, sw=.9) + blob([(34, 32), (39, 44), (38, 58), (33, 62), (30, 48)], "#9a86bc", stroke=d, sw=.9)
    p += blob([(22, 26), (12, 32), (12, 46), (15, 58), (22, 66), (29, 58), (32, 46), (32, 32)], v, stroke=d, sw=1) + ellipse(22, 55, 6, 5, "#e8e0f2") + ellipse(22, 52, 3, 2.2, "#2a1c3a") + path("M22 54V58M17 59Q22 63 27 59", "none", stroke=d, sw=1) + circle(17, 42, 2.2, "#f0c83c", stroke=d, sw=.7) + circle(27, 42, 2.2, "#f0c83c", stroke=d, sw=.7) + circle(17, 42, .9, d) + circle(27, 42, .9, d)
    p += path("M10 28L8 14L16 20L22 11L28 20L36 14L34 28Q22 32 10 28Z", "#f2c62c", stroke="#7a5a10", sw=1) + path("M10 72Q22 80 34 72", "none", stroke="#f2c62c", sw=3.4) + circle(22, 80, 4, "#f2c62c", stroke="#7a5a10", sw=.8)
    k.add(g(clip(k, p, "M0 0H44V94H0Z") + rect(0, 0, 44, 94, "none", stroke="#2a2430", sw=1.6), 13, 44))
    k.over(num(k, 64, 284, "#1f5a94", chars=k.number(3) + dies.letters(k.slug, 3), y=54, h=68), F("SPAY & NEUTER SAVES LIVES", "#d02434", 150, 12, 141, family="'Arial Narrow','Helvetica Neue',Arial,sans-serif", weight="900"))


@ca("Veterans' Organizations")
def veterans(k):
    base(k, "#fdfdfd", name="#d4205c", box="#ecc4cc", bolt=("#1a1a1e", "#1a1a1e"))
    k.add(rect(10, 55, 43, 70, "none", stroke="#e8a8b4", sw=1), rect(0, 127, 300, 15, "#c8141c"))
    k.over(num(k, 60, 288, "#1f2f8c", y=52, h=68, s=9), F("HONORING VETERANS", WHITE, 162, 11.6, 138.6, weight="900"))


@ca("Yosemite")
def yosemite(k):
    base(k, [(0, "#a8d4ec"), (.5, "#d0d8ee"), (1, "#c8b8dc")], bolt=("#e8e8f0", "#9a98b0"), name="#b8304a", box="#b8a0c0")
    k.layers.insert(0, path("M0 34L20 36L38 46L50 66L60 94L72 118H0Z", "#a48cc8") + path("M0 60L22 66L40 84L54 118H0Z", "#8a78b8") + path("M300 40L276 44C256 48 246 58 242 74L238 96L230 118H300Z", "#b49ad0") + path("M300 70L270 78L252 96L244 118H300Z", "#9a86c4") + path("M134 84C140 58 160 46 178 48C184 60 186 74 192 88Z", "#c4b0dc") + path("M170 50C178 54 182 70 184 88L192 88C188 72 184 58 178 48Z", "#9a88c0") + path("M56 118L90 88L130 82L200 86L236 118Z", "#b8c4e0") + path("M0 112C60 102 110 116 150 112S250 102 300 112V150H0Z", "#a8c4b0") + path("M130 150C140 134 160 128 150 116C158 122 176 134 178 150Z", "#d8ecf4") + path("M62 58C64 74 62 92 66 112", "none", stroke=WHITE, sw=2.4))
    k.over(num(k, 26, 278, "#1d2654", chars=k.number(4)[:1] + dies.letters(k.slug, 3) + k.number(3), y=54, h=68), F("YOSEMITE NATIONAL PARK", "#b8284a", 150, 9.6, 141))


@ca("Have a Heart, Be a Star, Help Our Kids")
def kids(k):
    base(k)
    k.add(path("M0 118C50 112 110 122 160 116S260 114 300 118V150H0Z", "#c8dc90"), path("M0 128C60 122 120 132 180 126S270 126 300 128V150H0Z", "#8cc062"), blooms(90, 0, 114, 300, 132, ("#f2a42c", "#e8783c", "#f4d03c", "#f08a5a"), 5, (1.4, 3)))
    h = path("M16 72C10 66 8 58 8 50L0 34C-2 29 4 26 7 30L15 42L12 14C12 8 19 8 20 13L24 36L26 8C27 2 34 3 34 8L33 37L40 13C42 8 48 10 47 15L42 42L51 32C55 29 60 33 57 37L46 56C42 66 38 72 34 74C28 77 20 77 16 72Z", "#1c2a68")
    k.over(g(h, 9, 50, .92), num(k, 68, 284, y=52, h=68))


@ca("San Francisco 49ers")
def niners(k):
    base(k, "#fbfbfb", name="#c41c24", box="#d85a5e", bolt=("#d8d8da", "#4a4a4e"))
    r, gd = "#a81c1c", "#c8a46a"
    k.add(ellipse(33, 85, 27, 17, "#141416"), ellipse(33, 85, 25.4, 15.4, gd), ellipse(33, 85, 23.4, 13.4, r), T("SF", 18, WHITE, 24, x=33, y=91.4, family=OLDSERIF, weight="900", stroke="#141416", sw=1.4))
    k.add("".join(rect(5, y, 290, h, c) for y, h, c in ((126, 3.4, r), (130, 2, gd), (132.6, 6, r), (139.2, 2, gd), (141.8, 3.4, r))), rect(70, 126, 160, 19.2, r))
    k.over(num(k, 65, 282, "#121d40", chars=dies.letters(k.slug, 1) + k.number(3) + "K" + k.number(4)[3], y=49, h=70, s=9.4), T("FAITHFUL", 11.6, WHITE, 60, x=104, y=140, family=OLDSERIF, weight="700"), T("to", 9, WHITE, x=142, y=139.6, family=BRUSH, weight="400"), T("STATE PARKS", 11.6, WHITE, 74, x=188, y=140, family=OLDSERIF, weight="700"))


# --------------------------------------------------------- special recognition

@ca("Amateur Radio Call Letters")
def amateur_radio(k):
    base(k, "#ebe7e2", name="#d8402c", box="#dcc8c4")
    k.over(num(k, 58, 244, "#3a2f8c", chars="W6BXX", y=54, h=70, s=8.6))


@ca("Congressional Medal of Honor")
def medal_of_honor(k):
    sunset(k)
    k.over(dies.fit("CONGRESSIONAL", 22, 206, 60, 21, 3, "#3d459c", .74), dies.fit("MEDAL OF HONOR", 22, 206, 87, 21, 3, "#3d459c", .74), num(k, 220, 280, "#3d459c", chars="48", y=62, h=46, s=5.6))


@ca("Gold Star Family")
def goldstar(k):
    base(k, "#fdfdfd", box="#e4a8b0", bolt=("#1a1a1e", "#1a1a1e"))
    n, gd = "#1d3f78", "#d8a850"
    s = circle(0, 0, 25, n) + "".join(star(round(21.4 * math.cos(math.radians(a)), 1), round(21.4 * math.sin(math.radians(a)), 1), 1.6, "#a8c4e4") for a in range(0, 360, 15)) + circle(0, 0, 17.6, "#24508f", stroke="#a8c4e4", sw=.8) + star(0, 0, 14.4, gd, stroke="#7a5418", sw=.8) + "".join(line(0, 0, round(13 * math.cos(math.radians(a)), 1), round(13 * math.sin(math.radians(a)), 1), "#8a6420", .7) for a in range(-90, 270, 72))
    k.add(g(s, 36, 80), rect(74, 127, 148, 14, n, rx=1.4), path("M254 141L267 127L280 141Z", "#2a6a94") + star(267, 135.6, 2.4, WHITE) + star(262, 139, 1.7, WHITE) + star(272, 139, 1.7, WHITE))
    k.over(num(k, 70, 288, "#1f4c80", y=54, h=68), F("GOLD STAR FAMILY", gd, 130, 11.4, 138, x=148))


@ca("Ex-Prisoner of War")
def ex_pow(k):
    o = "#e4582c"
    base(k, "#f0eef0", name=o, box="#e4b0a0")
    k.add(rect(4, 127, 292, 14, o))
    k.over(g(ins.ribbon(ins.MEDAL_RIBBON["pow"], 25, 0, 18, 6, 27) + ins.disc(40, 12, "#8a6a34", "#4a3414", "#b8985a") + ins._small_eagle(40, .8, "#d8c08a", "#4a3414"), 24, 58, 1.0), "".join(dies.run(c, x, y, 20, 26, 4.6, 0, "#3a3f9c") for c, x, y in (("P", 46, 52), ("O", 70, 70), ("W", 94, 91))), num(k, 128, 286, "#3a4aac", chars=k.number(4), y=54, h=68), F("EX-PRISONER OF WAR", "#fbeee4", 150, 10.4, 137.6))


@ca("Legion of Valor")
def legion_of_valor(k):
    k.face = SILVER
    k.add(caps("#d0344c"), bolts(), "".join(rect(x, 13, 38, 20, "none", stroke="#d4d5da", sw=1) for x in (18, 244)))
    m = path("M0 24L5 32L3 36L16 40L3 45L4 60L0 66L-4 60L-3 45L-16 40L-3 36L-5 32Z", "#c88a3c", stroke="#6a4214", sw=1) + g(ins._small_eagle(0, .8, "#e8c07a", "#6a4214"), 0, 41)
    k.over("".join(dies.fit(w, x0, x1, y, 19, 3, BLUE, .72) for w, x0, x1, y in (("LEGION", 18, 96, 52), ("OF", 46, 70, 77), ("VALOR", 24, 90, 102))), num(k, 118, 216, BLUE, chars="140", y=54, h=66), ins.bar(249, 50, 22, 22, (("#c8243c", 2), ("#6a3fa0", 6), ("#c8243c", 2)), "#5a2a5a", .8), g(m, 260, 52))


@ca("Pearl Harbor Survivor")
def pearl_harbor(k):
    k.face = SILVER
    k.add(caps("#d0344c", 146), bolts(), rect(20, 19, 34, 9, "#2a3a9c"), rect(246, 19, 34, 9, "#2a3a9c"))
    k.over("".join(dies.run(w[0], 14, y, 16, 25, 4, 0, BLUE) + dies.fit(w[1:], 34, x1, y + 6, 19, 3, BLUE, .74) for w, y, x1 in (("PEARL", 47, 82), ("HARBOR", 74, 94), ("SURVIVOR", 101, 116))), num(k, 132, 282, BLUE, chars=k.number(4), y=52, h=72))


@ca("Purple Heart")
def purple_heart(k):
    p = "#46309a"
    k.face = "#ebe6ea"
    k.add(caps("#d04a5c", 146), bolts(), rect(20, 19, 34, 9, "#ece04a"), rect(246, 19, 34, 9, "#ece04a"), T("PURPLE", 6.4, "#7a4a9c", 28, x=33, y=43), T("HEART", 6.4, "#7a4a9c", 24, x=33, y=50))
    k.over(g(ins.medal("purple_heart", 0, 0, 1.18), 33, 53), num(k, 66, 284, p, chars=k.number(4) + "PH", y=50, h=70), F("COMBAT WOUNDED", p, 122, 11.4, 139, weight="600"))


@ca("Press Photographer")
def press(k):
    k.face = SILVER
    k.add(caps("#d0344c"), bolts(), "".join(rect(x, 13, 38, 20, "none", stroke="#d4d5da", sw=1) for x in (18, 244)))
    tri = path("M46 4C49 0 55 0 58 4L98 62C101 67 98 72 92 72H12C6 72 3 67 6 62Z", "none", stroke=BLUE, sw=4.4, join="round")
    k.over(g(tri, 18, 50, .98), dies.run("P", 48, 68, 17, 32, 4.4, 0, BLUE), dies.run("P", 72, 82, 17, 32, 4.4, 0, BLUE), num(k, 142, 280, BLUE, chars=k.number(4), y=52, h=68))


# ------------------------------- older designs still valid and still renewable

@ca("Blue and Gold")
def blue_gold(k):
    b, y = "#22338c", "#f0c62c"
    k.face = b
    k.add(rect(4, 4, 292, 142, "none", rx=8, stroke="#3a4cae", sw=1.6), caps(y, 158, 38, 23), bolts("#d8dcec", "#1a2668"))
    k.over(num(k, 28, 280, y, chars="1" + dies.letters(k.slug, 3) + k.number(3), y=52, h=70, s=7.8))


def sunset(k):
    """The Golden State plate: a setting sun and orange lines behind the name."""
    o = "#ee8a4c"
    k.face = "#f2ebe6"
    k.add(circle(150, 26, 19, "#f0a04c"), "".join(rect(8, y, 284, 2.4, o) for y in (20, 27, 34)), rect(62, 14, 176, 24, "#f2ebe6", opacity=.25), T("MONTH", 5.4, "#c86a3c", 20, x=40, y=26.4), T("YEAR", 5.4, "#c86a3c", 16, x=262, y=26.4), T("CALIFORNIA", 26, "#d8303c", 164, x=150, y=37, family="'Avenir Next','Futura','Helvetica Neue',Arial,sans-serif", stroke="#f2ebe6", sw=1.4), bolts())
    k.over(T("The Golden State", 12, o, 96, x=150, y=139, family="'Optima','Gill Sans',Georgia,serif", weight="600"))


@ca("Golden State Sun")
def golden_state(k):
    sunset(k)
    k.over(num(k, 26, 278, "#3d459c", chars="2" + dies.letters(k.slug, 3) + k.number(3), y=50, h=70, s=7.8))


@ca("Block Letter")
def block(k):
    k.face = SILVER
    k.add(caps("#d0344c"), bolts(), "".join(rect(x, 13, 38, 20, "none", stroke="#d4d5da", sw=1) for x in (18, 244)))
    k.over(num(k, 26, 278, BLUE, chars="2" + dies.letters(k.slug, 3) + k.number(3), y=52, h=70, s=7.8))


@ca("1984 Olympics")
def olympics(k):
    p, b = "#8a1f6c", "#3a62b8"
    k.face = k.lin([(0, "#e4e8f2"), (.6, "#b8cae8"), (1, "#9ab4e0")])
    # a plain star with speed lines, not the Games' emblem
    burst = star(0, 0, 19, "#7a86a8") + "".join(rect(-30, y, 22, 2, "#7a86a8") for y in (-8, -3, 2, 7))
    k.add(rect(0, 0, 300, 47, p), T("CALIFORNIA", 27, WHITE, 162, x=150, y=35, family="'Avenir Next','Futura','Helvetica Neue',Arial,sans-serif", style="italic"), "".join(circle(x, 25, 3.4, WHITE, stroke="#5a1446", sw=.6) for x in (60, 238)), rect(0, 128, 300, 15, b), g(burst, 46, 86))
    k.over(dies.run("L", 76, 55, 20, 30, 4.4, 0, "#33479c"), dies.run("A", 82, 90, 22, 30, 4.4, 0, "#33479c"), num(k, 112, 284, "#33479c", chars=k.number(3) + "KT", y=54, h=68), T("1984 OLYMPICS", 11.6, WHITE, 104, x=150, y=139.6, style="italic"), "".join(circle(x, 136, 3, WHITE, stroke="#1f3a7a", sw=.6) for x in (64, 236)))


@ca("Bicentennial Bill of Rights")
def bill_of_rights(k):
    k.face = SILVER
    r = "#d23a44"
    bell = path("M-16 -16H16V-10H-16ZM-9 -10C-11 6 -13 18 -20 28H20C13 18 11 6 9 -10ZM-20 28V32H20V28M-3 32C-3 38 3 38 3 32M-10 2H10M-13 14H13M2 28L-1 20L2 14L0 6", "none", stroke=r, sw=1.9, join="round") + path("M-11 -16V-22H11V-16M-14 -13H14", "none", stroke=r, sw=1.4)
    k.add(caps("#d0344c"), bolts(), "".join(rect(x, 13, 38, 20, "none", stroke="#d4d5da", sw=1) for x in (18, 244)))
    k.over(num(k, 22, 162, BLUE, chars=k.number(4), y=50, h=64), g(bell, 184, 78, 1.0), num(k, 210, 278, BLUE, chars="US", y=50, h=64), T("1791", 14, BLUE, 34, x=36, y=134), T("BILL OF RIGHTS", 14, BLUE, 126, x=148, y=134), T("1991", 14, BLUE, 34, x=262, y=134))
