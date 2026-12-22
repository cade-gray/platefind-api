"""Tennessee specialty plates, drawn against the Department of Revenue's
plate gallery (tn.gov/revenue/title-and-registration/license-plates/
available-license-plates.html). Most share one frame: state name across the
top, two stacked letters in front of a four-digit number, the cause along
the bottom, and the registration-decal boxes in the corners."""

import math

from kit import (BLOCK, BRUSH, CONDENSED, OLDSERIF, SANS, SCRIPT, SERIF, SLAB, circle, decals, drawn, ellipse,
                 g, hills, line, mountains, path, pine, poly, rect, star, text, tristar)
import shapes as sh

TN = "Tennessee"
NAVY = "#1b2c55"


def tn(design):
    return drawn(TN, design)


@tn("In the Black")
def in_the_black(k):
    import build_plate_svgs as B
    k.face = "#0d0d0d"
    k.add(decals("#5a5a5a", bl=True), B.state_shape(TN, 88, 18, 124, stroke="#e8e8e8", sw=1.4))
    k.add(text(146, 34, "TENNESSEE", 11, "#e8e8e8", "600", SANS, ls=2))
    k.serial(150, 102, 50, "#e4e4e4", chars=k.number(3, 3), sx=.74)
    k.tag("IN THE BLACK", 134, 8.5, "#9a9a9a", ls=2.4, weight="600")


@tn("Friends of Sycamore Shoals")
def sycamore_shoals(k):
    k.face = "#f6d53a"
    k.add(decals("#8a7a2a"), g(sh.snake("#3f4a12"), 116, 52, 1.0))
    k.head("TENNESSEE", 31, 26, "#141414", OLDSERIF, "400", 1)
    k.add(rect(258, 10, 30, 22, "#ffffff", rx=3, stroke="#141414", sw=1.4),
          text(273, 28, "18", 17, "#141414", "700", SANS))
    k.serial(90, 108, 64, "#141414", chars="00", sx=.7, stack="FW")
    k.over(text(228, 108, "00", 64, "#141414", "700", SANS, sx=.7))
    k.tag("DONT TREAD ON ME", 140, 15, "#141414", OLDSERIF, "400", 0.6)


@tn("Friends of the Great Smoky Mountains")
def smokies(k):
    k.face = k.lin([(0, "#f0742a"), (.35, "#f39a3a"), (.62, "#8d6fb0"), (1, "#3a3f8a")])
    k.add(mountains(118, "#6a5fae", [(40, 36), (110, 22), (170, 40), (240, 26), (290, 34)], .8),
          mountains(130, "#3c3f8e", [(20, 18), (90, 30), (160, 14), (230, 28), (290, 16)]),
          path("M0 150 L0 92 C14 86 30 88 44 96 L70 112 L86 150 Z", "#16163a"),
          g(sh.bear("#141432"), 0, 44, .82))
    k.add(decals("#ffffff"))
    k.head(TN, 34, 30, "#2a2a7a", SERIF, "400", 0.5, "italic")
    k.serial(190, 108, 64, "#141414", chars="0A00", stack="NP")
    k.tag("FRIENDS OF THE SMOKIES", 139, 14, "#ffffff", SANS, "500", 0.6)


@tn("Ag Tag")
def ag_tag(k):
    k.face = "#ffffff"
    k.add(sh.sun_rays(34, 54, 10, 52, "#f2d22a", 190, 300, 9, 3.4),
          circle(34, 54, 13, "#f7d63a"),
          path("M0 98 C60 80 140 92 300 112 L300 150 L0 150 Z", "#f2d22a"))
    for i in range(7):
        y = 100 + i * 8
        k.add(path(f"M0 {y} C70 {y - 18 + i * 2} 160 {y - 4} 300 {y + 12}", "none", stroke="#2f8a3a", sw=4.2))
    k.add(g(sh.barn(), 2, 40, 1.35), decals("#9aa3ad", tr=True, tl=False, br=False))
    k.head("tennessee", 40, 34, "#1f8a3a", BRUSH, "700", 0, "italic", x=170, fit=170)
    k.add(circle(272, 70, 8, "#e2b53a"), circle(272, 92, 8, "#3a9a4a"))
    k.serial(190, 104, 34, "#141414", chars="A0000", sx=.8)
    k.tag("AGRICULTURE", 136, 17, "#141414", CONDENSED, "800", 0.4, x=150, sx=None,
          stroke="#ffffff", sw=3)


@tn("American Eagle Foundation")
def american_eagle(k):
    k.face = "#ffffff"
    k.add(rect(0, 0, 300, 34, "#d8282a"), rect(0, 118, 300, 32, NAVY),
          g(sh.eagle_head(), 2, 30, 1.45), decals("#c4c4c4", tl=False))
    k.head("TENNESSEE", 24, 19, "#ffffff", OLDSERIF, "400", 0.6)
    k.add(text(150, 31, "WWW.EAGLES.ORG", 5.5, "#ffffff", "700", SANS, ls=.6))
    k.serial(196, 104, 60, "#141414", chars="0000", stack="AE")
    k.tag("IN GOD WE TRUST", 138, 15, "#ffffff", OLDSERIF, "400", 0.8)


@tn("Dollywood Foundation")
def dollywood(k):
    k.face = k.lin([(0, "#f9d77a"), (.45, "#fbe9b8"), (.75, "#c9e2ee"), (1, "#3f8ac4")])
    k.add(path("M0 150 L0 30 C10 10 40 6 58 26 C70 40 72 70 66 100 C62 120 70 140 76 150 Z", "#f0c75a"),
          ellipse(40, 72, 18, 24, "#f3cdb0"), path("M30 92 C38 98 46 98 52 92", "none", stroke="#d8506a", sw=2.4),
          path("M0 150 C30 130 60 128 90 150 Z", "#f6b6c8"), decals("#b0a070", tl=False))
    k.head(TN, 34, 28, NAVY, SERIF, "400", 0.4, "italic")
    k.add(text(262, 30, "18", 15, NAVY, "700", SANS), rect(250, 13, 26, 22, "none", rx=3, stroke=NAVY, sw=1.2))
    k.serial(196, 106, 62, "#141414", chars="0000", stack="IL")
    k.tag("Dolly Parton's", 124, 12, "#d8506a", SCRIPT, "700", 0, x=196)
    k.tag("IMAGINATION LIBRARY", 140, 14, NAVY, OLDSERIF, "700", 0.4, x=190, fit=200)


