"""The rest of the Texas state sponsored plates, Texas - It's Like a Whole Other
Country through Texas Master Naturalist, but for the Parks & Wildlife ones in tx_wild.py."""

import math
import random

import sc
from insignia import arc_text
from kit import SANS, circle, g, line, path, poly, rect, star, text
from tx import INK, SHAPE, WHITE, band, blob, card, clip, flag_map, panel, pen, state, words
from tx_service import NUM

SHEET = "#dbe2ea"


def petal(x, y, a, ln, w, c, tip, edge, lobes=3, inner=None):
    """One notched daisy petal from (x, y) outward at angle a."""
    s = f"0,{-w * .2}! {ln * .5},{-w * .5} {ln * .84},{-w * .56} {ln * .97},{-w * .42}! "
    s += " ".join(f"{ln * (.86 if i % 2 else 1.02):.1f},{w * (-.42 + .84 * i / (2 * lobes - 2)):.1f}!" for i in range(1, 2 * lobes - 1))
    s += f" {ln * .84},{w * .56} {ln * .5},{w * .5} 0,{w * .2}!"
    o = blob(s, tip, stroke=edge, sw=.5) + blob(f"0,{-w * .2}! {ln * .4},{-w * .44} {ln * .66},{-w * .34} {ln * .74},0 {ln * .66},{w * .34} {ln * .4},{w * .44} 0,{w * .2}!", c)
    if inner:
        o += blob(f"0,{-w * .18}! {ln * .3},{-w * .36} {ln * .46},0 {ln * .3},{w * .36} 0,{w * .18}!", inner)
    return g(o + line(ln * .2, 0, round(ln * .8, 1), 0, edge, .35), round(x, 1), round(y, 1), rotate=round(a, 1))


def flower(cx, cy, r, ry, n, c, tip, edge, disk, core, w, turn=0, inner=None):
    """An Indian blanket seen at a slant: n petals round a dark disk."""
    o = "".join(petal(cx + r * .2 * math.cos(a), cy + r * .2 * ry * math.sin(a), math.degrees(math.atan2(math.sin(a) * ry, math.cos(a))), r * .82 * math.hypot(math.cos(a), ry * math.sin(a)), w, c, tip, edge, inner=inner)
                for a in sorted((math.radians(turn + 360 * i / n) for i in range(n)), key=math.sin))
    rnd = random.Random(int(cx * 7 + cy))
    o += path(f"M{cx - r * .34:.1f} {cy} A{r * .34:.1f} {r * .34 * ry:.1f} 0 1 1 {cx + r * .34:.1f} {cy} A{r * .34:.1f} {r * .34 * ry:.1f} 0 1 1 {cx - r * .34:.1f} {cy} Z", disk)
    for _ in range(46):
        a, q = rnd.uniform(0, 6.28), rnd.uniform(.04, .27) * r
        o += circle(round(cx + q * math.cos(a), 1), round(cy - r * .05 + q * ry * math.sin(a), 1), round(r * .024, 2), rnd.choice(core))
    return o


@card("Texas It's Like a Whole Other Country", (106.7, 12.3, 223, 38.6), "#064296", (254.4, 12.9), None, number=NUM)
def whole_other(k):
    band(k, "#b9202a", 121)
    k.add(words("It’s like a whole other country.", 70, 228.4, 136, 10.6, WHITE, "georgia", weight="400"))
    rnd, s = random.Random(4), .89
    tan = k.lin([(0, "#c98a2e"), (.35, "#dba63e"), (.6, "#e6c05a"), (1, "#c88a30")], 0, 0, .2, 1)
    spots = "".join(circle(round(rnd.uniform(0, 100), 1), round(rnd.uniform(0, 94), 1), round(rnd.uniform(.4, 1.7), 1), rnd.choice(("#8a5418", "#a86c22", "#f0d27a", "#7a4612")), opacity=.42) for _ in range(330))
    k.add(g(path(SHAPE, "#a9cfe8", stroke="#a9cfe8", sw=3, join="round"), 11.6, 34, s), g(path(SHAPE, "#2a1a12", stroke="#2a1a12", sw=4.4, join="round") + clip(k, SHAPE, rect(0, 0, 100, 95, tan) + spots), 8.8, 32.4, s))
    seam = "M31 3.6 H47 V20 L56 23 L70 27 L80 27 L88 26 L92.6 29 L93.6 41 L96 49 L93.6 57 L86 62 L74 71 L67.4 77 L66 84 L68 89 L60 86 L57 78 L50 71 L46 61 L41 56 L31 55 L26 61.6 L19 58 L15.6 50 L8 43.4 H31 Z"
    k.add(g(path(seam, "none", stroke="#3a2412", sw=2.2, join="round") + path(seam, "none", stroke="#fbf3df", sw=1.3, join="round").replace("<path ", '<path stroke-dasharray="2.6 1.6" ', 1), 8.8, 32.4, s))
    k.add(path("M38.6 57.6 H51 V61.6 H47.4 V79.6 H42 V61.6 H38.6 Z M50 63.6 H58.6 V67.2 H54.4 V69.4 H58 V73 H54.4 V76 H58.8 V79.6 H50 Z M59.6 63.6 H64.2 L65.6 67 L67 63.6 H71 L68 71 L71.6 79.6 H67 L65.2 75.2 L63.4 79.6 H59.2 L62.8 71 Z M73.4 63 H77 L81 79.6 H76.8 L76.2 76.4 H74 L73.4 79.6 H69.8 Z M74.4 73.2 H75.8 L75.1 68.6 Z M87.4 60 V64.8 C85.4 63.4 84.4 64 84.4 65.4 C84.4 67.6 88 69 88 74 C88 78.6 84.6 81.4 80.8 79.4 V74.8 C82.6 76.2 84 75.6 84 74 C84 71.6 80.4 70 80.4 65.6 C80.4 61 84 58.8 87.4 60 Z", "#1c1310").replace("<path", '<path fill-rule="evenodd"', 1))


def wheel(cx, cy, r, c, w=2.2):
    return circle(cx, cy, r, "none", stroke=c, sw=w) + "".join(line(cx, cy, round(cx + r * math.cos(a), 1), round(cy + r * math.sin(a), 1), c, .6) for a in (math.radians(15 + i * 30) for i in range(12))) + circle(cx, cy, 2, c)


