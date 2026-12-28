"""Oregon's plates, drawn against the pictures in the DMV's Oregon Vehicle
License Plate Manual (Form 735-6726, Dec 2026); references are in
reference-images/oregon/. The fundraising plates share a rounded "Oregon" across
the top, two stacked letters and five tall digits; group plates carry four
letters on the state's tree plate or on plain white. The sticker boxes in the
manual are placeholders and are left off."""

import math
import random

import dies
import flora
import insignia as ins
import medals
import motifs
from fitted import fit
from kit import OLDSERIF, SANS, circle, drawn, ellipse, g, line, path, rect, star
from mt import MY, SLAB, T, oval
from newengland import blob, clip
from northwest import WHITE, blooms, clouds, conifer, flag, spires

INK, NAVY, INDIGO = "#1c1a1e", "#1d2350", "#2f3168"
SOUV = "'Souvenir','Bookman Old Style','Bookman','Cooper Black',Georgia,serif"
CAPS = "'Rockwell Extra Bold','Rockwell','Clarendon','Superclarendon',Georgia,serif"
SLOPE = "M4 8L10 1L16 4L22 13L34 16L48 13L70 13L92 13L98 20L93 32L86 42L88 50V76H2L0 56L4 34Z"   # the state's outline, 98 x 76


def oregon(design):
    return drawn("Oregon", design)


def head(c=INDIGO, w=102, y=28.4, size=30, body="Oregon", family=SOUV, **kw):
    return T(body, size, c, w, x=151, y=y, family=family, weight=kw.pop("weight", "700"), **kw)


def bolts(c=WHITE, edge=None):
    return "".join(circle(x, y, 3.4, c, stroke=edge, sw=.6 if edge else None) for x in (64, 238) for y in (15.4, 135))


def pair(ab, c, x=33, w=27, y=41, h=33, s=5.4, gap=4):
    """Two dies one above the other."""
    return "".join(dies.run(ch, round(x - w / 2, 1), round(y + i * (h + gap), 1), w, h, s, 0, c) for i, ch in enumerate(ab))


def fund(design, letters, face, art="", c=WHITE, hd=None, x0=97, x=33, foot="", bolt=WHITE, edge=None, n=5, hdkw=None, over="", x1=285):
    """A fundraising plate: stacked letters, five digits, a line at the foot."""
    @oregon(design)
    def fn(k):
        k.face = k.lin(face) if isinstance(face, list) else face
        k.add(art(k) if callable(art) else art, head(hd or c, **(hdkw or {})), bolts(bolt, edge) if bolt else "")
        k.over(pair(letters, c, x), dies.fit(k.number(n), x0, x1, 41, 72, 8.2, c, .8), foot, over)
    return fn


def F(body, c, w=None, size=12, y=139.6, x=151, family=SANS, weight="800", **kw):
    return T(body, size, c, w, x=x, y=y, family=family, weight=weight, **kw)


# --------------------------------------------------------------- existing rows

@oregon("Pacific Wonderland")
def wonderland(k):
    b, y = "#263a78", "#fdc91c"
    k.face = b
    k.add(rect(5, 5, 290, 140, "none", rx=7, stroke=y, sw=2), g(path(SLOPE, y), 24, 20, .22) + T("OR", 11, b, 15, x=33, y=30) + T("150", 6, b, 10, x=38, y=36), T("OREGON", 20, y, 108, x=151, y=33, weight="600"), bolts())
    k.over(dies.fit("4B", 19, 90, 46, 60, 8, y, .84), rect(105, 72, 14, 6, y), dies.fit(k.number(4), 134, 283, 46, 60, 8, y, .84), F("PACIFIC WONDERLAND", y, 154, 12.6, 133, weight="600"))


def ranger_bear():
    """Half the face of a brown bear in a ranger's hat, at the plate's left edge."""
    c, dk, hi = "#8a3f1c", "#3a1a10", "#b8602c"
    o = blob([(-20, 150), (-20, 34), (40, 30), (70, 36), (86, 50), (94, 68), (92, 90), (80, 108), (66, 122), (70, 136), (64, 152)], c)
    r = random.Random(3)
    o += "".join(path(f"M{(x := r.uniform(22, 86)):.0f} {(y := r.uniform(64, 146)):.0f}q{r.uniform(1, 4):.1f} {r.uniform(3, 6):.1f} {r.uniform(0, 3):.1f} {r.uniform(8, 13):.1f}", "none", stroke=r.choice((dk, hi, hi)), sw=1.8, cap="round", opacity=.7) for _ in range(80))
    o += blob([(-20, 66), (4, 64), (22, 72), (32, 88), (30, 104), (18, 112), (-20, 112)], "#f0e0c8") + blob([(-12, 72), (6, 70), (18, 74), (16, 84), (4, 90), (-12, 88)], "#17120f") + path("M4 90V98M-6 104Q12 104 26 98", "none", stroke="#17120f", sw=2.2) + ellipse(6, 76, 6, 2, "#5a5450")
    o += blob([(28, 57), (36, 48), (48, 48), (57, 56), (50, 66), (36, 66)], "#2a120a") + oval(43, 57, 8.4, 5.6, WHITE) + circle(43, 57, 5, "#9a5a20") + circle(43, 57, 2.8, "#0c0808") + circle(44.8, 55.2, 1.2, WHITE)
    o += path("M-20 -10H54L50 26H-20Z", "#c8843c") + path("M-20 18H52L50 27H-20Z", "#7a3a1c") + path("M-20 26C20 22 70 24 104 34C108 37 104 40 98 39C60 34 20 34 -20 40Z", "#e0b06a", stroke="#8a5a28", sw=1)
    return o


fund("Smokey Bear", "SB", "#f4f6f4", lambda k: spires(60, 300, 56, 20, 46, "#7fa894", 9, 8) + rect(60, 54, 240, 8, "#4a7a68") + spires(70, 304, 74, 22, 52, "#2f6654", 10, 4) + spires(60, 304, 96, 20, 48, "#17403a", 9, 12, 150) + ranger_bear(),
     hd="#17403a", x=72, foot=F("KEEP OREGON GREEN", WHITE, 128, 13, 138, family="'DIN Alternate','DIN Condensed','Helvetica Neue',Arial,sans-serif"), bolt=WHITE)


