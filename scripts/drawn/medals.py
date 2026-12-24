"""Service medals, badges and branch emblems that insignia.py doesn't have, drawn
first for Texas and shared by any state that prints them. Everything is drawn
by eye in this file in the real award's ribbon colours and pendant shape.

medal(name, x, y, s) hangs an award from (x, y), the middle of its ribbon's top
edge: 27 wide and about 58 tall at s=1. PENDANT holds the ones drawn
here, AWARDS the ones that recolour insignia.py's, and any other name falls
through to honors.py and insignia.py. BADGES are drawn centred on 0, 0."""

import math

import honors as hon
import insignia as ins
from al_college import sm
from emblems import ellipse
from insignia import _mirror, _wreath, arc_text, facet_star, r1
from kit import OLDSERIF, SANS, circle, g, line, path, poly, rect, star, text

INK = "#17161a"
WHITE = "#ffffff"
PEW, PEW_D, PEW_L = "#c3b5a5", "#2f2a28", "#dfd4c8"
GLD, GLD_D, GLD_L = "#d3aa25", "#4a3508", "#f1da74"
STEEL, STEEL_D, STEEL_L = "#a5a8ad", "#33363c", "#d3d6da"


def blob(pts, fill, **kw):
    return path(sm(pts), fill, **kw)


def pen(pts, c, sw=.6, close=False, **kw):
    return path(sm(pts, close=close), "none", stroke=c, sw=sw, cap="round", join="round", **kw)


def polar(r, a):
    t = math.radians(a)
    return r1(r * math.cos(t)), r1(r * math.sin(t))


# ------------------------------------------------------------------ ribbons

_N, _Y, _G, _W = "#1b2a66", "#e6d81c", "#17694a", "#ffffff"
RIBBON = {
    "airmans": [("#2f5596", 8)] + [("#e8cf52", 2), (_N, 2)] * 6 + [("#e8cf52", 2), ("#2f5596", 8)],
    "armed_exp": [("#1f6a45", 2.6), (_Y, 3.6), ("#3a2418", 5), ("#4aa9e0", 9), (_N, 1.8), (_W, 2.2), ("#b8202e", 2.2), ("#4aa9e0", 9), ("#3a2418", 5), (_Y, 3.6), ("#1f6a45", 2.6)],
    "armed_reserve": _mirror([("#35a4d8", 1.5), ("#e2cb93", 1.8), ("#35a4d8", 1.2), ("#e2cb93", 1.8), ("#35a4d8", 1.6), ("#e2cb93", 14)], [("#35a4d8", 5.4)]),
    "armed_service": _mirror([("#2c6146", 4), ("#2f8f96", 4), ("#86b468", 4), ("#dccfa4", 4)], [("#8fc0ea", 9)]),
    "occupation": [(_W, 6), ("#0b0b0d", 17), ("#ab1c2e", 17), (_W, 6)],
    "china": [("#e2c81a", 3), ("#b81f28", 4.4), ("#e2c81a", 34), ("#b81f28", 4.4), ("#e2c81a", 3)],
    "coast_guard": _mirror([("#6cc0e2", 5.4), (_W, 1.9), ("#b8242e", 2.3), (_W, 1.9), ("#b8242e", 2.3), (_W, 1.9), ("#b8242e", 2.3), (_W, 1.9)], [("#6cc0e2", 4)]),
    "af_commend": _mirror([("#1c4a9c", 1.6), (_Y, 12.6), ("#1c4a9c", 1.2), (_Y, 1.6)], [("#1c4a9c", 8)]),
    "army_commend": _mirror([(_W, 2), (_G, 12), (_W, 1), (_G, 1.7), (_W, 1), (_G, 1.7), (_W, 1)], [(_G, 2)]),
    "cg_commend": _mirror([(_G, 3), (_W, 5.6), (_G, 10.4)], [(_W, 2.4)]),
    "joint_commend": _mirror([("#79c2e4", 7), (_W, 4.6), (_G, 3.4), (_W, 3.4)], [(_G, 7)]),
    "navy_commend": _mirror([(_G, 3), (_W, 4.6)], [(_G, 27)]),
    "navy_achieve": _mirror([("#1f9a56", 3), ("#e8662c", 5.4)], [("#1f9a56", 24)]),
    "national_defense": _mirror([("#b01c26", 15), (_W, 1), (_N, 1), (_W, 1), ("#b01c26", 1)], [(_Y, 9.6)]),
    "sw_asia": _mirror([(INK, 1.8), ("#e8dfc4", 4), (_N, 2), (_W, 2.4), ("#b8202e", 2.4), ("#e8dfc4", 7), ("#1f7046", 2.8)], [(INK, 2.4)]),
    "humanitarian": _mirror([("#7c2a86", 6), (_W, 2), ("#84add8", 9)], [("#0d1f42", 9)]),
    "gwot_exp": _mirror([("#58b8d8", 4.6), (_N, 2.2), (_W, 2), (_N, 2), (_W, 1), ("#d8d02a", 2), ("#3a86c0", 1.6), ("#d8d02a", 1.4)], [("#d0252e", 6.4)]),
    "gwot_service": _mirror([(_N, 4.6), ("#e8d21e", 4.4), ("#a81c2c", 4.4), (_W, 2.4)], [(_N, 10)]),
    "inherent": _mirror([("#1760ac", 6.4), ("#a4cdea", 2.4), ("#c6b9a6", 6.4), ("#a4cdea", 2)], [("#e69a1a", 9)]),
    "korea_defense": _mirror([("#176a48", 7), (_W, 3), ("#176a48", 2.4), ("#e0a82c", 2.4), ("#176a48", 2.6)], [("#1c5ea8", 10)]),
    "korea_service": _mirror([("#74c3e4", 20)], [(_W, 4.6)]),
    "kosovo": [("#1454a0", 16), ("#d8232e", 3.4), (_W, 5), ("#1454a0", 3.4), ("#d8232e", 16)],
    "mc_exp": _mirror([("#7c0c12", 2.2), ("#c9baa6", 13)], [("#7c0c12", 10.4)]),
    "mm_exp": _mirror([(_W, 3.6), ("#12855a", 8), (_W, 4.6), ("#8c1c34", 2.8), ("#26307a", 2.6)], [("#8c1c34", 2)]),
    "volunteer": _mirror([("#2f9fbe", 3), ("#dfb93e", 1.6), ("#2f9fbe", 5.6), ("#dfb93e", 9)], [("#2f8a4e", 1.6)]),
    "navy_marine": [("#1454a0", 9), (_Y, 9), ("#b01c26", 9)],
    "navy_exp": _mirror([("#232c80", 2.4), (_Y, 12.6)], [("#232c80", 10.6)]),
    "nuclear": _mirror([("#2f3f9c", 5), ("#2a7a4a", 1), ("#dcc02a", 1.8), ("#2a7a4a", 1.4), ("#2f3f9c", 9), ("#a8242e", 1.2), ("#2a7a4a", 1.2)], [("#2f3f9c", 9)]),
    "afghanistan": _mirror([("#1c7a4a", 2.4), ("#b81c2c", 6), (INK, 5), (_W, 6), ("#b81c2c", 1.2), (_W, 1)], [("#20408c", 1.8)]),
    "iraq": _mirror([("#d0242e", 6), (_W, 2.4), ("#1f7046", 1.2), (_W, 2.2), (INK, 6)], [("#c9b697", 9.6)]),
    "pow": _mirror([("#c82430", 2), (_W, 2.4), ("#26408c", 1.8), (_W, 4)], [(INK, 21)]),
    "vietnam": _mirror([("#1c6e48", 3), ("#efe01e", 11), ("#c0242e", 2.2), ("#efe01e", 5), ("#c0242e", 2.2)], [("#efe01e", 5)]),
    "ww2": _mirror([("#3a2a80", 2.2), ("#2a86a8", 1.8), ("#4aa03c", 1.8), ("#e8d21e", 1.8), ("#e0702a", 1.8), ("#e8d21e", 1.4), ("#4aa03c", 1.4), ("#2f58a8", 1.4), ("#3a2a80", 1.4), (_W, 1)], [("#a81c26", 20)]),
    "tx_homeland": _mirror([("#1f5a34", 6), ("#3a8a48", 6), ("#e2d83c", 7)], [("#2c2c90", 8)]),
    "tx_merit": _mirror([("#5a3590", 4.6), ("#dc5a2c", 4.6), ("#5a3590", 4.6), ("#dc3a34", 3.4)], [("#ecdc2a", 10)]),
    "tx_outstanding": [("#85878c", 5), ("#e2d43a", 5)] * 4 + [("#85878c", 5)],
    "dot": _mirror([("#e8ecf4", .6), ("#15448c", 7), ("#cc2430", 4.4)], [("#15448c", 18)]),
    "msm": _mirror([("#a01c58", 2.8), (_W, 7)], [("#a01c58", 17)]),
    "defense_msm": _mirror([("#a01c44", 8), (_W, 5), ("#2f62a4", 2), (_W, 1.6)], [("#2f62a4", 2.2)]),
    "cg_dsm": _mirror([("#5c2a86", 5.4), (_W, 1.8)], [("#3f9fb8", 18)]),
}
BARS = {
    "car_cg": [("#2a2f8c", 12), ("#e8d81c", 14), ("#2a2f8c", 1.6), (_W, 1.6), ("#d82630", 1.6), ("#e8d81c", 14), ("#d82630", 12)],
    "car_navy": [("#1c58a8", 12), ("#e8d81c", 14), ("#1c58a8", 1.6), (_W, 1.6), ("#a81c26", 1.6), ("#e8d81c", 14), ("#a81c26", 12)],
    "tx_humanitarian": [("#cc2a34", 8), (_W, 1.6), ("#26307c", 5), (_W, 1.6), ("#26307c", 30), (_W, 1.6), ("#26307c", 5), (_W, 1.6), ("#cc2a34", 8)],
}


def bar(name, w=64, h=18):
    """A ribbon bar centred on 0, 0."""
    return ins.bar(-w / 2, -h / 2, w, h, BARS[name], sw=.6)


# ------------------------------------------------------------------ pendants: centred on 0, 0, radius 13.6

R = 13.6


def coin(body="", c=PEW, dk=PEW_D, lt=PEW_L, r=R, ring=True):
    o = circle(0, 0, r, c, stroke=dk, sw=.7) + circle(-r * .15, -r * .2, r * .7, lt, .35)
    return o + (circle(0, 0, r1(r * .92), "none", stroke=dk, sw=.3) if ring else "") + body


def words(top, bottom=None, c=PEW_D, size=2.5, r=10.8, span=150, bspan=100):
    o = arc_text(top, r, 0, size, c, span=span, family=SANS, weight="800")
    if bottom:
        o += arc_text(bottom, r - .1, 180, size, c, span=bspan, family=SANS, weight="800", inside=True)
    return o