@card("Texas Lions Camp", (108.7, 13.4, 226.8, 39.4), "#064a94", (263.4, 13.9), ("www.lionscamp.com", 108, 228.7, 136.6, 10, "#c8202c", "roman"), number=NUM)
def lions_camp(k):
    bl, k_, w, sk = "#064a96", "#141418", "#eef1f8", "#eef1f8"
    b = state(12.6, 53.6, 77.6, "#a9b4dc")
    for body, x0, x1, base, cap in (("TEXAS LIONS", 10, 96.6, 37, 10.4), ("CAMP", 34, 73, 50.4, 10.4)):
        b += words(body, x0, x1, base, cap, w, "impact", stroke=w, sw=1.8) + words(body, x0, x1, base, cap, "#c8323c", "impact")
    # the wheelchair and the pointing child
    b += wheel(27, 97, 12.4, k_, 1.8) + pen("23,68.6 31,68.6 35,72", k_, 2.6) + blob("30.6,70! 40,72! 44,91! 34,92!", k_) + pen("40,72 44,91 58,92", w, .8) + pen("58,82 60,96 62,105", k_, 2)
    b += blob("40,72! 46,69 51,72! 53,78 54,84! 60,86 62,92 61,104! 57,104 56,94! 48,93 43,90!", bl, stroke=k_, sw=1.2) + blob("47,86! 56,85 62,87 63,96 62,108! 58,108 57,96! 50,95!", k_) + pen("50,87 57,87.6 60,90", w, .7) + blob("57,107! 63,107 66,111! 62,113 57,111!", k_)
    b += blob("47,73! 53,71.6 57,67 60,61! 63,62.6 61,69 56,76 50,79!", k_) + pen("49,76 55,73 60,65", bl, 1.3) + blob("59.4,61.4! 58.6,58 60,56 61.4,54! 62,52.6 63,53 62.6,55.4! 64,56 64.4,59 62.6,62.4!", sk, stroke=k_, sw=.7)
    b += blob("41.6,62! 41,58 46,56.4 50,58.6 52,61.4! 52.4,63 53.4,65 52,66.6! 52,69 49,70 47,69.6! 44,71 41.4,67!", sk, stroke=k_, sw=.7) + blob("41,69! 38.6,63 40.6,57.4 46,56! 50,56 53,59 51.4,62! 48,61 46.4,62.4 46,65! 45,67 43.6,69.6!", k_) + circle(50, 63.6, .7, k_) + pen("49.6,67 51.8,66.6", k_, .6)
    b += pen("46,81.4 57,80.6 59.6,83", w, 1.6) + pen("46,83.4 57,82.4", k_, 1.2) + wheel(47.4, 102.4, 13.6, k_, 4) + circle(47.4, 102.4, 13.4, "none", stroke=w, sw=1.5) + pen("47,102 62,107 66,111", k_, 1.2)
    # the child on crutches
    b += pen("70,99 69.4,110 70.4,116", sk, 3) + pen("77,99 77.6,109 77,115", sk, 3) + pen("69,97 68.4,105 69,112", k_, .7) + pen("78.6,97 79.4,107 78.6,114", k_, .7) + "".join(pen(p, "#c8323c", 1.3) for p in ("68.6,104 72,104", "75.8,103 79.6,103", "68.8,110 72,110", "75.8,109 79.4,109")) + blob("66,115! 72,113.6 73,117 72,118.6! 66,118.6!", k_) + blob("75,114! 79,112.8 85,114 84.6,117! 80,118 75,117.6!", w, stroke=k_, sw=.8)
    b += blob("65.4,72! 71,68.6 77,69 79.4,74! 80,82 80.6,90 81,99! 74,101 68,100 65,98! 63.6,88 63.6,78!", k_) + blob("73,72! 77,74 78,80! 75,88 73,84!", "#c8323c") + "".join(circle(x, y, .45, w) for y in (92, 94.4, 97) for x in (67, 69.4, 71.8, 74.2, 76.6, 79)) + blob("76,74! 80,79 84,79.6! 89,77.4 91,78.6! 88,82 83,84 78,83!", k_) + blob("84,79.4! 87,76.6 91,76 92.4,77! 91,79.4 87,82.4 85,82.4!", sk, stroke=k_, sw=.5)
    b += blob("70,60! 75,57 78,60 78,63.4! 79.6,65.6 78.6,67 78,68! 77,70.6 74,70 72,69.6!", sk, stroke=k_, sw=.6) + blob("66,72! 65,62 66.6,55.6 72.6,54! 78,54 80,58 78.4,61.4! 75,59.4 73.4,61 73,65! 73,70 71.6,73 69,74!", k_) + pen("69,60 69,68", w, .8) + pen("71.4,57 70.6,61", w, .6) + circle(77, 63, .6, k_)
    b += pen("67,88 67.4,104 66,116", w, 1.4) + pen("80,82 78.6,100 78,119", k_, 3) + pen("80,82 78.6,100 78,118", w, 1.3) + pen("78,89 85,90", k_, 1.8)
    b += "".join(words(t, x0, x1, base, c, w, "hand", weight="400") for t, x0, x1, base, c in (("For", 13.4, 27, 116, 7), ("Special", 11.6, 42, 126, 7), ("Children", 10.4, 45, 137, 7), ("Since", 75, 96.4, 128.6, 6.4), ("1949", 75, 95, 137, 6.6)))
    panel(k, 100, bl, b)


def marble(k, d, box, seed=2):
    """Green-gold marble inside the outline d."""
    rnd = random.Random(seed)
    x0, y0, x1, y1 = box
    v = ""
    for _ in range(int((x1 - x0) * (y1 - y0) / 6)):
        x, y = rnd.uniform(x0, x1), rnd.uniform(y0, y1)
        v += pen(f"{x:.1f},{y:.1f} {x + rnd.uniform(-2, 2):.1f},{y + rnd.uniform(-2, 2):.1f} {x + rnd.uniform(-3, 3):.1f},{y + rnd.uniform(-3, 3):.1f}", rnd.choice(("#5f5a2c", "#c9c084", "#e0d9a8", "#7a7338")), .8, opacity=.8)
    return path(d, "#23210f", stroke="#23210f", sw=1.6) + clip(k, d, rect(x0, y0, x1 - x0, y1 - y0, "#a39a58") + v)


