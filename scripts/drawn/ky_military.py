"""Kentucky's Military License Plates, in the KYTC list's order, and the
existing Disabled Veteran row. Frame is in `ky.py`.

Two shared bases: most plates print a flag swoosh down the left edge (blue
canton with white stars at the top left, red and white stripes curving out
along the bottom) with KENTUCKY in red; the Army unit plates print a blue
band of stars across the top with KENTUCKY in white and a red band at the
bottom carrying the unit's name. Medals, insignia and seals are drawn as
generic shapes in their colours: a striped ribbon and a plain pendant, a
ring seal, a shield."""

import math

from kit import OLDSERIF, SANS, SERIF, circle, ellipse, g, line, path, poly, rect, star, text
import shapes as sh
from ky import INK, frame, ky, num, seal, shield, tag

RED = "#d8203a"
FLAGBLUE = "#1f3a8a"
VALOR = "#1f45a0"
GOLD = "#c9a23a"
BRONZE = "#b08a4a"


# ------------------------------------------------------------------ bases

def flag_base(k, head=RED):
    """White face with the flag swoosh down the left edge."""
    clip = k.id("flag")
    edge = "M0 0 L84 0 C60 14 44 30 36 52 C30 72 30 98 46 118 C60 134 82 144 104 150 L0 150 Z"
    k.defs.append(f'<clipPath id="{clip}"><path d="{edge}"/></clipPath>')
    stripes = "".join(rect(0, 64 + i * 13, 120, 6.5, RED) for i in range(7))
    k.add(f'<g clip-path="url(#{clip})">{rect(0, 0, 120, 150, "#ffffff")}{stripes}'
          f'{path("M0 0 L84 0 C64 12 50 26 42 44 L0 64 Z", FLAGBLUE)}</g>',
          path("M84 0 C60 14 44 30 36 52", "none", stroke="#ffffff", sw=3))
    for x, y in ((10, 10), (26, 10), (42, 10), (58, 8), (10, 26), (26, 26), (10, 42), (24, 44)):
        k.add(star(x, y, 5.4, "#ffffff"))
    frame(k, "#ffffff", head)


def unit_base(k, unit, size=8.6):
    """Blue star band at the top, red band with the unit's name at the bottom."""
    k.face = "#ffffff"
    k.add(rect(0, 0, 300, 40, FLAGBLUE), rect(6, 118, 288, 24, RED, rx=4))
    for x in (12, 30, 48, 238, 256, 274, 290):
        k.add(star(x, 12 + (x % 3) * 8, 4.4, "#ffffff"))
    frame(k, k.face, "#ffffff", holes="dot")
    lines = unit if isinstance(unit, tuple) else (unit,)
    for i, body in enumerate(lines):
        k.over(text(150, 130 + i * 8 - (len(lines) - 1) * 4, body, size, "#ffffff", "700", SERIF))


def label(k, body, size=8.4, x=160, y=131, fill=INK, family=SANS, weight="700", ls=.8):
    k.over(text(x, y, body, size, fill, weight, family, ls=ls))


def valor_bar(k, x=160, y=124):
    k.over(rect(x - 48, y - 4, 96, 13, VALOR), text(x, y + 6.6, "VALOR", 11, "#ffffff", "700", SERIF, ls=1.6))


def red_bar(k, body, x=160, y=124):
    k.over(rect(x - 52, y - 4, 104, 13, RED), text(x, y + 5.8, body, 7.2, "#ffffff", "700", SANS, ls=.6))


