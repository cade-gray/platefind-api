"""Virginia specialty plates, drawn against the DMV plate search pages
(dmv.virginia.gov/vehicles/license-plates/search/<plate>). Virginia's frame:
white face, VIRGINIA in blue serif capitals between small MONTH and YEAR
boxes, a navy serial in narrow dies, a small picture at left and the cause
along the bottom between two dots."""

from kit import (BRUSH, CONDENSED, OLDSERIF, SANS, SCRIPT, SERIF, circle, drawn, ellipse, g, hills, line,
                 mountains, path, poly, rect, star, text, W)
import shapes as sh

VA = "Virginia"
BLUE = "#1f3a9a"
NAVY = "#1b2a6b"


def va(design):
    return drawn(VA, design)


def frame(k, face="#f6f7fa", head="VIRGINIA", head_fill=BLUE, head_family=OLDSERIF, head_style=None, boxes=True):
    k.face = face
    if boxes:
        for x, label in ((14, "MONTH"), (258, "YEAR")):
            k.add(rect(x, 14, 28, 9, "#1f3a9a"), text(x + 14, 21, label, 5, "#ffffff", "700", SANS))
    k.head(head, 33, 26, head_fill, head_family, "700", 0.6, head_style)


def number(k, x=176, fill=NAVY, chars=None):
    k.serial(x, 108, 64, fill, chars=chars or k.number(3, 3), sx=.62, family=SANS)


def dots_tag(k, body, fill, size=12, family=OLDSERIF, style=None, y=140, x=150):
    k.tag(body, y, size, fill, family, "700", 0.6, style, x=x)
    k.add(circle(x - len(body) * size * .32 - 8, y - 4, 2.2, "#2a2a2a"), circle(x + len(body) * size * .32 + 8, y - 4, 2.2, "#2a2a2a"))


@va("250th American Revolution Anniversary")
def va250(k):
    frame(k, "#f4f5f8", boxes=False)
    k.add(rect(14, 22, 16, 5, BLUE), rect(270, 22, 16, 5, BLUE),
          text(38, 76, "VA", 13, BLUE, "900", SANS), text(62, 76, "250", 13, "#c8202e", "900", SANS),
          text(46, 86, "VIRGINIA'S HISTORY", 4.6, "#c8202e", "800", SANS), text(46, 92, "IS AMERICA'S STORY", 4.6, "#c8202e", "800", SANS))
    number(k, 186)
    k.tag("VA250.ORG", 140, 15, BLUE, SANS, "800", 0.4)


@va("Scenic Patriot")
def scenic_patriot(k):
    frame(k)
    for x, y in ((40, 26), (96, 22), (126, 30), (190, 24), (220, 32)):
        k.add(circle(x, y + 8, 2.6, "#141414"), line(x + 2.4, y + 8, x + 2.4, y - 2, "#141414", 1.2))
    k.add(circle(234, 58, 8, "#e8c4a0"), poly([(220, 52), (234, 42), (248, 52)], "#141414"),
          path("M222 66 L246 66 L250 110 L218 110 Z", "#c8202e"), rect(226, 66, 16, 44, "#ffffff"),
          line(206, 70, 236, 62, "#5a3a1a", 2.4), rect(220, 110, 10, 22, "#141414"), rect(238, 110, 10, 22, "#141414"))
    number(k, 118)


@va("Lighthouses")
def lighthouses(k):
    k.face = k.lin([(0, "#cfe0f6"), (.6, "#eef2fa"), (1, "#e6dcc0")])
    frame(k, k.face)
    k.add(path("M0 120 C60 112 120 122 300 114 L300 150 L0 150 Z", "#d8c8a0"),
          poly([(22, 120), (28, 50), (40, 50), (46, 120)], "#ffffff", stroke="#141414", sw=1),
          "".join(rect(25 + i * .6, 58 + i * 16, 18 - i * 1.2, 7, "#c8202e") for i in range(4)),
          rect(26, 40, 16, 12, "#2a2a2a"), poly([(24, 40), (34, 30), (44, 40)], "#2a2a2a"),
          poly([(58, 120), (62, 60), (72, 60), (76, 120)], "#e8e8e8", stroke="#2a2a2a", sw=1), rect(60, 52, 14, 10, "#2a2a2a"))
    number(k, 186)
    dots_tag(k, "KEEP THE LIGHTS SHINING", "#141414", 10, CONDENSED)


