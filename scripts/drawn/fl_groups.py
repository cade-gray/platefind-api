"""Florida's cause, theme park and state-pride plates, first half, drawn against
the FLHSMV brochure (rev. Oct 2026). The rest, with the Divine Nine, are in
fl_groups2.py. Theme park, charity and team marks are never traced: a plain
fairy-tale castle, a plain globe and lettering stand in for them."""

import math
import random

import dies
from clubs import blob, oval, pen
from fl_base import INK, PAPER, decal, fl, name, number, plate, slots
from insignia import arc_text
from kit import OLDSERIF, SANS, circle, ellipse, g, line, path, poly, rect, star
from lettering import lab
from ok_interest import crayon_kids
from tx_myplates import rattler

WHITE = "#ffffff"
WIDE = "'Arial Black','Helvetica Neue',Arial,sans-serif"
EXTENDED = "Copperplate,'Copperplate Gothic Bold','Helvetica Neue',Arial,sans-serif"
NARROW = "'Arial Narrow','Helvetica Neue Condensed','Helvetica Neue',Arial,sans-serif"
HEAVY = "Impact,'Haettenschweiler','Arial Narrow',sans-serif"
COOPER = "'Cooper Black',Rockwell,Georgia,serif"
BRUSHED = "'Brush Script MT','Snell Roundhand','Segoe Script',cursive"
CRAYON = "'Chalkboard SE','Comic Sans MS','Marker Felt',cursive"
ROUNDED = "'Arial Rounded MT Bold','Helvetica Neue',Arial,sans-serif"


# ------------------------------------------------------------------ shared scenery
def border(k, c, inset=5, r=11, sw=10):
    """The unprinted rim some plates leave round the picture."""
    k.add(f'<rect x="{inset - sw / 2}" y="{inset - sw / 2}" width="{300 - 2 * inset + sw}" height="{150 - 2 * inset + sw}" rx="{r + sw / 2}" '
          f'fill="none" stroke="{c}" stroke-width="{sw}"/>')


def frond(length, c, lt=None, droop=.55, n=11, w=1.5, leaf=.34):
    """One feathered palm frond from 0, 0 to the right, drooping as it goes."""
    def at(t):
        return length * t, length * (-.32 * math.sin(math.pi * t * .8) + droop * t * t)
    d, lite = "", ""
    for i in range(1, n + 1):
        t = i / n
        x, y = at(t)
        le = length * leaf * math.sin(math.pi * (.16 + .74 * t))
        d += f"M{x:.1f} {y:.1f}q{le * .1:.1f} {le * .5:.1f} {le * .42:.1f} {le:.1f}"
        lite += f"M{x:.1f} {y:.1f}q{le * .4:.1f} {-le * .3:.1f} {le * .8:.1f} {le * .1:.1f}"
    spine = "M0 0" + "".join(f"L{at(i / 12)[0]:.1f} {at(i / 12)[1]:.1f}" for i in range(1, 13))
    return (path(d, "none", stroke=c, sw=w, cap="round") + path(lite, "none", stroke=lt or c, sw=w * .8, cap="round") +
            path(spine, "none", stroke=c, sw=w, cap="round"))


def crown(r, c, lt=None, angles=(-150, -110, -70, -35, 0, 30, 180, 150), n=10, w=1.4, leaf=.34):
    """A palm's head of fronds round 0, 0; angles past 90 are mirrored to the left."""
    out = ""
    for a in angles:
        left = abs(a) > 90
        turn = (180 - a if a > 0 else -180 - a) if left else a
        out += g(g(frond(r, c, lt, n=n, w=w, leaf=leaf), rotate=turn * .62), s=-1 if left else 1, sy=1)
    return out


def cabbage(r, c="#2f3f1c", lt="#6f8a3a", seed=1):
    """A sabal palm's round, spiky head."""
    rnd = random.Random(seed)
    out = ""
    for i in range(30):
        a = math.radians(rnd.uniform(-205, 25))
        q = r * rnd.uniform(.72, 1.05)
        x, y = q * math.cos(a), q * math.sin(a) + r * .12 * abs(math.cos(a))
        nx, ny = -math.sin(a) * r * .09, math.cos(a) * r * .09
        out += path(f"M{nx:.1f} {ny:.1f}L{x:.1f} {y:.1f}L{-nx:.1f} {-ny:.1f}Z", c if i % 3 else lt)
    return out


def trunk(x0, y0, x1, y1, w0, w1, c, bend=6, ring=None, n=12):
    """A palm trunk from its foot up to the crown."""
    mx, my = (x0 + x1) / 2 + bend, (y0 + y1) / 2
    d = f"M{x0 - w0 / 2} {y0}Q{mx - w1 * .55:.1f} {my:.1f} {x1 - w1 / 2} {y1}L{x1 + w1 / 2} {y1}Q{mx + w1 * .7:.1f} {my:.1f} {x0 + w0 / 2} {y0}Z"
    out = path(d, c)
    if ring:
        rings = ""
        for i in range(1, n):
            t = i / n
            x = (1 - t) ** 2 * x0 + 2 * t * (1 - t) * mx + t * t * x1
            y = (1 - t) ** 2 * y0 + 2 * t * (1 - t) * my + t * t * y1
            w = (w0 + (w1 - w0) * t) * .46
            rings += f"M{x - w:.1f} {y:.1f}q{w:.1f} 1.6 {2 * w:.1f} -.4"
        out += path(rings, "none", stroke=ring, sw=.8)
    return out


def puffs(spots, c=WHITE, o=1):
    """Soft clouds as heaps of ellipses: (x, y, size)."""
    out = ""
    for x, y, s in spots:
        out += "".join(ellipse(round(x + dx * s, 1), round(y + dy * s, 1), round(rx * s, 1), round(ry * s, 1), c)
                       for dx, dy, rx, ry in ((0, 0, 10, 4.4), (-8, 1.6, 7, 3), (8, 1.4, 8, 3.2), (2, -3, 6, 3.6), (-4, -2, 5, 3)))
    return g(out, opacity=o)


def glints(x0, x1, y0, y1, c, n, seed=1, sw=.8, o=.7, long=14):
    """Short level strokes of light on water."""
    rnd = random.Random(seed)
    d = ""
    for _ in range(n):
        x, y = rnd.uniform(x0, x1), rnd.uniform(y0, y1)
        d += f"M{x:.0f} {y:.1f}q{long * .3:.1f} -.8 {rnd.uniform(.4, 1) * long:.1f} 0"
    return path(d, "none", stroke=c, sw=sw, opacity=o, cap="round")


