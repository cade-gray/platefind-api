"""Ohio military plates: service, retired, reserve and women veterans plates, and
the medal, ribbon and campaign plates. Seals, badges and medals come from
insignia.py, medals.py, honors.py and ok_art.py; the awards no other state had
printed yet (Coast Guard Cross and Medal, the Ohio Cross) are drawn here."""

import honors as hon
import insignia as ins
import medals
import ok_art
from clubs import blob, circle, g, mono, oval, path, pearl_harbor, pen, pol, rect, spin, star
from kit import OLDSERIF, SANS
from oh import INK, WHITE, cap, into, oh, still

R = "#cc1f36"
N = "#24539c"
GOLD, GOLD_D, GOLD_L = "#d9ab35", "#6a4c0c", "#f4dc86"


# ------------------------------------------------------------------ service emblems on the emblem grid

def army():
    """The black Army roundel Ohio prints: an eagle and shield under a ring of stars."""
    gd, ink = "#c9b27a", "#141a16"
    out = circle(0, 0, 75, ink, stroke="#a8905a", sw=3) + circle(0, 0, 50, "#0c3a24", stroke=gd, sw=2)
    out += g(ins.eagle_up("#b8703c", "#4a2410", "#f4ead2", "#d8a83c", shield=True), 0, 6, 1.12) + circle(0, -34, 9, "#26406c", stroke=gd, sw=1.6)
    out += ins.arc_text("UNITED STATES", 55, 0, 16.5, gd, span=136, weight="800") + ins.arc_text("ARMY", 56, 180, 16.5, gd, span=44, weight="800", inside=True)
    out += "".join(star(*pol(62, a), 4, gd) for a in (84, 98, 112, 126, 140, 220, 234, 248, 262, 276))
    return g(out, 95, 94) + cap("ARMY", 59, 127, 196, 27, R)


def marine():
    return into(ins.egA(0, 0, 1), (-68, -46, 55, 70), (47, 42, 154, 163)) + cap("MARINE CORPS", 24, 178, 189, 24, R)


def navy():
    b = "#2454a0"
    out = circle(0, 0, 68, b, stroke="#5a86c8", sw=2) + circle(0, 0, 43, WHITE) + circle(0, 0, 62, "none", stroke=WHITE, sw=1.4)
    out += g(ins.eagle_up(b, b, WHITE, WHITE, shield=False), 0, -2, .92) + path("M-10 -8H10V6C10 14 4 18 0 20C-4 18 -10 14 -10 6Z", WHITE, stroke=b, sw=1.4) + rect(-10, -8, 20, 7, b) + "".join(rect(x, -1, 2.6, 17, "#d8303c") for x in (-7, -1.3, 4.4))
    out += pen("-26,24 0,33 26,24", b, 3) + ins.arc_text("UNITED STATES", 47.6, 0, 18, WHITE, span=216, family=SANS, weight="800") + ins.arc_text("NAVY", 47.6, 180, 18, WHITE, span=66, family=SANS, weight="800", inside=True)
    return g(out, 91, 97) + cap("NAVY", 62, 120, 202, 26, R)


def air():
    b, gd = "#1f2f7c", "#d8b04a"
    out = circle(0, 0, 74, "#f4f0e4", stroke=gd, sw=5) + circle(0, 0, 52, b, stroke=gd, sw=2) + "".join(star(*pol(46, a), 3.4, WHITE) for a in range(100, 261, 16))
    out += g(ins.eagle_up("#a85a2c", "#5a2a10", "#f4ead2", gd, shield=False), 0, -14, .84) + path("M-18 -4H18V20C18 32 8 36 0 40C-8 36 -18 32 -18 20Z", "#7ab4dc", stroke=gd, sw=2) + path("M-18 -4H18V8H-18Z", gd) + path("M-2 10L8 10L2 20H8L-4 34L-1 23H-8Z", WHITE)
    out += ins.arc_text("DEPARTMENT OF THE AIR FORCE", 58, 0, 11.4, b, span=246, weight="800") + ins.arc_text("MCMXLVII", 58, 180, 9, b, span=54, weight="700", inside=True)
    return g(out, 95, 105) + cap("AIR FORCE", 37, 153, 202, 24, R)


def coast():
    return into(hon.crossed_anchors("#2a55a4", ("#2a55a4", "#d8303c")), (-41, -42, 41, 39), (27, 30, 164, 167)) + cap("COAST GUARD", 19, 175, 194, 24, R)


def space():
    d = into(medals.space_delta(False), (-19, -36, 19, 20), (50, 46, 135, 158))
    return d + cap("UNITED STATES", 47, 139, 177, 8, "#5a5a5e", weight="500") + cap("SPACE FORCE", 26, 160, 199, 21, "#3a3a3e", "Futura,'Avenir Next',sans-serif", "600")


