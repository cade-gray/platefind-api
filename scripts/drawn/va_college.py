"""Virginia's College plates, drawn against the DMV plate search pages
(dmv.virginia.gov/vehicles/license-plates/search/<plate>), in the DMV's
order. The four existing college rows (Virginia Tech, University of Virginia,
James Madison University, Radford University) are in `va.py`.

Most plates are Virginia's white frame with the school's emblem at the left
and its name along the bottom; some split the serial around a centre seal or
carry a coloured band. Every school mark becomes plain lettering in the
school's colours, a ring seal or a generic shape (a shield, a tower, a
mascot silhouette); nothing is traced."""

import math

from kit import (BLOCK, CONDENSED, OLDSERIF, SANS, SCRIPT, SERIF, circle, ellipse, g, line, mountains, path, pine, poly,
                 rect, text)
import shapes as sh
from va import BLUE, NAVY, va

INK = "#141414"
WHITE = "#ffffff"


# ------------------------------------------------------------------ helpers

def base(k, face="#f6f7fa", head=BLUE, box=BLUE, dots=False, family=OLDSERIF, boxes=True, head_size=26, headline="VIRGINIA"):
    """Virginia's frame: MONTH and YEAR boxes, VIRGINIA across the top."""
    k.face = face
    if boxes:
        for x, label in ((14, "MONTH"), (258, "YEAR")):
            k.add(rect(x, 14, 28, 9, box), text(x + 14, 21, label, 5, WHITE, "700", SANS))
    if dots:
        k.add(circle(80, 18, 2.2, INK), circle(220, 18, 2.2, INK))
    k.head(headline, 33 if head_size > 20 else 28, head_size, head, family, "700", 0.6)


def num(k, x=186, fill=NAVY, chars=None):
    k.serial(x, 108, 64, fill, chars=chars or k.number(3, 3), sx=.62, family=SANS)


def split(k, fill=NAVY):
    """The serial in two halves around a centre emblem at (150, 78)."""
    c = k.number(3, 3)
    k.over(text(80, 108, c[:3], 64 * 1.16, fill, "700", SANS, sx=.62), text(222, 108, c[3:], 64 * 1.16, fill, "700", SANS, sx=.62))


def bottom(k, body, fill, size=11, family=OLDSERIF, style=None, dots=False, x=176, y=140, weight="700", ls=0.4, dot=INK):
    size *= 1.15
    k.tag(body, y, size, fill, family, weight, ls, style, x=x, fit=226)
    if dots:
        per = .27 if family in (CONDENSED, BLOCK) else (.37 if body.isupper() else .3)
        half = min(len(body) * size * per, 113)
        k.add(circle(x - half - 7, y - size * .33, 2.2, dot), circle(x + half + 7, y - size * .33, 2.2, dot))


def band(k, fill, y=124, h=20):
    k.add(rect(6, y, 288, h, fill, rx=3))


def seal(cx, cy, r, ring, field=WHITE, inner=None, mark=""):
    """A ring seal: outer ring, a dotted band for its lettering, a field and a mark."""
    out = circle(cx, cy, r, ring) + circle(cx, cy, r * .82, field)
    out += circle(cx, cy, r * .91, "none", stroke=field, sw=r * .05, opacity=.8)
    out += "".join(circle(cx + r * .91 * math.cos(a / 10), cy + r * .91 * math.sin(a / 10), r * .035, field)
                   for a in range(0, 63, 3))
    if inner:
        out += circle(cx, cy, r * .6, inner)
    return out + mark


def shield(x, y, w, h, fill, stroke=None, sw=1.6):
    return path(f"M{x} {y} L{x + w} {y} L{x + w} {y + h * .55} C{x + w} {y + h * .82} {x + w * .7} {y + h * .94} {x + w / 2} {y + h} "
                f"C{x + w * .3} {y + h * .94} {x} {y + h * .82} {x} {y + h * .55} Z", fill, stroke=stroke, sw=sw)


def mono(x, y, body, size, fill, family=SERIF, stroke=None, sw=None, style=None, weight="900", sx=None):
    return text(x, y, body, size, fill, weight, family, style=style, stroke=stroke, sw=sw, sx=sx)


def tower(x, y, s, fill):
    """A generic steeple or clock tower, 20 wide and 60 tall, base at y."""
    return g(path("M4 60 L4 24 L2 24 L10 0 L18 24 L16 24 L16 60 Z", fill) + rect(7, 30, 6, 8, WHITE) + rect(7, 44, 6, 10, WHITE), x, y - 60 * s, s)


def portico(x, y, s, fill, field=WHITE):
    """A generic columned building front (dome or pediment), 40 wide, 30 tall, base at y."""
    cols = "".join(rect(4 + i * 7, 12, 3.4, 16, fill) for i in range(5))
    return g(poly([(0, 12), (20, 2), (40, 12)], fill) + rect(0, 12, 40, 2, fill) + cols + rect(0, 28, 40, 2, fill), x, y - 30 * s, s)


def mascot_head(fill, eye=WHITE):
    """A generic big-cat head, 36 wide and 32 tall, facing left."""
    return (path("M4 14 C4 4 14 0 22 2 L28 0 L30 8 C36 14 36 24 30 28 C24 32 12 32 6 26 C2 22 2 18 4 14 Z", fill) +
            path("M10 12 L16 10 L14 14 Z", eye) + path("M8 22 C12 24 16 24 20 22", "none", stroke=eye, sw=1.4))


def eagle_r(body="#4a3222", head="#f7f5ef", beak="#f2b62a", ink="#2a2a2a"):
    """A bald eagle's head and neck in profile, facing right, 60x60: white head, hooked yellow beak, brown neck."""
    return (path("M4 60 C6 46 12 38 22 34 L40 40 C38 48 38 54 40 60 Z", body) +
            path("M8 36 C6 20 18 8 32 8 C44 8 52 14 54 22 L46 30 C40 36 32 40 24 42 L18 38 L16 44 L12 38 L8 42 Z", head,
                 stroke="#9a9a9a", sw=.6) +
            path("M46 16 C54 14 62 18 62 26 C62 32 58 36 54 34 C56 30 54 28 48 30 L44 24 Z", beak, stroke="#b8861a", sw=.6) +
            circle(43, 19, 2.2, ink) + path("M36 15 C40 13 46 14 48 17", "none", stroke=ink, sw=1.6))


def eagle_flying(fill):
    """An eagle with its wings raised, swooping left, 60x52."""
    return (path("M2 30 C8 26 14 26 18 28 L22 14 L26 22 L30 4 L34 18 L40 0 L42 18 C46 22 48 26 48 30 L58 34 L52 38 "
                 "L56 44 L46 42 C42 48 34 52 26 50 L20 52 L22 44 C16 40 12 36 8 36 Z", fill) +
            path("M2 30 L-2 32 L4 34 Z", "#f2b62a") + circle(9, 31, 1.2, WHITE))


