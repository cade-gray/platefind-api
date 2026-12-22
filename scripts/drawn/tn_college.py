"""Tennessee's collegiate plates added in Dec 2026, drawn against the
Department of Revenue's plate gallery (tn.gov/revenue/title-and-registration/
license-plates/available-license-plates/collegiate-plates/). The first
fourteen Tennessee schools are in `tn.py`.

The serials use `die()`, a monoline copy of the state's tall, narrow plate
dies, and `span()` sets each line of lettering to the width it has on the
reference. School marks are lettering in the school's colours or a generic
picture (a boar, an eagle, a gator, a lion, a wildcat, a locomotive); no logo
is traced, and the man on the Lincoln Memorial plate is an anonymous
nineteenth-century portrait."""

import math

from kit import (BLOCK, BRUSH, CONDENSED, OLDSERIF, SANS, SCRIPT, SERIF, SLAB, circle, ellipse, esc, g, path, poly,
                 rect, text)
from tn import sm, tn

INK = "#111113"
GREY = "#a3abb5"
PALE = "#f1f3f8"
HUMANIST = "'Gill Sans',Optima,'Trebuchet MS','Helvetica Neue',Arial,sans-serif"


# ------------------------------------------------------------ plate dies
def _glyph(ch, x, y, w, h):
    """One plate-die character as centre-line path data in the box x, y, w, h."""
    l, r, t, b, c, m = x, x + w, y, y + h, x + w / 2, y + h / 2
    q = w * .9
    e = q / 3
    ring_top = f"M{l:.1f} {t + q:.1f}C{l:.1f} {t - e:.1f} {r:.1f} {t - e:.1f} {r:.1f} {t + q:.1f}"
    k = w * .5
    if ch in "0O":
        d = f"{ring_top}V{b - q:.1f}C{r:.1f} {b + e:.1f} {l:.1f} {b + e:.1f} {l:.1f} {b - q:.1f}Z"
    elif ch == "A":
        d = f"M{l:.1f} {b + .4:.1f}L{c - .9:.1f} {t:.1f}H{c + .9:.1f}L{r:.1f} {b + .4:.1f}M{l + w * .2:.1f} {b - h * .28:.1f}H{r - w * .2:.1f}"
    elif ch == "B":
        d = (f"M{l:.1f} {t:.1f}V{b:.1f}H{r - k:.1f}C{r + w * .16:.1f} {b:.1f} {r + w * .16:.1f} {m:.1f} {r - k:.1f} {m:.1f}"
             f"H{l:.1f}M{l:.1f} {t:.1f}H{r - k:.1f}C{r + w * .1:.1f} {t:.1f} {r + w * .1:.1f} {m:.1f} {r - k:.1f} {m:.1f}")
    elif ch in "CG":
        q = min(q, h * .32)
        e = q / 3
        d = (f"M{r:.1f} {t + q * 1.05:.1f}C{r:.1f} {t - e:.1f} {l:.1f} {t - e:.1f} {l:.1f} {t + q:.1f}V{b - q:.1f}"
             f"C{l:.1f} {b + e:.1f} {r:.1f} {b + e:.1f} {r:.1f} {b - q * 1.05:.1f}")
        if ch == "G":
            d += f"V{m + h * .06:.1f}H{c + w * .04:.1f}"
    elif ch == "F":
        d = f"M{r:.1f} {t:.1f}H{l:.1f}V{b + .4:.1f}M{l:.1f} {m:.1f}H{r - w * .14:.1f}"
    elif ch == "I":
        d = f"M{l:.1f} {t:.1f}H{r:.1f}M{l:.1f} {b:.1f}H{r:.1f}M{c:.1f} {t:.1f}V{b:.1f}"
    elif ch == "K":
        d = f"M{l:.1f} {t - .4:.1f}V{b + .4:.1f}M{r:.1f} {t - .2:.1f}L{l + .6:.1f} {m + h * .1:.1f}M{l + w * .36:.1f} {m - h * .04:.1f}L{r + .4:.1f} {b + .2:.1f}"
    elif ch == "L":
        d = f"M{l:.1f} {t:.1f}V{b:.1f}H{r:.1f}"
    elif ch == "M":
        d = f"M{l:.1f} {b + .4:.1f}V{t:.1f}L{c:.1f} {t + h * .56:.1f}L{r:.1f} {t:.1f}V{b + .4:.1f}"
    elif ch in "PR":
        d = (f"M{l:.1f} {b + .4:.1f}V{t:.1f}H{r - k:.1f}C{r + w * .16:.1f} {t:.1f} {r + w * .16:.1f} {m + h * .06:.1f} "
             f"{r - k:.1f} {m + h * .06:.1f}H{l:.1f}")
        if ch == "R":
            d += f"M{c:.1f} {m + h * .06:.1f}L{r:.1f} {b + .4:.1f}"
    elif ch == "S":
        q = min(w * .62, h * .28)
        e = q / 3
        d = (f"M{r:.1f} {t + q:.1f}C{r:.1f} {t - e:.1f} {l:.1f} {t - e:.1f} {l:.1f} {t + q:.1f}"
             f"C{l:.1f} {m + h * .06:.1f} {r:.1f} {m - h * .06:.1f} {r:.1f} {b - q:.1f}"
             f"C{r:.1f} {b + e:.1f} {l:.1f} {b + e:.1f} {l:.1f} {b - q:.1f}")
    elif ch == "T":
        d = f"M{l - .4:.1f} {t:.1f}H{r + .4:.1f}M{c:.1f} {t:.1f}V{b + .4:.1f}"
    elif ch == "U":
        q = min(q, h * .34)
        e = q / 3
        d = f"M{l:.1f} {t - .4:.1f}V{b - q:.1f}C{l:.1f} {b + e:.1f} {r:.1f} {b + e:.1f} {r:.1f} {b - q:.1f}V{t - .4:.1f}"
    elif ch == "V":
        d = f"M{l:.1f} {t - .4:.1f}L{c:.1f} {b - .8:.1f}L{r:.1f} {t - .4:.1f}"
    elif ch == "W":
        d = (f"M{l:.1f} {t - .4:.1f}L{l + w * .24:.1f} {b - 1:.1f}L{c:.1f} {t + h * .3:.1f}L{r - w * .24:.1f} {b - 1:.1f}"
             f"L{r:.1f} {t - .4:.1f}")
    else:
        raise KeyError(f"no plate die for {ch!r}")
    return d


def _struck(d, fill, sw):
    """Die strokes; the low miter limit keeps right angles square and blunts the points of A, M, V and W."""
    return f'<path d="{d}" fill="none" stroke="{fill}" stroke-width="{sw}" stroke-miterlimit="1.6"/>'


def die(k, chars, x0, x1, y0=43, y1=105, fill=INK, sw=6.5, gap=5):
    """Serial characters spread evenly from x0 to x1, y0 to y1 high."""
    pitch = (x1 - x0 + gap) / len(chars)
    d = "".join(_glyph(ch, x0 + i * pitch + sw / 2, y0 + sw / 2, pitch - gap - sw, y1 - y0 - sw)
                for i, ch in enumerate(chars))
    k.over(_struck(d, fill, sw))


def pair(k, letters, x0, x1, y0=43, y1=105, fill=INK, sw=5.4, gap=6.5):
    """Two letters one above the other, together as tall as the digits."""
    h = (y1 - y0 - gap) / 2
    d = "".join(_glyph(ch, x0 + sw / 2, y0 + i * (h + gap) + sw / 2, x1 - x0 - sw, h - sw)
                for i, ch in enumerate(letters))
    k.over(_struck(d, fill, sw))


# ------------------------------------------------------------ lettering
def span(x0, x1, y, body, size, fill, family=OLDSERIF, weight="400", style=None, small=None, stroke=None, sw=None,
         track=False):
    """A line of lettering set to run exactly from x0 to x1: squeezed or stretched, or with `track` spaced
    out letter by letter. `small` sets lower-case letters as
    small capitals at that share of the size."""
    if small:
        spans, last = "", None
        for ch in body:
            low = ch.islower()
            if low != last and ch != " ":
                spans += ("</tspan>" if last is not None else "") + f'<tspan font-size="{size * (small if low else 1):.1f}">'
                last = low
            spans += esc(ch.upper())
        inner = spans + "</tspan>"
    else:
        inner = esc(body)
    extra = f' font-style="{style}"' if style else ""
    fitting = "spacing" if track else "spacingAndGlyphs"
    if stroke:
        extra += f' stroke="{stroke}" stroke-width="{sw}" paint-order="stroke" stroke-linejoin="round"'
    return (f'<text x="{x0}" y="{y}" font-family="{family}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
            f'textLength="{x1 - x0:.1f}" lengthAdjust="{fitting}"{extra}>{inner}</text>')


_WIDE = {"I": .45, "J": .7, "M": 1.3, "W": 1.4, " ": .55, "-": .6, "•": .8, "1": .8}


