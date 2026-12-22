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
    gap = .035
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

@ar("Game and Fish Commission conservation")
def game_and_fish(k):
    # 2026 painted bunting design: a meadow of coneflowers and grasses under a lilac sky
    k.face = k.lin([(0, "#e3b9d6"), (.35, "#efe0e4"), (.55, "#9cc078"), (1, "#3d6a2a")])
    for i in range(30):
        x = 4 + i * 10
        k.add(path(f"M{x} 150 C{x + 3} 120 {x - 2} 100 {x + (i % 3) * 3} {70 + (i * 7) % 30}", "none",
                   stroke="#4f8a3a" if i % 2 else "#2f6a2a", sw=1.6, opacity=.9))
    for cx, cy, r in ((206, 46, 15), (244, 60, 11), (122, 58, 9), (190, 76, 8)):
        for a in range(0, 360, 30):
            k.add(ellipse(cx, cy + r * .9, r * .22, r * .8, "#d99ac8", opacity=.9, rotate=a))
        k.add(circle(cx, cy, r * .5, "#b5662a"))
    k.add(ellipse(116, 70, 8, 14, "#9a7ab8", opacity=.8), ellipse(260, 90, 6, 11, "#9a7ab8", opacity=.7))
    # painted bunting: blue head, green-yellow back, red breast, perched at left
    k.add(path("M14 60 C14 40 30 30 44 36 L54 40 L44 46 C50 66 40 96 26 104 C16 92 10 76 14 60 Z", "#d8382a"),
          path("M26 44 C34 46 44 58 40 80 C34 70 26 60 22 50 Z", "#c8d82a"),
          path("M30 52 C40 60 44 76 36 96 C44 84 48 66 42 54 Z", "#4f8a3a"),
          ellipse(34, 30, 13, 10, "#2f4fc8"), circle(38, 28, 2.2, "#ffffff"), circle(38, 28, 1.2, INK),
          poly([(46, 27), (55, 30), (46, 33)], "#c8c8c8"), line(26, 104, 36, 128, "#5a4a2a", 2))
    k.add(g(sh.bee(), 188, 128, .6))
    _frame0(k, k.face, "#4a2a6a", boxes=False, hole="#ffffff")
    _stacked0(k, "GF", 80, 62, INK, 24)
    _number0(k, "AAAA", 178, INK, 72, .62, 108)
    k.tag("Arkansas Game and Fish Commission", 141, 13.125, "#f2d23a", SANS, "700", 0.2, x=150, fit=150)
    _dots0(k, 139, (50, 248), "#ffffff")


@ar("University of Arkansas Razorbacks")
def razorbacks(k):
    _frame0(k, "#f2f2f2", "#1f3f8a")
    # the running hog mark becomes a generic charging boar silhouette in cardinal
    k.add(g(path("M12 76 C20 62 44 58 62 62 C76 58 90 64 100 72 L104 80 L94 82 C90 88 80 90 70 88 L66 96 L60 96 "
               "L58 88 C46 90 34 90 26 86 L22 96 L16 96 L18 84 C12 82 10 80 12 76 Z", "#c8202e")
            + poly([(24, 66), (16, 56), (32, 62)], "#c8202e") + circle(90, 72, 1.6, INK), -6, -24, 1.18))
    _stacked0(k, "RN", 122, 58, "#c8202e", 22, 24)
    _number0(k, "AAA", 210, "#c8202e", 66, .62)
    k.tag("UNIVERSITY OF ARKANSAS", 140, 16.25, "#3a3a3a", OLDSERIF, "400", 0.4, x=150, fit=126)
    _dots0(k, 136, (100, 200))


@ar("Arkansas State University")
def arkansas_state(k):
    _frame0(k)
    # the red wolf head mark becomes a generic wolf head in scarlet and black
    k.add(g(poly([(32, 78), (28, 56), (40, 66), (58, 62), (76, 66), (88, 56), (84, 78), (78, 100), (58, 114),
                (38, 100)], INK) +
          poly([(36, 78), (34, 62), (42, 70), (58, 66), (74, 70), (82, 62), (80, 78), (74, 96), (58, 108),
                (42, 96)], "#c8202e") +
          poly([(44, 80), (52, 82), (46, 86)], "#ffffff") + poly([(72, 80), (64, 82), (70, 86)], "#ffffff") +
          path("M50 98 L58 104 L66 98", "none", stroke="#ffffff", sw=1.6), -12, -16, 1.2))
    _number0(k, "2ASU", 196, "#c8202e", 66, .62)
    k.tag("ARKANSAS STATE  •  GO RED WOLVES!", 141, 13.75, INK, CONDENSED, "700", 0.2, x=150, fit=190)
    _dots0(k, 137)


