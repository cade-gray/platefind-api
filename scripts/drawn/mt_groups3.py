"""Montana's sponsored plates, pages 5 and 6 of the state's list."""

import insignia as ins
import mascots
import shapes as sh
from fitted import fit
from kit import OLDSERIF, SANS, circle, ellipse, g, path, rect, star
from mt import BRUSH, CON, COPPER, FAT, H, HAND, MY, ROUND, SCRIPT, SLAB, T, WEST_, college, plate
from mt_groups1 import X, XD, XI
from northwest import BISON, BULL, COW, HORSE, HOWL, INK, RIDER, WHITE, WOLFACE, bison, blooms, border, bull, clouds, conifer, cow, flag, horse, howl, meadow, montana, peaks, put, rider, spires, stars, topo, wolf_face

# ------------------------------------------------------------------ page 5

twist = lambda x0, y0, x1, y1, rx: rect(x0, y0, x1 - x0, y1 - y0, "none", rx=rx, stroke="#3a1c0e", sw=5.6) + rect(x0, y0, x1 - x0, y1 - y0, "none", rx=rx, stroke="#8a4a26", sw=4.2) + rect(x0, y0, x1 - x0, y1 - y0, "none", rx=rx, stroke="#d8a06a", sw=4).replace("<rect", '<rect stroke-dasharray="1.6 3.4"')
plate("Montana Cowboy Hall of Fame", [(0, "#5a9ae0"), (.5, "#b8d4f4"), (1, "#6aa4e4")], montana(12, 16, 210, 122, "#f4f4f0") + ellipse(260, 70, 30, 52, "#f0ddc4") + path("M260 17C282 17 291 44 291 70C291 98 280 123 260 123C240 123 229 98 229 70C229 44 240 17 260 17Z", "none", stroke="#8a4a26", sw=3.4) + put(mascots.bronc_rider("#4a2a1a"), (-6.3, 3, 86.3, 87), 260, 68, h=64) + twist(4, 4, 296, 146, 12), H("#3a6ab8", 200, 112, 34, 34, SLAB, "900", "#1f2a5a", 1.4), dict(fill="#2a1410", x0=18, x1=210, y=41, h=64), star(188, 41, 12, "#e02a3a") + T("Cowboy Hall of Fame", 16, "#4a2414", 142, x=166, y=134, family=OLDSERIF, weight="400"))


def cutting(k):
    h = g(path("M10 96C-10 60 -10 24 14 10L18 -4L26 6L34 -4L34 10C44 22 50 40 60 56C64 64 58 72 50 70C42 70 36 62 30 56C34 72 42 84 40 100Z", WHITE, stroke=INK, sw=1.6) + path("M14 10C-4 26 -6 60 8 96L-14 100C-18 60 -12 24 14 4ZM30 56C24 50 18 46 14 34C20 60 30 76 34 98L40 100C42 84 34 72 30 56Z", INK) + path("M34 10C40 22 46 36 56 52L48 50C42 40 36 30 32 18Z", INK) + circle(33, 26, 2.2, INK) + path("M20 16L48 46M26 40L50 36M48 46C52 60 44 78 26 84", "none", stroke=INK, sw=1.6), 28, 40, 1.05)
    return rect(2, 2, 296, 146, "none", rx=12, stroke="#4a4e52", sw=3) + border(12, 14, 276, 130, "#4a4e52", 3, top=(72, 230)) + h


plate("Montana Cutting Horse Association", [(0, WHITE), (1, "#f0f0f4")], cutting, H("#3a4650", 164, 152, 28, 38, MY, "400"), dict(fill="#1f2a33", x0=94, x1=276, y=46, h=64), low=False)

plate("Montana Environmental Information Center", [(0, "#a8c0d8"), (.4, "#c8bcd4"), (.7, "#7f9a3c"), (1, "#5a7a34")], path("M0 0H40C60 20 40 50 0 60Z", "#6f8f3a") + spires(0, 40, 60, 14, 34, "#3f5a2c", 9, 3) + path("M20 84L36 36L52 26L64 48L82 70L96 90Z", "#c8c8bc") + path("M52 26L64 48L82 70L60 64Z", "#9a9a92") + peaks(120, 300, 84, 12, 5, 7, "#8a8a98", "#e8e8ee", "#6a6a7a") + path("M0 80C100 70 200 84 300 72V150H0Z", "#7f9a3c") + spires(180, 300, 96, 10, 24, "#5a7a3c", 9, 3) + path("M70 150C90 120 180 114 300 126V150Z", "#a8c4d4") + ellipse(74, 142, 16, 7, "#a8a89c") + ellipse(120, 126, 12, 5, "#b8b8ac") + g(path("M0 90C-4 60 4 30 20 20C30 12 44 14 48 24L58 34C62 40 56 46 48 44C46 60 48 76 44 90Z", "#5a4632") + path("M20 20C16 12 24 8 28 14ZM8 60C14 40 26 34 38 40C36 60 34 76 36 90H6Z", "#7a6244") + circle(42, 27, 1.8, INK) + ellipse(58, 36, 3, 2.2, INK), 8, 58, 1.02), H("#1f4a4a", 156, 150, 31, 34, SLAB, "800"), X(88, 276, y=41, h=66), T("Last Best Place", 18, "#2f5a6a", 148, x=149, y=144, family=SLAB, weight="800"))


def family(k):
    bell = path("M0 60C6 50 8 30 8 14C10 2 40 2 42 14C42 30 44 50 50 60L54 66H-4Z", "#5a4a40", stroke="#2a201a", sw=1.4) + path("M26 4L30 24L24 38L30 60", "none", stroke="#1a1410", sw=1.4) + rect(-10, -10, 70, 12, "#4a3a30") + path("M-4 66H54M4 52H46M8 20H42", "none", stroke="#2a201a", sw=1) + ellipse(25, 70, 4, 6, "#4a3a30")
    return ins.wave(-20, 26, 340, 130, .16, 0, 1.1, "#b83a34", "#e8d4b0", "#24386f", .45) + rect(0, 0, 300, 150, k.lin([(0, "#2a2a3a", .5), (.4, "#e8b060", .3), (1, "#6a1a1a", .45)])) + g(bell, 216, 26, 1.25)


plate("Montana Family Institute", "#c8a878", family, H("#c8343a", 156, 150, 27, 32, SLAB, "800", WHITE, 2), X(54, 246, y=41, h=66), T("In God We Trust", 20, WHITE, 164, x=150, y=143, family=SLAB, weight="900", stroke="#4a1a1a", sw=1.6))

plate("Montana Farm Bureau Foundation", [(0, "#1f3a5a"), (.35, "#8a7a80"), (.65, "#f0c89a"), (1, "#f4e0c0")], stars(26, 0, 4, 300, 40, seed=9) + path("M0 116C100 100 200 122 300 94V150H0Z", "#e89a3a") + path("M0 126C100 112 200 130 300 116V150H0Z", "#f0b04a") + rect(0, 134, 300, 16, INK) + "".join(path(f"M{x} 138V116", "none", stroke=INK, sw=2) for x in (108, 152, 176, 214, 250, 292)) + path("M100 124H300", "none", stroke=INK, sw=.7) + put(rider(INK), RIDER, 130, 120, h=32) + put(cow(INK), COW, 80, 130, w=16) + put(cow(INK), COW, 62, 130, w=14) + g("".join(path("M0 0L-5 -24L5 -24Z", INK) if a == 0 else g(path("M0 0L-5 -24L5 -24Z", INK), rotate=a) for a in range(0, 360, 30)) + path("M0 0L-18 110H-14L0 30L14 110H18ZM-12 60H12M-14 84H14", INK, stroke=INK, sw=1.4) + path("M-26 2L-46 -6V14Z", INK), 36, 40, 1), H(WHITE, 148, 152, 32, 38, OLDSERIF, "700"), XD(80, 238, y=40, h=66, s=6), T("SUPPORTING MONTANA AGRICULTURE", 10.4, WHITE, 166, x=150, y=146, family=COPPER, weight="700"), low=True)


def ffa(k):
    k.defs.append(f'<clipPath id="{k.id("st")}">{montana(8, 6, 282, 136, WHITE)}</clipPath>')
    inside = rect(0, 0, 300, 150, k.lin([(0, "#e8702a"), (.5, "#c04a1c"), (1, "#5a2414")])) + peaks(0, 110, 60, 20, 5, 4, "#33302e") + path("M0 110C90 96 200 116 300 100V150H0Z", "#33302e") + path("M236 104V70C236 60 250 60 250 70V74H262V60H280V104Z", "#33302e")
    return f'<g clip-path="url(#{k.id("st")})">{inside}</g>' + montana(8, 6, 282, 136, "none", stroke=WHITE, sw=2.6) + rect(126, 120, 180, 30, "#37393b") + fit("badges.corn_seal", 33, 104, h=62, gold="#dcdcdc", dk="#37393b", ink="#37393b")


