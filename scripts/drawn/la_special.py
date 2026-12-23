"""Louisiana's special interest plates, A to L (300th Anniversary New Orleans to
Louisiana Agriculture), drawn against the OMV Special Plates Viewer. Same
frame as the organisation plates: emblem or picture at the left, letter code,
serial, words along the bottom. Pictures are redrawn from the plate art in
simple shapes; sponsor marks are generic."""

import math

from kit import BLOCK, BRUSH, CONDENSED, OLDSERIF, SANS, SERIF, circle, ellipse, g, line, path, poly, rect, star, text, W
from la import (BLUE, FACE, NAVY, RED, caps, code, la, la_outline, pelican, plain, rim, script, serial, sticker, us_flag,
                wave_flag, words)
from la_college import band, fleur, round_seal, wreath
from la_orgs import org, police_star, badge, ribbon
import shapes as sh


def grass_strip(x0, x1, base, h, c, n=30, seed=1):
    d = ""
    for i in range(n):
        x = x0 + (x1 - x0) * i / n
        hh = h * (.5 + .5 * abs(math.sin(i * 1.7 + seed)))
        d += f"M{x:.1f} {base} Q{x + 1:.1f} {base - hh * .6:.1f} {x + 2.5:.1f} {base - hh:.1f} Q{x + 2:.1f} {base - hh * .5:.1f} {x + 2.2:.1f} {base} Z "
    return path(d, c)


def crane(c="#ffffff", ink="#3a3a3a"):
    """A whooping crane standing, facing right, 34 wide and 80 tall from its feet at (0, 0)."""
    return (path("M-10 -30 C-14 -40 -6 -48 4 -46 C10 -45 12 -40 10 -34 C8 -28 0 -26 -6 -28 Z", c, stroke=ink, sw=1) +
            path("M6 -44 C6 -56 8 -66 12 -72 L14 -72 C12 -64 10 -54 10 -44 Z", c, stroke=ink, sw=.8) +
            path("M12 -74 C14 -78 18 -78 20 -76 L30 -74 L20 -72 Z", c, stroke=ink, sw=.8) + circle(15, -76, 1.6, "#c8202a") +
            path("M-14 -32 C-20 -30 -22 -24 -18 -22 C-14 -26 -10 -28 -6 -28", "#2a2a2a") +
            line(-2, -28, -4, 0, ink, 1.2) + line(2, -28, 4, 0, ink, 1.2))


def pump_jack(x, y, s=1, c="#1d2a5a"):
    return g(path("M-20 0 L-12 -24 L-4 0 Z", "none", stroke=c, sw=2) + line(-28, -26, 10, -22, c, 4) +
             path("M10 -28 C16 -28 18 -20 14 -16 L10 -16 Z", c) + line(12, -16, 12, 0, c, 1.4) + rect(-24, -2, 40, 3, c),
             x, y, s)


def tractor(c="#c8202a", ink="#1a1a1a"):
    return (rect(-14, -14, 16, 12, c) + rect(-4, -22, 10, 10, "none", stroke=ink, sw=1.4) + rect(2, -10, 14, 8, c) +
            circle(-8, 0, 9, ink) + circle(-8, 0, 3.4, "#8a8a8a") + circle(12, 2, 6, ink) + circle(12, 2, 2.4, "#8a8a8a"))


def golfer(c="#1a3a2a"):
    """A golfer at the top of the swing, 40 wide and 74 tall from the feet at (0, 0)."""
    return (circle(2, -62, 5.4, c) +
            path("M-2 -56 C-10 -54 -12 -46 -10 -38 L-8 -22 L-14 0 L-8 0 L-2 -18 L4 0 L10 0 L6 -24 L8 -40 "
                 "C10 -48 8 -54 4 -56 Z", c) +
            path("M-6 -52 C-10 -60 -12 -66 -8 -72 L-4 -70 C-6 -64 -4 -58 0 -54 Z", c) +
            line(-8, -72, 18, -82, c, 1.6))


def trefoil(c="#2a8a3a"):
    """A three-lobed leaf, 44 wide, centred on (0, 0)."""
    leaf = "M0 0 C-8 -6 -10 -18 0 -22 C10 -18 8 -6 0 0 Z"
    return (g(path(leaf, c), 0, 0, 1.2) + g(path(leaf, c), 0, 0, 1.2, rotate=-110) + g(path(leaf, c), 0, 0, 1.2, rotate=110) +
            path("M0 0 C2 8 2 14 -2 20", "none", stroke=c, sw=3))


