"""Plates issued by tribal nations in Wisconsin, North Dakota and Washington,
drawn against WisDOT's tribal plate page, the nations' own flyers, Washington
State Patrol's plate guide and a photograph (Spirit Lake) (Dec 2026; see
scripts/drawn/README.md). Seals are redrawn as plain rings with a simple device,
and every person shown is unnamed."""

import math

import dies
import insignia as ins
import northwest as nw
from kit import OLDSERIF, SANS, circle, ellipse, g, line, path, poly, rect, star
from lettering import lab
from newengland import clip, pen
from territories import HEAVY, HUMAN, INK, WHITE, holes, sticker
from tribes_ok import EAGLE, SLAB, WIDE, firline, soaring, tribe

LCO, BR = "Lac Courte Oreilles", "Bad River"
HAND = "'Bradley Hand','Segoe Print','Comic Sans MS',cursive"


def feather(c=WHITE, tip=INK, edge=INK, w=5, h=22):
    """A hanging eagle feather, its quill at the origin."""
    return path(f"M0 0C{-w * .6} {h * .2} {-w * .6} {h * .75} 0 {h}C{w * .6} {h * .75} {w * .6} {h * .2} 0 0Z", c, stroke=edge, sw=.5) + path(f"M{-w * .42} {h * .66}C{-w * .3} {h * .86} {-w * .1} {h * .95} 0 {h}C{w * .1} {h * .95} {w * .3} {h * .86} {w * .42} {h * .66}Z", tip) + line(0, 0, 0, h * .9, edge, .5)


def frame(k, c="#3a3c42", sw=1.4, r=8, m=5):
    k.add(rect(m, m, 300 - 2 * m, 150 - 2 * m, "none", r, stroke=c, sw=sw))


# ------------------------------------------------------------------ Bad River Band

def bad_river_seal(k, cx, cy, r=26, sky="#2f7fb8", land="#1f6a44", low="#b3322c", paper="#8a9aa0", ink="#1c2226"):
    """A wigwam under an eagle in a round frame, with feathers held either side."""
    o = circle(0, 0, 26, paper, stroke=ink, sw=1.6)
    body = rect(-24, -24, 48, 26, sky) + rect(-24, 2, 48, 24, low) + path("M-24 -4C-16 -10 -8 -8 0 -12C8 -8 16 -10 24 -3V4H-24Z", land)
    body += path("M-14 13C-14 -8 -8 -15 0 -15C8 -15 14 -8 14 13Z", land, stroke=ink, sw=1.2) + path("M-5 13V3C-4 -1 4 -1 5 3V13Z", ink) + path("M-13 4C-5 0 5 0 13 4M-11 -5C-4 -9 4 -9 11 -5M-8 -12L-7 12M8 -12L7 12", "none", stroke=ink, sw=.8)
    body += g(soaring(WHITE, ink), 0, -16, .66) + path("M-20 16C-10 12 10 12 20 16M-16 20C-8 17 8 17 16 20", "none", stroke=ink, sw=1)
    o += clip(k, body, "M-23 0A23 23 0 1 1 23 0A23 23 0 1 1 -23 0Z") + circle(0, 0, 23, "none", stroke=ink, sw=.8)
    for s in (-1, 1):
        o += "".join(g(feather("#6a4a34", ink, ink, 5, 17), s * (24 + i * 3), 18 - i * 6, rotate=180 + s * (16 + i * 9)) for i in range(3))
    return g(o, cx, cy, round(r / 26, 3))


def feather_pair(x, y, c="#17181c", s=1):
    return "".join(g(feather(WHITE if i % 2 else "#d8dde0", c, c, 5, 17), x + i * 1.6 - 2, y + i * 13, s, rotate=(-14, 10, -6)[i]) for i in range(3))


@tribe("Bad River Band Mashkiiziibii")
def br_blue(k):
    ink = "#15181d"
    k.face = k.lin([(0, "#2c6fb0"), (.4, "#6ea6d2"), (.7, "#c9e2ee"), (.8, "#5f9cc4"), (.84, "#2f6f9e")])
    k.add(path("M212 116C228 106 246 108 262 101C278 97 290 96 300 96V118H212Z", "#2f7a50"), path("M240 116C258 108 280 106 300 106V118H240Z", "#1f5c3a"), firline(0, 32, 118, 26, "#1f3a2c"))
    k.add(rect(0, 118, 300, 7, "#2a6a98"), rect(0, 125, 300, 25, "#b3303a"))
    k.over(lab(150, 27, "MASHKIIZIIBII", 20, WHITE, 162, HUMAN, "500"), lab(150, 37, "BAD RIVER TRIBE", 9.6, ink, 160, HUMAN, "700"), lab(272, 28, "WI", 20, ink, 27, HUMAN, "500"))
    k.over(path("M12 24C18 16 28 14 38 18C32 20 30 24 24 25L34 27C26 30 18 28 12 24ZM40 17L48 14L44 21Z", ink, opacity=.75))
    k.over(dies.fit("BR", 30, 96, 43, 70, 9.4, ink, .84), dies.fit("428", 172, 274, 43, 70, 9.4, ink, .8), bad_river_seal(k, 132, 78, 26))
    k.over(feather_pair(13, 42, ink, 1.05), feather_pair(289, 42, ink, 1.05))
    k.over(lab(150, 124, "ANISHINAABEG GICHIGAMI", 7.4, "#123a5a", 176, SANS, "500"), lab(150, 143, "LAKE SUPERIOR CHIPPEWA", 14, "#f4dfe0", 162, HUMAN, "500"))
    k.over(rect(17, 129, 34, 11, "none", 2, stroke="#d88a8e", sw=.7), rect(254, 129, 34, 11, "none", 2, stroke="#d88a8e", sw=.7), lab(34, 137, "MONTH", 5.4, "#e8b4b6", 19), lab(271, 137, "YEAR", 5.4, "#e8b4b6", 14))
    holes(k, ((60, 13), (241, 13), (58, 138), (242, 138)), "#e4ecf2", 3)


@tribe("Bad River Tribe")
def br_pale(k):
    ink = "#17191c"
    k.face = k.lin([(0, "#c3d5dc"), (.55, "#b9d2dc"), (1, "#7fb8d4")])
    k.over(rect(6, 11, 37, 23, "none", stroke="#8a9aa2", sw=.8), rect(258, 11, 37, 23, "none", stroke="#8a9aa2", sw=.8))
    k.over(lab(149, 27.6, "Bad River Tribe", 23, ink, 166, "Baskerville,Georgia,'Times New Roman',serif", "600"))
    k.over(path("M72 34C110 46 150 36 186 38C208 38 222 36 232 34C214 44 184 42 150 43C118 46 92 44 72 34Z", "#2f7fc0"), path("M84 38C120 50 160 42 210 42C180 46 150 47 130 48C110 49 94 45 84 38Z", "#6ab0de"))
    k.add(bad_river_seal(k, 47, 82, 27))
    k.over(dies.fit("A274", 94, 234, 48, 67, 8.6, ink, .82))
    k.over(lab(150, 132, "Of Lake Superior Chippewa Indians", 13.6, ink, 226, "Baskerville,Georgia,'Times New Roman',serif", "700"), lab(281, 146, "WI", 14, ink, 21, SANS, "700"))
    holes(k, ((58, 14), (242, 14), (58, 139), (242, 139)), "#dfeaee", 3.4)


