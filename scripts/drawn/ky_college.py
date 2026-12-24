"""Kentucky's 26 college plates, in the KYTC list's order. Marks are redrawn as
lettering or plain shapes in the school's colours; mascots reuse varsity.py and
ok_college.py."""

import math

import ok_college as okc
from emblems import ellipse
from insignia import arc_text
from kit import BLOCK, OLDSERIF, SANS, SERIF, circle, g, line, path, poly, rect, star, text
from ky import FUT, INK, WHITE, blob, clip, ky_shape, lab, panel, pen, plate, sm, small_caps
from ky_special import GROT, band

OPT = "Optima,Candara,'Gill Sans','Trebuchet MS',sans-serif"
SLABF = "Rockwell,'Roboto Slab'," + SERIF
WIN = "'Arial Black'," + SANS


@plate("AIKCU", head="#26389a", ink="#26389a", sx=(97, 284))
def aikcu(k):
    b = "#26389a"
    for i in range(14):
        a = math.radians(i * 360 / 14)
        r = 9.4 if i % 2 else 7.4
        k.add(line(round(20 + 3.4 * math.cos(a), 1), round(74.6 + 3.4 * math.sin(a), 1), round(20 + r * math.cos(a), 1), round(74.6 + r * math.sin(a), 1), b, 1.7, cap="round"))
    k.add(circle(20, 74.6, 1.5, b), lab(62, 81, "AIKCU", 18.4, b, 58, SERIF, "400"))
    k.over(lab(151, 125, "Association of Independent", 9.4, b, 118, SERIF, "700"), lab(151, 136, "Kentucky Colleges and Universities", 9.4, b, 152, SERIF, "700"))


@plate("Alice Lloyd College", head="#22409a", ink="#22409a", sx=(97, 284))
def alice_lloyd(k):
    import motifs as mo
    fade = k.lin([(0, "#fdfdfd", 0), (.68, "#fdfdfd", 0), (1, "#fdfdfd", 1)], 0, 0, 1, 0)
    a = rect(0, 0, 92, 150, "#8d9b4a") + mo.foliage(((4, 24, 86, 70, 80),), "#3f5a2c", 4, (3, 8)) + mo.foliage(((4, 24, 86, 66, 40),), "#5f7a3a", 9, (2, 5)) + rect(0, 70, 92, 46, "#c08a4a") + rect(0, 68, 92, 4, "#7d5a34")
    a += "".join(blob(f"{x},{y + 2} {x + 6},{y - 2} {x + 13},{y} {x + 14},{y + 7} {x + 7},{y + 9} {x + 1},{y + 8}", c, stroke="#5e4022", sw=.7) for x, y, c in ((2, 76, "#d6a25a"), (18, 77, "#b57a3c"), (3, 88, "#a86e36"), (19, 89, "#dcaa66"), (54, 77, "#d29a52"), (69, 78, "#b57a3c"), (55, 89, "#a86e36"), (70, 90, "#d6a25a"), (5, 100, "#c88f4c"), (20, 101, "#b0763a")))
    a += blob("50,84 62,76 74,84 82,96 88,110 90,146! 40,146! 44,120 54,106", "#d8232c", opacity=.9) + blob("0,112! 20,108 44,116 60,122 80,120 92,128! 92,150! 0,150!", "#c81e28") + blob("60,118 70,112 78,120 70,128", "#7a1118", opacity=.7) + circle(60, 124, 3, "#e8a23a", opacity=.8)
    # the bronze: a woman with bobbed hair, hands folded, in a long dress
    br, dk, hi = "#75553c", "#46301f", "#a5805c"
    a += blob("35,40! 38,37 46,37! 51,41 53,48 51,58 48,63! 51,76 52,92 51,104! 32,104! 32,90 33,76 35.6,63! 31,58 29.6,49 31,43!", br, stroke=dk, sw=.8) + blob("36,28 36.6,22 41,19.4 46,21.4 47.6,27 46.6,33! 45,38 41.6,39 38.4,37.4 36.6,34", br, stroke=dk, sw=.8)
    a += blob("36,28 36.6,22 41,19.4 46,21.4 47.6,27 46.6,31! 45,27 41,26 38,27.6 37,32", dk) + pen("35,46 36,56 41,62", dk, .8) + pen("48,46 47.6,56 43,62", dk, .8) + ellipse(42, 62, 3.6, 2, hi, stroke=dk, sw=.5) + "".join(pen(f"{x},66 {x + d},84 {x + d * 1.4},102", c, .8) for x, d, c in ((37, -1.4, dk), (40, -.6, hi), (43, .4, dk), (46, 1.2, hi))) + pen("38,41 41.6,44 45,41", hi, .7) + pen("41.6,44 41.6,58", dk, .5)
    k.add(panel(k, a + rect(0, 0, 93, 150, fade)))
    k.add(circle(33.4, 121, 17.6, "#1e3f94", stroke=INK, sw=.8), circle(33.4, 121, 12, INK, stroke=WHITE, sw=.7), arc_text("Appalachia’s Leadership College", 13.4, 0, 4, WHITE, span=196, family=SERIF, weight="600", cx=33.4, cy=121), path("M15 128 L28 120 L33 124 L38 121 L52 128 Z", WHITE, stroke=INK, sw=.5))
    k.add(text(29.4, 118.6, "A", 9, WHITE, "700", SERIF), text(34.4, 121.6, "L", 9, WHITE, "700", SERIF), text(39.6, 124.6, "C", 9, WHITE, "700", SERIF), rect(13.6, 128, 39.6, 7, WHITE, stroke=INK, sw=.8), lab(33.4, 133.4, "ALICE LLOYD COLLEGE", 4.4, INK, 36, OLDSERIF, "700"))
    k.over(lab(150, 135.6, "WWW.ALC.EDU", 12, "#22409a", 91, OPT, "800"))


