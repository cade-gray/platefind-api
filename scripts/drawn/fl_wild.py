"""Florida's environmental, wildlife, farm and horse plates, part one, drawn
against the FLHSMV brochure (see scripts/drawn/README.md). Every one is a full
scene, so each function paints its own background and calls `frame` for the
lettering. Outlines are the smooth point lists of ar_wildlife; the shared
water, light and leaf helpers here also serve fl_wild2 and fl_wild3."""

import math
import random

from ar_wildlife import flat, inside, sh, sp, st, taper
from fl_base import decal, fl, name, number, slots, tag
from kit import OLDSERIF, SANS, SCRIPT, circle, ellipse, g, line, path, poly, rect
from lettering import lab, width

INK = "#141414"
WHITE = "#ffffff"
GREY = "#7f8684"
GILL = "'Gill Sans',Optima,'Trebuchet MS',sans-serif"
FULL = "M0 0H300V150H0Z"


# ---------------------------------------------------------------- helpers

def clip(k, d, *body):
    k._n += 1
    i = k.id(f"c{k._n}")
    k.defs.append(f'<clipPath id="{i}"><path d="{d}"/></clipPath>')
    return f'<g clip-path="url(#{i})">{"".join(body)}</g>'


def full(fill, y=0, h=150, **kw):
    return rect(0, y, 300, h, fill, **kw)


def frame(k, foot=None, ink=INK, head=None, num=None, line_=None, split=False, slot=WHITE, box="#26282a", boxink="#c9ccca", hd=None, ft=None,
          n=None, tops=(56, 240), bottoms=(54, 238), **boxkw):
    """The lettering of a scene plate: hd, ft and n override the header, the
    bottom line and the number's own settings."""
    slots(k, slot, edge="#8d9390" if slot == WHITE else "#6b716f", tops=tops, bottoms=bottoms)
    decal(k, box, boxink, **boxkw)
    if hd is not False:
        name(k, head or ink, **(hd or {}))
    number(k, num or ink, split=split, **(n or {}))
    if foot:
        tag(k, foot, line_ or ink, **(ft or {}))


def dots(area, n, r, c, seed=1, o=None, dense=None):
    """Sand grains, spray or bubbles: n round specks inside a point list,
    thinned by dense(x, y) in 0..1."""
    p = flat(area)
    x0, x1 = min(a for a, _ in p), max(a for a, _ in p)
    y0, y1 = min(b for _, b in p), max(b for _, b in p)
    rnd, d = random.Random(seed), ""
    for _ in range(n):
        x, y = rnd.uniform(x0, x1), rnd.uniform(y0, y1)
        if not inside(p, x, y) or (dense and rnd.random() > dense(x, y)):
            continue
        s = r * rnd.uniform(.5, 1.25)
        d += f"M{x - s:.1f} {y:.1f}a{s:.2f} {s:.2f} 0 1 0 {2 * s:.2f} 0a{s:.2f} {s:.2f} 0 1 0 {-2 * s:.2f} 0"
    return path(d, c, opacity=o)


def blades(x0, x1, y, h, c, n, seed=1, w=1.3, lean=5, dy=0, o=None):
    """Tapered grass blades rooted along a line."""
    rnd, d = random.Random(seed), ""
    for _ in range(n):
        x, t, b = rnd.uniform(x0, x1), rnd.uniform(.45, 1) * h, rnd.uniform(-lean, lean)
        yy = y + rnd.uniform(-dy, dy)
        d += f"M{x - w / 2:.1f} {yy:.1f}Q{x - w / 2 + b * .2:.1f} {yy - t * .6:.1f} {x + b:.1f} {yy - t:.1f}Q{x + w / 2 + b * .3:.1f} {yy - t * .55:.1f} {x + w / 2:.1f} {yy:.1f}Z"
    return path(d, c, opacity=o)


def fan(x, y, r, a0, a1, n, c, w=2.2, seed=1, o=None, rib=None):
    """A saw palmetto or cabbage palm fan: pointed leaflets from one hub
    between two angles (degrees, 0 to the right, 90 up)."""
    rnd, d, ribs = random.Random(seed), "", ""
    for i in range(n):
        a = math.radians(a0 + (a1 - a0) * i / max(n - 1, 1) + rnd.uniform(-2, 2))
        t = r * rnd.uniform(.82, 1.06)
        ex, ey = x + t * math.cos(a), y - t * math.sin(a)
        mx, my = x + t * .55 * math.cos(a), y - t * .55 * math.sin(a)
        ox, oy = math.sin(a) * w / 2, math.cos(a) * w / 2
        d += f"M{x:.1f} {y:.1f}L{mx + ox:.1f} {my + oy:.1f}L{ex:.1f} {ey:.1f}L{mx - ox:.1f} {my - oy:.1f}Z"
        ribs += f"M{x:.1f} {y:.1f}L{x + t * .9 * math.cos(a):.1f} {y - t * .9 * math.sin(a):.1f}"
    out = path(d, c, opacity=o)
    return out + (path(ribs, "none", stroke=rib, sw=.35, opacity=o) if rib else "")


def rays(k, x, y, spans, c=WHITE, o=.5, r=170, fade=1.0):
    """Light shafts fanning down from one point: spans are (angle, half width) in degrees."""
    k._n += 1
    i = k.id(f"ray{k._n}")
    k.defs.append(f'<radialGradient id="{i}" gradientUnits="userSpaceOnUse" cx="{x}" cy="{y}" r="{r}"><stop offset="0" stop-color="{c}" stop-opacity="{o}"/>'
                  f'<stop offset=".45" stop-color="{c}" stop-opacity="{o * .7:.2f}"/><stop offset="{fade}" stop-color="{c}" stop-opacity="0"/></radialGradient>')
    d = ""
    for a, h in spans:
        a1, a2 = math.radians(a - h), math.radians(a + h)
        d += f"M{x} {y}L{x + r * math.cos(a1):.1f} {y + r * math.sin(a1):.1f}L{x + r * math.cos(a2):.1f} {y + r * math.sin(a2):.1f}Z"
    return path(d, f"url(#{i})")


def glint(x0, x1, y0, y1, n, c, seed=1, lmin=6, lmax=26, sw=1.1, o=None, mid=None, spread=None):
    """Horizontal ripples on water; with mid, they crowd round that x."""
    rnd, d = random.Random(seed), ""
    for _ in range(n):
        y, t = rnd.uniform(y0, y1), rnd.uniform(lmin, lmax)
        x = rnd.uniform(x0, x1) if mid is None else rnd.gauss(mid, spread)
        h = rnd.uniform(.4, 1) * sw
        x = min(max(x, x0 + t / 2), x1 - t / 2)
        d += f"M{x - t / 2:.1f} {y:.1f}Q{x:.1f} {y - h:.1f} {x + t / 2:.1f} {y:.1f}Q{x:.1f} {y + h:.1f} {x - t / 2:.1f} {y:.1f}Z"
    return path(d, c, opacity=o)


def bird(x, y, s, c=INK, flip=1, rot=0):
    """A small gliding gull."""
    return g(path("M-6 -2.4C-3.6 -3.4 -1.4 -2 0 0C1.6 -2.2 4 -3.8 7 -3.4C4.4 -2.6 2.4 -.8 1 1.4L-1 1.2C-2 -.8 -3.8 -2 -6 -2.4Z", c), x, y, s * flip, sy=s, rotate=rot)


def outlined(x, y, body, size, fill, edge, sw, w, **kw):
    """Lettering with a thick edge printed behind it."""
    return lab(x, y, body, size, edge, w, stroke=edge, sw=sw, **kw) + lab(x, y, body, size, fill, w, **kw)


def spread(x0, x1, y, body, size, fill, family=SANS, weight="700", wide=1.0, **kw):
    """Letterspaced capitals: each letter at `wide` times its own width, spread from x0 to x1."""
    ws = [width(c, size) * wide for c in body]
    gap = (x1 - x0 - sum(ws)) / (len(body) - 1)
    out, x = "", x0
    for c, w in zip(body, ws):
        out += lab(round(x + w / 2, 1), y, c, size, fill, w if wide != 1 else None, family, weight, **kw)
        x += w + gap
    return out


def smallcaps(x0, x1, y, body, size, fill, family=SANS, weight="700", small=.78, **kw):
    """A line in capitals and small capitals, x0 to x1."""
    parts = [(w[0], w[1:].upper()) for w in body.split()]
    nat = sum(width(a, size) + width(b, size * small) for a, b in parts) + size * .3 * (len(parts) - 1)
    f, out, x = (x1 - x0) / nat, "", x0
    for a, b in parts:
        wa, wb = width(a, size) * f, width(b, size * small) * f
        out += lab(round(x + wa / 2, 1), y, a, size, fill, wa, family, weight, **kw)
        if b:
            out += lab(round(x + wa + wb / 2, 1), y, b, round(size * small, 1), fill, wb, family, weight, **kw)
        x += wa + wb + size * .3 * f
    return out


def cabbage(x, base, h, c, r=9, w=1.6, seed=1, trunk=None):
    """A cabbage palm: a slim trunk under a round head of drooping fans."""
    top = base - h
    out = path(f"M{x - w * .7:.1f} {base}Q{x - w * .2:.1f} {(base + top) / 2:.1f} {x - w * .4:.1f} {top:.1f}H{x + w * .5:.1f}Q{x + w * .4:.1f} {(base + top) / 2:.1f} {x + w * .8:.1f} {base}Z", trunk or c)
    for i, a in enumerate((200, 172, 144, 116, 90, 64, 36, 8, -20)):
        t = math.radians(a)
        ex, ey = x + r * math.cos(t), top - r * .8 * math.sin(t)
        mx, my = x + r * .6 * math.cos(t), top - r * .8 * math.sin(t) - r * .3
        n1, n2 = math.sin(t) * r * .16, math.cos(t) * r * .16
        out += path(f"M{x} {top:.1f}Q{mx - n1 * 1.6:.1f} {my - n2 * 1.6 - r * .1:.1f} {ex:.1f} {ey + r * .18:.1f}Q{mx + n1:.1f} {my + n2 + r * .22:.1f} {x} {top:.1f}Z", c)
    return out + "".join(fan(x + r * .3 * math.cos(math.radians(a)), top - r * .2 * math.sin(math.radians(a)), r * .8, a - 34, a + 34, 6, c, r * .16, seed + a) for a in (10, 60, 120, 170))


