"""North Carolina's picture plates, part one: the standard backgrounds, the
Smokies, the Parkway, the Appalachian Trail and the frog, turtle and pet
plates. nc_scenes2 has the museums, the Revolution and the coast; nc_scenes3
the woods, streams and parks; nc_scenes4 the stock car plates."""

import math
import random

import clubs
import dies
from al_college import sm
from kit import SANS, circle, ellipse, g, line, path, poly, rect, star
from lettering import lab
from nc_base import BLUE, bottom, flight, nc, serial, stack
from newengland import clip

WHITE, INK = "#ffffff", "#15181a"
OLDSERIF = "'Times New Roman',Times,Georgia,serif"
GEORGIA = "Georgia,'Times New Roman',serif"
NARROW = "'Arial Narrow','Helvetica Neue',Arial,sans-serif"
SCRIPT = "'Snell Roundhand','Apple Chancery','Segoe Script','Brush Script MT',cursive"
BRUSH = "'Brush Script MT','Segoe Script','Snell Roundhand',cursive"
HUMAN = "'Gill Sans','Gill Sans MT','Trebuchet MS',Optima,sans-serif"


# ------------------------------------------------------------------ helpers

def blob(pts, fill, k=.36, **kw):
    """A smooth closed shape through "x,y x,y! x,y" (! is a corner)."""
    return path(sm(pts, k=k), fill, **kw)


def pen(pts, c, sw=1, **kw):
    return path(sm(pts, close=False), "none", stroke=c, sw=sw, cap="round", join="round", **kw)


def scene(k, *art, box=None, rx=9, face=WHITE, edge=None):
    """Full-colour art, running to the plate's edge or, with `box`
    (x0, y0, x1, y1), printed as an inset panel with rounded corners."""
    k.face = face
    body = "".join(art)
    if box:
        x0, y0, x1, y1 = box
        body = clip(k, body, f"M{x0 + rx} {y0}H{x1 - rx}Q{x1} {y0} {x1} {y0 + rx}V{y1 - rx}Q{x1} {y1} {x1 - rx} {y1}H{x0 + rx}Q{x0} {y1} {x0} {y1 - rx}V{y0 + rx}Q{x0} {y0} {x0 + rx} {y0}Z")
        if edge:
            body += rect(x0, y0, x1 - x0, y1 - y0, "none", rx, stroke=edge, sw=.9)
    k.add(body)


def window(k, x0, y0, x1=310, y1=121, fill="#f4f6f8", rx=8, **kw):
    """The pale block behind the number; it usually runs off the right edge."""
    k.add(rect(x0, y0, x1 - x0, y1 - y0, fill, rx, **kw))


def number(k, x0, x1, y=41, h=69, fill=BLUE, s=6.9, inner=None, n=4, chars=None, **kw):
    serial(k, chars or k.number(n), x0, x1, y, h, s, fill, inner=inner or ("#5f7fe0" if fill == BLUE else "#3a4045"), **kw)


def tufts(x0, x1, y, h, c, n=40, seed=1, lean=3, sw=.8, **kw):
    """Blades of grass along a line."""
    r = random.Random(seed)
    d = ""
    for _ in range(n):
        x, hh, ll = r.uniform(x0, x1), h * r.uniform(.5, 1.1), r.uniform(-lean, lean)
        d += f"M{x:.1f} {y + r.uniform(-1, 1):.1f}q{ll * .2:.1f} {-hh * .6:.1f} {ll:.1f} {-hh:.1f}"
    return path(d, "none", stroke=c, sw=sw, cap="round", **kw)


def spruce(x, base, h, c, w=None, seed=0):
    """A conifer with ragged, drooping boughs."""
    r = random.Random(seed + int(x * 7))
    w = w or h * .5
    left, right = [], []
    n = max(5, int(h / 4))
    for i in range(1, n + 1):
        t = i / n
        yy = base - h + h * .94 * t
        ww = w / 2 * t * r.uniform(.8, 1.12)
        left.append((x - ww, yy + h * .02, x - ww * .45, yy - h * .015))
        ww = w / 2 * t * r.uniform(.8, 1.12)
        right.append((x + ww, yy + h * .02, x + ww * .45, yy - h * .015))
    pts = [(x, base - h)] + [p for a in right for p in ((a[0], a[1]), (a[2], a[3]))] + [(x + .8, base), (x - .8, base)]
    pts += [p for a in reversed(left) for p in ((a[2], a[3]), (a[0], a[1]))]
    return poly(pts, c)