def air_reserve():
    y, b = "#e8d83a", "#2c4a9c"
    out = blob("36,44! 50,50 66,48 94,42! 122,48 138,50 152,44! 158,60 156,80! 158,120 140,150 94,168! 48,150 30,120 32,80! 30,60!", b, stroke=y, sw=5)
    bird = "M4 -10C16 -14 28 -26 34 -40C40 -26 38 -8 26 4C22 14 14 18 8 22L10 34L0 42Z"
    out += g(path(bird, WHITE) + g(path(bird, WHITE), 0, 0, -1, 1) + path("M-8 -8C-10 -22 8 -26 10 -16L18 -12L9 -10L8 4H-8Z", WHITE) + circle(4, -16, 1.6, b) + rect(-9, 2, 18, 18, "#cc2a3c", 3) + path("M-9 8H9V2H-9Z", b), 94, 100)
    out += path("M20 128L44 136C60 158 128 158 144 136L168 128L160 146L166 160C140 180 118 182 94 182C70 182 48 180 22 160L28 146Z", WHITE, stroke=y, sw=5, join="round")
    return out + ins.arc_text("AIR FORCE RESERVE", 150, 180, 12, b, span=42, family=SANS, weight="800", inside=True, cx=94, cy=16) + cap("AIR FORCE", 35, 145, 210, 24, R)


def aviation():
    out = circle(96, 123, 79, "#1d1f8c", stroke="#c9a02c", sw=4)
    wing = "M10 -8C30 -16 52 -24 72 -18C66 -8 56 -4 44 -2C40 4 30 6 20 6L10 10Z"
    for s in (1, -1):
        out += g(path(wing, "#d8b32c", stroke="#6a4c0c", sw=1.6) + path("M16 0C34 -6 52 -10 66 -14M18 5C30 2 38 0 44 -4", "none", stroke="#6a4c0c", sw=1.4), 96, 124, s, 1)
    prop = path("M-4 -6C-12 -22 -10 -40 0 -46C10 -40 12 -22 4 -6L4 6C12 22 10 40 0 46C-10 40 -12 22 -4 6Z", "#f0f0f2", stroke="#7a7c84", sw=1.6) + circle(0, 0, 7, "#d8b32c", stroke="#6a4c0c", sw=1.4)
    f = "'Hoefler Text',Georgia,serif"
    return out + g(prop, 96, 123) + ins.arc_text("UNITED STATES", 57, 0, 17, "#d8b32c", span=128, family=f, weight="800", cx=96, cy=123) + ins.arc_text("ARMY AVIATION", 57, 180, 17, "#d8b32c", span=128, family=f, weight="800", inside=True, cx=96, cy=123)


def noaa():
    dk, gd = "#26365c", "#c9a24a"
    out = circle(0, 0, 60, dk, stroke=gd, sw=3) + circle(0, 0, 43, "#e6d9bd", stroke=gd, sw=2)
    for a in range(-40, 41, 16):
        x, y = pol(41, a, 0, 6)
        out += path(f"M0 10L{x - 3:.0f} {y - 4:.0f}L{x + 3:.0f} {y - 4:.0f}Z", "#d8c08a", opacity=.7)
    wing = "M8 -14C20 -26 34 -28 42 -20C42 -10 34 0 22 4L16 14L12 2Z"
    out += path(wing, "#8a3f2c", stroke="#4a1c12", sw=1.4) + g(path(wing, "#8a3f2c", stroke="#4a1c12", sw=1.4), 0, 0, -1, 1) + path("M-10 -18H10V-4C10 4 4 8 0 10C-4 8 -10 4 -10 -4Z", WHITE, stroke=dk, sw=1) + rect(-10, -18, 20, 8, "#26407e") + "".join(rect(x, -10, 3, 14, "#cc2a3c") for x in (-8, -1.5, 5))
    out += circle(0, 20, 16, "#3f7ab4", stroke=dk, sw=1.4) + blob("-12,14! -4,10 2,16 -4,22 -2,30! -10,28 -14,20!", "#5a9a5c") + blob("4,10! 12,14 14,22 8,28! 4,22 2,16!", "#5a9a5c") + g(ins.eagle_up("#f4f1e6", "#4a1c12", WHITE), 0, -28, .28)
    f = OLDSERIF
    out += ins.arc_text("COMMISSIONED", 47, 0, 11, "#f0e2b8", span=108, family=f, weight="800") + ins.arc_text("NOAA", 47, -98, 11, "#f0e2b8", span=48, family=f, weight="800") + ins.arc_text("CORPS", 47, 98, 11, "#f0e2b8", span=50, family=f, weight="800") + ins.arc_text("★ 1917 ★", 47, 180, 10, "#f0e2b8", span=60, family=f, weight="800", inside=True)
    return g(out, 84, 91) + cap("NOAA CORPS", 24, 146, 174, 21, R)


