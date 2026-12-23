"""Emblems several states' plates share: animals, plants, scenery, coats of
arms and cause ribbons. Each draws in its own local box, noted on the function;
place it with g(...). Schools' and charities' own marks are never traced."""

import math
import random

from insignia import arc_text
from kit import SANS, SLAB, circle, g, path, poly, rect
from kit import ellipse as _ellipse
from lettering import lab

INK = "#1b1a1c"

def ellipse(cx, cy, rx, ry, fill, opacity=None, rotate=None, stroke=None, sw=None):
    out = _ellipse(cx, cy, rx, ry, fill, opacity, rotate)
    return out.replace("/>", f' stroke="{stroke}" stroke-width="{sw or 1}"/>') if stroke else out


def clip(k, name, d):
    cid = k.id(name)
    k.defs.append(f'<clipPath id="{cid}"><path d="{d}"/></clipPath>')
    return lambda *body: f'<g clip-path="url(#{cid})">' + "".join(body) + "</g>"


def pt(cx, cy, r, a):
    a = math.radians(a)
    return f"{cx + r * math.cos(a):.1f} {cy + r * math.sin(a):.1f}"


def ghost(body, o):
    return f'<g opacity="{o}">{body}</g>'


def scallops(x0, y0, x1, y1, w, h, c, sw=.8, fill="none", o=None):
    """Rows of overlapping feather or scale edges filling a box."""
    out, row, y = "", 0, y0
    while y < y1:
        x, d = x0 - (w / 2 if row % 2 else 0), ""
        while x < x1:
            d += f"M{x:.1f} {y:.1f} Q{x + w / 2:.1f} {y + h * 1.7:.1f} {x + w:.1f} {y:.1f} "
            x += w
        out += path(d, fill, stroke=c, sw=sw)
        y, row = y + h, row + 1
    return ghost(out, o) if o else out


def clouds(spots, c="#ffffff", o=.9):
    out = ""
    for x, y, s in spots:
        out += g("".join(ellipse(a, b, r, r * .72, c) for a, b, r in ((-20, 3, 11), (-8, -3, 13), (7, -5, 15), (21, 2, 12), (0, 5, 22))), x, y, s)
    return ghost(out, o)


def grass(x0, x1, y, h, c, n, seed=1, sw=.6, lean=3):
    r = random.Random(seed)
    d = ""
    for _ in range(n):
        x, t = r.uniform(x0, x1), r.uniform(.5, 1) * h
        d += f"M{x:.1f} {y:.1f} q{r.uniform(-1, 1):.1f} {-t * .6:.1f} {r.uniform(-lean, lean):.1f} {-t:.1f} "
    return path(d, "none", stroke=c, sw=sw, cap="round")


def fir(x, base, h, c):
    d = f"M{x} {base - h:.1f} "
    for i in range(1, 6):
        w, y = h * .056 * i, base - h + h * .185 * i
        d += f"L{x + w:.1f} {y:.1f} L{x + w * .5:.1f} {y - h * .02:.1f} "
    d += f"L{x + h * .03:.1f} {base} L{x - h * .03:.1f} {base} "
    for i in range(5, 0, -1):
        w, y = h * .056 * i, base - h + h * .185 * i
        d += f"L{x - w * .5:.1f} {y - h * .02:.1f} L{x - w:.1f} {y:.1f} "
    return path(d + "Z", c)


def treeline(x0, x1, y, h, c, n, seed=3):
    r = random.Random(seed)
    out = rect(x0, y - h * .3, x1 - x0, h * .4, c)
    for i in range(n):
        x, t = x0 + (x1 - x0) * i / (n - 1), r.uniform(.55, 1) * h
        out += ellipse(round(x + r.uniform(-1, 1), 1), round(y - t * .45, 1), round((x1 - x0) / n * .9, 1), round(t * .55, 1), c)
    return out