@tribe("Bad River Band Red")
def br_red(k):
    ink, green = "#161816", "#1f3a2c"
    k.face = k.lin([(0, "#d3202e"), (.22, "#dc3a50"), (.5, "#eaa0b4"), (.76, "#f3eff4")])
    k.add(rect(5, 5, 290, 140, "none", 8, stroke=ink, sw=2), rect(5, 5, 290, 26, "#cf2430"), rect(5, 31, 290, 1.8, ink), rect(5, 113, 290, 1.8, ink), rect(5, 119, 290, 26, ink))
    k.add(g("".join(circle((i * 71) % 290 + 5, 40 + (i * 37) % 70, .6 + i % 3 * .3, "#8a2a3c") for i in range(60)), opacity=.35))
    k.add(bad_river_seal(k, 69, 72, 27, "#efeaf0", "#cfc8d0", "#f4f0f4", "#f4f0f4", ink))
    for s, x in ((1, 18), (-1, 282)):
        k.over(g(path("M0 0C8 -8 22 -10 34 -4C26 4 12 8 0 0Z", green, stroke=ink, sw=.8) + path("M0 0C12 -3 22 -4 34 -4M8 -4L11 1M15 -7L18 -1M22 -7L25 -2", "none", stroke="#a8c0a8", sw=.7), x, 19, s, 1))
    k.over(lab(150, 27.6, "BAD RIVER BAND", 19, ink, 164, HUMAN, "500"), dies.fit("A836", 124, 268, 40, 64, 9.6, ink, .8))
    k.over(lab(147, 138.6, "LAKE SUPERIOR CHIPPEWA", 14.6, "#f4f4f0", 150, HUMAN, "700"), rect(19, 121, 34, 22, "#d8283a"), rect(246, 121, 36, 22, "#e0a83a"), lab(36, 135.6, "MONTH", 8, ink, 28), lab(264, 135.6, "YEAR", 8, ink, 24))
    holes(k, ((58, 20), (240, 20), (60, 133), (234, 133)), "#5a2a26", 4)


# ------------------------------------------------------------------ Ho-Chunk Nation

def ho_chunk_herd(c):
    """Bears, a deer, an eagle and other clan animals walking in a row; 74 wide, 18 tall."""
    o = path("M0 14C2 6 10 4 16 6C22 6 25 10 25 18H21L20 13H10L8 18H4L5 13Z", c) + path("M24 9L31 5L28 10L30 18H27L25 13Z", c)
    o += path("M33 18L35 10C34 6 38 3 44 5L52 6L56 1L55 6L59 7L55 10L53 18H50L49 12H40L37 18Z", c) + path("M54 2L52 -1M56 2L58 -2", "none", stroke=c, sw=1.2)
    return o + path("M58 14C62 4 70 0 76 2C71 5 73 9 76 12L68 12L64 18L62 14Z", c)


@tribe("Ho-Chunk Nation")
def ho_chunk(k):
    navy, green, pale = "#0c0c74", "#0f6a1c", "#d3edf8"
    k.face = WHITE
    k.add(rect(0, 0, 300, 28, navy), rect(0, 26.4, 300, 1, WHITE))
    k.over(g(ho_chunk_herd(WHITE), 7, 8, .84), g(ho_chunk_herd(WHITE), 293, 8, -.84, .84), lab(150, 25, "HO-CHUNK NATION", 17, WHITE, 142, SANS, "700", stroke=WHITE, sw=.4))
    # the pale animals behind the number: an eagle, a bear and a deer, very large
    k.add(path("M0 46C20 34 60 36 92 46C130 36 180 34 230 36C200 44 180 50 172 60C150 70 120 62 92 66C60 60 20 74 0 62Z", pale), circle(18, 50, 4, WHITE), path("M0 118C2 88 24 74 60 74C100 70 150 78 168 96C178 104 176 112 172 118H150L146 106H60L54 118Z", pale))
    k.add(path("M186 118L196 88C200 76 218 72 240 74L262 70L272 56L286 66L292 78L276 84L272 104L278 118H264L256 98H218L206 118Z", pale), path("M270 58L262 40M270 50L276 38M282 62L292 44M288 52L298 46", "none", stroke=pale, sw=4, cap="round"), circle(281, 70, 1.8, WHITE))
    k.over(lab(154, 107, "2748HC", 82, navy, 240, SANS, "700", stroke=navy, sw=1.2))
    leaf = "M0 0C6 -9 15 -9 18 -3C13 -5 9 -3 8 0C9 3 13 5 18 3C15 9 6 9 0 0Z"
    for x in (0, 211):
        k.add(rect(x, 121, 89, 29, green))
        for cx in (x + 25, x + 63):
            k.add("".join(g(path(leaf, WHITE), cx, y, a, b) for y in (130, 140) for a, b in ((.95, .55), (-.95, .55))))
    k.over(rect(95, 126, 112, 18, WHITE, stroke="#4a4a50", sw=1), lab(151, 138.4, "CLAN", 9, "#c3c6cc", 26, SANS, "500"))


# ------------------------------------------------------------------ Lac Courte Oreilles Band

def feathered_profile():
    """An unnamed man in a feathered headdress, in profile to the right; 36 wide, 66 tall."""
    o = path("M8 58C2 40 2 18 14 8C22 2 32 4 36 12L30 16C24 12 18 18 16 26L20 60C16 66 10 64 8 58Z", INK) + path("M12 52C8 36 8 22 17 14C22 10 28 11 31 14C24 14 18 22 17 34L18 54Z", WHITE)
    o += "".join(path(f"M{9 + i * .4} {46 - i * 8}L{16 + i * .2} {44 - i * 8}", "none", stroke=INK, sw=1.6) for i in range(4))
    o += path("M20 18C26 14 33 16 34 20L37 27L34.6 29L35 33C34 37 30 37 28 37L27 44L19 42Z", "#a8662c", stroke=INK, sw=.7) + path("M19 18C24 12 33 13 35 17L34.4 20C28 17 23 20 20 25Z", "#d8a03c", stroke=INK, sw=.6)
    return o + path("M19 26L17 44L22 45L23 28Z", INK) + g(feather(), 20, 44, .9)


@tribe("Lac Courte Oreilles Pride of the Ojibwe")
def lco_pride(k):
    k.face = "#e3e9f8"
    k.add(rect(2.4, 2.4, 295, 145, "none", 8, stroke=WHITE, sw=5), rect(5.4, 5.4, 289, 139, "none", 7, stroke="#e08a7a", sw=1), rect(9, 9, 282, 132, "none", 6, stroke="#8a93a8", sw=1))
    k.add(circle(49, 75, 36, "#f6e61c"), g(feathered_profile(), 29, 42, .98))
    for x, h in ((32, 28), (54, 32), (75, 30), (112, 22), (150, 20), (196, 26), (241, 24), (274, 32)):
        k.add(nw.conifer(x, 121, h, "#2c7a4a"))
    k.over(lab(149, 33, "LAC COURTE OREILLES", 17, "#2a4fb0", 208, HEAVY, "900"), dies.fit("P1682", 100, 258, 43, 64, 8.4, INK, .78))
    k.over(lab(148, 127, "PRIDE OF THE OJIBWE", 14.6, WHITE, 200, SANS, "700", stroke="#8f98b0", sw=1.6))
    holes(k, ((63, 16), (236, 16), (63, 134), (236, 134)), "#6a7078", 3.4)