def star_of_life(c="#1d2a6e"):
    out = "".join(g(rect(-5, -24, 10, 48, c, 1), 0, 0, rotate=a) for a in (0, 60, 120))
    return out + line(0, -16, 0, 16, "#ffffff", 1.6) + path("M-3 -10 C3 -6 -3 -2 3 2 C-3 6 3 10 -2 14", "none",
                                                            stroke="#ffffff", sw=1.2)


def books(x, y, s=1):
    cols = ("#c8202a", "#2a6ac8", "#2a8a3a", "#e8a030", "#6a3a8a")
    out = "".join(rect(x + (i % 2) * 3, y - (i + 1) * 7, 40 - (i % 3) * 3, 6, c, 1, stroke="#3a3a3a", sw=.5)
                  for i, c in enumerate(cols))
    return g(out, 0, 0, s) if s == 1 else g(out, x * (1 - s), y * (1 - s), s)


def apple(x, y, r=7, c="#c8202a"):
    return (path(f"M{x} {y - r * .6} C{x - r * 1.4} {y - r * 1.6} {x - r * 1.6} {y + r * .8} {x} {y + r} "
                 f"C{x + r * 1.6} {y + r * .8} {x + r * 1.4} {y - r * 1.6} {x} {y - r * .6} Z", c) +
            path(f"M{x} {y - r * .6} L{x + 1} {y - r * 1.3}", "none", stroke="#5a3a1a", sw=1.2) +
            path(f"M{x + 1} {y - r * 1.1} C{x + 4} {y - r * 1.6} {x + 7} {y - r * 1.2} {x + 6} {y - r * .9} Z", "#3a8a3a"))


def dreamcatcher(ink="#6a4a2a"):
    out = circle(0, 0, 20, "none", stroke=ink, sw=2.4)
    for i in range(8):
        a = 2 * math.pi * i / 8
        out += line(0, 0, round(19 * math.cos(a), 1), round(19 * math.sin(a), 1), ink, .6)
    out += circle(0, 0, 10, "none", stroke=ink, sw=.6)
    for x in (-12, 0, 12):
        out += line(x, 18, x, 30, ink, .8) + path(f"M{x} 30 C{x - 3} 36 {x - 2} 42 {x} 44 C{x + 2} 42 {x + 3} 36 {x} 30 Z",
                                                  "#c8a060", stroke=ink, sw=.5)
    return out


def child_icon(c="#d8601a"):
    return (rect(-24, -18, 22, 30, "none", 3, stroke=c, sw=2) + circle(-13, -9, 4, c) + path("M-20 10 L-13 -4 L-6 10 Z", c) +
            rect(2, -24, 22, 36, "none", 3, stroke=c, sw=2) + circle(13, -14, 4.6, c) + path("M5 10 L13 -8 L21 10 Z", c))


def honeycomb(x, y, cols, rows, r=4.2, c="#e8b830", ink="#8a6a10"):
    out = ""
    for j in range(rows):
        for i in range(cols):
            cx, cy = x + i * r * 1.75 + (j % 2) * r * .87, y + j * r * 1.5
            pts = [(round(cx + r * math.cos(math.radians(60 * t + 30)), 1), round(cy + r * math.sin(math.radians(60 * t + 30)), 1))
                   for t in range(6)]
            out += poly(pts, c, stroke=ink, sw=.6)
    return out


def jukebox(c="#1d3a8a", gold="#e8b030"):
    return (path("M-26 14 L-26 -6 C-26 -24 26 -24 26 -6 L26 14 Z", gold, stroke=c, sw=2) +
            path("M-18 12 L-18 -4 C-18 -16 18 -16 18 -4 L18 12 Z", c) +
            text(0, 0, "HUMAN", 7, "#ffffff", "900", SANS) + rect(-22, 2, 44, 10, "#ffffff", 2, stroke=c, sw=1) +
            text(0, 10, "JUKEBOX", 7, c, "900", SANS) +
            path("M-14 -24 L-8 -14 L-2 -24 M2 -24 L8 -14 L14 -24", "none", stroke=gold, sw=2.4))


def juneteenth_flag(x, y, w=40, h=26):
    return (rect(x, y, w, h / 2, "#1d3a8a") + rect(x, y + h / 2, w, h / 2, "#c8202a") +
            path(f"M{x} {y + h / 2} C{x + w * .3} {y + h * .3} {x + w * .7} {y + h * .7} {x + w} {y + h * .5}", "none",
                 stroke="#ffffff", sw=1) +
            star(x + w * .38, y + h * .5, h * .3, "#ffffff", .5, points=12) + star(x + w * .38, y + h * .5, h * .14, "#1d3a8a"))