def quail(s=1, top_w="#7a4a2a"):
    """A bobwhite in flight, facing left, wings up; about 70 wide."""
    def wing(x, y, a0, a1, n, long, short):
        out = ""
        for i in range(n):
            a, L = a0 + (a1 - a0) * i / (n - 1), long + (short - long) * (i / (n - 1)) ** 1.4
            out += g(path(f"M0 -2 C{L * .4:.1f} -4.4 {L * .85:.1f} -3.6 {L:.1f} 0 C{L * .8:.1f} 3 {L * .4:.1f} 3 0 2 Z", "#8a6f55" if i % 2 else "#a08468", stroke="#4a3423", sw=.5)
                     + path(f"M3 -.4 L{L * .9:.1f} -.2", "none", stroke="#d9c3a4", sw=.5), x, y, rotate=a)
        cov = "".join(ellipse(x + 9 * math.cos(math.radians(a)), y + 9 * math.sin(math.radians(a)), 6, 2.6, "#9a5a30", rotate=a, stroke="#4a2c16", sw=.5) for a in [a0 + (a1 - a0) * q / 4 for q in range(5)])
        return out + cov
    far, near = wing(-2, -2, -128, -176, 9, 40, 20), wing(8, 3, 34, 84, 9, 40, 18)
    body = path("M-16 0 C-10 -8 2 -8 12 -2 C20 2 25 8 28 15 L20 16 C10 20 -4 18 -11 12 Z", "#a5602f", stroke="#4a2c16", sw=.7)
    body += path("M-13 6 C-4 10 8 12 20 12 C10 20 -4 18 -11 12 Z", "#efe2c8")
    body += "".join(path(f"M{x} {y} l1.6 2 l1.6 -2", "none", stroke="#3c2414", sw=.8) for x, y in ((-8, 9), (-3, 11), (2, 12), (7, 13), (-5, 14), (0, 15), (5, 15.6), (12, 13)))
    body += path("M-6 -4 L2 2 M0 -5 L9 2 M7 -3 L15 5 M14 1 L21 9", "none", stroke="#6a3a1a", sw=1.2)
    head_ = ellipse(-17, -2, 8, 7, "#6b3a1e") + path("M-25 -2 C-23 -6 -14 -8 -9 -5 C-13 -4 -18 -3 -24 0 Z", "#fdf8ea") + path("M-24 1 C-21 6 -14 7 -10 4 C-13 1 -18 0 -24 1 Z", "#fdf8ea")
    head_ += path("M-26 -1.4 L-19 -3 L-10 -1 L-18 1.4 Z", "#33200f") + path("M-25 -2 L-29 .6 L-24.4 2 Z", "#3a3028") + circle(-20, -2, 1, "#0f0a06") + circle(-20.3, -2.3, .35, "#ffffff")
    return g(far + body + near + head_, s=s)


def deer(c="#a9713a", dk="#6a4220", w="#f6ecd8"):
    """A whitetail buck in full run, facing right; about 62 wide, 58 tall."""
    legs = path("M-14 6 C-22 8 -30 13 -37 21 L-39.6 20 C-34 11 -28 5 -20 0 Z M12 6 C18 10 24 12 31 11 L36 15 L34.6 17 L29.6 14 C22 16 14 14 8 9 Z", dk)
    legs += path("M-16 2 C-22 10 -24 18 -30 25 L-32 24.4 C-29 16 -26 6 -22 -2 Z M8 6 C13 14 20 17 26 18 L30 23 L28.4 24.6 L24 20.6 C16 20 8 16 3 9 Z", c, stroke=dk, sw=.5)
    body = path("M-22 -5 C-16 -10 -4 -9 6 -9 C11 -12 14 -18 16 -24 L24 -22 C22 -14 19 -4 15 4 C12 10 6 10 0 8 C-8 7 -14 9 -19 7 C-24 4 -25 -1 -22 -5 Z", c, stroke=dk, sw=.6, join="round")
    body += path("M-14 7 C-6 6 4 7 12 7 C8 10.4 -2 9.4 -14 7 Z", w) + path("M16 -14 C18 -13 19 -11 18 -8 L14 0 C13 -5 14 -10 16 -14 Z", w)
    body += path("M-21 -5 C-26 -8 -30 -13 -31 -18 C-26 -17 -21 -12 -19 -7 Z", w, stroke=dk, sw=.6)
    hd = path("M15 -24 C15 -29 19 -31 23 -30 L34 -24.6 C35 -22.6 34 -21 32 -21 L25 -20.6 C21 -19 17 -20 15 -24 Z", c, stroke=dk, sw=.6) + path("M27 -20.8 C30 -22 33 -22.4 34 -22 L32 -20.8 Z", w)
    hd += path("M17 -28 L10 -31 L14.6 -25.6 Z", c, stroke=dk, sw=.6) + circle(24, -26.6, 1, "#160f08") + circle(34, -23.8, .9, "#160f08")
    ant = path("M20 -30 C17 -36 18 -42 25 -45 M18.6 -36 L13.4 -41 M18.8 -40 L17.6 -46 M22.4 -30.4 C26 -34 29 -38 30.4 -45 M27.2 -35.6 L33 -38 M29.4 -40 L34.4 -43", "none", stroke="#cdb58c", sw=1.5, cap="round")
    return legs + body + ant + hd