@plate("Asbury University", lambda k: k.rad([(0, "#ffffff"), (.5, "#e2e3e5"), (1, "#a3a5a9")], .55, .45, .55), INK, sx=(100, 284), decal_ink=WHITE)
def asbury(k):
    p = "#4b2a77"
    band(k, 116, p)
    a = "M56 44 C60 43.4 62 45 62.6 48 L70 92 L74 93.4 L74 98 L56 98 L56 93.4 L59 93 L58 86 L40 86 L37 93 L41 93.4 L40.6 98 L8 98 L8 93.6 C16 91 22 85 30 75 Z M50 59 L42 75 L55.4 75 L53.6 60 Z"
    u = "M20 98 C21 113 36 118 50 115 C66 111 78 98 82 81.6 L88 80 L88.4 75.6 L68 75.6 L68 80 L73 81.4 C70 92 64 102 54 105.6 C44 109 36 105 38 97 L20 97 Z"
    k.add(panel(k, "".join(path(d, c, stroke=c, sw=w, join="round") for w, c in ((12, WHITE), (7.6, p)) for d in (u, a)) + path(u, WHITE) + path(a, p, stroke=p, sw=3) + path(a, WHITE)))
    k.add(path("M50 59 L42 75 L55.4 75 L53.6 60 Z", p))
    k.over(small_caps(150, 134, "ASBURY UNIVERSITY", 14, WHITE, 153, SERIF, "700", 1))


@plate("Bellarmine University", "#050505", WHITE, sx=(92, 284))
def bellarmine(k):
    m, w = "#8f0d3c", WHITE
    d = "M20 47 L88 47 C89 84 76 110 54 123 C32 110 19 84 20 47 Z"
    k.add(path(d, m, stroke=w, sw=1.2), clip(k, d, path("M54 51 L84 51 L84 78 L54 78 Z", w) + path("M26 78 L42 78 L29 90 Z M32 97 L54 78 L54 86 L36 103 Z M40 108 L54 94 L54 119 Z", w)))
    k.add(ellipse(35.6, 66, 5, 7, w), "".join(line(31, y, 40, y + 5, m, .6) + line(40, y, 31, y + 5, m, .6) for y in (58, 62, 66)), blob("35.6,60! 32,57 33.6,56 32.6,53 35,55 35.6,51.6 36.4,55 39,53 37.6,56 39.6,57", w))
    k.add(blob("62,66 63,61 67,60 69,56 73,57 76,61 78,65 75,69 70,68 65,70", m), path("M69 66 L71 66 L71.6 73 L68 73 Z", m), path("M67 88 L73 88 L71.4 93 L71 104 L69 104 L68.6 93 Z", w), blob("70,87! 66.6,84 68,80 69.6,79! 70,82 73,83 72.6,86", w))
    fl = blob("54,60! 60,68 59,76 56,82! 52,82! 49,76 48,68", w, stroke=m, sw=1) + "".join(path(sm(" ".join(f"{54 + s * a},{b}{e}" for a, b, e in ((3, 82, "!"), (6, 76, ""), (11, 75, ""), (12, 80, ""), (9, 82, "!"), (8, 79, ""), (5, 84, "!")))), w, stroke=m, sw=1) for s in (1, -1)) + rect(49.4, 82, 9.2, 2.6, w, .6, stroke=m, sw=.8) + path("M52 85 L56 85 L54 90 Z M49.6 85 L51.6 85 L50 88.6 Z M58.4 85 L56.4 85 L58 88.6 Z", w, stroke=m, sw=.6)
    k.add(fl)
    h = blob("42,42! 44,36 49,31 55,29.6! 62,32 64,39 61,46 63,51! 58,54 52,55 47,57! 48,51 47,48! 44,47", w, stroke=m, sw=1.1) + pen("43,41 50,42 53,38 61,36", m, 1) + pen("47,48 53,46 59,49", m, 1) + pen("49,52 56,50 61,51", m, .9) + pen("50,31 55,34 63,34", m, .9) + pen("45,40 50,38", m, 1.2)
    k.add(h)
    k.over(lab(150, 136.6, "BELLARMINE UNIVERSITY", 11.6, WHITE, 151, SERIF, "700"))


@plate("Berea College", head="#1a5d98", ink="#1a5d98", sx=(82, 284))
def berea(k):
    b, w = "#0c5a98", WHITE
    o = path("M42 19.6 L42.8 19.6 L43.6 31 L44.8 34 L45.6 36.6 L46.4 40 L39 40 L39.6 36.6 L40.4 34 L41.4 31 Z", b) + line(37.6, 21, 47, 21, b, .8) + path("M37 41 C38 39.6 48 39.6 49 45 L49.6 46 L35.6 46 L36.4 45 Z", b)
    for x, y, x1, h in ((36, 47, 49.4, 9), (34, 56, 51, 1), (35.4, 57.6, 50, 6), (29.6, 63.4, 56, 1.1), (30.4, 65.6, 55, 1), (32, 67, 53.4, 8), (29, 75, 57, 1), (30.6, 77, 55, 5.4), (25, 82.4, 60.6, 1.1), (25.6, 84.4, 60, 2.6), (27.6, 87, 58, 11), (23.4, 98.4, 62.4, 1.1), (24.4, 100, 61.6, .9), (25.4, 101.6, 60, 21)):
        o += rect(x, y, round(x1 - x, 2), h, b)
    o += "".join(rect(x, 48.4, 2, 5.6, w, .9) for x in (37.8, 41.6, 45.4)) + "".join(rect(x, 59, 1, 3, w) for x in (40.6, 42.2, 43.8)) + "".join(rect(x, 68, 1.6, 6.6, w) for x in (33.6, 36.6, 47.6, 50.6)) + rect(40, 69, 5.6, 5, w) + rect(41, 70, 3.6, 4, b) + rect(40, 78.4, 5.6, .7, w) + rect(40, 80, 5.6, .7, w)
    o += "".join(rect(x, 89, 1.7, 8.6, w) for x in (30, 33, 36, 48, 51, 54)) + rect(40.6, 89, 4.4, 7, w, 1) + rect(42.5, 89, .6, 7, b) + rect(40.6, 91.6, 4.4, .6, b) + rect(27, 85.2, 30, .7, w)
    o += path("M38.6 118.6 L38.6 110 C38.6 104 47.2 104 47.2 110 L47.2 118.6 Z", w) + "".join(rect(x, 107, .7, 11, b) for x in (40.4, 42.6, 44.8)) + "".join(rect(39.4, y, 7, .7, b) for y in (110, 112.6, 115.2)) + "".join(rect(x, 100, .8, .9, w) for x in range(26, 61, 2))
    k.add(o)
    k.over(small_caps(150, 137, "Berea College", 18.4, "#1a5d98", 138, OLDSERIF, "500"))


