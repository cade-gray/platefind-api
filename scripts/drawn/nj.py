"""New Jersey specialty plates, drawn against the NJ Motor Vehicle Commission's
own plate images (nj.gov/mvc/vehicles/, Dec 2026); the reference images are in
reference-images/new-jersey/.

Every plate shares one sheet: a buff-to-cream panel in a white margin, "New
Jersey" in a heavy old-style face, four bolt holes and a small bar code. The
series prefix is two small letters stacked in front of (or behind) four dies.

This module holds the frame. nj_dedicated.py has the dedicated plates with full
artwork, nj_sports.py the teams and NASCAR, nj_orgs.py the organization,
military, volunteer and professional plates. Emblems shared with other states
come from clubs.py, insignia.py, medals.py, honors.py, greek.py and badges.py."""

import dies
from build_plate_svgs import STATE_SHAPES
from kit import SANS, circle, drawn, g, path, rect
from lettering import lab

NJ = "New Jersey"
INK = "#231f20"
WHITE = "#ffffff"
BUFF = "#fdf0a0"
TOP, LOW = "#fee75e", "#fff8d2"
GOTHIC = "'Franklin Gothic Demi','Franklin Gothic Medium','Helvetica Neue',Arial,sans-serif"

_E = ("M{0} 17.8 C{1} 17.8 {2} 20.4 {2} 23 C{2} 23.9 {3} 24.3 {4} 24.3 L{5} 24.3 C{5} 27.6 {6} 29.7 {7} 29.7 C{8} 29.7 {9} 29.1 {10} 28.4 C{2} 28 {11} 28.6 {2} 29.2 "
      "C{4} 31 {12} 32.1 {13} 32.1 C{14} 32.1 {15} 29.2 {15} 25.3 C{15} 20.8 {14} 17.8 {0} 17.8 Z M{16} 19 C{17} 19.1 {5} 21 {5} 23 L{18} 23 C{19} 23 {20} 22.8 {21} 22.2 C{22} 20.2 {23} 18.9 {16} 19 Z")


def _e(dx):
    v = (107.2, 111.2, 114, 113.6, 112.8, 104.4, 106.6, 109.4, 111.2, 112.4, 113.4, 114.3, 110.4, 107.6, 103, 100.2, 106.6, 105.2, 109.2, 109.6, 109.8, 109.7, 109.5, 108.3)
    return _E.format(*(f"{x + dx:.1f}" for x in v))


