"""North Carolina specialty plates, drawn against NCDMV's Special
Registration Plate Guidebook (4th ed., March 2025). Most NC specialty plates
put a sponsor's picture on one of three shared bases, usually First in
Flight: red "First in Flight" over a faint Wright Flyer, a blue serial, a
red NORTH CAROLINA along the bottom over blue sea grass. The plate's two
suffix letters stack at the right."""

import math

from kit import (BLOCK, BRUSH, CONDENSED, OLDSERIF, SANS, SCRIPT, SERIF, circle, drawn, ellipse, g, line,
                 path, pine, poly, rect, star, text)
import shapes as sh

NC = "North Carolina"
RED = "#d8282a"
BLUE = "#1f3aa8"


def nc(design):
    return drawn(NC, design)


def flyer(c="#8fb6e2"):
    """The 1903 Wright Flyer, big and pale behind the slogan and serial: two
    long wings seen from slightly below, struts between them, the canard
    out front and the twin rudders at the back."""
    def wing(y0, y1, off):
        return poly([(118 + off, y0), (262 + off, y0 - 12), (266 + off, y0 - 6), (122 + off, y1)], c, .55)
    out = wing(34, 40, 0) + wing(58, 64, 10)
    for i in range(8):
        x = 126 + i * 18
        out += line(x, 39 - i * 1.5, x + 9, 60 - i * 1.5, c, 1.6, .8)
    out += poly([(92, 46), (116, 42), (118, 46), (94, 50)], c, .6)
    out += line(94, 48, 124, 50, c, 1.4, .8) + line(260, 22, 288, 30, c, 1.4, .8)
    out += rect(286, 20, 4, 18, c, opacity=.6) + rect(280, 22, 4, 18, c, opacity=.6)
    return out


def sea_grass(k, top=104):
    """Pale blue wash and spray along the bottom, with blue sea grass rising
    into the serial, the way the First in Flight base is printed."""
    k.add(path(f"M0 {top + 14} C40 {top + 4} 90 {top + 18} 150 {top + 8} C200 0 250 {top + 16} 300 {top + 6} "
               f"L300 150 L0 150 Z", k.lin([(0, "#e4eefa"), (1, "#a9c6ea")])))
    for i in range(60):
        x = i * 5.1 + (i * 37) % 4
        h = 22 + (i * 13) % 26
        lean = ((i * 7) % 9) - 4
        k.add(path(f"M{x:.1f} 150 Q{x + lean:.1f} {150 - h * .6:.1f} {x + lean * 2:.1f} {150 - h}", "none",
                   stroke="#3d6fc0" if i % 3 else "#6d97d8", sw=1.2, opacity=.75))
    k.add(path(f"M0 {top + 26} C60 {top + 18} 120 {top + 30} 180 {top + 22} C230 {top + 16} 270 {top + 26} 300 {top + 20}",
               "none", stroke="#ffffff", sw=3, opacity=.8))


def flight_base(k, chars="0000", suffix=None, serial_x=None):
    """The First in Flight base, with the serial; the picture goes on top."""
    k.face = "#fbfcfe"
    k.add(flyer())
    sea_grass(k)
    k.head("First in Flight", 30, 21, RED, SANS, "700", 0.8, x=150, stroke="#ffffff", sw=1.4)
    sx = serial_x or (188 if suffix else 198)
    # NC dies are hollow: a blue outline around white
    k.serial(sx, 113, 80, "#ffffff", chars=chars, sx=.62, stroke=BLUE, sw=7.5)
    if suffix:
        for i, ch in enumerate(suffix):
            k.over(text(274 / .8, 76 + i * 38 * .92, ch, 38, "#1a3a6a", "700", CONDENSED).join(
                ('<g transform="scale(.8 1)">', "</g>")))
    k.tag("NORTH CAROLINA", 140, 26, RED, SANS, "900", 0.4, stroke="#ffffff", sw=2.4, fit=236)


