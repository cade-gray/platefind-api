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
from tn import tn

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
    """A red boar at a trot, facing right: x 8 to 98, y 48 to 99."""
    red, dark, ink = "#ea2a2e", "#a3151b", INK
    ol = dict(stroke=ink, sw=1.3, join="round")
    out = path("M17 71 C12.5 72 9.5 69.5 10.5 66.5 C11.5 63.8 15 64.6 14.4 67.2", "none", stroke=ink, sw=2.6, cap="round")
    out += path("M17 71 C12.5 72 9.5 69.5 10.5 66.5 C11.5 63.8 15 64.6 14.4 67.2", "none", stroke=red, sw=1.1, cap="round")
    # far legs
    out += path("M58 80 L55.5 87.5 L47.5 91 L45.6 95.6 L52 96.6 L54.2 94.6 L62.6 91.4 L69 80 Z", dark, **ol)
    out += path("M28 78 L35.5 87.6 L37 94.6 L35.8 98.2 L42.6 98.4 L43.4 94.4 L43 86 L45 78 Z", dark, **ol)
    # bristles along the back
    pts = [(23 + i * 3.9, 60.6 - 10.6 * math.sin(math.radians(min(90, 12 + i * 9.6)))) for i in range(13)]
    ridge = f"M{pts[0][0]:.1f} {pts[0][1] + 3:.1f}"
    for a, b in zip(pts, pts[1:]):
        ridge += f"L{a[0] - .6:.1f} {a[1] - 2.2:.1f}L{(a[0] + b[0]) / 2:.1f} {(a[1] + b[1]) / 2 + .4:.1f}"
    out += path(ridge + "L70 60Z", ink, stroke=ink, sw=.6, join="round")
    # body, head, near fore leg and near hind leg in one outline
    out += path("M95.6 71.4 C97.8 72.4 98.2 77.6 96.6 79.6 C94 80 92 80.4 89.6 81.8 C85 84.4 79 85.2 73.6 84.4 C74.6 86.6 76 88 "
                "78 88.6 L85.6 91.4 C87 92 87 95.8 85.8 96.4 L80.4 96 L78.6 93.8 L70.4 92.2 C66.4 91 63.6 88.4 61.8 85.4 "
                "C54.6 88 45.6 88 38.6 85.2 C36 88 32 89.4 27.4 90 L23.4 92.6 L20.4 98 L13.6 97.8 L13.8 94.2 L17.6 91 "
                "C18.6 86.4 17.2 81.6 15.8 77 C14.4 70.6 16.6 64.4 22.6 60.6 C31 55.2 41 52.4 51 52.4 C58.4 52.4 64.4 53.6 "
                "68.8 56 C67.8 53 68.2 50.4 69.4 48.4 C73.6 50.4 77 54.8 78.4 60 C84 64 90 68.6 95.6 71.4 Z", red, **ol)
    # ear, haunch, shoulder, jowl
    out += path("M69.6 50.6 C72.4 53 74.6 56.4 75.6 60 C72.6 59.6 69.8 57.4 69.2 54.6 Z", dark)
    out += path("M30.6 67 C36.6 70.6 38.8 77 36.4 84.4 M22 78.4 C22.6 82.6 25 86 28.6 88 M55.6 63.4 C60.8 67.6 62.8 75.6 61.8 "
                "85.2 M66.4 64.4 C64.8 71 66.8 79 73.4 84.2", "none", stroke=ink, sw=1.1, cap="round")
    out += path("M26 63 C32.6 58.8 42 56.4 51 56.4", "none", stroke="#ff7a70", sw=1.6, cap="round")
    # hooves
    out += path("M80.6 91.2 L85.8 92.6 C86.6 93.6 86.4 95.8 85.8 96.4 L80.4 96 Z M14 94.4 L21.6 95.6 L20.4 98 L13.6 97.8 Z "
                "M46.4 93.8 L52.8 95.8 L52 96.6 L45.6 95.6 Z M36.4 96.2 L43 96.4 L42.6 98.4 L35.8 98.2 Z", ink)
    # snout disc, nostril, mouth, tusk, eye
    out += path("M92.8 70.4 C91.4 73.6 91.4 77.6 92.8 80.4", "none", stroke=ink, sw=.9)
    out += ellipse(95, 75, .8, 1.3, ink)
    out += path("M92 79.8 C87.6 79.4 83.4 79.6 78.6 77.8", "none", stroke=ink, sw=1.2, cap="round")
    out += path("M82.4 79.6 C81.4 76.2 82.2 73 84.8 71.2 C84.8 74.2 85.4 76.8 86.8 79.8 Z", "#ffffff", stroke=ink, sw=.7,
                join="round")
    out += path("M76.4 64.6 L83 67.8 L79.6 69.4 C77.8 68.8 76.6 67 76.4 64.6 Z", "#ffffff", stroke=ink, sw=.8, join="round")
    out += circle(80.2, 67.8, .9, ink)
    out += path("M75.2 62.6 L84.2 67.2", "none", stroke=ink, sw=1.4, cap="round")
    return out