def lion_seal(c="#e8b830", ink="#1d2a6e"):
    out = circle(0, 0, 24, c, stroke=ink, sw=1.4) + circle(0, 0, 15, ink)
    out += text(0, 6, "L", 18, c, "900", SERIF)
    for side in (-1, 1):
        out += g(path("M0 -8 C6 -8 10 -4 10 2 C10 8 6 10 2 10 L0 6 Z", c, stroke=ink, sw=.6), side * 20, 0, side, sy=1)
    return out + text(0, -16, "LIONS", 6, ink, "900", SANS)


# ------------------------------------------------------------------ plates

@org("300th Anniversary New Orleans", "OP", head=None, x0=124)
def nola_300(k):
    caps(k, "#2a2a2a", 160, 28, 22, OLDSERIF, "700", 1.6)
    k.add(g(fleur("#3a3a3a"), 44, 70, 1.3), wave_flag(14, 44, 18, 12, "#c8202a", "#1d3a8a"),
          g(wave_flag(0, 0, 18, 12, "#c8202a", "#1d3a8a"), 92, 44, -1, sy=1))
    k.over(text(44, 38, "300 Years", 6, "#3a3a3a", "600", SERIF, style="italic"), text(44, 104, "NOLA", 7, "#3a3a3a", "800",
                                                                                         SANS))
    k.add(rect(10, 128, 50, 2, "#c8202a"), rect(10, 132, 50, 2, "#1d3a8a"), rect(240, 128, 50, 2, "#c8202a"),
          rect(240, 132, 50, 2, "#1d3a8a"))
    k.over(text(26, 140, "1718", 10, "#2a2a2a", "700", SERIF), text(274, 140, "2018", 10, "#2a2a2a", "700", SERIF))
    words(k, "NEW ORLEANS", 140, 16, "#2a2a2a", OLDSERIF, "400", 1, x=150, fit=150)


@org("4-H", "YD", x0=124, digits="#1d3aaa")
def four_h(k):
    k.add(g("".join(g(path("M0 0 C-10 -4 -14 -16 -6 -22 C-2 -24 2 -22 0 -16 C-2 -22 2 -24 6 -22 C14 -16 10 -4 0 0 Z",
                             "#2a9a4a"), 0, 0, rotate=a) for a in (45, 135, 225, 315)), 42, 82, 1.5))
    for x, y in ((29, 69), (55, 69), (29, 95), (55, 95)):
        k.over(text(x, y + 3, "H", 8, "#ffffff", "900", SANS))
    k.over(text(26, 44, "LSU", 8, "#2a9a4a", "900", SANS), text(30, 52, "AgCenter", 8, "#2a9a4a", "800", SANS))
    words(k, "Support 4-H Youth Development", 139, 13, "#2a8a3a", OLDSERIF, "400", .2, x=165, fit=200)


@org("America's Wetland", "AW", n=5, x0=96)
def wetland(k):
    for (x, y, c) in ((14, 44, "#e8902a"), (38, 44, "#4a8ad8"), (14, 68, "#4a8ad8"), (38, 68, "#ffffff"), (14, 92, "#e8902a"),
                      (38, 92, "#4a8ad8")):
        k.add(rect(x, y, 22, 22, c, stroke="#4a8ad8", sw=.6))
    k.add(star(25, 55, 9, "#ffffff"), star(49, 79, 9, "#4a8ad8"))
    words(k, "Save America's WETLAND", 139, 16, NAVY, OLDSERIF, "400", .4, x=150, fit=190)


@org("American Indian", "AI")
def american_indian(k):
    k.add(g(dreamcatcher(), 40, 64, 1.05),
          g(path("M-20 0 C-12 -8 -4 -8 0 -4 C4 -8 12 -8 20 0 C12 -2 4 0 0 4 C-4 0 -12 -2 -20 0 Z", "#3a2a1a"), 40, 62, 1.2))
    words(k, "AMERICAN INDIAN", 139, 18, NAVY, OLDSERIF, "400", .8, x=165, fit=170)


@org("Animal Friendly", "FA")
def animal_friendly(k):
    k.add(g(sh.dog_sitting(), 2, 40, 1.25), g(sh.cat_sitting("#e8b060", "#ffffff"), 44, 66, 1.15))
    for i, (x, y) in enumerate(((246, 16), (262, 22), (276, 14), (256, 30), (272, 34))):
        k.add(circle(x, y, 2.2, "#3a3a3a"), circle(x - 2.6, y - 3, .9, "#3a3a3a"), circle(x, y - 4, .9, "#3a3a3a"),
              circle(x + 2.6, y - 3, .9, "#3a3a3a"))
    words(k, "Animal Friendly", 139, 18, "#3a3a3a", OLDSERIF, "400", 1.6, x=160, fit=170)


