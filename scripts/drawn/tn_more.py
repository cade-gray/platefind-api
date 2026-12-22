"""Tennessee causes, wildlife, arts, sports and college plates: the second half of
`tn.py`, split out in Dec 2026 when both halves were redrawn against the Department
of Revenue's gallery images."""

import math
import shapes as sh
from kit import (BLOCK, BRUSH, CONDENSED, OLDSERIF, SANS, SCRIPT, SERIF, SLAB, circle, decals, ellipse, g, hills, line, path, pine, poly, rect, star, text, tristar)
from tn import (TN, _college, letter, tn)


@tn("Pat Summitt Foundation")
def pat_summitt(k):
    k.face = "#ffffff"
    k.add(rect(0, 0, 300, 38, "#f28a1e"), rect(0, 122, 300, 28, "#f28a1e"), g(sh.figure(), 222, 44, 1.02),
          decals("#c4701e", bl=True, tr=False))
    k.head("TENNESSEE", 31, 27, "#ffffff", SANS, "700", 1.4)
    k.serial(108, 106, 64, "#141414", chars="0000")
    k.over(text(190, 72, "B", 21, "#141414", sx=.8), text(190, 98, "F", 21, "#141414", sx=.8))
    k.tag("Pat Summitt", 139, 18, "#1c1c1c", SCRIPT, "700", 0, x=140)
    k.tag("FOUNDATION", 147, 5.5, "#1c1c1c", SANS, "700", 2.4, x=150)


@tn("Phi Beta Sigma")
def phi_beta_sigma(k):
    k.face = "#f4f5f8"
    k.add(decals("#9aa3ad", bl=True), g(sh.crest("#2a4fae", "#ffffff"), 18, 46, .92))
    k.head("TENNESSEE", 33, 30, "#2a4fae", OLDSERIF, "400", 0.4)
    k.serial(182, 104, 66, "#141414", chars="PB000", sx=.66)
    k.add(rect(98, 118, 150, 26, "#2a4fae"))
    k.tag("PHI BETA SIGMA", 138, 17, "#ffffff", OLDSERIF, "400", 0.6, x=173, sx=.9)


@tn("Promote Peace")
def promote_peace(k):
    k.face = k.lin([(0, "#2a3a6a"), (.3, "#a85a6a"), (.5, "#f28a3a"), (.56, "#f7c25a"), (.6, "#c86a3a"),
                    (1, "#2a1a2a")])
    k.add(circle(176, 82, 10, "#ffe6a0"), rect(0, 86, 300, 40, "#f2a04a", opacity=.35),
          "".join(rect(160 + (i % 3) * 7, 88 + i * 4, 30 - i * 2, 1.4, "#ffe6a0", opacity=.6) for i in range(7)),
          "".join(pine(x, 88, 20 + (x * 13) % 22, "#1a1a2a") for x in range(0, 120, 9)),
          "".join(pine(x, 88, 14 + (x * 7) % 12, "#1a1a2a") for x in range(220, 300, 10)),
          rect(0, 118, 300, 32, "#1a1218", opacity=.6), decals("#6a5a6a", bl=True))
    k.head(TN, 32, 26, "#ffffff", SERIF, "700", 1.6, "italic")
    k.serial(176, 100, 46, "#ffffff", chars="0000", sx=.78)
    k.tag("PROMOTING PEACE", 140, 16, "#ffffff", SERIF, "700", 1.6, "italic")


@tn("Protecting Rivers and Clean Waters")
def protecting_rivers(k):
    k.face = k.lin([(0, "#e8f0ea"), (.5, "#a8d0b8"), (1, "#3f8a5a")])
    k.add(hills(80, "#5a9a6a", 8, 1.0, .7), path("M0 120 C80 100 200 116 300 96 L300 150 L0 150 Z", "#3aa04a"),
          path("M0 130 C80 112 200 126 300 108 L300 150 L0 150 Z", "#1f6fa8"),
          g(sh.canoe_people(), 0, 40, 1.05), rect(0, 128, 300, 22, "#1f4a7a", opacity=.5),
          decals("#5a8a6a", bl=True))
    k.head("TENNESSEE", 33, 30, "#ffffff", SANS, "500", 0.6, stroke="#2a6a4a", sw=1.4)
    k.add(rect(250, 12, 28, 24, "#ffffff", rx=3), text(264, 30, "16", 16, "#141414"))
    k.serial(206, 106, 64, "#141414", chars="0000", stack="RW")
    k.tag("Protecting Rivers and Clean Water", 143, 11, "#ffffff", SERIF, "400", 0.4)


@tn("Radnor Lake Preservation")
def radnor_lake(k):
    k.face = k.lin([(0, "#f4f6f8"), (.4, "#dbe8f2"), (.7, "#a8c8d8"), (1, "#7aa8c0")])
    k.add(circle(258, 70, 8, "#e85a3a"),
          path("M0 98 C60 70 130 60 190 74 C230 84 260 78 300 70 L300 104 L0 104 Z", "#4a8a5a"),
          path("M0 104 L300 104 L300 150 L0 150 Z", "#8ab8d0"),
          path("M0 104 C60 116 130 120 190 110 C230 104 260 108 300 112 L300 104 Z", "#3f7a4a", .4),
          path("M140 22 C160 18 190 20 210 26", "none", stroke="#c4c4c4", sw=1), decals("#9ab0c0", bl=True))
    k.head(TN, 32, 34, "#141414", BRUSH, "700", 0, "italic")
    k.tag("Preserving Natural Areas", 44, 7, "#141414", SERIF, "700", 0)
    k.serial(176, 108, 64, "#141414", chars="0000", stack="RL")
    k.tag("Radnor Lake", 140, 18, "#141414", BRUSH, "700", 0.4)


