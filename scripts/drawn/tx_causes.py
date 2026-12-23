"""Texas state sponsored plates, first half of the roster's charities (Texas
Parks & Wildlife Bluebonnet to Mothers Against Drunk Driving). tx_service.py has the rest. Pictures shared
with other states come from emblems.py, motifs.py, badges.py, fauna.py and shapes.py."""

import math
import random

import badges
import fauna
import ky_special
import motifs
import ok_general
import shapes as sh
from insignia import arc_text, facet_star
from kit import SANS, circle, g, line, path, poly, rect, star, text
from tx import INK, RED, SHAPE, WHITE, band, blob, card, clip, flag_map, head, panel, pen, state, words

BLUE_HEAD = "#0a559c"


# ------------------------------------------------------------------ Parks & Wildlife, 4-H, cancer research, beaches

def bluebonnet(x=0, y=0, s=1):
    """A bluebonnet spike with its palmate leaves, about 90 wide and 100 tall."""
    n, b, lt, gr, lime, dg = "#0a3f7c", "#1d7ec2", "#4fb4e6", "#149a48", "#d5dc2a", "#0c6a34"
    o = blob("55,60! 62,78 57,98 62,124! 57,122 54,116! 50,96 49,78 40,60!", gr) + blob("41,60! 46,62 50,80 48,92! 42,76 40,66!", lime) + pen("57,108 58,114 60,121", lime, 1.6) + pen("52,86 53,98 55,108", lime, 1.4)
    for p in ("66,96! 60,82 62,68 71,62! 78,72 74,86 67,97!", "67,96! 72,80 82,70 93,64! 92,78 82,90 68,97!", "68,97! 78,93 92,96 100,105! 88,107 76,104 67,98!", "67,97! 76,102 82,112 83,120! 73,114 67,106 66,98!", "66,96! 54,96 46,106 47,118! 58,116 66,106 67,97!",
              "32,98! 26,86 18,79 11,77! 16,88 24,96 32,99!", "33,99! 24,92 14,89 9,89! 15,97 25,101 33,100!", "34,99! 28,100 22,104 20,110! 27,110 32,105 35,100!"):
        o += blob(p, gr, stroke=lime, sw=1.4, join="round")
    o += "".join(pen(p, dg, .7) for p in ("67,95 69,82 71,68", "68,95 78,82 90,68", "70,98 84,100 97,104", "68,99 74,108 80,116", "65,97 56,104 50,114", "31,96 23,87 14,79", "31,99 21,94 12,91"))
    petals = ((41, 32, 5, 8, -20), (47, 31, 5, 8, 12), (36, 38, 6, 8, -40), (52, 36, 6, 8, 34), (44, 40, 6, 9, 0), (31, 43, 7, 9, -30), (56, 45, 7, 9, 28), (28, 51, 7, 8, -60), (39, 50, 7, 8, -10), (48, 51, 7, 8, 14), (33, 59, 8, 8, -40),
              (43, 60, 7, 7, 0), (54, 62, 8, 8, 20), (62, 57, 7, 7, 60), (34, 68, 8, 9, -20), (50, 69, 8, 8, 10), (61, 67, 7, 7, 50), (42, 80, 9, 9, -10), (56, 80, 9, 9, 10), (64, 77, 6, 7, 30), (38, 91, 9, 9, -20), (58, 91, 8, 8, 20), (34, 101, 8, 8, -30), (45, 103, 9, 9, 0), (56, 100, 7, 8, 26))
    for i, (px, py, w, h, a) in enumerate(petals):
        o += g(blob(f"0,{-h * .8}! {w * .8},{-h * .3} {w * .7},{h * .5} 0,{h * .8} {-w * .7},{h * .5} {-w * .8},{-h * .3}", n) + blob(f"{-w * .1},{-h * .66}! {w * .52},{-h * .2} {w * .3},{h * .3}! {-w * .1},{h * .1} {-w * .2},{-h * .2}", b if i % 3 else lt)
               + (blob(f"{-w * .5},{-h * .1}! {-w * .2},{-h * .4} {-w * .1},{h * .2}! {-w * .4},{h * .3}", WHITE) if i in (4, 8, 11, 7, 15, 17, 22, 24) else ""), px, py, rotate=a)
    o += "".join(blob(p, lt) for p in ("42,26! 45,24 45,30!", "36,30! 38,27 39,33!", "48,30! 50,26 51,33!")) + blob("45,31! 48,29 49,34 46,36!", lime)
    return g(o, x, y, s)


@card("Texas Parks & Wildlife Bluebonnet", (92.5, 14, 208, 38.5), corner=(255, 14.5), tag=("TEXAS STATE PARKS", 73, 228, 137, 8.2, RED, "copper"))
def bluebonnet_plate(k):
    k.add(bluebonnet())


SPIKES = "#b99a6c"


@card("Texas Parks & Wildlife Horned Lizard", (97.5, 11.5, 204.5, 35.5), corner=(254.5, 15), tag=None)
def horned_lizard(k):
    rnd = random.Random(4)
    c, d, lt, dk = "#9c7444", "#6b4c2a", "#d2b482", "#3a2816"
    b = blob("0,118! 20,114 44,108 62,108 78,110 90,116! 86,124 80,132 74,143! 0,146!", "#8a4a24") + blob("40,106 60,102 78,108 88,114! 70,118 48,116!", "#a8683a", opacity=.7)
    for _ in range(90):
        x = rnd.uniform(8, 82)
        b += circle(round(x, 1), round(rnd.uniform(119, 141), 1), round(rnd.uniform(.5, 1.6), 1), rnd.choice(("#5e2f16", "#a55c30", "#c88a58", "#6e3a1c")))
    # far foreleg, body, near foreleg
    b += blob("46,98! 56,96 62,104 70,110 80,113 84,117! 74,120 64,118 54,112 46,106!", "#8f6c44", stroke=dk, sw=.5)
    b += blob("0,58! 12,55 24,54 36,58! 48,60 58,70! 66,80 64,92! 58,102 42,108 28,112! 12,112 0,108!", c, stroke=dk, sw=.6)
    b += blob("0,74! 16,78 30,88 40,100 36,108 22,112 0,108!", lt, opacity=.45) + blob("0,58! 14,56 26,57 34,64 28,70 12,68 0,70!", d, opacity=.55)
    b += blob("0,96! 10,94 20,98 27,106 30,114 38,124 48,133 56,139 60,146! 34,146! 24,132 14,120 0,116!", c, stroke=dk, sw=.6) + blob("4,99 14,99 22,106 27,118 36,130 46,140 38,142 26,130 16,116 6,110!", lt, opacity=.5)
    # rows of scales and side spines
    for _ in range(420):
        x, y = rnd.uniform(8, 60), rnd.uniform(58, 108)
        if y > 58 + max(0, x - 40) * .5 and y < 112 - max(0, x - 30) * .5:
            b += path(f"M{x:.1f} {y:.1f} l2.6 .6 l-1.9 1.5 Z", rnd.choice((dk, d, lt, "#e8d4a8")), .75)
    for i in range(80):
        t = i / 79
        x, y = 6 + 50 * t + rnd.uniform(-4, 4), 100 + 40 * t ** 1.15 + rnd.uniform(-5, 5)
        b += path(f"M{x:.1f} {y:.1f} l2.6 -.4 l-1.8 1.8 Z", rnd.choice(("#f0dfb8", d, dk)), .8)
    b += "".join(path(f"M{x} {y} l{a} {q} l-2.6 1.2 Z", "#e2cc9c", stroke=dk, sw=.3) for x, y, a, q in ((20, 88, 4, 3), (27, 92, 4, 3), (34, 96, 4, 3), (41, 98, 4, 3), (48, 98, 4, 3), (55, 95, 4, 2), (60, 90, 4, 1), (12, 84, 4, 3), (6, 62, 1, -4), (13, 57, 2, -4), (20, 55, 2, -4)))
    # throat and head
    b += blob("36,58! 44,64 50,74! 58,82 66,84 72,78! 76,72 78,66! 60,58 46,54!", "#c6a270", stroke=dk, sw=.6) + "".join(pen(p, d, .8) for p in ("44,62 52,72 62,80", "50,60 58,70 68,76", "56,62 64,70 72,72"))
    b += blob("33,52! 40,46 46,42! 49,36 56,35 61,36! 66,32 72,34 78,38 81,43! 84,47 88,50! 87,55 84,60! 80,65 72,67! 60,66 50,63 40,59!", c, stroke=dk, sw=.7)
    b += blob("60,36! 66,33 73,35 79,40 80,44! 74,42 66,41 58,42!", "#c9a878") + blob("48,57 60,60 74,60 86,55! 84,60 79,64 72,66 60,65 50,62!", "#dcc294", opacity=.8) + pen("56,59 66,61 78,58 87,52", dk, .9)
    b += "".join(blob(p, SPIKES, stroke=dk, sw=.5) for p in ("49,42! 40,40 27,34! 34,43 46,48!", "47,49! 40,49 32,53! 40,55 48,54!", "56,38! 52,36 49,33! 51,40 54,42!", "45,45! 38,44 31,41! 37,48 45,49!", "50,58! 44,58 38,61! 45,63 51,62!", "57,62! 53,64 50,68! 57,67 61,64!", "64,65! 62,68 61,72! 66,69 69,66!", "71,66! 71,69 71,72! 75,69 77,65!"))
    b += blob("57.6,45.6! 60,42 66,42 68.4,46! 66,49.6 60,49.6!", "#7a5630", stroke=dk, sw=.5) + circle(63, 45.8, 2.7, "#17110b") + circle(64, 44.8, .7, WHITE) + pen("56.6,44 60,40.6 66,40.4 69,43.6", dk, 1.2) + pen("57,48 61,51 67,50", dk, .8) + circle(82.6, 47, 1, dk)
    for _ in range(150):
        x, y = rnd.uniform(48, 83), rnd.uniform(38, 63)
        if abs(x - 62.6) > 6 or abs(y - 45.6) > 6:
            b += circle(round(x, 1), round(y, 1), round(rnd.uniform(.3, .7), 1), rnd.choice((dk, d, "#efdcb4")), opacity=.7)
    panel(k, 98, "none", b)
    k.over(words("KEEP TEXAS WILD", 76, 226, 138.6, 8.4, RED, "copper"))


@card("Texas Parks & Wildlife Monarch Butterfly", (97, 11.5, 204, 35), corner=(254, 15), tag=("KEEP TEXAS WILD", 80, 220, 136.4, 8.4, RED, "copper"))
def monarchs(k):
    for x, y, s, sy, r in ((50, 91, 1.4, 1.14, 14), (84, 56, .7, .5, -14), (54, 36, .46, .4, 10), (77, 26, .3, .24, 14)):
        k.add(g(ok_general.monarch_open("#c9601f", "#e39238"), x, y, s, sy=sy, rotate=r))


def clover_4h(gr="#0f9148", w="#dfeaf0"):
    """The four broad leaves and curved stem of the 4-H clover, 82 wide from (12, 22)."""
    leaf = "51,50! 48,34 40,23 30,22! 20,26 12,38 13,50! 16,60 26,61 42,60!"
    low = "42,62! 28,62 14,64 11,74! 11,88 20,99 33,100! 44,99 49,88 50,74!"
    o = path("M50 72 C49 86 50 98 53 106 L61.4 106 C56 98 54 86 55 74 Z", gr, stroke=w, sw=.8)
    for p in (leaf, low):
        o += blob(p, gr, stroke=w, sw=.8) + g(blob(p, gr, stroke=w, sw=.8), 104.6, 0, s=-1, sy=1)
    o += blob("41,53 52.3,48 63.6,53 66,61 62,72 52.3,75 42,72 38.6,61", gr)
    return o + "".join(g(path("M-6 -6 H-3 V-1.4 H3 V-6 H6 V6 H3 V1.6 H-3 V6 H-6 Z", w), x, y, .92, rotate=a) for x, y, a in ((33, 44, -45), (70, 43, 45), (30, 79, -135), (72, 79, 135)))


@card("4-H", (107, 14, 223, 38), BLUE_HEAD, corner=(252.5, 12.5), tag=("To Make the Best Better", 102.5, 223, 137, 8.8, "#0a4a8c", "narrow"), number="#034491")
def four_h(k):
    panel(k, 96.4, "#0a559c", rect(0, 76, 100, 74, "#c9202c"))
    k.add(clover_4h(), words("TEXAS 4-H", 9.6, 94.6, 124.4, 12, "#e6edf3", "black"))


def ribbon(c, dk="#17161a", s=1.0, zebra=False, hi=None):
    """An awareness ribbon, loop at the top: 46 wide and 74 tall round 0, 0 at its loop's crown."""
    back = "-9,4! -14,14 -10,24! 0,38 11,50 24,64! 17,76! 4,58 -8,42 -17,28! -20,16 -13,2 -4,-1!"
    front = "9,4! 14,14 10,24! 0,38 -11,50 -24,64! -17,76! -4,58 8,42 17,28! 20,16 13,2 4,-1!"
    loop = "-13,3! -8,-3 8,-3 13,3! 10,8 7,12! 4,9 -4,9 -7,12! -10,8!"
    o = blob(back, c, stroke=dk, sw=.7) + (blob("-8,6! -12,14 -8,24 2,38 14,54 20,60! 6,48 -8,32 -14,20!", hi, .8) if hi else "")
    o += blob(loop, c, stroke=dk, sw=.7) + blob(front, c, stroke=dk, sw=.7) + (blob("9,8! 13,16 8,26 -4,42 -18,62! -20,62 -6,42 7,24 10,14!", hi, .8) if hi else "")
    return g(o, s=s)


@card("A Fine Cause", (106, 13.5, 222, 38.5), INK, corner=None, tag=("SUPPORT CANCER RESEARCH & EDUCATION", 72, 228, 134.8, 7.6, "#1b1a1c", "thin"))
def fine_cause(k):
    m = "#cf0a86"
    panel(k, 98, m, rect(0, 140, 98, 4, "#e6a6cf"))
    k.add(g(arc_text("A \"FINE\" CAUSE", 92, 0, 12, INK, span=47, family=SANS, weight="700"), 53, 121.4), words("for", 48, 59, 39.4, 6.2, INK, "sans"), words("UNKNOWN CANCER", 12, 96, 51, 7.8, INK, "sans"))
    d = "M42 66 C44 53 60 50 64 66 C66 74 60 82 54 90 L76 113 L68 124 L53 98 L36 124 L28 113 L50 86 C44 80 40 74 42 66 Z M47 68 C48 74 50 78 53 81 C57 78 60 73 60 68 C58 60 49 60 47 68 Z"
    rnd = random.Random(8)
    st = "".join(pen(f"{x + rnd.uniform(-2, 2):.1f},{y - 6} {x + 2:.1f},{y} {x + 5 + rnd.uniform(-2, 2):.1f},{y + 7}", INK, round(rnd.uniform(1.4, 2.8), 1)) for y in range(52, 128, 6) for x in range(24, 82, 6))
    k.add(clip(k, d, rect(20, 48, 64, 80, "#f4f4f6") + st).replace("<g ", '<g clip-rule="evenodd" ', 1), path(d, "none", stroke="#5a2a4a", sw=.6))
    k.add(path("M47 68 C48 74 50 78 53 81 C57 78 60 73 60 68 C58 60 49 60 47 68 Z", m), state(255.5, 12.5, 29, m), words("FCCLA", 267.6, 281.6, 27.8, 3.6, INK, "slab"), path("M267 24.4 C274 20.6 281 20 282.6 21.6 C284 24 277 28.6 270 29.6 C265.6 30 265 28 268 25.4", "none", stroke=INK, sw=.35))
    k.add(head((106, 13.5, 222, 38.5), "none", stroke=m, sw=.9))


