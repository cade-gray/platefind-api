"""Alabama cause, organisation and wildlife plates (roster 20-66), drawn against the Alabama Department of
Revenue's plate gallery (revenue.alabama.gov/license-plates/<plate>). Most are full-colour pictures printed on
an inset panel with a white margin, so `panel()` clips each scene to that rounded panel; pictures are written
in plate coordinates (300x150)."""

import math
import random

from kit import (BLOCK, OLDSERIF, SANS, SCRIPT, SERIF, circle, drawn, ellipse, g, line, path, poly,
                 rect, star, text)
from al import number
import shapes as sh

AL = "Alabama"
INK = "#121212"
WHITE = "#ffffff"
HAND = "'Marker Felt','Chalkboard SE','Comic Sans MS',cursive"
GEO = "Futura,'Avenir Next','Century Gothic','Helvetica Neue',Arial,sans-serif"


def al(design):
    return drawn(AL, design)


# ------------------------------------------------------------------ frame

def clip(k, name, d):
    """Register a clip path made of path data and return its reference."""
    cid = k.id(name)
    k.defs.append(f'<clipPath id="{cid}"><path d="{d}"/></clipPath>')
    return f"url(#{cid})"


def clipped(ref, *art):
    return f'<g clip-path="{ref}">{"".join(art)}</g>'


def rounded(x, y, w, h, r):
    return (f"M{x + r} {y} H{x + w - r} A{r} {r} 0 0 1 {x + w} {y + r} V{y + h - r} A{r} {r} 0 0 1 {x + w - r} {y + h} "
            f"H{x + r} A{r} {r} 0 0 1 {x} {y + h - r} V{y + r} A{r} {r} 0 0 1 {x + r} {y} Z")


def panel(k, fill, *art, edge="#f6f6f3", border=None, bw=2):
    """The printed panel inside the plate's white margin; art is clipped to it."""
    k.face = edge
    d = rounded(4.5, 4.5, 291, 141, 10)
    k.add(clipped(clip(k, "panel", d), rect(0, 0, 300, 150, fill), *art))
    if border:
        k.add(path(d, "none", stroke=border, sw=bw))


def head(k, fill=INK, x=150, y=33.5, size=28.2, stroke=None, sw=None, weight="400", over=False):
    t = text(x, y, "ALABAMA", size, fill, weight, OLDSERIF, "middle", 0, stroke=stroke, sw=sw)
    (k.over if over else k.add)(t)


def num(k, x0=68, x1=288, top=43, base=114, n=6, chars=None):
    """Alabama's shared serial dies, from x0 to x1 between top and base."""
    number(k, x0, x1, base, base - top, INK, n, chars)


def heart(cx, cy, w, fill, h=None, stroke=None, sw=None):
    """Alabama's broad heart, centred on (cx, cy)."""
    h = h or w * .84
    d = ("M0 -.3 C-.1 -.5 -.27 -.52 -.36 -.48 C-.52 -.42 -.54 -.2 -.45 -.02 C-.35 .2 -.12 .33 0 .5 "
         "C.12 .33 .35 .2 .45 -.02 C.54 -.2 .52 -.42 .36 -.48 C.27 -.52 .1 -.5 0 -.3 Z")
    pts = []
    for tok in d.replace("M", "M ").replace("C", "C ").replace("Z", "Z").split():
        pts.append(tok)
    out, i = [], 0
    for tok in pts:
        if tok in "MCZ":
            out.append(tok)
        else:
            v = float(tok)
            out.append(f"{(cx + v * w) if i % 2 == 0 else (cy + v * h):.2f}")
            i += 1
    return path(" ".join(out), fill, stroke=stroke, sw=sw)


def dixie(cx, cy, w, fill, ink=WHITE, stroke=None, sw=None, family=SANS):
    """The "Heart of Dixie" heart: three lines of lettering inside the broad heart."""
    s = w / 30
    return (heart(cx, cy, w, fill, stroke=stroke, sw=sw) +
            text(cx, cy - 3.4 * s, "HEART", 5.6 * s, ink, "800", family, ls=.3 * s) +
            text(cx, cy + 1 * s, "OF", 3.4 * s, ink, "800", family) +
            text(cx, cy + 6 * s, "DIXIE", 5 * s, ink, "800", family, ls=.2 * s))


AL_SHAPE = ("M10 0 L62 0 L75 47 C79 53 75 58 78 63 C80 68 77 74 79 83 L25 83 C24 87 30 90 28 96 L20 100 "
            "C20 95 18 91 16 91 C15 94 16 97 14 98 L8 97 L5 62 Z")


def state(x, y, h, fill, stroke=None, sw=None, opacity=None):
    """Alabama's outline, h tall (about .75h wide), top left corner at (x, y)."""
    s = h / 100
    return g(path(AL_SHAPE, fill, stroke=stroke, sw=sw / s if sw else None, join="round", opacity=opacity),
             x - 5 * s, y, s)


def gull(x, y, s, fill=INK, rot=0):
    """A bird in flight seen from the side: two bent wings, body and tail."""
    return g(path("M-14 -9 C-8 -8 -4 -4 -1 -1.5 C2 -2.5 4 -1 6 1 C10 2 14 5 17 10 C12 6 8 5 4 5 C2 7 -1 7 -4 5.5 "
                  "L-7 6 L-5 3 C-5 0 -8 -5 -14 -9 Z", fill), x, y, s, rotate=rot)


def spruce(x, base, h, fill, w=None, opacity=None):
    """A pine silhouette with drooping, uneven tiers."""
    w = w or h * .42
    left, right, n = [], [], 6
    for i in range(1, n + 1):
        t = i / n
        y = base - h + h * .94 * t
        half = w / 2 * (t ** .85)
        left.append((x - half, y))
        left.append((x - half * .45, y - h * .035))
        right.append((x + half * .94, y + h * .012))
        right.append((x + half * .4, y - h * .03))
    pts = [(x, base - h)] + right + [(x + h * .02, base), (x - h * .02, base)] + left[::-1]
    # tiers read top to bottom on the right, bottom to top on the left
    return poly(pts, fill, opacity)


# ------------------------------------------------------------------ 20-28

@al("Dolly Parton's Imagination Library")
def imagination_library(k):
    k.face = "#fdfdfd"
    d = rounded(14, 12, 272, 126, 8)
    c = clip(k, "panel", d)
    hair = k.lin([(0, "#efdcb0"), (.45, "#e0c48c"), (1, "#cdab70")], x2=.4)
    skin = k.lin([(0, "#f3c9b0"), (.6, "#f0c0a4"), (1, "#dfa287")])
    denim = k.lin([(0, "#5e93bb"), (1, "#3c6f9a")])
    # an anonymous woman in the reference's pose: big blonde hair, head tilted, denim jacket
    woman = (
        # far-side locks and the hair behind the face
        path("M50 82 C54 92 53 103 57 117 C52 113 49 109 47.5 104 C48.5 111 51 116 54 120 C46 117 42 110 40 103 Z", "#e6cf9f")
        + path("M50 86 C52 95 51 104 53.5 113 M46 100 C46.5 107 48 112 51 116", "none", stroke="#c9a96c", sw=.7, cap="round")
        + path("M10 50 C15 42 21 37 29 37.6 C33 36.6 37 38 41 37.8 C48 38 52.5 43 53 50 C57.5 52 60 56 60 61 "
               "C62.5 68 61.5 77 58 82 C55 86 53 88 52 92 L46 98 L20 106 L10 108 Z", hair)
        # neck and open collar
        + path("M21 98 L38 104 C36 108 35 111 36 115 C38 123 41 131 45 140 L26 140 L16 116 Z", "#e3ab8f")
        + path("M22 101 C27 107 33 109.5 38 107 C36 111 34.5 113 30 112 C26 110 23 106 22 101 Z", "#c98b70", opacity=.75)
        # jacket
        + path("M10 110 C15 113 18 118 23 121 C27 124 30 131 33 140 L10 140 Z", denim)
        + path("M33 109 C36 107.5 40 108 43 111 C49 118 54 128 60 140 L45 140 C41 131 36 124 32 117 C31 114 31 111 33 109 Z", denim)
        + path("M33 109 C36 107.5 40 108 43 111 L39 119 C36 118 33 116 32 114 C31.4 112 32 110 33 109 Z", "#2f5a83")
        + path("M36 121 C39.5 127 42.5 133 45 140 M41 113 C46 121 51 130 55 140 M14 122 C18 124 22 127 25 131 M14 133 L27 131",
               "none", stroke="#d7e4ee", sw=.55, opacity=.8)
        + circle(41.5, 122, .9, "#eef3f6") + circle(45.5, 130.5, .9, "#eef3f6")
        # face
        + path("M17.5 78 C16.6 87 18 97 23.5 103 C28 107.6 34 109 38 106.4 C44 102 49 94 50.2 85 C51 79 51 73 49 69 "
               "C40 64 24 66 17.5 78 Z", skin)
        + ellipse(23.4, 90, 4, 5, "#eb9a86", opacity=.22, rotate=20) + ellipse(45.8, 92.5, 2.2, 4, "#eb9a86", opacity=.25)
        # brows, eyes: the head tilts, so the far eye sits lower
        + path("M26.5 75.6 C29.5 73 33 73 36 75.4 M42.2 78 C45 76.4 47.8 77 50 79.4", "none", stroke="#a47a50", sw=.8, cap="round")
        + path("M27.2 79.6 C29.4 77 33.4 77 36 80.6 C33 82.2 29.8 82 27.2 79.6 Z", "#ffffff")
        + path("M42 83 C44 80.8 47.2 81 49.4 84 C47 85.8 44.2 85.4 42 83 Z", "#ffffff")
        + circle(31.8, 79.8, 1.7, "#6f8478") + circle(45.9, 83.3, 1.55, "#6f8478")
        + circle(31.8, 79.8, .85, "#16202a") + circle(45.9, 83.3, .8, "#16202a")
        + circle(32.3, 79.2, .32, "#ffffff") + circle(46.4, 82.8, .3, "#ffffff")
        + path("M26.6 79 C29.2 76 33.8 76.2 36.3 80.4 M41.8 82.8 C44 80 47.6 80.4 50 84", "none", stroke="#3a2a22", sw=.95, cap="round")
        # nose and smile
        + path("M37.4 91.6 C38.4 93.2 40.4 93.6 41.6 92.4 M40.4 84.6 C40.2 87.4 41.8 89.4 41.8 91.4", "none", stroke="#c78468", sw=.7, cap="round")
        + path("M27.6 94.6 C30.6 95 33 95.6 35 96.6 C37 96.6 39 97.6 40.8 98.6 C38.6 101.6 35 101.8 32 100 C30 98.8 28.6 96.8 27.6 94.6 Z", "#cf5a66")
        + path("M29.6 96 C33 97 36.6 98.2 39.4 98.9 C36.4 100 32 99 29.6 96 Z", "#ffffff")
        + path("M31.4 104 C33 104.8 34.6 105 36 104.6", "none", stroke="#d39478", sw=.6, cap="round")
        # fringe sweeping across the forehead and the locks framing the face
        + path("M10 60 C18 50 36 48 50 54 C55 58 55 66 53 72 C52 78 52 80 51.6 84 C50.4 78 49.6 74 47 71 C38 74.4 24 72 19.4 82 "
               "C18 88 19 96 21 101 C16 106 12 108 10 108 Z", hair)
        + path("M10 90 C16 92 19 98 21 103 C24 112 32 117 33 126 C33.6 131 32 135 30 139 C30.4 130 27 125 21 121 C15 117 11 112 10 108 Z", "#dcbc80")
        + path("M12 74 C20 61 38 57 52 62 M12 66 C22 53 40 50 53 57 M16 80 C22 68 36 65 48 70 M13 57 C22 46 36 43 50 50 "
               "M20 44 C28 39 40 40 48 45 M55 60 C58 66 58 74 55 81 M14 95 C18 102 21 110 28 117", "none",
               stroke="#f7e8c4", sw=1, cap="round", opacity=.85)
        + path("M12 70 C22 57 40 54 53 60 M18 76 C26 66 38 63 50 67 M14 53 C24 43 38 41 50 47 M57 60 C60 67 60 74 57 80 "
               "M15 84 C15 94 18 100 23 108 M24 113 C29 119 31.4 126 30.6 134", "none", stroke="#a57a42", sw=.7, cap="round", opacity=.75)
    )
    k.add(clipped(c, rect(14, 12, 272, 28.5, "#1b77a4"), woman), path(d, "none", stroke="#dd2a2f", sw=1))
    head(k, WHITE, 150, 34, 28)
    k.add(text(20, 24.5, "Inspire a", 7.4, WHITE, "700", SANS, "start"), heart(57.4, 21.4, 9.6, "#e5312f"),
          text(20, 31.4, "of Reading", 7.4, WHITE, "700", SANS, "start"))
    num(k, 76, 275, 46, 111.5)
    k.tag("Dolly Parton's", 123, 10.5, "#dd2a2f", SCRIPT, "700", 0, x=148)
    k.over(text(95, 134, "I", 14, INK, "700", OLDSERIF, "start", sx=.8), text(100, 134, "MAGINATION", 11, INK, "700", OLDSERIF, "start", sx=.8, fit=57),
           text(160.5, 134, "L", 14, INK, "700", OLDSERIF, "start", sx=.8), text(168, 134, "IBRARY", 11, INK, "700", OLDSERIF, "start", sx=.8, fit=36))


