"""Florida's collegiate plates, drawn against the FLHSMV license plate brochure
(FLORIDA LICENSE PLATES, rev. Oct 2026, pages 2-5). University of Florida and
Florida State University are in fl.py.

Most of these share one white base: FLORIDA in black across the top, the
DECAL box top right, the school's mark on the left, a five-character serial
on the right and the school's name along the bottom. School marks are never
traced: each becomes plain lettering in the school's colours or a generic
shape (a shield, a seal ring, an owl, a cat's head)."""

import math

from kit import BLOCK, CONDENSED, SANS, SERIF, circle, ellipse, g, line, path, poly, rect, star, text
import shapes as sh
from fl import decal, fl, holes

WHITE = "#eef0ee"
INK = "#141414"


def base(k, face=WHITE, head=INK, serial=INK, hole="#c4c8cc", head_size=26, x=196):
    """The white collegiate base: header, holes, decal box and serial."""
    k.face = face
    holes(k, hole, 1)
    decal(k)
    k.head("FLORIDA", 33, head_size, head, SANS, "700", 1.2)
    k.serial(x, 110, 66, serial, chars=k.number(2, 3), sx=.66)


def name(k, body, fill=INK, size=10, y=134, family=SANS, weight="800", ls=.4, fit=200, style=None):
    k.tag(body, y, size, fill, family, weight, ls, style, fit=fit)


def shield(fill, edge=None, sw=3):
    """A plain heater shield, 60x70."""
    return path("M4 4 L56 4 L56 34 C56 52 44 62 30 68 C16 62 4 52 4 34 Z", fill, stroke=edge, sw=sw)


def seal(ring, field="#ffffff", inner=None, sw=3):
    """A generic round seal, 70x70: two rings and a starred centre."""
    inner = inner or ring
    return (circle(35, 35, 33, field, stroke=ring, sw=sw) + circle(35, 35, 23, "none", stroke=ring, sw=1.4) +
            "".join(circle(35 + 28 * math.cos(i * .3), 35 + 28 * math.sin(i * .3), .9, ring)
                    for i in range(21)) + star(35, 35, 12, inner))


def cat_head(c, eye="#f2d23a", dark="#141414"):
    """A big cat's head facing out, 70x66 (generic panther or lion)."""
    return (path("M10 18 L18 2 L28 14 C32 12 38 12 42 14 L52 2 L60 18 C68 30 66 50 54 60 C46 66 24 66 16 60 "
                 "C4 50 2 30 10 18 Z", c) +
            path("M20 30 L30 34 L22 38 Z M50 30 L40 34 L48 38 Z", eye) +
            path("M30 46 L40 46 L35 52 Z", dark) + path("M35 52 L35 56 M28 58 C32 60 38 60 42 58", "none",
                                                          stroke=dark, sw=1.6))


def lion_mane(c, face, dark="#141414"):
    """A lion's head with a ragged mane, 70x70 (generic)."""
    mane = "".join(poly([(35, 35), (35 + 34 * math.cos(a / 10), 35 + 34 * math.sin(a / 10)),
                         (35 + 26 * math.cos(a / 10 + .3), 35 + 26 * math.sin(a / 10 + .3))], c)
                   for a in range(0, 63, 5))
    return mane + circle(35, 35, 26, c) + g(cat_head(face, "#ffffff", dark), 12, 12, .66)


def owl_face(c, eye="#f2d23a", beak="#f2d23a"):
    """An owl's face: two big eyes under swept brows, 110x60."""
    return (path("M4 14 C30 2 46 10 55 24 C64 10 80 2 106 14 C96 22 90 40 76 50 C66 56 60 58 55 60 "
                 "C50 58 44 56 34 50 C20 40 14 22 4 14 Z", c) +
            circle(36, 32, 12, eye) + circle(74, 32, 12, eye) + circle(37, 33, 6, INK) + circle(73, 33, 6, INK) +
            poly([(50, 40), (60, 40), (55, 54)], beak))


