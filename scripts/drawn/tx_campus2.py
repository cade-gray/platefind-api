"""Texas college plates sold through My Plates, Prairie View A&M to Virginia,
with the three existing Texas flagships, the fraternities and sororities and
Carroll ISD. Layout and helpers are tx_campus.py's."""

import math

import greek
import varsity as v
from ar import _razorback
from ga_college import BRUSH
from insignia import arc_text
from kit import SERIF, circle, ellipse, g, line, path, poly, rect, star
from la import fleur
from ok_college import big_beak
from tx import FACE, SHAPE, SILVER, blob, clip, flag_map, inside, lab, pen, words
from tx_campus import LIGHT, PALE, arch, campus, mirror
from tx_college import slant, small_caps


def round_word(body, r, mid, cap, fill, cx, cy, span, face="sans", inside_=False, **kw):
    fam, wt, ratio = FACE[face]
    return arc_text(body, r, mid, cap / ratio, fill, span=span, family=fam, weight=kw.pop("weight", wt), inside=inside_, cx=cx, cy=cy, **kw)


def atm(c, dk="#a9afb8", bg=None):
    """A tall slab T between a small A and M; 61 wide and 50 tall from (0, 0)."""
    o = v.word("A", 0, 16, 23, 21.6, c, s=5) + v.word("M", 38, 16, 23, 21.6, c, s=5)
    t = "M7 0 H54 V13.6 H47 V8.4 H35 V41 H40 V50 H20.6 V41 H25.6 V8.4 H14 V13.6 H7 Z"
    return o + (path(t, bg, stroke=bg, sw=3) if bg else "") + path(t, c) + path("M9 2 H52 V11 M32.6 5 V44", "none", stroke=dk, sw=1.1)


def longhorn(c, edge=None):
    """A longhorn's head from the front, plain and flat; 44 wide and 22 tall round (0, 0)."""
    half = ("M0 -6 C3 -6.4 6 -6.2 8 -6 C14 -6.2 17 -9.4 21.4 -10.8 C22.6 -10.8 22.4 -9.6 21.4 -9.2 C17 -7.4 13.6 -3 7.6 -3.6 "
            "C9 -2.8 10.6 -2.6 10.4 -1.8 C9 -.2 6.6 -.4 5 -1.2 C5 2 3.6 5 3.4 7 C3.6 9 3 11 0 11 Z")
    return (mirror(path(half, edge, stroke=edge, sw=2, join="round"), 0) if edge else "") + mirror(path(half, c), 0) + rect(-.5, -6, 1, 17, c)


# ------------------------------------------------------------- the Texas three

@campus("Texas A&M University", (88, 13.3, 212.3, 34), LIGHT, "slab", bands=((0, 123.4, "#6b1c3c"),), corner=(254.6, 12, 27, LIGHT), tag=("GIG’EM AGGIES", 102, 195, 136, 8.2, "#5a1a34", "sans", dict(weight="800")), number="#d9dade", n=7, cx=177.1)
def texas_am(k):
    k.add(g(atm(LIGHT, bg="#6b1c3c"), 14.4, 63, .62))


@campus("University of Texas", (93.9, 10.3, 205, 29), "#d76c24", "slab", sheet=PALE, bands=((40.4, 126, "#d76c24"),), tag=("HOOK ’EM HORNS", 91.4, 204, 135.6, 8, "#d2661e", "slab", dict(stroke="#d2661e", sw=.4)), number=LIGHT, n=8, cx=150)
def university_of_texas(k):
    k.add(g(longhorn("#d2661e"), 34, 25.4), g(longhorn("#d2661e"), 264, 24.4))


@campus("Texas Tech University", (88, 14, 212, 34.7), LIGHT, "slab", bands=((0, 126, "#050506"),), tag=(("WRECK’EM TECH", 83.7, 213, 139, 11, "#17171a", "slab", dict(stroke="#17171a", sw=1.8)), ("WRECK’EM TECH", 83.7, 213, 139, 11, "#c0202e", "slab")), number=LIGHT)
def texas_tech(k):
    r, kk = "#b8222f", "#050506"
    k.add(path("M14 41 H78.6 V59 H66 V53.6 H55 V64.4 H37.6 V53.6 H27 V59 H14 Z", r), path("M24 66.6 H68.6 V76.6 H62.4 V73 H55.6 V97 H60.4 V114 H32.2 V97 H37 V73 H30.2 V76.6 H24 Z", r),
          path("M41.4 75 V99.6 H36.4 V110.4 H56.2 V99.6 H51.2 V75", "none", stroke=kk, sw=1.7))


# ------------------------------------------------------------------ P to T

@campus("Prairie View A&M University", (100.7, 15.3, 198.7, 30.4), LIGHT, "slab", sheet=PALE, bands=((0, 35.6, "#572d81"), (126.6, 150, "#572d81")), corner=(253, 10, 26, "#f0b92e"), number="#101012")
def prairie_view(k):
    y, gy = "#f0b92e", "#77777d"
    for t, x, yy, w, h, s in (("P", 26, 11, 11, 11, 3), ("A", 24.6, 24, 7.4, 6.6, 2), ("M", 38.4, 24, 8.6, 6.6, 2), ("V", 28.6, 20.4, 12.6, 11, 3)):
        k.add(v.word(t, x, yy, w, h, y, LIGHT, s=s, ew=.8))
    body = "0,35! 8,33.6 20,33 28,35.4 40,38 50,41 58,46 64,52 68.6,58.4! 68,61.6 70.6,66 75,70 79,74 81,78! 81.4,82 79,85 76.6,87.4! 76,89 75.6,90 75.4,91.4! 74.6,96 73,100 70,105! 66,111 64.6,117 63.6,122! 63,128 58,132 52,132! 44,132.6 37,127 32,123! 26,119 20,119.4 16,122! 12,126 9,130 7,135! 0,140! "
    b = blob(body, "#0a0a0b") + blob("46.6,92! 52,90 62,90 73.4,91.6! 72,97 69,102 65.6,106! 63.4,111 63.6,116 63.4,119! 58,121 53,120 50,117.6! 47,111 45.6,100 46.6,92!", "#1f1a24")
    b += "".join(blob(q, gy) for q in ("20,45! 28,49 36,53 41,56! 45,55 47,58 49,62! 42,64 35,62 28,58! 23,58 19,59 17,60! 21,56 25,55 27,54! 24,51 21,48 20,45!", "36,45! 42,47 47,51 52,59! 46,57 41,53 36,45!", "50,47! 54,50 56,54 55,59! 52,55 50,51 50,47!", "15,64! 20,68 26,69 30,70! 36,68 42,67 48,69! 42,72 39,78 32,80! 26,81 21,79 18,78! 21,74 19,69 15,64!", "56,64! 61,64 66,67 70,72! 64,71 59,68 56,64!", "50,85! 56,79 63,76 70,81! 69,87 62,91 56,90! 52,89 50,87 50,85!", "65,76! 70,74 75,76 77,80! 77,83 74,83 72,82! 69,79 67,78 65,76!", "8,82! 14,86 20,92 23,99! 26,104 28,109 28,112! 22,106 14,98 8,92!", "8,104! 13,106 18,110 21,114! 16,115 11,113 8,112!", "41,93! 44,91.6 45,91 46,91! 44,99 43,106 42,111! 40,104 40,98 41,93!"))
    b += "".join(pen(q, gy, .7) for q in ("27,82.4 40,82 52,82.6", "28,86.6 40,85 52,84.6", "40,90 47,87 53,86.4", "30,78 42,78.4 54,80"))
    b += "".join(blob(q, LIGHT) for q in ("44.6,94! 48,92 52,92.6 54,93! 50,95 47,95.6 44.6,94!", "55.6,92.4! 60,91.4 61,91.8! 61,97 59.4,101.4! 57,98 56.6,95 55.6,92.4!", "63,91.6! 66,91.4 72.6,92! 72,95 70.6,98! 69,95.4 68,94.6! 67,96 66.4,95! 65,96 63.4,94!", "46.4,104.6! 48,108 49.6,112 52.6,117.6! 50,117.4 48,115 47,112!", "52.6,118.6! 53,113 54,110! 56,113 56.6,116! 57.6,114 58.6,113! 59.4,116 60,115! 61.6,111 62.8,107! 63.8,111 63.6,115 63.2,118.6! 59,120 55,119.6 52.6,118.6!"))
    b += blob("27,58! 31,57.4 35,59.6 37,62! 35,65.6 30,66.6 27.6,64.4! 26.4,62 26.4,60 27,58!", "#c9a24a") + circle(32.4, 61.8, 3, "#8a5ab0") + circle(33, 61.8, 1.4, "#0a0a0b") + blob("60,60! 64,58 67,60! 66,63 62,63.4 60,60!", "#a88ac0") + circle(64, 61, 1, "#0a0a0b")
    k.add(inside(k, b))
    k.over(small_caps("PRAIRIE VIEW A&M UNIVERSITY", 74, 226, 135.8, 7, LIGHT, "roman", weight="400"))


def big_p(gold="#cbb884", dk="#141414", gy="#9a9da2"):
    d = "M27 65 H66 C76 65 79.6 70 78.6 76 C77 85 71 88 62 88 H46.6 L44.4 93 H49 L45.6 100 H14.6 L17.6 93 H23.6 L32.6 74 H23 Z"
    return path(d, dk, stroke=dk, sw=5) + path(d, gy, stroke=gy, sw=1.2) + path(d, gold) + path("M46 74.4 H60.6 L58.6 79.4 H43.8 Z", dk, stroke=gy, sw=1)