def flecks(seed, n, box, colors, rx=(1, 2), ry=(1.4, 3), lean=20):
    """Feather flecks: short leaning lozenges scattered over a box (clip them to the bird)."""
    r = random.Random(seed)
    out = ""
    for _ in range(n):
        x, y = r.uniform(box[0], box[2]), r.uniform(box[1], box[3])
        a, b = r.uniform(*rx), r.uniform(*ry)
        c = r.choice(colors)
        out += (f'<path d="M0 {-b:.1f} C{a:.1f} {-b * .3:.1f} {a:.1f} {b * .5:.1f} 0 {b:.1f} C{-a:.1f} {b * .5:.1f} '
                f'{-a:.1f} {-b * .3:.1f} 0 {-b:.1f} Z" fill="{c}" transform="translate({x:.1f} {y:.1f}) rotate({r.uniform(-lean, lean):.0f})"/>')
    return out


@al("Protect Wildlife")
def protect_wildlife(k):
    sky = k.lin([(0, "#16233f"), (.12, "#3a4858"), (.2, "#9c978c"), (.27, "#ecc48c"), (.6, "#f6cf95"), (1, "#eebd7f")])
    navy = "#1b2a55"
    bands = (path("M40 52 C90 46 150 56 210 50 C250 47 280 52 300 50 L300 58 C250 62 200 56 150 62 C100 66 70 60 40 62 Z", "#e2ab6c", opacity=.45)
             + path("M60 76 C120 70 170 82 230 76 C260 74 285 78 300 76 L300 84 C240 90 190 82 130 88 C100 90 80 86 60 86 Z", "#fbe0b0", opacity=.6)
             + path("M0 100 C60 92 120 100 180 95 C230 92 270 98 300 95 L300 112 L0 112 Z", "#dba365", opacity=.55)
             + path("M60 116 C100 108 140 113 175 109 C215 104 260 111 300 107 L300 150 L60 150 Z", "#a87d54"))
    trees = "".join(spruce(x, 156, h, "#2f5560", h * .95) for x, h in ((106, 34), (119, 41), (172, 36), (200, 34), (213, 42), (228, 36), (262, 34), (277, 42), (292, 44)))
    trees += path("M60 129 C100 124 150 129 190 126 C230 123 270 128 300 124 L300 150 L60 150 Z", navy)
    trees += "".join(spruce(x, 156, h, navy, h * 1.1) for x, h in ((78, 33), (92, 31), (107, 33), (121, 30), (136, 33), (150, 31), (166, 34), (186, 32), (205, 33), (222, 31), (240, 35), (258, 33), (275, 34), (294, 36)))
    # the dark spruce the owl sits against
    halo = path("M5 146 L5 38 L13 35 L14 38 L18 36.5 L19 41 L23 42.5 L20.5 46 L25 49 L30 50 L30 47.5 L34 48 L34 44.5 L38 45.5 L41 50 "
                "L48 61 L46 65 L51 69 L47.5 73 L49 80 L46.5 82 L53.5 85 L51 90 L52.5 95 L50 97 L58 98 L60 103 L64 106 "
                "C70 110 74 118 77 128 L82 146 Z", navy)
    body = ("M4 38 C9 41 15 45 20.5 50 C27 48.6 34 51 38.5 51.6 C41 48 40.6 43 43 39.4 C45.4 42 46.6 48 45.6 55 C46.4 62 45.6 70 46 78 "
            "C48 88 52 96 56.5 104 C62.5 116 67 131 69.5 146 L4 146 Z")
    oc = clip(k, "owl", body)
    fur = k.lin([(0, "#9a4a18"), (.35, "#a9561d"), (1, "#7a3510")])
    dark, rust, tan, pale = "#1c1009", "#8a3a10", "#d98c3a", "#f3c27c"
    breast = flecks(3, 70, (6, 80, 48, 112), [dark, dark, tan, rust], (1.4, 2.6), (1.6, 3), 35)
    breast += flecks(5, 36, (6, 80, 42, 112), [pale, tan], (1, 1.8), (1.4, 2.6), 35)
    low = flecks(8, 90, (4, 110, 40, 148), [dark, dark, rust, tan], (1.6, 3), (1.8, 3.6), 25)
    low += flecks(9, 22, (6, 112, 36, 146), [pale, tan], (.9, 1.6), (1.4, 2.6), 25)
    wing = path("M28 106 C38 98 48 92 52 96 C60 110 66 128 70 148 L48 148 C44 132 36 118 28 106 Z", "#3a1c0b")
    for i, (x0, y0, x1, y1) in enumerate(((30, 107, 44, 142), (36, 104, 50, 146), (41, 101, 56, 146), (46, 99, 61, 146), (50, 98, 66, 146))):
        wing += path(f"M{x0} {y0} C{x0 + 8} {y0 + 9} {x1 - 5} {y1 - 18} {x1} {y1}", "none", stroke=(tan, "#b5682a", pale, "#b5682a", pale)[i], sw=(1.6, 1.4, 1.3, 1.5, 1.6)[i], cap="round")
    wing += flecks(11, 34, (38, 104, 64, 146), [dark, tan, rust], (1, 1.8), (2, 3.6), 14)
    wing += ellipse(50, 134, 2.2, 4, pale, rotate=-12) + ellipse(43, 121, 1.3, 2.6, pale, rotate=-20)
    face = (
        # ear tufts
        path("M4 38 C10 41 15 45 20 51 L14 55 C10 50 7 45 4 43 Z", dark) + path("M6 42 C10 45 13 48 15.6 52", "none", stroke=tan, sw=1.1, cap="round")
        + path("M43 40 C45.4 43 46.4 48 45.4 55 L40 56 C40 50 41 45 43 40 Z", dark) + path("M43 44 C43.6 48 43 52 42 55", "none", stroke=tan, sw=1, cap="round")
        # crown and the facial disc with its dark rim
        + path("M16 52 C24 49 34 51 41 55 L40 64 C34 62 24 60 16 55 Z", "#b2611f")
        + flecks(21, 26, (18, 51, 41, 60), [dark, tan, dark], (.8, 1.4), (1, 1.8), 60)
        + path("M6 58 C8 50 16 50 21 54 C28 57 34 61 37 66 C37 74 33 80 25 81 C15 83 6 76 6 58 Z", "#c26a24")
        + path("M4 56 C6 50 12 49 17 51 C11 53 9 58 9.4 65 C10 73 15 79 23 80.6 C15 84 7 80 4 74 Z", dark)
        + path("M12 62 C12 70 16 75 23 77 M14.6 71 C17 74.6 20 76.6 25 77.6 M27 77 C31 76 33.4 73 34.4 70", "none", stroke="#e8a04c", sw=1.2, cap="round")
        # pale brow running down to the beak
        + path("M15 53 C22 53.6 30 58 36 66 C31 63.4 25 60 16 58 Z", dark) + path("M17 51.4 C25 52 33 57 37.6 65", "none", stroke=pale, sw=1.8, cap="round")
        # eye
        + ellipse(22, 62.6, 6.2, 5.6, dark) + circle(22, 62.8, 4.6, "#f1cf2f") + circle(22.8, 62.2, 2.6, "#0c0805")
        + circle(23.8, 61, .7, WHITE) + path("M15.6 59.4 C20 56.6 25.6 57.6 29 62.4 C25 59.8 20 59.4 15.6 61.6 Z", dark)
        # far cheek, then the hooked beak
        + path("M39 56 C43.6 57 45.6 61 45.6 68 C45.4 74 43 79 39 80.6 Z", "#a9561d") + ellipse(42, 62.6, 2.2, 2.6, dark)
        + path("M41 67 C43 70 42.6 75 40.6 78", "none", stroke=tan, sw=1.3, cap="round")
        + path("M31 66 C34.6 63.6 38.4 64.6 39.4 68 C40 73 39 78.6 36.4 82.4 C35.6 77 34 71 31 66 Z", dark)
        + path("M34.6 67 C36.6 67 37.6 69 37.4 72.6", "none", stroke="#7d6a58", sw=.9, cap="round")
        + path("M24 82 C30 85 40 85 46 80", "none", stroke=pale, sw=1.8, cap="round", opacity=.8)
    )
    owl = path(body, fur) + clipped(oc, breast, low, wing, face)
    birds = gull(41, 20, .62) + gull(60, 30, .32) + gull(70, 13, .5, rot=-70) + g(gull(0, 0, .5), 232, 37, -1, 1, rotate=8) \
        + g(gull(0, 0, .3), 247, 35, -1, 1, rotate=4) + gull(249, 20, .24, rot=20)
    logo = circle(275, 130.5, 9, WHITE) + path("M268 134 C268 127 273 124 278 126 L282 129 L277 130 C275 132 276 136 278 139.2 "
                                               "C272 140.6 268 138 268 134 Z", navy)
    panel(k, sky, bands, trees, halo, owl, birds, logo)
    head(k, WHITE, 138, 31.5)
    k.add(heart(217, 21, 17, "none", 18, stroke=WHITE, sw=1.7))
    num(k, 68, 284)
    k.tag("PROTECT WILDLIFE", 137, 11, WHITE, SANS, "700", .7, x=149)


