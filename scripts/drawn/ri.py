"""Rhode Island's charity plates, drawn against the DMV's gallery of charity
plates in production (dmv.ri.gov, Dec 2026); references are in
reference-images/rhode-island/. The state's own specialty and military plates are
in ri_state.py. Numbers are tall, thin navy dies in two groups; most sheets carry
"Ocean State" in script and a white sticker space with a dash."""

import math

import dies
import insignia as ins
import md_groups
from kit import CONDENSED, OLDSERIF, SANS, circle, drawn, ellipse, g, line, path, rect, star
from lettering import lab
from newengland import INK, WHITE, baseball, blob, hockey, pen, put

RI = "Rhode Island"
NAVY, BLUE = "#20265e", "#0f3f78"
SCOTCH = "'Scotch Roman',Georgia,'Times New Roman',serif"
CURSIVE = "'Lucida Calligraphy','Apple Chancery','Snell Roundhand',cursive"
SLABF = "Rockwell,'Bodoni 72',Georgia,serif"


def ri(design):
    return drawn(RI, design)


def number(k, x0, x3, fill=NAVY, y=41, h=69, s=7.4, gap=.12, lift=True):
    """Two digits, a gap, three digits, from x0 to x3."""
    n = k.number(5)
    n = ("4" if n[0] == "0" else n[0]) + n[1:]
    p = (x3 - x0) / (4 + .72 + gap * 5)
    for dx, c in (((-.9, WHITE), (0, fill)) if lift else ((0, fill),)):
        o = dies.run(n[:2], x0, y, round(p * .72, 2), h, s, round(p, 2), c) + dies.run(n[2:], round(x0 + p * (2 + gap * 5), 2), y, round(p * .72, 2), h, s, round(p, 2), c)
        k.over(g(o, dx, dx, opacity=.7) if dx else o)


def name(k, fill=NAVY, x=150, y=28, w=128, size=24, family=SCOTCH, weight="400", body="Rhode Island", **kw):
    k.over(lab(x, y, body, size, fill, w, family, weight, **kw))


def ocean(k, x=149, y=140, w=154, size=26, fill=NAVY):
    k.over(lab(x, y, "Ocean State", size, fill, w, CURSIVE, "700", style="italic"))


def dash(k, x=266, y=127, fill=NAVY, box=None, w=13):
    if box:
        k.over(rect(x - 21, y - 12, 42, 24, box, stroke="#d0d0cc", sw=.6))
    k.over(rect(x - w / 2, y - 1.6, w, 3.2, fill))


def holes(k, c="#6a4a2c", at=((66, 14), (240, 14), (62, 132), (240, 132))):
    k.over("".join(circle(x, y, 3.2, c, stroke="#e8e8e4", sw=.8) for x, y in at))


def anchor(x, y, s=1, c=BLUE):
    """A fouled-free anchor, 20 wide and 24 tall, centred."""
    return g(circle(0, -10, 2.4, "none", stroke=c, sw=1.6) + path("M0 -7.6V11M-5 -5H5", "none", stroke=c, sw=2.4) + path("M-10 3C-9 9 -5 12 0 12C5 12 9 9 10 3L7 5M-10 3L-7 5", "none", stroke=c, sw=2.4, join="round"), x, y, s)


def fish(c, s=1, line_c="#7fc4e0"):
    """A plain sea fish, facing left; 44 wide."""
    return g(path("M0 10C8 0 22 -2 32 6L42 0L40 10L43 19L32 14C22 22 8 20 0 10Z", c) + path("M8 2C12 -4 22 -5 28 2ZM14 17L20 23L24 17Z", c) + circle(6, 8.6, 1.3, line_c) + path("M12 4Q15 10 12 16M18 5Q21 10 18 16M24 6Q26 10 24 14", "none", stroke=line_c, sw=.7), 0, 0, s)


@ri("Atlantic Shark Institute")
def shark(k):
    k.face = k.lin([(0, "#8cc0e4"), (.4, "#a4cdE8".lower()), (1, "#6fb0da")])
    k.add("".join(path(f"M{(i * 47) % 280} {4 + (i * 29) % 34}q8 -4 16 0q8 4 18 -1", "none", stroke="#d4e9f6", sw=1.4, opacity=.8) for i in range(24)))
    s = path("M12 40L40 60C70 42 100 34 130 34L150 14C156 26 158 34 162 40C200 42 244 56 276 74C270 84 262 86 250 88C240 92 226 96 214 98L220 104C196 112 176 112 158 110L166 140C146 134 134 124 124 110C96 100 70 86 44 74L16 96C20 82 26 74 30 66C22 58 16 50 12 40Z", "#6d8fae") + path("M44 74C90 82 150 86 214 90C240 90 262 86 276 74C270 84 262 86 250 88C240 92 226 96 214 98L220 104C196 112 176 112 158 110C120 104 80 92 44 74Z", "#e6eef4") + path("M216 98C228 98 240 94 250 88C244 102 236 108 222 106Z", "#c0566a") + "".join(path(f"M{218 + i * 5} {98 - i * 1.6}l2 5l2 -5Z", WHITE) for i in range(6)) + circle(246, 72, 2.6, "#1c2c44")
    s += path("M184 62Q178 76 186 90M192 62Q186 76 194 90M200 63Q194 76 202 89M208 64Q203 76 210 88", "none", stroke="#4f7090", sw=1.4) + path("M130 34C160 36 210 46 262 68", "none", stroke="#c4d8e6", sw=2, opacity=.7)
    k.add(g(s, 0, 0, 1, opacity=.62))
    c = "#2f4d9c"
    tiny = path("M0 5C8 1 18 0 26 3L30 -3L32 4C36 4 40 3 44 -3L45 9C41 7 37 7 33 8L26 9L22 13L21 9C14 10 6 9 0 5Z", c)
    k.add(g(tiny, 52, 16, -1, 1), g(tiny, 247, 16))
    name(k, c, 150, 26, 128, 24)
    k.over(lab(150, 36, "Atlantic Shark Institute", 9, c, 126, SCOTCH, "700"))
    number(k, 40, 259, BLUE, y=42, h=68, lift=False)
    ocean(k, 150, 137, 155, fill="#2f3f94")
    dash(k, 266, 128)