def sketched_eagle():
    """An eagle in pencil line: white head to the right, brown feathered back; 122 wide, 116 tall."""
    brown, dk = "#6f5140", "#33241c"
    o = path("M0 116V66C10 58 22 58 34 60C52 60 66 66 82 74C98 82 112 94 122 106L70 116Z", brown)
    o += "".join(path(f"M{x} {y}l3 9l-6 -2Z", ("#4a3328", "#8a6a54", "#3a271e")[(x + y) % 3]) for y in range(64, 112, 7) for x in range(3 + (y % 5), min(118, int(64 + (y - 62) * 1.25)), 7))
    o += path("M6 68C4 44 8 18 24 6C38 -3 56 0 64 12C68 18 66 26 60 30C54 38 58 50 52 58C40 66 20 60 6 68Z", "#f4f3f1", stroke="#8a8680", sw=.8)
    o += path("M12 58C14 44 14 26 26 12M20 58C22 46 22 32 32 20M30 56C30 46 32 40 38 34M42 56C42 50 44 44 48 40M34 6C44 3 52 6 58 10", "none", stroke="#b8b4ae", sw=.8)
    o += path("M46 20C54 12 68 14 74 20C80 26 80 38 76 48C74 44 74 40 70 38C62 38 54 40 46 34C44 30 44 24 46 20Z", "#e2d03c", stroke=dk, sw=.8) + path("M50 32C58 34 64 32 72 36M60 20C62 18 66 20 66 22", "none", stroke=dk, sw=.8)
    return o + path("M38 20C44 16 50 16 54 19L46 21Z", "#7a6a3c", stroke=dk, sw=.6) + circle(47, 23, 2.8, "#f0e08a", stroke=dk, sw=.7) + circle(47.6, 23, 1.3, dk)


def lco_eagle(k, body, foot):
    k.face = "#dddde0"
    frame(k, "#8a8c92", 1.4)
    k.add(g(sketched_eagle(), 8, 30, .98))
    k.over(lab(150, 22, "LAC COURTE OREILLES", 13, "#c8283c", 144, SLAB, "900", stroke="#c8283c", sw=.4), foot, body)


@tribe("Lac Courte Oreilles Eagle")
def lco_ojibwe(k):
    staff = path("M280 26C284 22 288 24 287 29L281 108", "none", stroke="#6a4a30", sw=2, cap="round") + "".join(g(feather("#efe6de", "#3a2f2c", "#3a2f2c", 6, 24), 283 - i * .5, 38 + i * 15, rotate=(24, -20, 26, -8)[i]) for i in range(4)) + circle(284, 33, 3, "#b8404c")
    lco_eagle(k, dies.fit("A517", 100, 240, 46, 68, 8, INK, .76), rect(73, 122, 154, 17, "#cf2f40") + lab(150, 135.6, "OJIBWE  NATION", 13.6, WHITE, 120, SLAB, "900"))
    k.over(staff)


@tribe("Lac Courte Oreilles Veteran")
def lco_veteran(k):
    s = circle(0, 0, 23, "#7a6a2c") + circle(0, 0, 21.6, "#ecd034") + circle(0, 0, 14, "#f6ecc0", stroke="#7a6a2c", sw=.8)
    s += path("M-9 6C-9 -2 -5 -6 0 -7C5 -6 9 -2 9 6Z", "#4a5a3a") + path("M-10 -4L-6 5M10 -4L6 5", "none", stroke="#b8322c", sw=2) + star(0, 0, 4, "#d8b23a") + path("M-9 7H9", "none", stroke="#2a3a7a", sw=2)
    s += ins.arc_text("UNITED STATES", 16, 0, 5, "#3a3418", span=150, family=SANS) + ins.arc_text("VETERANS", 16, 180, 5, "#3a3418", span=92, inside=True, family=SANS)
    fan = "".join(g(feather("#f0ece6", "#2a2426", "#2a2426", 5.4, 24) + ellipse(0, 25, 1, 3.4, "#c8303c"), x, 95, rotate=-x_ * 7) for x, x_ in zip((257, 262, 267, 272, 277), (-2, -1, 0, 1, 2)))
    lco_eagle(k, dies.fit("A263", 100, 234, 46, 68, 8, INK, .76), rect(75, 123, 146, 16, "#dddde0") + lab(148, 137.6, "VETERAN", 17, "#c8283c", 136, SLAB, "900", stroke="#c8283c", sw=.8))
    k.add(fan, g(s, 266, 73))


# ------------------------------------------------------------------ Lac du Flambeau Band

@tribe("Lac du Flambeau Ojibwe Nation")
def ldf(k):
    red, blue, paper = "#a30d14", "#2a2590", "#dfe6e0"
    k.face = paper
    k.add(rect(0, 0, 300, 44, red), rect(0, 104, 300, 46, "#1f1a80"))
    k.add("".join(rect(0, 44 + i * 2.2, 300, round(1.9 - i * .22, 2), "#b8323a") + rect(0, round(102 - i * 2.2, 1), 300, round(1.9 - i * .22, 2), "#3a35a0") for i in range(8)))
    s = circle(0, 0, 40, "#b8bcc0", stroke=INK, sw=1.4) + circle(0, 0, 32, "#d3e2ee", stroke=INK, sw=1.4) + "".join(g(path("M-1.4 -40L1.4 -32", "none", stroke="#5a5e64", sw=1.2), rotate=a) for a in range(0, 360, 12))
    body = path("M-34 -6L-24 -18L-16 -10L-8 -22L4 -12L14 -24L24 -12L34 -18V6H-34Z", "#2c3a5a") + circle(8, -20, 8, "#c8202c") + path("M-34 2C-20 -4 20 -4 34 4V34H-34Z", "#e6ecf0")
    body += path("M-6 -12C0 -18 10 -16 12 -8C14 -2 10 4 6 8L20 12C22 18 20 24 14 26L-14 22C-20 14 -14 4 -6 2Z", INK) + path("M2 -10C6 -12 10 -9 10 -5C10 0 6 4 3 3C0 0 -1 -6 2 -10Z", "#d8d2ca") + path("M-24 20C-14 12 0 14 10 20C0 28 -16 28 -24 20Z", "#f4f6f8", stroke=INK, sw=1) + path("M-20 22L22 -2M-30 10L-18 14M16 16L26 18", "none", stroke=INK, sw=1.6)
    s += clip(k, body, "M-31 0A31 31 0 1 1 31 0A31 31 0 1 1 -31 0Z")
    s += "".join(path(f"M{x * 38} -18C{x * 46} -14 {x * 46} -4 {x * 40} -4C{x * 44} -8 {x * 42} -12 {x * 36} -12Z", "#d8303a", stroke=INK, sw=.8) for x in (-1, 1))
    s += "".join(g(feather(WHITE, INK, INK, 6, 24), x, y) for x, y in ((-31, 25), (-20, 34), (-7, 39), (7, 39), (20, 34), (31, 25)))
    k.add(g(s, 61, 67, 1.02))
    k.over(lab(149, 20.6, "LAC DU FLAMBEAU", 12.6, WHITE, 124, SANS, "500"), lab(150, 136.6, "OJIBWE NATION", 13, WHITE, 104, SANS, "500"))
    k.over(dies.fit("3158", 132, 282, 39, 71, 10.6, "#8a86dc", .8), dies.fit("3158", 132, 282, 39, 71, 7.6, blue, .8))
    k.add(rect(1, 1, 298, 148, "none", 8, stroke=INK, sw=2))


# ------------------------------------------------------------------ Menominee Nation

@tribe("Menominee Nation")
def menominee(k):
    green = "#0c8038"
    k.face = k.lin([(0, "#8fd0e4"), (.3, "#d8eef4"), (.42, WHITE)])
    k.add(rect(1.4, 1.4, 297, 147, "none", 9, stroke=INK, sw=2.8))
    trees = "M3 148V104L8 106L6 100L13 102L18 93L22 101L30 98L26 106L36 103L41 109L47 107V122L56 118L60 124L64 112L70 105L76 113L82 104L88 114L94 108L92 120L104 122L112 126L122 121L130 126L136 111L142 122L156 118L164 124L176 117L190 124L204 120L216 126L230 121L240 124L252 116L262 108V96L268 88L272 94L282 78L280 92L291 74L288 96L297 90V148Z"
    k.add(path(trees, green), firline(50, 100, 126, 34, green, 7), firline(120, 240, 128, 16, green, 3), path("M264 110C262 92 266 82 262 70M272 104L280 72M282 100L292 78M264 86L256 78M276 86L270 74", "none", stroke=green, sw=2.6, cap="round"))
    k.add(g(soaring(INK, WHITE), 21, 73, 1.4))
    k.over(lab(149, 24, "WISCONSIN", 17.6, WHITE, 112, SANS, "700", stroke="#a9d8e6", sw=1), dies.fit("A40718", 60, 268, 39, 68, 6.2, INK, .76), lab(150, 142, "MENOMINEE NATION", 15.6, WHITE, 166, SANS, "500"))


