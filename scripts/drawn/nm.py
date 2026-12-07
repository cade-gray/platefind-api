"""New Mexico specialty plates, drawn against the MVD's plate pages
(mvd.newmexico.gov/vehicles/license-plates/...) and, for plates only shown
there, the Chapter 7 Special Plates manual. Most share one of three bases:

- the older yellow base: yellow face, turquoise-and-green zigzag bands in the
  top corners with the plate's title between them, a yucca at the lower
  left, red numbers with two or three letters stacked at the right, "New
  Mexico USA" in red and "Land of Enchantment" below;
- the newer bright yellow base: the same lettering without the bands;
- the veteran base: navy face, yellow border, yellow numbers and script.

Seals, school marks and the C.O.P.S., FFA and Smokey Bear emblems are not
traced: they become generic rings, shields and figures in their colours."""

from kit import (BLOCK, CONDENSED, OLDSERIF, SANS, SCRIPT, SERIF, circle, drawn, ellipse, g, line, path, poly,
                 rect, star, text)
import shapes as sh

NM = "New Mexico"
YELLOW = "#f4e235"
BRIGHT = "#f8ea1c"
RED = "#c8202e"
GREEN = "#2f8a3a"
TEAL = "#2a9a8a"
NAVY = "#1c2d5c"
GOLD = "#f2d21c"


def nm(design):
    return drawn(NM, design)


def zia(cx, cy, r, fill):
    import build_plate_svgs as B
    return B.zia(cx, cy, r, fill)


def outline(x, y, h, fill="none", stroke=None, sw=1.4):
    """New Mexico's outline, h tall (about 0.885h wide), top-left at (x, y)."""
    pts = [(0, 0), (88.5, 0), (88.5, 88.2), (35.6, 88.2), (34.2, 92.2), (12.3, 92.2), (12.3, 100), (0, 100)]
    s = h / 100
    return poly([(x + px * s, y + py * s) for px, py in pts], fill, stroke=stroke, sw=sw)


def zigzag(x0, x1, y=4, h=13):
    """The turquoise-and-green Pueblo zigzag band of the older yellow base."""
    out = rect(x0, y, x1 - x0, h, "#4aa88a")
    n = int((x1 - x0) / 8)
    pts = [(x0, y + h)]
    for i in range(n + 1):
        pts.append((x0 + i * 8, y + (2 if i % 2 else h - 2)))
    pts.append((x1, y + h))
    out += poly(pts, "#9fd0a0")
    out += line(x0, y + h / 2, x1, y + h / 2, "#1f6b4a", 1, cap=None)
    return out


def yucca(x, y, s=1, c="#3a8a3a"):
    blades = "".join(path(f"M0 0 Q{dx * .5} {-h * .6} {dx} {-h}", "none", stroke=c, sw=1.6)
                     for dx, h in ((-10, 14), (-6, 20), (-2, 24), (3, 22), (7, 18), (11, 12)))
    return g(blades + path("M-1 -24 L1 -36", "none", stroke="#d8c890", sw=2), x, y, s)


def stack(k, letters, x=272, fill=RED, size=None, top=None, family=SANS):
    n = len(letters)
    size = size or (42 if n <= 2 else 28)
    top = top or (66 if n <= 2 else 54)
    for i, ch in enumerate(letters):
        k.over(text(x, top + i * size * 0.95, ch, size, fill, "700", family, sx=.85))


def number(k, chars="0000", x=160, y=102, size=58, fill=RED, sx=.6, stroke=None):
    """Plate dies are tall: the numbers fill most of the plate's height."""
    k.serial(x, y + 2, size * 1.22, fill, chars=chars, sx=sx, family=SANS, weight="700", stroke=stroke, sw=1 if stroke else None)


def footer(k, y1=125, y2=140, c1=RED, c2=TEAL, size=17, family=SERIF, script=False):
    k.tag("New Mexico USA", y1, size, c1, family, "700", 0.2, x=160, fit=200)
    k.tag("Land of Enchantment", y2, size * .72, c2, family, "700", 0.2, x=160, fit=170)


def dash(k, c=RED):
    k.add(rect(262, 132, 12, 3.4, c))


def yellow(k, title="", letters="", chars="0000", title_size=11, title_fill=RED, yucca_on=True, sx=.6,
           num_x=160, title_family=SERIF):
    """The older yellow base."""
    k.face = YELLOW
    k.add(zigzag(4, 74), zigzag(226, 296))
    if title:
        k.add(text(150, 14, title, title_size, title_fill, "700", title_family, fit=146))
    if yucca_on:
        k.add(yucca(26, 146, .9))
    dash(k)
    if chars:
        number(k, chars, num_x, sx=sx)
    if letters:
        stack(k, letters)
    footer(k)


def bright(k, title="", letters="", chars="0000", title_fill=RED, title_size=12, title_family=SERIF, num_x=162,
           tag2=GREEN):
    """The newer bright yellow base."""
    k.face = BRIGHT
    if title:
        k.add(text(160, 18, title, title_size, title_fill, "700", title_family, fit=200))
    number(k, chars, num_x)
    if letters:
        stack(k, letters)
    footer(k, c2=tag2)


def veteran(k, label="", letters="", chars="0000", line1="Armed Forces Veteran", line2="New Mexico", num_x=170):
    """The navy veteran base."""
    k.face = NAVY
    k.add(rect(3.5, 3.5, 293, 143, "none", rx=12, stroke=GOLD, sw=5), rect(262, 128, 14, 5, "#141414"))
    if label:
        k.add(rect(118, 6, 64, 9, GOLD, rx=2), text(150, 13.4, label, 7, RED, "700", SERIF, style="italic"),
              star(110, 10.5, 2.4, RED), star(190, 10.5, 2.4, RED))
    if chars:
        number(k, chars, num_x, 90, 56, GOLD, stroke="#0c1530")
    if letters:
        stack(k, letters, 274, GOLD, top=50 if len(letters) <= 2 else 44)
    k.tag(line1, 112, 17, GOLD, SCRIPT, "700", 0.3, x=150, fit=200)
    k.tag(line2, 136, 20, GOLD, SCRIPT, "700", 0.3, x=150, fit=170)


def seal(cx, cy, r, ring, field, inner="", text_c="#ffffff"):
    """A generic round service seal: rope ring, coloured field, an emblem inside."""
    out = circle(cx, cy, r, ring) + circle(cx, cy, r * .82, field) + circle(cx, cy, r * .9, "none", stroke=text_c, sw=.8)
    for i in range(24):
        import math
        a = math.radians(i * 15)
        out += circle(cx + r * .91 * math.cos(a), cy + r * .91 * math.sin(a), .7, text_c)
    return out + inner


def eagle_shield(cx, cy, s=1):
    """An eagle with spread wings over a stars-and-stripes shield."""
    wings = (path("M0 -6 C-10 -18 -26 -22 -34 -16 C-26 -14 -22 -8 -18 -4 C-24 -6 -30 -2 -32 4 C-22 0 -12 2 -6 4 Z", "#6a5030") +
             path("M0 -6 C10 -18 26 -22 34 -16 C26 -14 22 -8 18 -4 C24 -6 30 -2 32 4 C22 0 12 2 6 4 Z", "#6a5030") +
             circle(0, -12, 5, "#f4f0e6") + poly([(4, -12), (9, -10), (4, -9)], "#e8a020"))
    shield = (path("M-10 -4 L10 -4 L10 8 C10 16 4 20 0 22 C-4 20 -10 16 -10 8 Z", "#ffffff") +
              rect(-10, -4, 20, 6, "#1f3a8a") +
              "".join(rect(-9 + i * 4, 2, 2, 18 - abs(i - 2) * 2, RED) for i in range(5)))
    return g(wings + shield, cx, cy, s)


# ------------------------------------------------------------------ existing rows