@tn("Animal Friendly")
def animal_friendly(k):
    k.face = k.lin([(0, "#bfe0f4"), (.6, "#eaf5fb"), (.78, "#9fd06a"), (1, "#4fae3a")])
    k.add(path("M0 0 C18 10 26 30 20 58", "none", stroke="#7a5a2a", sw=6),
          "".join(circle(10 + (i * 37) % 70, 6 + (i * 23) % 40, 7, "#5fa83a", .85) for i in range(9)),
          g(sh.dog_sitting(), 26, 44, 1.15), g(sh.cat_sitting(), 6, 98, .95), decals("#8fb5cf", tl=False))
    k.head(TN, 33, 27, "#141414", SERIF, "400", 0.5, "italic", x=176)
    k.serial(196, 104, 60, "#141414", chars="0000", stack="SN")
    k.tag("SPAY/NEUTER SAVES LIVES", 138, 13, "#ffffff", CONDENSED, "800", 0, x=180, fit=150,
          stroke="#141414", sw=3)


@tn("Alpha Phi Alpha")
def alpha_phi_alpha(k):
    k.face = "#0e0e0e"
    k.add(decals("#4a4a4a", bl=True), g(sh.crest("#141414", "#d9a72a"), 24, 46, .62))
    k.head("TENNESSEE", 34, 24, "#e0a82e", SANS, "700", 1.5)
    k.serial(150, 100, 52, "#d9d2bf", chars="000", sx=.8)
    k.tag("ALPHA PHI ALPHA", 128, 14, "#e0a82e", SANS, "700", 0.8)
    k.tag("FOUNDED IN 1906", 138, 6.5, "#e0a82e", SANS, "600", 0.8)


@tn("Alpha Kappa Alpha")
def alpha_kappa_alpha(k):
    k.face = k.lin([(0, "#f08cab"), (.5, "#f7b5c8"), (1, "#ef8fae")])
    k.add(decals("#d0708a", tl=False), rect(0, 0, 300, 6, "#d84a78"))
    ivy = poly([(46, 56), (30, 68), (38, 72), (26, 86), (40, 86), (46, 100), (52, 86), (66, 86), (54, 72), (62, 68)],
               "#2f8a4a")
    k.add(ivy, text(46, 82, "K", 9, "#ffffff", "700", SERIF), text(40, 54, "1908", 11, "#1c6b3a", "700", SERIF,
                                                                    rotate=-30))
    k.head(TN, 32, 30, "#141414", OLDSERIF, "400", 0.4)
    k.serial(182, 108, 64, "#141414", chars="A0000", sx=.68)
    k.tag("ALPHA KAPPA ALPHA", 140, 17, "#1c6b3a", OLDSERIF, "700", 0.8, style="italic")


@tn("Appalachian Trail")
def appalachian_trail(k):
    k.face = k.lin([(0, "#dfe3f6"), (.7, "#eef0fa"), (1, "#c8cbe0")])
    k.add(path("M0 150 L0 126 C40 118 80 124 140 126 C200 128 250 120 300 124 L300 150 Z", "#2c3a1c"),
          circle(58, 82, 26, "#ffffff", stroke="#3a7a3a", sw=4),
          path("M34 70 A26 26 0 0 1 82 70", "none", stroke="#1f5fbf", sw=5),
          poly([(58, 62), (40, 104), (48, 104), (58, 82), (68, 104), (76, 104)], "#1f5fbf"),
          rect(46, 88, 24, 4, "#1f5fbf"), g(sh.hiker("#141414"), 14, 58, .98), decals("#8f96b8", tl=True))
    k.head("TENNESSEE", 31, 26, "#141414", OLDSERIF, "700", 1)
    k.serial(200, 106, 62, "#141414", chars="0000", stack="AT")
    k.tag("appalachiantrail.org", 138, 12, "#5a6a3a", SERIF, "400", 0.4, x=176)


@tn("Atlanta Braves")
def braves(k):
    k.face = "#f1f1f1"
    k.add(rect(0, 0, 300, 40, "#1f2a44"), rect(0, 40, 300, 3, "#c8102e"),
          rect(0, 106, 300, 3, "#c8102e"), rect(0, 109, 300, 41, "#1f2a44"), decals("#5a6478", bl=True))
    k.head("TENNESSEE", 31, 25, "#ffffff", OLDSERIF, "400", 1.4)
    k.add(text(56, 96, "A", 50, "#c8102e", "700", SCRIPT, style="italic", stroke="#1f2a44", sw=2))
    k.serial(180, 98, 44, "#1f2a44", chars="0000", sx=.78)
    k.tag("Atlanta Braves", 140, 26, "#c8102e", SCRIPT, "700", 0, "italic", x=170, stroke="#ffffff", sw=1.4)


@tn("Autism Awareness")
def autism(k):
    k.face = "#f4f6fb"
    k.add(rect(70, 10, 170, 20, "#5a2a8a"), decals("#8f96b8", tl=True))
    k.add(text(16, 96, "educate", 11, "#3a2a6a", "700", SERIF, rotate=-70),
          text(48, 62, "support", 11, "#3a2a6a", "700", SERIF, rotate=-10),
          text(86, 70, "advocate", 11, "#3a2a6a", "700", SERIF, rotate=70))
    k.add(path("M54 76 C44 66 32 70 34 82 C36 92 48 98 54 104 C60 98 72 92 74 82 C76 70 64 66 54 76 Z", "#d8282a"),
          sh.puzzle(54, 86, 7, "#1f5fbf"))
    for i, c in enumerate(["#d8282a", "#f2c230", "#1f5fbf", "#3aa04a", "#d8282a", "#7a3aa0", "#f28a1e", "#1f5fbf",
                           "#3aa04a", "#f2c230"]):
        k.add(sh.puzzle(112 + i * 16, 118 + (i % 2) * 5, 8, c, rot=(i * 23) % 40 - 20))
    k.add(rect(150, 124, 80, 18, "#5a2a8a"))
    k.head(TN, 26, 19, "#ffffff", OLDSERIF, "400", 0.6)
    k.add(rect(250, 12, 28, 24, "none", rx=3, stroke="#141414", sw=1.2), text(264, 30, "15", 16, "#141414"))
    k.serial(200, 102, 58, "#141414", chars="0000", stack="AS")
    k.tag("Autism", 139, 15, "#ffffff", OLDSERIF, "400", 0.5, x=190)