def brush(x0, y0, x1, y1, w, c, seed=1, n=16, o=1, rough=26):
    """A dry-brush stroke: many bristles side by side, ragged at both ends."""
    rnd = random.Random(seed)
    a = math.atan2(y1 - y0, x1 - x0)
    nx, ny, ux, uy = -math.sin(a), math.cos(a), math.cos(a), math.sin(a)
    out = ""
    for i in range(n):
        t = (i / (n - 1) - .5) * w
        s, e = rnd.uniform(-rough, rough * .4), rnd.uniform(-rough * .4, rough)
        bx, by, ex, ey = x0 + nx * t + ux * s, y0 + ny * t + uy * s, x1 + nx * t + ux * e, y1 + ny * t + uy * e
        q = w / n * rnd.uniform(.5, .95)
        out += f"M{bx:.1f} {by:.1f}L{bx + ux * 9 + nx * q:.1f} {by + uy * 9 + ny * q:.1f}L{ex - ux * 11 + nx * q:.1f} {ey - uy * 11 + ny * q:.1f}L{ex:.1f} {ey:.1f}L{ex - ux * 11 - nx * q:.1f} {ey - uy * 11 - ny * q:.1f}L{bx + ux * 9 - nx * q:.1f} {by + uy * 9 - ny * q:.1f}Z"
    return path(out, c, o)


def pair(k, fill, x0, x1, x2, x3, y=46, h=70, s=8.4, chars=None, **kw):
    """The embossed number split round the picture, three characters each side."""
    a, b = chars or (dies.letters(k.slug, 3), k.number(2) + dies.letters(k.slug + "/2", 1))
    k.over(dies.fit(a, x0, x1, y, h, s, fill, .8, **kw), dies.fit(b, x2, x3, y, h, s, fill, .8, **kw))


# ------------------------------------------------------------------ Endless Summer
def surfer(c="#1b1716"):
    """A curly-haired surfer in silhouette, a longboard under one arm."""
    out = "".join(circle(x, y, r, c) for x, y, r in ((45, 45.4, 4.4), (41.8, 43, 2.4), (43.6, 41.2, 2.3), (46.6, 40.8, 2.3), (49, 42.6, 2), (41.2, 46, 2.2), (42.4, 48.6, 2), (48.6, 45, 1.8)))
    out += blob("46,41 49.4,43.4 49.8,46! 50.6,47.6! 49.6,48.4 49.2,50.6 46.8,51.4! 47,54 50.4,57 51.4,64 52,74 54,82! 52.4,90 49.6,96! 47.6,100 45.4,105 46.2,110! 49.6,112.4 51,114! 40.4,114! 40.6,110 39.4,104 40.2,97! 38.4,90 38,82 38.4,76! 34.4,70 34,64 36.6,56.6 41.6,53.2! 42.4,50 41.6,46!", c)
    return out + g(oval(47.6, 10.6, c), 55.8, 69.6, rotate=-26)


@fl("Endless Summer")
def endless_summer(k):
    k.face = k.lin([(0, "#f39a3c"), (.16, "#f0803a"), (.34, "#dd4f3c"), (.5, "#e0503c"), (.505, "#f6b04c"), (.8, "#f49a3e"), (1, "#f0883a")])
    k.add(circle(60, 74, 58, k.rad([(0, "#fbe06a"), (.74, "#fbdc62"), (.86, "#f9b84e", .9), (1, "#f08a3e", 0)], r=.5)),
          rect(0, 76, 300, 74, k.lin([(0, "#f3a648"), (.45, "#f7c14e"), (.62, "#f4a244"), (1, "#f0903c")])),
          ellipse(74, 98, 70, 22, "#fbe26a", .65),
          glints(4, 296, 78, 120, "#fdf0a0", 95, 3, 1, .8, 16), glints(4, 296, 78, 120, "#dd6a34", 80, 5, .9, .7, 14),
          glints(10, 120, 80, 118, "#fff6c4", 40, 9, 1.2, .8, 10),
          path("M0 121C40 116 80 122 122 119C170 116 220 124 300 120V126C240 130 190 122 140 126C90 129 40 122 0 127Z", "#f6e2d8", .95),
          path("M0 127C40 122 90 129 140 126C190 122 240 130 300 126", "none", stroke="#c9774c", sw=1.2),
          glints(4, 296, 130, 148, "#f9c860", 40, 7, 1, .7, 20), surfer())
    border(k, "#dfe6e4")
    plate(k, "ENDLESS SUMMER", "#1d1a1a", face=None, head="#2b2422", slot="#5a4a40", box="#3a2620", boxink="#a8674a", y=134, size=18, w=206, x=150)


# ------------------------------------------------------------------ Walt Disney World
def castle(c, door, lit):
    """A plain storybook castle: a gatehouse, five pointed towers and flags."""
    def tower(x, w, top, roof, flag=0):
        out = rect(x - w / 2, top, w, 150 - top, c) + poly(((x - w / 2 - 1.8, top), (x, top - roof), (x + w / 2 + 1.8, top)), c)
        out += "".join(rect(round(x - w / 2 - 1.2 + i * (w + 2.4) / 4, 2), top - .6, round((w + 2.4) / 7, 2), 3.4, c) for i in range(4))
        if flag:
            out += line(x, top - roof + 1, x, top - roof - flag, c, .9) + path(f"M{x} {top - roof - flag}l{flag * 1.1:.1f} {flag * .26:.1f}l{-flag * 1.1:.1f} {flag * .36:.1f}Z", c)
        return out
    out = tower(70, 11, 52, 27, 8) + tower(43, 10, 80, 18, 5) + tower(84, 9, 92, 18, 4) + tower(23, 9, 108, 16, 4) + tower(97, 9, 112, 15, 4) + tower(56, 10, 68, 15)
    out += path("M14 150V120H20V116H25V120H31V104H36V100H41V104H47V84H52V80H58V84H64V96H70V92H76V96H80V106H86V102H90V106H94V122H98V118H102V150Z", c)
    out += path("M50 150V134A7.6 7.6 0 0 1 65.2 134V150Z", door)
    wins = "".join(f"M{x} {y}v-3.4a1.5 1.5 0 0 1 3 0v3.4Z" for x, y in ((68.5, 66), (68.5, 80), (41.5, 94), (82.5, 104), (54.5, 98), (21.5, 122), (95.5, 128), (38, 118), (74, 116), (54.5, 114)))
    return out + path(wins, lit, .75)