@campus("Purdue University", (88, 12.4, 213, 33.6), LIGHT, "slab", bands=((0, 38.4, "#1c1a1b"), (123, 150, "#c5b67f")), tag=("PURDUE UNIVERSITY", 78.6, 216, 137.6, 9.4, "#101010", "sans", dict(weight="800")))
def purdue(k):
    k.add(big_p())


def claw_paw(c):
    """A cat's paw with a claw drawn out of each toe; 63 wide and 52 tall from (14, 26)."""
    toes = ("M35.6 34.6 C32.4 38 33.4 41 33 45 C32.6 50 28.6 53 24.6 52 C19.6 50.8 18 45.6 20.4 41.6 C23.4 37 29.6 36.4 35.6 34.6 Z", "M62 27 C55.6 31.4 54.6 35 53.4 39.4 C52 44.4 46.6 46.4 42 44.4 C37 42 37.6 35.6 42 32 C47 28.2 54.6 29 62 27 Z",
            "M75.6 34 C70.6 37.6 70.6 41 69 44.4 C67.2 48.2 63 50 60 48.4 C56.2 46.2 57.4 41 61 38.4 C65 35.4 71 36 75.6 34 Z", "M76 51.4 C71.6 54.6 72 58 70.4 61 C68.6 64.6 64 66.8 61 65 C57.6 62.8 59 57.4 63 55 C67 52.6 71.6 53 76 51.4 Z",
            "M16 66 C19 58 29 57.6 37 53.6 C43 50.6 47 46.4 53 48.6 C58.6 51 57 58 55.6 63 C54.4 67.6 55 72 51 75.6 C47 79 41 77 37 74.4 C32 71.2 27 72.4 22 72.8 C17 73 14.4 70.6 16 66 Z")
    return "".join(path(d, c) for d in toes)


@campus("Sam Houston State University", (79.3, 12.3, 219, 36.7), LIGHT, bands=((0, 125, "#050506"),), corner=(254.4, 12, 27, LIGHT), tag=("Sam Houston State", 82, 212, 138.6, 11, "#d2561c", "georgia"), number=LIGHT, y=52.2)
def sam_houston(k):
    o = "#d2561c"
    k.over(star(277, 27, 1.8, o))
    k.add(rect(8, 133.4, 65, 3.2, o), rect(223, 133.4, 69, 3.2, o), claw_paw(o))
    k.add('<g transform="translate(0 0) matrix(1 -.2 -.06 1 6 9)">' + words("EAT ’EM UP", 15.6, 79, 92, 9.6, LIGHT, "slab") + words("KATS!", 15.6, 79, 111.6, 17, LIGHT, "slab", stroke=LIGHT, sw=.7) + "</g>")


# a pony at full gallop to the right, tail and mane flying
MUSTANG = ("M21.6 77 C26 80 31 79.4 36 77.6 C41 75.8 46 77.4 51 77 C55 76.6 58 74.4 60.6 73 L61.6 70.6 L63.4 72.8 C66.6 74.4 68.4 78 70.6 81.4 L69 84.2 L65.4 82.2 L62.8 81.6 C62.4 84.6 61 86.4 59 87.4 "
           "C62.4 88 65.4 87.4 68 89 C69.6 91 68.4 94 66 96.6 L63.6 96 C65 93.6 65.6 92 64.6 91.2 C61 91.4 57 91.6 54 90.6 C56 92.4 57.6 94.4 57 96 C55.6 98.4 52.6 99.4 50.4 99.2 L50.6 97 C52 96.8 53.4 96.2 53.4 95.2 C51.6 93.6 49 91.6 47.4 89.8 "
           "C45 89.4 43 88.8 41 87.6 C40 90 38 91.4 35.4 92 C33.4 93.6 32.4 96 30.2 97.4 L28.4 95.6 C30 93.8 31 91.6 32.6 90 C34.4 88.6 35 87 35 85.4 C31.4 86.4 29 88 26.4 89 C24.6 90 23.6 91.8 21.8 92.6 L20.4 90.4 C22.4 88.6 24.4 86.8 27 85.4 C30 83.8 33 83 34.4 80.6 C30 83.4 25 82.4 21.6 77 Z")


@campus("Southern Methodist University", (90.3, 12.7, 209.7, 38.3), LIGHT, bands=((0, 122, "#153c7f"),), tag=("GO MUSTANGS!", 92, 207, 139, 11, "#c6122a", "slab", dict(stroke="#c6122a", sw=.5)), number=LIGHT)
def smu(k):
    r, w = "#d11f36", LIGHT
    k.add(inside(k, "".join(rect(x, a, 7, b - a, c) for a, b in ((0, 38.6), (107, 122)) for x, c in ((27.4, r), (34.4, w), (56.6, w), (63.6, r)))), flag_map(k, 256, 12.7, 26.7, LIGHT))
    k.add(v.word("SMU", 15, 47.4, 65.6, 19, r, w, s=5.2, ew=1.2), path(MUSTANG, w, stroke=w, sw=2.4, join="round"), path(MUSTANG, r))


@campus("Southern University", (111, 11.5, 210.5, 27.5), "#1296d2", sheet=PALE, number="#101012")
def southern(k):
    b, y, n, w = "#1296d2", "#e8c42e", "#1f3f80", "#f6f7fa"
    k.add(inside(k, rect(0, 0, 300, 150, b)), clip(k, "M8 7.5 H280 Q290 7.5 290 17.5 V131 Q290 141 280 141 H8 Z", rect(0, 0, 300, 150, PALE) + rect(0, 119, 300, 40, y) + rect(0, 0, 93.6, 74, y) + rect(0, 74, 93.6, 80, b)), flag_map(k, 248.4, 10.6, 31.6, "#123a78"))
    # a spotted jaguar lying over a slanted S and U
    for c, sw, dx in ((n, 12, 1.4), (w, 11.6, 0), (b, 8.4, 0), (w, 6, 0)):
        k.add(g(path("M64 51.6 H39 Q24.4 51.6 24.4 58.6 Q24.4 65 33 65 H41 Q49 65 47.6 71.4 Q45.6 78.6 36 78.6 H19", "none", stroke=c, sw=sw, join="round") + path("M58 62 L54.6 73 Q52 83.4 61.4 83.4 Q71 83.4 74 74 L79 58", "none", stroke=c, sw=sw, join="round"), dx, dx, 1))
    cat = "16,50! 17,40 24,31 36,27.6! 45,25.4 54,26 60,28.6! 62,25.6 65,26 66,28! 70,26.6 75,28 77,30! 79,29 82,31 80.6,34! 83,38 82.6,43 80,46! 78,50 74,51.6 70,50.6! 72,53 80,53 86,54.6! 88.6,57 86,60.4 82,60! 74,60 66,58 60,52! 52,48 40,47 32,49! 26,51 23,57 20,58! 17,56 16,53 16,50!"
    k.add(blob(cat, n, stroke=n, sw=5), blob(cat, w, stroke=w, sw=3.4), blob(cat, y, stroke=b, sw=1.2), "".join(blob(f"{x},{q - 1.6} {x + 2.2},{q - .6} {x + 1.6},{q + 1.6} {x - 1},{q + 1.6} {x - 2},{q}", "none", stroke=b, sw=1) for x, q in ((24, 40), (30, 34), (37, 31.6), (34, 40), (42, 37), (49, 32), (50, 41), (57, 36), (43, 44), (27, 46))), "".join(circle(x, q, .8, b) for x, q in ((29, 40), (44, 32), (38, 36), (47, 37), (55, 31), (55, 43), (36, 45), (61, 32))),
          blob("63,33.6! 66,32 68,33 69.6,34.6! 67,35.6 64.6,35.4 63,33.6!", w, stroke=b, sw=.8), blob("73.6,34.4! 76,32.4 78.4,33 79,34.4! 77,35.6 75,35.6 73.6,34.4!", w, stroke=b, sw=.8), blob("69.4,38.4! 72,37.4 75,37.6 76,39! 74.6,41 72,41.4 69.4,38.4!", b), blob("66,43! 70,42 76,42.6 79,43! 77,48.4 71,49.6 66,43!", b), blob("67.4,43.2! 69,46 70,43.2!", w), blob("75,43.2! 76,46 77.6,43.2!", w), pen("76,54.6 77,58", b, .9), pen("80,55 81,59", b, .9), pen("60,30 63,40 60,50", b, 1))
    k.add(words("SOUTHERN", 12.4, 88.6, 109, 17, n, "impact", stroke=n, sw=3), words("SOUTHERN", 12.4, 88.6, 109, 17, y, "impact"), words("University", 16, 85, 119.6, 10, n, "script", stroke=n, sw=3.4), words("University", 16, 85, 119.6, 10, w, "script", stroke=w, sw=.6))
    k.over(words("JAGUAR NATION", 108.6, 224, 138.6, 14, n, "impact", stroke=n, sw=1.8), words("JAGUAR NATION", 108.6, 224, 138.6, 14, "#1f8fd0", "impact"))


