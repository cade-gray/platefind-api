"""North Carolina's full-colour specialty plates and its NASCAR theme plates,
drawn against NCDMV's Special Registration Plate Guidebook (4th ed., March
2025).

Unlike the First in Flight plates (nc_flight.py), each of these is its own
picture. Most still share a shape: a scene or colour field at the left and
top, a white panel at the right holding the number and two stacked letters,
and NORTH CAROLINA on a band along the bottom; `panel` draws that part.
Logos and people are never traced: marks become lettering or a generic
shape, and drivers and figures become anonymous silhouettes."""

import math

from kit import (BLOCK, BRUSH, CONDENSED, OLDSERIF, SANS, SCRIPT, SERIF, circle, drawn, ellipse, g, hills, line, mountains, path,
                 pine, poly, rect, star, text)
import shapes as sh
from nc import BLUE
from nc_flight import nc_map, seal, vstack

NC = "North Carolina"
INK = "#141414"


def nc(design):
    return drawn(NC, design)


def panel(k, letters="", x=118, y=42, w=172, h=76, fill="#ffffff", serial="0000", ink=INK, hollow=False, side="R", sx=None,
          letter_fill=None, rx=10, opacity=None, serial_x=None):
    """The white number panel with its stacked letters."""
    if fill:
        k.add(rect(x, y, w, h, fill, rx=rx, opacity=opacity))
    gap = 30 if letters else 0
    cx = serial_x or (x + (w - gap) / 2 + (2 if side == "R" else gap - 2))
    if hollow:
        k.serial(cx, y + h - 5, 82, "#ffffff", chars=serial, sx=.62, stroke=BLUE, sw=7.5)
    else:
        k.serial(cx, y + h - 5, 82, ink, chars=serial, sx=.62)
    width = len(serial) * 82 * 1.16 * .6 * .62
    lx = cx + width / 2 + 13 if side == "R" else cx - width / 2 - 12
    if letters:
        k.over(g(vstack(lx / .8, y + 34, letters, 38, letter_fill or (BLUE if hollow else ink), family=CONDENSED, gap=.92),
                 0, 0, .8, 1))


def band(k, fill, tag_fill="#ffffff", y=118, tag="NORTH CAROLINA", size=24, stroke=None, family=SANS):
    if fill:
        k.add(rect(0, y, 300, 150 - y, fill))
    k.tag(tag, 142, size, tag_fill, family, "900", 0.6, stroke=stroke, sw=2 if stroke else None, fit=240)


def bird(x, y, s=1, c="#1a1a1a"):
    return path(f"M{x - 6 * s} {y} Q{x - 3 * s} {y - 3 * s} {x} {y} Q{x + 3 * s} {y - 3 * s} {x + 6 * s} {y}", "none", stroke=c, sw=1.2)


def lighthouse(x, base, h, stripes="spiral", c="#1a1a1a"):
    """A tapering lighthouse tower, black and white, top at base - h."""
    w0, w1 = h * .16, h * .1
    tower = poly([(x - w0, base), (x + w0, base), (x + w1, base - h), (x - w1, base - h)], "#ffffff", stroke=c, sw=.8)
    marks = ""
    if stripes == "diamond":
        for i in range(4):
            yy = base - h * (.12 + i * .22)
            marks += poly([(x, yy - h * .1), (x + w0 * .8, yy), (x, yy + h * .1), (x - w0 * .8, yy)], c)
    else:
        for i in range(5):
            yy = base - h * (.08 + i * .19)
            marks += path(f"M{x - w0} {yy} L{x + w0} {yy - h * .09} L{x + w0} {yy - h * .02} L{x - w0} {yy + h * .07} Z", c)
        marks = f'<g clip-path="none">{marks}</g>'
    return (tower + marks + rect(x - w1 - 2, base - h - 6, w1 * 2 + 4, 6, c) + rect(x - w1, base - h - 11, w1 * 2, 5, "#f2d23a") +
            poly([(x - w1 - 1, base - h - 11), (x, base - h - 17), (x + w1 + 1, base - h - 11)], c))


# ------------------------------------------------------------------ special interest

@nc("Alpha Phi Alpha Fraternity")
def alpha_phi_alpha(k):
    k.face = k.lin([(0, "#141414"), (.55, "#3a2a10"), (1, "#c8962a")], x2=1, y2=0)
    k.add(rect(0, 118, 300, 32, k.lin([(0, "#d9b04a"), (1, "#f2d27a")], x2=1, y2=0)))
    k.add(path("M28 52 L72 52 L72 82 C72 98 60 106 50 110 C40 106 28 98 28 82 Z", "#1a1a1a", stroke="#d9b04a", sw=2.4),
          rect(28, 52, 22, 28, "#d9b04a"), rect(50, 80, 22, 18, "#d9b04a"),
          path("M34 46 C42 36 58 36 66 46", "none", stroke="#d9b04a", sw=3))
    k.head("Alpha Phi Alpha", 26, 18, "#e2b84a", SCRIPT, "700", 0.5, x=150)
    panel(k, "AP", x=128, y=40, w=164, h=78)
    band(k, None, INK)


@nc("Amateur Radio Operator")
def amateur_radio(k):
    k.face = k.lin([(0, "#f2f4f6"), (1, "#d8dce2")])
    k.add(rect(5, 5, 290, 140, "none", rx=12, stroke="#2a4aa8", sw=3))
    k.head("AMATEUR RADIO", 28, 18, "#2a4aa8", SANS, "800", 1.2)
    k.serial(150, 112, 80, "#2a4aa8", chars="K4ABC", sx=.68)
    k.tag("NORTH  CAROLINA", 136, 15, "#2a4aa8", SANS, "800", 3)


