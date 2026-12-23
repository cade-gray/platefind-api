"""Texas state sponsored college plates, Abilene Christian to West Texas A&M. The
schools' marks are plain lettering and generic mascots in their colours; tx_campus.py
has the My Plates college designs."""

import math

import varsity as v
from ar import _wolf_head
from insignia import arc_text
from kit import SANS, circle, g, line, path, poly, rect, star
from tx import INK, SHAPE, WHITE, blob, card, clip, panel, pen, state, words
from tx_service import NUM

CX = 184.4
SHEET = "#dbe2ea"


def small_caps(body, x0, x1, base, cap, fill, face="roman", low=.78, **kw):
    """Capitals and small capitals filling x0 to x1: each word's first letter is tall."""
    ws = body.split()
    wide = lambda c: {"I": .42, "M": 1.2, "W": 1.3, "&": 1.0, "'": .3, "J": .6, ".": .35, ",": .35}.get(c, .92)
    size = [wide(w[0]) + sum(wide(c) for c in w[1:]) * low for w in ws]
    gap = .5
    unit = (x1 - x0) / (sum(size) + gap * (len(ws) - 1))
    o, x = "", x0
    for w, s in zip(ws, size):
        a = wide(w[0]) * unit
        o += words(w[0], round(x, 1), round(x + a * .97, 1), base, cap, fill, face, **kw)
        if len(w) > 1:
            o += words(w[1:], round(x + a * 1.02, 1), round(x + s * unit, 1), base, cap * low, fill, face, **kw)
        x += (s + gap) * unit
    return o


def slant(body, a, cx, cy):
    """body leaned forward a degrees about (cx, cy)."""
    return f'<g transform="translate({cx} {cy}) skewX({-a}) translate({-cx} {-cy})">{body}</g>'


@card("Abilene Christian University", (83.7, 11, 218.3, 36.3), "#0a0a0c", lambda k: state(251, 11.3, 30, "#4b2a82"), None, cx=CX, n=6)
def abilene_christian(k):
    p, gy = "#4b2585", "#a9aeb8"
    k.add(small_caps("ABILENE CHRISTIAN UNIVERSITY", 72, 228, 136.8, 8.4, p))
    # a snarling wildcat over the slanted letters
    head = "31,72! 36,68 40,65 44,64! 42,60 41,57 42.6,54! 46,57 50,60 52,61! 58,60 64,63 67,66! 66,68 68,70 67.6,73! 65,74.6 62,74.8 60,75! 62,77 65,77 66.4,79! 65,83 62,84.6 58,84! 52,84 46,82 40,82! 34,82 30,78 31,72!"
    k.add(blob(head, gy, stroke=gy, sw=3), blob(head, p, stroke=p, sw=.6), blob("48,66! 53,63.6 59,64.6 62,66.6! 58,67 55,68.6 53,70.4! 51,68 49,67 48,66!", WHITE, opacity=.9), blob("56,67! 59,66.4 61,67.4 61.4,68.6! 59,69 57,68.6 56,67!", p), blob("63,68! 66,69 67,71! 65,72.6 63.4,71.6 62.4,70.4!", "#1c1238"), blob("56,75! 60,73.6 64,75 65.4,77.6! 62,82 58,82.6 55,80!", "#1c1238"),
          "".join(blob(q, WHITE) for q in ("58,74.2! 59.6,74 59.4,78!", "62,74.6! 63.6,75 62.6,78.4!", "57.6,82! 58.8,82 58.6,78.6!", "61,81.6! 62.2,81 61.4,78.2!")), "".join(pen(q, c, .5) for q, c in (("55,72 48,70 42,70", WHITE), ("55,73.4 48,73 43,75", WHITE), ("66,73.6 70,72 74,72", p), ("66,74.8 70,74.6 74,76", p), ("44,65 47,69", WHITE), ("40,68 44,72", WHITE))))
    # the letters step down to the right
    for col, sw in ((gy, 7.4), (p, 5)):
        k.add(path("M17 91 L26 72 H33 V78 H46 L50 84 H71 L64 90 L61 103 H46 L44 99 H29 L31 91 Z", col, stroke=col, sw=sw, join="round"))
    k.add(slant(v.word("A", 18, 74, 14.6, 16, WHITE, s=4.4), 14, 25, 82), slant(v.word("C", 33, 80, 13, 17, WHITE, s=4.6, foot=False), 14, 40, 88), slant(v.word("U", 47.6, 84.6, 15, 17, WHITE, s=4.6), 14, 55, 93))