# ------------------------------------------------------------ state backgrounds

@nc("In God We Trust")
def in_god(k):
    face = "#eef2f4"
    navy = k.lin([(0, "#141b33"), (.35, "#1f2f66"), (.6, "#151d3a"), (1, "#22357c")], 0, 0, 1, .35)
    flag = rect(0, 0, 200, 110, navy) + path("M58 0C70 14 82 22 98 30C110 36 124 40 140 44L150 30C120 26 98 16 82 0Z", "#2c4796", .75) + path("M0 22C20 34 30 52 34 70L0 96Z", "#0f1730", .5)
    flag += "".join(star(x, y, r, "#e4e8ee", .42, rot=a) for x, y, r, a in ((37, 14.5, 8.4, -100), (26, 34, 9, -96), (58, 35, 8.4, -86), (66, 8, 7.6, -80), (99, 12, 8.6, -100), (12, 51, 7, -80), (12, 12, 5, -90), (95, 44, 7, -70), (128, 10, 6, -80)))
    # the stripes sweep off to the right behind the motto
    flag += path("M136 0C146 12 160 26 186 32C220 38 262 30 300 44V0Z", k.lin([(0, "#c9d0d8"), (.4, "#f6f7f8"), (1, "#e3e7ea")], 0, 0, 1, .3))
    flag += path("M150 0C160 12 176 20 200 22C232 24 262 12 300 30V44C262 28 226 38 190 32C164 27 150 14 142 0Z", k.lin([(0, "#7e1a26"), (.35, "#c92835"), (.7, "#e2525a"), (1, "#c02a36")], 0, 0, 1, .2))
    flag += path("M196 0C214 8 238 8 262 4L276 0Z", k.lin([(0, "#a8202c"), (1, "#dc4650")], 0, 0, 1, 0))
    white = path("M0 96C10 72 26 54 44 44C58 37.6 72 37.4 84 42C96 56 92 80 90 104L112 100.4V36H300V150H0Z", face)
    under = blob("90,104! 89,93 92,82 97,75 105,80 112,86! 112,100.4!", "#27315a") + star(107, 91, 7, "#e4e8ee", .42, rot=-80)
    # brow, cheek and nape shading
    head = blob("40,56.6 50,52.2 61,51.4 66.6,53.6 58,56 49,59.4 45,58.4", "#9fa8ad") + blob("21,71 24,64 28,58.6 34,56.6 27,64 24,71", "#b4bcc1") + pen("23,59 30,56.4 38,55.4 46,58", "#55606a", 1)
    head += blob("70,46 73,42.6 77,41.6 72,48", "#b8c0c5") + pen("32,72 38,75 46,73.4", "#c3cbd0", 1.6) + pen("14,82 24,88 36,90", "#dfe5e8", 2) + pen("30,98 44,104 60,103 74,98", "#dde3e7", 2.4)
    head += circle(38, 62, 6.6, WHITE, stroke="#23282e", sw=1.7) + circle(38, 62, 4.2, "#d6dce0", stroke="#4a5158", sw=.7) + circle(38, 61.6, 2.5, "#101418") + circle(39, 60.6, .8, WHITE)
    beak = blob("69,50 75,45 85,42.2 96,44.4 104.6,53 108,63 107.4,73 105,81! 102,77.4 97,76 88,77.8 74,79.4 60,82 49,84.4! 48,82! 56,76 64,69 68,60", k.lin([(0, "#fbe35c"), (.55, "#f4d02e"), (1, "#dba81e")], 0, 0, .5, 1), stroke="#5a4a18", sw=.9)
    beak += pen("51,83 62,79 70,73.4! 74,72 80,72.6 89,69.6 98,71 105,78.6", "#5a4a18", 1) + blob("76,59! 77,54 81,50.4 80.6,53 78,55", "#2a2410") + path("M84 45C94 46 101 53 104 63", "none", stroke="#fdf2a8", sw=2.2, cap="round", opacity=.8)
    scene(k, flag, white, under, head, beak, box=(8, 7, 292, 143), face="#fbfcfd", edge="#c9cfd4")
    k.add(rect(111, 38, 178, 78, face, 8))
    k.over(lab(152, 31.4, "IN GOD WE TRUST", 16.6, "#f8ea5e", 183, OLDSERIF, "700", stroke="#2a2a2a", sw=.9))
    number(k, 122, 255, 41.6, 69)
    stack(k, "SA", 280, 42, 16, 28, 4.2, 10, "#23407a")
    bottom(k, "#d8343c", 136.4, 247, 27, 150.5)