@tn("Regional One Health (Elvis Presley Trauma Center)")
def elvis_trauma(k):
    k.face = "#f6f6f6"
    k.add(g(sh.guitar_player("#2a2a2a"), 20, 42, 1.0), decals("#9aa3ad", tl=False, bl=False))
    k.add(text(48, 56, "Elvis Presley", 16, "#141414", "400", SCRIPT, rotate=-12))
    k.head("TENNESSEE", 30, 26, "#141414", SANS, "800", 2.4, x=176)
    k.serial(214, 108, 66, "#141414", chars="0000", stack="EP")
    k.tag("Elvis Presley Memorial Trauma Center", 133, 11, "#141414", CONDENSED, "700", 0, x=196, sx=.85)
    k.tag("Regional Medical Center at Memphis", 143, 6, "#141414", SANS, "700", 0.2, x=196)


@tn("Save the Bees")
def save_the_bees(k):
    k.face = k.lin([(0, "#f7e2a8"), (1, "#f2c25a")])
    for r in range(4):
        for c in range(14):
            x = c * 22 + (11 if r % 2 else 0)
            y = 40 + r * 19
            k.add(poly([(x + 11 * math.cos(math.radians(a)), y + 11 * math.sin(math.radians(a)))
                        for a in range(30, 390, 60)], "none", stroke="#e8b04a", sw=1.2))
    k.add(g(sh.iris("#7b4fb8", "#5a2f8a"), 4, 54, 1.4), g(sh.bee(), 80, 48, .9), g(sh.bee(), 250, 112, .8),
          circle(254, 74, 22, "none", stroke="#141414", sw=2), tristar(254, 74, 14, "#141414", "#f7d06a", "#141414"),
          text(254, 46, "HONEYBEE", 8, "#141414", "800", SERIF), text(256, 108, "TENNESSEE", 8, "#141414", "800", SERIF),
          decals("#c49a4a", bl=True, tr=False))
    k.head("TENNESSEE", 31, 26, "#141414", OLDSERIF, "700", 1)
    k.serial(160, 106, 64, "#141414", chars="000", stack="SH")
    k.tag("SAVE THE HONEY BEE", 140, 16, "#141414", OLDSERIF, "700", 0.6)


@tn("Service Dogs")
def service_dogs(k):
    k.face = "#ffffff"
    k.add(path("M0 0 L80 0 C60 30 70 60 60 150 L0 150 Z", "#d8282a", .9),
          path("M300 150 L200 150 C230 120 260 110 300 90 Z", "#2a4fae", .9),
          path("M0 110 C60 100 140 120 220 150 L0 150 Z", "#2a4fae", .9),
          g(sh.dog_head("#c8862a", "#8a5a1a"), 4, 24, 2.1), decals("#b8bec6", bl=False))
    k.head("TENNESSEE", 33, 28, "#141414", SANS, "800", 0.4, x=176)
    k.serial(186, 96, 46, "#2a2a2a", chars="0000", sx=.78)
    k.tag("Serving Wounded Veterans", 131, 11, "#ffffff", SERIF, "700", 0.4, stroke="#141414", sw=2.4)
    k.tag("Smoky Mountain Service Dogs", 143, 11, "#ffffff", SERIF, "700", 0.4, stroke="#141414", sw=2.4)


@tn("Share the Road")
def share_the_road(k):
    k.face = "#f6f7f5"
    k.add(g(sh.three_feet_sign(), 8, 50, 1.1), decals("#9aa3ad", bl=True, tl=False))
    k.head(TN, 34, 32, "#141414", SANS, "400", 0.4)
    k.add(text(272, 32, "13", 15, "#141414", "500"), rect(258, 14, 28, 24, "none", rx=3, stroke="#141414", sw=1))
    k.serial(212, 108, 66, "#141414", chars="0000", stack="SR")
    k.tag("Share the Road", 140, 19, "#141414", CONDENSED, "500", 0, "italic", x=180, sx=.9)


@tn("Small Mouth Bass")
def small_mouth_bass(k):
    k.face = k.lin([(0, "#8cc4ea"), (.6, "#d4ecf8"), (1, "#f2f8fc")])
    k.add(path("M0 120 C40 112 70 120 110 116", "none", stroke="#ffffff", sw=4),
          g(sh.bass(), 0, 64, 1.3), decals("#8ab0c8", bl=True))
    k.head(TN, 32, 30, "#141414", OLDSERIF, "700", 0.6)
    k.serial(204, 108, 66, "#141414", chars="0000", stack="SB")
    k.tag("Where Smallmouth is King", 140, 13, "#141414", SCRIPT, "700", 0, "italic", x=200)


@tn("Sons of Confederate Veterans")
def sons_confederate(k):
    k.face = "#f6f6f6"
    k.add(decals("#9aa3ad", bl=True), poly([(44, 46), (70, 72), (44, 98), (18, 72)], "#ffffff", stroke="#e2b53a", sw=4),
          rect(28, 56, 32, 32, "#c8322a"), line(28, 56, 60, 88, "#1f3f8a", 5), line(60, 56, 28, 88, "#1f3f8a", 5),
          line(28, 56, 60, 88, "#ffffff", 1), line(60, 56, 28, 88, "#ffffff", 1))
    k.head("TENNESSEE", 33, 30, "#a8242a", OLDSERIF, "400", 0.4)
    k.serial(160, 104, 64, "#141414", chars="0000")
    k.over(text(254, 72, "C", 21, "#141414", sx=.8), text(254, 98, "V", 21, "#141414", sx=.8))
    k.tag("SONS OF THE CONFEDERATE VETERANS", 122, 10, "#a8242a", CONDENSED, "500", 0.4, x=176, sx=.9)


