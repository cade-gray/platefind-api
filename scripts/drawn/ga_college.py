"""Georgia's college and university plates. Schools' marks are never traced: each
plate carries its letters in a plain varsity block or a generic animal,
building or seal, in the school's colours, where the real mark sits."""

import math

import varsity as v
from ga import INK, PX0, bottom, decal, finish, ga, head, number, panel, rect, top
from insignia import arc_text
from kit import BRUSH, CONDENSED, OLDSERIF, SANS, SERIF, circle, ellipse, g, line, path, poly, star
from lettering import lab

HUMAN = "'Gill Sans','Trebuchet MS','Helvetica Neue',Arial,sans-serif"
TRAJAN = "'Trajan Pro',Optima,'Times New Roman',serif"
HEAVY = "'Arial Black','Helvetica Neue',Arial,sans-serif"
MINION = "'Minion Pro','Palatino Linotype',Palatino,Georgia,serif"


def tag(k, body, y, size, fill, w, family=SANS, weight="700", x=150, **kw):
    k.over(lab(x, y, body, size, fill, w, family, weight, **kw))


@ga("University of Georgia")
def uga(k):
    panel(k, k.lin([(0, "#c4c6c8"), (.7, "#eeeff0")]), bottom(k, "#1c1a1b", 113))
    k.add(ellipse(43.4, 75.8, 33.4, 21, "#c8102e"), ellipse(43.4, 75.8, 32.2, 19.8, "#ffffff"), ellipse(43.4, 75.8, 30.8, 18.4, INK),
          v.word("G", 28, 63.4, 31, 24.8, "#f1f1f2", s=6.8, foot=False))
    finish(k, mark="#c9c9c9", x0=77.6)
    tag(k, "University of Georgia", 132, 15.8, "#d8182f", 154, HEAVY, "900", 148.4)


@ga("Georgia Tech")
def gt(k):
    panel(k, "#ffffff", bottom(k, "#b9a56b", 112.6))
    k.add(v.word("GT", 12, 57, 63, 38, "#c3b07a", "#14264a", ew=1.5, lift=(0, 0)))
    finish(k, x0=80)
    tag(k, "Georgia Tech", 130.6, 17.4, INK, 145, HEAVY, "900", 146)


@ga("Auburn University")
def auburn(k):
    panel(k, "#ffffff", top(k, "#f47b3c"), bottom(k, "#0b2a55"))
    k.add(v.word("AU", 11, 53, 63, 46, "#0b2a55", "#ffffff", ew=1, edge2="#f47b3c", ew2=1.6))
    finish(k, mark="#1c1c1c", x0=78)
    tag(k, "AUBURN UNIVERSITY", 133, 14, "#f47b3c", 152, HEAVY, "800", 148)


@ga("University of Florida")
def florida(k):
    blue, orange = "#1c3f94", "#f0592a"
    rules = ""
    for y, x0, x1 in ((29.8, 6, 65), (29.8, 237, 294), (114.6, 6, 294)):
        rules += rect(x0, y, x1 - x0, 3.6, blue) + rect(x0, y + 3.6, x1 - x0, 1.9, orange)
    panel(k, "#ffffff", rules)
    k.add(ellipse(43, 72.6, 31, 18.6, orange, rotate=-8), ellipse(43, 72.6, 31, 18.6, "none", rotate=-8).replace('fill="none"', f'fill="none" stroke="{blue}" stroke-width="1.6"'),
          g(v.gator("#0f7a3c", "#0b2f6a"), 45.4, 72, .58, rotate=-6), arc_text("UNIVERSITY OF FLORIDA", 52, 184, 5.4, "#3a4a7a", span=70, inside=True, cx=44, cy=46, weight="400"))
    finish(k, box="#ffffff", x0=78)
    tag(k, "THE GATOR NATION", 136, 11.6, INK, 143, MINION, "500", 148.4)


@ga("University of Tennessee")
def tennessee(k):
    panel(k)
    k.add(v.word("T", 12, 46.6, 63, 58.6, "#f9a13a", s=15.4))
    finish(k, x0=78)
    tag(k, "THE", 128.6, 5.6, "#e8953a", 12, MINION, "600", 75)
    tag(k, "UNIVERSITY", 128.6, 12.4, "#f0a044", 67, MINION, "500", 116)
    tag(k, "of", 128.6, 11, "#f0a044", 9, MINION, "500", 154.6, style="italic")
    tag(k, "TENNESSEE", 128.6, 12.4, "#f0a044", 70, MINION, "500", 195)


@ga("Alabama A&M University")
def alabama_am(k):
    m = "#8a2432"
    panel(k, k.lin([(0, "#93303a"), (.24, "#f3e4e2"), (.36, "#ffffff"), (.7, "#ffffff"), (.8, "#ecd3d1"), (1, "#93303a")]))
    k.add(v.word("A", 24, 33, 38, 56, m, s=6.6, foot=False), v.word("AM", 14, 60, 58, 30, m, "#ffffff", s=6, ew=1.1),
          path("M18 92 C30 101 56 101 68 92 L68 96 C56 105 30 105 18 96 Z", m), lab(43, 113.6, "ALABAMA A&M", 7.4, m, 58, MINION, "600"),
          lab(43, 121, "UNIVERSITY", 7, m, 41, MINION, "600"))
    finish(k)
    tag(k, "GO BULLDOGS", 133.6, 16.4, INK, 127, SERIF, "700")


