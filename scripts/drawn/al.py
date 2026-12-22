"""Alabama specialty plates, drawn against the Alabama Department of Revenue's
plate gallery (revenue.alabama.gov/license-plates/<plate>), and the frame every
Alabama module shares.

The frame: ALABAMA across the top in light Times-style capitals, a black serial
in tall, thin, widely spaced dies over the right three quarters, the sponsor's
mark at the left, and somewhere a small heart (the state's "Heart of Dixie").
College and military plates add a coloured band across the top and bottom.

Serial convention for the whole state: the references print 000000. We print a
stable six-digit sample instead, from k.number(6), so call number(k) without
chars. Digits only, so it can't spell anything. The black "PLACE DECAL HERE"
box on older scans is where the date sticker goes; it is left out, like the
barcode, crop marks and faint AL security circles."""

import math

from kit import (BLOCK, CONDENSED, OLDSERIF, SANS, SCRIPT, SERIF, SLAB, circle, drawn, ellipse, g, hills, line,
                 path, pine, poly, rect, star, text, W)
import shapes as sh

AL = "Alabama"
INK = "#141414"


def al(design):
    return drawn(AL, design)


# ---------------------------------------------------------------- shared frame

def head(k, fill=INK, y=30, size=28.5, x=150, stroke=None, sw=None, family=OLDSERIF, weight="400"):
    """ALABAMA, about 145 wide and 19 tall, sitting on y."""
    k.head("ALABAMA", y, size, fill, family, weight, 0.2, x=x, stroke=stroke, sw=sw, fit=None)


# The embossed dies, as centre lines in a 30x70 cell.
_DIES = {
    "0": "M4 21 C4 9 8 4 15 4 C22 4 26 9 26 21 L26 49 C26 61 22 66 15 66 C8 66 4 61 4 49 Z",
    "1": "M7 15 C12 13 16 9 17.5 3 L17.5 70",
    "2": "M4 22 C4 9 8 4 15 4 C22 4 26 9 26 18 C26 27 22 33 16 41 C9 50 5 57 4.6 66 L30 66",
    "3": "M4 19 C4 9 8 4 15 4 C22 4 25.5 9 25.5 18 C25.5 27 21 32 12 32 C21 32 26 38 26 49 C26 61 22 66 15 66 C8 66 4 61 4 51",
    "4": "M22 70 L22 4 L20 4 L4 50 L30 50",
    "5": "M28 4 L7 4 L5.4 35 C8 30 11 28 15 28 C22 28 26 34 26 47 C26 60 22 66 15 66 C8 66 4 61 4 52",
    "6": "M26 18 C25.5 9 22 4 15 4 C8 4 4 9 4 21 L4 49 C4 61 8 66 15 66 C22 66 26 61 26 48 C26 36 22 30 15 30 C8 30 4 35 4 45",
    "7": "M1 4 L26 4 C23 24 13 40 12 70",
    "8": "M15 32 C8 32 5 27 5 18 C5 9 8 4 15 4 C22 4 25 9 25 18 C25 27 22 32 15 32 Z "
         "M15 32 C8 32 4 38 4 49 C4 61 8 66 15 66 C22 66 26 61 26 49 C26 38 22 32 15 32 Z",
    "9": "M4 52 C4.5 61 8 66 15 66 C22 66 26 61 26 49 L26 21 C26 9 22 4 15 4 C8 4 4 9 4 22 C4 34 8 40 15 40 C22 40 26 35 26 25",
}


def number(k, x0=67, x1=289, y=112, h=70, fill=INK, n=6, chars=None, sw=8.2):
    """The serial: n digits in Alabama's dies, first digit's left edge at x0,
    last digit's right edge at x1, standing on y, h tall. Drawn over k.add()
    layers and under k.over()/k.tag() ones."""
    chars = chars or k.number(n)
    s = h / 70
    pitch = (x1 - x0 - 30) / max(1, len(chars) - 1)
    out = ""
    for i, ch in enumerate(chars):
        out += g(path(_DIES[ch], "none"), round(x0 + i * pitch, 2), round(y - h, 2), 1, sy=round(s, 4) if s != 1 else None)
    k.top.insert(0, f'<g stroke="{fill}" stroke-width="{sw}" stroke-linejoin="round">{out}</g>')


def bands(k, top=None, bottom=None, y1=35, y2=118, trim=None, trim_w=1.8, gap=0):
    """Colour bands inside the rim: top from y=5 down to y1, bottom from y2 to
    y=145, each with rounded outer corners. `trim` adds a thin stripe on the
    inner edge of each band, `gap` units away from it."""
    if top:
        k.add(path(f"M5 {y1} L5 13 C5 8 8 5 13 5 L287 5 C292 5 295 8 295 13 L295 {y1} Z", top))
        if trim:
            k.add(rect(5, y1 + gap, 290, trim_w, trim))
    if bottom:
        k.add(path(f"M5 {y2} L295 {y2} L295 137 C295 142 292 145 287 145 L13 145 C8 145 5 142 5 137 Z", bottom))
        if trim:
            k.add(rect(5, y2 - gap - trim_w, 290, trim_w, trim))


_HEART = "M0 8.4 C-4 6 -11 1.6 -11 -3 C-11 -6.6 -8.4 -8.6 -5.4 -8.6 C-2.8 -8.6 -0.8 -7.4 0 -5.4 C0.8 -7.4 2.8 -8.6 5.4 -8.6 C8.4 -8.6 11 -6.6 11 -3 C11 1.6 4 6 0 8.4 Z"


def heart(x, y, s=1, c="#d8201c"):
    """The Heart of Dixie, plain: 22x17, centred on x, y. s=1 is the red heart
    at the bottom right of the white plates (about x=268, y=135)."""
    return g(path(_HEART, c), x, y, s)


def heart_outline(x, y, s=1, c="#ffffff", sw=1.4):
    return g(path(_HEART, "none", stroke=c, sw=sw, join="round"), x, y, s)


def dixie(x, y, s=1, c="#d8201c", ink="#ffffff", outline=None):
    """The heart lettered HEART / OF / DIXIE, about 27x23, centred on x, y.
    `outline` draws it as an outline in that colour with ink lettering."""
    shape = (path(_HEART, "#ffffff", stroke=outline, sw=1.1, join="round") if outline else path(_HEART, c))
    return (g(shape, x, y, round(1.25 * s, 3), sy=round(1.35 * s, 3)) +
            g(text(0, -4, "HEART", 5, ink, "800", SANS, sx=.95) + text(0, 0.4, "OF", 3.6, ink, "800", SANS) +
              text(0, 5, "DIXIE", 4.6, ink, "800", SANS, sx=.95), x, y, s))