def turkey():
    """A strutting gobbler, facing right, fan spread; about 34 across."""
    fan = "".join(path(f"M0 0 L{17 * math.cos(math.radians(a - 5)):.1f} {17 * math.sin(math.radians(a - 5)):.1f} A17 17 0 0 1 {17 * math.cos(math.radians(a + 5)):.1f} {17 * math.sin(math.radians(a + 5)):.1f} Z",
                       "#8a4a28" if i % 2 else "#73391d", stroke="#3a1c0e", sw=.4) for i, a in enumerate(range(172, 372, 11)))
    fan += path("M-14 2 A14 14 0 0 1 14 -1", "none", stroke="#2a150a", sw=1.8) + path("M-16.6 2 A16.6 16.6 0 0 1 16.6 -1", "none", stroke="#dcb98e", sw=1.3)
    out = fan + ellipse(1, 5, 9.6, 8.6, "#2f221c") + path("M-7 4 C-4 10 2 12 8 9 M-7 0 C-3 4 3 5 9 3", "none", stroke="#7a5a3a", sw=.9)
    out += path("M7 2 C11 -1 11 -5 9 -8 C10 -11 14 -10 14 -7 C15 -2 13 4 10 7 Z", "#c8303a") + ellipse(12, -8, 2.4, 2, "#9fc4dc") + path("M14 -8.4 L17 -7 L14 -6.6 Z", "#d9a03a") + circle(12.4, -8.4, .5, "#111111")
    return out + path("M-2 13 L-2 18 M3 13 L3 18 M-4 18 L0 18 M1 18 L5 18", "none", stroke="#a5703a", sw=1.1)