def gator_head(c="#2a8a3a", jaw="#5aa84a"):
    """An alligator's head in profile, facing left with its jaws open, 64x34."""
    teeth = "".join(poly([(x, 20), (x + 2, 24), (x + 4, 20)], WHITE) for x in range(8, 52, 6))
    return (path("M2 16 C6 10 24 6 44 6 C48 0 56 0 60 6 L64 18 L42 20 C28 20 12 20 2 16 Z", c) + teeth +
            path("M6 26 C18 30 40 32 64 28 L64 20 L42 24 C30 24 16 24 6 26 Z", jaw) +
            circle(52, 6, 4, "#f2e23a") + ellipse(52, 6, 1.2, 3, "#141414") + circle(6, 12, 1.4, "#141414") +
            "".join(circle(20 + i * 8, 10, 1.4, "#1a5a2a") for i in range(4)))


def cougar_head(fill, line_c=WHITE):
    """A mountain lion's head in profile, facing left, 54x46."""
    return (path("M50 10 C42 2 28 2 20 8 L16 2 L13 11 C8 15 5 21 5 26 L1 31 C3 35 7 36 11 36 L14 42 C20 45 28 44 32 40 "
                 "L52 44 C56 32 56 18 50 10 Z", fill) +
            path("M18 18 L26 17 L22 21 Z", line_c) + path("M1 31 L7 30", "none", stroke=line_c, sw=1.2) +
            path("M11 36 C16 38 22 38 26 34", "none", stroke=line_c, sw=1.2) + ellipse(4, 27, 2, 1.4, "#141414") +
            path("M30 10 C36 14 40 22 40 30", "none", stroke=line_c, sw=1))


def bird(fill):
    """A generic bird in flight, 40 wide and 30 tall."""
    return path("M0 18 C10 6 22 4 30 10 L40 0 L36 14 C34 22 26 28 16 26 L6 30 L10 22 Z", fill)


def school(design, *, face="#f6f7fa", head=BLUE, box=BLUE, dots=False, art=None, centre=None, serial=NAVY,
           sx=186, tag=None, tag_band=None, extra=None, head_size=26, head_family=OLDSERIF, boxes=True, tx=None, prefix="va_college_", headline="VIRGINIA", chars=None):
    """Register one plate built from the shared parts.
    tag: (body, fill, size, family[, style[, dots]]); tag_band: band colour."""
    def draw(k):
        f = face(k) if callable(face) else face
        if extra:
            extra(k, "under")
        base(k, f, head, box, dots, head_family, boxes, head_size, headline)
        if tag_band:
            band(k, tag_band)
        if art:
            k.add(art(k) if callable(art) else art)
        if centre:
            k.add(centre)
            split(k, serial)
        else:
            num(k, sx, serial, chars)
        if tag:
            body, fill, size, fam = tag[:4]
            style = tag[4] if len(tag) > 4 else None
            tdots = tag[5] if len(tag) > 5 else False
            bottom(k, body, fill, size, fam, style, tdots, x=tx or (150 if centre else 176), dot=WHITE if tag_band else INK)
        if extra:
            extra(k, "over")
    draw.__name__ = prefix + "".join(c for c in design.lower() if c.isalnum())
    return va(design)(draw)


def grad(*stops, x2=0, y2=1):
    return lambda k: k.lin(list(stops), x2=x2, y2=y2)


# ------------------------------------------------------------------ plates, in the DMV's order

school("American National University", face=grad((0, "#f6f7fa"), (.6, "#f2ecd0"), (1, "#f2d23a")), dots=True,
       art=mono(30, 78, "AN", 18, "#2a1f6b", SANS) + line(30, 62, 42, 80, "#c8a23a", 3) +
       text(34, 90, "AMERICAN", 5, INK, "800", SANS) + text(34, 97, "NATIONAL", 5, INK, "800", SANS) + text(34, 104, "UNIVERSITY", 5, INK, "800", SANS),
       tag=("A Degree of Difference Since 1886", INK, 9.4, OLDSERIF, "italic", True))
school("Auburn University", face="#fbfbf6", dots=True, serial=INK,
       art=mono(34, 82, "AU", 28, "#c8202e", SERIF, stroke="#1f2a5a", sw=1.6) + text(34, 104, "War Eagle!", 7, INK, "400", SCRIPT, style="italic"),
       tag=("AUBURN", INK, 15, SERIF, None, True))
school("Averett University", face="#fbfbfb",
       art=portico(16, 82, .9, "#1f3a9a") + text(34, 94, "Averett", 9, "#1f3a9a", "400", SCRIPT) + text(34, 101, "UNIVERSITY", 4.4, "#1f3a9a", "700", SERIF),
       tag=("AVERETT UNIVERSITY", "#1f3a9a", 11, CONDENSED))
school("Batten University", face="#f6f7fa", head=NAVY, box="#2a2a2a",
       art=shield(12, 50, 44, 56, "#1f3a6a") + tower(26, 100, .7, WHITE) + path("M14 96 C24 90 40 100 54 92 L54 100 C40 106 24 98 14 104 Z", "#8aa0b8"),
       tag=("BATTEN UNIVERSITY", NAVY, 11, SERIF))
school("Blue Ridge Community College", face="#f6f7fa",
       centre=circle(150, 78, 14, "#1f2a6b") + path("M136 76 L144 68 L150 72 L158 64 L164 72 L164 76 Z", WHITE) +
       "".join(rect(136, 80 + i * 4, 28, 2, WHITE) for i in range(3)),
       tag=("Blue Ridge Community College", "#1f2a6b", 9, SANS, "italic"))
school("Bluefield University", face="#f6f7fa", tag_band="#1f2a5a",
       art=rect(14, 46, 36, 60, "#1f2a5a") + tower(22, 104, .8, WHITE),
       tag=("BLUEFIELD UNIVERSITY", WHITE, 11, OLDSERIF, None, True))
school("Bridgewater College", face="#e4e6ea",
       art=mono(26, 98, "B", 34, "#b8203a", SERIF) + mono(46, 98, "C", 34, "#c9a23a", SERIF),
       tag=("BRIDGEWATER COLLEGE", "#b8203a", 10, SANS))
school("Christopher Newport University", face=grad((0, "#f4f6fa"), (.6, "#dbe6f4"), (1, "#4a7ac8")),
       art=shield(12, 50, 44, 50, WHITE, "#1f3a8a", 2) + mono(34, 80, "CNU", 14, "#1f3a8a", SERIF) +
       rect(14, 90, 40, 8, "#1f3a8a") + text(34, 96.6, "CAPTAINS", 5, WHITE, "800", SANS),
       tag=("CHRISTOPHER NEWPORT UNIVERSITY", WHITE, 7.4, OLDSERIF, None, True))
school("Citadel University", face="#fbfbfb",
       art=path("M14 110 L22 60 L34 52 L48 60 L56 110 Z", "#8ac8e8") + circle(34, 52, 8, "#8ac8e8") + path("M18 54 L14 40 L24 50 Z", "#c8e8a0"),
       tag=("T·H·E  C·I·T·A·D·E·L", "#1f6ad0", 12, SANS))
school("Clemson University", face="#fbfbfb",
       art="".join(ellipse(x, y, rx, ry, "#f2602a") for x, y, rx, ry in ((34, 88, 14, 11), (20, 72, 5, 7), (30, 64, 5, 7), (42, 64, 5, 7), (50, 74, 5, 7))),
       tag=("C   L   E   M   S   O   N", "#f2602a", 11, SANS))