def medal(x, y, stripes, pendant="star", metal=GOLD, s=1.0):
    """A medal on its ribbon: ribbon 26 wide at (x, y) top-left, pendant below."""
    w = 26 * s
    h = 30 * s
    bw = w / len(stripes)
    out = "".join(rect(x + i * bw, y, bw + .2, h, c) for i, c in enumerate(stripes))
    out += path(f"M{x} {y + h} L{x + w / 2} {y + h + 6 * s} L{x + w} {y + h}", "#ffffff", .0)
    cx, cy = x + w / 2, y + h + 18 * s
    r = 15 * s
    out += line(cx, y + h, cx, cy - r + 2, metal, 2 * s)
    if pendant == "star":
        out += star(cx, cy, r, metal, .45, stroke="#6a5418", sw=.8) + star(cx, cy, r * .4, "#f6e6a8")
    elif pendant == "cross":
        out += (path(f"M{cx - r * .3} {cy - r} L{cx + r * .3} {cy - r} L{cx + r * .3} {cy - r * .3} L{cx + r} {cy - r * .3} L{cx + r} {cy + r * .3} "
                     f"L{cx + r * .3} {cy + r * .3} L{cx + r * .3} {cy + r} L{cx - r * .3} {cy + r} L{cx - r * .3} {cy + r * .3} L{cx - r} {cy + r * .3} "
                     f"L{cx - r} {cy - r * .3} L{cx - r * .3} {cy - r * .3} Z", metal, stroke="#5a4418", sw=.8) + circle(cx, cy, r * .3, "#2a6a3a"))
    elif pendant == "flycross":
        for a in (0, 90, 180, 270):
            out += g(path(f"M0 0 L{-r * .35} {-r} L{r * .35} {-r} Z", metal, stroke="#6a5418", sw=.6), cx, cy, 1, rotate=a)
        out += circle(cx, cy, r * .32, metal, stroke="#6a5418", sw=.6)
    elif pendant == "disc":
        out += circle(cx, cy, r, metal, stroke="#6a5418", sw=.8) + circle(cx, cy, r * .62, "none", stroke="#6a5418", sw=.8)
    elif pendant == "compass":
        for a in range(0, 360, 30):
            out += g(path(f"M0 0 L{-r * .2} {-r} L{r * .2} {-r} Z", metal), cx, cy, 1, rotate=a)
        out += circle(cx, cy, r * .4, "#2a4a8a")
    elif pendant == "legion":
        out += star(cx, cy, r, "#ffffff", .55, stroke="#7a1a2a", sw=1.6) + circle(cx, cy, r * .42, "#1f3a8a") + \
            "".join(star(cx + r * .2 * math.cos(a), cy + r * .2 * math.sin(a), 1.4 * s, "#ffffff") for a in (0, 2, 4))
    elif pendant == "navycross":
        out += (path(f"M{cx} {cy - r} L{cx + r * .28} {cy - r * .28} L{cx + r} {cy} L{cx + r * .28} {cy + r * .28} L{cx} {cy + r} "
                     f"L{cx - r * .28} {cy + r * .28} L{cx - r} {cy} L{cx - r * .28} {cy - r * .28} Z", BRONZE, stroke="#5a4418", sw=.8))
    return out


def gold_star(k, body):
    flag_base(k)
    k.add(star(34, 88, 34, GOLD, .42, stroke="#141414", sw=2.6))
    num(k, INK, 190, 92)
    red_bar(k, body)


# ------------------------------------------------------------------ plates

@ky("101st Airborne Division (Air Assault)")
def airborne_101(k):
    unit_base(k, ("101st Airborne Division", "(Air Assault)"))
    k.add(rect(10, 34, 52, 12, "#141414", rx=3), text(36, 43, "AIRBORNE", 8.4, "#f2c230", "900", SANS),
          shield(10, 48, 52, 62, "#141414", "#141414", 1), g(sh.eagle_head("#141414", "#ffffff", "#f2c230"), 12, 54, .78))
    num(k, INK, 186, 92)


@ky("160th Special Operations Aviation Regiment")
def soar_160(k):
    unit_base(k, ("160th Special Operations", "Aviation Regiment"))
    k.add(shield(16, 36, 56, 62, "#1f3a7a", "#9aa0a8", 2.4), path("M30 76 C34 60 50 50 62 52 C54 58 50 66 48 78 Z", "#ffffff"),
          circle(58, 46, 7, "#f2d23a"), circle(61, 44, 6, "#1f3a7a"),
          path("M8 98 C26 106 62 106 80 98 L82 106 C62 114 26 114 6 106 Z", "#c8ccd0"), text(44, 108, "NIGHT STALKERS", 6, "#1f3a7a", "800", SANS))
    num(k, INK, 186, 92)