@tn("Sportsman Wildlife Foundation")
def sportsman(k):
    k.face = k.lin([(0, "#e8c25a"), (.5, "#d8d07a"), (1, "#8ac04a")])
    k.add(path("M0 100 C80 90 200 96 300 90 L300 150 L0 150 Z", "#6aa83a"), g(sh.buck("#8a5a2a"), 10, 50, 1.2),
          decals("#a8a04a", bl=False))
    k.head(TN, 34, 32, "#141414", BRUSH, "700", 0, "italic", stroke="#f2a01e", sw=1.4)
    k.serial(200, 104, 62, "#141414", chars="0000", stack="00")
    k.tag("Sportsman", 140, 26, "#141414", BRUSH, "700", 0.4, x=176, stroke="#f2c25a", sw=1.4)


@tn("St. Jude Children's Research Hospital")
def st_jude(k):
    k.face = "#ffffff"
    k.add(rect(4, 4, 292, 142, "none", rx=11, stroke="#c8202e", sw=5),
          g(sh.praying_child("#c6c6c6"), 120, 38, 1.0),
          circle(66, 58, 5, "#c8202e"), path("M60 64 C58 72 60 82 66 84 L76 84 C76 76 72 66 66 64 Z", "#c8202e"),
          decals("#b8bec6", bl=True))
    k.head(TN, 32, 28, "#6a6a6a", SANS, "700", 0.4)
    k.add(text(62, 104, "St. Jude", 20, "#6a6a6a", "800", SANS))
    k.serial(220, 96, 44, "#2a2a2a", chars="0000", sx=.78)
    k.tag("Finding cures. Saving children.", 134, 12, "#6a6a6a", SANS, "600", 0, x=180)


@tn("Support Our Troops")
def support_troops(k):
    k.face = "#ffffff"
    k.add(path("M0 8 C80 22 200 18 300 0 L300 40 C200 50 100 52 0 40 Z", "#c8202e"),
          path("M0 26 C80 34 200 30 300 18 L300 32 C200 42 100 44 0 38 Z", "#1f3f8a"),
          "".join(star(220 + i * 18, 18 + (i % 2) * 8, 5, "#ffffff") for i in range(4)),
          rect(14, 54, 56, 52, "#ffffff", stroke="#9aa3ad", sw=1),
          "".join(rect(14, 54 + i * 7, 56, 3.5, "#c8202e") for i in range(8)), rect(14, 54, 26, 24, "#1f3f8a"),
          g(sh.soldier_child(), 18, 60, .85), decals("#9aa3ad", tl=False))
    k.head(TN, 34, 30, "#ffffff", BRUSH, "700", 0, "italic", stroke="#1f3f8a", sw=2.4)
    k.serial(200, 106, 64, "#141414", chars="0000", stack="US")
    k.tag("Support Our Troops!", 141, 20, "#c8202e", BRUSH, "700", 0, "italic")


@tn("Tennesseans for the Arts")
def tn_for_arts(k):
    k.face = k.lin([(0, "#7ac8c0"), (1, "#a8dcd0")])
    for i in range(12):
        a = math.radians(-90 + i * 30)
        k.add(poly([(60, 72), (60 + 200 * math.cos(a - .1), 72 + 200 * math.sin(a - .1)),
                    (60 + 200 * math.cos(a + .1), 72 + 200 * math.sin(a + .1))], "#ffffff", .18))
    k.add(circle(60, 72, 42, "#f2e23a"), text(46, 96, "A", 52, "#d8282a", "900", BLOCK),
          text(66, 100, "R", 48, "#2f8a3a", "900", BLOCK), text(84, 92, "T", 40, "#d8282a", "900", BLOCK),
          decals("#5aa0a0", bl=True))
    k.head("TENNESSEE", 33, 30, "#1f6aa8", OLDSERIF, "700", 0.4)
    k.serial(200, 106, 64, "#141414", chars="0000", stack="AW")
    k.tag("CREATING", 130, 15, "#d8282a", CONDENSED, "900", 0, x=168, anchor="end")
    k.tag(" THE FUTURE", 130, 15, "#1f3a6a", CONDENSED, "900", 0, x=168, anchor="start")


@tn("Tennessee Arts Commission - Cool Cat")
def cool_cat(k):
    k.face = k.lin([(0, "#4ab8b0"), (.35, "#e8f4f4"), (.75, "#ffffff"), (1, "#c8b8e8")])
    k.add(path("M0 110 C80 90 160 130 300 100 L300 150 L0 150 Z", "#8a7ad0"),
          path("M0 126 C80 110 180 140 300 120 L300 150 L0 150 Z", "#5a4ab0"),
          g(sh.cool_cat(), 8, 46, 1.05), decals("#6ab0b0", bl=True))
    k.add(rect(70, 10, 160, 26, "#3aa8a0", rx=6))
    k.head(TN, 31, 26, "#ffffff", BRUSH, "700", 0.6, "italic")
    k.serial(130, 106, 64, "#141414", chars="00")
    k.over(text(250, 106, "00", 64 * 1.16, "#141414", "700", SANS, sx=.72),
           text(190, 72, "A", 21, "#141414", sx=.8), text(190, 98, "C", 21, "#141414", sx=.8))
    k.tag("A R T S", 140, 16, "#8a7ad0", SANS, "300", 4, x=220)