@card("Adopt a Beach", (82, 12, 217, 37.7), corner=None, tag=("ADOPT-A-BEACH", 97, 204, 138, 9, "#eef1f4", "narrow"))
def adopt_a_beach(k):
    sky = k.lin([(0, "#dbe2ea", 0), (.5, "#b8bcc2", .8), (1, "#8d9197")])
    sand = k.lin([(0, "#c4c6ca"), (.3, "#8c8e92"), (1, "#3c3d40")])
    b = rect(0, 40, 98, 28, sky) + rect(0, 67, 98, 16, "#6d7074") + rect(0, 82, 98, 44, sand)
    b += "".join(pen(f"{x},{y} {x + 12},{y - 1} {x + 26},{y + .4} {x + 40},{y - .4}", "#e6e8ea", w, opacity=.85) for x, y, w in ((8, 70, .8), (50, 72, 1), (6, 75, 1.2), (44, 78, 1.4), (10, 81, 1.8), (56, 83, 1.6), (20, 86, 1), (62, 88, .8), (8, 92, .7)))
    f = "#26272a"
    fig = blob("52,39! 56,37.6 59.6,39.6 60,44 58,48.4! 59,51 65,52 67,56! 67.6,62 66,72 64,80! 66,90 65,94! 47,95! 46,86 47,74! 46,64 47,55! 49,51 54,50.6! 52,48 51.6,42!", f) + blob("48,94! 54,94 54,104 51.6,110 53.6,116! 47,117 48.4,108!", f) + blob("58,94! 64,93 63,104 61.4,110 64.6,116! 58,117.4 58.6,108!", f)
    fig += blob("22,50! 28,46 40,50 54,60 70,72 80,84 82.6,92! 78,95 66,90 50,80 34,68 25,58!", "#55585c", stroke="#17181a", sw=1) + pen("26,51 44,60 64,75 80,91", "#9a9da2", .9) + blob("30,50 44,55 58,66 72,80! 58,72 42,62!", "#83878c", opacity=.7)
    fig += pen("80,94 81,106 76,122", "#2c2d30", .7) + blob("48,118! 64,118 66,125! 50,125!", "#4c4d50", opacity=.5)
    k.add(clip(k, "M8 30H98V126H8Z", b), fig, state(250, 12.5, 33, "#1b1a1c"))
    band(k, "#0c0c0e", 125.4)


@card("Aerospace Commission", (95.5, 13.7, 209.7, 39.7), BLUE_HEAD, corner=(257, 14.5), tag=("Aerospace Commission", 81.6, 221, 134, 8.6, "#bd1f2b", "serif"), number="#034491")
def aerospace(k):
    k.add(flag_map(k, 10.6, 34, 87.5, "#0a4a94"))


@card("Air Force Association", (106.5, 14.7, 222.5, 39.7), BLUE_HEAD, corner=(254.5, 15), tag=("AIR FORCE ASSOCIATION", 77, 224, 137.2, 9.6, "#0a559c", "narrow"), number="#034491")
def air_force_association(k):
    y, b = "#e6cd2c", "#0a559c"
    w = blob("13,35! 15,44 24,50 33,58! 36,56 40,64! 43,70 49,71! 48,77 42,80! 38,86 28,89 20,86! 13,76 7,62 9,48 10,42!", y, stroke=b, sw=.8)
    w += "".join(pen(p, b, .7) for p in ("12,44 22,54 33,66", "10,50 20,62 31,71", "10,57 18,68 30,76", "11,64 18,74 29,81", "15,72 22,80 31,84"))
    k.add(w, g(w, 105, 0, s=-1, sy=1), circle(52.5, 97, 20.6, y, stroke=b, sw=.7), circle(52.5, 97, 18, b), star(52.5, 97, 17.6, WHITE, .4), circle(52.5, 97, 5.6, "#d0302e"))
    k.add("".join(g(text(0, 0, c, 25, b, "900", SANS, stroke=y, sw=1.2), x, yy, 1, rotate=r) for c, x, yy, r in (("A", 40.4, 60.4, -14), ("F", 53.6, 62.6, 0), ("A", 66.4, 60.4, 14))))


@card("Alamo", (81.5, 12.5, 218.5, 37.7), corner=None, tag=("REMEMBER", 104, 205.4, 137.4, 8.8, "#a21e2c", "sans", dict(ls=1.6)), n=6, cx=184.4)
def alamo(k):
    n = "#0b3a5c"
    panel(k, 77, n, path("M7 71 L7 68 L12 68 L12 66 L18 66 L18 64.4 L23 64.4 C31 63.6 32 60 34 60 L34.6 58 L38.6 58 C40 53.6 48 53.6 49.6 58 L53.6 58 L54.2 60 C56 60 58 63.6 65 64.4 L66 65.4 L70 65.4 L70 71 L77 71 L77 103 L7 103 Z", "#dbe2ea"))
    k.add(words("The", 31.6, 54, 77.4, 9, n, "serif"), words("A", 8.6, 25, 93.4, 13.6, n, "serif"), words("LAMO", 25, 74, 93.4, 9.8, n, "serif"))
    k.add(g(sh.cannon("#141416"), 286, 11, -.54, sy=.54))


@card("American Quarter Horse Association", (105.5, 13.5, 223, 38.5), BLUE_HEAD, corner=(257, 12.5), tag=("AMERICA'S HORSE", 74.6, 227.6, 137, 9.8, "#b01f2b", "black"), number="#034491")
def quarter_horse(k):
    n = "#2c4a86"
    c, dk, md, lt, mane = "#a85a2a", "#4a2110", "#7e3c1a", "#dba070", "#c97a3e"
    b = blob("0,108! 6,96 18,87 30,81! 40,74 50,70 55,68! 56,64 58,62! 60,65 62.6,68! 65,66 67,63! 69,67 68,71! 74,76 79,84! 85,90 90,97 91.6,102! 91,107 88,109.6! 85,112 81,111! 78,109 75,108! 70,106 66,106! 60,106 55,104! 50,110 44,120 41,130! 38,138 37,146! 0,146!", c, stroke=dk, sw=.8)
    b += blob("0,120! 12,114 24,118 34,130 37,146! 0,146!", md, opacity=.7) + blob("55,104! 50,100 46,94 47,84! 53,88 60,100!", md, opacity=.75) + blob("20,96 34,88 46,86 44,98 34,112 24,122! 22,108!", "#c77a44", opacity=.6)
    b += blob("56,69! 46,72 34,80 20,88 8,98 0,110! 0,124! 6,112 16,104 28,96 38,90 48,82 57,74!", mane, stroke=md, sw=.5) + "".join(pen(p, md, .7, opacity=.8) for p in ("52,73 38,82 22,92", "48,78 32,88 14,102", "40,86 24,97 8,113", "54,72 44,76 30,84"))
    b += blob("62,74 70,74 76,82 84,92 88,99! 82,100 74,96 66,88!", lt, opacity=.55) + blob("60,92 68,98 76,101 80,107! 70,104 60,103!", md, opacity=.55)
    b += blob("63,84! 65.4,82 69,83 70.6,85.6! 67,86.6 64,86!", "#1a100a") + circle(67.4, 83.8, .6, WHITE) + pen("60,80.6 65,78.6 71,80.6", dk, .9) + blob("85,101! 88,99.4 90,102 88,105! 85.6,104.6!", "#2a120a") + pen("91,106 86,108 80,106.6", dk, .9) + pen("60,66 60,71", dk, .8) + pen("67,67 66,71", dk, .8)
    k.add(clip(k, "M8 0H120V142H18Q8 142 8 132Z", b))
    k.add(words("AMERICAN", 9.6, 87.6, 31.6, 9.6, n, "roman"), words("QUARTER", 9.6, 90, 46.4, 10.6, n, "roman"), words("H", 9.6, 28.4, 67.4, 16.6, n, "roman"), words("Q", 28, 47.4, 67.4, 16.6, "#b8202c", "roman"), words("RSE", 48, 88.6, 67.4, 16.6, n, "roman"))


@card("Animal Friendly", (107.5, 13.5, 224, 38.7), corner=(258.5, 13), tag=(("ANIMAL", 105, 153, 137.2, 10, "#c01f2b", "hand"), ("FRIENDLY", 169, 224, 137.2, 10, "#c01f2b", "hand")))
def animal_friendly(k):
    y = "#e0a51e"
    panel(k, 98, "#0a4f9e")
    o = blob("22,21 28,20.6 33,23 34,28 31,33 25,34 20,31 19.6,25", y, stroke=INK, sw=1)
    o += "".join(g(blob("9.4,-1.8! 15,-3 16.6,0 15,2.4 9.4,1.8!", y, stroke=INK, sw=.9), 26.8, 27.6, rotate=a) for a in (4, 50, 96, 142, 184, 218, 262, 306))
    dog = "46,44! 52,42 60,43 65,44! 72,43 76,50 77,58 76,64! 72,65 68,60 66,55! 65,60 64,66! 68,74 73,82 77,92 78,102 80,112! 86,110 92,103 97,97! 95,107 90,116 83,122! 84,127 80,129! 72,130 62,131 48,131! 40,130 32,128! 34,108 36,90 39,76! 42,69 45,64! 44,60 44,56! 42,62 37,65 34,61! 35,52 39,45!"
    o += blob(dog, WHITE, stroke=INK, sw=1.4) + "".join(pen(p, INK, 1.2) for p in ("47,46 50,52 46,58", "65,46 64,52 67,57", "44,66 48,63 52,64", "61,64 65,63 68,66", "49,113 49,122 46,129", "55,130 56,121 60,124", "67,112 66,122 68,130", "72,130 73,122 77,122"))
    o += blob("46.6,51! 48.4,49 49.4,53 48,55!", INK) + blob("54,51! 56,49 57,53 55,55!", INK) + blob("49,66 53,63.6 57,66 55.6,69.6 50.6,69.6", INK) + pen("53,70 53,73", INK, 1.1) + pen("47,72 50,75.6 53,73 56,75.6 59,72", INK, 1.1) + blob("50.6,75.6! 55.6,75.6! 55,80 51,80!", WHITE, stroke=INK, sw=1)
    cat = "9,76! 15,79 19,81! 24,80 28,80! 33,77 37,77! 36,84 36,92! 33,98 31,102! 37,108 42,116 44,124! 44,130 38,131! 28,132 18,131! 12,129 13,122! 16,114 20,107 18,102! 13,97 10,90!"
    o += blob(cat, WHITE, stroke=INK, sw=1.4) + "".join(line(x, 91, x + .4, 94.4, INK, 1.4) for x in (21, 25.4)) + blob("20.8,96.6! 25.6,96.6! 23.2,99.4!", INK) + pen("23.2,99 21,102 18.6,101", INK, 1) + pen("23.2,99 25,102.4 28,101", INK, 1)
    o += "".join(line(*q, INK, .9) for q in ((12, 95, 18.6, 97), (11.6, 99.4, 18.4, 99), (28.4, 97, 35, 95.4), (28.4, 99, 35, 99.4))) + "".join(pen(p, INK, 1.2) for p in ("20,131 21,125 26,125 27,130", "31,131 32,125 37,125 38,130"))
    k.add(o)
    k.over(g(motifs.paw_print("#c01f2b"), 154.6, 126.4, 1.1))


@card("Autism Awareness", (84.5, 12, 214, 37.7), corner=None, tag=("HopeForThree.org", 82, 217, 138, 10.4, "#7a2a86", "sans"))
def autism(k):
    p, m, y = "#7a2a86", "#c23a8c", "#e6c04a"
    o = blob("52,62! 56,50 66,47 76,52 80,60! 88,58 97,61 101,70 100,84 90,96 76,102! 88,92 95,82 95,73 91,66 82,66! 78,56 68,51 58,56!", m)
    o += blob("52,62! 57,52 66,49.4 75,54 79,61.6! 87,60 95,63 99,72 98,84 88,95 74,101! 84,92 93,82 92.6,73 88,68 79,70! 76,58 66,54 57,60!", y)
    o += blob("52,63! 58,54 66,51 74,56 78,64! 86,62 94,65 97,74 95,86 84,97 68,104! 60,105 54,107! 66,100 78,93 86,85 88,78 82,71 76,74 72,79! 72,70 66,62 56,68!", p) + "".join(pen(q, y if i % 2 else p, 1.1) for i, q in enumerate(("56,96 68,97 82,92", "54,100 68,100 84,94", "56,104 70,102 84,96", "52,107 66,105 80,100")))
    k.add(o, words("Autism", 18.6, 66, 77.4, 10, p, "sans"), words("Awareness", 9.6, 81.6, 88.6, 10, p, "sans"))


@card("Be A Blood Donor", (91.7, 12.5, 208.3, 38.7), BLUE_HEAD, corner=(256.5, 13), tag=("BE A BLOOD DONOR", 69, 230, 137.4, 11.4, RED, "narrow"), number="#034491")
def blood_donor(k):
    gr, dk = "#a7a3a2", "#5d5856"
    d = "M44 25 C54 36 72 52 73 70 C73 84 62 92 47 92 C31 92 21 84 21 70 C21 54 34 42 44 25 Z"
    boots = blob("27.4,96! 33,99 39.6,96! 40,106 39.4,113! 40.4,117 39,120.4! 35.6,120.6! 34.6,118.4! 30,119 25,121 18.6,120.4! 18,118 22,115 27,113 28.6,109! 28.6,102 27.4,96!", gr, stroke=dk, sw=.8) + pen("28.6,112 33,110.4 39,112", dk, .6) + pen("31,100 33,106 36,100", dk, .6) + pen("19,119.4 26,118 34.4,117.6", dk, .7)
    k.add(line(36, 88, 35, 97, dk, 2.4), line(54, 88, 57, 97, dk, 2.4), boots, g(boots, 91.4, 0, s=-1, sy=1))
    k.add(clip(k, d, rect(18, 20, 60, 76, "#eef2f6") + path("M44 20 L57 40 C44 52 34 60 31 72 C28 80 28 88 30 96 L12 96 L12 40 Z", "#0a559c") + path("M31 66 C38 78 56 80 78 74 L78 96 L28 96 C27 84 28 74 31 66 Z", "#cf2030") + star(33.6, 54.6, 9.4, "#f4f7fa", .42, rot=-104)), path(d, "none", stroke=dk, sw=.9))
    k.add(blob("40.6,56! 43,55 44,58.6 42.4,62 40,61 39.6,58!", "#6a6462"), blob("49,56! 51.4,55 52.4,58.6 50.8,62 48.4,61 48,58!", "#6a6462"), pen("31,73 36,79 45,78 53,72 58,66", dk, 1.4), pen("55.4,64 58,65.4 59.6,68", dk, 1.1))
    k.add(blob("7,38! 7,30 11,26 13,24! 13,18 17,13.6 23,14! 27,13 31,14.6 33,20! 38,20.6 43,20.6! 41,28 32,33 22,37 14,43! 10,43 7,41!", gr, stroke=dk, sw=.8) + pen("13,24 15,31 24,29 33,20", dk, .9) + pen("12.6,27 16,33 26,31 35,23", "#7d7876", 1.4) + pen("19,16 22,20 28,17", dk, .6) + pen("9,39 14,38 26,33 40,22", "#c6c2c0", .8))
    k.add(blob("12,44! 18,41 21,44 23,48 21,54 17,58 12,57 8,52 8,47!", "#c6c2c0", stroke=dk, sw=.8) + pen("12,46 16,47 14,51", dk, .7) + pen("16,45 20,48 18,52", dk, .7) + pen("17,57 20,62", dk, 2))
    k.add(line(73, 68, 78, 68, dk, 2.4) + blob("77,63! 82,62 84,60! 82,55 84,53.6 88,58 90,61! 95,59 98,61 96,64! 99.6,66 98,69 95,69! 96,72 92,74 86,74 80,74 77,72!", "#c6c2c0", stroke=dk, sw=.8) + pen("89,65 94,65", dk, .7) + pen("88,69 93,69.6", dk, .7))