@nc("North Carolina Aquariums")
def aquariums(k):
    k.face = k.lin([(0, "#7ccbe0"), (.6, "#3aa0c8"), (1, "#1f6a9a")])
    k.add(path("M0 118 L0 96 C20 90 40 100 60 94 C80 88 100 98 120 92 L120 118 Z", "#3a8aa8", opacity=.6),
          "".join(path(f"M{x} 118 Q{x + 4} {104 - (x % 9)} {x + 1} {92 - (x % 13)}", "none", stroke="#2a6a5a", sw=2) for x in range(6, 118, 9)),
          # a sand tiger shark
          path("M8 46 C30 34 70 34 96 44 L112 34 L108 48 C100 54 80 58 60 56 L54 66 L48 56 C30 56 16 54 8 46 Z", "#d86a7a"),
          circle(84, 44, 1.6, "#141414"),
          # a sea turtle
          path("M22 84 C22 72 40 66 54 72 C64 78 62 92 48 96 C34 98 22 94 22 84 Z", "#d8b02a", stroke="#7a5a10", sw=1.4),
          path("M54 78 C62 74 70 76 72 82 C66 84 60 84 56 82 Z M24 90 C14 96 10 104 14 108 C20 102 24 98 30 94 Z", "#8ab83a"),
          # an otter
          path("M70 66 C76 56 92 56 98 66 C102 76 96 88 86 92 C78 92 70 84 70 66 Z", "#6a4a8a"), circle(88, 64, 1.6, "#141414"),
          rect(118, 40, 174, 76, "#ffffff", rx=12), rect(0, 118, 300, 32, k.lin([(0, "#1f4a8a"), (1, "#2a6ab8")], x2=1, y2=0)))
    k.add(text(208, 17, "NORTH CAROLINA", 10, "#1f3a6a", "400", SERIF, ls=.6), text(208, 34, "AQUARIUMS", 17, "#1f3a6a", "400", SERIF, ls=.6))
    panel(k, "AQ", x=118, y=40, w=174, h=76, fill=None)
    band(k, None)


@nc("ARTS NC")
def arts_nc(k):
    k.face = "#ffffff"
    k.add(rect(0, 0, 300, 30, "#5ab83a"),
          rect(0, 30, 120, 90, "#f2a42a"), rect(0, 30, 40, 50, "#f2d23a"), rect(40, 60, 46, 60, "#d84a2a"),
          rect(86, 30, 34, 52, "#3a7ac8"), rect(0, 80, 40, 40, "#7a3a9a"),
          rect(0, 120, 300, 30, "#141414"))
    k.add(text(60, 92, "arts", 34, "#ffffff", "400", SCRIPT, opacity=.95), text(48, 114, "artsnc.org", 9, "#ffffff", "700", SANS))
    k.head("The CREATIVE State", 22, 15, "#ffffff", CONDENSED, "700", 1.5, x=150)
    panel(k, "RT", x=124, y=34, w=168, h=82, rx=4)
    band(k, None, y=120)


@nc("Aurora Fossil Museum")
def aurora_fossil(k):
    k.face = k.lin([(0, "#e8eaec"), (1, "#b8bcc0")])
    k.add(circle(48, 82, 34, "#e8e4da", stroke="#3a3a3a", sw=2), circle(48, 82, 25, "#d8d2c4", stroke="#3a3a3a", sw=1),
          path("M34 66 L62 66 C60 80 54 94 48 104 C42 94 36 80 34 66 Z", "#8a5a2a", stroke="#4a2a10", sw=1),
          path("M36 66 C42 72 54 72 60 66", "none", stroke="#3a2a1a", sw=3))
    for i, ch in enumerate("AURORA FOSSIL MUSEUM"):
        a = math.radians(200 + i * 8.2)
        k.add(text(48 + 30 * math.cos(a), 84 + 30 * math.sin(a), ch, 6.4, "#3a3a3a", "700", SERIF))
    k.head("Dig the Past!", 30, 22, INK, SANS, "700", 0.4)
    panel(k, "HS", x=110, y=42, w=180, h=76, fill=None)
    band(k, None, INK)


@nc("Battle of Kings Mountain")
def kings_mountain(k):
    k.face = "#ffffff"
    k.add(path("M14 118 C20 96 26 86 30 76 C28 64 34 54 44 54 C52 54 56 62 54 70 C62 78 64 96 62 118 Z", "#2a3a7a"),
          circle(44, 48, 8, "#2a3a7a"), path("M32 42 L56 42 L50 36 L38 36 Z", "#2a3a7a"),
          line(64, 52, 30, 116, "#5a3a1a", 2.4),
          path("M58 92 C76 84 90 92 96 100 C86 106 70 104 58 98 Z", "#d02a2a"), path("M58 98 C74 96 86 104 94 110", "none", stroke="#ffffff", sw=2),
          star(66, 64, 5, "#2a3a7a"), star(78, 58, 5, "#2a3a7a"), star(74, 72, 4, "#2a3a7a"),
          text(80, 102, "OCTOBER 7, 1780", 5, "#ffffff", "700", SANS, rotate=-24),
          rect(0, 120, 300, 30, "#1f2f6a"))
    k.add(text(150, 14, "TURNING POINT of the REVOLUTION", 8, "#1a1a1a", "700", SERIF),
          text(150, 32, "Battle of Kings Mountain", 18, "#c8282a", "400", SCRIPT))
    k.serial(196, 112, 74, "#ffffff", chars="0000", sx=.6, stroke=BLUE, sw=7)
    k.over(g(vstack(272 / .8, 68, "KM", 34, BLUE, family=CONDENSED, gap=.95), 0, 0, .8, 1))
    band(k, None, y=120, tag="★NORTH CAROLINA★")


@nc("Big Rock Blue Marlin Tournament")
def big_rock(k):
    k.face = k.lin([(0, "#1f3a9a"), (1, "#0d1f5a")])
    k.add(path("M6 104 C20 80 40 60 70 48 L96 30 L86 52 C96 58 104 66 108 76 L118 70 L112 86 C96 96 70 100 50 96 "
               "C34 100 20 104 6 104 Z", k.lin([(0, "#3a7ad8"), (1, "#bcd4f2")], x2=1, y2=0)),
          path("M70 48 L52 30 L78 44 Z", "#2a5ab8"), line(96, 30, 116, 18, "#bcd4f2", 2), circle(90, 50, 1.6, "#141414"),
          "".join(path(f"M{x} 112 q6 -6 12 0", "none", stroke="#8ab8e8", sw=1.4) for x in range(4, 110, 16)),
          rect(118, 44, 174, 74, "#ffffff", rx=10))
    k.head("BIG ROCK", 26, 24, "#dfe8f4", SANS, "900", 2, x=168)
    k.add(text(168, 37, "BLUE MARLIN TOURNAMENT", 6.4, "#bcd4f2", "700", SANS, ls=1.2))
    panel(k, "RK", x=118, y=44, w=174, h=74, fill=None, hollow=True)
    band(k, None, "#d9b04a")


