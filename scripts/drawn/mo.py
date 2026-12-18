"""Missouri specialty plates, drawn against the Missouri Department of Revenue's
own images: the "Preview Specialty Plates" widget on
dor.mo.gov/motor-vehicle/plates/personalized-specialty.html (images under
/motor-vehicle/plates/images/, Dec 2026) and, for Don't Tread on Me, the
DOR's plates4u reservation app. The roster is the DOR's List of Specialty
Plates (SpecialtyPlateChart.pdf, totals as of Dec 3, 2026).

Almost every Missouri specialty plate shares one frame: a white (or tinted)
panel inside a thin grey rounded border, "Missouri" in heavy italic sans
across the top between two bolt holes, "JUL" (the month) at the bottom left,
the plate's line between the two lower bolt holes and "YEAR TAB HERE" turned
on its side at the bottom right. The sponsor's emblem sits at the left and
the tall, narrow serial runs to its right. Military plates fade from pink at
the top through white to light blue.

This module holds the frame and helpers, and the state, cause and sports
plates. Military plates are in `mo_military.py`, colleges in `mo_college.py`
and organizations in `mo_orgs.py`.

Logos and emblems are never traced: they become lettering in the sponsor's
colours, a ring seal, a shield or a generic shape."""

import math

from kit import BLOCK, CONDENSED, OLDSERIF, SANS, SCRIPT, SERIF, circle, drawn, ellipse, g, line, path, poly, rect, star, text
import shapes as sh

MO = "Missouri"
WHITE = "#ffffff"
INK = "#141414"
NAVY = "#23286c"   # the "darkblue" dies
BLUE = "#2539bb"   # the "blue" dies
HEADBLUE = "#2a4f8c"
RED = "#c8202e"
GOLD = "#c9a23a"
GREY = "#8a8a8a"
# serial die colours, as the DOR's preview widget names them
DIES = {"blue": BLUE, "black": "#101010", "darkblue": NAVY, "purple": "#320169", "babyblue": "#7cd5d6"}

# the military fade: pink at the top, white across the middle, light blue below
RWB = [(0, "#f9b6ad"), (.27, "#fdd9d2"), (.5, "#fdf8f8"), (.53, "#eef4fc"), (.75, "#c6dff5"), (1, "#97c5e9")]
RWB2 = [(0, "#f9b6ad"), (.27, "#fdd9d2"), (.48, "#fdfcfd"), (.55, "#e0eef9"), (.75, "#a6d0ef"), (1, "#5fb3e2")]


def mo(design):
    return drawn(MO, design)


# ------------------------------------------------------------------ shared shapes

MO_PTS = [(0, 0), (54, 0), (56, 6), (62, 10), (60, 18), (66, 24), (72, 30), (78, 30), (80, 38), (84, 44), (90, 50),
          (92, 56), (90, 62), (94, 68), (98, 72), (100, 78), (96, 84), (94, 90), (86, 92), (84, 86), (40, 86),
          (40, 22), (34, 16), (30, 12), (24, 8), (22, 2)]


def mo_map(x, y, w, fill, stroke=None, sw=None):
    """Missouri's outline (the river notch at the top left, the bootheel at the bottom right),
    `w` wide and 0.92w tall, top-left at (x, y)."""
    s = w / 100
    pts = [(5, 0), (60, 0), (63, 6), (68, 12), (66, 20), (74, 28), (82, 32), (86, 42), (92, 50), (94, 58),
           (98, 64), (100, 74), (96, 80), (90, 84), (88, 92), (78, 92), (78, 86), (14, 86), (14, 30), (8, 22), (6, 12)]
    return poly([(x + px * s, y + py * s) for px, py in pts], fill, stroke=stroke, sw=sw)


def us_flag(x, y, w, h, wave=0):
    out = rect(x, y, w, h, WHITE) + "".join(rect(x, y + i * h / 13, w, h / 13 + .15, "#c8202e") for i in range(0, 13, 2))
    out += rect(x, y, w * .4, h * 7 / 13, "#1f3a8a")
    out += "".join(circle(x + w * .4 * (i + .5) / 5, y + h * 7 / 13 * (j + .5) / 4, h * .022, WHITE) for i in range(5) for j in range(4))
    return out


def seal(cx, cy, r, ring, field=WHITE, mark="", edge=None, dots=None, inner=None):
    """A ring seal: a coloured band (where the real seal's lettering runs) around a field.
    `dots` stands in for the band's lettering; `mark` is drawn on top."""
    out = circle(cx, cy, r, ring, stroke=edge, sw=r * .07 if edge else None)
    out += circle(cx, cy, r * .7, field, stroke=inner, sw=r * .04 if inner else None)
    if dots:
        out += "".join(circle(cx + r * .85 * math.cos(a / 10), cy + r * .85 * math.sin(a / 10), r * .035, dots)
                       for a in range(0, 63, 3))
    return out + mark


def shield(x, y, w, h, fill, stroke=None, sw=1.4):
    return path(f"M{x} {y} L{x + w} {y} L{x + w} {y + h * .55} C{x + w} {y + h * .82} {x + w * .7} {y + h * .94} {x + w / 2} {y + h} "
                f"C{x + w * .3} {y + h * .94} {x} {y + h * .82} {x} {y + h * .55} Z", fill, stroke=stroke, sw=sw)


