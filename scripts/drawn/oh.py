"""Ohio specialty plates, drawn against the BMV's own plate images
(bmv.ohio.gov plate gallery and the OPlates ordering site, Dec 2026); the
reference images are in reference-images/ohio/.

Every plate shares the "Birthplace of Aviation" sheet: blue fading to white in a
red rule, the 1903 flyer towing a red banner past the state's outline, a navy
serial of three letters and three digits, an emblem at the left and a line of
lettering along the bottom. This module holds the frame and oh(); the plates
are in oh_military.py, oh_college.py, oh_schools.py, oh_orgs.py, oh_causes.py
and oh_nature.py. The bottom line's place and colour come from oh_layout.py, which
was measured off the references, so a plate only has to give its picture and
its lettering."""

import dies
from build_plate_svgs import STATE_SHAPES
from kit import SANS, circle, drawn, g, path, rect
from lettering import lab
from oh_layout import LAYOUT

OH = "Ohio"
NAVY = "#283c82"
RED = "#c8202e"
WHITE = "#ffffff"
INK = "#1d1a1b"
HOLES = ((60.4, 11.4), (239.6, 11.4), (60.4, 137), (239.6, 137))
FRAME = "M9 2.6H291Q297.4 2.6 297.4 9V141Q297.4 147.4 291 147.4H9Q2.6 147.4 2.6 141V9Q2.6 2.6 9 2.6Z"


def state(cx, cy, h, fill, w=None, **kw):
    """Ohio's outline h tall (and w wide, if given), centred."""
    bw, bh, d = STATE_SHAPES[OH]
    s = h / bh
    sx = w / bw if w else s
    return g(path(d, fill, **kw), round(cx - bw * sx / 2, 2), round(cy - bh * s / 2, 2), round(sx, 4), round(s, 4))


def flyer(c="#26356e"):
    """The 1903 Wright Flyer heading up and left, 34 wide and 18 tall from its top left."""
    out = path("M0 5.4L4.6 3.2L6 4.6L1.4 7ZM.8 9.6L6 7.4L6.6 9L2 11.4Z", c) + path("M2.4 6L3.6 10.2M4.8 4.6L5.8 8.4M5.4 7.6L14 9.4M5 9.4L13.4 12", "none", stroke=c, sw=.6)
    out += path("M13.6 5.4L32.6 0L34 1.6L16 8ZM11.8 14L31.4 7.8L32.6 10L13.4 17.4Z", c) + path("M16 7.4L15.4 14M20 6L19.2 12.8M24.4 4.6L23.6 11.4M28.6 3L27.8 10M32 1.8L31.2 8.8M17 7L22.6 11.6M25 4.6L29 9.4", "none", stroke=c, sw=.55)
    return out + path("M14 11.6L24 8.4L25 10.4L15.4 13.6Z", c) + path("M27 12L33 11.4M27.4 13.4L33 13.2M32.4 9.6V14.6", "none", stroke=c, sw=.8)


def sheet(k, face=None, art="", logo=True, holes=True):
    """The shared base: sky, red rule, flyer, banner and the state's name in its outline."""
    k.face = "#fdfdfd"
    k.add(path(FRAME, face or k.lin([(0, "#3f77c6"), (.1, "#6892d4"), (.3, "#b3c6e9"), (.52, "#f3f6fc"), (.6, "#ffffff"), (1, "#ffffff")])))
    if art:
        cid = k.id("sheet")
        k.defs.append(f'<clipPath id="{cid}"><path d="{FRAME}"/></clipPath>')
        k.add(f'<g clip-path="url(#{cid})">{art}</g>')
    k.add(path(FRAME, "none", stroke=RED, sw=1.7))
    if logo:
        r, dk = "#b32c3a", "#7a1c28"
        k.add(path("M118 33.4L133 29.4L133 32.4L120 34.8Z", r) + path("M166 24C176 20 184 18 196 17.4L197.6 24.6C188 24 178 26 166 29.4Z", r) + path("M197.6 24.6L193 19.6L194.6 28.4C204 26 214 25.4 224 26.4L231.6 27.4L228 21L230.4 15C220 17.4 208 17.6 196 20.6Z", r) + path("M193 19.6L196 17.4L197.6 24.6Z", dk))
        k.add(lab(181.4, 24.2, "Birthplace", 5, WHITE, 25, SANS, "700", rotate=-7), lab(212.6, 24.4, "of Aviation", 5, WHITE, 30, SANS, "700", rotate=-3))
        k.add(g(flyer(), 84.4, 18.6), state(149.4, 24.8, 36.6, WHITE, 35.6, stroke=RED, sw=1.1))
        o = "#3a3a40"
        n = path("M135.4 17C135.4 12.4 142.2 12.4 142.2 17V28C142.2 32.8 135.4 32.8 135.4 28ZM155.6 17C155.6 12.4 162.4 12.4 162.4 17V28C162.4 32.8 155.6 32.8 155.6 28Z", "none", stroke=o, sw=1.9) + path("M145 13V32M145 21.6C146.4 18.2 149.4 18.6 149.4 21.4V32M152.6 19V32", "none", stroke=o, sw=1.8) + rect(151.7, 14, 1.8, 2.4, o)
        k.add(n)
    if holes:
        k.over("".join(circle(x, y, 3.7, "#fbfbfb", stroke="#c9ccd2", sw=.6) for x, y in HOLES))