@card("Angelo State University", (80, 12.7, 220, 38.7), INK, (258.7, 12.7, 30), ("ANGELO STATE UNIVERSITY", 76, 230, 136, 8.6, "#0a3f86", "sans"), cx=CX, n=6)
def angelo_state(k):
    n, gd = "#062a5e", "#dcb02a"
    b = blob("0,34! 8,24 20,20 34,20! 52,20 66,29 74,42! 66,42 59,47 57,56! 55.6,50! 52,42 48,30 34,26! 20,24 8,30 0,40!", SHEET)
    b += path("M0 30 C12 22 24 23 36 26 C49 29 57 40 55.4 55 C51.6 46 45 38 36 36 C28 34 18 38 12 46 C6 56 8 70 15 76 C22 82 32 80 35 73 C38 65 35 56 27 51 C34 51 42 54 46.6 62 C52 72 48 86 38 89 C20 93 4 82 0 66 Z", gd)
    b += path("M51.6 57.6 H73 V64 H71.4 L62 92 C59 101 52 106 42 106 H36 C24 105 19.6 97 20.6 90 C27 92 32 91.6 36 90.6 C36 94 39 95.8 42 95.6 C46 95.6 48.6 93.4 50 89.6 L58 64 H51.6 Z", SHEET)
    b += words("ANGELO STATE", 11.6, 66.4, 116.6, 6.4, gd, "narrow", weight="800") + words("RAMS", 9.6, 68.6, 129.4, 10.6, gd, "black")
    panel(k, 73.4, n, b)


@card("Austin College", (80.7, 14, 219.7, 39.7), INK, (253.6, 14.7), ("AUSTIN COLLEGE", 83, 218.3, 137.6, 12.4, "#8a1040", "roman", dict(weight="700")), cx=CX, n=6)
def austin_college(k):
    y = "#ecc714"
    roo = blob("53,40.6! 56,42 59,45 60.4,47! 64,48 67,49.4 68.4,50.6! 68,52 65,52.4 63,52.2! 60,53.6 58.4,56 57.6,60! 57,63 55,65.6 52.6,67! 55,66.6 57.6,66 58.6,65.8! 58.4,68 56.4,69.4 53,69.4! 50,69.4 49,67.6 50.4,65.6! 47,66 44.6,64.6 44,63! 40,68 37,72 35.6,77! 34.6,82 32,85 30,87! 32,92 34,97 33.6,103! 31.4,103 30.6,100 30,97! 28.6,92 26.6,88 25.6,85.4! 27,81 28.6,78 28.6,75! 24,72 22.4,66 23.4,61! 18,66 17.4,76 18.4,83! 19,92 14,98 7.4,99.4! 7,98 9,96.6 11,94! 15,88 13,80 13,73! 13,62 19,54 27,50! 35,47 43,49 51,50.4! 54,50 55,48 54.8,46.6! 53,45 52.4,42.6 53,40.6!", y)
    panel(k, 73.6, "#a80f4a", roo + words("’ROOS", 17.4, 60, 117.6, 9.8, SHEET, "sans"))


@card("Houston Community College", (81.3, 12, 218.7, 37.7), INK, (256, 12.4, 29.4), ("HOUSTON COMMUNITY COLLEGE", 74.6, 227, 137.6, 6, INK, "sans", dict(ls=.9)), cx=CX, n=6)
def houston_community(k):
    y = "#d9a224"
    let = v.word("HCC", -41, -13.6, 82, 27.4, "#17171a", s=8.4, foot=False, gap=3) + path("M-26 -15 L-16 15 L-13.6 15 L-23.6 -15 Z M-17 0 L-11 -2 L-11 1 L-16 2 Z", y)
    hawk = blob("24.6,56.6! 28,59 30,63 30,68! 30.6,71 31,73 32,74! 34,73.6 36,75 36.6,77! 36,79 34,79.6 32.4,79! 31,81 30,82 29,82.4! 27,86 24,89 20,90.6! 18,92 15.6,92.4 14.4,91.4! 18,87 20,83 21,80! 18,79.4 14.6,78.6 12.6,76.6! 15,75.6 18,75 21.4,75.4! 23,73 24,71 24.4,68! 23,64 23,60 24.6,56.6!", WHITE)
    panel(k, 70, y, g(let, 48.6, 79, rotate=-90) + hawk + "".join(pen(q, y, .5) for q in ("25.4,59 27,64 27,70", "27,59.4 28.4,64 28.4,69", "16,91 21,86 24,82", "19,91 24,86 26.4,82")))


