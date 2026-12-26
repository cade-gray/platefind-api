"""Illinois's service and veteran plates: one sheet of blue starred bars with a
pale outline of the state behind the stacked letters (see il.py)."""

import math

import insignia as ins
from fitted import fit
from greatlakes import _GEO, INK, WHITE, flag_stripes, medal, outline, ring, rows, seal
from il import FRAME, illinois, num, thin
from kit import OLDSERIF, SANS, SERIF, circle, ellipse, g, line, path, rect, star, text
from lettering import lab
from newengland import clip

BL, RD, PALE = "#134a96", "#c8283a", "#c3c9e6"
HEAD = "Impact,'Haettenschweiler','Arial Black',sans-serif"


def sheet(k):
    k.face = WHITE
    bars = rect(0, 17, 75, 14, BL) + rect(227, 17, 70, 14, BL) + rect(0, 127, 93, 12.6, BL) + rect(208, 127, 90, 12.6, BL)
    stars = "".join(star(x, 24, 5.6, WHITE) for x in (18, 32, 46)) + "".join(star(x, 133.6, 4.2, WHITE) for x in (16, 26, 36, 46, 254, 264, 274, 284))
    k.add(clip(k, rect(0, 0, 300, 150, WHITE) + outline("Illinois", 286, 76, 136, PALE) + bars + stars, FRAME), path(FRAME, "none", stroke="#2a2c30", sw=.9))
    k.over(lab(151, 39, "ILLINOIS", 34, RD, 138, HEAD, "900"), lab(151, 139, "LAND OF LINCOLN", 14, RD, 106, HEAD, "500"))
    k.over("".join(rect(x - 5.4, y - 2.6, 10.8, 5.2, WHITE, rx=2.6, stroke="#4a4d54", sw=.7) for x, y in ((63, 16.4), (238, 16.4), (63, 133.4), (238, 133.4))))


def mil(design, art, letters, caption=(), x0=92, x1=232, px=275, cap_y=118, family=SERIF, cx=40, ink=INK, n=4, weight="400"):
    """`caption` lines sit under the emblem; `letters` stack at the right."""
    @illinois(design)
    def paint(k):
        sheet(k)
        k.add(art(k) if callable(art) else art)
        for i, t in enumerate(caption):
            k.add(lab(cx, cap_y - (len(caption) - 1 - i) * 7.4, t, 7, INK, min(66, 3.9 * len(t)), family, "700"))
        num(k, None, x0, x1, ink, 47, 70, n=n)
        h, gap = {1: (34, 0), 2: (33, 6), 3: (22, 5)}[len(letters)]
        k.over(thin(letters, INK, px, 46, h, gap, weight))
    return paint


def aw(name, y=41, s=1.12, x=40):
    return medal(name, x, y, s)


def arcs(top, low_, c, cy=80, r=32, size=9.6, spans=(100, 80), family=SANS):
    return ins.arc_text(top, r, 0, size, c, span=spans[0], family=family, weight="800", cx=40, cy=cy) + ins.arc_text(low_, r, 180, size, c, span=spans[1], family=family, weight="800", inside=True, cx=40, cy=cy)


mil("Afghanistan Campaign Medal", aw("afghanistan", 40, 1.34), "GH")
mil("Air Force Combat Action Medal", aw("combat_af", 39, 1.02), "FE", ("Air Force", "Combat Action"), family=SANS)
mil("Air Force Cross", aw("af_cross", 36, 1.16), "AF", ("Air Force Cross",), cap_y=120)
mil("Air Medal", aw("air_medal", 42, .98), "ME", ("Air Medal",), family=SANS)
mil("Armed Forces Expeditionary Medal", aw("armed_exp", 38, 1.02), "EX", ("Armed Forces", "Expeditionary Medal"), cap_y=120, family=SANS)
mil("Armed Forces Reserves", "".join(star(x, y, 9, RD) for x, y in ((40, 64), (22, 78), (58, 78), (29, 98), (51, 98))) + arcs("ARMED FORCES", "RESERVES", BL, 82, 34, 9, (118, 80)), "RF")
mil("Bronze Star", aw("bronze_star", 46, 1.0) + rows(40, ("BRONZE", 47, 10, 52, BL), ("STAR", 121, 10, 32, BL)), "BZ")
mil("Coast Guard", circle(40, 76, 30, "#3f8ac0", stroke="#e8b83c", sw=2) + g(fit("honors.crossed_anchors", 0, 0, h=46), 40, 76), "CG", ("COAST GUARD",), cap_y=117)


