"""West Virginia specialty plates, drawn against the WV DMV's plate
collections (dmv.wv.gov/license-plate-collection-special-plates, Dec 2026)
and its plate poster PDF (PLATE-POSTERS.pdf on webapps.transportation.wv.gov).

West Virginia has two frames. Most organization, college and military plates
are white with "West Virginia" in heavy navy (or black) Times along the top
between two bolt holes, a tall navy serial with the plate's class letters
stacked at its right or left, the sponsor's emblem at the left and the plate's
name along the bottom. The rest use the standard plate's frame: a navy band
with "West Virginia" in gold, a gold rule under it, and navy and gold stripes
either side of the bottom line.

This module holds the frames, the shared shapes and the general-interest
plates (state themes, wildlife, causes). Organization and college plates are
in `wv_orgs.py`, military plates in `wv_military.py`.

Logos and emblems are never traced: they become lettering in the sponsor's
colours, a ring seal, a shield or a generic shape."""

import math

from kit import (OLDSERIF, SANS, SCRIPT, SERIF, circle, drawn, ellipse, g, hills, line, mountains, path,
                 pine, poly, rect, star, text)
import shapes as sh

WV = "West Virginia"
NAVY = "#1c2a6e"
INK = "#141414"
WHITE = "#ffffff"
GOLD = "#e8a52a"
RED = "#d42a2a"
BLUE = "#2a5ab0"
GREEN = "#2f7a3a"
HOLE = "#8e8e8e"


def wv(design):
    return drawn(WV, design)


# ------------------------------------------------------------------ shared shapes

WV_PTS = [(52, 0), (57, 0), (57, 22), (76, 22), (79, 26), (86, 22), (92, 20), (100, 23), (96, 28), (90, 30), (86, 36),
          (80, 35), (76, 44), (68, 54), (62, 66), (54, 76), (46, 86), (34, 96), (22, 94), (14, 86), (6, 78), (0, 68),
          (4, 58), (12, 50), (18, 44), (26, 36), (34, 30), (42, 26), (48, 18), (51, 8)]


def wv_map(x, y, w, fill, stroke=None, sw=None):
    """West Virginia's outline with both panhandles, `w` wide (0.96w tall), top-left at (x, y)."""
    s = w / 100
    return poly([(x + px * s, y + py * s) for px, py in WV_PTS], fill, stroke=stroke, sw=sw)


def us_flag(x, y, w, h):
    out = rect(x, y, w, h, WHITE) + "".join(rect(x, y + i * h / 13, w, h / 13 + .15, "#c8202e") for i in range(0, 13, 2))
    out += rect(x, y, w * .4, h * 7 / 13, "#1f3a8a")
    out += "".join(circle(x + w * .4 * (i + .5) / 5, y + h * 7 / 13 * (j + .5) / 4, h * .025, WHITE) for i in range(5) for j in range(4))
    return out


def wv_flag(x, y, w, h):
    """The state flag: a white field with a blue border and a seal in the middle."""
    return (rect(x, y, w, h, WHITE, stroke="#1f3a8a", sw=h * .1) + circle(x + w / 2, y + h / 2, h * .26, "none", stroke="#1f3a8a", sw=.8) +
            circle(x + w / 2, y + h / 2, h * .12, "#3a6a3a"))


def flags(x=214, y=42, s=1.0):
    """The U.S. and state flags crossed on two poles, as on the medal plates: about 70x44."""
    out = (line(18, 4, 34, 44, INK, 1.4) + line(46, 4, 30, 44, INK, 1.4) +
           g(us_flag(0, 0, 24, 15), 2, 6, 1, rotate=-12) + g(wv_flag(0, 0, 24, 15), 44, 2, 1, rotate=10))
    return g(out, x, y, s)


def seal(cx, cy, r, ring, field=WHITE, mark="", edge=None, dots=None):
    """A ring seal with a dotted band where its lettering runs."""
    out = circle(cx, cy, r, ring, stroke=edge, sw=r * .06 if edge else None)
    out += circle(cx, cy, r * .7, field)
    d = dots or field
    out += "".join(circle(cx + r * .85 * math.cos(a / 10), cy + r * .85 * math.sin(a / 10), r * .035, d) for a in range(0, 63, 3))
    return out + mark