plate("Montana FFA Foundation", "#37393b", ffa, H("#37393b", 156, 152, 30, 32, SLAB, "800"), X(70, 262, y=36, h=66), T("GROWING LEADERS", 11.4, WHITE, 158, x=210, y=138, family=SLAB, weight="400"))

plate("Montana First Amendment Society", "#1c1614", lambda k: g(ins.wave(-60, -40, 420, 230, .14, .6, 1.0, "#7a1f24", "#d8c4a0", "#1f2c4a", .46), rotate=-6) + rect(0, 0, 300, 150, k.lin([(0, "#0a0808", .35), (.5, "#3a2a1a", 0), (1, "#0a0808", .55)])), H(), X(56, 240, y=39), T("We the People", 25, "#d8b84a", 124, x=151, y=141, family="'Lucida Blackletter','Old English Text MT','Apple Chancery',serif", stroke="#2a1a10", sw=1.6))

plate("Montana Food Bank Network", "#333638", rect(6, 6, 288, 138, "none", rx=9, stroke="#7a5a6a", sw=.6) + g(path("M12 100L8 74C2 56 2 36 14 26C10 14 14 8 20 8C26 2 40 2 46 8C54 8 56 16 52 26C66 36 66 56 60 74L56 100L58 112H40L36 96H30L26 112H8Z", "#3a6ad8") + path("M20 8C26 2 40 2 46 8C54 8 56 16 52 26C44 34 24 34 14 26C10 14 14 8 20 8Z", "#e8702a") + path("M14 26C24 34 44 34 52 26C60 32 64 42 62 54C50 46 20 46 4 54C2 42 6 32 14 26Z", "#d8452a") + path("M8 74C4 66 2 60 4 54C20 46 50 46 62 54L60 74C44 66 24 66 8 74Z", "#2a5ac8") + path("M12 100L8 74C24 66 44 66 60 74L56 100L58 112H40L36 96H30L26 112H8Z", "#c03a3a") + "".join(path(d, "none", stroke=c, sw=2) for d, c in (("M12 40L18 52", "#f2c04a"), ("M50 40L46 54", "#f2c04a"), ("M18 70L20 84", "#f0903a"), ("M48 70L46 86", "#8a4ab0"), ("M30 40V54", "#4ab0d8"))) + ellipse(33, 20, 7, 5, "#f2c890") + circle(25, 13, 1.7, INK) + circle(41, 13, 1.7, INK) + ellipse(33, 17, 3, 2, INK), 8, 13, 1.13) + path("M252 114L264 118V132L252 128ZM276 114L264 118V132L276 128Z", "#4a9a3a"), H(), X(90, 282, y=47, h=66), T("Stand Up Against Hunger", 11.4, WHITE, 126, x=170, y=137) + T("Montana", 6.4, WHITE, 24, x=281, y=121) + T("Food Bank", 6.4, WHITE, 24, x=281, y=127.4) + T("Network", 6.4, WHITE, 24, x=281, y=133.8))

plate("Montana Free Press", "#e6e3d8", path("M0 100C30 96 50 112 80 104C110 92 130 80 160 84C190 90 210 80 230 70C260 60 280 50 300 48", "none", stroke="#c8a86a", sw=1.2) + path("M0 104C30 100 50 116 80 108C110 96 130 84 160 88C190 94 210 84 230 74C260 64 280 54 300 52", "none", stroke="#c8a86a", sw=1.2) + circle(47, 79, 29, "#c0902a") + montana(24, 63, 48, 32, INK) + T("MT", 26, WHITE, 32, x=49, y=87, family=FAT, weight="900") + T("FREE", 11, "#c0902a", 18, x=88, y=20, family=CON) + T("PRESS", 11, "#c0902a", 22, x=219, y=20, family=CON), H(INK, 100, 152, 25, 32, FAT, "900"), dict(fill=INK, x0=90, x1=272, y=47, h=66), T("SUPPORT MTFP.ORG", 15, "#c0902a", 102, x=152, y=141, family=CON))

plate("Montana Grains Foundation", [(0, "#2f9ab0"), (.35, "#a8d4a8"), (.5, "#f2e08a"), (1, "#e8b03a")], meadow(60, 300, 148, "#c8882a", 4, 34, 200, 1.1) + rect(0, 76, 300, 74, "#e8b84a", opacity=.35) + "".join(g(fit("motifs.wheat", 0, 0, h=h, c=c), x, y, 1, rotate=r) for x, y, h, r, c in ((20, 70, 140, 8, "#d8962a"), (56, 66, 128, -6, "#e8b03a"), (2, 90, 120, -14, "#c8842a"), (40, 120, 110, 18, "#e0a434"), (78, 96, 90, 14, "#d8962a"))), H("#f4f4ec", 126, 150, 30, 34, MY, "700", "#6a3a2a", 3), XD(74, 266, y=39, h=66), T("Raising The World's Finest Grain", 16, "#f8ecd0", 186, x=150, y=133, family=CON, weight="600", stroke="#6a3a1c", sw=2.4), low=True)

plate("Montana Home and Private Schools", "#393b3e", put(bull("#393b3e", None, WHITE), BULL, 250, 78, h=104).replace('<path d="M8 52', f'<path stroke="{WHITE}" stroke-width="1.6" d="M8 52').replace('<path d="M56 68', f'<path stroke="{WHITE}" stroke-width="1.6" d="M56 68') + path("M232 68L262 64L254 88L236 84Z", WHITE) + "".join(rect(x, y, w, 7, "#393b3e", rx=2, stroke=WHITE, sw=1.4) for x, y, w in ((222, 128, 44), (216, 135, 56), (212, 142, 60))), H("#c8242c", 154, 150, 28, 32, OLDSERIF, "700"), X(20, 212, y=44, h=66))


def hope(k):
    head = lambda x, y, c, h: circle(x, y, 6, c) + path(f"M{x - 6.5} {y - 1}C{x - 6} {y - 9} {x + 6} {y - 9} {x + 6.5} {y - 1}C{x + 3} {y - 5} {x - 3} {y - 5} {x - 6.5} {y - 1}Z", h) + circle(x - 2, y, .8, INK) + circle(x + 2, y, .8, INK)
    bear = path("M22 92C18 66 28 56 42 56C58 56 68 66 64 92Z", "#8a8a5a") + circle(43, 48, 11, "#9a6a44") + ellipse(43, 52, 5, 4, "#e0c4a0") + circle(39, 46, 1.2, INK) + circle(47, 46, 1.2, INK) + ellipse(43, 50, 2, 1.4, INK) + path("M26 42H60C54 38 53 36 52 30H34C33 36 32 38 26 42Z", "#6a6a3c") + rect(33, 36, 20, 3, "#4a4a24")
    return bear + head(20, 74, "#f0c4a0", "#4a2a1c") + head(43, 74, "#f4d0b0", "#e8c84a") + head(66, 74, "#f0c4a0", "#8a4a24") + path("M10 92C12 80 28 78 32 86C36 78 50 78 54 86C58 78 74 80 76 92Z", "#d8342a") + rect(4, 90, 74, 11, INK) + T("MONTANA HOPE PROJECT", 7.6, WHITE, 70, x=41, y=98.6, weight="800") + ins.arc_text("“The Bears That Care”", 40, 180, 7, INK, span=108, inside=True, cx=41, cy=78) + peaks(0, 300, 146, 118, 15, 6, INK, "#f4f0dc") + rect(0, 137, 300, 13, INK) + path("M258 12H268V22H258Z", "none", stroke="#6a6a4a", sw=1.4) + path("M260 16L263 20L271 9", "none", stroke="#4a4a34", sw=2) + T("Kid", 9, "#9a9a7a", 16, x=279, y=18, rotate=12) + T("Approved!", 9, "#9a9a7a", 38, x=276, y=29, rotate=12)


plate("Montana Hope Project", [(0, "#f2ecc0"), (.6, "#fbf8e4"), (1, "#efe6b8")], hope, H("#9aa07a", 156, 150, 27, 34, SLAB, "900", "#5a5a3c", 1.4), dict(fill=INK, x0=84, x1=248, y=44, h=68, s=6), T("GRANTING WISHES TO MONTANA'S ILL CHILDREN", 7, INK, 166, x=151, y=36, family=OLDSERIF) + T("www.montanahope.org", 14, WHITE, 150, x=152, y=147))

plate("Montana Horse Sanctuary", [(0, "#e8584a"), (.4, "#f4a03a"), (.7, "#f8d86a"), (1, "#f2c83a")], blooms(40, 0, 0, 300, 70, ("#f07a4a", "#e84a5a", "#f8b84a"), 4, (8, 20)).replace("<circle", '<circle opacity=".35"') + circle(212, 116, 40, "#fbf08a") + path("M0 130C60 120 160 140 240 134C200 146 80 140 0 142Z", "#7a2a6a", .7) + put(horse("#2f8a6a", "#1c4a4a", "#f2d04a", "#c8d83a", "#8ac04a"), HORSE, 262, 90, h=120, flip=True) + blooms(18, 232, 50, 290, 140, ("#1c3a3a", "#f2d04a", "#e8504a"), 5, (1.4, 3)), H("#4a2a7a", 152, 150, 32, 40, BRUSH, "700", "#fbe8c0", 1.4, "Montana"), dict(fill="#1c0f10", x0=20, x1=212), T("Montana Horse Sanctuary", 14, "#f2c83a", 132, x=145, y=141, family=OLDSERIF, stroke="#5a1a4a", sw=2.4), low=True)