def fish(k, name, back, side, belly, spots, fins, edge, halo=None, seed=3, n=60, vermic=None):
    """A trout standing on its tail, head up and left; drawn along x, head at
    the left, about 100 long and 30 deep."""
    d = "M-50 3 C-46 -5 -36 -12 -22 -14 C-4 -17 18 -12 38 -4 L44 -3 L44 4 L38 5 C20 13 0 17 -18 15 C-32 13 -44 9 -50 3 Z"
    inside = clip(k, name, d)
    r = random.Random(seed)
    out = path("M42 -3 C48 -8 53 -14 59 -16 C57 -8 57 8 60 17 C53 14 48 9 42 4 Z", fins, stroke=edge, sw=.8) + path("M46 -3 L57 -12 M47 0 L57 1 M46 3 L57 12", "none", stroke=edge, sw=.6)
    out += path("M-8 -14 C-4 -23 4 -26 11 -24 C11 -19 13 -15 15 -12 Z", back, stroke=edge, sw=.8) + path("M-4 -15 L2 -23 M2 -14 L7 -23 M7 -13 L11 -21", "none", stroke=edge, sw=.6)
    out += path("M28 -8 C31 -13 35 -13 37 -11 L34 -5 Z", side, stroke=edge, sw=.6)
    out += path("M-24 13 C-20 20 -13 25 -6 25 C-8 20 -10 17 -11 14 Z M4 15 C8 22 15 25 21 23 C19 19 18 15 16 12 Z M25 9 C29 16 34 18 39 16 C37 12 36 9 35 6 Z", fins, stroke=edge, sw=.8)
    out += path("M-22.6 13.6 C-18 20 -12 24.6 -6 25 M5.4 15.4 C10 22 16 25 21 23 M26 9.4 C30 15.6 34.6 18 39 16", "none", stroke="#ffffff", sw=1.1)
    out += path(d, k.lin([(0, back), (.4, side), (.66, belly), (1, "#f8e6cc")]), stroke=edge, sw=.9)
    marks = ""
    if vermic:
        for _ in range(26):
            x, y = r.uniform(-34, 38), r.uniform(-14, -6)
            marks += path(f"M{x:.1f} {y:.1f} q2 {r.choice((-1.6, 1.6))} 4 0 t4 0", "none", stroke=vermic, sw=1)
    for _ in range(n):
        x, y = r.uniform(-30, 40), r.uniform(-9, 7)
        c = r.choice(spots)
        if halo and c == spots[0]:
            marks += circle(round(x, 1), round(y, 1), 1.9, halo)
        marks += circle(round(x, 1), round(y, 1), round(r.uniform(.8, 1.3), 1), c)
    out += inside(marks, path("M-50 -8 C-36 -14 -30 -8 -29 2 C-29 8 -31 12 -34 16 L-54 16 L-54 -8 Z", back, .5))
    out += path("M-31 -10 C-26 -4 -26 6 -32 11.6", "none", stroke=edge, sw=1.2) + path("M-50 3 C-46 5 -42 6 -37.4 5.6", "none", stroke=edge, sw=1.2, cap="round")
    return out + circle(-40, -2.6, 2.3, "#f0c84a", stroke=edge, sw=.6) + circle(-40, -2.6, 1.2, "#0f0d0a") + circle(-40.5, -3.1, .4, "#ffffff")


def bass(k):
    """A largemouth leaping, back curved to the left, jaws gaping up and right."""
    e = "#2c2a16"
    d = ("M66 35 C57 34 45 39 36 47 C26 56 19 70 20 86 C21 100 28 109 38 114 C46 118 54 118 61 115 L62 107 C54 108 48 104 45 97 C43 90 45 84 48 78 C54 74 60 69 64 62 "
         "C68 58 72 55 75.4 52 L73.4 49.4 C69 51 64 51.6 60 50.4 C60 45 63 40 67.6 37 Z")
    inside = clip(k, "bass", d)
    fin = "#7a7240"
    out = path("M24 62 C19 62 15 65 12 70 C15 71 16 72 16 74 C13 76 11 80 11 84 C14 84 16 85 17 87 C15 90 15 94 17 97 C20 96 22 96 24 98 Z", fin, stroke=e, sw=.8, join="round")
    out += path("M13 70 L22 71 M12 84 L21 82 M17 96 L23 92 M16 74 L21 76", "none", stroke=e, sw=.6)
    out += path("M59 106 C64 104 69 101 73 96 C75 101 74 106 72 110 C75 114 76 118 75 123 C69 122 63 120 58 116 Z", fin, stroke=e, sw=.8, join="round") + path("M61 109 L72 100 M62 111 L72 110 M61 113 L73 121", "none", stroke=e, sw=.6)
    out += path("M45 96 C49 97 53 101 54 106 C50 107 47 105 45 102 Z M40 111 C40 116 43 120 47 122 C49 119 49 117 48 115 Z", fin, stroke=e, sw=.7)
    out += path(d, k.lin([(0, "#45431f"), (.4, "#85803f"), (.66, "#cfc58c"), (1, "#f4eed6")], x2=1, y2=.35), stroke=e, sw=1, join="round")
    out += inside(scallops(14, 36, 70, 120, 4.2, 2.8, "#4a4420", .5, o=.55), path("M36 50 C27 62 24 78 28 94 C32 106 44 112 60 112", "none", .75, "#2b2910", 3.4).replace("/>", ' stroke-dasharray="7 2.4"/>'),
                  path("M60 50 C64 51.6 70 51 75 49 L77 54 L64 66 L50 80 C46 74 50 66 56 62 Z", "#f1ead0"), path("M67 34 C57 34 47 39 42 46 C46 54 48 58 47 66 C52 66 57 62 60 58 L60 50 C60 44 63 40 68 37 Z", "#77713a"))
    out += path("M66.6 36.4 C62 40 59.6 45 60 50.4 C64 51.6 69.6 51 73.6 49.4 C70 46 67.6 41.6 66.6 36.4 Z", "#5c1f1c") + path("M61.4 48.6 C62 44 64 40 66.4 37.4 C67.6 41.6 69.6 45.6 72.6 48.6 C69 50 65 50 61.4 48.6 Z", "#c0625a")
    out += path("M67.4 35 C61.6 39 58.8 45 59.4 51", "none", stroke="#cfc58c", sw=2.2, cap="round") + path("M60 51 C65 52.4 71 51.4 75.4 49.8 C75 53 71 56 67 57.6 C64 56 61 54 60 51 Z", "#ded5a4", stroke=e, sw=.8, join="round")
    out += path("M59.4 51 C57 53 55 53 53.6 52", "none", stroke=e, sw=1, cap="round") + path("M47 47 C51 55 51 62 45 70 C49 71 55 68 59 63", "none", stroke=e, sw=1.2, cap="round")
    out += path("M45 71 C51 73 54 79 53 86 C47 84 43 78 45 71 Z", "#9a9252", stroke=e, sw=.8) + path("M46.6 73.6 L51.6 84 M48.6 74 L52.8 82", "none", stroke=e, sw=.5)
    return out + circle(54.6, 42.6, 2.5, "#e9c84a", stroke=e, sw=.7) + circle(54.8, 42.6, 1.3, "#0f0d08") + circle(54.3, 42, .45, "#ffffff")