@ri("Beavertail Lighthouse")
def beavertail(k):
    k.face = k.lin([(0, "#8fa0b8"), (.3, "#b4bccc"), (.55, "#e6ddd4"), (1, "#eeeae2")])
    k.add("".join(ellipse(x, y, rx, ry, c, opacity=.35) for x, y, rx, ry, c in ((90, 30, 60, 16, "#6f84a4"), (220, 40, 70, 18, "#7c8cac"), (160, 66, 60, 10, "#f2e4d8"), (270, 74, 40, 8, "#f2e4d8"))))
    k.add(path("M70 92C110 90 180 92 230 94V122H60Z", "#f2ede2"), path("M60 90L78 74H128L142 92Z", "#c4604a"), path("M150 90L160 80H212L222 92Z", "#cf7a60", opacity=.8), rect(156, 74, 5, 8, "#a8503c"), rect(190, 74, 5, 8, "#a8503c"), "".join(rect(x, 98, 4, 6, "#7c7a7c") for x in (84, 100, 116, 166, 184, 202)))
    k.add(rect(16, 46, 30, 66, "#b07a48"), path("M36 46H46V112H36Z", "#8a5a34", opacity=.7), "".join(path(f"M16 {50 + i * 5}H46", "none", stroke="#8a5c36", sw=.5) for i in range(12)), rect(32, 64, 6, 11, "#5a7fae", stroke="#5a3a20", sw=.8), rect(12, 43, 38, 4, INK), path("M12 43V34H50V43M18 34V43M25 34V43M31 34V43M37 34V43M44 34V43", "none", stroke=INK, sw=1), rect(22, 24, 18, 19, "#dcd4c0", stroke=INK, sw=1.6), path("M28 24V43M34 24V43", "none", stroke=INK, sw=1), path("M19 25C22 16 28 13 31 12C34 13 40 16 43 25Z", INK), line(31, 12, 31, 5, INK, 1.4))
    k.add(rect(3, 116, 62, 20, "#ecdcd0"), path("M0 118L18 103H56L72 118Z", "#c04a38"), "".join(ellipse(6 + i * 8, 138 + i % 2 * 3, 7, 6, "#7a7c54") for i in range(9)))
    name(k, "#23233a", 153, 32, 156, 29)
    number(k, 71, 264)
    k.over(lab(152, 137, "Beavertail Lighthouse", 15.6, INK, 152, OLDSERIF, "700"))
    dash(k, 267, 126, INK)
    holes(k, "#8a6434")


@ri("Boston Bruins Foundation")
def bruins(k):
    k.face = "#eeedea"
    gd = "#c8963c"
    for x0, x1 in ((4, 64), (228, 296)):
        k.add(rect(x0, 10, x1 - x0, 3, INK), rect(x0, 14.4, x1 - x0, 6, gd), rect(x0, 22, x1 - x0, 2.4, INK), rect(x0, 25.6, x1 - x0, 2.6, gd))
    k.add(circle(151, 76, 60, "none", stroke="#c9cac9", sw=7), g(hockey("#c2c3c2", "#d8cfb8", "#b4b5b4"), 151, 80, 1.7))
    name(k, INK, 148, 28, 152, 21, SLABF, "900", "RHODE ISLAND")
    number(k, 47, 246, "#232323")
    k.over(circle(107, 126, 14, "#f0efec", stroke=INK, sw=2), g(hockey(), 107, 127, .36), lab(165, 121.6, "BOSTON BRUINS", 7, "#8a8a88", 82, SANS, "700"), lab(165, 135, "FOUNDATION", 13, INK, 82, SLABF, "900"))
    dash(k, 267, 127, INK, "#f2f1ee")
    holes(k)


@ri("Bristol Fourth of July")
def bristol(k):
    k.face = "#eeeeec"
    for x, y, r, n in ((48, 56, 32, 30), (104, 46, 28, 28), (140, 72, 46, 36), (216, 52, 42, 36), (262, 66, 34, 30), (190, 92, 24, 24), (76, 96, 30, 26)):
        k.add("".join(line(round(x + r * .05 * math.cos(a), 1), round(y + r * .05 * math.sin(a), 1), round(x + r * (.75 + .25 * (i % 3) / 2) * math.cos(a), 1), round(y + r * (.75 + .25 * (i % 3) / 2) * math.sin(a), 1), "#a9ab9e", .8) for i, a in enumerate(2 * math.pi * j / n for j in range(n))))
    k.add(path("M0 0H300V26C250 14 200 28 150 28C100 28 60 20 0 22Z", "#1d1d22"), "".join(star(x, y, 5.6, "#24365c", rot=-80) for x, y in ((14, 12), (36, 14), (58, 15), (78, 13), (228, 14), (246, 12), (266, 11), (286, 14))))
    r = "#a3322c"
    k.add("".join(path(f"M0 {110 + i * 11}C60 {100 + i * 12} 100 {118 + i * 9} 160 {116 + i * 10}C220 {114 + i * 10} 260 {108 + i * 11} 300 {106 + i * 11}V{112 + i * 11}C260 {114 + i * 11} 220 {120 + i * 10} 160 {122 + i * 10}C100 {124 + i * 9} 60 {106 + i * 12} 0 {116 + i * 11}Z", r) for i in range(4)))
    k.add(path("M8 118L28 112L46 126L58 120L62 128L48 138L24 134L10 128Z", "#2a2426", stroke="#d8d0c4", sw=1), path("M12 120L26 116L38 126L26 130Z", r), circle(48, 129, 5, "#d8d0c4", stroke=INK, sw=1))
    name(k, "#eceae4", 153, 24, 120, 20)
    number(k, 46, 254)
    k.over(path("M64 108H240L236 114L240 121H64L68 114Z", "#f0ece2", stroke=INK, sw=1), lab(152, 118, "HOME OF AMERICA'S OLDEST FOURTH OF JULY CELEBRATION", 9, "#8a2a24", 166, CONDENSED, "700"))
    dash(k, 265, 121, INK, w=11)