@fl("Walt Disney World")
def disney(k):
    k.face = k.lin([(0, "#1c1c9c"), (.42, "#1f4db4"), (.66, "#1b84cc"), (1, "#17a6de")], 0, .1, 1, .3)
    k.add(rect(0, 0, 300, 60, k.lin([(0, "#0e1470", .45), (1, "#0e1470", 0)])), circle(60, 118, 70, k.rad([(0, "#38c0ee", .55), (1, "#38c0ee", 0)], r=.5)))
    rnd = random.Random(8)
    k.add("".join(circle(round(rnd.uniform(6, 292), 1), round(rnd.uniform(8, 140), 1), round(rnd.uniform(.3, .75), 2), WHITE, .7) for _ in range(60)),
          "".join(star(x, y, r, WHITE, .12, points=4, opacity=.95) for x, y, r in ((24, 40, 6.4), (19, 70, 4.2), (102, 53, 4.6), (90, 32, 3), (36, 24, 3), (277, 91, 3.4), (12, 96, 2.4), (268, 112, 2.2))),
          castle("#2fabe2", "#1d3fa8", "#1f7cc6"))
    k.over(lab(155, 135.5, "Walt Disney World", 13, "#e8eef4", 98, "'Bradley Hand','Segoe Print','Comic Sans MS',cursive", "700"))
    plate(k, None, WHITE, face=None, head="#e6e8ec", box="#cfe4ea", boxink="#4aa0c4")


# ------------------------------------------------------------------ Gadsden Flag
@fl("Gadsden Flag")
def gadsden(k):
    y = "#dcc41a"
    k.face = "#050505"
    k.add(path("M13 45C28 41 40 44 54 46C70 49 88 49 104 45V114C88 120 70 117 54 114C40 111 28 110 13 114Z", y),
          path("M13 45C28 41 40 44 54 46C70 49 88 49 104 45V114C88 120 70 117 54 114C40 111 28 110 13 114Z", k.lin([(0, "#ffffff", .12), (.45, "#7a6a00", .16), (.7, "#ffffff", .1), (1, "#7a6a00", .14)], 0, 0, 1, 0)),
          g(blob("30,97! 38,93 44,95 52,92 60,94 70,93 80,95 88,97! 78,100 60,101 44,100!", "#2c3a12") + path("M32 97l2 -5M37 97l1 -6M42 96l-1 -5M80 97l2 -5M84 97l3 -4M76 97l0 -5", "none", stroke="#2c3a12", sw=.9), 0, 1),
          g(rattler(y, "#17150c"), 24.4, 28.4, .64),
          "".join(lab(x, yy, w, 7.4, "#17150c", ww, OLDSERIF, "700", rotate=4) for x, yy, w, ww in ((34, 106.4, "DONT", 21), (62, 108.4, "TREAD ON", 33), (85.6, 109.8, "ME", 10.6))))
    plate(k, "DON'T TREAD ON ME", "#e2c81c", face=None, num=WHITE, box="#d8dad8", boxink="#3a3a3a", size=15.5, w=132, y=139.6, family=NARROW, x=146)


# ------------------------------------------------------------------ State of the Arts
def torn(pts, side, seed, c="#f1e4e2", w=4):
    """The white, ragged edge of torn paper along a run of points."""
    rnd = random.Random(seed)
    xs = [p for p in pts]
    top, low_ = [], []
    for (x0, y0), (x1, y1) in zip(xs, xs[1:]):
        n = max(2, int((x1 - x0) / 2.6))
        for i in range(n):
            t = i / n
            e = t * t * (3 - 2 * t)
            x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * e
            top.append((x, y + rnd.uniform(-.8, .8)))
            low_.append((x, y + side * (w + rnd.uniform(-1.8, 2.2))))
    top.append(xs[-1])
    low_.append((xs[-1][0], xs[-1][1] + side * w))
    return top, low_, poly(top + low_[::-1], c)


@fl("State of the Arts")
def state_of_the_arts(k):
    k.face = "#48afb2"
    up = ((0, 60), (18, 58), (39, 46), (75, 38), (99, 43), (124, 56), (154, 62), (182, 56), (203, 42), (229, 37), (257, 43), (280, 54), (300, 59))
    dn = ((0, 98), (24, 88), (43, 92), (63, 105), (91, 109), (114, 104), (130, 88), (152, 80), (170, 88), (186, 100), (213, 106), (237, 100), (260, 89), (280, 91), (300, 99))
    t, tl, white1 = torn(up, 1, 4)
    b, bl, white2 = torn(dn, -1, 9)
    k.add(poly(t + b[::-1], k.lin([(0, "#fb8070"), (1, "#f46e62")])), poly(b + [(300, 150), (0, 150)], k.lin([(0, "#5aa4cf"), (1, "#4f93c6")])), white1, white2,
          path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in tl), "none", stroke="#c9574e", sw=.5, opacity=.6))
    slots(k, "#7f8a8c", "#5f7a80")
    decal(k, "#d9e6e4", "#a9c6c6")
    w = "#eef5f3"
    k.add(lab(142, 33, "Florida", 37, w, 88, BRUSHED, "500", style="italic"), path("M184 26C198 30 206 21 218 22C226 23 230 27 236 24C230 30 222 29 214 27C204 25 196 34 184 29Z", w))
    pair(k, "#69305e", 24, 113, 191, 283)
    k.over(lab(154, 141.4, "State of the Arts", 25, w, 162, BRUSHED, "500", style="italic"))


# ------------------------------------------------------------------ America the Beautiful
def swooping_eagle():
    """A bald eagle dropping in from the left, wings up, talons out."""
    dk, md, hi = "#1c1513", "#3a2a22", "#5e4838"
    out = blob("0,0! 60,0! 62,14 56,32 62,46! 50,66 32,74 20,66 0,68!", dk) + blob("40,0! 128,0! 118,14 104,26 90,38 84,50! 72,60 56,62 46,48 44,24!", md)
    out += "".join(pen(p, c, .9) for p, c in (("50,40 74,22 118,6", hi), ("54,46 80,30 110,14", "#7a6250"), ("52,30 72,14 96,3", hi), ("60,50 84,38 96,30", hi), ("6,20 26,34 46,42", hi), ("4,34 24,46 44,50", "#4c3a2e"), ("10,8 30,22 48,30", hi), ("48,20 60,8 76,2", "#7a6250")))
    out += blob("62,46! 80,58 86,74 78,88 82,100 78,112 66,116 60,122 48,118 38,126 26,118 18,108 20,92 12,82 22,66 40,52!", dk)
    out += blob("2,84! 10,78 20,80 26,90 22,102 14,112 6,106 2,98!", "#d8cfc6") + "".join(pen(p, "#a89c92", .8) for p in ("6,84 14,92 14,106", "12,82 20,92 19,104"))
    out += "".join(pen(p, c, .9) for p, c in (("30,70 44,64 60,66", hi), ("28,82 44,76 66,78", "#4c3a2e"), ("30,94 46,88 70,92", hi), ("34,106 50,100 72,102", "#4c3a2e"), ("38,74 52,72 66,74", "#4c3a2e"), ("44,114 56,108 70,110", hi)))
    out += blob("64,56! 70,48 80,46 90,50 98,60 104,68! 103,76 96,76 88,72! 84,76 80,72! 76,76 72,70! 68,72 68,66! 62,66 66,60!", "#f3eee6")
    out += "".join(pen(p, "#c2b6a8", .8) for p in ("70,54 80,54 88,58", "70,60 80,62 86,66", "74,66 80,68 84,70")) + blob("88,62! 93,60 99,64! 95,66 91,66!", "#4a3a2c") + circle(95, 64.6, 1.5, "#f2c21c") + circle(95.3, 64.6, .7, INK)
    out += blob("98,66! 103,67 107.6,72 108,82! 105,79 101,77 97,75.6!", "#f0b51e", stroke="#a8701a", sw=.5) + pen("99,72 103,74 106,78", "#a8701a", .6)
    foot = blob("0,0 6,-2 10,2! 16,4 19,9! 14,7 11,6! 14,11 13,16! 10,11 7,8! 6,13 3,17! 3,11 1,7! -4,8 -7,12! -6,6 -2,3!", "#eaa81e", stroke="#8a5a12", sw=.6)
    return out + g(foot, 56, 116, .95, rotate=-4) + g(foot, 84, 113, .92, rotate=-22)