def caldera(k, sky, lake, rim="#c89a68", shade="#8a5f3c", y=42):
    o = rect(0, 0, 300, 60, k.lin(sky)) + clouds(((214, 22, 30), (262, 34, 34), (80, 14, 20)), WHITE, .9)
    o += path(f"M0 {y + 30}V26L14 30L30 22L46 32L60 20L78 28L92 24L108 34L124 30L142 38L164 34L190 40L214 38L240 42L262 38L282 42L300 38V{y + 12}L200 {y + 6}L110 {y + 10}L50 {y + 22}Z", rim)
    o += path(f"M30 22L36 40L26 54M60 20L66 38L60 50M92 24L96 40L90 48M124 30L130 44M164 34L168 44M214 38L220 46M262 38L258 48M14 30L18 46L8 60", "none", stroke=shade, sw=3, opacity=.55, join="round")
    return o + path(f"M0 {y + 30}L50 {y + 20}L110 {y + 8}L200 {y + 4}L300 {y + 10}V150H0Z", k.lin(lake)) + "".join(path(f"M{x} {yy}h{w}", "none", stroke="#7fc0ee", sw=.9, opacity=.5) for x, yy, w in ((150, 62, 40), (210, 70, 60), (120, 84, 44), (200, 96, 50), (140, 108, 60), (60, 112, 40)))


def isle(x, y, s):
    return g(path("M-46 8C-34 2 -24 -2 -12 -12C-6 -18 2 -20 8 -16C18 -8 28 0 46 6C30 13 -24 15 -46 8Z", "#3f7a44") + path("M-8 -14C-4 -20 4 -20 8 -15L14 -8L4 -6L-10 -9Z", "#c09a6a") + blooms(46, -34, -6, 34, 9, ("#2f6238", "#5a9a50"), 5, (1.4, 2.6)), x, y, s)


def lake_name(c, edge, w=152, arc=0):
    return T("CRATER LAKE", 21, c, w, x=151, y=139, family="'Copperplate','Rockwell',Georgia,serif", weight="900", stroke=edge, sw=3)


def bough(x, base, h, seed=1):
    r = random.Random(seed)
    return line(x, base, x, base - h, "#7a5230", 2) + "".join(ellipse(round(x + r.uniform(-1, 1) * (8 * i / 9 + 2), 1), round(base - h + h * .8 * i / 9, 1), round(5 + i * .7, 1), 3.2, r.choice(("#4a8a3c", "#6aa84a", "#34702f"))) for i in range(10))


fund("Crater Lake", "CB", "#1f63b8", lambda k: caldera(k, [(0, "#2f8ad4"), (1, "#a8d8f2")], [(0, "#3a8ad8"), (.5, "#1c4eb0"), (1, "#1f3f9a")]) + isle(66, 80, .92) + path("M0 124C40 116 80 134 130 132C190 134 230 122 300 104V150H0Z", "#c8a070") + bough(14, 142, 40, 2) + bough(52, 144, 46, 3) + bough(276, 128, 92, 5) + bough(294, 134, 80, 6) + bough(240, 140, 34, 7) + spires(0, 80, 152, 12, 22, "#34702f", 8, 3) + spires(216, 304, 152, 12, 20, "#34702f", 8, 5),
     hd="#1f4aa0", foot=lake_name("#3f9ae0", "#f2f6fb"), over=T("CRATER LAKE", 21, "none", 152, x=151, y=139, family="'Copperplate','Rockwell',Georgia,serif", weight="900", stroke="#17408a", sw=.7))
fund("Crater Lake (previous design)", "CB", "#1f63b8", lambda k: caldera(k, [(0, "#5aa8dc"), (1, "#c4e2f2")], [(0, "#2f7cc4"), (1, "#1f64b0")], "#b89a80", "#6a5244", 42) + isle(82, 68, .8) + spires(0, 70, 152, 26, 52, "#1f4a3a", 11, 4) + spires(236, 304, 152, 24, 60, "#1f4a3a", 12, 6) + spires(60, 240, 156, 10, 24, "#1f4a3a", 9, 8),
     hd=INK, x0=88, bolt=None, foot=ins.arc_text("CRATER LAKE", 260, 0, 17, "#d8ecf8", span=25, family="'Copperplate','Rockwell',Georgia,serif", weight="900", cx=151, cy=390) + T("CENTENNIAL", 6.6, "#d8ecf8", 70, x=151, y=142.6, family=OLDSERIF))


def hoop_stripes():
    """A striped basketball in the team's colours, not the team's mark."""
    r, b = "#d0202e", INK
    o = circle(0, 0, 21, WHITE, stroke=b, sw=2)
    for i in range(5):
        q = 4 + i * 4
        o += path(f"M{-q} 0A{q} {q} 0 0 1 {q} 0", "none", stroke=r, sw=2.2) + path(f"M{-q} 1.6A{q} {q} 0 0 0 {q} 1.6", "none", stroke=b, sw=2)
    return o


@oregon("Portland Trail Blazers")
def blazers(k):
    r = "#d0202e"
    k.face = "#fdfdfd"
    k.add(rect(0, 9, 300, 5, r), rect(0, 14, 300, 4.6, INK), rect(0, 18.6, 300, 1.8, "#9a9ca2"), rect(94, 4, 112, 26, "#fdfdfd"), head(INK), bolts(WHITE, "#5a5a60"))
    k.over(pair("TB", INK, 24), g(hoop_stripes(), 66, 76, .98), dies.fit(k.number(5), 92, 283, 39, 74, 8.8, INK, .8), T("rip", 25, r, 27, x=131, y=138, family="'Futura','Avenir Next','Helvetica Neue',Arial,sans-serif"), T("city", 25, INK, 40, x=165, y=138, family="'Futura','Avenir Next','Helvetica Neue',Arial,sans-serif"))


def vines(k):
    o = rect(0, 0, 300, 50, k.lin([(0, "#5a5a9a"), (.6, "#a8a0c8"), (1, "#e8d8d0")])) + clouds(((60, 14, 50), (220, 20, 60)), "#c0b8d8", .4)
    o += path("M0 34C40 28 80 40 130 34S240 32 300 40V60H0Z", "#1f4a4a") + path("M0 48C60 38 110 46 160 44S260 46 300 52V90H0Z", "#c89a34") + path("M150 48C190 40 240 48 300 56V74H140Z", "#e8b83c") + path("M0 58C30 50 70 56 96 66L60 84H0Z", "#7a8a34") + blooms(60, 180, 48, 300, 64, ("#2f5a34", "#3f7a3c", "#a8602c"), 3, (2, 4.6)) + blooms(30, 0, 50, 90, 62, ("#3a5a30", "#5a7a34"), 4, (2, 4))
    o += path("M0 76C80 64 190 66 300 72V150H0Z", "#a8682c")
    r = random.Random(6)
    for i in range(14):
        xb, xt = -90 + i * 36, 60 + i * 16
        for j in range(18):
            t = j / 17
            x, y = xt + (xb - xt) * t ** 1.3, 74 + 78 * t
            s = 1.6 + 4.6 * t
            o += ellipse(round(x, 1), round(y, 1), round(s * 1.1, 1), round(s, 1), r.choice(("#4a8a34", "#6aa83c", "#2f6a2c", "#8ab84a")))
    return o


