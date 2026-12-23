"""Louisiana's special interest plates, first half: causes, wildlife, schools,
heritage and service clubs, 300th Anniversary to Agriculture. See la.py for the
frame and motifs.py for the shared pictures. Emblems are generic drawings or
lettering in the right colours, never an organisation's own artwork."""

import math

import badges as b
import emblems as em
import insignia as ins
import mascots as mm
import motifs as m
from kit import CONDENSED, OLDSERIF, SANS, W, circle, g, line, path, poly, rect, star
from la import RED, boot, code, fleur, la, num, rim, script, slots, state_flag, words
from la_college import SLABF, bands, ring_words
from la_orgs import org
from lettering import lab

BLK = "#1a1b1e"
VERD = "Verdana,Geneva,sans-serif"
BRUSHF = "'Brush Script MT','Segoe Script',cursive"
CURSIVE = "'Snell Roundhand','Apple Chancery',cursive"
HAND = "'Bradley Hand','Segoe Print','Comic Sans MS',cursive"


def inside(k, body, inset=4):
    """Art clipped to the plate's rounded face."""
    cid = k.id("in")
    k.defs.append(f'<clipPath id="{cid}"><rect x="{inset}" y="{inset}" width="{W - 2 * inset}" height="{150 - 2 * inset}" rx="9"/></clipPath>')
    k.add(f'<g clip-path="url(#{cid})">{body}</g>')


@org("300th Anniversary New Orleans", "OP", 118, 137, x1=292, head=None, digits="#17181f", edge=BLK, face="#d4d1dc", mark=False, cw=30, cfam="'Helvetica Neue',Arial,sans-serif")
def new_orleans_300(k):
    k.over(lab(152, 36, "LOUISIANA", 24, "#17181f", 143, OLDSERIF))
    ink, r, bl = "#1b1c24", "#a5202c", "#26308c"
    k.over(lab(51, 42.6, "300 Years", 9.6, ink, 38, CURSIVE, "700"))
    # two banners on crossed staffs, a fleur-de-lis between
    flag = "M32 53 C22 58 12 60 6 72 L16 90 C22 80 32 76 44 74 Z"
    for s in (1, -1):
        body = path(flag, "#eef0f5", stroke=ink, sw=.8) + path("M32 53 C22 58 12 60 6 72 L8.4 76 C14 65 24 62 34 57 Z", r) + path("M42 71 C32 73 21 77 14.6 86 L16.6 90 C22 80 32 77 44 75 Z", bl)
        k.add(g(body, 0 if s > 0 else 102, 0, s, sy=1))
    k.add(line(27, 45, 68, 116, ink, 1.8), line(75, 45, 34, 116, ink, 1.8), "".join(star(x, y, 2.6, "#5a5c66") for x, y in ((18, 76), (25, 71), (31, 66))), g(lab(0, 0, "NOLA", 9, ink, 23, OLDSERIF), 80, 70, rotate=22))
    k.add(fleur(51, 64, 30, ink, "#d4d1dc", .8), circle(51, 88, 7, ink), star(51, 88.4, 5, "#e2dfe8"), path("M44 86 C36 82 30 86 28 94 C26 100 27 106 24 110 M58 86 C66 82 72 86 74 94 C76 100 75 106 78 110", "none", stroke=ink, sw=2.4),
          "".join(circle(x, y, 2, ink) for x, y in ((36, 85), (30, 90), (66, 85), (72, 90), (25, 110), (77, 110))))
    k.over(lab(154, 141, "NEW ORLEANS", 19, "#26263c", 108, OLDSERIF, "500"), lab(38, 140, "1718", 11.6, bl, 26, OLDSERIF), lab(267, 140, "2018", 11.6, bl, 26, OLDSERIF))
    for x0, x1 in ((8, 23), (53, 97), (211, 252), (282, 293)):
        k.add(rect(x0, 131.4, x1 - x0, 1.5, bl), rect(x0, 135.4, x1 - x0, 1.8, r), rect(x0, 139.4, x1 - x0, 1.5, bl))


@org("4-H", "YD", 90, 136, x1=286, face="#fdfdfe", digits="#2a4aa2", head="#d8344a", edge="#2a4aa2", cw=25, ctop=43, cbot=106)
def four_h(k):
    t = "#12958c"
    k.over(lab(41, 38, "LSU", 13.6, t, 27, SANS, "900"), lab(41, 53.6, "AgCenter", 15.6, t, 67, SANS, "600"))
    k.add(g(m.clover(t), 6, 56.6, 1.22))
    words(k, "Support 4-H Youth Development", 158, 15.6, 140, 150, t, OLDSERIF)


@org("America's Wetland", "AW", 71, 94, 5, x1=278, digits="#2c4a80", face="#e6eaee", cw=22, ctop=44, cbot=104, edge="#6a86b0")
def wetland(k):
    k.add(rect(11, 27, 43, 42, "#e0862f"), rect(11, 70, 43, 49, "#6aa6d6"), star(32.6, 50, 20.6, "#f4f1e8", .42), poly([(28, 74), (33.6, 84), (45, 74.6), (42, 90), (50, 103), (38, 102), (31, 118), (26.6, 103), (13, 98), (25, 91)], "#cfe9f6"))
    words(k, "Save America's WETLAND", 154, 19, 140, 146, "#2c3f74", CONDENSED)


@org("American Indian", "AI", 97, 118, x1=262, head="#c0561f", digits="#3c3d42", edge="#6a6d78", cw=26, ctop=44, cbot=104)
def american_indian(k):
    # an eagle before a hoop hung with feathers, over the state's outline
    k.add(boot(17, 66, 1.42, "#dfe3e8", "#7a8a94", 2), circle(43, 66, 29.4, "none", stroke="#6a4a20", sw=6), circle(43, 66, 29.4, "none", stroke="#d09a4e", sw=4.6),
          path("M24 52 L62 80 M22 72 L64 60 M34 40 L52 92", "none", stroke="#c9b48a", sw=.7))
    k.add(g(mm.eagle_strike("#6a4322", "#38220f", "#f6f2e8", "#e8b030"), 8, 34, .74))
    for x, y in ((14, 82), (43, 97), (70, 84), (17, 107), (44, 110), (72, 106)):
        k.add(line(x, y - 6, x, y, "#8a6a30", .7), path(f"M{x} {y} C{x + 4} {y + 4} {x + 3} {y + 9} {x} {y + 13} C{x - 3} {y + 9} {x - 4} {y + 4} {x} {y} Z", "#e8b23e", stroke="#8a6420", sw=.5), line(x, y + 1, x, y + 11, "#8a6420", .5))
    words(k, "AMERICAN INDIAN", 150, 18, 137, 147, "#4a4d58", OLDSERIF, "500")


@org("Animal Friendly", "FA", 100, 124, x1=280, face="#e2e9ec", digits="#3d4364", edge="#6a86b0", ctop=46, cbot=108)
def animal_friendly(k):
    k.add(g(m.dog_cat(), 1, 21, 1.0))
    for i, (x, y) in enumerate(((246, 12), (258, 11), (244, 21), (258, 20), (268, 22), (252, 28), (266, 31), (276, 33), (257, 36))):
        k.add(g(m.paw_print(), x, y, .76, rotate=(-14, 10, -20, 6, 14, -10, 8, 18, -8)[i]))
    words(k, "Animal Friendly", 155, 20, 139, 143, "#4a5a7c", OLDSERIF)