def lcu():
    """L, C and U run together on a slant, the C tall in the middle."""
    gy, b, w = "#8a939e", "#1b388c", "#e4e8ed"
    c = "M10 -12 L6 -17.6 H-3 L-8 -12 V12 L-3 17.6 H6 L10 12"
    side = lambda q, e: v.word("L", -28, -11, 22, 22, q, q, s=5, ew=e) + v.word("U", 5, -11, 24, 22, q, q, s=5, ew=e)
    mid = lambda q, z: path(c, "none", stroke=q, sw=z)
    o = side(gy, 3) + mid(gy, 11) + side(b, 2) + mid(b, 9) + side(gy, .8) + side(w, .1) + mid(b, 8) + mid(gy, 6.4) + mid(w, 4.6)
    return slant(o, 16, 0, 0)


@card("Lubbock Christian University", (81.6, 12.3, 218.3, 38), "#0a0a0c", None, None, cx=CX, n=6, number=NUM)
def lubbock_christian(k):
    k.add(rect(9, 14.6, 71, 121, "#1b388c"), g(lcu(), 44, 79, 1.02))


@card("Rice University", (93.3, 12.3, 213, 39), INK, (260, 13, 29), ("Unconventional Wisdom", 93.4, 215.6, 136.4, 8.6, "#7d8088", "sans", dict(weight="500")), cx=CX, n=6)
def rice(k):
    w = "#e6edf4"
    o = "".join(pen(p, w, s) for p, s in (("28.6,50 27,54 24,53 19,51 16,45 17,39 22,35.6 29,36 34,38.6", 1.5), ("34,38.6 40,35.6 46,36 51,40 51,46 48,51 42,53.4", 1.5), ("22,54 24,64 25,72 27.4,78 33,82.6 30,87", 1.6), ("50,50 58,57 63,68 64,78 62.6,87", 1.6), ("62.6,87 58,86 55,82 47,76 40,68 37,60 36,55", 1.6), ("38,58 44,68 54,74 63,76", 1.3), ("43,57 50,66 63,71", 1.3), ("55,82 48,82 44,85 47,87.6", 1.5)))
    o += "".join(circle(x, 45.6, r, "none", stroke=w, sw=s) for x in (27.4, 40.4) for r, s in ((4.4, 1.6), (2, 1.2))) + poly([(30.6, 50.6), (37.4, 50.6), (34, 56.6)], "none", stroke=w, sw=1.4)
    for cx, a0, a1 in ((27.4, 120, 300), (40.4, 240, 420)):
        o += "".join(line(round(cx + 5.6 * math.cos(math.radians(a)), 1), round(45.6 + 5.6 * math.sin(math.radians(a)), 1), round(cx + 10 * math.cos(math.radians(a)), 1), round(45.6 + 9 * math.sin(math.radians(a)), 1), w, .9) for a in range(a0, a1 + 1, 22))
    o += pen("30,87 27,90 34,90.4 38,88 47,90.4 49.6,89 47,87.6", w, 1.7) + pen("38,79 37,84 38,88", w, 1.3)
    panel(k, 73.6, "#0a4684", o + words("RICE", 13, 67, 116, 18, w, "roman", weight="400"))


@card("Schreiner University", (83.3, 12.7, 218, 38.3), "#0a0a0c", (257, 12.7, 29.4), ("Schreiner University", 82, 216.4, 137.6, 13, "#5a0f28", "georgia", dict(weight="400")), cx=CX, n=6)
def schreiner(k):
    c = "#560b24"
    d = "M9.6 82 A17.6 17.4 0 1 1 44.8 82 A17.6 17.4 0 1 1 9.6 82 Z"
    k.add(clip(k, d, rect(8, 62, 40, 40, c) + slant(v.word("S", 17, 67, 22, 29, SHEET, s=7.6, foot=False), 16, 28, 82) + poly([(16, 62), (48, 62), (48, 66)], c)), slant(v.word("U", 44.6, 67.6, 26.6, 29, SHEET, s=11.4) + v.word("U", 44.6, 67.6, 26.6, 29, c, s=9.4), 14, 58, 82))