@fl("America the Beautiful")
def america_beautiful(k):
    k.face = k.lin([(0, "#8fb0d6"), (.22, "#d9cdb4"), (.5, "#f6dc9a"), (1, "#f0b468")], 0, 0, .35, 1)
    k.add(rect(0, 0, 300, 150, k.lin([(0, "#c8602c", 0), (.34, "#d8782f", 0), (.62, "#cf6a2c", .7), (1, "#b04420", .95)], 0, .7, 1, 0)))
    rnd = random.Random(6)
    glow = ("#f8dc92", "#f0a848", "#a83c1c", "#8a3218", "#f6c468")
    for i in range(34):
        x, y, w = rnd.uniform(120, 290), rnd.uniform(2, 100), rnd.uniform(36, 90)
        h = rnd.uniform(3, 8)
        k.add(path(f"M{x:.0f} {y:.0f}C{x + w * .25:.0f} {y - h - 5:.0f} {x + w * .6:.0f} {y - h:.0f} {x + w:.0f} {y - 10:.0f}C{x + w * .7:.0f} {y + h * .6:.0f} {x + w * .3:.0f} {y + h * .8:.0f} {x:.0f} {y:.0f}Z", glow[i % 5], .4))
    k.add(puffs(((104, 30, 1.6), (140, 12, 1.2), (20, 20, 2)), "#f4ead6", .5))
    k.add(path("M0 104C40 96 74 96 108 104C160 114 220 122 300 118V150H0Z", "#c42a34"),
          "".join(path(f"M150 {112 + i * 13.4:.1f}C200 {118 + i * 11:.1f} 250 {120 + i * 11:.1f} 300 {118.6 + i * 12:.1f}V{124.6 + i * 12:.1f}C250 {126 + i * 11.4:.1f} 200 {124 + i * 11.4:.1f} 150 {118.4 + i * 13:.1f}Z", "#f0dfe2") for i in range(3)),
          path("M0 100C40 92 74 94 108 101C130 106 152 111 168 114V150H0Z", k.lin([(0, "#232a8a"), (.55, "#5a5cae"), (1, "#9a94cc")], 0, .5, 1, .3)),
          "".join(star(x, y, r, c, rot=-84) for x, y, r, c in ((14, 118, 4, "#e6b98a"), (30, 133, 4.4, "#ecc49a"), (20, 143, 3.6, WHITE), (47, 126, 3.8, WHITE), (98, 106, 4.4, WHITE), (113, 119, 4.4, WHITE), (131, 113, 4, WHITE), (150, 121, 4, WHITE), (76, 141, 4, WHITE), (62, 145, 3.4, WHITE), (110, 143, 4, WHITE), (134, 146, 3.4, WHITE), (6, 130, 3, WHITE), (158, 143, 4, WHITE))),
          swooping_eagle())
    border(k, "#f1f2f0", 4)
    slots(k)
    decal(k)
    navy = "#28307c"
    k.add(lab(149, 33, "FLORIDA", 27, WHITE, 126, stroke=WHITE, sw=5.4), lab(149, 33, "FLORIDA", 27, "#c8242c", 126, stroke=navy, sw=2.4))
    number(k, "#0c0b0b", x0=121, x1=282, y=47, h=70)
    k.over(lab(151, 134.6, "America the Beautiful", 15.5, navy, 148, COOPER, "900", stroke=WHITE, sw=3.4))


# ------------------------------------------------------------------ Big Brothers Big Sisters
def deck_chair(w="#b8853c", dk="#7a5220", lt="#d9ab62", canvas="#a8763a"):
    """A wooden beach chair seen from behind, its back leaning to the right; 48 wide, 58 tall."""
    out = "".join(line(*p, dk, 3.4) + line(*p, w, 2.4) for p in ((2, 54, 34, 34), (46, 56, 12, 30), (40, 26, 32, 56), (8, 28, 6, 54)))
    out += poly(((2, 3), (31, 0), (40, 38), (12, 42)), canvas, stroke=dk, sw=.8)
    out += "".join(line(2 + 10 * t, 3 + 39 * t, 31 + 9 * t, 38 * t, lt if i % 2 else dk, 1) for i, t in enumerate(j / 13 for j in range(1, 13)))
    out += line(1, 1, 13, 44, dk, 3.4) + line(1, 1, 13, 44, lt, 2.4) + line(30, -2, 41, 40, dk, 3.4) + line(30, -2, 41, 40, lt, 2.4) + line(-1, 4, 33, .4, dk, 3) + line(-1, 4, 33, .4, w, 2)
    return out + path("M36 30C42 26 46 22 49 19C52 20 52 23 50 25C46 29 42 33 38 36Z", w, stroke=dk, sw=.7)


