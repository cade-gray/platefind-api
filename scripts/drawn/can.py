"""Pieces shared by the Canadian provinces' modules (can_on, can_mb, can_west,
can_atlantic, can_pei): the maple leaf, waving flags, the poppy, the yellow
ribbon, crowns, the firefighters' cross and the compass rose. Badges of real
organisations are redrawn as plain devices in their colours."""

import math

import motifs
from kit import SANS, circle, ellipse, g, line, path, poly, rect
from lettering import lab
from newengland import pen

INK, WHITE, RED = "#17181b", "#ffffff", "#d8202c"
LEAF = "M50 2 L58 18 L66 14 L62 40 L77 24 L81 33 L95 29 L89 45 L98 51 L73 71 L77 81 L53 77 L53 98 L47 98 L47 77 L23 81 L27 71 L2 51 L11 45 L5 29 L19 33 L23 24 L38 40 L34 14 L42 18 Z"


def pol(r, a, cx=0, cy=0):
    """The point r from (cx, cy) at a degrees, clockwise from the top."""
    t = math.radians(a - 90)
    return round(cx + r * math.cos(t), 2), round(cy + r * math.sin(t), 2)


def mleaf(cx, cy, w, fill, edge=None, sw=1, rotate=None):
    """A maple leaf w wide, centred."""
    s = w / 96
    body = g(path(LEAF, fill, stroke=edge, sw=round(sw / s, 2) if edge else None, join="round" if edge else None), -50, -50)
    return g(body, cx, cy, round(s, 4), rotate=rotate)


def bands(x, y, w, h, cols, amp=.12, cycles=1.0, phase=0.0, skew=0.0, edge=None):
    """A waving flag of upright bands: cols is (colour, share of the width)."""
    def off(t):
        return amp * h * math.sin(2 * math.pi * (cycles * t + phase)) + skew * h * t
    o, at, tot = "", 0.0, sum(c[1] for c in cols)
    for c, share in cols:
        a, b = at / tot, (at + share) / tot
        ts = [a + (b - a) * i / 6 for i in range(7)]
        pts = [(x + w * t, y + off(t)) for t in ts] + [(x + w * t, y + h + off(t)) for t in reversed(ts)]
        o += poly(pts, c)
        at += share
    ts = [i / 18 for i in range(19)]
    if edge:
        o += poly([(x + w * t, y + off(t)) for t in ts] + [(x + w * t, y + h + off(t)) for t in reversed(ts)], "none", stroke=edge, sw=.7)
    return o, off


def cflag(x, y, w, h=None, wave=True, pole=None, edge="#b9bec4", **kw):
    """The Canadian flag, flat or waving; `pole` is a colour."""
    h = h or w / 2
    if not wave:
        o = rect(x, y, w, h, WHITE, stroke=edge, sw=.4) + rect(x, y, w / 4, h, RED) + rect(x + w * .75, y, w / 4, h, RED)
        return o + mleaf(x + w / 2, y + h / 2, h * .8, RED)
    o, off = bands(x, y, w, h, ((RED, 1), (WHITE, 2), (RED, 1)), edge=edge, **kw)
    if pole:
        o = line(x, y - h * .12, x - w * .02, y + h * 1.9, pole, max(1, w * .03)) + o
    return o + mleaf(x + w / 2, y + h / 2 + off(.5), h * .74, RED, rotate=-4)


def poppy(r, c="#d8202a", dk="#17120f", stem=False):
    """A plain remembrance poppy: four petals round a dark eye."""
    o = ""
    for a in (45, 225, 135, 315):
        petal = path("M0 4C-34 -6 -62 -34 -52 -66C-40 -92 -14 -84 0 -90C16 -84 44 -92 54 -64C62 -34 34 -6 0 4Z", c, stroke=dk, sw=6)
        o += g(petal + path("M-18 -62C-12 -44 -6 -34 -3 -26M20 -60C14 -44 8 -34 4 -26", "none", stroke=dk, sw=4, cap="round"), 0, 0, rotate=a)
    o += circle(0, 0, 25, dk) + "".join(circle(*pol(31, a), 3.4, dk) for a in range(0, 360, 30))
    return g(o, 0, 0, round(r / 90, 4))


def aribbon(h, c="#f2cf3a", dk="#a8821c", w=None, flag=False, words=None, ink="#3a2c10"):
    """An awareness ribbon h tall, centred: a loop and two crossed tails."""
    s = h / 100
    w = w or 15
    a = "M22 50L-13 -16C-26 -40 -14 -50 0 -50"
    b = "M0 -50C14 -50 26 -40 13 -16L-22 50"
    o = ""
    for d in (a, b):
        o += path(d, "none", stroke=dk, sw=w + 2.4) + path(d, "none", stroke=c, sw=w)
    o += path("M-9 -50.4C-4 -51 4 -51 9 -50.4", "none", stroke=c, sw=w)
    if flag:
        o += cflag(-9, -55, 18, 9, wave=False)
    if words:
        o += g(lab(0, 2.4, words, 9, ink, 66, "'Snell Roundhand','Brush Script MT',cursive", "700"), -3, 16, rotate=-62)
    return g(o, 0, 0, round(s, 4))