def cold_war():
    rib = ins.ribbon([(WHITE, 5), ("#e8c23c", 1), ("#2f7a3c", 2), (INK, 1), ("#c8202e", 2), (INK, 1), ("#2f7a3c", 2), ("#e8c23c", 1), (WHITE, 5)], 27, 0, 15, 8, 27)
    return g(rib + circle(0, 42, 14, "#c49a3c", stroke="#6a4a14", sw=1) + circle(0, 42, 11, "none", stroke="#6a4a14", sw=.6) + star(0, 42, 7, "#e8c86c", stroke="#6a4a14", sw=.6), 40, 42, 1.12)


mil("Cold War", cold_war(), "CO", ("COLD WAR",), cap_y=120)


def wreath(body, w=33, h=16):
    o = ellipse(0, 0, w, h, "none")
    s, d = "#b9bdc4", "#5a5e66"
    for i in range(26):
        a = math.radians(i * 360 / 26)
        o += ellipse(round(w * math.cos(a), 1), round(h * math.sin(a), 1), 5, 2.4, s, rotate=round(math.degrees(math.atan2(h * math.cos(a), -w * math.sin(a))) + 22))
    return path(f"M{-w} 0A{w} {h} 0 1 0 {w} 0A{w} {h} 0 1 0 {-w} 0", "none", stroke=d, sw=5.4) + o + body


BAYONET = rect(-28, -6.6, 56, 13.2, "#a9adb6", stroke="#4a4e56", sw=1) + path("M-24 1L6 -1.6L22 0L6 1.8L-2 5H-8L-10 2Z", "#e4e6ea", stroke="#4a4e56", sw=.8)
RIFLE = rect(-34, -4.8, 68, 9.6, "#3f86c4", stroke="#5a5e66", sw=1.2) + path("M-30 2L-20 -1H24V.8H2L-2 3.4H-8L-10 1.6L-24 3.4Z", "#dfe2e6", stroke="#4a4e56", sw=.5)
mil("Combat Action Badge", g(wreath(BAYONET, 30, 15), 40, 78), "CAB", ("COMBAT ACTION", "BADGE"), cap_y=113)


def action_ribbon():
    cs = (("#24367c", 10), ("#e8b83c", 6), ("#c8202e", 2), (WHITE, 2), ("#2a4a9c", 2), ("#e8b83c", 4), ("#c8202e", 10))
    x, o, t = 10, "", 60 / sum(w for _, w in cs)
    for c, w in cs:
        o += rect(round(x, 1), 68, round(w * t + .3, 1), 17, c)
        x += w * t
    return o + rect(10, 68, 60, 17, "none", stroke="#5a5a5c", sw=.8)


mil("Combat Action Ribbon", action_ribbon(), "CAR", ("COMBAT ACTION", "RIBBON"), cap_y=101)
mil("Combat Infantryman Badge", rows(40, ("COMBAT INFANTRYMAN", 60, 6, 66, INK), ("BADGE", 104, 6, 24, INK)) + g(path("M-20 8C-30 2 -30 -8 -20 -13M20 8C30 2 30 -8 20 -13", "none", stroke="#6a6e76", sw=4) + path("M-20 8C-10 14 10 14 20 8", "none", stroke="#6a6e76", sw=4) + RIFLE, 40, 80), "CI")
mil("Congressional Medal of Honor", medal("moh_army", 40, 49, .9) + arcs("CONGRESSIONAL", "MEDAL OF HONOR", BL, 81, 34, 7, (122, 130)), "CMH", n=3, x1=212)
mil("Defense Distinguished Service Medal", aw("defense_dsm", 38, 1.0), "DM", ("Defense", "Distinguished"), cap_y=120, family=SANS)
mil("Defense Superior Service Medal", aw("defense_ssm", 40, 1.04), "SU", ("Defense Superior",), family=SANS)


def dv(body):
    return rows(40, ("DISABLED", 47, 10, 62, BL), ("VETERAN", 121, 10, 58, BL)) + "".join(star(x, y, 4.4, BL) for x, y in ((40, 56), (13, 76), (67, 76), (24, 106), (56, 106))) + body