@tn("Tennessee Arts Commission - Fish")
def arts_fish(k):
    k.face = k.lin([(0, "#bfe8f2"), (1, "#e8f6fa")])
    k.add(g(sh.cartoon_fish(), 18, 40, 1.05), rect(70, 8, 170, 30, "#4ac0b8", rx=10, stroke="#2a8a8a", sw=2),
          decals("#7ab8c8", bl=True))
    k.head(TN, 32, 28, "#ffffff", BRUSH, "700", 0.6, "italic", stroke="#1f5a6a", sw=1.4)
    k.serial(160, 104, 62, "#141414", chars="0000")
    k.over(text(260, 72, "A", 21, "#141414", sx=.8), text(260, 98, "F", 21, "#141414", sx=.8))


@tn("Tennessee Arts Commission - Rainbow")
def arts_rainbow(k):
    k.face = "#ffffff"
    for i, c in enumerate(("#e8322a", "#f28a1e", "#f2d21e", "#5ab83a", "#2a8ad0", "#7a4ab8")):
        r = 150 - i * 10
        k.add(path(f"M{30 - i * 2} 150 A {r} {r * 1.05} 0 0 1 {200 - i * 10} 10", "none", stroke=c, sw=10,
                   opacity=.85))
    k.add(decals("#b8bec6", bl=True))
    k.head("TENNESSEE", 33, 30, "#1f3f8a", SANS, "500", 0.4, x=176)
    k.serial(200, 106, 64, "#141414", chars="0", sx=.72)
    k.over(text(258, 106, "00", 64 * 1.16, "#141414", "700", SANS, sx=.72),
           text(222, 72, "A", 21, "#141414", sx=.8), text(222, 98, "T", 21, "#141414", sx=.8))
    k.tag("art is...a rainbow", 140, 20, "#7a4ab8", SANS, "400", 0.2, "italic", x=184)


@tn("Tennessee Association of Realtors")
def realtors(k):
    k.face = k.lin([(0, "#f2e03a"), (.45, "#f2a01e"), (.7, "#e86a2a"), (1, "#3f7a2a")])
    for i in range(10):
        k.add(poly([(0, 40 + i * 20), (300, 10 + i * 14), (300, 16 + i * 14), (0, 50 + i * 20)], "#ffffff", .12))
    k.add(path("M0 120 C80 112 200 118 300 110 L300 150 L0 150 Z", "#2f6a2a"),
          g(sh.realtor_sign(), 226, 44, 1.0), decals("#b8902a", bl=True))
    k.head("TENNESSEE", 33, 30, "#1f5a2a", SANS, "800", 0.4)
    k.serial(160, 106, 64, "#1f2f8a", chars="0000", stack="TR")
    k.tag("Celebrating Homeownership", 140, 14, "#ffffff", SCRIPT, "700", 0, "italic", x=146)


@tn("Tennessee Nurses Foundation")
def nurses(k):
    k.face = k.lin([(0, "#e8a0c8"), (.4, "#c860a8"), (.7, "#f2a04a"), (1, "#3a1a3a")])
    k.add(path("M0 128 C60 118 120 126 180 120 C230 116 270 124 300 118 L300 150 L0 150 Z", "#2a1030"),
          path("M40 108 C20 104 22 86 40 84 C60 82 70 96 92 92 L88 104 C70 108 58 110 40 108 Z", "none",
               stroke="#d8282a", sw=5),
          path("M56 50 C70 40 74 60 62 80 C60 70 52 60 56 50 Z", "#d8282a"), decals("#a0609a", bl=True))
    k.head("TENNESSEE", 32, 28, "#141414", SANS, "500", 0.4)
    k.serial(196, 104, 62, "#141414", chars="0000", stack="NF")
    k.tag("Nurses Change Lives", 132, 18, "#3a2a8a", BRUSH, "700", 0.4, "italic", stroke="#f2c25a", sw=1)


@tn("Tennessee Sheriffs' Association")
def sheriffs(k):
    k.face = "#f6f7f5"
    k.add(decals("#9aa3ad", bl=True), circle(52, 74, 30, "#ffffff", stroke="#2f5a2a", sw=3),
          star(52, 74, 26, "#c4a43a", points=7, inner=.55), circle(52, 74, 10, "#2f5a2a"))
    k.head("TENNESSEE", 30, 26, "#2f5a2a", OLDSERIF, "700", 0.6, x=146)
    k.tag("Leadership in Law Enforcement", 44, 9, "#2f5a2a", SERIF, "700", 0.4, "italic", x=146)
    k.add(rect(256, 12, 28, 24, "none", rx=3, stroke="#141414", sw=1), text(270, 30, "14", 15, "#141414", "500"))
    k.serial(206, 110, 62, "#141414", chars="0000", stack="SA")
    k.tag("SHERIFFS' ASSOCIATION", 142, 14, "#2f5a2a", CONDENSED, "700", 0.4, x=176)


