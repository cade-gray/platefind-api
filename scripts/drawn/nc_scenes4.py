"""North Carolina's stock car plates: one checkered-flag base and a panel at the
left for each. Signatures are plain flourishes, drivers are nobody in
particular, and team and track marks are lettering on simple shapes."""

import math
import random

from clubs import ins
from kit import SANS, circle, ellipse, g, line, path, poly, rect
from lettering import lab
from nc_base import bottom, nc
from nc_scenes import OLDSERIF, SCRIPT, WHITE, blob, number, pen, scene
from newengland import clip
from ok_nascar import flourish

BK, INK = "#1e1a18", "#161f1e"
HEAVY = "'Arial Black','Helvetica Neue',Arial,sans-serif"


def bars(x, y, w, h, dark=True):
    """Slanted colour bars and the word NASCAR in plain italic capitals."""
    n, sl = w * .24, h * .32
    out = path(f"M{x + sl:.1f} {y}H{x + w}L{x + w - sl:.1f} {y + h}H{x}Z", "#14110f") if dark else path(f"M{x + n + sl:.1f} {y}H{x + w}L{x + w - sl:.1f} {y + h}H{x + n:.1f}Z", "#2f7fd0")
    m = 1.2 if dark else 0
    cols = ("#c9ac3a", "#c9ac3a", "#c4242a", "#c4242a", "#1f78c4") if dark else ("#f2dc4a", "#f2dc4a", "#f0b83c", "#ee8a2c", "#d8303a")
    for i, c in enumerate(cols):
        x0 = x + sl + 1.6 + i * n / 5
        out += path(f"M{x0:.1f} {y + m}h{n / 5 - .7:.1f}l{-sl:.1f} {h - 2 * m:.1f}h{-n / 5 + .7:.1f}Z", c)
    return out + lab(x + n + (w - n) / 2 + 1.4, y + h * .84, "NASCAR", h * .94, WHITE, w - n - sl - 5, HEAVY, "900", style="italic")


def checks(k, pale=False):
    """The grey checkered flag rippling behind the number."""
    c = "#e2e3e4" if pale else k.lin([(0, "#a9abad"), (.6, "#b9bbbd"), (1, "#d6d7d8")], 0, 0, 1, .3)
    if pale:
        return "".join(path(d, "#dfe0e1") for d in ("M30 5C60 5 110 6 130 6C100 10 70 15 42 19C38 13 34 9 30 5Z", "M5 26C16 22 28 20 42 19C48 25 54 31 58 38C40 39 22 41 5 44Z", "M58 38C80 36 96 37 112 36C108 44 106 52 107 62L78 60C72 52 66 46 58 38Z", "M5 64C14 61 22 60 30 59L40 78C30 76 14 76 10 70Z", "M40 92C64 96 82 100 100 107L106 120C94 121 88 119 80 116C66 110 54 102 40 92Z", "M5 103C24 105 42 107 58 110L70 120C56 121 30 114 5 107Z", "M90 90L107 96V112Z", "M5 114C20 116 36 120 46 128L5 122Z", "M130 6C160 5 200 4 240 12C200 16 170 20 150 30C146 22 138 13 130 6Z", "M240 12C262 10 280 14 296 22V44C276 34 262 28 250 27Z", "M66 128L90 122L120 145H84Z", "M150 122L196 124L206 146H168Z"))
    out = path("M79 5L84 28.6L79 28.6Z", c) + path("M85.6 28.8C96 27 112 28 130 31.6L132 66H93.6Z", c) + path("M79 66L93 63.8C96 80 100 95 103.6 108C95 109 86 110.4 79 112.4Z", c) + path("M103.6 108L108 117L104 112Z", c)
    out += path("M130 31C146 24 160 14 172 5H296V38H186C196 28 196 16 190 8Z", k.lin([(0, "#eceded"), (.5, "#d9dadb"), (1, "#c6c8ca")], 0, 0, 1, 0)) + path("M190 5C216 6 244 14 268 34C262 38 200 38 186 38C200 28 200 14 190 5Z", "#f2f2f3", .8) + path("M248 5C270 8 284 14 296 22V5Z", "#eff0f0", .8)
    return out