def arc(cx, cy, rx, ry, body, a0, a1, size, fill, family=SANS, weight="700", inside=False):
    """Letters standing on an ellipse from angle a0 to a1 (degrees, clockwise from three o'clock).
    `inside` turns them over so they read along the bottom."""
    ws = [_WIDE.get(ch, 1) for ch in body]
    total, run, out = sum(ws), 0, ""
    for ch, w in zip(body, ws):
        a = math.radians(a0 + (a1 - a0) * (run + w / 2) / total)
        run += w
        x, y = cx + rx * math.cos(a), cy + ry * math.sin(a)
        turn = math.degrees(math.atan2(math.sin(a) / ry, math.cos(a) / rx)) + (-90 if inside else 90)
        if ch != " ":
            out += (f'<text transform="translate({x:.1f} {y:.1f}) rotate({turn:.0f})" font-family="{family}" '
                    f'font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="middle">{esc(ch)}</text>')
    return out


def boxes(color=GREY, tr=True, x0=17, x1=251, y0=12, y1=118):
    """The registration-decal boxes in the four corners, at the size Tennessee prints them."""
    spots = [(x0, y0), (x0, y1), (x1, y1)] + ([(x1, y0)] if tr else [])
    return "".join(rect(x, y, 32, 21, "none", rx=4, stroke=color, sw=.9) for x, y in spots)


def year(body, color=INK):
    """The issue-year sticker number printed in the top right box on some samples."""
    return rect(251, 12, 32, 21, "none", rx=4, stroke=color, sw=1) + text(267, 28.4, body, 17, color, "400", SANS)


def bands(k, top, bottom, color, color2=None):
    """A solid band behind the state name and another behind the school name."""
    k.add(rect(0, 0, 300, top, color), rect(0, bottom, 300, 150 - bottom, color2 or color))


def state(k, fill=INK, x0=71, x1=230, y=34, size=29, family=OLDSERIF, weight="400", style=None, sw=.5):
    k.add(span(x0, x1, y, "TENNESSEE", size, fill, family, weight, style, stroke=fill, sw=sw))


def shield(x, y, w, h, fill, stroke=None, sw=None):
    return path(f"M{x} {y}H{x + w}V{y + h * .52}C{x + w} {y + h * .8} {x + w * .7} {y + h * .92} {x + w / 2} {y + h}"
                f"C{x + w * .3} {y + h * .92} {x} {y + h * .8} {x} {y + h * .52}Z", fill, stroke=stroke, sw=sw)


def slab(ch, x, y, w, h, s):
    """Block slab-serif letters built from polygons: x, y top left, stem width s. Letters: I, U and T."""
    f = s * .55  # serif depth and overhang
    r, b, c = x + w, y + h, x + w / 2
    if ch == "I":
        return (f"M{x} {y}H{r}V{y + s * .8}H{c + s / 2}V{b - s * .8}H{r}V{b}H{x}V{b - s * .8}H{c - s / 2}V{y + s * .8}H{x}Z")
    if ch == "U":
        i, o = x + f, r - f
        return (f"M{x} {y}H{i + s + f}V{y + s * .8}H{i + s}V{b - s * 1.5}C{i + s} {b - s * .7} {o - s} {b - s * .7} {o - s} "
                f"{b - s * 1.5}V{y + s * .8}H{o - s - f}V{y}H{r}V{y + s * .8}H{o}V{b - s * 1.4}C{o} {b + s * .45} {i} "
                f"{b + s * .45} {i} {b - s * 1.4}V{y + s * .8}H{x}Z")
    if ch == "T":
        return (f"M{x} {y}H{r}V{y + s * 1.7}H{r - s * .7}V{y + s * .9}H{c + s / 2}V{b - s * .8}H{c + s / 2 + f}V{b}H{c - s / 2 - f}"
                f"V{b - s * .8}H{c - s / 2}V{y + s * .9}H{x + s * .7}V{y + s * 1.7}H{x}Z")
    raise KeyError(ch)


# ------------------------------------------------------------ pictures
def _boar():
    """A lean razorback at full gallop, facing left: long tapering snout, bristled ridge, legs gathered, tail streaming."""
    red, dk = "#d32a2f", "#4a0c10"
    near = sm([(0, 24, 1), (4, 19), (14, 13), (20, 5, 1), (24, 2, 1), (27, 9), (36, 7), (52, 4), (68, 5), (82, 9), (92, 15), (98, 21),
               (110, 12, 1), (104, 22), (98, 30), (104, 38), (116, 44, 1), (113, 48, 1), (98, 43), (86, 38), (72, 39), (54, 39), (42, 38),
               (30, 44), (16, 51, 1), (13, 47, 1), (26, 38), (24, 31), (14, 30), (5, 28)])
    far = (sm([(40, 34), (30, 42), (22, 48, 1), (20, 45, 1), (32, 34)]) + sm([(84, 34), (94, 42), (104, 50, 1), (100, 52, 1), (86, 42), (78, 36)]))
    ridge = "M28 8" + "".join(f"L{30 + i * 4:.0f} {1.6 + 3 * abs(math.sin(i * .9)) - (i * (16 - i)) * .05:.1f}L{32 + i * 4:.0f} {6 - (i * (16 - i)) * .04:.1f}" for i in range(15))
    out = path(far, "#8e1a20") + path(ridge + "L90 14Z", dk) + path(near, red, stroke=dk, sw=1.2, join="round")
    out += path("M3 24L10 23", "none", stroke=dk, sw=.9) + path("M12 26L16 22L15 28Z", "#ffffff") + circle(18, 15, 1.4, dk)
    out += path("M44 18C54 14 66 14 76 18M62 26C70 24 78 26 86 30", "none", stroke="#a81c22", sw=1.1, cap="round")
    return g(out, 8, 44, .8, 1.15)


def _eagle():
    """A bald eagle's head in profile, facing right, with a hooked beak and a ruff of white feathers."""
    navy = "#1b2a56"
    head = sm([(30, 100, 1), (24, 86), (22, 72), (26, 58), (36, 50), (50, 48), (62, 52), (72, 58), (86, 62, 1), (92, 70), (86, 78, 1), (76, 74),
               (68, 78), (64, 90), (60, 100, 1)])
    out = path(head, "#ffffff", stroke=navy, sw=2.2, join="round")
    out += path(sm([(66, 58), (80, 58), (90, 64), (93, 72, 1), (86, 76), (84, 70), (74, 68), (66, 66)]), "#f2b53a", stroke=navy, sw=1.4)
    out += path("M74 68L86 72", "none", stroke=navy, sw=1) + path(sm([(52, 58), (62, 56), (68, 60), (60, 62)]), navy) + circle(60, 59.6, 1.6, "#f2b53a")
    out += path("M28 82C34 80 38 84 42 82M26 92C32 90 38 94 44 92M38 70C42 68 46 70 50 68", "none", stroke="#c9d0e0", sw=1.2, cap="round")
    return out


def _paw(c):
    """A big-cat paw print, tilted: x 17 to 91, y 38 to 105."""
    pad = ("M20 84 C20 77 27 76 33 74 C39 72 44 67 51 68.4 C58 70 58 77 60 83 C62 89 66 92 64.6 98.6 C63 105 55 105.6 49 103 "
           "C44 101 40 104 34 103.4 C25 102.4 20 92 20 84 Z")
    toes = ("M17.6 62 C17 53.6 25 46 33 47.4 C39 48.6 40.4 55 38.6 61 C36.8 67.4 31 72 25.4 71.4 C20.6 70.8 18 67 17.6 62 Z "
            "M42.4 54.4 C42.4 46 49 38 56.4 38 C62.8 38.2 64.4 44.6 63 51.4 C61.6 58.8 56.6 65 50.4 64.8 C45 64.6 42.4 60 42.4 54.4 Z "
            "M61 67 C60.4 58.4 67 49.6 76 48.6 C83.6 48 86 54 84 60.4 C81.6 67.6 75 73.4 68.6 73.4 C64 73.4 61.4 71 61 67 Z "
            "M65 87.6 C64.8 80 72 73.4 81 72.8 C88.6 72.4 92 77 90 82.8 C87.4 90 80.6 97.4 74.4 98 C68.6 98.4 65.2 94 65 87.6 Z")
    return path(pad, c) + path(toes, c)