def alabama_shape(x, y, s=1, fill=INK, stroke=None, sw=None):
    """The state's outline, 30 wide and 48 tall at s=1, from its top left corner."""
    return g(path("M2.3 .1 L24.1 .1 L27.6 21.3 L28.3 22.6 L29.3 26.8 L29.9 27.8 L28.7 29.2 L28.8 34.6 L28.3 37.2 L29.2 40 "
                  "L7.3 40 L7.4 41.4 L9 43.3 L8.6 44.9 L8 47.2 L4 47.6 L6.4 46.6 L4.9 45.5 L4.6 43.4 L3.7 42.5 L3.2 44.4 "
                  "L3 46.8 L1.4 46.2 L.6 46.4 L0 31.1 L3.1 1.1 Z", fill, stroke=stroke, sw=sw, join="round"), x, y, s)



# --------------------------------------------------------- shared small pieces

def fitted(x, y, body, size, width, fill, weight="700", family=SANS, anchor="middle", style=None, stroke=None,
           sw=None, opacity=None):
    """A line of text exactly `width` units long, whatever font the device has."""
    t = text(x, y, body, size, fill, weight, family, anchor, None, style, stroke=stroke, sw=sw, opacity=opacity)
    return t.replace("<text ", f'<text textLength="{width}" lengthAdjust="spacingAndGlyphs" ', 1)


def noise(i, seed=1):
    """A repeatable value from 0 to 1."""
    v = math.sin(i * 12.9898 + seed * 78.233) * 43758.5453
    return v - math.floor(v)


def along(pts, x):
    """The height at x of the line through pts."""
    for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
        if xa <= x <= xb:
            return ya + (yb - ya) * (x - xa) / (xb - xa)
    return pts[-1][1]


def foliage(pts, floor, fill, bump=4, seed=1, opacity=None):
    """A leafy treeline: rounded clumps along pts, filled down to floor."""
    x, end = pts[0][0], pts[-1][0]
    d, i = f"M{x} {floor} L{x} {pts[0][1]}", 0
    while x < end:
        x = min(end, x + bump * (.7 + .7 * noise(i, seed)))
        y = along(pts, x) + bump * (noise(i, seed + 3) - .5) * 1.3
        r = bump * (.55 + .25 * noise(i, seed + 5))
        d += f" A{r:.1f} {r:.1f} 0 0 1 {x:.1f} {y:.1f}"
        i += 1
    return path(d + f" L{end} {floor} Z", fill, opacity)


def grass(x0, x1, base, h, fill, n=40, seed=1, lean=5, w=1.2, opacity=None):
    """A stand of curved blades rising from base."""
    d = ""
    for i in range(n):
        x = x0 + (x1 - x0) * (i + noise(i, seed)) / n
        hh = h * (.55 + .45 * noise(i, seed + 2))
        dx = lean * (noise(i, seed + 4) * 2 - .7)
        d += (f"M{x:.1f} {base}Q{x + dx * .2:.1f} {base - hh * .6:.1f} {x + dx:.1f} {base - hh:.1f}"
              f"Q{x + dx * .2 + w:.1f} {base - hh * .5:.1f} {x + w:.1f} {base}Z")
    return path(d, fill, opacity)


def cloth(pos, red, white, blue, stars="#ffffff", canton=.42, r=4.5, steps=30):
    """A waving United States flag. pos(u, v) gives the plate position of a
    point u along the fly and v down the hoist, each 0 to 1."""
    def strip(u0, u1, v0, v1, fill):
        us = [u0 + (u1 - u0) * i / steps for i in range(steps + 1)]
        return poly([pos(u, v0) for u in us] + [pos(u, v1) for u in reversed(us)], fill)
    out = strip(0, 1, 0, 1, white)
    for i in range(0, 13, 2):
        out += strip(0, 1, i / 13, (i + 1) / 13, red)
    out += strip(0, canton, 0, 7 / 13, blue)
    for row in range(9):
        for col in range(6 if row % 2 == 0 else 5):
            u = canton * (2 * col + (1 if row % 2 == 0 else 2)) / 12
            x, y = pos(u, 7 / 13 * (row + 1) / 10)
            if -r < x < W + r and -r < y < 150 + r:
                out += star(round(x, 1), round(y, 1), r, stars, rot=-78)
    return out


# ------------------------------------------------------- the first 20 plates

@al("God Bless America")
def god_bless_america(k):
    k.face = "#f3f4f6"

    def pos(u, v):
        x = 300 * u
        return x, -64 + 140 * v - 16 * math.sin(min(1, u * 1.9) * math.pi / 2) - 22 * u + 7 * math.sin(u * 9) * u
    k.add(cloth(pos, "#f0b4ae", "#f6f3f3", "#8fa3cf", canton=.235, r=6.5),
          rect(0, 40, W, 70, k.lin([(0, "#f3f4f6", 0), (.5, "#f3f4f6", .55), (1, "#f3f4f6", 1)])),
          rect(0, 109, W, 41, "#f3f4f6"), dixie(35, 129, 1.05, "#c9302a"))
    head(k, "#1a2064", 31)
    number(k, x0=24, x1=273, n=7)
    k.over(fitted(149, 137, "God Bless America", 21, 152, "#1a2064", "900", CONDENSED))


@al("Alabama Bicentennial")
def bicentennial(k):
    k.face = "#fbfbfa"
    red = "#d8351f"
    head(k, INK, 29)
    zero = "M0 -9.6 C6 -9.6 9 -5.4 9 0 C9 5.4 6 9.6 0 9.6 C-6 9.6 -9 5.4 -9 0 C-9 -5.4 -6 -9.6 0 -9.6 Z"
    k.add(path("M7.4 56.6 C7.4 51.4 11 49.4 14.8 49.4 C19.4 49.4 22.2 52 22.2 55.6 C22.2 58.6 20.4 60.6 18 62.8 L15.4 65 "
               "L22.4 65 L22.4 69.4 L7 69.4 L7 66 L14.4 59.4 C15.8 58.2 16.6 57.2 16.6 55.8 C16.6 54.4 15.8 53.6 14.6 53.6 "
               "C13.2 53.6 12.6 54.8 12.6 56.6 Z", red),
          g(path(zero, red), 32.4, 59.4), g(path(zero, red), 50, 59.4), circle(50, 59.4, 4.6, "#fbfbfa"),
          alabama_shape(29.4, 54.6, .2, "#fbfbfa"),
          fitted(33.4, 79.6, "ALABAMA", 8.6, 53, INK, "900"), fitted(33.4, 87, "BICENTENNIAL", 6.2, 53, INK, "800"),
          rect(7, 89.2, 53, 2.4, red), text(33.4, 98.4, "1819-2019", 5.6, INK, "400", SERIF))
    number(k)
    k.tag("www.alabama.travel", 134, 16.5, INK, SANS, "400", 0, x=150, fit=156)
    k.add(dixie(262, 128, .95, ink=INK, outline=INK))