def flounder(c, d):
    return path("M0 24C14 4 44 -4 70 8L84 18L98 10L94 24L98 38L84 30L70 40C44 52 14 44 0 24Z", c) + path("M12 14C30 -4 54 -6 72 6M12 34C30 52 54 54 72 42", "none", stroke=c, sw=4) + circle(10, 21, 2, d) + circle(15, 17, 1.6, d) + path("M0 26L8 28M20 12Q26 24 20 36M20 24H84", "none", stroke=d, sw=.9) + "".join(circle(30 + (i * 17) % 44, 12 + (i * 11) % 26, 1.2, d) for i in range(10))


@ri("Commercial Fisheries Research Foundation")
def fisheries(k):
    k.face = k.lin([(0, "#8fd0f4"), (.35, "#7fdcd4"), (.6, "#9cecb8"), (1, "#7fd4ec")], 0, .3, 1, .6)
    k.add(rect(0, 0, 90, 150, k.lin([(0, "#7fb4f0", .9), (1, "#7fb4f0", 0)], 0, 0, 1, 0)), rect(210, 90, 90, 60, k.lin([(0, "#7fc4f0", 0), (1, "#6fb4ee", .9)], 0, 0, 1, 1)))
    w, d = WHITE, "#6fc4d8"
    k.add(g(fish(w, 1, d), 8, 46, 1.1, rotate=-8), g(fish(w, 1, d), 238, 24, 1.3, rotate=-6), g(flounder(w, d), 51, 48, .98))
    k.add(g(path("M96 16C80 4 60 6 44 10L40 6L34 12L36 24L42 28L46 24C62 26 80 28 96 16ZM88 14L108 2L104 16L108 30L88 20Z", w) + "".join(path(f"M38 {12 + i * 3}C{28 - i} {8 + i * 4} {18 + i * 2} {10 + i * 5} {4 + i * 3} {2 + i * 7}", "none", stroke=w, sw=2.2, cap="round") for i in range(6)) + circle(41, 16, 1.5, d) + path("M56 14Q72 18 88 16", "none", stroke=d, sw=.8), 146, 38, .94))
    k.add(g(path("M2 18C2 4 14 -2 22 -2C34 -2 44 6 44 18C44 30 32 34 22 34S2 30 2 18Z", w) + "".join(path(f"M{4 + i * 1.5} {20 - i * 2.6}Q22 {36 - i * 6} {42 - i * 1.5} {20 - i * 2.6}", "none", stroke=d, sw=.9) for i in range(6)), 112, 82, .98))
    k.add(put(md_groups.crab(c=w) if "c" in md_groups.crab.__code__.co_varnames[:md_groups.crab.__code__.co_argcount] else g(md_groups.crab(), 0, 0), (-35, -37, 71, 67), 202, 92, w=62))
    k.add(g(path("M36 4C22 -4 6 2 4 14C2 24 10 30 18 32L4 58L30 40C40 34 46 16 36 4Z", w) + path("M34 8C24 2 12 6 10 14C10 22 20 24 26 18M14 30C22 34 32 30 36 22", "none", stroke=d, sw=1.1), 250, 58, .9))
    claw = path("M0 40C-8 26 -10 8 0 0C2 8 6 14 8 18C10 10 14 4 20 4C26 16 22 32 10 42Z", w) + path("M8 18Q10 26 4 32", "none", stroke=d, sw=1)
    k.add(g(claw, 12, 82, .82, rotate=-14), g(claw, 52, 78, -.78, .78, rotate=24), path("M12 112C14 120 18 124 24 126M46 108C44 118 38 122 34 126", "none", stroke=w, sw=6, cap="round"), path("M18 122C24 116 36 116 42 122C46 132 44 144 40 152H20C15 144 14 132 18 122Z", w), path("M17 130Q30 135 43 130M17 138Q30 143 43 138M30 122V130", "none", stroke=d, sw=1), "".join(path(f"M{x} {y}q{dx} 1 {dx * 1.5} 8", "none", stroke=w, sw=2) for x, y, dx in ((16, 134, -7), (16, 141, -6), (44, 134, 7), (44, 141, 6))), path("M26 118C22 108 26 100 24 94M34 118C38 108 34 98 38 90", "none", stroke=w, sw=1))
    k.add(anchor(38, 17, .98))
    name(k, "#1f4f9c", 149, 21, 160, 20, OLDSERIF, "700", "RHODE ISLAND")
    k.over(lab(149, 31, "Commercial Fisheries Research Foundation", 7.4, "#1f4f9c", 144, OLDSERIF, "700"))
    number(k, 46, 254, "#1c3f7c", y=38, h=66, s=7)
    k.over(lab(150, 124, "Supporting fresh, local, and sustainable seafood.", 7.6, "#1f4f8c", 158, OLDSERIF, "700"))
    ocean(k, 150, 140, 96, 17, "#1c4a8c")
    dash(k, 266, 129)


@ri("Conservation Through Education")
def osprey(k):
    k.face = k.lin([(0, "#6f9cd0"), (.5, "#a4bfdc"), (1, "#c8d4e0")])
    k.add(path("M60 150V128C90 120 110 138 134 128C146 120 158 120 166 128C158 126 156 134 164 134C190 134 196 118 210 120C218 122 218 128 214 130C240 134 250 116 266 118C276 120 274 128 268 128C280 132 290 128 300 122V150Z", "#4a90cc"))
    b, dk, w = "#7a6a54", "#3c3228", "#f1efe8"
    k.add(path("M4 150C2 130 10 124 20 118H88L110 142L100 150Z", dk), "".join(pen(((4 + i * 11, 148 - (i * 7) % 8), (24 + i * 10, 124 + (i * 11) % 20)), c, 2.6) for i, c in zip(range(9), (w, "#8a7a64", w, "#a4947c") * 3)), "".join(pen(((10 + i * 12, 122 + (i * 5) % 9), (34 + i * 10, 144 - (i * 9) % 12)), c, 2.2) for i, c in zip(range(7), ("#8a7a64", w, "#5a4c3c") * 3)))
    k.add(blob(((14, 62), (20, 46), (28, 38), (40, 36), (48, 42), (46, 52), (44, 66), (30, 90), (28, 118), (14, 118), (8, 96)), w), blob(((22, 72), (34, 62), (48, 64), (62, 80), (78, 100), (94, 128), (78, 126), (56, 118), (34, 112), (22, 96)), b), path("M58 112L112 150L84 146L52 120Z", dk), path("M26 40C34 34 44 36 50 42L42 45C36 44 30 46 24 48Z", dk), path("M48 40C54 40 56 44 54 50C52 46 48 47 45 46Z", INK), circle(43, 42, 2, "#e8c83c"), circle(43, 42, 1, INK))
    k.add(path("M34 74Q46 80 58 98M30 86Q44 92 60 110", "none", stroke="#5c4e3c", sw=1.2))
    name(k, "#24304c", 154, 29, 152, 29)
    number(k, 87, 274, y=38, h=70)
    k.over(lab(180, 125, "CONSERVATION THROUGH EDUCATION", 10, INK, 134, CONDENSED, "700"))
    dash(k, 272, 128, INK, w=17)
    holes(k, "#8a6434", ((67, 13), (236, 15), (62, 136), (242, 134)))