mil("Disabled Veteran", dv(fit("insignia.wheelchair", 40, 82, h=40, c=RD)), "DV")
mil("Service-Connected Disabled Veteran (ISERVE)", dv(flag_stripes(19, 66, 42, 28)), "IS")
mil("Distinguished Flying Cross", aw("dfc", 38, 1.24), "FC")
mil("Distinguished Service Cross", aw("dsc", 36, 1.08), "DC", ("Distinguished", "Service Cross"), cap_y=122)
mil("Ex-Prisoner of War", rows(40, ("EX", 51, 12, 18, "#1f2f8c"), ("POW", 122, 13, 36, "#1f2f8c")) + ring(40, 81, 25, "#1f2f8c", WHITE, WHITE, "ILLINOIS EX-PRISONERS OF WAR", "", inner=17, size=5, spans=(250, None), body=path("M-10 -10H10V2C10 8 4 11 0 13C-4 11 -10 8 -10 2Z", RD) + path("M-7 -4H7M-2.6 -4V8M2.6 -4V8", "none", stroke=WHITE, sw=2)) + "".join(star(x, y, 1.8, WHITE) for x, y in ((28, 99), (36, 102.4), (44, 102.4), (52, 99))), "XP")


def gold_star():
    o = "".join(ellipse(round(40 + 24 * math.cos(math.radians(a)), 1), round(82 + 24 * math.sin(math.radians(a)), 1), 5.6, 3, "#1f3f6c" if a % 40 else "#c9a03c", rotate=a + 60) for a in range(0, 360, 20))
    return circle(40, 82, 22, "#1f3f6c") + o + circle(40, 82, 17, "#e8d8a0", stroke="#1f3f6c", sw=1.4) + star(40, 82, 14, "#f0b92c", stroke="#7a5a10", sw=1) + rows(40, ("GOLD", 52, 11, 38, BL), ("STAR", 123, 11, 36, BL))


mil("Gold Star", gold_star(), "GS")
mil("Global War on Terrorism Expeditionary Medal", aw("gwot_exp", 38, 1.14), "GW", ("GLOBAL WAR", "ON TERROR"), cap_y=121)
mil("Illinois National Guard", rows(40, ("NATIONAL", 48, 9.4, 58, BL), ("GUARD", 121, 9.4, 42, BL)) + g(fit("honors.minuteman", 0, 0, h=60, coat=WHITE, legs=WHITE, vest=WHITE, hat=WHITE, skin=WHITE, ink=RD), 40, 82) + "".join(g(path("M0 0L8 -4L6 0L8 4ZM-10 -1H2V1H-10Z", RD), x, y, .9, rotate=r) for x, y, r in ((18, 78, -30), (62, 92, 150))), "NG")
mil("Iraq Campaign Medal", aw("iraq", 40, 1.34), "IQ")
mil("Korean Service", aw("korea_defense", 35, 1.3), "KD", ("Korean Service",), cap_y=121)
mil("Korean War Veteran", aw("korea_service", 34, 1.5, 44) + "".join(lab(14, 44 + i * 5, c, 5, "#3a8ac4", None, SANS, "700") for i, c in enumerate("KOREAN WAR VETERAN") if c != " "), "KW")


@illinois("Marine Corps")
def marines(k):
    sheet(k)
    k.add(fit("insignia.egA", 40, 78, h=52, c="#17171b", globe="#e8c23c", sea="#2a5aa4", dk="#17171b"), rect(7, 116, 70, 24, BL), rect(224, 116, 69.5, 24, BL), "".join(star(x, 134.4, 3.6, WHITE) for x in (14, 23, 32, 41, 50, 246, 255, 264, 273, 282)), rows(40, ("SEMPER FI", 128, 11, 58, WHITE), family=HEAD), rows(258, ("USMC", 128, 11, 52, WHITE), family=HEAD))
    k.over(rect(80, 124, 141, 18, WHITE), lab(151, 140, "LAND OF LINCOLN", 17, RD, 134, HEAD, "500"))
    num(k, None, 92, 236, INK, 47, 70)
    k.over("".join(text(272, y, "D", 46, INK, "400", SANS) for y in (79, 115)))


