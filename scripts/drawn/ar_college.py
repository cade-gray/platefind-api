"""Arkansas's school, college, fraternity and sorority plates, drawn against the
Department of Finance and Administration's plate pages (two, National Park
College and University of the Ozarks, are only on its order forms).

School marks and fraternity arms are never copied: each becomes a plain shield,
letter or animal of our own in the same place, size and colours."""

import math

from kit import (CONDENSED, OLDSERIF, SANS, SCRIPT, SERIF, SLAB, circle, ellipse, g, line, path, poly, rect, star, text)
from ar import INK, ar, bottom, boxes, frame, holes, number, stacked, wordmark

WHITE = "#ffffff"

# ---------------------------------------------------------------- small helpers (also used by ar_military)

_WIDE = {"I": .32, "J": .56, "M": .9, "W": .98, " ": .34, ".": .3, ",": .3, "•": .4, "1": .52, "-": .36, "L": .6,
         "E": .66, "F": .6, "T": .62, "S": .66, "B": .7, "P": .66}


def arc_text(cx, cy, r, body, size, fill, mid=-90, spread=None, inside=False, family=SANS, weight="700"):
    """Letters set one by one around a circle, centred on angle `mid`. `inside`
    reads left to right along the bottom of the ring. `spread` is the whole arc in degrees."""
    adv = [_WIDE.get(c, .72) * size for c in body]
    total = sum(adv)
    span = spread if spread else math.degrees(total / r)
    out, run, sign = "", 0, -1 if inside else 1
    for ch, a in zip(body, adv):
        ang = mid + sign * span * ((run + a / 2) / total - .5)
        run += a
        if ch == " ":
            continue
        rad = math.radians(ang)
        rr = r + size * .7 if inside else r
        x, y = cx + rr * math.cos(rad), cy + rr * math.sin(rad)
        out += text(round(x, 2), round(y, 2), ch, size, fill, weight, family, rotate=round(ang + (-90 if inside else 90), 1))
    return out


def leaf(x, y, length, width, ang, fill, stroke=None, sw=None):
    """A pointed leaf growing from (x, y) in direction `ang`."""
    h = width / 2
    return g(path(f"M0 0 C{length * .25:.2f} {-h * 1.3:.2f} {length * .7:.2f} {-h * 1.1:.2f} {length} 0 "
                  f"C{length * .7:.2f} {h * 1.1:.2f} {length * .25:.2f} {h * 1.3:.2f} 0 0 Z", fill, stroke=stroke, sw=sw),
             round(x, 2), round(y, 2), rotate=round(ang, 1))


def shield(cx, top, w, h, fill, stroke=None, sw=None):
    """A plain heater shield, `w` wide and `h` tall."""
    a = w / 2
    return path(f"M{cx - a} {top} L{cx + a} {top} L{cx + a} {top + h * .42} C{cx + a} {top + h * .7} {cx + a * .5} "
                f"{top + h * .88} {cx} {top + h} C{cx - a * .5} {top + h * .88} {cx - a} {top + h * .7} {cx - a} "
                f"{top + h * .42} Z", fill, stroke=stroke, sw=sw)