@va("Virginia Tech")
def virginia_tech(k):
    frame(k)
    k.add(path("M14 52 L52 52 L52 92 C52 102 40 110 33 114 C26 110 14 102 14 92 Z", "#861f41"),
          rect(20, 70, 26, 18, "#ffffff"), text(33, 66, "Virginia", 6, "#ffffff", "700", SERIF),
          text(33, 84, "Tech", 9, "#861f41", "700", SERIF))
    number(k, 180)
    dots_tag(k, "GO HOKIES", "#861f41", 14)


@va("Chesapeake Bay")
def chesapeake(k):
    frame(k)
    for i in range(14):
        x = 10 + i * 20
        k.add(path(f"M{x} 150 C{x + 4} 126 {x - 2} 110 {x + 6} {94 + (i * 7) % 18}", "none", stroke="#3aa04a", sw=1.8, opacity=.8))
    k.add(ellipse(34, 104, 16, 9, "#2f6fd0"), path("M20 100 L10 90 M48 100 L58 90", "none", stroke="#2f6fd0", sw=3),
          path("M0 136 C80 126 200 132 300 124", "none", stroke="#6ab0e0", sw=3), ellipse(270, 126, 12, 6, "#d8b080"))
    number(k, 176)
    k.tag("FRIEND OF THE CHESAPEAKE", 142, 7.5, NAVY, OLDSERIF, "700", 0.6)


@va("Clean Special Fuel")
def clean_fuel(k):
    k.face = k.lin([(0, "#eaf4fb"), (1, "#cfe6f4")])
    frame(k, k.face)
    k.add(poly([(150, 60), (170, 78), (150, 96), (130, 78)], "#2f9a4a"), circle(150, 78, 11, "#3a8ad0"),
          path("M142 74 C148 70 154 76 158 72 M142 82 C148 86 154 80 158 84", "none", stroke="#2f9a4a", sw=2))
    k.over(text(80, 108, "SAM", 64 * 1.16, NAVY, "700", SANS, sx=.62), text(222, 108, "PLE", 64 * 1.16, NAVY, "700", SANS, sx=.62))
    k.tag("Clean Special Fuel", 141, 14, "#2f9a4a", SANS, "800", 0.4)


@va("Scenic: Mountains to Seashore")
def scenic(k):
    k.face = k.lin([(0, "#9fd2f0"), (.5, "#eef6fb"), (1, "#f6f7fa")])
    frame(k, k.face)
    k.add(mountains(118, "#8ab0d0", [(30, 18), (90, 26), (180, 14), (250, 24)], .7),
          path("M0 120 C80 114 200 122 300 116 L300 132 L0 132 Z", "#6ac07a"),
          path("M0 128 C80 124 200 130 300 126 L300 138 L0 138 Z", "#e8dca8"))
    number(k, 150)


@va("Scenic: Autumn Leaves")
def autumn(k):
    frame(k, head=VA, head_fill="#2a2a2a", head_family=SCRIPT)
    leaf = "M0 -10 L3 -4 L9 -6 L6 0 L10 4 L3 4 L0 10 L-3 4 L-10 4 L-6 0 L-9 -6 L-3 -4 Z"
    for x, y, c, r in ((20, 50, "#e8862a", 10), (14, 90, "#d8282a", -20), (30, 126, "#f2c230", 30), (80, 134, "#e8862a", 0),
                       (280, 50, "#d8282a", 15), (286, 92, "#f2c230", -10), (270, 128, "#e8862a", 25), (220, 136, "#d8282a", 5),
                       (60, 18, "#d8282a", 40), (240, 18, "#e8862a", -30)):
        k.add(g(path(leaf, c), x, y, 1.4, rotate=r))
    number(k, 150, "#141414")