def spread_eagle(s=1.0, c=PEW, dk=PEW_D, shield=None, arrows=False):
    """A finer spread eagle, 20 wide and 15 tall at s=1."""
    w = "1,-2.6! 3,-6 6,-7.4 10,-7! 9.8,-5 9,-3.6! 9.4,-2.4 8,-1.4! 8,-.2 6.4,.4! 6,1.6 4,1.6 2,1!"
    o = path(sm(w), c, stroke=dk, sw=.45) + g(path(sm(w), c, stroke=dk, sw=.45), s=-1, sy=1)
    f = "".join(pen(p, dk, .35) for p in ("3.4,-4.4 6,-5.4 9.2,-5.2", "3.2,-2.8 6,-3.6 8.4,-3.4", "3,-1.2 5.4,-1.8 7.4,-1.4"))
    o += f + g(f, s=-1, sy=1) + path("M-1.8 2.4 L1.8 2.4 L3 7 L1 6.2 L0 7.8 L-1 6.2 L-3 7 Z", c, stroke=dk, sw=.45)
    o += blob("-2,-3 0,-4 2,-3 2.4,0 1.6,3 0,4.4 -1.6,3 -2.4,0", c, stroke=dk, sw=.45) + blob("-.9,-3.4 -1,-6 .2,-7.4 1.4,-6.6! 2.6,-5.8 1.3,-5.4! 1,-4 1,-3.4", c, stroke=dk, sw=.4)
    if shield:
        o += path("M-1.8 -1.8 L1.8 -1.8 L1.8 1.2 L0 3 L-1.8 1.2 Z", shield, stroke=dk, sw=.4) + path("M-.6 -.4 L-.6 2 M.6 -.4 L.6 2 M-1.8 -.5 L1.8 -.5", "none", stroke=dk, sw=.3)
    if arrows:
        o += line(-6, 8.4, 6, 5.6, dk, .7) + line(-6, 5.6, 6, 8.4, dk, .7) + path("M-7.4 9 L-5 7.4 L-4.6 8.8 Z M7.4 9 L5 7.4 L4.6 8.8 Z", dk)
    return g(o, 0, 0, s)


def laurel(r, c, dk, n=22, size=2.6):
    """A neat laurel ring: overlapping leaves either side of a stem."""
    o = circle(0, 0, r, "none", stroke=dk, sw=size * 1.5) + circle(0, 0, r, "none", stroke=c, sw=size * 1.2)
    for i in range(n):
        for off, t in ((-size * .42, 78), (size * .42, 102)):
            o += ellipse(*polar(r + off, 360 / n * i), size, size * .4, c, rotate=r1(360 / n * i + t), stroke=dk, sw=.3)
    return o


def anchors(s=.3, c=PEW_D, paper=PEW):
    return g(hon.crossed_anchors(c, (c, c), paper, False), 0, 0, s)


def hexagon(body="", c=PEW, dk=PEW_D, r=14):
    p = [polar(r, a) for a in range(-90, 270, 60)]
    q = [polar(r - 1.3, a) for a in range(-90, 270, 60)]
    return poly(p, c, stroke=dk, sw=.7) + poly(q, PEW_L if c == PEW else c, .35, stroke=dk, sw=.25) + body


def octagon(body="", c=PEW, dk=PEW_D, r=14):
    p = [polar(r, a + 22.5) for a in range(-90, 270, 45)]
    return poly(p, c, stroke=dk, sw=.7) + poly([polar(r - 1.3, a + 22.5) for a in range(-90, 270, 45)], "none", stroke=dk, sw=.3) + body


def _torch(h=10, c=GLD_L, dk=GLD_D):
    return path(f"M-1 0 L1 0 L.7 {h} L-.7 {h} Z", c, stroke=dk, sw=.4) + rect(-2, -1.4, 4, 1.6, c, .4, stroke=dk, sw=.4) + path("M-1.4 -1.4 C-2.4 -3.6 -.2 -4 -.4 -6 C2 -4.6 2.4 -3 1.4 -1.4 Z", c, stroke=dk, sw=.4)


def _airmans():
    b, d, l_ = "#8f7434", "#2a1f08", "#e4d29a"
    o = coin("", b, d, "#b99a4e") + arc_text("AIRMAN’S", 11, -62, 2.4, l_, span=66, family=SANS, weight="800") + arc_text("MEDAL", 11, 58, 2.4, l_, span=48, family=SANS, weight="800")
    o += blob("1.6,-6.8 3.6,-7 4.6,-5.4 4,-3.4! 5.6,-1.6 5.6,2 4.6,5! 6.6,7.4 5,9.6! 0,10.4 -2,9! 1.6,8 2,6.4! -1,6 -3.4,8.6 -4.6,9.8! -5.6,8.6 -3.6,5 -.6,3.6! 1,.4 1,-2! -1,-2.6 -3.4,-4! -2.6,-5 .6,-4!", l_, stroke=d, sw=.5)
    o += path("M1 -7 L5.6 -7.4 L4.4 -9 L2.2 -8.8 Z", l_, stroke=d, sw=.4) + blob("-6.8,-8.4! -5,-7 -4,-8.6! -3.4,-6 -5,-4.4 -6.6,-5!", l_, stroke=d, sw=.4) + pen("5.4,3 8,4 10,3.4", l_, .8)
    return o


def _armed_exp():
    o = coin("") + words("ARMED FORCES", "EXPEDITIONARY SERVICE", size=2.3, span=124, bspan=168)
    o += star(0, 0, 8, PEW_L, .5, points=8, stroke=PEW_D, sw=.4) + circle(0, 0, 8.6, "none", stroke=PEW_D, sw=.3)
    return o + g(spread_eagle(.78, PEW, PEW_D), 0, .4, 1, rotate=-14)


def _armed_reserve():
    y, d = "#d9bb5e", "#3f2f0a"
    o = coin("", y, d, "#f2dfa0") + "".join(star(*polar(11.2, a), 1.2, "#b89228", stroke=d, sw=.25) for a in range(-150, 211, 30) if abs(a - 90) > 8 and abs(a + 90) > 8)
    o += g(path("M-9 -2 L-7.4 1.4 L6 5.6 L6.6 4.4 Z", y, stroke=d, sw=.5), 0, 1, 1, rotate=24) + g(path("M9 -2 L7.4 1.4 L-6 5.6 L-6.6 4.4 Z", y, stroke=d, sw=.5), 0, 1, 1, rotate=-24)
    return o + line(-7, 8, 6, -2, d, 1.6) + line(-7, 8, 6, -2, y, .8) + line(7, 8, -6, -2, d, 1.6) + line(7, 8, -6, -2, y, .8) + g(_torch(13, "#f2dfa0", d), 0, -4)


def _armed_service():
    o = coin("") + words("ARMED FORCES SERVICE", size=2.2, span=190) + path("M-8 7.6 L8 7.6 M-7 9.6 L7 9.6", "none", stroke=PEW_D, sw=.4)
    o += "".join(line(*polar(3.6, a), *polar(8.4, a), PEW_D, .4) for a in range(-180, 1, 15))
    return o + blob("-1.4,-1! -3,-3.6 -.4,-4.6 -.4,-7.4! 2.6,-5 3,-2.6 1.4,-1!", PEW_L, stroke=PEW_D, sw=.5) + path("M-4.4 -1 L4.4 -1 L3 2 L1.8 2.4 L1.6 9 L-1.6 9 L-1.8 2.4 L-3 2 Z", PEW_L, stroke=PEW_D, sw=.5)


def _occupation():
    y, d = "#b98a14", "#3a2806"
    o = coin("", y, d, "#d9b03a", ring=False) + text(0, -6.4, "ARMY OF", 2.7, d, "900", SANS) + text(0, -3.4, "OCCUPATION", 2.7, d, "900", SANS, fit=17)
    for x in (-7.6, 4.2):
        o += rect(x, -1, 5, 7, "#a0750e", stroke=d, sw=.45) + path(f"M{x - .6} -1 L{x + 5.6} -1 M{x + 1} 1.4 L{x + 1} 3 M{x + 3.8} 1.4 L{x + 3.8} 3", "none", stroke=d, sw=.5)
    o += path("M-12 4.6 L12.4 2.6 L12.6 5.8 L-12 8 Z", "#c99a22", stroke=d, sw=.45) + "".join(path(f"M{x} 8.4 C{x + .6} 5.8 {x + 4} 5.6 {x + 4.4} 8.2 Z", "#5a4208") for x in (-9.6, -3.4, 2.8))
    return o + path("M-10 9.4 L10 9.4 M-8.4 11 L8.4 11", "none", stroke=d, sw=.4)


def _china():
    y, d = "#a28a24", "#33290a"
    o = coin("", y, d, "#c6ae4a", ring=False) + words("CHINA", "SERVICE", d, 2.6, 11, 84, 92)
    o += path("M-6.6 4 L7 4 L5.6 7 L-5 7 Z", y, stroke=d, sw=.5) + "".join(blob(f"{x},-{h} {x + 3.4},-{h - 1.6} {x + 3.8},2.6! {x - .6},2.6!", "#c6ae4a", stroke=d, sw=.45) + "".join(line(x - .2, 2.4 - i * 2.2, x + 3.6, 2.2 - i * 2, d, .3) for i in range(1, 4)) for x, h in ((-5.4, 5), (-.8, 7.6), (3.6, 4.6)))
    return o + pen("-8,8.4 -4,7.8 0,8.6 4,7.8 8,8.4", d, .4)


def _coast_guard():
    return octagon(circle(0, 0, 11.4, "none", stroke=PEW_D, sw=.4) + anchors(.245) + arc_text("UNITED STATES COAST GUARD", 3.9, 0, 1.3, PEW_D, span=300, family=SANS, weight="800"))


def _combat_af():
    s, d = "#84888f", "#26282d"
    o = circle(0, 0, 13, "none", stroke=d, sw=4) + circle(0, 0, 13, "none", stroke=s, sw=3) + "".join(ellipse(*polar(13, a), 2, .9, "#aeb2b8", rotate=a + 58, stroke=d, sw=.3) for a in range(0, 360, 20))
    return o + g(spread_eagle(1.62, s, d, "#c8ccd2"), 0, 1.6) + star(0, -12.4, 2.6, "#c8ccd2", stroke=d, sw=.4)


def _af_commend():
    o = g(spread_eagle(.8), 0, -5.4) + "".join(circle(x, -1.4 + abs(x) * .1, 1.6, PEW_L, stroke=PEW_D, sw=.35) for x in (-4.6, -2, 2, 4.6))
    o += path("M-6 -.6 L6 -.6 L6 5 C6 8 2 9 0 10.6 C-2 9 -6 8 -6 5 Z", PEW_L, stroke=PEW_D, sw=.5)
    return hexagon(o + path("M-4 6 L4 1.6 M4 6 L-4 1.6 M-4.6 3.8 L4.6 3.8 M0 1 L0 8", "none", stroke=PEW_D, sw=.6))


def _commend():
    return hexagon(g(spread_eagle(1.02, PEW_L, PEW_D, PEW_L, True), 0, -.4))


def _cg_commend():
    lines = "".join(line(0, 0, *polar(12.6, a), PEW_D, .3) for a in range(-90, 270, 60))
    return hexagon(lines + anchors(.25) + arc_text("UNITED STATES COAST GUARD", 3.9, 0, 1.3, PEW_D, span=300, family=SANS, weight="800"))


def _joint():
    gr = "#17694a"
    o = circle(0, 0, 11, gr, stroke=PEW_D, sw=.6) + "".join(star(x, y, .85, WHITE) for x, y in ((-2, -8.6), (2, -8.6), (0, -6.8), (-3.6, -6.6), (3.6, -6.6), (-1.8, -5), (1.8, -5)))
    o += path("M-9.4 1 L-4 4 L-4.4 9.6 L4.4 9.6 L4 4 L9.4 1", "none", stroke=PEW_L, sw=.8)
    return o + laurel(12, PEW, PEW_D, 24, 1.8) + g(spread_eagle(.98, PEW, PEW_D, PEW_L, True), 0, .6)


