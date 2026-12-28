"""Washington's plates, drawn against the pictures on the Department of
Licensing's special design plate pages (dol.wa.gov, Dec 2026); references are in
reference-images/washington/. They share a layout: WASHINGTON at the upper left,
boxes for the month and year tabs beside it, two or three small stacked letters
for the plate type, a tall number, and the plate's name at the foot. Plates with
no background of their own have the state's pale blue Mount Rainier."""

import dies
import insignia as ins
import shapes as sh
import varsity
from fitted import fit
from kit import OLDSERIF, SANS, circle, drawn, g, path, rect, star
from mt import BRUSH, CON, COPPER, FAT, HAND, MY, ROUND, SLAB, T, oval
from mt_groups3 import PUP, PUSS, pup, puss
from northwest import INK, SKIER, WHITE, blooms, bull, clouds, conifer, meadow, peaks, put, skier, spires, topo

RIBBON = (20, 4, 120, 200)
ARIAL = "'Helvetica Neue',Arial,sans-serif"
RED, SNOW = "#e02030", "#a8dff2"


def washington(design):
    return drawn("Washington", design)


def tabs(c=INK, face=None, x=205, y=23, tc=None, w=67):
    """The month and year tab boxes."""
    tc = tc or c
    out = rect(x, y, w, 24, face or "none", stroke=c, sw=.8) + rect(x + w / 2 - .4, y, .8, 24, c)
    return out + "".join(T(b, 5.4, tc, x=x + w * f, y=y + yy) for b, f, yy in (("MONTH", .25, 10.4), ("TAB", .25, 17.6), ("YEAR", .75, 10.4), ("TAB", .75, 17.6)))


def head(c=INK, x=100, w=164, y=42, size=22.4, body="WASHINGTON", **kw):
    return T(body, size, c, w, x=x, y=y, family=ARIAL, weight=kw.pop("weight", "800"), **kw)


def stack(letters, x, ys, c=INK, size=21):
    return "".join(T(a, size, c, x=x, y=y, family=ARIAL, weight="700") for a, y in zip(letters, ys))


def number(k, x0, x1, c=INK, y=56, h=72, s=7.6, n=4, chars=None, ratio=.68):
    if not chars:
        chars = dies.letters(k.slug, 1) + k.number(n - 1) if n > 3 else k.number(n)
    return dies.fit(chars, x0, x1, y, h, s, c, ratio)


def rainier(c=SNOW):
    """The state base's mountain."""
    return path("M0 122L30 112L58 100L84 84L104 70L122 58L138 54L152 52L168 58L186 72L206 84L232 96L262 110L300 124V150H0Z", c) + path("M122 58L128 66L122 76L132 72L136 84L142 70L150 80L152 64L162 76L166 66L176 78L172 62L152 52ZM84 84L92 90L88 100L100 92L108 102L108 88L118 92L104 70ZM206 84L198 92L206 98L214 94L222 104L226 96ZM58 100L66 106L62 114L76 108L84 112L78 100ZM232 108L244 112L240 120L254 116Z", WHITE)


def wa(design, face, art="", letters="", number_=(112, 284), foot=None, hd=INK, ink=None, sx=88, ys=None, tab=None, tab_face=None, over="", n=4, hdkw=None, size=26, sc=None, y=56, h=72, chars=None, tabkw=None, tc=None):
    @washington(design)
    def fn(k):
        k.face = k.lin(face) if isinstance(face, list) else face
        k.add(art(k) if callable(art) else art, head(hd, **(hdkw or {})))
        if tab != "none":
            k.add(tabs(tab or ink or INK, tab_face, tc=tc, **(tabkw or {})))
        c = ink or INK
        st = ys or ((86, 115) if len(letters) == 2 else (74, 100, 126))
        k.add(stack(letters, sx, st, sc or c, size))
        k.over(number(k, *number_, c=c, y=y, h=h, n=n, chars=chars), foot or "", over)
    return fn


F = lambda body, c=INK, w=None, x=150, size=13, y=143, family=ARIAL, **kw: T(body, size, c, w, x=x, y=y, family=family, **kw)
PALE = "#bfe6f4"

# --------------------------------------------------------------- existing rows

wa("Washington State University", "#a3123c", g(varsity.cat_profile("#e8e6e8", "#e8e6e8", "#a3123c"), 36, 92, .62), "WSU", (146, 288), F("WASHINGTON STATE UNIVERSITY", WHITE, 162, size=11, y=146, family=MY), "#f0eef0", "#f0eef0", tab_face=WHITE, tc=INK, chars=None)
wa("Collector vehicle", "#fdfdfd", rainier(), "", (106, 284), F("EVERGREEN STATE", "#c8303a", 144, x=148, size=15), "#c8304a", tab=PALE, over="".join(T(c, 8.4, "#2f4a7a", x=20, y=58 + i * 10.6) for i, c in enumerate("COLLECTOR")) + "".join(T(c, 8.4, "#2f4a7a", x=33, y=68 + i * 10.6) for i, c in enumerate("VEHICLE")))
wa("Washington's National Parks", [(0, "#a8a4b0"), (.3, "#e8d0d4"), (.6, "#a8a8b4"), (1, "#c8b8bc")], peaks(-10, 310, 90, 52, 15, 6, "#8a8a9a", None, "#7a7a8c") + clouds(((60, 92, 60), (200, 88, 80)), "#c8c4d0", .5) + peaks(-10, 310, 128, 92, 13, 9, "#a4a2b0", None, "#9694a4") + rect(0, 124, 300, 26, "#d8c8cc", opacity=.8), "NP", (113, 286), F("Preserve Our National Parks", INK, 152, x=154, size=12, family=OLDSERIF, style="italic"), sx=74)


def officers(c=INK):
    one = lambda x, y, s: g(circle(0, 0, 9, c) + path("M-14 -4C-12 -12 12 -12 14 -4L8 -2H-8ZM-9 -10C-8 -18 8 -18 9 -10Z", c) + path("M-18 34C-18 18 -8 12 0 12C8 12 18 18 18 34Z", c), x, y, s)
    return one(50, 86, .9) + one(32, 94, .8) + one(68, 94, .8) + rect(14, 112, 86, 10, c) + T("LAW ENFORCEMENT MEMORIAL", 6, WHITE, 82, x=57, y=119.4)


wa("Law Enforcement Memorial", [(0, "#a8bce0"), (.6, "#dfe6f4"), (1, "#fbfcfe")], officers(), "LEM", (133, 268), F("Behind the Badge Foundation", INK, 148, x=149, size=11.4, y=139, family=OLDSERIF, style="italic"), "#c8304a", hdkw=dict(w=150, x=98, y=45), sx=116, tabkw=dict(y=26))


def helmet(k):
    n = "#1f4f9a"
    return rect(3, 3, 294, 144, "none", rx=9, stroke=n, sw=3) + rect(4, 135, 292, 3, "#1f9a4a") + rect(4, 140, 292, 4, n) + path("M10 88C8 66 22 54 40 54C58 54 66 66 66 80L62 92L52 94L50 104H26C16 102 10 96 10 88Z", "#b8c0c8", stroke="#5a6470", sw=1.4) + path("M10 78C24 68 48 66 66 74L66 82C48 78 26 80 10 88Z", n) + path("M12 84C28 74 48 72 66 78L66 80C48 76 28 78 11 88Z", "#1f9a4a") + path("M52 92L74 96L70 118L56 114L50 104M54 100L72 104", "none", stroke="#3a5a8a", sw=2.4) + g(path("M0 -10L2 -2L10 0L2 2L0 10L-2 2L-10 0L-2 -2Z", n), 210, 12, 1.2) + g(path("M0 -10L2 -2L10 0L2 2L0 10L-2 2L-10 0L-2 -2Z", "#1f9a4a"), 188, 27, .8)


wa("Seattle Seahawks", "#f4f4ec", helmet, "SH", (106, 286), rect(112, 130, 72, 16, "#f4f4ec") + F("Seahawks", "#1f7a3c", 62, x=148, y=143, family=SLAB, weight="800"), "#1f4f9a", "#1f4f9a", sx=84)


def faded_flag(k):
    """The service plates' background: a corner of the flag, washed out."""
    s = "".join(star(x, y, r, WHITE) for x, y, r in ((22, 14, 18), (74, 6, 15), (118, 26, 17), (52, 48, 16), (6, 62, 14), (92, 64, 15), (28, 92, 15), (134, 0, 12), (62, 88, 11)))
    return path("M0 0H158C140 40 90 90 40 118L0 130Z", "#b9b4d6") + s + path("M158 0H196C200 50 226 90 262 122L300 150H236C200 116 170 60 158 0Z", "#ecc4c4") + path("M262 122C250 110 246 90 262 84C280 80 296 92 300 100V60C270 50 240 70 236 92C240 106 250 116 262 122Z", "#ecc4c4", .8)