@tn("Friends of Bays Mountain")
def bays_mountain(k):
    k.face = k.lin([(0, "#f7a21e"), (.45, "#f9c04a"), (1, "#f39a1e")])
    k.add(circle(56, 74, 30, "#f26a1e"),
          path("M0 82 C40 62 90 54 140 64 C190 72 230 80 300 76 L300 108 L0 108 Z", "#3f5ec2"),
          path("M0 96 L300 96 L300 120 L0 120 Z", "#3aa0b0"),
          path("M150 120 C160 70 190 50 210 54 C214 40 236 30 250 44 C266 36 290 44 300 60 L300 120 Z", "#1f3a6b"),
          path("M0 104 C60 100 120 102 180 108 L180 120 L0 120 Z", "#2f4f9a"),
          rect(0, 118, 300, 32, "#3a8fc4"), decals("#d08a1e", bl=True, tl=True, br=True))
    k.head("TENNESSEE", 32, 28, "#2a4fae", SANS, "900", 1)
    k.serial(196, 102, 56, "#1c1c1c", chars="000", sx=.8)
    k.tag("FRIENDS of", 128, 12, "#f7a21e", SANS, "800", .6)
    k.tag("BAYS MOUNTAIN", 143, 15, "#f7a21e", SANS, "900", .8)


@tn("Children First")
def children_first(k):
    k.face = "#f8f8fb"
    k.add(decals("#9aa3ad", tl=False, bl=True),
          sh.balloon(30, 46, 9, "#f2c230", length=40), sh.balloon(48, 40, 10, "#d8282a", length=46),
          sh.balloon(64, 50, 8, "#3aa04a", length=30),
          g(sh.child("#3a8ad0"), 14, 78, 1.0), g(sh.child("#f2c230", "#8a5a3a"), 44, 76, 1.05))
    k.head("TENNESSEE", 30, 27, "#141414", OLDSERIF, "400", 0.8)
    k.serial(178, 108, 68, "#141414", chars="0000")
    k.over(text(266, 72, "C", 20, "#141414", sx=.8), text(266, 96, "F", 20, "#141414", sx=.8))
    k.tag("Children First", 140, 20, "#c8322a", BRUSH, "700", 0.5)


@tn("Choose Life")
def choose_life(k):
    k.face = k.lin([(0, "#b49a82"), (.35, "#e8ddd0"), (.7, "#f7f4ef"), (1, "#f2efe6")], x2=1, y2=0)
    k.add(ellipse(76, 80, 50, 56, "#c9ab8e", .9), ellipse(76, 84, 40, 44, "#e2c6a8"),
          path("M56 70 C60 66 66 66 70 70 M84 70 C88 66 94 66 98 70", "none", stroke="#6a4a3a", sw=2.4),
          path("M62 98 C70 112 84 112 92 98 C84 104 70 104 62 98 Z", "#7a3a3a"),
          path("M210 40 C214 20 226 18 228 38 L232 18 C236 10 244 14 242 26 L244 30 C250 22 258 28 252 40 "
               "L250 70 C240 90 214 90 210 70 Z", "#ffffff", .7), decals("#b0a8a0", tl=False))
    k.head("TENNESSEE", 31, 28, k.lin([(0, "#3ab8a0"), (1, "#7ad0c0")], x2=1, y2=0), SANS, "800", 0.4)
    k.serial(196, 104, 50, "#2a2a2a", chars="0000", sx=.8)
    k.tag("Choose", 140, 22, "#d8287a", SANS, "800", 0, x=176, anchor="end")
    k.tag("LiFE", 140, 26, "#d8287a", SANS, "900", 1, x=178, anchor="start")


@tn("Civil War Preservation")
def civil_war(k):
    k.face = k.lin([(0, "#f2f4f8"), (.6, "#dfe8f0"), (1, "#c7d6c8")])
    k.add(hills(100, "#7a9a6a", 10, 0.4), hills(116, "#3f6b3a", 6, 1.2), rect(0, 128, 300, 22, "#25421f"),
          g(sh.cannon("#1a1a1a"), 222, 82, 1.05), rect(10, 38, 26, 66, "#ffffff", stroke="#141414", sw=1),
          text(23, 52, "CIVIL", 7, "#141414", "800", SANS), text(23, 62, "WAR", 8, "#141414", "800", SANS),
          text(23, 86, "150", 11, "#141414", "800", SERIF), decals("#9aa3ad"))
    k.add(text(214, 13, "THE VOLUNTEER STATE", 6, "#7a1f1f", "700", SERIF))
    k.head("TENNESSEE", 33, 26, "#7a1f1f", OLDSERIF, "400", 1)
    k.add(rect(240, 12, 28, 24, "#ffffff", rx=3, stroke="#141414", sw=1.4), text(254, 30, "14", 16, "#141414"))
    k.serial(150, 106, 64, "#141414", chars="0000", stack="CW")
    k.tag("SAVE OUR BATTLEFIELDS", 140, 14, "#ffffff", OLDSERIF, "400", 0.6)


@tn("Crusade Against Darkness")
def crusade(k):
    k.face = "#0a0a0a"
    k.add(decals("#4a4a4a", bl=True), g(sh.skull(), 14, 50, 1.1))
    k.head(TN, 38, 34, "#ffffff", SCRIPT, "400", 0, "italic")
    k.serial(176, 102, 50, "#f2f2f2", chars="0000", sx=.78)
    k.tag("Crusade Against Darkness", 138, 16, "#d6d6d6", SCRIPT, "400", 0, "italic")


@tn("Delta Sigma Theta")
def delta_sigma_theta(k):
    k.face = "#f2f3f5"
    k.add(decals("#9aa3ad", bl=True), text(16, 52, "Δ", 16, "#c8102e", "700", SERIF),
          text(16, 72, "Σ", 16, "#c8102e", "700", SERIF), text(16, 92, "Θ", 16, "#c8102e", "700", SERIF),
          g(sh.crest("#c8102e", "#c8102e"), 28, 42, .9))
    k.head("TENNESSEE", 32, 28, "#c8102e", OLDSERIF, "400", 0.6)
    k.serial(200, 104, 60, "#141414", chars="000", stack="DS")
    k.tag("DELTA SIGMA THETA", 139, 11, "#c8102e", OLDSERIF, "700", 2.6)