# New Jersey as printed: cap line y=10.3, baseline 31.9
NAME = " ".join((
    "M76 10.3 L82.6 10.4 C83 10.4 83.3 10.8 83.6 11 L95.4 23.6 C95.8 24 96.1 23.7 96.1 23.2 L96.1 14.6 C96 12.9 94.6 12.2 93 11.5 C92.2 11.1 92.3 10.1 93.2 10.2 C95.8 10.5 97.6 10.5 99.8 10.2 "
    "C101 10.1 101.1 11.1 100.2 11.7 C98.8 12.7 97.9 13.6 97.9 15.4 L97.9 31.2 C97.9 31.9 97.1 32 96.7 31.6 L81.3 15.9 C80.8 15.3 80.5 15.4 80.5 16 L80.5 27.4 C80.5 29.6 81.6 30.3 83.6 30.6 "
    "C84.6 30.8 84.4 31.9 83.5 31.8 C81 31.6 79 31.6 77 31.8 C75.8 31.9 75.5 31 76.4 30.5 C78 29.6 78.7 28.6 78.7 26.6 L78.7 14 C78.7 12.6 77.6 11.8 76 11.4 C75.4 11.2 75.4 10.3 76 10.3 Z",
    _e(0),
    "M114 18 C116.5 18.4 118.8 18.4 121 18.1 C121.8 18 121.7 18.9 121.1 19.2 C120.1 19.7 119.8 20.2 120.2 21.2 L122.3 26.5 C122.5 26.9 122.8 26.9 123 26.5 L125.2 22.6 C124.8 21.2 124.4 19.8 123.3 19.2 "
    "C122.6 18.8 122.8 18 123.5 18.1 C126 18.4 128 18.4 130.2 18.1 C131 18 131 18.9 130.4 19.2 C129.4 19.6 129 20.2 129.4 21.3 L131.6 26.2 C131.8 26.7 132.1 26.7 132.3 26.2 L134.7 21.2 "
    "C135.2 20 134.6 19.4 133.4 19.2 C132.6 19 132.7 18 133.4 18.1 C135 18.3 136.6 18.3 138 18.1 C138.8 18 138.6 18.9 138 19.3 C137 19.9 136.3 20.6 135.6 22 L130.7 31.7 C130.4 32.3 129.9 32.2 129.6 31.6 "
    "L126.2 24.4 C126 24 125.8 24.1 125.6 24.4 L121.2 31.6 C120.9 32.2 120.4 32.2 120.1 31.6 L115.6 21.4 C115.1 20.2 114.7 19.7 113.9 19.2 C113.3 18.8 113.4 18 114 18 Z",
    "M144.9 10.3 C148 10.7 151.2 10.7 154 10.3 C154.8 10.2 154.9 11.2 154.2 11.5 C152.6 12.1 152.2 12.8 152.2 14.4 L152.2 28 C152 33.6 148.6 37.2 144.4 37.2 C142.6 37.2 141.7 36.4 141.9 35.2 "
    "C142 33.8 142.4 32.7 142.8 32.3 C143.2 32 143.6 32.2 143.9 32.8 C144.6 34 145.6 34.8 146.5 34.7 C147.4 34.5 147.6 33.4 147.6 31.6 L147.6 14.4 C147.6 12.9 147 12.2 145 11.5 C144.2 11.2 144.2 10.2 144.9 10.3 Z",
    _e(53.95),
    "M169.6 19.7 C171.4 19.3 173.2 18.6 174.7 17.9 C175 17.7 175.2 17.9 175.2 18.2 L175.2 20.4 C176.4 18.8 177.4 17.8 178.8 17.8 C180 17.8 181 18.9 181.2 20.2 C180.8 21.4 180.2 22.4 179.6 22.7 "
    "C179 23 177.8 21.2 176.6 21.2 C175.4 21.3 175.2 22.4 175.2 24.2 L175.2 29 C175.2 30.2 175.8 30.5 177.2 30.7 C178 30.9 177.8 31.9 177 31.8 C174.6 31.5 172.4 31.5 170 31.8 C169.2 31.9 169 31.1 169.7 30.8 "
    "C170.8 30.3 171.1 29.9 171.1 28.6 L171.1 22.2 C171.1 20.9 170.7 20.5 169.6 20.4 C169.2 20.3 169.1 19.8 169.6 19.7 Z",
    "M191.3 18.9 L191.5 21.6 C191.4 22.2 190.9 22.2 190.5 21.6 C189.8 20.2 188.6 19 187 19 C185.8 19 185 19.7 185.2 20.6 C185.5 21.7 187 22 188.8 22.8 C191.2 23.8 192.6 25.2 192.6 27.4 C192.6 30.2 190.4 32.1 187.2 32.1 "
    "C185.2 32.1 184.2 31.6 183 31.7 C182.7 31.7 182.7 31.4 182.7 31 L182.6 27.6 C182.8 26.9 183.6 26.8 184 27.6 C184.4 29.4 185.2 30.9 187.2 30.9 C188.8 30.9 189.9 30 189.8 28.8 C189.7 27.4 188 27 186 26.2 "
    "C183.8 25.2 182.5 24 182.6 21.9 C182.7 19.3 184.8 17.8 187.6 17.8 C189 17.8 190 18 190.8 18.2 C191.2 18.3 191.3 18.5 191.3 18.9 Z",
    _e(94.2),
    "M208 18 C210.6 18.4 213 18.4 215.4 18.1 C216.2 18 216.2 18.9 215.6 19.2 C214.4 19.7 214 20.3 214.6 21.5 L217.4 26.2 C217.6 26.6 218 26.6 218.2 26.2 L220.1 21.4 C220.5 20 219.8 19.4 218.5 19.1 "
    "C217.8 18.9 217.9 18 218.6 18.1 C220.4 18.3 222.2 18.3 223.8 18.1 C224.6 18 224.4 18.9 223.9 19.2 C222.8 19.8 222.3 20.6 221.8 21.8 L214.8 36.4 C214.3 37.5 213.4 37.7 212.4 37.7 C211.6 37.7 211.4 37.2 211.8 36.8 "
    "L214.8 33.4 C215.4 32.6 215.6 32.2 215.2 31.4 L210 21.6 C209.3 20.3 208.7 19.7 207.9 19.2 C207.3 18.8 207.4 18 208 18 Z"))

