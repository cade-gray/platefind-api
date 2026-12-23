"""Kentucky Special License Plates from Ducks Unlimited to Trucking: farm,
fire, police, health and trade groups. Shared marks (4-H clover, FFA seal,
fire cross, FOP star, Kappa crest) come from motifs.py, badges.py and greek.py."""

import math

import badges as bd
import greek as gk
import motifs as mo
from emblems import ellipse
from insignia import arc_text
from kit import OLDSERIF, SANS, SERIF, circle, g, line, path, poly, rect, star, text
from ky import COPPER, FUT, HAND, INK, WHITE, blob, clip, grass, ky_shape, lab, panel, pen, plate, sm, small_caps
from ky_special import CHANCERY, GROT

OPT = "Optima,Candara,'Gill Sans','Trebuchet MS',sans-serif"
ARIAL_BLACK = "'Arial Black'," + SANS


@plate("Ducks Unlimited", head="#0d5a3c", ink="#0d5a3c", sx=(94, 284))
def ducks_unlimited(k):
    tan = "#c9ac66"
    k.add(rect(9.4, 14, 64, 118, k.lin([(0, "#064172"), (.35, "#0a4576"), (.75, "#9db0ca"), (1, "#ffffff")])))
    k.add(path("M27 132 C20 112 23 90 38 84.6 C50 81 60 88 62.4 98 C70 104 80 107.6 87.6 109.6 C82 112 72 112.4 62 110 C52 106 40 110 39.6 117.6 C40 124 45 128 51.6 132 Z", WHITE))
    k.add(pen("24.6,132! 18,112 24,90 40,84 54,85.6 62,96 72,102.6 88,109.4! 80,112.6 68,111 62.6,107.6 48,108 39,112 39,120 46,129.6! 81,129.6!", tan, 3.6), pen("9.4,130.4 24,130.4", tan, 4))
    k.add(pen("50,91 56,91.6 61,97 60,104.6 62,107", tan, 1.5), circle(50, 91, 1.9, tan), path("M65.6 101.4 L68.6 103.4 L66 103.8 Z", tan))
    k.add(lab(41, 38.6, "DUCKS", 11, WHITE, 36, OLDSERIF, "400"), lab(41.4, 54.6, "UNLIMITED", 11, WHITE, 58, OLDSERIF, "400"))
    k.over(lab(150, 127, "CONSERVE WETLANDS", 13.4, "#0d5a3c", 148, SANS, "800"))


@plate("Emergency Management", head="#1452a5", sx=(99, 284))
def emergency_management(k):
    r, b = "#e8262d", "#1650a5"
    k.add(circle(50, 76, 41, WHITE, stroke=r, sw=2), circle(50, 76, 31, b, stroke=r, sw=2))
    k.add(clip(k, "M50 45.4 A30.6 30.6 0 1 1 49.9 45.4 Z", ky_shape(22, 54, 68, WHITE)))
    k.add(lab(50.6, 90, "EM", 27, WHITE, 42, ARIAL_BLACK, "900", style="italic", stroke=WHITE, sw=3), lab(50.6, 90, "EM", 27, r, 42, ARIAL_BLACK, "900", style="italic"))
    k.add(arc_text("EMERGENCY", 34, 0, 7.4, r, span=78, family=SANS, weight="900", cx=50, cy=76), arc_text("MANAGEMENT", 33.6, 180, 7, r, span=88, family=SANS, weight="900", inside=True, cx=50, cy=76))
    k.over(lab(150, 137, "EMERGENCY MANAGEMENT", 14.6, r, 133, GROT, "800"))


@plate("EMS Memorial", lambda k: k.lin([(0, "#ffffff"), (.72, "#ffffff"), (1, "#8f9cc2")]), "#125a84", sx=(94, 284))
def ems_memorial(k):
    b = "#0b5f8c"
    left = "M13 25.4 L44.6 11.4 L50.4 21.6 L41.4 17.6 L34.6 26 L39.6 31 C32 40 27 52 26 66 C26 80 31 92 40.4 102.6 C34 111 31 119 30 129 L20.4 128.6 L9.4 115 Z"
    right = "M41.4 17.6 L67.6 32.4 L72.4 115.4 L62.4 129.4 L30 129 C31 119 34 111 40.4 102.6 C50 91 55 78 56 66 C54 50 48 39 39.6 31 L34.6 26 Z"
    k.add(path(left, "#dcdcde", stroke=INK, sw=.9, join="round"), path(right, "#f7f7f8", stroke=INK, sw=.9, join="round"), path("M39.6 31 C32 40 27 52 26 66 C26 80 31 92 40.4 102.6 C50 91 55 78 56 66 C54 50 48 39 39.6 31 Z", WHITE, stroke=INK, sw=.8))
    v = clip(k, left, "".join(pen(p, c, w, opacity=.7) for p, c, w in (("16,30 20,36 18,46 24,50 22,60", "#8f8f96", .9), ("12,58 20,58 24,64 20,74 14,76", "#7d7d86", 1), ("28,28 26,36 32,38", "#8a8a92", .8), ("16,84 18,92 26,90 25,96 32,100 30,108", "#6f6f78", 1),
                                                                             ("12,106 18,104 24,110 20,118 26,124", "#8f8f96", .9), ("18,20 28,24 34,20", "#9a9aa2", .7), ("22,60 27,58", "#8f8f96", .7), ("10,96 16,98", "#9a9aa2", .7))))
    v += clip(k, right, "".join(pen(p, c, w, opacity=.7) for p, c, w in (("48,26 52,36 50,44 58,52", "#a4a4ac", .8), ("60,34 58,44 64,56 62,70 66,78", "#b0b0b8", .8), ("58,62 62,84 58,90 62,98", "#9a9aa2", .9), ("52,86 50,100 46,112 48,124", "#a8a8b0", .8),
                                                                         ("36,112 40,120 38,126", "#a0a0a8", .8), ("66,96 62,110 58,126", "#b4b4bc", .7))))
    k.add(v, circle(37.4, 65.4, 16.2, WHITE, stroke=INK, sw=.8), g(mo.star_of_life(b, WHITE), 37.4 - 36 * .375, 65.4 - 36 * .375, .375))
    k.over(lab(149, 134.6, "KENTUCKY EMS MEMORIAL", 13, b, 148, GROT, "800"))


@plate("Firefighters", "#050505", "#c4202f", sx=(94, 284), decal=False, decal_ink=WHITE)
def firefighters(k):
    grey = "#a7a8ac"
    k.add(panel(k, "".join(star(x, y, 5.6, grey) for x, y in ((17, 16.6), (35.4, 16.6), (53, 16.6), (26, 27.6), (43.6, 27.6), (14.6, 37.6), (33, 37.6), (50, 37.6), (23.4, 48.6), (41, 48.6), (246, 16), (264, 16), (282, 16), (237, 27), (255, 27), (273, 27)))))
    fade = k.lin([(0, "#b8b9bd"), (.5, "#8f9096"), (1, "#050505")], 0, 0, 1, 0)
    k.add(panel(k, path("M0 71 L46 74 L46 86 L0 81 Z", fade) + path("M0 94 L46 97 L46 108 L0 107 Z", fade) + path("M0 116 L80 121 L0 121 Z", grey)))
    k.add(panel(k, path("M0 121 L252 121 L252 137.6 L0 137.6 Z M284 121 L300 121 L300 137.6 L284 137.6 Z", "#c4202f")))
    n, r = "#2c2f8f", "#c8202f"
    # the badge: spread eagle on top, ribbon, red ring, clasped hands
    k.add(blob("61,36 55,34 48,39 43,50 39,62! 37,69! 42,70 40,86 42,98 47,107 54,111 61,112.6 68,111 75,107 80,98 82,86 80,70 85,69! 83,62 79,50 74,39 67,34", n, stroke=WHITE, sw=1.2))
    for s in (1, -1):
        k.add("".join(pen(" ".join(f"{61 + s * a},{76 + b}" for a, b in q), WHITE, .9) for q in (((4, -37), (8, -40), (13, -36), (17, -28)), ((5, -33), (10, -34), (15, -26), (18, -19)), ((6, -29), (11, -28), (16, -19), (19, -14)), ((6, -25), (11, -22), (13, -18)))))
    k.add(blob("60,40 63,40.6 65,43! 63,44 64,50 61,55 58,50 58.6,44", WHITE), path("M54 52 L68 52 L61 58 Z", WHITE))
    k.add(path("M37 66.6 C45 52 77 52 85 66.6 L80.6 73.6 C73 60.6 49 60.6 41.4 73.6 Z", WHITE, stroke=n, sw=.7), arc_text("ORGANIZED 1919", 25, 0, 4.6, r, span=80, family=SANS, weight="900", cx=61, cy=86.4))
    k.add(circle(61, 86, 20, r, stroke=WHITE, sw=1), circle(61, 84, 11.4, n, stroke=WHITE, sw=1), arc_text("KENTUCKY FIREFIGHTER’S ASSN", 14, 0, 4.5, WHITE, span=266, family=OLDSERIF, weight="800", cx=61, cy=85))
    for s in (1, -1):
        x = 61 + s * 4.4
        k.add(circle(x, 77.4, 1.9, WHITE), path(f"M{x - 2.4} 80 L{x + 2.4} 80 L{x + 2} 87 L{x + 2.2} 93.6 L{x + .3} 93.6 L{x} 88 L{x - .3} 93.6 L{x - 2.2} 93.6 L{x - 2} 87 Z", WHITE), line(x, 82, 61, 84.6, WHITE, 1.6))
    k.over(lab(150, 134.6, "FIREFIGHTER", 14.6, WHITE, 129, COPPER, "800"), rect(254, 120, 29, 19, "#050505"), *(text(268.4, 124.6 + i * 5.8, w, 4.7, WHITE, "800", SANS) for i, w in enumerate(("PLACE", "DECAL", "HERE"))))