@tn("Down Syndrome Awareness")
def down_syndrome(k):
    k.face = k.lin([(0, "#7ac0e8"), (.45, "#d2ecf7"), (.75, "#e8f2c0"), (1, "#a8d070")])
    k.add(path("M200 8 C240 20 250 60 230 100 L210 96 C226 66 220 34 196 18 Z", "#f7e46a", .9),
          path("M150 40 C190 30 230 34 270 60 L262 70 C230 48 196 46 158 52 Z", "#f7e46a", .9),
          rect(0, 120, 300, 30, "#1f3a7a"), decals("#4a6a9a", tl=True))
    k.head(TN, 36, 34, NAVY, SCRIPT, "700", 0, "italic", x=160)
    k.add(text(42, 64, "Down", 12, NAVY, "700", SERIF), text(42, 78, "Syndrome", 12, NAVY, "700", SERIF),
          text(42, 92, "Awareness", 12, NAVY, "700", SERIF))
    k.serial(196, 110, 66, "#141414", chars="CA0000", sx=.62)
    k.tag("Celebrate the extraordinary!", 141, 15, "#f7e46a", SERIF, "700", 0, "italic")


@tn("Drive Electric Tennessee")
def drive_electric(k):
    k.face = k.lin([(0, "#0b1022"), (.5, "#141c44"), (.8, "#1a2a6a"), (1, "#0b1022")])
    k.add(g(sh.bolt("#5fb8ff"), 0, 102), g(sh.bolt("#9ad8ff"), 0, 108, 1, .6),
          ellipse(150, 112, 160, 10, "#3a8aff", .25), decals("#4a5478", bl=True))
    k.head("TENNESSEE", 34, 26, "#ffffff", SANS, "700", 4)
    k.serial(150, 94, 46, "#f2f2f2", chars="0000", sx=.78)
    k.tag("DRIVE ELECTRIC", 140, 20, "#ffffff", SANS, "700", 3, stroke="#1c4a9a", sw=1)


@tn("Driving to a Cure - Breast Cancer Awareness")
def driving_to_a_cure(k):
    k.face = "#fbdde6"
    k.add(g(sh.ribbon_loop("#e2457a"), -40, -40, 1.05),
          path("M180 150 C220 100 270 70 300 64 L300 92 C270 100 240 120 222 150 Z", "#e2457a"),
          decals("#c88aa0", tl=False, bl=False))
    k.head(TN, 34, 30, "#e2457a", SCRIPT, "700", 0, "italic", x=184)
    k.serial(196, 100, 48, "#b03a5a", chars="0000", sx=.8)
    k.tag("Driving to a Cure", 138, 14, "#ffffff", SANS, "600", 0.4, x=150, stroke="#e2457a", sw=3)


@tn("Ducks Unlimited")
def ducks_unlimited(k):
    k.face = "#f3f5f7"
    k.add(decals("#9aa3ad", bl=True), g(sh.duck_head_outline("#2f7a3a"), 14, 46, 1.05))
    k.head("TENNESSEE", 33, 28, "#2f7a3a", OLDSERIF, "400", 0.6)
    k.serial(196, 104, 62, "#141414", chars="0000", stack="DU")
    k.add(rect(56, 122, 180, 22, "#2f7a3a"))
    k.tag("Ducks Unlimited", 139, 17, "#ffffff", OLDSERIF, "700", 1.4)


@tn("East Tennessee Children's Hospital")
def etch(k):
    k.face = k.lin([(0, "#1d5a8a"), (1, "#15466e")])
    k.add(g(sh.kids_circle("#9fbcd8"), -6, 50, 1.3), decals("#4f7aa0", bl=True))
    k.head(TN, 34, 28, "#ffffff", SANS, "700", 2.6)
    k.serial(190, 100, 48, "#ffffff", chars="0000", sx=.78)
    k.tag("EAST TENNESSEE CHILDREN'S HOSPITAL", 132, 8.5, "#ffffff", SANS, "600", 0.8, x=176, fit=180)


@tn("Environment - State Parks")
def state_parks(k):
    k.face = k.lin([(0, "#cfe3f2"), (.5, "#f4f8fb"), (1, "#e4eef2")])
    for x, s in ((0, 1.1), (18, 1.25), (36, .9), (236, 1.0), (256, 1.2), (276, 1.05)):
        k.add(g(sh.iris(), x, 70 + (1.25 - s) * 40, s))
    k.add(hills(134, "#5a9a4a", 4, 0.3), decals("#8fa3b8"))
    k.head("TENNESSEE", 33, 28, "#2a5a8a", OLDSERIF, "400", 0.6)
    k.serial(150, 104, 66, "#141414", chars="E0000V", sx=.64)
    k.tag("STATE PARKS", 140, 18, "#6a3aa0", OLDSERIF, "700", 1.6, stroke="#ffffff", sw=2)


@tn("Equity Alliance")
def equity_alliance(k):
    k.face = "#121212"
    k.add(decals("#4a4a4a", bl=True), rect(130, 30, 40, 3, "#c8102e"))
    k.head("TENNESSEE", 33, 28, "#ffffff", SANS, "900", 0.4)
    k.serial(150, 98, 48, "#f2f2f2", chars="0000", sx=.78)
    k.tag("EQUITY", 135, 16, "#6a6a6a", SANS, "800", 1, x=222)
    k.tag("ALLIANCE", 142, 5.5, "#6a6a6a", SANS, "700", 2, x=222)


