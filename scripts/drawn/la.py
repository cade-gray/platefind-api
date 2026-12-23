"""Louisiana specialty plates, drawn against the Office of Motor Vehicles'
Special Plates Viewer (expresslane.dps.louisiana.gov/SpecialPlatesPublic/
SpecialPlatesViewer.aspx). This module holds the frame and the state's own
emblems; la_military, la_college, la_orgs, la_special, la_more and la_schools
hold the plates.

The frame, from R.S. 47:463's uniform plate: a white plate with a navy rim,
"Louisiana" in red brush script across the top between two bolt slots, the
plate's two- or three-letter code stacked in tall capitals before a serial in
heavy, rounded navy dies, the sponsor's emblem at the left, its words along the
bottom, and the sticker square with its red dash at the bottom right.

Serial convention: the references print 0000 (or 000, 00000). We print a
stable sample of the same length from k.number(n), digits only, after the
plate's own letter code, which is part of the design."""

import dies
from kit import OLDSERIF, SANS, H, W, circle, drawn, g, path, rect
from lettering import lab

LA = "Louisiana"
NAVY = "#1b2360"
RED = "#c01f2c"
FACE = "#f2f4f8"
INK = "#1b1b1f"


def la(design):
    return drawn(LA, design)


# ---------------------------------------------------------------- the frame

# The state's brush lettering, stroke by stroke, in plate units.
_SCRIPT = ("M87.6 10.2 C84.6 18.6 81.2 27 78.2 32.4 M87.4 10.2 L73.2 35.8 L81.6 32.4 C84 31.4 85.8 31 87.6 31.4 "
           "C90 32.4 93.2 29.6 95.2 25.4 C96.8 22 97 19.4 95.4 17.6 C91.8 17.6 87.4 23.6 86.8 28.2 C86.6 30.2 87.2 31.4 88.6 31.4 M96.2 15.8 L95.6 18.4 L107.4 16.8 "
           "C104.6 21.6 101.8 27.4 101 31.4 C104.4 30 109.6 24.4 113.8 19.4 C112 23.6 110.4 28 109.8 31.6 C113.8 30 119.8 24.6 124.4 19.4 "
           "C122.6 23.6 120.6 28.2 120.4 31.6 C127.4 29.4 135 21 141 15.8 C138.8 18.6 139 21.2 140 23.6 C141.2 27 139 30.6 133 31 "
           "M133 31 C140 28.6 144.6 23.4 149.2 18.2 C147.2 22.4 145.4 27.2 145.2 31 C150.6 29.6 158 21.6 166.6 17.2 "
           "M166.6 17.2 C160.8 17.8 153.4 25.4 152.6 29.8 C152.8 33.2 158.4 28.8 166.6 17.4 C165.4 22 164 27.4 163.8 31.4 "
           "C168 27.4 174.6 21 179.8 17.4 C177.8 21.6 176 27 175.4 31 C178.6 26.6 182.6 21.6 187.4 18 C187 22.6 187.2 27 188.6 30.8 "
           "C194 27.6 200.4 19 208.6 16 M208.6 16 C202.6 17.2 194.6 24.4 194.2 29.2 C194.8 32.8 201.6 27 208.6 16.4 C207 21.4 205.2 27 204.4 31.2 L224 29.2 "
           "M126 13.6 L128 11.6 M146.2 11.6 L148.4 9.8")


def script(k, fill=RED, x=None, y=None, s=1, sw=3.3, edge=None, esw=1.4):
    """"Louisiana" in the state's brush lettering; x is its middle, y its baseline."""
    dx = 0 if x is None else x - 148.6 * s
    dy = 0 if y is None else y - 32.6 * s
    if edge:
        k.over(g(path(_SCRIPT, "none", stroke=edge, sw=sw + 2 * esw, join="round", cap="round"), dx, dy, s))
    k.over(g(path(_SCRIPT, "none", stroke=fill, sw=sw, join="round", cap="round"), dx, dy, s))


def caps(k, fill=NAVY, x=150, y=31, size=23, w=112, family=OLDSERIF, weight="700", body="LOUISIANA", **kw):
    """The capitals LOUISIANA of the older college and school plates."""
    k.over(lab(x, y, body, size, fill, w, family, weight, **kw))


def slots(k, fill="#fdfdfe", edge="#a9adb8", top=14, low=135, x0=59.6, x1=238.4, bottom=True):
    """The four bolt slots."""
    spots = [(x0, top), (x1, top)] + ([(x0, low), (x1, low)] if bottom else [])
    k.over("".join(rect(x - 6.4, y - 2.9, 12.8, 5.8, fill, 2.9, stroke=edge, sw=.6) for x, y in spots))