@plate("Fraternal Order of Police", "#030303", "#134a9c", full=True, sx=(97, 284), decal_ink="#030303", sy=43, sh=60)
def fop(k):
    y, b = "#f6cf14", "#134a9c"
    k.add(rect(0, 132.4, 300, 3.4, b), circle(46, 78, 30.4, "none", stroke=y, sw=5), star(46, 80, 46, y, .4), path("M46 46 L53.6 70 L78 70 L58.6 85 L66 108 L46 94 L26 108 L33.4 85 L14 70 L38.4 70 Z", b))
    k.add(circle(46, 78.6, 17.4, WHITE), arc_text("JUS·FIDUS·LIBERTATUM", 13.4, 0, 3.1, "#8a7a2a", span=196, family=SANS, weight="700", cx=46, cy=79))
    k.add(path("M39 71 L39 68 L41 68 L41 69.4 L43.4 69.4 L43.4 67 L45 67 L45 69.4 L47 69.4 L47 67 L48.6 67 L48.6 69.4 L51 69.4 L51 68 L53 68 L53 71 L54.6 76 L54 86 C52 90 48 92 46 93.4 C44 92 40 90 38 86 L37.4 76 Z", y, stroke="#4a5a9a", sw=.7),
          "".join(rect(39.4 + i * 2.6, 81 + (i % 2) * 2.2, 2.4, 2.2, "#1a2a5a") for i in range(5)), circle(42.4, 76.4, 1.7, "#b9c6e6", stroke="#4a5a9a", sw=.5), circle(49.6, 76.4, 1.7, "#b9c6e6", stroke="#4a5a9a", sw=.5))
    k.add(text(46, 58.6, "O", 11, y, "800", SANS), g(text(0, 3.6, "F", 10, y, "800", SANS), 23.4, 73.4, 1, rotate=-70), g(text(0, 3.6, "P", 10, y, "800", SANS), 68.6, 73.4, 1, rotate=70))
    k.add(blob("27,96 32,95 36,98 34,103 28,102", WHITE, stroke="#8a93b4", sw=.6), blob("57,99 62,95 66,97 65,102 59,104", y, stroke="#8a6a10", sw=.6), pen("59,101 64,98", "#8a6a10", .5))
    k.over(lab(151, 129, "FRATERNAL ORDER OF POLICE", 10, y, 161, COPPER, "600"))


@plate("Friend of KY Agriculture", lambda k: k.lin([(0, "#cfe6f4"), (.35, "#f2f6ea"), (.6, "#e6dc9a"), (1, "#b7b64a")]), sx=(97, 284), decal_ink=WHITE, edge="#f8f6e4")
def friend_of_agriculture(k):
    k.add(panel(k, blob("0,58! 40,56 100,62 160,54 220,60 300,56! 300,150! 0,150!", "#c3d0b8") + blob("0,72! 60,68 130,72 200,66 300,74! 300,150! 0,150!", "#a9b98a") + blob("0,86! 70,80 150,84 230,80 300,88! 300,150! 0,150!", "#e2d180") +
                blob("0,100! 80,94 160,96 240,92 300,100! 300,150! 0,150!", "#c9b84f") + blob("0,116! 90,108 180,112 300,108! 300,150! 0,150!", "#a7a63e") + blob("60,128! 150,118 240,122 300,116! 300,150! 60,150!", "#d2b848", opacity=.7)))
    k.add(panel(k, mo.foliage(((0, 74, 60, 80, 16), (110, 70, 190, 75, 22), (200, 74, 290, 82, 24)), "#5f7a48", 4, (1.6, 4)) + mo.foliage(((0, 128, 74, 146, 34), (180, 98, 250, 106, 16), (270, 104, 300, 122, 14), (90, 100, 130, 104, 9)), "#4f6a34", 9, (2, 6)) +
                mo.foliage(((0, 134, 60, 148, 22), (276, 112, 300, 126, 9)), "#38522a", 12, (2, 5))))
    red, w = "#d8565f", "#f6eef0"
    k.add(panel(k, path("M150 0 C190 14 214 34 244 56 C262 68 282 72 300 68 L300 0 Z", w, opacity=.92) + "".join(path(f"M{158 + i * 25} 0 C{196 + i * 20} {16 - i * 2} {222 + i * 15} {36 - i * 6} {252 + i * 11} {56 - i * 9} C{268 + i * 8} {66 - i * 11} {286 + i * 4} {68 - i * 12} 300 {64 - i * 12.6}",
                                                                                                                             "none", stroke=red, sw=5, opacity=.85) for i in range(5)) + path("M238 0 C252 10 262 22 276 34 L300 24 L300 0 Z", "#34508f") + "".join(star(x, y, 3, WHITE, rot=20) for x, y in ((256, 10), (268, 8), (280, 7), (292, 6), (266, 18), (278, 17), (290, 16), (277, 27), (289, 25)))))
    # Kentucky Proud, in lettering with a swept ring and a bird
    k.add(pen("36,44 52,38 72,38 88,45 94,56 88,66 72,71", "#1c6b34", 2.2), pen("16,54 18,64 28,71 42,74 53,74.6", "#1d57a5", 2.2), pen("30,62! 24,57 22,50! 22,42", "#d42c38", 1.3), pen("26,60 21,54 19,47", "#d42c38", 1.2), pen("30,63! 27,54 30,47 35,47 37,53 33,51.6", "#d42c38", 1.4),
          pen("40,56 44,51 45.6,42", "#d42c38", 1.3), pen("38,58 46,54 48.6,46", "#d42c38", 1.2), pen("30,63 32,68", "#d42c38", 1.3))
    k.add(lab(62.6, 62, "Kentucky", 11.6, "#1d57a5", 52, SANS, "900"), lab(62, 70.4, "Proud", 10, "#1c6b34", 33, SANS, "900"))
    k.add(g(bd.corn_seal(gold="#f0c62c", ink="#1c3f7a"), 33, 99.4, .48), g(mo.clover(c="#2c9b5a"), 57.4, 79, .665))
    k.over(lab(151, 138, "Friend of KY Agriculture", 13, "#7a6a20", 143, SERIF, "700", style="italic", stroke="#8a7a30", sw=.9), lab(151, 138, "Friend of KY Agriculture", 13, WHITE, 143, SERIF, "700", style="italic"))


def note(x, y, s=1, two=False, c="#5cb4e4", ink="#12243c"):
    if two:
        return g(ellipse(-3.4, 3, 1.9, 1.4, c, rotate=-20, stroke=ink, sw=.5) + ellipse(3.2, 2, 1.9, 1.4, c, rotate=-20, stroke=ink, sw=.5) + path("M-1.8 2.8 L-1.8 -5 L4.8 -6 L4.8 1.8", "none", stroke=ink, sw=.8) + path("M-1.8 -5 L4.8 -6 L4.8 -3.8 L-1.8 -2.8 Z", c, stroke=ink, sw=.5), x, y, s)
    return g(ellipse(0, 3, 1.9, 1.4, c, rotate=-20, stroke=ink, sw=.5) + path("M1.7 2.8 L1.7 -6 C2 -3.6 5 -3 4.6 .4", "none", stroke=ink, sw=.8), x, y, s)


def team_kentucky(x, y, c, shape="#4aa8e0", bar=False):
    o = lab(x - 5, y - 6.4, "TEAM", 7, c, 19, FUT, "500") + ky_shape(x + 6.6, y - 12.6, 13, shape) + lab(x, y, "KENTUCKY", 7.2, c, 39, FUT, "800")
    return o + ("".join(rect(x - 17 + i * 6, y + 2, 6, .8, col) for i, col in enumerate(("#3f8f3a", "#8fb03a", "#e8c83a", "#e08a34", "#c84a34", "#7a3f8a"))) if bar else "")