def scroll_frame(k):
    c, d = "#d0d0d2", "#5a5a5e"
    leaf = "M0 0C8 -10 18 -6 16 2C14 8 6 6 8 0M8 -4C14 -16 28 -14 26 -2M0 0C-6 -8 -16 -4 -12 4"
    pts = [(24, 30, 90), (26, 60, 70), (30, 92, 110), (48, 112, 60), (74, 130, 30), (110, 138, 0), (150, 138, 0), (190, 138, 0), (230, 136, 0), (268, 130, -40), (276, 100, -90), (276, 66, -90), (274, 36, -120), (250, 16, 180), (52, 16, 0)]
    return rect(5, 5, 290, 140, "none", rx=9, stroke=d, sw=2) + rect(8, 8, 284, 134, "none", rx=7, stroke=c, sw=1) + rect(13, 13, 274, 124, "none", rx=6, stroke=d, sw=1).replace("<rect", '<rect stroke-dasharray="1.6 1.6"') + "".join(g(path(leaf, "none", stroke=d, sw=3.4, cap="round") + path(leaf, "none", stroke=c, sw=1.8, cap="round"), x, y, 1.05, rotate=r) for x, y, r in pts) + path("M62 32L70 118H262V32Z", "#a2a2a5", .75) + "".join(g(ellipse(0, -6, 3, 5, c), 248, 126, 1, rotate=a) for a in range(0, 360, 60)) + rect(70, 8, 154, 24, "#6a6a6e", rx=3, stroke=c, sw=1)


plate("Montana Land Reliance", [(0, "#8a8a8d"), (.5, "#b0b0b3"), (1, "#7a7a7e")], scroll_frame, H("#e4e4e6", 144, 147, 28, 26, SLAB, "900", "#2f2f33", 2), dict(fill="#2f3135", x0=68, x1=260))

loon = lambda x, y, s, f=1: g(path("M0 34C-2 20 10 12 26 12C34 12 40 10 42 2C44 -6 54 -8 60 -2L76 2L60 6C58 16 60 28 52 34Z", "#1c2226") + path("M4 30C6 18 18 14 32 16C40 18 46 22 46 34H4Z", "#3a4248") + "".join(circle(8 + (i * 5) % 34, 20 + (i * 7) % 13, 1.1, WHITE) for i in range(16)) + path("M44 14L58 14M44 18L58 18", "none", stroke=WHITE, sw=1.4) + circle(57, 0, 1.6, "#c8242c"), x, y, s * f, s)
plate("Montana Loon Society", [(0, "#8fa8d8"), (.3, "#e4e4ea"), (.5, "#c4ccc0"), (1, "#c8dce4")], peaks(0, 300, 40, 14, 9, 5, "#8f9cc8", WHITE) + "".join(conifer(x, 84, h, c) for x, h, c in ((60, 50, "#6f8a7a"), (86, 40, "#7f9a86"), (180, 44, "#7f9a86"), (206, 54, "#6f8a7a"), (232, 48, "#5f7a6a"), (262, 62, "#6f8a7a"), (286, 70, "#5a7464"))) + rect(0, 82, 300, 5, "#c8c88a") + rect(0, 86, 300, 64, "#b8d0dc") + "".join(path(f"M{x} {y}h{w}", "none", stroke="#8fb0c4", sw=1) for x, y, w in ((120, 96, 60), (200, 104, 80), (150, 136, 70), (230, 142, 60), (90, 122, 40))) + loon(2, 96, 1.1) + loon(70, 114, .9) + "".join(ellipse(x, 141, 5, 3, "#6a5a4a") for x in (156, 172, 188)) + "".join(path(f"M{x} 150C{x + 2} 130 {x - 4} 118 {x + 6} 106", "none", stroke="#6f8f4a", sw=1.4) for x in range(270, 300, 5)), H("#4a5f94", 154, 151, 28, 36, SLAB, "700"), XI(66, 230, s=6), T("MONTANA LOON SOCIETY", 13.6, "#4a6a9a", 108, x=197, y=127, family="'Rockwell Condensed',Rockwell,Georgia,serif"), low=True)

tipi = lambda x, y, s, c="#e87a3a": g(path("M0 0L-34 70H34Z", c) + path("M0 0L-9 -20M0 0L9 -20M0 0L-3 -22M0 0L4 -22", "none", stroke=c, sw=1.6) + path("M0 46L-6 70H6Z", "#a84a1c"), x, y, s)
plate("Montana Missing and Murdered Indigenous Persons Advisory Council", [(0, "#ee8a44"), (.5, "#f8dcc4"), (1, "#ec8440")], tipi(252, 60, 1.4, "#e58a4e") + tipi(96, 76, 1, "#f0a878") + tipi(160, 86, .8, "#f0a878") + tipi(14, 56, 1.3, "#ec9a62") + circle(29, 72, 25, INK) + circle(29, 72, 24, "none", stroke="#d8d8d8", sw=.8) + circle(29, 72, 17, "#2a5aa8") + ins.arc_text("MISSING AND MURDERED INDIGENOUS PERSONS ADVISORY COUNCIL", 19.4, 0, 3.6, WHITE, span=350, family=SANS, cx=29, cy=72) + fit("clubs.handprint", 29, 72, h=27, palm="#e0302a", fingers=("#e0302a",) * 4, thumb="#e0302a") + peaks(90, 220, 146, 134, 12, 5, "#f8dcc4"), H(INK, 156, 148, 30, 32, FAT, "900"), XI(62, 246, y=44, h=64), T("HELP FIND THE MISSING", 17, INK, 288, x=149, y=134, family=FAT, weight="900"))


def chiefs(k):
    return "".join(rect(0, y, 300, 6, k.lin([(0, "#9a2a2c"), (.7, "#6a1f22"), (1, "#10100f")], 0, 0, 1, 0)) for y in (50, 62, 74)) + rect(0, 48, 34, 34, "#24386f") + "".join(star(x, y, 2.8, WHITE) for x in (6, 17, 28) for y in (54, 64, 74)) + rect(34, 48, 30, 6, WHITE) + path("M0 84L18 62L26 70L46 52L56 60L70 52L92 78L104 84Z", "#e8eaec") + path("M46 52L56 60L70 52L64 72L52 80ZM18 62L26 70L20 80Z", "#6a6e72") + path("M0 98C60 96 120 96 132 112C136 122 90 126 96 138C98 146 130 148 170 150H70C60 136 100 120 80 114C50 108 20 108 0 108Z", "#3f7ac0")


plate("Montana Chiefs of Police Foundation", "#10100f", chiefs, H(weight="800", x=150, w=164), X(82, 272, y=41, h=66), T("CHIEFS OF POLICE FOUNDATION", 13, WHITE, 200, x=150, y=132, weight="800", stroke=INK, sw=1.6))

plate("Montana Law and Liberty", "#1c1c1e", lambda k: ins.wave(-10, -6, 330, 130, .12, .3, 1.0, "#5a5a5c", "#a4a4a6", "#2c2c2e", .42) + topo("#3a3a3c", .4, 7, ((200, 50),), 7, 9, .6) + clouds(((20, 104, 40), (70, 114, 44), (120, 120, 30)), "#b4b4b6", .7) + peaks(50, 260, 150, 108, 9, 4, "#0c0c0d", "#8a8a8c") + rect(0, 0, 300, 150, k.lin([(0, "#000000", .15), (1, "#000000", .55)])), H(weight="700"), X(84, 276, y=41, h=66))


def les_haven(k):
    c, d = "#d4d0d4", "#3a4048"
    h = path("M0 40C10 26 40 24 62 28C76 24 84 12 92 0L98 -6L100 2L116 16C120 20 116 26 110 24L100 20C98 34 94 46 86 52L100 66L92 78L84 74L88 68L72 60C54 66 36 64 22 58L10 72L22 88L16 92L2 72L6 56C0 52 -2 46 0 40Z", c, stroke=d, sw=1)
    return border(22, 20, 216, 112, "#1f4a4a", 4) + h.join((f'<g transform="translate(148 38) scale(1.12)">', path("M0 40C-20 44 -28 60 -30 76C-18 62 -8 56 4 56ZM92 0C80 4 70 14 62 28L76 26Z", d) + circle(103, 10, 1.4, INK) + path("M22 58C36 64 54 66 72 60L60 52C46 56 34 56 24 52Z", "#8a8a92") + "</g>"))


plate("LES Haven Ranch", [(0, "#4a9a94"), (.5, "#2f807a"), (1, "#256a66")], les_haven, H(), X(28, 212, y=54, h=66), T("LES HAVEN RANCH", 10.4, "#dfeae8", 88, x=174, y=136, family=FAT) + T("BLIND HORSE SANCTUARY", 6.4, "#c4d8d4", 74, x=174, y=143))


