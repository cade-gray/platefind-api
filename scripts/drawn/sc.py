"""South Carolina specialty plates, drawn against the SCDMV plate gallery
(dmv.sc.gov/vehicle-owners/registration/plate-gallery, Dec 2026), in the
gallery's alphabetical order. Nearly every plate shares one frame: a white
face, a barcode strip and a blue rule along the top edge, the plate's name in
black Times capitals or title case, a red rule under it, the sponsor's emblem
in a square at the left, the plate class letters stacked in front of a tall
black serial, "South Carolina" in black Times along the bottom and a "Place
Year Sticker Here" box at the bottom right. Medal plates add a small red,
white and blue honour flag at the top right.

This module holds the frame, the shared shapes and the state's own designs
(250th anniversary, In God We Trust, Keep It Beautiful, Blackout). The other
plates are tables in `sc_military.py`, `sc_college.py` and `sc_orgs.py`.

Emblems and logos are never traced: they become lettering in the sponsor's
colours, a ring seal, a shield or a generic shape; real people become
anonymous figures."""

import math

from kit import OLDSERIF, SANS, circle, drawn, ellipse, g, line, path, poly, rect, star, text

SC = "South Carolina"
INK = "#141414"
WHITE = "#ffffff"
RED = "#d42a2a"
BLUE = "#2a62b0"
NAVY = "#1f2f6b"
GOLD = "#c9a23a"
SCBLUE = "#1f4f9a"


def sc(design):
    return drawn(SC, design)


# ------------------------------------------------------------------ shared shapes

def palmetto(x, y, s=1.0, c=SCBLUE):
    """The palmetto of the state flag, 30 wide and 50 tall, top-left at (x, y)."""
    fronds = ""
    for a in (-80, -55, -30, -8, 12, 35, 60, 85, 110, 135, 160, 190, 215, 245):
        r = math.radians(a - 90)
        ex, ey = 15 + 15 * math.cos(r), 14 + 13 * math.sin(r)
        fronds += path(f"M15 14 Q{(15 + ex) / 2 + 2} {(14 + ey) / 2 - 3} {ex:.1f} {ey:.1f} Q{(15 + ex) / 2 - 2} {(14 + ey) / 2 + 3} 15 14 Z", c)
    trunk = path("M13.4 14 C12.6 28 12.4 40 11 50 L19 50 C17.6 40 17.4 28 16.6 14 Z", c)
    return g(fronds + trunk, x, y, s)


def crescent(cx, cy, r, c=SCBLUE, field=WHITE):
    """The crescent of the state flag, horns up and right."""
    return circle(cx, cy, r, c) + circle(cx + r * .42, cy - r * .32, r * .86, field)


def sc_flag(x, y, w, h, field=SCBLUE, mark=WHITE):
    return (rect(x, y, w, h, field) + crescent(x + w * .2, y + h * .22, h * .13, mark, field) +
            palmetto(x + w / 2 - h * .21, y + h * .14, h * .0145, mark))


def us_flag(x, y, w, h, wave=0.0):
    """The U.S. flag; wave bends the stripes into a gentle S."""
    if not wave:
        out = rect(x, y, w, h, WHITE) + "".join(rect(x, y + i * h / 13, w, h / 13 + .15, "#c8202e") for i in range(0, 13, 2))
        out += rect(x, y, w * .4, h * 7 / 13, "#1f3a8a")
        out += "".join(circle(x + w * .4 * (i + .5) / 6, y + h * 7 / 13 * (j + .5) / 5, h * .018, WHITE) for i in range(6) for j in range(5))
        return out
    out = ""
    for i in range(13):
        y0 = y + i * h / 13
        c = "#c8202e" if i % 2 == 0 else WHITE
        out += path(f"M{x} {y0} C{x + w * .33} {y0 - wave} {x + w * .66} {y0 + wave} {x + w} {y0} L{x + w} {y0 + h / 13 + .2} "
                    f"C{x + w * .66} {y0 + h / 13 + wave} {x + w * .33} {y0 + h / 13 - wave} {x} {y0 + h / 13 + .2} Z", c)
    out += path(f"M{x} {y} C{x + w * .15} {y - wave * .7} {x + w * .3} {y - wave * .5} {x + w * .42} {y - wave * .2} L{x + w * .42} {y + h * .54} "
                f"C{x + w * .3} {y + h * .54 - wave * .5} {x + w * .15} {y + h * .54 - wave * .7} {x} {y + h * .54} Z", "#1f3a8a")
    out += "".join(circle(x + w * .42 * (i + .5) / 6, y + h * .54 * (j + .5) / 5 - wave * .5, h * .018, WHITE) for i in range(6) for j in range(5))
    return out