@plate("Governor's Office of Music", lambda k: k.lin([(0, "#8cc6ee"), (.4, "#f6fbfe"), (.62, "#ffffff"), (1, "#8cc4ec")]), "#123f6b", ink="#123f6b", sx=(95, 284))
def office_of_music(k):
    ink = "#12243c"
    for i in range(5):
        d = i * 1.5
        k.add(pen(f"10,{31 + d * 1.6} 24,{23.4 + d} 44,{21 + d * 1.5} 66,{24 + d} {84 - d},{32 + d} {85 - d},46 72,{54 + d * .4} 50,{57 + d} 30,{62 + d} {19 + d * .8},74 22,{84 - d * .4} 32,{91 - d * .6} 50,{96 - d * .5} 62,{97 + d * .4} 66,104", ink, .55))
    k.add(pen("28,40 25,43 22,41 24,36 28,33 26,24 23,19 21,23 26,32 31,40 30,46 27,46", "#5cb4e4", 2) , pen("28,40 25,43 22,41 24,36 28,33 26,24 23,19 21,23 26,32 31,40 30,46 27,46", ink, .6))
    k.add(note(38, 25, 1.05, True), note(38, 41, .8, True), note(64, 24, 1), note(71, 38, 1, True), note(52, 36, 1), note(80, 36, .9), note(36, 60, 1.1, True), note(57, 57, 1.25, True), note(68, 60, .9, True), note(18, 71, 1), note(28, 68, .9), note(27, 87, .9, True), note(69, 89, .85, True), note(62, 92, .7))
    body = "35,74! 41,72.4 46,74 52,72.4 57.6,74! 60,79 59.4,85 61,92 64.6,100 65.4,110 62,118 54,123 45,124 36,123 28,118 25.6,110 26,101 30,92 33,84 32.4,79"
    d = sm(body)
    k.add(path(d, "#c7ab6c", stroke=ink, sw=.8), clip(k, d, blob("20,66! 62,66! 70,130! 34,130! 34,122 48,118 56,106 57,92 50,82 40,80 20,82!", "#58b2e6")), clip(k, d, "".join(line(20 + i * 2.2, 70, 20 + i * 2.2, 126, "#1c3a5a", .18) for i in range(22))))
    k.add(blob("51,84 58,84 59,92 57,100 48,99 48,95 53,92", "#123f6b"), circle(45, 89, 6.4, "#0f1c2c", stroke="#6b4a2a", sw=1.2), path("M41.8 32 L48.6 32 L49 90 L41.4 90 Z", "#4a3a34", stroke=ink, sw=.6))
    k.add("".join(line(41.6, y, 48.8, y, "#b9a58a", .4) for y in range(36, 84, 4)), "".join(line(42.8 + i * 1.05, 20, 42.6 + i * 1.1, 104, "#d8d8d8", .2) for i in range(5)))
    k.add(path("M41 18 L49.6 18 L49 31 L48.4 33 L42 33 L41.4 31 Z", "#58b2e6", stroke=ink, sw=.7), "".join(circle(x, y, .9, "#e8ecf0", stroke=ink, sw=.4) for x in (40.4, 50.2) for y in (21.4, 25.4, 29.4)), ky_shape(37, 102, 16, "#123f6b"))
    k.add(team_kentucky(36.4, 138, "#123f6b"))
    k.add(lab(267, 21.6, "GOVERNOR’S", 5.8, "#123f6b", 34, FUT, "500"), lab(263, 28.2, "OFFICE OF MUSIC", 5.8, "#123f6b", 55, FUT, "500"))
    k.over(lab(150, 133.6, "SOUNDS LIKE HOME", 13.4, "#123f6b", 145, FUT, "800"))


@plate("Governor's Office of Recreation", "#54684c", WHITE, sx=(98, 284))
def office_of_recreation(k):
    k.add(panel(k, "".join(pen(p, "#3f5139", .8) for p in ("96,20 110,40 104,60 120,76 112,96 126,110 120,146", "140,40 160,46 170,64 160,82 176,96 170,120 186,146", "200,6 196,30 214,44 210,66 228,76 222,98 240,110 236,146",
                                                              "250,40 262,56 256,74 272,84 268,104 296,112", "7,30 20,24 30,8", "270,6 280,40 293,50", "96,96 86,110 92,146", "120,146 140,126 160,130 180,146") ) +
                "".join(pen(p, "#7f9076", .5, opacity=.8) for p in ("110,46 130,40 150,50 148,70 128,76 112,64", "120,52 134,48 142,54 140,64 128,68", "180,70 196,60 210,74 200,92 184,88", "188,74 196,70 202,76 196,84", "230,20 250,16 262,30 250,44 234,36",
                                                                       "240,60 256,64 254,80 240,82", "150,100 164,104 162,118 148,116", "270,60 284,64 286,80 272,78", "100,110 108,106 114,116 106,124"))))
    c = "M50 34 A41 41 0 1 1 49.9 34 Z"
    sc = rect(8, 33, 84, 17, "#f7ab25") + rect(8, 47, 84, 11, "#c4562c") + rect(8, 56, 84, 8, "#a52f2c") + rect(8, 64, 84, 60, "#fbdcbc")
    sc += blob("24,46 32,42 40,43 46,45 52,46.6! 24,48!", "#fde0c0") + blob("60,51 68,48 78,48 90,50! 60,52!", "#fde0c0") + blob("54,43 60,41.6 64,44! 54,44.6!", "#fde0c0") + rect(8, 33, 84, 7, "#fbc43a")
    sc += blob("6,66! 16,60 26,62 38,65 52,62 66,62 80,57 94,60! 94,72! 60,68 40,72 20,70 6,74!", "#6f8794") + blob("6,72! 24,68 46,72 70,67 94,70! 94,80! 6,82!", "#fbe6cc")
    sc += mo.foliage(((8, 84, 46, 92, 20), (70, 78, 92, 94, 16), (30, 90, 92, 100, 22)), "#3a5342", 5, (2.4, 6))
    sc += blob("24,84 36,80 40,77 48,75 58,77 64,80 72,84 80,92 82,100 74,100 66,94 58,88 44,90 32,88", "#7b7466", stroke="#4c463c", sw=.6) + blob("40,77 48,75 52,79 60,81 64,84 52,85 42,83", "#968e7e") + blob("66,86 76,90 80,98 72,98", "#57503f", opacity=.7)
    sc += mo.foliage(((20, 92, 78, 104, 30), (66, 76, 76, 84, 5)), "#2f4637", 8, (2, 5.4)) + blob("4,92! 18,96 34,104 54,106 74,102 92,104! 92,120! 8,120!", "#8a7f70", stroke="#554d42", sw=.6) + blob("20,112 36,104 52,107 66,108 76,112 60,120 34,120", "#a4988a") + pen("26,108 40,104 54,110 70,110", "#6a6156", .7)
    sc += "".join(circle(x, 72, .9, INK) + rect(x - .8, 72.8, 1.6, 4, INK, .6) for x in (46.6, 49))
    k.add(clip(k, c, sc), circle(50, 75, 41, "none", stroke="#e9efe4", sw=.8))
    k.add(team_kentucky(33.6, 132.4, WHITE, "#5cb4e8", True))
    k.add(lab(260, 22, "OFFICE OF", 5.6, WHITE, 32, FUT, "500"), lab(259, 28.2, "OUTDOOR RECREATION", 5.6, WHITE, 64, FUT, "500"))
    k.over(lab(150, 136.6, "CHOOSE ADVENTURE", 13.4, WHITE, 147, FUT, "800"))