def _gator(k):
    """A gator's head in an oval, jaws parted: x 8 to 76, y 50 to 93."""
    navy, green, dark = "#25307a", "#1f6a3c", "#134726"
    out = ellipse(41, 73, 32.6, 19.4, "#e8503e") + ellipse(41, 73, 29.4, 16.4, navy)
    # mouth, lower jaw, lower teeth
    out += path("M24 70 C36 66 54 65 70 63 L70 79 C54 82 36 82 24 76 Z", "#d8343a")
    out += path("M44 74 C52 71.6 62 71.4 69 73.6 L69 80 L42 81 Z", navy, .75)
    out += path("M17.4 67 C12.8 75 15.6 83.6 24 86.6 C36 90.6 54 90.2 66.6 85.2 C71.4 83.2 73.6 80 72.8 76.6 C61 81 46.6 81.6 35 78.6 "
                "C29.6 77.2 26 74.6 24.6 70.4 Z", green, stroke=navy, sw=1.3, join="round")
    out += path("M25 84 C36 87.4 53 87 66 82.4 C55 88.8 34 89.8 25 84 Z", "#58a746")
    for x, y, s in ((31, 78.4, 4.6), (37.6, 80, 5.2), (45, 80.8, 5.4), (52.6, 80.6, 5), (59.6, 79.6, 5), (66, 78, 4.8)):
        out += path(f"M{x - 1.9} {y} L{x + .4} {y - s} L{x + 2.1} {y} Z", "#ffffff", stroke=navy, sw=.5, join="round")
    # upper teeth, then the skull and snout over them
    for x, y, s in ((28.4, 71, 4.6), (35, 70.2, 5.2), (42.4, 69, 5.6), (50, 67.8, 5.4), (57, 67, 6.2), (63.4, 66.2, 7), (69.4, 65, 6)):
        out += path(f"M{x - 2.2} {y - .6} L{x + .2} {y + s} L{x + 2.2} {y - 1} Z", "#ffffff", stroke=navy, sw=.5, join="round")
    out += path("M17.4 69.6 C15.6 62.6 18.4 57.6 23 56.2 C24.4 51.4 32 50 36.4 54.6 C42 56.4 48.6 60 54.6 59.4 C57.6 59 59.6 56.6 63 "
                "55.4 C68.6 53.6 74.4 56 75.2 60.6 C75.6 64.4 73 66.4 69.6 66.6 C58 67.4 42 70 30.6 72.6 C26.6 73.6 24 74.6 22 "
                "77 C19.4 75.4 18 72.6 17.4 69.6 Z", green, stroke=navy, sw=1.3, join="round")
    out += path("M38 58.6 C44 60.6 50 63.4 56 62.6 C60 62 62 59.4 66 58.8 M27 69 C36 66.6 52 64.6 68 63.8", "none", stroke=dark, sw=1,
                cap="round")
    out += path("M20 66 C22 62 25 60 28 60 M20.4 71 C22 68.6 24 67.6 26 67.2", "none", stroke=dark, sw=1, cap="round")
    out += path("M27.4 59.6 C29.6 57 33.6 57.2 36 60.6 C33.4 63 29.4 62.8 27.4 59.6 Z", "#f7e36a", stroke=navy, sw=.8, join="round")
    out += ellipse(32.6, 60.1, .8, 2, INK) + path("M25.6 57.4 C29 55.6 33.4 56.6 37 60.4", "none", stroke=navy, sw=1.3, cap="round")
    out += ellipse(69.4, 58.2, 1.7, .9, navy, rotate=20)
    return out


def _lion(k):
    """A roaring lion's head in profile, facing right: a long muzzle, open jaws and thick locks of mane swept back (generic)."""
    m, gold, dk = "#712c3e", "#e8b53a", "#3a1420"
    cx, cy = 62, 76
    out = ""
    for n, a in enumerate(range(95, 285, 21)):
        r = math.radians(a)
        rx, ry = cx + 20 * math.cos(r), cy + 24 * math.sin(r)
        sweep = r + .45
        tx, ty = cx + 56 * math.cos(sweep), cy + 50 * math.sin(sweep)
        px, py = -math.sin(r) * 7, math.cos(r) * 7
        mx, my = (rx + tx) / 2 + px * .4, (ry + ty) / 2 + py * .4
        out += path(sm([(rx - px, ry - py), (mx - px * .6, my - py * .6), (tx, ty, 1), (mx + px * .9, my + py * .9), (rx + px, ry + py)]),
                    (m, gold)[n % 2], stroke=dk, sw=.9)
    head = sm([(42, 60), (54, 52), (68, 52), (80, 58), (94, 64), (100, 69, 1), (97, 75), (88, 76), (80, 77, 1), (92, 84), (94, 89, 1),
               (84, 93), (72, 98), (58, 102), (46, 98), (40, 84)])
    out += path(head, m, stroke=gold, sw=2.4, join="round")
    out += path(sm([(80, 77), (91, 80), (93, 87), (86, 89), (76, 82)]), "#2a0a12") + path("M84 77.6L86 82L88 78.4M88 88.4L87 84.6L85 88", "#ffffff")
    out += path(sm([(92, 63), (100, 67), (101, 71, 1), (95, 70)]), dk)
    out += path(sm([(62, 60), (73, 59), (78, 63), (68, 66)]), "#ffffff") + circle(71, 62.4, 1.6, dk)
    out += path("M58 57C66 53 76 54 84 60", "none", stroke=gold, sw=1.8, cap="round")
    out += path("M54 74C60 80 68 82 76 80M50 88C58 94 66 95 74 92", "none", stroke=gold, sw=1.2, cap="round")
    return out


def _hornet():
    """A cartoon hornet, facing left: x 38 to 85, y 48 to 101."""
    gold, ink = "#c9a227", "#101426"
    ol = dict(stroke=ink, sw=1, join="round")
    out = path("M64 68 C62 58 65 51 70 50.6 C74.6 51 74 60 67 69 Z", "#ffffff", **ol)
    out += path("M66 69 C71 59 79 54 84 56 C87 60 80 68.6 68.6 72.4 Z", "#ffffff", **ol)
    out += path("M69.6 65.4 C73.6 61.6 77.6 59.4 81 58.8 M66.4 62.6 C66.8 58.6 68 55.4 70 53.4", "none", stroke="#a8b2c4", sw=.7,
                cap="round")
    # abdomen tapering to the sting, with stripes
    out += path("M58.6 74.6 C64 71 72 73.4 75 80 C78 87.4 74 95.6 67.6 97.4 L57 100.6 L62 94 C58.6 89 60 84 58 80 Z", gold, **ol)
    out += path("M59 79.6 C64.4 80.4 70.6 79 74.4 78.8 C75.8 81.4 76.2 83.6 76.2 85.6 C71 87.4 64.6 87.4 60.2 86.4 C60 84 59.6 81.6 59 "
                "79.6 Z M60.6 91 C65.6 91.8 71.4 91 75.2 89.8 C74.2 92.6 72.4 95 70 96.4 C67 96.8 64 96.4 61.6 95 C61.4 93.6 "
                "61 92.2 60.6 91 Z", ink)
    # thorax and arms
    out += path("M52 72 C56 67 65 67.6 67 73 C68 78.6 63 82.6 57.4 81.4 C53 80.4 50.6 76 52 72 Z", ink)
    out += path("M55 78 C51 80 48 82 47 85.6 M63 73.6 C67.6 72 70.6 72.6 73 75.4", "none", stroke=ink, sw=3.4, cap="round")
    out += path("M55 78 C51 80 48 82 47 85.6 M63 73.6 C67.6 72 70.6 72.6 73 75.4", "none", stroke=gold, sw=1.7, cap="round")
    out += circle(46.6, 86, 2.7, gold, stroke=ink, sw=.9) + circle(74, 76.6, 2.7, gold, stroke=ink, sw=.9)
    # head, eyes, grin and feelers
    out += path("M45 59.6 C41.6 55.4 38.6 53.6 35.6 53.4 M53 57.6 C51 52.6 48.4 50 45.4 48.8", "none", stroke=ink, sw=1.1, cap="round")
    out += circle(35.6, 53.4, 1.2, ink) + circle(45.4, 48.8, 1.2, ink)
    out += path("M40.6 66 C40.6 60 46 56.4 52.4 57 C59 57.6 62.6 63 61 69 C59.4 75.4 52 78.6 46.4 77.4 C42 76.4 40.4 71 40.6 66 Z", gold,
                **ol)
    out += path("M44.4 60.4 C47 58.8 50.4 62 50.2 66.4 C50 70 46.6 71 44.4 68.6 C42.4 66.2 42.4 61.8 44.4 60.4 Z M54 60.2 C57.6 59.6 "
                "60.4 63.4 59.2 67.2 C58 70.4 54.4 70.4 52.8 67.4 C51.6 64.8 51.8 61 54 60.2 Z", ink)
    out += ellipse(46, 63, 1, 1.5, "#ffffff") + ellipse(55.4, 63, 1, 1.5, "#ffffff")
    out += path("M45.4 72.6 C48.6 75 53 74.8 56 72.2", "none", stroke=ink, sw=1, cap="round")
    out += path("M42.4 58.4 L49.4 61.6 M59.6 58 L52.6 61.6", "none", stroke=ink, sw=1.4, cap="round")
    return out