fund("Wine Country", "WC", "#a8682c", vines, foot=F("WINE COUNTRY", WHITE, 156, 17, 139, family=OLDSERIF, weight="600", stroke="#3a4a24", sw=1.6))


def coho(back="#6a7a3c", side="#c83c2c", belly="#e8a078", dk="#2a3420", pale=False):
    """A spawning salmon with a hooked jaw, facing left. Box 0,0,220,90."""
    o = path("M184 38L214 8C209 28 209 48 216 70L182 54Z", "#7a6a3c" if not pale else back, stroke=dk, sw=1) + path("M108 18C112 6 126 4 134 8L134 22Z", back, stroke=dk, sw=.8) + path("M160 27L170 20L168 32Z", back)
    o += path("M2 42C14 32 36 20 62 14C104 8 150 24 190 38V56C160 66 118 76 80 74C52 73 32 66 18 58L8 60C5 60 5 56 8 54L16 51C10 50 4 47 2 42Z", back, stroke=dk, sw=.8)
    o += path("M50 38C90 30 140 38 190 46V56C160 66 118 76 80 74C62 73 50 70 42 66C48 58 50 48 50 38Z", side) + path("M44 66C80 70 130 64 176 58C150 68 112 77 80 74C64 73 52 71 44 66Z", belly)
    o += path("M46 22C54 34 54 54 42 66", "none", stroke=dk, sw=1.8, opacity=.6) + path("M2 42C-2 44 -3 49 0 52L5 47C14 50 24 51 34 50", "none", stroke=dk, sw=1.8, join="round") + circle(29, 35, 2.8, "#e8c84a", stroke=dk, sw=.8) + circle(29, 35, 1.4, INK)
    o += path("M56 62C66 72 66 84 58 92C50 84 48 74 52 66ZM124 72C134 78 136 86 130 92C122 87 118 80 118 74Z", "#7f949c" if not pale else back, stroke=dk, sw=.8)
    r = random.Random(5)
    return o + "".join(circle(round(x, 1), round(20 + abs(x - 80) * .08 + r.uniform(-2, 12), 1), round(r.uniform(.7, 1.5), 1), dk) for x in (r.uniform(54, 180) for _ in range(46)))


def streambed(k):
    r = random.Random(9)
    o = "".join(path(f"M{r.uniform(-20, 240):.0f} {r.uniform(4, 60):.0f}q40 {r.uniform(-8, 8):.0f} 90 {r.uniform(2, 12):.0f}", "none", stroke=r.choice(("#3f7a9c", "#5a94ac", "#1c4a6c")), sw=round(r.uniform(1, 3), 1), opacity=.6) for _ in range(28))
    o += path("M0 98C80 90 200 112 300 100V150H0Z", "#5a5448")
    o += "".join(ellipse(round(r.uniform(0, 300), 1), round(r.uniform(100, 150), 1), round(r.uniform(6, 13), 1), round(r.uniform(3, 6), 1), r.choice(("#8a7a5a", "#a89468", "#5a6a70", "#7a5a3c", "#3c4a50", "#b8a47c"))) for _ in range(90))
    return o + g(coho("#8a8a4a", "#b8a05a", "#e0c88a", "#3a3a24"), 120, 14, .58) + g(coho(), 48, 32, 1.06)


fund("Salmon", "SM", [(0, "#1c4a6c"), (.7, "#2a6078"), (1, "#3a4a48")], streambed, foot=F("SALMON", WHITE, 74, 14, 138, family=MY, weight="700"))
fund("Salmon (previous design)", "SL", [(0, "#1ab0b8"), (.2, "#1ab0b8"), (.36, WHITE), (.64, WHITE), (.82, "#1ab0b8"), (1, "#1ab0b8")], lambda k: g(coho("#c8bcd0", "#f4c8c8", "#fbe8e4", "#b8acc0", True), 60, 34, .84, opacity=.9), c="#14407c", hd=WHITE, edge="#5a8a90",
     hdkw=dict(body="OREGON", family=CAPS, w=134, size=26, weight="900"), foot=F("SALMON", WHITE, 100, 19, 139, family=CAPS, weight="900"))


def whales(k):
    dk, lt = "#3f434c", "#8a8e96"
    r = random.Random(4)
    o = path("M0 0H300V44C270 48 240 46 214 46C180 48 160 38 130 34C90 24 50 30 0 40Z", k.lin([(0, "#8fc8e4"), (1, "#d8ecf4")]))
    o += path("M0 40C50 30 90 24 130 34C160 38 180 48 214 46C240 46 270 48 300 44", "none", stroke="#a8dce8", sw=1.6)
    o += path("M27 36L29 18H36L38 36ZM28 18V13H37V18ZM29 13L32.5 8L36 13Z", WHITE, stroke="#4a5a6a", sw=1) + rect(28, 14, 9, 3, "#3a4a5a") + path("M22 36H44V40H22Z", "#5a7a5a")
    big = blob([(14, 106), (26, 92), (50, 80), (84, 68), (120, 60), (156, 46), (188, 28), (212, 18), (236, 18), (262, 24), (284, 36), (266, 38), (240, 34), (222, 34), (204, 48), (176, 68), (150, 88), (120, 100), (134, 112), (118, 112), (100, 104), (66, 108), (34, 114)], dk)
    calf = blob([(70, 66), (88, 58), (112, 54), (136, 50), (160, 38), (176, 32), (168, 46), (146, 60), (116, 66), (92, 70)], "#565a64")
    o += big + calf + "".join(ellipse(round(x, 1), round(y, 1), round(r.uniform(.6, 2.4), 1), round(r.uniform(.5, 1.2), 1), lt) for x, y in ((30 + t * 170 + r.gauss(0, 4), 98 - t * 54 + r.gauss(0, 6)) for t in (r.random() for _ in range(120))))
    return o + path("M16 104C34 100 52 94 70 86", "none", stroke="#c0c4c8", sw=1.2) + circle(62, 88, 1.8, INK)


fund("Gray Whale", "GW", [(0, "#1f9ab4"), (.6, "#12a0bc"), (1, "#0c7a9a")], whales, hd="#2a2f6c", edge="#3a6a80", foot=F("COASTAL PLAYGROUND", "#242a68", 156, 17, 140, family="'Arial Narrow','Helvetica Neue',Arial,sans-serif", weight="900"))


