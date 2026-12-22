"""Arkansas specialty plates, drawn against the Department of Finance and
Administration's specialty plate pages (dfa.arkansas.gov/specialty-plates/<slug>/).

This module holds the shared frame (used by ar_wildlife, ar_college,
ar_military and ar_orgs) and the first twenty plates. Everything is in the
kit's 300x150 units, measured on the state's images:

  wordmark()      the heavy "Arkansas" lettering, a leaf for the arm of the r
  frame()         face + wordmark + two decal boxes + four bolt holes
  number()        the serial, fitted between two x positions
  stacked()       the two small letters one above the other before a serial
  bottom()        the line along the bottom, fitted to a width
  diamond_base()  sky-blue base, grey diamond between the halves of the serial
  maroon_base()   white base under a maroon band with a white wordmark
  white_base()    plain white base with a navy wordmark
"""

import math
import random

from kit import (CONDENSED, OLDSERIF, SANS, SCRIPT, SERIF, circle, drawn, ellipse, esc, g, line,
                 mountains, path, poly, rect, star, text, W)
import shapes as sh

AR = "Arkansas"
INK = "#141414"
NAVY = "#2e2f7c"      # wordmark and bottom line on the plain white bases
MAROON = "#8e0a26"    # top band, and the serial on the plain white bases
CRIMSON = "#a3082f"   # wordmark on the sky-blue base
BLUE = "#2b4ea0"      # serial under the maroon band
LEAF = "#3fa535"      # the leaf in the wordmark where the plate prints it green


def ar(design):
    return drawn(AR, design)


# ---------------------------------------------------------------- lettering

# The wordmark's letters in a 410x100 box (baseline 98, x-height 28).
_A = "M2 98 C15 81 25 55 33 20 C34 11 34 5 29 0 L55 0 L87 98 L66 98 L55 59 L28 59 C22 75 18 91 25 98 Z M31 50 L51 50 L41 17 Z"
_R = "M79 28 L99 28 L99 35 C96 38 94 42 93 47 L99 45 L99 86 C99 92 102 96 105 98 L80 98 L84 80 L84 48 C84 39 83 32 79 28 Z"
_K = ("M106 2 L128 2 L128 26 C124 29 118 30 112 30 C112 17 111 7 106 2 Z "
      "M113 48 C120 47 125 42 128 35 L128 60 C140 49 149 37 143 28 L167 28 C157 37 147 47 141 56 L168 98 L148 98 "
      "L128 64 L128 86 C128 93 130 96 132 98 L108 98 C112 94 113 88 113 78 Z")
_LEAF = "M96 45 C99 36 104 32 114 32 C122 32 126 31 129 28 C127 38 121 46 114 46 C107 46 104 40 96 45 Z"
_LOW_A = ("M36 98 L35 90 C29 96 23 100 15 100 C6 100 0 93 0 85 C0 75 6 70 14 66 C24 61 35 58 35 49 L35 42 "
          "C35 36 32 32 27 32 C22 32 20 36 19 40 C18 46 14 49 10 49 C5 49 2 45 2 40 C2 32 12 27 28 27 "
          "C43 27 50 32 50 44 L50 84 C50 91 51 95 53 98 Z "
          "M34 62 C23 66 17 72 17 81 C17 87 21 91 26 91 C31 91 34 87 34 81 Z")
_N = ("M212 28 L230 28 L230 36 C236 31 244 26 253 26 C263 26 269 33 269 44 L269 86 C269 92 270 96 272 98 L254 98 "
      "L254 48 C254 40 250 36 244 36 C237 36 231 40 231 48 L231 87 C231 92 232 96 234 98 L212 98 "
      "C215 94 216 89 216 82 L216 44 C216 36 215 31 212 28 Z")
_S = ("M38 29 L38 47 C34 38 29 34 23 34 C19 34 16 37 16 41 C16 57 42 56 42 78 C42 91 32 100 18 100 "
      "C11 100 5 98 0 95 L0 76 C4 87 11 93 18 93 C22 93 25 90 25 85 C25 70 0 67 0 46 C0 34 8 27 20 27 "
      "C27 27 33 28 38 29 Z")


def _cap(color, d, dx=0, edge=None, ew=0):
    p = (f'<path d="{d}" fill="{color}" fill-rule="evenodd"'
         + (f' stroke="{edge}" stroke-width="{ew}" paint-order="stroke"' if edge else "") + "/>")
    return f'<g transform="translate({dx} 0)">{p}</g>' if dx else p


def wordmark(fill=INK, x=150, y=44, w=164, h=36, leaf=None, edge=None, ew=4):
    """"Arkansas" centred on x, standing on baseline y, w wide and h tall.
    `leaf` colours the leaf alone; `edge` puts an outline behind the letters."""
    parts = ((_A, 0), (_R, 0), (_K, 0), (_LOW_A, 158), (_N, 0), (_S, 274), (_LOW_A, 314), (_S, 368))
    body = ""
    if edge:
        body += "".join(_cap(edge, d, dx, edge, ew * 2) for d, dx in parts)
    body += "".join(_cap(fill, d, dx) for d, dx in parts) + _cap(leaf or fill, _LEAF)
    return g(body, round(x - w / 2, 2), round(y - h * .98, 2), round(w / 410, 4), round(h / 100, 4))


# Advance widths of Helvetica Bold / Arial Bold in em, to fit serials to a width.
_ADV = dict(zip("ABCDEFGHIJKLMNOPQRSTUVWXYZ",
                (.722, .722, .722, .722, .667, .611, .778, .722, .278, .556, .722, .611, .833, .722, .778, .667, .778,
                 .722, .667, .611, .722, .667, .944, .667, .667, .611)))


def _fitted(chars, x0, x1, y, cap, fill, bold, family, weight, edge=None, ew=0):
    """Capitals `cap` tall running exactly from x0 to x1. Every character is
    set in its own cell, like plate dies: nearly equal widths, even gaps."""
    size = cap / .716
    cells = [(c, _ADV.get(c, .278 if c in " -." else .556)) for c in chars]
    wide = [{" ": .34, "I": .32, "1": .5, "-": .34, ".": .2}.get(c, .35 + .5 * a) for c, a in cells]
    gap = .1
    unit = (x1 - x0) / (sum(wide) + gap * (len(chars) - 1))
    back = front = ""
    x = x0
    for (c, a), w in zip(cells, wide):
        if c != " ":
            sx = w * unit / (a * size)
            base = (f'x="0" y="{y}" font-family="{family}" font-size="{size:.2f}" font-weight="{weight}" '
                    f'text-anchor="middle" textLength="{a * size:.1f}" lengthAdjust="spacingAndGlyphs" '
                    f'stroke-linejoin="round"')
            tr = f'<g transform="translate({x + w * unit / 2:.2f} 0) scale({sx:.4f} 1)">'
            if edge:
                back += f'{tr}<text {base} fill="{edge}" stroke="{edge}" stroke-width="{bold + ew * 2}">{esc(c)}</text></g>'
            front += f'{tr}<text {base} fill="{fill}" stroke="{fill}" stroke-width="{bold}">{esc(c)}</text></g>'
        x += (w + gap) * unit
    return back + front


def number(k, chars, x0, x1, fill=INK, y=117, cap=60, bold=1.2, edge=None, ew=1, family=SANS, weight="700"):
    """The serial: capitals `cap` tall on baseline y, filling x0..x1 exactly.
    A space in `chars` leaves a gap. `edge` outlines it (ew units)."""
    k.over(_fitted(chars, x0, x1, y, cap, fill, bold, family, weight, edge, ew))


def stacked(k, letters, x, fill=INK, top=57, y=117, w=17, bold=.8, family=SANS, weight="700", edge=None, ew=.8):
    """Two letters one above the other, w wide, centred on x, from `top` down to baseline y."""
    cap = (y - top) * .44
    for i, ch in enumerate(letters):
        ww = w * (.3 if ch == "I" else 1)
        k.over(_fitted(ch, x - ww / 2, x + ww / 2, round(top + cap if i == 0 else y, 2), cap, fill, bold, family,
                       weight, edge, ew))


def bottom(k, body, fill=NAVY, w=150, size=13, x=150, y=138, family=SANS, weight="700", style=None, caps=False,
           edge=None, ew=.8):
    """The line along the bottom, exactly w wide and centred on x. `caps` sets
    lower-case letters as small capitals."""
    if caps:
        inner = "".join(esc(c) if not c.islower() else f'<tspan font-size="{size * .78:.2f}">{esc(c.upper())}</tspan>'
                        for c in body)
    else:
        inner = esc(body)
    st = f' font-style="{style}"' if style else ""
    ed = f' stroke="{edge}" stroke-width="{ew * 2}" stroke-linejoin="round" paint-order="stroke"' if edge else ""
    k.over(f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
           f'text-anchor="middle" textLength="{w}" lengthAdjust="spacingAndGlyphs"{st}{ed}>{inner}</text>')


# ---------------------------------------------------------------- frame and bases

HOLES = (62.5, 237.5)


def holes(k, fill="#ffffff", stroke="#8f8f8f", xs=HOLES, top=16, low=134, r=3.2, over=True):
    """The four bolt holes. Pass top=None or low=None to leave a pair out."""
    put = k.over if over else k.add
    for y in (top, low):
        if y is not None:
            put(*(circle(x, y, r, fill, stroke=stroke, sw=.8) for x in xs))


def boxes(k, stroke="#8f8f8f", fill="none", left=True, right=True, y=13, w=42.5, h=30, sw=.9):
    """The two registration-decal boxes in the top corners."""
    if left:
        k.add(rect(14.5, y, w, h, fill, stroke=stroke, sw=sw))
    if right:
        k.add(rect(243, y, w, h, fill, stroke=stroke, sw=sw))


def frame(k, face="#ffffff", head_fill=INK, box="#8f8f8f", hole="#ffffff", hole_edge="#8f8f8f", head_x=150, head_y=44,
          head_w=164, head_h=36, leaf=None, edge=None, ew=4, left=True, right=True, box_fill="none"):
    """Face, wordmark, decal boxes and bolt holes. Call it after the background
    art. box=None leaves the boxes out, hole=None the bolt holes."""
    k.face = face
    if box:
        boxes(k, box, box_fill, left, right)
    if hole:
        holes(k, hole, hole_edge)
    k.add(wordmark(head_fill, head_x, head_y, head_w, head_h, leaf, edge, ew))