def eagle(c="#3a2a1a", head=WHITE, beak="#e8b02a"):
    """A spread eagle seen from the front, wings raised, in a 60x40 box."""
    pts = [(27, 15), (20, 8), (10, 3), (1, 1), (4, 6), (1, 9), (7, 11), (3, 15), (10, 16), (7, 20), (15, 20), (13, 24), (21, 23), (26, 25)]
    left = "M" + " L".join(f"{x} {y}" for x, y in pts) + " Z"
    right = "M" + " L".join(f"{60 - x} {y}" for x, y in pts) + " Z"
    return (path(left, c) + path(right, c) + ellipse(30, 22, 6, 9, c) + path("M25 29 L22 39 L30 36 L38 39 L35 29 Z", c) +
            path("M25 30 L23 34 M35 30 L37 34", "none", stroke=beak, sw=1.4) + ellipse(30, 11, 4.4, 5, head) +
            path("M29 12 L33 14 L29.6 16 Z", beak))


def medal_bar(x, y, w, h, stripes):
    """A ribbon bar: vertical stripes, `stripes` left to right."""
    bw = w / len(stripes)
    return "".join(rect(x + i * bw, y, bw + .2, h, c) for i, c in enumerate(stripes))


def ribbon(x, y, w, h, stripes, notch=True):
    """A hanging medal ribbon, stripes left to right, with a V notch at the bottom if `notch`."""
    out = medal_bar(x, y, w, h, stripes)
    if notch:
        out += path(f"M{x} {y + h} L{x + w / 2} {y + h - w * .25} L{x + w} {y + h} Z", "none")
    return out


def arc_text(cx, cy, r, body, size, fill, a0=-150, a1=-30, weight="700", family=SANS, bottom=False):
    """Letters set one by one along a circle's top arc (a0 to a1 degrees, -90 is straight up),
    or along its bottom arc reading left to right with `bottom`."""
    n = len(body)
    out = ""
    for i, ch in enumerate(body):
        a = a0 + (a1 - a0) * (i + .5) / n
        x, y = cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))
        rot = a + 90 if not bottom else a - 90
        out += text(round(x, 1), round(y, 1), ch, size, fill, weight, family, rotate=round(rot, 1))
    return out


def wreath(cx, cy, w, h, c="#8a8a8a", dark="#4a4a4a"):
    """An oval oak wreath (the combat badges), w x h centred at (cx, cy)."""
    out = ""
    for i in range(14):
        a = math.pi * (i / 13)
        for side in (-1, 1):
            x = cx + side * (w / 2) * math.cos(a) * .95
            y = cy + (h / 2) * math.sin(a) * .9
            out += ellipse(round(x, 1), round(y, 1), 3.4, 2, c, rotate=round(side * (90 - i * 12)))
    return out + path(f"M{cx - w * .45} {cy} C{cx - w * .45} {cy + h * .55} {cx + w * .45} {cy + h * .55} {cx + w * .45} {cy}",
                      "none", stroke=dark, sw=.8)


def disc(cx, cy, r, metal=GOLD, edge="#6a5418", mark=""):
    return circle(cx, cy, r, metal, stroke=edge, sw=.9) + circle(cx, cy, r * .68, "none", stroke=edge, sw=.7) + mark


def hung(x, y, stripes, pendant, w=24, h=28, metal=GOLD, r=13):
    """A medal on its ribbon at (x, y) top-left of the ribbon: ribbon w x h, pendant below.
    `pendant` is "disc", "star", a callable (cx, cy, r) -> svg, or svg drawn at (0, 0) scaled by r/13."""
    out = medal_bar(x, y, w, h, stripes)
    cx, cy = x + w / 2, y + h + r
    out += rect(cx - 1, y + h - 1, 2, 3, metal)
    if pendant == "disc":
        out += disc(cx, cy, r, metal)
    elif pendant == "star":
        out += star(cx, cy + 1, r * 1.15, metal, .45, stroke="#7a5a18", sw=.8) + star(cx, cy + 1, r * .45, "#f6e6a8")
    elif callable(pendant):
        out += pendant(cx, cy, r)
    else:
        out += g(pendant, cx, cy, r / 13)
    return out


# ------------------------------------------------------------------ frame

def holes(k, xs=(63, 238), ys=(17, 131), fill=WHITE, edge="#7a7a7a"):
    k.over(*(circle(x, y, 2.6, fill, stroke=edge, sw=.8) for x in xs for y in ys if y))


def year_tab(k, fill=BLUE, x=259):
    for i, word in enumerate(("YEAR", "TAB", "HERE")):
        k.over(text(x + i * 8, 126, word, 7, fill, "700", SANS, rotate=-90))


def jul(k, fill=NAVY, x=32, y=138, size=20):
    k.over(text(x, y, "JUL", size, fill, "400", SANS, sx=.9))


def head(k, fill=HEADBLUE, y=28, size=25, x=150, body="Missouri", sub=None, sub_fill=None, family=SANS, style="italic",
         weight="900", sx=.9, stroke=None, sw=None):
    k.add(text(x, y, body, size, fill, weight, family, style=style, sx=sx, stroke=stroke or fill, sw=sw or .5))
    if sub:
        k.add(text(x, y + 6, sub, 4.6, sub_fill or INK, "700", SANS, ls=.2))


def border(k, c="#9c9c9c", sw=1.1):
    k.over(rect(5, 5, 290, 140, "none", rx=9, stroke=c, sw=sw))