@plate("Brescia University", lambda k: k.lin([(0, "#eab61d"), (.3, "#f2cc62"), (.8, "#fdf1cf"), (1, "#ffffff")], 0, 0, 1, 0), "#1c6fb4", sx=(96, 284), ink="#1c5a9c")
def brescia(k):
    b = "#1c6fb8"
    k.add(path("M18 8 L282 8 C288 8 292 12 292 18 L292 132 C292 138 288 142 282 142 L18 142 C12 142 8 138 8 132 L8 18 C8 12 12 8 18 8 Z", "none", stroke=b, sw=2))
    cat = "31,49! 34,46.6 40,46.6 44,49! 53,50 61,55 68,61 77,64 84,69! 84.6,74 82,79 76,80! 72,85 64,88 56,86! 50,88 45,87! 40,84 36,86! 34,82 28,84! 29,78 23,76! 25,71 21,66! 25,63 26,56"
    k.add(path(sm(cat), INK, stroke=INK, sw=2.4), path(sm(cat), b), blob("31,50.6! 34,48.4 39,49 41,52 36,56 31,58!", INK), blob("33.6,52 36.6,50.4 38,52.4 34,55", "#e2b23a"))
    k.add(blob("44,51! 53,53 60,58 66,62! 58,61 51,57! 47,55", "#d9b04a"), blob("30,60! 38,58 46,60 50,64! 42,63 34,66! 38,70 40,76! 32,72 28,66", "#0f4a86"), blob("50,56.6! 55,57 59,60! 56,61.6 51.6,60!", INK), circle(55.4, 59.2, 1, WHITE))
    k.add(blob("48,70! 54,68 64,69 72,71 79,71! 80,75 76,78! 70,80 64,83 57,84 52,80! 49,76", INK), blob("51,71! 57,70 66,71 76,73! 70,74.6 66,73.6 63,77! 61,73.6 56,73.4 54,76.6!", WHITE), blob("56,83! 58,79 60,81.6! 66,79 68,77! 70,79.6 64,82.6", WHITE), blob("77,64! 84,68.6 84.6,74 80,73 76,69", INK), pen("68,65 74,67.6 77,70", "#d9b04a", 1.1))
    for c, w in ((INK, 4.4), (WHITE, 1.8), (b, None)):
        k.add(lab(49.6, 101, "BEARCATS", 15.4, c, 76, SLABF, "900", stroke=c if w else None, sw=w))
    k.over(small_caps(150, 129, "Brescia University", 14, b, 146, OPT, "800", .84), small_caps(150, 138.4, "Owensboro, Kentucky", 9, b, 116, OPT, "700", .84))


@plate("Campbellsville University", sx=(97, 284), ink="#6e2338")
def campbellsville(k):
    m = "#74283e"
    k.add(lab(26, 86, "C", 52, m, 39, OLDSERIF, "500"), lab(70, 86, "U", 51, m, 40, OLDSERIF, "500"))
    s = INK
    k.add(path("M47 32 L47.6 32 L47.8 36 L50 60 L52 64 L51 66 L51.6 75 L54 77 L54 80 L40 80 L40 77 L42.6 75 L43.2 66 L42.2 64 L44.2 60 L46.8 36 Z", s, stroke=WHITE, sw=1.4), path("M47.2 72 L68 92 L62 92 L47.2 79.6 L32.4 92 L27 92 Z", s, stroke=WHITE, sw=1), circle(47.2, 88.4, 5.4, WHITE, stroke=s, sw=.8), circle(47.2, 88.4, 3.6, "none", stroke=s, sw=.6), path("M47.2 85.6 L49.6 90 L44.8 90 Z", "none", stroke=s, sw=.6), rect(45.2, 66.6, 1.3, 5, WHITE, .5), rect(48, 66.6, 1.3, 5, WHITE, .5), line(43, 75, 51.4, 75, WHITE, .5), line(30, 91.6, 36, 91.6, s, 1), line(58, 91.6, 66, 91.6, s, 1))
    k.add(lab(48.6, 101.6, "campbellsville.edu", 9.4, INK, 75, OLDSERIF, "700"))
    k.over(lab(151, 130.6, "CAMPBELLSVILLE", 14.4, m, 143, SERIF, "500"), lab(151, 141.4, "UNIVERSITY", 12, m, 81, SERIF, "500"))


@plate("Centre College", "#050505", INK, sx=(93, 284), sy=43, sh=62, decal_ink=INK)
def centre(k):
    y = "#fed700"
    k.add(panel(k, rect(0, 0, 300, 34.6, y) + rect(0, 115.4, 300, 40, y) + rect(0, 34.6, 300, .8, WHITE) + rect(0, 114.6, 300, .8, WHITE)))
    k.add(panel(k, clip(k, "M0 35.6 L300 35.6 L300 114.6 L0 114.6 Z", circle(38, 75, 52, "none", stroke="#3a3a3a", sw=1) + circle(38, 75, 38, "none", stroke="#3a3a3a", sw=.7) + "".join(line(28, 48, round(28 + 16 * math.cos(a), 1), round(48 + 16 * math.sin(a), 1), "#2e2e2e", .8) for a in [i * .42 for i in range(15)]) +
                              "".join(ellipse(80 + (2 if i % 2 else -2), 58 + i * 5, 3, 1.2, "#333333", rotate=40 if i % 2 else -40) for i in range(11)))))
    k.add(panel(k, ""))
    w = WHITE
    k.add(path("M50 46 L71.6 52 L71.6 56 L28.4 56 L28.4 52 Z", w), rect(29.6, 57, 41, 2, w), "".join(rect(x, 59.6, 3, 13, w) for x in (30.6, 35.6, 40.6, 56.4, 61.4, 66.4)), rect(29, 73, 42, 1.6, w), path("M46.6 66 L50 63 L53.4 66 L52.6 74.6 L47.4 74.6 Z", w), rect(49, 67, 2, 7.6, INK), circle(50, 61.4, 1.6, w), line(47, 75.6, 53, 75.6, w, .8))
    k.add(small_caps(49.6, 95.4, "Centre", 21, w, 73, SERIF, "500", .82), lab(50, 103.6, "COLLEGE", 8, w, 54, OPT, "600"))
    k.over(lab(150, 137, "CENTRE.EDU", 14.6, INK, 97, OPT, "800"))