def _glyph(ch, w, h, t):
    """The dies whose shape a text font can't give: flat-topped A, straight-sided O and 0, serifed I."""
    if ch == "A":
        top = w * .33
        a, b, c = (w - top) / 2, (w + top) / 2, h * .79
        lean = a / h                                  # how far a leg moves in per unit of height
        inl = t * .98
        return (f"M0 {h} L{a:.2f} 0 L{b:.2f} 0 L{w} {h} L{w - inl:.2f} {h} L{w - inl - (h - c) * lean:.2f} {c:.2f} "
                f"L{inl + (h - c) * lean:.2f} {c:.2f} L{inl:.2f} {h} Z "
                f"M{inl + (h - c + t) * lean:.2f} {c - t:.2f} L{w - inl - (h - c + t) * lean:.2f} {c - t:.2f} L{w / 2:.2f} "
                f"{h * .2:.2f} Z")
    if ch in "0O":
        r, q = w / 2, (w - 2 * t) / 2
        return (f"M0 {r:.2f} C0 {r * .4:.2f} {r * .4:.2f} 0 {r:.2f} 0 C{w - r * .4:.2f} 0 {w} {r * .4:.2f} {w} {r:.2f} "
                f"L{w} {h - r:.2f} C{w} {h - r * .4:.2f} {w - r * .4:.2f} {h} {r:.2f} {h} C{r * .4:.2f} {h} 0 {h - r * .4:.2f} 0 "
                f"{h - r:.2f} Z M{t} {t + q:.2f} L{t} {h - t - q:.2f} C{t} {h - t - q * .3:.2f} {t + q * .4:.2f} {h - t} {r:.2f} "
                f"{h - t} C{w - t - q * .4:.2f} {h - t} {w - t} {h - t - q * .3:.2f} {w - t} {h - t - q:.2f} L{w - t} {t + q:.2f} "
                f"C{w - t} {t + q * .3:.2f} {w - t - q * .4:.2f} {t} {r:.2f} {t} C{t + q * .4:.2f} {t} {t} {t + q * .3:.2f} {t} "
                f"{t + q:.2f} Z")
    if ch == "I":
        a, b, u = (w - t) / 2, (w + t) / 2, t * .85
        return (f"M0 0 L{w} 0 L{w} {u:.2f} L{b:.2f} {u:.2f} L{b:.2f} {h - u:.2f} L{w} {h - u:.2f} L{w} {h} L0 {h} L0 {h - u:.2f} "
                f"L{a:.2f} {h - u:.2f} L{a:.2f} {u:.2f} L0 {u:.2f} Z")
    return None


def dies(k, chars, x0, x1, fill, y=114, cap=66, gap=.25, edge=None, ew=.9, t=None, bold=1.6):
    """The serial with every character pressed in its own die, evenly spaced from x0 to x1. `gap` is the space
    between dies as a share of a die's width; a blank in `chars` is half a die."""
    wide = [{" ": .45, "1": .72, "I": .8}.get(c, 1) for c in chars]
    unit = (x1 - x0) / (sum(wide) + gap * (len(chars) - 1))
    t = t or cap * .135
    x = x0
    for c, w in zip(chars, wide):
        w *= unit
        d = _glyph(c, round(w, 2), cap, round(t, 2))
        if d:
            body = (f'<path d="{d}" fill="{fill}" fill-rule="evenodd"' +
                    (f' stroke="{edge}" stroke-width="{ew * 2}" stroke-linejoin="round" paint-order="stroke"' if edge else "") +
                    "/>")
            k.over(g(body, round(x, 2), round(y - cap, 2)))
        elif c != " ":
            number(k, c, x, x + w, fill, y=y, cap=cap, bold=bold, edge=edge, ew=ew)
        x += w + unit * gap


def pair(k, letters, x, fill, top=48, y=114, w=20, edge=None, ew=.7, t=5.4):
    """The two small letters one above the other in front of the serial."""
    cap = (y - top) * .44
    for ch, yy in zip(letters, (top + cap, y)):
        ww = 13.5 if ch == "I" else w
        dies(k, ch, x - ww / 2, x + ww / 2, fill, y=round(yy, 2), cap=round(cap, 2), edge=edge, ew=ew, t=t, bold=.9)


# ---------------------------------------------------------------- pictures