def bumble():
    """A bumblebee hanging at the left. Box 0,0,90,100."""
    y, d = "#f2cc2c", "#221c1a"
    o = path("M36 26C20 10 4 2 0 6C2 18 18 28 34 32ZM44 22C40 8 44 -2 52 -4C56 6 54 16 50 24Z", "#dfe8e4", .75, stroke="#3a3a3a", sw=.8)
    o += blob([(40, 24), (20, 34), (10, 52), (10, 74), (16, 88), (28, 82), (40, 62), (48, 44)], d) + path("M9 62C16 66 24 68 34 70L30 78C22 77 14 76 10 74Z", y)
    o += blob([(34, 22), (44, 10), (62, 8), (74, 18), (72, 34), (58, 42), (40, 38)], d) + blob([(50, 10), (66, 8), (78, 16), (76, 26), (62, 22)], y) + blob([(72, 18), (84, 18), (88, 28), (80, 34), (72, 30)], d)
    return o + path("M52 40L48 58L54 66M62 38L66 54L74 60M40 40L36 56M86 20L96 14M88 26L98 26", "none", stroke=d, sw=3, cap="round")


def orchard(k):
    r = random.Random(3)
    o = path("M0 40C40 30 90 36 140 30S250 34 300 38V66H0Z", "#4a9468") + spires(0, 304, 52, 12, 28, "#3a8060", 14, 3) + rect(0, 50, 300, 14, "#5aa070") + rect(0, 60, 300, 90, k.lin([(0, "#a8302a"), (.5, "#b8402e"), (1, "#7a5a34")])) + path("M0 124C60 116 160 130 300 120V150H0Z", "#5a6a34", .8)
    o += blooms(150, 0, 66, 300, 150, ("#d8604a", "#8a201c", "#c85038", "#6a7a3c"), 4, (.8, 2))
    o += "".join(rect(x, y, 22, 12, "#d8b47c", stroke="#6a4a2a", sw=.8) + line(x, y + 6, x + 22, y + 6, "#6a4a2a", .5) for x, y in ((252, 74), (252, 87), (276, 78), (276, 91)))
    o += path("M84 150C84 130 88 118 96 108", "none", stroke="#5a7a3c", sw=4)
    petals = "".join(g(path("M0 0C-4 -8 -3 -18 0 -24C3 -18 4 -8 0 0Z", c, stroke="#6a1a2a", sw=.8), 100, 96 + q, s, rotate=a) for q, s, c, spread in ((14, 1.0, "#c8465a", 80), (6, .95, "#d8687a", 60), (-4, .8, "#e8909a", 36)) for a in range(-spread, spread + 1, 20))
    return o + petals + g(bumble(), 4, 10, 1.0) + g(motifs.bee_side("#c8903a", "#2a1f1a", "#e8ecdc"), 232, 8, 1.7)


fund("Pollinator Paradise", "BZ", [(0, "#4ab0b8"), (.3, "#a8d8c8")], orchard, x=74, x0=98, foot=F("POLLINATOR PARADISE", WHITE, 120, 8.4, 137, family=OLDSERIF, weight="600"))


def duck():
    """A plain white duck's head, facing left."""
    return blob([(26, 4), (14, 8), (10, 20), (14, 32), (24, 38), (38, 36), (46, 24), (42, 10)], WHITE, stroke=INK, sw=1.6) + blob([(14, 20), (4, 24), (-10, 26), (-12, 30), (-2, 33), (8, 36), (18, 34), (20, 26)], "#f49a1c", stroke=INK, sw=1.4) + path("M-11 29C-2 31 8 31 17 28", "none", stroke=INK, sw=1.1) + oval(22, 16, 3, 5, WHITE, INK, 1) + circle(21.4, 18, 1.8, INK) + path("M26 38C34 44 46 44 58 38L50 48L30 46Z", "#f2d81c", stroke=INK, sw=1)


fund("Oregon Ducks", "UO", "#0c3a1c", lambda k: "".join(path(f"M{40 - i * 14} {150 + i * 4}C{40 + i * 6} {60 - i * 10} {200 + i * 10} {10 - i * 12} {320 + i * 8} {110 - i * 12}", "none", o, stroke=c, sw=w) for i, (c, w, o) in enumerate((("#1f8a3a", 9, .7), ("#0a2010", 14, .8), ("#2aa048", 5, .7), ("#0a2010", 16, .8), ("#1f8a3a", 7, .6), ("#0a2010", 14, .7), ("#2aa048", 4, .6)))) + path("M60 150C80 100 160 80 220 120C250 140 240 150 236 150", "none", .6, stroke="#1f8a3a", sw=6),
     c="#fcee1c", hd="#a8acb0", x=75, foot=g(T("DUCKS", 20, "#b4b8bc", 140, x=0, y=0, weight="900"), 151, 139, 1, .92), over=g(duck(), 24, 56, .92))


def beaver():
    """A plain beaver's head in school orange, facing right."""
    o_, d = "#e0521c", INK
    o = path("M-8 40C10 34 40 32 62 38C80 42 92 52 100 62C96 72 92 82 84 92C76 104 56 108 34 100C16 94 0 84 -8 70Z", o_, stroke=d, sw=2)
    o += path("M-8 48C16 48 30 52 44 60M-8 58C10 60 26 64 38 72M-6 70C10 74 20 78 30 86M58 44C66 48 72 52 78 58M96 64C86 66 78 74 74 84M40 96C50 88 62 84 74 84", "none", stroke=d, sw=2.6, cap="round")
    return o + circle(56, 58, 4, d) + circle(57, 57, 1.5, WHITE) + path("M92 54L102 60L96 68L88 62Z", d) + path("M76 86L88 80L84 96L74 102Z", WHITE, stroke=d, sw=1.2)


fund("OSU Beavers", "BV", "#2e2d30", lambda k: "".join(circle(224, 74, r_, "none", .5, stroke="#4a494e", sw=1.6) for r_ in range(6, 200, 7)) + "".join(line(224, 74, round(224 + 220 * math.cos(math.radians(a)), 1), round(74 + 220 * math.sin(math.radians(a)), 1), "#232226", 1.6) for a in (20, 74, 130, 165, 200, 250, 310)) + g(beaver(), 4, 0, 1.0),
     hd="#e8622c", x=35, foot=F("THE BEAVER STATE", "#e8622c", 150, 14.6, 140, family=SLAB, weight="900"))


def elephant(k):
    c, d, h = "#8a7680", "#4a3c46", "#b4a0a8"
    o = blob([(-10, 14), (30, 10), (60, 14), (78, 26), (88, 46), (98, 62), (118, 82), (142, 84), (160, 70), (172, 56), (184, 52), (186, 60), (176, 72), (164, 92), (146, 106), (118, 110), (92, 104), (78, 106), (74, 126), (66, 142), (62, 118), (52, 110), (40, 120), (30, 150), (-10, 152)], c, stroke=d, sw=1)
    o += blob([(-10, 20), (14, 26), (34, 44), (40, 70), (34, 100), (24, 124), (6, 134), (-10, 130)], "#7a6670", stroke=d, sw=1.2) + path("M44 24C56 30 66 38 72 50M96 72C92 78 86 82 80 84M108 84C104 90 98 94 92 96M126 94C124 98 120 102 116 104M144 92L148 100M158 80L164 88M20 40C26 60 24 90 14 112", "none", stroke=d, sw=1.2, opacity=.7)
    return o + path("M62 48C68 44 76 46 80 52C74 56 66 56 62 48Z", d) + circle(71, 50, 2, "#17120f") + path("M58 42Q70 36 82 46", "none", stroke=h, sw=2) + path("M66 110C70 116 70 128 66 138", "none", stroke="#c86a80", sw=3)