@ar("Ducks Unlimited")
def ducks_unlimited(k):
    k.face = k.lin([(0, "#e9c0b2"), (.35, "#f2ddc8"), (.55, "#c4b4a0"), (.75, "#d8c4a4"), (1, "#c8b08a")])
    k.add(rect(0, 64, W, 6, "#8a8070", opacity=.5), rect(0, 74, W, 3, "#7a8a8a", opacity=.4))
    for i in range(22):
        x = 8 + i * 13
        k.add(line(x, 150, x + 3, 112 + (i * 5) % 16, "#a08a60", 1.2, .7))
    # flying mallard drake at left
    k.add(path("M14 92 C24 80 44 78 58 84 L66 94 C56 104 36 106 22 102 Z", "#d8d0c4"),
          path("M24 84 C18 66 22 52 36 46 C44 58 46 72 40 84 Z", "#8a8aa0"),
          path("M34 88 C44 74 58 74 66 90 C60 106 52 116 46 120 C42 108 38 98 34 88 Z", "#a8a4b4"),
          path("M58 84 C62 76 70 70 80 70 L90 72 L80 76 C74 80 70 86 66 92 Z", "#1f5a3a"),
          rect(58, 86, 8, 3, "#ffffff"), poly([(88, 71), (98, 72), (88, 75)], "#e8b830"),
          path("M22 100 L14 108 L26 104 Z", "#e88a2a"))
    k.add(path("M14 136 C14 126 22 122 30 124 C36 126 38 130 46 132 L50 136 Z", "none", stroke=INK, sw=1.2))
    _frame0(k, k.face, "#1f5f8a", box="#5a5a5a")
    _number0(k, "1AJJA", 196, "#8a1a3a", 64, .6)
    k.tag("DUCKS UNLIMITED®", 141, 16.25, "#3a3a3a", OLDSERIF, "400", 0.6, x=164, fit=130)
    _dots0(k, 137, (102, 248))


@ar("UA Pine Bluff")
def ua_pine_bluff(k):
    k.face = "#ffffff"
    k.add(path("M0 0 L300 0 L300 60 C230 80 170 110 0 126 Z", "#f2c230"),
          path("M140 150 C190 120 250 110 300 110 L300 150 Z", "#e8d8a0", .7),
          path("M0 112 C60 118 110 130 150 150 L0 150 Z", k.lin([(0, "#3a3a3a"), (.6, "#7a7a7a"), (1, "#d8d8d8")], x2=1, y2=0)))
    # the golden lion mark becomes a generic gold lion head with a flame-like mane
    for a in range(0, 360, 24):
        k.add(ellipse(184, 66, 6, 22, "#e8b830", rotate=a))
    k.add(circle(184, 68, 14, "#f2d260"), path("M176 63 L182 65 M192 63 L186 65", "none", stroke=INK, sw=1.6),
          path("M180 74 L184 78 L188 74 Z", "#8a2a1a"), path("M178 80 C182 84 186 84 190 80", "none", stroke="#8a2a1a", sw=1.4))
    _frame0(k, "#ffffff", INK, box="#a0a0a0")
    _number0(k, "6AAA", 82, INK, 64, .6)
    k.tag("UNIVERSITY OF ARKANSAS PINE BLUFF™", 141, 10.625, "#ffffff", SANS, "800", 0.4, x=128, fit=130)
    _dots0(k, 139, (52, 196), "#ffffff")


@ar("Fallen Firefighters' Memorial")
def fallen_firefighters(k):
    _frame0(k)
    k.add(path("M174 150 C176 130 166 112 178 98 C180 112 188 116 192 104 C198 92 190 78 200 66 C204 82 214 84 216 70 "
               "C218 58 230 54 232 40 C240 60 246 70 252 54 C258 70 270 66 270 50 C280 70 290 80 288 150 Z", "#c85020"),
          path("M196 150 C198 136 204 126 212 120 C216 132 230 134 236 120 C244 132 262 130 266 150 Z", "#e88a2a"))
    cx, cy = 244, 82
    arms = ""
    for a in (0, 90, 180, 270):
        arms += g(poly([(-6, -6), (-16, -30), (16, -30), (6, -6)], "#4a4a4a", stroke="#2a2a2a", sw=1), cx, cy, rotate=a)
    k.add(arms, circle(cx, cy, 13, "#7a2a1a", stroke="#2a2a2a", sw=1.4),
          path(f"M{cx - 5} {cy + 10} L{cx - 5} {cy - 10} M{cx + 5} {cy + 10} L{cx + 5} {cy - 10} "
               f"M{cx - 5} {cy - 4} L{cx + 5} {cy - 4} M{cx - 5} {cy + 3} L{cx + 5} {cy + 3}", "none", stroke=INK, sw=1.6))
    _stacked0(k, "FF", 24, 66, INK, 22, 28)
    _number0(k, "AAAD", 136, INK, 70, .6, 106)
    k.tag("FIREFIGHTERS' MEMORIAL", 141, 13.75, INK, OLDSERIF, "700", 0.2, x=148, fit=120)
    _dots0(k, 137, (52, 250))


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
