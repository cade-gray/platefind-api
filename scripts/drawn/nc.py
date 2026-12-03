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
    k.serial(sx, 110, 74, BLUE, chars=chars, sx=.6)
    if suffix:
        for i, ch in enumerate(suffix):
            k.over(text(272, 70 + i * 30, ch, 30, BLUE, "700", SANS, sx=.8))
    k.tag("NORTH CAROLINA", 140, 24, RED, SANS, "900", 0.6, stroke="#ffffff", sw=2.4)


# ------------------------------------------------------------------ marks
# Generic stand-ins for logos, in each school's or club's colours.

def block_letters(body, fill, edge, size=40, x=46, y=94):
    return text(x, y, body, size, fill, "900", BLOCK, stroke=edge, sw=2)


def pirate_skull(hat="#5a2a8a", bone="#ffffff"):
    """Skull in a pirate hat over crossbones, 56x56 (generic)."""
    return (g(sh.skull(bone, "#141414"), 4, 10, .96) + path("M6 16 C14 0 42 0 50 16 Z", hat) + rect(6, 14, 44, 4, "#e2b53a"))


def cat_face(c="#e8a040", edge="#8a5a2a"):
    """A smiling cat's face, 44x40."""
    return (poly([(6, 14), (10, 0), (20, 10)], c, stroke=edge, sw=1.2) + poly([(38, 14), (34, 0), (24, 10)], c, stroke=edge, sw=1.2) +
            ellipse(22, 24, 18, 15, c, ) + path("M12 22 C14 20 18 20 20 22 M24 22 C26 20 30 20 32 22", "none", stroke=edge, sw=1.6) +
            path("M18 30 C20 33 24 33 26 30", "none", stroke=edge, sw=1.6))


def sea_turtle(c="#2fbfb0"):
    """Swimming sea turtle seen from above, facing left, 70x50."""
    return (ellipse(38, 26, 20, 15, c) + circle(14, 24, 7, c) + ellipse(30, 8, 14, 5, c, rotate=-30) +
            ellipse(30, 44, 14, 5, c, rotate=30) + ellipse(58, 14, 9, 4, c, rotate=30) + ellipse(58, 38, 9, 4, c, rotate=-30) +
            path("M28 18 L48 18 M26 26 L52 26 M28 34 L48 34", "none", stroke="#ffffff", sw=1.2, opacity=.6))


def tree_frog(c="#4ab040", belly="#f2d27a"):
    """Tree frog on a branch, facing right, 60x50."""
    return (line(0, 46, 60, 40, "#6a4a2a", 4) + ellipse(30, 30, 18, 12, c) + circle(44, 18, 9, c) +
            circle(46, 14, 4, "#d8282a") + circle(47, 14, 1.8, "#141414") + ellipse(30, 36, 12, 5, belly) +
            "".join(circle(x, y, 3, "#f28a1e") for x, y in ((12, 44), (50, 40), (18, 26))))


def storm_flag(red="#cc0000"):
    """A storm-warning flag swirl, 70x40 (generic)."""
    return (ellipse(35, 20, 34, 16, "#141414") + ellipse(35, 20, 30, 13, red) +
            path("M8 20 C20 8 50 8 62 20 C50 14 20 14 8 20 Z", "#ffffff") + circle(42, 20, 5, "#141414"))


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
    k.add(rect(14, 48, 60, 56, "#3a8ad0", rx=3), g(cat_face(), 22, 54, 1.0), text(44, 116, "I Care", 11, "#1f3aa8", "800", SANS))


@nc("Save the Sea Turtles")
def sea_turtles(k):
    flight_base(k, suffix="ST")
    k.add(g(sea_turtle(), 2, 50, 1.25), text(46, 114, "Save the sea turtles!", 7.5, "#141414", "800", SANS))


@nc("Wildlife Resources")
def wildlife_resources(k):
    flight_base(k, suffix="WC")
    k.add(g(tree_frog(), 4, 44, 1.3), text(40, 110, "Wildlife", 16, "#141414", "400", SCRIPT, style="italic"))


@nc("Breast Cancer Awareness")
def breast_cancer(k):
    flight_base(k, suffix="BC")
    k.add(path("M44 94 C36 80 36 64 46 56 C56 64 56 80 48 94 M40 80 L32 104 M50 80 L60 104", "none", stroke="#e86aa0", sw=7, cap="round"))
    k.add(text(46, 56, "EARLY DETECTION", 7, "#141414", "900", SANS), text(46, 116, "SAVES LIVES", 7, "#141414", "900", SANS))


@nc("Carolina Hurricanes")
def hurricanes(k):
    flight_base(k, suffix="CH")
    k.add(g(storm_flag(), 4, 58, 1.25))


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