@al("PTSD Awareness")
def ptsd(k):
    green = "#2c641f"
    grey = k.lin([(0, "#909398"), (.35, "#a2a5a9"), (.6, "#94979b"), (1, "#8d9095")], x2=1, y2=0)
    cream = "#e8e8e6"
    swallow = (path("M23 50 C29 52.5 32 56 34 60.5 L36.4 58 C35.6 53 36.4 49 38.6 45.6 C41 49 41.4 53 40.6 57 L42.4 56 "
                    "C42.6 51 43.6 47 45.4 43.2 C47 48 47 53 46 58 C50 56 53.6 52 57 48.4 C54.6 53 51.6 57 48 60.6 "
                    "C48.6 66 46 71.6 41 73.4 C37.4 74.4 34 73.6 31.4 73.6 L33.6 70.6 C32.6 68.6 34 66 37 65 "
                    "C31 64 27 60 25.6 56 Z", cream, stroke=INK, sw=1.7, join="round")
               + path("M34 60.5 C35 62.6 36.6 64 38.6 65 M40.6 57 C39.6 60.6 40.6 63.6 42.4 65.6 M46 58 C45 60 44.6 62 45 63.6", "none", stroke=INK, sw=1.2, cap="round")
               + circle(35.6, 69.6, 1, INK))
    banner = (path("M11 81 C17 83 23 82 30 80 L30 87 C23 89 16 89 11 87 Z", INK)
              + path("M5 69 C13 72 22 70.6 29 68 L31.6 78.4 C23 82 13 82 4.6 79.4 L9 75 Z", cream, stroke=INK, sw=1.6, join="round")
              + path("M36 90.5 C41 89 46 91 51 92 L56.6 89.6 L53 96 L57.6 100 C50 102.6 42 101.6 36.6 98 Z", cream, stroke=INK, sw=1.6, join="round")
              + path("M11 83.6 C22 86 29 78 40 78 C44 78 48 79 50.4 80.4 L49.6 93.6 C44 90.4 38 90 32 92.6 C26 96 18 99 11 96.6 Z",
                     cream, stroke=INK, sw=1.6, join="round")
              + text(18.6, 79, "AT", 8.4, INK, "900", BLOCK, ls=.6, rotate=-4)
              + g(text(0, 0, "EASE", 12.6, INK, "900", BLOCK, ls=.8, fit=33), 30.6, 92.4, rotate=-14)
              + text(47.6, 99, ".ORG", 4.8, INK, "900", SANS, rotate=2))
    anchor = (circle(30, 128, 1.5, "none", stroke=green, sw=1.1) + line(30, 129.6, 30, 140, green, 1.5) + line(26, 131.6, 34, 131.6, green, 1.6)
              + path("M24.6 135.6 C25.4 139.6 28 141 30 141.4 C32 141 34.6 139.6 35.4 135.6", "none", stroke=green, sw=1.7)
              + poly([(23.2, 137), (24.6, 132.6), (27.4, 136)], green) + poly([(36.8, 137), (35.4, 132.6), (32.6, 136)], green))
    panel(k, grey, swallow, banner, anchor, heart(270, 134, 14, green, 13))
    head(k, green, 150, 32)
    num(k, 65, 289, 44, 115)
    k.tag("PTSD AWARENESS", 139, 15, green, SANS, "900", .6, x=150, fit=152)


@al("Brain Cancer Research")
def brain_cancer(k):
    k.face = "#f7f7f5"
    grey, dark = "#8b8d92", "#a3a5aa"
    k.add(path("M165 8 C176 0 191 4 194 16 C198 34 182 60 166 78 L150 97 C138 110 126 119 118 124 L108 113 C124 107 140 95 150 81 "
               "L166 58 C176 44 184 30 182 22 C180 16 172 16 168 21 C164 27 166 38 170 52 C178 80 190 108 200 139 L178 147 L166 118 "
               "C160 100 154 80 152 60 C150 38 154 18 165 8 Z", dark),
          path("M166 78 L150 97 L144 90 L158 69 Z", grey))
    fold = dict(stroke=INK, sw=.85, cap="round", join="round")
    outline = ("M6 71 C5 60 13 53 22 51 C32 48.6 42 50 48 55 C55 59 59 67 59 75 C59.6 82 56 88 50 88 C46 88 42 87 38 87 C33 89 26 90 22 87 "
               "C18 85 16 82 16 78 C11 78.4 7 76 6 71 Z")
    brain = (path("M31 86 C33 90 35 93 37.4 97.6 C38.6 98.6 40 98 39.8 96.6 C39.4 93.6 38.6 91 38 88 Z", "#6e7076", stroke=INK, sw=1)
             + path("M33 86 C37 91.6 42 93.4 47 92.4 C50 91.6 51.6 89.6 51.4 87 Z", "#6e7076", stroke=INK, sw=1.1)
             + path("M35 88.4 C40 90 46 90 51 88.6 M37 90.4 C41 91.6 46 91.6 50 90.4", "none", stroke=INK, sw=.6)
             + path(outline, "#8b8e96", stroke=INK, sw=1.5, join="round")
             + path("M16 78 C20 74 24 73 30 73 C38 74 44 72 50 70 M10 62 C13 60 17 63 21 60 M8 68 C13 65 18 68 23 65 M11 74 C14 70 18 72 21 70 "
                    "M14 56 C18 55 20 57 23 55 M24 51 C22 55 26 57 24 61 C22 65 26 68 25 73 M29 50 C28 54 32 55 30 59 C28 63 32 66 30 72 "
                    "M34 50 C36 54 33 57 36 60 C39 63 35 67 38 71 M42 52 C39 56 43 58 41 62 C39 66 44 68 42 72 M47 55 C45 59 49 61 46 65 C45 67 47 69 47 71 "
                    "M54 60 C50 62 52 66 50 70 C48 74 52 77 50 81 M58 69 C54 71 56 75 53 78 M57 80 C54 80 53 84 50 85 "
                    "M19 82 C22 78 26 82 29 78 M22 86 C25 82 30 86 33 81 C35 78 39 81 42 78 M36 86 C38 82 42 85 45 82 C46 80 48 78 47 75 "
                    "M27 76 C30 74 33 78 36 75 M18 52.6 C19 54 18 55 16.6 55.6 M52 57 C50 58 50 59.6 51 61 M33 54 C35 53 37 54 38 53", "none", **fold))
    k.add(heart(27.5, 16.5, 23, "#d9321f", 17), brain)
    head(k, INK, 149, 28)
    num(k, 66, 284, 35, 106)
    k.tag("SUPPORTING BRAIN CANCER RESEARCH IN ALABAMA", 130, 13, INK, BLOCK, "400", .5, x=149, fit=236)
    k.over(text(105, 139.5, "BECAUSE GREY MATTERS", 8, INK, "400", BLOCK, ls=.2, fit=68), text(194, 139.5, "BLAZER BOLT INC.", 8, INK, "400", BLOCK, ls=.2, fit=49),
           line(149.6, 131.8, 149.6, 138.5, INK, .7), line(16, 135.4, 61, 135.4, INK, .8), line(238, 135.4, 283, 135.4, INK, .8))


@al("Children's of Alabama")
def childrens(k):
    k.face = "#eff1f3"
    red, w = "#d2331c", "#f4f4f4"
    girl = (path("M14.8 64.6 C13.2 61.6 10.4 62 11 65 C11.4 66.6 12.6 67.6 13.2 69 C13.6 67 14 66 15 65.8 Z", w)
            + path("M15 63 C15.6 60 19 58.8 21.4 61 C22.6 62.4 22.4 64.4 22.8 66 C22.4 68 21.6 68.8 20.4 69 C21.4 71 21.4 73 21 75 "
                   "L23.8 73.6 C23.4 76 21.6 78 19.2 78.6 L20 85.4 L17.6 85.6 C17.8 89 16.8 92 16.8 95.6 L19.8 97.4 C19.8 98.8 17.6 99.2 15 99 "
                   "L12.4 98.4 C13 96 13.4 94 13 91 C12.4 89 13 87 13 85.4 L10.6 84.8 C11 80 13 77 14 74 C14.6 71.6 16 70 17.6 68.4 C15.6 67.4 14.8 65 15 63 Z", w))
    boy = path("M25 56 C24.8 52.4 28 51.4 30.8 51.8 C32 53 32.4 55 32.4 57 C32 59 31.8 60 31.6 60.8 C34 60 36 58.4 37 56 C37.4 53.6 37.2 51 36.8 49.4 "
               "C36 48 36.4 46.6 37.4 46.4 L38.4 43.8 L38.8 46.6 C39.8 47.4 39.8 49 38.8 50 C39 53 38.8 56 37.6 58.6 L36.6 61.4 C36 64 36 67 37 70 "
               "L37.2 73.8 L36.4 74 C37.4 80 37 86 36.8 91.6 C38 93.6 40 94 39.6 95.4 C37 96 34.6 95 32.8 94.4 L32.6 91 C32.8 87 32.6 84 32 81 "
               "C31 85 29 88 27.8 91.4 L27.2 93.4 L28.4 96.2 C26 97 24 95.6 22.8 94 L24.4 90.6 C25.6 86 27 82 27.4 78 L27.6 72.8 C25.6 72.2 24.8 70.6 24.8 68.8 "
               "C24.4 66 25 63.6 27 62 L28.4 60.6 C26.4 59.6 25 58 25 56 Z", w)
    k.add(path("M5.8 35 C30 24 59.6 44 59.6 72 C59.6 100 32 120 5.8 109.6 Z", red), girl, boy, heart(270, 131, 21, red, 16))
    head(k, INK, 150, 28)
    num(k, 63, 284, 42, 112)
    k.over(text(55, 127.5, "CHILDREN\u2019S", 13.6, red, "700", GEO, "start", .2, fit=86), text(147, 127.5, "OF ALABAMA", 13.6, INK, "700", GEO, "start", .2, fit=96))


def square_compass(cx, cy, s=1, gold="#a8812c", edge="#15193c", letter="G", ink=WHITE):
    """Square and compasses, about 54 wide and 52 tall, centred on (cx, cy)."""
    ticks = ""
    for i in range(9):
        t = i * 2.05
        ticks += line(-20.6 + t, 9.4 + t * .8, -20.6 + t + .9, 8.2 + t * .8, edge, .5)
        ticks += line(20.6 - t, 9.4 + t * .8, 20.6 - t - .9, 8.2 + t * .8, edge, .5)
    legs = ""
    for m in (1, -1):
        legs += g(path("M2.6 -15 L6.4 -16 L23 27 L16.8 17 Z", gold, stroke=edge, sw=1.3, join="round")
                  + path("M6 -9 L19.6 20", "none", stroke=edge, sw=.6), 0, 0, m, 1)
    return g(path("M0 -13 L-12.5 6 L0 16 L12.5 6 Z", edge)
             + path("M-27 3 L-21 -1.6 L0 15 L21 -1.6 L27 3 L0 25.4 Z", gold, stroke=edge, sw=1.3, join="round")
             + ticks + legs + circle(0, -20, 5.6, gold, stroke=edge, sw=1.3) + circle(0, -20, 3.6, "none", stroke=edge, sw=.7)
             + line(-2, -21.8, 2, -18.2, edge, 1) + text(0, 9.2, letter, 15, ink, "700", OLDSERIF), cx, cy, s)