SEAL = lambda s, r=30: ins.seal(s, 35, 88, r)
service = lambda design, letters, art, **kw: wa(design, "#fdfdfd", lambda k: faded_flag(k) + art, letters, (110, 298), None, sx=85, **kw)
service("U.S. Armed Forces", "AR", SEAL("army"))
wa("University of Washington", [(0, "#3f2a86"), (1, "#2c1a66")], varsity.word("W", 14, 57, 84, 58, "#b8a070", None, s=19), "", (108, 286), F("UNIVERSITY of WASHINGTON", "#b8a070", 150, x=148, size=10.4, y=141, family=OLDSERIF, weight="400"), WHITE, WHITE, tab="#b8b0d8")
wa("Orca", [(0, "#8ac4c8"), (.4, "#c8e4e0"), (.7, "#6aaab0"), (1, "#3f8a94")], peaks(0, 300, 66, 56, 9, 5, "#a8c8c4", floor=74) + rect(0, 72, 300, 78, "#7fb8bc") + "".join(path(f"M{(i * 47) % 280} {80 + i * 3.4}q14 -4 28 0", "none", stroke="#b8dcdc", sw=1) for i in range(20)) + path("M14 118C6 92 16 62 40 48C52 40 66 42 70 52C62 58 56 64 56 74C66 78 70 88 68 98C60 92 52 92 48 98C44 110 34 120 14 118Z", INK) + path("M42 62C52 54 62 52 70 52C62 58 56 64 56 74C50 88 40 104 26 116C22 100 30 76 42 62Z", WHITE) + oval(46, 50, 5, 2.4, WHITE, rotate=-30) + path("M22 72C10 68 6 58 8 48C16 56 26 60 32 62Z", INK) + blooms(60, 0, 104, 74, 128, (WHITE, "#dff0f0"), 4, (1, 4)), "EW", (107, 288), F("Endangered Wildlife", INK, 154, x=149, size=15, y=145, family=OLDSERIF, style="italic"), hdkw=dict(y=40), sx=85)

# --------------------------------------------------------------------- newest

ranger_bear = path("M4 150C0 116 8 96 22 88L56 86C72 92 82 104 82 150Z", "#7a4a24") + path("M14 62C12 44 26 38 40 38C56 38 66 46 64 64C62 80 50 90 40 90C28 90 16 80 14 62Z", "#7a4a24") + circle(15, 56, 6, "#7a4a24") + circle(64, 56, 6, "#7a4a24") + oval(40, 74, 13, 11, "#d8a86a") + path("M34 68H46L40 75Z", INK) + circle(32, 60, 2.4, INK) + circle(48, 60, 2.4, INK) + path("M36 80C38 82 42 82 44 80", "none", stroke=INK, sw=1.4) + path("M2 50C20 40 60 40 78 50C60 56 20 56 2 50Z", "#e0b04a", stroke="#6a4a14", sw=1) + path("M20 46C20 28 28 24 40 28C52 24 60 28 60 46C48 42 32 42 20 46Z", "#e0b04a", stroke="#6a4a14", sw=1) + path("M30 104C36 96 48 98 50 108L46 128C40 132 32 130 30 122Z", "#5a3418") + path("M56 96L62 90L78 116C80 126 74 132 68 128L58 108Z", "#d8dce0", stroke="#5a5e66", sw=1)
wa("Smokey Bear", "#1f5a38", g(ranger_bear, -2, 28, .86) + rect(0, 134, 300, 16, "#5a2414"), "SB", (104, 286), F("ONLY YOU CAN PREVENT WILDFIRES", "#f2d02a", 162, size=9, y=145.4), "#d8cc94", WHITE, tab="#8aa894", sx=78)
wa("Honeybees and Pollinators", [(0, "#2a1f14"), (.5, "#0f0d10"), (1, "#1a1626")], blooms(60, 0, 80, 110, 150, ("#5a4aa0", "#7a6ac0", "#3a2f7a", "#2f4a2a"), 4, (4, 10)) + fit("emblems.monarch", 214, 36, w=74) + g(fit("motifs.bee_side", 0, 0, h=52), 44, 88) + oval(256, 118, 15, 9, "#2a9a6a", rotate=-30) + oval(274, 112, 14, 5, "#c8e0dc", rotate=10, opacity=.6) + blooms(20, 226, 112, 290, 148, ("#c84a3a", "#e87a5a", "#4a7a3a"), 5, (3, 7)), "BE", (108, 290), F("PROTECT OUR POLLINATORS", "#f2e07a", 142, x=150, size=11, y=142, family=COPPER) + F("WASHINGTON STATE BEEKEEPERS ASSOCIATION", WHITE, 92, x=172, size=4.6, y=147.4), WHITE, WHITE, tab="#8a8478", sx=84)
wa("Keep WA Evergreen", "#f2f8f4", rect(2, 2, 296, 146, "none", rx=9, stroke="#1f7a54", sw=2.6), "EV", (76, 260), F("THE EVERGREEN STATE", "#1f7a54", 146, x=150, size=13, family=CON, weight="800"), "#1f7a54", "#1f7a54", tab="#6ab494", sx=54, hdkw=dict(x=101, w=152))
wings = lambda c, s, x, y: g(path("M0 0C-30 -14 -90 -22 -130 -20C-120 -4 -60 14 0 16C60 14 120 -4 130 -20C90 -22 30 -14 0 0Z", "none", stroke=c, sw=3) + "".join(path(f"M{a * 14} {-2 + i * 5}L{a * (124 - i * 20)} {-14 + i * 6}", "none", stroke=c, sw=2) for a in (-1, 1) for i in range(4)), x, y, s)
wa("LeMay-America's Car Museum", "#5a5a5c", rect(0, 0, 300, 10, "#0c0c0d") + rect(0, 134, 300, 16, "#0c0c0d") + wings("#3a3a3c", 1.26, 130, 56) + T("LeMAY", 44, "#3a3a3c", 150, x=80, y=78, family=OLDSERIF) + wings(WHITE, .25, 36, 84) + rect(20, 79, 32, 11, "#5a5a5c") + T("LeMAY", 9, WHITE, 28, x=36, y=88, family=OLDSERIF) + T("AMERICA'S CAR MUSEUM", 5.4, WHITE, 66, x=37, y=99), "LM", (107, 288), F("CELEBRATING CAR CULTURE", WHITE, 160, size=9.4, y=144.6), WHITE, WHITE, tab="#8a8a8c", sx=83)


def pickleball(k):
    ball = circle(136, 38, 27, "#d8e05a") + "".join(oval(136 + x, 38 + y, 3.6, 3, "#7a8a2a") for x, y in ((0, 0), (12, -6), (-12, -4), (4, 14), (-8, 12), (16, 8), (2, -16), (-18, 8)))
    pad = lambda f: g(path("M-11 -26C-12 -34 12 -34 12 -26L13 0C10 8 4 10 3 14V26H-3V14C-4 10 -10 8 -12 0Z", "#c8ccd2", stroke=INK, sw=2) + rect(-3.4, 12, 6.8, 16, INK, rx=1.6), 38, 86, 1, rotate=42 * f)
    return ball + path("M160 100L190 80L214 66L230 62L250 74L280 92L300 100V120H160Z", "#a8a8b8") + path("M214 66L230 62L250 74L236 80L226 72L212 84Z", "#e4e4ee") + spires(0, 300, 118, 10, 34, "#2f6a54", 7, 5, 122) + rect(0, 116, 300, 34, "#1c6480") + "".join(path(f"M{(i * 53) % 290} {120 + i * 2}h26", "none", stroke="#2f8aa4", sw=1) for i in range(12)) + pad(-1) + pad(1)


wa("State Sport: Pickleball", "#2a7a9a", pickleball, "PB", (104, 286), F("PICKLEBALL STATE SPORT", "#e0e85a", 166, size=12, y=144, weight="600"), WHITE, WHITE, tab="#6aa4b8", sx=83)
wa("Throwback", "#050505", "", "WA", (76, 258), None, WHITE, WHITE, tab=INK, tab_face=WHITE, tc=INK, sx=50)
goat = path("M4 30C2 20 10 14 22 14C34 12 42 14 48 10C50 2 56 -2 62 0L68 10L64 20L58 22C56 32 52 40 46 42L48 66H42L38 46H20L16 66H10L12 44C6 42 4 36 4 30Z", "#dff0ea") + path("M58 0C58 -8 54 -12 50 -14M62 0C64 -8 60 -14 56 -16", "none", stroke="#0f4a44", sw=2) + circle(60, 7, 1.2, "#0f4a44") + path("M60 20L62 32L66 20Z", "#dff0ea")
wa("Mount St. Helens", [(0, "#4ab8a4"), (.4, "#2a9484"), (1, "#0f6a5e")], path("M20 0C70 30 130 40 190 20L300 0V40C240 60 200 90 190 150H0V0Z", "#3aa494", .5) + path("M24 78L56 52L70 48L82 54L98 50L128 78V96H24Z", "#1f7f78") + path("M56 52L70 48L82 54L98 50L108 60L92 66L80 62L70 70L58 64L44 70Z", "#dff4ec") + path("M0 92C40 84 90 96 130 90V150H0Z", "#2a8f80") + path("M170 0L190 60L200 150H300V0Z", "#0f6458", .6) + "".join(path(f"M{x} 150L{x + 24} {y}L{x + 48} 150Z", "#0c574c", .5) for x, y in ((180, 40), (214, 60), (250, 30))) + g(goat, 6, 76, .95), "VM", (108, 288), F("MOUNT ST. HELENS", "#bfe8dc", 104, x=149, size=11, y=143), WHITE, WHITE, tab="#6ab8a8", sx=83)