@card("Texas Masons", (89.3, 12, 209.3, 39.3), INK, (254.7, 13.6), None)
def masons(k):
    band(k, "#cf2128", 122.5)
    b, lt, dk = "#1f74b8", "#4a9ad8", "#0c4a80"
    k.add(words("TEXAS MASONS", 75.5, 225, 138, 11.4, WHITE, "sans"))
    sq = [(9, 74.6), (15, 69.4), (49.6, 103), (84.4, 69.4), (90.4, 74.6), (49.6, 115)]
    k.add(poly(sq, b, stroke=dk, sw=.8), pen("9.8,74.6! 15,70.2! 49.6,104! 84.4,70.2! 89.4,74.6!", lt, .8), line(49.6, 104, 49.6, 114, dk, .5))
    leg = [(42, 40), (49.6, 45), (40, 60), (38, 58.8), (24, 88.4), (15.6, 96), (17, 88), (26, 71)]
    k.add(poly(leg, b, stroke=dk, sw=.8), g(poly(leg, b, stroke=dk, sw=.8), 99.2, 0, -1, 1), pen("41.6,42! 27,71! 18,89!", lt, .8), pen("57.6,42! 72.2,71! 81.2,89!", lt, .8))
    k.add(marble(k, "M42.6 39.6 A7 7 0 1 1 56.6 39.6 A7 7 0 1 1 42.6 39.6 Z", (42, 32, 57, 47)))
    gd = "M56.4 64 L58 72.6 H56 C54.6 68 52.6 65.8 49.4 65.8 C44.4 65.8 41.4 69.8 41.4 77.6 C41.4 85.6 44.6 89.6 49 89.6 C51 89.6 52 89 53 88 V81.8 C53 80 52.6 79.8 50.4 79.6 V78 H61 V79.6 C59.2 79.8 58.8 80.2 58.8 82 V88.4 C56 90.6 53 91.6 49 91.6 C40.4 91.6 35 86 35 77.8 C35 69.6 40.6 63.8 48.6 63.8 C51.2 63.8 53 64.4 54.4 65.4 L55 64 Z"
    k.add(marble(k, gd, (34, 62, 62, 93), 5))


@card("Texas Medical Center", (96, 12, 204, 30.7), "#1e4e72", (256, 15.2), None)
def medical_center(k):
    t, gy = "#1d5070", "#454b52"
    band(k, t, 121)
    k.add(words("TEXAS MEDICAL CENTER", 73, 227, 135.2, 7.6, WHITE, "sans"), words("TMC", 8.6, 44.4, 54.4, 11.6, gy, "light", weight="300"))
    k.add("".join(line(50.4, a, 50.4, b, c, 1.6) for a, b, c in ((35.6, 39, "#3a6a8a"), (39.6, 46, "#2f9ad0"), (46.6, 49, "#3a6a8a"), (49.6, 57, "#2f9ad0"), (57.6, 61, "#3a6a8a"))))
    k.add(words("TEXAS", 56.8, 84.6, 42.8, 4.8, gy, "sans", weight="500"), words("MEDICAL", 56.8, 95, 50.6, 4.8, gy, "sans", weight="500"), words("CENTER", 56.8, 91, 58.4, 4.8, gy, "sans", weight="500"))
    k.add(path("M8 121 V98 H8 V83 H13.4 V74 H15.4 V69 H17 V65.4 H18 V69 H20 V74 H24.4 V69 H26 V65.4 H27 V69 H29 V74 H30.4 V90 H36.4 V81 H40.4 V74 H48 V97 H52 V95 H55 V93.4 H62 V95 H64.6 V97 H66 V121 Z M63 88 H72 V79.4 H77.6 V88 H78.4 V88 H80.4 V86.4 H82.6 V88 H84.6 V79.4 H86.6 L84.4 75 H95.4 L93.2 79.4 H95.6 V84 H100 V121 H64 V96 H63 Z", t),
          "".join(pen(p, SHEET, .7) for p in ("10,98! 10.4,98! 10.4,121!", "13.4,83! 13.4,121!", "40.6,81! 40.6,90! 42.6,90! 42.6,121!", "62.6,95! 66.4,97! 66.4,121!", "72.2,88! 72.2,121!", "78,88! 78,121!", "84.6,88! 84.6,121!", "95.6,84! 95.6,121!")))
    k.add(blob("57.6,81.4! 61,79.8 64,81 64.4,83! 62,84.2 59.6,83.8!", t), line(54, 80.6, 59, 81.8, t, .8), line(56, 79, 65, 79, t, .7), line(61, 79, 61, 80.6, t, .6), pen("59,85.2 64,85.2 65.4,84.6", t, .6), line(54, 79.4, 54.6, 82, t, .7))


@card("Texas Music", (81.3, 14.9, 218.3, 40), INK, None, ("TEXAS MUSIC", 100, 201.3, 137, 9, "#d23c34", "sans", dict(weight="800")))
def music(k):
    n = "#0e2f55"
    b = ""
    for y in (57, 77, 97):
        for s in (1, -1):
            b += g(rect(-32.4 if s > 0 else 24.4, -6.4, 9 if s > 0 else 8.4, 12.8, n, 2.4) + rect(-25 if s > 0 else 19, -1.4, 6, 2.8, n), 40, y)
    b += path("M16.6 33 H24 C31 32 32 25 40 25 C48 25 49 32 56 33 H63.4 L60 100 C59.6 108 55 108 54.4 118.6 H25.6 C25 108 20.4 108 20 100 Z", n) + rect(25.6, 122.8, 29, 20, n) + star(40, 43, 8.8, WHITE)
    ln = ""
    for x, y, x1 in ((27.4, 56, 37.6), (26.6, 77, 34.6), (26.2, 97, 31.4)):
        for s in (1, -1):
            f = lambda v: 40 + (v - 40) * s
            ln += pen(f"{f(x + 3)},{y} {f((x + x1) / 2 + 2.6)},{y + 14} {f(x1)},{max(y + 34, 118)} {f(x1)},142", SHEET, 1.3) + circle(f(x), y, 3.4, n, stroke=SHEET, sw=1.6)
    panel(k, 77.4, "#d23c36", b + ln)


@card("Texas Our Texas", (80.3, 11.6, 219.3, 37.3), INK, (253.7, 14.4), ("TEXAS, OUR TEXAS", 79, 222, 137.4, 8.8, "#a5182a", "black", dict(ls=.6)))
def our_texas(k):
    r, cr, n = "#b01f2c", "#d6c793", "#25305e"
    m = rect(0, 40, 100, 90, cr) + rect(10, 50, 80, 21.4, r) + rect(10, 99, 80, 22, r) + "".join(pen(f"13,{78 + i * 3.2} 24,{76 + i * 3.4} 40,{83 + i * 2.8} 60,{84 + i * 2.4} 80,{76 + i * 3}", r, .6) for i in range(5))
    k.add(circle(46, 83, 32, r), circle(46, 83, 30.6, cr), clip(k, "M16 83 A30 30 0 1 1 76 83 A30 30 0 1 1 16 83 Z", m), circle(46, 83, 29.8, "none", stroke=r, sw=.9))
    k.add(words("100 YEARS", 29, 64, 68.6, 6.4, cr, "narrow"), words("STATE SONG", 32, 60, 108.6, 4.6, cr, "narrow"))
    k.add(g(clip(k, SHAPE, rect(-2, -2, 104, 98, cr) + rect(-2, -2, 54, 98, n) + rect(52, 47, 50, 48, r)) + path(SHAPE, "none", stroke=n, sw=2.4) + star(38, 48, 11.6, cr), 28, 69, .33), text(53, 82.4, "1924", 4.2, n, "800", SANS, fit=9), text(53, 88.4, "2024", 4.2, cr, "800", SANS, fit=9))
    k.add("".join(g(path("M-3.4 5 V-5 L4 -7 V3", "none", stroke=r, sw=1.3) + path("M-3.4 -5 L4 -7 V-4.6 L-3.4 -2.6 Z", r) + g(circle(0, 0, 2.2, r), -5, 5.4, 1.1, .8) + g(circle(0, 0, 2.2, r), 2.4, 3.4, 1.1, .8), x, y, s) for x, y, s in ((22, 84.6, .72), (68.4, 79.6, .9))))