@campus("Stephen F Austin State University", (93, 12.7, 205, 34.7), LIGHT, bands=((0, 150, "#51218f"),), corner=(248.3, 12.7, 31.4, LIGHT), number="#d9dade")
def stephen_f_austin(k):
    p, w = "#51218f", "#eef0f5"
    k.add(path("M80.6 122.8 H217.6 Q225.6 122.8 225.6 130.8 Q225.6 139 217.6 139 H80.6 Q72.6 139 72.6 130.8 Q72.6 122.8 80.6 122.8 Z", SILVER))
    k.over(words("Stephen F. Austin State University", 80.6, 218, 134.4, 7.6, p, "narrow"))
    k.add(g(path(SHAPE, w, stroke=w, sw=5, join="round") + path(SHAPE, w, stroke=p, sw=1.8), 15.4, 53, .665), star(74.4, 80, 3, p))
    for t, x, y, ww, h in (("S", 25, 58, 23, 40), ("F", 37, 65, 22, 31), ("A", 47.6, 75, 29, 31)):
        k.add("".join(v.word(t, x, y, ww, h, q, q, s=5.8, ew=e, foot=t != "S") for q, e in ((w, 4), (p, 2.8), (w, 1.4), (p, .1))))


@campus("Tarleton State University", (84, 12.3, 219, 33), LIGHT, bands=((0, 40.4, "#3d2176"), (121.4, 150, "#3d2176")), tag=("TARLETON STATE", 78, 219, 138, 12, LIGHT, "roman"))
def tarleton(k):
    p, w = "#3d2176", "#f2f4f8"
    k.add(star(268.6, 26, 14.4, LIGHT), g(path(SHAPE, p, stroke=p, sw=2), 13.2, 47.4, .7), g(path(SHAPE, SILVER, stroke=p, sw=1.8), 11.4, 45.4, .7))
    t = "M25.4 55 H74.6 V70.6 H66 V66.6 H56 V92 H60.4 V104.4 H41.4 V92 H45.8 V66.6 H35 V70.6 H25.4 Z"
    k.add(path(t, p, stroke=p, sw=3.6), path(t, w, stroke=w, sw=2), path("M28 58 H72 V68 H69 V63.6 H53 V95 H58 V102 H44 V95 H49 V63.6 H31 V68 H28 Z", p), path("M25.4 55 L28 58 M74.6 55 L72 58 M41.4 104.4 L44 102 M60.4 104.4 L58 102", "none", stroke=p, sw=.9))


@campus("Texas A&M University - Black", (98.3, 13.7, 202.7, 31.3), LIGHT, "slab", sheet=PALE, bands=((0, 117.6, "#040405"),), corner=(254, 13.3, 26.7, LIGHT), tag=(("HOME OF THE 12", 80.7, 173.6, 133, 7.2, "#0c0c0e", "sans", dict(weight="800")), ("TH", 174.6, 182.4, 129.6, 3.8, "#0c0c0e", "sans", dict(weight="800")), ("MAN", 186.6, 214, 133, 7.2, "#0c0c0e", "sans", dict(weight="800"))), number="#d7dde4", y=49.8)
def texas_am_black(k):
    k.add(g(atm(LIGHT, bg="#040405"), 18.6, 55, 1))


@campus("Texas A&M University - Mascot", (87.4, 12.4, 211, 32.4), LIGHT, "slab", bands=((0, 38.4, "#4e0321"), (119.6, 150, "#4e0321")), tag=("TEXAS A&M UNIVERSITY", 89.6, 209.6, 134.8, 7.4, LIGHT, "sans"))
def texas_am_mascot(k):
    m, w = "#4e0321", "#eef1f5"
    k.add(g(atm(LIGHT, bg=m), 252.6, 11.4, .44))
    # a rough collie sitting, looking right, a blanket over its back
    k.add(blob("65.6,44! 68,48 69.4,52 69.6,54! 74,55.6 79,57.6 81.6,59.4! 82.4,61.4 80.6,63 78,63.4! 75,64 72,64.4 71,65! 72,67 73.4,69 74.4,70! 73.4,71 73,72 74,76! 75.4,79 75,82 73.6,83! 74.6,87 73,91 71.4,93! 70.6,97 70,101 69,104.6! 72,106 74,108.6 73.6,110! 70,111.4 65,111 63,109.6! 61,104 59,98 57,95! 53,98 50,100 48.6,101.6! 52,103 54,105 53.6,107! 50,108.4 42,108.4 34,107.6! 26,109 17,108.6 13.6,105! 10.6,101 12,95 17,92.6! 21,91 25,90 27.4,89! 28,82 33,76 40,72.6! 46,69 49,64 50.6,58.6! 53,54 57,51 60,49.6! 60,47 61.4,45 62.6,44.6! 63.6,46 64,47 64.2,48! 64.6,46 65,45 65.6,44!", m))
    k.add(blob("61.8,47! 62.8,49 62.8,51.4! 61.2,50.6 61,48.8!", w), blob("66,47.4! 67.4,50 67.6,52! 66,51 65.6,49.4!", w), blob("70.4,56.4! 74,57 77.6,58.6 79.4,60! 77,61.8 73,62 70,62! 68.6,63.6 66,64 64,63! 65.4,60.6 68,59.6 70.6,59.4! 70.8,58 70.4,57.2 70.4,56.4!", w),
          blob("63.4,54! 60,56 58.4,60 59.4,64! 61.4,66.6 63,67 64,68.6! 60,67.6 57.6,69 56,72! 57,66 56.4,61 57.4,57.6! 54,61 52.6,65 52,69! 55,66 55,70 54.6,74! 53,78 53,81 53.6,84.4! 56,79 60,76.4 62.4,75.6! 60.6,79 60.6,82 61,85! 63.6,80 66,78 68,78.6! 67.4,82 68,85 69.4,88! 71.6,83 72,79 71.4,75! 71,71 70,68 68,66.4! 65,65.6 62.6,63.4 62.4,60.4! 62.4,57.6 63,55.6 63.4,54!", w), circle(80.4, 60.2, 1.1, m), pen("66.6,55.6 69,55.8", w, .7))
    k.add(blob("23.6,92! 28,96 34,99 40,99.4! 36,100.6 32,101 29,100.6! 33,102.4 36,103 38,103! 32,105 26,104.6 22,103! 23,104.6 24,105.4 25.6,106! 18,106.4 14.6,102 15,99! 15.6,95 19,93 23.6,92!", w), pen("18,96 22,99 27,99.6", m, 1.1), pen("17.4,100 20,102.4 23,102.8", m, 1.1), blob("61.6,88! 63,93 65,99 66,105! 67.4,99 68,94 68.4,91! 66,92.4 63,91 61.6,88!", w), pen("65,107.4 65.4,110", w, .7), pen("68,107.4 68.4,110", w, .7), pen("42,104.4 48,104.6 51,105.6", w, .9))
    k.add(pen("28.6,90 34,95.6 41,97 49,92.4 55,84", w, 1.5), g(atm(w, w, bg=m), 33.4, 81, .27, rotate=-20))


@campus("Texas Christian University", (95.7, 12.7, 210, 35), LIGHT, bands=((0, 119, "#4c2775"),), tag=("HORNED FROGS", 78.6, 217, 138, 13.6, "#4e2a72", "impact", dict(ls=.6)), number=LIGHT, cx=191.7, y=47.4)
def tcu(k):
    w = LIGHT
    k.add(path("M12.4 66 Q23 61 34.8 59.4 V69 L31.4 69.6 V84.4 L30.6 84.6 V88 L17.6 92.6 V83.4 L20.6 82.4 V71.4 L18.6 72 V75 L12.4 77.4 Z", w), path("M42 59.8 H52 L57.4 65 V71.6 H49.6 V67.6 L47.6 66.2 H45.6 L43.8 67.8 V78 L45.6 79.6 H47.6 L49.6 78 V74.4 H57.4 V80.6 L52 86 H41.6 L36.2 80.4 V65.4 Z", w), path("M58.6 60.2 L71 62.6 V72.6 L68.6 72.2 V80.6 L70.6 82.6 L72.4 83 L73.6 81.6 V73.4 L71.4 72.8 V63 L82.6 66.6 V77.6 L80.4 76.8 V86.4 L73.4 92.4 L64.6 89.4 L59.8 83.6 V70 L58.6 69.8 Z", w))


@campus("Texas Exes", None, LIGHT, bands=((0, 150, "#d56a22"),), tag=(("T", 83.7, 101.4, 36.7, 23.4, LIGHT, "slab"), ("E", 113, 132, 36.7, 23.4, LIGHT, "slab"), ("X", 140, 162, 36.7, 23.4, LIGHT, "slab"), ("A", 169, 191.4, 36.7, 23.4, LIGHT, "slab"), ("S", 200, 218.6, 36.7, 23.4, LIGHT, "slab"), ("TEXAS·EX", 113, 183.6, 137, 14.6, LIGHT, "impact")), number="#ecf1f5")
def texas_exes(k):
    o, w = "#d56a22", LIGHT
    k.add(circle(49.6, 80, 34.4, w), circle(49.6, 80, 32, o), circle(49.6, 80, 30.4, w), path("M31.4 64.6 C22 78 26 105.4 49.6 105.4 C73 105.4 77.4 78 67.8 64.6 C64.6 63.6 63.4 65.8 64.6 68.2 C71 82 67 99.6 49.6 99.6 C32.4 99.6 28.4 82 34.6 68.2 C35.8 65.8 34.6 63.6 31.4 64.6 Z", o))
    k.add(path("M37 60 H62 V67.6 L59 65.6 H53 V94 L53.8 96.4 H45.4 L46.2 94 V65.6 H40 L37 67.6 Z", o), words("E", 35, 42.4, 89, 14.6, o, "slab"), words("X", 56, 65.4, 89, 14.6, o, "slab"))


