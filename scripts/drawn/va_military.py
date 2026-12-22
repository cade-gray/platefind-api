"""Virginia's Military plates and the passenger plates in the DMV's "Other"
category, drawn against the DMV plate search pages
(dmv.virginia.gov/vehicles/license-plates/search/<plate>). The frame and the
existing Marine Corps, Purple Heart, Support Our Troops, scenic and Great Seal
plates are in `va.py`.

Most military plates share one layout: Virginia's white frame with the medal
on its ribbon at the left and the medal's name along the bottom, so those are
one table (`MEDALS`). Medals, unit insignia and seals are generic shapes in
their colours (a striped ribbon and a plain pendant, a ring seal, a shield);
no emblem is traced."""

from kit import (BLOCK, CONDENSED, OLDSERIF, SANS, SCRIPT, SERIF, circle, ellipse, g, line, path, poly, rect, star,
                 text)
import shapes as sh
from va import NAVY, frame, number, va
from va_college import eagle_r

RED = "#c8202e"
MAROON = "#9a2a3a"
INK = "#141414"
GREY = "#e9ebee"
GOLD = "#c9a23a"
BRONZE = "#a8743a"


def head_dots(k, fill=INK, y=18):
    """The small black dots either side of VIRGINIA on some military plates."""
    k.add(circle(80, y, 2.2, fill), circle(220, y, 2.2, fill))


def dtag(k, body, fill, size=12, family=OLDSERIF, style=None, x=176, y=140, weight="700"):
    """The bottom line between two dots, sized up a quarter to match the
    references (va.dots_tag's dots sit too close for these longer lines)."""
    size *= 1.2
    per = .27 if family == CONDENSED else (.37 if body.isupper() else .31)
    half = min(len(body) * size * per, 112)
    k.tag(body, y, size, fill, family, weight, 0.4, style, x=x, fit=224)
    k.add(circle(x - half - 7, y - size * .33, 2.2, INK), circle(x + half + 7, y - size * .33, 2.2, INK))


def lines(k, rows, y, size, fill, family=OLDSERIF, x=176, lh=1.1, weight="700", ls=0.4):
    for i, body in enumerate(rows):
        k.over(text(x, y + i * size * lh, body, size, fill, weight, family, ls=ls, fit=200))


def ring_seal(cx, cy, r, ring, field, label="", tc="#ffffff", centre=""):
    """A plain ring seal: coloured ring with lettering, field and a centre picture."""
    out = circle(cx, cy, r, ring) + circle(cx, cy, r * .68, field)
    if label:
        out += text(cx, cy - r * .74, label, r * .26, tc, "800", SANS, fit=r * 1.3)
    return out + centre


def minuteman(c):
    """A generic standing militiaman with a musket, in a 24x40 box."""
    return (circle(12, 4, 3.4, c) + path("M7 9 L17 9 L19 24 L15 24 L15 40 L12 40 L12 26 L11 26 L10 40 L7 40 L7 24 L5 24 Z", c) +
            path("M3 4 L9 3 L15 3 L21 4 L15 5 L9 5 Z", c) + line(20, 2, 18, 30, c, 1.4))


def jet(c="#8a949e"):
    """A swept-wing fighter seen from above-left, in a 40x20 box, nose right."""
    return (path("M0 10 L30 8 L40 10 L30 12 Z", c) + poly([(14, 9), (22, 0), (26, 9)], c) + poly([(14, 11), (22, 20), (26, 11)], c) +
            poly([(2, 9), (6, 4), (8, 9)], c) + poly([(2, 11), (6, 16), (8, 11)], c))


# ------------------------------------------------------------------ medal plates