def _national_defense():
    return coin(words("NATIONAL DEFENSE", size=2.3, span=170) + g(spread_eagle(1), 0, .4) + path("M-7 7.4 C-3 9.4 3 9.4 7 7.4", "none", stroke=PEW_D, sw=.8) + "".join(ellipse(x, 9 - abs(x) * .12, 1.5, .6, PEW_L, rotate=x * 5, stroke=PEW_D, sw=.25) for x in (-6, -3, 3, 6)))


def _sw_asia():
    o = pen("-9.6,-6 -4,-7.4 0,-6 5,-7.6 9.4,-6.4", PEW_D, .4) + path("M-9 -3.6 L-3.6 -3.6 L-4.6 -5 L-7.4 -5 Z M2.6 -3.4 L8.6 -3.4 L7.6 -4.6 L5.6 -4.6 L5 -6 L4.2 -4.6 Z", PEW_D) + path("M-5.4 -5 L-2.6 -5.8", "none", stroke=PEW_D, sw=.5)
    o += text(0, .6, "SOUTHWEST ASIA", 2.4, PEW_D, "900", SANS, fit=21) + text(0, 3.3, "SERVICE", 2.4, PEW_D, "900", SANS, fit=10)
    return coin(o + pen("-11,4.8 -5,4 1,5.4 7,4.2 11,5", PEW_D, .4) + path("M-7 7 L6 5.6 L7.4 6.2 L1 7.4 L3 9 L-1 7.8 Z", PEW_D) + pen("-8.6,9.6 -3,8.8 2,10 7.6,9.4", PEW_D, .4) + pen("-6,11 0,10.6 5,11.2", PEW_D, .4))


def _humanitarian():
    hand = blob("8.6,8.4! 3,3.6 -1,4.8! -4.6,4.4 -8.4,2.4 -9,1! -6,.8 -3.4,1.4! -7,-1 -9.6,-4! -8.4,-5 -4.4,-1.6! -6.4,-5 -7.4,-7.4! -6,-8 -1.8,-3! -3,-6.4 -3,-8.4! -1.4,-8.4 1,-4 2.6,-2! 2.8,-4.4 4,-5.4! 5.2,-4 5,-.4 9.8,5!", "#d9b43a", stroke="#3f2f06", sw=.6)
    return coin(hand + pen("-3.4,1.4 -1,2 1,2.6", "#3f2f06", .4) + pen("-4.4,-1.6 -1.6,.6", "#3f2f06", .4) + pen("-1.8,-3 .4,-.4", "#3f2f06", .4), "#cfa322", "#3f2f06", "#e8c860")


def _gwot_exp():
    o = "".join(ellipse(*polar(11, a), 2, .8, PEW_L, rotate=a + 70, stroke=PEW_D, sw=.3) for a in list(range(-60, 70, 14)) + list(range(120, 250, 14)))
    o += line(-6, 8.6, 7, -4, PEW_D, .8) + line(6, 8.6, -7, -4, PEW_D, .8) + path("M-4.4 -3 L4.4 -3 L4.4 3 C4.4 6 1.6 7.4 0 8.6 C-1.6 7.4 -4.4 6 -4.4 3 Z", PEW_L, stroke=PEW_D, sw=.5) + path("M-2.6 .6 L-2.6 6 M-.9 .6 L-.9 7.4 M.9 .6 L.9 7.4 M2.6 .6 L2.6 6", "none", stroke=PEW_D, sw=.45)
    return coin(o + g(spread_eagle(.82), 0, -3))


def _gwot_service():
    o = words("WAR ON TERRORISM SERVICE MEDAL", size=2.05, span=262) + circle(0, -3.4, 5, PEW_L, stroke=PEW_D, sw=.45) + "".join(ellipse(0, -3.4, rx, 5, "none", stroke=PEW_D, sw=.3) for rx in (1.7, 3.6)) + path("M-5 -3.4 L5 -3.4 M-4.2 -6 L4.2 -6 M-4.2 -.8 L4.2 -.8", "none", stroke=PEW_D, sw=.3)
    return coin(o + g(spread_eagle(.76, PEW, PEW_D, PEW_L), 0, 3.6))


def _inherent():
    o = words("INHERENT RESOLVE", "CAMPAIGN", size=2.1, span=150, bspan=66) + path("M0 -8.6 L1.1 -6.6 L1.1 -1 L-1.1 -1 L-1.1 -6.6 Z", PEW_L, stroke=PEW_D, sw=.45) + rect(-2.4, -1.2, 4.8, 1.1, PEW, .3, stroke=PEW_D, sw=.4)
    for s in (1, -1):
        o += g(blob("0,0 2,-3.6 5.6,-4 7.4,-1.4 6,1 3,.8! 4.4,3 3.4,6 1,7.4 0,6", PEW_L, stroke=PEW_D, sw=.5) + pen("2,-1 4,-2.4 5.6,-1.4", PEW_D, .35), 0, 0, s, 1)
    return coin(o + ellipse(0, 3.4, 1.4, 3, PEW, stroke=PEW_D, sw=.4))


def _korea_defense():
    o = words("KOREA DEFENSE SERVICE", size=2.15, span=206) + circle(0, .4, 8, PEW_L, stroke=PEW_D, sw=.4)
    o += pen("-4.6,5.6 -1,7.4 4,6 6.4,2 5,-3.6 0,-5.8 -4,-3.4 -4,.4 -.6,1.6 1.4,-.6", PEW_D, 2.2) + pen("-4.6,5.6 -1,7.4 4,6 6.4,2 5,-3.6 0,-5.8 -4,-3.4 -4,.4 -.6,1.6 1.4,-.6", PEW, 1.3)
    return coin(o + "".join(pen(p, PEW_D, .4) for p in ("5,-3.6 7,-5", "6.4,2 8,3", "0,-5.8 .4,-7.6", "2,-1 3.6,-1.6", "1.6,-.2 3,.6")))


def _korea_service():
    o = words("KOREAN SERVICE", size=2.4, span=176) + path("M-8.4 -4 C-6 -4.4 -5 -5.6 -5 -6.6 L5 -6.6 C5 -5.6 6 -4.4 8.4 -4 L7.6 -2.6 L-7.6 -2.6 Z", PEW_L, stroke=PEW_D, sw=.5) + rect(-6.4, -2.6, 12.8, 1.6, PEW, stroke=PEW_D, sw=.4)
    o += rect(-6.4, -1, 2.4, 10, PEW_L, stroke=PEW_D, sw=.45) + rect(4, -1, 2.4, 10, PEW_L, stroke=PEW_D, sw=.45) + path("M-4 1 L4 1 L4 9 L-4 9 Z M-1.6 9 L-1.6 4 C-1.6 2.6 1.6 2.6 1.6 4 L1.6 9", "none", stroke=PEW_D, sw=.5)
    return coin(o + line(-8, 9.2, 8, 9.2, PEW_D, .6), ring=False)


def _kosovo():
    o = text(0, -4.4, "KOSOVO", 3, PEW_D, "900", SANS, fit=13) + text(0, -1.4, "CAMPAIGN", 3, PEW_D, "900", SANS, fit=18)
    o += "".join(line(*polar(7.6, a), *polar(12, a), PEW_D, .45) for a in range(-150, -29, 15)) + "".join(line(0, 6, *polar(8, a), PEW_D, .4) for a in (-60, -75, -90, -105, -120) if False)
    for s in (1, -1):
        o += g(blob("0,4 2,.6 5,1 8,5 9.4,9! 5,11.6 1,12 0,10", PEW_L, stroke=PEW_D, sw=.5) + pen("2,3 4,5 5.4,9", PEW_D, .4) + pen("6,3 8,4 11.6,2", PEW_D, .5) + pen("7.4,5 10,5.6 12,4.6", PEW_D, .4), 0, -.4, s, 1)
    return coin(o)


def _mc_exp():
    o = words("EXPEDITIONS", size=2.4, span=196) + blob("-1.6,-7.6 .6,-8.4 1.8,-6.6 .8,-4.8! 3.4,-3.6 3.6,.6 2.4,3! 5,5.6 5.4,9.4! 3.6,9.6 1.4,5.4! -1.4,7.4 -4.6,9.4! -5.6,8 -1.6,4 -1.4,1! -2.4,-1.6 -1.4,-4.6!", PEW_L, stroke=PEW_D, sw=.55)
    return coin(o + line(-7.4, -3, 6, .6, PEW_D, .9) + pen("-1,-3.4 -3,-1.6", PEW_D, .8) + pen("-8.6,10 -4,9.4 0,10.4 4,9.6 8.6,10", PEW_D, .5))


def _mm_exp():
    y, d = "#c9b25a", "#7a6420"
    return coin(g(spread_eagle(1.24, "#dcc878", d), 0, -.6) + line(0, -8, 0, 8.4, d, 1.2) + pen("-5.6,4 -4,7.4 0,9 4,7.4 5.6,4", d, 1.2) + circle(0, -8.6, 1.2, "none", stroke=d, sw=.7) + laurel(11.6, "#dcc878", d, 26, 1.3), y, d, "#efe0a0", ring=False)


def _volunteer():
    o = circle(0, 0, 11.4, "none", stroke=PEW_D, sw=.4) + "".join(ellipse(*polar(5.4, a), 5, 2.3, PEW_L, rotate=a, stroke=PEW_D, sw=.5) for a in range(-90, 270, 72)) + star(0, 0, 10.4, "none", .4, stroke=PEW_D, sw=.5)
    return coin(o + circle(0, 0, 1.6, PEW_L, stroke=PEW_D, sw=.4) + "".join(ellipse(*polar(12.4, a), 1.5, .5, PEW_L, rotate=a + 70, stroke=PEW_D, sw=.2) for a in range(0, 360, 18)), ring=False)


def _navy_achieve():
    y, d = "#dfae1e", "#4a3508"
    o = octagon("", y, d, 14.4) + "".join(star(x, z, 2.1, "#f4d860", stroke=d, sw=.4) for x in (-7.6, 7.6) for z in (-8, 8))
    return o + circle(0, -7.6, 1.6, "none", stroke=d, sw=.9) + line(0, -6, 0, 8, d, 2.4) + line(0, -6, 0, 8, "#f4d860", 1.2) + line(-4, -3.6, 4, -3.6, d, 1.5) + pen("-7,2 -5.4,6.6 0,8.8 5.4,6.6 7,2", d, 2.6) + pen("-7,2 -5.4,6.6 0,8.8 5.4,6.6 7,2", "#f4d860", 1.3) + path("M-8.6 3 L-7 -.6 L-5 3 Z M8.6 3 L7 -.6 L5 3 Z", d) + pen("0,-7 3,-5 -2,-1 2.6,3 -1,6", d, .5)


def _navy_marine():
    o = g(spread_eagle(1), 0, -4) + line(-9.6, 4.6, 9.6, 4.6, PEW_D, 1.6) + line(-9.6, 4.6, 9.6, 4.6, PEW_L, .7) + pen("8,1.6 10.6,4.6 8,7.4", PEW_D, .8) + circle(-9.8, 4.6, 1.2, "none", stroke=PEW_D, sw=.6)
    return octagon(o + circle(0, 7.2, 2.6, PEW_L, stroke=PEW_D, sw=.45) + path("M-2.6 7.2 L2.6 7.2 M0 4.6 L0 9.8", "none", stroke=PEW_D, sw=.3) + text(0, 12.2, "HEROISM", 2, PEW_D, "900", SANS, fit=9))