@org("Bayou State Golfer", "GA", 81, 134, x1=288, head="#173a36", digits=BLK, edge="#2a2c34", mark=False, hole=False, cw=32, ctop=45, cbot=108)
def golfer(k):
    t, y = "#176a62", "#d9ad3c"
    k.face = k.lin([(0, "#d7d4e2"), (.56, "#d5d0d2"), (.72, "#d6c268"), (1, "#c9a92c")])
    slots(k, "#efeef2", "#8f8a78")
    k.add(g(m.golfer("#15332f"), 1, 16, 1.0), circle(139, 77, 38, y, stroke=t, sw=1.8), circle(139, 77, 24.6, t, stroke=t, sw=1),
          ins.arc_text("LOUISIANA GOLF ASSOCIATION", 28.4, 0, 8, "#1d4a44", span=196, cx=139, cy=77), ins.arc_text("SINCE 1920", 28.4, 180, 8, "#1d4a44", span=66, inside=True, cx=139, cy=77), boot(122, 60, .92, "#f0ede4", "#f0ede4", .3), g(m.golfer(t), 129, 59, .28))
    words(k, "Bayou State Golfer", 147, 18.4, 138, 151, "#15332f", OLDSERIF)


@org("Blue Star Mothers", "PM", 86, 122, x1=260, face=None, head=None, digits="#4a6088", edge="#7a8494", mark=False, hole=False, cw=29, ctop=47, cbot=104)
def blue_star(k):
    k.face = k.lin([(0, "#eef6fb"), (.6, "#e6edf5"), (1, "#b9c6da")])
    slots(k, "#5a6270", "#8a94a4")
    k.over(lab(149, 29, "Louisiana", 26, "#d83440", 134, OLDSERIF, "700"))
    k.add(ins_flag(247, 12, 38, 19.6))
    k.over(lab(35.6, 42, "BLUE", 9.4, "#36486e", 21, SANS, "600"), lab(35.6, 114, "STAR", 9.4, "#36486e", 23, SANS, "600"), lab(35.6, 124, "MOTHER", 9.4, "#36486e", 37, SANS, "600"))
    k.add(rect(18.6, 45, 34, 57, "#dc3f4c"), rect(26, 52.4, 19.2, 42.2, "#f8fafc"), star(35.6, 73.6, 6.6, "#36486e"))
    words(k, "I SUPPORT OUR TROOPS", 152, 13.6, 138, 148, "#d83440", SANS, "700")


def ins_flag(x, y, w, h):
    """A flat United States flag."""
    out = rect(x, y, w, h, "#ffffff", stroke="#8a92a4", sw=.4) + "".join(rect(x, y + i * h / 13, w, h / 13, "#c22f3a") for i in range(0, 13, 2))
    out += rect(x, y, w * .42, h * 7 / 13, "#2c3f7a")
    return out + "".join(star(x + w * .42 * (c + .5 + (r % 2) * .5) / 6.5, y + h * 7 / 13 * (r + .8) / 5.6, h * .042, "#ffffff") for r in range(5) for c in range(6 - r % 2))


@org("Breast Cancer Awareness", "CB", 117, 132, x1=288, digits=BLK, edge=BLK, face="#ece8f2", cw=26)
def breast_cancer(k):
    k.add(boot(10, 40, 2.32, "#f6b8c4", "#7f8a94", 1.8), em.ribbon(80, 48, 27, "#d8607c", "#a83a58", 8))
    k.over(lab(28, 62, "susan G.", 9, BLK, 34, "'Trebuchet MS',Arial,sans-serif", "600", style="italic"), lab(43, 74, "Komen", 15, BLK, 52, "'Trebuchet MS',Arial,sans-serif", "700", style="italic"),
           lab(31, 81, "FOR THE", 4.4, BLK, 17, SANS, "600"), lab(59, 87, "Cure", 13.4, BLK, 34, "'Trebuchet MS',Arial,sans-serif", "700", style="italic"))
    words(k, "CURE BREAST CANCER", 154, 16.6, 138.6, 152, BLK, CONDENSED, "800")


@org("Camp Woodmen", "CW", 108, 132, x1=278, face="#e6eaee", edge="#6a7a9c", digits="#27356e")
def camp_woodmen(k):
    y, r, n = "#e2bf2c", "#a5222e", "#232a5e"
    for i, (t, x, yy, w_) in enumerate((("CAMP", 51, 54, 43), ("WOODMEN", 51, 66, 80))):
        k.add(lab(x + .9, yy + 1, t, 15, BLK, w_, "Impact,'Arial Black',sans-serif", "700"), lab(x, yy, t, 15, y, w_, "Impact,'Arial Black',sans-serif", "700"))
    k.add(poly([(12, 92), (22, 86), (22, 78), (38, 78), (50, 70), (62, 78), (78, 78), (78, 86), (89, 92), (78, 99), (78, 107), (62, 107), (50, 115), (38, 107), (22, 107), (22, 99)], r, stroke=BLK, sw=.9),
          poly([(20, 92), (28, 87), (28, 83), (41, 83), (50, 77), (59, 83), (72, 83), (72, 87), (80, 92), (72, 98), (72, 102), (59, 102), (50, 108), (41, 102), (28, 102), (28, 98)], "#3d56a8"),
          "".join(rect(44, 84 + i * 3.4, 28 - i, 1.1, "#dfe4f2") for i in range(5)), path("M22 98 C34 92 60 92 78 98 L72 102 L59 102 L50 108 L41 102 L28 102 Z", "#1d2420"),
          "".join(poly([(36, 74 + i * 6), (36 + 6 + i * 2.4, 84 + i * 6), (36 - 6 - i * 2.4, 84 + i * 6)], "#1f6a44") for i in range(3)), rect(34.8, 94, 2.4, 6, "#4a2c18"),
          star(77, 72, 9.6, y, .5, points=10, stroke="#8a6a10", sw=.6), circle(77, 72, 4.4, "#f0d84a"))
    k.add("".join(path(f"M{43 + i * 3.4} 117 L{43 + i * 3.4} 124 C{43 + i * 3.4} 129 {40 + i * 3.4} 131 {37 + i * 3.4} 133", "none", stroke=n, sw=1.5) for i in range(3)), "".join(path(f"M{54 + i * 3.4} 117 L{54 + i * 3.4} 127 L{59 + i * 2.4} 132", "none", stroke=r, sw=1.5) for i in range(2)))
    words(k, "Benefiting La Woodmen of the World", 176, 10.4, 126, 150, n, OLDSERIF)
    words(k, "Omaha Woodmen Youth Camps", 146, 10.4, 137, 149, n, OLDSERIF)


@org("Charles Dunbar Award", "CD", 114, 136, x1=282, head="#c0561f", digits="#3a3a30", edge="#6a6d78", cw=27)
def dunbar(k):
    k.add(boot(13, 40, 2.06, "none", "#e6c02c", 3.4), boot(13, 40, 2.06, "#1f1e14", "#1f1e14", .6))
    k.over(lab(37, 71, "Dunbar", 9.8, "#f4f4f0", 30, OLDSERIF), lab(37, 80.6, "Award", 9.8, "#f4f4f0", 25, OLDSERIF))
    words(k, "Sponsored by", 72, 12.4, 126, 150, "#6a6d74", SANS, "500")
    words(k, "Louisiana Civil Service League", 157, 13, 140, 150, "#6a6d74", SANS, "500")


@org("Chez Nous Autres", "CZ", 97, 141, x1=290, head=None, digits="#1b2360", face="#eae6f0", hole=False)
def chez_nous(k):
    gr = "#176a4c"
    inside(k, path("M108 92 C130 80 150 84 170 82 C190 78 200 86 222 84 C246 80 262 86 300 82 L300 94 L108 96 Z", "#1f3a44") + path("M100 98 C140 90 220 92 300 88 L300 124 C260 116 220 128 180 120 C160 116 130 120 100 112 Z", "#2c8a7c") +
           path("M130 102 C160 98 200 106 240 100 M170 110 C200 106 240 114 290 106 M140 114 C160 112 180 116 200 116", "none", stroke="#9ad0c4", sw=1) + path("M4 88 L100 84 L100 98 L4 100 Z", "#5a8c80") +
           path("M6 50 C14 62 24 84 36 110 L40 146 L52 146 C50 120 40 92 26 74 C18 62 12 54 6 50 Z M48 146 C50 122 58 110 70 98 L100 90 L74 104 C62 116 56 132 56 146 Z", gr, stroke="#0f4a34", sw=.8))
    slots(k)
    k.add(g(m.iris_bloom("#241f40", "#5a5290"), 22, 48, 1.02))
    script_e(k)
    k.over(lab(97, 119, "la glaie bleue", 10.4, "#2a2148", 54, HAND, "700"))
    words(k, "Chez nous autres", 138, 19, 139, 140, "#1b1c40", OLDSERIF)


