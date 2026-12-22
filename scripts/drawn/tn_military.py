"""Tennessee's military, veteran and emergency-service plates, drawn against
the Department of Revenue's plate gallery (tn.gov/revenue/title-and-
registration/license-plates/available-license-plates/military-and-memorial/
and .../emergency-and-safety/). The serial dies, decal boxes and lettering
helpers are shared with `tn.py`.

Tennessee has printed these in four generations, and each is one helper here:

- `medal_bar`: the 2021 veteran plates: orange italic "Tennessee", the medal
  on its ribbon at the left and the war in white on a blue bar.
- `seal_plate`: the 2023 plates: red serif TENNESSEE, an emblem at the left
  and the plate's name in red along the bottom.
- `era_flag`: the 2014-2019 "era" plates: red italic "Tennessee", two stacked
  letters, a waving flag between the pairs of digits and a navy name box.
- `award`: older medal plates with the medal beside the serial.

Medals are drawn as their ribbon colours and the general shape of each
pendant (a cross, a star, a compass rose, a disc); badges and seals are
generic shapes in their colours; no emblem is traced and people are anonymous
figures."""

import math

from kit import (CONDENSED, OLDSERIF, SANS, SCRIPT, SLAB, circle, ellipse, g, line, path, poly, rect, star, text)
from tn import boxes, dies, ln, sm, stk, tn

RED = "#d8202a"
ORANGE = "#e2581e"
BLUE = "#1a6fb5"
NAVY = "#1c1f5a"
INK = "#141414"
GOLD = "#c9a23a"
BRONZE = "#b0783a"
SILVER = "#b8bcc2"
GREY = "#9aa3ad"
LEAF = "#3a7a3a"


# ------------------------------------------------------------------ pieces

def perm(k, fill=INK):
    k.add(rect(256, 7, 32, 24, "none", rx=5, stroke=fill, sw=.9), text(272, 24, "PERM", 10.5, fill, "500", SANS))


def year(k, yy="15", fill=INK):
    k.add(rect(256, 7, 32, 24, "none", rx=5, stroke=fill, sw=.9), text(272, 26.5, yy, 20, fill, "400", SANS))


def flag(x, y, w=52, h=30, wave=3.0, pole=True):
    """A U.S. flag waving out to the right from a pole at its left edge."""
    def yy(px, py):
        return py + wave * math.sin((px - x) / w * math.pi * 1.6)
    out = ""
    for i in range(13):
        t0, t1 = y + i * h / 13, y + (i + 1) * h / 13
        pts = [(x + j * w / 12, yy(x + j * w / 12, t0)) for j in range(13)] + [(x + j * w / 12, yy(x + j * w / 12, t1)) for j in range(12, -1, -1)]
        out += poly(pts, RED if i % 2 == 0 else "#ffffff")
    cw, ch = w * .42, h * 7 / 13
    pts = [(x + j * cw / 6, yy(x + j * cw / 6, y)) for j in range(7)] + [(x + j * cw / 6, yy(x + j * cw / 6, y + ch)) for j in range(6, -1, -1)]
    out += poly(pts, "#1f3a8a")
    for r_ in range(4):
        for c in range(5 - r_ % 2):
            px = x + 2.2 + c * cw / 5 + (r_ % 2) * cw / 10
            out += circle(px, yy(px, y + 2.2 + r_ * ch / 4.2), .75, "#ffffff")
    if pole:
        out += line(x - 1, y - 3, x - 1, y + h + 18, "#8a8a8a", 1.8)
    return out


def wreath(cx, cy, r, fill=LEAF, a0=200, a1=340, n=9, size=3.6):
    """Two sprays of leaves round the lower part of a circle, meeting at the bottom."""
    out = ""
    for side in (-1, 1):
        for i in range(n):
            a = math.radians(90 + side * (12 + i * (a1 - a0) / 2 / n))
            x, y = cx + r * math.cos(a), cy + r * math.sin(a)
            out += ellipse(x, y, size, size * .45, fill, rotate=math.degrees(a) + 90 + side * 30)
    return out


# ------------------------------------------------------------------ medals

def _cross(metal, dk, rounded=False):
    out = ""
    for a in range(4):
        arm = "M-3.4 -4L-8 -15Q0 -19 8 -15L3.4 -4Z" if rounded else "M-3.4 -4L-8.6 -15.4L0 -13.6L8.6 -15.4L3.4 -4Z"
        out += f'<g transform="rotate({a * 90})">' + path(arm, metal, stroke=dk, sw=.7) + path("M0 -5V-13", "none", stroke=dk, sw=.5) + "</g>"
    return out


def pendant(kind, metal=BRONZE):
    """The medal itself, centred on (0, 0), about 32 across."""
    dk = {BRONZE: "#6a4218", GOLD: "#7a5a14", SILVER: "#6a6e74"}.get(metal, "#5a4a2a")
    if kind == "disc":
        return (circle(0, 0, 13.5, metal, stroke=dk, sw=1) + circle(0, 0, 10.6, "none", stroke=dk, sw=.6) +
                path("M-6 4C-4 -2 -2 -6 0 -8C2 -6 4 -2 6 4L3 2L0 6L-3 2Z", dk, .75) + path("M-5 -6C-6 -9 -3 -10 -2 -8", "none", stroke="#f2d8a0", sw=.8))
    if kind == "cross":
        return _cross(metal, dk) + circle(0, 0, 5.6, metal, stroke=dk, sw=.8) + wreath(0, 0, 5.4, "#3a6a3a", n=5, size=1.6) + star(0, -.6, 2.4, dk)
    if kind == "navycross":
        return _cross(metal, dk, True) + circle(0, 0, 5.2, metal, stroke=dk, sw=.8) + path("M-3 1H3L2 3H-2Z", dk) + line(0, -3, 0, 1, dk, .8)
    if kind == "flycross":
        rays = "".join(line(0, 0, 15 * math.cos(math.radians(a)), 15 * math.sin(math.radians(a)), metal, .9) for a in range(0, 360, 15))
        prop = "".join(ellipse(6 * math.cos(math.radians(a)), 6 * math.sin(math.radians(a)), 6.6, 1.6, dk, rotate=a) for a in (45, 135, 225, 315))
        return rays + rect(-10.6, -10.6, 21.2, 21.2, "none", stroke=dk, sw=.6) + _cross(metal, dk) + prop + circle(0, 0, 2.2, dk)
    if kind == "compass":
        return (star(0, 0, 15, metal, .38, points=16, stroke=dk, sw=.5) + star(0, 0, 15, "none", .6, rot=-90, points=4, stroke=dk, sw=.5) +
                circle(0, 0, 5.6, metal, stroke=dk, sw=.7) + path("M-5 0L-1 -1L0 -4L1 -1L5 0L1 1L0 3L-1 1Z", dk))
    if kind == "star":
        return (star(0, 0, 15, metal, .44, stroke=dk, sw=.8) + star(0, 0, 15, "none", .44, stroke="#f6e0b0", sw=.3) +
                wreath(0, 0, 5.4, dk, n=4, size=1.4) + star(0, 0, 3.6, "#f2f2f2", .44))
    if kind == "legion":
        arms = ""
        for i in range(5):
            a = math.radians(-90 + i * 72)
            for d in (-1, 1):
                b = a + d * math.radians(14)
                arms += poly([(0, 0), (15.6 * math.cos(b), 15.6 * math.sin(b)), (11 * math.cos(a), 11 * math.sin(a))], "#ffffff", stroke="#8a1a2a", sw=.8)
        return (wreath(0, 0, 10, LEAF, n=7, size=2.6) + arms + star(0, 0, 9, "#a8202e", .6) + circle(0, 0, 4.4, "#1f3f9a", stroke=GOLD, sw=.8) +
                "".join(circle(2.4 * math.cos(math.radians(a)), 2.4 * math.sin(math.radians(a)), .45, "#ffffff") for a in range(0, 360, 30)))
    raise ValueError(kind)


