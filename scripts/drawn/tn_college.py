"""Tennessee's collegiate plates added in Dec 2026, drawn against the
Department of Revenue's plate gallery (tn.gov/revenue/title-and-registration/
license-plates/available-license-plates/collegiate-plates/). The first
fourteen Tennessee schools are in `tn.py`, with the `_college` layout reused
here.

School marks are lettering in the school's colours or a generic shape (a
shield, a paw print, a column front, a gator, a boar); no logo is traced and
the profile on the Lincoln Memorial plate is an anonymous bust."""

import math

from kit import (BLOCK, CONDENSED, OLDSERIF, SANS, SCRIPT, SERIF, SLAB, circle, decals, ellipse, g, line, path, poly,
                 rect, star, text)
import shapes as sh
from tn import _college, letter, tn

INK = "#141414"
GREY = "#9aa3ad"


def cos(deg):
    return math.cos(math.radians(deg))


def sin(deg):
    return math.sin(math.radians(deg))


def stacked(k, x, pair, y=72, size=26, fill=INK, gap=30):
    """Two letters one above the other, set apart from the serial."""
    k.over(text(x, y, pair[0], size, fill, "700", SANS, sx=.8), text(x, y + gap, pair[1], size, fill, "700", SANS,
                                                                      sx=.8))


def shield(x, y, w, h, fill, stroke=None, sw=None):
    return path(f"M{x} {y} L{x + w} {y} L{x + w} {y + h * .55} C{x + w} {y + h * .8} {x + w / 2} {y + h} {x + w / 2} "
                f"{y + h} C{x + w / 2} {y + h} {x} {y + h * .8} {x} {y + h * .55} Z", fill, stroke=stroke, sw=sw)


@tn("University of Alabama")
def alabama(k):
    k.face = "#eeeeee"
    k.add(rect(0, 0, 300, 36, "#9e1b32"), rect(0, 116, 300, 34, "#9e1b32"), decals("#c87a8a", bl=True))
    k.head("• TENNESSEE •", 28, 24, "#ffffff", OLDSERIF, "400", 1)
    k.add(rect(26, 52, 46, 54, "#9e1b32", stroke="#ffffff", sw=1.4),
          text(49, 96, "A", 46, "#ffffff", "400", SCRIPT, style="italic"))
    k.serial(120, 106, 56, INK, chars="00", sx=.68)
    k.over(text(240, 106, "00", 56 * 1.16, INK, "700", SANS, sx=.68))
    k.over(text(180, 72, "A", 24, INK, "700", SANS, sx=.8), text(180, 100, "L", 24, INK, "700", SANS, sx=.8))
    k.tag("THE UNIVERSITY OF ALABAMA", 140, 13, "#ffffff", OLDSERIF, "400", 0.6, x=158)


@tn("University of Arkansas")
def arkansas(k):
    k.face = "#f6f7fa"
    k.add(decals(GREY, bl=True))
    k.head("TENNESSEE", 32, 28, INK, OLDSERIF, "400", 0.4, x=170)
    k.add(path("M10 74 C20 62 40 58 62 60 C74 56 84 60 92 68 L100 74 L92 76 C86 86 76 92 64 90 L58 100 L52 92 "
               "C44 94 34 92 28 88 L20 100 L18 86 C14 84 10 80 10 74 Z", "#c8202e"),
          circle(88, 70, 1.6, INK))
    k.serial(226, 106, 58, INK, chars="0000", stack="UA", sx=.7)
    k.tag("UNIVERSITY OF ARKANSAS", 138, 15, "#c8202e", OLDSERIF, "400", 0.4, x=166)


@tn("Auburn University")
def auburn(k):
    k.face = "#f6f7fa"
    k.add(decals(GREY, bl=True, tr=False))
    k.head("TENNESSEE", 32, 28, INK, OLDSERIF, "400", 0.4)
    k.add(letter(50, 100, "AU", 40, "#e86a1e", "#0c2340", BLOCK))
    k.serial(176, 104, 58, INK, chars="0000", sx=.7)
    k.over(text(268, 70, "A", 26, "#0c2340", "700", SANS, sx=.8), text(268, 100, "U", 26, "#0c2340", "700", SANS,
                                                                       sx=.8))
    k.tag("AUBURN", 136, 26, "#e86a1e", SLAB, "900", 0.4, x=150, stroke="#0c2340", sw=1.6)
    k.tag("UNIVERSITY", 146, 7, "#0c2340", SANS, "800", 2)


