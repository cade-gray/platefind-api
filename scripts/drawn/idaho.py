"""Idaho's plates, drawn against the pictures in the Transportation
Department's Interactive Plate Programs Guide (apps.itd.idaho.gov, Dec 2026);
references are in reference-images/idaho/. Nearly all use the state's scenic
base: a maroon band fading to white, pale blue mountains and a line of dark
firs, with a white box for the sticker at the lower right. The veteran plates
have flat maroon and navy bands, and the newer designs have faces of their own."""

import dies
import insignia as ins
import shapes as sh
import varsity
from fitted import fit
from kit import OLDSERIF, SANS, circle, drawn, g, path, rect, star
from lettering import lab
from mt import BRUSH, CON, FAT, MY, ROUND, SLAB, T, oval
from mt_groups3 import PUP, PUSS, pup, puss
from northwest import GADSDEN, INK, PLANE, SKIER, WHITE, blooms, bull, clouds, conifer, gadsden, heart, meadow, peaks, plane, put, rider, skier, spires

MAROON, NAVY, HILL = "#7b1026", "#11122e", "#a4bbdb"
SI = "'Rockwell','Lubalin Graph','Clarendon',Georgia,serif"


def idaho(design):
    return drawn("Idaho", design)


def IDAHO(fill=WHITE, x=150, y=33, w=100, size=29, family=SI, style="italic", weight="700", **kw):
    return lab(x, y, "IDAHO", size, fill, w, family, weight, style=style, **kw)


def scenic(k, box=True):
    """The scenic base."""
    k.face = k.lin([(0, MAROON), (.2, MAROON), (.27, "#a04a58"), (.36, WHITE), (1, WHITE)])
    k.add(peaks(-6, 306, 126, 80, 13, 8, HILL, WHITE, floor=126), path("M0 96L40 100L90 92L150 102L210 94L260 88L300 96V128H0Z", HILL), spires(-4, 306, 122, 5, 14, NAVY, 4.4, 5, 126), rect(0, 121, 300, 29, NAVY))
    if box:
        k.add(rect(249, 123, 37, 19, WHITE))


def num(k, chars, x0, x1, y=43, h=58, s=6, fill=INK):
    if " " not in chars:
        return dies.fit(chars, x0, x1, y, h, s, fill, .76)
    a, b = chars.split()
    p = (x1 - x0) / (len(a) + len(b) + .3)
    return dies.run(a, x0, y, round(p * .78, 2), h, s, round(p, 2), fill) + dies.run(b, round(x0 + p * (len(a) + .5), 2), y, round(p * .78, 2), h, s, round(p, 2), fill)


def foot(body, w=None, x=150, y=141, size=13, family=SLAB, fill=WHITE, **kw):
    return T(body, size, fill, w, x=x, y=y, family=family, **kw)


def scene(design, art, letters, x0, x1, name=None, over="", hd=None, tail=True, n=5):
    """A plate on the scenic base: a picture at the left, then the number."""
    @idaho(design)
    def fn(k):
        scenic(k)
        k.add(IDAHO(**(hd or {})), art(k) if callable(art) else art, name or "")
        k.over(num(k, k.number(n) + letters if tail else letters + k.number(n), x0, x1), over)
    return fn


# ------------------------------------------------------------- general plates

@idaho("Retro black-and-white World Famous Potatoes")
def retro_black(k):
    k.face = "#050505"
    k.add(T("IDAHO", 24, WHITE, 90, x=152, y=31, family=OLDSERIF, weight="400", style="italic"), rect(249, 114, 51, 36, WHITE))
    k.over(num(k, k.number(5) + "FP", 42, 264, 45, 58, 5.4, WHITE), T("WORLD FAMOUS POTATOES", 11, WHITE, 158, x=152, y=135, family="'DIN Alternate','Eurostile',Arial,sans-serif"))


@idaho("Retro teal-on-white World Famous Potatoes")
def retro_teal(k):
    c = "#1f8f92"
    k.face = "#fefefe"
    k.add(rect(6, 33, 288, 4.4, c), path("M178 36L196 30L210 20L222 28L236 14L250 26L262 16L280 32L294 36V38H178Z", c), path("M198 33L210 25L220 32M226 32L236 20L248 31M254 31L262 22L276 33", "none", stroke=WHITE, sw=2.2))
    k.add(rect(76, 12, 104, 24, "#fefefe"), T("IDAHO", 27, c, 98, x=128, y=35, family=SLAB, weight="900"), conifer(126, 35, 24, "#fefefe"))
    k.over(num(k, k.number(7), 42, 258, 54, 58, 5.8, c), T("WORLD FAMOUS POTATOES", 12, c, 156, x=150, y=138, family="'DIN Alternate','Eurostile',Arial,sans-serif"))


@idaho("America 250")
def america(k):
    k.face = "#1d2340"
    k.add("".join(star(x, y, 9, "#2a3154") for x, y in ((20, 20), (60, 34), (30, 70), (76, 90), (14, 116), (120, 116), (150, 60), (180, 100), (190, 20), (100, 14))))
    k.add(ins.wave(212, 0, 96, 152, .16, .3, .9, "#c8303a", WHITE, "#2a3466", .5), path("M212 0C250 30 200 60 226 90C246 112 240 134 252 150H196V0Z", "#1d2340"))
    k.over(T("IDAHO", 31, WHITE, 112, x=148, y=33, family=FAT, weight="900"), num(k, k.number(6), 34, 198, 43, 58, 7.4, WHITE), T("1776", 9, "#e8b05a", 20, x=133, y=123, weight="700"), star(148, 120, 3, "#d8404a"), T("2026", 9, "#e8b05a", 22, x=163, y=123, weight="700"), T("AMERICA 250", 15, WHITE, 100, x=148, y=137.6, family=FAT, weight="900"))
    k.over("".join(circle(x, y, 4, WHITE) for x, y in ((60, 15), (60, 134), (237, 134))))


