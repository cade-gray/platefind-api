"""Arkansas military and veteran plates, from the Department of Finance and
Administration's plate pages. Medals are drawn as plain shapes; seals and
emblems become generic badges."""

import math

from kit import OLDSERIF, SANS, circle, g, path, rect, star, text
from ar import INK, MAROON, NAVY, ar, bottom, diamond_base, maroon_base, number, white_base
from ar_college import arc_text, dies, pair

RED = "#d8202a"
WHITE = "#ffffff"


def vet(name, chars, line, fill=MAROON, x0=28, x1=272, w=124, size=10.6):
    @ar(name)
    def draw(k):
        white_base(k, None, head=NAVY)
        number(k, chars, x0, x1, fill, y=116, cap=60)
        bottom(k, line, NAVY, min(170, len(line) * 6.2), 12, y=138.6, weight="900")
    return draw


vet("Armed Forces Reserve", "08521", "U.S. Armed Forces Reserve", RED, 56, 244, 112, 10.4)
vet("Armed Forces Retired", "003572", "U.S. Armed Forces Retired", RED, 46, 254, 112, 10.4)
vet("Disabled Veteran", "DAV3911", "DISABLED  VETERAN", MAROON, 26, 274, 100, 10.4)
vet("Korean War Veteran", "298 DXX", "KOREAN WAR VETERAN", MAROON, 38, 262, 112, 10.4)
vet("Operation Iraqi Freedom Veteran", "201 KAF", "OPERATION IRAQI FREEDOM VETERAN", MAROON, 38, 262, 128, 9)
vet("Persian Gulf War Veteran", "306 DXX", "PERSIAN GULF VETERAN", MAROON, 38, 262, 112, 10.4)
vet("Vietnam War Veteran", "023 DXX", "VIETNAM VETERAN", RED, 38, 262, 80, 10.4)
vet("World War II Veteran", "110 DXX", "WORLD WAR II VETERAN", MAROON, 38, 262, 112, 10.4)


@ar("Cold War Veteran")
def cold_war(k):
    diamond_base(k, "000", "AAA", "COLD WAR VETERAN", INK, 110, 11)


def maroon_vet(name, chars, line, w):
    @ar(name)
    def draw(k):
        maroon_base(k, chars, 22, 278, line, MAROON, w * 1.2, 13)
    return draw


maroon_vet("Ex-Prisoner of War", "POW 1326", "Ex-Prisoner of War", 96)
maroon_vet("Merchant Marine Retired", "SOA 998", "RETIRED US VETERAN USMM", 112)


def _ribbon_medal(ribbon, kind, s=1.0):
    """A medal on a short ribbon, about 22x56: ribbon stripes over a cross or heart."""
    out = rect(0, 0, 22, 20, ribbon[0], stroke="#5a5a5a", sw=.5)
    n = len(ribbon)
    for i, c in enumerate(ribbon[1:], 1):
        out += rect(i * 22 / n / 2, 0, 22 - i * 22 / n, 20, c)
    out += rect(9, 20, 4, 4, "#c8a040")
    if kind == "flycross":
        out += path("M11 24L15 34L25 38L15 42L11 52L7 42L-3 38L7 34Z", "#8a6a3a", stroke="#4a3a1a", sw=.6)
        out += path("M3 30L19 46M19 30L3 46", "none", stroke="#c8a870", sw=1.4) + circle(11, 38, 3, "#c8a870")
    else:  # heart
        out += path("M11 54C2 46 -2 38 2 32C6 26 10 28 11 31C12 28 16 26 20 32C24 38 20 46 11 54Z", "#c8a040", stroke="#6a5010", sw=.8)
        out += path("M11 50C5 44 3 38 5 34C8 30 10 32 11 34C12 32 14 30 17 34C19 38 17 44 11 50Z", "#6a2a8a")
        out += circle(11, 40, 3.2, "#c8a040")
    return g(out, 0, 0, s)


@ar("Distinguished Flying Cross")
def flying_cross(k):
    white_base(k, None, head=NAVY)
    number(k, "A00DFC", 20, 240, MAROON, y=116, cap=60)
    k.add(g(_ribbon_medal(("#1a3a8a", "#ffffff", "#c8202a", "#ffffff"), "flycross"), 250, 52, 1.3))
    bottom(k, "DISTINGUISHED FLYING CROSS", NAVY, 148, 11, y=138.6, weight="900")


@ar("Purple Heart - Combat Wounded")
def purple_heart(k):
    white_base(k, None, head=NAVY)
    number(k, "2401PH", 20, 240, MAROON, y=116, cap=60)
    k.add(g(_ribbon_medal(("#5a1a6a", "#ffffff", "#5a1a6a", "#5a1a6a"), "heart"), 250, 50, 1.3))
    bottom(k, "PURPLE HEART - COMBAT WOUNDED", NAVY, 150, 10.4, y=138.6, weight="900")