@ky("5th Special Forces Group (Airborne)")
def sfg_5(k):
    unit_base(k, "5th Special Forces Group (Airborne)", 8)
    k.add(shield(18, 38, 50, 72, "#141414", "#ffffff", 1.6), path("M22 44 L62 44 L40 96 Z", "#f2c230"),
          "".join(line(24 + i * 8, 44, 40 + i * 2, 90, "#d8202a", 2) for i in range(5)), circle(42, 68, 6, "#ffffff"))
    num(k, INK, 186, 92)


@ky("Aerial Achievement Medal")
def aerial_achievement(k):
    flag_base(k)
    k.add(medal(18, 18, ("#f2c230", "#5aa0d8", "#f2c230", "#5aa0d8", "#f2c230"), "compass", BRONZE, 1.3))
    num(k, INK, 196, 92)
    label(k, "AERIAL ACHIEVEMENT MEDAL")


@ky("Air Force Academy")
def af_academy(k):
    flag_base(k)
    k.add(circle(42, 74, 32, "#ffffff"), "".join(star(42 + 30 * math.cos(math.radians(a)), 74 + 30 * math.sin(math.radians(a)), 2.2, "none", stroke="#8a8a8a", sw=.5)
                                               for a in range(0, 360, 20)),
          shield(28, 64, 28, 30, "#1f3a8a", "#141414", 1), rect(28, 64, 28, 8, "#ffffff"),
          path("M24 54 C32 48 52 48 60 54 L42 62 Z", "#6a4a2a"), ellipse(42, 98, 18, 5, "#f2e8c0", ))
    num(k, INK, 196, 92)
    label(k, "U.S. AIR FORCE ACADEMY")


@ky("Air Force Cross")
def af_cross(k):
    flag_base(k)
    k.add(medal(18, 18, ("#d8202a", "#ffffff", "#6aa8e0", "#6aa8e0", "#6aa8e0", "#ffffff", "#d8202a"), "cross", GOLD, 1.3))
    num(k, INK, 196, 90)
    valor_bar(k)


@ky("Air Force Veteran")
def af_veteran(k):
    flag_base(k)
    k.add(seal(42, 78, 30, "#1f3a8a", "#ffffff", inner=circle(42, 78, 20, "#1f3a8a") + star(42, 80, 9, "#ffffff"), dots="#f2c230"),
          circle(42, 78, 30, "none", stroke="#f2c230", sw=2))
    num(k, INK, 196, 92)
    label(k, "VETERAN")


@ky("Air Medal")
def air_medal(k):
    flag_base(k)
    k.add(medal(18, 18, ("#1f3a8a", "#f2a52a", "#1f3a8a", "#f2a52a", "#1f3a8a"), "compass", GOLD, 1.3))
    num(k, INK, 196, 92)
    label(k, "AIR MEDAL")


@ky("Army Cadet Command")
def cadet_command(k):
    unit_base(k, "U.S. Army Cadet Command")
    k.add(rect(12, 34, 52, 82, "#141414", rx=3), rect(15, 46, 46, 58, "#f2c230"), path("M15 46 L61 104 M61 46 L15 104", "none", stroke="#141414", sw=4),
          text(38, 43, "LEADERSHIP", 7, "#f2c230", "900", SANS), text(38, 113, "EXCELLENCE", 7, "#f2c230", "900", SANS))
    num(k, INK, 186, 92)


@ky("Army Combat Action Badge")
def combat_action(k):
    flag_base(k)
    k.add(path("M10 92 C20 104 60 104 72 92 C60 112 20 112 10 92 Z", "#9aa0a6"), rect(14, 70, 56, 18, "#c8ccd0", stroke="#5a5a5a", sw=.8),
          path("M18 78 L52 74 L66 78 L52 82 Z", "#6a6a6a"), "".join(line(16 + i * 6, 102, 18 + i * 6, 94, "#6a6a6a", 1) for i in range(10)))
    num(k, INK, 196, 92)
    label(k, "ARMY COMBAT ACTION")