@card("Southwestern University", (91, 14.3, 208.3, 41.3), "#065a96", (254.3, 14.7), ("SOUTHWESTERN UNIVERSITY", 72, 226, 136, 7.8, "#0a5296", "sans", dict(weight="800")), cx=CX, n=6, number=NUM)
def southwestern(k):
    b, w = "#0a5a9e", SHEET
    k.add(line(38.8, 36, 38.8, 42, b, .9), line(36.6, 38, 41, 38, b, .9), path("M38.8 40 L50.4 76.6 V84 H27.2 V76.6 Z", b), rect(27, 82, 23.6, 31, b), "".join(path(f"M{x} 78 L{x + 1.4} 70.6 L{x + 2.8} 78 V113 H{x} Z", b) for x in (24.8, 50)), "".join(path(f"M{x} 72 L{x + 1} 64.6 L{x + 2} 72 V84 H{x} Z", b) for x in (32, 43.6)))
    k.add(path("M38.8 56.6 L43.4 70 V82 H34.2 V70 Z", b, stroke=w, sw=.7), circle(38.8, 66, 1.5, "none", stroke=w, sw=.6), "".join(path(f"M{x} 83 V73.6 Q{x + 1.5} 70.6 {x + 3} 73.6 V83 Z", "none", stroke=w, sw=.6) for x in (35.4, 39.3)), "".join(line(27, y, 50.6, y, w, .7) for y in (84.6, 87.8, 89, 92.6, 94)), "".join(line(x, 85.2, x, 87.4, w, .5) for x in range(29, 50, 2)), "".join(line(x, 89.6, x, 92, w, .5) for x in range(29, 50, 2)),
          path("M34 111 V101 Q38.8 93.4 43.6 101 V111 Z", b, stroke=w, sw=.7), "".join(rect(x, 95.6, 2.4, 13.6, b, stroke=w, sw=.6) for x in (28.4, 46.8)), line(32.4, 95, 32.4, 113, w, .5), line(45.2, 95, 45.2, 113, w, .5), rect(33.4, 109.6, 10.8, 1.4, w), rect(24, 113.4, 29.6, 1.2, b), rect(24, 115.4, 29.6, 1.4, b), "".join(line(x, 79, x, 113, w, .4) for x in (26.2, 51.4)))


@card("St. Mary's University", (84.4, 13, 212, 38.6), INK, None, ("ST. MARY’S UNIVERSITY", 70, 231, 138, 11.6, "#0a4a7c", "narrow", dict(weight="700")), cx=CX, n=6)
def st_marys(k):
    n, gd = "#0c4c80", "#d9ab3a"
    k.add(path("M7 36 L14 32 H81 V62 L78 66 H12 L7 60 Z", n, stroke=n, sw=2, join="round"))
    for t, x, y, w, h, s in (("S", 9.6, 35, 17, 27, 5.4), ("M", 37.6, 36, 23, 23.6, 5), ("U", 62.6, 35, 16.4, 24, 5)):
        k.add(v.word(t, x, y, w, h, gd, "#eef1f4", s=s, ew=1.1, foot=t != "S"))
    k.add(path("M31.6 40 V57 Q31.6 60.6 36 60 M27.4 45 H36.4", "none", stroke="#eef1f4", sw=6.4), path("M31.6 40 V57 Q31.6 60.6 36 60 M27.4 45 H36.4", "none", stroke=gd, sw=4.2))
    k.add(path("M8 71 Q44 60 80 71 V84 Q44 73 8 84 Z", n), arc_text("RATTLERS", 118, 0, 6.2, "#eef1f4", span=31, family=SANS, weight="600", cx=44, cy=191.6))
    # the snake, fangs bared
    k.add(blob("33,82! 36,76 41,73.6 46,74! 52,74 58,78 60.4,82.6! 63,85 66,87 67.6,90.6! 66,97 62,102 58,103.4! 57,107 56,110 54.4,110! 48,110 42,110 40,109! 39,106 38.4,103 37.6,102! 31,103 25,101 24,99.6! 21,96 19.6,92 19.6,90! 24,87 29,85 33,82!", n, stroke="#082a4a", sw=1),
          blob("28,92! 33,92 36,95 36,98.6! 32,99 29,98 28,92!", WHITE, stroke="#082a4a", sw=.6), pen("30,92.4 31.4,96 34,98", "#082a4a", .6), blob("36.6,81.6! 40,82 43,85 43.6,87! 40,87.6 37,85 36.6,81.6!", "#f0b429", stroke="#082a4a", sw=.7), blob("57,81! 54.6,81.6 52.6,84 52.4,86! 55.4,86 57,84 57,81!", "#f0b429", stroke="#082a4a", sw=.7), pen("36,79.6 41,82 44,86.4 47,88 50,86.6 53,82.4 58,79", "#082a4a", 1), pen("38,103 44,100.6 50,101 56,104", "#082a4a", .9), circle(43.6, 96.6, .8, "#082a4a"), circle(50.4, 96.6, .8, "#082a4a"),
          blob("40.4,108! 42.6,108 41.6,115!", WHITE, stroke="#082a4a", sw=.6), blob("54.6,108! 52.6,108 54.4,115!", WHITE, stroke="#082a4a", sw=.6), pen("48,109 49.6,113 47,117 43,119", "#c0283a", 1.8))