def foal_portrait(c="#8f4a20", dk="#4a2412", hi="#b9713a"):
    """A bay foal's head and neck facing right, native to plate 35."""
    o = blob("0,96! 8,82 14,70 20,58 24,50 28,42 36,34 42,32! 50,30 58,30! 64,34 69,44 71,56 74,64 80,74 83.6,82 82,90 77,95.4 71,94.6! 66,88 58,83 51,79! 52,92 55,102 60,112 62,120! 62,146! 0,146!", c)
    o += blob("33,120! 48,114 62,117 78,115 96,118 118,128 140,146! 20,146!", "#c79a78", opacity=.85)
    o += blob("50,90! 51,79 47,92 50,106 56,118 62,121! 62,112 55,102", dk, opacity=.8)
    o += "".join(blob(f"{x},{y} {x + 8},{y - 2} {x + 9},{y + 10} {x + 2},{y + 14} {x - 5},{y + 9}", "#2c1610") for x, y in ((37, 33), (31, 40), (26, 48), (21, 57), (15, 66), (9, 75), (4, 84)))
    o += blob("22,62! 30,50 40,40 46,42! 40,56 34,72 26,86 14,98!", c)
    # ears
    o += blob("42,36! 46,26 52,20.6! 54,27 55,33!", dk, stroke="#2c1610", sw=.6) + blob("56,32! 60,24 68,18.6! 70.4,26 66,36 62,37!", c, stroke="#2c1610", sw=.7) + blob("60,32 63,26 67.6,21.6 67.6,28 63.6,34.6", dk)
    o += blob("43,40 52,34 60,35 56,42 50,44", "#5e2c14", opacity=.8)
    # blaze, eye, cheek, muzzle
    o += blob("61,41! 64,43 67.6,51 70,60! 68,57 63,49", WHITE) + blob("51.6,57.6! 54.6,55.6 58,57 59,60! 55,61 52,60", "#120a08") + circle(56, 58, .8, "#e9eef6") + pen("50.6,56 54,53.4 58.6,54.6", dk, 1.1) + pen("51,63 55,64 59,62.6", dk, .7)
    o += blob("40,56 48,50 52,64 60,72 56,80 46,78 40,68", hi, opacity=.35) + pen("51,79 58,76 63,70", dk, .9, opacity=.7) + pen("64,58 68,68 72,74", dk, .9, opacity=.45)
    o += blob("70,80 75,74 80,75 83.6,82 82,90 77,95.4 71,94.6 67,88", "#43302a") + blob("76,79 79,78 80,82 77,84.6", "#17100e") + pen("70.6,88 75,88.6 80,87.6", "#17100e", .9) + pen("30,86 40,100 46,116", dk, 1, opacity=.4) + pen("18,100 26,116 24,138", dk, 1, opacity=.35)
    return o


@plate("Horse Council", lambda k: k.lin([(0, "#2f79c6"), (.2, "#7fb2e0"), (.34, "#ffffff"), (1, "#ffffff")]), decal=True, sx=(93, 284), head=INK)
def horse_council(k):
    k.add(panel(k, "".join(ellipse(x, y, a, b, WHITE, opacity=o) for x, y, a, b, o in ((26, 26, 26, 8, .5), (90, 40, 40, 7, .7), (170, 38, 60, 7, .8), (250, 32, 40, 9, .7), (286, 20, 24, 6, .5), (210, 18, 24, 5, .35)))))
    k.add(panel(k, foal_portrait()))
    k.add(panel(k, blob("50,143! 80,126 130,124 200,132 293,128! 293,150! 50,150!", "#eef3ea", opacity=.8)))
    k.add(panel(k, grass(8, 294, 144, 26, "#4d9a4a", 3.2, .9, 5) + grass(8, 294, 144, 18, "#2f7a3a", 2.6, .8, 11)))
    k.over(lab(150, 138, "KY HORSE COUNCIL", 14.6, WHITE, 151, OLDSERIF, "700", stroke=WHITE, sw=2.6), lab(150, 138, "KY HORSE COUNCIL", 14.6, INK, 151, OLDSERIF, "700"))


@plate("I Support Veterans", head="#2b3a78", ink="#2b3a78", sx=(86, 284), head_edge="#ffffff")
def support_veterans(k):
    r = "#bf5f58"
    k.add(panel(k, blob("0,0! 60,6 120,20 180,14 240,2 300,0! 300,150! 0,150!", "#f3efef") + blob("0,86! 50,78 90,68 140,64 200,72 260,60 300,40! 300,74! 250,96 190,104 130,100 80,108 40,130 0,146!", r, opacity=.5) + blob("60,0! 120,18 190,10 250,0!", r, opacity=.35) +
                blob("0,112! 40,98 80,92 96,104 60,124 30,146! 0,146!", "#a93a36") + blob("0,84! 40,76 78,64 100,62 98,88 60,96 0,114!", "#e6e4e8") + blob("0,0! 56,0! 70,16 84,28 92,48 80,58 50,68 24,78 0,84!", "#3d4270")))
    k.add(panel(k, "".join(star(x, y, s, "#e9ebf2", rot=a) for x, y, s, a in ((16, 57, 10, 8), (46, 38, 9.6, -20), (64, 43, 8, -16), (28, 28, 8, -10), (43, 19, 6.4, -14), (18, 17, 4, 0)))))
    k.add(panel(k, rect(70, 20, 280, 110, k.rad([(0, "#ffffff", 1), (.55, "#ffffff", .92), (1, "#ffffff", 0)], .5, .5, .5))))
    k.over(lab(150, 138, "I SUPPORT VETERANS", 14, WHITE, 146, ARIAL_BLACK, "800", stroke=WHITE, sw=2), lab(150, 138, "I SUPPORT VETERANS", 14, "#2b3a78", 146, SANS, "900"))


@plate("Kappa Alpha Psi", "#f1ecd4", sx=(90, 284))
def kappa_alpha_psi(k):
    r = "#9c1f2c"
    k.add(g(gk.kappa_crest(), 49, 70, .8), lab(48.6, 114, "ΦΝΠ", 11, r, 24, OLDSERIF, "700"))
    k.over(small_caps(150, 128.6, "Kappa Alpha Psi Fraternity, Inc.", 9.8, r, 153), small_caps(150, 137, "Achievement in Every Field of Human Endeavor", 6.8, r, 153, weight="400"))


@plate("Keeneland Association", lambda k: k.rad([(0, "#1f5038"), (.7, "#1b4a34"), (1, "#143a28")], .5, .5, .7), WHITE, sx=(98, 284))
def keeneland(k):
    k.add(blob("16,62.6! 24,59.4 32,57.6 42,56.4 49,56.6! 51,51 55,49 60,48.6 65,48 69,50! 68.6,52.6 70,54! 76,55 79.6,56! 80,52! 82,55 86,61 87,64 85.4,67! 82,65.4 77,63! 71,64 67.6,68 66.6,71! 71,74 77,79 80,84 82,86.6! 78,87! 75,82 67,75.6 61.6,73.6! "
               "56,77 53,82 50.6,86 50,89.6! 47.6,88.6 49,83 53,77 55,72! 49,69.6 45.6,66 43,65! 39,68.6 33,69.4! 27,72 20,76.6 16,80! 13.4,79.6 14,76.4! 20,74 27,69 31,64.6! 31.6,60.6 26,61 17,63.4!", WHITE),
          blob("15,86.6! 16,83 18,81.6! 18.6,84 17,86.4", WHITE), pen("57,54 62,55 66,53.6", "#1b4a34", .7), pen("60,49.6 62,52", "#1b4a34", .5), pen("70,55 76,58", "#1b4a34", .5))
    k.add(lab(49.6, 103, "KEENELAND", 12, WHITE, 74, OLDSERIF, "400"))


def bridled_head(c="#5a3426", dk="#2a1612", hi="#9c6a50", strap="#a84a32"):
    """A dark bay stallion's head in a leather halter, native to plate 39."""
    o = blob("0,36! 10,40 24,38 34,42! 36,36 41,30 46,27.6! 49,34 50,40! 57,40 60,37! 64,31 69,28! 71,36 68,44! 68,54 70,64 70,74 71,86 74,96 78,106 80,115 78,124 71,129 63,129.6 58,126 56,118 52,113! 46,112 40,106 34,98 29,91! "
             "26,104 21,118 20,130 21,143! 0,143!", c)
    o += blob("0,37! 8,37 14,35! 20,38! 28,36 33,38! 30,42 20,42 10,46 0,50!", dk) + blob("0,96! 12,88 22,86 30,90 26,104 21,118 20,143! 8,143! 12,118 0,110!", dk, opacity=.55)
    o += blob("36,41! 41,32 45.6,29! 47,36 45,42", dk) + blob("61,42! 64,34 68.4,30! 69,37 66,44", dk) + blob("44,42 50,38 57,41 60,46 54,48 48,46", dk)
    o += blob("52,46 60,48 64,58 66,72 64,82 58,72 53,60", hi, opacity=.45) + blob("60,96 68,92 74,102 76,112 70,116 63,108", "#c79a80", opacity=.55) + blob("20,46 28,48 26,62 18,76 8,80 10,60", hi, opacity=.3) + blob("40,60 46,66 48,78 42,82 38,72", hi, opacity=.3)
    o += blob("46,72! 49,69 53,69.4 55,73! 51,75 48,74.6", "#0f0806") + circle(51, 71.4, .8, "#e9ecf2") + pen("45,69.6 49.6,66 55.4,69", dk, 1.3) + pen("46,77 51,78 55,76", dk, .8)
    o += blob("69,113 74,111 77.6,114 74,118 70,119", "#120a08") + blob("60,122 66,124 72,122 76,123 71,128 63,128.6", dk) + pen("58,118 64,121 70,122", "#120a08", .9)
    for p, w in (("40,42 34,50 32,62 31,78", 3.6), ("30,78 36,90 45,101", 4), ("46,100 56,95 66,91 74,90", 4.6), ("44,103 40,106", 2)):
        o += pen(p, "#5a2114", w + 1) + pen(p, strap, w)
    o += pen("41,44 35.4,52 33.6,62", "#d07a5a", .7) + pen("48,97.6 58,93 68,89.6", "#d07a5a", .8)
    o += rect(29, 57, 6.6, 9.6, "none", 1.6, stroke="#d9c79a", sw=1.3) + circle(45.4, 101, 3.4, "none", stroke="#d9c79a", sw=1.3) + circle(31, 78, 1.6, "#d9c79a", stroke="#7a6030", sw=.5)
    return o