@ri("Day of Portugal")
def portugal(k):
    k.face = k.lin([(0, "#f8dc1c"), (.18, "#fbe65c"), (.42, WHITE), (1, WHITE)])
    r, gr, y, b = "#d8242c", "#1f7a3a", "#ecc81c", "#1f3f9c"
    k.add(path("M44 25C24 26 13 38 14 54C16 72 40 74 48 100C52 74 74 70 74 52C74 36 62 25 44 25Z", WHITE, stroke="#d4d4d4", sw=3), circle(44, 51, 25, "none", stroke=y, sw=3.4), path("M22 44H66M22 58H66M44 26V74M28 32Q44 50 28 70M60 32Q44 50 60 70", "none", stroke=y, sw=2))
    k.add(path("M14 52C16 72 36 74 47 100C46 78 34 74 26 64C20 58 18 54 14 52Z", gr), path("M72 40C80 66 52 72 48 100C46 80 50 74 58 64C66 56 72 50 72 40Z", r), path("M30 36H58V54C58 64 50 68 44 70C38 68 30 64 30 54Z", r, stroke=WHITE, sw=1), path("M35 41H53V53C53 60 48 63 44 64C40 63 35 60 35 53Z", WHITE), "".join(rect(x, yy, 3.6, 4.4, b, rx=1) for x, yy in ((42.2, 43), (42.2, 50), (42.2, 57), (36.6, 50), (47.8, 50))), "".join(rect(x, yy, 2.6, 3, y) for x, yy in ((31, 38), (43, 37), (55, 38), (31, 48), (55, 48), (35, 60), (51, 60))))
    k.add(lab(44, 111, "Day of Portugal", 10.4, "#2a4a9c", 68, OLDSERIF, "400"), lab(44, 122, "- Dia de Portugal -", 9, "#d8343c", 69, OLDSERIF, "700", style="italic"))
    name(k, "#1f3f9c", 150, 27, 143, 22, OLDSERIF)
    number(k, 80, 284, BLUE, lift=False)
    ocean(k, 156, 139, 155, fill="#1f3f9c")
    dash(k, 266, 127, "#1f3f9c")


@ri("Gaspee Days")
def gaspee(k):
    k.face = k.lin([(0, "#a8b4b8"), (.25, "#d8c4a4"), (.45, "#e8c08c"), (.55, "#8fa0a4"), (1, "#7c9098")])
    k.add("".join(ellipse(x, y, rx, ry, c, opacity=.5) for x, y, rx, ry, c in ((60, 26, 50, 7, "#7a8a94"), (230, 34, 60, 8, "#8494a0"), (150, 20, 60, 6, "#e8d4b4"), (260, 58, 40, 6, "#e8a45c"), (40, 60, 34, 5, "#f0c890"))), path("M200 74C230 66 260 70 300 64V84H200ZM0 78C30 72 60 76 80 82H0Z", "#5a5c54"), rect(0, 82, 300, 68, k.lin([(0, "#8f9c9c"), (1, "#6c8490")])), "".join(path(f"M{(i * 53) % 270} {90 + (i * 17) % 50}q10 -3 22 0", "none", stroke="#c4ccca", sw=1.2, opacity=.7) for i in range(26)))
    dk = "#3a2418"
    k.add(ellipse(160, 88, 56, 34, "#f0a02c", opacity=.45), ellipse(166, 92, 36, 26, "#f8d04c", opacity=.6), path("M58 92C90 104 150 108 216 92L206 112C160 120 100 118 74 108Z", dk), path("M116 96V14M160 98V18M60 90L30 78M116 20L60 92M160 22L212 92", "none", stroke=dk, sw=2.2))
    k.add("".join(path(d, c, stroke="#5a3020", sw=.8, opacity=.94) for d, c in (("M112 34L62 90L110 92Z", "#a86444"), ("M120 26C136 40 146 60 152 90L120 92Z", "#c07c50"), ("M164 28C180 46 196 66 206 88L164 92Z", "#b06a48"), ("M96 34L62 60L92 58Z", "#8a5040"))))
    k.add("".join(path(f"M{x} {y}C{x - 8} {y - 12} {x + 2} {y - 18} {x} {y - 30}C{x + 12} {y - 20} {x + 12} {y - 10} {x + 6} {y}Z", c) for x, y, c in ((98, 98, "#e8582c"), (120, 100, "#f08a2c"), (140, 102, "#f4c43c"), (158, 100, "#f8dc6c"), (176, 98, "#f08a2c"), (194, 96, "#e8582c"), (150, 84, "#f4a83c"), (110, 84, "#f0a03c"))), path("M170 60C186 40 204 36 220 20C216 40 204 52 190 62Z", "#5a4a44", opacity=.4))
    k.over("".join(star(x, 16, 4.6, "#d8683c") for x in (22, 36, 50, 256, 270, 284)), lab(153, 23, "RHODE ISLAND", 18, INK, 148, "Copperplate,'Copperplate Gothic Bold',Georgia,serif", "700"))
    number(k, 41, 259, y=38, h=69)
    k.over(lab(154, 136, "GASPEE DAYS ★ 1772", 16, INK, 162, "Copperplate,'Copperplate Gothic Bold',Georgia,serif", "700"))
    dash(k, 268, 127, INK, "#a8b4b8", 11)
    holes(k, "#5a3a24", ((64, 12), (240, 13), (62, 136), (242, 134)))