@card("Sul Ross State University", (92.3, 13.7, 206.7, 40.7), "#064e96", (251, 14.3, 29.4), ("SUL ROSS STATE UNIVERSITY LOBOS", 73.4, 226, 136, 7.2, "#101013", "narrow"), cx=CX, n=6, number=NUM)
def sul_ross(k):
    r = "#c4222c"
    for y in (24.6, 101.2):
        k.add(rect(19, y, 44, 3.4, r), words("SR", 20, 63, y + 18.6, 13.4, r, "black"))
    k.add(rect(19, 45, 44, 3.4, r))
    # the lobo is Arkansas State's wolf in black and white
    k.add(g(_wolf_head("#eef1f4", "#b9bfc7", "#141416", 0), 41.4, 25.4, .6))


@card("Texas A&M University - Texarkana", (81.3, 14.7, 220, 40.3), INK, (253.7, 14), ("SOAR EAGLES", 92.7, 206, 137.6, 12, "#14234a", "sans", dict(weight="800")), cx=CX, n=6)
def texarkana(k):
    m, n = "#6e2338", "#152245"
    k.add(v.word("A", 13, 54, 25, 27, m, s=6.6), v.word("M", 45, 64, 29, 24, m, s=6.6), words("&", 35, 44.4, 76, 8, m, "slab"), words("TEXAS", 37.6, 74.6, 61.6, 8, n, "slab"), rect(12.6, 84.4, 28.6, 1.5, m), words("UNIVERSITY", 12.6, 74.6, 96.4, 7, m, "slab"), words("TEXARKANA", 12.6, 74.6, 105.4, 7, n, "slab"))


@card("Texas Southern University", (81.7, 13.7, 217, 39.3), INK, lambda k: g(clip(k, SHAPE, rect(-2, -2, 104, 98, SHEET) + rect(-2, -2, 56.6, 98, "#6a1f34") + rect(54.6, 55.4, 48, 42, "#9aa2ac") + star(39, 47, 9.6, SHEET)) + path(SHAPE, "none", stroke="#4f1526", sw=2.4), 254, 13.3, .294), None, cx=CX, n=6)
def texas_southern(k):
    m, gy = "#5a1f33", "#9ea5ad"
    k.add(small_caps("TEXAS SOUTHERN UNIVERSITY", 71, 228, 135.6, 10.4, "#4f1526", "roman", weight="400"))
    s = .515
    b = g(path(SHAPE, "none", stroke=SHEET, sw=7.4, join="round") + path(SHAPE, gy, stroke=m, sw=3, join="round"), 9.4, 51.4, s)
    b += path("M20.4 61.4 H44.6 V67.6 H36.6 V86 H40 V91 H26 V86 H29.4 V67.6 H20.4 Z", SHEET, stroke=m, sw=1.2) + v.word("S", 11.4, 77.4, 14.4, 13.6, SHEET, m, s=3.7, ew=1.1) + v.word("U", 40, 77.4, 16.6, 13.6, SHEET, m, s=3.9, ew=1.1)
    # a tiger's head looking out of the panhandle side
    b += blob("39.6,60! 43,57.6 47,57.4 50,58.4! 54,60 57.4,62.4 59,65! 59.6,67 58.4,68 57,68.4! 56.6,69.6 56.8,71.4 56,73! 54.4,75 52,75.6 50.4,75! 47,75.4 44.6,74.6 43,75.6! 40.8,71 39.4,65 39.6,60!", SHEET, stroke=m, sw=.8) + blob("56.8,68.4! 54,68.4 51,68 49.4,69! 49.4,72 50.4,73.4 51.4,73.6! 53.6,73 55.6,71 56.8,68.4!", m) + blob("55.4,68.4! 54.9,70.6 54.2,68.4!", SHEET) + blob("51.4,68.2! 51.6,70 50.4,68.6!", SHEET) + circle(52, 63.4, .8, m) + pen("50.4,62.4 52.4,61.8 54,62.8", m, .7) + blob("58.8,64.8! 57.4,64.6 57,66 58.4,66.6!", m)
    b += "".join(pen(q, m, .8) for q in ("42,60.4 44.4,61 45.6,62.8", "41.4,63.4 44,63.6 45.8,65.4", "41.8,66.8 44.4,66.6 46.6,68", "43,70.4 45.2,69.8 47,71", "44.4,73 46.6,72.4", "46.4,58.8 48,60.4", "49.6,59.4 50.6,60.6", "53.4,66 50.6,65.6", "47.6,65.4 48.4,67.6"))
    panel(k, 65, m, b)


