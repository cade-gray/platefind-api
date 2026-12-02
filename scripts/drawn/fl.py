"""Florida specialty plates, drawn against the FLHSMV plate brochure
(flhsmv.gov/pdf/specialtyplates/tagbrochure.pdf). Florida's frame: FLORIDA
across the top, a big five- or six-character serial, often split around a
picture in the middle, and the plate's name along the bottom."""

import math

from kit import (BLOCK, BRUSH, CONDENSED, SANS, SCRIPT, SERIF, circle, drawn, ellipse, g, hills, line,
                 path, pine, poly, rect, star, text)
import shapes as sh

FL = "Florida"


def fl(design):
    return drawn(FL, design)


def decal(k, fill="#2a2a2a", ink="#d8d8d8"):
    """Florida's small DECAL box, top right."""
    k.add(rect(252, 12, 30, 14, fill, rx=2), text(267, 22, "DECAL", 6.5, ink, "700", SANS, ls=.4))


def holes(k, c="#ffffff", opacity=.85):
    """The four bolt slots Florida prints into its art."""
    for x, y in ((66, 18), (234, 18), (66, 136), (234, 136)):
        k.add(rect(x - 6, y - 2.5, 12, 5, c, rx=2.5, opacity=opacity))


def split(k, fill, left="SAM", right="PLE", y=108, size=64, stroke=None, sw=None, gap=48):
    """Florida's split serial: three characters, a picture, then three more."""
    k.over(text(150 - gap - 40, y, left, size * 1.16, fill, "700", SANS, sx=.66, stroke=stroke, sw=sw),
           text(150 + gap + 40, y, right, size * 1.16, fill, "700", SANS, sx=.66, stroke=stroke, sw=sw))


def surfer(c="#141414"):
    """Surfer carrying a board under one arm, 70x90."""
    return (ellipse(36, 34, 34, 11, c, rotate=-28) + circle(30, 8, 6, c) +
            path("M24 16 C30 14 36 16 36 24 L38 50 L34 88 L28 88 L28 60 L24 88 L18 88 L20 50 Z", c))


def hatchling(c="#4a4030", dark="#2a2418"):
    """Sea turtle hatchling seen from above, heading up, 50x56."""
    return (ellipse(25, 32, 13, 16, c) + circle(25, 12, 6, c) +
            path("M14 24 C4 18 0 22 2 28 C8 28 12 28 14 30 Z M36 24 C46 18 50 22 48 28 C42 28 38 28 36 30 Z", c) +
            path("M16 44 C10 50 10 54 14 54 C16 50 18 48 18 46 Z M34 44 C40 50 40 54 36 54 C34 50 32 48 32 46 Z",
                 c) + "".join(ellipse(25 + dx, 32 + dy, 4, 4.5, dark, .5) for dx, dy in ((0, -6), (-6, 2), (6, 2), (0, 9))))


def gator_head(c="#f28a1e", skin="#2f8a3a", eye="#ffffff"):
    """An alligator's head in profile facing right, 110x50 (not a school mark)."""
    return (path("M4 26 C10 10 40 6 60 12 L106 20 C110 22 110 30 104 32 L60 38 C40 46 12 44 4 26 Z", c) +
            path("M10 26 C16 14 40 12 58 16 L102 23 C104 25 104 28 100 29 L58 34 C40 40 16 38 10 26 Z", skin) +
            "".join(poly([(64 + i * 8, 23), (68 + i * 8, 29), (72 + i * 8, 23)], "#ffffff") for i in range(5)) +
            "".join(poly([(64 + i * 8, 34), (68 + i * 8, 28), (72 + i * 8, 34)], "#ffffff") for i in range(5)) +
            ellipse(40, 16, 7, 5, eye) + circle(41, 16, 2.4, "#141414"))


def castle(c="#56b0e8"):
    """Fairytale castle silhouette with spires, 80x110."""
    out = rect(10, 60, 60, 50, c) + rect(26, 30, 28, 40, c) + poly([(24, 32), (40, 0), (56, 32)], c)
    for x, w, top in ((6, 12, 40), (62, 12, 40), (18, 10, 24), (52, 10, 24)):
        out += rect(x, top + 10, w, 70, c) + poly([(x - 2, top + 12), (x + w / 2, top - 16), (x + w + 2, top + 12)], c)
    return out


