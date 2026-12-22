"""The rest of Arkansas's cause and group plates, from the Department of
Finance and Administration's plate pages. Group logos are never copied: each
becomes plain lettering or a generic picture (a hand, a clover, a paw)."""

import math
import re

from kit import OLDSERIF, SANS, SCRIPT, SERIF, circle, g, path, rect, star, text
from ar import INK, MAROON, NAVY, ar, bottom, diamond_base, frame, number, white_base
from ar_college import arc_text, dies, pair
from ar_orgs import state

WHITE = "#ffffff"
RED = "#d8202a"


def strip(k, fill="#ffffff", x=79, w=144, edge="#9a9a9a"):
    """The printed strip on the diamond base, between the bottom bolt holes."""
    k.over(rect(x, 121.5, w, 17, fill, rx=.6, stroke=edge, sw=.5))


def two_up(k, letters, chars, fill, letter_fill=None, x=96, x0=114, x1=286, w=18):
    pair(k, letters, x, letter_fill or fill, top=50, y=117, w=w)
    dies(k, chars, x0, x1, fill, y=117, cap=64)


@ar("Dr. Martin Luther King, Jr. Commission")
def king_commission(k):
    diamond_base(k)
    strip(k, "#2a4aa8", 74, 154, None)
    k.over(rect(76, 123, 150, 13.4, "#e8604a", rx=2),
           text(112, 128.6, "LIVE", 5, WHITE, "400", SANS), text(112, 134.4, "THE DREAM", 5, WHITE, "400", SANS),
           text(190, 128.6, "MAKE", 5, WHITE, "400", SANS), text(190, 134.4, "CHANGE HAPPEN", 5, WHITE, "400", SANS),
           circle(151, 129.8, 7.4, "#2a4aa8", stroke=WHITE, sw=.8), circle(151, 127.4, 2.4, WHITE), path("M147 135C147 131 155 131 155 135Z", WHITE))


def _hand(c=WHITE):
    """An open handprint, fingers spread, about 30x34."""
    out = path("M6 20C4 26 8 34 16 34C24 34 28 28 28 22L28 14C28 12 25 12 25 14L24 19L23 6C23 4 20 4 20 6L19 18L18 3C18 1 15 1 15 3"
               "L14 18L12 6C12 4 9 4 9 6L10 21L8 18C6 15 3 17 4 19Z", c)
    return out


@ar("Dyslexia Support")
def dyslexia(k):
    blue = "#14507a"
    white_base(k, None, head=blue)
    k.add(rect(14, 58, 44, 50, "#d8303a"), g(_hand(), 24, 66, 1.0, rotate=-10), text(22, 94, "1 in 5", 8, WHITE, "400", OLDSERIF, anchor="start"))
    two_up(k, "DG", "AAAA", blue, x=74, x0=92)
    bottom(k, "Dyslexia Support", "#1f6a9a", 104, 15, y=139)


@ar("Emergency Medical Services")
def ems(k):
    white_base(k, None, head="#2e2f7c")
    k.add(state("#ffffff", 10, 56, .74))
    outline = re.search(r"<path[^>]*/>", state("#000")).group(0)
    k.defs.append(f'<clipPath id="{k.id("st")}">{outline}</clipPath>')
    flag = "".join(rect(0, i * 10, 72, 5, RED) for i in range(7)) + rect(0, 0, 34, 32, "#2a3a8a")
    flag += "".join(star(5 + c * 8, 5 + r * 8, 2, WHITE) for c in range(4) for r in range(4))
    k.add(g(f'<g clip-path="url(#{k.id("st")})">{flag}</g>', 10, 56, .74), state("none", 10, 56, .74, "#5a5a5a", 1.6))
    for a in (0, 60, 120):
        k.add(g(rect(-3.6, -13, 7.2, 26, "#2a5ab0", rx=1), 37, 80, rotate=a))
    k.add(path("M37 70V91", "none", stroke=WHITE, sw=1.2), path("M34 74C40 76 34 80 40 82C34 84 40 86 36 88", "none", stroke=WHITE, sw=1))
    two_up(k, "EM", "ABWW", MAROON, x=84, x0=100, x1=286)
    bottom(k, "EMERGENCY MEDICAL SERVICES", "#2e2f7c", 140, 11, y=138.6, weight="900")