@plate("Eastern Kentucky University", lambda k: k.lin([(0, "#a40046"), (.35, "#8a0038"), (1, "#5a0a26")]), WHITE, decal=True, sx=(96, 284))
def eku(k):
    k.add(g(lab(0, 0, "EKU", 23, WHITE, 66, WIN, "900", style="italic"), 48, 80), path("M14 83.6 L79 81.6 L74 84.4 L12.4 86 Z", WHITE))
    k.over(lab(150, 128, "EASTERN KENTUCKY", 10.4, WHITE, 134, SLABF, "700"), lab(150, 139, "UNIVERSITY", 10.4, WHITE, 80, SLABF, "700"))


@plate("Georgetown College", "#050505", WHITE, sx=(88, 284))
def georgetown(k):
    o = "#f15a29"
    d = "M23.6 40 L74.6 40 L74.6 96 C70 102 58 104 49 109 C40 104 28 102 23.6 96 Z"
    k.add(path(d, INK, stroke=WHITE, sw=2), clip(k, "M26 42.6 L72 42.6 L72 94.6 C67 99.6 57 101.6 49 106 C41 101.6 31 99.6 26 94.6 Z", rect(20, 38, 60, 75, WHITE) + path("M20 38 L64 38 L36 112 L20 112 Z", o)))
    k.add(lab(41, 80, "G", 43, INK, 28, WIN, "900"), lab(58.6, 97, "C", 43, INK, 26, WIN, "900"))
    k.over(lab(150, 130, "GEORGETOWN COLLEGE", 13, o, 151, GROT, "900"), lab(150, 140, "WWW.GEORGETOWNCOLLEGE.EDU", 8.4, WHITE, 150, GROT, "600"))


@plate("KCTCS", lambda k: k.rad([(0, "#0a6fae"), (.6, "#0a5f9a"), (1, "#0a4274")], .5, .5, .7), WHITE, sx=(88, 284), edge="#4a5a68", ink=WHITE)
def kctcs(k):
    gr, bl = "#85817a", "#86a2d0"
    k.add(panel(k, clip(k, "M7 7 L293 7 L293 143 L7 143 Z", g(ky_shape(28, 37, 232, gr), 0, 0)) + rect(0, 0, 0, 0, gr)))
    r = ""
    for i in range(17):
        a = math.radians(180 + 5 + i * 10.6)
        ln = (84, 62, 74, 56, 70, 58, 78, 62, 92, 64, 84, 62, 80, 60, 88, 66, 80)[i]
        x, y = 146 + ln * math.cos(a), 143 + ln * math.sin(a)
        nx, ny = -math.sin(a) * 2.6, math.cos(a) * 2.6
        bx, by = 146 + 26 * math.cos(a), 143 + 26 * math.sin(a)
        r += poly([(round(bx + nx, 1), round(by + ny, 1)), (round(x, 1), round(y, 1)), (round(bx - nx, 1), round(by - ny, 1))], bl)
    k.add(panel(k, r + circle(146, 143, 26, bl) + circle(146, 143, 24.4, "#0a5f9a")))
    k.add(ky_shape(18.6, 54, 48, "#f0ab1c"), *(line(43, 75, round(43 + 20 * math.cos(math.radians(a)), 1), round(75 + 15 * math.sin(math.radians(a)), 1), "#0a6fae", 1) for a in range(190, 355, 16)), clip(k, "M34 60 L52 60 L52 75.4 L34 75.4 Z", circle(43, 75.4, 5, "#0a6fae")))
    k.add(lab(43, 85, "KENTUCKY", 10.4, WHITE, 57, FUT, "900"), lab(43, 90, "COMMUNITY & TECHNICAL", 3.9, WHITE, 47, FUT, "700"), lab(43, 97, "COLLEGE SYSTEM", 7, WHITE, 58, FUT, "900"))


@plate("Kentucky Christian University", lambda k: k.lin([(0, "#fbd57e"), (.3, "#fff1cc"), (.6, "#fad883"), (1, "#fff3d6")], 0, 0, 1, .3), WHITE, sx=(94, 284), decal_ink=WHITE, sy=42, sh=62, ink=INK)
def kcu(k):
    r = "#ed1c24"
    k.add(panel(k, rect(0, 0, 300, 34.6, "#9d1420") + rect(0, 115, 300, 40, "#050505")))
    k.add(panel(k, "".join(line(round(48 + 30 * math.cos(math.radians(a)), 1), round(74 + 30 * math.sin(math.radians(a)), 1), round(48 + (45 + a % 3 * 2) * math.cos(math.radians(a)), 1), round(74 + (45 + a % 3 * 2) * math.sin(math.radians(a)), 1), "#f0a51e" if 0 < a % 360 < 180 else "#e8862a", 1) for a in range(0, 360, 8))))
    for c, w in ((WHITE, 9), (INK, 6), (r, None)):
        for ch, x, y, n in (("K", 25, 78, 24), ("C", 47.6, 75, 21), ("U", 69, 78, 23)):
            k.add(lab(x, y, ch, 44, c, n, SLABF, "900", stroke=c if w else None, sw=w))
    k.add(g(okc.knight_helm(red=r), 20, 71, .5))
    k.over(lab(150, 134, "Kentucky Christian University", 13.6, WHITE, 151, "'Palatino'," + SERIF, "600"))


@plate("Kentucky State University", "#050505", WHITE, decal=True, sx=(97, 284))
def kentucky_state(k):
    ch, gn, y, w = "#38342f", "#176b3c", "#f4e61a", "#e8eae6"
    k.add(blob("49,49! 38,58 26,68 17,78 9,86 12,95 19,104 25,109.4! 21,100 23,92 28,84! 34,74 42,64 50,52", gn, stroke=w, sw=.9), blob("48,50! 36,58 22,68 14,78 9,88 13,97! 13,88 20,78 32,68 44,58", gn, stroke=w, sw=.8))
    k.add(blob("49,57! 42,68 34,78 29,89! 35,82 39,78! 36,88 36,100! 40,94 42,90! 45,98 49,102! 46,90 46,74", y, stroke=w, sw=.8))
    k.add(blob("43,43! 45,47 48,48.6! 51,43 54.4,36.6! 57,42 60,46! 66,50 72,54 73,59! 77,68 83,76 92,84! 90,90 84,92 78,90 71,86 62,82! 59,84 56,92 48.6,102.6! 45,90 45,76 47,62 48,52", ch, stroke=w, sw=.9))
    k.add(pen("52,50 58,54 64,60 72,70", "#6f6a62", 1.1), pen("50,70 53,80 58,80", "#6f6a62", 1), "".join(pen(f"{x},{70 + i} {x + 1.6},{80 + i * .4}", "#6f6a62", .8) for i, x in enumerate((52, 55, 58, 61))), blob("67,56! 70,55 72.4,57.6! 70,59.6", w), circle(70.2, 57.4, .8, INK), blob("85,83 88,83.6 88,86", "#8f8a82"), pen("78,86.6 84,88 89,87", "#8f8a82", .7), pen("49,84 51,92 49,98", "#6f6a62", 1))
    k.over(lab(151, 139, "KENTUCKY STATE", 16, WHITE, 145, SLABF, "900"))