def _bell_tower(c, dk, x, y, s=1):
    """A domed campus cupola on turrets, 40 wide and 48 tall at s=1."""
    out = path("M20 0 L20.8 4 C26 6 28 9 28 12 L12 12 C12 9 14 6 19.2 4 Z", c, stroke=dk, sw=.6) + path("M10 12 L30 12 L29 15 L11 15 Z", dk)
    out += path("M12 15 L28 15 L28 34 L25.6 34 L25.6 20 C25 17 22.6 17 22.4 20 L22.4 34 L17.6 34 L17.6 20 C17.4 17 15 17 14.4 20 L14.4 34 L12 34 Z", c, stroke=dk, sw=.6)
    out += path("M8 34 L32 34 L34 38 L34 48 L6 48 L6 38 Z", dk) + "".join(path(f"M{px} 40 L{px + 1.8} 32 L{px + 3.6} 40 L{px + 3.6} 48 L{px} 48 Z", c, stroke=dk, sw=.5) for px in (3, 9, 27.4, 33.4))
    out += path("M17 48 L17 43 C17 40 23 40 23 43 L23 48 Z M12.6 38 L15 38 M25 38 L27.4 38", "#f4e6b4")
    return g(out, x, y, s)


@ga("Alabama State University")
def alabama_state(k):
    gold = "#c9a035"
    bee = path("M150 52 C156 44 166 42 170 48 C176 44 184 46 184 52 L194 56 L184 60 C186 70 180 78 172 78 L166 86 L160 80 C150 78 146 62 150 52 Z", "#ead9a4")
    bee += path("M152 50 C140 34 122 36 118 42 C128 46 140 52 150 60 Z M150 60 C132 58 122 66 122 72 C134 74 146 70 152 66 Z", "#dfe2e6", stroke="#c3c7cc", sw=.8)
    bee += path("M158 48 L164 82 M168 46 L176 76", "none", stroke="#c9ccd0", sw=4)
    panel(k, "#ffffff", bee, top(k, "#cfa63c"), bottom(k, "#111011", 111.6))
    k.add(circle(43.6, 74.4, 31.4, "#ffffff", stroke=gold, sw=1.2), circle(43.6, 74.4, 21.4, "#f1efe8", stroke=gold, sw=1),
          _bell_tower("#c9a035", "#2a2418", 24.4, 50, .97), arc_text("ALABAMA STATE UNIVERSITY", 24, 0, 6.4, INK, span=226, family=SANS, cx=43.6, cy=74.4),
          arc_text("1867", 24, 180, 6.4, INK, span=34, family=SANS, inside=True, cx=43.6, cy=74.4), circle(20.6, 90.6, 1, INK), circle(66.6, 90.6, 1, INK))
    finish(k, mark="#8a8a8a", x0=78)
    tag(k, "ALABAMA STATE UNIVERSITY", 126.6, 10.4, "#d9b040", 150, SERIF, "700", 148.6)


@ga("Albany State University")
def albany_state(k):
    blue = "#0f82c8"
    panel(k, k.lin([(.22, "#ffffff"), (.8, "#f3d77c")]), top(k, blue), bottom(k, blue))
    k.add(g(v.ram("#e6c019", "#e6c019", blue, blue), 41, 71.4, .62), lab(45, 107.4, "GOLDEN RAMS", 10.6, blue, 52, CONDENSED, "900"))
    finish(k, x0=77.6)
    tag(k, "Albany State University", 132.4, 17, "#ffffff", 160, MINION, "400")


@ga("Clemson University")
def clemson(k):
    panel(k)
    k.add(g(v.paw("#f66a1c"), 43, 76.6, .82))
    finish(k)
    tag(k, "CLEMSON UNIVERSITY", 130.4, 14.4, "#2c2a2b", 155, HUMAN, "400", 148)


@ga("University of Mississippi")
def ole_miss(k):
    red, navy = "#c8102e", "#14213d"
    panel(k)
    for body, x, y, w in (("Ole", 24, 69, 34), ("Miss", 47.4, 99.4, 54)):
        k.add(lab(x, y, body, 38, red, w, BRUSH, "400", stroke=navy, sw=2.4), lab(x, y, body, 38, red, w, BRUSH, "400", stroke=red, sw=1))
    finish(k, x0=78.4)
    tag(k, "THE", 122.4, 4.8, navy, 9, SERIF, "700", 102)
    tag(k, "UNIVERSITY", 123.6, 10.6, navy, 76, SERIF, "700", 147)
    tag(k, "of", 123.6, 9, navy, 8, SERIF, "400", 193, style="italic")
    tag(k, "MISSISSIPPI", 135.6, 13.6, navy, 103, SERIF, "700", 148.6)


@ga("Augusta University")
def augusta(k):
    navy = "#10305c"
    rays = poly([(6, 150), (120, 6), (170, 6), (60, 150)], "#d4dae0") + poly([(100, 150), (210, 6), (232, 6), (130, 150)], "#d9dee3")
    rays += path("M230 60 L294 30 L294 60 L250 90 Z", "#cbd2d9")
    panel(k, k.lin([(0, "#b9c2cb"), (1, "#c9d0d7")], x2=1, y2=1), rays, g(v.cat_profile(navy), 37, 73, .74), bottom(k, navy, 114.4))
    finish(k, mark="#c9d2dc", x0=79)
    tag(k, "AUGUSTA UNIVERSITY", 132.4, 12.6, "#ffffff", 154, TRAJAN, "500", 148.6)