def plate(design, art="", tag=None, *, face=WHITE, hfill=HEADBLUE, hsub=None, hsize=25, die="blue", sfill=None,
          cx=182, chars=None, jfill=None, yfill=None, tfill=None, tsize=16.5, tfamily=SANS, tweight="700", tstyle=None,
          tls=.4, ty=137, tx=150, tfit=150, tsx=None, under="", over="", holes_on=True, hole_ys=(17, 131), bcolor="#9c9c9c",
          head_on=True, jul_on=True, tab_on=True, hstroke=None, zoom=None):
    """Register one plate on the shared frame.
    `face` is a colour or a list of vertical gradient stops; `under` is painted
    first (bands behind the header), `art` after the header, `over` above the
    serial. `die` names the serial's colour as the DOR widget does."""
    def draw(k):
        k.face = k.lin(face) if isinstance(face, list) else face
        if under:
            k.add(under(k) if callable(under) else under)
        if head_on:
            head(k, hfill, size=hsize, sub=hsub, stroke=hstroke)
        if art:
            a = art(k) if callable(art) else art
            if zoom:
                z, px, py = zoom
                a = g(a, round(px * (1 - z), 2), round(py * (1 - z), 2), z)
            k.add(a)
        k.serial(cx, 106, 74, sfill or DIES[die], chars=chars or k.number(3, 2), sx=.5, weight="400", ls=5)
        if tag:
            if callable(tag):
                k.over(tag(k))
            else:
                k.tag(tag, ty, tsize, tfill or DIES[die], tfamily, tweight, tls, tstyle, x=tx, fit=tfit, sx=tsx)
        if over:
            k.over(over(k) if callable(over) else over)
        if jul_on:
            jul(k, jfill or sfill or DIES[die])
        if tab_on:
            year_tab(k, yfill or jfill or sfill or DIES[die])
        if holes_on:
            holes(k, ys=hole_ys)
        border(k, bcolor)
    draw.__name__ = "mo_" + "".join(c for c in design.lower() if c.isalnum())
    return mo(design)(draw)


# ------------------------------------------------------------------ the bicentennial base

def waves(y0, n, c, step=2.6, sw=1.1, amp=3.2):
    return "".join(path(f"M-10 {y0 + i * step:.1f} q20 {-amp} 40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0", "none", stroke=c, sw=sw)
                   for i in range(n))


def state_seal(cx=150, cy=80, r=37, c="#c4c8cf"):
    """The Great Seal in faint grey, as a ring of lettering dots around a shield and two supporters."""
    out = circle(cx, cy, r, "none", stroke=c, sw=1.6) + circle(cx, cy, r * .72, "none", stroke=c, sw=1.1)
    out += "".join(circle(round(cx + r * .86 * math.cos(a / 12), 1), round(cy + r * .86 * math.sin(a / 12), 1), 1.1, c)
                   for a in range(0, 76, 2))
    out += shield(cx - 9, cy - 13, 18, 22, "none", stroke=c, sw=1.1) + circle(cx, cy - 4, 4, "none", stroke=c, sw=.9)
    out += ellipse(cx - 17, cy, 5, 10, "none") + path(f"M{cx - 22} {cy + 14} L{cx - 14} {cy - 10} M{cx + 22} {cy + 14} L{cx + 14} {cy - 10}",
                                                     "none", stroke=c, sw=2.4)
    out += rect(cx - 20, cy + 17, 40, 5, "none", stroke=c, sw=.9)
    return out


def bicentennial(design, left, right, sub="SHOW-ME STATE", mid=None, frame_edge=None):
    """The standard plate's base with a vehicle-class line: red waves along the top, "JUL" at the
    top left, MISSOURI over a subtitle, the grey state seal and blue waves along the bottom with
    the class's words either side."""
    def draw(k):
        k.face = WHITE
        k.add(waves(-1, 5, "#c8202e", 2.2, 1.2, 3.4), rect(0, 0, 300, 3, "#9a1a24"))
        k.add(waves(122, 7, "#2d3f9a", 2.5, 1.2, 3.4), rect(0, 141, 300, 9, "#2d3f9a"))
        k.add(state_seal())
        k.add(text(150, 24, "MISSOURI", 15, "#2d3f9a", "800", SANS, ls=.8, sx=.95),
              text(150, 31, sub, 6.4, "#2d3f9a", "800", SANS, ls=.3))
        k.over(text(31, 25, "JUL", 18, "#2d3f9a", "400", SANS, sx=.82))
        k.serial(150, 106, 74, "#2d3f9a", chars=k.number(3, 3), sx=.5, weight="400", ls=5)
        k.over(rect(50, 117, 60, 13, WHITE, opacity=.85), rect(178, 117, 66, 13, WHITE, opacity=.85))
        k.tag(left, 128, 13, "#2d3f9a", SANS, "700", .2, x=80, fit=56, sx=.8)
        k.tag(right, 128, 13, "#2d3f9a", SANS, "700", .2, x=210, fit=62, sx=.8)
        if mid:
            k.tag(mid, 126, 7.5, "#2d3f9a", SANS, "800", .4)
        year_tab(k, "#2d3f9a", 262)
        holes(k, ys=(17, 129), fill=WHITE)
        if frame_edge:
            k.over(rect(2, 2, 296, 146, "none", rx=10, stroke=frame_edge, sw=2.4))
    draw.__name__ = "mo_" + "".join(c for c in design.lower() if c.isalnum())
    return mo(design)(draw)


bicentennial("Amateur Radio", "AMATEUR", "RADIO")
bicentennial("Historic", "HIST", "VEHICLE")


# ------------------------------------------------------------------ state, cause, sports and zoo plates

def hand(c, rot=0, s=1.0):
    """A child's open handprint, palm and five fingers, about 30x36."""
    out = ellipse(15, 24, 10, 11, c)
    for x, y, a in ((4, 14, -30), (9, 6, -10), (16, 4, 0), (23, 6, 10), (29, 18, 40)):
        out += ellipse(x, y, 2.8, 6.5, c, rotate=a)
    return g(out, 0, 0, s, rotate=rot)