# design: (ribbon stripes, pendant, metal, tagline rows, tag colour, tag family, tag size, serial colour, face, head dots)
MEDALS = {
    "Air Force Cross": (("#1f2a8a", "#1f2a8a", "#ffffff", RED, "#ffffff", "#1f2a8a", "#1f2a8a"), "cross", GOLD,
                        ("AIR FORCE CROSS",), RED, SERIF, 11, INK, "#fbfbf6", True),
    "Air Medal": (("#1f3a8a", "#f2a52a", "#1f3a8a", "#f2a52a", "#1f3a8a"), "compass", GOLD,
                  ("AIR MEDAL",), MAROON, SANS, 12, NAVY, "#f6f7fa", False),
    "Armed Forces Expeditionary Medal": (("#2a8a4a", "#f2c230", "#1f3a8a", "#ffffff", RED, "#ffffff", "#1f3a8a", "#f2c230", "#2a8a4a"),
                                         "disc", BRONZE, ("Armed Forces Expeditionary",), RED, OLDSERIF, 9, NAVY, GREY, False),
    "Bronze Star": ((RED, RED, "#ffffff", "#1f3a8a", "#ffffff", RED, RED), "star", BRONZE,
                    ("BRONZE STAR",), RED, SERIF, 11, NAVY, "#f6f7fa", False),
    "Bronze Star Awards (multiple)": ((RED, RED, "#ffffff", "#1f3a8a", "#ffffff", RED, RED), "star", BRONZE,
                                      ("TWO AWARDS", "BRONZE STAR"), RED, SERIF, 9.5, NAVY, GREY, False),
    "Bronze Star Valor": ((RED, RED, "#ffffff", "#1f3a8a", "#ffffff", RED, RED), "star", BRONZE,
                          ("BRONZE STAR ★ VALOR",), RED, SERIF, 10.5, NAVY, "#f6f7fa", False),
    "Distinguished Flying Cross": (("#1f3a8a", "#ffffff", RED, RED, "#ffffff", "#1f3a8a"), "flycross", "#7a2a1a",
                                   ("DISTINGUISHED FLYING CROSS",), "#1f3a9a", OLDSERIF, 8.4, INK, "#fbfbf6", True),
    "Distinguished Service Cross": ((RED, "#ffffff", "#1f3a8a", "#1f3a8a", "#1f3a8a", "#ffffff", RED), "cross", "#e8c42a",
                                    ("DISTINGUISHED SERVICE CROSS",), RED, OLDSERIF, 8.4, INK, "#fbfbf6", True),
    "Korean War Veteran": (("#1f3aa8", "#1f3aa8", "#ffffff", "#1f3aa8", "#1f3aa8"), "disc", "#e0c040",
                           ("KOREAN  WAR  VETERAN",), RED, SANS, 9, "#1f3aa8", "#fbfbfb", False),
    "Legion of Merit": (("#ffffff", "#8a1a3a", "#8a1a3a", "#8a1a3a", "#8a1a3a", "#ffffff"), "legion", GOLD,
                        ("LEGION OF MERIT",), RED, SANS, 12, NAVY, GREY, False),
    "Legion of Merit Awards (multiple)": (("#ffffff", "#8a1a3a", "#8a1a3a", "#8a1a3a", "#8a1a3a", "#ffffff"), "legion", GOLD,
                                          ("TWO AWARDS", "LEGION OF MERIT"), RED, SANS, 11, NAVY, GREY, False),
    "Navy & Marine Corps Medal": (("#1f2a6a", "#1f2a6a", "#f2c230", "#f2c230", RED, RED), "disc", GOLD,
                                  ("NAVY & MARINE CORPS MEDAL",), RED, OLDSERIF, 8.4, NAVY, GREY, False),
    "Navy Cross": (("#1f2a5a", "#1f2a5a", "#1f2a5a", "#ffffff", "#1f2a5a", "#1f2a5a", "#1f2a5a"), "navycross", "#e8c42a",
                   ("NAVY CROSS",), RED, SERIF, 11, INK, "#fbfbf6", True),
    "Purple Heart Awards (multiple)": (("#ffffff", "#5a2a8a", "#5a2a8a", "#5a2a8a", "#5a2a8a", "#ffffff"), "heart", GOLD,
                                       ("TWO AWARDS", "COMBAT WOUNDED"), RED, OLDSERIF, 10.5, NAVY, GREY, False),
    "Silver Star": (("#1f3a8a", "#ffffff", RED, RED, "#ffffff", "#1f3a8a"), "star", BRONZE,
                    ("SILVER STAR",), RED, SERIF, 10, NAVY, "#f6f7fa", False),
    "Vietnam Veteran": (("#f2d23a", "#2a8a3a", "#f2d23a", RED, RED, RED, "#f2d23a", "#2a8a3a", "#f2d23a"), "disc", "#c9b23a",
                        ("VIETNAM VETERAN",), RED, SANS, 12, NAVY, "#fbfbfb", False),
    "World War II Veteran": ((RED, "#f2c230", "#f28a1e", RED, "#f2c230", RED), "disc", GOLD,
                             ("WORLD WAR II VETERAN",), NAVY, SANS, 10, NAVY, "#fbfbfb", False),
}