@ga("Berry College")
def berry(k):
    sky = k.lin([(0, "#a9dcf2"), (.55, "#e4f3ee"), (.8, "#a9d98e"), (1, "#5fb545")])
    trees = "".join(ellipse(x, y, a, b, c) for x, y, a, b, c in ((10, 44, 13, 13, "#5f9a48"), (22, 50, 9, 10, "#4c8a3c"), (64, 48, 12, 13, "#6aa552"), (74, 52, 9, 9, "#8abb72")))
    chapel = path("M26 74 L26 46 L28 38 L30 46 L36 46 L41.4 34 L47 46 L53 46 L55 38 L57 46 L57 74 Z", "#a9916a") + path("M26 74 L26 46 L28 38 L30 46 L30 74 Z M53 74 L53 46 L55 38 L57 46 L57 74 Z", "#c4ab80")
    chapel += path("M38 62 L38 50 C38 44 44.8 44 44.8 50 L44.8 62 Z", "#4a5a70") + path("M39 74 L39 69 C39 65.4 44 65.4 44 69 L44 74 Z", "#5a3420") + path("M41.4 46 L41.4 62 M38 54 L44.8 54", "none", stroke="#c4b48e", sw=.7)
    chapel += path("M6 74 L6 64 L10 60 L26 60 L26 74 Z M57 74 L57 60 L70 60 L78 64 L78 74 Z", "#b9a078") + path("M6 64 L10 59 L26 59 L26 62 L8 63 Z M57 59 L70 59 L78 64 L57 62 Z", "#5a6a86")
    chapel += "".join(path(f"M{x} 74 L{x} 69 C{x} 66 {x + 4} 66 {x + 4} 69 L{x + 4} 74 Z", "#6a5236") for x in (8, 14, 20, 59, 65, 71))
    lawn = path("M0 74 L84 74 C96 82 100 90 104 96 L104 150 L0 150 Z", "#7cc05a") + path("M0 82 L90 82 L92 86 L0 86 Z", "#5a9e42") + path("M22 91 L64 91 L82 122 L4 122 Z", "#d9e0c4")
    lawn += path("M24 93 L62 93 L78 119 L8 119 Z", k.lin([(0, "#6fb5a4"), (1, "#a9dcd4")])) + path("M34 93 L50 93 L54 112 L30 112 Z", "#cfe8dc", .6)
    lawn += "".join(circle(x, 80, 2.4, "#3f7a30") for x in (32, 48)) + "".join(circle(x, 88.4, 2, "#3f7a30") for x in (14, 72))
    panel(k, sky, trees, chapel, lawn, path("M78 36 C96 60 100 100 96 150 L294 150 L294 36 Z", k.lin([(0, "#e4f3f2", 0), (.12, "#ddf0ea", .9), (1, "#ddf0ea", 0)], x2=1, y2=0)))
    finish(k, x0=78)
    tag(k, "BERRY COLLEGE", 131, 15.4, INK, 148, MINION, "500", 148.6)


@ga("Clark Atlanta University")
def clark_atlanta(k):
    red = "#e01f33"
    panel(k)
    k.add(lab(26.4, 81.6, "C", 52, INK, 33, "Didot,'Bodoni MT','Playfair Display',serif", "400"), lab(60.4, 81.6, "A", 52, INK, 36, "Didot,'Bodoni MT','Playfair Display',serif", "400"),
          lab(42.6, 106.6, "U", 52, red, 38, "Didot,'Bodoni MT','Playfair Display',serif", "700", stroke="#ffffff", sw=1))
    finish(k, x0=79.4)
    for body, x, w in (("CLARK", 93.6, 38), ("ATLANTA", 141, 47), ("UNIVERSITY", 196, 53)):
        tag(k, body, 130, 10.4, red, w, MINION, "400", x)


def _torch_and_horn(c):
    one = path("M-13 -15 L12 14 L10.4 15.4 L-15 -13 Z", c) + path("M-20 -17 C-17 -22 -12 -23 -8 -20 L-11 -13 L-16 -11 Z", "#ffffff", stroke=c, sw=1.4)
    two = path("M13 -15 L-12 14 L-10.4 15.4 L15 -13 Z", c) + path("M10 -13 L17 -8 L21 -15 L14 -20 Z", "#ffffff", stroke=c, sw=1.4)
    return one + two + path("M15 -20 C13 -27 20 -25 18 -30 C24 -27 25 -20 21 -16 Z", c)


@ga("Emory University")
def emory(k):
    blue = "#0b72b8"
    panel(k, k.lin([(0, "#f2b440"), (.26, "#fbe8c4"), (.5, "#ffffff")]), rect(PX0, 114, 288, 1.6, "#efb740"), bottom(k, blue, 115.6))
    k.add(lab(43.6, 53, "EMORY", 13.6, blue, 47, TRAJAN, "500"), path("M20.6 59 L66 59 L66 74 C66 92 58 102 43.4 109 C28.6 102 20.6 92 20.6 74 Z", "#ffffff", stroke=blue, sw=1.7),
          g(_torch_and_horn(blue), 43.4, 82, .72))
    finish(k, mark="#0a3a60")
    tag(k, "EMORY UNIVERSITY", 132.8, 15.4, "#ffffff", 149, TRAJAN, "500", 148.8)