@plate("Kentucky Wesleyan College", "#412b7c", WHITE, sx=(94, 284))
def kentucky_wesleyan(k):
    w, p = WHITE, "#412b7c"
    k.add(path("M51 41 L51.4 41 L52 47 L57.6 54.6 L57.6 56.6 L45 56.6 L45 54.6 L50.4 47 Z", w), rect(46, 57, 10.6, 9.4, w), rect(44.6, 66.4, 13.4, 1.6, w), path("M42 71 L45 68 L57.6 68 L60.6 71 Z", w), "".join(rect(x, 58.6, 2, 6.4, p, .9) for x in (47.4, 50.4, 53.4)), circle(51.3, 53, 1.3, p))
    k.add(lab(50.6, 81.4, "KENTUCKY", 8.4, w, 47, SERIF, "400"), lab(50.6, 93.4, "WESLEYAN", 13, w, 72, SERIF, "400"), lab(50.6, 102.6, "COLLEGE", 8.4, w, 39, SERIF, "400"), line(31.4, 107, 43, 107, w, .5), line(59, 107, 70.6, 107, w, .5), text(51, 108.8, "1858", 5, w, "400", SERIF, ls=.6))
    k.over(lab(151, 138.4, "KWC.EDU", 21, WHITE, 96, SERIF, "400"))


def arches(c, hub, ribs=True):
    """Lindsey Wilson's chapel arches, drawn in a 44 x 45 box."""
    o = path("M0 45 L0 20 C0 -6 44 -6 44 20 L44 45 Z", "none", stroke=c, sw=2)
    o += path("M3 43 L3 28 C12 18 32 18 41 28 L41 43 Z", "none", stroke=c, sw=1.6) + path("M22 5 C10 10 5 16 3 26 M22 5 C34 10 39 16 41 26 M6 12 C16 10 30 14 38 24 M38 12 C28 10 14 14 6 24", "none", stroke=c, sw=1.8)
    o += path("M22 8 C17 12 14 17 13.4 22 M22 8 C27 12 30 17 30.6 22 M16 12 C22 14 27 18 29 22 M28 12 C22 14 17 18 15 22", "none", stroke=hub, sw=1.8)
    return o + "".join(rect(x, 25, 1.8, 18, c) for x in (9, 14, 19.4, 22.8, 28, 33)) + path("M19 43 L19 36 C19 32 25 32 25 36 L25 43", "none", stroke=c, sw=1.4)


@plate("Lindsey Wilson University", "#075b98", WHITE, decal=True, sx=(92, 284), sy=44, sh=60)
def lindsey_wilson(k):
    t = "#c7b783"
    k.add(panel(k, rect(0, 0, 300, 24.6, t) + rect(0, 122.6, 300, 30, t) + clip(k, "M0 24.6 L300 24.6 L300 122.6 L0 122.6 Z", g(arches("#0a74b8", "#0a74b8"), 172, 30, 3.1))))
    k.add(g(rect(-1, -2, 46, 48, "none") + arches(WHITE, t), 27.6, 34.6, .98))
    for w, y, s, n in (("LINDSEY", 91.6, 13, 60), ("WILSON", 105.4, 13, 60), ("UNIVERSITY", 114.6, 7.4, 60)):
        k.add(lab(49.4, y, w, s, WHITE, n, FUT, "600"))
    k.over(lab(116.4, 138.4, "EVERY STUDENT", 11.4, "#075b98", 89, OPT, "800"), lab(193.6, 138.4, "EVERY DAY", 11.4, "#075b98", 57, OPT, "500"))


@plate("Midway University", "#0555a9", WHITE, sx=(96, 284))
def midway(k):
    y, b, w = "#ffd057", "#0555a9", WHITE
    d = "M40.6 50 C46 49.4 49 48.4 51 47 C53 48.4 56 49.4 61.6 50 L61.6 64 C61 71 56 75 51 77.6 C46 75 41 71 40.6 64 Z"
    k.add(path(d, b, stroke=w, sw=1.4), path("M43 56 L59 56 L59 64 C58.4 69 55 72.4 51 74.6 C47 72.4 43.6 69 43 64 Z", y), path("M51 56 L51 63 M43 69 L51 63 L59 69", "none", stroke=b, sw=1.3), circle(51, 63, 3.6, b), star(51, 63, 2.7, y), lab(51, 54, "1847", 4.4, y, 13, SANS, "700"))
    k.add(lab(51, 90, "MIDWAY", 14, w, 71, OLDSERIF, "700"), lab(51, 99, "UNIVERSITY", 8.4, w, 59, OLDSERIF, "700"))
    k.over(lab(151, 134, "MIDWAY.EDU", 11, WHITE, 88, SLABF, "700"))


def eagle_front(ink="#1b3f7a", y="#ffd21f"):
    """A white eagle's head seen from the front, about 26 x 25, centred."""
    o = blob("0,-12! 6,-12 8,-10! 13,-9.6 11,-5! 13.4,-2 10.6,0! 12.4,4 8.4,5! 7,8 5,8! 3,12 0,13.6! -3,12 -5,8! -7,8 -8.4,5! -12.4,4 -10.6,0! -13.4,-2 -11,-5! -13,-9.6 -8,-10! -6,-12", WHITE, stroke=ink, sw=1)
    o += path("M-9 -5 L-2.6 -1.6 L-3 1.4 L-7.6 -.6 Z M9 -5 L2.6 -1.6 L3 1.4 L7.6 -.6 Z", ink) + circle(-4.6, -.6, .9, y) + circle(4.6, -.6, .9, y)
    return o + blob("0,-1! 3,1 4,4.6! 2.6,8 0,12! -2.6,8 -4,4.6! -3,1", y, stroke=ink, sw=.8) + pen("-3.6,5 0,6.6 3.6,5", ink, .7)


