"""North Carolina specialty plates, drawn against NCDMV's Special
Registration Plate Guidebook (4th ed., March 2025). Most NC specialty plates
put a sponsor's picture on one of three shared bases, usually First in
Flight: red "First in Flight" over a faint Wright Flyer, a blue serial, a
red NORTH CAROLINA along the bottom over blue sea grass. The plate's two
suffix letters stack at the right."""

import math

from kit import (BLOCK, BRUSH, CONDENSED, OLDSERIF, SANS, SCRIPT, SERIF, circle, drawn, ellipse, g, hills, line,
                 mountains, path, pine, poly, rect, star, text)
import shapes as sh

NC = "North Carolina"
RED = "#d8282a"
BLUE = "#1f3aa8"


def nc(design):
    return drawn(NC, design)


def flyer(c="#7aa6dc", opacity=.95):
    """The Wright Flyer, faint, behind the slogan (biplane in outline)."""
    s = dict(fill="none", stroke=c, sw=1.4, opacity=opacity)
    return (path("M150 10 L268 4 M152 22 L270 16", **s) +
            "".join(line(160 + i * 18, 9 - i * .9, 160 + i * 18, 21 - i * .9, c, 1, opacity) for i in range(7)) +
            path("M268 4 L286 10 L270 16 M150 10 L136 16 L152 22", **s))


def sea_grass(k, top=110):
    """Blue sea grass and spray behind NORTH CAROLINA."""
    k.add(rect(0, top + 10, 300, 40, k.lin([(0, "#dbe8f6"), (1, "#7ea6d8")]), opacity=.9))
    for i in range(46):
        x = i * 6.6
        h = 14 + (i * 7) % 16
        k.add(path(f"M{x} 150 C{x + 2} {150 - h * .6} {x + 4} {150 - h * .8} {x + 7} {150 - h}", "none",
                   stroke="#4a78c0", sw=1.4, opacity=.7))


def flight_base(k, chars="0000", suffix=None, serial_x=None):
    """The First in Flight base, with the serial; the picture goes on top."""
    k.face = "#f7f8fb"
    k.add(flyer())
    sea_grass(k)
    k.head("First in Flight", 30, 22, RED, SANS, "800", 0.6, x=160)
    sx = serial_x or (186 if suffix else 200)
    # NC dies are hollow: a blue outline around white
    k.serial(sx, 110, 74, "#ffffff", chars=chars, sx=.6, stroke=BLUE, sw=7)
    if suffix:
        for i, ch in enumerate(suffix):
            k.over(text(272, 70 + i * 30, ch, 30, "#1a3a6a", "700", CONDENSED, sx=.8))
    k.tag("NORTH CAROLINA", 140, 24, RED, SANS, "900", 0.6, stroke="#ffffff", sw=2.4)


# ------------------------------------------------------------------ marks
# Generic stand-ins for logos, in each school's or club's colours.

def block_letters(body, fill, edge, size=40, x=46, y=94):
    return text(x, y, body, size, fill, "900", BLOCK, stroke=edge, sw=2)


def pirate_skull(hat="#5a2a8a", bone="#ffffff"):
    """Skull in a pirate hat over crossbones, 56x56 (generic)."""
    return (g(sh.skull(bone, "#141414"), 4, 10, .96) + path("M6 16 C14 0 42 0 50 16 Z", hat) + rect(6, 14, 44, 4, "#e2b53a"))


