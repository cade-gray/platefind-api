"""Pennsylvania's military and veteran plates, and the special fund and
specialty plates not already in pa.py, drawn against PennDOT's plate catalog
(pa.gov/services/dmv/apply-for-specialty-registration-plates). They use
pa.py's two bases: the Liberty Bell base for most veteran and medal plates,
the blue-band base for active-duty and older designs. Medals are drawn from
their ribbon colours and a plain disc, star or cross; service seals are
generic rings, not the services' emblems."""

import math

from kit import OLDSERIF, SANS, SERIF, circle, drawn, ellipse, g, line, path, poly, rect, star, text
import shapes as sh
from pa import BLUEBAND, NAVY, RED, band_base, bell_base, liberty_bell

PA = "Pennsylvania"


def pa(design):
    return drawn(PA, design)


BRONZE = "#b8863a"
GILT = "#d4a83a"
SILVER = "#b8bcc0"


def ribbon(x, y, w, h, stripes):
    """A medal ribbon: stripes are (fraction of width, colour), left to right."""
    out, cx = "", x
    for frac, c in stripes:
        out += rect(round(cx, 2), y, round(w * frac + .3, 2), h, c)
        cx += w * frac
    return out


def sym(*stripes):
    """Mirror a list of (fraction, colour) about the centre."""
    return list(stripes) + list(reversed(stripes[:-1]))


def disc(cx, cy, r, c=BRONZE):
    return circle(cx, cy, r, c) + circle(cx, cy, r * .72, "none", stroke="#6a4a1a", sw=1)


def cross(cx, cy, r, c=BRONZE, edge="#6a4a1a"):
    arm = f"M{-r * .28} {-r} L{r * .28} {-r} L{r * .2} {-r * .28} L{r} {-r * .28} L{r} {r * .28} L{r * .2} {r * .28} " \
          f"L{r * .28} {r} L{-r * .28} {r} L{-r * .2} {r * .28} L{-r} {r * .28} L{-r} {-r * .28} L{-r * .2} {-r * .28} Z"
    return g(path(arm, c, stroke=edge, sw=.8), cx, cy)


def medal(stripes, body="disc", c=BRONZE, x=24, y=44, w=26, h=32, r=15):
    """Ribbon on top, pendant below, as the catalog shows each medal."""
    cx, cy = x + w / 2, y + h + r + 2
    out = ribbon(x, y, w, h, stripes) + line(cx, y + h, cx, y + h + 3, "#6a4a1a", 1.2)
    if body == "disc":
        out += disc(cx, cy, r, c)
    elif body == "star":
        out += star(cx, cy, r * 1.2, c, inner=.45) + star(cx, cy, r * .4, "#f2e2a0", inner=.45)
    elif body == "cross":
        out += cross(cx, cy, r * 1.1, c)
    elif body == "octagon":
        out += poly([(cx + r * math.cos(math.radians(22.5 + i * 45)), cy + r * math.sin(math.radians(22.5 + i * 45)))
                     for i in range(8)], c, stroke="#6a4a1a", sw=.8)
    elif body == "heart":
        out += path(f"M{cx} {cy - r * .4} C{cx - r} {cy - r * 1.2} {cx - r * 1.3} {cy + r * .2} {cx} {cy + r} "
                    f"C{cx + r * 1.3} {cy + r * .2} {cx + r} {cy - r * 1.2} {cx} {cy - r * .4} Z", "#6a2a9a", stroke=c, sw=2)
    return out


def generic_seal(cx, cy, r, ring, field, emblem=""):
    return (circle(cx, cy, r, ring) + circle(cx, cy, r * .8, field) +
            circle(cx, cy, r * .9, "none", stroke="#ffffff", sw=.8) + emblem)


def anchor(cx, cy, s, c):
    return g(line(0, -12, 0, 12, c, 2.4) + line(-7, -7, 7, -7, c, 2) + circle(0, -14, 2.6, "none", stroke=c, sw=1.6) +
             path("M-11 4 C-9 14 9 14 11 4", "none", stroke=c, sw=2.2), cx, cy, s)