def ily_hand(c=INK):
    """The sign-language "I love you" hand: index and little fingers up, thumb out, middle two folded."""
    s = dict(fill="none", stroke=c, sw=1.7, cap="round", join="round")
    return (path("M24.5 137 C17 130 14.5 119 12.8 105 C11 91 8.6 80 9 70 C9.4 62 11.6 58 14.6 58 C19.4 58 21.4 66 21.8 76 "
                 "L22.2 88 C23 81 25.6 76.4 29 76.4 C31.4 76.4 32.8 78 33.6 81 C34.4 77 36 74.2 38.4 74.2 C41.4 74.2 43 78 "
                 "43.8 83 C43 68 46 45.4 54 45.4 C60.4 45.4 61 57 58.6 68 C56 80 53 90 54 98 C55 105 59 105.4 62 101 "
                 "C67 93 72 84.4 78 84.2 C83.4 84 85.4 90.4 82 94.4 C74.6 101 70.6 107 66.6 116 C62 126 56 134 48 137.6", **s) +
            path("M23.6 91 C23.8 101 25.8 111 29.8 111 C33 111 34 103 34 95 C34 89 34 85 33.6 81 M43.8 83 C45.4 94 45 111 "
                 "38.8 111 C35.4 111 34 105 33.6 100", **s) +
            path("M50 109.6 C43 111 38.4 118 38 127.6", **s))


def tree_crown(c, c2=None):
    """A broad oak in a local box about 56 wide and 80 tall, trunk foot at (0, 0)."""
    crown = path("M-6 -34 C-14 -30 -22 -32 -23 -38 C-29 -39 -30 -46 -26 -49 C-30 -54 -27 -60 -21 -60 C-21 -67 -14 -71 -8 -68 "
                 "C-5 -74 5 -75 8 -69 C14 -72 21 -68 21 -61 C27 -61 30 -54 26 -49 C30 -45 28 -39 23 -38 C21 -32 13 -30 6 -34 "
                 "C3 -31 -3 -31 -6 -34 Z", c)
    trunk = path("M-9 0 C-4 -3 -2.6 -10 -2.6 -18 L-3 -28 L-11 -38 L-9.4 -39.4 L-2.6 -33 L-1.4 -44 L1.4 -44 L2.6 -33 L9.4 -39.4 "
                 "L11 -38 L3 -28 L2.6 -18 C2.6 -10 4 -3 9 0 Z", c)
    gaps = ""
    if c2:
        for x, y, r, a in ((-16, -42, 3, 20), (-13, -56, 2.6, -30), (-3, -62, 2.4, 10), (9, -57, 3, 30), (17, -45, 2.6, -20),
                           (6, -46, 2, 15), (-6, -50, 2, -15), (14, -36, 1.8, 0), (-20, -49, 1.6, 40), (20, -54, 1.6, 0)):
            gaps += path(f"M{x - r * 1.5} {y} C{x - r} {y - r} {x + r * .4} {y - r * .9} {x + r * 1.4} {y - r * .3} "
                         f"C{x + r * .6} {y + r * .1} {x + r * .2} {y + r * .8} {x - r * .5} {y + r * .5} Z", c2)
    return crown + gaps + trunk