@nm("Collegiate")
def unm(k):
    k.face = k.lin([(0, "#c8202e"), (1, "#a81a28")])
    k.add(rect(0, 98, 300, 52, "#b01c2a"), rect(0, 120, 300, 30, "#8c8c8c", opacity=.35),
          text(150, 26, "THE UNIVERSITY OF NEW MEXICO", 12.5, "#ffffff", "800", SANS, ls=.6, fit=240))
    # interlocking N and M, in plain block letters
    k.add(text(36, 84, "N", 52, "#ffffff", "900", SERIF), text(56, 92, "M", 40, "#ffffff", "900", SERIF, opacity=.92),
          path("M30 112 L46 112 L46 130 C46 136 40 140 38 141 C36 140 30 136 30 130 Z", "#141414", stroke="#ffffff", sw=1))
    number(k, "00000", 186, 98, 60, "#f4f4f4", .56, stroke="#9a9a9a")


@nm("Military")
def armed_forces_vet(k):
    k.face = NAVY
    k.add(rect(3.5, 3.5, 293, 143, "none", rx=12, stroke=GOLD, sw=5), eagle_shield(38, 56, 1.05))
    for i, ch in enumerate("VET"):
        k.over(text(84, 42 + i * 21, ch, 21, GOLD, "700", SANS))
    number(k, "000", 168, 92, 60, GOLD, stroke="#0c1530")
    k.over(text(256, 92, "A", 64 * 1.16, "#141414", "800", SANS, sx=.6))
    k.tag("Armed Forces Veteran", 112, 17, GOLD, SCRIPT, "700", 0.3, fit=200)
    k.tag("New Mexico USA", 136, 20, GOLD, SCRIPT, "700", 0.3, fit=180)


# ------------------------------------------------------------------ organizations and causes

@nm("Smokey Bear")
def smokey(k):
    bright(k, "Only You Can Prevent Wildfires", "SB", title_fill=GREEN, title_size=10.5, title_family=SANS)
    k.add(rect(0, 0, 300, 4, "#ffffff"),
          circle(40, 74, 22, "#7a4a22"), circle(24, 58, 7, "#7a4a22"), circle(56, 58, 7, "#7a4a22"),
          ellipse(40, 84, 11, 8, "#d8b080"), ellipse(40, 79, 4, 3, "#141414"), circle(32, 70, 2.4, "#141414"),
          circle(48, 70, 2.4, "#141414"), path("M35 88 Q40 92 45 88", "none", stroke="#141414", sw=1.4),
          ellipse(40, 50, 30, 6, "#b08a4a"), path("M24 50 C24 34 30 28 40 28 C50 28 56 34 56 50 Z", "#c8a060"),
          path("M34 30 L40 40 L46 30", "none", stroke="#8a6a3a", sw=1.4), rect(25, 44, 30, 5, "#5a3a1a"),
          path("M24 96 L56 96 L60 112 L20 112 Z", "#3a6a9a"))


@nm("Amateur Radio Operator")
def radio(k):
    k.face = k.lin([(0, "#2aa0a8"), (1, "#1a8a92")])
    k.add(rect(14, 6, 272, 3, "#ffffff", opacity=.6), text(150, 22, "LAND OF ENCHANTMENT", 11, "#ffffff", "700", SANS, ls=1.6),
          circle(20, 14, 2.4, "#ffffff"), circle(280, 14, 2.4, "#ffffff"), zia(28, 130, 5, RED),
          rect(236, 116, 42, 18, "#e8e8e8", opacity=.8))
    k.over(text(150, 76, "N5ABC", 60 * 1.16, "#ffffff", "700", SANS, sx=.62, opacity=.0))
    k.tag("AMATEUR RADIO OPERATOR", 112, 16, "#ffffff", SANS, "500", 1.2, fit=230)
    k.tag("NEW MEXICO USA", 135, 19, "#ffffff", SANS, "800", 1.2, x=145, fit=190)


@nm("Autism Awareness")
def autism(k):
    k.face = "#f6f6f4"
    k.add(text(150, 28, "AUTISM", 22, TEAL, "500", SANS, ls=6), zia(44, 72, 9, TEAL),
          circle(44, 72, 8, RED), sh.puzzle(44, 72, 4, "#ffffff"))
    for ang, c in ((0, TEAL), (90, RED), (180, TEAL), (270, RED)):
        import math
        x, y = 44 + 22 * math.cos(math.radians(ang)), 72 + 22 * math.sin(math.radians(ang))
        k.add(sh.puzzle(x, y, 4.5, c))
    number(k, "0000", 160, 98, 56, "#6a6a6a")
    k.over(text(272, 66, "A", 34, RED, "700", SANS, sx=.85), text(272, 98, "U", 34, RED, "700", SANS, sx=.85))
    k.tag("ACCEPTANCE  UNDERSTANDING  AWARENESS", 120, 7, TEAL, SANS, "700", 1.2, fit=230)
    k.tag("NEW MEXICO USA", 139, 19, TEAL, SANS, "800", 1.2, fit=200)


@nm("Patriot")
def patriot(k):
    k.face = k.lin([(0, "#f6f0e0"), (1, "#f2e4c0")], x2=1, y2=0)
    for i in range(7):
        k.add(path(f"M0 {20 + i * 16} C40 {14 + i * 16} 70 {28 + i * 16} 110 {20 + i * 16} L110 {28 + i * 16} "
                   f"C70 {36 + i * 16} 40 {22 + i * 16} 0 {28 + i * 16} Z", RED))
    k.add(rect(0, 4, 50, 56, "#1f3a8a"))
    for r in range(4):
        for c in range(4):
            k.add(star(7 + c * 12, 12 + r * 13, 2.6, "#ffffff"))
    k.add(g(sh.eagle_head(), 104, 6, 1.2), zia(258, 112, 16, RED))
    number(k, "0001", 168, 96, 62, "#2a36a8", .56)
    k.over(text(274, 54, "U", 30, "#2a36a8", "700", SANS, sx=.85), text(274, 82, "S", 30, "#2a36a8", "700", SANS, sx=.85))
    k.tag("Support Our Troops", 118, 16, "#2a36a8", SANS, "800", 0.4, style="italic", fit=180)
    k.tag("New Mexico USA", 136, 10, "#2a36a8", SERIF, "700", 0.4)


def gila(c="#141414", spot="#e86a2a"):
    """Gila monster climbing up and right, 70x70."""
    body = path("M6 66 C10 52 18 46 28 42 C38 38 44 30 48 20 C52 12 60 8 66 10 C62 14 58 18 56 24 C52 36 44 46 34 52 "
                "C24 58 16 62 6 66 Z", c)
    legs = "".join(path(f"M{x} {y} l{dx} {dy}", "none", stroke=c, sw=5, cap="round")
                   for x, y, dx, dy in ((24, 46, -10, -6), (30, 50, 4, 12), (44, 30, -10, -8), (50, 28, 8, 4)))
    spots = "".join(ellipse(x, y, 3, 2, spot, rotate=-40) for x, y in ((14, 60), (22, 52), (30, 46), (38, 40),
                                                                     (44, 32), (48, 24), (54, 16)))
    return body + legs + spots + circle(62, 12, 1.4, "#ffffff")


@nm("Share with Wildlife: Gila Monster")
def gila_monster(k):
    k.face = BRIGHT
    k.add(rect(3, 3, 294, 144, "none", rx=10, stroke="#141414", sw=1.5),
          text(150, 22, "Share with Wildlife", 15, GREEN, "800", SANS), g(gila(), 0, 24, 1.25),
          rect(252, 118, 24, 18, "#ffffff", stroke="#141414", sw=.6), text(264, 126, "PLACE", 3.6, "#141414", "700", SANS))
    number(k, "GA0000", 164, 100, 54, RED, .5)
    stack(k, "WL", 278, top=58)
    k.tag("NEW MEXICO USA", 124, 17, RED, SANS, "900", 0.8, x=150, fit=190)
    k.tag("LAND OF ENCHANTMENT", 139, 10, GREEN, SANS, "800", 1.4, x=150, fit=150)