def _wildcat():
    """A snarling wildcat's head and shoulders over the school letters: x 12 to 90, y 32 to 116."""
    fur, dark, ink = "#e8a865", "#b9743a", "#111322"
    ol = dict(stroke=ink, sw=1.4, join="round")
    # feet and tail behind the letters
    out = path("M46 62 C34 72 27 80 28 92 L34 110 L70 110 L78 94 C80 80 78 70 72 62 Z", fur, **ol)
    out += path("M23 78 C15 82 14 92 20 96 C16 102 15 108 17 112 C22 115 32 115 36 112 L40 80 Z", fur, **ol)
    out += path("M74 84 C82 88 84 98 80 104 C84 107 84 112 80 114 C75 115.4 68 115 65 112 L64 84 Z", fur, **ol)
    out += path("M22.4 107.6 V113 M28 107 V113.6 M80 108.6 V113.4 M75.4 108 V114.4", "none", stroke=ink, sw=1, cap="round")
    # raised paw, upper left
    out += path("M40 66 C36 62 34 60 30.6 59.6 C24 61.6 14.6 60 13.6 53 C12.8 47 16.4 43.4 20 43.4 C21 38.6 27 36.4 31 38.8 C35 35.6 "
                "42 37 43.4 41.6 C48 42.6 50 47 48.4 51 C50 56 54 60 58 62 L56 72 Z", fur, **ol)
    out += path("M26.6 50.4 C28.6 46.6 36 46.4 38.4 50 C39.6 53.6 36 56 32.6 55.4 C28.8 56 25.6 53.6 26.6 50.4 Z", ink)
    out += (ellipse(20.4, 50, 2.4, 3, ink, rotate=20) + ellipse(27, 43.4, 2.4, 3, ink) + ellipse(36, 42.2, 2.4, 3, ink)
            + ellipse(43.4, 47, 2.3, 3, ink, rotate=-20))
    out += path("M14 49.4 L10.4 45.6 L16.6 45.4 Z M22 41 L20 35.6 L25.4 38.6 Z M32 38.2 L32.6 32.6 L36.4 37.4 Z M42.6 40.4 L46.6 36 L46 "
                "42.4 Z", "#ffffff", stroke=ink, sw=.8, join="round")
    # head: cheek ruffs and ears in one outline
    out += path("M52.6 44.6 L51.6 32.6 C56 34.4 59.6 37.4 61.8 40.4 C65 39.4 69.6 39.4 72.8 40.4 C75 37.4 78.6 34.4 83 32.6 L82 44.6 C84 "
                "47.6 85.4 50.6 85.8 53.6 L90.6 55 L86.4 58.8 L89.6 62.6 L84.4 64 L85.6 69 L79.6 68.6 C77 73.6 72.6 76.6 67.3 "
                "76.6 C62 76.6 57.6 73.6 55 68.6 L49 69 L50.2 64 L45 62.6 L48.2 58.8 L44 55 L48.8 53.6 C49.2 50.6 50.6 47.6 "
                "52.6 44.6 Z", fur, **ol)
    out += path("M54 41.6 L53.8 36 C56.4 37.4 58.4 39.2 59.8 41.4 Z M80.6 41.6 L80.8 36 C78.2 37.4 76.2 39.2 74.8 41.4 Z", dark)
    out += path("M67.3 41 L67.3 47 M63.6 41.6 L64.6 46 M71 41.6 L70 46 M49.8 56 L55 57.4 M50.6 61.4 L55.4 60.6 M84.8 56 L79.6 57.4 M84 "
                "61.4 L79.2 60.6", "none", stroke=ink, sw=1.1, cap="round")
    # muzzle and mouth
    out += path("M59.6 57.6 C62 55.4 72.6 55.4 75 57.6 C79 60.4 78.4 66 74.6 67.6 L60 67.6 C56.2 66 55.6 60.4 59.6 57.6 Z", "#fbe6c8")
    out += path("M58.6 62.6 C62 65 65 64.4 67.3 61.6 C69.6 64.4 72.6 65 76 62.6 C76.6 68.6 73 74.6 67.3 74.6 C61.6 74.6 58 68.6 58.6 62.6 Z",
                "#3a0f16", stroke=ink, sw=.9, join="round")
    out += path("M62.4 71.2 C64.4 68 70.2 68 72.2 71.2 C70.6 73.4 64 73.4 62.4 71.2 Z", "#d8343f")
    out += path("M60.4 63.8 L62.2 69 L64 64.2 Z M74.2 63.8 L72.4 69 L70.6 64.2 Z", "#ffffff")
    out += path("M64 57 C66 56 68.6 56 70.6 57 C70.4 59.4 68.6 61.2 67.3 61.6 C66 61.2 64.2 59.4 64 57 Z", ink)
    # eyes under a hard brow
    out += path("M56 49.4 L64.4 53.4 C62.4 55.8 57.6 55 56 49.4 Z M78.6 49.4 L70.2 53.4 C72.2 55.8 77 55 78.6 49.4 Z", "#fff3a8", stroke=ink,
                sw=.8, join="round")
    out += circle(61, 53, 1, ink) + circle(73.6, 53, 1, ink)
    out += path("M54.8 47.8 L64.8 52.8 M79.8 47.8 L69.8 52.8", "none", stroke=ink, sw=1.7, cap="round")
    return out


def _portrait():
    """A bearded statesman in three-quarter view, facing left, drawn as a grey engraving: hair, chin beard, bow tie, dark coat."""
    skin, shade, hair, coat = "#e6e1dc", "#a8a29c", "#2c2a2a", "#1e1e22"
    out = path("M4 112C6 98 16 92 30 90L46 88L62 92C72 96 78 104 80 112Z", coat)
    out += path("M34 90L44 100L54 90L50 88H38Z", "#f4f4f4") + path("M40 92L44 96L48 92L48 98L44 96L40 98Z", "#141414")
    out += path(sm([(24, 48), (30, 34), (44, 28), (58, 32), (64, 44), (62, 50), (60, 42), (50, 38), (38, 40), (30, 48)]), hair)
    out += path(sm([(28, 50), (32, 40), (44, 36), (56, 40), (60, 52), (60, 66), (56, 78), (48, 84), (38, 84), (30, 76), (26, 64)]), skin)
    out += path(sm([(48, 46), (58, 44), (60, 56), (58, 70), (54, 78), (52, 64)]), shade, .6)
    out += path(sm([(26, 62, 1), (30, 72), (36, 78), (44, 80), (52, 78), (58, 70), (60, 64, 1), (60, 78), (54, 90), (44, 94), (34, 90), (28, 80)]), hair)
    out += path("M34 52C37 50 40 50 42 52M48 52C51 50 54 50 56 52", "none", stroke=hair, sw=1.8, cap="round")
    out += circle(38, 55.6, 1.3, hair) + circle(51, 55.6, 1.3, hair) + path("M44 56C42 62 42 66 45 68", "none", stroke="#6a6460", sw=1.1)
    out += path("M40 73C43 74 47 74 50 73", "none", stroke="#6a4a44", sw=1.2) + path("M30 60C28 58 26 60 27 64C28 66 30 66 30 64", skin, stroke=shade, sw=.6)
    out += "".join(path(f"M{8 + i * 4} 110L{20 + i * 4} 94", "none", stroke="#3a3a40", sw=.5) for i in range(14))
    return out


def _statue():
    """A stone mountain lion lying on a rock with its head up, turned to the viewer: x 23 to 77, y 42 to 65."""
    c, blue = "#ffffff", "#1b2585"
    s = dict(stroke=blue, sw=.8, cap="round")
    out = path("M23 65 L23.6 63.2 L31 61.4 L40 60.6 L64 60.4 L74.6 62.4 L77 65 Z", c)
    # chest, long back, haunch and hind foot in one outline, tail along the rock
    out += path("M40.6 50 C44 49.4 47.4 48.6 50.6 49.2 C56 50.6 60 49 64.6 49.4 C70.6 50 74.6 53.6 75.4 58.6 C75.8 61 75.2 62.4 73.8 62.6 L62.6 "
                "62.6 C61.4 62.6 61.2 60.8 62.6 60.4 L66 59.8 C62.4 60 58 59.8 53.4 59 L51.4 62.4 L31.6 62.4 C29.2 62.4 28.8 59.6 31 59 "
                "L41 58 C40 55.6 39.8 52.6 40.6 50 Z", c, stroke=blue, sw=.7, join="round")
    out += path("M65.8 59.8 C62.8 57.6 62.6 53.4 65.6 51.2 M53.4 59 C54.8 56.4 54.6 53 52.6 50.6 M44 58 L51 58.4 M32.4 60.6 L32.6 62 M35 60.4 L35.2 62",
                "none", **s)
    # head: small round ears, broad cheeks, square muzzle
    out += path("M33.2 45 C32 43.4 33 41.8 34.8 42 C35.8 42.2 36.4 42.8 36.8 43.6 C38.6 43 40.6 43 42.4 43.6 C42.8 42.8 43.4 42.2 44.4 42 C46.2 41.8 "
                "47.2 43.4 46 45 C46.8 47 46.6 49.4 45 51.2 C44.2 53.4 42.6 55 39.6 55 C36.6 55 35 53.4 34.2 51.2 C32.6 49.4 32.4 47 "
                "33.2 45 Z", c, stroke=blue, sw=1, join="round")
    out += path("M35.4 46.8 C36.6 46.6 37.6 47 38.2 47.8 M43.8 46.8 C42.6 46.6 41.6 47 41 47.8 M38.4 49 L38 51 M40.8 49 L41.2 51 M39.6 52 V53 M37.4 53 C38.4 "
                "53.8 40.8 53.8 41.8 53", "none", **s)
    out += path("M38 50.8 H41.2 L39.6 52.4 Z", blue)
    return out