school("Danville Community College", face="#fbfbfb",
       centre=circle(150, 78, 15, WHITE) + "".join(circle(150 + 15 * math.cos(a / 2), 78 + 15 * math.sin(a / 2), 1, "#c9a23a") for a in range(13)) +
       text(150, 83, "DCC", 12, "#1f7a6a", "900", SERIF),
       tag=("Danville Community College", "#1f3a6a", 10, OLDSERIF, "italic"))
school("Duke University", face="#fbfbfb", dots=True, serial=INK,
       art=text(34, 58, "Duke", 11, "#1f2a6b", "700", OLDSERIF) + shield(18, 62, 32, 40, "#1f3aa8") + line(34, 64, 34, 100, WHITE, 1.2) + line(20, 78, 48, 78, WHITE, 1.2),
       tag=("DUKE", "#1f2a8a", 14, SERIF, None, True))
school("East Carolina University", face="#eef0f3",
       art=path("M14 66 L34 52 L54 66 L48 70 L20 70 Z", "#5a2a8a") + text(34, 66, "ECU", 7, "#f2c230", "900", SANS) +
       g(sh.skull(WHITE, INK), 22, 70, .8) + path("M12 104 L56 92 M12 92 L56 104", "none", stroke=WHITE, sw=3.4) +
       path("M12 104 L56 92 M12 92 L56 104", "none", stroke="#8a8a8a", sw=.6),
       tag=("East Carolina University", "#5a5a6a", 11, OLDSERIF))
school("Eastern Mennonite University", face=grad((0, "#f6f7fa"), (.45, "#f6f7fa"), (.75, "#f2e2a0"), (.9, "#e8c860"), (1, "#2a6a3a")), dots=True, sx=136,
       art="".join(line(262, 80, 262 + 36 * math.cos(a / 10 - 3.1), 80 + 36 * math.sin(a / 10 - 3.1), "#3a5ac8", 3.4)
                   for a in range(4, 18, 2)) + path("M0 132 C80 120 200 126 300 118 L300 150 L0 150 Z", "#2a6a3a"),
       tag=("EASTERN MENNONITE UNIVERSITY", "#f2e2a0", 8, OLDSERIF))
school("Eastern Virginia Medical School", face="#f6f7fa",
       art=seal(34, 70, 18, "#1f3aa8", WHITE, mark=path("M26 62 C32 70 36 70 42 62 M26 78 C32 70 36 70 42 78", "none", stroke="#1f3aa8", sw=3)) +
       text(34, 98, "Eastern Virginia", 5, "#1f3a9a", "700", OLDSERIF) + text(34, 105, "Medical School", 5, "#1f3a9a", "700", OLDSERIF),
       tag=("EASTERN VIRGINIA MEDICAL SCHOOL", "#1f3a9a", 8.6, OLDSERIF))
school("Emory & Henry University", face="#f6f7fa",
       art=text(34, 70, "E&H", 19, "#1f3a8a", "700", SERIF) + shield(24, 76, 20, 26, "#1f3a8a", "#c9a23a", 1.4) + rect(30, 82, 8, 12, "#c9a23a"),
       tag=("EMORY & HENRY UNIVERSITY", "#1f3a8a", 8.6, OLDSERIF))


def _ferrum(k, layer):
    if layer == "under":
        return
    k.add(rect(6, 124, 288, 20, "#f2c230", rx=3))
    k.over(text(28, 140, "1913", 12, "#1f2a5a", "700", OLDSERIF), text(256, 140, "2013", 12, "#1f2a5a", "700", OLDSERIF),
           circle(52, 136, 2.2, INK), circle(236, 136, 2.2, INK), text(146, 140, "In Historic Virginia", 12, "#1f2a5a", "400", OLDSERIF, style="italic"))


school("Ferrum College", face="#f6f7fa",
       art=text(34, 56, "FERRUM", 8, INK, "700", OLDSERIF) + g(mascot_head(INK, "#f2c230"), 14, 60, .8) + mono(40, 96, "F", 28, "#f2c230", SERIF, stroke=INK, sw=1.4) +
       text(34, 112, "COLLEGE", 8, INK, "700", OLDSERIF),
       extra=_ferrum)
school("Florida State University", face="#fbfbfb",
       art=circle(34, 78, 18, "#7a1a2a") + path("M28 66 C38 62 46 70 44 82 C42 90 34 94 28 90 Z", "#e8c49a") + path("M30 66 L24 58 L34 62 Z", "#c9a23a"),
       tag=("FLORIDA STATE.", "#7a1a2a", 12, SANS))


def _gmu_arcs(k, layer):
    if layer == "under":
        k.add(path("M220 150 L220 60 C220 30 250 20 280 26 L296 26 M240 150 L240 70 C240 50 260 40 296 46",
                   "none", stroke="#f6e2a0", sw=14, opacity=.8),
              path("M0 30 C40 40 70 70 80 110", "none", stroke="#f6e2a0", sw=14, opacity=.8))


school("George Mason Univ. Patriots (redesign)", face="#fbfbfb", head="#1f6a3a", box="#1f6a3a", tag_band="#1f5a3a", extra=_gmu_arcs,
       art=mono(34, 92, "GM", 24, "#f2c230", SANS, stroke="#1f5a3a", sw=1.4),
       tag=("GEORGE MASON UNIVERSITY.", "#f2c230", 8.4, SANS, None, True))


def _gmu_top(k, layer):
    if layer == "under":
        k.add(rect(6, 6, 288, 30, "#1f5a3a", rx=3))


school("George Mason University (redesign)", face="#fbfbfb", head="#f2c230", box=WHITE, dots=False, tag_band="#1f5a3a", extra=_gmu_top,
       art=mono(34, 76, "GM", 20, "#f2c230", SANS, stroke="#1f5a3a", sw=1.2) + text(34, 88, "GEORGE", 7, "#1f5a3a", "900", SANS) +
       text(34, 96, "MASON", 7, "#1f5a3a", "900", SANS) + text(34, 103, "UNIVERSITY.", 5, "#1f5a3a", "800", SANS),
       tag=("GEORGE MASON UNIVERSITY.", "#f2c230", 8.4, SANS, None, True))
school("Georgetown University", face=grad((0, "#eef6fa"), (1, "#d8ecf4")), dots=True,
       art=seal(34, 78, 20, "#8a8a8a", "#eef6fa", mark=g(eagle_r("#8a8a8a", "#eef6fa", "#b8b8b8", "#6a6a6a"), 21, 65, .44)),
       tag=("GEORGETOWN UNIVERSITY", "#5a5a6a", 9.4, OLDSERIF, None, True))
school("Georgia Tech", face=grad((0, "#eef6fa"), (1, "#d8ecf4")), dots=True,
       art=mono(34, 90, "GT", 26, "#c9a23a", SERIF, stroke="#1f2a5a", sw=1.4),
       tag=("GEORGIA TECH", "#1f2a5a", 12, SANS, None, True))