def medal(x, y, stripes, kind="disc", metal=BRONZE, s=1.0):
    """A medal hung from a draped ribbon; the ribbon's top-left is (x, y), 26 wide at s=1."""
    w, h, d = 26, 24, 6
    c = w / 2
    out = ""
    n = len(stripes)
    for i, col in enumerate(stripes):
        a, b = i * w / n, (i + 1) * w / n
        def yb(px):
            return h + d * (1 - abs(px - c) / c)
        pts = [(a, 0), (b, 0), (b, yb(b))] + ([(c, h + d)] if a < c < b else []) + [(a, yb(a))]
        out += poly(pts, col)
    out += path(f"M0 0H{w}V{h}L{c} {h + d}L0 {h}Z", "none", stroke="#6a6a6a", sw=.5)
    out += circle(c, h + d + 2.4, 2.2, "none", stroke="#8a7a4a", sw=1.1)
    out += g(pendant(kind, metal), c, h + d + 18)
    return g(out, x, y, s)


# ------------------------------------------------------------------ 2021 veteran plates

def medal_bar(k, tag, ribbon, kind="disc", metal=BRONZE, size=15):
    k.face = "#ffffff"
    k.add(boxes(GREY), ln(84, 216, 33, "Tennessee", 30, ORANGE, SANS, "800", style="italic"), medal(16, 40, ribbon, kind, metal, 1.15))
    dies(k, "00000", 116, 30, 46, 56, 24)
    k.over(rect(66, 115, 168, 24, BLUE), ln(74, 226, 133, tag, size, "#ffffff", CONDENSED, "700"))


@tn("Bosnia Veteran")
def bosnia_veteran(k):
    medal_bar(k, "BOSNIA VETERAN", ["#1f3f9a", "#ffffff", "#1f3f9a", "#1f3f9a", "#ffffff", "#1f3f9a"])


@tn("Desert Storm Veteran")
def desert_storm_veteran(k):
    medal_bar(k, "DESERT STORM VETERAN", ["#c8a86a", INK, "#2a6a3a", "#ffffff", RED, "#ffffff", "#2a6a3a", INK, "#c8a86a"])


@tn("Korean War Veteran")
def korean_war_veteran(k):
    medal_bar(k, "KOREAN WAR VETERAN", ["#3a9ad8", "#3a9ad8", "#ffffff", "#3a9ad8", "#3a9ad8"], metal=GOLD)


@tn("Operation Enduring Freedom")
def oef(k):
    medal_bar(k, "OPERATION ENDURING FREEDOM", ["#2a6a3a", INK, "#ffffff", RED, "#ffffff", INK, "#2a6a3a"], size=13)


@tn("Operation Inherent Resolve")
def oir(k):
    medal_bar(k, "OPERATION INHERENT RESOLVE", ["#1f4f9a", "#e8b030", "#ffffff", "#e8b030", "#1f4f9a"], size=13)


IRAQ = ["#2a7a3a", "#ffffff", INK, "#e8c840", "#e8c840", INK, "#ffffff", RED]


@tn("Operation Iraqi Freedom")
def oif(k):
    medal_bar(k, "OPERATION IRAQI FREEDOM", IRAQ, size=14)


@tn("Operation New Dawn")
def ond(k):
    medal_bar(k, "OPERATION NEW DAWN", IRAQ)


@tn("Somalia Veteran")
def somalia_veteran(k):
    medal_bar(k, "SOMALIA VETERAN", ["#1f3f8a", "#e8c840", INK, "#2a7a3a", RED, "#ffffff", "#1f3f8a"], metal=GOLD)


@tn("Vietnam War Veteran")
def vietnam_veteran(k):
    medal_bar(k, "VIETNAM VETERAN", ["#2a7a3a", "#f0c830", RED, "#f0c830", RED, "#f0c830", RED, "#f0c830", "#2a7a3a"])


# ------------------------------------------------------------------ 2023 seal plates

def seal_plate(k, tag, emblem, head_fill=RED, tag_fill=RED, size=15, head_family=OLDSERIF, head_weight="400"):
    k.face = "#ffffff"
    k.add(boxes(GREY), emblem, ln(78, 222, 33, "TENNESSEE", 28, head_fill, head_family, head_weight))
    dies(k, "00000", 118, 30, 46, 56, 24)
    w = min(164, len(tag) * size * .62)
    k.over(ln(154 - w / 2, 154 + w / 2, 138, tag, size, tag_fill, SANS, "700"))


def seal(cx, cy, r, ring, field, mark="#ffffff", dots=None, rim="#5a5a5a"):
    """A generic seal: a coloured ring lettered with dots, a field and a star."""
    out = circle(cx, cy, r, ring, stroke=rim, sw=.9) + circle(cx, cy, r * .66, field, stroke=rim, sw=.6)
    if dots:
        out += "".join(circle(cx + r * .83 * math.cos(math.radians(a)), cy + r * .83 * math.sin(math.radians(a)), .8, dots)
                       for a in range(-200, 30, 9))
    return out + star(cx, cy, r * .42, mark)