def base(k, suffix, *art, dark=True, pale=False, foot=None, logo=True, flag=True, wx=106):
    fade = rect(0, 100, 300, 18, k.lin([(0, WHITE, 0), (1, WHITE, 1)])) + rect(0, 117.6, 300, 40, WHITE) if foot is None else foot
    scene(k, rect(0, 0, 300, 150, WHITE), checks(k, pale) if flag else "", *art[:1], fade, *art[1:], box=(6, 5.4, 294, 144), rx=11, face="#f0f1f1", edge="#8d8f92")
    k.add(rect(5.2, 4.6, 289.6, 140.2, "none", 11.6, stroke="#b9bbbd", sw=1.4, opacity=.8))
    if wx:
        k.add(rect(wx, 33.6, 293.4 - wx, 84, WHITE, 9), rect(wx - 1, 32.6, 293.4 - wx, 86, "none", 10, stroke=WHITE, sw=2, opacity=.5), rect(280, 38, 13.4, 100, WHITE))
    if logo:
        k.over(bars(112, 10.6, 77, 15.4, dark))
    number(k, 117, 250, 42.6, 69, INK, 8.6, "#2a3533")
    k.over(lab(272.6, 72.6, suffix[0], 38, "#14100f", 22, SANS, "700"), lab(272.6, 110.4, suffix[1], 38, "#14100f", 24, SANS, "700"))


def panel(k, c, x1=72, stripe=(), top=0):
    """The colour block at the left, with its stripe beside it."""
    out, x = rect(0, top, x1, 150, c), x1
    for col, w in stripe:
        out += rect(x, 0, w, 150, col)
        x += w
    return out


def foot(k):
    bottom(k, "#14100f", 141.6, 248, 27.6, 150.4)


@nc("Denny Hamlin #11")
def hamlin(k):
    one = [(22.4, 53), (17.4, 53), (19.6, 46.4), (29.6, 41), (43, 41), (29.6, 81), (13.4, 81), (22.4, 54)]
    nums = "".join(poly([(x + dx, y) for x, y in one], c, stroke=s, sw=w) for c, s, w in (("#8a4a50", "#8a4a50", 3.2), (WHITE, WHITE, .4)) for dx in (0, 25))
    base(k, "DH", panel(k, BK, 72, (("#f47a14", 7.4),)), nums + circle(59.6, 80.4, 1, "#d8d8d8") + flourish(12, 95, 54, "#b9b4b0", 0) + pen("14,102 13,92 20,85 28,86 29,93 22,100 15,102", "#b9b4b0", 1.2))
    foot(k)


@nc("Kevin Harvick #4")
def harvick(k):
    four = [(57.6, 36), (74.6, 36), (66.6, 62.4), (73.6, 62.4), (70.6, 73), (63.4, 73), (61.6, 78), (68, 78), (64.6, 88.4), (25, 88.4), (28.6, 78), (38.4, 78), (40, 73), (12, 73), (17, 60)]
    red = path("M0 35.4L79 23.4V109L0 122Z", k.lin([(0, "#cf1f1c"), (.4, "#e6231e"), (1, "#d01c1a")]))
    num = poly(four, "#241012", stroke="#241012", sw=3.4) + poly(four, WHITE, stroke=WHITE, sw=.6) + poly([(50.6, 47), (45, 62.4), (28, 62.4)], "#241012") + poly([(47.6, 52.4), (44, 60.6), (35, 60.6)], "#a81c1a")
    base(k, "KH", "", red + num + lab(43, 103, "Kevin Harvick", 14, "#241012", 64, SCRIPT, "700", stroke="#241012", sw=1.6) + lab(43, 103, "Kevin Harvick", 14, "#fbf4f0", 64, SCRIPT, "700"))
    foot(k)


# ------------------------------------------------------------------- the cars