@card("Big Bend National Park", (112, 13, 230, 38.7), BLUE_HEAD, corner=(257, 13), tag=("Big Bend National Park", 118, 223, 136, 7.4, "#0a4a8c", "serif"), number="#034491")
def big_bend(k):
    rnd = random.Random(11)
    y, bk = "#c8922a", "#120e0a"
    b = blob("0,98! 10,98 22,98 30,94! 36,88 44,84 48,79! 54,80 58,79! 62,75 68,77 72,80! 76,82 79,90 82,98! 90,99 95,95! 96,88 100,84 106,82! 110,90 110,96! 110,146! 0,146!", bk)
    b += blob("44,92! 46,82 52,82 54,92! 50,95!", y) + blob("58,90! 59,79 66,78 70,81 73,90 76,98! 66,92!", y) + "".join(pen(p, bk, 1) for p in ("48,83 47,91", "51,83 51,92", "61,81 61,90", "65,80 66,92", "69,82 71,94")) + blob("98,98! 99,88 105,85 107,96! 106,106!", y) + pen("102,88 102,99", bk, 1)
    for _ in range(210):
        x = rnd.uniform(6, 108)
        yy = rnd.uniform(100, 141)
        w = rnd.uniform(1, 5)
        if 20 < x < 78 and 100 < yy < 126 or rnd.random() < .35:
            b += blob(f"{x:.1f},{yy:.1f}! {x + w:.1f},{yy - w * .4:.1f} {x + w * 1.5:.1f},{yy + .4:.1f}! {x + w * .6:.1f},{yy + .9:.1f}", y, opacity=rnd.choice((.95, .8)))
    b += blob("34,118! 44,110 60,104 70,102! 66,110 56,118 44,124!", y, opacity=.75) + blob("80,122! 92,116 108,110! 108,124 96,128!", y, opacity=.7)
    t = pen("28,104 27.4,70 26.6,40 25,12", bk, 2)
    for x0, y0, x1, y1, w in ((27, 92, 14, 78, 9), (27, 92, 36, 78, 6), (27, 76, 14, 70, 8), (27, 74, 40, 65, 9), (27, 66, 12, 58, 9), (27, 60, 36, 54, 8), (27, 56, 12, 48, 10), (27, 52, 44, 44, 11), (26, 48, 10, 41, 10), (26, 44, 36, 36, 6), (26, 38, 14, 31, 8), (26, 38, 34, 32, 7), (25.6, 30, 40, 22, 7), (25.4, 24, 16, 18, 5), (25.2, 22, 32, 17, 5)):
        t += pen(f"{x0},{y0} {(x0 + x1) / 2},{y0 - 1} {x1},{y1}", bk, .9) + blob(f"{x1 - w * .8},{y1} {x1 - w * .3},{y1 - w * .28} {x1 + w * .3},{y1 - w * .22} {x1 + w * .8},{y1 - .4} {x1 + w * .4},{y1 + w * .2} {x1 - w * .4},{y1 + w * .22}", bk)
    t += blob("22,12 24,8 27,9 28,13 25,16", bk)
    panel(k, 108, k.lin([(0, "#4ba0d2"), (.5, "#a4cfe8"), (.75, "#dbe2ea")]), b + t)


@card("Big Brothers Big Sisters", (80.5, 14, 219.3, 40), corner=None, tag=("BIG BROTHERS BIG SISTERS", 73, 226.6, 137.6, 9.2, "#58a862", "narrow"))
def big_brothers(k):
    gr = "#58a862"
    k.add(g(words("BIGGER IN", 0, 56, 0, 13.4, INK, "impact"), 28.4, 90.6, rotate=-90), words("TEXAS", 14, 73.4, 116.4, 23, gr, "impact"))
    b = blob("44,64! 52,66 60,64! 60,72 62,78! 61,85 62,89! 56,90 54,87! 46,89 36,90 32,87! 31,83 34,80 40,78! 44,74 45,70!", WHITE, stroke=INK, sw=1.2) + blob("54,54! 62,56 70,53! 69,64 71,74! 71,84 70,88! 63,89 62,85! 54,87 46,87 42,84! 44,80 50,77 54,73! 56,64 54,60!", WHITE, stroke=INK, sw=1.2)
    b += "".join(pen(p, INK, .9) for p in ("47,68 50,74 46,78", "53,67 54,74 50,79", "57,58 60,66 57,73", "63,57 64,66 62,74", "67,56 66,66 67,74", "34,82 40,82 46,80", "44,82 52,81 58,78", "58,78 64,79 71,77", "55,80 60,82 62,84"))
    b += line(70, 78, 75, 73, INK, 1.4) + star(76, 72, 3.4, INK, .4, points=8)
    b += blob("41,46! 40,38 46,33 54,32 62,31 67,37 69,43! 74,43 80,46 83,49! 82,56 72,58 62,56 52,62 44,66 34,64! 31,60 32,52 36,47!", WHITE, stroke=INK, sw=1.2) + pen("41,46 46,53 58,51 69,43", INK, 1.1) + pen("33,58 42,60 54,54 68,50 80,48", INK, .8) + pen("40,48 46,56 60,53 71,45", INK, 1)
    bb = pen("0,0 0,8 4,10 7,7 4,4 2,4", INK, 1.1) + pen("2,0 2,2 6,2", gr, 1.1) + pen("6,2 9,6 8,11 3,12", gr, 1)
    k.add(b, g(bb, 50.6, 37, .72, rotate=-6))
    # the lower-case b mark of concentric strokes
    for d in (0, 2.8, 5.6):
        k.add(path(f"M{259.6 + d} 14.8 V{41 - d} H269.6 A{8.6 - d} {8 - d * .97:.2f} 0 0 0 269.6 {25.2 + d} H267.6", "none", stroke=INK, sw=1.3))
        k.add(path(f"M267.6 {15.4 + d} H269.4 C{275 - d * .5} {15.4 + d} {278.6 - d} {19.4 + d * .6} {277.6 - d} {26 - d * .5}", "none", stroke=gr, sw=1.2))


@card("Boy Scouts", (105.5, 13, 223, 38.7), "#0a4a94", corner=(255.5, 13), tag=("SCOUTING TEACHES VALUES", 103, 226, 137.4, 8.6, "#c8202c", "thin"), number="#034491")
def boy_scouts(k):
    b, r = "#0b6fb6", "#c0242e"
    glow = k.rad([(0, "#ffffff"), (.7, "#e6eef6"), (.88, "#9cc4e2"), (1, b, 0)], .5, .5, .5)
    panel(k, 96, b, circle(52.4, 70, 50, glow))
    f = "52,26! 48,34 42,46 42,56! 36,52 24,52 17,60! 15,70 16,76 22,80 28,82! 28,76 34,72! 38,82 42,82! 34,84 31,90! 34,96 40,96! 46,96 48,102 52,110!"
    f = "52,26! 46,36 41,46 41,57! 34,52 23,53 18,59! 15,66 16,76 20,80! 24,82 28,82! 29,77 34,75! 40,80 41,88! 38,92 34,88! 31,84 32,92 37,96! 44,99 47,99! 48,104 50,108 52,111!"
    k.add(blob(f, WHITE), g(blob(f, WHITE), 104, 0, s=-1, sy=1), pen(f, r, 2), g(pen(f, r, 2), 104, 0, s=-1, sy=1), path("M52 36 L53.6 54 L50.4 54 Z", r), star(24, 71, 3.2, r), star(80, 71, 3.2, r))
    w = blob("49,70! 40,74 34,76! 36,72! 28,72! 31,68! 23,67! 27,63! 19,59! 32,58 42,59 50,64!", b)
    k.add(w, g(w, 104, 0, s=-1, sy=1), blob("48,72! 48,62 49,58! 53,55 57,58! 60,60! 55.6,61 56,66 57,72!", b), blob("46,88! 40,92 38,95! 46,95 50,92!", b), blob("58,88! 64,92 66,95! 58,95 54,92!", b))
    k.add(path("M44 70 H60 V82 C59 87 55 89.6 52 91 C49 89.6 45 87 44 82 Z", WHITE, stroke=b, sw=1.2), path("M44 70 H60 V76.4 H44 Z", b), "".join(line(x, 77, x, 87, r, 1.1) for x in (46.6, 49.4, 52, 54.6, 57.4)), "".join(circle(x, yy, .5, WHITE) for yy in (72, 74.4) for x in (46.4, 49.2, 52, 54.8, 57.6)))
    k.add(words("BOY SCOUTS OF AMERICA", 12, 86, 128, 5.4, "#eef4fa", "thin"))


@card("Buffalo Soldiers", (80.5, 13, 212.7, 39.5), corner=None, tag=("buffalosoldiermuseum.com", 72, 227, 138.4, 9.6, "#4fb0c4", "narrow", dict(stroke="#8c8a3c", sw=.4)))
def buffalo_soldiers(k):
    t, gd, bk = "#3f9cc8", "#d9c02c", "#17161a"
    band(k, bk, 125)
    k.add(rect(7.6, 123.4, 284.8, 1.8, "#c8b02a"))
    # rifle and sabre
    k.add(line(83.6, 39, 40, 97, "#2a2c30", 2.6), line(83, 38.4, 60, 69, "#8d9298", .8), blob("42,92! 34,100 27,108 22,116! 14,115 14,111! 22,101 30,94 38,88!", "#6a3a20", stroke=bk, sw=.7), line(60, 66, 66, 70, bk, 1.2))
    k.add(line(12, 48, 80, 111, "#3a3d42", 3.2), line(12, 48, 80, 111, "#d3d7dc", 1.6), blob("77,107! 83,111 82,114 78,113!", "#c2c6cb", stroke=bk, sw=.7), pen("9,46 8,54 14,62 24,62 27,56", "#3a3d42", 2.4), pen("9,46 8,54 14,62 24,62 27,56", "#d3d7dc", 1.1))
    # museum roundel
    k.add(circle(47, 38, 17, t, stroke="#a8322c", sw=.9), circle(47, 38, 11.4, gd, stroke="#a8322c", sw=.8), g(arc_text("BUFFALO SOLDIERS NATIONAL", 12.6, 0, 3.4, "#f4f0d8", span=214, family=SANS, weight="800"), 47, 38))
    k.add(g(ok_general.bison("#d9c02c", "#c4aa1e", "#2f7ea6", "#e6d24a", "#f4f0d8", "#2f7ea6"), 37.4, 30, .2))
    k.add(blob("25,43! 36,48 47,49 58,48 69,43! 68,49 70,53! 58,57 47,58 36,57 24,53! 27,49!", t, stroke="#a8322c", sw=.8), words("HOUSTON", 29, 43, 54.6, 3, gd, "sans"), star(47, 53, 3, gd), words("TEXAS", 51, 64.6, 54.6, 3, gd, "sans"))
    # lettering and ribbon
    k.add(blob("18,96! 34,102 52,98 62,90 74,88! 72,95 62,98! 66,102 62,106 56,102! 44,108 30,108 20,104!", "#4aa6cc", stroke="#2a6a8a", sw=.7), g(words("EST. 1866", -10, 10, 0, 3.6, "#f0e6a0", "serif"), 43, 104, rotate=-8))
    for body, x0, x1, y in (("Buffalo", 20, 82, 82), ("Soldiers", 15, 82, 97.6)):
        for c, sw in ((bk, 3), (gd, 1.8), (t, None)):
            k.add(g(words(body, 0, x1 - x0, 0, 15, c, "serif", style="italic", stroke=c if sw else None, sw=sw), x0, y, rotate=-9))


# ------------------------------------------------------------------ Burn Pits 360 to the F-35

def casa_child(c=WHITE, r="#c9202c"):
    """A child with arms raised under a heart ribbon, 46 wide and 54 tall from (0, 0)."""
    o = blob("7,22! 2,16 -1,8 2,4 8,1 16,3 22,9! 28,2 36,-1 42,1 46,6 44,16 41,24! 42,14 41,7 36,6 28,9 22,15! 15,9 8,8 5,12 5,17!", r)
    o += circle(22.6, 22, 4.6, c) + blob("7,24! 11,24 16,31 22,33 29,31 36,22 44,18! 40,25 32,33 28,38! 30,44 36,51 37,53! 33,53.6 28,48 23,42! 19,46 15,51 12,48! 14,42 18,38 18,35! 13,33 9,29!", c)
    return o


@card("Burn Pits 360 Veterans Organization", (81, 13.8, 219.3, 39.7), corner=(253.7, 14.4), tag=("BURN PITS 360 VETERANS ORGANIZATION", 71, 227.6, 136.6, 5, "#b0202c", "black"))
def burn_pits(k):
    n = "#1f2050"
    k.add(circle(58.4, 81, 38.4, n), circle(58.4, 81, 28, WHITE))
    f = rect(28, 50, 62, 62, "#eef1f5") + "".join(blob(f"58,{y}! 68,{y + 3} 78,{y + 2} 90,{y - 2}! 90,{y + 2} 78,{y + 6} 68,{y + 7} 58,{y + 4}!", "#c9252f") for y in (53, 62, 71, 80, 89))
    f += "".join(blob(f"26,{y + 4}! 36,{y} 48,{y + 1} 60,{y + 4}! 60,{y + 9} 48,{y + 6} 36,{y + 5} 26,{y + 9}!", "#c9252f") for y in (84, 96, 105)) + blob("26,50! 56,50! 56,84! 44,78 34,80 26,84!", n) + "".join(star(x, y, 2.4, WHITE) for x, y in ((42, 60), (51, 56), (37, 67), (47, 65), (34, 75), (44, 73), (50, 72), (40, 79)))
    k.add(clip(k, "M31.8 81 A26.6 26.6 0 1 0 85 81 A26.6 26.6 0 1 0 31.8 81 Z", f))
    k.add(blob("55,56! 56,54 61,54 62,57 62,60! 60.6,62 61,63! 66,65 68,70 68,76 69,82! 68.6,84 66,84! 65.6,78 64.6,74! 64.6,84 63.6,92 63.6,100 64,105! 58.6,106.6 58.6,102! 59,92 58.6,86! 57,94 56,100 55.6,105! 50.6,105.6 51,100! 52,90 51.6,82 51.6,76! 50,80 50.4,84! 48,85 47,82 48,74 49.6,67 55.6,63.4! 56.4,62 55.4,60!", INK, stroke=WHITE, sw=.5), line(49.6, 78, 52, 97, INK, 1.6))
    k.add(g(arc_text("BURNPITS360", 30.4, 0, 8, WHITE, span=124, family="Rockwell,Georgia,serif", weight="700") + arc_text("VETERANS ORGANIZATION", 30, 180, 6, WHITE, span=150, family=SANS, weight="400", inside=True), 58.4, 81), star(25.8, 75.6, 3, WHITE), star(91, 75.6, 3, WHITE))


@card("CASA - Court Appointed Special Advocate", (92, 13, 228, 38.6), "#0d3d72", corner=(255.7, 12.5), tag=(("www.", 90, 113, 134, 8, "#0d3d72", "light"), ("Become", 113.6, 156, 134, 8, "#0d3d72", "sans"), ("a", 157, 162.6, 134, 8, "#c0202c", "light"), ("CASA", 163, 198, 134, 8, "#c0202c", "sans"), (".org", 198.6, 228, 134, 8, "#0d3d72", "light")))
def casa(k):
    n = "#0d3d72"
    panel(k, 87, n)
    k.add(g(arc_text("BIG VOICES", 92, 0, 11.4, "#e9eef3", span=41, family="'Times New Roman',serif", weight="400"), 47, 129.4), g(casa_child("#e9eef3"), 20, 39.4, .94), words("FOR", 25, 41, 94.6, 6, "#e9eef3", "slab"), words("LITTLE", 20, 68, 106.6, 9.8, "#e9eef3", "slab"), words("TEXANS", 8.6, 85.6, 124, 14.6, "#e9eef3", "slab"))
    k.add(g(casa_child("#1a5a9c"), 275.6, 115.6, .21), words("TEXAS", 270, 281, 130.6, 2.8, n, "light"), words("CASA", 281.4, 292, 130.6, 2.8, n, "sans"), words("FOR CHILDREN", 274.6, 289, 134.4, 1.4, "#c0202c", "sans"))


@card("Central Catholic High School", (81, 14, 219.7, 39.7), corner=(253.6, 14.8), tag=("WITH LOYAL HEARTS", 82, 219, 137.6, 7.6, "#0d1f3c", "sans", dict(ls=1)), n=6, cx=184.4)
def central_catholic(k):
    n = "#0d1f3c"
    c = "M27 49.6 H52.6 V47 H61 V64.4 H52.6 V58.6 H28 V87.4 H33 V77 L40.6 68.6 H69 V65.6 H77.4 V82.6 H69 V77.4 H44.4 V87.4 H52.6 V79 H61 V92.6 L56.4 97.6 H44.4 V106 H68.6 V97.6 H77.4 V111 L71 116 H39.6 L33 109.6 V97.4 H27 L16.4 91.4 V57.6 Z"
    k.add(path(c, n))


def yellow_ribbon(k):
    gd = k.lin([(0, "#b89a14"), (.25, "#f2e24a"), (.6, "#d9c01e"), (1, "#b59612")], 0, 0, 1, 1)
    lt = k.lin([(0, "#f6ec6c"), (.5, "#d6bb1c"), (1, "#f0de44")], 0, 0, 0, 1)
    e = "#a38410"
    return blob("34,40! 29,48 28.6,56 33,66! 44,82 58,98 77,111! 67,123! 50,102 34,80 30,70! 26,54 29,38 34,30!", gd, stroke=e, sw=.7) + blob("32,34! 36,28 46,27 57,29 60,34! 60,40 56,47! 50,45.4 42,45.4 36.6,47! 33,41!", lt, stroke=e, sw=.7) + \
        blob("58,31! 63,42 65,54 60,68! 48,84 36,104 24,123! 14,109! 28,94 42,76 52,60! 57,50 59,40!", gd, stroke=e, sw=.7)