def badge_wreath(cx, cy, w, fill=SILVER, edge="#6a6e74"):
    """The oak wreath that cups the bottom of a combat badge, w wide."""
    out = path(f"M{cx - w / 2} {cy - 6}C{cx - w / 2 + 4} {cy + 10} {cx + w / 2 - 4} {cy + 10} {cx + w / 2} {cy - 6}", "none", stroke=edge, sw=3.4)
    for i in range(9):
        t = (i + .5) / 9
        x = cx - w / 2 + w * t
        y = cy - 6 + 16 * t * (1 - t) * 3 / 1.4
        out += ellipse(x, y, 3.6, 1.8, fill, rotate=(t - .5) * 80 + (20 if i % 2 else -20))
    return out


@tn("Coast Guard Commendation Medal")
def cg_commendation(k):
    seal_plate(k, "COAST GUARD COMMENDATION MEDAL",
               medal(14, 40, ["#1f6a3a", "#ffffff", "#1f6a3a", "#1f6a3a", "#1f6a3a", "#ffffff", "#1f6a3a"], "disc", BRONZE, 1.15), size=11.5)


@tn("Coast Guard Medal")
def cg_medal(k):
    seal_plate(k, "COAST GUARD MEDAL",
               medal(14, 40, [RED, "#ffffff", "#3a9ad8", "#ffffff", "#3a9ad8", "#ffffff", RED], "disc", GOLD, 1.15))


@tn("Combat Action Badge")
def combat_action(k):
    bad = (badge_wreath(40, 78, 54) + path("M14 70H66V64H14Z", SILVER, stroke="#6a6e74", sw=.7) +
           path("M40 46L42 50V74H38V50Z", "#dfe2e6", stroke="#6a6e74", sw=.6) + rect(34, 74, 12, 2.4, "#6a6e74") +
           ellipse(40, 80, 5, 6.4, SILVER) + path("M36 76H44", "none", stroke="#6a6e74", sw=1))
    seal_plate(k, "COMBAT ACTION BADGE", bad)


@tn("Combat Infantry Badge")
def combat_infantry(k):
    bad = (badge_wreath(40, 80, 56) + rect(12, 62, 56, 11, "#4a8ad0", rx=1, stroke="#6a6e74", sw=.8) +
           path("M14 67.6H58L62 66.4H66V68.8H62L58 69.6H14Z", "#dfe2e6", stroke="#6a6e74", sw=.4) + rect(30, 66, 6, 5, "#dfe2e6"))
    seal_plate(k, "COMBAT INFANTRY BADGE", bad)


@tn("Combat Medical Badge")
def combat_medical(k):
    bad = (badge_wreath(40, 82, 50) + rect(16, 70, 48, 5, SILVER, rx=1, stroke="#6a6e74", sw=.6) +
           rect(16, 66, 3, 13, "#6a6e74") + rect(61, 66, 3, 13, "#6a6e74") +
           path("M35 52H45V60H53V70H45V78H35V70H27V60H35Z", "#dfe2e6", stroke="#6a6e74", sw=.8) + line(40, 50, 40, 82, "#6a6e74", 1.2) +
           path("M36 56C44 60 36 64 44 68C36 72 44 74 40 78", "none", stroke="#6a6e74", sw=1))
    seal_plate(k, "COMBAT MEDICAL BADGE", bad)


def _eagle(c="#7a5a14", s=1.0):
    """A spread eagle seen from the front, centred on (0, 0), about 40x28 at s=1."""
    wing = sm([(-2, -4), (-8, -10), (-16, -14), (-20, -12, 1), (-17, -6), (-20, -4, 1), (-15, 0), (-17, 3, 1), (-10, 4), (-3, 4)])
    body = path(sm([(-3, -6), (0, -11), (3, -6), (4, 4), (6, 12, 1), (0, 9), (-6, 12, 1), (-4, 4)]), c)
    return g(path(wing, c) + f'<g transform="scale(-1 1)">{path(wing, c)}</g>' + body + circle(0, -11, 2.4, c), 0, 0, s)


@tn("Presidential Service Badge")
def presidential_badge(k):
    k.face = "#ffffff"
    k.add(boxes(GREY), ln(78, 222, 33, "TENNESSEE", 28, RED, OLDSERIF, "400"),
          circle(38, 74, 20, "#1f2f7a", stroke=GOLD, sw=3), "".join(circle(38 + 17 * math.cos(math.radians(a)), 74 + 17 * math.sin(math.radians(a)), .9, "#f2f2f2")
                                                                   for a in range(0, 360, 20)),
          g(_eagle(GOLD), 38, 76, .8))
    dies(k, "00000", 118, 30, 44, 52, 23)
    k.over(ln(110, 210, 124, "PRESIDENTIAL", 12, RED, SANS, "800"), ln(108, 212, 138, "SERVICE BADGE", 12, RED, SANS, "800"))


def caduceus(cx, top, c=INK, s=1.0):
    """A winged staff with two snakes winding up it, centred on cx, about 44x64 at s=1."""
    out = line(0, 4, 0, 64, c, 2.4) + circle(0, 3, 2.6, c)
    for d in (-1, 1):
        out += path(sm([(d * 2, 8), (d * 10, 4), (d * 20, 2), (d * 22, 5, 1), (d * 14, 9), (d * 20, 10, 1), (d * 11, 13), (d * 15, 15, 1), (d * 3, 14)]), c)
        pts = " ".join(f"{d * 7 * math.sin(i * .5):.1f} {18 + i * 2.3:.1f}" for i in range(19))
        out += path("M" + pts, "none", stroke=c, sw=1.8, cap="round")
    out += circle(-4, 18, 1.8, c) + circle(4, 18, 1.8, c)
    return g(out, cx, top, s)


@tn("Physician")
def physician(k):
    seal_plate(k, "PHYSICIAN", caduceus(36, 42, "#3a3a3a", 1.0), head_fill=INK, tag_fill=INK, size=17, head_weight="700")


@tn("Retired Firefighter")
def retired_firefighter(k):
    seal_plate(k, "RETIRED FIREFIGHTER", "", size=12)


def branch(k, emblem):
    seal_plate(k, "VOLUNTEER STATE", emblem, size=15)


@tn("United States Air Force")
def usaf(k):
    wing = "M0 0L-30 -14L-24 -4L-34 -8L-22 4L-30 2L-14 10Z"
    branch(k, g(path(wing, "#1f4aa8") + f'<g transform="scale(-1 1)">{path(wing, "#1f4aa8")}</g>' + star(0, -2, 9, "#1f4aa8") +
                star(0, -2, 4, "#ffffff"), 38, 72) + ln(14, 62, 98, "U.S. AIR FORCE", 7, "#1f4aa8", SANS, "800"))


@tn("United States Army")
def usa(k):
    branch(k, seal(38, 74, 24, "#ead8a8", "#f6ecd0", mark="#c8a050", dots="#7a5a2a", rim="#8a6a3a"))