def snarling_cat(c, edge):
    """A bobcat's head in profile, jaws wide, in one flat colour with an edge; about 62 x 72 from (15, 40)."""
    d = "29,41! 31,47 33,50 35,52! 40,56 48,60 56,63.6! 64,67 71,72 73.6,80! 76,83 78,87 77.6,91! 77,94 75.6,96 75,97.6! 72.6,98.6 71,98 70,97.6! 68,99.6 65.6,100 64,100! 64,104 62,107 60,110! 57,112.6 51,112.6 47,110.6! 50,110 53,109 54,107.4! 50,107 46,105 45,102! 48,103 50,103.4 51.4,102.6! 49,100 45,98 41,98! 32,97 23,99 16,104! 18,97 24,92 31,89.6! 27,89.6 21,91 17,93! 18,86 23,81 29,78! 26,78 23,79 20,80! 22,72 28,66 36,64! 34,62 32,59 31.6,57! 28.6,54 27.4,50 28,47! 28,45 28.4,43 29,41!"
    o = blob(d, c, stroke=edge, sw=1.5) + blob("52,91! 57,88 64,88.4 68.4,91.4! 70,95 67,98.6 63.6,99.6! 58,101 54,98 52,91!", "#1c1a1b", stroke=edge, sw=1.2)
    return o + blob("39,59! 46,61 52,64 56,67.6! 50,66.6 44,65.6 40,65.6! 39,63 38.6,61 39,59!", edge) + blob("63.6,76! 66,77 68,79 67.6,81.6! 65,81 63.6,79 63.6,76!", edge) + blob("72,88! 74,87.6 75.4,89 75,91! 73.6,91 72.4,90 72,88!", edge) + "".join(pen(p, edge, 1.1) for p in ("20,80 28,75 38,72.6", "18,93 28,86 42,82.6", "17,103 26,96.6 38,95 50,97", "36,64 34,67", "33,51 35,57 37,60"))


@campus("Texas State University", (89, 13, 209.3, 33.3), LIGHT, "slab", bands=((0, 119.6, "#1c1a1b"),), tag=(("TEXAS STATE", 97.7, 201, 137, 12.6, "#a08a50", "impact", dict(stroke="#a08a50", sw=1.6, ls=.6)), ("TEXAS STATE", 97.7, 201, 137, 12.6, "#5a1f2a", "impact", dict(ls=.6))), number=LIGHT)
def texas_state(k):
    m, gd = "#5a2430", "#a08a50"
    k.add(snarling_cat(m, gd), path("M246 15.6 Q264.6 12 283.4 15.6 V29.6 H277 V32.6 Q264.6 30.6 252 32.6 V29.6 H246 Z", m, stroke=gd, sw=1.3), words("TXST", 249.4, 280, 27.6, 10, "#1c1a1b", "impact", stroke="#1c1a1b", sw=1.4), words("TXST", 249.4, 280, 27.6, 10, gd, "impact"))


@campus("The University of Texas at Dallas", (100, 13.7, 203, 39.3), LIGHT, bands=((0, 122, "#0e3d2d"), (122, 124.8, "#6fb7a4")), corner=(249, 13.7, 30.6, LIGHT), tag=("THE UNIVERSITY OF TEXAS AT DALLAS", 73, 225, 138.4, 8.2, "#0c3626", "impact"), number="#ebf1f7", y=48)
def ut_dallas(k):
    o, w = "#dd7a2a", LIGHT
    k.add(circle(48.2, 78.8, 35.4, w), circle(48.2, 78.8, 33.6, o), path("M28.6 56.8 H68.4 V63.6 L65.4 61.4 H52.2 V100.6 L54 103.4 H42.4 L44.4 100.6 V61.4 H31.4 L27.4 63.6 Z", w), path("M23.8 65 H34.4 V67.4 H32.6 V92.4 Q32.6 95.4 36 95.4 V66.6 L34.6 65 H42.4 V67.4 H41.6 V97.8 H36 V98.6 Q25.6 99.4 25.6 91 V67.4 H23.8 Z", w), path("M54.2 64.6 H64 Q74.6 65 74.6 81.6 Q74.6 98 64 98.4 H54.2 V95.8 H55.4 V67.2 H54.2 Z M62.2 68.4 V94.6 Q67.4 94.6 67.4 81.6 Q67.4 68.6 62.2 68.4 Z", w).replace("<path ", '<path fill-rule="evenodd" ', 1))


@campus("The University of Texas at El Paso", (94.3, 11.3, 206.7, 36.3), LIGHT, bands=((0, 119, "#ce721d"),), corner=(257.3, 10.7, 26, LIGHT), tag=("THE UNIVERSITY OF TEXAS AT EL PASO", 71, 228, 138.6, 10.6, "#d2721e", "impact"), number="#ecf1f5")
def utep(k):
    w = LIGHT
    k.add(blob("15,64.6! 24,59.6 33,57 41.4,56.6! 41.4,55 41.6,54.4 42,54.4! 47,54.4! 47.4,55 47.6,56 47.4,56.6! 57,57.4 66,60 74.4,63.4! 64,63 54,63.6 46,65! 38,63.6 26,63 15,64.6!", w), poly([(38, 64), (47.4, 64), (38.4, 100), (31.6, 103), (35, 88), (42, 66.6)], w), path("M11.6 69.6 H22.4 L18.6 92 Q18.4 95.6 21.6 95 Q24.6 94.4 25.4 91 L30 69.6 H38 L32 93 Q29.6 101.4 20 101.6 Q10 101.6 11.4 92 L14.6 72.4 H11.6 Z", w), path("M46.4 70.6 L63 69 L61.4 75.4 L53.4 76.4 L52.4 79.6 L59.4 78.6 L58 84.2 L51 85.2 L50 88.8 L58.4 87.6 L56.6 93.4 L41 95.6 Z", w), path("M64 68.6 L74.6 67.6 Q78.4 67.6 77 73 L75.4 79 Q74 83.6 69.6 84 L66.6 84.4 L64.8 91.4 L57.6 92.6 Z M69.8 74 L68 79.4 L70 79.2 Q70.8 79 71.4 77 L72 74.8 Q72 73.8 71.2 73.8 Z", w).replace("<path ", '<path fill-rule="evenodd" ', 1))


@campus("University of Alabama", (96, 13.7, 207.7, 38), "#1a1a1c", sheet=PALE, tag=("ROLL TIDE ROLL", 82.4, 220, 138.2, 13, "#a21e36", "sans", dict(style="italic", weight="800")), cx=191.7)
def alabama(k):
    c, w = "#9e1f38", PALE
    k.add(flag_map(k, 254.7, 15, 24.3, "#1a1a1c", "#123a78"))
    k.add(circle(52.6, 82.6, 39.6, "#141416"), circle(52.6, 82.6, 38.2, w), circle(52.6, 82.6, 36.4, c), circle(52.6, 82.6, 24, w), round_word("ALABAMA", 26.8, 0, 7, SILVER, 52.6, 82.6, 116, "slab"), round_word("CRIMSON TIDE", 26.8, 180, 6, SILVER, 52.6, 82.6, 146, "slab", True), lab(52.6, 97, "A", 40, c, 30, BRUSH, "400", stroke=c, sw=1.4))


@campus("University of Arkansas", (100, 13, 205, 35), LIGHT, sheet=PALE, bands=((0, 41, "#c8293b"), (121.4, 150, "#c8293b")), tag=("RAZORBACKS", 99.7, 191, 137.6, 12.4, LIGHT, "slab"), edge="#5a1018")
def arkansas(k):
    k.add(g(_razorback("#c8293b"), 5.4, 27, .68))


@campus("University of Colorado", (97.7, 13.7, 210.3, 33), LIGHT, "slab", sheet=PALE, bands=((0, 116.4, "#1d1b1e"),), corner=(256, 12.3, 24, LIGHT), tag=(("Forever", 85.6, 155.6, 135.8, 14, "#1a181b", "light"), ("Buffs", 157, 213, 135.8, 14, "#1a181b", "sans", dict(weight="800"))), number=LIGHT, cx=192.4, y=48.6, edge="#cfc08a")
def colorado(k):
    gd, kk = "#cfc08a", "#1d1b1e"
    k.add(blob("20,65! 22,62.6 25,62.6 27.4,62.4! 30,58.4 34,57 37,55.6! 42,46 52,41.6 62,42! 70,42 77,46 80.6,53! 86,52.4 92,55 97,60! 100,66 100,73 97,79! 95,85 88,91 82,91! 80,90 79,88.6 78.6,87.4! 76,89.6 73,91 70.6,91.6! 68.6,96 64,100 60,100! 55,100.6 53,98 54.4,94! 55,90 54.6,88 53.4,86! 47,89 37,89 29,87! 27.6,92 26,99 22,103! 19,104.6 17,102 16,99! 13,95 13,91 16,90! 20,88 22,84 22.4,79! 21,74 22.4,70 23.6,68! 22,68 20.6,66.6 20,65!", kk, stroke=gd, sw=2.4), blob("90.4,65! 91,70 90,74.6 87,75.6! 84,75 84,71 86,69! 87.6,67 89.4,66 90.4,65!", LIGHT))
    k.add(v.word("C", 38.6, 50, 28, 27, gd, kk, s=6.6, ew=1, foot=False), v.word("U", 48, 60, 28, 28, gd, kk, s=6.6, ew=.9))


