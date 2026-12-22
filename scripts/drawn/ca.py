"""California special interest plates, drawn against the DMV's plate pages
(dmv.ca.gov, Special Interest License Plates). California's frame: the red
brush-script California across the top between two small MO and YR sticker
boxes, a dark navy serial in tall narrow dies, the sponsor's picture at left
or behind the number, and the cause in small capitals along the bottom
between two bolt dots."""

import math

from kit import (CONDENSED, OLDSERIF, SANS, SERIF, circle, drawn, ellipse, g, line, mountains, path, poly, rect,
                 star, text)

CA = "California"
RED = "#c8202e"
NAVY = "#14234f"
SCRIPT_CA = "'Brush Script MT','Segoe Script','Snell Roundhand',cursive"


def ca(design):
    return drawn(CA, design)


def frame(k, face="#f4f5f6", head_fill=RED, boxes="#d8a0a0", dots="#2a2a2a", head="California", family=SCRIPT_CA,
          size=40, weight="400", style="italic", ls=0):
    k.face = face
    if boxes:
        k.add(rect(14, 12, 32, 16, "none", stroke=boxes, sw=1), rect(254, 12, 32, 16, "none", stroke=boxes, sw=1),
              text(30, 22, "MO", 5, boxes, "700", SANS), text(270, 22, "YR", 5, boxes, "700", SANS))
    if dots:
        k.add(circle(74, 10, 2, dots), circle(226, 10, 2, dots))
        k.over(circle(74, 140, 2, dots), circle(226, 140, 2, dots))
    k.head(head, 44, size, head_fill, family, weight, ls, style=style, fit=None)


def number(k, x=178, chars=None, fill=NAVY, y=118, size=78, sx=.6):
    k.serial(x, y, size, fill, chars=chars or k.number(3, 3), sx=sx,
             family=SANS, weight="700", ls=1)


def tag(k, body, fill=RED, size=10, y=141, family=SANS, weight="800", ls=1):
    k.tag(body, y, size, fill, family, weight, ls, x=150, fit=140)


@ca("1960s Legacy")
def legacy_1960s(k):
    k.face = "#141414"
    gold = "#e8b830"
    k.add(rect(24, 14, 252, 30, "#1c1c1c", rx=3), circle(70, 10, 2.4, "#d8d8d8"), circle(230, 10, 2.4, "#d8d8d8"),
          circle(70, 140, 2.4, "#d8d8d8"), circle(230, 140, 2.4, "#d8d8d8"))
    k.head("CALIFORNIA", 38, 22, gold, SANS, "800", 4, fit=None)
    k.serial(150, 120, 74, gold, chars=k.number(3, 3), sx=.64,
             family=SANS, weight="500", ls=2)


@ca("Coastal Commission Whale Tail")
def whale_tail(k):
    frame(k, k.lin([(0, "#cfe4f6"), (.5, "#eef6fb"), (.7, "#6aa8dc"), (1, "#2a6ac0")]))
    k.add(ellipse(80, 70, 60, 10, "#ffffff", .8), ellipse(230, 84, 70, 12, "#ffffff", .8),
          rect(0, 104, 300, 46, "#3a7ad0", opacity=.7),
          g(path("M0 0 C-8 -16 -4 -32 -6 -48 C-22 -52 -42 -60 -52 -78 C-28 -70 -12 -66 0 -58 C12 -66 28 -70 52 -78 "
                 "C42 -60 22 -52 6 -48 C4 -32 8 -16 0 0 Z", "#6a6e78"), 150, 116, 1.25),
          ellipse(150, 114, 40, 6, "#ffffff", .85))
    k.tag("PROTECT OUR COAST & OCEAN", 141, 8.6, "#ffffff", SANS, "800", 1, stroke="#2a4a8a", sw=.4)


@ca("Arts Council")
def arts_council(k):
    frame(k)
    for i, x in enumerate((10, 18, 26, 34)):
        k.add(line(x + 4, 130, x, 30 + i * 4, "#c8902a", 1.6),
              path(f"M{x - 8} {30 + i * 4} C{x - 4} {24 + i * 4} {x + 4} {24 + i * 4} {x + 8} {30 + i * 4}", "none",
                   stroke="#2a9a5a", sw=3), path(f"M{x - 6} {26 + i * 4} L{x + 6} {34 + i * 4}", "none", stroke="#3ab0d8", sw=2))
    k.add(rect(0, 126, 300, 6, "#2a5ac8"), rect(0, 122, 300, 4, "#f2c230"), circle(254, 112, 18, "#e8902a"))
    number(k, 180, "SAM123")