def sc_map(x, y, w, fill, stroke=None, sw=None):
    """South Carolina's outline, `w` wide (about 0.8w tall), top-left at (x, y)."""
    pts = [(0, 18), (8, 10), (20, 6), (34, 2), (44, 0), (46, 4), (56, 4), (64, 10), (76, 10), (100, 28), (94, 40),
           (86, 52), (76, 62), (68, 72), (62, 80), (54, 76), (48, 66), (40, 54), (32, 44), (22, 36), (12, 28), (4, 24)]
    s = w / 100
    return poly([(x + px * s, y + py * s) for px, py in pts], fill, stroke=stroke, sw=sw)


def seal(cx, cy, r, ring, field=WHITE, inner=None, mark="", band=None, edge=None):
    """A ring seal: outer ring with a dotted band where its lettering runs, a
    field and a mark. `band` lays a second, lighter ring under the dots."""
    out = circle(cx, cy, r, ring, stroke=edge, sw=r * .05 if edge else None)
    if band:
        out += circle(cx, cy, r * .9, band)
    out += circle(cx, cy, r * .72, field)
    dot = field if not band else ring
    out += "".join(circle(cx + r * .86 * math.cos(a / 10), cy + r * .86 * math.sin(a / 10), r * .03, dot) for a in range(0, 63, 3))
    if inner:
        out += circle(cx, cy, r * .5, inner)
    return out + mark


def shield(x, y, w, h, fill, stroke=None, sw=1.6):
    return path(f"M{x} {y} L{x + w} {y} L{x + w} {y + h * .55} C{x + w} {y + h * .82} {x + w * .7} {y + h * .94} {x + w / 2} {y + h} "
                f"C{x + w * .3} {y + h * .94} {x} {y + h * .82} {x} {y + h * .55} Z", fill, stroke=stroke, sw=sw)


def mono(x, y, body, size, fill, family=OLDSERIF, weight="900", **kw):
    return text(x, y, body, size, fill, weight, family, **kw)


def honour(x=261, y=9):
    """The small shield at the top right of medal plates: a blue chief with a
    white palmetto over red and white pales."""
    out = rect(x, y, 20, 20, WHITE, stroke="#8a8a8a", sw=.4) + "".join(rect(x + 1.2 + i * 3.6, y + 8, 1.8, 12, "#c8202e") for i in range(5))
    out += rect(x, y, 20, 8, "#1f3a8a") + palmetto(x + 7.6, y + .8, .16, WHITE)
    out += path(f"M{x - .5} {y + 15} L{x - .5} {y + 20.5} L{x + 5} {y + 20.5} C{x + 2} {y + 19} {x} {y + 17} {x - .5} {y + 15} Z", WHITE)
    out += path(f"M{x + 20.5} {y + 15} L{x + 20.5} {y + 20.5} L{x + 15} {y + 20.5} C{x + 18} {y + 19} {x + 20} {y + 17} {x + 20.5} {y + 15} Z", WHITE)
    return out


def panel(fill, x=9, y=40, w=71, h=70):
    return rect(x, y, w, h, fill)


# ------------------------------------------------------------------ the frame

def barcode():
    out = ""
    x = 10.0
    for i in range(64):
        w = .45 if (i * 7) % 5 else .9
        out += rect(round(x, 2), 2.2, w, 4, INK)
        x += 1.3
    return out


def frame(k, head, hs=15, hfill=INK, hfamily=OLDSERIF, hweight="700", hstyle=None, flag=False, lines=True, sticker=True):
    k.add(barcode())
    if lines:
        k.add(rect(10, 6.6, 280, 1.8, BLUE), path("M289 6.6 C292 6.6 293 8 293 10 L291.4 10 C291.4 8.8 290.8 8.4 289 8.4 Z", BLUE),
              rect(4, 33, 292, 1.8, RED))
    if flag:
        k.add(honour())
    if head:
        fit = 236 if flag else 270
        if isinstance(head, tuple):
            size = hs if hs != 15 else 9.6
            for i, line_ in enumerate(head):
                k.add(text(150, 18.5 + i * 9.4, line_, size, hfill, hweight, hfamily, ls=.2, fit=fit - 20, style=hstyle))
        else:
            k.add(text(150, 27, head, hs, hfill, hweight, hfamily, ls=.3, fit=fit, style=hstyle))
    if sticker:
        k.add(rect(249, 116, 38, 24, WHITE, rx=2.5, stroke="#2a2a2a", sw=.8),
              text(268, 123.6, "Place", 4.3, INK), text(268, 128.6, "Year Sticker", 4.3, INK), text(268, 133.6, "Here", 4.3, INK))
    k.add(rect(141, 145, 18, 1.2, "#6a6a6a"))


