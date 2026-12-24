"""Delaware's military and veterans' plates: navy with a gold rim (see org() in
de.py), the medals and service seals redrawn in the plate's one gold ink."""

import clubs
import insignia as ins
import medals
import ok_art
from clubs import mono
from de import NAVY, GOLD, ROUND, WHITE, WIDE, arms, de, delaware, holes, number, org, rim, state, sticker
from de_orgs import disc, ink
from kit import SANS, circle, ellipse, g, line, path, rect, star
from lettering import lab
from newengland import INK, put


def seal(kind, foot="RETIRED", cx=41, cy=66, r=29):
    """A service seal in gold line on navy, RETIRED curving below."""
    def paint(a, b):
        o = g(mono(ins.seal(kind, 0, 0, r), b, a, .42, .42), cx, cy) + circle(cx, cy, r, "none", stroke=a, sw=1.4)
        return o + (ins.arc_text(foot, r + 9, 180, 8, a, cx=cx, cy=cy, family=SANS, weight="700", span=64, inside=True) if foot else "")
    return paint


def striped(n=4):
    """A ribbon in gold with navy stripes, 28 wide, narrowing to its ring; hangs from y=0 to 30."""
    def paint(a, b):
        return path("M-14 0H14V20L4 31H-4L-14 20Z", b, stroke=a, sw=1.6) + "".join(rect(-14 + 28 * (i + .5) / n - 1.5, 1, 3, 21, a) for i in range(n))
    return paint


def hung(pendant, cx=39, y=32, s=1.0, n=4):
    """A medal: the striped ribbon over a pendant(a, b) whose top is at y=31."""
    return lambda a, b: g(striped(n)(a, b) + pendant(a, b), cx, y, s)


def hexagon(a, b):
    return path("M0 32L17 42V61L0 71L-17 61V42Z", b, stroke=a, sw=2) + g(medals.spread_eagle(1.25, a, b), 0, 50) + path("M-8 60Q0 65 8 60", "none", stroke=a, sw=1.6)


def five(body=None):
    return lambda a, b: star(0, 52, 21, b, stroke=a, sw=2) + star(0, 52, 13, a) + (body(a, b) if body else star(0, 52, 5, b))


def compass(a, b):
    return "".join(g(path("M0 0L-5 -10L0 -20L5 -10Z", b, stroke=a, sw=1.4), 0, 52, 1, rotate=r) for r in range(0, 360, 45)) + circle(0, 52, 6, a)


def flying(a, b):
    return "".join(g(path("M-5 -4L-7 -18H7L5 -4Z", b, stroke=a, sw=1.5), 0, 52, 1, rotate=r) for r in (0, 90, 180, 270)) + "".join(g(path("M0 0C-4 -6 -3 -14 0 -19C3 -14 4 -6 0 0Z", a), 0, 52, 1, rotate=r) for r in (45, 135, 225, 315)) + circle(0, 52, 4, b, stroke=a, sw=1.2)


def service_cross(a, b):
    arm = path("M-4 -5L-7 -14L-3 -19L0 -21L3 -19L7 -14L4 -5Z", b, stroke=a, sw=1.5)
    return "".join(g(arm, 0, 53, 1, rotate=r) for r in (0, 90, 180, 270)) + g(medals.spread_eagle(.9, a, b), 0, 52)


def navy_cross(a, b):
    arm = path("M-5 -5C-7 -10 -10 -14 -9 -19H9C10 -14 7 -10 5 -5Z", b, stroke=a, sw=1.6)
    return "".join(g(arm, 0, 52, 1, rotate=r) for r in (0, 90, 180, 270)) + circle(0, 52, 9, b, stroke=a, sw=1.4) + path("M-6 53H6L4 57H-4ZM0 45V53M-4 47V53M4 47V53", a, stroke=a, sw=1)


def coin(body):
    return lambda a, b: circle(0, 50, 18, b, stroke=a, sw=2) + circle(0, 50, 14.6, "none", stroke=a, sw=.8) + g(body(a, b), 0, 50)


def tank(a, b):
    return path("M-11 5C-12 1 12 1 11 5C10 9 -10 9 -11 5ZM-6 1V-3H5V1ZM5 -2H13", a, stroke=a, sw=1) + path("M-10 -7Q0 -12 10 -7", "none", stroke=a, sw=1.2)