def diamond(k, cx=150, top=56, w=76, h=61, opacity=1):
    """The state gem: a brilliant-cut diamond seen from the side, in greys."""
    tops = [(20, 0), (40, 0), (60, 0), (80, 0)]
    girdle = [(0, 22), (17, 24), (34, 25), (50, 25.5), (66, 25), (83, 24), (100, 22)]
    tip = (50, 100)
    out = poly([(20, 0), (80, 0), (100, 22), tip, (0, 22)], k.lin([(0, "#e9eaeb"), (.3, "#d3d5d7"), (1, "#c3c6c9")]))
    # crown: triangles between the table edge and the girdle
    shades = ("#f7f8f8", "#c9ccce", "#eceded", "#d6d8da", "#f9f9f9", "#cfd1d3", "#e6e7e8", "#bfc2c5", "#f2f3f3")
    tri = [(girdle[0], tops[0], girdle[1]), (tops[0], girdle[1], girdle[2]), (tops[0], tops[1], girdle[2]),
           (tops[1], girdle[2], girdle[3]), (tops[1], tops[2], girdle[3]), (tops[2], girdle[3], girdle[4]),
           (tops[2], tops[3], girdle[4]), (tops[3], girdle[4], girdle[5]), (tops[3], girdle[5], girdle[6])]
    out += "".join(poly(t, c) for t, c in zip(tri, shades))
    # pavilion: long facets running to the point, each split light and dark
    pav = ("#e4e6e7", "#b4b8bb", "#f6f7f7", "#c5c8ca", "#dcdedf", "#f1f2f2", "#b9bcbf", "#eceeee", "#cdd0d2", "#f8f8f8",
           "#bcbfc2", "#dfe1e2")
    for i in range(6):
        (x0, y0), (x1, y1) = girdle[i], girdle[i + 1]
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        out += poly([(x0, y0), (mx, my), tip], pav[i * 2]) + poly([(mx, my), (x1, y1), tip], pav[i * 2 + 1])
    for i in range(1, 6):
        x0, y0 = girdle[i]
        out += poly([(x0 - 7, y0), (x0 + 7, y0), (x0 + (50 - x0) * .42, y0 + (100 - y0) * .42)], "#ffffff", .55)
    out += path("M0 22 C30 27 70 27 100 22", "none", stroke="#ffffff", sw=1.4)
    k.add(g(out, cx - w / 2, top, w / 100, h / 100, opacity=None if opacity == 1 else opacity))


def diamond_base(k, left="000", right="AAA", body=None, body_fill=INK, body_w=154, size=14.5, sky="#93d8f7",
                 low="#ffffff", head=CRIMSON, box="#7f8a90", fill=INK, stone=1):
    """Sky-blue base fading to white with the grey diamond between the two
    halves of the serial. `body` is the plain bottom line, if there is one
    (plates with a printed strip draw it themselves, about x 68-230, y 121-141)."""
    diamond(k, 150, 56, 76, 61, stone)
    frame(k, k.lin([(0, sky), (.42, "#cfeefb"), (.8, low), (1, low)]), head, box=box, hole_edge="#8b979e")
    if left:
        number(k, left, 19, 138, fill)
    if right:
        number(k, right, 172, 280, fill)
    if body:
        bottom(k, body, body_fill, body_w, size)


def maroon_base(k, chars=None, x0=20, x1=282, body=None, body_fill=MAROON, body_w=148, size=15, band=MAROON,
                fill=BLUE, style=None):
    """White base under a maroon band holding a white wordmark."""
    k.add(rect(0, 0, W, 50, band))
    frame(k, "#ffffff", "#ffffff", box="#6d0719", hole_edge="#9a9a9a", head_x=146, head_y=43, head_w=143, head_h=32)
    if chars:
        number(k, chars, x0, x1, fill, y=118)
    if body:
        bottom(k, body, body_fill, body_w, size, style=style)


def white_base(k, chars=None, x0=28, x1=236, body=None, body_fill=NAVY, body_w=148, size=13.5, head=NAVY, fill=MAROON,
               head_x=146, head_w=141, head_h=31, head_y=42.5, family=SANS):
    """Plain white base: navy wordmark, maroon serial, a line along the bottom."""
    frame(k, "#ffffff", head, box="#b4b4b4", head_x=head_x, head_y=head_y, head_w=head_w, head_h=head_h)
    if chars:
        number(k, chars, x0, x1, fill, y=116)
    if body:
        bottom(k, body, body_fill, body_w, size, family=family)


def _frame0(k, face="#ffffff", head_fill=INK, boxes=True, box="#8f8f8f", head_x=150, head_y=36, size=37,
          holes=True, hole="#8f8f8f"):
    k.face = face
    if boxes:
        k.add(rect(12, 10, 35, 24, "none", stroke=box, sw=1.2), rect(253, 10, 35, 24, "none", stroke=box, sw=1.2))
    if holes:
        k.add(circle(51, 13, 2.6, "none", stroke=hole, sw=1), circle(249, 13, 2.6, "none", stroke=hole, sw=1))
    k.head("Arkansas", head_y, size, head_fill, OLDSERIF, "900", -1.4, x=head_x, fit=None, stroke=head_fill, sw=1.3)


def _dots0(k, y=137, xs=(51, 249), fill="none", stroke="#8f8f8f"):
    for x in xs:
        k.add(circle(x, y, 2.6, fill, stroke=stroke if fill == "none" else None, sw=1))


def _number0(k, chars, x=190, fill=INK, size=64, sx=.6, y=100, stack=None, stack_fill=None):
    k.serial(x, y, size, fill, chars=chars, sx=sx, family=SANS, weight="700", ls=0, stack=stack, stack_fill=stack_fill)


def _stacked0(k, letters, x, top, fill, size=24, gap=26, scale=1.5, family=SANS, weight="700", sx=.85):
    for i, ch in enumerate(letters):
        k.add(text(x, top + 4 + i * gap * 1.12, ch, size * scale, fill, weight, family, sx=sx))


# ---------------------------------------------------------------- plates

def _blades(seed, n, x0, x1, base, lo, hi, colors, w=2.2, lean=9):
    """Grass: n tapering blades rooted along `base` between x0 and x1."""
    rnd = random.Random(seed)
    out = ""
    for i in range(n):
        x = x0 + (x1 - x0) * (i + rnd.random()) / n
        h = lo + (hi - lo) * rnd.random()
        d = (rnd.random() - .5) * 2 * lean
        ww = w * (.6 + .7 * rnd.random())
        out += path(f"M{x - ww / 2:.1f} {base} C{x - ww / 2:.1f} {base - h * .5:.1f} {x + d * .3:.1f} {base - h * .8:.1f} "
                    f"{x + d:.1f} {base - h:.1f} C{x + d * .4 + ww * .6:.1f} {base - h * .75:.1f} {x + ww / 2:.1f} "
                    f"{base - h * .45:.1f} {x + ww / 2:.1f} {base} Z", colors[int(rnd.random() * len(colors))])
    return out


def _coneflower(cx, cy, r, petal="#e3bfe0", edge="#c493c4", cone="#c4602a", dark="#8a3a18", n=11):
    """A purple coneflower: drooping petals under a spiky dome centred on (cx, cy)."""
    out = ""
    for i in range(n):
        t = i / (n - 1) * 2 - 1
        ex, ey = cx + t * r * 2.35, cy + r * (2.55 - 1.15 * t * t)
        bx, by = cx + t * r * .8, cy + r * .55
        nx, ny = (ey - by) * .13, -(ex - bx) * .13
        mx, my = (bx + ex) / 2 + t * r * .28, (by + ey) / 2 - r * .3 * abs(t)
        out += path(f"M{bx - nx * .5:.1f} {by - ny * .5:.1f} C{mx - nx * 1.5:.1f} {my - ny * 1.5:.1f} {ex - nx * 1.3:.1f} "
                    f"{ey - ny * 1.3 - 1:.1f} {ex:.1f} {ey:.1f} C{ex + nx * 1.3:.1f} {ey + ny * 1.3 - 1:.1f} {mx + nx * 1.5:.1f} "
                    f"{my + ny * 1.5:.1f} {bx + nx * .5:.1f} {by + ny * .5:.1f} Z",
                    petal if i % 2 else "#f0dcf0", stroke=edge, sw=.35)
        out += path(f"M{bx:.1f} {by:.1f} Q{mx:.1f} {my:.1f} {ex:.1f} {ey - 1:.1f}", "none", stroke=edge, sw=.35)
    out += path(f"M{cx - r} {cy + r * .55} C{cx - r * 1.1} {cy - r * .5} {cx - r * .5} {cy - r} {cx} {cy - r} "
                f"C{cx + r * .5} {cy - r} {cx + r * 1.1} {cy - r * .5} {cx + r} {cy + r * .55} "
                f"C{cx + r * .5} {cy + r * .95} {cx - r * .5} {cy + r * .95} {cx - r} {cy + r * .55} Z", cone)
    spikes = ""
    for row in range(5):
        for j in range(9):
            t = (j + (row % 2) * .5) / 8.5 * 2 - 1
            yy = cy + r * (.7 - row * .36) - r * .18 * (1 - t * t)
            xx = cx + t * r * (.92 - row * .06 - (.28 if row == 4 else 0))
            spikes += f"M{xx:.1f} {yy:.1f} l{t * .9:.1f} {-r * .24:.1f} "
    return out + path(spikes, "none", stroke=dark, sw=.7, cap="round") + path(
        spikes, "none", stroke="#ef9a4a", sw=.35, cap="round", opacity=.9)


def _thistle(cx, cy, r, seed=1):
    """A clover-like bloom: a scaly teal cone in a fringe of curling pink florets."""
    rnd = random.Random(seed)
    out = ellipse(cx, cy + r * .35, r * 1.05, r * .85, "#b04a9c")
    for i in range(46):
        a = math.radians(-12 + 204 * i / 45)
        rr = r * (.95 + .4 * rnd.random())
        x0, y0 = cx + r * .45 * math.cos(a), cy + r * .1 + r * .45 * math.sin(a)
        x1, y1 = cx + rr * 1.05 * math.cos(a), cy + r * .15 + rr * math.sin(a)
        out += path(f"M{x0:.1f} {y0:.1f} Q{(x0 + x1) / 2 + 2 * math.sin(a):.1f} {(y0 + y1) / 2 - 1.5:.1f} {x1:.1f} {y1:.1f}",
                    "none", stroke=("#e08ad0", "#c85ab4", "#f0b4e4")[i % 3], sw=1.3, cap="round")
        if i % 5 == 0:
            out += circle(round(x1, 1), round(y1, 1), .8, "#f0b83a")
    out += path(f"M{cx - r * .58} {cy + r * .1} C{cx - r * .62} {cy - r * .7} {cx - r * .3} {cy - r * .95} {cx} {cy - r * .98} "
                f"C{cx + r * .3} {cy - r * .95} {cx + r * .62} {cy - r * .7} {cx + r * .58} {cy + r * .1} "
                f"C{cx + r * .4} {cy + r * .6} {cx - r * .4} {cy + r * .6} {cx - r * .58} {cy + r * .1} Z", "#5f8f7e")
    sc = ""
    for row in range(6):
        for j in range(5):
            x = cx + (j - 2 + (row % 2) * .5) * r * .24
            y = cy + r * (.35 - row * .23)
            if abs(x - cx) < r * (.56 - max(0, row - 3) * .12):
                sc += f"M{x - r * .1:.1f} {y:.1f} Q{x:.1f} {y - r * .22:.1f} {x + r * .1:.1f} {y:.1f} "
    return out + path(sc, "none", stroke="#a9cdbd", sw=.7) + path(sc, "none", stroke="#2f5a4c", sw=.35, opacity=.8)