@al("Prince Hall Grand Lodge")
def prince_hall(k):
    sky = k.lin([(0, "#07105a"), (.1, "#0a2a8c"), (.3, "#1c69cc"), (.62, "#49aee4"), (.85, "#86e2ee"), (1, "#a5f0f2")])
    floor = rect(0, 123, 300, 30, "#f4f4f2")
    ys = [123, 127, 132, 138, 146]
    for r in range(4):
        y0, y1 = ys[r], ys[r + 1]
        for c in range(-14, 15):
            if (c + r) % 2:
                continue
            f0, f1 = (y0 - 84) / 39, (y1 - 84) / 39
            floor += poly([(150 + c * 24 * f0, y0), (150 + (c + 1) * 24 * f0, y0), (150 + (c + 1) * 24 * f1, y1), (150 + c * 24 * f1, y1)], "#1c1c1c")
    rays = ""
    for x0, x1, y1, w in ((26, 17, 28, 3), (29, 20, 38, 3.4), (32.5, 28, 47, 4), (37, 44, 46, 4), (40.5, 54, 38, 3.6), (43, 56, 28, 3)):
        rays += poly([(x0 - .8, 21), (x0 + .8, 21), (x1 + w / 2, y1), (x1 - w / 2, y1 + .6)], "#6fae4a", opacity=.72)
    eye = (path("M21 16.6 C26 9 42 8 46.6 13 C44 20 38 22.6 32 22.4 C26 22 23 20 21 16.6 Z", "#1a1c26")
           + path("M23.6 17 C28 12.6 39 12.4 44 15.2 C40 20.6 29 21.4 23.6 17 Z", "#dfe3c4")
           + circle(34.4, 16.2, 3.1, "#3f5a3a") + circle(34.4, 16.2, 1.5, "#0b0b10") + circle(35.3, 15.3, .55, WHITE)
           + path("M22 13.4 C27 8.4 40 7 47 11.4 M23 15.6 C29 11 40 10.6 45.6 14", "none", stroke="#c9cf9f", sw=.8, cap="round"))
    cols = ""
    gold = "#8f9a55"
    for x in (84, 216):
        cols += (rect(x - 5, 48, 10, 76, gold, opacity=.75) + "".join(line(x - 3.6 + i * 1.8, 50, x - 3.6 + i * 1.8, 119, "#5c6a3a", .5, .8) for i in range(5))
                 + rect(x - 6.6, 119, 13.2, 5, gold) + rect(x - 8, 29.4, 16, 2.4, gold)
                 + path(f"M{x - 7.4} 32 C{x - 9} 36 {x - 6} 39 {x - 5.4} 48 H{x + 5.4} C{x + 6} 39 {x + 9} 36 {x + 7.4} 32 Z", gold)
                 + path(f"M{x - 6} 35 C{x - 3} 39 {x - 3} 43 {x - 4} 47 M{x + 6} 35 C{x + 3} 39 {x + 3} 43 {x + 4} 47 M{x} 34 V47", "none", stroke="#4c5a34", sw=.7)
                 + circle(x, 23, 6.4, "#3f8a4a") + path(f"M{x - 5} 20 C{x - 2} 23 {x - 1} 19 {x + 2} 21 C{x + 4} 24 {x + 1} 27 {x - 2} 26", "#6fb0d8", opacity=.8))
    panel(k, sky, floor, cols, rays, eye, square_compass(33.4, 78.5, 1), text(33.2, 123, "PHA", 21, "#171a30", "400", OLDSERIF, fit=45),
          heart(263.5, 129, 18.5, "#ee1c1c", 16))
    head(k, "#0c0f26", 149, 29.5, stroke="#b9c7e6", sw=.5)
    num(k, 66, 284, 46, 116)


def bottle(x, y, rot, glass, rim, s=1, label=None):
    """A bottle upended on a twig: neck at (x, y), base pointing up and out."""
    b = path("M-1.5 0 C-1.6 -5 -1.8 -7 -3.6 -10 C-4.8 -12 -5 -14 -5 -26 C-2 -28 2 -28 5 -26 C5 -14 4.8 -12 3.6 -10 C1.8 -7 1.6 -5 1.5 0 Z",
             glass, stroke=INK if label else None, sw=1.1 if label else None)
    b += path("M-5 -26 C-2 -28 2 -28 5 -26 C2.6 -24.4 -2.6 -24.4 -5 -26 Z", rim)
    if label:
        b += path("M-2 -22 C1 -21 3 -14 1.4 -9 C-1 -12 -2.6 -17 -2 -22 Z", label)
    return g(b, x, y, s, rotate=rot)


def bottle_bird(x, y, m=1, s=1):
    """A folk-art blackbird with a red wing patch, facing left (m=1)."""
    return g(path("M-11 -4 C-11.6 -8 -10 -10.6 -7.6 -11 L-5.6 -13.4 L-5.8 -10.4 C-4 -9 -3.6 -6 -3 -3.6 C0 -2.6 3 -2.4 5 -1.4 L13 -1 L13 .2 L5 .8 "
                  "C2 3.6 -2 4.6 -6 3.6 C-9.6 2 -10.6 -1 -11 -4 Z", INK)
             + path("M-7.6 -1.4 C-5 -2.6 -2 -2 1 -.4 C-2 2.6 -6 2.4 -7.6 -1.4 Z", "#a8263a") + circle(-8.8, -7.8, .8, "#e9eef0"), x, y, m * s, s)


@al("Support the Arts")
def support_arts(k):
    sky = "#b9ccd9"
    swirl = ""
    for d, c, w in (("M0 14 C40 6 60 34 104 30 C150 26 160 14 220 26 C260 34 280 24 300 30", "#8fa4b4", 5),
                    ("M0 22 C40 14 62 42 106 37 C150 33 164 22 220 34 C260 42 280 32 300 38", "#c9b9b4", 4),
                    ("M0 4 C30 2 60 20 100 16 C150 12 180 4 230 12 C270 18 290 14 300 16", "#d8d2cc", 6),
                    ("M150 44 C190 36 220 54 260 46 C280 42 290 44 300 42", "#a9b7c2", 4)):
        swirl += path(d, "none", stroke=c, sw=w, opacity=.75)
    hills = (path("M116 92 C150 62 190 56 226 66 C256 74 276 62 300 56 L300 150 L110 150 Z", "#d3cfae")
             + path("M118 88 C152 60 190 54 226 64 C256 72 278 60 300 53", "none", stroke="#a39bb4", sw=5)
             + path("M116 95 C150 68 190 62 226 72 C256 80 278 68 300 62", "none", stroke="#c98a72", sw=4)
             + path("M114 101 C150 75 190 69 226 79 C256 87 278 76 300 70", "none", stroke="#e2cf9a", sw=4)
             + path("M62 144 C84 116 116 96 158 90 C200 84 250 96 300 84 L300 150 L60 150 Z", "#bccb8c")
             + path("M64 142 C84 116 116 98 158 92 M84 144 C100 124 126 108 160 104 C200 98 250 108 300 98", "none", stroke="#9d9ab8", sw=3)
             + path("M120 122 C130 118 136 120 142 116 M170 110 C180 106 190 108 196 104 M240 112 C250 108 258 110 266 106 M200 122 C210 118 220 120 226 116",
                    "none", stroke="#7f9a5c", sw=1.5, cap="round"))
    r = random.Random(4)
    dots = "".join(ellipse(round(x, 1), round(y, 1), 1.3, 1.7, c, rotate=30) for x, y, c in
                   [(5, 44, INK), (18, 51, INK), (36, 48, INK), (52, 60, "#20405e"), (5, 64, "#33587a"), (22, 78, INK), (33, 84, "#33587a"), (53, 84, INK),
                    (37, 93, INK), (23, 94, "#33587a"), (6, 101, INK), (55, 101, "#33587a"), (55, 114, "#33587a"), (18, 110, INK), (52, 71, "#33587a"), (23, 65, INK)])
    dots += "".join(ellipse(round(r.uniform(66, 290), 1), round(r.uniform(38, 60), 1), 1.6, 1.4, "#93a6b4") for _ in range(16))
    twig = dict(stroke=INK, cap="round")
    tree = (path("M25 146 C27 126 26 104 26 88 C26 78 26 70 25 62 L28 62 C29 70 30 74 30 80 C31 96 34 126 36 146 Z", INK)
            + path("M27 80 C22 74 19 69 16 64 M29 76 C33 72 36 70 38 68 M28 70 C31 66 34 63 36 60 M27 94 C24 90 22 88 21 86 M31 98 C34 94 36 92 38 90 M31 113 C35 108 38 105 41 101",
                   "none", sw=2.4, **twig)
            + path("M27 108 C23 106 20 104 17 101", "none", sw=3, **twig))
    bottles = (bottle(17.4, 66, -38, "#2d4a86", "#63b6d4", .8) + bottle(35.6, 62.6, 36, "#d9ab45", "#e9cf86", .92, "#c4482e")
               + bottle(22.6, 88, -40, "#d9ab45", "#e9cf86", .92, "#c4482e") + bottle(36.4, 75.6, 47, "#2b2f7a", "#63b6d4", .8)
               + bottle(36.6, 88.6, 48, "#b0202c", "#d8584a", .76) + bottle(19, 101.6, -38, "#2b4a86", "#63b6d4", .84) + bottle(40.4, 101.6, 42, "#2b4a86", "#63b6d4", .72))
    birds = bottle_bird(27, 58, 1, .68) + bottle_bird(14.6, 118, 1, .92) + bottle_bird(44, 114.6, -1, .9)
    ground = path("M4 146 L4 139 C10 134 16 131 22 130 C32 127 40 132 46 135 L52 136 L56 140 L62 139 L68 133 L74 137 L80 134 L84 140 L300 146 L300 150 L4 150 Z", INK)
    for x, y, a in ((8, 130, -30), (12, 126, -18), (18, 124, -8), (43, 124, 16), (48, 127, 28), (52, 131, 40), (22, 122, 4), (39, 121, 8)):
        ground += g(path("M0 12 C-3 6 -2 0 0 -6 C2 0 3 6 0 12 Z", INK), x, y + 4, .9, rotate=a)
    for x, y, rr in ((15, 138.6, 3), (25, 134.4, 3.3), (31.6, 140, 3.6)):
        ground += circle(x, y, rr, "#b3202e") + circle(x + .3, y - .4, rr * .42, "#f0b45a")
    ground += "".join(circle(x, y, .7, "#eceadd") for x, y in ((8, 140), (20, 140), (22, 142), (36, 132), (38, 133.6), (40.6, 137), (40, 142), (45, 142), (30, 121.6), (31.8, 122.4), (30, 124)))
    for x in (92, 104, 118, 132, 176, 190, 206, 222, 232, 240):
        ground += path(f"M{x} 146 L{x - 3} 136 L{x} 141 L{x + 1} 133 L{x + 3} 141 L{x + 6} 136 L{x + 5} 146 Z", "#33432a")
    ground += rect(286, 129, 12, 20, INK) + rect(287, 131, 8.4, 13, "#d08a2e", rx=1.5)
    hrt = heart(260.6, 129, 41, "#f0d338", 32) + heart(260.6, 128.6, 34, "#b03a5c", 25.6)
    hrt += "".join(circle(x, y, .8, "#d58a6a") for x, y in ((249, 122), (256, 125), (264, 126), (271, 122), (260, 131), (254, 130), (267, 130), (261, 136)))
    panel(k, sky, swirl, hills, dots, tree, bottles, birds, ground, hrt)
    head(k, INK, 147, 30, 28.5)
    num(k, 63, 284, 43, 113)
    for body, x, y, size in (("SUPPORT", 111, 139, 24), ("the", 161, 137, 14), ("ARTS", 199, 139, 25)):
        k.over(text(x, y, body, size, INK, "700", HAND, stroke="#f3dc3c", sw=4, fit={"SUPPORT": 64, "the": 20, "ARTS": 51}[body]))


def paw(x, y, s, fill, rot=0):
    """A paw print about 52 across: the lobed pad and four toes."""
    return g(path("M0 -4 C8 -4 11 4 17 9 C23 14 22 24 13 25 C7 25.6 5 22 0 22 C-5 22 -7 25.6 -13 25 C-22 24 -23 14 -17 9 C-11 4 -8 -4 0 -4 Z", fill)
             + ellipse(-9, -16, 6.6, 9.4, fill, rotate=-8) + ellipse(9, -16, 6.6, 9.4, fill, rotate=8)
             + ellipse(-23, -3, 6, 8.8, fill, rotate=-26) + ellipse(23, -3, 6, 8.8, fill, rotate=26), x, y, s, rotate=rot)


