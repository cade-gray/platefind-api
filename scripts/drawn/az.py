"""Arizona specialty plates, drawn against ADOT's MVD Now plate gallery
(azmvdnow.gov/plates). Arizona's frame: ARIZONA in wide spaced capitals
across the top between two bolt holes, a rounded YEAR sticker box at top
right, the sponsor's art filling the plate (many on black), a serial in tall
narrow dies, and the cause along the bottom between two more bolt holes."""

import math

import shapes as sh
from kit import (BLOCK, CONDENSED, OLDSERIF, SANS, SERIF, circle, drawn, ellipse, g, line, mountains, path, poly,
                 rect, star, text, W)

AZ = "Arizona"
INK = "#141414"
WIDE = "'Copperplate','Copperplate Gothic Bold','Arial Black','Helvetica Neue',Arial,sans-serif"


def az(design):
    return drawn(AZ, design)


def hole(x, y, fill="#ffffff", stroke="#8a8a8a"):
    return circle(x, y, 3.2, fill, stroke=stroke, sw=.8)


def frame(k, face="#ffffff", head_fill="#1b2a6b", year="#1b2a6b", holes=True, head="ARIZONA", family=SANS,
          weight="800", ls=4, size=24, hole_fill="#ffffff", stroke=None):
    k.face = face
    k.add(rect(257, 10, 32, 26, "none", stroke=year, sw=1.2, rx=3), text(273, 26, "YEAR", 6.4, year, "800", SANS))
    if holes:
        k.add(hole(60, 13, hole_fill), hole(240, 13, hole_fill))
        k.over(hole(60, 137, hole_fill), hole(240, 137, hole_fill))
    k.head(head, 32, size, head_fill, family, weight, ls, fit=None, stroke=stroke, sw=.8 if stroke else None)


def number(k, fill=INK, x=172, y=112, size=62, sx=.5):
    k.serial(x, y, size, fill, chars=k.number(4, 3), sx=sx, family=SANS, weight="700", ls=1)