def usphs():
    b = "#3f78bc"
    a = path("M-3 -36H3V22C14 20 22 12 24 2L18 6L28 -10L34 8L28 6C26 24 14 34 0 38C-14 34 -26 24 -28 6L-34 8L-28 -10L-18 6L-24 2C-22 12 -14 20 -3 22Z", WHITE, stroke=b, sw=1.8) + path("M-14 -28H14V-23H-14Z", WHITE, stroke=b, sw=1.6) + circle(0, -40, 5, "none", stroke=b, sw=2.4)
    st = path("M-1.6 -38H1.6V38H-1.6Z", b) + path("M-10 -34C-2 -40 2 -40 10 -34C4 -30 -4 -30 -10 -34Z", WHITE, stroke=b, sw=1.4) + pen("-7,-24 8,-16 -7,-6 7,4 -6,14 5,22 -3,30", b, 2.4) + pen("7,-24 -8,-16 7,-6 -7,4 6,14 -5,22 3,30", b, 2.4)
    out = circle(0, 0, 62, WHITE, stroke=b, sw=2.4) + circle(0, 0, 42, "#dce9f6", stroke=b, sw=2) + g(a, rotate=42) + g(st, rotate=-42)
    out += ins.arc_text("U.S. PUBLIC HEALTH SERVICE", 47, 0, 14, b, span=258, family=OLDSERIF, weight="700") + ins.arc_text("· 1798 ·", 47, 180, 13, b, span=52, family=OLDSERIF, weight="700", inside=True)
    return g(out, 97, 97) + cap("USPHS", 55, 131, 197, 25, R)


SERVICES = {"U.S. Army": army, "U.S. Marine Corps": marine, "U.S. Navy": navy, "U.S. Air Force": air, "U.S. Coast Guard": coast, "U.S. Space Force": space}
for svc, art in SERVICES.items():
    for word_, line in (("Veteran", "U.S. ARMED FORCES VETERAN"), ("Active Duty", "U.S. ARMED FORCES ACTIVE DUTY"), ("Reserve", "U.S. ARMED FORCES RESERVE"), ("Retired", "U.S. ARMED FORCES RETIRED")):
        if (svc, word_) == ("U.S. Space Force", "Reserve"):
            continue
        oh(f"{svc} {word_}", line, R, size=15)(air_reserve if (svc, word_) == ("U.S. Air Force", "Reserve") else art)
    for suffix, line in (("", "U.S. ARMED FORCES VETERAN"), (" Retired", "U.S. ARMED FORCES RETIRED")):
        oh(f"Women Veterans {svc}{suffix}", "WOMEN VETERANS", R, x=(92, 206), base=135.2, size=11.8, second=(line, 74, 226, 144.6, 11.8))(art)
for word_, line in (("Active Duty", "ACTIVE DUTY"), ("Retired", "RETIRED"), ("Veteran", "VETERAN")):
    oh(f"U.S. Army Aviation {word_}", f"U.S. ARMY AVIATION {line}", N, size=12)(aviation)
    oh(f"NOAA Corps {word_}", f"US UNIFORMED SERVICES {line}", R, size=12.6, weight="500")(noaa)
    oh(f"U.S. Public Health Service {word_}", f"US UNIFORMED SERVICES {line}", R, size=12.6, weight="500")(usphs)
for design, art, line in (("Women Veterans NOAA Corps", noaa, "U.S. UNIFORMED SERVICES VETERAN"), ("Women Veterans NOAA Corps Retired", noaa, "U.S. UNIFORMED SERVICES RETIRED"), ("Women Veterans U.S. Public Health Service", usphs, "U.S. UNIFORMED SERVICES")):
    oh(design, "WOMEN VETERANS", R, x=(96, 204), base=135.2, size=11.6, second=(line, 74 if "VET" in line or "RET" in line else 98, 226 if "VET" in line or "RET" in line else 202, 144.4, 11))(art)


@oh("National Guard", "NATIONAL GUARD", N, size=17)
def national_guard():
    return into(mono(ins.minuteman(), N, WHITE, .62), (-36, -66, 42, 70), (47, 28, 128, 215))


@oh("Army National Guard Retired", "OHIO ARMY NATIONAL GUARD RETIRED", R, size=12)
def army_guard():
    b = "#23307c"
    out = circle(0, 0, 73, b, stroke="#d8303c", sw=4) + circle(0, 0, 50, "#7cc0e2", stroke=WHITE, sw=2) + g(ins.minuteman("#c98a4c", "#4a2c14", "#a86a34", "#8a5426"), -1, 0, .68)
    out += ins.arc_text("ARMY NATIONAL GUARD", 55, 0, 15, WHITE, span=212, family=SANS, weight="800") + "".join(star(*pol(61, a), 7, WHITE) for a in (130, 155, 180, 205, 230))
    return g(out, 92, 127)