@tn("Carson-Newman University")
def carson_newman(k):
    k.face = k.lin([(0, "#f6b26a"), (.5, "#e8822a"), (1, "#f6b26a")], 0, 0, 1, 0)
    k.add(rect(0, 0, 300, 36, "#1c2a5a"), rect(0, 112, 300, 38, "#1c2a5a"),
          g(sh.eagle_head("#ffffff", "#ffffff", "#e8a02a"), 6, 40, 1.15), decals("#5a6a8a", bl=True))
    k.head("TENNESSEE", 27, 22, "#ffffff", OLDSERIF, "400", 1)
    k.serial(196, 104, 58, INK, chars="0000", stack="CN", sx=.7)
    k.tag("CARSON-NEWMAN", 136, 22, "#ffffff", CONDENSED, "800", 0)
    k.tag("UNIVERSITY", 147, 8, "#3a4a7a", SANS, "600", 4)


@tn("Christian Brothers University")
def cbu(k):
    k.face = "#ffffff"
    k.add(rect(0, 0, 300, 36, "#b8b8b8"), rect(0, 112, 300, 38, "#e0202a"), decals("#8a8a8a", bl=True))
    k.head("TENNESSEE", 29, 24, "#ffffff", SANS, "800", 0.4)
    k.add(rect(24, 58, 30, 28, "#e0202a"), poly([(20, 60), (39, 46), (58, 60)], "#e0202a"), rect(35, 40, 8, 8, "#e0202a"),
          rect(32, 66, 6, 20, "#ffffff"), text(36, 102, "CBU", 20, "#e0202a", "900", SANS))
    k.serial(150, 104, 58, INK, chars="000", sx=.7)
    k.over(text(216, 72, "C", 26, INK, "700", SANS, sx=.8), text(216, 100, "B", 26, INK, "700", SANS, sx=.8),
           text(252, 104, "U", 58 * 1.16, INK, "700", SANS, sx=.7))
    k.tag("CHRISTIAN BROTHERS UNIVERSITY", 135, 11, "#ffffff", SANS, "800", 0.4)


@tn("Clemson University")
def clemson(k):
    k.face = "#f6f7fa"
    k.add(decals(GREY, bl=True))
    k.head("TENNESSEE", 30, 26, INK, OLDSERIF, "400", 0.4, x=180)
    k.add(ellipse(42, 82, 18, 16, "#f56600"), ellipse(20, 60, 6, 8, "#f56600", rotate=-20),
          ellipse(34, 52, 6, 8, "#f56600"), ellipse(50, 52, 6, 8, "#f56600"), ellipse(64, 60, 6, 8, "#f56600",
                                                                                     rotate=20))
    k.serial(214, 104, 58, INK, chars="0000", stack="CL", sx=.7)
    k.tag("Clemson University", 138, 17, "#1f1f3a", OLDSERIF, "400", 0.4, x=180)


@tn("University of Florida")
def florida(k):
    k.face = "#ffffff"
    k.add(rect(0, 0, 300, 34, "#0021a5"), rect(0, 34, 300, 3, "#fa4616"), rect(0, 112, 300, 3, "#fa4616"),
          rect(0, 115, 300, 35, "#0021a5"), decals("#5a6ac8", bl=True))
    k.head("• TENNESSEE •", 27, 22, "#ffffff", OLDSERIF, "400", 1)
    k.add(path("M8 78 C14 66 30 62 46 64 L74 60 C78 66 74 70 68 72 L74 80 C64 84 54 84 44 88 C30 92 14 90 8 78 Z",
               "#2a8a3a", stroke="#0c4a1a", sw=1.2),
          path("M46 72 L72 70 L70 78 L48 80 Z", "#ffffff"), path("M48 72 L52 76 L56 72 L60 76 L64 72 L68 76 L70 71", "none",
                                                                stroke="#c8202a", sw=1.4),
          circle(40, 70, 2, INK))
    k.serial(130, 104, 56, INK, chars="0", sx=.7)
    k.over(text(162, 72, "U", 24, INK, "700", SANS, sx=.8), text(162, 100, "F", 24, INK, "700", SANS, sx=.8),
           text(226, 104, "000", 56 * 1.16, INK, "700", SANS, sx=.7))
    k.tag("University of Florida", 139, 17, "#ffffff", OLDSERIF, "400", 0.6, x=158)