@tn("United States Coast Guard")
def uscg(k):
    branch(k, seal(38, 74, 24, "#f2e8b0", "#ffffff", mark="#1f3f8a", dots="#7a6a2a", rim="#8a7a3a"))


@tn("United States Marine Corps")
def usmc(k):
    branch(k, seal(38, 74, 24, "#e8c020", "#c8202a", mark="#e8c020", dots="#141414", rim="#7a6010"))


@tn("United States Marine Corps League")
def usmc_league(k):
    branch(k, seal(38, 74, 24, "#ffffff", "#e0602a", mark="#c8a050", dots="#141414", rim=INK))


@tn("United States Navy")
def usn(k):
    branch(k, seal(38, 74, 24, "#1f3f8a", "#ffffff", mark="#c8a030", dots="#e8c840", rim="#c8a030"))


@tn("United States Reserve Forces")
def reserve(k):
    branch(k, seal(38, 74, 24, "#ffffff", "#ffffff", mark="#8a6a4a", dots=INK, rim=INK))


@tn("United States Space Force")
def ussf(k):
    branch(k, seal(38, 74, 24, "#1a2a5a", "#2a3a7a", mark="#ffffff", dots="#c8c8d8", rim="#8a8aa8"))


@tn("U.S. Army Ranger")
def army_ranger(k):
    tab = (path("M10 74C22 62 54 62 66 74L62 84C52 74 24 74 14 84Z", INK) + path("M13 74C24 65 52 65 63 74L60 81C50 72 26 72 16 81Z", "#e8b830"))
    k.face = "#ffffff"
    k.add(boxes(GREY), tab, ln(78, 222, 34, "TENNESSEE", 28, INK, OLDSERIF, "700"), text(38, 76, "RANGER", 7.4, INK, "800", SANS))
    dies(k, "00000", 118, 30, 46, 56, 24)
    k.over(ln(88, 232, 138, "U.S. ARMY RANGER", 16, INK, OLDSERIF, "700"))


# ------------------------------------------------------------------ era flag plates

def era_flag(k, two, tag, veteran=False, box=NAVY, size=11):
    k.face = "#f4f5f8"
    k.add(boxes(GREY, "tl bl br"), ln(94, 206, 32, "Tennessee", 27, RED, SANS, "800", style="italic"))
    year(k)
    stk(k, two, 34, 42, 66, 17)
    dies(k, "00", 76, 32, 42, 66, 26)
    k.add(flag(128, 48, 52, 30))
    if veteran:
        k.add(ln(134, 176, 100, "VETERAN", 9, RED, SANS, "800"))
    dies(k, "00", 208, 32, 42, 66, 26)
    k.over(rect(68, 118, 166, 21, box), ln(76, 226, 133, tag, size, "#ffffff", SANS, "500"))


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
    era_flag(k, "KE", "KOREAN WAR ERA VETERAN")


@tn("Operation Enduring Freedom Era")
def oef_era(k):
    era_flag(k, "FE", "OPERATION ENDURING FREEDOM ERA", True, size=9.5)


@tn("Operation Inherent Resolve Era")
def oir_era(k):
    era_flag(k, "IE", "OPERATION INHERENT RESOLVE ERA", True, box="#3a1f6a", size=9.5)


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
    era_flag(k, "WE", "WORLD WAR II ERA VETERAN")


# ------------------------------------------------------------------ medal awards with a serial

def award(k, head, head_fill, head_family, italic, ribbon, kind, metal, tag, tag_fill, tag_family=SANS,
          serial=("C000", "AF"), serial_fill=INK, yy="PERM", tag_size=15, tag_weight="700", head_weight="700"):
    k.face = "#f6f7fa"
    k.add(boxes(GREY, "tl bl br"), ln(84, 216, 33, head, 28, head_fill, head_family, head_weight, style=italic),
          medal(18, 40, ribbon, kind, metal, 1.1))
    if yy == "PERM":
        perm(k)
    elif yy:
        year(k, yy)
    else:
        k.add(boxes(GREY, "tr"))
    chars, two = serial
    if two:
        stk(k, two, 96, 44, 62, 17, serial_fill)
    dies(k, chars, 128 if two else 118, 34, 44, 62, 26, serial_fill)
    w = min(166, len(tag) * tag_size * .62)
    k.over(ln(154 - w / 2, 154 + w / 2, 139, tag, tag_size, tag_fill, tag_family, tag_weight))


@tn("Air Force Cross")
def air_force_cross(k):
    award(k, "Tennessee", RED, SANS, "italic", [RED, "#ffffff", "#1f5fbf", "#1f5fbf", "#1f5fbf", "#ffffff", RED],
          "cross", GOLD, "AIR FORCE CROSS", INK, serial=("C000", "AF"), tag_size=16, tag_weight="800", head_weight="800")


AIR = ["#1f2f7a", "#f0a020", "#1f2f7a", "#1f2f7a", "#f0a020", "#1f2f7a"]


@tn("Air Medal - Meritorious")
def air_medal_m(k):
    award(k, "TENNESSEE", "#1f2f8a", OLDSERIF, None, AIR, "compass", GOLD, "AIR MEDAL MERITORIOUS", "#2a4ab0",
          serial=("M000", "RE"), yy="15", tag_weight="500", head_weight="400")


@tn("Air Medal - Valor")
def air_medal_v(k):
    award(k, "TENNESSEE", "#1f2f8a", OLDSERIF, None, AIR, "compass", GOLD, "AIR MEDAL VALOR", "#2a4ab0",
          serial=("V000", "RE"), tag_size=16, tag_weight="500", head_weight="400")


BRONZE_STAR = [RED, RED, "#ffffff", "#1f3f9a", "#ffffff", RED, RED]


def star_award(k, ribbon, metal, two, left, right, tag, tag_w=150):
    k.face = "#f4f5f8"
    k.add(boxes(GREY, "tl bl br"), ln(76, 224, 34, "TENNESSEE", 30, RED, OLDSERIF, "700"), medal(138, 40, ribbon, "star", metal, .92))
    stk(k, two, 32, 42, 66, 17, "#2a1f9a")
    dies(k, left, 66, 33, 42, 66, 27, "#2a1f9a")
    dies(k, right, 200, 33, 42, 66, 27, "#2a1f9a")
    k.over(rect(158 - tag_w / 2 - 6, 117, tag_w + 12, 24, "#2a2a7a"), ln(158 - tag_w / 2, 158 + tag_w / 2, 134, tag, 14, "#ffffff", CONDENSED, "700"))