def _eagle():
    """An eagle's head in profile, facing right: x 9 to 84, y 46 to 102."""
    navy = "#16204a"
    out = path("M60 84.6 L68.6 84.8 C74 85.2 76.8 88.2 78 93.6 C82.6 90 85 84.4 84 78 C82.2 68.6 73.6 62.4 63.6 61.4 "
               "C57 66.4 55.4 76.6 57.8 84.4 Z", "#e8872b", stroke=navy, sw=2, join="round")
    out += path("M59 72.6 C66 70.4 74.6 72.6 80 79.4 C76.6 78 70 77.4 64 78.6 C61.6 79 59.6 78.8 58.2 78.2 Z", "#f4ab4e")
    out += path("M57.6 80.2 C64 81 70 80 75.4 81.6", "none", stroke=navy, sw=1.1, cap="round")
    out += path("M66.4 67.4 C68.6 67 70.6 68 71.4 69.8 C69.6 70.2 67.4 69.6 66.4 67.4 Z", navy)
    out += path("M71 61.6 C68.6 54.6 60 49 48.6 47.4 C36.6 46 26 52.6 20.4 63.4 L23 63.6 L16.4 73 L19.6 73 L13.4 83.4 L16.8 83.4 "
                "L9.4 98.6 L18.4 93.4 L20.6 98 L27.4 92.8 L31.4 101 L37 94.4 L42.4 101.8 L46.2 95.4 L54.4 101.4 C52.8 94.6 "
                "54.8 89.6 58.2 84.6 C56.2 77.4 57.6 70.4 62.8 66.4 C66 65.4 69 64 71 61.6 Z", "#ffffff", stroke=navy,
                sw=2.2, join="round")
    out += path("M26 63 C22 71 19 80 17.6 88.6 M33 65 C29 73.6 26.4 82 26 90.4 M41 68 C37.4 76 36 84 36.4 91.6 M49.4 73 C46 80 45 "
                "86.6 46 93", "none", stroke="#b9c3d8", sw=1.5, cap="round")
    out += path("M44.4 57 C50.4 61.6 58 63.4 68.4 62.8 C65.6 65.6 61.6 66.8 57.4 66 C52 65 47.4 61.8 44.4 57 Z", navy)
    out += path("M52.6 65.6 C55 69.8 60 70 62.4 66.4 Z", "#f4ab4e", stroke=navy, sw=.9, join="round") + circle(58, 67, 1.3, navy)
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
    """A roaring lion's head running off the left edge, facing right: to x 108, y 32 to 124."""
    m, gold = "#712c3e", "#fdc80a"
    head = ("M-6 54 L14 49 L8 46 C20 39 36 35.4 50 38 C62 40.4 73 46 80 53.6 L74.6 55 C80 57 86 62 89.6 67 C96 69.4 102.6 75 "
            "105.4 79.6 C106 85 102.4 90 96 92.4 C92 94 89 94.6 87.4 97.4 C86.4 105 83 112 76 117 C70.6 121 63 121.6 57.4 118.4 "
            "C51 108 36 97.6 20 93 C10 90.2 2 89 -6 89 Z")
    out = path(head, "#ffffff", stroke="#ffffff", sw=11, join="round") + path(head, gold, stroke=gold, sw=6.4, join="round")
    out += path(head, "#ffffff", stroke="#ffffff", sw=2.6, join="round") + path(head, m)
    # the pale face: brow, nose bridge, muzzle and cheek
    out += path("M57.6 61 C63.6 57.6 74 58.6 82.6 65.4 C90 68 96.4 71.4 99.4 75.4 C96.6 75.6 95 77.4 95.6 80 C96.6 82.6 99.6 83.6 "
                "102.4 83 C101 86.6 97.6 88.8 93 90.2 C89.6 91.2 87.4 91 85 89.2 C79 85.6 70.6 86.6 63.6 91 C60 93.2 57.6 96 56 "
                "99.4 C55.4 90 51 82.6 43 78 C50.4 75.6 56.6 69.4 57.6 61 Z", "#ffffff")
    # mane locks
    for d in ("M50 62 C40 62 22 63 4 68 C20 66.6 36 67 46.6 70.4 C49 68 50 65 50 62 Z",
              "M45 73.4 C32 71 14 71.6 -2 75 C14 75 30 76.6 39 80 C41.6 78.4 43.6 76 45 73.4 Z",
              "M44 82 C32 79.6 16 80 4 82 C20 83.4 36 88 50 97.6 C49.6 91 47.6 86 44 82 Z",
              "M22 50 C36 44.6 54 45 68 51.6 C54 49.4 38 49.6 22 50 Z"):
        out += path(d, "#ffffff")
    # ear
    out += path("M27.6 57.4 C32.6 50 43 49.4 50.4 56.6 C49.6 58.6 47.6 60 45.4 60.2 C39 56.6 33 56 27.6 57.4 Z", "#ffffff", stroke=m, sw=1.6)
    out += path("M34 55.8 C38.6 53.4 43.4 54 47 57.4 C42.6 56.4 38 55.6 34 55.8 Z", m)
    # eye and brow, nose, whisker marks
    out += path("M66 63.4 C71 66 78 67.4 85.4 70.6 C82 73.8 74.6 73.4 71 69.6 C68.6 67.8 67 65.8 66 63.4 Z", m)
    out += path("M74.4 69.6 C76.6 69.2 79 69.8 81 71 C78.8 72 76 71.6 74.4 69.6 Z", gold)
    out += path("M95.4 74.4 C99.4 74 103.4 76.4 105.4 79.6 C105 82.4 100.6 84 97.4 82.6 C94.6 81 94 77 95.4 74.4 Z", m)
    out += path("M88 73.6 C90.4 77.6 91.4 81.6 90.6 86.6", "none", stroke=m, sw=1, cap="round")
    out += circle(83.4, 82, .8, m) + circle(86.4, 84.6, .8, m) + circle(81.6, 85.2, .8, m)
    # open mouth: tongue, fangs, lower jaw
    out += path("M62.6 95.6 C69 90.4 78 89 84.6 92.6 C86 99 83.4 106 77.4 111.6 C70 108.6 64.4 102.4 62.6 95.6 Z", "#3d1320")
    out += path("M66.4 98 C71 95.6 77 97.6 80.6 102.6 C80 106 78.8 108.6 76.8 110.4 C71.6 107.8 68 103.4 66.4 98 Z", gold)
    out += path("M77.6 91 L85.4 92.4 L82 101 Z M64.6 94.4 L69.4 92 L68.6 98.4 Z", "#ffffff")
    out += path("M74 109.6 L80 108.6 L79.4 101.8 Z", "#ffffff")
    out += path("M61 100 C64 107.6 69.4 112.6 77 114.6 C71.6 118.6 65 119 60.6 116.4 C61.4 111 61.6 105 61 100 Z", "#ffffff")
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
    """An engraved bust of a bearded nineteenth-century man, anonymous: x 8 to 72, y 38 to 116."""
    ink, mid, pale = "#232428", "#6d7077", "#f7f7f5"
    thin = dict(stroke=ink, sw=.45, cap="round")
    # coat, shirt and bow tie
    out = path("M2 118 C5 109 12 105 22 101 L29 97 L44 110 L55 99 L62 103 C69 106 73 111 75 118 Z", ink)
    out += path("M28.6 98 L25.6 104 L39 117 L43.4 109.6 Z M55.4 99.6 L59 105 L48.6 117 L43.4 109.6 Z", "#ffffff", stroke=ink, sw=.7)
    out += path("M43.4 109.6 L35 106.4 L34.6 114 Z M43.4 109.6 L52 106.4 L52.4 114 Z", ink, stroke="#ffffff", sw=.4)
    # neck, ear, face
    out += path("M28 90 L28.4 99 L43 110 L55 100 L55 90 Z", mid)
    out += path("M24.4 69.6 C19.4 65.4 15.6 69.4 16.6 76 C17.4 82.6 21.4 87.8 25.6 85.6 Z", pale, stroke=ink, sw=.8)
    out += path("M22.8 71.6 C19.8 70 18.4 73 19.4 76.6 C20.6 78.4 22 78.4 21.8 81.6 C22.4 83 23.4 83.4 24.4 83", "none", stroke=ink, sw=.6)
    out += path("M23.6 62 C24 52.6 31 47 41 46.8 C51 46.8 57.6 52 58.6 61 C59.2 66 58.6 69 59 72 C60.4 75.4 59.6 77.6 58.4 80 C58 90 55.6 "
                "98 48.6 102 C42 105 33 102.4 29 96 C25.4 89 23.4 74 23.6 62 Z", pale, stroke=ink, sw=.8)
    # hair, parted and swept across, with strand lines
    out += path("M23.8 76 C21.6 73 20 70.4 19.4 67 C17.6 64.6 17.4 61.6 18.2 58.6 C17 55.6 18 52 20.4 50 C20.6 46.4 23.4 43.6 26.8 43 C29 40 33 "
                "38.6 36.4 39.2 C40 36.8 45 36.8 48.2 38.8 C52 38 56 40.4 57.4 43.4 C60.6 45 62.2 48.6 61.6 52 C63.4 54.8 63.6 58.4 62.4 61 "
                "C63 64 62.6 67.4 61 69.8 L59.2 72 C59.4 66 58.4 60.4 55.6 57.4 C52.4 53.4 47 52.6 42.6 50.2 C39.4 53.4 33 54.4 29.6 58 C26.4 62 25.4 68 "
                "23.8 75 Z", "#3f4148", stroke=ink, sw=.8, join="round")
    out += path("M42 49.4 C35.4 50.6 26 53 22 62 M41 47 C33.4 47 25 50 20.6 57 M43.6 45 C36 42.6 27.4 45.4 23 50.6 M44 49.4 C51 49.6 56.6 "
                "53 59.4 59.6 M45 46.8 C52 46.6 58 50 60.4 56 M46 44 C51 43 56 45 58.6 48.6", "none", stroke="#c9ccd2", sw=.6, cap="round")
    # chin-curtain beard, no moustache
    out += path("M24.6 77 C26 84 27.6 89 31 91.4 C34.6 93.4 37 92.8 40 93.6 C43 94.4 46 94.2 49 93.4 C52.6 92.6 55.4 90 56.6 86 C57.6 82.6 "
                "58.2 79 58.8 75.6 C60.4 85 59.6 95.6 54.6 101.4 C50 107.6 38.6 108.4 32.6 103 C26.4 97.4 24 87 24.6 77 Z", "#3f4148", stroke=ink, sw=.8, join="round")
    out += path("M27.6 88 C28.8 93.6 31 98.4 34 101.6 M31.6 93.6 C33 98 35.4 102 38.4 104.4 M37 95.4 C38 99.6 39.6 103 42 105 M43 96.4 C43.4 "
                "100 44 103 45 104.6 M48.6 95.6 C48.6 99.6 48.6 102 48 103.8 M53 93.4 C53 97 52.4 100 51.4 102 M56.8 88 C56.8 92 56 "
                "95.6 54.8 98.4", "none", stroke="#b4b7be", sw=.6, cap="round")
    # brow, deep-set eyes, long nose, set mouth
    out += path("M27.6 67.4 C30 64.2 36 63.4 39.8 66.6 C36 66 32 66.6 28.6 69 Z M45.4 66.6 C48.4 63.6 53.6 63.8 56 67 C52.6 66 49 66 45.8 68 Z",
                ink)
    out += path("M29.6 71.4 C32.4 68.8 36.6 69 38.8 71.6 C36.4 73.6 32.4 73.8 29.6 71.4 Z M46.6 71.4 C48.8 68.8 52.6 68.8 55 71 C52.8 73.4 "
                "49 73.6 46.6 71.4 Z", "#ffffff", stroke=ink, sw=.7)
    out += circle(34.6, 71.1, 1.4, ink) + circle(51, 71, 1.4, ink)
    out += path("M30 75 C33 77 36.6 76.8 39 74.8 M47 75 C49.4 76.6 52.6 76.4 55 74.4", "none", stroke=ink, sw=.6, cap="round")
    out += path("M45.6 68 C45.2 72 46.6 76.6 48 80.4 C48.6 83 46.8 84.4 44.8 84.2 C43 85 41 84.8 39.6 83.8 C38 83.6 37.6 81.6 39 80.4 M41 "
                "68.6 C41.4 73 40.8 77 39 80.4", "none", stroke=ink, sw=.8, cap="round")
    out += path("M36.4 89.4 C39.4 88 42 88.6 43.8 88.8 C46 88.2 48.4 88.2 50.8 89.2 C46.6 90.4 40.6 90.6 36.4 89.4 Z", ink)
    out += path("M36.8 81.8 C34.8 83.8 33.8 86.4 34 89.4 M50 81.4 C51.8 83.4 52.8 85.6 52.8 88.4", "none", stroke=ink, sw=.7, cap="round")
    # engraver's hatching: temple, cheeks, side of the nose, forehead lines
    hatch = "".join(f"M{25.6 + i * .25:.1f} {61 + i * 2.6:.1f}l{4.6 - i * .2:.1f} {1.6 + i * .1:.1f}" for i in range(3, 11))
    hatch += "".join(f"M{58 - i * .1:.1f} {73.4 + i * 2:.1f}l{-4 + i * .3:.1f} {1.8 - i * .1:.1f}" for i in range(6))
    hatch += "".join(f"M{45.8 + i * .4:.1f} {74.6 + i * 1.6:.1f}l-2.2 .8" for i in range(4))
    hatch += "M33 59.4C38 57.8 46 57.6 52 59.4M34 62C39 60.6 46 60.6 51 62M43 64.4l.4 3"
    out += path(hatch, "none", **thin)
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
    bands(k, 39, 110, "#1b2a56")
    k.add(boxes("#55638c"), _eagle())
    state(k, "#cfd6e6", 73, 228, 31, 26)
    pair(k, "CU", 98, 121, 45, 104)
    die(k, "0000", 137, 268, 45, 104)
    k.over(span(72, 230, 133, "CARSON-NEWMAN", 24, "#f2f4f9", CONDENSED, "700"),
           span(88, 214, 144.5, "UNIVERSITY", 8, "#40507c", CONDENSED, "700", track=True))