@tn("Fish & Wildlife Species - Bear")
def bear_wise(k):
    k.face = k.lin([(0, "#c7dcef"), (.5, "#7ea7cc"), (1, "#2f5f8f")])
    k.add(mountains(96, "#5f86b5", [(30, 28), (90, 16), (150, 34), (210, 22), (270, 30)]),
          mountains(112, "#3f6a9a", [(20, 18), (80, 26), (140, 12), (200, 24), (280, 16)]),
          "".join(pine(x, 128, 22, "#1f3a5a") for x in range(8, 300, 18)),
          rect(0, 128, 300, 22, "#25415f"), g(sh.bear("#0c0c0c"), 80, 40, 1.9),
          "".join(ellipse(26 + i * 9, 62 - abs(i - 2) * 3, 3.2, 4.4, "#ffffff") for i in range(5)),
          ellipse(44, 74, 12, 8, "#ffffff"), decals("#9fb8d4", tl=True, tr=True))
    k.head("TENNESSEE", 30, 24, "#141414", OLDSERIF, "700", 1.4)
    k.add(rect(14, 90, 46, 14, "#2f5f8f", rx=7, stroke="#ffffff", sw=1), text(37, 101, "BearWise", 8, "#ffffff"),
          text(268, 82, "BEARWISE.ORG", 6.5, "#ffffff", "700", SANS))
    k.tag("BEAR COUNTRY", 141, 20, "#ffffff", OLDSERIF, "700", 1.4, stroke="#141414", sw=2)


@tn("Fish & Wildlife Species - Turkey")
def turkey_plate(k):
    k.face = "#f6f7f9"
    k.add(decals("#9aa3ad"), g(sh.turkey(), 10, 46, 1.1))
    k.head(TN, 32, 26, "#141414", OLDSERIF, "400", 4, "italic")
    k.serial(204, 104, 62, "#141414", chars="001", stack="WT")
    k.add(rect(110, 124, 150, 18, "#dbe8f6"))
    k.tag("Volunteer for Wildlife", 138, 14, "#1f3a8a", SCRIPT, "700", 0, "italic", x=185)


@tn("Fisk University")
def fisk(k):
    k.face = k.lin([(0, "#f4d36a"), (.25, "#f9e7a8"), (.6, "#cfd8e6"), (1, "#8a9fc4")])
    k.add(rect(0, 0, 300, 38, "#f5c425"), g(sh.campus("#1f2f6b"), 20, 54, 1.9, .9),
          rect(0, 120, 300, 30, "#1f2f6b"), decals("#c4a43a", bl=True))
    k.head("TENNESSEE", 32, 26, "#1f2f6b", OLDSERIF, "400", 0.8)
    k.serial(196, 100, 48, "#ffffff", chars="0000", sx=.78, stroke="#1f2f6b", sw=2.4)
    k.tag("FISK UNIVERSITY", 138, 19, "#ffffff", OLDSERIF, "400", 2)
    k.tag("Her Sons and Her Daughters are Ever on the Altar", 147, 5.5, "#f5c425", SERIF, "400", .4, style="italic")


@tn("Fraternal Order of Police")
def fop(k):
    k.face = "#f6f7f9"
    k.add(decals("#9aa3ad", bl=True), g(sh.badge_star(), 222, 44, 1.1))
    k.head("TENNESSEE", 32, 28, NAVY, OLDSERIF, "400", 0.6, x=140)
    k.add(rect(246, 12, 28, 24, "none", rx=3, stroke="#141414", sw=1.2), text(260, 30, "14", 16, "#141414"))
    k.serial(112, 104, 64, "#141414", chars="0000")
    k.over(text(196, 76, "F", 20, "#141414", sx=.8), text(196, 100, "P", 20, "#141414", sx=.8))
    k.add(rect(86, 116, 148, 28, "#e9d29a"))
    k.tag("ACTIVE MEMBER", 128, 10, NAVY, CONDENSED, "500", 0.4, x=160)
    k.tag("FRATERNAL ORDER OF POLICE", 141, 11, NAVY, CONDENSED, "500", 0.4, x=160)


@tn("Friends of Shelby Bottoms")
def shelby_bottoms(k):
    k.face = k.lin([(0, "#8ccbe8"), (.6, "#d6eef8"), (1, "#c2e4f2")])
    k.add(g(sh.truss_bridge("#ffffff"), 170, 70, 1.1),
          path("M0 132 C80 112 180 106 300 110 L300 150 L0 150 Z", "#2f8a3a"),
          path("M0 124 C80 108 180 104 300 106", "none", stroke="#ffffff", sw=3), decals("#7aa8c4", bl=True))
    k.head("TENNESSEE", 30, 22, "#2a2a2a", SANS, "500", 4)
    k.add(text(52, 62, "FRIENDS OF", 9, "#1f5a2a", "800", SANS, rotate=-8),
          text(56, 88, "Shelby", 28, "#1f5a2a", "800", BRUSH),
          text(58, 104, "PARK & BOTTOMS", 8, "#1f5a2a", "800", SANS))
    k.serial(196, 100, 46, "#1a3a2a", chars="0000", sx=.8)
    k.tag("East Nashville", 140, 17, "#ffffff", BRUSH, "700", 0.3, x=226)


@tn("Helping Schools")
def helping_schools(k):
    k.face = "#f4f6f9"
    k.add(decals("#9aa3ad", tl=True, bl=True), g(sh.apple_books(), 22, 50, 1.05))
    k.head("TENNESSEE", 31, 28, NAVY, SANS, "500", 0.6)
    k.serial(196, 104, 62, "#141414", chars="0000G", sx=.66)
    k.add(rect(112, 116, 138, 26, NAVY))
    k.tag("HELPING SCHOOLS", 136, 16, "#ffffff", CONDENSED, "700", 0.6, x=181)


@tn("Historic Franklin")
def historic_franklin(k):
    k.face = k.lin([(0, "#d6e3ee"), (.7, "#eef2f5"), (1, "#e2e8ec")])
    k.add(g(sh.house("#6a6a6a", "#3a3a3a"), 6, 56, 1.15),
          "".join(pine(x, 116, 26, "#4a5a4a", .8) for x in (6, 90)),
          "".join(sh.sunflower(10 + i * 16, 116 + (i % 2) * 5, 7) for i in range(13)),
          path("M0 120 L300 120 L300 150 L0 150 Z", "#3f6b2a", .3), decals("#8fa0b0", tl=True))
    k.head(TN, 33, 30, "#141414", OLDSERIF, "700", 0.6)
    k.serial(204, 104, 62, "#141414", chars="0000", stack="FT")
    k.tag("Historic Franklin", 141, 18, "#141414", OLDSERIF, "700", 0.4)