def greyhound(line_c="#10202e", collar="#7a0f35"):
    """A greyhound's head and neck running right: long flat skull, deep straight muzzle, small ear folded back."""
    return (path("M23 81.4 C31 73.6 40 70 50.6 68.8 C56 67.8 62 67.8 67 69.4 C71.4 70.8 74 73 76.4 75.8 C81 77.4 86.4 79.4 "
                 "90.4 81.8 C93.2 83.6 93.4 86.4 91 88.2 C88 90.2 84 90.6 79.6 90.4 C73 90.4 67 90.2 61.4 89.4 "
                 "C57.6 89.4 55 91.4 53 94.6 L48.6 98 C40.6 90.4 32 85.4 23 81.4 Z", WHITE, stroke=line_c, sw=1.6, join="round") +
            # cool shading along the throat and under the jaw
            path("M31 81.6 C41 82.6 50 87 56 90 L49 96.6 C43 90.4 37 85.8 31 81.6 Z", "#cfd9e0") +
            path("M60.6 88.2 C67 86.4 78 87.2 86 88.6 C82 89.8 68 89.8 60.6 88.2 Z", "#cfd9e0") +
            # the small ear, folded back along the neck
            path("M59.4 68.4 C55 65.6 50 66.2 46.6 69 C43.4 71.6 40.4 73.4 36.6 74.4 C41 77.4 47.6 77.4 52.4 75 "
                 "C55.6 73.6 58.4 71.4 59.4 68.4 Z", WHITE, stroke=line_c, sw=1.3, join="round") +
            path("M55.4 69 C51.6 68.4 49 70 46.4 72 C44.6 73.4 43 74.2 41.4 74.6 C45.6 75.6 52.6 74 55.4 69 Z", "#b9c6cf") +
            # almond eye under a flat brow
            path("M67.6 75.4 C69.6 74 72.2 74.2 74.2 76.2 C72.2 77.4 69.4 77.2 67.6 75.4 Z", line_c) +
            circle(71.4, 75.3, .5, WHITE) +
            path("M65.6 73.4 C68.6 72 71.6 72.4 74.4 74.4", "none", stroke=line_c, sw=1, cap="round") +
            # nose leather, mouth line and cheek
            path("M88.6 80.7 C92 82 93.8 84 92.6 86 C90.6 86.8 88.8 85.4 88.2 83.4 Z", line_c) +
            path("M90.4 87.2 C85.6 87 80 86.4 74 86.8", "none", stroke=line_c, sw=1, cap="round") +
            path("M61.8 80 C64 83 63.8 86.4 61.4 89.2", "none", stroke=line_c, sw=1.1, cap="round") +
            # wide collar
            path("M11 85.6 L19.6 78.6 C32 79.6 44 85.6 54.4 93.4 L49.4 99.2 C38 91 25 86.4 11 85.6 Z", collar, stroke=line_c,
                 sw=1.5, join="round"))


def big_oak(c, gap):
    """The wide old oak printed faintly behind the serial, in plate units: ragged leaf clusters round a solid
    crown, daylight through it, a short trunk running off the bottom edge."""
    crown = path("M150 46 C146 38 152 28 161 27 C162 16 174 9 185 13 C190 4 206 0 216 5 C228 0 242 6 246 16 C258 19 264 30 260 40 "
                 "C267 48 266 62 257 68 C258 78 249 87 239 85 C233 93 221 94 214 88 C205 94 193 92 188 85 C177 88 166 82 165 73 "
                 "C153 72 145 58 150 46 Z", c)
    out = crown
    pts = ((150, 46), (152, 34), (162, 26), (170, 15), (185, 11), (198, 4), (216, 4), (232, 5), (246, 15), (257, 25), (261, 40),
           (265, 54), (258, 67), (254, 79), (240, 85), (226, 91), (213, 89), (200, 91), (187, 86), (174, 83), (165, 74), (153, 66),
           (147, 56))
    for i, (x, y) in enumerate(pts):
        for j in range(5):
            a = math.radians(i * 47 + j * 72)
            r = 3 + (i * 7 + j * 5) % 5
            out += leaf(x + r * math.cos(a), y + r * math.sin(a), 5 + (i + j) % 3, 3.4, i * 31 + j * 77, c)
    for i in range(46):
        a, r = math.radians(i * 137.5), 6.6 * math.sqrt(i + 1)
        x, y = 206 + r * 1.12 * math.cos(a), 47 + r * .78 * math.sin(a)
        out += leaf(x, y, 5 + i % 4, 2.6 + i % 3 * .7, i * 61, gap)
    return (out + path("M186 152 C196 146 200 134 200.6 120 L200 88 L188 74 L191 72 L203 82 L206 60 L210.6 60 L211 84 L224 70 L227 73 "
                       "L215 90 L215 120 C215.6 134 219 146 230 152 Z", c))


# ---------------------------------------------------------------- plates

RED = "#cf2028"
SILVER_EDGE = "#a9a9ad"