@al("Spay-Neuter")
def spay_neuter(k):
    red, light = "#d2321c", "#c3e2ec"
    paws = (paw(37, 14, .95, light, -118) + paw(33, 108, .95, light, -12) + paw(124, 78, .9, light, 32) + paw(178, 84, 1, light, -30)
            + paw(156, 22, .85, light, 172) + paw(268, 30, 1.05, light, -34) + paw(262, 112, 1.05, light, 118) + paw(218, 116, .6, light, 20)
            + paw(84, 128, .7, light, 60) + paw(205, 40, .6, light, 40))
    cat = (path("M27 49.6 C25 46.4 19 45 17.6 50 C16.4 56 22 60 28 62.6 C35 65 41 68 44.6 77 L47 84", "none", stroke=red, sw=2.6, cap="round")
           + path("M47 79 C45.6 76 46 74 46.6 72.4 C48.6 72 50 72 50.8 71.6 C51 70.6 51.4 69.6 52.4 69 C53 70.4 53.6 71.6 54.4 72.6 C55 75 54.8 77 55.6 79.4 "
                  "C58.4 81 59 85 58.6 88 C58 91 56.6 93 56.2 96 L55.6 101.4 C56.8 102.4 56.6 104.4 55 104.6 L53.8 104.6 C52.8 103.6 53 102 53.2 101 "
                  "L52.6 94.6 C52.2 93.2 51.2 93.4 51 94.8 L50.8 101.4 C51.6 103 51 104.6 49.4 104.8 C47.4 104.6 47.2 103 48 101.6 L47.4 95 C46.4 92.6 44.8 91 44.6 88 "
                  "C44.4 85 44 80 42.6 77 L45 75 Z", red))
    dog = (path("M27 53 C30 48.4 38 48.6 38.8 54.4 C39.2 59.6 35 62 31 69", "none", stroke=INK, sw=3.4, cap="round")
           + path("M14 70.4 C13.6 67 16.6 65 19 65.6 C21 64.4 24.4 64.4 26.4 65.6 L28.4 65.4 L30 67 C34 68.6 37.4 72 37.4 77 C37.6 82 36 85 36 89 L35.4 101 "
                  "C37 102.6 36.4 104.8 34.4 104.8 C32 104.8 31.4 103 31.8 101 L31.2 88.6 C29 89.4 26.6 89.4 24.6 88.8 L24 101 C24 103.4 22.6 104.6 20.8 104.6 "
                  "C18.6 104.4 18.6 102.4 20 101.2 L19.6 90 C18.6 85 18.6 81 18.8 77.6 C18 76 17.8 74.6 17.2 73.4 C17.2 75 16.4 75.6 15.6 75 C14.6 73.6 14.2 72 14 70.4 Z", INK))
    mark = (heart(153, 126, 11, red, 10.4) + ellipse(145.6, 123, 1.7, 2.2, red, rotate=-60) + ellipse(149, 119.4, 2, 2.6, red, rotate=-15)
            + ellipse(153.6, 118.4, 2, 2.7, red) + ellipse(158, 120, 1.7, 2.4, red, rotate=20))
    panel(k, "#6fa9d2", paws, cat, dog, mark, "".join(circle(x, y, 3.4, WHITE, stroke="#b9c2c8", sw=.5) for x, y in ((62.5, 15), (235.5, 15), (62.5, 133), (235.5, 133))))
    head(k, red, 149, 28.6)
    num(k, 67, 283, 43, 111)
    k.over(text(108, 129, "Love Them", 13, "#1d4f8c", "400", HAND, fit=66, ls=.3), text(192, 129, "Fix Them", 13, "#1d4f8c", "400", HAND, fit=58, ls=.3),
           text(148, 136.8, "Alabama Veterinary Medical Foundation", 7, "#1f6a24", "700", SANS, fit=129))


# ------------------------------------------------------------------ 29-66

def decal(k, x=246, y=12):
    """The black PLACE DECAL HERE box of the older printings."""
    k.over(rect(x, y, 40, 18, INK), text(x + 20, y + 10.6, "PLACE DECAL HERE", 2.8, WHITE, "700", SANS))


def ribbon(cx, top, h, fill, edge=None):
    """An awareness ribbon looped at the top, tails crossing below, about .55h wide."""
    s = h / 100
    d = ("M0 22 C-14 8 -14 -6 0 -6 C14 -6 14 8 0 22 L-22 74 L-12 78 L0 46 L12 78 L22 74 Z "
         "M0 12 C-6 6 -6 2 0 2 C6 2 6 6 0 12 Z")
    return g(path(d, fill, stroke=edge, sw=1.4 / s if edge else None, join="round"), cx, top + 6 * s, s)


def bottom_line(k, body, y, size, fill, width, family=SANS, weight="800", x=150, style=None):
    k.over(text(x, y, body, size, fill, weight, family, "middle", .2, style, fit=width))


def maltese(cx, cy, r, fill, edge, centre=WHITE):
    """A firefighter's cross: four flared arms round a disc."""
    arm = f"M{-r * .3:.1f} {-r * .3:.1f} L{-r * .62:.1f} {-r:.1f} C{-r * .3:.1f} {-r * .86:.1f} {r * .3:.1f} {-r * .86:.1f} {r * .62:.1f} {-r:.1f} L{r * .3:.1f} {-r * .3:.1f} Z"
    out = "".join(g(path(arm, fill, stroke=edge, sw=1.2), cx, cy, rotate=a) for a in (0, 90, 180, 270))
    return out + circle(cx, cy, r * .42, centre, stroke=edge, sw=1)


def fish(c, belly, x, y, s, flip=False, spots=None):
    """A game fish side-on facing left, about 90x36 at s=1."""
    out = path("M0 18 C10 4 36 0 60 6 C70 8 76 12 80 14 L92 4 L90 18 L92 32 L80 22 C70 30 40 36 18 32 C8 30 2 24 0 18 Z", c, stroke="#1a1a1a", sw=.8)
    out += path("M8 24 C24 32 52 32 76 22 C60 26 30 28 8 24 Z", belly) + circle(12, 15, 2.4, "#f4e8a0") + circle(12, 15, 1.2, INK)
    out += path("M2 20 L14 21", "none", stroke="#1a1a1a", sw=.8) + path("M34 6 C40 -2 54 -2 60 6 Z", c, stroke="#1a1a1a", sw=.6)
    if spots:
        out += "".join(circle(30 + (i * 13) % 46, 12 + (i * 7) % 12, 1.4, spots) for i in range(10))
    return g(out, x, y, -s if flip else s, sy=s)


@al("Sons of Confederate Veterans")
def sons_confederate(k):
    red = "#b8261e"
    panel(k, "#f4f2ee", rect(0, 0, 300, 38, red), rect(0, 116, 300, 34, red))
    head(k, WHITE, 150, 30)
    # a plain blue saltire on red, set on its point in a white ring, in place of the group's badge
    k.add(g(rect(-16, -16, 32, 32, red, stroke="#ffffff", sw=2) + path("M-16 -16L16 16M16 -16L-16 16", "none", stroke="#1f3a8a", sw=6)
            + path("M-16 -16L16 16M16 -16L-16 16", "none", stroke="#ffffff", sw=1), 32, 74, rotate=45), circle(32, 74, 27, "none", stroke="#1f3a8a", sw=2))
    num(k, 66, 288, 44, 112)
    k.over(dixie(28, 132, 28, WHITE, red), rect(262, 121, 26, 20, WHITE), path("M262 121L288 141M288 121L262 141", "none", stroke=red, sw=4))
    bottom_line(k, "SONS OF CONFEDERATE", 128, 11, WHITE, 150, OLDSERIF, "700")
    bottom_line(k, "VETERANS", 141, 11, WHITE, 70, OLDSERIF, "700")


@al("Sickle Cell Awareness")
def sickle_cell(k):
    red = "#c8301c"
    panel(k, red, rect(30, 36, 240, 86, k.rad([(0, "#ffffff"), (.6, "#f8d0c0"), (1, red)])))
    head(k, INK, 150, 30)
    for i, x in enumerate(range(10, 66, 9)):
        k.add(circle(x + 4, 70 - (i % 2) * 3, 3, INK), path(f"M{x} {74 - (i % 2) * 3}h8l2 12h-3l-1 8h-4l-1 -8h-3z", INK))
    k.add(path("M10 82C30 70 50 70 70 82", "none", stroke=INK, sw=1.4))
    num(k, 74, 288, 44, 112)
    k.over(text(48, 136, "SICKLE", 16, INK, "400", SANS, "start", fit=56), text(104, 136, "CELL", 16, "#f2d23a", "400", SANS, "start", fit=42),
           text(146, 136, "AWARENESS", 16, INK, "400", SANS, "start", fit=94), dixie(272, 132, 28, WHITE, red))


@al("Shriners")
def shriners(k):
    panel(k, k.lin([(0, "#f4f6c8"), (1, "#e8ec9a")]))
    # a Shriner in a fez carrying a child on his arm, as on the plate, drawn plain
    k.add(path("M22 58C22 52 30 50 34 52L36 56H20Z", "#c8202a"), circle(28, 62, 6, "#e8c0a0"),
          path("M16 70C18 66 38 66 40 70L42 104H14Z", "#f0f0f0", stroke="#8a8a8a", sw=.8), path("M18 104L16 140H24L28 112L32 140H40L38 104Z", "#3a3a3a"),
          circle(14, 72, 5, "#e8c0a0"), path("M8 78C8 74 20 74 20 78L20 96H8Z", "#4a7ac8"), path("M38 86L42 132", "none", stroke="#6a4a2a", sw=2.4))
    head(k, "#1f3a8a", 140, 32)
    k.add(heart(214, 22, 12, "#1f3a8a"))
    decal(k)
    num(k, 66, 288, 44, 112)
    bottom_line(k, "Shriners Help Children", 136, 15, "#c8202a", 150, SANS, "700", x=160)


@al("Saltwater Fishing")
def saltwater(k):
    sea = k.lin([(0, "#cfe4f4"), (.5, "#8ab8e0"), (1, "#2a5aa0")])
    panel(k, sea, path("M0 92C60 84 120 96 180 88C230 82 270 92 300 86V150H0Z", "#2a5a9a", .7), path("M0 112C80 104 160 118 300 108V150H0Z", "#1f3a7a", .8))
    k.add(g(fish("#c8503a", "#f0c8a0", 0, 0, 1.0, spots="#6a1a10"), 10, 120, .78, rotate=-62),
          g(fish("#3a5a7a", "#d8e0e8", 0, 0, 1.0), 4, 104, .5, rotate=-10),
          fish("#3aa080", "#e8d040", 296, 104, .56, flip=True))
    head(k, INK, 154, 32)
    k.add(heart(92, 20, 14, "#1f3a8a"))
    num(k, 64, 290, 44, 112)
    bottom_line(k, "FISH ALABAMA", 141, 14, INK, 110, OLDSERIF, "400", x=120)
    k.over(circle(192, 128, 6, "#ffffff", stroke="#c8202a", sw=1.6), text(192, 131, "G", 7, "#c8202a", "800", SANS))