@card("Texas Reads", (106, 14, 222, 40), "#064a94", (254.3, 14), ("Libraries - License To Read", 100, 227, 136, 9.4, "#c8202c", "roman", dict(weight="700")), number=NUM)
def reads(k):
    w, y = SHEET, "#e2de12"
    b = blob("0,28.6! 14,28.6 28,32 40,38! 48,42 52.6,46 52,54! 51,62 58,63 70,62 84,62 98,65! 98,122! 84,117 70,120 58,118! 50,116 48,110 49.4,102! 50,96 42,91 32,87! 22,84 12,84.6 0,84.6!", w)
    b += blob("0,30.4! 14,30.4 27,32 40.6,38! 40.6,91! 30,85 16,83 0,82.8!", "#0f55a0") + blob("41,65! 48,68 50.6,73 49.6,79! 48,87 54,90 64,90 78,90 90,91 98,95.6! 98,120.6! 88,116 76,117 64,116.4! 52,115 50,110 51.6,102! 50,96 45,93 41,91!", "#bf1a20") + star(23.6, 60, 13.2, w, rot=-10)
    b += "".join(star(x, yy, r, w, rot=a) for x, yy, r, a in ((21.6, 19, 4.4, -10), (30.6, 26.6, 3, 10), (41.8, 20.6, 4.6, 6), (82.8, 19.6, 3.2, 0), (73.6, 49.8, 4.4, 8), (89.6, 58, 3.2, 0), (19, 94.4, 2.6, -6), (26.6, 103.2, 2.6, 6), (40, 105.2, 4.3, 8), (71, 125, 3, 0), (43.8, 131, 3.2, 6), (25.2, 133, 4.4, -8), (79.4, 131.4, 2.8, 0), (90.6, 129.8, 3.4, 8)))
    b += words("TEXAS", 55, 90, 41.6, 12.4, "#8a8a00", "hand", weight="800") + words("TEXAS", 54.6, 89.6, 41, 12.4, y, "hand", weight="800") + words("READS", 9.4, 45, 126.4, 13, "#8a8a00", "hand", weight="800") + words("READS", 9, 44.6, 125.8, 13, y, "hand", weight="800")
    panel(k, 97.6, "#17171a", b)


@card("Texas Realtor Association", (82, 12.4, 217, 37.7), INK, (254, 14.9), ("Working for You", 101.6, 198, 136.4, 8.4, "#0a2444", "roman", dict(weight="700", style="italic")), cx=184.4)
def realtors(k):
    n, r = "#0a2242", "#a81c2c"
    b = rect(0, 0, 80, 32.6, r) + rect(0, 119, 80, 30, n) + path("M14 39 H36 L33.4 48 H14 Z M22.4 49.6 L30 55 L27 68 L36.6 61 L42 64 V77.6 H22.4 Z", n)
    b += path("M38.4 39 H50 C57 39 60 44 60 50.4 C60 57 57 60 54 62 L60 77.6 H50 L44 57 L54.4 48.4 H42.4 Z", r) + words("TEXAS", 22.6, 62, 94.6, 13, r, "narrow", weight="700") + words("REALTORS", 11, 73, 109, 13, r, "narrow", weight="700")
    panel(k, 76.6, "#c3cfd0", b)
    k.add(star(85.4, 133, 5.4, r), star(215.6, 133, 5.4, r))


@card("Texas Urban Forestry Council", (105, 12.6, 221.5, 38), "#064a94", (254.3, 12.6), ("TEXAS TREES", 71, 226, 138, 14, "#b01f2c", "roman"), number=NUM)
def urban_forestry(k):
    rnd = random.Random(12)
    tr, td, tl = "#8a6a4c", "#4a3626", "#b89a78"
    k.add(state(7, 23.4, 89.4, "#3f9fd8"), blob("21,116! 34,110 50,110 66,111 86,116.6! 70,118.6 40,119!", "#6f9a34"), blob("21,116! 40,119 70,118.6 86,116.6! 60,117 40,117!", "#4a7a24"))
    k.add(blob("44,112.4! 49,108 50,98 49,86! 44,78 40,74! 46,76 50,80 51,72! 50,62 48,54! 54,58 55,68 56,76! 60,72 64,66! 65,72 60,80 58,88! 58,100 60,109 66,113! 60,112 56,113.6 52,111.6!", tr, stroke=td, sw=.5), pen("53,82 52.4,96 52,110", td, .8), pen("55.6,84 55.6,98 57,108", tl, 1), pen("51,88 50.6,100 48,110", tl, .8), pen("50,88 38,84 26,86", tr, 1.8), pen("57,87 68,92 78,90", tr, 1.8))
    dk, md, lt = "#39492a", "#5a6e3a", "#8a9a5c"
    k.add(blob("52,20! 60,21 66,25 70,30 77,33 80,39 86,46 84,52 89,58 87,64 93,70 90,76 92,84 87,90 88,96 80,99 70,97 64,92 60,88! 62,82 56,78 50,80 44,78 42,84! 40,90 32,93 26,92 22,98 13,97 9,92 12,86 11,80 18,76 15,68 12,62 18,56 24,52 25,46 27,40 33,35 34,29 41,26 45,21!", "#46582f"))
    mass = ((50, 34, 20, 13), (36, 48, 14, 12), (68, 46, 15, 13), (27, 64, 15, 12), (77, 66, 14, 12), (50, 60, 20, 13), (20, 84, 10, 11), (82, 84, 9, 11), (33, 82, 9, 9), (70, 86, 11, 9), (46, 46, 20, 13))
    for i in range(1700):
        cx, cy, rx, ry = mass[i % len(mass)]
        a, q = rnd.uniform(0, 6.28), rnd.random() ** .5
        x, y = cx + rx * q * math.cos(a), cy + ry * q * math.sin(a)
        c = dk if i < 500 else rnd.choice((md, md, lt, dk, "#6f8048"))
        t = rnd.uniform(0, 3.14)
        k.add(path(f"M{x:.1f} {y:.1f} q{1.6 * math.cos(t) - math.sin(t):.1f} {1.6 * math.sin(t) + math.cos(t):.1f} {3.4 * math.cos(t):.1f} {3.4 * math.sin(t):.1f} q{-1.6 * math.cos(t) + math.sin(t):.1f} {-1.6 * math.sin(t) - math.cos(t):.1f} {-3.4 * math.cos(t):.1f} {-3.4 * math.sin(t):.1f}Z", c))
    k.add(blob("51,86! 51,76 50,68 47,60! 52,66 53,72 54,66 56,56! 57,66 56,72 62,66 68,62! 62,70 58,78 58,88!", tr, opacity=.85), pen("50,84 42,78 34,74", tr, 1.1, opacity=.8), pen("58,84 66,80 74,78", tr, 1.1, opacity=.8), pen("54,84 53,74", td, .7, opacity=.7))