def _navy_exp():
    o = words("EXPEDITIONS", size=2.3, span=140) + blob("-3,-4.6 -1.4,-6 .2,-4.6 -.4,-3! 2.4,-1.4 2,2.4 .6,4! 2.6,6.4 2,9.6! .4,9.4 -1.6,5! -4.4,7 -7,8.6! -7.6,7 -4,3 -4,.6! -6.6,-.6 -5,-2.4 -3,-2.6!", PEW_L, stroke=PEW_D, sw=.5)
    o += blob("3.6,-3 5,-4.4 6.6,-3 6,-1.4! 8,.4 7.6,4 6.8,5.6! 8,9 6.6,9.4! 5,6 4,8.6! 2.6,8 4.4,3 3.6,.4!", PEW, stroke=PEW_D, sw=.5) + line(-7, -4.6, 5, 2.6, PEW_D, .8)
    return coin(o + pen("-9,9.6 -3,10.4 3,9.8 9,10", PEW_D, .5))


def _nuclear():
    c, d, l_ = "#a59a52", "#2f2a10", "#cfc684"
    o = "".join(ellipse(0, 0, 12, 4.4, "none", rotate=a, stroke=d, sw=1.6) + ellipse(0, 0, 12, 4.4, "none", rotate=a, stroke=l_, sw=.7) for a in (30, 90, 150))
    return coin("".join(ellipse(*polar(11.6, a), 1.9, .7, l_, rotate=a + 64, stroke=d, sw=.25) for a in range(0, 360, 15)) + o + facet_star(0, 0, 3.4, "#8c7f38", d, l_), c, d, "#c4ba70")


AFG = "M-9 1 L-8.6 -2 L-6 -4 L-4 -3.6 L-2 -6 L1 -6 L3 -7 L5 -6.4 L9.6 -7 L6.6 -4.6 L4.6 -3 L4 -.6 L1.6 1 L1 3.6 L-2 5 L-6 5 L-7.4 3.4 Z"


def _afghanistan():
    c, d, l_ = "#b88a48", "#4a2f10", "#dcb878"
    o = path(AFG, "#7a4e22", stroke=d, sw=.4) + path("M-11 7 L-7 3.4 L-4.4 6 L-1 3 L2.6 6.4 L6 3.8 L11 7.4 C8 11.6 -8 11.6 -11 7 Z", l_, stroke=d, sw=.4) + pen("-7,3.4 -6,6 -7.4,8", d, .35) + pen("-1,3 0,6 -1.6,9", d, .35) + pen("6,3.8 6,6.6 7.6,8.4", d, .35)
    return coin(o + words("AFGHANISTAN CAMPAIGN", c=WHITE, size=2.3, r=11, span=232), c, d, l_, ring=False)


IRAQ = "M-5.4 -7.6 L-1.6 -8.2 L.6 -4.8 L2.4 -4 L2 -1 L4 1.4 L7.6 4 L8.4 6.6 L5 7 L3 7.4 L-1 5 L-7.6 1.6 L-7.8 -.8 L-3.6 -3 L-3.4 -5.6 Z"


def _iraq():
    c, d, l_ = "#d9cb84", "#3a3010", "#efe6b6"
    o = "".join(ellipse(*polar(11.6, a), 1.8, .6, "#8c7f3a", rotate=a + 60, stroke=d, sw=.2) for a in list(range(20, 80, 12)) + list(range(100, 165, 12)))
    return coin(o + path(IRAQ, "#b5832a", stroke=d, sw=.5) + pen("-1.6,-7 -1,-3 1.6,1 5,5", d, .4) + pen("-5,-3 -3,0 1,2.6 4.6,5.4", d, .4) + words("IRAQ CAMPAIGN", c=d, size=2.4, r=11, span=170), c, d, l_, ring=False)


def _pow():
    y, d = "#d2b84a", "#33290a"
    o = circle(0, 0, R, "#e8dca0", stroke=d, sw=.6) + "".join(line(*polar(11.6, a), *polar(13.4, a + 9), d, .5) + line(*polar(13.4, a), *polar(11.6, a + 9), d, .5) for a in range(0, 360, 18)) + circle(0, 0, 12.4, "none", stroke=y, sw=1)
    w = "1.2,-4.6! 4,-5.6 7.4,-4.4 9,-1.4! 9,3 6.6,8.4! 6,6 5,8.6! 4.6,6 3.4,7.6! 3,3 1.4,1!"
    f = path(sm(w), y, stroke=d, sw=.5) + pen("4,-3 6,2 6,6", d, .4) + pen("2.6,-2.6 4,2 4.4,5.6", d, .4)
    return o + f + g(f, s=-1, sy=1) + blob("-2,-5 0,-6 2,-5 2.4,1 1.4,5 0,6.4 -1.4,5 -2.4,1", y, stroke=d, sw=.5) + path("M-1.6 6 L1.6 6 L2.4 10.6 L0 9.6 L-2.4 10.6 Z", y, stroke=d, sw=.45) + blob("-1.2,-5 -1.4,-8 .2,-9.6 1.6,-8.6! 3,-7.6 1.6,-7! 1.2,-5.4", y, stroke=d, sw=.45)


def texas(s=1.0, c="none", **kw):
    """Texas, 100 wide at s=1, centred."""
    from tx import SHAPE
    return g(path(SHAPE, c, **kw), -50 * s, -47 * s, s)


def _tx_homeland():
    y, d = "#e3d68c", "#8a7424"
    o = circle(0, 0, R, y, stroke=d, sw=.8) + circle(0, 0, 9, WHITE, stroke=d, sw=.9) + words("TEXAS HOMELAND", "DEFENSE SERVICE MEDAL", d, 2.1, 10.4, 150, 176)
    return o + star(0, .4, 8.4, WHITE, stroke=d, sw=.6) + g(hon.minuteman(INK, INK, INK, INK, INK), .3, .8, .115)


def _tx_merit():
    y, d = "#dcc52a", "#6a560a"
    o = coin(words("MERITORIOUS SERVICE", "TEXAS NATIONAL GUARD", d, 1.9, 10.9, 156, 176), y, d, "#f0e06a") + circle(0, 0, 9.4, "none", stroke=d, sw=.4) + star(0, 0, 8.6, "#e8d64a", .45, points=8, stroke=d, sw=.5)
    return o + "".join(line(0, 0, *polar(8, a), d, .45) for a in range(0, 360, 45)) + star(0, 0, 4, "#f4ea90", .5, points=8, stroke=d, sw=.35)


def _tx_outstanding():
    y, d = "#dcc52a", "#6a560a"
    return coin(words("OUTSTANDING SERVICE MEDAL", "TEXAS", d, 1.9, 10.9, 236, 40), y, d, "#f0e06a") + circle(0, 0, 9.4, "none", stroke=d, sw=.4) + texas(.142, "#e8d64a", stroke=d, sw=4)


def _enamel(body, band="#1c6a3c"):
    """A gold sunburst inside a green laurel ring."""
    y, d = "#d9b23a", "#4a3508"
    o = circle(0, 0, 12.4, y, stroke=d, sw=.6) + laurel(12.4, band, "#0c3a1e", 22, 2.4) + circle(0, 0, 9, y, stroke=d, sw=.5) + "".join(line(*polar(5, a), *polar(8.8, a), d, .25) for a in range(0, 360, 12))
    return g(spread_eagle(.44, y, d), 0, -17) + o + body


def _dot():
    d = "#4a3508"
    o = "".join(g(path("M-7.4 -7.4 L7.4 7.4 M5 -8 L8 -5 M-8 5 L-5 8", "none", stroke=d, sw=1.1), rotate=a) for a in (0, 90))
    return _enamel(o + circle(0, 0, 5.6, "#efd060", stroke=d, sw=.5) + "".join(g(blob("0,0 2,-1.6 2,-4.6! 4,-2.4 3.4,.6 1,1.4", "#143f86"), rotate=a) for a in (0, 120, 240)))


def _vietnam():
    o = "".join(pen(f"{x},-9 {x + .4},-1", PEW_D, .5) + "".join(ellipse(x + s * 1.6, y, 1.7, .5, PEW_L, rotate=s * 28, stroke=PEW_D, sw=.25) for y in (-9, -7, -5) for s in (1, -1)) for x in (-4, 0, 4))
    o += pen("-9.4,1.6 -6,-1.6 -2,1.6 2,-1.4 6,1.4 9.4,-1.6", PEW_D, 2.2) + pen("-9.4,1.6 -6,-1.6 -2,1.6 2,-1.4 6,1.4 9.4,-1.6", PEW_L, 1.2) + path("M-9 1.8 L-11.4 3 L-10.6 .4 Z M9 -1.4 L11.4 -2.8 L11 0 Z", PEW_D)
    return coin(o + text(0, 5.4, "REPUBLIC OF", 1.9, PEW_D, "900", SANS, fit=12) + text(0, 8.2, "VIETNAM", 2.6, PEW_D, "900", SANS, fit=13) + text(0, 10.6, "SERVICE", 1.9, PEW_D, "900", SANS, fit=8))


def _ww2():
    c, d, l_ = "#dcc38a", "#5a4414", "#f0e2b8"
    o = "".join(line(*polar(3, a), *polar(12.6, a), d, .3) for a in range(-180, 1, 12)) + text(-7, 5, "WORLD", 2, d, "800", OLDSERIF, fit=8) + text(7.2, 5, "WAR II", 2, d, "800", OLDSERIF, fit=8)
    fig = blob("-1.3,-8 0,-9.6 1.3,-8 1,-6.4! 3.2,-5 3,-2! 6,-.6 7,1! 5.6,1.6 2.4,0! 2.8,6 3.6,12.4! -3.6,12.4! -2.8,6 -2.4,0! -5,2 -6.6,2! -6.4,.6 -3.4,-2! -3.2,-5 -1,-6.4!", "#b8963c", stroke=d, sw=.5)
    return coin(o + fig + pen("-1,0 -1.4,6 -1.6,12", d, .4) + pen("1,0 1.4,6 1.6,12", d, .4) + pen("-2.4,-1 0,-.4 2.4,-1", d, .5), c, d, l_, ring=False)


def _defense_msm():
    y, d = "#b88d2a", "#3f2d06"
    return circle(0, 0, 12.4, y, stroke=d, sw=.5) + laurel(12, y, d, 24, 2) + poly([polar(8.4, a) for a in range(-90, 270, 72)], "#caa040", stroke=d, sw=.5) + g(spread_eagle(1.16, "#d8b250", d, "#caa040"), 0, 0)


def _cg_dsm():
    y, d = "#dba52a", "#4a3508"
    o = path("M-7.6 4 L8 3 L6.4 6.6 C3 8 -4 8 -6.6 7 Z", "#e9c25a", stroke=d, sw=.5) + blob("-4,3! -4.6,-3 -2,-7! .4,-2 0,2.6!", "#f0d27a", stroke=d, sw=.5) + blob("1,2.6! 1,-3 2.6,-8! 6,-3 6.4,2.4!", "#f0d27a", stroke=d, sw=.5)
    return coin(o + pen("-9,8.4 -4,7.8 1,8.8 6,7.8 9,8.4", d, .45) + words("U.S. COAST GUARD", "DISTINGUISHED SERVICE", d, 2.1, 10.9, 134, 170), y, d, "#efcc6a")


def _msm():
    o = star(0, -3.6, 9.6, PEW, .62, points=6, stroke=PEW_D, sw=.5) + "".join(line(0, -3.6, *(lambda p: (p[0], p[1] - 3.6))(polar(9, a)), PEW_D, .35) for a in range(-90, 270, 60))
    o += "".join(ellipse(*(lambda p: (p[0], p[1] + .6))(polar(10.6, a)), 3, 1.1, PEW_L, rotate=a + (56 if a < 90 else -56), stroke=PEW_D, sw=.35) for a in (4, 18, 32, 46, 60, 74, 176, 162, 148, 134, 120, 106))
    return o + star(0, -2, 6.4, PEW_L, stroke=PEW_D, sw=.45) + g(spread_eagle(1.1, PEW_L, PEW_D), 0, 4)