# -------------------------------------------------------------------- service

service("Air Force", "AF", SEAL("air"))
service("Coast Guard", "CG", SEAL("coast"))
service("Marine Corps", "MC", SEAL("marine"))
guard = circle(35, 88, 30, INK, stroke="#d8b83a", sw=1.6) + circle(35, 88, 20, "none", stroke="#d8b83a", sw=1) + fit("insignia.minuteman", 35, 88, h=36, f="#e8c84a", k="#4a3a0c", wood="#c8a02a", fold="#8a6a14") + ins.arc_text("NATIONAL GUARD", 22, 0, 6.6, "#e8c84a", span=190, family=SANS, cx=35, cy=88) + "".join(star(35 + 24.6 * ins.math.sin(ins.math.radians(a)), 88 + 24.6 * ins.math.cos(ins.math.radians(a)), 2.6, "#e8c84a") for a in range(-60, 61, 24))
service("National Guard", "NG", guard)
service("Navy", "NA", SEAL("navy"))


@washington("Disabled American Veteran")
def dav(k):
    k.face = "#fdfdfd"
    k.add(rainier(), head("#c8304a"), tabs(PALE))
    k.over(dies.fit(dies.letters(k.slug, 1) + k.number(3), 16, 170, 52, 74, 7.6, INK, .7), dies.fit("DV", 216, 288, 52, 74, 7.6, INK, .7), F("DISABLED VETERAN", "#c8304a", 154, size=15))


wa("Former Prisoner of War", "#fdfdfd", rainier(), "", (140, 288), F("EVERGREEN STATE", RED, 150, x=148, size=15), RED, tab=PALE, hdkw=dict(w=168, x=100), over=T("FORMER", 20, "#23307a", 86, x=60, y=66, family=ARIAL) + T("PRISONER", 20, "#23307a", 104, x=69, y=96, family=ARIAL) + T("OF WAR", 20, "#23307a", 84, x=60, y=125, family=ARIAL))
wa("Gold Star", "#f4eee8", lambda k: ins.wave(-6, 10, 312, 130, .08, .4, 1.0, "#f0d4cc", "#fbf6f0", "#c4c8dc", .5) + rect(3, 3, 294, 144, "none", rx=6, stroke="#e0302a", sw=6) + star(41, 86, 30, "#e8b02a", stroke="#8a5a14", sw=1.4) + star(41, 86, 17, "#f8d86a") + ins.arc_text("FALLEN HERO", 38, 180, 8, "#3a4a8a", span=96, family=SANS, inside=True, cx=41, cy=84), "GS", (104, 286), F("GOLD STAR", "#3a4a8a", 86, size=13, y=141), sx=84)


@washington("Medal of Honor")
def honor(k):
    k.face = "#0f7ac0"
    k.add(head(WHITE), T("PERMANENT", 12, WHITE, 60, x=255, y=35, family=CON), T("REGISTRATION", 12, WHITE, 72, x=256, y=49, family=CON), rect(92, 74, 112, 54, "none", rx=6, stroke=WHITE, sw=2), "".join(star(x, y, 7, WHITE) for x, y in ((127, 89), (174, 89), (150, 101), (112, 115), (189, 115))))
    k.add("".join(T(b, s, "#7a1f34", w, x=46, y=y, family=CON, weight="800") for b, s, w, y in (("MEDAL", 18, 50, 86), ("OF", 11, 12, 101), ("HONOR", 18, 52, 121))))
    k.over(dies.fit(k.number(2), 220, 286, 58, 68, 7.6, WHITE, .72))


wa("Military Affiliate Radio System (MARS)", "#fdfdfd", rainier(), "", (38, 270), F("EVERGREEN STATE", RED, 150, x=148, size=15), RED, tab=PALE, hdkw=dict(w=168, x=100), chars="AFA0XX", y=54, h=70)
heart_medal = rect(20, 63, 26, 34, "#5a2a9a") + rect(20, 63, 3, 34, WHITE) + rect(43, 63, 3, 34, WHITE) + path("M33 140C16 126 10 114 14 104C18 96 28 96 33 104C38 96 48 96 52 104C56 114 50 126 33 140Z", "#c8a04a", stroke="#7a5a1c", sw=1) + path("M33 134C20 122 16 114 19 107C22 101 30 102 33 109C36 102 44 101 47 107C50 114 46 122 33 134Z", "#5a2a8a") + circle(33, 113, 5, "#d8b45a") + path("M25 126H41L38 118H28Z", "#d8b45a") + T("PURPLE", 8.6, "#23307a", 32, x=33, y=53) + T("HEART", 8.6, "#23307a", 28, x=33, y=60.6)
wa("Purple Heart", "#fdfdfd", rainier() + heart_medal, "", (84, 270), F("COMBAT WOUNDED", "#c8303a", 140, x=154, size=14.6), RED, tab=PALE, hdkw=dict(w=168, x=100), n=4)

# --------------------------------------------------------------------- causes