def shield(x, y, w, h, fill, stroke=None, sw=1.4):
    return path(f"M{x} {y} L{x + w} {y} L{x + w} {y + h * .55} C{x + w} {y + h * .82} {x + w * .7} {y + h * .94} {x + w / 2} {y + h} "
                f"C{x + w * .3} {y + h * .94} {x} {y + h * .82} {x} {y + h * .55} Z", fill, stroke=stroke, sw=sw)


# ------------------------------------------------------------------ frames

def holes(k, top=22, bottom=129, xs=(67, 233), c=HOLE):
    k.add(*(circle(x, y, 2.4, c) for x in xs for y in (top, bottom) if y))


def head(k, fill=NAVY, y=37, size=29, family=OLDSERIF, weight="900", sx=.86, stroke=None, sw=None, x=150, body="West Virginia",
         style=None, ls=0):
    if stroke is None and weight == "900":
        stroke, sw = fill, 1.3  # the dies are heavier than any system bold
    k.add(text(x, y, body, size, fill, weight, family, ls=ls, sx=sx, stroke=stroke, sw=sw, style=style))


def number(k, chars, x=158, fill=NAVY, y=101, size=70, sx=.7, family=SANS, weight="400"):
    k.serial(x, y, size, fill, chars=chars, sx=sx, family=family, ls=3, weight=weight)


def stack(k, letters, x, fill=NAVY, y=64, size=27, gap=31, sx=.95):
    k.over(*(text(x, y + i * gap, ch, size, fill, "700", SANS, sx=sx) for i, ch in enumerate(letters)))


def std_band(k, tag=None, tfill=NAVY, tsize=15, tfamily=OLDSERIF, tstyle=None, stripes=True, head_fill=GOLD, sx=.9):
    """The standard plate's frame: navy band, gold name, gold rule, bottom stripes."""
    k.add(rect(8, 9, 284, 27, NAVY), rect(8, 39, 284, 2.6, GOLD))
    k.add(circle(48, 17, 2.2, "#d8d8d8"), circle(252, 17, 2.2, "#d8d8d8"))
    head(k, head_fill, 32, 25, OLDSERIF, "700", sx)
    if stripes:
        for x0, x1 in ((8, 64), (236, 292)):
            k.add(rect(x0, 122, x1 - x0, 2.6, NAVY), rect(x0, 126.5, x1 - x0, 2.6, GOLD), rect(x0, 131, x1 - x0, 2.6, NAVY))
    if tag:
        k.tag(tag, 132, tsize, tfill, tfamily, "700", .3, tstyle, fit=164)


def plate(design, art="", letters="", side="right", tag=None, *, tsize=16, tfill=RED, tfamily=SANS, tweight="800",
          tstyle=None, tls=.6, ty=131, band=None, hfill=NAVY, hfamily=OLDSERIF, hstroke=None, hsize=29, sfill=NAVY, face=WHITE,
          digits=4, chars=None, cx=None, lx=None, under="", over="", std=False, std_tag=None, std_tfill=NAVY, std_tstyle=None,
          ssize=70, ssx=.76, holes_on=True, lfill=None):
    """Register one plate on the white frame (or, with std, the standard frame).
    `art` is painted after the header; `under` before it; `over` above the serial.
    Letters stack at the serial's right (side="right") or left (side="left")."""
    def draw(k):
        k.face = face(k) if callable(face) else face
        if under:
            k.add(under(k) if callable(under) else under)
        if std:
            std_band(k, std_tag, std_tfill, tstyle=std_tstyle)
        else:
            if holes_on:
                holes(k)
            head(k, hfill, family=hfamily, stroke=hstroke, sw=.8 if hstroke else None, size=hsize)
        if band:
            k.add(rect(*band))
        if art:
            k.add(art(k) if callable(art) else art)
        ch = chars or k.number(digits)
        if side == "right":
            x = cx or 158
            number(k, ch, x, sfill, size=ssize, sx=ssx)
            if letters:
                stack(k, letters, lx or 260, lfill or sfill)
        elif side == "left":
            x = cx or 196
            number(k, ch, x, sfill, size=ssize, sx=ssx)
            if letters:
                stack(k, letters, lx or 104, lfill or sfill)
        else:
            number(k, ch, cx or 160, sfill, size=ssize, sx=ssx)
        if tag:
            k.tag(tag, ty, tsize, tfill, tfamily, tweight, tls, tstyle, fit=200)
        if over:
            k.over(over(k) if callable(over) else over)
    draw.__name__ = "wv_" + "".join(c for c in design.lower() if c.isalnum())
    return wv(design)(draw)