def _bumblebee(s=1.0):
    """A bumble bee on a bloom, seen from above and behind; about 34x26, body centred on (0, 0)."""
    wing = "#c9c3a8"
    vein = "#6a6040"
    out = "".join(path(d, "none", stroke="#1a1712", sw=1.1, cap="round", join="round") for d in (
        "M-6 2 L-12 5 L-14 11", "M-5 6 L-10 11 L-10 15", "M6 2 L11 5 L14 9", "M6 6 L10 10 L11 14"))
    for m in (1, -1):
        out += g(path("M3 -5 C8 -12 18 -15 24 -12 C26 -9 20 -4 12 -2 C8 -1 4 -2 3 -5 Z", wing, .82, stroke=vein, sw=.5)
                 + path("M4 -5 C10 -8 17 -11 23 -11.5 M7 -5 C12 -5 17 -7 20 -8 M12 -7.5 L14 -4 M17 -10 L18 -6.5", "none",
                        stroke=vein, sw=.4), 0, 0, m, 1)
    out += path("M-7 0 C-8 8 -5 15 0 17 C5 15 8 8 7 0 C4 -3 -4 -3 -7 0 Z", "#1f1c1a")
    out += path("M-7.3 3.4 C-3 5.6 3 5.6 7.3 3.4 L7.2 6.4 C3 8.4 -3 8.4 -7.2 6.4 Z", "#ecc94a")
    out += path("M-5 11.2 C-2 12.6 2 12.6 5 11.2", "none", stroke="#6a6560", sw=.7)
    out += ellipse(0, -4, 6.8, 5.6, "#efd05c") + ellipse(0, -3.6, 2.9, 2.6, "#2a2420")
    out += path("M-4 -9 C-4 -13 4 -13 4 -9 C3 -7 -3 -7 -4 -9 Z", "#1f1c1a") + path("M-2 -12 L-5 -16 M2 -12 L5 -16", "none", stroke="#1f1c1a", sw=.8, cap="round")
    out += circle(-3, -10, 1, "#5a5650") + circle(3, -10, 1, "#5a5650")
    return g(out, 0, 0, s)


def _painted_bunting(k):
    """A male painted bunting perched on a stem, back turned, looking right; at plate size."""
    blue = k.lin([(0, "#2f7fd6"), (.45, "#1c4fc0"), (1, "#1a2a86")], x1=.7, y1=0, x2=.2, y2=1)
    back = k.lin([(0, "#6fae35"), (.35, "#c9dc3a"), (.7, "#eef04e"), (1, "#c2c832")], x2=1, y2=0)
    red = k.lin([(0, "#e8552c"), (.6, "#d23f22"), (1, "#a8331f")])
    wing = k.lin([(0, "#6e4a3c"), (.5, "#a9705c"), (1, "#7d7484")], x2=.7, y2=1)
    out = path("M44 106 C42 122 40 138 38 152 L62 152 C62 136 63 122 60 110 Z", k.lin([(0, "#7a3a28"), (1, "#4a2a26")]))
    out += path("M47 114 L43 152 M50.5 114 L48 152 M54 116 L53 152 M57.5 116 L58 152", "none", stroke="#a85a40", sw=.8)
    out += path("M49 114 L45.6 152 M52.4 116 L50.6 152 M56 118 L55.6 152", "none", stroke="#2e1a1a", sw=.6)
    # stem the bird grips
    out += path("M-2 74 C8 92 20 122 27 152", "none", stroke="#4c5a20", sw=5.4) + path(
        "M-1 73 C9 92 20.5 121 27.8 152", "none", stroke="#a4b04a", sw=2)
    # underparts, showing below the wing and at the vent
    out += path("M9 52 C5 66 9 82 20 96 C30 107 46 113 55 124 C57 127 58.6 129 60 131 C63 121 62 108 57 100 L20 56 Z", red)
    out += path("M9 72 C12 82 18 91 26 98 M12 68 C15 79 22 88 30 96 M52 112 L58 124 M55 108 L60 120", "none", stroke="#8c2a18", sw=.7)
    # far wing
    out += path("M49 62 C56 62 62 74 64 88 C66 100 64 110 60.5 117 C55 110 52 96 50 84 Z", "#34343c")
    out += path("M55 66 C59 74 60.5 82 59.5 90 C58 88 54 88 53 86 C55 80 56 74 55 66 Z", "#8f8648")
    out += path("M55 98 C58 101 61 101 64 99 M55.6 103 C58 106 61 106 64 104 M57 108 C59 110.4 61 110.4 63 109", "none", stroke="#8f93ab", sw=.8)
    # near wing: coverts, then long folded primaries
    out += path("M12 58 C12 72 20 84 28 94 C36 105 47 113 55 115 C57.6 112 57 104 54.6 98 C53 88 46 77 38 73 C30 68 20 62 12 58 Z", wing)
    for i in range(5):
        x, y = 18 + i * 3.6, 72 + i * .8
        out += path(f"M{x:.1f} {y:.1f} C{x + 8:.1f} {y + 14:.1f} {44 + i * 1.7:.1f} {111 - i * 4.4:.1f} {55 + i * .2:.1f} {113 - i * 3.6:.1f}",
                    "none", stroke="#dcc0b4" if i % 2 else "#4a2e2a", sw=.8)
    out += path("M36 73 C44 74 51 86 54 98 C48 94 40 84 34 74 Z", "#a9a8c4") + path(
        "M37 75 C44 80 49 88 52 95", "none", stroke="#6c6a8a", sw=.8)
    # mantle
    out += path("M9 38 C6 47 7 56 12 62 C16 70 25 76 33 76 C41 77 45 70 51 68 C56 67 61 70 63 74 C62 60 54 46 43 37 C32 33 17 34 9 38 Z", back)
    out += path("M10 41 C7 49 8 57 12 62 C14 62 15 60 14 57 L17.4 60 L16.6 54 L20 56 L17.6 50 L20 50 C18 45 14 41 10 41 Z", "#a8604a", .8)
    out += path("M10.6 46 L12 53 M13.4 45 L15.4 52", "none", stroke="#d98a70", sw=.7, cap="round")
    out += path("M20 44 L24 56 M26 42 L31 57 M32 42 L38 58 M38 43 L45 58 M43 44 L52 60 M18 62 L24 70 M26 62 L31 71 M34 62 L39 70 M50 58 L58 67",
                "none", stroke="#8f9c1e", sw=.7, cap="round", opacity=.8)
    out += path("M23 42 L28 55 M29 42 L35 57 M35 42 L42 57 M41 43 L49 58", "none", stroke="#fbfb9c", sw=.7, cap="round", opacity=.9)
    # throat, head
    out += path("M41 30 L47.6 29.6 C45.6 34 44 39 45 44.6 C41 42 39 36 41 30 Z", "#e0705a")
    out += path("M7.6 39.6 C10 29 18 14.4 31 12.4 C40 11.2 46 15.4 49 20 L45 30 C42 33 42 39 45.4 45 C39 40.6 32 38.4 25 38.6 "
                "C19 38.6 12 40.6 7.6 39.6 Z", blue)
    out += path("M12 36 C16 27 22 19 30 16 M16 37 C20 29 25 23 31 20 M22 36.6 C25 31 28 28 32 26.6 M29 37 C32 33 35 30.6 39 30 M36 14.4 C40 14.6 43 16 45 18.4 "
                "M35 38 C37 35 39 33.6 40.6 33", "none", stroke="#58a4ea", sw=.7, cap="round", opacity=.85)
    out += path("M14 37.6 C17 31 22 24 28 20.6 M19 37.4 C23 31 26 27.6 31 24.6 M26 37 C29 33.4 32 30.8 36 29.4", "none", stroke="#142066", sw=.6, cap="round", opacity=.8)
    out += path("M42.6 20.6 C45 19 47 19 48.6 20 L45 30 C42.6 28 41.4 24 42.6 20.6 Z", "#8893a8", .8)
    # bill
    out += path("M46.6 19.4 C52 18.6 57.4 21.6 60.6 26 C56 24 51 24.6 44.4 26.6 C43.8 23.6 44.6 20.8 46.6 19.4 Z", "#c2c8d2")
    out += path("M44.4 26.6 C51 24.6 56 24 60.6 26 C56.6 29.6 50.6 31.4 45 30.4 C44 29.4 44 28 44.4 26.6 Z", "#eef0f4")
    out += path("M44.4 26.6 C51 24.6 56 24 60.6 26", "none", stroke="#5c6470", sw=.7) + ellipse(48.6, 21.6, .9, .6, "#3a4250", rotate=30)
    # eye
    out += ellipse(36.4, 21.2, 4.3, 3.7, "#e58d94", rotate=8) + circle(36.6, 21.2, 2.9, "#17120f") + circle(37.6, 20.2, .9, "#ffffff")
    # legs and toes round the stem
    leg = "#6d7388"
    out += path("M24 100 C19 95 14 87 9 82", "none", stroke=leg, sw=2.6, cap="round") + path(
        "M9 82 C5 80 1 81 -1 84 M9 82 C6 84 3 87 1 90 M9 82 C8 78 6 76 3 76", "none", stroke=leg, sw=1.9, cap="round")
    out += path("M41 114 C37 121 32 126 26 129", "none", stroke=leg, sw=2.6, cap="round") + path(
        "M26 129 C22 128 19 129 17 132 M26 129 C24 134 22 137 18 137 M26 129 C28 133 27 137 24 140", "none", stroke=leg, sw=1.9, cap="round")
    return out