def script_e(k, fill=RED):
    """"Louisiane": the state's brush word with an e for its last letter."""
    import la as frame
    old = frame._SCRIPT
    cut = old.index("M208.6 16 C202.6")
    frame._SCRIPT = old[:cut] + "M196 25.4 C202 24.6 208.4 21.6 208.6 18.2 C208.4 15.4 202 17 198 22 C194.6 26.6 195 31 200 31 C205 30.6 210 27.4 214 23.6 M126 13.6 L128 11.6 M146.2 11.6 L148.4 9.8"
    try:
        script(k, fill)
    finally:
        frame._SCRIPT = old


@org("Child Safety", None, n=5, x0=100, x1=276, head="#c0561f", digits="#4a4430", edge="#6a6d78")
def child_safety(k):
    c = "#a8431c"
    k.add(rect(22, 43, 60, 63, "#fbf8f4", 12, stroke=c, sw=1.4), rect(26, 62, 25, 38, "none", 6, stroke=c, sw=1), circle(65, 52, 8.6, c), circle(38, 71, 6.2, c))
    k.add(path("M55 66 C56 62 60 62 65 62 C71 62 75 62 76 66 L79 92 L54 92 Z", c), path("M76 66 L56 90", "none", stroke="#fbf8f4", sw=2.6), path("M55 92 C60 89 74 89 79 93 C81 97 78 104 72 105 L55 105 Z", c), path("M55 98 C62 94 72 95 78 99 M66 97 L66 105", "none", stroke="#fbf8f4", sw=1.6),
          path("M31 90 L35 80 C37 79 39 79 41 80 L46 90 Z", c), path("M33 81 L38 88 L43 81 M38 88 L38 92", "none", stroke="#fbf8f4", sw=1.4), path("M25 104 C24 96 30 92 38 92 C46 92 52 96 51 104 C42 106 32 106 25 104 Z", c), path("M31 104 C29 97 34 96 35 104 M41 104 C42 96 47 97 45 104", "none", stroke="#fbf8f4", sw=1.4))
    words(k, "Think SAFE KIDS", 170, 19, 131, 149, "#4a4430", SANS, "600", style="italic")


@org("Choose Life", "CL", 103, 135, x1=278, digits="#33548c", edge="#7a94b4", ctop=43, cbot=108)
def choose_life(k):
    k.add(g(m.stork_heart(), 7, 45, .98))
    k.over(lab(154, 137, "Choose life", 24, "#1f3466", 142, HAND, "700"))


@org("Coastal Conservation", "CC", 88, 134, x1=284, face="#e6eaee", digits="#27356e", edge="#6a86b0", ctop=46, cbot=106)
def coastal(k):
    inside(k, rect(0, 0, 70, 150, k.lin([(0, "#8fb4e0"), (.5, "#7aa2d6"), (.52, "#4a72b8"), (1, "#3f66ac")])) + g(m.redfish_panel(), -1, 32, 1.02) + line(70, 0, 70, 150, "#f2f4f8", 1))
    slots(k)
    words(k, "COASTAL CONSERVATION ASSN", 144, 15.6, 136, 146, "#27356e", CONDENSED)


@org("Delta Waterfowl", "WF", 100, 138, x1=284, head="#33383c", digits="#474b4d", edge="#6a7078", ctop=52, cbot=116, cw=28)
def delta_waterfowl(k):
    c, bl = "#3d4344", "#3f6cc0"
    k.add(path("M43 49 L30 72 M43 49 L63 91 C54 86 44 86 34 90 C28 92 26 90 24 88", "none", stroke=bl, sw=2.6, join="round"), g(m.duck_flight(c), 12, 42, 1.0))
    k.over(lab(46, 107, "DELTA", 15, c, 46, OLDSERIF, "500"), lab(46, 117, "WATERFOWL", 7.4, c, 47, OLDSERIF, "500"))
    words(k, "THE DUCK HUNTERS ORGANIZATION", 156, 13.6, 136, 152, c, CONDENSED, "700", style="italic")


@la("Down Syndrome Awareness")
def down_syndrome(k):
    k.face = k.lin([(0, "#a9d2ec"), (.35, "#6db0dd"), (.75, "#2f79b8"), (1, "#1c62a4")])
    rim(k, "#f4f8fb", 1.6, 5)
    k.over(lab(150, 31, "Louisiana", 24, "#c8431f", 121, "'Brush Script MT','Segoe Script',cursive", "400"))
    slots(k)
    ink, y = "#101216", "#f5e93a"
    k.add(path("M39 40 C34 52 30 62 28 70 L27 74 C24 82 20 90 13 97 L11 96 C15 90 18 82 21 75 C22 70 24 66 27 62 C31 54 35 46 37 40 Z", ink), circle(22.6, 63, 3.5, ink), path("M21 72 C25 68 29 70 29 76 C28 84 30 92 34 100 L33 112 C28 102 26 96 25 92 C24 104 20 118 15 128 C16 114 19 98 20 86 Z", ink))
    for x, yy, r, a in ((55, 37, 9, 12), (43, 48, 4.6, 8), (30, 38, 3.6, -6), (40, 63, 4, 10), (42, 32, 2, 0)):
        k.add(g(star(0, 0, r, y, .42) + (path(f"M{r * .1:.1f} {r * .5:.1f} L{r * .75:.1f} {r * 1.7:.1f} L{r * .5:.1f} {r * .3:.1f} Z", y) if r > 3 else ""), x, yy, rotate=a))
    k.add(circle(54, 58, .9, y))
    for i, ch in enumerate("DO"):
        k.over(lab(87, 72 + i * 32, ch, 34, "#f6f8fa", 23, SANS, "500"))
    k.over(lab(196, 106, k.number(4), 84, "#f8fafc", 180, "'Arial Narrow',Arial,Helvetica,sans-serif", "700"), lab(151, 134.6, "Down Syndrome Awareness", 13.6, "#f6f8fa", 162, SANS, "600"))


@org("Ducks Unlimited", None, n=5, x0=101, x1=280, head="#c0561f", digits="#34382a", edge="#6a6d78")
def ducks_unlimited(k):
    k.add(g(m.duck_line(), 13, 48, 1.02))
    words(k, "DUCKS UNLIMITED", 150, 18, 138, 148, "#4a4d5c", OLDSERIF, "700")