@oh("Air National Guard Retired", "OHIO AIR NATIONAL GUARD RETIRED", N, size=12)
def air_guard():
    y, b = "#e0c43a", "#2a6cb4"
    out = blob("32,50! 46,56 62,54 88,48! 114,54 130,56 144,50! 150,66 148,84! 150,122 134,150 88,170! 42,150 26,122 28,84! 26,66!", WHITE, stroke=y, sw=4)
    out += g(mono(ins.minuteman(), b, WHITE, .62), 86, 104, .68) + "".join(path(f"M{x} {y_}l3 -14l3 14l10 8l-10 0l-3 8l-3 -8l-10 0Z", b) for x, y_ in ((44, 78), (118, 74), (128, 98)))
    out += path("M18 128L40 138C58 160 118 160 136 138L158 128L150 146L156 158C132 176 112 178 88 178C64 178 44 176 20 158L26 146Z", WHITE, stroke=y, sw=3.4, join="round")
    return out + ins.arc_text("AIR NATIONAL GUARD", 150, 180, 11.4, b, span=42, family=SANS, weight="700", inside=True, cx=88, cy=12)


# ------------------------------------------------------------------ medals

def award(name, x0, x1, y0, y1, v=False, foot=None, body=None):
    """A medal from medals.py hung between y0 and y1, about x0 to x1 wide."""
    feet = {"af_commend": 57.4, "af_cross": 60.2, "air_medal": 63.1, "dsc": 64, "bronze_star": 54.4, "combat_af": 58.2, "dfc": 62, "navy_cross": 62.5, "purple_heart": 62.3, "silver_star": 58, "cg_cross": 61, "ohio_cross": 63}
    f = foot or feet.get(name, 57.2)
    s = (y1 - y0) / f
    return g(body or medals.medal(name, 0, 0, 1, v), (x0 + x1) / 2, y0, round(s, 3))


def lines(cx, rows, fill=N, size=15, family="'Arial Black','Helvetica Neue',Arial,sans-serif"):
    """Caption lines (text, width, baseline) centred on cx."""
    return "".join(cap(t, cx - w / 2, cx + w / 2, b, size, fill, family) for t, w, b in rows)


def cg_cross():
    """The Coast Guard Cross: a gold cross with rounded arms, an eagle on a disc."""
    c, d, l_ = GOLD, GOLD_D, GOLD_L
    arm = path("M-3 -4C-4 -9 -9 -9 -8 -13C-7 -16.6 -3.4 -15.6 0 -18C3.4 -15.6 7 -16.6 8 -13C9 -9 4 -9 3 -4Z", c, stroke=d, sw=.7) + circle(0, -11.4, 2, l_, stroke=d, sw=.4)
    rib = ins.ribbon([("#14245c", 8), (WHITE, 1), ("#14245c", 1.4), ("#e8662c", 6), ("#14245c", 1.4), (WHITE, 1), ("#14245c", 8)], 27, 0, 15, 8, 27)
    return rib + ins._loop(28, c, d) + g(spin(arm, 4) + spin(path("M-1.6 -6L0 -14L1.6 -6Z", l_, stroke=d, sw=.5), 4, 45) + circle(0, 0, 6.6, c, stroke=d, sw=.7) + g(ins.eagle_up("#8a6420", d, l_, c, shield=True), 0, .4, .13), 0, 43.4)


def cg_medal():
    """The Coast Guard Medal: an eight-sided gold medal with a wreath, on pale blue, white and red."""
    rib = ins.ribbon([("#5cc4e0", 5)] + [("#d8485c", 1), (WHITE, 1)] * 4 + [("#d8485c", 1), ("#5cc4e0", 4)] + [("#d8485c", 1), (WHITE, 1)] * 4 + [("#d8485c", 1), ("#5cc4e0", 5)], 27, 0, 15, 8, 27)
    return rib + ins._loop(28, GOLD, GOLD_D) + g(medals.octagon(circle(0, 0, 9.4, "none", stroke=GOLD_D, sw=.7) + medals.anchors(.16, GOLD_D, GOLD_L) + circle(0, 0, 4, GOLD_L, stroke=GOLD_D, sw=.5) + rect(-2, -2, 4, 4, GOLD_D), GOLD, GOLD_D), 0, 43.4)