def _locomotive():
    """A steam engine seen from the front, smoke on both sides: x 14 to 58, y 40 to 104."""
    ink, gold, smoke = "#24282b", "#c79a3c", "#8d9393"
    out = path("M36 41 C41 39.6 45.4 43 45 47.6 C49 50 49.6 55 47.4 58.4 C52 60 54 65 52.4 69 C56.6 71.6 57.6 77 55.6 81 L16.4 81 C14.4 77 15.4 "
               "71.6 19.6 69 C18 65 20 60 24.6 58.4 C22.4 55 23 50 27 47.6 C26.6 43 31 39.6 36 41 Z", "#f3f6f3", stroke=smoke, sw=1.5,
               join="round")
    out += path("M27.6 48 C31 47.4 33.4 49 33.6 52 M44.4 48 C41 47.4 38.6 49 38.4 52 M25 59 C28.4 58.4 30.4 60.6 30 63 M47 59 C43.6 58.4 41.6 "
                "60.6 42 63 M20 69.4 C22.6 68.6 25 70 25.4 72.6 M52 69.4 C49.4 68.6 47 70 46.6 72.6", "none", stroke=smoke, sw=1.1,
                cap="round")
    # stack, boiler front, headlight
    out += path("M30.6 53.6 L41.4 53.6 L40.6 57 L42 66 L30 66 L31.4 57 Z", ink) + rect(32, 57, 8, 1.4, gold)
    out += circle(36, 70, 11.6, ink) + circle(36, 70, 9.6, "none", stroke="#5c6466", sw=.9)
    out += "".join(circle(round(36 + 8 * math.cos(math.radians(a)), 1), round(70 + 8 * math.sin(math.radians(a)), 1), .8, gold)
                   for a in range(15, 360, 45))
    out += circle(36, 67.4, 4, gold, stroke="#f0d69a", sw=.8)
    out += path("M18 76.6 L26 76.6 L26 81 L16.6 81 Z M54 76.6 L46 76.6 L46 81 L55.4 81 Z", ink)
    # name board shaped like a pilot, point down
    out += path("M36 79.4 L56 84.4 L58 95.6 L36 104.4 L14 95.6 L16 84.4 Z", ink, stroke=smoke, sw=1.3, join="round")
    out += text(36, 95.8, "PURDUE", 10.4, "#d8ab4a", "700", BLOCK, fit=35)
    return out


def _bell_tower():
    """The faded clock tower behind the Union University serial."""
    a, b, c, d = "#c3c5cf", "#aeb1bd", "#dcdee7", "#e9eaf1"
    out = rect(83, 28, 24, 24, d) + "".join(rect(x, 30, 3.4, 22, b) for x in (84.6, 90, 96.6, 102))
    out += path("M80 26 L110 26 L107.6 30 L82.4 30 Z M80 51 L110 51 L113 56 L77 56 Z", c, stroke=b, sw=.5)
    out += path("M92.4 34 C92.4 29.6 98 29.6 98 34 L98 40 L92.4 40 Z", b)
    out += path("M77 56 L113 56 L117 62 L117 92 L73 92 L73 62 Z", a) + path("M95 56 L95 92", "none", stroke=b, sw=.7)
    out += path("M71 60 L95 63 L119 60 L119 64 L95 67 L71 64 Z M70 90 L120 90 L122 96 L68 96 Z", c, stroke=b, sw=.5)
    for x in (83.6, 106.4):
        out += ellipse(x, 77, 7, 8.6, d) + ellipse(x, 77, 5.6, 7.2, "#f6f7fa") + path(f"M{x} 77V71.6M{x} 77L{x + 3} 79", "none",
                                                                                stroke=b, sw=.8, cap="round")
    out += path("M71 96 L119 96 L119 150 L71 150 Z", b) + path("M71 96 H119 V112 H71 Z", a)
    out += path("M69 120 L121 120 L121 124 L69 124 Z", c)
    return out


# ------------------------------------------------------------ plates
@tn("University of Alabama")
def alabama(k):
    k.face = "#e9eef2"
    bands(k, 40, 112, "#74172a")
    k.add(boxes("#c1949d", tr=False), year("19", "#f3e9eb"))
    state(k, "#f3e9eb", 72, 231)
    k.add(rect(30, 44, 63, 63.6, "#2a1015"), rect(31.4, 45.4, 60.2, 60.8, "#d9d3d5"),
          rect(32.8, 46.8, 57.4, 58, k.rad([(0, "#8f1d30"), (1, "#551220")], r=.75)),
          text(60, 95, "A", 62, "#ffffff", "400", BRUSH, stroke="#ffffff", sw=1))
    die(k, "00", 104, 168)
    pair(k, "AL", 174, 194)
    die(k, "00", 202, 267)
    k.over(span(68, 236, 139, "The University of Alabama", 14, "#f3e9eb", OLDSERIF, small=.8))


@tn("University of Arkansas")
def arkansas(k):
    k.face = PALE
    k.add(boxes())
    state(k, INK, 71, 231, sw=.8)
    k.add(_boar())
    pair(k, "UA", 111, 132)
    die(k, "0000", 147, 279)
    k.over(span(72, 230, 139, "University of Arkansas", 17, "#e0282d", OLDSERIF, small=.76))


@tn("Auburn University")
def auburn(k):
    k.face = PALE
    k.add(boxes())
    state(k, INK, 72, 231, sw=.8)
    navy, orange = "#10142e", "#ee5a45"
    k.add(span(16, 90, 92, "AU", 48, navy, SLAB, "700", stroke=orange, sw=6),
          span(16, 90, 92, "AU", 48, navy, SLAB, "700"))
    die(k, "0000", 102, 233)
    pair(k, "AU", 244, 263)
    k.over(span(78, 230, 138, "Auburn", 32, navy, OLDSERIF, "700", small=.82, stroke=orange, sw=4),
           rect(112, 138.6, 86, 7, orange, rx=3.5),
           span(116, 194, 144.4, "UNIVERSITY", 6.4, navy, OLDSERIF, "700"))


@tn("Carson-Newman University")
def carson_newman(k):
    k.face = k.lin([(0, "#dcb287"), (.45, "#d08c55"), (1, "#c25a41")], 0, 0, 1, 0)
    rays = ""
    for i in range(24):
        a0, a1 = math.radians(180 + i * 7.5), math.radians(183.2 + i * 7.5)
        rays += (f"M66 108L{66 + 330 * math.cos(a0):.1f} {108 + 330 * math.sin(a0):.1f}L{66 + 330 * math.cos(a1):.1f} "
                 f"{108 + 330 * math.sin(a1):.1f}Z")
    k.add(rect(0, 38, 300, 74, k.rad([(0, "#f6ecc6", .95), (.6, "#f0d8a4", .4), (1, "#f0d8a4", 0)], .22, 1, .55)),
          path(rays, "#fbe9bf", .34))
    k.add(rect(92, 39, 208, 71, k.lin([(0, "#d08c55", 0), (.12, "#d4955f", .95), (1, "#c86a48", .95)], 0, 0, 1, 0)))
    bands(k, 39, 110, "#1b2a56")
    k.add(boxes("#55638c"), _eagle())
    state(k, "#cfd6e6", 73, 228, 31, 26)
    pair(k, "CU", 98, 121, 45, 104)
    die(k, "0000", 137, 268, 45, 104)
    k.over(span(72, 230, 133, "CARSON-NEWMAN", 24, "#f2f4f9", CONDENSED, "700"),
           span(88, 214, 144.5, "UNIVERSITY", 8, "#40507c", CONDENSED, "700", track=True))


@tn("Christian Brothers University")
def cbu(k):
    red, grey = "#d9343c", "#bbb9bf"
    k.face = "#eef0f6"
    k.add(rect(0, 0, 300, 37, grey), rect(0, 37, 300, 2.6, red), rect(0, 110, 300, 2, red), rect(0, 114, 300, 36, red),
          boxes("#7d7f86", tr=False), year("17"))
    k.add(rect(17, 118, 32, 21, "none", rx=4, stroke="#a3222a", sw=.9), rect(251, 118, 32, 21, "none", rx=4, stroke="#a3222a", sw=.9))
    state(k, "#ffffff", 69, 237, 34, 27, HUMANIST, "700")
    # a plain belfry and cross over a grey rule and the initials (generic, not the college's mark)
    k.add(path("M48 50V58M44 53.4H52", "none", stroke=red, sw=1.6), path("M38 82V66L48 58L58 66V82Z", red),
          path("M44 82V72C44 68 52 68 52 72V82Z", "#eef0f6"), rect(15, 82.4, 67, 2.2, grey),
          span(15, 82, 106, "CBU", 25, red, HUMANIST, "700", stroke=red, sw=.7))
    die(k, "000", 91, 191, 45, 106)
    pair(k, "CB", 204, 222, 45, 106)
    die(k, "U", 238, 268, 45, 106)
    k.over(span(64, 244, 131, "CHRISTIAN BROTHERS UNIVERSITY", 14, "#ffffff", HUMANIST, "700"))