def omaeqnomenewak(k):
    k.face = "#fdfdfd"
    k.add(rect(2, 2, 296, 146, "none", 9, stroke="#3a3c40", sw=2.4))
    k.over(lab(152, 20, "WISCONSIN", 13, INK, 88, HUMAN, "500"), lab(150, 141, "OMĀĒQNOMENĒWAK", 13, INK, 156, HUMAN, "500"))


@tribe("Menominee Nation Shield")
def menominee_shield(k):
    omaeqnomenewak(k)
    s = "".join(g(feather(WHITE, INK, INK, 7, 38), round(30 * math.cos(math.radians(a)), 1), round(18 + 14 * math.sin(math.radians(a)), 1), rotate=(90 - a) * -.16) for a in range(180, -1, -18))
    s += "".join(g(feather(WHITE, INK, INK, 7, 34), x, 30) for x in (-20, -12, -4, 4, 12, 20))
    s += circle(0, 0, 32, INK) + "".join(g(rect(-1.4, -32, 2.8, 5, ("#f4e81c", "#2f7ac0", WHITE)[i % 3]), rotate=i * 15) for i in range(24)) + circle(0, 0, 27, "#f2e61a", stroke=INK, sw=1)
    s += path("M-8 -6C-8 -15 8 -15 8 -6C9 0 7 5 4.6 8L4 12C9 13 12 15 14 19H-14C-12 15 -9 13 -4 12L-4.6 8C-7 5 -9 0 -8 -6Z", INK) + g(feather(INK, INK, INK, 5, 14), 3, -12, rotate=196) + path("M-8 -7C-4 -9 4 -9 8 -7", "none", stroke="#b8322c", sw=1.8) + path("M-26 5H-12M12 5H26", "none", stroke="#b8322c", sw=2)
    k.add(g(s, 48, 54))
    k.over(dies.fit("4173", 110, 270, 44, 65, 8, "#232126", .76))


@tribe("Menominee Nation Thunderbird")
def menominee_thunderbird(k):
    omaeqnomenewak(k)
    red = "#8a1a22"
    half = path("M0 -24L6 -20L4 -12L14 -16L24 -12L42 2L36 4L37 9L30 7L30 13L23 10L22 15L10 4L6 8L18 34H8L0 18Z", red, stroke=INK, sw=1.6, join="round")
    half += path("M12 -8L30 3M8 -3L24 8", "none", stroke=WHITE, sw=1.4)
    s = half + g(half, 0, 0, -1, 1) + path("M-5 -21L0 -34L8 -29L4 -24L5 -14H-5Z", red, stroke=INK, sw=1.4) + circle(1.4, -27, 1.1, WHITE) + path("M-9 -9L0 4L9 -9M0 4V14M-5 34V24L0 16L5 24V34M0 24V34", "none", stroke=WHITE, sw=2) + path("M-9 -9L0 4L9 -9", "none", stroke=INK, sw=.6)
    k.add(g(s, 56, 72, .98))
    k.over(dies.fit("6052", 110, 270, 44, 65, 8, "#232126", .76))


# ------------------------------------------------------------------ Oneida Nation

PURPLE = "#4a2a8e"


def wampum(x, y, s=1, c=WHITE):
    """The Hiawatha belt's squares and tree in outline; 60 wide."""
    return g("".join(rect(a, -4, 8, 8, "none", stroke=c, sw=1.5) for a in (4, 16, 37, 49)) + path("M0 0H4M12 0H16M24 0H37M45 0H49M57 0H61", "none", stroke=c, sw=1.5) + path("M30.5 -7L35 1L32 1V5H29V1H26Z", c), x, y, s)


@tribe("Oneida Nation")
def oneida_first(k):
    wash = "#4a48c0"
    k.face = "#fdfdfe"
    k.add(g("".join(ellipse(x, y, rx, ry, wash, .5) for x, y, rx, ry in ((14, 30, 12, 22), (12, 70, 9, 30), (22, 112, 16, 9), (40, 118, 22, 7), (54, 40, 26, 4), (16, 10, 12, 8), (58, 142, 14, 5)))))
    k.add(path("M30 3H92C86 12 84 24 90 36C74 42 56 38 44 30C36 24 32 14 30 3Z", "#f6f4fa"), "".join(path(f"M{34 + i * 7} {4 + i % 3}C{40 + i * 7} {12 + i % 2 * 2} {42 + i * 6} {26 + i % 3 * 2} {48 + i * 5} {34 + i % 2}", "none", stroke=("#2a1c3a", "#6a5ac0")[i % 2], sw=1.5, cap="round") for i in range(7)))
    k.add(path("M88 6C104 0 126 10 130 24C131 34 130 42 127 45C125 38 120 32 110 32C102 34 94 38 88 37C84 28 84 14 88 6Z", "#f2ce1c", stroke="#5a3a6a", sw=1.1), path("M92 29C102 24 114 24 124 32M101 12C106 10 111 13 111 17", "none", stroke="#5a3a6a", sw=1.4))
    k.add(path("M48 9C60 6 76 10 88 18L84 21C74 15 60 13 50 15Z", "#1c1228"), path("M58 21C64 14 76 15 82 22C75 28 64 28 58 21Z", "#f2ce1c", stroke="#1c1228", sw=1.4), circle(71, 21, 3.4, INK))
    k.add(nw.conifer(27, 116, 108, "#17141c"))
    k.add(path("M14 113L60 113L58 116L30 118C44 120 54 128 58 138C48 134 46 130 40 128L36 138L30 128L18 138C20 126 22 120 28 118L14 116Z", "#17141c"), path("M24 140C30 134 48 134 60 140L56 143H28Z", "#17141c"))
    k.add(rect(1.4, 1.4, 297, 147, "none", 9, stroke=INK, sw=2.6))
    k.over(lab(214, 27, "ONEIDA NATION", 18, PURPLE, 156, SANS, "700"), dies.fit("5296", 84, 248, 44, 66, 8, PURPLE, .76))


@tribe("Oneida Nation Eagle")
def oneida_eagle(k):
    k.face = WHITE
    # the bald eagle: white crown, hooked yellow beak, black breast
    k.add(path("M2 150V96C10 100 14 106 20 104C36 108 50 104 68 96C64 110 70 120 72 150Z", INK), path("M2 104V62C10 46 28 36 48 37C66 38 80 48 84 62C88 78 80 92 70 98C62 92 66 104 58 102C52 98 54 108 46 106C40 100 40 110 32 108C26 104 28 112 20 108C14 104 10 110 2 104Z", WHITE, stroke=INK, sw=1.4))
    k.add(path("M8 84C16 80 22 72 26 64M14 96C24 90 34 80 38 70M30 100C38 94 46 86 48 78M46 100C52 94 58 88 60 82M12 66C18 58 26 52 34 50M22 46C32 42 44 42 54 46", "none", stroke="#8a8c92", sw=1.1))
    k.add(path("M58 64C64 60 72 60 78 64C88 68 98 78 97 92C97 102 92 110 87 112C88 104 86 98 80 94C72 90 66 86 60 80Z", "#f2d21c", stroke=INK, sw=1.4), path("M62 80C70 82 78 84 84 88M78 72C82 70 86 73 86 77", "none", stroke=INK, sw=1.2))
    k.add(path("M40 58C48 54 58 56 66 62L58 66C50 66 44 62 40 58Z", INK), circle(56, 65, 4.4, "#f2d21c", stroke=INK, sw=1), circle(57, 65, 2, INK))
    k.add(path("M8 5H34V9H48V5H56V9H244V5H252V9H266V5H292V30H266V26H252V30H244V26H56V30H48V26H34V30H8Z", PURPLE))
    k.add("".join(path(f"M{x} 11L{x + 5} 17.5L{x} 24L{x - 5} 17.5Z", WHITE) for x in (28, 272)), "".join(rect(x, 9, 2.4, 17, WHITE) for x in (16, 40, 258, 281)))
    k.over(lab(150, 23.4, "ONEIDA NATION", 14.4, WHITE, 152, WIDE, "900"), lab(196, 104, "E-4218", 74, INK, 188, HEAVY, "900"))
    k.over(rect(92, 116, 119, 26, WHITE, stroke="#6a6c72", sw=2), rect(1.4, 1.4, 297, 147, "none", 9, stroke=INK, sw=2.6))