def wings(cx, cy, s, c=SILVER, centre=""):
    """Generic badge wings: two swept feathers either side of a centre piece."""
    left = "".join(path(f"M-6 {i * 3 - 6} C-16 {i * 3 - 10} -26 {i * 3 - 8} -34 {i * 3 - 4} C-24 {i * 3 - 2} -14 {i * 3} -6 {i * 3} Z",
                        c, stroke="#7a7e82", sw=.5) for i in range(3))
    right = left.replace("M-", "M").replace(" -", " ").replace("C-", "C")
    return g(left + right + centre, cx, cy, s)


def wreath(cx, cy, w, c=SILVER):
    out = ""
    for side in (-1, 1):
        for i in range(5):
            out += ellipse(cx + side * (w / 2 - i * 2), cy - i * 3, 3, 1.4, c, rotate=side * (40 + i * 10))
    return out


# ------------------------------------------------------------------ special fund and specialty

@pa("Honoring Our Women Veterans")
def women_veterans(k):
    badge = (circle(44, 82, 28, "#ffffff", stroke="#9a9a9a", sw=1.4) + circle(44, 82, 20, "none", stroke="#1f3a8a", sw=1) +
             poly([(30, 70), (58, 70), (62, 78), (56, 100), (32, 100), (26, 78)], "#1f3a8a") +
             "".join(rect(32, 82 + i * 4, 24, 2, RED) for i in range(4)) + star(44, 76, 4, "#ffffff") +
             text(44, 62, "HONORING OUR", 4.2, NAVY, "800", SANS) + text(44, 108, "WOMEN VETERANS", 4, NAVY, "800", SANS))
    bell_base(k, "HONORING OUR WOMEN VETERANS", "WV", badge, tag_size=14)


@pa("Teen Driver")
def teen_driver(k):
    sign = (poly([(16, 52), (80, 52), (48, 104)], "#ffffff", stroke=RED, sw=4) + poly([(26, 58), (70, 58), (48, 94)], RED) +
            text(48, 70, "TEEN DRIVER", 6.4, "#f2d21e", "900", SANS) +
            text(26, 88, "PLEASE BE", 4.4, BLUEBAND, "800", SANS, rotate=60) + text(70, 88, "COURTEOUS", 4.4, BLUEBAND, "800", SANS, rotate=-60))
    band_base(k, "VisitPA.com", "TD", sign)


@pa("Distracted Driving Awareness")
def distracted_driving(k):
    sign = (poly([(16, 52), (80, 52), (48, 108)], RED) + poly([(24, 58), (72, 58), (48, 98)], "#ffffff") +
            rect(26, 52, 44, 10, RED) + text(48, 59.5, "DISTRACTED", 5.4, "#ffffff", "900", SANS) +
            rect(40, 66, 14, 22, "#2a2a2a", rx=2) + rect(42, 69, 10, 15, "#8ab0d8") +
            path("M30 86 C36 80 42 80 46 84", "none", stroke="#3a3a3a", sw=3, cap="round") +
            text(48, 102, "AWARENESS", 4, "#ffffff", "900", SANS, rotate=0))
    band_base(k, "DISTRACTED DRIVING AWARENESS", "DA", sign)
    k.top[-1] = text(150, 136, "DISTRACTED DRIVING AWARENESS", 14, NAVY, "800", SANS, fit=250)


# ------------------------------------------------------------------ Liberty Bell veteran and medal plates

def bell_medal(design, tag, letters, stripes, body="disc", side="right", c=BRONZE, extra="", tag_size=17):
    def draw(k):
        bell_base(k, tag, letters, medal(stripes, body, c) + extra, side=side, tag_size=tag_size)
    return pa(design)(draw)


bell_medal("Korean Defense Service", "KOREAN DEFENSE SERVICE", "KD",
           sym((.12, "#2a8a4a"), (.06, "#f2d21e"), (.06, "#2a8a4a"), (.1, "#ffffff"), (.32, "#2a8a4a")))