@card("Childhood Cancer Awareness", (92, 14, 209, 36), corner=None, tag=("Childhood Cancer Awareness", 73, 227, 137, 11, "#e6d232", "narrow", dict(stroke="#8a7410", sw=1.1)))
def childhood_cancer(k):
    b = "".join(g(ribbon("#ece48c", "#ddd26c"), x, y, s, rotate=r) for x, y, s, r in ((52, 10, .34, 4), (28, 28, .34, 0), (78, 30, .34, 14), (14, 72, .3, -20), (27, 82, .3, 0), (78, 80, .34, 10), (52, 112, .34, 4), (10, 116, .3, -30), (10, 22, .3, -30)))
    k.add(clip(k, "M8 8H110V141H8Z", b), yellow_ribbon(k))
    p, bk = "#a23a9a", "#17161a"
    k.add(blob("260,22! 260,18 263,16.4 267,16.2 272,16.6 276,22!", p), blob("266,17! 270,16.8 272,19 271,22! 268,22!", WHITE), blob("245,21! 256,23.4 268,23 279,23.4 291,21! 289.6,25 291,29! 279,27.4 268,27.4 256,27.4 245,29! 246.4,25!", p, stroke=bk, sw=.8), words("SNOWDROP", 248, 288, 27, 3.4, WHITE, "sans", ls=.6))
    k.add(g(arc_text("HOPE-COURAGE-LOVE", 9.6, 0, 1.8, bk, span=150, family=SANS), 268, 25), words("snowdrop", 248, 264, 33, 2.8, p, "light"), words("foundation.org", 264.4, 288, 33, 2.8, bk, "light"))


@card("Citrus Industry", (106, 13.5, 223, 38.5), "#1a2452", corner=(256.5, 12.5), tag=("STATE FRUIT OF TEXAS", 108, 219, 138, 8.6, "#1a2452", "narrow"), number="#034491")
def citrus(k):
    rnd = random.Random(5)
    panel(k, 96.4, "#141d42")
    cx, cy, rx, ry = 50, 62.4, 41.4, 42
    o = path(f"M{cx - rx} {cy} A{rx} {ry} 0 1 0 {cx + rx} {cy} A{rx} {ry} 0 1 0 {cx - rx} {cy} Z", "#e6b43c") + blob("12,54! 14,40 28,26 48,22 70,26 86,42 90,58 86,78 72,92 50,98 28,92 14,76!", "#f6e2b4")
    n, c0 = 12, (50, 59.6)
    for i in range(n):
        a0, a1 = 2 * math.pi * (i + .06) / n, 2 * math.pi * (i + .94) / n
        P = lambda a, q: f"{c0[0] + 37.6 * q * math.cos(a):.1f} {c0[1] + 34.6 * q * math.sin(a):.1f}"
        o += path(f"M{P(a0 + .04, .24)} L{P(a0, .9)} Q{P(a0, 1)} {P(a0 + .08, 1)} Q{P((a0 + a1) / 2, 1.05)} {P(a1 - .08, 1)} Q{P(a1, 1)} {P(a1, .9)} L{P(a1 - .04, .24)} Z", "#c22a44", stroke="#f3b9b6", sw=.9, join="round")
        for _ in range(9):
            a, q = rnd.uniform(a0 + .05, a1 - .05), rnd.uniform(.42, .95)
            x, y = c0[0] + 37 * q * math.cos(a), c0[1] + 34 * q * math.sin(a)
            o += line(round(x, 1), round(y, 1), round(x + 2.4 * math.cos(a), 1), round(y + 2.4 * math.sin(a), 1), "#f0a4aa" if rnd.random() < .5 else "#8f1a30", .6)
    k.add(o, g(state(0, 0, 100, "#f4f4f2"), 41, 51, .19, sy=.185), rect(8, 112, 85, 13.4, "#dfe5ec"), words("Red Grapefruit", 16.6, 83, 122.4, 8.2, "#b8202e", "impact"))


@card("Coastal Conservation Association", (82, 14.7, 218, 40), corner=None, tag=("JOINCCA.ORG", 82, 219, 137, 9.2, "#1b1a1c", "roman", dict(ls=1)))
def coastal(k):
    c = "#c3242f"
    k.add(g(fauna.red_drum_logo(c), 8.6, 29.6, 1.02, sy=1.03), words("CCA", 14, 78, 125.4, 17.6, c, "roman"))
    k.add(g(path(SHAPE, "none", stroke=c, sw=2), 252.6, 14.6, .29), g(fauna.red_drum_logo(c), 266, 21, .27, sy=.27), words("CCA", 256.6, 265.6, 31, 3.4, c, "roman"))


@card("College for all Texans", (107, 12, 224, 38), corner=(257.5, 11.5), tag=("College for all Texans", 69, 228, 134.4, 8, "#e6edf4", "georgia"))
def college_for_all(k):
    b = "#0a5aa8"
    panel(k, 99.4, "#cc1f2a")
    band(k, b, 120)
    k.add(star(53.6, 76, 39, "#e3e9f0", .39), path("M23.6 40.6 L53 25 L84.6 40.6 L53 54 Z", b), blob("31,17! 34,17 34.6,17! 36,28 44,37 53,39! 53.6,40.4 52,40.6! 42,39 32,30 30.6,17!", "#e6dc1e"), circle(53, 39.2, 1.3, "#e6dc1e"))


@card("Conserve Water", (105.5, 13, 227, 38.6), BLUE_HEAD, corner=(254, 12.5), tag=("SAVE WATER, TEXAS!", 103, 227, 141, 16.4, "#c0202e", "thin"))
def conserve_water(k):
    rnd = random.Random(3)
    b = rect(0, 0, 110, 76, k.lin([(0, "#5b9bcf"), (1, "#bcd8ec")])) + "".join(pen(p, WHITE, w, opacity=.45) for p, w in (("8,34 22,28 34,24", 3), ("8,50 24,46 30,40", 2), ("72,34 88,26 104,22", 4), ("70,22 84,18 100,12", 3), ("80,50 94,46 106,44", 2)))
    b += rect(0, 72, 110, 74, k.lin([(0, "#8d86a2"), (.4, "#a08a8c"), (1, "#7e6a62")]))
    for y in range(78, 144, 6):
        x = 4 + rnd.uniform(0, 5)
        while x < 104:
            w = rnd.uniform(6, 11) * (.6 + (y - 70) / 90)
            b += pen(f"{x:.1f},{y + rnd.uniform(-1.5, 1.5):.1f} {x + w * .5:.1f},{y + rnd.uniform(-2, 2):.1f} {x + w:.1f},{y + rnd.uniform(-1.5, 1.5):.1f} {x + w * .9:.1f},{y + 5:.1f}", "#5a484e", .6, opacity=.8)
            x += w
    b += blob("8,122! 30,118 52,122 60,134! 30,138 8,136!", "#4a3c44", opacity=.35)
    panel(k, 103, "none", b)
    d = k.lin([(0, "#3f97d4"), (.4, "#8fcbee"), (.6, "#3f94d2"), (1, "#0f5ba0")])
    k.add(g(path(SHAPE, "#0b4a88"), 9.4, 33.4, .88, sy=.94), g(path(SHAPE, d, stroke="#0f5a9c", sw=1), 8, 29, .88, sy=.93))
    rip = "".join(path(f"M{60 - r} 67 A{r} {r * .34:.1f} 0 1 0 {60 + r} 67 A{r} {r * .34:.1f} 0 1 0 {60 - r} 67 Z", "none", stroke=c, sw=w, opacity=o) for r, c, w, o in ((36, "#e4f4fc", 2, .8), (31, "#1f74b8", 2.4, .7), (25, "#f0fafe", 2, .9), (18, "#2a80c4", 1.8, .8), (12, "#f4fbff", 1.6, .9), (6, "#2a80c4", 1.4, .8)))
    k.add(clip(k, "M32.4 29 H52.6 V45 L85 53 L88 70 L96 74 L93 87 L70 103 L72 114 L58 110 L40 88 L8 66 L8.6 65 H32 Z", rip + pen("33,40 42,42 52,40", "#d8effa", 1.4) + pen("33,50 50,52 70,50 86,54", "#d8effa", 1.6, opacity=.8) + pen("50,96 60,98 70,94", "#a8dcf6", 2, opacity=.8) + pen("56,106 64,108 70,107", "#a8dcf6", 1.6, opacity=.8)))
    k.add(blob("57.6,18! 58.6,30 63.6,36 64,41 60,46.4 54,46 51.6,41 53,34 56.6,28!", k.lin([(0, "#cfe6f4"), (.6, "#5d8fc4"), (1, "#2f5fa4")]), stroke="#3f6ea8", sw=.6), pen("54.4,40 56,36 57.6,32", WHITE, 1), pen("56,45 60,44.4 62,41", "#bfe0f4", .8))


@card("Cotton Boll", (106, 13.5, 225, 39), BLUE_HEAD, corner=(258.5, 13.5), tag=("State Fiber & Fabric", 106, 228, 139.6, 12.4, "#b81f2b", "impact"), number="#034491")
def cotton(k):
    panel(k, 100.4, "#bd1f2b")
    w, br = "#eef1f5", "#5f4319"
    k.add(words("Cotton...", 9.6, 49, 29.6, 8.6, INK, "impact"), words("the fabric of our lives", 9.6, 88, 41, 7.4, INK, "script", weight="400"))
    pts = [(26, 80), (25, 70), (29, 60), (36, 54), (44, 50), (52, 48), (60, 51), (67, 58), (74, 54), (83, 56), (88, 64), (89, 73), (86, 81), (83, 90), (76, 99), (64, 104), (50, 104), (38, 106), (30, 109), (22, 106), (16, 99), (14, 90), (17, 83), (22, 79)]
    k.add(blob(" ".join(f"{x},{y}" for x, y in pts), w, stroke=INK, sw=1.6), pen("66,57 69,60 69.4,66", INK, 1.4), pen("26,78 28,83 33,87", INK, 1.4))
    k.add(blob("62,106! 50,104 42,108 38,116 34,124 27,126! 31,114 32,106 40,102 52,102!", br, stroke=INK, sw=1.4), blob("61,106! 54,100 50,94 44,95 38,90! 46,88 54,90 58,96! 62,100 62,104!", br, stroke=INK, sw=1.4), blob("61,104! 58,96 60,88 66,82 71,76! 71,88 70,96 65,102!", br, stroke=INK, sw=1.4), blob("63,107! 66,98 74,92 84,85! 82,94 80,100 72,103!", br, stroke=INK, sw=1.4), pen("65,106 62,114 50,122", INK, 3), pen("60,104 62,110 66,111", INK, 2))


@card("Daughters of the American Revolution", (81.3, 13.2, 218.7, 39.7), "#0d3d78", corner=None, tag=(("GOD", 71, 96, 137, 8.8, "#eaf0f5", "black"), ("HOME", 113, 146, 137, 8.8, "#eaf0f5", "black"), ("COUNTRY", 163, 228, 137, 8.8, "#eaf0f5", "black")))
def daughters(k):
    n, r = "#1f2d74", "#b3202e"
    band(k, "#0d3d78", 121)
    k.over(star(104.4, 132.6, 6, "#eaf0f5"), star(154.4, 132.6, 6, "#eaf0f5"))
    e = "M12.4 79.4 A47.4 32.6 0 1 0 107.2 79.4 A47.4 32.6 0 1 0 12.4 79.4 Z"
    k.add(path(e, "#d6cba4", stroke=n, sw=2.6))
    k.add("".join(blob(f"22,{76 + i * 5}! 32,{72 + i * 5} 42,{72 + i * 5} 53,{65 + i * 5}! 53,{67.6 + i * 5} 42,{75 + i * 5} 32,{75 + i * 5} 22,{79 + i * 5}!", r) for i in range(4)), star(34, 70, 11.4, n, .4, rot=-74), words("DAR", 56, 90, 79, 14, n, "roman"), words("Daughters of the", 57, 98.6, 86.2, 4.6, n, "roman"), words("American Revolution", 45, 98.6, 92, 4.6, n, "roman"))


@card("Deaf and Hard of Hearing", (91.7, 12, 208.3, 38.7), "#3a3f78", corner=(256.7, 13), tag=("I Love Texas", 86, 213, 137.6, 11.4, "#c0202e", "script", dict(weight="400")), number="#034491")
def deaf(k):
    n, r = "#39407c", "#c8202c"
    k.add(state(6, 39, 89, "#a9b4dc"))
    k.add(blob("29,82! 28,72 25,60 23.6,52! 23.6,47 30,45 32.4,50! 35,57 37,62 38.6,66! 38.6,80 46,84 47,84! 47,110! 40,110 34,109 30,104 29,92!", n, stroke=INK, sw=1.3))
    k.add(blob("47,84! 50,84 55.6,82 56,80! 62,80.4 66,83 70,82! 77,78 84,74 88,76 90,81 86,85! 78,90 72,94 67,100! 63,107 56,110 47,110!", r, stroke=INK, sw=1.3), blob("60,72! 62,58 63,48! 64,41 70,40 72,45! 72,50 68,62 64,81! 58,80 56,80!", WHITE, stroke=INK, sw=1.3))
    k.add(rect(38.4, 61, 8.8, 22, WHITE, 4.2, stroke=INK, sw=1.2), rect(47.2, 61, 8.8, 22, WHITE, 4.2, stroke=INK, sw=1.2))

    k.add(facet_star(47.2, 96.6, 11.6, "#c9ced6", "#8d949e", "#ffffff", .42))


def heron():
    """A great blue heron standing, about 60 wide and 108 tall, at its place on the plate."""
    b, dk, lt, br = "#8aa3b8", "#33475c", "#c4d2de", "#b99a94"
    o = pen("40,108 40,118 39.4,134", "#4a5a68", 1.6) + pen("48,104 48.6,116 49.4,134", "#4a5a68", 1.6)
    o += blob("48,44! 50,40 54,41 58,44! 64,47 66.4,53 65,60! 63,70 60,78 57,85! 52,92 50,100 46,108! 40,112 36,118 33,121! 30,120 31,112 32,104! 28,96 29,84 32,74! 35,64 40,56 47,52! 52,50 56,52 55,56 53,60! 58,58 59,52 56,49! 52,47 48,48!", b, stroke=dk, sw=.6)
    o += blob("32,76! 36,64 42,58 48,58! 50,68 47,82 42,96 36,112 33,120! 30,118 32,104! 29,96 30,84!", "#6d8aa4") + "".join(pen(p, dk, .8) for p in ("36,70 34,86 33,102", "40,66 38,84 35,106", "44,64 43,82 38,104", "47,64 47,80 42,98", "33,84 32,94 33,108")) + blob("31,104 36,104 40,108 36,118 32,120.6!", dk)
    o += "".join(pen(p, lt, .8) for p in ("52,60 50,74 46,90", "55,60 54,74 50,88", "58,58 58,70 54,84", "61,56 61,66 58,76")) + blob("42,57! 46,54 48,58 47,65! 43,62!", "#d2542a") + blob("40,57! 44,53 47,55! 44,58!", dk)
    o += blob("48,45! 48,36 52,31 58,30! 63,31 64,35 60,38! 58,42 57,46! 62,50 62,56! 58,54 52,52!", br, stroke=dk, sw=.5) + blob("51,34! 54,29 60,29 65,32! 65,36 60,37.6 54,37!", "#eef2f5") + blob("52,31! 55,28 61,28 64,31! 60,31.4 56,33 49,40! 50,35!", dk) + pen("52,33 47,38 44,44", dk, .8)
    o += blob("64,32! 72,33 81,34.6 87,35! 80,37 70,37 63,36!", "#e09a3c", stroke="#8a5a1a", sw=.4) + circle(61.4, 33.6, 1, "#f0d23a") + circle(61.4, 33.6, .5, INK)
    return o