def paw(c=WHITE):
    return path("M0 -2C7 -2 12 5 12 10C12 16 6 15 0 14C-6 15 -12 16 -12 10C-12 5 -7 -2 0 -2Z", c) + "".join(ellipse(x, y, 3.6, 5.2, c, rotate=r) for x, y, r in ((-13, -4, -20), (-5, -11, -6), (5, -11, 6), (13, -4, 20)))


def bear_track(c=WHITE):
    return path("M-11 0C-11 -6 11 -8 13 0C15 8 10 24 0 26C-8 26 -10 8 -11 0Z", c) + "".join(ellipse(x, y, 2.6, 3.6, c) + path(f"M{x - 1.4} {y - 5}L{x + (x > 0) * 1.4 - .6} {y - 14}L{x + 1.6} {y - 5}Z", c) for x, y in ((-10, -7), (-5, -10), (1, -11.4), (7, -10), (12.4, -7)))


def clan_turtle(c=WHITE):
    limb = path("M8 -10L17 -17L15 -8ZM10 8L17 14L10 16Z", c)
    return path("M0 -12C9 -12 12 -5 12 2C12 10 7 15 0 16C-7 15 -12 10 -12 2C-12 -5 -9 -12 0 -12Z", c) + path("M-3.4 -11C-4 -18 -2 -20 0 -23C2 -20 4 -18 3.4 -11Z", c) + limb + g(limb, 0, 0, -1, 1) + path("M-1.6 15L0 21L1.6 15Z", c)


@tribe("Oneida Nation Clans")
def oneida_clans(k):
    k.face = WHITE
    k.add(path("M0 0H90C58 18 42 44 42 75C42 106 58 132 90 150H0Z", "#5a4aa6"), g(clan_turtle(), 21, 27), g(paw(), 21, 74), g(bear_track(), 21, 118, .94))
    k.add(rect(.8, .8, 298.4, 148.4, "none", 8, stroke="#3a3a44", sw=1.2))
    k.over(lab(150, 26, "ONEIDA NATION", 17, "#4a3f9e", 154, WIDE, "900"), dies.fit("30716", 90, 266, 46, 57, 12, "#232624", .84), lab(148, 138, "TURTLE CLAN", 15, "#4a3f9e", 116, WIDE, "900"))
    k.over("".join(circle(x, y, 3.4, WHITE, stroke="#2a2c34", sw=1) for x, y in ((64, 23), (235, 23), (64, 133), (235, 133))))


def clan_plate(k, animal, motto, chars, w):
    k.face = "#0e0d12"
    k.add(rect(0, 0, 300, 20, "#5a2f9e"), rect(0, 20, 300, 1.8, "#d8d2ea"), wampum(4, 12, .92), wampum(240, 12, .92))
    k.over(lab(150, 18, "ONEIDA   NATION", 15.6, WHITE, 142, WIDE, "700"), animal, dies.fit(chars, 84, 282, 42, 70, 11, "#f3f2f4", .8), lab(150, 136.6, motto, 11.4, WHITE, w, "'Apple Chancery','Snell Roundhand',cursive", "500"))
    holes(k, ((62, 137), (238, 137)), "#8a8a92", 3.6)


def bear_face():
    """A brown bear's face in flat tones; 72 wide, 80 tall."""
    dk, mid, tan, lt = "#3a1f12", "#8a4318", "#c9905a", "#e6cda4"
    half = circle(12, 12, 11, tan) + circle(13, 13, 7, dk) + path("M36 6C22 4 10 14 7 28C2 36 0 48 4 56L9 55L9 63L15 61L18 70L24 68L30 76L36 78Z", mid)
    half += path("M36 8C26 6 16 12 13 20C20 18 28 20 36 26Z", tan) + path("M36 24C28 20 18 22 14 32C12 40 16 48 24 50L30 46L36 34Z", dk) + path("M36 36L28 46C24 54 26 64 36 68Z", lt) + path("M9 44C8 52 12 60 20 64L24 58C18 56 14 50 9 44Z", "#b8602a")
    return half + g(half, 72, 0, -1, 1) + "".join(ellipse(x, 36, 3.4, 2, WHITE) + circle(x, 36, 1.3, INK) for x in (24, 48)) + path("M28 50C30 46 42 46 44 50C43 56 38 58 36 60C34 58 29 56 28 50Z", INK) + path("M36 60V66M36 66C32 68 30 66 29 64M36 66C40 68 42 66 43 64", "none", stroke=INK, sw=1.4) + path("M33 78L36 84L39 78Z", tan)


@tribe("Oneida Nation Bear Clan")
def oneida_bear(k):
    clan_plate(k, g(bear_face(), 6, 33, 1), "Keepers of the Medicine", "41827", 104)


def shell_turtle():
    """A turtle from above, head up, its shell in greens and greys; 72 wide, 96 tall."""
    dk, md, lt, gy, ink = "#33441c", "#5a7a2c", "#b9c46a", "#93a8a4", "#1c2614"
    o = path("M30 14C29 6 32 1 36 0C40 1 43 6 42 14Z", md, stroke=ink, sw=.8) + path("M32 90L36 100L40 90Z", md)
    for s in (1, -1):
        o += g(path("M20 20L33 8L38 9L36 15L30 28ZM24 62L34 68L38 75L32 77L22 72Z", md, stroke=ink, sw=.8) + path("M35 9L40 7M36 12L41 12M34 74L38 78M36 71L41 74", "none", stroke=lt, sw=1), 36, 0, s, 1)
    o += path("M36 12C56 12 66 30 66 50C66 72 54 90 36 92C18 90 6 72 6 50C6 30 16 12 36 12Z", ink)
    cells = [((36, 23), 9, 7, lt), ((36, 40), 11, 8, md), ((36, 57), 11, 8, lt), ((36, 74), 9, 7, gy), ((20, 32), 6.4, 7, dk), ((52, 32), 6.4, 7, dk), ((17, 49), 6.6, 8, gy), ((55, 49), 6.6, 8, gy), ((21, 67), 6.4, 7, dk), ((51, 67), 6.4, 7, dk)]
    o += "".join(poly([(x + rx * math.cos(math.radians(a)), y + ry * math.sin(math.radians(a))) for a in range(0, 360, 60)], c) for (x, y), rx, ry, c in cells)
    for i in range(20):
        a = math.radians(i * 18)
        o += circle(round(36 + 26.6 * math.cos(a), 1), round(52 + 36.6 * math.sin(a), 1), 3, (lt, gy, md, dk)[i % 4])
    return o