def eagle_up(a, b):
    return medals.spread_eagle(1.1, a, b)


def lion_sun(a, b):
    return "".join(g(line(0, -4, 0, -11, a, 1.2), 0, 2, 1, rotate=r) for r in range(-90, 91, 22)) + path("M-10 3H10V6H-10ZM-6 6V11M6 6V11", a, stroke=a, sw=1.4)


VAL = "Commendation for Valor (%s)"
org("Retired Military (Air Force)", "RM", 4, 87, 279, seal("air"))
org("Retired Military (Navy)", "RM", 4, 94, 272, seal("navy"), old=True)
org("Combat Infantry Badge", "CIB ", 3, 92, 280, lambda a, b: put(ok_art.cib("#38d8e0", "#c8ccd2", "#1c2c3c"), (-33, -12, 66, 24), 47, 74, w=76), top="COMBAT INFANTRY BADGE", top_w=158)
org(VAL % "Air Force", "V", 5, 81, 276, hung(hexagon, 39, 34, .94, 3), "AIR FORCE COMMENDATION MEDAL", 172)
org(VAL % "Air Medal", "V", 5, 80, 275, hung(compass, 38, 33, .94, 3), "AIR MEDAL", 64)
org("American Legion", "AL", 4, 87, 279, lambda a, b: g(clubs.ring("AMERICAN", "LEGION", 32, 21, b, a, a, rim=a, size=8, spans=(120, 90)), 42, 72) + star(42, 72, 18, b) + lab(42, 77, "US", 12, a, 14, WIDE, "900") + "".join(g(rect(-1, -36, 2, 4, a), 42, 72, 1, rotate=r) for r in range(0, 360, 12)))
org("Retired Military (Army)", "RM", 4, 84, 280, seal("army"))
org(VAL % "Army", "V", 5, 81, 276, hung(hexagon, 41, 32, .96, 5), "ARMY COMMENDATION MEDAL", 176)
org(VAL % "Bronze Star", "V", 5, 80, 275, hung(five(), 39, 32, .98, 3), "BRONZE STAR", 72)
org("Bronze Star without Valor", "M ", 5, 84, 279, hung(five(), 38, 32, .98, 3), "BRONZE STAR", 72)
org("Retired Military (Coast Guard)", "RM", 4, 86, 280, lambda a, b: put(mono(medals.coast_ring("#222222"), a, b), (-33, -33, 66, 66), 41, 62, w=58) + ins.arc_text("RETIRED", 38, 180, 8, a, cx=41, cy=66, family=SANS, weight="700", span=64, inside=True))
org("Delaware Veterans", "DV ", 4, 90, 286, disc("DELAWARE", "VETERANS", lambda a, b: put(ok_art.militia(a, b), (3, 2, 28, 59), 0, 0, h=36), 30, False, 6.4, (120, 110), 41, 71))
org("Disabled American Veterans", "DAV", 4, 56, 289, lambda a, b: circle(35, 72, 22.6, WHITE, stroke=a, sw=1.2) + arms(35, 72, 30) + ins.arc_text("GREAT SEAL OF THE STATE OF DELAWARE", 18.4, 0, 3.4, INK, cx=35, cy=72, family=SANS, weight="700", span=290))
org(VAL % "Flying Cross", "V", 5, 80, 275, hung(flying, 39, 32, .98, 5), "DISTINGUISHED FLYING CROSS", 174)
org(VAL % "Service Cross", "V", 5, 80, 275, hung(service_cross, 39, 32, .98, 2), "DISTINGUISHED SERVICE CROSS", 164)
org("Gold Star Family", "GS", 3, 103, 258, lambda a, b: star(47, 71, 34, a) + "".join(g(path("M0 0L0 -34L7.6 -10.5Z", b, opacity=.35), 47, 71, 1, rotate=i * 72) for i in range(5)), "Gold Star Family", 108)