def ohio_cross():
    """The Ohio Cross: an eight-pointed bronze cross and wreath on a broad blue ribbon."""
    b, d, l_ = "#6a4a40", "#2a1a16", "#a07e70"
    out = path("M-16 0H16V21L8 31H-8L-16 21Z", "#2b2f9c", stroke="#14163f", sw=.8) + path("M-13 2V20L-7 28M13 2V20L7 28", "none", stroke="#5a60c8", sw=1) + path("M-9 31L-6 27H6L9 31L5 33H-5Z", b, stroke=d, sw=.6)
    arm = path("M-4 -7L-9 -19L-3 -16.6L0 -19L3 -16.6L9 -19L4 -7Z", b, stroke=d, sw=.8, join="round")
    out += g(spin(arm, 4) + spin(path("M-1.4 -8L0 -17L1.4 -8Z", l_, stroke=d, sw=.5), 4, 45) + circle(0, 0, 11, b, stroke=d, sw=.8) + "".join(g(oval(1.1, 2.2, l_), *pol(9, a), rotate=a + 60) for a in range(0, 360, 24)) + circle(0, 0, 6.6, l_, stroke=d, sw=.7) + path("M-4 2C-2 -2 2 -3 4 -1L3 3H-4Z", d), 0, 46)
    return out


V = "FOR VALOR"
for args in (
        ("Air Force Commendation Medal for Valor", V, ("af_commend", 63, 124, 25, 155), 93, (("AIR FORCE", 92, 174), ("COMMENDATION", 134, 191), ("MEDAL", 58, 207))),
        ("Air Force Cross", V, ("af_cross", 45, 117, 23, 161), 80, (("AIR FORCE", 109, 184), ("CROSS", 68, 205))),
        ("Air Medal", "AIR MEDAL", ("air_medal", 38, 118, 23, 199), 0, ()),
        ("Air Medal for Valor", V, ("air_medal", 45, 114, 26, 181, True), 79, (("AIR MEDAL", 104, 201),)),
        ("Airman's Medal", "FOR HEROISM", ("airmans", 66, 139, 28, 181), 103, (("AIRMAN'S MEDAL", 146, 201),)),
        ("Army Commendation Medal with V Device", V, ("army_commend", 61, 126, 25, 161, True), 93, (("ARMY", 40, 178), ("COMMENDATION", 114, 194), ("MEDAL", 48, 209))),
        ("Army Distinguished Service Cross", V, ("dsc", 42, 121, 31, 181), 81, (("DISTINGUISHED", 106, 196), ("SERVICE CROSS", 106, 210))),
        ("Army of Occupation Medal", "ARMY OF OCCUPATION MEDAL", ("occupation", 52, 133, 24, 196), 0, ()),
        ("Bronze Star Medal", "COMBAT VETERAN", ("bronze_star", 60, 127, 20, 168), 93, (("BRONZE STAR", 150, 192),)),
        ("Bronze Star with V Device", V, ("bronze_star", 59, 128, 20, 168, True), 94, (("BRONZE STAR", 160, 192),)),
        ("Coast Guard Commendation Medal with V Device", V, ("cg_commend", 50, 118, 19, 152, True), 89, (("COAST GUARD", 120, 172), ("COMMENDATION", 138, 189), ("MEDAL", 67, 206))),
        ("Distinguished Flying Cross", "DFC MEDAL RECIPIENT", ("dfc", 51, 130, 31, 203), 0, ()),
        ("Distinguished Flying Cross with V Device", V, ("dfc", 60, 141, 12, 186, True), 98, (("DISTINGUISHED FLYING CROSS", 158, 202),)),
        ("Global War on Terrorism Afghanistan", "GLOBAL WAR ON TERRORISM", ("afghanistan", 52, 129, 43, 204), 0, ()),
        ("Global War on Terrorism Expeditionary", "GLOBAL WAR ON TERRORISM", ("gwot_exp", 38, 127, 26, 207), 0, ()),
        ("Global War on Terrorism Iraq", "GLOBAL WAR ON TERRORISM", ("iraq", 53, 131, 44, 203), 0, ()),
        ("Global War on Terrorism Service", "GLOBAL WAR ON TERRORISM", ("gwot_service", 53, 132, 44, 203), 0, ()),
        ("Korea Defense Service Medal", "KOREA DEFENSE", ("korea_defense", 51, 139, 33, 216), 0, ()),
        ("Marine Corps Expeditionary Medal", "VETERAN", ("mc_exp", 62, 127, 23, 156), 93, (("MARINE CORPS", 124, 172), ("EXPEDITIONARY", 134, 189), ("MEDAL", 56, 205))),
        ("Navy and Marine Corps Medal", "FOR HEROISM", ("navy_marine", 57, 133, 32, 194), 94, (("NAVY AND MARINE", 124, 206), ("CORPS MEDAL", 96, 219))),
        ("Navy Cross", V, ("navy_cross", 45, 121, 15, 182), 84, (("NAVY CROSS", 138, 202),)),
        ("Navy Expeditionary Medal", "VETERAN", ("navy_exp", 59, 121, 30, 158), 89, (("NAVY", 44, 180), ("EXPEDITIONARY", 128, 197), ("MEDAL", 56, 213))),
        ("Navy and Marine Corps Commendation Medal with V Device", V, ("navy_commend", 62, 128, 28, 162, True), 96, (("NAVY/MARINE CORPS", 168, 179), ("COMMENDATION", 132, 196), ("MEDAL", 58, 213))),
        ("Navy Occupation Service Medal", "NAVY OCCUPATION SERVICE MEDAL", ("occupation", 52, 133, 30, 200), 0, ()),
        ("Operation Inherent Resolve", "OPERATION INHERENT RESOLVE", ("inherent", 39, 120, 32, 200), 0, ()),
        ("Silver Star Medal", "COMBAT VETERAN", ("silver_star", 50, 120, 33, 188), 86, (("SILVER STAR", 136, 206),)),
        ("Joint Service Commendation Medal with V Device", V, ("joint_commend", 59, 135, 26, 174, True), 98, (("JOINT SERVICE", 88, 189), ("COMMENDATION MEDAL", 134, 203))),
        ("Combat Action Medal", "COMBAT VETERAN", ("combat_af", 51, 123, 33, 181), 85, (("COMBAT ACTION MEDAL", 104, 195),))):
    design, line, m, cx, rows = args
    n_ = len(rows)
    small_ = design in ("Combat Action Medal", "Distinguished Flying Cross with V Device", "Navy and Marine Corps Medal", "Joint Service Commendation Medal with V Device")
    size_ = 10.4 if small_ else 13 if n_ > 1 else 17
    pic = award(*m) + (lines(cx, rows, INK if design == "Combat Action Medal" else N, size_) if rows else "")
    oh(design, line, R, chars="PRV981" if design == "Bronze Star with V Device" else None, weight="500" if line.startswith(("DFC", "GLOBAL", "NAVY O")) else "700", size={"FOR VALOR": 17, "GLOBAL WAR ON TERRORISM": 16}.get(line))(still(pic))