@tn("Honoring Law Enforcement")
def honoring_law(k):
    k.face = "#0c0c0c"
    k.add(rect(0, 70, 120, 7, "#1f4fd8"), g(sh.kneeling_officer(), 34, 42, 1.2),
          tristar(222, 80, 40, "#3a3a3a", "#0c0c0c", "#3a3a3a"), decals("#4a4a4a", bl=True))
    k.head(TN, 28, 19, "#ffffff", SANS, "600", 0.8)
    k.serial(176, 102, 48, "#f2f2f2", chars="0000", sx=.78)
    k.tag("Honoring The Fallen", 136, 14, "#ffffff", SANS, "600", 0.4)


@tn("International Association of Firefighters")
def iaff(k):
    k.face = "#f6f6f6"
    k.add(decals("#9aa3ad", bl=True), g(sh.maltese_cross(), 28, 44, 1.05))
    for i, ch in enumerate("IAFF"):
        k.add(text(18 + i * 4, 52 + i * 18, ch, 14, "#c8322a", "400", OLDSERIF))
    k.head("TENNESSEE", 33, 30, "#c8322a", OLDSERIF, "400", 0.4)
    k.serial(176, 108, 64, "#c8322a", chars="0000")
    k.over(text(262, 76, "F", 22, "#c8322a", sx=.8), text(262, 102, "F", 22, "#c8322a", sx=.8))
    k.tag("FIREFIGHTER", 136, 15, "#c8322a", OLDSERIF, "400", 1)


@tn("Isaiah 117 House")
def isaiah_117(k):
    k.face = "#ffffff"
    k.add(rect(0, 0, 300, 36, "#d8d8d8"), rect(0, 36, 300, 2, "#c8322a"), rect(0, 112, 300, 38, "#d8d8d8"),
          g(sh.house_ring(), 16, 50, 1.0), decals("#8a8a8a", bl=True))
    k.head("TENNESSEE", 29, 25, "#1c1c1c", SANS, "500", 1.4)
    k.serial(176, 100, 46, "#2a2a2a", chars="0000", sx=.8)
    k.tag("Isaiah 117", 140, 24, "#1c1c1c", SANS, "800", 0)


@tn("Explore TN (Jeep)")
def explore_tn(k):
    k.face = "#0e0e0e"
    k.add(g(sh.jeep_outline(), 4, 58, 1.1),
          path("M120 130 L160 90 L176 104 L196 78 L222 108 L240 96 L276 130", "none", stroke="#ffffff", sw=1.6),
          path("M160 90 L166 100 L172 96 M196 78 L202 92 L210 88", "none", stroke="#ffffff", sw=1.2),
          decals("#4a4a4a", bl=True))
    k.head("TENNESSEE", 32, 29, "#ffffff", SANS, "700", 0.4)
    k.serial(176, 98, 46, "#f2f2f2", chars="0000", sx=.78)
    k.tag("explore tn", 140, 18, "#ffffff", SCRIPT, "400", 0.5, "italic", x=216)


@tn("Kappa Alpha Psi")
def kappa_alpha_psi(k):
    k.face = "#f1efc8"
    k.add(decals("#b0aa80", bl=True), g(sh.crest("#c8102e", "#e2b53a"), 30, 48, .9),
          text(16, 56, "K", 14, "#c8102e", "400", OLDSERIF), text(16, 74, "A", 14, "#c8102e", "400", OLDSERIF),
          text(16, 92, "Ψ", 14, "#c8102e", "400", OLDSERIF), text(56, 120, "1911", 9, "#c8102e", "700", SERIF))
    k.head("TENNESSEE", 31, 24, "#141414", SANS, "500", 2.4)
    k.serial(176, 106, 62, "#141414", chars="000")
    k.over(text(250, 72, "N", 22, "#141414", sx=.8), text(250, 98, "U", 22, "#141414", sx=.8))
    k.tag("Kappa Alpha Psi", 139, 18, "#c8102e", OLDSERIF, "400", 0.4)


@tn("Le Bonheur Children's Hospital")
def le_bonheur(k):
    k.face = "#ffffff"
    k.add(g(sh.heart(), 10, 46, 1.2), decals("#b8bec6", bl=True))
    k.head(TN, 34, 30, "#1f7fbf", SANS, "500", 0)
    k.serial(180, 100, 46, "#1f3f6a", chars="0000", sx=.78)
    k.tag("Le Bonheur", 132, 20, "#1f6faf", SERIF, "500", 0, x=196)
    k.tag("Children's Hospital", 143, 9, "#d8282a", SANS, "500", 0, x=208)


@tn("Lineman Power Tennessee")
def lineman(k):
    k.face = k.lin([(0, "#cbc6dc"), (.5, "#8a84a8"), (1, "#4a4466")])
    k.add("".join(pine(x, 120, 40 + (x * 7) % 30, "#3a3554", .55) for x in range(100, 300, 14)),
          "".join(pine(x, 120, 24 + (x * 5) % 20, "#25213a", .8) for x in range(92, 300, 22)),
          g(sh.lineman_pole("#141414"), 22, 10, 1.0), rect(0, 118, 300, 32, "#141418"), decals("#6a6488", bl=True))
    k.head("TENNESSEE", 30, 24, "#ffffff", SANS, "500", 4)
    k.serial(176, 104, 62, "#141414", chars="0000", sx=.72)
    k.over(text(266, 72, "L", 20, "#141414", sx=.8), text(266, 96, "T", 20, "#141414", sx=.8))
    k.tag("LINEMEN POWER TENNESSEE", 134, 11, "#ffffff", SANS, "500", 0.8)
    k.tag("POWERINGTENNESSEE.ORG", 143, 5.5, "#c8c8c8", SANS, "600", 0.8)


@tn("Masons")
def masons(k):
    k.face = "#f6f7f9"
    k.add(decals("#9aa3ad", bl=True), rect(16, 48, 56, 56, "#1f2f8a"), g(sh.square_compass(), 19, 52, 1.0))
    k.head("TENNESSEE", 32, 28, NAVY, OLDSERIF, "400", 0.6)
    k.add(text(262, 32, "09", 15, "#141414", "500"), rect(248, 14, 28, 24, "none", rx=3, stroke="#141414", sw=1))
    k.serial(204, 104, 62, "#141414", chars="0000", stack="ML")
    k.add(rect(76, 118, 164, 24, "#1f2f8a"))
    k.tag("MASON", 138, 20, "#f2c230", SANS, "800", 1.6, x=158)