@ga("Florida A&M University")
def famu(k):
    scales = "".join(path(f"M{200 + (i % 7) * 15 + (i // 7 % 2) * 7} {4 + i // 7 * 12} l8 6 l-8 6 l-8 -6 Z", "none", .55, "#f7c07c", 1) for i in range(56))
    panel(k, k.lin([(0, "#fdf0e2"), (.45, "#fbc98c"), (1, "#f7912c")], x2=1, y2=.2), scales, bottom(k, "#0c7a40", 121.6))
    k.add(g(v.rattler(), 45, 71, .58), lab(43, 107.6, "FAMU Rattlers", 8.6, "#0c6a38", 54, HUMAN, "700"))
    finish(k, mark="#1f4a2c", x0=78.6)
    tag(k, "FLORIDA A&M UNIVERSITY", 135.8, 11.2, "#ffffff", 138, SANS, "700", 148.4)


@ga("Florida State University")
def fsu(k):
    garnet, gold = "#782f40", "#cdb27c"
    panel(k, "#ffffff", circle(90, 78, 60, "#f3f1f1"), top(k, gold), bottom(k, garnet, 112))
    # the head on the real plate is a trademark: a garnet and black roundel with a feathered spear stands in
    cid = k.id("disc")
    k.defs.append(f'<clipPath id="{cid}"><circle cx="39.4" cy="75" r="27"/></clipPath>')
    k.add(circle(39.4, 75, 28.6, INK), f'<g clip-path="url(#{cid})">' + rect(10, 46, 30, 58, INK) + rect(39.4, 46, 30, 58, garnet) + "</g>",
          circle(39.4, 75, 26.6, "none", stroke=gold, sw=1.8))
    spear = path("M-34 0 L26 0", "none", stroke="#f2e4c0", sw=2.6) + path("M24 -6.4 L42 0 L24 6.4 L28 0 Z", "#ffffff", stroke=INK, sw=1)
    spear += path("M22 -3 L22 3 M19.4 -3 L19.4 3", "none", stroke=garnet, sw=1.6)
    for i, (dx, col) in enumerate(((-30, "#ffffff"), (-22, gold), (-14, "#ffffff"))):
        spear += path(f"M{dx + 7} 1 C{dx + 4} 7 {dx - 1} 13 {dx - 8} 17 C{dx - 9} 10 {dx - 5} 3 {dx + 1} 1 Z", col, stroke=garnet, sw=1) + path(f"M{dx + 4} 2 L{dx - 6} 14", "none", stroke=garnet, sw=.7)
    k.add(g(spear, 38, 78, .86, rotate=-42))
    finish(k, mark="#c9a9b0", x0=78.6)
    k.over(lab(149, 121.2, "FLORIDA STATE UNIVERSITY", 6.6, "#ffffff", 154, SANS, "800"), v.word("UNCONQUERED", 72, 124.6, 154, 14.6, garnet, gold, s=2.4, ew=.7, foot=False))


@ga("Fort Valley State University")
def fort_valley(k):
    b = "#5a6cb4"
    sil = path("M184 78 L184 58 L190 46 L196 58 L196 66 L226 66 L232 56 L240 66 L262 66 L262 78 L294 78 L294 122 L170 122 L170 78 Z", "#a9acc4", .5)
    trees = "".join(circle(x, y, r, "#e2c98c", .55) for x, y, r in ((20, 26, 16), (40, 20, 14), (276, 30, 20), (256, 22, 12), (290, 48, 12), (66, 24, 9)))
    panel(k, k.lin([(0, "#e3b13c"), (.34, "#f2e8d2"), (.62, "#d3d3e2"), (1, "#5c68a8")]), trees, sil)
    k.add(path("M12.6 106 L12.6 72 C12.6 32 73.4 32 73.4 72 L73.4 100", "none", stroke=b, sw=1.3), path("M20 106 L20 74 C20 42 66 42 66 74 L66 98", "none", stroke=b, sw=1.1),
          arc_text("SINCE", 27, -39, 6.4, b, span=34, cx=43, cy=70, weight="400"), arc_text("1895", 27, 38, 6.4, b, span=28, cx=43, cy=70, weight="400"),
          path("M43 35.6 L44.2 43 C50 47 54 54 59 62 L58 64.6 L28 64.6 L27 62 C32 54 36 47 41.8 43 Z", b), path("M36 60 C38 53 40 49 42 46 L41 60 Z M46 60 L45.6 47 C49 51 51 55 52 60 Z", "#dfe3f4"),
          path("M31 66 L55 66 L55 90 L31 90 Z", b), "".join(rect(x, 67.6, 7, 20.6, "#dfe3f4") + "".join(line(x, 69.6 + i * 2.6, x + 7, 69.6 + i * 2.6, b, .8, cap=None) for i in range(7)) for x in (34, 45)),
          path("M27 90 L60 90 L63 95 L24 95 Z", b), path("M22 96 L62 96 L68 100 L68 112 L22 112 Z", b), circle(34.6, 104.6, 7.6, "#eef0f8", stroke=b, sw=1),
          path("M34.6 104.6 L34.6 99.6 M34.6 104.6 L38 106.4", "none", stroke=b, sw=.9))
    k.over(rect(71.6, 114.6, 154, 21, "#ffffff", 3.4))
    finish(k, x0=78)
    tag(k, "Fort Valley State University", 128.8, 11.4, b, 133, SERIF, "400", 148.6)