def cave_map():
    """Missouri in black with a yellow cave mouth opening on a figure and a bat."""
    return (mo_map(10, 40, 72, "#141414") + path("M22 52 C30 46 50 46 62 56 C70 66 66 84 56 92 L24 92 C20 80 18 64 22 52 Z", "#f6d84a") +
            path("M36 70 L40 70 L41 80 L44 92 L40 92 L38 82 L36 92 L32 92 L35 80 Z", "#141414") + circle(38, 67, 2.6, "#141414") +
            path("M52 64 L56 60 L58 63 L60 60 L64 64 L58 66 Z", "#141414"))


def zoo_animals():
    """Overlapping flat animals in bright colours: an elephant, a giraffe, a penguin, a kangaroo and a shark."""
    return (path("M30 32 L36 30 L38 60 L30 62 Z", "#f2b82a") + circle(34, 30, 4, "#f2b82a") +
            path("M4 56 C4 46 14 40 24 44 L30 48 L30 70 L22 70 L20 62 L12 66 C6 70 2 64 4 56 Z", "#6ac82a") +
            path("M44 40 C50 36 56 42 54 52 L56 66 L44 66 Z", "#2a9ab8") + path("M58 50 C64 44 70 50 66 60 L70 72 L56 72 Z", "#f2803a") +
            path("M6 76 C20 66 44 66 58 74 L66 70 L62 80 C44 88 20 86 6 76 Z", "#2a9ae8"))


def arch(x, y, w, h, c, sw=5):
    return path(f"M{x} {y + h} C{x + w * .08} {y + h * .2} {x + w * .3} {y} {x + w / 2} {y} C{x + w * .7} {y} {x + w * .92} {y + h * .2} {x + w} {y + h}",
                "none", stroke=c, sw=sw)


def shield66(cx, cy, s=1.0, fill=WHITE, ink=INK):
    """A U.S. Route 66 shield with MISSOURI across its top."""
    out = path(f"M{cx - 20 * s} {cy - 18 * s} C{cx - 12 * s} {cy - 22 * s} {cx - 6 * s} {cy - 14 * s} {cx} {cy - 20 * s} "
               f"C{cx + 6 * s} {cy - 14 * s} {cx + 12 * s} {cy - 22 * s} {cx + 20 * s} {cy - 18 * s} L{cx + 18 * s} {cy + 8 * s} "
               f"C{cx + 14 * s} {cy + 18 * s} {cx + 6 * s} {cy + 22 * s} {cx} {cy + 26 * s} C{cx - 6 * s} {cy + 22 * s} {cx - 14 * s} {cy + 18 * s} "
               f"{cx - 18 * s} {cy + 8 * s} Z", fill, stroke=ink, sw=2 * s)
    out += line(cx - 17 * s, cy - 8 * s, cx + 17 * s, cy - 8 * s, ink, 1.2 * s)
    out += text(cx, cy - 10 * s, "MISSOURI", 6.4 * s, ink, "900", SANS)
    out += text(cx - 6 * s, cy - 1 * s, "U", 6 * s, ink, "900", SANS) + text(cx + 6 * s, cy - 1 * s, "S", 6 * s, ink, "900", SANS)
    return out + text(cx, cy + 18 * s, "66", 19 * s, ink, "900", SANS)


plate("Back the Blue", mo_map(12, 36, 78, "#141414") + rect(18, 64, 60, 4, "#2a4ae8"),
      None,
      face="#ccffff", die="darkblue", hfill=INK, jfill=INK, yfill=INK, holes_on=False, bcolor="#ccffff",
      under=lambda k: rect(0, 0, 300, 150, k.rad([(0, WHITE), (.6, "#e8ffff"), (1, "#bfffff")], .55, .45, .75)),
      over=lambda k: rect(0, 125, 12, 3.6, "#1f3fe0") + rect(52, 125, 16, 3.6, "#1f3fe0") + rect(234, 125, 14, 3.6, "#1f3fe0") +
      rect(290, 125, 10, 3.6, "#1f3fe0") + rect(12, 116, 40, 24, WHITE) + rect(248, 116, 42, 24, WHITE) +
      text(104, 137, "BACK", 20, "#1f3fe0", "900", SANS, style="italic") + text(144, 137, "THE", 12, "#1f3fe0", "900", SANS, style="italic") +
      text(194, 137, "BLUE", 20, "#1f3fe0", "900", SANS, style="italic"))
plate("Be an Organ Donor", rect(12, 32, 66, 72, INK) + rect(15, 35, 60, 28, "#a8d0f0") + rect(15, 63, 60, 38, "#d8e8a8") +
      text(45, 56, "DONATE", 13, INK, "900", SANS) + path("M42 66 C46 60 52 64 48 68 C44 72 38 66 44 62", "none", stroke=INK, sw=1.6) +
      text(45, 98, "LIFE", 27, INK, "900", SANS),
      "BE AN ORGAN DONOR", tfill=INK, tfamily=CONDENSED, tsize=19, tsx=.85,
      face=[(0, WHITE), (.5, WHITE), (.7, "#ddf0fe"), (.85, "#b3dcf8"), (1, "#8ed0f2")], die="darkblue", hfill="#b8c890", hstroke="#6a7a4a",
      jfill=INK, bcolor="#2a2a2a")
def honeybee():
    """A honeybee seen from above, head up, wings spread, in a 70x80 box."""
    wings = (ellipse(20, 34, 16, 9, "#eef0f0", .85, rotate=-30) + ellipse(50, 34, 16, 9, "#eef0f0", .85, rotate=30) +
             ellipse(18, 44, 12, 6, "#e4e8e8", .85, rotate=-20) + ellipse(52, 44, 12, 6, "#e4e8e8", .85, rotate=20))
    legs = "".join(path(f"M35 {38 + i * 6} L{12 - i * 2} {44 + i * 10} M35 {38 + i * 6} L{58 + i * 2} {44 + i * 10}", "none", stroke="#3a2a1a", sw=1)
                   for i in range(3))
    body = (ellipse(35, 58, 12, 19, "#3a2a1a") + ellipse(35, 58, 11, 18, "#d8a84a") + "".join(rect(25, 50 + i * 7, 20, 3, "#3a2a1a") for i in range(3)) +
            ellipse(35, 36, 8, 8, "#8a6a3a") + circle(35, 24, 6, "#3a2a1a") +
            path("M32 20 C28 12 24 8 20 6 M38 20 C42 12 46 8 50 6", "none", stroke="#3a2a1a", sw=1))
    return legs + wings + body