@tn("Florida State University")
def florida_state(k):
    k.face = k.lin([(0, "#f2d08a"), (.5, "#e8b860"), (1, "#f2d08a")], 0, 0, 1, 0)
    k.add(rect(0, 0, 300, 36, "#d64a5a"), rect(0, 112, 300, 38, "#d64a5a"), decals("#b05060", bl=True))
    k.head("• TENNESSEE •", 28, 22, "#ffffff", OLDSERIF, "400", 2.4)
    k.add(circle(42, 76, 26, "#782f40", stroke=INK, sw=1.6), circle(42, 76, 20, "none", stroke="#ceb888", sw=1.6),
          text(42, 84, "FSU", 18, "#ceb888", "800", SERIF))
    k.serial(196, 104, 58, INK, chars="0000", stack="FS", sx=.7)
    k.tag("FLORIDA STATE UNIVERSITY", 138, 15, "#ffffff", OLDSERIF, "400", 0.6, x=156)


@tn("Freed-Hardeman University")
def freed_hardeman(k):
    k.face = "#ffffff"
    k.add(rect(0, 0, 300, 38, "#7a1f3a"), rect(0, 108, 300, 42, "#7a1f3a"), decals("#b07a8a", bl=True))
    k.head("TENNESSEE", 30, 26, "#ffffff", SANS, "900", 1.4, "italic")
    k.add(path("M8 60 C30 44 66 44 90 58 C100 64 104 76 98 88 C92 98 80 104 64 104 C56 96 44 90 30 92 C20 86 12 74 8 60 Z",
               "#7a1f3a"), path("M30 92 C44 90 56 96 64 104 C72 96 80 92 92 90 C84 100 74 104 64 104 Z", "#f2b830"),
          path("M60 72 L84 80 L64 84 Z", "#f2b830"), circle(70, 70, 2.4, "#ffffff"))
    k.serial(200, 98, 46, INK, chars="00000", sx=.7)
    k.tag("FREED-HARDEMAN", 128, 16, "#ffffff", SANS, "900", 0.4, x=172, style="italic")
    k.tag("UNIVERSITY", 144, 14, "#ffffff", SANS, "900", 0.4, x=172, style="italic")


@tn("University of Georgia")
def georgia(k):
    k.face = "#ffffff"
    k.add(rect(0, 0, 300, 36, INK), rect(0, 116, 300, 34, "#ba0c2f"), decals("#7a7a7a", bl=True))
    k.head("TENNESSEE", 29, 26, "#ffffff", SANS, "900", 1)
    k.add(ellipse(48, 76, 24, 18, "#ba0c2f"), ellipse(48, 76, 20, 14.5, INK), ellipse(48, 76, 18, 12.5, "#ffffff"),
          text(48, 86, "G", 28, INK, "900", SANS))
    k.serial(190, 100, 46, INK, chars="00000", sx=.7)
    k.tag("UNIVERSITY OF GEORGIA", 140, 17, "#ffffff", CONDENSED, "800", 0.4, x=162)


@tn("Georgia Tech")
def georgia_tech(k):
    k.face = "#f6f7fa"
    k.add(decals(GREY, bl=True, tr=False))
    k.head("TENNESSEE", 30, 26, INK, OLDSERIF, "400", 0.4)
    k.add(letter(36, 100, "GT", 30, "#003057", "#b3a369", SLAB), g(sh.bee("#e8c840", "#141414"), 38, 50, .9))
    k.serial(216, 106, 58, INK, chars="0000", stack="GT", sx=.7)
    k.tag("Georgia Tech", 140, 22, "#b3a369", OLDSERIF, "900", 0, x=170, stroke="#7a6a3a", sw=.6)