def serial(k, chars, cx=None, fill=INK, stack=None, right=None, sx=.52):
    """The plate class letters stacked in front of (or behind) a tall black serial."""
    n = len(chars)
    if cx is None:
        if right:
            cx = 158
        elif stack and len(stack) == 3:
            cx = 205
        elif n >= 5:
            cx = 291 - n * 16.5
        else:
            cx = 212 if n == 4 else 205
    k.serial(cx, 106, 80, fill, chars=chars, sx=sx, family=SANS, ls=10)
    letters = stack or right
    if letters:
        x = 98 if not right else 262
        if len(letters) == 3:
            x = 103 if not right else 266
            k.over(*(text(x, 63.5 + i * 21.5, ch, 27, fill, "700", SANS, sx=.95) for i, ch in enumerate(letters)))
        elif len(letters) == 2:
            k.over(*(text(x, 72 + i * 34, ch, 40, fill, "700", SANS, sx=1) for i, ch in enumerate(letters)))
        else:
            k.over(text(x, 90, letters, 40, fill, "700", SANS, sx=.9))


def plate(design, head, art="", stack=None, n=5, chars=None, *, flag=False, hs=15, hfill=INK, hfamily=OLDSERIF, hweight="700",
          hstyle=None, under="", over="", face="#ffffff", lines=True, right=None, cx=None, fill=INK, bottom=INK, sx=.52, pre=""):
    """Register one plate on the shared frame. `art` sits in the emblem square
    (x 9-80, y 40-110); `under` is painted before the frame, `over` after the serial.
    The serial is `chars`, or `pre` and `n` stable digits."""
    def draw(k):
        k.face = face(k) if callable(face) else face
        if under:
            k.add(under(k) if callable(under) else under)
        frame(k, head, hs, hfill, hfamily, hweight, hstyle, flag, lines)
        if art:
            k.add(art(k) if callable(art) else art)
        serial(k, chars or pre + k.number(n), cx, fill, stack, right, sx)
        k.tag("South Carolina", 134.5, 23, bottom, OLDSERIF, "700", 0, fit=None)
        if over:
            k.over(over(k) if callable(over) else over)
    draw.__name__ = "sc_" + "".join(c for c in design.lower() if c.isalnum())
    return sc(design)(draw)


# ------------------------------------------------------------------ the state's own designs

def liberty_flag():
    """The Moultrie flag panel of the 250th plate: a blue field with the white
    crescent and LIBERTY, a soldier raising it over a red and white ground."""
    return (rect(9, 41, 66, 64, "#d8282a") + rect(9, 41, 66, 26, WHITE) +
            path("M14 45 L70 45 L72 78 C60 74 40 82 22 76 L14 78 Z", "#2a4aa8") +
            crescent(30, 52, 5, WHITE, "#2a4aa8") +
            path("M20 70 C30 64 46 64 58 70 L56 76 C46 70 32 70 22 76 Z", WHITE) + text(39, 73, "LIBERTY", 6.4, "#2a4aa8", "800", SANS, rotate=-6) +
            "".join(star(x, 44, 2, WHITE) for x in (16, 30, 44, 58)) +
            line(64, 44, 54, 104, "#4a3a2a", 1.4) +
            circle(52, 82, 3, "#e8c4a0") + path("M48 86 L56 86 L58 98 L54 104 L50 104 L48 98 Z", "#1f2a5a") + path("M50 104 L48 110 M54 104 L56 110", "none", stroke=INK, sw=2))


plate("250 Year Anniversary Revolutionary War specialty", "250 Year Anniversary Revolutionary War", liberty_flag(), "RW", hs=11.5)

plate("In God We Trust", "IN GOD WE TRUST", g(line(4, 0, 12, 70, "#a8742a", 1.6) + us_flag(6, 2, 30, 20, 3) + sc_flag(9, 28, 30, 20), 16, 40),
      chars="AA1001", cx=186, hs=18, hfamily=OLDSERIF, hweight="400")