mil("Legion of Merit", aw("legion_of_merit", 38, 1.3), "LM")
mil("Navy Cross", aw("navy_cross", 36, 1.16), "NC", ("Navy Cross",), cap_y=121)
mil("Operation Desert Shield and Storm", aw("sw_asia", 35, 1.2), "OS", ("OPERATION DESERT", "SHIELD/STORM"), cap_y=122)
mil("Paratrooper", fit("medals.jump_wings", 40, 78, w=58), "PC", ("Paratrooper",), cap_y=106)
mil("Pearl Harbor Survivor", "".join(lab(16, 58 + i * 12, t, 13, INK, w, OLDSERIF, "700", "start") for i, (t, w) in enumerate((("PEARL", 32), ("HARBOR", 40), ("SURVIVOR", 50)))) + path("M12 114C28 104 46 108 72 106V118C60 114 50 124 36 120Z", "#4ab0e0") + path("M18 110L20 100L44 104L70 90L72 112Z", "#d4d7dc", stroke="#6a6e76", sw=.9) + "".join(rect(x, 101, 3, 5, WHITE, stroke="#6a6e76", sw=.5) for x in (48, 54, 60)) + line(46, 104, 46, 88, "#6a6e76", 1), "PH")


def remembers():
    leaves = "".join(g(ellipse(0, -18, 2.4, 5, "#e4e4e8", rotate=24), 40, 79, 1, rotate=a) for a in list(range(20, 171, 15)) + list(range(190, 341, 15)))
    head_ = path("M36 90C30 88 31 82 32 78C32 70 38 66 44 69C48 72 47 77 49 81L47 83L47 88L42 89V92Z", INK)
    return rect(12, 43, 56, 76, INK) + rows(40, ("ILLINOIS", 53, 9, 44, WHITE), ("REMEMBERS", 114.6, 8, 48, WHITE), family=OLDSERIF) + leaves + circle(40, 79, 14, "#e4e4e8") + g(head_, 40 - 40 * 1.2, 79 - 79 * 1.2, 1.2)


mil("POW/MIA Illinois Remembers", remembers(), "PW", n=3, x1=212)
mil("Purple Heart", g(path("M0 26C-24 8 -22 -14 -10 -16C-4 -16 -1 -12 0 -9C1 -12 4 -16 10 -16C22 -14 24 8 0 26Z", "#c9a03c", stroke="#4a3010", sw=1.2) + path("M0 20C-18 6 -17 -10 -9 -11C-4 -11 -1 -7 0 -4C1 -7 4 -11 9 -11C17 -10 18 6 0 20Z", "#3f2f6c") + path("M-5 9C-7 2 -5 -4 0 -4C5 -4 6 1 5 5L2 6L3 11H-4Z", "#d8b45c") + path("M-7 -24H7V-17L0 -13L-7 -17Z", WHITE, stroke="#4a3010", sw=1) + rect(-7, -24, 14, 3, RD), 40, 84, 1.12) + arcs("PURPLE", "HEART", BL, 82, 35, 10, (62, 56)), "PR")
mil("Retired Armed Forces", ring(40, 82, 27, WHITE, WHITE, "#2a6ab4", "UNITED STATES ARMED FORCES", "RETIRED", inner=17, size=6.6, spans=(220, 70), body=circle(0, 0, 16, "#9cc0e4") + fit("medals.spread_eagle", 0, 0, w=26, c="#e4eef8", dk="#2a6ab4")), "RM")
mil("Silver Star", aw("silver_star", 38, 1.14) + ins.arc_text("SILVER STAR", 28, 180, 8.4, BL, span=130, family=SANS, weight="800", inside=True, cx=40, cy=90), "SV")
mil("Submarine Veteran", ellipse(40, 82, 31, 19, "#e8c23c") + ellipse(40, 82, 29.4, 17.4, "#16305c") + ellipse(40, 82, 23, 11, "#2f7ac0") + fit("medals.dolphins", 40, 82, w=42) + ins.arc_text("UNITED STATES", 36, 0, 5.4, "#e8c23c", span=62, family=SANS, cx=40, cy=103.6) + ins.arc_text("SUBMARINE VETERANS", 36, 180, 5, "#e8c23c", span=76, family=SANS, inside=True, cx=40, cy=60.4), "VS", ("Silent Service",), cap_y=114, family=SANS)