@fl("Big Brothers Big Sisters")
def big_brothers(k):
    k.face = "#eef0ee"
    k.add(rect(0, 8, 300, 68, k.lin([(0, "#eef0ee"), (.2, "#8a9ed8"), (.5, "#3f74cc"), (.8, "#2f86d8"), (1, "#7ab8e4")])),
          puffs(((150, 60, 2.2), (190, 50, 2.6), (232, 40, 3), (272, 46, 2.8), (216, 64, 2.4), (262, 66, 2.2), (120, 66, 1.4)), "#dfe8f6", .5), puffs(((176, 54, 1.4), (206, 46, 1.6), (246, 36, 1.7), (280, 50, 1.6), (232, 58, 1.3)), WHITE, .72),
          rect(0, 75, 300, 17, k.lin([(0, "#1f6fb0"), (.25, "#189a94"), (.7, "#2fbe9c"), (1, "#a8e0d0")])),
          path("M0 91C60 88 120 93 180 90C230 88 270 92 300 90V150H0Z", k.lin([(0, "#e8e6e0"), (.5, "#f2f1ee"), (1, "#f6f7f5")])),
          ellipse(34, 116, 26, 5.6, "#a9a49c", .75), ellipse(90, 113, 22, 4.6, "#a9a49c", .7),
          g(deck_chair(), 12, 62), g(g(deck_chair(), s=-1, sy=1), 112, 75, .76),
          path("M14 63.6L36 61.4L38.4 87.6L16 89.6Z", "#eceeec", stroke="#a9aeac", sw=.7), path("M18 66L20 88M33 64L36 86", "none", stroke="#c9cecb", sw=.8), lab(27.4, 81, "BB", 12.6, "#2f6a52", 15, ROUNDED, "700", rotate=-5),
          ellipse(68.6, 107, 5, 4.6, "#b3b3b8"), ellipse(66.4, 104, 3, 2.6, "#d0d0d4"))
    border(k, "#f3f4f3", 4)
    slots(k)
    decal(k)
    name(k, x=148)
    number(k, "#0c0b0b", x0=122, x1=282, y=46, h=70)
    k.over(lab(148, 134.6, "Big Brothers Big Sisters", 14.6, INK, 130, NARROW))


# ------------------------------------------------------------------ Challenger Columbia
def shuttle_stack():
    """Orbiter, orange tank and two boosters climbing straight up; the plate turns it."""
    dk, w, sh = "#26272b", "#f3f4f4", "#b9bec2"
    def booster(x):
        out = path(f"M{x - 5} -22L{x} -33L{x + 5} -22V34H{x - 5}Z", w, stroke=dk, sw=.8) + rect(x + 1, -22, 3.6, 56, sh) + path(f"M{x - 5} -22H{x + 5}M{x - 5} -4H{x + 5}M{x - 5} 14H{x + 5}M{x - 5} 28H{x + 5}", "none", stroke=dk, sw=.6)
        out += rect(x - 4, -20, 3, 2, "#c8303a") + path(f"M{x - 5} 34L{x - 6.6} 54H{x + 6.6}L{x + 5} 34Z", "#c9ccce", stroke=dk, sw=.7) + "".join(line(x - 5.4 - i * .3, 37 + i * 3.4, x + 5.4 + i * .3, 37 + i * 3.4, "#c8743a" if i in (1, 2) else "#6a6d72", 1) for i in range(5))
        return out
    out = path("M3 -56C12 -50 16 -38 16 -28V30H-6V-34C-6 -44 -3 -52 3 -56Z", "#d9812a", stroke=dk, sw=.9) + path("M6 -54C13 -48 16 -38 16 -28V30H9V-30C10 -40 9 -48 6 -54Z", "#8a4d1c") + path("M-6 -30H16M-6 -10H16M3 -56V-40", "none", stroke="#7a3f14", sw=.6)
    out += booster(-19) + booster(19)
    # the orbiter, seen from above: wings, fuselage, bay doors, tail and engines
    out += path("M-8 -6L-10 10L-27 32L-27 38L-7 38H7L27 38V32L10 10L8 -6Z", w, stroke=dk, sw=1.1) + path("M-27 33H-8V38H-27ZM27 33H8V38H27Z", dk) + path("M-26 34.4H-9V36.6H-26ZM26 34.4H9V36.6H26Z", "#d3d8da")
    out += path("M0 -40C5 -38 8 -31 8 -24V38H-8V-24C-8 -31 -5 -38 0 -40Z", w, stroke=dk, sw=1) + path("M3 -39C6 -36 8 -31 8 -24V38H3.4Z", sh) + path("M-4 -30L0 -32L4 -30L3 -27H-3Z", dk) + path("M-6 -20H6M-6 26H6M0 -20V26M-6 -20V26M6 -20V26", "none", stroke="#7f868c", sw=.6)
    out += path("M-1.4 22L0 14L1.4 22V44H-1.4Z", "#dfe3e5", stroke=dk, sw=.6) + "".join(circle(x, y, r, "#8f959a", stroke=dk, sw=1) + circle(x, y, r * .5, "#3a3c40") for x, y, r in ((-5.6, 42, 4), (5.6, 42, 4), (0, 46, 4)))
    return out + circle(-15, 27, 2.6, "#2a4a9c") + rect(12.6, 25, 6, 3.6, "#c8303a") + rect(12.6, 25, 2.6, 2, "#2a4a9c") + rect(12.6, 26.6, 6, .7, WHITE)


@fl("Challenger Columbia")
def challenger(k):
    blue = "#24508c"
    k.face = "#e6ebe9"
    flame = k.rad([(0, "#fffbe0"), (.45, "#f8dc4a"), (.8, "#f6e07a", .85), (1, "#f8f0c0", 0)], r=.5)
    k.add(rect(9.5, 18, 281, 122, "none", stroke=k.lin([(0, "#d0262c"), (.35, "#c8303a"), (.8, "#2a4c94"), (1, "#24508c")]), sw=4.4),
          rect(7.4, 7.4, 285.2, 20, "#d5282d", 3), rect(12, 28, 276, 109, PAPER))
    k.add(ellipse(24, 121, 13, 17, flame, rotate=32), ellipse(56, 131, 15, 15, flame, rotate=32), g(shuttle_stack(), 59, 77, .98, rotate=35.6))
    k.add(rect(7, 137.4, 286, 4.6, blue))
    slots(k, "#6f7570", "#5a605c")
    decal(k, "#c9343a", "#f0b8b8")
    k.add(lab(150, 23.4, "FLORIDA", 16, "#f3e9e6", 141, "'Copperplate','Optima','Gill Sans','Helvetica Neue',sans-serif", "700"))
    number(k, blue, x0=124, x1=280, y=47, h=66)
    k.over(lab(151, 134, "CHALLENGER • COLUMBIA", 11.4, blue, 154, OLDSERIF, "700"))