@tn("Bronze Star - Meritorious")
def bronze_star_m(k):
    star_award(k, BRONZE_STAR, BRONZE, "BS", "0M", "0A", "Bronze Star - Meritorious")


@tn("Bronze Star - Valor")
def bronze_star_v(k):
    star_award(k, BRONZE_STAR, BRONZE, "BS", "0V", "00", "Bronze Star - Valor", 120)
    perm(k)


@tn("Silver Star - Valor")
def silver_star(k):
    star_award(k, ["#1f3f9a", "#ffffff", "#1f3f9a", "#ffffff", RED, "#ffffff", "#1f3f9a", "#ffffff", "#1f3f9a"], GOLD, "SS", "A0", "00",
               "SILVER STAR-VALOR", 86)
    perm(k)


@tn("Distinguished Flying Cross")
def dfc(k):
    award(k, "TENNESSEE", RED, OLDSERIF, None, [RED, "#ffffff", "#1f3f9a", "#ffffff", RED, "#ffffff", "#1f3f9a", "#ffffff", RED],
          "flycross", GOLD, "THE DISTINGUISHED FLYING CROSS", RED, CONDENSED, serial=("0000", None), yy="15", tag_size=12, head_weight="400")
    stk(k, "FC", 246, 44, 62, 17)


@tn("Distinguished Service Cross")
def dsc(k):
    award(k, "Tennessee", RED, SANS, "italic", [RED, "#ffffff", "#1f3f9a", "#1f3f9a", "#1f3f9a", "#ffffff", RED],
          "cross", BRONZE, "DISTINGUISHED SERVICE CROSS", INK, CONDENSED, serial=("C000", "DS"), tag_size=13, head_weight="800")


@tn("Korean Defense Service Medal")
def kdsm(k):
    award(k, "TENNESSEE", "#1f2f8a", SANS, None, ["#2a5a3a", "#e8c840", "#2a5a3a", "#3a3a3a", "#2a5a3a", "#e8c840", "#2a5a3a"], "disc",
          "#b8704a", "KOREAN DEFENSE SERVICE MEDAL", "#1f2f8a", CONDENSED, serial=("0000", "KD"), serial_fill="#1f3f9a", yy=None,
          tag_size=12, head_weight="900")


@tn("Legion of Merit")
def legion_of_merit(k):
    award(k, "TENNESSEE", "#2a3a8a", SANS, None, ["#ffffff", "#8a1a2a", "#8a1a2a", "#8a1a2a", "#ffffff"], "legion", GOLD,
          "LEGION OF MERIT", "#2a3a8a", CONDENSED, serial=("0000", "LG"), serial_fill="#1f2f8a", yy=None, tag_size=16, head_weight="900")