@tn("Tennessee Titans")
def titans(k):
    k.face = "#0c2340"
    k.add(poly([(220, 0), (300, 0), (300, 70)], "#8a9aa8"), poly([(0, 110), (0, 150), (60, 150)], "#8a9aa8"),
          tristar(54, 74, 26, "#4b92db", "#0c2340", "#ffffff"),
          path("M28 58 C16 46 24 34 36 40 C30 30 46 26 54 40", "none", stroke="#c8102e", sw=3),
          decals("#3a4f6a", bl=True))
    k.head("TENNESSEE", 33, 28, "#c8ccd2", SANS, "800", 2)
    k.serial(150, 106, 64, "#ffffff", chars="00", sx=.72)
    k.over(text(248, 106, "00", 64 * 1.16, "#ffffff", "700", SANS, sx=.72),
           text(199, 72, "T", 20, "#ffffff", sx=.8), text(199, 98, "T", 20, "#ffffff", sx=.8))
    k.add(line(96, 134, 130, 134, "#c8ccd2", 1.6), line(240, 134, 274, 134, "#c8ccd2", 1.6))
    k.tag("TITANS", 142, 22, "#c8ccd2", SANS, "800", 2, x=185)


@tn("Tennessee Walking Horse")
def walking_horse(k):
    k.face = "#ffffff"
    k.add(g(sh.horse_walking(), 4, 44, 1.2), decals("#b8bec6", bl=True))
    k.head(TN, 34, 32, "#2f8a3a", OLDSERIF, "700", 0.4, x=178)
    k.serial(130, 106, 64, "#141414", chars="00")
    k.over(text(244, 106, "00", 64 * 1.16, "#141414", "700", SANS, sx=.72),
           text(188, 72, "W", 20, "#141414", sx=.8), text(188, 98, "H", 20, "#141414", sx=.8))
    k.tag("Walking Horse", 141, 22, "#2f8a3a", OLDSERIF, "700", 0.4, x=184)


@tn("Tennessee Tiger Haven")
def tiger_haven(k):
    k.face = k.lin([(0, "#f2f6e8"), (1, "#e2ecd0")])
    k.add("".join(sh.bamboo(x, 150) for x in range(110, 300, 26)), g(sh.tiger_face(), 4, 50, 1.25),
          decals("#a8b890", bl=True))
    k.head("TENNESSEE", 33, 28, "#f28a1e", OLDSERIF, "700", 0.4, stroke="#7a3a0a", sw=1)
    k.serial(196, 98, 46, "#3a3a2a", chars="0000", sx=.78)
    k.tag("TigerHaven", 140, 22, "#f28a1e", BRUSH, "700", 0.4, x=196, stroke="#3a2a0a", sw=1.4)


@tn("Trout Unlimited")
def trout_unlimited(k):
    k.face = k.lin([(0, "#2a6fc4"), (1, "#1f4a8a")])
    k.add(g(sh.trout(), 10, 48, 1.0), rect(14, 50, 36, 40, "#ffffff", rx=2),
          text(32, 84, "TROUT", 7, "#2f6a3a", "800", SERIF), decals("#5a8ad0", bl=True))
    k.head("TENNESSEE", 31, 27, "#7ad86a", SANS, "500", 0.6)
    k.serial(206, 104, 62, "#ffffff", chars="0000", stack="BT", stroke="#1f3a6a", sw=1)
    k.tag("CONSERVATION", 140, 18, "#7ad86a", SANS, "500", 0.8)


@tn("UT Football Championship")
def ut_football(k):
    k.face = "#ffffff"
    k.add(rect(0, 0, 300, 36, "#e8562a"), sh.checkers(0, 112, 300, 38, 9.5, "#f28a1e"),
          g(sh.helmet(), 26, 48, 1.1), rect(90, 118, 136, 24, "#2a2a2a", rx=4), decals("#9aa3ad", tl=False))
    k.head("TENNESSEE", 29, 26, "#ffffff", OLDSERIF, "700", 1)
    k.add(rect(256, 10, 28, 22, "#ffffff", rx=3), text(270, 28, "17", 16, "#141414"))
    k.serial(196, 102, 58, "#141414", chars="A000", stack="NC")
    k.tag("NATIONAL CHAMPIONS", 136, 13, "#ffffff", CONDENSED, "700", 0.4, x=158)


@tn("UT Knoxville - Alumni Program")
def ut_alumni(k):
    _college(k, "#f28a1e", None, "#ffffff", "VOLUNTEERS", "#ffffff",
             rect(14, 46, 56, 56, "#f28a1e") + letter(42, 96, "T", 58, "#ffffff"), None)
    k.add(sh.checkers(0, 120, 300, 30, 10, "#f28a1e"), rect(80, 124, 150, 24, "#f28a1e"))
    k.tag("THE UNIVERSITY OF", 12, 6, "#ffffff", SANS, "600", 2)


@tn("UT Women's Basketball Championship")
def ut_womens_bb(k):
    k.face = "#ffffff"
    k.add(path("M60 0 L300 0 L300 40 C220 40 140 50 60 40 Z", "#7ab8e0"), rect(80, 12, 160, 22, "#f28a1e"),
          g(sh.basketball(), 250, 6, 1.0), rect(272, 44, 28, 76, "#f28a1e"),
          letter(40, 84, "T", 44, "#f28a1e"), text(40, 74, "Lady Volunteers", 8, "#1f5fbf", "700", SCRIPT),
          decals("#9aa3ad", tr=False, tl=True))
    k.head("TENNESSEE", 29, 20, "#ffffff", SANS, "900", 1)
    k.serial(176, 102, 58, "#141414", chars="0000", stack="LV")
    k.tag("8-TIME NATIONAL CHAMPIONS", 138, 14, "#1c1c1c", OLDSERIF, "700", 0.2, x=176)