@card("Texas Wildflowers", (80.6, 13.6, 218.3, 38.6), INK, (255.3, 13.3), ("WILDFLOWERS", 89.7, 211, 136.2, 10, INK, "black"))
def wildflowers(k):
    kk, gr, gd = "#14110f", "#7fae3a", "#3f7a2c"
    # bluebonnet
    bl, bm, bw = "#1a5c9e", "#3a94cc", "#dbe9f4"
    k.add(blob("62,44! 68,42 70,60 66,84! 60,84 62,64!", gd))
    def banner(c, lt):
        return blob("0,1! -2,-3 -6,-7 -6.4,-11! -4,-13.4 -1.4,-12 0,-10! 1.4,-12 4,-13.4 6.4,-11! 6,-7 2,-3 0,1!", c, stroke=kk, sw=.7) + blob("-.6,-3! -3.6,-7 -4.6,-10! -2.6,-11.4 -1,-9!", lt) + blob("1,-4! 2.6,-8 4.6,-10.4! 4,-7 2.4,-4!", lt) + blob("-3,-1! 0,-3 3,-1! 2.4,3.6 0,5! -2.4,3.6!", c, stroke=kk, sw=.6) + pen("-1.6,1 0,-.4 1.6,1", kk, .5)
    for x, y, a, s, c in ((78, 38, 24, .5, bw), (74, 40, -4, .56, bw), (69, 45, -26, .6, bw), (80, 44, 36, .58, bw), (75, 47, 6, .68, bw), (67, 52, -34, .7, bm), (81, 52, 48, .68, bm), (74, 55, 6, .74, bm), (58, 53, -30, .72, bm), (64, 60, -40, .84, bl), (81, 61, 58, .8, bl), (73, 64, 12, .86, bl), (56, 66, -50, .9, bl), (80, 71, 70, .86, bl), (66, 72, -14, .9, bl), (75, 78, 50, .84, bl), (58, 77, -60, .84, bl)):
        k.add(g(banner(c, bw if c != bw else "#7ab4dc"), x, y, s, rotate=a))
    k.add("".join(blob(p, WHITE, stroke=kk, sw=.5) for p in ("64,56! 66,54 67.6,56 66,58.4!", "73,60! 75,58.4 76.4,60.4 74.6,62!", "66,67! 68,65.6 69.4,67.6 67.6,69.4!")))
    # Indian paintbrush
    o1, o2 = "#c8431a", "#e8742a"
    k.add(blob("36,62! 40,62 42,78 45,96! 38,96 37,80!", gr, stroke=kk, sw=.6), blob("37,84! 26,88 20,96! 30,94 38,92!", gr, stroke=kk, sw=.6), blob("42,80! 52,74 62,75! 54,82 44,88!", gr, stroke=kk, sw=.6), blob("40,70! 30,66 22,70! 30,74 39,76!", gr, stroke=kk, sw=.6))
    for x, y, a, ln, w in ((31, 56, -36, 17, 8), (43, 55, 34, 15, 8), (28, 62, -58, 15, 7.4), (47, 62, 58, 15, 7.6), (33, 52, -20, 17, 8), (42, 50, 14, 17, 8), (37, 48, -8, 18, 7.6), (29, 70, -78, 13, 6.6), (49, 70, 74, 14, 7), (38, 58, 0, 15, 8), (33, 63, -28, 12, 7), (44, 64, 30, 12, 7)):
        k.add(g(blob(f"0,0! {w * .5},{-ln * .4} {w * .42},{-ln * .8} 0,{-ln}! {-w * .42},{-ln * .8} {-w * .5},{-ln * .4}", o1, stroke=kk, sw=.7) + blob(f"0,{-ln * .3}! {w * .24},{-ln * .6} 0,{-ln * .86}! {-w * .2},{-ln * .6}", o2) + line(0, -1, 0, round(-ln * .5, 1), kk, .5), x, y, rotate=a))
    k.add("".join(pen(p, c, 1) for p, c in (("38,66 38,60 36,55", gr), ("40,66 41,60 43,56", gr), ("37,72 33,66 31,62", gr), ("41,72 45,67 48,65", gr))))
    # pink evening primrose
    pk, pd = "#dcc2e2", "#a98ab8"
    for a in (-100, -14, 70, 158):
        k.add(g(blob("0,0! 6,-9 14,-12 20,-8! 22,-2 21,5 17,10! 10,11 5,7!", pk, stroke=kk, sw=.7) + "".join(pen(f"3,{y * .2:.1f} 10,{y * .6:.1f} 18,{y}", pd, .45) for y in (-7, -3, 1, 5, 8)), 65, 95, rotate=a))
    k.add(circle(65, 95, 4, "#dfe26a"), "".join(line(65, 95, round(65 + 6.6 * math.cos(a), 1), round(95 + 6 * math.sin(a), 1), "#8a8a1c", .7) + circle(round(65 + 6.6 * math.cos(a), 1), round(95 + 6 * math.sin(a), 1), .8, "#f0e83a", stroke=kk, sw=.3) for a in (i * .785 for i in range(8))))
    # firewheel
    k.add(flower(39, 111, 28, .62, 15, "#d2601c", "#f0dc1e", kk, "#4a1a0c", ("#e8d42a", "#141008", "#c98a1c"), 10.4, 8, "#a83a14"))


