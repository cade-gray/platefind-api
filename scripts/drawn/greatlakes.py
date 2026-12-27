"""Helpers shared by the Great Lakes states' modules (il*, ind*, mi*, wi*): state
outlines, spread plate numbers, lettered rings, small emblems and block letters."""

import dies
import insignia as ins
import medals
from kit import SANS, circle, g, line, path, rect, star
from lettering import lab

INK, WHITE = "#17171b", "#ffffff"
WIDE = "'Arial Black','Helvetica Neue',Arial,sans-serif"
NARROW = "'Arial Narrow','Helvetica Neue',Arial,sans-serif"
HAND = "'Bradley Hand','Marker Felt','Comic Sans MS',cursive"
SCRIPT = "'Snell Roundhand','Apple Chancery',cursive"

# outlines as (longitude, latitude) turning points
_GEO = {
    "Iowa": [(-96.45, 43.5), (-91.22, 43.5), (-91.2, 43.1), (-91.1, 42.7), (-90.64, 42.51), (-90.15, 42.1), (-90.2, 41.8), (-90.4, 41.55), (-91.1, 41.3), (-90.95, 41.05), (-91.1, 40.7), (-91.4, 40.38), (-91.73, 40.61),
             (-95.77, 40.59), (-95.85, 41.0), (-95.93, 41.4), (-96.1, 41.75), (-96.27, 42.1), (-96.45, 42.49), (-96.6, 42.7), (-96.45, 43.1), (-96.55, 43.35)],
    "Indiana": [(-87.53, 41.71), (-87.2, 41.63), (-86.82, 41.76), (-84.81, 41.76), (-84.82, 39.1), (-84.9, 38.92), (-84.82, 38.79), (-85.1, 38.69), (-85.42, 38.73), (-85.43, 38.53), (-85.65, 38.33), (-85.83, 38.27),
                (-85.9, 38), (-86.05, 37.96), (-86.3, 38.15), (-86.5, 37.93), (-86.65, 37.84), (-86.82, 37.98), (-87.05, 37.9), (-87.13, 37.79), (-87.6, 37.95), (-87.9, 37.9), (-88.03, 37.8), (-87.98, 38.05),
                (-87.97, 38.24), (-87.75, 38.4), (-87.53, 38.68), (-87.5, 38.86), (-87.65, 39.13), (-87.53, 39.35)],
    "Illinois": [(-90.64, 42.51), (-87.8, 42.49), (-87.83, 42.3), (-87.6, 41.85), (-87.53, 41.71), (-87.53, 39.35), (-87.65, 39.13), (-87.5, 38.86), (-87.53, 38.68), (-87.75, 38.4), (-87.97, 38.24), (-87.98, 38.05),
                 (-88.03, 37.8), (-88.07, 37.5), (-88.45, 37.4), (-88.5, 37.1), (-88.9, 37.2), (-89.15, 37), (-89.35, 37.1), (-89.5, 37.3), (-89.5, 37.55), (-89.8, 37.88), (-90.2, 38.1), (-90.36, 38.25), (-90.18, 38.65),
                 (-90.15, 38.78), (-90.5, 38.95), (-90.7, 39), (-90.73, 39.25), (-91.1, 39.55), (-91.4, 39.9), (-91.42, 40.38), (-91.1, 40.7), (-91.1, 40.85), (-90.95, 41.1), (-91.05, 41.25), (-90.65, 41.46),
                 (-90.3, 41.75), (-90.15, 41.95), (-90.15, 42.12), (-90.42, 42.32)],
    "Wisconsin": [(-92.02, 46.71), (-91.5, 46.76), (-90.85, 46.95), (-90.75, 46.65), (-90.42, 46.57), (-89.1, 46.13), (-88.1, 45.92), (-87.8, 45.35), (-87.65, 45.1), (-88, 44.55), (-87.4, 44.9), (-87.05, 45.28), (-87.5, 44.5),
                  (-87.7, 43.7), (-87.9, 43.1), (-87.8, 42.49), (-90.64, 42.51), (-91.07, 42.75), (-91.15, 43), (-91.22, 43.5), (-91.3, 43.85), (-91.9, 44.3), (-92.8, 44.75), (-92.75, 45.1), (-92.88, 45.6),
                  (-92.3, 46.1), (-92.29, 46.66)],
    "Lower Michigan": [(-86.82, 41.76), (-84.81, 41.76), (-84.81, 41.7), (-83.45, 41.73), (-83.15, 42.05), (-83.1, 42.25), (-82.5, 42.6), (-82.42, 43), (-82.6, 43.85), (-82.95, 44.07), (-83.4, 43.9), (-83.9, 43.65),
                       (-83.3, 44.3), (-83.3, 45), (-83.5, 45.35), (-84.2, 45.63), (-84.75, 45.78), (-85.1, 45.4), (-85.4, 45.2), (-85.6, 44.8), (-85.8, 45), (-86.2, 44.7), (-86.25, 44.2), (-86.5, 43.95), (-86.5, 43.6),
                       (-86.2, 42.9), (-86.25, 42.4), (-86.6, 42)],
    "Upper Michigan": [(-90.42, 46.57), (-89.8, 46.8), (-89, 46.98), (-88.4, 47.4), (-87.8, 47.45), (-88.4, 47), (-88.45, 46.8), (-87.6, 46.85), (-87.4, 46.5), (-86.6, 46.47), (-86, 46.67), (-85, 46.75), (-84.9, 46.48),
                       (-84.35, 46.5), (-84.1, 46.2), (-83.9, 46), (-84.7, 45.95), (-85.5, 46.08), (-86.3, 45.95), (-86.7, 45.7), (-87, 45.8), (-87.3, 45.55), (-87.65, 45.1), (-87.8, 45.35), (-88.1, 45.92), (-89.1, 46.13)],
}
_PARTS = {"Michigan": ("Lower Michigan", "Upper Michigan")}