@ar("Gold Star Family")
def gold_star(k):
    white_base(k, None, head="#1f7a9a")
    for i in range(16):
        a = math.radians(i * 22.5)
        k.add(path(f"M{42 + 24 * math.cos(a):.1f} {88 + 24 * math.sin(a):.1f}L{42 + 30 * math.cos(a + .18):.1f} {88 + 30 * math.sin(a + .18):.1f}"
                   f"L{42 + 30 * math.cos(a - .18):.1f} {88 + 30 * math.sin(a - .18):.1f}Z", "#6a9a4a"))
    k.add(circle(42, 88, 25, "#6a2a8a", stroke="#c8a040", sw=2.4), star(42, 89, 18, "#e8c040", .45, stroke="#8a6a10", sw=.8))
    pair(k, "GS", 90, RED, top=50, y=116, w=17)
    dies(k, "AAAA", 108, 286, RED, y=116, cap=64)
    bottom(k, "GOLD STAR FAMILY", "#1f7a9a", 136, 14, x=150, y=138, family=OLDSERIF, weight="400")


@ar("Congressional Medal of Honor")
def medal_of_honor(k):
    k.face = "#ffffff"
    k.add(rect(14, 10, 32, 30, "none", stroke="#b4b4b4", sw=.9), rect(254, 10, 32, 30, "none", stroke="#b4b4b4", sw=.9),
          text(30, 34, "20", 22, RED, "700", SANS), text(270, 34, "06", 22, RED, "700", SANS),
          text(150, 32, "ARKANSAS", 17, RED, "700", SANS, fit=118))
    # a five-pointed star medal hung from an eagle-and-bar suspension, in green bronze
    bronze, dark = "#7aa05a", "#3a5a2a"
    k.add(rect(46, 40, 26, 5, bronze, stroke=dark, sw=.6), path("M50 45L59 54L68 45", "none", stroke=dark, sw=2),
          star(59, 74, 22, bronze, .5, stroke=dark, sw=1), circle(59, 75, 7, "#9ac07a", stroke=dark, sw=.8),
          path("M47 92C52 98 66 98 71 92", "none", stroke=dark, sw=1.4))
    k.add(text(194, 58, "CONGRESSIONAL", 15, "#1f5aa8", "700", SANS, fit=130))
    k.add(f'<text x="194" y="80" font-family="{SANS}" font-size="21" font-weight="700" fill="{RED}" text-anchor="middle" '
          f'textLength="130" lengthAdjust="spacingAndGlyphs">MEDAL<tspan font-size="11">OF</tspan>HONOR</text>')
    k.add(rect(130, 86, 128, 34, "#1f3a9a"), rect(130, 112, 128, 8, RED))
    for r in range(2):
        for c in range(5):
            k.add(star(144 + c * 25 + (r * 12), 94 + r * 10, 3.6, WHITE))
    number(k, "MH00", 14, 106, RED, y=124, cap=24)
    bottom(k, "VALOR ABOVE AND BEYOND THE CALL OF DUTY", RED, 152, 7.4, x=150, y=140)


def _minuteman(c="#141414"):
    """A citizen-soldier standing with a musket on his shoulder, facing left, about 36x82 (generic)."""
    out = circle(18, 8, 5, c) + path("M12 6H24L26 3H10Z", c)
    out += path("M12 14H24L27 40L24 44H12L9 40Z", c) + path("M12 44L8 78H14L18 52L22 78H28L24 44Z", c)
    out += path("M6 80H16M20 80H30", "none", stroke=c, sw=3)
    out += path("M24 16L30 30L26 34", "none", stroke=c, sw=3.4, cap="round") + path("M12 16L4 28L6 32", "none", stroke=c, sw=3.4, cap="round")
    out += path("M2 2L30 36", "none", stroke=c, sw=2.4, cap="round") + path("M14 20H22V30H14Z", "#ffffff", opacity=.35)
    return out + path("M28 44L36 56L34 62", "none", stroke=c, sw=2.4, cap="round")


@ar("National Guard")
def national_guard(k):
    white_base(k, None, head="#1f6ab0")
    k.add(g(_minuteman(), 16, 50, .98))
    number(k, "000000", 58, 284, RED, y=114, cap=60)
    bottom(k, "NATIONAL GUARD", "#1f6ab0", 92, 11.6, x=160, y=138.6, weight="900")


@ar("Pearl Harbor Survivor")
def pearl_harbor(k):
    white_base(k, None, head="#1f7ab0")
    red = "#e04a2a"
    k.add(circle(44, 92, 30, red), circle(44, 92, 22, WHITE), circle(44, 92, 19, red),
          arc_text(44, 92, 26, "PEARL HARBOR SURVIVORS", 5.4, WHITE, mid=-90, spread=220),
          arc_text(44, 92, 26, "DECEMBER 7 1941", 4.4, WHITE, mid=90, spread=110, inside=True))
    # a plain eagle in flight across the inner disc
    k.add(path("M28 94C34 86 40 84 44 88C48 80 56 76 64 78C58 82 54 88 50 94C46 98 38 100 28 94Z", WHITE),
          path("M44 92L38 104L46 100L52 106L50 94Z", WHITE))
    for ch, x, y in (("P", 92, 74), ("H", 104, 92), ("S", 118, 112)):
        k.add(text(x, y, ch, 20, RED, "700", SANS))
    number(k, "162", 140, 282, RED, y=114, cap=60)
    bottom(k, "PEARL HARBOR SURVIVOR", "#1f7ab0", 134, 13, x=164, y=139, weight="900")