@tribe("Oneida Nation Turtle Clan")
def oneida_turtle(k):
    clan_plate(k, g(shell_turtle(), 8, 27, .98), "Keepers of the Environment", "52936", 124)


def blue_wolf():
    """A wolf's face in flat blues; 70 wide, 88 tall."""
    dk, md, lt, pale = "#16294e", "#2f5fae", "#6f9fdc", "#cfe0f4"
    half = path("M35 14L22 18L8 0C2 10 2 24 6 34C0 44 -1 58 4 70L9 66L11 78L17 73L22 86L28 80L35 88Z", md) + path("M10 7L20 20L9 29C6 22 7 14 10 7Z", dk)
    half += path("M35 14L24 20C16 30 10 38 8 50C14 46 20 46 26 50L35 40Z", dk) + path("M4 50C6 60 10 66 18 70L24 60C16 58 10 56 4 50Z", lt) + path("M35 44L27 52C22 60 24 72 35 78Z", lt) + path("M35 18L30 24L32 40L35 44Z", lt) + path("M10 42C16 36 24 38 29 46L25 58C22 50 16 46 10 42Z", pale)
    return half + g(half, 70, 0, -1, 1) + "".join(ellipse(x, 45, 3.6, 2.2, WHITE) + circle(x, 45, 1.4, INK) for x in (21, 49)) + path("M28 62C30 58 40 58 42 62C41 68 37 70 35 72C33 70 29 68 28 62Z", dk) + path("M35 72V77M35 77C31 79 29 78 27 75M35 77C39 79 41 78 43 75", "none", stroke=dk, sw=1.4)


@tribe("Oneida Nation Wolf Clan")
def oneida_wolf(k):
    clan_plate(k, g(blue_wolf(), 8, 33, 1), "The Path Finder", "60483", 74)


@tribe("Oneida Nation Vietnam War Veteran")
def oneida_vietnam(k):
    red, navy = "#e0243c", "#22347e"
    k.face = "#f3f3f1"
    k.add(rect(4, 4, 292, 142, "none", 8, stroke="#d3d4d6", sw=2))
    s = circle(0, 0, 40, WHITE, stroke=navy, sw=2) + circle(0, 0, 37.6, "none", stroke=red, sw=1.4) + circle(0, 0, 27.6, "#f7f8fa", stroke=red, sw=1.2)
    s += ins.arc_text("REVOLUTIONARY WAR TO THE PRESENT", 29.4, 0, 5.4, navy, span=218, family=SANS) + ins.arc_text("ONEIDA VETERANS", 29.4, 180, 5.4, navy, span=100, inside=True, family=SANS)
    s += path("M-20 -6L-14 20M20 -8L4 20", "none", stroke="#5a4a3a", sw=1.2) + g(ins.wave(0, 0, 15, 10, .1), -21, -11) + path("M20 -10L9 0L5 12L17 2Z", red, stroke=WHITE, sw=.8) + path("M17 -6L8 4", "none", stroke=WHITE, sw=1.6)
    s += g(soaring(INK, WHITE), 1, -6, 1.15) + path("M-22 14C-10 10 10 10 22 14C16 24 -16 24 -22 14Z", "#2f55a8", stroke=INK, sw=.7) + g(wampum(0, 0, .34), -10, 17)
    k.add(g(s, 43, 72), "".join(g(feather(WHITE, INK, INK, 6, 23) + path("M-2.6 1L0 -3L2.6 1V6H-2.6Z", red), x, y) for x, y in ((6, 98), (81, 98), (43, 114))))
    k.over(lab(21, 135, "X", 22, INK, 15, OLDSERIF, "700"), g(path("M0 2C8 -2 16 5 27 1V20C16 24 8 17 0 21Z", WHITE, stroke="#b8404c", sw=1.2) + path("M9 8C10 4 17 4 18 8V13C17 17 10 17 9 13Z", INK), 6, 7))
    k.over(lab(141, 24, "ONEIDA NATION", 18, navy, 144, SANS, "700"), dies.fit("7385", 102, 272, 42, 70, 11, red, .78), rect(69, 125, 147, 13, navy), lab(142, 135.4, "VIETNAM WAR VETERAN", 11, WHITE, 112, SANS, "700", style="italic"))
    holes(k, ((56, 15), (226, 15), (58, 133), (226, 133)), "#5a5e64", 3.4)


@tribe("Oneida Nation No More Stolen Sisters")
def oneida_mmiw(k):
    red, pale, vine = "#a3283c", "#efe4ee", "#8fa08c"
    k.face = "#1b181a"
    hand = "".join(path(d, "none", stroke=c, sw=w, cap="round") for c, w in (("#e8c9d0", 17), (red, 15)) for d in ("M10 10L20 44", "M36 -6L38 38", "M62 -4L56 40", "M86 12L70 48"))
    palm = path("M8 50C16 36 66 34 78 50C84 62 82 76 90 82C98 78 108 82 109 90C108 98 98 100 90 101C82 108 74 120 66 126L0 128V62Z", red, stroke="#e8c9d0", sw=1.4)
    k.add(hand, palm, "".join(path(d, "none", stroke="#1b181a", sw=1.6) for d in ("M14 27L25 24M29 18H46M50 20L68 22M72 32L86 38", "M12 58C30 50 60 50 76 60M12 70C30 64 50 62 70 72")))
    # an unnamed woman in white silhouette, one fist raised, hair blown back
    k.add(path("M25 22L27 46L37 62", "none", stroke=pale, sw=8.4, cap="round", join="round"), circle(24.6, 20, 5.6, pale), ellipse(44, 45, 6.6, 8.4, pale), path("M38 40C42 33 52 34 56 40C62 46 60 56 67 64C60 64 60 70 62 76C54 72 50 62 49 54Z", pale))
    k.add(path("M41 50H48V58C54 59 58 62 58 68C58 78 53 84 54 92C56 102 62 112 64 124C66 134 65 142 66 150H20C21 136 25 122 30 110C34 100 35 92 32 82C30 74 28 64 31 60C34 58 38 59 41 58Z", pale))
    k.add("".join(pen(p, vine, 1.8) for p in (((0, 146), (22, 128), (44, 116), (58, 96), (66, 78)), ((22, 150), (50, 136), (72, 118), (86, 104)), ((0, 112), (12, 96), (10, 74)), ((60, 150), (70, 134), (66, 116)))))
    k.add("".join(ellipse(x, y, 4.6, 2.2, c, rotate=r) for x, y, r, c in ((14, 128, -40, vine), (34, 126, 20, vine), (60, 104, -60, vine), (66, 92, 10, "#7fae4a"), (52, 140, -30, vine), (78, 118, 30, vine), (70, 126, -10, vine), (6, 104, 40, vine), (16, 88, -40, vine), (40, 114, -50, vine), (28, 142, 10, vine))))

    def bloom(x, y, r, c, eye, edge):
        return g("".join(g(path(f"M0 0C{-r * .6} {-r * .3} {-r * .5} {-r} 0 {-r}C{r * .5} {-r} {r * .6} {-r * .3} 0 0Z", c, stroke=edge, sw=.9), rotate=a) for a in range(0, 360, 60)) + circle(0, 0, r * .28, eye), x, y)
    k.add(bloom(72, 57, 13, "#5a5cae", "#e8a0a8", pale), bloom(87, 103, 10, "#e2b23c", WHITE, "#fbeab8"), circle(10, 65, 6, "none", stroke="#e8c9d0", sw=2), circle(10, 65, 2.4, "#e8c9d0"), path("M76 116C80 110 92 112 92 117C90 124 86 127 83 128C79 126 76 122 76 116Z", "#a83a2c"), "".join(circle(x, y, .7, "#f2d8a0") for x, y in ((80, 116), (84, 118), (88, 116), (83, 122))))
    k.over(lab(158, 21, "ONEIDA NATION", 11.6, pale, 90, SANS, "700"), "".join(path(f"M{x} 17L{x + 5} 14.4L{x + 10} 17L{x + 5} 19.6Z", pale) for x in (87, 98, 207, 218)))
    k.over(lab(160, 34, "No More Stolen Sisters", 11.8, pale, 128, SANS, "700", style="italic"), lab(203, 112, "14806", 96, "#e6dfe6", 170, HEAVY, "900"))
    k.over(lab(147, 130, "Missing & Murdered", 12, pale, 117, SANS, "700", style="italic"), lab(147, 143, "Indigenous Women", 12, pale, 112, SANS, "700", style="italic"))
    holes(k, ((66, 16), (236, 16), (62, 131), (234, 134)), WHITE, 3.8)