ELEPHANT = ("M12 10 C16 5 26 4 33 7 C38 9 40 14 39.5 20 L39 32 L33 32 L32.6 24.6 C29 25.6 25 25.6 22 25 L21.6 32 L15.4 32 "
            "L15 23.4 C12.5 22 10.8 20 10 18 C8.5 19 6.6 18.6 5.4 17 C3 14 3.4 9 2.6 5 C2.4 3.4 1 3 .6 1.6 C.6 .2 2.4 0 "
            "3.6 1 C5.4 2.6 5.4 6 6.2 9.4 C6.6 10.8 7.4 10.6 8 9.6 C8.8 8.6 10.4 8.6 12 10 Z")


@al("University of Alabama")
def university_of_alabama(k):
    k.face = "#ffffff"
    crimson = "#b01e32"
    bands(k, crimson, y1=36)
    k.add(heart(38, 21, .78, "#ffffff"))
    head(k, "#ffffff", 31)
    # the athletics mark becomes a plain slab A and a generic elephant over a lettered ribbon
    k.add(path("M23 46 L47 46 L47 54 L44.4 54 L55.4 88 L59 88 L59 94 L39 94 L39 88 L43.4 88 L41.8 82 L27.6 82 L26 88 L30.4 88 "
               "L30.4 94 L11 94 L11 88 L14.8 88 L25.6 54 L23 54 Z M34.8 58.6 L29.6 75.4 L39.9 75.4 Z", crimson,
               stroke=INK, sw=.8, join="round").replace("<path ", '<path fill-rule="evenodd" ', 1),
          g(path(ELEPHANT, "#c9cbce", stroke=INK, sw=1.1, join="round") +
            path("M13 10.4 C17 9 20.4 12 19.8 16.4 C19.2 19.6 16.6 21.4 14.6 19.6 C12.6 17.6 12 13.4 13 10.4 Z", "#a9acb1",
                 stroke=INK, sw=.8) +
            path("M8.8 15.4 C7 17.6 3.8 17.8 1.4 15.6 C3.4 15.8 5.8 15.2 7.4 13.6 Z", "#ffffff", stroke=INK, sw=.6) +
            circle(9.8, 12.4, .8, INK) + path("M39 11 C42 13 41.6 17 42.6 20", "none", stroke=INK, sw=1, cap="round"),
            16, 60, .86),
          path("M8 92 C22 96 44 97 62 91.6 L61 101.4 C44 106.4 22 105.4 9 101.6 Z", "#ffffff", stroke=INK, sw=.9, join="round"),
          fitted(35, 101.6, "CRIMSON TIDE", 6.6, 46, crimson, "800"))
    number(k)
    for x in (11, 232):
        k.add(rect(x, 121, 57, 2.4, crimson), rect(x, 125.4, 57, 4, crimson))
    k.over(fitted(150, 136, "ROLL TIDE", 24, 150, crimson, "900", SLAB))


@al("Auburn University")
def auburn(k):
    k.face = "#dfe2e1"
    navy, orange = "#0f1c38", "#e8531f"
    head(k, INK, 30)
    # the interlocking mark becomes plain slab letters in the school colours
    k.add(fitted(34.5, 90, "AU", 41, 52, navy, "900", SLAB, stroke=orange, sw=3.4))
    number(k)
    for x0, x1 in ((6, 87), (213, 294)):
        k.add(rect(x0, 118.4, x1 - x0, 4.4, navy), rect(x0, 126, x1 - x0, 8, orange), rect(x0, 137, x1 - x0, 4.4, navy))
    k.over(fitted(150, 138.5, "AUBURN", 26, 112, orange, "800"))
    k.add(heart(264, 130.4, .62, "#ffffff"), heart(264, 130.4, .48, INK))


KID_1 = ("M7 40 L8 38.8 L8.7 41 L9.6 40.6 L10.2 45 C11 49 12.4 53 13.4 55.5 C12.8 52 12.8 49.4 14 47.6 C16 45.4 19.8 46 21 48.6 "
         "C21.6 50.4 21.2 52.6 20.8 54 C23 52.6 25 50.4 26.2 48.6 L27.8 46.2 L28.6 47 L29 48.4 L27.6 49.6 C26 52.4 23.6 55 21.6 "
         "57 C22 61 21.8 65 22.4 69 C23 74 22.4 79 19.6 84.8 L16.6 85 C15 88.4 13.8 92 12.2 96 L11.4 99.4 C12.6 101 13.2 103 "
         "12.8 104.6 C11.4 105.4 9.8 104 8.8 102 C7.8 100.4 7.4 99.2 8.6 98.4 C9.2 97 9.6 94 9.7 91 C10.4 88 11.4 85.6 12.4 "
         "83.4 L8.8 83.4 C8 85 7.2 86.4 6 86.2 C4.8 85.6 5.2 83 6.4 80.8 C7 79.6 8.6 79.8 9.6 80.8 L13 81 C13 76 13.6 70 13 64 "
         "C12.6 61 12 58 11.2 56 C9.6 51 7.4 46 6.6 42.6 Z")
