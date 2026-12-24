"""Flowers, fruit, leaves and pond life in colour, for any state's nature plates.

Each is centred on 0, 0 (or on its stem) at the size in its docstring; place it
with g(flora.violet(), x, y, scale)."""

import math
import random

from al_college import sm
from kit import circle, g, path
from clubs import blob, oval, pen, pol, spin

INK = "#1d1a1b"
WHITE = "#ffffff"


def violet(c="#8f7bc4", dk="#4c3f86", lt="#b9a9de", eye="#f3d24a"):
    """A five-petalled violet, 28 wide."""
    p = path("M0 0C-5 -3 -8 -9 -5.4 -13C-3 -15.4 3 -15.4 5.4 -13C8 -9 5 -3 0 0Z", c, stroke=dk, sw=.5) + path("M-3 -13C-1 -10 -1 -6 0 -3C1 -7 2 -10 4 -12", "none", stroke=lt, sw=.9)
    out = "".join(g(p, rotate=a) for a in (-38, 38, 180, 108, -108))
    return out + "".join(g(path("M0 0L-1 -5M0 0L1 -5M0 0V-6", "none", stroke=dk, sw=.5), rotate=a) for a in (180, 108, -108)) + circle(0, 0, 2.4, eye) + path("M-1.6 1.8L0 -2L1.6 1.8Z", WHITE)


def bloom(n, petal, r, w, c, edge=None, eye="#f3c93a", er=.24, back=None, sw=.5):
    """A plain open flower of n petals: r long, w wide."""
    d = f"M0 0C{-w} {-r * .35:.1f} {-w * .8:.1f} {-r} 0 {-r}C{w * .8:.1f} {-r} {w} {-r * .35:.1f} 0 0Z" if petal == "round" else f"M0 0C{-w} {-r * .4:.1f} {-w * .5:.1f} {-r * .8:.1f} 0 {-r}C{w * .5:.1f} {-r * .8:.1f} {w} {-r * .4:.1f} 0 0Z"
    out = spin(path(d, back, stroke=edge, sw=sw if edge else None), n, 180 / n) if back else ""
    return out + spin(path(d, c, stroke=edge, sw=sw if edge else None), n) + circle(0, 0, r * er, eye)


def dogwood(c=WHITE, edge="#8aa884", tip="#c98a5a", eye="#4f8a4a"):
    """A dogwood flower: four notched bracts round a green button, 30 wide."""
    p = path("M0 -1C-7 -4 -9 -11 -6 -14.4C-4 -15.4 -2 -14.6 0 -12.6C2 -14.6 4 -15.4 6 -14.4C9 -11 7 -4 0 -1Z", c, stroke=edge, sw=.7) + path("M-1.8 -13.8C-.6 -11.4 .6 -11.4 1.8 -13.8L0 -12.4Z", tip) + path("M0 -3V-10M-1 -4C-3 -7 -4 -9 -4 -11M1 -4C3 -7 4 -9 4 -11", "none", stroke=edge, sw=.4)
    return spin(p, 4) + circle(0, 0, 2.8, eye) + "".join(circle(*pol(1.5, a), .6, "#c8d88a") for a in range(0, 360, 72))


def rose(c="#f4b27a", lt="#fbd9a4", dk="#7a3a2a", mid="#e08a5c"):
    """A full garden rose from the side, 62 wide and 56 tall."""
    out = blob("-22,-14! -31,-6 -30,6! -24,10 -18,10! -20,20 -14,28 2,28! 10,24 14,16! 22,18 30,12 30,2! 29,-8 22,-14!", mid, stroke=dk, sw=1)
    out += blob("-20,-16! -30,-10 -31,2 -26,8! -14,6 -6,-2!", c, stroke=dk, sw=.9) + blob("20,-14! 30,-10 31,4 24,12! 12,10 6,0!", c, stroke=dk, sw=.9)
    out += blob("-24,4! -22,18 -12,28 4,26! 16,20 22,10 20,2! 6,10 -10,10!", lt, stroke=dk, sw=.9) + pen("-19,8 -14,18 -4,22", mid, 1.1)
    out += blob("-22,-12! -20,-24 -6,-28 6,-27! 18,-26 24,-14 20,-2! 12,8 -8,10 -18,2!", c, stroke=dk, sw=.9)
    out += blob("-16,-10! -14,-20 -2,-24 8,-20! 16,-14 16,-4 8,2! -4,6 -14,0!", lt, stroke=dk, sw=.8) + blob("-9,-9! -8,-17 2,-19 8,-13! 11,-6 4,0 -3,-1! -8,-3!", mid, stroke=dk, sw=.8)
    return out + pen("-4,-9 -1,-14 4,-12 4,-7 0,-5 -2,-8 1,-10", dk, .9) + pen("-20,-4 -12,4 0,7 12,4 19,-4", dk, .8) + pen("-14,-14 -8,-21 2,-24", dk, .6) + pen("22,-8 25,0 22,6", mid, .9) + pen("-26,-4 -27,2", mid, .9)