# ---------------------------------------------------------------- 1 sea turtles

@fl("Helping Sea Turtles Survive")
def sea_turtles(k):
    k.face = "#dcd8c3"
    surf = "-6,-6! 306,-6! 306,28! 292,33 270,42 250,50 232,52 214,50 200,48 190,54 181,57 172,53 161,49 152,53 145,56.6 137,51 126,44.6 116,47 100,49 78,46 56,45 36,38 18,33 -6,30!"
    k.add(sh(surf, k.lin([(0, "#2d93d6"), (.6, "#2a8fd2"), (1, "#3fa4dd")])))
    band = "0,24! 40,28 90,33 145,40 200,36 260,28 300,20! 300,34 270,42 232,52 200,47 181,56 161,48 145,55 126,43 100,48 56,44 18,32 0,30!"
    k.add(dots(band, 1500, .55, WHITE, 3, .85, lambda x, y: .75 - abs(y - (31 + 8 * math.sin(x / 300 * math.pi))) / 16))
    k.add(st("-6,30 18,33 36,38 56,45 78,46 100,49 116,47 126,44.6 137,51 145,56.6 152,53 161,49 172,53 181,57 190,54 200,48 214,50 232,52 250,50 270,42 292,33 306,28", "#eef6f6", 1.1, opacity=.8))
    sand = "#4a4432"
    k.add(dots("162,60 176,58 181,66 178,76 166,74 160,68", 230, .5, sand, 5), dots("120,68 126,66 126,86 119,90 118,78", 60, .5, sand, 6), dots("156,90 168,88 176,98 178,114 160,118 150,108", 200, .5, sand, 8))
    k.add(dots("30,124 70,120 110,116 126,108 150,112 172,110 200,118 250,121 262,126 240,129 190,127 150,127 100,128 50,128", 2300, .55, sand, 9, None, lambda x, y: 1 - min(1, abs(x - 145) / 130) ** 1.4))
    sk, dk, lt = "#4d4830", "#26231a", "#8b8461"
    k.add(sh("140,70 136,60 130,55 121,52.6! 128,50 136,52 141,58 144.6,68!", sk, stroke=dk, sw=.7), sh("155,77 166,77 174,80 179,87 180.6,93! 174,88 166,85.4 155,86!", sk, stroke=dk, sw=.7),
          sh("133,90 124,89 119,94 120,99 126,99.6 134,99!", sk, stroke=dk, sw=.7), sh("139,103 141,109 147,110.6 152,107 151,100 146,97!", sk, stroke=dk, sw=.7))
    k.add(sh("148,70 149,63 154,58 160,55 161.4,61 160,68 155,73!", "#5d5738", stroke=dk, sw=.7), circle(156.6, 62.6, 1.1, dk), circle(156.9, 62.3, .35, WHITE), st("158.6,57.4 157.6,60 160.6,62", dk, .5))
    shell = "146,68 153,70 157.6,77 157,87 152,97 144,104 136,106 131,102 130.6,92 132.6,81 138,72"
    k.add(sh(shell, k.lin([(0, "#6d6746"), (1, "#3f3a27")]), stroke=dk, sw=1))
    for d in ("148,69 143,80 137,94 134,105", "151,70 148,82 142,95 138,105.6", "154,73 152,84 147,95 142,104.6", "145,69 139,80 133.6,92 131.6,101"):
        k.add(st(d, lt, .8, opacity=.9))
    for d in ("146,72 156,76", "142,79 157,84", "138,88 154,93", "134.6,96 148,101"):
        k.add(st(d, dk, .5, opacity=.7))
    frame(k, None, slot=GREY, split=True, hd=False, box="#141c22")
    k.add(spread(90, 206, 22, "FLORIDA", 17, INK, GILL))
    k.over(smallcaps(84, 212, 141.4, "Helping Sea Turtles Survive", 9.4, INK, GILL))


# ---------------------------------------------------------------- 7 manatee

def seagrass(x, y, s=1.0, c="#3f6b45", seed=1):
    """A clump of eelgrass ribbons."""
    rnd, out = random.Random(seed), ""
    for i in range(9):
        a = -7 + i * 1.75
        t = 13 + rnd.uniform(0, 9)
        out += path(f"M0 0C{a * .4:.1f} {-t * .3:.1f} {a * 1.4 + 2:.1f} {-t * .5:.1f} {a * 1.1:.1f} {-t * .75:.1f}S{a * 1.7:.1f} {-t * .95:.1f} {a * 1.6 + 1.6:.1f} {-t:.1f}", "none", stroke=c, sw=1.1, cap="round")
    return g(out + ellipse(0, 0, 5, 1.4, c, .7), x, y, s)


@fl("Save the Manatee")
def manatee(k):
    k.face = "#f0de45"
    sea = k.lin([(0, "#2a7fc8"), (.45, "#2f86cf"), (.8, "#6fb0d8"), (1, "#a9d2b4")])
    gr = "#a6c969"
    for x, h, s in ((34, 12, 1), (110, 21, .5), (229, 22, .7), (287, 20, 1)):
        k.add(cabbage(x, 42, 42 - h, gr, 9 * s, 1.6 * s, x))
    k.add(sh("-5,32! 16,31 28,28 44,31 62,30 84,34 104,33 112,31 124,34 170,33 196,31 214,30 232,28 246,32 268,29 284,26 305,27! 305,46! -5,46!", gr), sh("-5,38! 60,37 130,39 220,37 305,36! 305,46! -5,46!", "#8dbb72"))
    k.add(full(sea, 43, 107))
    k.add(clip(k, "M0 43.4H300V150H0Z", rays(k, 150, 10, ((138, 3), (152, 2.2), (124, 2.4), (45, 2.4), (30, 3), (60, 2), (110, 1.6)), WHITE, .95, 190)))
    k.add(path("M0 128C40 118 90 126 130 122S230 126 300 116V150H0Z", "#b7dca6", opacity=.75), path("M0 138C60 130 120 138 180 134S260 136 300 130V150H0Z", "#dff0dc", opacity=.8))
    k.add(rect(0, 42.6, 300, 1.6, "#d9f1f7"), st("0,46 40,45 80,46.6 120,45.4", "#8fd0ea", .7), st("180,45.6 220,46.6 260,45 300,46", "#8fd0ea", .7))
    dk = "#33424e"
    body = k.lin([(0, "#f2f5f3"), (.5, "#c3dbe8"), (1, "#8fc0dd")])
    # tail and back, seen past the right shoulder
    k.add(sh("168,66 178,71 186,75 194,80 199,87 200,94 196,100 188,102 178,101 166,99 158,96 160,80", k.lin([(0, "#8fc3e2"), (1, "#c7e3dc")], 0, 0, 1, 0), stroke=dk, sw=.7))
    k.add(sh("120,60 120,48 128,39 140,35.4 152,36 163,41 171,49 177,60 178,72 172,80 160,86 140,87 126,80", body, stroke=dk, sw=.9))
    # flippers
    k.add(sh("121,66 118,78 118,90 121,98 128,100.6 131.6,99 131,92 126.6,86 125,76", "#e6eef0", stroke=dk, sw=.8), sh("160,74 159,84 153,92 150.6,99.6! 160,99.6 168,94 172,84 172,72", "#e6eef0", stroke=dk, sw=.8))
    k.add(st("121.6,92 123.6,97", "#8ba3b0", .5), st("125,94 127.6,98.4", "#8ba3b0", .5), st("154,96 158,92", "#8ba3b0", .5), st("158,97.4 163,92.6", "#8ba3b0", .5))
    # the head, jowls and folds
    k.add(sh("124,58 125,49 132,43.6 141,42 151,43.6 158,50 160,60 158,72 151,80 141,82.6 131,80 125,71", k.rad([(0, "#f4f6ec"), (.6, "#cfe2ea"), (1, "#9cc6de")], .5, .3, .75), stroke=dk, sw=.8))
    k.add(sh("126,68 129,60 134,55 141,53.4 148,55 153,60 156,68 154.6,75 149,79.4 141,78 133,79.4 127.6,75", "#e4ecdf", stroke="#6f8898", sw=.6))
    k.add(sh("133,58 141,54.6 149,58 150,63 146,66 141,65 136,66 132,63", "#f3f2d4"), sh("136.4,60 138.8,58.8 139.4,61.4 137,62", dk), sh("143.2,58.8 145.6,60 145,62 142.6,61.4", dk))
    k.add(st("127.6,73 132,77.6 137,76.4 141,72.6 145,76.4 150,77.6 154.4,73", dk, .8), st("141,65.6 141,72.6", dk, .5), st("131,66 128.6,69 129,72", "#8fa7b4", .6), st("151,66 153.4,69 153,72", "#8fa7b4", .6),
          *(circle(x, y, .34, "#62757f") for x, y in ((132, 69), (134.6, 71.4), (137, 69.4), (133, 73.6), (150, 69), (147.4, 71.4), (145, 69.4), (149, 73.6), (136.6, 73.6), (145.4, 73.6))))
    k.add(ellipse(127.4, 54.6, 1.3, 1, "#22303a"), circle(127.1, 54.3, .35, WHITE), ellipse(154, 53.4, 1.4, 1.1, "#22303a"), circle(153.7, 53.1, .35, WHITE), st("125.2,53.2 127.4,52 129.6,53.4", dk, .5), st("151.6,51.8 154,50.8 156.4,52.2", dk, .5), st("125.6,57 128,57.6 130,56.4", "#7d97a5", .5), st("151,55.6 153.6,56.4 156,55.4", "#7d97a5", .5))
    for d in ("156,48 163,56 165,68 160,80", "163,46 170,56 171.6,68 167,79", "126,80 134,84.6 146,85 158,80", "121.6,52 123,62 121.6,72", "160,40 172,52 176,66", "157,62 158.6,70 154,77", "134,47 141,45.6 149,47", "136,50 142,48.8 147.6,50.2"):
        k.add(st(d, "#5f8ba6", .8))
    k.add(st("122,45.4 132,44.6 150,45 168,45.6", "#e9f8fb", .9, opacity=.8), sh("128,40 140,36.4 152,37 161,41 146,39.6", WHITE, opacity=.8))
    for x, y, s, sd in ((20, 138, 1.1, 1), (45, 138, 1, 2), (118, 122, .8, 3), (149, 121, .85, 4), (252, 138, 1, 5), (283, 138, 1.05, 6), (196, 118, .5, 7)):
        k.add(seagrass(x, y, s, "#41684a", sd))
    frame(k, "Save the Manatee", split=True, slot=GREY, hd=dict(size=24, w=115, y=26, x=151), ft=dict(size=13.4, w=139, y=138, x=149), box="#23241c")