oh("Global War on Terrorism Civilian Service", "GLOBAL WAR ON TERRORISM", R, weight="500", size=16)(still(award(
    "gwot_civ", 53, 129, 43, 206, body=ins.ribbon(ins._mirror([("#7ab4dc", 4), ("#d8485c", 2), ("#7ab4dc", 1), (INK, 6)], [("#ecd23a", 9)]), 27, 0, 15, 8, 27) + ins._loop(28, "#b08a3c", GOLD_D) + g(medals.coin(medals.spread_eagle(1.1, "#d8b060", GOLD_D), "#b08a3c", GOLD_D, "#e0bc6c"), 0, 43.4))))
oh("Coast Guard Cross", V, R, size=17)(still(award("cg_cross", 0, 172, 30, 173, body=cg_cross()) + lines(90, (("COAST GUARD", 152, 196), ("CROSS", 72, 218)), size=18)))
oh("Coast Guard Medal", "FOR HEROISM", R)(still(award("cg_medal", 65, 135, 30, 169, body=cg_medal()) + lines(100, (("COAST GUARD", 140, 188), ("MEDAL", 66, 209)), size=17)))
oh("Ohio Cross", "Ohio Cross Medal Recipient", "#23489c", size=13.4)(still(award("ohio_cross", 38, 133, 36, 208, body=ohio_cross())))
oh("Purple Heart", "COMBAT WOUNDED", R)(still(award("purple_heart", 50, 108, 32, 158) + cap("PURPLE HEART", 26, 129, 182, 16, "#6a3a9c", weight="500")))
oh("Kosovo Veteran", "VETERAN", R)(still(award("kosovo", 57, 131, 26, 181) + cap("KOSOVO", 41, 138, 206, 25, R)))
oh("Former Prisoner of War", "VETERAN", R)(still(award("pow", 56, 133, 26, 189) + cap("PRISONER OF WAR", 27, 160, 206, 17, R)))


def moh(kind):
    b, dk = "#2a7cc8", "#1c5a9c"
    out = blob("37,20! 60,26 100,20! 140,26 163,20! 160,40 152,76! 144,82 130,76! 66,76! 54,82 48,76! 40,44!", b, stroke=dk, sw=1.6) + rect(66, 28, 68, 70, "#3f94dc", 14, stroke=dk, sw=1.6)
    out += "".join(star(x, y, 5, WHITE) for x, y in ((100, 38), (80, 44), (120, 44), (100, 54), (76, 60), (124, 60), (90, 70), (110, 70), (100, 84), (82, 82), (118, 82), (90, 48), (110, 48)))
    # the pendant below the neck pad, from the shared medal
    full = {"army": ins._m_moh_army, "navy": ins._m_moh_navy, "air": ins._m_moh_air}[kind]()
    return into(full, *{"army": ((-14.8, 21, 14.5, 60.4), (62, 94, 138, 206)), "navy": ((-17.5, 21, 17.5, 61.7), (58, 94, 142, 206)), "air": ((-16.6, 21, 16.6, 61.6), (60, 94, 140, 206))}[kind]) + out