def zoo(k):
    o = "".join(path(f"M{120 + i * 20} 0C{130 + i * 22} 40 {150 + i * 18} 90 {110 + i * 24} 150", "none", stroke="#7cc49a", sw=3, opacity=.7) for i in range(9))
    o += conifer(130, 120, 120, "#24382a") + conifer(196, 130, 130, "#24382a") + conifer(268, 140, 132, "#1f3024") + conifer(232, 134, 96, "#2f4a38") + rect(110, 100, 190, 52, "#24382a") + conifer(164, 136, 104, "#1f3024") + conifer(290, 130, 110, "#24382a") + elephant(k)
    ro = lambda: flora.rose("#e87aa8", "#f8b8d0", "#8a2a54", "#d8508a")
    return o + g(ro(), 220, 66, .62) + g(ro(), 254, 112, .95) + g(ro(), 200, 138, .6) + g(ro(), 282, 134, .8)


fund("Oregon Zoo", "OZ", [(0, "#b8f0c0"), (1, "#8ad0a0")], zoo, hdkw=dict(stroke="#24382a", sw=2.4), foot=F("Oregon Zoo", WHITE, 104, 18, 135, x=148, weight="600"))


def mule_deer():
    """A mule deer buck facing the viewer, shoulders in the plate's lower left corner."""
    c, dk, lt, an = "#a07a58", "#4a3424", "#efe6d8", "#b08a62"
    o = blob([(4, 154), (8, 120), (20, 96), (40, 84), (66, 82), (86, 92), (94, 112), (92, 154)], c) + blob([(50, 154), (52, 122), (58, 100), (72, 92), (84, 104), (86, 128), (84, 154)], "#c4a382") + path("M20 100C16 116 16 134 18 152M92 112C88 126 90 140 90 152", "none", stroke=dk, sw=1.4, opacity=.6)
    o += path("M64 44C56 34 42 28 40 8M48 28C40 24 34 18 32 6M44 20L46 6M80 44C88 34 104 28 106 8M96 28C104 24 110 18 112 6M102 20L100 6", "none", stroke=an, sw=4, cap="round", join="round")
    for sg in (1, -1):
        o += g(path("M-10 -4C-22 -16 -36 -16 -40 -12C-36 0 -22 8 -9 4Z", c, stroke=dk, sw=.8) + path("M-14 -2C-22 -9 -31 -11 -35 -10C-31 -2 -22 3 -13 2Z", "#d8c0b0"), 72, 50, sg, 1)
    o += blob([(72, 38), (60, 42), (57, 54), (61, 68), (64, 82), (72, 88), (80, 82), (83, 68), (87, 54), (84, 42)], c) + path("M61 45C66 39 78 39 83 45L77 54H67Z", dk, .75) + blob([(72, 66), (64, 72), (64, 82), (72, 89), (80, 82), (80, 72)], lt)
    o += path("M66 75C68 72 76 72 78 75L74 81H70Z", INK) + path("M72 81V85M67 86Q72 89 77 86", "none", stroke=INK, sw=1) + oval(62.6, 57, 2.3, 2.9, INK) + oval(81.4, 57, 2.3, 2.9, INK) + circle(63.2, 56, .8, WHITE) + circle(82, 56, .8, WHITE)
    return o + path("M58 52Q62 50 66 54M86 52Q82 50 78 54", "none", stroke=lt, sw=1.4)


fund("Watch for Wildlife", "WW", [(0, "#b8c8e8"), (.4, "#e8e4ec"), (1, "#c8d8ec")], lambda k: path("M70 118L110 96L140 74L172 52L200 40L222 24L236 20L250 26L266 44L300 64V130H70Z", "#8f8aa8") + path("M222 24L236 20L250 26L262 44L250 40L254 60L238 46L232 72L220 48L200 72L204 44ZM172 52L184 58L168 76L150 78ZM266 44L300 64V76L278 62Z", WHITE) + path("M206 46L196 70L180 86M240 46L246 72L262 90M190 58L172 78", "none", stroke="#e8a878", sw=3, opacity=.8) + spires(0, 60, 96, 12, 26, "#2f7a70", 7, 4, 150) + path("M70 116C140 104 220 112 300 110V128H70Z", "#4a8a94", .8) + spires(80, 304, 140, 12, 32, "#2f6a74", 8, 6, 150) + g(mule_deer(), -4, 2),
     c="#1f2460", foot=rect(75, 121, 152, 15, "#1f2460") + F("WATCH FOR WILDLIFE", WHITE, 144, 11, 132.6, family="'Futura','Avenir Next','Helvetica Neue',Arial,sans-serif"))


def tapestry(k):
    o = "".join(circle(x, y, r_, "none", stroke="#f4a0b8", sw=1.2, opacity=.6) for x, y in ((20, 20), (60, 12), (96, 26), (40, 40)) for r_ in (4, 8, 12)) + "".join(circle(274, 14, r_, "none", stroke="#a8c4f0", sw=1, opacity=.7) for r_ in (4, 9, 14))
    o += path("M130 70L160 40L176 30L190 16L202 30L218 38L234 18L250 34L262 18L280 36L300 30V90H130Z", "#28409c") + path("M190 16L198 28L190 32L184 24ZM234 18L242 30L234 34L228 28ZM262 18L272 32L262 34L256 26Z", "#e8f0f8")
    o += path("M0 64C40 44 90 40 130 54C170 66 220 58 300 66V150H0Z", "#c8502a") + path("M150 76C200 66 250 72 300 62V100H140Z", "#4a8a3c") + path("M140 92C190 82 250 92 300 84V110H130Z", "#1fa0b0") + path("M0 92C40 66 90 58 140 74C170 86 180 104 200 118L120 150H0Z", "#a89a34") + path("M100 110C160 92 230 100 300 104V150H60Z", "#a83a20") + path("M0 128C80 116 200 134 300 124V150H0Z", "#5a2414")
    r = random.Random(7)
    o += "".join(path(f"M{(x := r.uniform(0, 290)):.0f} {(y := r.uniform(60, 142)):.0f}" + r.choice(("q5 -7 10 0t10 0", "l5 -6l5 6l5 -6l5 6", "a4 4 0 1 1 6 3", "h12m-12 4h12", "q6 -8 12 -2q-6 6 -12 2")), "none", stroke=r.choice(("#f4c85a", "#2a1410", "#f08a4a", "#7ad0c0")), sw=1, opacity=.65) for _ in range(130))
    return o + path("M52 104V96L60 90L68 96V104Z", "#4a4a1c", stroke="#2a1410", sw=.8) + g(path(SLOPE, "#f0d42c"), 200, 120, .22) + T("CULTURAL TRUST", 4.6, "#f0d42c", 26, x=211, y=142)