@plate("KEEP Foundation", head="#1c57a7", ink="#1c57a7", sx=(94, 284), sy=42, sh=58)
def keep_foundation(k):
    b = "#1c57a7"
    k.add(panel(k, bridled_head()), lab(32.6, 129.6, "SEATTLE", 4.8, INK, 16.4, SANS, "500", style="italic"), lab(30, 134, "SLEW", 4.8, INK, 11, SANS, "500", style="italic"))
    k.over(lab(113.6, 124.6, "KEEP", 9.6, INK, 23, FUT, "600"), lab(175, 124.6, "FOUNDATION", 9.6, INK, 60, FUT, "600"), blob("127.6,122! 130,118 136,116.4 140,118.4! 143,121.6 142,123 138.6,122.4! 136,122.6 134,126! 131,126! 130.6,122.6", b),
           lab(153, 137.6, "HORSESWORK", 15.6, b, 105, "Rockwell,'Arial Black'," + SERIF, "900"), text(94, 137.4, "www.", 6.6, INK, "500", SANS), text(212.4, 137.4, ".com", 6.6, INK, "500", SANS))


@plate("Kentuckians for the Arts", "#040404", WHITE, sx=(84, 284))
def for_the_arts(k):
    ring = ("#f47b20", "#f7a01c", "#fdc80f", "#f6ec1e", "#c6da2d", "#4fb647", "#16a5d6", "#3f55a5", "#4a2d8f", "#7f3b94", "#b0204a", "#ee2b2a")
    for r1, r0, off in ((27, 20.4, 0), (20.4, 13.4, 9), (13.4, 6.4, 4)):
        for i in range(12):
            a, b = math.radians(i * 30 - 90), math.radians(i * 30 - 59.4)
            c = ring[(i + off) % 12]
            k.add(path(f"M{41.6 + r1 * math.cos(a):.2f} {43.6 + r1 * math.sin(a):.2f} A{r1} {r1} 0 0 1 {41.6 + r1 * math.cos(b):.2f} {43.6 + r1 * math.sin(b):.2f} L{41.6 + r0 * math.cos(b):.2f} {43.6 + r0 * math.sin(b):.2f} A{r0} {r0} 0 0 0 {41.6 + r0 * math.cos(a):.2f} {43.6 + r0 * math.sin(a):.2f} Z", c))
    for w, x, y, n in (("ARTS", 47, 95, 40), ("CHANGE", 41.6, 112, 62), ("LIVES", 42.6, 129, 43)):
        k.add(lab(x, y, w, 15.6, WHITE, n, HAND, "700"))
    k.over(lab(150, 135.6, "KENTUCKIANS FOR THE ARTS", 10, WHITE, 143, SANS, "400"))


def flying_bee(gold="#d9a63c", dk="#2a211c", wing="#e9e6e2", fur="#b9a796"):
    """A honeybee in flight facing right, native to plate 41, about 80 x 66."""
    o = "".join(pen(p, fur, 1.7) for p in ("50,86! 48,92 42,100 41,106", "53,86 54,92 52,98 54,102", "58,86 62,92 59,98 61,103", "66,78 71,84 73,90"))
    ab = sm("42,76 34,78 24,86 18,95 16,102 20,105.4 30,103 38,97 43,89 46,82")
    o += path(ab, gold, stroke=dk, sw=.7) + "".join(pen(p, w, s) for p, w, s in (("36,78 38,86 41,91", dk, 2.6), ("30,82 32,91 36,97", dk, 2.8), ("24,87 25,96 28,102", dk, 3), ("19,95 20,101 22,104", dk, 1.6), ("33,79.6 35.4,88 39,94", "#f3dc96", .8), ("27,84 28.4,94 32,100", "#f3dc96", .8)))
    o += blob("44,72 52,66 62,64 68,68 68,77 62,84 54,86 47,82", gold, stroke=dk, sw=.6) + blob("52,66 60,63 67,65 68,70 60,70 54,72", fur)
    for w in ("50,73! 40,66 28,64 16,60 14,65 20,72 30,75 42,76", "51,70! 38,54 26,46 13,42.6 11,47 16,55 28,62 40,68", "53,72! 42,74 32,78 25,74 24,69 34,68 44,70", "56,68! 50,56 42,48 33,41 31.4,45.4 36,54 44,62"):
        o += blob(w, wing, stroke="#8a7f76", sw=.8, opacity=.96)
    o += "".join(pen(p, "#7a6e66", .6) for p in ("50,72.6 34,68 18,62", "50,70 34,58 14,45", "42,62 30,60 22,56", "36,56 30,50", "40,70.6 32,72 22,68", "54,68 44,56 34,44", "46,58 40,57", "34,73 26,72"))
    o += "".join(line(a, b, c, d, "#ffffff", 1) for a, b, c, d in ((16, 47, 24, 54), (20, 49, 28, 57), (18, 63, 28, 68), (36, 46, 42, 53)))
    o += blob("66,68 72,65.4 77,68 78.4,75 75,81 70,81.6 66,77", dk, stroke=fur, sw=1) + blob("71,69.6 75,70 76,75 73,78.6 70.6,75", "#5a4a3c", stroke=gold, sw=.8) + pen("76,69 82,66 87.6,64", fur, 1.8) + pen("77.4,72 84,73 91,72.6", fur, 1.8) + pen("74,82 75,85", fur, 1.3)
    return o


@plate("Kentucky Beekeepers", "#241f1f", WHITE, sx=(97, 284))
def beekeepers(k):
    k.add(flying_bee())
    k.over(lab(150, 134.6, "Protect Kentucky Bees", 13.6, WHITE, 137, "Palatino,'Book Antiqua'," + SERIF, "700", style="italic"))


@plate("Kentucky C.O.P.S.", "#050505", WHITE, sx=(94, 284))
def ky_cops(k):
    b, n = "#1069ae", "#0f2f66"
    k.add(ky_shape(9.4, 33.4, 80, b), circle(49.6, 86, 34.6, n, stroke="#c3c7cd", sw=1), circle(49.6, 86, 24.6, WHITE, stroke="#c3c7cd", sw=1))
    k.add(arc_text("CONCERNS OF POLICE SURVIVORS", 27.4, 0, 4.9, WHITE, span=206, family=COPPER, weight="700", cx=49.6, cy=86), arc_text("KENTUCKY CHAPTER", 27, 180, 4.9, WHITE, span=102, family=COPPER, weight="700", inside=True, cx=49.6, cy=86), star(21.6, 95.6, 2, WHITE), star(77.6, 95.6, 2, WHITE))
    k.add(path("M30 74 C38 72 44 70.4 49.6 69.6 C55 70.4 61 72 69 74 C68 88 62 101 49.6 109 C37 101 31 88 30 74 Z", b, stroke="#b9bec6", sw=1.2), path("M49.6 83.4 L69.6 97 L29.6 97 Z", n, stroke="#c3c7cd", sw=1.2))
    k.add("".join(star(x, y, 2, WHITE) for x, y in ((49.6, 87.4), (44.6, 91), (54.6, 91), (39.6, 94.6), (49.6, 94.6), (59.6, 94.6))), lab(49.6, 80.6, "C.O.P.S.", 6.8, WHITE, 32, COPPER, "800"))
    k.over(small_caps(150, 139, "Kentucky C.O.P.S.", 19, WHITE, 139, GROT, "800", low=.8))