plate("Bee Friendly", poly([(48, 32), (80, 50), (80, 90), (48, 108), (16, 90), (16, 50)], "none", stroke="#e8a82a", sw=3) +
      g(honeybee(), 12, 28, 1.0),
      lambda k: text(152, 135, "BEE FRIENDLY", 16, INK, "400", SANS, ls=.6) + g(sh.bee(), 82, 125, .5) + g(sh.bee(), 208, 125, .5),
      face=[(0, "#fac64e"), (.25, "#fcd787"), (.4, "#ffe9c2"), (.5, WHITE), (.6, "#ffeac3"), (.75, "#fcd789"), (1, "#f9c345")],
      die="black", hfill=INK, jfill=INK, holes_on=False)
plate("Breast Cancer Awareness", g(sh.ribbon_loop("#f0b0c8"), 18, 30, .5),
      "Breast Cancer Awareness", tfill=INK, tfamily=CONDENSED, tstyle="italic", tsize=17, tsx=.85,
      face=[(0, WHITE), (.45, WHITE), (.6, "#fbf0f6"), (.75, "#f1cee2"), (.88, "#ecb1cd"), (1, "#e69bc6")], die="black",
      hfill=INK, hsub="SHOW-ME STATE", jfill=INK, bcolor="#3a3a3a")
plate("Cars and Coffee", "",
      lambda k: text(150, 132, "CARSANDCOFFEE", 12, WHITE, "900", SANS, ls=.3) + text(150, 139, "FOUNDATION", 4.6, WHITE, "900", SANS, ls=.4),
      face="#231f20", die="black", sfill=WHITE, hfill=WHITE, jfill=WHITE, bcolor="#231f20", cx=150,
      over=lambda k: circle(67, 17, 2.2, WHITE) + circle(233, 17, 2.2, WHITE) + circle(67, 130, 2.2, WHITE) + circle(233, 130, 2.2, WHITE),
      holes_on=False)
plate("Cave State", cave_map(), "The Cave State", tfill="#1f6fd0", tfamily=BLOCK, tweight="400", tsize=20,
      face="#faca0e", die="black", hfill=INK, jfill=INK,
      under=lambda k: circle(52, 74, 44, k.rad([(0, "#f28a1e"), (1, "#faca0e", 0)], .5, .5, .5)))
plate("Children's Trust Fund", g(hand("#2a9a4a"), 8, 62, 1.15, rotate=-20) + g(hand("#2a9a4a"), 50, 40, 1.1, rotate=20),
      lambda k: text(150, 125, "CHILDREN'S TRUST FUND", 6.8, "#e8302a", "400", SANS, ls=.4) +
      text(110, 138, "Prevent", 13, "#e8302a", "400", SANS) + text(150, 138, "Child", 13, "#2a9ad8", "400", SANS) +
      text(185, 138, "Abuse", 13, "#e8302a", "400", SANS) + rect(206, 126, 10, 12, "#c8202e") + circle(212, 122, 4, "#f2c230"),
      die="black", hfill="#1a9a4a", jfill=INK)
plate("Choose Life", g(sh.child("#1f6fc0", "#1f6fc0"), 30, 60, 1.4) + g(sh.child("#1f6fc0", "#1f6fc0"), 54, 40, 1.9) +
      g(sh.teddy("#1f6fc0", "#1f6fc0", "#1f6fc0"), 10, 70, .26),
      "Choose Life", tfill="#e8306a", tfamily=BLOCK, tweight="400", tsize=21,
      face=[(0, "#ffd562"), (.3, "#ffdf8a"), (.55, "#ffeab1"), (.75, "#fef7e5"), (1, WHITE)], die="black", hfill="#1f6fc0", jfill=INK)
CHF = lambda: text(150, 132, "CONSERVATION", 16, "#1f2f6b", "400", OLDSERIF, ls=1.6) + \
    text(150, 138, "MISSOURI CONSERVATION HERITAGE FOUNDATION", 4.6, INK, "700", SANS, ls=.2)
plate("Conservation Heritage Foundation - Bluebird", g(sh.bluebird_branch(), 12, 32, .95), lambda k: CHF(),
      face=[(0, "#b6d6eb"), (.25, "#c9e0f0"), (.4, "#ddebf6"), (.5, "#fefefe"), (1, WHITE)], die="black", hfill=INK, jfill=INK)
plate("Conservation Heritage Foundation - Deer", g(sh.deer_head("#8a5a2a", "#efe4cc", "#d8c098"), 8, 20, 1.15),
      lambda k: text(150, 132, "CONSERVATION", 16, "#7a1a1a", "400", OLDSERIF, ls=1.6) +
      text(150, 138, "MISSOURI CONSERVATION HERITAGE FOUNDATION", 4.6, INK, "700", SANS, ls=.2),
      face=[(0, "#b6ecf8"), (.25, "#c9f4fa"), (.4, "#e0f7ff"), (.5, WHITE), (1, WHITE)], die="black", hfill=INK, jfill=INK, bcolor="#2a2a2a")