def _fire_cross():
    """A firefighter's cross: four broad flared arms in gold, red-rimmed, round a red centre disc, about 62x62."""
    arm = "M-7 -8L-17 -28C-10 -31 -4 -27 0 -31C4 -27 10 -31 17 -28L7 -8Z"
    out = "".join(g(path(arm, "#f2a81c", stroke="#b8201a", sw=1.6, join="round"), 0, 0, rotate=a) for a in (0, 90, 180, 270))
    out += "".join(g(path("M-4 -12L-9 -24M4 -12L9 -24", "none", stroke="#c86a10", sw=1), 0, 0, rotate=a) for a in (0, 90, 180, 270))
    out += circle(0, 0, 12, "#c8202a") + circle(0, 0, 9, "#f8d070")
    out += path("M-5 5L5 -5M-5 -5L5 5", "none", stroke="#8a2a10", sw=1.8) + path("M0 -7V7", "none", stroke="#8a2a10", sw=1.6)
    return out + path("M-3 -4C-3 -8 3 -8 3 -4H-3Z", "#8a2a10")


def firefighter(name, chars, line, line_fill):
    @ar(name)
    def draw(k):
        white_base(k, None, head=MAROON)
        k.add(g(_fire_cross(), 42, 86, 1.0))
        number(k, chars, 94, 282, "#1f3aa0", y=116, cap=60)
        bottom(k, line, line_fill, min(140, len(line) * 6.4), 11.6, x=164, y=138.6, weight="900")
    return draw


firefighter("Fire Fighter (Active)", "FD 987", "FIREFIGHTER", MAROON)
firefighter("Fire Fighter (Retired)", "FJ 786", "RETIRED FIREFIGHTER", RED)


def _square_compass(c="#8a6a1a"):
    """A carpenter's square and a pair of dividers, crossed, about 14x10."""
    return path("M1 9L7 1L13 9", "none", stroke=c, sw=1.4) + path("M2 4L7 10L12 4", "none", stroke=c, sw=1.4)


@ar("Freemason")
def freemason(k):
    diamond_base(k)
    strip(k)
    k.over(text(151, 134.6, "FREEMASON", 10.4, INK, "700", SANS, fit=84), g(_square_compass(), 90, 124.6), g(_square_compass(), 198, 124.6))


def _golfer(c="#1f8a4a"):
    """A golfer holding the finish of a swing, facing left, club over the shoulder, about 70x86 (generic silhouette)."""
    out = path("M44 12C44 5 50 2 55 4C60 7 60 15 55 18C50 21 44 18 44 12Z", c)
    out += path("M40 20C46 18 56 20 60 24L64 46L60 56H40C36 48 34 36 34 28C34 24 36 21 40 20Z", c)
    out += path("M40 24C32 22 26 14 24 6M42 28C34 28 28 22 24 12", "none", stroke=c, sw=6, cap="round")
    out += path("M24 8L2 30", "none", stroke=c, sw=2, cap="round") + path("M24 8L70 -2", "none", stroke=c, sw=2, cap="round")
    out += path("M40 54L30 86H40L48 64L50 86H60L60 54Z", c) + path("M26 86H42M48 86H62", "none", stroke=c, sw=3, cap="round")
    return out


@ar("Golf Association")
def golf(k):
    green = "#1f7a3a"
    k.add(rect(5, 5, 290, 120, WHITE, rx=5))
    frame(k, green, MAROON, box="#b4b4b4", hole_edge="#9a9a9a")
    k.add(g(_golfer(), 214, 32, 1.08))
    pair(k, "GA", 28, INK, top=56, y=118, w=17)
    dies(k, "AIT", 48, 166, MAROON, y=118, cap=62)
    bottom(k, "• GOLF THE NATURAL STATE •", WHITE, 148, 10, y=140, weight="900")


@ar("Hospice and Palliative Care")
def hospice(k):
    green = "#1f8a5a"
    white_base(k, None, head=green)
    for i in range(28):
        a = math.radians(i * 360 / 28)
        k.add(path(f"M{40 + 6 * math.cos(a):.1f} {86 + 6 * math.sin(a):.1f}L{40 + 24 * math.cos(a):.1f} {86 + 24 * math.sin(a):.1f}", "none",
                   stroke=("#3aa86a", "#8ad0a0")[i % 2], sw=2, cap="round"))
    k.add(circle(40, 86, 4, "#3aa86a"))
    two_up(k, "HP", "AAAA", INK, x=96, x0=114)
    bottom(k, "HOSPICE & PALLIATIVE CARE", "#5ab07a", 130, 9.6, y=138.6, family=OLDSERIF, weight="400")


@ar("Humane Society of the Ozarks")
def humane_ozarks(k):
    diamond_base(k, fill="#e0303a")
    strip(k, WHITE, 74, 154, "#cfcfcf")
    k.over(rect(78, 124, 12, 12, INK), path("M80 134L84 127L88 134Z", WHITE),
           text(94, 134.4, "Get Rescued", 9.4, INK, "700", SANS, anchor="start"),
           text(150, 134.6, "Adopt a Pet", 11, "#c8202a", "400", SCRIPT, anchor="start", style="italic"))