def puss(c="#8a7a60", dk="#4a3f30", lt="#efe6d4", eye="#8ab04a"):
    """A tabby's head and chest, full on; 60 wide, 90 tall."""
    half = path("M30 14C24 12 18 14 15 16L6 2C2 10 2 20 5 26C2 36 6 46 14 50C8 60 4 76 6 90H30Z", c) + path("M9 8L9 20L15 17Z", "#d8a08a") + path("M30 34C24 34 20 38 21 44C24 50 28 52 30 52ZM18 58C22 64 26 68 30 68V90H18C14 78 14 66 18 58Z", lt) + path("M26 14V22M21 15L22 21M8 34L15 36M8 40L15 40M8 66L16 68M7 74L15 76", "none", stroke=dk, sw=2, cap="round") + ellipse(19, 31, 4, 3.6, eye) + ellipse(19.4, 31, 1.5, 3.4, INK) + path("M18 42L4 40M18 44L5 46", "none", stroke=WHITE, sw=.7)
    return half + g(half, 60, 0, -1, 1) + path("M27 38H33L30 42Z", "#c87a7a") + path("M30 42V45M30 45C27 48 24 47 23 46M30 45C33 48 36 47 37 46", "none", stroke=dk, sw=1)


PUSS = (0, 0, 60, 90)


def pup(c="#d8904a", dk="#4a2a14", lt="#f6ead6", ear="up"):
    """A smiling dog's head and chest, full on; 70 wide, 100 tall."""
    e = path("M16 26L6 2C16 0 28 8 32 14Z", c, stroke=dk, sw=.6) if ear == "up" else path("M18 16C6 14 0 24 2 44C10 50 16 44 18 36Z", dk)
    half = path("M35 10C24 8 14 16 14 30C12 42 20 54 26 58C16 68 10 84 10 100H35Z", c) + e + path("M35 18C30 18 29 28 29 36C22 38 20 48 26 56C30 60 33 61 35 61ZM24 72C28 78 32 80 35 80V100H22C18 90 20 80 24 72Z", lt) + circle(24.5, 33, 2.7, INK) + circle(25.2, 32.2, .8, WHITE)
    return half + g(half, 70, 0, -1, 1) + path("M29 38C32 36 38 36 41 38C41 43 37 45 35 45C33 45 29 43 29 38Z", INK) + path("M27 49C31 53 39 53 43 49C44 58 40 62 35 62C30 62 26 58 27 49Z", "#7a2a2a") + path("M31 55C33 54 37 54 39 55C40 62 38 67 35 67C32 67 30 62 31 55Z", "#e87a8a")


PUP = (0, 0, 70, 100)
plate("Lewis & Clark Humane Society", [(0, "#e8d468"), (.5, "#f6f0c0"), (1, "#8fc4b4")], "".join(put(fit("motifs.paw_print", 0, 0, h=20, c=WHITE), (-10, -10, 20, 20), x, y, h=18, opacity=.45, rotate=r) for x, y, r in ((90, 50, 10), (120, 90, -20), (250, 40, 16), (270, 84, -12), (200, 108, 8), (240, 122, 20))) + put(pup("#d8883a", "#7a4a1c"), PUP, 44, 66, h=112) + put(puss(), PUSS, 28, 112, h=76), H("#4f7a34", 168, 162, 30, 38, OLDSERIF, "400"), XI(88, 252, s=6), T("LEWIS & CLARK HUMANE SOCIETY", 9.6, "#3f5a24", 176, x=156, y=128, family=OLDSERIF) + T("Finding forever homes for furry friends since 1964", 8.4, "#24341a", 172, x=156, y=139.6, family=OLDSERIF, style="italic"), low=True)

plate("Livestock Loss Board", "#fdfdfd", lambda k: montana(-8, -30, 312, 172, k.lin([(.15, "#a8844a"), (.6, "#d8a83a"), (1, "#e8c04a")])).replace("<path", "<path") + path("M30 60C90 50 200 64 300 50V72C200 76 100 70 36 76Z", "#8a6a34", .7) + meadow(50, 300, 126, "#c8902a", 3, 12, 90) + rect(124, 125, 180, 30, "#fdfdfd") + put(howl(INK), HOWL, 78, 124, h=30) + put(sh.horse_standing(INK), (8, 0, 92, 80), 112, 122, h=42, flip=True) + put(cow(INK), COW, 170, 112, w=38) + put(cow("#4a4a3a"), COW, 186, 122, w=20) + put(sh.buck(INK, INK, INK), (6, -2, 64, 70), 228, 114, h=20), H("#f0dc7a", 158, 150, 28, 34, OLDSERIF, "700", "#4a3410", 2.4), XI(80, 230, y=40, h=66, s=6), T("LIVESTOCK LOSS BOARD", 12.4, INK, 128, x=190, y=138, family=OLDSERIF), low=True)


def sunny(cx, cy, r, c="#f4c01c", dk="#c8841c", eye="#3a2414"):
    p = path(f"M0 0C-{r * .14:.1f} -{r * .5:.1f} -{r * .12:.1f} -{r * .84:.1f} 0 -{r}C{r * .12:.1f} -{r * .84:.1f} {r * .14:.1f} -{r * .5:.1f} 0 0Z", c, stroke=dk, sw=.7)
    return g("".join(g(p, rotate=round(a * 360 / 22 + (8 if a % 2 else 0))) for a in range(22)) + circle(0, 0, round(r * .44, 1), eye) + circle(0, 0, round(r * .3, 1), "none", stroke="#6a4424", sw=2).replace("<circle", '<circle stroke-dasharray="2 2"') + circle(0, 0, round(r * .18, 1), "#5a3a1c"), cx, cy)


plate("Love For Lexy Foundation", "#1f1b19", sunny(8, 74, 78) + "".join(g(sunny(0, 0, r, "none", "#4a4644", "none"), x, y) for x, y, r in ((128, 40, 30), (190, 78, 36), (262, 50, 36), (230, 110, 24))) + montana(248, 114, 44, 26, "none", stroke="#6a6664", sw=1) + path("M272 132C262 126 264 118 268 119C270 119 272 122 272 123C272 122 274 119 277 119C282 118 282 126 272 132Z", "none", stroke=WHITE, sw=1.6), H(weight="600", w=158), X(90, 274, y=41, h=66), T("LOVE FOR", 12.4, "#f2b01c", 46, x=100, y=135, family=CON) + T("Lexy", 23, "#f2b01c", 32, x=142, y=139, family=SCRIPT) + T("FOUNDATION", 12.4, "#f2b01c", 62, x=194, y=135, family=CON))

plate("Loving Home Foundation", "#fdfdfd", montana(8, 2, 286, 142, "#f0509c") + "".join(path(d, WHITE) for d in ("M30 20l8 3l-6 2Z", "M120 8l4 6l-6 0Z", "M200 30l9 2l-4 5Z", "M250 16l4 7l-7 -1Z", "M280 60l6 3l-6 4Z", "M60 40l5 2l-5 4Z", "M96 122l8 -2l-3 5Z", "M170 116l7 3l-8 2Z", "M262 104l8 2l-6 4Z", "M36 60l4 4l-6 1Z")) + "".join(g(path("M0 0C-5 -8 -4 -20 0 -26C4 -20 5 -8 0 0Z", WHITE), 262, 66, 1, rotate=a) for a in range(0, 360, 28)) + circle(262, 66, 4, "#f0509c"), H(weight="800", w=160), X(48, 240, y=38, h=66))


def neon(k):
    c = ("#e8443a", "#f2a02a", "#f2e03a", "#4ab84a", "#2a9ad8", "#8a4ac0")
    dog = path("M10 100C6 70 8 40 24 26C40 16 60 22 66 36L80 56C84 66 76 74 66 72C60 80 52 82 48 80L52 100Z", "#5a4a8a") + path("M24 26C6 24 -4 44 0 72C10 80 18 66 22 50Z", c[0]) + path("M30 30C44 22 58 28 64 38L52 48C44 44 34 44 26 48Z", c[4]) + path("M52 48L78 58C82 66 74 72 66 70L48 64Z", c[1]) + path("M12 96C10 80 14 66 22 56L34 72L30 100Z", c[3]) + path("M34 72L48 80L52 100H30Z", c[2]) + ellipse(77, 60, 6, 5, INK) + circle(42, 40, 9, "none", stroke=c[4], sw=3) + circle(62, 40, 8, "none", stroke=c[0], sw=3) + circle(42, 40, 3, INK) + circle(62, 40, 3, INK)
    cat = path("M4 24L2 0L16 10H30L44 0L42 24C48 40 36 54 23 54C10 54 -2 40 4 24Z", c[4]) + path("M2 0L16 10L8 24Z", c[0]) + path("M44 0L30 10L38 24Z", c[5]) + path("M16 10H30L23 30Z", c[1]) + path("M4 34C10 50 20 54 23 54V36Z", c[3]) + path("M42 34C36 50 26 54 23 54V36Z", c[0]) + circle(14, 26, 6.4, "#cfe8f4", stroke=INK, sw=1.6) + circle(32, 26, 6.4, "#cfe8f4", stroke=INK, sw=1.6) + circle(14, 26, 2.4, INK) + circle(32, 26, 2.4, INK) + path("M20 36H26L23 40Z", "#d8506a")
    spl = blooms(26, 2, 40, 66, 146, c, 3, (.8, 2.2)) + blooms(12, 250, 40, 294, 120, c, 5, (.8, 2))
    return spl + g(dog, 2, 32, .82, 1.0) + g(cat, 252, 44, .95)