def flowers():
    out = ""
    for x, y, c in ((26, 58, "#f2d21e"), (44, 50, "#f2d21e"), (38, 68, "#ffffff"), (56, 62, "#f2d21e"), (20, 74, "#f2d21e"), (50, 78, "#d8282a")):
        for a in range(0, 360, 36):
            out += ellipse(x + 5 * math.cos(math.radians(a)), y + 5 * math.sin(math.radians(a)), 3.6, 1.6, c, rotate=a)
            out += ellipse(x + 5 * math.cos(math.radians(a)), y + 5 * math.sin(math.radians(a)), 3.6, 1.6, "none", rotate=a)
        out += circle(x, y, 2.4, "#3a2a1a")
    stems = "".join(line(36, 104, x, y, "#2a7a3a", 1.4) for x, y in ((26, 62), (44, 56), (38, 72), (56, 66), (20, 78), (50, 82)))
    leaves = "".join(path(f"M{x} {y} C{x - 6} {y - 4} {x - 8} {y + 2} {x} {y + 4} Z", "#2a7a3a") for x, y in ((32, 92), (42, 86), (28, 84)))
    return stems + leaves + out + path("M20 46 C30 44 38 50 40 58", "none", stroke="#d8282a", sw=3) + path("M14 70 C18 60 26 58 32 60", "none", stroke="#d8282a", sw=3)


plate("Keep South Carolina Beautiful", "Keep It Beautiful", flowers(), pre="E")


@sc("Blackout")
def sc_blackout(k):
    k.face = "#0e0e0e"
    k.add(barcode(), rect(249, 116, 38, 24, "#0e0e0e", rx=2.5, stroke=WHITE, sw=.8),
          text(268, 123.6, "Place", 4.3, WHITE), text(268, 128.6, "Year Sticker", 4.3, WHITE), text(268, 133.6, "Here", 4.3, WHITE))
    k.serial(150, 102, 72, WHITE, chars=k.number(2, 4), sx=.5, family=SANS, ls=6)
    k.tag("South Carolina", 134.5, 23, WHITE, OLDSERIF, "700", 0, fit=None)


# ------------------------------------------------------------------ figures shared by the tables

def eagle(c=GOLD, edge=None):
    """A generic eagle with spread wings, 60 wide and 40 tall, head left."""
    wing = "M30 18 C22 6 10 2 0 4 C6 8 4 12 10 14 C4 16 6 20 12 20 C8 24 12 26 18 24 L28 26 Z"
    return (path(wing, c, stroke=edge, sw=.6) + g(path(wing, c, stroke=edge, sw=.6), 60, 0, -1, 1) +
            ellipse(30, 26, 6, 10, c) + circle(28, 14, 4.2, c) + path("M25 13 L20 15 L25 16 Z", c) +
            path("M24 34 L30 40 L36 34 Z", c))


def minuteman(c=INK):
    """A generic minuteman with a musket, 26 wide and 60 tall, facing left."""
    return (circle(13, 6, 4.4, c) + path("M6 4 L20 4 L18 1 L8 1 Z", c) +
            path("M8 12 L18 12 L20 30 L18 30 L19 44 L22 60 L17 60 L14 44 L12 60 L7 60 L8 44 L7 30 Z", c) +
            line(3, 60, 15, 2, c, 1.8) + path("M18 14 L24 24 L22 26 L16 18 Z", c))


def saluter(c=INK):
    """A soldier's head and shoulders, saluting, 40 wide and 44 tall, facing left."""
    return (path("M10 44 C10 32 14 26 22 24 L30 24 C36 26 40 32 40 44 Z", c) + circle(24, 14, 8, c) +
            path("M14 8 C16 2 30 0 34 8 L34 10 L14 10 Z", c) + path("M30 26 L14 14 L10 16 L12 20 L26 32 Z", c))


def kneeler(c=INK):
    """A soldier kneeling with his rifle upright, 44 wide and 50 tall, facing right."""
    return (circle(22, 8, 5, c) + path("M16 6 C18 0 28 0 28 6 Z", c) + path("M15 14 L28 14 L30 30 L40 34 L42 50 L36 50 L34 38 L22 36 L12 50 L4 50 L14 32 Z", c) +
            line(38, 6, 38, 48, c, 2.2) + path("M27 16 L38 24 L36 27 L26 22 Z", c))


def ribbon_medal(stripes, pendant="disc", metal=GOLD, x=10.5, y=40, s=1.5):
    """A medal on its ribbon down the left edge, as on the medal plates: ribbon
    x 10-49, y 40-85, pendant centred at (30, 112.5) with radius 22.5."""
    from shapes import medal
    return medal(x, y, stripes, pendant, metal, s)
