"""Tennessee's military, veteran and emergency-service plates, drawn against
the Department of Revenue's plate gallery (tn.gov/revenue/title-and-
registration/license-plates/available-license-plates/military-and-memorial/
and .../emergency-and-safety/). The first plates and the shared helpers are in
`tn.py`.

Tennessee has printed these in four generations, and each is one helper here:

- `medal_bar`: the 2021 veteran plates: orange italic "Tennessee", the medal
  on its ribbon at the left and the war in white on a blue bar.
- `seal_plate`: the 2023 plates: red serif TENNESSEE, an emblem at the left
  and the plate's name in red along the bottom.
- `era_flag`: the 2014-2019 "era" plates: red italic "Tennessee", two stacked
  letters, a waving flag between the pairs of digits and a navy name box.
- `award`: older medal plates with the medal set into the serial.

Medals, badges and seals are generic shapes in their colours (a striped
ribbon and a plain pendant, a ring seal, a shield); no emblem is traced, and
people are anonymous figures."""

import math

from kit import (CONDENSED, OLDSERIF, SANS, SCRIPT, SERIF, SLAB, circle, decals, ellipse, g, line, mountains, path, poly,
                 rect, star, text, tristar)
import shapes as sh
from tn import tn

RED = "#d8202a"
ORANGE = "#e2581e"
BLUE = "#1a6fb5"
NAVY = "#1c1f5a"
INK = "#141414"
GOLD = "#c9a23a"
BRONZE = "#b0783a"
GREY = "#9aa3ad"


# ------------------------------------------------------------------ pieces