def pack_car(hood, roof, nose, accent, dk="#12151c", glass="#2c3a48"):
    """A stock car from above its front corner, coming down to the right; 38 by 36."""
    out = blob("1,25 14,31 34,37 39,30 37,24 10,18", "#000000", opacity=.35)
    out += ellipse(3.4, 24.6, 2.4, 4.2, dk, rotate=-12) + ellipse(33.6, 33, 2.8, 4, dk, rotate=-10) + ellipse(3.6, 24.6, 1, 1.9, "#8a8f96", rotate=-12)
    out += blob("9,1! 14,-.4 24,2.6 31,7! 33,13 36.4,21 36.8,28 34,34.6! 22,32 10,27.6 2,24.6! .4,18 2,13 5.6,8", hood, stroke=dk, sw=.6)
    out += blob("9,1! 14,-.4 24,2.6 31,7! 30.6,10 20,7 8,4", roof) + blob("7.6,4.4! 19,7.6 30.4,11! 31.6,17.4 19,14.6 4.8,10.4!", glass, stroke=dk, sw=.4) + pen("9,6.6 18,9 28,12", "#8fa4b4", .8, opacity=.8) + line(16, 6.8, 14.4, 13, dk, .5)
    out += path("M4.6 11.4C14 14.6 24 17.4 32.6 18.4L33.6 20.4C24 19.6 12 16.4 3.4 13.4Z", accent) + blob("1,18 8,20.4 20,24 36.6,27 36,31 34,34.6! 22,32 10,27.6 2,24.6!", nose, opacity=.95)
    return out + blob("10,20 18,22.4 26,24.6! 25,29.4 17,27.4 10,24.6!", dk) + pen("11,22 25,26", "#6a7078", .5) + blob("2.4,17.4 7.4,19 8,21.4 3,20", "#f6f7ee", stroke=dk, sw=.4) + blob("28.4,24.4 35,25.6 35,28 29,27.4", "#f6f7ee", stroke=dk, sw=.4) + pen("2,24.4 12,28 24,32 34,34", accent, .9)


@nc("Charlotte Motor Speedway")
def charlotte(k):
    r = random.Random(17)
    stand = rect(0, 0, 300, 60, k.lin([(0, "#4a3f58"), (.5, "#3f3a50"), (1, "#3a3846")]))
    for c in ("#c8c0cc", "#8a7f98", "#b03a44", "#2a2436", "#6a78a8", "#e4dfe0", "#5a4f6c", "#1c1a26"):
        stand += path("".join(f"M{r.uniform(0, 300):.0f} {r.uniform(4, 33):.0f}h1" if i % 2 == 0 else f"M{r.uniform(0, 116):.0f} {r.uniform(4, 54):.0f}h1" for i in range(300)), "none", stroke=c, sw=1.1, opacity=.85)
    stand += "".join(pen(f"0,{y} 60,{y + 7} 118,{y + 9}", "#26222f", .7, opacity=.5) for y in range(8, 48, 8)) + path("M17 43L32 48L40 55H24L17 50Z", "#7a7a8a", .6)
    track = path("M0 57C30 53 60 56 118 57V150H0Z", k.lin([(0, "#2a3448"), (.35, "#27426a"), (1, "#1f3558")])) + path("M0 56C22 54 50 53 70 58V63C46 62 22 63 0 66Z", "#d8b820") + path("M70 57C86 53 100 52 118 50V54C102 56 88 58 70 62Z", "#7a2f34") + path("M90 59L118 56V60L90 63Z", "#c8a81c") + pen("112,80 100,84 92,94 89,106 91,122", "#d8e2ea", 1.5) + "".join(pen(f"0,{y} 40,{y + 3} 100,{y - 2}", "#1c2f4e", 1.2, opacity=.4) for y in (80, 94, 110))
    field = "".join(g(pack_car(*c), x, y, s) for c, x, y, s in (
        (("#c8ccd8", "#3a4a7a", "#8a94b0", "#2a3a6a"), 97, 61.6, .2), (("#e8e8ec", "#a84a4a", "#d8d8dc", "#7a2a2a"), 90, 63, .3), (("#d8d8e4", "#e0d8d0", "#c8c4d0", "#8a3a3a"), 76, 59, .28), (("#e4e4ec", "#3a3f7a", "#d0d4e4", "#4a4a8a"), 67, 62, .34),
        (("#f0f0f4", "#d8dce8", "#c4c8dc", "#3a4a8a"), 82, 67, .36), (("#ecedf4", "#c4cce0", "#d4d8e8", "#2f3f8a"), 53, 63, .42), (("#f0eef4", "#3a3a8a", "#d8d4e4", "#8a2f4a"), 44, 68, .46), (("#e4d8e0", "#c4c0d4", "#a83a4a", "#5a3a7a"), 69, 74.6, .5),
        (("#2f4a86", "#dfe6ee", "#e8ecf0", "#3a8a8a"), 29, 71.6, .54), (("#eef0f4", "#cfd8e4", "#b8344a", "#2f4a8a"), 19, 75.4, .54), (("#e4eaf4", "#3aa08a", "#b9b4e0", "#2a3a8a"), 57, 79, .66)))
    field += g(pack_car("#f4f4f2", "#d23a34", "#dfe6ea", "#c83a30"), 23.6, 79, .98)
    base(k, "RC", stand + track + field, foot=rect(0, 116, 300, 40, WHITE), logo=False, flag=False)
    # a red and blue rayed oval and the track's name
    w = path("M113 19A15 11.4 0 1 1 119 27.4M127 9.4H192L188 28H118Z", WHITE) + ellipse(121, 18.8, 14.4, 11.2, WHITE)
    w += clip(k, "".join(path(f"M121 18.8L{121 + 20 * math.cos(a):.1f} {18.8 + 20 * math.sin(a):.1f}L{121 + 20 * math.cos(a + .27):.1f} {18.8 + 20 * math.sin(a + .27):.1f}Z", "#c8252e" if a > math.pi else "#3a4a9a") for a in [i * math.pi / 8 + .06 for i in range(16)]), "M108 18.8A13 9.8 0 1 0 134 18.8A13 9.8 0 1 0 108 18.8Z")
    w += path("M110 18.6C113 15.6 117 16.6 119 14.6C122 13.6 126 13.8 128 16.4C131 16.6 133 17.6 133 20.4H110Z", WHITE) + path("M111.4 19.4C114 17 118 17.6 119.6 15.6C122 14.6 125.6 14.8 127.4 17.2C130 17.4 131.6 18.2 131.8 19.8H111.4Z", "#17141a") + circle(115.6, 20, 1.5, "#17141a") + circle(128, 20, 1.5, "#17141a")
    k.over(w, lab(162, 21, "CHARLOTTE", 12.6, "#17141a", 51, HEAVY, "900"), lab(161, 26.6, "MOTOR SPEEDWAY", 5.4, "#17141a", 50, HEAVY, "900"))
    foot(k)