school("Germanna Community College", face="#e4e6ea",
       art=rect(12, 58, 42, 42, "#c8202e") + path("M48 70 C44 60 24 60 22 78 C20 94 40 98 48 88 L48 80 L36 80", "none", stroke=INK, sw=8),
       extra=lambda k, layer: layer == "over" and k.over(text(150, 132, "GERMANNA", 15, "#b8203a", "400", SANS),
                                                          text(150, 142, "COMMUNITY COLLEGE", 7.4, INK, "800", SANS)))
school("Hampden-Sydney College", face=grad((0, "#eef6fa"), (1, "#d8ecf4")), dots=True, sx=130,
       art=shield(246, 50, 40, 50, "#c8202e", "#1f2a5a", 1.6) + path("M246 50 L286 100 M286 50 L246 100", "none", stroke="#f2c230", sw=5) +
       rect(258, 66, 16, 16, "#1f2a5a"),
       tag=("HAMPDEN-SYDNEY", "#9a1a2a", 12, SERIF, None, True))
school("Hampton University", face="#fbfbfb", dots=True, serial=INK,
       art=seal(34, 78, 20, "#1f3aa8", "#1f3aa8", mark=circle(34, 78, 11, "#4a6ad8") + tower(30, 88, .3, WHITE)),
       tag=("HAMPTON UNIVERSITY", "#1f2a8a", 12, CONDENSED, None, True))
school("Hollins University", face="#f6f7fa", dots=True,
       art=seal(34, 78, 20, "#c9a23a", "#f2e6a0", mark=shield(24, 66, 20, 24, "#2a6a3a") + path("M24 78 L34 70 L44 78", "none", stroke="#f2c230", sw=2)),
       tag=("Hollins University", INK, 12, OLDSERIF, None, True))
school("J. Sargeant Reynolds Community", face="#f6f7fa", head=INK, box="#2a2a2a",
       art="".join(path(f"M{18 + i * 8} 104 C{14 + i * 8} 90 {22 + i * 8} 70 {24 + i * 8} 56", "none", stroke="#1f5ac8", sw=3.4) for i in range(4)),
       tag=("J. S. Reynolds Community College", "#2a2a3a", 9, SANS))
school("James Madison University Seal", face=grad((0, "#5a3a8a"), (.35, "#c8c0e0"), (.6, "#f4f0e8"), (1, "#e8c450")), dots=True,
       art=seal(34, 76, 18, "#8a8aa0", "#f4f0f8", mark=shield(28, 68, 12, 14, "#8a8aa0")),
       extra=lambda k, layer: layer == "over" and k.over(text(30, 140, "1908", 13, "#45286b", "400", OLDSERIF),
                                                          text(150, 139, "JAMES MADISON UNIVERSITY", 8, "#45286b", "700", OLDSERIF),
                                                          text(272, 140, "2008", 13, "#45286b", "400", OLDSERIF)))
school("Jefferson Col of Health Sci", face="#fbfbfb",
       art=path("M24 64 C18 72 22 84 34 86 C46 84 50 72 44 64 C40 58 28 58 24 64 Z", "#1f4ad0") + text(34, 78, "JC", 10, WHITE, "400", SCRIPT) +
       text(34, 96, "JEFFERSON COLLEGE", 3.6, "#5a5a5a", "700", SANS) + text(34, 101, "of HEALTH SCIENCES", 3.6, "#5a5a5a", "700", SANS),
       extra=lambda k, layer: layer == "over" and k.over(text(176, 131, "JEFFERSON COLLEGE", 8, "#2a2a3a", "700", OLDSERIF, ls=1),
                                                          text(176, 140, "of HEALTH SCIENCES", 8, "#2a2a3a", "700", OLDSERIF, ls=1)))


def _laurel(k, layer):
    if layer == "under":
        k.add(rect(6, 6, 288, 28, "#7ac04a", rx=3), rect(6, 122, 288, 22, "#1f3a5a", rx=3))
    else:
        k.over(text(150, 136, "Laurel", 13, WHITE, "400", SANS, anchor="end"), text(156, 136, "Ridge", 13, WHITE, "400", SANS, anchor="start"),
               text(150, 142, "COMMUNITY COLLEGE", 4, WHITE, "700", SANS))


school("Laurel Ridge Community College (formerly Lord Fairfax Community College)", face="#fbfbfb", head="#1f3a5a", box="#1f3a5a", extra=_laurel,
       art=path("M22 120 C26 100 30 80 40 56", "none", stroke="#4aa83a", sw=2.4) +
       "".join(ellipse(30 + (i % 2) * 8 - 4, 108 - i * 9, 7, 3, "#4aa83a", rotate=-50 if i % 2 else 30) for i in range(6)))
school("Liberty University", face="#f6f7fa", tag_band="#1f3ac8",
       art=mono(30, 94, "LU", 26, "#c8202e", SERIF, stroke="#1f2a6b", sw=1.6, style="italic") + g(bird("#1f2a6b"), 24, 56, .7),
       tag=("LIBERTY UNIVERSITY", WHITE, 11, OLDSERIF, None, True))
school("Longwood University (redesign)", face="#fbfbfb",
       art=circle(34, 80, 20, WHITE, stroke="#1f2a5a", sw=2.4) + portico(18, 94, .8, "#1f2a5a"),
       tag=("LONGWOOD UNIVERSITY", "#1f2a5a", 11, SERIF))
school("Lynchburg College", face="#f6f7fa",
       art=tower(24, 92, .6, "#c8202e") + rect(16, 76, 36, 16, "#c8202e") + text(34, 102, "100", 11, "#c8202e", "700", OLDSERIF) +
       text(34, 110, "1903-2003", 5, "#5a5a5a", "700", OLDSERIF),
       tag=("L Y N C H B U R G   C O L L E G E", "#c8202e", 9, OLDSERIF))
school("Marshall University", face="#fbfbfb", head=INK, box="#2a2a2a",
       art=mono(34, 102, "M", 30, "#1f7a3a", SERIF, stroke=INK, sw=1.4) + ellipse(34, 64, 13, 11, "#a8823a") + path("M20 58 L24 54 M48 58 L44 54", "none", stroke="#a8823a", sw=3),
       tag=("Marshall University", INK, 15, OLDSERIF, None, False))
school("Mary Baldwin University", face="#e4e6ea",
       art=mono(24, 84, "M", 26, "#f2c230", SANS, sx=None) + mono(42, 84, "B", 26, "#2a2a3a", SANS) +
       text(34, 94, "MARY BALDWIN", 5.6, "#5a5a6a", "800", CONDENSED) + text(34, 100, "UNIVERSITY", 5.6, "#9a9aa8", "700", CONDENSED),
       tag=("MARY BALDWIN UNIVERSITY", "#2a2a3a", 10, CONDENSED))
school("Marymount University", face="#f6f7fa",
       art=circle(34, 78, 18, "#1f3aa8") + circle(34, 78, 13, WHITE) + shield(27, 68, 14, 18, "#1f3aa8") + line(34, 70, 34, 84, WHITE, 1.4),
       tag=("MARYMOUNT UNIVERSITY", "#1f2a5a", 9.4, OLDSERIF))