def medal_plate(design, stripes, pendant, metal, rows, tag_fill, family, size, serial, face, dots):
    def draw(k):
        frame(k, face)
        if dots:
            head_dots(k)
        k.add(sh.medal(17, 34, stripes, pendant, metal, 1.25))
        number(k, 184, serial)
        if len(rows) == 1:
            if dots:
                dtag(k, rows[0], tag_fill, size, family)
            else:
                k.tag(rows[0], 141, size * 1.25, tag_fill, family, "700", 0.5, x=176, fit=224)
        else:
            k.over(text(176, 128, rows[0], size * .8, tag_fill, "700", family, ls=.6))
            k.tag(rows[1], 143, size * 1.35, tag_fill, family, "700", 0.4, x=176, fit=224)
    draw.__name__ = "medal_" + "".join(c for c in design.lower() if c.isalnum())
    return va(design)(draw)


for _design, _row in MEDALS.items():
    medal_plate(_design, *_row)


# ------------------------------------------------------------------ campaign ribbons

@va("Desert Shield/Storm Veteran")
def desert_storm(k):
    frame(k, "#fbfbfb", head_fill=RED)
    k.add(sh.medal(17, 34, ("#c8b48a", "#2a6a3a", "#ffffff", INK, "#ffffff", RED, "#ffffff", "#2a6a3a", "#c8b48a"), "disc", BRONZE, 1.18),
          rect(8, 128, 284, 14, "#1f3aa8"))
    number(k, 184)
    k.over(text(150, 125, "OPERATION DESERT SHIELD/STORM", 7.4, RED, "800", SANS),
           "".join(star(x, 135, 4, "#ffffff") for x in (20, 34, 48, 62, 76, 90, 210, 224, 238, 252, 266, 280)),
           text(150, 139, "VETERAN", 11, "#ffffff", "700", SANS, ls=1))


@va("Iraqi Freedom Veteran")
def iraqi_freedom(k):
    frame(k, "#fbfbfb", head_fill=RED)
    k.add(sh.medal(17, 34, ("#2a6a3a", "#ffffff", INK, "#ffffff", RED, "#ffffff", INK, "#ffffff", "#2a6a3a"), "disc", BRONZE, 1.18),
          "".join(rect(18, y, 264, 1.6, c) for y, c in ((124, RED), (128, INK), (138, INK), (142, RED))))
    number(k, 184)
    k.over(rect(110, 127, 132, 13, "#fbfbfb"), text(176, 137, "IRAQI FREEDOM VETERAN", 9, INK, "700", OLDSERIF))


@va("Enduring Freedom Veteran")
def enduring_freedom(k):
    frame(k, GREY, head_fill=RED)
    k.add(rect(14, 42, 40, 22, "#ffffff"), "".join(rect(14, 42 + i * 3.2, 40, 1.6, RED) for i in range(7)), rect(14, 42, 17, 11, "#1f3a8a"),
          g(eagle_r("#3a2a1a", "#f7f5ef", "#f2b62a"), 4, 56, 1.0),
          rect(8, 124, 284, 3, "#1f6ad0"), rect(8, 128, 284, 3, "#f2c230"), rect(8, 135, 284, 3, RED), rect(8, 140, 284, 3, "#1f6ad0"))
    number(k, 186)
    k.over(rect(96, 129, 108, 8, GREY), text(150, 135.6, "ENDURING FREEDOM VETERAN", 6, RED, "700", OLDSERIF))


# ------------------------------------------------------------------ service and unit plates

@va("173rd Airborne")
def airborne_173(k):
    frame(k, "#e6eaf2")
    k.add(path("M12 42 L56 42 L56 96 C56 108 44 114 34 118 C24 114 12 108 12 96 Z", "#1f3aa8", stroke="#ffffff", sw=1.4),
          rect(14, 44, 40, 9, "#1f3aa8", stroke="#ffffff", sw=1), text(34, 51.5, "AIRBORNE", 6.4, "#ffffff", "800", SANS),
          path("M24 104 C22 86 26 70 40 58 C38 70 40 82 44 92 C38 92 32 96 24 104 Z", "#ffffff"),
          path("M28 100 C30 86 34 74 42 64", "none", stroke="#1f3aa8", sw=1), line(22, 102, 44, 72, RED, 2))
    number(k, 186)
    k.tag("173 ABN BDE Sky Soldiers", 140, 11.5, RED, OLDSERIF, "400", 0.2, x=176)


@va("Air Force Reserve")
def af_reserve(k):
    frame(k, "#fbfbf6")
    head_dots(k)
    k.add(path("M14 58 L56 58 L56 80 C56 90 46 98 35 102 C24 98 14 90 14 80 Z", "#1f3a2a", stroke="#c9a23a", sw=2),
          path("M18 74 C26 66 44 66 52 74 L35 78 Z", "#c9a23a"), circle(35, 84, 5, "#c9a23a"), rect(24, 52, 22, 6, "#c9a23a"))
    number(k, 186, INK, chars="AF" + k.number(4))
    dtag(k, "U. S. AIR FORCE RESERVE", "#1f3a9a", 8.6, OLDSERIF, x=176)