@nc("NASCAR Race Fan")
def race_fan(k):
    r = random.Random(8)
    dk = "#6a7076"
    sky = rect(0, 0, 300, 150, k.lin([(0, "#bfeaf4"), (.2, "#dcf5f8"), (.45, "#effafa")])) + blob("0,8 30,5 60,12 90,8 120,16 90,24 50,20 10,26", WHITE, opacity=.75) + blob("180,6 230,8 280,5 300,14 260,20 210,16", WHITE, opacity=.6)
    stands = path("M50 39L62 34.6L118 31V50H52Z", "#e4e6ea") + path("M50 39L62 34.6L118 31.4V35L62 38.6L50 41Z", "#b9bec6") + "".join(line(x, 36, x + 1.4, 50, "#9aa2ac", .8) for x in range(54, 116, 5)) + path("".join(f"M{r.uniform(54, 114):.0f} {r.uniform(39, 50):.0f}h1.2" for _ in range(120)), "none", stroke="#8a929e", sw=1) + "".join(circle(17 + i * 1.1, 36 + i * 5.4, .8, "#8a969c") for i in range(7)) + line(17, 34, 24.4, 72, "#a8b2b8", .5) + "".join(line(0, y, 60, y - 2, "#c4d4d8", .4) for y in range(40, 72, 5))
    track = path("M0 74C40 72 90 66 130 58C200 40 260 28 300 20V150H0Z", k.lin([(0, "#e4e4e0"), (.4, "#d3d0ca"), (1, "#c9c6c0")])) + path("M196 32C240 28 270 24 300 19V25C270 30 240 33 196 36Z", "#cfdc9a") + path("".join(f"M{r.uniform(0, 300):.0f} {r.uniform(86, 144):.0f}h{r.uniform(1, 4):.1f}" for _ in range(420)), "none", stroke="#b4b0a8", sw=.7, opacity=.8) + path("".join(f"M{r.uniform(0, 300):.0f} {r.uniform(100, 144):.0f}h{r.uniform(1, 3):.1f}" for _ in range(260)), "none", stroke="#eeece8", sw=.8)
    far = blob("210,33! 213,27 220,22.6 230,21 240,22.4 246,26 250,33!", "#a8b8c8", stroke=dk, sw=.6) + blob("214,31 220,24.4 230,23 240,25 236,28 224,30", "#5a7488", opacity=.8) + blob("216,37! 224,29 238,24.6 250,23 257,25 260,30 260,37!", "#e88078", stroke="#a85048", sw=.6) + blob("246,29 252,25.4 257,27 256,30", "#f8dcd4", opacity=.9) + ellipse(243, 32, 3.4, 1.4, "#fbeee8")
    far += blob("160,34! 168,28 180,26 192,28 200,34!", "#a4b4c0", stroke=dk, sw=.6) + rect(196, 32.6, 20, 1.6, "#8adc9a") + g("".join(rect(i * 4, j * 3.4, 4, 3.4, "#3a3f44" if (i + j) % 2 else WHITE) for i in range(4) for j in range(4)), 278, 6, 1, rotate=8) + "".join(rect(189 + i * 3, 11.6 - i * .3, 2, 3, "#8a93a0") for i in range(5))
    # the car
    shadow = blob("8,110! 40,106 70,99 94,91 104,86 108,92 90,99 60,108 30,113 10,114", "#6f6c68", opacity=.8)
    body = blob("8,90! 8.6,82 16,75.6 28,72 35,66! 41,57 50,51.4 64,48.6 80,47.2 90,49.6 98,55 104,62 106,74 105,84! 98,86 92,90 62,99 32,106 10,110! 8,100", "#f4f4f6", stroke=dk, sw=.7)
    body += blob("8,90! 8.6,82 16,75.6 28,72 35,66! 41,57 50,51.4 64,48.6 80,47.2 90,49.6 97,54.4! 89,58 83,65 80,74! 62,82 38,88 18,92.4 10,92.6", k.lin([(0, "#7ab4e8"), (1, "#4a8cd0")])) + pen("14,79 30,74 50,70 74,65 88,56", "#a8d4f6", 1.2, opacity=.8)
    glass = "36,66.6! 43,57.4 52,52.4 66,50 78,49.4! 75,56 68,61.4 52,64.6"
    body += blob(glass, "#b9ccd6", stroke="#4a6478", sw=.9) + pen("44,64 50,55 55,51.6", "#5a7488", 1.1) + pen("60,62.6 66,55 70,50", "#5a7488", 1.1) + blob("46,60 50,56 53,58 51,63 47,63.4", "#8fa8b8") + blob("80.6,49.6! 87,51 93,54.6! 85,57 79,62! 78,57", "#a4b8c4", stroke="#4a6478", sw=.8)
    body += path("M33 88C50 85 66 81 81 75.6L92 72L93 89C70 97 40 104 10 110L8 92.6C16 93 24 91 33 88Z", "#eceef0") + "".join(rect(x, 91.6 - (x - 28) * .19, 3.2, 1.8, "#8a3a38") for x in (28, 33, 38, 43, 48)) + poly([(31, 96), (40, 94), (40, 98.6), (31.4, 100.4)], "#8f9ea2", stroke=dk, sw=.5) + poly([(42, 93.6), (51, 91.4), (51, 96), (42, 98)], "#8f9ea2", stroke=dk, sw=.5)
    body += blob("10,88 13,84.4 18,84 24,87 20,90.6 13,91", WHITE, stroke="#5a7a94", sw=.8) + circle(15.6, 87.4, 2, "#c4d4dc") + blob("55,80 62,75 70,72 77,71.4 74,76 66,79.6 58,81.6", WHITE, stroke="#5a7a94", sw=.8) + circle(66, 76.6, 2.1, "#c4d4dc")
    body += "".join(poly([(x, 65 - i * 1.0), (x + 6, 63.4 - i), (x + 8, 78), (x + 3.4, 80)], c) for i, (x, c) in enumerate(((94, "#e88078"), (99, "#f0b0a8")))) + blob("84,76 90,73 91,80 86,83", "#7ab0e4", opacity=.8) + rect(84, 82, 6, 2.6, "#e07a74") + pen("80,74 81,84 84,91", "#8a9298", .6)
    wheel = blob("89,60 94,58.4 99,64 101,76 99,86 94,90 91,84 89,74", "#4a4d50") + ellipse(95.6, 74, 3.6, 10, "#7d8286", rotate=-6) + ellipse(95.8, 74, 1.7, 4.4, "#d8dadc", rotate=-6) + pen("88,62 92,57.6 98,60", dk, .9)
    words = g(bars(0, 0, 53, 7.4, False), 20, 73.4, 1, rotate=-15)
    base(k, "RF", sky + stands + track + far, shadow + body + wheel + words, foot="", flag=False, logo=False, wx=None)
    soft = k.lin([(0, WHITE, 0), (.05, WHITE, .95), (1, WHITE, .95)], 0, 0, 1, 0)
    k.add(rect(103, 38, 190, 79, soft, 8))
    k.over(bars(105, 10.6, 83, 16.6))
    bottom(k, "#14100f", 141.6, 248, 27.6, 150.4, stroke=WHITE, sw=1.4)