# ------------------------------------------------------------------ End Breast Cancer
@fl("End Breast Cancer")
def breast_cancer(k):
    b, p = "#3a5aa4", "#dc3f86"
    k.face = "#c3dbe6"
    k.add(rect(0, 0, 300, 150, k.lin([(0, "#dfe9ec", .7), (.3, "#bcd8e6", 0), (1, "#a9cbe0", .6)])))
    lines = ("49,18 43,23 41,31 42,42 46,52 51,62 52,70 49,78", "56,16 64,17 71,22 73,32 71,42 69,50 71,59 76,65", "12,35 27,42 37,50 45,60", "12,47 25,58 34,70 41,86 46,105", "109,38 96,43 86,50 77,58.6", "105,52 95,58 89,65 85,73", "80,67 84,76 85,86 82,98 79,112")
    k.add("".join(pen(q, b, sw) for q, sw in zip(lines, (2.8, 2.6, 2.8, 3, 2.8, 2.6, 3))))
    k.add(pen("48,25 48,38 53,49 60,53 67,48 70,38 70,30", b, 1.8), pen("46,126 40,132 36,140", b, 1.2), pen("76,126 80,134 84,141", b, 1.2))
    rib = pen("66,92 70,82 74,74 73,68 69,66 65,68 65,74 70,83 76,93", "#ffffff", 4) + pen("66,92 70,82 74,74 73,68 69,66 65,68 65,74 70,83 76,93", p, 2)
    k.add(rib, blob("14,103! 30,103 46,108 62,113 78,112 92,106! 95,117! 84,125 68,127 50,122 34,116 12,117! 18,110!", p, stroke="#8a2a5e", sw=.8))
    k.add(pen("26,109 40,113 56,118 70,119 84,115", "#5a2a5e", 2.4).replace("<path", '<path stroke-dasharray="1.6 1.1"'))
    slots(k, "#7f8a8c", "#6a767a")
    decal(k, "#2f56a8", "#8aa8dc")
    k.add(lab(151.6, 26, "End Breast Cancer", 14.4, b, 130, "'Bernhard Modern','Bodoni 72','Baskerville',Georgia,serif", "700"))
    number(k, "#231f22", x0=125, x1=283, y=46, h=68)
    k.over(lab(152, 137.6, "FLORIDA", 19, "#dceaf0", 82, SANS, "800", stroke=b, sw=2.2))


# ------------------------------------------------------------------ Family First
@fl("Family First")
def family_first(k):
    b, r, gr = "#2c2f7c", "#d2323c", "#2f8f5c"
    k.face = k.lin([(0, "#a9bfe2"), (.5, "#a4bde4"), (.62, "#c4cad8"), (1, "#c4cad8")])
    k.add(rect(0, 86, 300, 64, "#f3cf9e"), path("M0 90C80 84 220 84 300 90V86H0Z", "#a4bde4"))
    k.add("".join(path(f"M154 88L{154 + 330 * math.cos(math.radians(a - 3.2)):.1f} {88 + 330 * math.sin(math.radians(a - 3.2)):.1f}L{154 + 330 * math.cos(math.radians(a + 3.2)):.1f} {88 + 330 * math.sin(math.radians(a + 3.2)):.1f}Z", "#e6dccb" if a < 180 else "#c9d6ee", .85 if a < 180 else .55) for a in list(range(6, 180, 13)) + list(range(188, 356, 13))),
          circle(154, 66, 38, k.rad([(0, "#f8d9a6"), (.88, "#f6cf96"), (1, "#f6cf96", 0)], r=.5)))
    man = circle(138, 42, 3.8, b) + path("M116 45L118 43.4L132 48H144L156 43.6L157.6 45.6L145.4 52L143 73.6L138.6 74L138 96H134L133.4 74.6L130 74.4L126.4 95.6L122.4 95L127 74L130.4 53Z", b) + ellipse(137.4, 45.6, 1.4, 2.6, b)
    wom = ellipse(165.6, 48.6, 7, 3, r) + ellipse(165.6, 46.6, 4, 2.8, r) + circle(165.6, 52.4, 2.4, r) + path("M162.6 56H168.6L171 62L178 72L176.4 73.6L169.8 66.6L172 84H168.8L168.4 101H165.2V84H162.6L161.6 101H158.4L158.6 84H155.4L160.4 66L154 75.6L152.4 74.4L159.6 62Z", r)
    girl = circle(147.4, 71.8, 2.8, gr) + path("M145 75.6H150L154.4 80L153.4 81.4L150.4 79.6L153 89.6H150.6V95.6H148.4V89.6H146.6V95.6H144.4L144.2 89.6H141.6L144.8 79.8L141.6 81L141 79.4Z", gr)
    boy = circle(176.6, 74, 2.6, b) + path("M166.6 78.6L167 77.2L174 78.4H179.4L187.6 74.6L188.4 76L180.6 81.4L180.2 90L180 101H177.4L176.8 91L175.4 101H172.8L173.4 82Z", b)
    k.add(man, wom, girl, boy)
    border(k, "#c6d8e6", 4)
    slots(k, "#6f7570", "#5a605c")
    decal(k, "#2f3f94", "#8a9ad4")
    name(k, b, w=130, x=150, size=23, y=24.6, family=WIDE, weight="900")
    pair(k, "#141216", 21, 116, 187, 284)
    k.over(lab(151, 137, "Family First", 17.4, b, 130, "Verdana,'Trebuchet MS','Helvetica Neue',sans-serif", "800"))


# ------------------------------------------------------------------ Family Values
@fl("Family Values")
def family_values(k):
    k.face = "#040404"
    sky, dk = "#8ec3de", "#070707"
    k.add(path("M127 101C121 90 123 74 132 66C142 58 157 58 167 66C176 74 178 90 172 101L166 101L164 90H135L133 101Z", sky), path("M133 101L135 88H164L166 101Z", sky),
          circle(132.4, 71.4, 4.6, dk), circle(142.6, 78.4, 3.5, dk), circle(153, 78, 3.7, dk), circle(166, 67.6, 4.7, dk), pen("145,76 148.6,79 148,83", dk, 1.6),
          blob("128,75! 134,76 138,81 139,87! 143.4,83 147,86! 153,82.6 158.6,86! 159.4,78 162,73.6 169,73! 174,78 175.6,88 173,103! 126,103! 123,90 125,80!", dk),
          blob("162,75! 157.4,72.6 153.4,71.4! 153.8,69.8! 158,70.4 164,73!", dk), pen("146.8,86 146,92 147.6,101", "#5a7f92", .7), pen("138.4,86 137,94 138,101", "#5a7f92", .6), pen("159,84 159.4,92 158.6,101", "#5a7f92", .6),
          arc_text("Since 1968", 23, 0, 4.8, "#16303c", span=52, family=SANS, cx=149.6, cy=87.4),
          arc_text("Sheridan House", 29.4, 0, 9.8, "#eef0f0", span=166, family="Optima,'Gill Sans',sans-serif", weight="800", cx=149.6, cy=85),
          lab(149.6, 107, "Helping", 5.4, "#d8dcdc", 18, OLDSERIF, "700"), lab(149.6, 112.4, "Families", 5.4, "#d8dcdc", 19, OLDSERIF, "700"))
    slots(k)
    decal(k, "#c9cccc", "#2a2a2a")
    k.add(lab(147, 21.6, "FAMILY VALUES", 15.6, "#d6d8d8", 143))
    pair(k, WHITE, 8, 108, 186, 290, 43, 73)
    k.over(lab(147, 143, "FLORIDA", 24, "#d6d8d8", 124))