# ------------------------------------------------------------------ Red Cliff and St. Croix

@tribe("Red Cliff Band")
def red_cliff(k):
    k.face = k.lin([(0, "#5f96c4"), (.14, "#8fb8d8"), (.29, "#c9deea"), (.3, "#3f7fae"), (.5, "#6fa8c8"), (.78, "#4f90b4"), (1, "#6fb0c8")])
    k.add("".join(line(x, y, x + w, y, "#a8cee0", .7, .5, cap="round") for x, y, w in ((70, 60, 60), (150, 66, 70), (90, 84, 50), (180, 92, 60), (60, 104, 60), (200, 112, 60), (110, 118, 70), (120, 54, 100))))
    k.add(path("M8 62L16 60L24 66L34 64L42 58L50 62L56 72L52 82L60 90L62 104L56 112L40 110L28 114L8 112Z", "#a8683c"), path("M8 66L20 72L16 88L28 96L22 112L8 112ZM42 60L38 74L46 84L42 100L50 110L40 110L34 92L36 76Z", "#6a3c24"), path("M24 68L30 76L26 88M50 66L46 76L54 92", "none", stroke="#e0a878", sw=1.6))
    k.add(path("M8 58C14 50 22 56 28 58C36 52 44 54 52 60L46 66L34 62L22 68L8 66Z", "#2c5a34"), path("M8 112L62 110C56 122 64 130 52 142H8Z", "#35503c", opacity=.75))
    s = circle(0, 0, 44, "#2f4f66", .28) + circle(0, 0, 35, "none", stroke="#2f4f66", sw=1) + ins.arc_text("RED CLIFF BAND OF LAKE SUPERIOR CHIPPEWA", 37, 0, 5.4, "#2f4f66", span=300, family=SANS)
    s += path("M-24 10C-18 -14 -4 -24 8 -26C2 -14 10 -8 20 -10C12 0 14 10 24 14C10 14 4 22 -2 28C-6 18 -14 14 -24 10Z", "#2f4f66", .6)
    k.add(g(s, 151, 74, opacity=.8))
    k.add(rect(2.4, 2.4, 295, 145, "none", 9, stroke="#f2f6f8", sw=6))
    k.over(dies.fit("R20634", 88, 284, 45, 60, 6.6, WHITE, .72), lab(150, 25.6, "Red Cliff Band", 18.6, "#1c2a34", 150, HAND, "700", stroke="#1c2a34", sw=.6), lab(150, 136.6, "Lake Superior Chippewa", 11.6, "#1c2a34", 150, HAND, "700"))
    holes(k, ((63, 17), (237, 17), (63, 133), (237, 133)), WHITE, 3.4)


@tribe("St. Croix Chippewa")
def st_croix(k):
    k.face = k.lin([(0, "#f8f01c"), (.2, "#fbd31c"), (.45, "#f48a1c"), (.72, "#ea3418"), (1, "#d8240f")])
    sun = k.rad([(0, "#fdf32c"), (.6, "#fbc81c"), (1, "#f07a1c")], .5, .7, .7)
    k.add(circle(152, 124, 64, sun))
    k.add(path("M0 150V127" + "".join(f"L{i * 5} {126 - (i * 7) % 5 - (i * 3) % 4}L{i * 5 + 2.5} {128 - (i * 5) % 3}" for i in range(61)) + "V150Z", INK), ellipse(150, 140, 76, 4.6, "#d8dade"), ellipse(150, 143, 60, 2.4, "#8a8c90"))

    def rice(x, y, h, lean):
        """A stalk of wild rice, its head loose and drooping."""
        o = path(f"M{x} {y}C{x} {y - h * .5} {x + lean * .4} {y - h * .8} {x + lean} {y - h}", "none", stroke=INK, sw=1.4)
        return o + "".join(path(f"M{x + lean * (.3 + i * .1):.1f} {y - h * (.62 + i * .06):.1f}l{(-1) ** i * 7} -5l{(-1) ** i * -3} 5Z", INK) for i in range(7))
    k.add(rice(152, 146, 96, -2), rice(154, 146, 74, 16), rice(150, 146, 70, -18), rice(12, 128, 34, 6), rice(24, 128, 38, 10), rice(282, 128, 40, -8), rice(272, 128, 34, 4), rice(292, 128, 30, -4))
    k.add(path("M152 120L146 104L154 112L158 98L158 118Z", INK))
    k.over(g(path(EAGLE, INK), 34, 22, 1.9, 1.15), lab(182, 24, "ST. CROIX CHIPPEWA", 18, INK, 192, HUMAN, "700", style="italic", stroke=INK, sw=.5))
    k.over(dies.fit("S8054", 54, 250, 41, 68, 8.6, "#241c1a", .76))
    k.add(rect(1, 1, 298, 148, "none", 6, stroke="#f4f0e0", sw=1.4))


# ------------------------------------------------------------------ Spirit Lake Tribe

@tribe("Spirit Lake Tribe")
def spirit_lake(k):
    blue = "#4f7fbc"
    k.face = k.lin([(0, "#f0efee"), (.68, "#eceae9"), (.84, "#e8a49c"), (1, "#c83430")])

    def tipi(c):
        return path("M0 -9L6 4H-6Z", c, stroke=INK, sw=1) + path("M0 -9L-2.6 -13M0 -9L2.6 -13M-1.4 4L0 -1L1.4 4Z", INK, stroke=INK, sw=.9)
    s = circle(0, 0, 35, blue, stroke="#2a3a5a", sw=.8) + circle(0, 0, 23.6, "#f2f0ea", stroke="#2a3a5a", sw=1)
    s += ins.arc_text("FT. TOTTEN", 26.4, 0, 5.4, "#16243c", span=58, family=SANS) + ins.arc_text("WOOD LAKE", 26.4, 90, 5.4, "#16243c", span=58, family=SANS) + ins.arc_text("CROW HILL", 26.4, 180, 5.4, "#16243c", span=54, inside=True, family=SANS) + ins.arc_text("ST. MICHAEL", 26.4, 270, 5.4, "#16243c", span=60, family=SANS)
    s += path("M-10 -18H9C12 -18 12 -13 9 -13H7V-2H-8V-14C-12 -13 -13 -18 -10 -18Z", "#fbfaf4", stroke=INK, sw=.8) + lab(0, -10, "TREATY", 4, INK, 13) + lab(0, -5.4, "1867", 4, INK, 9) + path("M-18 12L14 -4", "none", stroke=INK, sw=1.8) + path("M-18 14C-14 4 -18 -2 -14 -8L-10 0L-12 16Z", "#d8d4c8", stroke=INK, sw=.8)
    s += path("M-6 20C-8 12 -2 4 6 4C14 4 18 10 17 16L10 12L8 18L2 13Z", INK) + circle(6, 9, 3, "#d8b48a")
    s += g(tipi("#f4f2ea"), 0, -40, .8) + g(tipi("#c8242c"), 40, 0, .8, rotate=90) + g(tipi("#f4f2ea"), 0, 40, .8, rotate=180) + g(tipi("#e6cf3a"), -40, 0, .8, rotate=270)
    k.add(g(s, 62, 80, .98))
    k.over(lab(39, 28, "ND", 24, INK, 38, OLDSERIF, "500"), lab(150, 28, "SPIRIT LAKE", 24, INK, 160, OLDSERIF, "500"), lab(149, 136, "TRIBE", 23, INK, 78, OLDSERIF, "500"), dies.fit("4185", 131, 274, 46, 61, 9.4, INK, .82))
    k.over(rect(241, 9, 47, 30, "#d8382c", 2), lab(264.5, 28, "MO - YR", 10, INK, 36))
    holes(k, ((63, 20), (236, 20), (64, 132), (235, 132)), "#6a5a4c", 3)


