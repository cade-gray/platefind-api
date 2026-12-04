"""California special interest plates, drawn against the DMV's plate pages
(dmv.ca.gov, Special Interest License Plates). California's frame: the red
brush-script California across the top between two small MO and YR sticker
boxes, a dark navy serial in tall narrow dies, the sponsor's picture at left
or behind the number, and the cause in small capitals along the bottom
between two bolt dots."""

import math

from kit import (CONDENSED, OLDSERIF, SANS, circle, drawn, ellipse, g, line, mountains, path, poly, rect,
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