def roadrunner(c="#3a2a1a", light="#c8a878"):
    """Roadrunner perched, tail up, facing right, 70x70."""
    return (path("M8 10 C14 22 20 34 28 40 C34 44 42 44 48 40 C54 36 58 30 64 30 L68 32 L62 34 C58 36 56 42 50 48 "
                 "C44 54 32 56 24 50 C16 44 10 28 8 10 Z", c) +
            path("M30 44 C38 48 46 46 50 40", "none", stroke=light, sw=3) +
            path("M50 22 L56 14 L58 22 Z", c) + circle(58, 30, 1.6, "#ffffff") +
            line(36, 54, 34, 68, "#6a4a2a", 2) + line(42, 54, 44, 68, "#6a4a2a", 2) +
            path("M20 68 L60 68", "none", stroke="#5a3a1a", sw=3))


@nm("Share with Wildlife: Roadrunner")
def roadrunner_plate(k):
    k.face = k.lin([(0, "#f6c830"), (1, "#eaa820")])
    k.add(rect(3.5, 3.5, 293, 143, "none", rx=12, stroke="#b02a1a", sw=5), g(roadrunner(), 10, 34, 1.1),
          text(150, 20, "SHARE WITH WILDLIFE", 12, "#ffffff", "800", SANS, ls=.8),
          circle(80, 16, 2.4, "#ffffff"), circle(220, 16, 2.4, "#ffffff"),
          rect(250, 118, 26, 18, "#ffffff", stroke="#141414", sw=.6))
    number(k, "RA0000", 168, 100, 56, "#b02a1a", .5)
    stack(k, "WL", 280, "#b02a1a", top=58)
    k.tag("NEW MEXICO USA", 124, 17, "#ffffff", SANS, "900", 0.8, x=150, fit=190)
    k.tag("LAND OF ENCHANTMENT", 139, 10, "#ffffff", SANS, "800", 1.4, x=150, fit=150)


@nm("Share with Wildlife: Cutthroat Trout")
def cutthroat(k):
    k.face = "#22f0b4"
    k.add(rect(2, 2, 296, 146, "none", rx=12, stroke="#c8c8c8", sw=2),
          text(150, 24, "Share with Wildlife", 13, "#ffffff", "800", SANS), circle(82, 18, 2.4, "#ffffff"),
          circle(222, 18, 2.4, "#ffffff"), g(sh.trout("#7a8a3a", "#e8642a", "#2a2a1a"), 16, 112, .3, rotate=-55),
          text(64, 84, "Rio Grande", 5, "#141414", "700", SANS, anchor="start"),
          text(64, 90, "Cutthroat", 5, "#141414", "700", SANS, anchor="start"),
          text(64, 96, "Trout", 5, "#141414", "700", SANS, anchor="start"),
          rect(258, 124, 20, 14, "none", stroke="#ffffff", sw=.8))
    k.tag("New Mexico USA", 120, 18, "#ffffff", SERIF, "800", 0.3, x=150)
    k.tag("Land of Enchantment", 137, 13, "#ffffff", SERIF, "700", 0.2, x=150)


@nm("Share with Wildlife: Mule Deer")
def mule_deer(k):
    yellow(k, "SHARE WITH WILDLIFE", "WL", "DA0000", 10, GREEN, yucca_on=True, sx=.5, num_x=158)
    k.add(g(sh.buck("#7a5a3a", "#5a4026", "#e8dcc0"), 14, 34, .78))


def quail(c="#5a6a7a"):
    """Gambel's quail standing, facing right, topknot curled forward, 40x56."""
    return (ellipse(20, 36, 14, 12, c) + circle(26, 22, 7, "#4a3a2a") + path("M24 15 C26 6 32 6 32 12", "none", stroke="#141414", sw=2) +
            ellipse(18, 40, 9, 7, "#f0e0c0") + circle(29, 21, 1.2, "#ffffff") + poly([(32, 22), (36, 23), (32, 25)], "#141414") +
            path("M26 26 L30 30", "none", stroke="#ffffff", sw=1.2) + line(18, 48, 16, 56, "#6a4a2a", 1.6) + line(24, 48, 26, 56, "#6a4a2a", 1.6))


@nm("Share with Wildlife: Quail")
def quail_plate(k):
    yellow(k, "Share With Wildlife", "WL", "QA0000", 10.5, GREEN, sx=.5, num_x=158)
    k.add(g(quail(), 14, 40, 1.3))


@nm("Bass Fishing")
def bass_fishing(k):
    k.face = "#1aaed8"
    k.add(rect(3.5, 3.5, 293, 143, "none", rx=12, stroke=GOLD, sw=4),
          text(150, 20, "FISH NEW MEXICO", 12, "#ffffff", "800", SANS, ls=1.4),
          outline(10, 30, 70, "#f4ead0", "#141414", 1.2), path("M12 84 C30 80 46 88 70 84 L70 98 L18 98 L18 92 L12 92 Z", "#2a8ab8"),
          g(sh.bass("#4a6a2a", "#e8e0a0", "#2a3a1a"), 12, 34, .62))
    number(k, "0000", 166, 92, 56, GOLD, stroke="#7a6a1a")
    stack(k, "GF", 274, GOLD, top=50)
    k.tag("NEW MEXICO", 122, 19, "#ffffff", SANS, "900", 1.4, fit=170)
    k.tag("LAND OF ENCHANTMENT", 137, 8, "#ffffff", SANS, "700", 1.6)


def fleur(c=RED, c2="#1f3a8a"):
    """A plain fleur-de-lis, 40x44."""
    return (path("M20 0 C14 10 14 22 20 30 C26 22 26 10 20 0 Z", c) +
            path("M18 28 C10 30 2 24 2 16 C2 10 8 8 12 12 C8 14 8 20 14 22 Z", c) +
            path("M22 28 C30 30 38 24 38 16 C38 10 32 8 28 12 C32 14 32 20 26 22 Z", c) +
            rect(8, 28, 24, 4, c2) + path("M14 32 L20 44 L26 32 Z", c2) + star(20, 18, 3, "#ffffff"))


@nm("Boy Scouts Centennial")
def scouts(k):
    k.face = k.lin([(0, "#f8f0dc"), (1, "#f2d2b8")])
    k.add(text(150, 18, "BOY SCOUTS OF AMERICA", 7.5, "#5a5a5a", "700", SERIF, ls=1.6),
          circle(70, 16, 1.6, "#9a9a9a"), circle(230, 16, 1.6, "#9a9a9a"),
          circle(40, 66, 20, "#ffffff", stroke="#c8c8c8", sw=1), g(fleur(), 20, 44, 1))
    number(k, "2010", 160, 94, 58, RED)
    stack(k, "BSA", 272, RED, 24, 50)
    k.tag("100 YEARS OF SCOUTING", 118, 16, "#5a3a2a", OLDSERIF, "400", 0.2, fit=210)
    k.tag("NEW MEXICO", 134, 9, "#5a3a2a", OLDSERIF, "400", 1.2)