@idaho("Agriculture")
def farm(k):
    k.face = k.lin([(0, "#e6ddc0"), (.25, "#dcd6bc"), (1, "#a89a74")])
    k.add(sh.sun_rays(36, 26, 20, 60, "#e8a838", 180, 360, 13, 2.4), circle(36, 26, 17, "#e8a838"), peaks(0, 300, 52, 18, 7, 9, "#8fb0ae"), peaks(0, 300, 60, 34, 8, 3, "#6a9694"), path("M0 50C80 44 180 60 300 40V150H0Z", "#a59a72"))
    k.add("".join(path(f"M{x} 150C{x + 20} 110 {x + 80} 76 {x + 150} 54", "none", stroke="#8f8258", sw=5) for x in range(-90, 260, 34)), path("M160 50C210 36 260 30 300 30V70C250 60 200 60 160 50Z", "#7f8a5a"))
    k.add("".join(put(__import__("northwest").cow("#3a3a34"), (0, 0, 60, 42), x, y, w=20) for x, y in ((230, 32), (256, 40))), "".join(rect(x, y, 14, 9, "#c8a850", rx=4) for x, y in ((266, 26), (280, 26), (273, 18), (278, 36))))
    k.add(path("M0 134C60 124 200 130 300 126V150H0Z", "#33443f"), "".join(g(fit("motifs.wheat", 0, 0, h=78, c="#3a4a34"), x, y, 1, rotate=r) for x, y, r in ((18, 98, -10), (36, 92, 8), (8, 110, -20))), path("M290 140C280 120 270 116 262 118M286 130C284 110 288 96 296 88M280 122C272 104 262 100 256 104", "none", stroke="#2f3f38", sw=2), "".join(oval(x, y, 9, 6, "#33443f", rotate=r) for x, y, r in ((262, 116, 20), (256, 102, -20), (280, 100, 60), (294, 88, 40), (286, 112, -30), (272, 128, 10), (292, 122, 0))))
    k.over(T("IDAHO", 14, "#2f3f3a", 58, x=150, y=27, family=FAT, weight="900"), num(k, k.number(7), 48, 252, 49, 56, 5.2, "#fbfaf2"), path("M66 121L72 114.6H224L230 121L224 127.4H72Z", "#e8b04a"), T("• HARVEST THE FUTURE •", 9, "#2f3f3a", 138, x=148, y=124.6, weight="800"))


@idaho("Forests Forever")
def forests(k):
    k.face = k.lin([(0, "#7fb4c8"), (.25, "#d8e4c0"), (.5, "#4a8a4a"), (1, "#0f4a34")])
    k.add(clouds(((60, 20, 50), (220, 16, 60)), "#f2efd0", .6), peaks(0, 300, 76, 22, 7, 6, "#4a8a5a", None, "#2f6a48"), peaks(0, 300, 110, 50, 9, 4, "#2f7a4a", None, "#1f5a38"), path("M0 104C90 90 200 112 300 96V150H0Z", "#1a5a38"), "".join(conifer(x, 150, h, c) for x, h, c in ((10, 88, "#0f4a30"), (30, 66, "#1a6040"), (270, 80, "#0f4a30"), (288, 96, "#134f34"), (250, 58, "#1a6040"), (52, 48, "#0f4a30"))), rect(250, 134, 50, 16, WHITE), rect(252, 118, 48, 32, WHITE))
    k.over(T("IDAHO", 29, "#1a6a3a", 88, x=149, y=31, family=FAT, weight="900", stroke="#e8f0d0", sw=1.2), num(k, k.number(6) + "F", 25, 278, 38, 66, 7, WHITE), T("FORESTS FOREVER", 18, "#4aa84a", 164, x=148, y=118, family=FAT, weight="900", stroke="#0f3a28", sw=1.6), T("MANAGE | HARVEST | PLANT | REPEAT", 9, WHITE, 166, x=149, y=131, weight="800"))


@idaho("An Appeal to Heaven")
def appeal(k):
    c = "#8a9a72"
    k.face = "#fefefe"
    k.add(rect(4, 4, 292, 142, "none", rx=9, stroke="#5a5b5e", sw=1), T("IDAHO", 28, "#6a6b6e", 102, x=148, y=27, family=OLDSERIF, weight="400", style="italic"), oval(142, 112, 24, 6, c, "#5a6a4a", .8), rect(139, 90, 6, 22, "#7a5a3a"), conifer(142, 98, 66, c, "#5a6a4a"))
    d = k.number(6)
    k.over(num(k, d[:3], 20, 108, 46, 60, 5.6, "#17171a"), num(k, d[3:], 184, 272, 46, 60, 5.6, "#17171a"), T("AN APPEAL TO HEAVEN", 11, "#6a6b6e", 154, x=148, y=135, family="'Optima','Gill Sans',sans-serif", weight="500"))


spots = "".join(circle(x, y, r, WHITE) for x, y, r in ((30, 26, 4), (22, 28, 3), (36, 32, 3), (26, 34, 2.6), (18, 34, 2), (40, 25, 2.4), (31, 38, 2)))
def appaloosa(c="#9f958e", dk="#4a423e"):
    """A spotted horse at a gallop, facing left, 102x60."""
    return path("M80 18C90 14 98 20 102 34C96 28 90 26 82 26Z", dk) + path("M62 36L72 44L69 58L74 58L79 43L86 43L95 54L98 51L89 39L82 32ZM26 34L13 39L7 50L11 52L18 44L33 42L27 54L31 56L42 42Z", dk) + path("M3 22L5 26L11 25L18 20C20 27 22 33 27 37C36 43 50 41 62 38C70 41 80 40 83 33C85 26 83 18 78 15C68 12 58 18 47 17C39 16 31 10 24 5L17 3L16 -1L13 4C9 9 6 16 3 22Z", c) + path("M16 2C26 3 38 10 46 18C38 17 34 19 30 15C27 15 24 11 21 9Z", dk) + path("M58 17C66 12 82 13 84 24C84 32 78 36 70 34C62 32 58 26 58 17Z", "#f2eee8") + "".join(circle(x, y, 1.5, dk) for x, y in ((64, 19), (70, 17), (76, 19), (67, 24), (73, 24), (79, 25), (70, 30), (77, 31), (62, 24))) + circle(12, 12, 1.1, INK)


scene("Appaloosa", path("M0 118C24 100 60 104 92 128L116 150H0Z", "#4aa84a") + g(appaloosa(), 0, 57, .98), "B", 104, 282, T("APPALOOSA", 14, WHITE, 110, x=164, y=141, family=SLAB, weight="900", style="italic", stroke=NAVY, sw=2), T("Discover", 11, WHITE, 44, x=66, y=26, family=BRUSH) + T("Heritage", 11, WHITE, 46, x=236, y=26, family=BRUSH))