@va("Amateur Radio")
def amateur_radio(k):
    frame(k, "#fbfbfb", head_fill=NAVY, head_family=SANS, boxes=False)
    number(k, 150)
    k.tag("AMATEUR RADIO", 141, 13, NAVY, SANS, "700", 1.6)


@va("Army")
def army(k):
    frame(k, GREY)
    k.add(ring_seal(34, 80, 22, "#141414", "#141414", centre=circle(34, 80, 16, "#141414", stroke="#f2c230", sw=1.6) +
                    star(34, 76, 8, "#f2c230") + text(34, 92, "U.S. ARMY", 4.4, "#f2c230", "800", SANS)),
          path("M14 92 C20 104 48 104 54 92", "none", stroke="#f2c230", sw=4), text(34, 103, "SOLDIER FOR LIFE", 3.6, "#141414", "800", SANS))
    number(k, 186)
    k.tag("WWW.GOARMY.COM", 140, 11, INK, OLDSERIF, "700", 0.8, x=176)


@va("Army Reserve")
def army_reserve(k):
    frame(k, "#f2f3f6")
    k.add(circle(34, 80, 22, "#d4b04a"), circle(34, 80, 17, "#1f3a6a"),
          path("M22 80 C26 72 30 70 34 70 C38 70 42 72 46 80 L40 78 L34 90 L28 78 Z", "#d4b04a"), circle(34, 70, 3.4, "#d4b04a"))
    number(k, 186)
    dtag(k, "U. S.  ARMY  RESERVE", NAVY, 10, OLDSERIF, x=176)


@va("Chosin Reservoir Survivor")
def chosin(k):
    frame(k, "#fbfbfb", head_fill=NAVY, head_family=SANS, boxes=False)
    number(k, 150)
    k.tag("CHOSIN RESERVOIR SURV.", 141, 12, NAVY, SANS, "700", 1.2)


@va("Coast Guard")
def coast_guard(k):
    k.face = k.lin([(0, "#f2f3f6"), (.6, "#dde0e5"), (1, "#c8ccd2")])
    k.add(path("M168 118 L176 104 L210 104 L216 96 L230 96 L234 104 L262 104 L256 118 Z", "#b4b8be", .7),
          poly([(28, 0), (84, 0), (30, 150), (0, 150), (0, 76)], RED), poly([(16, 0), (24, 0), (0, 60), (0, 40)], "#1f2a6a"),
          circle(34, 82, 14, "#ffffff", stroke="#1f2a6a", sw=1.4), path("M28 74 L40 74 L40 86 C40 90 34 92 34 92 C34 92 28 90 28 86 Z", "#ffffff",
                                                                        stroke=RED, sw=1.4), rect(28, 74, 12, 4, "#1f2a6a"))
    frame(k, k.face)
    number(k, 186)


@va("Coast Guard Reserve")
def coast_guard_reserve(k):
    frame(k, "#fbfbfb")
    k.add(circle(34, 78, 18, "none", stroke="#1f3aa8", sw=1.2), path("M20 66 L48 90 M48 66 L20 90", "none", stroke="#1f3aa8", sw=2.4),
          path("M27 68 L41 68 L41 82 C41 87 34 90 34 90 C34 90 27 87 27 82 Z", "#ffffff", stroke="#1f3aa8", sw=1.2),
          "".join(rect(28.5 + i * 2.4, 74, 1.2, 10, RED) for i in range(5)), rect(27, 68, 14, 5, "#1f3aa8"))
    number(k, 186)
    lines(k, ("U. S. COAST GUARD", "RESERVE"), 128, 8.4, NAVY)


@va("Combat Infantryman")
def combat_infantryman(k):
    frame(k, "#fbfbfb")
    k.add(text(34, 52, "United States", 7, RED, "400", OLDSERIF, sx=None, fit=44),
          path("M12 66 C18 82 50 82 56 66", "none", stroke="#8a949e", sw=3), rect(12, 60, 44, 10, "#4a8ad0", stroke="#8a949e", sw=1.2),
          line(16, 65, 52, 65, "#e0e4e8", 2), text(34, 96, "ARMY", 9, RED, "400", OLDSERIF))
    number(k, 186)
    k.tag("COMBAT INFANTRYMAN", 140, 12, "#1f3aa8", CONDENSED, "700", 0.2, x=176)