@ar("Little Rock Rangers Soccer Club")
def lr_rangers(k):
    white_base(k, None, head="#e0202a")
    k.add(circle(42, 86, 30, INK), circle(42, 86, 29, "none", stroke="#e0202a", sw=1.2),
          arc_text(42, 86, 22.6, "LITTLE ROCK", 7.4, WHITE, mid=-90, spread=150),
          arc_text(42, 86, 22.6, "RANGERS", 7.4, WHITE, mid=90, spread=96, inside=True),
          circle(42, 86, 14, WHITE), path("M32 92L38 80L42 86L46 78L52 92Z", INK), text(42, 99, "16", 5, "#e0202a", "700", SANS))
    two_up(k, "LR", "AAAA", INK, x=96, x0=114)
    bottom(k, "#LRRANGERS", "#e0202a", 102, 15, y=139.6, weight="900")


@ar("National Multiple Sclerosis Society")
def ms_society(k):
    diamond_base(k)
    strip(k, "#e8e4dc", 79, 144, "#c8c0b0")
    k.over(text(98, 133, "MS", 12, "#e8742a", "900", SANS, style="italic"),
           text(160, 130, "National Multiple Sclerosis Society", 7, "#3a3a3a", "400", SANS, fit=100),
           text(160, 136.6, "nationalMSsociety.org", 5.4, "#3a3a3a", "400", SANS))


@ar("National Wild Turkey Federation")
def nwtf(k):
    k.face = k.lin([(0, "#e8eef0"), (.5, "#b8c8b0"), (1, "#5a8a3a")])
    k.add(path("M0 60C40 50 80 56 120 54C180 50 240 56 300 52V150H0Z", "#9ab080", .7),
          "".join(path(f"M{x} 150L{x + (i % 3) - 1} {116 - (i * 7) % 18}", "none", stroke=("#4a8a2a", "#7ab04a", "#2a6a1a")[i % 3], sw=1.6)
                  for i, x in enumerate(range(0, 300, 3))))
    # a strutting gobbler facing left, fan raised behind
    fan = "".join(path(f"M64 106L{64 + 46 * math.cos(math.radians(a)):.1f} {106 + 46 * math.sin(math.radians(a)):.1f}", "none",
                       stroke=("#3a2a1a", "#6a4a2a")[n % 2], sw=7) for n, a in enumerate(range(190, 351, 12)))
    fan += "".join(circle(64 + 44 * math.cos(math.radians(a)), 106 + 44 * math.sin(math.radians(a)), 3.4, "#c8a878") for a in range(190, 351, 12))
    k.add(fan, path("M30 104C30 86 48 80 64 84C78 88 82 104 74 118C62 128 38 126 30 104Z", "#2a1e14"),
          "".join(path(f"M{x} {y}l6 3", "none", stroke="#8a7a3a", sw=1.4) for x, y in ((40, 96), (48, 104), (56, 98), (44, 112), (58, 110), (66, 100))),
          path("M36 100C30 90 24 84 22 74", "none", stroke="#c84a5a", sw=6, cap="round"), circle(20, 70, 6, "#a8c8e8"),
          path("M16 70L10 72L16 74Z", "#c8a070"), path("M20 76C18 84 20 90 22 94", "none", stroke="#c8202a", sw=3), circle(19, 69, 1.2, INK),
          path("M40 110L36 128", "none", stroke="#2a2a1a", sw=2.4))
    frame(k, "none", "#c8102e", box="#8a9a8a", hole_edge="#9a9a9a")
    pair(k, "BL", 116, WHITE, top=50, y=116, w=18, edge=INK, ew=1)
    dies(k, "NWTF", 134, 286, WHITE, y=116, cap=64, edge=INK, ew=1.4)
    k.over(text(72, 131, "NWTF", 7, WHITE, "900", SANS), text(108, 129, "SAVE", 4.4, WHITE, "700", SANS), text(108, 134, "THE", 4.4, WHITE, "700", SANS),
           text(144, 135, "HABITAT.", 13, WHITE, "900", SANS, fit=58), text(184, 129, "SAVE", 4.4, WHITE, "700", SANS),
           text(184, 134, "THE", 4.4, WHITE, "700", SANS), text(214, 135, "HUNT.", 13, WHITE, "900", SANS, fit=40))


@ar("Organ Donor Awareness")
def organ_donor(k):
    white_base(k, None, head="#c8202a")
    k.add(path("M30 60C22 60 20 72 28 80L44 104L50 98L36 80C40 72 38 62 30 60Z", "#3aa84a"),
          path("M30 60C38 62 40 72 34 82L18 104L12 98L28 76C22 70 24 62 30 60Z", "#2a8a3a"),
          path("M46 106C34 96 30 90 34 84C38 80 42 82 46 86C50 82 54 80 58 84C62 90 58 96 46 106Z", "#d8202a"))
    two_up(k, "OD", "AAAA", INK, x=88, x0=106)
    bottom(k, "Become an Organ Donor\u2014Give Hope", INK, 172, 13, y=139, family=SCRIPT, weight="400")