@card("United We Stand", (105, 12.9, 223, 38.5), "#064a94", (256.4, 12.6), None, number=NUM)
def united_we_stand(k):
    r, b = "#c8323c", "#0a4a92"
    k.add(path("M8 32 V18 Q8 8 18 8 H85 Q95 8 95 18 V32 Z", r), rect(8, 33.6, 87, 1.6, r), rect(8, 114.6, 87, 1.4, b), path("M8 117.4 H95 V131 Q95 141 85 141 H18 Q8 141 8 131 Z", b), "".join(star(x, y, 5, SHEET) for x in (17.4, 49.8, 82) for y in (25.6, 125)))
    k.add(g(sc.us_flag(0, 0, 36, 21, 2.4), 9.4, 62, rotate=6), line(8.6, 58, 16, 98, "#a88a3a", 1.6), circle(8.4, 57, 1.3, "#c9a84a"))
    for big, rest, x0, x1, x2, base, cap, small in (("U", "NITED", 10, 28.6, 92, 60.6, 24, 18.6), ("W", "E", 46.6, 69, 79.4, 90, 24, 18.6), ("S", "TAND", 16, 27.6, 86, 113, 24.4, 18.6)):
        k.add(words(big, x0, x1, base, cap, "#17161a", "roman", weight="400"), words(rest, x1 + .4, x2, base, small, "#17161a", "roman", weight="400"))


@card("YMCA", (106, 11, 223, 37), "#064a94", (254.7, 11), None, number=NUM)
def ymca(k):
    r = "#d01820"
    panel(k, 96, r, path("M21 31 H39.6 L61.6 64 V96 H43 V68 Z M43.4 31 H82.4 L63.6 64 Z", SHEET) + path("M56.4 38.4 H70 L63.2 50 Z", r) + words("YMCA", 18, 86, 118, 14.6, SHEET, "roman", weight="700"))
    k.add(rect(71.3, 121.5, 158.4, 16.6, "#1d5fa8", 2.4), rect(72.6, 122.8, 155.8, 14, "#dfe9f2", 1.6), words("SPIRIT • MIND • BODY", 75, 226, 135.8, 12.4, "#1d5fa8", "roman", weight="700"))


@card("Young Lawyers", (93, 14.6, 209, 40), "#064e96", (254.3, 15), ("And Justice For All", 80.6, 222, 136.4, 11, "#b01f2c", "sans", dict(weight="600")), number=NUM)
def young_lawyers(k):
    b, sh, r = "#0a509a", "#8ab6da", "#b51c26"
    k.add(path("M88 37 L69 69 L98 100 L59 93.6 L40 129 L37 122 L58 90 L95 94 L68 67 L85 31 Z M8 83 L31 86 V92 L8 88 Z", sh))
    k.add(path("M21 21 L47 69 L56 89 L38 123.6 L33 92.6 L45.6 94 L33 82 L40.6 65.6 L24 74 L16.4 65.6 L27.4 60 Z M8 71 L11.4 68 L13.4 79.4 L8 82 Z", b), path("M47 69 L72 57.4 L68 67 L95.6 94.6 L56.4 89 Z", r), path("M21 21 L50 49 L85 31 L72 57.4 L47 69 Z", SHEET), pen("21,21! 50,49! 85,31! 72.6,57!", b, .6))


@card("Big Bend Fossil", (82.7, 12, 217.3, 37), INK, (249.6, 12), ("BIG BEND NATIONAL PARK", 70, 229, 134.4, 7.8, INK, "black"), n=6, cx=186)
def big_bend_fossil(k):
    k.add(rect(8, 43.4, 71, 79.6, "#050505"))
    w = SHEET
    tth = "".join(f"{31 + i * 3.3:.1f},{77.4 - (i - 6) ** 2 * .02 - max(0, i - 8) * 1.1:.1f}! {32.4 + i * 3.3:.1f},{(80.6 if i % 2 else 82) - max(0, i - 8) * 1.2:.1f}! " for i in range(13))
    k.add(clip(k, "M8 43.4 H79 V123 H8 Z", blob("0,40! 14,43.6 24,47 36,48.4 46,50 56,51 66,55 73,61 76,67! 76,71 74.6,73 73.6,65.4! " + " ".join(reversed(tth.split())) + " 30,75.6! 22,73.4 14,75.6 8,77.4! 0,77!", w)
               + blob("0,82! 12,83.6 24,88 33,93 38,97! 40,99 41,102! 43,99.6! 44.6,103! 46.6,100.4! 48.4,103.4! 50.4,101! 52,103.6! 54,101! 56,103.6! 58,100.6! 60,103! 61.6,100! 63.6,102.6! 65,99.6! 66.6,103! 69,103 69,107! 66,113 61,115 54,113! 40,110 24,106 0,107!", w)))
    k.add("".join(blob(p, "#050505") for p in ("8,52! 12,51.6 17,56! 18,60 14,63! 14,66 10,67! 8,67!", "22,56! 28,53 38,54.6 43,58! 45,64 41,69 34,70! 26,70 21,64!", "46,63! 48,60.6 51.6,60.4 53,62.4! 52,66 48,66.4!", "60,57! 66,56.6 71,61 71.4,64! 67,63.4 62,60.6!", "8,98! 13,97.6 16,100! 14,102.4 9,101!")))


@card("Houston Astros", (82, 14.9, 219, 40), "#0a2450", (256.4, 15), None)
def astros(k):
    n, o = "#0c2450", "#d9742a"
    band(k, n, 122.6)
    k.add(words("LET’S GO ASTROS", 84.3, 214.7, 137.6, 11.4, WHITE, "slab"))
    k.add(circle(47, 77, 35, n), circle(47, 77, 33, "none", stroke=o, sw=1.3), circle(47, 77, 21, "none", stroke=o, sw=1.3), arc_text("HOUSTON", 23.6, 0, 8.4, WHITE, span=112, family=SANS, cx=47, cy=77), arc_text("ASTROS", 23.8, 180, 8.4, WHITE, span=84, family=SANS, inside=True, cx=47, cy=77))
    k.add(star(47, 78, 20.6, o, .4), path("M47 57.4 V77 L55.2 71.6 Z M66.6 71.6 L47 78 L53 83.6 Z M59 94.6 L47 78 L47 86.6 Z M35 94.6 L47 78 L41 79 Z M27.4 71.6 L47 78 L42.6 71.6 Z", "#b45a1c", opacity=.7), path("M36 67.4 H46 V71.6 H44 V75 H50 V71.6 H48 V67.4 H58.4 V71.6 H56 V84.4 H58.4 V88.6 H48 V84.4 H50 V80 H44 V84.4 H46 V88.6 H36 V84.4 H38 V71.6 H36 Z", WHITE, stroke=n, sw=.7))