@tn("Indiana University")
def indiana(k):
    k.face = "#f6f7fa"
    k.add(decals(GREY, bl=True, tr=False))
    k.head("TENNESSEE", 30, 28, INK, OLDSERIF, "900", 0.4, style="italic")
    k.add(rect(28, 48, 8, 26, "#990000"), rect(52, 48, 8, 26, "#990000"), rect(40, 44, 8, 62, "#990000"),
          path("M28 70 C28 84 60 84 60 70 L60 74 C60 90 28 90 28 74 Z", "#990000"), rect(34, 100, 20, 6, "#990000"))
    k.add(rect(250, 10, 32, 22, "none", rx=3, stroke=INK, sw=1.2), text(266, 27, "16", 16, INK, "500", SANS))
    k.serial(164, 106, 58, INK, chars="0000", sx=.7)
    k.over(text(250, 74, "I", 26, INK, "700", SANS, sx=.8), text(250, 104, "U", 26, INK, "700", SANS, sx=.8))
    k.tag("INDIANA UNIVERSITY", 138, 16, "#990000", SANS, "900", 0.6, x=164)


@tn("University of Kentucky")
def kentucky(k):
    k.face = "#f6f7fa"
    k.add(text(170, 120, "UK", 120, "#e2e4ea", "900", SANS), decals(GREY, bl=True, tr=False))
    k.head("TENNESSEE", 30, 28, INK, OLDSERIF, "900", 0.4, x=140)
    k.add(letter(46, 100, "UK", 38, "#0033a0", "#ffffff", BLOCK), path("M20 52 C30 42 50 40 62 50 L56 58 C46 52 34 54 26 "
                                                                       "60 Z", "#e8b860", stroke="#5a3a1a", sw=1))
    k.serial(216, 104, 58, INK, chars="0000", stack="UK", sx=.7)
    k.tag("University of Kentucky", 138, 17, "#0033a0", SCRIPT, "700", 0, x=158, style="italic")


@tn("Lane College")
def lane(k):
    k.face = "#f4f5f8"
    k.add(decals(GREY, bl=True))
    k.head("TENNESSEE", 30, 24, INK, SANS, "500", 3)
    k.add(poly([(30, 50), (46, 50), (36, 92), (64, 92), (60, 104), (20, 104)], "#2a7ae0"),
          text(64, 64, "∞", 20, "#2a7ae0", "700", SANS))
    k.serial(204, 106, 58, INK, chars="0000", stack="LA", sx=.7)
    k.tag("LANE COLLEGE", 140, 19, "#2a7ae0", SANS, "900", 0.4, x=166, style="italic")


@tn("Lee University")
def lee(k):
    k.face = "#f6f7fa"
    k.add(rect(70, 10, 158, 24, k.lin([(0, "#1f2f7a"), (.6, "#3a3f8a"), (1, "#c8202a")], 0, 0, 1, 0)),
          line(10, 116, 290, 116, "#c8202a", 1.2), line(10, 120, 290, 120, "#1f2f7a", 1.2),
          line(108, 34, 290, 34, "#c8202a", 1), decals(GREY, bl=True))
    k.head("TENNESSEE", 29, 20, "#ffffff", SANS, "500", 2, x=149, fit=146)
    k.add(path("M150 50 C138 64 140 82 150 96 C142 84 150 70 160 62 C156 74 162 86 154 98 C170 86 168 64 150 50 Z",
               "#c8202a"), path("M136 98 C144 106 158 106 166 98", "none", stroke="#c8202a", sw=2))
    k.serial(78, 104, 58, INK, chars="LU0", sx=.66)
    k.over(text(226, 104, "000", 58 * 1.16, INK, "700", SANS, sx=.66))
    k.add(path("M150 128 C146 134 147 140 150 144 C148 139 151 136 154 133 C153 137 155 140 152 145 C158 140 157 132 "
               "150 128 Z", "#c8202a"))
    k.tag("LEE", 141, 15, "#1f2f7a", OLDSERIF, "400", 2.4, x=114)
    k.tag("UNIVERSITY", 141, 15, "#1f2f7a", OLDSERIF, "400", 2.4, x=222)