def monarch(o="#e8701c", o2="#f6a63a", ink="#16110f"):
    """A monarch at rest, wings closed upright, facing right; 60 by 66."""
    fore = "M22 24 C12 10 -4 -8 -22 -30 C-30 -33 -34 -26 -31 -16 C-28 -4 -18 8 -6 16 C4 21 14 24 22 24 Z"
    hind = "M22 25 C8 22 -8 18 -20 6 C-29 6 -30 18 -25 27 C-20 36 -10 38 0 35 C10 32 18 28 22 25 Z"
    out = path(hind, ink)
    out += "".join(path(d, o2) for d in ("M16 24.6 C8 23 1 21 -4 18 C-3 23 2 26 8 27 Z", "M-7 17 C-12 14.6 -16 12 -19 9.4 C-22 13 -22 18 -20 22 C-14 23 -7 22 -5 21 Z",
                                          "M12 28 C6 28.6 0 27.4 -4 24 C-5 28 -3 31 0 32 C5 31.6 9 30 12 28 Z", "M-7 25 C-11 26 -16 26 -19 25 C-18 29 -13 33 -7 33.4 C-5 31 -6 28 -7 25 Z"))
    out += path(fore, ink)
    out += "".join(path(d, o) for d in ("M17 21 C7 12 -5 0 -15 -13 C-12 -2 -6 7 2 13 C7 17 12 20 17 21 Z", "M-17 -14 C-20 -18 -23 -22 -25 -24 C-28 -20 -26 -12 -22 -5 C-20 -8 -18 -11 -17 -14 Z",
                                         "M-14 -7 C-17 -4 -19 -3 -20 -2 C-16 5 -10 10 -4 13 C-6 8 -11 0 -14 -7 Z", "M12 21 C6 20 0 17 -3 13.6 C1 15 7 18 12 21 Z"))
    dots = ((-29, -19), (-28, -12), (-25.4, -6), (-22, .6), (-17, 6.4), (-11, 11.4), (-26.6, 12), (-26.6, 18), (-24.4, 24), (-20, 29.6), (-13.6, 33.6), (-6, 34.8), (-27, -27), (-23, -28.4), (2, 34))
    out += "".join(circle(x, y, 1, "#ffffff") for x, y in dots)
    out += path("M20 22 C23 19 27 20 29 24 C32 30 31 38 27 43 C24 38 21 32 20 26 Z", ink) + circle(26.4, 19.6, 3, ink) + path("M27 17.6 C30 13 33 11 37 10 M28.4 18 C33 15.6 36 16 40 16", "none", stroke=ink, sw=.9, cap="round")
    return out + "".join(circle(x, y, .6, "#ffffff") for x, y in ((25, 24), (27.6, 26), (25.6, 29), (27, 18.6))) + path("M27 26 L33 30 M28 30 L33 36 M26 36 L30 42", "none", stroke=ink, sw=.9)