@card("Ducks Unlimited - Blue Heron", None, corner=None, tag=("WETLAND CONSERVATION", 74.6, 223, 136.6, 7.6, "#14558f", "roman"), number="#034491")
def blue_heron(k):
    rnd = random.Random(9)
    w = ""
    for _ in range(120):
        y = rnd.uniform(74, 141)
        t = (y - 70) / 70
        x = rnd.uniform(200 - 190 * t, 235) if y < 122 else rnd.uniform(12, 285)
        w += pen(f"{x:.1f},{y:.1f} {x + 12:.1f},{y - .5:.1f} {x + rnd.uniform(20, 40):.1f},{y:.1f}", rnd.choice(("#8fb6cc", "#a8c4d4", "#b8c0b8", "#7ea8c2")), round(rnd.uniform(.4, 1.5), 1), opacity=.42)
    k.add(clip(k, "M9 60H291V132Q291 141 282 141H18Q9 141 9 132Z", w), words("TEXAS", 104.6, 206, 37, 22, "#14558f", "roman"))
    k.add("".join(pen(p, c, sw) for p, c, sw in (("22,122 19,80 15,34", "#d98a3a", 1), ("24,122 24,80 21,32", "#c9a24a", .9), ("23,122 23,84 27,30", "#4f9a3a", 1.3), ("21,120 20,90 18,46", "#5aa040", 1.3), ("25,120 26,90 25,40", "#7ab04a", 1.1))) + blob("18,106! 24,104 25,116 22,128 18,122!", "#c9b080") + blob("14,116! 20,112 24,118 18,120!", "#a8844c"))
    k.add(heron())
    fm = rect(-2, -2, 104, 98, WHITE) + rect(-2, -2, 52, 98, "#0f56a4") + rect(50, 56, 52, 42, "#c6222c")
    k.add(g(clip(k, SHAPE, fm) + path(SHAPE, "none", stroke=INK, sw=2), 255.4, 12.6, .295), blob("260,35! 259.6,27 264,22 270,22 273,26! 277,28 281,29 281.6,30.4! 277,31 271,30 268,29.4! 266,31 268,34 268,35!", WHITE, stroke=INK, sw=1), circle(269, 24.6, .6, INK))


def labrador(c, hi, dk, nose, eye):
    """A Labrador from the chest up, facing us with its head turned a little to the left; it fills
    x 57 to 105 and y 58 to 124."""
    o = blob("66,86! 63,98 59,110 57,124! 103,124! 102,112 98,100 91,86!", c) + blob("70,98! 74,102 82,101 87,96! 88,108 84,120 80,124! 74,124! 70,112!", hi, opacity=.4)
    o += "".join(pen(p, dk, .7, opacity=.7) for p in ("64,102 62,112 61,123", "70,104 69,114 69,123", "76,105 76,115 77,123", "84,103 86,113 86,123", "91,98 95,109 97,122"))
    o += blob("64,66! 67,60.6 73,58.4 80,58.4 87,60.6 91,66! 92,74 90,82 87,89! 85,95 79,98.6 74,99 68,97.4 65.6,92! 65,86 64.6,80 63.4,73!", c, stroke=dk, sw=.6)
    o += blob("70,62! 76,59.6 82,60.4 86,64! 82,68 78,72 77.4,79! 73,79 71,72 68,68!", hi, opacity=.4) + blob("88,72! 90,78 87,88 83,94! 84,86 83,80 80,77!", dk, opacity=.35)
    o += blob("66.4,86! 67,80 71,77.6 76,78 81,80 84.4,86 84,92.6! 80,97 75,97.6 69,96.4 66.6,92!", hi, opacity=.55)
    # ears fold at the top of the skull and hang beside the cheeks
    o += blob("66,62! 62,61.6 58.6,68 57.6,76 59.6,82.4 63,84! 65.6,80 66.4,72 67.4,66!", c, stroke=dk, sw=.7) + blob("65,65! 62,68 60.4,75 61,80.4 63,82! 65,76 65.6,70!", dk, opacity=.45)
    o += blob("87,61! 93,60.6 100,65 104,70! 104.6,77 101,83.6 96,86.4! 92,82 90,74 88,67!", c, stroke=dk, sw=.7) + blob("90,64! 96,66 101,71 101.6,76 98,82 96,84! 93,78 91.6,71!", dk, opacity=.45)
    for x in (70.6, 83.4):
        o += blob(f"{x - 2.7},{74}! {x - .9},{72.4} {x + 1.3},{72.5} {x + 2.7},{74.2}! {x + .9},{75.2} {x - 1.3},{75.1}!", dk) + circle(x, 73.8, 1.15, eye) + circle(x, 73.8, .7, "#0b0806") + circle(x + .4, 73.4, .28, WHITE)
    o += pen("67,70.6 70.4,69 74,70.6", dk, .7, opacity=.8) + pen("80,70.6 83.6,69 87,71", dk, .7, opacity=.8) + pen("77.4,63 76.6,69 75,76", dk, .6, opacity=.5)
    o += blob("69,83.4! 71,80.8 75.4,80.6 78,83! 77.6,86.4 74.6,88.6 72.4,88.4 69.6,86.4!", nose) + blob("70.8,82.6! 73,81.4 75.6,82!  73.6,83!", "#8a8286", opacity=.7) + circle(71.2, 85.2, .7, "#000000") + circle(76, 85.2, .7, "#000000")
    return o + pen("73.6,88.4 73.6,91.6", dk, .8) + pen("67.6,91 70,93.8 73.6,91.8 78,94.6 83.6,90.6", dk, .9) + "".join(circle(x, y, .3, dk) for x, y in ((69, 89.6), (70.4, 91), (78, 90), (80, 91.4), (81, 89)))


@card("Ducks Unlimited - Three Dogs", None, corner=None, tag=(("D", 70.6, 81, 137, 10, "#eef3ea", "roman"), ("UCKS", 81.4, 116, 137, 7.8, "#eef3ea", "roman"), ("U", 125, 136, 137, 10, "#eef3ea", "roman"), ("NLIMITED", 136.4, 224, 137, 7.8, "#eef3ea", "roman")))
def three_dogs(k):
    b = blob("34,86! 30,100 28,124! 66,124! 66,100 60,86!", "#e6cba4") + "".join(pen(p, "#c9a578", .8) for p in ("40,90 38,106 38,122", "46,92 46,106 45,122", "52,90 53,106 52,122", "58,90 60,104 60,122"))
    b += g(labrador("#dcb78a", "#f4e6d0", "#8a5c34", "#4a3428", "#7a5426"), 118.6, -29, -1.0, sy=1.04) + g(labrador("#26343d", "#5f7a88", "#10181e", "#0c1216", "#b07a34"), -46.6, 18, .9, sy=.86) + labrador("#6b4632", "#a37c5c", "#2e1c13", "#241610", "#c98f3a")
    k.add(clip(k, "M8 20H112V122H8Z", b), words("TEXAS", 79.6, 220, 35.7, 25, INK, "serif"))
    band(k, "#4b721c", 121.6)
    k.over(g(motifs.duck_line("#eef3ea"), 14, 123.6, .36, sy=.33))


@card("Eastern Star", (81.3, 12, 218.7, 37.8), corner=(256.4, 15), tag=("EASTERN STAR", 80, 217, 137.6, 11.4, "#b71f3a", "sans"))
def eastern_star(k):
    k.add(g(badges.oes_star(30, INK, True, ("#eef1f5", "#128a48", "#cf2430", "#2f66b8", "#ece02a")), 44.4, 81.4, 1.25))
    pent = lambda q: "M" + " L".join(f"{44.4 + q * math.sin(math.radians(a)):.1f} {76.6 - q * math.cos(math.radians(a)):.1f}" for a in (36, 108, 180, 252, 324)) + " Z"
    k.add(path(pent(14.6), "#f2f0e6", stroke="#b08a2a", sw=1.5), path(pent(15.8), "none", stroke=INK, sw=.5), path(pent(11.6), "#eef1f5", stroke=INK, sw=.6))
    k.add(rect(39.6, 74.6, 9.6, 7, "#b8862a", stroke=INK, sw=.5), rect(38.4, 72.8, 12, 2, "#d2a23c", stroke=INK, sw=.4), rect(38.4, 81, 12, 1.8, "#d2a23c", stroke=INK, sw=.4), blob("39.6,72.6! 41.6,70.6 44.4,72! 47.2,70.6 49.2,72.6!", WHITE, stroke=INK, sw=.5))
    k.add(g(rect(-1.3, -5, 2.6, 10, WHITE, .8, stroke=INK, sw=.4), 32, 59, rotate=-28), pen("52,63 58,55", "#dfe8f4", 1.4), pen("50.6,60 55,63", "#dfe8f4", 1), pen("19,83 31,80", "#dff0e4", 1.4), blob("60,80 63,79 67,81 68,84! 63,85!", "#c9b41c", stroke=INK, sw=.4), blob("41.6,96! 41,92 43,93.6! 44.4,91 45.8,93.6! 47.8,92 47.2,96!", "#d8b02a", stroke=INK, sw=.4))


@card("El Paso Mission Valley", (105.6, 13, 222.6, 38.6), BLUE_HEAD, corner=(256.4, 13), tag=("Mission Valley", 101, 227.6, 138, 10.6, "#c0202c", "sans"), number="#034491")
def mission_valley(k):
    wl, sh_, dk = "#e6eaf0", "#b9bfca", "#17131a"
    b = rect(0, 0, 100, 150, k.lin([(0, "#5a5766"), (.5, "#8a8894"), (1, "#c2c4cc")]))
    b += path("M8 60 V40 H27 V60 Z", wl) + rect(13, 48, 5, 12, "#b5562a") + path("M27 40 L36 46 V62 H27 Z", dk) + path("M7 37 C12 30 24 30 28 37 V42 H7 Z", "#d9822e") + path("M8.6 33 C9 20 15 16 19 15 C24 16 29 22 29.4 32 Z", "#5d5fae", stroke="#3a3c80", sw=.6) + pen("14,32 15,22 19,16", "#a9acd8", 1.6) + circle(16.4, 26, 3, "#d98a3a", stroke="#8a4a1a", sw=.6) + path("M19 15 V8 M16 10.4 H22", "none", stroke=WHITE, sw=1)
    b += path("M20 62 C28 60 31 56 31 52 C36 50 37 46 40 44 C44 41 52 41 55 45 C58 48 58 52 62 54 L62 66 H98 V120 H20 Z", wl) + path("M62 66 H98 V70 H62 Z", WHITE) + path("M31 52 C36 50 37 46 40 44 L42 50 C40 60 36 64 30 70 H22 V62 C28 60 31 56 31 52 Z", sh_)
    b += path("M43 74 V56 C43 48 53 48 53 56 V74 Z", "#8f94a4") + path("M48 41 V34 M45.6 36.4 H50.4", "none", stroke="#3a3a44", sw=.9) + path("M87 66 V56 M84 59 H90", "none", stroke=WHITE, sw=1.1)
    b += "".join(line(44, y, 52, y, dk, 1) for y in (56, 73)) + "".join(blob(f"{x - w},{y + h}! {x - w * .7},{y} {x},{y - h * .4} {x + w * .7},{y} {x + w},{y + h}!", dk) for x, y, w, h in ((48, 60, 1.8, 2.6), (48, 66, 2.8, 4)))
    b += path("M81 98 V82 C81 74 93 74 93 82 V98 Z", "#b4bac6") + line(81.6, 84, 92.4, 84, dk, 1) + blob("83,95! 84,88 87,85.6 90,88 91.4,95!", dk) + path("M81.6 98 L84 90 M92.4 98 L90 90", "none", stroke=dk, sw=1)
    b += blob("0,64! 6,62 10,58! 14,72 16,84 15,96! 24,98 34,102 44,104! 60,102 76,112 98,122! 98,150! 0,150!", dk) + blob("8,92! 20,98 34,99 40,104! 30,108 18,104 8,102!", wl) + blob("58,104! 70,104 84,110 98,118! 98,108 84,104 70,100!", wl) + blob("0,112! 14,110 28,118 38,132! 40,142 36,150! 0,150!", "#2f56a4") + pen("4,126 16,124 30,134", "#7ea6de", 1.6) + blob("64,132! 80,128 98,130! 98,150! 60,150!", "#3f66b4", opacity=.8)
    b += "".join(blob(p, "#2c2028") for p in ("60,106! 72,108 86,116 97,124! 84,122 70,116!", "20,104! 30,106 38,112 42,120! 32,116 24,110!")) + "".join(pen(p, "#5a4450", .8) for p in ("62,108 76,116 92,126", "58,112 70,120 82,130", "30,108 38,118 42,130", "50,112 52,122 56,132"))
    b += blob("37,97! 35,90 37,83 43,79 50,79 57,81 61,87 61,94! 57,93 55,98! 52,96 49,100! 46,96 42,100! 41,96!", WHITE, stroke="#8a8f9a", sw=.4) + blob("44,92! 48,91 51,93 51,98 49,103 46,107! 45,101 44,97!", "#e6cc2a", stroke="#7a641a", sw=.5) + circle(43, 88.6, 1.1, "#d9b62a") + circle(43, 88.6, .6, INK) + pen("39.6,86.4 43,86 46,88", "#7a7f8a", .8)
    b += blob("36,128! 48,130 66,133 82,136! 70,142 50,142 40,140!", "#c23a2c")
    panel(k, 97, "none", b)


def f35(x=0, y=0, s=1):
    """An F-35 banking left, at its place on the plate."""
    c, lt, dk = "#8b8f94", "#b9bec3", "#3c4046"
    o = blob("40,63! 41,50! 49,51.6 56,62 62,68!", lt, stroke=dk, sw=.5) + blob("70,72! 72,66 82,62! 78,70 76,76!", "#7a7e84", stroke=dk, sw=.5)
    o += blob("9,64.6! 16,62.6 22,62! 28,60 34,61 40,64! 50,65 60,68 68,72! 74,76 75,80 73,84! 66,86 60,86! 46,82 34,78 26,72! 16,69!", c, stroke=dk, sw=.6)
    o += blob("33,77! 42,79 54,83 62,86! 72,98 78,104.6 80,108! 72,107! 60,98 50,90 40,84!", "#6c7076", stroke=dk, sw=.5) + blob("62,85! 72,85 84,86 95,87! 84,90 76,91 70,90!", "#7f8389", stroke=dk, sw=.5) + blob("74,90! 78,90 82,94 88,101! 80,100 76,96!", "#5d6167", stroke=dk, sw=.5)
    o += blob("20,63.6! 24,61.4 30,62 36,67! 30,68 24,67!", "#4a3a38", stroke=dk, sw=.5) + pen("24,63 28,63.6 33,66", "#d8a08a", .6) + pen("16,65.6 28,71 46,75 66,80", "#d3d7da", .8, opacity=.7) + blob("27,72! 34,73 44,78! 38,80 31,77!", dk, opacity=.55)
    return g(o, x, y, s)


@card("F-35 Fighter Jet", (82.3, 14, 219.3, 39.5), corner=None, tag=("THE SOUND OF FREEDOM", 72, 228, 137.6, 7.6, "#eef2f5", "black"))
def f35_plate(k):
    b = rect(0, 0, 100, 150, k.lin([(0, "#4f9fd0"), (.45, "#5aa8d8"), (.8, "#a9d0e8"), (1, "#d8e4ec")]))
    b += "".join(blob(p, WHITE, opacity=o) for p, o in (("8,8 24,10 40,18 58,16 78,30 96,26 98,42 70,38 48,30 26,24 8,20", .5), ("50,8 74,10 98,8 98,20 78,22 60,18", .55), ("8,96 20,96 30,100 18,102 8,101", .4), ("76,60 88,58 98,62 98,68 84,66", .4)))
    b += blob("7,121! 12,116 18,118 22,115 30,114 34,118 42,116 48,119 56,117 62,115 68,117 72,111 78,112 80,105 87,101 93,103 99,99! 99,130! 7,130!", "#c9c6cc") + blob("7,125! 14,119 22,121 28,117 35,121 44,119 52,122 60,119 66,120 74,115 81,115 84,108 91,105 99,103! 99,130! 7,130!", "#eee6dc")
    b += "".join(pen(p, "#c8b8ac", 1, opacity=.8) for p in ("12,124 18,122 24,124", "36,124 42,121 50,124", "62,123 70,119 78,120", "84,114 90,110 97,111", "82,121 90,117 98,118"))
    b += pen("40,51 58,52 74,58", WHITE, 1, opacity=.7)
    panel(k, 98.4, "none", clip(k, "M7 7H99V126H7Z", b))
    k.add(f35())
    band(k, "#0d0d0f", 126.4)
    i = INK
    k.add(blob("263,24! 263.6,20 268,18 270,24!", i), pen("240,24 266,23.4 293,24", i, .7), pen("254.6,14 259,24", i, .8), pen("277.4,14 273.6,24", i, .8), pen("250,21 254,24", i, .8), pen("282,21 279,24", i, .8), blob("253,24! 260,25 266,25 273,25 280,24! 275,30 270,29 268,31! 264,31 262,29 258,30!", i), words("LIGHTNING II", 253.4, 279, 34.4, 2.8, i, "black"), words("F-35", 262, 270.6, 38.6, 2.4, i, "black"), path("M256.6 35.4 L266 43.4 L276 35.4 L273 36 L266 41.6 L259.6 36 Z", i))