# ------------------------------------------------------------------ marks
# Generic stand-ins for logos, in each school's or club's colours.

def block_letters(body, fill, edge, size=40, x=46, y=94):
    return text(x, y, body, size, fill, "900", BLOCK, stroke=edge, sw=2)


def pirate_skull(hat="#5a2a8a", bone="#ffffff"):
    """Skull in a pirate hat over crossbones, 56x56 (generic)."""
    return (g(sh.skull(bone, "#141414"), 4, 10, .96) + path("M6 16 C14 0 42 0 50 16 Z", hat) + rect(6, 14, 44, 4, "#e2b53a"))


def cat_and_dog():
    """An orange cat snuggled up on a brown dog, eyes shut and smiling, 64x56."""
    dog = (path("M4 56 C2 40 10 30 22 30 C34 30 40 40 44 50 L46 56 Z", "#8a5a2e") +
           path("M10 36 C4 34 0 40 4 46 C8 44 10 40 10 36 Z", "#6a4220") + circle(14, 44, 1.6, "#141414"))
    cat = (path("M22 48 C14 40 16 22 30 16 C40 12 52 16 56 28 C60 40 54 50 42 52 C34 54 26 52 22 48 Z", "#f0a43a",
                stroke="#a8641e", sw=1.4) +
           poly([(30, 18), (32, 4), (42, 14)], "#f0a43a", stroke="#a8641e", sw=1.4) +
           poly([(48, 16), (58, 6), (56, 24)], "#f0a43a", stroke="#a8641e", sw=1.4) +
           path("M34 26 C36 23 40 23 41 26 M46 26 C48 23 52 23 53 26", "none", stroke="#5a3010", sw=1.8, cap="round") +
           path("M40 33 C43 37 48 37 50 33", "none", stroke="#5a3010", sw=1.8, cap="round") +
           path("M54 44 C62 46 64 36 58 32", "none", stroke="#f0a43a", sw=4, cap="round"))
    return dog + cat


def sea_turtle(c="#3cc4b4", scute="#25998b", skin="#5fd2c4"):
    """Green sea turtle swimming right, seen from above, 110x76."""
    shell = "M26 38 C26 20 46 10 64 12 C82 14 94 26 94 40 C94 54 80 64 62 64 C42 64 26 56 26 38 Z"
    scutes = (path("M48 22 L62 18 L76 22 L78 36 L64 42 L48 36 Z", "none", stroke=scute, sw=1.6) +
              path("M48 36 L40 44 L44 56 M64 42 L64 60 M78 36 L86 46 L82 56 M48 22 L36 26 M76 22 L88 28", "none",
                   stroke=scute, sw=1.6))
    return (path("M62 22 C78 2 98 -4 108 0 C102 10 86 20 72 28 Z", skin) +
            path("M60 58 C76 70 92 76 100 74 C94 66 82 58 70 52 Z", skin) +
            path("M34 26 C24 16 12 12 6 14 C12 22 20 28 30 32 Z", skin) +
            path("M32 50 C22 60 12 64 6 62 C12 54 20 48 30 46 Z", skin) +
            path(shell, c) + scutes +
            path("M92 32 C100 26 108 28 110 36 C108 44 100 46 92 42 Z", skin) + circle(103, 33, 1.6, "#123"))