def dolphin(c="#8d99a5", dk="#4d5964", belly="#e6eaee"):
    """A bottlenose rising from the water, beak up and right; 44 by 80."""
    out = path("M-16 40 C-20 22 -20 2 -12 -14 C-8 -24 -1 -31 8 -34 L20 -41 C23 -42 24 -39 22 -37 C20 -33 17 -30 15 -27 C17 -22 16 -14 14 -6 C12 10 14 26 20 40 Z", c, stroke=dk, sw=1, join="round")
    out += path("M20 -37 C16 -33 12 -30 10 -27 C9 -16 5 -6 4 6 C3 20 6 32 10 40 L20 40 C14 26 12 10 14 -6 C16 -14 17 -22 15 -27 C18 -31 20 -34 21.6 -36.6 Z", belly)
    out += path("M9 -28 C13 -30.6 17 -34 20.6 -37.6", "none", stroke=dk, sw=.8) + path("M-18 6 C-26 8 -31 14 -33 22 C-27 21 -21 20 -18 18 Z", c, stroke=dk, sw=.9) + path("M3 0 C10 4 14 12 14 20 C8 19 2 12 0 5 Z", c, stroke=dk, sw=.9)
    return out + circle(5, -25, 1.4, "#14181c") + circle(4.6, -25.4, .4, "#ffffff") + path("M-9 -14 C-12 0 -12 18 -10 34", "none", .6, "#c4ccd4", 2.4, cap="round")


def ribbon(x, y, h, c, dk, lean=0):
    """An awareness ribbon: loop on top, crossed tails; about .62h wide."""
    s = h / 100
    out = path("M-6 46 L-34 92 L-18 100 L8 58 Z", dk) + path("M-20 6 C-34 20 -30 34 -20 46 L14 100 L32 92 L-6 36 C-14 24 -12 16 -8 10 Z", c)
    out += path("M20 6 C34 20 30 34 20 46 L8 62 L-4 44 L6 30 C12 20 12 16 8 10 Z", c) + path("M-20 6 C-14 -4 14 -4 20 6 L13 20 C8 10 -8 10 -13 20 Z", dk)
    return g(out, x, y, s, rotate=lean)


def scroll(cx, cy, w, h, body, fill, edge, ink, size, drop=.5):
    """A curved motto ribbon with turned-up ends."""
    a, d = w / 2, h * drop
    out = path(f"M{cx - a} {cy - h * .7:.1f} L{cx - a - h * .9:.1f} {cy - h * 1.2:.1f} L{cx - a - h * .3:.1f} {cy - h * .2:.1f} L{cx - a - h * .7:.1f} {cy + h * .5:.1f} L{cx - a} {cy + h * .5:.1f} Z "
               f"M{cx + a} {cy - h * .7:.1f} L{cx + a + h * .9:.1f} {cy - h * 1.2:.1f} L{cx + a + h * .3:.1f} {cy - h * .2:.1f} L{cx + a + h * .7:.1f} {cy + h * .5:.1f} L{cx + a} {cy + h * .5:.1f} Z", fill, stroke=edge, sw=.5)
    out += path(f"M{cx - a} {cy - h * .6:.1f} Q{cx} {cy + h * .4 + 2 * d:.1f} {cx + a} {cy - h * .6:.1f} L{cx + a} {cy + h * .5:.1f} Q{cx} {cy + h * 1.5 + 2 * d:.1f} {cx - a} {cy + h * .5:.1f} Z", fill, stroke=edge, sw=.6)
    if not body:
        return out
    r = w * w / (8 * (d + h * .5))
    span = math.degrees(w * .86 / r)
    return out + arc_text(body, r, 180, size, ink, span=span, family=SANS, inside=True, cx=cx, cy=cy + h * .5 + d - r + size * .02)