def quill(c="#d8452a", dk="#8f1f1a", lt="#f08a4a"):
    """A goose quill, point down at the left; about 64 by 38."""
    r = random.Random(5)
    out = blob("6,31 12,22 24,14 38,8 50,5 61,0! 60,5 63,6! 57,12 60,13! 50,20 40,25 28,29 18,31", c)
    for i in range(24):
        t = i / 24
        x, y = 9 + 50 * t, 30.4 - 28 * t
        out += line(round(x, 1), round(y, 1), round(x + r.uniform(5, 9), 1), round(y - 5 * (1 - t) - 1, 1), lt if i % 3 else dk, .6, .8) + line(round(x, 1), round(y, 1), round(x + r.uniform(4, 8), 1), round(y + 4.5 * (1 - t * .6), 1), dk if i % 2 else lt, .6, .7)
    return out + pen("-1,39 8,31 22,22 40,13 60,1", dk, 1.3) + path("M-1 39L4 33.4L6 35Z", dk)


@nc("First in Freedom")
def freedom(k):
    k.face = k.lin([(0, "#cfd2dc"), (.5, "#dfe2e9"), (1, "#c6cad5")], 0, 0, 1, 1)
    k.add("".join(rect(0, y, 300, 1, "#4fa8d8", opacity=.9) for y in (120.4, 147)), rect(0, 5.6, 300, .8, "#b4b8c4"))
    for x, t in ((101.6, "May 20, 1775"), (207, "April 12, 1776")):
        k.add(lab(x, 19, t, 12, "#3548a4", 75, GEORGIA, "700", style="italic"))
    k.over(lab(76, 36.6, "FIRST", 16.6, "#c8202c", 64, OLDSERIF, "700") + lab(131, 36.6, "IN", 16.6, "#c8202c", 24, OLDSERIF, "700") + lab(208, 36.6, "FREEDOM", 16.6, "#c8202c", 110, OLDSERIF, "700"), g(quill(), 114, 3.4, .98))
    number(k, 13, 287, 43, 70, s=6.2, chars=dies.letters(k.slug, 3) + k.number(4))
    bottom(k, "#b81a24", 143, 270, 27, 151)


# ---------------------------------------------------------------- the mountains