def worker_bee():
    """A honeybee flying left with folded legs, about 20 wide, round its middle."""
    bd, st, dk = "#c98a3a", "#3a2412", "#2a1a10"
    o = blob("0,-3! 5,-8 11,-9.6 13,-8! 10,-3 5,-1!", "#cbb99a", stroke="#6a5a48", sw=.4, opacity=.85) + blob("0,-3! 1,-9 5,-12 7,-11.6! 6,-6 3,-2!", "#d6c8ae", stroke="#6a5a48", sw=.4, opacity=.85) + pen("2,-3 7,-7 12,-8.4", "#6a5a48", .35)
    o += "".join(pen(p, dk, .9) for p in ("-3,2 -5,5 -4,8", "0,3 -1,7 1,9", "2,3 4,7 3,10"))
    o += blob("1,-3! 6,-4 11,-1 13,3! 9,5 4,4 1,2!", bd, stroke=dk, sw=.4) + "".join(pen(p, st, 1.2) for p in ("4.4,-3 4,0 4.6,3.6", "7.4,-2.4 7,1 7.6,4", "10.4,-.6 10,2 10.4,4")) + circle(-1, -.6, 3.6, "#b07a34", stroke=dk, sw=.4) + circle(-1.4, -1.4, 2, "#d9ae62") + circle(-5.6, .2, 2.4, "#4a3018", stroke=dk, sw=.4) + circle(-6.4, -.2, .9, "#0d0a08")
    return o + pen("-7,-1.6 -9.4,-2.6 -10.6,-1.4", dk, .5) + pen("-7,-1 -9.6,-.8 -10.4,.6", dk, .5)


@card("Love Honey Bees", (81.7, 12, 219, 37), INK, lambda k: g(clip(k, SHAPE, rect(0, 0, 100, 95, "#d99a1e") + "".join(poly([(round(x + 5.2 * math.cos(math.radians(30 + a)), 1), round(y + 5.2 * math.sin(math.radians(30 + a)), 1)) for a in range(0, 360, 60)], "#f2c23a", stroke="#a86a0c", sw=1) for q in range(12) for x in range(int(5 * (q % 2)), 104, 10) for y in (q * 8.6,))) + path(SHAPE, "none", stroke="#a86a0c", sw=2), 251.5, 12, .32), None, n=6, cx=186)
def honey_bees(k):
    c, tip, inn, ed = "#d8405a", "#f2d81e", "#b01f3a", "#a83a2a"
    core = ("#c97a2a", "#e0a03a", "#8a2a1c")
    k.add(words("LOVE HONEY BEES", 86, 216.6, 139, 13, "#e8b42a", "narrow", stroke="#8a4a10", sw=.8, weight="700"))
    k.add(clip(k, "M7.6 10 H110 V142.4 H18 Q7.6 142.4 7.6 132 Z", pen("35,74 24,104 8,132", "#8a6a3a", 1.8) + pen("38,130 34,142", "#7a7a3a", 2.4) + flower(12, 141, 18, .8, 11, c, tip, ed, "#6a1420", core, 8, 4)
               + g(flower(0, 0, 36, .56, 13, c, tip, ed, "#5a0f1c", core, 13.6, 6, inn), 43, 56, rotate=30) + g(flower(0, 0, 32, .5, 9, c, tip, ed, "#5a0f1c", core, 12, 10, inn), 42, 117, rotate=16)))
    k.add(g(worker_bee(), 39, 23, .98, rotate=-6), g(worker_bee(), 62, 97, 1, rotate=12))


@card("Olympic Committee", (93.3, 13.7, 201, 39.3), "#06367e", (243.5, 14.3), ("OLYMPIC SPIRIT", 81.7, 210, 136.8, 11, "#b01f2c", "roman", dict(weight="700")))
def olympic(k):
    cols = ((32.4, 70, "#2a2f8a"), (43.6, 80, "#d4b818"), (55.4, 70, "#2e2f36"), (67, 80, "#1f8a4c"), (78.6, 70, "#c8202c"))
    k.add("".join(words(c, x, x + 11.6, 56.6, 13.4, "#c8202c", "slab", stroke="#c8202c", sw=.8) for c, x in (("U", 26), ("S", 50), ("A", 72.6))))
    k.add("".join(circle(x, y, 10, "none", stroke=SHEET, sw=3.2) + circle(x, y, 10, "none", stroke=c, sw=2.1) for x, y, c in cols))
    # the links that pass back over the lower rings
    k.add("".join(path(f"M{x + 10 * math.cos(math.radians(a)):.1f} {y + 10 * math.sin(math.radians(a)):.1f} A10 10 0 0 1 {x + 10 * math.cos(math.radians(b)):.1f} {y + 10 * math.sin(math.radians(b)):.1f}", "none", stroke=SHEET, sw=3.2) + path(f"M{x + 10 * math.cos(math.radians(a - 4)):.1f} {y + 10 * math.sin(math.radians(a - 4)):.1f} A10 10 0 0 1 {x + 10 * math.cos(math.radians(b + 4)):.1f} {y + 10 * math.sin(math.radians(b + 4)):.1f}", "none", stroke=c, sw=2.1) for x, y, c, a, b in ((32.4, 70, "#2a2f8a", -14, 26), (55.4, 70, "#2e2f36", -14, 26), (55.4, 70, "#2e2f36", 70, 116), (78.6, 70, "#c8202c", 70, 116))))
    k.add(words("36 USC 380", 46.6, 63.6, 102.4, 2.4, "#4a5a7a", "light"), words("UNITED STATES OLYMPIC COMMITTEE", 31, 80.4, 107.6, 2.2, "#4a5a7a", "light"))


def so_people(c):
    """A ring of simple figures with raised arms, 42 across round the origin."""
    o = circle(0, -3.6, 3.1, c) + path("M-3 18 V6.6 L-13 1 M-1.2 18 V7 M3 18 V6.6 L13 1 M1.2 18 V7", "none", stroke=c, sw=2) + "".join(pen(p, c, w) for p, w in (("-4,8.4 -11,5.6 -17.6,-1", 1.9), ("-4.4,11 -12,9.6 -18,5", 1.8), ("4,8.4 11,5.6 17.6,-1", 1.9), ("4.4,11 12,9.6 18,5", 1.8)))
    for x, y, a in ((-10.4, -17.6, -4), (10.4, -17.6, 4), (-18.6, -7.6, -22), (18.6, -7.6, 22)):
        o += g(circle(0, -3, 1.7, c) + pen("-8,2.6 -4,-.4 -1.6,1 -1.4,9", c, 1.3) + pen("8,2.6 4,-.4 1.6,1 1.4,9", c, 1.3) + pen("-7.6,5.4 -4,2.4 -1.6,3.6", c, 1) + pen("7.6,5.4 4,2.4 1.6,3.6", c, 1), x, y, .95, rotate=a)
    return o