def rim(k, c=NAVY, sw=2.2, inset=2.6):
    k.add(rect(inset, inset, W - 2 * inset, H - 2 * inset, "none", 9, stroke=c, sw=sw))


def sticker(k, x=250, y=113.4, w=40, h=28, dash="#c4161e", edge="#c9cdd6", fill="none"):
    """The registration sticker square with its red dash."""
    k.over(rect(x, y, w, h, fill, 1.4, stroke=edge, sw=.7), rect(x + 12.4, y + 14.4, 12.6, 6, dash))


def num(k, n, x0, x1=None, y=44, h=64, fill=NAVY, s=8.7, chars=None, light=None, shine=None):
    """The serial in heavy rounded dies between outer edges x0 and x1. A pale
    lower edge and a thin sheen give the pressed metal look."""
    chars = chars or k.number(n)
    m = len(chars)
    x1 = x1 if x1 is not None else x0 + 38.6 * (m - 1) + 29.4
    ratio = .765 if m < 5 else .8
    a = dict(y=y, h=h, s=s, ratio=ratio)
    dark = fill.lower() in ("#ffffff", "#f6f6f8", "#f4f4f6")
    light = light or ("#000000" if dark else "#ffffff")
    k.over(f'<g opacity="{.35 if dark else .9}">' + dies.fit(chars, x0 + .9, x1 + .9, a["y"] + 1, h, s, light, ratio) + "</g>",
           dies.fit(chars, x0, x1, y, h, s, fill, ratio),
           f'<g opacity="{.3 if dark else .22}">' + dies.fit(chars, x0 - .5, x1 - .5, y - .5, h, s, "none", ratio, inner=shine or ("#8a8f9c" if dark else "#ffffff"),
                                                            inner_w=1.1) + "</g>")


def code(k, letters, x=80, w=26, top=44, bottom=116, fill=NAVY, weight="700", gap=5, family=SANS):
    """The plate's letter code stacked between top and bottom, centred on x."""
    n = len(letters)
    cap = (bottom - top - gap * (n - 1)) / n
    for i, c in enumerate(letters):
        lw = w * {"I": .3, "W": 1.18, "M": 1.1, "J": .8, "F": .88, "E": .92, "L": .86}.get(c, 1)
        k.over(lab(x, round(top + cap * (i + 1) + gap * i, 2), c, round(cap / .716, 1), fill, lw, family, weight))


def words(k, body, w=145, size=20, y=141, x=150, fill=NAVY, family=SANS, weight="700", **kw):
    """The line along the bottom, w wide."""
    k.over(lab(x, y, body, size, fill, w, family, weight, **kw))


def plain(k, face=FACE, head=RED, edge=NAVY, mark=True, hole=True):
    """The white uniform plate: face, rim, script, bolt slots, sticker."""
    k.face = face
    if edge:
        rim(k, edge)
    if head:
        script(k, head)
    if hole:
        slots(k)
    if mark:
        sticker(k)


# ------------------------------------------------------- the state's emblems

_BOOT = ("M0 0 L23.8 .2 L23.4 1.2 L24.4 4 L25.2 6 L26 7 L23.8 8.6 L22.6 10.6 L21.2 13.4 L21 15.8 L20.2 18.8 L34.3 18.8 L33.4 21.6 L35 24 "
         "L35.8 26.2 L37 27.6 L37.4 29.4 L35.4 30.8 L37 32.6 L40 35.4 L39.4 37.2 L37 37.8 L36.2 35.4 L33.8 34.6 L31.4 36 L30 36.6 L25 36.8 "
         "L22 34.4 L22.6 32.6 L18 32.6 L15.4 31.8 L13.8 32.4 L6.8 30.2 L1.6 31 L2.8 27.2 L2.4 24.8 L4 19.6 L3.8 17 L1.8 13.2 L0 9.4 Z")


def boot(x, y, s=1, fill="#ffffff", stroke=NAVY, sw=1.2, body=""):
    """Louisiana's outline, 40 wide and 38 tall at s=1, from its top left."""
    return g(path(_BOOT, fill, stroke=stroke, sw=round(sw / s, 2), join="round") + body, x, y, s)