@ar("Arkansas School for the Deaf")
def school_for_the_deaf(k):
    frame(k, k.lin([(0, "#8db1e2"), (.4, "#c6d8f1"), (.72, "#fbfcfe"), (1, "#ffffff")], x1=.8, y1=0, x2=.3, y2=1),
          "#2a5192", box="#a9c1e4", head_w=139, head_h=34, head_y=41)
    k.add(ily_hand())
    for i, w in enumerate(("American", "Sign", "Language")):
        k.add(text(63.5, 52.4 + i * 7.8, w, 6.2, "#3f444c", "400", OLDSERIF, "start"))
    k.add(text(79, 78.4, "\u201cI Love You\u201d", 6.6, "#3f444c", "700", OLDSERIF, style="italic", fit=33))
    pair(k, "AD", 111, RED)
    dies(k, "AAAA", 134.5, 283, RED)
    bottom(k, "Arkansas School for the Deaf", INK, 162, 10.4, family=SLAB, y=137.6)


@ar("Henderson State University")
def henderson(k):
    frame(k, head_fill="#231f28", box="#b9b9b9", hole_edge="#4a4a4a")
    # the athletic mark becomes a plain slanted block H with a grey name bar across it
    h = [(53, 61), (72, 61), (65, 75), (74, 75), (81, 61), (101, 61), (79, 104), (59, 104), (66, 90), (57, 90), (50, 104),
         (31, 104)]
    k.add(poly(h, "#231f28", stroke="#231f28", sw=5), poly(h, WHITE, stroke=WHITE, sw=2.4), poly(h, "#b0243f"))
    k.add(path("M34 76.6 L105 76.6 L98.6 89.4 L27.6 89.4 Z", "#8d8d90", stroke="#231f28", sw=5, join="round"),
          path("M34 76.6 L105 76.6 L98.6 89.4 L27.6 89.4 Z", "#8d8d90", stroke=WHITE, sw=2.2, join="round"),
          text(66, 87, "REDDIES", 11.4, WHITE, "900", SANS, ls=1.6, style="italic", fit=62))
    dies(k, "0AAA", 134, 286, "#231f28", y=117, edge=SILVER_EDGE)
    bottom(k, "Henderson State University", "#b0243f", 163, 12.6, family=OLDSERIF, weight="400", caps=True, y=137.5)


@ar("Hendrix College")
def hendrix(k):
    k.add(rect(0, 0, 300, 50, "#f6921e"))
    frame(k, "#ffffff", WHITE, box="#b0660d", hole_edge="#b4b4b4", head_x=143.5, head_y=42, head_w=142, head_h=31)
    k.add(rect(22.5, 56, 53, 5.4, "#1f1f21"), shield(49, 64, 53, 61, "#f6921e"),
          text(49, 75.6, "HENDRIX", 9.2, WHITE, "400", OLDSERIF, fit=42))
    for x in (31, 43.4, 55.8):
        k.add(path(f"M{x} 104.6 L{x} 87 C{x} 83 {x + 2.6} 80.6 {x + 5.6} 80.6 C{x + 8.6} 80.6 {x + 11.2} 83 {x + 11.2} 87 "
                   f"L{x + 11.2} 104.6 Z", WHITE))
    number(k, "11BZ0", 107, 268, "#1f1f21", y=117)
    bottom(k, "Hendrix", "#1f1f21", 79, 18.6, x=148.5, y=137.6, family=OLDSERIF, caps=True)