# --------------------------------------------------------------- flags and halls of fame

def victory(red="#d8232a"):
    """A crew-suited figure, arms up, against a torn red flag; 52 by 48."""
    w = WHITE
    out = "".join(blob(d, red, stroke=w, sw=1) for d in ("0,20! 11,15.6 13.6,24! 4,28", "5,31! 15,27.4 17,36 9,40!", "24,9 38,10 47,8! 45.6,12 51,15.6! 36,18.4 28,20 25,16", "27,24 38,22.6 47,21! 45.6,25 51,28! 38,30.6 30,34"))
    out += blob("10,42! 20,40 34,37 47,34! 46,38.6 51,42! 36,45 24,50 14,52", w)
    out += "".join(poly([(14 + i * 5 + j * 1.4, 43.4 - i * 1.15 + j * 3.4), (18.8 + i * 5 + j * 1.4, 42.3 - i * 1.15 + j * 3.4), (20 + i * 5 + j * 1.4, 45.7 - i * 1.15 + j * 3.4), (15.2 + i * 5 + j * 1.4, 46.8 - i * 1.15 + j * 3.4)], red) for i in range(7) for j in range(2) if (i + j) % 2 == 0)
    out += blob("9,3 11,0 14.6,0 16,3 15,7 15.6,12 19,17 25,18 31,15 36,9 37,4 39.6,0 43,2 43,6 40,11 35,20 30,27 29,33 30,42 27,46 22,46 17,43 16.6,34 14,24 10,14", "#17130f", stroke=w, sw=1.3)
    out += blob("18.6,10 21,6.4 25,6.6 27.4,10 26.6,15 23.4,17.6 20,15.6", "#17130f", stroke=w, sw=1.2) + pen("17.6,10.4 21,8.6 26,9", w, 1.3) + pen("20,12.4 25.6,12", "#8a8580", 1) + pen("18,24 21,30 20,38", "#6a635c", .8) + pen("28,22 26,30 26,38", "#6a635c", .8)
    return out