@tn("Christian Brothers University")
def cbu(k):
    red, grey = "#d9343c", "#b9babf"
    k.face = "#eef0f6"
    k.add(rect(0, 0, 300, 37, grey), rect(0, 37, 300, 2.6, red), rect(0, 110, 300, 2, red), rect(0, 114, 300, 36, red),
          boxes("#7d7f86", tr=False), year("17"))
    k.add(rect(17, 118, 32, 21, "none", rx=4, stroke="#a3222a", sw=.9), rect(251, 118, 32, 21, "none", rx=4, stroke="#a3222a", sw=.9))
    state(k, "#ffffff", 69, 237, 34, 27, HUMANIST, "700")
    # belfry with a ringed cross, lit on the left, over a bar and the letters
    k.add(circle(48.6, 48, 2.6, "none", stroke=red, sw=1), path("M48.6 43.4V55M44.6 48H52.6", "none", stroke=red, sw=1.1),
          path("M48 53.6L36 59.4V62.6L48 57.8Z M34 63.8L48 59V62L35 67Z M35 68L48 63.4V72.4H45.4V72C45.4 66.4 39.4 68 39.4 73.4V76"
               "L35 77.4Z M35 78.6L48 74.6V83H34.6Z", red),
          path("M49.2 53.6L61.2 59.4V62.6L49.2 57.8Z M63.2 63.8L49.2 59V62L62.2 67Z M62.2 68L49.2 63.4V72.4H51.8V72C51.8 66.4 57.8 68 "
               "57.8 73.4V76L62.2 77.4Z M62.2 78.6L49.2 74.6V83H62.6Z", grey),
          rect(15, 82.4, 67, 2.2, red), span(15, 82, 104, "CBU", 25, red, HUMANIST, "700", stroke=red, sw=.7))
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
    k.add(circle(56, 74, 36, "#141014"), circle(56, 74, 33.4, "#e9c27c"), circle(56, 74, 31.6, garnet))
    # two crossed feathers under the letters
    for sx in (1, -1):
        vane = ("M0 0 C7 -3 14 -4 21 -3 L19.6 -1.4 L24 -2 L22.6 -.2 L27 -.2 C22 4 12 6 4 4 Z")
        k.add(f'<g transform="translate({56 - 19 * sx} 94) scale({sx} 1) rotate(-14)">'
              + path(vane, "#ffffff", stroke="#141014", sw=.8, join="round")
              + path("M21 -3 L19.6 -1.4 L24 -2 L22.6 -.2 L27 -.2 C24 2 21.6 3.2 19 4 L17 -3.4 Z", "#141014")
              + path("M-4 2.6 C6 2 14 1 24 -.6", "none", stroke="#8a6a2a", sw=.9, cap="round") + "</g>")
    k.add(span(30, 82, 82, "FSU", 30, "#f3d391", OLDSERIF, "700", stroke="#141014", sw=2.6))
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
    k.add(_wildcat())
    for a, b in ((dict(stroke="#111322", sw=5.4), 0), ({}, 1)):
        k.add(span(27, 51, 97, "U", 38, blue, SLAB, "700", **a), span(41, 73, 114, "K", 40, blue, SLAB, "700", **a))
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
    fade = k.lin([(0, "#211662"), (.35, "#5a2358"), (.62, "#b3202f"), (1, "#8c2548")], 0, 0, 1, 0)
    # the rules are thin rects, not lines: a gradient doesn't paint on a line with no height
    k.add(boxes(x0=13, x1=255), rect(70, 7, 158, 25, fade))
    left = k.lin([(0, "#8c2140"), (.45, "#2b2668"), (1, "#b3202f")], 0, 0, 1, 0)
    right = k.lin([(0, "#b3202f"), (.55, "#2b2668"), (1, "#8c2140")], 0, 0, 1, 0)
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
          path("M96 118C106 112 114 113 122 108C128 104 134 108 140 105C147 101 153 104 160 107C168 104 174 110 184 109C194 110 202 115 212 118Z",
               "#8a2440"), rect(0, 116, 300, 34, wine), boxes("#f3c9c2"))
    k.add(span(68, 235, 31, "TENNESSEE", 25, "#ffffff", SANS, "700", stroke="#ffffff", sw=.9))
    # badge: tower between two ridges
    badge = ("M20 62C27 58 34 57.6 41 61.6L42 55L40.6 52.4L44 48.6L47.6 43.6H52.4L56 48.6L59.4 52.4L58 55L58.8 62C64 57.6 70 57.6 76 60.6C82 56 "
             "88 54 93 57L103 62V90C103 93.6 100.6 95.4 98 96.4L61.5 108.6L25 96.4C22.4 95.4 20 93.6 20 90Z")
    k.add(path(badge, "#ffffff", stroke="#ffffff", sw=4.4, join="round"), path("M20 62C27 58 34 57.6 41 61.6L43 72L20 68Z", "#8d9094"),
          path("M58.6 63C64 57.6 70 57.6 76 60.6L62 71L59 71Z", "#a9acb0"),
          path("M20 69L44 73.4L48.6 78V73L60 74.4C68 71.6 74 62 82 59.6C88 56.6 92 57.4 103 63V90C103 93.6 100.6 95.4 98 96.4L61.5 108.6L25 96.4"
               "C22.4 95.4 20 93.6 20 90Z", wine),
          path("M43.6 72V55.6H56.4V73.6L49 74.6V77Z", wine), path("M40.6 55L44.6 50.4H55.4L59.4 55Z M46 49.6L50 45.6L54 49.6Z", wine),
          path("M46 71.6V61.6C46 58.4 49 58.4 49 61.6V72Z", "#ffffff"), path("M51.6 72V61.6C51.6 58.4 54.6 58.4 54.6 61.6V72Z", "#f58a2c"),
          path("M70 71L82 64M74 72L88 63.6M80 72L92 64.4", "none", stroke="#f07a2a", sw=1.2, cap="round"),
          path("M24 63.6L34 68.6M28.6 61.4L40 68M34 60.4L41.4 65M64 62.6L68 65.6M68.6 60.4L71.4 62.6", "none", stroke="#ffffff", sw=.7))
    k.add(span(26, 97, 89, "Maryville", 15, "#ffffff", OLDSERIF, small=.8), span(43, 80, 96.4, "COLLEGE", 5.6, "#f58a2c", SANS, "700", track=True))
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
    # block M over a U-shaped base, an open book between them
    k.add(path("M23 44H34.6L46.5 52L58.4 44H70V74.6H58.6V60.4L46.5 68.4L34.4 60.4V74.6H23Z", coal),
          path("M23 78H34.4V86.4L46.5 94.4L58.6 86.4V78H70V84C70 97 60 106 46.5 106C33 106 23 97 23 84Z", orange),
          path("M37.6 66L46 71.4V89.6L37.6 84Z", orange), path("M55.4 66L47 71.4V89.6L55.4 84Z", coal))
    die(k, "00000", 104, 276, 44, 103)
    k.over(span(105, 196, 134.6, "Milligan", 22, "#ffffff", OLDSERIF, small=.8), rect(105, 136.6, 91, .5, "#ffffff"),
           span(116, 185, 144.2, "UNIVERSITY", 6.6, "#ffffff", SANS, "400", track=True))