@nc("Buddy Pelletier Surfing Foundation")
def buddy_pelletier(k):
    k.face = k.lin([(0, "#9ad2ee"), (.55, "#d8eef8"), (.7, "#e8d29a"), (1, "#c8a86a")])
    k.add(path("M0 96 C30 70 60 60 90 74 C104 82 112 96 118 112 L118 150 L0 150 Z", k.lin([(0, "#3a8ac8"), (1, "#1f5a9a")])),
          path("M0 96 C30 70 60 60 90 74 C70 70 50 76 34 92 Z", "#ffffff", opacity=.7),
          # an anonymous surfer, arms out
          circle(56, 46, 5, "#1a1a1a"), path("M54 52 L60 52 L66 76 L72 92 L66 94 L58 78 L50 94 L44 92 L52 74 Z", "#1a1a1a"),
          path("M30 50 L56 56 L82 46", "none", stroke="#1a1a1a", sw=3, cap="round"),
          path("M34 100 C50 92 76 92 92 98 C76 102 50 104 34 100 Z", "#f2f2f2", stroke="#1a1a1a", sw=1))
    k.head("Buddy Pelletier Surfing Foundation", 22, 14, INK, CONDENSED, "700", 0.2, x=160)
    panel(k, "SF", x=118, y=34, w=172, h=82, fill=None, hollow=True)
    band(k, None, "#ffffff", stroke="#3a6a9a")


@nc("Choose Life")
def choose_life(k):
    k.face = "#ffffff"
    k.add(rect(0, 0, 300, 32, k.lin([(0, "#1f3a8a"), (1, "#3a5ab8")], x2=1, y2=0)), rect(0, 118, 300, 32, "#1f6a3a"),
          # two children's faces, drawn as simple cartoons
          circle(34, 78, 18, "#f2d2b0", stroke="#1a1a1a", sw=1.4), path("M16 72 C18 58 50 56 52 72 C44 64 26 64 16 72 Z", "#6a3a1a"),
          circle(28, 76, 1.8, "#1a1a1a"), circle(40, 76, 1.8, "#1a1a1a"), path("M28 86 C32 90 38 90 42 86", "none", stroke="#1a1a1a", sw=1.4),
          circle(66, 80, 17, "#8a5a3a", stroke="#1a1a1a", sw=1.4), path("M50 74 C52 60 80 60 84 74 C76 66 58 66 50 74 Z", "#2a1a10"),
          path("M74 62 L84 56 L82 66 Z M74 62 L86 66 L80 58 Z", "#d02a2a"),
          circle(60, 79, 1.8, "#1a1a1a"), circle(72, 79, 1.8, "#1a1a1a"), path("M60 88 C64 92 70 92 74 88", "none", stroke="#1a1a1a", sw=1.4))
    k.head("• CHOOSE LIFE •", 25, 19, "#ffffff", SANS, "800", 1.4)
    panel(k, "CL", x=110, y=36, w=184, h=80, fill=None)
    band(k, None)


@nc("NC Coastal Federation")
def coastal_federation(k):
    k.face = "#ffffff"
    k.add(rect(0, 0, 300, 26, "#13294b"), rect(0, 118, 300, 32, "#13294b"),
          text(48, 84, "NC", 44, "#13294b", "900", BLOCK, ls=-2),
          path("M30 66 C42 56 60 54 74 60 C62 62 50 66 42 74 Z", "#ffffff", stroke="#13294b", sw=1),
          text(48, 104, "COAST", 16, "#2a6ab8", "900", SANS))
    k.head("North Carolina Coastal Federation", 18, 9, "#d9b04a", SANS, "700", 0.4)
    k.serial(196, 112, 74, "#ffffff", chars="0000", sx=.6, stroke=BLUE, sw=7)
    k.over(g(vstack(272 / .8, 66, "CF", 34, BLUE, family=CONDENSED, gap=.95), 0, 0, .8, 1))
    band(k, None)


@nc("Coastal Land Trust")
def coastal_land_trust(k):
    k.face = k.lin([(0, "#7ab8e0"), (.55, "#cfe4ee"), (.75, "#f2e08a"), (1, "#e8c84a")])
    k.add("".join(path(f"M{x} 118 Q{x + 3} {90 - (x * 7) % 20} {x + 6} {70 - (x * 11) % 24}", "none", stroke="#4a5a2a", sw=1.4)
                  for x in range(4, 110, 6)),
          "".join(ellipse(x + 6, 70 - (x * 11) % 24, 2, 6, "#8a7a3a") for x in range(4, 110, 12)),
          bird(30, 44, 1.4), bird(48, 36, 1.2), bird(66, 42, 1.0), bird(84, 32, 1.2),
          rect(118, 40, 172, 76, "#ffffff", rx=10))
    k.head("CoastalLandTrust.org", 26, 19, "#c8962a", SERIF, "400", 0.4, x=160)
    panel(k, "CT", x=118, y=40, w=172, h=76, fill=None, hollow=True)
    band(k, None, "#e8c84a", stroke="#a8862a")


@nc("Core Sound Waterfowl Museum")
def core_sound(k):
    k.face = k.lin([(0, "#cfe4f2"), (.7, "#eaf2f8"), (1, "#9ac4e0")])
    k.add(path("M0 112 C30 106 70 108 120 110 L120 150 L0 150 Z", "#5a8ab8"),
          path("M0 110 L120 104 L120 112 L0 116 Z", "#c8b07a"),
          lighthouse(28, 108, 66, "diamond"),
          path("M60 104 L100 104 L96 112 L64 112 Z", "#ffffff", stroke="#1a1a1a", sw=1), rect(72, 96, 14, 8, "#ffffff", stroke="#1a1a1a", sw=1))
    k.head("WWW.CORESOUND.COM", 24, 11, INK, SANS, "800", 0.4, x=160)
    k.serial(196, 110, 74, "#ffffff", chars="0000", sx=.6, stroke=BLUE, sw=7)
    k.over(g(vstack(272 / .8, 66, "CS", 34, BLUE, family=CONDENSED, gap=.95), 0, 0, .8, 1))
    band(k, None, "#c8282a", stroke="#ffffff")


@nc("Donate Life")
def donate_life(k):
    k.face = k.lin([(0, "#c8e0a8"), (1, "#e8f2d8")])
    k.add("".join(path(f"M{x} {y} m-8 0 a8 8 0 1 1 8 8 a4 4 0 1 1 -4 -4", "none", stroke="#8ab84a", sw=2, opacity=.7)
                  for x, y in ((30, 18), (270, 18), (90, 14), (210, 14))),
          rect(14, 48, 70, 62, "#ffffff", stroke="#2a7a3a", sw=3),
          rect(0, 118, 300, 32, k.lin([(0, "#e8f2d8"), (1, "#c8e0a8")])))
    k.add(text(49, 72, "DONATE", 14, "#2a7a3a", "900", SANS), text(49, 102, "LIFE", 26, "#2a7a3a", "900", SANS))
    k.head("Organ Donors Save Lives", 26, 16, INK, CONDENSED, "700", 0.4, x=158)
    panel(k, "DL", x=112, y=40, w=180, h=78)
    band(k, None, INK)


