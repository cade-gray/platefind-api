"""West Virginia specialty plates, drawn against the WV DMV's plate poster PDF
(PLATE-POSTERS.pdf) and its plate collection pages (Dec 2026); the reference
images are in reference-images/west-virginia/.

Two kinds of sheet. Embossed plates carry "West  Virginia" in a heavy slab face
struck with the number, two small dies stacked beside four tall ones, and four
bolt holes. Flat, digitally printed plates set the name in bold Times.

This module holds the frame and the general-interest plates (state themes,
wildlife, causes). Organization and college plates are in wv_orgs.py, military
plates in wv_military.py. Emblems shared with other states come from clubs.py,
badges.py, medals.py, insignia.py and motifs.py."""

import math
import random

import badges
import clubs
import dies
import emblems
import insignia as ins
import motifs
from build_plate_svgs import STATE_SHAPES
from kit import OLDSERIF, SANS, SCRIPT, circle, drawn, ellipse, g, line, path, poly, rect, star
from lettering import lab

WV = "West Virginia"
NAVY = "#1f2a63"
INK = "#17171a"
WHITE = "#ffffff"
GOLD = "#dfa03a"
RED = "#d3232b"
HOLES = ((62, 15.4), (237.4, 15.4), (62, 135), (237.4, 135))
PANEL = "M12.6 5.6H287.4Q294 5.6 294 12.2V137.8Q294 144.4 287.4 144.4H12.6Q6 144.4 6 137.8V12.2Q6 5.6 12.6 5.6Z"


def clip(k, d, body):
    k._n += 1
    cid = k.id(f"c{k._n}")
    k.defs.append(f'<clipPath id="{cid}"><path d="{d}"/></clipPath>')
    return f'<g clip-path="url(#{cid})">{body}</g>'


def sheet(k, art="", paint=None):
    """The white margin round a full-bleed picture, clipped to the plate's panel."""
    k.face = "#fafafa"
    k.add(clip(k, PANEL, rect(0, 0, 300, 150, paint or WHITE) + art))


def holes(k):
    k.over("".join(circle(x, y, 3.6, "#a3a4a6", stroke="#6f7072", sw=.8) for x, y in HOLES))


def state(cx, cy, w, fill, **kw):
    """West Virginia's outline, w wide, centred."""
    bw, bh, d = STATE_SHAPES[WV]
    s = w / bw
    return g(path(d, fill, **kw), round(cx - w / 2, 2), round(cy - bh * s / 2, 2), round(s, 4))


def struck(k, fill=NAVY, x0=71, x1=230, y=32.4, edge=None, over=True):
    """The embossed name: two heavy words with a wide gap."""
    w = x1 - x0
    kw = dict(stroke=edge or fill, sw=2 if not edge else 2.6)
    body = "".join(lab(round(x0 + w * a, 1), y, t, 35.5, fill, round(w * b, 1), OLDSERIF, "900", **kw) for t, a, b in (("West", .18, .355), ("Virginia", .71, .57)))
    if edge:
        body += "".join(lab(round(x0 + w * a, 1), y, t, 35.5, fill, round(w * b, 1), OLDSERIF, "900") for t, a, b in (("West", .18, .355), ("Virginia", .71, .57)))
    (k.over if over else k.add)(body)


def printed(k, fill=INK, x0=78, x1=223, y=29.4, edge=None, size=28, sw=2):
    """The flat printed name in bold Times."""
    cx, w = round((x0 + x1) / 2, 1), round(x1 - x0, 1)
    if edge:
        k.over(lab(cx, y, WV, size, fill, w, OLDSERIF, "700", stroke=edge, sw=sw))
    k.over(lab(cx, y, WV, size, fill, w, OLDSERIF, "700"))


def dies_(k, chars, x0, x1, y=40, fill=NAVY, h=63, s=6.6, ratio=.79):
    k.over(dies.fit(chars, x0, x1, y, h, s, fill, ratio))


def pair(k, two, x, y=40, fill=NAVY, w=26, h=63, flat=False, s=4.8):
    """Two small letters, one over the other, as tall together as the digits."""
    ch = round(h * .43, 1)
    for i, c in enumerate(two):
        yy = round(y + i * (h - ch), 1)
        if flat:
            k.over(lab(x + w / 2, yy + ch, c, round(ch / .72, 1), fill, w if c != "I" else w * .6, SANS, "700"))
        else:
            ww = w * .5 if c == "1" else w
            k.over(dies.run(c, round(x + (w - ww) / 2, 1), yy, ww, ch, s, ww, fill))


def tag(k, body, x0, x1, y, size, fill=NAVY, family=SANS, weight="700", style=None, **kw):
    k.over(lab(round((x0 + x1) / 2, 1), y, body, size, fill, round(x1 - x0, 1), family, weight, style=style, **kw))


def stripes(k, xs=((6, 87), (217, 247)), y=125.4, c=NAVY, gold=GOLD, dash=True):
    """The navy and gold bars either side of the standard plate's bottom line."""
    out = ""
    for a, b in list(xs) + ([(291, 294)] if dash else []):
        out += rect(a, y, b - a, 2.6, c) + rect(a, y + 4.8, b - a, 3.2, gold) + rect(a, y + 10, b - a, 2.6, c)
    k.add(out)


def standard(k, body=None, x0=94, x1=216, size=16, fill=NAVY, family=OLDSERIF, bars=((6, 87), (217, 247)), y=138, name=GOLD, band=NAVY, rule=GOLD):
    """The standard issue sheet: a navy band with the name in gold, a gold rule, bars at the foot."""
    k.face = "#fafafa"
    k.add(clip(k, PANEL, rect(0, 0, 300, 37, band)), rect(6, 39.4, 288, 2.8, rule))
    if name:
        printed(k, name, 78, 224, 30)
    if bars:
        stripes(k, bars)
    if body:
        tag(k, body, x0, x1, y, size, fill, family)


def dash(k, x=268, y=132.6, w=12.6, c=INK, h=4.4):
    k.over(rect(x, y, w, h, c))


def wv(design):
    return drawn(WV, design)


def crossed_flags(black=False):
    """The U.S. flag and the state's on crossed staffs, 74 wide and 50 tall from the top left."""
    us = g(ins.wave(0, 0, 32, 21, .14, 1.0, .9, red="#d8432e"), 2, 11, rotate=-13)
    if black:
        other = path("M42 2C50 -1 56 6 68 5L72 26C62 29 54 22 47 24Z", INK) + circle(59, 14, 5.4, WHITE) + circle(59, 13, 2, INK) + path("M55.6 18.4C57 15.4 61 15.4 62.4 18.4Z", INK)
    else:
        other = path("M41 3C49 0 56 7 69 5L72 27C62 29 54 23 47 25Z", WHITE, stroke="#1f2a63", sw=1.7) + circle(58.6, 15, 4.6, "#c9a03c") + circle(58.6, 15, 3, "#3f7a3a") + path("M53 20C56 23 61 23 64.6 20", "none", stroke="#c8302c", sw=1.2)
    return us + other + line(29, 6, 39.4, 50, INK, 1.7) + line(41, 1, 33.4, 50, INK, 1.7)