@nc("Great Smoky Mountains")
def smokies(k):
    navy = "#16212e"
    r = random.Random(3)
    ridge = path("M0 35C14 28 26 27 40 25C48 24 54 20 60 20C68 20 76 28 88 30C102 31 114 30 128 28C146 26 160 30 178 28C196 24 214 22 232 26C248 30 262 24 280 16C290 14 296 18 300 20V150H0Z", k.lin([(0, "#74bb4a"), (1, "#5da23a")]))
    far = path("M0 40C30 34 60 32 90 36C120 40 140 38 170 40V60C120 52 60 46 0 56Z", "#8ccc62", .45)
    pts = [(0, 67), (10, 63), (20, 58), (21, 52), (25, 46), (31, 45), (36, 49.6), (39, 58.6), (48, 62), (57, 68), (64, 71), (68, 76.6), (78, 81.6), (84, 85.4), (88.6, 86), (91.4, 90), (91, 96), (88.6, 100.4), (80, 103.4), (67, 107.6), (61, 112.6), (52, 116), (47, 119.6), (47, 123), (0, 123)]
    bear = path(sm([(x, y, i in (2, 7, 14, 21, 22, 23, 24, 0)) for i, (x, y) in enumerate(pts)], k=.3), navy)
    fur = ""                              # guard hairs along the brow, chin and chest
    for (x0, y0), (x1, y1) in zip(pts[:-3], pts[1:-2]):
        n = max(2, int(math.hypot(x1 - x0, y1 - y0) / 1.7))
        nx, ny = y1 - y0, x0 - x1
        m = math.hypot(nx, ny)
        for i in range(n):
            t = (i + r.random()) / n
            x, y, h = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, r.uniform(.6, 1.7)
            fur += f"M{x:.1f} {y:.1f}l{nx / m * h - (x1 - x0) / m * .8:.1f} {ny / m * h - (y1 - y0) / m * .8:.1f}"
    bear += path(fur, "none", stroke=navy, sw=.8, cap="round")
    bear += pen("70.6,82.6 74,84.6 76.4,88.6 79,91.6 80.6,96 80,100", "#7cb45a", 1.3) + pen("83,86.6 86,85.8 88,87.4", "#7cb45a", .9) + blob("85.6,89 88.4,88 90,90 88,91.6", "#05090e")
    bear += pen("26,52 29,49 33,50 35,55", "#2c3c4c", 1.4) + pen("57,75 61,75.6 64,78", "#33465a", 1.3) + circle(61.6, 77.4, 1.2, "#05090e") + pen("8,74 22,72 34,76 44,84", "#22313f", 2, opacity=.8) + pen("16,96 30,98 44,106", "#22313f", 2, opacity=.8)
    scene(k, rect(0, 0, 300, 60, k.lin([(0, "#4aa6da"), (1, "#8fd0ea")])), ridge, far, bear, rect(0, 122, 300, 28, navy))
    window(k, 104.5, 36, y1=122.4)
    k.over(lab(100, 23.6, "Friends", 20.6, "#1b3247", 71, GEORGIA, "700"), lab(145.6, 16.6, "OF", 5.4, "#1b3247", 8, GEORGIA, "700"), lab(145.6, 22.6, "THE", 5.4, "#1b3247", 11, GEORGIA, "700"), lab(195.6, 23.6, "Smokies", 20.6, "#1b3247", 83, GEORGIA, "700"))
    number(k, 118, 257, 43, 73)
    stack(k, "SM", 282, 49, 17, 28, 4.4, 9, "#25449a")
    bottom(k, "#62bfe8", 146.4, 262, 28, 149)