@plate("Morehead State University", lambda k: k.lin([(0, "#0b3d86"), (.3, "#0a59a8"), (1, "#0a7cc4")]), WHITE, sx=(92, 284))
def morehead(k):
    m = "M24 57 L42 57 L48 72 L56 57 L73 57 L73 65 L70.6 66 L76 85 L80 86 L80 92 L58 92 L58 85 L60.6 84 L58 74 L50 88 L43 88 L36.6 74 L33 84 L35.6 85 L34.6 92 L13 92 L14.6 85.6 L18.6 84.6 L25 66 L23 65 Z"
    for c, w in (("#4a4a4c", 7), (INK, 5), ("#ffd21f", 2.6)):
        k.add(path(m, c, stroke=c, sw=w, join="round"))
    k.add(path(m, k.lin([(0, "#0a66b8"), (.5, "#083f88"), (1, "#0a59a8")])), g(eagle_front(), 71, 81.6, 1.04))
    k.over(lab(150, 137.6, "MOREHEAD STATE", 15, "#ffd21f", 151, SLABF, "900"))


@plate("Murray State University", "#020046", WHITE, sx=(94, 284), decal_ink=INK)
def murray(k):
    y, n = "#fdc01f", "#020046"
    band(k, 117, y)
    m = "M15 50.6 L36 50.6 L48.6 74 L61 50.6 L82 50.6 L78 58 L81 102 L62 102 L60.6 78 L49 100 L36.6 78 L35 102 L16 102 L19.6 58 Z"
    k.add(path(m, y, stroke=y, sw=2.4, join="round"), path(m, n, stroke=n, sw=.2), path("M20 53 L35 53 L48.6 78 L62 53 L77 53 L74.6 58.6 L77.6 99 L65 99 L62.6 70 L49 95 L34.6 70 L32.6 99 L19.6 99 L22.6 58.6 Z", y), path("M20 53 L24 53 L26 58.6 L23 99 L19.6 99 L22.6 58.6 Z M73 53 L77 53 L74.6 58.6 L77.6 99 L74 99 L71.4 58.6 Z", WHITE))
    # a racehorse coming head on, its jockey crouched above
    k.add(blob("48.6,34 53,36 55,41 58,47 57,52! 60,60 58,68 55,72! 57,82 54,88! 55,96 52,100! 53,106 48,109! 45,106 46,100! 42,92 44,86! 40,78 42,72! 38,66 38,58 41,52! 39,48 42,41 44,36", n, stroke=y, sw=1.2))
    k.add(blob("48.6,36 51.6,38 52,42 48.6,44 45,42 45.6,38", y), blob("44,46 53,46 55,50 48.6,52 42.6,50", y), blob("45,54! 43,50 46.6,52! 50.6,52 54,50 52.4,54! 53,60 51,66 48.6,67.6 46,66 44.6,60", y), circle(46.4, 57.4, .9, n), circle(51, 57.4, .9, n), pen("47,64.6 48.6,65.4 50.4,64.6", n, .7), pen("45,72 44,80 47,88", y, 1.2), pen("53,74 54,82 50,92 49,100", y, 1.2), pen("49,70 50,80", WHITE, .8), blob("47.6,103 50,103 50.4,107 47.6,107", y))
    k.over(lab(150, 135.6, "MURRAY STATE UNIVERSITY", 12.6, INK, 153, SANS, "800"))


@plate("Northern Kentucky University", "#050505", "#fdc02c", sx=(92, 284))
def nku(k):
    y = "#fdc02c"
    k.add(panel(k, path("M0 0 L46 0 L0 80 Z", k.lin([(0, y), (.4, "#f2b52a"), (1, "#4a3a14")], 0, 0, .3, 1)) + path("M46 0 L58 0 L28 54 L16 52 Z", k.lin([(0, "#f4f4f6"), (.5, "#9a9aa0"), (1, "#0a0a0a")], .6, 0, .3, 1))))
    w = WHITE
    k.add(path("M13 66 L20 66 L37 85 L37 68 L33 67.4 L33 66 L44 66 L44 67.4 L40 68 L40 91 L37 91 L18.6 70.6 L18.6 89 L22 89.6 L22 91 L12.6 91 L12.6 89.6 L16 89 L16 68.6 Z", w), path("M46 67.4 L46 66 L58 66 L58 67.4 L55.4 68.4 L43 77.4 L57 90 L62 92 L62 93.4 L55 93.4 L40 79 L40 76 L51 68 Z", w), path("M56 66 L63.6 66 L63.6 67.4 L61 68 L61 83 C61 91.6 75 91.6 75 83 L75 68 L72 67.4 L72 66 L80 66 L80 67.4 L77.4 68 L77.4 83 C77.4 94.6 57.6 94.6 57.6 83 L57.6 68 L56 67.4 Z", w))
    k.add(blob("65.6,60! 71,64 72.6,70 70.6,76 67,79.4! 68,75 67,72! 65,75 65.6,79.4! 62,75 62.4,69 66,65", y))
    k.over(lab(150, 129, "NORTHERN KENTUCKY UNIVERSITY", 11, y, 154, GROT, "800"))


@plate("Spalding University", lambda k: k.lin([(0, "#0a4a90"), (.3, "#0a56a4"), (.7, "#0a56a4"), (1, "#0a2a5c")], 0, .3, 1, 0), WHITE, sx=(90, 284))
def spalding(k):
    k.add(path("M17 36.6 L75 36.6 L75 92 C75 108 62 116.6 46 116.6 C30 116.6 17 108 17 92 Z", WHITE), path("M22 41.6 L44.6 41.6 C37 46 33 52 34.6 60 C36.6 72 49 78 49 94 C49 103 44 110 36 110.6 C26 109 22 101 22 90 Z", "#ffd20a"), path("M48 41.6 L70 41.6 L70 90 C70 103 60 111 43 111.6 C54 107 60 100 60 90 C60 74 43 66 43 51 C43 46 45 43 48 41.6 Z", "#0a50a0"))
    k.over(small_caps(150, 135, "SPALDING UNIVERSITY", 11.6, WHITE, 130, OPT, "700", 1))