@plate("Kentucky CASA Network", "#1b459a", WHITE, sx=(86, 284))
def casa(k):
    k.add(blob("24.6,64.6! 20,56 19,48 23,43 30,41 38,43.6 44,49 48,48! 54,42 60,39.4 66,40.6 70,46 70,53 68.6,58.6! 66.6,50 62,46 55,47 50,52.6 44,54.6! 38,49.6 31,47.6 25,50 23,56", "#e4212f"))
    k.add(ellipse(43.8, 64.6, 4, 5.2, WHITE), blob("26,67! 29,65.6! 34,71 42,74.6 50,73.4 58,67 64,60.4 68,59.6! 64,67 56,75 51,79! 53,87 58,96 61,100! 57,100! 52,92 46,86 41,87 36,93 33,95.6! 31.6,93! 37,85 40,79! 33,75 26,67!", WHITE))
    k.add(lab(45, 113.6, "CASA", 16.4, WHITE, 61, FUT, "800"))
    k.over(lab(150, 137.6, "ADVOCATES FOR KIDS", 13, WHITE, 140, FUT, "800"))


@plate("Kentucky Cattlemen's Foundation", lambda k: k.lin([(0, "#5fa9b8"), (.35, "#a9d2b8"), (.62, "#f0e9b0"), (.82, "#efbf6a"), (1, "#c98a3a")]), "#17808f", ink=INK, sx=(93, 284), decal_ink=WHITE, sy=44, sh=58)
def cattlemen(k):
    k.add(panel(k, rect(20, 7, 170, 100, k.rad([(0, "#fffef0", .95), (1, "#fffef0", 0)], .5, .4, .5))))
    k.add(panel(k, mo.foliage(((0, 8, 60, 28, 46), (40, 24, 74, 46, 24), (56, 36, 78, 50, 10)), "#8f9f98", 6, (.8, 2.6)) + pen("10,30 30,20 56,34 70,46", "#7a8a84", .8)))
    calf = blob("30,101! 26,97 23,101 22,106! 26,110 25,122! 29,122! 30,114 34,114! 36,122! 39,122! 39,108!", "#8a8462") + blob("40,92! 46,90 56,92 63,96 66,102! 58,104 60,112 66,122! 62,122! 54,112 50,104 46,104 45,112 44,122! 41,122! 40,110", "#7f7a5c")
    k.add(panel(k, calf))
    k.add(panel(k, blob("0,29! 20,29 38,31 52,36 62,46 68,58 74,69 78,79! 79,75 84,74.4 87,79 85,85! 92,86.4! 92,91 89.4,96! 90.6,104 89,114 87,122 84,127! 77,127! 76,120 71,114 65,103! 62,96 54,91 45,90 40,92! 39,102 38.6,112 39.6,126! 34,126! 34,112 31,100 28.6,88! "
                                "24,84 19,86! 16,95 10,103 0,110!", "#050505")))
    k.add(panel(k, blob("0,122! 60,126 150,121 300,120! 300,150! 0,150!", "#050505") + grass(6, 295, 125, 9, "#050505", 1.4, .7, 7)))
    k.over(lab(150, 141, "KENTUCKY CATTLEMEN’S FOUNDATION", 12.4, "#a9d692", 155, GROT, "800"))


@plate("Kentucky Colonel", lambda k: k.lin([(0, "#55504c"), (.3, "#a89c8a"), (.55, "#ead9b4"), (1, "#c59a3a")]), WHITE, decal=True, sx=(92, 284), ink=INK, head_edge="#3a3530")
def colonel(k):
    b, gd = "#1f69b0", "#c79b3c"
    pts = [(49.5 + (36.6 if i % 2 else 34.4) * math.cos(i * math.pi / 60), 71.4 + (30.4 if i % 2 else 28.6) * math.sin(i * math.pi / 60)) for i in range(120)]
    k.add(poly([(round(x, 2), round(y, 2)) for x, y in pts], gd), ellipse(49.5, 71.4, 34, 28, "#0c0c0e"), ellipse(49.5, 71.4, 26.4, 20.4, b, stroke=WHITE, sw=.8), ellipse(49.5, 71, 20, 13.6, WHITE, stroke=gd, sw=.7))

    def oval(body, a, bb, mid, span, size, inside=False):
        out, n = "", len(body)
        for i, ch in enumerate(body):
            t = math.radians(mid + (span * (i / (n - 1) - .5)) * (-1 if inside else 1))
            x, y = 49.5 + a * math.sin(t), 71.4 - bb * math.cos(t)
            nx, ny = math.sin(t) / a, -math.cos(t) / bb
            rot = math.degrees(math.atan2(nx, -ny)) + (180 if inside else 0)
            out += g(text(0, 0, ch, size, WHITE, "800", SANS), round(x, 2), round(y, 2), 1, rotate=round(rot, 1))
        return out
    k.add(oval("COLONEL", 28, 21.8, 0, 50, 4.6), oval("HONORABLE ORDER OF KENTUCKY COLONELS", 31, 25, 180, 284, 4.6, True), star(33, 52, 2, WHITE), star(66, 52, 2, WHITE))
    k.add(oval("COMMONWEALTH OF KENTUCKY", 21.6, 15.2, 0, 228, 3.6))
    for s in (1, -1):
        x = 49.5 + s * 4
        k.add(circle(x, 62.4, 1.7, gd), path(f"M{x - 2.4} 64.6 L{x + 2.4} 64.6 L{x + 2.6} 74 L{x + 1.8} 82 L{x + .2} 82 L{x} 75 L{x - .2} 82 L{x - 1.8} 82 L{x - 2.6} 74 Z", gd), line(x, 68, 49.5, 69, gd, 1.4))
    k.add("".join(ellipse(49.5 + s * (3 + i * 3.4), 88.4 - i * 1.0, 1.9, .9, "#f0e9d4", rotate=s * (-20 - i * 6)) for s in (1, -1) for i in range(4)))
    k.over(lab(150, 133, "COLONEL", 15.6, WHITE, 69, SANS, "900"), *(line(x, y, x + 36, y, "#3a3530", .7) for x in (75, 189) for y in (124.6, 131.6)), lab(93, 129.8, "EST. EIGHTEEN", 3.6, "#f6efdc", 32, SANS, "800"), lab(207, 129.8, "THIRTEEN", 3.6, "#f6efdc", 20, SANS, "800"))


@plate("Kentucky Dental Association", lambda k: k.lin([(0, "#6fa2bd"), (.12, "#a4c3d4"), (.27, "#ffffff"), (1, "#ffffff")], 0, 0, 1, 0), sx=(98, 284))
def dental(k):
    i = INK

    def smile(x, y, s=1, r=0):
        return g(path("M-7 -2 C-3 1 4 0 7 -4 C8 3 4 8 -1 8 C-5 7.6 -7.4 3 -7 -2 Z", WHITE, stroke=i, sw=1.3), x, y, s, rotate=r)
    # girl with a red bow
    k.add(blob("50,24! 48,19 53,15 55,20! 60,19 63,23 57,25.6", "#e8232c", stroke=i, sw=1.1), blob("30,31! 24,30 23,35 28,36", "#e8232c", stroke=i, sw=1),
          blob("29,41 29.6,34 36,29 45,27 53,30 58,37 59,45 56,52 48,56 38,55 30,50", WHITE, stroke=i, sw=1.3), blob("28,43! 28.6,34 36,28 46,27 54,31 58.6,40! 53,35 47,33.6! 40,38 28,43!", "#e8232c", stroke=i, sw=1.1))
    k.add(pen("38,43.6 41,42.6", i, 1.2), pen("48,40.6 51,40", i, 1.2), pen("45,42 43,45.6 45.6,46.6", i, 1), smile(47, 49.6, .82, -6))
    # boy in glasses
    k.add(blob("48,52 52,48 62,48 74,48 82,52 88,60! 89,62 87,71 82,71 76,77 66,79 56,75 50,68 46,60", "#9a5a1e", stroke=i, sw=1.4), blob("50,50! 48,44 52,41 56,43 58,39 63,42 67,38 70,42 75,39 77,44 82,43 82,48 87,50 84,54 87,58! 80,52 70,48 60,46 52,52!", i))
    k.add(rect(58, 51, 7, 5.6, "#f0c8a0", .6, stroke=i, sw=1.1), rect(67.6, 55, 7, 5.6, "#f0c8a0", .6, stroke=i, sw=1.1), line(65, 54.6, 67.6, 56.6, i, 1.1), rect(60.6, 53, 2, 1.6, i), rect(70, 57, 2, 1.6, i), pen("64,58.6 61.6,62 64.6,63.6", i, 1.1), smile(62, 67, 1, 6))
    # woman with a bun
    k.add(ellipse(23.6, 65, 9, 8, i), blob("16,82 18,78 30,72 48,74 58,79 59,86 56,93 48,99 36,100 24,96 17,90", "#e6b98e", stroke=i, sw=1.4), blob("15,84! 16,74 26,67 40,67 54,70 60,80! 50,78 44,82! 38,75 26,81 15,84!", i))
    k.add(ellipse(30, 83, 5, 2.4, "#a8733a", rotate=-6, stroke=i, sw=1), ellipse(42, 82, 5, 2.4, "#a8733a", rotate=-10, stroke=i, sw=1), line(35, 82.6, 37, 82.4, i, 1), pen("36.6,86 34,89.6 37.4,90", i, 1.1), smile(40.6, 92, .95, 2))
    # boy in a cap
    k.add(blob("44,98 50,95 62,94 71,97 73,105 69,112 60,117 50,116 43,110 41,103", "#b0701c", stroke=i, sw=1.4), blob("43,101! 45,93 54,90.6 64,91 72,96 72.6,100! 62,97.6 52,98 43,101!", "#e8232c", stroke=i, sw=1.1), blob("51.6,98 53,92 57,91 60,98", WHITE, stroke=i, sw=.8), blob("71,97 78,94 85,96 85,100 78,101", "#e8232c", stroke=i, sw=1.1))
    k.add(pen("48,103 51,102", i, 1.1), pen("61,102.6 64,102", i, 1.1), pen("56.6,102 54.6,105 57,105.6", i, 1), smile(57, 108, .86, 2))
    k.over(lab(152, 135, "A Lifetime of Oral Health", 15, INK, 150, HAND, "700"))