wa("4-H", [(0, "#a8dcc4"), (.5, "#c8ecd8"), (1, "#8ccfae")], fit("motifs.clover", 48, 85, h=74, c="#1f9a54", letter="H"), "4H", (130, 286), y=48, h=72, foot=T("4-H For ", 15, INK, 60, x=118, y=140, family=ARIAL) + T("YOUth!", 15, INK, 60, x=184, y=140, family=ARIAL, weight="900"), sx=103, ys=(80, 107), hdkw=dict(w=152))
wa("Breast Cancer", [(0, "#f4bcd4"), (.5, "#fbe4ee"), (1, "#f4d4e0")], path("M0 124L70 106L110 84L140 66L160 58L184 66L214 88L250 106L300 122V150H0Z", "#a8a6ac") + path("M110 84L140 66L160 58L184 66L214 88L200 90L186 78L176 92L160 74L148 92L136 80L122 96Z", WHITE) + put(sh.ribbon_loop("#e87aa8"), RIBBON, 44, 90, h=78), "BC", (108, 284), F("EARLY DETECTION SAVES LIVES", INK, 150, size=9.4, y=137) + rect(4, 4, 292, 142, "none", rx=8, stroke=WHITE, sw=5), hdkw=dict(w=146, x=98, y=46), sx=87, tabkw=dict(y=27))
wa_shape = lambda x, y, w, h, c, sw=2, fill="none": g(path("M8 6L20 12L28 26L24 40L34 30L32 10L38 2H200V104L190 112H130L110 116L80 112L70 106L54 106L46 96L20 92L16 70L8 50Z", fill, stroke=c, sw=sw), x, y, w / 200, h / 116)
wa("FFA Foundation", "#173a5c", wa_shape(140, 4, 156, 92, "#2a4f74") + "".join(path(f"M146 {y}C190 {y - 14} 240 {y + 6} 292 {y - 8}", "none", stroke="#2a4f74", sw=4) for y in (100, 110, 120)) + fit("badges.corn_seal", 39, 90, h=78), "FFA", (117, 286), F("GROWING LEADERS", "#e8b83a", 160, size=13.4, y=144, family=SLAB, weight="700"), WHITE, WHITE, tab="#3a5a7a", sx=88)
needle = lambda x, y, s, c: g(path("M-1 0V-14H1V0ZM-14 6C-10 0 10 0 14 6L10 10H-10ZM-4 10L-2 40L-8 90H-4L0 44L4 90H8L2 40L4 10Z", c), x, y, s)
towers = lambda c, y=130: "".join(rect(x, y - h, w, h, c) for x, w, h in ((96, 12, 34), (110, 9, 50), (121, 14, 42), (137, 10, 62), (149, 13, 54), (164, 9, 70), (175, 14, 48), (191, 10, 40), (203, 15, 32), (220, 12, 26), (234, 18, 20)))
wa("Fred Hutchinson Cancer Center", [(0, "#1f5a9a"), (.6, "#3a7ab4"), (1, "#174a84")], path("M170 96L210 76L230 70L250 78L300 98V110H170Z", "#6a9ac8") + towers("#2a6098") + needle(76, 52, .8, "#5a90c4") + rect(0, 124, 300, 26, "#1a4a80") + path("M0 72C14 48 50 46 68 62C86 82 80 104 62 118L30 150H0Z", "#1fa8cc") + "".join(path(f"M{x} {y}l{d} {-d}", "none", stroke=WHITE, sw=6, cap="round") for x, y, d in ((20, 78, 8), (34, 74, 1), (44, 78, 8), (22, 94, 14), (42, 96, 12), (20, 108, 1), (30, 108, 10), (48, 108, 6))), "FH", (112, 288), F("FRED HUTCH", WHITE, 86, size=12.4), WHITE, WHITE, tab="#8ab0d4", sx=88)
wa("Helping Kids Speak", "#fdfdfd", rainier() + fit("shapes.square_compass", 59, 90, h=84, c="#c8b84a") + path("M38 74H80L70 112L59 122L48 112Z", "#1f3f8a") + T("G", 26, "#e8d84a", x=59, y=106, family=SLAB, weight="800") + path("M59 58L30 128M59 58L88 128M36 108L59 128L82 108", "none", stroke="#1f3f8a", sw=4), "MM", (102, 286), F("FREEMASON", "#1f3f8a", 116, x=153, size=15.4), RED, tab=PALE, sx=13, ys=(76, 114), hdkw=dict(w=168, x=100))
clown = lambda x, y, s, hat, coat: g(path("M-26 70C-26 46 -14 36 0 36C14 36 26 46 26 70Z", coat) + circle(-14, 14, 8, "#c8602a") + circle(14, 14, 8, "#c8602a") + oval(0, 16, 15, 18, "#f8ece4", INK, .8) + circle(0, 18, 4.4, "#e0302a") + path("M-9 24C-4 34 4 34 9 24C4 28 -4 28 -9 24Z", "#e0302a") + circle(-6, 10, 2, INK) + circle(6, 10, 2, INK) + hat, x, y, s)
wa("J.P. Patches Pal", "#fdfdfd", needle(22, 38, .9, "#a8d4ec") + towers("#c4e4f4", 134) + rect(0, 116, 300, 34, "#a8d8f0") + path("M8 0H48L40 26L20 20L6 14Z", "#2a6ab8") + "".join(circle(x, y, 1.8, WHITE) for x, y in ((14, 6), (24, 8), (34, 6), (42, 10), (20, 14), (32, 16))) + path("M262 0H300V40L280 32L266 14Z", "#d8302a") + "".join(circle(x, y, 1.8, WHITE) for x, y in ((270, 6), (282, 8), (294, 8), (276, 18), (290, 20), (292, 32))) + clown(64, 84, .84, path("M-15 6C-14 -8 14 -8 15 6L18 -2C10 -14 -10 -14 -18 -2Z", "#3a2a2a"), "#c8a04a") + clown(28, 68, 1.0, path("M-16 2H16L12 -2V-12H-12V-2Z", "#5a3a24"), "#c8202a"), "JP", (122, 288), F("PATCHES PAL", "#e8485a", 78, x=151, size=15, y=142, family=HAND, weight="900", stroke=WHITE, sw=2), "#c8304a", sx=99)
print_ = lambda x, y, h, c, r=0, o=.75: g(fit("clubs.handprint", 0, 0, h=h, palm=c, fingers=(c,) * 4, thumb=c), x, y, 1, rotate=r, opacity=o)
wa("Keep Kids Safe", "#eef8f8", print_(36, 32, 60, "#8ac49a", 200) + print_(262, 30, 62, "#f2ec7a", 190) + print_(34, 108, 68, "#f0a4b8", -10) + print_(172, 76, 62, "#c4bce4", 10) + print_(266, 114, 66, "#f4a49c", 6), "KS", (110, 296), F("Keep Kids Safe", "#4a9a5a", 142, x=148, size=17, y=145, family=HAND, weight="800"), sx=82)
apple = path("M34 50C44 44 60 48 64 62C70 86 58 118 44 122C38 124 34 120 30 122C18 126 2 100 2 76C2 54 18 44 34 50Z", "#d8242c", stroke=WHITE, sw=1.6) + path("M32 50C30 42 34 36 38 34M36 44C44 34 54 36 58 40C52 48 42 48 36 44Z", "#4a9a3a", stroke=WHITE, sw=1.4)
wa("Washington Apple Commission", "#1f2a5a", wa_shape(134, 6, 160, 136, "#4a4f7a", 1.6) + g(apple, 12, 6, 1) + path("M10 84C30 92 60 90 78 82L80 98C60 108 30 108 12 100Z", WHITE, stroke="#d8242c", sw=1) + T("WASHINGTON", 10, "#d8242c", 60, x=45, y=101, family=SLAB, rotate=-3), "WAC", (148, 288), F("World's Finest Apples", WHITE, 122, size=14, family=BRUSH), WHITE, WHITE, tab="#6a6f94", sx=102)
wa("We Love Our Pets", [(0, "#7fb0dc"), (.4, "#c8dff0"), (.6, "#a8c4b4"), (.75, "#7fa858"), (1, "#5a8a3a")], path("M60 86L120 60L156 36L180 26L206 38L244 62L300 84V100H60Z", "#c4d8ec") + path("M156 36L180 26L206 38L220 50L200 48L186 62L172 46L158 62L142 48Z", "#f4f9fd") + meadow(0, 300, 146, "#4a7a2f", 3, 14, 150) + put(pup("#b8702f", "#5a3418", "#d8a05a"), PUP, 58, 98, h=104) + put(puss(), PUSS, 22, 118, h=66), "PT", (117, 288), F("SPAY  •  NEUTER  •  ADOPT", WHITE, 146, size=10, y=143), sx=94)

# -------------------------------------------------------------------- colleges

wa("Central Washington University", "#fdfdfd", T("CWU", 128, "#c4c4c6", 290, x=164, y=122, family=FAT, weight="900") + path("M0 130L40 126L60 132L90 124L120 130L170 126L210 132L250 124L300 128V150H0Z", "#a3123c") + g(varsity.cat_profile("#a3123c", "#1c1c1f", WHITE), 36, 78, .64), "CWU", (100, 284), F("CENTRAL WASHINGTON UNIVERSITY", WHITE, 154, size=9, y=143), hdkw=dict(w=150, x=99), sx=79, size=14, ys=(64, 84, 104))
wa("Eastern Washington University", [(0, "#c8102c"), (.3, "#8a0c20"), (.32, "#0c0a0b"), (1, "#0c0a0b")], rect(0, 48, 300, 1.4, WHITE) + rect(0, 132, 300, 1.4, WHITE) + rect(0, 133.4, 300, 16.6, "#a80f26") + g(fit("mascots.eagle_strike", 0, 0, h=70, c="#d8202c", dk=INK), 37, 90) + g(fit("mascots.eagle_strike", 0, 0, h=120, c="#2a2426", dk="#1c181a", white="#2a2426", beak="#2a2426"), 150, 80, opacity=.7), "EWU", (140, 294), F("EASTERN WASHINGTON UNIVERSITY", WHITE, 162, size=9, y=144.6), WHITE, WHITE, tab="#4a0a14", sx=89, hdkw=dict(y=40))
wa("Evergreen State College", "#050505", "".join(path("M%d %d" % (x, y) + "".join(f"l{a} {b}m{-a} {-b}l{-b * .4:.0f} {a * .5:.0f}m{b * .4:.0f} {-a * .5:.0f}l8 4" for a, b in ((14, -6), (16, -2), (14, 4), (10, 8))), "none", stroke=c, sw=3, cap="round") for x, y, c in [((i * 37) % 210 + 90, (i * 23) % 110, ("#1f6a34", "#2f8a44", "#174f28")[i % 3]) for i in range(46)]) + rect(11, 58, 56, 58, "#050505", rx=6, stroke=WHITE, sw=2) + path("M14 108L28 84L36 92L44 82L52 96V112H14Z", WHITE) + conifer(54, 114, 50, WHITE) + circle(24, 70, 4, "none", stroke=WHITE, sw=1.4), "", (104, 288), F("THE EVERGREEN STATE COLLEGE", WHITE, 162, x=148, size=9.4, y=139), WHITE, WHITE, tab="#4a5a4a", tab_face="#c8d0c8", tc=INK, h=70, y=55)
bulldog = g(fit("varsity.bulldog_face", 0, 0, h=36), 46, 78)
wa("Gonzaga University", "#132a48", bulldog + varsity.word("GU", 8, 90, 58, 26, "#132a48", WHITE, s=7, ew=2.4), "GU", (105, 290), F("GONZAGA UNIVERSITY", WHITE, 162, x=148, size=12.4, y=144), WHITE, WHITE, tab=INK, tab_face=WHITE, tc=INK, sx=87)
wa("Seattle University", [(0, "#a8a8ac"), (.35, "#fbfbfc"), (1, "#fbfbfc")], rect(0, 126, 300, 24, "#c8202c") + varsity.word("S", 20, 52, 34, 58, "#c8202c", WHITE, s=12, ew=2, edge2=INK, ew2=1.4) + varsity.word("U", 38, 60, 34, 56, INK, WHITE, s=11, ew=2, edge2=INK, ew2=1.4), "SU", (108, 286), F("SEATTLE UNIVERSITY", WHITE, 166, size=14, y=143, family=OLDSERIF, weight="400"), hdkw=dict(w=150, x=100), sx=92)
viking = path("M16 60C8 50 8 40 14 32C16 44 24 52 36 54ZM62 60C70 50 70 40 64 32C62 44 54 52 42 54Z", "#e8ecf4", stroke=INK, sw=1.2) + path("M20 66C22 50 32 44 39 44C46 44 56 50 58 66L50 72H28Z", "#4a90d0", stroke=INK, sw=1.4) + path("M39 44V72M30 48L28 70M48 48L50 70", "none", stroke=INK, sw=1.4) + path("M24 70L54 70L52 92L39 116L26 92Z", "#dfe6f0", stroke=INK, sw=1.4) + path("M27 76L36 80L34 84L28 82ZM51 76L42 80L44 84L50 82Z", INK) + path("M36 80L39 96L42 80ZM30 98L39 102L48 98L39 116Z", INK)
wa("Western Washington University", "#1f5aa4", g(viking, 12, 10, 1), "WWU", (138, 278), F("WESTERN WASHINGTON UNIVERSITY", "#c8e04a", 142, size=10.6, y=140, family=CON), "#c8e04a", "#c8e04a", tab="#7aa0a8", sx=106, h=66)