fund("Cultural Trust", "CU", [(0, "#e8688a"), (.5, "#f08a5a"), (1, "#c84a2a")], lambda k: rect(0, 0, 300, 70, k.lin([(0, "#f07a7a"), (.35, "#c878b8"), (.6, "#5a8ad8"), (1, "#3a5ab8")], 0, 0, 1, 0)) + tapestry(k))
fund("Cultural Trust (previous design)", "CU", [(0, "#ee7a50"), (.4, "#e8a080"), (1, "#c8b8a4")], lambda k: "".join(ellipse(x, y, a, b, c, o) for x, y, a, b, c, o in ((60, 30, 90, 34, "#e85a34", .5), (170, 34, 70, 22, "#f0683c", .6), (250, 40, 60, 40, "#c8706a", .4), (40, 100, 60, 44, "#c8c0b0", .7), (150, 100, 90, 30, "#f0b89a", .6), (240, 100, 60, 40, "#e8b06a", .6), (120, 124, 26, 22, "#a84a5a", .25), (190, 128, 44, 20, "#c8a878", .6), (60, 120, 14, 26, "#8a3a4a", .3), (280, 130, 40, 26, "#b8a8a0", .7), (90, 60, 30, 26, "#f4c8a8", .6), (210, 74, 34, 18, "#f4d08a", .5))),
     c=INK, x=27, x0=74, foot=F("Cultural Trust", INK, 156, 14.6, 137, family="'Bookman Old Style','Rockwell',Georgia,serif"))


# ----------------------------------------------------------- newer and retired

def links():
    """The leaded-glass golf hole. Box 0,0,34,80."""
    o = rect(0, 6, 33, 73, "#8fd0ec") + path("M0 28C0 20 8 18 12 20C16 14 26 16 28 24C34 26 34 32 33 34H0Z", WHITE, stroke=INK, sw=1.6) + rect(0, 34, 33, 9, "#1f7a9c", stroke=INK, sw=1.4) + path("M0 43H33V58C22 50 12 48 0 54Z", "#3a9a4a", stroke=INK, sw=1.6) + path("M0 54C12 48 22 50 33 58V64C22 58 10 60 0 66Z", "#6ac06a", stroke=INK, sw=1.4) + path("M0 66C10 60 22 58 33 64V70C22 66 10 68 0 72Z", "#d8c49a", stroke=INK, sw=1.4) + path("M0 72C10 68 22 66 33 70V79H0Z", "#8fd0a0", stroke=INK, sw=1.4)
    return o + rect(0, 6, 33, 73, "none", stroke=INK, sw=2) + line(23, 52, 23, 6, INK, 1.6) + ellipse(23, 52, 5, 1.8, WHITE) + path("M23 2L12 5V13L23 10Z", "#f2d42c", stroke=INK, sw=1.4) + conifer(0, 44, 13, INK)


def dimpled():
    return "".join(ellipse(x + (6 if j % 2 else 0), y, 4.6, 3.4, "#e3e5e4") + path(f"M{x + (6 if j % 2 else 0) - 4} {y - 1}q4 -4 8 0", "none", stroke="#d0d3d1", sw=.8) for j, y in enumerate(range(6, 150, 8)) for x in range(4, 300, 12))


fund("Golf Oregon", "OG", "#f1f2f1", lambda k: dimpled(), c="#2f5a48", x=75, x0=97, edge="#9aa49e", foot=F("GOLF OREGON", "#2f5a48", 88, 12.6, 137, family="'DIN Alternate','DIN Condensed','Helvetica Neue',Arial,sans-serif"), over=g(links(), 17, 30, 1.0))


@oregon("Oregon Trail")
def trail(k):
    gy = "#a09690"
    k.face = k.lin([(0, "#1a7cc8"), (.12, "#1a7cc8"), (.46, "#f4f8fb"), (.52, "#fbf29a"), (.68, "#f8e81c"), (.86, "#1cac88"), (1, "#0f9c78")])
    w = path("M96 30C130 38 176 38 206 30L198 62L190 80H112L104 60Z", WHITE, stroke=gy, sw=1.8) + path("M124 34L128 80M149 36V80M174 34L170 80", "none", stroke=gy, sw=1.6) + path("M88 68L100 80H200L206 92H104L88 78Z", gy) + path("M70 100L108 94V98L70 103Z", gy)
    wheel = lambda x, r_: circle(x, 98, r_, "none", stroke=gy, sw=3) + circle(x, 98, r_ - 3.4, "none", stroke="#c8bc3c", sw=1) + circle(x, 98, 3, gy) + "".join(line(x, 98, round(x + r_ * math.cos(math.radians(a)), 1), round(98 + r_ * math.sin(math.radians(a)), 1), gy, 1.6) for a in range(0, 360, 45))
    k.add(w, wheel(122, 13), wheel(184, 16), head(WHITE, 138, 27, 27, "OREGON", CAPS, weight="900"), bolts(WHITE, "#5a8aa0"))
    k.over(dies.fit(k.number(3), 16, 126, 38, 74, 8, INK, .78), dies.fit("XKB", 172, 284, 38, 74, 8, INK, .78), F("TRAIL", WHITE, 98, 22, 141, family=CAPS, weight="900"))


def cyclist(c):
    """A road cyclist in one colour. Box 0,0,82,80."""
    o = "".join(circle(x, 63, 15.4, "none", stroke=c, sw=1.8) + "".join(line(x, 63, round(x + 15 * math.cos(math.radians(a)), 1), round(63 + 15 * math.sin(math.radians(a)), 1), c, .35) for a in range(0, 360, 30)) for x in (17, 65))
    o += path("M17 63L30 42L56 42L40 64H17M30 40L40 64M56 38L65 63M54 38L62 35Q67 36 65 41", "none", stroke=c, sw=2.4, join="round", cap="round") + path("M24 39H34", "none", stroke=c, sw=3, cap="round")
    o += blob([(26, 38), (18, 30), (20, 20), (30, 12), (42, 8), (50, 10), (52, 16), (42, 24), (36, 34), (34, 42)], c) + path("M46 12L52 26L64 33L62 36L48 30L40 16Z", c, stroke=c, sw=1.4, join="round")
    o += path("M43 6C42 0 52 -2 58 3L59 6L56 12L50 14L45 12Z", c) + path("M24 34L40 36L50 46L44 64L49 67L38 69L40 60L42 48L30 46Z", c, stroke=c, sw=2, join="round") + path("M36 40L34 54L42 72H48", "none", stroke=c, sw=4.4, join="round")
    return o