def curled_cat(c="#f0a43a", edge="#7a4a1a", dark="#c8782a"):
    """An orange cat curled into a ball, smiling, ears up, 70x64."""
    return (circle(34, 38, 26, c, stroke=edge, sw=1.6) +
            path("M14 44 C18 58 44 62 56 50 C50 56 30 58 20 48 Z", dark) +
            path("M10 40 C6 52 16 62 30 62", "none", stroke=edge, sw=3, cap="round") +
            poly([(30, 16), (34, 2), (42, 14)], c, stroke=edge, sw=1.4) + poly([(46, 14), (58, 4), (56, 20)], c, stroke=edge, sw=1.4) +
            ellipse(46, 26, 13, 11, c, ) +
            path("M38 24 C40 22 43 22 44 24 M48 24 C50 22 53 22 54 24", "none", stroke=edge, sw=1.6, cap="round") +
            path("M42 31 C45 34 49 34 52 31", "none", stroke=edge, sw=1.6, cap="round"))


def sea_turtle(c="#36c2b0", dark="#1f9a8a"):
    """Green sea turtle swimming up-right, faceted shell, 100x70."""
    shell = [(30, 26), (52, 14), (74, 22), (80, 42), (64, 58), (38, 58), (24, 44)]
    facets = (poly([(44, 30), (60, 28), (66, 42), (52, 50), (38, 44)], dark, .35) +
              "".join(line(a[0], a[1], b[0], b[1], dark, .9, .6) for a, b in
                      (((30, 26), (44, 30)), ((52, 14), (60, 28)), ((80, 42), (66, 42)), ((64, 58), (52, 50)), ((24, 44), (38, 44)))))
    return (path("M62 26 C74 6 92 0 98 4 C90 12 80 22 70 32 Z", c) +
            path("M30 52 C14 62 4 70 0 68 C6 58 16 50 28 44 Z", c) +
            path("M70 50 C80 56 86 64 84 68 C76 64 70 60 64 56 Z", c) +
            path("M30 30 C22 22 14 20 10 22 C16 28 22 32 28 34 Z", c) +
            poly(shell, c) + facets +
            path("M76 30 C82 22 90 20 94 24 C92 30 86 34 78 34 Z", c) + circle(88, 25, 1.4, "#141414"))


def tree_frog(c="#5ab83a", dark="#2f7a2a", belly="#e8d890", leg="#c8823a"):
    """Tree frog sitting upright, facing right, red eye, 70x60."""
    return (path("M8 54 C6 40 14 30 26 26 C30 14 42 8 52 10 C62 12 68 20 66 30 C64 40 56 48 46 52 C36 56 20 58 8 54 Z", c) +
            path("M26 30 C34 34 42 34 50 30 C46 44 34 50 22 48 Z", dark, .5) +
            path("M30 40 C38 48 50 48 56 40 C52 52 40 56 30 52 Z", belly) +
            path("M12 54 C2 50 0 42 6 40 M16 56 C10 60 4 60 2 56", "none", stroke=leg, sw=4, cap="round") +
            path("M50 50 C56 56 62 56 66 52", "none", stroke=leg, sw=4, cap="round") +
            circle(52, 16, 7, c) + circle(53, 16, 5, "#d8282a") + ellipse(53, 16, 1.6, 4, "#141414") +
            path("M60 26 C64 28 66 28 68 26", "none", stroke="#141414", sw=1.2))


def storm_flag(red="#cc0000"):
    """Hurricane-warning swirl: a red spiral with a thin white edge around a
    black eye, inside a tilted black oval, 92x56 (generic)."""
    body = (ellipse(46, 28, 45, 26, "#141414") + ellipse(46, 28, 40, 21, red) +
            path("M10 30 C14 14 54 6 78 18 C60 12 30 16 22 28 C16 38 32 46 50 42 C34 50 12 46 10 30 Z", "#ffffff") +
            path("M14 30 C18 18 52 12 70 20 C54 16 32 20 26 30 C22 38 34 44 46 42 C32 46 16 42 14 30 Z", "#141414") +
            path("M82 26 C80 40 50 48 30 42 C46 44 64 40 70 30 C74 22 64 16 52 16 C64 12 82 14 82 26 Z", "#ffffff") +
            ellipse(48, 28, 9, 6, "#141414"))
    return f'<g transform="rotate(-10 46 28)">{body}</g>'