def leaf(l, w, c="#3f8a4a", dk="#1f4a28", lt=None, teeth=0, veins=4):
    """A leaf growing up from 0, 0: l long, w wide, plain or toothed, veined."""
    side = [(0, 0)]
    n = max(teeth, 4)
    pts = []
    for i in range(n + 1):
        t = i / n
        x = w / 2 * math.sin(math.pi * min(1, t * .92 + .04)) ** .8
        pts.append((x, -l * t))
        if teeth and i < n:
            pts.append((x * .9 + .2, -l * (t + .55 / n)))
    pts[-1] = (0, -l)
    if teeth:
        d = "M0 0L" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + "L" + "L".join(f"{-x:.1f} {y:.1f}" for x, y in reversed(pts)) + "Z"
    else:
        d = f"M0 0C{w * .62:.1f} {-l * .25:.1f} {w * .5:.1f} {-l * .7:.1f} 0 {-l}C{-w * .5:.1f} {-l * .7:.1f} {-w * .62:.1f} {-l * .25:.1f} 0 0Z"
    out = path(d, c, stroke=dk, sw=.6, join="round")
    v = f"M0 0V{-l * .95:.1f}"
    for i in range(1, veins + 1):
        y = -l * i / (veins + 1.4)
        x = w * .36 * math.sin(math.pi * i / (veins + 1.4))
        v += f"M0 {y:.1f}L{x:.1f} {y - l * .13:.1f}M0 {y:.1f}L{-x:.1f} {y - l * .13:.1f}"
    return out + path(v, "none", stroke=lt or dk, sw=.6)


def tomato(c="#d8203c", dk=INK, shine="#f7a8a4", leaf_="#c8d22c"):
    """A round tomato, 40 wide and 38 tall."""
    out = blob("0,-13! 8,-17 18,-12 20,0 16,13 6,19 -6,19 -16,13 -20,0 -18,-12 -8,-17!", c, stroke=dk, sw=1.3) + oval(6, 7, shine, 3, 1, opacity=.7)
    out += pen("-13,-10 -17,-2 -15,8", dk, .8) + pen("-9,-8 -12,2 -10,12", dk, .7) + pen("14,8 10,14 4,16", dk, .8)
    return out + path("M0 -13L-9 -18L-5.4 -13L-13 -9L-5 -9.6L-3 -3L1 -9L9 -5L6 -11L14 -14L5.4 -14.6L3 -21L-1 -20Z", leaf_, stroke=dk, sw=.9, join="round")


def corn(kernel="#f3dc6a", dk="#3a3414", husk="#c3cf2a"):
    """An ear of corn with its husks peeled back, standing 100 tall and 44 wide, its foot at 0, 0."""
    out = blob("-8,-6! -14,-30 -12,-66 0,-98! 12,-66 14,-30 8,-6!", kernel, stroke=dk, sw=1.2)
    for r in range(13):
        y = -20 - r * 5.8
        w = 11.5 * math.sin(math.pi * min(.98, .42 + r * .042))
        for i in range(-2, 3):
            out += oval(1.9, 2.3, "#f8ea9a", round(i * w / 2.7, 1), round(y + abs(i) * .8, 1), stroke="#a8862a", sw=.5)
    out += blob("-4,0! -20,-14 -24,-40 -18,-66! -14,-50 -8,-30 2,-4!", husk, stroke=dk, sw=1.2) + blob("4,0! 22,-16 26,-44 20,-78! 24,-84 12,-60 8,-34 -2,-4!", husk, stroke=dk, sw=1.2)
    return out + blob("-7,0! -10,-14 -4,-24 2,-30! 8,-20 8,-8 7,2!", husk, stroke=dk, sw=1.1) + pen("-17,-52 -15,-30 -6,-8", dk, .6) + pen("18,-62 16,-36 6,-8", dk, .6) + pen("-21,-40 -18,-22 -8,-6", dk, .6) + pen("22,-50 20,-28 9,-8", dk, .6) + pen("0,-24 -1,-12 0,-2", dk, .6)