# ------------------------------------------------------------------ wildlife

def _leaves(cols, box, n, seed, r=(1.6, 4.4), o=None):
    rr = random.Random(seed)
    x0, y0, x1, y1 = box
    return "".join(circle(round(rr.uniform(x0, x1), 1), round(rr.uniform(y0, y1), 1), round(rr.uniform(*r), 1), rr.choice(cols), o) for _ in range(n))


def _buck():
    """A buck's head and shoulders turned a little to the right, wide pale rack; about 82 wide, 128 tall."""
    coat, dk, lt, bone = "#96653c", "#3c2614", "#c99a68", "#a98352"
    tines = "M30 40C24 34 10 32 6 20C4 13 5 6 8 0M13 29C11 22 14 12 18 7M21 34C20 27 23 19 27 14M44 39C48 32 64 32 70 21C73 14 72 7 69 1M62 29C64 21 61 12 57 6M53 34C54 27 51 19 47 14"
    out = path("M22 70C14 82 8 100 6 130H66C66 112 60 92 54 78Z", coat) + path("M34 86C36 100 36 116 32 130H48C52 114 50 98 46 84Z", lt, .7) + path("M16 90C14 104 13 116 13 130M58 92C61 104 62 118 61 130", "none", stroke=dk, sw=1, opacity=.6)
    out += path(tines, "none", stroke=dk, sw=5.6, cap="round", join="round") + path(tines, "none", stroke=bone, sw=3.8, cap="round", join="round") + path(tines, "none", stroke="#e4cfa4", sw=1.1, cap="round", join="round", opacity=.8)
    ear = path("M24 48C16 42 6 42 1 47C6 55 16 58 26 55Z", coat, stroke=dk, sw=.9) + path("M22 49.6C15 46 9 46 5 48.4C10 53 17 54 23 53Z", "#e9d8c0")
    ear2 = path("M52 47C60 41 69 41 75 45C70 54 60 57 51 54Z", coat, stroke=dk, sw=.9) + path("M54 49C60 45 66 44.6 71 47C66 52 60 53 54 52Z", "#e9d8c0")
    out += ear + ear2
    out += path("M27 42C32 36 45 36 50 42C54 48 53 56 51.6 63C53 70 54 78 50 84C46 89 38 88.6 35 84C31 78 28.6 70 27 63C24 56 23.6 48 27 42Z", coat, stroke=dk, sw=.9)
    out += path("M36 80C37 73 49 73 51.6 78C51.6 83 49 87 45 87.6C40 88 36.6 85 36 80Z", "#efe6d6") + path("M41 74.4C43 72.6 49 72.6 51.4 74.6C51.6 78 48.6 80.4 46.2 80.4C43.6 80.2 41 78 41 74.4Z", "#1b1410") + path("M46.2 80.4V83.6C44 85.4 41 85 39 83.6", "none", stroke="#1b1410", sw=.9)
    out += path("M34 44C38 41 43 41 46.6 44L45 56C42 58 38.6 58 36.4 56Z", "#7a4e2c", .8)
    for x in (31.4, 48.6):
        out += ellipse(x, 57, 3.3, 2.9, "#efe2c8") + circle(x, 57, 2.2, "#120d0a") + circle(x - .6, 56.3, .6, WHITE)
    return out + path("M33 92C38 97 48 97 52 91L53 97C48 104 38 104 32 98Z", "#f3ece0")


@wv("Wildlife: White-tailed Deer buck")
def deer(k):
    hill = path("M0 60C40 40 90 24 150 24C210 24 260 36 300 44V104H0Z", k.lin([(0, "#b8a05c"), (.45, "#c98a4c"), (1, "#8f9a5e")]))
    trees = _leaves(("#b9502c", "#d07a3a", "#8f8a42", "#c8a24e", "#7a8a4c", "#a8442c"), (78, 48, 300, 84), 260, 5, (1.4, 4.2), .8)
    trunks = "".join(line(x, 44 + (i * 7) % 16, x + (i % 3) - 1, 92, "#6a5236", 1.1, .7) for i, x in enumerate(range(92, 298, 17)))
    creek = path("M60 100C120 88 210 92 300 86V150H0V122Z", k.lin([(0, "#cfdbd6"), (1, "#9fb4b0")]))
    foam = "".join(path(f"M{x} {y}q{w / 2} -3 {w} 0", "none", stroke=WHITE, sw=1.5, opacity=.8) for x, y, w in ((90, 106, 30), (140, 100, 40), (210, 104, 34), (120, 116, 46), (186, 114, 40), (240, 118, 44), (96, 126, 40), (160, 126, 50), (230, 130, 48), (70, 136, 40)))
    rocks = "".join(ellipse(x, y, a, b, c) + ellipse(x - a * .1, y - b * .35, a * .7, b * .45, "#d9c9ae", .7) for x, y, a, b, c in ((108, 101, 14, 5, "#9a8468"), (236, 116, 20, 7, "#a08a6c"), (278, 104, 15, 5, "#8a7860"), (196, 99, 10, 3.4, "#9a8468")))
    sheet(k, hill + trunks + trees + creek + rocks + foam + path("M0 104C22 98 50 108 76 150H0Z", "#7a6a3a"), k.lin([(0, "#dfe2d8"), (.4, "#e6d3a6"), (1, "#c8b88a")]))
    k.add(clip(k, PANEL, g(_buck(), 5, 20, 1.02)))
    struck(k, "#1d1b19", 81, 226, 30.6)
    dies_(k, k.number(4), 123, 280, 43.6, INK)
    pair(k, "WL", 88, 43.6, INK)
    tag(k, "Wild, Wonderful", 92, 226, 139.6, 17, INK, OLDSERIF)
    holes(k)
    dash(k, 260, 131, 19, h=7)


def _bluebird():
    """An eastern bluebird on a post, seen from the side, bill to the right; about 72 wide, 106 tall."""
    b, dk, o = "#2f62c4", "#173a86", "#d9672c"
    out = path("M18 62C12 76 4 94 0 108C6 110 11 108 13 103C17 92 24 80 32 70Z", dk)
    out += path("M44 9C52 6 60 10 62 17C65 26 65 36 62 48C59 64 48 78 34 80C22 81 15 72 17 60C19 44 26 32 33 22C36 15 39 11 44 9Z", b)
    out += path("M57 22C64 27 66 38 62 49C59 60 53 69 46 74C48 60 47 46 50 34C51 28 53 24 57 22Z", o) + path("M46 74C52 70 57 62 59 56C56 66 48 78 36 80C40 78 44 76 46 74Z", "#f5f1ea")
    out += path("M30 32C38 34 44 42 44 52C43 64 34 74 22 82C16 88 11 92 8 96C10 84 14 70 18 58C21 47 25 38 30 32Z", dk) + path("M30 38C36 42 38 50 36 58M26 46C31 50 32 58 30 66M22 56C26 60 26 68 24 74", "none", stroke="#6f9ae8", sw=1.3)
    out += path("M60 14L73 16.4L61 19.6Z", "#23262e") + circle(54.4, 15.2, 2.6, "#0f1116") + circle(53.7, 14.4, .8, WHITE) + path("M47 10C51 8 56 9 59 12", "none", stroke="#7fa6ea", sw=1.2)
    return out + path("M38 79L37 88M45 77L46 88M33 88.6H41M42 88.6H51", "none", stroke="#2a2220", sw=2)