@nc("Ducks Unlimited")
def ducks_unlimited(k):
    k.face = k.lin([(0, "#7ab8e0"), (.6, "#e8eef0"), (.7, "#d8c49a"), (1, "#b8945a")])
    k.add(circle(56, 34, 13, "#f2a43a"), lighthouse(26, 112, 72, "spiral"),
          "".join(path(f"M{x} {y} l6 -3 l-2 3 l6 0 l-6 2 Z", "#1a1a1a") for x, y in ((72, 28), (84, 22), (96, 30), (106, 20), (90, 38))),
          path("M0 116 L120 112 L120 150 L0 150 Z", "#5a8ab8", opacity=.5), rect(118, 40, 174, 78, "#ffffff", rx=10, opacity=.9))
    k.add(text(250, 20, "DUCKS UNLIMITED", 8, "#2a5a3a", "700", SANS, opacity=.6))
    panel(k, "DU", x=118, y=40, w=174, h=78, fill=None, hollow=True)
    band(k, None, "#d02a2a")


@nc("First in Forestry")
def first_in_forestry(k):
    k.face = k.lin([(0, "#f2e46a"), (.7, "#f8f4c8"), (1, "#c8d88a")])
    k.add(rect(5, 5, 290, 140, "none", rx=10, stroke="#3a3a3a", sw=2),
          "".join(pine(x, 116, 50 + (x * 13) % 34, "#2a5a2a" if x % 2 else "#3a7a3a") for x in range(8, 110, 12)),
          path("M0 116 C40 108 80 112 120 110 L120 150 L0 150 Z", "#6a9a3a"))
    k.head("FIRST IN FORESTRY", 26, 17, "#c8282a", SANS, "800", 1.4, x=160)
    panel(k, "FF", x=118, y=38, w=172, h=78, fill=None)
    band(k, None, INK)


@nc("Guilford Battleground Company")
def guilford(k):
    k.face = "#ffffff"
    k.add(rect(0, 120, 300, 30, "#d02a2a"),
          # a cavalryman on a rearing horse, after the battlefield's statue
          path("M14 116 C18 100 24 92 34 88 C38 78 50 72 62 74 L70 64 L74 72 C80 78 78 88 72 92 C76 100 80 108 78 116 "
               "L70 116 L66 100 L48 100 L40 116 Z", "#3a5ab8"),
          path("M50 74 C48 62 52 52 60 50 C66 52 66 62 62 70 Z", "#3a5ab8"), circle(58, 46, 5, "#3a5ab8"),
          line(64, 52, 82, 30, "#3a5ab8", 2),
          text(30, 62, "GBC", 16, "#3a5ab8", "700", SERIF, opacity=.6))
    k.head("Revolutionary", 26, 22, "#c8282a", SCRIPT, "700", 0.4, x=176)
    k.add(text(176, 36, "GUILFORD BATTLEGROUND COMPANY", 6.4, "#c8282a", "700", SANS, ls=.6))
    k.serial(196, 112, 72, "#ffffff", chars="0000", sx=.6, stroke=BLUE, sw=7)
    k.over(g(vstack(272 / .8, 68, "GC", 34, BLUE, family=CONDENSED, gap=.95), 0, 0, .8, 1))
    band(k, None, y=120)


@nc("Home Care and Hospice")
def home_care(k):
    k.face = k.lin([(0, "#2a5a9a"), (1, "#4a8ac8")], x2=1, y2=0)
    k.add(path("M50 112 C20 92 8 72 18 58 C26 46 42 48 50 60 C58 48 74 46 82 58 C92 72 80 92 50 112 Z", "#d02a2a", stroke="#141414", sw=1.6),
          poly([(54, 72), (72, 58), (90, 72), (90, 96), (54, 96)], "#ffffff", stroke="#141414", sw=1.6),
          rect(118, 40, 174, 76, "#ffffff", rx=10, opacity=.92))
    k.head("HOME CARE & HOSPICE", 26, 18, "#ffffff", OLDSERIF, "700", 0.8)
    panel(k, "HH", x=118, y=40, w=174, h=76, fill=None, hollow=True)
    band(k, None)


@nc("Home of the Venus Flytrap")
def venus_flytrap(k):
    k.face = k.lin([(0, "#6aa84a"), (.5, "#3a7a3a"), (1, "#2a5a2a")])
    for i, (x, y, a) in enumerate(((30, 60, -30), (60, 84, 10), (24, 100, -10), (84, 52, 24), (100, 96, 0))):
        trap = (path("M0 0 C10 -16 28 -16 34 -4 L0 0 Z", "#d84a6a", stroke="#8ab83a", sw=2) +
                path("M0 0 C10 14 28 14 34 2 L0 0 Z", "#c83a5a", stroke="#8ab83a", sw=2) +
                "".join(line(4 + j * 6, -12 + (j % 2), 6 + j * 6, -18, "#8ab83a", 1) for j in range(5)))
        k.add(f'<g transform="translate({x} {y}) rotate({a})">{trap}</g>', line(x, y, x - 8, 124, "#5a8a2a", 2))
    k.add(rect(118, 40, 174, 78, "#ffffff", rx=10))
    k.head("Home of the Venus Flytrap", 24, 17, "#f4f4f4", SERIF, "400", 0.4, x=158)
    panel(k, "DM", x=118, y=40, w=174, h=78, fill=None)
    band(k, None, "#d8282a")


@nc("NC Horse Council")
def horse_council(k):
    k.face = k.lin([(0, "#bfe0ea"), (.7, "#e8f2ee"), (1, "#b8d09a")])
    k.add(g(sh.horse_walking("#3a2a1a"), 6, 34, 1.15), g(sh.horse_walking("#5a3a22"), 64, 70, .55),
          rect(118, 40, 172, 76, "#ffffff", rx=10, opacity=.92))
    k.head("NC Horse Council", 26, 19, INK, SERIF, "400", 0.4, x=176)
    panel(k, "HC", x=118, y=40, w=172, h=76, fill=None, hollow=True)
    band(k, None, "#e8c84a", stroke="#7a5a1a")