# ------------------------------------------------------------------ the first eight (existing rows)

def scene_tag(k, body, fill=WHITE, edge="#2a2a2a", size=15, y=139):
    k.tag(body, y, size, fill, OLDSERIF, "700", .3, stroke=edge, sw=1.6)


@wv("Wildlife: White-tailed Deer buck")
def deer(k):
    k.face = k.lin([(0, "#e8d2a8"), (.4, "#d89a5a"), (.7, "#b8c8a0"), (1, "#9ab8c8")])
    k.add(ellipse(80, 30, 70, 22, "#c8602a", .55), ellipse(230, 40, 80, 24, "#d88a3a", .5), ellipse(170, 60, 90, 16, "#a8b87a", .5),
          path("M60 120 C120 100 200 104 300 96 L300 150 L60 150 Z", "#e8eef0", .85),
          path("M70 132 C130 118 210 122 300 114", "none", stroke="#8ab0c8", sw=3, opacity=.7))
    k.add(g(sh.deer_head("#8a5a2a", "#efe4cc", "#d8c098"), -14, 14, 1.25), path("M0 150 L0 112 C20 104 44 110 70 150 Z", "#6a4a2a"))
    head(k, INK, 33, 27, sx=.84)
    number(k, k.number(4), 188, INK)
    stack(k, "WL", 112, INK)
    k.tag("Wild, Wonderful", 140, 15, INK, OLDSERIF, "700", .3)


@wv("Wildlife: Bluebird")
def bluebird(k):
    k.face = k.lin([(0, "#eaf4f8"), (.55, "#d8ecd0"), (1, "#7ab84a")])
    k.add(mountains(96, "#9ac0a8", [(60, 26), (130, 34), (200, 22), (260, 30)], .8),
          hills(104, "#6aa83a", 6, 1.2), hills(116, "#4a8a2a", 5, 2.4),
          rect(42, 104, 16, 46, "#6a4a2a"), rect(40, 102, 20, 4, "#5a3a1a"))
    k.add(g(sh.bluebird_branch(), -14, 8, 1.6))
    head(k, GREEN, 33, 27, sx=.84)
    number(k, k.number(4), 194, INK)
    stack(k, "BB", 114, INK)
    scene_tag(k, "Wild Wonderful", "#f6f0d8", "#4a6a2a")


@wv("Friends of Coal")
def friends_of_coal(k):
    k.face = "#101010"
    holes(k, c="#5a5a5a")
    head(k, WHITE, 34, 27, sx=.84)
    k.add(ellipse(42, 76, 34, 22, WHITE), ellipse(42, 76, 30, 18.5, "#101010"), ellipse(42, 76, 28, 17, WHITE),
          text(44, 74, "Friends", 12, "#2a5ab0", "800", SANS), text(40, 86, "of Coal", 10, "#1c2a6e", "800", SANS))
    number(k, k.number(4), 196, WHITE)
    stack(k, "FC", 106, WHITE)
    k.tag("Coal Keeps the Lights On!", 135, 12, WHITE, SANS, "700", .2)