@tn("Watchable Wildlife")
def watchable(k):
    k.face = "#f6f7f5"
    k.add(g(sh.bluebird_branch(), 6, 50, 1.2), decals("#9aa3ad", bl=True))
    k.head(TN, 32, 28, "#141414", OLDSERIF, "400", 2.4)
    k.serial(200, 106, 62, "#141414", chars="0000", stack="WW")
    k.add(rect(96, 120, 150, 24, "#2a2a2a"))
    k.tag("Watchable Wildlife", 138, 16, "#ffffff", OLDSERIF, "400", 0.6, x=171)


@tn("Youth Villages")
def youth_villages(k):
    k.face = k.lin([(0, "#7ac0ea"), (.6, "#d2ecf8"), (1, "#ffffff")])
    k.add(ellipse(80, 50, 40, 14, "#ffffff", .8), ellipse(220, 60, 50, 16, "#ffffff", .8),
          g(sh.kite(), 18, 46, 1.1), decals("#7aa8c8", bl=True))
    k.head(TN, 32, 28, "#141414", SANS, "500", 0.6)
    k.serial(200, 104, 62, "#141414", chars="0000", stack="YV")
    k.tag("YOUTH VILLAGES", 138, 15, "#e8322a", SANS, "800", 1)


@tn("Tennessee Wildlife Federation - Hummingbird")
def twf_hummingbird(k):
    k.face = k.lin([(0, "#f2f0c8"), (1, "#e8e4b0")])
    k.add(sh.flower_spray(70, 70, "#d8282a", 6), sh.flower_spray(260, 40, "#d8282a", 4, 2),
          sh.flower_spray(250, 130, "#d8282a", 4, 3), g(sh.hummingbird(), 6, 54, 1.1), decals("#b0aa80", bl=True))
    k.head("TENNESSEE", 31, 26, "#2a4a2a", OLDSERIF, "700", 1)
    k.serial(206, 106, 62, "#141414", chars="0000", stack="HB")
    k.tag("WILDLIFE", 141, 18, "#2a4a2a", OLDSERIF, "700", 3)


@tn("Tennessee Wildlife Federation - Multi Animal")
def twf_multi(k):
    k.face = "#ffffff"
    k.add(rect(0, 0, 300, 40, "#3a7a3a"), path("M0 112 C80 104 200 110 300 104 L300 150 L0 150 Z", "#b8b06a"),
          g(sh.buck("#8a5a2a"), 8, 46, 1.15), g(sh.trout(), 196, 118, .32), g(sh.hummingbird(), 250, 6, .6),
          decals("#9aa3ad", tl=False))
    k.head("TENNESSEE", 31, 26, "#ffffff", OLDSERIF, "700", 1)
    k.serial(176, 102, 60, "#141414", chars="0000")
    k.over(text(262, 70, "W", 20, "#141414", sx=.8), text(262, 96, "F", 20, "#141414", sx=.8))
    k.tag("WILDLIFE", 141, 20, "#3a7a3a", OLDSERIF, "700", 3, stroke="#ffffff", sw=2)


@tn("Zeta Phi Beta")
def zeta_phi_beta(k):
    k.face = "#f6f7f9"
    k.add(rect(80, 12, 160, 24, "#1f4fa8"), text(44, 54, "1920", 8, "#1f4fa8", "700", SERIF),
          text(44, 86, "ZΦB", 22, "#1f4fa8", "700", SERIF), star(44, 64, 5, "#1f4fa8"), decals("#9aa3ad", bl=True))
    k.head("TENNESSEE", 31, 24, "#ffffff", OLDSERIF, "400", 0.6)
    k.serial(206, 104, 62, "#141414", chars="0000", stack="00")
    k.add(rect(90, 118, 160, 26, "#1f4fa8"))
    k.tag("Zeta Phi Beta Sorority", 137, 15, "#ffffff", CONDENSED, "400", 0.4, x=170)


@tn("UT Knoxville")
def ut_knoxville(k):
    k.face = k.lin([(0, "#ffffff"), (.5, "#fde4cc"), (1, "#ffffff")], x2=1, y2=0)
    k.add(ellipse(150, 75, 130, 72, "#f28a1e", .85), letter(40, 104, "T", 64, "#f28a1e", "#141414"),
          rect(0, 40, 300, 2, "#141414"), rect(0, 112, 300, 2, "#141414"), decals("#9aa3ad", bl=True))
    k.head("TENNESSEE", 33, 28, "#141414", OLDSERIF, "700", 1)
    k.serial(196, 104, 60, "#141414", chars="0000", stack="VO")
    k.tag("VOLUNTEERS", 140, 20, "#ffffff", OLDSERIF, "700", 1.4, stroke="#141414", sw=1.6)


@tn("Middle Tennessee State University")
def mtsu(k):
    _college(k, None, "#0a3a8a", "#0a3a8a", "MIDDLE TENNESSEE", "#ffffff",
             letter(48, 96, "MT", 40, "#0a3a8a", "#ffffff", BLOCK, ) + path("M10 100 L80 60", "none", stroke="#8a9aa8",
                                                                            sw=2), "MT",
             head_family=SANS, sub="STATE UNIVERSITY")


@tn("University of Memphis")
def memphis(k):
    _college(k, "#0d3182", "#0d3182", "#ffffff", "University of Memphis", "#ffffff",
             g(sh.skyline_nash("#a8c8e8"), 0, 74, 1, .7) + letter(40, 104, "M", 50, "#0d3182", "#8a9aa8"), "TG",
             head_family=SANS, italic="italic")