# ---------------------------------------------------------------- firefighters

flames = lambda c, seed, lo, hi, step=16: "".join(path(f"M{x} 150C{x - 6} {150 - h * .4:.0f} {x + 14} {150 - h * .5:.0f} {x + 4} {150 - h}C{x + 22} {150 - h * .7:.0f} {x + 26} {150 - h * .4:.0f} {x + 24} 150Z", c) for x, h in [(i * step - 10, lo + (i * seed * 17) % (hi - lo)) for i in range(22)])
fighter = path("M4 150C6 120 2 100 6 84C4 72 12 66 20 64C14 58 14 50 16 48L10 46C14 40 18 36 22 36C32 34 38 42 40 48L42 52L36 54C36 60 34 64 32 66C42 68 48 78 48 90L52 110L46 116L44 150H30L28 126L22 150Z", INK)
wa("Professional Firefighter", [(0, "#b8c4c4"), (.3, "#e8c07a"), (1, "#f2b02a")], flames("#f0862a", 3, 70, 146) + flames("#e0482a", 5, 30, 140, 40) + flames("#f8c83a", 7, 30, 100) + fighter + g(fit("badges.fire_cross", 0, 0, h=44, fill=WHITE, centre="#c8202c", letter="F", lc=WHITE), 36, 94), "PF", (100, 282), F("PROFESSIONAL FIRE FIGHTER", INK, 158, x=151, size=10.4, y=143, family=SLAB, weight="900"), sx=73, y=62, h=54)
wa("Volunteer Firefighter", [(0, "#f8ec5a"), (.6, "#fbf49a"), (1, "#f2e24a")], blooms(160, -6, 0, 34, 96, ("#e8842a", "#c84a1c", "#f2b02a", "#8a2a14"), 3, (3, 9)) + path("M0 150V96C10 90 16 94 20 100C26 92 36 94 38 104C44 98 52 104 52 114C56 126 54 140 56 150Z", "#1a0f0c") + fit("badges.fire_cross", 57, 68, h=48, fill="#c8242c", centre="#5a1418", letter="", lc=WHITE) + circle(57, 68, 9, WHITE, stroke="#5a1418", sw=1) + path("M50 74C52 66 54 62 57 62C62 62 63 68 64 74Z", "#5a1418"), "VF", (108, 284), F("VOLUNTEER FIREFIGHTER", INK, 160, x=149, size=13, y=139, family=CON, weight="800"), sx=92, size=29, ys=(82, 114), y=48, h=66, hdkw=dict(w=160, x=112, y=36), tabkw=dict(x=214, y=16))

# ----------------------------------------------------------- places, wildlife

