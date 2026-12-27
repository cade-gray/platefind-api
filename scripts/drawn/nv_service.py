"""Nevada's military, service and "Home Means Nevada" plates; the frame is in nv.py."""

import math

import dies
import insignia as ins
from fitted import fit
from greatlakes import INK, WHITE, ring
from insignia import arc_text
from kit import OLDSERIF, SANS, circle, ellipse, g, line, path, poly, rect, star
from lettering import lab
from nv import NAVY, SLABF, T, digits, foot, head, holes, nv, plate

DEEP = "#14285c"

# ------------------------------------------------------------------ veterans


def veteran(design, *arts, ink=NAVY):
    plate(design, "#fefefe", "".join(arts), dict(fill=ink), T("VETERAN", 16, 128, fill=ink, x=148, y=140, weight="600"), dict(fill=ink, x0=84, x1=224))


def bureau(cx, cy, r):
    """A Guard Bureau disc: a spread eagle over crossed fasces, on orange and navy."""
    return ring(cx, cy, r, "#1c2a5c", "#c8642c", "#e8a05a", "DEPARTMENTS OF THE ARMY AND THE AIR FORCE", "NATIONAL GUARD BUREAU", inner=r * .72, size=r * .135, rim="#17171b", spans=(210, 118)) + line(cx - r * .42, cy + r * .5, cx + r * .42, cy - r * .5, "#17171b", 2.4) + line(cx + r * .42, cy + r * .5, cx - r * .42, cy - r * .5, "#17171b", 2.4) + fit("medals.spread_eagle", cx, cy, w=r * 1.2, c="#e8a05a", dk="#2a1a14")


def air_guard(cx, cy, s):
    return g(path("M-26 -24C-16 -20 -8 -22 0 -30C8 -22 16 -20 26 -24C22 -10 28 0 24 12C18 24 8 26 0 32C-8 26 -18 24 -24 12C-28 0 -22 -10 -26 -24Z", WHITE, stroke="#c8a02c", sw=1.8) + fit("honors.minuteman", 1, 1, h=42, hat="#1f4a9c", skin="#e8ecf4", coat="#3a6ab8", vest="#c8d4ea", legs="#1f4a9c", ink="#14285c") + "".join(path(f"M{x} {y}l3 8l-3 -2l-3 2Z", "#1f4a9c") for x, y in ((-17, -14), (17, -14), (-18, 0))) + path("M-27 14C-14 28 14 28 27 14V22C14 36 -14 36 -27 22Z", "#f0dc9a", stroke="#c8a02c", sw=.8) + arc_text("AIR NATIONAL GUARD", 40, 180, 4.6, DEEP, span=76, inside=True, cx=0, cy=-12, family=SANS), cx, cy, s)


def army_guard(cx, cy, r):
    return ring(cx, cy, r, "#17171b", "#5a9ad0", "#f0c83a", "ARMY NATIONAL GUARD", "", inner=r * .7, size=r * .24, rim="#e0b02c", spans=(210, None)) + "".join(star(cx + r * .85 * math.cos(math.radians(a)), cy + r * .85 * math.sin(math.radians(a)), r * .09, WHITE) for a in (40, 65, 90, 115, 140)) + fit("honors.minuteman", cx, cy, h=r * 1.25, hat="#6a4a1c", skin="#e8c89c", coat="#c8963a", vest="#e8c06a", legs="#8a6224")


def seabee(cx, cy, r):
    b = "#f0c02c"
    bee = ellipse(0, 4, 11, 8, b) + path("M-6 -2V10M0 -4V12M6 -2V10", "none", stroke=INK, sw=2.2) + circle(-13, -2, 6, b, stroke=INK, sw=1) + path("M-19 -5C-18 -11 -8 -11 -7 -5Z", WHITE, stroke=INK, sw=1) + path("M2 -4C0 -16 10 -20 14 -14C14 -8 8 -4 2 -4ZM6 -3C12 -12 22 -10 20 -4C16 0 10 0 6 -3Z", "#dcecf8", stroke=INK, sw=.8) + path("M-8 10L-18 14M-4 12L-12 20M4 12L10 20", "none", stroke=INK, sw=2, cap="round") + path("M-24 12H-10V15H-24Z", "#4a4c52")
    return circle(cx, cy, r, "#2a9ac0", stroke="#e0b02c", sw=2.4) + circle(cx, cy, r - 2.6, "none", stroke="#1f6a3a", sw=1) + g(bee, cx, cy - r * .16, r / 28) + lab(cx, cy + r * .66, "SEABEES", r * .3, b, r * 1.1, SANS, "800", stroke=INK, sw=1.2)