@plate("Thomas More University", head=WHITE, sx=(98, 284), sy=43, sh=66, ink=INK, decal=True)
def thomas_more(k):
    b, gr = "#1057a5", "#b9bcc2"
    k.add(panel(k, rect(0, 0, 300, 35.6, b) + rect(0, 128, 300, 30, b)))
    k.add(path("M46 26 L55 26 L55 29 L71 30 L71 62 C70 70 60 74 50.4 79.6 C41 74 31 70 30 62 L30 30 L46 29 Z", WHITE), path("M47.6 27.6 L53.4 27.6 L53.4 30.6 L69.4 31.6 L69.4 62 C68 68.6 59 72.4 50.4 77.6 C42 72.4 33 68.6 31.6 62 L31.6 31.6 L47.6 30.6 Z", b))
    k.add(path("M34 35.6 L47 35.6 L47 50 Z M67 35.6 L54 35.6 L54 50 Z M34 64 L43 68 L43 54 L34 46 Z M67 64 L58 68 L58 54 L67 46 Z", gr), path("M33.4 38 L47 53 L47 58 L33.4 44 Z M67.6 38 L54 53 L54 58 L67.6 44 Z", WHITE), rect(47.4, 34, 1, 39, WHITE), rect(52.6, 34, 1, 39, WHITE), path("M33.6 33.4 L67.4 33.4", "none", stroke=WHITE, sw=.8))
    for w, y, s, n in (("THOMAS", 92.4, 13, 73), ("MORE", 104.6, 13, 52), ("UNIVERSITY", 114.4, 9, 81)):
        k.add(lab(50.4, y, w, s, INK, n, OPT, "500"))
    k.over(small_caps(151, 139, "THOMASMORE.EDU", 11, WHITE, 111, OPT, "700", 1))


def portico(c):
    """A temple front seen from below its corner, in a 38 x 38 box."""
    return path("M0 9 L12 0 L38 21 L38 24.6 L34 22 L13 6 L2 13 Z M4 14 L13 8 L36 25 L36 28 L13 12 L5 17 Z M4 19 L9.4 16 L8.4 37 L2 38 Z M14.6 17 L18.6 19.4 L18.6 36 L13.6 36.6 Z M22 21.6 L25 23.6 L25.6 36 L22 36.4 Z M28 25 L30.4 26.6 L31.4 36.4 L28.6 36.6 Z M32.6 28 L34.4 29.4 L36 37 L33.4 37 Z", c)


@plate("Transylvania University", "#a9062f", WHITE, sx=(94, 284), ink=WHITE)
def transylvania(k):
    k.add(panel(k, g(portico("#b23746"), 14, -10, 4.9)))
    k.add(g(portico(WHITE), 31.6, 40, .96), lab(50, 95, "TRANSYLVANIA", 15, WHITE, 81, GROT, "900"), lab(50.6, 102.6, "UNIVERSITY", 5.8, WHITE, 61, SANS, "700"))
    k.over(lab(144.6, 135.4, "FOUNDED", 13, WHITE, 70, OPT, "700"), lab(206, 135.4, "1780", 14, WHITE, 32, OPT, "700"))


@plate("Union Commonwealth University", sx=(88, 284), ink="#f15a24")
def union_commonwealth(k):
    o = "#f15a24"
    k.add(panel(k, blob("0,14! 14,10 26,14 38,9 52,13 64,18 82,24! 72,36! 56,30 40,33 24,30 10,34 0,32!", "#b9babc") + blob("0,26! 14,22 28,28 42,22 58,28 76,32! 74,37! 44,33 20,35 0,35!", "#97989b") + blob("222,24! 238,14 252,10 266,16 280,14 300,24! 300,38! 280,32 262,36 244,32 226,34!", "#b9babc") + blob("228,32! 246,24 262,28 280,22 300,30! 300,37! 270,33 248,36!", "#97989b")))
    k.add(path("M9.6 36.4 L36 36.4 L36 47 L34.4 47 L34.4 88 L40 93.4 L46.4 93.4 L52 88 L52 47 L50.4 47 L50.4 36.4 L76.6 36.4 L76.6 47 L73.6 47 L73.6 98 L58 113.4 L28 113.4 L12.6 98 L12.6 47 L9.6 47 Z", o))
    k.over(lab(150, 131, "Union Commonwealth University", 10.4, INK, 152, SLABF, "600"), lab(150, 138.8, "unionky.edu", 6.6, o, 39, SANS, "800"))


@plate("University of Pikeville", "#3c3834", WHITE, decal=True, sx=(98, 284))
def pikeville(k):
    o = "#f26a2b"
    band(k, 116.4, o)
    pts = [("U", 21.6, 1.6), ("P", 35.4, .4), ("I", 45.4, 0), ("K", 56.6, .2), ("E", 72, 1.4)]
    d = "M13 51 C38 42 68 42 92 50 L90 58 L92 80 L74 70 C60 65 40 65 26 69 L12 78 L15 60 Z"
    for c, w in ((WHITE, 5), (INK, 3)):
        k.add(path(d, c, stroke=c, sw=w, join="round"))
    k.add("".join(g(text(0, 0, c, 23, o, "900", BLOCK), x, 66 + y, 1, rotate=(x - 47) * .22) for c, x, y in pts))
    k.add(blob("30,72 34,69 39,71! 46,68 56,68 64,71! 69,69 73,73 71,79! 74,86 71,92! 66,98 62,104! 56,111 51.6,112.6 47,111 41,104! 37,98 32,92! 30,86 33,79!", INK, stroke=WHITE, sw=1.4))
    k.add(blob("33,74 36,72 39,75 36,79", "#5a5550"), blob("70,74 67,72 64,75 67,79", "#5a5550"), blob("42,74! 50,72 60,74! 56,80 52,84! 48,80", "#3c3834"), blob("37,80! 43,82 48,90! 44,96 40,92", "#3c3834"), blob("66,80! 60,82 55,90! 59,96 63,92", "#3c3834"))
    k.add(blob("51.6,87! 54,92 58,102! 56,108 51.6,110 47,108 45,102! 49,92", o), blob("47.6,101 51.6,99.6 55.6,101 54,104.6 51.6,106 49,104.6", INK), pen("51.6,106 51.6,108", INK, .9), path("M42.6 89.6 L48.4 91.6 L43.6 92.6 Z M60.6 89.6 L54.8 91.6 L59.6 92.6 Z", o))
    k.over(small_caps(151, 131.6, "University of Pikeville", 17, WHITE, 129, GROT, "900", .82), lab(152, 139.4, "www.UPIKE.edu", 6, WHITE, 42, SANS, "700"))