def serial(k, right=287.6, chars=None, fill=NAVY, left=None, n=(3, 3)):
    chars = chars or dies.letters(k.slug, n[0]) + ("5" if (d := k.number(n[1]))[0] == "0" else d[0]) + d[1:]
    x0 = left if left is not None else right - 203.6
    pitch = (right - x0 - 26.6) / (len(chars) - 1)
    k.over(dies.run(chars, x0, 45.8, 26.6, 70.6, 8.2, pitch, fill))


def into(body, native, target, stretch=False):
    """A shared drawing whose bounding box is `native` (left, top, right, bottom), scaled into the
    `target` box of the emblem grid and centred there."""
    a, b, c, d = native
    x0, y0, x1, y1 = target
    sx, sy = (x1 - x0) / (c - a), (y1 - y0) / (d - b)
    if not stretch:
        sx = sy = min(sx, sy)
    return g(body, round((x0 + x1) / 2 - (a + c) / 2 * sx, 2), round((y0 + y1) / 2 - (b + d) / 2 * sy, 2), round(sx, 4), round(sy, 4))


def words(body, x0, x1, base, size, fill, family=SANS, weight="700", style=None, **kw):
    return lab(round((x0 + x1) / 2, 2), base, body, size, fill, round(x1 - x0, 2), family, weight, style=style, **kw)


def cap(body, x0, x1, base, size, fill, family=SANS, weight="800", style=None, **kw):
    """A line of lettering in the emblem, from x0 to x1 on the emblem grid."""
    return lab(round((x0 + x1) / 2, 1), base, body, size, fill, round(x1 - x0, 1), family, weight, style=style, **kw)


def oh(design, tag=None, fill=None, family=SANS, weight="700", style=None, x=None, base=None, size=None, second=None, face=None, chars=None, back=None, extra=None, left=None):
    """Register a plate. The decorated function returns its emblem, drawn on the emblem grid: 200
    wide and 223 tall, covering the plate from (4, 24) to (92, 122). `tag` is the bottom line, set
    where the reference has it and in its colour; x=(left, right), base, size and fill override
    that. `second` adds a line (text, left, right, baseline, size[, colour]); `extra(k)` returns
    anything drawn over the plate."""
    t, n = LAYOUT[design]

    def deco(fn):
        @drawn(OH, design)
        def paint(k):
            sheet(k, face(k) if callable(face) else face, back(k) if callable(back) else back or "")
            art = fn(k) if fn.__code__.co_argcount else fn()
            if art:
                k.add(g(art, 4, 24, .44))
            serial(k, n or 287.6, chars(k) if callable(chars) else chars, left=left)
            if tag:
                x0, x1 = x or (t[0], t[1])
                b = base or min(t[3], 143.4)
                k.over(words(tag, x0, x1, b, size or round(max(8.6, min(18.5, (b - t[2] + .4) / .72)), 1), fill or t[4], family, weight, style))
            if second:
                body, x0, x1, b, s = second[:5]
                k.over(words(body, x0, x1, b, s, second[5] if len(second) > 5 else fill or t[4], family, weight, style))
            if extra:
                k.over(extra(k))
        return paint
    return deco


def mark(body, x0, x1, base, size, fill, edge, ew=5, family="Rockwell,'Roboto Slab',Georgia,serif", weight="900", **kw):
    """Outlined block lettering in the emblem: the outline is set behind the letters."""
    return cap(body, x0, x1, base, size, edge, family, weight, stroke=edge, sw=ew, **kw) + cap(body, x0, x1, base, size, fill, family, weight, **kw)


def still(art):
    """An emblem that is already drawn, as the function oh() decorates."""
    return lambda: art
