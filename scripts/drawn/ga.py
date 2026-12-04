"""Georgia specialty plates, drawn against the Department of Revenue's plate
pages (mvd.dor.ga.gov/motor/plates/PlateDetails.aspx?PlateCode=<code>).
Georgia's frame: GEORGIA across the top in black Times-style capitals between
two small bolt rings, a black serial in tall narrow dies, the sponsor's
picture at left, the cause along the bottom between two more rings, and a
dashed PLACE DECAL HERE corner box at bottom right."""

import math

from kit import (BLOCK, CONDENSED, OLDSERIF, SANS, SCRIPT, SERIF, circle, drawn, ellipse, g, hills, line, mountains,
                 path, pine, poly, rect, star, text, W)
import shapes as sh

GA = "Georgia"
INK = "#141414"


def ga(design):
    return drawn(GA, design)


def ring(x, y, c="#9a9a9a", fill="#ffffff"):
    return circle(x, y, 3.2, fill, stroke=c, sw=.9)


def frame(k, face="#ffffff", head_fill=INK, rings=True, decal=INK, low_rings=True, head_stroke=None):
    k.face = face
    k.head("GEORGIA", 34, 33, head_fill, OLDSERIF, "400", 0.4, x=150, fit=None, stroke=head_stroke,
           sw=.8 if head_stroke else None)
    if rings:
        k.add(ring(62, 15), ring(238, 15))
    if low_rings:
        k.over(ring(62, 137), ring(238, 137))
    if decal:
        k.over(path("M258 118 L258 122 M258 118 L262 118 M282 118 L286 118 M286 118 L286 122 "
                    "M258 134 L258 138 L262 138 M282 138 L286 138 L286 134", "none", stroke=decal, sw=.8),
               text(272, 125, "Place", 2.8, decal, "700", SANS), text(272, 129, "Decal", 2.8, decal, "700", SANS),
               text(272, 133, "Here", 2.8, decal, "700", SANS))


def number(k, x=180, y=114, size=80, fill=INK, sx=.47):
    k.serial(x, y, size, fill, chars=k.number(4, 3), sx=sx, family=SANS, weight="700", ls=0)