@nm("Children's Trust Fund")
def childrens_trust(k):
    k.face = k.lin([(0, "#3aa8a0"), (.35, "#e8f2f0"), (1, "#f6f6f6")], x2=1, y2=0)
    k.add(rect(0, 0, 300, 150, k.lin([(0, "#e8f2f0", 0), (1, "#a8d8b0", .5)])),
          text(150, 16, "New Mexico USA", 10, RED, "700", SERIF),
          g(sh.kite("#f2c230", RED), 30, 12, .3), line(38, 32, 36, 60, "#5a5a5a", .6),
          g(sh.child("#3a8ae0", "#f2d0b0"), 14, 60, 1.3))
    for i, ch in enumerate("KID"):
        k.over(text(84, 54 + i * 18, ch, 18, RED, "700", SERIF, style="italic"))
    number(k, "0000", 186, 90, 56, RED)
    k.tag("Children's Trust Fund", 112, 16, "#2a4aa8", SCRIPT, "700", 0.2, x=180, fit=190)
    k.tag("Never Abuse...Never Neglect", 140, 10, "#1f3a8a", SERIF, "700", 0.2, x=176)


@nm("Pet Care: Spay/Neuter")
def spay_neuter(k):
    yellow(k, "Don't Litter, Spay - Neuter", "SN", title_fill=RED, title_size=9)
    paw = ellipse(0, 6, 9, 7, "#2a6ae0") + "".join(ellipse(x, y, 3.2, 4, "#2a6ae0") for x, y in ((-10, -6), (-4, -12), (4, -12), (10, -6)))
    k.add(outline(14, 34, 64, "#e83a4a"), g(paw, 40, 66, 1.2))


@nm("Breast Cancer Awareness")
def breast_cancer(k):
    bright(k, "", "BC", "0011")
    k.add(text(150, 16, "Screening Saves Lives.", 12, RED, "700", SCRIPT), text(150, 30, "1-800-227-2345", 11, RED, "700", SCRIPT),
          g(sh.ribbon_loop("#f05a9a"), 18, 30, .4))
    dash(k)


def us66(cx, cy, s=1):
    return g(path("M-20 -22 L20 -22 C22 -14 24 -10 22 -4 C20 8 10 16 0 22 C-10 16 -20 8 -22 -4 C-24 -10 -22 -14 -20 -22 Z",
                  "#ffffff", stroke="#141414", sw=1.6) +
             text(0, -12, "NEW MEXICO", 5, "#141414", "700", SANS) + text(0, -3, "U S", 7, "#141414", "700", SANS) +
             text(0, 14, "66", 18, "#141414", "700", SANS), cx, cy, s)


@nm("Route 66")
def route66(k):
    yellow(k, "GET YOUR KICKS ON ROUTE 66", "RT", title_fill="#141414", title_size=8.5, title_family=CONDENSED)
    k.add(text(150, 25, "www.newmexico.org", 6, GREEN, "700", SANS), us66(40, 64, 1.2))


@nm("Organ Donor")
def organ_donor(k):
    yellow(k, "“Organ Donors Save Lives”", "LFE", title_size=9.5, title_family=SCRIPT)
    k.add(rect(12, 40, 48, 18, "#2a6ac8"), text(36, 54, "DONATE", 11, "#ffffff", "800", SANS),
          rect(12, 60, 48, 26, "#ffffff", stroke="#2a6ac8", sw=2), text(36, 82, "LIFE", 20, "#2a8a3a", "900", SANS))


def locomotive_front(c="#2a2a2a"):
    """A steam engine head-on: smoke box, headlamp, pilot, 40x50."""
    return (rect(4, 14, 32, 28, c, rx=4) + circle(20, 26, 12, "#4a4a4a") + circle(20, 26, 4, "#f2e8a0") +
            rect(14, 4, 12, 12, c) + poly([(2, 42), (38, 42), (34, 50), (6, 50)], RED) + rect(2, 40, 36, 3, "#141414"))


@nm("Cumbres and Toltec Railway")
def cumbres(k):
    k.face = k.lin([(0, "#7a9ad8"), (.55, "#e8eef8"), (1, "#f4f2ea")])
    k.add(path("M0 118 C60 110 140 120 300 112 L300 150 L0 150 Z", "#8ab84a"),
          text(150, 20, "NEW MEXICO USA", 13, RED, "500", SANS, ls=.6),
          g(locomotive_front(), 16, 30, 1),
          path("M60 112 L60 98 L74 98 L74 92 L80 92 L80 98 L120 98 L120 106 L150 106 L150 112 Z", "#1c1c1c"),
          path("M150 104 L232 104 L232 112 L150 112 Z", "#2a2a2a"), path("M232 102 L270 102 L270 112 L232 112 Z", "#3a3a3a"),
          "".join(circle(70 + i * 12, 114, 4, "#141414") for i in range(6)),
          path("M74 92 C68 80 76 72 70 62", "none", stroke="#bfbfbf", sw=4, opacity=.7))
    for i, ch in enumerate("CT"):
        k.over(text(82, 58 + i * 34, ch, 34, RED, "700", SANS, sx=.85))
    number(k, "00000", 180, 92, 56, RED, .56)
    k.tag("Cumbres & Toltec Railway", 140, 9, "#3a3a2a", SERIF, "700", 0.4, style="italic", x=150)


def windmill(c="#141414"):
    """Farm windmill and tank, 60x100."""
    blades = "".join(path(f"M30 18 L{30 + 16 * __import__('math').cos(a / 57.3):.1f} {18 + 16 * __import__('math').sin(a / 57.3):.1f}",
                          "none", stroke=c, sw=2.4) for a in range(0, 360, 30))
    return (blades + circle(30, 18, 3, c) + path("M30 18 L46 22 L44 26 Z", c) +
            poly([(28, 22), (32, 22), (40, 100), (20, 100)], "none", stroke=c, sw=2) +
            line(24, 60, 36, 60, c, 1.6) + line(22, 80, 38, 80, c, 1.6) + rect(36, 84, 22, 16, c))


@nm("Farm and Ranch Heritage")
def farm_ranch(k):
    k.face = k.lin([(0, "#d81e1e"), (.45, "#f06a1a"), (.8, "#f6c43a"), (1, "#fae6a0")])
    k.add(g(windmill(), 6, 20, 1), path("M0 126 L300 126 L300 150 L0 150 Z", "#2a2a2a", opacity=.15),
          text(150, 20, "NEW MEXICO", 13, "#2ab8c8", "800", SANS, ls=1.4),
          rect(238, 118, 34, 20, "#ffffff", stroke="#141414", sw=.6), text(255, 128, "1 MAR", 6, "#141414", "800", SANS))
    number(k, "4100", 158, 96, 60, "#141414")
    stack(k, "FR", 268, "#141414", top=58)
    k.tag("FARM & RANCH", 118, 15, "#2ab8c8", SANS, "900", 1, x=130, stroke="#1a5a6a", sw=.4)
    k.tag("HERITAGE", 136, 15, "#2ab8c8", SANS, "900", 4, x=130, stroke="#1a5a6a", sw=.4)


@nm("Adopt a Child")
def adopt(k):
    k.face = YELLOW
    k.add(text(150, 18, "WWW.CYFD.ORG", 13, RED, "700", SANS, ls=1), outline(10, 30, 70, "#f2d8a0", "#5a5a5a", 1),
          text(30, 46, "Adopt  A", 8, "#141414", "700", SANS), text(40, 92, "CHILD", 8, "#141414", "700", SANS),
          rect(18, 54, 10, 26, "#3a6ac8"), circle(23, 50, 5, "#8a5a3a"), rect(32, 58, 9, 22, "#e8642a"),
          circle(36, 54, 4.5, "#f2c0a0"), g(sh.heart(RED), 46, 56, .26))
    dash(k)
    number(k, "0000", 160, 96)
    stack(k, "AC")
    footer(k, c2=GREEN)


@nm("Pollinator Protection")
def pollinator(k):
    bright(k, "Protect Pollinators", "PP", title_size=14)
    for i in range(14):
        import math
        a = math.radians(i * 360 / 14)
        k.add(ellipse(36 + 14 * math.cos(a), 66 + 14 * math.sin(a), 8, 4, "#f04a6a" if i % 2 else "#f28a3a",
                      rotate=i * 360 / 14))
    k.add(circle(36, 66, 8, "#8a2a1a"), circle(36, 66, 4, "#f2c230"), g(sh.bee(), 54, 40, .8),
          text(30, 110, "Blanketflower", 4.5, "#141414", "700", SANS), text(30, 116, "and Sweat Bee", 4.5, "#141414", "700", SANS))