@tn("Clemson University")
def clemson(k):
    k.face = PALE
    k.add(boxes())
    state(k, INK, 78, 230, 34, 29, sw=.8)
    k.add(_paw("#f07a30"))
    pair(k, "CL", 102, 121)
    die(k, "0000", 142, 275)
    k.over(span(78, 225, 137, "Clemson University", 19, "#1a1a1e", OLDSERIF))


@tn("University of Florida")
def florida(k):
    k.face = "#eaf0f8"
    k.add(rect(0, 0, 300, 35.4, "#25307a"), rect(0, 35.4, 300, 3.6, "#e8503e"), rect(0, 108, 300, 3.6, "#e8503e"),
          rect(0, 111.6, 300, 38.4, "#25307a"), boxes("#8d96c4"), _gator(k))
    state(k, "#dfe6f4", 71, 227, 32, 27)
    die(k, "0", 84, 115, 42, 105)
    pair(k, "UF", 124, 142, 42, 105)
    die(k, "000", 158, 259, 42, 105)
    k.over(span(72, 226, 133, "University of Florida", 19, "#dfe6f4", OLDSERIF))


@tn("Florida State University")
def florida_state(k):
    k.face = "#ebc37f"
    bands(k, 33, 113, "#b9253f")
    k.add(boxes("#dd8494"))
    state(k, "#f6dbe0", 78, 230, 30, 25)
    garnet = "#8c1d32"
    k.add(circle(56, 74, 34, "#141014"), circle(56, 74, 31.4, "#e9c27c"), circle(56, 74, 29.6, garnet),
          circle(56, 74, 24, "none", stroke="#e9c27c", sw=.8), span(32, 80, 85, "FSU", 30, "#f3d391", OLDSERIF, "700", stroke="#141014", sw=2.6))
    pair(k, "FS", 111, 130)
    die(k, "0000", 143, 275)
    k.over(span(74, 230, 136, "FLORIDA STATE UNIVERSITY", 17, "#f6dbe0", OLDSERIF))


@tn("Freed-Hardeman University")
def freed_hardeman(k):
    m = "#712c3e"
    k.face = "#ffffff"
    bands(k, 38, 112, m)
    k.add(boxes("#d3b9c0"), _lion(k))
    k.add(span(76, 236, 27, "TENNESSEE", 20, "#ffffff", SLAB, "700", "italic", stroke="#ffffff", sw=.6, track=True))
    die(k, "00000", 124, 276, 46, 104)
    k.over(span(93, 226, 128, "FREED-HARDEMAN", 15, "#ffffff", SLAB, "700", "italic", stroke="#ffffff", sw=.5),
           span(116, 203, 142, "UNIVERSITY", 15, "#ffffff", SLAB, "700", "italic", stroke="#ffffff", sw=.5))


@tn("University of Georgia")
def georgia(k):
    k.face = "#ffffff"
    bands(k, 38, 114, "#050505", "#c01b21")
    k.add(rect(17, 12, 32, 21, "none", rx=4, stroke="#5d5d5d", sw=.9), rect(251, 12, 32, 21, "none", rx=4, stroke="#5d5d5d", sw=.9),
          rect(17, 118, 32, 21, "none", rx=4, stroke="#ea9a9d", sw=.9), rect(251, 118, 32, 21, "none", rx=4, stroke="#ea9a9d", sw=.9))
    k.add(span(68, 234, 32, "TENNESSEE", 24, "#ffffff", SANS, "700", stroke="#ffffff", sw=1.4))
    k.add(ellipse(52, 77, 32, 21, "#c01b21"), ellipse(52, 77, 30.8, 19.8, "#ffffff"), ellipse(52, 77, 29.4, 18.4, INK),
          span(36, 68, 88.8, "G", 33, "#ffffff", SANS, "700", stroke="#ffffff", sw=1))
    die(k, "00000", 108, 276, 46, 106)
    k.over(span(64, 239, 135, "UNIVERSITY OF GEORGIA", 20, "#ffffff", CONDENSED, "700"))


@tn("Georgia Tech")
def georgia_tech(k):
    k.face = PALE
    k.add(boxes(), _hornet())
    state(k, INK, 75, 231, 33, 28)
    k.add(span(12, 55, 104, "GT", 29, "#101426", SLAB, "700", stroke="#101426", sw=1.4))
    pair(k, "GT", 104, 123)
    die(k, "0000", 141, 272)
    k.over(span(77, 229, 135, "Georgia Tech", 29, "#c39a2a", OLDSERIF, "700", stroke="#8a6a1c", sw=.9))


@tn("Indiana University")
def indiana(k):
    k.face = PALE
    crimson = "#b0202c"
    k.add(boxes(tr=False), year("16"))
    state(k, INK, 69, 233, 34, 29, OLDSERIF, "700", "italic")
    k.add(path(slab("I", 15, 48, 18, 54, 8.6), crimson), path(slab("U", 36, 48, 36, 54, 8.6), crimson))
    die(k, "0000", 80, 216)
    pair(k, "IU", 233, 252)
    k.over(span(65, 238, 139, "INDIANA UNIVERSITY", 18, crimson, SANS, "700", stroke=crimson, sw=.5))


@tn("University of Kentucky")
def kentucky(k):
    k.face = PALE
    blue = "#2a4a9c"
    k.add(span(20, 292, 128, "UK", 150, "#dcdfe9", SLAB, "700"), boxes())
    state(k, INK, 72, 231, sw=.8)
    for a in (dict(stroke="#ffffff", sw=5), dict(stroke=blue, sw=.6)):
        k.add(span(18, 92, 100, "UK", 54, blue, SLAB, "700", **a))
    pair(k, "UK", 109, 128)
    die(k, "0000", 147, 281)
    k.over(span(72, 233, 139, "University of Kentucky", 21, blue, SCRIPT, "700", stroke=blue, sw=.3))


@tn("Lane College")
def lane(k):
    k.face = PALE
    blue = "#136fb2"
    k.add(boxes())
    k.add(span(80, 220, 31, "TENNESSEE", 22, INK, HUMANIST, "600", track=True))
    k.add(poly([(42, 42), (60, 42), (43, 93.6), (63, 93.6), (58, 108), (20, 108)], blue),
          path("M77 50C73 43.4 65 42 65 49.6C65 57 73 56.4 77 50C81 43.4 89 42 89 49.6C89 57 81 56.4 77 50Z", "none", stroke=blue, sw=2.6))
    pair(k, "LA", 102, 122)
    die(k, "0000", 139, 271)
    k.over(span(80, 221, 138, "LANE COLLEGE", 21, blue, HUMANIST, "700", "italic", stroke=blue, sw=.5))


def _flame(k, x, y, s, c):
    """Two tapering tongues of flame curling round each other, 40 wide and 78 tall at scale 1."""
    return g(path("M22 0C10 14 12 28 24 42C32 52 34 62 24 74C38 66 44 54 38 42C30 28 20 20 26 8C27 5 25 2 22 0Z", c)
             + path("M14 26C2 38 -2 50 8 62C14 69 20 72 24 82C24 70 20 62 14 54C6 44 8 34 14 26Z", c), x, y, s)


@tn("Lee University")
def lee(k):
    red, navy = "#c4202f", "#2b2668"
    k.face = "#eef1f7"
    fade = k.lin([(0, "#211662"), (.35, "#5a2358"), (.62, "#b3202f"), (1, "#d42a30")], 0, 0, 1, 0)
    # the rules are thin rects, not lines: a gradient doesn't paint on a line with no height
    k.add(boxes(x0=13, x1=255), rect(70, 7, 158, 25, fade))
    left = k.lin([(0, "#d42a30"), (.45, "#2b2668"), (1, "#b3202f")], 0, 0, 1, 0)
    right = k.lin([(0, "#b3202f"), (.55, "#2b2668"), (1, "#d42a30")], 0, 0, 1, 0)
    for y, a, b in ((34.6, 134, 160), (111, 132, 164)):
        k.add(rect(10, y, a - 10, 2.6, left), rect(b, y, 290 - b, 2.6, right))
    k.add(span(86, 212, 27, "TENNESSEE", 20.5, "#ffffff", HUMANIST, "400", track=True))
    k.add(_flame(k, 124.4, 34, .93, red), path("M140 112H156C153 115 149.6 115 148 117.6C146.4 115 143 115 140 112Z", red))
    die(k, "LU0", 18, 119, 44, 107)
    die(k, "000", 176, 276, 44, 107)
    k.over(span(70, 101, 140, "LEE", 17, navy, OLDSERIF), _flame(k, 106, 121.6, .27, red),
           path("M109.4 145H115C114 146 112.8 146 112.2 147C111.6 146 110.4 146 109.4 145Z", red),
           span(122, 228, 140, "UNIVERSITY", 17, navy, OLDSERIF))