@campus("University of Florida", (94, 12.3, 208.6, 33.3), LIGHT, "slab", bands=((0, 117, "#030304"), (117, 118.4, "#d8692e")), tag=(("GATORS", 113, 183, 138, 14, "#d8692e", "impact", dict(style="italic", stroke="#d8692e", sw=2.2)), ("GATORS", 113, 183, 138, 14, "#0a4f94", "impact", dict(style="italic"))), number="#ebf1f7", y=48, edge="#d8692e")
def florida(k):
    o, b, w = "#e0702e", "#0a4f94", LIGHT
    k.add(ellipse(45.4, 81, 34.6, 20.6, w), ellipse(45.4, 81, 33.4, 19.4, o), ellipse(45, 80, 27.6, 14.4, b), g(v.gator("#0f6b38", "#123a6e"), 44.6, 79.6, .6, rotate=-3), v.word("UF", 254, 14.8, 28, 20, o, LIGHT, s=5, ew=.9))


@campus("University of Georgia", (81.3, 11.7, 219, 39), LIGHT, bands=((0, 118.6, "#030406"), (121.6, 150, "#be1c19")), corner=(253, 12, 31, LIGHT), tag=("UGA BULLDOGS", 91, 207, 135.4, 9.6, LIGHT, "sans", dict(weight="800")), number="#d9dade")
def georgia(k):
    k.add(ellipse(47, 78, 33.4, 21.2, "#be1c19"), ellipse(47, 78, 32, 19.8, LIGHT), ellipse(47, 78, 30.6, 18.4, "#1c1b1d"), path("M60.4 87.4 C52 92 31.4 90 31.4 78 C31.4 66 52 62.6 61 70.4 H76.4 V75.4 H46 C42.6 75.4 41.6 77 41.6 79 C41.6 80.6 42.6 81.8 45 81.8 H62.6 Z", LIGHT))


@campus("University of Houston", (99.7, 13.2, 214.7, 35), "#de1e36", sheet=PALE, tag=("University of Houston", 89.5, 220.5, 135.6, 10.8, "#cf2032", "roman"), edge="#26262a")
def houston(k):
    r, w = "#de1e36", LIGHT
    k.add(inside(k, rect(0, 0, 82.6, 150, r)))
    u, h = ("U", 16.4, 53, 40, 35), ("H", 30.6, 73, 40, 32)
    for c, e, some in ((w, 3.6, (u, h)), (r, 2.4, (u, h)), (w, .1, (u,)), (r, 1.4, (h,)), (w, .1, (h,))):
        k.add("".join(v.word(*a, c, c, s=8, ew=e) for a in some))


def hawk(c, bg):
    """A hawk's head in profile, swept back, in one flat colour; 64 wide and 40 tall from (14, 50)."""
    return (path("M14.4 88 C13 84.6 13.4 82 14.2 79.6 L11 81.4 C10.4 78 11 75.4 12.4 72.6 L9.8 73.6 C13 60 24 51.4 38 51.4 C52 51.4 64 57 66.6 66 C66 68.6 64 69.2 61.6 68.6 C59 67.8 57.6 65.6 57 63 "
                 "C56 68 52.4 71 47.6 70.8 C52.6 74 52.8 80 49.6 85 C45.6 91.4 36 93 30.4 90 C27 86.6 28.6 81 33 79.4 C38.6 77.6 39.6 73.4 37 70.4 C28 70 20 77 14.4 88 Z", c)
            + path("M43.4 63 C47 62.4 51 62.6 54.4 63.4 C53 67.4 47 69 43.4 63 Z", bg) + path("M69 66.6 C75 69.4 78.2 75 78 80.4 C77.8 84 76.4 86.6 74.4 88 C73.4 82.4 69.6 79 65 79 C62 79 59.6 80 57.8 81.8 C59.6 75 64 70 69 66.6 Z", c) + path("M57 83.4 C60 85.4 63 86.4 65.6 87.4 L66.8 89.8 C62 90.8 57.6 88.4 57 83.4 Z", c))


@campus("University of Iowa", (83, 12.7, 217.7, 35), LIGHT, "slab", sheet=PALE, bands=((0, 124.4, "#030303"),), corner=(249.7, 12.7, 26, LIGHT), tag=(("HAWKEYES", 102, 197, 139, 11.6, "#f2c81e", "black", dict(stroke="#f2c81e", sw=3)), ("HAWKEYES", 102, 197, 139, 11.6, "#101010", "black")), number=LIGHT, y=52.2)
def iowa(k):
    k.add(hawk("#f2c81e", "#030303"))


@campus("University of Kansas", (90, 15, 210, 34.5), LIGHT, sheet=PALE, bands=((0, 40, "#0666b0"), (119.8, 150, "#d52238")), tag=("JAYHAWKS", 92, 199, 136, 12, LIGHT, "roman"))
def kansas(k):
    k.add(g(big_beak(), 14.4, 47, 1.18))


@campus("University of Louisiana", (92.4, 9, 202.7, 31.6), LIGHT, sheet=PALE, bands=((0, 35.6, "#c62632"), (121.6, 150, "#c62632")), tag=(("RAGIN’ CAJUNS", 95, 200, 136.6, 11, "#141214", "impact", dict(stroke="#141214", sw=3)), ("RAGIN’ CAJUNS", 95, 200, 136.6, 11, LIGHT, "impact")), edge="#201416")
def louisiana(k):
    r, w, kk = "#c62632", LIGHT, "#17171a"
    flames = "".join(g(blob("-4,0! -6,-8 -1,-11 -3,-18! 3,-14 6,-7 4,0!", "#ee8a2e"), 50, 78, 1.06, rotate=a) for a in range(0, 360, 30))
    k.add(circle(49.6, 77.8, 34.4, kk), circle(49.6, 77.8, 33, SILVER), circle(49.6, 77.8, 31.6, kk), circle(49.6, 77.8, 30.6, r), flames, circle(50, 78, 12, "#ee8a2e"))
    for txt, mid, sp, ins in (("LOUISIANA", 0, 108, False), ("RAGIN’ CAJUNS", 180, 178, True)):
        k.add(f'<g stroke="{kk}" stroke-width="2.4" stroke-linejoin="round">{round_word(txt, 22, mid, 6.2, kk, 49.6, 77.8, sp, "sans", ins)}</g>', round_word(txt, 22, mid, 6.2, w, 49.6, 77.8, sp, "sans", ins))
    k.add(fleur(49.8, 77.4, 35, SILVER, kk, 1.4))


@campus("University of Michigan", (88, 12, 216.3, 38.7), "#f0c02e", sheet=PALE, bands=((0, 113.6, "#212a55"),), tag=("GO BLUE", 115.6, 188.6, 137.6, 14.6, "#212a55", "narrow"), number="#d9dade", y=46.8, edge=LIGHT)
def michigan(k):
    y = "#f0c02e"
    k.add(g(path(SHAPE, LIGHT, stroke=LIGHT, sw=8, join="round") + path(SHAPE, y), 253, 14, .26), path("M11.6 50 H33 L44.6 67.6 L57 50 H77.4 V64.4 H72.6 V86 H77.4 V100 H52.6 V86 H57.6 V72.4 L44.6 90.8 L31.4 72.4 V86 H36.6 V100 H11.6 V86 H17 V64.4 H11.6 Z", y))


@campus("University of Mississippi", (93.4, 14.7, 203, 35), "#0a2a5a", "slab", sheet=PALE, corner=(250.3, 11.3, 26.7, "#0a2a5a"), tag=("HOTTY TODDY", 93.4, 202.6, 137.2, 8.6, "#cf1f34", "sans", dict(weight="800")))
def ole_miss(k):
    r, n, w = "#d6203a", "#1d2b57", LIGHT
    k.add(inside(k, rect(0, 0, 89.6, 150, n)))
    k.add("".join(slant(lab(x, y, t, 49, c, wd, BRUSH, "400", stroke=c, sw=sw), 6, x, y) for c, sw in ((w, 4.6), (r, 2)) for t, x, y, wd in (("Ole", 33, 74, 40), ("Miss", 53, 107.6, 60))))


@campus("University of Nebraska", (91.3, 12.7, 205, 32), LIGHT, "slab", bands=((0, 117.6, "#040605"), (117.6, 119, "#c61236")), tag=(("HUSKERS", 98.4, 201, 139, 15, "#c61236", "slab", dict(stroke="#c61236", sw=1.2)),), number="#d7dde4", y=45)
def nebraska(k):
    r, w = "#c8143a", LIGHT
    d = "M15 45.6 H35.4 L56.4 77.6 V61.6 H51.6 V45.6 H76.6 V61.6 H71.4 V90.6 H76.6 V106.6 H56 L35 74.6 V90.6 H40 V106.6 H15 V90.6 H20 V61.6 H15 Z"
    k.add(path(d, r, stroke=r, sw=4.4), path(d, w, stroke=w, sw=2.2), path(d, r))