@ca("Breast Cancer Awareness")
def breast_cancer(k):
    frame(k, k.rad([(0, "#f8d8ec"), (1, "#d890c0")], cx=.2, cy=.6, r=.9), boxes=RED, dots="#ffffff")
    for a in range(0, 360, 20):
        k.add(line(40, 92, 40 + 300 * math.cos(math.radians(a)),
                   92 + 300 * math.sin(math.radians(a)), "#ffffff", 3, .25))
    k.add(g(path("M-14 40 L8 -6 C14 -18 8 -28 0 -28 C-8 -28 -14 -18 -8 -6 L14 40", "none", stroke="#e2457a", sw=9,
                 join="round"), 38, 92, 1.1))
    number(k, 186, "SAM123", "#141c3a")
    tag(k, "EARLY DETECTION SAVES LIVES", "#c8205a", 9)


@ca("California Agriculture")
def agriculture(k):
    frame(k, "#fbfbfb")
    k.add(rect(14, 60, 30, 52, k.lin([(0, "#7ad0f0"), (.4, "#f2e24a"), (.5, "#6ac04a"), (1, "#2a8a3a")]), rx=2),
          circle(29, 82, 7, "#f2d23a"),
          "".join(line(29, 112, 14 + i * 7, 86, "#2a7a2a", 1) for i in range(5)))
    number(k, 180, "SAM123")
    k.tag("A G R I C U L T U R E", 141, 9, RED, SANS, "900", 2, x=150, fit=150)


@ca("California Museums")
def museums(k):
    frame(k, "#ffffff", boxes=None)
    k.add(rect(14, 12, 30, 18, "#ffffff", stroke="#141414", sw=1), text(29, 25, "MAY", 9, NAVY, "800", SANS),
          rect(254, 12, 34, 18, "#f28a1e"), text(271, 25, "2014", 9, NAVY, "800", SANS))
    # a cartoon beagle dancing, drawn generically
    k.add(path("M26 58 C24 52 30 46 38 50 C46 46 52 52 50 58", "none", stroke="#141414", sw=1.4),
          ellipse(28, 58, 5, 9, "#141414", rotate=30), circle(46, 64, 2, "#141414"),
          path("M28 72 C26 86 30 98 38 104 C46 98 50 86 48 72 Z", "#ffffff"),
          path("M28 72 C26 86 30 98 38 104 C46 98 50 86 48 72", "none", stroke="#141414", sw=1.4),
          path("M28 78 L16 70 M48 78 L58 70 M32 104 L24 114 M44 104 L52 112", "none", stroke="#141414", sw=1.6),
          rect(30, 120, 14, 10, "#f2c230"))
    number(k, 186, "123ABC", NAVY, 118, 74, .58)
    tag(k, "museums are for everyone", RED, 11, family=SANS, weight="700", ls=0)


@ca("Collegiate")
def collegiate(k):
    frame(k)
    k.add(path("M14 78 C18 70 32 68 40 72 L48 70 L46 78 L40 80 L40 88 L34 88 L33 82 L24 82 L22 88 L16 88 Z", "#f2b42a"),
          text(30, 104, "UCLA", 12, "#2774ae", "900", SANS))
    number(k, 182, "SAM123")
    k.add(rect(70, 128, 160, 10, "#f2c230"))
    k.tag("UCLA ALUMNI", 136, 8, NAVY, SANS, "900", 2, x=150)


@ca("Firefighters")
def firefighters(k):
    frame(k)
    k.add(rect(14, 58, 24, 74, k.lin([(0, "#f2a22a"), (.5, "#d84a1a"), (1, "#7a1a0a")])),
          path("M22 130 L22 100 C20 90 24 82 28 80 C32 82 34 90 32 100 L32 130 Z", "#2a1a10"),
          circle(27, 76, 4, "#2a1a10"), rect(40, 128, 250, 8, "#141414"))
    number(k, 182, "SAM123")
    k.tag("FIREFIGHTERS", 135, 6.4, RED, SANS, "900", 2, x=170)