@tn("LeMoyne-Owen College")
def lemoyne_owen(k):
    gold, purple = "#c2a02e", "#2f1d86"
    k.face = PALE
    k.add(boxes())
    state(k, INK, 71, 232, 34, 29, sw=.8)
    k.add(circle(51, 76, 23, purple), arc(51, 76, 25.4, 25.4, "LEMOYNE-OWEN", 176, 364, 9.4, gold, HUMANIST, "700"),
          arc(51, 76, 32.4, 32.4, "COLLEGE", 146, 34, 9.4, gold, HUMANIST, "700", inside=True),
          "".join(arc(51, 76, 36.6, 36.6, w, a0, a1, 4.6, gold, SANS, "700") for w, a0, a1 in (
              ("TRUTH", 172, 202), ("VIRTUE", 222, 260), ("SERVICE", 280, 322), ("CONSECRATION", 343, 417), ("COURAGE", 98, 142))),
          "".join(circle(round(51 + 38.2 * math.cos(math.radians(a)), 1), round(76 + 38.2 * math.sin(math.radians(a)), 1), .9, gold)
                  for a in (80, 157, 212, 270, 332)))
    k.add(path("M51 78C46 74.6 40 74.4 34.6 76.4L36.8 65.4C42 63.6 47 64 51 66.8C55 64 60 63.6 65.2 65.4L67.4 76.4C62 74.4 56 74.6 51 78Z",
               "#ffffff"),
          path("M51 66.8V78M39.4 68.4C43 67.4 46 67.8 48.8 69.4M39 71.4C42.6 70.4 46 70.8 48.8 72.4M62.6 68.4C59 67.4 56 67.8 53.2 69.4M63 "
               "71.4C59.4 70.4 56 70.8 53.2 72.4", "none", stroke=purple, sw=.7, cap="round"),
          path("M34 78.8C40 77 46 77.4 51 80.6C56 77.4 62 77 68 78.8", "none", stroke="#ffffff", sw=.9, cap="round"),
          path("M51 55.4V62.8M48.4 57.8H53.6", "none", stroke="#ffffff", sw=1.2),
          path("M44 84.4L50 83.6V88.6L45 88.6Z M58 84.4L52 83.6V88.6L57 88.6Z", "#ffffff"),
          path("M42.6 90.8H59.4M45 92.8H57M47.4 94.8H54.6", "none", stroke="#ffffff", sw=.7))
    die(k, "000", 126, 223)
    pair(k, "LC", 239, 258)
    k.over(span(75, 229, 138, "LeMoyne-Owen College", 20, INK, CONDENSED, "500"))


@tn("Lincoln Memorial University")
def lmu(k):
    navy = "#22356f"
    k.face = "#ffffff"
    k.add(_portrait())
    bands(k, 40, 111, navy)
    k.add(boxes("#1a2a5a"))
    state(k, "#ffffff", 72, 234, 33, 28)
    die(k, "00000", 104, 276, 46, 105)
    k.over(span(70, 110, 137, "LMU", 21, "#ffffff", SANS, "700", stroke="#ffffff", sw=.9), rect(113.6, 121, .8, 17, "#c9d0e2"),
           span(118, 236, 134, "Lincoln Memorial University", 12, "#e8ecf6", OLDSERIF))


@tn("Maryville College")
def maryville(k):
    wine, red, orange = "#6c0c32", "#ce3436", "#f26722"
    k.face = red
    k.add(path("M150 120L60 -10H240Z", orange), path("M150 120L-30 -10H60Z M150 120L240 -10H330V40Z", "#e0452e"),
          path("M150 120L116 -10H190Z", "#f58a2c", .55),
          path("M60 117L78 108L90 112L104 100L116 106L130 94L144 104L156 96L170 104L184 98L198 108L214 102L230 110L246 106L262 117Z", wine),
          rect(0, 116, 300, 34, wine), boxes("#f3c9c2"))
    k.add(span(68, 235, 31, "TENNESSEE", 25, "#ffffff", SANS, "700", stroke="#ffffff", sw=.9))
    # a plain shield with the college's name (generic, not its badge)
    k.add(shield(24, 46, 76, 60, wine, "#ffffff", 2.6), path("M36 66L48 58L58 64L70 54L82 62L90 60V66H36Z", "#ffffff", .9),
          span(32, 92, 82, "Maryville", 16, "#ffffff", OLDSERIF, small=.8), span(44, 80, 91, "COLLEGE", 5.6, "#f58a2c", SANS, "700", track=True))
    die(k, "00000", 118, 276, 45, 103, "#ffffff")
    k.over(span(72, 229, 133, "Maryville College", 17, "#ffffff", OLDSERIF, small=.84),
           span(100, 202, 142, "IN THE GREAT SMOKY MOUNTAINS", 5.6, "#ffffff", SANS, "700"),
           rect(72, 139.4, 22, .8, "#ffffff"), rect(208, 139.4, 21, .8, "#ffffff"))


@tn("Milligan University")
def milligan(k):
    coal, orange = "#373536", "#f17338"
    k.face = "#fdfdfd"
    k.add(rect(0, 111, 300, 3, orange), rect(0, 113, 300, 37, coal), boxes("#5d5d60"))
    k.add(rect(17, 118, 32, 21, "#e9e9e6", rx=4), rect(251, 118, 32, 21, "#e9e9e6", rx=4))
    k.add(span(79, 226, 28, "TENNESSEE", 21, coal, SANS, "700"))
    # a plain shield with a serif initial (generic, not the university's mark)
    k.add(shield(22, 44, 50, 62, coal, orange, 2.4), span(30, 64, 92, "M", 44, orange, OLDSERIF, "700"))
    die(k, "00000", 104, 276, 44, 103)
    k.over(span(105, 196, 134.6, "Milligan", 22, "#ffffff", OLDSERIF, small=.8), rect(105, 136.6, 91, .5, "#ffffff"),
           span(116, 185, 144.2, "UNIVERSITY", 6.6, "#ffffff", SANS, "400", track=True))


@tn("University of Mississippi")
def ole_miss(k):
    red, navy = "#c82d3b", "#3a4290"
    k.face = PALE
    k.add(boxes(), span(72, 235, 34, "TENNESSEE", 29, navy, OLDSERIF, "400", stroke=navy, sw=.5))
    # a plain red oval with the initials and founding year (generic, not the university's mark)
    k.add(rect(18, 41, 55, 68, red, rx=27.5), rect(19.3, 42.3, 52.4, 65.4, "none", rx=26.2, stroke="#ffffff", sw=1.4),
          span(26, 66, 86, "UM", 28, "#ffffff", OLDSERIF, "700"), span(34, 57, 100, "1848", 7.6, "#ffffff", OLDSERIF, "400", "italic", track=True))
    die(k, "0000", 93, 228)
    pair(k, "UM", 243, 263)
    word = SCRIPT
    k.over(span(84, 219, 137, "Ole Miss", 37, red, word, "400", stroke=navy, sw=5), span(84, 219, 137, "Ole Miss", 37, red, word, "400",
                                                                                    stroke=red, sw=1.4))


@tn("Mississippi State University")
def mississippi_state(k):
    m = "#7a1f33"
    k.face = PALE
    k.add(boxes(tr=False), year("13"))
    state(k, m, 74, 230, 33, 27, HUMANIST, "700")
    # the initials in plain serif capitals (generic, not the university's mark)
    k.add(span(14, 98, 96, "MSU", 40, m, OLDSERIF, "700", stroke=m, sw=.6), rect(14, 102, 84, 2, m))
    die(k, "0000", 115, 248, 45, 107)
    pair(k, "MS", 258, 278, 45, 107)
    k.over(span(75, 230, 133, "MISSISSIPPI STATE", 18, m, OLDSERIF, "700"), span(107, 198, 142, "UNIVERSITY", 7, m, SANS, "700", track=True))


@tn("Penn State Alumni Association")
def penn_state(k):
    blue = "#1b2585"
    k.face = PALE
    k.add(boxes())
    state(k, blue, 71, 231, 34, 29)
    # a plain shield with the founding year (generic, not the association's mark)
    k.add(path("M22 41H78V84C78 92 74 96 68 99.6L50 110L32 99.6C26 96 22 92 22 84Z", blue),
          span(30, 70, 68, "PS", 24, "#ffffff", OLDSERIF, "700"), rect(26, 74, 48, 1, "#ffffff"),
          "".join(text(x, 89, c, 13, "#ffffff", "400", OLDSERIF) for x, c in zip((32, 44, 56, 68), "1855")))
    die(k, "PS000", 106, 275)
    k.over(span(74, 224, 137, "Penn State Alumni Association", 13, blue, OLDSERIF, "700", small=.8))


@tn("Purdue University")
def purdue(k):
    k.face = "#d3dfda"
    k.add(boxes("#6f7a78"), _locomotive())
    k.add(span(84, 210, 28, "TENNESSEE", 22, "#33393a", SANS, "700"))
    pair(k, "PU", 72, 89, 41, 102, "#262b2d")
    die(k, "0000", 103, 236, 41, 102, "#262b2d")
    k.over(span(80, 223, 131, "PURDUE UNIVERSITY", 15, "#b08a48", SANS, "700"))