def faded_flag(k):
    """The Medal of Honor plates' own sheet: a pale flag behind everything."""
    out = "".join(path(f"M0 {y}C60 {y - 18} 130 {y + 16} 190 {y - 4}S290 {y - 12} 304 {y - 6}V{y + 12}C250 {y + 2} 240 {y + 10} 190 {y + 14}S70 {y + 2} 0 {y + 18}Z", "#e8a898", opacity=.28) for y in range(16, 160, 34))
    return out + "".join(star(x, y, r, WHITE, opacity=.7) for x, y, r in ((22, 92, 9), (52, 112, 8), (18, 128, 8), (86, 96, 7), (100, 124, 9)))


for kind_, design in (("army", "Medal of Honor (Army)"), ("navy", "Medal of Honor (Navy)"), ("air", "Medal of Honor (Air Force)")):
    oh(design, "MEDAL OF HONOR", R, face=lambda k: k.lin([(0, "#f6efe0"), (.55, "#f2efe6"), (1, "#d4e6e2")], x2=.3, y2=1), back=faded_flag)(still(moh(kind_)))


# ------------------------------------------------------------------ badges

def _gray_star(x, y, r=8):
    return star(x, y, r, "#a9adb3", stroke="#5a5e66", sw=1)


def cib(stars=0):
    out = into(ok_art.cib("#2f9ad8"), (-33, -15, 33, 15.5), (15, 78, 179, 152)) + "".join(_gray_star(x, 73 if stars < 2 else 75, 7) for x in ((97,) if stars == 1 else (84, 110) if stars == 2 else ()))
    t = {0: "COMBAT INFANTRY 1ST", 1: "COMBAT INFANTRY 2ND", 2: "COMBAT INFANTRY 3RD"}[stars]
    return out + cap(t, *((40, 152, 166, 9) if not stars else (60, 134, 166, 6.6)), "#5a5e66", weight="700")


for n_, design in enumerate(("Combat Infantryman Badge", "Combat Infantryman Badge 2nd Award", "Combat Infantryman Badge 3rd Award")):
    oh(design, "COMBAT INFANTRYMAN BADGE", N, size=13.6)(still(cib(n_)))


def cmb(stars=()):
    out = into(medals.combat_medical(), (-31, -19.8, 31, 22.7), (28, 72, 162, 166)) + "".join(_gray_star(x, y) for x, y in stars)
    return out + cap("COMBAT MEDICAL BADGE", 34, 158, 190, 11, INK)


for design, st in (("Combat Medical Badge", ()), ("Combat Medical Badge 2nd Award", ((95, 70),)), ("Combat Medical Badge 3rd Award", ((95, 70), (95, 168))), ("Combat Medical Badge 4th Award", ((95, 70), (28, 120), (162, 120)))):
    oh(design, "COMBAT VETERAN", R)(still(cmb(st)))
oh("Combat Action Badge", "COMBAT VETERAN", R)(still(into(ok_art.cab("#8d9198", "#d9dce0", "#26282e"), (-31.8, -18.7, 31.8, 19.4), (13, 60, 156, 138)) + cap("COMBAT ACTION BADGE", 16, 151, 151, 11, N)))
oh("U.S. Paratrooper", "U.S. PARATROOPER", R, weight="500", size=17)(still(into(medals.jump_wings(), (-44, -18.6, 44, 31), (20, 49, 167, 132)) + cap("PARACHUTIST", 19, 167, 180, 20, INK, style="italic")))


# ------------------------------------------------------------------ campaign ribbons and flags

SW = [("#17161a", 2.4), ("#ecc8b8", 9), ("#ffffff", 2), (N, 3), ("#ffffff", 2.6), ("#cc2a3c", 3), ("#ffffff", 1.6), ("#ecc8b8", 8), ("#1f7a46", 5)]
STRIPES = {
    "vietnam": ins._mirror([("#1f7a46", 6), ("#ecc92c", 16), ("#cc2a3c", 4), ("#ecc92c", 5), ("#cc2a3c", 4)], [("#ecc92c", 7)]),
    "korea": ins._mirror([(WHITE, 2), ("#4aaee4", 28)], [(WHITE, 9)]),
    "gulf": ins._mirror(SW, [("#17161a", 4)]),
    "defense": ins._mirror([("#d8242e", 22), (WHITE, 1.4), ("#2a4a9c", 1.4), (WHITE, 1.4), ("#d8242e", 1.4)], [("#e8c42c", 13)]),
    "exp": ins._mirror([("#1f7a46", 4), ("#ecd92c", 6), ("#17161a", 6), ("#6ab0e0", 13), (N, 2.4), (WHITE, 2.4)], [("#d8242e", 3)]),
    "car": [("#1c4a9c", 15), ("#f0d62c", 16), ("#a81c2c", 2), ("#f0d62c", 2), (WHITE, 2), ("#1c4a9c", 2), ("#f0d62c", 17), ("#b81c2c", 15)],
    "car_cg": [("#1f2f7c", 11), ("#f0d62c", 14), ("#d8303c", 2), (WHITE, 2), ("#1f2f7c", 3), (WHITE, 2), ("#d8303c", 2), ("#f0d62c", 14), ("#d8303c", 10)],
}