def cyclist(c, wheel=None):
    """A racer on the drops, facing left; 90 wide and 88 tall."""
    w = wheel or c
    out = "".join(circle(x, 66, 19, "none", stroke=w, sw=3) for x in (20, 84)) + "".join(circle(x, 66, 2.6, w) for x in (20, 84))
    out += path("M20 66 L32 34 L68 34 L52 64 L32 34 M68 34 L84 66 L52 64 M30 34 L28 28 L20 28 C16 28 17 34 21 35", "none", stroke=c, sw=2.8, cap="round", join="round") + path("M66 34 L64 27 M58 26 L71 25", "none", stroke=c, sw=3, cap="round")
    out += path("M20 -8 C20 -16 28 -20 36 -18 C41 -16 43 -12 43 -8 L41 -4 C40 2 36 5 32 5 L30 8 L25 6 L26 2 L23 1 Z", c)
    out += path("M34 4 C44 -6 60 -4 72 6 C78 12 80 20 76 27 L62 28 C54 26 48 20 44 14 L36 22 L30 30 L22 32 L20 28 L27 25 L32 14 Z", c)
    return out + path("M62 24 C54 30 46 36 42 42 C46 50 50 56 53 62 L58 74 L44 76 L43 72 L50 70 L46 62 C40 54 34 46 32 42 C34 34 46 26 56 20 Z", c)


def coat(shield_fill, trim, body="", crest="", w=19, h=26):
    """A plain heater shield with a crest above it; local origin at its middle."""
    d = f"M{-w} {-h * .62:.1f} C{-w * .5:.1f} {-h * .5:.1f} {-w * .2:.1f} {-h * .55:.1f} 0 {-h * .74:.1f} C{w * .2:.1f} {-h * .55:.1f} {w * .5:.1f} {-h * .5:.1f} {w} {-h * .62:.1f} L{w} {h * .1:.1f} C{w} {h * .55:.1f} {w * .5:.1f} {h * .8:.1f} 0 {h} C{-w * .5:.1f} {h * .8:.1f} {-w} {h * .55:.1f} {-w} {h * .1:.1f} Z"
    return crest + path(d, shield_fill, stroke=trim, sw=1.6, join="round") + body


def helm(c, dk):
    """A knight's closed helmet, 16 wide, base at the origin."""
    return path("M-7 0 C-8.6 -6 -7 -13 0 -14 C6 -13.6 8.4 -9 7.6 -5 L9 -3 L6 -1.6 L6 0 Z", c, stroke=dk, sw=.8) + path("M-1 -7.4 L8 -7 M0 -5 L8 -4.4 M-7 -3 L5 -2", "none", stroke=dk, sw=.7) + path("M-2 -14 C-8 -20 -12 -14 -10 -8 C-9 -11 -6 -13 -2 -14 Z", c, stroke=dk, sw=.6)


def torch(h, c, dk, fl="#e8582c", fl2="#f7c52c"):
    return path(f"M-1.4 0 L1.4 0 L2.6 {-h * .6:.1f} L-2.6 {-h * .6:.1f} Z M-4 {-h * .6:.1f} L4 {-h * .6:.1f} L3 {-h * .7:.1f} L-3 {-h * .7:.1f} Z", c, stroke=dk, sw=.5) + path(f"M-3 {-h * .7:.1f} C-5 {-h * .84:.1f} -1 {-h * .86:.1f} -1 {-h * 1.02:.1f} C2 {-h * .94:.1f} 4 {-h * .82:.1f} 3 {-h * .7:.1f} Z", fl) + path(f"M-1.4 {-h * .7:.1f} C-2 {-h * .8:.1f} 0 {-h * .82:.1f} .2 {-h * .9:.1f} C1.6 {-h * .82:.1f} 1.8 {-h * .76:.1f} 1.4 {-h * .7:.1f} Z", fl2)