@nm("Childhood Cancer Awareness")
def childhood_cancer(k):
    k.face = k.lin([(0, "#b87ad8"), (.5, "#f4eef8"), (1, "#f6e6a8")], x2=1, y2=1)
    k.add(rect(3, 3, 294, 144, "none", rx=10, stroke="#a8a8a8", sw=1.5),
          text(160, 20, "New Mexico USA", 13, "#ffffff", "700", SANS, stroke="#9a5ac8", sw=.6),
          text(160, 32, "Land of Enchantment", 7, "#7a4aa8", "700", SANS),
          path("M30 120 C40 96 60 80 76 64 M76 120 C66 96 46 80 30 64", "none", stroke="#f2b82a", sw=7, cap="round"),
          zia(52, 64, 13, RED), g(sh.heart("#8a3ab8"), 44, 57, .27))
    for i, ch in enumerate("CC"):
        k.over(text(110, 70 + i * 36, ch, 38, RED, "700", SANS, sx=.85))
    number(k, "0000", 206, 104, 52, "#7a4aa8")
    k.tag("Childhood Cancer Awareness", 141, 10, "#7a4aa8", SANS, "600", 0.8, x=160)


@nm("Look Twice for Motorcycles")
def look_twice(k):
    k.face = BRIGHT
    k.add(text(150, 18, "LOOK TWICE FOR", 9, "#141414", "800", SANS, ls=.4),
          text(150, 36, "MOTORCYCLES", 19, "#141414", "800", SANS, sx=None, fit=170), zia(46, 72, 26, RED),
          circle(28, 96, 9, "none", stroke="#141414", sw=3.4), circle(66, 96, 9, "none", stroke="#141414", sw=3.4),
          path("M28 96 L44 82 L60 84 L66 96 M40 84 L50 70 L58 72", "none", stroke="#141414", sw=3.4),
          circle(54, 58, 6, "#141414"), path("M50 64 L46 80 L58 82", "none", stroke="#141414", sw=5, cap="round"))
    for i, ch in enumerate("MCY"):
        k.over(text(272, 56 + i * 25, ch, 26, RED, "700", SERIF))
    k.tag("New Mexico USA", 122, 18, RED, SERIF, "800", 0.2, x=160)
    k.tag("Land of Enchantment", 139, 13, GREEN, SERIF, "700", 0.2, x=160)
    dash(k)


@nm("Future Farmers of America")
def ffa(k):
    k.face = BRIGHT
    k.add(text(150, 22, "Future Farmers of America", 14, RED, "700", CONDENSED),
          circle(40, 68, 26, "#2a4a9a"), circle(40, 68, 20, "#f2c230"), circle(40, 68, 14, "#2a4a9a"),
          text(40, 72, "FFA", 10, "#f2c230", "900", SANS), path("M22 60 C30 52 50 52 58 60", "none", stroke="#f2c230", sw=2))
    for i, ch in enumerate("FFA"):
        k.over(text(272, 56 + i * 26, ch, 28, RED, "700", SANS, sx=.85))
    k.tag("New Mexico USA", 122, 18, RED, SERIF, "800", 0.2, x=160)
    k.tag("Land of Enchantment", 139, 13, GREEN, SERIF, "700", 0.2, x=160)
    dash(k)


@nm("Acequias Sangre Viva")
def acequias(k):
    bright(k, "ACEQUIAS SANGRE VIVA", "AQ", title_fill=GREEN, title_size=11, title_family=SANS)
    k.add(outline(10, 30, 66, "#ffffff", "#141414", 1.2), text(20, 46, "N", 11, "#141414", "800", SANS),
          text(56, 46, "M", 11, "#141414", "800", SANS), text(20, 72, "A", 11, "#141414", "800", SANS),
          text(56, 72, "A", 11, "#141414", "800", SANS), circle(38, 58, 11, "#2a8ad0"), zia(38, 58, 5, "#f2c230"),
          path("M14 86 C24 80 40 92 60 84", "none", stroke="#2a8ad0", sw=3))


@nm("Concerns of Police Survivors")
def cops(k):
    bright(k, "", "", num_x=160)
    stack(k, "COP", fill="#1f2a8a")
    k.add(text(150, 18, "CONCERNS OF", 13, "#141414", "800", SANS), text(150, 32, "POLICE SURVIVORS", 13, "#141414", "800", SANS),
          zia(40, 70, 16, "#141414"), circle(40, 70, 13, "#2a4aa8"), circle(40, 70, 9, "#ffffff"),
          text(40, 73, "C.O.P.S.", 4.5, "#2a4aa8", "800", SANS))


@nm("4-H")
def four_h(k):
    k.face = BRIGHT
    k.add(text(160, 22, "Land of Enchantment", 15, "#8a8a6a", "500", SANS), zia(274, 22, 8, "#9a9a7a"))
    for dx, dy in ((-11, -11), (11, -11), (-11, 11), (11, 11)):
        k.add(circle(40 + dx, 72 + dy, 12, GREEN), text(40 + dx, 76 + dy, "H", 10, "#ffffff", "900", SANS))
    k.add(path("M40 84 C42 96 46 104 50 108", "none", stroke=GREEN, sw=3))
    number(k, "0000", 172, 98, 58, "#1f2a3a")
    k.tag("To Make the Best Better", 120, 9, "#8a8a6a", SERIF, "700", 0.2, style="italic", x=160)
    k.tag("New Mexico USA", 138, 16, RED, SERIF, "700", 0.2, x=160)


@nm("Blood Donor")
def blood_donor(k):
    yellow(k, "Donors are Heroes", "UB", None, title_size=12)
    k.add(outline(16, 34, 70, "none", "#141414", 1), path("M30 50 C26 56 24 60 24 63 C24 67 27 69 30 69 C33 69 36 67 36 63 "
                                                          "C36 60 34 56 30 50 Z", RED),
          text(40, 54, "United", 6, "#141414", "700", SANS, anchor="start"), text(40, 61, "Blood", 6, "#141414", "700", SANS, anchor="start"),
          text(40, 68, "Services", 6, "#141414", "700", SANS, anchor="start"))


@nm("New Mexico Amigos")
def amigos(k):
    k.face = "#f8f8f8"
    k.add(poly([(130, 0), (300, 0), (300, 150), (130, 150), (196, 75)], "#1a2a5c"),
          text(232, 30, "NEW MEXICO", 17, "#f2c230", "800", SANS, ls=.6),
          path("M30 86 C60 60 100 56 128 70", "none", stroke="#d8a020", sw=2.4),
          text(70, 82, "New Mexico", 8, "#1a2a5c", "400", SCRIPT), text(82, 100, "Amigos", 20, "#1a2a5c", "700", SCRIPT),
          text(226, 126, "OFFICIAL GOODWILL", 7, "#f2c230", "800", SANS),
          text(226, 136, "AMBASSADORS OF NEW MEXICO", 7, "#f2c230", "800", SANS))


# ------------------------------------------------------------------ police, firefighters, EMT

@nm("Emergency Medical Technician")
def emt(k):
    yellow(k, "EMERGENCY MEDICAL", "EMT", title_size=8.5)
    k.add(text(150, 25, "TECHNICIAN", 8.5, RED, "700", SERIF), outline(10, 32, 70, "#f2d8a0", RED, 1),
          star(40, 70, 14, "#2a5ac8", inner=.32, points=6), line(40, 60, 40, 80, "#ffffff", 1.6),
          text(26, 96, "EMS", 8, "#2a5ac8", "800", SANS))


