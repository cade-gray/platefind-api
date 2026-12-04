"""Pennsylvania specialty plates, drawn against PennDOT's plate catalog
(pa.gov/services/dmv). Since 2025 most are on the Liberty Bell base: cream
face with a faint Liberty Bell behind a navy serial, PENNSYLVANIA in red
condensed serif across the top, the sponsor's picture in a square at left,
two big stacked letters on one side of the number, and the cause in red
along the bottom between two small rings. A few keep the older blue-band
base: blue top band, white field, yellow bottom band."""

import math

from kit import (BLOCK, CONDENSED, OLDSERIF, SANS, SCRIPT, SERIF, circle, drawn, ellipse, g, line, mountains, path,
                 pine, poly, rect, star, text)
import shapes as sh

PA = "Pennsylvania"
CREAM = "#f6f2dc"
RED = "#a8202e"
NAVY = "#123a6a"
BLUEBAND = "#0f4c8a"
YELLOW = "#f7d21e"


def pa(design):
    return drawn(PA, design)


def liberty_bell(cx, cy, s, c="#c9ccc8", opacity=.55):
    """The Liberty Bell hanging from its yoke, with the crack, about 70s
    wide, centred on (cx, cy)."""
    body = (rect(-22, -48, 44, 7, c, rx=2) + rect(-3, -41, 6, 7, c) + circle(0, -32, 5, c) +
            path("M-12 -30 C-14 -36 14 -36 12 -30 C14 -14 18 4 28 18 C30 22 26 26 20 26 L-20 26 C-26 26 -30 22 -28 18 "
                 "C-18 4 -14 -14 -12 -30 Z", c) +
            path("M-28 20 C-14 24 14 24 28 20", "none", stroke="#aeb2ae", sw=1.6) +
            path("M-3 -22 L2 -8 L-3 4 L3 16 L0 24", "none", stroke="#8e938e", sw=1.8))
    return f'<g transform="translate({cx} {cy}) scale({s})" opacity="{opacity}">{body}</g>'


def ring(x, y, c=RED):
    return circle(x, y, 3.4, "none", stroke=c, sw=1.2)


def bell_base(k, tag, letters, picture="", side="right", serial="0000", tag_size=17):
    """The Liberty Bell base. `letters` are the two big stacked plate letters;
    with side="right" they sit right of the number, otherwise left of it."""
    k.face = CREAM
    k.add(liberty_bell(158 if side == "right" else 200, 84, 1.15), ring(76, 12), ring(240, 12), picture)
    k.head("PENNSYLVANIA", 33, 24, RED, OLDSERIF, "700", 1.2, x=170, sx=.85)
    die = dict(fill=NAVY, sx=.52, family=SANS, weight="800")
    if side == "right":
        k.serial(152, 114, 82, chars=serial, **die)
        sample_x, letter_x = 222, 262
    else:
        k.serial(204, 114, 82, chars=serial, **die)
        sample_x, letter_x = 272, 122
    for i, ch in enumerate("SAMPLE"):
        k.over(text(sample_x, 54 + i * 11, ch, 10, NAVY, "800", SANS))
    for i, ch in enumerate(letters):
        k.over(text(letter_x, 74 + i * 38, ch, 40, NAVY, "800", SANS, sx=.85))
    k.tag(tag, 140, tag_size, RED, OLDSERIF, "400", 0.2, x=170, sx=.82, fit=210)
    k.add(ring(54, 136), ring(288, 136))


def band_base(k, tag, letters, picture="", tag_family=SANS, tag_style=None, serial="0000", side="left"):
    """The blue-band base: blue top band with PENNSYLVANIA, white field,
    yellow bottom band."""
    k.face = "#ffffff"
    k.add(rect(0, 0, 300, 40, BLUEBAND), rect(0, 112, 300, 38, YELLOW), rect(4, 4, 292, 142, "none", rx=12, stroke=BLUEBAND, sw=4),
          picture)
    k.head("PENNSYLVANIA", 30, 22, "#ffffff", SANS, "600", 1)
    size = 36 if len(letters) < 3 else 26
    lx, sx_, smp = (136, 210, 276) if side == "left" else (262, 162, 226)
    for i, ch in enumerate(letters):
        k.over(text(lx, 72 + i * (size - 2), ch, size, BLUEBAND, "800", SANS, sx=.85))
    k.serial(sx_, 108, 76, BLUEBAND, chars=serial, sx=.52, weight="800")
    for i, ch in enumerate("SAMPLE"):
        k.over(text(smp, 52 + i * 10, ch, 9, BLUEBAND, "800", SANS))
    k.tag(tag, 138, 20, NAVY, tag_family, "800", 0.6, tag_style, x=150)


