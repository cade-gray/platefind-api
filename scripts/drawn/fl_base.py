"""Florida's shared pieces, drawn against the FLHSMV license plate brochure
(rev. Oct 2026): the state name, the bolt slots, the DECAL box, the embossed
number, and the plate's name along the bottom.

    @fl("Rollins College")
    def rollins(k):
        plate(k, "ROLLINS COLLEGE")        # plain white plate, five-character number
        k.add(...)                         # the picture, about x 8 to 108, y 34 to 122

A plate with its own background sets k.face and adds its scenery first, then
calls plate(k, ..., face=None). Split plates pass split=True and draw their
picture between x 118 and 182."""

import dies
from kit import SANS, drawn, rect
from lettering import lab

FL = "Florida"
PAPER = "#eceeea"
INK = "#141414"


def fl(design):
    return drawn(FL, design)


def slots(k, c="#ffffff", edge="#b9bdb8", opacity=.9, tops=(56, 240), bottoms=(54, 238)):
    """The four bolt slots."""
    for xs, y in ((tops, 12.5), (bottoms, 139.5)):
        for x in xs:
            k.add(rect(x - 7, y - 3, 14, 6, c, rx=2.8, opacity=opacity, stroke=edge, sw=.5))


def decal(k, fill="#26282a", ink="#c9ccca", word="DECAL", x=250, y=16, w=36, h=11.5):
    """The small DECAL box, top right."""
    k.add(rect(x, y, w, h, fill), lab(x + w / 2, y + h * .73, word, h * .6, ink, w * .62, SANS, "400"))


def name(k, fill=INK, body="FLORIDA", y=28.5, w=119, size=25, x=146, **kw):
    """FLORIDA across the top."""
    k.add(lab(x, y, body, size, fill, w, **kw))


def tag(k, body, fill=INK, y=142, size=13, w=None, x=145, **kw):
    """The line along the bottom, between the lower bolt slots by default."""
    from lettering import width
    if w is None:
        w = min(width(body, size) * .92, 166)
        size = min(size, size * w / width(body, size) * 1.12)
    k.over(lab(x, y, body, round(size, 2), fill, w, **kw))


def number(k, fill=INK, chars=None, x0=114, x1=281, y=43, h=74, s=8.6, split=False, ratio=.82, inner=None, edge=None, **kw):
    """The embossed number: three letters and two digits, or for split=True
    three characters each side of the middle."""
    if split:
        a, b = chars or (dies.letters(k.slug, 3), k.number(2) + dies.letters(k.slug + "/2", 1))
        k.over(dies.fit(a, 9, 112, y, h, s, fill, ratio, inner=inner, edge=edge, **kw),
               dies.fit(b, 188, 291, y, h, s, fill, ratio, inner=inner, edge=edge, **kw))
        return
    chars = chars or dies.letters(k.slug, 3) + k.number(2)
    k.over(dies.fit(chars, x0, x1, y, h, s, fill, ratio, inner=inner, edge=edge, **kw))


def plate(k, bottom=None, ink=INK, face=PAPER, head=None, num=None, line=None, split=False, slot="#ffffff", box="#26282a", boxink="#c9ccca",
          chars=None, **tagkw):
    """The whole Florida frame. head, num and line recolour the state name, the
    number and the bottom line; face=None keeps a background already set."""
    if face:
        k.face = face
    slots(k, slot)
    decal(k, box, boxink)
    name(k, head or ink)
    number(k, num or ink, chars, split=split)
    if bottom:
        tag(k, bottom, line or ink, **tagkw)