@org("Educator", "ED", 119, 152, 3, x1=264, digits="#2c3f74", edge="#7a94b4", hole=False)
def educator(k):
    n = "#26365e"
    rays = "".join(path(f"M{58 + i * 5} 4 C{72 + i * 4} {20 + i * 3} {80 + i * 3} {44 + i * 3} {82 + i * 2} {84}", "none", stroke=n, sw=2.4) for i in range(4))
    import random
    r = random.Random(6)
    fizz = "".join(f"M{x:.1f} {y:.1f} l{r.uniform(-3, 3):.1f} {r.uniform(1.5, 4):.1f}" for x, y in ((r.uniform(7, 74), r.uniform(8, 116)) for _ in range(190)) if x < 62 or y < 60)
    inside(k, path(fizz, "none", stroke="#6a7088", sw=.6) + rays)
    slots(k)
    k.add(path("M10 98 L40 88 L78 96 L78 104 L50 116 L10 110 Z", n, stroke=BLK, sw=.8), path("M12 100 L50 108 L50 114 L12 108 Z", "#f4f2ea", stroke=BLK, sw=.5), path("M14 103 L49 110.4 M14 105.4 L49 112.4", "none", stroke="#9a9488", sw=.5),
          path("M26 86 L50 80 L74 86 L74 92 L52 100 L26 92 Z", "#a83a20", stroke=BLK, sw=.8), path("M28 88 L52 94 L52 98 L28 92 Z", "#f4f2ea", stroke=BLK, sw=.4), path("M22 76 L50 68 L66 74 L66 80 L42 88 L22 82 Z", "#eec630", stroke=BLK, sw=.8), path("M24 78 L42 83 L42 86 L24 81 Z", "#fbf7e6", stroke=BLK, sw=.4),
          g(m.apple("#c23418", "#f0b0a0"), 24, 34, 1.66), star(36, 62, 3.6, "#fff"), star(49, 63, 5, "#fff"), star(75, 108, 18, "#fafbfd", .4, stroke=n, sw=1.2), star(80, 70, 5, "#fff", stroke=n, sw=.6), star(86, 44, 4, "#fff", stroke=n, sw=.6))
    k.over(lab(151, 139.6, "EDUCATOR", 18, "#33426c", 146, OLDSERIF, "700"))


@org("Emergency Medical Technician", None, n=5, x0=103, x1=286, digits="#33395e", edge="#7a8094")
def emt(k):
    k.add(g(m.star_of_life(), 18, 28, 1.06))
    words(k, "EMERGENCY  MEDICAL  TECHNICIAN", 256, 15, 122, 148, "#3a4060", "'Apple Chancery','Lucida Calligraphy',Georgia,serif", "500", style="italic")


@org("Endangered Species", "ES", 91, 113, x1=266, face="#d3d3dc", head="#a51d2a", digits="#1f2a6c", edge="#27356e", mark=False, hole=False, cw=25, ctop=46, cbot=114)
def endangered(k):
    import random
    r = random.Random(2)
    blades = "".join(f"M{x:.1f} 104 q{r.uniform(-1, 1):.1f} {-r.uniform(14, 26):.1f} {r.uniform(-3, 3):.1f} {-r.uniform(30, 52):.1f}" for x in (i * 1.55 for i in range(194)))
    waves = "".join(f"M{x} {y} q4 -2 8 0" for x, y in ((90, 124), (130, 119), (180, 122), (220, 118), (250, 126), (270, 120), (60, 138), (260, 140)))
    inside(k, path("M0 74 C60 68 200 66 300 72 L300 116 L0 116 Z", "#3f8a5c") + path(blades, "none", stroke="#2f7a4c", sw=1.1) + path("M0 108 C60 102 90 114 140 108 C190 104 240 112 300 106 L300 150 L0 150 Z", "#2c4a96") + path(waves, "none", stroke="#6a8cc8", sw=.8) +
           path("M2 14 C10 8 24 12 34 13 C42 14 44 18 34 20 C24 24 10 26 2 21 Z", "#a9aab4"))
    slots(k, "#eeeef4", "#8a8c9a")
    k.add(g(m.crane(), 0, 21, 1.06), em.ellipse(35, 130, 11, 2.6, "none", stroke="#c9d6ee", sw=.8), em.ellipse(46, 130, 9, 2.2, "none", stroke="#c9d6ee", sw=.7))
    k.over(lab(147, 138, "SUPPORT ENDANGERED SPECIES", 15.4, "#15173c", 163, CONDENSED, "800"))


@la("Environmental Education")
def environmental(k):
    n = "#1b1f3a"
    k.face = k.lin([(0, "#4aa2e0"), (.6, "#8cc6ee"), (1, "#bfe0f6")])
    rim(k, "#8a94a8", 1.4)
    inside(k, path("M0 98 C10 90 24 98 36 94 C50 88 66 96 80 90 C100 82 120 92 140 86 C160 80 180 90 198 80 C204 66 214 62 222 64 C222 46 238 36 252 42 C268 36 280 50 276 64 C286 66 292 74 288 84 L300 86 L300 118 L0 118 Z", "#fdfdfe") +
           rect(0, 112, 300, 38, "#2f72c0") + path("M10 128 q6 -2 12 0 M60 140 q6 -2 12 0 M120 143 q6 -2 12 0 M200 130 q6 -2 12 0", "none", stroke="#7ab0e4", sw=.9))
    k.over(lab(151, 32, "Louisiana", 27, "#15233e", 156, CURSIVE, "700"))
    slots(k)
    k.add(g(m.pelican_post(), 226, 34, 1.02))
    for x, y, w_ in ((270, 42, 15), (262, 60, 13), (218, 84, 13)):
        k.add(g(m.gull("#2a3550", w_), x, y))
    code(k, "EE", 32, 24, 41, 104, BLK)
    num(k, 4, 67, 214, 46, 62, BLK)
    k.over(lab(120, 126, "OUR ENVIRONMENT ••• OUR FUTURE", 17, n, 211, CONDENSED, "800"))


@org("Family of Officer Killed", "PD", 104, 134, x1=280, digits="#33548c", edge="#8a9cc4")
def officer_killed(k):
    c = "#33549a"
    k.add(g(b.police_shield(c), 29, 46, 1.3), g(b.sheriff_star(c), 66, 77, 1.24), boot(10, 78, 1.0, c, c, .6), circle(21, 89, 5.4, "#f4f5f8"), star(21, 89.2, 4.2, c), rect(13, 100.4, 28, 4.2, "#f4f5f8", 1), lab(27, 103.6, "STATE POLICE", 3, c, 24))
    caps_words(k, "Gone But Not Forgotten", 71, 137, 157, 16, 13, "#3f5078")


def caps_words(k, body, x0, y, w, big, small, fill, family=OLDSERIF, weight="700"):
    """Small capitals: each word's first letter larger than the rest, w wide."""
    from lettering import width
    parts = []
    for word in body.split():
        parts += [(word[0], big), (word[1:].upper(), small), (None, small)]
    parts.pop()
    ws = [width(t, s) if t else s * .34 for t, s in parts]
    f = w / sum(ws)
    x = x0
    for (t, s), u in zip(parts, ws):
        if t:
            k.over(lab(x + u * f / 2, y, t, s, fill, u * f, family, weight))
        x += u * f


@la("Feeding Hope")
def feeding_hope(k):
    c = "#b8733f"
    k.face = "#dcd8e4"
    rim(k, "#1f4a3a", 1.8)
    inside(k, path("M0 124 C90 114 210 114 300 124 L300 150 L0 150 Z", "#26664c"))
    k.over(lab(150, 32, "Louisiana", 27, c, 156, SANS, "800"))
    slots(k)
    k.add(g(m.wheat(c, 6), 4, 46, 1.14), g(m.utensils(c), 27, 37, 1.08), g(m.wheat(c, 6), 293, 37, -1.36, sy=1.36))
    code(k, "FH", 88, 25, 43, 108, BLK)
    num(k, 4, 118, 266, 45, 62, BLK)
    k.over(lab(149, 133, "Solving Hunger...Feeding Hope", 14.6, "#e8ece4", 160, CONDENSED, "600"))