@ar("John Brown University")
def john_brown(k):
    navy = "#003370"
    frame(k, head_fill=navy, box="#b4b4b4", hole_edge="#5a5a5a")
    out = ("M52 48.6 C61 53.6 70 56 78.4 56.6 C80.4 66 80 78 75.6 89 C71 100 62 108.6 52 113.4 C42 108.6 33 100 28.4 89 "
           "C24 78 23.6 66 25.6 56.6 C34 56 43 53.6 52 48.6 Z")
    k.defs.append(f'<clipPath id="{k.id("sh")}"><path d="{out}"/></clipPath>')
    field = (rect(20, 45, 29.9, 28, "#27c4f4") + rect(54.1, 45, 30, 28, navy) + rect(20, 77.6, 29.9, 40, navy) +
             rect(54.1, 77.6, 30, 40, navy))
    # a crenellated wall across the light quarter
    wall = "".join(rect(28 + i * 5.6, 60.4, 3, 4.4, WHITE) for i in range(4))
    k.add(f'<g clip-path="url(#{k.id("sh")})">{rect(20, 45, 64, 70, WHITE)}{field}{rect(20, 45, 29.9, 13.4, WHITE)}'
          f'{wall}{circle(52, 75.3, 4.8, WHITE)}</g>',
          path(out, "none", stroke=WHITE, sw=9), path(out, "none", stroke=navy, sw=4, join="round"))
    pair(k, "JB", 111, "#00147a", edge=SILVER_EDGE)
    dies(k, "LV2E", 134, 283, "#00147a", edge=SILVER_EDGE)
    bottom(k, "JOHN BROWN UNIVERSITY", navy, 141, 11.2, x=150, family=OLDSERIF, weight="400", y=133.6)


@ar("Kappa Alpha Psi Fraternity")
def kappa_alpha_psi(k):
    k.face = k.lin([(0, "#dc1f22"), (.16, "#e0503f"), (.34, "#eda184"), (.55, "#ffffff"), (1, "#ffffff")])
    k.add(text(149, 30.4, "ARKANSAS", 28.6, WHITE, "900", SANS, ls=.6, fit=168, stroke=WHITE, sw=1.4))
    holes(k, WHITE, "none", low=None, r=2.9)
    holes(k, WHITE, "#b9b9b9", top=None)
    # the fraternity's arms become a plain party-coloured shield with a ribbon; its letters stay
    edge = "#231f20"
    body = ("M31 57 C36 58.6 40 57.6 43.6 54.6 C46 57 49 58.2 51.4 58.2 C54 58.2 57 57 59.4 54.6 C63 57.6 67 58.6 72 57 "
            "C67.6 62 66 66 67.6 71 C70.6 77 70 85 66 90 C62 95 55.6 96 51.5 100.6 C47.4 96 41 95 37 90 C33 85 32.4 77 35.4 71 "
            "C37 66 35.4 62 31 57 Z")
    k.defs.append(f'<clipPath id="{k.id("sh")}"><path d="{body}"/></clipPath>')
    k.add(path("M43.4 56 C43 49 47 44.6 52 44.6 C57 44.6 59.6 48 59 53 L56.4 58 L46.6 58 Z", "#f3d425", stroke=edge, sw=.9,
               join="round"),
          path("M46.4 55 C46.4 50.4 48.6 47.6 52 47.4 M49.6 56 C49.4 52.6 50.8 50.4 53.4 50.2 M53 56.4 C53.2 54.4 54.4 53.2 56.6 53",
               "none", stroke=edge, sw=.7, cap="round"),
          f'<g clip-path="url(#{k.id("sh")})">{rect(28, 52, 46, 50, WHITE)}{rect(28, 70.4, 19, 32, "#e2232a")}'
          f'{rect(56, 70.4, 20, 32, "#f7e017")}{line(28, 70.4, 76, 70.4, edge, 1)}{line(47, 70.4, 47, 102, edge, 1)}'
          f'{line(56, 70.4, 56, 102, edge, 1)}</g>',
          path(body, "none", stroke=edge, sw=1.3, join="round"),
          star(41, 62.4, 2.2, "#b08a24"), star(51.5, 63.6, 2.2, "#b08a24"), star(62, 62.4, 2.2, "#b08a24"),
          text(51.5, 87, "\u039a", 9.6, "#c8202e", "700", SERIF))
    k.add(path("M18 96.4 L31 92.6 L31 101 L20.4 101 L23.4 98.2 Z M85 96.4 L72 92.6 L72 101 L82.6 101 L79.6 98.2 Z", "#c41f27",
               stroke=edge, sw=.7, join="round"),
          path("M27 92.4 C34 91 39 95 41.4 100.6 C46 102.8 57 102.8 61.6 100.6 C64 95 69 91 76 92.4 C76.4 96 75.4 99 73 101.6 "
               "C61 110.6 42 110.6 30 101.6 C27.6 99 26.6 96 27 92.4 Z", WHITE, stroke=edge, sw=.8, join="round"),
          path("M27 92.4 C34 91 39 95 41.4 100.6 C37.4 100.4 33.6 99.4 30.6 97.4 C28.6 96 27.4 94.4 27 92.4 Z "
               "M76 92.4 C69 91 64 95 61.6 100.6 C65.6 100.4 69.4 99.4 72.4 97.4 C74.4 96 75.6 94.4 76 92.4 Z", "#e2232a",
               stroke=edge, sw=.7, join="round"))
    for i, (a, b) in enumerate((("\u039a", "\u03a6"), ("\u0391", "\u039d"), ("\u03a8", "\u03a0"))):
        k.add(text(23.5, 68.4 + i * 9.7, a, 11, INK, "400", OLDSERIF), text(80, 68.4 + i * 9.7, b, 11, INK, "400", OLDSERIF))
    pair(k, "IU", 111, "#1f1c1d", edge="#b0b0b0")
    dies(k, "AAAA", 134.5, 282, "#1f1c1d", edge="#b0b0b0")
    bottom(k, "KAPPA ALPHA PSI FRATERNITY INC.", INK, 162, 8.6, y=135.6)