def flag(x, y, w, h, opacity=1, red="#c8202e", blue="#1b2a6b", white="#ffffff"):
    out = rect(x, y, w, h, white, opacity=opacity)
    for i in range(7):
        out += rect(x, y + i * h / 6.5, w, h / 13, red, opacity=opacity)
    out += rect(x, y, w * .42, h * .54, blue, opacity=opacity)
    for i in range(12):
        out += star(x + w * .06 + (i % 4) * w * .1, y + h * .1 + (i // 4) * h * .15, min(w, h) * .04, white, opacity=opacity)
    return out


@az("Veteran's")
def veterans(k):
    frame(k)
    k.add(line(14, 50, 30, 118, "#d8b830", 2), g(flag(0, 0, 50, 30), 18, 50, rotate=12))
    number(k, "#1b2a6b")
    for y in (124, 129, 134):
        k.add(rect(4, y, 60, 2.6, "#c8202e" if y == 129 else "#1b2a6b"), rect(236, y, 60, 2.6, "#c8202e" if y == 129 else "#1b2a6b"))
    k.tag("VETERAN", 138, 22, "#c8202e", WIDE, "900", 4, x=150)


@az("First Responder")
def first_responder(k):
    for i in range(7):
        k.add(rect(0, 24 + i * 18, 300, 7, "#3a3a3a", opacity=.8))
    k.add(rect(0, 10, 120, 54, "#2a2a2a"), "".join(star(10 + (i % 6) * 19, 18 + (i // 6) * 14, 4, "#5a5a5a") for i in range(24)),
          rect(0, 70, 300, 4, "#d8282a"), rect(0, 74, 300, 4, "#2a5ad8"))
    frame(k, "#1c1c1c", "#f2f2f2", "#f2f2f2", hole_fill="#f2f2f2")
    number(k, "#f2f2f2")
    k.tag("SUPPORTING PUBLIC SAFETY", 139, 9.6, "#f2f2f2", CONDENSED, "700", 1, style="italic", x=150)


@az("Arizona Highways")
def arizona_highways(k):
    frame(k, k.lin([(0, "#3a1a4a"), (.35, "#c83a5a"), (.6, "#f26a2a"), (.85, "#f6b02a"), (1, "#2a1a1a")]),
          "#ffffff", "#ffffff", holes=False, stroke=INK)
    k.add(rect(0, 132, 300, 18, INK))

    def saguaro(x, h, s=1):
        return g(rect(-4, -h, 8, h, INK, rx=4) + path(f"M-4 {-h * .5} C-14 {-h * .5} -14 {-h * .7} -14 {-h * .8}", "none", stroke=INK, sw=6, cap="round") +
                 path(f"M4 {-h * .6} C14 {-h * .6} 14 {-h * .75} 14 {-h * .9}", "none", stroke=INK, sw=6, cap="round"), x, 134, s)
    k.add(saguaro(50, 70), saguaro(250, 90), saguaro(116, 34, .8), saguaro(176, 28, .7), saguaro(290, 40, .7))
    number(k, "#ffffff")
    k.tag("ARIZONA HIGHWAYS MAGAZINE", 143, 7.4, "#ffffff", SANS, "700", .4, x=150)


@az("Military Support/Freedom")
def freedom(k):
    for i in range(6):
        y = 40 + i * 18
        k.add(path(f"M90 {y} C160 {y - 14} 220 {y + 10} 300 {y - 6} L300 {y + 8} C220 {y + 22} 160 {y} 90 {y + 12} Z", "#e8505a", .7))
    k.add(path("M0 20 L140 20 C120 50 110 80 100 110 L0 110 Z", "#b8b8b8"),
          "".join(star(14 + (i % 5) * 22, 32 + (i // 5) * 22, 6, "#ffffff") for i in range(15)))
    frame(k, "#ffffff", "#1b2a6b", "#c8202e")
    number(k, "#1b2a6b")
    k.tag("FREEDOM", 140, 20, "#1b2a6b", WIDE, "900", 3, x=150)


@az("Arizona Cardinals")
def cardinals(k):
    frame(k, "#1c1c1c", "#ffffff", "#ffffff", hole_fill="#ffffff")
    # the cardinal head mark becomes a generic red bird head with a yellow beak
    k.add(g(path("M0 50 C20 46 44 56 52 70 L66 84 L48 88 C40 100 26 110 14 116 L0 112 Z", "#97233f") +
            path("M48 72 L68 84 L50 90 Z", "#ffb612") + path("M28 64 L46 70", "none", stroke=INK, sw=2.4) +
            circle(38, 72, 3, "#ffffff") + circle(39, 72, 1.4, INK), 0, -18, 1.25))
    number(k, "#ffffff")
    k.tag("CARDINALS", 140, 18, "#ffffff", WIDE, "900", 3, x=150)
    k.add(circle(60, 134, 2.4, "#ffffff"), circle(240, 134, 2.4, "#ffffff"))


@az("Route 66")
def route66(k):
    k.face = "#141414"
    k.add(rect(257, 10, 32, 26, "none", stroke="#ffffff", sw=1.2, rx=3), text(273, 26, "YEAR", 6.4, "#ffffff", "800", SANS),
          path("M0 150 C40 120 90 100 150 92 C190 86 200 60 222 20 L230 20 C222 70 230 110 300 140 L300 150 Z", "#8a8a8a"),
          path("M224 24 C218 60 196 90 160 104 C120 118 100 130 80 150", "none", stroke="#141414", sw=3),
          path("M14 46 L60 46 C60 70 56 82 37 92 C18 82 14 70 14 46 Z", "#ffffff", stroke=INK, sw=1.6),
          text(37, 56, "HISTORIC", 5, INK, "800", SANS), text(37, 66, "ROUTE", 7, INK, "900", SANS),
          text(37, 84, "66", 18, INK, "900", SANS), text(32, 104, "Est 1926", 9, "#ffffff", "700", OLDSERIF, style="italic"),
          hole(60, 13), hole(240, 13))
    k.head("Arizona", 32, 30, "#ffffff", OLDSERIF, "900", 1, style="italic", fit=None)
    number(k, "#ffffff", x=176)
    k.tag("Get Your Kicks", 140, 14, "#ffffff", OLDSERIF, "900", 1, style="italic", x=150)


@az("Empower")
def empower(k):
    frame(k, "#1c1c1c", "#2aa8e8", "#2aa8e8", holes=False)
    number(k, "#ffffff")
    k.tag("EMPOWER", 140, 8, "#2aa8e8", SANS, "800", .6, x=150)


@az("Arizona Education")
def education(k):
    frame(k, k.lin([(0, "#5a5a5a"), (.45, "#3a3a3a"), (1, "#1c1c1c")]), "#f2f2f2", "#f2f2f2", holes=False)
    for i in range(14):
        a = math.radians(190 + i * 12)
        k.add(line(150, 92, 150 + 200 * math.cos(a), 92 + 200 * math.sin(a), "#8a8a8a", 6, .25))
    k.add(rect(0, 74, 300, 76, "#1c1c1c", opacity=.7), star(150, 96, 40, "#8a8a8a", inner=.42))
    number(k, "#f2f2f2")
    k.tag("SUPPORTING ARIZONA EDUCATION", 140, 8.6, "#f2f2f2", SANS, "500", .6, style="italic", x=150)


@az("Arizona State University")
def asu(k):
    frame(k, "#141414", "#ffc627", "#ffc627", head="Arizona", ls=0, size=24)
    # the pitchfork mark becomes a plain three-tined fork in maroon and gold
    k.add(path("M30 40 L30 120 M18 50 L18 70 C18 78 42 78 42 70 L42 50", "none", stroke="#ffc627", sw=5, cap="round"),
          path("M30 40 L30 120 M18 50 L18 70 C18 78 42 78 42 70 L42 50", "none", stroke="#8c1d40", sw=2.4, cap="round"))
    number(k, "#ffffff")
    k.tag("Arizona State University", 140, 12, "#ffc627", SANS, "800", 0, x=150)


@az("Honoring Fallen Police Officers")
def fallen_officers(k):
    frame(k, "#1c1c1c", "#f2f2f2", "#f2f2f2", holes=False)
    for i, (y, c) in enumerate(((52, "#8a8a8a"), (66, "#2a3ab8"), (80, "#2a3ab8"), (96, "#8a8a8a"), (112, "#8a8a8a"))):
        k.add(path(f"M60 {y} C120 {y - 8} 180 {y + 6} 240 {y - 4} L240 {y + 6} C180 {y + 14} 120 {y + 2} 60 {y + 10} Z", c, .9))
    k.add(rect(70, 42, 50, 26, "#6a6a6a", opacity=.9))
    number(k, "#f2f2f2")
    k.tag("HONORING FALLEN OFFICERS", 140, 10, "#f2f2f2", CONDENSED, "800", 1, x=150)


@az("University of Arizona")
def uofa(k):
    k.face = "#cc0033"
    k.add(circle(150, 90, 70, "#b8002a", opacity=.6), circle(150, 90, 50, "none", stroke="#b8002a", sw=8),
          rect(257, 10, 32, 26, "none", stroke="#0c234b", sw=1.2, rx=3), text(273, 26, "YEAR", 6.4, "#0c234b", "800", SANS),
          hole(60, 13), hole(240, 13))
    k.head("ARIZONA", 33, 26, "#ffffff", OLDSERIF, "500", 1, fit=None)
    # the block A mark becomes a plain navy A outlined in white
    k.add(text(36, 104, "A", 52, "#0c234b", "900", SERIF, stroke="#ffffff", sw=3))
    number(k, "#ffffff", x=176)
    k.over(hole(60, 137), hole(240, 137))
    k.tag("BEARDOWN", 140, 18, "#0c234b", OLDSERIF, "700", 0, x=150)


@az("Golden Rule")
def golden_rule(k):
    k.face = k.lin([(0, "#f2b42a"), (.3, "#e8702a"), (.6, "#c83a2a"), (1, "#8a2a1a")])
    for i in range(10):
        a = math.radians(200 + i * 15)
        k.add(line(150, 50, 150 + 200 * math.cos(a), 50 + 200 * math.sin(a), "#f6e24a", 5, .7))
    k.add(path("M0 60 L40 56 L60 70 L90 60 L120 78 L150 64 L190 72 L230 56 L270 64 L300 60 L300 150 L0 150 Z", "#6a2a8a"),
          path("M0 80 L50 74 L80 90 L120 82 L160 96 L200 84 L250 92 L300 86 L300 150 L0 150 Z", "#e8902a"),
          path("M0 104 L60 98 L110 112 L170 104 L230 114 L300 106 L300 150 L0 150 Z", "#c8402a"),
          circle(262, 60, 12, "#fff6d8"), rect(258, 70, 8, 70, "#3a9a3a", rx=4), rect(266, 92, 10, 5, "#3a9a3a"), rect(272, 82, 5, 14, "#3a9a3a"),
          rect(257, 10, 32, 26, "none", stroke="#f2f2f2", sw=1.2, rx=3), text(273, 26, "YEAR", 6.4, "#f2f2f2", "800", SANS),
          hole(60, 13), hole(240, 13))
    k.head("ARIZONA", 34, 30, "#ffffff", OLDSERIF, "700", 1, fit=None, stroke="#5a2a1a", sw=1)
    number(k, INK)
    k.over(hole(60, 137), hole(240, 137))
    k.tag("LIVE THE GOLDEN RULE", 139, 13, "#f6d23a", SERIF, "900", 2, x=150, stroke="#5a2a1a", sw=.6)


@az("In God We Trust")
def in_god_we_trust(k):
    k.face = k.lin([(0, "#3a7ac8"), (.7, "#8ac0e8"), (1, "#f2d07a")])
    for i in range(12):
        a = math.radians(200 + i * 12)
        k.add(line(60, 120, 60 + 300 * math.cos(a), 120 + 300 * math.sin(a), "#ffffff", 6, .2))
    k.add(mountains(124, "#3a3a3a", [(30, 8), (90, 14), (150, 6), (200, 16), (260, 8)]),
          rect(257, 10, 32, 26, "none", stroke="#ffffff", sw=1.2, rx=3), text(273, 26, "YEAR", 6.4, "#ffffff", "800", SANS),
          hole(60, 13), hole(240, 13))
    k.head("ARIZONA", 32, 22, "#f2f2f2", OLDSERIF, "700", 3, fit=None, stroke=INK, sw=.8)
    k.add(text(42, 62, "IN", 8, "#f2f2f2", "700", OLDSERIF, stroke=INK, sw=.5), text(42, 80, "GOD", 18, "#f2f2f2", "700", OLDSERIF, stroke=INK, sw=.6),
          text(42, 90, "WE", 7, "#f2f2f2", "700", OLDSERIF, stroke=INK, sw=.5), text(42, 108, "TRUST", 16, "#f2f2f2", "700", OLDSERIF, stroke=INK, sw=.6))
    number(k, INK, x=180)
    k.over(hole(60, 137), hole(240, 137))


@az("Northern Arizona University")
def nau(k):
    frame(k, "#003466", "#ffd200", "#ffffff", holes=False)
    k.add(path("M100 30 L260 30 C270 60 268 100 250 128 L120 128", "none", stroke="#1f4a80", sw=6))
    # the axe-head NAU mark becomes plain NAU lettering in a gold outline
    k.add(path("M12 70 L60 64 C64 76 64 92 60 104 L12 98 Z", "none", stroke="#ffd200", sw=3),
          text(36, 92, "NAU", 16, "#ffffff", "900", SANS))
    number(k, "#ffffff")
    k.tag("LUMBERJACKS", 140, 11, "#ffd200", SANS, "800", 2, x=150)


@az("Arizona Diamondbacks")
def diamondbacks(k):
    frame(k, "#0c0a0a", "#a71930", "#ffffff", holes=False, family=BLOCK, weight="400", ls=2, size=26)
    # the D mark becomes a plain red D over a teal state outline
    k.add(path("M10 60 L44 60 L44 66 L50 66 L50 120 L40 120 L10 104 Z", "none", stroke="#30ced8", sw=1.6),
          text(32, 108, "D", 40, "#a71930", "900", SANS, stroke="#30ced8", sw=1))
    number(k, "#ffffff")
    k.tag("DIAMONDBACKS", 141, 18, "#a71930", BLOCK, "400", 1, x=150)


@az("Phoenix Suns")
def suns(k):
    frame(k, "#1c1c1c", "#ffffff", "#ffffff", holes=False)
    k.add("".join(poly([(36 + 26 * math.cos(math.radians(a - 8)), 80 + 26 * math.sin(math.radians(a - 8))),
                        (36 + 36 * math.cos(math.radians(a)), 80 + 36 * math.sin(math.radians(a))),
                        (36 + 26 * math.cos(math.radians(a + 8)), 80 + 26 * math.sin(math.radians(a + 8)))], "#f2a22a")
                  for a in range(-150, 120, 30)),
          circle(36, 80, 22, "#e8702a"), path("M14 80 L58 80 M36 58 L36 102 M22 64 C30 74 30 86 22 96 M50 64 C42 74 42 86 50 96",
                                             "none", stroke=INK, sw=1.2),
          path("M0 90 L18 84 L0 100 Z M0 106 L20 94 L4 116 Z", "#5a2a8a"))
    number(k, "#ffffff")
    k.tag("PHOENIX SUNS", 140, 15, "#ffffff", BLOCK, "400", 1, style="italic", x=150)


@az("Phoenix Mercury")
def mercury(k):
    frame(k, "#0a0a0a", "#ffffff", "#ffffff", holes=False)
    k.add(circle(32, 82, 24, "#ffffff"), circle(32, 82, 21, "#5a2a8a"), path("M14 82 C20 64 44 60 52 70 L52 96 L14 96 Z", "#f26a1a"),
          text(32, 94, "m", 30, "#ffffff", "900", SERIF, style="italic"))
    number(k, "#ffffff")
    k.tag("PHOENIX MERCURY", 140, 12, "#ffffff", SANS, "800", 1.4, x=150)


@az("Pet Friendly")
def pet_friendly(k):
    frame(k, "#ffffff", "#8a2a4a", "#8a2a4a")
    k.add(ellipse(26, 82, 16, 18, "#2a6ad0"), ellipse(14, 70, 6, 12, "#c8202e", rotate=20), ellipse(26, 90, 7, 5, "#8a2a8a"),
          path("M24 94 C26 104 32 104 30 94 Z", "#e8507a"), rect(14, 98, 24, 20, "#2a6ad0", rx=6),
          ellipse(50, 92, 12, 14, "#f2b42a"), poly([(40, 80), (44, 70), (48, 80)], "#f2b42a"), poly([(52, 80), (56, 70), (60, 80)], "#f2b42a"),
          circle(46, 90, 1.6, "#2a8a3a"), circle(54, 90, 1.6, "#2a8a3a"), rect(42, 102, 18, 16, "#f2b42a", rx=5))
    number(k, "#1b2a6b", x=180)
    k.tag("Pets enrich our lives", 139, 13, "#1a7ad0", SANS, "800", 0, x=180)


@az("Pink Ribbon")
def pink_ribbon(k):
    frame(k, k.lin([(0, "#4a4a4a"), (.15, "#ffffff"), (.85, "#ffffff"), (1, "#f2b0c0")]), "#e8909a", "#8a8a8a")
    k.add(rect(12, 50, 26, 72, "none", stroke=INK, sw=1.4), rect(15, 53, 20, 66, "none", stroke=INK, sw=.8),
          g(path("M-14 40 L8 -6 C14 -18 8 -28 0 -28 C-8 -28 -14 -18 -8 -6 L14 40", "none", stroke="#f2a8b8", sw=6,
                 join="round"), 25, 90, .75),
          rect(4, 132, 292, 14, "#f6c0cc"))
    number(k, INK, x=176)
    k.tag("Early Detection Saves Lives", 143, 10, INK, SANS, "800", 0, x=150)


@az("Conserving Wildlife")
def conserving_wildlife(k):
    frame(k, k.lin([(0, "#8ab8d8"), (.5, "#bfe0f0"), (.7, "#6aa0c8"), (1, "#5a8a3a")]), "#e8e8e8", "#ffffff", holes=False,
          family=OLDSERIF, weight="700", stroke=INK)
    k.add(path("M0 104 C80 96 200 108 300 100 L300 150 L0 150 Z", "#6a9a3a"),
          path("M0 0 L50 0 L60 60 L40 150 L0 150 Z", "#6a5a3a", .85), path("M300 0 L250 0 L240 60 L262 150 L300 150 Z", "#5a4a3a", .85),
          ellipse(20, 60, 14, 10, "#8a6a4a"), path("M10 52 L4 34 M16 50 L14 32 M28 52 L34 34", "none", stroke="#d8c4a0", sw=2),
          ellipse(268, 54, 12, 10, "#c8a070"), ellipse(276, 104, 12, 10, "#8a6a4a"),
          ellipse(170, 128, 26, 7, "#8a6a3a"), ellipse(30, 110, 12, 8, "#c89a6a"),
          g(sh.buck("#c8945a", "#f2e8d0"), 298, 58, -.8, .8), g(sh.trout("#6a7a3a", "#e8642a", "#f2d23a"), 120, 120, .3),
          g(sh.turkey(), 250, 110, .45))
    number(k, INK)
    k.tag("CONSERVING WILDLIFE", 142, 11, "#f2f2f2", OLDSERIF, "700", 1.4, x=150, stroke=INK, sw=.6)
