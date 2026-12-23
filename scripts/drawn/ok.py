"""Oklahoma specialty plates, drawn against Service Oklahoma's Specialty Plates
Catalog (updated October 16, 2026). This module holds the frame every Oklahoma
module shares; ok_general.py, ok_interest.py, ok_clubs.py, ok_more.py, ok_parks.py,
ok_nascar.py, ok_medals.py, ok_service.py and ok_college.py hold the plates, and
ok_art.py the emblems several of them use.

The frame: a white margin round an inset, round-cornered panel; OKLAHOMA across
the top in heavy round capitals, the K's leg sweeping under the L; MONTH and
YEAR sticker boxes in the top corners; four bolt holes; a serial in tall, heavy
dies, either in one run, split round an emblem, or with two or three small
letters stacked beside it; and the plate's name between the lower holes."""

import dies
from kit import SANS, circle, drawn, g, path, rect
from lettering import lab

OK = "Oklahoma"
INK = "#17161a"
PX0, PY0, PX1, PY1 = 7.4, 7.6, 292.6, 142.6
HUMAN = "'Gill Sans','Myriad Pro','Lucida Grande','Helvetica Neue',Arial,sans-serif"
GARAMOND = "Garamond,'Adobe Garamond Pro','Hoefler Text','Times New Roman',serif"


def ok(design):
    return drawn(OK, design)


# --------------------------------------------------------------- wordmark

def _o(cx):
    return (f"M{cx - 55} 58A55 60 0 1 0 {cx + 55} 58A55 60 0 1 0 {cx - 55} 58Z"
            f"M{cx - 32} 58A32 35 0 1 1 {cx + 32} 58A32 35 0 1 1 {cx - 32} 58Z")


def _a(x):
    return (f"M{x - 3} 0H{x + 3}L{x + 52} 116H{x + 29}L{x + 20} 97H{x - 20}L{x - 29} 116H{x - 52}Z"
            f"M{x} 46L{x - 13} 77H{x + 13}Z")


WORDMARK = (_o(55) + "M122 2H142V52L182 2H205L168 55L224 138H202L142 62V115H122Z" + "M224 2H244V95H290L282 115H224Z" + _a(349)
            + "M412 2H433V50H478V2H498V115H478V74H433V115H412Z" + _o(565)
            + "M641 0H645L680 66L720 0H724L736 116H714L707 56L680 97L654 56L646 116H623Z" + _a(799))
WORD_W = 853


def word(x, y, w, fill, stroke=None, sw=1):
    """OKLAHOMA with its left edge at x, capitals' top at y, w wide."""
    s = round(w / WORD_W, 4)
    out = ""
    if stroke:
        out = path(WORDMARK, stroke, stroke=stroke, sw=round(4 + 2 * sw / s, 1), join="round")
    return g(out + path(WORDMARK, fill, stroke=fill, sw=4, join="round"), x, y, s)


# --------------------------------------------------------------- the frame

def panel(k, fill="#ffffff", *art, edge="#b4b6bc", box=(PX0, PY0, PX1, PY1), rx=7, sw=.6):
    """The inset panel: a ground, then any art, clipped to its round corners."""
    x0, y0, x1, y1 = box
    w, h = round(x1 - x0, 1), round(y1 - y0, 1)
    cid = k.id("panel")
    k.defs.append(f'<clipPath id="{cid}"><rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="{rx}"/></clipPath>')
    k.face = "#fcfcfd"
    k.add(f'<g clip-path="url(#{cid})">' + rect(x0, y0, w, h, fill) + "".join(art) + "</g>")
    if edge:
        k.add(rect(x0, y0, w, h, "none", rx, stroke=edge, sw=sw))


def head(k, fill=INK, x0=77, x1=223, y=14, stroke=None, sw=1):
    k.over(word(x0, y, x1 - x0, fill, stroke, sw))


def stickers(k, fill=INK, ink="#ffffff", y=15.6, x0=20.6, x1=248.6, w=28, h=17, edge=None, words=("MONTH", "YEAR")):
    for x, t in ((x0, words[0]), (x1, words[1])):
        k.over(rect(x, y, w, h, fill, .8, stroke=edge, sw=.6 if edge else None))
        k.over(lab(x + w / 2, y + h * .43, t, 5.8, ink, w * .66, weight="500"),
               lab(x + w / 2, y + h * .82, "STICKER", 5.8, ink, w * .8, weight="500"))


def holes(k, c="#9a9ca2", y0=16.5, y1=130.5, x0=62.5, x1=234.5, fill="#ffffff"):
    k.over("".join(circle(x, y, 3.7, fill, stroke=c, sw=.6) for x in (x0, x1) for y in (y0, y1)))


def frame(k, ink=INK, fill="#ffffff", *art, sticker=None, sink="#ffffff", hole="#9a9ca2", edge="#b4b6bc", **hd):
    """Panel, header, sticker boxes and bolt holes."""
    panel(k, fill, *art, edge=edge)
    holes(k, hole)
    head(k, ink, **hd)
    stickers(k, sticker or ink, sink)


# --------------------------------------------------------------- the serial

def chars(k, n):
    """A sample serial n characters long; consonants only, so it spells nothing."""
    if n <= 3:
        return k.number(n)
    letters = {4: 1, 5: 2, 6: 3, 7: 3}[n]
    return dies.letters(k.slug, letters) + k.number(n - letters)


def num(k, x0, x1, n=6, y=52, h=62, fill=INK, s=None, body=None, edge=None, edge_w=1.2, ratio=.8):
    """The serial in one run between outer edges x0 and x1."""
    body = body or chars(k, n)
    pitch = (x1 - x0) / (len(body) - 1 + ratio)
    k.over(dies.fit(body, x0, x1, y, h, s or round(min(9.4, pitch * .28), 1), fill, ratio, edge=edge, edge_w=edge_w))


def split(k, a=(17, 110), b=(187, 281), y=52, h=62, fill=INK, s=9, n=3, edge=None, m=None):
    """The serial in two halves either side of an emblem."""
    m = m or n
    k.over(dies.fit(dies.letters(k.slug, n), a[0], a[1], y, h, s, fill, .8, edge=edge),
           dies.fit(k.number(m), b[0], b[1], y, h, s, fill, .8, edge=edge))


def stack(k, x, body, y=52, h=62, w=12, fill=INK, s=3.4, gap=.12, edge=None):
    """Small letters one above another, the first's left edge at x."""
    n = len(body)
    hh = h / (n + (n - 1) * gap)
    for i, ch in enumerate(body):
        k.over(dies.run(ch, x + (w - s * 1.3) / 2 if ch == "I" else x, round(y + i * hh * (1 + gap), 2), s * 1.3 if ch == "I" else w,
                        round(hh, 2), s, 0, fill, edge=edge))


def tag(k, body, fill=INK, y=134, size=11, x0=80, x1=220, family=SANS, weight="700", style=None, stroke=None, sw=None):
    """A line of lettering from x0 to x1."""
    k.over(lab(round((x0 + x1) / 2, 1), y, body, size, fill, x1 - x0, family, weight, style=style, stroke=stroke, sw=sw))