@wv("Wildlife: Bluebird")
def bluebird(k):
    sky = path("M0 62C50 48 80 56 120 44C150 34 180 50 214 40C246 32 276 44 300 38V90H0Z", "#c9dcea") + path("M0 74C60 58 110 70 160 58C210 48 260 62 300 54V100H0Z", "#9dc2c4")
    field = path("M0 86C70 72 160 86 300 74V122H0Z", "#5aa64a") + _leaves(("#2f7a34", "#3f8f3c", "#5aa848", "#286a30"), (62, 80, 300, 100), 150, 8, (2, 5)) + path("M0 112C90 104 200 106 300 108V150H0Z", k.lin([(0, "#dcc452"), (1, "#5d8f34")]))
    fence = "".join(rect(x, 122 + i % 2, 5.6, 24, "#8a7a62") for i, x in enumerate(range(110, 296, 36))) + "".join(rect(100, y, 200, 3, "#a29278") for y in (127, 135))
    post = path("M34 118C44 114 60 114 70 118L72 150H32Z", "#7a4a36") + path("M34 118C44 114 60 114 70 118C60 122 44 122 34 118Z", "#b98a68") + "".join(line(x, 123, x - 1, 150, "#4a2a20", 1.1) for x in (41, 48, 55, 63))
    sheet(k, sky + field + fence + post, k.lin([(0, "#8fc6ee"), (.35, "#e8f2f8"), (1, "#f2f6ee")]))
    k.add(g(_bluebird(), 8, 25, 1))
    printed(k, "#2f8a46", 73, 227, 30, WHITE, 29, 2.4)
    dies_(k, k.number(4), 129, 270, 43.6, INK, s=7)
    pair(k, "BB", 88, 43.6, INK, flat=True, w=25)
    tag(k, "Wild Wonderful", 84, 216, 140, 17, WHITE, OLDSERIF, stroke="#4a5a4a", sw=1.4)
    holes(k)


def _elk():
    """A bull elk's head, neck and shoulders from the side, facing right; about 78 wide, 128 tall."""
    mane, coat, dk, bone = "#4a2a16", "#a8682e", "#24130a", "#c49a5a"
    rack = "M44 44C36 34 24 30 16 20C11 13 10 6 12 -2M21 26C16 24 10 24 4 26M15 17C10 14 4 13 -1 14M28 32C24 24 24 16 27 8M46 43C44 32 48 22 54 12C57 7 58 2 58 -4M50 26C55 24 60 20 63 14M46 36C52 37 58 35 63 30M55 10C52 5 50 0 50 -5"
    out = path("M38 50C26 58 10 70 0 92V134H54C60 118 60 100 56 84L58 68Z", mane) + path("M0 104C14 92 30 100 40 116C44 124 45 130 45 134H0Z", coat) + path("M16 74C22 84 24 96 22 108M28 64C34 76 37 90 36 104M40 60C46 72 48 88 47 104", "none", stroke="#6f4424", sw=2, opacity=.8)
    out += path(rack, "none", stroke=dk, sw=5, cap="round", join="round") + path(rack, "none", stroke=bone, sw=3.4, cap="round", join="round") + path(rack, "none", stroke="#ecd9ac", sw=.9, cap="round", join="round")
    out += path("M37 50C39 43 46 41 52 43C60 47 68 55 76 62C80 65 80.6 69 78 72C75 75 70 75.6 66 74C60 73 56 74 52 72C44 70 36 60 37 50Z", coat, stroke=dk, sw=.9)
    out += path("M66 74C70 75.6 75 75 78 72C80.6 69 80 65 76 62C72 62 69 64 68 67C67 70 66 72 66 74Z", "#7a4a26") + ellipse(76.6, 65, 1.7, 1.3, dk) + path("M77.6 70C74 71 70 70.6 67 69", "none", stroke=dk, sw=.9)
    return out + path("M40 46C34 42 28 42 23 46C28 52 35 54 41 52Z", coat, stroke=dk, sw=.9) + path("M38 47.6C34 45.6 30 45.6 27 47", "none", stroke="#e8cfa4", sw=1.2) + circle(55, 52.6, 2.3, "#120a06") + circle(54.4, 52, .7, WHITE) + path("M52 49.6C55 48.6 58 50 59.6 52", "none", stroke=dk, sw=.9)


@wv("Eastern Elk")
def elk(k):
    clouds = "".join(ellipse(x, y, a, b, WHITE, .75) for x, y, a, b in ((110, 52, 60, 14), (190, 44, 70, 16), (260, 56, 56, 14), (60, 60, 40, 12)))
    hills = path("M0 104C40 90 90 84 130 94C160 80 200 70 240 88C264 94 284 92 300 88V130H0Z", "#6f86b4") + path("M0 112C60 98 110 108 160 104C210 96 260 108 300 102V140H0Z", "#5a6f8f")
    trees = _leaves(("#b8302a", "#d2552c", "#8f2a24", "#d98a34"), (70, 104, 178, 132), 170, 11, (2, 4.8)) + _leaves(("#3f5a34", "#6a7a3a", "#b86a30", "#a03a28"), (178, 116, 300, 134), 130, 12, (1.6, 4))
    sheet(k, clouds + hills + trees + path("M0 132C80 126 200 132 300 128V150H0Z", "#c58a2e"), k.lin([(0, "#3f8cd8"), (.45, "#bcd8ee"), (.8, "#e6eef4"), (1, "#c5d4e2")]))
    k.add(clip(k, PANEL, g(_elk(), 0, 18, 1)))
    printed(k, "#2f8a46", 74, 227, 30, "#dcecdc", 29, 1.6)
    dies_(k, k.number(4), 144, 279, 45, INK, s=7)
    pair(k, "WE", 81, 45, INK, flat=True, w=31)
    tag(k, "Wild Wonderful", 84, 216, 139, 17, WHITE, OLDSERIF, stroke="#4a4038", sw=1.4)
    holes(k)