@ar("Game and Fish Commission conservation")
def game_and_fish(k):
    green = ("#3f7f2e", "#5f9f38", "#7fbb4a", "#2f6a3a", "#4f9a56", "#93c25c")
    k.add(rect(0, 0, W, 26, k.lin([(0, "#e6a8d6"), (.5, "#eebfd4"), (1, "#cdb2dc")])),
          path("M60 5 C100 1 150 9 210 4 M180 12 C220 8 260 13 300 8 M120 17 C150 14 170 18 200 15", "none", stroke="#f8e2cc", sw=1.6, opacity=.45, cap="round"),
          path("M52 24 C70 17 82 23 96 20 C112 17 122 23 138 21 C156 17 168 23 184 20 C204 15 214 23 232 20 C252 15 270 23 300 17 L300 34 L52 34 Z", "#7d9088"),
          rect(0, 27, W, 40, k.lin([(0, "#b9c25a"), (.4, "#a3c454"), (1, "#74b04a")])),
          rect(0, 62, W, 90, k.lin([(0, "#6caa46"), (.5, "#4c8f3e"), (1, "#2f6d36")])))
    k.add(_blades(3, 60, -4, 66, 96, 60, 92, ("#5d7044", "#6f8a48", "#4f7a34", "#7d9a50", "#8a6f86"), 1.6, 4),
          _blades(5, 60, 60, 304, 104, 36, 58, ("#8fc05a", "#a6cc66", "#77b04c", "#6aa448"), 1.6, 5))
    for x, y, h in ((53, 34, 20), (60, 30, 24), (71, 27, 22), (86, 15, 22), (86, 43, 14), (78, 10, 26), (206, 47, 34), (160, 48, 20)):
        k.add(line(x, y + h, x, y + h + 26, "#7a9a4a", 1), path(f"M{x - 2.4} {y + h} C{x - 3} {y + h * .4} {x - 1.6} {y} {x} {y} C{x + 1.6} {y} {x + 3} {y + h * .4} {x + 2.4} {y + h} Z", "#e09ad0"),
              path(" ".join(f"M{x - 2.6} {y + 3 + i * 3} l5.2 -1.4" for i in range(int(h / 3) - 1)), "none", stroke="#f6cdea", sw=.8))
    k.add(rect(0, 56, W, 94, k.lin([(0, "#6caa46", 0), (.3, "#5a9c40", 1), (1, "#2a6632")])))
    k.add(_blades(11, 46, 60, 304, 152, 54, 94, green, 4, 14))
    k.add(line(242, 40, 246, 150, "#4f8a3a", 2.2), line(282, 64, 284, 150, "#4f8a3a", 2), line(77, 80, 82, 150, "#4f8a3a", 2.4), line(125, 78, 124, 150, "#4f8a3a", 2.4))
    k.add(_coneflower(283, 55, 8.6, n=9), _coneflower(242.5, 25, 11.5, n=13))
    k.add(_thistle(127, 62, 14, 4), _thistle(77, 66, 15.5, 2))
    k.add(g(_bumblebee(.62), 76.5, 52, 1, rotate=8))
    k.add(_blades(21, 40, -4, 304, 153, 18, 48, green, 5, 18))
    # the sunflower and second bee under the serial's right end
    petals = "".join(g(path("M0 0 C5 -5 14 -7 25 -2 C27 0 25 2 24 3 C14 7 5 5 0 0 Z", c, stroke="#c98f1e", sw=.4) + path("M4 0 L20 0", "none", stroke="#d89a26", sw=.5),
                       246, 141, 1, rotate=a) for a, c in ((-150, "#f0c63a"), (-118, "#f6d656"), (-86, "#f2cc40"), (-54, "#f8de6a"), (-24, "#f2cc40"), (8, "#f6d656"), (32, "#e8b830"), (172, "#e8b830")))
    k.add(petals, ellipse(243, 143, 13, 6, "#c87a1e"))
    k.over(g(_bumblebee(1.0), 241, 130, 1, rotate=24))
    k.add(_painted_bunting(k))
    k.add(rect(7.5, 7, 43, 32, "none", stroke="#3a3a4a", sw=.6, opacity=.45), rect(247.5, 7, 43, 32, "none", stroke="#8a6a9a", sw=.6, opacity=.7))
    frame(k, "#5a9a40", "#4c2a63", box=None, hole=None, head_x=149.5, head_y=39.3, head_w=147, head_h=36.4)
    holes(k, xs=(59, 240), stroke="#2a2a2a", top=11, low=None, r=3.6)
    holes(k, xs=(59,), stroke="#2a2a2a", top=None, low=138.6, r=3.6)
    stacked(k, "GF", 109.5, "#1c191b", top=46, y=117.4, w=21, bold=1.6)
    number(k, "AAAA", 133, 287, "#1c191b", y=117.4, cap=71, bold=2)
    bottom(k, "Arkansas Game and Fish Commission", "#f5de5a", 152, 10.5, 149, 140.5, CONDENSED, edge="#2f5a2a", ew=.5)


def _razorback(red="#c4202e", dark="#8f1420"):
    """A running wild boar facing right with a bristling back; at plate size (x 10-127, y 58-115)."""
    ink = "#1a1012"
    hoof = "#1a1012"
    out = ""
    # far legs, darker, behind the body
    out += path("M88 96 C94 99 99 102 103 107 L108 110 L106 114 L99 112 C93 108 86 106 79 104 Z", dark, stroke=ink, sw=1.8, join="round")
    out += path("M103 107 L108 110 L106 114 L99 112 Z", hoof)
    out += path("M34 90 C32 97 26 101 20 104 L15 108 L18 111.6 L25 109 C33 107 41 104 46 100 Z", dark, stroke=ink, sw=1.8, join="round")
    out += path("M20 104 L15 108 L18 111.6 L25 109 Z", hoof)
    # tail
    out += path("M31 77 C27 73 21 74 21 78 C21 82 27 82 26 78 C24 74 17 76 14 80 L9.6 79 L11.6 82.6 L9 85.6 L14.6 84.6 "
                "C17 80 18 79 19 80", "none", stroke=ink, sw=2.6, cap="round", join="round")
    # bristles along the spine
    tufts = [(46, 68.6), (52, 66), (58, 64), (64, 62.4), (70, 61.2), (76, 60.6), (82, 60.8), (88, 62.4), (94, 65.4)]
    out += path("M40 73 " + " ".join(f"L{x - 5:.1f} {y - 4.6:.1f} L{x + 1.4:.1f} {y + .6:.1f}" for x, y in tufts) + " L98 72 L60 72 Z", ink, join="round")
    # body and head in one outline
    out += path("M126 87.4 C127 90 126 93.4 124 94.4 L119.4 95 C116 98 111 99.6 106 99.4 C101 101 96 100.6 92 99 C87 103.6 79 105.4 72 104 "
                "C65 104.6 59 102.6 53 100.4 C46 104 37 102 32.6 95.4 C27 87 28.4 78 35 73 C45 66.8 58 63.8 70 63.2 "
                "C81 62.4 90 64.6 96.6 69 C103 72.4 109 77.6 114.6 82 C118 84 122 84.6 126 87.4 Z", red, stroke=ink, sw=2.2, join="round")
    # near legs
    out += path("M84 98 C84 104 80 107 75 108.6 L69 113.6 L64.6 111.4 L67 106.8 C70 104 71 100 70 95 Z", red, stroke=ink, sw=1.8, join="round")
    out += path("M75 108.6 L69 113.6 L64.6 111.4 L67 106.8 Z", hoof) + path("M71.4 94 C74 92 80 92 82.6 96.6 L82 100 L72 101 Z", red)
    out += path("M38 88 C42 97 48 101 54 105.6 L56.6 112 L61.6 113 L62 108 C59 102 57 96 57 90 C53 82 41 81 38 88 Z", red)
    out += path("M36 90 C40 98 48 101 54 105.6 L56.6 112 L61.6 113 L62 108 C59 102 57.6 97 57.6 92", "none", stroke=ink, sw=1.8, join="round")
    out += path("M54 105.6 L56.6 112 L61.6 113 L62 108 L59.6 103 Z", hoof)
    # modelling
    out += path("M46 82 C52 83 56.6 87 57.6 93 M66 75 C75 72.6 82 76 83.6 83.4 M88 84 C87 91 89 96 92 99", "none", stroke=ink, sw=1.8, cap="round")
    out += path("M40 77 C48 71.6 60 68.8 72 68.6 C79 68.4 85 69.6 90 72.4", "none", stroke="#e4626a", sw=1.4, cap="round")
    # ear, eye, tusk, mouth, snout
    out += path("M97.6 71.4 C93 70 88.6 66 87 60.6 C93 60.4 99.6 63.6 102.6 70.6 C101.6 73.4 99.6 73 97.6 71.4 Z", dark, stroke=ink, sw=1.6, join="round")
    out += path("M101.6 75.8 L110 79.8", "none", stroke=ink, sw=1.8, cap="round") + path("M103.4 77.8 L109 80.4 C107.6 82.4 104.4 81.4 103.4 77.8 Z", "#ffffff") + circle(106.8, 80.2, .8, ink)
    out += path("M123 94.4 C118 92.4 113 92.6 107.4 95 C105.4 95.6 104 94.6 103.4 93", "none", stroke=ink, sw=1.5, cap="round")
    out += path("M108.6 95 C107.4 90.4 109 86.6 112.6 84.8 C111.8 88 112.6 91 114.8 92.8 Z", "#ffffff", stroke=ink, sw=.9, join="round")
    out += path("M121.6 85.6 C119.6 88 119.8 91.6 121.8 94", "none", stroke=ink, sw=1.1) + ellipse(123.8, 89.4, .8, 1.3, ink)
    return out


@ar("University of Arkansas Razorbacks")
def razorbacks(k):
    k.add(_razorback())
    frame(k, "#ededee", "#1b5088", box="#d2d3d5", hole_edge="#b9bbbe", head_x=147, head_w=165, head_h=36, head_y=46)
    stacked(k, "RN", 147.5, "#cc1f2b", top=49, y=115, w=18)
    number(k, "AAA", 169, 281, "#dc1c1c", y=116, cap=66)
    bottom(k, "University of Arkansas", "#4a4a4e", 158, 15.5, 148, 138.5, OLDSERIF, "400", caps=True)