@ky("Army Combat Infantry Badge")
def combat_infantry(k):
    flag_base(k)
    k.add(path("M8 92 C20 104 66 104 78 92 C66 112 20 112 8 92 Z", "#9aa0a6"), rect(8, 72, 72, 10, "#4a9ad8", stroke="#9aa0a6", sw=1.4),
          path("M12 77 L66 77 L74 75", "none", stroke="#e8e8e8", sw=1.4))
    num(k, INK, 196, 92)
    label(k, "ARMY COMBAT INFANTRYMAN")


@ky("Army Cross - Distinguished Service Cross")
def army_cross(k):
    flag_base(k)
    k.add(medal(18, 18, ("#d8202a", "#ffffff", "#2a5ab8", "#2a5ab8", "#2a5ab8", "#ffffff", "#d8202a"), "cross", BRONZE, 1.3))
    num(k, INK, 196, 90)
    valor_bar(k)


@ky("Army Human Resources Command")
def hrc(k):
    unit_base(k, ("U.S. Army Human", "Resources Command"))
    k.add(poly([(42, 34), (74, 58), (64, 104), (20, 104), (10, 58)], "#141414"), poly([(42, 40), (68, 60), (60, 100), (24, 100), (16, 60)], "#9aa0a8"),
          path("M38 52 C44 52 46 58 44 62 L48 74 L46 98 L40 98 L38 82 L34 98 L28 98 L30 74 L32 62 C30 58 32 52 38 52 Z", "#141414"))
    num(k, INK, 186, 92)


@ky("Army Recruiting Command")
def recruiting(k):
    unit_base(k, "U.S. Army Recruiting Command")
    k.add(circle(44, 80, 30, "#d8202a"), circle(44, 82, 22, "#1f3a8a"), "".join(star(44 + 17 * math.cos(math.radians(a)), 82 + 17 * math.sin(math.radians(a)), 2.4, "#ffffff")
                                                                                 for a in range(0, 360, 30)),
          path("M38 74 C38 70 50 70 50 74 L52 92 L36 92 Z", "#ffffff"),
          path("M14 58 C26 40 62 40 74 58 L66 64 C56 52 32 52 22 64 Z", "#d8202a"), text(44, 56, "RECRUITING", 6.6, "#ffffff", "800", SANS))
    num(k, INK, 186, 92)


@ky("Army V Corps")
def v_corps(k):
    unit_base(k, "U.S. Army V Corps")
    k.add(circle(40, 76, 32, "#e8e8e8", stroke="#5a5a5a", sw=1.2), poly([(40, 52), (62, 66), (56, 92), (24, 92), (18, 66)], "#1f3a8a", stroke="#ffffff", sw=1.6),
          star(40, 74, 10, "#ffffff"), text(40, 104, "IT WILL BE DONE", 5.4, "#1f3a8a", "800", SANS, style="italic"))
    num(k, INK, 186, 92)


@ky("Army Veteran")
def army_veteran(k):
    flag_base(k)
    k.add(seal(44, 70, 30, "#c9a23a", "#ffffff", inner=circle(44, 70, 20, "#ffffff") + shield(34, 58, 20, 22, "#1f3a8a", "#c9a23a", 1),
               dots="#1f3a8a"), text(44, 50, "DEPT. OF THE ARMY", 3.6, "#1f3a8a", "800", SANS))
    num(k, INK, 196, 92)
    label(k, "VETERAN", y=124)


@ky("Bronze Star Medal")
def bronze_star(k):
    flag_base(k)
    k.add(medal(18, 18, ("#d8202a", "#d8202a", "#ffffff", "#1f3a8a", "#ffffff", "#d8202a", "#d8202a"), "star", BRONZE, 1.3))
    num(k, INK, 196, 90)