def _brookie(k):
    """A brook trout leaping, back arched to the left, head up at the right, tail in the splash."""
    body = "M66 6C52 6 32 14 20 34C8 56 6 86 16 112C20 118 28 118 32 112C28 92 30 72 40 54C48 40 60 30 74 24C80 21 82 14 78 9C74 5 70 5 66 6Z"
    out = path("M16 108C10 118 8 128 10 138C18 134 22 130 25 126C30 130 38 134 46 134C44 124 38 114 30 108Z", "#8f2a1c", stroke="#2a1410", sw=.8)
    out += path("M20 40C12 44 5 54 4 66C10 64 14 60 16 56Z", "#4a3524", stroke="#2a1410", sw=.7) + path("M44 50C52 54 56 62 55 72C48 70 42 64 39 58Z M32 78C39 84 41 92 39 100C33 96 30 90 29 84Z", "#e0512a", stroke="#2a1410", sw=.7) + path("M44 50C52 54 56 62 55 72M32 78C39 84 41 92 39 100", "none", stroke=WHITE, sw=1.3)
    out += path(body, k.lin([(0, "#3a3a24"), (.45, "#6a4a2a"), (.75, "#d8401f"), (1, "#f07a3a")], 0, .1, 1, .5), stroke="#2a1410", sw=.9)
    rr = random.Random(4)
    dots = ""
    for i in range(46):
        t = rr.uniform(.08, .95)
        cx, cy = 22 + 34 * (1 - t) ** 1.7, 20 + 90 * t
        dots += circle(round(cx + rr.uniform(-7, 7), 1), round(cy, 1), round(rr.uniform(.8, 1.7), 1), rr.choice(("#e9d27a", "#d84a34", "#e9d27a", "#8fb0c8")))
    out += clip(k, body, dots)
    out += path("M58 9C64 14 65 22 60 31", "none", stroke="#2a1410", sw=1.2) + circle(69, 12.4, 2.7, "#e8c23a", stroke="#1a100c", sw=.7) + circle(69, 12.4, 1.5, "#0c0806")
    return out + path("M80 12C76 17 72 19 66 20", "none", stroke="#2a1410", sw=1.2)


@wv("Wildlife - Brook Trout")
def brook_trout(k):
    bank = "".join(ellipse(x, y, a, b, c) + ellipse(x - a * .15, y - b * .3, a * .66, b * .4, "#d9d6dc", .6) for x, y, a, b, c in ((120, 34, 22, 10, "#9a93a4"), (170, 42, 26, 10, "#b0a9b4"), (226, 40, 24, 11, "#8f8a9a"), (276, 44, 26, 12, "#a59eac"), (90, 48, 18, 8, "#a8a0ae")))
    water = path("M0 54C80 46 200 58 300 50V150H0Z", k.lin([(0, "#8fb0a4"), (.5, "#a9c0b8"), (1, "#c4cfc8")])) + "".join(path(f"M{x} {y}q{w / 2} -4 {w} 0t{w} 0", "none", stroke=c, sw=2, opacity=.65) for x, y, w, c in ((60, 64, 28, "#6f948c"), (150, 70, 34, WHITE), (210, 62, 30, "#6f948c"), (90, 82, 30, WHITE), (180, 92, 36, "#7fa29a"), (80, 104, 30, "#7fa29a"), (150, 112, 40, WHITE), (220, 80, 30, WHITE), (110, 126, 40, "#8fb0a8")))
    rocks = "".join(ellipse(x, y, a, b, c) + ellipse(x - a * .1, y - b * .3, a * .7, b * .45, "#efeef0", .8) for x, y, a, b, c in ((258, 122, 30, 11, "#b9b6be"), (190, 126, 20, 6, "#a8a6ae"), (70, 80, 12, 5, "#b0a9b4"), (130, 62, 14, 5, "#c0bac4")))
    leaves = "".join(g(clubs.leaf(0, 0, 9, 22, r, "#3f6a34", "#27431f", .5), x, y) for x, y, r in ((44, 12, 60), (56, 16, 100), (30, 8, 30), (270, 14, 60), (286, 24, 110), (250, 10, 20), (292, 10, 150))) + "".join(ellipse(x, y, 5, 3, "#d98aa4", .9) for x, y in ((66, 14), (74, 20), (244, 18), (236, 13)))
    sheet(k, rect(0, 0, 300, 60, "#7f8a78") + bank + water + rocks + leaves)
    k.add(clip(k, PANEL, g(_brookie(k), 4, 24, 1.02) + "".join(circle(x, y, r, WHITE, .85) for x, y, r in ((12, 138, 3), (22, 142, 4), (36, 140, 3.4), (50, 144, 4), (58, 136, 2), (8, 128, 2)))))
    printed(k, "#e0452e", 72, 228, 30, "#4a1512", 29, 1.7)
    dies_(k, k.number(4), 128, 269, 45.6, INK, s=7.2)
    pair(k, "BT", 87, 45.6, INK, flat=True, w=24)
    tag(k, "Wild Wonderful", 84, 217, 140, 18, "#24332c", OLDSERIF)
    holes(k)


def _turtle(k):
    """A box turtle's head and neck close up, facing left, shell behind."""
    y, o, dk = "#e8b23a", "#c8641e", "#2c1a10"
    shell = path("M86 52C120 20 190 10 300 22V150H96C78 120 74 80 86 52Z", k.lin([(0, "#cfc06a"), (.4, "#8f8a34"), (1, "#5a4a1c")], 0, 0, 1, 1))
    r = random.Random(9)
    for i in range(26):
        x, yy = r.uniform(98, 292), r.uniform(24, 140)
        shell += path(f"M{x:.0f} {yy:.0f}q{r.uniform(10, 20):.0f} {r.uniform(-14, 4):.0f} {r.uniform(20, 34):.0f} {r.uniform(-4, 14):.0f}q-10 8 -{r.uniform(20, 32):.0f} 4Z", r.choice(("#e2cf52", "#3a2e14", "#a89a2e", "#e9dc7a", "#6a5a1c")), .75)
    shell += path("M120 30C116 60 118 100 130 150M176 18C170 56 176 104 190 150M236 16C232 60 238 110 250 150M92 78C150 66 230 62 300 70", "none", stroke="#3a2a10", sw=2.2, opacity=.7)
    neck = path("M52 56C70 52 86 58 94 70C104 92 104 126 92 150H54C60 132 56 112 48 100Z", "#7a4a1c")
    for i in range(44):
        t = r.random()
        x, yy = 58 + 38 * r.random(), 62 + 84 * t
        neck += ellipse(round(x, 1), round(yy, 1), 3, 2.4, r.choice((y, o, "#3a2010", "#e8d06a", "#b8481c")), .95)
    head = path("M8 62C14 50 30 42 46 42C64 42 78 50 80 66C82 82 74 94 62 100C48 106 32 104 24 96C16 90 9 84 7 76C6 70 6 66 8 62Z", k.lin([(0, "#8f7a2e"), (.4, y), (1, "#c86a1e")]), stroke=dk, sw=1.2)
    head += path("M7 74C18 84 34 86 52 82C62 80 70 82 76 86", "none", stroke=dk, sw=1.8, cap="round") + path("M12 88C22 96 38 100 54 98C64 96 70 92 74 86", "none", stroke="#f2d87a", sw=3, opacity=.8)
    head += "".join(ellipse(x, yy, a, b, c, .9) for x, yy, a, b, c in ((24, 54, 6, 3, "#f3df8a"), (34, 48, 5, 2.4, "#5a4418"), (58, 50, 6, 3, "#5a4418"), (70, 62, 4, 5, "#f3df8a"), (66, 76, 5, 3, "#d2541c"), (30, 80, 6, 2, "#f6ecb0"), (50, 90, 7, 2.6, "#8a3a14"), (32, 92, 6, 2.4, "#d2541c")))
    head += ellipse(11.6, 66, 1.6, 1.2, dk) + ellipse(46, 66, 12, 10.6, "#3a2412") + circle(46, 66, 8.4, "#d8341c") + circle(46, 66, 8.4, "none", stroke="#f08a4a", sw=1.2) + circle(46, 66, 4, "#120a08") + circle(43.8, 63.6, 1.5, WHITE)
    return shell + neck + head