def manatee(c="#a9b3bd", dark="#6d7b86"):
    """Manatee seen from above, head up, 70x110."""
    return (path("M35 4 C48 4 54 16 54 30 C56 56 54 80 46 94 C56 98 60 106 56 110 C46 108 40 104 35 100 "
                 "C30 104 24 108 14 110 C10 106 14 98 24 94 C16 80 14 56 16 30 C16 16 22 4 35 4 Z", c,
                 stroke=dark, sw=1.4) +
            ellipse(14, 40, 4, 12, c, rotate=30) + ellipse(56, 40, 4, 12, c, rotate=-30) +
            circle(29, 14, 1.6, dark) + circle(41, 14, 1.6, dark))


def bear_cub(c="#141414"):
    """Black bear standing four-square, facing right, 90x56."""
    return sh.bear(c)


def seal(c, ring, text_c="#ffffff"):
    """A generic round service seal, 52x52 (not the official seal)."""
    return (circle(26, 26, 25, ring) + circle(26, 26, 20, c) + circle(26, 26, 13, "none", stroke=ring, sw=1.4) +
            star(26, 26, 9, ring))


def eagle_globe_anchor(gold="#d9a72a"):
    """Generic eagle over a globe and fouled anchor, 70x80 (not the emblem)."""
    return (path("M10 18 C20 6 30 10 35 16 C40 10 50 6 60 18 C50 16 42 20 35 26 C28 20 20 16 10 18 Z", gold) +
            circle(35, 46, 20, "none", stroke=gold, sw=3) + path("M15 46 L55 46 M35 26 L35 66 M20 34 C30 40 40 40 50 34 "
                                                                  "M20 58 C30 52 40 52 50 58", "none", stroke=gold, sw=1.6) +
            path("M35 22 L35 78 M24 70 C28 78 42 78 46 70 M28 30 L42 30", "none", stroke="#141414", sw=3))


def flame_ball():
    """A basketball trailing flame, 70x70 (generic, not a team mark)."""
    return (path("M20 66 C4 50 12 24 30 14 C26 30 36 32 40 20 C44 34 58 36 54 50 C52 60 40 70 20 66 Z", "#e8322a") +
            path("M24 60 C16 48 22 34 32 28 C32 38 40 40 42 32 C46 42 50 48 46 56 C42 62 32 64 24 60 Z", "#f28a1e") +
            g(sh.basketball("#f28a1e", "#141414"), 16, 34, .7) +
            ellipse(36, 30, 32, 8, "none") + path("M2 30 C10 22 62 22 70 30 C62 38 10 38 2 30 Z", "none",
                                                   stroke="#ffffff", sw=2.4))


def pirate_flag(red="#d50a0a", bone="#ffffff"):
    """A red flag on a sword with skull and crossbones, 80x70 (generic)."""
    return (path("M10 6 C30 0 50 14 74 6 C70 24 72 40 76 52 C54 58 32 46 12 54 Z", red) +
            g(sh.skull(bone, red), 26, 12, .62) + line(6, 2, 22, 70, "#b0b0b0", 3) +
            poly([(16, 52), (28, 50), (26, 56)], "#5a5a5a"))


def dolphin(c="#6d8fa8", belly="#dbe4ea"):
    """Bottlenose dolphin leaping, facing right, 100x50."""
    return (path("M4 40 C20 20 50 8 80 12 L96 6 L90 16 C94 18 98 22 98 26 L86 24 C70 32 50 40 30 42 L16 50 L18 42 Z",
                 c) + path("M30 40 C50 38 70 30 86 24 C70 32 50 40 30 42 Z", belly) +
            path("M48 12 L54 0 L60 12 Z", c) + circle(84, 17, 1.4, "#141414"))