@tn("Medal of Honor")
def medal_of_honor(k):
    k.face = "#f6f7fa"
    k.add(boxes(GREY, "tl bl br"), ln(70, 210, 33, "TENNESSEE", 28, "#1f2a4a", SANS, "900"))
    perm(k)
    pad = "M222 42H258L254 56L240 60L226 56Z"
    k.add(path(pad, "#3a6ab8", stroke="#1f3f8a", sw=.8), "".join(star(229 + (i % 4) * 7.4, 46 + (i // 4) * 5.4, 1.6, "#ffffff") for i in range(8)),
          rect(237, 58, 6, 5, GOLD), g(star(0, 0, 18, GOLD, .42, rot=90, stroke="#6a5418", sw=.8) + wreath(0, 0, 13, LEAF, 200, 340, 6, 2.6) +
                                        circle(0, 0, 6, GOLD, stroke="#6a5418", sw=.6) + star(0, 0, 3, "#6a5418"), 240, 84))
    stk(k, "CM", 100, 46, 60, 17, RED)
    dies(k, "000", 132, 34, 46, 60, 26, RED)
    k.over(ln(80, 220, 140, "MEDAL OF HONOR", 17, "#1f2a4a", SANS, "800"))


@tn("Navy Cross")
def navy_cross(k):
    award(k, "Tennessee", RED, SANS, "italic", ["#1f2f7a", "#1f2f7a", "#ffffff", "#1f2f7a", "#1f2f7a"], "navycross", BRONZE, "NAVY CROSS", INK,
          SANS, serial=("M000", "NC"), tag_size=18, tag_weight="900", head_weight="800")


# ------------------------------------------------------------------ one-off military plates

@tn("Blue Star Family")
def blue_star(k):
    k.face = "#ffffff"
    k.add(rect(0, 0, 300, 150, RED), rect(10, 30, 280, 88, "#ffffff"), ln(84, 216, 24, "• TENNESSEE •", 19, "#ffffff", OLDSERIF, "700"))
    stk(k, "BS", 34, 44, 62, 16)
    dies(k, "00", 68, 32, 44, 62, 26)
    k.add(star(150, 74, 22, "#1f5fbf"))
    dies(k, "00", 206, 32, 44, 62, 26)
    k.over(ln(90, 210, 139, "• BLUE STAR FAMILY •", 13, "#ffffff", OLDSERIF, "700", style="italic"))


def _wheelchair(c):
    return (circle(30, 58, 5.6, c) + path("M26 66H34L36 80H50L56 94H50L46 86H30Z", c) +
            path("M24 72A15 15 0 1 0 44 94", "none", stroke=c, sw=4.4, cap="round"))


@tn("Disabled Veteran")
def disabled_veteran(k):
    k.face = "#f8f4f4"
    for i in range(7):
        k.add(path(f"M60 {18 + i * 18} C130 {6 + i * 18} 200 {30 + i * 18} 300 {14 + i * 18} L300 {24 + i * 18} "
                   f"C200 {40 + i * 18} 130 {16 + i * 18} 60 {28 + i * 18} Z", RED, .2))
    k.add(rect(0, 0, 96, 60, "#1f3f9a", .25), "".join(star(10 + (i % 6) * 15, 10 + (i // 6) * 13, 3, "#ffffff", opacity=.8) for i in range(24)),
          boxes(GREY, "tl bl br"), _wheelchair("#1f4ab0"), ln(98, 202, 32, "Tennessee", 26, "#4a4a5a", OLDSERIF, "400", style="italic"))
    perm(k)
    stk(k, "DV", 96, 44, 62, 15)
    dies(k, "00000", 128, 30, 44, 62, 24)
    k.over(ln(90, 230, 139, "DISABLED VETERAN", 16, INK, CONDENSED, "800"))


@tn("Enemy Evadee")
def enemy_evadee(k):
    k.face = "#f6f7fa"
    k.add(boxes(GREY, "tl bl br"), ln(78, 222, 33, "TENNESSEE", 28, RED, OLDSERIF, "400"))
    year(k, "08")
    k.add(circle(40, 80, 24, "#ffffff", stroke=RED, sw=1.6), circle(40, 80, 18, "none", stroke=RED, sw=.6),
          text(40, 63, "ENEMY", 5, RED, "700", SANS, ls=1.4), text(40, 101, "EVADEE", 5, RED, "700", SANS, ls=1.4),
          g(_eagle(INK), 40, 82, .7))
    dies(k, "EE000", 120, 34, 44, 62, 26, "#1a1f8a")
    k.over(ln(94, 222, 139, "VOLUNTEER STATE", 15, RED, SANS, "500"))


@tn("5th Special Forces Group (Airborne)")
def fifth_sfg(k):
    k.face = "#f2f3f5"
    k.add(boxes(GREY), ln(98, 202, 30, "TENNESSEE", 18, INK, SANS, "500"),
          line(128, 56, 172, 100, INK, 3), line(172, 56, 128, 100, INK, 3), path("M147 50H153L152 100H148Z", INK),
          path("M140 60H160L150 53Z", INK), path("M146 100L150 108L154 100Z", INK))
    dies(k, "S00", 38, 30, 46, 60, 25)
    dies(k, "00F", 196, 30, 46, 60, 25)
    k.over(rect(76, 123, 168, 14, INK), ln(82, 238, 133, "5TH SPECIAL FORCES GROUP (AIRBORNE)", 7, "#ffffff", SANS, "600"))


@tn("National Guard")
def national_guard(k):
    k.face = k.lin([(0, "#5a5c60"), (.5, "#3a3c40"), (1, "#26282c")], 0, 0, 1, 1)
    k.add(boxes("#8a8c90"), ln(78, 222, 34, "TENNESSEE", 26, "#e8e8ea", SANS, "800"),
          seal(44, 76, 22, "#c8b070", "#1f3f8a", mark="#e8e8ea", dots="#1f2f5a"))
    dies(k, "00000", 118, 30, 46, 56, 24, "#f2f2f2")
    k.over(ln(84, 232, 138, "NATIONAL GUARD", 17, "#e8e8ea", SANS, "700"))


def _para_wings(c="#cfd3d8", dk="#5a5e64"):
    """Parachutist's wings: an open canopy over shroud lines, wings sweeping up each side (generic)."""
    out = ""
    for d in (-1, 1):
        for i in range(6):
            out += path(sm([(d * 6, 14 - i), (d * (16 + i * 5), 8 - i * 3), (d * (20 + i * 5), 4 - i * 3, 1), (d * (12 + i * 4), 12 - i * 1.6)]), c, stroke=dk, sw=.5)
    out += path("M-12 -2C-12 -14 12 -14 12 -2Z", c, stroke=dk, sw=.7) + path("M-6 -2C-6 -10 6 -10 6 -2M0 -11V-2", "none", stroke=dk, sw=.5)
    out += path("M-12 -2L-2 12M12 -2L2 12M-6 -2L-1 12M6 -2L1 12", "none", stroke=dk, sw=.5)
    return out + rect(-3, 10, 6, 6, c, stroke=dk, sw=.5)


@tn("Paratrooper")
def paratrooper(k):
    k.face = "#ffffff"
    k.add(rect(0, 0, 300, 34, RED), rect(0, 116, 300, 34, "#1c2a6a"), line(0, 36, 300, 36, "#1c2a6a", 1.6), line(0, 113, 300, 113, RED, 1.6),
          ln(86, 214, 26, "★ TENNESSEE ★", 19, "#1c2a6a", SANS, "500"), g(_para_wings(), 48, 72, 1.25))
    dies(k, "PT0000", 116, 30, 44, 62, 25)
    k.over(ln(96, 204, 140, "U.S. PARATROOPER", 15, "#ffffff", SANS, "500"))


def _diving_eagle(c="#1f4ab0"):
    """An eagle swooping left with wings raised, in blue line work, about 56x48."""
    out = ""
    for i in range(5):
        out += path(sm([(30, 26), (30 - i * 2, 8 - i * 1), (38 + i * 3, -2 + i * 1.4, 1), (36 + i * 2, 14), (34, 24)]), "#ffffff", stroke=c, sw=1)
    out += path(sm([(10, 30), (22, 24), (36, 24), (48, 30), (54, 38, 1), (40, 36), (28, 38), (16, 36)]), "#ffffff", stroke=c, sw=1.2)
    out += path(sm([(4, 28), (12, 24), (18, 28), (12, 32)]), "#ffffff", stroke=c, sw=1.2) + path("M4 28L-2 30L4 31Z", c) + circle(10, 27, 1, c)
    return out + path("M24 38L20 46M30 38L28 47", "none", stroke=c, sw=1.4, cap="round")


@tn("Pearl Harbor Survivor")
def pearl_harbor(k):
    k.face = "#f6f7fa"
    k.add(boxes(GREY, "tl bl br"), ln(78, 222, 33, "TENNESSEE", 28, "#1f4ab0", OLDSERIF, "400"), g(_diving_eagle(), 14, 52, 1.05),
          path("M8 108C18 102 28 108 38 102C48 108 58 102 68 108", "none", stroke="#1f4ab0", sw=1.2))
    year(k, "08")
    stk(k, "SP", 104, 44, 62, 17)
    dies(k, "0000", 136, 34, 44, 62, 26)
    k.over(ln(112, 208, 128, "PEARL HARBOR", 13, RED, SLAB, "900"), ln(120, 200, 142, "SURVIVOR", 13, "#1f4ab0", SLAB, "900"))


@tn("Prisoner of War")
def pow_plate(k):
    k.face = "#f6f7fa"
    k.add(boxes(GREY, "tl bl br"), ln(66, 214, 33, "TENNESSEE", 28, RED, OLDSERIF, "400"))
    perm(k, RED)
    dies(k, "POW0000", 54, 32, 44, 62, 25, "#1a2f8a")
    k.over(ln(92, 208, 139, "“FORMER P.O.W.”", 17, RED, CONDENSED, "700"))


@tn("Rakkasans")
def rakkasans(k):
    k.face = k.lin([(0, "#e4e8ee"), (.6, "#d4dbe4"), (1, "#c4ccd8")])
    k.add(path("M0 0L0 60C10 40 30 26 52 22C40 12 20 4 0 0Z", "#9aaa5a"), path("M4 40C16 26 34 22 50 22", "none", stroke="#6a7a3a", sw=1),
          line(20, 40, 30, 90, "#5a5a5a", .6), path("M0 130L40 112L80 120L120 106L160 118L200 108L240 116L300 104V150H0Z", "#b4bccc", .7))
    k.add(path("M132 50H168V72C168 84 150 92 150 92C150 92 132 84 132 72Z", "#1f3f9a", stroke="#ffffff", sw=1.2),
          path("M132 50H150V92C150 92 132 84 132 72Z", RED), rect(132, 40, 36, 9, "#1f3f9a"), text(150, 47.5, "AIRBORNE", 6, "#e8c840", "800", SANS),
          circle(150, 62, 7, "#ffffff"), rect(130, 110, 40, 4, RED), rect(134, 116, 32, 3, RED), rect(137, 114, 4, 20, RED), rect(159, 114, 4, 20, RED),
          boxes("#8a96a6", "tr bl br"), ln(92, 208, 26, "T E N N E S S E E", 15, "#1a2f6a", OLDSERIF, "400"))
    dies(k, "RK", 76, 32, 44, 62, 26, "#141a3a")
    dies(k, "00", 206, 32, 44, 62, 26, "#141a3a")
    k.over(ln(94, 206, 143, "R A K K A S A N S", 12, "#1a2f6a", OLDSERIF, "400"))


def _sailor(cx, cap, coat, skin="#e8c4a0"):
    """A sailor from the chest up, three-quarter, about 44x64 from the top of the cap."""
    return (path(f"M{cx - 22} 150L{cx - 20} 118C{cx - 18} 104 {cx - 8} 98 {cx} 98C{cx + 10} 98 {cx + 18} 104 {cx + 20} 118L{cx + 22} 150Z", coat) +
            path(f"M{cx - 8} 98L{cx} 112L{cx + 8} 98Z", "#ffffff") + ellipse(cx, 84, 10, 12.4, skin) +
            path(f"M{cx - 10} 80C{cx - 8} 70 {cx + 8} 70 {cx + 10} 80Z", cap) + rect(cx - 12, 78, 24, 3, cap) +
            circle(cx - 3.6, 85, 1, "#2a1a10") + circle(cx + 3.6, 85, 1, "#2a1a10") + path(f"M{cx - 3} 92H{cx + 3}", "none", stroke="#9a5a4a", sw=1))


@tn("Submarine Veteran")
def submarine(k):
    k.face = "#f2f2f6"
    for i in range(6):
        k.add(path(f"M90 {60 + i * 14} C150 {48 + i * 14} 200 {72 + i * 14} 300 {56 + i * 14} L300 {64 + i * 14} "
                   f"C200 {80 + i * 14} 150 {56 + i * 14} 90 {68 + i * 14} Z", RED, .3))
    k.add(rect(0, 0, 140, 64, "#1f3f8a"), "".join(star(14 + (i % 6) * 22, 12 + (i // 6) * 18, 5, "#ffffff") for i in range(18)),
          path("M0 150L0 122C40 114 120 118 300 120L300 150Z", "#1f2f5a", .5), ellipse(170, 122, 64, 7, "#3a3a4a"), rect(160, 108, 14, 10, "#3a3a4a"),
          g(_sailor(34, "#ffffff", "#c8aa6a"), 0, -6), g(_sailor(76, "#1f2a4a", "#2a3a6a"), 0, 4), boxes(GREY, "tr br"),
          ln(78, 222, 32, "TENNESSEE", 26, INK, OLDSERIF, "400"))
    stk(k, "SV", 132, 44, 62, 17)
    dies(k, "0000", 164, 32, 44, 62, 26)
    k.over(ln(110, 240, 141, "SUBMARINE VETERAN", 13, INK, OLDSERIF, "400"))


def _woman_soldier():
    """A woman in uniform and garrison cap, rifle on her shoulder, inside a starred blue ring."""
    out = circle(48, 78, 32, "#1f3f9a") + circle(48, 78, 24, "#ffffff")
    out += "".join(star(48 + 28 * math.cos(math.radians(a)), 78 + 28 * math.sin(math.radians(a)), 2.4, "#ffffff") for a in range(0, 360, 24))
    out += path("M24 150L26 112C28 100 38 94 48 94C58 94 68 100 70 112L72 150Z", "#3a5a8a")
    out += path("M40 94L48 106L56 94Z", "#f2f2f2") + path("M46 100L48 112L50 100Z", "#8a1a2a")
    out += path(sm([(36, 76), (38, 64), (48, 60), (58, 64), (60, 78), (58, 92), (52, 94), (44, 94), (38, 92)]), "#3a2414")
    out += ellipse(48, 78, 9.4, 11.4, "#c89a7a") + path("M36 68C40 58 56 58 60 68L58 70H38Z", "#2a4a7a")
    out += circle(44.6, 78, .9, "#2a1a10") + circle(51.4, 78, .9, "#2a1a10") + path("M45 85C47 86 49 86 51 85", "none", stroke="#8a4a3a", sw=.9)
    out += line(18, 120, 64, 92, "#4a3018", 3.2) + line(56, 96, 66, 90, "#3a3a3a", 1.6)
    return out + path("M30 108C36 104 42 104 46 108L44 114C38 112 34 112 30 114Z", "#3a5a8a")


@tn("Tennessee Woman Veteran")
def woman_veteran(k):
    k.face = "#f4f4f6"
    for i in range(6):
        k.add(path(f"M120 {14 + i * 16} C180 {4 + i * 16} 230 {24 + i * 16} 300 {10 + i * 16} L300 {18 + i * 16} "
                   f"C230 {32 + i * 16} 180 {12 + i * 16} 120 {22 + i * 16} Z", RED, .16))
    k.add(_woman_soldier(), boxes(GREY, "tr br"), ln(104, 248, 33, "TENNESSEE", 26, RED, OLDSERIF, "900"))
    stk(k, "WV", 122, 44, 62, 17, "#1a1f7a")
    dies(k, "0000", 156, 32, 44, 62, 26, "#1a1f7a")
    k.over(ln(104, 248, 140, "WOMAN VETERAN", 17, RED, OLDSERIF, "900"))


@tn("Women Veterans of Color")
def women_veterans_color(k):
    k.face = "#f6f7fa"
    k.add(boxes(GREY), ln(94, 206, 32, "Tennessee", 27, RED, SANS, "800", style="italic"), flag(124, 50, 56, 34, 3.4))
    dies(k, "VC", 58, 32, 44, 62, 26)
    dies(k, "000", 206, 32, 44, 62, 26)
    k.over(rect(76, 118, 168, 20, "#1f4ab0"), ln(84, 236, 132, "WOMEN VETERANS OF COLOR", 9.5, "#ffffff", OLDSERIF, "400"))


@tn("World War II Veteran")
def ww2_veteran(k):
    k.face = "#f6f7fa"
    k.add(boxes(GREY, "tl bl br"), ln(102, 238, 33, "Tennessee", 27, RED, SANS, "800", style="italic"),
          circle(50, 74, 28, "#f2c040", stroke="#c88a20", sw=1.4), circle(50, 74, 20, "none", stroke="#c88a20", sw=1.6),
          g(_eagle("#c07a18"), 50, 74, 1.15))
    dies(k, "WW000", 124, 32, 44, 62, 26)
    k.over(rect(94, 118, 144, 24, "#1f4ab0"), ln(102, 230, 135, "WORLD WAR II VETERAN", 13, "#ffffff", CONDENSED, "800"))


# ------------------------------------------------------------------ emergency and safety

def vacation(k, chars, tag):
    """The 2001 Volunteer State base Tennessee still uses for E plates."""
    k.face = "#f8f8f8"
    k.add(boxes(GREY), ln(188, 250, 18, "The Volunteer State", 6.4, "#3a3a3a", SANS, "700"),
          ln(88, 212, 38, "Tennessee", 30, INK, SCRIPT, "700", style="italic"))
    if "-" in chars:
        dies(k, "E", 50, 30, 46, 58, 26)
        k.add(rect(70, 72, 14, 6, INK))
        dies(k, "00000", 104, 34, 46, 58, 26)
    else:
        dies(k, chars, 48, 34, 46, 58, 26)
    k.over(ln(104, 196, 121, "www.tnvacation.com", 10, INK, OLDSERIF, "400", style="italic"), ln(102, 198, 140, tag, 17, INK, SANS, "500"))


@tn("Amateur Radio")
def amateur_radio(k):
    vacation(k, "0000000", "EMERGENCY")


@tn("Emergency (E Plate)")
def e_plate(k):
    vacation(k, "E-00000", "EMERGENCY")


@tn("Trauma Physician")
def trauma_physician(k):
    k.face = "#f6f7fa"
    k.add(boxes(GREY), ln(84, 216, 31, "TENNESSEE", 26, RED, SANS, "700"), caduceus(38, 42, "#6a6a6a", 1.0))
    stk(k, "PE", 104, 44, 60, 17)
    dies(k, "0000", 136, 34, 44, 60, 26)
    k.over(ln(124, 202, 126, "EMERGENCY", 11, RED, SANS, "700"), ln(104, 222, 140, "TRAUMA PHYSICIAN", 11, INK, SANS, "700"))


@tn("Rescue Squad")
def rescue_squad(k):
    k.face = "#f6f7fa"
    k.add(boxes(GREY, "tl bl br"), ln(74, 224, 33, "TENNESSEE", 28, INK, OLDSERIF, "400"),
          circle(40, 78, 26, "#ffffff", stroke=RED, sw=7), circle(40, 78, 19, "#ffffff", stroke="#2a9a3a", sw=.8),
          "".join(circle(40 + 26 * math.cos(math.radians(a)), 78 + 26 * math.sin(math.radians(a)), .8, "#ffffff") for a in range(0, 360, 10)),
          path("M35 62H45V73H56V83H45V94H35V83H24V73H35Z", "#2a9a3a"), path("M37 78C43 70 52 68 56 72C49 74 45 78 41 84Z", "#ffffff"))
    year(k, "09")
    stk(k, "RS", 98, 44, 62, 17)
    dies(k, "0000", 130, 34, 44, 62, 26)
    k.over(ln(92, 224, 140, "RESCUE SQUAD", 17, RED, OLDSERIF, "700"))


@tn("Retired Female Firefighter")
def retired_female_ff(k):
    k.face = "#f4f6f8"
    k.add(boxes(GREY), ln(84, 216, 32, "TENNESSEE", 26, RED, SANS, "500"))
    stk(k, "WR", 98, 44, 60, 17, RED)
    dies(k, "000", 132, 34, 44, 60, 26, RED)
    k.over(ln(76, 224, 136, "RETIRED FEMALE FIREFIGHTER", 11.5, RED, SANS, "500"))


@tn("Tennessee State Guard")
def state_guard(k):
    k.face = "#f6f7fa"
    k.add(boxes(GREY, "tl bl br"), line(100, 37, 290, 37, RED, 1.4), line(100, 118, 290, 118, RED, 1.4),
          ln(104, 236, 31, "TENNESSEE", 23, RED, SANS, "900"), rect(250, 7, 38, 24, "none", rx=4, stroke=INK, sw=1), text(269, 24.6, "2017", 12, INK, "700", SANS),
          circle(40, 78, 26, RED), circle(40, 78, 19, "#ffffff"),
          "".join(circle(40 + 22.6 * math.cos(math.radians(a)), 78 + 22.6 * math.sin(math.radians(a)), .8, "#ffffff") for a in range(0, 360, 10)),
          circle(40, 78, 16, "#1f3f9a"))
    for a in (-90, 30, 150):
        r = math.radians(a)
        k.add(star(40 + 7 * math.cos(r), 78 + 7 * math.sin(r), 5.4, "#ffffff", rot=a + 180))
    dies(k, "0", 160, 34, 44, 62, 26)
    stk(k, "TS", 222, 44, 62, 17)
    k.over(ln(108, 248, 140, "STATE  GUARD", 15, "#1c2a6a", SANS, "900"))


@tn("US Coast Guard Auxiliary")
def cg_auxiliary(k):
    k.face = "#f6f7fa"
    k.add(poly([(210, 0), (222, 0), (182, 150), (170, 150)], RED), poly([(228, 0), (300, 0), (300, 150), (188, 150)], "#1f2f9a"),
          boxes(GREY, "tl bl"), ln(56, 180, 30, "TENNESSEE", 21, "#1f2f6a", SANS, "500"),
          circle(36, 76, 24, "#ffffff", stroke="#1f2f9a", sw=4.4), "".join(circle(36 + 24 * math.cos(math.radians(a)), 76 + 24 * math.sin(math.radians(a)), .8, "#ffffff")
                                                                        for a in range(0, 360, 12)),
          path("M26 64H46V78C46 87 36 92 36 92C36 92 26 87 26 78Z", RED, stroke="#1f2f9a", sw=1.4), path("M26 64H46V70H26Z", "#1f2f9a"))
    stk(k, "CG", 76, 46, 54, 14, RED)
    dies(k, "0000", 100, 26, 46, 54, 22, RED)
    k.over(ln(72, 152, 127, "COAST GUARD", 10, "#1f2f9a", SANS, "500"), ln(78, 146, 140, "AUXILIARY", 10, "#1f2f9a", SANS, "500"))