plate("Conservation Heritage Foundation - Bass/Fish", rect(10, 36, 78, 76, "#dfe8e0", opacity=.6) +
      path("M10 96 C30 88 60 92 88 96 L88 112 L10 112 Z", "#5a7a4a", .7) + g(sh.bass("#6a7a3a", "#e8e0b0", "#3a4a2a"), 8, 44, .9),
      "CONSERVATION", tfill="#4a5a2a", tfamily=SERIF, tweight="900", tsize=15, tls=1.2, die="black", hfill="#3a4a2a", jfill=INK)
plate("Don't Tread on Me", g(sh.snake("#6a6a52", "#24241a"), 14, 40, 1.05) + path("M14 104 C30 100 50 100 62 104", "none", stroke="#3a7a2a", sw=3),
      "DON'T TREAD ON ME", tfill=INK, tstyle="italic", tweight="900", tsize=18, tfit=158, tfamily=SANS,
      face=[(0, "#f7ca3b"), (.2, "#f9e07c"), (.35, "#fff8d1"), (.5, WHITE), (.65, "#fef6cf"), (.8, "#fae17d"), (1, "#f4c338")],
      die="black", hfill=INK, hsub="SHOW-ME STATE", jfill=INK, bcolor="#2a2a2a")
plate("Fight Terrorism", poly([(48, 36), (80, 60), (70, 100), (26, 100), (16, 60)], INK) +
      poly([(48, 42), (74, 62), (66, 94), (30, 94), (22, 62)], WHITE) + text(48, 74, "9·II·01", 13, INK, "900", SANS) +
      rect(30, 78, 36, 4, INK) + text(48, 81.5, "REMEMBER", 3.4, WHITE, "700", SANS) + g(us_flag(0, 0, 32, 12), 32, 83),
      "FIGHT TERRORISM", tfill="#1f3f8a", tsize=17, die="darkblue", hfill="#c8202e", jfill="#1f3f8a")
plate("Gateway Arch (Jefferson National Parks)", arch(16, 32, 66, 80, "#2a5ab8", 6) + arch(22, 40, 54, 72, "#8ab8e0", 2) +
      "".join(path(f"M6 {96 + i * 5} C30 {92 + i * 5} 70 {100 + i * 5} 96 {96 + i * 5}", "none", stroke="#8ad0d0", sw=1) for i in range(3)),
      "GATEWAY ARCH NATIONAL PARK", tfill=INK, tsize=9.5, tls=1, face="#bde7e6", die="black", hfill="#5ab8c8", jfill="#7ac0d0",
      yfill="#7ac0d0")
plate("God Bless America", line(20, 28, 20, 106, "#b8962a", 2.4) +
      g(us_flag(0, 0, 54, 34), 22, 34, 1) + path("M22 34 C40 40 60 26 76 36 L76 70 C60 60 40 74 22 68 Z", "none"),
      "God Bless America", tfill="#d8202e", tsize=18, tweight="900", die="darkblue", hfill="#1f4f9a", jfill="#1f3f8a")
plate("Great Rivers State", mo_map(8, 36, 80, WHITE) + "".join(path(f"M4 {50 + i * 12} C20 {44 + i * 12} 40 {56 + i * 12} 66 {48 + i * 12}",
      "none", stroke="#1f62c5", sw=6) for i in range(3)),
      lambda k: text(152, 137, "GREAT RIVERS STATE", 15, WHITE, "700", SANS, ls=1.4),
      face=[(0, "#83ffff"), (.3, "#a9ffff"), (.6, "#d7ffff"), (1, WHITE)], die="darkblue", hfill="#1f62c5", jfill=WHITE, yfill=WHITE,
      under=lambda k: path("M0 150 L0 122 C80 112 200 112 300 116 L300 150 Z", "#1062c5"))
plate("Hearing Impaired Kids Endowment Fund", poly([(46, 30), (82, 92), (10, 92)], "none", stroke="#9a6ac8", sw=2) +
      poly([(46, 44), (72, 88), (20, 88)], "none", stroke="#9a6ac8", sw=1.2) +
      arc_text(46, 66, 36, "JOB'S DAUGHTERS", 6, "#9a6ac8", -150, -20, "700", SERIF) +
      path("M40 66 L40 56 L44 56 L44 64 L46 54 L50 54 L48 66 L52 62 L54 66 L48 76 L40 76 Z", "none", stroke="#9a6ac8", sw=1.2) +
      text(46, 104, "H  I  K  E", 13, "#9a6ac8", "400", OLDSERIF),
      lambda k: text(152, 129, "\u201cKids Helping Kids\u201d", 15, "#2a8ad8", "400", SANS) + text(150, 139, "SHOW-ME STATE", 8, INK, "700", SANS),
      die="black", hfill=INK, jfill=INK)
plate("Helping Schools", circle(50, 70, 28, "#1f7ad0") + path("M30 54 C40 46 60 46 72 56 L70 84 L32 84 Z", "#2a9a4a") +
      rect(28, 64, 26, 20, "#e8e8e8", stroke="#4a4a4a", sw=1) + rect(31, 67, 20, 13, "#3a8ad8") + circle(41, 73, 3, "#d8202a") +
      rect(56, 60, 16, 22, "#d8202a") + text(64, 74, "ABC", 5, WHITE, "900", SANS) + line(72, 46, 50, 70, "#3a3a3a", 1.6) +
      rect(18, 88, 64, 3, "#e8a82a"),
      "Helping Schools", tfill="#e8202a", tsize=19, tweight="700", die="black", hfill="#1a9a2a", jfill=INK)