@campus("University of North Texas", (94, 12.7, 203.7, 37.7), LIGHT, sheet=PALE, bands=((0, 119.4, "#00783b"),), corner=(253, 12.3, 25, LIGHT), number="#d9dade")
def north_texas(k):
    w, gr = LIGHT, "#00783b"
    k.over(small_caps("MEAN GREEN", 86, 216, 138, 13.6, "#067236", "georgia"))
    # an eagle stooping to the right, wings swept back
    k.add(blob("21.4,23.4! 28,32 40,43 51,53.4! 45,44 40,37 38,32.6! 38,29 39,27 39.6,25! 44,31 52,41 59,50! 66,57 69,63 69,70! 73,72 77,76 78.6,81.4! 78.4,82.6 77.4,83 76,82.6! 74.6,81.6 73,82 71.6,83! 72,86 71.4,88.6 69,89! 67.6,88 65.6,90 64.6,90.6! 64,87 60,83 55,81.4! 51,80 48,82 42,81.6! 38,79.6 36,77.6 35,76! 40,76.4 42,76 43,75.6! 38,74 34,72 30.6,70! 38,70 45,70.4 51,70.8! 40,66 28,59 21,54.6! 18.4,52 17.6,49 20,46.4! 17,43 16.6,39 19,35! 17,31 18,27 21.4,23.4!", w))
    k.add("".join(pen(p, gr, 1.5) for p in ("19.6,35.4 34,48 52,60.6", "20.4,46.6 34,57.4 53,67", "38.4,38 50,50 62,61 67.6,70", "44,41.6 52,50.4 58,55")), pen("67.6,70 68,76 66,81", gr, 1), circle(74, 78.4, .9, gr), pen("68,82 70,80.6 73,81.4", gr, .8))
    k.add(words("UNT", 20.6, 73.6, 114, 17, w, "georgia", stroke=w, sw=.8))


@campus("University of Notre Dame", (100.7, 10, 199, 26.7), "#0a2a5a", "slab", sheet=PALE, bands=((118.8, 150, "#002a5a"),), corner=(250.7, 9, 28, "#0a2a5a"), tag=("NOTRE DAME", 97, 198, 135, 10.6, LIGHT, "slab"), number="#002553", n=7)
def notre_dame(k):
    n, gd = "#0a2a5a", "#a08a56"
    k.add(inside(k, "".join(v.word("D", 6, 58, 60.6, 28.6, c, c, s=7, ew=e, foot=False) + v.word("N", 21, 47.6, 39.6, 49, c, c, s=7.8, ew=e) for c, e in ((gd, 1.4), (n, .1)))))


@campus("University of Oklahoma", (102, 11.3, 196, 29.7), LIGHT, "gothic", sheet=PALE, tag=("BOOMER SOONER", 85.6, 218.6, 135, 11, LIGHT, "slab"), number="#d9dade")
def oklahoma(k):
    c = "#a80d39"
    k.add(inside(k, rect(80, 0, 220, 150, c)), path("M24.4 40.4 H45 L56.6 52 V86 L45 98 H24.4 L12 86 V52 Z M29 52 L23.6 56.4 V82 L28.4 86.4 H41.4 L45.6 82 V56.4 L41 52 Z", c).replace("<path ", '<path fill-rule="evenodd" ', 1), path("M28.6 66.4 H40.6 V105 L45 109.4 H58 L62.4 105 V66.4 H74 V109.6 L62.4 121 H40.6 L28.6 109.6 Z", c))


@campus("University of Texas at Arlington", None, LIGHT, sheet=PALE, bands=((0, 44, "#ea7a2e"), (122, 150, "#0065ad")), tag=(("TEXAS", 100.6, 198.8, 35, 20.6, LIGHT, "georgia", dict(stroke=LIGHT, sw=2.6)), ("TEXAS", 100.6, 198.8, 35, 20.6, "#0065ad", "georgia"), ("UT ARLINGTON", 90.6, 209.4, 136.2, 10, LIGHT, "sans", dict(weight="800"))))
def ut_arlington(k):
    o, b, w = "#e8772c", "#0a68b0", PALE
    k.add(blob("61,51.6! 64,53 67,56 68,60.6! 73,61 78,64 81,68! 83,73 88,80 94,87! 95.6,91 95,95 92,97! 90,100 87,101.6 83,101! 81,100 80,98 79,96! 76,94 70,92 64,89! 58,86 52,88 52,95! 53,102 58,108 65,114.6! 56,109 44,107 34,105! 30,103 28,100 26.4,97! 22,95 17,91 12,88! 14,87 16,86.6 17.6,86.6! 15,84 11,82 9.6,80.4! 14,80 18,79.6 22,79! 19,76 17.6,74 16.6,72.6! 21,71 24,69 27,66! 24,65 22,64.4 20.4,64.6! 27,61 33,59 38,58.6! 37,57 35,55 33.6,54.6! 42,54.6 52,55 60,58!", w, stroke=o, sw=1.8))
    k.add(blob("58.6,59.4! 48,56.4 40,57 37,57! 40,60 40,60.4 41,61! 34,61 29,63 26,64.6! 28,65.6 30,66.4 30.6,67! 27,71 23,73 20,74! 23,77 25,79 26,80.6! 21,81.6 17,82 14,81.6! 18,84 21,86 22,88! 20,88 18,88.4 17,89! 21,92 24,95 26.6,99! 24.6,86 30,70 44,63.6! 49,61 54,60 58.6,59.4!", b, stroke=o, sw=1.2), "".join(pen(p, o, 1.4) for p in ("35,100 31,86 36,73 50,65", "47,104 45,96 46,90")), blob("64,76! 56,75.6 49,80 48.4,90! 49,98 54,104 60,110! 54,100 52,94 53,90! 54,86 57,86 60,86.6! 59,82 61,78 64,76!", o), pen("66,76 73,79 79,87", o, 1.2), pen("62,53.6 63,57 65,60", o, 1.1), pen("75,67.4 78,69 79,72 76.6,71 75,67.4", o, 1.3), pen("91,90.6 89.4,92 90.4,93.6", o, 1.1), pen("84,98 88,97 91,95", o, 1))


@campus("University of Texas at San Antonio", (82.7, 12, 216.7, 30.6), LIGHT, "square", bands=((0, 43.4, "#ca4d1d"), (46.4, 122, "#091e39"), (124.6, 150, "#ca4d1d")), corner=(253, 12, 25, LIGHT), tag=("ROADRUNNERS", 81, 216.7, 138, 10, LIGHT, "black"), number="#d9dade", y=54.6)
def ut_san_antonio(k):
    n, o, w = "#0c2244", "#d0521f", "#eef1f6"
    d = "31,18! 44,16.6 56,20 62,27! 66,29 68,31 68,33.6! 76,34 87,38 94,46! 86,44.6 80,45.4 74,46.4! 68,48 62,52 53,57.4! 44,54 36,50 30,45! 24,44 19,43 14,42! 18,41 21,39.6 23,38! 18,37 13,36 9.6,35.4! 18,33 26,31.6 32,31! 24,29 16,28 11,27.6! 21,25 30,23.6 38,24! 35,21.6 33,20 31,18!"
    k.add(blob(d, w, stroke=w, sw=3.4), blob(d, n), blob("38,26.4! 45,29 52,28.6 58,31! 60,33 62,37 64,40! 60,37.6 57,36.4 54,36! 50,37 49,39 51,42! 44,42.4 36,40 28,42! 34,36 43,34.6 48,34! 45,31 41,29 38,26.4!", o), blob("51.6,34.8! 56,32.6 61,35 62.6,38.4! 60,41 55,41 53,39!", w), circle(57.6, 37, 1.9, n), blob("66,36! 74,36 84,39.6 90,44! 80,42.6 72,43.4 62,45.4! 60,43 64,40 66,36!", w), pen("62,43 72,40.4 84,41.6", n, .9), blob("50,45! 53,47 57,46.6 58,45.6! 57,49 54,52 50,53! 52,50 51.6,47.6 50,45!", o))
    k.add(slant(words("UTSA", 16, 80, 88, 15, w, "georgia", stroke=w, sw=2.4) + words("UTSA", 16, 80, 88, 15, n, "georgia", stroke=n, sw=1.1) + words("UTSA", 16, 80, 88, 15, w, "georgia"), 10, 48, 82))


@campus("University of Virginia", (101.6, 13, 201.2, 33.5), LIGHT, sheet=PALE, bands=((0, 43.6, "#232d4b"),), tag=("WAHOOWA", 97.4, 201.4, 136.4, 11.6, "#dd5a2c", "roman", dict(stroke="#dd5a2c", sw=.4)), number="#232d4b")
def virginia(k):
    n, o = "#232d4b", "#e4672c"
    k.add(path("M27 57.4 H42 V60 L46.4 72.6 L52 60 V57.4 H66.6 L46.4 94 Z", n), path("M31.4 60 H39.6 L46.4 78.6 L54.6 60 H62 L46.4 89 Z", o), path("M39.6 60 L46.4 78.6 V89 L35.4 60 Z", "#c84e1e"))
    s = blob("14.6,82.6! 24,91.6 38,98 56,100! 62,100.6 66,101 69,101! 69,103 68.6,103.6 68,103.6! 60,103.6 52,102.4 44,100.6! 32,97.4 22,92 14.6,82.6!", n) + path("M62 101.6 H74.6 V104 H62 Z M60 103 C61 109 71 109.6 71.6 103.6 L69.6 103.4 C68.6 106.6 63.4 106.4 62.4 103 Z", n)
    k.add(mirror(s, 47))