@org("Bayou State Golfer", "GA", digits="#1a1a1a", cd_fill="#1a3a2a")
def golfer_plate(k):
    k.add(rect(5, 116, 290, 29, k.lin([(0, "#f6f6f6"), (1, "#e8c840")])), circle(126, 80, 22, "#e8c840", stroke="#3a3a1a",
                                                                                 sw=1.2, opacity=.6),
          g(golfer(), 38, 120, 1.25))
    words(k, "Bayou State Golfer", 139, 17, "#1a3a2a", OLDSERIF, "700", .4, x=150, fit=170)


@org("Blue Star Mothers", "PM", head=None, x0=124)
def blue_star(k):
    k.over(text(160, 36, "Louisiana", 26, "#c8202a", "700", OLDSERIF))
    k.add(us_flag(250, 14, 36, 20), rect(22, 50, 38, 52, "#c8202a"), rect(28, 56, 26, 40, "#ffffff"),
          star(41, 76, 10, "#1d3a8a"))
    k.over(text(41, 46, "BLUE", 7, "#1d3a8a", "800", SANS), text(41, 110, "STAR", 7, "#1d3a8a", "800", SANS),
           text(41, 118, "MOTHER", 7, "#1d3a8a", "800", SANS))
    words(k, "I SUPPORT OUR TROOPS", 139, 13, "#c8202a", SANS, "700", .6, x=165, fit=170)


@org("Breast Cancer Awareness", "CB", digits="#1a1a1a", cd_fill="#1a1a1a")
def breast_cancer(k):
    k.add(la_outline(8, 46, 1.9, "#f2b8c8", "#e87aa0", .8), g(ribbon("#e8508a"), 64, 60, .7))
    k.over(text(32, 64, "susan g.", 6.4, "#3a3a3a", "600", SANS), text(34, 74, "komen", 10, "#3a3a3a", "800", SANS),
           text(34, 84, "for the cure", 5.4, "#3a3a3a", "600", SANS))
    words(k, "CURE BREAST CANCER", 139, 15, "#1a1a1a", SANS, "800", .6, x=165, fit=170)


@org("Camp Woodmen", "CW")
def camp_woodmen(k):
    k.over(text(42, 50, "CAMP", 11, "#e8c020", "900", SANS, stroke="#c8202a", sw=1),
           text(42, 62, "WOODMEN", 10, "#e8c020", "900", SANS, stroke="#c8202a", sw=1))
    k.add(g(path("M0 -24 L12 0 L-12 0 Z M0 -16 L14 8 L-14 8 Z", "#2a6a2a"), 30, 90, 1),
          path("M44 102 L58 80 L72 102 Z", "#c8a040", stroke="#6a4a10", sw=.8),
          path("M54 102 C52 96 56 92 58 88 C60 92 64 96 62 102 Z", "#e8602a"))
    k.over(text(150, 128, "Benefiting La Woodmen of the World", 9.6, NAVY, "700", OLDSERIF),
           text(150, 139, "Omaha Woodmen Youth Camps", 9.6, NAVY, "700", OLDSERIF))


@org("Charles Dunbar Award", "CD")
def dunbar(k):
    k.add(la_outline(8, 48, 1.9, "#e8c020", "#1a1a1a", .8))
    k.over(text(30, 66, "Dunbar", 7, "#1a1a1a", "700", SERIF), text(30, 74, "Award", 7, "#1a1a1a", "700", SERIF))
    k.over(text(160, 126, "Sponsored by", 10, "#3a3a3a", "400", OLDSERIF),
           text(160, 139, "Louisiana Civil Service League", 11, "#3a3a3a", "400", OLDSERIF))


@org("Chez Nous Autres", "CZ")
def chez_nous(k):
    k.add(rect(5, 84, 290, 22, "#c8dcea"), rect(5, 98, 290, 20, "#7ab86a", opacity=.8),
          g(sh.iris("#2a2a6a", "#1a1a4a"), 22, 46, 1.3))
    k.over(text(52, 116, "la glaie bleue", 7, "#2a2a6a", "600", SERIF, style="italic"))
    words(k, "Chez nous autres", 139, 17, "#1a2a5a", OLDSERIF, "400", .4, x=165, fit=150)


@org("Child Safety", n=5, digits="#2a2a2a", x0=96)
def child_safety(k):
    k.add(g(child_icon(), 44, 78, 1.1))
    words(k, "Think SAFE KIDS", 139, 17, "#2a2a2a", SANS, "800", .6, x=170, fit=150, style="italic")