@ar("Lyon College")
def lyon(k):
    # the college tartan runs across the top: dark red with crossing navy bands and fine white lines
    k.defs.append(f'<clipPath id="{k.id("tt")}"><rect x="0" y="0" width="300" height="47.6"/></clipPath>')
    t = rect(0, 0, 300, 48, "#7b0d10")
    for i in range(-2, 9):
        x = i * 38.5 + 4
        for d in (1, -1):
            a, b = (x, x + 48) if d > 0 else (x + 48, x)
            t += line(a, 0, b, 48, "#161c3a", 13, .82, "butt")
    for i in range(-2, 9):
        x = i * 38.5 + 4
        for d in (1, -1):
            for o in (-4, 4):
                a, b = (x + o, x + 48 + o) if d > 0 else (x + 48 + o, x + o)
                t += line(a, 0, b, 48, "#c9cddb", .6, .8, "butt")
    k.add(f'<g clip-path="url(#{k.id("tt")})">{t}</g>')
    frame(k, "#ffffff", WHITE, box="#e4e4e8", hole_edge="#9a9a9a", head_x=145.5, head_y=40.4, head_w=141, head_h=30)
    # the arms become a plain blue shield: red chief with the name, gold cross, laurel round the point
    gold, blue = "#e9dcaa", "#0f2f4c"
    for side in (1, -1):
        for i in range(12):
            a = math.radians(2 + i * 7.9)             # from beside the shield round to its point
            x, y = 47 + side * 27.6 * math.cos(a), 83 + 33 * math.sin(a)
            grow = math.degrees(math.atan2(-33 * math.cos(a), side * 27.6 * math.sin(a)))
            k.add(leaf(x, y, 7, 4.2, grow - 24, "#2c5a49", "#17382c", .5), leaf(x, y, 7, 4.2, grow + 24, "#3b6f59", "#17382c", .5))
    body = ("M24.4 57.4 C32 60.6 41 59.8 47 54.4 C53 59.8 62 60.6 69.6 57.4 C73 74 71 88 62 98 C57 103.6 51 107 47 110.4 "
            "C43 107 37 103.6 32 98 C23 88 21 74 24.4 57.4 Z")
    k.defs.append(f'<clipPath id="{k.id("sh")}"><path d="{body}"/></clipPath>')
    k.add(f'<g clip-path="url(#{k.id("sh")})">{rect(20, 50, 56, 62, blue)}{rect(20, 50, 56, 20, "#7b1416")}'
          f'{line(20, 70, 76, 70, gold, 1)}</g>',
          path(body, "none", stroke=gold, sw=1.3, join="round"),
          text(47, 67.4, "LYON", 9.4, gold, "400", OLDSERIF, ls=1.4),
          path("M45.7 73 L48.3 73 L48.3 84.2 L60 84.2 L60 86.8 L48.3 86.8 L48.3 107 L45.7 107 L45.7 86.8 L34 86.8 L34 84.2 "
               "L45.7 84.2 Z", gold),
          circle(47, 85.5, 4.2, "none", stroke=gold, sw=1.4))
    for x, y in ((47, 73), (33.4, 85.5), (60.6, 85.5)):
        k.add(circle(x, y, 1.9, gold))
    # an oil lamp, an open book and stars in the quarters
    k.add(path("M29.4 77.6 C32 80.6 35 81.6 38 81 C40.4 80.4 42 78 43 75.6 C41 76.4 39.4 76.6 37.6 76.6 L31 76.6 C29.6 76.6 "
               "28.8 76.8 29.4 77.6 Z M34 81.6 L38 81.6 L39 83 L33 83 Z", WHITE),
          path("M52 75.6 C54.6 74.8 57 75 58.8 76.2 C60.6 75 63 74.8 65.6 75.6 L65.6 81.6 C63 80.8 60.6 81 58.8 82.2 C57 81 54.6 "
               "80.8 52 81.6 Z", "none", stroke=WHITE, sw=1), line(58.8, 76.2, 58.8, 82, WHITE, .8))
    for x, y in ((38, 91), (34.6, 98), (41.4, 98), (38, 102.4)):
        k.add(star(x, y, 1.5, WHITE))
    k.add(star(56, 95, 4.6, WHITE))
    number(k, "13KSF", 118, 271, "#050505", y=113.4, cap=54)
    k.tag("LYON COLLEGE", 129.4, 10.2, "#1c4a63", OLDSERIF, "700", 3.2, x=152.6, fit=None)