PANEL = "M14.2 6.6H286.2Q292.6 6.6 292.6 13V136.8Q292.6 143.2 286.2 143.2H14.2Q7.8 143.2 7.8 136.8V13Q7.8 6.6 14.2 6.6Z"
HOLES = ((62.4, 15.6), (237.4, 15.6), (62.4, 134.4), (237.4, 134.4))


def clip(k, d, body):
    k._n += 1
    cid = k.id(f"c{k._n}")
    k.defs.append(f'<clipPath id="{cid}"><path d="{d}"/></clipPath>')
    return f'<g clip-path="url(#{cid})">{body}</g>'


def name(k, fill=INK, x=0, y=0, s=1):
    """The state's name; at s=1 it runs x 75.5-224.5."""
    k.over(g(path(NAME, fill), x, y, s))


def sheet(k, art="", paint=None, holes=True, edge="#6f6a52", code=True, top=TOP, low=LOW):
    """The panel, its artwork clipped to it, the bolt holes and the bar code."""
    k.face = "#fdfdfc"
    k.add(path(PANEL, paint or k.lin([(0, top), (1, low)])), clip(k, PANEL, art) if art else "", path(PANEL, "none", stroke=edge, sw=.45))
    if holes:
        k.over("".join(circle(x, y, 3.9, "#fbfaf4", stroke="#8f8a72", sw=.6) for x, y in HOLES))
    if code:
        k.over("".join(rect(round(246 + i * .92, 2), 144.6, (.5, .34, .62, .4)[i % 4], 3.2, INK) for i in range(41)))


def outline(cx, cy, h, fill=INK, **kw):
    """New Jersey's outline, h tall, centred."""
    bw, bh, d = STATE_SHAPES[NJ]
    s = h / bh
    return g(path(d, fill, **kw), round(cx - bw * s / 2, 2), round(cy - bh * s / 2, 2), round(s, 4))


Y, H, S = 42.6, 69, 7.8


def big(k, chars, x0, x1, fill=INK):
    k.over(dies.fit(chars, x0, x1, Y, H, S, fill, .795))


def small(k, two, x, fill=INK, w=21.4, y=Y):
    """The series prefix: two small dies, one over the other."""
    for i, ch in enumerate(two):
        narrow = ch in "I1"
        k.over(dies.run(ch, x, round(y + i * 37.7, 2), w, 31.3, 6.4 if not narrow else 6, w, fill))


def digits(k, n=4):
    d = k.number(n)
    return ("5" if d[0] == "0" else d[0]) + d[1:]


def tag(k, body, w=None, size=13.6, y=139, x=150, fill=INK, family=SANS, weight="700", style=None, **kw):
    k.over(lab(x, y, body, size, fill, w, family, weight, style=style, **kw))


def plate(design, two=None, body=None, w=None, side="L", art=None, at=(48.4, 79, 1), num=None, **kw):
    """Register a plate: the emblem from `art()` or `art(k)` at (x, y, scale), the prefix `two`
    before (side L) or after (R) four digits or beyond the emblem (F), the bottom line `body`, `w` wide."""
    def deco(fn):
        @drawn(NJ, design)
        def paint(k):
            sheet(k)
            pic = fn(k)
            if pic:
                k.add(g(pic, *at))
            name(k)
            n = num(k) if callable(num) else num or digits(k)
            if side == "R":
                big(k, n, 103.6, 246)
                small(k, two, 259.4)
            elif side == "F":
                small(k, two, 20.4)
                big(k, n, 136.4, 279.6)
            else:
                small(k, two, 102.4)
                big(k, n, 136.4, 279.6)
            if body:
                tag(k, body, w, **kw)
        return paint
    return deco(art) if art else deco