@idaho("Capitol Commission")
def capitol(k):
    b = "#1f4a8a"
    k.face = "#fdfdfd"
    dome = path("M10 112H70V72H10ZM4 112H76V118H4Z", b) + "".join(rect(x, 78, 3, 30, WHITE) for x in range(15, 68, 7)) + rect(16, 60, 48, 10, b) + "".join(rect(x, 61.4, 2, 7, WHITE) for x in range(20, 62, 5)) + path("M18 58C18 36 30 26 40 26C50 26 62 36 62 58Z", b) + path("M30 56C30 42 34 32 40 30M50 56C50 42 46 32 40 30M22 56C24 42 30 34 36 30M58 56C56 42 50 34 44 30", "none", stroke=WHITE, sw=1) + rect(35, 16, 10, 10, b) + path("M35 16C35 10 45 10 45 16ZM39.4 11V2H40.6V11Z", b)
    k.add(g(dome, -2, 8, .9, .96), "".join(fit("motifs.gull", x, y, w=w, c=c, ) for x, y, w, c in ((92, 24, 9, "#2a3a7a"), (100, 32, 9, "#2a3a7a"), (180, 34, 10, "#4a7ac0"), (196, 24, 11, "#6a8ac8"), (212, 16, 12, "#6a9ad8"), (226, 28, 12, "#8aa8d8"), (206, 40, 10, "#4a7ac0"))))
    k.add("".join(star(x, y, r, c) for x, y, r, c in ((238, 24, 6, "#e8c04a"), (252, 32, 6, "#e8b84a"), (262, 44, 6, "#e8a84a"), (258, 58, 6, "#d8403a"), (270, 66, 6, "#c8303a"), (262, 80, 6, "#d8303a"), (272, 90, 5, "#a8705a"), (256, 100, 6, "#a8705a"), (238, 108, 6, "#8a5a4a"), (222, 120, 6, "#c8303a"))), rect(245, 114, 40, 21, "#1f3f7a"))
    k.over(T("IDAHO", 25, "#c8303a", 76, x=147, y=27, family=OLDSERIF, weight="400"), num(k, k.number(4) + "R", 73, 226, 44, 56, 5.6), T("CAPITOL", 24, "#c8303a", 78, x=145, y=125, family=OLDSERIF, weight="400"), T("RESTORATION", 10, b, 68, x=158, y=135, family=OLDSERIF, weight="400"))


scene("Centennial", conifer(18, 128, 86, NAVY) + conifer(34, 128, 44, NAVY), "", 57, 264, T("CENTENNIAL", 17, WHITE, 144, x=149, y=142, family=SLAB, weight="900", style="italic"), T("1890", 18, WHITE, 40, x=30, y=27, family=SI, style="italic") + T("1990", 18, WHITE, 42, x=268, y=27, family=SI, style="italic"), n=7)


def lifted():
    return path("M58 42C76 26 96 46 86 70C80 88 66 104 54 122C62 104 72 90 77 74C82 56 72 40 58 50C48 38 30 34 16 36C28 26 48 28 58 42Z", "#d8303a") + path("M0 78H20L24 66L30 90L36 74H60L64 60L70 84L74 76H96", "none", stroke="#d8303a", sw=1) + path("M36 128C34 110 36 96 42 88C38 78 44 70 54 70C64 72 66 82 60 90C66 100 66 116 64 128ZM42 90C32 82 26 70 26 58L32 58C34 68 40 78 48 82ZM10 74C10 60 14 52 22 48C18 40 24 32 32 34C40 36 40 46 34 50C40 54 40 62 34 66L28 84L22 82L24 70L16 80Z", "#2b2b30")


scene("Choose Life", lifted(), "CL", 100, 282, T("~CHOOSE LIFE~", 13, WHITE, 112, x=149, y=141, family="'Optima','Gill Sans',serif", weight="500"), n=4)


@idaho("Don't Tread On Me")
def tread(k):
    k.face = "#f8da10"
    k.add(rect(249, 113, 51, 37, WHITE), T("IDAHO", 24, INK, 84, x=150, y=31, family=FAT, weight="900"), meadow(114, 192, 116, "#3a6a2a", 3, 12, 60, 1.6), put(gadsden(INK, "#f8da10"), GADSDEN, 150, 78, h=70))
    d = k.number(6)
    k.over(num(k, d[:3], 20, 110, 43, 60, 5.6, "#17171a"), num(k, d[3:], 184, 274, 43, 60, 5.6, "#17171a"), T("DON'T TREAD ON ME", 14.6, INK, 160, x=150, y=138, family=FAT, weight="900"))


scene("Famous Potatoes", path("M18 72C34 46 70 42 84 58C94 74 76 98 56 116C40 128 16 124 12 106C10 94 12 82 18 72Z", "#a8855a", stroke="#6a4a2a", sw=1) + "".join(oval(x, y, 2.4, 1.6, "#6a4a2a") for x, y in ((30, 104), (44, 112), (22, 94), (60, 104), (38, 92))) + path("M34 58C48 46 74 44 82 60C84 74 70 86 56 88C40 88 26 74 34 58Z", "#f4ead0") + path("M44 60L64 56L68 72L48 76Z", "#f2d83a", stroke="#c8a81c", sw=.8), "T", 96, 276, T("Potatoes", 19, WHITE, 86, x=153, y=142, family=BRUSH, stroke=NAVY, sw=2), T("World", 22, WHITE, 70, x=60, y=32, family=BRUSH, rotate=-8) + T("Famous", 22, WHITE, 82, x=248, y=32, family=BRUSH, rotate=-8), hd=dict(x=152))


def fire(k):
    man = path("M4 60C2 44 8 34 20 32C34 32 42 42 42 58L46 74H0Z", NAVY) + path("M6 46L40 44L41 50L6 52ZM2 64H44V70H2Z", "#f2e02a") + path("M6 30C6 14 14 8 22 8C32 8 40 16 40 28L46 32L2 34Z", "#f2e02a", stroke=NAVY, sw=1.6) + path("M20 8L24 28M12 14L16 30M32 12L32 28", "none", stroke=NAVY, sw=1.4)
    fl = "".join(path(f"M0 {y}C30 {y - 10} 60 {y + 6} {w} {y - 4}C70 {y + 10} 40 {y + 4} 0 {y + 9}Z", c) for y, w, c in ((12, 70, "#f2e02a"), (22, 100, "#e8302a"), (30, 92, "#f2e02a"), (40, 104, "#c8202a"), (48, 60, "#f2e02a")))
    return fl + path("M0 60L30 92L0 84Z", "#4a8ad0") + g(man, 14, 72, .8) + g(man, 48, 66, .84) + path("M60 116L96 108L98 114L62 124Z", INK)


scene("Fire Fighters", fire, "X", 96, 280, foot("FIRE FIGHTERS", 134, y=141.6, size=14.4))
scene("4-H", fit("motifs.clover", 44, 76, h=66, c="#0f7a3c", letter="H"), "4H", 94, 280, foot("To Make the Best Better", 148, x=148, size=12, family=SANS, fill="#d8f0dc", style="italic", stroke="#0f7a3c", sw=1.6), tail=False, n=4)
scene("Idaho Aviation", put(plane("#f2e02a", "#6a5a14"), PLANE, 50, 74, w=80), "I", 102, 262, foot("A PILOT'S PARADISE", 154, x=148, size=13, weight="900"), T("Fly", 20, WHITE, 34, x=78, y=33, family=BRUSH, rotate=-8))


