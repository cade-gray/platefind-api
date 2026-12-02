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