def tortoise(c="#7a6a4a", dark="#4a3a2a"):
    """Gopher tortoise walking left, 80x40."""
    return (path("M14 30 C14 12 30 4 46 4 C62 4 74 14 74 30 Z", c) +
            "".join(path(f"M{x} 8 L{x - 4} 30", "none", stroke=dark, sw=1.2) for x in (30, 44, 58)) +
            path("M14 22 C6 20 0 24 2 28 C6 30 12 30 16 28 Z", c) + rect(20, 28, 8, 10, dark) + rect(58, 28, 8, 10, dark))


def coreopsis(cx, cy, r):
    return sh.sunflower(cx, cy, r, "#f2c230", "#8a3a1a")


def butterfly(c="#e8862a", dark="#1c1c1c"):
    """Monarch butterfly, 60x44."""
    wings = (path("M30 22 C20 0 0 2 4 16 C6 24 16 26 30 22 Z", c, stroke=dark, sw=1.6) +
             path("M30 22 C40 0 60 2 56 16 C54 24 44 26 30 22 Z", c, stroke=dark, sw=1.6) +
             path("M30 24 C18 26 8 36 14 42 C20 44 28 34 30 24 Z", c, stroke=dark, sw=1.6) +
             path("M30 24 C42 26 52 36 46 42 C40 44 32 34 30 24 Z", c, stroke=dark, sw=1.6))
    return wings + ellipse(30, 24, 2, 10, dark)


def palm(x, base, h, c="#2a3a2a"):
    out = path(f"M{x} {base} C{x + 4} {base - h * .5} {x + 2} {base - h * .8} {x + 6} {base - h}", "none",
               stroke=c, sw=3)
    tx, ty = x + 6, base - h
    for a in (-160, -120, -60, -20, 20):
        r = math.radians(a)
        out += path(f"M{tx} {ty} Q{tx + 14 * math.cos(r)} {ty + 14 * math.sin(r) - 6} {tx + 22 * math.cos(r)} "
                    f"{ty + 22 * math.sin(r) + 6}", "none", stroke=c, sw=3, cap="round")
    return out


# ------------------------------------------------------------------ plates

@fl("Endless Summer")
def endless_summer(k):
    k.face = k.lin([(0, "#f4b13a"), (.45, "#f6893a"), (.7, "#f9c25a"), (1, "#f39a2a")])
    k.add(circle(60, 74, 40, "#fbd56a", .85),
          "".join(rect(0, 104 + i * 6, 300, 2, "#ffd98a", opacity=.5) for i in range(6)),
          g(surfer("#141414"), 22, 40, 1.05))
    holes(k, "#ffffff", .7)
    decal(k, "#3a2a1a", "#f4d6a0")
    k.head("FLORIDA", 34, 26, "#2a2a2a", SANS, "700", 1.4)
    k.serial(196, 112, 68, "#141414", chars=k.number(2, 3), sx=.66)
    k.tag("ENDLESS SUMMER", 140, 17, "#4a3a2a", SANS, "700", 0.8, x=176)


@fl("Helping Sea Turtles Survive")
def sea_turtles(k):
    k.face = "#ede2c4"
    k.add(path("M0 0 L300 0 L300 34 C260 44 230 30 200 40 C170 50 140 34 110 42 C80 50 50 36 0 44 Z", "#64b4e6"),
          path("M0 44 C50 36 80 50 110 42 C140 34 170 50 200 40 C230 30 260 44 300 34", "none", stroke="#ffffff", sw=4),
          "".join(circle(130 + (i * 37) % 60, 100 + (i * 23) % 40, 1.4, "#6a5a3a", .6) for i in range(40)),
          g(hatchling(), 125, 58, 1.0))
    holes(k, "#d8cdb0", 1)
    decal(k)
    k.head("FLORIDA", 28, 20, "#1c3a5a", SANS, "700", 4)
    split(k, "#141414", y=112, size=60)
    k.tag("HELPING SEA TURTLES SURVIVE", 141, 8.5, "#3a3020", SERIF, "700", 0.8)