@tn("Memphis Grizzlies")
def grizzlies(k):
    k.face = k.lin([(0, "#1f2a4a"), (1, "#0e1630")])
    k.add(path("M0 128 L60 128 C70 128 76 122 76 112 L76 40", "none", stroke="#5d76a9", sw=4),
          path("M0 136 L66 136 C80 136 84 128 84 114 L84 40", "none", stroke="#bed4e9", sw=2),
          path("M84 128 L300 128", "none", stroke="#5d76a9", sw=3),
          g(sh.bear_head("#ffffff", "#1f2a4a"), 14, 48, .92), decals("#5d76a9", bl=True))
    k.head("TENNESSEE", 33, 24, "#bed4e9", SANS, "800", 1.6)
    k.serial(196, 106, 64, "#ffffff", chars="0000", stack="MB")
    k.tag("MEMPHIS GRIZZLIES", 143, 13, "#8fa3c4", SANS, "800", 1)


@tn("Memphis Rock-N-Soul Museum")
def rock_n_soul(k):
    k.face = k.lin([(0, "#2a6fc4"), (.5, "#3f8ae0"), (1, "#1f4f9a")], x2=1, y2=1)
    k.add(path("M0 60 C80 40 220 30 300 50", "none", stroke="#ffffff", sw=18, opacity=.12),
          g(sh.guitar(k.rad([(0, "#f7c23a"), (.55, "#e0701e"), (1, "#5a1a08")], .3, .5, .7)), 0, 44, 1.42, 1.1, rotate=-6), decals("#7aa8e0", bl=True))
    k.head("TENNESSEE", 31, 26, "#5fd84a", SANS, "700", 0.4, stroke="#ffffff", sw=1.4)
    k.add(rect(258, 12, 28, 24, "#ffffff", rx=3), text(272, 30, "13", 16, "#141414"))
    k.serial(196, 104, 62, "#ffffff", chars="0000", stroke="#1f4f9a", sw=1)
    k.tag("The State of", 127, 13, "#ffffff", SANS, "700", 0.2, "italic", x=196)
    k.tag("American Music", 142, 14, "#ffffff", SANS, "700", 0.2, "italic", x=196)


@tn("Monroe Carell Jr. Children's Hospital at Vanderbilt")
def vanderbilt_childrens(k):
    k.face = k.lin([(0, "#f7c21e"), (1, "#f2a81e")])
    k.add(rect(26, 46, 230, 62, "#ffffff"), g(sh.paper_dolls("#e8322a"), 0, 56, 1.15),
          g(sh.paper_dolls("#e8322a"), 30, 118, .45), decals("#c49a2a", bl=True))
    k.head(TN, 32, 30, "#e8322a", OLDSERIF, "400", 0.4)
    k.add(rect(252, 12, 28, 24, "#ffffff", rx=3, stroke="#141414", sw=1.2), text(266, 30, "18", 16, "#141414"))
    k.serial(170, 104, 66, "#141414", chars="0000")
    k.over(text(266, 72, "V", 20, "#141414", sx=.8), text(266, 98, "H", 20, "#141414", sx=.8))
    k.tag("Monroe Carell Jr.", 118, 6.5, "#141414", SERIF, "400", 0)
    k.tag("Children's Hospital", 134, 15, "#e8322a", BRUSH, "700", 0.3)
    k.tag("at Vanderbilt", 146, 7, "#141414", SERIF, "400", 0)


@tn("Nashville Humane Association")
def nashville_humane(k):
    k.face = "#ffffff"
    k.add(g(sh.skyline_nash("#a8dcee"), 0, 76), rect(0, 122, 300, 28, "#a8dcee"),
          circle(262, 72, 20, "#ffffff", stroke="#f2c230", sw=3), circle(254, 72, 9, "#3a8ad0"),
          circle(270, 74, 9, "#e8322a"), decals("#b8bec6", bl=True))
    k.head("TENNESSEE", 32, 24, "#2a2a2a", SANS, "300", 2.4)
    k.serial(150, 96, 46, "#2a2a2a", chars="0000", sx=.78)
    k.tag("NASHVILLE HUMANE", 134, 13, "#1c1c1c", SANS, "600", 1)
    k.tag("HELPING HOMELESS ANIMALS", 145, 7.5, "#1c1c1c", SANS, "600", 1)


@tn("Nashville Predators")
def predators(k):
    k.face = "#ffffff"
    k.add(rect(0, 0, 300, 38, k.lin([(0, "#ffb81c"), (1, "#f39a1e")])), rect(0, 116, 300, 34, "#ffb81c"),
          rect(0, 38, 300, 2, "#041e42"), rect(0, 114, 300, 2, "#041e42"),
          g(sh.claw(), 222, 54, 1.0), decals("#c4a23a", bl=True))
    k.head("TENNESSEE", 31, 26, "#041e42", SANS, "900", 1, "italic")
    k.add(text(268, 30, "14", 15, "#041e42"), rect(254, 12, 28, 24, "none", rx=3, stroke="#041e42", sw=1.2))
    k.serial(118, 106, 62, "#141414", chars="0000")
    k.over(text(198, 74, "H", 20, "#141414", sx=.8), text(198, 100, "L", 20, "#141414", sx=.8))
    k.tag("N A S H V I L L E", 128, 7, "#041e42", SANS, "800", 1.2, "italic")
    k.tag("PREDATORS", 145, 17, "#ffffff", SANS, "900", 1.6, "italic", stroke="#041e42", sw=3)


@tn("Nashville SC")
def nashville_sc(k):
    k.face = k.lin([(0, "#2a2a7a"), (1, "#1a1a5a")])
    for i in range(8):
        k.add(path(f"M{40 + i * 36} 0 L{20 + i * 36} 40 L{28 + i * 36} 40 L{48 + i * 36} 0 Z", "#3a3a8a", .6))
    k.add(rect(0, 40, 300, 2, "#ece83a"), rect(0, 108, 300, 2, "#ece83a"),
          g(sh.soccer_crest(), 18, 48, 1.0), decals("#5a5aa0", bl=True))
    k.head("TENNESSEE", 31, 23, "#ece83a", SANS, "900", 1.2)
    k.serial(176, 100, 44, "#ffffff", chars="0000", sx=.78)
    k.tag("NASHVILLE SC", 141, 26, "#ece83a", CONDENSED, "900", 0.6, sx=.85)