def fish_leaping(c, fin=None):
    """A billfish leaping up and left, 90x90 (sailfish or marlin)."""
    fin = fin or c
    return (path("M80 86 C70 70 60 56 46 42 L4 6 L50 36 C60 30 72 32 80 40 C86 50 88 62 84 72 L90 84 Z", c) +
            path("M48 40 C46 24 54 12 66 6 C66 18 66 28 70 34 Z", fin) + circle(52, 40, 2, "#ffffff"))


# ------------------------------------------------------------------ plates

@fl("Advent Health University")
def advent_health(k):
    base(k)
    k.add(path("M44 46 C34 56 36 68 46 74 C42 64 46 58 54 52 Z", "#2a8ab8"),
          path("M48 40 C42 50 46 60 54 64 C52 56 56 50 62 46 Z", "#5ab84a"),
          path("M40 56 C34 64 38 74 46 78 C40 70 42 64 48 60 Z", "#1f5f9a"),
          text(48, 100, "AHU", 22, "#1f3f8a", "700", SANS, ls=.5))
    name(k, "ADVENTHEALTH UNIVERSITY", size=9.5)


@fl("Auburn University")
def auburn(k):
    base(k, head="#ffffff")
    k.add(rect(0, 0, 300, 44, "#e36a1e"), rect(0, 120, 300, 30, "#0c2557"))
    holes(k, "#ffffff", 1)
    decal(k)
    k.add(text(52, 80, "AU", 24, "#0c2557", "700", SERIF, ls=-3),
          text(48, 100, "AUBURN", 15, "#0c2557", "600", SANS, ls=1))
    k.head("FLORIDA", 33, 26, "#ffffff", SANS, "500", 1.2)
    name(k, "WAR EAGLE", "#ffffff", 16, 142, ls=1)


@fl("Ave Maria University")
def ave_maria(k):
    base(k)
    k.add(text(46, 106, "G", 72, "#0c2b4a", "900", SANS, stroke="#2a9a5a", sw=4),
          path("M40 54 C52 40 76 40 86 52 C80 58 70 60 62 56 C56 64 46 64 40 54 Z", "#8a96a0", stroke="#0c2b4a",
               sw=2))
    name(k, "AVE MARIA UNIVERSITY", size=10.5, y=130)


@fl("Barry University")
def barry(k):
    base(k)
    k.add(text(40, 56, "Barry", 18, "#b0172a", "700", SERIF, stroke="#ffffff", sw=.5),
          path("M14 60 L66 60 L66 70 L58 70 L58 96 C58 112 50 120 40 120 C30 120 22 112 22 96 L22 70 L14 70 Z",
               "#ffffff", stroke="#b0172a", sw=4),
          path("M30 76 C34 70 46 70 50 78 C52 90 46 102 40 104 C34 100 28 90 30 76 Z", "#b0172a"),
          circle(36, 82, 2, "#f2d23a"), poly([(48, 84), (58, 86), (48, 90)], "#f2b62a"))
    name(k, "Barry University", size=16, y=137, family=SERIF, weight="700", ls=0)


@fl("Beacon College")
def beacon(k):
    base(k)
    k.add(g(seal("#1f3f8a", "#f6f6f2", "#1f3f8a", 2), 12, 42, 1.0),
          rect(36, 66, 22, 16, "#ffffff", stroke="#1f3f8a", sw=1.6), line(47, 66, 47, 82, "#1f3f8a", 1.4))
    name(k, "BEACON COLLEGE", size=13, ls=.6)


@fl("Bethune-Cookman University")
def bethune_cookman(k):
    red = "#cf3a3a"
    base(k, face="#e9cfa8", head=red, serial=red, hole="#d9b88a")
    k.add(circle(52, 82, 38, "none", stroke=red, sw=2.4), circle(52, 82, 30, "none", stroke=red, sw=1),
          poly([(52, 58), (74, 98), (30, 98)], "none", stroke=red, sw=2),
          circle(52, 82, 9, "none", stroke=red, sw=1.4),
          text(52, 70, "1904", 6, red, "700", SANS), text(52, 114, "2007", 6, red, "700", SANS))
    name(k, "BETHUNE-COOKMAN UNIVERSITY", red, 10, 138)