@ca("Lake Tahoe")
def lake_tahoe(k):
    frame(k, k.lin([(0, "#f6b04a"), (.3, "#f8e0b0"), (.45, "#ffffff"), (.6, "#bfe0f2"), (1, "#3a9ad8")]))
    k.add(mountains(64, "#ffffff", [(20, 14), (60, 22), (110, 10), (160, 20), (210, 12), (260, 22)]),
          mountains(68, "#8ab0d8", [(30, 8), (80, 14), (140, 6), (200, 14), (270, 10)], .8),
          rect(0, 68, 300, 6, "#ffffff", opacity=.8))
    number(k, 150, "3SAM123")
    k.tag("PROTECT LAKE TAHOE", 141, 8, "#8a9ad8", OLDSERIF, "700", 1, x=150)


@ca("Memorial")
def memorial(k):
    k.face = k.lin([(0, "#bcd4f0"), (1, "#e8eef8")], x2=1, y2=1)
    k.add(rect(0, 50, 300, 90, "#e8f0fa", opacity=.4))
    for i in range(5):
        k.add(rect(110, 46 + i * 16, 190, 7, "#e85a4a", opacity=.55))
    k.add(rect(0, 30, 70, 60, "#2a4aa8", opacity=.45),
          "".join(star(10 + (i % 4) * 16, 40 + (i // 4) * 14, 3.5, "#ffffff", opacity=.8) for i in range(12)),
          rect(14, 12, 32, 16, "none", stroke=RED, sw=1), rect(254, 12, 32, 16, "none", stroke=RED, sw=1),
          rect(258, 18, 24, 3, RED), circle(74, 10, 2, "#141414"), circle(226, 10, 2, "#141414"))
    k.head("CALIFORNIA", 38, 26, RED, SANS, "500", 1, fit=None)
    number(k, 154, "SAM123")
    k.over(circle(74, 140, 2, "#141414"), circle(226, 140, 2, "#141414"))
    k.tag("WE WILL NEVER FORGET", 141, 8.4, "#2a4aa8", SANS, "900", 1, x=150)


@ca("Pet Lovers")
def pet_lovers(k):
    frame(k, "#ffffff")
    k.add(rect(12, 60, 26, 72, "#f2e8f6", stroke="#5a5aa8", sw=1),
          "".join(line(25, 72, 12 + i * 6.5, 60, "#e86a4a", 1.4) for i in range(5)),
          rect(18, 62, 14, 6, "#f2c230"),
          ellipse(25, 96, 9, 12, "#b0a8d8"), ellipse(18, 92, 3, 8, "#8a80c0"), ellipse(32, 92, 3, 8, "#8a80c0"),
          circle(22, 94, 1.2, "#141414"), circle(28, 94, 1.2, "#141414"), ellipse(25, 102, 3, 2, "#5a3a3a"),
          rect(16, 108, 18, 22, "#d8a0d0"))
    number(k, 180, "123SAM", "#1c4a8a")
    k.tag("SPAY & NEUTER SAVES LIVES", 141, 9, RED, CONDENSED, "800", .4, x=150, fit=150)


@ca("Veterans' Organizations")
def veterans(k):
    frame(k, "#ffffff")
    k.add(rect(14, 60, 40, 60, "none", stroke="#e0c0c0", sw=1), rect(0, 128, 300, 12, RED))
    number(k, 186, "SAM123", "#1c3a9a", sx=.6)
    k.tag("HONORING VETERANS", 137.5, 9, "#ffffff", SANS, "900", 1, x=150)


@ca("Yosemite")
def yosemite(k):
    frame(k, k.lin([(0, "#bfe0f0"), (.6, "#eef0f4"), (1, "#f2f2f4")]))
    k.add(path("M0 150 L0 70 C20 60 40 64 54 90 L80 150 Z", "#b8a8d8", .8),
          path("M110 150 C120 100 150 60 170 52 C190 50 200 80 210 150 Z", "#c8b8e0", .7),
          path("M220 150 L240 70 C250 60 270 62 300 70 L300 150 Z", "#a898d0", .8),
          rect(0, 126, 300, 24, "#e8e0f0", opacity=.6))
    number(k, 150, "3SAM123")
    k.tag("YOSEMITE NATIONAL PARK", 141, 8, RED, SANS, "900", 1, x=150)


@ca("Have a Heart, Be a Star, Help Our Kids")
def kids(k):
    frame(k, k.lin([(0, "#f2f4f6"), (.8, "#f2f4f6"), (1, "#8ad06a")]))
    k.add(path("M0 128 C80 120 200 132 300 124 L300 150 L0 150 Z", "#9ad86a"),
          "".join(circle(10 + i * 23, 128 + (i % 3) * 3, 2.2, "#f2b42a") for i in range(13)),
          path("M22 112 L14 82 C13 78 18 76 20 80 L26 96 L22 66 C22 62 27 62 28 66 L32 92 L34 62 C34 58 39 58 39 62 "
               "L40 92 L44 68 C45 64 50 65 49 69 L46 100 L54 90 C57 87 61 90 58 94 L46 116 C42 122 28 122 22 112 Z", NAVY))
    number(k, 184, "SAM123")


# ------------------------------------------------- added Dec 2026: the DMV's
# San Francisco 49ers plate and its special recognition plates (REG 17A).
# The older recognition plates sit on the 1980s and sunset bases the DMV
# still shows for them: plain silver-white, CALIFORNIA in spaced red block
# capitals, a blue serial.

BLUE = "#2a3a9a"


def block_frame(k, boxes="#d8d8d8"):
    k.face = "#eeeff1"
    k.add(rect(14, 14, 34, 22, "none", stroke=boxes, sw=1), rect(252, 14, 34, 22, "none", stroke=boxes, sw=1),
          circle(74, 10, 2, "#ffffff"), circle(226, 10, 2, "#ffffff"))
    k.over(circle(74, 140, 2, "#ffffff"), circle(226, 140, 2, "#ffffff"))
    k.head("CALIFORNIA", 37, 22, "#d42a3a", SANS, "500", 5, fit=None)


@ca("San Francisco 49ers")
def niners(k):
    frame(k, "#f6f6f7", boxes=RED, dots=None)
    # the team mark becomes a plain red oval with a gold rim and SF in white
    k.add(ellipse(32, 80, 26, 16, "#141414"), ellipse(32, 80, 24, 14, "#c9a23a"), ellipse(32, 80, 21.5, 12, "#aa0000"),
          text(32, 86, "SF", 16, "#ffffff", "900", SERIF),
          "".join(rect(8, y, 284, 2.4, c) for y, c in ((124, RED), (128, "#c9a23a"), (132, RED), (136, "#c9a23a"))),
          rect(84, 121, 132, 20, RED))
    number(k, 176, "A123A1", NAVY, 116, 74, .62)
    k.tag("FAITHFUL to STATE PARKS", 136, 10, "#ffffff", SERIF, "800", .6, x=150, fit=124)


@ca("Amateur Radio Call Letters")
def amateur_radio(k):
    frame(k, "#f2f2f4", boxes="#e0a0a0", dots="#ffffff")
    k.serial(150, 120, 70, BLUE, chars="W6BXX", sx=.6, family=SANS, weight="700", ls=2)


@ca("Congressional Medal of Honor")
def medal_of_honor(k):
    k.face = "#eeeae6"
    k.add(rect(14, 26, 272, 3, "#f08a3a"), rect(14, 32, 272, 2, "#f08a3a"), rect(14, 37, 272, 3, "#f08a3a"),
          circle(150, 30, 17, "#f6a040"), rect(130, 30, 40, 12, "#eeeae6"),
          rect(132, 31, 36, 2, "#f08a3a"), rect(132, 36, 36, 2, "#f08a3a"),
          text(32, 31, "MONTH", 5, "#e0803a", "700", SANS), text(268, 31, "YEAR", 5, "#e0803a", "700", SANS),
          circle(46, 14, 2, "#ffffff"), circle(254, 14, 2, "#ffffff"))
    k.head("CALIFORNIA", 38, 28, "#d42a2a", SANS, "800", 2, fit=None)
    k.add(text(128, 80, "CONGRESSIONAL", 21, "#3a4aa8", "700", SANS, sx=.82),
          text(128, 108, "MEDAL OF HONOR", 21, "#3a4aa8", "700", SANS, sx=.82))
    k.serial(256, 108, 60, "#3a4aa8", chars="48", sx=.6, family=SANS, weight="500")
    k.tag("The Golden State", 137, 9, "#e0803a", SANS, "500", .4, x=150)


@ca("Gold Star Family")
def gold_star(k):
    frame(k, "#ffffff", boxes="#e0b0b0", dots="#141414")
    k.add(circle(30, 86, 19, "#1c2a6a"), circle(30, 86, 15, "none", stroke="#c9a23a", sw=.8),
          star(30, 86, 11, "#d8b040", stroke="#8a6a18", sw=.5),
          rect(72, 122, 154, 14, "#1c2a6a", rx=3),
          path("M262 132 L272 120 L282 132 Z", "#2a8ab0"))
    number(k, 174, "SAMPLE", "#1c3a8a", 116, 72, .56)
    k.tag("GOLD STAR FAMILY", 133, 9.5, "#e2c040", SANS, "900", 1, x=149, fit=146)


@ca("Ex-Prisoner of War")
def ex_pow(k):
    frame(k, "#f2f2f4", head_fill="#e8502a", boxes="#f0b0a0", dots=None)
    k.add(rect(14, 54, 26, 26, "#3a4a8a"), rect(20, 54, 4, 26, "#ffffff"), rect(30, 54, 4, 26, "#ffffff"),
          rect(25, 54, 4, 26, "#141414"),
          circle(27, 98, 11, "#9a7a3a", stroke="#5a4418", sw=.8), circle(27, 98, 7, "none", stroke="#5a4418", sw=.6),
          rect(8, 128, 284, 12, "#e8502a"))
    k.add(text(58, 68, "P", 20, "#2a2a7a", "700", SANS), text(72, 92, "O", 20, "#2a2a7a", "700", SANS),
          text(86, 116, "W", 20, "#2a2a7a", "700", SANS))
    k.serial(196, 118, 80, "#3a4ab0", chars="9999", sx=.62, family=SANS, weight="500")
    k.tag("EX-PRISONER OF WAR", 137.5, 8.5, "#ffffff", SANS, "900", 2, x=150)


@ca("Legion of Valor")
def legion_of_valor(k):
    block_frame(k)
    k.add(text(52, 76, "LEGION", 15, "#3a4aa8", "500", SANS, ls=2), text(52, 98, "OF", 15, "#3a4aa8", "500", SANS, ls=2),
          text(52, 120, "VALOR", 15, "#3a4aa8", "500", SANS, ls=2),
          rect(236, 62, 40, 60, "#e6e6e8", stroke="#d8d8d8", sw=.8),
          rect(249, 66, 14, 16, "#7a3aa8"), rect(249, 66, 3, 16, "#d42a2a"), rect(260, 66, 3, 16, "#d42a2a"),
          g(path("M0 -14 L4 -4 L14 0 L4 4 L0 14 L-4 4 L-14 0 L-4 -4 Z", "#c9902a", stroke="#7a5418", sw=.6), 256, 100, 1))
    k.serial(160, 118, 72, "#2a2aa0", chars="140", sx=.62, family=SANS, weight="500", ls=4)


@ca("Pearl Harbor Survivor")
def pearl_harbor(k):
    block_frame(k)
    k.add(rect(20, 22, 22, 6, "#2a3aa0"), rect(258, 22, 22, 6, "#2a3aa0"))
    for y, word in ((74, "PEARL"), (98, "HARBOR"), (122, "SURVIVOR")):
        k.add(text(14, y, word[0], 22, "#2a3aa0", "700", SANS, anchor="start"),
              text(30, y, word[1:], 15, "#2a3aa0", "700", SANS, anchor="start"))
    k.serial(214, 120, 78, "#2a2aa0", chars="2911", sx=.6, family=SANS, weight="500", ls=2)


@ca("Purple Heart")
def purple_heart(k):
    block_frame(k)
    k.add(rect(20, 22, 22, 6, "#e8d82a"), rect(258, 22, 22, 6, "#e8d82a"),
          text(30, 60, "PURPLE", 4.6, "#6a3a9a", "700", SANS), text(30, 65, "HEART", 4.6, "#6a3a9a", "700", SANS),
          rect(19, 68, 22, 24, "#7a3aa8"), rect(19, 68, 2.5, 24, "#ffffff"), rect(38.5, 68, 2.5, 24, "#ffffff"),
          path("M30 126 L16 106 C12 96 22 90 30 98 C38 90 48 96 44 106 Z", "#7a3aa8", stroke="#d8b040", sw=2.4),
          ellipse(30, 106, 4, 6, "#d8b040"))
    k.serial(172, 118, 74, "#4a3a9a", chars="6853PH", sx=.56, family=SANS, weight="500")
    k.tag("COMBAT WOUNDED", 138, 10, "#6a3a9a", SANS, "700", 1, x=172)