def _wolf_head(red="#c81f2f", pale="#e8707a", ink="#17171a", center=68):
    """A wolf's head from the front, ears up and teeth showing; 68 wide, 72 tall from y=47."""
    half = path("M-.4 5 L4 2.6 L7.4 7 L12 4.4 L15 9 C18.6 5 23 2 27.4 0 C31.6 7 32 16 28.8 23 C31.6 26 33.4 30 34.4 34.4 L31.4 34.4 "
                "L33.4 41 L29.6 41 L31 47.4 L26.4 46.8 L26.6 53 L21 51.4 C19 54.6 16.6 56.6 14 57.6 C13 63 10 67 6.4 70 L4 67.6 L1 72 L-.4 72 Z", ink)
    # ear lining
    half += path("M16.8 13.4 C19 9.6 22 6.4 25.6 4.4 C28 10.6 27.6 17 24.6 22.4 C21.6 20 18.6 17 16.8 13.4 Z", red)
    half += path("M20.4 14.4 L25 8.8 C26 13 25.4 16.6 23.8 19.6 C22.4 18.4 21.2 16.6 20.4 14.4 Z", ink)
    # forehead and brow, running down into the bridge of the nose
    half += path("M-.4 9.6 L4 11 L7 9.6 C12 13 15.6 18 17.4 23.4 C22 24.4 26.6 27.6 29.6 33 C24.6 30.8 19.6 30.4 15.4 31.8 C11.4 33 8.4 35 5.8 37.4 "
                 "C6 42 7.4 45 9 48.4 C9.8 51 9.6 54 8.4 56.4 C6 58 3 58.6 -.4 58.6 Z", red)
    half += path("M5 26.4 C9 24.4 13 24.6 16.4 27 M2.4 31 C2.6 26 4 22 7 19.4", "none", stroke=ink, sw=1.2, cap="round")
    half += path("M-.4 13 L2 13.6 C2.6 19 2.2 25 1.6 31 L-.4 31 Z", pale, .55)
    # eye and the pale streak behind it
    half += path("M6.4 38.4 C8.6 36 12 34.4 16.4 33.8 C15.4 37.4 11.4 40 6.4 38.4 Z", "#ffffff") + ellipse(11.8, 36.6, 1.4, 1.5, ink)
    half += path("M17 33.4 C22 31.8 27.6 33.6 32 38.6 C27.6 36 22.6 35.4 17.6 36.4 Z", "#ffffff")
    # cheek fur
    half += path("M10.4 42 C14 41.6 18 40 20.6 38.6 C23.6 39 26 40.4 28 42.6 L23.6 42.4 L25.4 47 L20 45.6 L20.4 50.4 L15.6 48.4 L14.4 52.6 L11.6 50 C11.8 47 11.4 44.4 10.4 42 Z", red)
    # nose, muzzle creases, teeth and chin
    half += path("M.8 40 C3 39.6 4.8 40.4 5.8 41.8 M.8 43.6 C3.4 43.2 5.6 44 7 45.8", "none", stroke=ink, sw=1.1, cap="round")
    half += path("M-.4 47.6 L5 47.4 C7.4 48.6 6.6 51.8 4 53.2 C2.6 54.2 1.4 55.4 -.4 55.6 Z", ink) + path("M1.4 48.8 L4.6 48.8", "none", stroke="#8a8a90", sw=.8, cap="round")
    half += path("M-.4 58.8 C3.4 59 7 58.4 9.6 56.6 C9.8 60 8 64.6 5 66.6 L-.4 67.4 Z", ink)
    half += path("M-.4 59 L2.6 59 L2.2 61.2 L-.4 61.2 Z M3 59 L5.2 58.7 L4.7 61 L3 61.1 Z M5.5 58.6 L8.6 57.6 L7 63.6 Z", "#ffffff")
    half += path("M-.4 64.8 L2 64.8 L3.4 62.4 L4.8 64.4 C4.4 67 2.6 68.6 -.4 69 Z", red) + path("M-.4 63.6 L1.8 63.6 L2 65.2 L-.4 65.2 Z M2.5 65 L3.5 61.8 L4.5 64.6 Z", "#ffffff")
    return g(half + g(half, 0, 0, -1, 1), center, 47)


@ar("Arkansas State University")
def arkansas_state(k):
    k.add(_wolf_head())
    frame(k, "#ffffff", INK, head_x=147, head_w=156, head_h=35, head_y=44)
    number(k, "2ASU", 134, 283, "#c8232f", y=113, cap=65, bold=.6)
    bottom(k, "ARKANSAS STATE  •  GO RED WOLVES!", INK, 154, 13, 151, 138.4, CONDENSED)


def _wood_duck(k):
    """A drake wood duck standing on a rock, facing left; at plate size (x 211-288, y 45-131)."""
    ink = "#1d2026"
    chest = k.lin([(0, "#6e2a1c"), (.35, "#9c4630"), (.75, "#b9664a"), (1, "#d9a084")], x1=.6, y1=0, x2=.4, y2=1)
    belly = k.lin([(0, "#f6ece0"), (.55, "#e2d2bc"), (1, "#a08868")])
    flank = k.lin([(0, "#a8905a"), (.5, "#c2a468"), (1, "#a8683c")], x2=.6, y2=1)
    out = path("M237 116 L235.4 124 L237 129.6 M243 117 L244 124 L246 129.6", "none", stroke="#8a4a2c", sw=2.6, cap="round", join="round")
    out += path("M237.4 128.6 L229.4 131.4 L233 132.4 L236.4 133 L240.4 131.6 Z M246 128.6 L239 131.6 L242.6 132.4 L246 133 L250.4 131.4 Z", "#a0593a", stroke="#5e2e1a", sw=.5, join="round")
    # tail
    out += path("M264 95 C273 95 282 98.6 288 103.8 C281 104 274 105.4 268 108.4 C263.6 110.6 261 113.4 258.8 116 C254 111 255 100 264 95 Z", "#2c2422")
    out += path("M268 98 C275 98.6 281 100.8 286 103.4 M266 102 C272 101.8 277 102.4 281 103.6 M262 106 C266 105 270 105 273 105.4", "none", stroke="#6a5444", sw=.7)
    # belly
    out += path("M208 92 C207.6 104 214 113 224 117.4 C236 122.4 251 121.4 259 115 C262 110 262 103 258 99 L232 90 Z", belly)
    out += path("M214 106 C221 113 232 117.6 244 117.8 M222 108 C230 113 241 114.8 251 113", "none", stroke="#b39c7c", sw=.8, opacity=.7)
    # chestnut breast, flecked with white
    out += path("M223 67.6 C213 74 206.6 84 208 95.6 C212 100 219 97 224 99.4 C230 101 236 98.4 239.6 94 C243 88 243 81 239.6 76.6 C236.4 73.6 235.4 71 235 67.6 Z", chest)
    out += "".join(circle(x, y, .55, "#f2ddd0") for x, y in ((214, 84), (218, 88), (213, 90), (222, 84), (219, 80), (226, 89), (223, 93), (217, 94),
                                                               (230, 85), (229, 94), (227, 80), (233, 90), (212, 95), (221, 97.4)))
    # flank with fine barring
    out += path("M241 83 C250 83 262 88.6 267 98.4 C267.4 104.6 262 109.6 255 109 C246 108.4 239 102.6 235.4 97.4 C240 94 242.4 89 241 83 Z", flank)
    out += path("M245 86 C243 92 243.6 98 247 103 M249 86.4 C247 92.6 247.6 99.4 251 105 M253 87.8 C251 94 251.8 100.4 255 106 M257 90 C255.4 95.4 256 101 258.6 105.6 M261 93 C259.8 97 260.2 101 262 104.4",
                "none", stroke="#8a7040", sw=.5, opacity=.8)
    out += path("M259 104 C263 104 267 101 267.4 97.6 C269 101 268 105 264.6 107.6 C262 109.4 259 110 256.4 109.2 Z", "#7a2c30")
    # black and white bar in front of the wing
    out += path("M242.8 79 C247 85 245.6 93 238.4 98.4", "none", stroke=ink, sw=1.8) + path("M240.8 79 C244.6 85 243 92.6 236 97.2", "none", stroke="#fbf8f2", sw=2.2)
    # back and folded wing
    out += path("M238.6 77.4 C249 76 261 80.6 269 87.4 C273 90.6 276 93.6 276.6 96 C273.6 98.4 270 99 267.4 98.6 C262 89.6 253 85.4 243.6 84.8 C242.8 81.4 241 79 238.6 77.4 Z", ink)
    out += path("M247 79.6 C255 80.4 262 83.6 267 88", "none", stroke="#3f7a68", sw=1.2, cap="round") + path(
        "M258 87.6 C263 90 267 93.4 269.4 97.6 C272 97.6 274 96.8 275.4 95.8 C272 91.6 267 88.4 262 86.4 Z", "#3a5c9c")
    out += path("M266 90 C270 92 273 94 275 96 C273 97.4 271 98 269.4 97.8 C268.6 95 267.6 92.4 266 90 Z", "#c9dcf0") + path(
        "M256 88.4 C261 91 265 95 267 99.4", "none", stroke="#f4f4f4", sw=1.1)
    # head with its swept-back crest
    out += path("M222 58 C220.4 50.6 225.6 45.4 232.6 45.2 C240 45.2 245.2 51 245 59 C244.8 66 243.6 72 241.8 78 C239.4 73 236.6 69.6 233 68.6 L223.6 68.6 C222.4 65 222.2 61 222 58 Z",
                k.lin([(0, "#2f7a55"), (.25, "#1d4a40"), (.5, "#1c2230"), (1, "#2a1e3a")]))
    out += path("M232 49 C238 50.6 241.4 56.6 242.2 64", "none", stroke="#6a4a8a", sw=1.2, opacity=.8, cap="round")
    out += path("M222.8 55 C225 49.8 229 47.2 233.6 47.6 C239 48.8 242.6 55 243.2 63", "none", stroke="#fbfbf7", sw=1, cap="round")
    out += path("M233.8 50.6 C238.4 54.6 241 62 241.8 73.6", "none", stroke="#fbfbf7", sw=1.1, cap="round")
    # white throat, with its bridle up the cheek and its collar
    out += path("M223.4 61.6 C227.6 64.6 232 61.4 232.4 55.6 C235.2 57.4 235.2 62.2 232.6 64.8 C235.6 66 238.4 65.4 240 63.8 C239.8 67.6 236.4 69.6 231 69.6 L222.8 69.4 C222.4 66.6 222.6 64 223.4 61.6 Z", "#fbfaf4")
    # bill
    out += path("M224 52 C219.6 54 216 57.6 211.6 59.4 C210.4 60.4 210.6 61.8 211.8 62.2 C216.4 62.6 220.6 62.4 224.4 61.4 C225.6 58.4 225.4 55 224 52 Z", "#d8402a")
    out += path("M220.6 54.6 C217.4 57 214.6 58.6 211.6 59.6 L213 61 C216.4 60.8 219.2 59.4 221.6 57 Z", "#f7ede2") + path("M213.4 58.8 C211 59.6 210.2 61.6 211.8 62.2 L214 62.3 C213 61 213 60 213.4 58.8 Z", ink)
    out += path("M224.6 62.4 C221 63.4 217.4 64 214.2 65.8 C217.6 67.2 221.4 66.6 224 65 Z", "#8e3a26") + path("M224 52 C222.6 53 221.4 53.8 220.4 54.8", "none", stroke="#f0c23a", sw=.9, cap="round")
    out += circle(230, 54, 2.7, "#d8301f") + circle(230, 54, 1.5, "#120d0d") + circle(230.6, 53.4, .5, "#ffffff")
    return out