@ri("Gloria Gemma Ribbon of Hope")
def gloria(k):
    p = "#d45aa4"
    k.face = k.lin([(0, WHITE), (.3, WHITE), (.7, "#f6cce2"), (1, "#ec9cc8")], 0, 0, 1, 0)
    k.add(rect(0, 0, 21, 150, p))
    k.add(path("M50 90C80 108 120 104 146 86C166 72 194 54 194 40C194 24 176 20 164 24C142 30 130 44 134 62C138 84 170 108 210 116C240 122 262 114 272 104C268 126 236 132 206 124C160 112 124 84 126 56C128 30 152 14 176 18C200 22 206 42 192 60C174 84 136 110 98 112C74 112 58 104 50 90Z", p, opacity=.85), path("M134 62C138 84 170 108 210 116C240 122 262 114 272 104C268 126 236 132 206 124C172 116 146 100 134 80Z", "#f6d4e6", opacity=.7), path("M164 24C142 30 130 44 134 62L142 66C140 48 150 36 168 30Z", "#f0a4cc"))
    k.over(g(lab(0, 0, "HOPE", 18, WHITE, 74, "'DIN Alternate','Avenir Next',SANS".replace("SANS", "sans-serif"), "700"), 17, 73, 1, rotate=-90), g(lab(0, 0, "GLORIAGEMMA.ORG", 11, "#c04a94", 106, SANS, "400"), 276, 64, 1, rotate=90))
    name(k, "#1f2a6c", 150, 24, 130, 22, "'DIN Alternate','Avenir Next','Helvetica Neue',sans-serif", "700")
    number(k, 41, 258, BLUE, lift=False)
    ocean(k, 149, 138, 154, fill="#1f2a6c")
    dash(k, 266, 127)


@ri("New England Patriots")
def patriots(k):
    k.face = WHITE
    g_ = "#d3d5d8"
    k.add(star(222, 70, 52, g_), "".join(path(f"M{70 + i * 14} {44 + i * 13}L{182 - i * 2} {50 + i * 11}V{57 + i * 11}Z", g_) for i in range(4)))
    b, r = "#1c2f5e", "#d3202f"
    k.add(lab(30, 66, "6", 33, r, 21, "'Arial Black',Arial,sans-serif", "900", style="italic"), lab(52, 66, "X", 33, b, 25, "'Arial Black',Arial,sans-serif", "900", style="italic"), lab(41, 76.6, "CHAMPIONS", 9.6, b, 52, "'Arial Black',Arial,sans-serif", "900", style="italic"), "".join(star(26 + i * 6, 86, 2.2, r) for i in range(6)), lab(41, 96.6, "PATRIOTS", 4, r, 22, SANS, "700"), lab(41, 105.6, "FOUNDATION", 9.6, b, 43, "Impact,'Arial Narrow',sans-serif", "400"))
    name(k, BLUE, 156, 27, 130, 22, "Rockwell,Georgia,serif", "700")
    number(k, 73, 291, BLUE, y=38, h=68, lift=False)
    ocean(k, 150, 136, 154, fill=BLUE)
    dash(k, 268, 127, BLUE)


@ri("Newport Festivals Foundation")
def newport(k):
    k.face = "#f2eee3"
    b = "#24245e"
    for x, words, pic in ((22, "NEWPORT FOLK", path("M-3 6C-7 4 -6 -1 -2 -1L5 -8L7 -6L1 1C1 5 0 7 -3 6Z", b)), (278, "NEWPORT JAZZ", path("M-5 6C-1 9 4 6 4 1L5 -7L7 -7L6 2C5 9 -3 11 -7 7ZM-6 -5H-2V0H-6ZM1 -6H3V-1H1Z", b))):
        k.add(g(circle(0, 0, 7.6, "none", stroke=b, sw=1.2) + g(pic, 0, 0, .74) + ins.arc_text(words, 9.6, 0, 4.4, b, family=SANS, weight="900", span=190) + ins.arc_text("FESTIVAL", 9.6, 180, 4.4, b, family=SANS, weight="900", span=110, inside=True), x, 23, .98))
    name(k, b, 151, 23.6, 135, 19, "'Avenir Next',Avenir,'Gill Sans',sans-serif", "700", "RHODE ISLAND")
    k.over(lab(150, 33.6, "NEWPORT FESTIVALS FOUNDATION", 9.4, b, 150, "'Avenir Next',Avenir,'Gill Sans',sans-serif", "400"))
    number(k, 42, 258, b, y=43, h=66, lift=False)
    k.over(lab(149, 139, "MUSIC + HOPE + COMMUNITY", 12.6, b, 150, CONDENSED, "700"))
    dash(k, 266, 128, b)