@nc("Dale Earnhardt Hall of Fame")
def earnhardt(k):
    red = "#cf232b"
    sign = rect(10.6, 85, 56, 10, "#fbf6f4") + lab(27, 93.2, "HALL", 9.4, red, 22, OLDSERIF, "700") + lab(38.8, 93, "OF", 5, red, 6, OLDSERIF, "700") + lab(53.6, 93.2, "FAME", 9.4, red, 24, OLDSERIF, "700")
    base(k, "DE", panel(k, BK, 70, ((WHITE, 2.4), ("#dc231c", 4.8), (WHITE, 2))), g(victory(), 13, 37.6, .98) + sign + flourish(12, 101, 52, "#d8d4d0", 1) + flourish(16, 102, 44, "#d8d4d0", 0) + lab(38, 115.6, "2010", 5.6, WHITE, 11, SANS, "700", style="italic", stroke="#8a8785", sw=.5))
    foot(k)


@nc("NASCAR Ford Racing")
def ford(k):
    oval = path("M26.4 64.4A32.6 12.8 0 1 0 91.6 64.4A32.6 12.8 0 1 0 26.4 64.4Z", "#8fa8dc") + path("M28 64.4A31 11.4 0 1 0 90 64.4A31 11.4 0 1 0 28 64.4Z", "#dfe6f6") + path("M29 64.4A30 10.6 0 1 0 89 64.4A30 10.6 0 1 0 29 64.4Z", k.rad([(0, "#2450c4"), (1, "#0f2c94")]))
    red = "#d8202a"
    word = path("M14 90.4H104L105 88.8H16Z", red) + lab(23, 88.6, "R", 11.6, red, 18, HEAVY, "900", style="italic") + lab(61, 88.6, "ACIN", 9, red, 54, HEAVY, "900", style="italic") + lab(96, 88.6, "G", 11.6, red, 17, HEAVY, "900", style="italic")
    base(k, "FR", "", oval + lab(59, 69.4, "Ford", 17, "#f4f7fc", 37, SCRIPT, "700") + word, pale=True, foot="")
    bottom(k, "#14100f", 141.6, 248, 27.6, 150.4, stroke=WHITE, sw=.8)