@va("Disabled Veteran")
def disabled_veteran(k):
    k.face = "#f2f3f5"
    for x in (14, 258):
        k.add(rect(x, 14, 28, 9, RED), text(x + 14, 21, "MONTH" if x == 14 else "YEAR", 5, "#ffffff", "700", SANS))
    k.head("VIRGINIA", 33, 26, RED, OLDSERIF, "700", 0.6)
    k.add(text(34, 76, "D", 30, RED, "900", SANS), text(34, 112, "V", 30, RED, "900", SANS))
    number(k, 186)
    k.tag("Disabled Veteran", 140, 13, RED, OLDSERIF, "400", 0.6, x=176)


@va("Eyes on the Road")
def eyes_road(k):
    k.face = "#a8d8e4"
    frame(k, k.face)
    k.add(path("M14 150 L46 98 L60 98 L80 150 Z", "#8a8e94"), path("M40 150 L50 128 M54 118 L58 108", "none", stroke="#f2c230", sw=3),
          path("M8 68 C20 54 44 54 56 68 C44 82 20 82 8 68 Z", "#ffffff", stroke=INK, sw=2.4), circle(32, 68, 9, "#2a6ac8"), circle(32, 68, 4, INK),
          path("M10 60 L6 54 M18 55 L16 48 M28 53 L28 46", "none", stroke=INK, sw=2))
    number(k, 186)
    k.tag("Eyes on the Road", 141, 14, NAVY, OLDSERIF, "400", 0.4, x=180)


@va("Former Prisoner of War")
def former_pow(k):
    frame(k, "#ece2b8")
    k.add(rect(14, 54, 42, 42, "#1f3a8a"), path("M14 54 L56 96 L56 54 Z", RED, .7), circle(35, 75, 17, "#c8d0da", stroke="#1f3a8a", sw=2),
          circle(35, 75, 11, "#1f3a8a"), text(35, 79, "POW", 7, "#ffffff", "800", SANS))
    number(k, 186)
    dtag(k, "Former Prisoner Of War", NAVY, 11, OLDSERIF, x=176)


@va("Heritage - State Bird")
def heritage_bird(k):
    k.face = k.lin([(0, "#cfe6f4"), (1, "#f6fafc")])
    k.add(path("M60 26 C100 12 150 14 196 20", "none", stroke="#6a4a2a", sw=2.4),
          "".join(circle(x, y, 5, "#ffffff", stroke="#c8c8c8", sw=.6) + circle(x, y, 1.6, "#9ab83a")
                  for x, y in ((70, 20), (90, 14), (112, 18), (134, 14), (156, 18), (180, 16))),
          "".join(ellipse(x, y, 6, 3, "#3a8a3a", rotate=-20) for x, y in ((80, 22), (102, 24), (146, 24), (170, 24))),
          # A cardinal perched facing right: tall crest, black mask, orange beak, darker wing, long tail.
          path("M16 66 C14 54 20 46 30 44 L28 30 L36 38 C42 36 48 40 50 46 L52 52 C54 66 48 80 38 88 L46 112 L36 102 L28 114 "
               "L28 92 C20 86 16 76 16 66 Z", "#c8202e"),
          path("M42 42 C48 42 52 46 52 52 L46 60 C42 56 40 48 42 42 Z", INK), path("M50 46 L62 50 L50 56 Z", "#f2a23a"),
          circle(46, 47, 1.4, "#ffffff"),
          path("M20 64 C28 58 40 64 42 78 C36 88 26 88 20 78 Z", "#9a1a1e"),
          path("M24 68 L36 74 M24 74 L34 80", "none", stroke="#c8202e", sw=1))
    for x, label in ((14, "MONTH"), (258, "YEAR")):
        k.add(rect(x, 128, 28, 9, RED), text(x + 14, 135, label, 5, "#ffffff", "700", SANS))
    k.serial(184, 102, 62, NAVY, chars=k.number(3, 3), sx=.62)
    k.tag("VIRGINIA", 142, 24, RED, OLDSERIF, "700", 0.6, x=176)


@va("Legion of Valor of the USA")
def legion_valor(k):
    frame(k, "#fbfbfb")
    k.add(text(34, 50, "Legion of", 8, "#1f3a9a", "700", SANS),
          path("M18 56 L50 56 L50 80 C50 90 40 96 34 98 C28 96 18 90 18 80 Z", "#ffffff", stroke="#c9a23a", sw=2),
          "".join(rect(21 + i * 5, 64, 2.6, 26, RED) for i in range(6)), rect(19, 57, 30, 7, "#1f3a8a"),
          text(34, 110, "Valor", 8, "#1f3a9a", "700", SANS))
    number(k, 186)
    k.over("".join(text(x, 140, s, 10, NAVY, "700", OLDSERIF) for x, s in ((40, "MOH"), (108, "DSC"), (170, "NC"), (234, "AFC"))),
           "".join(star(x, 136, 4.4, "#e0b040") for x in (74, 140, 202)))