plate("I'd Rather Fly (Experimental Aircraft Association)",
      path("M14 80 L70 72 L80 74 L76 80 L20 86 Z", "#2a3a1a") + path("M34 76 L58 64 L64 66 L50 78 Z", "#f2d21a") + path("M70 70 L76 62 L80 64 L78 74 Z", "#2a3a1a") +
      circle(34, 88, 2.6, INK) + circle(52, 86, 2.6, INK),
      "idratherfly.org", tfill="#1f2a8a", tsize=20, tweight="400", die="darkblue", hfill="#1f2a8a", jfill=INK, chars="RF955",
      face="#eeff32", under=lambda k: rect(0, 0, 300, 150, k.lin([(0, "#b8d8e0"), (.25, "#c8e8a0", .9), (.6, "#eeff32", 0)], 0, 0, 1, 0)) +
      path("M0 110 C40 96 80 100 120 108 L120 150 L0 150 Z", "#8ac85a", .6))
plate("I'm Pet Friendly", g(sh.dog_head("#e8e0c8", "#3a3a3a"), 10, 40, 1.35) + path("M30 96 C30 80 40 74 50 74 C60 74 66 82 66 98 Z", "#e8e0c8", stroke=INK, sw=1) +
      g(sh.cat_sitting("#d8a04a", "#f2d08a"), 60, 52, 1.1),
      "I'm Pet Friendly", tfill="#c89a4a", tfamily=SERIF, tsize=19, tweight="700",
      face=[(0, "#e7dfba"), (.2, "#ede8cb"), (.35, "#f3f0e1"), (.5, "#fdfdfd"), (1, "#fbfbfb")], die="black", hfill="#6a6a5a", jfill=INK)
plate("Kansas City Chiefs", path("M20 74 C24 60 40 56 54 62 L76 74 L54 86 C40 92 24 88 20 74 Z", WHITE, stroke=INK, sw=1.2) +
      text(46, 79, "KC", 14, "#d60018", "900", SERIF, style="italic"),
      lambda k: ellipse(148, 122, 34, 6, "#ffd01a") + text(150, 138, "CHIEFS KINGDOM", 11, "#d60018", "900", SANS, style="italic"),
      face="#d60018", die="black", hfill=WHITE, jfill="#d60018", yfill="#d60018",
      under=lambda k: path("M5 145 L5 112 C80 128 220 128 295 108 L295 145 Z", "#ffac01"), holes_on=False,
      over=lambda k: circle(67, 17, 2.2, WHITE) + circle(233, 17, 2.2, WHITE) + circle(67, 129, 2.2, WHITE) + circle(233, 129, 2.2, WHITE))
plate("Kansas City Royals", shield(22, 44, 50, 60, "#1f4fb8", stroke=WHITE, sw=1.4) + text(47, 86, "KC", 24, WHITE, "400", OLDSERIF) +
      rect(22, 30, 50, 12, "#b8962a") + "".join(circle(24 + i * 15, 30, 4, "#b8962a") for i in range(4)),
      "", face="#bde7ff", die="black", hfill="#1f2aa8", jfill=INK,
      under=lambda k: path("M110 140 L120 132 L150 132 L152 128 L168 128 L168 124 L186 124 L188 132 L300 136 L300 145 L5 145 L5 140 Z", "#1f4fb8"))
plate("Kansas City Zoo", zoo_animals(), lambda k: text(150, 128, "Kansas City", 10, INK, "400", OLDSERIF) +
      text(150, 139, "ZOO & AQUARIUM", 13, INK, "400", OLDSERIF, ls=.4), zoom=(1.2, 0, 40), die="black", hfill="#1f7ac0", jfill=INK)
plate("Missouri 4-H", "".join(g(path("M0 0 C-14 -4 -16 -22 -4 -24 C2 -24 6 -18 4 -10 Z", "#1a8a4a"), 50, 70, 1.25, rotate=a) for a in (20, 110, 200, 290)) +
      "".join(text(round(50 + 17 * math.cos(math.radians(a - 121)), 1), round(73 + 17 * math.sin(math.radians(a - 121)), 1), "H", 8, WHITE, "900", SANS)
              for a in (20, 110, 200, 290)) +
      path("M50 74 C52 88 50 96 46 104", "none", stroke="#1a8a4a", sw=2.4),
      "Missouri 4-H", tfill="#2a3a8a", tsize=18, tweight="700",
      face=[(0, WHITE), (.45, WHITE), (.6, "#fff3e3"), (.75, "#ffe1b5"), (.88, "#ffd48f"), (1, "#fac673")], die="blue", hfill="#1a8a4a", jfill="#2a3a8a")
plate("Missouri Botanical Garden", "".join(g(ellipse(0, -16, 12, 18, "#e890b8"), 44, 66, 1, rotate=a) for a in (0, 90, 180, 270)) +
      "".join(path(f"M44 66 L{44 + 20 * math.cos(math.radians(a))} {66 + 20 * math.sin(math.radians(a))}", "none", stroke="#a8306a", sw=.8) for a in (-90, 0, 90, 180)) +
      circle(44, 66, 5, "#8ac83a") + path("M40 88 C38 96 42 104 48 106 C46 98 46 92 50 88 Z", "#2a8a3a"),
      lambda k: text(160, 129, "MISSOURI BOTANICAL GARDEN", 9, WHITE, "400", SERIF, ls=.5) + circle(84, 126, 3.4, WHITE),
      face=[(0, "#f4f9f3"), (.2, "#e1eddf"), (.35, "#cee1cb"), (.5, "#b1d5b1"), (.65, "#98c898"), (.8, "#82c18c"), (1, "#6eb978")],
      die="blue", hfill="#f2a8c8", jfill=WHITE, yfill=WHITE)