@card("Special Olympics", (105, 12.6, 226, 39), "#064296", (256.7, 12.3), None, number=NUM)
def special_olympics(k):
    b, r = "#0a4596", "#cc1a20"
    k.add(path("M18 7.6 H49.6 V142.4 H18 Q7.6 142.4 7.6 132 V18 Q7.6 7.6 18 7.6 Z", b), path("M49.6 72 H94.4 V142.4 H49.6 Z", r), line(95.6, 7.6, 95.6, 142.4, b, 1.1))
    k.add(clip(k, "M7.6 20 H94.4 V120 H7.6 Z", g(path(SHAPE, b, stroke=b, sw=5, join="round"), 9.2, 32, .82) + g(path(SHAPE, SHEET, stroke=SHEET, sw=1.4, join="round"), 7.4, 31, .82)))
    k.add(g(so_people(b), 51.6, 70, .98), g(so_people(r), 275, 129, .42))
    k.add(words("Special Olympics Texas", 74, 225, 136.4, 9.4, WHITE, "sans", style="italic", stroke=WHITE, sw=2.2), words("Special Olympics Texas", 74, 225, 136.4, 9.4, r, "sans", style="italic"))


@card("Texas Master Naturalist", None, None, lambda k: flag_map(k, 253, 14.6, 29, "#17203f"), None, n=6, cx=186)
def master_naturalist(k):
    kk, y, gr, rd, tq = "#141210", "#c9a428", "#2f7a3a", "#7a2424", "#3a9ab0"
    k.add(words("TEXAS", 86, 214.7, 33.6, 23, y, "black", stroke=y, sw=2.4), words("TEXAS", 86, 214.7, 33.6, 23, kk, "black"))
    k.add(words("Master Naturalist", 84, 214.6, 138.6, 13, "#d6cf5a", "sans", stroke="#d6cf5a", sw=2.2), words("Master Naturalist", 84, 214.6, 138.6, 13, kk, "sans"))
    mist = k.lin([(0, SHEET), (.5, "#c4d0ea"), (1, "#cdd7ea")])
    sky = rect(8, 50, 70, 66, mist, opacity=.9) + blob("8,16! 8,8! 74,8! 78,14 78,24! 74,28 72,32! 60,30 50,32! 40,28 24,30 8,27!", "#cdd95a") + circle(27, 40, 12.4, "#d3dc5e")
    sky += "".join(pen(p, c, w) for p, c, w in (("9,10 30,9 50,10 74,10", "#3a7ac0", 4), ("30,12 50,13 74,16", "#2f7a9a", 3), ("9,14 24,15 40,18 56,16", "#4a9a5a", 2.6), ("44,20 60,18 78,20", "#5aa06a", 2.4), ("9,19 24,19 34,22", "#9ac04a", 2), ("50,24 62,23 77,25", "#a8c84a", 1.8), ("12,24 26,23 38,27", "#e6ec9a", 2), ("52,14 64,14 76,13", "#1f5aa8", 1.8), ("14,33 24,31 30,33", "#e6ec9a", 1.4), ("9,12 22,12 36,14", "#1f8a8a", 1.6), ("60,21 70,22 77,22", "#2f8ab0", 1.4)))
    k.add(clip(k, "M8 18 Q8 8 18 8 H74 Q78 14 78 20 L76 32 H77 V114 H8 Z", sky))
    k.add(clip(k, "M8 110 H79 V140.6 H18 Q8 140.6 8 131 Z", blob("0,118! 16,117 30,113 46,112.6! 60,116 72,120 80,120! 80,126! 0,128!", "#b8862e") + blob("0,120! 20,119 40,116 60,120 80,123! 80,128! 0,128!", "#e6c878") + blob("0,123! 14,123 26,123 36,117 44,116 52,122 64,124 80,126! 80,142! 0,142!", "#5a6a2c") + blob("36,117! 34,126 24,132 8,136! 8,142! 40,142! 48,130 44,116!", "#7a8a3a") + blob("50,121! 54,130 66,136 80,138! 80,128! 64,124!", "#3f4c1e") + "".join(pen(p, "#3a4a1c", 1) for p in ("10,130 22,129 30,124", "50,138 58,134 64,136", "14,138 26,136 34,130"))))
    # dragonfly: four veined wings, jointed tail, round eyes
    wing = "0,0! 6,-6 16,-7.6 27,-6 34,-2! 37,1.4 34,5 29,5.6! 18,6 6,4!"

    def wg(x, y, s, a, c1, c2, flip=1):
        b = blob(wing, SHEET, stroke=kk, sw=1.2) + blob("2,-.6! 7,-5.4 16,-6.9 27,-5.4 33,-1.8! 22,-2.4 12,-1.6!", c1) + blob("9,.4! 20,-1.2 28,-.6 34,1.6! 33,4 28,4.8 22,4.8! 24,2.6 18,1.6!", c2) + pen("1,0 12,-1.4 24,-1 34,1", kk, .7) + pen("4,2 14,1.4 22,2 30,4", kk, .5) + "".join(line(x_, 1.6, x_ + 1, 4.8, kk, .5) for x_ in (9, 12, 15, 18)) + pen("30,-3 34,0 32,3", gr, 1.6)
        return g(b, x, y, s, sy=s * flip, rotate=a)
    k.add(wg(45, 66, 1.12, -123, gr, rd), wg(43, 66, 1.05, -158, tq, gr, -1), wg(49, 68, 1.12, 34, gr, tq), wg(47, 70, 1.05, 62, rd, gr, -1))
    k.add("".join(g(rect(-1.5, 0, 3, 6.4, c, 1, stroke=kk, sw=.6), round(43 - i * 4.1, 1), round(69.4 + i * 5.3, 1), rotate=38) for i, c in enumerate(("#a86a3a", "#c98a4a", tq, tq, "#5ab4c4", tq))), pen("19.4,100 18,101.6", kk, 1.6))
    k.add(blob("42,69! 43,63 48,60 51,61! 52,65 48,70 44,71!", "#d9b42e", stroke=kk, sw=.9), pen("45,65 48,68", kk, .6), pen("47,63 50,65.6", kk, .6), circle(52.6, 58.4, 3.8, "#c9622a", stroke=kk, sw=.9), circle(51.4, 56, 2.4, tq, stroke=kk, sw=.7), circle(55.4, 59, 2.4, tq, stroke=kk, sw=.7), pen("52,54 52.4,52 50.4,50.4", kk, .6), pen("57,57.6 59,56.6 58.4,54.6", kk, .6))