@nc("Blue Ridge Parkway")
def parkway(k):
    navy, gold = "#2f3066", "#e8a63a"
    r = random.Random(8)
    tree = pen("15.4,39 15.2,60 14.6,84 14,100", navy, 1.8)
    for y, a, b, h in ((45.4, 4, 6, 1.8), (56, 7, 16, 3.2), (59.6, 7, 3, 2.4), (72.6, 5, 15, 2.8), (76.6, 7, 5, 2.4), (83, 12, 24, 3.2), (86.6, 10, 25, 2.2), (90.6, 11, 4, 2), (93, 6, 12, 2.4)):
        out = [(15 - a, y + .6)] + [(15 - a + (a + b) * i / 7, y - h * r.uniform(.5, 1.1)) for i in range(1, 7)] + [(15 + b, y)] + [(15 + b - (a + b) * i / 7, y + h * r.uniform(.3, .9)) for i in range(1, 7)]
        tree += path(sm([(x, yy, False) for x, yy in out], k=.3), navy)
        tree += "".join(circle(round(15 - a + (a + b) * r.random(), 1), round(y + h * r.uniform(-.9, .7), 1), round(r.uniform(.8, 1.6), 1), navy) for _ in range(8))
    hills_ = path("M0 95C8 96 14 102 22 98C36 97 48 95 60 94C68 92 74 88 79 86C84 86 88 91 91 91.6C94 88 97 91 100 95C104 98 110 101 118 103V126H0Z", k.lin([(0, "#3a3b78"), (1, navy)]))
    hills_ += pen("60,94 70,96 80,92 88,97 98,97 108,103", "#4c4e8e", 1.2, opacity=.7) + path("M80 87C82 94 78 100 84 104C92 100 88 92 86 89Z", "#26275a", .7)
    road = path("M31.6 105.6C52 106 70 108.6 84 112C94 115 102 118.6 108 122H66C58 115 48 109.6 31.6 105.6Z", k.lin([(0, "#f2c06a"), (1, gold)])) + pen("44,107 60,111 76,117 84,122", "#fbe3b0", .7, opacity=.8)
    scene(k, rect(0, 0, 300, 150, k.lin([(0, "#e6a02e"), (.55, "#f0b44c"), (.72, "#f4c060"), (1, gold)])), hills_, road, path("M0 97C12 102 26 110 34 122H0Z", navy), tree, rect(0, 122, 300, 28, "#2f5136"))
    window(k, 106.6, 35, 294, 122, rx=5)
    k.over(lab(150.6, 22.6, "SHARE THE JOURNEY", 16.4, "#2f3066", 135, NARROW, "700"))
    k.add(lab(60, 49, "Blue Ridge", 14, "#5d6a2c", 60, SCRIPT, "700"), lab(74.4, 66, "Parkway", 18, "#5a5486", 59, SCRIPT, "700", stroke="#f7e4c0", sw=1.6), lab(74, 65.6, "Parkway", 18, "#e9e2ee", 59, SCRIPT, "700", stroke="#8a82a8", sw=.4),
          lab(61, 77, "FOUNDATION", 6, "#5d6a2c", 48, SANS, "800"))
    number(k, 118, 254, 43, 72)
    stack(k, "BP", 281, 46, 19, 28, 4.6, 6)
    bottom(k, "#dfe8e4", 145.8, 270, 28, 150)


def panther(blue="#1a93de", k_="#0d1216"):
    """A black panther's head snarling to the right, neck stretched behind it; about 98 by 62."""
    out = blob("2,52! 14,36 30,22 44,14 46,4! 54,8 64,3.6 74,4 82,8 90,2! 92,12 96,17 98,24 95,29! 88,31 84,33! 88,38 90,46 86,54 80,58! 84,63! 66,60 48,55 26,51", k_)
    out += blob("2,52! 14,36 30,22 45,13.6! 34,24 22,38 14,51!", blue) + blob("27,51! 34,40 43,33! 38,43 36,52!", blue) + blob("47,5.6! 53,10 58,10.4! 54,15 49,13", blue) + blob("88.6,4.6! 89.6,12 85,10.4!", blue)
    # open jaws, teeth and tongue
    out += blob("70,32! 80,30 92,29.6! 86,33 82,38 83,46 80,53 74,53 70,44", "#5a1218") + blob("73,46 78,43 82,45 80,52 75,52", "#d8505a")
    out += poly([(88, 30.4), (91.6, 29.6), (88.4, 38)], WHITE) + poly([(74, 31.8), (78, 31), (77, 38.6)], WHITE) + poly([(81, 53), (83.6, 52), (83, 44.6)], WHITE) + poly([(73.4, 52), (76, 53), (73.6, 46)], WHITE)
    out += path("M79 31l1.4 3l1.4 -3.2l1.4 3l1.4 -3.2l1.4 3l1 -3.2Z", WHITE) + pen("69,31 67,40 69,50 75,57 83,56", blue, 1.7)
    # brow, eye, nose, whisker lines, cheek
    out += pen("66,12 74,14 81,18.4", blue, 1.7) + blob("70,17.4! 76,17 80.6,20.4! 75,21.4", "#f4d84a") + ellipse(76.4, 19.2, 1, 1.7, k_) + blob("92,16.6 97.6,19 97.4,23.6 93.6,22.4", blue) + pen("84,20 89,18 93,18", blue, 1.1)
    return out + pen("82,25.6 90,26.6 95,28.6", blue, 1) + "".join(pen(a, "#9fd4f4", .7) for a in ("86,23 76,24.4 66,24", "86,25 76,27.6 67,28.4", "93,24.6 101,24 107,21.4", "93,26 101,27.4 107,27.4")) + pen("58,22 56,32 60,42 66,47", blue, 1.4)