def biker(k):
    wheel = lambda x, y: circle(x, y, 15, "none", stroke=INK, sw=3) + "".join(path(f"M{x} {y}L{x + 14 * ins.math.cos(a / 4 * ins.math.pi):.1f} {y + 14 * ins.math.sin(a / 4 * ins.math.pi):.1f}", "none", stroke="#6a6a70", sw=.6) for a in range(8))
    return path("M0 112L40 122L72 150H0Z", "#a89a5a") + wheel(20, 100) + wheel(62, 112) + path("M20 100L36 84L54 90L62 112M36 84L42 106L54 90M20 100L42 106M32 78L40 80M52 90L56 78L62 80", "none", stroke="#b8a0a8", sw=2.6) + path("M34 80C30 68 36 58 46 54L56 58L60 72L66 78L62 82L54 74L50 66L44 76L50 88L46 104H40L42 90Z", "#a8c83a") + path("M34 80L44 76L50 88L46 104H40L42 92Z", "#2b2b30") + path("M34 60C28 58 28 46 36 44L46 48L44 58Z", "#2b2b30") + circle(54, 48, 6, "#d8a47a") + path("M46 48C46 38 62 38 62 47Z", "#2a5ab0")


scene("Idaho Mountain Biking", biker, "F", 92, 270, foot("PRESERVE OUR TRAILS", 142, x=149, size=12, family="'Optima','Gill Sans',sans-serif"), T("Biking", 14, WHITE, 42, x=228, y=29, family=BRUSH, rotate=8))
scene("Idaho Rangeland", path("M0 124C14 116 40 122 50 134L56 150H0Z", "#6a4a34") + g(rider("#5a6a80", "#d8b88a", "#b8843a"), 2, 30, 1.24), "B", 96, 280, T("ON THE RANGE", 16, WHITE, 124, x=150, y=142, family=OLDSERIF, stroke=NAVY, sw=1.4))


def guide_woman(k):
    return path("M18 26C24 12 44 12 46 28C48 38 44 46 40 50L70 48L92 42L94 46L72 58L50 64L54 90L56 150H12L16 100L6 80C2 64 12 54 22 50C16 42 14 34 18 26Z", WHITE, stroke=INK, sw=1.4) + path("M18 26C24 10 46 12 46 28L38 26C32 34 32 46 36 70L30 74C26 58 22 50 18 44C14 38 16 32 18 26Z", INK) + path("M36 28C44 28 46 32 45 38C44 44 40 48 36 46C34 40 34 34 36 28Z", "#c88a5a") + path("M84 42L94 38L96 44L88 48Z", "#c88a5a") + path("M8 68L22 60M50 60L74 52M14 98H54M12 104H54", "none", stroke="#c8303a", sw=2.4) + "".join(path(f"M{x} 112V146", "none", stroke="#8a6a4a", sw=1) for x in range(18, 54, 6)) + "".join(path(f"M{x} 60L{x + 1} 72", "none", stroke="#8a6a4a", sw=1) for x in range(54, 80, 5))


scene("Lewis & Clark", guide_woman, "L", 96, 270, foot("1803 LEWIS & CLARK 1806", 154, x=151, size=12, family=OLDSERIF, weight="500"), T("Discover", 15, WHITE, 52, x=78, y=29, family=OLDSERIF, style="italic", rotate=-8))


def memorial(k):
    return g(star(0, 0, 38, "#c88a4a", stroke="#5a3414", sw=2.4, points=5) + "".join(circle(38 * ins.math.sin(a * 2 * ins.math.pi / 5), -38 * ins.math.cos(a * 2 * ins.math.pi / 5), 3.4, "#c88a4a", stroke="#5a3414", sw=1.4) for a in range(5)) + circle(0, 1, 18, "#c8d0dc", stroke="#5a3414", sw=1.4) + circle(0, 1, 11, "#8aa0c0") + ins.arc_text("PEACE OFFICERS", 12, 0, 5, INK, span=190, family=SANS, cy=1) + ins.arc_text("MEMORIAL", 15, 180, 5, INK, span=110, family=SANS, inside=True, cy=1) + path("M-4 26C-6 10 2 -6 12 -16L22 -24L20 -14L26 -10L18 -4C20 8 12 20 0 26L-14 32Z", "#1c1c22") + path("M12 -16L22 -24L26 -18L20 -14Z", WHITE), 48, 78, 1)


scene("Peace Officer Memorial", memorial, "J", 97, 275, foot("Honoring our Peace Officers", 154, x=148, size=12, family=OLDSERIF))
scene("Pet Friendly", put(pup("#e0a850", "#a8702a", "#f0cc8a", "down"), PUP, 37, 72, h=112) + put(puss("#1c1c20", "#1c1c20", WHITE, "#d8c04a"), PUSS, 22, 126, h=56), "PF", 98, 276, T("PET FRIENDLY", 13.6, WHITE, 122, x=149, y=141, weight="800") + heart(76, 136, 12, WHITE) + heart(224, 136, 12, WHITE), tail=False, n=4, hd=dict(x=152))


def radio_mast(k):
    return path("M48 48L36 120M48 48L60 120M48 48V120M45 66L52 78M51 66L44 78M43 78L54 92M53 78L41 92M41 92L57 106M55 92L39 106M39 106L60 120M57 106L36 120", "none", stroke="#4a4e58", sw=1.4) + circle(48, 46, 3.4, "#a8b0bc") + "".join(path(d, "none", stroke=c, sw=1.4) for d, c in (("M42 42L32 36L36 32L20 22", WHITE), ("M54 42L64 36L60 32L78 22", WHITE), ("M42 48L30 48L32 52L14 54", "#d8303a"), ("M54 48L66 48L64 52L84 54", "#d8303a"))) + "".join(rect(x, y, w, 2.6, NAVY) for x, y, w in ((8, 74, 8), (18, 74, 8), (28, 74, 3), (60, 74, 3), (66, 74, 8), (78, 74, 3), (84, 74, 8), (8, 84, 3), (14, 84, 8), (70, 84, 3))) + T("AMATEUR RADIO", 11, "#3a3e48", 82, x=49, y=124, weight="900", style="italic", stroke=WHITE, sw=2)


@idaho("Radio Amateur")
def radio(k):
    scenic(k)
    k.add(IDAHO(), radio_mast(k))
    k.over(num(k, "000000", 103, 282), foot("EMERGENCY COMMUNICATION", 164, x=149, size=10.6, style="italic"))


scene("Sawtooth", circle(52, 32, 26, "#fbfbfd") + path("M0 96L20 66L34 50L44 34L56 40L66 34L78 60L88 74L96 110L104 150H0Z", "#5a4a7a") + path("M12 78C8 92 10 106 16 114L14 144H24L30 118L36 122L58 120L60 146H70L72 116C78 112 82 106 84 100L82 114L88 104L96 98C102 92 100 82 96 76L92 66C84 62 78 62 72 60C64 50 54 50 46 58C32 56 18 62 12 78Z", WHITE, stroke="#8a7aa8", sw=1.2) + path("M16 114C24 112 28 116 30 118M36 122C34 114 40 106 38 98M58 120C52 112 58 104 54 96M72 116C68 108 72 100 68 92M24 92C26 86 32 84 34 78", "none", stroke="#b8acc8", sw=1.2) + path("M84 64C84 54 80 48 74 44C84 46 90 54 90 65ZM91 66C92 58 90 50 86 46C94 50 98 58 95 68Z", INK) + path("M82 66L72 66L80 72Z", WHITE, stroke="#8a7aa8", sw=1) + circle(90, 76, 1.8, INK) + circle(98, 90, 1.6, INK), "Z", 104, 282, foot("Sawtooth National Recreation Area", 144, x=151, size=10.6, family=CON))