@al("Ronald McDonald House Charities of Alabama")
def rmhc(k):
    panel(k, k.lin([(0, "#3a8ad8"), (.5, "#bcdcf0"), (1, "#ffffff")]), path("M0 118C80 110 200 114 300 108V150H0Z", "#3aa040"))
    # a plain house holding a heart, in place of the charity's mark
    k.add(path("M12 70L34 50L56 70V104H12Z", "#ffffff", stroke="#c8202a", sw=2.4), heart(34, 84, 22, "#c8202a"),
          text(34, 116, "RMHC", 9, INK, "800", SANS, ls=1), text(34, 124, "Alabama", 5, INK, "400", SANS))
    for x, y in ((64, 52), (240, 40), (76, 124), (100, 122)):
        k.add(heart(x, y, 9, "none", stroke="#c8202a", sw=1.2))
    head(k, "#c8202a", 140, 32)
    decal(k)
    num(k, 64, 288, 44, 112)
    bottom_line(k, "Keeping Families Close.", 137, 14, "#c8202a", 150, SANS, "800", x=172)


@al("Retired Firefighter")
def retired_firefighter(k):
    k.face = "#f6f6f4"
    k.add(maltese(32, 76, 24, "#c8202a", "#7a1a10"), text(32, 70, "SERVICE", 4.6, WHITE, "800", SANS), text(32, 88, "VALOR", 4.6, WHITE, "800", SANS),
          path("M28 74h8l-4 10z", "#c8202a"))
    head(k, "#6a1a1a", 140, 32, stroke="#6a1a1a", sw=.6)
    k.add(dixie(214, 24, 26, "#c8202a"))
    num(k, 66, 288, 44, 112)
    bottom_line(k, "Retired Firefighter", 139, 23, "#6a1a1a", 170, OLDSERIF, "700")


@al("Rescue Squad")
def rescue_squad(k):
    k.face = "#ffffff"
    head(k, "#c8202a", 150, 32)
    num(k, 58, 248, 44, 110)
    k.add(state(16, 104, 24, "none", stroke="#2a8a3a", sw=1.2), rect(20, 116, 6, 4, "#c8202a"), rect(21.5, 114.5, 3, 7, "#c8202a"))
    bottom_line(k, "RESCUE SQUAD", 138, 21, "#c8202a", 150, OLDSERIF, "400")
    k.over(dixie(266, 130, 26, "#c8202a"))


@al("Realtor")
def realtor(k):
    navy = "#1f2a6a"
    panel(k, "#ffffff", rect(0, 0, 300, 40, navy), path("M0 112C80 104 200 110 300 100V150H0Z", "#3aa040"))
    head(k, WHITE, 150, 32)
    # a For Sale signpost holding a plain lettered board, in place of the association's block mark
    k.add(path("M10 128V52H64", "none", stroke=INK, sw=3), rect(26, 58, 30, 32, "#ffffff", stroke=INK, sw=2), text(41, 80, "R", 18, navy, "900", SERIF),
          text(41, 98, "REALTOR", 4.6, navy, "700", SANS))
    num(k, 66, 288, 46, 112)
    bottom_line(k, "THE VOICE OF REAL ESTATE", 133, 11, INK, 140, SANS, "700")
    k.over(heart(270, 131, 20, "#c8202a"))


@al("Professional Firefighter")
def professional_firefighter(k):
    k.face = "#d8d8d8"
    for i in range(0, 300, 12):
        for j in range(0, 150, 12):
            k.add(path(f"M{i + 2} {j + 4}l6 -2", "none", stroke="#b8b8b8", sw=1.2))
    k.add(maltese(32, 80, 22, "#c8202a", "#7a1a10", "#ffffff"), path("M26 74L38 86M38 74L26 86", "none", stroke="#c8202a", sw=2))
    head(k, "#8a1a1a", 140, 32)
    decal(k)
    num(k, 66, 288, 44, 112)
    bottom_line(k, "PROFESSIONAL FIREFIGHTER", 137, 14, "#8a1a1a", 160, OLDSERIF, "700")
    k.over(heart(266, 130, 18, "#c8202a"))


@al("Ovarian Cancer Research")
def ovarian(k):
    panel(k, k.lin([(0, "#e8f4f4"), (.4, "#8ad0d4"), (1, "#1a8a94")]), rect(0, 118, 300, 32, "#1a8a94"))
    k.add(ribbon(34, 50, 72, "#1a6a74", "#0a3a40"))
    head(k, "#1a6a74", 150, 32)
    num(k, 66, 288, 44, 112)
    bottom_line(k, "Drive out Ovarian Cancer", 137, 15, WHITE, 168, SANS, "800", x=146)
    k.over(dixie(270, 132, 24, "#1a6a74", WHITE, stroke=WHITE, sw=.8))


@al("National Wild Turkey Federation")
def nwtf(k):
    panel(k, k.lin([(0, "#e8f0f0"), (.5, "#a8c8a0"), (1, "#3a6a2a")]),
          "".join(path(f"M{x} 120L{x + 6} 40L{x + 12} 120Z", "#3a6a3a", .7) for x in range(0, 300, 18)),
          rect(0, 116, 300, 34, "#2a5a2a"))
    fan = "".join(path(f"M42 84L{42 + 28 * math.cos(math.radians(a)):.1f} {84 + 28 * math.sin(math.radians(a)):.1f}", "none", stroke=("#4a3a2a", "#6a4a2a")[n % 2], sw=5)
                  for n, a in enumerate(range(190, 350, 12)))
    turkey = (fan + "".join(circle(42 + 27 * math.cos(math.radians(a)), 84 + 27 * math.sin(math.radians(a)), 2.4, "#c8a878") for a in range(190, 350, 12)) +
              path("M22 84C22 72 36 66 48 72C56 78 56 94 48 100C36 104 22 98 22 84Z", "#2a1e14") +
              path("M24 80C20 72 16 66 16 58", "none", stroke="#c84a5a", sw=4, cap="round") + circle(16, 56, 4, "#a8c8e8") + path("M12 56L8 58L12 60Z", "#c8a070") +
              path("M30 100L28 116M42 100L44 116", "none", stroke="#c88a7a", sw=2))
    buck = path("M64 70C70 64 86 64 92 70L92 92H66Z", "#8a6a4a") + path("M64 72L58 60L54 54M58 60L52 56", "none", stroke="#e8dcc0", sw=1.4)
    k.add(buck, turkey, "".join(circle(x, 132 + (x % 5), 2.2, "#ffffff") for x in range(220, 262, 7)))
    head(k, "#8a1a2a", 140, 32, stroke="#ffffff", sw=.4)
    k.add(dixie(214, 22, 22, "#8a1a2a"))
    num(k, 70, 288, 44, 114)
    bottom_line(k, "National Wild Turkey Federation", 137, 9.6, WHITE, 120, SANS, "700", x=146)
    k.over(text(272, 138, "nwtf", 9, WHITE, "700", SANS))


@al("Mending Kids' Hearts")
def mending_hearts(k):
    panel(k, k.lin([(0, "#e8f0f8"), (1, "#c8d8e8")]))
    for cx, cy, w in ((30, 60, 34), (24, 98, 38), (270, 130, 22)):
        k.add(heart(cx, cy, w, "#d8402a"), path(f"M{cx - w * .3} {cy - w * .2}L{cx} {cy + w * .1}L{cx + w * .25} {cy - w * .25}M{cx} {cy + w * .1}L{cx - w * .1} {cy + w * .35}",
                                                "none", stroke="#ffffff", sw=1.2))
    head(k, "#2a2a6a", 150, 32)
    num(k, 66, 288, 44, 112)
    k.over(text(110, 137, "Mending", 15, "#d8402a", "800", SANS, "middle", fit=64), text(164, 137, "KiDS'", 16, "#1f8ad8", "900", SANS, "middle", fit=40),
           text(212, 137, "Hearts", 15, "#d8402a", "800", SANS, "middle", fit=52))


@al("Law Enforcement Memorial")
def law_memorial(k):
    navy = "#1f3a8a"
    panel(k, "#f0f4f8", path("M0 40L300 110V130L0 60Z", "#c8202a", .55), path("M300 40L0 110V130L300 60Z", "#c8202a", .55), rect(0, 118, 300, 32, navy))
    k.add(path("M14 72C14 64 28 60 34 66C40 60 54 64 54 72L52 90L34 104L16 90Z", navy, stroke="#ffffff", sw=1),
          star(34, 80, 8, "#c8c8c8"), path("M30 110C32 98 40 94 44 98", "none", stroke="#c8202a", sw=2))
    head(k, "#1f3a8a", 140, 32)
    decal(k)
    num(k, 66, 288, 44, 112)
    bottom_line(k, "LAW ENFORCEMENT MEMORIAL", 136, 11.6, WHITE, 150, SANS, "800")
    k.over(dixie(270, 132, 24, "#c8202a"))


@al("In Memory Of")
def in_memory(k):
    panel(k, k.lin([(0, "#c8e0e8"), (.5, "#a8c8d4"), (1, "#8ab0c0")]))
    k.add(path("M16 128C18 120 26 116 32 120L40 114L36 124C30 130 22 132 16 128Z", "#ffffff"))
    head(k, "#2a3a6a", 150, 32)
    decal(k)
    num(k, 50, 290, 44, 112)
    bottom_line(k, "In Memory Of", 138, 18, "#1a2a5a", 140, SANS, "800")
    k.over(heart(270, 130, 22, "#e050a0"), text(270, 132, "CLM", 5.6, INK, "700", SANS))


@al("Hope for Kids with Diabetes")
def diabetes(k):
    panel(k, k.lin([(0, "#f8f8ff"), (.4, "#f8e870"), (.75, "#f8a040"), (1, "#3aa040")]), rect(0, 124, 300, 26, "#3aa040"))
    k.add(path("M24 130V90M24 104L14 94M24 98L34 86", "none", stroke="#6a4a2a", sw=4, cap="round"),
          circle(24, 74, 20, "#5ab040"), circle(10, 84, 12, "#4aa030"), circle(38, 84, 12, "#6ac050"),
          "".join(heart(x, y, 5, "#e8402a") for x, y in ((18, 70), (30, 66), (12, 84), (36, 82), (24, 80))))
    head(k, INK, 140, 32)
    k.add(heart(214, 22, 13, "#c8202a"))
    num(k, 66, 288, 44, 112)
    bottom_line(k, "HOPE FOR KIDS WITH DIABETES", 133, 11, INK, 150, SANS, "800", x=166)


@al("Help End Epilepsy")
def epilepsy(k):
    panel(k, k.lin([(0, "#e8e0f0"), (.5, "#b8a0d0"), (1, "#8a6ab0")]))
    for i in range(14):
        k.add(path(f"M{i * 24} 0L{i * 24 + 40} 150", "none", stroke="#ffffff", sw=.6, opacity=.3))
    k.add(path("M28 50L14 84H26L18 118L42 74H28L36 50Z", "#8a6ab0", stroke="#ffffff", sw=1))
    head(k, "#ffffff", 140, 32, stroke="#8a6ab0", sw=.6)
    decal(k)
    num(k, 66, 288, 44, 112)
    bottom_line(k, "HELP END EPILEPSY", 136, 16, WHITE, 150, SANS, "900")


@al("Freshwater Fishing")
def freshwater(k):
    panel(k, k.lin([(0, "#8ac8e0"), (.5, "#3a8aa8"), (1, "#1a4a5a")]), path("M0 40H300V44H0Z", "#ffffff", .5),
          "".join(path(f"M{x} 150C{x + 4} 130 {x - 4} 120 {x + 2} 100", "none", stroke="#3a7a3a", sw=2) for x in range(150, 300, 14)))
    k.add(g(fish("#5a7a3a", "#e8e0b0", 0, 0, 1.0, spots="#2a3a1a"), 52, 34, 1.0, rotate=78), path("M24 40L24 50", "none", stroke="#f0f0f0", sw=.6),
          fish("#7a8a5a", "#e8e0c0", 260, 112, .34))
    head(k, INK, 150, 32, stroke="#ffffff", sw=.6)
    decal(k)
    num(k, 66, 288, 44, 112)
    bottom_line(k, "CONSERVATION AND NATURAL RESOURCES", 126, 7.6, WHITE, 150, SANS, "800", x=140)
    bottom_line(k, "OUTDOORALABAMA.COM", 138, 12, WHITE, 140, SANS, "900", x=140)