# ------------------------------------------------------------------ fallen officers to Mothers Against Drunk Driving

@card("Fallen Law Enforcement Officer", (83.3, 14.3, 220.3, 40), corner=(253.7, 14.4), tag=("HONORING LAW ENFORCEMENT", 80.6, 227.6, 137.2, 5.6, "#b81f2a", "black", dict(ls=.4)))
def fallen_officer(k):
    n = "#12407c"
    panel(k, 77, "#1d1c1f")
    k.add(path("M14 77 A28.2 37.4 0 1 0 70.4 77 A28.2 37.4 0 1 0 14 77 Z", n, stroke="#eef2f5", sw=.9), state(38.4, 46.4, 7.4, "#eef2f5"))
    k.add(*(words(t, x0, x1, y, 4.6, "#eef2f5", "black") for t, x0, x1, y in (("A HERO", 29.6, 54, 60.4), ("REMEMBERED", 19.4, 64.4, 67.4), ("NEVER DIES", 22.6, 61.4, 74.2))))
    k.add(blob("31,77.4! 36,79 42,77.6! 48,79 53.4,77.4! 57.4,82! 54.6,90 58,98! 56,106 48,108 42.2,110! 36,108 28.6,106 26.6,98! 30,90 27,82!", "#eef2f5"), star(42.2, 94.6, 13, n, .4), rect(28.4, 84.8, 27.6, 7.4, "#1d1c1f"))


@card("Family First", (84.7, 13.7, 214.3, 39.3), corner=None, tag=("FAMILY FIRST", 98.6, 198.6, 137.6, 8.6, "#f2f0ee", "georgia", dict(weight="400")))
def family_first(k):
    r = "#c3202e"
    band(k, "#b81f2e", 122.4)
    k.add(g(state(0, 0, 100, "#b9bdc3"), 9, 34.6, .86, sy=.82))
    man = ("35,62 34,57 37,54.6 41,55 43,59 42,63 39,65.4 36,64 35,61", "35,56 38,58.6 43,58", "36,64 34,67 29,70 26,75 24,82 23,85 24,88", "39,66 45,65 51,63 56,60 56,56 57,53 59,52 60,55 58,58 59,61 55,65 50,67", "24,88 26,86 25.6,83 29,78 33,73 36,75 37,83", "50,67 49,73 50,81 46,83 37,84",
           "37,84 38,91 41,98 43,105 42,110 46,112 47.6,109 46,103 45,96 47,95 49,93 50,88 50,82", "45,95 44,90 46,86", "44,111 40,113 30,114.4 20,112.4 11,109")
    kid = ("58.4,62 59,59 62,58 65,60 65,63.6 62.6,66 60,65.4 58.6,62", "59,66 56,68 55,73 58,76 64,76 65,71 64,66", "57,61 56,64 55,70", "65,65 68,62 69,60", "56,76 56,81 59,83 60,86 62,85.4 61,81 64,81 66,78 65,75")
    mum = ("81.6,61 82,57.6 85,56.4 88,58.4 88,62 86,65 83,65 81.6,62", "80,64 80,58 84,55.6 89,57.6 90,63 93,70 94,76", "69,58 72,57 75,60 79,62.6 83,65", "69,58 68,61 72,63 78,66 80,69 79,74", "86,65 90,68 95,74 99,79 101,83 100.6,86 98.6,84 96,79 91,75 87,74", "79,74 75,82 76,85 82,86 88,87 87,80 87,74", "79,86 80,94 79,100 78.4,105 81,106 83,104 83,96 85,87", "80,106 90,105.6 99,106.4 107,109.6")
    k.add("".join(pen(p, r, .9) for q in (man, kid, mum) for p in q))


@card("Fight Terrorism", (93, 13, 208, 39.3), "#0d3470", corner=(254.4, 12.4), tag=("FIGHT TERRORISM", 74, 228, 137, 12.6, "#cc2028", "narrow"), number="#034491")
def fight_terrorism(k):
    w = "#eef1f5"
    k.add(path("M50 34.4 L92.8 65.8 L76.6 116 H23 L7.4 65.8 Z", "#0c0c0e"), path("M50 43 L84 67.4 L74 84 H25 L16 67.4 Z M22.6 89 H76.8 L71.4 109.4 H28.4 Z", w))
    k.add(rect(40.4, 57, 6.6, 27.4, "#0c0c0e"), rect(49.6, 57, 6.6, 27.4, "#0c0c0e"), line(52.9, 48.6, 52.9, 58, "#0c0c0e", .9), words("9", 22.6, 33, 77.6, 12, "#0c0c0e", "sans"), circle(36.4, 72.6, 1.4, "#0c0c0e"), circle(60, 72.6, 1.4, "#0c0c0e"), words("01", 63.6, 79.6, 77.6, 12, "#0c0c0e", "sans"))
    k.add(rect(17.6, 83.6, 65, 5.4, "#0c0c0e"), words("REMEMBER", 22, 77.6, 88, 3.8, w, "sans", ls=2))
    f = "".join(rect(44, 89.2 + i * 2.9, 34, 1.5, "#c8202c") for i in range(7)) + rect(20, 88, 24, 22, "#1d3f86") + "".join(star(26.6 + c * 5.2 + (r % 2) * 1.4, 91.6 + r * 3.8, 1.5, w) for r in range(5) for c in range(4) if 26.6 + c * 5.2 + (r % 2) * 1.4 < 43)
    k.add(clip(k, "M22.6 89 H76.8 L71.4 109.4 H28.4 Z", f), words("ARLINGTON, VA", 33.6, 66.4, 114.4, 3.6, w, "light"), g(words("NEW YORK, NY", -15.4, 15.4, 1.4, 3.6, w, "light"), 19.2, 90.4, rotate=71), g(words("SOMERSET CO., PA", -20, 20, 1.4, 3.6, w, "light"), 81.6, 89.6, rotate=-71))


@card("Girl Scouts", (96.7, 11.6, 203.7, 35), corner=(253, 14.8), tag=("Girl Scouts make the world a better place.", 71.6, 228, 137.4, 5.8, "#17161a", "serif"))
def girl_scouts(k):
    c = "#0b9a4c"
    k.add(rect(46, 62, 32, 36, c), blob("61.4,46 74,48.6 80.6,56 76,68 61.4,72 47,68 42.4,56 49,48.6", c), blob("24,81 27,68 36,61.8 48,64 58,81 48,97 36,100 27,95", c), blob("99,81 96,68 87,61.8 75,64 65,81 75,97 87,100 96,95", c), blob("45,94! 45.6,104 51,111 61.8,117! 73,111 78,104 78.6,94! 62,84!", c))


def go_texan(cx, cy, r):
    c = INK
    o = path(f"M{cx - r * .97:.1f} {cy + r * .16:.1f} A{r} {r} 0 1 0 {cx - r:.1f} {cy - r * .05:.1f}", "none", stroke=c, sw=r * .17, cap="round")
    m = lambda x, y: f"{cx + x * r:.1f} {cy + y * r:.1f}"
    return o + path(f"M{m(-1, -.05)} L{m(-.36, -.05)} L{m(-.36, -.62)} L{m(-.04, -.62)} L{m(-.04, -.36)} L{m(.12, -.32)} L{m(.54, -.3)} L{m(.6, -.1)} L{m(.66, .1)} L{m(.58, .26)} L{m(.34, .42)} L{m(.26, .72)} L{m(.1, .7)} L{m(-.02, .46)} L{m(-.18, .24)} L{m(-.38, .32)} L{m(-.52, .16)} L{m(-.66, .1)}", "none", stroke=c, sw=r * .17, cap="round", join="round")


@card("Go Texan I - Agriculture", (80.7, 14.3, 219.3, 40), corner=(253.7, 14.4), tag=("gotexan.org", 88, 210.7, 135.2, 9.6, INK, "black"))
def go_texan_1(k):
    k.add(go_texan(51.4, 62.4, 29.8), words("GO TEXAN.", 18.6, 84.4, 115, 11.6, INK, "narrow", stroke=INK, sw=.3))


@card("Go Texan II - Agriculture", (80.7, 14.3, 219.3, 40), corner=(253.7, 14.4), tag=("gotexan.org", 88, 210.7, 136.8, 9.6, INK, "black"), n=6, cx=184.4)
def go_texan_2(k):
    k.add(go_texan(45.4, 66.4, 27), words("GO TEXAN.", 15.6, 75, 114, 10.8, INK, "narrow", stroke=INK, sw=.3))


@card("God Bless America", (103.4, 13.4, 225, 39.4), corner=(259.4, 12.4), tag=("God Bless America", 100, 228.6, 137.8, 10.6, "#b3202c", "roman"))
def god_bless_america(k):
    r, n, w = "#c2212e", "#0b5a9f", "#e6ebf0"
    b = rect(0, 0, 100, 146, w)
    b += "".join(blob(p, r) for p in ("43,6! 56,6! 52,18 54,30 57,36! 54,44 42,48 34,54! 40,60 54,60 63,66! 64,80! 54,80! 54,72 44,68 30,68! 20,70 10,74 8,78! 8,72! 16,64 26,54 36,46 42,38! 40,28 40,16!", "62,6! 75,6! 74,16 76,24 72,34 76,40 86,46 88,54! 86,62 74,64 74,70 84,78 97,84! 97,96! 84,90 70,80 64,70! 66,60 76,54 76,48! 66,42 58,34 60,22!", "97,18! 90,22 86,28 90,36 97,42!", "93,6! 97,6! 97,16! 94,12!", "80,88! 88,92 92,100 97,106! 90,116 94,130 97,142! 76,142! 72,130 76,116!"))
    b += blob("0,0! 36,0! 33,10 30,22 32,32 38,40 42,46! 34,50 28,56 22,66 12,74! 0,78!", n) + "".join(star(x, y, s, WHITE, .4, rot=-90 + a) for x, y, s, a in ((9, 15, 4.6, 10), (28, 14, 5, 20), (12, 26, 4.6, 0), (21, 33, 4.8, 15), (11, 42, 4.6, 10), (15, 50, 4.2, 25), (24, 53, 3.4, 10), (9, 60, 4, 0), (15, 67, 3.6, 20)))
    # the eagle: dark shoulders, white head, brow, eye and hooked bill
    b += blob("0,146! 0,132! 8,126 14,118! 18,120 20,114! 26,116 30,108! 36,112 42,106! 48,110 54,110! 60,116 62,126! 60,136 66,146!", "#4b4846") + "".join(blob(p, "#8a8684") for p in ("16,146! 22,130 28,122! 28,132 24,140 24,146!", "36,146! 38,132 44,120! 46,132 44,140 46,146!", "28,116! 36,116 42,112! 40,122 34,126 30,128!"))
    b += blob("0,84! 10,76 22,70 40,68 58,70 70,76 76,86! 78,92 72,98 62,102! 54,102 48,100 42,102! 38,108 32,110 28,106! 26,114 20,116 18,112! 14,122 6,126 0,134!", WHITE, stroke="#55565a", sw=.5)
    b += "".join(pen(p, "#a8adb4", .7) for p in ("6,86 18,80 32,78", "4,96 16,90 32,88", "4,106 16,98 34,96", "8,114 20,104 36,100", "20,76 34,73 48,74", "10,122 18,112 28,106"))
    b += blob("37,85! 43,80.6 51,82 57,87 64,91 71,93.6! 62,94.6 53,92.6 46,95! 41,93.6 38,90!", "#6a6660") + blob("40.4,87.4! 43,83.6 48,83.6 51.4,88 48.6,92.6 43.6,92.8!", "#17120e") + circle(46, 88.4, 3.5, "#e2a51c") + circle(46, 88.4, 2.4, "#f0d232") + circle(46, 88.4, 1.5, INK) + circle(45.4, 87.8, .5, WHITE) + blob("36,85.4! 43,80 52,81.4 62,87.6 72,91.6! 62,90.4 53,85.4 44,84!", "#2c2a2a")
    b += blob("70,92! 78,88 86,92 91,101 93,110! 92,120 88,128 86,131! 84,126 81,121 77,118! 68,117 60,113 50,107 43,102! 52,101 60,102 66,98!", "#ddcc62", stroke="#8a7a2a", sw=.6) + blob("74,94! 80,91 86,95 89,103! 84,99 78,97!", "#f2e89a") + pen("44,102.4 54,107 66,112 78,114", "#5a4e1c", 1.1) + blob("73,98! 76,96 79,96.6! 76,99!", "#4a4018")
    b += pen("70,92 67,98 60,102", "#5a5652", .8)
    panel(k, 97, "none", b)


@card("God Bless Texas", (99.7, 16.8, 212.7, 42.3), corner=(246.3, 14.8), tag=("God Bless Texas", 94, 220, 136.4, 11, "#b3202c", "serif"))
def god_bless_texas(k):
    sh1 = k.lin([(0, "#8f959e", 0), (.6, "#8f959e", .55), (1, "#8f959e", 0)])
    b = path("M7 7 H70 L78.6 15.4 L20.6 135.6 L7 131.6 Z", "#0d5ba6") + star(23.4, 64.6, 19.4, WHITE, .4, rot=-70)
    b += path("M48.6 82 L60 86 C66 90 72 95 75.4 100.4 L56 142.4 H30 L20.6 135.6 Z", "#bd202c") + blob("75.4,100.4! 64,98 58,112 52,130 48,143! 56,143!", "#5e0c12", opacity=.55)
    b += blob("90,68! 92,90 84,112 74,126! 80,106 84,88!", sh1) + blob("72,116! 78,118 80,122! 76,130 72,138 70,143! 58,143! 64,130 68,120!", "#a81a26") + pen("66,143 70,130 76,119", "#5e0c12", 1.4) + pen("62,143 66,130 72,118", WHITE, 1.2) + blob("78,135! 84,137 90,143! 74,143!", "#a81a26")
    panel(k, 100, "none", b)


@card("Guadalupe Mountains National Park", (80.7, 14.3, 219.3, 40), corner=(253.7, 14.4), tag=("GUADALUPE MTS NAT'L PARK", 84, 215, 139.4, 10.8, "#111013", "thin"))
def guadalupe(k):
    rnd = random.Random(6)
    sky = "8,62! 14,60 12,54 22,52 18,48 30,46 28,42 44,43 56,40 60,44 74,42 86,46 80,50 92,54 98,60 94,64 104,66! 104,86! 8,86!"
    k.add(blob(sky, "#8fb4d4"), blob("8,64! 20,60 32,58 34,80 8,82!", "#4f9ccc"), blob("40,42! 56,44 70,46 78,52 90,56 84,60 70,58 60,52 46,48!", "#c8d6e2"), blob("20,52! 34,50 40,46 44,50 30,58 18,58!", "#dfe7ee", opacity=.8))
    k.add(blob("76,70! 84,68 94,69 104,68 108,72 104,86 110,92! 96,98 76,92!", "#7f93a4"), blob("80,76! 90,74 98,78 104,84 100,92 84,90!", "#9aa79a", opacity=.8))
    k.add(blob("27,80! 32,72 34,60 35,52! 40,50 42,46 46,46! 52,47 58,51 64,54! 68,58 70,63 75,66! 78,70 80,76 82,84! 60,90 30,88!", "#b3a184"))
    for x, y0, y1, c, w in ((36, 54, 74, "#6d6250", 1.6), (39, 51, 76, "#d9cbb0", 1.4), (42, 49, 74, "#7a6e5a", 1.2), (45, 48, 78, "#e2d5ba", 1.8), (48, 49, 70, "#6d6250", 1), (51, 50, 80, "#d5c6a8", 1.6), (54, 51, 74, "#7a6e5a", 1.4), (57, 53, 80, "#e2d5ba", 1.4), (60, 55, 72, "#6d6250", 1.2), (63, 57, 82, "#cdbd9e", 1.6), (66, 60, 78, "#76694f", 1.2), (69, 65, 82, "#ddcfb2", 1.4), (73, 69, 82, "#7a6e5a", 1.2), (76, 72, 84, "#cdbd9e", 1.2)):
        k.add(pen(f"{x},{y0} {x - .8},{(y0 + y1) / 2} {x + .6},{y1}", c, w))
    k.add(pen("35,62 46,60 58,64 68,68", "#5c523f", 1, opacity=.7), blob("26,80! 32,74 40,76 50,79 60,78 70,80 80,82! 70,86 40,86!", "#5b6a44"))
    k.add(blob("8,84! 20,81 32,80 46,82 58,80 74,82 88,84 100,90 104,98! 96,102 98,108 88,112 84,117 74,112 60,113 50,110 40,112 30,109 22,113 14,110 8,108!", "#8a7a4e"))
    k.add(blob("50,82! 56,88 58,96 70,104 84,110 92,106! 96,100 90,92 80,86 64,82!", "#d2bb84"), blob("52,84! 44,90 40,98 30,104 26,110! 38,108 48,102 54,94!", "#cdb67e"), blob("8,86! 22,84 36,86 44,90 34,98 20,100 8,98!", "#5f683c"), blob("70,86! 82,88 94,92 100,98 88,98 78,94!", "#6a7044"), blob("8,100! 20,102 28,100 24,108 12,108!", "#75683e"))
    for _ in range(170):
        x, y = rnd.uniform(10, 98), rnd.uniform(86, 109)
        k.add(circle(round(x, 1), round(y, 1), round(rnd.uniform(.4, 1.1), 1), rnd.choice(("#4a5430", "#6b7040", "#b8a268", "#3f4a2a"))))