@la("Girl Scout")
def girl_scout(k):
    gr = "#128a3e"
    bands(k, "#17181a", (35, gr))
    rim(k, "#6a6d74", 1.2)
    script(k, "#f4f6f4", 146, 28, .92, 3)
    slots(k)
    k.add(g(m.trefoil(gr), 4, 51, 1.13))
    code(k, "GS", 87, 19, 46, 108, "#f4f6f4", "800", 5, CONDENSED)
    num(k, 4, 133, 278, 42, 62, "#f6f6f8")
    k.over(lab(150, 126, "GIRL SCOUTS", 13.6, "#f4f6f4", 98, SANS, "600"), lab(150, 138, "Making the world a better place.", 9.6, "#f4f6f4", 128, SANS, "700"))
    k.add(g(m.trefoil(gr), 74, 131.4, .15), g(m.trefoil(gr), 217, 131.4, .15))


@org("Helping Schools", "BK", 25, 58, x1=206, digits="#33548c", edge="#7a94b4", cw=23, ctop=43, cbot=106)
def helping_schools(k):
    k.add(g(m.apple(), 235, 41, 1.02), m.book(214, 66, 56, 8, "#d8b03a"), m.book(213, 74.6, 71, 9, "#b8322f"), m.book(214, 84, 69, 10, "#2c6a62"), m.book(213, 94.4, 73, 11, "#2c4a8c"))
    words(k, "HELPING SCHOOLS", 152, 18, 137, 149, "#4a4f66", OLDSERIF, "600")


@org("Save the Honey Bee", "HB", 100, 129, x1=276, face="#c9c6d2", digits="#2c2b30", edge=BLK, cw=23)
def honey_bee(k):
    gold, dk = "#c99a4a", "#2a2016"
    k.add(boot(7, 39, 1.92, gold, dk, 1.8))
    cid = k.id("hc")
    import la as frame
    k.defs.append(f'<clipPath id="{cid}"><path transform="translate(7 39) scale(1.92)" d="{frame._BOOT}"/></clipPath>')
    k.add(f'<g clip-path="url(#{cid})">' + "".join(poly([(6 + c * 5 + (r % 2) * 2.5 + 2 * math.cos(math.radians(a)), 40 + r * 4.3 + 2 * math.sin(math.radians(a))) for a in range(30, 390, 60)], "#ead6a6") for r in range(18) for c in range(17)) + "</g>", boot(7, 39, 1.92, "none", dk, 1.8))
    k.add(path("M2 44 L8 50 L4 56 L14 55 C30 46 44 44 60 45 L66 41 L63 36 L60 34 C40 34 22 36 8 42 Z", "#d8b064", stroke=dk, sw=.9), g(lab(0, 0, "APIS MELLIFERA", 7.4, dk, 46, OLDSERIF), 34, 46.4, rotate=-9))
    k.add(g(m.honeybee(), 9, 52, .92), *(g(m.bee_side(), x, y, .98) for x, y in ((232, 26), (252, 14), (268, 25))))
    caps_words(k, "Save The Honey Bee", 71, 137, 157, 18.4, 14, BLK)


@la("Human Jukebox")
def human_jukebox(k):
    n, gold = "#23376e", "#d9a25c"
    k.face = "#f3f5fa"
    rim(k, "#2a3a6a", 1.6)
    inside(k, path("M0 0 L300 0 L300 34 C210 38 100 50 0 84 Z", n) + path("M0 84 C100 50 210 38 300 34 L300 38 C210 42 104 56 0 91 Z", gold))
    import dies
    k.over(dies.fit("LOUISIANA", 71, 231, 10, 15, 2.5, "#f2f4f8", .9))
    slots(k, BLK, "#4a4c54")
    k.add(poly([(28, 74), (36, 68), (36, 46), (54, 40), (78, 40), (90, 46), (92, 68), (104, 74), (98, 104), (64, 120), (30, 104)], n, stroke=gold, sw=1.8), circle(62, 58, 11, "#f2f4f8", stroke=n, sw=1.2), circle(62, 62, 6, gold, stroke=n, sw=.9))
    for x, s in ((46, 1), (78, -1)):
        k.add(g(path("M0 30 C-2 20 -4 8 -8 -6 C2 2 10 14 6 26 C8 16 2 10 -2 8 L4 34 C4 40 -4 40 -5 35 C-5 32 -3 30 0 30 Z", "#f2f4f8", stroke=n, sw=1.2, join="round"), x, 28, s * .96, sy=.96))
    k.add(path("M12 84 L18 74 C40 64 88 64 110 74 L116 84 L106 86 C84 78 44 78 22 86 Z", n, stroke=gold, sw=1.6, join="round"), path("M26 104 L30 84 C48 78 80 78 98 84 L102 104 L84 104 L64 118 L44 104 Z", n, stroke=gold, sw=1.6, join="round"))
    k.over(lab(64, 80, "HUMAN", 10.4, "#f4ead6", 62, SANS, "800"), lab(64, 100, "JUKEBOX", 14, "#f2f4f8", 56, "Impact,'Arial Narrow',sans-serif", "700"), lab(64, 111, "SUBR", 5.6, gold, 13))
    num(k, 4, 135, 283, 44, 62, n)
    k.over(lab(17, 127, "SU", 14, "#2f5ca8", 20, SANS, "900", style="italic"), lab(43, 124, "PPORTER", 6, "#3a4a70", 30, SANS, "700"), lab(147, 126.6, "SOUTHERN UNIVERSITY MARCHING BAND", 7.6, "#3a4a70", 154, SANS, "700"), lab(148, 134.6, "OFTEN IMITATED, NEVER DUPLICATED", 4.8, "#3a4a70", 104, SANS, "700"))


@org("Hunters for the Hungry", "HH", 113, 129, x1=278, face="#d9e2e6", head=BLK, digits="#c4242e", edge="#c4242e", hole=False, cw=20)
def hunters(k):
    slots(k, BLK, "#4a4c54")
    r, ink = "#c22a30", "#1a1a1d"
    k.add(circle(56, 75, 39.6, "#d9e2e6", stroke=ink, sw=1), circle(56, 75, 38, r, stroke=ink, sw=.8), circle(56, 74, 28.4, "#e6ecee", stroke=ink, sw=1), ins.arc_text("HUNTERS FOR THE HUNGRY", 30.6, 0, 7, ink, span=184, cx=56, cy=75))
    # two hunters, one carrying the game bag, by the tree line
    cid = k.id("hh")
    k.defs.append(f'<clipPath id="{cid}"><circle cx="56" cy="74" r="28"/></clipPath>')
    k.add(f'<g clip-path="url(#{cid})">' + em.treeline(26, 88, 72, 12, "#8a9094", 9) + path("M20 80 C40 74 70 78 90 74 L90 104 L20 104 Z", "#9aa2a4") + path("M44 104 L45 82 C40 80 39 74 42 68 C40 62 44 56 49 57 L51 58 C54 62 53 65 51 67 C57 70 58 76 56 82 L56 104 Z M41 60 L53 58 L52 55 L43 55 Z", ink) +
          path("M62 104 L63 84 C58 80 59 72 63 69 C61 64 64 59 69 60 C74 61 75 66 72 69 C78 72 79 80 76 86 L77 104 Z M60 63 L75 63 L73 58 L63 58 Z", "#3a3c40") + path("M52 72 L66 50 M53 74 L68 51", "none", stroke=ink, sw=1.6) + path("M27 98 C30 90 38 88 44 92 L46 100 Z", "#5a5c60") + "</g>")
    k.add(path("M8 106 L16 100 L14 94 C36 84 76 84 98 94 L96 100 L104 106 L94 106 C76 96 36 96 18 106 Z", ink, stroke="#e6ecee", sw=.8), ins.arc_text("SPORTSMEN FEEDING PEOPLE", 118, 0, 5.4, "#f0f2f4", span=34, cx=56, cy=211), lab(56, 110, "SHARE", 6.4, ink, 22, OLDSERIF, "800"))
    words(k, "HUNTERS FOR THE HUNGRY", 150, 13.6, 136, 152, "#2c6a5c", SANS, "500")