def saluting(a, b):
    """A figure saluting with a flag round the shoulders."""
    o = path("M31 48C31 40 45 40 46 48L48 50H30Z", a) + path("M33 50H44C45 56 42 60 38 60C35 59 33 55 33 50Z", a)
    o += path("M24 66C28 60 34 59 40 60C48 60 54 64 55 72L56 90C50 88 40 84 24 70Z", a) + path("M26 66L20 56L33 51", "none", stroke=a, sw=4.4, join="round") + path("M27 82H50L49 112H41L39 92L36 112H29Z", a) + path("M27 113H37M40 113H51", "none", stroke=a, sw=2.4)
    return o + "".join(path(f"M{28 + i * 4} {71 + i * 2.4}L{54 + i * .3} {76 + i * 4.4}", "none", stroke=b, sw=1.4) for i in range(4)) + "".join(circle(x, y, .9, b) for x, y in ((32, 64), (37, 63), (42, 65), (35, 68), (40, 69), (46, 68)))


org("Honorably Discharged Veterans", "MV ", 4, 69, 282, saluting, "HONORABLY DISCHARGED VETERAN", 180)
org("Honoring Veterans", "HV ", 4, 77, 280, lambda a, b: state(24, 22, 98, a) + g(path("M-3 -30C-3 -37 7 -37 7 -30L9 -28H-5ZM-2 -28H6C6 -23 4 -21 2 -21C0 -21 -2 -23 -2 -28ZM-7 -18C-3 -21 8 -21 11 -18V0H9L8 22H3L2 4L0 22H-5L-6 0H-8Z", a, stroke=b, sw=1.4) + path("M-7 -16L-12 -24L-3 -28", "none", stroke=b, sw=4) + path("M-7 -16L-12 -24L-3 -28", "none", stroke=a, sw=2), 52, 86, 1), top="I SUPPORT VETERANS", top_w=160)
org("Korean War Veteran", "KWV", 3, 81, 278, disc("KOREAN WAR VETERANS", "1950 - 1953", lambda a, b: g(striped(3)(a, b) + circle(0, 42, 11, b, stroke=a, sw=2) + path("M-6 42H6M-5 39Q0 34 5 39", "none", stroke=a, sw=1.6), 0, -16, .56), 31, False, 5.4, (210, 90), 38, 74))
org("Retired Military (Marines)", "RM", 4, 88, 279, lambda a, b: put(mono(ins.egA(0, 0, 1), a, b, .5), (-68, -46, 123, 116), 42, 64, w=60) + ins.arc_text("RETIRED", 38, 180, 8, a, cx=38, cy=66, family=SANS, weight="700", span=64, inside=True))
org("Marine Corps League", "MCL", 3, 90, 279, disc("MARINE CORPS LEAGUE", "SEMPER FIDELIS", lambda a, b: put(mono(ins.egA(0, 0, 1), a, b, .5), (-68, -46, 123, 116), 0, 0, w=33), 31, False, 5.8, (190, 130), 45, 74))


def captive(design, word):
    """The Missing-in-Action and Prisoner of War plates: the state arms, four digits over two words."""
    @de(design)
    def paint(k):
        k.face = GOLD
        k.add(rect(9, 8.5, 282, 133, NAVY, rx=7), arms(64, 78, 96))
        k.over(lab(153, 25.6, "THE FIRST STATE", 15.4, GOLD, 150, ROUND, "700"))
        number(k, "", 4, 138, 240, GOLD, 32, 50, 6.8, .8)
        k.over(lab(158, 110, "EX", 21, GOLD, 40, WIDE, "900"), lab(236, 110, word, 28, GOLD, 82, WIDE, "900"))
        delaware(k, GOLD)
        holes(k)
        sticker(k, GOLD, NAVY, 262, 113, 29.4, 29)
    return paint


captive("Missing-in-Action", "MIA")
captive("Prisoner of War", "POW")


def guard(a, b):
    plane = path("M-3 -34C-3 -40 3 -40 3 -34V-14L30 -10V-4L3 -4L2 18L12 23V27L0 25L-12 27V23L-2 18L-3 -4L-30 -4V-10L-3 -14Z", b, stroke=a, sw=1.8, join="round") + "".join(path(f"M{x} -16V-4", "none", stroke=a, sw=3) for x in (-20, -12, 12, 20))
    return g(plane, 40, 50, .82, rotate=52) + put(ok_art.militia(a, b), (3, 2, 28, 59), 44, 92, h=52)