# ---------------------------------------------------------------- 9 dolphins

@fl("Protect Wild Dolphins")
def dolphins(k):
    k.face = k.lin([(0, "#f6e61c"), (.14, "#f4d81f"), (.36, "#f0a42a"), (.62, "#ec8a2c"), (1, "#ec8a2c")])
    k.add(rect(0, 26, 170, 63, k.rad([(0, "#e0261f"), (.55, "#e2331f", .95), (1, "#ea7a28", 0)], .38, .85, .62)))
    k.add(full(k.lin([(0, "#2b80c4"), (1, "#2a7ec6")]), 88.4, 62), rect(130, 88.4, 170, 62, k.lin([(0, "#7fb9d6", 0), (.4, "#7fb9d6", .85), (1, "#8abfd9", .8)], 0, 0, 1, 0)))
    k.add(path("M50 88.4C54 77 64 71 76 71S97 77 101 88.4Z", "#f3e21f"))
    k.add(glint(48, 116, 90, 118, 70, "#efe02a", 4, 8, 34, 1.3, None, 78, 13), glint(40, 260, 119, 149, 120, "#efe02a", 5, 14, 60, 1.6, None, 140, 48), glint(5, 290, 92, 146, 34, "#1f62a8", 9, 10, 40, .8, .5))
    k.add(ellipse(152, 133, 92, 12, k.rad([(0, "#f0e22c", .95), (.6, "#f0e22c", .7), (1, "#f0e22c", 0)], .5, .5, .5)))
    dk, lt = "#2a2c2e", "#dfe3e4"
    # the leaping one
    sil = "100,59 96,54 91.6,50 87,43.6 78,38 66,35.6 52,36.6 41,41 32,46 20,46.4 8,49.6! 16,51.6 21,54.6 18,64 17.4,76 20,90 28,103 40,113.6 46,120 50,130 55.6,137! 55.4,126 54.6,117 60,113 67.6,105.4! 58,106 50,108 45,107 43,97 42,86 44,76 50,69 58,65 68,62.4 80,62 90,60.4 97,61"
    k.add(sh(sil, k.lin([(0, "#8e9394"), (.35, "#6f7475"), (.7, "#9ea3a4"), (1, "#bfc4c5")], .1, 0, .8, 1), stroke=dk, sw=1.1))
    k.add(sh("48,40 62,37.6 76,39.6 86,46 74,43.6 60,43 46,47 34,56", lt, opacity=.9), sh("40,52 54,46.4 70,46.6 82,51 68,51.6 54,54 42,62 34,74 32,62", "#c9cecf", opacity=.85), sh("30,64 28,78 32,94 41,107 35,103 26,91 23,76 25,64", lt, opacity=.8))
    k.add(sh("66,62 71,56 79,53 90,54.6 98,58.4 90,60 78,61.6", "#eef1f1"), sh("43,96 41,86 43,76 49,69 40,78 37,90 41,104", "#d3d8d9"))
    k.add(st("99,58.6 91,56.6 83,56 77,54", dk, .7), ellipse(78, 50.6, 1.5, 1, "#111", rotate=20), circle(77.7, 50.3, .35, WHITE), st("74,49 78,48.4 81.6,50.6", dk, .5), st("86,48 91,51 96,54.6", "#f4f6f6", 1))
    k.add(sh("65,60 66,66 62,73 55,79.6 51,81.6! 52.6,74 55,67 59,61", "#707677", stroke=dk, sw=.8), st("62,64 59,71 54,78", "#c2c7c8", .8))
    k.add(st("50,109 58,109.6 65,107", lt, 1), st("49,114 52,124 54.6,133", lt, 1), dots("30,118 40,116 46,124 42,136 32,132", 90, .6, "#cfe6f6", 3))
    # the second, just clearing the water
    k.add(sh("62,124 64,113 70,107.6 72,104.4 67,101.6 63,103 70,99.6 77,101 82,104.4 92,103.6 103,107 112,113 122,120! 106,119 96,117.6 86,118 76,122 68,127", k.lin([(0, "#7d8283"), (.5, "#a5aaab"), (1, "#e4e8e8")]), stroke=dk, sw=.9))
    k.add(sh("76,108 88,105.6 100,109 108,114 96,111 84,111 72,117", lt, opacity=.9), sh("80,120 86,115.6 94,116 99,121 90,123", "#8f9596", stroke=dk, sw=.6), circle(106, 114.4, .8, "#111"), st("120,120 112,118.6 106,118.4", dk, .5))
    frame(k, None, slot="#7d8074", hd=dict(size=22, w=130, y=26, x=152, family="'Helvetica Neue',Arial,sans-serif", weight="800"), n=dict(x0=122, x1=283, chars="LJB84"), box="#1f2023")
    k.over(outlined(152, 141.4, "Protect Wild Dolphins", 14.6, INK, "#efe02a", 1.6, 156, family="'Gill Sans','Trebuchet MS',Optima,sans-serif", weight="700"))


# ---------------------------------------------------------------- 12 wildflower

def petals(cx, cy, r, n, w, c, tip, vein, seed=1, rot=0, squash=1.0):
    """Notched ray petals round a centre, with fine veins."""
    rnd, out = random.Random(seed), ""
    for i in range(n):
        a = rot + i * 360 / n + rnd.uniform(-5, 5)
        t = r * rnd.uniform(.88, 1.06)
        p = path(f"M0 0C{w * .7:.1f} {-t * .3:.1f} {w * .8:.1f} {-t * .8:.1f} {w * .55:.1f} {-t * .95:.1f}L{w * .28:.1f} {-t:.1f}L{w * .1:.1f} {-t * .94:.1f}L{-w * .1:.1f} {-t * 1.02:.1f}L{-w * .3:.1f} {-t * .95:.1f}L{-w * .55:.1f} {-t * .96:.1f}C{-w * .8:.1f} {-t * .8:.1f} {-w * .7:.1f} {-t * .3:.1f} 0 0Z",
                 c if i % 3 else tip, stroke=vein, sw=.35)
        p += path(f"M0 {-t * .2:.1f}L{w * .2:.1f} {-t * .86:.1f}M0 {-t * .2:.1f}L{-w * .2:.1f} {-t * .86:.1f}", "none", stroke=vein, sw=.4, opacity=.7)
        out += g(p, rotate=round(a, 1))
    return g(out, cx, cy, 1, sy=squash)


@fl("State Wildflower")
def wildflower(k):
    k.face = "#f4f5f3"
    k.add(sh("-5,-5! 305,-5! 305,44! 298,46 290,41 282,42 276,34 264,32 258,23 244,20 232,25 224,24 214,31 206,40 196,44 178,50 160,54 132,51 118,50 106,45 90,45 76,40 60,41 48,35 32,36 18,27 -5,29!", k.lin([(0, "#a9d9ee"), (1, "#bfe3f2")])))
    k.add(blades(2, 298, 133, 34, "#c3dfc5", 150, 3, 1.4, 9), blades(2, 298, 137, 24, "#b2d6b8", 110, 4, 1.6, 8), full("#b9dabd", 134, 16), blades(0, 300, 150, 18, "#cfe6d0", 60, 6, 1.6, 6))
    st1 = "#3d3a2c"
    k.add(st("131,111 135,120 141,127", st1, .8), st("155,102 160,112 160.6,127", st1, 1))
    k.add(petals(160, 74, 26, 8, 9.4, "#c94fae", "#e08fcd", "#92307c", 4, 25), g(petals(0, 0, 13, 5, 7, "#e5a6d6", "#efc4e6", "#b868a8", 6, -40), 161, 62, 1, sy=1.1))
    k.add(circle(160.4, 74.4, 6.6, "#e6c42c", stroke="#a8741c", sw=.6), dots("155,70 161,68 166,72 166,78 160,81 155,78", 60, .5, "#a86e18", 2))
    # the monarch, wings folded
    dk, o1, o2 = "#1d1512", "#d9682a", "#c4521e"
    k.add(sh("158.6,63 152,51 143,40 134,33 128.6,33 126.6,40 128,50 130,58 124,60 121,67 123,77 128,83 136,83 148,80 156,72", dk))
    fore, hind = "129.6,36 133,35.4 138,39 144,45 150,52 156,61 157.6,65! 148,62 139,59 132,58 130.6,50 128.8,43", "124,63 131,61.4 140,61.4 150,63.6 157,67.6! 152,73.6 146,77.6 138,80.6 130,80.6 125.6,75 123.8,69"
    k.add(sh(fore, k.lin([(0, o1), (1, o2)])), sh(hind, k.lin([(0, o2), (1, o1)])))
    k.add(*(st(d, dk, w) for d, w in (("157,65 148,55 140,45 134,37", 1.1), ("157,65 144,55 131,46", 1), ("157,65 144,58 131,54", 1), ("148,55 143,50 138,38", .8), ("134,37 137,44 131,46", .9), ("140,45 139,52 135,56", .8), ("146,50 150,53", .8),
                                      ("157,67 146,64.6 134,63 124,63", 1.1), ("157,67 145,67.6 132,68 123,68", 1), ("157,67 146,71 134,75 126,77", 1), ("157,67 148,74 140,80", .9), ("157,67 152,73 148,78", .8), ("134,63 131,68 134,75 130,81", .9), ("143,64 141,68 143,72 141,79", .8))))
    k.add(*(circle(x, y, .55, "#f4ead8") for x, y in ((128.4, 38), (128.6, 43), (129.6, 48), (139, 38.4), (143, 43), (147, 48), (151, 53), (154, 58), (122.6, 66), (122.8, 72), (125.4, 78.4), (129.6, 82), (136, 82), (142, 80.6))))
    k.add(taper("155,69 159,64 161,60.6", (2.6, 2.4, 2.4), dk), st("160.6,60.6 162,52 163.6,45", dk, .5), st("161.4,61 166,56 170,52", dk, .5), st("157,68 160,71", dk, .4))
    k.add(petals(131.6, 97, 22, 9, 10.6, "#f0c42a", "#f6da48", "#c98a1c", 9, 8), dots("125,90 132,87 139,91 141,98 137,104 130,106 124,102", 130, .45, "#d4791c", 3), circle(131.8, 97.4, 4.6, "#241a14"), dots("128,94 132,92.6 136,95 136,100 132,102 128,100", 26, .4, "#8a5a24", 5))
    frame(k, None, split=True, hd=dict(size=22, w=105, y=26.6, x=150, family="'Gill Sans',Optima,'Helvetica Neue',sans-serif", weight="600"), head="#2f5a68", box="#141414", boxink="#eeeeee", x=250, y=16)
    k.over(lab(146, 137, "STATE WILDFLOWER", 10.4, "#1d1f1d", 129, "'Gill Sans',Optima,'Helvetica Neue',sans-serif", "700"), lab(268, 134.6, "Coreopsis", 10, "#1d1f1d", 40, SCRIPT, "400", style="italic"))