bell_medal("Operation Enduring Freedom", "OPERATION ENDURING FREEDOM", "EF",
           sym((.12, "#2a8a4a"), (.08, "#ffffff"), (.08, "#141414"), (.08, RED), (.08, "#ffffff"), (.12, "#2a8a4a")), tag_size=14)
bell_medal("Air Medal", "AIR MEDAL", "AM", sym((.14, "#1f2f7a"), (.1, "#f2a81e"), (.26, "#1f2f7a")), "star", c=BRONZE)
bell_medal("Bronze Star for Valor", "BRONZE STAR FOR VALOR", "BV",
           sym((.08, "#ffffff"), (.36, RED), (.12, "#1f2f7a")), "star", tag_size=15)
bell_medal("Operation Inherent Resolve", "OPERATION INHERENT RESOLVE", "IR",
           sym((.12, "#2a3a8a"), (.08, "#ffffff"), (.2, "#f28a1e"), (.2, "#c8b898")), side="left", tag_size=14)
bell_medal("Vietnam War Veteran", "VIETNAM WAR VETERAN", "VW",
           sym((.08, "#2a8a4a"), (.2, "#f2d21e"), (.06, "#2a8a4a"), (.05, "#f2d21e"), (.04, RED), (.04, "#f2d21e")), side="left")
bell_medal("Expeditionary Forces", "EXPEDITIONARY FORCES VETERAN", "EF",
           sym((.06, "#2a6ac8"), (.06, "#ffffff"), (.06, RED), (.06, "#f2d21e"), (.08, "#2a8a4a"), (.36, "#5ab8e8")),
           side="left", tag_size=14)
bell_medal("Global War on Terrorism", "GWOT EXPEDITIONARY MEDAL", "GW",
           sym((.1, "#2a3a8a"), (.08, "#f2c230"), (.08, "#ffffff"), (.08, RED), (.08, "#ffffff"), (.16, "#5ab8e8")), tag_size=15)
bell_medal("Operation Iraqi Freedom", "OPERATION IRAQI FREEDOM", "IF",
           sym((.1, "#c8a878"), (.06, "#2a8a4a"), (.06, "#ffffff"), (.06, "#141414"), (.06, "#ffffff"), (.06, RED), (.2, "#c8a878")),
           tag_size=15)
bell_medal("Navy Cross", "NAVY CROSS", "NC", sym((.42, "#1f2f6a"), (.16, "#ffffff")), "cross")
bell_medal("Silver Star", "SILVER STAR", "SI",
           sym((.1, "#1f2f7a"), (.06, "#ffffff"), (.08, "#1f2f7a"), (.06, "#ffffff"), (.08, RED), (.24, "#ffffff")), "star", c=GILT)
bell_medal("Distinguished Service Cross", "DISTINGUISHED SERVICE CROSS", "SC",
           sym((.08, RED), (.04, "#ffffff"), (.76, "#1f3a8a")), "cross", tag_size=14)
bell_medal("Combat Action Medal", "COMBAT ACTION MEDAL", "CO",
           [(1 / 7, c) for c in (RED, "#f2c230", RED, "#f2c230", RED, "#f2c230", RED)], "disc", c=SILVER)
bell_medal("Distinguished Flying Cross", "DISTINGUISHED FLYING CROSS", "FC",
           sym((.08, "#ffffff"), (.12, "#1f2f7a"), (.24, "#ffffff"), (.12, RED)), "cross", tag_size=14)
bell_medal("Air Force Cross", "AIR FORCE CROSS", "AC",
           sym((.1, "#ffffff"), (.08, RED), (.08, "#ffffff"), (.48, "#7ab0e0")), "cross", c="#4a8a5a")


@pa("Airborne Unit")
def airborne(k):
    chute = (path("M30 52 C30 38 58 38 58 52 Z", SILVER, stroke="#6a6e72", sw=.8) +
             path("M32 52 L44 62 M44 52 L44 62 M56 52 L44 62", "none", stroke="#6a6e72", sw=.8))
    pic = (wings(44, 64, .9, centre=chute.replace("M30", "M-14").replace("C30", "C-14").replace(" 58 ", " 14 ")) + chute +
           wings(44, 102, .9, centre=rect(-6, -6, 12, 10, SILVER)))
    bell_base(k, "U.S. MILITARY AIRBORNE UNITS", "MA", pic, tag_size=14)