@nc("Carolina Panthers")
def panthers(k):
    k.face = "#f6fafc"
    scene(k, rect(0, 0, 300, 34, "#1590e6"), rect(0, 118.4, 300, 40, "#0b1114"), box=(5, 4.4, 296, 144), face="#fcfdfe")
    k.add(g(panther(), 11, 46, .98))
    k.over(lab(150, 30, "KEEP POUNDING", 24, WHITE, 159, "'Arial Narrow',Impact,'Helvetica Neue',Arial,sans-serif", "900", style="italic"), circle(63, 19, 3.4, WHITE), circle(236.4, 19, 3.4, WHITE))
    number(k, 121, 256, 42.6, 71, INK, 7.4)
    stack(k, "CP", 272, 41, 19, 32, 5.2, 8, INK)
    bottom(k, "#f4f8f8", 141.4, 253, 27.4, 149)


@nc("Friends of the Appalachian Trail")
def at_friends(k):
    gr, bk = "#0a9a78", "#231f20"
    sky = rect(0, 0, 300, 150, k.lin([(0, "#6cc8f4"), (.32, "#a6def8"), (.55, "#f2fafd"), (1, "#ffffff")]))
    d = path("M62.6 26.6L95 59L62.6 91.4L30.2 59Z", "none", stroke="#2c7a68", sw=1)
    d += clubs.ins.arc_text("APPALACHIAN TRAIL", 17.8, 0, 5, "#14735c", span=164, family=SANS, weight="800", cx=62.6, cy=59) + clubs.ins.arc_text("MAINE TO GEORGIA", 17.8, 180, 5, "#14735c", span=138, family=SANS, weight="800", inside=True, cx=62.6, cy=59) + circle(62.6, 33.6, 1, "#14735c")
    d += path("M62.6 47L73 63.6M62.6 47L52.2 63.6M57 57.6H68.4M62.6 57V72", "none", stroke=gr, sw=4, join="miter")
    hiker = blob("80.6,54! 82,47 84,40 87.4,37.4 90,39.6 90.6,45 90,54 86,56.6", bk) + circle(93, 40.2, 3, bk) + path("M89.4 38.8C91 36.4 95 36.4 96.8 39.4L89.8 40.4Z", bk) + blob("88.6,43.4 93.6,43.4 95.4,47.6 95,56 94,61 88,61 88.4,52", bk)
    hiker += path("M88 58L95 58C96 63 96.4 67 97.6 73L99.6 74V75H95C94.6 69 93 65 91.4 62.6C90 67 88.4 71 86.4 74.4L87.4 76H82.6L83 74C85 69 87.4 64 88 58Z", bk) + pen("94,47 96.6,52 99.4,54.4", bk, 1.7) + pen("99.6,50 100.4,62 101.6,73.4", bk, .8)
    hill = path("M0 88L8 86.4C14 84.6 20 82 24 80C30 79 34 79.6 38 80.4C44 81.6 50 83 54 82.6C60 81.6 66 78.6 72 77.6C80 76.4 88 75.4 96 73.6C102 71.6 106 70 112 68.6V150H0Z", bk)
    ground = path("M0 112C8 110 16 112 22 118L30 121L44 117L56 120L66 121L80 116L92 119L112 115V150H0Z", gr) + rect(0, 118.4, 300, 32, gr)
    trees = "".join(spruce(x, b, h, gr, w, 4) for x, b, h, w in ((15, 124, 28, 24), (38, 124, 41, 28), (58, 124, 21, 15), (74.6, 124, 36, 25), (87.6, 124, 43, 17), (102, 124, 34, 25), (6, 124, 14, 12), (48, 124, 12, 10), (67, 124, 10, 9), (28, 124, 9, 9)))
    scene(k, sky, d, hill, ground, trees, hiker, box=(6, 6, 294, 141), face="#f4f8fa", edge="#b9c6cc")
    window(k, 108, 37, 294, 118.6, WHITE, 6)
    k.over(lab(148.6, 25.6, "www.AppalachianTrail.org", 14.6, "#1c2c34", 163, GEORGIA, "700"))
    number(k, 118, 254, 45, 69, INK, 7.2)
    stack(k, "AT", 269.6, 45, 19, 30, 4.6, 6.6, INK)
    bottom(k, WHITE, 139.6, 251, 26, 149.6, stroke="#0b5a48", sw=1)