@tn("Rhodes College")
def rhodes(k):
    red, white = "#ad2230", "#f1f1f5"
    k.face = "#eef0f7"
    bands(k, 36, 113, red)
    k.add(boxes("#8a1a26"))
    state(k, white, 72, 231, 32, 26, weight="700")
    # a plain quartered shield with an open book (generic, not the college's arms)
    form = "M23 43H73V88C73 97 60 102 48 107C36 102 23 97 23 88Z"
    k.add(path(form, "#141417"), path("M48 43H73V75H48Z", "#c22a34"), path("M23 75H48V107C36 102 23 97 23 88Z", "#c22a34"),
          path(form, "none", stroke="#141417", sw=1.6),
          path("M48 70C44 67 38 67 34 68.6V82C38 80.4 44 80.4 48 83C52 80.4 58 80.4 62 82V68.6C58 67 52 67 48 70Z", "#ffffff", stroke="#141417", sw=1),
          path("M48 70V83", "none", stroke="#141417", sw=.8))
    pair(k, "RC", 82, 99, 44, 107)
    die(k, "0000", 110, 246, 44, 107)
    k.over(span(92, 209, 138, "RHODES", 25, white, OLDSERIF, "700"))


@tn("Sewanee")
def sewanee(k):
    c = "#2a1a7c"
    k.face = PALE
    k.add(boxes("#c3c8d0"))
    state(k, INK, 75, 236, sw=.8)
    k.add(span(19, 132, 82, "SEWANEE", 46, c, OLDSERIF, "700"), rect(19, 87, 113, 2.2, c),
          span(21, 129, 104, "The University of the South", 19, c, OLDSERIF, "400", "italic"))
    die(k, "0", 148, 177)
    pair(k, "SW", 188, 210, sw=4.8)
    die(k, "00", 220, 284)


@tn("Tennessee Wesleyan University")
def tn_wesleyan(k):
    blue = "#2b488c"
    k.face = "#ffffff"
    bands(k, 38, 112, blue)
    k.add(boxes("#8fa1c9"))
    k.add(span(75, 226, 31, "TENNESSEE", 24, "#ffffff", SANS, "700"))
    for over in ((blue, 5.6), ("#ffffff", 3.4), (blue, None)):
        kw = dict(stroke=over[0], sw=over[1]) if over[1] else {}
        k.add(span(9, 43, 84, "T", 46, over[0], SLAB, "700", "italic", **kw), span(28, 76, 101, "W", 44, over[0], SLAB, "700", "italic", **kw))
    die(k, "00000", 104, 276, 45, 105)
    k.over(span(73, 227, 133, "TennesseeWesleyan", 20, "#e6ebf6", SERIF), span(120, 178, 142.6, "UNIVERSITY", 5.6, "#ffffff", SANS, "700", track=True))


@tn("Trevecca Nazarene University")
def trevecca(k):
    p, gold = "#2a1475", "#e6d06a"
    k.face = PALE
    k.add(rect(0, 0, 300, 34, p), rect(0, 34, 300, 3, gold), rect(0, 113, 300, 3, gold), rect(0, 116, 300, 34, p),
          boxes("#9086bd"))
    state(k, "#e9e7f3", 72, 231, 31, 25)
    # a plain purple shield with a gold serif initial (generic, not the university's mark)
    k.add(shield(26, 48, 44, 56, p, gold, 2), span(36, 60, 90, "T", 36, gold, OLDSERIF, "700"))
    pair(k, "TU", 86, 105)
    die(k, "0000", 127, 262)
    k.over(span(72, 180, 141, "TREVECCA", 24, "#ffffff", OLDSERIF),
           span(187, 229, 131, "NAZARENE", 8.6, "#e9e7f3", CONDENSED, "500"), span(187, 229, 141, "UNIVERSITY", 8.6, "#e9e7f3", CONDENSED, "500"))


@tn("Tusculum University")
def tusculum(k):
    dark, red = "#17302b", "#f05247"
    k.face = "#eaf0f0"
    k.add(rect(0, 0, 300, 38, dark), rect(0, 108, 300, 2.4, dark), rect(0, 110.4, 300, 39.6, red))
    k.add(rect(17, 12, 32, 21, "none", rx=4, stroke="#58706a", sw=.9), rect(251, 12, 32, 21, "none", rx=4, stroke="#58706a", sw=.9),
          rect(17, 118, 32, 21, "none", rx=4, stroke="#f7a097", sw=.9), rect(251, 118, 32, 21, "none", rx=4, stroke="#f7a097", sw=.9))
    state(k, red, 69, 232, 33, 26)
    k.add(span(34, 78, 89, "T", 66, red, OLDSERIF, stroke="#eaf0f0", sw=2.4), span(66, 118, 103, "U", 66, red, OLDSERIF, stroke="#eaf0f0", sw=2.4))
    pair(k, "TL", 128, 148)
    die(k, "000", 162, 261)
    k.over(span(92, 212, 137, "Tusculum", 28, dark, OLDSERIF, small=.8), span(98, 204, 145.6, "UNIVERSITY", 7.2, "#f9c4be", OLDSERIF, track=True))


@tn("Union University")
def union(k):
    red, coal = "#b5202c", "#26272b"
    k.face = "#dee0ea"
    k.add(rect(0, 80, 300, 70, k.lin([(0, "#b9bcc9", 0), (1, "#b9bcc9", .8)])), g(_bell_tower(), opacity=.75), boxes("#9a9ead"))
    state(k, INK, 80, 230, 34, 28, sw=.8)
    # quartered shield, small red shield with a temple front, motto ribbon
    cid = k.id("union-shield")
    form = "M31 41H77V72C77 84 66 91 54 97.6C42 91 31 84 31 72Z"
    k.defs.append(f'<clipPath id="{cid}"><path d="{form}"/></clipPath>')
    k.add(f'<g clip-path="url(#{cid})">' + rect(30, 40, 48, 60, "#ffffff") + rect(49.4, 40, 9.2, 60, red) + rect(30, 61, 48, 9, red) + "</g>",
          path(form, "none", stroke=coal, sw=1.3),
          shield(40, 51.6, 28, 34, red, coal, .9),
          path("M47 61.6L54 57.6L61 61.6Z M47.6 73H60.4V74.6H47.6Z M46.6 75.4H61.4V77H46.6Z", "#ffffff"),
          "".join(rect(48.4 + i * 3.4, 62.8, 1.7, 9.4, "#ffffff") for i in range(4)))
    k.add(path("M27 98C20 94 21 89 16 86L24 83.4C27 87 26 91 34 96Z M81 98C88 94 87 89 92 86L84 83.4C81 87 82 91 74 96Z", coal),
          path("M27.6 97C38 105 70 105 80.4 97L82 106C70 114.6 38 114.6 26 106Z", "#b4b7c2", stroke=coal, sw=.9, join="round"),
          arc(54, 60, 46, 49.4, "RELIGIO ET ERUDITIO", 119, 61, 4.7, coal, OLDSERIF, "700", inside=True))
    pair(k, "UU", 111, 130)
    die(k, "0000", 147, 281)
    k.over(span(78, 229, 134, "UNION UNIVERSITY", 18, INK, OLDSERIF))


@tn("University of Tennessee System")
def ut_system(k):
    k.face = "#f7f8f6"
    k.add(rect(0, 41, 300, 68, k.lin([(0, "#f4764f"), (.3, "#f58f68"), (.62, "#f3c3a8"), (.85, "#f7ece6"), (1, "#f7f8f6")], 0, 0, 1, 0)),
          boxes())
    state(k, "#2c2d30", 71, 230, 32, 28)
    k.add(path(slab("U", 9, 47, 46, 55, 11.6), "#ffffff"), path(slab("T", 57, 47, 39, 55, 12), "#ffffff"))
    die(k, "A000", 104, 236)
    pair(k, "UT", 246, 266)
    k.over(span(56, 243, 126, "The University of Tennessee", 14, "#2c2d30", OLDSERIF, "400", small=.8))


@tn("Virginia Tech")
def virginia_tech(k):
    m, o = "#5e1833", "#e8432f"
    k.face = PALE
    k.add(boxes())
    state(k, "#2a1d52", 73, 233, 33, 28)
    k.add(span(12, 83, 67, "Virginia", 25, m, OLDSERIF, stroke=m, sw=.4), span(14, 55, 89, "Tech", 25, m, OLDSERIF, stroke=m, sw=.4),
          path("M58 70H86V92L72 100L58 92Z", m, stroke=o, sw=2.2, join="round"), span(62, 82, 89, "VT", 15, "#ffffff", OLDSERIF, "700"))
    pair(k, "VT", 118, 139, 46, 108)
    die(k, "0000", 149, 283, 46, 108)
    k.over(span(85, 214, 138, "GO HOKIES", 23, m, SANS, "700", "italic", stroke=m, sw=.6))