@fl("University of Florida")
def university_of_florida(k):
    k.face = "#1c2ba0"
    k.add(g(gator_head(), 6, 52, 1.0))
    holes(k, "#ffffff", .9)
    decal(k, "#e8e8e8", "#1c2ba0")
    k.head("FLORIDA", 33, 26, "#f2451e", SANS, "900", 0.6, "italic")
    k.serial(196, 110, 66, "#ffffff", chars=k.number(2, 3), sx=.66)


@fl("Miami Heat")
def miami_heat(k):
    k.face = "#0e0e0e"
    k.add(g(flame_ball(), 10, 46, 1.05))
    holes(k, "#ffffff", .9)
    decal(k, "#2a2a2a", "#888888")
    k.head("FLORIDA", 33, 26, "#e8329a", SANS, "700", 1.2)
    k.serial(196, 110, 66, "#ffffff", chars=k.number(2, 3), sx=.66)
    k.tag("KASEYA CENTER", 141, 14, "#e8329a", SANS, "600", 1.2)


@fl("Florida State University")
def florida_state(k):
    k.face = "#7a1420"
    k.add(circle(48, 76, 32, "#ffffff"), circle(48, 76, 28, "#7a1420"),
          line(10, 104, 92, 52, "#d4b87a", 3.4), poly([(88, 48), (102, 46), (92, 58)], "#d4b87a"),
          path("M20 92 C14 96 10 104 14 110 C20 104 24 100 26 94 Z", "#c8202e"),
          path("M26 88 C22 92 20 98 24 104 C28 98 30 94 30 90 Z", "#f2f2f2"))
    holes(k, "#ffffff", .9)
    decal(k, "#e8e8e8", "#7a1420")
    k.head("FLORIDA", 33, 26, "#d4b87a", SANS, "700", 1.2)
    k.serial(196, 110, 66, "#ffffff", chars=k.number(2, 3), sx=.66)
    k.tag("FLORIDA STATE UNIVERSITY", 140, 11, "#d4b87a", SANS, "600", 1)


@fl("Tampa Bay Buccaneers")
def buccaneers(k):
    k.face = k.lin([(0, "#2e2e2e"), (1, "#1a1a1a")])
    k.add(g(pirate_flag(), 8, 42, 1.0))
    holes(k, "#ffffff", .9)
    decal(k, "#e8e8e8", "#2a2a2a")
    k.head("FLORIDA", 33, 26, "#c8ccd0", SANS, "700", 1.2)
    k.serial(196, 110, 66, "#ffffff", chars=k.number(2, 3), sx=.66)


@fl("Walt Disney World")
def disney(k):
    k.face = k.lin([(0, "#1f4fb8"), (.5, "#2a8ad8"), (1, "#3ab0e8")], x2=1, y2=1)
    k.add(g(castle("#4ab4ee"), 4, 40, 1.0),
          "".join(star(x, y, r, "#ffffff", inner=.3, opacity=.9, points=4) for x, y, r in ((22, 30, 3), (100, 50, 2.4), (60, 24, 2))))
    holes(k, "#ffffff", .9)
    decal(k, "#e8e8e8", "#1f4fb8")
    k.head("FLORIDA", 33, 26, "#ffffff", SANS, "700", 1.2)
    k.serial(196, 110, 66, "#ffffff", chars=k.number(2, 3), sx=.66)
    k.tag("Walt Disney World", 142, 13, "#ffffff", SCRIPT, "400", 0.2, "italic", x=106)


@fl("Save the Manatee")
def save_the_manatee(k):
    k.face = k.lin([(0, "#f2e26a"), (.22, "#9ad0ea"), (.6, "#3f8ac8"), (1, "#7ac0e8")])
    k.add(palm(20, 40, 24, "#3a8a3a"), palm(250, 40, 26, "#3a8a3a"), rect(0, 34, 300, 6, "#2f6b3a", opacity=.6),
          "".join(path(f"M{x} 150 C{x - 4} 132 {x + 4} 124 {x} 112", "none", stroke="#3a8a4a", sw=2)
                  for x in (40, 48, 120, 128, 230, 240, 250)),
          g(manatee(), 115, 30, .95))
    holes(k, "#ffffff", .9)
    decal(k)
    k.head("FLORIDA", 28, 22, "#141414", SANS, "700", 1.4)
    split(k, "#141414", y=106, size=62)
    k.tag("Save the Manatee", 140, 15, "#141414", SANS, "700", 0.4)