@tn("National Rifle Association")
def nra(k):
    k.face = "#f5f6f8"
    k.add(decals("#9aa3ad", bl=True), circle(150, 78, 24, "#c8322a", stroke="#141414", sw=2.4),
          circle(150, 78, 15, "#ffffff"), path("M138 82 C142 70 158 68 162 76 L170 72 L160 86 L140 88 Z", "#141414"))
    k.head("TENNESSEE", 33, 28, NAVY, SANS, "800", 0.6)
    k.serial(92, 106, 64, "#141414", chars="00", stack="NR")
    k.over(text(218, 106, "00", 64 * 1.16, "#141414", "700", SANS, sx=.72))
    k.tag("The National Rifle Association", 138, 15, "#c8322a", CONDENSED, "700", 0.2, sx=.9)


@tn("National Wild Turkey Federation")
def nwtf(k):
    k.face = "#f6f7f5"
    k.add(rect(0, 0, 300, 36, "#c8322a"), rect(0, 122, 300, 28, "#3f6b2a"),
          g(sh.buck(), 6, 48, 1.0), g(sh.turkey(), 40, 66, .8), decals("#9aa3ad", tl=False))
    k.add(text(80, 58, "NWTF", 15, "#141414", "900", SERIF), star(82, 40, 2, "#141414"))
    k.head("TENNESSEE", 28, 24, "#ffffff", OLDSERIF, "400", 1.4)
    k.add(rect(258, 10, 28, 22, "#ffffff", rx=3), text(272, 28, "16", 16, "#c8322a"))
    k.serial(206, 106, 62, "#141414", chars="0000", stack="NW")
    k.tag("Conserve. Hunt. Share.", 140, 14, "#ffffff", SANS, "800", 0.6)


@tn("Niswonger Children's Hospital")
def niswonger(k):
    k.face = "#ffffff"
    k.add(path("M0 50 C60 40 140 70 300 60 L300 130 L0 130 Z", "#d6ead2"),
          path("M0 80 C80 70 160 90 300 84 L300 150 L0 150 Z", "#b9d8b0", .7),
          g(sh.teddy(), 206, 52, 1.05), decals("#9aa3ad", bl=True, tr=False))
    k.head(TN, 34, 30, "#141414", SANS, "500", 0.4)
    k.serial(130, 108, 66, "#141414", chars="0000", stack="AD")
    k.tag("NISWONGER", 120, 6.5, "#4a4a4a", SANS, "700", 2.4, x=140)
    k.tag("Children's", 136, 18, "#1f5fbf", SANS, "800", 0, x=140)
    k.tag("HOSPITAL", 146, 6, "#4a4a4a", SANS, "700", 2.4, x=140)


@tn("Old Friends Senior Dog Sanctuary")
def old_friends(k):
    k.face = "#ffffff"
    for i, (x, y, c) in enumerate(((218, 50, "#d8b48a"), (246, 40, "#c88a3a"), (264, 66, "#e8d8c0"),
                                   (232, 74, "#8a5a2a"), (252, 92, "#d9a04a"), (222, 98, "#b0b0b0"))):
        k.add(g(sh.dog_head(c), x, y, .82))
    k.add(decals("#9aa3ad", bl=True))
    k.head("TENNESSEE", 35, 31, "#141414", SANS, "800", 0.4, x=146)
    k.serial(136, 92, 46, "#e6e8ea", chars="0000", sx=.78)
    k.tag("OLD FRIENDS", 120, 18, "#141414", SANS, "800", 0.4, x=140)
    k.tag("SENIOR DOG SANCTUARY", 134, 11, "#141414", SANS, "800", 0.4, x=140)
    k.tag("Where Love Never Grows Old", 144, 6.5, "#3a3a3a", SANS, "500", 0.2, "italic", x=140)


@tn("Omega Psi Phi")
def omega_psi_phi(k):
    k.face = "#f5f5f7"
    k.add(decals("#9aa3ad", bl=True), circle(52, 72, 24, "#5a2a8a", stroke="#3a8a3a", sw=4),
          g(sh.crest("#5a2a8a", "#e2b53a"), 32, 54, .7),
          text(18, 58, "Ω", 18, "#5a2a8a", "700", SERIF), text(18, 80, "Ψ", 18, "#5a2a8a", "700", SERIF),
          text(18, 102, "Φ", 18, "#5a2a8a", "700", SERIF))
    k.head("TENNESSEE", 33, 30, "#5a2a8a", OLDSERIF, "400", 0.4)
    k.serial(196, 106, 64, "#141414", chars="0000")
    k.tag("\"Friendship Is Essential to the Soul\"", 127, 8, "#5a2a8a", SERIF, "400", 0, "italic", x=196)
    k.tag("OMEGA PSI PHI FRATERNITY", 141, 13, "#5a2a8a", CONDENSED, "700", 0.2, x=190, sx=.9)


def _college(k, top, band, head_fill, tag, tag_fill, mark, stack, serial_fill="#141414", face="#ffffff",
             head_family=OLDSERIF, tag_family=SANS, italic=None, sub=None):
    """The shared Tennessee college layout: coloured header band, school mark
    at left (school-coloured lettering, never the logo), coloured tag band."""
    k.face = face
    if top:
        k.add(rect(0, 0, 300, 38, top))
    if band:
        k.add(rect(0, 116, 300, 34, band))
    k.add(mark, decals("#9aa3ad", bl=True))
    k.head("TENNESSEE", 31, 26, head_fill, head_family, "700", 1, italic)
    k.serial(196, 104, 60, serial_fill, chars="0000", stack=stack)
    k.tag(tag, 140 if not sub else 134, 17, tag_fill, tag_family, "800", 0.8, italic)
    if sub:
        k.tag(sub, 146, 8, tag_fill, tag_family, "600", 0.6)


def letter(x, y, body, size, fill, stroke=None, family=SLAB, sx=None):
    return text(x, y, body, size, fill, "900", family, stroke=stroke, sw=2 if stroke else None, sx=sx)