plate("Maclean-Cameron Animal Adoption Center", "#fefefe", neon, H("#1f3a6f", 160, 150, 31, 39, MY, "600"), XI(72, 252, y=43, h=64), T("Maclean-Cameron Animal Adoption Center", 13.6, "#1f3a7a", 230, x=176, y=131, family=CON) + T("Please consider adoption.", 13, "#d8242c", 146, x=158, y=145, family=SCRIPT, weight="400"))

# ------------------------------------------------------------------ page 6

plate("Main Street Montana Foundation", WHITE, rect(0, 0, 300, 34, INK) + rect(0, 112, 300, 38, INK) + flag(126, 116, 52, 31, INK, WHITE, "#2f2f33", n=(5, 4), canton=.4) + path("M126 116L132 126L136 140L140 148H120V112Z", INK), H(weight="600", w=162), dict(fill=INK, x0=54, x1=240, y=38, h=68))

plate("Manhattan Town Council", "#c2c2c4", border(8, 6, 286, 138, INK, 3.6, top=(66, 226), foot=(172, 258)) + path("M112 126C94 116 98 102 104 104C109 104 111 109 112 111C113 108 116 103 121 104C128 104 126 116 112 126Z", "none", stroke="#d8242c", sw=2), H(INK, 158, 150, 31, 34, SLAB, "600"), dict(fill=INK, x0=56, x1=250, y=37, h=66), T("home", 25, INK, 74, x=214, y=132, family=BRUSH, rotate=-6))

college("Miles Community College", "#5a78b0", "#a49c96", T("MILES COMMUNITY COLLEGE", 13.6, "#3f5f9e", 190, x=204, y=133, family=SLAB, weight="900") + T("Start Here... Go Anywhere.", 9, "#5a78b0", 126, x=172, y=144, family=HAND) + T("SINCE 1939", 9, "#3f5f9e", 46, x=71, y=121, family=SLAB, style="italic"), "MCC", ins.arc_text("PIONEERS", 58, -8, 19, "#3f5f9e", span=62, family=FAT, cx=48, cy=138), x0=112, x1=270, foot=(110, 110), name=T("MONTANA", 32, WHITE, 146, x=83, y=27, family=FAT, weight="900"))


def county_lines(k):
    import random
    q = random.Random(4)
    d = ""
    for i in range(1, 8):
        x = 30 + i * 32
        d += f"M{x} {8 + (18 if i < 2 else 0)}" + "".join(f"L{x + q.uniform(-9, 9):.0f} {y + q.uniform(-6, 6):.0f}" for y in (30, 52, 74, 96, 118 if i > 2 else 130))
    for y in (34, 60, 88, 108):
        d += f"M{40 + y * .3:.0f} {y}" + "".join(f"L{x + q.uniform(-6, 6):.0f} {y + q.uniform(-9, 9):.0f}" for x in range(80, 280, 28))
    return path(d, "none", stroke="#8f8f92", sw=1.1) + border(24, 8, 256, 134, "#8f8f92", 2) + put(mascots.bronc_rider("#b8b8ba"), (-6.3, 3, 86.3, 87), 246, 84, h=46)


plate("Milestown Community Improvement", "#1c1b1d", county_lines, H(WHITE, 160, 152, 30, 33, SLAB, "900"), X(60, 226, y=53, h=60), low=True)


def butterflies(k):
    fl = lambda x, y, r, c, d: "".join(g(path("M0 0C-3 -5 -2 -9 0 -10C2 -9 3 -5 0 0Z", c), x, y, r / 10, rotate=a) for a in range(0, 360, 30)) + circle(x, y, r * .3, d)
    blue = lambda x, y, s, c="#4a8ad8", r=0: g(path("M0 0C-10 -14 -18 -10 -14 0C-16 8 -8 10 0 4C8 10 16 8 14 0C18 -10 10 -14 0 0Z", c, stroke="#1c2a5a", sw=1) + ellipse(0, 1, 1, 6, INK), x, y, s, rotate=r)
    lup = "".join(ellipse(286 + (i % 3 - 1) * (3 + i * .1), 46 + i * 3.4, 3.4, 3, ("#4a3ab0", "#6a5ad0", "#3a2a8a")[i % 3]) for i in range(24))
    return path("M60 50C100 24 160 40 200 30C250 24 280 40 300 44V110H40Z", "#4a9a6a") + path("M90 40L130 70L170 34L210 74L250 32L290 80V110H60Z", "#6ab87a", .7) + path("M60 96C140 88 220 92 270 98V132H70Z", "#4a8ac0") + "".join(circle(x, y, 7, ("#e87ab0", "#f0a0c8")[i % 2]) for i, (x, y) in enumerate(((36, 12), (48, 8), (56, 18), (42, 22), (30, 22), (22, 14), (50, 28), (60, 60), (52, 52), (66, 54)))) + path("M40 26L52 60", "none", stroke="#3a7a3a", sw=2) + fit("fauna.swallowtail", 30, 46, w=58, rotate=30) + fl(16, 78, 15, "#e8902a", "#8a3a1c") + fl(40, 104, 14, "#f0a83a", "#8a3a1c") + fl(16, 108, 11, "#e87a2a", "#6a2a14") + g(fit("fauna.swallowtail", 0, 0, w=42, y="#c8442a", orange="#e8a03a", blue="#e8c04a"), 30, 122, 1, rotate=70) + path("M0 134C30 126 60 140 116 136V150H0ZM300 138C270 128 230 134 196 140V150H300Z", "#4a3028") + lup + path("M286 130V46", "none", stroke="#3a6a3a", sw=1.4) + blue(276, 38, .9, r=20) + blue(100, 128, 1.1, r=-20) + blue(216, 132, 1) + blooms(34, 224, 122, 290, 146, ("#c85ab0", "#e88ac8", "#8a3a8a", "#e8d04a"), 6, (2, 4))


plate("Missoula Butterfly House and Insectarium", "#8fc8e8", butterflies, H("#c8504a", 156, 154, 28, 34, OLDSERIF, "700"), XD(68, 260), T("BUTTERFLIES", 12, "#d8544a", 78, x=156, y=142, family=OLDSERIF, stroke="#e8f0f4", sw=1.6))

plate("Missoula Downtown Foundation", "#3b3d3f", border(5, 9, 288, 130, WHITE, 2.4, top=(64, 238), foot=(174, 240)) + path("M48 74C42 70 44 65 46 66C47 66 48 68 48 68.6C48 68 49 66 50.4 66C53 65 54 70 48 74Z", "none", stroke=WHITE, sw=1), H(WHITE, 156, 150, 31, 34, OLDSERIF, "700"), X(56, 246), T("406", 30, WHITE, 60, x=206, y=142, family=OLDSERIF, weight="400"), bolts=WHITE)

plate("Missoula Family Housing Center: YWCA Missoula & MIC", "#211d1b", stars(90, 0, 0, 300, 120, seed=11, r=(.4, 1.4)) + peaks(80, 260, 152, 122, 8, 6, "#6a6664", "#e8e6e4") + path("M0 150C30 138 60 146 100 142V150ZM300 134C270 130 250 140 230 146V150H300Z", "#4a4644"), H(weight="800", w=164), X(60, 242, y=45, h=66))

plate("Missoula Freestyle Team", [(0, "#1c4a9a"), (.5, "#22385f"), (.85, "#2a2a30")], topo("#4a5a7a", .8, 14, ((50, 90), (150, 50), (250, 100)), 10, 9, .8) + "".join(path(f"M{76 - i * 2} {14 + i * 5}H{20 + i * 12}L{30 + i * 12} {18 + i * 5}H{76 - i * 2}ZM{230 + i * 2} {14 + i * 5}H{286 - i * 12}L{276 - i * 12} {18 + i * 5}H{230 + i * 2}Z", "#a8a4a8") for i in range(4)) + path("M0 132L20 126L46 128L70 116L88 120L104 114L130 118L152 124L176 120L204 130L230 122L262 128L300 120V150H0Z", "#fbfbfd") + path("M104 118C96 126 120 126 112 134C100 138 140 138 128 146C120 148 104 146 98 149", "none", stroke="#7a7a80", sw=1.2), H(weight="800", w=150), X(58, 248, y=43, h=66))