KID_2 = ("M26 40.4 L27 39.4 L30 41.8 L32.6 40.6 L32 44 C32.4 46.4 32.8 48 33.4 49.4 C34.2 46.6 37.2 46 39.6 47 C41.6 48 42.4 50 "
         "42.2 52.4 L42.8 56 C43.6 52 44.6 48 45.2 43.6 C45 41 45.2 38.4 46 36 L47.2 34.2 L48.8 36 C48.4 39 47.8 43 47.8 47 "
         "L47.8 55 C49 60 49.2 68 48.9 76 C49.9 82 50.7 88 50.4 91.6 C49.6 94.6 46.4 96.6 43 98.4 L38 101 C37.6 103 37.2 104.8 "
         "36 105 C34.4 105.2 33.8 103 34 100 C34 97.6 34.8 96.4 36.6 96 C39.6 94.6 42 92.4 44 89.6 C43.6 86.4 43 84.4 42.4 83 "
         "C40.4 86 38.4 89 36.2 90.6 C33.6 91.4 30.6 89.6 28 87.8 C27 89.4 26 90.2 25 89.4 C23.8 88 24 84 25.4 82 C26.4 80.4 "
         "28.6 80.6 29.6 82 C31 83.6 32.8 84.6 34 84.4 C36 81 36.6 78 36.4 75.6 C37 70 36.6 66 35 62 C33.2 58 32.4 54 31.6 "
         "49.6 C30.6 46.6 29 44.4 26.6 42.4 Z")


@al("Helping Schools")
def helping_schools(k):
    k.face = "#dfe5f2"

    def pos(u, v):
        x = -10 + 320 * u
        return x, -30 + 172 * v + 17 * math.sin(u * 7.4 + 2.6) - 6 * u
    k.add(cloth(pos, "#e59a9d", "#e9eef7", "#7f8fcb", canton=.5, r=6),
          rect(0, 40, W, 82, k.lin([(0, "#5b86c4", 0), (1, "#4f7fc0", .55)])),
          rect(0, 120, W, 30, "#8f2016"), path(KID_1, INK), path(KID_2, INK),
          rect(17, 107, 19.5, 23, "#ffffff", rx=2.4), text(26.7, 119.4, "A", 13, "#d8232a", "900", SLAB),
          path("M20.8 120.6 C22.8 119.8 25.2 120.2 26.7 121.4 C28.2 120.2 30.6 119.8 32.6 120.6 L32.6 122.6 C30.6 122 28.2 "
               "122.2 26.7 123.6 C25.2 122.2 22.8 122 20.8 122.6 Z", "#d8232a"),
          fitted(26.7, 128, "EDUCATION", 3.6, 16.6, INK, "700"),
          fitted(31, 138, "ALABAMAACHIEVES.ORG", 4.6, 42, "#f0d9d4", "500", CONDENSED),
          heart_outline(267, 133, .95, "#e8b8ae", 1.1))
    head(k, "#1a2064", 30)
    number(k)
    k.over(fitted(150, 141, "HELPING SCHOOLS", 21, 152, "#ffffff", "800", CONDENSED))


def buck_portrait():
    """A whitetail buck, head and shoulders, turned to the right."""
    bone, edge = "#d9c9ac", "#4a3420"
    tines = [("M27 73 C21 70 16 68 12 64 C8 60 5 54 5 45", 3), ("M11 62 C9 53 10 45 12 37", 2.4),
             ("M13 62 C16 58 17 54 17.5 48.4", 2), ("M14 61 C20 57 25 56 31 50.4", 2.4), ("M21 57.4 L33 58.2", 1.8),
             ("M26 72 L23.4 63", 1.8), ("M40 73 C42 66 47 62 53 59 C60 56 63 52 62 47 C61 43 58 41 55 40", 3),
             ("M49 62 C48 54 45 45 42.6 39", 2.4), ("M54.4 58.6 C54.6 50 53 43 49.6 38", 2.4), ("M41 69 L36.6 54.6", 1.8)]
    out = path("M2 101 C10 98.6 16 94 19 88 C21 83 24 79 28 77 L41 92 C42.4 99 42 106 40 112 C37.4 120 35 127 34 146 L2 146 Z",
               "#94713f")
    out += path("M2 101 C10 98.6 16 94 19 88 C20 85.6 21.4 83 23 81 C23 92 20 104 15 114 C10 122 6 132 5 146 L2 146 Z", "#6f522c")
    out += path("M29.6 94 C33 97 38 97.4 41.4 95 C42.2 100 41.8 104 40.8 107 C37.6 105 32 107.4 28 105.6 C29.4 102 29.8 98 29.6 94 Z",
                "#f4efe4")
    out += path("M31 112 C33.4 110.6 36.4 110.6 38.8 112.6 C36.8 119 35 125 33.6 131 C32 125 30.8 118 31 112 Z", "#e6dcc4", .85)
    out += "".join(path(d, "none", stroke=edge, sw=w + 1.2, cap="round") for d, w in tines)
    out += "".join(path(d, "none", stroke=bone, sw=w, cap="round") for d, w in tines)
    out += path("M29 79 C23 77.6 18.6 73 17.6 68.4 C23 69 27.6 72 30 75.4 Z", "#6b4c2a")
    out += path("M27.4 77 C23.6 75.6 20.6 73 19.4 70 C23 71 26 73.4 28 75.6 Z", "#e2d3ba")
    out += path("M42 76 C41.6 71 46.6 66.8 53.6 66.4 C54 72.4 50.4 78.4 45 80.6 Z", "#6b4c2a")
    out += path("M44 77 C44.4 72.6 48 69.2 52.4 68 C52 72.6 49.4 76.6 45.4 78.8 Z", "#e2d3ba")
    out += path("M27.4 74.4 C31 71.2 39 71.2 43 74 C45.4 77 46.4 81 47 84 C48.8 86.2 49.8 88.4 49.8 90.6 C49.6 93.6 48.4 96 "
                "46 96.2 C43 97 38 97 35 95.6 C31.4 93.6 28.6 89 27 83.6 C26.2 80 26.4 76.6 27.4 74.4 Z", "#8d6839")
    out += path("M27.4 74.4 C31 71.2 39 71.2 43 74 C44 75.4 44.8 77.2 45.4 79 C41 77 37 77.6 34.6 79.4 C32 78.6 29.4 79 27 80.6 "
                "C26.6 78.2 26.8 76 27.4 74.4 Z", "#5b3b1c")
    out += path("M41.4 87.6 C43.4 85.8 45.6 85 47.2 84.4 C48.8 86.2 49.8 88.4 49.8 90.6 C49.6 93.6 48.4 96 46 96.2 C43.6 96.8 "
                "40.6 96.6 38.4 96.2 C39 93 39.6 90 41.4 87.6 Z", "#efe7d8")
    out += path("M43.6 88.2 C45 86.4 47.4 86.2 48.8 87.6 C50 89 50 91.4 48.8 92.4 C46.8 93 44.4 92.4 43.4 91 C43 90 43 89 43.6 88.2 Z",
                "#17120e")
    out += path("M41.6 93.8 C43.6 94.6 46 94.6 48.4 93.6", "none", stroke="#3a2a1a", sw=.7, cap="round")
    out += ellipse(33.6, 82, 3.5, 2.5, "#e9dcc2", rotate=12) + ellipse(33.8, 82, 2.5, 1.8, "#120d09", rotate=12)
    return out + circle(34.4, 81.4, .5, "#ffffff")