@wv("Wildlife - Box Turtle")
def box_turtle(k):
    grass = _leaves(("#a8c05a", "#dfe48a", "#7a9a3e", "#cfd8b0"), (150, 4, 300, 40), 90, 4, (3, 9), .45)
    sheet(k, grass + g(_turtle(k), 6, -4, 1), k.lin([(0, "#bcd9ea"), (.3, "#e8efd8"), (1, "#c8d88a")], 0, 0, 1, .3))
    printed(k, "#e8692c", 73, 229, 34, "#7a2410", 30, 1.8)
    dies_(k, k.number(4), 136, 290, 53, INK, s=7.4)
    pair(k, "TU", 102, 53, INK)
    tag(k, "Wild and Wonderful", 87, 216, 140.6, 17, "#f6efc8", SANS, "400", "italic", stroke="#4a3a14", sw=1.2)
    holes(k)


# ------------------------------------------------------------------ state themes and causes

@wv("Friends of Coal")
def coal(k):
    sheet(k, "", "#0f0f11")
    k.add(g(clubs.friends_of_coal(INK, "#2a5fae"), 52.6, 74.4, 1.28))
    printed(k, WHITE)
    dies_(k, k.number(4), 142, 275, 43, WHITE, s=7)
    pair(k, "FC", 106, 43, WHITE, flat=True, w=24)
    tag(k, "Coal Keeps the Lights On!", 72, 228, 139, 13.6, WHITE)
    holes(k)
    dash(k, 267, 126, 12.6, WHITE)


@wv("In God We Trust")
def in_god(k):
    k.face = "#fafafa"
    k.add(clip(k, PANEL, rect(0, 0, 300, 31, "#1d2a72") + poly([(0, 0), (36, 0), (22, 31), (0, 31)], "#3f7ac0") + poly([(262, 0), (278, 0), (264, 31), (248, 31)], "#3f7ac0")),
          rect(6, 35.6, 288, 1.8, "#c9a84a"), rect(6, 133.6, 288, 1.8, "#c9a84a"))
    k.add(state(64, 85, 112, k.rad([(0, "#5a62c8"), (.7, "#2a2f86"), (1, "#1d1f5c")], .5, .55, .6), stroke="#c9a84a", sw=1.8))
    k.add(g(ins.wave(0, 0, 34, 21, .14, .8, .9), 9, 50, rotate=-8), path("M62 47C70 50 78 44 92 50L90 70C80 66 72 72 64 68Z", WHITE, stroke="#1f3f8a", sw=1.5), circle(77.6, 58.6, 4, "#c9a03c"), circle(77.6, 58.6, 2.4, "#3f7a3a"),
          line(42, 46, 72, 116, "#c9a84a", 2), line(60, 44, 36, 116, "#c9a84a", 2), star(52.6, 88, 9.4, "#ecd06a", stroke="#7a5a1c", sw=.7))
    k.over(lab(151, 26, "WEST VIRGINIA", 20, WHITE, 146, OLDSERIF, "700"))
    dies_(k, k.number(4), 155, 285, 44, INK, s=7.4)
    pair(k, "IG", 122, 44, INK, flat=True, w=25)
    tag(k, "IN GOD WE TRUST", 69, 232, 131, 17, RED, OLDSERIF)
    holes(k)


def _flag_state(k, cx=52, cy=76, w=72):
    """The state filled with a black and white canton, red stripes and one blue line."""
    bw, bh, d = STATE_SHAPES[WV]
    s = w / bw
    body = rect(-4, -4, 110, 100, WHITE) + "".join(path(f"M-6 {y}C24 {y - 22} 60 {y + 8} 108 {y - 34}V{y - 26}C62 {y + 16} 24 {y - 14} -6 {y + 8}Z", "#d3232b") for y in (30, 46, 80, 96, 112))
    body += path("M-6 64C24 42 60 72 108 30V38C62 80 24 50 -6 72Z", "#2a5fc0") + path("M-6 20H44L48 50C32 50 14 54 -6 66Z", INK) + "".join(star(x, y, 2.5, WHITE) for x, y in ((8, 50), (16, 44), (25, 40), (34, 36), (42, 32), (12, 57), (21, 51), (30, 47), (39, 44), (36, 28), (27, 32)))
    return g(clip(k, d, body) + path(d, "none", stroke="#d3232b", sw=1.4), round(cx - w / 2, 2), round(cy - bh * s / 2, 2), round(s, 4))


def _back_blue(k, x0=135):
    k.face = "#fafafa"
    k.add(clip(k, PANEL, rect(0, 0, 300, 37.6, "#111114") + rect(0, 117, 300, 3, "#2a5fc0") + rect(0, 120, 300, 30, "#111114")))
    k.add(_flag_state(k), lab(43, 52.6, "SUPPORT LOCAL", 6.4, "#2f5fa8", 49, SANS, "700"), lab(43, 59.4, "LAW ENFORCEMENT", 6.4, "#2f5fa8", 58, SANS, "700"))
    printed(k, WHITE)
    dies_(k, k.number(4), x0, x0 + 134, 45, INK, s=7.2)
    pair(k, "BL", 89, 45, INK, flat=True, w=25)
    tag(k, "Back the Blue", 93, 208, 138, 17, WHITE, OLDSERIF, style="italic")
    k.over(rect(73, 131.6, 12, 2, "#2f5fc0"), rect(216, 131.6, 12, 2, "#2f5fc0"))
    holes(k)


@wv("Back the Blue")
def back_blue(k):
    _back_blue(k)


@wv("Back the Blue Wounded in the Line of Duty or Surviving Spouse")
def back_blue_wounded(k):
    _back_blue(k)
    badge = path("M-13 -15C-8 -18 8 -18 13 -15L13.6 8C10 15 4 18 0 20C-4 18 -10 15 -13.6 8Z", "#2a1d10", stroke="#c9924a", sw=1.5) + "".join(line(0, -2, round(12 * math.sin(math.radians(a)), 1), round(-2 - 13 * math.cos(math.radians(a)), 1), "#c9924a", 1) for a in range(-80, 81, 20))
    k.over(g(badge + star(0, 6, 7.4, "#c9924a") + circle(0, 6, 2.6, "#2a1d10"), 34, 27, .94))