@ga("Georgia Southern University")
def georgia_southern(k):
    navy = "#0f1f42"
    ghost = g(v.eagle_head("#eef0f3", "#f7f8f9", "#eef0f3", "#f6eede"), 176, 72, 2.2, 1.35)
    panel(k, "#ffffff", ghost, top(k, "#e6e8eb", 26), rect(PX0, 121, 288, 24, navy))
    k.add(g(v.eagle_head(navy), 58, 64, 1, .8), path("M26 78 L104 78 L98 111 L14 111 Z", navy, stroke=navy, sw=2, join="round"), v.word("GEORGIA", 27, 81, 70, 12, "#ffffff", s=2.8, foot=False, skew=10),
          v.word("SOUTHERN", 22, 96, 73, 12, "#ffffff", s=2.8, foot=False, skew=10))
    number(k, 111, 287, 42, 62, s=7)
    head(k, "#2c3444", y=29.6, w=136, x=149)
    k.over(circle(80, 15, 2, INK), circle(222, 15, 2, INK), circle(80, 132, 1.8, "#ffffff"), circle(218, 132, 1.8, "#ffffff"))
    decal(k, box="#ffffff")
    tag(k, "EAGLE NATION", 136.6, 13, "#ffffff", 95, HEAVY, "900", 149)


@ga("Georgia State University")
def georgia_state(k):
    blue = "#1a4aa0"
    panel(k, "#ffffff", rect(6, 23.8, 60, 5.4, blue), rect(236, 23.8, 60, 5.4, blue), bottom(k, blue, 112.4))
    k.add(g(v.panther_face(blue, edge=blue), 43.6, 74, .68))
    finish(k, mark="#8fa8d4", x0=80)
    tag(k, "GeorgiaStateUniversity", 133, 13, "#ffffff", 118, MINION, "400", 140)
    k.over(path("M203 134 C203 128 208 127 207 121 C212 124 212 130 209 134 Z M209.4 134 C212 131 214 128 213 124 C218 127 218 132 213 135 Z", "#ffffff"), line(121.4, 135.6, 146, 135.6, "#d8303c", .9))


@ga("Kennesaw State University")
def kennesaw(k):
    gold = "#fdbb30"
    panel(k, k.lin([(0, "#ffffff"), (.6, "#ffffff"), (.85, "#fdeec6"), (1, "#fbd980")], x2=1, y2=.25),
          path("M0 0 L92 0 C36 14 9 44 9 74 C9 108 40 136 96 150 L0 150 Z", gold), path("M0 0 L86 0 C32 14 6 44 6 74 C6 108 36 136 90 150 L0 150 Z", INK))
    k.add(v.word("KS", 14, 49, 58, 52, gold, INK, ew=1.7, edge2="#c4c8cc", ew2=1.5))
    finish(k, x0=78)
    tag(k, "KENNESAW STATE UNIVERSITY", 128.4, 9.8, INK, 141, SERIF, "700", 148.4)


@ga("LSU")
def lsu(k):
    panel(k)
    k.add(g(v.tiger_eye(), 43.4, 73.6, .64))
    finish(k, x0=77.6)
    k.over(v.word("LSU", 120, 116.4, 60, 19, "#4b2683", "#fdb827", s=5, ew=.9))


@ga("Mercer University")
def mercer(k):
    orange = "#f79a1c"
    panel(k, k.lin([(0, "#dcdddf"), (.6, "#fbfbfb")]), bottom(k, orange))
    k.add(v.word("M", 13, 52.6, 62, 46, orange, "#ffffff", s=12, ew=1, edge2=INK, ew2=.6), g(v.bear_face(INK), 44, 73, .43))
    finish(k, x0=78.4)
    tag(k, "MERCER UNIVERSITY", 134.6, 16.6, "#ffffff", 130, CONDENSED, "700", 149)


@ga("Michigan State University")
def michigan_state(k):
    panel(k)
    k.add(g(v.spartan("#18785f"), 42.4, 75, .62))
    finish(k, x0=78)
    tag(k, "Michigan State University", 128.2, 14, "#18785f", 149, SERIF, "400", 149)


@ga("Mississippi State University")
def mississippi_state(k):
    m = "#6f2a3a"
    panel(k)
    k.add(v.word("M", 20, 57, 49, 40, m, s=11.6), v.banner(44.4, 76, 52, 15, "STATE", m, "#ffffff", "#ffffff", 13))
    finish(k, x0=80)
    tag(k, "MISSISSIPPI STATE", 123.8, 13, m, 101, SERIF, "700", 144)
    tag(k, "UNIVERSITY", 132.6, 5.8, m, 62, SERIF, "700", 144)