@nm("Fraternal Order of Police")
def fop(k):
    yellow(k, "Fraternal Order of Police", "FOP", title_size=9.5)
    k.add(g(sh.badge_star("#1f3f8a", "#e2b53a"), 12, 40, 1))


@nm("Retired Firefighter")
def retired_ff(k):
    yellow(k, "Retired Firefighter", "RF", title_size=11)
    k.add(g(sh.maltese_cross(RED, "#ffffff"), 14, 40, .95))


@nm("Retired New Mexico State Police")
def retired_sp(k):
    k.face = YELLOW
    k.add(zigzag(4, 74), zigzag(226, 296), text(150, 14, "New Mexico State Police Retired", 8.5, RED, "700", SCRIPT, fit=146),
          text(36, 34, "NMSP", 6, RED, "800", SANS), poly([(14, 38), (58, 38), (36, 86)], "#ffffff", stroke="#141414", sw=2),
          text(36, 54, "STATE", 6, "#141414", "800", SANS), text(36, 61, "POLICE", 6, "#141414", "800", SANS),
          text(36, 68, "N.MEX", 6, "#141414", "800", SANS), text(36, 98, "RETIRED", 6, RED, "800", SANS), yucca(26, 146, .9))
    number(k, "0000", 160, 92)
    stack(k, "SPR", 272, top=48)
    k.tag("New Mexico . USA", 120, 16, RED, SCRIPT, "700", 0.2, x=160)
    k.tag("Land of Enchantment", 139, 12, GREEN, SERIF, "700", 0.2, x=160)
    dash(k)


@nm("Retired Law Enforcement")
def retired_le(k):
    k.face = "#f6f6f6"
    k.add(poly([(0, 0), (300, 0), (0, 150)], "#ffffff"))
    for i in range(6):
        k.add(path(f"M0 {i * 22 + 4} L{280 - i * 44} {i * 22 + 4} L{270 - i * 44} {i * 22 + 14} L0 {i * 22 + 14} Z",
                   "#e8a0a0", opacity=.7))
    k.add(rect(0, 0, 70, 40, "#9ab0d8", opacity=.8), poly([(300, 10), (300, 150), (30, 150)], "#f2d83a"),
          zia(200, 110, 18, RED), circle(30, 52, 14, "#b8c8e0", stroke="#5a6a8a", sw=1.2),
          star(268, 58, 18, "#c8a040", inner=.5, points=7), circle(268, 58, 6, "#8a6a2a"),
          text(150, 26, "NEW MEXICO", 14, "#3a4a8a", "700", SANS))
    number(k, "0000", 140, 92, 56, "#2a3a8a", .6)
    for i, ch in enumerate("RLE"):
        k.over(text(212, 50 + i * 22, ch, 22, "#2a3a8a", "700", SANS, sx=.85))
    k.tag("LAW ENFORCEMENT", 122, 12, "#2a2a2a", SANS, "700", 0.2, x=150)
    k.tag("RETIRED", 133, 9, "#2a2a2a", SANS, "700", 0.2, x=150)


@nm("Firefighter")
def firefighter(k):
    k.face = YELLOW
    k.add(g(sh.maltese_cross(RED, "#ffffff"), 12, 38, 1))
    dash(k)
    for i, ch in enumerate("FF"):
        k.over(text(86, 62 + i * 30, ch, 32, RED, "700", SANS, sx=.85))
    number(k, "0000", 196, 92, 58, RED, .58)
    k.tag("FIREFIGHTER", 110, 16, RED, SANS, "500", 2, x=160)
    footer(k, 127, 141, size=16)


@nm("Volunteer Firefighter")
def volunteer_ff(k):
    k.face = "#f8f8f8"
    k.add(circle(40, 46, 18, "#f2c230"), g(sh.maltese_cross(RED, "#ffffff"), 22, 28, .64))
    number(k, "2000", 160, 74, 52, "#e84a5a", .6)
    stack(k, "VF", 270, "#e84a5a", 26, 40)
    k.tag("Volunteer", 98, 16, "#e84a5a", SERIF, "700", 0.4)
    k.tag("Firefighter", 116, 16, "#e84a5a", SERIF, "700", 0.4)
    k.tag("New Mexico USA", 134, 16, "#e84a5a", SERIF, "700", 0.4)


@nm("Mounted Patrol")
def mounted_patrol(k):
    k.face = k.lin([(0, "#f8f8f8"), (.55, "#f8f2d8"), (1, "#f2c860")])
    k.add(path("M0 112 L40 104 L70 106 L90 96 L150 98 L170 104 L240 102 L260 108 L300 106 L300 122 L0 122 Z", "#1c1c2a"))
    k.over(text(64, 84, "MP", 58 * 1.16, NAVY, "700", SANS, sx=.6))
    k.add(zia(124, 64, 6, NAVY))
    number(k, "000", 212, 84, 58, NAVY)
    k.tag("MOUNTED PATROL", 116, 10, "#f2e8c8", SANS, "800", 1.4)
    k.tag("New Mexico USA", 139, 17, NAVY, SANS, "700", 0.4)


@nm("Ranger")
def ranger(k):
    yellow(k, "", "", chars="")
    k.tag("RANGER", 104, 16, RED, SANS, "500", 3, x=160)


# ------------------------------------------------------------------ military and veterans

def branch_vet(label, letters, seal_body):
    def draw(k):
        veteran(k, label, letters, "0000")
        k.add(seal_body)
    return draw


def _seal(field, emblem):
    return seal(40, 58, 24, "#c8a440", field, emblem)


nm("Air Force Veteran")(branch_vet("Air Force", "AF", _seal("#1f3f8a", star(40, 58, 12, "#ffffff") + circle(40, 58, 4, "#c8202e"))))
nm("Army Veteran")(branch_vet("Army", "AR", _seal("#f2f0e6", star(40, 58, 11, "#1a2a5a") + rect(30, 66, 20, 3, "#4a6a2a"))))
nm("Coast Guard Veteran")(branch_vet("Coast Guard", "CG", _seal("#f8f8f8", path("M32 48 L48 68 M48 48 L32 68", "none", stroke="#1a2a5a", sw=3) +
                                                                    circle(40, 58, 6, "none", stroke="#c8202e", sw=2))))
nm("Marine Veteran")(branch_vet("Marine Corps", "MC", _seal("#b01c2a", circle(40, 58, 11, "#c8a440") +
                                                              path("M34 52 C38 56 42 56 46 52 M40 50 L40 70", "none", stroke="#141414", sw=1.6))))
nm("Navy Veteran")(branch_vet("Navy", "N", _seal("#1a2a5a", path("M40 46 L40 70 M34 50 L46 50 M30 64 C34 72 46 72 50 64", "none",
                                                                stroke="#e8e8e8", sw=2))))


@nm("Woman Veteran")
def woman_vet(k):
    veteran(k, "", "WV", "0000", "Proudly She Served", "New Mexico USA")
    k.add(rect(110, 6, 80, 10, GOLD, rx=2), text(150, 14, "Woman Veteran", 8.5, RED, "700", SCRIPT), eagle_shield(40, 56, .95))


@nm("Pearl Harbor Survivor")
def pearl_harbor(k):
    k.face = NAVY
    k.add(rect(3.5, 3.5, 293, 143, "none", rx=12, stroke=GOLD, sw=5),
          seal(36, 56, 26, "#8a8a7a", "#c8c8b8", path("M18 62 L54 62 L50 68 L22 68 Z M28 62 L30 52 L42 52 L44 62", "#3a3a3a")),
          zia(124, 54, 7, GOLD))
    for i, ch in enumerate("PHS"):
        k.over(text(86, 40 + i * 20, ch, 20, GOLD, "500", SANS))
    number(k, "000", 212, 88, 60, GOLD, stroke="#0c1530")
    k.tag("Pearl Harbor Survivor", 112, 17, GOLD, SCRIPT, "700", 0.3, x=170, fit=200)
    k.tag("New Mexico USA", 137, 20, GOLD, SCRIPT, "700", 0.3, fit=180)