@wv("Whitewater Rafting")
def rafting(k):
    r = random.Random(6)
    woods = rect(0, 0, 300, 46, "#33402c") + _leaves(("#4a5a34", "#6a7a3e", "#263322", "#8a8a4a", "#3a4a2c"), (0, 0, 300, 34), 240, 21, (2.4, 7), .9)
    rocks = "".join(path(f"M{x} {y}l{w * .2:.0f} -{h}l{w * .5:.0f} -2l{w * .3:.0f} {h}Z", c) for x, y, w, h, c in ((0, 48, 60, 12, "#6a6558"), (52, 46, 40, 9, "#7f7866"), (110, 46, 46, 8, "#6a6558"), (200, 50, 60, 10, "#8a8272"), (250, 52, 60, 14, "#5f5a50"), (6, 66, 34, 8, "#8a8272")))
    water = path("M0 44C90 40 200 50 300 46V150H0Z", k.lin([(0, "#7f98a4"), (.5, "#9fb4bc"), (1, "#6f8890")]))
    for i in range(110):
        x, y = r.uniform(-10, 290), r.uniform(52, 144)
        w = r.uniform(10, 32)
        water += path(f"M{x:.0f} {y:.0f}q{w * .3:.1f} -{r.uniform(2, 6):.1f} {w * .55:.1f} -1q{w * .3:.1f} -{r.uniform(1, 4):.1f} {w * .45:.1f} 2", "none", stroke=r.choice(("#ffffff", "#e6eef0", "#4a626c", "#c9d8dc")), sw=round(r.uniform(1.4, 3.6), 1), opacity=round(r.uniform(.5, .95), 2), cap="round")
    sheet(k, woods + water + rocks)

    def paddler(x, y, vest, helmet, pad, s=1.0):
        out = path("M-5 14C-6 5 -4 0 0 0C4 0 6 5 5 14Z", vest) + circle(0, -4.4, 3.4, "#d9a88a") + path("M-4 -5C-4 -10 4 -10 4 -5Z", helmet) + line(-9, 9 + pad, 8, 3 - pad, "#e8e4d8", 1.4) + path("M-3 4C-6 5 -7 8 -6 9M3 4C6 4 7 5 6.4 4.6", "none", stroke="#d9a88a", sw=2, cap="round")
        return g(out, x, y, s)
    raft = path("M10 122C8 116 14 112 22 113L66 102C76 99 84 100 86 104C87 109 80 113 72 116L30 127C20 129 12 128 10 122Z", "#e2a21e", stroke="#7a4a0c", sw=1) + path("M16 119C34 118 58 110 78 104", "none", stroke="#8f5a12", sw=3) + path("M14 124C32 124 60 116 80 109", "none", stroke="#f7d068", sw=1.6)
    crew = paddler(30, 101, "#c8322a", "#e8d9b0", 2) + paddler(43, 97, "#2f5a3a", "#e8d9b0", 0) + paddler(56, 92, "#c8322a", "#e6e2d4", 1) + paddler(67, 82, "#2a4a2c", "#4fae5a", -3, 1.05) + paddler(75, 91, "#c8322a", "#d8a23a", 2)
    k.add(g(crew, 0, 2), raft, "".join(path(f"M{x} {y}q8 -7 16 0q8 -6 14 1", "none", stroke=WHITE, sw=3.4, cap="round") for x, y in ((6, 129), (36, 128), (66, 118))),
          g(path("M0 6C6 2 16 2 24 5C16 9 6 9 0 6Z", "#3a7ac0") + circle(12, -3, 2.4, "#e0b08a") + path("M9.4 -3.6C9.4 -7 14.6 -7 14.6 -3.6Z", "#e8d23a") + path("M9 5C9 1 15 1 15 5Z", "#c8322a") + line(2, -2, 22, 2, "#e8e4d8", 1), 72, 55))
    k.over(lab(151, 28, "WEST VIRGINIA", 18.4, "#f2f3f0", 154, SANS, "400", stroke="#2a3428", sw=1.2) + lab(151, 28, "WEST VIRGINIA", 18.4, "#f2f3f0", 154, SANS, "400") + path("M70 16C72 13 77 13 78 17M228 27C233 30 239 28 241 23", "none", stroke="#f2f3f0", sw=1.4, cap="round"))
    dies_(k, k.number(4), 137, 265, 42, INK, s=6.6)
    pair(k, "WR", 105, 42, INK, s=3.6)
    tag(k, "almost heaven", 93, 207, 131, 17, INK, SCRIPT, "400", "italic")
    k.over(path("M56 128C100 134 190 128 236 131", "none", stroke=INK, sw=.7))
    holes(k)


def _daisy(r, n=16):
    out = "".join(g(path(f"M0 -{r * .24:.1f}C-{r * .17:.1f} -{r * .5:.1f} -{r * .15:.1f} -{r * .92:.1f} 0 -{r:.1f}C{r * .15:.1f} -{r * .92:.1f} {r * .17:.1f} -{r * .5:.1f} 0 -{r * .24:.1f}Z", WHITE, stroke="#55565a", sw=.8) + line(0, round(-r * .4, 1), 0, round(-r * .8, 1), "#9a9b9f", .6), rotate=round(i * 360 / n, 1)) for i in range(n))
    return out + circle(0, 0, r * .26, "#d9d9d6", stroke="#55565a", sw=.8)


def _bee_top():
    """A honeybee from above, head up, wings swept back; 60 wide, 78 tall round its middle."""
    gd, dk = "#d98a1e", "#2a170c"
    out = path("M-9 -8L-22 -20M-10 -2L-25 -2M-8 6L-20 18M9 -8L22 -20M10 -2L25 -2M8 6L20 18", "none", stroke=dk, sw=1.8, cap="round")
    out += path("M0 4C10 4 13 14 12 24C11 34 5 42 0 45C-5 42 -11 34 -12 24C-13 14 -10 4 0 4Z", gd, stroke=dk, sw=1) + "".join(path(f"M-{w} {y}C-4 {y + 3} 4 {y + 3} {w} {y}L{w - .6} {y + 3.6}C4 {y + 6.6} -4 {y + 6.6} -{w - .6} {y + 3.6}Z", dk) for y, w in ((12, 11), (20, 12), (28, 11), (35, 8)))
    wing = path("M-6 -8C-20 -2 -30 14 -32 30C-24 32 -14 22 -8 8C-6 2 -5 -3 -6 -8Z", "#f6ead0", .94, stroke="#7a5a2a", sw=.9) + path("M-8 -4C-16 8 -24 18 -30 28M-10 2C-14 12 -20 20 -25 27", "none", stroke="#a9854a", sw=.7)
    out += wing + g(wing, 0, 0, -1, sy=1)
    out += "".join(circle(round(9 * math.cos(a), 1), round(-6 + 9 * math.sin(a), 1), 3.4, "#c9862e") for a in (i * math.pi / 6 for i in range(12))) + circle(0, -6, 9, "#b06a22") + path("M-5 -9C-2 -12 2 -12 5 -9", "none", stroke="#f0c878", sw=1.6)
    return out + ellipse(0, -18, 6.8, 5.4, "#5a3214", ) + ellipse(-5, -18.6, 2.2, 3.4, "#150c08") + ellipse(5, -18.6, 2.2, 3.4, "#150c08") + path("M-2 -22L-8 -30L-12 -29M2 -22L8 -30L12 -29", "none", stroke=dk, sw=1.3)