plate("Big Sky Horse Park: Missoula Horse Council", [(0, "#2a7ac0"), (.2, "#f2c84a"), (.4, "#e8702a"), (.5, "#3a3a5a"), (.7, "#8a4a2a"), (1, "#5a2a14")], clouds(((40, 20, 60), (240, 30, 70), (140, 12, 50)), "#f08a4a", .6) + peaks(0, 300, 92, 44, 9, 7, "#1f5a8a", "#8fc0dc") + path("M0 104C100 94 200 112 300 100V150H0Z", "#7a4426") + g(sh.horse_running("#a85a2a"), 6, 58, 1.05, 1.15) + g(sh.horse_running("#6a3218"), 80, 74, .8, .9), H(INK, 146, 150, 32, 40, BRUSH, "700", WHITE, 2, "Montana"), X(70, 236, y=41, h=66, s=6), T("Ride the Big Sky", 19, INK, 120, x=151, y=140, family=BRUSH, stroke=WHITE, sw=2), low=True)

plate("Montana 4-H Foundation", [(0, "#cfe4f4"), (.4, "#f4f0d8"), (1, "#a8dcd4")], peaks(0, 300, 92, 24, 7, 9, "#a5cfd8", "#e8f2f4") + peaks(0, 300, 122, 82, 9, 4, "#8fc8cc", o=.8) + rect(4, 4, 292, 142, "none", rx=12, stroke="#6cc494", sw=8) + fit("motifs.clover", 43, 78, h=60, c="#17924a", letter="H"), H(INK, 150, 150, 32, 32, SLAB, "800"), dict(fill=INK, x0=74, x1=228, y=42, h=64, s=6), T("4-H: The Power of YOUth!", 13, INK, 158, x=151, y=137, family=ROUND, weight="800"), low=True)


def symphony(k):
    st = "".join(path(f"M190 {104 - i * 4.4}C220 {60 - i * 4.4} 250 {30 - i * 3} 300 {24 - i * 5}", "none", stroke=WHITE, sw=1.1) for i in range(5)) + "".join(path(f"M20 {126 - i * 3.4}C60 {104 - i * 3.4} 90 {128 - i * 3} 150 {118 - i * 3.4}", "none", stroke=WHITE, sw=1) for i in range(5))
    note = lambda x, y, s: g(ellipse(0, 0, 3.4, 2.4, WHITE, rotate=-20) + path("M3 -1V-15C6 -12 9 -10 8 -5", "none", stroke=WHITE, sw=1.4), x, y, s)
    return peaks(20, 150, 100, 12, 3, 4, "#a83a8a") + path("M0 96C80 70 160 100 300 70V150H0Z", "#c88ad8", .7) + spires(0, 60, 100, 18, 40, "#7a4aa0", 9, 4, 104) + path("M0 122C60 104 140 116 180 130C220 112 260 100 300 102V150H0Z", "#f2c83a") + path("M0 126C60 110 120 122 150 134C100 140 50 136 0 148Z", "#a888d8") + st + "".join(note(x, y, 1) for x, y in ((214, 66), (232, 46), (256, 32), (276, 22), (40, 114), (66, 112), (96, 118), (124, 114)))


plate("Montana Association of Symphony Orchestras", [(0, "#8a5ac8"), (.5, "#e0c8f0"), (1, "#fbf0c8")], symphony, H(w=156, weight="800"), XI(70, 232, s=6), T("Montana is a Symphony!", 14, "#8a1f7a", 164, x=151, y=145, family=ROUND, weight="800"), low=True)


def birds(k):
    avocet = path("M0 150C-6 110 0 90 20 80C32 70 34 56 28 44C22 30 30 16 44 18C54 20 58 28 56 34L74 32C96 32 112 40 124 34C110 46 90 40 74 38L56 42C52 60 56 72 48 88C40 104 34 120 36 150Z", "#d8966a", stroke="#7a4a2a", sw=1) + circle(46, 28, 2.4, INK)
    duck = path("M10 150C8 130 20 118 34 112C32 98 44 88 58 92C68 94 72 102 70 108L86 116L84 122L66 120C60 134 62 142 58 150Z", "#8a3a24") + path("M34 108C32 96 44 88 58 92C68 94 72 102 70 108L52 106Z", INK) + path("M36 112C48 106 62 110 66 118C56 126 42 124 36 112Z", WHITE) + path("M70 108L88 114L84 122L68 118Z", "#4a7ab0") + circle(56, 100, 1.6, WHITE)
    wood = path("M0 40C-6 20 4 0 14 -6L22 -2C26 14 24 30 14 44Z", "#24302c") + path("M6 -4C2 -14 12 -20 20 -14L30 -10L20 -4Z", "#24302c") + path("M8 -6C8 -14 16 -16 20 -10L18 -2Z", "#c8242c") + path("M4 24C10 14 18 14 20 20C18 32 12 38 6 38Z", "#d88a8a") + path("M0 40L-4 62L6 56L14 44Z", "#24302c")
    mag = lambda x, y, s: g(path("M0 0C6 -6 14 -6 20 -2L26 0L20 3C16 6 10 6 6 4L-14 12L-4 2Z", INK) + path("M8 0C2 -12 -4 -16 -10 -16C-4 -8 0 0 6 4ZM12 0C16 -10 22 -14 28 -14C24 -6 20 2 14 4Z", INK) + path("M6 1C10 -1 14 0 16 2C12 5 8 4 6 1Z", WHITE), x, y, s)
    return peaks(40, 300, 74, 22, 9, 5, "#c8c4d8", "#f0ecf0") + rect(60, 78, 240, 32, "#b8d4e4") + path("M60 74C140 66 220 78 300 68V84C220 88 140 82 60 88Z", "#94b47a") + path("M40 108C120 100 220 112 300 104V150H40Z", "#a8c46a") + g(path("M0 0H16C10 40 20 90 14 150H-2Z", "#8a5a3a"), 288, 0) + spires(256, 300, 26, 18, 30, "#5a7a4a", 9, 3) + g(wood, 270, 44, 1.2) + avocet + g(duck, 0, 0, 1) + mag(100, 124, 1.1) + mag(162, 122, 1.1) + mag(226, 122, 1.1)


plate("Montana Audubon", [(0, "#dfe4f0"), (.4, "#f2e6e0"), (1, "#b8d08a")], birds, H("#4a5ab0", 156, 154, 30, 36, "'Optima','Gill Sans',serif", "800", WHITE, 2), XI(74, 236, y=42, h=64, s=6), T("BIRD HABITAT", 17, "#d8dff4", 126, x=155, y=147, family=ROUND, stroke="#4a5a8a", sw=2), low=True)

plate("Montana Beyond the Classroom", [(0, "#6a6c6e"), (.4, "#3a3c3e"), (1, "#303234")], peaks(0, 300, 66, 22, 11, 7, "#2f3133", "#c4c6c8", "#222426") + path("M0 66C100 58 200 74 300 62V150H0Z", "#2c2e30") + path("M262 138L272 124L280 138ZM274 138L282 128L284 130V138ZM286 132L292 138H286Z", WHITE), H(weight="900", w=156, family=ROUND, y=30, size=34), X(54, 246, y=59, h=68))


def antlers(k):
    a = path("M8 2C2 30 2 60 12 92C16 110 14 124 6 140M4 30C14 28 20 20 20 10M3 56C14 56 20 48 22 40M9 84C20 84 26 76 28 68M12 110C22 110 28 104 30 96", "none", stroke="#4a3a30", sw=5, cap="round")
    b = path("M40 6C80 14 110 0 140 8M60 8L66 20M92 6L98 18M120 4L128 16", "none", stroke="#4a3a30", sw=4, cap="round")
    side = g(a, 2, 4)
    return blooms(1, 0, 0, 1, 1, ("#fff",)) * 0 + put(bison("#c4b8ae"), BISON, 90, 76, w=70, opacity=.6) + put(bull("#c4b8ae"), BULL, 176, 76, h=60, opacity=.6) + side + g(side, 300, 0, -1, 1) + b + g(b, 300, 0, -1, 1) + path("M8 18C20 8 40 8 50 20C40 34 20 34 8 18Z", "#3f5a34", stroke=INK, sw=1) + T("MBEF", 9.6, "#d8dcc8", 28, x=29, y=23) + path("M14 124H282", "none", stroke="#8a6a4a", sw=3) + path("M282 124L262 116V132Z", "#3f5a4a") + path("M14 116H40L46 124L40 132H14L20 124Z", "#4a7a5a") + rect(1.6, 1.6, 296.8, 146.8, "none", rx=13, stroke="#d8302a", sw=1.6)


plate("Montana Bowhunter Education Foundation", "#cfc6bf", antlers, H("#e8302a", 160, 150, 30, 34, FAT, "900", WHITE, 2), X(60, 254, y=39, h=66), T("BOWHUNTER", 28, "#e8302a", 200, x=150, y=135, family=FAT, weight="900", stroke=WHITE, sw=2.4))