@wv("In God We Trust")
def in_god(k):
    k.face = WHITE
    k.add(rect(8, 9, 284, 22, NAVY), path("M8 9 L60 9 L40 31 L8 31 Z", "#3a5ab8"), path("M240 9 L292 9 L292 31 L262 31 Z", "#3a5ab8"),
          rect(8, 33, 284, 2, "#c9a23a"), rect(8, 123, 284, 2, "#c9a23a"))
    k.add(text(150, 28, "WEST VIRGINIA", 19, WHITE, "700", OLDSERIF, ls=1, sx=.92))
    k.add(wv_map(4, 44, 84, "#2a2a8a", stroke="#c9a23a", sw=1.2), star(48, 84, 10, "#c9a23a"),
          line(26, 98, 36, 40, "#6a4a2a", 1.2), line(42, 98, 50, 38, "#6a4a2a", 1.2),
          g(us_flag(0, 0, 18, 11), 18, 44, 1, rotate=-14), g(wv_flag(0, 0, 18, 11), 46, 38, 1, rotate=6))
    number(k, k.number(4), 206, INK)
    stack(k, "IG", 118, INK)
    k.tag("IN GOD WE TRUST", 137, 14, "#c8202e", OLDSERIF, "900", 1)


@wv("Back the Blue")
def back_blue(k):
    k.face = WHITE
    k.add(rect(8, 9, 284, 25, NAVY), rect(8, 118, 284, 22, NAVY), circle(48, 18, 2.2, "#d8d8d8"), circle(252, 18, 2.2, "#d8d8d8"),
          circle(48, 129, 2.2, "#d8d8d8"), circle(252, 129, 2.2, "#d8d8d8"))
    head(k, WHITE, 31, 24, sx=.86)
    k.add(text(36, 52, "SUPPORT LOCAL", 5.2, "#2a5ab0", "800", SANS), text(36, 58, "LAW ENFORCEMENT", 5.2, "#2a5ab0", "800", SANS),
          wv_map(6, 60, 64, "#1f3a8a"),
          path("M10 92 C24 80 40 74 70 70", "none", stroke="#c8202e", sw=3.2), path("M12 100 C26 88 44 82 72 78", "none", stroke="#c8202e", sw=3.2),
          path("M14 84 C26 74 40 70 64 64", "none", stroke=WHITE, sw=2.4), star(22, 76, 3, WHITE), star(32, 72, 3, WHITE))
    number(k, k.number(4), 196, INK)
    stack(k, "BL", 112, INK)
    k.add(line(84, 132, 100, 132, "#7ab0e8", 2), line(200, 132, 216, 132, "#7ab0e8", 2))
    k.tag("Back the Blue", 136.5, 15, WHITE, OLDSERIF, "700", .3, "italic")


@wv("Whitewater Rafting")
def whitewater(k):
    k.face = k.lin([(0, "#3a5a3a"), (.35, "#5a7a5a"), (.55, "#c8d8e0"), (1, "#7a9ab0")])
    k.add(path("M0 0 L300 0 L300 40 C220 50 120 40 0 46 Z", "#2a4a2a", .7),
          *(ellipse(40 + (i * 37) % 260, 70 + (i * 17) % 60, 18, 4, WHITE, .75) for i in range(14)),
          path("M4 112 C20 104 54 104 72 112 L66 122 L10 122 Z", "#e8c02a"),
          *(circle(18 + i * 12, 100, 4, "#c8202e") for i in range(4)), *(rect(14 + i * 12, 104, 8, 8, "#e8622a") for i in range(4)))
    head(k, WHITE, 30, 21, SERIF, "400", .9, stroke="#2a2a2a", sw=.6, body="WEST VIRGINIA", ls=2)
    number(k, k.number(4), 196, INK)
    stack(k, "WR", 112, INK)
    k.tag("almost heaven", 138, 14, "#2a2a2a", SCRIPT, "400", .8)


@wv("Protect Pollinators")
def pollinators(k):
    k.face = "#f8f8f4"
    for cx, cy, r in ((28, 48, 26), (250, 60, 22), (280, 120, 20), (40, 132, 18), (150, 140, 14)):
        k.add(*(ellipse(cx + r * .6 * math.cos(math.radians(a)), cy + r * .6 * math.sin(math.radians(a)), r * .5, r * .18, "none",
                        rotate=a) for a in range(0, 360, 30)))
        k.add(*(path(f"M{cx} {cy} L{cx + r * math.cos(math.radians(a)):.1f} {cy + r * math.sin(math.radians(a)):.1f}", "none",
                     stroke="#9a9a9a", sw=.6) for a in range(0, 360, 30)), circle(cx, cy, r * .2, "#cacaca"))
    k.add(g(sh.bee("#e8b030", "#3a2a14", "#e8eef0"), 8, 42, 3.6))
    head(k, k.lin([(0, "#e8822a"), (.5, "#d8282a"), (1, "#c82a6a")], x2=1, y2=0), 33, 27, sx=.84, stroke=WHITE, sw=.5)
    number(k, k.number(4), 194, INK)
    stack(k, "BE", 114, INK)
    k.tag("Protect Pollinators", 138, 16, "#4a6a1a", SCRIPT, "700", .3)