school("Mountain Empire Community Coll", face="#f6f7fa", head=NAVY, box="#1f2a5a",
       art=poly([(10, 100), (34, 58), (58, 100)], "#1f9a5a") + poly([(28, 70), (34, 60), (40, 70)], WHITE),
       extra=lambda k, layer: (k.add(path("M0 120 C60 110 140 126 200 116 C240 110 270 120 300 114 L300 132 L0 132 Z", "#1f9a6a")) if layer == "under" else
                               k.over(text(150, 128, "MOUNTAIN EMPIRE", 10, "#1f2a5a", "700", OLDSERIF),
                                      text(150, 139, "Community College", 9, "#1f2a5a", "400", SCRIPT))))
school("NC State University", face="#e4e6ea", tag_band="#d8202a",
       art=path("M12 56 L56 56 L56 104 L12 104 Z", "#d8202a", stroke=INK, sw=2) + mono(26, 92, "N", 24, WHITE, SERIF) + mono(42, 92, "C", 24, WHITE, SERIF),
       tag=("NC STATE UNIVERSITY", WHITE, 12, CONDENSED, None, True))
school("Norfolk State University", face="#f6f7fa", dots=True,
       art=seal(34, 78, 20, "#1f7a3a", "#f2e8a0", mark=path("M24 76 C30 66 42 68 44 80 C40 90 28 90 24 76 Z", "#f2c230")),
       tag=("Norfolk State University", "#1f3a8a", 11, OLDSERIF, None, True))


def _nsu_tower(k, layer):
    if layer == "under":
        k.add(rect(6, 6, 288, 30, "#f2c230", rx=3), path("M6 112 L294 112 L294 144 L6 144 Z", "#1f8a4a", .9),
              path("M6 112 L294 112 L294 124 L6 124 Z", "#f6f7fa", .4))
    else:
        k.over(text(166, 128, "NORFOLK STATE UNIVERSITY", 9, "#1f2a5a", "800", SANS), text(166, 140, "We see the future in you.", 8, WHITE, "400", SANS))


school("Norfolk State University - Tower", face="#e4e6ea", head="#1f2a5a", extra=_nsu_tower,
       art=tower(26, 100, .6, "#1f7a3a") + text(34, 106, "NORFOLK STATE", 4.6, "#1f7a3a", "800", SANS))
school("Northern Virginia Com College", face="#fbfbfb",
       art=rect(12, 52, 44, 50, "#1f6a3a") + text(34, 64, "NOVA", 10, "#f2c230", "900", SERIF) + circle(34, 82, 12, "#c9a23a") + circle(34, 82, 8, "#1f6a3a"),
       tag=("NORTHERN VIRGINIA COMMUNITY COLLEGE", "#1f5a3a", 8, CONDENSED))
school("Ohio State University", face="#fbfbfb", dots=True,
       art=mono(34, 98, "O", 40, "#b8203a", SERIF, stroke="#6a6a6a", sw=1.2) + "".join(ellipse(34 + dx, 72 + dy, 9, 2.6, "#2a7a3a", rotate=r)
                                                                                      for dx, dy, r in ((-6, 0, -40), (6, -2, 40), (0, 8, 90), (-8, 12, -20))) +
       circle(18, 70, 3, "#5a2a1a") + circle(22, 74, 3, "#5a2a1a"),
       tag=("OHIO STATE", "#b8203a", 15, SERIF, None, True))
school("Old Dominion University", face="#fbfbfb", head=NAVY, box="#1f2a5a",
       art=path("M24 64 L28 58 L34 62 L40 58 L44 64 Z", "#1f2a5a") + text(34, 86, "ODU", 15, "#1f2a5a", "800", SANS),
       extra=lambda k, layer: layer == "under" and k.add(rect(14, 128, 272, 2, "#1f2a5a"), rect(14, 140, 272, 2, "#1f2a5a")),
       tag=("OLD DOMINION UNIVERSITY", "#1f2a5a", 8, OLDSERIF))
school("Paul D Camp Community College", face="#fbfbfb", dots=False,
       centre="".join(circle(150 + dx, 72 + dy, 7, "#2a7a3a") for dx, dy in ((-8, 0), (0, -6), (8, 0), (-4, 6), (4, 6))) + rect(148, 78, 4, 12, "#5a3a1a"),
       extra=lambda k, layer: layer == "under" and k.add(rect(14, 130, 90, 1.6, "#f28a2a"), rect(196, 130, 90, 1.6, "#f28a2a"),
                                                           rect(14, 134, 90, 1.6, "#2a7a3a"), rect(196, 134, 90, 1.6, "#2a7a3a")),
       tag=("PAUL D. CAMP", "#1f5a3a", 12, OLDSERIF))
school("Penn State University", face=grad((0, "#eef6fa"), (1, "#d8ecf4")), dots=True,
       art=g(cougar_head("#1f3a8a", "#eef6fa"), 8, 56, 1.0),
       tag=("PENN STATE", "#1f2a5a", 13, SERIF, None, True))
school("Piedmont Virginia Community College", face="#f6f7fa",
       art=path("M14 66 C24 56 44 56 54 66", "none", stroke="#c8202e", sw=2.4) + text(34, 82, "PVCC", 14, "#c8202e", "900", SANS, style="italic") +
       text(34, 90, "PIEDMONT VIRGINIA", 3.8, "#1f2a5a", "700", SANS) + text(34, 95, "COMMUNITY COLLEGE", 3.8, "#1f2a5a", "700", SANS),
       tag=("WWW.PVCC.EDU", "#c8202e", 13, CONDENSED))
school("Radford University Highlanders", face="#f6f7fa", head="#c8202e", box="#c8202e",
       art=text(34, 62, "RADFORD", 9, "#c8202e", "900", SERIF, stroke="#1f2a5a", sw=.6) + shield(18, 66, 32, 38, "#c8202e", "#1f2a5a", 1.6) +
       mono(34, 94, "R", 22, WHITE, SERIF),
       tag=("HIGHLANDERS", "#c8202e", 13, BLOCK))
school("Randolph College", face="#f6f7fa",
       art=seal(34, 78, 20, "#f2e23a", "#f2e23a", mark=circle(34, 78, 14, "none", stroke="#6a6a1a", sw=.8) + shield(27, 68, 14, 18, "none", "#6a6a1a", 1)),
       tag=("RANDOLPH COLLEGE", "#2a2a3a", 11, OLDSERIF))
school("Randolph Macon Col - Sch Seal", face=grad((0, "#f4f8fc"), (1, "#d8e8f6")), dots=True,
       centre=seal(150, 78, 16, "#8a6a3a", "#c8a870", mark=portico(138, 86, .6, "#6a4a2a")),
       extra=lambda k, layer: layer == "under" and k.add(rect(4, 4, 292, 142, "none", stroke="#1f3a9a", sw=2, rx=8)) or
       (layer == "over" and k.over(text(150, 131, "RANDOLPH-MACON COLLEGE", 7, "#2a2a3a", "700", OLDSERIF),
                                   text(150, 139, "ASHLAND, VIRGINIA", 7, "#2a2a3a", "700", OLDSERIF))))