lt = path("M44 70H66L68 122H42Z", "#d8c8dc", stroke="#5a4a6a", sw=1) + rect(42, 66, 26, 4, "#8a3a4a") + rect(46, 54, 18, 12, "#f4ecc0", stroke="#5a4a6a", sw=1) + path("M44 54L55 44L66 54Z", "#8a3a4a") + path("M2 104L18 84H48L60 104Z", "#a84a5a", stroke="#5a2a34", sw=1) + rect(6, 104, 52, 26, "#d8c8dc", stroke="#5a4a6a", sw=1) + "".join(rect(x, 110, 7, 12, "#5a4a7a") for x in (12, 26, 42))
wa("Lighthouses", [(0, "#c8b0e0"), (.4, "#f0e4f4"), (.7, "#d8c0e4"), (1, "#a888c0")], clouds(((60, 20, 60), (220, 60, 80), (150, 14, 50)), "#fbf4fb", .8) + rect(0, 104, 300, 46, "#b8a4d8") + "".join(path(f"M{(i * 47) % 280} {108 + i * 2.6}q12 -4 26 0", "none", stroke="#e8dcf4", sw=1.4) for i in range(15)) + path("M0 128C30 122 70 126 104 150H0Z", "#5a5a3a") + blooms(30, 60, 124, 100, 148, ("#7a5a4a", "#6a7a3a", "#c87a8a"), 4, (2, 4)) + g(lt, 0, 0), "LH", (107, 288), F("Lighthouses", INK, 122, x=172, size=16, y=145, family=OLDSERIF, weight="400"), hdkw=dict(y=40), sx=87)
madrona = path("M0 0H140C120 14 96 18 84 34C70 52 66 80 56 104C50 126 54 140 60 150H0V110C20 100 34 80 40 56C30 50 10 56 0 60Z", "#8a3418") + path("M84 34C110 30 140 40 170 24M56 60C40 40 20 36 0 34M60 90C80 80 90 76 96 60", "none", stroke="#a8482a", sw=7, cap="round") + path("M20 120C36 100 48 74 56 44M8 130C24 110 40 90 46 62", "none", stroke="#c86a3a", sw=3)
wa("San Juan Islands", [(0, "#c8d8d8"), (.25, "#5ab0c0"), (.7, "#1f8aa4"), (1, "#176a80")], path("M120 34C160 26 220 32 300 28V44H120Z", "#5a8a94") + "".join(path(f"M{100 + (i * 41) % 200} {56 + i * 6}h24", "none", stroke="#8ad0dc", sw=1.4) for i in range(14)) + madrona + blooms(80, 0, 0, 130, 44, ("#2f5a3a", "#4a7a44", "#1f4a30", "#6a8a4a"), 3, (3, 8)) + path("M196 70C200 60 204 58 208 58C206 64 208 68 210 72ZM226 74C228 66 232 64 236 64C234 70 236 72 238 76Z", INK) + path("M210 128C240 116 280 118 300 120V150H200Z", "#4a3a30"), "SJ", (107, 288), F("SAN JUAN ISLANDS", WHITE, 146, size=13.4, y=145), WHITE, WHITE, tab="#3a4a4a", sx=78)
rhodo = "".join(g("".join(g(path("M0 0C-9 -6 -9 -16 0 -20C9 -16 9 -6 0 0Z", "#f07ab4", stroke="#c84a8a", sw=.8), rotate=a) for a in range(0, 360, 72)) + circle(0, 0, 3, "#f8d0e4") + path("M0 0L6 -6M0 0L-4 -8M0 0L7 2", "none", stroke="#a83a74", sw=.8), x, y, .95) for x, y in ((40, 62), (68, 58), (24, 84), (52, 84), (82, 76), (36, 106), (66, 106), (90, 100), (52, 124)))
wa("State Flower", [(0, "#6aa8dc"), (.6, "#a8d0f0"), (1, "#c8e4f8")], path("M100 110C140 90 160 56 176 44L190 40L204 46C220 60 240 92 300 112V150H90Z", "#d8ecfa") + path("M160 66L176 44L190 40L204 46L216 62L200 58L190 68L178 58Z", WHITE) + "".join(g(path("M0 0C-12 -10 -14 -34 0 -50C14 -34 12 -10 0 0Z", c, stroke="#2f6a2c", sw=1), 56, 92, 1.2, rotate=a) for a, c in ((-100, "#4a9a3a"), (-140, "#5aaa44"), (160, "#4a9a3a"), (120, "#5aaa44"), (-60, "#4a9a3a"))) + rhodo, "SF", (118, 288), F("RHODODENDRON", INK, 110, x=165, size=11, y=141), hdkw=dict(w=153, x=99, y=39), sx=91)
wa("Washington State Parks", [(0, "#a8c4e4"), (.35, "#f0e4d4"), (.6, "#8a7a8a"), (1, "#3a3a4a")], peaks(110, 300, 100, 32, 5, 6, "#b88a5a", "#f4e4c4", "#7a5a44") + spires(100, 300, 106, 8, 20, "#3a3a34", 7, 4, 108) + rect(90, 106, 210, 44, "#6a6a8a") + rect(90, 118, 210, 10, "#c8a89a", opacity=.5) + path("M0 0H50C66 30 60 70 76 100L84 150H0Z", "#1f2a24") + blooms(80, 0, 0, 62, 140, ("#24382c", "#2f4a34", "#1a241e"), 5, (4, 10)) + path("M22 14C34 30 28 60 38 80C48 100 40 126 58 150H34C26 120 30 100 20 80C14 60 20 40 12 18Z", "#e8f0f8") + path("M62 150C60 130 56 118 60 100", "none", stroke="#4a7a3a", sw=5), "PK", (112, 294), F("State Parks", INK, 78, x=149, size=14, y=144, family=SLAB, stroke="#d8c8c8", sw=1), hdkw=dict(y=40), sx=97)
wild = lambda design, letters, face, art, name="WASHINGTON'S WILDLIFE", **kw: wa(design, face, art, letters, kw.pop("num", (104, 286)), F(name, "#2a2a2a", 152, x=160, size=12, y=145, family="'Rockwell Condensed',Rockwell,Georgia,serif"), **kw)
bear_up = path("M10 122C8 90 6 60 16 44C10 36 10 24 18 18C24 10 36 10 40 18L52 24L50 32L40 36C46 50 48 62 46 74L52 84L46 88L40 78C42 96 42 110 44 122H30L28 100L24 122Z", "#1f1814") + path("M40 20L52 24L50 32L42 32Z", "#a8784a") + circle(37, 22, 1.4, WHITE)
wild("Washington's Wildlife: Bear", "WB", [(0, "#c8d0dc"), (.3, "#e0e0dc"), (1, "#a8a888")], peaks(0, 300, 60, 18, 13, 7, "#a8b0b8", "#e8ecf0") + path("M0 60C80 50 180 64 300 52V150H0Z", "#b8b49c") + path("M0 90C80 76 200 100 300 84V150H0Z", "#a09c80") + peaks(0, 300, 134, 100, 9, 8, "#8f8c70", None, "#837f64") + g(bear_up, 4, 38, .92) + blooms(40, 20, 130, 96, 148, ("#c87aa8", "#5a7a3a", "#e8a0c0"), 5, (1.4, 3)), sx=79)
buck = put(sh.deer_head("#8a5a3a", "#e8d4b8", "#7a5a3a"), (10, 0, 61.6, 90), 34, 96, h=108)
wild("Washington's Wildlife: Deer", "WD", [(0, "#c8bc98"), (.5, "#b8b488"), (1, "#a8ac7a")], blooms(120, 0, 0, 300, 120, ("#c8a08a", "#b8b080", "#a8a474", "#d0b89a"), 3, (4, 12)) + "".join(conifer(x, b, h, c) for x, b, h, c in ((10, 90, 60, "#4a5a34"), (30, 70, 40, "#5a6a3c"), (112, 60, 34, "#5a6a3c"), (288, 100, 60, "#5a6a3c"), (268, 80, 40, "#6a7a48"))) + buck + meadow(0, 100, 148, "#5a6a34", 3, 16, 60), sx=84)
wild("Washington's Wildlife: Elk", "WE", [(0, "#a8bcd8"), (.4, "#d8e0ec"), (1, "#c8c8cc")], path("M40 100L100 66L136 40L160 28L190 40L230 68L300 96V150H0V110Z", "#dfe6f0") + path("M136 40L160 28L190 40L206 54L186 52L172 70L158 50L144 70L126 54Z", WHITE) + spires(0, 300, 126, 6, 18, "#a8b0b4", 8, 5, 130) + rect(0, 126, 300, 24, "#c8ccc8") + put(bull("#8a5a34", "#b8865a", "#4a3424", "#4a2f1c"), (4, -4, 94, 104), 45, 98, h=98, flip=True), num=(114, 296), sx=94)


def steelhead(k):
    return path("M0 0H300V150H0Z", "#4a5a3a") + path("M60 60C140 40 220 50 300 30V130C240 120 160 140 90 150H40Z", "#a83438") + path("M190 40C220 70 214 110 180 150H230C260 110 262 70 240 36Z", "#c8505a") + path("M0 40C60 50 110 90 130 150H100C80 110 40 80 0 70Z", "#1c1c1e") + path("M0 92C40 100 70 120 84 150H0Z", "#6a3a34") + path("M20 82C60 90 90 116 104 150", "none", stroke="#c8ccd4", sw=6) + circle(54, 28, 22, "#d8a02a", stroke=INK, sw=3) + circle(52, 28, 10, INK) + circle(48, 24, 3, WHITE) + blooms(70, 90, 0, 300, 50, (INK,), 4, (1.4, 3.4)) + "".join(path(f"M{230 + i * 12} 120q6 -10 12 0", "none", stroke="#d8dce0", sw=1.4) for i in range(6)) + T("DeYoung", 9, "#c86a4a", 32, x=22, y=134, family=HAND, rotate=-14)


wa("Washington's Wildlife: Steelhead", "#4a5a3a", steelhead, "WS", (112, 292), F("Steelhead", "#e8c04a", 96, x=149, size=17, y=143, family=SLAB, stroke="#2a1c14", sw=2), "#e8b04a", WHITE, tab="#8a8a7a", sx=66, hdkw=dict(y=42))
wa("Wild on Washington: Eagle", [(0, "#7a3a4a"), (.3, "#c8604a"), (.6, "#f0b07a"), (1, "#8a3a4a")], clouds(((200, 14, 90), (80, 30, 70), (260, 50, 60)), "#5a2a3a", .5) + circle(196, 92, 14, "#fbe8b8", .9) + path("M0 130C80 124 200 134 300 128V150H0Z", "#3a1c28") + put(sh.eagle_head("#2a1c18"), (3, 5, 61, 59), 36, 102, w=80, flip=True), "WW", (108, 292), F("Wild on Washington", "#f2e07a", 142, x=161, size=13, y=145, family=OLDSERIF, style="italic", weight="500"), sx=87)

# ------------------------------------------------------------ general interest

wa("Amateur Radio Operator (HAM)", "#fdfdfd", rainier(), "", (45, 256), F("EVERGREEN STATE", RED, 150, x=148, size=15), RED, tab=PALE, hdkw=dict(w=168, x=100), chars="N0ABC", y=55, h=66)


def biplane():
    return path("M10 88C30 82 60 84 92 92L98 80L104 82L102 98C70 104 30 102 12 98Z", "#e8c02a", stroke="#5a4a14", sw=1) + path("M0 66L74 60L78 66L4 73ZM6 98L66 100L64 106L8 104Z", "#e8c02a", stroke="#5a4a14", sw=1) + path("M10 88C30 82 50 84 60 88L58 100C40 102 24 100 12 98Z", "#3a7ab4") + path("M18 72V98M54 66V99M30 71L42 98", "none", stroke="#4a4a4a", sw=1.4) + circle(11, 93, 6, "#3a3a3a") + path("M7 74V112", "none", stroke="#3a3a3a", sw=2) + circle(28, 116, 6, INK) + circle(46, 116, 6, INK) + path("M30 104V114M44 104V114", "none", stroke=INK, sw=1.6)