# ------------------------------------------------------- First in Flight animals

@nc("Animal Lovers")
def animal_lovers(k):
    """A cat and a dog curled round each other into one ball."""
    flight(k, "IC", x0=107, x1=246)
    bk, tan, org = "#1c1816", "#c49a6c", "#f6ad3a"
    art = rect(20, 43, 70, 59, "#5aa5dc") + circle(54.4, 73.6, 27, org, stroke=bk, sw=1.7)
    art += clip(k, blob("50,68 42,66.6 34,70 28,79 24,104 86,104 86,76 78,73 66,78 56,75", tan) + blob("72,50 92,58 86,78 76,76 72,70", bk) + path("M58 50L84 38L90 60L80 62Z", "#7ab8e4", 0) + blob("38,49 44,47 48,50 47,60 42,58", "#e8902c", opacity=.6), sm("28,73.6 35,54.6 54.4,47 73.8,54.6 81,73.6 73.6,93 54.4,100.4 35,93"))
    art += pen("28.6,79 34,70.4 42,67 50,68.4", bk, 1.4) + pen("41.8,75 43,84 49,91 52,95 52.6,100", bk, 1.6) + pen("50,81 53.4,78.6 58,79.6", bk, 1.5) + pen("58,92.6 66,94 73,91.6", bk, 1.5)
    # the cat's face
    art += blob("50.4,50! 52.6,43 55,39.6! 56,45.6! 62,48.2 68.4,45.6! 69.6,39! 76,46 79.6,54 79.6,64 75,72 65,75.6 55.6,73.4 49.6,66 48.4,57", org, stroke=bk, sw=1.6, join="round")
    art += blob("52,64 57,63 60,67 57,71 53,69", "#ec8a2a", opacity=.75) + blob("71,62 77,61 78,65 74,69 70,67", "#ec8a2a", opacity=.6) + pen("54.4,58.6 58,56.2 61.6,58.4", bk, 1.4) + pen("67,57.8 70.6,55.4 74,57.4", bk, 1.4) + blob("59.6,64! 65,64.6 70.6,63.6! 65.4,69", bk) + line(65.2, 68, 65.2, 74.6, bk, 1.4)
    art += pen("53,48 54.4,44", "#fbd48a", 1.2) + pen("71,44 74,48", "#fbd48a", 1.2)
    k.add(art)
    k.over(lab(55, 112, "I Care", 11, "#23508e", 53, SANS, "800"))


def swimming_turtle(c="#2bbcae", lt="#8fdcd2", dk="#189488"):
    """A sea turtle swimming up to the right, seen from its side; 74 by 70."""
    out = blob("50,16 47,9 38,3 26,.6 18,.6 14,4 20,7 32,10 42,16 44,22", c) + pen("20,3.6 32,4 43,10", lt, .9, opacity=.8)
    out += blob("55,46 60,40 65,42 64,54 58,66 48,73 42,74 38,72 44,62 52,54", c) + pen("61,46 57,58 47,69", lt, .9, opacity=.8)
    out += blob("14,60 8,66 2,68 2,74 6,76 12,72 20,64", c) + blob("6,52 0,50 -2,46 6,44 12,46", c)
    out += blob("52,22 58,18 66,17 73,21 74,26 68,29 62,34 56,36", c) + pen("60,31 67,28 73,26.6", dk, .9) + circle(68.4, 21.8, 1.1, dk) + pen("61,20 63,24 62,30", lt, .8)
    out += blob("52,20 40,19 26,22 14,32 7,44 7,54 16,59 30,60 44,56 53,48 57,38 56,27", c, stroke=lt, sw=1)
    out += pen("8,52 20,55 34,54 46,49 54,40", lt, 1.2) + pen("14,33 22,36 34,33 46,29 55,25", lt, 1.1, opacity=0)
    for d in ("20,29 25,38 27,54", "32,23 37,35 38,54", "44,20.6 49,32 48,48", "11,40 15,46 16,55"):
        out += pen(d, lt, 1.3)
    return out + pen("22,30 34,26 46,24 54,26", lt, 1) + pen("30,59 40,57 50,51", dk, 1, opacity=.5) + pen("27,40 31,38", dk, .8, opacity=.5) + pen("40,34 44,33", dk, .8, opacity=.5)