def wilderness(k):
    k.defs.append(f'<clipPath id="{k.id("p")}">{rect(16, 38, 76, 76, WHITE)}</clipPath>')
    return f'<g clip-path="url(#{k.id("p")})">' + rect(16, 38, 76, 76, "#d88a34") + path("M16 74L50 58L92 80V114H16Z", "#b8662a") + path("M60 114C80 100 56 88 78 74L82 74C66 88 92 98 74 114Z", "#fbf0dc") + conifer(36, 112, 74, "#2a1c14") + "</g>" + rect(16, 38, 76, 76, "none", stroke="#2a1c14", sw=2) + path("M66 50C70 44 76 46 78 50L88 44L84 54L76 58L68 56Z", "#8a5a34") + T("FRANK CHURCH", 7.4, WHITE, 68, x=50, y=25, family=OLDSERIF, weight="500") + T("RIVER OF NO RETURN", 6.4, WHITE, 70, x=50, y=32.4, family=OLDSERIF, weight="500") + T("SELWAY", 8, WHITE, 44, x=249, y=25, family=OLDSERIF, weight="500") + T("BITTERROOT", 6.6, WHITE, 46, x=249, y=32.6, family=OLDSERIF, weight="500")


scene("Selway Bitterroot", wilderness, "G", 95, 283, foot("WILDERNESS", 126, x=149, y=142, size=16, family=OLDSERIF))


def sled(k):
    return path("M14 100L50 84L60 72L84 78L100 92L88 98L74 96L40 114H10Z", "#c8202c", stroke=INK, sw=1.4) + path("M60 72L72 60L80 62L78 78Z", "#a8c0d4", stroke=INK, sw=1) + path("M8 112H52L60 120H14Z", INK) + path("M76 98L96 104L112 92L118 96L98 110L70 106Z", INK) + path("M30 88C24 76 24 60 36 54L52 58L64 74L60 80L46 72L48 86L56 96L46 104L34 94Z", "#4a4e58", stroke=INK, sw=1) + circle(40, 42, 11, "#c8202c", stroke=INK, sw=1) + path("M42 38L51 40L50 46L42 45Z", "#1c1c24") + blooms(70, 4, 112, 70, 144, (WHITE, "#8ab4e0", "#dfeaf6"), 3, (1, 3))


scene("Snowmobile", sled, "N", 128, 281, foot("WORLD'S BEST TRAILS", 150, x=153, size=12, style="italic"), T("famous", 14, WHITE, 52, x=66, y=28, family=SI, style="italic") + T("potatoes", 14, WHITE, 58, x=238, y=28, family=SI, style="italic"), n=4, hd=dict(x=152))
scene("Snowskier", path("M0 56C20 80 50 116 98 142V150H0Z", "#fbfbfd") + blooms(30, 0, 50, 90, 130, (NAVY,), 5, (.5, 1.4)) + put(skier("#b85a4a", NAVY, NAVY, NAVY), SKIER, 54, 78, w=84), "K", 95, 281, foot("WINTER WONDERLAND", 114, x=164, size=11, style="italic"), T("Ski", 21, WHITE, 32, x=88, y=30, family=BRUSH, weight="800", stroke=INK, sw=1), hd=dict(x=164))


@idaho("White and Black")
def white_black(k):
    k.face = "#fefefe"
    k.add(rect(5, 5, 290, 140, "none", rx=6, stroke=INK, sw=3), T("IDAHO", 28, "#2a2a2e", 108, x=150, y=35, family=OLDSERIF, weight="400"))
    k.over(num(k, k.number(7), 20, 282, 45, 78, 11, "#1f1f22"))


def raft(k):
    return path("M0 40H70L98 60V128L84 150H0Z", "#fbfbfd") + path("M6 74C20 60 70 56 92 66C94 80 80 88 60 86C40 92 14 92 6 74Z", "#f2c81c", stroke=INK, sw=1.6) + "".join(circle(x, y, 5, c, stroke=INK, sw=1) + path(f"M{x - 7} {y + 16}C{x - 6} {y + 4} {x + 6} {y + 4} {x + 7} {y + 16}Z", d, stroke=INK, sw=1) for x, y, c, d in ((24, 50, "#8ab0e0", "#4a7ac0"), (42, 46, "#f2c81c", "#4a7ac0"), (60, 48, "#8ab0e0", "#c8304a"), (74, 54, "#8ab0e0", "#4a7ac0"))) + path("M8 50L20 70M88 54L74 72", "none", stroke=INK, sw=1.6) + path("M36 108C56 100 84 108 96 118C84 126 54 126 36 108Z", "#a82438", stroke=INK, sw=1.4) + circle(62, 96, 5, "#d8303a", stroke=INK, sw=1) + path("M55 112C54 102 70 102 70 112ZM46 118L80 98", "#f2c81c", stroke=INK, sw=1.6) + path("M0 92C20 100 30 92 40 104M4 112C24 106 30 130 50 124C60 136 80 126 96 134", "none", stroke="#2a4a9a", sw=1.8)


scene("Whitewater Rafting", raft, "U", 96, 280, T("Wild Rivers", 17, WHITE, 112, x=167, y=142, family=ROUND, stroke=NAVY, sw=2), T("Scenic", 20, WHITE, 62, x=64, y=33, family=BRUSH, rotate=-7, weight="400"), hd=dict(x=154))


@idaho("Youth")
def youth(k):
    scenic(k, box=False)
    c = "#2f3138"
    k.add(rect(0, 117, 300, 33, NAVY), rect(247, 117, 43, 22, WHITE), IDAHO(x=152), g(star(0, 0, 42, "#c9cbd0", points=5, stroke="#9a9ca4", sw=1) + "".join(circle(40 * ins.math.sin(a * 2 * ins.math.pi / 5), -40 * ins.math.cos(a * 2 * ins.math.pi / 5), 3.6, "#c9cbd0", stroke="#9a9ca4", sw=1) for a in range(5)), 48, 74), ins.arc_text("EMPOWER YOUTH", 34, 0, 8, WHITE, span=88, family=SANS, cx=48, cy=52))
    k.add(path("M12 118C8 106 12 96 18 90C12 84 12 78 14 74L8 73C14 66 28 66 34 74L30 76C30 84 28 88 24 90C32 94 34 100 40 104L38 108L28 104L32 118ZM42 118L44 100C40 94 40 86 44 82C40 76 44 68 50 70C56 72 56 78 52 82C56 88 56 94 54 100L54 118ZM58 118L56 104L60 92C56 86 58 78 64 78C70 80 70 86 66 90L72 106L68 118Z", c))
    k.over(num(k, k.number(5) + "Y", 107, 280), T("SHERIFF'S YOUTH FOUNDATION", 12.6, WHITE, 162, x=148, y=138, family=CON, style="italic"))