@ri("Plum Beach Lighthouse")
def plum(k):
    k.face = k.lin([(0, "#8fb0d0"), (.35, "#b4bccc"), (.62, "#e0b4a4"), (.8, "#d89888"), (1, "#d89888")])
    k.add(rect(0, 118, 300, 32, "#16203c"), path("M120 124H300M160 131H280", "none", stroke="#2f4a74", sw=1.2), path("M4 116C20 108 60 106 88 112C108 116 124 118 136 122H4Z", "#23262c"))
    k.add(path("M16 98H78L74 116H20Z", INK), rect(12, 84, 70, 15, "#e4e2de"), path("M12 84H82M12 90H82M12 98H82" + "".join(f"M{x} 78V98" for x in range(12, 84, 7)), "none", stroke=INK, sw=1.1), path("M22 76H72L78 84H16Z", INK), rect(27, 70, 40, 7, "#eeece6", stroke=INK, sw=.8), rect(29, 54, 36, 18, "#a83a30", stroke=INK, sw=.8), "".join(rect(x, 57, 4, 7, "#e8dcc8") for x in (34, 45, 56)), path("M24 52H70M24 45H70" + "".join(f"M{x} 44V53" for x in range(24, 72, 6)), "none", stroke=INK, sw=1.1), rect(36, 34, 22, 19, "#d8d4c8", stroke=INK, sw=1.4), path("M43 34V53M51 34V53", "none", stroke=INK, sw=1), path("M32 35C36 28 42 26 47 25C52 26 58 28 62 35Z", INK), path("M47 25V18", "none", stroke=INK, sw=1.6), circle(47, 22, 1.8, INK))
    k.add(path("M168 118H202L198 122H172Z", "#c84a34"), path("M184 118V112M192 118V113", "none", stroke=INK, sw=2.4), circle(184, 110.6, 1.6, INK), circle(192, 111.6, 1.6, INK), "".join(path(f"M{x} {y}q3 -4 5 0q3 -4 5 0", "none", stroke=INK, sw=1) for x, y in ((16, 66), (72, 58), (68, 44))))
    name(k, "#20283c", 153, 29, 154, 29)
    number(k, 87, 274, y=38, h=69)
    k.over(lab(152, 138, "PLUM BEACH LIGHTHOUSE", 14.4, "#eceae4", 156, OLDSERIF, "400"))
    dash(k, 267, 127, "#e4e4e0")
    holes(k, "#8a5a34", ((66, 14), (236, 15)))


@ri("Pomham Rocks Lighthouse")
def pomham(k):
    k.face = k.lin([(0, "#74d0d4"), (.22, "#a4dcb0"), (.4, "#f4dc5c"), (.6, "#f49a2c"), (.74, "#e8702c"), (1, "#5c9c98")])
    k.add(rect(0, 104, 120, 46, k.lin([(0, "#8fb8a8"), (1, "#4f9c9c")])), path("M76 112C100 104 130 100 160 88C190 74 230 66 300 64V150H70Z", "#7c8a44"), path("M90 118C130 110 160 98 190 92C180 108 140 124 110 134ZM200 90C230 80 260 84 296 78V100C260 104 230 110 200 112Z", "#a4a45c", opacity=.8), "".join(blob(((x, y), (x + 9, y - 5), (x + 18, y - 1), (x + 15, y + 6), (x + 3, y + 6)), c) for x, y, c in ((130, 122, "#b48a5c"), (156, 112, "#a87a54"), (182, 118, "#c49a6c"), (206, 122, "#a87a54"), (150, 132, "#8a6a4c"), (230, 116, "#b48a5c"))))
    k.add(path("M76 110V126H108V110L92 100Z", "#8a7a68", stroke="#4a3a2c", sw=.8), path("M74 111L92 98L110 111Z", "#5a4a3c"), path("M24 134H54L48 138H30Z", "#e8e4d8"))
    w, r = "#f2ecd8", "#a8483c"
    k.add(rect(232, 56, 64, 25, w, stroke="#5a4a3c", sw=.8), path("M230 57L238 40H292L298 57Z", r, stroke="#5a2c20", sw=.8), "".join(rect(x, 62, 6, 11, "#4a5a5c") for x in (240, 252, 266, 280)), "".join(rect(x, 45, 6, 8, w, stroke="#4a5a5c", sw=.8) for x in (242, 280)), path("M256 57V26H276V57Z", w, stroke="#5a4a3c", sw=.8), rect(262, 32, 7, 10, "#4a5a5c"), rect(252, 22, 28, 4, "#3a4a44"), rect(258, 11, 16, 11, "#d8302c", stroke=INK, sw=1), path("M255 12C259 5 263 3 266 2C269 3 273 5 277 12Z", "#3a5a50"))
    k.add(anchor(31, 17, 1.1, INK))
    k.over(lab(153, 18, "RHODE ISLAND", 18.6, INK, 148, "Copperplate,'Copperplate Gothic Bold',Georgia,serif", "700"), lab(153, 27.6, "POMHAM ROCKS LIGHTHOUSE", 9.4, "#c4242c", 144, SLABF, "900"))
    number(k, 16, 230, BLUE, y=37, h=69, lift=False)
    k.over(lab(152, 146, "OCEAN STATE", 14, INK, 150, "Copperplate,'Copperplate Gothic Bold',Georgia,serif", "700"))
    dash(k, 271, 132, BLUE, WHITE)


def hood(c, face=None):
    """A hooded head in profile, facing right; its box is (0, 0, 60, 60)."""
    return path("M8 30C10 12 26 2 40 4C48 6 52 14 52 22L48 20L52 30L46 34C46 40 42 44 36 44L60 58C40 56 20 56 0 60C6 50 8 42 8 30Z", c) + path("M22 26C26 16 36 14 42 18L40 24L44 31L39 33C38 38 34 40 28 38C22 36 20 32 22 26Z", face or "#eeeeec") + path("M34 23L40 22", "none", stroke=c, sw=1.8)


@ri("Providence College")
def providence(k):
    k.face = "#ececeb"
    k.add(g(hood("#c4c5c6", "#e0e0e0"), 38, 6, 3.1, 2.1), g(hood("#2c2c2e"), 22, 8, .56, .38))
    k.add(g(path("M-3 -2H3L1 12H-1ZM-5 -4H5L4 -1H-4Z", "#2c2c2e") + path("M0 -14C-5 -9 -4 -6 0 -5C4 -6 5 -9 1 -11Z", "#2c2c2e"), 252, 20))
    name(k, "#4a4a4c", 151, 29, 146, 27)
    number(k, 52, 246, "#222224", y=36, h=71)
    k.over(lab(150, 137, "PROVIDENCE COLLEGE", 16.6, INK, 162, SLABF, "900"))
    dash(k, 267, 128, INK, "#efefee")
    holes(k)