def _sketch_rose(s=1):
    c = "#8d8e92"
    out = circle(0, 0, 16, "#f4f4f3", stroke=c, sw=.9) + path("M-4 0C-4 -4 4 -4 4 1C4 6 -6 6 -7 0C-8 -8 7 -9 9 0C10 9 -9 11 -12 2C-14 -9 4 -15 12 -7M-15 4C-20 10 -12 18 -4 16M15 3C21 8 14 18 4 16M-10 -12C-6 -20 8 -20 11 -11", "none", stroke=c, sw=1)
    return g(out, s=s)


@wv("Protect Pollinators")
def pollinators(k):
    soft = g(_daisy(30, 14), 270, 24, opacity=.55) + g(_daisy(24, 12), 232, 12, opacity=.45) + g(_daisy(26, 14), 14, 132, opacity=.6) + g(_daisy(22, 12), 74, 14, opacity=.5) + g(_sketch_rose(1.2), 236, 124, opacity=.8) + g(_sketch_rose(1.0), 272, 132, opacity=.7) + g(_daisy(22, 13), 96, 136, opacity=.45) + "".join(g(clubs.leaf(0, 0, 8, 22, a, "#eeeeec", "#9a9b9f", .7), x, y, opacity=.7) for x, y, a in ((206, 134, -60), (214, 116, -20), (290, 108, 30), (252, 104, 10)))
    sheet(k, soft)
    k.add(g(_daisy(47, 18), 44, 74), g(_bee_top(), 46, 76, 1.14, rotate=-6))
    printed(k, k.lin([(0, "#d3302a"), (.55, "#e8782a"), (1, "#f0b83a")]), 72, 230, 32.4, WHITE, 29, 2.6)
    dies_(k, k.number(4), 140, 281, 46, INK, s=7)
    pair(k, "BE", 106, 46, INK, flat=True, w=25)
    tag(k, "Protect Pollinators", 88, 212, 140, 17, "#3a3218", SCRIPT, "700", "italic", stroke="#e8d06a", sw=.5)
    holes(k)


@wv("9-11 Commemorative")
def nine_eleven(k):
    sky = path("M0 0H112C104 20 96 34 84 42C60 56 30 58 0 62Z", "#2a55a4") + "".join(star(x, y, r, WHITE, rot=-90 + t) for x, y, r, t in ((20, 18, 9, 10), (48, 12, 7.4, -8), (74, 24, 8.6, 14), (34, 38, 8, -12), (62, 46, 7, 8), (16, 52, 6.4, 0), (92, 8, 6.4, 10)))
    bands = path("M112 0H300V14C250 22 190 6 118 16Z", "#d3232b") + path("M104 42C160 30 210 26 252 34C232 40 190 38 150 46C134 48 118 48 104 42Z", "#d3232b", .85) + path("M118 16C190 6 250 22 300 14V24C250 32 190 20 114 28Z", WHITE)
    fade = rect(0, 30, 300, 40, k.lin([(0, "#ffffff", 0), (1, "#ffffff", 1)])) + rect(0, 69.6, 300, 80, WHITE)
    sheet(k, sky + bands + fade)
    printed(k, INK, 79, 226, 30, WHITE, 28.6, 3)
    dies_(k, k.number(4), 137, 265, 47.6, INK, s=6.6)
    k.over(dies.run("9", 105, 47.6, 25, 27, 4.8, 25, INK) + dies.run("11", 107, 83.6, 9, 27, 4.8, 13, INK))
    k.over(lab(42, 83.6, "We will not", 14.4, INK, 70, SCRIPT, "400", style="italic") + lab(54, 102, "Forget...", 14.4, INK, 48, SCRIPT, "400", style="italic"))
    tag(k, "September 11, 2001", 76, 229, 138.6, 18, INK, SCRIPT, "400", "italic")
    holes(k)
    dash(k, 268, 133)


def _ribbon(c="#f2a7ae", dk="#b85a6a", ink=INK):
    """An awareness ribbon with one end folded over the other; 56 wide, 104 tall."""
    left = path("M28 2C14 2 8 14 12 28C16 42 32 66 52 96L40 92L36 104C22 78 6 50 3 30C0 12 10 -4 28 -4C46 -4 56 12 53 30C50 50 34 78 20 104L16 92L4 96C24 66 40 42 44 28C48 14 42 2 28 2Z", c, stroke=ink, sw=1.5, join="round")
    return left + path("M20 52C26 62 34 76 42 90M12 16C14 9 20 5 28 5", "none", stroke=dk, sw=1.6, cap="round")


@wv("Breast Cancer Awareness")
def breast_cancer(k):
    k.face = "#fafafa"
    k.add(clip(k, PANEL, rect(0, 0, 80, 150, k.lin([(0, "#c4c8cc"), (.5, "#d5d8db"), (1, "#b4b8bd")], 0, 0, 1, 1)) + rect(79, 0, 7.6, 150, "#2f423f")))
    k.add(g(_ribbon(), 16, 24, .99), state(268, 26, 40, "#f0909c", stroke="#7a3a44", sw=2))
    struck(k, "#f0909c", 84, 218, 29.6, "#5a2a32")
    dies_(k, k.number(4), 138, 264, 47, INK, s=5.8)
    pair(k, "CA", 105, 47, INK, w=25, s=3.8)
    tag(k, "Breast Cancer Awareness", 89, 226, 139, 14, INK, SCRIPT, "700", "italic")
    holes(k)
    dash(k)


def _jig(cx, cy, s, c, rot=0):
    """One jigsaw piece with two tabs and two blanks, 2s across."""
    d = "M-10 -10H-3C-5 -13 -4 -17 0 -17C4 -17 5 -13 3 -10H10V-3C7 -5 3 -4 3 0C3 4 7 5 10 3V10H3C5 7 4 3 0 3C-4 3 -5 7 -3 10H-10V3C-13 5 -17 4 -17 0C-17 -4 -13 -5 -10 -3Z"
    return g(path(d, c, stroke="#ffffff", sw=1.2), cx, cy, s, rotate=rot)


@wv("Character Education")
def character(k):
    blue, red = "#3aa4dc", "#d8392e"
    bits = "".join(_jig(x, y, s, c, r) for x, y, s, c, r in ((92, 18, 1.0, blue, 8), (112, 40, .85, blue, 30), (14, 20, 1.1, blue, 0), (12, 132, 1.0, blue, 10), (258, 26, .95, blue, 12), (278, 40, .95, red, -14), (262, 48, .7, blue, 40), (180, 12, .8, blue, 5), (276, 134, 1.0, red, 16), (252, 128, 1.0, red, -10), (262, 112, .7, blue, 20), (74, 136, .9, blue, 0), (232, 140, .9, red, 30), (292, 14, .8, red, 0)))
    sheet(k, bits)
    apple = path("M46 42C34 30 12 36 9 62C6 92 20 126 38 132C44 134 48 131 54 131C62 134 74 130 82 112C92 88 90 56 78 42C68 34 54 38 46 42Z", red, stroke="#5a1410", sw=1.4)
    seams = path("M10 74C30 70 40 78 60 74S84 78 90 72M12 96C34 92 52 100 86 94M34 38C36 60 30 84 38 130M62 38C58 64 66 90 60 130", "none", stroke="#f0a09a", sw=.8, opacity=.6)
    k.add(apple, seams, path("M50 44C50 32 54 22 62 14", "none", stroke="#3a2414", sw=4.4, cap="round"), path("M54 26C40 24 30 16 28 8C42 4 54 12 58 22Z", "#3f9a3c", stroke="#1d4a20", sw=1.2))
    for i, (t, sz, w) in enumerate((("Citizenship", 9, 54), ("Respect", 10.4, 50), ("Trustworthiness", 7.6, 65), ("Responsibility", 7.4, 54), ("Caring", 10, 42), ("Fairness", 9.6, 53))):
        k.add(lab(46.6, (69, 78, 87, 95.6, 106, 116)[i], t, sz, WHITE, w))
    struck(k, "#d8392e", 90, 226, 30, "#2a1512")
    dies_(k, k.number(4), 140, 265, 47, "#2f5f8f", s=6)
    pair(k, "CE", 104, 47, "#2f5f8f", s=4.4)
    k.over(lab(148, 139, "Character Education", 17, "#d8392e", 160, OLDSERIF, "900", stroke="#2a1512", sw=2) + lab(148, 139, "Character Education", 17, "#d8392e", 160, OLDSERIF, "900"))
    holes(k)