# -------------------------------------------------------------------- wildlife

def wild(k, face, hd="#17171a"):
    k.face = k.lin(face)
    return T("IDAHO", 24, hd, 100, x=149, y=26, family=OLDSERIF, weight="500", stroke="#f4f0e8", sw=1) + rect(249, 119, 40, 23, WHITE) + T("Wildlife", 19, hd, 80, x=149, y=142, family=OLDSERIF, stroke="#f4f0e8", sw=1.4)


@idaho("Bluebird")
def bluebird(k):
    top = wild(k, [(0, "#a89ac4"), (.4, "#d8d0e4"), (1, "#a8a8d0")])
    b = path("M36 92C32 76 36 62 48 56C54 46 66 44 74 52L84 54L76 60C76 74 64 86 50 90L30 106L14 112L22 98Z", "#4a9ae0", stroke="#1f4a7a", sw=1) + path("M44 66C30 58 14 40 12 20C24 34 32 40 40 44C38 32 40 24 46 18C46 34 56 46 58 60Z", "#3a8ad8", stroke="#1f4a7a", sw=1) + path("M18 28L42 60M26 36L46 60M44 28L52 58", "none", stroke="#1f5a9a", sw=1) + circle(70, 54, 1.8, INK) + path("M56 74C62 70 70 68 74 62C74 74 64 84 54 88Z", "#c8e0f4")
    k.add(peaks(0, 300, 120, 90, 10, 6, "#8f96c8", "#dfe0f0"), path("M0 116C80 108 200 120 300 112V150H0Z", "#7a86b8"), path("M0 122C20 112 36 124 60 122C90 118 110 130 130 128", "none", stroke="#5a4a3a", sw=3.4), "".join(path(f"M{x} {y}" + "".join(f"m0 0l{dx} {dy}m{-dx} {-dy}" for dx, dy in ((-14, -6), (-10, 10), (0, 14), (12, 8), (14, -4), (6, -12), (-6, -12))), "none", stroke="#4a6a34", sw=2) for x, y in ((130, 134), (158, 138), (186, 136), (112, 140), (8, 100), (10, 60))), path("M44 104V116M52 100V118", "none", stroke="#4a3a2a", sw=1.4), b, top)
    k.over(num(k, k.number(6), 96, 280, 46, 56))


@idaho("Elk")
def elk(k):
    top = wild(k, [(0, "#a8c4dc"), (.35, "#f0dcae"), (.7, "#d8a85a"), (1, "#b8863a")])
    k.add(peaks(0, 300, 86, 64, 12, 6, "#d8b884"), meadow(0, 300, 132, "#a8722a", 3, 22, 220, 1), meadow(60, 300, 100, "#e8c884", 5, 14, 120, 1), put(bull("#6a4022", "#8a5a30", "#3a2416", "#3a2214"), (4, -4, 94, 104), 42, 84, h=124), top)
    k.over(num(k, k.number(5) + "E", 96, 276, 46, 56))


@idaho("Trout")
def trout(k):
    top = wild(k, [(0, "#6ac4dc"), (.4, "#b8e4ec"), (1, "#3aa8b8")])
    fish = put(sh.trout("#a87a3a", "#e0693a", "#2f2010"), (0, 0, 280, 72), 48, 92, w=134, rotate=62)
    k.add(blooms(150, 0, 90, 110, 150, (WHITE, "#8ad8e4", "#2a94a8"), 3, (1, 4)), path("M180 112C220 100 260 104 300 98V120H180Z", "#5a9a5a", .7), "".join(g(path("M0 4L8 0L16 4L8 6ZM8 0L4 -8M8 0L14 -8M8 6L8 12", "#5a6a4a", stroke="#3a4a34", sw=1), x, y, s) for x, y, s in ((10, 14, .8), (62, 24, .7), (72, 12, .6), (208, 120, 1.6))), fish, blooms(50, 0, 126, 110, 150, (WHITE, "#c8f0f4"), 8, (1.4, 4)), top)
    k.over(num(k, k.number(5) + "D", 96, 280, 46, 56))


# -------------------------------------------------------------------- colleges

def school(design, art, x0, x1, name, w, family=SLAB, size=11.6, **kw):
    scene(design, art, "S", x0, x1, foot(name, w, x=149, size=size, family=family, **kw) if name else "", T("Famous", 14, WHITE, 52, x=59, y=29, family=BRUSH) + T("Potatoes", 14, WHITE, 60, x=240, y=29, family=BRUSH), hd=dict(x=151))