@tn("LeMoyne-Owen College")
def lemoyne_owen(k):
    k.face = "#f6f7fa"
    k.add(decals(GREY, bl=True, tr=False))
    k.head("TENNESSEE", 32, 28, INK, OLDSERIF, "400", 0.2, x=160)
    k.add(circle(48, 76, 30, "#e8c840"), circle(48, 76, 21, "#4a2a8a"), circle(48, 76, 21, "none", stroke="#ffffff",
                                                                           sw=1),
          path("M36 80 C42 76 46 78 48 80 C50 78 54 76 60 80 L60 86 C54 82 50 84 48 86 C46 84 42 82 36 86 Z", "#ffffff"),
          "".join(circle(48 + 25.5 * cos(a), 76 + 25.5 * sin(a), 1.2, "#4a2a8a") for a in range(0, 360, 20)))
    k.serial(172, 104, 58, INK, chars="000", sx=.7)
    k.over(text(256, 72, "L", 26, INK, "700", SANS, sx=.8), text(256, 102, "C", 26, INK, "700", SANS, sx=.8))
    k.tag("LeMoyne-Owen College", 140, 19, INK, CONDENSED, "500", 0, x=160)


@tn("Lincoln Memorial University")
def lmu(k):
    k.face = "#ffffff"
    k.add(rect(0, 0, 300, 38, "#1f3a8a"), rect(0, 110, 300, 40, "#1f3a8a"), decals("#6a7aa8", bl=True))
    k.head("TENNESSEE", 30, 26, "#ffffff", OLDSERIF, "400", 1)
    k.add(path("M20 108 C22 96 30 92 36 90 L36 82 C30 80 26 72 28 62 C30 50 40 44 50 46 C60 48 64 58 62 68 C64 72 62 74 "
               "60 76 C60 84 58 88 54 90 C62 92 70 98 72 108 Z", "#ffffff", stroke="#3a3a3a", sw=1.4),
          path("M40 78 C44 88 54 90 58 82 C56 92 44 94 40 84 Z", "#5a5a5a"),
          path("M30 60 C32 48 46 42 58 50 C50 48 40 50 34 62 Z", "#3a3a3a"))
    k.serial(196, 98, 46, INK, chars="00000", sx=.7)
    k.tag("LMU", 138, 20, "#ffffff", SANS, "900", 0, x=124)
    k.tag("Lincoln Memorial University", 136, 10, "#ffffff", OLDSERIF, "400", 0, x=212)


@tn("Maryville College")
def maryville(k):
    k.face = k.lin([(0, "#f0702a"), (1, "#d82a2a")], 0, 0, 1, 0)
    for i in range(7):
        a0 = -150 + i * 20
        k.add(path(f"M150 140 L{150 + 300 * cos(a0)} {140 + 300 * sin(a0)} L{150 + 300 * cos(a0 + 9)} "
                   f"{140 + 300 * sin(a0 + 9)} Z", "#f6a040", .45))
    k.add(path("M0 150 L0 122 L40 112 L70 118 L110 106 L150 116 L190 108 L230 118 L270 110 L300 116 L300 150 Z",
               "#6a1a3a"), rect(0, 124, 300, 26, "#7a1a3a"), decals("#b05050", bl=True))
    k.head("TENNESSEE", 31, 26, "#ffffff", SANS, "900", 1)
    k.add(path("M24 64 L56 52 L88 64 L88 96 L56 108 L24 96 Z", "#7a1a3a", stroke="#ffffff", sw=1.4),
          rect(52, 54, 8, 14, "#ffffff"), text(56, 84, "MARYVILLE", 10, "#ffffff", "700", OLDSERIF),
          text(56, 94, "COLLEGE", 5, "#ffffff", "700", SANS, ls=1))
    k.serial(196, 100, 46, "#ffffff", chars="00000", sx=.7)
    k.tag("MARYVILLE COLLEGE", 138, 14, "#ffffff", OLDSERIF, "400", 1, x=158)
    k.tag("IN THE GREAT SMOKY MOUNTAINS", 146, 5, "#ffffff", SANS, "700", 0.6, x=158)