# ---------------------------------------------------------------- 14 puppy and kitten

def cloudbank(spots, c, o=1):
    """Soft heaped cloud from (x, y, size) puffs."""
    return "".join(ellipse(x, y, s, s * .62, c, o) for x, y, s in spots)


def puppy():
    """A brown and white puppy sitting, seen from the front; drawn on the plate's own coordinates."""
    br, dk, lt, w = "#4a332b", "#241917", "#7a5847", "#efe9e4"
    out = sh("24,84 34,78 58,80 66,96 70,122 72,150! 6,150! 8,130 15,112 21,98", "#2c211f")
    out += sh("40,84 52,82 60,90 62,104 60,120 54,127 48,120 42,110 36,98", w) + sh("44,104 50,116 53,126 47,118 42,108", "#d2c7c2") + sh("16,112 30,108 42,116 48,130 46,150! 10,150! 10,128", "#33272a") + st("20,116 32,113 42,122 46,136", "#5a4a4a", .9)
    out += sh("14,140 24,134 34,138 36,150! 12,150!", "#8a624a") + sh("38,142 46,137 54,141 55,150! 37,150!", w) + st("44,143 44.4,149", "#b4a6a0", .6) + st("49,143 49.4,149", "#b4a6a0", .6)
    out += sh("36,79 48,85 60,80 61,86 48,91 37,85", "#4fb9bd") + sh("50,84 56,85 56,91 50,91", "#6fd3d3", stroke="#2a7f86", sw=.5)
    # ears folded out, then the head
    out += sh("33,42 24,42 15,48 11.6,56 16,62 20,69 27,64 32,56", dk) + sh("30,44 22,48 17,55 21,62 27,58", br) + sh("60,40 66,40 70,46 70.6,56 67,58.6 61,54 58,47", dk) + sh("61,43 66,45 67.6,53 63,52", br)
    out += sh("32,46 38,40 48,37.4 58,40 63,47 63,57 61,68 58,77 50,82 42,80 35,72 31,60", br, stroke=dk, sw=.5)
    out += sh("45,39 50,38 52,46 51,56 47,56 46,47", lt, opacity=.7) + sh("35,48 41,44 45,50 43,58 37,60 33,55", dk, opacity=.55) + sh("53,49 58,45 62,50 61,58 55,58", dk, opacity=.55)
    out += sh("38,66 44,60 52,60 59,64 59,74 55,80 49,82.6 42,80 38,74", w) + sh("41,62 48,57 55,61 55,68 49,70 42,68", "#a77d72") + sh("44,63 49,60.6 54,63 53,67.4 49,69.6 45,67.4", "#7a4a44") + ellipse(47, 65, .8, .6, dk) + ellipse(51.4, 65, .8, .6, dk) + st("49.2,69.6 49.4,73.6", dk, .7) + st("42.6,74 46,76 49.4,73.6 53,76 57,73.4", dk, .8)
    for x in (39.6, 56):
        out += ellipse(x, 55.4, 2.6, 2.1, "#120c0b") + ellipse(x, 55.4, 1.9, 1.6, "#6d4326") + circle(x, 55.4, 1.1, "#0c0808") + circle(x - .7, 54.7, .5, WHITE)
    return out + st("36,51.6 39.6,50.6 43,52.4", lt, .9) + st("53,52 56.4,50.6 60,52", lt, .9)


def kitten():
    """A grey tabby kitten with a white bib beside the puppy."""
    fur, dk, w = "#a58a78", "#43342d", "#f3efec"
    out = sh("64,112 74,116 86,112 92,122 95,136 98,150! 62,150! 62,130", fur) + sh("72,114 80,116 85,114 85,128 84,150! 74,150! 72,128", w)
    out += "".join(st(d, dk, 1) for d in ("64,124 70,126", "63,131 70,133", "64,138 70,140", "88,122 93,125", "88,130 94,133", "89,138 96,141"))
    out += sh("63,102 57,97 53.6,91 61,92 68,94", fur, stroke=dk, sw=.6) + sh("62,98 58,94 64,94.6", "#d9a094") + sh("80,89 83,81 88,88 91,97 86,98", fur, stroke=dk, sw=.6) + sh("83,90 84.4,85 87.6,91", "#d9a094")
    out += sh("62,98 68,91 77,88.4 86,91 91.6,98 91.6,107 87,113.6 78,117.4 69,115.6 63,109", fur, stroke=dk, sw=.6)
    out += "".join(st(d, dk, 1.1) for d in ("73,89.6 73.6,96", "77.4,88.8 77.4,95.4", "81.6,89.6 81,96", "63,103 67.6,104", "64,108 68.6,107.4", "91,102 87,103.4", "90.6,107.6 86.6,107", "67,94 70,98", "88,94.4 85,98"))
    out += sh("71,107 77.6,103.6 84,106.4 85,112 78,117 71,113.4", w) + sh("76,105 79.6,105 77.8,107.4", "#c77f76", stroke=dk, sw=.3) + st("73.6,109 75.8,110.2 77.8,107.6 80,110.2 82,109", dk, .6)
    for x in (71.4, 84):
        out += sh(f"{x - 3.4},102 {x - 1},99.4 {x + 2},99.6 {x + 3.2},102 {x + .6},104.4 {x - 2},104", "#221a16") + ellipse(x, 102, 2.2, 1.9, "#7fa3a0") + ellipse(x, 102, .8, 1.7, "#0f0c0b") + circle(x - .6, 101.2, .4, WHITE)
    out += "".join(line(x, y, a, b, WHITE, .35, .9) for x, y, a, b in ((72, 110, 60, 108), (72, 111.6, 61, 113), (84, 109.6, 95, 107), (84, 111, 95, 112)))
    return out + sh("66,113 78,119.4 89,113 91,118 78,124 65,118", "#8fb4d2") + circle(79.6, 126, 3.2, "#3fc0bd", stroke="#1f7f80", sw=.5)


@fl("Animal Friend")
def animal_friend(k):
    k.face = k.lin([(0, "#2a62a6"), (.14, "#3f7fbc"), (.3, "#8fb9d6"), (.42, "#cfdfe9")])
    k.add(sh("150,-5! 305,-5! 305,46! 260,40 230,30 210,18 170,8", "#b9d6e4", opacity=.8), cloudbank(((225, 8, 26), (258, 12, 30), (288, 20, 26), (205, 14, 14), (240, 24, 20), (270, 30, 22)), "#dbe8ec", .75))
    k.add(cloudbank(((78, 46, 11), (92, 49, 13), (108, 45, 13), (124, 47, 14), (142, 43, 15), (160, 47, 15), (182, 44, 17), (205, 48, 18), (230, 47, 18), (258, 50, 20), (284, 48, 18)), "#e6e3ea", .95), cloudbank(((88, 56, 22), (130, 56, 26), (180, 57, 30), (235, 57, 32), (285, 58, 24)), "#c9ccdb", .9), full("#b7cfde", 58, 10, opacity=.6))
    k.add(full(k.lin([(0, "#2f93ad"), (.35, "#48b3bb"), (.8, "#9ed5cd"), (1, "#d8e6d6")]), 66, 32), glint(0, 300, 68, 92, 60, "#dff3ee", 3, 14, 50, .8, .55), glint(0, 300, 66, 78, 24, "#1f7f9c", 6, 20, 60, .8, .6))
    k.add(path("M0 96C50 92 90 98 140 95S230 93 300 97V150H0Z", k.lin([(0, "#e4d6bd"), (1, "#d8bd98")])), path("M0 96C50 92 90 98 140 95S230 93 300 97", "none", stroke="#f6f3ea", sw=1.6), dots("0,100! 300,100! 300,150! 0,150!", 600, .45, "#b99a72", 5, .6), dots("0,100! 300,100! 300,150! 0,150!", 400, .45, "#f3e8d3", 6, .8))
    k.add(puppy(), kitten())
    frame(k, None, slot=GREY, hd=False, n=dict(x0=118), box="#1e2226")
    sil, ed = "#e8edf0", "#4b6680"
    k.add(outlined(151, 33, "FLORIDA", 28, sil, ed, 1.8, 124), outlined(16, 21, "SPAY", 9.6, "#dfe8ee", "#33567c", .9, 26, anchor="start"), outlined(16, 32, "&-NEUTER", 9.6, "#dfe8ee", "#33567c", .9, 53, anchor="start"))
    k.over(outlined(151, 137, "ANIMAL FRIEND", 14, sil, "#5f7387", 1.5, 119, family=GILL))


# ---------------------------------------------------------------- 15 black bear in the cypress

def cypress(x, base, top, w, c, flare=2.4):
    return path(f"M{x - w * flare} {base}C{x - w} {base - 14} {x - w * .5} {base - 40} {x - w * .4} {top}H{x + w * .4}C{x + w * .5} {base - 40} {x + w} {base - 14} {x + w * flare} {base}Z", c)


def bough(x, y, l, c, seed=1, drop=5):
    """A cypress limb hung with moss, running l to the right (or left)."""
    rnd = random.Random(seed)
    d = f"M{x} {y}Q{x + l * .5:.1f} {y - 3:.1f} {x + l:.1f} {y - 1.6:.1f}"
    d2 = f"M{x} {y - .8}"
    n = int(abs(l) / 1.7)
    for i in range(1, n + 1):
        xx = x + l * i / n
        d2 += f"L{xx - l / n * .5:.1f} {y - 2.4 + rnd.uniform(1.4, drop):.1f}L{xx:.1f} {y - 2.6 - rnd.uniform(0, 1.6):.1f}"
    return path(d, "none", stroke=c, sw=1.2) + path(d2 + f"L{x + l:.1f} {y - 3:.1f}L{x + l * .5:.1f} {y - 5:.1f}Z", c)