plate("Gallatin Valley Land Trust", [(0, "#a8ccd0"), (.4, "#d8e4d4"), (.6, "#5a7a4a"), (1, "#b8b84a")], path("M60 0C140 10 220 6 300 0V18C200 24 120 18 40 24Z", "#cfe0dc", .8) + peaks(0, 300, 86, 26, 7, 12, "#6f8a9a", "#c8d8dc", "#5a7484") + path("M0 80C100 74 200 86 300 78V150H0Z", "#4a7048") + path("M0 96C100 92 200 104 300 92V150H0Z", "#a8a83a") + path("M20 150C60 124 40 116 24 108L30 106C60 116 80 128 60 150Z", "#d8cc94") + path("M100 122C180 112 240 118 300 110V150H100Z", "#8f9a34") + g(sh.hiker("#4a5a4a"), 8, 80, .62) + g(sh.hiker("#4a5a4a"), 20, 82, .58), H("#5a6e7a"), X(56, 246, y=50, h=66), T("TRAILS & CONSERVATION", 13, "#5f6f3a", 154, x=151, y=142, family=MY, weight="600"), bolts=WHITE)


def ghost_town(k):
    y, d = "#d8b03a", "#7a5a1c"
    bld = path("M0 20L44 8V120H0Z", y) + "".join(path(f"M0 {28 + i * 9}L44 {18 + i * 9.6}", "none", stroke=d, sw=.8) for i in range(10)) + "".join(rect(x, yy, 8, 14, "#4a3a24") for x in (6, 26) for yy in (36, 66)) + rect(14, 94, 12, 26, "#4a3a24")
    sm = path("M0 20L20 4L42 18V44H0Z", "#b08a5a") + path("M-4 22L20 2L46 20L20 10Z", "#6a4a3a") + rect(8, 26, 8, 10, "#3a2a20") + rect(24, 24, 8, 20, "#3a2a20")
    return peaks(60, 300, 76, 46, 7, 5, "#8a7a8a") + clouds(((200, 24, 50), (280, 16, 40)), "#c4b4d0", .6) + path("M40 80C120 70 220 84 300 76V150H0V110Z", "#c8a03a") + blooms(50, 60, 84, 220, 110, ("#a87a2a", "#8a6a2c", "#d8b04a"), 4, (3, 6)) + bld + g(sm, 200, 48, 1.1) + g(sm, 252, 40, .9) + path("M220 128L240 110L290 122L296 136L250 142Z", "#8a6a2c") + path("M224 124L296 130M232 118L280 138", "none", stroke="#4a3a1c", sw=2)


plate("Garnet Preservation Association", [(0, "#8a7ab0"), (.45, "#d8b8a0"), (.7, "#d8a83a"), (1, "#a87a24")], ghost_town, H(WHITE, 160, 152, 32, 36, WEST_, "900", "#3a2a1a", 3), X(70, 234, y=41, h=66, s=6), T("Ghost Towns", 20, WHITE, 92, x=152, y=134, family=BRUSH, stroke="#3a2a1a", sw=2.4), low=True)


def goat(k):
    return path("M160 118L214 8L232 8L292 118ZM196 100H254L224 38Z", "#4a4a4c", .95).replace("<path", '<path fill-rule="evenodd"') + path("M74 0V8H292V124H128", "none", stroke=WHITE, sw=1.8) + path("M52 56C44 40 48 14 58 0C62 10 66 14 72 6C74 20 80 26 84 42C98 60 90 86 104 108L118 112C122 118 116 128 106 126C104 134 98 140 90 138L70 144C56 130 58 100 52 56Z", INK, stroke=WHITE, sw=2) + path("M50 60C28 54 8 36 6 2C18 30 34 44 54 48ZM60 54C44 46 30 28 30 0C38 26 50 40 64 46Z", WHITE) + ellipse(66, 74, 4, 3, WHITE) + path("M62 96L70 104M74 88L80 98M68 112L78 120M84 100L88 112M78 60L82 70M72 128L82 130", "none", stroke=WHITE, sw=1.4)


plate("Glacier Institute", "#040404", goat, H(), X(106, 290, y=42, h=66), T("GLACIER INSTITUTE", 11.6, WHITE, 100, x=174, y=138, family="'Optima','Gill Sans',serif"), bolts=WHITE)


def aurora(k):
    return "".join(path(d, c, o) for d, c, o in (("M150 0C130 40 170 70 140 118H190C210 80 200 40 260 0Z", "#4ad86a", .8), ("M60 0C110 30 120 80 110 118H150C150 80 150 30 120 0Z", "#2ab8b0", .7), ("M200 0C180 50 200 80 180 118H230C250 70 250 30 300 10V0Z", "#1fa0b0", .6))) + stars(70, 0, 0, 300, 90, seed=7, r=(.3, .9)) + path("M0 30L30 44L50 74L76 86L100 100L120 116H0ZM300 24L270 40L262 60L230 76L214 96L190 116H300Z", "#23282c") + rect(0, 115, 300, 35, "#1f9fc0") + path("M60 116H240L200 126H100Z", "#5fd88a", .5) + path("M0 118C60 114 100 122 150 118C200 114 260 120 300 116V120H0Z", "#1c4a5a") + "".join(path(f"M{(i * 47) % 260} {124 + i * 3}h{30 + i * 7 % 40}", "none", stroke="#147a9a", sw=1.2) for i in range(8)) + spires(0, 80, 150, 10, 30, "#10181c", 11, 3) + spires(236, 300, 150, 10, 30, "#10181c", 11, 5) + path("M146 124h12l-3 3h-6ZM150 124v-4h3v4", "#10181c")


plate("Glacier National Park", [(0, "#0f2a5a"), (.5, "#1f7ab0"), (1, "#1fa0b0")], aurora, H(), X(64, 236, y=43, h=66), T("GLACIER NATIONAL PARK", 11.4, WHITE, 158, x=150, y=146, family=ROUND, weight="700"))


def tartan(k):
    o = ""
    for x in range(0, 300, 36):
        o += rect(x, 0, 14, 150, "#c8242c", opacity=.75) + rect(x + 18, 0, 6, 150, "#1c1c1f", opacity=.7) + rect(x + 28, 0, 2, 150, WHITE) + rect(x + 32, 0, 1.2, 150, WHITE)
    for y in range(0, 150, 36):
        o += rect(0, y, 300, 14, "#c8242c", opacity=.6) + rect(0, y + 18, 300, 6, "#1c1c1f", opacity=.6) + rect(0, y + 28, 300, 2, WHITE) + rect(0, y + 32, 300, 1.2, WHITE)
    dog = path("M20 60C10 50 8 36 16 28L8 10L24 20C34 14 48 16 52 26L62 40C66 48 60 54 52 52L44 50C46 60 40 70 28 68Z", INK, stroke=WHITE, sw=1.6) + path("M36 44L62 46C58 56 48 64 40 62Z", WHITE, stroke=INK, sw=1) + circle(40, 32, 2, WHITE) + ellipse(63, 42, 3.4, 2.8, INK) + path("M14 24C10 8 30 -4 48 6C58 12 56 24 50 28C40 20 26 18 14 24Z", "#c8242c", stroke=INK, sw=1.4) + path("M22 6L30 20M36 2L40 20M14 16L48 10", "none", stroke=WHITE, sw=1.4) + circle(50, 4, 5, INK)
    return o + rect(20, 36, 256, 74, WHITE, rx=4, opacity=.96) + g(dog, 14, 40, 1) + T("SCOTTIES", 13, "#d8242c", 80, x=42, y=122, family=SLAB, weight="900", stroke=INK, sw=1.6)


plate("Glasgow Scottie Booster Club", "#5a2024", tartan, H(WHITE, 170, 152, 27, 32, SLAB, "900", INK, 3.4), dict(fill=INK, x0=90, x1=254, y=41, h=66, s=6), T("GLASGOW", 23, WHITE, 132, x=156, y=144, family=SLAB, weight="900", stroke=INK, sw=3))


def raptor(k):
    q = "".join(path(f"M{14 + i * 9} {34 + i * 4}C{-6 + i * 10} {70 + i * 6} {4 + i * 10} {110 + i * 2} {18 + i * 10} {134 - i * 2}L{26 + i * 10} {100 + i}Z", c, stroke="#e8e4e8", sw=.8) for i, c in enumerate(("#2a4a9a", "#5a3aa0", "#a03a8a", "#d8305a", "#2a8ab0", "#6a3a9a", "#c83a7a")))
    r = "".join(path(f"M140 {64 + i * 5}C{200 + i * 6} {40 + i * 8} {260 - i * 4} {36 + i * 10} {300 - i * 12} {30 + i * 14}L{270 - i * 10} {58 + i * 12}C{230 - i * 4} {66 + i * 8} 190 {76 + i * 6} 144 {80 + i * 5}Z", c, stroke="#e8e4e8", sw=.8) for i, c in enumerate(("#d8305a", "#a03a8a", "#e84a7a", "#3a4ab0", "#2a8ab0")))
    return q + r + path("M80 44C90 24 116 22 128 36L142 46L128 52C132 76 124 110 100 128C80 120 72 76 80 44Z", "#3a3a7a", stroke="#e8e4e8", sw=1.2) + path("M100 34C112 30 122 36 124 46C116 50 104 46 100 34Z", "#c8508a") + circle(116, 40, 2.4, "#f2c04a") + path("M128 38L146 46L132 52Z", "#c8a04a", stroke="#e8e4e8", sw=.8) + "".join(path(f"M{86 + i * 5} 60C{82 + i * 6} 80 {86 + i * 4} 100 {94 + i * 3} 120", "none", stroke=c, sw=1.6) for i, c in enumerate(("#e84a7a", "#4ab0d8", "#f0a0c0", "#a05ad0", "#e8e4e8", "#2a8ab0")))