def double_t(red="#d1202c", kk="#17171a", w="#e6e9ec"):
    """A big and a small slab T stacked, split red and black; about 60 wide and 62 tall."""
    big = "M0 0 H58 V16 H46 V8 H37 V22 H21 V8 H12 V16 H0 Z"
    small = "M8 19 H50 V28 H43 V25.4 H36.4 V43 H43 V56 H15 V43 H21.6 V25.4 H15 V28 H8 Z"
    o = ""
    for d, half in ((big, "M29 5 H53 L58 0 V16 H46 V8 H37 V22 H29 Z"), (small, "M29 24 H50 V28 H43 V25.4 H36.4 V43 H43 V56 H15 L21 50 H29 Z")):
        o += path(d, kk, stroke=kk, sw=5) + path(d, w, stroke=w, sw=2.2) + path(d, red) + path(half, kk)
    return o


@card("Texas Tech University - State Plate", (91.3, 12.3, 208.3, 39.7), INK, (254.3, 12.7), ("Texas Tech University", 80.7, 218.7, 137, 10.6, "#cf1f28", "narrow", dict(weight="800")), cx=CX, n=6)
def texas_tech_state(k):
    k.add(g(double_t(), 14.6, 50.4, .98))


def uh(c, edge=None, x=9, y=38, w=56, h=77, s=7.8, ew=1.8):
    """Interlocked U and H, the H lower and to the right."""
    fx, fy = w / 56, h / 77
    u, hh = ("U", x, y, 40 * fx, 60 * fy), ("H", x + 14 * fx, y + 14.4 * fy, 42 * fx, 62.6 * fy)
    return "".join(v.word(*a, col, s=s + 2 * e) for col, e in ((edge, ew), (c, 0)) if col for a in (u, hh))


@card("University of Houston - State Plate", (90.7, 12, 209, 40.3), "#c4202a", (254.3, 12.7), ("UNIVERSITY OF HOUSTON", 73, 227, 136.6, 8.8, "#0d4a8a", "roman", dict(weight="500")), cx=CX, n=6, number=NUM)
def houston_state(k):
    k.add(uh("#bf1c26"))


