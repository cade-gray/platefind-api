"""Alabama cause, organisation and wildlife plates (roster 20-66), drawn against the Alabama Department of
Revenue's plate gallery (revenue.alabama.gov/license-plates/<plate>). Most are full-colour pictures printed on
an inset panel with a white margin, so `panel()` clips each scene to that rounded panel; pictures are written
in plate coordinates (300x150)."""

import math
import random

from kit import (BLOCK, CONDENSED, OLDSERIF, SANS, SCRIPT, SERIF, circle, drawn, ellipse, g, line, path, poly,
                 rect, star, text)
from al import number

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