def black_bear(ink="#0e0f12", hi="#3a3f47", muzzle="#8d8478"):
    """A Florida black bear standing side on, looking round to the right."""
    out = sh("31,90 33,80 38,74 47,71.4 58,72.4 68,74.6 78,74 84,71.6 84.4,69 88,68 91,70.4 97,71 101,73.4 104.4,71 106,73.6 104.6,77.4 104,82 99,87.6 95,92 90,99 86,106 82,113 81.4,130! 71,130! 68,116 64,108.4 58,110 58,120 59,130! 34,130! 34.6,116 32.6,104", ink)
    out += st("34,88 36,80 42,75 50,73.4 62,74.8", hi, 1, opacity=.8) + st("80,78 84,84 90,87.6", hi, .8, opacity=.7) + st("66,80 72,90 74,102", hi, .8, opacity=.6) + st("44,110 46,118 45,126", hi, .6, opacity=.6) + st("38,86 36.6,96 39,108", hi, .7, opacity=.5)
    out += sh("92,76 95.6,74.6 99,76.4 99.6,80 97,83.6 95,87 91.6,86.4 91,82", "#26282c") + sh("92.6,81 96,79 97.6,81.6 95.4,87.4 92.4,87.4 91.4,84.6", muzzle) + sh("91.6,85.4 94,84.6 95.2,86.4 93.4,88 91.6,87.4", "#050506") + st("88,78.6 91,77.6 92.6,79.4", "#c9c4ba", .5)
    return out + circle(91.8, 79.4, .7, "#d9b98a") + circle(91.8, 79.4, .4, "#050506") + circle(98, 79, .7, "#d9b98a") + circle(98, 79, .4, "#050506") + st("86,70.6 88,69.8 89.4,71.6", hi, .7) + st("102.4,74.4 104.4,73 104.6,75.4", hi, .7)


@fl("Conserve Wildlife")
def conserve_wildlife(k):
    k.face = k.lin([(0, "#0f8f88"), (.35, "#2fa48f"), (.62, "#7fb489")])
    k.add(full(k.lin([(0, "#8fb87f"), (.25, "#c9b36a"), (.55, "#7fae92"), (1, "#2f8f86")]), 92, 58), glint(100, 300, 96, 124, 50, "#e3cf8e", 3, 16, 60, 1, .6), glint(90, 300, 100, 126, 34, "#2f8f86", 4, 16, 50, .8, .6))
    nv, grn = "#1f3352", "#3f5a2a"
    k.add(sh("176,92 186,90 194,84 206,86 214,81 226,84 236,80 250,82 262,76 280,80 305,77! 305,97! 176,95!", "#2a5a78"), glint(170, 300, 93, 98, 20, "#1f4a64", 7, 14, 40, 1, .8))
    k.add(sh("-5,-5! 196,-5! 184,4 160,8 142,14 120,13 96,18 70,20 48,26 26,24 -5,34!", grn), sh("186,-5! 305,-5! 305,12! 280,8 250,6 214,4", grn), sh("-5,14 30,18 60,12 90,14 60,20 30,26 -5,30", "#56702f", opacity=.7))
    # cypress trunks and knees
    k.add(cypress(6, 142, 0, 6, "#4a3a22", 1.6), cypress(20, 128, 6, 3.4, "#5b4a2c", 1.7), cypress(31, 120, 8, 1.8, "#4a3f2a"), path("M3 0V120M8 0L7 118M19 20L18.6 112", "none", stroke="#7c6a42", sw=.8, opacity=.8), st("26,16 29,26 31,34", "#4a3f2a", 1.1), st("37,14 34,24 31.4,30", "#4a3f2a", 1))
    k.add(bough(30, 34, 26, nv, 1, 6), bough(34, 28, 30, nv, 6, 4), bough(24, 50, 24, nv, 2, 7), bough(32, 50, 36, nv, 3, 10), bough(30, 41, 20, nv, 8, 5))
    k.add(cypress(296, 138, 10, 7, "#43351f", 1.8), cypress(280, 128, 34, 2.4, "#5b4a2c"), path("M294 14V120M298 10V126", "none", stroke="#74623c", sw=.8), sh("262,62 268,55 278,53 288,55 300,60 300,64 284,62 270,64", "#2f7f6c"), sh("252,74 262,68 276,69 290,72 280,76 264,76", "#2f7f6c"), bough(290, 78, -24, "#2c5a66", 9, 5))
    k.add(sh("9,92 14,84 20,88 24,96 22,108 26,116 30,128 8,130", nv, opacity=.9), sh("286,108 292,100 300,104 300,130 282,128", nv, opacity=.8))
    # woodpecker, white heron and swallow-tailed kite
    k.add(sh("9,64 12,58 15,54.6 18,55.4 16.6,59 15,64 11,70 8.4,72", "#101318"), sh("14,54.6 16.4,52 18,54.8", "#c0372c"), st("17.6,55.6 20.6,56", "#c9c2b0", .7), st("13,58.6 15,57", WHITE, .8))
    k.add(g(sh("276,58 275,54 274.4,50 277,48 278,50.4 277.4,53.6 280,56 282.4,61 278.6,61", "#f2f4f2") + st("274.6,49.6 272,50.8", "#d9a72a", .7) + st("279,61 279,66", "#4a4a3c", .5), 10, -8))
    k.add(sh("220,29 213,31 208,34.6! 211,28.4 217,24.6 221,20 224,14 230.6,7! 230,15 227.6,22 231,24.6 238,29.6! 231,29.6 226,28.6", "#15171b"), sh("214,29.4 219,25.8 223,21.6 225.4,23 222.6,27 218.6,28.4", "#f4f6f5"))
    k.add(black_bear())
    k.add(path("M0 128C60 122 120 130 180 126S260 124 300 128V150H0Z", "#0d1a12"))
    k.add(blades(4, 298, 134, 22, "#2c5a2c", 90, 3, 2.2, 10), blades(0, 300, 138, 20, "#173a1f", 130, 4, 2.4, 10), *(fan(x, y, r, 20, 160, 11, c, 2.4, i) for i, (x, y, r, c) in enumerate(((40, 134, 17, "#214a26"), (86, 133, 18, "#2f6030"), (104, 134, 14, "#214a26"), (160, 135, 17, "#2f6030"), (186, 134, 15, "#214a26"), (222, 135, 17, "#2f6030"), (262, 134, 18, "#214a26"), (284, 135, 16, "#2f6030"), (14, 134, 17, "#2f6030")))))
    k.add(path("M0 136C70 132 150 138 300 134V150H0Z", "#0a120d"))
    frame(k, "CONSERVE WILDLIFE", WHITE, head="#d5dbd6", line_="#c9d2cc", hd=dict(size=26, w=117, y=29, x=150), n=dict(x0=120), box="#9fb3a4", boxink="#33493d", ft=dict(size=10.4, w=108, y=139.4, x=148, weight="400"))


# ---------------------------------------------------------------- 18 agriculture

@fl("Agriculture")
def agriculture(k):
    k.face = k.lin([(0, "#2a5aa6"), (.12, "#3f6fb2"), (.3, "#b5c9de"), (.42, "#f3f6f7"), (.68, "#eef5f0"), (.82, "#7cba8f"), (.93, "#1f9150"), (1, "#138a45")])
    cx, cy = 148.6, 80
    k.add(path("M131.6 80A17.4 17.4 0 1 1 166.4 80C160 83 154 88 149.6 94C144 88 138 84 131.6 80Z", k.lin([(0, "#e0493a"), (.35, "#ea7a4a"), (.75, "#f3a95a"), (1, "#f4d46a")])))
    for a in range(0, 181, 22):
        t = math.radians(a + (180 - 176) / 2)
        co, si = math.cos(t), math.sin(t)
        x0, y0, x1, y1 = cx + 20.4 * co, cy - 1 - 20.4 * si, cx + 32.6 * co, cy - 1 - 32.6 * si
        k.add(poly(((x0 - si * 1.2, y0 - co * 1.2), (x1 - si * 1.5, y1 - co * 1.5), (x1 + si * 1.5, y1 + co * 1.5), (x0 + si * 1.2, y0 + co * 1.2)), "#d4713a"))
    b, gr = "#2f51a4", "#1f9a4c"
    k.add(sh("116,82! 126,82 134,86 141,91.6 148,96! 140,94.4 132,91 124,89 117.4,89!", b), sh("118.4,91.6! 128,92.4 137,97 146,99.6! 136,100.4 128,98.6 121.4,98!", b), sh("124,101! 132,101.4 140,103.4 146,103.4! 138,106 132,106.6 128.6,106!", b))
    k.add(sh("148,96! 156,91 164,85 172,82.4 181,82! 180,90.4! 170,90.6 160,93.6 150,99.6 144,103!", gr), sh("141,105.4! 150,102.4 160,96.4 170,93.6 179.4,93! 177,99.6! 167,99.4 158,102 148,105.4 138,108!", gr), sh("134,108.8! 144,108.4 154,105.6 163,102.4 175,102.4! 170,107.6 164,110.4! 156,106.8 148,109 140,110.4!", gr), sh("140,112! 150,109.4 158,109.6 161.6,111.6! 155,114.4 147,114.6!", gr))
    frame(k, None, slot=GREY, split=True, num="#1c6c5e", hd=False, box="#2c57a4", boxink="#dfe8f2")
    k.add(outlined(152, 26, "AGRICULTURE", 19.4, WHITE, "#5a7fb4", .8, 154))
    k.over(*(spread(a, b, y, w, s, "#f3f7f2", weight="400", stroke="#f3f7f2", sw=.3) for a, b, y, w, s in ((13, 84, 133, "KEEPS", 15.6), (214, 287, 133, "GREEN", 15.6), (96, 206, 143.6, "FLORIDA", 17))))


# ---------------------------------------------------------------- 19 off road