def crown(cx, base, w, gold="#d9a93a", red="#b8202e", dk="#5c3f10", pearl="#f6f1e2"):
    """A royal crown, w wide, standing on `base`."""
    o = path("M-46 0C-60 -34 -38 -56 0 -50C38 -56 60 -34 46 0Z", red, stroke=dk, sw=2.5)
    o += path("M-46 -2C-62 -38 -30 -62 0 -50C30 -62 62 -38 46 -2M0 -50V-4", "none", stroke=dk, sw=11)
    o += path("M-46 -2C-62 -38 -30 -62 0 -50C30 -62 62 -38 46 -2M0 -50V-4", "none", stroke=gold, sw=7)
    o += "".join(path(f"M{x} -4L{x - 7} -18L{x} -24L{x + 7} -18Z", gold, stroke=dk, sw=2) for x in (-24, 24))
    o += rect(-48, -4, 96, 13, gold, 4, stroke=dk, sw=2.5) + "".join(circle(x, 2.5, 3.4, pearl) for x in (-34, -17, 0, 17, 34))
    o += circle(0, -58, 7, gold, stroke=dk, sw=2.5) + path("M-3 -66H3V-72H9V-78H3V-85H-3V-78H-9V-72H-3Z", gold, stroke=dk, sw=2)
    return g(o, cx, round(base - w * .09, 2), round(w / 100, 4))


def flat_crown(cx, base, w, c, paper=WHITE):
    """The one-colour crown in the corner of an Ontario plate."""
    o = path("M-40 0C-58 -30 -40 -54 -8 -42C-6 -48 6 -48 8 -42C40 -54 58 -30 40 0Z", c)
    o += path("M-30 -6C-42 -26 -32 -40 -12 -33C-16 -22 -14 -14 -10 -6ZM30 -6C42 -26 32 -40 12 -33C16 -22 14 -14 10 -6Z", paper)
    o += path("M-40 4H40V16H-40Z", c) + path("M-4 -50H4V-60H13V-68H4V-78H-4V-68H-13V-60H-4Z", c)
    return g(o, cx, round(base - w * .16, 2), round(w / 100, 4))


def florian(r):
    """The outline of a firefighters' cross, r to the end of an arm."""
    d = ""
    for i, a in enumerate((0, 90, 180, 270)):
        x0, y0 = pol(r, a - 33)
        x1, y1 = pol(r * 1.12, a)
        x2, y2 = pol(r, a + 33)
        cx, cy = pol(r * .16, a + 45)
        nx, ny = pol(r, a + 57)
        d += f"{'M' if not i else 'L'}{x0} {y0}Q{x1} {y1} {x2} {y2}Q{cx} {cy} {nx} {ny}"
    return d + "Z"


def fd_cross(r, c, paper=WHITE, sw=None, letters="FD"):
    """A line-drawn firefighters' cross with a lettered middle."""
    sw = sw or r * .07
    o = path(florian(r), paper, stroke=c, sw=round(sw * 1.5, 2), join="round") + path(florian(r * .84), "none", stroke=c, sw=round(sw * .6, 2), join="round")
    o += circle(0, 0, round(r * .46, 2), paper, stroke=c, sw=round(sw, 2))
    old = "'Old English Text MT','Blackletter686 BT',Georgia,serif"
    return o + lab(round(-r * .13, 2), round(r * .08, 2), letters[0], round(r * .46, 1), c, None, old, "700") + lab(round(r * .15, 2), round(r * .27, 2), letters[1], round(r * .46, 1), c, None, old, "700")


def rose(r, c, paper=WHITE, size=None, letters=True):
    """A compass rose: four long points, four short, N E S W."""
    o = circle(0, 0, round(r * .5, 2), "none", stroke=c, sw=round(r * .025, 2))
    for a, l, w in [(45 + 90 * i, .6, .19) for i in range(4)] + [(90 * i, 1, .23) for i in range(4)]:
        tip, lft, rgt = pol(r * l, a), pol(r * w * 1.35, a - 45), pol(r * w * 1.35, a + 45)
        o += poly([tip, lft, (0, 0)], c, stroke=c, sw=.5) + poly([tip, rgt, (0, 0)], paper, stroke=c, sw=.5)
    if letters:
        s = size or r * .24
        o += "".join(lab(x, round(y + s * .36, 2), t, round(s, 1), c, None, SANS, "700") for t, (x, y) in zip("NESW", (pol(r * 1.18, 0), pol(r * 1.2, 90), pol(r * 1.18, 180), pol(r * 1.22, 270))))
    return o