@va("Marine Corps League")
def marine_league(k):
    frame(k, "#fbfbfb")
    k.add(ring_seal(34, 80, 22, RED, "#ffffff", "MARINE CORPS LEAGUE",
                    centre=circle(34, 82, 12, "#d4a02a") + path("M22 82 L46 82 M34 70 L34 94", "none", stroke="#8a6a1a", sw=1.2) +
                    path("M24 72 C30 66 38 66 44 72", "none", stroke="#d4a02a", sw=2.4)))
    number(k, 186)
    dtag(k, "Marine Corps League", RED, 11, SANS, x=176)


@va("Marine Corps Reserve")
def marine_reserve(k):
    frame(k, "#fbfbfb")
    k.add(ring_seal(34, 80, 22, INK, "#ffffff", "MARINE CORPS",
                    centre=circle(34, 82, 11, "#e0b040") + line(23, 82, 45, 82, "#8a6a1a", 1) +
                    path("M25 72 C30 67 38 67 43 72", "none", stroke="#e0b040", sw=2.4) + text(34, 100, "RESERVE", 4.4, INK, "800", SANS)))
    number(k, 186)
    dtag(k, "U. S. MARINE RESERVE", "#3a5ab8", 10, OLDSERIF, x=176)


@va("National Guard")
def national_guard(k):
    k.face = "#fbfbfb"
    for x in (14, 258):
        k.add(rect(x, 14, 28, 9, RED), text(x + 14, 21, "MONTH" if x == 14 else "YEAR", 5, "#ffffff", "700", SANS))
    k.head("VIRGINIA", 33, 26, RED, OLDSERIF, "700", 0.6)
    k.add(circle(34, 80, 22, "#ffffff", stroke="#1f3a8a", sw=1.6), g(minuteman("#1f3a8a"), 22, 60, 1.0))
    k.serial(186, 108, 64, "#1f3aa8", chars=k.number(2, 3), sx=.62)
    k.tag("NATIONAL GUARD", 140, 13, RED, SANS, "700", 0.4, x=176)


@va("National Guard Retired")
def national_guard_retired(k):
    green = "#1f8a3a"
    frame(k, "#fbfbfb", head_fill=green, head_family=SANS, boxes=False)
    k.add(circle(34, 80, 22, "#ffffff", stroke=green, sw=2), g(minuteman(green), 22, 58, 1.0),
          path("M10 96 C20 106 48 106 58 96 L58 104 C48 114 20 114 10 104 Z", green), text(34, 108, "RETIRED", 5.6, "#ffffff", "800", SANS))
    number(k, 186, green)
    k.tag("NATIONAL GUARD", 141, 13, green, BLOCK, "400", 1.4, x=176)


@va("Naval Aviator")
def naval_aviator(k):
    k.face = k.lin([(0, "#c8d6ea"), (1, "#e4ebf4")])
    for x, label in ((14, "MONTH"), (258, "YEAR")):
        k.add(rect(x, 14, 28, 9, "#1f3a9a"), text(x + 14, 21, label, 5, "#ffffff", "700", SANS))
    k.add(path("M120 14 C132 10 144 14 150 18 C156 14 168 10 180 14 C172 18 160 22 150 22 C140 22 128 18 120 14 Z", "#c9a23a"),
          circle(150, 18, 5, "#c9a23a", stroke="#8a6a1a", sw=.8))
    k.add(text(118, 30, "NAVAL", 10, NAVY, "800", SANS, anchor="end"), text(182, 30, "AVIATOR", 10, NAVY, "800", SANS, anchor="start"))
    number(k, 150, INK)
    k.tag("VIRGINIA", 142, 22, NAVY, OLDSERIF, "700", 0.6)


@va("Navy Reserve")
def navy_reserve(k):
    frame(k, GREY)
    k.add(path("M8 78 C18 70 26 72 34 76 C42 72 50 70 60 78 C50 80 42 82 34 84 C26 82 18 80 8 78 Z", "#c9a23a"),
          circle(34, 76, 5, "#c9a23a", stroke="#8a6a1a", sw=.8), path("M30 84 L34 92 L38 84 Z", "#c9a23a"))
    number(k, 186)
    dtag(k, "U.S. NAVY RESERVE", NAVY, 10, OLDSERIF, x=176)