def bar(name, x0, y0, x1, y1, star_=False):
    out = ins.bar(x0, y0, x1 - x0, y1 - y0, STRIPES[name], edge="#8a8d94", sw=1.4)
    return out + (star((x0 + x1) / 2, (y0 + y1) / 2 + 1, 13, "#d9a83c", stroke="#6a4c0c", sw=1.2) if star_ else "")


for design, line, art in (
        ("Vietnam Veteran", "VETERAN", bar("vietnam", 14, 65, 156, 105) + cap("VIETNAM", 21, 151, 138, 35, R)),
        ("Korea Veteran", "VETERAN", bar("korea", 14, 62, 158, 103) + cap("KOREA", 32, 136, 138, 34, R)),
        ("Korea Veteran with Service Star", "VETERAN", bar("korea", 17, 63, 157, 102, True) + cap("KOREA", 32, 135, 137, 33, R)),
        ("Persian Gulf Veteran", "VETERAN", bar("gulf", 15, 62, 156, 102) + cap("PERSIAN", 19, 149, 136, 35, R) + cap("GULF", 45, 124, 171, 35, R)),
        ("Persian Gulf Veteran with Service Star", "VETERAN", bar("gulf", 15, 62, 156, 102, True) + cap("PERSIAN", 19, 149, 136, 35, R) + cap("GULF", 45, 124, 171, 35, R)),
        ("National Defense Service Medal", "NATIONAL DEFENSE", bar("defense", 15, 63, 156, 103) + cap("NATIONAL", 34, 137, 138, 35, R) + cap("DEFENSE", 38, 134, 174, 35, R)),
        ("National Defense Service Medal with Service Star", "NATIONAL DEFENSE", bar("defense", 15, 63, 156, 103, True) + cap("NATIONAL", 31, 139, 138, 35, R) + cap("DEFENSE", 35, 135, 174, 35, R)),
        ("Armed Forces Expeditionary Medal", "VETERAN", bar("exp", 20, 57, 176, 101) + cap("EXPEDITIONARY", 20, 176, 137, 37, R) + cap("FORCE", 59, 134, 175, 37, R)),
        ("Armed Forces Expeditionary Medal with Service Star", "VETERAN", bar("exp", 20, 57, 176, 101, True) + cap("EXPEDITIONARY", 20, 176, 137, 37, R) + cap("FORCE", 59, 134, 175, 37, R)),
        ("Combat Action Ribbon", "COMBAT VETERAN", bar("car", 17, 74, 174, 116) + cap("COMBAT ACTION RIBBON", 17, 176, 140, 12.6, N)),
        ("Coast Guard Combat Action Ribbon", "COMBAT VETERAN", bar("car_cg", 30, 69, 170, 108) + cap("COAST GUARD", 52, 147, 129, 12.6, N) + cap("COMBAT ACTION RIBBON", 19, 179, 148, 12.6, N)),
        ("U.S. Marine Corps Vietnam Veteran", "VIETNAM VETERAN", marine())):
    oh(design, line, R)(still(art))


def flag():
    """The flag streaming up and to the right, as the conflict plates print it."""
    return g(ins.wave(0, 0, 128, 66, .13, .2, .92, "#cc2a3c", WHITE, "#2f5c9c", .44, True, .16), 14, 82, rotate=-14)


for design, word_, x0, x1, b in (("Grenada Veteran", "GRENADA", 18, 157, 187), ("Korea Veteran During Conflict", "KOREA", 45, 141, 182), ("Lebanon Veteran", "LEBANON", 22, 157, 193), ("Panama Veteran", "PANAMA", 31, 149, 192),
                                 ("Somalia Veteran", "SOMALIA", 33, 162, 170), ("Vietnam Veteran During Conflict", "VIETNAM", 32, 154, 182)):
    oh(design, "VETERAN", R)(still(g(flag(), 0, 0 if b > 175 else -12) + cap(word_, x0, x1, b, 32, R)))


@oh("Pearl Harbor Survivor", "PEARL HARBOR", N, size=17)
def pearl():
    return g(pearl_harbor("#1f4f94", WHITE, ("PEARL HARBOR SURVIVORS", "DEC. 7, 1941")), 88, 116, 2.27)