L, R_, CY = 47, 266, 80
veteran("Air Force Veteran", ins.seal("air", L, CY, 32), ink="#1f4a94")
veteran("Army Veteran", ins.seal("army", L, CY, 32))
veteran("Army Airborne Veteran", ins.seal("army", L, CY, 32), fit("medals.jump_wings", R_, CY, w=54))
veteran("Coast Guard Veteran", fit("medals.coast_ring", L, CY, h=66, c="#2a86b8"), ink="#142f74")
veteran("Marine Veteran", circle(L, CY, 32, "#d8202c", stroke="#e0b84a", sw=1.4) + fit("insignia.egA", L, CY, h=42, c="#d8b45a", dk="#4a3410"), ink="#142f74")
veteran("Air National Guard Veteran", bureau(L, CY, 32), air_guard(R_, CY, .9))
veteran("Army National Guard Veteran", bureau(L, CY, 32), army_guard(R_, CY, 27))
veteran("Navy Veteran", ring(L, CY, 32, WHITE, WHITE, "#2a3a8c", "UNITED STATES", "NAVY", inner=20, size=9, rim="#2a3a8c", spans=(170, 52)) + g(ins.eagle_up("#2a3a8c", "#141f5c", WHITE, "#2a3a8c"), L, CY - 2, .44), ink="#142f74")
veteran("Navy Seabees Veteran", ring(L, CY, 32, WHITE, WHITE, "#2a3a8c", "UNITED STATES", "NAVY", inner=20, size=9, rim="#2a3a8c", spans=(170, 52)) + g(ins.eagle_up("#2a3a8c", "#141f5c", WHITE, "#2a3a8c"), L, CY - 2, .44), seabee(R_, CY, 26), ink="#142f74")


def salute(k):
    n = "#10204c"
    k.add(ellipse(42, 78, 42, 66, k.rad([(0, "#4ab0f0"), (.6, "#bfe2fa"), (1, "#ffffff")], .5, .5, .5)), g(ins.wave(0, 0, 50, 74, amp=.1, phase=1.2, canton=.7, blue="#1f3f94"), 28, 20, rotate=10), path("M30 60C40 78 34 100 24 118L16 96C20 82 22 70 30 60Z", "#c8302c", opacity=.85))
    k.add(g(path("M0 -52C7 -52 9 -46 8 -41L5 -34C12 -32 15 -28 15 -20L12 0C14 8 14 16 12 26L8 56H1L0 28L-3 56H-10L-10 26C-12 14 -12 6 -10 -2L-13 -20C-13 -24 -12 -28 -8 -31L-20 -36L-8 -46L-6 -43L-13 -37L-4 -34C-8 -38 -8 -52 0 -52Z", n) + path("M-9 -44C-8 -54 9 -54 10 -44L8 -42H-7Z", n) + path("M-4 54L-14 60H-2ZM8 54L12 60H0Z", n), 42, 78, 1.02))


plate("Woman Veteran", "#fefefe", salute, dict(fill=DEEP, x=150), T("VETERAN", 15, 130, fill=DEEP, x=151, y=140, weight="600"), dict(fill="#142f74", pair="NW", x0=124, x1=264, px=(92, 116)))

# ------------------------------------------------------------------ medals and remembrance


def decorated(design, medal, pair, text, w, ink="#1c2f7c"):
    plate(design, "#fefefe", ins.medal(medal, 48, 24, 1.72), dict(fill=ink, x=151, size=25), T(text, 11.5, w, fill="#b8283a", x=151, y=138, family=SANS, weight="500"), dict(fill=ink, pair=pair, x0=124, x1=264, px=(95, 116)))