@tn("East Tennessee State University")
def etsu(k):
    _college(k, "#041e42", "#f2b81e", "#ffffff", "EAST TENNESSEE STATE UNIVERSITY", "#041e42",
             path("M14 48 L64 48 L64 86 C64 98 50 106 39 110 C28 106 14 98 14 86 Z", "#141414", stroke="#f2b81e",
                  sw=3) + letter(39, 96, "E", 40, "#f2b81e"), None)
    k.over(text(268, 70, "E", 20, "#141414", sx=.8), text(268, 96, "T", 20, "#141414", sx=.8))


@tn("Tennessee Tech University")
def tn_tech(k):
    k.face = k.lin([(0, "#f7d23a"), (1, "#e8b81e")])
    k.add(rect(12, 46, 54, 56, "#4a2a8a"), letter(39, 94, "T", 52, "#f7d23a"), decals("#b0902a", bl=True))
    k.head("TENNESSEE", 32, 26, "#4a2a8a", SANS, "900", 1)
    k.add(rect(254, 12, 28, 24, "none", rx=3, stroke="#141414", sw=1.2), text(268, 30, "19", 16, "#141414"))
    k.serial(200, 104, 60, "#141414", chars="0000", stack="TK")
    k.tag("TENNESSEE TECH", 132, 12, "#4a2a8a", SANS, "700", 2.4)
    k.tag("UNIVERSITY", 145, 12, "#4a2a8a", SANS, "700", 2.4)


@tn("Tennessee State University")
def tsu(k):
    k.face = "#ffffff"
    k.add(text(56, 100, "tsu", 44, "#1f2f6b", "900", SANS, stroke="#141414", sw=1), decals("#9aa3ad", bl=True))
    k.head("TENNESSEE", 33, 30, "#141414", OLDSERIF, "400", 0.6)
    k.serial(206, 106, 62, "#141414", chars="0000")


@tn("Austin Peay State University")
def austin_peay(k):
    _college(k, "#c8202e", "#c8202e", "#ffffff", "Austin Peay", "#ffffff",
             letter(42, 96, "AP", 40, "#c8202e", None, BLOCK), "AP", sub="State University")


@tn("Vanderbilt University")
def vanderbilt(k):
    k.face = "#ffffff"
    k.add(rect(0, 112, 300, 38, "#cfae70"),
          poly([(14, 46), (40, 46), (50, 74), (60, 46), (86, 46), (58, 104), (42, 104)], "#cfae70",
               stroke="#141414", sw=2), decals("#9aa3ad", bl=True))
    k.head("TENNESSEE", 30, 22, "#8a8a8a", SANS, "700", 2.4)
    k.serial(196, 98, 50, "#141414", chars="0000", sx=.78)
    k.tag("VANDERBILT", 142, 26, "#141414", CONDENSED, "900", 1, sx=.9)


@tn("UT Chattanooga")
def utc(k):
    _college(k, "#0b1f5a", "#e0a03a", "#ffffff", "CHATTANOOGA", "#ffffff",
             letter(42, 98, "C", 64, "#e0a03a", "#0b1f5a", BLOCK), None, head_family=SANS, italic="italic")
    k.over(text(268, 70, "T", 20, "#141414", sx=.8), text(268, 96, "C", 20, "#141414", sx=.8))


@tn("UT Martin")
def ut_martin(k):
    k.face = "#ffffff"
    k.add(rect(0, 0, 300, 38, "#f28a1e"), rect(0, 112, 300, 38, "#0e2240"),
          path("M10 40 C30 50 40 80 60 100 C70 110 90 112 100 104 C80 100 70 80 66 60 C62 46 40 34 10 40 Z", "#0e2240"),
          path("M20 44 C34 52 44 70 54 84", "none", stroke="#f28a1e", sw=3), decals("#9aa3ad", bl=True))
    k.head("TENNESSEE", 31, 26, "#ffffff", OLDSERIF, "400", 1)
    k.serial(196, 98, 48, "#141414", chars="0000", sx=.78)
    k.tag("UT", 142, 24, "#f28a1e", SANS, "900", 0, x=126)
    k.tag("MARTIN", 142, 24, "#ffffff", OLDSERIF, "400", 1, x=206)


@tn("Belmont University")
def belmont(k):
    _college(k, "#0e1a4a", "#0e1a4a", "#ffffff", "BELMONT", "#ffffff",
             rect(24, 50, 34, 56, "none", stroke="#141414", sw=2.4) + poly([(24, 50), (41, 40), (58, 50)], "#141414") +
             "".join(rect(30 + i * 8, 62, 4, 40, "#141414") for i in range(3)), "BU", sub="UNIVERSITY")


@tn("Lipscomb University")
def lipscomb(k):
    k.face = "#2a1f7a"
    k.add(letter(46, 100, "L", 62, "#f2a81e"), decals("#5a4ab0", bl=True))
    k.head("TENNESSEE", 33, 28, "#ffffff", OLDSERIF, "400", 1)
    k.serial(206, 104, 62, "#ffffff", chars="0000", stack="LI")
    k.tag("LIPSCOMB", 142, 22, "#f2a81e", SLAB, "900", 1)