@nm("Gold Star Family")
def gold_star(k):
    k.face = "#fafafa"
    k.add(rect(14, 30, 34, 54, "#ffffff", stroke=RED, sw=5), star(31, 57, 9, "#c8a030"),
          text(150, 24, "Gold Star Family", 17, "#c8a030", "700", SCRIPT))
    number(k, "0000", 168, 92, 58, RED, .58)
    stack(k, "GS", 270, top=56)
    k.tag("Warriors Who Gave All", 114, 14, "#c8a030", SCRIPT, "700", 0.2, x=160)
    k.tag("New Mexico USA", 136, 18, RED, SCRIPT, "700", 0.2, x=160)


def minuteman(c="#3a4a3a"):
    """A Minuteman statue: tricorne hat, musket, on a plinth, 40x80."""
    return (circle(20, 12, 5, c) + rect(13, 5, 14, 3, c) + path("M14 18 L26 18 L28 46 L12 46 Z", c) +
            path("M14 46 L18 66 L22 66 L20 46 M24 46 L28 66 L24 66", c) + line(30, 2, 26, 50, "#3a2a1a", 2) +
            rect(8, 66, 24, 8, "#5a5a5a") + rect(4, 74, 32, 6, "#4a4a4a"))


@nm("National Guard")
def national_guard(k):
    k.face = k.lin([(0, "#f8f8f8"), (.5, "#f6eab0"), (1, "#f2a050")])
    k.add(text(150, 20, "National Guard", 13, "#2a2a2a", "700", SERIF, style="italic"), g(minuteman(), 22, 30, 1),
          path("M60 40 L74 46 L60 48 Z M64 58 L78 64 L64 66 Z", "#2a2a2a"))
    number(k, "0000", 170, 96, 58, "#1c2a2a")
    stack(k, "NG", 272, "#1c2a2a", top=56)
    k.tag("New Mexico USA", 122, 18, "#1c2a2a", SERIF, "700", 0.2, style="italic", x=160)
    k.tag("Land of Enchantment", 137, 10, "#1c2a2a", SERIF, "700", 0.2, style="italic", x=160)
    k.add(rect(258, 126, 18, 10, "#2a2a2a"))


def medal(ribbon, disc="#c8a440", stripes=()):
    out = rect(0, 0, 24, 20, ribbon)
    for x, w, c in stripes:
        out += rect(x, 0, w, 20, c)
    return out + path("M4 20 L12 30 L20 20", "none", stroke="#8a7a3a", sw=1) + circle(12, 38, 10, disc) + circle(12, 38, 6, "none", stroke="#8a6a2a", sw=1.2)


@nm("Purple Heart")
def purple_heart(k):
    k.face = "#fbfbfb"
    k.add(text(150, 18, "Purple Heart", 12, "#3a3a8a", "700", SCRIPT),
          g(rect(0, 0, 24, 18, "#6a2a8a") + rect(0, 0, 3, 18, "#ffffff") + rect(21, 0, 3, 18, "#ffffff") +
            path("M12 22 C2 14 -2 30 12 44 C26 30 22 14 12 22 Z", "#6a2a8a", stroke="#c8a440", sw=1.6) + circle(12, 32, 4, "#c8a440"), 26, 30, 1.4),
          rect(254, 122, 24, 10, "#6a2a8a"))
    number(k, "0000", 166, 94, 58, "#3a3aa8", .58)
    stack(k, "PH", 272, "#3a3aa8", top=58)
    k.tag("Some gave all...all gave some", 116, 14, "#3a3aa8", SCRIPT, "700", 0.2, x=150)
    k.tag("New Mexico USA", 138, 16, "#3a3aa8", SCRIPT, "700", 0.2, x=150)


@nm("Medal of Honor")
def medal_of_honor(k):
    veteran(k, "", "", "", "Medal of Honor", "New Mexico USA")
    k.add(g(rect(0, 0, 30, 12, "#5aa8e0") + "".join(star(5 + i * 7, 6, 2, "#ffffff") for i in range(4)) +
            star(15, 34, 14, "#c8a440", inner=.5) + circle(15, 34, 5, "#8a6a2a"), 18, 26, 1.2))
    k.over(text(112, 92, "MOH", 56 * 1.16, GOLD, "700", SANS, sx=.6, stroke="#0c1530", sw=1), text(248, 92, "2", 56 * 1.16, GOLD, "700", SANS, sx=.6))
    k.add(zia(206, 60, 7, GOLD))


@nm("Prisoner of War")
def pow_plate(k):
    veteran(k, "", "", "0000", "Ex-Prisoner of War", "New Mexico USA", num_x=186)
    k.add(g(medal("#141414", "#b89a5a", ((4, 3, "#ffffff"), (10, 4, RED), (17, 3, "#ffffff"))), 22, 26, 1.3),
          rect(240, 128, 40, 8, "#f2f2f2"), text(260, 134, "PERMANENT", 4.4, RED, "800", SANS))
    for i, ch in enumerate("POW"):
        k.over(text(84, 42 + i * 21, ch, 20, GOLD, "500", SANS))


@nm("50% Disabled Veteran")
def disabled_vet(k):
    veteran(k, "", "", "0000", "Disabled Veteran", "New Mexico USA", num_x=186)
    k.add(circle(40, 54, 26, "#ffffff"), circle(40, 54, 22, "#f2f2ea", stroke="#c8a440", sw=1.4), eagle_shield(40, 54, .7),
          rect(240, 128, 40, 8, "#f2f2f2"), text(260, 134, "PERMANENT", 4.4, RED, "800", SANS))


@nm("Active Duty")
def active_duty(k):
    yellow(k, "ACTIVE DUTY", "AD", title_size=12, yucca_on=True)
    k.add(rect(10, 30, 50, 40, "#ffffff"), "".join(rect(10, 30 + i * 6, 50, 3, RED) for i in range(7)),
          rect(10, 30, 22, 21, "#1f3a8a"), g(sh.eagle_head(), 30, 38, .8))


# ------------------------------------------------------------------ collegiate

@nm("Eastern New Mexico University")
def enmu(k):
    k.face = "#0f7a3a"
    k.add(rect(0, 4, 300, 18, "#141414"), text(150, 17, "Eastern New Mexico University", 9.5, "#ffffff", "600", SANS),
          circle(30, 13, 2.4, "#ffffff"), circle(270, 13, 2.4, "#ffffff"),
          rect(36, 44, 26, 26, "#ffffff"), rect(40, 48, 18, 18, "#0f7a3a"), text(49, 63, "E", 15, "#ffffff", "800", SANS))
    for dx, dy, w, h in ((-1, -30, 2, 20), (-1, 20, 2, 20), (-30, -1, 20, 2), (20, -1, 20, 2)):
        for o in (-5, 0, 5):
            k.add(rect(49 + dx + (o if w == 2 else 0), 57 + dy + (o if h == 2 else 0), w, h, "#ffffff"))
    k.add(path("M120 132 C140 120 160 118 180 122 C200 114 214 118 222 124 L236 122 L226 128 C210 134 160 136 120 132 Z", "#b8b8b8"))
    number(k, "9111", 156, 104, 62, "#ffffff")
    for i, ch in enumerate("ENMU"):
        k.over(text(276, 46 + i * 22, ch, 20, "#ffffff", "500", SANS))