@card("University of Mary Hardin-Baylor", (84, 12, 218.7, 37.3), "#0a0a0c", lambda k: g(path(SHAPE, "#4b2a82") + star(62, 50, 8.6, "#e0b53a"), 258.7, 12, .294), ("UNIVERSITY OF MARY HARDIN-BAYLOR", 73, 227, 136, 6.2, "#43277a", "roman", dict(weight="700")), cx=CX, n=6)
def mary_hardin_baylor(k):
    p, gd, w = "#45238a", "#c9b04a", "#eef0f4"
    k.add(path("M11 52 L44 49 L78 52 V69 L72 71 C70 88 60 102 44 113 C28 102 18 88 16 71 L11 69 Z", p, stroke=p, sw=1.4, join="round"), path("M20 72 H68 C66 86 57 98 44 107 C31 98 22 86 20 72 Z", w, stroke=gd, sw=1.2), path("M22.6 76 H65.6 C63 88 55 98 44 105 C33 98 25 88 22.6 76 Z", p))
    k.add(v.word("UMHB", 13.4, 52.6, 61.6, 16.4, w, gd, s=4, ew=.7))
    k.add(path("M44.6 66.6 C46.4 68 47.6 69 48 70 C54 72 57.6 78 57 84 L56 98 C53 103 48.6 107 44.6 109.6 C40.6 107 36 103 33 98 L32 84 C31.4 78 35 72 41 70 C41.4 69 42.8 68 44.6 66.6 Z", w, stroke=p, sw=1.4), path("M43 70 V85 M46.2 70 V85", "none", stroke=p, sw=.9), path("M31.6 82 C38 78.6 51 78.6 57.4 82 L56.6 88 C50 85 39 85 32.4 88 Z", w, stroke=p, sw=1), path("M34.6 84 C40 82 49 82 54.6 84", "none", stroke=p, sw=1.8), "".join(line(x, 89.6 if abs(x - 44.6) < 6 else 90.6, x, 101 if abs(x - 44.6) > 4 else 104, p, .9) for x in (36.6, 39.4, 42, 44.6, 47.2, 49.8, 52.6)))


@card("University of Saint Thomas", (83.7, 12.7, 218.3, 38.3), "#0a0a0c", (257.3, 12.7, 29.4), ("UNIVERSITY OF ST. THOMAS", 72, 228.4, 136.8, 7.4, "#8a2436", "roman", dict(weight="400", ls=1.2)), cx=CX, n=6)
def saint_thomas(k):
    r, gd, w = "#8f1f30", "#d9a42a", "#f0e8dc"
    sh = "M33 51 H56.4 V68 C56.4 75 51 80 44.7 82.6 C38.4 80 33 75 33 68 Z"
    dove = blob("0,0! 2,-1.6 4,-1 4.4,.4! 7,1 8,3 9.6,3.4! 7,5 4,4.6 2.4,3.6! 1,3 .6,1.6 0,0!", w)
    k.add(clip(k, sh, rect(33, 50, 24, 34, r) + rect(42.6, 50, 4.2, 34, gd) + rect(33, 61, 24, 4, gd)), path(sh, "none", stroke="#6a1622", sw=.8), g(dove, 34.4, 55, .8), star(51.6, 56.4, 3.4, w), g(dove, 48, 69, .75), circle(38, 69.6, 1.6, w), rect(37.2, 71, 1.6, 3.4, w), pen("29.6,71 33,80 44.7,86.6 56.4,80 59.8,71", r, 2.2), pen("29.6,71 33,80 44.7,86.6 56.4,80 59.8,71", SHEET, 1.5), arc_text("CRESCAMUS IN CHRISTO", 15.6, 180, 1.9, r, span=126, inside=True, cx=44.7, cy=68.6))
    k.add(words("UNIVERSITY OF", 14.6, 74.6, 96.6, 5.2, r, "roman", weight="400"), words("ST. THOMAS", 14.6, 74.6, 105.6, 6.6, r, "roman", weight="400"))