W = varsity.word
school("Boise State University", W("B", 28, 47, 54, 54, "#1f5ab8", "#e8602a", ew=3.4, skew=-10, s=13), 107, 285, "BOISE STATE UNIVERSITY", 160, family="'Gill Sans','Optima',sans-serif")
school("BYU-Idaho", T("BYU", 31, "#2f4a9a", 76, x=66, y=72, family=FAT, weight="900") + rect(28, 77, 76, 1.8, "#2f4a9a") + T("IDAHO", 24, "#2f4a9a", 76, x=66, y=101, family=MY, weight="400"), 108, 284, "", 0)
school("College of Eastern Idaho", circle(70, 58, 13, "#f2b04a") + "".join(path(f"M{x} 98L{x + 22} {y}L{x + 44} 98Z", "#1f6ab0", stroke=WHITE, sw=1.4) for x, y in ((42, 62), (28, 72), (14, 84))) + T("College of Eastern Idaho", 7.6, "#1f5a9a", 84, x=50, y=107), 106, 284, "COLLEGE OF EASTERN IDAHO", 138, family=CON, size=12)
school("College of Idaho", T("C", 74, "#8a4a68", 46, x=42, y=88, family=OLDSERIF, weight="400") + T("I", 70, "#8a4a68", 26, x=52, y=114, family=OLDSERIF, weight="400", stroke=WHITE, sw=1.6), 106, 284, "THE COLLEGE OF IDAHO", 136, family=OLDSERIF, size=12)
school("College of Southern Idaho", path("M24 80C22 66 34 56 46 56C62 54 76 64 76 80L70 96L62 104L66 118H34L38 104L28 96Z", "#1c1c20", stroke="#a8864a", sw=1.6) + path("M36 60C32 46 40 38 50 38C60 38 66 46 64 56L54 62Z", "#f0e4c4", stroke="#5a4420", sw=1) + path("M50 48L42 58L54 58Z", "#e0b03a") + circle(56, 48, 1.8, INK) + T("CSI", 15, "#d8b46a", 26, x=50, y=88, family=SLAB, weight="900", stroke=WHITE, sw=.8) + path("M34 118L26 128L36 124L42 130L50 122L58 130L64 124L74 128L66 116Z", "#c8a04a"), 107, 284, "College of Southern Idaho", 132, family=OLDSERIF, size=12.6)
school("College of Western Idaho", T("CWI", 40, "#136a5a", 90, x=54, y=91, family=FAT, weight="900") + path("M56 91C70 88 78 84 84 78L82 94H48Z", "#4ab84a", .9), 108, 284, "COLLEGE OF WESTERN IDAHO", 158, family="'Gill Sans','Optima',sans-serif")
school("Idaho State University", W("I", 28, 38, 42, 82, "#f08a2a", INK, ew=2.6, s=15) + T("S", 56, "#f08a2a", 50, x=49, y=98, family=SLAB, weight="900", stroke=INK, sw=4.4), 106, 284, "IDAHO STATE UNIVERSITY", 108, family=CON, size=12.4)
school("Lewis-Clark State College", W("C", 38, 60, 44, 54, "#24426a", WHITE, ew=3, s=13) + W("L", 18, 36, 38, 56, "#24426a", WHITE, ew=3, s=13), 106, 284, "LEWIS-CLARK STATE COLLEGE", 150, family=CON, size=12.4)
school("North Idaho College", path("M12 104L42 54L58 78L64 70L82 104Z", WHITE, stroke="#c8303a", sw=2.4) + "".join(conifer(x, 100, h, "#c8303a") for x, h in ((34, 22), (44, 32), (54, 24))) + T("N", 14, "#c8303a", 10, x=66, y=64) + T("I", 14, "#c8303a", x=74, y=78) + T("C", 14, "#c8303a", 10, x=82, y=94), 107, 285, "NORTH IDAHO COLLEGE", 140, family="'Gill Sans','Optima',sans-serif")
school("Northwest Nazarene University", W("N", 12, 48, 38, 42, "#d0303a", s=9) + W("N", 56, 48, 38, 42, "#d0303a", s=9) + path("M34 92C36 112 70 112 72 92H63C60 101 46 101 43 92Z", "#d0303a"), 107, 284, "NORTHWEST NAZARENE UNIVERSITY", 156, family=CON, size=12.4)
school("University of Idaho", W("I", 32, 40, 36, 74, "#f2c02a", INK, ew=2, s=14) + T("Vandals", 22, INK, 60, x=48, y=84, family=BRUSH, rotate=-6, stroke=WHITE, sw=2.4) + path("M22 92C40 86 60 86 78 82", "none", stroke=INK, sw=1.6), 106, 284, "UNIVERSITY OF IDAHO", 138, family="'Gill Sans','Optima',sans-serif")

# -------------------------------------------------------------------- service

@idaho("Support Our Troops")
def troops(k):
    scenic(k)
    k.defs.append(f'<clipPath id="{k.id("w")}"><path d="M0 0H54C62 40 84 80 98 118H0Z"/></clipPath>')
    b = "#2a6ab0"
    k.add(IDAHO(x=151), f'<g clip-path="url(#{k.id("w")})">' + rect(0, 0, 100, 60, "#2a4a94") + "".join(star(x, y, 6, "#c8dcf4") for x, y in ((10, 14), (30, 10), (46, 22), (18, 34), (38, 42), (8, 52), (54, 48), (62, 34))) + rect(0, 60, 100, 60, WHITE) + path("M0 78C30 70 60 86 100 78V94C60 100 30 86 0 94ZM0 108C30 100 60 114 100 106V120H0Z", "#d8303a") + "</g>", path("M14 118C16 100 22 92 32 90C26 84 26 76 28 72L22 72C24 60 34 56 42 58C52 60 56 68 54 76L50 78C50 86 46 90 44 92C52 94 56 100 56 104C58 98 62 96 64 96C60 88 64 84 70 84C78 84 80 92 76 98C82 100 84 108 84 118Z", b, stroke=WHITE, sw=1), T("SupportOurTroops.Org", 5.4, WHITE, 44, x=54, y=128))
    k.over(num(k, k.number(5) + "S", 103, 283), T("Support Our Troops!", 13, WHITE, 94, x=151, y=140, family=BRUSH, weight="400"))


@idaho("USS Idaho")
def uss(k):
    k.face = k.lin([(0, MAROON), (.2, MAROON), (.27, "#a04a58"), (.36, WHITE), (.6, WHITE), (1, "#c8d4ec")])
    k.add("".join(path(f"M{(i * 41) % 300} {82 + (i * 13) % 34}q8 -3 16 0", "none", stroke="#8a9ac8", sw=.8) for i in range(70)), rect(0, 117, 300, 33, NAVY), "".join(star(x, y, 4.4, "#d8a860") for x, y in ((28, 62), (41, 57), (55, 55), (69, 57), (82, 62))))
    k.add(path("M6 78C30 74 60 84 90 100L86 104C50 98 20 90 6 82Z", "#2a3048"), path("M48 84V68H60L62 90ZM52 68V56H54V68ZM56 68V60H57.4V68Z", "#2a3048"), IDAHO(x=162), T("USS", 21, WHITE, 40, x=78, y=33, family=BRUSH, weight="400"))
    k.over(num(k, k.number(6), 95, 276, 50, 56), T("SSN 799", 8, WHITE, 40, x=30, y=138, family=SLAB, weight="900"), fit("mascots.anchor", 74, 135, h=15, c=WHITE, white=NAVY), fit("mascots.anchor", 220, 135, h=15, c=WHITE, white=NAVY), T("THE", 9, WHITE, 18, x=96, y=138), T("Gem", 17, WHITE, 28, x=122, y=140, family=BRUSH), T("OF THE FLEET", 9, WHITE, 64, x=173, y=138))


def lettered(design, letters, x0, x1, name, w=None, art="", n=3, tail=False, scenic_word=True):
    @idaho(design)
    def fn(k):
        scenic(k)
        k.add(IDAHO(x=152), T("Scenic", 22, WHITE, 66, x=68, y=36, family=BRUSH, rotate=-7, weight="400") if scenic_word else "", art)
        k.over(num(k, k.number(n) + letters if tail else f"{letters} {k.number(n)}", x0, x1), foot(name, w, size=12, x=149, style="italic"))
    return fn


for who, a in (("Air Force", "USAF"), ("Army", "ARMY"), ("Coast Guard", "USCG"), ("Marine Corps", "USMC"), ("Navy", "NAVY")):
    lettered(f"{who} Reserve", a, 34, 262, "RESERVIST", 78)