@nc("NASCAR")
def nascar(k):
    art = ""
    for i, (c, lt) in enumerate((("#f0c62c", "#f4dc6a"), ("#dc1f40", "#ec5a72"), ("#17a066", "#4cbc8c"), ("#1573c8", "#4a9ae0"), ("#3a332e", "#7a746e"))):
        dx, dy = i * 1.5, i * 17.8
        far = k.lin([(0, lt, .75), (.5, lt, .45), (1, lt, 0)], 0, 0, 1, 0)
        near = k.lin([(0, c), (.55, c), (1, lt)], 0, 0, 1, .2)
        art += path(f"M{34 + dx} {25 + dy}C{46 + dx} {16 + dy} {60 + dx} {11 + dy} {80 + dx} {12 + dy}V{29.6 + dy}C{64 + dx} {28 + dy} {50 + dx} {33 + dy} {38 + dx} {42.6 + dy}C{36 + dx} {37 + dy} {39 + dx} {31 + dy} {36 + dx} {28 + dy}Z", far)
        art += path(f"M0 {25 + dy}C{10 + dx} {17 + dy} {22 + dx} {11 + dy} {32 + dx} {11 + dy}C{40 + dx} {12 + dy} {37 + dx} {20 + dy} {35 + dx} {26 + dy}C{37 + dx} {30 + dy} {38 + dx} {36 + dy} {38 + dx} {42 + dy}L0 {48 + dy}Z", near, stroke=WHITE, sw=1.4)
    art += path("M0 113C14 107 28 100 40 100C49 101 50 107 48 115C60 108 74 104 100 103V150H0Z", WHITE)
    pole = "#4a423d"
    art += "".join(path(d, c) for d, c in (("M22 107L37 103C38 107 39 111 40.6 116L25 120Z", pole), ("M5 127L22.6 121.4C23.4 127 24.4 131 26 136L10 143H5Z", pole), ("M33 132L37 131V145H33Z", "#8a8784"), ("M48 114C54 111 58 110 61 110L66 124H52Z", "#a4a19e"), ("M40.6 116C44 116 46 116 49 120L50 124L42 121Z", "#6a6561"), ("M77 104C84 102 90 102 94 104L96 116C92 116 86 116 82 118Z", "#dcdddd"), ("M97 108C102 107 106 108 108 110L112 118L103 120Z", "#b4b6b8"), ("M66 124L82 118L88 132L74 140Z", "#e4e5e5")))
    base(k, "NR", path("M80 28C94 26 112 28 130 33L122 66C110 63 98 63 88 64Z", "#adafb1") + path("M172 5H296V38H186C196 28 194 14 172 5Z", k.lin([(0, "#eceded"), (1, "#c8cacc")], 0, 0, 1, 0)) + path("M190 5C216 6 244 14 268 34C262 38 200 38 186 38C200 28 200 14 190 5Z", "#f4f4f5", .8), art, foot="", flag=False, logo=False)
    k.over(bars(103, 9.6, 95, 19.4))
    bottom(k, "#14100f", 141.6, 248, 27.6, 150.4, stroke=WHITE, sw=1.4)