@plate("Kentucky League of Cities", lambda k: k.lin([(0, "#0b3f58"), (.3, "#0a5574"), (1, "#0a80aa")]), WHITE, sx=(92, 284), ink=WHITE, sy=46, sh=58)
def league_of_cities(k):
    c, d = "#1a93bd", "#06142a"
    art = ""
    for i in range(13):
        x, y, t = 8 + i * 23, 104 - (i * 37 % 5) * 9, i % 4
        if t == 0:
            art += path(f"M{x} {y + 34} L{x} {y + 12} L{x + 10} {y} L{x + 20} {y + 12} L{x + 20} {y + 34} M{x + 6} {y + 34} L{x + 6} {y + 24} L{x + 13} {y + 24} L{x + 13} {y + 34} M{x - 2} {y + 14} L{x + 10} {y} L{x + 22} {y + 14}", "none", stroke=c, sw=.8)
        elif t == 1:
            art += path(f"M{x} {y + 34} L{x} {y - 14} L{x + 14} {y - 14} L{x + 14} {y + 34}" + "".join(f" M{x + 3 + a * 5} {y - 9 + b * 8} h3 v4 h-3 Z" for a in range(2) for b in range(5)), "none", stroke=c, sw=.8)
        elif t == 2:
            art += path(f"M{x} {y + 30} h20 M{x + 2} {y + 30} v-14 M{x + 7} {y + 30} v-14 M{x + 12} {y + 30} v-14 M{x + 17} {y + 30} v-14 M{x - 1} {y + 16} h21 L{x + 9.6} {y + 7} Z", "none", stroke=c, sw=.8)
        else:
            art += circle(x + 8, y + 12, 7, "none", stroke=c, sw=.8) + path(f"M{x + 8} {y + 32} L{x + 8} {y + 12} M{x + 8} {y + 20} l4 -4", "none", stroke=c, sw=.8)
    for i in range(9):
        x, y = 16 + i * 33, 40 + (i * 29 % 4) * 9
        art += path(f"M{x} {y} v18 M{x} {y} q8 -4 8 5 M{x + 12} {y + 10} h12 v14 h-12 Z M{x + 12} {y + 10} l6 -6 l6 6", "none", stroke=c, sw=.6, opacity=.6)
    k.add(panel(k, art))
    k.add(ellipse(52, 120, 20, 5.6, d), path("M52 114 C40 96 27 82 27 64 C27 31 77 31 77 64 C77 82 64 96 52 114 Z", d, stroke="#0b7ea8", sw=4), circle(52, 64, 14.4, "none", stroke="#0b7ea8", sw=5.4))
    k.add(panel(k, path("M46 86 C56 100 84 118 130 150 L250 150 C190 128 100 106 64 96 C56 92 50 90 46 86 Z", "#0a3a56") + path("M58 100 C76 114 90 126 110 150 L150 150 C110 124 84 112 58 100 Z", d) + "".join(line(a, b, c_, e, "#1a93bd", 1.6) for a, b, c_, e in ((49, 89, 52, 93), (55, 96, 60, 100), (64, 104, 70, 108), (74, 111, 82, 116), (88, 120, 98, 126), (72, 100, 80, 103), (88, 107, 98, 111), (108, 115, 120, 119)))))
    k.add(ky_shape(231, 17, 33, WHITE), lab(250, 28, "KLC", 6.4, "#0b3f58", 15, ARIAL_BLACK, "900", style="italic"), *(text(265, 20.6 + i * 4, w, 3.9, WHITE, "600", SANS, "start") for i, w in enumerate(("Kentucky", "League", "of Cities"))))
    k.over(lab(151, 137.4, "CITIES DRIVE KENTUCKY", 11.4, WHITE, 138, FUT, "800"))


@plate("Kentucky Library Association", lambda k: k.lin([(0, "#4f9bd2"), (.5, "#4a78b8"), (1, "#4a4a92")], 0, 0, 1, .7), WHITE, decal=True, sx=(97, 284))
def library(k):
    o, lt, n = "#e48a26", "#fbb670", "#4f5674"
    k.add(panel(k, path("M0 78 L92 87 L66 150 L0 150 Z", lt) + path("M0 74 L40 76 C52 78 70 82 86 86 L84 90 C78 88 76 92 70 88 C62 90 56 86 48 90 C44 88 40 90 38 88 L36 100 L0 84 Z", o)))
    k.add(panel(k, path("M27 72 C40 64 60 66 84 73 L82 80 C62 74 44 74 27 76 Z", o) + path("M27 70 C38 60 54 59 74 63 L72 69 C56 64 42 66 28 72 Z", o) + path("M26 72 C22 58 14 46 0 38 L0 44 C12 52 20 62 25 74 Z", o) + path("M25 75 C18 64 10 56 0 50 L0 58 C10 64 18 70 23 76 Z", o)))
    k.add(panel(k, blob("0,96! 8,100 18,112 26,112 30,118 22,124 14,116 6,114 0,116!", o) + blob("22,122 30,122 36,130 34,146! 24,146!", o) + path("M0 132 L73 132 L70 138 L0 138 Z", o)))
    k.add(panel(k, g(lab(0, 0, "READ", 25, n, 66, SERIF, "700"), 39, 111, 1, rotate=14)))
    k.over(lab(150, 135.6, "Support Kentucky’s Libraries", 14, WHITE, 151, CHANCERY, "500"))


@plate("Kentucky Nurses Foundation", head="#24328c", ink="#24328c", sx=(94, 284))
def nurses(k):
    gr = "#4c4d52"
    k.add(circle(51.6, 73, 34, gr), rect(17.8, 70.6, 67.6, 9.4, WHITE), line(17.8, 70.6, 85.4, 70.6, gr, .5))
    for i, (w, n) in enumerate((("There", 18), ("is no", 15), ("Healthcare", 36), ("without", 25))):
        k.add(lab(52.6, 48.6 + i * 6.4, w, 6, WHITE, n, SANS, "800"))
    k.add(text(36.4, 78.6, "N", 8, gr, "900", SANS), text(43.6, 78.6, "U", 9.6, "#2a9ad6", "900", SANS), text(50, 78.6, "r", 7.6, gr, "900", SANS), text(56, 78.6, "S", 9.6, "#e0452c", "900", SANS), text(64.6, 78.6, "es", 7.6, gr, "900", SANS))
    k.add(lab(56, 93.6, "KENTUCKY", 5.8, WHITE, 32, SANS, "700"), blob("34.6,94 34,91 36,89.4 38,91.6 36.6,94", "#2a9ad6"), blob("36.6,94 38.4,92 38.8,90 40,92 39,94", "#e0452c"))
    k.over(lab(150, 135.4, "HONOR KENTUCKY NURSES", 9.8, "#24328c", 143, ARIAL_BLACK, "900"))


