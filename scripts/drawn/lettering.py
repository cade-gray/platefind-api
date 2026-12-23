"""Lettering set to a measured width, so a line lands where the real plate
prints it whatever fonts the viewer has."""

from kit import SANS, text

# Helvetica Bold advance widths, thousandths of an em
_W = dict(zip("ABCDEFGHIJKLMNOPQRSTUVWXYZ", (722, 722, 722, 722, 667, 611, 778, 722, 278, 556, 722, 611, 833, 722, 778, 667, 778, 722,
                                             667, 611, 722, 667, 944, 667, 667, 611)))
_W.update(zip("abcdefghijklmnopqrstuvwxyz", (556, 611, 556, 611, 556, 333, 611, 611, 278, 278, 556, 278, 889, 611, 611, 611, 611, 389,
                                             556, 333, 611, 556, 778, 556, 556, 500)))
_W.update({" ": 278, ".": 278, ",": 278, "'": 238, "’": 238, "-": 333, "&": 722, "!": 333, "/": 278, "#": 556, "“": 500, "”": 500, "·": 278})


def width(body, size):
    """The line's natural width in Helvetica Bold."""
    return sum(_W.get(c, 556) for c in body) * size / 1000


def lab(x, y, body, size, fill, w=None, family=SANS, weight="700", anchor="middle", style=None, ls=None, stroke=None, sw=None,
        rotate=None, opacity=None, stretch=None):
    """A line of lettering `w` units wide, or `stretch` times its natural width."""
    if stretch:
        w = width(body, size) * stretch
    t = text(x, y, body, size, fill, weight, family, anchor, ls, style, None, opacity, stroke, sw, None, rotate)
    if w:
        t = t.replace("<text ", f'<text textLength="{w:.1f}" lengthAdjust="spacingAndGlyphs" ', 1)
    return t