# name: (pendant, radius centre below the ribbon's top, ribbon name)
PENDANT = {
    "airmans": _airmans, "armed_exp": _armed_exp, "armed_reserve": _armed_reserve, "armed_service": _armed_service, "occupation": _occupation, "china": _china,
    "coast_guard": _coast_guard, "combat_af": _combat_af, "af_commend": _af_commend, "army_commend": _commend, "navy_commend": _commend, "cg_commend": _cg_commend,
    "joint_commend": _joint, "navy_achieve": _navy_achieve, "national_defense": _national_defense, "sw_asia": _sw_asia, "humanitarian": _humanitarian, "gwot_exp": _gwot_exp,
    "gwot_service": _gwot_service, "inherent": _inherent, "korea_defense": _korea_defense, "korea_service": _korea_service, "kosovo": _kosovo, "mc_exp": _mc_exp,
    "mm_exp": _mm_exp, "volunteer": _volunteer, "navy_marine": _navy_marine, "navy_exp": _navy_exp, "nuclear": _nuclear, "afghanistan": _afghanistan, "iraq": _iraq,
    "pow": _pow, "tx_homeland": _tx_homeland, "tx_merit": _tx_merit, "tx_outstanding": _tx_outstanding, "dot": _dot, "vietnam": _vietnam, "ww2": _ww2,
    "cg_dsm": _cg_dsm, "msm": _msm, "defense_msm": _defense_msm,
}
GOLDEN = {"cg_dsm", "armed_reserve", "occupation", "china", "humanitarian", "mm_exp", "navy_achieve", "nuclear", "afghanistan", "iraq", "pow", "tx_homeland", "tx_merit", "tx_outstanding", "dot", "ww2", "defense_msm"}


def _combat_af_ribbon():
    """Red with thin yellow diagonals, cut to the ribbon's own outline."""
    edge = [(-13.5, 0), (13.5, 0), (13.5, 15), (4, 27), (-4, 27), (-13.5, 15)]

    def inside(x, y):
        return abs(x) <= (13.5 if y <= 15 else 13.5 - (y - 15) * 9.5 / 12) and 0 <= y <= 27
    o = poly(edge, "#d2262e")
    for c in range(-14, 44, 5):
        run = [(x / 4, c - x / 4 * .72) for x in range(-54, 55) if inside(x / 4, c - x / 4 * .72)]
        if len(run) > 3:
            o += line(r1(run[0][0]), r1(run[0][1]), r1(run[-1][0]), r1(run[-1][1]), "#ecc83a", .8)
    return o + poly(edge, "none", stroke="#6a1418", sw=.35)


def medal(name, x, y, s=1, v=False):
    """An award on its ribbon; v=True adds the bronze V for valor."""
    if name in PENDANT:
        rib = _combat_af_ribbon() if name == "combat_af" else ins.ribbon(RIBBON[name], 27, 0, 15, 8, 27)
        c, dk = (GLD, GLD_D) if name in GOLDEN else (PEW, PEW_D)
        body = rib + ins._loop(28, c, dk) + g(PENDANT[name](), 0, 43.4)
    else:
        body = AWARDS[name]() if name in AWARDS else hon.medal(name, 0, 0, 1)
    if v:
        body += path("M-3.4 8 L-1.2 8 L-1.5 8.9 L.1 13.6 L1.6 8.9 L1.2 8 L3.4 8 L3 8.9 L.7 16 L-.7 16 L-3 8.9 Z", "#d9a640", stroke="#4a3010", sw=.5)
    return g(body, x, y, s)


# ------------------------------------------------------------------ insignia.py's awards in the metal and ribbon colours Texas prints

def _tint(body, *pairs):
    """The same drawing with some of its colours swapped: "old new" pairs."""
    for p in pairs:
        old, new = p.split()
        body = body.replace(old, new)
    return body


def _hang(stripes, w=27, side=15, foot=8, bottom=27):
    return ins.ribbon(stripes, w, 0, side, foot, bottom)


def _af_cross():
    c, d = "#a8803a", "#4a3410"
    o = rect(-3, 27.6, 6, 32.6, c, stroke=d, sw=.6) + rect(-16.6, 41, 33.2, 6, c, stroke=d, sw=.6)
    o += path("M-3 27.6 L0 31 L3 27.6 M-3 60.2 L0 56.8 L3 60.2 M-16.6 41 L-13 44 L-16.6 47 M16.6 41 L13 44 L16.6 47", "none", stroke="#e8cf86", sw=.7)
    return ins._loop(25.4, GLD, GLD_D) + o + g(laurel(12, "#2f8a45", "#12401f", 20, 3), 0, 44) + g(spread_eagle(.94, "#e8cc3c", "#5a4408"), 0, 44)


def _army_dsm():
    k, d = "#d8b02c", "#4a3a0c"
    o = path("M-3.4 23.6 L3.4 23.6 L2.2 31 L4.6 34.4 L-4.6 34.4 L-2.4 31 Z", k, stroke=d, sw=.5)
    o += circle(0, 47.4, 12.6, "none", stroke=k, sw=3.8) + circle(0, 47.4, 12.6, "none", stroke="#141430", sw=2.9)
    o += g(arc_text("FOR DISTINGUISHED SERVICE", 11.8, 0, 2.2, "#f1da74", span=212, family=SANS, weight="800") + arc_text("MCMXVIII", 11.8, 180, 2.2, "#f1da74", span=66, family=SANS, weight="800", inside=True), 0, 47.4)
    return o + g(spread_eagle(1.06, k, d, k), 0, 46.6) + _wreath_foot(54.6, k, d)


def _wreath_foot(y, c, d):
    """A short sprig either side, under an eagle."""
    return "".join(ellipse(sx * x, y - x * x * .05, 1.7, .75, c, rotate=-sx * (20 + x * 4), stroke=d, sw=.3) for sx in (1, -1) for x in (2, 4, 6, 7.8))


def _navy_dsm():
    k, d, n = "#d0a22e", "#5a4008", "#1a4488"
    o = path("M-2.6 23 C-2.6 27 2.6 27 2.6 23", "none", stroke=d, sw=1) + star(0, 31.4, 5.6, "#f4ecd0", .42, stroke=k, sw=1.1)
    o += path("M0 28.6 L0 33.4 M-1.4 29.8 L1.4 29.8 M-2 31.8 C-1.6 34 1.6 34 2 31.8", "none", stroke="#8a4a20", sw=.6)
    o += circle(0, 47.4, 13, k, stroke=d, sw=.6) + "".join(ellipse(*(lambda p: (p[0], r1(p[1] + 47.4)))(polar(11.6, a)), 1.5, .7, "#f1da74", rotate=a + 50, stroke=d, sw=.25) for a in range(0, 360, 18))
    o += circle(0, 47.4, 9.9, n, stroke=d, sw=.4) + circle(0, 47.4, 7.2, "#dcb340", stroke=d, sw=.4)
    o += g(arc_text("UNITED STATES OF AMERICA", 7.9, 0, 1.6, WHITE, span=236, family=SANS, weight="800") + arc_text("NAVY", 7.9, 180, 1.6, WHITE, span=36, family=SANS, weight="800", inside=True), 0, 47.4)
    return o + g(spread_eagle(.62, "#efd06a", d), 0, 47.4)


def _homeland():
    k, d = "#d0a22e", "#4a3508"
    o = g(spread_eagle(.5, k, d), 0, 29) + g(laurel(12, "#1f7a3c", "#0c3a1a", 24, 3), 0, 47.2) + circle(0, 47.2, 9.4, "#d9ac34", stroke=d, sw=.5)
    o += "".join(line(0, 47.2, *(lambda p: (p[0], r1(p[1] + 47.2)))(polar(9.2, a)), "#8a6a18", .25) for a in range(0, 360, 12))
    o += path("M-5 43 L5 43 L5 47 L-5 47 Z", "#1d3f86", stroke=d, sw=.4) + path("M-5 47 L0 47 L0 53 C-3 52.6 -5 51 -5 48.6 Z", "#2f8a45", stroke=d, sw=.4) + path("M0 47 L5 47 L5 48.6 C5 51 3 52.6 0 53 Z", "#3c8fd0", stroke=d, sw=.4)
    o += path("M-4.6 50 L-2.4 47.6 L-.4 50.4 Z", "#e6d23a") + path("M.3 49 C1.8 48 3 50 4.8 49 M.3 51 C1.6 50 2.8 51.6 3.8 51", "none", stroke="#16396e", sw=.7)
    return o + "".join(circle(x, y, .4, WHITE) for y in (44.2, 45.7) for x in (-3.4, -1.7, 0, 1.7, 3.4))


def _legion():
    o = _tint(ins._m_legion(), "#d9b45a #2f8a45", "#8a6420 #14481f", "#c89a3c #2f8a45", "#2a3f7c #1f5aa8")
    for i in range(5):
        for off in (-22, 22):
            x, y = polar(16.4, -90 + i * 72 + off)
            o += circle(x, r1(47.6 + y), 1.15, "#e8c878", stroke="#4a3508", sw=.4)
    return o


def _pad(w=30, h=15):
    """The Medal of Honor's dark blue neck pad and ribbon ends, thirteen stars on it."""
    b, d = "#2f47a0", "#141f4a"
    side = f"{w * .28},1! {w * .36},-1.6 {w * .43},-.4! {w * .44},5 {w * .55},{h * .82}! {w * .46},{h * .96} {w * .28},{h - .6}!"
    o = blob(side, b, stroke=d, sw=.5) + g(blob(side, b, stroke=d, sw=.5), s=-1, sy=1)
    x = w * .3
    o += path(f"M{r1(-x + 2)} 0 H{r1(x - 2)} L{r1(x)} 2.4 V{h - 2.4} L{r1(x - 2)} {h} H{r1(-x + 2)} L{r1(-x)} {h - 2.4} V2.4 Z", b, stroke=d, sw=.6)
    for u, v in ((0, .16), (-.5, .3), (.5, .3), (-1, .46), (0, .46), (1, .46), (-.5, .6), (.5, .6), (-1, .74), (0, .74), (1, .74), (-.5, .9), (.5, .9)):
        o += star(r1(u * w * .2), r1(v * h), 1.05, WHITE)
    return o