def un_medal():
    rib = ins.ribbon([("#4a9ad0", 8), (WHITE, .8), ("#4a9ad0", 8)], 27, 0, 15, 8, 27)
    return g(rib + circle(0, 42, 13.6, "#c49a3c", stroke="#6a4a14", sw=1) + circle(0, 41, 7, "none", stroke="#6a4a14", sw=.9) + path("M-7 41H7M0 34V48M-5 36L5 46M5 36L-5 46M-9 44C-7 50 7 50 9 44", "none", stroke="#6a4a14", sw=.8), 40, 38, 1.1)


mil("United Nations Protection Force", un_medal(), "UN", ("UNITED NATIONS", "PROTECTION FORCE"), cap_y=121)


def universal(k):
    ring_ = [(x * .745, -y) for x, y in _GEO["Illinois"]]
    xs, ys = [p[0] for p in ring_], [p[1] for p in ring_]
    s = 58 / (max(ys) - min(ys))
    mx, my = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
    d = "M" + "L".join(f"{40 + (x - mx) * s:.1f} {82 + (y - my) * s:.1f}" for x, y in ring_) + "Z"
    flag = rect(20, 50, 44, 66, WHITE) + "".join(rect(20, 53 + i * 12, 44, 6, RD) for i in range(6)) + rect(20, 50, 22, 28, BL) + star(33, 66, 7, WHITE)
    return clip(k, flag, d) + path(d, "none", stroke=BL, sw=1) + arcs("ILLINOIS", "VETERAN", BL, 82, 36, 9, (84, 76), OLDSERIF) + "".join(star(x, y, 4, "#f0a82c") for x, y in ((9, 66), (6, 80), (10, 94), (71, 66), (74, 80), (70, 94)))


mil("Universal Veteran", universal, "US", x0=96, x1=236)
mil("U.S. Air Force", fit("medals.af_wings", 40, 76, h=44, c=BL, edge=WHITE, ink=BL) + rows(40, ("U.S. AIR FORCE", 110, 7, 60, BL)), "FB")
mil("U.S. Army Veteran", seal("army", 40, 82, 25), "GI")
mil("U.S. Navy Veteran", ring(40, 82, 26, BL, WHITE, WHITE, "UNITED STATES", "NAVY", inner=17, size=6.4, rim=BL, spans=(150, 60), body=fit("medals.spread_eagle", 0, -1, w=26, c=BL, dk=WHITE) + path("M0 0V12M-7 8C-5 13 5 13 7 8", "none", stroke=BL, sw=2)), "NV")


def viet():
    return medal("vietnam", 40, 35, 1.14) + circle(40, 84.6, 16, INK) + path("M29 90C34 82 46 82 51 90M40 86V76M34 78C36 74 44 74 46 78", "none", stroke="#c9ccd2", sw=1.8) + rows(40, ("VIETNAM", 110, 7, 38, BL), ("VETERAN", 121, 7, 38, BL), family=SERIF)


mil("Vietnam Veteran", viet(), "VN")
mil("West Point", ring(42, 76, 33, "#24386c", WHITE, WHITE, "BICENTENNIAL", "1802-2002", inner=25, size=5.4, rim="#24386c", spans=(130, 90), body=fit("honors.usma", 0, 0, w=44)) + rows(42, ("WEST POINT", 121, 9, 62, "#24386c"), family=HEAD), "CK", n=3, x0=96, x1=214)


def women():
    rb = path("M52 112C46 98 34 84 32 70C31 58 36 53 41 53S51 58 50 70C48 84 36 98 28 112", "none", stroke="#24489c", sw=8) + path("M50 70C48 84 36 98 28 112", "none", stroke=WHITE, sw=8) + path("M52.6 71C50 86 39 99 31 113M48 69C46 83 34 96 26 110", "none", stroke=RD, sw=2.4) + "".join(circle(x, y, 1, WHITE) for x, y in ((33, 76), (36, 84), (41, 92), (46, 100), (50, 108), (34, 62), (41, 53)))
    return rb + arcs("WOMEN", "VETERANS", RD, 82, 37, 9.6, (62, 84), OLDSERIF) + "".join(star(x, y, 3.8, BL) for x, y in ((10, 62), (6, 77), (8, 92), (70, 62), (74, 77), (72, 92)))


mil("Women Veterans", women(), "WV", weight="700", x0=96, x1=240)
mil("World War II Veteran", medal("ww2", 40, 36, 1.1) + rows(40, ("WWII", 110, 11, 32, BL), ("VETERAN", 121, 7, 34, BL), family=SERIF), "WW", weight="700")