@pa("Woman Veteran")
def woman_veteran(k):
    pic = (star(42, 74, 22, "#1f3a8a", inner=.45) + "".join(path(f"M{22 + i * 4} {66 + i * 6} L{64 + i * 2} {60 + i * 6}", "none",
                                                                  stroke=RED if i % 2 == 0 else "#ffffff", sw=3) for i in range(4)) +
           rect(22, 98, 42, 14, "#1f3a8a") + text(43, 104, "WOMAN", 5.6, "#ffffff", "800", SANS) +
           text(43, 110.5, "VETERAN", 5.6, "#ffffff", "800", SANS))
    bell_base(k, "WOMAN VETERAN", "WV", pic, side="left")


@pa("Veteran")
def veteran(k):
    flag = ("".join(path(f"M18 {56 + i * 6} C30 {52 + i * 6} 44 {60 + i * 6} 66 {54 + i * 6} L66 {57 + i * 6} "
                         f"C44 {63 + i * 6} 30 {55 + i * 6} 18 {59 + i * 6} Z", RED if i % 2 == 0 else "#ffffff") for i in range(7)) +
            path("M18 56 C24 54 30 55 38 57 L38 74 C30 72 24 71 18 73 Z", "#1f3a8a") + line(17, 50, 17, 118, "#8a7a5a", 1.6))
    bell_base(k, "VETERAN", "US", flag)


@pa("U.S. Air Force Veteran")
def af_veteran(k):
    bell_base(k, "U.S. AIR FORCE VETERAN", "AF",
              generic_seal(44, 82, 28, "#c8a440", "#1f3a8a", star(44, 82, 12, "#ffffff") + circle(44, 82, 4, "#c8a440")), tag_size=15)


@pa("U.S. Navy Veteran")
def navy_veteran(k):
    bell_base(k, "U.S. NAVY VETERAN", "NA", generic_seal(44, 82, 28, "#c8a440", "#1f2f5a", anchor(44, 82, 1, "#e8e8e8")))


@pa("U.S. Army Veteran")
def army_veteran(k):
    pic = (rect(16, 54, 56, 56, "#141414") + rect(19, 57, 50, 50, "none", stroke="#c8a440", sw=1.4) + star(44, 78, 17, "#ffffff",
                                                                                                         stroke="#c8a440", sw=1.2) +
           rect(19, 98, 50, 9, "#141414") + text(44, 105, "U.S.ARMY", 7, "#ffffff", "800", SANS))
    bell_base(k, "U.S. ARMY VETERAN", "AR", pic)


@pa("Merchant Marine")
def merchant_marine(k):
    pic = (rect(16, 54, 56, 56, "#1f3a8a") + circle(44, 82, 24, "#c8a440") + circle(44, 82, 20, RED) +
           path("M36 74 L52 74 L52 86 C52 92 48 95 44 97 C40 95 36 92 36 86 Z", "#ffffff") +
           "".join(rect(37 + i * 3.2, 80, 1.8, 12 - abs(i - 2) * 1.4, RED) for i in range(5)) + rect(36, 74, 16, 6, "#1f3a8a") +
           anchor(44, 82, .5, "#c8a440"))
    bell_base(k, "U.S. MERCHANT MARINE", "MM", pic)


def badge_on_wreath(centre, cx=44, cy=84):
    return (path(f"M{cx - 28} {cy - 4} C{cx - 24} {cy + 12} {cx + 24} {cy + 12} {cx + 28} {cy - 4}", "none", stroke=SILVER, sw=5) +
            wreath(cx, cy + 6, 54) + rect(cx - 30, cy - 14, 60, 12, SILVER, rx=2) + centre)