@card("University of Texas MD Anderson Cancer Center", (90, 12.3, 209.7, 39.7), "#064296", (256.7, 12.7, 29.4), ("MD ANDERSON CANCER CENTER", 72, 226, 137, 12, "#7a1a44", "roman", dict(weight="400")), cx=CX, n=6, number=NUM)
def md_anderson(k):
    rd = "#c81e38"
    k.add(pen("20,34 24,29 27,34 31,31 35,34", "#d0402a", 1.6), pen("38,35 44,32 48,35 53,33", "#d0402a", .8), blob("30,30! 32,25.6 38,25 41,29! 42,33 39,36.6 35,36.6! 31,36.6 29,33 30,30!", "#f3f5f8", stroke=INK, sw=1), "".join(circle(x, y, 1, c) for x, y, c in ((33, 30, "#2a62b8"), (36.4, 28.4, "#2f9a4a"), (39, 31, "#e0b52a"), (37.6, 34, "#c8303a"))), pen("31,24 38,33", INK, .9), pen("38,24 32,34", "#a8322a", .8))
    k.add(words("Children’s", 12.4, 60.6, 45.4, 7.4, "#8a62b8", "hand", weight="800"), words("Art", 8.4, 26, 54, 7.6, "#c0263a", "slab"), words("Project", 28.4, 64.4, 54, 7.6, "#dba02a", "slab"))
    for a, ln, w in ((-92, 21, 9), (-26, 29, 7.4), (18, 29, 7), (72, 23, 7.6), (150, 24, 8), (200, 30, 6.4)):
        k.add(g(blob(f"0,-3! {ln * .4},{-w} {ln * .8},{-w * .8} {ln},{-w * .1}! {ln * .84},{w * .7} {ln * .4},{w} 0,3!", rd, stroke="#8f1226", sw=.6) + pen(f"4,-1 {ln * .5},-2 {ln * .85},-1", "#e8586a", 1.2, opacity=.7) + pen(f"5,2 {ln * .5},{w * .5} {ln * .8},{w * .3}", "#9a1428", 1, opacity=.7), 35.6, 82, rotate=a))
    k.add(blob("29,82! 30,77 35,75.4 40,77! 42.6,81 41,87 36,88.4! 31,88 29,86 29,82!", "#1c1a1e"), circle(36, 81.6, 2.8, "#5a62b8"), circle(36.6, 81.4, 1.1, "#e8d85a"), "".join(line(round(36 + 7 * x, 1), round(82 + 7 * y, 1), round(36 + 8.6 * x, 1), round(82 + 8.6 * y, 1), "#1c1a1e", .7) for x, y in ((1, 0), (.7, .7), (0, 1), (-.7, .7), (-1, 0), (-.7, -.7), (0, -1), (.7, -.7))))
    k.add(blob("34.6,104! 36,112 35.6,120 35,128! 37,128.4 38,127! 38.4,119 38,111 37,103.6!", "#4f9a3e"), blob("38,122! 41,112 45,102 47,96! 48,104 45,114 38,122!", "#5fae48", stroke="#2f6a2a", sw=.5), pen("16,120 18,117 19,121 22,118 23,121 26,118 27,121 31,119", "#8a94a4", .6))


@card("University of Texas Rio Grande Valley", (85.7, 12.7, 215.3, 37), "#0a0a0c", None, (("THE UNIVERSITY OF TEXAS", 97, 204, 130, 5.4, "#101013", "sans", dict(style="italic", weight="800")), ("RIO GRANDE VALLEY", 108, 193, 137.8, 5.4, "#101013", "sans", dict(style="italic", weight="800"))), cx=CX, n=6)
def rio_grande_valley(k):
    n, o, od = "#0c1c44", "#ee9a24", "#dd6a20"
    k.add(poly([(13.4, 57), (47.6, 57), (51, 61), (54, 57), (77, 57), (77, 62), (57, 108), (28.6, 108), (24.4, 73)], n), poly([(24.4, 62.4), (41, 62.4), (42.6, 90), (45.6, 90), (55.6, 66), (51, 62.4), (73.6, 62.4), (52.4, 103), (31.4, 103), (28.4, 67.6)], o), poly([(36, 62.4), (41, 62.4), (42.6, 90), (38, 95), (34.4, 66)], od), poly([(73.6, 62.4), (66, 66), (47.4, 99), (31.4, 103), (52.4, 103)], od))
    k.add(g(path("M0 -17 L4 -6 L15 -6 L6.4 2 L10 13 L0 6.4 L-10 13 L-6.4 2 L-15 -6 L-4 -6 Z", n, stroke=n, sw=1.4), 48.6, 73), g(star(0, 0, 8.6, "#1f7a48", .42), 48.6, 73))


@card("West Texas A&M University", (84.3, 12.7, 219, 38.3), "#0a0a0c", (258, 12.7, 29.4), ("WEST TEXAS A&M UNIVERSITY", 72, 228, 136.8, 7.2, "#1c1c20", "sans", dict(weight="700")), cx=CX, n=6)
def west_texas(k):
    k.add(path("M11 63.6 H20.4 L20 86 L29.6 63.6 H37.4 L37.6 86 L43.4 71 H40.8 L43.6 63.6 H77 L74 71 H63.4 L52 101 H42 L53.4 71 H52 L40.6 101 H30.4 L30.6 81.6 L22.4 101 H11 Z", "#5c1428"))