@campus("UT Longhorns Black", (94.3, 11, 206, 29.4), LIGHT, "slab", sheet=PALE, bands=((0, 114.4, "#1a181b"),), corner=(256.3, 12.7, 24, LIGHT), tag=("HOOK ’EM HORNS", 74.6, 221.4, 131.4, 9.4, "#d2722a", "slab", dict(stroke="#d2722a", sw=.5)), number=LIGHT, y=46.2)
def ut_black(k):
    k.add(inside(k, blob("0,42! 6,42.6 12,42.4 14,42.6! 18,41.6 21,42.6 23,43.6! 32,46 42,44 50,38! 60,31 72,25.4 86,26! 89.6,27 89.4,30.6 87,30.6! 74,29 64,35 56,42! 50,47 45,50 41,53! 43,55 47,55 48,58! 47,61.6 38,64 30,60! 29,68 24,75 22,83! 21,89 24,92 23,97! 22,103 16,105.4 0,105!", PALE)))


@campus("UT Tower", (95.3, 13.2, 207, 31.6), LIGHT, "slab", sheet=PALE, bands=((0, 42, "#040404"), (124, 150, "#040404")), tag=("HOOK ’EM HORNS", 84.7, 213, 134.8, 9, LIGHT, "slab"), n=7, cx=167.5, y=52.8)
def ut_tower(k):
    o, w = "#d5702a", PALE
    k.add(g(longhorn(o, LIGHT), 266, 23.6), circle(31, 41, 9.6, w), rect(21.4, 41, 19.2, 3, w))
    k.add(path("M27.6 35.4 L28.4 33.6 H33.6 L34.4 35.4 Z", o), rect(24, 35.4, 14, 1.6, o), rect(23.4, 37, 15.2, 2.2, o), rect(24.6, 39, 12.8, 10.6, o), "".join(rect(x, 40, 1.2, 9, w) for x in (26.6, 29, 31.6, 34.2)), rect(23, 49.6, 16, 11.6, o), rect(19, 55, 24, 6.4, o), rect(18, 53.6, 2.6, 8, o), rect(41.4, 53.6, 2.6, 8, o), circle(31, 55.6, 3.3, w), circle(31, 55.6, 2.6, o), circle(31, 55.6, 2, w), circle(31, 55.6, .5, o), rect(16.6, 61.4, 28.8, 1.6, o), rect(16.6, 64, 28.8, 2.2, o), rect(17, 67.4, 28.6, 56.6, o),
          "".join(rect(x, y, 1.6, 4, w) + line(x + .8, y, x + .8, y + 4, o, .4) for x in (24.6, 30.2, 35.8) for y in [69.4 + 5.2 * i for i in range(10)]))


# ------------------------------------------------- fraternities and sororities

@campus("Alpha Kappa Alpha", (95.3, 11, 203, 30), "#06a266", sheet=PALE, tag=("Alpha Kappa Alpha Sorority, Inc.", 91.4, 222, 134.6, 7, "#0a9a60", "sans", dict(weight="800")))
def alpha_kappa_alpha(k):
    pk = "#ea8c9c"
    ghost = "".join(circle(x, y, 9, "none", stroke=c, sw=.8) for x, y, c in ((24, 74, "#f2b0ba"), (30, 48, "#f2b0ba"), (66, 34, "#f2b0ba"), (80, 20, "#f2b0ba"), (22, 112, "#d87a8a"), (74, 128, "#d87a8a"), (101, 22, "#b8e0cc"), (118, 44, "#b8e0cc"), (108, 66, "#b8e0cc"), (122, 78, "#b8e0cc"), (142, 90, "#b8e0cc"), (134, 104, "#b8e0cc"), (112, 108, "#b8e0cc"))) + blob("66,40! 90,34 104,50 106,70! 118,80 130,92 128,96! 112,104 96,106 84,104!", "#8fd0b0", opacity=.32)
    k.add(inside(k, rect(0, 0, 86.4, 150, pk) + ghost), g(greek.ivy("#0f9a58", "#ea8c9c", "#f7f8f6", "#1f8a56"), 48.6, 79, .9))
    k.over(words("1908", 36.4, 59, 126, 7.6, PALE, "roman", style="italic", stroke="#d06a7c", sw=.4))


@campus("Alpha Phi Alpha", (114, 13.7, 191, 31), "#c0ad70", sheet=PALE, bands=((0, 38, "#1e1c1f"), (116, 150, "#1e1c1f")), tag=("ALPHA PHI ALPHA", 83.4, 217.6, 132, 9.4, "#c0ad70", "sans"), y=47.4)
def alpha_phi_alpha(k):
    k.add(words("ΑΦΑ", 25.6, 58, 35.4, 10.4, LIGHT, "serif"), words("1906", 28.6, 54.6, 128.6, 9, LIGHT, "serif"), g(greek.alpha_crest(k), 41.6, 79, .86))


@campus("Delta Sigma Theta", (92, 14.7, 206, 35), LIGHT, "slab", sheet=PALE, bands=((0, 41, "#d2202c"),), corner=(253, 14.7, 27, LIGHT), edge="#4a1016")
def delta_sigma_theta(k):
    k.over(small_caps("DELTA SIGMA THETA", 82, 218, 135.4, 9.6, "#ba2a2a", "roman", weight="400"))
    k.add(g(greek.delta_crest("#d2202c", PALE), 46.6, 88.6, 1.05))


@campus("Kappa Alpha Psi", (106.4, 11.8, 217.6, 30.6), "#ba2a42", sheet=PALE, corner=(254.7, 13, 24, "#ba2a42"), tag=("KAPPA ALPHA PSI", 91, 220, 137.6, 10.6, "#ba2a42", "sans", dict(weight="800")), edge="#26262a")
def kappa_alpha_psi(k):
    k.add(inside(k, rect(0, 0, 84, 150, "#bf2640")), arch("ACHIEVEMENT", 20, 76, 47.6, 7.4, 4, LIGHT, "sans"), g(greek.kappa_crest("#bf2640", "#e8c21e"), 48.6, 82, .78), arch("1911", 32, 66, 128, 9, 1, LIGHT, "black"))


@campus("Phi Beta Sigma", (96.3, 13.3, 203.7, 32.7), LIGHT, tag=("Brotherhood, Scholarship & Service", 74, 225, 136, 7.8, "#122a66", "serif"), number=LIGHT, cx=185.1, y=48.6)
def phi_beta_sigma(k):
    b, w = "#153c7d", SILVER
    k.add(inside(k, path("M0 0 H300 V122 H71 L58.6 92 L58.6 52 L73.6 17 H0 Z", b) + path("M0 14.8 H77 L61.6 48.4 M59.6 108 L69 122.6", "none", stroke=w, sw=1)))
    k.over(words("1914", 248, 285, 37.4, 13, LIGHT, "roman"))
    k.add(words("ΦΒΣ", 17, 55, 36, 12, b, "roman"), circle(46, 80, 35.6, w), circle(46, 80, 34.4, b), circle(46, 80, 26.4, w))
    k.add(round_word("PHI BETA SIGMA FRATERNITY, INC.", 28.4, 8, 3.8, LIGHT, 46, 80, 142, "roman", weight="400"), round_word("BROTHERHOOD · SCHOLARSHIP · SERVICE", 28.4, 178, 3.5, LIGHT, 46, 80, 136, "roman", True, weight="400"), "".join(star(x, y, 1.6, LIGHT) for x, y in ((16, 73), (15.4, 78.6), (15.8, 84))), g(greek.sigma_crest(b, SILVER), 46, 81, .58))


@campus("Sigma Gamma Rho", (80.7, 12.7, 220, 39.3), "#c39a26", bands=((0, 125.4, "#203d8d"),), corner=(254, 14, 26.7, LIGHT), tag=("SIGMA GAMMA RHO", 75, 223, 137, 8.4, "#1e428a", "black"), number=LIGHT, y=49.8, edge=LIGHT)
def sigma_gamma_rho(k):
    b, gd, kk, w = "#203d8d", "#8f7d68", "#1c1b1f", "#f4f5f7"
    k.add(inside(k, clip(k, "M0 0 H300 V125.4 H0 Z", blob("38,12.6! 48,24 54,38 54,52! 70,74 78,100 72,126! 48,126! 58,112 62,100 60,90! 50,108 36,116 26,126! 12,126! 18,112 20,106 24,98! 14,104 8,112 0,118! 0,72! 14,62 32,44 38,12.6!", gd))))
    k.add("".join(line(x0, 50, x1, 104, kk, 2) for x0, x1 in ((19, 74), (76, 21))), rect(45, 100, 4.8, 13, w, stroke=kk, sw=.8), path("M44 113 H51 L47.4 118 Z", w, stroke=kk, sw=.8))
    k.add(blob("47.4,40! 45,44 41.6,45 42.6,51! 45,54 50,54 53,51! 54,46 50.6,45 51,41! 49.6,43 48.4,43 47.4,40!", "#d8342c", stroke=kk, sw=.8), rect(42.6, 50.4, 10, 4, w, stroke=kk, sw=.8))
    sh = "18,56! 24,59 28,58 30.6,54! 38,58 57,58 64.6,54! 67,58 71,59 77,56! 79,70 78,82 74,88! 68,96 58,100 47.6,107! 37,100 27,96 21,88! 17,82 16,70 18,56!"
    k.add(blob(sh, w, stroke=kk, sw=1.3), pen("30.6,54 29,64 33,74 30,90", kk, .9), pen("64.6,54 66,64 62,74 65,90", kk, .9), "".join(pen(p, kk, .5) for p in ("21,58 20,68 21,76", "25,60 24,68 25,74", "74,58 75,68 74,76", "70,60 71,68 70,74")), arc_text("FOUNDED", 70, 0, 5, kk, span=18, family=SERIF, weight="700", cx=47.6, cy=132.6), arc_text("1922", 60, 180, 5.4, kk, span=13, family=SERIF, weight="700", inside=True, cx=47.6, cy=37))
    k.add(blob("34.4,70! 39,68 44,68.4 47.6,71! 51,68.4 56,68 60.8,70! 60.8,84! 56,82.4 51,83 47.6,85.6! 44,83 39,82.4 34.4,84!", "#d9ae2e", stroke=kk, sw=1), line(47.6, 71, 47.6, 85.6, kk, .6), words("Γ", 43.6, 51.6, 81, 8.6, b, "serif"), words("Σ", 19.4, 28.4, 82, 8.6, b, "serif"), words("Ρ", 67.6, 75, 82, 8.6, b, "serif"), line(35, 65.4, 42, 68.4, kk, 1.6), line(42, 65.4, 35, 68.4, kk, 1.6), star(53.4, 66.8, 1.8, "#d8342c"), star(59.4, 66.8, 1.8, "#d8342c"), pen("37,90 41,88.6 42,91 38,92", kk, 1.3), circle(47.6, 93.6, 2.4, w, stroke=kk, sw=1), line(44, 97, 51, 95, kk, .9), line(44, 95, 51, 97, kk, .9), pen("53,91.6 58,88.6 60,89.6", kk, 1.3))