decorated("Silver Star", "silver_star", "SL", "SILVER STAR MEDAL", 146)
decorated("Bronze Star (with Valor)", "bronze_star", "BZ", "BRONZE STAR MEDAL WITH VALOR", 151)


def fallen(k):
    k.add(circle(45, 78, 37, WHITE, stroke="#8a8c92", sw=.8), arc_text("AIR FORCE · MARINES · COAST GUARD", 31, 0, 5, "#4a4c54", span=214, cx=45, cy=78, family=SANS), arc_text("NAVY · ARMY · NATIONAL GUARD", 31, 180, 4.6, "#4a4c54", span=136, inside=True, cx=45, cy=78, family=SANS))
    c = k.id("d")
    k.defs.append(f'<clipPath id="{c}"><circle cx="45" cy="78" r="28"/></clipPath>')
    k.add(f'<g clip-path="url(#{c})">{ins.wave(10, 44, 72, 66, amp=.08, phase=.8, canton=.5)}{fit("va_military.bald_eagle", 46, 86, h=52)}</g>')


plate("Fallen Military", "#fefefe", fallen, dict(fill=INK, x=151), T("FALLEN MILITARY", 14, 160, fill=INK, x=151, y=140, family=OLDSERIF, weight="800"), dict(fill=INK, pair="FM", x0=128, x1=280, px=(98, 121)))
GLD = "#f4c42c"
plate("Gold Star Family", "#fefefe", rect(14, 34, 58, 88, "#e8242c") + rect(20, 40, 46, 76, WHITE) + star(43, 80, 17, GLD, stroke="#6a5010", sw=1), dict(fill=GLD, w=140, size=27, x=151, y=31, family=SANS, edge="#8a6a14", ew=1.4), T("GOLD STAR FAMILY", 14.5, 150, fill=GLD, x=151, y=140, family=SANS, weight="800", edge="#8a6a14", ew=1.4), dict(fill="#1f6296", pair="FV", x0=128, x1=272, px=(95, 118)))


def purple(k):
    p = "#6a4ab8"
    k.add(rect(0, 0, 300, 150, k.lin([(0, "#f8b86a"), (.24, "#fbe0c0"), (.26, "#8a6cc8"), (.45, "#ffffff"), (.6, "#ffffff"), (1, p)])), path("M0 38L20 26L34 34L52 22L74 36L98 28L124 40L150 34L176 42L204 30L226 36L250 24L272 34L300 26V50C240 42 200 52 150 48S60 52 0 46Z", WHITE), path("M20 26L14 36L28 38ZM52 22L44 34L58 36ZM250 24L242 34L258 36ZM204 30L196 40L212 40Z", "#a890d8"))
    k.add(g(ins.medal("purple_heart", 0, 0, 1.5), 50, 36))


plate("Purple Heart", "#f4eefa", purple, dict(fill="#4a2f9c", w=136, x=149, y=33, size=27, edge=WHITE, ew=2), T("COMBAT WOUNDED", 11.5, 132, fill=WHITE, x=149, y=138, family=OLDSERIF, weight="600"), dict(fill="#1f5a94", x0=88, x1=264, n=5, y=52, h=66, edge="#f4f0fa"), rim=True)

# ------------------------------------------------------------------ "Home Means Nevada"