@ri("Rhode Island Community Food Bank")
def food(k):
    k.face = "#f0f1ee"
    y, d = "#d8973c", INK
    k.add(path("M20 24C24 18 44 18 48 26L46 34H20Z", "#a4824c", stroke="#5a4424", sw=.8), "".join(circle(24 + i * 4, 24 + i % 2 * 3, 1.6, "#8a6a34") for i in range(6)), path("M9 38L48 32L52 54L14 60Z", "#1f7a44", stroke="#14542c", sw=1), path("M10 38L20 33L28 36L38 31L48 32", "none", stroke=WHITE, sw=2), g(lab(0, 0, "FOOD BANK", 8, WHITE, 32, SLABF, "900"), 32, 54, 1, rotate=-9), g(lab(0, 0, "RHODE ISLAND", 4.6, WHITE, 30, SANS, "700"), 30.6, 45.6, 1, rotate=-9), line(26, 59, 19, 96, "#5a4424", 2.2))
    k.add(path("M24 76C30 72 54 72 60 76L58 82C64 92 66 104 61 113H23C18 104 20 92 26 82Z", "#cdb084", stroke="#5a4424", sw=1.2), path("M26 82Q42 87 58 82", "none", stroke="#5a4424", sw=1.6), "".join(path(f"M{x} 88V111", "none", stroke="#b0905e", sw=.8) for x in (30, 36, 42, 48, 54)), "".join(ellipse(x, yy, 7, 5, y, rotate=a) + circle(x - 2, yy - 1, .8, d) + circle(x + 2, yy + 1, .8, d) for x, yy, a in ((33, 73, -18), (44, 70, 8), (54, 74, 24), (16, 110, 10), (67, 110, -12))))
    name(k, "#2c2c30", 151, 29, 138, 19, SANS, "700", "RHODE ISLAND")
    number(k, 76, 274, y=38, h=69)
    k.over(lab(152, 134, "HELP END HUNGER", 13.6, "#2c2c30", 116, SANS, "700"))
    dash(k, 273, 128, INK, "#f2f3f0")
    holes(k)


@ri("Red Sox Foundation")
def redsox(k):
    k.face = "#53735f"
    k.over(rect(1.6, 1.6, 296.8, 146.8, "none", rx=9, stroke="#e8e8e2", sw=3))
    k.add(g(baseball("#c8282c"), 41, 62, 1.25), lab(41, 102, "RED SOX", 10.6, "#dfe6e0", 57, SANS, "700"), lab(41, 111, "FOUNDATION", 8.6, "#dfe6e0", 59, SANS, "700"))
    name(k, "#eef0ea", 155, 32, 143, 21, "'Rosewood Std',Rockwell,'Bodoni 72',Georgia,serif", "900", "RHODE ISLAND")
    number(k, 77, 278, "#1e2450", y=40, h=69)
    dash(k, 267, 128, "#e4e6e0", w=12)
    holes(k, "#4a3a24", ((69, 15), (238, 18), (63, 134), (242, 134)))


@ri("Rocky Point Foundation")
def rocky(k):
    k.face = k.lin([(0, "#7fa4d8"), (.35, "#a8a8d8"), (.55, "#d8a4b8"), (.72, "#f0a45c"), (.86, "#e8802c"), (.9, "#7a4a5c"), (1, "#3f4a7c")])
    k.add("".join(ellipse(x, y, rx, ry, c, opacity=.45) for x, y, rx, ry, c in ((90, 60, 60, 5, "#e8b4c4"), (220, 74, 70, 5, "#f0b4a4"), (120, 90, 80, 5, "#f4bc6c"), (250, 100, 60, 4, "#f4c45c"), (180, 44, 60, 5, "#8f9cd8"))), path("M190 126C220 118 260 120 300 116V130H190Z", "#5a4a5c"))
    k.add(path("M12 142C12 90 14 40 24 24C28 18 34 20 37 28C44 48 46 100 48 142H37C37 100 36 60 31 34C24 60 24 100 24 142Z", "#e4e8f0", stroke="#a4acc4", sw=1), path("M31 34C27 60 26 100 26 142", "none", stroke="#b4bcd0", sw=1.4), "".join(path(f"M{x} {y}C{x + 5} {y - 6} {x + 9} {y - 5} {x + 11} {y}C{x + 14} {y - 6} {x + 19} {y - 8} {x + 24} {y - 8}C{x + 18} {y - 3} {x + 15} {y + 2} {x + 11} {y + 4}C{x + 8} {y + 1} {x + 4} {y} {x} {y}Z", "#33365c") for x, y in ((248, 32), (266, 26))), path("M186 88q4 -4 7 0q4 -4 7 0", "none", stroke="#33365c", sw=1.2))
    name(k, "#e8ecf4", 152, 30, 120, 20, "'DIN Condensed','Arial Narrow',sans-serif", "700", "RHODE ISLAND", stroke="#33365c", sw=1.8)
    number(k, 52, 249, y=38, h=69)
    k.over(lab(152, 134, "Rocky Point", 24, "#fbe8c4", 108, "Harrington,'Hoefler Text','Apple Chancery',Georgia,serif", "700", stroke="#8a3a2c", sw=1.6), lab(168, 142, "• FOUNDATION", 7.4, "#fbe8c4", 60, SANS, "700"))
    holes(k, "#4a3a3c", ((63, 15), (240, 16), (60, 135), (240, 135)))