@ar("Ducks Unlimited")
def ducks_unlimited(k):
    k.face = k.lin([(0, "#e2c3a0"), (.4, "#dcc0a0"), (.75, "#d3ad86"), (1, "#d9ba94")])
    soft = k.lin([(0, "#fff2dc", 0), (.5, "#fff2dc", .55), (1, "#fff2dc", 0)], x2=1, y2=0)
    dusk = k.lin([(0, "#a8683c", 0), (.5, "#a8683c", .28), (1, "#a8683c", 0)], x2=1, y2=0)
    k.add(rect(16, 0, 60, 150, soft), rect(120, 0, 66, 150, soft), rect(196, 0, 70, 150, dusk), rect(62, 0, 66, 150, dusk), rect(246, 0, 54, 150, soft))
    # rock
    k.add(path("M176 150 C188 142 206 144 216 139 C226 134 232 129.4 243 128.6 C258 128 266 132.6 278 130.6 C288 128.4 294 128.6 300 130 L300 150 Z",
               k.lin([(0, "#8d8078"), (.3, "#a98e70"), (.7, "#b98a58"), (1, "#8f6c48")])),
          path("M218 140 C230 135 246 134 262 136.6 C276 138.6 288 136 300 137 M206 146 C226 141 250 143 270 145 M246 131 C254 130.6 262 133 270 133.6", "none", stroke="#6a5648", sw=.9, opacity=.8),
          path("M222 143 C238 139.4 256 140 276 142", "none", stroke="#d8b88a", sw=1, opacity=.8))
    k.add(_wood_duck(k))
    # a plain line-drawn duck's head beside the sponsor's name
    k.add(path("M23 138 C27 133.6 27 130 22 128.6 C17.6 127.4 18 123.6 22 122.8 C25 122.2 25 119.4 29 118 C36 115.6 43.6 119 44.4 125.6 C45 130.6 40.6 133 41.4 136.4 C42 138.6 46 139 51 137.4",
               "none", stroke="#2a2420", sw=1.7, cap="round", join="round"), circle(33, 123.6, 1.3, "#2a2420"))
    frame(k, k.face, INK, box="#8a7a66", hole_edge="#a08c74", head_x=147.5, head_w=163, head_h=36, head_y=44)
    number(k, "LEADR", 17, 203, "#0f6a49", y=112.6, cap=64, edge="#e9c9b4", ew=.7)
    bottom(k, "Ducks Unlimited", "#3a322c", 152, 18.5, 150, 139.5, OLDSERIF, "400", caps=True)


def _lion_head(gold="#f4c21f", ink="#1b1712"):
    """A roaring lion's head in profile, facing left, its mane streaming back in flames (x 183-265, y 46-116)."""
    out = path("M197 64 C200 57 207 53.4 214.6 52.6 C221 52 225 50 227 46 C230.4 50 230.6 54.4 229 58 C234.6 57.6 239.4 55.4 242 51 C244.8 56 244.6 60.6 242.4 64.4 "
               "C247.6 64 251.4 62 254 58.6 C256.4 64.6 255 70 251.4 73.6 C256.6 72.8 261.6 73.4 265.6 76.4 C260.4 78 256 81 253.4 85.4 C257.4 86.4 260.6 89.4 262 93.6 "
               "C257 92 252 93 248.4 96 C251.4 99 252.4 103 251.4 107 C247 103.8 241.6 103.4 237.4 105.4 C238.6 109 238 112.8 235.6 116 C231.4 111.6 226 110.4 221 111.8 "
               "C214 114 207.6 113.4 203 109 L205 90 Z", gold, stroke=ink, sw=2.4, join="round")
    # licks of black through the mane
    for d in ("M219 62 C224 60.6 228 61.4 230 64 C225 64.6 221 67 218.6 71 C217 67.4 217.4 64.4 219 62 Z",
              "M229 70.6 C235 67.4 241 67.4 245.4 69.6 C239 71.6 234 75 230.4 80 C228 76.6 227.6 73.4 229 70.6 Z",
              "M231.6 85 C237.4 81.8 244 81.6 249 83.6 C242.4 85.4 237 88.4 233 93 C230.8 90.4 230.4 87.6 231.6 85 Z",
              "M229 97.6 C234.4 95.6 240 96 244.4 98.4 C238.4 99 233.4 100.8 229.4 104 C227.8 101.8 227.8 99.6 229 97.6 Z"):
        out += path(d, ink)
    out += path("M209 58 C214 55.4 219 55 223 54.8 M217 76 C216 84 217.4 92 221 99 M224 80 C222.6 88 224 96 226.6 101 M217.6 104 C221 107 225 107.6 229 107", "none", stroke=ink, sw=1.6, cap="round")
    # open mouth behind the jaws
    out += path("M187 91 L206 86 L209 98 L200 107 L189 102 Z", "#c8202a", stroke=ink, sw=1.4, join="round")
    out += path("M194 101 C197 96.6 202 95.4 206.6 97 C205 102 200 104.6 195.6 104.4 Z", "#f08a8a")
    # lower jaw
    out += path("M187.6 101.4 C187.4 106 190.4 110.4 196 111.4 C203 112.8 211 109.6 213.4 102 C214.4 97.6 213 93.4 210 90.6 C209.8 96.6 205.6 102.4 199 103.8 C194.6 104.6 190.6 103.6 187.6 101.4 Z", gold, stroke=ink, sw=1.9, join="round")
    out += path("M191 111 C192 113.6 194.4 115.6 197.6 116.4 C197.6 114.4 198.4 113 199.4 112", gold, stroke=ink, sw=1.6, join="round")
    # face: forehead, bridge, nose, upper lip
    out += path("M197.6 63 C193.6 67.4 191.6 72 189.6 76.4 C187.6 79.6 183.6 81.8 182.8 85 C182.4 87.4 183.6 89 185.4 89.6 C185.4 93 188 95.4 191.6 95 C196 94.6 199.6 92 203.4 91.8 "
               "C207 91.6 209.6 94 211.8 97 C216.4 92 217.6 83 214.6 75 C211.4 67 204.6 62.4 197.6 63 Z", gold, stroke=ink, sw=1.9, join="round")
    out += path("M182.8 85 C182.4 87.4 183.6 89.2 185.6 89.8 C188.2 88.6 189.6 86.2 189.2 83.4 C187 82.4 184.6 82.8 182.8 85 Z", ink)
    out += path("M185.6 89.8 C187.4 91.4 190 91.4 192.4 90", "none", stroke=ink, sw=1.3, cap="round")
    # fangs
    out += path("M188 94.6 L191.6 94.9 L190.6 99.6 Z M198.6 93 L201.4 92 L200.8 96 Z", "#ffffff", stroke=ink, sw=.6, join="round") + path(
        "M190.4 103 L191.4 98.8 L194 103.8 Z", "#ffffff", stroke=ink, sw=.6, join="round")
    # eye under a heavy brow, whisker spots, cheek lines
    out += path("M193 74.4 C197.4 73 202 74 206 77.4", "none", stroke=ink, sw=2.4, cap="round")
    out += path("M195 77 L203.4 78.8 C201.4 81.4 197 81 195 77 Z", "#ffffff") + circle(199, 78.4, 1.1, ink)
    out += "".join(circle(x, y, .55, ink) for x, y in ((194.6, 87.4), (197, 88.8), (198, 86.2))) + path(
        "M191.4 81 C193 82.6 195 83.6 197.4 83.8 M204 84.4 C207 85.6 208.8 88 209.4 90.6", "none", stroke=ink, sw=1.1, cap="round")
    # ear
    out += path("M207 68 C206.4 62 210 58.6 215.6 59.8 C217.4 64.4 216 69.4 212 72.4 C209.6 71.6 207.8 70 207 68 Z", gold, stroke=ink, sw=1.7, join="round") + path(
        "M210 67.4 C210 64.4 211.6 62.6 214 62.8 C214.4 65.4 213.6 68 211.8 69.6 Z", ink)
    return out


@ar("UA Pine Bluff")
def ua_pine_bluff(k):
    k.face = "#ffffff"
    k.add(rect(0, 0, W, 150, k.lin([(0, "#f3c21e"), (.42, "#f3c21e"), (.66, "#f8dc84", .8), (.78, "#ffffff", 0)], x1=0, y1=.2, x2=1, y2=.55)),
          path("M0 78 C40 66 70 42 150 38 C190 36 220 26 300 4 L300 60 C240 56 180 74 130 96 C80 116 40 116 0 110 Z",
               k.lin([(0, "#fdf0c4", .15), (.35, "#fdf0c4", .8), (1, "#ffffff", .9)], x2=1, y2=0)),
          path("M0 112 C50 108 110 98 170 106 C220 112 260 130 296 150 L0 150 Z",
               k.lin([(0, "#e8b91c", .5), (.35, "#a8903a", .85), (.7, "#5c5430"), (1, "#2c2a22")])))
    k.add(_lion_head())
    frame(k, "#ffffff", INK, box="#a0a0a0", head_x=149.5, head_w=157, head_h=35, head_y=45.5)
    number(k, "6AAA", 23, 170, "#1b191a", y=114, cap=65)
    bottom(k, "UNIVERSITY OF ARKANSAS PINE BLUFF", "#ffffff", 153, 9.6, 149.5, 136.6, weight="800", edge="#3a3420", ew=.5)