@va("Great Seal")
def great_seal(k):
    frame(k, head_fill="#c8202e")
    k.add(circle(150, 78, 15, "#d4b84a", stroke="#1f3a9a", sw=2), circle(150, 78, 9, "#f2e2a0"),
          path("M144 86 L150 70 L156 86", "none", stroke="#3a6a3a", sw=2))
    k.over(text(80, 108, "SAM", 64 * 1.16, NAVY, "700", SANS, sx=.62), text(222, 108, "PLE", 64 * 1.16, NAVY, "700", SANS, sx=.62))


@va("In God We Trust")
def in_god_we_trust(k):
    k.face = k.lin([(0, "#2a4fae"), (.5, "#bcd0ee"), (.8, "#f2dede"), (1, "#e8a8a8")], x2=1, y2=1)
    k.add("".join(star(20 + (i % 4) * 26, 30 + (i // 4) * 26, 6, "#ffffff", opacity=.8) for i in range(8)),
          "".join(path(f"M110 {70 + i * 16} C180 {60 + i * 16} 230 {80 + i * 16} 300 {66 + i * 16}", "none",
                       stroke="#d8282a", sw=6, opacity=.35) for i in range(5)))
    for x, label in ((14, "MONTH"), (258, "YEAR")):
        k.add(rect(x, 14, 28, 9, "#1f3a9a"), text(x + 14, 21, label, 5, "#ffffff", "700", SANS))
    k.head("IN GOD WE TRUST", 30, 15, "#ffffff", OLDSERIF, "400", 0.6)
    number(k, 150)
    k.tag("VIRGINIA", 141, 18, NAVY, OLDSERIF, "400", 3)


@va("University of Virginia")
def uva(k):
    frame(k)
    k.add(poly([(14, 52), (36, 52), (44, 92), (52, 52), (74, 52), (52, 112), (36, 112)], "#e8582a"),
          text(44, 82, "VIRGINIA", 5.5, NAVY, "800", SANS))
    number(k, 186)
    dots_tag(k, "University of Virginia", NAVY, 11)


@va("James Madison University")
def jmu(k):
    k.face = k.lin([(0, "#d8c290"), (.5, "#e8d6a8"), (1, "#c8ae78")])
    frame(k, k.face, head_fill="#45286b")
    k.add(g(sh.bear_head("#8a8a8a", "#ffffff"), 10, 48, 1.0), poly([(14, 52), (22, 40), (30, 48), (40, 36), (50, 48), (58, 40), (66, 52)], "#c8a23a"))
    number(k, 186, "#45286b")
    k.tag("JAMES MADISON UNIVERSITY", 141, 9.5, "#45286b", OLDSERIF, "700", 0.8)


@va("Marine Corps: Semper Fidelis")
def marine(k):
    frame(k)
    k.add(circle(34, 78, 18, "none", stroke="#d4a02a", sw=2.4), line(16, 78, 52, 78, "#d4a02a", 1.4),
          path("M20 60 C28 54 40 54 48 60", "none", stroke="#d4a02a", sw=3), line(34, 58, 34, 100, "#c8202e", 3))
    number(k, 180)
    dots_tag(k, "SEMPER FIDELIS", "#c8202e", 13, CONDENSED)


@va("Purple Heart")
def purple_heart(k):
    frame(k)
    k.add(rect(26, 46, 16, 14, "#5a2a8a"), path("M34 66 C26 58 16 64 20 74 L34 94 L48 74 C52 64 42 58 34 66 Z", "#5a2a8a",
                                                   stroke="#d4a02a", sw=2.4), ellipse(34, 76, 4, 6, "#d4a02a"))
    number(k, 186)
    k.tag("COMBAT WOUNDED", 140, 13, "#c8202e", CONDENSED, "700", 0.4)


@va("Animal Friendly")
def animal_friendly(k):
    frame(k)
    k.add(g(sh.cat_sitting("#141414", "#ffffff"), 12, 52, 1.2), path("M24 74 C14 68 14 84 24 90 C30 86 30 74 24 74 Z", "#d8282a"))
    number(k, 186)
    dots_tag(k, "I'm animal friendly", "#c8202e", 12, SERIF)


@va("Kids First")
def kids_first(k):
    k.face = "#f6f7fa"
    for x, label in ((14, "MONTH"), (258, "YEAR")):
        k.add(rect(x, 14, 28, 9, "#1f3a9a"), text(x + 14, 21, label, 5, "#ffffff", "700", SANS))
    cols = ["#d8282a", "#f28a1e", "#2f9a4a", "#1f6fd0", "#7a3aa0", "#d8282a", "#f28a1e", "#2f9a4a"]
    for i, ch in enumerate("VIRGINIA"):
        k.add(text(98 + i * 15, 33, ch, 24, cols[i], "700", OLDSERIF))
    hand = "M10 30 C2 26 0 16 6 14 L8 4 C9 0 13 0 13 4 L14 12 L16 2 C17 -2 21 -2 21 2 L20 12 L24 4 C25 0 29 1 28 5 L24 16 C30 14 32 20 28 24 C22 30 16 34 10 30 Z"
    k.add(g(path(hand, "#d8282a"), 22, 50, 1.1, rotate=-10), g(path(hand, "#d8282a"), 12, 86, .9, rotate=-30))
    number(k, 186)
    k.tag("KIDS FIRST", 141, 16, NAVY, SANS, "700", 3)


@va("Wildlife: Whitetail Deer")
def whitetail(k):
    frame(k)
    k.add(g(sh.buck("#2a2a2a", "#c8b088", "#ffffff"), 6, 50, .9))
    number(k, 186)
    k.tag("WILDLIFE CONSERVATIONIST", 141, 8, "#1f3a2a", OLDSERIF, "700", 0.8, x=176)


@va("Wildflower")
def wildflower(k):
    frame(k, head_fill="#c8202e")
    k.add(sh.sunflower(30, 72, 10), sh.flower_spray(46, 104, "#3a6ad0", 5, 1), sh.flower_spray(18, 108, "#e86ab0", 4, 2),
          sh.sunflower(272, 132, 6))
    number(k, 186)
    k.tag("WILDFLOWERS", 141, 15, "#c8202e", OLDSERIF, "400", 1)


@va("Washington Nationals")
def nationals(k):
    frame(k)
    k.add(text(44, 104, "W", 58, "#c8202e", "700", SCRIPT, stroke="#1f2a5a", sw=1.4))
    number(k, 190)
    dots_tag(k, "WASHINGTON NATIONALS", "#c8202e", 9, SANS)


@va("Support Our Troops")
def support_troops(k):
    k.face = "#f6f7fa"
    k.add(path("M0 10 C80 24 200 0 300 14 L300 40 C200 28 100 48 0 36 Z", "#c8202e", .85),
          path("M0 22 C80 32 200 12 300 24 L300 32 C200 22 100 40 0 32 Z", "#ffffff"),
          rect(14, 56, 48, 46, "#ffffff", stroke="#9aa3ad", sw=1),
          "".join(rect(14, 56 + i * 6.6, 48, 3.3, "#c8202e") for i in range(7)), rect(14, 56, 22, 22, NAVY),
          g(sh.soldier_child("#1f2a6b"), 16, 62, .7))
    k.head(VA, 33, 26, NAVY, BRUSH, "700", 0.4, "italic", stroke="#ffffff", sw=2)
    number(k, 186)
    k.tag("Support Our Troops!", 141, 15, "#c8202e", BRUSH, "700", 0.4, "italic")


@va("Radford University")
def radford(k):
    k.face = "#f6f7fa"
    for x in (14, 258):
        k.add(rect(x, 14, 28, 8, "#c8202e"))
    k.head("VIRGINIA", 33, 26, "#1f3a6b", OLDSERIF, "700", 0.6)
    # a plain red shield with a serif R, not the university's mark
    k.add(path("M14 58 L56 58 L56 82 C56 96 44 104 35 108 C26 104 14 96 14 82 Z", "#c8202e"),
          path("M14 94 C24 90 46 90 56 94 C52 100 44 106 35 108 C26 104 18 100 14 94 Z", "#1f3a6b"),
          text(35, 88, "R", 24, "#ffffff", "700", OLDSERIF))
    k.serial(178, 110, 70, NAVY, chars=k.number(3, 3), sx=.74, weight="500")
    k.tag("Radford University", 140, 13, "#c8202e", OLDSERIF, "700", 0.4, x=176)