school("Randolph Macon College - Yellow Jack", face="#f6f7fa", tag_band=INK,
       art=text(34, 60, "RMC", 11, "#f2c230", "900", SERIF, stroke=INK, sw=1) + g(sh.bee("#f2c230", INK, WHITE), 18, 66, 1.3),
       tag=("Randolph-Macon College", "#f2c230", 13, SERIF))
school("Regent University", face="#fbfbfb", head=NAVY, box="#1f2a5a",
       centre=shield(138, 62, 24, 30, "#1f3a8a", "#c9a23a", 1.4) + path("M142 70 L158 86 M158 70 L142 86", "none", stroke="#c9a23a", sw=2) +
       circle(150, 58, 5, "#1f3a8a"),
       tag=("Regent University", "#1f3a8a", 13, OLDSERIF))


def _roanoke(k, layer):
    if layer == "under":
        k.add(mountains(96, "#a8d0e8", [(20, 30), (90, 40), (170, 26), (250, 36)], .9),
              path("M0 112 C80 100 160 116 300 104 L300 140 L0 140 Z", "#a8d84a"), rect(6, 124, 288, 18, "#c8e070", rx=3))


school("Roanoke College", face=grad((0, "#f6f7fa"), (1, "#e4f0f6")), head=INK, box="#2a2a2a", extra=_roanoke,
       art=portico(8, 140, 1.3, "#8a2a1a") + rect(8, 100, 52, 4, "#8a2a1a"),
       tag=("ROANOKE COLLEGE", "#6a2a1a", 10, OLDSERIF))
school("Sentara College of Health Sciences", face="#e4e6ea",
       art=path("M28 54 C32 50 40 50 42 54 C38 58 32 58 28 54 Z", "#e8a82a") + text(34, 68, "SENTARA", 6, "#2a2a3a", "700", OLDSERIF, ls=1) +
       text(34, 76, "College of Health Sciences", 3, "#2a2a3a", "400", OLDSERIF) + text(34, 86, "sentara.edu", 4.4, "#2a2a3a", "700", SANS),
       extra=lambda k, layer: layer == "over" and k.over(text(150, 131, "Sentara College of Health Sciences", 9, "#2a2a3a", "800", SANS),
                                                          text(150, 141, "Est. 1892", 9, "#2a2a3a", "800", SANS)))


def _shenandoah(k, layer):
    if layer == "under":
        k.add(path("M6 6 L120 6 C80 30 70 80 90 124 L294 124 L294 144 L6 144 Z", "#c8202e"))


school("Shenandoah University", face=grad((0, "#bcd4ec"), (.5, "#e8eef4"), (1, "#f4f4f6")), head="#4a5a8a", box="#2a2a2a", extra=_shenandoah,
       art=seal(34, 80, 22, WHITE, "#c8202e", mark=shield(26, 70, 16, 20, WHITE, "#1f2a5a", 1)),
       tag=("SHENANDOAH UNIVERSITY", WHITE, 10, OLDSERIF, None, True))
school("Southwest Virginia Community College", face="#f6f7fa",
       art=path("M12 56 C24 60 34 76 30 96 C26 84 20 70 12 56 Z", "#c8202e") + path("M22 54 C36 60 46 76 44 98 C38 82 30 68 22 54 Z", "#1f2a6b") +
       path("M44 76 L56 72 L48 82 Z", "#1f2a6b"),
       extra=lambda k, layer: layer == "over" and k.over(text(176, 134, "Southwest", 15, "#1f2a5a", "700", OLDSERIF),
                                                          text(176, 141, "Virginia Community College", 5.6, "#1f2a5a", "700", OLDSERIF)))
school("Sweet Briar College", face="#f6f7fa", head="#1f5a3a", box="#1f5a3a", tag_band="#1f5a3a",
       art=seal(34, 78, 20, "#1f5a3a", "#c9a23a", mark=shield(26, 68, 16, 20, "#c8202e") + line(26, 78, 42, 78, "#f2c230", 2)),
       tag=("SWEET BRIAR COLLEGE", "#dfe8e0", 10, OLDSERIF, None, True))
school("Texas A & M University", face="#fbfbfb", dots=True, serial=INK, chars="SUN547",
       art=text(22, 86, "A", 22, INK, "700", SERIF) + text(34, 92, "T", 22, INK, "700", SERIF) + text(46, 86, "M", 22, INK, "700", SERIF),
       tag=("TEXAS A&M UNIVERSITY", INK, 10, OLDSERIF, None, True))
school("The George Washington University (redesign)", face="#f6f7fa",
       art=text(34, 90, "GW", 24, "#c8b070", "700", SCRIPT, stroke="#1f2a5a", sw=1),
       tag=("THE GEORGE WASHINGTON UNIVERSITY", "#1f2a5a", 8.4, CONDENSED))
school("Tidewater Community College", face="#e8e0c0", head="#2a3a5a", box="#2a3a5a",
       art="".join(path(f"M24 {64 + i * 6} C30 {60 + i * 6} 38 {68 + i * 6} 44 {64 + i * 6}", "none", stroke="#2a3a5a", sw=2.6) for i in range(4)) +
       text(34, 98, "TIDEWATER", 5, "#2a3a5a", "800", SANS) + text(34, 104, "COMMUNITY", 5, "#2a3a5a", "800", SANS) + text(34, 110, "COLLEGE", 5, "#2a3a5a", "800", SANS),
       extra=lambda k, layer: layer == "under" and k.add(rect(5, 5, 290, 140, "none", stroke="#8a7a3a", sw=2.4, rx=10)))
school("UNC Tar Heels", face="#fbfbfb",
       art=mono(34, 92, "NC", 26, "#4a9ae0", SERIF, stroke="#1f2a5a", sw=1),
       tag=("UNC TAR HEELS", "#4a9ae0", 14, SANS))
school("United States Air Force Academy", face="#e4e6ea",
       art=path("M6 74 C10 58 24 54 34 62 C44 54 58 58 62 74 L52 70 L46 78 L34 70 L22 78 L16 70 Z", "#6a4a2a") +
       g(eagle_r("#6a4a2a", WHITE, "#f2b62a"), 22, 42, .4) +
       shield(18, 72, 32, 38, "#8ab8e0", "#c9a23a", 1.4) + poly([(26, 104), (34, 80), (42, 104)], "#5a6a8a"),
       tag=("U.S. AIR FORCE ACADEMY", "#1f2a5a", 11, CONDENSED, None, True))
school("United States Military Academy", face="#fbfbfb", dots=True, serial=INK,
       art=path("M12 70 L24 62 L34 70 L44 62 L56 70 L48 76 L20 76 Z", INK) + shield(24, 72, 20, 26, "#c9a23a", INK, 1.4) + line(34, 72, 34, 98, INK, 1.2),
       tag=("U.S. MILITARY ACADEMY", INK, 11, SERIF, None, True))