def _moh(kind):
    k, d = "#dcc04a", "#5a4408"
    o = _pad()
    if kind == "navy":
        c = "#b8945a"
        o += rect(-.8, 15, 1.6, 6, c, stroke=d, sw=.4) + path("M-5 17 C-4 21.4 4 21.4 5 17", "none", stroke=d, sw=1.5) + path("M-5 17 C-4 21.4 4 21.4 5 17", "none", stroke=c, sw=.8)
        o += facet_star(0, 33.6, 15.6, c, "#3a2810", "#e4cc98", .5, 90) + "".join(circle(*(lambda p: (p[0], r1(p[1] + 33.6)))(polar(15.4, a)), 1.2, c, stroke="#3a2810", sw=.4) for a in range(90, 450, 72))
        o += circle(0, 33.6, 7.2, "#c9a46a", stroke="#3a2810", sw=.8) + circle(0, 33.6, 5.9, "#5a3a20")
        return o + blob("1,28.8! 2.6,29 2.8,31! 4,34 3.8,38! 0,38.6! .2,34 0,31!", "#f0dcb4") + blob("-3.4,32! -2,31.6 -1.6,34! -1,37 -1.6,38.4! -4,37.6 -4.4,35!", "#d8b880")
    if kind == "army":
        o += g(spread_eagle(.62, k, d), 0, 18.6) + rect(-7.4, 22.6, 14.8, 2.8, k, .4, stroke=d, sw=.5) + g(laurel(10, "#58a84a", "#1f5a24", 18, 2.8), 0, 35.4) + facet_star(0, 35.4, 13.4, k, d, "#f6e9a0", .48, 90)
        cy = 35.4
    else:
        o += rect(-6, 15, 12, 3.2, k, .3, stroke=d, sw=.5) + g(spread_eagle(.62, k, d), 0, 22.4) + g(laurel(10.4, "#58a84a", "#1f5a24", 18, 2.8), 0, 36) + facet_star(0, 36, 13.4, "#c9a24a", d, "#f0dc94", .5, 90)
        cy = 36
    o += "".join(circle(*(lambda p: (p[0], r1(p[1] + cy)))(polar(13.3, a)), 1, k, stroke=d, sw=.4) for a in range(90, 450, 72))
    return o + circle(0, cy, 5.8, "#e8c860", stroke=d, sw=.6) + blob(f"-2,{cy + 4.4}! -1.4,{cy + 2} -2.6,{cy + .6}! -2.4,{cy - 3} .6,{cy - 4} 3,{cy - 1.6}! 2.8,{cy + 1.4} 3.6,{cy + 4}! .8,{cy + 5} -2,{cy + 4.4}!", "#b08a34", stroke=d, sw=.35)


def _purple():
    o = _tint(ins._m_purple(), "#3a2a7c #7a3a96")
    o += "".join(ellipse(sx * 5.8, 31.6 + j * 1.8, 1.5, .8, "#3f8a45", rotate=sx * -50, stroke="#1c4a22", sw=.3) for sx in (1, -1) for j in (0, 1, 2))
    return o + path("M-3.6 29.4 H3.6 V33.6 C3.4 35.4 1.6 36.4 0 37 C-1.6 36.4 -3.4 35.4 -3.6 33.6 Z", WHITE, stroke="#6a5a2a", sw=.4) + rect(-3.4, 32.2, 6.8, .9, "#c8202c") + rect(-3, 34, 6, .9, "#c8202c") + "".join(star(x, 30.7, .8, "#c8202c") for x in (-2, 0, 2))


_BRONZE = ("#8e8a2a #b8862e", "#4a4410 #4a3208", "#d6d07a #dcb56a", "#b8b048 #cfa04c", "#eeeaa8 #f0d6a0")
_AIR = [("#0d6e9c", 3.2), ("#dc9a1c", 8), ("#0d6e9c", 19.6), ("#dc9a1c", 8), ("#0d6e9c", 3.2)]
AWARDS = {
    "af_cross": lambda: _hang(_mirror([("#d0202c", 2.6), (WHITE, 1.8)], [("#93cbec", 18)]), 25, 16, 8, 25) + _af_cross(),
    "air_medal": lambda: _hang(_AIR, 26, 14, 8, 26) + ins._m_air(),
    "bronze_star": lambda: _hang(_mirror([(WHITE, .8), ("#b8343f", 10.2), (WHITE, .7)], [("#2f62ac", 2.6)]), 27, 15, 4.4, 26.6) + _tint(ins._m_bronze(), *_BRONZE),
    "defense_dsm": lambda: _hang(_mirror([("#6b9dc2", 11.4), ("#dfa31c", 9)], [("#d8382c", 4.4)]), 27.6, 13, 6, 26) + ins._m_defense("#cfa52c", "#4a3a0c", "#f1da74", "#d8b23c", "#a87c1c").replace("#a4c4de", "#6b9dc2"),
    "defense_ssm": lambda: _hang(_mirror([("#dfa31c", 5), ("#6b9dc2", 8), ("#eef2f6", 6)], [("#d8202e", 4)]), 27.4, 13, 6, 26) + ins._m_defense("#9a9ea8", "#33363c", "#d3d6da", "#b4b8c0", "#7d828c").replace("#a4c4de", "#7fb0d4"),
    "dfc": lambda: ins._bar_ribbon(_mirror([("#0d57a0", 2.6), (WHITE, 4), ("#0d57a0", 8.4), (WHITE, 1.4)], [("#c8202c", 4)]), 25, 22, "#c0943a", "#4a3410")
    + _tint(ins._m_dfc(), "#b8ae32 #c49a30", "#5a5410 #4a3408", "#ece68c #ecd07c"),
    "af_dsm": lambda: ins._bar_ribbon(_mirror([("#d9b32c", 3), ("#262d80", 6), ("#d9b32c", 1.6)], [("#eef0f2", 12)]), 22, 21, "#b09a68", "#4a4020") + _tint(ins._m_af_dsm(), "#dcae54 #b8a068", "#8a6420 #5a4a24", "#f2d58c #d8c89a", "#a87c30 #7a6a3c", "#17203c #1f3c9c", "#5a6c9c #6f8cdc"),
    "navy_dsm": lambda: _hang(_mirror([("#0b3a78", 17.6)], [("#e4dc1c", 9)]), 27, 11.6, 7.6, 21.6) + _navy_dsm(),
    "dsc": lambda: _hang(_mirror([("#cc2430", 3), (WHITE, 2.8)], [("#0d57a0", 24)]), 24.6, 16, 9, 25) + _tint(ins._m_dsc(), "#a89a5c #b8923a", "#4a4220 #33260c", "#e0d6a4 #e6cc48"),
    "army_dsm": lambda: ins._bar_ribbon(_mirror([("#b0123c", 10), ("#142f66", 2)], [("#eceff4", 21)]), 26, 21.6, "#d8b02c", "#4a3a0c") + _army_dsm(),
    "homeland": lambda: _hang(_mirror([("#0d3a78", 5.6), ("#9fcdec", 5.4), (WHITE, 6.6), ("#cc2430", 3), (WHITE, 1.4)], [("#1f8a50", 2)]), 27, 11, 8.4, 21.4) + _homeland(),
    "legion_of_merit": lambda: _hang([(WHITE, 2), ("#94144f", 32), (WHITE, 2)], 23.6, 17, 5, 28) + _legion(),
    "moh_air": lambda: _moh("air"), "moh_army": lambda: _moh("army"), "moh_navy": lambda: _moh("navy"),
    "navy_cross": lambda: _hang(_mirror([("#0b58a4", 16.6)], [("#f4f6f8", 10)]), 27, 16, 8, 25.6) + _tint(ins._m_navy_cross(), "#cfae68 #bf8c34", "#7a5a24 #5a3a10", "#f2dfae #f4e0a4", "#dcc07e #d8b04c", "#b8934c #cfa63c"),
    "purple_heart": lambda: _hang([(WHITE, 3), ("#7a3a96", 37), (WHITE, 3)], 26.4, 14, 8, 25) + _purple(),
    "silver_star": lambda: _hang(_mirror([("#0b478e", 2.6), (WHITE, 2.2), ("#0b478e", 7.6), (WHITE, 5.8)], [("#d01f2a", 7.4)]), 27, 17, 7, 27) + _tint(ins._m_silver(), "#a8a040 #cf9c1e", "#4e4810 #4a3408", "#e8e29a #f4d870", "#c8c062 #e0b83c"),
    "soldiers": lambda: _hang([("#0b55a4", 11)] + [("#b01f2c", 1.7), ("#f4f0f0", 1.6)] * 6 + [("#b01f2c", 1.7)] + [("#0b55a4", 11)], 27, 14, 9, 27) + _tint(ins._m_soldiers(), "#b08c4a #b8a898", "#5e4218 #2f2a28", "#e0c88e #ddd2c8"),
}


# ------------------------------------------------------------------ badges and state awards, centred on 0, 0

def lone_star_dsm():
    """Texas's Lone Star Distinguished Service Medal: a red neck cloth, a TEXAS bar and a gold star."""
    r, d, y = "#d8242e", "#5c0c12", "#dcc83a"
    o = blob("-20,-43! -17,-45 -12,-44! 12,-44! 17,-45 20,-43! 21,-30 27,-15! 20,-12 12,-14! -12,-14! -20,-12 -27,-15! -21,-30", r, stroke=d, sw=.7)
    o += poly([(-12, -41), (12, -41), (17, -35), (17, -20), (12, -13), (-12, -13), (-17, -20), (-17, -35)], "#e0303a", stroke=d, sw=.6) + star(0, -27, 5.6, WHITE, stroke=d, sw=.4)
    o += rect(-18.6, -10, 37.2, 8.4, "#2c2f88", stroke="#14163f", sw=.6) + text(0, -3.4, "TEXAS", 7.4, "#f0e8b0", "700", OLDSERIF, fit=29, ls=1)
    o += circle(0, 1, 1.6, "none", stroke="#6a560a", sw=.8) + facet_star(0, 20, 18.4, "#b8a01e", "#5a4a0a", "#f0e060") + _wreath(20, 8, y, "#5a4a0a", 20, 2.6)
    return o + circle(0, 20, 6.4, "#2c2f88", stroke="#5a4a0a", sw=.5) + text(0, 21.8, "SERVICE", 4.4, "#f0e8b0", "800", OLDSERIF, fit=11.4)


def superior():
    """Texas's Superior Service Medal: a green neck cloth with three stars over a bronze star."""
    r, d, b = "#1f7a3e", "#0a2f16", "#a9745a"
    o = blob("-20,-42! -17,-44 -12,-43! 12,-43! 17,-44 20,-42! 21,-28 28,-11! 20,-7 12,-9! -12,-9! -20,-7 -28,-11! -21,-28", r, stroke=d, sw=.7) + pen("-19,-39 -17,-24 -24,-11", d, .5) + pen("19,-39 17,-24 24,-11", d, .5)
    o += poly([(-12, -40), (12, -40), (17, -34), (17, -14), (12, -8), (-12, -8), (-17, -14), (-17, -34)], "#17693a", stroke=d, sw=.5) + star(0, -30.6, 5, WHITE) + star(-9, -20, 5, WHITE) + star(9, -20, 5, WHITE)
    o += rect(-19, -7, 38, 7.4, b, stroke="#4a2a1c", sw=.6) + text(0, -1.4, "JOINT", 5, "#4a2a1c", "800", OLDSERIF, fit=13) + facet_star(0, 21, 19, "#8f5c44", "#4a2a1c", "#c99078")
    o += g(rect(-10, -2.6, 20, 5.2, b, stroke="#4a2a1c", sw=.5) + text(0, 1.3, "SUPERIOR", 3.8, "#33190e", "800", SANS, fit=17), -11, 9, 1, rotate=-34) + g(rect(-10, -2.6, 20, 5.2, b, stroke="#4a2a1c", sw=.5) + text(0, 1.3, "SERVICE", 3.8, "#33190e", "800", SANS, fit=17), 11, 9, 1, rotate=34)
    return o + path("M-23 22 C-14 18 14 18 23 22 L20 29 C12 26 -12 26 -20 29 Z", b, stroke="#4a2a1c", sw=.6) + text(0, 25, "TEXAS MILITARY FORCES", 3.6, "#33190e", "800", SANS, fit=36)