def off_roader():
    """An open four-wheel drive seen from behind, roll bars up; on the plate's own coordinates."""
    b, dk, lt, blk = "#6a6e66", "#3a3d39", "#8d9189", "#17181a"
    out = ellipse(64, 114, 34, 5, "#9a9c98", .6)
    out += sh("90,84 98,86 106,82 109,86 108.6,95 104,98.4 97,97.4 92,92", blk) + ellipse(103.6, 89, 4.2, 7.4, "#33363a") + ellipse(104, 89, 2.2, 4.4, "#7b8085")
    out += sh("20,97! 34,99 42,103 38,107.6 26,107 20,103", blk)
    out += path("M80 66L96 65C102 66 106 70 108 75L99 79L98 90L84 93L80 80Z", b) + path("M80 66L96 65C102 66 106 70 108 75L99 78L82 74Z", lt) + path("M97 79L108 75.4L107.4 80L99 84Z", dk)
    out += path("M16 73L58 72L60 78V104L52 104L18 97Z", b) + path("M58 72L84 66V92L78 86L68 88L60 98Z", lt) + path("M16 73L58 72L84 66L80 63H40L18 70Z", blk) + path("M20 78L54 77.6V94L20 90Z", "#5b5f58", stroke=dk, sw=.6)
    out += path("M80 66L92 65L91 88L83 90Z", "#22252a") + path("M44 62C43 58 45 56 49 56S55 58 54 62L53 72H44ZM62 61C61 57 63 55 67 55S73 57 72 61L71 71H62Z", "#1c1e21")
    out += path("M39 73V60Q39 53 46 53H64Q71 53 72 60L74 71M55 72L57 60Q58 54 64 54M72 60L60 74M66 53.6L84 54Q88 54.4 88.6 58L90 66", "none", stroke="#a3a8a6", sw=2, cap="round")
    out += rect(94, 59, 5, 6.4, "#1b1d20", 1) + line(96.6, 65, 97, 69, "#1b1d20", 1) + rect(14, 77, 4.6, 7.6, "#d8452e", .8) + rect(45, 80.6, 4.4, 7.4, "#e2492f", .8, stroke="#5a1f16", sw=.5) + rect(24, 82, 12, 6, "#c9cbc4", .6)
    out += path("M16 96L56 100V105L16 101Z", "#a9ada8") + sh("60,98 62,88 70,82 80,83 84,90 82,86 72,85 65,90 62,102", dk)
    return out + sh("58,100 61,90 69,86 78,87 83,96 82,110 76,118.4 66,118 59,111", blk) + ellipse(74, 102, 8, 14, "#2b2d30") + ellipse(74.6, 102, 4.6, 8.6, "#8a8f90") + ellipse(75, 102, 2, 4, "#4a4e50") + st("60,97 59.6,104 62,112", "#4a4d50", 1)


@fl("Explore Off Road Florida")
def off_road(k):
    k.face = k.lin([(0, "#dc4a1e"), (.2, "#e0661f"), (.45, "#e58d1f"), (.55, "#eaa02a")])
    k.add(rect(5, 32, 55, 1, "#f0b48a", opacity=0), sh("30,42 60,36 100,37 62,41", "#f0c4a0", opacity=.6), sh("76,48 96,44 116,45.6 100,48.4", "#f6dcc6", opacity=.85), sh("164,42 172,38 186,39.4 198,37.6 194,41 180,42.6", "#efb48c", opacity=.8), sh("180,36 220,33 262,35 230,38", "#ea9a6a", opacity=.7))
    k.add(path("M233 81A30.4 30.4 0 0 1 293.6 81Z", "#e0452a"))
    k.add(full("#3fae9c", 81, 40), full(k.lin([(0, "#4cbaa2"), (1, "#1f9a95")]), 81, 40))
    sand = "#d3d4cf"
    k.add(sh("-5,72! 20,70 60,76 100,82 124,86 118,92 106,97 101,104 106,112 118,118 140,121 200,120 260,118 305,116! 305,155! -5,155!", "#a9b0ab"), sh("-5,72! 20,70 60,76 100,82 116,86 108,91 97,97 94,105 100,114 114,121 140,124 200,123 260,121 305,119! 305,155! -5,155!", sand))
    k.add(st("112,96 106,103 110,112 122,117 150,119.4", "#e7f0ea", .9), st("6,90 40,88 70,96", "#bfc1bc", 3, opacity=.6))
    k.add(off_roader())
    k.add(g(sh("0,-39 4.6,-26 6,-6 5,16 1.6,37 0,39 -1.6,37 -5,16 -6,-6 -4.6,-26", k.lin([(0, "#3fc49e"), (1, "#1f7f96")]), stroke="#176a72", sw=.6) + st("0,-37 0,37", "#a5e4cf", .7) + sh("-4,8 4,2 5,8 -4,14", "#7fdcc0", opacity=.5), 27, 77, rotate=11), ellipse(26, 113, 9, 1.6, "#8f938d", .7))
    gr, dg = "#4a6b22", "#33521a"
    k.add(sh("-5,-5! 50,-5! 46,6 40,13 30,15 18,18 10,26 -5,34!", dg), fan(16, 8, 38, -95, -20, 15, gr, 3, 1), fan(10, 6, 44, -110, -62, 12, dg, 3, 2), fan(30, 8, 30, -100, -10, 13, gr, 2.6, 3), fan(38, 6, 20, -60, 20, 9, dg, 2.6, 5))
    k.add(fan(2, 152, 58, 18, 92, 24, gr, 4, 4), fan(4, 150, 44, 10, 88, 20, dg, 3.6, 5), fan(48, 156, 34, 30, 150, 18, gr, 3.4, 6), fan(300, 152, 60, 92, 164, 24, gr, 4, 7), fan(300, 150, 44, 92, 172, 20, dg, 3.6, 8), fan(252, 156, 32, 30, 150, 17, gr, 3.4, 9))
    k.add(st("13,142 16,137 17,141 20,137 21,142 25,136 26,141 30,138", "#dfe6d2", .6))
    frame(k, None, hd=False, n=dict(x0=120), box="#1f1a18", boxink="#d86a35")
    k.add(spread(74, 228, 33, "FLORIDA", 17.8, "#f4f1ec", "Eurostile,'Helvetica Neue',Arial,sans-serif", "700", 1.5))
    k.over(lab(149, 138.6, "EXPLORE OFF-ROAD", 10.6, INK, 107, "Futura,'Arial Black','Helvetica Neue',sans-serif", "800"))


# ---------------------------------------------------------------- 61 aquaculture

def flared(x0, x1, y, body, size, fill, edge, swell=.28, drop=0, sw=1.6, small=False, family=OLDSERIF):
    """Showy tropical lettering: heavy serif capitals that swell towards both
    ends of the word, filled with the given paint over a dark edge."""
    m, sizes = len(body), []
    for i in range(m):
        t = abs(2 * i / (m - 1) - 1)
        sizes.append(size * (1 + swell * t * t))
    ws = [width(c, s) if c != " " else s * .4 for c, s in zip(body, sizes)]
    f, x, back, front = (x1 - x0) / sum(ws), x0, "", ""
    for i, (c, s, w) in enumerate(zip(body, sizes, ws)):
        t = abs(2 * i / (m - 1) - 1)
        if c != " ":
            a = dict(w=round(w * f * .96, 1), family=family, weight="900")
            xx, yy = round(x + w * f / 2, 1), round(y + drop * t * t, 1)
            back += lab(xx, yy, c, round(s, 1), edge, stroke=edge, sw=sw, **a)
            front += lab(xx, yy, c, round(s, 1), fill, **a)
        x += w * f
    return back + front


def hot(k):
    return k.lin([(0, "#f7ec3c"), (.45, "#f6cf35"), (1, "#ef8a2a")])


def clownfish():
    """Two clownfish turning over an anemone; on the plate's own coordinates."""
    o, d, w, hi = "#e8502a", "#26201f", "#eef4f6", "#f6913c"
    out = sh("134,62 131,54 132,44 135,37 139,35.4 144,39 147,46 146.4,54 142,61! 138,60.6!", o, stroke=d, sw=1) + "".join(st(s, hi, .8) for s in ("137,58 135,48 137,40", "139,58 139.6,47 140,39", "141,58 143.6,50 143.6,43"))
    out += sh("151,65 152,58 157,50 158,44 161.6,43 165,48 167,56 165,66!", o, stroke=d, sw=1) + "".join(st(s, hi, .8) for s in ("154,62 158,54 160,46", "158,62 161.6,54 162,47", "161.6,62 164.4,56"))
    out += sh("171,70 173,63 178,59.6 183,62 185,69 183,75 178,77.4 173,75!", o, stroke=d, sw=1) + "".join(st(s, hi, .8) for s in ("174,69 180,63", "175,71 183,69", "175,73 181,75"))
    # the body, curling from the tail stock down to the head
    out += sh("129,70 136,65 146,64 156,63 165,65 171,72 172,82 168,92 160,102 154,113 147,113 146,104 143,96 138,90 133,84 130,78", o, stroke=d, sw=1.1)
    out += sh("162,64.4 168,67 172,74 171.4,84 166,95 161,101! 164,90 166,80 164.6,72", w, stroke=d, sw=.9) + sh("125,68 131,65 134,70 133,79 129,86 125,84! 128,77", w, stroke=d, sw=.9)
    out += sh("114.6,78 117,71 122,69.4 127,73 128,79 125.6,85 120,86.6 115.8,84", o, stroke=d, sw=1) + "".join(st(s, hi, .8) for s in ("126,78 119,73", "126,79 117,79", "125,81 119,84"))
    out += st("140,70 150,69 158,73", hi, 1.2) + st("146,78 154,82 158,88", hi, 1) + sh("140,77 143,72.6 147,72 147.6,74.6 144,77.6 140.6,79", w, stroke=d, sw=.8)
    # second fish behind the anemone
    out += sh("154,112 155,101 160,93 168,88 176,87.4 180.6,91 178,99 174,106 173,114!", o, stroke=d, sw=1) + sh("160,112 161,102 165,95 169,94 167,102 167,112!", w, stroke=d, sw=.7) + st("171,92 176,91", hi, 1) + st("170,100 175,95", hi, 1)
    # the head
    out += sh("130,90 137,86.4 145,88 150,95 150.6,104 147,113 139,114 143,104 141,96 136,92", w, stroke=d, sw=1)
    out += sh("121,103 123,96 128,91 134,90.6 140,96 141.6,104 138,112 131,114 125,111", o, stroke=d, sw=1.1) + sh("126,95 131,92.6 136,95 131,96.6", hi, opacity=.8)
    return out + circle(134.6, 100, 2.4, d) + circle(134.6, 100, 1.6, "#c98a3a") + circle(134.6, 100, 1, "#0c0a0a") + circle(134, 99.4, .4, WHITE) + st("121.4,106 125,107.6 129,106.6", d, .8)