@tn("Milligan University")
def milligan(k):
    k.face = "#ffffff"
    k.add(rect(0, 114, 300, 36, "#2a2a2c"), rect(0, 112, 300, 3, "#e8702a"), decals(GREY, bl=True))
    k.head("TENNESSEE", 31, 26, "#2a2a2c", SANS, "700", 2)
    k.add(path("M24 74 L64 74 L64 92 C64 104 54 110 44 110 C34 110 24 104 24 92 Z", "#e8702a"),
          path("M20 44 L34 36 L44 50 L54 36 L68 44 L68 80 L54 74 L54 60 L44 72 L34 60 L34 74 L20 80 Z", "#2a2a2c"))
    k.serial(196, 98, 46, INK, chars="00000", sx=.7)
    k.tag("MILLIGAN", 134, 18, "#ffffff", OLDSERIF, "400", 1, x=162)
    k.tag("UNIVERSITY", 146, 7, "#ffffff", SANS, "600", 3, x=162)


@tn("University of Mississippi")
def ole_miss(k):
    k.face = "#f6f7fa"
    k.add(decals(GREY, bl=True, tr=False))
    k.head("TENNESSEE", 32, 30, "#14213d", OLDSERIF, "700", 0.2)
    k.add(circle(42, 72, 24, "#ce1126"), circle(42, 72, 20, "none", stroke="#ffffff", sw=1),
          poly([(28, 62), (42, 54), (56, 62)], "#ffffff"), rect(28, 63, 28, 3, "#ffffff"),
          "".join(rect(29 + i * 5, 67, 2.6, 14, "#ffffff") for i in range(6)), rect(27, 81, 30, 3, "#ffffff"))
    k.serial(160, 100, 54, INK, chars="0000", sx=.7)
    k.over(text(250, 68, "U", 24, INK, "700", SANS, sx=.8), text(250, 96, "M", 24, INK, "700", SANS, sx=.8))
    k.tag("Ole Miss", 140, 26, "#ce1126", SCRIPT, "900", 0, x=170, style="italic", stroke="#14213d", sw=1.4)


@tn("Mississippi State University")
def mississippi_state(k):
    k.face = "#f6f7fa"
    k.add(decals(GREY, bl=True, tr=False))
    k.head("TENNESSEE", 32, 28, "#660000", OLDSERIF, "700", 0.4, x=146)
    k.add(rect(250, 10, 32, 22, "none", rx=3, stroke=INK, sw=1.2), text(266, 27, "13", 16, INK, "500", SANS))
    k.add(letter(46, 104, "M", 54, "#660000", None, SLAB), rect(14, 58, 64, 16, "#ffffff", stroke="#660000", sw=1.6),
          text(46, 71, "STATE", 13, "#660000", "900", OLDSERIF, style="italic"))
    k.serial(180, 104, 58, INK, chars="0000", sx=.7)
    k.over(text(264, 72, "M", 24, INK, "700", SANS, sx=.8), text(264, 100, "S", 24, INK, "700", SANS, sx=.8))
    k.tag("MISSISSIPPI STATE", 134, 15, "#660000", OLDSERIF, "900", 0.4, x=158)
    k.tag("UNIVERSITY", 145, 7, "#660000", SANS, "700", 3, x=158)


@tn("Penn State Alumni Association")
def penn_state(k):
    k.face = "#f6f7fa"
    k.add(decals(GREY, bl=True))
    k.head("TENNESSEE", 32, 28, "#1e407c", OLDSERIF, "400", 0.2)
    k.add(shield(14, 46, 54, 62, "#1e407c"), text(41, 82, "1 8 5 5", 9, "#ffffff", "400", OLDSERIF),
          path("M20 66 C24 56 34 54 40 58 L50 56 C56 54 62 58 62 64 L20 66 Z", "#ffffff"))
    k.serial(196, 104, 58, INK, chars="PS000", sx=.7)
    k.tag("PENN STATE ALUMNI ASSOCIATION", 139, 12, "#1e407c", OLDSERIF, "700", 0.2, x=162)