@fl("Vets of the U.S. Armed Forces")
def vets(k):
    k.face = "#dfe6ee"
    for i in range(7):
        k.add(path(f"M120 {20 + i * 18} C180 {10 + i * 18} 240 {30 + i * 18} 300 {14 + i * 18}", "none",
                   stroke="#e88a8a", sw=8, opacity=.55))
    k.add(rect(0, 0, 120, 150, "#9fb3d1", opacity=.5),
          "".join(star(20 + (i % 3) * 36, 22 + (i // 3) * 30, 9, "#ffffff", opacity=.8) for i in range(12)))
    holes(k, "#ffffff", .9)
    decal(k)
    k.head("FLORIDA", 33, 26, "#2a2a2a", SANS, "700", 1.2)
    k.serial(150, 110, 66, "#141414", chars=k.number(2, 3), sx=.66)
    k.tag("VETERAN", 140, 17, "#2a2a2a", SANS, "700", 1.2)


@fl("Protect Wild Dolphins")
def dolphins(k):
    k.face = k.lin([(0, "#f7e23a"), (.35, "#f6b02a"), (.6, "#f2862a"), (.62, "#2a7ab8"), (1, "#1f5f9a")])
    k.add(circle(160, 92, 20, "#fbd25a"),
          "".join(rect(120 + (i % 2) * 10, 96 + i * 6, 70 - i * 8, 2, "#fbd25a", opacity=.6) for i in range(6)),
          g(dolphin("#8a949c", "#dfe4e8"), 4, 34, 1.15, rotate=-10), g(dolphin("#7a848c", "#dfe4e8"), 24, 78, .8, rotate=-4),
          rect(76, 122, 150, 20, "#f2f2e8", rx=3, opacity=.9))
    holes(k, "#ffffff", .9)
    decal(k)
    k.head("FLORIDA", 32, 26, "#141414", SANS, "700", 1.2)
    k.serial(200, 108, 64, "#141414", chars=k.number(2, 3), sx=.66)
    k.tag("Protect Wild Dolphins", 138, 15, "#141414", SERIF, "700", 0.2, "italic")


@fl("U.S. Marine Corps")
def marines(k):
    k.face = "#eef0f2"
    k.add(g(eagle_globe_anchor(), 12, 40, 1.05))
    holes(k, "#c8ccd0", 1)
    decal(k)
    k.head("FLORIDA", 30, 22, "#c8202e", SANS, "800", 3)
    k.serial(196, 108, 66, "#141414", chars=k.number(2, 3), sx=.66)
    k.tag("MARINE CORPS", 141, 20, "#c8202e", CONDENSED, "800", 0.4, sx=.9)


@fl("Gadsden Flag")
def gadsden(k):
    k.face = "#0e0e0e"
    k.add(rect(14, 48, 92, 66, "#f2d21e"), g(sh.snake("#2a3a10"), 24, 54, .95),
          text(60, 110, "DONT TREAD ON ME", 5.5, "#141414", "700", SERIF))
    holes(k, "#ffffff", .9)
    decal(k, "#e8e8e8", "#141414")
    k.head("FLORIDA", 33, 26, "#f2d21e", SANS, "700", 1.2)
    k.serial(200, 108, 64, "#ffffff", chars=k.number(2, 3), sx=.66)
    k.tag("DON'T TREAD ON ME", 141, 15, "#f2d21e", CONDENSED, "800", 0.4, sx=.9)


@fl("State Wildflower")
def state_wildflower(k):
    k.face = k.lin([(0, "#8acaf0"), (.5, "#d8eef8"), (1, "#f2f8f0")])
    k.add(ellipse(70, 40, 50, 12, "#ffffff", .8), ellipse(230, 50, 50, 12, "#ffffff", .8),
          "".join(path(f"M{x} 150 L{x + (x % 7) - 3} {120 - (x % 13)}", "none", stroke="#6ab04a", sw=1.6)
                  for x in range(0, 300, 6)),
          path("M150 150 C148 120 152 100 150 84", "none", stroke="#3a8a3a", sw=2.4),
          coreopsis(150, 82, 12), sh.flower_spray(146, 70, "#e86ab8", 3, 1), g(butterfly(), 130, 40, .8))
    holes(k, "#ffffff", .9)
    decal(k)
    k.head("FLORIDA", 28, 22, "#2a2a2a", SANS, "700", 2)
    split(k, "#141414", y=106, size=62)
    k.tag("STATE WILDFLOWER", 141, 11, "#2a2a2a", SANS, "700", 1.4, x=150)


@fl("U.S. Army")
def army(k):
    k.face = "#eef0f2"
    k.add(rect(4, 4, 292, 142, "none", rx=11, stroke="#d4b02a", sw=3),
          poly([(30, 0), (62, 0), (40, 150), (8, 150)], "#141414"), poly([(62, 0), (72, 0), (50, 150), (40, 150)], "#d4b02a"),
          g(seal("#1c3a5a", "#d4b02a"), 12, 50, 1.0))
    holes(k, "#c8ccd0", 1)
    decal(k)
    k.head("FLORIDA", 32, 26, "#141414", SANS, "800", 1)
    k.serial(196, 108, 66, "#141414", chars=k.number(2, 3), sx=.66)
    k.tag("U.S. ARMY", 140, 14, "#141414", SANS, "800", 1.4)


@fl("Animal Friend")
def animal_friend(k):
    k.face = k.lin([(0, "#bfe4f4"), (.55, "#7ac6e0"), (.62, "#f2e8c8"), (1, "#e8d8a8")])
    k.add(g(sh.dog_sitting("#8a5a3a", "#5a3a1a"), 14, 40, 1.4), g(sh.cat_sitting("#a8a0a0", "#ffffff"), 56, 84, 1.2))
    holes(k, "#ffffff", .9)
    decal(k)
    k.add(text(30, 18, "SPAY", 8, "#2a2a2a", "800", SANS), text(30, 27, "& NEUTER", 7, "#2a2a2a", "800", SANS))
    k.head("FLORIDA", 33, 26, "#ffffff", SANS, "700", 1.2, stroke="#5a8aa8", sw=1.2)
    k.serial(196, 110, 66, "#141414", chars=k.number(2, 3), sx=.66)
    k.tag("ANIMAL FRIEND", 141, 14, "#ffffff", SANS, "700", 1, x=190, stroke="#8a6a3a", sw=1.6)


@fl("Conserve Wildlife")
def conserve_wildlife(k):
    k.face = k.lin([(0, "#2a8a7a"), (.5, "#8ad0c0"), (.7, "#f2d07a"), (1, "#3a6a3a")])
    k.add(palm(30, 90, 50, "#1f3a2a"), palm(240, 100, 60, "#1f3a2a"),
          path("M0 110 C40 96 80 104 120 100 L300 112 L300 150 L0 150 Z", "#2a5a2a"),
          "".join(path(f"M{x} 150 C{x + 6} 130 {x + 14} 122 {x + 20} 118", "none", stroke="#4a8a3a", sw=2.4)
                  for x in range(0, 300, 14)),
          g(sh.bear("#0e0e0e"), 10, 70, .78), path("M200 38 L210 32 L220 38 M212 34 L214 26", "none", stroke="#ffffff", sw=1.6))
    holes(k, "#ffffff", .9)
    decal(k)
    k.head("FLORIDA", 33, 26, "#ffffff", SANS, "700", 1.2)
    k.serial(196, 110, 66, "#ffffff", chars=k.number(2, 3), sx=.66)
    k.tag("CONSERVE WILDLIFE", 141, 11, "#ffffff", SANS, "700", 1, x=150)


@fl("U.S. Air Force")
def air_force(k):
    k.face = "#eef2f6"
    k.add(rect(4, 4, 292, 142, "none", rx=11, stroke="#1f3f9a", sw=2),
          poly([(30, 0), (58, 0), (38, 150), (10, 150)], "#1f3f9a"), poly([(62, 0), (68, 0), (48, 150), (42, 150)], "#1f3f9a"),
          g(seal("#1f3f9a", "#ffffff"), 12, 50, 1.0))
    holes(k, "#c8ccd0", 1)
    decal(k)
    k.head("FLORIDA", 32, 26, "#1f3f9a", SANS, "800", 1)
    k.serial(196, 108, 66, "#1f3f9a", chars=k.number(2, 3), sx=.66)
    k.tag("U.S. AIR FORCE", 140, 14, "#1f3f9a", SANS, "800", 1.4)


@fl("State of the Arts")
def state_of_the_arts(k):
    k.face = "#3aa8d0"
    k.add(path("M0 58 C30 48 50 76 80 60 C110 44 130 72 160 58 C190 44 210 70 240 56 C260 48 280 60 300 52 "
               "L300 108 C270 116 250 96 220 110 C190 124 170 96 140 110 C110 124 90 98 60 112 C40 120 20 104 0 112 Z",
               "#e8604a"),
          path("M0 70 C30 60 50 86 80 72 C110 56 130 84 160 70 C190 56 210 82 240 68 C260 60 280 72 300 64",
               "none", stroke="#f6f2e6", sw=4))
    holes(k, "#ffffff", .7)
    decal(k, "#2a7aa0", "#d8eef8")
    k.head("Florida", 36, 28, "#ffffff", SCRIPT, "400", 0.4, "italic")
    split(k, "#8a2a3a", y=106, size=62, gap=36)
    k.tag("State of the Arts", 142, 18, "#ffffff", SCRIPT, "400", 0.4, "italic")


@fl("Agriculture")
def agriculture(k):
    k.face = k.lin([(0, "#3a8ad0"), (.4, "#bfe0f2"), (1, "#f2f6f2")])
    k.add(g(sh.sun_rays(150, 82, 18, 30, "#f28a1e", 190, 350, 9, 3), 0, 0), circle(150, 82, 14, "#f2a01e"),
          path("M128 92 C140 84 160 84 172 92", "none", stroke="#2f8a3a", sw=4),
          path("M124 100 C140 92 160 92 176 100", "none", stroke="#1f6fb0", sw=4),
          path("M124 108 C140 100 160 100 176 108", "none", stroke="#2f8a3a", sw=4))
    holes(k, "#ffffff", .9)
    decal(k)
    k.head("AGRICULTURE", 30, 22, "#ffffff", SANS, "700", 2, stroke="#2a5a8a", sw=1)
    split(k, "#2f8a4a", y=108, size=62)
    k.tag("KEEPS", 144, 14, "#2f8a4a", SANS, "700", 2, x=56)
    k.tag("FLORIDA", 148, 16, "#2f8a4a", SANS, "700", 3, x=150)
    k.tag("GREEN", 144, 14, "#2f8a4a", SANS, "700", 2, x=248)


@fl("Explore Off Road Florida")
def explore_off_road(k):
    k.face = k.lin([(0, "#f2a01e"), (.4, "#f28a3a"), (.62, "#3ab8a8"), (1, "#f2e2b0")])
    k.add(path("M0 96 L300 86 L300 104 L0 112 Z", "#1f8a8a"),
          path("M0 112 L300 104 L300 150 L0 150 Z", "#f2e0b0"),
          g(sh.jeep_outline("#2a2a2a"), 18, 70, 1.05), ellipse(26, 66, 6, 30, "#3ab8a8", rotate=10))
    holes(k, "#ffffff", .9)
    decal(k)
    k.head("FLORIDA", 30, 22, "#ffffff", SANS, "700", 5, stroke="#2a2a2a", sw=2)
    k.serial(196, 110, 66, "#141414", chars=k.number(2, 3), sx=.66)
    k.tag("EXPLORE OFF-ROAD", 142, 11, "#2a2a2a", SANS, "800", 1.4)