@ky("Civil Air Patrol")
def civil_air_patrol(k):
    frame(k, "#b4e2f8", "#1f3a6a")
    k.add(seal(40, 76, 30, "#ffffff", "#ffffff", inner=shield(28, 62, 24, 28, "#1f3a8a", "#ffffff", 1) + poly([(40, 68), (48, 84), (32, 84)], "#d8202a"),
               dots="#1f3a6a"), circle(40, 76, 30, "none", stroke="#1f3a6a", sw=1.4), circle(40, 76, 22, "none", stroke="#1f3a6a", sw=.8))
    num(k, "#1f3a6a", 180)
    tag(k, "CIVIL AIR PATROL", "#1f3a6a", 13, SANS, "800", y=137)


@ky("Coast Guard Academy")
def cg_academy(k):
    flag_base(k)
    k.add(seal(40, 74, 30, "#1f3a8a", "#ffffff", inner=circle(40, 74, 20, "#ffffff") + shield(30, 62, 20, 22, "#1f3a8a", "#c9a23a", 1),
               dots="#f2c230"), circle(40, 74, 30, "none", stroke="#c9a23a", sw=1.6))
    num(k, INK, 196, 92)
    label(k, "U.S. COAST GUARD ACADEMY", y=124)


@ky("Coast Guard Veteran")
def cg_veteran(k):
    flag_base(k)
    for sx in (1, -1):
        k.add(g(path("M0 0 L0 24 M-8 22 C-6 30 6 30 8 22 M-6 4 L6 4", "none", stroke="#141414", sw=2.2) + circle(0, -3, 3, "none", stroke="#141414", sw=1.6),
                44 + sx * 20, 60, 1, rotate=sx * 35))
    k.add(circle(44, 76, 20, "#ffffff", stroke="#141414", sw=1.6), shield(36, 66, 16, 18, "#ffffff", "#141414", .8),
          "".join(rect(37 + i * 2.6, 72, 1.3, 10, "#d8202a") for i in range(6)), rect(36, 66, 16, 6, "#1f3a8a"))
    num(k, INK, 196, 92)
    label(k, "VETERAN", y=124)