@fl("Eckerd College")
def eckerd(k):
    base(k)
    k.add(path("M30 62 L30 80 L44 80 Z", "#2a9ab0"), path("M32 60 L46 76 L46 60 Z", "#1f5f6a"),
          text(48, 92, "ECKERD COLLEGE", 9, "#1f2f3a", "400", SERIF, ls=.4))
    name(k, "ECKERD COLLEGE", size=12.5, ls=.6)


@fl("Edward Waters University")
def edward_waters(k):
    base(k)
    purple, gold = "#4a1f7a", "#e2a82a"
    k.add(path("M12 54 L84 54 L80 104 L16 104 Z", gold),
          path("M16 58 L80 58 L77 100 L19 100 Z", purple),
          path("M22 52 C30 40 40 44 46 50 C52 44 64 40 72 52", "none", stroke=gold, sw=4),
          text(48, 74, "EDWARD", 13, "#ffffff", "800", SANS, ls=.2, fit=56),
          text(48, 94, "WATERS", 15, gold, "900", SANS, ls=0, fit=56))
    name(k, "EDWARD WATERS UNIVERSITY", size=9.5)


@fl("Embry-Riddle Aeronautical University")
def embry_riddle(k):
    base(k)
    k.add(circle(52, 80, 36, "#1f3f8a"), circle(52, 80, 25, "#f6f4ea"),
          path("M28 74 C38 70 46 74 52 84 C58 74 66 70 76 74 C68 80 60 86 56 96 L48 96 C44 86 36 80 28 74 Z",
               "#d9a52a"), circle(52, 78, 4, "#d9a52a"),
          text(52, 53, "EMBRY-RIDDLE", 5, "#ffffff", "700", SANS, ls=.4))
    name(k, "EMBRY-RIDDLE", size=9, y=128)
    name(k, "AERONAUTICAL UNIVERSITY", size=8.5, y=139)


@fl("Everglades University")
def everglades(k):
    base(k)
    green = "#1f6b3a"
    k.add(text(48, 82, "EU", 40, green, "400", SERIF, ls=-2),
          path("M24 52 C20 44 22 40 28 42 C30 46 30 54 34 62", "none", stroke=green, sw=2.4),
          text(50, 98, "Everglades", 12, green, "400", SERIF),
          text(50, 110, "University", 12, green, "400", SERIF))
    name(k, "EVERGLADES UNIVERSITY", size=11)


@fl("Flagler College")
def flagler(k):
    base(k)
    k.add(g(shield("#b51f2a", "#d9a52a", 3), 18, 46, 1.0),
          path("M36 64 C44 60 52 64 54 72 L60 70 L56 80 C58 88 54 96 48 100 L44 92 L36 98 L38 86 C30 82 30 70 36 64 Z",
               "#e8b83a"))
    name(k, "FLAGLER COLLEGE", size=13, ls=.6)


@fl("Florida A&M University")
def famu(k):
    k.face = "#1f6a3e"
    k.add(rect(0, 120, 300, 30, "#174f2e"),
          "".join(poly([(i * 12, 0), (i * 12 + 6, 4), (i * 12 + 12, 0)], "#2a7a4a") for i in range(26)),
          g(sh.snake("#e8701e", "#2a5a1a"), 10, 46, 1.25),
          path("M86 54 L94 60 M90 52 L96 58", "none", stroke="#ffffff", sw=2))
    holes(k, "#ffffff", .8)
    decal(k)
    k.head("FLORIDA", 33, 26, "#ffffff", SANS, "500", 1.2)
    k.serial(196, 108, 66, "#ffffff", chars=k.number(2, 3), sx=.66, stroke=INK, sw=1)
    name(k, "A&M UNIVERSITY", "#ffffff", 13, 141, ls=1.2)