wa("Fly Washington Aviation", [(0, "#8ab0dc"), (.5, "#dfe8f2"), (1, "#c4d0dc")], path("M0 130L50 100L90 70L126 44L152 34L184 46L220 74L260 100L300 118V150H0Z", "#e4eaf2") + path("M50 100L90 70L126 44L152 34L184 46L220 74L260 100L230 92L214 100L196 78L178 96L160 66L146 92L128 70L108 98L88 88L70 104Z", WHITE) + peaks(-6, 306, 150, 116, 14, 4, "#a8b8cc") + biplane(), "AV", (157, 296), F("CELEBRATE AVIATION", WHITE, 144, x=151, size=12.4, y=143, style="italic", stroke="#5a7a9a", sw=1.6), "#2a7ac0", hdkw=dict(x=122, w=164, y=41), sx=122, over=T("Fly", 20, "#2a7ac0", 28, x=20, y=38, family=BRUSH, rotate=-6), tabkw=dict(x=213), h=70)
note = lambda x, y, s, c="#6a4a9a": g(oval(0, 0, 5, 3.6, c, rotate=-20) + oval(14, -3, 5, 3.6, c, rotate=-20) + path("M4 -1V-20L18 -24V-4M4 -16L18 -20", "none", stroke=c, sw=2.4), x, y, s)
wa("Music Matters", [(0, "#f2a01c"), (.4, "#f8d83a"), (1, "#e88a1c")], "".join(path(f"M0 {24 + i * 5}C60 {i * 5 + 10} 110 {90 + i * 5} 170 {50 + i * 5}C220 {20 + i * 5} 260 {60 + i * 5} 300 {100 + i * 5}", "none", stroke="#8a8a5a", sw=.8) for i in range(5)) + note(190, 30, 1) + note(18, 134, 1.1) + note(266, 136, 1.1) + note(282, 52, .7), "", (32, 270), F("MUSIC MATTERS", "#7a2a2a", 138, x=152, size=14.4, y=139, family="'Optima','Gill Sans',sans-serif", weight="800"), chars=None, over="", hdkw=dict(w=150, x=102, y=33), tabkw=dict(x=212, y=16), y=48, h=68, n=6)


def cyclist():
    wheel = lambda x, y: circle(x, y, 17, "none", stroke=INK, sw=2.6) + "".join(path(f"M{x} {y}L{x + 16 * ins.math.cos(a * ins.math.pi / 5):.1f} {y + 16 * ins.math.sin(a * ins.math.pi / 5):.1f}", "none", stroke="#8a8a90", sw=.5) for a in range(10))
    return wheel(20, 112) + wheel(56, 124) + path("M20 112L32 92L54 96L56 124M32 92L38 118L54 96M20 112L38 118", "none", stroke="#3a6ab8", sw=2.6) + path("M28 86C22 74 28 64 40 60L54 64L64 78L68 90L62 92L54 78L46 76L44 86Z", "#f2c81c", stroke=INK, sw=1) + path("M28 86L42 84L52 98L42 120L36 118L42 100L30 94Z", "#7a5ab0", stroke=INK, sw=1) + circle(54, 58, 6, "#e0a87a") + path("M44 58C44 46 62 46 63 56L46 60Z", "#e8602a", stroke=INK, sw=1)


wa("Share the Road", [(0, "#5a9ac8"), (.4, "#c8e0ec"), (.7, "#a8d08a"), (1, "#6a9a5a")], path("M90 44L130 14L146 6L164 14L210 44V60H90Z", "#7a9ac4") + path("M124 18L146 6L168 16L158 22L148 16L136 26Z", WHITE) + peaks(0, 300, 76, 50, 9, 5, "#8ab0c8", floor=86) + path("M0 84C80 74 200 88 300 78V150H0Z", "#a8d48a") + path("M0 140C100 120 200 126 300 132V150H0Z", "#5a5e62") + g(cyclist(), 4, 0), "BK", (107, 288), F("SHARE THE ROAD", "#f2e01c", 146, x=149, size=14.6, y=146, family=FAT, weight="900", stroke=INK, sw=2.4), sx=87, hdkw=dict(y=40))
dancers = path("M14 12C14 4 26 4 26 12L30 14L24 18L28 30L38 26L40 30L28 38L30 52L36 78L28 80L20 56L12 80H4L10 52L8 34L2 24L8 20Z", "#d8242c") + path("M46 14C46 6 56 6 56 14C56 20 54 22 52 22L56 34L66 24L70 28L58 42L74 62L60 66L62 80H56L54 68L48 80H42L46 66L32 60L44 42L36 30L40 28L46 34L48 22Z", "#d8242c")
wa("Square Dancer", "#fdfdfd", rainier() + g(dancers, 206, 48, .84), "SD", (20, 194), F("Square Dancers", "#c8242c", 138, x=155, size=15.4, y=144, family=SLAB, weight="800"), "#c8242c", tab=PALE, sx=281, ys=(70, 114), size=30, sc="#1f3a8a", hdkw=dict(w=168, x=100), y=52)


def vineyard(k):
    rows = "".join(path(f"M150 58L{x} 150H{x + 16}L152 58Z", c) for x, c in zip(range(-260, 560, 32), ("#2f4a24", "#4a6a2c") * 14))
    return rows + path("M0 0H300V40C240 60 200 50 150 58C100 62 40 66 0 74Z", "#c8a46a") + path("M0 0H300V14C200 24 100 10 0 20Z", "#a8c4dc") + path("M60 18C120 30 200 20 220 40C180 56 100 40 40 62L0 70V50C40 44 80 40 60 18Z", "#3f8ab8") + path("M180 60C230 50 270 54 300 48V70L200 74Z", "#5a7a34") + rect(1.6, 1.6, 296.8, 146.8, "none", rx=9, stroke=WHITE, sw=3)


wa("Washington Wine Commission", "#3f5a2c", vineyard, "WC", (112, 280), F("WA WINE COUNTRY", WHITE, 144, size=10.6, y=141, family=ROUND, weight="700"), WHITE, WHITE, tab="#d8d8c8", sx=88)

# --------------------------------------------------------------------- sports

