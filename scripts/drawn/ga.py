"""Georgia specialty plates, drawn against the Department of Revenue's plate
pages (mvd.dor.ga.gov/motor/plates/PlateDetails.aspx?PlateCode=<code>). This
module holds the frame every Georgia module shares; ga_military.py,
ga_college.py and ga_causes.py hold the plates.

The frame: a white margin round an inset, round-cornered panel that carries the
design; GEORGIA across the top in black Times capitals between two bolt holes; a
black serial of three letters and three digits in tall even-stroke dies, right
of the sponsor's picture; the cause or county along the bottom between two more
holes; and the PLACE DECAL HERE corner marks at the lower right."""

import dies
from kit import OLDSERIF, circle, drawn, path, rect
from lettering import lab

GA = "Georgia"
INK = "#1b1a1c"
# panel edges, in plate units
PX0, PY0, PX1, PY1 = 6.4, 6.4, 293.6, 143.6


def ga(design):
    return drawn(GA, design)


def panel(k, fill="#ffffff", *art, edge="#b9b9b9", rx=6.5):
    """The inset panel: a ground, then any art, clipped to its round corners."""
    cid = k.id("panel")
    if not any(cid in d for d in k.defs):
        k.defs.append(f'<clipPath id="{cid}"><rect x="{PX0}" y="{PY0}" width="{PX1 - PX0:.1f}" height="{PY1 - PY0:.1f}" rx="{rx}"/></clipPath>')
    k.face = "#fdfdfd"
    k.add(f'<g clip-path="url(#{cid})">' + rect(PX0, PY0, round(PX1 - PX0, 1), round(PY1 - PY0, 1), fill) + "".join(art) + "</g>")
    k.add(rect(PX0, PY0, round(PX1 - PX0, 1), round(PY1 - PY0, 1), "none", rx, stroke=edge, sw=.5))


def top(k, fill, h=30.6):
    """A colour band behind GEORGIA; use inside panel()."""
    return rect(PX0, PY0, 288, h, fill)


def bottom(k, fill, y=114, y1=144):
    return rect(PX0, y, 288, y1 - y, fill)


def holes(k, c="#8c8c8c", low=True):
    k.over("".join(circle(x, y, 3.6, "#ffffff", stroke=c, sw=.6) for x, y in ((62.5, 15.8), (236, 15.8)) + (((62.5, 132), (236, 132)) if low else ())))


def head(k, fill=INK, outline=None, y=33.4, w=159, x=151):
    if outline:
        k.over(lab(x, y, "GEORGIA", 35.4, fill, w, OLDSERIF, "400", stroke=outline, sw=1.8))
    k.over(lab(x, y, "GEORGIA", 35.4, fill, w, OLDSERIF, "400"))


def decal(k, c="#2a2a2a", box=None, y=0):
    """The corner marks and words of the PLACE DECAL HERE square."""
    if box:
        k.over(rect(251.5, 115 + y, 25, 21, box, 1))
    k.over(path(f"M253 {121 + y} L253 {118 + y} L256 {118 + y} M272 {118 + y} L275 {118 + y} L275 {121 + y} M253 {131.4 + y} L253 {134.4 + y} "
                f"L256 {134.4 + y} M272 {134.4 + y} L275 {134.4 + y} L275 {131.4 + y}", "none", stroke=c, sw=.7))
    k.over("".join(lab(264, 123.8 + i * 3.4 + y, t, 3.4, c, 8, weight="500") for i, t in enumerate(("Place", "Decal", "Here"))))


def number(k, x0=76.2, x1=287.4, y=43.2, h=66, fill=INK, chars=None, s=7.3, edge=None):
    """The serial between outer edges x0 and x1."""
    k.over(dies.fit(chars or dies.letters(k.slug) + k.number(3), x0, x1, y, h, s, fill, edge=edge))


def split_number(k, fill=INK):
    """Three letters and three digits either side of a medal."""
    k.over(dies.fit(dies.letters(k.slug), 26, 130, 43.2, 66, 7.3, fill), dies.fit(k.number(3), 170.4, 273.6, 43.2, 66, 7.3, fill))


def county(k, name="CHATTAHOOCHEE", fill=INK, x0=87, x1=211, y=120, h=12, box=None):
    """A county name in small plate dies, as Georgia prints it."""
    if box:
        k.over(rect(x0 - 8, y - 4.4, x1 - x0 + 16, h + 8.8, box, 2.4))
    k.over(dies.fit(name, x0, x1, y, h, 1.7, fill, .66))


def finish(k, head_fill=INK, outline=None, hole="#8c8c8c", mark="#2a2a2a", box=None, serial=True, low=True, **num):
    """The parts every plate shares, drawn over its panel."""
    if serial:
        number(k, **num)
    head(k, head_fill, outline)
    holes(k, hole, low)
    if mark:
        decal(k, mark, box)