def tree_frog(c="#62b83c", dark="#3d8a2a", belly="#efe2a0", leg="#b8823e", eye="#a86a1e"):
    """Tree frog sitting up on its haunches, facing right, 74x62."""
    return (path("M10 58 C4 50 6 38 16 32 C22 20 34 12 48 12 C60 12 70 20 70 30 C70 40 62 46 52 48 L40 58 Z", c) +
            path("M22 36 C30 30 40 30 48 34", "none", stroke=dark, sw=2, opacity=.6) +
            path("M42 40 C50 46 58 46 64 40 C60 50 50 54 42 52 Z", belly) +
            path("M8 58 C0 52 2 40 12 40 C22 40 26 50 24 58 Z", c, stroke=dark, sw=1.2) +
            path("M4 60 L22 60", "none", stroke=leg, sw=4, cap="round") +
            path("M52 48 C54 56 58 60 64 60", "none", stroke=leg, sw=4, cap="round") +
            circle(52, 16, 9, c) + circle(53, 16, 6.5, eye) + ellipse(53, 16, 2.2, 5, "#141414") +
            circle(51, 14, 1.2, "#ffffff") + path("M66 30 C68 32 70 32 72 30", "none", stroke="#141414", sw=1.4))


def storm_flag(red="#cc0000"):
    """Hurricane-warning swirl: a red spiral with a thin white edge around a
    black eye, inside a tilted black oval, 92x56 (generic)."""
    body = (ellipse(46, 28, 45, 26, "#141414") + ellipse(46, 28, 40, 21, red) +
            path("M10 30 C14 14 54 6 78 18 C60 12 30 16 22 28 C16 38 32 46 50 42 C34 50 12 46 10 30 Z", "#ffffff") +
            path("M14 30 C18 18 52 12 70 20 C54 16 32 20 26 30 C22 38 34 44 46 42 C32 46 16 42 14 30 Z", "#141414") +
            path("M82 26 C80 40 50 48 30 42 C46 44 64 40 70 30 C74 22 64 16 52 16 C64 12 82 14 82 26 Z", "#ffffff") +
            ellipse(48, 28, 9, 6, "#141414"))
    return f'<g transform="rotate(-10 46 28)">{body}</g>'


def hornet(c="#1d8cab", purple="#4a2a7a"):
    """A hornet in flight facing right, wings up, striped abdomen, 72x56
    (a generic insect, not the team mascot)."""
    stripes = "".join(f'<path d="M{x} 30 C{x - 3} 36 {x - 3} 44 {x} 50" fill="none" stroke="{purple}" stroke-width="4"/>'
                      for x in (16, 26, 36))
    return (ellipse(34, 14, 16, 8, "#dff0f6", .9, rotate=-28) + ellipse(46, 12, 14, 7, "#dff0f6", .9, rotate=-8) +
            path("M6 40 C6 30 20 26 40 30 C44 36 44 44 40 50 C22 54 6 50 6 40 Z", c) + stripes +
            poly([(6, 40), (-4, 42), (6, 44)], purple) +
            ellipse(50, 38, 10, 9, purple) + circle(64, 34, 8, c) + circle(67, 32, 2.6, "#ffffff") + circle(68, 32, 1.4, "#141414") +
            path("M66 26 C70 18 74 16 76 18 M62 26 C62 18 64 14 68 14", "none", stroke=purple, sw=1.6) +
            path("M48 46 L44 56 M54 46 L56 56", "none", stroke=purple, sw=2))


def hand(c):
    """A child's open handprint, fingers spread, 40x46."""
    palm = "M8 44 C2 38 2 26 8 22 L26 20 C34 22 38 30 36 40 C34 46 20 48 8 44 Z"
    fingers = ((6, 22, -26, 16), (13, 18, -10, 20), (21, 17, 4, 21), (29, 20, 18, 18), (35, 30, 52, 13))
    out = path(palm, c)
    for x, y, a, ln in fingers:
        r = math.radians(a - 90)
        out += line(x, y, x + ln * math.cos(r), y + ln * math.sin(r), c, 6.4)
    return out


# ------------------------------------------------------------------ plates