org("Delaware National Guard", "NG", 4, 77, 268, guard, stacked=True)
org(VAL % "Navy", "V", 5, 80, 275, hung(hexagon, 39, 32, .96, 2), "NAVY COMMENDATION MEDAL", 174)
org(VAL % "Navy Cross", "V", 5, 80, 275, hung(navy_cross, 39, 32, .98, 1), "NAVY CROSS", 74)
org(VAL % "Operation Desert Storm", "ODS ", 3, 76, 268, hung(coin(tank), 40, 32, 1.04, 5), "Operation Desert Storm", 154)
org(VAL % "Operation Enduring Freedom", "OEF ", 3, 80, 280, hung(coin(eagle_up), 41, 26, 1.12, 3), "Operation Enduring Freedom", 190)
org(VAL % "Operation Iraqi Freedom", "OIF ", 3, 86, 269, hung(coin(lion_sun), 39, 34, 1.06, 4), "Operation Iraqi Freedom", 158)
org("Survivors of Pearl Harbor", "PHS", 3, 96, 283, lambda a, b: circle(50, 72, 37, "#48d4dc", stroke=WHITE, sw=1.4) + circle(50, 72, 27, "#5ce0e4", stroke=a, sw=1) + ins.arc_text("PEARL HARBOR SURVIVOR", 29.6, 0, 6, "#2a3f5c", cx=50, cy=72, family=SANS, weight="700", span=190) + ins.arc_text("DECEMBER 7, 1941", 29.6, 180, 6, "#2a3f5c", cx=50, cy=72, family=SANS, weight="700", span=120, inside=True) + g(medals.spread_eagle(2.3, "#b38a3c", "#5a4014"), 50, 72), "PEARL HARBOR SURVIVOR", 172)
org("Purple Heart", "PH", 4, 86, 272, lambda a, b: path("M12 76A32 40 0 1 1 76 76A32 40 0 1 1 12 76Z", "#dfe2ea") + ins.arc_text("COMBAT", 22, 0, 7, "#23263c", cx=44, cy=66, family=SANS, weight="700", span=96) + ins.arc_text("WOUNDED", 23, 180, 7, "#23263c", cx=44, cy=87, family=SANS, weight="700", span=104, inside=True) + g(ok_art.ph_medal(0, 0, 1), 44, 52, .74), old=True, stacked=True)
org("Delaware National Guard Reserve Forces", "RF", 4, 78, 268, lambda a, b: ins.arc_text("ARMED FORCES", 27, 0, 8.4, a, cx=43, cy=74, family=SANS, weight="700", span=150) + ins.arc_text("RESERVES", 27, 180, 8.4, a, cx=43, cy=74, family=SANS, weight="700", span=108, inside=True) + "".join(g(star(0, -13, 5, a), 43, 75, 1, rotate=i * 72) for i in range(5)), stacked=True)
org(VAL % "Silver Star", "V", 5, 80, 275, hung(five(lambda a, b: circle(0, 52, 6, "none", stroke=b, sw=1.2) + star(0, 52, 3.4, b)), 39, 30, 1, 4), "SILVER STAR", 86)


def boat(a, b):
    return path("M10 72A34 20 0 1 1 78 72A34 20 0 1 1 10 72Z", b, stroke=a, sw=1.6) + path("M22 76C28 72 58 72 66 76C58 80 30 80 22 76Z", a) + rect(40, 66, 9, 8, a) + path("M44 66V60", "none", stroke=a, sw=1.2) + lab(44, 61, "UNITED STATES", 5.4, a, 40) + lab(44, 88, "SUBMARINE VETERANS", 4.6, a, 42)


org("US Submarine Veteran", "SS", 4, 88, 279, boat, "Submarine Veterans", 132)
org("United States Naval Academy", "NA", 4, 91, 281, lambda a, b: path("M44 24V50M34 26V34C34 42 54 42 54 34V26", "none", stroke=a, sw=2.6) + path("M44 20L48 28H40ZM34 23L37 30H31ZM54 23L57 30H51Z", a) + path("M22 48H66V84C66 96 54 102 44 108C34 102 22 96 22 84Z", b, stroke=a, sw=2.4) + rect(22, 48, 44, 9, a) + path("M30 78H58L54 86H34ZM44 60V78M37 64V78M51 64V78", a, stroke=a, sw=1.4) + path("M28 92Q44 98 60 92", "none", stroke=a, sw=1.4), "UNITED STATES NAVAL ACADEMY", 182)
org("Veterans of Foreign Wars", "VFW ", 3, 81, 285, ink(clubs.vfw("#f4f4f4", "#111111", "#222222", "#222222", WHITE), (-33, -33, 66, 66), 42, 70, h=64), "Veterans of Foreign Wars", 166)