def meadowlark():
    y, dk, br, lt = "#e6c61c", "#231c17", "#8d7650", "#d9c9a4"
    o = blob("38,101! 32,110 26,120! 32,120.4 40,114 46,104!", "#8a7a5e", stroke=dk, sw=.5) + "".join(pen(p, dk, .7) for p in ("40,103 35,112 31,120", "43,103 38,112 34,119"))
    o += "".join(pen(p, "#cdb49a", 2) for p in ("51,94 52,106 54,118", "41,98 42,110 44,120")) + pen("44,120 48,122 50,126", "#b89c84", 1.4) + pen("54,118 57,122 56,127", "#b89c84", 1.4)
    o += blob("47,38! 44,44 42,52 38,60! 32,70 28,84 27,94! 32,100 42,101 50,97! 62,92 69,82 71,70! 72,60 70,50 65,42! 60,34!", br, stroke=dk, sw=.6)
    o += blob("61,37! 58,42 56,48 54,56! 48,68 44,82 44,94! 50,97 60,93 67,84 71,72! 72,60 70,50 66,42!", y) + blob("48,72! 45,84 44,94! 48,96 52,95! 50,86 50,78!", "#f1e48c")
    rnd = random.Random(2)
    for _ in range(46):
        t = rnd.random()
        x, yy = 45 - 14 * t + rnd.uniform(-1, 9 - 4 * t), 46 + 46 * t
        o += path(f"M{x:.1f} {yy:.1f} l{-1.6:.1f} 4.6 l2.6 -3.4 Z", dk if rnd.random() < .6 else lt)
    o += "".join(pen(p, dk, .9) for p in ("36,76 31,88 29,96", "40,80 36,92 34,99", "38,68 33,80 31,90")) + "".join(line(x, yy, x - 1, yy + 2.6, dk, .9) for x, yy in ((50, 74), (48, 80), (47, 86), (52, 68), (50, 91)))
    # head with the open bill, black V on the breast
    o += blob("46,42! 45,34 48,28 54,25 60,26 63,30! 62,36 60,40 56,46!", "#d8cdb8", stroke=dk, sw=.5) + blob("46,36! 48,28.6 55,25 61,26.4! 54,28 49,34 47,41!", dk) + blob("48,40! 50,34 56,32.6 60,33! 56,36 52,40 50,45!", dk) + blob("55,27.6 59,27.4 61.6,30.4! 58,30.6!", y) + circle(56.6, 31.6, 1.2, "#120d0a") + circle(56.9, 31.2, .35, WHITE)
    o += blob("61,28.6! 67,26 73,21! 68,28 63.6,32.4!", "#7c7a78", stroke=dk, sw=.4) + blob("61.6,35! 70,34 78,35.4! 70,37.6 62,37.6!", "#7c7a78", stroke=dk, sw=.4) + blob("61.4,30! 63.6,32.4 62.6,35.6! 60,33!", "#a83a34")
    return o + blob("56,44! 57,50 62,56 68,57! 71,53 72,49 70,46! 68,50 63,48 58,42!", dk) + blob("66,54! 68,60 72,56 72,50!", dk)


@card("Houston Audubon (Birds and Habitat)", (97.3, 11.7, 204, 35), corner=None, tag=("Protect Birds & Habitat", 88, 219.4, 137.4, 10, "#0d8240", "narrow"))
def audubon(k):
    rnd = random.Random(12)
    o = ""
    for _ in range(120):
        x, y = rnd.uniform(24, 84), rnd.uniform(106, 141)
        if y > 141 - (34 - abs(x - 58) * .6):
            a = rnd.uniform(0, 360)
            o += g(blob("0,0! 2,-1.6 5,0! 2,1.6", rnd.choice(("#4f8a34", "#7fae4c", "#3a6c26", "#a4c66a"))), round(x, 1), round(y, 1), round(rnd.uniform(.8, 1.4), 2), rotate=round(a))
    o += "".join(pen(p, "#4a7a30", .8) for p in ("50,136 66,122 84,112", "54,138 72,128 82,120", "46,138 34,128 26,120", "50,130 48,112 42,100")) + "".join(circle(x, y, 1.1, "#d8d04a") for x, y in ((82, 112), (78, 114), (84, 117), (80, 122), (28, 122), (32, 126)))
    k.add(o, blob("42,121! 48,119 56,120 60,124! 59,130 60,136 61,142! 41,142! 43,134!", "#6e5138", stroke="#2c1d12", sw=.6), "".join(pen(p, "#2c1d12", .8) for p in ("46,122 46,132 45,141", "51,121 51,132 52,141", "56,122 56,132 57,141")), meadowlark())


@card("Houston Livestock Show and Rodeo", (91, 12.6, 208.3, 39.7), BLUE_HEAD, corner=(254.4, 12.8), tag=("BENEFITING YOUTH & SUPPORTING EDUCATION", 72.6, 226.4, 137.8, 6.8, "#111013", "narrow"), n=6, cx=184.4, number="#034491")
def houston_rodeo(k):
    t = "#d9c79a"
    boot = blob("29,71! 33,72.6 37.6,71! 38,77 37,80! 38,82 37.4,85! 34,85.6 33.6,83! 30,85.6 26,85.4! 26,83 30,81 31,78!", t, stroke=INK, sw=1) + pen("31,74 34,76.6 36,74", INK, .6) + pen("32,78 35,80", INK, .6)
    k.add(path("M29.6 54 H37 V60 H40 V54 H46.6 C47.6 60 47 66 45.6 71 H40 V65.6 H37 V71 H31.6 C29.6 66 29 60 29.6 54 Z", "#cf1f2e"), boot, g(boot, 76.6, 0, s=-1, sy=1))
    k.add(blob("29.6,52! 30.6,44 32,36 35.4,33! 37,34.6 38,36 39.4,34.6 41,33! 45,36 46,44 47,52!", t, stroke=INK, sw=1.1), path("M29.8 48.6 H46.6 V52.4 H29.4 Z", INK), "".join(line(x, 49.4, x, 51.6, t, .5) for x in (33, 35, 37, 39, 41, 43)), blob("15.6,46! 22,50 30,52 38,52.4 46,52 54,50 60.8,46.4! 61,50 54,53.6 46,55 38,55.4 30,55 22,53.6 15.8,49.6!", t, stroke=INK, sw=1.1))
    k.add(*(words(a, x0, x1, y, 5.6, "#111013", "copper") for a, x0, x1, y in (("HOUSTON", 20.4, 55, 97), ("LIVESTOCK", 18.6, 57.6, 105), ("SHOW &", 22, 53, 112.6), ("RODEO", 25, 51, 120.4))))


@card("In God We Trust", (85, 17, 218.7, 42.3), corner=None, tag=None)
def in_god_we_trust(k):
    w = "#eef2f5"
    m = "M40 35 H64 V56 L72 59 L82 58 L94 59 L104 62 L106 72 L108.6 80 L106 90 C98 95 88 101 84 108 C81 114 83 121 83.4 128 L77 128.6 C70 126 64 122 61 115 C58 108 54 100 47.6 96 C42 98 38 104 33 106 C27 102 24 94 18 87 C14 82 10 78 11.4 75 L40 75.6 Z"
    k.add(path(m, "#0c0c0e", stroke="#0c0c0e", sw=2, join="round"))
    k.add(path("M41.6 37 H48 V56 H41.6 Z M50.4 37 H54.4 L58 47 V37 H62.6 V56 H58.4 L54.8 46.6 V56 H50.4 Z", w))
    k.add(path("M58.6 60 C50 58 42 60 42 69 C42 79 50 80.6 59 79 V68.6 H51.6 V72.6 H53.6 V75 C50 75.6 48 73 48 69 C48 64.6 52 63.6 58.6 65.4 Z", w), path("M71 60 A10 10 0 1 0 71.1 60 Z M71 63.6 A6.2 6.2 0 1 1 70.9 63.6 Z", w), path("M83 60.6 H92 C100 61 104 65 104 70.4 C104 76 100 79.8 92 79.8 H83 Z M88.6 65 V75.4 H91.6 C95.6 75.4 97.6 73.6 97.6 70.2 C97.6 67 95.6 65 91.6 65 Z", w).replace("<path ", '<path fill-rule="evenodd" ', 1))
    k.add(path("M12.6 76.6 H18.6 L22 88 L24 77 H28 L31 90 L32.4 77 H37.6 L34.6 104 C31 103 29 100 28.6 97 L26.4 87.6 L24.6 95 C22 93 20 90 18.6 87 Z", w), path("M39.6 77 H46 V81 H42.6 V84 H45.8 V87.6 H42.2 V91.4 H46 V95 C42 95.4 39 97 36.6 99.4 Z", w), path("M46.6 80.6 L63 82 V86 H57.6 V101 C55 98 52.6 96 50.4 95 L51.6 85.4 H47 Z", w))
    k.add(path("M64.6 82 H72 C77 82 78.4 86 77 90 C76 93 74 94.6 72.6 95 L78.6 126 C74 125 70 122.6 68.6 119 L68 96 V112 C65 110 62.6 104 60.6 99 Z M69 86 V91 C73 91.6 74 86.4 69 86 Z", w).replace("<path ", '<path fill-rule="evenodd" ', 1), path("M79 82 H84 L84 101 C84 104.6 87.4 104 87.2 100.6 L86.8 82 H91.6 L91.4 98 C90 101 84 105 82.4 112 C81 106 79.4 104 79.2 99 Z", w), path("M100 84 C95 81 91.6 85 94 88.6 C95.6 91 98 91 96.6 93 C95.6 94 94 93 92.8 92 V96.6 C98 98.6 102.4 94.4 100.4 90 C99 87.4 96 87 97.4 85.6 C98.4 85 99.4 86 100.4 87 Z", w), path("M100.6 81 H107 L107.4 84.6 H105.6 L105 89 C104 90 102.6 91 101.6 91.6 L102.6 85 H100.6 Z", w))


@card("Insure Texas Kids", None, corner=(256.8, 12.8), tag=("Insure Texas Kids", 101.6, 228.6, 137.8, 10.6, "#c8202c", "hand"))
def insure_kids(k):
    bl, gr, lb = "#1d6cb4", "#0e8a3e", "#7ccbe6"
    b = rect(0, 0, 100, 150, "#ecd90e") + blob("0,76! 16,68 34,64 50,64 70,66 86,71 100,79! 100,150! 0,150!", gr, stroke=INK, sw=1) + blob("36,110! 26,120 14,128 8,120! 8,142! 24,138 36,126 46,114!", "#0a6430") + blob("72,115! 62,124 54,132 44,142! 60,142 68,130 78,117!", "#0a6430")
    b += "".join(star(x, y, r, lb, .42, rot=-90 + a) + star(x, y, r, "none", .42, rot=-90 + a, stroke="#1a74a0", sw=.8) for x, y, r, a in ((23, 28, 5.4, 10), (38, 28, 5.4, -8), (47, 38.6, 4.2, 6), (33.4, 44, 4.4, -6))) + blob("13,37! 7,42 6,50 11,56 19,57.4 26,52! 18,53 12,48 12,42!", lb, stroke="#1a74a0", sw=.9)
    sun = "#e06a1e"
    b += "".join(g(poly([(-2.4, -8), (2.4, -8), (0, -14.4)], sun, stroke="#a8480e", sw=.6), 80, 40, rotate=a) for a in range(0, 360, 45)) + circle(80, 40, 7.6, sun, stroke="#a8480e", sw=.7) + path("M80 40 C82 39 83 42 80 42.6 C76.6 43 75.6 38.6 79 36.8 C83 35 86 39 85 42.6 C83.6 46.6 77.6 47 75 43.6", "none", stroke="#a8480e", sw=1)
    b += "".join(pen(p, INK, .8) for p in ("52,53 55,51 57,53.4 60,51.4 62,53.6", "58,47.6 60,46 61.4,48 63.4,46 65.4,47", "59,55 61,53.6 63,55.6 65,54 67,55")) + "".join(pen(f"{x},{y} {x + 1},{y + 2}", "#0a5a2a", .8) for x0, y0 in ((57, 71), (51, 95), (8, 110), (88, 124)) for x, y in ((x0, y0), (x0 + 2.4, y0 + .4), (x0 + 5, y0)))
    b += blob("38,67! 34,64 35,57 41,55 47,57 49,64 45,70! 50,74 57,82 62,90! 58,92 52,87 47,84! 48,92 46,100 44,112! 41,114 40,106 38,97! 36,106 32,114 30,113! 30,104 32,94 31,86! 28,92 24,93 23,90! 26,80 32,73 38,70!", bl, stroke=INK, sw=1)
    b += blob("71,89! 69,82 74,79 80,81 80,88 77,91! 81,96 84,104 83,107! 79,104 78,102! 78,108 78,116 75,117! 74,112 73,108! 71,112 70,117 67,116! 67,108 68,101! 64,98 61,93 61,90! 65,91 68,92!", "#cf2030", stroke=INK, sw=1) + path("M73.6 100.6 C70 97 70 94.6 72 94 C73.4 93.8 74 95 74 95.6 C74.6 94.4 76 94 77 95 C78 97 76 99 73.6 100.6 Z", "none", stroke=INK, sw=.7)
    panel(k, 97, "none", b)
    k.add(words("TEXAS", 105.6, 221, 34.6, 23.6, "#c8202c", "serif"))


@card("Juneteenth", (91.6, 14.2, 209.3, 35.8), corner=(259.3, 14.2), tag=("JUNETEENTH", 91, 199.6, 138.8, 14, "#c8202c", "slab", dict(stroke=INK, sw=1)))
def juneteenth(k):
    n, r, cx, cy = "#25256c", "#c42029", 50, 76
    s12 = lambda q, i, **a: star(cx, cy, q, "none", i, points=12, **a)
    k.add(star(cx, cy, 37, "#eef1f5", .72, points=12), s12(37, .72, stroke=INK, sw=.9))
    k.add(clip(k, "M12 38 H88 V76 H12 Z", star(cx, cy, 30.4, n, .7, points=12)), clip(k, "M12 76 H88 V114 H12 Z", star(cx, cy, 30.4, r, .7, points=12)), star(cx, cy, 17.4, "#eef1f5", .42), g(flag_map(k, 44, 72.6, 12.6), 0, 0))
    k.add(words("CELEBRATE", 14.6, 86.4, 34.6, 8, n, "serif"), words("FREEDOM", 18, 81.6, 124.6, 8, n, "serif"))