@wv("Cure Childhood Cancer")
def childhood(k):
    clouds = "".join(ellipse(x, y, a, b, c, o) for x, y, a, b, c, o in ((60, 40, 80, 10, "#7f9aa0", .6), (200, 48, 100, 9, "#8a9c8c", .55), (260, 64, 60, 7, "#6a7a6a", .5), (150, 70, 90, 7, "#f7d36a", .8), (90, 86, 80, 6, "#e89a34", .7), (230, 88, 80, 7, "#f2b84a", .8), (170, 100, 110, 5, "#d98a34", .6)))
    land = path("M0 108C50 96 120 104 170 102C220 98 262 106 300 100V150H0Z", "#6f7f5a") + path("M0 120C70 110 160 120 300 114V150H0Z", "#4a6a40") + path("M0 132C90 124 200 134 300 128V150H0Z", "#35542f")
    sheet(k, clouds + land + emblems.fir(270, 146, 30, "#24401f") + emblems.fir(286, 148, 22, "#2f4f28"), k.lin([(0, "#a9bdb8"), (.3, "#d9c878"), (.6, "#eca93c"), (1, "#c87a34")]))
    k.add(clip(k, PANEL, poly([(214, 0), (300, 0), (300, 46)], "#f0d432")))
    k.over(lab(263, 24, "Unite & Fight", 9, INK, 48, "'Comic Sans MS','Marker Felt',sans-serif", "700", rotate=29))
    k.add(g(_ribbon("#f3c92c", "#b8861a", "#7a5a14"), 17, 8, .98), state(42, 32, 24, "#23262c"))
    k.add(lab(38, 108, "WVKids", 13, "#4fb0c8", 52, "'Comic Sans MS','Marker Felt',sans-serif", "700", stroke="#22404a", sw=1.4) + lab(38, 116.6, "CANCER", 6, "#dfe6dc", 34, SANS, "400") + lab(38, 123.4, "CRUSADERS", 6, "#dfe6dc", 38, SANS, "400"))
    kid = "'Comic Sans MS','Marker Felt','Chalkboard SE',sans-serif"
    k.over(lab(150, 31, WV, 25, "#22304a", 148, kid, "700"))
    dies_(k, "CC" + k.number(4), 76, 279, 47, INK, s=7)
    k.over(lab(150, 128, "Cure Childhood Cancer", 16, "#f3e23a", 164, kid, "700", stroke="#4a4a1c", sw=.7))
    holes(k)


@wv("Educator")
def educator(k):
    k.face = "#fafafa"
    ap = path("M32 58C22 50 8 54 5 70C2 88 14 112 26 116C32 118 34 115 39 115C45 115 47 118 53 116C66 111 75 90 72 72C69 54 54 50 44 58C40 60 36 60 32 58Z", k.rad([(0, "#f2555a"), (.5, "#d8202a"), (1, "#8f0f1a")], .32, .3, .8), stroke="#6a0c14", sw=.8)
    ap += ellipse(24, 70, 6, 7, WHITE, .65) + path("M39 60C39 54 42 48 48 45", "none", stroke="#3a2414", sw=2.6, cap="round") + path("M50 42C34 42 20 32 16 14C34 14 52 24 54 40Z", "#3fae82", stroke="#1f6a4c", sw=.9) + path("M22 18C32 24 42 32 50 41", "none", stroke="#1f6a4c", sw=.9)
    k.add(g(ap, 5, 0, 1))
    ruler = rect(15, 120.6, 271, 20.4, "#f3cf2c", stroke=INK, sw=1.3) + "".join(line(round(15 + i * 4.24, 1), 121, round(15 + i * 4.24, 1), 128 if i % 8 == 0 else (125.6 if i % 4 == 0 else 124), INK, .5) for i in range(1, 64))
    k.add(ruler)
    printed(k, INK, 79, 222, 28.6)
    dies_(k, k.number(4), 103, 230, 47, INK, s=6.4)
    pair(k, "ED", 238, 47, INK, w=25, s=4.2)
    tag(k, "Education is a great investment", 75, 226, 138, 12, INK, OLDSERIF)
    k.over(rect(268, 135, 12, 4, INK))
    holes(k)


@wv("FFA - 4H")
def ffa(k):
    standard(k, "Wild, Wonderful", 85, 216, 17, bars=((6, 80), (220, 249)))
    k.add(rect(0, 39, 58, 4, "#fafafa"), g(badges.corn_seal(), 31, 72, .66), g(motifs.clover("#1d8a4a"), 53, 80, .74))
    dies_(k, k.number(4), 137, 264, 51, NAVY, s=5.8)
    pair(k, "BR", 104, 51, NAVY, w=25, s=3.8)
    holes(k)


@wv("Organ Donor")
def organ_donor(k):
    standard(k, "ORGAN DONORS SAVE LIVES", 71, 229, 11.6, family=SANS, bars=((6, 57), (244, 294)), y=136)
    k.add(g(clubs.donate_life("#6fb2d4", "#a4cc2c"), 48, 82, 1.62))
    dies_(k, k.number(4), 137, 264, 51, NAVY, s=5.8)
    pair(k, "DL", 106, 51, NAVY, w=25, s=3.8)
    holes(k)


@wv("United We Stand")
def united(k):
    standard(k, "UNITED WE STAND", 84, 216, 17, bars=((6, 80), (218, 247)), name=None)
    k.add(state(74, 72, 128, "#e0a030", stroke=WHITE, sw=2), state(74, 72, 128, "none", stroke="#e0a030", sw=.5))
    k.add(g(ins.wave(0, 0, 72, 44, .13, .4, .9, red="#b8202c", blue="#22336a"), 14, 58, rotate=-4))
    printed(k, "#e8b03a", 86, 229, 30, NAVY, 28, 2)
    dies_(k, k.number(4), 138, 265, 52.6, NAVY, s=5.8)
    pair(k, "US", 106, 52.6, NAVY, w=24, s=3.8)
    holes(k)