@tn("Grand Ole Opry")
def opry(k):
    k.face = k.lin([(0, "#c8202e"), (.6, "#7a1010"), (1, "#3a0a0a")])
    k.add(path("M140 120 L140 50 L180 30 L290 30 L290 120 Z", "#a8181e", .7),
          "".join(rect(200 + i * 18, 50, 3, 70, "#5a0a0a", .6) for i in range(5)),
          ellipse(200, 128, 90, 10, "#c89a5a"), rect(226, 60, 10, 66, "#2a2a2a"),
          "".join(text(231, 72 + i * 12, ch, 9, "#ffffff", "800", SANS) for i, ch in enumerate("OPRY")),
          rect(0, 126, 300, 24, "#1a1a4a", opacity=.7), decals("#8a3a3a", bl=True))
    k.head("TENNESSEE", 33, 28, "#ffffff", SANS, "800", 0.4)
    k.serial(120, 100, 46, "#ffffff", chars="0000", sx=.78)
    k.tag("OPRY", 142, 18, "#ffffff", SANS, "800", 0, x=118)
    k.tag("HOME OF COUNTRY MUSIC", 142, 8, "#ffffff", SANS, "700", 0.4, x=196)


@tn("In God We Trust")
def in_god_we_trust(k):
    import build_plate_svgs as B
    k.face = "#1b2a5e"
    k.add(rect(5, 5, 290, 140, "none", rx=11, stroke="#ffffff", sw=2),
          B.state_shape(TN, 110, 10, 150, stroke="#ffffff", sw=1.6),
          tristar(150, 76, 14, "#ffffff", "#c8202e", "#ffffff"))
    k.add(text(40, 20, "THE", 7, "#ffffff", "700", SANS, ls=1.4), text(40, 29, "VOLUNTEER", 7, "#ffffff", "700", SANS, ls=1.4),
          text(40, 38, "STATE", 7, "#ffffff", "700", SANS, ls=1.4))
    k.head("TENNESSEE", 31, 15, "#ffffff", SANS, "600", 2.6, x=186)
    k.serial(150, 108, 46, "#ffffff", chars=k.number(4, 3), sx=.74)
    k.tag("IN GOD WE TRUST", 138, 11, "#ffffff", SANS, "700", 1.6)


@tn("Firefighter")
def firefighter(k):
    k.face = "#f6f7f9"
    k.add(decals("#9aa3ad", bl=True))
    k.head("TENNESSEE", 31, 28, "#e8202a", SANS, "500", 0.6)
    k.serial(150, 106, 66, "#e8202a", chars="F-00000", sx=.6)
    k.tag("FIREFIGHTER", 140, 20, "#e8202a", SANS, "500", 0.6)


@tn("Honorably Discharged")
def honorably_discharged(k):
    k.face = "#ffffff"
    k.add("".join(path(f"M20 {50 + i * 5} C40 {44 + i * 5} 50 {56 + i * 5} 80 {48 + i * 5}", "none",
                       stroke="#c8202e" if i % 2 else "#ffffff", sw=5) for i in range(7)),
          path("M20 50 C30 46 40 50 46 48 L46 66 C40 68 30 64 20 68 Z", "#1f3f8a"), line(20, 46, 20, 110, "#8a8a8a", 2),
          rect(98, 116, 150, 26, "#1f3f8a"), decals("#9aa3ad", tl=False))
    k.add(text(52, 112, "VETERAN", 14, "#c8202e", "800", SANS))
    k.head(TN, 34, 32, "#e8202a", SANS, "800", 0.4, "italic")
    k.add(rect(250, 12, 30, 24, "none", rx=3, stroke="#141414", sw=1.2), text(265, 30, "08", 16, "#141414"))
    k.serial(196, 104, 60, "#141414", chars="0H000", sx=.66)
    k.tag("HONORABLY DISCHARGED", 135, 13, "#ffffff", CONDENSED, "800", 0.4, x=173, sx=.9)


@tn("Purple Heart")
def purple_heart(k):
    k.face = "#f6f6f8"
    k.add(path("M150 54 C138 42 124 52 130 64 L150 90 L170 64 C176 52 162 42 150 54 Z", "#5a2a8a",
               stroke="#e2b53a", sw=3), ellipse(150, 64, 5, 7, "#e2b53a"), rect(144, 38, 12, 12, "#5a2a8a"),
          decals("#9aa3ad", bl=True))
    k.head("TENNESSEE", 31, 28, "#5a2a8a", OLDSERIF, "400", 0.4)
    k.add(rect(252, 12, 34, 20, "none", rx=3, stroke="#5a2a8a", sw=1), text(269, 26, "PERM", 9, "#5a2a8a"))
    k.serial(84, 104, 62, "#141414", chars="PHO", sx=.7)
    k.over(text(226, 104, "000", 62 * 1.16, "#141414", "700", SANS, sx=.72))
    k.tag("PURPLE HEART VETERAN", 128, 10, "#5a2a8a", SLAB, "900", 1.6)
    k.tag("COMBAT WOUNDED", 140, 10, "#5a2a8a", SLAB, "900", 1.6)


@tn("Gold Star Family")
def gold_star(k):
    k.face = "#f6f7f9"
    k.add(star(50, 74, 22, k.rad([(0, "#f7d27a"), (1, "#e8862a")])), decals("#9aa3ad", bl=True),
          text(46, 50, "SUPREME", 8, "#8a2a1a", "700", SERIF, rotate=-12),
          text(50, 108, "SACRIFICE", 8, "#8a2a1a", "700", SERIF, rotate=10), rect(92, 118, 160, 24, "#d88a3a"))
    k.head("TENNESSEE", 32, 28, "#141414", OLDSERIF, "400", 0.4)
    k.add(rect(252, 12, 34, 20, "none", rx=3, stroke="#141414", sw=1), text(269, 26, "PERM", 9, "#141414"))
    k.serial(200, 104, 60, "#141414", chars="0000", stack="GS")
    k.tag("GOLD STAR FAMILY", 136, 15, "#141414", CONDENSED, "700", 0.6, x=172)