@al("Freemason")
def freemason(k):
    k.face = "#ffffff"
    k.add(rect(4, 4, 292, 142, "none", stroke=INK, sw=2, rx=10))
    k.add(square_compass(32, 82, .82, "#c8a040", INK, "G", INK))
    head(k, INK, 150, 30)
    k.add(text(150, 44, "Heart", 9, INK, "400", SERIF, "end", style="italic"), heart(156, 41, 10, "#8a5a20"),
          text(162, 44, "Dixie", 9, INK, "400", SERIF, "start", style="italic"), text(156, 43.4, "of", 4, WHITE, "700", SERIF))
    num(k, 66, 288, 50, 116)
    bottom_line(k, "FREEMASON", 141, 20, INK, 110, OLDSERIF, "700")


@al("Fraternal Order of Police")
def fop(k):
    navy = "#1f3a8a"
    panel(k, k.lin([(0, "#ffffff"), (.6, "#ffffff"), (1, "#f8d898")]), rect(0, 0, 300, 40, navy))
    k.add(state(12, 52, 64, "#c8c8d0", stroke="#8a8a9a", sw=.8), star(36, 80, 18, "#1f3a8a", .5, stroke="#c8a040", sw=1.4),
          circle(36, 80, 7, "#f2d23a"), text(36, 83, "FOP", 5.6, navy, "900", SANS))
    head(k, WHITE, 150, 32)
    num(k, 70, 288, 46, 114)
    bottom_line(k, "FRATERNAL ORDER OF POLICE", 138, 12.6, "#6a1a1a", 168, OLDSERIF, "700")
    k.over(heart(272, 132, 18, "none", stroke=INK, sw=1))


@al("Firefighter")
def firefighter(k):
    k.face = "#f2f2f2"
    k.add(rect(0, 64, 300, 12, "#e8805a"))
    head(k, "#c8202a", 140, 30)
    k.add(dixie(214, 20, 22, "#c8202a"))
    decal(k)
    num(k, 30, 290, 42, 110)
    bottom_line(k, "FIRE FIGHTER", 138, 20, "#c8202a", 150, SANS, "800")
    k.over(maltese(34, 130, 10, "#c8202a", "#7a1a10"), maltese(266, 130, 10, "#c8202a", "#7a1a10"))


@al("Fighting Cystic Fibrosis")
def cystic_fibrosis(k):
    panel(k, k.lin([(0, "#f4f4e0"), (1, "#e8ecd0")]))
    k.add(path("M0 150C10 120 30 100 40 60C46 36 44 14 40 0H70C74 20 74 44 66 70C56 104 40 130 34 150Z", "#3a3a3a"),
          path("M54 0C58 30 52 60 44 90C38 112 30 132 22 150", "none", stroke="#ffffff", sw=1.6, opacity=.9))
    k.add(path("M10 76C10 66 20 60 32 60C44 60 54 66 54 76L56 88H8Z", "#2a5ab0"), rect(18, 64, 26, 10, "#c8e0f0"),
          circle(16, 90, 6, INK), circle(48, 90, 6, INK), rect(22, 76, 18, 7, "#ffffff"), text(31, 81.6, "NO CF", 4.4, INK, "800", SANS))
    head(k, INK, 154, 32)
    num(k, 70, 288, 44, 112)
    bottom_line(k, "FIGHTING CYSTIC FIBROSIS", 128, 12, "#1f3a8a", 150, SANS, "700", x=180)
    bottom_line(k, "ONE MILE AT A TIME", 140, 8, "#1f3a8a", 90, SANS, "700", x=180)


@al("Environmental")
def environmental(k):
    panel(k, k.lin([(0, "#e8f0f8"), (.4, "#b8d4e8"), (1, "#3a6aa0")]),
          "".join(path(f"M{x} 104V{40 + (x % 7) * 4}", "none", stroke="#6a8a7a", sw=3, opacity=.6) for x in range(60, 300, 12)),
          rect(0, 100, 300, 50, "#2a5a9a", .7))
    k.add(path("M30 50C34 46 40 48 40 54C40 64 30 70 30 84C30 92 38 96 44 94", "none", stroke="#ffffff", sw=4, cap="round"),
          path("M24 60C30 70 48 70 52 84C46 98 30 100 22 92Z", "#ffffff", stroke="#b8b8c0", sw=.6), path("M40 52L58 50", "none", stroke="#e8b830", sw=1.6),
          path("M30 98L26 132M36 98L40 132", "none", stroke="#3a3a3a", sw=1.2), circle(38, 52, 1, INK))
    k.add(path("M266 132C270 124 280 124 284 132C280 128 270 128 266 132Z", "#e8702a"))
    head(k, "#1f3a8a", 150, 32)
    k.add(text(150, 43, "PROTECT OUR ENVIRONMENT", 6.4, INK, "800", SANS))
    num(k, 66, 288, 46, 112)
    bottom_line(k, "Legacy", 134, 16, INK, 60, OLDSERIF, "700")
    bottom_line(k, "Partners in Environmental Education", 141, 4.4, INK, 70, SANS, "400")


@al("Emergency Medical Services")
def ems(k):
    navy = "#1f3a8a"
    panel(k, k.lin([(0, "#ffffff"), (1, "#e0e8f0")]), rect(0, 120, 300, 30, navy),
          path("M70 82H120L126 70L132 96L138 82H300", "none", stroke="#6a8ac8", sw=1, opacity=.6))
    for a in (0, 60, 120):
        k.add(g(rect(-4, -18, 8, 36, "#1f4ab0", rx=1), 30, 76, rotate=a))
    k.add(path("M30 62V92", "none", stroke=WHITE, sw=1.4), text(30, 112, "EMS", 12, "#1f4ab0", "900", SANS))
    head(k, "#1f3a8a", 140, 32)
    k.add(dixie(214, 22, 22, "#1f3a8a"))
    decal(k)
    num(k, 66, 288, 44, 114)
    bottom_line(k, "EMERGENCY MEDICAL SERVICES", 137, 11, WHITE, 154, SANS, "700")


@al("Educator/Retired Educator")
def educator(k):
    navy = "#1f2a6a"
    k.face = "#ffffff"
    k.add(rect(5, 116, 290, 30, navy), circle(10, 74, 30, "#3a9ad8"), state(8, 52, 54, "none", stroke=navy, sw=1))
    head(k, INK, 140, 32)
    k.add(heart(214, 22, 13, "#d8202a"))
    num(k, 66, 288, 44, 112)
    bottom_line(k, "EDUCATOR", 137, 12, WHITE, 70, SANS, "800")
    k.over(text(270, 136, "AEA", 14, WHITE, "400", SERIF))


def wood_duck():
    """A wood duck drake standing, facing left, about 58x72."""
    out = path("M10 40C10 28 22 24 34 28C46 32 56 44 56 56C56 66 46 72 34 72C20 72 10 60 10 40Z", "#c89060")
    out += path("M34 40C44 40 54 48 56 58C50 64 40 66 34 62Z", "#3a3a4a") + path("M12 46C14 54 20 60 28 62L26 50Z", "#7a3a2a")
    out += path("M10 22C10 10 20 4 28 8C34 12 34 22 30 28L14 34C10 32 10 28 10 22Z", "#1f5a3a")
    out += path("M14 8C20 4 30 4 36 12L30 14Z", "#3a2a5a") + path("M2 24L10 20L12 26Z", "#d8402a")
    out += circle(18, 18, 2.4, "#d8402a") + path("M12 28C18 30 26 30 30 26", "none", stroke="#ffffff", sw=1.4)
    out += path("M16 10C22 8 28 12 32 16", "none", stroke="#ffffff", sw=1) + "".join(path(f"M{36 + i * 4} 46l4 10", "none", stroke="#ffffff", sw=.6) for i in range(4))
    return out + path("M26 72L24 82M36 72L38 82", "none", stroke="#e8a040", sw=2)


@al("Ducks Unlimited")
def ducks_unlimited(k):
    panel(k, k.lin([(0, "#f4e4d0"), (.5, "#e8c8a0"), (1, "#c8a070")], x2=1, y2=0), path("M0 120C40 110 60 116 90 114L90 150H0Z", "#6a5a4a"))
    k.add(g(wood_duck(), 8, 40, 1.1))
    head(k, "#4a3a2a", 150, 32)
    k.add(dixie(232, 22, 22, "none", "#4a3a2a", stroke="#4a3a2a", sw=1))
    num(k, 76, 288, 44, 112)
    bottom_line(k, "DUCKS UNLIMITED.", 138, 15, "#3a2a1a", 140, OLDSERIF, "400")


@al("Delta Sigma Theta Sorority, Inc.")
def delta_sigma_theta(k):
    red = "#a8202a"
    k.face = "#ffffff"
    k.add(path("M5 13C5 8 8 5 13 5H287C292 5 295 8 295 13V36C200 44 100 30 5 42Z", red), path("M5 112C100 120 200 108 295 120V137C295 142 292 145 287 145H13C8 145 5 142 5 137Z", red))
    k.add(path("M12 52H52V82C52 98 40 106 32 110C24 106 12 98 12 82Z", WHITE, stroke=red, sw=2.4), path("M18 58H46V82C46 94 38 100 32 103C26 100 18 94 18 82Z", red),
          text(32, 82, "ΔΣΘ", 9, WHITE, "700", OLDSERIF), text(32, 118, "1913", 6, red, "700", SERIF))
    head(k, "#6a1a1a", 150, 32, stroke=WHITE, sw=.6)
    num(k, 66, 288, 46, 112)
    bottom_line(k, "Delta Sigma Theta Sorority, Inc.", 136, 11, WHITE, 140, SCRIPT, "400", x=160)


@al("Curing Childhood Cancer")
def childhood_cancer(k):
    panel(k, "#f2d23a", "".join(circle((i * 37) % 300, (i * 23) % 150, 2 + i % 3, ("#e8402a", "#3a8ad8", "#3aa040", "#8a3ab0", "#ffffff")[i % 5], .7) for i in range(70)))
    k.add(ribbon(32, 46, 80, "#e8a020", "#a87010"))
    head(k, INK, 150, 32)
    k.add(heart(80, 20, 13, "#d8202a"))
    decal(k)
    num(k, 66, 288, 44, 112)
    bottom_line(k, "CuringChildhoodCancer.org", 137, 15, INK, 160, SANS, "700", x=168)


@al("Choose Life/Support Adoption")
def choose_life(k):
    k.face = "#f8f050"
    k.add(rect(5, 5, 290, 140, "#f8f050", rx=10))
    for x, r in ((22, -8), (40, 8)):
        k.add(g(ellipse(0, 0, 6, 13, "#d8302a") + "".join(circle(-5 + i * 2.6, -15 - (i == 0) * 1.4, 1.6, "#d8302a") for i in range(5)), x, 80, rotate=r))
    head(k, "#d8302a", 150, 32)
    num(k, 62, 288, 44, 112)
    bottom_line(k, "Choose Life", 137, 18, "#d8302a", 110, SANS, "700")
    k.over(heart(270, 132, 22, "#d8302a"))