plate("Gratitude in Action Foundation", "#121012", raptor, H(WHITE, 112, 150, 26, 24, HAND, "700"), X(44, 224, y=56, h=66), T("RECOVERY", 18, WHITE, 84, x=156, y=146, family=HAND))


def gfcmsu(k):
    b = path("M2 26L84 10L98 22L86 26V104H4Z", "#4a8ab0") + path("M-4 26L84 4L104 22L84 20L2 40Z", "#c8622a") + path("M-4 26L84 4L82 1L-4 20Z", "#7a4a2a") + "".join(rect(x, 30, 1.6, 74, "#e8d0a0") for x in (14, 28, 42, 56, 70)) + "".join(path(f"M4 {y}H86", "none", stroke="#e8d0a0", sw=1.4) for y in (52, 74)) + rect(84, 20, 6, 84, "#c8622a") + rect(4, 34, 5, 70, "#c8622a") + rect(90, 54, 34, 50, "#d8b88a") + rect(34, 82, 30, 22, "#cfe4f0", stroke="#2a4a6a", sw=1)
    return rect(0, 104, 300, 8, "#e4ecf4") + b + rect(0, 112, 300, 2, "#1f6a9a") + rect(0, 115, 300, 22, "#1f5f94") + rect(0, 139, 300, 2, "#1f6a9a") + rect(0, 143, 300, 7, "#1f5f94") + path("M214 110C220 114 240 114 246 110V130C244 140 236 144 230 146C224 144 216 140 214 130Z", "#1f5f94", stroke=WHITE, sw=1.6) + path("M218 118C226 124 230 132 230 142M242 118C234 124 230 132 230 142M224 116L230 134L236 116", "none", stroke="#f2c83a", sw=2.4)


plate("Great Falls College MSU", [(0, "#4a9ad8"), (.4, "#dfeef8"), (.8, WHITE)], gfcmsu, H("#1f6aa0", 160, 154, 30, 36, "'Optima','Gill Sans',serif", "800", WHITE, 2), dict(fill=INK, x0=112, x1=276, y=41, h=68, s=6), T("GREAT FALLS COLLEGE MSU", 14, WHITE, 204, x=109, y=131.6, family=FAT, weight="800"), low=True)


def geyser(k):
    col = "M-7 118C-5 104 -11 98 -9 88C-15 82 -13 74 -10 70C-16 62 -13 54 -9 50C-17 44 -15 34 -8 32C-13 22 -6 14 0 14C0 6 10 6 11 14C18 18 17 28 13 32C21 38 18 48 13 52C19 60 15 68 11 72C16 80 12 88 9 92C11 102 6 108 7 118Z"
    jet = path(col, WHITE, stroke="#8fb8e0", sw=1) + "".join(path(d, "#a9cdee") for d in ("M-3 118C-1 90 -7 60 -2 28C6 40 0 60 5 80C1 96 4 108 3 118Z", "M6 60C10 50 6 40 9 24C14 34 10 50 12 62Z")) + "".join(path(d, "none", stroke="#2f5fa8", sw=2.6, cap="round") for d in ("M-9 32C-15 26 -11 16 -5 16", "M-3 8C2 2 9 4 10 9", "M14 16C20 20 19 26 16 30", "M17 38C22 44 19 50 16 53", "M-12 50C-18 46 -17 38 -13 35", "M-12 70C-18 64 -16 58 -12 54", "M14 72C19 66 18 60 16 57", "M-11 88C-16 84 -14 78 -12 74", "M12 90C16 86 16 80 13 76", "M-10 106C-12 100 -11 96 -10 93"))
    return peaks(0, 300, 90, 24, 7, 5, "#c9cbd0", WHITE) + "".join(rect(x, 44 + (x * 7) % 30, 1.4, 46, "#a5a7a4") for x in range(56, 236, 9)) + spires(0, 40, 104, 30, 60, "#5f8f4a", 9, 3) + spires(236, 262, 100, 20, 40, "#6f9a5a", 9, 4) + path("M0 96C60 90 90 104 130 100C200 94 250 104 300 96V150H0Z", "#c8943c") + path("M0 110C40 104 70 118 96 112C110 122 90 132 110 150H0Z", "#7fa84a") + path("M0 118C30 112 60 124 80 150H40C30 136 14 130 0 130Z", "#3a5a9a") + path("M90 110C130 118 110 134 140 150H110C100 136 80 124 90 110Z", "#4a7ac0") + fit("shapes.bear", 88, 132, w=36) + put(bison(INK), BISON, 212, 130, w=46) + put(bison(INK), BISON, 172, 124, w=30) + g(jet, 272, 14, 1)


plate("Greater Yellowstone Coalition", "#ecedee", geyser, H(INK, 144, 149, 24, 28, OLDSERIF, "700"), dict(fill=INK, x0=70, x1=232, y=42, h=66, s=6), T("WILD YELLOWSTONE", 12, "#3a6ab0", 140, x=150, y=37, family=OLDSERIF), low=True)


def grizwolf(k):
    bear = path("M-4 150C-2 100 0 70 10 50C4 38 12 24 24 28C34 18 54 20 60 30C72 28 76 40 70 48L78 74C82 84 76 92 66 90C64 104 70 126 68 150Z", "#4a2f20") + path("M16 34C14 28 22 28 24 34ZM60 36C62 32 70 36 66 42Z", "#2a1810") + path("M42 60C54 58 68 66 76 78C80 88 70 92 62 88C50 84 42 74 42 60Z", "#8a5f40") + ellipse(74, 80, 6, 4.6, INK) + circle(42, 56, 2.2, INK) + circle(62, 56, 2.2, INK) + path("M14 60C10 90 10 120 16 150M26 80C22 110 26 130 30 150", "none", stroke="#6a4630", sw=3)
    return peaks(100, 300, 110, 34, 5, 6, "#a8a8a0", "#f2f0e4", "#8a8a84") + path("M80 112C160 104 230 116 300 108V150H80Z", "#8f9a7a") + spires(90, 300, 122, 5, 14, "#5f7a5a", 7, 3) + g(bear, 0, -10, 1) + put(wolf_face("#b88a68", "#5a3a2a", "#f0dcc4"), WOLFACE, 62, 118, h=74) + path("M30 150C32 138 46 134 62 146L64 150Z", "#b88a68")


plate("Grizzly & Wolf Discovery Center", [(0, "#a8b4f4"), (.6, "#d8d8f0"), (1, "#a8b090")], grizwolf, H("#3a2f3a", 194, 178, 32, 38, "'Papyrus','Optima',serif", "800", WHITE, 1.4), dict(fill=INK, x0=78, x1=228, y=42, h=66, s=6), T("Grizzly & Wolf", 16, "#f0702a", 120, x=170, y=127, family=OLDSERIF, weight="800", stroke=INK, sw=2.4) + T("Discovery Center", 16, "#f0702a", 134, x=170, y=142, family=OLDSERIF, weight="800", stroke=INK, sw=2.4), low=True)

plate("Grizzly Scholarship Association", "#2d3533", path("M0 0H40C60 20 60 50 30 60C10 60 0 50 0 40ZM10 60C40 70 60 90 56 120C40 150 0 150 0 150V60Z", "#454d4b") + "".join(path(d, "#454d4b") for d in ("M44 8L74 -6L56 34Z", "M58 40L92 34L64 64Z")) + g(path("M0 100C-6 60 -2 20 16 6C10 -6 22 -8 26 2C38 -2 54 6 52 22C58 40 56 70 60 100Z", "#4c5452") + circle(24, 22, 2.4, "#1c2422") + circle(42, 24, 2.4, "#1c2422") + ellipse(34, 38, 8, 6, "#1c2422") + path("M8 40C4 60 8 80 12 98M20 54C18 70 22 86 26 98M44 54C46 70 44 84 48 98", "none", stroke="#6a7270", sw=1.6), 236, 40, 1.1) + T("Griz", 34, "#8a1f3a", 62, x=40, y=88, family=BRUSH, stroke=WHITE, sw=2.4, rotate=-8), H(weight="800", w=162), X(76, 260, y=45, h=66), T("GRIZZLY SCHOLARSHIP ASSOCIATION", 10, WHITE, 166, x=150, y=134) + T("PROVIDING SCHOLARSHIPS FOR STUDENT-ATHLETES", 6.4, WHITE, 144, x=150, y=143, weight="400"))