def carrying(a, b):
    """One soldier carrying another in both arms."""
    o = path("M42 36C42 29 54 29 54 36L56 38H40ZM43 38H53C53 44 51 46 48 46C45 46 43 43 43 38Z", a)
    o += path("M36 48H58L60 74H56V80H38V74H34Z", a) + path("M38 80H57L60 112H51L48 88L44 112H34Z", a)
    o += path("M12 52C14 48 20 48 22 52L40 60L66 58L78 78L73 80L63 66L40 72L20 60C14 60 11 56 12 52Z", a, stroke=b, sw=1.6) + path("M26 58L22 76", "none", stroke=a, sw=3.4) + path("M36 50L30 64L46 68M58 50L64 62L54 68", "none", stroke=b, sw=1.4)
    return o + path("M30 113H45M50 113H64", "none", stroke=a, sw=2.4) + rect(66, 92, 11, 14, b, rx=2, stroke=a, sw=1) + lab(71.5, 98, "POW", 3.6, a, 8) + lab(71.5, 103, "MIA", 3.6, a, 7)


org("Vietnam Veteran", "VV ", 4, 78, 289, carrying, "Vietnam Veteran", 108)


@de("Delaware Women's Military Monument")
def women(k):
    k.face = "#5fae94"
    k.add("".join(circle((i * 47) % 300, (i * 31) % 150, .7, "#7cc4aa") for i in range(260)))
    d = "#1c1a1e"
    k.add("".join(g(ellipse(0, -8, 9, 9, "#c8242c", rotate=0), 32, 64, 1, rotate=a) for a in (0, 90, 180, 270)), "".join(path(f"M32 64L{32 + x} {64 + y}", "none", stroke="#8a1018", sw=1) for x, y in ((0, -15), (15, 0), (0, 15), (-15, 0))), circle(32, 64, 4.4, d))
    k.add(path("M42 92C44 84 52 80 54 74C46 66 46 50 54 42C62 34 76 36 78 48C80 54 78 60 77 64C76 72 72 76 66 76L68 84C76 86 80 88 82 94Z", d), path("M58 52C64 46 74 48 75 56L78 63L75 65L74 72C70 76 62 74 60 68C56 64 55 56 58 52Z", "#d0a48a"), path("M68 57H73M70 69H74", "none", stroke=d, sw=1.4), path("M50 44C56 32 74 34 80 46C70 42 60 42 50 48Z", "#2f3a2c"), star(66, 40, 2.6, "#d8c05c"))
    number(k, "WMS", 3, 88, 283, WHITE, 39, 62, 8.2)
    k.over(lab(152, 28, "DELAWARE", 18, WHITE, 130, WIDE, "900", stroke="#2a5a4a", sw=.8), lab(150, 124, "DELAWARE WOMEN'S MILITARY MONUMENT", 9.4, WHITE, 216, SANS, "700", stroke="#2a5a4a", sw=.8))
    holes(k)
    sticker(k, None, WHITE)
    rim(k)


org("Retired Military (World War II)", "WWII", 2, 82, 284, lambda a, b: circle(41, 72, 34, WHITE, stroke=a, sw=2) + circle(41, 72, 24.6, b, stroke=a, sw=1.4) + ins.arc_text("WORLD WAR II", 27, 0, 6.6, "#5a4a1c", cx=41, cy=72, family=SANS, weight="700", span=120) + ins.arc_text("VETERAN", 27, 180, 6.6, "#5a4a1c", cx=41, cy=72, family=SANS, weight="700", span=70, inside=True) + g(medals.spread_eagle(2.1, a, b), 41, 74) + "".join(star(41 + x, 56 + abs(x) * .16, 2.4, a) for x in (-12, -6, 0, 6, 12)))