school("United States Naval Academy", face=grad((0, "#d8eef4"), (1, "#c4e4ee")), dots=True,
       art=seal(34, 82, 18, "#8a9ab8", "#d8eef4", mark=shield(28, 74, 12, 14, "#8a9ab8")) + tower(30, 64, .25, "#8a9ab8"),
       tag=("U.S. NAVAL ACADEMY", "#2a3a5a", 11, OLDSERIF, None, True))
school("Univ of Virginia - Rotunda", face="#fbfbfb",
       art=portico(12, 108, 1.1, "#5a3a2a") + ellipse(34, 66, 14, 8, "#9aa0a8") + rect(10, 104, 48, 4, "#2a6a2a"),
       tag=("UNIVERSITY of VIRGINIA", "#1f2a6b", 11, SANS))
school("Univ of Virginia - Sabre", face="#f2f3f5",
       art=poly([(22, 60), (30, 60), (34, 74), (38, 60), (46, 60), (36, 88), (32, 88)], "#e8582a") +
       path("M12 82 C24 92 44 92 56 82 M12 92 C24 82 44 82 56 92", "none", stroke="#1f2a5a", sw=2),
       tag=("GO HOOS", "#2a2a3a", 15, SANS))
school("Univ of Virginia - Wise", face="#f6f7fa",
       art=rect(18, 50, 32, 62, WHITE, stroke="#5a5a5a", sw=1) + rect(21, 53, 26, 22, "#c8202e") + portico(24, 74, .5, WHITE) +
       text(34, 90, "UVA", 9, "#5a5a5a", "400", OLDSERIF) + text(34, 103, "WISE", 9, "#5a5a5a", "400", OLDSERIF),
       tag=("The University of Virginia's College at Wise", "#c8202e", 6, OLDSERIF))
school("University of Florida", face="#fbfbfb", head=WHITE, box=WHITE, dots=False, tag_band="#1f3ac8",
       extra=lambda k, layer: layer == "under" and k.add(rect(6, 6, 288, 30, "#1f3ac8", rx=3), rect(6, 36, 288, 2, "#f2602a"), rect(6, 122, 288, 2, "#f2602a")),
       art=g(gator_head("#2a8a3a", "#5aa84a"), 4, 62, .9) + text(34, 100, "The Gator Nation", 4.2, INK, "700", SANS),
       tag=("UNIVERSITY OF FLORIDA.", WHITE, 11, SANS))
school("University of Mary Washington", face="#f4f6f8", sx=126,
       art=g(eagle_flying("#1f2a5a"), 232, 46, 1.0),
       tag=("UNIVERSITY OF MARY WASHINGTON", "#2a3a5a", 8.4, OLDSERIF))
school("University of Maryland", face="#fbfbfb",
       art=g(sh.dog_sitting("#c9a23a", "#8a6a2a"), 14, 54, .7) + mono(36, 94, "M", 22, "#c8202e", SERIF, stroke=INK, sw=1),
       tag=("UNIVERSITY OF MARYLAND", "#c8202e", 9.4, OLDSERIF))
school("University of Michigan", face="#fbfbfb", head=INK, box="#2a2a2a",
       art=mono(34, 92, "M", 34, "#f2c230", SERIF, stroke="#1f2a5a", sw=2) + text(34, 104, "GO BLUE", 7, "#1f2a5a", "700", OLDSERIF),
       tag=("UNIVERSITY OF MICHIGAN", "#2a2a3a", 9.4, OLDSERIF))
school("University of Notre Dame", face="#fbfbfb", head="#1f2a8a",
       art=mono(30, 90, "N", 26, "#1f2a5a", SERIF, stroke="#c9a23a", sw=1) + mono(40, 90, "D", 26, "#1f2a5a", SERIF, stroke="#c9a23a", sw=1),
       tag=("UNIVERSITY OF NOTRE DAME", "#1f2a5a", 10, CONDENSED))