wa("Seattle Kraken", "#0c2340", topo("#1a3a5a", 2.4, 7, ((40, 40), (130, 110), (230, 60), (290, 130)), 8, 11) + T("S", 82, "#6ac0c8", 46, x=37, y=117, family=OLDSERIF, weight="900", stroke=WHITE, sw=2) + "".join(circle(x, y, 4, "none", stroke="#3a5a7a", sw=1) for x, y in ((58, 9), (241, 9), (58, 141), (241, 141))), "SK", (109, 291), F("SEATTLE KRAKEN", "#8ad0dc", 102, size=12, y=143, family=CON), WHITE, WHITE, tab="#6a7a90", tab_face="#a8b0bc", tc=INK, sx=87, ys=(80, 114), size=25)
rose = lambda c1, c2: "".join(g(path("M0 0L-5 -8L0 -24Z", c1) + path("M0 0L5 -8L0 -24Z", c2), rotate=a, s=1 if a % 90 == 0 else .62) for a in (45, 135, 225, 315, 0, 90, 180, 270))
wa("Seattle Mariners", "#0f3a6a", g(rose("#1f6a7a", "#3f7a94"), 196, 78, 4.4, opacity=.55) + "".join(path(d, "none", stroke="#a83a4a", sw=1.6, opacity=.7) for d in ("M150 10C170 24 210 26 240 8M160 12l-2 6M176 18l-2 6M194 20v6M212 18l2 6M228 12l3 6", "M160 146C180 130 220 128 246 142")) + circle(45, 84, 39, "#0f2f56", stroke=WHITE, sw=1.4) + circle(45, 84, 25, WHITE) + circle(45, 84, 22, "#1f7a7a") + g(rose("#c8d4dc", WHITE), 45, 84, .92) + ins.arc_text("SEATTLE", 28.6, 0, 9, WHITE, span=110, family=SANS, cx=45, cy=84) + ins.arc_text("MARINERS", 28.6, 180, 9, WHITE, span=124, family=SANS, inside=True, cx=45, cy=84), "SM", (130, 278), F("SEATTLE MARINERS", "#dfe8ee", 180, size=15, y=141, family=OLDSERIF, weight="500"), WHITE, WHITE, tab="none", hdkw=dict(w=164, x=114, y=28), sx=103, ys=(80, 109), size=26, y=48, h=68)
wa("Seattle Sounders FC", [(0, "#4ab87a"), (1, "#6ac48a")], path("M24 14H296V44H180V24H24Z", "#1f5aa8") + path("M14 24H176V50H14Z", "#1f5aa8") + path("M280 14V44M286 14V44M292 14V44", "none", stroke="#4ab87a", sw=1.4) + rect(4, 4, 292, 142, "none", rx=8, stroke="#1f6a9a", sw=1.4) + path("M10 66L36 60L62 66V94C60 110 48 118 36 124C24 118 12 110 10 94Z", "#2f9a6a", stroke="#1f5a94", sw=2.4) + needle(36, 78, .5, "#174a80") + path("M34.6 82H37.4L40 118H32Z", "#174a80") + T("19", 7, "#1f5a94", x=22, y=101) + T("74", 7, "#1f5a94", x=50, y=101), "FC", (101, 278), F("SOUNDERS", "#1f5aa8", 70, x=146, size=12.4, y=142, family=FAT, weight="900"), WHITE, WHITE, tab="#dff4e4", tab_face="#6ac48a", sx=74)
wa("Seattle Storm", "#22332f", rect(2, 2, 296, 146, "none", rx=8, stroke="#3ad81c", sw=3) + path("M6 92C10 66 60 52 84 62C108 66 106 84 96 96C88 112 40 126 24 118C6 114 4 102 6 92Z", "#3ad81c", stroke=WHITE, sw=1.4) + path("M80 66C56 66 34 76 38 86C42 94 60 92 58 100C54 108 34 110 20 112C46 116 80 106 78 92C76 84 58 84 60 78C62 72 72 68 80 66Z", "#f8f04a", stroke=WHITE, sw=1.4), "SE", (154, 288), F("///SEATTLE STORM///", "#f2e83a", 130, x=151, size=12.4, y=142, style="italic", weight="900"), WHITE, WHITE, tab="#6a7a74", sx=115, size=25)
flake = lambda x, y, s: g("".join(g(path("M0 0V-12M0 -6L-4 -10M0 -6L4 -10", "none", stroke="#8ab4e4", sw=1.4), rotate=a) for a in range(0, 360, 60)), x, y, s, opacity=.7)
wa("Ski and Ride", [(0, "#1f4a9a"), (.6, "#3a7ac8"), (1, "#1f4a94")], "".join(flake(x, y, s) for x, y, s in ((110, 20, 1), (240, 50, 1.4), (150, 60, .8), (200, 110, 1.2), (276, 90, 1), (90, 100, .9), (30, 30, .9), (264, 128, .8))) + put(skier("#d8c81c", "#2b2f4a", INK, "#e8602a"), SKIER, 44, 96, w=74) + g(path("M0 26L8 14L4 4L14 0L22 8L30 4L32 8L22 16L24 26L34 34L30 38L14 28L4 34Z", "#f2d02a") + circle(14, -4, 5, "#2b2f4a") + path("M-4 38L38 44L40 48L-4 42Z", "#e8602a"), 170, 14, 1) + rect(1.6, 1.6, 296.8, 146.8, "none", rx=8, stroke=WHITE, sw=3), "SN", (112, 292), F("Ski & Snowboard Paradise", "#e8dc3a", 142, x=152, size=13, y=139, family=BRUSH), WHITE, WHITE, tab="#1a3a74", sx=91)
racket = oval(58, 74, 24, 28, "#f4f0d0", "#8a7a3a", 3, rotate=20) + path("M42 58L74 90M38 70L66 98M52 50L80 76M74 54L40 88M80 66L50 98M62 48L36 76", "none", stroke="#a89a6a", sw=.8) + path("M48 98L20 138L12 134L40 94Z", "#e8d86a", stroke="#8a7a3a", sw=1) + circle(63, 74, 9, "#d8e04a", stroke="#8a9a2a", sw=1) + path("M56 70C60 74 60 78 58 82", "none", stroke=WHITE, sw=1.2)
wa("Tennis", [(0, "#f4f0dc"), (.5, "#ecdcc0"), (1, "#c8d8a8")], "".join(path(f"M{x} 90L{x - 6} 146", "none", stroke="#8a84a4", sw=1.6) for x in range(10, 300, 15)) + "".join(path(f"M0 {y}C100 {y + 4} 200 {y - 3} 300 {y + 2}", "none", stroke="#8a84a4", sw=1.6) for y in (102, 114, 126, 138)) + path("M0 86C100 92 200 84 300 90V96C200 90 100 98 0 92Z", "#fbfbf4", stroke="#a8a4b8", sw=.8) + racket, "TN", (131, 288), F("courts for our community", "#3a7a3a", 154, x=150, size=13, y=145, family=HAND, weight="700"), "#2f7a3a", tab="#6a8a5a", sx=100)
wrestler = path("M26 30C24 18 40 14 46 24C48 32 44 38 38 38L40 46L56 60L68 54L72 60L58 70L42 64L40 84L54 104L50 124H42L42 108L26 94L18 110L20 128H8L8 104L18 84L16 60C16 48 24 42 30 40Z", WHITE) + path("M18 50C26 40 38 44 40 52L42 84L26 94L16 82Z", "#e8962a") + path("M26 30C24 16 42 12 46 24L36 28Z", "#e8962a") + rect(40, 118, 13, 8, "#e8962a") + rect(7, 122, 14, 8, "#e8962a")
wa("Wrestling", "#1f4a34", path("M0 120C10 100 30 96 40 100C20 104 10 122 20 150H0Z", "none", stroke=WHITE, sw=2.4) + g(wrestler, 6, 42, .74), "WR", (120, 292), F("SUPPORT WRESTLING", "#e8d08a", 120, size=10.4, y=144), WHITE, "#f0d890", tab="#143524", sx=91)

# --------------------------------------------------------------------- tribes


def basket(k):
    return "".join(circle(210, 80, r, "none", stroke="#6a1f24", sw=3) for r in range(10, 200, 9)) + path("M9 56C24 48 72 48 87 56L74 120C64 128 32 128 22 120Z", "#c8a47a", stroke="#3a1a14", sw=1.4) + oval(48, 55, 39, 6, "#5a3424", "#3a1a14", 1) + "".join(path(f"M{12 + i * 1.6:.0f} {64 + i * 8}C36 {70 + i * 8} 60 {70 + i * 8} {84 - i * 1.6:.0f} {64 + i * 8}", "none", stroke="#7a5a3a", sw=.8) for i in range(7)) + "".join(rect(x + (y // 8 % 2) * 5, y, 5, 5, "#c8242c" if (x + y) % 3 else "#1c1412") for y in range(70, 116, 8) for x in range(26, 66, 10)) + "".join(circle(x, y, 4, "none", stroke="#a87a4a", sw=1) for x, y in ((59, 10), (242, 10), (59, 141), (242, 141)))


wa("Chehalis Tribe", "#4a1216", basket, "CT", (113, 288), F("WASHINGTON", "#f2e4c0", 138, x=151, size=15.4, y=143, weight="700"), "#f2dca0", WHITE, tab="#a88a7a", sx=101, ys=(84, 110), size=20, hdkw=dict(body="THE CHEHALIS TRIBE", w=188, x=102, y=39, size=19, weight="600"))
mseal = circle(43, 78, 32, "#8accd4", stroke="#1c2a34", sw=1.4) + path("M11.6 84C18 96 30 108 43 110C58 108 70 98 74.6 84Z", "#e8dcc4") + path("M22 76L34 64L42 60L50 64L64 76Z", WHITE, stroke="#1c2a34", sw=.8) + rect(16, 78, 54, 22, "#f4ecdc") + T("INDIAN", 10, INK, 34, x=43, y=88) + T("TRIBE", 10, INK, 28, x=43, y=98) + ins.arc_text("MUCKLESHOOT", 24, 0, 8, INK, span=150, family=SANS, cx=43, cy=78) + "".join(path(f"M{x} {y}l-3 12l3 10l3 -10Z", WHITE, stroke=INK, sw=.7) for x, y in ((18, 102), (30, 108), (43, 110), (56, 108), (68, 102)))
wa("Muckleshoot Tribe", [(0, "#f0d4b8"), (.4, "#e8e0cc"), (1, "#8accc8")], circle(218, 70, 74, "#f4c4b0", .8) + "".join(path(d, "none", stroke="#c8d8cc", sw=5) for d in ("M170 50C186 38 206 40 212 54", "M226 54C234 40 256 38 268 50", "M176 62C190 54 204 58 208 66C196 72 184 70 176 62Z", "M230 66C240 56 254 56 262 62C254 72 240 72 230 66Z", "M208 70C204 90 210 98 220 98C230 98 234 90 230 70", "M186 112C206 100 234 100 252 112C234 124 206 124 186 112Z")) + mseal, "MT", (113, 288), F("WASHINGTON", "#1f3a44", 136, x=151, size=15, y=143, weight="700"), "#2f4a54", tab=INK, sx=96, ys=(84, 112), hdkw=dict(body="MUCKLESHOOT INDIAN TRIBE", w=188, x=101, y=39, size=15, weight="500"))
salmon = lambda c, bg: path("M0 40C14 18 44 6 70 12L92 0L88 20L94 38L70 30C52 44 26 52 0 40Z", c) + path("M8 38C14 32 22 32 24 38C20 42 12 42 8 38ZM30 26C40 20 50 22 52 28C44 34 34 34 30 26ZM34 40C44 38 50 34 58 30M58 18C66 16 72 18 74 22M80 12L84 20L80 28", "none", stroke=bg, sw=2.6)
wa("Puyallup Tribe", "#fdfdfd", g(salmon("#d8d8da", "#fdfdfd"), 240, 14, -1.9, 2.4, rotate=0) + g(salmon("#1c1c20", WHITE), 66, 74, -.66, .84), "TM", (107, 284), F("WASHINGTON", INK, 134, x=150, size=15, y=143, weight="700"), sx=76, hdkw=dict(body="PUYALLUP TRIBE OF INDIANS", w=182, x=101, y=39, size=15, weight="500"))