@va("Navy, U.S")
def navy(k):
    frame(k, "#f6f7fa")
    k.add(path("M184 42 L184 116 M166 54 L202 54 M150 96 C160 118 208 118 218 96", "none", stroke="#9aa0a8", sw=6, opacity=.5),
          circle(184, 40, 6, "none", stroke="#9aa0a8", sw=3, opacity=.5),
          circle(34, 80, 20, "#c9a23a"), circle(34, 80, 16, "#1f2a5a"), path("M24 82 C28 74 40 74 44 82 L34 86 Z", "#ffffff"),
          star(34, 72, 3.6, "#ffffff"))
    number(k, 186)
    dtag(k, "U. S.   NAVY", NAVY, 12, OLDSERIF, x=176)


@va("Oceana Naval Air Station")
def oceana(k):
    k.face = k.lin([(0, "#6aa8e8"), (.6, "#d8e8f6"), (1, "#f2f6fa")])
    frame(k, k.face)
    k.add(g(jet("#6a7480"), 10, 54, 1.1, rotate=-16), g(jet("#7a848e"), 14, 92, 1.1, rotate=-30),
          path("M8 118 L292 118 L292 140 L8 140 Z", "#1f4ac8"),
          path("M250 140 C256 120 262 100 270 90 M262 140 C266 116 276 104 284 96 M276 140 C278 124 286 112 292 108", "none",
               stroke="#e8c84a", sw=3))
    number(k, 186)
    k.over(text(160, 127, "OCEANA", 9, "#f2d23a", "700", OLDSERIF), text(160, 137, "NAVAL AIR STATION", 9, "#f2d23a", "700", OLDSERIF))


@va("Pearl Harbor Survivor")
def pearl_harbor(k):
    frame(k, "#fbfbfb", head_fill=NAVY, boxes=False)
    k.add(ring_seal(40, 80, 24, RED, "#ffffff", "PEARL HARBOR SURVIVORS",
                    centre=path("M28 82 L50 74 L54 76 L46 82 L54 92 L50 92 L40 84 L32 88 Z", RED) + text(40, 98, "DEC. 7, 1941", 3.8, RED, "800", SANS)))
    k.serial(194, 108, 64, NAVY, chars=k.number(2, 3), sx=.62)
    k.tag("PEARL  HARBOR  SURVIVOR", 141, 12, NAVY, OLDSERIF, "700", 0.6)


@va("Special Forces Association")
def special_forces(k):
    k.face = k.lin([(0, "#f6f7f4"), (.55, "#dfe4dc"), (1, "#8ea88a")])
    frame(k, k.face)
    k.add(path("M10 82 C12 64 32 56 50 62 C60 66 62 74 58 80 C46 86 24 88 10 82 Z", "#1f3a1f"),
          path("M40 66 L48 64 L48 74 L40 74 Z", RED), circle(44, 69, 2, "#e0b040"))
    number(k, 186)
    dtag(k, "Special Forces Association", NAVY, 10.5, OLDSERIF, style="italic", x=176)


@va("Support Women Veterans")
def women_veterans(k):
    k.face = "#f6f7fa"
    k.add(rect(14, 22, 28, 6, "#1f6ad0"), rect(258, 22, 28, 6, "#1f6ad0"))
    k.head("VIRGINIA", 33, 26, NAVY, SANS, "700", 0.6)
    k.add(text(36, 62, "Virginia", 9, NAVY, "700", OLDSERIF), line(14, 66, 58, 66, NAVY, .8), text(36, 76, "WOMEN", 9.4, RED, "900", SANS),
          text(36, 86, "VETERANS", 7.6, NAVY, "800", SANS), rect(14, 89, 44, 5, RED), text(36, 93, "LEAD THE WAY", 3.6, "#ffffff", "800", SANS))
    number(k, 186)
    k.over(text(176, 133, "Support Women Veterans", 10, RED, "800", SANS), line(124, 138, 202, 138, "#1f3a9a", 1.2),
           text(220, 140, "dvs.virginia.gov", 5, NAVY, "700", SANS))