@ar("Fallen Firefighters' Memorial")
def fallen_firefighters(k):
    fire = k.lin([(0, "#e8c62a"), (.25, "#e39a26"), (.5, "#cf5a22"), (1, "#a82f22")])
    # flames climbing toward the right edge, with white gaps between the tongues
    k.add(path("M104 150 C108 142 108 134 106 126 C112 130 114 136 114 142 C119 134 119 124 116 114 C124 120 126 130 126 137 C132 126 132 114 128 102 C138 110 141 122 140 132 "
               "C147 120 148 108 144 96 C154 104 158 116 157 128 C164 116 165 104 161 92 C171 100 174 112 173 122 C180 108 180 92 176 78 C187 88 190 102 189 114 "
               "C198 98 198 80 194 62 C203 72 207 84 207 96 C213 84 212 68 210 54 C217 62 219 70 219 78 C224 70 224 60 222 50 C229 58 231 64 232 70 "
               "C238 60 240 52 238 42 C245 50 247 57 247 63 C251 55 251 46 249 38 C257 46 260 54 260 62 C266 54 268 46 267 38 C274 47 277 56 277 66 "
               "C282 56 284 44 281 32 C290 42 296 54 300 68 L300 150 Z", fire, stroke="#5a1c12", sw=.7))
    k.add(path("M118 150 C126 142 128 136 128 130 C133 138 134 144 133 150 Z M160 150 C166 140 166 132 164 124 C172 132 174 142 173 150 Z M206 150 C212 138 212 126 209 114 C218 124 220 138 219 150 Z",
               "#e0862a", .55))
    k.add(path("M184 124 C182 119 183.4 115 186 111 C188.4 116 188 121 184 124 Z M231 130 C228.6 126 229.4 122 232 118 C234.6 122 234.6 127 231 130 Z M283 112 C280 106 282 98 286 90 C288 98 287.6 106 283 112 Z "
               "M251.4 129 C248.6 125 248.8 121 251 116.6 C254 121 254.2 125 251.4 129 Z", "#ffffff", stroke="#4a3a34", sw=.5))
    # fire-service cross: four flared grey arms round a ring
    cx, cy = 251, 84
    arm = path("M-13 -18 L-21.6 -27.4 C-14 -28 -8 -33.4 0 -33.4 C8 -33.4 14 -28 21.6 -27.4 L13 -18 Z", "#51514e", stroke="#1d1a1a", sw=1.6, join="round")
    k.add("".join(g(arm, cx, cy, rotate=a) for a in (0, 90, 180, 270)))
    k.add(circle(cx, cy, 21.6, k.lin([(0, "#e79a2c"), (.5, "#d2541f"), (1, "#c23a20")]), stroke="#1d1a1a", sw=2.4),
          path("M232 92 C234 86 233 81 236 76 C239 83 240 88 238 95 Z M262 98 C265 92 263 86 266 80 C270 87 270 94 267 99 Z", "#f0b83a", .9))
    # ladder, then the firefighter climbing it
    k.over(path("M255.6 105 L268.6 48 M264.4 106 L277.4 50", "none", stroke="#17151a", sw=2.2, cap="round"),
           path(" ".join(f"M{255.6 + i * 1.56:.1f} {105 - i * 6.84:.1f} l8.7 1" for i in range(1, 9)), "none", stroke="#17151a", sw=1.9),
           path("M247 62.6 C247.4 59.4 250 57.6 253 58 C256 58.4 257.8 60.8 257.6 63.4 L260 65.4 L257 66 C256.8 68 255.6 69.4 254 70 "
                "C257 70.6 259 72 260.4 73.6 L266.4 69 L268 71.4 L261 79 L256.6 77.6 L257 85 C260 86 262.6 88 264 90.6 L262.4 97 L265 98.4 L264 100.4 L258 99.4 L258.6 92.6 L252.6 90.6 "
                "C251.4 95 250.6 99 251 103.4 L254 105 L253.6 106.6 L245 106.4 C244 100 244 94 245 88.6 L243 86 C240.6 86.4 238.8 84.6 238.6 82 L238.4 74.6 C238.4 72 240.6 70.6 243 70.8 L246.6 70 "
                "C245.6 68.8 245.4 67.4 245.6 66 L242.6 66.4 C243.6 64.4 245.2 63.2 247 62.6 Z", "#17151a"),
           path("M245.4 73.4 L244.4 84 M247.6 64.8 L256 65.4", "none", stroke="#6b5a50", sw=.7, cap="round"))
    frame(k, "#ffffff", "#231f20", box="#4a4a4a", head_x=142.5, head_w=141, head_h=31, head_y=44.4)
    stacked(k, "FF", 31, "#1b191a", top=52, y=118.4, w=14)
    number(k, "AAAD", 63, 210, "#1b191a", y=118.4, cap=66, bold=1.8)
    bottom(k, "FIREFIGHTERS’ MEMORIAL", "#2a1614", 149, 12.6, 149, 139, OLDSERIF, edge="#ffffff", ew=.35)