@ga("Morehouse College")
def morehouse(k):
    m = "#8a2432"
    panel(k)
    rays = "".join(f"M{43.6 + 7 * math.cos(a):.1f} {72 + 7 * math.sin(a):.1f} L{43.6 + (17 if i % 2 else 14) * math.cos(a):.1f} {72 + (17 if i % 2 else 14) * math.sin(a):.1f}"
                   for i, a in enumerate(math.radians(180 + q * 7.5) for q in range(1, 24)))
    k.add(circle(43.6, 75.6, 31, "#ffffff", stroke=m, sw=1.8).replace("/>", ' stroke-dasharray="3 1"/>'), circle(43.6, 75.6, 20.4, "#ffffff", stroke=m, sw=.9),
          path(rays, "none", stroke=m, sw=.8), path("M37 75 A6.6 6.6 0 0 1 50.2 75 Z", m), path("M26 78 C30 73 35 76 37 75 C40 73 44 77 47 75 C51 73 55 77 61 77 C61 84 56 86 52 84 C47 88 42 84 38 87 C33 87 27 84 26 78 Z",
          "#ffffff", stroke=m, sw=1), path("M31 79 C34 77 36 80 39 79 M44 80 C47 78 50 81 53 79 M36 84 C39 82 42 84 45 82", "none", stroke=m, sw=.8),
          arc_text("MOREHOUSE COLLEGE", 22.8, 0, 6.6, m, span=196, family=SANS, cx=43.6, cy=75.6), arc_text("GEORGIA", 22.8, 180, 6.6, m, span=62, family=SANS, inside=True, cx=43.6, cy=75.6),
          arc_text("ET FACTA EST LUX", 15.4, 180, 3.9, m, span=128, family=SANS, inside=True, cx=43.6, cy=75.6), star(17.6, 85, 2, m), star(69.6, 85, 2, m))
    finish(k)
    tag(k, "MOREHOUSE", 132, 19, m, 136, SERIF, "700", 148.6)


@ga("Morris Brown College")
def morris_brown(k):
    p = "#6a2780"
    panel(k, k.lin([(0, "#8a4a98"), (.75, "#e4d3e8"), (1, "#ffffff")]))
    k.add(path("M43 45 L51.4 72 L43 67.6 L34.6 72 Z M34 82 L52 82 L56.4 91.4 L29.8 91.4 Z", p), circle(43, 76.6, 3, "none", stroke=p, sw=.9), path("M43 73.8 A2.8 2.8 0 0 0 43 79.4 Z", p),
          rect(36, 75, 2, 2.4, p), rect(48, 75, 2, 2.4, p), path("M18.4 92.4 L31 92.4 L31 98 L55 98 L55 92.4 L67.6 92.4 L57 109.4 L54 109.4 L54 105 L31.6 105 L31.6 109.4 L28.6 109.4 Z", p),
          "".join(rect(32.4 + i * 3.2, 93.6, 1.7, 3.6, p) for i in range(7)),
          "".join(path(f"M{x} 109.4 L{x} 103 C{x} 99.6 {x + 4.6} 99.6 {x + 4.6} 103 L{x + 4.6} 109.4 Z", p, stroke="#dcc8e2", sw=.6) for x in (33.6, 40.6, 47.6)))
    finish(k, x0=80, x1=286)
    tag(k, "MORRIS BROWN COLLEGE", 129.4, 13, INK, 123, CONDENSED, "700", 148.4)


@ga("Ohio State University")
def ohio_state(k):
    leaf = path("M0 -9 L2 -4 L7 -6 L5 -1 L9 2 L3 3 L2 8 L0 5 L-2 8 L-3 3 L-9 2 L-5 -1 L-7 -6 L-2 -4 Z", "#9ba0a4")
    leaves = "".join(g(leaf, x, y, s, rotate=r) for x, y, s, r in ((24, 18, 1.2, 10), (44, 30, .9, 50), (66, 20, 1, -20), (90, 32, .9, 30), (112, 14, 1, 70), (190, 30, 1, 20), (214, 14, .9, -30),
                                                                   (248, 26, 1.2, 40), (270, 14, 1, 0), (288, 32, 1, 60), (150, 34, .9, 12)))
    panel(k, "#ffffff", top(k, "#b1b5b8"), leaves, rect(PX0, 36.4, 288, 6, "#ffffff"), bottom(k, "#ce1141", 112.4))
    k.add(v.word("O", 19.6, 43.6, 48, 64, "#ce1141", "#ffffff", s=13, ew=1.6, edge2="#6a7076", ew2=.7))
    finish(k, x0=79)
    tag(k, "THE OHIO STATE UNIVERSITY", 131.6, 11.6, "#ffffff", 154, HUMAN, "700", 148.4)


@ga("Samford University")
def samford(k):
    navy, red = "#132a52", "#c8242c"
    k.face = "#fdfdfd"
    k.add(rect(0, 0, 300, 34.6, navy), rect(0, 112.4, 300, 38, red), g(v.bulldog_standing(), 38.6, 76, .68))
    number(k, 77, 287)
    head(k, "#ffffff", y=30.4, w=159, x=153)
    decal(k, "#5a1418")
    k.over(lab(150, 137.4, "SAMFORD", 25, "#ffffff", 150, HEAVY, "900", style="italic"))


@ga("Savannah State University")
def savannah_state(k):
    o, b = "#e87722", "#1a5a9c"
    panel(k)
    k.add(rect(12.4, 55, 62, 16.4, o), path("M20 71.8 L28 64.6 L43.4 56 L58.8 64.6 L66.8 71.8 Z", "#ffffff"), path("M27 71.6 L43.4 59 L59.8 71.6 Z", "none", stroke=o, sw=.9),
          "".join(rect(x, 65.6, 2.8, 5.8, o) for x in (33, 37.4, 41.9, 46.4, 50.8)), path("M39 64 C39 60 47.8 60 47.8 64 Z", o), lab(43.4, 83, "SAVANNAH", 9.6, b, 62, TRAJAN, "600"),
          path("M12.4 86.4 " + " ".join("q1.9 -1.6 3.9 0 t3.9 0" for _ in range(8)), "none", stroke="#e8a15a", sw=.6), lab(43.4, 93.6, "STATE UNIVERSITY", 6.2, b, 62, TRAJAN, "600"))
    finish(k, x0=80, x1=286)
    tag(k, "SERIOUSLY IMPRESSIVE", 131, 12.4, o, 158, HUMAN, "700", 148.4)