def turkey_strut(fan="#3a231a"):
    """A gobbler in full strut, facing left, about 34 wide and 28 tall."""
    out = path("M3 28 C-1 14 6 1 19 0 C31 0 37 12 34 28 Z", fan)
    for a in range(-80, 85, 16):
        t = math.radians(a)
        out += line(19 + 9 * math.sin(t), 17 - 9 * math.cos(t), round(19 + 15.6 * math.sin(t), 1),
                    round(17.4 - 16 * math.cos(t), 1), "#7a4a2a", .8)
    out += path("M4 28 C3 19 9 13 17 13 C25 13 30 19 29.6 28 Z", "#1d1410")
    out += path("M18 18 C23 18 27 21 28 28 L15 28 C14 24 15 20 18 18 Z", "#5a4530")
    out += "".join(path(f"M{16 + i * .4} {21 + i * 2.6} C20 {19.4 + i * 2.6} 24 {20.4 + i * 2.6} 27 {23 + i * 2}", "none",
                        stroke="#a88a5a", sw=.7) for i in range(3))
    out += path("M6.6 22 C5.6 17 6 12.4 8 10 C9.6 8.4 12 9 12.4 11 C12.6 14 11.6 18 12 22 Z", "#8c9bb5")
    out += path("M7.4 13 L4.4 14 L7 15 Z", "#c9a24a") + circle(9.2, 11.8, .6, "#111111")
    return out + path("M7 15 C5.6 17 5.4 21 7.2 22.6 C9 22 9.4 18 8.6 15.4 Z", "#c8342c")


def goose(x, y, s, up=True, c="#20150c"):
    """A small waterfowl in flight, heading left."""
    wing = "M-1 0 C1 -4 4 -7 8 -8.4 C7 -5 6 -2 4 .4 Z" if up else "M-1 .6 C0 4 2.6 6.4 6 7.4 C6 4.6 5.4 2 4 .4 Z"
    return g(path("M-11 -.8 L-8.4 -1.8 C-7 -2.2 -5.8 -1.4 -4 -1 C-1 -1.4 4 -1 9 .8 C5 2.4 0 2.4 -3.4 .8 C-5.4 .4 -7 -.2 -8.6 -.4 Z", c) +
             path(wing, c), x, y, s)


@al("Alabama Wildlife Federation")
def wildlife_federation(k):
    k.face = k.lin([(0, "#d9722c"), (.22, "#e59a4a"), (.42, "#f3c873"), (.55, "#f7dc9a"), (1, "#f3c873")])
    k.add(circle(150, 58, 34, k.rad([(0, "#fffbe0"), (.35, "#fdeaa8", .9), (1, "#f7d488", 0)], r=.5)),
          foliage([(70, 50), (84, 56), (100, 64), (124, 60), (142, 66), (160, 70), (176, 62)], 95, "#5d6a34", 6, 2),
          foliage([(176, 60), (184, 40), (204, 38), (218, 48), (236, 36), (256, 34), (268, 26), (300, 28)], 105, "#41582b", 7, 4),
          foliage([(182, 76), (206, 70), (238, 74), (262, 66), (300, 70)], 104, "#2c421f", 5, 7),
          "".join(rect(192 + i * 9.4, 74, 1.5, 28, "#1c2c16", opacity=.8) for i in range(12)),
          path("M70 84 C100 80 140 84 180 92 C220 98 262 101 300 100 L300 150 L60 150 L64 112 Z",
               k.lin([(0, "#e8d3a0"), (.14, "#7ea9bd"), (.4, "#3f82bd"), (1, "#1f558f")])),
          path("M70 82 C88 84 98 92 104 100 C96 110 84 112 76 118 C96 128 112 138 110 150 L0 150 L0 104 Z", "#b08a52"),
          path("M118 94 C132 92 150 94 164 97 C148 100 130 99 118 97 Z", "#b9d3da", .6),
          rect(0, 0, 74, 118, "#1f3019"),
          foliage([(0, 34), (14, 24), (36, 42), (56, 34)], 0, "#4a6a24", 6, 9),
          path("M0 0 L34 0 C32 10 24 14 18 24 C10 26 6 34 0 36 Z", "#b5531f"),
          path("M56 0 L70 0 C68 30 70 62 73 88 C74 100 78 110 84 116 C70 114 56 116 44 112 C50 104 54 92 55 76 C56 50 56 24 56 0 Z",
               "#5a3f26"),
          "".join(path(f"M{58 + i * 3.4} 0 C{58 + i * 3.4} 40 {58 + i * 3.6} 76 {54 + i * 5.4} 113", "none", stroke="#3a2817",
                       sw=.8, opacity=.8) for i in range(4)),
          foliage([(62, 24), (74, 30), (86, 28)], 40, "#34491f", 4, 3), rect(77, 34, 1.4, 48, "#2a3a1a"))
    k.add(buck_portrait(), grass(0, 92, 150, 30, "#14200f", 46, 3, 7, 1.8))
    for x, y, s, up in ((107, 30, .6, True), (118, 35, .8, True), (143, 31, .55, False), (151, 33, .55, False), (178, 31, .7, True),
                        (204, 29, .7, True), (214, 36, .75, True), (242, 29, .55, False)):
        k.add(goose(x, y, s, up))
    # the alligator, floating
    k.add(path("M160 117 C164 113 170 112.6 173 114 C176 112 179 113 180 115 C188 114.6 196 119 201 123 C198 125.6 192 125 187 125 "
               "C178 126 166 123 160 117 Z", "#3a4438"),
          path("M162 117.6 C170 119.6 178 120 186 119 M182 116 L184 113.8 L186 116.4 L188.4 114.8 L190 117.6 L192.4 116.6 L194 119.6",
               "none", stroke="#8fa39a", sw=.7), circle(174.4, 114.8, .7, "#d8c860"))
    k.add(g(turkey_strut("#2c1a13"), 246, 122, .84), g(turkey_strut("#4a2c1e"), 262, 115, 1.05))
    head(k, INK, 26, stroke="#f0c890", sw=.5)
    k.add(dixie(73, 14, .8, "#1a1712", "#d9b98a"))
    number(k)
    # the federation's round mark becomes a plain lettered ring
    k.over(circle(126, 128, 8.4, "none", stroke=INK, sw=1.8), text(126, 131, "AWF", 7.4, INK, "900", SERIF),
           fitted(186, 138.6, "Alabama Wildlife Federation", 8.4, 96, INK, "700", SERIF))