@pa("Combat Action Ribbon")
def combat_action_ribbon(k):
    bar = ribbon(10, 78, 54, 14, sym((.08, RED), (.04, "#ffffff"), (.06, "#1f3a8a"), (.24, "#f2c230"), (.16, "#1f3a8a")))
    bell_base(k, "COMBAT ACTION RIBBON", "CO", bar)


@pa("Combat Action Badge")
def cab(k):
    centre = (line(16, 77, 72, 77, "#7a7e82", 2) + circle(44, 80, 6, "#8a8e92") + poly([(38, 77), (44, 64), (50, 77)], "#9aa0a4"))
    bell_base(k, "COMBAT ACTION BADGE", "CO", badge_on_wreath(centre))


@pa("Combat Medical Badge")
def cmb(k):
    centre = (rect(18, 72, 52, 6, SILVER) + cross(44, 78, 9, "#e8e8e8", "#7a7e82") +
              path("M30 70 L58 86 M58 70 L30 86", "none", stroke="#8a8e92", sw=2))
    bell_base(k, "COMBAT MEDICAL BADGE", "CO", badge_on_wreath(centre))


@pa("Borinqueneers Congressional Gold Medal")
def borinqueneers(k):
    pic = (circle(44, 80, 26, "#c8962a") + circle(44, 80, 22, "#d8a83a", stroke="#8a6a1a", sw=1) +
           circle(44, 72, 7, "#a8782a") + path("M32 98 C34 86 54 86 56 98 Z", "#a8782a") +
           path("M36 66 L52 66 L50 62 L38 62 Z", "#8a6a1a"))
    bell_base(k, "BORINQUENEERS CONGRESSIONAL GOLD MEDAL", "", pic, side="left", serial="B0000", tag_size=8)


# ------------------------------------------------------------------ blue-band veteran and active-duty plates

def band_medal(design, tag, letters, stripes, body="disc", side="right", c=BRONZE, serial="0000"):
    def draw(k):
        band_base(k, tag, letters, medal(stripes, body, c, x=32, y=44, w=26, h=28, r=14), side=side, serial=serial)
    return pa(design)(draw)


band_medal("Bronze Star", "BRONZE STAR", "BZ", sym((.06, "#ffffff"), (.38, RED), (.12, "#1f2f7a")), "star")
band_medal("Persian Gulf War Veteran", "PERSIAN GULF WAR VETERAN", "PG",
           sym((.08, "#c8a878"), (.06, "#141414"), (.06, "#ffffff"), (.06, "#2a8a4a"), (.06, "#ffffff"), (.06, RED),
               (.24, "#c8a878")), side="left")
band_medal("Legion of Merit", "LEGION OF MERIT", "LM", sym((.08, "#ffffff"), (.84, "#8a2a4a")), "cross", c="#ffffff", serial="1000")
band_medal("Soldiers Medal", "SOLDIER'S MEDAL", "SM",
           sym((.12, "#1f3a8a"), (.1, "#ffffff"), (.06, RED), (.06, "#ffffff"), (.06, RED), (.06, "#ffffff"), (.08, RED)), "octagon",
           serial="1000")


@pa("Afghanistan and Iraq Veteran")
def afghan_iraq(k):
    a = medal(sym((.12, "#2a8a4a"), (.08, "#ffffff"), (.08, "#141414"), (.08, RED), (.08, "#ffffff"), (.12, "#2a8a4a")),
              x=14, y=48, w=20, h=24, r=10)
    b = medal(sym((.1, "#c8a878"), (.06, "#2a8a4a"), (.06, "#ffffff"), (.06, "#141414"), (.06, "#ffffff"), (.06, RED),
                  (.2, "#c8a878")), x=40, y=48, w=20, h=24, r=10)
    band_base(k, "AFGHANISTAN AND IRAQ VETERAN", "IA", a + b, side="right")
    k.top[-1] = text(150, 136, "AFGHANISTAN AND IRAQ VETERAN", 13, NAVY, "800", SANS, fit=250)