def tentacles(x0, x1, y, h, cols, n, seed=1):
    """An anemone: a thick mat of waving, round-tipped arms."""
    rnd, out = random.Random(seed), ""
    for i in range(n):
        x, t, b = rnd.uniform(x0, x1), h * rnd.uniform(.5, 1), rnd.uniform(-5, 5)
        out += path(f"M{x:.1f} {y}C{x + b * .2:.1f} {y - t * .4:.1f} {x + b * 1.3:.1f} {y - t * .6:.1f} {x + b:.1f} {y - t:.1f}", "none", stroke=cols[i % len(cols)], sw=1.8, cap="round")
    return out


@fl("Aquaculture")
def aquaculture(k):
    k.face = k.lin([(0, "#2f9fdc"), (.5, "#4fafe0"), (1, "#8fcdea")])
    k.add(rays(k, 150, -28, ((38, 4), (52, 4), (68, 4.4), (84, 3), (100, 4), (116, 4), (130, 4.4), (145, 3)), "#e6f6fb", .75, 220))
    k.add(clownfish(), tentacles(96, 206, 127, 20, ("#4fb9c4", "#8fd6da", "#2f96a8", "#c3ebe8"), 110, 3), tentacles(170, 186, 122, 24, ("#4fb9c4", "#8fd6da", "#d6f0ee"), 18, 5))
    frame(k, None, slot=GREY, split=True, hd=False)
    k.add(flared(80, 222, 27.4, "FLORIDA", 20, hot(k), "#2b2419", .34, 3))
    k.over(flared(82, 221, 140.6, "AQUACULTURE", 15.6, k.lin([(0, "#f6c22f"), (.6, "#f0932b"), (1, "#e8652a")]), "#2b2419", .3, 0, 1.4))


# ---------------------------------------------------------------- 62 tarpon close up

@fl("Bonefish & Tarpon Trust")
def bonefish_tarpon(k):
    nv, bl = "#1a1f78", "#2b58b8"
    k.face = "#8f9fcf"
    # cheek and gill plate washes
    k.add(full(k.lin([(0, "#a9b3cf"), (.4, "#b3b7d8"), (.7, "#8fa5d6"), (1, "#5a78c0")])))
    k.add(sh("70,40 110,40 160,60 200,58 214,86 190,110 150,122 110,100 84,72", "#a4c1d2", opacity=.8), sh("150,70 190,64 230,80 246,110 210,128 170,120", "#a79fd4", opacity=.75), sh("180,40 230,34 262,56 258,92 236,80 210,56", "#c9cbe0", opacity=.9), sh("104,78 140,76 166,96 158,112 128,108", "#7fb0c4", opacity=.7))
    # dark crown with its gold flash
    k.add(sh("-5,-5! 262,-5! 262,8! 246,22 220,34 196,38 172,32 150,30 128,33 104,30 88,20 70,6 40,2 -5,10!", "#2c2411"), sh("150,18 176,10 206,8 236,8 240,18 218,32 196,37 174,31", k.rad([(0, "#e8b34a"), (.6, "#a87424"), (1, "#5a3c14")])), sh("84,8 120,10 146,6 140,20 118,28 100,24", "#7a5a1e", opacity=.8), st("120,4 150,12 190,4", "#c98f34", 1.2, opacity=.7))
    # lower jaw and throat
    k.add(sh("-5,20! 10,34 30,56 56,82 84,110 98,130 100,155! -5,155!", bl), sh("-5,46 20,70 50,96 80,122 70,128 40,108 10,86 -5,78", "#6f8fd0"), sh("4,60 24,72 46,92 40,98 18,84", "#a9c3e2", opacity=.8), sh("20,84 50,104 70,124 50,120 24,102", "#1f46a8", opacity=.9))
    k.add(sh("-5,82! 20,100 46,116 76,130 110,142 100,155! 60,155! 24,130 -5,112!", "#58b06a"), sh("-5,92! 24,112 56,128 90,142 70,146 30,126 -5,106!", "#b7cf3c"), sh("-5,112! 24,132 56,148 50,155! -5,155!", "#2f8ec0"), sh("-5,126! 20,140 36,155! -5,155!", nv))
    for d in ("-5,78 20,96 50,114 84,130 120,144", "-5,112 24,132 60,150", "-5,40 20,66 50,94 80,122 92,134"):
        k.add(st(d, nv, 2.2))
    # the long upper jaw plate
    k.add(sh("2,24 14,40 30,54 56,62 80,80 100,104 104,110! 92,124! 84,116 60,92 34,72 12,54 0,38", "#d3d4e4", stroke=nv, sw=2.2), sh("14,46 34,60 54,68 60,76 40,68 20,56", "#7fd0a8"), sh("62,76 84,94 98,108 92,116 76,98 60,84", "#c8c4cf"), sh("92,106 100,104 104,110 98,117 94,114", "#c9a24a"))
    k.add(st("6,38 26,58 52,74 76,98 92,118", "#4f7fc4", 1), st("50,62 74,78 98,100", nv, 2.4))
    # eye
    k.add(ellipse(43, 24, 38, 31, "#e2e2ee", rotate=16), ellipse(43, 24, 34, 28, "#c5c4de", rotate=16), ellipse(42, 23.6, 30, 27, nv), ellipse(41.6, 24, 27.4, 25, "#7a5a22"), ellipse(41.4, 24.4, 24, 22.6, "#c08a30"))
    k.add(sh("18,28 26,40 40,46 56,42 65,30 58,34 41,40 26,34", "#5c8a4a"), sh("20,14 30,6 44,3 56,8 46,8 32,12 24,20", "#f0c45a"), sh("60,14 65,24 62,34 58,30 59,20", "#6a4a1c"), *(line(41 + 17 * math.cos(a / 9), 24 + 16 * math.sin(a / 9), 41 + 23 * math.cos(a / 9), 24 + 21.6 * math.sin(a / 9), "#6a4a16", .5, .6) for a in range(0, 57, 2)))
    k.add(ellipse(41, 24.6, 15.6, 15, "#9fd6b0"), ellipse(41, 24.6, 14, 13.6, "#1c1f7a"), sh("28,26 40,29 54,26 52,34 41,38 31,34", "#0f1024"), circle(41, 19.6, 1, "#dfe6ff"), st("30,16 41,12 52,17", "#3c44b8", 1.4))
    k.add(sh("72,32 84,24 92,28 96,40 88,50 76,56 82,44", "#ecebf4", opacity=.9), st("86,22 98,42 92,54 74,60", "#5a6ab0", 1), st("80,60 104,56 124,66 150,60", nv, 1, opacity=.7))
    # brushwork: long strokes that follow the plates of the head
    rnd = random.Random(8)
    for c, n_, sw, o in (("#2b46a8", 60, 1.5, .5), ("#4fa0c0", 40, 2.4, .45), ("#e6e6f4", 34, 1.6, .55), ("#6a58b8", 34, 2.6, .35), ("#1a1f78", 26, .8, .7)):
        for _ in range(n_):
            x, y = rnd.uniform(80, 244), rnd.uniform(40, 122)
            a = math.atan2(y - 10, 260 - x) * .7 + rnd.uniform(-.35, .35)
            t = rnd.uniform(7, 24)
            ex, ey = x + t * math.cos(a), y + t * math.sin(a) * (1 if x < 150 else -1)
            if y < 52 and x > 100:
                continue
            k.add(st(f"{x:.1f},{y:.1f} {(x + ex) / 2 + rnd.uniform(-2, 2):.1f},{(y + ey) / 2 + rnd.uniform(-2.5, 2.5):.1f} {ex:.1f},{ey:.1f}", c, sw, opacity=o))
    k.add(clip(k, "M84 44C120 56 200 48 252 30C262 70 246 110 206 128C160 138 124 128 102 116C104 100 96 70 84 44Z", rect(70, 30, 190, 100, k.rad([(0, "#20308c", .1), (.55, "#20308c", .22), (1, "#1a2478", .75)], .5, .42, .6))))
    # gill cover edges, then the body behind it
    k.add(sh("246,-5! 305,-5! 305,155! 150,155! 190,140 224,120 246,94 256,64 256,30", "#4a86c8"), sh("254,18 266,30 272,60 268,94 252,120 236,132 252,104 260,74 260,44", "#7fd08a"), sh("258,30 264,50 262,84 250,108 258,80", "#c9e0d8"), sh("100,122 130,118 160,126 200,128 226,116 210,134 170,146 120,138", "#7cc850"), sh("110,124 140,124 170,132 200,130 170,140 130,134", "#d0d83a"))
    for d, w_ in (("246,-5 256,24 257,60 248,92 226,118 194,132 160,132 128,122 104,118", 2.6), ("258,14 272,34 276,64 270,98 250,126 220,142 180,150", 2), ("262,-5 268,16 282,22", 1.6)):
        k.add(st(d, nv, w_))
    k.add(st("104,118 130,136 170,146 214,136", nv, 1.6), st("112,112 124,100 130,86", nv, .9, opacity=.7), st("210,40 226,62 232,92 220,116", "#5a6ab0", 1, opacity=.8), *(st(d, "#4a5ab0", .6, opacity=.6) for d in ("112,64 128,70 142,68", "150,84 160,78 176,80", "190,70 198,84 196,98", "206,50 214,60", "134,50 150,54 168,48", "236,44 242,60 238,80", "140,96 152,92 160,100")))
    sc = ""
    for r in range(11):
        for c in range(4):
            x, y = 279 + c * 11 + (5.5 if r % 2 else 0) - (2 if r < 3 else 0), 8 + r * 12.4
            sc += path(f"M{x - 6:.1f} {y - 6:.1f}Q{x - 7.6:.1f} {y + 6:.1f} {x:.1f} {y + 8:.1f}Q{x + 7.6:.1f} {y + 6:.1f} {x + 6:.1f} {y - 6:.1f}Z", ("#4f8cc8", "#7f8ad4", "#3f78c0", "#5aa8a0")[(r * 3 + c) % 4], stroke=nv, sw=1.3) + path(f"M{x - 2.6:.1f} {y - 3:.1f}L{x - 1.4:.1f} {y + 4:.1f}M{x + 2.4:.1f} {y - 3:.1f}L{x + 1.4:.1f} {y + 4:.1f}", "none", stroke="#e4ecf6", sw=.6, opacity=.7)
    k.add(clip(k, "M268 -5H305V155H232C262 136 280 104 282 66C283 40 276 20 268 10Z", rect(230, 0, 75, 150, "#2f5cb0"), sc), full("#141a60", opacity=.14), rect(0, 132, 300, 18, k.lin([(0, "#101648", 0), (1, "#101648", .85)])))
    frame(k, None, hd=dict(size=24, w=126, y=26, x=140), head="#eef0f2", n=dict(x0=107), box="#f1f2f0", boxink="#1c1c1c", x=254, y=14, tops=(42, 238), bottoms=(42, 238))
    k.over(lab(140, 141, "Bonefish & Tarpon Trust", 14, "#eef0f4", 172, GILL, "500"), st("258,139 261,136 262,141 266,137 268,140 273,137 276,140 281,137 285,139", "#d8c86a", .6))