def pelican(c=NAVY, paper="#ffffff", beak=None, nest=None):
    """The state's brown pelican tearing her breast to feed three chicks in the
    nest; about 100 wide and 92 tall round the origin."""
    beak, nest = beak or c, nest or c
    wing = ("M4 -2 C8 -22 22 -42 44 -46 C52 -44 48 -36 44 -32 C50 -32 50 -24 43 -20 C48 -18 45 -10 38 -8 C41 -4 36 4 30 4 C28 12 18 18 8 16 Z")
    ln = "M10 -2 C18 -16 30 -30 44 -34 M11 5 C20 -6 32 -16 43 -20 M13 11 C22 4 30 -2 37 -7"
    w = path(wing, paper, stroke=c, sw=2, join="round") + path(ln, "none", stroke=c, sw=1.8)
    out = w + g(w, s=-1, sy=1)
    out += path("M-14 0 C-16 16 -10 28 0 30 C10 28 16 16 14 0 C10 -8 -10 -8 -14 0 Z", paper, stroke=c, sw=2)
    out += path("M-7 8 C-5 11 -3 11 -1 8 M2 8 C4 11 6 11 8 8 M-5 16 C-3 19 -1 19 1 16", "none", stroke=c, sw=1.4)
    # neck, bowed head and long bill to the breast
    out += path("M8 -2 C12 -14 0 -20 4 -32 C6 -40 -2 -46 -9 -42 C-14 -39 -14 -32 -11 -29 L-7 6 L-3 -26 C-2 -20 -8 -12 -6 -2 Z", paper, stroke=c, sw=2, join="round")
    out += path("M-12 -31 L-7 6 L-3 -28 Z", beak, stroke=c, sw=1) + circle(-6, -36, 1.9, c)
    # chicks and nest
    for x, f in ((-22, 1), (0, 1), (22, -1)):
        out += g(path("M-5 14 C-6 4 -5 -4 1 -5 C6 -5 6 1 4 4 L5 14 Z", paper, stroke=c, sw=1.8) + path("M0 -5 L-5 -12 L3 -7 Z", beak, stroke=c, sw=.8) +
                 circle(1, -1, 1.1, c), x, 26, f, sy=1)
    return out + path("M-40 34 C-20 42 20 42 40 34 C36 48 20 54 0 54 C-20 54 -36 48 -40 34 Z", nest, stroke=c, sw=1.6) + \
        path("M-34 40 L-14 48 M-20 40 L4 50 M-2 41 L20 48 M14 41 L30 44", "none", stroke=paper, sw=1.3)


def state_seal(cx, cy, r, ink=NAVY, paper="#ffffff"):
    """The state seal: the pelican in a lettered ring."""
    from insignia import arc_text
    out = circle(0, 0, 97, paper, stroke=ink, sw=6) + circle(0, 0, 62, "none", stroke=ink, sw=4)
    out += arc_text("STATE OF LOUISIANA", 72, 0, 21, ink, span=196) + arc_text("CONFIDENCE", 72, 180, 15, ink, span=74, inside=True)
    return g(out + g(pelican(ink, paper), 0, -3, 1.02), cx, cy, round(r / 100, 4))


def fleur(cx, cy, h=50, fill="#c9a24a", edge=None, sw=1.2, band=None):
    """A fleur-de-lis h tall, centred on (cx, cy)."""
    petal = "M0 -50 C10 -36 18 -26 15 -10 C13 0 8 6 7 14 L-7 14 C-8 6 -13 0 -15 -10 C-18 -26 -10 -36 0 -50 Z"
    side = ("M9 14 C10 -4 18 -20 32 -20 C44 -20 48 -8 42 1 C38 7 29 7 27 1 C33 1 35 -4 32 -8 C26 -10 20 2 20 14 Z")
    foot = "M-7 21 L7 21 C7 32 12 38 18 42 C12 45 6 42 0 50 C-6 42 -12 45 -18 42 C-12 38 -7 32 -7 21 Z"
    k = dict(stroke=edge, sw=sw * 100 / h, join="round") if edge else {}
    out = path(side, fill, **k) + g(path(side, fill, **k), s=-1, sy=1) + path(petal, fill, **k) + path(foot, fill, **k)
    out += rect(-22, 12, 44, 10, band or fill, 3, **{a: b for a, b in k.items() if a != "join"})
    return g(out, cx, cy, round(h / 100, 4))


def state_flag(x, y, w=30, h=19, blue="#24408e"):
    """The state flag: the white pelican and nest over a scroll on blue."""
    return rect(x, y, w, h, blue) + g(pelican("#24408e", "#ffffff", "#e8c24a", "#c9a24a"), x + w / 2, y + h * .43, round(h / 150, 4)) + \
        path(f"M{x + w * .28:.1f} {y + h * .82:.1f} C{x + w * .4:.1f} {y + h * .76:.1f} {x + w * .6:.1f} {y + h * .9:.1f} {x + w * .72:.1f} {y + h * .82:.1f}", "none",
             stroke="#ffffff", sw=round(h * .07, 2))