def dolphins(gold=False):
    """The submarine warfare badge: two dolphins flanking a boat's bow; 62 wide."""
    c, d, l_ = ("#d9ab35", "#6a4c0c", "#f4dc86") if gold else ("#a9acb1", "#4a4d53", "#dcdee1")
    fish = blob("-6,1! -10,-5 -17,-5.6 -22,-2.6! -27,-4.4 -31,-3! -28.4,-.4 -30.6,3! -26,3 -22.6,1.4! -17,5.6 -10,5.6 -5,4!", c, stroke=d, sw=.6) + pen("-22,-1 -16,-2.6 -10,-1.4", l_, .8) + pen("-20,2 -14,3 -8,2.4", d, .5) + path("M-15 -5.4 L-12 -9 L-10 -4.8 Z", c, stroke=d, sw=.5) + circle(-9, -1, .7, d) + pen("-31,2 -26,5.6 -18,7.4 -8,7", d, .7)
    return fish + g(fish, s=-1, sy=1) + path("M-7 3 L7 3 C5 7 2 9 0 9.4 C-2 9 -5 7 -7 3 Z", c, stroke=d, sw=.6) + path("M-3 3 L-2.6 -8 L-1 -8 L-1 -10 L1 -10 L1 -8 L2.6 -8 L3 3 Z", c, stroke=d, sw=.6) + line(-.9, -7, -.9, 2, l_, .8) + pen("-5,5 0,6.4 5,5", l_, .7)


def star_wreath(r=8, c=STEEL, d=STEEL_D):
    return circle(0, 0, r, "none", stroke=d, sw=r * .34) + circle(0, 0, r, "none", stroke=c, sw=r * .22) + "".join(ellipse(*polar(r, a), r * .2, r * .11, STEEL_L, rotate=a + 60, stroke=d, sw=.3) for a in range(0, 360, 30)) + star(0, 0, r * .86, c, stroke=d, sw=.5)


def aviator():
    """Master Army Aviator wings: feathered wings, a shield and a wreathed star; 66 wide."""
    s, d = STEEL, STEEL_D
    o = ""
    w = blob("5,-3! 10,-5 18,-6 26,-10 33,-13! 32,-8 27,-3 20,2 12,6 6,7!", s, stroke=d, sw=.5) + "".join(pen(p, d, .4) for p in ("7,-1 16,-2.6 30,-9.4", "7,1 16,0 27,-4.6", "7,3 14,2.4 22,-.6", "7,5 12,4.6 17,2.6")) + "".join(line(10 + i * 3, r1(5.6 - i * .9), 12.4 + i * 3, r1(-3.4 - i * 1.1), d, .3) for i in range(6))
    o += w + g(w, s=-1, sy=1)
    return o + path("M-6 -5 C-3 -4 3 -4 6 -5 L6 2 C6 6 2.6 7.6 0 9 C-2.6 7.6 -6 6 -6 2 Z", s, stroke=d, sw=.6) + "".join(line(x, 0, x, 6.4 - abs(x) * .5, d, .6) for x in (-4, -2, 0, 2, 4)) + line(-6, -1, 6, -1, d, .5) + g(star_wreath(5), 0, -9.6)


def jump_wings(kind="basic"):
    """The parachutist badge: a canopy on curling wings. "basic" is black line work; "senior" adds a star, "master" a wreathed star. 88 wide (basic scale)."""
    black = kind == "basic"
    c, d, sw = (WHITE, INK, 1.9) if black else (STEEL, STEEL_D, .9)
    o = ""
    w = blob("4,23 14,21 26,20 36,14 42,6 44,-4 41,-12 33,-17 24,-17 17,-13 15,-7! 19,-9 24,-8 26,-4 24,1 18,6 10,10!", c, stroke=d, sw=sw)
    f = "".join(pen(p, d, sw * .8) for p in ("26,-16 27,-11 26,-7", "34,-16 33,-9 27,-4", "41,-10 36,-5 27,-1", "44,-3 37,0 25,2", "42,6 34,5 22,5", "36,14 28,10 17,8", "27,20 20,14 13,11", "16,21 12,16 8,13"))
    o += w + f + g(w + f, s=-1, sy=1)
    can = "M-17 -11 C-15 -21 15 -21 17 -11 C15 -8.6 11.6 -8.6 10 -10 C8 -8 5 -8 3.4 -10 C2 -8 -2 -8 -3.4 -10 C-5 -8 -8 -8 -10 -10 C-11.6 -8.6 -15 -8.6 -17 -11 Z"
    o += path("M-17 -10 L0 30 L17 -10 Z", INK if black else c, stroke=d, sw=.8) + "".join(line(x, -9, 0, 27, WHITE if black else d, .7) for x in (-10, -3.4, 3.4, 10))
    o += path(can, c, stroke=d, sw=sw) + "".join(pen(p, d, sw * .8) for p in ("-10,-10.6 -8,-17", "-3.4,-10.6 -3,-18.6", "3.4,-10.6 3,-18.6", "10,-10.6 8,-17")) + (path("M-3 14 L3 14 L2 27 L0 31 L-2 27 Z", INK) if black else "")
    if kind == "senior":
        o += star(0, -28, 10, STEEL, stroke=d, sw=.8)
    if kind == "master":
        o += g(star_wreath(9.4), 0, -28.4)
    return o


def combat_medical():
    """The Combat Medical Badge: a stretcher, cross and caduceus on an oak wreath; 62 wide, 44 tall."""
    s, d = STEEL, STEEL_D
    o = ellipse(0, 1, 27, 18, "none", stroke=d, sw=6) + ellipse(0, 1, 27, 18, "none", stroke=s, sw=4.6)
    o += "".join(ellipse(r1(27 * math.cos(math.radians(a))), r1(1 + 18 * math.sin(math.radians(a))), 4, 1.9, STEEL_L if a % 24 else s, rotate=a + 60, stroke=d, sw=.4) for a in range(-66, 247, 12))
    o += rect(-24, -9, 48, 18, s, stroke=d, sw=.8) + rect(-31, -9.4, 62, 3, STEEL_L, 1, stroke=d, sw=.6) + rect(-31, 6.4, 62, 3, STEEL_L, 1, stroke=d, sw=.6)
    for q in (1, -1):
        o += g(blob("2,-1! 6,-8 12,-12 19,-13! 17,-8 11,-3 4,1!", s, stroke=d, sw=.6) + pen("5,-3 10,-8 16,-11", d, .5) + pen("5,-1 10,-5 15,-8", d, .4), 0, -2, q, 1)
    o += path("M-2.6 -16 L2.6 -16 L2.6 -11 L7 -11 L7 -6 L2.6 -6 L2.6 -1 L-2.6 -1 L-2.6 -6 L-7 -6 L-7 -11 L-2.6 -11 Z", STEEL_L, stroke=d, sw=.7) + line(0, -1, 0, 20, d, 2.4) + line(0, -1, 0, 20, STEEL_L, 1.2)
    return o + pen("-7,0 -4,4 5,6 4,10 -4,12 -2,16", d, 2.4) + pen("7,0 4,4 -5,6 -4,10 4,12 2,16", d, 2.4) + pen("-7,0 -4,4 5,6 4,10 -4,12 -2,16", STEEL_L, 1.3) + pen("7,0 4,4 -5,6 -4,10 4,12 2,16", STEEL_L, 1.3)


def tomb_guard():
    """The Guard, Tomb of the Unknown Soldier badge: the tomb on an upturned wreath; 56 wide, 54 tall."""
    s, d = "#a0a3a8", "#3f4248"
    o = ""
    for q in (1, -1):
        o += pen(f"{q * 6},25 {q * 20},20 {q * 26},4 {q * 22},-14 {q * 8},-26", d, 1.2)
        for i in range(11):
            a = 74 - i * 14.4
            x, y = 23.4 * math.cos(math.radians(a)), 24.6 * math.sin(math.radians(a))
            o += "".join(ellipse(r1(q * (x + dx)), r1(y + dy), 5.4, 2, c, rotate=r1(q * (a - 90 + t)), stroke=d, sw=.45) for dx, dy, t, c in ((1.6, 0, -22, s), (-1.6, 0, 22, "#c6c9cd")))
    o += rect(-17, 6, 34, 17, s, stroke=d, sw=.8) + rect(-13, -17, 26, 23, "#b9bcc1", stroke=d, sw=.8) + rect(-15, -20, 30, 3.6, s, stroke=d, sw=.7) + rect(-15, 3.6, 30, 3, s, stroke=d, sw=.7)
    for x in (-7, 0, 7):
        o += blob(f"{x - 1.4},-12 {x},-14.4 {x + 1.4},-12 {x + 1},-10! {x + 2.4},-7 {x + 2},3! {x - 2},3! {x - 2.4},-7 {x - 1},-10!", "#d8dade", stroke=d, sw=.55)
    return o + text(0, 13.6, "HONOR", 6.6, d, "900", SANS, fit=26) + text(0, 21, "GUARD", 6.6, d, "900", SANS, fit=26)


def presidential():
    """The Presidential Service Badge: a gold eagle on navy in a gold sunburst, radius 26."""
    y, d = "#d9b13c", "#5a430c"
    o = star(0, 0, 26, y, .88, points=27, stroke=d, sw=.6) + circle(0, 0, 21.6, "#1a2553", stroke=d, sw=.7) + "".join(star(*polar(19, a), 1, WHITE) for a in range(0, 360, 14))
    return o + circle(0, 0, 16.6, "none", stroke=y, sw=.6) + g(spread_eagle(1.5, y, d, "#f0dc90"), 0, -1) + pen("-11,7 -6,11 -2,9", "#6aa04a", 1.6) + "".join(line(4 + i * 1.6, 9, 9 + i * 1.6, 5.6, y, .7) for i in range(3))


def borinqueneer():
    """A bronze congressional medal: a helmeted soldier before a patrol; radius 27."""
    c, d, l_ = "#c08a4a", "#5a3512", "#e8bf86"
    o = circle(0, 0, 27, c, stroke=d, sw=1) + circle(-4, -5, 20, l_, .5) + circle(0, 0, 25, "none", stroke=d, sw=.5) + arc_text("65TH INFANTRY REGIMENT", 21.8, 6, 3.6, d, span=176, family=SANS, weight="800") + arc_text("BORINQUENEERS", 17.4, -34, 2.9, d, span=84, family=SANS, weight="800")
    o += pen("-23,14 -12,9 0,13 6,22", d, .7)
    for x, y, s in ((-13, 0, 1), (-17.6, 3, .7), (-7.4, 3, .7)):
        o += g(blob("-1.4,-7 0,-8.4 1.4,-7 1.2,-5.4! 3,-4 3,1 2,2.6! 2.6,6 2.4,9.4! .8,9.4 0,4 -1,9.4! -2.6,9.4 -2.4,3 -3,1 -3,-4 -1.2,-5.4!", "#a36c30", stroke=d, sw=.6) + line(-4, 1, 4, -2.4, d, .8), x, y, s)
    o += blob("-4,25! -1,17 5,14! 5,10 3,6 3,0 5,-6 9,-8 15,-7 18,-3 18.6,3! 17.4,9 15,13! 17,15 21,17!  15,22 6,26!", l_, stroke=d, sw=.8)
    o += blob("1.6,-3! 1.6,-11 7,-15.6 14,-15 19.4,-10 20.4,-2! 15,-6 8,-6.4", "#a97338", stroke=d, sw=.8) + pen("3,-1 5,6 9,12 14,12 17,7 18.6,0", d, .7)
    return o + pen("6.6,-1 9.4,-1.8", d, .9) + pen("13.4,-1.6 16.4,-.8", d, .9) + circle(8.4, .6, .7, d) + circle(14.8, .8, .7, d) + pen("11.6,0 11,4.4 13,4.8", d, .6) + pen("9,8 12,8.6 14.6,7.6", d, .8) + pen("-1,20 6,18 12,22", d, .6)