def cg_seal(cx=46, cy=80):
    return (circle(cx, cy, 26, "#ffffff", stroke="#2a7ab8", sw=1.6) + circle(cx, cy, 20, "none", stroke="#2a7ab8", sw=.8) +
            anchor(cx, cy, .9, "#2a7ab8") + anchor(cx, cy, .9, "#2a7ab8").replace("translate", "rotate(90) translate", 0) +
            path(f"M{cx - 8} {cy - 6} L{cx + 8} {cy - 6} L{cx + 8} {cy + 4} C{cx + 8} {cy + 9} {cx} {cy + 12} {cx} {cy + 12} "
                 f"C{cx} {cy + 12} {cx - 8} {cy + 9} {cx - 8} {cy + 4} Z", "#ffffff", stroke="#2a7ab8", sw=1) +
            "".join(rect(cx - 7 + i * 3, cy - 1, 1.6, 9, RED) for i in range(5)))


@pa("U.S. Coast Guard")
def coast_guard(k):
    band_base(k, "U.S. COAST GUARD", "AD", cg_seal(), side="right", serial="8000")


@pa("U.S. Coast Guard Veteran")
def coast_guard_vet(k):
    band_base(k, "U.S. COAST GUARD VETERAN", "CG", cg_seal(), side="right")
    k.top[-1] = text(150, 136, "U.S. COAST GUARD VETERAN", 15, NAVY, "800", SANS, fit=250)


@pa("Veterans of an Allied Foreign Country")
def allied(k):
    pic = (rect(16, 52, 60, 52, "#ffffff", stroke="#2a3a8a", sw=1) + rect(16, 52, 60, 10, "#2a3a8a") +
           "".join(star(22 + i * 8, 57, 2.6, "#ffffff") for i in range(7)) +
           text(46, 76, "VETERANS", 11, "#c8a03a", "900", SANS, stroke="#2a3a8a", sw=.5) + rect(16, 80, 60, 10, "#2a3a8a") +
           text(46, 87.5, "OF AN ALLIED", 6, "#ffffff", "800", SANS) + text(46, 99, "FOREIGN COUNTRY", 6, "#2a3a8a", "800", SANS))
    band_base(k, "VETERANS OF AN ALLIED FOREIGN COUNTRY", "VA", pic, side="right")
    k.top[-1] = text(150, 136, "VETERANS OF AN ALLIED FOREIGN COUNTRY", 11, NAVY, "800", SANS, fit=250)


@pa("U.S. Navy")
def navy(k):
    band_base(k, "U.S. NAVY", "AD", generic_seal(46, 80, 26, "#c8a440", "#1f2f5a", anchor(46, 80, 1, "#e8e8e8")), side="right",
              serial="2000")


@pa("U.S. Army")
def army(k):
    pic = (rect(18, 52, 56, 56, "#141414") + rect(21, 55, 50, 50, "none", stroke="#c8a440", sw=1.4) +
           star(46, 76, 17, "#ffffff", stroke="#c8a440", sw=1.2) + text(46, 104, "U.S.ARMY", 7, "#ffffff", "800", SANS))
    band_base(k, "U.S. ARMY", "AD", pic, side="right")


@pa("U.S. Air Force")
def air_force(k):
    # generic swept wings and a star, not the Air Force symbol
    pic = (path("M46 64 L76 56 L70 66 L56 70 L66 74 L50 80 Z", "#1f3a8a") +
           path("M46 64 L16 56 L22 66 L36 70 L26 74 L42 80 Z", "#1f3a8a") + star(46, 88, 12, "#1f3a8a"))
    band_base(k, "U.S. AIR FORCE", "AD", pic, side="right", serial="4000")


@pa("U.S. Marine Corps")
def marine_corps(k):
    pic = (circle(46, 80, 26, RED) + circle(46, 80, 20, "#f2d27a") + circle(46, 84, 10, "none", stroke="#8a6a1a", sw=2) +
           line(46, 68, 46, 100, "#2a2a2a", 2.4) + path("M38 96 C42 102 50 102 54 96", "none", stroke="#2a2a2a", sw=2) +
           path("M34 70 C40 64 44 66 46 70 C48 66 52 64 58 70", "none", stroke="#8a6a1a", sw=2.4))
    band_base(k, "U.S. MARINE CORPS", "AD", pic, side="right", serial="6000")