def outline(name, cx, cy, h, fill, **kw):
    """A state's outline, h tall, its box centred at (cx, cy)."""
    rings = [[(x * .745, -y) for x, y in _GEO[p]] for p in _PARTS.get(name, (name,))]
    xs, ys = [x for r in rings for x, _ in r], [y for r in rings for _, y in r]
    s = h / (max(ys) - min(ys))
    mx, my = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
    d = "".join("M" + "L".join(f"{cx + (x - mx) * s:.1f} {cy + (y - my) * s:.1f}" for x, y in r) + "Z" for r in rings)
    return path(d, fill, join="round", **kw)


def spread(k, chars, x0, x1, y=42, h=62, s=7.4, fill=INK, ratio=.68, gap=.42, edge=None, edge_w=1.2):
    """The plate number from x0 to x1; a space takes `gap` of a place."""
    units = sum(gap if c == " " else 1 for c in chars) - 1 + ratio
    p = (x1 - x0) / units
    x, out = x0, ""
    for part in chars.split(" "):
        out += dies.run(part, round(x, 2), y, round(p * ratio, 2), h, s, round(p, 2), fill, edge=edge, edge_w=edge_w) if part else ""
        x += p * (len(part) + gap)
    k.over(out)


def ring(cx, cy, r, band, field, ink, top="", bottom="", inner=None, size=None, body="", rim=None, spans=(None, None), family=SANS, weight="700", sw=1):
    """A lettered seal: a coloured band with words round it, and `body` drawn about its middle."""
    inner = inner or r * .7
    size = size or r * .2
    mid = (r + inner) / 2
    o = circle(0, 0, r, band, stroke=rim, sw=sw if rim else None) + circle(0, 0, inner, field, stroke=rim, sw=sw * .7 if rim else None)
    step = size * 62 / mid                                  # degrees a letter takes at this size
    for words, at, low in ((top, 0, False), (bottom, 180, True)):
        if words:
            span = spans[1 if low else 0] or min(165 if bottom else 320, step * len(words))
            o += ins.arc_text(words, mid - size * .36, at, size, ink, span=span, family=family, weight=weight, inside=low)
    return g(o + body, cx, cy)


def rows(cx, *lines_, fill=INK, family=SANS, weight="700", **kw):
    """Stacked lines of small lettering: (text, baseline, size, width[, colour])."""
    return "".join(lab(cx, t[1], t[0], t[2], t[4] if len(t) > 4 else fill, t[3], family, weight, **kw) for t in lines_)


def recycle(cx, cy, c=WHITE, s=1.0):
    """The three-arrow recycling mark the sheeting carries, about 12 across."""
    arm = line(-3.2, 3.3, 1.6, 3.3, c, 2, cap="butt") + path("M1.4 .8L5 3.3L1.4 5.8Z", c)
    return g("".join(g(arm, rotate=a) for a in (0, 120, 240)), cx, cy, s)


def seal(kind, cx, cy, r):
    return ins.seal(kind, cx, cy, r)


def medal(name, x, y, s=1, **kw):
    return medals.medal(name, x, y, s, **kw)


def ribbon(cx, cy, h, c, dk, hi=None, rotate=None):
    """An awareness ribbon, h tall."""
    import newengland
    return g(newengland.put(newengland.ribbon(c, dk, hi), (-19, -38, 38, 76), 0, 0, h=h), cx, cy, rotate=rotate)


def shield(cx, cy, w, h, fill, edge=None, sw=1.6, body=""):
    """A pointed heater shield; `body` is drawn about its middle."""
    a, b = w / 2, h / 2
    return g(path(f"M{-a} {-b * .86}C{-a * .5} {-b * .8} {-a * .2} {-b * .9} 0 {-b}C{a * .2} {-b * .9} {a * .5} {-b * .8} {a} {-b * .86}V{b * .1}C{a} {b * .55} {a * .5} {b * .82} 0 {b}C{-a * .5} {b * .82} {-a} {b * .55} {-a} {b * .1}Z",
                  fill, stroke=edge, sw=sw if edge else None, join="round") + body, cx, cy)