def hornet(c="#1d8cab", purple="#5a2a8a"):
    """A hornet, wings up, facing right, 60x60 (generic)."""
    return (ellipse(18, 18, 14, 8, "#cfe8f2", .9, rotate=-30) + ellipse(34, 14, 14, 8, "#cfe8f2", .9, rotate=20) +
            ellipse(28, 38, 16, 10, c) + rect(20, 30, 4, 16, purple) + rect(30, 30, 4, 16, purple) +
            circle(46, 30, 8, c) + circle(48, 28, 2, "#141414") + poly([(10, 40), (2, 44), (10, 44)], purple))


def hand(c):
    return path("M10 30 C2 26 0 16 6 14 L8 4 C9 0 13 0 13 4 L14 12 L16 2 C17 -2 21 -2 21 2 L20 12 L24 4 "
                "C25 0 29 1 28 5 L24 16 C30 14 32 20 28 24 C22 30 16 34 10 30 Z", c)


# ------------------------------------------------------------------ plates

@nc("In God We Trust")
def in_god_we_trust(k):
    k.face = "#eef0f4"
    k.add(rect(0, 0, 300, 50, "#1f3a8a", opacity=.85),
          "".join(path(f"M110 {6 + i * 10} C180 {0 + i * 10} 240 {14 + i * 10} 300 {4 + i * 10}", "none",
                       stroke=RED if i % 2 == 0 else "#ffffff", sw=5, opacity=.75) for i in range(5)),
          "".join(star(14 + (i % 4) * 22, 10 + (i // 4) * 18, 5, "#ffffff", opacity=.9) for i in range(8)),
          rect(110, 44, 186, 76, "#ffffff", rx=8, opacity=.92), g(sh.eagle_head(), 6, 38, 1.25))
    k.head("IN GOD WE TRUST", 28, 18, "#e2c24a", OLDSERIF, "700", 1, x=170)
    k.serial(180, 104, 62, BLUE, chars="0000", sx=.62)
    for i, ch in enumerate("SA"):
        k.over(text(272, 70 + i * 26, ch, 26, BLUE, "700", SANS, sx=.8))
    k.tag("NORTH CAROLINA", 140, 24, RED, SANS, "900", 0.6)


@nc("First in Freedom")
def first_in_freedom(k):
    k.face = "#f7f8fb"
    k.add(path("M150 12 C170 2 196 0 206 6", "none", stroke="#c8a03a", sw=2.6), line(132, 30, 210, 4, "#8a6a2a", 1.4),
          rect(0, 118, 300, 3, "#3aa8d8"), rect(0, 142, 300, 3, "#3aa8d8"))
    k.add(text(112, 14, "May 20, 1775", 9, "#1f3a8a", "400", SERIF, style="italic"),
          text(194, 14, "April 12, 1776", 9, "#1f3a8a", "400", SERIF, style="italic"))
    k.head("FIRST IN FREEDOM", 32, 18, RED, OLDSERIF, "700", 1.4)
    k.serial(176, 104, 62, BLUE, chars=k.number(3, 3), sx=.62)
    k.tag("NORTH CAROLINA", 140, 24, RED, SANS, "900", 0.6)


@nc("Great Smoky Mountains")
def smokies(k):
    k.face = k.lin([(0, "#7ac4e8"), (.45, "#bfe0f2"), (.5, "#3a8a3a"), (1, "#2f6b2f")])
    k.add(mountains(70, "#4a9a4a", [(40, 24), (120, 30), (200, 18), (270, 28)]),
          rect(0, 70, 300, 80, "#2f7a2f"), g(sh.bear("#0e0e0e"), -6, 40, 1.15),
          rect(118, 42, 178, 78, "#ffffff", rx=8, opacity=.95), rect(0, 118, 300, 32, "#1f4a8a"))
    k.head("Friends of the Smokies", 30, 20, "#141414", OLDSERIF, "700", 0.2, x=180)
    k.serial(190, 106, 62, BLUE, chars="0000", sx=.62)
    for i, ch in enumerate("SM"):
        k.over(text(276, 70 + i * 26, ch, 26, BLUE, "700", SANS, sx=.8))
    k.tag("NORTH CAROLINA", 142, 24, "#ffffff", SANS, "900", 0.6)


@nc("Blue Ridge Parkway")
def blue_ridge(k):
    k.face = k.lin([(0, "#f2b63a"), (.5, "#f7d27a"), (1, "#e89a2a")])
    k.add(mountains(118, "#3a5a9a", [(20, 30), (80, 46), (140, 26)], .9), mountains(126, "#2a4a7a", [(30, 20), (90, 30), (150, 14)]),
          pine(40, 112, 54, "#3a5a2a"), rect(118, 42, 178, 78, "#ffffff", rx=8, opacity=.95), rect(0, 118, 300, 32, "#3a6a3a"))
    k.add(text(48, 70, "Blue Ridge", 13, "#7a5a3a", "400", SCRIPT, style="italic"),
          text(52, 86, "Parkway", 13, "#7a5a3a", "400", SCRIPT, style="italic"))
    k.head("SHARE THE JOURNEY", 30, 17, "#2a2a2a", CONDENSED, "700", 1, x=150)
    k.serial(190, 106, 62, BLUE, chars="0000", sx=.62)
    for i, ch in enumerate("BP"):
        k.over(text(276, 70 + i * 26, ch, 26, BLUE, "700", SANS, sx=.8))
    k.tag("NORTH CAROLINA", 142, 24, "#ffffff", SANS, "900", 0.6)


@nc("Carolina Panthers")
def panthers(k):
    k.face = "#f7f8fb"
    k.add(rect(0, 0, 300, 38, "#1d8cd8"), rect(0, 116, 300, 34, "#101820"),
          path("M14 92 C20 66 44 52 70 54 C82 56 88 64 84 74 L74 72 C70 80 60 84 50 84 C40 90 28 96 14 92 Z", "#101820"),
          path("M66 60 C74 60 80 64 80 70", "none", stroke="#1d8cd8", sw=2.4), circle(70, 64, 2, "#1d8cd8"))
    k.head("KEEP POUNDING", 29, 22, "#ffffff", SANS, "900", 1, "italic")
    k.serial(176, 104, 62, "#141414", chars="0000", sx=.62)
    for i, ch in enumerate("CP"):
        k.over(text(268, 70 + i * 26, ch, 26, "#141414", "700", SANS, sx=.8))
    k.tag("NORTH CAROLINA", 141, 24, "#ffffff", SANS, "900", 0.6)


@nc("NC State")
def nc_state(k):
    flight_base(k, "S0000", serial_x=196)
    k.add(rect(12, 46, 72, 68, "#cc0000", rx=6), text(48, 98, "NC", 34, "#ffffff", "900", BLOCK, stroke="#141414", sw=1.4))


@nc("UNC")
def unc(k):
    flight_base(k, "U0000", serial_x=196)
    k.add(text(48, 100, "NC", 50, "#7bafd4", "900", BLOCK, stroke="#13294b", sw=1.6))


@nc("Duke")
def duke(k):
    flight_base(k, "D0000", serial_x=196)
    k.add(text(46, 64, "Duke", 14, "#012169", "700", OLDSERIF),
          path("M30 70 L62 70 L62 100 C62 106 52 112 46 114 C40 112 30 106 30 100 Z", "#012169"),
          text(46, 98, "D", 22, "#ffffff", "700", OLDSERIF))


@nc("East Carolina")
def east_carolina(k):
    flight_base(k, "E0000", serial_x=196)
    k.add(g(pirate_skull("#592a8a"), 8, 46, 1.35), text(28, 60, "ECU", 11, "#f2b62a", "900", SANS))


@nc("App State")
def app_state(k):
    flight_base(k, "A0000", serial_x=196)
    k.add(text(46, 98, "A", 58, "#f2c230", "900", BLOCK, stroke="#141414", sw=2),
          text(46, 112, "APPALACHIAN", 9, "#141414", "800", SANS))


@nc("Animal Lovers")
def animal_lovers(k):
    flight_base(k, suffix="IC")
    k.add(rect(12, 44, 76, 64, "#4a8fd0"), g(curled_cat(), 16, 44, 1.0))
    k.over(text(40, 120, "I Care", 13, "#1a3a6a", "800", SANS))


@nc("Save the Sea Turtles")
def sea_turtles(k):
    flight_base(k, suffix="ST")
    k.add(g(sea_turtle(), 6, 40, 1.0))
    k.over(text(52, 120, "Save the sea turtles!", 8, "#141414", "800", SANS, style="italic"))


@nc("Wildlife Resources")
def wildlife_resources(k):
    flight_base(k, suffix="WC")
    k.add(g(tree_frog(), 22, 42, 1.05))
    k.over(text(44, 122, "Wildlife", 22, "#141414", "700", BRUSH, style="italic", stroke="#ffffff", sw=3))


@nc("Breast Cancer Awareness")
def breast_cancer(k):
    flight_base(k, suffix="BC")
    k.add(path("M44 94 C36 80 36 64 46 56 C56 64 56 80 48 94 M40 80 L32 104 M50 80 L60 104", "none", stroke="#e86aa0", sw=7, cap="round"))
    k.add(text(46, 56, "EARLY DETECTION", 7, "#141414", "900", SANS), text(46, 116, "SAVES LIVES", 7, "#141414", "900", SANS))


@nc("Carolina Hurricanes")
def hurricanes(k):
    flight_base(k, suffix="CH")
    k.add(g(storm_flag(), 4, 52, 1.0))


@nc("Charlotte Hornets")
def hornets(k):
    flight_base(k, suffix="BZ")
    k.add(g(hornet(), 10, 50, 1.25), text(46, 58, "CHARLOTTE", 8, "#1d8cab", "900", SANS), text(46, 118, "HORNETS", 8, "#1d8cab", "900", SANS))


@nc("Kids First")
def kids_first(k):
    flight_base(k, suffix="KF")
    k.add(g(hand(RED), 14, 50, 1.1, rotate=-12), g(hand("#1f6fd0"), 44, 56, 1.0, rotate=10),
          text(36, 100, "Kids", 15, RED, "400", BRUSH), text(52, 114, "First", 14, "#1f6fd0", "400", BRUSH))


@nc("Friends of the Appalachian Trail")
def appalachian_trail(k):
    k.face = k.lin([(0, "#8acaf0"), (.5, "#d8eef8"), (1, "#f2f8f0")])
    k.add(mountains(118, "#2a6a3a", [(20, 30), (70, 46), (110, 26)]),
          circle(34, 76, 22, "#ffffff", stroke="#2a7a3a", sw=3),
          poly([(34, 58), (22, 90), (28, 90), (34, 76), (40, 90), (46, 90)], "#2a7a3a"),
          g(sh.hiker("#141414"), 58, 52, 1.0), rect(118, 42, 178, 78, "#ffffff", rx=8, opacity=.95),
          rect(0, 118, 300, 32, "#1f7a4a"))
    k.head("www.AppalachianTrail.org", 30, 15, "#141414", OLDSERIF, "700", 0.2)
    k.serial(190, 106, 62, "#141414", chars="0000", sx=.62)
    for i, ch in enumerate("AT"):
        k.over(text(276, 70 + i * 26, ch, 26, "#141414", "700", SANS, sx=.8))
    k.tag("NORTH CAROLINA", 142, 24, "#ffffff", SANS, "900", 0.6)