@pa("Pennsylvania National Guard")
def national_guard(k):
    pic = (circle(46, 80, 26, RED) + circle(46, 80, 18, "#ffffff") + circle(46, 72, 4, "#141414") +
           path("M42 76 L50 76 L52 94 L40 94 Z", "#141414") + line(54, 66, 50, 96, "#141414", 1.6) +
           text(46, 62, "NATIONAL GUARD", 4.4, "#ffffff", "900", SANS))
    band_base(k, "PA NATIONAL GUARD", "AD", pic, side="right", serial="9000")


@pa("Blue Star Family")
def blue_star(k):
    band_base(k, "BLUE STAR FAMILY", "BL", rect(22, 50, 34, 56, "#ffffff", stroke=RED, sw=5) + star(39, 78, 9, "#1f3a8a"))


@pa("Presidential Service Badge")
def presidential(k):
    pic = (circle(46, 80, 26, GILT) + circle(46, 80, 20, "#1f2f6a") + "".join(
        line(46 + 20 * math.cos(math.radians(a)), 80 + 20 * math.sin(math.radians(a)), 46 + 26 * math.cos(math.radians(a)),
             80 + 26 * math.sin(math.radians(a)), "#8a6a1a", 1) for a in range(0, 360, 12)) +
           g(sh.eagle_head("#c8a440", "#f2e2a0", "#c8a440"), 32, 66, .44) + "".join(
               star(46 + 15 * math.cos(math.radians(a)), 80 + 15 * math.sin(math.radians(a)), 1.6, "#ffffff") for a in range(0, 360, 30)))
    band_base(k, "PRESIDENTIAL SERVICE BADGE", "PB", pic, side="right")
    k.top[-1] = text(150, 136, "PRESIDENTIAL SERVICE BADGE", 14, NAVY, "800", SANS, fit=250)


@pa("Combat Infantryman Badge")
def cib(k):
    pic = (rect(16, 70, 60, 10, "#5ab0e0") + line(18, 75, 74, 75, SILVER, 2.4) + rect(56, 72, 14, 4, "#8a8e92") +
           path("M18 84 C30 96 62 96 74 84", "none", stroke=SILVER, sw=4) + wreath(46, 90, 54))
    band_base(k, "COMBAT INFANTRYMAN BADGE", "CO", pic, side="right", serial="2000")
    k.top[-1] = text(150, 136, "COMBAT INFANTRYMAN BADGE", 14, NAVY, "800", SANS, fit=250)


@pa("Ex-Prisoner of War")
def pow_plate(k):
    k.face = "#ffffff"
    k.add(rect(0, 0, 300, 40, "#1f2a7a"), rect(0, 112, 300, 38, "#f2c230"), rect(4, 4, 292, 142, "none", rx=12, stroke="#1f2a7a", sw=4),
          medal(sym((.12, "#141414"), (.08, "#ffffff"), (.08, "#2a3a8a"), (.08, "#ffffff"), (.08, RED)), x=130, y=46, w=20, h=26, r=10))
    k.head("PENNSYLVANIA", 30, 22, "#ffffff", SANS, "600", 1)
    k.serial(66, 108, 76, "#1f2a7a", chars="POW", sx=.56, weight="800")
    k.serial(208, 108, 76, "#1f2a7a", chars="00", sx=.56, weight="800")
    for i, ch in enumerate("SAMPLE"):
        k.over(text(276, 52 + i * 10, ch, 9, "#1f2a7a", "800", SANS))
    k.tag("PRISONER OF WAR", 138, 20, "#1f2a7a", SANS, "800", 0.6)


# ------------------------------------------------------------------ the white plates (WWII, Korea, Pearl Harbor) and Medal of Honor