# ------------------------------------------------------------------ Washington: Yakama and Spokane

def arrowhead(field="#22409a", edge="#c8303c", gold="#e3b93a"):
    """An eagle over a ribbon on a blue arrowhead edged in red; 82 wide, 100 tall."""
    sh = "M41 100C34 84 18 72 11 58L7 42C15 40 17 33 12 26L0 14L20 4L26 11C30 3 52 3 56 11L62 4L82 14L70 26C65 33 67 40 75 42L71 58C64 72 48 84 41 100Z"
    o = path(sh, WHITE, stroke=edge, sw=2.6, join="round") + g(path(sh, field), 3.3, 3, .92)
    o += lab(41, 20, "CONFEDERATED", 6.6, gold, 42) + lab(41, 26.6, "TRIBES AND BANDS", 5.6, gold, 50) + "".join(star(x, y, 2, gold) for x, y in ((41, 11), (26, 15), (56, 15), (12, 15), (70, 15)))
    o += path("M41 38C32 28 20 28 10 34C18 36 22 44 32 46H50C60 44 64 36 72 34C62 28 50 28 41 38Z", gold, stroke="#5a3a14", sw=.8) + path("M37 36C38 31 44 31 46 35L48 37L44 38L45 48H37Z", WHITE, stroke="#5a3a14", sw=.7) + path("M16 34C24 34 30 38 34 43M66 34C58 34 52 38 48 43", "none", stroke="#5a3a14", sw=.8)
    o += path("M18 50C32 54 50 54 64 50V58C50 62 32 62 18 58Z", WHITE, stroke=field, sw=.7) + lab(41, 58.4, "YAKAMA NATION", 5.4, field, 38) + lab(41, 69, "TREATY OF", 5.4, WHITE, 26)
    return o + "".join(lab(41, 75 + i * 5, c, 5, WHITE) for i, c in enumerate("1855")) + "".join(star(x, y, 1.9, WHITE) for x, y in ((24, 68), (58, 68), (30, 78), (52, 78)))


def yakama_ground(k):
    k.face = k.lin([(0, "#2a4a94"), (.1, "#5a7ec0"), (.26, "#e9eff2"), (.72, "#e6edf0"), (.92, "#5a7ec0"), (1, "#2a4a94")])


@tribe("Yakama Nation")
def yakama(k):
    navy = "#1f3f86"
    k.face = k.lin([(0, "#3a6aa8"), (.07, "#7fb0dc"), (.2, "#e6eff4"), (.78, "#e6eff4"), (.92, "#8fbce0"), (1, "#4a7ab4")])
    sticker(k, 10, 9, 36, 28, ("MONTH", "TAB"), "#7fb0dc", "#1c3a5a", 7)
    sticker(k, 254, 9, 36, 28, ("YEAR", "TAB"), "#7fb0dc", "#1c3a5a", 7)
    k.over(lab(150, 20, "YAKAMA NATION", 16.6, INK, 150, OLDSERIF, "700"), lab(150, 143, "TREATY OF 1855", 16.6, INK, 138, OLDSERIF, "700"))
    k.over(lab(43, 114, "YN", 98, navy, 68, OLDSERIF, "700"), dies.fit("0438", 104, 258, 44, 72, 8, "#121417", .8))
    k.over(g(arrowhead(), 24, 119, .28), g(arrowhead(), 253, 119, .28))
    holes(k, ((58, 8), (242, 8), (58, 142), (242, 142)), "#f4f6f8", 3.4)


@tribe("Yakama Nation Arrowhead")
def yakama_arrowhead(k):
    yakama_ground(k)
    sticker(k, 12, 4, 32, 21, ("MONTH", "STICKER"), INK, WHITE, 6)
    sticker(k, 257, 6, 32, 21, ("YEAR", "STICKER"), INK, WHITE, 6)
    k.over(lab(152, 20, "YAKAMA   NATION", 19, INK, 166, OLDSERIF, "500"), lab(152, 146, "TREATY  OF  1855", 17, "#16244a", 150, OLDSERIF, "500"))
    k.add(g(arrowhead(), 6, 37, .98))
    k.over(dies.fit("682", 140, 244, 43, 73, 9.4, "#121417", .8))
    holes(k, ((60, 9), (245, 11), (61, 142), (245, 142)), "#6a5a5a", 3.2)


@tribe("Spokane Tribe")
def spokane(k):
    green, pale = "#94c02c", "#eceede"
    k.face = k.lin([(0, "#a0ca34"), (1, "#86b424")])
    o = "".join(g(path("M-4 0C-6 -18 -4 -34 0 -42C4 -34 6 -18 4 0Z", pale, stroke=INK, sw=1) + path("M-4.4 -22C-4 -32 -2 -38 0 -42C2 -38 4 -32 4.4 -22L0 -18Z", INK), round(150 + 20 * math.cos(math.radians(a)), 1), round(64 + 18 * math.sin(math.radians(a)), 1), rotate=a + 90) for a in range(-95, 40, 13))
    o += path("M134 44C124 48 120 58 120 66L112 78L118 81L117 88L121 91L120 98C126 102 134 100 138 98L142 122L160 128L178 126L186 112C184 100 180 92 180 78C182 58 168 40 150 40Z", pale, stroke=INK, sw=1.4)
    o += path("M122 58C132 46 156 44 170 58L166 64C154 54 138 56 124 66Z", pale, stroke=INK, sw=1.2) + "".join(path(f"M{128 + i * 8} {60 - (2 - abs(i - 2)) * 3}l4 -5l3 6Z", INK) for i in range(5)) + path("M122 70C126 68 130 69 132 72M116 88H124M120 80L124 84", "none", stroke=INK, sw=1.6)
    o += circle(156, 80, 13, green, stroke=INK, sw=1.4) + path("M148 84C150 76 158 74 164 78M150 88C156 82 162 84 166 86", "none", stroke=INK, sw=1.6)
    o += "".join(g(feather(pale, INK, INK, 7, 24), x, y, rotate=r) for x, y, r in ((144, 98, 8), (156, 102, 0), (168, 100, -8), (180, 96, -16)))
    k.add(o)
    k.over(dies.fit("S2TD415", 12, 290, 52, 74, 6.4, "#22261a", .74))
    k.over(rect(211, 22, 68, 24, "none", stroke="#3a4a1c", sw=.9), line(245, 22, 245, 46, "#3a4a1c", .9), "".join(lab(x, 31 + i * 8, t, 6, "#2a3414", w) for x, a, w0 in ((228, "MONTH", 21), (262, "YEAR", 16)) for i, (t, w) in enumerate(((a, w0), ("TAB", 12)))))
    k.over(lab(139, 145, "SPOKANE TRIBE FOREVER", 11, "#22261a", 126, HUMAN, "500"))
    k.add(rect(2, 3, 296, 146, "none", 5, stroke="#3a4a1c", sw=1))
    holes(k, ((60, 11), (247, 11), (60, 139), (247, 137)), "#3a4a1c", 3.4)