@org("I'm Cajun", None, n=5, x0=98, x1=284, face="#d3cfe2", head="#a51d2a", digits=BLK, edge=BLK)
def cajun(k):
    r, bk = "#a8202c", "#16110f"
    # a fleur-de-lis whose top petal is a crawfish, with an accordion for its band
    k.add(fleur(44, 82, 82, bk, r, 1.1), path("M44 27 C52 38 56 48 53 56 C52 62 48 64 44 64 C40 64 36 62 35 56 C32 48 36 38 44 27 Z", r, stroke=bk, sw=1.1), path("M44 32 L44 60 M38 48 C42 50 46 50 50 48 M37 54 C42 56 46 56 51 54", "none", stroke=bk, sw=1), circle(40, 42, 1.4, bk), circle(48, 42, 1.4, bk),
          path("M40 36 C36 30 32 28 26 28 M48 36 C52 30 56 26 62 25", "none", stroke=bk, sw=.9))
    claw = "M0 0 C-6 -6 -12 -10 -18 -14 L-26 -28 C-21 -26 -19 -22 -17 -18 L-15 -29 C-10 -22 -10 -16 -13 -13 C-7 -9 0 -6 3 -4 Z"
    k.add(g(path(claw, r, stroke=bk, sw=1), 37, 56), g(path(claw, r, stroke=bk, sw=1), 51, 56, -1, sy=1))
    k.add(rect(25, 70, 7, 32, "#efe9dc", 1, stroke=bk, sw=.9), rect(56, 70, 7, 32, "#efe9dc", 1, stroke=bk, sw=.9), "".join(path(f"M{32 + i * 4} 70 L{34 + i * 4} 73 L{34 + i * 4} 99 L{32 + i * 4} 102 L{36 + i * 4} 102 L{36 + i * 4} 70 Z", "#b59a5e" if i % 2 else "#d8c48c", stroke=bk, sw=.6) for i in range(6)),
          "".join(circle(28.5, 75 + i * 5.4, 1.5, bk) + circle(59.5, 75 + i * 5.4, 1.5, bk) for i in range(5)))
    k.over(lab(148, 136.6, "I'm Cajun ... and Proud!", 18, "#a8202c", 153, HAND, "800"))


@org("I'm Creole ... and Proud!", "CI", 109, 134, x1=284, face="#dfdadd", head=None, digits="#2b2628", edge="#4a2226", mark=False, hole=False, cw=28, ctop=46, cbot=110)
def creole(k):
    r, gr, br = "#c42a2c", "#1f7a4e", "#4e2224"
    inside(k, path("M0 0 L300 0 L300 32 C200 24 100 34 0 80 Z", br) + path("M0 80 C100 34 200 24 300 32 L300 37 C200 30 104 42 0 92 Z", r))
    slots(k)
    script(k, "#ece6e8", 150, 30, .82, 2.8)
    k.add(star(50, 80, 40, gr, .93, points=36), circle(50, 80, 33.4, br, stroke="#ece6e8", sw=2.2), fleur(50, 44, 24, r, "#ece6e8", 1.6))
    k.add(g(rect(-13, -10, 26, 20, "#3f9a62", 1, stroke="#ece6e8", sw=.8) + "".join(rect(-11 + i * 5, -10, 1, 20, "#1f6a3e") for i in range(5)), 39, 62, rotate=-12), g(rect(-9, -11, 18, 22, "#d8625a", 1, stroke="#ece6e8", sw=.8) + "".join(rect(-7, -9 + i * 4, 14, 1.2, "#f2c4be") for i in range(5)), 63, 62, rotate=4),
          path("M76 52 C80 50 82 55 79 58 C82 60 79 64 76 62 L72 66 L72 54 Z", r, stroke="#ece6e8", sw=.7))
    k.add(path("M26 70 L74 70 L76 73 L72 75 C74 88 70 100 62 104 L38 104 C30 100 26 88 28 75 L24 73 Z", "#17171a", stroke="#ece6e8", sw=1), path("M27 77 C22 74 20 80 25 82 M73 77 C78 74 80 80 75 82", "none", stroke="#17171a", sw=2.2), path("M34 80 C33 88 35 95 38 99", "none", stroke="#c9c4c8", sw=1.8, cap="round"))
    k.add(path("M2 90 L14 90 L14 104 L2 104 L6 97 Z M98 90 L86 90 L86 104 L98 104 L94 97 Z", "#94181c"), rect(10, 87, 80, 13.4, r, stroke="#ece6e8", sw=.7), lab(50, 97, "CREOLE DE LA LOUISIANE", 8, "#f6f0f0", 72, SANS, "600"))
    k.over(lab(151, 136, "I'M CREOLE....AND PROUD!", 14.6, "#4a2024", 153, SANS, "600"))


@org("In God We Trust", "TG", 85, 140, x1=290, face="#e6eaee", digits="#2c4a80", edge="#6a86b0", ctop=48, cbot=112)
def in_god(k):
    k.add(ins_flag(9.6, 44, 60, 33), state_flag(9.6, 80, 60, 32, "#2c4480"))
    words(k, '"In God We Trust"', 184, 21, 138.6, 156, "#2c4a80", SANS, "700", style="italic")


@org("Jefferson Parish Bicentennial", "JP", 77, 111, x1=258, face="#dcdfe6", head=None, digits="#1c1d24", edge="#1f5a94", mark=False, hole=False, cw=22)
def jefferson(k):
    bl, r, o = "#1f5f9c", "#c42a34", "#d9962e"
    bands(k, "#dcdfe6", (36, bl), (116, bl))
    script(k, r, 148, 30, .9)
    slots(k, "#eef0f4", "#8a94a4")
    k.add(ins.arc_text("BICENTENNIAL", 27, 0, 5.6, r, span=120, cx=32, cy=76), path("M4 74 A28 25 0 0 1 60 74", "none", stroke=bl, sw=1.2), path("M4 78 A28 22 0 0 1 60 78", "none", stroke="#2c8a5e", sw=.9))
    k.over(lab(14, 90, "2", 32, bl, 15, OLDSERIF, "800"), lab(32, 90, "0", 32, bl, 18, OLDSERIF, "800"), lab(49.6, 90, "0", 32, bl, 18, OLDSERIF, "800"))
    k.add(path("M20 92 C22 82 28 78 36 76 C38 82 32 90 20 94 Z", r, stroke="#6a1218", sw=.6), path("M34 78 C38 72 34 66 34 62 C34 58 40 58 40 62", "none", stroke="#f4efe2", sw=2.6), path("M39 61 L47 68 L38 64 Z", "#e8b030"), path("M28 90 L27 96 M31 88 L31 95", "none", stroke="#3a2a1a", sw=.9))
    k.over(lab(33, 100, "JEFFERSON PARISH", 6.2, bl, 56, SANS, "800"), lab(33, 107, "1825-2025", 5.4, r, 30, SANS, "700"))
    k.over(lab(148, 131, "JEFFERSON PARISH", 13.4, o, 148, SANS, "800"), lab(149, 140.6, "1825-2025", 9, o, 57, SANS, "700"))


@org("Juneteenth", "JU", 96, 133, x1=284, face="#e2e0e2", head="#b8232c", digits="#1b1b1e", edge=BLK, cw=20, ctop=46, cbot=104)
def juneteenth(k):
    n, r = "#1b2d5c", "#c4202e"
    k.add(rect(12, 55, 72, 40, r), path("M12 55 L84 55 L84 80 C66 72 34 72 12 82 Z", n), star(48.6, 74, 16.4, "#f6f6f8", .72, points=12), star(48.6, 74, 13, n, .72, points=12), star(48.6, 74.4, 7, "#f6f6f8"), g(lab(0, 0, "June 19, 1865", 6, "#f6f6f8", 32, SANS, "700"), 80.4, 75, rotate=-90))
    k.over(lab(152, 125.6, "JUNETEENTH CELEBRATES OUR COMMON BOND OF FREEDOM", 8.4, "#b8232c", 190, SANS, "800"), lab(149, 137.6, "SOUTHWEST LOUISIANA JUNETEENTH", 9.4, n, 156, SANS, "800", style="italic"))