@ky("Congressional Medal of Honor")
def medal_of_honor(k):
    frame(k, "#ffffff", INK, x=166)
    k.add(path("M0 0 L18 0 L36 28 L54 0 L72 0 L46 44 L26 44 Z", "#5ab4e8"), rect(24, 38, 24, 16, "#4aa4dc"),
          "".join(star(28 + (i % 3) * 8, 42 + (i // 3) * 6, 1.6, "#ffffff") for i in range(6)),
          rect(30, 56, 12, 8, GOLD), star(36, 92, 24, "#3a8a6a", .5, stroke=GOLD, sw=2.4), circle(36, 92, 7, GOLD))
    num(k, INK, 186, 92)
    tag(k, "Medal of Honor", INK, 13, OLDSERIF, "700", y=139, x=150, style="italic")


@ky("Distinguished Flying Cross")
def dfc(k):
    flag_base(k)
    k.add(medal(18, 18, ("#d8202a", "#ffffff", "#1f3a8a", "#1f3a8a", "#ffffff", "#1f3a8a", "#1f3a8a", "#ffffff", "#d8202a"), "flycross", GOLD, 1.3))
    num(k, INK, 196, 90)
    label(k, "DISTINGUISHED FLYING CROSS", 8)


@ky("Former Prisoner of War")
def former_pow(k):
    frame(k, "#ffffff", RED)
    k.add(path("M14 36 L70 36 L70 60 C70 80 56 92 42 100 C28 92 14 80 14 60 Z", "none", stroke="#5ab4e8", sw=3),
          line(42, 40, 42, 92, "#5ab4e8", 3), line(24, 50, 60, 50, "#5ab4e8", 2.4),
          text(22, 48, "A", 8, "#5ab4e8", "900", SANS), text(62, 48, "X", 8, "#5ab4e8", "900", SANS),
          text(30, 72, "P", 8, "#5ab4e8", "900", SANS), text(54, 72, "W", 8, "#5ab4e8", "900", SANS),
          path("M10 92 C24 108 60 108 74 92", "none", stroke="#5ab4e8", sw=.1),
          text(42, 114, "NON SOLUM ARMIS", 6.4, "#5ab4e8", "700", SANS))
    num(k, RED, 186)
    tag(k, "FORMER P.O.W.", RED, 15, SERIF, "400", y=138, x=150)


@ky("Gold Star Daughters")
def gs_daughters(k):
    gold_star(k, "GOLD STAR DAUGHTER")


@ky("Gold Star Fathers")
def gs_fathers(k):
    gold_star(k, "GOLD STAR FATHER")


@ky("Gold Star Mothers")
def gs_mothers(k):
    gold_star(k, "GOLD STAR MOTHER")


@ky("Gold Star Siblings")
def gs_siblings(k):
    gold_star(k, "GOLD STAR SIBLING")


@ky("Gold Star Sons")
def gs_sons(k):
    gold_star(k, "GOLD STAR SON")


@ky("Gold Star Spouses")
def gs_spouses(k):
    gold_star(k, "GOLD STAR SPOUSE")


@ky("Legion of Merit Medal")
def legion_merit(k):
    flag_base(k)
    k.add(medal(18, 18, ("#ffffff", "#8a1a3a", "#8a1a3a", "#8a1a3a", "#8a1a3a", "#ffffff"), "legion", GOLD, 1.3),
          path("M22 96 C30 106 50 106 58 96", "none", stroke="#2a7a3a", sw=3))
    num(k, INK, 196, 90)
    label(k, "LEGION OF MERIT MEDAL", 9.4, family=SERIF, weight="400", ls=1.4, y=133)


@ky("Marine Veteran")
def marine_veteran(k):
    flag_base(k)
    k.add(circle(40, 80, 32, "#c8a23a"), circle(40, 80, 29, "#141414"), circle(40, 80, 20, "#d8202a"),
          circle(40, 80, 10, "#c8a23a"), path("M26 76 L54 70 L52 74 L28 80 Z", "#c8a23a"), line(40, 62, 40, 98, "#c8a23a", 2),
          text(40, 58, "UNITED STATES", 4.2, "#ffffff", "800", SERIF), text(40, 107, "MARINE CORPS", 4.2, "#ffffff", "800", SERIF))
    num(k, INK, 196, 92)
    label(k, "VETERAN")


@ky("Merchant Marine Academy")
def merchant_marine(k):
    flag_base(k)
    k.add(seal(42, 76, 30, "#1f3a8a", "#ffffff", inner=circle(42, 76, 20, "#ffffff") + shield(32, 64, 20, 22, "#ffffff", "#c9a23a", 1.2) +
               "".join(rect(33 + i * 3, 70, 1.5, 12, "#d8202a") for i in range(6)) + rect(32, 64, 20, 6, "#1f3a8a"),
               dots="#ffffff"), text(42, 102, "1943", 4, "#1f3a8a", "800", SANS))
    num(k, INK, 196, 92)
    label(k, "U.S. MERCHANT MARINE ACADEMY", 8, y=124)


@ky("Military Academy")
def military_academy(k):
    flag_base(k)
    k.add(shield(26, 58, 34, 40, "#ffffff", "#c9a23a", 1.6), "".join(rect(28 + i * 4.4, 72, 2.2, 22, "#d8202a") for i in range(7)),
          rect(26, 58, 34, 14, "#1f3a8a"), path("M28 70 C30 62 40 60 46 64 L52 70 Z", "#c9a23a"),
          path("M14 50 C26 34 46 32 66 46 L58 54 C46 44 30 46 22 56 Z", "#2a3a2a"), path("M60 40 C70 44 76 52 74 60 L64 54 Z", "#d8202a"))
    num(k, INK, 196, 92)
    label(k, "U.S. MILITARY ACADEMY", y=124)


@ky("National Guard")
def national_guard(k):
    frame(k, "#ffffff", RED)
    for a in range(100, 440, 22):
        r = math.radians(a)
        k.add(star(46 + 32 * math.cos(r), 72 + 32 * math.sin(r), 3.2, "#1f3a8a"))
    k.add(path("M40 50 C36 50 36 58 40 60 L36 66 L34 90 L38 90 L40 116 L44 116 L46 92 L50 116 L54 116 L52 90 L54 66 L48 60 C52 58 52 50 46 50 Z", "#2a4a6a"),
          circle(43, 46, 4, "#c88a5a"), rect(36, 40, 14, 4, "#141414"), line(60, 50, 54, 118, "#5a3a1a", 1.8),
          path("M18 60 L30 40 L34 44 Z M66 60 L76 40 L72 62 Z", "#3a6ad8"), line(70, 120, 260, 120, "#141414", 1.4))
    num(k, "#1f3a8a", 186)
    tag(k, "NATIONAL GUARD", "#1f3a8a", 14, SANS, "800", y=138)


@ky("Naval Academy")
def naval_academy(k):
    flag_base(k)
    k.add(circle(42, 78, 26, "#c9a23a"), circle(42, 78, 22, "#ffffff"), shield(30, 64, 24, 30, "#1f3a8a", "#c9a23a", 1.2),
          path("M42 30 L42 50 M34 36 L42 30 L50 36", "none", stroke="#c9a23a", sw=2), rect(34, 72, 16, 8, "#ffffff"))
    num(k, INK, 196, 92)
    label(k, "U.S. NAVAL ACADEMY", y=124)


@ky("Navy Cross")
def navy_cross(k):
    flag_base(k)
    k.add(medal(18, 18, ("#1f2a5a", "#1f2a5a", "#1f2a5a", "#ffffff", "#1f2a5a", "#1f2a5a", "#1f2a5a"), "navycross", BRONZE, 1.3))
    num(k, INK, 196, 90)
    valor_bar(k)


@ky("Navy Veteran")
def navy_veteran(k):
    flag_base(k)
    k.add(circle(40, 82, 30, "#1f3a8a"), circle(40, 82, 22, "#ffffff"), "".join(star(40 + 26 * math.cos(math.radians(a)), 82 + 26 * math.sin(math.radians(a)), 1.8, "#ffffff")
                                                                                for a in range(200, 340, 20)),
          path("M28 74 C34 68 46 68 52 74 L40 80 Z", "#1f3a8a"), shield(34, 78, 12, 14, "#ffffff", "#1f3a8a", .8),
          text(40, 64, "UNITED STATES", 4, "#ffffff", "800", SERIF), text(40, 108, "NAVY", 5, "#ffffff", "800", SERIF, ls=2))
    num(k, INK, 196, 92)
    label(k, "VETERAN")


@ky("Pearl Harbor Survivor")
def pearl_harbor(k):
    frame(k, "#ffffff", RED)
    k.add(text(48, 58, "PEARL", 15, RED, "400", SERIF), text(48, 80, "HARBOR", 15, RED, "400", SERIF), text(48, 102, "SURVIVOR", 15, RED, "400", SERIF))
    num(k, RED, 196)


@ky("Purple Heart")
def purple_heart(k):
    frame(k, "#ffffff", "#6a2a9a")
    k.add(path("M26 30 L54 30 L54 52 L26 52 Z", "#6a2a9a"), rect(26, 30, 3, 22, "#ffffff"), rect(51, 30, 3, 22, "#ffffff"),
          path("M40 56 C30 50 18 56 20 70 C22 84 34 94 40 102 C46 94 58 84 60 70 C62 56 50 50 40 56 Z", GOLD),
          path("M40 62 C32 58 25 62 26 72 C28 82 35 88 40 94 C45 88 52 82 54 72 C55 62 48 58 40 62 Z", "#7a3aa8"),
          path("M36 68 C38 64 44 66 44 72 L42 84 L36 84 Z", GOLD))
    num(k, "#6a2a9a", 186)
    tag(k, "COMBAT WOUNDED", "#6a2a9a", 13, SANS, "900", y=137)


@ky("Silver Star Medal")
def silver_star(k):
    flag_base(k)
    k.add(medal(18, 18, ("#1f3a8a", "#ffffff", "#1f3a8a", "#ffffff", "#d8202a", "#ffffff", "#1f3a8a", "#ffffff", "#1f3a8a"), "star", GOLD, 1.3))
    num(k, INK, 196, 90)
    valor_bar(k)


@ky("Space Force")
def space_force(k):
    flag_base(k)
    k.add(circle(42, 78, 32, "#1f2a4a"), circle(42, 78, 24, "#14203a", stroke="#c8ccd0", sw=.8),
          path("M42 58 L54 92 L42 84 L30 92 Z", "#e8e8e8"), ellipse(42, 80, 22, 6, "none"),
          path("M20 84 C30 74 54 74 64 84", "none", stroke="#c8ccd0", sw=.8))
    num(k, INK, 196, 92)
    label(k, "VETERAN")


@ky("Woman Veteran")
def woman_veteran(k):
    k.face = k.lin([(0, "#dfe6f0"), (1, "#f2f2f4")])
    k.add(path("M150 120 L150 70 C150 50 200 40 220 40 C240 40 290 50 290 70 L290 120 Z", "#c8ccd4", .7), rect(196, 30, 48, 20, "#c8ccd4", .7),
          ellipse(220, 30, 18, 14, "#c8ccd4", .7), "".join(rect(160 + i * 12, 80, 5, 40, "#e8eaee", .8) for i in range(11)))
    clip = k.id("flag")
    k.defs.append(f'<clipPath id="{clip}"><path d="M0 0 L90 0 L60 150 L0 150 Z"/></clipPath>')
    k.add(f'<g clip-path="url(#{clip})">' + "".join(rect(0, 30 + i * 12, 90, 6, RED) for i in range(10)) + rect(0, 0, 90, 30, FLAGBLUE) + "</g>",
          "".join(star(8 + i * 13, 10 + (i % 2) * 10, 4, "#ffffff") for i in range(7)),
          path("M40 150 C34 130 34 110 44 100 C34 94 30 80 36 66 C38 54 46 48 56 48 L72 44 L80 50 L60 54 C64 60 66 68 64 76 "
               "C70 82 76 96 76 110 L84 150 Z", "#141414"), path("M30 54 C40 40 70 38 86 46 L80 50 L36 56 Z", "#141414"))
    for a in range(0, 360, 72):
        r = math.radians(a)
        k.add(ellipse(22 + 7 * math.cos(r), 124 + 7 * math.sin(r), 6, 4.6, "#7a5ac8", rotate=a))
    k.add(circle(22, 124, 3, "#f2c230"), rect(4, 132, 292, 14, "#1a2a5a"),
          g(path("M0 6 L4 0 L20 2 L30 0 L40 6 L44 14 L30 16 L0 16 Z", "#6a5ac8"), 256, 12, 1),
          text(278, 22, "She", 5, "#3aa84a", "700", SANS), text(278, 28, "Served", 5, "#3aa84a", "700", SANS))
    frame(k, k.face, "#6a5ac8", holes=None, stroke="#ffffff", sw=.6)
    k.over(circle(62, 139, 2.6, "#ffffff"), circle(238, 139, 2.6, "#ffffff"))
    num(k, "#1a2a5a", 196, 96)
    tag(k, "★ WOMAN VETERAN ★", "#ffffff", 11.5, SANS, "800", y=143)


@ky("Disabled Veteran")
def disabled_veteran(k):
    flag_base(k, INK)
    k.add(circle(40, 48, 6, "#1f3a8a"), path("M34 58 L40 58 L42 78 L58 78 L66 98 L60 100 L54 86 L38 86 Z", "#1f3a8a"),
          path("M30 70 C18 76 18 100 34 106 C46 110 56 100 56 92", "none", stroke="#1f3a8a", sw=4))
    num(k, INK, 196, 92)
    tag(k, "DISABLED VETERAN", INK, 13, SANS, "900", y=136, x=160)