# ---------------------------------------------------------------- 63 redfish tail

def arched(cx, y, body, size, fill, edge, sw, w, rise, family=SANS, weight="800"):
    """Lettering along a shallow arch, each letter turned to it."""
    ws = [width(c, size) for c in body]
    f, x, back, front = w / sum(ws), cx - w / 2, "", ""
    for c, cw in zip(body, ws):
        xx = x + cw * f / 2
        t = (xx - cx) / (w / 2)
        yy, a = y + rise * t * t, math.degrees(math.atan(4 * rise * t / w))
        kw = dict(w=round(cw * f * .97, 1), family=family, weight=weight)
        back += g(lab(0, 0, c, size, edge, stroke=edge, sw=sw, **kw), round(xx, 1), round(yy, 1), rotate=round(a, 1))
        front += g(lab(0, 0, c, size, fill, **kw), round(xx, 1), round(yy, 1), rotate=round(a, 1))
        x += cw * f
    return back + front


@fl("Conserve Florida's Fisheries")
def fisheries(k):
    k.face = k.lin([(0, "#6f6a2c"), (.2, "#7d7232"), (.38, "#6a4f28"), (.5, "#b0875a"), (.6, "#b98a60"), (.68, "#6f8092"), (.78, "#2f6d96"), (1, "#1c5580")])
    for c, n_, y0, y1, h, sd in (("#4c4f1c", 150, 20, 40, 16, 1), ("#97933f", 170, 10, 34, 14, 2), ("#c0b35a", 90, 8, 30, 11, 3), ("#3a3514", 80, 34, 46, 14, 4), ("#8a5a2c", 90, 2, 40, 9, 5)):
        d = ""
        r2 = random.Random(sd)
        for _ in range(n_):
            x, y, a, t = r2.uniform(-4, 304), r2.uniform(y0, y1), math.radians(r2.uniform(30, 150)), r2.uniform(.5, 1) * h
            ex, ey = x + t * math.cos(a), y - t * math.sin(a)
            d += f"M{x:.1f} {y:.1f}Q{(x + ex) / 2 + 2:.1f} {(y + ey) / 2 - 1:.1f} {ex:.1f} {ey:.1f}Q{(x + ex) / 2 - 1:.1f} {(y + ey) / 2 + 1:.1f} {x:.1f} {y:.1f}Z"
        k.add(path(d, c, opacity=.85))
    # pale stems and their blurred reflections
    k.add(full("#2f2412", 42, 14, opacity=.35), blades(0, 300, 56, 24, "#efe6d2", 170, 6, 1.7, 9, 6, .85), g(blades(0, 300, 0, 18, "#d9c7a6", 120, 7, 1.8, 7, 2, .5), 0, 52, 1, sy=-1), full(k.lin([(0, "#b98a60", 0), (.5, "#b98a60", .7), (1, "#a5845f", 0)]), 58, 30))
    for i, (rx, ry) in enumerate(((44, 5), (58, 9), (73, 13.5), (90, 19), (110, 25), (134, 32))):
        k.add(ellipse(150, 94, rx, ry, "none").replace("/>", f' stroke="#cfe2ea" stroke-width="{1.5 - i * .15:.2f}" opacity="{.85 - i * .11:.2f}"/>'))
    k.add(full(k.lin([(0, "#2f6d96", 0), (.6, "#4f7a98", .55), (1, "#2f6d96", 0)]), 74, 30))
    k.add(sh("140,92 172,92 168,104 166,114 158,125 150,122 146,112 143,102", k.lin([(0, "#d0744a", .9), (1, "#d99a86", .1)])), glint(134, 176, 95, 122, 16, "#8fb4c6", 3, 10, 26, 1, .6))
    tail = "149,40! 156,50 164,62 172,74 180,86 183,90.6! 160,92 138,92.4 117,91! 126,86 136,78 144,68 148.6,56"
    k.add(sh(tail, k.lin([(0, "#e8821f"), (.5, "#e06a1c"), (1, "#c4481a")]), stroke="#4a1c0c", sw=1.1))
    k.add(clip(k, sp(tail), *(st(d, "#f8c06a", 1.1, opacity=.8) for d in ("150,46 152,66 150,82", "152,50 158,70 160,84", "154,52 166,74 172,86", "148,66 142,80 130,90", "149,72 146,84 140,91")), *(st(d, "#8a2c10", .8, opacity=.75) for d in ("149,44 149,64 140,80 124,90", "151,50 154,70 153,90", "153,52 162,74 166,90", "150,70 140,84 128,91", "147,62 138,78 120,90", "151,72 148,90", "156,60 168,80 176,90"))))
    k.add(st("152,46 162,61 172,76 180,88", "#fbe6c0", 1), circle(169, 85, 5, "#f3d9a4"), circle(169, 85, 4.2, "#1c100b"), circle(168.6, 85, 1.4, "#e88a3a"), st("117,91.4 150,93 183,91", "#e9f3f5", 1))
    frame(k, None, slot=WHITE, split=True, hd=False)
    k.add(arched(151, 26, "FLORIDA", 21, "#f4f5f2", "#1d1a10", 2.2, 116, 3.4))
    k.over(outlined(150, 141, "CONSERVE FLORIDA’S FISHERIES", 13, "#d8482a", "#2a0f0a", 1.4, 158, family="'Trajan Pro',Optima,Georgia,serif", weight="800"))


# ---------------------------------------------------------------- 64 horse on the beach

def beach_horse(ink="#2b2522", edge="#c98a4a"):
    """A horse in silhouette on the sand, head up and turned to the right."""
    out = sh("30,72 24,80 22,92 17,102 13,108! 18,106 16,113! 21,108 22,116! 26,107 29,98 33,88", ink)
    out += sh("28,74 32,68.4 40,65.6 50,66.6 58,65 62,58 66,51 72,46 77,43.4 79,41 80.4,44 82.6,41.6 83.6,45.4 88,49 92,55 95,60 94.6,64 91,64.6 87.6,62 82,60.6 79,62.6 78.6,70 79.6,78 78,88 73,94 62,96.6 50,96 42,95 36,92 30,86", ink)
    legs = ("33,86 40,94 40,103 36,110 36,117 32,125 31,133 34,139! 25,139! 27,131 27,120 29,112 29,102 28,94", "44,90 48,97 44,103 41,110 42,120 39,128 39,135 41,140! 33,140! 35,130 36,120 36.6,110 38,100", "56,92 66,92 67,104 68,113 67,122 63,131 63,139! 55,139! 58,130 62,121 62.6,112 60,104", "70,88 78,88 76,100 74,108 75,116 72,124 71,132 74,139! 64,139! 67,130 69,122 69.6,114 69,104")
    out += "".join(sh(d, ink) for d in legs)
    return out + st("79.4,63 79.4,74 80,80 77,91 75.4,104 75.6,115", edge, .8, opacity=.9) + st("66.6,98 68,112 66.6,122", edge, .7, opacity=.9) + st("41,101 37.4,112 37,121", edge, .7, opacity=.8) + st("93,57.6 95,61", edge, .6) + st("70,50 66,57 63,64", "#4a413c", .8)


@fl("Discover Florida's Horses")
def discover_horses(k):
    k.face = k.lin([(0, "#efae50"), (.42, "#f4bd72"), (.43, "#f4bd72")])
    k.add(path("M178 64A28 28 0 0 1 232 64Z", "#f2a53c"))
    b, p = "#1c5bae", "#cfe3f2"
    k.add(full(p, 63.6, 87), full(b, 63.6, 13.6))
    k.add(sh("0,76 30,78 60,80 100,78 150,83 220,79 300,81! 300,88 250,84 200,89 150,86 110,90 60,86 0,88!", b), sh("-5,92 40,95 80,92 120,97 170,93 210,98 260,95 305,99! 305,102! 260,101 200,102 150,98 110,101 60,97 -5,98!", b, opacity=.9))
    k.add(sh("90,88 140,90 170,96 230,91 305,94! 305,99! 250,97 190,101 140,96 100,95", "#f3f7fa"), sh("-5,80! 40,82 70,81 -5,85!", "#f3f7fa"), sh("180,70 230,68 300,72! 300,76! 240,74", "#dbe9f4"), sh("-5,102! 60,100 130,104 190,103 250,107 305,104! 305,112! 200,112 100,111 -5,113!", "#f3f7fa"))
    k.add(sh("-5,113! 60,112 120,115 200,113 305,115! 305,117! 200,116 110,118 -5,116!", "#3f74b8"), full(k.lin([(0, "#e9f1f7"), (1, "#bcd8ee")]), 117.4, 33))
    k.add(beach_horse(), blades(9, 36, 146, 20, "#2b2522", 34, 3, 2, 10), blades(48, 74, 146, 12, "#2b2522", 16, 4, 1.8, 7))
    k.add(bird(28, 19, .9, "#3a2f28"), bird(232, 30, .85, "#3a2f28", -1), bird(280, 48, .55, "#3a2f28"))
    frame(k, None, slot=GREY, hd=False, num="#1f1b1b", n=dict(x0=119))
    k.add(outlined(148, 28, "FLORIDA", 23.6, "#dde5ea", "#2f3a42", 1.8, 116))
    k.over(lab(151, 139, "Discover Florida’s Horses", 15.4, "#2c62ae", 161, "'Arial Narrow',Arial,sans-serif", "700"))