@nc("NC Association of Fire Chiefs")
def fire_chiefs(k):
    k.face = "#141414"
    k.add(line(10, 22, 290, 22, "#d02a2a", 2),
          nc_map(8, 60, 88, "#ffffff"),
          g(sh.maltese_cross("#d9a62a", "#141414"), 34, 54, .55),
          rect(128, 40, 162, 78, "#d8dadc", rx=6))
    k.add(text(52, 50, "ASSOCIATION OF", 8, "#ffffff", "800", SANS), text(52, 104, "FIRE CHIEFS", 8, "#ffffff", "800", SANS))
    k.head("NC FIRE OFFICER", 26, 19, "#d9a62a", SANS, "900", 0.8, stroke="#d02a2a", sw=1)
    panel(k, "FO", x=128, y=40, w=162, h=78, fill=None)
    band(k, None, "#e8c04a", y=120)


@nc("Kappa Alpha Psi Fraternity")
def kappa_alpha_psi(k):
    k.face = k.lin([(0, "#d8dadc"), (.5, "#f4f4f4"), (1, "#c8cacc")], x2=1, y2=0)
    k.add(g(sh.crest("#a8102a", "#d9b04a"), 22, 46, 1.0),
          text(52, 112, "\"Achievement in Every", 5.6, "#3a3a3a", "700", SERIF, style="italic"),
          text(52, 118, "Field of Human Endeavor\"", 5.6, "#3a3a3a", "700", SERIF, style="italic"))
    k.head("KAPPA ALPHA PSI", 30, 22, "#a8102a", CONDENSED, "700", 0.8, x=176)
    panel(k, "KN", x=118, y=40, w=172, h=78)
    band(k, None, INK)


@nc("Keeping the Lights On")
def keeping_lights_on(k):
    k.face = "#ffffff"
    k.add(path("M0 118 C40 100 80 98 120 104 C180 110 240 104 300 110 L300 150 L0 150 Z", "#2a6ab8"),
          path("M0 126 C60 116 140 118 300 120 L300 150 L0 150 Z", "#3a9a3a"),
          g(sh.lineman_pole("#141414"), 8, 14, 1.0))
    k.head("KEEPING THE LIGHTS ON", 22, 15, INK, SANS, "900", 0.6, x=168)
    panel(k, "LW", x=116, y=34, w=176, h=80, fill=None)
    band(k, None, INK)


@nc("Native Brook Trout")
def native_brook_trout(k):
    k.face = k.lin([(0, "#3a7aa8"), (.5, "#5aa0b8"), (1, "#6a9a6a")])
    k.add("".join(ellipse(x, 120 + (x % 7), 10, 6, "#7a7a5a") for x in range(6, 120, 14)),
          g(sh.trout(), 0, 66, .42), rect(118, 40, 172, 78, "#ffffff", rx=10, opacity=.92))
    k.head("NATIVE BROOK TROUT", 26, 18, "#ffffff", SANS, "700", 0.8)
    panel(k, "BT", x=118, y=40, w=172, h=78, fill=None, hollow=True)
    band(k, None, "#bfe0f2", stroke="#3a6a8a")


@nc("Order of the Long Leaf Pine")
def long_leaf_pine(k):
    k.face = "#ffffff"
    k.add(rect(0, 0, 300, 34, "#e02a2a", rx=6), rect(0, 118, 300, 32, "#1f3f6a"))
    k.add(*seal("#b8963a", "#e8d8a8", "", r=28, cy=78)[0:1])
    k.add(text(150, 15, "The Order of the", 13, "#ffffff", "700", SANS), text(150, 30, "Long Leaf Pine", 13, "#ffffff", "700", SANS))
    k.serial(190, 112, 72, "#ffffff", chars="0000", sx=.6, stroke=BLUE, sw=7)
    k.over(g(vstack(266 / .8, 70, "LL", 34, BLUE, family=CONDENSED, gap=.95), 0, 0, .8, 1))
    band(k, None)


@nc("Pisgah Conservancy")
def pisgah(k):
    k.face = k.lin([(0, "#3a8ad8"), (1, "#a8d4f2")])
    k.add(mountains(84, "#3a7a3a", [(10, 30), (40, 46), (80, 36), (120, 20)]),
          path("M0 84 L120 84 L120 150 L0 150 Z", "#2a5a2a"),
          "".join(circle(x, y, 4.2, "#ffffff") + circle(x, y, 1.4, "#e8a8c8") for x, y in
                  ((70, 70), (78, 66), (74, 78), (84, 74), (64, 62), (90, 64), (82, 84))),
          rect(116, 40, 176, 78, "#ffffff", rx=10), rect(0, 118, 300, 32, "#1f4a2a"))
    k.add(text(40, 98, "THE", 9, "#e8e0b8", "800", SERIF), text(44, 112, "PISGAH", 15, "#ffffff", "800", SERIF),
          text(44, 120, "CONSERVANCY", 5.6, "#e8e0b8", "700", SANS))
    panel(k, "PC", x=116, y=40, w=176, h=78, fill=None, hollow=True, side="L")
    band(k, None)


@nc("Prisoner of War")
def pow_mia(k):
    k.face = k.lin([(0, "#e8eaec"), (1, "#c8ccd0")])
    k.add(text(46, 34, "POW★MIA", 15, INK, "700", CONDENSED),
          # a bowed head in silhouette before a watchtower, after the POW/MIA flag
          rect(14, 40, 8, 44, INK), poly([(10, 40), (18, 32), (26, 40)], INK),
          circle(54, 66, 22, INK), circle(52, 66, 16, "#e8eaec"),
          path("M40 88 C40 74 46 62 56 60 C66 62 70 72 68 84 L72 92 L40 92 Z", INK),
          path("M20 96 C30 110 64 112 76 98", "none", stroke=INK, sw=1, opacity=.8))
    k.add(text(46, 116, "YOU ARE NOT FORGOTTEN", 5.4, INK, "700", SERIF))
    k.head("BRING THEM HOME", 30, 18, INK, SANS, "800", 0.6, x=190)
    panel(k, "PW", x=112, y=40, w=180, h=78, fill=None)
    band(k, None, INK)