@nc("In God We Trust")
def in_god_we_trust(k):
    k.face = "#eef0f4"
    k.add(path("M0 0 L170 0 C150 20 160 40 120 58 L0 70 Z", "#25357a"),
          "".join(star(14 + (i % 4) * 22 + (i // 4) % 2 * 11, 10 + (i // 4) * 16, 5, "#ffffff", opacity=.9) for i in range(10)),
          "".join(path(f"M120 {4 + i * 10} C180 {-4 + i * 10} 240 {12 + i * 10} 300 {2 + i * 10}", "none",
                       stroke=RED if i % 2 == 0 else "#ffffff", sw=6, opacity=.85) for i in range(5)),
          rect(118, 42, 166, 80, "#ffffff", rx=10, opacity=.96),
          g(sh.eagle_head("#25357a", "#f4f2ec", "#f2c230"), 116, 34, -1.5, 1.5))
    k.head("IN GOD WE TRUST", 28, 17, "#e2c24a", OLDSERIF, "700", 1, x=166)
    k.serial(186, 110, 74, "#ffffff", chars="0000", sx=.6, stroke=BLUE, sw=7)
    for i, ch in enumerate("SA"):
        k.over(text(272, 70 + i * 30, ch, 30, BLUE, "700", CONDENSED, sx=.8))
    k.tag("NORTH CAROLINA", 141, 24, RED, SANS, "900", 0.6)


@nc("First in Freedom")
def first_in_freedom(k):
    k.face = "#fbfcfe"
    k.add(path("M118 38 C150 26 190 14 222 6 C206 18 172 30 126 40 Z", "#d8b45a"),
          path("M126 40 C160 28 196 14 222 6", "none", stroke="#8a6a2a", sw=1),
          "".join(line(140 + i * 9, 35 - i * 3, 146 + i * 9, 27 - i * 3, "#b8923a", .8) for i in range(9)),
          rect(0, 116, 300, 4, "#7ac8ea"), rect(0, 144, 300, 4, "#7ac8ea"))
    k.add(text(112, 14, "May 20, 1775", 10, "#1f3a8a", "400", SERIF, style="italic"),
          text(196, 14, "April 12, 1776", 10, "#1f3a8a", "400", SERIF, style="italic"))
    k.head("FIRST IN FREEDOM", 34, 19, RED, OLDSERIF, "700", 1.6)
    k.serial(176, 108, 70, "#ffffff", chars=k.number(3, 3), sx=.58, stroke=BLUE, sw=7)
    k.tag("NORTH CAROLINA", 140, 24, RED, SANS, "900", 0.6)


@nc("Great Smoky Mountains")
def smokies(k):
    k.face = k.lin([(0, "#5cb8e6"), (.4, "#a8daf2"), (.42, "#4f9a3a"), (1, "#2f7a2a")])
    k.add(path("M0 62 C60 40 120 56 180 46 C230 38 270 50 300 44 L300 150 L0 150 Z", "#3f8f34"),
          path("M0 118 L0 80 C4 66 14 58 26 56 L28 48 C30 42 38 42 40 48 C48 47 56 50 62 56 C70 60 80 64 92 70 "
               "C97 74 95 81 88 83 C80 85 72 83 68 85 C78 94 86 106 88 118 Z", "#0d0d0d"),
          circle(66, 62, 1.6, "#3f8f34"),
          rect(118, 42, 172, 78, "#f4f4ee", rx=10), rect(0, 118, 300, 32, "#1f3f86"))
    k.head("Friends of the Smokies", 30, 19, "#141414", OLDSERIF, "700", 0.2, x=180)
    k.serial(194, 110, 74, "#ffffff", chars="0000", sx=.6, stroke=BLUE, sw=7)
    for i, ch in enumerate("SM"):
        k.over(text(276, 70 + i * 30, ch, 30, BLUE, "700", CONDENSED, sx=.8))
    k.tag("NORTH CAROLINA", 143, 24, "#b8d4f2", SANS, "900", 0.6)


@nc("Blue Ridge Parkway")
def blue_ridge(k):
    k.face = k.lin([(0, "#f2b23a"), (.6, "#f6c862"), (1, "#eaa43a")])
    k.add(path("M0 118 L0 96 C20 84 44 78 70 88 C88 80 104 84 120 92 L120 118 Z", "#2a3f8a"),
          path("M0 118 L0 104 C30 96 60 100 90 106 L120 110 L120 118 Z", "#1f2f6a"),
          line(32, 118, 30, 30, "#4a2e18", 3.4),
          "".join(path(f"M31 {36 + i * 10} C{31 + d * 6} {32 + i * 10} {31 + d * (12 + i * 2)} {34 + i * 10} {31 + d * (16 + i * 2)} {40 + i * 10} "
                       f"C{31 + d * (10 + i)} {42 + i * 10} {31 + d * 4} {42 + i * 10} 31 {40 + i * 10} Z", "#4a2e18")
                  for i, d in enumerate((-1, 1, -1, 1, -1, 1, -1, 1))),
          rect(118, 42, 172, 78, "#f7f7f2", rx=10), rect(0, 118, 300, 32, "#2f5a34"))
    k.add(text(76, 64, "Blue Ridge", 13, "#6a5a2a", "400", SCRIPT, style="italic"),
          text(78, 80, "Parkway", 13, "#6a5a2a", "400", SCRIPT, style="italic"),
          text(78, 88, "FOUNDATION", 4.5, "#6a5a2a", "700", SANS))
    k.head("SHARE THE JOURNEY", 30, 17, "#2a2a2a", CONDENSED, "700", 1.2, x=150)
    k.serial(194, 110, 74, "#ffffff", chars="0000", sx=.6, stroke=BLUE, sw=7)
    for i, ch in enumerate("BP"):
        k.over(text(276, 70 + i * 30, ch, 30, BLUE, "700", CONDENSED, sx=.8))
    k.tag("NORTH CAROLINA", 143, 24, "#cfe0ce", SANS, "900", 0.6)


@nc("Carolina Panthers")
def panthers(k):
    k.face = "#ffffff"
    k.add(rect(0, 0, 300, 36, k.lin([(0, "#1d8cd8"), (1, "#3aa8e8")])), rect(0, 116, 300, 34, "#101820"),
          # a generic prowling big cat, not the team's head mark
          path("M8 100 C12 86 26 80 44 82 L70 80 C78 74 88 72 94 78 L100 76 L98 82 C102 86 100 92 94 92 "
               "L88 94 C86 100 88 106 92 110 L84 110 L78 98 L54 98 L48 110 L40 110 L42 98 C30 98 24 104 18 110 "
               "L10 110 C14 104 18 98 14 94 C10 96 6 100 8 100 Z", "#101820"),
          path("M14 94 C4 92 0 84 4 78", "none", stroke="#101820", sw=3, cap="round"), circle(92, 81, 1.4, "#1d8cd8"))
    k.layers[-3:] = [g("".join(k.layers[-3:]), 2, -14, 1.12)]
    k.head("•KEEP POUNDING•", 28, 21, "#ffffff", SANS, "900", 1, "italic")
    k.serial(186, 106, 70, "#141414", chars="0000", sx=.58)
    for i, ch in enumerate("CP"):
        k.over(text(272, 68 + i * 30, ch, 30, "#141414", "700", CONDENSED, sx=.8))
    k.tag("NORTH CAROLINA", 142, 25, "#ffffff", SANS, "900", 0.6)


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
    k.add(rect(10, 44, 76, 62, "#4a8fd0"), g(cat_and_dog(), 16, 46, 1.02))
    k.over(text(36, 118, "I Care", 13, "#1a3a6a", "800", SANS, stroke="#ffffff", sw=2.4))


@nc("Save the Sea Turtles")
def sea_turtles(k):
    flight_base(k, suffix="ST")
    k.add(g(sea_turtle(), 2, 42, .96))
    k.over(text(52, 120, "Save the sea turtles!", 8, "#141414", "800", SANS, style="italic", stroke="#ffffff", sw=2))


@nc("Wildlife Resources")
def wildlife_resources(k):
    flight_base(k, suffix="WC")
    k.add(g(tree_frog(), 20, 46, 1.05))
    k.over(text(42, 122, "Wildlife", 24, "#141414", "700", BRUSH, style="italic", stroke="#ffffff", sw=3))


@nc("Breast Cancer Awareness")
def breast_cancer(k):
    flight_base(k, suffix="BC")
    top, bot = k.id("arc-top"), k.id("arc-bot")
    k.defs.append(f'<path id="{top}" d="M12 82 A34 34 0 0 1 80 82"/><path id="{bot}" d="M10 78 A36 36 0 0 0 82 78"/>')
    k.add(path("M46 58 C38 58 36 68 40 76 L30 106 L38 108 L46 86 L54 108 L62 106 L52 76 C56 68 54 58 46 58 Z "
               "M46 64 C49 64 50 70 48 74 L46 78 L44 74 C42 70 43 64 46 64 Z", "#f08ab4", stroke="#d8609a", sw=1),
          f'<text font-family="{SANS}" font-size="9.5" font-weight="900" fill="#141414" letter-spacing="1">'
          f'<textPath href="#{top}" startOffset="50%" text-anchor="middle">EARLY DETECTION</textPath></text>',
          f'<text font-family="{SANS}" font-size="9.5" font-weight="900" fill="#141414" letter-spacing="1">'
          f'<textPath href="#{bot}" startOffset="50%" text-anchor="middle">SAVES LIVES</textPath></text>')


@nc("Carolina Hurricanes")
def hurricanes(k):
    flight_base(k, suffix="CH")
    k.add(g(storm_flag(), 4, 52, 1.0))


@nc("Charlotte Hornets")
def hornets(k):
    flight_base(k, suffix="BZ")
    k.add(g(hornet(), 8, 52, 1.12), text(46, 58, "CHARLOTTE", 8, "#1d8cab", "900", SANS), text(46, 118, "HORNETS", 8, "#1d8cab", "900", SANS))


@nc("Kids First")
def kids_first(k):
    flight_base(k, suffix="KF")
    k.add(g(hand(RED), 8, 48, 1.05, rotate=-12), g(hand("#1f6fd0"), 46, 54, .95, rotate=14))
    k.over(text(32, 106, "Kids", 16, RED, "800", SANS), text(48, 122, "First", 15, "#1f6fd0", "800", SANS))


@nc("Friends of the Appalachian Trail")
def appalachian_trail(k):
    k.face = k.lin([(0, "#7cc4ec"), (.5, "#c8e6f6"), (1, "#eef6fb")])
    k.add(path("M0 118 L0 108 C20 106 40 104 56 100 C66 98 74 96 84 96 C92 96 100 100 108 104 L118 108 L118 118 Z", "#141414"),
          "".join(pine(x, 120, 20 + (x * 7) % 16, "#141414") for x in range(0, 118, 7)),
          g(sh.hiker("#141414"), 70, 44, .86),
          circle(32, 62, 18, "#ffffff", stroke="#2a7a3a", sw=3),
          poly([(32, 48), (22, 74), (27, 74), (32, 62), (37, 74), (42, 74)], "#2a7a3a"),
          rect(118, 42, 172, 76, "#fafafa", rx=10), rect(0, 118, 300, 32, "#1f8a4a"))
    k.head("www.AppalachianTrail.org", 30, 15, "#141414", OLDSERIF, "700", 0.2, x=170)
    k.serial(194, 108, 72, "#141414", chars="0000", sx=.58)
    for i, ch in enumerate("AT"):
        k.over(text(276, 68 + i * 30, ch, 30, "#141414", "700", CONDENSED, sx=.8))
    k.tag("NORTH CAROLINA", 143, 24, "#ffffff", SANS, "900", 0.6)