@ar("Realtor")
def realtor(k):
    blue = "#1f5ab8"
    white_base(k, None, head=MAROON)
    # a plain gold house tile in place of the association's block mark
    k.add(g(rect(-24, -24, 48, 48, "#c8902a", rx=3) + rect(-20, -20, 40, 40, "#e8b84a") +
            path("M-12 12V-2L0 -12L12 -2V12H4V2H-4V12Z", "#5a3a10"), 254, 88, rotate=-12))
    pair(k, "RA", 24, blue, top=52, y=118, w=16)
    dies(k, "CLG", 44, 196, blue, y=118, cap=62)
    bottom(k, "REALTOR", "#2a3a7a", 96, 14, x=150, y=140, family=SANS, weight="400")


@ar("Search and Rescue")
def search_rescue(k):
    white_base(k, None, head=NAVY)
    k.add(circle(40, 88, 26, "#e8c040"), circle(40, 88, 18, "#141414"), circle(40, 88, 16.6, "#e8c040"),
          arc_text(40, 88, 22, "ARKANSAS", 5, INK, mid=-90, spread=110), arc_text(40, 88, 22, "SEARCH AND RESCUE", 4.4, INK, mid=90, spread=150, inside=True),
          text(40, 93, "AR", 13, INK, "900", SANS))
    number(k, "SA 078", 86, 284, MAROON, y=116, cap=60)
    bottom(k, "SEARCH AND RESCUE", "#1f6ab0", 124, 13, x=164, y=139, weight="900")


@ar("Sheep Dog Impact Assistance")
def sheep_dog(k):
    diamond_base(k, sky="#8ae0ec")
    strip(k, "#d8e0e4", 79, 144, "#a8b0b4")
    for x, c in ((88, "#2a6a2a"), (102, "#1f2a5a"), (196, "#a8202a"), (212, "#1f5ab0")):
        k.over(circle(x, 130, 5, c, stroke="#5a5a5a", sw=.4), star(x, 130, 2.4, "#e8e0c0"))
    k.over(rect(114, 124.6, 14, 11, "#3a3a3a"), path("M116 132C120 126 124 126 126 130", "none", stroke=WHITE, sw=1.4),
           text(160, 131.6, "SHEEP DOG", 9.4, INK, "900", SANS, fit=58), text(160, 136, "IMPACT ASSISTANCE", 3.4, INK, "700", SANS, fit=42))


@ar("Support Animal Rescue and Shelters")
def animal_rescue(k):
    diamond_base(k)
    strip(k, WHITE, 74, 154, "#cfcfcf")
    k.over(rect(76, 123, 10, 13.4, "#8a2a1a"), text(157, 134.6, "SUPPORT ANIMAL RESCUE & SHELTERS", 10, "#c8202a", "900", SANS, fit=136))


def ellipse_paw(c):
    out = path("M0 6C-6 6 -8 12 -4 14C-2 15 2 15 4 14C8 12 6 6 0 6Z", c)
    return out + "".join(circle(x, y, 2, c) for x, y in ((-6, 2), (-2, -1), (2, -1), (6, 2)))


@ar("Support Spay or Neutering (North Little Rock Friends of Animals)")
def spay_neuter(k):
    diamond_base(k)
    strip(k, WHITE, 79, 144, "#cfcfcf")
    k.over(circle(100, 130, 6, WHITE, stroke="#5a5a5a", sw=.8), g(ellipse_paw("#5a5a5a"), 100, 128, .6),
           text(162, 134.4, "PLEASE SPAY OR NEUTER", 10, "#2a4aa8", "700", SANS, style="italic", fit=100))


@ar("University of Arkansas Agriculture 4-H")
def four_h(k):
    green = "#2aa84a"
    white_base(k, None, head=green)
    # a plain four-leaf clover (the 4-H emblem itself is protected and is not drawn)
    for a in (0, 90, 180, 270):
        k.add(g(path("M0 0C-14 -6 -16 -22 -6 -24C-2 -25 0 -22 0 -20C0 -22 2 -25 6 -24C16 -22 14 -6 0 0Z", green), 48, 86, 1.0, rotate=a))
    k.add(path("M48 86C50 98 56 106 62 110", "none", stroke=green, sw=2.4), text(26, 60, "UA", 7, "#8a1a2a", "700", SANS))
    pair(k, "4H", 108, green, top=52, y=114, w=18)
    dies(k, "AAAC", 126, 286, green, y=114, cap=62)
    bottom(k, "4-H Develops Arkansas Youth", INK, 150, 13, x=162, y=136, family=SERIF, weight="700", style="italic")
