"""Michigan's service and veteran plates, on the sheet mi.py draws."""

from fitted import fit
from greatlakes import INK, WHITE, WIDE, medal, outline, rows, seal
from insignia import wave
from kit import OLDSERIF, SANS, g, line, path, rect, star
from lettering import lab
from mi import BLUE, NAVY, holes, mi, michigan, number, pure
from newengland import clip

SX = dict(x0=104, x1=266, size=12, w=70)


def service(design, art, ink=BLUE, words="VETERAN", **kw):
    mi(design, art, words, ink=ink, **{**SX, **kw})


def slanted(design, *lines, size=14, w=None):
    """A conflict's name set on a slant beside the number."""
    n = len(lines)
    o = "".join(lab(0, (i - (n - 1) / 2) * 15 + 5, t, size, BLUE, (w or 8.2 * len(t)) * size / 12, SANS, "700") for i, t in enumerate(lines))
    service(design, g(o, 52, 76, rotate=-45))


def with_medal(design, name, top):
    service(design, rows(50, (top, 50, 9, 7.4 * len(top), INK)) + medal(name, 50, 53, 1.02))


with_medal("Afghanistan Campaign Medal Veteran", "afghanistan", "AFGHANISTAN")
slanted("Afghanistan Conflict Veteran", "AFGHANISTAN", size=10, w=74)
service("Air Force Veteran", rect(12, 43, 74, 66, "#1c5a9c") + fit("medals.af_wings", 49, 71, h=42, c=WHITE, edge="#1c5a9c", ink="#1c5a9c") + lab(49, 103, "U.S. AIR FORCE", 8, WHITE, 60, SANS, "700"))
service("Army Veteran", fit("medals.army_star", 50, 81, h=78), INK)


def blue_star():
    return star(49, 80, 38, WHITE, inner=.42, stroke="#1f4a9c", sw=4) + outline("Michigan", 45, 78, 38, "#1f4a9c")


mi("Blue Star Family", blue_star(), "BLUE STAR FAMILY", 124, "#1f4a9c", size=9.6, x0=96, x1=258, more=lambda k: k.over(star(80, 131, 5, "#1f4a9c"), star(222, 131, 5, "#1f4a9c")))
service("Coast Guard Veteran", fit("medals.coast_ring", 51, 80, h=68, c="#2a78b4"))
service("Combat Wounded Veteran", medal("purple_heart", 52, 44, 1.18), "#5f2f94", "COMBAT WOUNDED VETERAN", w=156, size=9.6)
slanted("Cuban Missile Crisis Veteran", "CUBAN", "MISSILE", "CRISIS", w=48)


@michigan("Disabled Veteran")
def disabled(k):
    k.face = k.lin([(0, "#f1f2f3"), (.5, "#e9eaec"), (1, "#eef0f1")])
    k.add(rect(5, 5, 290, 140, "none", rx=9, stroke="#c6c9ce", sw=1))
    pure(k)
    number(k, "DV4827K", 24, 276)
    k.over(lab(151, 135, "DISABLED VETERAN", 10, BLUE, 126, SANS, "700"))
    holes(k)


slanted("Dominican Republic Veteran", "DOMINICAN", "REPUBLIC", w=66)
service("Ex-Prisoner of War", rows(26, ("E", 72, 24, 17, BLUE), ("X", 98, 24, 17, BLUE)) + rows(60, ("P", 60, 24, 18, BLUE), ("O", 86, 24, 20, BLUE), ("W", 112, 24, 25, BLUE)), words="EX-PRISONER OF WAR", w=140, size=10)


def banner():
    return (path("M16 44C30 38 66 38 80 44", "none", stroke="#d9a92c", sw=3) + path("M23 44H73V108H23Z", "#c8202e") + rect(34, 55, 28, 42, WHITE) + star(48, 76, 11, "#f2b81c", stroke="#7a5a10", sw=.8) +
            path("M23 108H73V115H23Z", "#d9a92c") + "".join(line(x, 109, x, 115, "#8a6414", .7) for x in range(25, 73, 3)) + path("M20 44V62M76 44V62", "none", stroke="#d9a92c", sw=3))