@oregon("Share the Road")
def share(k):
    k.face = "#191c4c"
    k.add(rect(7, 5, 286, 139, "none", rx=8, stroke=WHITE, sw=1.2), head(WHITE, 136, 28, 27, "OREGON", CAPS, weight="900"), bolts())
    k.over(g(cyclist("#f8ac28"), 24, 31, 1.0), dies.fit(dies.letters(k.slug, 3) + "R", 122, 272, 37, 73, 8.6, WHITE, .8), F("SHARE THE ROAD", "#f8ac28", 132, 13, 129, family="'Futura','Avenir Next','Helvetica Neue',Arial,sans-serif", weight="700"))


@oregon("Keep Kids Safe")
def kids(k):
    b, y = "#17208a", "#f4e81c"
    k.face = b
    rays = "".join(path(f"M96 78L{96 + 320 * math.cos(math.radians(a)):.0f} {78 + 320 * math.sin(math.radians(a)):.0f}L{96 + 320 * math.cos(math.radians(a + 6)):.0f} {78 + 320 * math.sin(math.radians(a + 6)):.0f}Z", "#3a5ad0", .75) for a in range(0, 360, 14))
    k.add(rays, rect(0, 96, 300, 54, k.lin([(0, b, 0), (1, "#10166a")])), head(WHITE, 136, 27, 26, "OREGON", CAPS, weight="900"), bolts())
    ht = path("M74 112C46 90 28 72 28 56C28 40 50 36 62 54C68 36 98 34 100 56C102 76 88 96 74 112Z", "#e0301c")
    boy = path("M18 12L15 14L22 34L20 52L22 70L20 92L24 106L30 104L30 84L36 78L42 96L46 100L48 96L40 72L38 50L42 40L62 32L60 29L40 34L36 32L28 34Z", y) + circle(34, 24, 7, y)
    girl = path("M48 52L50 50L70 58L82 60L98 72L104 68L106 74L98 80L88 74L90 88L108 92L104 98L100 104L78 106L82 98L76 92L74 72L66 64L50 56Z", y, join="round") + circle(86, 54, 7.4, y)
    k.over(g(ht, 6, 0), g(boy, 0, 0), g(girl, 2, 0), dies.fit(dies.letters(k.slug, 4), 124, 278, 37, 73, 9, WHITE, .82), F("KEEP KIDS SAFE", WHITE, 150, 17, 138, family="'Arial Narrow','Helvetica Neue',Arial,sans-serif", weight="900"))


# -------------------------------------------------- group and eligibility plates

def tree_base(k, violet="#cdc4e2", sky="#c0d8ee"):
    t = "#2a9484"
    k.face = sky
    r = path("M4 82L30 54L62 20L78 34L96 38L118 58L150 62L190 60L214 46L240 58L262 66L300 84V150H0V84Z", violet, stroke="#f2f0f8", sw=2.4)
    f = "".join(spires(x, x + 48, 150, 10, 24, "#2a2f6c", 7, sd) for x, sd in ((60, 3), (188, 8)))
    def fir(c, grow):
        q, d = random.Random(12), ""
        for i in range(13):
            y = 32 + i * 8.6
            for sg in (1, -1):
                w = (4 + i * 1.75) * q.uniform(.78, 1.18) + 3
                dy = q.uniform(-2, 2)
                d += f"M152 {y - 6 - grow:.1f}L{152 + sg * w * .55:.1f} {y - 1 + dy - grow:.1f}L{152 + sg * (w + grow):.1f} {y + dy:.1f}L{152 + sg * w * .8:.1f} {y + 4 + dy + grow:.1f}L{152 + sg * w * .4:.1f} {y + 3 + dy + grow:.1f}L152 {y + 7 + grow:.1f}Z"
        return path(d, c, join="round")
    k.add(r, f, fir("#e8f2f2", 2), path("M150 20L154 20L156 150H147Z", t), fir(t, 0), head(INDIGO))


def treed(design, art, chars=None):
    """One letter, the tree, three letters, with the group's words at the left."""
    @oregon(design)
    def fn(k):
        tree_base(k)
        L = chars or dies.letters(k.slug, 4)
        k.over(dies.fit(L[0], 93, 129, 41, 72, 8.2, NAVY, 1), dies.fit(L[1:], 170, 288, 41, 72, 8.2, NAVY, .86), art)
    return fn


def salute():
    r, b = "#d8242c", "#2434a0"
    fl = "".join(rect(0, i * 5.9, 98, 5.9, r if i % 2 == 0 else WHITE) for i in range(13)) + rect(0, 0, 44, 41, b)
    fire = circle(33, 12, 5, INK) + path("M25 11C26 3 40 3 41 11L44 13H22Z", INK) + path("M22 26C24 18 42 18 44 26L46 48H42V76H24V48H20Z", INK) + path("M24 19L16 12L25 9L27 13L23 13L29 20Z", INK) + path("M21 40H45M24 58H42M22 30H27M39 30H45", "none", stroke="#f2e42c", sw=2.6)
    cop = circle(70, 11, 5, "#101014") + path("M62 8C64 3 76 3 78 8L79 11H61Z", "#101014") + path("M60 26C62 18 78 18 80 26L82 48H78V76H62V48H58Z", "#101014") + path("M62 19L54 13L62 9L64 12L60 13L67 20Z", "#101014") + path("M66 50V76M74 50V76", "none", stroke="#3a4ac0", sw=1)
    return fl, fire + cop


@oregon("Fallen Public Safety Officer")
def fallen(k):
    tree_base(k)
    fl, men = salute()
    k.over(dies.fit("KTRB"[0], 93, 129, 41, 72, 8.2, NAVY, 1), dies.fit("TRB", 170, 288, 41, 72, 8.2, NAVY, .86), g(clip(k, fl, SLOPE) + path(SLOPE, "none", stroke=INK, sw=1.6) + men, 20, 50, .62, .7), T("Honoring", 9.4, "#2a3ac8", 42, x=52, y=47.6, family=MY), T("Their Sacrifice", 9.4, "#2a3ac8", 62, x=52, y=114, family=MY))


words = lambda rows, x, y0, dy, c, size=11, family=SANS: "".join(T(b, size, c, w, x=x, y=round(y0 + i * dy, 1), family=family, weight="700" if family == MY else "900") for i, (b, w) in enumerate(rows))
treed("Oregon Professional Firefighters", words((("OREGON", 46), ("PROFESSIONAL", 80), ("FIREFIGHTERS", 78)), 49, 54, 19, NAVY, 14, "'Arial Narrow','Helvetica Neue',Arial,sans-serif"), "LVFD")
treed("Paralyzed Veterans of America", words((("PARALYZED", 76), ("VETERANS", 70), ("OF", 16), ("AMERICA", 62)), 49, 48, 17, "#4a4a94", 13.6, MY))