@tn("University of Mississippi")
def ole_miss(k):
    red, navy = "#c82d3b", "#3a4290"
    k.face = PALE
    k.add(boxes(), span(72, 235, 34, "TENNESSEE", 29, navy, OLDSERIF, "400", stroke=navy, sw=.5))
    # oval medallion with a columned front
    k.add(rect(18, 41, 55, 68, red, rx=27.5), rect(19.3, 42.3, 52.4, 65.4, "none", rx=26.2, stroke="#ffffff", sw=1.4),
          path("M28 61.6L45.5 53L63 61.6Z", "#ffffff"), path("M33.4 60L45.5 54.8L57.6 60Z", red),
          rect(28.4, 62.6, 34.2, 3, "#ffffff"), rect(27, 88, 37, 1.5, "#ffffff"), rect(25.6, 90.2, 39.8, 1.3, "#ffffff"),
          "".join(path(f"M{29.4 + i * 5.7:.1f} 67H{33 + i * 5.7:.1f}V68.4H{32.6 + i * 5.7:.1f}L{32.9 + i * 5.7:.1f} 87.4H{29.5 + i * 5.7:.1f}"
                       f"L{29.8 + i * 5.7:.1f} 68.4H{29.4 + i * 5.7:.1f}Z", "#ffffff") for i in range(6)),
          span(34, 57, 100, "1848", 7.6, "#ffffff", OLDSERIF, "400", "italic", track=True))
    die(k, "0000", 93, 228)
    pair(k, "UM", 243, 263)
    word = "'Brush Script MT','Segoe Script','Snell Roundhand',cursive"
    k.over(span(84, 219, 137, "Ole Miss", 37, red, word, "400", stroke=navy, sw=5), span(84, 219, 137, "Ole Miss", 37, red, word, "400",
                                                                                    stroke=red, sw=1.4))