def patriot(n="#1f3f7a", r="#b5172c", w=WHITE, gr="#d3d6db"):
    """A Revolutionary soldier in a tricorn, facing right, native to plate 107."""
    o = blob("9,58! 14,64 22,63 27,60! 26,54 28,49! 32,52 36,50! 42,44 52,43 62,46 76,49 91,52! 84,62 72,73! 70,78 66,82 66,86! 64,90 60,92! 52,91 46,93 48,100! 40,94 36,104 34,108! 26,100 21,86 21,72! 14,72 9,64", gr, stroke=gr, sw=3)
    o += blob("9.6,58! 15,63 23,62 29,59! 31,64 31,70 30,76! 24,72 17,72 12,68!", n) + blob("20,70! 25,74 30,76 34,84! 38,92 36,100 33.6,105! 26,96 21,84", w, stroke=n, sw=1.8) + blob("34,82! 40,90 48,92 46,96! 40,92 35,100! 33,92", n)
    o += blob("34,62! 44,60 58,64 66,70! 68,74 70,78! 66,79 67,82! 64,84 66,86! 63,91 56,90 48,88 42,82 37,76", w, stroke=n, sw=1.6)
    o += blob("36,68 40,65 43,68 41,73 38,74", w, stroke=n, sw=1.3) + pen("46,68 44,76 48,84", n, 1.5) + pen("54,72 60,70! 64,73!", n, 2) + pen("57,76 61,75.6", n, 1.4) + pen("58,85 62,83 65,84", n, 1.4) + pen("52,80 54,85", n, 1.2) + pen("66,72 68.6,77.6 65,79", n, 1.1)
    o += blob("28,48.6! 32,52 37,50! 44,44 56,45 70,49 90,52.6! 80,64 69,74! 60,68 46,63 34,62! 28,58", r, stroke=n, sw=1.8) + pen("35,56 46,50 60,52 78,54 88,53", n, 1.6) + blob("37,50! 45,44.6 58,46! 48,49 41,54!", "#d23446")
    return o + star(31.4, 90.4, 4.6, r) + text(58.4, 63, "U", 11, w, "700", SERIF) + text(65, 67, "C", 11, w, "700", SERIF)


@plate("University of the Cumberlands", head=WHITE, decal=True, sx=(97, 284), sy=43, sh=58, ink="#1f3f7a")
def cumberlands(k):
    b = "#1c3f7c"
    k.add(panel(k, rect(0, 0, 300, 34, "#b1182b") + rect(0, 124, 300, 30, b)), patriot())
    k.over(lab(151, 121.8, "GO PATRIOTS!", 8.8, "#b1182b", 62, SLABF, "800"), lab(151, 129.6, "UNIVERSITY OF THE", 4.4, WHITE, 74, OPT, "500"), lab(151, 139.4, "CUMBERLANDS", 10.6, WHITE, 80, SERIF, "500"))


def big_red(r="#d9242e", dk="#a3121c", ink=INK):
    """A cheerful furry red blob with thick arms and white sneakers, native to plate 108."""
    body = "48,40 58,43 65,50 68,58! 74,60 78,56! 77,52 82,50 84,53! 89,54 90,58! 88,61 84,64! 76,68 70,68! 74,78 73,88 68,94! 62,98 48,99 34,97! 27,92 26,82 28,74! 24,76 21,80! 18,82 16,79! 12,78 13,74! 10,71 13,68! 18,68 22,69! 27,64 31,58! 34,48 40,42"
    o = path(sm(body), WHITE, stroke=WHITE, sw=5, join="round") + blob("23,106 26,99 36,96 47,100 49,107 44,109.6 28,109.6", WHITE, stroke=ink, sw=1) + blob("51,107 53,100 62,96 72,99 77,106 72,109.6 56,109.6", WHITE, stroke=ink, sw=1)
    o += path(sm(body), r, stroke=ink, sw=1.1) + pen("30,100 36,103 44,104", ink, .7) + pen("56,104 64,103 70,100", ink, .7) + pen("38,92 40,97", dk, 1) + pen("60,92 58,97", dk, 1) + pen("50,90 49.6,98", ink, .9)
    o += blob("36,58! 42,62 56,62 64,57! 62,68 55,73 48,73 40,70", ink) + blob("44,70 50,67 56,70 50,73", "#e8606a")
    for x in (44, 55):
        o += circle(x, 52, 4.6, WHITE, stroke=ink, sw=.9) + circle(x + .8, 52.6, 1.9, ink)
    o += blob("36,75! 50,77.4 64,75! 63,85 50,87 37,85!", ink) + lab(50, 84.6, "WKU", 9.4, WHITE, 24, SLABF, "900")
    return o + "".join(pen(p, dk, .8) for p in ("33,64 31,70", "68,64 71,72", "41,45 38,49", "60,46 63,50", "30,88 33,92", "70,86 67,91"))


@plate("Western Kentucky University", "#ee2229", WHITE, sx=(98, 284))
def wku(k):
    d = "#a91319"
    k.add(panel(k, g("", 0, 0) +
                pen("100,30 140,20 190,24 240,18 286,10! 270,44 264,80 250,112 236,132! 214,128 196,116 160,102 120,98 90,104", d, 4) + pen("236,120 244,92 250,60", d, 3) + g(lab(0, 0, "WKU", 58, d, 120, SLABF, "900"), 162, 76, 1, rotate=2) + blob("100,76! 140,84 190,88 236,82! 224,96 180,98 130,92!", d, opacity=.7) +
                "".join(blob(f"{x},{y} {x + 10},{y - 4} {x + 18},{y + 1} {x + 16},{y + 8} {x + 4},{y + 9}", "#ee2229", stroke=d, sw=2) for x, y in ((28, 116), (30, 126), (34, 135))) + pen("40,108 44,100 60,96", d, 3)))
    k.add(big_red())
    k.over(small_caps(151, 133, "Western Kentucky University", 14, WHITE, 151, GROT, "600", .84))