plate("Missouri Remembers POW/MIA", path("M12 30 L56 30 L56 94 L34 106 L12 94 Z", INK) + text(34, 42, "POW·MIA", 9, WHITE, "400", OLDSERIF) +
      circle(34, 66, 13, WHITE) + path("M28 56 C24 66 28 74 34 78 C40 76 44 66 40 56 Z", INK) + rect(31, 44, 6, 10, WHITE) +
      text(34, 92, "YOU ARE NOT FORGOTTEN", 3.4, WHITE, "700", SANS),
      lambda k: text(110, 127, "MISSOURI", 11, INK, "900", OLDSERIF) + text(190, 137, "REMEMBERS", 11, INK, "900", OLDSERIF) +
      path("M146 123 C150 120 154 126 158 123 C162 120 166 126 170 123 C174 120 178 126 182 123", "none", stroke=INK, sw=.9) +
      path("M84 133 C88 130 92 136 96 133 C100 130 104 136 108 133 C112 130 116 136 120 133", "none", stroke=INK, sw=.9),
      die="black", hfill=INK, jfill=INK)
plate("Missouri Travel Council", arch(8, 8, 56, 108, INK, 3) + arch(10, 10, 52, 104, "#1f62c5", 1.6) +
      shield66(52, 44, .72) + path("M24 98 L72 98 L68 110 L28 110 Z", "#8a8a8a") + rect(32, 86, 30, 12, "#c8c8c8", stroke=INK, sw=.8) +
      line(58, 20, 66, 40, "#d8a82a", 2) + path("M30 64 L44 58 L46 72 L32 76 Z", INK, .8),
      lambda k: text(150, 128, "VISIT MISSOURI", 15, "#f2b82a", "900", SANS, style="italic") + text(150, 139, "SHOW-ME STATE", 8.5, WHITE, "700", SANS),
      face=[(0, WHITE), (.45, WHITE), (.6, "#e1ebf5"), (.75, "#92c2ea"), (.88, "#3fa2dd"), (1, "#008ed2")], die="black", hfill="#3aa83a", jfill=INK,
      yfill=INK)
plate("Route 66", path("M30 22 C18 32 16 48 20 60", "none", stroke="#8a8a8a", sw=3, cap="round") + star(38, 34, 6, "#d8202a", .2, points=8) +
      shield66(46, 74, 1.15) + path("M60 100 C66 108 66 116 60 122", "none", stroke="#8a8a8a", sw=5),
      lambda k: text(150, 136, "Main Street of America", 14, "#d8203a", "700", SERIF, style="italic"),
      face="#000000", die="black", sfill=WHITE, hfill="#5ad8a8", jfill=WHITE, yfill=WHITE, holes_on=False, bcolor="#000000",
      over=lambda k: circle(67, 17, 2.2, WHITE) + circle(233, 17, 2.2, WHITE) + circle(67, 130, 2.2, WHITE) + circle(233, 130, 2.2, WHITE))
plate("Special Olympics Missouri", "".join(g(circle(0, -28, 4, "#e8202a") + path("M0 -24 C-4 -14 -2 -6 0 0 C2 -6 4 -14 0 -24 Z", "#e8202a") +
      path("M-8 -26 C-4 -18 4 -18 8 -26", "none", stroke="#e8202a", sw=2.4), 46, 72, 1, rotate=a) for a in (0, 72, 144, 216, 288)) +
      circle(46, 70, 5, "#e8202a"),
      lambda k: text(160, 127, "Special Olympics", 13, INK, "900", SANS, style="italic") + text(160, 138, "Missouri", 9, INK, "400", SANS, style="italic"),
      face=WHITE, die="darkblue", hfill=INK, jfill=INK,
      under=lambda k: rect(0, 0, 300, 150, k.lin([(0, WHITE), (.35, "#fbe0d8"), (.7, "#f4886c"), (1, "#f04936")], 0, 0, 1, 0)))
plate("St. Louis Blues", path("M14 42 L76 42 L64 52 L30 52 L44 60 L60 60 L52 68 L40 68 L40 98 C40 108 26 110 20 104 C14 96 22 88 32 90 L32 60 Z",
      "#1f4fb8", stroke="#f2b31a", sw=2),
      lambda k: text(124, 137, "ST. LOUIS", 17, "#f2b31a", "700", SANS) + text(194, 137, "BLUES", 17, "#1f4fb8", "700", SANS),
      die="black", hfill="#1f5ab0", jfill="#1f4fb8", yfill="#1f4fb8", holes_on=False)
plate("St. Louis Cardinals", line(14, 78, 84, 108, "#f2e21a", 4) + line(14, 78, 84, 108, "#8a7a0a", .6) +
      path("M28 76 C30 60 40 46 52 40 L56 30 L64 38 L72 42 L62 46 C64 60 58 76 46 84 L40 100 L36 86 Z", "#c8102e") +
      path("M60 40 L66 36 L70 40 L64 44 Z", INK),
      "St. Louis Cardinals", tfill="#c8102e", tfamily=SCRIPT, tweight="700", tsize=20, die="black", hfill="#c8102e", jfill="#c8102e", yfill="#c8102e")
plate("St. Louis Zoo", path("M6 120 C10 108 30 104 52 112 L52 122 L6 122 Z", "#a89070") +
      path("M30 112 C18 104 18 74 28 56 C30 44 36 40 42 42 L54 40 L44 46 C50 56 54 80 50 98 C48 108 42 114 30 112 Z", INK) +
      path("M32 108 C24 96 26 74 34 60 C40 68 46 88 42 104 Z", WHITE) + path("M42 44 L46 50 L40 52 Z", "#f2a81a"),
      lambda k: path("M88 128 L94 120 L96 128 L100 120 L100 134 Z", WHITE) + text(166, 137, "Saint Louis Zoo", 17, WHITE, "400", SANS),
      under=lambda k: rect(5, 116, 290, 29, "#231f20"), die="black", hfill=INK, jfill=WHITE, yfill=INK)