def square(x, y, w, h, body, bg="none"):
    return rect(x, y, w, h, bg) + body


# ------------------------------------------------------------------ plates

@pa("USA Semiquincentennial special fund")
def semiquincentennial(k):
    pic = (circle(56, 80, 30, "#ffffff", stroke="#c8202e", sw=2) +
           "".join(path(f"M28 {80 + i * 7} C40 {74 + i * 7} 60 {86 + i * 7} 84 {78 + i * 7}", "none",
                        stroke="#c8202e" if i % 2 == 0 else "#1f3a8a", sw=3) for i in range(3)) +
           liberty_bell(56, 82, .55, "#3a3a3a", 1) +
           text(56, 56, "1776-2026", 8, "#c8202e", "700", SERIF) + text(56, 116, "250 YEARS", 7, "#c8202e", "700", SERIF) +
           star(30, 70, 4, "#1f3a8a") + star(82, 70, 4, "#1f3a8a"))
    band_base(k, "LET FREEDOM RING", "FR", pic, side="right")
    k.add(path("M14 12 L32 12 L34 16 L34 24 L14 24 Z", "none", stroke="#ffffff", sw=1.4))


@pa("Honoring Our Veterans")
def honoring_veterans(k):
    flag = ("".join(rect(18, 50 + i * 5, 50, 2.6, "#c8202e") for i in range(7)) + rect(18, 50, 22, 18, "#1f3a8a") +
            "".join(star(22 + (i % 3) * 7, 54 + (i // 3) * 6, 2, "#ffffff") for i in range(6)))
    bell_base(k, "HONORING OUR VETERANS", "HV", flag + g(sh.eagle_head("#e8e4d8", "#f4f2ec", "#f2c230"), 30, 64, .9))


@pa("Hunting Heritage")
def hunting_heritage(k):
    pic = (circle(46, 84, 32, "#c86a2a") + circle(46, 84, 25, "#eef0e0") + g(sh.buck("#7a5a3a", "#d8c4a0"), 18, 58, .82) +
           text(46, 58, "HUNTING HERITAGE", 4.6, "#ffffff", "800", SANS))
    bell_base(k, "PENNSYLVANIA HUNTING HERITAGE", "HT", pic, tag_size=15)


@pa("Share the Road")
def share_the_road(k):
    pic = (path("M24 58 L48 44 L72 58 M30 62 L48 52 L66 62", "none", stroke="#141414", sw=3) +
           circle(34, 80, 8, "none", stroke="#141414", sw=2.4) + circle(62, 80, 8, "none", stroke="#141414", sw=2.4) +
           path("M34 80 L44 68 L56 68 L62 80 M44 68 L50 80 L56 68 M42 64 L48 64", "none", stroke="#141414", sw=2) +
           text(48, 102, "ALLOW 4", 9, BLUEBAND, "800", SANS) + text(48, 111, "FEET TO PASS", 8, BLUEBAND, "800", SANS))
    band_base(k, "SHARE THE ROAD", "BK", pic)


@pa("Preserve Our Heritage")
def preserve_heritage(k):
    pic = (circle(46, 84, 30, k.lin([(0, "#8ac8ea"), (.55, "#d8eef8"), (.56, "#5aa04a"), (1, "#3f8a3a")])) +
           g(sh.barn("#b8282a", "#7a7a7a"), 22, 66, .82) + rect(22, 92, 26, 10, "#8a8a80"))
    bell_base(k, "PRESERVE OUR HERITAGE", "PH", pic)


@pa("Wild Resource Conservation")
def wild_resources(k):
    pic = (rect(14, 50, 60, 66, "#bfe0f0") +
           path("M18 90 C24 78 40 74 54 80 C64 84 70 92 68 100 C60 104 50 100 44 96 C36 102 26 104 18 100 Z", "#8a8460") +
           path("M54 80 C60 72 70 74 72 80 C70 86 62 86 56 84 Z", "#8a8460") +
           "".join(circle(30 + i * 7, 86 + (i % 2) * 4, 1.6, "#5a5440") for i in range(5)) +
           text(42, 60, "EASTERN", 5.5, "#141414", "800", SANS) + text(42, 67, "HELLBENDER", 5.5, "#141414", "800", SANS))
    bell_base(k, "CONSERVE WILD RESOURCES", "RC", pic, side="left")


@pa("Pennsylvania Zoological Council")
def zoo(k):
    bell_base(k, "SUPPORT YOUR ZOO", "PZ", rect(10, 48, 64, 66, "#5a4a2a") + g(sh.tiger_face(), 10, 48, .8))


@pa("PA Sportsman")
def sportsman(k):
    pic = (poly([(14, 50), (72, 50), (76, 64), (70, 76), (72, 92), (44, 112), (16, 92), (18, 76), (12, 64)],
                k.lin([(0, "#8ad0f0"), (.5, "#bfe6f6"), (.51, "#3f8a3a"), (1, "#2f6a2a")]), stroke="#141414", sw=1.4) +
           circle(58, 60, 6, "#f2c230") + pine(24, 84, 22, "#1f4a2a") + pine(34, 82, 18, "#1f4a2a") +
           path("M18 92 C34 86 52 90 72 86 L72 96 C52 100 34 96 18 100 Z", "#3a8ad0") +
           ellipse(46, 92, 12, 2.6, "#c8282a") + g(sh.buck("#6b4a2a", "#d8c4a0"), 48, 72, .34))
    bell_base(k, "PA SPORTSMAN", "PS", pic)


@pa("Pollinator Habitat")
def pollinator(k):
    pic = (rect(12, 50, 62, 64, k.lin([(0, "#7ac0e8"), (1, "#dff0f8")])) +
           line(40, 114, 40, 80, "#4a8a3a", 2.4) +
           "".join(ellipse(40 + 12 * math.cos(math.radians(a)), 84 + 12 * math.sin(math.radians(a)), 9, 3.2, "#e88ab8",
                           rotate=a) for a in range(0, 360, 30)) + circle(40, 84, 7, "#8a4a1a") +
           g(sh.bee(), 26, 70, .6) + g(path("M30 22 C20 0 0 2 4 16 C6 24 16 26 30 22 Z", "#e8862a", stroke="#1c1c1c", sw=1.6) +
                                       path("M30 22 C40 0 60 2 56 16 C54 24 44 26 30 22 Z", "#e8862a", stroke="#1c1c1c", sw=1.6),
                                       40, 48, .6))
    bell_base(k, "POLLINATOR HABITAT", "PC", pic, side="left")


@pa("Pennsylvania Monuments")
def monuments(k):
    pic = (rect(12, 50, 62, 64, k.lin([(0, "#8ac0e8"), (1, "#e8f2f8")])) + rect(12, 104, 62, 10, "#5a8a3a") +
           rect(24, 80, 38, 24, "#d8d8d0") + "".join(rect(26 + i * 7, 82, 3, 20, "#b8b8b0") for i in range(5)) +
           path("M28 80 C28 66 58 66 58 80 Z", "#d8d8d0") + rect(40, 56, 6, 12, "#d8d8d0") + circle(43, 54, 3, "#b8b8b0"))
    bell_base(k, "Gettysburg 1863", "GB", pic)
    k.top[-1] = text(170, 140, "Gettysburg 1863", 17, RED, "700", OLDSERIF, "middle", 1.6)


@pa("In God We Trust")
def in_god_we_trust(k):
    pic = (ellipse(44, 80, 26, 32, "#ffffff", ) + ellipse(44, 80, 26, 32, "none") +
           path("M44 48 C30 48 22 60 22 80 C22 100 30 112 44 112 C58 112 66 100 66 80 C66 60 58 48 44 48 Z", "#f2f6fa",
                stroke=BLUEBAND, sw=2) +
           g(sh.eagle_head("#4a3222", "#f4f2ec", "#f2b62a"), 26, 52, .62) +
           rect(24, 96, 40, 8, "#f2c230", rx=2) + text(44, 102, "In GOD We Trust", 4.5, "#141414", "700", SERIF))
    band_base(k, "In God We Trust", "GT", pic, tag_family=SCRIPT)


@pa("Gold Star Family")
def gold_star(k):
    band_base(k, "GOLD STAR FAMILY", "GSF", star(48, 78, 26, k.rad([(0, "#f2d27a"), (1, "#c89a2a")])), serial="000")


@pa("Purple Heart")
def purple_heart(k):
    pic = (rect(30, 46, 26, 26, "#5a2a8a") + rect(30, 46, 4, 26, "#ffffff") + rect(52, 46, 4, 26, "#ffffff") +
           path("M43 80 C34 70 20 76 24 90 L43 114 L62 90 C66 76 52 70 43 80 Z", "#6a2a9a", stroke="#d4a02a", sw=3) +
           ellipse(43, 92, 5, 8, "#d4a02a"))
    bell_base(k, "COMBAT WOUNDED VETERAN", "PH", pic, side="left")


@pa("U.S. Marine Corps Veteran")
def marine_veteran(k):
    # a generic eagle, globe and anchor in a red ring, not the USMC emblem
    pic = (circle(46, 82, 30, "#c8202e") + circle(46, 82, 24, "#f2d27a") +
           circle(46, 86, 12, "none", stroke="#8a6a1a", sw=2) + line(34, 86, 58, 86, "#8a6a1a", 1.4) +
           line(46, 70, 46, 104, "#2a2a2a", 2.4) + path("M38 100 C42 106 50 106 54 100", "none", stroke="#2a2a2a", sw=2) +
           path("M32 70 C38 64 44 66 46 70 C48 66 54 64 60 70", "none", stroke="#8a6a1a", sw=2.4))
    bell_base(k, "U.S. MARINE CORPS VETERAN", "MC", pic)


@pa("Penn State Alumni Association")
def penn_state(k):
    # plain shield in school colours, not the Nittany Lion mark
    pic = (path("M20 52 L72 52 L72 82 C72 98 58 108 46 114 C34 108 20 98 20 82 Z", "#1e407c") +
           text(46, 92, "PSU", 18, "#ffffff", "900", SERIF))
    bell_base(k, "PENN STATE ALUMNI ASSOCIATION", "PS", pic, side="left", tag_size=15)


@pa("University of Pittsburgh Alumni")
def pitt(k):
    bell_base(k, "UNIVERSITY OF PITTSBURGH", "UP", text(44, 96, "Pitt", 30, "#003594", "900", SERIF,
                                                          stroke="#ffb81c", sw=1.2), side="left", tag_size=15)


@pa("Fraternal Order of Police")
def fop(k):
    bell_base(k, "FRATERNAL ORDER OF POLICE", "FP", g(sh.badge_star("#1f3f8a", "#c8a43a"), 16, 52, 1.1), side="left",
              tag_size=15)


@pa("Flyers Charities")
def flyers(k):
    # orange disc with plain lettering, not the winged-P mark
    pic = circle(46, 84, 28, "#f74902") + circle(46, 84, 22, "#ffffff") + text(46, 94, "F", 30, "#141414", "900", SANS)
    bell_base(k, "FLYERS CHARITIES", "FL", pic, side="left")


@pa("Eagles Autism Foundation")
def eagles_autism(k):
    # a generic green wing and the foundation's bar-chart mark, not the team logo
    pic = (path("M14 80 C26 58 52 52 76 58 C64 62 56 66 50 72 C60 70 68 72 74 76 C60 78 50 82 44 88 C34 90 22 88 14 80 Z",
                "#004c54") + path("M22 78 C34 66 50 62 64 62", "none", stroke="#a5acaf", sw=1.6) +
           "".join(rect(18 + i * 5, 106 - i * 1.6, 3.6, 4 + i * 1.6, "#3aa04a") for i in range(10)) +
           text(46, 118, "EAGLES AUTISM", 6, "#004c54", "900", SANS))
    bell_base(k, "EAGLES AUTISM FOUNDATION", "EA", pic, serial="3000")


@pa("Pennsylvania Breast Cancer Coalition")
def breast_cancer(k):
    pic = path("M44 50 C32 50 30 64 36 74 L22 112 L32 114 L44 86 L56 114 L66 112 L52 74 C58 64 56 50 44 50 Z "
               "M44 58 C48 58 50 66 47 72 L44 78 L41 72 C38 66 40 58 44 58 Z", "#e84a8a")
    bell_base(k, "PA BREAST CANCER COALITION", "BC", pic, side="left", tag_size=15)


def otter(c="#4e3e2c", light="#cdbb92", dark="#2a2016"):
    """North American river otter sitting up on a bank, facing out: small
    flat head, tiny ears, long neck, pale throat, 110x130."""
    return (path("M34 130 C24 108 28 84 40 70 C42 58 44 46 48 38 C46 30 50 18 62 16 C74 16 80 28 78 36 "
                 "C82 46 84 58 86 70 C100 86 106 110 104 130 Z", c) +
            path("M52 40 C52 54 54 66 62 74 C70 66 72 54 72 40 C66 44 58 44 52 40 Z", light) +
            path("M46 82 C54 92 72 94 82 84 C84 100 80 118 72 130 L52 130 C46 116 44 98 46 82 Z", light, .45) +
            ellipse(50, 20, 2.4, 2, c) + ellipse(74, 20, 2.4, 2, c) +
            circle(55, 25, 2.4, dark) + circle(69, 25, 2.4, dark) + circle(55.6, 24.4, .8, "#ffffff") + circle(69.6, 24.4, .8, "#ffffff") +
            ellipse(62, 34, 9, 5.4, light) + ellipse(62, 31, 3.6, 2.4, dark) +
            path("M52 35 L40 33 M52 37 L40 39 M72 35 L84 33 M72 37 L84 39", "none", stroke=light, sw=.8) +
            path("M36 124 C28 126 28 130 36 130 M98 124 C106 126 106 130 98 130", "none", stroke=dark, sw=3.4, cap="round"))


@pa("Wild Resource Conservation: River Otter")
def river_otter(k):
    k.face = k.lin([(0, "#6aa8e0"), (.45, "#cfe4f2"), (.62, "#f2ead0"), (1, "#e8e0c8")])
    k.add(path("M0 92 C40 80 80 86 120 82 C160 78 200 86 240 80 L240 100 L0 100 Z", "#8a80b8", .8),
          circle(150, 96, 13, "#f08a2a"), rect(0, 96, 300, 12, "#2f6a3a"),
          "".join(pine(x, 104, 12 + (x * 7) % 12, "#1f4a2a") for x in range(0, 200, 7)),
          path("M0 104 L200 104 C170 116 120 124 60 126 L0 128 Z", k.lin([(0, "#3a7ad0"), (1, "#6aaae8")])),
          path("M150 150 C170 128 200 120 300 116 L300 150 Z", "#7a6a4a"),
          "".join(path(f"M{x} 150 C{x - 2} 110 {x + 2} 80 {x} {50 + (x * 3) % 20}", "none", stroke="#5a8a3a", sw=2) +
                  ellipse(x, 52 + (x * 3) % 20, 2.6, 9, "#7a5a2a") for x in (276, 286, 294)),
          path("M0 112 C10 100 14 90 12 76 M8 116 C14 104 20 96 22 86", "none", stroke="#5a8a3a", sw=1.6),
          g(otter(), 184, 20, 1.0))
    k.add(text(202, 66, "River Otter", 7, "#141414", "700", SERIF))
    k.head("Conserve Wild Resources", 26, 19, k.lin([(0, "#f2a01e"), (.5, "#e8642a"), (1, "#f2a01e")], x2=1, y2=0),
           SERIF, "700", 0.2, x=150, stroke="#1f2f6b", sw=.8)
    k.serial(108, 116, 88, "#2a4fae", chars="000", sx=.56, weight="800", stroke="#0f2a6a", sw=1.4)
    for i, ch in enumerate("RC"):
        k.over(text(30, 76 + i * 38, ch, 42, "#2a4fae", "800", SANS, sx=.85, stroke="#0f2a6a", sw=1.4))
    for i, ch in enumerate("SAMPLE"):
        k.over(text(184, 52 + i * 11, ch, 11, "none", "800", SANS, stroke="#2a4fae", sw=1))
    k.tag("PENNSYLVANIA", 136, 26, k.lin([(0, "#f7c23a"), (1, "#e8762a")]), SANS, "900", 0.8, x=152,
          stroke="#1f2f6b", sw=1.2)