def medic(r, leaf="#d8202c", blue="#2a4f9c", rod=WHITE, dx=-.28):
    """The six-barred ambulance star over a maple leaf; r is the star's half height."""
    return mleaf(r * dx, -r * .18, r * 1.95, leaf) + g(motifs.star_of_life(blue, rod), -r, -r, round(r / 36, 4))


def memorial_cross(h, c="#8d9096", dk="#3f4248", lt="#d9dce0"):
    """The Memorial Cross in plain silver: a wreathed Greek cross with a crown and leaves at its ends."""
    o = path("M-9 -50H9L7 -12H42V-24L50 0L42 24V8H9L10 50H-10L-9 8H-42V24L-50 0L-42 -24V-12H-7Z", c, stroke=dk, sw=2.4, join="round")
    o += circle(0, -2, 24, "none", stroke=dk, sw=9) + circle(0, -2, 24, "none", stroke=c, sw=5.5)
    o += "".join(line(*pol(21, a, 0, -2), *pol(27, a + 10, 0, -2), dk, 1) for a in range(0, 360, 20))
    o += path("M-5 -46H5L4 -8H38V4H5L6 46H-6L-5 4H-38V-8H-4Z", lt, .75) + crown(0, -36, 20, lt, c, dk, lt)
    o += mleaf(-40, -2, 13, c, dk, .8) + mleaf(40, -2, 13, c, dk, .8) + mleaf(0, 41, 14, c, dk, .8)
    return g(o + lab(0, 5, "GR", 15, dk, 17, "Georgia,serif", "700"), 0, 0, round(h / 104, 4))


def trillium(r, petal=WHITE, edge="#8fb0d8", leaf="#6aa84a", dk="#3f7a30", eye="#f0c832"):
    """A three-petalled trillium over its three leaves."""
    o = ""
    for a in (0, 120, 240):
        o += g(path("M0 0C-30 -14 -34 -46 0 -92C34 -46 30 -14 0 0Z", leaf, stroke=dk, sw=2) + path("M0 -8V-82", "none", stroke=dk, sw=1.6), 0, 0, rotate=a + 60)
    for a in (0, 120, 240):
        o += g(path("M0 4C-34 -10 -58 -40 -40 -66C-26 -78 -12 -78 0 -100C12 -78 26 -78 40 -66C58 -40 34 -10 0 4Z", petal, stroke=edge, sw=3) +
               path("M0 -10V-78M-10 -16C-20 -32 -24 -46 -22 -60M10 -16C20 -32 24 -46 22 -60", "none", stroke=edge, sw=2, opacity=.7), 0, 0, rotate=a)
    return g(o + "".join(ellipse(*pol(9, a), 3, 8, eye, rotate=a) for a in range(0, 360, 60)), 0, 0, round(r / 100, 4))


def holes(k, at, c="#ffffff", edge="#8f979e", rx=3.6, ry=None):
    """Bolt holes, round or slotted."""
    for x, y in at:
        k.over(rect(round(x - rx, 1), round(y - (ry or rx), 1), round(rx * 2, 1), round((ry or rx) * 2, 1), c, ry or rx, stroke=edge, sw=.8 if edge else None))


def spray(r, n, c, dk, a0, a1, w=4, h=9, tilt=28):
    """Leaves along an arc: half of a wreath."""
    o = ""
    for i in range(n):
        a = a0 + (a1 - a0) * i / (n - 1)
        for side in (-1, 1):
            x, y = pol(r + side * w * .55, a)
            o += g(path(f"M0 {h / 2}C{-w * .7} {h / 6} {-w * .5} {-h / 4} 0 {-h / 2}C{w * .5} {-h / 4} {w * .7} {h / 6} 0 {h / 2}Z", c, stroke=dk, sw=.4), x, y,
                   rotate=round(a + (90 if a1 > a0 else -90) + side * tilt * (1 if a1 > a0 else -1), 1))
    return o


def soldiers(c=INK):
    """Three service members in caps and helmet, shoulder to shoulder, in silhouette; 74 wide, 100 tall."""
    def one(x, cap, s=1.0):
        o = ellipse(0, 11, 6.4, 8, c) + path("M-4 16H4V24H-4Z", c) + path("M-13 27C-10 22 10 22 13 27L15 58L11 62V100H1.5V68H-1.5V100H-11V62L-15 58Z", c)
        o += {"cap": path("M-9 5C-9 -3 9 -3 9 5L10 8H-9Z", c), "beret": path("M-8 6C-10 -2 4 -5 10 2L8 7Z", c), "helmet": path("M-9 9C-10 -3 10 -3 9 9L11 11H-11Z", c)}[cap]
        return g(o, x, 0, s)
    return one(15, "cap") + one(38, "beret", .98) + one(60, "helmet", .97) + pen(((50, 34), (62, 48), (74, 40)), c, 3.4)