@tn("Mississippi State University")
def mississippi_state(k):
    m = "#7a1f33"
    k.face = PALE
    k.add(boxes(tr=False), year("13"))
    state(k, m, 74, 230, 33, 27, HUMANIST, "700")
    # block M with a straight banner across it
    k.add(path("M23 47H42L52 63L62 47H81V57L78 60V92L81 95V105H60V95L62 92V80L52 95L42 80V92L44 95V105H23V95L26 92V60L23 57Z", m),
          rect(12, 66, 80, 20, PALE, stroke=m, sw=2.4), rect(9, 63, 86, 26, "none", stroke=PALE, sw=1.6),
          span(17, 87, 82.4, "STATE", 19, m, SLAB, "700", stroke=m, sw=.5))
    die(k, "0000", 115, 248, 45, 107)
    pair(k, "MS", 258, 278, 45, 107)
    k.over(span(75, 230, 133, "MISSISSIPPI STATE", 18, m, OLDSERIF, "700"), span(107, 198, 142, "UNIVERSITY", 7, m, SANS, "700", track=True))


@tn("Penn State Alumni Association")
def penn_state(k):
    blue = "#1b2585"
    k.face = PALE
    k.add(boxes())
    state(k, blue, 71, 231, 34, 29)
    k.add(path("M22 41H78V84C78 92 74 96 68 99.6L50 110L32 99.6C26 96 22 92 22 84Z", blue), _statue(),
          rect(22, 65, 56, 1, "#ffffff"), "".join(text(x, 79, c, 14, "#ffffff", "400", OLDSERIF) for x, c in
                                                zip((29, 43, 57, 71), "1855")))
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
    # black shield, red saltire edged in white, a small white charge in each quarter
    cid = k.id("rhodes-shield")
    form = "M23 43H73V88C73 97 60 102 48 107C36 102 23 97 23 88Z"
    k.defs.append(f'<clipPath id="{cid}"><path d="{form}"/></clipPath>')
    k.add(path("M21 94C26 103 36 108.6 48 109.4C60 108.6 70 103 75 94", "none", stroke="#141417", sw=2.2))
    for i in range(9):
        for s in (-1, 1):
            a = math.radians(90 + s * (6 + i * 7.4))
            x, y = 48 + 29 * math.cos(a), 79 + 31 * math.sin(a)
            k.add(ellipse(round(x, 1), round(y, 1), 2.7, 1.4, "#141417", rotate=round(-s * (24 + i * 7.6))))
    k.add(f'<g clip-path="url(#{cid})">' + rect(20, 40, 56, 70, "#141417")
          + path("M20 40L76 104M76 40L20 104", "none", stroke="#ffffff", sw=12.4)
          + path("M20 40L76 104M76 40L20 104", "none", stroke="#c22a34", sw=10.6) + "</g>", path(form, "none", stroke="#141417", sw=1.4))
    w = dict(stroke="#ffffff", sw=.8, cap="round", join="round")
    k.add(path("M48 67.6C45.6 65.6 42.6 65.6 40.6 66.4V77C42.6 76.2 45.6 76.2 48 78.2C50.4 76.2 53.4 76.2 55.4 77V66.4C53.4 65.6 50.4 65.6 48 "
               "67.6Z", "#ffffff", stroke="#141417", sw=1),
          path("M48 67.6V78M42.4 69C44 68.6 45.4 68.8 46.6 69.6M42.4 71.6C44 71.2 45.4 71.4 46.6 72.2M42.4 74.2C44 73.8 45.4 74 46.6 74.8M53.6 "
               "69C52 68.6 50.6 68.8 49.4 69.6M53.6 71.6C52 71.2 50.6 71.4 49.4 72.2M53.6 74.2C52 73.8 50.6 74 49.4 74.8", "none",
               stroke="#141417", sw=.6),
          # a raised bent arm, an owl, a tree and a flower
          path("M46.6 49.2L43.6 55.4C43.2 57 44 58 45.6 58H52.8V53.8H48.6L50 49.8M51 53.8V58", "none", **w),
          path("M46 48.8C45.4 46.6 46.2 45 48 44.8C50.2 44.6 51.2 46 50.8 48C50.6 49.4 49.8 50 48.4 49.8ZM47.4 45.2L47.8 47M49.2 45L49.4 46.8",
               "none", **w),
          path("M27.6 65.6L28.8 67.4H32L33.2 65.6C34.2 69.4 34.2 74.6 32.4 78H28.4C26.6 74.6 26.6 69.4 27.6 65.6ZM27.4 79.4H33.4M30.4 70.2V71.4",
               "none", **w),
          circle(29.2, 69.2, .9, "#ffffff"), circle(31.6, 69.2, .9, "#ffffff"),
          path("M28.8 74.6H32M29 76.4H31.8", "none", **w),
          path("M65.6 80V72M63.4 80.2H67.8M65.6 75.6L63.2 73M65.6 74.6L68 72.2", "none", **w),
          "".join(circle(x, y, 1.5, "#ffffff") for x, y in ((62.2, 72), (61.8, 69.4), (63.2, 67.2), (65.6, 66), (68, 67.2), (69.4, 69.4), (69,
                                                                                                                        72),
                                                            (65.6, 69), (64.2, 70.6), (67.2, 70.8))),
          path("M48 101V96M44.6 95.6H51.4M45.4 95.4C43 92 43 89 43.4 86.6C45.4 88.6 46.4 91 46.6 95M50.6 95.4C53 92 53 89 52.6 86.6C50.6 88.6 "
               "49.6 91 49.4 95M46.6 93C46.4 89.6 47 86.6 48 84.4C49 86.6 49.6 89.6 49.4 93", "none", **w))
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
    # shield outline cut by a cross
    k.add(path("M46.6 48.6L26.6 57V88C26.6 91 48 104 48 104C48 104 69.4 91 69.4 88V57L49.4 48.6", "none", stroke=p, sw=1.2, join="round"),
          path("M44.6 53V60.6H30.4V58.6Z M51.4 53V60.6H65.6V58.6Z M30.4 64.4C35 63.4 40 63 44.6 63V98.4C40 95.4 30.4 89 30.4 86Z M65.6 64.4C61 "
               "63.4 56 63 51.4 63V98.4C56 95.4 65.6 89 65.6 86Z", p))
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
          path("M58 70H86V94L72 101.4L58 94Z", m, stroke=o, sw=2.2, join="round"),
          "".join(rect(x, 73, w, 15, "#ffffff") for x, w in ((61.4, 3), (66, 1.2), (68.4, 1.2), (74.4, 1.2), (76.8, 1.2), (79.6, 3))),
          rect(60.6, 88.4, 22.8, 1, "#ffffff"), span(63, 81.4, 94.8, "1872", 5.2, "#ffffff", OLDSERIF, "700", track=True))
    pair(k, "VT", 118, 139, 46, 108)
    die(k, "0000", 149, 283, 46, 108)
    k.over(span(85, 214, 138, "GO HOKIES", 23, m, SANS, "700", "italic", stroke=m, sw=.6))