def peach(c="#f3a57e", lt="#f7cf6a", dk=INK, leaf_="#c3cf2a"):
    """A peach, 44 wide and 40 tall, with one leaf."""
    return (blob("0,-15! 10,-21 21,-14 22,0 16,15 4,20 -6,20 -18,14 -22,0 -20,-14 -9,-20!", c, stroke=dk, sw=1.2) + blob("-20,-6! -18,8 -10,16 -4,18! -10,6 -12,-6 -10,-17! -17,-14!", lt, opacity=.75)
            + pen("0,-15 7,-4 5,12", dk, 1) + pen("0,-15 2,-22 -1,-26", dk, 1.6) + g(leaf(26, 11, leaf_, dk), 1, -18, rotate=112))


def pinecone(c="#a98a5e", dk="#6f5636", lt="#cdb488", seed=4):
    """An open pine cone on its side, 54 wide and 50 tall."""
    rnd = random.Random(seed)
    out = oval(22, 19, dk)
    for r, n, a0 in ((22, 17, 0), (16, 14, 11), (9.6, 10, 4), (3.6, 5, 20)):
        for i in range(n):
            a = a0 + i * 360 / n
            x, y = pol(r, a)
            tone = c if rnd.random() < .6 else lt
            out += g(path("M-3.4 2L-4.6 -5C-3 -8.4 3 -8.4 4.6 -5L3.4 2Z", tone, stroke=dk, sw=.6) + path("M-4 -5.4C-2 -7.8 2 -7.8 4 -5.4L2.4 -3.6H-2.4Z", lt), round(x * 1.12, 1), round(y * .96, 1), rotate=round(a))
    return out


def berry(r=5, c="#1f62b4", dk="#0f3a78", lt="#9cc4ec", crown=True):
    """A blueberry (crown=False for a cranberry-like fruit)."""
    out = circle(0, 0, r, c) + path(f"M{r * .5:.1f} {-r * .6:.1f}A{r * .8:.1f} {r * .8:.1f} 0 0 1 {r * .5:.1f} {r * .6:.1f}", "none", stroke=dk, sw=r * .16)
    if crown:
        out += "".join(circle(*pol(r * .95, a), r * .2, dk) for a in (140, 165, 190, 215))
    return out + oval(r * .26, r * .4, lt, -r * .4, -r * .3)


def needles(n, l, c, spread=70, seed=1, sw=1, lean=0, c2=None):
    """A fan of pine needles growing up from 0, 0."""
    rnd = random.Random(seed)
    out = ""
    for i in range(n):
        a = lean - spread / 2 + spread * i / max(1, n - 1) + rnd.uniform(-3, 3)
        ll = l * rnd.uniform(.75, 1.05)
        x, y = pol(ll, a)
        mx, my = pol(ll * .55, a - 5)
        out += path(f"M0 0Q{mx} {my} {x} {y}", "none", stroke=c2 if c2 and i % 3 == 1 else c, sw=sw, cap="round")
    return out


def tree(w, h, leafs, trunk="#3a2a22", seed=3, n=130, blob_=5.5, gaps=.1, shape="round"):
    """A leafy tree in dabs of colour: w wide, h tall, its foot at 0, 0."""
    rnd = random.Random(seed)
    th = h * .24
    out = path(f"M{-w * .035:.1f} 0C{-w * .02:.1f} {-th * .8:.1f} {-w * .03:.1f} {-th:.1f} {-w * .14:.1f} {-h * .5:.1f}L{-w * .1:.1f} {-h * .5:.1f}L0 {-th * 1.3:.1f}L{w * .12:.1f} {-h * .52:.1f}L{w * .15:.1f} {-h * .5:.1f}C{w * .04:.1f} {-th * 1.1:.1f} {w * .03:.1f} {-th * .7:.1f} {w * .045:.1f} 0Z", trunk)
    out += path(f"M0 {-th:.1f}L{w * .02:.1f} {-h * .8:.1f}", "none", stroke=trunk, sw=w * .025)
    cy, ry = -h * .61, h * .39
    for i in range(n):
        a, q = rnd.uniform(0, 2 * math.pi), math.sqrt(rnd.uniform(0, 1))
        x, y = math.cos(a) * q * w * .47, math.sin(a) * q
        if shape == "oval" and y > 0:
            x *= 1.06
        r = blob_ * rnd.uniform(.6, 1.25)
        c = leafs[int(rnd.random() ** 1.5 * len(leafs))]
        pts = " ".join(f"{x + math.cos(t * 1.05) * r * rnd.uniform(.6, 1.2):.1f},{cy + y * ry + math.sin(t * 1.05) * r * rnd.uniform(.5, 1):.1f}!" for t in range(6))
        out += path(sm(pts), c)
    return out