def flame(cx, cy, h, c="#f2a51c", c2=None):
    """A torch flame, h tall."""
    o = path("M0 10C-8 10 -9 1 -5 -5C-4 -1 -2 -2 -2 -5C-3 -10 1 -15 4 -18C3 -12 9 -8 8 0C8 6 5 10 0 10Z", c)
    if c2:
        o += path("M0 9C-4 9 -4 4 -1 0C0 -2 1 -5 2 -7C2 -3 5 -1 4 4C4 7 2 9 0 9Z", c2)
    return g(o, cx, cy + h * .14, round(h / 28, 3))


def cardinal_head(red="#c8202e", dk="#17171b", beak="#ffffff"):
    """A crested redbird's head facing right, 62 wide and 78 tall, centred."""
    return (path("M-26 -30L-10 -38L-14 -26L4 -34L-2 -18L12 -20C20 -10 22 0 21 10C22 22 8 36 -16 38C-14 28 -22 24 -24 14C-30 0 -30 -16 -26 -30Z", red, stroke=dk, sw=2.6, join="round") +
            path("M-22 -26L-6 -12M-14 -24L4 -8M-26 -12L-8 0", "none", stroke=dk, sw=2.2, cap="round") +
            path("M6 0L18 -4C26 2 31 8 32 14L14 14L10 22C4 20 2 8 6 0Z", dk) + path("M16 1L31 13L13 11Z", beak) + path("M13 15L25 16L14 23Z", beak) + path("M5 -8L14 -5L6 -3Z", beak))


def elephant_head(c="#8d9298", dk="#2a2c30", tusk="#f4efe2", hi="#b9bdc2"):
    """A mastodon's head from the front, curling tusks; 80 wide and 62 tall, centred."""
    ear = path("M10 -22C22 -30 36 -22 36 -6C36 8 26 14 16 8Z", c, stroke=dk, sw=2)
    t = path("M8 10C14 26 34 26 38 8C39 0 36 -4 34 -6C35 6 28 14 16 6Z", tusk, stroke=dk, sw=1.6)
    side = ear + t
    return (side + g(side, s=-1, sy=1) + path("M-16 -20C-10 -32 10 -32 16 -20C20 -8 15 4 10 10C9 20 12 26 4 31C-2 33 -8 28 -6 22C-4 24 0 24 -1 18C-2 12 -9 12 -11 8C-17 0 -20 -10 -16 -20Z", c, stroke=dk, sw=2) +
            path("M-8 -24C-4 -28 4 -28 8 -24M-4 2H5M-3 7H5M-2 12H5", "none", stroke=hi, sw=1.6, cap="round") + path("M-12 -8L-4 -5L-11 -3ZM12 -8L4 -5L11 -3Z", dk))


def leaf(c="#2f49a8"):
    """A lobed tree leaf with a stem, 60 wide and 62 tall, centred."""
    return path("M0 -30L6 -16L14 -20L12 -8L28 -14L24 -4L30 4L18 6L20 16L6 12L3 14L6 32H1L-1 14L-6 13L-20 16L-18 6L-30 4L-24 -4L-28 -14L-12 -8L-14 -20L-6 -16Z", c)


def car_front(c="#1f6f8f", glass="#ffffff"):
    """A small car seen head on, 40 wide and 30 tall, centred."""
    return (path("M-13 -14C-12 -16 12 -16 13 -14L17 -3C20 -2 20 0 20 2V10H-20V2C-20 0 -20 -2 -17 -3Z", c) + path("M-11 -11H11L14 -3H-14Z", glass) + rect(-19, 9, 8, 6, c, rx=1.6) + rect(11, 9, 8, 6, c, rx=1.6) +
            circle(-13, 4, 2.4, glass) + circle(13, 4, 2.4, glass) + rect(-7, 3, 14, 2.6, glass))


def stethoscope(c=INK, bell="#c8202e"):
    """A stethoscope, 52 wide and 74 tall, centred."""
    return (path("M-22 -34C-26 -14 -20 -4 -8 -2C4 -4 8 -16 4 -36M-8 -2C-14 14 -18 34 -2 36C12 36 8 18 18 14", "none", stroke=c, sw=3.2, cap="round") + circle(22, 14, 6.4, c) + circle(22, 14, 3.4, bell) +
            line(-24, -35, -18, -33, c, 4) + line(0, -36, 6, -37, c, 4))


def flag_stripes(x, y, w, h, red="#c8202e", blue="#2a3f8f", canton=.44, stars=True):
    """A flat US flag."""
    p = h / 13
    o = rect(x, y, w, h, WHITE) + "".join(rect(x, round(y + i * p, 2), w, round(p, 2), red) for i in range(0, 13, 2)) + rect(x, y, round(w * canton, 2), round(p * 7, 2), blue)
    if stars:
        o += "".join(star(round(x + w * canton * (c + .5) / 5, 1), round(y + p * 7 * (r + .5) / 4, 1), round(p * .6, 2), WHITE) for r in range(4) for c in range(5))
    return o