@nc("Rocky Mountain Elk Foundation")
def elk(k):
    k.face = k.lin([(0, "#3a9ad8"), (1, "#bfe2f2")])
    k.add(rect(6, 6, 288, 138, "none", rx=10, stroke="#ffffff", sw=2),
          mountains(90, "#5a7aa8", [(20, 30), (60, 46), (100, 34), (130, 20)]),
          path("M0 90 C40 84 80 96 120 92 L120 150 L0 150 Z", "#c8783a"), path("M0 112 C40 104 80 116 120 110 L120 150 L0 150 Z", "#8a4a22"),
          g(sh.buck("#6a3a1a", "#d9c4a0", "#c8a07a"), 10, 40, 1.05),
          rect(118, 40, 172, 76, "#ffffff", rx=8), rect(0, 118, 300, 26, "#e8dcc0"))
    k.head("ROCKY MOUNTAIN", 20, 12, "#1f2f6a", SANS, "900", 0.8, x=170)
    k.add(text(170, 34, "ELK FOUNDATION", 12, "#1f2f6a", "900", SANS, ls=.8))
    panel(k, "EF", x=118, y=40, w=172, h=76, fill=None, hollow=True)
    band(k, None, "#3a7ac8")


@nc("Save the Honey Bee (Full Color)")
def honey_bee_full(k):
    k.face = k.lin([(0, "#f2a42a"), (1, "#f2c85a")])
    cells = ""
    for r in range(8):
        for c in range(16):
            x, y = c * 20 + (10 if r % 2 else 0), r * 18
            cells += poly([(x + 10 * math.cos(math.radians(a)), y + 10 * math.sin(math.radians(a))) for a in range(30, 390, 60)],
                          "none", stroke="#e8842a", sw=1.4)
    k.add(cells, poly([(52, 44), (88, 64), (88, 100), (52, 120), (16, 100), (16, 64)], "#f2d23a", stroke="#c8822a", sw=2),
          "".join(ellipse(52 + 14 * math.cos(math.radians(a)), 82 + 14 * math.sin(math.radians(a)), 8, 5, "#3a7ad8", rotate=a)
                  for a in range(0, 360, 60)),
          g(sh.bee(), 32, 66, 1.4), rect(118, 40, 174, 76, "#ffffff", rx=10, opacity=.95))
    k.head("Save The Honey Bee", 26, 20, INK, CONDENSED, "700", 0.6, x=176)
    panel(k, "SB", x=118, y=40, w=174, h=76, fill=None, hollow=True)
    band(k, None, "#1f2f6a")


@nc("NC Sheriffs' Association")
def sheriffs(k):
    k.face = "#141414"
    k.add(rect(0, 0, 300, 8, "#2a6ab8"), nc_map(6, 66, 96, "#ffffff"),
          star(52, 80, 18, "#d9a62a", inner=.5, stroke="#7a5a14", sw=1), circle(52, 80, 7, "#e8c86a", stroke="#7a5a14", sw=1),
          rect(118, 40, 174, 76, "#ffffff", rx=8))
    k.add(text(56, 28, "North Carolina", 11, "#ffffff", "800", CONDENSED), text(56, 40, "Sheriffs' Association", 11, "#ffffff", "800", CONDENSED),
          text(52, 114, "Supporter", 12, "#ffffff", "800", SANS))
    panel(k, "SA", x=118, y=40, w=174, h=76, fill=None, hollow=True, side="L")
    band(k, None)


@nc("NC Society of Surveyors")
def surveyors(k):
    k.face = k.lin([(0, "#9ab8d8"), (1, "#d8e4ee")])
    k.add(rect(0, 0, 300, 32, "#2a5ab8"),
          # an anonymous surveyor at a tripod, in green silhouette
          circle(38, 56, 6, "#3a7a3a"), path("M30 64 L46 64 L48 92 L44 118 L38 118 L38 96 L34 118 L28 118 L30 92 Z", "#3a7a3a"),
          path("M46 68 L56 64", "none", stroke="#3a7a3a", sw=3), rect(56, 58, 14, 8, "#3a7a3a"),
          line(62, 66, 52, 118, "#3a7a3a", 2), line(62, 66, 62, 118, "#3a7a3a", 2), line(62, 66, 74, 118, "#3a7a3a", 2),
          rect(118, 40, 174, 78, "#ffffff", rx=8), rect(0, 118, 300, 32, "#2a7a3a"))
    k.add(text(60, 46, "Following", 8, "#ffffff", "800", SANS), text(60, 55, "In Their", 8, "#ffffff", "800", SANS),
          text(60, 64, "Footsteps", 8, "#ffffff", "800", SANS))
    k.head("NC SURVEYORS", 24, 18, "#ffffff", SANS, "800", 2)
    panel(k, "LS", x=118, y=40, w=174, h=78, fill=None, hollow=True)
    band(k, None)


@nc("NC State Parks")
def state_parks(k):
    k.face = k.lin([(0, "#e8f2e8"), (1, "#b8d8c8")])
    k.add(path("M0 30 C60 20 120 34 180 24 C230 16 270 26 300 22 L300 0 L0 0 Z", "#3a7a3a"),
          path("M0 90 C30 80 60 86 110 84 L110 150 L0 150 Z", "#5a9ac8"),
          g(sh.canoe_people("#1a3a2a"), 40, 70, .55),
          circle(20, 64, 4, "#1a3a2a"), path("M16 70 L24 70 L26 90 L14 90 Z", "#1a3a2a"),
          circle(30, 68, 3, "#1a3a2a"), path("M27 72 L33 72 L34 88 L26 88 Z", "#1a3a2a"),
          rect(118, 42, 172, 76, "#ffffff", rx=10, opacity=.9), rect(0, 118, 300, 32, "#7ab8d8"))
    k.add(text(74, 38, "Naturally Wonderful", 9, "#3a5a3a", "700", SCRIPT), text(74, 54, "STATE", 15, "#2a5ab8", "700", SERIF),
          text(74, 70, "PARKS", 15, "#2a5ab8", "700", SERIF))
    panel(k, "SP", x=118, y=42, w=172, h=76, fill=None)
    band(k, None)