@nm("New Mexico Military Institute")
def nmmi(k):
    k.face = BRIGHT
    k.add(rect(3, 3, 294, 144, "none", rx=10, stroke="#d8d8d8", sw=2), text(160, 22, "NEW MEXICO", 12, RED, "900", SERIF),
          g(sh.crest(RED, "#c8a440"), 10, 40, 1), path("M12 40 L4 20 M58 40 L66 20", "none", stroke="#c8202e", sw=2))
    number(k, "0000", 160, 96)
    stack(k, "MI", 272, top=60)
    k.tag("MILITARY INSTITUTE", 122, 14, "#141414", SERIF, "900", 0.4, x=160, stroke=RED, sw=.4)


def bronco(c="#ffffff"):
    """A bucking horse with a rider, 70x60."""
    return (path("M10 40 C16 30 30 28 40 30 C48 22 56 16 62 18 C60 24 56 30 50 34 C52 42 50 50 44 54 L40 60 L36 58 L40 50 "
                 "C34 48 26 48 20 50 L12 58 L8 56 L14 46 C10 46 6 44 10 40 Z", c) +
            circle(36, 12, 4, c) + path("M34 16 L30 28 L40 30 M34 18 L44 10", "none", stroke=c, sw=3, cap="round") +
            path("M28 6 L44 6 L40 9 L32 9 Z", c))


@nm("New Mexico Highlands University")
def nmhu(k):
    k.face = k.lin([(0, "#7a3aa8"), (1, "#4a1a78")], x2=1, y2=0)
    k.add(text(150, 20, "GO COWBOYS!", 15, "#ffffff", "800", SANS, ls=.6), g(bronco(), 10, 40, 1),
          circle(66, 16, 2.4, "#ffffff"), circle(234, 16, 2.4, "#ffffff"))
    number(k, "0000", 168, 92, 58, "#ffffff")
    stack(k, "HU", 274, "#ffffff", top=56)
    k.tag("New Mexico", 120, 12, "#ffffff", SANS, "700", 0.4, x=158)
    k.tag("HIGHLANDS UNIVERSITY", 136, 11, "#ffffff", SANS, "800", 0.6, x=158)


@nm("New Mexico State University")
def nmsu(k):
    k.face = "#fbfbfb"
    k.add(rect(0, 0, 300, 28, "#8a1838"), rect(0, 118, 300, 32, "#8a1838"),
          text(150, 21, "GO AGGIES!", 16, "#ffffff", "500", SERIF, ls=.6),
          rect(16, 40, 48, 40, "#8a1838"), text(40, 64, "NM", 18, "#ffffff", "500", SERIF), text(40, 76, "STATE", 9, "#ffffff", "500", SERIF, ls=1))
    number(k, "A000", 160, 100, 58, "#141414")
    for i, ch in enumerate("NMSU"):
        k.over(text(278, 48 + i * 20, ch, 20, "#8a1838", "500", SERIF))
    k.tag("New Mexico State University", 137, 11, "#ffffff", SERIF, "500", 0.6, x=150)


@nm("New Mexico Tech")
def nmt(k):
    k.face = "#ffffff"
    k.add(poly([(70, 30), (100, 12), (130, 26), (150, 8), (180, 26), (204, 14), (232, 30)], "#1a2a5a"),
          rect(66, 22, 170, 14, "#ffffff"), text(150, 34, "NEW MEXICO TECH", 14, "#1a2a5a", "500", SERIF, ls=.4),
          path("M0 120 L50 106 L90 116 L140 100 L190 114 L240 104 L300 116 L300 150 L0 150 Z", "#c8ccd2"),
          path("M0 130 L60 118 L120 128 L180 116 L240 128 L300 120 L300 150 L0 150 Z", "#e2e4e8"))
    number(k, "00NMT00", 150, 110, 64, "#1a2a5a", .48)


def mustang_head(c="#4a2a7a", mane="#f2c230"):
    return (path("M10 50 C10 34 18 20 30 12 L34 2 L38 12 C46 14 54 22 56 32 L50 36 C44 32 40 34 38 40 C36 46 30 52 22 54 Z", c) +
            path("M30 12 C22 20 16 30 14 44 L20 40 L20 30 L26 34 L26 22 Z", mane) + circle(42, 22, 1.8, "#ffffff"))


@nm("Western New Mexico University")
def wnmu(k):
    k.face = k.lin([(0, "#e6e0f2"), (1, "#b8a8d8")])
    k.add(poly([(0, 90), (60, 50), (110, 70), (170, 36), (230, 64), (300, 46), (300, 150), (0, 150)], "#a898cc"),
          "".join(poly([(x, 128 - (x * 7) % 26), (x + 5, 150), (x - 5, 150)], "#5a3a8a") for x in range(10, 300, 9)),
          text(150, 26, "WESTERN", 22, "#2a2a3a", "500", SERIF, ls=1.4), text(150, 38, "New Mexico University", 9, "#2a2a3a", "500", SERIF),
          g(mustang_head(), 20, 52, 1.1), rect(26, 104, 56, 12, "#4a2a7a", rx=3), text(54, 113.5, "WNMU", 9, "#f2c230", "900", SANS))
    k.tag("HOME OF THE MUSTANGS", 140, 10, "#f2c230", SERIF, "700", 1.2, x=160)


@nm("Northern New Mexico College")
def nnmc(k):
    k.face = "#fbfbfb"
    k.add(rect(3.5, 3.5, 293, 143, "none", rx=12, stroke="#d8801e", sw=3), text(150, 24, "GO EAGLES!", 14, "#c8901e", "900", SANS),
          g(sh.eagle_head("#5a3a22", "#f7f5ef", "#f2b62a"), 2, 30, 1.1))
    number(k, "0000", 156, 98, 60, "#141414")
    for i, ch in enumerate("NNMC"):
        k.over(text(272, 40 + i * 18, ch, 18, "#141414", "500", SANS))
    k.tag("NORTHERN", 124, 28, "#c8801e", SANS, "900", 0.4, x=150, fit=170)
    k.tag("NEW MEXICO COLLEGE", 140, 9, "#4a4a4a", SANS, "700", 1.4, x=150)


def bobcat(c="#e8a020", dark="#5a3a1a"):
    """A cartoon bobcat mascot standing, arms folded, 50x80."""
    return (circle(25, 16, 12, c) + poly([(14, 8), (16, 0), (20, 6)], c) + poly([(36, 8), (34, 0), (30, 6)], c) +
            circle(21, 14, 1.6, dark) + circle(29, 14, 1.6, dark) + path("M22 21 Q25 24 28 21", "none", stroke=dark, sw=1) +
            path("M12 28 L38 28 L40 60 L10 60 Z", "#1a2a5a") + path("M10 40 L40 40", "none", stroke=c, sw=6) +
            rect(12, 60, 10, 20, c) + rect(28, 60, 10, 20, c))


@nm("Central New Mexico Community College")
def cnm(k):
    k.face = "#fbfbfb"
    k.add(text(150, 22, "CENTRAL NEW MEXICO COMMUNITY COLLEGE", 8, "#1a2a5a", "800", SANS, ls=1, fit=250),
          path("M60 118 L300 112 L300 150 L60 150 Z", "#f2c230"), g(bobcat(), 10, 30, 1.2),
          text(150, 146, "CNM", 30, "#1a2a5a", "900", SANS),
          path("M200 140 C196 128 206 124 204 114 C212 122 214 132 208 140 Z", "#1a2a5a"))
    number(k, "00000", 172, 94, 58, "#1a2a5a", .56)


@nm("New Mexico Junior College")
def nmjc(k):
    k.face = k.lin([(0, "#9a1a1a"), (1, "#6a0a10")])
    k.add(text(160, 26, "NEW MEXICO", 17, "#f2c230", "800", SANS, ls=.6),
          text(54, 74, "NM", 30, "#f2c230", "400", SANS), text(54, 104, "JC", 30, "#f2c230", "400", SANS))
    number(k, "0000", 196, 98, 62, "#ffffff")
    k.tag("JUNIOR COLLEGE", 136, 17, "#f2c230", SANS, "800", 0.6, x=160)