@org("Krewe of Nyx", "NX", 106, 133, x1=282, face="#fbfbfd", head="#ee7fae", digits="#484d4e", cfill="#7a4a8c", edge="#8a8c98", mark=False, hole=False, cw=20, ctop=46, cbot=106)
def nyx(k):
    p, v, gr, bk = "#ef8db6", "#7a4a8c", "#2f8a66", "#3a3040"
    slots(k, "#5a5c64", "#8a8c94")
    k.add(path("M52 40 C28 38 12 54 12 72 C12 92 30 106 54 104 C44 98 38 90 38 88 L30 88 C28 84 30 82 31 80 L26 78 C28 72 30 68 30 62 C32 50 40 42 52 40 Z", gr), "".join(circle(x, y, 1, "#fbfbfd") for x, y in ((22, 58), (18, 72), (22, 86), (32, 98), (30, 50), (42, 102))))
    k.add(path("M31 60 C30 68 28 72 26 77 L30 79 L29.6 83 L30.6 86 C32 91 38 90 42 92 C46 100 52 102 58 100 C52 92 56 84 58 76 C60 66 52 56 44 54 Z", "#fbfbfd", stroke="#c9b8d4", sw=.6), path("M29.6 83.4 L33.6 84.4", "none", stroke="#c8406a", sw=1.3),
          path("M29 68 C28 60 32 56 32 52 L38 58 L44 50 L48 58 C56 60 58 66 54 74 C50 78 44 78 40 72 C36 74 32 74 29 68 Z", v), path("M34 68 C37 65 41 66 43 69 C40 71 36 71 34 68 Z", "#fbfbfd"), path("M38 56 C36 48 40 42 46 44 C48 38 54 42 53 48 C58 52 54 60 50 64 C50 58 46 54 38 56 Z", p))
    curls = (("M52 60 C62 50 72 54 70 64 C69 72 58 70 58 80 C58 92 74 96 78 86", v), ("M56 56 C64 44 80 50 78 64 C76 76 64 78 66 90 C68 100 82 100 84 92", p), ("M54 70 C64 72 66 84 58 92 C52 98 58 106 66 102", v), ("M60 58 C72 60 82 72 74 82", gr),
             ("M78 60 C86 54 90 46 84 44 C80 43 79 49 83 50", p), ("M76 80 C84 74 96 76 94 86 C92 94 80 92 80 84", p), ("M70 96 C78 100 80 108 74 110 C70 111 69 106 73 105", gr))
    k.add("".join(path(d, "none", stroke=c, sw=1.5, cap="round") for d, c in curls), fleur(84, 60, 9, v), fleur(82, 40, 9, p), fleur(88, 84, 9, p), fleur(52, 109, 9, p), fleur(68, 110, 8, v), fleur(66, 74, 8, v))
    for x0, x1 in ((4, 90), (211, 296)):
        k.add(rect(x0, 118, x1 - x0, 9.6, p), rect(x0, 121, x1 - x0, 3, bk))
    k.over(lab(150.6, 129, "KREWE OF NYX", 17.6, p, 118, SANS, "900"))


@org("LA Cattlemen Association", "BF", 104, 135, x1=276, face="#d8d1c2", head=None, digits="#2c2824", edge="#8a7a6c", mark=False, cw=22, ctop=46, cbot=108)
def cattlemen(k):
    r, dk = "#8c2430", "#2a1c18"
    k.over(lab(150, 27, "LOUISIANA", 23, r, 141, SLABF, "900"))
    k.add(boot(14, 37, 1.74, r, "#4a2024", 1.6))
    k.add(path("M36 48 C32 45 24 46 18 40 C19 48 25 52 32 52 L33 58 C35 64 34 68 36 71 L42 71 C44 68 43 64 45 58 L46 52 C50 52 54 48 54 42 C50 46 46 45 42 48 Z", "#ecdcd0"), circle(36, 55, 1.4, r), circle(42, 55, 1.4, r), path("M37.6 68 L40.4 68", "none", stroke=r, sw=1))
    for i, (t, x, w_) in enumerate((("LOUISIANA", 40, 34), ("CATTLEMEN'S", 48, 46), ("ASSN.", 61, 19))):
        k.over(lab(x, 81 + i * 7, t, 6.6, "#f0e4da", w_, SANS, "700", style="italic"))
    k.over(lab(48, 117, "CONTINUING", 11, dk, 68, SLABF, "900"), lab(48, 128, "THE LEGACY", 11, dk, 69, SLABF, "900"), lab(151, 139, "LCA • BEEF", 17.6, r, 118, SLABF, "900"))


@la("Louisiana The Energy State")
def energy_state(k):
    n = "#1f3478"
    k.face = "#f7f9fc"
    rim(k, n, 1.8)
    # the far plant, then two pumping units over a navy ground
    gy = "#b9bfca"
    plant = "M205 118 L205 96 L209 96 L209 100 L214 100 L214 84 L217 84 L217 100 L224 100 L224 92 L232 92 L232 100 L238 100 L238 70 L242 70 L242 98 L250 98 L250 54 L255 54 L255 96 L262 96 L262 60 L265 60 L265 98 L272 98 L272 88 L278 88 L278 100 L290 100 L290 118 Z"
    jack = lambda s, x, y, sx=1: g(path("M-4 -2 L42 -20 L42 -26 C50 -34 62 -26 64 0 L60 2 C58 -8 56 -12 50 -14 L46 -12 L-2 8 Z", n) + path("M61 0 L61 66", "none", stroke=n, sw=1.2) + path("M6 0 L-12 66 M12 0 L30 66 M5 14 L18 14 M1 30 L22 30 M-4 46 L26 46 M5 14 L22 30 M18 14 L1 30 M1 30 L26 46 M22 30 L-4 46 M-4 46 L30 66 M26 46 L-10 66", "none", stroke=n, sw=2.2), x, y, sx * s, sy=s)
    inside(k, path(plant, gy) + "".join(line(x, y, x, 118, "#d4d8e0", .8) for x, y in ((240, 72), (252.6, 56), (263.6, 62))) + jack(.96, 8, 46) + jack(.62, 78, 74, -1) + rect(70, 102, 34, 12, n, 3) + path("M66 114 C70 100 82 96 92 100 L104 106 L108 114 Z", n) + rect(0, 114, 300, 36, n))
    slots(k, BLK, "#5a5e6a")
    script(k, "#c8202e", 160, 30, .92)
    code(k, "OG", 107, 23, 44, 100, "#26345e")
    num(k, 4, 131, 276, 45, 62, "#1f3478")
    k.over(lab(149, 135, "THE ENERGY STATE", 15.6, "#f4f6fa", 149, SANS, "800"))