@nc("Support Our Troops")
def support_our_troops(k):
    k.face = "#ffffff"
    k.add(path("M0 0 L300 0 L300 34 C200 40 100 28 0 38 Z", k.lin([(0, "#ffffff"), (.5, "#e8eef8"), (1, "#3a5ab8")], x2=1, y2=0)),
          "".join(rect(10, 52 + i * 8, 76, 4, "#d02a2a") for i in range(7)), rect(10, 50, 32, 26, "#1f3a8a"),
          "".join(star(15 + (i % 4) * 8, 55 + (i // 4) * 8, 2.4, "#ffffff") for i in range(8)),
          # a soldier holding a child, in silhouette
          g(sh.soldier_child("#1f3a8a"), 30, 54, 1.0),
          text(48, 116, "SupportOurTroops.org", 6, INK, "700", SANS))
    k.head("Support Our Troops!", 26, 20, "#d02a2a", SCRIPT, "700", 0.4, x=156)
    k.serial(196, 112, 74, "#ffffff", chars="0000", sx=.6, stroke=BLUE, sw=7)
    k.over(g(vstack(272 / .8, 68, "US", 34, BLUE, family=CONDENSED, gap=.95), 0, 0, .8, 1))
    band(k, None, "#d02a2a")


@nc("NC Tennis Foundation")
def tennis(k):
    k.face = "#1f2f6a"
    k.add(path("M0 18 L120 150 L80 150 L0 60 Z", "#7ab8e0"), path("M0 0 L40 0 L300 120 L300 150 L250 150 Z", "#2a4a9a", opacity=.6),
          circle(30, 82, 30, "#c8d83a"), path("M6 64 C22 76 22 92 8 104 M54 60 C40 72 40 94 54 106", "none", stroke="#ffffff", sw=2.4),
          rect(116, 38, 176, 78, "#ffffff", rx=8), rect(0, 118, 300, 32, "#ffffff"))
    k.head("PLAY TENNIS", 26, 19, "#e8e04a", SANS, "900", 1.2)
    panel(k, "TF", x=116, y=38, w=176, h=78, fill=None)
    band(k, None, "#1f2f6a", y=120)


@nc("NC Trout Unlimited")
def trout_unlimited(k):
    k.face = k.lin([(0, "#3a5a2a"), (.4, "#5a7a3a"), (1, "#2a4a2a")])
    k.add(path("M0 0 L300 0 L300 30 C200 26 100 34 0 30 Z", "#4a7aa8", opacity=.6),
          # a brook trout's head facing out
          path("M6 120 C0 90 10 60 36 50 C60 44 84 56 92 74 C96 90 88 108 74 120 Z", "#8a6a2a"),
          path("M20 104 C30 112 60 114 78 104 C70 118 30 120 20 104 Z", "#e8642a"),
          "".join(circle(x, y, 2.4, "#f2d23a") for x, y in ((30, 70), (44, 62), (58, 66), (24, 86), (70, 78), (40, 82))),
          circle(66, 70, 5, "#f2d23a"), circle(66, 70, 2.4, "#141414"),
          rect(116, 40, 176, 78, "#ffffff", rx=10))
    k.head("Back the Brookie", 24, 16, "#e8e8d8", SERIF, "700", 0.4, x=176)
    panel(k, "TU", x=116, y=40, w=176, h=78, fill=None, hollow=True)
    band(k, None, "#ffffff", stroke="#2a3a2a")


@nc("National Wild Turkey Federation")
def wild_turkey(k):
    k.face = "#ffffff"
    k.add(rect(0, 0, 300, 32, k.lin([(0, "#2a6ab8"), (1, "#5a9ad8")], x2=1, y2=0)),
          g(sh.turkey(), 6, 56, .85),
          "".join(circle(x, y, 5, "#ffffff", stroke="#c8c8c8", sw=.8) + circle(x, y, 1.4, "#8a6a2a")
                  for x, y in ((14, 44), (28, 40), (40, 48), (56, 42))),
          path("M10 46 C30 42 50 44 62 40", "none", stroke="#5a3a1a", sw=1.4),
          text(66, 110, "NWTF", 10, INK, "900", SANS), rect(0, 118, 300, 32, "#2a7a3a"))
    k.head("Working for the Wild Turkey", 22, 14, "#ffffff", SERIF, "400", 0.4, style="italic", x=160)
    panel(k, "WT", x=106, y=38, w=186, h=78, fill=None, side="L")
    band(k, None)


@nc("NC Wildlife Habitat Foundation")
def wildlife_habitat(k):
    k.face = k.lin([(0, "#cfcfa8"), (1, "#9a9a6a")])
    k.add(ellipse(56, 82, 46, 34, "#6a4a2a"), ellipse(56, 82, 38, 27, "#e8e0c0"),
          ellipse(56, 88, 9, 12, "#8a5a2a"), path("M44 78 C48 70 64 70 68 78 Z", "#5a3a1a"),
          path("M66 70 C76 58 88 62 86 72", "none", stroke="#3a6a2a", sw=3),
          rect(122, 40, 170, 78, "#ffffff", rx=10), rect(0, 118, 300, 32, "#3a5a2a"))
    k.head("\"Don't Let The Dream Die\"", 26, 17, INK, OLDSERIF, "400", 0.4, style="italic", x=156)
    panel(k, "WH", x=122, y=40, w=170, h=78, fill=None)
    band(k, None)


# ------------------------------------------------------------------ NASCAR theme plates
# All share a white-and-grey base with a checkered flag, a black NASCAR bar
# up top and black dies. The left panel changes.

def nascar(k, letters, left="", stripe=None, panel_fill="#141414"):
    k.face = k.lin([(0, "#f4f4f4"), (1, "#d8d8d8")])
    k.add(rect(4, 4, 292, 142, "none", rx=12, stroke="#8a8a8a", sw=1.4),
          "".join(rect(100 + (i % 6) * 12, 20 + (i // 6) * 12, 12, 12, "#c8c8c8") for i in range(48) if (i + i // 6) % 2 == 0))
    if panel_fill:
        k.add(rect(4, 4, 90, 112, panel_fill, rx=10))
    if stripe:
        k.add(rect(90, 4, 6, 112, stripe))
    k.add(left)
    k.add(rect(146, 8, 92, 18, "#141414", rx=3),
          "".join(rect(152 + i * 5, 11, 3, 12, c) for i, c in enumerate(("#f2c230", "#d02a2a", "#3a6ad8"))),
          text(204, 22, "NASCAR", 12, "#ffffff", "900", SANS, style="italic"))
    k.add(circle(110, 16, 3, "#141414"), circle(262, 16, 3, "#141414"))
    k.serial(186, 112, 80, INK, chars="0000", sx=.62)
    k.over(g(vstack(272 / .8, 70, letters, 40, INK, family=CONDENSED, gap=.92), 0, 0, .8, 1))
    k.tag("NORTH CAROLINA", 140, 24, INK, SANS, "900", 0.4, fit=250)


def scribble(x, y, c="#ffffff"):
    """A generic signature-like flourish, not anyone's signature."""
    return path(f"M{x} {y} c6 -10 10 6 16 -4 s8 6 14 -2 s6 4 12 -3 s8 2 14 -2", "none", stroke=c, sw=1.4, cap="round")


@nc("Denny Hamlin #11")
def hamlin(k):
    nascar(k, "DH", text(48, 82, "11", 46, "#ffffff", "900", SANS, style="italic", stroke="#d02a2a", sw=1.4) + scribble(18, 104),
           stripe="#f26a1e")


@nc("Kevin Harvick #4")
def harvick(k):
    nascar(k, "KH", path("M4 14 L94 4 L94 116 L4 116 Z", "#d02a2a") +
           text(48, 86, "4", 60, "#ffffff", "900", SANS, style="italic", stroke="#141414", sw=1.4) + scribble(18, 104),
           panel_fill=None)


@nc("Charlotte Motor Speedway")
def charlotte_speedway(k):
    k.face = k.lin([(0, "#2a3a6a"), (.5, "#3a4a7a"), (1, "#8a8a9a")])
    k.add(rect(4, 4, 292, 142, "none", rx=12, stroke="#8a8a8a", sw=1.4),
          path("M0 70 C80 60 160 64 300 60 L300 150 L0 150 Z", "#5a5a62"),
          "".join(rect(10 + i * 22 - (i % 3) * 4, 74 + i * 5, 22, 10, c, rx=3) for i, c in
                  enumerate(("#d02a2a", "#ffffff", "#2a5ab8", "#f2c230", "#3a9a3a", "#ffffff"))),
          rect(116, 40, 176, 78, "#ffffff", rx=10, opacity=.95), rect(140, 6, 100, 22, "#ffffff", rx=4),
          text(196, 22, "CHARLOTTE", 12, "#1f2f6a", "900", SANS, style="italic"),
          circle(152, 17, 7, "#d02a2a"), circle(152, 17, 4, "#2a5ab8"))
    k.serial(190, 112, 76, INK, chars="0000", sx=.6)
    k.over(g(vstack(270 / .8, 68, "RC", 34, INK, family=CONDENSED, gap=.95), 0, 0, .8, 1))
    k.tag("NORTH CAROLINA", 140, 24, INK, SANS, "900", 0.4, fit=250)


@nc("Dale Earnhardt Hall of Fame")
def earnhardt_hof(k):
    nascar(k, "DE", path("M30 40 L36 30 L42 40 L44 62 L60 62 L56 80 L36 80 L30 62 Z", "#d02a2a") + circle(36, 24, 6, "#d02a2a") +
           path("M24 44 L14 30 M48 44 L60 28", "none", stroke="#d02a2a", sw=4, cap="round") +
           rect(16, 84, 64, 10, "#d02a2a") + text(48, 92, "HALL OF FAME", 7, "#ffffff", "900", SANS) + scribble(20, 106),
           stripe="#d02a2a")


@nc("NASCAR Ford Racing")
def ford_racing(k):
    nascar(k, "FR", ellipse(48, 70, 34, 15, "#1f3a8a", ) + ellipse(48, 70, 31, 12, "none") +
           text(48, 76, "Ford", 17, "#ffffff", "700", SCRIPT) + text(48, 100, "RACING", 14, "#d02a2a", "900", SANS, style="italic"),
           panel_fill=None)


@nc("NASCAR Race Fan")
def race_fan(k):
    k.face = k.lin([(0, "#cfe4f2"), (1, "#e8eef2")])
    k.add(rect(4, 4, 292, 142, "none", rx=12, stroke="#8a8a8a", sw=1.4),
          path("M0 40 L120 30 L120 46 L0 56 Z", "#8a8a9a"), "".join(line(8 + i * 10, 52 - i, 8 + i * 10, 40 - i, "#5a5a62", 1) for i in range(12)),
          path("M6 96 C12 78 40 70 70 72 L100 78 C112 82 114 94 108 104 L14 108 Z", "#ffffff", stroke="#2a3a8a", sw=1.6),
          path("M30 78 L60 74 L72 84 L36 88 Z", "#3a5ab8"), path("M10 98 L108 96 L106 104 L12 106 Z", "#d02a2a"),
          circle(30, 106, 8, "#141414"), circle(90, 104, 8, "#141414"),
          path("M150 60 C180 50 210 56 240 52 L240 64 L150 70 Z", "#d02a2a", opacity=.5),
          rect(116, 40, 176, 78, "#ffffff", rx=10, opacity=.92),
          rect(178, 8, 92, 18, "#141414", rx=3), "".join(rect(184 + i * 5, 11, 3, 12, c) for i, c in enumerate(("#f2c230", "#d02a2a", "#3a6ad8"))),
          text(236, 22, "NASCAR", 12, "#ffffff", "900", SANS, style="italic"))
    k.serial(190, 112, 76, INK, chars="0000", sx=.6)
    k.over(g(vstack(270 / .8, 68, "RF", 34, INK, family=CONDENSED, gap=.95), 0, 0, .8, 1))
    k.tag("NORTH CAROLINA", 140, 24, INK, SANS, "900", 0.4, fit=250)


@nc("NASCAR")
def nascar_generic(k):
    swoosh = "".join(path(f"M4 {26 + i * 12} C30 {18 + i * 12} 60 {18 + i * 12} 92 {30 + i * 12} L92 {40 + i * 12} "
                          f"C60 {28 + i * 12} 30 {28 + i * 12} 4 {36 + i * 12} Z", c)
                     for i, c in enumerate(("#f2c230", "#d02a2a", "#3a6ad8", "#3a9a3a", "#3ab8d8")))
    nascar(k, "NR", swoosh + "".join(rect(4 + (i % 7) * 12, 88 + (i // 7) * 12, 12, 12, "#141414") for i in range(21) if (i + i // 7) % 2 == 0),
           panel_fill=None)


@nc("NASCAR Hall of Fame")
def nascar_hof(k):
    nascar(k, "HF", path("M18 40 L78 40 L74 92 C66 100 56 104 48 106 C40 104 30 100 22 92 Z", "#1f3a8a", stroke="#ffffff", sw=2) +
           text(48, 66, "HALL", 15, "#ffffff", "900", SANS, style="italic") + text(48, 76, "OF", 7, "#ffffff", "900", SANS) +
           text(48, 92, "FAME", 15, "#ffffff", "900", SANS, style="italic"), stripe="#2a5ab8")


@nc("Richard Petty Historic")
def petty(k):
    figure = (circle(48, 66, 26, "#4b2a84") + circle(48, 62, 9, "#e8c4a0") +
              path("M30 56 C34 44 62 44 66 56 L74 58 L22 58 Z", "#2a1a4a") + path("M34 78 C38 70 58 70 62 78 L62 88 L34 88 Z", "#ffffff"))
    nascar(k, "RP", figure + scribble(20, 104, "#1f3a8a"), stripe="#d02a2a", panel_fill="#3ab8e8")


_ = (BRUSH, hills, star, CONDENSED)