def flag(x, y, w, h, opacity=1):
    out = ""
    for i in range(7):
        out += rect(x, y + i * h / 6.5, w, h / 13, "#c8202e", opacity=opacity)
    out += rect(x, y, w * .45, h * .54, "#2a3a7a", opacity=opacity)
    for i in range(12):
        out += star(x + 5 + (i % 4) * w * .1, y + 5 + (i // 4) * h * .15, 2.2, "#ffffff", opacity=opacity)
    return out


@ga("University of Georgia")
def uga(k):
    frame(k, k.lin([(0, "#f2f2f2"), (1, "#d8d8d8")]), decal="#ffffff")
    k.add(rect(6, 116, 288, 28, INK, rx=4))
    # the oval G mark becomes a plain black oval with a red rim and a block G
    k.add(ellipse(34, 74, 26, 19, "#ba0c2f"), ellipse(34, 74, 24, 17, INK),
          text(34, 84, "G", 28, "#ffffff", "900", SANS))
    number(k)
    k.tag("University of Georgia", 136, 15, "#ba0c2f", CONDENSED, "800", 0, x=148)


@ga("Wildlife: Bald Eagle")
def bald_eagle(k):
    frame(k, k.lin([(0, "#cfe6e0"), (.6, "#f2ead8"), (1, "#f2c8c0")], x2=1, y2=0))
    k.add(g(flag(0, 0, 70, 120, .55), 4, 4, rotate=-4),
          path("M10 150 C6 120 10 80 30 64 L60 56 C70 80 70 120 62 150 Z", "#5a3a22"),
          path("M24 66 C30 70 34 76 34 86 C30 96 28 110 30 150 L20 150 C14 120 14 90 24 66 Z", "#7a5a3a", .7))
    k.add(g(sh.eagle_head("#5a3a22", "#f7f5ef", "#f2b62a"), 92, 22, -1.05, 1.05))
    number(k)
    k.tag("Give Wildlife a Chance", 137, 14, "#3a2a1a", SANS, "700", 0, x=150)


@ga("Wildlife: Bobwhite Quail")
def bobwhite(k):
    frame(k, k.lin([(0, "#cfe2f2"), (.6, "#f4ead4"), (1, "#e8d4a8")]))
    k.add(path("M0 110 C60 100 140 116 300 104 L300 150 L0 150 Z", "#d8c08a"),
          "".join(line(x, 150, x + 3, 120 + (x * 7) % 16, "#b89a5a", 1) for x in range(0, 300, 5)))
    for x, y, s in ((10, 12, .9), (30, 50, 1.1), (56, 32, .7)):
        k.add(g(ellipse(14, 10, 14, 8, "#8a5a3a") + path("M2 6 C10 -6 24 -4 30 4 L14 10 Z", "#a87a4a") +
                circle(26, 8, 5, "#6a3a2a") + path("M22 6 L30 6", "none", stroke="#ffffff", sw=1.6) +
                path("M28 8 L33 9 L28 10 Z", "#2a2a2a"), x, y, s))
    k.add(g(sh.buck("#a8723a", "#e8dcc0"), 20, 92, .6), g(sh.turkey(), 4, 104, .35))
    number(k)
    k.tag("Support Wildlife", 137, 15, "#2a3a8a", SANS, "800", 0, x=150)


@ga("Wildlife: Trout")
def trout(k):
    frame(k, k.lin([(0, "#e8f0e8"), (.6, "#dce8dc"), (1, "#c8dcc8")]))
    k.add(path("M0 108 C60 96 140 112 300 100 L300 150 L0 150 Z", "#e8e4d8"),
          path("M0 124 C80 116 200 128 300 118 L300 150 L0 150 Z", "#c8d4c0", .7),
          g(sh.trout("#6a7a3a", "#e8642a", "#f2d23a"), 2, 128, .36, rotate=-62),
          path("M34 22 L40 18", "none", stroke="#3a5a3a", sw=1))
    number(k)
    k.tag("Trout Unlimited", 137, 15, "#3a6a2a", SANS, "800", 0, x=150)


@ga("Wildlife: Butterfly")
def butterfly(k):
    frame(k, k.lin([(0, "#2a8ad8"), (.55, "#9acff0"), (.8, "#e8f4fa"), (1, "#5a9a3a")]))
    k.add(ellipse(170, 70, 50, 14, "#ffffff", .8), ellipse(240, 92, 50, 16, "#ffffff", .8), ellipse(90, 104, 40, 10, "#ffffff", .7),
          path("M0 118 C60 108 160 120 300 110 L300 150 L0 150 Z", "#4a9a3a"),
          "".join(pine(x, 124, 14 + (x % 7), "#2a6a2a") for x in range(4, 300, 11)),
          path("M0 132 C80 126 200 136 300 128 L300 150 L0 150 Z", "#6ab04a"),
          line(46, 150, 52, 92, "#3a6a2a", 1.6), circle(52, 92, 7, "#8a6ad0"), circle(46, 100, 5, "#7a5ac0"))
    up = "M0 0 C-6 -20 -30 -26 -34 -12 C-36 0 -18 6 0 0 Z"
    low = "M0 2 C-16 6 -26 20 -16 28 C-8 32 -2 18 0 2 Z"
    half = (path(up, "#e8862a", stroke=INK, sw=2.2, join="round") + path(low, "#f2a23a", stroke=INK, sw=2.2, join="round") +
            path("M0 0 L-28 -14 M0 0 L-24 -2 M0 3 L-18 22", "none", stroke=INK, sw=1) +
            "".join(circle(-32 + i * 4, -10 + i * 2.4, 1, "#ffffff") for i in range(4)))
    k.add(g(half + g(half, s=-1, sy=1) + ellipse(0, 6, 2.4, 12, INK), 44, 70, 1, rotate=-15),
          line(42, 60, 36, 50, INK, 1), line(46, 60, 50, 50, INK, 1))
    number(k)
    k.tag("Give Wildlife a Chance", 137, 13, "#ffffff", SANS, "700", 0, x=150)


@ga("Educator")
def educator(k):
    frame(k)
    red = "#c8202e"
    for i, ch in enumerate("EDUCATORS"):
        a = math.radians(-160 + i * 15)
        x, y = 40 + 24 * math.cos(a), 78 + 24 * math.sin(a)
        k.add(text(round(x, 1), round(y + 3, 1), ch, 9, red, "700", OLDSERIF, rotate=round(math.degrees(a) + 90)))
    for i, ch in enumerate("Make a Difference"):
        a = math.radians(170 - i * 9)
        x, y = 40 + 24 * math.cos(a), 78 + 24 * math.sin(a)
        k.add(text(round(x, 1), round(y + 3, 1), ch, 6.6, INK, "400", SCRIPT, rotate=round(math.degrees(a) - 90)))
    k.add(circle(36, 80, 9, red), circle(44, 80, 9, red), path("M40 70 L42 62", "none", stroke="#5a3a1a", sw=1.6),
          ellipse(46, 66, 5, 2.4, "#3a8a2a", rotate=-20), circle(36, 78, 2, "#ffffff", .5))
    number(k)
    k.tag("SUPPORT EDUCATION", 137, 16, INK, CONDENSED, "700", 0, x=150)


@ga("Georgia Tech")
def georgia_tech(k):
    frame(k)
    gold = "#b3a369"
    k.add(rect(6, 116, 288, 26, "#c8bc8a"))
    # the interlocking GT mark becomes plain block letters in old gold
    k.add(text(36, 90, "GT", 30, gold, "900", SERIF, stroke=INK, sw=1.4))
    number(k)
    k.tag("Georgia Tech", 136, 16, INK, SANS, "800", 0, x=148)


@ga("Back the Badge")
def back_the_badge(k):
    frame(k, k.lin([(0, "#1a6ac0"), (.25, "#ffffff"), (.75, "#ffffff"), (1, "#1a6ac0")]), head_fill="#1a4a9a",
          decal="#ffffff", head_stroke="#ffffff")
    k.add(rect(6, 118, 288, 26, "#1a6ac0", rx=4),
          g(path("M-14 40 L8 -6 C14 -18 8 -28 0 -28 C-8 -28 -14 -18 -8 -6 L14 40", "none", stroke=INK, sw=8,
                 join="round"), 32, 74, 1.5),
          g(flag(0, 0, 28, 26), 22, 64), rect(22, 82, 28, 3, "#2a6ad0"),
          text(30, 130, "poab.georgia.gov", 4, "#ffffff", "600", SANS))
    number(k)
    k.tag("BACK THE BADGE", 138, 16, "#ffffff", CONDENSED, "800", 0.2, x=160)


@ga("Appalachian Trail Conservancy")
def appalachian_trail(k):
    frame(k, k.lin([(0, "#f2e24a"), (.18, "#ffffff"), (.3, "#9ad0f0"), (1, "#3aa8e8")]))
    k.add(mountains(52, "#bfe2f6", [(40, 14), (110, 6), (180, 16), (250, 8)], .9),
          path("M0 120 C80 110 200 126 300 114 L300 150 L0 150 Z", "#2a88d0"),
          path("M0 112 L30 104 L50 112 L56 150 L0 150 Z", "#3a3a3a"),
          g(sh.hiker(INK), 54, 46, -1, 1),
          poly([(22, 130), (32, 120), (42, 130), (32, 140)], "#ffffff", stroke=INK, sw=1),
          text(32, 134, "A", 8, INK, "900", SANS))
    number(k)
    k.tag("appalachiantrail.org", 138, 15, INK, OLDSERIF, "400", 0, x=150)


@ga("Atlanta Falcons")
def falcons(k):
    frame(k, "#e8e8e8", decal="#ffffff")
    k.add(rect(6, 118, 288, 3, INK), rect(6, 121, 288, 22, "#a71930"))
    # the falcon mark becomes a generic diving bird shape in team colours
    k.add(path("M14 62 C30 50 52 48 62 56 L52 60 L60 64 L46 66 L38 100 L32 78 L20 74 Z", INK, stroke="#a71930", sw=2))
    number(k)
    k.tag("ATLANTA FALCONS", 137, 14, "#ffffff", SERIF, "900", 0.6, x=150)


@ga("Auburn University")
def auburn(k):
    frame(k, "#ffffff", decal="#ffffff", rings=False)
    navy, orange = "#0c2340", "#e87722"
    k.add(rect(6, 6, 288, 30, orange, rx=4), rect(6, 116, 288, 28, navy, rx=4), ring(62, 15), ring(238, 15))
    k.head("GEORGIA", 34, 33, INK, OLDSERIF, "400", 0.4, x=150, fit=None)
    # the interlocking AU mark becomes plain lettering in school colours
    k.add(text(34, 84, "AU", 26, navy, "900", SERIF, stroke=orange, sw=1.4),
          path("M16 88 C22 98 46 98 52 88", "none", stroke=navy, sw=3))
    number(k)
    k.tag("AUBURN UNIVERSITY", 137, 14, orange, SANS, "800", 0.4, x=150)


@ga("Georgia Beekeepers Association")
def beekeepers(k):
    frame(k, k.lin([(0, "#f6f0d0"), (.5, "#bfe0f0"), (1, "#4ab04a")], x2=1, y2=1))
    for cx, cy in ((250, 22), (274, 36), (250, 50), (274, 64), (226, 64), (250, 78)):
        k.add(poly([(cx + 14 * math.cos(math.radians(a)), cy + 14 * math.sin(math.radians(a))) for a in range(0, 360, 60)],
                   "#f2b42a", opacity=.75))
    k.add(path("M0 108 C80 96 200 112 300 100 L300 118 L0 120 Z", "#5a9a5a", .8),
          path("M0 118 C80 108 200 124 300 114 L300 150 L0 150 Z", "#2a8a3a"),
          g(ellipse(0, 0, 15.4, 21.4, INK) + ellipse(0, 0, 14, 20, "#f2c230") + rect(-14, -6, 28, 5, INK) + rect(-14, 4, 28, 5, INK) +
            circle(0, -24, 7, INK) + ellipse(-16, -20, 14, 8, "#ffffff", .85) + ellipse(16, -20, 14, 8, "#ffffff", .85) +
            path("M-4 -30 L-10 -40 M4 -30 L10 -40", "none", stroke=INK, sw=1.4), 40, 80, 1))
    number(k)
    k.tag("SAVE THE HONEY BEE", 137, 13, "#ffffff", OLDSERIF, "700", 1, x=150)


@ga("Atlanta Braves")
def braves(k):
    frame(k)
    # the script A becomes a plain red A over a generic blue swoosh
    k.add(text(34, 92, "A", 46, "#ce1141", "900", SERIF, style="italic", stroke="#13274f", sw=2),
          path("M8 86 C24 80 46 80 60 84", "none", stroke="#13274f", sw=2.4))
    number(k)
    k.tag("Atlanta Braves", 138, 18, "#ce1141", SCRIPT, "700", 0, x=150, stroke="#13274f", sw=.6)


@ga("Atlanta United")
def atlanta_united(k):
    frame(k, "#ececea", rings=False)
    k.add("".join(rect(6 + i * 9, 6, 9, 138, "#a71930" if i % 2 else INK) for i in range(5)),
          ring(62, 15), ring(238, 15),
          circle(28, 72, 16, INK, stroke="#a19060", sw=1.6), poly([(28, 58), (38, 82), (18, 82)], "#a19060"),
          poly([(28, 66), (33, 78), (23, 78)], INK), text(28, 92, "ATLANTA", 3.4, "#a19060", "700", SANS))
    number(k, x=196)
    k.add(rect(108, 122, 84, 14, "none", stroke="#a19060", sw=1.4))
    k.tag("UNITE & CONQUER", 133, 10, "#a19060", BLOCK, "700", 0.4, x=150)


@ga("University of Florida")
def florida(k):
    frame(k)
    blue, orange = "#0021a5", "#fa4616"
    for y, x0, x1 in ((22, 6, 50), (22, 196, 294)):
        k.add(rect(x0, y, x1 - x0, 3, blue), rect(x0, y + 3, x1 - x0, 1.4, orange))
    k.add(rect(6, 116, 288, 3, blue), rect(6, 119, 288, 1.4, orange))
    # the gator head mark becomes a generic gator in an orange oval
    k.add(ellipse(34, 72, 26, 14, orange), ellipse(34, 72, 22, 11, "#ffffff"),
          path("M14 74 C20 64 44 62 54 68 L54 74 L18 78 Z", "#2a7a3a"),
          path("M20 74 L24 70 L28 74 L32 70 L36 74 L40 70 L44 74", "none", stroke="#ffffff", sw=1.2),
          text(34, 94, "UNIVERSITY OF FLORIDA", 3, INK, "400", OLDSERIF))
    number(k)
    k.tag("THE GATOR NATION", 138, 13, INK, OLDSERIF, "400", 0.6, x=150)


@ga("Alpha Kappa Alpha")
def alpha_kappa_alpha(k):
    frame(k, k.lin([(0, "#f0a0a8"), (.55, "#f4d4d0"), (.75, "#c8e4c8"), (1, "#3aa86a")]), decal=INK)
    # the ivy-leaf crest becomes a plain green leaf with the Greek letters
    k.add(path("M34 52 L44 64 L58 62 L52 76 L60 88 L44 86 L34 98 L24 86 L8 88 L16 76 L10 62 L24 64 Z", "#2a9a5a",
               stroke="#ffffff", sw=1.6),
          text(34, 82, "AKA", 9, "#ffffff", "900", SERIF), text(32, 120, "1908", 9, "#ffffff", "700", SERIF))
    number(k)
    k.tag("ALPHA KAPPA ALPHA", 137, 14, "#1a3a2a", CONDENSED, "800", 0, x=150)


@ga("Agriculture")
def agriculture(k):
    frame(k, k.lin([(0, "#b8d8f0"), (.5, "#f6eedc"), (1, "#d8c8a0")]))
    k.add(path("M0 84 C60 78 160 88 300 80 L300 150 L0 150 Z", "#c8d4a0"),
          "".join(path(f"M0 {96 + i * 10} C80 {90 + i * 10} 200 {100 + i * 10} 300 {92 + i * 10}", "none",
                       stroke="#8aa060", sw=2, opacity=.6) for i in range(5)),
          g(sh.barn("#b8322a", "#6a1a14", "#f2f2f2"), 12, 60, .8), rect(56, 50, 10, 40, "#c8c8c8"),
          path("M56 50 C56 44 66 44 66 50 Z", "#a8a8a8"),
          "".join(rect(x, 100 + (x - 10) * .2, 2, 18, "#8a6a4a") for x in range(10, 130, 14)),
          path("M10 106 L130 128 M10 112 L130 134", "none", stroke="#8a6a4a", sw=1.6),
          circle(22, 136, 7, "#d8c84a", stroke="#3a7a3a", sw=1), circle(40, 136, 7, "#3a8a3a"))
    number(k)
    k.add(rect(104, 124, 92, 15, "#ffffff", rx=2))
    k.tag("CHATTAHOOCHEE", 136, 12, INK, CONDENSED, "700", 1.4, x=150)


@ga("Delta Sigma Theta")
def delta_sigma_theta(k):
    frame(k)
    red = "#c8202e"
    # the sorority crest becomes a generic red shield with a torch
    k.add(path("M14 52 L54 52 L54 86 C54 100 40 108 34 112 C28 108 14 100 14 86 Z", "none", stroke=red, sw=3),
          rect(30, 66, 8, 26, red), path("M28 66 C26 56 34 50 34 46 C34 50 42 56 40 66 Z", red),
          text(34, 120, "ΔΣΘ", 8, red, "700", SERIF))
    number(k)
    k.tag("Delta Sigma Theta Sorority, Inc.", 138, 12, red, SANS, "500", 0, x=150)


@ga("Choose Life")
def choose_life(k):
    frame(k, k.lin([(0, "#f4fafa"), (1, "#d4ece8")]))
    teal = "#1aa098"
    k.add(path("M20 90 L16 60 C16 56 21 56 22 60 L24 74 L24 52 C24 48 29 48 30 52 L31 72 L33 50 C33 46 38 46 38 50 "
               "L38 72 L42 56 C43 52 48 53 47 57 L44 80 L52 74 C55 72 58 75 56 78 L44 96 C40 100 30 102 24 98 Z", teal),
          text(30, 114, "CHOOSE", 8, teal, "800", SANS), text(30, 126, "Life", 10, teal, "400", SCRIPT))
    number(k)
    k.tag("ChooseLifeGA.org", 138, 14, teal, SANS, "800", 0, x=150)


@ga("University of Tennessee")
def tennessee(k):
    frame(k)
    orange = "#ff8200"
    # the power T is a plain block T, which is what it is
    k.add(poly([(6, 52), (64, 52), (64, 68), (44, 68), (44, 110), (26, 110), (26, 68), (6, 68)], orange))
    number(k)
    k.tag("THE UNIVERSITY of TENNESSEE", 138, 12, orange, OLDSERIF, "400", 0.2, x=146, fit=170)