@plate("Kentucky Professional Fire Fighter", sx=(92, 284))
def pro_fire_fighter(k):
    r, y, gy = "#d2232e", "#f3b91c", "#6d6e73"
    k.add("")
    arm = "M-10 -14 C-11 -20 -15 -25 -21 -28 C-12 -31 -5 -36 0 -36 C5 -36 12 -31 21 -28 C15 -25 11 -20 10 -14 Z"
    for col, sw in ((y, 7), (INK, 3.6), (r, 0)):
        k.add("".join(g(path(arm, col, stroke=col if sw else None, sw=sw or None, join="round"), 46.6, 73.6, 1, rotate=a) for a in (0, 90, 180, 270)))
        if sw:
            k.add(circle(46.6, 73.6, 17 + sw / 2, col))
    k.add(circle(46.6, 73.6, 18.6, WHITE, stroke=INK, sw=1), circle(46.6, 73.6, 12.4, r, stroke=INK, sw=1), arc_text("INTERNATIONAL ASSOCIATION", 13.8, 0, 3.4, INK, span=206, family=SANS, weight="800", cx=46.6, cy=73.6), arc_text("FIRE FIGHTERS", 13.6, 180, 3.4, INK, span=104, family=SANS, weight="800", inside=True, cx=46.6, cy=73.6))
    slab = "Rockwell,'Arial Black'," + SERIF
    for ch, x, yy, s in (("F", 46.6, 80, 18), ("A", 46.6, 53, 14), ("I", 21, 78.6, 14), ("F", 72, 78.6, 14)):
        k.add(text(x, yy, ch, s, gy, "900", slab, stroke=INK, sw=.7))
    k.add(lab(46.6, 100, "AFL-CIO", 5.8, INK, 24, slab, "800"), lab(46.6, 107, "CLC", 5.8, INK, 13, slab, "800"))
    k.over(lab(150, 136, "KENTUCKY PROFESSIONAL FIRE FIGHTER", 8.4, INK, 149, SANS, "700"))


def buck_head(c="#a8743a", dk="#4a2f18", lt="#ead9c0", horn="#7a522e", tip="#d9b98a"):
    """A whitetail buck's head turned a little right, native to plate 51."""
    beams = (("42,88! 32,82 20,76 11,69 12,60 20,51 28,44", 3.6), ("15,66 26,60 34,56.4 42,52.6", 2.6), ("29,79 28,70 32,62 33.6,58.6", 2.4), ("39,85 42,78 42.6,72.6", 2), ("60,87! 68,83 78,79 88,74 94,67 92,58 87,50 82.6,43.4", 3.6), ("93,65 88,60 80,56 74,53.4", 2.6),
                   ("81,77 80,68 76,62 73.6,59", 2.4), ("66,84 66.6,78 65.6,72", 2))
    o = "".join(pen(pts, dk, w + 1) for pts, w in beams) + "".join(pen(pts, horn, w) for pts, w in beams) + "".join(pen(pts, tip, w * .3) for pts, w in beams)
    o += blob("38,96! 30,92 23,85 21,83 24,81.6 33,83 41,88", c, stroke=dk, sw=.7) + blob("36,93.6 30,90 25,85 32,85 39,89", lt) + blob("62,92! 68,86 77,82.6 84,84 82,90 74,96 66,97", c, stroke=dk, sw=.7) + blob("66,93 72,87.6 81,85.6 77,91 70,95", lt)
    o += blob("40,90 46,87 54,86 61,88.6 64,96 65,102 67,108 68,115 65,119 60,121 57,126! 58,131 56,136 54,138.6! 51,133 47,128 40,123 30,120.6 21,120! 28,110 32,100", c, stroke=dk, sw=.7)
    o += blob("46,88 54,86 60,89 58,95 52,98 46,95", dk, opacity=.65) + blob("50,98 56,96 60,104 58,112 53,108", dk, opacity=.35) + blob("38,122 46,118 55,120 64,118 60,121.6 56,126 57,131 54.4,137.4 48,129", lt) + blob("30,108 36,104 40,112 34,118 26,118", dk, opacity=.25)
    o += blob("44.6,100.6! 48,98 51,99.6 51.6,102.6! 48,104 45.6,103.4", "#120b07", stroke=lt, sw=.8) + circle(47.6, 100.4, .7, WHITE) + blob("62,99 64.6,97 66,100 64,102", "#120b07", stroke=lt, sw=.6)
    o += blob("57,111 62,109 67,110 68,114 64,117.6 59,116", "#17100d") + pen("59,112.4 61,111.6", "#8a8a92", .7) + pen("56,119 62,119.4 66,117.6", dk, .8) + pen("52,112 54,116 58,119", lt, 1.2)
    return o


@plate("Kentucky Sportsmen", lambda k: k.lin([(0, "#ffffff"), (.45, "#ffffff"), (1, "#e2cdc4")]), "#7a4420", sx=(102, 284), ink="#7a4420")
def sportsmen(k):
    k.add(buck_head())
    k.add(path("M252 17 C258 16 262 14 265 12 C268 14 272 16 278 17 L278 30 C277 36 270 38 265 40 C260 38 253 36 252 30 Z", WHITE, stroke=INK, sw=1.4), path("M255.4 20 C260 19 263 17.4 265 16 C267 17.4 270 19 274.6 20 L274.6 30 C274 34 268 35.6 265 37 C262 35.6 256 34 255.4 30 Z", "none", stroke=INK, sw=.5),
          line(257.4, 31, 273, 21.6, INK, 1.4), line(272.6, 31, 257, 21.6, INK, 1.4), blob("261,20.4 264,18.6 269,20 266,21.6", INK), blob("261,33 266,31.4 269,33 265,34.6", INK), circle(258.4, 27, 1.2, "none", stroke=INK, sw=.5), circle(271.6, 27, 1.2, "none", stroke=INK, sw=.5))
    k.over(lab(150, 138, "League of KY Sportsmen", 17.4, "#7a4420", 143, GROT, "800"))


def team_horse(y, w=WHITE, ink="#050505"):
    """One of a pair of horse heads, facing left, with a gold edge."""
    d = sm("46,44! 40,38 33,40! 32,35.6 29,36! 25,36! 25,42 23,47 22,54 17,62 15.4,68 18,71.6 23,72! 27,68 30,62! 33,66 34,74! 46,70!")
    o = path(d, y, stroke=y, sw=3.4) + path(d, ink)
    o += blob("26,42! 30,44 32,50 29,58 25,64 24,70 19,70 17,66 20,62 23,56 24.6,48", w) + blob("33,42 38,46 40,54 42,66 37,58 34,50", w) + blob("40,42 44,46 45.6,58 42,52", w) + blob("28.4,38! 31,38.4 31,42 28,42", w)
    o += pen("24.4,50 27,49.6", ink, 1) + circle(20, 65.4, .8, ink) + pen("18.6,69 22,67.4 25,66", ink, .7) + pen("28,46 30,52 27,60", ink, .8)
    return o


@plate("Kentucky Teamsters", "#050505", "#f8bf17", sx=(92, 284), ink="#f8bf17", decal_ink=WHITE)
def teamsters(k):
    y = "#f8bf17"
    k.add(circle(46.4, 89, 28.4, "#050505", stroke=y, sw=1.8), path("M34 38 C42 36.4 51 36.4 59 38 L48 52 L45 52 Z", y))
    h = team_horse(y)
    k.add(h, g(h, 92.8, 0, 1).replace("scale(1)", "scale(-1 1)") if "scale(1)" in g(h, 92.8, 0, 1) else f'<g transform="translate(92.8 0) scale(-1 1)">{h}</g>')
    k.add(circle(46.4, 89, 25, WHITE), circle(46.4, 89, 18.6, "#050505"))
    k.add("".join(line(46.4, 89, round(46.4 + 19 * math.cos(math.radians(a)), 1), round(89 + 19 * math.sin(math.radians(a)), 1), WHITE, 3.2) for a in range(30, 390, 60)), circle(46.4, 89, 6.6, WHITE), circle(46.4, 89, 3.6, "#050505"))
    k.add(arc_text("International Brotherhood of Teamsters", 20.2, 0, 4.6, INK, span=236, family=OLDSERIF, weight="700", cx=46.4, cy=89))
    k.over(lab(150, 139, "TEAMSTERS", 18.6, y, 145, FUT, "800"))


@plate("Kentucky Trucking", "#070a0c", WHITE, sx=(24, 276), sy=46, sh=58, decal_ink=WHITE)
def trucking(k):
    def g_(c):
        return k.lin([(0, c, 1), (.45, c, .85), (.75, c, .4), (1, c, 0)], 0, 0, 1, 0)
    for d0, d1, c in ((0, 7, "#a9adb3"), (6, 17, "#0f6a9c"), (16, 28, "#8e1a26")):
        k.add(panel(k, blob(f"0,{106 + d0}! 30,{94 + d0} 70,{82 + d0 * .8} 110,{80 + d0 * .8} 150,{88 + d0 * .7} 190,{84 + d0 * .7} 230,{62 + d0 * .8} 262,{34 + d0} 300,{10 + d0}! 300,{10 + d1}! 262,{34 + d1} 230,{62 + d1 * .8} 190,{84 + d1 * .7} 150,{88 + d1 * .7} 110,{80 + d1 * .8} 70,{82 + d1 * .8} 30,{94 + d1} 0,{106 + d1}!", g_(c))))
    k.over(lab(150, 137.6, "Nothing Without Trucking", 13, WHITE, 98, GROT, "800"))