@ga("Southern University")
def southern(k):
    navy, gold = "#141f30", "#f2b52c"
    tab = "M0 124 L68 124 C72 124 71 114 76 114 L222 114 C227 114 226 124 230 124 L300 124"
    panel(k, k.lin([(0, "#bfdcee"), (1, "#5fa3d2")]), path(tab + " L300 150 L0 150 Z", navy), path(tab, "none", stroke=gold, sw=1.5))
    k.add(v.word("SU", 16, 60, 56, 33, "#ffffff", gold, s=7.4, ew=1.2, edge2="#4f8fc4", ew2=1.8, foot=False, skew=14))
    finish(k, mark="#6a7480", x0=82, x1=284)
    tag(k, "SOUTHERN UNIVERSITY JAGUARS", 129.4, 11, gold, 142, CONDENSED, "700", 149)


@ga("Spelman College")
def spelman(k):
    b = "#1b86c4"
    panel(k)
    k.add(lab(43.4, 46.4, "Spelman", 8.6, b, 35, SERIF, "700"), path("M28 62.6 L28 60.6 L43.4 49 L58.8 60.6 L58.8 62.6 Z M32 60.6 L43.4 52 L54.8 60.6 Z", "none", stroke=b, sw=.9),
          rect(28.4, 65, 2, 2, "#b9c4cc"), rect(42.4, 65, 2, 2, "#b9c4cc"), rect(56.4, 65, 2, 2, "#b9c4cc"), rect(28, 69, 31, 2.8, b),
          path("M28.6 72 L28.6 98 M31.6 72 L31.6 98 M55.2 72 L55.2 98 M58.2 72 L58.2 98", "none", stroke=b, sw=1.2), rect(33.4, 72, 3, 26, b), rect(50.4, 72, 3, 26, b),
          path("M36.4 79.6 L36.4 74 C38 70.6 48.8 70.6 50.4 74 L50.4 79.6 Z", b), path("M37 79.6 C37 71.6 49.8 71.6 49.8 79.6 Z", "#ffffff", stroke=b, sw=.8), path("M43.4 79.6 L43.4 73.4 M43.4 79.6 L38.8 75.4 M43.4 79.6 L48 75.4", "none", stroke=b, sw=.6),
          rect(27, 97.4, 8.6, 2.4, b), rect(51.2, 97.4, 8.6, 2.4, b), lab(43.4, 108, "College", 8.6, b, 29, SERIF, "700"))
    finish(k)
    tag(k, "Spelman College", 130.4, 16.4, b, 130, SERIF, "700", 148.6)


@ga("Tuskegee University")
def tuskegee(k):
    c, gold = "#a31f34", "#eaaa22"
    st = path("M128 70 C156 60 178 46 210 44 C196 56 168 66 150 78 Z M150 84 C176 70 210 60 236 44 C230 60 200 74 176 86 Z M190 92 C214 80 232 70 252 48 C254 66 236 84 214 96 Z M120 92 C140 88 156 96 170 108 C150 108 132 102 120 92 Z M196 104 C220 96 246 92 262 76 C262 94 238 106 214 110 Z", "#fbeed2")
    panel(k, "#ffffff", st, top(k, c), bottom(k, gold, 112.4))
    k.add(v.word("T", 13, 43.4, 58, 62, c, gold, s=13, ew=1.5, edge2=INK, ew2=.8), g(v.tiger_face(gold), 46, 82, .44))
    finish(k, outline="#ffffff", x0=78.4)
    tag(k, "TUSKEGEE UNIVERSITY", 130, 14, c, 154, TRAJAN, "500", 148.4)


@ga("University of Alabama")
def alabama(k):
    c = "#9e1b32"
    panel(k)
    k.add(circle(43.8, 75.8, 32.4, INK), circle(43.8, 75.8, 31.2, "#ffffff"), circle(43.8, 75.8, 30, "#bf1f45"), circle(43.8, 75.8, 18.8, "#ffffff"),
          arc_text("ALABAMA", 21.4, 0, 8.4, "#ffffff", span=128, family="Rockwell,Georgia,serif", weight="800", cx=43.8, cy=75.8),
          arc_text("CRIMSON TIDE", 21.6, 180, 7.6, "#ffffff", span=172, family="Rockwell,Georgia,serif", weight="800", inside=True, cx=43.8, cy=75.8),
          lab(43.4, 86.4, "A", 31, "#bf1f45", 25, BRUSH, "400", stroke="#bf1f45", sw=1.1))
    finish(k, x0=78)
    tag(k, "THE UNIVERSITY OF ALABAMA", 129.4, 10.8, c, 149, HUMAN, "400", 148.6)


@ga("University of Kentucky")
def kentucky(k):
    b = "#0a33a0"
    panel(k, "#ffffff", top(k, "#b9bcc0"), bottom(k, b, 113.6), rect(PX0 + .5, 6.9, 286.2, 29.6, "none", 6, stroke="#1d3f8a", sw=1))
    k.add(v.word("UK", 11, 56, 63, 39, b, "#ffffff", ew=1, edge2=b, ew2=1))
    finish(k, mark="#071f60", x0=78)
    tag(k, "UNIVERSITY OF", 121.6, 7, "#cfd8f0", 85, OLDSERIF, "400", 148.4)
    tag(k, "KENTUCKY", 135.6, 18, "#ffffff", 105, OLDSERIF, "400", 148.4)