@nc("NASCAR Hall of Fame")
def hall_of_fame(k):
    blue, w = "#164a80", "#e4e8ec"
    s = path("M12 86L18 81L36 77L58 79.4L62 82L57 98C50 101 42 103 33.6 105C26 103 19 100 12.6 95.6Z", blue, stroke=w, sw=1.6)
    s += path("M21 46.6H68L61.6 72H17Z", blue, stroke=w, sw=1.6) + bars(21, 47, 46, 9.6, False) + path("M18.6 58H65.4", "none", stroke=w, sw=1.3)
    s += path("M10 72C28 75 48 74 67.6 72C64 78 60 81 60 82.4C44 76 28 78 14.6 83.4C15 79 12.6 75 10 72Z", k.lin([(0, "#8f9498"), (.3, "#f6f7f8"), (.6, "#a4a9ad"), (1, "#e4e6e8")], 0, 0, 1, .2), stroke="#5a5f64", sw=.4)
    s += lab(40.6, 69.8, "HALL", 12.4, WHITE, 35, HEAVY, "900", style="italic") + lab(37, 83.6, "OF", 5.4, WHITE, 9, HEAVY, "900", style="italic") + lab(35.6, 95.6, "FAME", 13, WHITE, 37, HEAVY, "900", style="italic")
    s += ins.arc_text("CHARLOTTE", 25.6, 180, 5, "#dcdfe2", span=64, family=SANS, weight="700", inside=True, cx=33, cy=84)
    base(k, "HF", panel(k, BK, 73, ((WHITE, 2), ("#0f4a86", 4.6))), s, dark=False)
    foot(k)


@nc("Richard Petty Historic")
def petty(k):
    p = "#3a1690"
    # a hatted figure in profile, the face left blank in shadow
    s = circle(0, 0, 27, p, stroke="#c4aef0", sw=1.3)
    s += blob("-12,2 -13,8 -15.4,11.6 -13,13.4 -13,16.6 -10,20 -4,20 -1,24.6! 5,26! 9,19 13,11 13,2 4,-3 -6,-3", WHITE)
    s += blob("-14,1! -4,-1 6,0 14,3 13.4,10 10,12! 8,7 3,5.6 -3,7.4 -12.6,6.6", p) + blob("8,8 11,12 7,19 3,25! 2.6,18 5,13", p) + pen("-11.6,16.4 -8,16", p, .9)
    s += blob("6,22 14,12 18,13.6 9,26", WHITE) + pen("8,20 13.4,13", p, 1.1)
    s += blob("-9,-7 -7,-18 -4,-24 0,-22.4 4,-23.6 9,-21 13,-15 15,-5! 6,-7 -2,-6", WHITE) + blob("-8.6,-10.6! 0,-12.4 8,-11 14.4,-8! 14.8,-5.6! 8,-8.6 0,-9.6 -9,-7.6!", p) + pen("-1,-21.6 2,-17 7,-16", "#b9a4e4", 1.1)
    s += blob("-24,-4 -20,-8.4 -12,-9 -4,-7 6,-7.6 16,-6 24,-1 24.6,4 20,6! 20.6,2 16,-.6 8,-2.6 0,-3.4 -10,-.6 -18,1 -23,-1", WHITE)
    base(k, "RP", panel(k, "#0fa6de", 70, ((WHITE, 3.6), ("#dc2418", 5.8))), g(s, 41, 66.4) + flourish(13, 105, 54, p, 1) + flourish(16, 104, 48, p, 0) + pen("18,104 22,94 28,95 27,104 20,112 15,109 24,104", p, 1) + pen("48,104 51,94 56,96 53,106 44,113 42,108 52,103", p, 1), foot="")
    k.add(path("M104 108L112 122L120 124V118Z", "#c4c6c8"))
    bottom(k, "#14100f", 141.6, 248, 27.6, 150.4, stroke=WHITE, sw=1.6)