@nc("Save the Sea Turtles")
def sea_turtles(k):
    flight(k, "ST", x0=108, x1=240)
    k.add(g(swimming_turtle(), 24.4, 39.6, .96))
    k.over(lab(58.6, 116.4, "Save the sea turtles!", 9.6, "#26282c", 86, "'Comic Sans MS','Marker Felt','Trebuchet MS',cursive", "700"))


def treefrog(gr="#7fc232", dk="#3f6a1a", br="#7a4a2c"):
    """A pine barrens tree frog squatting, face to the right; 82 by 66 from 0, 0."""
    toe = "#d99a3c"
    out = ""
    # the far hind foot and both front feet
    for d in ("16,46 8,45 1,49", "18,48 10,50 2,54", "20,50 14,54 10,58", "74,50 80,48 82,51", "72,52 77,57 80,62", "70,54 70,60 72,66", "68,53 64,58 62,62"):
        out += pen(d, "#8a5a34", 3.4) + pen(d, toe, 2.2)
    out += "".join(circle(x, y, 1.9, "#a8743c") for x, y in ((1, 49), (2, 54), (10, 58), (82, 51), (80, 62), (72, 66), (62, 62)))
    out += blob("68,30 74,30 79,34 77,38 72,40 73,48 74,55 68,56 64,46 63,36", gr, stroke=dk, sw=.8) + blob("62,36 67,36 68,44 71,54 65,56 60,46", toe, stroke="#8a5a24", sw=.6)
    out += blob("34,38 44,40 58,38 67,34 67,42 60,46 48,48 38,46", "#d8cbb8") + pen("38,45 48,47 60,45", "#a8927a", .9)
    # back, thigh and head
    out += blob("30,18! 34,14 44,11 52,6 55,1 60,-2 65,-1 67,3 68,7! 73,10 75,14 73,18 68,26 66,34 56,36 44,36 36,33 30,38 22,46 18,46 22,36 28,30", gr, stroke=dk, sw=.9)
    out += blob("35,35 28,34 20,40 14,46 19,49 28,48 32,44 38,46! 40,40", toe, stroke="#8a5a24", sw=.6) + pen("18,45 26,40 34,38", "#f4d06a", 1.3)
    # the brown mask through the eye, bordered pale
    out += blob("35,34! 40,29 46,25 46,16 52,12 60,12.6 68,9.6! 66,14 59,19 56,25 48,30 41,35!", br, stroke="#e8efb0", sw=.8) + blob("57,31 62,25 68,20 67,28 65,35 60,36", br, stroke="#e8efb0", sw=.6)
    out += circle(52.4, 18.4, 5, "#5a2a14") + circle(52.4, 18.4, 3.9, "#120c0a") + circle(53.8, 16.8, 1.2, WHITE, .9) + pen("37,20 42,15 48,12", "#b8e070", 1.6) + pen("59,1.4 62,.6 64.4,3.6", "#b8e070", 1.4) + pen("44,36.4 54,35 64,30 72,19", dk, .9) + pen("70,34 74,34", "#b8e070", 1.2)
    return out + circle(71.4, 13, .7, dk)


@nc("Wildlife Resources")
def wildlife_resources(k):
    flight(k, "WC", x0=119, x1=257)
    k.add(g(treefrog(), 11, 40, .98))
    k.over(lab(44.6, 105.6, "Wildlife", 26, "#101214", 68, BRUSH, "700", rotate=-6, stroke="#ffffff", sw=1.6), lab(44.6, 105.6, "Wildlife", 26, "#101214", 68, BRUSH, "700", rotate=-6, stroke="#101214", sw=.5))