@ga("University of Miami")
def miami(k):
    o, gr = "#e0471f", "#14532f"
    panel(k, "#ffffff", top(k, o), bottom(k, gr, 112.4))
    left, right = k.id("half-l"), k.id("half-r")
    k.defs.append(f'<clipPath id="{left}"><rect x="0" y="40" width="42.6" height="70"/></clipPath><clipPath id="{right}"><rect x="44" y="40" width="42" height="70"/></clipPath>')
    k.add(f'<g clip-path="url(#{left})">' + v.word("U", 12, 54, 62.6, 42, o, s=14) + "</g>", f'<g clip-path="url(#{right})">' + v.word("U", 12, 54, 62.6, 42, gr, s=14) + "</g>")
    finish(k, mark="#0a2a18", x0=78)
    tag(k, "UNIVERSITY OF MIAMI", 131.4, 13.4, "#ffffff", 151, SANS, "800", 148.6)


@ga("University of North Carolina")
def unc(k):
    b = "#6ea8d8"
    panel(k, k.lin([(0, "#8ab8dc"), (.4, "#e9f1f8"), (.55, "#ffffff")]))
    k.add(v.word("NC", 12, 53, 61, 45, b, "#ffffff", ew=1))
    finish(k, mark=None, x0=80, x1=286)
    tag(k, "University of North Carolina", 128.4, 15.4, b, 156, CONDENSED, "700", 148.4)


@ga("University of North Georgia")
def north_georgia(k):
    b, y = "#0d6bb0", "#f7c61e"
    wave = "M0 108 C70 116 130 122 200 116 C240 112 270 107 300 104"
    panel(k, k.lin([(0, "#fbe9b4"), (.45, "#ffffff")]), path(wave + " L300 150 L0 150 Z", y), path(wave.replace("M0 108", "M0 110").replace("300 104", "300 107") + " L300 150 L0 150 Z", b))
    k.add(path("M41 33 L47.6 46 L44 45.4 L41 48.4 L38 45.4 L34.4 46 Z", y), path("M34.6 48 L41 50.6 L47.4 47 L47.4 57 L41 59.4 L34.6 57.6 Z", b), path("M41 50.6 L41 59", "none", stroke="#ffffff", sw=.7),
          lab(41, 77.4, "UNG", 17, b, 35, MINION, "700"), line(24, 80.4, 58, 80.4, y, .6), lab(41, 87.4, "UNIVERSITY of", 6.8, b, 46, MINION, "500"), lab(41, 95.6, "NORTH GEORGIA", 8, b, 63, MINION, "600"),
          lab(41, 101, "THE MILITARY COLLEGE OF GEORGIA", 3.6, b, 61, MINION, "500"))
    finish(k, x0=78.4)
    tag(k, "University of North Georgia", 135.6, 14, "#ffffff", 137, MINION, "400", 148.4)


@ga("University of South Carolina")
def south_carolina(k):
    gar = "#73000a"
    panel(k)
    k.add(v.word("C", 13.6, 43.6, 58, 64, INK, "#ffffff", s=11, ew=.8, edge2=gar, ew2=1.3), g(v.rooster(gar), 46, 75.6, .4))
    finish(k, x0=78)
    tag(k, "UNIVERSITY OF SOUTH CAROLINA", 130, 12.6, INK, 149, CONDENSED, "700", 148.4)


@ga("University of West Georgia")
def west_georgia(k):
    b, r = "#1f5a96", "#d8372c"
    k.face = "#fefefd"
    k.add(rect(0, 0, 300, 33.4, b), rect(0, 118, 300, 32, r))
    badge = "M22 60 L30 60 L26 55 L62 55 L58 60 L72 60 L67 86 L74 90 L68 99 C52 92 36 92 20 99 L14 90 L21 86 Z"
    k.add(path(badge, "#c4ccd4", stroke="#c4ccd4", sw=2.4, join="round"), path(badge, b), path("M21 88 C36 82 52 82 67 88 L69 95 C54 89 34 89 19 95 Z", r),
          lab(44, 83, "UWG", 31, "#ffffff", 39, CONDENSED, "900"), arc_text("WOLVES", 80, 0, 4, "#ffffff", span=22, family=SANS, cx=44, cy=170.6))
    number(k, 78, 285, 40.6)
    head(k, y=28.4, w=163, x=151)
    decal(k, "#7a1c16", y=-1)
    tag(k, "UNIVERSITY OF WEST GEORGIA", 135.6, 12.6, "#ffffff", 158, CONDENSED, "700", 148)


@ga("Valdosta State University")
def valdosta(k):
    r = "#d01f30"
    panel(k, "#ffffff", bottom(k, r, 112))
    k.add(v.word("V", 12, 50, 63, 50, r, "#ffffff", s=14, ew=.9, edge2=INK, ew2=.7), v.banner(43.6, 74.4, 48, 14, "STATE", "#ffffff", INK, INK, 12))
    finish(k, mark="#5a0e16", x0=80)
    tag(k, "VALDOSTA STATE UNIVERSITY", 129.6, 10.4, "#ffffff", 157, SANS, "700", 148.6)