@al("Barber Vintage Motorsports Museum")
def barber(k):
    k.face = "#fafafa"
    gold, red = "#dfa94e", "#c8301c"
    k.add(rect(0, 0, 66, 114, k.lin([(0, INK), (.62, INK), (.8, "#6d6d6d"), (1, "#fafafa")], x2=1, y2=0)),
          rect(0, 113, W, 2.6, red))
    k.add("".join(rect(round(i * 9.09, 2), 116 + r * 9.6, 9.1, 9.6, INK) for r in range(3) for i in range(33) if (i + r) % 2 == 0),
          rect(0, 144.8, W, 6, "#fafafa"))
    # the museum's oval, redrawn as plain lettering on an oval
    k.add(ellipse(31, 71, 25, 16.4, gold), ellipse(31, 71, 23.6, 15, red), ellipse(31, 71, 14.6, 10, "#ffffff"),
          "".join(rect(19 + i * 3.1, 60.6 + r * 2.7, 3.1, 2.7, INK) for r in range(2) for i in range(8) if (i + r) % 2),
          rect(4, 64.4, 54, 13.4, INK), rect(5.2, 65.6, 51.6, 11, "none", stroke="#f2efe6", sw=.7),
          fitted(31, 72.6, "BARBER", 8.4, 45, gold, "700", SLAB), fitted(31, 76, "VINTAGE", 3.4, 28, gold, "600"),
          fitted(31, 60.8, "MOTORSPORTS", 3.6, 27, "#f4e3b8", "700"), fitted(31, 82.8, "MUSEUM", 3.6, 20, "#f4e3b8", "700"))
    head(k, INK, 26)
    k.add(fitted(121, 34.6, "Heart", 8, 28, INK, "700", SLAB), heart(148, 32, .72, red), text(148, 34, "of", 7.6, "#ffffff", "700", SERIF),
          fitted(172.5, 34.6, "Dixie", 8, 27, INK, "700", SLAB))
    number(k, y=109.5)


def ribbon(x, y, s=1, c="#e2457a", sw=7):
    """An awareness ribbon: a loop on top, the two tails crossing below it, about 40x70."""
    return g(path("M-14 40 L8 -6 C14 -18 8 -28 0 -28 C-8 -28 -14 -18 -8 -6 L14 40", "none", stroke=c, sw=sw, join="round"), x, y, s)