@fl("Florida Atlantic University")
def fau(k):
    k.face = k.lin([(0, "#c8102e"), (.5, "#b0132e"), (.62, "#1a2a5a"), (1, "#0c1c44")])
    k.add(g(owl_face("#b0132e", "#f2f2f2", "#d9b84a"), 0, 56, .9),
          circle(32, 85, 5, INK), circle(68, 85, 5, INK))
    holes(k, "#ffffff", .8)
    decal(k)
    k.head("FLORIDA", 33, 26, "#ffffff", SANS, "700", 1.2)
    k.serial(196, 108, 66, "#ffffff", chars=k.number(2, 3), sx=.66)
    name(k, "FLORIDA ATLANTIC UNIVERSITY", "#ffffff", 9, 137)


@fl("Florida College")
def florida_college(k):
    base(k)
    k.add(path("M14 66 C30 50 58 44 86 56 C74 58 66 62 62 70 C50 66 40 68 30 76 L20 84 C24 76 26 72 30 68 Z",
               "#ffffff", stroke=INK, sw=3),
          path("M20 70 L10 80 L22 76 Z", INK), circle(70, 58, 2, INK))
    name(k, "FLORIDA COLLEGE", size=13, ls=.6)


@fl("Florida Gulf Coast University")
def fgcu(k):
    k.face = WHITE
    k.add(rect(0, 122, 300, 28, "#0b2a6a"))
    holes(k, "#c4c8cc", 1)
    decal(k)
    k.head("FLORIDA", 33, 26, "#1f4fa8", SANS, "700", 1.2)
    k.serial(196, 108, 66, "#0f7a4a", chars=k.number(2, 3), sx=.66)
    k.add(path("M8 104 C30 98 70 98 96 88", "none", stroke="#0f7a4a", sw=4),
          text(50, 92, "FGCU", 26, "#1f4fa8", "900", SANS, style="italic", stroke="#ffffff", sw=1.4),
          path("M22 70 C30 60 40 58 46 62 C40 64 36 68 34 74 Z", "#0f7a4a"))
    name(k, "FLORIDA GULF COAST UNIVERSITY", "#ffffff", 9, 140)


@fl("Florida Institute of Technology")
def florida_tech(k):
    base(k)
    crim = "#8a1428"
    k.add(text(48, 82, "FLORIDA", 18, crim, "900", CONDENSED, ls=.2, fit=74),
          text(48, 104, "TECH", 24, crim, "900", CONDENSED, ls=1, fit=74),
          star(18, 56, 4, "#d9a52a"), line(18, 60, 26, 70, "#d9a52a", 1),
          text(48, 116, "FLORIDA'S STEM UNIVERSITY", 4.5, INK, "700", SANS))
    name(k, "FLORIDA INSTITUTE OF TECHNOLOGY", size=8.5)


@fl("Florida International University")
def fiu(k):
    k.face = "#0b1c3c"
    k.add(g(cat_head("#c9a24a", "#f2f2e8", "#0b1c3c"), 14, 48, 1.1),
          text(28, 140, "FIU", 11, "#ffffff", "900", SANS),
          circle(278, 136, 3, "#ffffff"), circle(272, 131, 1.6, "#ffffff"), circle(278, 129, 1.6, "#ffffff"),
          circle(284, 131, 1.6, "#ffffff"))
    holes(k, "#ffffff", .8)
    decal(k)
    k.head("FLORIDA", 33, 26, "#c9a24a", SANS, "700", 1.2)
    k.serial(196, 108, 66, "#ffffff", chars=k.number(2, 3), sx=.66)
    name(k, "FLORIDA INTERNATIONAL UNIVERSITY", "#c9a24a", 8, 139, fit=170)


@fl("Florida Memorial University")
def florida_memorial(k):
    base(k)
    k.add(g(lion_mane("#1f4fb0", "#f2b62a", "#1f4fb0"), 14, 42, .9),
          text(46, 112, "BIRTHPLACE OF", 4.5, "#1f4fb0", "800", SANS),
          text(46, 118, "LIFT EV'RY VOICE AND SING", 4.5, "#1f4fb0", "800", SANS))
    name(k, "FLORIDA MEMORIAL UNIVERSITY", size=9.5)