@ri("Rose Island Lighthouse")
def rose(k):
    k.face = k.lin([(0, "#7f9cc4"), (.45, "#b8c4d0"), (.68, "#d4d2c8"), (1, "#d4d2c8")])
    k.add(path("M60 80C90 76 110 70 126 34C140 74 184 78 206 34C224 72 262 78 300 80", "none", stroke="#dfe4ea", sw=1.8), path("M126 30V98M206 30V98M60 84H300", "none", stroke="#dfe4ea", sw=2.6), "".join(line(x, 66 + abs(((x - 126) % 80) - 40) * -.0 + 4, x, 84, "#dfe4ea", .6) for x in range(66, 300, 9)))
    k.add(path("M60 112C100 100 130 106 170 104C210 96 250 92 300 98V150H60Z", "#8a8c7c"), path("M180 118C220 104 250 112 300 104V122H180Z", "#5c6454"), path("M172 110L182 102L196 108L200 114H172Z", INK), rect(0, 124, 300, 26, "#1c2c4c"), path("M190 124H300V118C260 122 230 122 190 124Z", "#d8c87c"))
    k.add(rect(12, 78, 40, 18, "#eeece4", stroke=INK, sw=.8), path("M10 79L15 66H50L54 79Z", "#6a4a40", stroke=INK, sw=.8), rect(10, 58, 14, 38, "#eeece4", stroke=INK, sw=.8), rect(9, 55, 16, 3, INK), rect(12.6, 46, 9, 9, "#d8dce0", stroke=INK, sw=1), path("M10.6 47L17 40L23.4 47Z", INK), "".join(rect(x, 83, 4, 7, INK) for x in (14, 29, 38, 46)), "".join(rect(x, 69, 5, 6, "#eeece4", stroke=INK, sw=.6) for x in (29, 40)), rect(34, 60, 3, 7, INK))
    k.add(path("M8 96C40 94 60 96 74 102L70 124H4Z", "#a4a49a"), path("M8 130L48 134L40 141H14Z", "#eeece4", stroke=INK, sw=.8), path("M18 130L20 88C32 102 42 120 46 133Z", "#f2f1ec", stroke=INK, sw=.9), path("M17 129L18 92L8 128Z", "#e2e2dc", stroke=INK, sw=.9))
    k.add(anchor(39, 19, 1.0, "#20283c"))
    name(k, "#20283c", 153, 31, 158, 30)
    number(k, 65, 278, y=39, h=69)
    k.over(lab(152, 138, "ROSE ISLAND LIGHTHOUSE", 11, "#dfe0dc", 130, OLDSERIF, "400"))
    holes(k, "#8a5a34", ((65, 15), (240, 16), (64, 136), (240, 136)))


@ri("Wildlife Rehabilitators Association")
def wildlife(k):
    k.face = k.lin([(0, "#9cc8e4"), (.4, "#c4e0f0"), (.7, "#dcecf2"), (.74, "#6fa4c4"), (.8, "#4f8a44"), (.86, "#1f3f24"), (1, "#1f3f24")])
    t, dt = "#6a4028", "#3f2414"
    k.add(path("M0 0H40C30 20 30 40 30 60C28 90 34 120 40 150H0Z", t), path("M8 10C4 60 12 100 8 150M22 30C18 80 26 110 26 150", "none", stroke=dt, sw=2), path("M300 0H268C274 20 278 40 276 70C274 100 280 130 278 150H300Z", t), path("M290 10C294 60 286 110 292 150", "none", stroke=dt, sw=2))
    k.add("".join(ellipse(x, y, rx, ry, c) for x, y, rx, ry, c in ((52, 6, 26, 11, "#1f5a2c"), (34, 26, 12, 6, "#2f7a3a"), (78, 4, 18, 8, "#2f7a3a"), (238, 5, 28, 11, "#1f5a2c"), (262, 18, 14, 7, "#2f7a3a"), (210, 3, 20, 7, "#2f7a3a"))), path("M66 18C72 12 80 14 82 18L88 20L82 22C78 26 70 26 66 24L58 26Z", "#3a6fc4"))
    k.add(g(blob(((6, 10), (12, 4), (16, 10), (14, 18), (18, 26), (14, 32), (4, 32), (4, 20)), "#b4a490", stroke=dt, sw=.8) + path("M16 30C26 28 28 14 22 6C30 10 34 26 24 34Z", "#cfc4b4", stroke=dt, sw=.8) + circle(9, 10, 1, INK), 9, 3, .92))
    k.add(g(ellipse(12, 14, 12, 11, "#8f8a80") + path("M2 6L4 0L9 4ZM22 6L20 0L15 4Z", "#8f8a80", stroke=dt, sw=.8) + path("M1 13C5 9 10 11 12 13C14 11 19 9 23 13C20 18 15 17 12 15C9 17 4 18 1 13Z", INK) + circle(7, 13, 1.4, WHITE) + circle(17, 13, 1.4, WHITE) + ellipse(12, 19, 4, 3, "#e8e4d8") + circle(12, 18, 1.4, INK), 8, 48, .96))
    f = "#d8541c"
    k.add(g(path("M4 0L10 8H18L24 0L25 14L20 24L26 36L26 58H4L4 36L8 24L3 14Z", f, stroke=dt, sw=.9) + path("M10 18L14 26L18 18L16 40H12Z", WHITE) + circle(9.6, 14, 1.2, INK) + circle(18.4, 14, 1.2, INK) + circle(14, 24, 1.6, INK) + path("M26 56C36 52 36 40 32 34C40 42 40 58 28 60Z", f, stroke=dt, sw=.8) + path("M8 50V58M22 50V58", "none", stroke=dt, sw=2), 8, 89, .92))
    k.add(g(path("M4 4L8 0L14 3L20 0L24 4V22C22 30 6 30 4 22Z", "#d8d0c0", stroke=dt, sw=.9) + circle(10, 10, 3, "#ecd04c", stroke=INK, sw=.8) + circle(18, 10, 3, "#ecd04c", stroke=INK, sw=.8) + path("M13 13L14 16L15 13Z", INK) + path("M8 18H20M8 22H20", "none", stroke="#8a7a64", sw=1), 266, 9, .82))
    dr = "#c88a4c"
    k.add(g(path("M2 26L14 16L16 4L22 12L30 0L30 16C36 26 40 40 40 58H20L22 38C16 36 8 34 4 32Z", dr, stroke=dt, sw=.9) + circle(16, 21, 1.4, INK) + circle(3.4, 28, 1.8, INK) + path("M22 38L24 58", "none", stroke="#f0dcb8", sw=3) + "".join(circle(x, y, 1, "#f0dcb8") for x, y in ((32, 34), (35, 42), (31, 48))), 262, 92, .92))
    name(k, "#e8dc3c", 152, 29, 136, 21, SLABF, "900", stroke="#2a4a20", sw=2)
    number(k, 45, 256, y=39, h=69)
    k.over(lab(152, 128, "SAVE WILDLIFE", 14, "#c4dc3c", 146, SLABF, "900"), lab(154, 138, "RiWildlifeRehab.org", 9.4, "#e8ece4", 86, SANS, "700"))
    dash(k, 266, 124, "#e4e8e0", w=11)