@org("Choose Life", "CL")
def choose_life(k):
    k.add(path("M42 112 C20 96 8 82 8 66 C8 52 20 46 30 50 C36 52 40 56 42 60 C44 56 48 52 54 50 C64 46 76 52 76 66 C76 82 "
               "64 96 42 112 Z", "#c8202a"),
          g(pelican("#f6f6f6", "#3a3a3a"), 42, 72, .9), ellipse(46, 86, 9, 6, "#7ab0e0"))
    words(k, "Choose life", 140, 22, "#1d3a8a", "'Comic Sans MS','Chalkboard SE',cursive", "400", .4, x=160, fit=150)


@org("Coastal Conservation", "CC")
def coastal(k):
    k.add(rect(5, 30, 66, 92, "#c8c0a8", opacity=.6),
          g(path("M-30 0 C-20 -14 4 -18 22 -10 L32 -16 L30 0 L32 14 L22 8 C4 16 -20 14 -30 0 Z", "#b86a3a",
                 stroke="#5a2a1a", sw=1) + circle(-20, -2, 2, "#1a1a1a") + circle(12, -4, 3, "#1a1a1a"), 38, 76, 1.3, rotate=-25))
    words(k, "COASTAL CONSERVATION ASSN", 139, 14, NAVY, CONDENSED, "700", .4, x=170, fit=180)


@org("Delta Waterfowl", "WF", head="#1a1a1a", digits="#2a2a2a", cd_fill="#2a2a2a")
def delta_waterfowl(k):
    k.add(path("M12 98 L44 44 L76 98 Z", "none", stroke="#2a6ac8", sw=2),
          path("M14 70 C24 60 34 58 44 62 C52 56 62 52 74 54 C64 60 56 66 50 74 C40 74 26 74 14 70 Z", "#2a2a2a"))
    k.over(text(44, 108, "DELTA", 11, "#2a2a2a", "700", SERIF, ls=1), text(44, 115, "WATERFOWL", 5.4, "#2a2a2a", "700", SANS))
    words(k, "THE DUCK HUNTERS ORGANIZATION", 139, 11, "#2a2a2a", SANS, "700", .2, x=165, fit=180, style="italic")


@la("Down Syndrome Awareness")
def down_syndrome(k):
    k.face = "#2a7ad0"
    k.add(rect(5, 5, 290, 140, k.lin([(0, "#7ac0f0"), (1, "#1a5ab8")]), 9), rect(5, 128, 290, 17, "#1a4aa0"))
    script(k, "#c8202a")
    k.add(g(path("M0 -20 L4 -14 L2 0 L8 18 L4 20 L-2 4 L-6 20 L-10 18 L-6 0 L-8 -12 L-16 -26 L-12 -28 Z", "#1a1a1a") +
            circle(0, -25, 4, "#1a1a1a"), 26, 96, 1.1))
    for x, y, r in ((44, 42, 4), (56, 54, 3), (34, 32, 3.4), (62, 38, 2.6)):
        k.add(star(x, y, r, "#f2e040"))
    code(k, "DO", 92, 44, 104, fill="#ffffff")
    serial(k, 4, 114, 287, fill="#ffffff", inner="#4a9ae0")
    k.over(text(150, 140, "Down Syndrome Awareness", 10, "#ffffff", "700", SANS))


@org("Ducks Unlimited", n=5, digits="#2a2a2a", x0=96)
def ducks_unlimited(k):
    k.add(g(sh.duck_head_outline("#2a6a3a"), 6, 44, 1.35))
    words(k, "DUCKS UNLIMITED", 139, 16, "#2a2a2a", OLDSERIF, "400", 1.4, x=170, fit=170)


@org("Educator", "ED", n=3, x0=124, x1=250)
def educator(k):
    k.add(g(books(0, 0), 10, 118, 1.6),
          apple(42, 54, 13), star(70, 98, 10, "#ffffff", stroke="#3a3a3a", sw=.9))
    words(k, "EDUCATOR", 140, 20, NAVY, OLDSERIF, "700", 2, x=165, fit=140)


@org("Emergency Medical Technician", n=5, x0=96)
def emt(k):
    k.add(g(star_of_life(), 44, 76, 1.2))
    words(k, "EMERGENCY MEDICAL TECHNICIAN", 139, 12, NAVY, OLDSERIF, "400", .6, x=165, fit=230, style="italic")


@org("Endangered Species", "ES")
def endangered(k):
    band(k, 124, 145, "#2a4a2a")
    k.add(grass_strip(5, 290, 124, 40, "#4a8a3a", 60), g(crane(), 38, 122, 1.05))
    words(k, "SUPPORT ENDANGERED SPECIES", 140, 12, "#e8e8e8", CONDENSED, "700", .4, x=165, fit=200)