@al("Save the Cahaba River")
def cahaba(k):
    panel(k, k.lin([(0, "#ffffff"), (.4, "#bcdcf0"), (1, "#3a8ac8")]),
          "".join(circle((i * 41) % 300, 60 + (i * 17) % 90, 6 + i % 8, "#3a7ab8", .3) for i in range(40)))
    # the Cahaba lily: long white petals round a green throat
    for a in range(0, 360, 60):
        k.add(g(path("M0 0C4 -10 3 -24 0 -32C-3 -24 -4 -10 0 0Z", WHITE, stroke="#c8d8e0", sw=.5), 36, 80, rotate=a))
    k.add(circle(36, 80, 5, "#a8d860"), path("M36 86C38 104 34 124 30 150", "none", stroke="#3a8a3a", sw=2.4))
    head(k, "#2a7ab8", 150, 32)
    num(k, 66, 288, 46, 112)
    k.over(text(80, 138, "SAVE", 15, WHITE, "800", SANS, "start"), text(122, 138, "the", 10, WHITE, "400", SANS, "start"),
           text(140, 138, "CAHABA", 15, WHITE, "800", SANS, "start", fit=70))


@al("Autism Acceptance")
def autism_acceptance(k):
    k.face = "#ffffff"
    pieces = ("#e8402a", "#f2b830", "#3aa040", "#1f6ad8", "#8a3ab0")
    k.add(state(10, 42, 76, "#e8402a"))
    for i in range(10):
        k.add(rect(46 + (i % 3) * 7, 46 + i * 6, 6, 6, pieces[i % 5], rx=1.4))
    k.add(rect(14, 118, 272, 24, "#f2d23a"), "".join(rect(14 + i * 13.6, 118, 12, 24, pieces[i % 5], .45) for i in range(20)))
    head(k, INK, 150, 30)
    k.add(text(150, 40, "Autism Acceptance", 7, INK, "700", SANS), heart(232, 20, 12, "#d8202a"))
    num(k, 66, 288, 44, 112)
    k.over(rect(66, 121, 168, 18, WHITE, rx=3, opacity=.85))
    bottom_line(k, "autism-alabama.org", 135, 14, "#1f3a8a", 150, SANS, "700")


@al("Amateur Radio")
def amateur_radio(k):
    k.face = "#ffffff"
    for i in range(70):
        x = 60 + i * 3.4
        h = 6 + 14 * abs(math.sin(i * .7)) * (1 - abs(i - 35) / 40)
        k.add(line(x, 78 - h, x, 78 + h, "#d8b830", 1.2, .6))
    k.add(poly([(32, 46), (52, 80), (32, 114), (12, 80)], "#f2d23a", stroke=INK, sw=2.4),
          path("M32 56V104M26 66L38 66M28 74C32 78 36 78 36 82C36 86 28 86 28 90C28 94 36 94 36 98", "none", stroke=INK, sw=1.6))
    head(k, INK, 150, 32)
    decal(k)
    num(k, 66, 288, 44, 108)
    bottom_line(k, "AMATEUR RADIO", 122, 12, INK, 110, SANS, "800")
    bottom_line(k, "EMERGENCY COMMUNICATIONS", 133, 10.6, INK, 150, SANS, "800")
    k.over(dixie(272, 132, 22, "#c8202a"))


@al("Alpha Kappa Alpha Sorority")
def aka(k):
    pink, green = "#e8508a", "#2a8a4a"
    panel(k, "#ffffff", rect(0, 0, 300, 52, pink), rect(0, 100, 300, 50, k.lin([(0, "#ffffff"), (.4, green), (1, pink)])))
    head(k, "#ffffff", 150, 32, stroke=pink, sw=.4)
    k.add(text(150, 46, "ALPHA KAPPA ALPHA SORORITY, INC.", 7, "#ffffff", "400", SERIF, ls=2))
    # an ivy sprig: plain leaves on a stem, in place of the sorority's crest
    for i in range(6):
        a = math.radians(-90 + i * 60)
        k.add(g(path("M0 0C6 -4 10 -10 8 -16C2 -14 -2 -8 0 0Z", green, stroke="#1a5a2a", sw=.6), 32 + 12 * math.cos(a), 78 + 12 * math.sin(a), rotate=i * 60))
    k.add(circle(32, 78, 4, "#ffffff", stroke=green, sw=1))
    num(k, 66, 288, 56, 116)
    k.over(heart(32, 132, 22, green), text(162, 141, "ΑΚΑ", 18, pink, "700", OLDSERIF, ls=4))


@al("Albertville City Schools Foundation")
def albertville(k):
    red = "#c8202a"
    k.face = "#ffffff"
    k.add(rect(5, 5, 290, 40, red, rx=8), rect(5, 30, 290, 15, red))
    head(k, INK, 150, 33)
    k.add(heart(70, 16, 11, INK))
    decal(k)
    # the Aggies' block A and a plain name bar, in place of the school's mark
    k.add(g(path("M14 116L28 72H44L58 116H46L42 104H30L26 116Z M33 94H39L36 82Z", INK) + rect(12, 62, 48, 13, red, rx=2) +
            text(36, 72, "AGGIES", 9, WHITE, "900", SANS, fit=42), 2, 14, .82))
    num(k, 70, 288, 50, 116)
    k.over(line(12, 128, 288, 128, INK, 1.4), line(12, 140, 288, 140, INK, 1.4))
    bottom_line(k, "ALBERTVILLE CITY SCHOOLS", 136.4, 9, INK, 170, OLDSERIF, "700", x=146)
    bottom_line(k, "Foundation", 144, 6, INK, 34, SCRIPT, "400", x=222)


@al("Alabama Treasure Forest Association")
def treasure_forest(k):
    panel(k, k.lin([(0, "#e8f0e0"), (.5, "#6aa05a"), (1, "#2a5a2a")]),
          "".join(path(f"M{x} 130L{x + 8} {30 + (x * 7) % 30}L{x + 16} 130Z", ("#2a6a2a", "#3a7a3a", "#1a5a2a")[x % 3], .9) for x in range(0, 300, 11)),
          rect(0, 118, 300, 32, "#1a4a1a"))
    k.add(text(24, 76, "Alabama TREASURE", 4, WHITE, "700", SANS), text(24, 81, "Forest Association", 4, WHITE, "700", SANS),
          path("M14 104L24 86L34 104Z", "none", stroke=WHITE, sw=1.2), path("M24 104V110", "none", stroke=WHITE, sw=1.2))
    head(k, INK, 150, 32)
    decal(k)
    num(k, 66, 288, 44, 112)
    bottom_line(k, "I'D RATHER BE IN THE WOODS", 136, 12, WHITE, 160, SERIF, "700", x=146)
    k.over(heart(272, 132, 16, "#c8202a"))


@al("Alabama Gold Star Family")
def gold_star(k):
    panel(k, k.lin([(0, "#bce0f0"), (.6, "#e8f4f8"), (1, "#ffffff")]))
    # the battlefield cross: rifle upright, helmet on top, boots at its foot
    k.add(path("M32 40V112", "none", stroke=INK, sw=3), path("M28 112L30 96H34L36 112", INK), path("M24 44C24 34 40 34 40 44Z", INK),
          rect(22, 44, 20, 3, INK), path("M28 60H36V66H28Z", INK), path("M16 114H30V124H12C12 118 14 114 16 114ZM34 114H48C50 114 52 118 52 124H34Z", INK))
    head(k, "#3a8ab8", 150, 32)
    num(k, 66, 288, 44, 112)
    bottom_line(k, "GOLD STAR FAMILY", 138, 14, "#c8a020", 130, OLDSERIF, "400")
    k.over(star(240, 133, 7, "none", stroke="#c8a020", sw=1.2), heart(272, 132, 20, "#1f6ab0"))


@al("Alabama Forests")
def forests(k):
    panel(k, k.lin([(0, "#e8f0e8"), (1, "#3a7a3a")]),
          "".join(path(f"M{x} 140L{x + 10} {40 + (x * 3) % 40}L{x + 20} 140Z", "#2a6a2a", .55) for x in range(80, 300, 20)),
          path("M220 0H300V70C280 50 250 40 220 0Z", "#2a5a2a", .8))
    eagle = (path("M14 72C14 60 22 54 30 56C36 58 38 66 36 76L40 110L30 120L18 112C12 100 12 86 14 72Z", "#3a2a1a") +
             path("M18 54C18 46 30 44 34 50C36 56 32 60 26 62Z", WHITE) + path("M34 52L42 54L36 58Z", "#e8b830") + circle(28, 52, 1.2, INK) +
             path("M22 120L18 132M30 120L32 132", "none", stroke="#e8b830", sw=2) + path("M30 110L36 130L26 126Z", WHITE))
    k.add(eagle, path("M0 132H70", "none", stroke="#5a3a1a", sw=5))
    head(k, INK, 150, 32)
    decal(k)
    num(k, 66, 288, 44, 112)
    bottom_line(k, "FORESTS FOREVER", 138, 15, INK, 130, OLDSERIF, "700")
    k.over(dixie(272, 130, 22, "#c8202a"))


@al("Alabama Cattlemen")
def cattlemen(k):
    panel(k, k.lin([(0, "#f8f8f0"), (.55, "#f8c870"), (.62, "#e8802a"), (1, "#6aa04a")]),
          path("M0 86C60 80 120 84 180 78C230 74 270 80 300 76V150H0Z", "#6aa04a"), path("M0 100C100 92 200 98 300 92V150H0Z", "#4a8a3a"),
          circle(40, 70, 14, "#3a6a2a"), circle(250, 74, 10, "#3a6a2a"))
    k.add(g(sh.horse_walking("#6a4a2a"), 8, 74, .44), circle(24, 70, 3.4, "#6a4a2a"), path("M20 74H28L28 86H20Z", "#3a5aa0"),
          path("M44 104C46 96 60 96 64 100L64 112H61V106H48V112H44Z", "#5a3a1a"), path("M220 110C222 104 232 104 236 108V116H220Z", "#2a1a10"))
    head(k, INK, 150, 32)
    k.add(heart(232, 20, 13, "#c8202a"))
    num(k, 66, 288, 44, 112)
    bottom_line(k, "Stewards of the Land", 138, 15, INK, 140, OLDSERIF, "400", style="italic")
    k.over(circle(270, 130, 11, WHITE, stroke="#2a6a2a", sw=1.4), text(270, 133, "ACA", 6, "#2a6a2a", "800", SANS))


@al("Alabama Audubon")
def audubon(k):
    panel(k, k.lin([(0, "#bcd8f0"), (.6, "#e8f0f8"), (1, "#ffffff")]),
          "".join(circle(x, y, r, "#ffffff", .7) for x, y, r in ((40, 30, 16), (70, 40, 14), (220, 44, 18), (180, 30, 12))))
    hawk = (path("M20 60C20 48 30 42 38 46C44 50 44 60 42 70L46 100L36 108L26 100C20 88 18 74 20 60Z", "#8a5a2a") +
            "".join(path(f"M24 {72 + i * 6}h16", "none", stroke="#f0e0c8", sw=1.2) for i in range(5)) +
            path("M38 48L46 52L40 54Z", "#e8b830") + circle(34, 50, 1.6, INK) + path("M30 102L28 118M38 102L42 118", "none", stroke="#e8b830", sw=1.6))
    k.add(path("M4 124C30 120 50 116 70 110", "none", stroke="#6a4a2a", sw=4, cap="round"), g(hawk, -12, -26, 1.3))
    head(k, INK, 150, 32)
    num(k, 66, 288, 44, 112)
    bottom_line(k, "PROTECT OUR BIRDS", 137, 12, INK, 120, SANS, "800")
    k.over(heart(254, 132, 16, INK), circle(276, 132, 7, "none", stroke=INK, sw=1))