# ------------------------------------------------------------------ Choose Life
@fl("Choose Life")
def choose_life(k):
    m, n = "#b8427c", "#1f4f86"
    k.face = "#c9d2c6"
    k.add(rect(9, 7, 282, 134, "#f6ee3c", 9), g(crayon_kids(n, m, "#f8ef40"), 13, 46, .93))
    curl = "".join(circle(x, y, 2.6, "none", stroke=n, sw=1.3) for x, y in ((21, 57), (25, 52), (31, 48.6), (38, 48), (45, 50), (50, 54), (18, 63)))
    hair = "".join(pen(p, n, 1.3) for p in ("54,82 51,96 56,108", "57,78 54,92 53,104", "92,78 95,92 92,108", "89,76 93,90 95,102", "66,71 63,76 64,82", "72,70 70,76 71,81", "79,70 80,76 78,82"))
    k.add(curl, hair)
    slots(k, "#6f7a5c", "#5a644c")
    decal(k, "#1f5a94", "#f0e46a")
    k.add("".join(lab(x, y, c, s, m, w, CRAYON, "700", rotate=r, stroke=m, sw=.5) for c, x, y, s, w, r in (("C", 91, 30, 27, 14, -4), ("h", 105, 30, 27, 11, 2), ("o", 118.6, 30.6, 22, 13, 0), ("o", 132.6, 31, 21, 13, 6), ("s", 146, 31.4, 22, 11.4, -4), ("e", 159, 31, 20, 13, 6), ("l", 180, 31, 27, 5, 3), ("i", 188, 31, 24, 5, -3), ("f", 199.6, 31, 27, 13, 4), ("e", 214, 31, 20, 14, 4))))
    number(k, "#1f3f68", x0=124, x1=277, y=47, h=65)
    k.over(lab(153, 139.4, "FLORIDA", 23.6, m, 106, NARROW, "700"))


# ------------------------------------------------------------------ Disease Prevention & Early Detection
def two_runners(c="#1d1718"):
    """A woman and a man in mid-stride, in silhouette."""
    w = circle(44.6, 41.6, 3.5, c) + blob("42.6,38.6 38,38.4 33,41.4! 36,42 34.4,44! 39,43.4 42,42!", c) + path("M46.6 41.4L49 43L47.2 44.4L46.4 46.4L44 45.6Z", c)
    w += blob("42,44! 45.6,45.6! 46.4,48.6 49,53 48.4,56! 51.4,60 55,58 57,55.6! 59.4,54.4 60,56.4! 56,60.6 51,63 48,60.6! 47.6,64 46,68! 49.6,72.6 53,80 55,88! 56,96 55.4,102 56.6,105! 61.6,107.6 62,109! 53.6,109! 52,107 52.6,102 50.4,94 48.6,89! 44,82 41,79! 39,84 35.6,88 32,89! 24,88.4 17,86.4! 12,88 9.6,91! 7.6,90.4 8,86 10.4,83! 18,84 26,84.4 31.6,83.6! 34,78 36.6,71 39.6,67! 40.4,62 38.8,58! 34.6,60 33.6,59.8! 37,64 37.6,66.6! 36,68 34.6,67 31,61.4 30.4,58.8! 33.4,54 36.6,49 39.6,45.4!", c)
    m = circle(75.6, 38, 4.3, c) + path("M78.6 37L81 40L79.4 41.4L78.6 44L74.6 44.6Z", c) + rect(72.8, 40, 4.6, 7, c)
    m += blob("73,44.4! 78,45.6 81.4,48.4 83,54! 85,60 89.6,64.4! 92.4,67.4 91.8,70! 89,69.4 84,64.4 80.4,57.4! 79.6,63 79,69.6! 81,75 86,83 88,91! 91,98 91.6,105.4! 96,107 100.4,106.6! 100.6,109.4 96,112 88,113! 86.6,111 87.6,106 85,99 81.4,92.6! 77,87 73.4,82! 69.6,88 66,94 62,98.6! 58,104 56.4,107.4! 57.4,111 56.6,115! 53.6,114 51,111 50.4,107.4! 52,104.6 55.6,97.6 60.6,91.4! 64,83 67,76 68.4,70! 68.4,64 67.4,58.6! 65,62 64.4,68! 65.8,72 64.4,74.6! 61,74 60.6,70 61,62! 62.6,55 65.4,48.4 69,45.4!", c)
    return w + m


@fl("Disease Prevention & Early Detection")
def disease_prevention(k):
    o, t = "#d9693a", "#33b0c4"
    k.face = "#e2e3e6"
    k.add(path("M0 56L64 26L100 30L112 60L64 122L30 146L18 150H0Z", t), brush(70, 60, 130, 32, 44, t, 5, 18), brush(60, 105, 122, 72, 40, t, 6, 16),
          brush(-10, 32, 70, 0, 26, o, 2, 14), path("M0 40L70 9L96 9L62 30L0 58Z", "#e8e9ec"), brush(84, 44, 262, -20, 32, o, 3, 22, rough=26), brush(98, 60, 190, 26, 18, o, 4, 12, rough=40), brush(88, 78, 124, 64, 8, o, 8, 6), brush(40, 160, 178, 104, 34, o, 7, 22), brush(128, 128, 250, 84, 11, o, 11, 9, rough=40), brush(196, 156, 290, 118, 12, o, 12, 10), brush(236, 130, 306, 104, 10, o, 14, 7),
          "".join(line(x0, y0, x1, y1, "#e8f4f6", w, .8) for x0, y0, x1, y1, w in ((0, 84, 66, 62, .8), (6, 106, 80, 74, .7), (30, 128, 104, 92, .8), (62, 42, 98, 28, 1.6), (0, 66, 30, 54, .6))),
          line(0, 109, 72, 109, "#d9552a", 1.6), line(0, 113.4, 102, 113.4, "#17707f", 2), two_runners())
    slots(k)
    decal(k, "#26222a", "#b9b4bc")
    k.add("".join(lab(x, 29, c, 19.4, "#1d1718", w, "Futura,'Avenir Next','Helvetica Neue',sans-serif", "700") for c, x, w in zip("FLORIDA", (90, 108, 129, 152, 170, 187, 208), (10, 10, 17, 11.6, 4, 14, 15))))
    number(k, "#0b0a0a", x0=119, x1=282, y=45, h=70)
    k.over(lab(193, 129.4, "DISEASE PREVENTION & EARLY DETECTION", 9.6, "#1d1718", 188, "Futura,'Avenir Next','Helvetica Neue',sans-serif", "700"))