@la("Environmental Education")
def environmental(k):
    k.face = "#ffffff"
    k.add(rect(5, 90, 290, 55, k.lin([(0, "#bcd8f0"), (1, "#3a7ac0")])), rect(5, 128, 290, 17, "#2a5aa8"),
          ellipse(60, 104, 30, 8, "#ffffff"), ellipse(230, 30, 22, 6, "#e8f2fa"), ellipse(180, 112, 24, 6, "#ffffff"))
    script(k, "#1a1a1a", x=150)
    sticker(k)
    k.over(text(20, 70, "E", 28, NAVY, "800", SANS, sx=.8), text(20, 104, "E", 28, NAVY, "800", SANS, sx=.8))
    serial(k, 4, 40, 214, fill=NAVY)
    k.add(rect(254, 98, 10, 30, "#8a6a4a"), g(pelican("#f2f2f2", "#3a3a3a"), 260, 80, 1.1))
    k.over(text(150, 141, "OUR ENVIRONMENT --- OUR FUTURE", 11, "#ffffff", "800", SANS))


@org("Family of Officer Killed", "PD")
def officer_killed(k):
    k.add(g(badge("#c8c8d0", "#3a3a5a"), 32, 58, 1.0), g(police_star("#c8c8d0", "#3a3a5a"), 40, 92, .7),
          g(badge("#e8e8ee", "#3a3a5a"), 58, 76, .8))
    words(k, "Gone But Not Forgotten", 139, 16, NAVY, OLDSERIF, "400", .6, x=165, fit=170)


@la("Feeding Hope")
def feeding_hope(k):
    k.face = "#e2dccc"
    band(k, 5, 30, "#c8b890")
    band(k, 122, 145, "#2a6a3a")
    caps(k, "#ffffff", 150, 28, 22, SANS, "800", 1.6)
    sticker(k)
    c = "#8a5a2a"
    k.add(line(20, 46, 20, 112, c, 4), path("M14 46 L14 64 C14 70 26 70 26 64 L26 46", "none", stroke=c, sw=2),
          line(40, 52, 40, 112, c, 4), ellipse(40, 54, 6, 9, c),
          "".join(ellipse(64 + (i % 2) * 6 - 3, 50 + i * 7, 3, 5, "#c8a050") for i in range(8)), line(64, 48, 64, 112, "#a8803a", 1.6))
    code(k, "FH", 92, 44, 104, fill="#1a1a1a")
    serial(k, 4, 114, 287, fill="#1a1a1a", inner="#e2dccc")
    k.over(text(150, 140, "Solving Hunger...Feeding Hope", 14, "#ffffff", "400", OLDSERIF))


@la("Girl Scout")
def girl_scout(k):
    k.face = "#1a1a1a"
    band(k, 5, 30, "#2a8a3a")
    script(k, "#ffffff", y=28)
    k.add(g(trefoil("#2a9a3a"), 42, 78, 1.4))
    code(k, "GS", 92, 44, 104, fill="#ffffff")
    serial(k, 4, 114, 287, fill="#ffffff", inner="#1a1a1a")
    k.over(text(165, 124, "GIRL SCOUTS", 12, "#ffffff", "700", SANS), text(165, 136, "Making the world a better place.",
                                                                           7.6, "#ffffff", "500", SANS))


@org("Helping Schools", "BK", x0=36, x1=210, cd_x=18)
def helping_schools(k):
    k.add(books(232, 112), apple(254, 62, 9))
    words(k, "HELPING SCHOOLS", 139, 17, "#3a3a3a", OLDSERIF, "400", 1.4, x=130, fit=180)


@org("Save the Honey Bee", "HB", n=0)
def honey_bee(k):
    k.add(la_outline(10, 50, 1.9, "#e8c040", "#3a3a3a", .8))
    k.add(honeycomb(16, 56, 7, 6, 3.6, "#f2d060", "#8a6a10"))
    for x, y, s in ((244, 16, .55), (262, 24, .55), (280, 14, .5)):
        k.add(g(sh.bee(), x, y, s))
    k.add(g(sh.bee(), 34, 66, .8))
    words(k, "SAVE THE HONEY BEE", 139, 17, "#1a1a1a", OLDSERIF, "400", 1, x=150, fit=190)