lettered("Disabled Veteran", "DV", 54, 250, "DISABLED VETERAN", 128, n=4)
lettered("Former Prisoner of War", "W", 150, 281, "VIETNAM", 76, T("FORMER", 14, INK, 74, x=74, y=57, family=OLDSERIF) + T("PRISONER", 20, INK, 124, x=78, y=74, family=OLDSERIF, weight="800") + T("OF WAR", 20, INK, 98, x=76, y=93, family=OLDSERIF, weight="800"), tail=True)
lettered("Pearl Harbor", "P", 156, 280, "DECEMBER 7, 1941", 126, T("PEARL HARBOR", 14, INK, 128, x=78, y=66, family=OLDSERIF) + T("SURVIVOR", 21, INK, 126, x=78, y=85, family=OLDSERIF, weight="800"), tail=True)


@idaho("Gold Star")
def gold_star(k):
    scenic(k)
    k.defs.append(f'<clipPath id="{k.id("st")}"><path d="M20 18H32V34L36 46L46 58L44 70L52 72L58 84L66 86L78 84V114H18V84L22 70L18 58L20 50Z"/></clipPath>')
    k.add(IDAHO(x=152), f'<g clip-path="url(#{k.id("st")})">' + rect(10, 10, 80, 110, WHITE) + rect(10, 10, 80, 66, "#3a5ab0") + "".join(star(x, y, 5, WHITE) for x, y in ((26, 28), (28, 44), (24, 58), (38, 60), (30, 70))) + "".join(rect(10, y, 80, 7, "#d83a3a") for y in (80, 94, 108)) + "</g>", star(50, 77, 33, "#f2d42a", stroke="#c8a01c", sw=1.4), path("M50 77L50 44M50 77L81 67M50 77L69 104M50 77L31 104M50 77L19 67", "none", stroke="#d8b41c", sw=1.4))
    k.over(num(k, "GS" + k.number(4), 90, 276), foot("GOLD STAR FAMILY", 146, x=148, size=12, style="italic"))


@idaho("Medal of Honor")
def honor(k):
    k.face = "#fefefe"
    k.add(rect(0, 0, 300, 34, "#d42430"), IDAHO(), rect(0, 119, 300, 31, "#17164a"), rect(249, 124, 37, 19, WHITE), "".join(star(x, y, 7.4, WHITE) for x, y in ((92, 128), (116, 128), (140, 128), (164, 128), (188, 128), (212, 128), (78, 139), (102, 139), (126, 139), (150, 139), (174, 139), (198, 139), (224, 139))))
    k.add(T("CONGRESSIONAL", 13, INK, 130, x=74, y=54, family=OLDSERIF), rect(8, 57, 132, 2, "#d42430"), T("MEDAL", 25, INK, 104, x=64, y=80, family=OLDSERIF, weight="800"), T("OF", 14, INK, 20, x=130, y=72, family=OLDSERIF), rect(118, 74, 22, 1.6, "#d42430"), T("HONOR", 27, INK, 112, x=66, y=104, family=OLDSERIF, weight="800"))
    k.over(num(k, "MH" + k.number(2), 147, 282, 45))


@idaho("National Guard")
def guard(k):
    k.face = "#fefefe"
    k.add(rect(0, 0, 300, 28, "#d42430"), IDAHO(y=26), rect(0, 116, 300, 34, "#1f5aa8"), rect(249, 122, 37, 19, WHITE), fit("insignia.minuteman", 42, 76, h=132, f=WHITE, k=INK, wood="#d8d8dc", fold="#5a5a60"))
    k.over(num(k, k.number(5) + "G", 78, 266, 47), foot("NATIONAL   GUARD", 160, x=150, y=139, size=14))


@idaho("Purple Heart")
def purple(k):
    p = "#7a3a94"
    k.face = "#fefefe"
    k.add(IDAHO(p, x=152), rect(0, 122, 300, 28, p), rect(249, 122, 37, 17, WHITE), path("M20 0H70C66 8 68 14 68 20C60 34 30 34 22 20C22 14 24 8 20 0Z", p), path("M42 28L40 40H50L48 28Z", "#c8a84a"), path("M36 38H54V46C54 50 48 54 45 54C42 54 36 50 36 46Z", WHITE, stroke="#c8303a", sw=1), rect(36, 38, 18, 4, "#3a5ab0"), path("M45 118C20 100 8 86 10 68C12 52 34 48 45 60C56 48 78 52 80 68C82 86 70 100 45 118Z", "#e8c04a", stroke="#a8782a", sw=1.4), path("M45 110C24 94 14 84 16 69C18 56 36 54 45 67C54 54 72 56 74 69C76 84 66 94 45 110Z", p), path("M38 70C38 62 50 60 53 68L56 76L53 78L53 84L48 86L52 96H34C36 90 40 88 38 82C34 78 36 74 38 70Z", "#e8c04a"))
    k.over(num(k, k.number(5) + "H", 97, 284, 46, 54), T("COMBAT WOUNDED", 11.4, "#d42430", 128, x=150, y=117, family=OLDSERIF, style="italic"), foot("PURPLE   HEART", 150, x=149, y=140, size=14.6, style="italic"))


def veteran(design, art, initials, ink, legend, style="italic", w=None):
    @idaho(design)
    def fn(k):
        k.face = "#fdfdfd"
        k.add(rect(0, 0, 300, 21, MAROON), rect(0, 21, 300, 2.6, NAVY), rect(0, 119, 300, 19, NAVY), rect(0, 139.4, 300, 10.6, WHITE), rect(0, 138, 300, 3, MAROON), rect(250, 117, 43, 26, "#fdfdfd"), T("IDAHO", 19, WHITE, 146, x=150, y=18, family=FAT, weight="800"), art, T(initials, 13, ink, 58 if len(initials) > 4 else 52, x=42, y=116, family=FAT, weight="900") if initials else "")
        k.over(num(k, k.number(5) + "V", 89, 276, 45, 57), foot(legend, w, x=149, y=133.4, size=12, style=style))
    return fn


seal = lambda s: ins.seal(s, 41, 66, 35)
delta = path("M42 32L62 88L42 72L22 88Z", "#b8bcc6", stroke=INK, sw=1.4) + path("M42 32L42 72L22 88Z", "#5a5e6a") + star(42, 66, 6, WHITE, points=4) + T("UNITED STATES", 4.4, INK, 50, x=42, y=98) + T("SPACE FORCE", 8.6, INK, 72, x=42, y=107, weight="600")
veteran("Air Force Veteran", seal("air"), "U.S.A.F.", "#23307a", "VIETNAM VETERAN", w=136)
veteran("Army Veteran", ins.seal("army_mark", 41, 66, 35), "ARMY", "#1f5a34", "AFGHANISTAN/IRAQ", w=136)
veteran("Coast Guard Veteran", seal("coast"), "U.S.C.G.", "#2a86c0", "PERSIAN GULF VETERAN", w=164)
veteran("Marine Corps Veteran", seal("marine"), "U.S.M.C.", "#23307a", "VETERAN", None, 122)
veteran("Navy Veteran", seal("navy"), "NAVY", "#23307a", "KOREA VETERAN", w=122)
veteran("Space Force Veteran", delta, "", INK, "VETERAN", None, 122)