@tn("Purdue University")
def purdue(k):
    k.face = "#e6ece6"
    k.add(decals("#8a9a8a", bl=True))
    k.head("TENNESSEE", 30, 24, "#3a3a3a", SANS, "700", 1)
    k.add(path("M20 104 L20 76 C20 62 30 54 40 54 C50 54 60 62 60 76 L60 104 Z", "#3a3a3a"),
          rect(32, 44, 16, 12, "#3a3a3a"), circle(40, 74, 9, "#cfb991"), rect(18, 92, 44, 12, "#cfb991"),
          text(40, 101, "PURDUE", 7, "#3a3a3a", "900", SANS))
    k.serial(196, 104, 58, "#3a3a3a", chars="0000", stack="PU", sx=.7)
    k.tag("PURDUE UNIVERSITY", 138, 14, "#b8a070", SANS, "700", 1, x=166)


@tn("Rhodes College")
def rhodes(k):
    k.face = "#f6f7fa"
    k.add(rect(0, 0, 300, 36, "#c8202e"), rect(0, 112, 300, 38, "#c8202e"), decals("#a85a62", bl=True))
    k.head("• TENNESSEE •", 28, 24, "#ffffff", OLDSERIF, "700", 1)
    k.add(shield(22, 44, 46, 56, INK), path("M26 48 L64 96 M64 48 L26 96", "none", stroke="#c8202e", sw=8),
          rect(39, 62, 12, 10, "#ffffff"))
    k.serial(196, 104, 58, INK, chars="0000", stack="RC", sx=.7)
    k.tag("RHODES", 141, 24, "#ffffff", OLDSERIF, "900", 2)


@tn("Sewanee")
def sewanee(k):
    k.face = "#f6f7fa"
    k.add(decals(GREY, bl=True))
    k.head("TENNESSEE", 32, 28, INK, OLDSERIF, "700", 0.2)
    k.add(text(76, 78, "SEWANEE", 26, "#3a2a8a", "800", CONDENSED, sx=.8), line(20, 86, 132, 86, "#3a2a8a", 1.6),
          text(76, 102, "The University of the South", 10, "#3a2a8a", "400", OLDSERIF, style="italic"))
    k.serial(188, 104, 56, INK, chars="0", sx=.7)
    k.over(text(208, 72, "S", 24, INK, "700", SANS, sx=.8), text(208, 100, "W", 24, INK, "700", SANS, sx=.8),
           text(256, 104, "00", 56 * 1.16, INK, "700", SANS, sx=.7))


@tn("Tennessee Wesleyan University")
def tn_wesleyan(k):
    k.face = "#ffffff"
    k.add(rect(0, 0, 300, 36, "#1f3a9a"), rect(0, 112, 300, 38, "#1f3a9a"), decals("#6a7ac8", bl=True))
    k.head("TENNESSEE", 29, 26, "#ffffff", SANS, "700", 1)
    k.add(text(52, 92, "TW", 40, "#1f3a9a", "900", SERIF, style="italic", stroke=INK, sw=1))
    k.serial(196, 98, 46, INK, chars="00000", sx=.7)
    k.tag("TennesseeWesleyan", 136, 17, "#ffffff", OLDSERIF, "400", 0, x=164)
    k.tag("UNIVERSITY", 146, 6, "#ffffff", SANS, "700", 2.4, x=164)