@la("Human Jukebox")
def human_jukebox(k):
    k.face = "#f4f6fa"
    band(k, 5, 24, "#1d3a8a")
    k.over(text(165, 21, "LOUISIANA", 16, "#ffffff", "500", SANS, ls=2.6))
    sticker(k)
    k.add(g(jukebox(), 44, 78, 1.25))
    serial(k, 4, 124, 287)
    k.over(text(30, 134, "SU", 10, "#1d3a8a", "900", SERIF),
           text(165, 132, "SOUTHERN UNIVERSITY MARCHING BAND", 7.4, "#1d3a8a", "700", SANS, ls=.4))


@org("Hunters for the Hungry", "HH", digits="#c8202a", cd_fill="#c8202a", head="#1a1a1a", edge="#c8202a")
def hunters_hungry(k):
    k.add(round_seal(44, 76, 28, ink="#1a1a1a", field="#ffffff",
                     core=circle(44, 76, 18, "#c8202a") + g(sh.deer_head("#f2f2f2", "#f2f2f2", "#f2f2f2"), 34, 64, .24)))
    words(k, "HUNTERS FOR THE HUNGRY", 139, 13, "#c8202a", SANS, "700", .4, x=165, fit=170)


@org("I'm Cajun", n=5, digits="#1a1a1a", x0=96, face="#d8d6e2")
def im_cajun(k):
    k.add(g(fleur("#c8202a"), 44, 74, 2.2), ellipse(44, 92, 9, 12, "#6a3a2a"),
          path("M36 80 L30 70 M52 80 L58 70", "none", stroke="#6a3a2a", sw=2.4))
    words(k, "I'm Cajun ... and Proud!", 139, 16, "#c8202a", BRUSH, "400", .4, x=165, fit=190)


@org("I'm Creole ... and Proud!", "CI", digits="#1a1a1a", cd_fill="#1a1a1a")
def im_creole(k):
    band(k, 5, 44, "#7a2a22")
    script(k, "#ffffff")
    k.add(circle(42, 80, 28, "#ffffff", stroke="#2a6a3a", sw=3),
          path("M26 86 C26 76 58 76 58 86 L56 96 C52 100 32 100 28 96 Z", "#1a1a1a"),
          g(fleur("#c8202a"), 42, 64, .7), "".join(circle(30 + i * 6, 74, 2, "#2a8a3a") for i in range(3)))
    k.over(text(42, 106, "CREOLE DE LA LOUISIANE", 4.8, "#c8202a", "800", SANS))
    words(k, "I'M CREOLE....AND PROUD!", 139, 12, "#5a5a5a", SANS, "500", .6, x=165, fit=170)


@org("In God We Trust", "TG")
def in_god_we_trust(k):
    k.add(us_flag(10, 44, 50, 28), rect(10, 78, 50, 30, "#1d3a8a"), g(pelican("#f6f6f6", "#1d3a8a"), 35, 92, .6))
    words(k, "In God We Trust", 140, 20, "#1a1a1a", BRUSH, "400", .4, x=165, fit=170)


@org("Jefferson Parish Bicentennial", "JP", digits="#1a1a1a", cd_fill="#1a1a1a")
def jefferson_parish(k):
    band(k, 5, 26, "#1d3a8a")
    band(k, 118, 145, "#1d3a8a")
    script(k, "#c8202a", y=34)
    k.over(text(36, 84, "200", 32, "#2a6ac8", "900", SANS, sx=.9), text(36, 98, "JEFFERSON PARISH", 4.6, "#1d3a8a", "800", SANS),
           text(165, 132, "JEFFERSON PARISH", 12, "#f2c020", "800", SANS, ls=1),
           text(165, 141, "1825-2025", 8, "#ffffff", "700", SANS))


@org("Juneteenth", "JU", digits="#1a1a1a", cd_fill="#1a1a1a")
def juneteenth(k):
    k.add(juneteenth_flag(12, 60, 50, 32))
    k.over(text(165, 127, "JUNETEENTH CELEBRATES OUR COMMON BOND OF FREEDOM", 6.4, "#c8202a", "800", SANS),
           text(165, 138, "SOUTHWEST LOUISIANA JUNETEENTH", 7, "#1a1a1a", "800", SANS))


@org("Krewe of Nyx", "NX", head="#e85a9a", digits="#1a1a1a", cd_fill="#e85a9a")
def nyx(k):
    k.add(rect(5, 124, 290, 2, "#e85a9a"),
          circle(40, 78, 26, "#d8ecd8"), path("M40 52 C26 56 20 70 22 84 C26 98 38 106 52 102 C40 98 32 86 34 72 C36 62 "
                                              "40 56 40 52 Z", "#2a8a5a"),
          path("M42 60 C54 62 60 76 56 90 C52 96 46 98 42 96 C48 86 48 70 42 60 Z", "#f2b8d0"),
          path("M24 52 C30 44 40 44 46 50", "none", stroke="#e85a9a", sw=1.6))
    words(k, "KREWE OF NYX", 140, 17, "#e85a9a", SANS, "800", 1.4, x=165, fit=150)