def flag(x, y):
    """A small waving U.S. flag on a pole; local box 40x44 from (x, y)."""
    out = line(x + 2, y + 2, x + 10, y + 44, "#9a9a9a", 1.6)
    for i in range(7):
        yy = y + 4 + i * 3.4
        out += path(f"M{x + 3} {yy} C{x + 14} {yy - 5} {x + 24} {yy + 5} {x + 38} {yy - 2} L{x + 38} {yy - .3} "
                    f"C{x + 24} {yy + 6.7} {x + 14} {yy - 3.3} {x + 3} {yy + 1.7} Z", RED)
    out += path(f"M{x + 3} {y + 2.6} C{x + 9} {y} {x + 13} {y + 1} {x + 18} {y + 3} L{x + 18} {y + 14} "
                f"C{x + 13} {y + 12} {x + 9} {y + 11} {x + 4} {y + 14} Z", "#1f3f9a")
    out += "".join(circle(x + 6 + (j % 4) * 3.2, y + 5 + (j // 4) * 3, .7, "#ffffff") for j in range(12))
    return out


def seal(cx, cy, r, ring, field, inner=None, mark="#ffffff", text_fill=None):
    """A generic seal: a coloured ring, a field and a star; no emblem traced."""
    out = circle(cx, cy, r, ring, stroke="#5a5a5a", sw=.8)
    out += circle(cx, cy, r * .68, field, stroke=inner or ring, sw=1)
    if text_fill:
        out += "".join(circle(cx + r * .84 * math.cos(a / 10), cy + r * .84 * math.sin(a / 10),
                              .7, text_fill) for a in range(0, 63, 3))
    out += star(cx, cy, r * .42, mark)
    return out


def badge_bar(x, y, field="#c4c8cc", wreath="#8a8f96", blue=None):
    """A combat badge: a bar (blue for infantry) on an oak wreath."""
    out = ellipse(x + 26, y + 12, 26, 9, "none") + path(
        f"M{x + 2} {y + 10} C{x + 8} {y + 24} {x + 44} {y + 24} {x + 50} {y + 10}", "none", stroke=wreath, sw=3)
    out += rect(x, y + 4, 52, 8, blue or field, rx=2, stroke="#6a6f76", sw=.8)
    out += line(x + 6, y + 8, x + 46, y + 8, "#6a6f76", 1.2)
    return out


def caduceus(x, y, c=INK, s=1.0):
    """A staff with two snakes and spread wings; local box 40x50."""
    out = line(20, 6, 20, 50, c, 2) + circle(20, 5, 2.4, c)
    out += path("M20 8 C10 2 2 2 0 6 C8 6 14 10 20 12 C26 10 32 6 40 6 C38 2 30 2 20 8 Z", c)
    for i in range(4):
        yy = 16 + i * 8
        out += path(f"M14 {yy} C22 {yy - 4} 26 {yy + 4} 20 {yy + 6} C14 {yy + 8} 18 {yy + 12} 26 {yy + 10}",
                    "none", stroke=c, sw=1.6)
    return g(out, x, y, s)


def split(k, left, right, xl, xr, y=106, size=58, fill=INK, stack=None, sx=.7, stack_fill=None):
    """A serial in two parts with a picture between them."""
    k.serial(xl, y, size, fill, chars=left, stack=stack, sx=sx, stack_fill=stack_fill)
    k.over(text(xr, y, right, size * 1.16, fill, "700", SANS, sx=sx))


def year_box(k, body="15", x=268, fill=INK):
    k.add(rect(x - 16, 10, 32, 22, "none", rx=3, stroke=fill, sw=1.2), text(x, 27, body, 16, fill, "500", SANS))


def perm(k, fill=INK, x=270):
    k.add(rect(x - 19, 12, 38, 20, "none", rx=3, stroke=fill, sw=1), text(x, 27, "PERM", 11, fill, "500", SANS))


# ------------------------------------------------------------------ 2021 veteran plates

def medal_bar(k, tag, ribbon, pendant="disc", metal=BRONZE, size=15):
    k.face = "#ffffff"
    k.add(decals(GREY, bl=True))
    k.head("Tennessee", 34, 30, ORANGE, SANS, "800", 0.4, "italic")
    k.add(sh.medal(8, 40, ribbon, pendant, metal, s=1.3))
    k.serial(170, 100, 46, INK, chars="00000", sx=.7)
    k.add(rect(64, 114, 172, 26, BLUE))
    k.tag(tag, 133, size, "#ffffff", CONDENSED, "800", 0.2, x=150, fit=164)


@tn("Bosnia Veteran")
def bosnia_veteran(k):
    medal_bar(k, "BOSNIA VETERAN", ["#1f3f9a", "#ffffff", "#1f3f9a", "#1f3f9a", "#ffffff", "#1f3f9a"])


@tn("Desert Storm Veteran")
def desert_storm_veteran(k):
    medal_bar(k, "DESERT STORM VETERAN", ["#c8a86a", INK, "#2a6a3a", "#ffffff", RED, "#ffffff", "#2a6a3a", INK,
                                          "#c8a86a"])


@tn("Korean War Veteran")
def korean_war_veteran(k):
    medal_bar(k, "KOREAN WAR VETERAN", ["#3a9ad8", "#3a9ad8", "#ffffff", "#3a9ad8", "#3a9ad8"], metal=GOLD)


@tn("Operation Enduring Freedom")
def oef(k):
    medal_bar(k, "OPERATION ENDURING FREEDOM", ["#2a6a3a", INK, "#ffffff", RED, "#ffffff", INK, "#2a6a3a"], size=14)


@tn("Operation Inherent Resolve")
def oir(k):
    medal_bar(k, "OPERATION INHERENT RESOLVE", ["#1f4f9a", "#e8b030", "#ffffff", "#e8b030", "#1f4f9a"], size=14)


IRAQ = ["#2a7a3a", "#ffffff", INK, "#e8c840", "#e8c840", INK, "#ffffff", RED]


@tn("Operation Iraqi Freedom")
def oif(k):
    medal_bar(k, "OPERATION IRAQI FREEDOM", IRAQ, size=14)


@tn("Operation New Dawn")
def ond(k):
    medal_bar(k, "OPERATION NEW DAWN", IRAQ)


@tn("Somalia Veteran")
def somalia_veteran(k):
    k.face = "#ffffff"
    medal_bar(k, "SOMALIA VETERAN", ["#1f3f8a", "#e8c840", INK, "#2a7a3a", RED, "#ffffff", "#1f3f8a"], metal=GOLD)


@tn("Vietnam War Veteran")
def vietnam_veteran(k):
    medal_bar(k, "VIETNAM VETERAN", ["#2a7a3a", "#f0c830", RED, "#f0c830", RED, "#f0c830", RED, "#f0c830",
                                     "#2a7a3a"])


# ------------------------------------------------------------------ 2023 seal plates

def seal_plate(k, tag, emblem, head_fill=RED, tag_fill=RED, size=15, serial=True):
    k.face = "#ffffff"
    k.add(decals(GREY, bl=True), emblem)
    k.head("TENNESSEE", 34, 30, head_fill, OLDSERIF, "400", 0.4)
    if serial:
        k.serial(172, 100, 46, INK, chars="00000", sx=.7)
    k.tag(tag, 136, size, tag_fill, SANS, "700", 0.4, x=158, fit=180)


@tn("Coast Guard Commendation Medal")
def cg_commendation(k):
    seal_plate(k, "COAST GUARD COMMENDATION MEDAL",
               sh.medal(10, 40, ["#1f6a3a", "#ffffff", "#1f6a3a", "#1f6a3a", "#ffffff", "#1f6a3a"], "disc", GOLD, 1.3),
               size=12)


@tn("Coast Guard Medal")
def cg_medal(k):
    seal_plate(k, "COAST GUARD MEDAL",
               sh.medal(10, 40, [RED, "#ffffff", "#3a9ad8", "#ffffff", "#3a9ad8", "#ffffff", RED], "disc", GOLD, 1.3))


@tn("Combat Action Badge")
def combat_action(k):
    seal_plate(k, "COMBAT ACTION BADGE", g(badge_bar(0, 0), 4, 60, 1.3))


@tn("Combat Infantry Badge")
def combat_infantry(k):
    seal_plate(k, "COMBAT INFANTRY BADGE", g(badge_bar(0, 0, blue="#4a8ad0"), 4, 60, 1.3))


@tn("Combat Medical Badge")
def combat_medical(k):
    seal_plate(k, "COMBAT MEDICAL BADGE",
               circle(30, 66, 14, "none", stroke="#8a8f96", sw=3) + rect(22, 52, 16, 26, "#c4c8cc", rx=2, stroke="#6a6f76",
                                                                      sw=.8)
               + rect(28, 56, 4, 16, "#6a6f76") + rect(24, 62, 12, 4, "#6a6f76"))


@tn("Presidential Service Badge")
def presidential_badge(k):
    seal_plate(k, "PRESIDENTIAL", seal(34, 74, 21, GOLD, "#1f2f7a"), size=14)
    k.tag("SERVICE BADGE", 146, 14, RED, SANS, "700", 0.4, x=158)


@tn("Physician")
def physician(k):
    seal_plate(k, "PHYSICIAN", caduceus(6, 44, INK, 1.45), head_fill=INK, tag_fill=INK, size=18)
    k.layers[-1] = text(150, 34, "TENNESSEE", 30, INK, "700", OLDSERIF, ls=-.5, fit=210)


@tn("Retired Firefighter")
def retired_firefighter(k):
    seal_plate(k, "RETIRED FIREFIGHTER", "", size=13)


def branch(k, emblem):
    seal_plate(k, "VOLUNTEER STATE", emblem, size=16)


@tn("United States Air Force")
def usaf(k):
    branch(k, star(34, 70, 15, "#1f4aa8") + path("M8 54 L34 80 L60 54 L52 54 L34 72 L16 54 Z", "#1f4aa8") +
           text(34, 102, "U.S. AIR FORCE", 8, "#1f4aa8", "800", SANS))


@tn("United States Army")
def usa(k):
    branch(k, seal(34, 74, 23, "#e8c880", "#f6e8c8", mark="#c8a050", text_fill="#7a5a2a"))


@tn("United States Coast Guard")
def uscg(k):
    branch(k, seal(34, 74, 23, "#f2e8b0", "#ffffff", mark="#1f3f8a", text_fill="#7a6a2a"))


@tn("United States Marine Corps")
def usmc(k):
    branch(k, seal(34, 74, 23, "#e8c020", "#c8202a", mark="#e8c020", text_fill="#141414"))


@tn("United States Marine Corps League")
def usmc_league(k):
    branch(k, seal(34, 74, 23, "#ffffff", "#e0602a", mark="#c8a050", text_fill="#141414") +
           circle(34, 74, 23, "none", stroke=INK, sw=1.4))


@tn("United States Navy")
def usn(k):
    branch(k, seal(34, 74, 23, "#1f3f8a", "#ffffff", mark="#c8a030", text_fill="#e8c840"))


@tn("United States Reserve Forces")
def reserve(k):
    branch(k, seal(34, 74, 23, "#ffffff", "#ffffff", mark="#8a6a4a", text_fill=INK) +
           circle(34, 74, 23, "none", stroke=INK, sw=1.4))


@tn("United States Space Force")
def ussf(k):
    branch(k, seal(34, 74, 23, "#1a2a5a", "#2a3a7a", mark="#ffffff", text_fill="#c8c8d8"))


@tn("U.S. Army Ranger")
def army_ranger(k):
    seal_plate(k, "U.S. ARMY RANGER", path("M8 70 C20 58 44 58 56 70 L52 80 C42 72 22 72 12 80 Z", INK) +
               path("M11 70 C22 61 42 61 53 70 L50 77 C41 70 23 70 14 77 Z", "#e8b830") +
               text(32, 74, "RANGER", 7, INK, "800", SANS), head_fill=INK, tag_fill=INK, size=17)
    k.layers[2] = text(150, 34, "TENNESSEE", 30, INK, "700", OLDSERIF, ls=.4, fit=210)
    k.top[-1] = text(150, 138, "U.S. ARMY RANGER", 17, INK, "700", OLDSERIF, ls=.4, fit=200)


# ------------------------------------------------------------------ era flag plates

def era_flag(k, stack, tag, veteran=False, box=NAVY, size=12):
    k.face = "#f4f5f8"
    k.add(decals(GREY, bl=True))
    k.head("Tennessee", 31, 27, RED, SANS, "800", 0.4, "italic")
    year_box(k)
    k.add(flag(128, 56))
    split(k, "00", "00", 100, 228, 108, 58, INK, stack=stack)
    if veteran:
        k.add(text(160, 112, "VETERAN", 10, RED, "800", SANS))
    k.add(rect(72, 120, 166, 20, box))
    k.tag(tag, 135, size, "#ffffff", SANS, "500", 0.2, x=155, fit=158)


@tn("Bosnia Era Veteran")
def bosnia_era(k):
    era_flag(k, "BE", "BOSNIA ERA VETERAN")


@tn("Cold War Era Veteran")
def cold_war_era(k):
    era_flag(k, "CE", "COLD WAR ERA VETERAN")


@tn("Desert Storm Era Veteran")
def desert_storm_era(k):
    era_flag(k, "DE", "DESERT STORM ERA VETERAN")


@tn("Korean War Era Veteran")
def korean_era(k):
    era_flag(k, "KE", "KOREAN WAR ERA VETERAN", size=11)


@tn("Operation Enduring Freedom Era")
def oef_era(k):
    era_flag(k, "FE", "OPERATION ENDURING FREEDOM ERA", True, size=10)


@tn("Operation Inherent Resolve Era")
def oir_era(k):
    era_flag(k, "IE", "OPERATION INHERENT RESOLVE ERA", True, box="#3a1f6a", size=9)


@tn("Operation Iraqi Freedom Era")
def oif_era(k):
    era_flag(k, "OE", "OPERATION IRAQI FREEDOM ERA", True, size=10)


@tn("Operation New Dawn Era")
def ond_era(k):
    era_flag(k, "NE", "OPERATION NEW DAWN ERA", True)


@tn("Somalia Era Veteran")
def somalia_era(k):
    era_flag(k, "ES", "SOMALIA ERA VETERAN", box="#3a1f5a")


@tn("Vietnam War Era Veteran")
def vietnam_era(k):
    era_flag(k, "VE", "VIETNAM ERA VETERAN")


@tn("World War II Era Veteran")
def ww2_era(k):
    era_flag(k, "WE", "WORLD WAR II ERA VETERAN", size=11)


# ------------------------------------------------------------------ medal awards with a serial

def award(k, head, head_fill, head_family, italic, ribbon, pendant, metal, tag, tag_fill, tag_family=SANS,
          serial=("C000", "AF"), serial_fill=INK, medal_x=8, top=None, tag_size=15, year="PERM", tag_weight="700",
          head_weight="700", head_size=29):
    k.face = "#f6f7fa"
    k.add(decals(GREY, bl=True, tr=False))
    k.head(head, 32, head_size, head_fill, head_family, head_weight, 0.4, italic)
    if year == "PERM":
        perm(k)
    elif year:
        year_box(k, year)
    k.add(sh.medal(medal_x, 40, ribbon, pendant, metal, s=1.25))
    chars, stack = serial
    k.serial(top or 196, 104, 58, serial_fill, chars=chars, stack=stack, sx=.7)
    k.tag(tag, 138, tag_size, tag_fill, tag_family, tag_weight, 0.4, x=158, fit=190)


@tn("Air Force Cross")
def air_force_cross(k):
    award(k, "Tennessee", RED, SANS, "italic", [RED, "#ffffff", "#1f5fbf", "#1f5fbf", "#1f5fbf", "#ffffff", RED],
          "cross", GOLD, "AIR FORCE CROSS", INK, serial=("C000", "AF"), tag_size=17, tag_weight="800")


AIR = ["#1f2f7a", "#f0a020", "#1f2f7a", "#1f2f7a", "#f0a020", "#1f2f7a"]


@tn("Air Medal - Meritorious")
def air_medal_m(k):
    award(k, "TENNESSEE", "#1f2f8a", OLDSERIF, None, AIR, "compass", GOLD, "AIR MEDAL MERITORIOUS", "#2a4ab0",
          serial=("M000", "RE"), year="15", tag_weight="500")


@tn("Air Medal - Valor")
def air_medal_v(k):
    award(k, "TENNESSEE", "#1f2f8a", OLDSERIF, None, AIR, "compass", GOLD, "AIR MEDAL VALOR", "#2a4ab0",
          serial=("V000", "RE"), tag_size=17, tag_weight="500")


BRONZE_STAR = [RED, RED, "#ffffff", "#1f3f9a", "#ffffff", RED, RED]


def bronze_star(k, chars, tag, right="0A"):
    k.face = "#f4f5f8"
    k.add(decals(GREY, bl=True, tr=False))
    k.head("TENNESSEE", 34, 32, RED, OLDSERIF, "700", 0.2)
    k.add(sh.medal(166, 42, BRONZE_STAR, "star", "#d08a4a", .85))
    split(k, chars, right, 110, 240, 108, 58, "#2a1f9a", stack="BS")
    k.add(rect(80, 118, 156, 24, "#2a2a7a"))
    k.tag(tag, 136, 14, "#ffffff", CONDENSED, "700", 0.2, x=158)


@tn("Bronze Star - Meritorious")
def bronze_star_m(k):
    bronze_star(k, "0M", "Bronze Star - Meritorious")


@tn("Bronze Star - Valor")
def bronze_star_v(k):
    bronze_star(k, "0V", "Bronze Star - Valor", "00")
    perm(k)


@tn("Distinguished Flying Cross")
def dfc(k):
    award(k, "TENNESSEE", RED, OLDSERIF, None, [RED, "#ffffff", "#1f3f9a", "#ffffff", RED, "#ffffff", "#1f3f9a",
                                                 "#ffffff", RED], "flycross", GOLD, "THE DISTINGUISHED FLYING CROSS",
          RED, CONDENSED, serial=("0000", None), top=170, tag_size=13, year="15")
    k.over(text(244, 70, "F", 28, INK, "700", SANS, sx=.8), text(244, 102, "C", 28, INK, "700", SANS, sx=.8))


@tn("Distinguished Service Cross")
def dsc(k):
    award(k, "Tennessee", RED, SANS, "italic", [RED, "#ffffff", "#1f3f9a", "#1f3f9a", "#1f3f9a", "#ffffff", RED],
          "cross", BRONZE, "DISTINGUISHED SERVICE CROSS", INK, CONDENSED, serial=("C000", "DS"), tag_size=14)


@tn("Korean Defense Service Medal")
def kdsm(k):
    award(k, "TENNESSEE", "#1f2f8a", SANS, None, ["#2a5a3a", "#e8c840", "#2a5a3a", "#3a3a3a", "#2a5a3a",
                                                    "#e8c840", "#2a5a3a"], "disc", "#b8704a",
          "KOREAN DEFENSE SERVICE MEDAL", "#1f2f8a", CONDENSED, serial=("0000", "KD"), serial_fill="#1f3f9a",
          year=None, tag_size=13, head_weight="900", head_size=26)


@tn("Legion of Merit")
def legion_of_merit(k):
    award(k, "TENNESSEE", "#2a3a8a", SANS, None, ["#ffffff", "#8a1a2a", "#8a1a2a", "#8a1a2a", "#ffffff"], "legion",
          GOLD, "LEGION OF MERIT", "#2a3a8a", CONDENSED, serial=("0000", "LG"), serial_fill="#1f2f8a", year=None,
          tag_size=17, head_weight="900", head_size=26)


@tn("Medal of Honor")
def medal_of_honor(k):
    k.face = "#f6f7fa"
    k.add(decals(GREY, bl=True, tr=False))
    k.head("TENNESSEE", 33, 28, "#1f2a4a", SANS, "900", 0.4, x=140)
    perm(k, x=268)
    k.add(path("M206 40 C214 34 236 34 244 40 L240 58 L210 58 Z", "#1f3f8a"),
          "".join(star(214 + (i % 4) * 8, 44 + (i // 4) * 6, 1.6, "#ffffff") for i in range(8)),
          star(225, 82, 15, GOLD, .45, stroke="#6a5418", sw=.8), circle(225, 82, 9, "none", stroke="#3a7a3a", sw=2.4))
    k.serial(152, 106, 58, RED, chars="000", stack="CM", sx=.7)
    k.tag("MEDAL OF HONOR", 138, 18, "#1f2a4a", SANS, "800", 1.2, x=148)


@tn("Navy Cross")
def navy_cross(k):
    award(k, "Tennessee", RED, SANS, "italic", ["#1f2f7a", "#1f2f7a", "#ffffff", "#1f2f7a", "#1f2f7a"],
          "navycross", BRONZE, "NAVY CROSS", INK, SANS, serial=("M000", "NC"), tag_size=19, tag_weight="900")


@tn("Silver Star - Valor")
def silver_star(k):
    k.face = "#f4f5f8"
    k.add(decals(GREY, bl=True, tr=False))
    k.head("TENNESSEE", 34, 32, RED, OLDSERIF, "700", 0.2)
    perm(k)
    k.add(sh.medal(160, 40, ["#1f3f9a", "#ffffff", "#1f3f9a", "#ffffff", RED, "#ffffff", "#1f3f9a", "#ffffff",
                             "#1f3f9a"], "star", "#d08a4a", .85))
    split(k, "A0", "00", 112, 236, 108, 58, "#2a1f9a", stack="SS")
    k.add(rect(110, 118, 92, 24, "#2a2a7a"))
    k.tag("SILVER STAR-VALOR", 136, 13, "#ffffff", CONDENSED, "800", 0, x=156, fit=86)


# ------------------------------------------------------------------ one-off military plates

@tn("Blue Star Family")
def blue_star(k):
    k.face = "#ffffff"
    k.add(rect(0, 0, 300, 150, RED), rect(10, 30, 280, 88, "#ffffff"), rect(10, 30, 280, 88, "none", stroke="#ffffff",
                                                                             sw=1))
    k.head("• TENNESSEE •", 24, 20, "#ffffff", OLDSERIF, "700", 2.4)
    k.add(star(150, 74, 22, "#1f5fbf"))
    split(k, "00", "00", 100, 210, 106, 56, INK, stack="BS")
    k.tag("• BLUE STAR FAMILY •", 139, 14, "#ffffff", SERIF, "700", 2, style="italic")


@tn("Disabled Veteran")
def disabled_veteran(k):
    k.face = "#f6f2f2"
    for i in range(7):
        k.add(path(f"M60 {18 + i * 18} C130 {6 + i * 18} 200 {30 + i * 18} 300 {14 + i * 18} L300 {24 + i * 18} "
                   f"C200 {40 + i * 18} 130 {16 + i * 18} 60 {28 + i * 18} Z", RED, .22))
    k.add(rect(0, 0, 90, 64, "#1f3f9a", .18), decals(GREY, bl=True, tr=False))
    k.add(circle(28, 60, 6, "#1f4ab0"), path("M20 70 L34 70 L40 86 L52 84 L54 90 L36 94 L30 80 L22 80 Z", "#1f4ab0"),
          path("M18 76 A16 16 0 1 0 40 98", "none", stroke="#1f4ab0", sw=5))
    k.head("Tennessee", 30, 28, "#5a5a6a", SERIF, "400", 0.4, "italic")
    perm(k)
    k.serial(190, 106, 58, INK, chars="00000", stack="DV", sx=.62)
    k.tag("DISABLED VETERAN", 138, 18, INK, CONDENSED, "800", 0.4, x=160)


@tn("Enemy Evadee")
def enemy_evadee(k):
    k.face = "#f6f7fa"
    k.add(decals(GREY, bl=True, tr=False))
    k.head("TENNESSEE", 33, 30, RED, OLDSERIF, "400", 0.4)
    year_box(k, "08")
    k.add(circle(38, 82, 24, "#ffffff", stroke=RED, sw=1.6), circle(38, 82, 18, "none", stroke=RED, sw=.6),
          text(38, 64, "ENEMY", 5, RED, "700", SANS, ls=1.4), text(38, 104, "EVADEE", 5, RED, "700", SANS, ls=1.4),
          path("M22 82 C30 76 34 78 38 74 C42 78 46 76 54 82 C46 80 42 82 38 86 C34 82 30 80 22 82 Z", INK))
    k.serial(196, 106, 58, "#1a1f8a", chars="EE000", sx=.66)
    k.tag("VOLUNTEER STATE", 138, 17, RED, SANS, "500", 0.6, x=158)


@tn("5th Special Forces Group (Airborne)")
def fifth_sfg(k):
    k.face = "#f2f3f5"
    k.add(decals(GREY, bl=True))
    k.head("TENNESSEE", 30, 20, INK, SANS, "500", 2)
    k.add(line(126, 56, 176, 100, INK, 3), line(176, 56, 126, 100, INK, 3),
          poly([(144, 50), (158, 50), (154, 100), (148, 100)], INK), poly([(140, 60), (162, 60), (151, 54)], INK))
    split(k, "S00", "00F", 76, 226, 106, 58, INK, sx=.64)
    k.add(rect(76, 124, 168, 14, INK))
    k.tag("5TH SPECIAL FORCES GROUP (AIRBORNE)", 134, 7, "#ffffff", SANS, "600", 0.4, x=160)


@tn("National Guard")
def national_guard(k):
    k.face = k.lin([(0, "#5a5c60"), (.5, "#3a3c40"), (1, "#26282c")], 0, 0, 1, 1)
    k.add(decals("#8a8c90", bl=True))
    k.head("TENNESSEE", 34, 30, "#e8e8ea", SANS, "800", 1)
    k.add(seal(44, 76, 22, "#c8b070", "#1f3f8a", mark="#e8e8ea", text_fill="#1f2f5a"))
    k.serial(190, 100, 44, "#ffffff", chars="00000", sx=.7)
    k.tag("NATIONAL GUARD", 137, 19, "#e8e8ea", SANS, "700", 1, x=158)


@tn("Paratrooper")
def paratrooper(k):
    k.face = "#ffffff"
    k.add(rect(0, 0, 300, 34, RED), rect(0, 116, 300, 34, "#1c2a6a"), line(0, 36, 300, 36, "#1c2a6a", 1.6),
          line(0, 112, 300, 112, RED, 1.6))
    k.head("★ TENNESSEE ★", 26, 20, "#1c2a6a", SANS, "500", 1)
    k.add(path("M30 70 C30 58 40 50 52 50 C64 50 74 58 74 70 Z", "#d8dadc", stroke="#5a5a5a", sw=1),
          path("M8 74 C20 66 32 68 48 74 L52 74 C68 68 80 66 96 74 C80 76 64 80 52 82 L48 82 C34 80 20 76 8 74 Z",
               "#8a8c90", stroke="#4a4a4a", sw=.8))
    k.serial(196, 106, 58, INK, chars="PT0000", sx=.66)
    k.tag("U.S. PARATROOPER", 140, 16, "#ffffff", SANS, "500", 1)


@tn("Pearl Harbor Survivor")
def pearl_harbor(k):
    k.face = "#f6f7fa"
    k.add(decals(GREY, bl=True, tr=False))
    k.head("TENNESSEE", 33, 30, "#1f4ab0", OLDSERIF, "400", 0.2)
    year_box(k, "08")
    k.add(path("M20 70 C30 52 40 44 54 40 C50 50 52 56 60 58 C70 58 76 64 80 72 C70 68 62 70 56 76 C50 70 40 70 34 80 "
               "C30 76 26 72 20 70 Z", "none", stroke="#1f4ab0", sw=1.6),
          ellipse(54, 88, 12, 6, "#1f4ab0", rotate=30))
    k.serial(204, 104, 58, INK, chars="0000", stack="SP", sx=.7)
    k.tag("PEARL HARBOR", 128, 15, RED, SLAB, "900", 0.4, x=160)
    k.tag("SURVIVOR", 143, 15, "#1f4ab0", SLAB, "900", 0.4, x=160)


@tn("Prisoner of War")
def pow_plate(k):
    k.face = "#f6f7fa"
    k.add(decals(GREY, bl=True, tr=False))
    k.head("TENNESSEE", 33, 30, RED, OLDSERIF, "400", 0.2, x=140)
    k.add(rect(250, 10, 38, 22, "none", rx=3, stroke=RED, sw=1), text(269, 26, "PERM", 11, RED, "700", SANS))
    k.serial(140, 106, 58, "#1a2f8a", chars="POW0000", sx=.6)
    k.tag("“FORMER P.O.W.”", 139, 18, RED, CONDENSED, "700", 0.4, x=150)


@tn("Rakkasans")
def rakkasans(k):
    k.face = k.lin([(0, "#e4e8ee"), (.6, "#d4dbe4"), (1, "#c4ccd8")])
    k.add(path("M0 0 L0 60 C10 40 30 26 52 22 C40 12 20 4 0 0 Z", "#9aaa5a"),
          path("M4 40 C16 26 34 22 50 22", "none", stroke="#6a7a3a", sw=1), line(20, 40, 30, 90, "#5a5a5a", .6),
          mountains(130, "#b4bccc", [(40, 18), (120, 12), (200, 20), (280, 10)], .7))
    k.add(path("M132 50 L168 50 L168 72 C168 84 150 92 150 92 C150 92 132 84 132 72 Z", "#1f3f9a", stroke="#ffffff",
               sw=1.2), path("M132 50 L150 50 L150 92 C150 92 132 84 132 72 Z", RED),
          rect(132, 40, 36, 9, "#1f3f9a"), text(150, 47.5, "AIRBORNE", 6, "#e8c840", "800", SANS),
          circle(150, 62, 7, "#ffffff"), rect(130, 112, 40, 4, RED), rect(134, 118, 32, 3, RED),
          rect(137, 116, 4, 18, RED), rect(159, 116, 4, 18, RED), decals("#8a96a6", tl=False))
    k.head("T E N N E S S E E", 25, 17, "#1a2f6a", OLDSERIF, "400", 1)
    split(k, "RK", "00", 92, 214, 106, 58, "#141a3a")
    k.tag("R A K K A S A N S", 143, 13, "#1a2f6a", OLDSERIF, "400", 2)


@tn("Submarine Veteran")
def submarine(k):
    k.face = "#f2f2f6"
    for i in range(6):
        k.add(path(f"M90 {60 + i * 14} C150 {48 + i * 14} 200 {72 + i * 14} 300 {56 + i * 14} L300 {64 + i * 14} "
                   f"C200 {80 + i * 14} 150 {56 + i * 14} 90 {68 + i * 14} Z", RED, .35))
    k.add(rect(0, 0, 140, 64, "#1f3f8a"), "".join(star(14 + (i % 6) * 22, 12 + (i // 6) * 18, 5, "#ffffff")
                                                     for i in range(18)),
          path("M0 150 L0 120 C40 112 120 116 300 118 L300 150 Z", "#1f2f5a", .55),
          ellipse(150, 120, 60, 7, "#3a3a4a"), rect(140, 106, 12, 10, "#3a3a4a"))
    k.add(path("M10 150 L12 104 C14 92 24 86 36 86 C48 86 56 92 58 104 L60 150 Z", "#c8aa6a"),
          ellipse(36, 72, 12, 14, "#e8c4a0"), path("M24 66 C28 56 44 56 48 66 Z", "#5a3a2a"),
          path("M46 150 L48 112 C50 100 60 94 72 94 C84 94 92 100 94 112 L96 150 Z", "#2a3a6a"),
          ellipse(72, 82, 11, 13, "#e8c4a0"), path("M60 74 C66 66 80 66 84 74 Z", "#ffffff"),
          decals(GREY, bl=False, tl=False))
    k.head("TENNESSEE", 32, 28, INK, OLDSERIF, "400", 0.2)
    k.serial(206, 108, 62, INK, chars="0000", stack="SV", sx=.7)
    k.tag("SUBMARINE VETERAN", 139, 15, INK, OLDSERIF, "400", 0.4, x=170)


@tn("Tennessee Woman Veteran")
def woman_veteran(k):
    k.face = "#f4f4f6"
    for i in range(6):
        k.add(path(f"M120 {14 + i * 16} C180 {4 + i * 16} 230 {24 + i * 16} 300 {10 + i * 16} L300 {18 + i * 16} "
                   f"C230 {32 + i * 16} 180 {12 + i * 16} 120 {22 + i * 16} Z", RED, .18))
    k.add(circle(48, 80, 34, "#1f3f9a"), circle(48, 80, 26, "#ffffff"),
          "".join(star(48 + 30 * math.cos(a / 3), 80 + 30 * math.sin(a / 3), 2.4,
                       "#ffffff") for a in range(19)),
          path("M36 150 L34 104 C34 92 40 86 48 84 C58 86 64 94 64 106 L66 150 Z", "#9a1f2a"),
          path("M36 106 C40 92 44 88 50 86 L58 98 L50 112 Z", "#1f4ab0"), ellipse(48, 72, 8, 10, "#e8c4a0"),
          path("M40 66 C42 56 56 56 58 68 C56 64 48 62 40 66 Z", "#3a2a1a"), line(14, 118, 70, 96, "#5a3a1a", 3),
          decals(GREY, tl=False))
    k.head("TENNESSEE", 32, 28, RED, OLDSERIF, "900", 0.2, x=176, fit=150)
    k.serial(206, 100, 56, "#1a1f7a", chars="0000", stack="WV", sx=.7)
    k.tag("WOMAN VETERAN", 136, 19, RED, OLDSERIF, "900", 0.4, x=176, fit=150)


@tn("Women Veterans of Color")
def women_veterans_color(k):
    k.face = "#f6f7fa"
    k.add(decals(GREY, bl=True))
    k.head("Tennessee", 31, 27, RED, SANS, "800", 0.4, "italic")
    k.add(g(flag(0, 0), 132, 50, 1.3))
    split(k, "VC", "000", 92, 230, 106, 58, INK, sx=.66)
    k.add(rect(76, 118, 168, 22, "#1f4ab0"))
    k.tag("WOMEN VETERANS OF COLOR", 133, 10, "#ffffff", OLDSERIF, "400", 1, x=160)


@tn("World War II Veteran")
def ww2_veteran(k):
    k.face = "#f6f7fa"
    k.add(decals(GREY, bl=True, tr=False))
    k.head("Tennessee", 31, 27, RED, SANS, "800", 0.4, "italic", x=176)
    k.add(circle(50, 70, 26, "#f2c040"), circle(50, 70, 20, "none", stroke="#d89a20", sw=1.4),
          path("M28 70 C36 60 44 56 50 50 C56 56 64 60 72 70 C64 68 56 70 50 80 C44 70 36 68 28 70 Z", "#d89a20"))
    k.serial(196, 106, 58, INK, chars="WW000", sx=.62)
    k.add(rect(94, 118, 144, 24, "#1f4ab0"))
    k.tag("WORLD WAR II VETERAN", 136, 15, "#ffffff", CONDENSED, "800", 0, x=166, fit=132)


# ------------------------------------------------------------------ emergency and safety

def vacation(k, chars, tag):
    """The 2001 Volunteer State base Tennessee still uses for E plates."""
    k.face = "#f8f8f8"
    k.add(decals(GREY, bl=True))
    k.add(text(212, 16, "The Volunteer State", 7.5, "#3a3a3a", "700", SANS))
    k.head("Tennessee", 36, 32, INK, SCRIPT, "700", 0, "italic")
    k.serial(150, 104, 60, INK, chars=chars, sx=.66)
    k.tag("www.tnvacation.com", 124, 12, INK, SERIF, "400", 0.4, style="italic")
    k.tag(tag, 142, 19, INK, SANS, "500", 0.6)


@tn("Amateur Radio")
def amateur_radio(k):
    vacation(k, "0000000", "EMERGENCY")


@tn("Emergency (E Plate)")
def e_plate(k):
    vacation(k, "E-00000", "EMERGENCY")


@tn("Trauma Physician")
def trauma_physician(k):
    k.face = "#f6f7fa"
    k.add(decals(GREY, bl=True))
    k.head("TENNESSEE", 30, 26, RED, SANS, "700", 0.4)
    k.add(caduceus(10, 42, "#6a6a6a", 1.45))
    k.serial(196, 104, 58, INK, chars="0000", stack="PE", sx=.7)
    k.tag("EMERGENCY", 126, 13, RED, SANS, "700", 0.6, x=164)
    k.tag("TRAUMA PHYSICIAN", 142, 13, INK, SANS, "700", 0.6, x=164)


@tn("Rescue Squad")
def rescue_squad(k):
    k.face = "#f6f7fa"
    k.add(decals(GREY, bl=True, tr=False))
    k.head("TENNESSEE", 33, 30, INK, OLDSERIF, "400", 0.2, x=144)
    year_box(k, "09")
    k.add(circle(40, 78, 24, "#ffffff", stroke=RED, sw=5), circle(40, 78, 24, "none", stroke="#ffffff", sw=1, ),
          rect(34, 62, 12, 32, "#2a9a3a"), rect(24, 72, 32, 12, "#2a9a3a"),
          path("M38 76 C44 66 54 66 58 70 C50 72 46 76 42 82 Z", "#ffffff"))
    k.serial(200, 106, 58, INK, chars="0000", stack="RS", sx=.7)
    k.tag("RESCUE SQUAD", 140, 19, RED, OLDSERIF, "700", 0.4, x=158)


@tn("Retired Female Firefighter")
def retired_female_ff(k):
    k.face = "#f4f6f8"
    k.add(decals(GREY, bl=True))
    k.head("TENNESSEE", 30, 26, RED, SANS, "500", 0.4)
    k.serial(176, 104, 58, RED, chars="000", stack="WR", sx=.7)
    k.tag("RETIRED FEMALE FIREFIGHTER", 136, 12, RED, SANS, "500", 0.2, x=158)


@tn("Tennessee State Guard")
def state_guard(k):
    k.face = "#f6f7fa"
    k.add(decals(GREY, bl=True, tr=False), line(100, 38, 290, 38, RED, 1.4), line(100, 118, 290, 118, RED, 1.4))
    k.head("TENNESSEE", 31, 26, RED, SANS, "900", 0.4, x=158, fit=168)
    k.add(rect(248, 10, 40, 22, "none", rx=3, stroke=INK, sw=1.2), text(268, 27, "2017", 13, INK, "700", SANS))
    k.add(circle(40, 78, 24, RED), circle(40, 78, 17, "#ffffff"), tristar(40, 78, 14, "#ffffff", "#1f3f9a"))
    k.serial(176, 106, 58, INK, chars="0", sx=.7)
    k.over(text(236, 72, "T", 26, INK, "700", SANS, sx=.8), text(236, 102, "S", 26, INK, "700", SANS, sx=.8))
    k.tag("STATE  GUARD", 140, 17, "#1c2a6a", SANS, "900", 1.6, x=164)


@tn("US Coast Guard Auxiliary")
def cg_auxiliary(k):
    k.face = "#f6f7fa"
    k.add(poly([(206, 0), (218, 0), (178, 150), (166, 150)], RED), poly([(224, 0), (300, 0), (300, 150), (184, 150)],
                                                                         "#1f2f9a"),
          decals(GREY, tl=True, tr=False, br=False))
    k.head("TENNESSEE", 30, 22, "#1f2f6a", SANS, "500", 1.4, x=128, fit=150)
    k.add(circle(40, 76, 22, "#ffffff", stroke="#1f2f9a", sw=4), path("M30 66 L50 66 L50 80 C50 88 40 92 40 92 C40 92 "
                                                                       "30 88 30 80 Z", RED, stroke="#1f2f9a", sw=1.4))
    k.serial(128, 104, 54, RED, chars="0000", stack="CG", sx=.62)
    k.tag("COAST GUARD", 124, 11, "#1f2f9a", SANS, "500", 1.4, x=112)
    k.tag("AUXILIARY", 140, 11, "#1f2f9a", SANS, "500", 1.4, x=104)