# ------------------------------------------------------------------ Freemasonry
def square_compass(b="#2f4684", paper="#dbe6ea"):
    """The lodge's square and compasses in blue outline, round a G; drawn at plate size."""
    sq = path("M21.6 80L28 72.6L56.4 101L84.8 72.6L91.2 80L56.4 114.6Z", paper, stroke=b, sw=1.7, join="miter")
    ticks = "".join(f"M{29 + i * 4.4:.1f} {85.6 + i * 4.4:.1f}l{2.4 if i % 2 else 1.6} {-2.4 if i % 2 else -1.6}M{83.8 - i * 4.4:.1f} {85.6 + i * 4.4:.1f}l{-2.4 if i % 2 else -1.6} {-2.4 if i % 2 else -1.6}" for i in range(6))
    out = sq + path(ticks, "none", stroke=b, sw=1)
    for s in (1, -1):
        out += g(path("M-3.4 -20L2.4 -18L-1 -8L-9 6L-20 34L-26 42.6L-25.6 33L-14 2Z", paper, stroke=b, sw=1.5, join="round") + path("M-19.4 33L-26 42.6L-25.6 32Z", b), 56.4, 66, s, 1)
    return out + circle(56.4, 46.4, 5.2, b) + circle(56.4, 46.4, 2.7, paper, stroke=b, sw=.6) + path("M54.8 48L58 44.8", "none", stroke=b, sw=.9) + lab(56.6, 92, "G", 24, b, 19, OLDSERIF, "700")


@fl("Freemasonry")
def freemasonry(k):
    b = "#2f4684"
    k.add(square_compass())
    slots(k, "#6f7570", "#5a605c")
    k.face = "#dbe6ea"
    decal(k, "#2f3236", "#8a9296")
    name(k, b, w=133, x=149, size=24)
    number(k, b, x0=118, x1=282, y=45, h=69)
    k.over(lab(149, 136.6, "In God We Trust", 14.4, "#4a5e96", 137))


# ------------------------------------------------------------------ Hospice
def folded_butterfly(o="#d8792f", lt="#eba868", dk="#17110f", v="#6b4aa8"):
    """An orange butterfly at rest, wings raised, facing down to the right; drawn at plate size."""
    out = blob("72,95! 77,72 82,60 89,53! 91,58 88,68 85,78 80,92!", o, stroke=dk, sw=1.6) + "".join(pen(p, dk, .9) for p in ("74,92 80,74 88,57", "79,68 86,68", "77,75 85,76", "76,82 83,83", "75,88 81,88")) + blob("85,58 89,53! 91,58 89,65!", dk)
    out += blob("71,97! 73,84 74,72 72,58 67,49 62,45! 56,51 50,60 48,72 50,82!", o, stroke=dk, sw=2.4)
    out += "".join(pen(p, dk, .9) for p in ("70,94 68,72 62,50", "69,92 60,72 55,56", "67,90 56,76 50,68", "71,90 72,72 70,58")) + "".join(ellipse(x, y, 1.6, 2.4, dk, rotate=a) for x, y, a in ((65, 60, 10), (59, 66, 30), (69, 66, 0), (62, 74, 30), (68, 78, 10), (55, 72, 40), (64, 84, 30)))
    out += "".join(circle(x, y, 1, c) for x, y, c in ((60, 48.4, WHITE), (56, 53, v), (52.4, 58, WHITE), (50, 64, v), (49.4, 70, WHITE), (49.6, 76, v), (66, 51, WHITE), (70, 57, v)))
    out += blob("73,97! 66,86 56,78 46,75 37,76! 31,84 30,92 32,100 37,105 44,107 56,103 66,99!", o, stroke=dk, sw=2.4)
    out += blob("36,80 32,88 33,98 40,104! 37,96 36,88!", v) + "".join(pen(p, dk, 1) for p in ("72,97 56,84 42,77", "71,97 52,88 35,83", "70,98 50,93 33,92", "70,98 52,98 36,101", "70,98 56,101 46,106"))
    out += "".join(ellipse(x, y, a, b, lt, rotate=t) for x, y, a, b, t in ((61, 86, 3.4, 1.4, 32), (50, 82, 3.4, 1.4, 22), (60, 91.6, 3.6, 1.3, 14), (47, 88, 3.6, 1.5, 12), (58, 96, 3.6, 1.2, 0), (46, 95.6, 3.4, 1.5, -4), (50, 101, 3, 1.1, -14))) + "".join(circle(x, y, 1, WHITE) for x, y in ((33.4, 86), (32.8, 91.6), (34, 97), (37.6, 102.4), (42.6, 104.6), (36, 81), (41, 77.4)))
    out += blob("79,90 80.6,95 77.6,98.6 71,102 65,108 59,111! 58.6,107 64,100 70,95 75,91!", dk) + circle(77.4, 95, 1.5, "#d9d4cc") + circle(77.8, 95, .8, dk)
    return out + pen("79,92 85,84 92,75", dk, .9) + pen("80,93 88,87 96,79", dk, .9) + circle(92.4, 74.6, 1, dk) + circle(96.4, 78.6, 1, dk) + "".join(pen(p, dk, .7) for p in ("70,102 70,107 72,109", "66,106 66,110 68,112", "73,100 75,104 77,105"))


@fl("Hospice: Every Day Is A Gift")
def hospice(k):
    p = "#5b2f80"
    k.face = k.lin([(0, "#e2eae6"), (.3, "#e6e9dc"), (.52, "#efd3a8"), (.72, "#f0a850"), (1, "#ee8c30")], 0, .45, 1, .55)
    k.add(folded_butterfly())
    border(k, "#d3ddd8", 3.4)
    slots(k, "#7a7f72", "#6a6f64")
    decal(k, "#26242a", "#b9b4bc")
    name(k, p, w=89, x=149, size=18, y=27)
    number(k, "#1c1a14", x0=122, x1=281, y=47, h=67)
    k.over(lab(100, 134, "HOSPICE:", 12, p, 54, OLDSERIF, "700"), lab(180.4, 134, "Every Day Is A Gift", 13, p, 99, OLDSERIF, "700", style="italic"))