def shield_k9(k, cx, y0, w, h, rim, face):
    d = lambda q: f"M{cx} {y0 + q} C{cx - w * .18:.1f} {y0 + h * .08 + q * .8:.1f} {cx - w * .36:.1f} {y0 + h * .11 + q * .7:.1f} {cx - w * .5 + q:.1f} {y0 + h * .115 + q * .7:.1f} C{cx - w * .5 + q:.1f} {y0 + h * .5:.1f} {cx - w * .4 + q * .9:.1f} {y0 + h * .83 - q * .2:.1f} {cx} {y0 + h - q * 1.2:.1f} C{cx + w * .4 - q * .9:.1f} {y0 + h * .83 - q * .2:.1f} {cx + w * .5 - q:.1f} {y0 + h * .5:.1f} {cx + w * .5 - q:.1f} {y0 + h * .115 + q * .7:.1f} C{cx + w * .36:.1f} {y0 + h * .11 + q * .7:.1f} {cx + w * .18:.1f} {y0 + h * .08 + q * .8:.1f} {cx} {y0 + q} Z"
    return path(d(0), INK) + path(d(1), rim) + path(d(6.4), INK) + path(d(7), face), d


@card("K9S4COPS", (93.6, 17.4, 207.3, 38), corner=(256.4, 17.4), tag=("SUPPORTING LAW ENFORCEMENT K9 UNITS", 71, 228, 134.6, 6.6, "#f0e6e4", "narrow"))
def k9s4cops(k):
    rim = k.lin([(0, "#7f97c4"), (.2, "#cdd8ea"), (.45, "#6c86b8"), (.75, "#aebad0"), (1, "#e4e8ee")], 0, 0, 1, 1)
    k.add(clip(k, "M7.6 18 Q7.6 11 16 11 H292 V124 H7.6 Z", path("M7 10 H88 C62 34 56 60 56 74 C56 96 66 112 92 126 H7 Z", "#17161a") + path("M88 10 C62 34 56 60 56 74 C56 96 66 112 92 126 H84 C60 110 53 92 53 74 C53 56 60 32 82 10 Z", "#8ea6d0")))
    band(k, "#8a1f24", 123.6)
    b, d = shield_k9(k, 49, 22.6, 70, 98.6, rim, "#9c1f24")
    k.add(b, words("K9", 27, 57, 53.4, 13.4, "#eef0f3", "black", stroke="#5a1216", sw=.8), words("s", 61.4, 73.6, 53.4, 15, "#eef0f3", "black", stroke="#5a1216", sw=.8), star(64, 41, 3, "#eef0f3"), words("4 COPS", 27, 73.4, 62.6, 7, "#eef0f3", "black", stroke="#5a1216", sw=.6))
    sil = k.lin([(0, "#9aa1ab"), (.5, "#e4e7eb"), (1, "#8d949e")])
    k.add(clip(k, d(7), blob("45,65! 47,69 48,74! 54,77 58,80 60,83! 65,86 66,88! 65,92 62,93! 56,94 51,95 49,97! 49,104 51,110 49,122! 40,122! 30,100 25,86 26,85! 34,84 40,80 42,76! 43,70!", sil)))


@card("K9S4KIDS", (80.7, 14, 219.3, 39.7), corner=(253.7, 14.4), tag=("SAFER SCHOOLS ONE K9 AT A TIME", 72, 228, 138.4, 5.6, "#8d1a26", "black"))
def k9s4kids(k):
    rim = k.lin([(0, "#2c4a94"), (.3, "#8ea6d8"), (.55, "#33539c"), (.8, "#a8badf"), (1, "#5a72a8")], 0, 0, 1, 1)
    b, d = shield_k9(k, 47, 29.6, 62, 87.6, rim, "#a31c22")
    k.add(b, clip(k, d(7), rect(10, 90, 80, 40, "#3a0c10", opacity=.6) + blob("54,68 60,62 68,66 66,72 70,76 62,78 58,82 52,78 46,80 48,72", "#1f6fc0")))
    k.add(words("K9", 28, 53.6, 59.4, 11, "#eef0f3", "black", stroke="#4a0c10", sw=.7), words("s", 56, 67, 59.4, 12.6, "#eef0f3", "black", stroke="#4a0c10", sw=.7), g(motifs.paw_print("#eef0f3"), 56, 44, .58), words("4KIDS", 26, 67, 72.6, 9.6, "#eef0f3", "hand", stroke="#4a0c10", sw=.5))
    k.add(g(ky_special.handprint("#d8262c"), 35, 85, 1.02, rotate=-14), g(ky_special.handprint("#ecd21e"), 53, 95, 1.05, rotate=14))


@card("Keep Texas Beautiful", (81.7, 15, 219, 40.3), corner=(256.4, 15), tag=("KEEP TEXAS BEAUTIFUL", 95.4, 218.4, 137.6, 9.8, "#b3202c", "narrow"), n=6, cx=184.4)
def keep_texas_beautiful(k):
    w = "#eef2f5"
    panel(k, 75.4, "#1b1a1d")
    k.add(words("Don't", 24, 53, 69.4, 11.6, w, "georgia"), words("mess with", 9.6, 69, 79.8, 10.4, w, "georgia"), words("Texas", 21.6, 55.4, 93.6, 11.6, w, "georgia"))


def kc():
    """The Knights' cross on a lozenge behind a star-topped shield, 82 wide centred on (52, 62)."""
    gd, n, rd, w = "#d9a21e", "#22306a", "#cc2a34", "#eef1f5"
    o = ""
    for sx, sy, c in ((-1, -1, gd), (1, -1, rd), (-1, 1, rd), (1, 1, gd)):
        o += g(poly([(3, -40), (3, -4), (41, -4)], gd, stroke=n, sw=1) + poly([(9, -24), (9, -10), (24, -10)], rd if sy == -1 and sx == 1 or sy == 1 and sx == -1 else w, stroke=n, sw=.8), 52, 62, sx, sy=-sy)
    o += path("M52 30.6 L57.6 40 H83 L70.4 53 V76 L52 91.6 L33.6 76 V53 L21 40 H46.4 Z", gd, stroke=n, sw=1.1, join="round") + path("M35.6 54 H68.4 V75 L52 88.6 L35.6 75 Z", n)
    o += words("K", 34.6, 43.4, 51.6, 8.6, n, "serif") + words("OF", 46, 57.6, 50.4, 4.8, n, "serif") + words("C", 60.4, 69.6, 51.6, 8.6, n, "serif")
    o += line(41, 62, 60, 81, w, 1.2) + line(62.6, 62, 44, 80, w, 1.2) + circle(63, 63, 2, "none", stroke=w, sw=.9) + path("M40.6 74 C41 80 46 82 49 79", "none", stroke=w, sw=1.1) + pen("40,65 43,61.6", w, 1.1)
    return o + "".join(rect(x, 65, 1.3, 18, w) for x in (49.4, 51.4, 53.4)) + rect(48.8, 68, 6.4, 1, n) + rect(48.8, 79, 6.4, 1, n) + rect(51.5, 57, 1, 9, w) + blob("52,58.6! 56,57 57.6,60 57,63.6! 54.6,62 52,62!", w) + blob("51.6,59! 48.6,60.4 51.6,62!", w)


@card("Knights of Columbus", (91, 14.3, 208.7, 41), BLUE_HEAD, corner=(254.8, 12.4), tag=("ONE NATION UNDER GOD", 71.6, 226, 137.6, 8.8, "#c8202c", "black"), number="#034491")
def knights(k):
    n = "#22306a"
    k.add(kc(), words("Knights of Columbus", 18, 90, 112, 7.4, n, "roman", weight="700"), words("Texas State Council", 21, 87.4, 121.6, 7.4, n, "roman", weight="700"))


@card("Make A Wish", (84.7, 13.7, 214.3, 39.3), corner=None, tag=("MAKE-A-WISH", 84.4, 224, 137.8, 10.6, "#1f4f9c", "sans", dict(ls=1)))
def make_a_wish(k):
    w = "#eaf0f8"
    panel(k, 78.8, "#1b4f9f", blob("6,124! 26,122 40,117 54,113 66,114 80,120! 80,146! 6,146!", "#86a9d8"))
    k.add("".join(star(x, y, r, w, .42, rot=-90 + a) for x, y, r, a in ((18.6, 14.6, 2.6, 0), (31.6, 18.4, 4, 10), (47.4, 16, 7.4, 6), (58.4, 27.4, 4, 0), (21.4, 34.6, 9, 14), (42.4, 36.6, 5, 0), (68.6, 39, 5.8, 8))))
    k.add(path("M41 51.6 C48 47 56 44 63 43 C56 45.6 48 48.6 41 51.6 Z", w, opacity=.85), words("Make-A-Wish", 14, 73, 74.4, 8, w, "georgia"), path("M42 74 C39 64 48 60 62 65", "none", stroke=w, sw=.7), star(62.4, 65, 1.6, w))
    k.add(circle(27.4, 90.6, 2.6, w), blob("24,95! 27.4,93.4 31,95! 32,102 32.4,108 31.4,109! 30.6,112 30.4,118 30.8,123.6! 25.4,123.6! 24.6,116 24,110! 22.6,108 22.8,100!", w))
    k.add(circle(40, 96, 2.1, w), blob("37.4,100! 40,98.8 43,99 46.6,94.4 48.4,92! 49,93 47,96.6 43.6,102.4! 43.6,108 44.4,114 45,121.6! 41.6,121.6! 41,114 40.4,110! 40,114 39.6,121.6! 36.4,121.6! 37,112 36.4,106!", w))


@card("March of Dimes", (104, 13.3, 223.6, 39.6), corner=(256.4, 13), tag=("march of dimes", 101.6, 222, 137, 11, "#8d68a8", "sans"))
def march_of_dimes(k):
    w = "#eaeff5"
    panel(k, 96.4, "#8a63a6")
    for d in ("M65.4 35.4 C58 23 42 23 34 34 C28 43 30 54 36 57", "M37 58 C47 64 56 62 63 52 C85 64 92 86 84 103 C77 118 60 125 42 121 C34 119 28 117 24.6 114.6", "M33 55 C16 62 10 82 15 97 C20 110 34 117 50 113 C64 109 74 98 72.6 86 C71 74 58 72 52 78.6 C46 82 37 78 31 93.6"):
        k.add(path(d, "none", stroke=w, sw=9.4, cap="round", join="round"))


@card("Marine Mammal Recovery", (105.6, 13.3, 224.4, 38.6), BLUE_HEAD, corner=(254.8, 13), tag=("PROTECT DOLPHINS", 104.8, 225, 137.8, 12, "#c8202c", "thin", dict(weight="700")), number="#034491")
def dolphins(k):
    sun = k.lin([(0, "#f4eda4"), (.45, "#ecd80f"), (1, "#e5a01c")])
    b = rect(0, 0, 100, 150, k.lin([(0, "#4f9fd2"), (.4, "#6db2dc"), (1, "#2f86c2")])) + circle(52, 104, 58, sun)
    b += words("Texas Marine Mammal", 10, 94.6, 32, 6.8, "#0f5a9a", "light") + words("Stranding Network", 16.4, 88, 42, 6.8, "#0f5a9a", "light")
    d, dk, lt = "#2f7fb6", "#10243a", "#dce8f0"
    b += blob("19,88! 17,92 11,94 10,99! 15,97 20,95! 20,99 23,101 25,98! 24,94 23,90!", d, stroke=dk, sw=.9) + blob("18,90! 24,78 34,68 48,61! 48,57 46,54 47,52! 53,53 58,57 61,60! 72,60 82,64 87,71! 91,74 94,78 92.4,80! 87,80.4 81,78 77,77! 70,78 62,77 52,78! 40,78 30,83 23,91!", d, stroke=dk, sw=1.1)
    b += blob("28,82! 38,74 52,71 66,71 76,73 82,74.4! 87,77.4 92.4,79.4! 87,80.2 81,78 77,77! 70,78 62,77 52,78! 40,78 32,81!", lt) + blob("56,76! 62,72 72,73 77,76! 72,79 64,80 57,79!", "#a9c4d6", stroke=dk, sw=.7) + circle(79.6, 71, 1, dk) + pen("83,75.6 87,77.4 92,78.8", dk, .6) + pen("26,79 38,69 54,64", "#8cc2e0", 1.6) + pen("30,78 42,70 58,67", "#e6d7b0", 1.6, opacity=.8)
    wv = lambda x, y, s: g(blob("0,10! 4,2 14,-2 24,1 26,6! 22,5 20,8! 18,6 15,10! 12,8 9,13! 4,12 0,16!", WHITE, stroke=dk, sw=.9) + pen("5,8 10,4 16,3", dk, .6) + pen("7,10 13,7 20,5", dk, .6), x, y, s)
    b += blob("0,122! 12,116 24,120 36,118 48,121 60,117 74,119 86,116 98,120! 98,150! 0,150!", "#1f6faa", stroke=dk, sw=.8) + "".join(pen(p, c, w) for p, c, w in (("8,122 24,126 42,123 60,127 80,123 98,126", "#9cd0ea", 1.6), ("8,128 26,132 46,129 66,133 98,130", dk, .9), ("8,133 30,136 52,133 74,138 98,134", "#e4f0f6", 1.6), ("8,138 34,141 60,138 98,140", dk, .8), ("8,119 22,122 40,120 58,124 78,119 98,122", dk, .8)))
    b += wv(8, 111, .9) + wv(31, 112, .92) + wv(60, 108, 1) + wv(52, 127, 1.1) + "".join(blob(f"{x},{y - 2}! {x + 1.4},{y + 1} {x},{y + 2} {x - 1.4},{y + 1}", c, stroke=dk, sw=.5) for x, y, c in ((26, 103, WHITE), (31, 105, "#6db2dc"), (37, 104, WHITE), (60, 105, WHITE), (66, 108, "#6db2dc"), (84, 103, WHITE), (91, 104, "#6db2dc"), (88, 110, WHITE), (93, 113, "#6db2dc")))
    panel(k, 97.6, "none", b)


@card("Master Gardener", (82.7, 14.9, 217.3, 40), corner=(254.4, 14.9), tag=("TEXAS MASTER GARDENER", 74, 226, 137.8, 11.4, "#1d2f6c", "thin"))
def master_gardener(k):
    n, gr = "#1d2f6c", "#9cc83c"
    k.add(g(arc_text("TEXAS", 66, 0, 13, n, span=30, family=SANS, weight="800"), 46, 132.6), words("MASTER", 11.6, 36, 84.6, 7, n, "thin", weight="700"), words("GARDENER", 48, 78.6, 84.6, 7, n, "thin", weight="700"), rect(8.6, 86.6, 73.4, 6.8, n), words("TEXAS A&M AGRILIFE EXTENSION", 11, 80, 91.6, 3.2, "#eef2f5", "sans", ls=.4))
    k.add(rect(9.6, 74.7, 30, .6, gr), rect(48, 74.7, 34, .6, gr), path("M13 74.6 C17 72 21 69 25 66 C21 70 18 73 15 74.6 Z M78 74.6 C74 72 70 68 65 65.6 C69 70 73 73 76 74.6 Z", gr), pen("43.4,70.6 43,78 40,88", gr, .8), "".join(blob(f"{x},{y - 1.6} {x + 1.9},{y} {x},{y + 1.6} {x - 1.9},{y}", n) for x, y in ((43.6, 71.6), (42, 74.6), (45, 75), (41, 78.4), (44.6, 78.8), (40.4, 82.4), (43.8, 82.8))))


@card("Mothers Against Drunk Driving", (105.6, 11, 225, 37), BLUE_HEAD, corner=(256.2, 11), tag=("Please Drive Sober", 73.6, 225, 136.8, 10.6, "#c8202c", "sans"), number="#034491")
def madd(k):
    b, r = "#0d5a9e", "#cf202a"
    k.add(path("M37 39.6 H62.4 L52 62 V84 C54 88 58 88.6 60 91 H39 C42 88.6 46 88 48.6 84 V62 Z", b), circle(50.8, 52.4, 2.4, "#dde3ec"))
    k.add(blob("20,65! 34,61.4 44,61! 56,58 70,54.6 78.6,54.4! 79,56.4 74,60.6! 72,59.4 71,62! 68,61 67,63.6! 64,62 63,65! 60,64 58,67! 50,69 46,70.6! 44,76 34,79 24,80.6! 21.6,76!", b), rect(23.6, 67.4, 3.6, 6.4, "#dde3ec", 1.4))
    k.add(path("M14.8 63.4 A34.8 34.8 0 1 0 84.4 63.4 A34.8 34.8 0 1 0 14.8 63.4 Z", "none", stroke=r, sw=6.6), line(25.6, 39, 74, 88, r, 6.2), words("MADD", 16.6, 78.6, 120.4, 14.4, b, "black", stroke=b, sw=.8))