school("University of Richmond - Crest", face="#fbfbfb",
       art=text(34, 60, "RICHMOND", 5.6, "#1f2a5a", "700", OLDSERIF) + shield(18, 62, 32, 40, WHITE, "#1f2a5a", 1.2) +
       "".join(rect(20 + (i % 4) * 7, 64 + (i // 4) * 7, 7, 7, "#c8202e") for i in range(16) if (i % 4 + i // 4) % 2 == 0),
       tag=("UNIVERSITY OF RICHMOND", "#1f2a5a", 9.4, OLDSERIF))
school("University of Richmond - Spider", face="#fbfbfb",
       art=ellipse(34, 80, 7, 10, "#1f2a6b") + circle(34, 66, 5, "#1f2a6b") +
       "".join(path(f"M34 78 Q{34 + s * 14} {62 + i * 8} {34 + s * 22} {60 + i * 14}", "none", stroke="#1f2a6b", sw=1.8) for i in range(4) for s in (-1, 1)),
       tag=("RICHMOND SPIDERS", "#1f2a6b", 12, SANS, "italic"))
school("University of South Carolina", face="#e8eaee",
       art=path("M54 62 C44 52 18 56 16 78 C14 100 44 106 54 96 L46 88 C40 94 26 92 26 78 C26 64 42 62 46 70 Z", "#7a1a2a", stroke=INK, sw=1.4) +
       g(sh.dog_sitting("#c8202e", "#7a1a2a"), 24, 64, .5),
       tag=("UNIVERSITY OF SOUTH CAROLINA", INK, 8.4, SANS))
school("University of Tennessee", face="#e4e6ea", tag_band="#f28a2a",
       art=rect(12, 54, 44, 52, "#f28a2a") + mono(34, 98, "T", 40, WHITE, SERIF),
       tag=("THE UNIVERSITY OF TENNESSEE, KNOXVILLE", "#f6d0a8", 6.4, OLDSERIF, None, True))


def _vcu_ram(k, layer):
    if layer == "under":
        k.add(rect(6, 6, 288, 138, "#f2a81e", rx=3), rect(6, 6, 64, 138, INK, rx=3))


school("Virginia Commonwealth - Ram", face="#f2a81e", head=INK, box="#2a2a2a", extra=_vcu_ram,
       art=text(38, 88, "VCU", 18, WHITE, "900", SANS, style="italic", stroke="#f2a81e", sw=1.6),
       tag=("VIRGINIA COMMONWEALTH UNIVERSITY", INK, 6.4, SANS))
school("Virginia Commonwealth - Seal", face="#f2f3f5",
       art=seal(34, 66, 10, "#c8901e", "#f2c26a", mark=portico(28, 72, .3, "#8a5a1a")) + text(34, 94, "VCU", 17, "#f2a81e", "900", SANS),
       tag=("VIRGINIA COMMONWEALTH UNIVERSITY", INK, 6.4, SANS))
school("Virginia Highlands Com College", face="#f2f3f5",
       art=mono(34, 88, "VH", 20, "#5a7a5a", SANS),
       extra=lambda k, layer: layer == "over" and k.over(text(176, 132, "Virginia Highlands", 12, "#2a5a3a", "700", OLDSERIF),
                                                          text(176, 141, "COMMUNITY COLLEGE", 6, "#2a5a3a", "800", SANS, ls=1.4)))
school("Virginia Military Institute", face=grad((0, "#e4f2f6"), (1, "#cfe8f0")), dots=True, sx=130,
       art=mono(262, 98, "VMI", 24, "#c8202e", SERIF, stroke="#c9a23a", sw=1),
       tag=("VIRGINIA MILITARY INSTITUTE", "#c8202e", 8, OLDSERIF, None, True))


def _vsu(k, layer, bottom_band="#f28a2a"):
    if layer == "under":
        k.add(rect(6, 6, 288, 30, "#f28a2a", rx=3), rect(6, 120, 288, 24, bottom_band, rx=3))


school("Virginia State University - Seal", face="#e4e6ea", head="#1f2a5a", box="#2a2a2a", extra=_vsu,
       art=seal(34, 78, 20, "#3a5ab8", WHITE, mark=circle(34, 78, 10, "#3a5ab8") + portico(28, 84, .3, WHITE)),
       tag=("VIRGINIA STATE UNIVERSITY", "#5a2a1a", 8.6, OLDSERIF, None, True))
school("Virginia State University - Trojan", face="#f28a2a", head="#1f2a5a", box="#2a2a2a", extra=lambda k, layer: _vsu(k, layer, "#1f3ab8"),
       art=path("M18 60 C20 48 40 44 50 56 L44 62 L46 92 L22 94 Z", "#1f3ab8") + path("M30 66 C34 60 42 62 44 70 L42 92 L28 92 Z", "#5a3a2a") +
       rect(14, 98, 40, 8, "#1f3ab8") + text(34, 104, "TROJANS", 5.4, "#f28a2a", "900", SANS),
       tag=("VIRGINIA STATE UNIVERSITY", WHITE, 8.6, OLDSERIF, None, True))
school("Virginia Tech - Hokie Bird", face="#e4e6ea",
       art=path("M20 54 C30 46 42 50 42 60 L36 66 C46 70 50 86 44 98 L30 100 L22 86 C14 80 14 64 20 54 Z", "#861f41") +
       path("M42 58 L50 60 L42 64 Z", "#e8862a") + path("M44 70 C52 74 56 86 50 96 L42 90 Z", "#f6f7fa", stroke="#8a8a8a", sw=.8) +
       path("M26 100 L22 110 M34 100 L36 110", "none", stroke="#e8862a", sw=2.4),
       tag=("GO HOKIES", "#1f2a5a", 15, SERIF, None, True))


def _vt_mtn(k, layer):
    if layer == "under":
        k.add(path("M0 80 C40 70 80 84 140 72 C190 64 240 76 300 68 L300 150 L0 150 Z", "#d8a8b0"),
              path("M0 96 C50 88 110 102 170 92 C220 84 260 96 300 90 L300 150 L0 150 Z", "#b86878"),
              path("M0 112 C60 106 140 118 300 108 L300 150 L0 150 Z", "#861f41"),
              "".join(pine(x, 128, 18 + (x % 5) * 2, "#6a1a34") for x in range(10, 300, 13)))
    else:
        k.over(text(178, 136, "VT", 13, WHITE, "900", SERIF, style="italic"), text(212, 131, "VIRGINIA", 6, "#f28a2a", "800", SANS),
               text(206, 139, "TECH", 6, "#f28a2a", "800", SANS))


school("Virginia Tech - Mountains", face="#fbfbfb", extra=_vt_mtn, sx=150)
school("Virginia Tech - School Seal", face="#fbfbfb", dots=True, serial=INK,
       centre=circle(150, 78, 15, "#b8202e") + circle(150, 78, 11, "none", stroke=WHITE, sw=.8) + shield(144, 70, 12, 15, WHITE),
       tag=("TECH", "#1f2a8a", 14, SERIF, None, True))
school("Virginia Tech \"VT\"", face=grad((0, "#f6f7fa"), (1, "#e4e8ee")), head=INK, box="#2a2a2a",
       art=text(34, 92, "VT", 26, "#b8202e", "900", SERIF, style="italic"),
       tag=("GO HOKIES", "#b8202e", 15, SERIF))
school("Virginia Union University", face="#fbfbfb", dots=True, serial=INK,
       art=mono(26, 92, "V", 26, "#5a5a5a", SERIF, stroke=INK, sw=.8) + mono(40, 96, "U", 26, "#5a5a5a", SERIF, stroke=INK, sw=.8) +
       path("M20 62 C24 54 32 58 30 64 M38 58 C44 52 50 58 46 64", "none", stroke="#2a6a2a", sw=2),
       tag=("VIRGINIA UNION UNIVERSITY", "#1f2a5a", 8.6, OLDSERIF, None, True))
school("Virginia Western Community College", face="#e4e6ea",
       art=seal(34, 78, 20, "#1f3a8a", "#e4e6ea", mark=shield(26, 68, 16, 20, WHITE, "#1f3a8a", 1)),
       tag=("WESTERN", "#1f3aa8", 16, SERIF))
school("Washington & Lee University", face=grad((0, "#e4f2f6"), (1, "#cfe8f0")), dots=True,
       centre=shield(140, 64, 20, 26, WHITE, "#2a2a3a", 1) + rect(141, 64, 18, 8, "#5a5a5a") + path("M140 62 L146 52 L150 58 L154 52 L160 62 Z", "#2a2a3a"),
       tag=("WASHINGTON and LEE", "#2a2a3a", 8.4, OLDSERIF))
school("West Virginia University", face="#f2f3f5",
       art=path("M8 58 L20 58 L28 80 L34 64 L40 80 L48 58 L60 58 L44 104 L34 84 L24 104 Z", "#1f3aa8"),
       extra=lambda k, layer: layer == "under" and k.add(rect(108, 126, 136, 16, "#f2d21e")),
       tag=("West Virginia University", "#1f2a5a", 10, OLDSERIF))
school("William & Mary", face="#e8eaee",
       art=path("M14 70 C20 60 30 66 34 78 C38 66 48 60 54 70 C50 90 40 98 34 100 C28 98 18 90 14 70 Z", "none", stroke="#1f6a3a", sw=2.4) +
       path("M26 62 L30 54 L34 60 L38 54 L42 62 Z", "#1f6a3a"),
       tag=("WILLIAM & MARY", "#1f5a3a", 13, SERIF))


def _wm_athletic(k, layer):
    if layer == "under":
        k.add(rect(6, 6, 288, 116, "#f2b21e", rx=3), rect(6, 6, 74, 116, "#1f6a3a", rx=3))


school("William & Mary - Athletic (redesign)", face="#fbfbfb", head="#1f5a3a", box="#1f5a3a", extra=_wm_athletic, sx=196,
       art=text(34, 78, "W", 18, "#f2b21e", "900", SERIF) + text(42, 88, "&", 12, "#f2b21e", "900", SERIF) + text(48, 100, "M", 18, "#f2b21e", "900", SERIF),
       tag=("WILLIAM & MARY", "#1f5a3a", 13, SANS))
school("Wytheville Community College", face="#fbfbfb", tag_band="#9a1a3a",
       art=poly([(8, 98), (22, 80), (30, 90), (40, 72), (58, 98)], "#9a1a3a"),
       tag=("WYTHEVILLE COMMUNITY COLLEGE", WHITE, 7.4, SANS, None, True))