def af_wings(c="#2a3f8c", edge="#c9ced6", ink="#1a1f3c"):
    """A winged star in the Air Force's blue and silver; 64 wide, 60 tall."""
    o = ""
    for s in (1, -1):
        w = "M3 2 L27 -30 L32 -18 L31 -12 L13 8 L5 6 Z"
        o += g(path(w, edge, stroke=ink, sw=.8, join="round") + path("M5.4 1.6 L26.6 -26 L28 -22.6 L8 3.4 Z M9.6 4 L28.8 -20.4 L30 -17 L11.4 5.4 Z", c) +
               path("M4 9 L12 10.6 L18 13 L7 21 L5 16 Z", edge, stroke=ink, sw=.7, join="round") + path("M6 11 L14.6 13 L8 18 Z", c), s=s, sy=1)
    o += path("M0 15 L10.6 24 L0 32 L-10.6 24 Z", edge, stroke=ink, sw=.7, join="round") + path("M-1 18.6 L-8 24 L-1 29.4 Z M1 18.6 L8 24 L1 29.4 Z", c)
    return o + star(0, 14.6, 9, "#dfe3e8", .42, stroke=ink, sw=.6) + circle(0, 14.6, 3.4, c, stroke="#dfe3e8", sw=.7)


def army_star(fill=INK):
    """A white star in a gold outline on black, over a U.S.ARMY plate; 54 wide, 68 tall."""
    y = "#d9ae32"
    o = rect(-27, -34, 54, 49, fill, 4) + rect(-25.4, -32.4, 50.8, 45.8, "none", 3, stroke=y, sw=1.1) + star(0, -7, 20.4, y, .42) + star(0, -7, 17.4, fill, .42) + star(0, -7, 14.6, WHITE, .4)
    return o + rect(-27, 17, 54, 17, fill, 3.4) + rect(-25.4, 18.6, 50.8, 13.8, "none", 2.4, stroke=y, sw=1.1) + text(0, 30, "U.S.ARMY", 12, WHITE, "900", SANS, fit=43)


def space_delta(word=True):
    """A black and silver delta with a star, over USSF; 44 wide, 72 tall with the word."""
    o = path("M0 -36 L19 20 L0 6.6 L-19 20 Z", "#5d6168", stroke=INK, sw=.4) + path("M0 -30 L12.4 9.6 L0 2.6 L-12.4 9.6 Z", "#c9ccd1") + path("M0 -26 L5.6 -7 L4.6 1.4 L0 -1.4 L-4.6 1.4 L-5.6 -7 Z", INK)
    o += path("M0 -34 L17 17.4 L13.6 15 L0 -25.6 L-13.6 15 L-17 17.4 Z", INK) + star(0, -.6, 3.4, WHITE, .3, points=4)
    if word:
        u = "M-22 24 L-22 31.4 C-22 34.4 -20.6 35.6 -18 35.6 L-14.4 35.6 C-12 35.6 -10.8 34.4 -10.8 31.4 L-10.8 24"
        o += path(u, "none", stroke=INK, sw=2.4)
        for x in (-8, 3.4):
            o += path(f"M{x + 10} 24.8 L{x + 2.6} 24.8 C{x - .8} 24.8 {x - .8} 30 {x + 2.6} 30 L{x + 7} 30 C{x + 10.4} 30 {x + 10.4} 35.4 {x + 7} 35.4 L{x - .4} 35.4", "none", stroke=INK, sw=2.4)
        o += path("M16.4 36.6 L16.4 24.8 L25 24.8 M16.4 30.2 L24 30.2", "none", stroke=INK, sw=2.4)
    return o


def coast_ring(c="#2a86b8"):
    """The Coast Guard's crossed anchors in one blue; 66 wide."""
    return hon.crossed_anchors(c, (c, "#d8482e"), WHITE)


def cg_auxiliary():
    b = "#26307c"
    a = ""
    for s in (1, -1):
        a += g(path("M-3 -40 L3 -40 L3 30 C10 29 14 25 15.6 19 L12.4 20.6 L18 12.6 L21 22 L18.4 21 C16 34 8 39 0 43 C-8 39 -16 34 -18.4 21 L-21 22 L-18 12.6 L-12.4 20.6 L-15.6 19 C-14 25 -10 29 -3 30 Z", b) + rect(-11, -33, 22, 5, b) + circle(0, -42, 4, "none", stroke=b, sw=2.6), 0, 0, .88, rotate=42 * s)
    a += circle(0, 0, 22.4, WHITE, stroke=b, sw=1.6) + circle(0, 0, 12.6, WHITE, stroke=b, sw=1.2) + arc_text("U.S. COAST GUARD", 14.8, 0, 6, b, span=180, family=SANS, weight="900") + arc_text("AUXILIARY", 14.7, 180, 6, b, span=104, family=SANS, weight="900", inside=True)
    return a + path("M-7.4 -7 C-4 -5.6 4 -5.6 7.4 -7 L7.8 2 C7 6.6 3 8.4 0 9.6 C-3 8.4 -7 6.6 -7.8 2 Z", WHITE, stroke=b, sw=.8) + path("M-7.4 -7 C-4 -5.6 4 -5.6 7.4 -7 L7.6 -1.4 L-7.6 -1.4 Z", b) + "".join(rect(x, -1.2, 1.5, 7.4 - abs(x + .7) * .4, "#d02a34") for x in (-6.2, -3.4, -.7, 2, 4.8))


def mc_league():
    """The Marine Corps League's black and red ring, radius 28."""
    o = circle(0, 0, 28, INK) + circle(0, 0, 26.4, WHITE) + circle(0, 0, 18.4, "#d0242c", stroke=INK, sw=.7)
    o += arc_text("MARINE CORPS LEAGUE", 20.2, 0, 5.6, INK, span=156, family=SANS, weight="900") + arc_text("SEMPER FIDELIS", 20.2, 180, 5, INK, span=92, family=SANS, weight="900", inside=True)
    return o + star(-22.4, 1.4, 1.6, INK) + star(22.4, 1.4, 1.6, INK) + ins.egA(0, 0, .3)


def merchant_marine():
    """A copper eagle standing on a rope ring round an anchor and stripes; 58 wide, 68 tall."""
    b, y = "#26305c", "#e2bd3c"
    o = g(circle(0, 0, 100, y, stroke="#5a430c", sw=3) + ins.rope(93, y, "#5a430c", 13, 44) + circle(0, 0, 86, WHITE, stroke="#5a430c", sw=2) + arc_text("UNITED      STATES", 66, 0, 15, INK, span=172, family=SANS, weight="800") + arc_text("MERCHANT MARINE", 66, 180, 15, INK, span=132, family=SANS, weight="800", inside=True) + circle(0, 0, 56, b), 0, 10, .27)
    o += g(rect(-9.6, -10, 19.2, 20, WHITE) + "".join(rect(x, -8, 2.7, 18, "#cc2a34") for x in (-8, -2.7 + 1.35, 5.3)) + path("M0 -14 L0 10 M-6 -8 L6 -8 M-9 3 C-6 13 6 13 9 3", "none", stroke="#6a4c0c", sw=3.4) + path("M0 -14 L0 10 M-6 -8 L6 -8 M-9 3 C-6 13 6 13 9 3", "none", stroke=y, sw=2) + circle(0, -14.6, 2, "none", stroke=y, sw=1.4), 0, 11)
    c, d = "#b8694a", "#5a2a18"
    w = "3,-17! 7,-26 15,-30 24,-28! 28,-20 27,-8! 24,-14 22,-8! 20,-15 17,-9! 15,-15 11,-11! 9,-13 4,-9!"
    f = path(sm(w), c, stroke=d, sw=.7) + "".join(pen(p, d, .4) for p in ("9,-22 16,-24 22,-12", "8,-18 14,-19 17,-11", "14,-26 22,-22 25,-12"))
    return o + f + g(f, s=-1, sy=1) + blob("-4,-20 0,-23 4,-20 4,-10 2,-3 0,0 -2,-3 -4,-10", c, stroke=d, sw=.7) + path("M-3 -3 L3 -3 L5 3 L0 1 L-5 3 Z", c, stroke=d, sw=.6) + blob("-2.4,-22! -2.6,-28 0,-31 3,-29.6! 6,-27.4 3.2,-26.4! 2.6,-24 2.6,-22!", WHITE, stroke=d, sw=.6) + path("M2.6 -29.4 L6.2 -27.2 L3 -26.4 Z", y)


def cap_wing(c="#26305f"):
    """The Civil Air Patrol's split wings; 66 wide, 50 tall."""
    o = ""
    for s in (1, -1):
        o += g(path("M3 -1 L18 -24 L28 -29 L6 20 L0 30 L0 5 Z", c) + path("M20 -14 L33 -14 L31.6 -10 L18.2 -10 Z M17.4 -8.4 L31 -8.4 L29.6 -4.4 L15.6 -4.4 Z M14.8 -2.8 L28.6 -2.8 L27 1.2 L13 1.2 Z", c), s=s, sy=1)
    return o


def special_forces():
    """The Special Forces arrowhead under its SPECIAL FORCES and AIRBORNE tabs; 58 wide, 86 tall."""
    b, y = "#17608c", "#efc22c"
    o = path("M-29 -36 C-12 -47 12 -47 29 -36 L27.4 -22 C12 -32 -12 -32 -27.4 -22 Z", b, stroke="#0c3048", sw=.7) + arc_text("SPECIAL FORCES", 63, 0, 9, y, span=48, family=SANS, weight="900", cy=28)
    o += path("M-22 -23 C-10 -30.4 10 -30.4 22 -23 L20.4 -10 C10 -17 -10 -17 -20.4 -10 Z", INK) + arc_text("AIRBORNE", 58, 0, 8.6, y, span=34, family=SANS, weight="900", cy=38)
    o += path("M0 -14 C6 -8 19 8 19 26 C19 31 17 34 13.4 36 C13.6 39 15 41 16 44 L-16 44 C-15 41 -13.6 39 -13.4 36 C-17 34 -19 31 -19 26 C-19 8 -6 -8 0 -14 Z", b, stroke="#0c3048", sw=.9)
    o += path("M0 -11 L2.6 -4 L2.2 30 L6 30 L6 33 L1.8 33 L1.8 40 L-1.8 40 L-1.8 33 L-6 33 L-6 30 L-2.2 30 L-2.6 -4 Z", y, stroke="#6a4c0c", sw=.4)
    return o + "".join(g(path("M-11 5 L-2 -1 L-4 5 L3 3 L11 -7 L5 -4 L6 -9 Z".replace("-11 5", "-12 8"), y, stroke="#6a4c0c", sw=.4), 0, yy) for yy in (3, 12, 21))


BADGES = dict(lone_star_dsm=lone_star_dsm, superior=superior, dolphins_silver=dolphins, dolphins_gold=lambda: dolphins(True), aviator=aviator, jump=jump_wings,
              jump_senior=lambda: jump_wings("senior"), jump_master=lambda: jump_wings("master"), combat_medical=combat_medical, tomb_guard=tomb_guard, presidential=presidential,
              borinqueneer=borinqueneer, af_wings=af_wings, army_star=army_star, space=space_delta, coast=coast_ring, cg_aux=cg_auxiliary, mc_league=mc_league,
              merchant=merchant_marine, cap=cap_wing, special_forces=special_forces, car_cg=lambda: bar("car_cg"), car_navy=lambda: bar("car_navy"),
              tx_humanitarian=lambda: bar("tx_humanitarian"))