@michigan("Gold Star Family")
def gold_star(k):
    k.face = k.lin([(0, "#f1f2f3"), (.5, "#e9eaec"), (1, "#eef0f1")])
    k.add(rect(5, 5, 290, 140, "none", rx=9, stroke="#c6c9ce", sw=1), banner())
    pure(k)
    number(k, "38", 86, 150)
    number(k, "62", 206, 270)
    number(k, "GS", 162, 194, y=62, h=34, s=4)
    k.over(lab(151, 138, "Gold Star Family", 17, NAVY, 134, OLDSERIF, "500"))
    holes(k)


slanted("Grenada Conflict Veteran", "GRENADA", w=74)
with_medal("Iraq Campaign Medal Veteran", "iraq", "IRAQ")
slanted("Iraq Conflict Veteran", "IRAQ")
slanted("Korean War Veteran", "KOREA", w=54)
slanted("Laos Conflict Veteran", "LAOS", w=42)
slanted("Lebanon Conflict Veteran", "LEBANON", w=74)
service("Marine Corps Veteran", seal("marine", 52, 80, 33), INK)
mi("Medal of Honor Veteran", medal("moh_army", 33, 42, 1.3), "MEDAL OF HONOR", 116, NAVY, chars="M7", x0=122, x1=186, size=11, family=OLDSERIF, more=lambda k: k.over(star(82, 131, 6, "#f2c62c"), star(220, 131, 6, "#f2c62c")))
mi("Merchant Marine Member", fit("medals.merchant_marine", 48, 80, h=74), "MERCHANT MARINE", 150, NAVY, chars="5RKT82", x0=90, x1=276, size=12)
slanted("Military Reserve Member", "MILITARY", "RESERVE", w=62)


def guard():
    r = "#d8202e"
    return rect(16, 60, 72, 42, INK, rx=1) + rect(14, 58, 72, 42, r, rx=1) + rows(40, ("NATIONAL", 71, 12, 46, WHITE), family=WIDE, weight="900") + rows(50, ("GUARD", 97, 26, 68, WHITE), family=WIDE, weight="900") + g(wave(0, 0, 20, 13, .1, 0, 1, stars=False), 65, 59)


service("National Guard Member", guard(), "#d8202e", "NATIONAL GUARD", w=150, size=13)
service("Navy Veteran", seal("navy", 52, 80, 35), NAVY)
slanted("Panama Conflict Veteran", "PANAMA", w=64)
mi("Pearl Harbor Survivor", None, "PEARL HARBOR SURVIVOR", 148, BLUE, chars="PH47", x0=84, x1=218, size=9.6)
slanted("Persian Gulf Veteran", "PERSIAN", "GULF")
slanted("Somalia Conflict Veteran", "SOMALIA", w=68)
with_medal("Vietnam Service Medal Veteran", "vietnam", "VIETNAM")
slanted("Vietnam War Veteran", "VIETNAM", size=10, w=50)


def her_service(k):
    n = "#16253f"
    flag = "".join(path(f"M12 {62 + i * 9}C30 {56 + i * 9} 50 {68 + i * 9} 84 {58 + i * 9}", "none", stroke=WHITE, sw=3.4) for i in range(5)) + "".join(star(x, y, 2, WHITE) for y in (38, 45, 52) for x in (18, 26, 34, 42))
    face = path("M48 40C62 36 74 46 72 60L77 68L72 71V80C68 84 62 82 60 84V98H36C42 88 38 78 38 66C36 54 40 44 48 40Z", n) + path("M52 48C62 46 68 52 67 60L70 67L66 69V76C62 78 58 76 56 80V96H44C48 86 44 78 45 66C44 56 46 50 52 48Z", WHITE, opacity=.86)
    return clip(k, rect(10, 32, 76, 92, n) + flag + face + rect(10, 96, 76, 28, n), "M10 32H86V124H10Z") + rows(48, ("HER SERVICE", 108, 10, 62, WHITE), ("OUR FREEDOM", 119, 10, 62, WHITE), family="'Arial Narrow',Arial,sans-serif")


mi("Woman Veteran", her_service, "WOMAN VETERAN", 88, NAVY, chars="9BKT47", x0=94, x1=284, size=11, family="'Arial Narrow',Arial,sans-serif")
slanted("World War II Veteran", "WORLD", "WAR II", w=48)