def flag_waves(k, opacity=.35):
    """A faded stars-and-stripes flag rippling across the plate."""
    out = rect(0, 0, 110, 70, "#2e4fa8", opacity=opacity * .9)
    for i in range(12):
        out += star(12 + (i % 4) * 26, 14 + (i // 4) * 20, 6, "#ffffff", opacity=.9)
    for i in range(7):
        y = 8 + i * 22
        out += path(f"M{0 if i > 2 else 110} {y} C80 {y - 10} 160 {y + 12} 220 {y} C250 {y - 6} 280 {y + 4} 300 {y} "
                    f"L300 {y + 10} C280 {y + 14} 250 {y + 4} 220 {y + 10} C160 {y + 22} 80 {y} {0 if i > 2 else 110} {y + 10} Z",
                    "#d8303a", opacity)
    return out


@al("Pink Breast Cancer (Joy of Life)")
def pink_breast_cancer(k):
    k.face = "#f2bcd2"
    for i, (word, x, y, s, r) in enumerate((("LIFE", 6, 22, 26, 0), ("FIGHT", 196, 24, 26, 0), ("JOY", 60, 150, 52, 0),
                                            ("HOPE", 150, 80, 34, 0), ("SUPPORT", 296, 20, 18, 90), ("CANCER", 150, 26, 24, 0),
                                            ("STRONG", 210, 150, 30, 0))):
        k.add(text(x, y, word, s, "#e690b4", "900", BLOCK, anchor="start" if r == 0 else "middle", rotate=r or None, opacity=.6))
    k.add(ribbon(58, 70, 1.25, "#e2457a", 9),
          rect(30, 66, 56, 18, "#ffffff", opacity=.9, stroke="#c8205a", sw=1),
          text(58, 78, "JOY TO LIFE.ORG", 6.4, "#c8205a", "800", CONDENSED))
    head(k, "#8a1a3a", x=170)
    number(k)
    k.add(path("M90 118 L286 118 L280 128 L286 138 L90 138 L96 128 Z", "#c8205a"), heart(272, 122, .45, "#f2bcd2"))
    k.tag("FUNDING MAMMOGRAMS IN EVERY COUNTY", 132, 8.4, "#ffffff", CONDENSED, "800", 0.2, x=180, fit=170)


@al("Alabama Nurses Foundation")
def nurses(k):
    k.face = "#ffffff"
    for i, op in enumerate((.25, .4, .55)):
        k.add(path(f"M0 {120 - i * 8} C80 {90 - i * 10} 160 {130 - i * 6} 300 {40 + i * 14} L300 {66 + i * 14} "
                   f"C180 {140 - i * 6} 80 {110 - i * 10} 0 {136 - i * 8} Z", "#2a6ad0", op))
    k.add(path("M50 50 C34 40 18 46 20 60 C22 72 36 74 44 66", "none", stroke="#2a2a2a", sw=2.6),
          circle(48, 72, 7, "#c8ccd4", stroke="#5a5a5a", sw=1.6), circle(48, 72, 3, "#8a8f98"),
          path("M50 50 L58 44 M50 50 L42 42", "none", stroke="#2a2a2a", sw=2))
    head(k, INK)
    number(k)
    k.add(rect(16, 120, 270, 20, "#c8202e"), heart(30, 124, .5, "#ffffff"),
          path("M38 131 L48 131 L51 124 L54 137 L57 131 L62 131", "none", stroke="#ffffff", sw=1.2),
          path("M266 132 C270 126 280 126 282 130 L276 134 Z", "#ffffff"))
    k.tag("Nurses Save Lives", 136, 18, "#ffffff", SANS, "700", 0, x=158)


@al("Grey Breast Cancer Research")
def grey_breast_cancer(k):
    k.face = k.lin([(0, "#9a9a9c"), (.45, "#c8c8ca"), (.75, "#f4f4f4"), (1, "#ffffff")])
    k.add(path("M0 150 L0 0 L300 0 L300 60 C200 70 120 40 0 42 Z", "#8a8a8c", .5),
          ribbon(40, 92, 1.3, "#e2457a", 10),
          path("M54 70 C80 100 120 104 296 54 L296 76 C130 118 80 110 48 84 Z", "#f0a6c4", .85))
    head(k, "#f4f4f4")
    number(k)
    k.tag("FUNDING RESEARCH...SAVING LIVES", 138, 9, "#d8205a", SANS, "500", 0, x=142, fit=150)
    k.add(heart(218, 130, .5, "#d8205a"))
    k.over(text(254, 138, "BCRFA.ORG", 9, "#d8205a", "500", SANS))


@al("Don't Tread On Me")
def dont_tread(k):
    k.face = "#f0b43a"
    k.add(rect(250, 14, 36, 18, INK), text(268, 24, "PLACE DECAL HERE", 2.6, "#ffffff", "700", SANS),
          g(sh.snake("#2a2a10", INK), 6, 82, .78), path("M8 128 L64 128", "none", stroke=INK, sw=2))
    head(k, INK)
    number(k)
    k.tag("DON'T TREAD ON ME", 140, 13, INK, CONDENSED, "800", 0.2, x=150, sx=.9)
    k.add(heart(262, 120, 1.25, "#d8282a"))


@al("State Parks Supporter")
def state_parks(k):
    k.face = k.lin([(0, "#5a4a6a"), (.2, "#c89a9a"), (.35, "#e8c8a8"), (.5, "#9ac8c0"), (.85, "#3a5a5a"), (1, "#1a2a2a")])
    k.add(path("M0 50 C60 44 160 54 300 46 L300 58 L0 60 Z", "#6a7a8a", .6),
          path("M0 60 C80 56 200 62 300 58 L300 66 L0 66 Z", "#8aa0a8", .6),
          rect(0, 66, W, 50, "#a8d0c8", opacity=.6))
    for i in range(30):
        x = i * 10 + 2
        k.add(pine(x, 150, 18 + (i * 7) % 12, "#0f2422"))
    k.add(path("M0 72 L30 70 C40 74 44 82 40 96 L36 150 L0 150 Z", "#2a2a2a"),
          path("M0 70 L32 68 L36 74 L0 78 Z", "#5a5a4a"), g(sh.hiker("#141414"), 16, 40, .5),
          path("M250 26 C256 22 262 24 266 20 C264 26 258 28 252 28 Z", INK))
    head(k, INK, stroke="#ffffff", sw=.8)
    number(k)
    k.tag("State Parks Supporter", 140, 13, "#ffffff", SERIF, "700", 0.3, x=150)
    k.add(heart(276, 130, .8, "#ffffff"))


@al("Alabama Space Tag")
def space(k):
    k.face = k.lin([(0, "#7ab0e0"), (.5, "#3a7ad0"), (1, "#2a5ab0")], x2=1, y2=0)
    k.add(path("M0 150 C40 100 120 88 300 112 L300 150 Z", "#e8e8ea"),
          path("M0 150 C40 116 120 104 300 128 L300 150 Z", "#cfd0d4"),
          circle(262, 96, 50, "#b08060", opacity=.55), circle(236, 80, 8, "#9a6a4a", opacity=.6),
          path("M0 70 C60 50 180 40 300 80 L300 92 C180 54 60 66 0 84 Z", "#e8401a"),
          heart(18, 10, .9))
    k.add(g(poly([(0, 0), (10, -24), (20, 0), (20, 90), (0, 90)], "#f2f2f2") +
            rect(2, 20, 16, 60, "#e8722a") + rect(0, 8, 20, 4, INK) +
            ellipse(-8, 76, 5, 20, "#f2f2f2") + ellipse(28, 76, 5, 20, "#f2f2f2") +
            path("M-6 96 C0 112 20 112 26 96", "#ffd27a", .9), 30, 32, 1, rotate=18))
    head(k, "#f4f4f4")
    number(k)
    k.tag("DARE TO EXPLORE", 138, 14, INK, SANS, "800", 0.4, x=148)


@al("Agriculture")
def agriculture(k):
    k.face = "#f4f4f4"
    k.add(flag_waves(k, .4), path("M0 104 C60 96 160 108 300 98 L300 150 L0 150 Z", "#6aa83a"),
          path("M0 120 C80 112 200 124 300 116 L300 150 L0 150 Z", "#8a9a3a"))
    for x in range(0, 300, 6):
        k.add(line(x, 150, x + 2, 132 + (x * 7) % 10, "#c8a24a", 1.2))
    k.add(rect(14, 96, 34, 20, "#2a8a3a"), rect(30, 84, 20, 18, "#1a5a2a", opacity=.9),
          circle(22, 120, 11, INK), circle(22, 120, 5, "#5a5a5a"), circle(50, 124, 7, INK),
          ellipse(214, 112, 8, 4, INK), ellipse(234, 120, 9, 5, INK), g(sh.barn(), 268, 98, .4))
    head(k, "#1b2560", x=170)
    number(k)
    k.add(heart(24, 132, .5, "#d8282a"))
    k.tag("FARMING FEEDS ALABAMA", 140, 13, "#ffffff", CONDENSED, "800", 0.4, x=176, stroke=INK, sw=1.2)


@al("Troy University")
def troy(k):
    k.face = "#ffffff"
    cardinal = "#8a1a1a"
    k.add(rect(0, 6, W, 26, INK), heart(18, 10, .8, "#c8202e"),
          rect(0, 118, W, 26, cardinal))
    head(k, "#ffffff")
    # the T mark becomes a plain bevelled T in silver and cardinal
    k.add(poly([(10, 52), (60, 52), (56, 62), (40, 62), (36, 108), (34, 108), (30, 62), (14, 62)], "#c0c4c8",
               stroke=cardinal, sw=2))
    number(k)
    k.tag("TROY UNIVERSITY", 140, 20, "#ffffff", SANS, "800", 1.2, x=150)


@al("Forever Wild")
def forever_wild(k):
    k.face = k.lin([(0, "#2a8ac8"), (.4, "#8ac8e8"), (.55, "#d8eef4"), (.65, "#5aa8d0"), (1, "#3a9a4a")])
    k.add(path("M0 76 C60 70 160 80 300 72 L300 88 L0 92 Z", "#4a7a5a", .6),
          rect(0, 94, W, 30, "#5aa8d0", opacity=.6),
          path("M0 120 C60 104 140 128 300 114 L300 150 L0 150 Z", "#4ab04a"))
    for x in range(4, 120, 5):
        k.add(line(x, 150, x + 4, 100 + (x * 13) % 24, "#2a8a3a", 1.4))
    k.add(path("M20 70 C14 82 16 106 24 118 L44 118 C48 104 46 80 36 70 C34 58 40 52 48 52 L80 46 L50 50 "
               "C38 48 26 54 20 70 Z", "#6a7a8a"),
          ellipse(180, 128, 10, 5, "#4a3a2a"), circle(188, 124, 3, "#1a5a3a"),
          ellipse(222, 130, 10, 5, "#4a3a2a"), circle(230, 126, 3, "#1a5a3a"),
          path("M218 38 C228 28 240 30 246 36 L240 40 C236 36 228 36 222 42 Z", "#2a2a2a"), circle(244, 34, 3, "#ffffff"),
          rect(246, 14, 40, 16, INK), text(266, 23.5, "PLACE DECAL HERE", 2.6, "#ffffff", "700", SANS))
    head(k, "#f4f4f4", x=152, stroke=INK, sw=1.6, family=SERIF, weight="700")
    number(k)
    k.tag("Forever Wild", 138, 15, INK, SERIF, "700", 0.4, style="italic", x=150, stroke="#ffffff", sw=.6)
    k.add(heart(18, 128, .55, "#ffffff"))


@al("Alabama A&M University")
def alabama_am(k):
    k.face = "#ffffff"
    maroon = "#6b1a22"
    k.add(rect(6, 8, 288, 34, maroon, rx=4), path("M90 42 C110 32 190 32 210 42 Z", "#ffffff"),
          rect(244, 14, 40, 16, INK), text(264, 23.5, "PLACE DECAL HERE", 2.6, "#ffffff", "700", SANS),
          heart(70, 14, .45, "#ffffff"), rect(6, 116, 288, 30, maroon, rx=3))
    head(k, "#ffffff", x=152)
    # the stacked A-A-M monogram becomes plain serif letters in maroon
    k.add(text(34, 84, "A", 40, maroon, "700", OLDSERIF), text(34, 80, "A", 13, maroon, "700", OLDSERIF),
          text(34, 100, "M", 18, maroon, "700", OLDSERIF),
          line(18, 62, 50, 62, maroon, 1.4), line(18, 100, 50, 100, maroon, 1.4),
          text(34, 108, "www.aamu.edu", 5.6, maroon, "700", OLDSERIF))
    number(k)
    k.tag("ALABAMA A&M", 132, 13, "#ffffff", OLDSERIF, "400", 1, x=150)
    k.tag("UNIVERSITY", 142, 6, "#ffffff", OLDSERIF, "400", 2.4, x=150)


@al("Jacksonville State University")
def jax_state(k):
    k.face = "#ffffff"
    red = "#c8401a"
    k.add(rect(10, 8, 280, 26, INK, rx=3), heart(66, 12, .4, "#ffffff"), rect(10, 116, 280, 26, red, rx=4))
    head(k, "#ffffff", x=154)
    k.add(text(34, 66, "JAX", 18, red, "900", BLOCK, style="italic", stroke=INK, sw=1),
          text(34, 86, "STATE", 18, red, "900", BLOCK, style="italic", stroke=INK, sw=1),
          text(34, 92, "Jacksonville State University", 3, INK, "700", SANS, style="italic"))
    number(k)
    k.tag("THE FRIENDLIEST CAMPUS IN THE SOUTH", 133, 9.6, "#ffffff", SANS, "600", 0.6, x=150)


@al("Alabama State University")
def alabama_state(k):
    k.face = "#ffffff"
    gold, black = "#b8962a", INK
    hexes = ""
    for cx, cy in ((22, 20), (62, 20), (42, 54), (230, 20), (270, 20), (250, 54), (140, 120), (180, 140), (220, 120), (260, 140)):
        hexes += poly([(cx + 18 * math.cos(math.radians(a)), cy + 18 * math.sin(math.radians(a))) for a in range(0, 360, 60)],
                      "none", stroke="#c8c8c8", sw=.8)
    k.add(hexes)
    # the campus cupola, drawn generically
    k.add(rect(8, 104, 60, 46, "#a88a3a"), rect(14, 72, 48, 34, "#c8a84a"),
          "".join(rect(18 + i * 10, 78, 5, 26, black) for i in range(4)),
          path("M10 72 C14 52 62 52 66 72 Z", "#b8962a"), rect(36, 44, 4, 12, black), circle(38, 42, 2, black),
          rect(8, 104, 60, 4, black))
    head(k, black, x=154)
    k.add(text(154, 41, "STATE UNIVERSITY", 9, black, "700", OLDSERIF, ls=1.4))
    number(k)
    k.add(text(112, 142, "ASU", 18, gold, "900", SANS, stroke=black, sw=1),
          g(sh.bee("#f2c230", black, "#e8e8e8"), 252, 118, 1.2))


@al("UAB")
def uab(k):
    k.face = "#ffffff"
    green, gold = "#1e6b52", "#f4c300"
    k.add(rect(10, 6, 280, 32, green, rx=4), rect(10, 38, 280, 2.4, "#e8902a"),
          rect(10, 114, 280, 2.4, "#e8902a"), rect(10, 117, 280, 26, green, rx=4))
    head(k, "#f2f2f2")
    # the dragon mark becomes a generic green dragon head over plain UAB lettering
    k.add(path("M12 70 C14 56 28 50 40 54 L56 58 L48 64 L58 68 L44 70 C40 76 30 78 22 76 Z", green, stroke=INK, sw=1),
          circle(34, 60, 2, gold), path("M56 62 C62 58 70 62 72 58 C70 66 64 68 58 66 Z", "#e8602a"),
          rect(12, 80, 46, 16, gold, rx=3, stroke=green, sw=1.4), text(35, 93, "UAB", 14, green, "900", SANS))
    number(k)
    k.tag("GO BLAZERS!", 136, 16, "#ffffff", SANS, "800", 0.6, x=150)
    k.add(heart(268, 124, .65, "#ffffff"))