def white_plate(k, top, bottom="PENNSYLVANIA", border=RED):
    k.face = "#ffffff"
    k.add(rect(5, 5, 290, 140, "none", rx=12, stroke=border, sw=2.4), rect(14, 116, 36, 16, "#f2f2f2"))
    k.add(text(150, 26, top, 16, RED, "500", SANS, ls=.6, fit=200))
    k.tag(bottom, 138, 20, RED, SANS, "500", 1.4)
    for i, ch in enumerate("SAMPLE"):
        k.over(text(278, 46 + i * 10, ch, 9, "#3a4aa8", "800", SANS))


@pa("World War II")
def wwii(k):
    white_plate(k, "WWII VETERAN")
    globe = (circle(44, 76, 18, "none", stroke="#2a3a8a", sw=2) + ellipse(44, 76, 8, 18, "none") +
             path("M28 70 L60 70 M28 82 L60 82 M44 58 L44 94", "none", stroke="#2a3a8a", sw=1.2) +
             path("M18 64 C26 54 34 52 40 60 M70 88 C62 98 54 100 48 92", "none", stroke="#2a3a8a", sw=3))
    k.add(globe)
    for i, ch in enumerate("WW"):
        k.over(text(98, 74 + i * 36, ch, 40, "#3a4aa8", "800", SANS, sx=.85))
    k.serial(190, 112, 84, "#3a4aa8", chars="0000", sx=.46, weight="800")


@pa("Korean War Veteran")
def korean_war(k):
    white_plate(k, "Korean    War    Veteran")
    k.add(path("M30 52 C36 50 42 54 40 62 C46 66 44 74 40 78 C36 84 34 88 30 92 C26 88 24 80 26 72 C22 66 24 56 30 52 Z",
               "#ffffff", stroke="#2a3a8a", sw=1.6),
          text(42, 104, "NO LONGER", 6, "#2a3a8a", "800", SANS), text(42, 112, "FORGOTTEN", 6, "#2a3a8a", "800", SANS))
    for i, ch in enumerate("KV"):
        k.over(text(98, 74 + i * 36, ch, 40, "#3a4aa8", "800", SANS, sx=.85))
    k.serial(190, 112, 84, "#3a4aa8", chars="0000", sx=.46, weight="800")


@pa("Pearl Harbor Survivor")
def pearl_harbor(k):
    white_plate(k, "DECEMBER 7, 1941", border="#3a4aa8")
    for i, w in enumerate(("PEARL", "HARBOR", "SURVIVOR")):
        k.add(text(40, 66 + i * 12, w, 9, "#3a4aa8", "800", SANS))
    for i, ch in enumerate("PH"):
        k.over(text(98, 74 + i * 36, ch, 40, "#3a4aa8", "800", SANS, sx=.85))
    k.over(text(118, 96, "S", 24, "#3a4aa8", "800", SANS))
    k.serial(196, 112, 84, "#3a4aa8", chars="000", sx=.5, weight="800")


@pa("Medal of Honor")
def medal_of_honor(k):
    k.face = "#5a88cc"
    k.add(rect(5, 5, 290, 140, "none", rx=12, stroke="#ffffff", sw=2.4))
    for i in range(13):
        a = math.radians(-90 + i * 360 / 13)
        k.add(star(150 + 26 * math.cos(a), 78 + 26 * math.sin(a), 4, "#ffffff"))
    k.add(rect(140, 56, 20, 8, "#2a5aa8"), star(150, 82, 13, GILT, inner=.5), circle(150, 82, 4.4, "#8a6a1a"))
    k.head("PENNSYLVANIA", 26, 16, "#ffffff", SANS, "700", 2)
    k.add(circle(86, 22, 2, "#ffffff"), circle(214, 22, 2, "#ffffff"), circle(98, 136, 2, "#ffffff"), circle(202, 136, 2, "#ffffff"))
    k.serial(74, 108, 66, "#ffffff", chars="SAM", sx=.5, weight="800")
    k.serial(228, 108, 66, "#ffffff", chars="PLE", sx=.5, weight="800")
    k.tag("MEDAL OF HONOR", 140, 14, "#ffffff", SANS, "700", 2)


_ = (OLDSERIF, SERIF, liberty_bell)
