"""Florida's military, sports, cause and Divine Nine plates, drawn against the
FLHSMV license plate brochure (FLORIDA LICENSE PLATES, rev. Oct 2026, pages
9-14). The plates of these groups already in the top 20 are in fl.py.

Team, agency and fraternity marks are never traced: teams become plain
lettering in their colours with a generic shape (a shield, a cat's head, a
basketball), and the Divine Nine crests become a plain shield carrying the
organisation's Greek letters."""

import math

from kit import BLOCK, SANS, SCRIPT, SERIF, circle, ellipse, g, line, path, poly, rect, star, text
import shapes as sh
from fl import butterfly, decal, fl, holes, palm, seal, split
from fl_college import cat_head, fish_leaping, shield
from fl_nature import five, frame, rays

INK = "#141414"
WHITE = "#eef0ee"
NAVY = "#1f2f6a"


def flag(x, y, w, h, stars=True):
    """A plain US flag, w x h."""
    out = "".join(rect(x, y + i * h / 13, w, h / 13 + .2, "#c8202a" if i % 2 == 0 else "#ffffff") for i in range(13))
    out += rect(x, y, w * .4, h * 7 / 13, "#1f3f8a")
    if stars:
        out += "".join(star(x + 4 + (i % 5) * w * .075, y + 4 + (i // 5) * h * .12, 1.6, "#ffffff") for i in range(15))
    return out


def wavy_flag(k, opacity=1):
    """Stars and stripes rippling across the whole plate."""
    out = "".join(path(f"M0 {i * 12} C80 {i * 12 - 8} 200 {i * 12 + 10} 300 {i * 12 - 2} L300 {i * 12 + 12} "
                       f"C200 {i * 12 + 22} 80 {i * 12 + 4} 0 {i * 12 + 12} Z",
                       "#d8323a" if i % 2 == 0 else "#ffffff", opacity) for i in range(13))
    return out + rect(0, 0, 120, 72, "#2a4a9a", opacity=opacity) + "".join(
        star(12 + (i % 6) * 19, 10 + (i // 6) * 14, 4, "#ffffff", opacity=opacity) for i in range(30))


def jet(c="#1f2f6a", trim="#f2d23a"):
    """A swept-wing jet seen from above, nose right, 40x30."""
    return (path("M0 15 L30 12 L40 15 L30 18 Z", c) + poly([(14, 13), (24, 0), (28, 13)], c) +
            poly([(14, 17), (24, 30), (28, 17)], c) + poly([(2, 15), (0, 8), (6, 14)], c) +
            line(6, 15, 34, 15, trim, 1.2))


def runner(c=INK, lean=0):
    """A runner mid-stride, 30x60."""
    return (circle(18, 6, 5, c) +
            path("M14 12 L22 12 L24 30 L30 44 L26 46 L18 34 L12 46 L2 56 L0 52 L8 42 L12 30 Z", c) +
            path("M14 16 L4 26 L2 24 L12 14 M22 16 L30 24 L28 26 L20 18", "none", stroke=c, sw=3, cap="round"))


def person(c=INK, h=60):
    """A standing adult, arms down, 20 wide and h tall."""
    s = h / 60
    return g(circle(10, 6, 6, c) + path("M3 14 L17 14 L19 36 L15 36 L14 60 L10 60 L10 40 L10 60 L6 60 L5 36 L1 36 Z",
                                        c), 0, 0, s)


def greek_crest(letters, field, edge, ink, w=40):
    """A plain shield carrying the organisation's Greek letters, w x w*1.2."""
    s = w / 60
    return g(shield(field, edge, 3) + text(30, 42, letters, 17, ink, "700", SERIF, ls=0), 0, 0, s)


def divine_nine(k, face, head, serial, letters, crest, line1, line1_c, nine_c, family=SERIF, band=None):
    k.face = face
    if band:
        k.add(band)
    k.add(g(greek_crest(letters, *crest), 130, 58, 1.0))
    holes(k, "#ffffff", .8)
    decal(k)
    k.head("FLORIDA", 33, 26, head, SANS, "700", 3)
    split(k, serial, y=110, size=60)
    if line1:
        k.tag(line1, 131, 10, line1_c, family, "700", .2, fit=240)
        k.tag("DIVINE NINE", 144, 9, nine_c, SERIF, "700", 1.2)


def fl_map(c, scale=1.0):
    """A plain outline of the Florida peninsula and panhandle, about 70x60."""
    return g(path("M0 4 L40 2 L44 8 L52 6 C58 14 62 24 64 34 C66 44 66 52 62 58 C58 56 54 50 50 44 C46 38 44 30 40 22 "
                  "C36 16 30 14 20 14 C12 14 6 12 0 12 Z", c), 0, 0, scale)


# ------------------------------------------------------------------ military

@fl("American Legion")
def american_legion(k):
    k.face = k.lin([(0, "#dfe6ee"), (1, "#b8c8d8")])
    k.add(path("M150 30 C200 20 250 40 300 30 L300 130 C250 140 200 120 150 130 Z", "#d8323a", .35),
          "".join(path(f"M150 {40 + i * 18} C200 {30 + i * 18} 250 {50 + i * 18} 300 {40 + i * 18}", "none",
                       stroke="#ffffff", sw=6, opacity=.6) for i in range(5)),
          g(person("#5a6a5a", 86), 30, 34), rect(14, 40, 16, 60, "#c8323a", opacity=.8), rect(14, 40, 8, 26, "#1f3f8a"),
          circle(84, 80, 16, "#d9a52a"), circle(84, 80, 11, "#1f3f8a"), star(84, 80, 8, "#d9a52a"))
    frame(k, "#ffffff", stroke="#6a7a8a", sw=1, ls=2)
    five(k)
    k.tag("THE AMERICAN LEGION", 131, 11, "#b89a3a", SERIF, "700", 1)
    k.tag("FLORIDALEGION.ORG", 144, 9, "#4a4a4a", SANS, "700", 1)


@fl("Blue Angels")
def blue_angels(k):
    k.face = k.lin([(0, "#5ab0e8"), (.6, "#a8d8f2"), (.8, "#f2f2e8"), (1, "#3a9ad0")])
    k.add("".join(g(jet(), x, y, 1.0, rotate=-12) for x, y in ((10, 70), (40, 50), (40, 90), (70, 68))),
          rect(0, 122, 300, 28, "#2a7ab8", opacity=.6))
    frame(k, "#f2d23a", stroke="#1f2f6a", sw=1)
    five(k)
    k.tag("HOME OF THE Blue Angels", 141, 12, "#f2d23a", SANS, "800", .4, stroke=NAVY, sw=.5)


@fl("Support Our Troops")
def support_troops(k):
    k.face = WHITE
    k.add(path("M0 26 C80 10 200 34 300 14 L300 26 C200 46 80 22 0 40 Z", "#c8202a"),
          path("M0 18 C80 2 200 26 300 6 L300 14 C200 34 80 10 0 26 Z", "#1f3f8a"),
          "".join(star(200 + i * 14, 16 - i * 1, 3, "#ffffff") for i in range(5)),
          rect(14, 50, 44, 50, "#1f3f8a"), "".join(rect(14, 54 + i * 9, 44, 4, "#c8202a") for i in range(5)),
          g(person("#ffffff", 50), 24, 54), g(person("#1f3f8a", 44), 52, 62))
    holes(k, "#c8ccd0", 1)
    decal(k)
    k.head("FLORIDA", 33, 26, "#c8202a", SANS, "800", 1, stroke="#ffffff", sw=1.4)
    five(k, "#1f4fa8")
    k.tag("Support Our Troops!", 140, 15, "#c8202a", SANS, "900", 0, "italic")


@fl("U.S. Coast Guard")
def coast_guard(k):
    k.face = WHITE
    k.add(rect(4, 4, 292, 142, "none", rx=11, stroke="#1f3f8a", sw=3),
          poly([(30, 0), (86, 0), (60, 150), (4, 150)], "#c8202a"), poly([(92, 0), (100, 0), (74, 150), (66, 150)],
                                                                          "#1f3f8a"),
          circle(46, 76, 24, "#ffffff", stroke="#1f3f8a", sw=2), circle(46, 76, 16, "#ffffff", stroke="#c8202a", sw=2),
          rect(40, 68, 12, 14, "#1f3f8a"), rect(40, 68, 12, 4, "#c8202a"))
    holes(k, "#c8ccd0", 1)
    decal(k)
    k.head("FLORIDA", 33, 26, "#c8202a", SANS, "800", 1)
    five(k, "#1f4fa8")
    k.tag("U.S. COAST GUARD", 139, 13, "#c8202a", SANS, "800", 1)


@fl("U.S. Navy")
def navy(k):
    k.face = WHITE
    k.add(rect(4, 4, 292, 142, "none", rx=11, stroke="#d4b02a", sw=3),
          poly([(26, 0), (60, 0), (52, 150), (18, 150)], "#1f2f5a"), poly([(60, 0), (70, 0), (62, 150), (52, 150)],
                                                                           "#d4b02a"),
          g(seal("#1f2f5a", "#d4b02a"), 14, 52, 1.0))
    holes(k, "#c8ccd0", 1)
    decal(k)
    k.head("FLORIDA", 33, 26, "#1f4fa8", SANS, "800", 1)
    five(k, "#1f4fa8")
    k.tag("U.S. NAVY", 140, 14, NAVY, SANS, "800", 1.4)


# ------------------------------------------------------------------ sports

@fl("Florida Panthers")
def florida_panthers(k):
    k.face = "#c8102e"
    k.add(g(shield(NAVY, "#c8a04a", 3), 14, 44, 1.15), g(cat_head("#c8a04a", "#ffffff", NAVY), 24, 58, .62),
          text(48, 58, "FLORIDA", 7, "#ffffff", "800", SANS))
    holes(k, "#ffffff", .8)
    decal(k)
    k.head("FLORIDA", 33, 26, "#ffffff", SANS, "700", 1.2)
    five(k, "#ffffff")
    k.tag("FLORIDA PANTHERS", 141, 10, "#c8a04a", SANS, "900", .6, "italic")


@fl("Golf Capital of the World")
def golf_capital(k):
    k.face = k.lin([(0, "#f2f6e8"), (.5, "#e8f0c8"), (.7, "#7ab84a"), (1, "#3a8a3a")])
    k.add(circle(150, 92, 30, "#f2d23a"), path("M0 96 C80 86 220 86 300 96 L300 150 L0 150 Z", "#5aa83a"),
          "".join(palm(x, 96, 44, "#3a5a2a") for x in (14, 40, 250, 276)),
          circle(150, 48, 6, INK), path("M146 56 L154 56 L158 84 L162 106 L156 106 L150 88 L144 106 L138 106 L144 84 Z",
                                         INK),
          path("M146 58 L126 40 L130 36 L150 58", INK))
    holes(k, "#ffffff", .8)
    decal(k)
    k.head("Golf Capital of the World", 26, 15, "#3a3a2a", SERIF, "700", 0, sx=.8)
    split(k, INK, y=110, size=60)
    k.tag("FLORIDA", 143, 17, "#ffffff", SERIF, "700", 3)


@fl("Jacksonville Jaguars")
def jaguars(k):
    k.face = WHITE
    k.add(rect(0, 120, 300, 30, "#101010"), g(cat_head("#d9a52a", "#0a7a8a", INK), 14, 50, 1.0),
          circle(30, 74, 2, INK), circle(60, 74, 2, INK), circle(36, 90, 2, INK), circle(54, 92, 2, INK))
    holes(k, "#c8ccd0", 1)
    decal(k)
    k.head("FLORIDA", 33, 26, "#0a7a8a", SANS, "700", 1.2)
    five(k)
    k.tag("JACKSONVILLE JAGUARS", 143, 15, "#d9a52a", BLOCK, "900", .8)


@fl("Miami Dolphins")
def miami_dolphins(k):
    k.face = "#0a9aa8"
    k.add(circle(48, 80, 20, "#f26a21"), sh.sun_rays(48, 80, 22, 32, "#f26a21", 180, 360, 9, 3),
          path("M8 92 C20 72 50 64 80 72 L92 66 L88 76 C70 80 46 82 24 96 Z", "#ffffff"))
    holes(k, "#ffffff", .8)
    decal(k)
    k.head("FLORIDA", 33, 26, "#ffffff", SANS, "700", 1.2)
    five(k, "#ffffff")
    k.tag("MIAMI", 140, 10, "#f26a21", SANS, "900", 1, x=124)
    k.tag("Dolphins", 140, 11, "#ffffff", SANS, "800", 0, "italic", x=170)


@fl("Miami Marlins")
def miami_marlins(k):
    k.face = "#101010"
    k.add(rect(0, 120, 300, 30, "#00a3e0"), g(fish_leaping("#00a3e0", "#ef3340"), 4, 34, .9),
          text(34, 116, "Miami", 16, "#ef3340", "800", SCRIPT))
    holes(k, "#ffffff", .8)
    decal(k)
    k.head("FLORIDA", 33, 26, "#ffffff", SANS, "700", 1.2)
    five(k, "#ffffff", size=64, y=106)
    k.tag("MIAMI MARLINS", 141, 13, "#ffffff", SANS, "800", 2)


@fl("NASCAR")
def nascar(k):
    k.face = WHITE
    k.add(poly([(10, 150), (34, 0), (46, 0), (22, 150)], "#f2c230"), poly([(26, 150), (50, 0), (62, 0), (38, 150)],
                                                                          "#e8202a"),
          poly([(42, 150), (66, 0), (78, 0), (54, 150)], "#1f4fb0"))
    holes(k, "#c8ccd0", 1)
    decal(k)
    k.head("FLORIDA", 33, 26, INK, SANS, "800", 1, x=176, fit=180)
    five(k, x=200)
    k.tag("NASCAR", 141, 15, INK, SANS, "900", 1, "italic", x=176)


@fl("Orlando City Soccer")
def orlando_city(k):
    k.face = "#61259e"
    k.add(g(shield("#61259e", "#d9a52a", 3), 128, 66, .75), circle(150, 88, 14, "#d9a52a"),
          circle(150, 88, 9, "#61259e"))
    holes(k, "#ffffff", .8)
    decal(k)
    k.head("FLORIDA", 33, 26, "#ffffff", SANS, "700", 1.2)
    split(k, "#ffffff", y=112, size=62)
    k.tag("ORLANDO CITY", 141, 12, "#ffffff", SANS, "800", 1.4)


@fl("Orlando Magic")
def orlando_magic(k):
    k.face = "#101010"
    k.add(circle(52, 82, 26, "#0077c0"), path("M28 72 C40 76 64 76 76 72 M28 92 C40 88 64 88 76 92 M52 56 L52 108",
                                              "none", stroke="#ffffff", sw=1.6),
          star(20, 66, 7, "#ffffff"), star(14, 90, 5, "#ffffff"), star(28, 108, 4, "#c4ced4"))
    holes(k, "#ffffff", .8)
    decal(k)
    k.head("FLORIDA", 33, 26, "#ffffff", SANS, "700", 1.2)
    five(k, "#ffffff")
    k.tag("ORLANDO MAGIC", 140, 13, "#ffffff", SANS, "800", 1.2)


@fl("Play Tennis")
def play_tennis(k):
    k.face = k.lin([(0, "#bfe4f6"), (.5, "#e8f2d8"), (1, "#5ab84a")])
    k.add(circle(40, 76, 36, "#e8e85a"), path("M10 60 C30 70 30 90 12 102 M68 52 C50 64 50 88 70 100", "none",
                                              stroke="#ffffff", sw=2.4),
          "".join(line(0, 108 + i * 6, 300, 100 + i * 6, "#ffffff", 1, .7) for i in range(4)),
          "".join(line(i * 16, 108, i * 16 + 4, 124, "#ffffff", 1, .7) for i in range(19)))
    frame(k, "#1f4fa8")
    five(k)
    k.tag("Play Tennis!", 140, 15, "#1f4fa8", SANS, "800", 0)


@fl("Police Athletic League")
def police_athletic(k):
    k.face = WHITE
    k.add("".join(line(0, 70 + i * 8, 300, 70 + i * 8, "#8ab0d8", 1) for i in range(8)),
          path("M18 46 L66 46 L66 86 C66 104 52 114 42 118 C32 114 18 104 18 86 Z", "#ffffff", stroke="#1f4fa8", sw=4),
          path("M28 66 L56 66 L52 96 L42 102 L32 96 Z", "#5a8ad0"),
          rect(12, 8, 28, 14, "none", stroke="#8a9aa6", sw=1), text(26, 18, "MONTH", 6, "#8a9aa6", "700", SANS),
          rect(260, 8, 28, 14, "none", stroke="#8a9aa6", sw=1), text(274, 18, "YEAR", 6, "#8a9aa6", "700", SANS))
    holes(k, "#c8ccd0", 1)
    k.head("FLORIDA", 33, 26, "#1f4fa8", SANS, "700", 1.2)
    five(k, "#2a3a5a")
    k.tag("POLICE", 131, 10, NAVY, SERIF, "700", 1)
    k.tag("ATHLETIC LEAGUE", 143, 11, NAVY, SERIF, "700", 1)


@fl("Tampa Bay Rays")
def rays_plate(k):
    k.face = WHITE
    k.add(sh.sun_rays(26, 70, 4, 16, "#f2c230", 200, 340, 6, 2),
          text(48, 92, "RAYS", 22, NAVY, "700", SERIF, ls=-.5), circle(82, 90, 2, "#8fbce6"))
    holes(k, "#c8ccd0", 1)
    decal(k)
    k.head("FLORIDA", 33, 26, NAVY, SANS, "700", 1.2)
    five(k, "#1f4fa8")
    k.tag("raysbaseball.com", 140, 14, NAVY, SANS, "700", .2)


@fl("Tampa Bay Lightning")
def lightning(k):
    k.face = "#0b3a9a"
    k.add(circle(48, 82, 32, "none", stroke="#ffffff", sw=3),
          path("M70 54 L36 84 L52 84 L26 112 L66 78 L50 78 Z", "#ffffff"))
    holes(k, "#ffffff", .8)
    decal(k)
    k.head("FLORIDA", 33, 26, "#ffffff", SANS, "700", 1.2)
    five(k, "#ffffff")


@fl("U.S. Olympic Spirit")
def olympic(k):
    k.face = WHITE
    rings = (("#0085c7", 22, 90), ("#141414", 44, 90), ("#df0024", 66, 90), ("#f4c300", 33, 100), ("#009f3d", 55, 100))
    k.add(text(46, 76, "USA", 26, "#d8202a", "900", SANS, ls=0),
          "".join(circle(x, y, 9, "none", stroke=c, sw=2.4) for c, x, y in rings))
    holes(k, "#c8ccd0", 1)
    decal(k)
    k.head("FLORIDA", 33, 26, NAVY, SANS, "700", 1.2)
    five(k)
    k.tag("GO TEAM USA", 140, 13, INK, SANS, "800", 1)


@fl("Swim for Life")
def swim_for_life(k):
    k.face = k.lin([(0, "#2a2a4a"), (.35, "#8a4a6a"), (.55, "#e89a5a"), (.6, "#3ab0c0"), (1, "#1f7a9a")])
    k.add(circle(150, 64, 14, "#f6c26a"), rect(0, 122, 300, 28, "#2a2a2a"),
          palm(270, 80, 60, INK), palm(258, 80, 44, INK),
          circle(140, 92, 4, INK), path("M120 96 C130 92 150 92 166 96", "none", stroke=INK, sw=3))
    holes(k, "#ffffff", .7)
    decal(k)
    k.head("FLORIDA", 33, 26, "#ffffff", SANS, "700", 1.2)
    split(k, "#ffffff", y=110, size=62)
    k.tag("SWIM FOR LIFE", 142, 10, "#c8c8c8", SANS, "600", 4)


@fl("Share the Road")
def share_the_road(k):
    k.face = k.lin([(0, "#5ab0e0"), (.5, "#bfe4f2"), (1, "#7ab84a")])
    k.add(path("M60 150 C90 110 150 90 300 84 L300 104 C180 110 130 130 120 150 Z", "#5a5a5a"),
          path("M90 150 C120 120 170 104 300 96", "none", stroke="#ffffff", sw=1.6),
          circle(26, 96, 12, "none", stroke=INK, sw=3), circle(66, 96, 12, "none", stroke=INK, sw=3),
          path("M26 96 L42 76 L66 96 M42 76 L56 76 M38 76 L46 96", "none", stroke=INK, sw=2.4),
          circle(48, 44, 5, INK), path("M44 50 L52 52 L50 70 L42 78 Z", INK),
          rect(0, 126, 300, 20, "#1f4f2a", opacity=.7))
    holes(k, "#ffffff", .8)
    decal(k)
    k.head("FLORIDA", 33, 24, "#ffffff", SERIF, "900", 1.5, stroke=INK, sw=1.2)
    five(k)
    k.tag("www", 141, 10, "#f2d23a", SANS, "900", 0, x=26)
    k.tag("ShareTheRoad", 141, 15, "#f2d23a", SANS, "900", 0)
    k.tag("org", 141, 10, "#f2d23a", SANS, "900", 0, x=276)


@fl("Inter Miami CF")
def inter_miami(k):
    k.face = "#101010"
    pink = "#f5b6cd"
    k.add(path("M50 50 C40 60 30 62 20 58 C30 66 40 70 48 70 L48 116 M50 50 C60 60 70 62 80 58 C70 66 60 70 52 70 "
               "L52 116 M40 84 L60 84 M38 100 L62 116 M62 100 L38 116", "none", stroke=pink, sw=2.4),
          circle(50, 46, 4, pink))
    holes(k, "#ffffff", .8)
    decal(k)
    k.head("FLORIDA", 33, 26, pink, SANS, "700", 1.2)
    five(k, "#ffffff")
    k.tag("INTER MIAMI CF", 140, 13, pink, SANS, "800", 1.4)


# ------------------------------------------------------------------ causes

@fl("Agricultural Education")
def ag_education(k):
    k.face = k.lin([(0, "#e8f2f8"), (1, "#bfd8ea")])
    k.add(circle(48, 78, 34, "#d9a52a"), circle(48, 78, 28, "#1f3f8a"), circle(48, 78, 20, "#e8c84a"),
          text(48, 84, "FFA", 13, "#1f3f8a", "900", SANS), path("M30 56 C40 46 56 46 66 56 L48 62 Z", "#d9a52a"))
    holes(k, "#ffffff", .8)
    decal(k)
    k.head("FLORIDA", 33, 26, "#1f3f8a", SANS, "700", 1.2)
    five(k, "#d8202a")
    k.tag("Agricultural Education", 140, 14, "#d9a52a", SANS, "800", 0)


@fl("America the Beautiful")
def america_beautiful(k):
    k.face = k.lin([(0, "#f2d8a0"), (.5, "#f29a4a"), (1, "#d8602a")])
    k.add(g(sh.eagle_head(), 8, 26, 1.3), g(flag(0, 0, 70, 40), 0, 108, 1.0))
    holes(k, "#ffffff", .8)
    decal(k)
    k.head("FLORIDA", 33, 26, "#d8202a", SANS, "900", 1.2, stroke="#ffffff", sw=1)
    five(k)
    k.tag("America the Beautiful", 140, 13, "#1f3f8a", SANS, "800", 0, x=170)


@fl("Big Brothers Big Sisters")
def big_brothers(k):
    k.face = k.lin([(0, "#8ac8f0"), (.5, "#e8f2f8"), (.65, "#e8d8b0"), (1, "#d8c8a0")])
    k.add(rect(0, 70, 300, 10, "#3a9ad0"),
          "".join(path(f"M{x} 112 L{x + 10} 76 L{x + 36} 76 L{x + 30} 100 L{x + 40} 112", "none", stroke="#8a6a3a",
                       sw=3) for x in (20, 60)), rect(30, 78, 24, 14, "#6a8aa8"))
    holes(k, "#ffffff", .8)
    decal(k)
    k.head("FLORIDA", 33, 26, INK, SANS, "700", 1.2)
    five(k)
    k.tag("Big Brothers Big Sisters.", 140, 14, INK, SANS, "700", 0)


@fl("Challenger Columbia")
def challenger(k):
    k.face = WHITE
    k.add(rect(4, 4, 292, 142, "none", rx=11, stroke="#d8202a", sw=4),
          path("M40 110 L40 60 C40 46 46 40 52 36 C58 40 64 46 64 60 L64 110 Z", "#ffffff", stroke=INK, sw=2),
          poly([(40, 86), (20, 110), (40, 110)], INK), poly([(64, 86), (84, 110), (64, 110)], INK),
          rect(44, 110, 16, 10, "#8a8a8a"), path("M42 120 C38 130 66 130 62 120", "#f2a02a"))
    holes(k, "#c8ccd0", 1)
    decal(k)
    k.head("FLORIDA", 30, 22, "#d8202a", SANS, "800", 2)
    five(k, "#1f4fa8")
    k.tag("CHALLENGER • COLUMBIA", 137, 11, NAVY, SERIF, "700", .6)


@fl("End Breast Cancer")
def end_breast_cancer(k):
    k.face = k.lin([(0, "#e8f2f8"), (1, "#c8dcec")])
    k.add(path("M30 120 C20 90 24 60 40 50 C30 40 34 26 48 26 C62 26 66 40 56 50 C72 60 76 90 66 120",
               "none", stroke="#2a4aa8", sw=3),
          path("M20 60 C30 70 40 72 48 70 C56 72 66 70 76 60", "none", stroke="#2a4aa8", sw=3),
          path("M48 76 C44 70 52 68 50 76 L44 90 M50 76 L56 90", "none", stroke="#e8508a", sw=3))
    holes(k, "#ffffff", .8)
    decal(k)
    k.head("End Breast Cancer", 28, 15, NAVY, SERIF, "700", 0)
    five(k)
    k.tag("FLORIDA", 140, 14, "#e8508a", SANS, "800", 1.4, stroke="#2a4aa8", sw=.4)


@fl("Fallen Law Enforcement Officers")
def fallen_officers(k):
    k.face = WHITE
    k.add(rect(14, 0, 6, 150, "#1f3f8a"), rect(0, 40, 80, 6, "#1f3f8a"),
          star(10, 80, 4, "#1f3f8a"), star(10, 100, 4, "#1f3f8a"), star(10, 120, 4, "#1f3f8a"),
          circle(52, 82, 22, "#ffffff", stroke="#4a4a4a", sw=1.6),
          path("M40 92 C44 80 56 76 66 82 L58 92 Z", "#4a4a4a"),
          text(52, 66, "HONORING", 5, "#4a4a4a", "700", SANS),
          text(52, 102, "LAW ENFORCEMENT", 4, "#4a4a4a", "700", SANS))
    holes(k, "#c8ccd0", 1)
    decal(k)
    k.head("FLORIDA", 33, 26, INK, SANS, "800", 2, x=160)
    five(k, x=200)
    k.tag("“A HERO REMEMBERED NEVER DIES”", 140, 9, INK, SANS, "700", .4, x=160)


@fl("Family First")
def family_first(k):
    k.face = k.lin([(0, "#bfe4f6"), (.55, "#f2e8d0"), (1, "#e8c890")])
    k.add(rays(150, 150, "#f2c890", 9, 120, 200, .3),
          g(person("#1f3f8a", 46), 128, 58), g(person("#d8202a", 40), 150, 64), g(person("#2a8a4a", 26), 168, 80),
          path("M136 62 L118 50 M178 84 L190 76", "none", stroke="#1f3f8a", sw=3))
    frame(k, "#1f4fa8")
    split(k, INK, y=110, size=60)
    k.tag("Family First", 140, 15, "#1f4fa8", SANS, "800", 0)


@fl("Family Values")
def family_values(k):
    k.face = "#101010"
    k.add(circle(150, 86, 20, "#2a6ab0"), g(person("#ffffff", 22), 138, 74), g(person("#ffffff", 18), 152, 78))
    holes(k, "#ffffff", .7)
    decal(k)
    k.head("FAMILY VALUES", 28, 17, "#ffffff", SANS, "700", 1)
    split(k, "#ffffff", y=110, size=62)
    k.tag("FLORIDA", 142, 18, "#ffffff", SANS, "700", 2)


@fl("Florida Sheriffs Association")
def sheriffs(k):
    k.face = WHITE
    k.add(rect(0, 118, 300, 3, "#d9a52a"), rect(0, 124, 300, 2, "#2a7a4a"),
          path("M22 104 C10 90 10 66 22 52 M74 104 C86 90 86 66 74 52", "none", stroke="#a89a4a", sw=4),
          circle(48, 78, 22, "#ffffff", stroke="#d9a52a", sw=3), star(48, 78, 17, "#d9a52a"),
          star(48, 78, 8, "#1f3f8a"))
    holes(k, "#c8ccd0", 1)
    decal(k)
    k.head("FLORIDA", 33, 26, "#2a7a4a", SANS, "700", 1.2)
    five(k)
    k.tag("FLORIDA SHERIFFS", 133, 11, "#2a7a4a", SERIF, "700", 2)
    k.tag("ASSOCIATION", 145, 11, "#2a7a4a", SERIF, "700", 2)


@fl("Choose Life")
def choose_life(k):
    k.face = "#f6e84a"
    k.add(circle(30, 82, 18, "#ffffff", stroke="#1f3f8a", sw=2), circle(66, 86, 16, "#ffffff", stroke="#d8202a", sw=2),
          path("M14 74 C18 62 40 60 46 74 M52 78 C56 66 76 66 80 78", "none", stroke="#c88a2a", sw=4),
          circle(24, 80, 1.6, INK), circle(36, 80, 1.6, INK), circle(60, 84, 1.6, INK), circle(72, 84, 1.6, INK),
          path("M24 90 C28 94 34 94 38 90 M60 94 C64 98 70 98 74 94", "none", stroke="#d8202a", sw=1.4),
          path("M72 68 L80 64 L80 72 Z M88 68 L80 64 L80 72 Z", "#e8508a"))
    holes(k, "#ffffff", .9)
    decal(k)
    k.head("Choose life", 30, 22, "#d8202a", SANS, "700", 0)
    five(k, "#1f4fa8")
    k.tag("FLORIDA", 142, 16, "#d8202a", SANS, "800", 1)


@fl("Disease Prevention & Early Detection")
def disease_prevention(k):
    k.face = WHITE
    k.add("".join(path(f"M{-20 + i * 30} 150 L{60 + i * 34} {40 - i * 4} "
                       f"L{70 + i * 34} {44 - i * 4} L{-6 + i * 30} 150 Z",
                       "#f27a2a", .85) for i in range(3)),
          path("M0 70 L300 20 L300 30 L0 84 Z", "#2a9ad0", .5),
          g(runner(INK), 16, 50, 1.0), g(runner(INK), 46, 52, .95))
    holes(k, "#c8ccd0", 1)
    decal(k)
    k.head("FLORIDA", 30, 20, "#d8202a", SANS, "800", 6)
    five(k)
    k.tag("DISEASE PREVENTION & EARLY DETECTION", 140, 8.5, "#3a3a3a", SANS, "800", .4)


@fl("Fraternal Order of Police")
def fop(k):
    k.face = "#101010"
    k.add(rect(0, 46, 300, 3, "#1f4fa8"), star(46, 80, 30, "#d9a52a", inner=.5), star(46, 80, 16, "#1f3f8a", inner=.5),
          text(46, 84, "FOP", 8, "#ffffff", "900", SANS), text(46, 122, "SUPPORTER", 6, "#ffffff", "800", SANS))
    holes(k, "#ffffff", .7)
    decal(k)
    k.head("FLORIDA", 33, 26, "#d9a52a", SANS, "700", 1.2)
    five(k, "#ffffff")
    k.tag("FRATERNAL ORDER OF POLICE", 140, 10, "#ffffff", SANS, "800", .6)


@fl("Freemasonry")
def freemasonry(k):
    k.face = k.lin([(0, "#f2f6fa"), (1, "#d8e8f2")])
    k.add(g(sh.square_compass("#1f3f8a"), 10, 46, 1.6))
    holes(k, "#c8ccd0", 1)
    decal(k)
    k.head("FLORIDA", 33, 26, "#1f4fa8", SANS, "700", 1.2)
    five(k, "#1f4fa8")
    k.tag("In God We Trust", 140, 14, "#1f4fa8", SANS, "700", .2)


@fl("Hospice: Every Day Is A Gift")
def hospice(k):
    k.face = k.lin([(0, "#f6f0d8"), (.6, "#f6c88a"), (1, "#f28a3a")], x2=1, y2=0)
    k.add(g(butterfly("#e8862a", INK), 18, 56, 1.2))
    holes(k, "#ffffff", .8)
    decal(k)
    k.head("FLORIDA", 33, 22, "#5a2a8a", SANS, "700", 1.2)
    five(k)
    k.tag("HOSPICE: Every Day Is A Gift", 140, 12, "#5a2a8a", SERIF, "700", 0, "italic")


@fl("Imagine")
def imagine(k):
    k.face = k.lin([(0, "#bfe4f6"), (1, "#7ac0e8")])
    k.add(path("M126 70 C136 60 148 64 150 76 C152 64 164 60 174 70 C166 76 160 86 150 92 C140 86 134 76 126 70 Z",
               "none", stroke="#ffffff", sw=2),
          path("M136 96 C142 90 158 90 164 96", "none", stroke="#d8202a", sw=2))
    holes(k, "#ffffff", .8)
    decal(k)
    k.head("IMAGINE", 30, 20, "#f2d23a", SANS, "900", 8, stroke="#3a3a3a", sw=1.4)
    split(k, INK, y=110, size=60)
    k.tag("FLORIDA", 142, 14, "#1f3f3a", SERIF, "700", 3)


@fl("In God We Trust")
def in_god_we_trust(k):
    k.face = WHITE
    k.add(path("M0 120 C80 100 200 120 300 106 L300 150 L0 150 Z", "#d8202a"),
          "".join(path(f"M0 {124 + i * 6} C80 {104 + i * 6} 200 {124 + i * 6} 300 {110 + i * 6}", "none",
                       stroke="#ffffff", sw=2.4) for i in range(4)),
          path("M0 116 C30 108 60 106 90 110 L90 130 C60 126 30 128 0 134 Z", "#1f3f8a"),
          text(42, 64, "IN", 12, "#c8a04a", "900", SERIF), text(46, 84, "GOD", 22, "#c8a04a", "900", SERIF, ls=0),
          text(80, 74, "WE", 9, "#c8a04a", "900", SERIF), text(48, 102, "TRUST", 18, "#c8a04a", "900", SERIF, ls=0),
          circle(272, 136, 8, "#d9a52a"))
    holes(k, "#c8ccd0", 1)
    decal(k)
    k.head("FLORIDA", 33, 26, "#d8202a", SANS, "800", 1.2)
    five(k)


@fl("Invest in Children")
def invest_children(k):
    k.face = k.lin([(0, "#bfe4f6"), (.5, "#5ac0d8"), (.62, "#f2e0b8"), (1, "#e8c890")])
    k.add(palm(150, 120, 80, "#2a8a4a"), g(sh.child(), 132, 84, 1.0), g(sh.child("#d8202a"), 156, 84, 1.0),
          path("M262 120 l6 -10 l6 10 M276 118 l6 -10 l6 10", "none", stroke="#6a4a2a", sw=2))
    holes(k, "#ffffff", .8)
    decal(k)
    k.head("FLORIDA", 33, 24, INK, SERIF, "400", 4)
    split(k, INK, y=110, size=60)
    k.tag("Invest in Children", 141, 15, "#1f4fa8", SCRIPT, "700", 0)


@fl("Lauren's Kids")
def laurens_kids(k):
    k.face = k.lin([(0, "#f2f6e8"), (.6, "#f6f2c8"), (1, "#e8f2f8")], x2=1, y2=0)
    k.add(path("M48 112 C20 90 8 70 20 56 C30 44 44 50 48 62 C52 50 66 44 76 56 C88 70 76 90 48 112 Z", "none",
               stroke="#e8508a", sw=6),
          path("M48 104 C26 86 18 70 26 60 C34 52 44 56 48 66", "none", stroke="#3ab0d8", sw=3),
          path("M48 66 C52 56 62 52 70 60 C78 70 70 86 48 104", "none", stroke="#f2c230", sw=3),
          path("M80 44 L86 38 L92 44 L86 50 Z", "#3ab0d8"))
    holes(k, "#c8ccd0", 1)
    decal(k)
    k.head("FLORIDA", 33, 26, INK, SANS, "700", 1.2, x=176, fit=180)
    five(k)
    k.tag("LAURENSKIDS.ORG", 141, 12, "#3ab0d8", SANS, "800", 2)


@fl("Live the Dream")
def live_the_dream(k):
    k.face = "#f2f4f6"
    k.add(g(wavy_flag(k, .45), 0, 0), path("M130 120 C130 96 138 86 150 86 C162 86 170 96 170 120 Z", "#3a3a3a"),
          circle(150, 72, 11, "#3a3a3a"), rect(136, 104, 28, 16, "#6a6a6a"))
    holes(k, "#ffffff", .8)
    decal(k)
    k.head("Florida", 30, 22, "#ffffff", SCRIPT, "700", 0, stroke="#1f3f8a", sw=1)
    split(k, INK, y=110, size=60)
    k.tag("Live the Dream", 141, 13, "#3a3a3a", SERIF, "700", 0)


@fl("K9s United")
def k9s_united(k):
    k.face = WHITE
    k.add(g(sh.dog_head("#2a2a2a", "#141414"), 14, 46, 1.1), g(sh.dog_head("#4a4a4a", "#141414"), 40, 52, 1.0),
          rect(0, 46, 300, 2, "#1f3f8a"), text(50, 112, "K9s UNITED", 11, "#1f3f8a", "900", SANS, ls=0))
    holes(k, "#c8ccd0", 1)
    decal(k)
    k.head("FLORIDA", 33, 24, "#1f4fa8", SANS, "800", 1.2)
    k.add(text(48, 14, "“BECAUSE MY SERVICE MATTERS”", 5, INK, "800", SANS))
    five(k, "#1f4fa8")
    k.tag("K9SUNITED.ORG", 141, 13, "#1f3f8a", SANS, "900", 1)


@fl("Florida Stands with Israel")
def stands_with_israel(k):
    k.face = WHITE
    k.add(path("M0 0 L300 0 L300 40 C200 52 100 36 0 46 Z", "#1f4fa8"),
          path("M0 124 C100 110 200 130 300 116 L300 150 L0 150 Z", "#1f4fa8"),
          poly([(48, 46), (72, 88), (24, 88)], "none", stroke="#1f4fa8", sw=4),
          poly([(48, 102), (72, 60), (24, 60)], "none", stroke="#1f4fa8", sw=4),
          circle(60, 98, 16, "#f28a1e"),
          "".join(ellipse(48 + 10 * math.cos(math.radians(a)), 74 + 10 * math.sin(math.radians(a)), 8, 4, "#ffffff",
                          rotate=a) for a in range(0, 360, 60)), circle(48, 74, 3, "#f2c230"))
    holes(k, "#ffffff", .9)
    decal(k)
    k.head("FLORIDA", 33, 26, "#ffffff", SANS, "700", 1.2)
    k.serial(196, 110, 66, INK, chars="JRM11", sx=.66)  # the hashed serial spelled a slur
    k.tag("FLORIDA STANDS WITH ISRAEL", 142, 9, "#ffffff", SANS, "800", .6)


@fl("Horse Country")
def horse_country(k):
    k.face = k.lin([(0, "#5ab0e8"), (.45, "#bfe4f2"), (.55, "#5ab84a"), (1, "#3a8a3a")])
    k.add("".join(rect(0, 60 + i * 14, 300, 4, "#ffffff") for i in range(3)),
          "".join(rect(20 + i * 70, 54, 5, 56, "#ffffff") for i in range(5)),
          g(path("M30 120 C28 100 30 80 36 66 C40 54 50 46 60 44 L64 38 L68 46 C76 52 80 62 78 72 C74 76 68 74 64 70 "
               "C60 80 62 100 70 120 Z", "#8a4a1a") +
            path("M58 46 C50 52 44 64 42 80", "none", stroke=INK, sw=4), -6, 30, .82))
    holes(k, "#ffffff", .8)
    decal(k)
    k.head("FLORIDA", 33, 26, "#ffffff", SANS, "700", 1.2)
    five(k)
    k.tag("Horse Country", 140, 15, "#ffffff", SANS, "800", 0, stroke="#2a5a2a", sw=.6)


@fl("Stop Child Abuse")
def stop_child_abuse(k):
    k.face = k.rad([(0, "#f6e05a"), (1, "#f2a02a")], .9, .1, .9)
    k.add(sh.sun_rays(270, 20, 16, 40, "#f2c230", 90, 270, 9, 2),
          path("M24 120 C14 100 14 80 20 64 L14 44 C12 38 18 36 20 42 L28 60 L28 34 C28 28 36 28 36 34 L38 58 "
               "L42 30 C42 24 50 24 50 30 L48 60 L56 38 C58 32 66 34 64 40 L58 70 C66 62 74 64 72 72 C62 86 60 104 "
               "56 120 Z", "#2a6ad8"),
          path("M40 96 C30 88 28 80 34 76 C38 74 40 76 42 80 C44 76 46 74 50 76 C56 80 54 88 40 96 Z", "#d8202a"))
    holes(k, "#ffffff", .8)
    decal(k)
    k.head("Florida", 30, 24, "#d8202a", SANS, "800", 0)
    five(k)
    k.tag("Stop Child Abuse", 141, 14, "#d8202a", SANS, "900", 0)


@fl("Stop Heart Disease")
def stop_heart(k):
    k.face = k.lin([(0, "#f2d84a"), (.2, "#e85a3a"), (.5, "#f6f6f6"), (.8, "#bfe0f2"), (1, "#3a6ad0")])
    k.add(path("M150 108 C120 88 112 70 126 60 C136 54 146 60 150 68 C154 60 164 54 174 60 C188 70 180 88 150 108 Z",
               "#d8202a", stroke="#f2d23a", sw=3))
    holes(k, "#ffffff", .8)
    decal(k)
    k.head("FLORIDA", 30, 18, "#f6e05a", SANS, "900", 9, stroke="#c8202a", sw=1)
    split(k, INK, y=110, size=60)
    k.tag("Stop Heart Disease", 142, 12, "#f2d23a", SANS, "800", 0, stroke=INK, sw=.4)


@fl("Support Autism Programs")
def support_autism(k):
    k.face = k.lin([(0, "#d8eaf6"), (1, "#a8cce8")])
    k.add(rect(0, 0, 300, 44, "#1f4fa8"), rect(0, 124, 300, 26, "#1f4fa8"),
          sh.puzzle(30, 70, 14, "#d8202a"), sh.puzzle(62, 66, 14, "#f2c230", 30), sh.puzzle(32, 100, 14, "#1f8a3a", 70),
          sh.puzzle(64, 98, 14, "#3a9ad8", 110))
    holes(k, "#ffffff", .9)
    decal(k)
    k.head("FLORIDA", 33, 26, "#f2d23a", SANS, "700", 1.2)
    five(k, y=108)
    k.tag("Support AUTISM Programs", 141, 12, "#f2d23a", SANS, "800", 0)


@fl("Support Education")
def support_education(k):
    k.face = k.lin([(0, "#f6d87a"), (.5, "#f29a3a"), (1, "#e87a2a")])
    k.add(path("M0 112 C80 104 200 104 300 110 L300 150 L0 150 Z", "#f2c890"),
          palm(40, 112, 80, "#2a3a2a"), palm(20, 112, 60, "#2a3a2a"),
          circle(60, 92, 6, INK), path("M54 98 L66 98 L68 112 L52 112 Z", INK), rect(62, 100, 12, 8, "#ffffff"))
    holes(k, "#ffffff", .8)
    decal(k)
    k.head("FLORIDA", 33, 26, "#ffffff", SANS, "700", 1.2)
    five(k)
    k.tag("SUPPORT EDUCATION", 142, 13, "#d8202a", SANS, "900", .6)


@fl("Support Homeownership For All")
def homeownership(k):
    k.face = k.lin([(0, "#f2a05a"), (.55, "#f6d87a"), (.65, "#3ab0d8"), (1, "#e8c890")])
    k.add(palm(20, 100, 70, INK), palm(280, 100, 70, INK), g(sh.realtor_sign("#1f3f8a"), 20, 34, .95),
          rect(0, 126, 300, 18, "#1f3f8a"))
    holes(k, "#ffffff", .8)
    decal(k)
    k.head("FLORIDA", 33, 26, "#1f4fa8", SANS, "700", 1.2)
    five(k)
    k.tag("SUPPORT HOMEOWNERSHIP FOR ALL", 139, 9, "#ffffff", SANS, "800", .4)


@fl("Support Law Enforcement")
def support_law(k):
    k.face = "#101010"
    k.add(rect(0, 120, 300, 30, "#1f2f6a"),
          path("M20 52 L76 52 L76 84 C76 102 62 112 48 118 C34 112 20 102 20 84 Z", "#1f3f8a", stroke="#5a6aa8", sw=2),
          text(48, 92, "PBA", 18, "#d9a52a", "900", SERIF), fl_map("#d9a52a", .3))
    holes(k, "#ffffff", .7)
    decal(k)
    k.head("FLORIDA", 33, 26, "#ffffff", SANS, "700", 1.2)
    five(k, "#ffffff", y=106)
    k.tag("SUPPORT LAW ENFORCEMENT", 142, 14, "#ffffff", SERIF, "700", .4)


@fl("United We Stand")
def united_we_stand(k):
    k.face = k.lin([(0, "#e8f2f8"), (1, "#a8d0ea")])
    k.add(rect(0, 0, 300, 42, "#2a5ab8"), line(150, 30, 150, 124, "#5a5a5a", 2.4),
          g(flag(0, 0, 36, 22, False), 152, 40), rect(152, 66, 26, 16, "#ffffff"),
          line(152, 66, 178, 82, "#d8202a", 2), line(178, 66, 152, 82, "#d8202a", 2))
    holes(k, "#ffffff", .9)
    decal(k)
    k.head("★★ FLORIDA ★★", 33, 22, "#ffffff", SANS, "800", 1.2)
    split(k, "#1f3f8a", y=112, size=60)
    k.tag("UNITED WE STAND", 134, 15, "#d8202a", SERIF, "700", .4)
    k.tag("SEPTEMBER 11, 2001", 145, 7, "#d8202a", SERIF, "700", .8)


@fl("Visit Our Lights")
def visit_lights(k):
    k.face = k.lin([(0, "#bfe4f6"), (.6, "#e8f2f8"), (.7, "#5ab0d8"), (1, "#f2e0b0")])
    k.add(poly([(30, 120), (36, 44), (54, 44), (60, 120)], "#c8402a"), rect(34, 32, 22, 12, INK),
          poly([(32, 32), (45, 22), (58, 32)], INK), rect(30, 30, 30, 3, INK),
          rect(36, 70, 18, 4, "#ffffff"), rect(34, 96, 22, 4, "#ffffff"),
          poly([(56, 38), (110, 26), (110, 50)], "#f6e05a", .5), palm(84, 116, 40, "#2a5a2a"))
    holes(k, "#ffffff", .8)
    decal(k)
    k.head("FLORIDA", 33, 26, "#d8202a", SANS, "800", 1.2)
    five(k)
    k.tag("VisitOurLights.org", 140, 13, "#2a7a3a", SANS, "800", 0)


@fl("Salutes Firefighters")
def salutes_firefighters(k):
    k.face = "#f2f4f6"
    k.add(g(wavy_flag(k, .55), 0, 0), path("M70 150 C120 120 220 126 300 118 L300 150 Z", "#1f3f8a"),
          circle(40, 92, 18, "#e8b88a"), path("M18 90 C18 70 62 70 62 90 L66 94 L14 94 Z", "#d8202a"),
          path("M14 150 C14 120 26 112 40 112 C54 112 66 120 66 150 Z", "#3a3a3a"),
          rect(26, 118, 28, 4, "#f2d23a"))
    holes(k, "#ffffff", .8)
    decal(k)
    k.head("FLORIDA", 33, 26, "#d8202a", SANS, "900", 1.2, "italic", stroke="#ffffff", sw=1)
    five(k)
    k.tag("Salutes Firefighters", 138, 15, "#ffffff", SANS, "900", 0, "italic", x=180)


@fl("Moffitt Cancer Center")
def moffitt(k):
    k.face = WHITE
    k.add(circle(48, 80, 32, "#1f5ab8"), circle(48, 80, 24, "#ffffff"),
          path("M34 96 L34 66 L48 80 L62 66 L62 96", "none", stroke="#1f5ab8", sw=6),
          text(48, 120, "SUPPORT CANCER RESEARCH", 5, "#1f5ab8", "800", SANS))
    holes(k, "#c8ccd0", 1)
    decal(k)
    k.head("FLORIDA", 33, 26, "#1f5ab8", SANS, "700", 1.2)
    five(k)
    k.tag("MOFFITT CANCER CENTER", 140, 13, "#1f5ab8", SANS, "800", 1)


@fl("Margaritaville")
def margaritaville(k):
    k.face = k.lin([(0, "#f6f2d8"), (.4, "#f2d8a0"), (.55, "#2ab8c8"), (.7, "#5ad0d8"), (1, "#f2e0b8")])
    k.add(palm(22, 110, 90, "#2a6a2a"), palm(44, 110, 70, "#2a6a2a"),
          path("M140 50 L180 50 L184 46 L176 54 L144 54 Z M152 50 L160 42 L166 50", "#ffffff"),
          path("M36 92 C30 80 40 72 46 78 C50 82 48 92 42 100 L36 108 Z", "#d8202a"),
          path("M40 80 L38 74 L44 78", "#f2c230"), path("M36 100 L32 112 L40 104", "#2a6ab0"))
    holes(k, "#ffffff", .8)
    decal(k)
    k.head("FLORIDA", 33, 26, "#1f4fa8", SANS, "700", 1.2)
    five(k, "#ffffff", stroke=INK, sw=1.6)
    k.tag("MARGARITAVILLE", 140, 14, "#1f4fa8", SANS, "800", 1)


# ------------------------------------------------------------------ Divine Nine

@fl("Delta Sigma Theta")
def delta_sigma_theta(k):
    divine_nine(k, k.lin([(0, "#c8323a"), (.6, "#e8c8c0"), (1, "#f2e8e0")]), "#ffffff", INK,
                "ΔΣΘ", ("#ffffff", "#b0172a", "#b0172a"), "DELTA SIGMA THETA SORORITY, INC.", "#b0172a", "#b0172a")


@fl("Iota Phi Theta")
def iota_phi_theta(k):
    divine_nine(k, k.lin([(0, "#d8c08a"), (1, "#c8a86a")]), "#4a2a1a", INK, "ΙΦΘ",
                ("#5a3a1a", "#d9a52a", "#d9a52a"), "IOTA PHI THETA FRATERNITY, INC.", "#3a2a1a", "#3a2a1a",
                band=g(fl_map("#3a6a3a", 1.2), 112, 44, 1.0))


@fl("Kappa Alpha Psi")
def kappa_alpha_psi(k):
    divine_nine(k, k.lin([(0, "#a8121e"), (1, "#c8202a")]), "#ffffff", "#ffffff", "ΚΑΨ",
                ("#f2ead8", "#ffffff", "#a8121e"), "", "#ffffff", "#ffffff")
    k.tag("DIVINE NINE", 141, 15, "#ffffff", SANS, "800", 1.2)


@fl("Omega Psi Phi")
def omega_psi_phi(k):
    divine_nine(k, WHITE, INK, INK, "ΩΨΦ", ("#5a2a8a", "#d9a52a", "#d9a52a"), "Omega Psi Phi Fraternity, Inc.",
                INK, INK, SANS, band=rect(0, 136, 300, 14, "#d9a52a"))


@fl("Phi Beta Sigma")
def phi_beta_sigma(k):
    divine_nine(k, WHITE, "#1f4fa8", INK, "ΦΒΣ", ("#ffffff", "#1f4fa8", "#1f4fa8"), "", "#1f4fa8", "#ffffff",
                band=rect(0, 0, 300, 10, "#1f4fa8") + rect(0, 124, 300, 26, "#1f4fa8"))
    k.tag("DIVINE NINE", 142, 15, "#ffffff", SERIF, "900", 1.2)


@fl("Sigma Gamma Rho")
def sigma_gamma_rho(k):
    divine_nine(k, k.lin([(0, "#f2e08a"), (.5, "#f6f0c8"), (1, "#5a8ad8")], x2=1, y2=0), "#1f3f8a", INK, "ΣΓΡ",
                ("#ffffff", "#1f3f8a", "#1f3f8a"), "Sigma Gamma Rho Sorority, Inc.", "#1f3f8a", "#1f3f8a", SCRIPT)


@fl("Zeta Phi Beta")
def zeta_phi_beta(k):
    divine_nine(k, k.lin([(0, "#2a5ad0"), (1, "#1f3fa8")]), "#ffffff", "#ffffff", "ΖΦΒ",
                ("#1f3fa8", "#ffffff", "#ffffff"), "Zeta Phi Beta Sorority, Inc.", "#ffffff", "#ffffff", SCRIPT,
                band=path("M20 20 C26 14 34 14 38 20 C34 18 28 20 26 26 Z", "#ffffff"))


@fl("Alpha Phi Alpha")
def alpha_phi_alpha(k):
    divine_nine(k, k.lin([(0, "#d8b85a"), (1, "#b89a3a")]), INK, INK, "ΑΦΑ", ("#141414", "#d9a52a", "#d9a52a"),
                "ALPHA PHI ALPHA FRATERNITY, INC.", INK, INK, band=g(fl_map("#3a3a1a", 1.2), 112, 44, 1.0))
    k.add(text(40, 140, "19", 10, INK, "700", SANS), text(260, 140, "06", 10, INK, "700", SANS))


@fl("Alpha Kappa Alpha")
def alpha_kappa_alpha(k):
    divine_nine(k, k.lin([(0, "#f2a8c0"), (.5, "#f6d0dc"), (1, "#e888a8")], x2=1, y2=0), "#ffffff", INK, "ΑΚΑ",
                ("#ffffff", "#2a8a4a", "#2a8a4a"), "ALPHA KAPPA ALPHA SORORITY, INC.", "#2a6a3a", "#2a6a3a",
                band=g(fl_map("#3aa85a", 1.2), 112, 44, 1.0))