# ------------------------------------------------------------------ waterside

def egret(edge="#1f7ac0", bill="#d8b01e", shade="#a8d4ee"):
    """A standing white egret facing right, 70 wide and 72 tall from its top left."""
    out = blob("33,4! 38,1 45,1 50,4! 49,7 44,9 38,10! 34,14 37,22 43,28 46,34! 48,44 42,52 34,58! 30,64 26,70 24,72! 12,72 4,70 0,64! 2,52 8,42 16,36! 22,30 30,30 33,28! 30,22 27,16 28,10! 29,6!", WHITE, stroke=edge, sw=1)
    out += blob("15,38! 8,46 3,56 2,64! 10,62 20,56 26,46! 30,38 24,34!", WHITE, stroke=edge, sw=.8) + "".join(pen(p, edge, .7) for p in ("22,42 14,50 6,62", "25,44 18,54 11,62", "17,40 10,48 4,60", "27,46 23,54 17,60")) + blob("36,34! 40,44 34,54 26,62! 30,50 33,42!", shade)
    out += path("M48 3.2L68 5.4L49 7.6Z", bill, stroke="#4a3a10", sw=.7) + circle(46, 4.6, .9, INK) + path("M42 4.4L49 5.4", "none", stroke="#6a9a3a", sw=.8)
    return out


def pond_turtle(shell="#8a5a22", dk="#3a2a14", skin="#8f8f94"):
    """A turtle climbing up to the right, head raised, 46 wide and 34 tall, centred."""
    out = blob("8,-6! 12,-14 13,-18 17,-19! 21,-18 21,-14 18,-12! 18,-6 16,0!", skin, stroke=dk, sw=.7) + blob("12,2! 20,1 24,5 22,8! 16,8 10,6!", skin, stroke=dk, sw=.7) + blob("-10,10! -14,16 -20,16 -22,14! -18,11 -16,7!", skin, stroke=dk, sw=.7) + blob("0,11! 0,16 5,17 6,14! 5,10!", skin, stroke=dk, sw=.7)
    out += blob("-18,9! -20,0 -10,-10 2,-11! 12,-11 16,-4 12,3! 4,12 -10,14!", shell, stroke=dk, sw=1)
    out += pen("-13,6 -7,-2 3,-6 11,-5", dk, .8) + pen("-7,-2 -10,-8", dk, .7) + pen("-2,-4 -4,-11", dk, .7) + pen("4,-6 4,-11", dk, .7) + pen("-8,-1 -5,6 -8,12", dk, .7) + pen("-1,-4 2,4 0,11", dk, .7) + pen("6,-6 9,0 7,7", dk, .7) + pen("-14,8 -4,8 8,4 13,0", dk, .6)
    return out + circle(18, -16, .9, INK) + pen("20,-14.6 17,-14", dk, .5)


def reed(h, plume="#c08a6a", stem="#c8a86a", lean=8, dk="#8a5a44"):
    """A plumed reed growing from 0, 0."""
    return pen(f"0,0 {lean * .2},{-h * .5} {lean},{-h * .82}", stem, 1.2) + blob(f"{lean - 2.4},{-h * .76}! {lean - 3},{-h * .88} {lean + 6},{-h}! {lean + 7},{-h * .88} {lean + 1.4},{-h * .75}!", plume, stroke=dk, sw=.5) + pen(f"{lean - .4},{-h * .78} {lean + 2},{-h * .88} {lean + 5},{-h * .97}", dk, .5)