@wv("Eastern Elk")
def elk(k):
    k.face = k.lin([(0, "#dfe8f2"), (.6, "#b8c8d8"), (1, "#8aa0b8")])
    k.add(mountains(110, "#7a8ab0", [(80, 40), (160, 30), (240, 48), (290, 34)], .8),
          mountains(124, "#5a7a5a", [(60, 20), (140, 30), (220, 18), (280, 26)]),
          rect(0, 124, 300, 26, "#c88a3a"), *(pine(170 + i * 22, 126, 20, "#c8602a") for i in range(6)))
    k.add(g(sh.buck("#6a3a1a", "#d8c098", "#d8b88a"), -6, 30, 1.4))
    head(k, GREEN, 33, 27, sx=.84)
    number(k, k.number(4), 196, INK)
    stack(k, "WE", 114, INK)
    scene_tag(k, "Wild Wonderful", "#f6f0d8", "#4a3a1a")


# ------------------------------------------------------------------ general interest, in the DMV's order

@wv("9-11 Commemorative")
def nine_eleven(k):
    k.face = WHITE
    k.add(path("M8 9 L292 9 L292 34 C220 26 140 44 8 40 Z", "#c8202e"), path("M8 9 L120 9 L110 28 C80 34 40 38 8 40 Z", "#1f3a8a"),
          *(star(18 + (i % 5) * 20, 16 + (i // 5) * 10, 3, WHITE) for i in range(10)),
          path("M120 22 C180 14 240 26 292 18 L292 26 C240 34 180 22 120 30 Z", WHITE))
    head(k, INK, 34, 26, sx=.84, stroke=WHITE, sw=1.2)
    k.add(text(46, 76, "We will not", 14, "#3a3a3a", "400", SCRIPT), text(48, 94, "Forget...", 14, "#3a3a3a", "400", SCRIPT))
    number(k, k.number(4), 214, INK)
    k.over(text(132, 66, "9", 26, INK, "700", SANS), text(132, 96, "11", 24, INK, "700", SANS, sx=.8))
    k.add(rect(268, 120, 14, 3, INK))
    k.tag("September 11, 2001", 137, 17, "#2a2a2a", SCRIPT, "700", .3)


@wv("Breast Cancer Awareness")
def breast_cancer(k):
    k.face = k.lin([(0, "#d8d8d8"), (.27, "#f0f0f0"), (.28, WHITE)], x2=1, y2=0)
    k.add(rect(76, 9, 3, 132, "#3a3a3a"), wv_map(236, 12, 38, "#e8607a"),
          path("M38 50 C26 30 52 20 52 40 C52 54 40 70 26 118 L18 114 C30 76 44 58 44 46 C44 34 32 38 38 50 Z", "#f2a8b8", stroke="#c8607a", sw=1),
          path("M46 50 C58 70 66 90 72 116 L64 118 C58 96 50 76 38 56 Z", "#f2a8b8", stroke="#c8607a", sw=1))
    k.add(text(176, 36, "West Virginia", 26, "#e04a6a", "900", OLDSERIF, sx=.84, stroke="#7a1a2a", sw=.5))
    holes(k, xs=(120, 250))
    number(k, k.number(4), 206, INK)
    stack(k, "CA", 112, INK)
    k.add(rect(258, 120, 12, 3, INK))
    k.tag("Breast Cancer Awareness", 136, 15, "#3a3a3a", SCRIPT, "400", .2, x=150)


@wv("Character Education")
def character_ed(k):
    k.face = WHITE
    cols = ("#2a8ad8", "#e8322a", "#f2c230", "#3aa83a", "#2a8ad8", "#e8322a")
    for i, (x, y) in enumerate(((272, 22), (286, 56), (244, 134), (280, 132), (16, 138), (214, 138), (96, 136))):
        k.add(sh.puzzle(x, y, 9, cols[i % len(cols)], i * 30))
    k.add(path("M4 40 C2 20 30 16 44 30 C58 16 84 22 80 50 C78 84 64 112 44 118 C24 112 6 84 4 40 Z", "#e02a2a"),
          path("M44 30 C42 20 46 12 52 8", "none", stroke="#5a3a1a", sw=3), ellipse(58, 12, 10, 5, "#3a9a3a", rotate=-20))
    for i, w in enumerate(("Citizenship", "Respect", "Trustworthiness", "Responsibility", "Caring", "Fairness")):
        k.add(text(38, 58 + i * 10, w, 7.4 if len(w) < 12 else 6, WHITE, "800", SANS))
    k.add(text(170, 36, "West Virginia", 26, "#e02a2a", "900", OLDSERIF, sx=.84, stroke="#7a1a1a", sw=.6))
    number(k, k.number(4), 212, NAVY)
    stack(k, "CE", 116, NAVY)
    k.tag("Character Education", 138, 16, "#e02a2a", OLDSERIF, "900", .3, stroke="#5a1a1a", sw=.4)


@wv("Cure Childhood Cancer")
def childhood_cancer(k):
    k.face = k.lin([(0, "#f6e08a"), (.45, "#e8a84a"), (.75, "#c8783a"), (1, "#4a6a3a")])
    k.add(ellipse(150, 70, 120, 26, "#f8f0c0", .6), hills(122, "#3a5a2a", 8, .4), pine(262, 130, 40, "#2a4a1a"),
          path("M286 9 L292 9 L292 32 L250 9 Z", "#f2d21e"), text(272, 20, "Unite & Fight", 6, INK, "700", SANS, rotate=30),
          path("M30 120 C40 90 56 64 42 40 C34 26 18 30 22 46 C26 62 44 80 62 120 L52 120 C40 94 26 76 20 58 C16 40 30 22 46 34 "
               "C60 46 54 74 40 120 Z", "#f2c230", stroke="#c88a1a", sw=1),
          wv_map(28, 40, 20, INK), text(22, 114, "WVKids", 7, "#2a2a2a", "800", SANS),
          text(24, 122, "CANCER", 4.6, "#2a2a2a", "700", SANS), text(24, 127, "CRUSADERS", 4.6, "#2a2a2a", "700", SANS))
    k.add(text(164, 36, "West Virginia", 25, NAVY, "400", SANS, sx=.9))
    number(k, "CC" + k.number(4), 194, INK, sx=.72)
    k.tag("Cure Childhood Cancer", 134, 16, "#f2d21e", SANS, "400", .3, stroke="#3a3a1a", sw=.4)


@wv("Educator")
def educator(k):
    k.face = WHITE
    holes(k)
    head(k, INK, 37, 28, sx=.84)
    k.add(circle(28, 84, 22, "#d8202a"), circle(48, 84, 22, "#d8202a"), path("M38 62 C36 56 38 52 40 48", "none", stroke="#4a2a1a", sw=2.4),
          ellipse(28, 52, 12, 6, "#3a9a3a", rotate=-25), ellipse(30, 78, 6, 12, "#f28a8a", .4))
    k.add(rect(14, 116, 272, 15, "#f2d21e", stroke=INK, sw=.8), *(line(20 + i * 8, 116, 20 + i * 8, 120 + (i % 2) * 3, INK, .6) for i in range(34)))
    number(k, k.number(4), 160, INK)
    stack(k, "ED", 262, INK)
    k.tag("Education is a great investment", 128, 10.5, INK, OLDSERIF, "700", .2)


@wv("FFA - 4H")
def ffa_4h(k):
    k.face = "#f8f8f6"
    std_band(k, "Wild, Wonderful", tsize=17)
    k.add(seal(30, 66, 18, "#c9a23a", "#e8d28a", text(30, 70, "FFA", 9, "#1f3a8a", "900", SANS), edge="#6a5418"))
    for dx, dy in ((-7, -7), (7, -7), (-7, 7), (7, 7)):
        k.add(circle(50 + dx, 100 + dy, 8, "#2a8a3a"), text(50 + dx, 103 + dy, "H", 7, WHITE, "900", SANS))
    number(k, k.number(4), 206, NAVY)
    stack(k, "BR", 118, NAVY)


@wv("Organ Donor")
def organ_donor(k):
    k.face = "#f8f8f6"
    std_band(k, "ORGAN DONORS SAVE LIVES", tsize=12, tfamily=OLDSERIF)
    k.add(rect(10, 46, 64, 68, INK), rect(13, 49, 58, 26, "#3a8ab0"), rect(13, 77, 58, 34, "#8ac83a"),
          text(42, 68, "DONATE", 12, INK, "900", SANS, sx=.9), text(42, 104, "LIFE", 24, INK, "900", SANS, sx=.9),
          path("M38 80 C44 76 48 82 42 84 C38 86 36 82 40 80", "none", stroke=INK, sw=1))
    number(k, k.number(4), 202, NAVY)
    stack(k, "DL", 112, NAVY)


@wv("United We Stand")
def united(k):
    k.face = "#f8f8f6"
    std_band(k, "UNITED WE STAND", tsize=15, tfamily=OLDSERIF)
    k.add(wv_map(14, 40, 100, "#f2c230", stroke="#c88a1a", sw=1),
          g(us_flag(0, 0, 40, 26), 12, 64, 1, rotate=-10))
    number(k, k.number(4), 206, NAVY)
    stack(k, "US", 118, NAVY)


@wv("Wildlife - Box Turtle")
def box_turtle(k):
    k.face = k.lin([(0, "#e8d89a"), (.5, "#a8b85a"), (1, "#6a7a2a")], x2=1, y2=1)
    k.add(*(line(160 + i * 26, 0, 150 + i * 30, 150, "#8a6a3a", 3, .5) for i in range(6)),
          ellipse(240, 60, 50, 40, "#d8c86a", .5))
    k.add(path("M0 150 L0 90 C10 60 50 50 80 64 C110 78 124 110 130 150 Z", "#5a4a1a"),
          *(poly([(20 + i * 22, 96 + (i % 2) * 14), (32 + i * 22, 90 + (i % 2) * 14), (40 + i * 22, 104 + (i % 2) * 14), (28 + i * 22, 112 + (i % 2) * 14)],
                 "#e8a02a") for i in range(5)),
          path("M2 60 C10 40 40 36 56 52 C64 62 58 78 44 80 C30 82 10 78 2 70 Z", "#8a7a3a"),
          circle(34, 56, 8, "#e8622a"), circle(34, 56, 4, INK), circle(32, 54, 1.4, WHITE),
          path("M6 70 C14 74 22 74 28 70", "none", stroke="#3a2a1a", sw=1.4))
    head(k, "#e8822a", 33, 27, sx=.84, stroke="#7a2a1a", sw=.6)
    number(k, k.number(4), 206, INK)
    stack(k, "T", 126, INK)
    k.tag("Wild and Wonderful", 140, 15, "#f6e8a8", SCRIPT, "700", .2, stroke="#4a3a1a", sw=.6)


@wv("Wildlife - Brook Trout")
def brook_trout(k):
    k.face = k.lin([(0, "#e8f0e8"), (.6, "#c8dce0"), (1, "#a8c0c8")])
    k.add(*(ellipse(60 + (i * 47) % 240, 40 + (i * 29) % 90, 22, 8, "#e8eef0", .8) for i in range(10)),
          *(ellipse(80 + (i * 53) % 220, 120 + (i * 7) % 20, 12, 6, "#c8c8c0") for i in range(8)))
    k.add(g(sh.trout("#5a6a3a", "#e8642a", "#f2d23a"), 46, 26, .36, rotate=70))
    head(k, "#e8622a", 33, 27, sx=.84, stroke="#7a2a1a", sw=.6)
    number(k, k.number(4), 206, INK)
    stack(k, "BT", 114, INK)
    k.tag("Wild Wonderful", 138, 17, "#3a3a2a", OLDSERIF, "700", .3)