@va("U.S. 3rd Infantry Regiment")
def old_guard(k):
    frame(k, "#fbfbfb")
    k.add(path("M14 70 C14 92 26 106 34 108 C42 106 54 92 54 70", "none", stroke="#c9a23a", sw=4),
          path("M22 62 L46 62 L46 82 C46 92 38 98 34 100 C30 98 22 92 22 82 Z", "#ffffff", stroke="#1f3a8a", sw=1.6),
          rect(23, 63, 22, 9, "#1f3a8a"), "".join(rect(25 + i * 4, 74, 2, 18, RED) for i in range(5)),
          path("M20 58 C26 48 42 48 48 58 C40 54 28 54 20 58 Z", INK), path("M14 108 L54 64 M54 108 L14 64", "none", stroke="#c9a23a", sw=1))
    number(k, 186)
    lines(k, ("3rd U.S. Infantry Regiment", "(The Old Guard)"), 129, 8.6, NAVY)


@va("USS Cole")
def uss_cole(k):
    frame(k)
    k.add(path("M120 112 L128 100 L170 100 L178 88 L192 88 L196 78 L204 78 L206 88 L240 88 L246 100 L280 100 L272 112 Z", "none",
               stroke="#8a9ab8", sw=1, opacity=.8),
          ellipse(32, 72, 16, 22, "#1f2a6a"), ellipse(32, 72, 12, 18, "#ffffff", ), ellipse(32, 72, 10, 16, "#c8202e"),
          path("M24 64 L40 80 M40 64 L24 80", "none", stroke="#e0b040", sw=2.4), text(32, 56, "USS COLE", 3.6, "#ffffff", "800", SANS),
          text(32, 108, "OCT 12, 2000", 6.4, NAVY, "800", SANS))
    number(k, 186)
    k.tag("Remember the USS COLE", 140, 13, RED, CONDENSED, "400", 0.2, x=176)


@va("Veteran Armed Forces")
def veteran_armed_forces(k):
    frame(k, "#f6f7fa")
    for i, ch in enumerate("VET"):
        k.add(text(26, 62 + i * 24, ch, 22, RED, "400", SANS))
    number(k, 182)
    dtag(k, "ARMED FORCES", RED, 14, SANS, x=176)


@va("Veterans of Foreign Wars")
def vfw(k):
    frame(k, "#f2f3f6")
    k.add(g(sh.maltese_cross("#9a1a2a", "#e0b040"), 14, 58, 1.0), circle(34, 80, 9, "#1f3a8a", stroke="#e0b040", sw=1.4),
          star(34, 78, 3.6, "#ffffff"))
    number(k, 186)
    dtag(k, "VETERANS OF FOREIGN WARS", MAROON, 9.4, OLDSERIF, x=176)


@va("Vietnam Veterans of America")
def vva(k):
    frame(k, "#fbfbfb")
    k.add(ring_seal(34, 80, 20, "#ffffff", "#ffffff", centre=circle(34, 80, 20, "none", stroke=RED, sw=1.4) +
                    circle(34, 80, 13, "#f2d23a") + "".join(rect(27 + i * 4.6, 70, 1.8, 20, RED) for i in range(3)) +
                    circle(34, 80, 13, "none", stroke="#1f3a8a", sw=1.2)),
          path("M18 70 A18 18 0 0 1 50 70", "none", stroke="#1f3a8a", sw=2.4))
    number(k, 186)
    k.tag("VIETNAM VETERANS OF AMERICA", 140, 8.6, "#1f3aa8", SANS, "800", 0.4, x=176)


@va("Virginia Defense Force")
def defense_force(k):
    k.face = "#f8f8fa"
    k.add(rect(14, 22, 28, 6, "#1f6ad0"), rect(258, 22, 28, 6, "#1f6ad0"),
          path("M66 6 L236 6 L236 30 L66 30 Z", "#ffffff", stroke="#c8ccd2", sw=.8),
          "".join(rect(120, 8 + i * 4.4, 114, 2.2, RED) for i in range(5)), rect(68, 8, 52, 20, "#1f3a8a"),
          "".join(star(76 + (i % 4) * 12, 13 + (i // 4) * 9, 3, "#ffffff") for i in range(8)))
    k.head("Virginia", 26, 22, RED, SCRIPT, "700", 0.4, stroke="#ffffff", sw=1.6)
    k.add(path("M14 52 L54 52 L54 82 C54 96 42 104 34 108 C26 104 14 96 14 82 Z", "#1f3a9a"),
          path("M18 56 L50 56 L50 82 C50 92 40 100 34 102 C28 100 18 92 18 82 Z", RED),
          circle(34, 80, 9, "#ffffff"), text(34, 84, "S", 11, "#1f3a9a", "900", SANS), text(34, 64, "VIRGINIA", 4.6, "#ffffff", "800", SANS))
    number(k, 186)
    k.tag("VIRGINIA DEFENSE FORCE", 140, 11, NAVY, CONDENSED, "700", 0.6, x=176)