def laurel(cx, cy, r, c, dk, a0, a1, n=11, s=1):
    out = ""
    for i in range(n):
        a = a0 + (a1 - a0) * i / (n - 1)
        x, y = [float(q) for q in pt(cx, cy, r, a).split()]
        out += "".join(g(path("M0 0 C2 -2.6 5 -2.6 7 0 C5 1.6 2 1.6 0 0 Z", c, stroke=dk, sw=.4), x, y, s, rotate=a + (90 if a1 > a0 else -90) + t) for t in (-32, 32))
    return out


def compass(gold="#e2c33a", navy="#24306e", letter=True):
    """The square and compasses, 66 wide and 76 tall, origin at the middle."""
    sq = path("M0 38 L-32 6 L-27 1 L0 27 L27 1 L32 6 Z", gold, stroke=navy, sw=1.3, join="round") + "".join(path(f"M{s * (5 + i * 5)} {28 - i * 4.8 + 3} l{s * 3} 3.2", "none", stroke=navy, sw=.7) for s in (-1, 1) for i in range(5))
    leg = path("M-2 -30 L3 -28 L-15 4 L-29 34 L-24 8 Z", gold, stroke=navy, sw=1.3, join="round") + path("M-3 -22 L-15 -1 M-6 -21 L-17 0", "none", stroke=navy, sw=.6) + path("M-19.6 10 L-30 36 L-16.6 9 Z", navy)
    out = sq + leg + g(leg, s=-1, sy=1) + circle(0, -32, 5.6, gold, stroke=navy, sw=1.3) + circle(0, -32, 2.6, "#ffffff", stroke=navy, sw=.9)
    return out + (lab(0, 14, "G", 24, gold, 17, SLAB, "800", stroke=navy, sw=2.2) + lab(0, 14, "G", 24, gold, 17, SLAB, "800") if letter else "")


def soccer_ball(cx, cy, r, dark="#2c3440"):
    """A paneled soccer ball."""
    pent = lambda x, y, q, rot, sq=1: g(poly([(round(q * math.cos(math.radians(a)), 1), round(q * math.sin(math.radians(a)), 1)) for a in range(0, 360, 72)], dark), x, y, 1, sq, rotate=rot)
    out = circle(cx, cy, r, "#eef1f4") + pent(cx, cy, r * .34, -90)
    seams = ""
    for a in range(-90, 270, 72):
        seams += f"M{pt(cx, cy, r * .34, a)} L{pt(cx, cy, r * .66, a)} L{pt(cx, cy, r * .82, a + 24)} L{pt(cx, cy, r * .82, a + 48)} L{pt(cx, cy, r * .66, a + 72)} "
    out += path(seams, "none", stroke="#9aa4b0", sw=max(.6, r * .025), join="round")
    for a in range(-90, 270, 72):
        out += path(f"M{pt(cx, cy, r * .66, a)} L{pt(cx, cy, r * .8, a + 20)} L{pt(cx, cy, r * .995, a + 15)} A{r} {r} 0 0 0 {pt(cx, cy, r * .995, a - 15)} L{pt(cx, cy, r * .8, a - 20)} Z", dark)
    return out


def dimples(cx, cy, r, step=3.6):
    out = ""
    n = int(r / step) + 1
    for j in range(-n, n + 1):
        for i in range(-n, n + 1):
            x, y = (i + (j % 2) / 2) * step, j * step * .87
            d = math.hypot(x, y) / r
            if d < .97:
                q = 1.0 + .12 * d
                out += ellipse(round(cx + x * q, 1), round(cy + y * q, 1), 1.35, 1.2, "#b4b8be", .5) + ellipse(round(cx + x * q - .3, 1), round(cy + y * q - .35, 1), 1, .8, "#f7f8fa", .55)
    return out