@oregon("Disabled Veteran")
def disabled(k):
    p = "#3c2c66"
    tree_base(k, "#dcd2e4", "#dceef4")
    k.over(pair("V4", p, 35, 26), dies.fit(k.number(2), 60, 130, 41, 72, 8, p, .84), dies.fit(k.number(4)[2:], 176, 246, 41, 72, 8, p, .84), "".join(T(c, 13, p, x=270, y=33 + i * 16.2) for i, c in enumerate("VETERAN")), F("PERMANENT", p, 148, 16, 133, weight="600"))


@oregon("National Guard")
def guard(k):
    tree_base(k, "#d4cbe6", "#b8d4f0")
    c = "#1f4a8a"
    k.over(pair("NG", c, 34, 27), dies.fit(k.number(2), 58, 130, 41, 72, 8, c, .84), dies.fit(k.number(5)[2:], 172, 284, 41, 72, 8, c, .84))


def yellow(design, body):
    @oregon(design)
    def fn(k):
        y, b = "#fce02c", "#1c3c74"
        k.face = y
        k.add(rect(4, 4, 292, 142, "none", rx=8, stroke=b, sw=3), T("OREGON", 19, b, 108, x=150, y=29, weight="600"), bolts(WHITE, b))
        k.over(body(k, b))
    return fn


yellow("Amateur Radio Operator", lambda k, b: dies.fit("KA7QXB", 24, 264, 42, 74, 9, b, .82))
yellow("Ex-Prisoner of War", lambda k, b: pair("PW", b, 32, 26) + dies.fit(k.number(5), 92, 282, 41, 73, 8.4, b, .8) + F("EX POW", b, 104, 17, 135, weight="600"))


@oregon("Medal of Honor")
def moh(k):
    k.face = k.lin([(0, "#d84a34"), (.16, "#e88a74"), (.32, WHITE), (.7, WHITE), (.86, "#9ab4cc"), (1, "#5a84a8")])
    k.add(head(WHITE), bolts(WHITE, "#8a8a90"))
    k.over(g(ins.medal("moh_army", 0, 0, 1.36), 52, 36), dies.fit("MOH", 90, 222, 47, 74, 8.4, INK, .8), dies.run("1", 254, 47, 18, 74, 8.4, 0, INK), F("MEDAL OF HONOR", INK, 154, 15, 139.6, weight="900", style="italic"))


def white(design, art, chars=None, vet=True, x0=112, c="#26308a", face="#fbfbfd"):
    """Plain white with four letters; the veterans' groups add a flag and VETERAN."""
    @oregon(design)
    def fn(k):
        k.face = face
        k.add(head(INDIGO), bolts("#e6e7ec", "#b8bac2"))
        k.over(art(k) if callable(art) else art, dies.fit(chars or dies.letters(k.slug, 4), x0, 284, 37, 74, 8.4, c, .84))
        if vet:
            k.over(flag(89, 119, 33, 19.5, "#d0303a", WHITE, "#2a3a80", bars=9), F("VETERAN", "#d83028", 78, 15.6, 135, x=168))
    return fn


white("First Marine Division", words((("FIRST", 42), ("MARINE", 58), ("DIVISION", 74), ("FMF", 32)), 52, 50, 19, "#26308a", 16))
white("Vietnam Veterans of America", words((("VIETNAM", 66), ("VETERANS", 76), ("OF", 20), ("AMERICA", 68)), 52, 50, 18.4, "#26308a", 15))
white("Special Forces Airborne", fit("medals.special_forces", 58, 76, h=94), c="#26346c", face="#eae7de")
white("Purple Heart", lambda k: g(ins.medal("purple_heart", 0, 0, 1.18), 56, 36) + "".join(T(ch, 9.6, "#4a3a9c", x=x, y=45 + i * 12) for x, w in ((34, "PURPLE"), (79, "HEART")) for i, ch in enumerate(w)))


@oregon("Gold Star Family")
def goldstar(k):
    p, gd, o = "#7a4a9c", "#d8963a", "#d8602c"
    k.face = "#fdfdfd"
    pin = circle(0, 0, 25, gd) + "".join(ellipse(round(21.4 * math.cos(math.radians(a)), 1), round(21.4 * math.sin(math.radians(a)), 1), 5.4, 2.2, "#b8742c", rotate=a + 62) for a in range(0, 360, 15)) + circle(0, 0, 17, p, stroke="#f0c88a", sw=1) + star(0, 0, 13, gd, stroke="#8a5a1c", sw=.7)
    k.add(head(INDIGO), bolts("#eceef2", "#a8aab2"), g(path("M0 22L20 0L40 22Z", "#1f4a9a", stroke=WHITE, sw=1.4) + star(20, 9, 3, WHITE) + star(13, 17, 3, WHITE) + star(27, 17, 3, WHITE) + path("M0 22H40L36 25H4Z", "#c8d4e8"), 12, 9))
    k.over(g(pin, 60, 74, 1.24), dies.fit(dies.letters(k.slug, 4), 134, 284, 37, 74, 8.4, "#2f2f94", .84), rect(82, 115, 138, 22, "none", stroke=o, sw=1.6), F("Gold Star Family", gd, 128, 17, 132, family="'Trebuchet MS','Helvetica Neue',Arial,sans-serif"))


# --------------------------- veterans' recognition: a service seal or a medal

for _n, _k in (("Air Force", "air"), ("Army", "army"), ("Coast Guard", "coast"), ("Marines", "marine"), ("Navy", "navy")):
    white("Veteran - " + _n, ins.seal(_k, 55, 76, 36))
for _n, _m, _s in (("Distinguished Service Cross", ins, "dsc"), ("Navy Cross", ins, "navy_cross"), ("Air Force Cross", ins, "af_cross"), ("Silver Star", ins, "silver_star"), ("Bronze Star", ins, "bronze_star"), ("Distinguished Flying Cross", ins, "dfc"),
                   ("World War II Victory", medals, "ww2"), ("Korean Service", medals, "korea_service"), ("Vietnam Service", medals, "vietnam"), ("Southwest Asia Service", medals, "sw_asia"),
                   ("Global War on Terrorism Expeditionary", medals, "gwot_exp"), ("Iraq Campaign", medals, "iraq"), ("Afghanistan Campaign", medals, "afghanistan"), ("Armed Forces Expeditionary", medals, "armed_exp")):
    white("Veteran - " + _n, _m.medal(_s, 55, 36, 1.32))