@fl("Florida Southern College")
def florida_southern(k):
    base(k)
    k.add(circle(48, 80, 34, "#ffffff", stroke="#1f2f6a", sw=5), circle(48, 80, 27, "none", stroke="#c8102e", sw=1.6),
          text(48, 88, "Mocs", 24, "#c8102e", "900", SANS, style="italic", stroke="#1f2f6a", sw=1.2))
    name(k, "FLORIDA SOUTHERN COLLEGE", size=10)


@fl("Jacksonville University")
def jacksonville_u(k):
    base(k)
    green = "#0f6a3a"
    k.add(text(48, 86, "JU", 32, green, "900", SERIF, ls=-1),
          text(48, 104, "JACKSONVILLE", 11, green, "900", CONDENSED, ls=.2, fit=80))
    name(k, "JACKSONVILLE UNIVERSITY", size=10.5)


@fl("Keiser University")
def keiser(k):
    base(k)
    navy = "#1f2a6a"
    k.add(text(40, 106, "KU", 58, navy, "900", SERIF, ls=-6),
          path("M54 56 C66 48 82 50 86 60 C78 62 72 70 70 80 C66 74 60 70 54 72 Z", "#5a8ad0"))
    name(k, "KEISER UNIVERSITY", size=12, y=133)


@fl("Lynn University")
def lynn(k):
    base(k)
    k.add(path("M50 40 L80 54 L80 84 C80 102 66 114 50 122 C34 114 20 102 20 84 L20 54 Z", "#1f4fb0",
               stroke="#9aa6b2", sw=3),
          path("M50 52 C62 56 66 68 64 84 L50 104 L36 84 C34 68 38 56 50 52 Z", "#ffffff"),
          path("M40 78 L60 78 L56 86 L44 86 Z", "#1f4fb0"))
    name(k, "LYNN UNIVERSITY", size=12, y=131)


@fl("New College of Florida")
def new_college(k):
    k.face = "#0e2a6a"
    gold = "#d9b04a"
    k.add(rect(0, 118, 300, 32, gold),
          path("M26 104 C28 88 26 76 20 64 C30 70 38 70 44 60 C50 70 58 70 68 64 C62 76 60 88 62 104 Z", gold),
          circle(44, 54, 18, gold), circle(28, 62, 12, gold), circle(60, 62, 12, gold),
          rect(34, 76, 4, 28, "#0e2a6a"), rect(50, 76, 4, 28, "#0e2a6a"),
          text(44, 114, "THE MIGHTY BANYANS", 6, "#ffffff", "800", SANS))
    holes(k, "#ffffff", .8)
    decal(k)
    k.head("FLORIDA", 33, 26, "#ffffff", SANS, "700", 1.2)
    k.serial(196, 106, 64, "#ffffff", chars=k.number(2, 3), sx=.66)
    name(k, "NEW COLLEGE OF FLORIDA", "#0e2a6a", 15, 143, family=BLOCK, weight="900", ls=.4, fit=230)


@fl("Nova Southeastern University")
def nova(k):
    base(k)
    k.add(path("M14 70 C30 52 60 44 90 50 L78 58 C64 56 50 60 40 66 Z", "#8aa0b8"),
          path("M64 52 L70 36 L78 52 Z", "#8aa0b8"),
          text(46, 92, "NSU", 28, "#0b3a8a", "900", SANS, style="italic", stroke="#ffffff", sw=1))
    name(k, "NOVA SOUTHEASTERN UNIVERSITY", size=9.5, y=130)


@fl("Palm Beach Atlantic University")
def pba(k):
    base(k)
    k.add(g(fish_leaping("#1f2f5a"), 2, 92, 1.0, .8, rotate=-60))
    name(k, "PALM BEACH ATLANTIC UNIVERSITY", size=9, y=131)