@org("Laissez Les Arts Rouler", "LR", 85, 118, x1=274, face="#63b0ae", head=None, digits="#121a1c", edge="#2f6a6a", mark=False, cw=25, ctop=42, cbot=104)
def laissez(k):
    o, w, dk, br = "#d9862c", "#f2efe6", "#3a2418", "#b0522a"
    script(k, "#22383c", 142, 34, .5, 1.8)
    # a heron put together from horns, sticks and fiddle parts
    k.add(path("M12 46 C16 36 28 34 34 40 C40 46 30 54 30 60 C32 66 42 66 45 74 C46 84 36 94 26 100 L16 98 C24 90 32 84 32 78 C28 74 20 72 19 62 C18 54 24 50 22 46 C18 46 14 50 10 56 Z", w, stroke=dk, sw=1),
          path("M30 40 L58 64 L56 66 L28 46 Z M28 47 L52 68 L50 70 L26 50 Z", o, stroke=dk, sw=.7), path("M4 60 C10 48 18 38 28 34 L26 40 C20 44 14 52 8 62 Z", o, stroke=dk, sw=.7), circle(31, 42.6, 1.6, dk),
          path("M2 92 C2 78 14 70 30 74 C36 80 32 92 22 100 C14 104 4 102 2 92 Z", o, stroke=dk, sw=.9), "".join(line(8 + i * 4, 76 + abs(3 - i), 8 + i * 4, 99, br, 1.2) for i in range(6)), path("M4 86 L31 82 M4 93 L28 91", "none", stroke="#e8c23a", sw=1.6),
          path("M10 100 L7 138 M16 102 L14 138 M22 100 L23 138 M27 98 L30 136", "none", stroke=br, sw=2.4), path("M10 100 L7 138 M22 100 L23 138", "none", stroke="#e8c23a", sw=.8), path("M1 138 L10 134 L9 141 Z M18 141 L27 134 L30 141 Z", o, stroke=dk, sw=.6), path("M2 32 L4 24 L8 30 L11 22 L14 30 L19 26 L18 36 L3 38 Z", "#e8b82e", stroke=dk, sw=.7))
    k.add(path("M43 16 L47 44", "none", stroke=dk, sw=1.2), path("M43 16 C58 22 78 10 95 15 L90 22 L97 28 C80 26 62 38 46 33 Z", w, stroke=dk, sw=.8), g(lab(0, 0, "LAISSEZ LES", 7, dk, 40, HAND, "800") + lab(0, 7.6, "ARTS ROULER!", 7, dk, 42, HAND, "800"), 69, 21, rotate=-7))
    # fiddle, trumpet, notes
    k.add(g(path("M-1.4 -20 L1.4 -20 L1.6 -8 C8 -8 8 -2 5 1 C9 4 9 13 0 13 C-9 13 -9 4 -5 1 C-8 -2 -8 -8 -1.6 -8 Z", "#a8622a", stroke=dk, sw=.8) + path("M0 -20 L0 10 M-3.4 2 L-3 7 M3.4 2 L3 7", "none", stroke=dk, sw=.7), 44, 106, .96),
          g(path("M0 0 L26 -1 C32 -2 36 -5 40 -8 L42 8 C36 6 32 3 26 3 L0 3 Z M10 -5 L22 -5 L22 7 L10 7 Z", "#e0a03a", stroke=dk, sw=.8) + "".join(line(x, -8, x, 2, dk, 1.2) for x in (12, 16, 20)), 56, 120, .94), g(path("M0 -14 L2 -14 L3 2 L-1 2 Z", br, stroke=dk, sw=.6), 58, 100, rotate=14), g(path("M0 -14 L2 -14 L3 2 L-1 2 Z", o, stroke=dk, sw=.6), 64, 100, rotate=-10))
    for x, y in ((4, 74), (52, 86), (39, 34), (63, 76)):
        k.add(path(f"M{x} {y} L{x} {y - 8} L{x + 4} {y - 9.4} L{x + 4} {y - 1.6}", "none", stroke=dk, sw=.9), em.ellipse(x - 1.2, y, 1.6, 1.2, dk), em.ellipse(x + 2.8, y - 1.6, 1.6, 1.2, dk))


@org("Life Center Full Gospel", "BC", 113, 135, x1=290, face="#e6eaee", digits="#2c3f7c", edge="#6a86b0", ctop=44, cbot=108, cw=28)
def life_center(k):
    t, n = "#b69a63", "#27356e"
    k.add(circle(50, 78, 40, t, stroke=n, sw=1.3), circle(50, 78, 29.6, "#eef0f0", stroke="#f6f6f4", sw=1), path("M45 49 L55.6 49 L55.6 60 L45 60 Z M45 95 L56 95 L56 107 L45 107 Z M21.4 72 L32 72 L32 83 L21.4 83 Z M68 72 L78.6 72 L78.6 83 L68 83 Z", t))
    k.add(g(m.oak(t, "#eef0f0", t, w=46, h=36, hole="#eef0f0"), 27, 60), ring_words(50, 78, 40, "THE CHURCH OF LOVE, FAITH & COMPASSION", "LIFE CENTER", "#f6f3ea", 14, 236, 60, OLDSERIF, "700", .8))
    words(k, "Life Center Ministries", 159, 18.4, 137, 153, "#2c3f7c", OLDSERIF, "600", style="italic")


@org("Lions International", "LC", 109, 134, x1=282, head="#c0561f", digits="#44484a", edge="#6a6d78", ctop=45, cbot=106, cw=25)
def lions(k):
    y, dk = "#e6bb1c", "#33290c"
    k.add(path("M28 40 C38 32 62 32 72 40 L74 48 C84 50 89 60 90 72 L84 76 C84 82 80 86 76 88 L74 100 C62 108 38 108 26 100 L24 88 C20 86 16 82 16 76 L10 72 C11 60 16 50 26 48 Z", y, stroke=dk, sw=1.2, join="round"))
    prof = path("M30 44 C22 46 17 51 15 57 L9.4 64 C8.4 67 10.4 69 13 69 L18 69 L15.6 72.6 L20 74.4 L15.4 77 C15 81 18 84 22 85 L29 96 L36 90 L34 50 Z", y, stroke=dk, sw=1, join="round") + path("M17.6 59.4 L22 61 M24 50 C20 58 22 70 27 78 M28 48 C24 58 26 72 30 82 M11 66 L14 65", "none", stroke=dk, sw=1) + path("M18 69.4 L15.8 72.8 L20 74.4 L17 76.4 L23 76 L22 70 Z", "#a82a24", stroke=dk, sw=.4)
    k.add(prof, g(prof, 100, 0, -1, sy=1), circle(50, 70, 22, "#2c270c", stroke=y, sw=1.4), circle(50, 70, 24, "none", stroke=dk, sw=1), lab(50, 82, "L", 34, y, 21, OLDSERIF, "700"),
          ins.arc_text("LIONS", 28, 0, 9.6, dk, span=76, cx=50, cy=71), ins.arc_text("INTERNATIONAL", 27, 180, 6, dk, span=104, inside=True, cx=50, cy=70))
    k.over(lab(50, 121, "WE SERVE", 10.4, "#3f4446", 55, SANS, "700"), lab(149, 137, "LOUISIANA LIONS", 14.4, "#3f4446", 151, SANS, "700"))


@org("Louisiana Agriculture", "AG", 103, 135, x1=282, head="#c0561f", digits="#44484a", edge="#6a6d78", hole=False, ctop=48, cbot=112, cw=26)
def agriculture(k):
    inside(k, rect(0, 0, 62, 77, k.lin([(0, "#3f4a5c"), (1, "#b9c0cc")])) + star(18, 74, 20, "#e0a03a", .82, points=24) + circle(18, 74, 15.4, "#e8b04a") + path("M4 76 C24 72 44 76 58 88 L58 104 L4 104 Z", "#e8eee4") +
           "".join(path(f"M4 {80 + i * 5} C{18 + i * 3} {76 + i * 5} {34 + i * 3} {80 + i * 5} {48 + i * 2} {90 + i * 3}", "none", stroke="#4a8a3c" if i % 2 else "#2f6a2c", sw=2.6) for i in range(5)) + rect(4, 100, 58, 5, "#2a2c28"))
    slots(k)
    k.add(rect(30, 101, 52, 3.4, "#2a2c28", 1), g(m.tractor("#c2461f"), 30, 70, 1.0))
    words(k, "AGRICULTURE...GROWING OUR FUTURE", 224, 14.4, 129.6, 132, "#4a4d54", CONDENSED, "700", style="italic")