@ar("Mid-South Community College")
def mid_south(k):
    k.add(rect(0, 119.6, 300, 31, "#050505"))
    frame(k, head_fill=INK, box="#c4c4c4", hole=None, head_w=141, head_h=35, head_y=42)
    holes(k, low=None)
    holes(k, WHITE, "none", top=None)
    # a plain greyhound's head stands in for the college's own
    k.add(greyhound())
    pair(k, "MC", 110.5, "#6b0b2f", edge="#dccbd2")
    dies(k, "AAAA", 134.5, 283, "#6b0b2f", edge="#dccbd2")
    bottom(k, "MID-SOUTH COMMUNITY COLLEGE", WHITE, 148, 11.2, y=137.6)


@ar("NorthWest Arkansas Community College")
def nwacc(k):
    dark, mid, pale = "#1e4a22", "#5d8f68", "#bfd4bf"
    k.add(big_oak(pale, "#f3f7f3"))
    frame(k, head_fill=dark, box="#4a4a4a", hole="none", hole_edge="#7d8a7d", head_x=152, head_w=130, head_h=29, head_y=39)
    # an open double ring round an oak, with the college's letters across the gap
    for r, w, c in ((26, 6, dark), (18.6, 5, mid)):
        a = math.radians(17 if r > 20 else 25)
        x, y = r * math.cos(a), r * math.sin(a)
        k.add(path(f"M{39 + x:.2f} {88 - y:.2f} A{r} {r} 0 1 0 {39 + x:.2f} {88 + y:.2f}", "none", stroke=c, sw=w))
    k.add(g(tree_crown("#6f9a78", "#ffffff"), 38, 106.4, .38),
          text(76.4, 92.6, "NWACC", 12.4, "#2b3a2d", "400", SANS, fit=42))
    pair(k, "NW", 113, dark, top=55, y=119.6, w=20)
    dies(k, "AAAA", 128, 288, dark, y=119.6, cap=64.6, gap=.05)
    bottom(k, "NORTHWEST ARKANSAS COMMUNITY COLLEGE", dark, 159, 8.6, x=150, y=138.4, weight="500")