@campus("Zeta Phi Beta", (84.7, 13, 216.3, 30), "#0f58a8", "square", sheet=PALE, cx=188.8, y=48.6)
def zeta_phi_beta(k):
    b = "#0f58a8"
    f1, f2, f3 = k.lin([(0, b), (.35, b), (1, PALE)], x2=1, y2=0), k.lin([(0, PALE), (1, b)], x2=1, y2=0), k.lin([(0, "#8a9ed0"), (.3, b), (.72, b), (1, "#c4cde4")], x2=1, y2=0)
    k.add(inside(k, rect(8, 0, 62, 31, f1) + rect(8, 32.4, 40, 1.2, f1) + rect(242, 0, 50, 31, f2) + rect(250, 32.4, 42, 1.2, f2) + rect(8, 117, 284, 1.4, f3) + rect(8, 119.6, 284, 30, f3)))
    k.over(small_caps("ZETA PHI BETA SORORITY, INC.", 84, 218, 132, 8.4, LIGHT, "roman", weight="400"))
    w = "#f4f6fa"
    k.add(circle(49.6, 54, 28, b), "".join(line(round(49.6 + 9 * math.cos(math.radians(a)), 1), round(52 - 9 * math.sin(math.radians(a)), 1), round(49.6 + 26 * math.cos(math.radians(a)), 1), round(53 - 25 * math.sin(math.radians(a)), 1), w, .9) for a in range(14, 170, 8)))
    sh = "M20 52 H27 L31 54 C38 44 61 44 68 54 L72 52 H79 L84 58 C78 66 82 74 82 84 C82 102 72 112 49.6 124.6 C27 112 17 102 17 84 C17 74 21 66 15 58 Z"
    k.add(path(sh, b, stroke=PALE, sw=3.4, join="round"), path(sh, b, stroke=b, sw=.8, join="round"), path("M22 55 H28 C36 48 63 48 71 55 H77.4 L80 58 C76 66 79.4 75 79.4 84 C79.4 100 70 110 49.6 121.4 C29 110 19.6 100 19.6 84 C19.6 75 23 66 19 58 Z M34 52 V112.6 M65.4 52 V112.6", "none", stroke=w, sw=1))
    k.add(blob("37,40! 42,38 46,40 48,42! 50,38 55,34 62,33! 58,38 55,42 52,44! 54,45 57,45.6 59,45.6! 54,48 48,47.6 45,45! 41,44 38,42.4 37,40!", w, stroke=b, sw=.6), "".join(star(x, y, z, w) for x, y, z in ((41.4, 60, 4.2), (58, 60, 4.2), (49.6, 68, 4.4), (27, 64.6, 4), (72.4, 64.6, 4))), arc_text("ἐργασία", 40, 0, 5.4, w, span=30, family=SERIF, weight="700", cx=49.6, cy=94.4), words("πάντα", 21.4, 32.6, 59, 3, w, "serif"), words("νίκα", 67.6, 77, 59, 3, w, "serif"))
    k.add("".join(blob(f"{x},69! {x + 2.6},73 {x + 1.8},76 {x + 1.4},78! {x - 1.4},78! {x - 1.8},76 {x - 2.6},73 {x},69!", w) + rect(x - 2, 78.6, 4, 1.4, w) + path(f"M{x - 1.6} 81 H{x + 1.6} L{x + 1} 101 H{x - 1} Z", w) + circle(x, 102.4, 1.5, w) for x in (27, 72.4)), words("ΖΦΒ", 36.6, 62.8, 90, 12.6, w, "sans"), path("M39 100 L49.6 103.6 L60.4 100 V108.6 L49.6 112.6 L39 108.6 Z", b, stroke=w, sw=1.1), words("19", 40.8, 48.2, 109, 5, w, "sans"), words("20", 51, 58.6, 109, 5, w, "sans"))


@campus("Carroll ISD", (96.8, 11.8, 202, 35), LIGHT, bands=((0, 42.6, "#009a5c"), (122, 150, "#17161b")), tag=("CARROLL DRAGONS", 92.4, 207, 134.8, 8.2, LIGHT, "sans", dict(weight="700")), n=7, cx=181.4)
def carroll(k):
    gr, dk, w, kk, y = "#1f8a4c", "#0f4a28", "#f6f7f9", "#17161b", "#f2d21e"
    k.add(g(path(SHAPE, "none", stroke=gr, sw=3.4), 12.4, 56, .575), circle(43.6, 84.6, 18.6, w, stroke=kk, sw=1.5))
    # a dragon's head, jaws open, breathing fire over the clouds
    k.add(path("M34 92 C28 93 24 91 22 88 L24 86.4 L19.6 83 L23 81 L19.4 76 L23.4 75.4 L21 69.6 L25.6 70.4 L25 64 L29 66.6 L30.6 60 L33.4 64 L38 60.6 L39 65.4 L45 64 L42 70 Z", kk, stroke=kk, sw=.8, join="round"),
          blob("29,92! 27,84 29,75 34,70! 37,67.4 41,67 43.4,68! 45,65.6 49,64 52.4,63.6! 50.4,66 50,68.6 50.4,70.6! 53.4,71.6 55,73.6 56,75.6! 59,75.4 62,76.6 63,79! 63.4,81.4 62,83.4 60,83.6! 55,82.6 51,83 47.4,84.4! 47,87 50,89.4 54.6,91! 54,93 50,94.6 46,94! 42,95 34,95 29,92!", gr, stroke=kk, sw=.9))
    k.add(blob("42.6,73! 45.4,72 48,73 49.4,75! 46.6,76.6 44,75.6 42.6,73!", w, stroke=kk, sw=.7), circle(46.8, 74.4, .8, "#c8202c"), blob("40.6,71! 44,69.6 48,71 51,73.4! 47,72.6 44,72 40.6,71!", kk), circle(60, 78, .8, kk), pen("56,76 54,78 55,80", kk, .7), blob("47.4,84.6! 52,83 57,83 60,83.8! 59,87 57,90 54.4,91.2! 50,89.6 47.4,87.4 47.4,84.6!", "#3a1216"),
          blob("48,87! 53,86 58,88 63.6,92.6! 58,91.8 54,91 51,89.6! 49.4,88.8 48.4,88 48,87!", "#e0342a", stroke=kk, sw=.5), "".join(blob(p, w, stroke=kk, sw=.35) for p in ("59.6,83.4! 58.8,86.8 57.8,83!", "56.6,82.8! 56,85.4 54.8,82.8!", "53.4,83! 52.8,85.4 51.6,83.2!", "50.4,83.6! 49.8,85.8 48.8,84.2!", "50.6,90! 51.4,87.8 52.6,90.8!", "53.4,91! 54.4,88.8 55.2,91.2!")), "".join(pen(p, dk, .9) for p in ("33,75 35,77 33,80", "36,72 38,74 36.4,77", "37,79 39,81 37,84", "40,78 41.6,80", "32,83 34,86 33,89", "38,87 41,89", "45.6,67.6 48,66")))
    k.add(poly([(52, 68.6), (61, 67.6), (56.6, 71), (62, 71), (51.6, 76), (55, 72), (51, 72)], y, stroke=kk, sw=.7), poly([(41.6, 79), (43.6, 79), (43.4, 86), (45.2, 86), (42.6, 98), (41.8, 89), (40.4, 89)], y, stroke=kk, sw=.7), blob("26.6,93! 30,91.6 33,92 34,94! 37,92.6 40,94 41,96! 44,94.6 48,95 49,97! 52,95 56,95 58.6,95! 55,101 50,103 43.6,103.2! 36,103 30,100 26.6,93!", w, stroke=kk, sw=.9), blob("20,88! 22,86 25,87 25.4,89.6! 27,91 26,94 23,93.6! 20.6,93 19,90.4 20,88!", gr, stroke=kk, sw=.8), blob("54,88! 56,86.4 59,87.6 58.6,90! 57,91.6 54.6,91 54,88!", w, stroke=kk, sw=.8))