def facets(k):
    """The state's 2016 base: pale blue sky over mountains cut into flat facets."""
    k.add(path("M0 106L22 88L40 100L60 92L84 108L104 104L124 118H0ZM176 118L200 104L222 110L246 92L262 100L280 88L300 98V126H176Z", "#cdd6dc", opacity=.9), path("M60 92L52 102L66 104ZM246 92L238 104L254 104ZM22 88L16 98L28 98ZM280 88L272 98L288 98Z", WHITE))
    cs = ("#8a8f6a", "#c8a04a", "#e8a83a", "#a87a3a", "#d8b86a", "#6f7a5c", "#f0b84a", "#b8944a")
    top = [(0, 112), (22, 106), (40, 116), (58, 104), (82, 120), (110, 126), (140, 130), (170, 128), (196, 118), (218, 122), (238, 106), (256, 114), (276, 102), (300, 110)]
    for i, ((x0, y0), (x1, y1)) in enumerate(zip(top, top[1:])):
        m = (x0 + x1) / 2 + (i % 3 - 1) * 4
        my = (y0 + y1) / 2 + 15
        k.add(poly([(x0, y0), (x1, y1), (m, my)], cs[(i * 3) % 8]), poly([(x0, y0), (m, my), (x0 - 2, 151), (x0, y0 + 10)], cs[(i * 3 + 2) % 8]), poly([(x1, y1), (m, my), (x1 + 2, 151)], cs[(i * 3 + 5) % 8]), poly([(m, my), (x0 - 2, 151), (x1 + 2, 151)], cs[(i * 3 + 7) % 8]))


def home(design, words, n, x0, x1, y=46, h=66, extra=""):
    """`words` are (text, x0, x1, y, height) in the plate's own condensed dies."""
    @nv(design)
    def fn(k):
        k.face = "#a9c8e0"
        facets(k)
        head(k, INK, 143, 25, 151, 30)
        k.over("".join(dies.fit(t, a, b, yy, hh, 3.3, INK, .66) for t, a, b, yy, hh in words), dies.fit(digits(k.slug, n), x0, x1, y, h, 8, INK, .8), extra)
        foot(k, "Home Means Nevada", INK, 14, 165, 150, 136, SLABF, "800")
        holes(k, (54, 241), "#7a8a98")
    return fn


home("Medal of Honor", (("MEDAL", 27, 92, 47, 23), ("OF", 104, 125, 47, 23), ("HONOR", 43, 110, 87, 23)), 2, 190, 255)
home("Ex-Prisoner of War", (("EX", 12, 33, 46, 23), ("PRISONER", 42, 139, 46, 23), ("OF", 42, 62, 86, 23), ("WAR", 72, 107, 86, 23)), 3, 150, 252)
home("Pearl Harbor Survivor/Veteran", (("PEARL", 44, 100, 44, 19), ("HARBOR", 38, 106, 66, 19), ("SURVIVOR", 26, 118, 88, 19)), 3, 150, 253)
TICK = path("M70.5 46H73.5L72 54Z", INK, stroke=INK, sw=1)
home("National Guard", (("NAT", 28, 66, 46, 23), ("L", 76, 87, 46, 23), ("GUARD", 26, 90, 87, 23)), 4, 112, 256, extra=TICK)


@nv("Amateur Radio Operator")
def amateur(k):
    k.face = "#a9c8e0"
    facets(k)
    head(k, INK, 143, 25, 151, 30)
    for i, ch in enumerate("AMATEUR"):
        k.over(dies.fit(ch, 35, 42, 20 + i * 15.4, 12.6, 2.6, INK, 1))
    for i, ch in enumerate("RADIO"):
        k.over(dies.fit(ch, 23, 30, 35 + i * 15.4, 12.6, 2.6, INK, 1))
    k.over(dies.fit("N7KVD", 70, 252, 45, 66, 8, INK, .68))
    foot(k, "Home Means Nevada", INK, 14, 165, 150, 136, SLABF, "800")
    holes(k, (54, 241), "#7a8a98")


home("Civil Air Patrol", (("CIVIL", 31, 87, 45, 19), ("AIR", 42, 74, 68, 19), ("PATROL", 27, 91, 91, 19)), 4, 112, 256)
home("Hall of Fame", (("HALL", 54, 98, 45, 19), ("OF", 66, 86, 68, 19), ("FAME", 54, 98, 91, 19)), 3, 150, 256)
home("Press", (("PRESS", 28, 122, 60, 35),), 3, 150, 256)

# ------------------------------------------------------------------ service