@ar("Women Veterans")
def women_veterans(k):
    k.face = "#f4f4f8"
    k.add(rect(0, 0, 150, 70, "#4a5aa8", opacity=.55))
    for i in range(12):
        k.add(star(14 + (i % 6) * 22, 14 + (i // 6) * 22, 5, "#ffffff", opacity=.9))
    for i in range(5):
        y = 40 + i * 26
        k.add(path(f"M0 {y + 30} C80 {y + 10} 180 {y - 30} 300 {y - 60} L300 {y - 46} C180 {y - 16} 80 {y + 24} 0 {y + 44} Z",
                   "#c8304a", .45))
    k.add(rect(8, 48, 34, 72, "#ffffff", rx=8))
    _frame0(k, k.face, INK, boxes=False, hole="#ffffff")
    k.add(rect(253, 10, 35, 24, "none", stroke="#c8c8c8", sw=1.2))
    _stacked0(k, "WV", 64, 62, INK, 22, 26)
    # a diamond (the state gem) in place of the veteran service emblem
    k.add(poly([(86, 60), (104, 60), (110, 68), (95, 86), (80, 68)], "#ffffff", stroke=INK, sw=1.4),
          path("M80 68 L110 68 M90 60 L95 86 L100 60", "none", stroke=INK, sw=.9))
    _number0(k, "AAAA", 196, INK, 72, .62, 108)
    k.tag("Woman Veteran", 140, 18.75, "#3a2a7a", SANS, "800", 0.4, x=128)
    _dots0(k, 137, (52, 196))


@ar("Arkansas State Parks")
def state_parks(k):
    k.face = "#ffffff"
    k.add(rect(2, 2, 62, 146, k.lin([(0, "#f2a43a"), (.45, "#f6d28a"), (.7, "#8aa0c0"), (1, "#3a5a8a")])),
          path("M2 110 C20 100 40 104 64 96 L64 148 L2 148 Z", "#1c1c1c"))
    for x, h in ((22, 62), (44, 58)):
        k.add(circle(x, 150 - h - 30, 5.5, "#2a2a2a"), path(f"M{x - 6} {150 - h - 24} L{x + 6} {150 - h - 24} "
                                                             f"L{x + 8} {150 - h + 14} L{x + 4} {150 - h + 34} L{x - 4} {150 - h + 34} L{x - 8} {150 - h + 14} Z", "#2a2a2a"),
              line(x + 7, 150 - h - 18, x + 12, 150 - h + 30, "#2a2a2a", 1.6))
    _frame0(k, "#ffffff", "#2f4f1f", boxes=False, head_x=170)
    k.add(rect(253, 10, 35, 24, "none", stroke="#a0a0a0", sw=1.2), ellipse(188, 14, 4, 2, "#4aa03a", rotate=-20))
    _stacked0(k, "PK", 92, 62, INK, 22, 26)
    _number0(k, "AAAA", 196, INK, 72, .62, 108)
    k.tag("www.ArkansasStateParks.com", 140, 13.125, "#2f4f1f", SANS, "700", 0, x=168, fit=136)
    _dots0(k, 137, (102, 248))


@ar("Buffalo River")
def buffalo_river(k):
    # a sketchy watercolour of the river bluffs, with a red canoe on the water
    k.face = k.lin([(0, "#e8e0cc"), (.5, "#d8d4bc"), (1, "#c8d4cc")])
    k.add(path("M0 0 L90 0 C80 30 70 60 76 92 L0 100 Z", "#c8a880", .7),
          path("M0 20 C30 18 60 30 74 60 L0 70 Z", "#a88a60", .5),
          path("M180 0 L300 0 L300 60 C260 50 220 56 200 40 Z", "#9aa86a", .6),
          path("M0 96 C80 88 200 92 300 84 L300 150 L0 150 Z", "#b8ccc4", .8))
    for i in range(8):
        k.add(path(f"M{i * 40} {104 + (i % 3) * 8} C{i * 40 + 20} {100 + (i % 3) * 8} {i * 40 + 30} {108 + (i % 3) * 8} {i * 40 + 44} {104 + (i % 3) * 8}",
                   "none", stroke="#7a8a80", sw=.8, opacity=.7))
    k.add(path("M168 128 C188 134 224 134 244 128 L238 136 C218 140 192 140 174 136 Z", "#c84a2a"),
          circle(232, 136, 9, "#4a5a5a"), mountains(140, "#ffffff", [(226, 6), (232, 9), (238, 5)], .7))
    _frame0(k, k.face, INK, boxes=False)
    _stacked0(k, "BR", 92, 62, INK, 22, 26)
    _number0(k, "AAAA", 196, INK, 72, .62, 108)
    k.tag("Buffalo River", 141, 16.25, INK, SERIF, "900", 0.4, x=124)
    _dots0(k, 137, (52, 196), "#ffffff")


@ar("Committed To Education")
def committed_to_education(k):
    k.face = "#c8d8ec"
    k.add(rect(4, 4, 292, 142, "none", stroke="#d8204a", sw=4, rx=8), rect(4, 118, 292, 20, "#1f5fb8"))
    # an apple wearing a mortarboard over a red Arkansas outline, A+ in blue
    k.add(poly([(166, 54), (236, 54), (236, 64), (242, 64), (238, 96), (230, 112), (166, 112)], "#d8204a"),
          text(196, 96, "A+", 30, "#1f5fb8", "900", SANS),
          poly([(160, 46), (186, 38), (210, 46), (186, 54)], "#f2a43a"), line(162, 47, 162, 62, "#f2a43a", 1.2),
          circle(220, 42, 6, "#3aa04a"), poly([(218, 104), (228, 96), (238, 104), (228, 112)], "#ffffff", stroke="#1f5fb8", sw=.8))
    k.head("Arkansas", 34, 28, "#1f6ac8", SANS, "400", 0, x=150, fit=None)
    k.add(text(84, 110, "ED4U", 74 * 1.16, "#1f6ac8", "700", SANS, sx=.6))
    k.tag("Committed To Education", 133, 12.5, "#ffffff", SANS, "700", 0.4, x=150)


@ar("In God We Trust")
def in_god_we_trust(k):
    k.face = k.lin([(0, "#cfe0f2"), (.5, "#e8eef6"), (1, "#c4d8ee")])
    for x, y, r in ((40, 60, 22), (90, 40, 18), (250, 50, 24), (200, 70, 18)):
        k.add(circle(x, y, r, "#ffffff", opacity=.6))
    # the State Capitol dome with the state flag beside it
    k.add(rect(8, 100, 92, 40, "#e8e8e8"), rect(20, 86, 40, 16, "#e8e8e8"),
          path("M24 86 C24 70 56 70 56 86 Z", "#d8d8d8"), rect(38, 62, 4, 10, "#d8d8d8"), circle(40, 60, 2.6, "#c8c8c8"),
          "".join(rect(12 + i * 8, 104, 3, 34, "#c8c8c8") for i in range(11)),
          line(66, 70, 66, 122, "#7a7a7a", 1.2), rect(66, 72, 20, 14, "#c8202e"),
          poly([(70, 79), (76, 74), (82, 79), (76, 84)], "#ffffff"))
    _frame0(k, k.face, "#a8203a", box="#a0a0a0")
    k.add(ellipse(98, 22, 4, 2, "#4aa03a", rotate=-20))
    _stacked0(k, "AR", 94, 62, INK, 22, 26)
    _number0(k, "AAAB", 196, INK, 72, .62, 108)
    k.tag("IN GOD WE TRUST", 138, 16.25, "#1f4f9a", OLDSERIF, "700", 0.6, x=172)
    _dots0(k, 137, (52, 196))


@ar("Choose Life")
def choose_life(k):
    _frame0(k, "#f2c838", "#d8302a", box="#8a7a3a", hole="#8a7a3a")
    # two children drawn in crayon, as on the plate
    for cx, cy, r in ((30, 82, 17), (64, 84, 16)):
        k.add(circle(cx, cy, r, "none", stroke="#4a5ab8", sw=2),
              circle(cx - 5, cy - 3, 1.6, "#4a5ab8"), circle(cx + 5, cy - 3, 1.6, "#4a5ab8"),
              path(f"M{cx - 6} {cy + 5} C{cx - 2} {cy + 9} {cx + 2} {cy + 9} {cx + 6} {cy + 5}", "none", stroke="#4a5ab8", sw=1.6),
              path(f"M{cx - r} {cy + 12} L{cx - r - 4} {cy + 32} M{cx + r} {cy + 12} L{cx + r + 4} {cy + 32}", "none", stroke="#4a5ab8", sw=1.6))
    k.add(path("M60 66 L68 72 L76 64 L72 74 Z", "#d8302a"), path("M14 70 C20 60 40 60 46 70", "none", stroke="#4a5ab8", sw=2))
    _stacked0(k, "CL", 98, 64, "#8a9aa8", 20, 24, sx=.7)
    _number0(k, "AACE", 196, INK, 70, .62, 108)
    k.tag("Choose life", 141, 16.25, "#d8302a", SCRIPT, "400", 0.4, x=150)
    _dots0(k, 137, (52, 248), stroke="#8a7a3a")


@ar("Susan G. Komen Breast Cancer")
def komen(k):
    _frame0(k, "#ffffff", "#1f4fa8")
    k.add(path("M30 120 L58 60 C66 44 54 34 46 38 C36 42 34 54 42 66 L70 112", "none", stroke="#e8509a", sw=10, join="round"))
    _stacked0(k, "SK", 92, 60, "#1f4fa8", 20, 26, sx=.8)
    _number0(k, "ABC", 168, "#1f5fb0", 66, .62)
    k.tag("CURE BREAST CANCER", 140, 16.25, INK, OLDSERIF, "400", 0, x=124, fit=130)
    _dots0(k, 136, (52, 198))


@ar("Autism Awareness")
def autism(k):
    _frame0(k, k.lin([(0, "#dceaf4"), (1, "#ffffff")]), "#e0402a", box="#b8c4cc")
    # a blue Arkansas outline holding a four-piece puzzle disc
    k.add(poly([(10, 38), (76, 38), (76, 46), (82, 46), (76, 72), (68, 94), (14, 94)], "#4a7ac8"),
          path("M44 46 A20 20 0 0 1 64 66 L44 66 Z", "#9ac83a"), path("M64 66 A20 20 0 0 1 44 86 L44 66 Z", "#8a8a8a"),
          path("M44 86 A20 20 0 0 1 24 66 L44 66 Z", "#4a8ad8"), path("M24 66 A20 20 0 0 1 44 46 L44 66 Z", "#e8402a"),
          circle(44, 66, 4, "#f2d23a"))
    _stacked0(k, "AU", 98, 60, INK, 20, 26, sx=.8)
    _number0(k, "AAAA", 196, INK, 70, .62, 108)
    k.tag("AUTISM AWARENESS", 141, 13.75, "#e0402a", OLDSERIF, "700", 0.6, x=150)
    _dots0(k, 137, (102, 198))


@ar("Support Our Troops")
def support_our_troops(k):
    _frame0(k, k.lin([(0, "#bfe0f6"), (1, "#f4f8fc")]), "#a8203a")
    # a faceted diamond (the state gem) between the two halves of the serial
    k.add(poly([(108, 76), (150, 76), (162, 88), (129, 124), (96, 88)], "#ffffff", stroke="#c8ccd4", sw=1),
          path("M96 88 L162 88 M118 76 L129 124 L140 76", "none", stroke="#c8ccd4", sw=1))
    k.over(text(62, 112, "000", 66 * 1.16, INK, "700", SANS, sx=.6), text(214, 112, "AAA", 66 * 1.16, INK, "700", SANS, sx=.6))
    k.add(rect(60, 122, 132, 16, k.lin([(0, "#ffffff"), (1, "#f2dede")], x2=1, y2=0)),
          circle(68, 130, 6, "#1f4fa8"), circle(66, 130, 3, "#f2c230"))
    k.tag("Support Our Troops!", 135, 13.75, "#1f2f7a", SANS, "800", 0.2, x=130, style="italic")
    _dots0(k, 130, (52, 196))


@ar("University of Central Arkansas")
def uca(k):
    purple = "#5a2a8a"
    k.add(rect(4, 4, 292, 34, purple), rect(4, 116, 292, 16, purple))
    _frame0(k, "#ffffff", "#ffffff", box="#3a1a5a", hole="#ffffff")
    # the bear mark becomes a generic bear head over a plain UCA shield
    k.add(circle(46, 66, 16, purple), circle(34, 52, 5, purple), circle(58, 52, 5, purple),
          ellipse(46, 72, 7, 5, "#c8b8e0"), circle(40, 62, 1.6, "#ffffff"), circle(52, 62, 1.6, "#ffffff"),
          path("M22 82 L70 82 L66 100 L26 100 Z", "#8a8a8a"), text(46, 96, "UCA", 13, purple, "900", SANS),
          text(46, 106, "BEARS", 5, "#3a3a3a", "800", SANS))
    _number0(k, "3ASR", 192, "#2a2a2a", 64, .62, 104)
    k.tag("University of Central Arkansas", 128, 12.5, "#ffffff", SERIF, "700", 0.2, x=150, fit=150)
    _dots0(k, 124, (100, 200), "#ffffff")


@ar("Arkansas Tech University")
def arkansas_tech(k):
    green, gold = "#1f5a2a", "#f2d23a"
    k.face = green
    k.add(path("M0 0 L62 0 L48 70 L64 150 L0 150 Z", "#5a8a6a", .6))
    _frame0(k, green, gold, box="#5a8a6a", hole="#ffffff")
    # an Arkansas outline badge with TECH across it, in gold and white
    k.add(poly([(8, 52), (68, 52), (68, 58), (74, 58), (68, 82), (62, 100), (8, 100)], green, stroke=gold, sw=2.4),
          text(40, 82, "TECH", 15, "#ffffff", "900", SANS))
    _number0(k, "00AAA", 188, "#ffffff", 68, .58, 106, stack=None)
    k.tag("ARKANSAS TECH UNIVERSITY", 140, 13.75, gold, SANS, "800", 0.2, x=150)
    _dots0(k, 136, (52, 198), "#ffffff")


@ar("Harding University")
def harding(k):
    k.face = "#ffffff"
    k.add(rect(2, 2, 296, 146, "none", stroke="#e0a878", sw=4, rx=8))
    _frame0(k, "#ffffff", INK, box="#a0a0a0")
    # the bison-and-HU mark becomes a generic charging bison beside plain HU lettering
    k.add(path("M14 104 C14 86 22 74 34 72 C42 64 54 64 58 72 L60 82 L56 96 L52 104 L48 104 L48 96 L30 98 L26 106 L20 106 Z", INK),
          text(64, 96, "HU", 22, "#ffffff", "900", SERIF, style="italic", stroke="#7a1a2a", sw=1.6))
    _number0(k, "15AAA", 182, INK, 66, .62, 106)
    k.tag("HARDING", 141, 18.75, INK, OLDSERIF, "700", 0.6, x=150)
    _dots0(k, 137, (102, 198))


@ar("Cattlemen's Foundation")
def cattlemen(k):
    _frame0(k, "#ffffff", "#3a3aa0")
    # an Arkansas outline filled with a waving flag, a rider and a calf in silhouette
    k.add(poly([(12, 42), (80, 42), (80, 48), (86, 48), (80, 74), (74, 102), (12, 102)], "#e8e8ee"),
          "".join(path(f"M12 {46 + i * 10} C40 {42 + i * 10} 60 {50 + i * 10} 84 {46 + i * 10} L84 {51 + i * 10} "
                       f"C60 {55 + i * 10} 40 {47 + i * 10} 12 {51 + i * 10} Z", "#c8304a", .8) for i in range(6)),
          rect(12, 42, 26, 22, "#3a4aa0"))
    for i in range(6):
        k.add(star(16 + (i % 3) * 8, 48 + (i // 3) * 9, 2.4, "#ffffff"))
    k.add(g(sh.horse_walking(INK), 30, 60, .5), circle(40, 46, 3, INK),
          path("M50 86 C54 80 66 80 70 86 L70 96 L66 96 L66 90 L54 90 L54 96 L50 96 Z", INK))
    _stacked0(k, "CF", 104, 60, "#8a1a3a", 22, 26, sx=.8)
    _number0(k, "AACT", 200, "#8a1a3a", 66, .6)
    k.tag("Arkansas Cattlemen", 140, 15, "#3a3aa0", SANS, "700", 0.2, x=124)
    _dots0(k, 136, (52, 198))


@ar("Arkansas Agricultural Education (FFA)")
def ffa(k):
    blue, gold = "#1f3f8a", "#e8c838"
    k.face = "#ffffff"
    k.add(path("M2 2 L52 2 C44 40 44 110 52 148 L2 148 Z", blue))
    _frame0(k, "#ffffff", blue, boxes=False)
    k.add(rect(253, 10, 35, 24, "none", stroke="#a0a0a0", sw=1.2))
    # a gold FFA-style emblem: a disc with an eagle on top and plain FFA lettering
    k.add(circle(28, 80, 19, gold), circle(28, 80, 15, "none", stroke=blue, sw=1),
          path("M14 58 C20 52 36 52 42 58 L28 62 Z", gold), text(28, 84, "FFA", 10, blue, "900", SANS),
          path("M18 92 C24 96 32 96 38 92", "none", stroke="#c8302a", sw=1.6))
    _stacked0(k, "AG", 86, 62, blue, 22, 26, sx=.8)
    _number0(k, "AAAA", 196, blue, 70, .62, 106)
    k.tag("Agricultural Education", 140, 15, blue, SANS, "700", 0.2, x=150)
    _dots0(k, 137, (102, 248))