@fl("Ringling College of Art and Design")
def ringling(k):
    base(k)
    colors = ("#5a3a8a", "#e8452a", "#2ab0c8", "#f2c230", "#3a9a4a", "#e2457a", "#1f3f8a", "#8a8a8a")
    k.add("".join(poly([(18 + (i % 4) * 16, 52 + (i // 4) * 26), (34 + (i % 4) * 16, 46 + (i // 4) * 26 + (i % 3) * 4),
                        (30 + (i % 4) * 16, 76 + (i // 4) * 26), (14 + (i % 4) * 16, 72 + (i // 4) * 26)],
                       colors[i], .85) for i in range(8)),
          poly([(56, 36), (80, 36), (80, 62), (64, 62)], "#d0d0d0", .8))
    name(k, "RINGLING COLLEGE OF ART + DESIGN", size=8.5, y=134)


@fl("Rollins College")
def rollins(k):
    base(k)
    k.add(text(48, 82, "Rollins", 20, "#1f3f8a", "700", SERIF, ls=0),
          text(48, 92, "EST. 1885", 5.5, "#1f3f8a", "700", SANS, ls=.6))
    name(k, "ROLLINS COLLEGE", size=12, y=132)


@fl("Saint Leo University")
def saint_leo(k):
    base(k)
    green, gold = "#0f5a3a", "#d9a52a"
    k.add(path("M28 64 C36 46 62 46 70 64 Z", gold), path("M32 64 C40 52 58 52 66 64 Z", green),
          text(48, 82, "SAINT LEO", 18, green, "400", SERIF, ls=0, fit=88),
          text(48, 94, "UNIVERSITY", 10, green, "400", SERIF, ls=2))
    name(k, "SAINT LEO UNIVERSITY", size=11, y=133)


@fl("St. Thomas University")
def st_thomas(k):
    base(k)
    k.add(text(48, 84, "STU", 34, "#c8102e", "900", SERIF, ls=-1, stroke="#1f2a6a", sw=1.6),
          text(48, 100, "ST.THOMAS", 13, "#1f2a6a", "800", SERIF, ls=0),
          text(48, 110, "UNIVERSITY", 7, "#1f2a6a", "700", SERIF, ls=1.5))
    name(k, "ST. THOMAS UNIVERSITY", size=11, y=132)


@fl("Southeastern University")
def southeastern(k):
    base(k)
    k.add(text(50, 62, "SOUTHEASTERN", 6, "#1f2a6a", "800", SANS),
          text(50, 69, "UNIVERSITY", 5, "#1f2a6a", "800", SANS),
          path("M10 82 C30 78 60 76 90 72 C70 80 40 84 10 86 Z", "#c8102e"),
          text(54, 92, "Fire", 22, "#c8102e", "900", SANS, style="italic", stroke="#1f2a6a", sw=.8))
    name(k, "SOUTHEASTERN UNIVERSITY", size=10.5, y=137)


@fl("Stetson University")
def stetson(k):
    base(k)
    green = "#0f5a3a"
    k.add(circle(48, 80, 36, "#ffffff", stroke=green, sw=4), circle(48, 80, 25, "none", stroke=green, sw=1.4),
          path("M36 88 L48 70 L60 88 Z M44 92 L52 92", "none", stroke=green, sw=2),
          text(48, 108, "1883", 6, green, "700", SERIF))
    name(k, "STETSON UNIVERSITY", size=13, y=134, ls=.4)


@fl("University of Alabama")
def alabama(k):
    crim = "#a8122e"
    k.face = WHITE
    k.add(rect(0, 0, 300, 44, crim), rect(0, 120, 300, 30, crim),
          circle(50, 82, 34, crim), circle(50, 82, 25, "#ffffff"), circle(50, 82, 22, crim),
          text(50, 96, "A", 38, "#ffffff", "700", SERIF),
          text(50, 56, "ALABAMA", 6.5, "#ffffff", "800", SANS, ls=.8),
          text(50, 114, "CRIMSON TIDE", 6, "#ffffff", "800", SANS, ls=.6))
    holes(k, "#ffffff", 1)
    decal(k)
    k.head("FLORIDA", 33, 26, "#ffffff", SANS, "500", 1.2)
    k.serial(196, 108, 66, INK, chars=k.number(2, 3), sx=.66)
    name(k, "ROLL TIDE", "#ffffff", 17, 143, ls=3)


@fl("University of Central Florida")
def ucf(k):
    gold = "#c8a04a"
    k.face = "#101010"
    k.add(text(50, 96, "UCF", 40, gold, "900", SERIF, style="italic", ls=-2, stroke="#f2e2a0", sw=1))
    holes(k, "#ffffff", .7)
    decal(k)
    k.head("FLORIDA", 33, 26, gold, SANS, "700", 1.2)
    k.serial(196, 108, 66, "#ffffff", chars=k.number(2, 3), sx=.66)
    name(k, "UNIVERSITY OF CENTRAL FLORIDA", gold, 10.5, 138, ls=1.2, fit=220)


@fl("University of Georgia")
def georgia(k):
    red = "#ba0c2f"
    k.face = WHITE
    k.add(path("M0 0 L300 0 L300 60 C200 46 110 52 0 74 Z", "#111111"),
          path("M0 124 C100 110 200 114 300 120 L300 150 L0 150 Z", red),
          ellipse(46, 86, 34, 26, red), ellipse(46, 86, 30, 22, "#ffffff"),
          text(46, 102, "G", 44, INK, "900", SANS))
    holes(k, "#ffffff", 1)
    decal(k)
    k.head("FLORIDA", 33, 26, "#ffffff", SANS, "700", 1.2)
    k.serial(196, 108, 66, INK, chars=k.number(2, 3), sx=.66)
    name(k, "THE UNIVERSITY OF GEORGIA", "#ffffff", 10.5, 142)


@fl("University of Miami")
def miami_u(k):
    k.face = "#101010"
    k.add(path("M14 54 L38 54 L38 86 C38 96 58 96 58 86 L58 54 L82 54 L82 64 L74 64 L74 88 C74 112 22 112 22 88 "
               "L22 64 L14 64 Z", "#f47321"),
          path("M14 54 L38 54 L38 86 C38 96 48 98 48 98 L48 110 C34 110 22 102 22 88 L22 64 L14 64 Z", "#005030"))
    holes(k, "#ffffff", .7)
    decal(k)
    k.head("FLORIDA", 33, 26, "#ffffff", SANS, "700", 1.2)
    k.serial(196, 108, 66, "#ffffff", chars=k.number(2, 3), sx=.66)
    name(k, "UNIVERSITY OF MIAMI", "#ffffff", 11, 139, ls=1)


@fl("University of North Florida")
def unf(k):
    k.face = "#0b1e44"
    k.add(rect(0, 118, 300, 32, "#3aa8e0"),
          text(46, 98, "UNF", 34, "#ffffff", "900", SERIF, ls=-2, stroke="#8aa0c8", sw=1.2))
    holes(k, "#ffffff", .8)
    decal(k)
    k.head("FLORIDA", 33, 26, "#3aa8e0", SANS, "700", 1.2)
    k.serial(196, 106, 64, "#ffffff", chars=k.number(2, 3), sx=.66)
    name(k, "UNIVERSITY OF NORTH FLORIDA", "#0b1e44", 14, 142, family=BLOCK, weight="900", fit=270)


@fl("University of South Florida")
def usf(k):
    green, gold = "#0f5a3a", "#cfc493"
    k.face = green
    k.add(rect(0, 120, 300, 30, "#0a4a2e"),
          path("M10 58 C26 52 38 60 42 72 C46 60 58 52 74 56 C62 62 54 70 50 84 L50 112 C46 106 42 100 40 90 "
               "C36 76 26 64 10 58 Z", "#ffffff"))
    holes(k, "#ffffff", .8)
    decal(k)
    k.head("FLORIDA", 33, 26, gold, SANS, "700", 1.2)
    k.serial(196, 106, 66, "#ffffff", chars=k.number(2, 3), sx=.66)
    name(k, "UNIVERSITY OF SOUTH FLORIDA", gold, 13, 142, family=BLOCK, weight="900", fit=260)


@fl("University of Tampa")
def tampa_u(k):
    base(k)
    red = "#c8102e"
    k.add(path("M14 50 L86 50 L86 60 L78 60 L78 74 C78 92 66 100 56 100 L56 118 L44 118 L44 100 C34 100 22 92 22 74 "
               "L22 60 L14 60 Z", red),
          rect(34, 60, 10, 30, WHITE), rect(56, 60, 10, 30, WHITE))
    name(k, "THE UNIVERSITY OF TAMPA", size=10.5, y=131)


@fl("University of West Florida")
def uwf(k):
    k.face = k.lin([(0, "#1f5fb8"), (.3, "#6a9ad2"), (.52, "#e8eef4"), (.7, "#d8e2ee"), (.78, "#2a6cc0"),
                    (1, "#2a6cc0")])
    navy, mid = "#1c3a86", "#3a7ac8"
    k.add(rect(0, 118, 300, 32, "#2a6cc0"),
          # helmet: grey rim, navy shell, lighter face plate, T-shaped visor
          path("M0 2 C34 -2 74 12 94 46 C106 68 102 112 94 150 L0 150 Z", "#a8b2bc"),
          path("M0 8 C30 4 68 16 87 48 C98 68 95 110 87 150 L0 150 Z", navy),
          path("M0 48 C30 42 64 48 82 60 L82 136 C66 144 36 150 0 150 Z", mid),
          path("M0 62 C30 58 62 58 84 64 L82 98 L62 98 L58 146 L42 146 L40 100 L0 102 Z", navy),
          path("M18 85 C24 82 32 83 38 87 C31 86.5 24 86.5 18 85 Z", "#f4f6f8"),
          path("M62 87 C68 83 76 82 82 84 C76 86 69 86.5 62 87 Z", "#f4f6f8"),
          path("M0 20 C20 18 40 22 56 30", "none", stroke="#2a5ab0", sw=3),
          path("M44 100 L44 144 M56 100 L56 144", "none", stroke="#5a9ae0", sw=1.4),
          # green plume
          poly([(0, 0), (8, 0), (4, 18)], "#2a9a5a"), poly([(10, 0), (20, 0), (14, 16)], "#3ab06a"),
          poly([(22, 0), (32, 0), (26, 14)], "#2a9a5a"), poly([(34, 0), (42, 0), (38, 10)], "#3ab06a"))
    holes(k, "#c8d0d8", .9)
    decal(k, "#f4f6f8", "#2a3a5a")
    k.head("FLORIDA", 30, 22, "#e8eef4", SANS, "700", 5, x=156, fit=150)
    k.serial(198, 110, 66, INK, chars=k.number(2, 3), sx=.66)
    k.tag("UNIVERSITY OF WEST FLORIDA", 141, 9.5, "#dfe6ee", SANS, "800", 2.4, x=197, fit=186)


@fl("Warner University")
def warner(k):
    base(k)
    k.add(g(shield("#1f2a6a", "#d9a52a", 3), 18, 48, 1.0),
          circle(48, 78, 12, "#d9a52a"), poly([(38, 66), (42, 58), (48, 64), (54, 58), (58, 66)], "#d9a52a"))
    name(k, "WARNER UNIVERSITY", size=12, y=134)


@fl("Webber International University")
def webber(k):
    base(k)
    k.add(text(48, 86, "WEBBER", 18, "#0f5a3a", "700", SERIF, ls=0, fit=80),
          text(48, 96, "International University", 6, "#0f5a3a", "400", SERIF),
          path("M72 66 L82 62 L80 74 Z", "#d9a52a"))
    name(k, "WEBBER INTERNATIONAL UNIVERSITY", size=8.5, y=133)