@org("LA Cattlemen Association", "BF", head=None, digits="#1a1a1a", cd_fill="#1a1a1a")
def cattlemen(k):
    caps(k, "#c8202a", 165, 28, 24, SANS, "900", 2)
    k.add(la_outline(8, 46, 1.8, "#c8202a", "#7a1a1a", .8),
          g(path("M-12 -4 C-10 -8 -2 -8 2 -6 L10 -8 L12 -4 L8 -2 L8 6 L5 6 L4 0 L-6 0 L-7 6 L-10 6 L-10 0 Z", "#ffffff"),
            36, 74, 1.1))
    k.over(text(30, 108, "CONTINUING", 7, "#3a3a3a", "800", SANS), text(30, 116, "THE LEGACY", 7, "#3a3a3a", "800", SANS),
           text(170, 140, "LCA • BEEF", 17, "#c8202a", "800", SANS, ls=1.4))


@la("Louisiana The Energy State")
def energy_state(k):
    k.face = "#ffffff"
    band(k, 120, 145, "#1d2a6e")
    script(k, RED)
    sticker(k, h=10, y=106)
    k.add(pump_jack(30, 118, 1.2), pump_jack(68, 118, .8),
          rect(216, 100, 8, 20, "#1d2a6e"), rect(228, 92, 6, 28, "#1d2a6e"), rect(238, 104, 30, 16, "#1d2a6e"),
          circle(250, 100, 6, "#1d2a6e"), rect(274, 96, 6, 24, "#1d2a6e"))
    code(k, "OG", 96, 40, 100)
    serial(k, 4, 118, 287, y=102, h=62)
    k.over(text(150, 139, "THE ENERGY STATE", 15, "#ffffff", "800", SANS, ls=1))


@la("Laissez Les Arts Rouler")
def laissez(k):
    k.face = "#a8dcd4"
    k.add(rect(5, 5, 290, 140, k.lin([(0, "#b8e4dc"), (1, "#8ad0c8")]), 9))
    script(k, "#1a1a1a", x=200, y=34, size=28)
    k.add(g(pelican("#f6f6f6", "#3a3a3a"), 42, 70, 1.8),
          path("M14 120 C30 100 50 110 70 96", "none", stroke="#e8a030", sw=3),
          path("M10 30 C30 20 40 50 66 34", "none", stroke="#c8202a", sw=2.4))
    k.over(text(46, 26, "LAISSEZ LES", 6, "#c8202a", "800", SANS), text(46, 33, "ARTS ROULER", 6, "#c8202a", "800", SANS))
    code(k, "LR", 98, 50, 104, fill="#1a1a1a")
    serial(k, 4, 118, 287, fill="#1a1a1a", inner="#a8dcd4")


@org("Life Center Full Gospel", "BC")
def life_center(k):
    k.add(round_seal(44, 76, 28, ink="#8a7a4a", field="#f2ecd8",
                     core=path("M44 60 L44 92 M34 70 L54 70", "none", stroke="#8a7a4a", sw=3) +
                     circle(44, 76, 14, "none", stroke="#8a7a4a", sw=1)))
    words(k, "Life Center Ministries", 139, 17, NAVY, OLDSERIF, "400", .6, x=165, fit=170, style="italic")


@org("Lions International", "LC")
def lions(k):
    k.add(g(lion_seal(), 42, 70, 1.15))
    k.over(text(42, 110, "WE SERVE", 8, "#3a3a3a", "800", SANS))
    words(k, "LOUISIANA LIONS", 139, 16, "#3a3a3a", SANS, "700", 1, x=170, fit=150)


@org("Louisiana Agriculture", "AG", digits="#1a1a1a", cd_fill="#1a1a1a")
def agriculture(k):
    k.add(rect(10, 40, 68, 76, k.lin([(0, "#e8e8ee"), (1, "#c8d0d8")])),
          rect(14, 50, 10, 50, "#8a9aa8"), path("M10 116 C30 96 50 98 78 100 L78 116 Z", "#5a9a3a"),
          "".join(line(14 + i * 8, 116, 30 + i * 8, 100, "#3a7a2a", 1) for i in range(7)),
          g(tractor(), 52, 98, .9), circle(66, 54, 8, "#f2c020"))
    words(k, "AGRICULTURE...GROWING OUR FUTURE", 139, 11, "#3a3a3a", SANS, "700", .2, x=165, fit=200, style="italic")