IND = "#2a2470"
plate("Decorated Peace Officer", "#fefefe", rect(0, 122, 300, 28, IND), dict(fill=IND, w=141, x=151, y=33), T("DECORATED", 15.5, 138, fill=WHITE, x=151, y=140, weight="700"), dict(fill=IND, pair="ND", n=3, x0=116, x1=216, px=(54, 82), y=45, h=70))


def flames(k):
    k.add(rect(0, 0, 300, 150, k.lin([(0, "#f05a2c"), (.35, "#f8903a"), (.6, "#fbc88a"), (1, "#f07a3a")])), "".join(path(f"M{(i * 47) % 320 - 20} {150 - (i * 23) % 120}C{(i * 47) % 320} {120 - (i * 23) % 120} {(i * 47) % 320 + 30} {126 - (i * 23) % 120} {(i * 47) % 320 + 60} {96 - (i * 23) % 120}C{(i * 47) % 320 + 56} {126 - (i * 23) % 120} {(i * 47) % 320 + 30} {140 - (i * 23) % 120} {(i * 47) % 320 - 20} {150 - (i * 23) % 120}Z", c, .4) for i, c in enumerate(["#fbe0a0", "#e8442c", "#f8b04a"] * 7)))
    c, r = "#120e0d", "#c8302c"
    k.add(path("M40 44C34 48 28 54 28 64L24 86L30 92L34 80L34 100L30 128H42L48 104L54 128H66L62 100L62 80L70 92L76 88L70 64C70 54 62 48 56 44Z", c), path("M36 34C36 20 60 20 60 34L64 38H32Z", c), path("M40 36H56V44C52 50 44 50 40 44Z", c), path("M36 52L44 78M60 52L52 78M34 80H62M31 122H41M55 122H65M29 82L34 84", "none", stroke=r, sw=2), path("M44 28L48 22L52 28Z", r), line(76, 74, 66, 104, c, 2.4), path("M70 72L82 70L80 80L74 78Z", c))
    k.add(fit("badges.fire_cross", 24, 122, h=30, fill="#b8242c", edge=WHITE, centre="#b8242c"))


plate("Professional Firefighter", "#f8a05a", flames, dict(fill=INK, w=142, size=25, x=149, y=30, edge="#fbe8d0", ew=1.6), T("PROFESSIONAL FIREFIGHTER", 9.4, 161, fill=INK, x=149, y=138, weight="800"), dict(fill=INK, pair="PF", x0=122, x1=264, px=(92, 113), y=45, h=70), rim=True)


def spray(k):
    k.add(rect(0, 0, 300, 150, k.lin([(0, "#f8a82c"), (.5, "#f0922c"), (1, "#e0802c")])), path("M66 42L40 -4H140L84 30Z", "#f8e02c", opacity=.55), path("M70 38L62 -4H110Z", "#fbf04a", opacity=.6))
    y, d = "#c89a3a", "#2a2018"
    k.add(line(36, 74, 72, 38, d, 2.6), path("M69 34L78 32L76 42Z", d), path("M26 58C20 62 18 70 20 82L16 98L8 112L16 118L26 104L32 92L42 104L46 122H56L52 98L42 82L42 74L52 66L48 60L38 64Z", y, stroke=d, sw=1.2, join="round"), path("M20 82H42M12 106L20 112M46 114H55M24 66L36 68", "none", stroke="#f4f0a0", sw=2.6), path("M24 48C24 38 42 38 42 48L45 54L22 55Z", "#e8c83a", stroke=d, sw=1.2), path("M30 52H42V58C38 62 32 60 30 58Z", d), path("M14 62H24V84H14Z", d, stroke="#6a6a6c", sw=1), path("M8 112L16 118L12 124L2 118ZM46 122H57L60 128H46Z", d))


plate("Volunteer Firefighter", "#f0922c", spray, dict(fill=INK, w=158, size=26, x=149, y=30, edge="#f8c86a", ew=1), T("VOLUNTEER FIREFIGHTER", 12, 170, fill=INK, x=150, y=138, family="'American Typewriter','Courier New',monospace", weight="700"), dict(fill=INK, pair="FF", x0=116, x1=268, px=(86, 108), y=45, h=70), rim=True)