@tn("Trevecca Nazarene University")
def trevecca(k):
    k.face = "#f6f7fa"
    k.add(rect(0, 0, 300, 34, "#4a2a8a"), rect(0, 34, 300, 3, "#e8c840"), rect(0, 113, 300, 3, "#e8c840"),
          rect(0, 116, 300, 34, "#4a2a8a"), decals("#8a7ab8", bl=True))
    k.head("• TENNESSEE •", 27, 22, "#ffffff", OLDSERIF, "400", 1)
    k.add(path("M24 50 L44 44 L64 50 L64 82 C64 94 44 104 44 104 C44 104 24 94 24 82 Z", "#4a2a8a"),
          rect(41, 54, 6, 40, "#ffffff"), rect(34, 60, 20, 5, "#ffffff"))
    k.serial(210, 104, 58, INK, chars="0000", stack="TU", sx=.7)
    k.tag("• TREVECCA", 141, 20, "#ffffff", OLDSERIF, "400", 0.4, x=130)
    k.tag("NAZARENE", 131, 7, "#ffffff", SANS, "500", 1, x=226)
    k.tag("UNIVERSITY", 142, 7, "#ffffff", SANS, "500", 1, x=226)


@tn("Tusculum University")
def tusculum(k):
    k.face = "#f4f6f4"
    k.add(rect(0, 0, 300, 36, "#1c2a22"), rect(0, 112, 300, 38, "#f05a3a"), decals("#7a7a7a", bl=True))
    k.head("• TENNESSEE •", 29, 24, "#f05a3a", OLDSERIF, "400", 1)
    k.add(text(52, 104, "TU", 52, "#f05a3a", "400", OLDSERIF, stroke="#c8402a", sw=.6))
    k.serial(214, 104, 58, INK, chars="000", stack="TL", sx=.7)
    k.tag("TUSCULUM", 136, 20, INK, OLDSERIF, "400", 1, x=164)
    k.tag("UNIVERSITY", 147, 7, "#f6c0b0", SERIF, "400", 3, x=164)


@tn("Union University")
def union(k):
    k.face = "#eaeaea"
    k.add(rect(116, 30, 50, 90, "#d6d6d6"), circle(141, 52, 9, "#e4e4e4", stroke="#bdbdbd", sw=1),
          decals(GREY, bl=True))
    k.head("TENNESSEE", 32, 28, INK, OLDSERIF, "400", 0.2)
    k.add(shield(24, 46, 46, 50, "#c8202e", stroke=INK, sw=1.2), rect(42, 52, 10, 36, "#ffffff"),
          rect(32, 62, 30, 9, "#ffffff"), path("M14 92 C30 104 64 104 80 92 L76 100 C62 110 32 110 18 100 Z", INK))
    k.serial(212, 104, 58, INK, chars="0000", stack="UU", sx=.7)
    k.tag("UNION UNIVERSITY", 138, 17, INK, OLDSERIF, "400", 0.4, x=164)


@tn("University of Tennessee System")
def ut_system(k):
    k.face = "#f6f6f6"
    k.add(rect(0, 44, 300, 66, k.lin([(0, "#f26522"), (.5, "#f8a070"), (1, "#f6f6f6")], 0, 0, 1, 0)),
          decals(GREY, bl=True))
    k.head("TENNESSEE", 32, 28, "#3a3a3a", OLDSERIF, "400", 0.4)
    k.add(text(44, 100, "UT", 48, "#ffffff", "900", SLAB))
    k.serial(168, 104, 58, INK, chars="A000", sx=.7)
    k.over(text(256, 72, "U", 26, INK, "700", SANS, sx=.8), text(256, 102, "T", 26, INK, "700", SANS, sx=.8))
    k.tag("THE UNIVERSITY OF TENNESSEE", 132, 12, "#3a3a3a", OLDSERIF, "400", 1, x=166)


@tn("Virginia Tech")
def virginia_tech(k):
    k.face = "#f6f7fa"
    k.add(decals(GREY, bl=True))
    k.head("TENNESSEE", 32, 28, "#2a2a4a", OLDSERIF, "400", 0.2)
    k.add(text(44, 70, "Virginia", 18, "#861f41", "400", OLDSERIF), text(34, 94, "Tech", 18, "#861f41", "400", OLDSERIF),
          rect(56, 76, 20, 22, "#861f41"), rect(60, 80, 12, 14, "none", stroke="#ffffff", sw=1.2))
    k.serial(214, 104, 58, INK, chars="0000", stack="VT", sx=.7)
    k.tag("GO HOKIES", 140, 20, "#861f41", SANS, "900", 0.4, x=150, style="italic")
