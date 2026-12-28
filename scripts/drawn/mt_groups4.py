"""Montana's sponsored plates, pages 7 and 8 of the state's list."""

import insignia as ins
import mascots
import shapes as sh
from fitted import fit
from kit import OLDSERIF, SANS, circle, g, path, rect, star
from mt import BRUSH, CON, DK, FAT, H, HAND, MY, ROUND, SCRIPT, SLAB, T, WEST_, college, holes, mt, oval, plate
from mt_groups1 import X, XD, XI
from mt_groups3 import PUP, PUSS, pup, puss
from northwest import ANGLER, BISON, BONNET, BULL, GADSDEN, INK, PLANE, RIDER, SKIER, SKULL, WHITE, WOLFACE, angler, bison, blooms, bonnet, border, bull, clouds, conifer, flag, gadsden, heart, meadow, montana, peaks, plane, put, rider, river, skier, skull, spires, stars, topo, trex, wolf_face, zia

# ------------------------------------------------------------------ page 7


plate("Heart of the Valley Animal Shelter", [(0, "#a8c8ec"), (.4, "#e4eef8"), (.7, "#c4d8ee"), (1, "#a87a3a")],
      clouds(((90, 40, 50), (200, 30, 60), (150, 80, 60)), WHITE, .8) + peaks(50, 260, 128, 116, 14, 6, "#6f86b4", "#dfe8f4") + rect(0, 126, 300, 24, "#a8743a") + meadow(0, 300, 134, "#8a5a28", 3, 8, 120) + put(pup("#26262a", "#0f0f12", WHITE, "down"), PUP, 27, 94, h=116) + put(puss("#e8a04a", "#b86a1c", "#fbeed8", "#6a9a3a"), PUSS, 274, 96, h=108),
      H("#24407a", 158, 150, 32, 37, SLAB, "800", WHITE, 1.4), XD(60, 246, y=40, h=66), T("SUPPORT", 10, WHITE, 46, x=95, y=141, family=OLDSERIF) + T("your local", 10, WHITE, 32, x=137, y=141, family=SCRIPT) + T("ANIMAL SHELTER", 10, WHITE, 78, x=195, y=141, family=OLDSERIF))

plate("Helena College", WHITE, "".join(rect(0, y, 300, 3, "#d3d5d8") for y in range(4, 150, 7)) + circle(268, 12, 44, "#f0803c") + circle(236, 74, 40, "#ee7a36") + circle(208, 126, 40, "#f0803c") + path("M0 124L20 118L40 122L60 114L92 110L120 112L146 118L176 124L210 126L240 138L270 140L300 146V150H0Z", "#2f2f32") + path("M60 114L92 110L88 126L110 134L80 140L50 132Z", "#4a4a4e") + rect(4, 3, 64, 24, WHITE, opacity=.8) + T("HELENA", 12, "#4a4a4e", 46, x=32, y=14, family=SLAB, weight="900") + star(13, 21, 5, "#4a4a4e") + T("COLLEGE", 11, "#4a4a4e", 38, x=40, y=25, family=SLAB), H(DK), XD(68, 234))

plate("Humane Society of Northwest Montana", [(0, "#a8c4e0"), (.35, "#cfdcea"), (.6, "#8fa87a"), (1, "#c4cc94")], peaks(60, 300, 78, 28, 8, 7, "#6f86a8", WHITE, "#5a7094") + spires(60, 300, 88, 4, 12, "#5f7a5a", 5, 3, 92) + path("M0 88C100 82 200 94 300 86V150H0Z", "#a8b87a") + meadow(60, 300, 148, "#c8cc8a", 3, 14, 100) + put(pup("#f0dcb8", "#c8a470", "#fbf2e2", "down"), PUP, 32, 82, h=128) + put(puss("#8a8680", "#4a4844", "#f0ece4", "#7a9ab8"), PUSS, 60, 114, h=70),
      H(WHITE, 156, 150, 31, 34, SLAB, "800", "#5a6f8a", 2.4), X(102, 260, y=42, h=66), T("SAVING HOMELESS ANIMALS", 12, WHITE, 144, x=151, y=139, family=MY, stroke="#5a6a4a", sw=2))


def choral(k):
    k.defs.append(f'<clipPath id="{k.id("st")}">{montana(18, 4, 252, 142, WHITE)}</clipPath>')
    a = rect(0, 0, 300, 150, k.lin([(0, "#f07a2c"), (.4, "#f6c84a"), (.65, "#a8c88a"), (1, "#7ab894")])) + spires(60, 280, 110, 8, 24, "#6aa884", 8, 4, 150) + path("M60 100C120 92 200 104 280 96V130H60Z", "#8ac49a") + path("M60 116C120 108 200 118 280 114V140H60Z", "#5f9a7a") + path("M56 110L100 122L130 134L120 150H60Z", "#4a8ac0") + "".join(path(f"M{x} {y}q4 -4 8 0q4 -4 8 0", "none", stroke=INK, sw=.9) for x, y in ((40, 26), (54, 34), (30, 38), (66, 28)))
    an = put(angler(INK), ANGLER, 118, 120, h=22) + fit("shapes.bear", 170, 122, w=22, c=INK) + put(bison(INK), BISON, 206, 122, w=20) + put(bull(INK), BULL, 238, 118, h=26) + put(bull(INK), BULL, 142, 119, h=22)
    return f'<g clip-path="url(#{k.id("st")})">{a}</g>' + montana(18, 4, 252, 142, "none", stroke="#f4e8c0", sw=1.4) + an + conifer(50, 72, 34, "#1f3a2a") + conifer(60, 78, 26, "#2a4a34") + fit("motifs.gull", 248, 34, w=28, c=INK)


plate("International Choral Festival", "#060606", choral, H(INK, 152, 148, 31, 34, SLAB, "700"), XI(60, 246, y=38, h=64))

plate("Jeannette Rankin Peace Center", "#a9b6e0", path("M0 108C60 108 100 104 150 114C200 124 240 142 300 144V150H0Z", "#f2bd12") + path("M0 108C60 108 100 104 150 114C200 124 240 142 300 144", "none", stroke=INK, sw=2.6) + rect(20, 98, 8, 14, WHITE, stroke=INK, sw=1.6) + rect(62, 98, 8, 14, WHITE, stroke=INK, sw=1.6) + path("M14 46C30 40 60 40 74 46C78 60 78 84 74 98C54 104 32 104 14 98C10 84 10 60 14 46Z", WHITE, stroke=INK, sw=2.4) + circle(44, 72, 24, "none", stroke=INK, sw=3.6) + path("M44 48V96M44 72L27 89M44 72L61 89", "none", stroke=INK, sw=3.6) + path("M22 126C26 140 46 144 58 132C62 126 60 118 56 118C52 128 34 132 22 126Z", WHITE, stroke=INK, sw=1) + path("M46 128L58 114M42 128L50 114M50 128L62 118", "none", stroke=WHITE, sw=2),
      H(INK, 142, 152, 31, 36, "'Gill Sans','Optima',sans-serif", "700"), XI(104, 254, y=43, h=64, s=6), T("Jeannette Rankin", 10.4, INK, 74, x=104, y=126, weight="800") + T("PEACE CENTER", 13, INK, 76, x=105, y=140, family=CON, weight="800"), low=True)

plate("Kalispell Pee Wee Baseball", WHITE, peaks(40, 260, 128, 82, 9, 5, "#8fc4e4", WHITE, "#6faad4") + "".join(conifer(x, 148, h, c) for x, h, c in ((14, 34, "#2f5f7a"), (30, 26, "#3f7a94"), (46, 30, "#2f5f7a"), (62, 20, "#5a9ab4"), (240, 24, "#3f7a94"), (256, 28, "#2f5f7a"), (276, 40, "#2f5f7a"), (292, 28, "#3f7a94"))) + path("M100 60C130 34 170 34 196 74", "none", stroke=INK, sw=1), H(INK), XI(62, 242), "".join(path(d, "none", stroke="#d8242c", sw=1.6) for d in ("M118 56C128 72 128 92 120 110M116 62l9 -2M119 70l9 -1M120 78l9 0M120 86l9 1M118 94l9 2M116 102l8 3", "M172 52C162 70 164 90 174 104M174 58l-9 -2M171 66l-9 -1M170 74l-9 0M170 82l-9 1M172 90l-9 3M175 98l-8 4")) + T("SUPPORTING YOUTH BASEBALL", 9.4, INK, 166, x=151, y=129, family=ROUND))

plate("Last Best Place Charities", "#050505", path("M8 142C6 90 14 40 50 22C90 4 160 2 200 8C224 6 240 16 252 26C262 22 270 30 266 42C276 58 294 66 296 78C292 90 274 90 262 92L246 104L252 132L262 142H224L212 118C190 112 170 112 156 118L166 134L172 142H126L114 116L92 118L84 142H52L60 120C44 116 38 126 36 142Z", "none", stroke=WHITE, sw=3.4, join="round"), H(), X(60, 236, y=42, h=66), T("LAST", 16, WHITE, 28, x=118, y=140, family=HAND) + T("BEST", 16, WHITE, 26, x=156, y=140, family=HAND) + T("PLACE", 16, WHITE, 28, x=190, y=140, family=HAND))


def beadwork(k):
    band = "".join(rect(x, y, 14, 6, "#c8342a") + rect(x + 14, y, 7, 6, "#e8c02a") + rect(x + 21, y, 7, 6, "#1f6a3a") for x in (96, 140, 206, 262) for y in (31, 116))
    return "".join(path(f"M0 {y}H300", "none", stroke="#2f2f36", sw=.8) for y in range(4, 150, 5)) + rect(60, 28, 240, 98, "#e8b82a") + rect(60, 32, 240, 90, "#2aa0cc") + band + "".join(path(f"M60 {y}H300", "none", stroke="#1f8ab4", sw=.8) for y in range(40, 114, 4)) + path("M0 120C20 100 60 130 100 150H0Z", "#c8a47a") + fit("shapes.horse_standing", 46, 100, h=96, c="#c9ccd2") + g(bonnet("#8a5a3a", WHITE, INK, "#b8342c", "#7a4a2c"), 8, 6, .84)


plate("Laurel Public Library Foundation", "#17171b", beadwork, H(), X(98, 280, y=43, h=68), T("LAUREL  LIBRARY", 13.6, WHITE, 140, x=160, y=139, family=OLDSERIF, weight="400"))

plate("Glendive Police Association", [(0, "#6a6866"), (1, "#4a4846")], peaks(0, 300, 60, 12, 6, 5, "#4a4846", None, "#3a3836", floor=70) + "".join(path(f"M{x} 104L{x + 20} {46 + (x * 7) % 24}L{x + 34} {52 + (x * 5) % 20}L{x + 60} 104Z", c) for x, c in zip(range(-20, 300, 36), ("#6f6c6a", "#5f5c5a", "#7a7774", "#565350") * 3)) + rect(0, 104, 300, 46, "#050505") + rect(0, 104, 300, 4, "#1f4a7a") + put(skull(WHITE, "#3a3836"), SKULL, 34, 74, h=58), H(w=156, weight="600"), X(72, 256), T("\"Blessed are the Peacemakers\"", 11.4, WHITE, 164, x=151, y=126, weight="500") + T("-Matthew 5:9", 7.4, WHITE, 44, x=151, y=136, weight="500"))

plate("Laurel Youth Soccer Club", [(0, "#4a7ab4"), (.25, "#a8bcd0"), (.35, "#dcb84a"), (1, "#c8942a")], clouds(((200, 14, 70), (270, 24, 50)), "#dfe6ee", .7) + meadow(0, 300, 148, "#a8741c", 3, 40, 220, 1) + meadow(0, 300, 120, "#e8c85a", 5, 40, 140, 1) + path("M130 18L300 34M126 40L300 44M124 66L300 58M122 92L300 74", "none", stroke="#6a5a4a", sw=.9) + "".join(rect(x, 24 + i * 2, 5 - i * .6, 60 - i * 8, "#5a4632") for i, x in enumerate((170, 206, 232, 252, 266))) + rect(114, 10, 14, 130, "#6a4e34") + path("M118 10V140M123 10V140", "none", stroke="#4a3420", sw=1) + g(path("M20 14L46 14L58 44L50 66L46 96L36 104L26 98L22 66L12 44Z", "#1f9a94", stroke="#0f4a4a", sw=1.4) + path("M20 18C4 24 -14 18 -20 4C-12 32 4 36 22 32ZM46 18C70 26 96 16 104 0C100 32 74 38 48 32Z", "#4a3a2c") + circle(26, 46, 5, INK) + circle(46, 46, 5, INK) + path("M32 76L36 62L40 76Z", INK) + path("M28 20L36 50L44 20M24 60L34 90", "none", stroke="#0f5a5a", sw=1.4), 6, 14, .95),
      H(), X(68, 254, y=58, h=66))

plate("EAA Chapter 517 Experimental Aircraft Association", [(0, "#a8b4dc"), (.5, "#d8dcf0"), (1, "#a4b0d8")], clouds(((60, 110, 70), (200, 120, 90), (40, 60, 50), (240, 70, 60), (140, 50, 60)), WHITE, .7) + put(plane("#f2b82a", "#8a5a14"), PLANE, 252, 32, w=92, rotate=8), T("M", 42, "#3f8fd0", 32, x=79, y=38, family=OLDSERIF, weight="900", stroke=WHITE, sw=1.6) + T("ONTANA", 31, "#3f8fd0", 122, x=158, y=38, family=OLDSERIF, weight="900", stroke=WHITE, sw=1.6), XI(74, 226, y=43, h=64, s=6), T("FLY THE BIG SKY", 13, WHITE, 122, x=150, y=142, family=SLAB, weight="900", stroke="#5a7ab8", sw=2.4), low=True)

plate("Eagle Mount Bozeman", "#fafbfd", montana(128, 117, 42, 22, DK) + g(fit("motifs.gull", 0, 0, w=20, c=WHITE), 150, 128), H(DK, weight="400"), XD(56, 246, y=40, h=66))

plate("Eastgate VFD Association", [(0, "#f2d8a8"), (.4, "#e8b05a"), (.75, "#f4e0b8"), (1, "#a87a34")], clouds(((90, 40, 70), (200, 30, 90), (260, 80, 60), (130, 100, 80)), "#fbeed4", .7) + rect(0, 138, 300, 12, "#6a5a2a") + path("M34 40C44 20 60 6 70 0H50C40 10 30 24 26 40Z", WHITE, .85) + g(path("M0 150V70C-2 50 10 40 24 38C40 38 52 48 54 66L58 100L50 104L48 150Z", "#b89a5a", stroke="#5a4420", sw=1) + path("M0 80H52V86H0ZM2 118H50V124H2ZM10 44L16 80H22L18 42Z", "#e8e04a") + path("M10 34C6 18 14 8 26 8C38 8 44 18 42 30L46 34C34 38 20 38 6 36Z", "#c8302a") + path("M26 8L28 4L32 9L34 20", "none", stroke="#8a1a1a", sw=2) + rect(14, 30, 26, 10, "#d8a47a", rx=4) + path("M4 100C20 96 40 96 56 92L58 100L6 108Z", "#8a7a5a"), 4, 8, .98) + g(path("M0 74C-4 56 4 46 20 46C34 48 40 58 40 74V96H0Z", "#c8a45a", stroke="#5a4420", sw=1) + path("M6 44C4 32 10 26 20 26C30 26 36 32 34 44Z", "#c8302a") + rect(0, 72, 40, 5, "#e8e04a"), 18, 34, .8),
      H(INK, 162, 150, 32, 37, MY, "700"), XI(88, 250, y=43, h=66, s=6.2), T("Support", 15, "#d8242c", 46, x=90, y=126, family=BRUSH, rotate=-8) + T("MONTANA FIREFIGHTERS", 16, "#d8242c", 168, x=151, y=142, family=FAT, weight="900", stroke="#7a1418", sw=.8), low=True)


def waves(k):
    d, m, l = "#0b4a5a", "#1f8ab0", "#5fc4d8"
    curl = lambda x, y, s, c, f=1: g(path("M0 40C-6 20 4 0 24 0C40 2 46 16 38 26C32 32 22 28 24 20C16 22 16 34 26 38C40 42 56 30 58 14C66 36 50 60 26 58C12 56 4 50 0 40Z", c, stroke=d, sw=1.6), x, y, s * f, s)
    return path("M0 96C20 84 30 104 44 112C60 118 76 104 92 116C104 128 90 140 110 150H0Z", m) + path("M0 110C24 104 40 128 60 128C80 130 84 140 96 150H0Z", d) + curl(30, 88, .8, l) + curl(4, 104, .9, m) + curl(52, 108, .7, m) + curl(0, 74, .5, l) + path("M300 60C286 66 282 80 290 92C276 96 270 110 280 122C268 128 266 140 276 150H300Z", m, stroke=d, sw=1.6) + curl(296, 92, .7, l, -1) + curl(300, 116, .6, m, -1) + put(sh.trout("#8a8a2a", "#e8602a", "#f2d23a"), (4, 0, 274, 64), 46, 74, w=92, rotate=-34)


plate("Ecology Project International", "#12a88c", waves, H(INK, 154, 150, 31, 36, SLAB, "400", WHITE, 1.6), X(90, 280, y=41, h=68))

plate("Elizabeth Custer Library and Museum", [(0, "#f08ac0"), (.35, "#fbd8ea"), (.6, "#f06ab0"), (1, "#c81f80")], path("M0 90C80 80 200 92 300 84V150H0Z", "#e0409a") + path("M0 104C80 96 200 110 300 100V150H0Z", "#c82a84") + path("M0 118C100 112 200 124 300 116V150H0Z", "#a81a6a") + put(rider("#5a0f3c", None), RIDER, 52, 92, h=92) + path("M46 50C44 42 52 40 54 46L58 60L50 64Z", "#5a0f3c") + rect(5, 5, 290, 140, "none", rx=8, stroke=WHITE, sw=1.4), H(INK, 154, 152, 33, 36, MY, "600", WHITE, 2.4), X(90, 276, y=43, h=68), T("WOMEN OF THE WEST", 13, WHITE, 152, x=152, y=130, family=MY, weight="500"), low=True)


def quilt(k):
    b, y = "#1f4a9a", "#e8c02a"
    blk = lambda cy: g("".join(g(path("M0 -20L-7 -11H7ZM-20 -20H-9L-20 -9Z", b) + rect(-4, -11, 8, 5, y), rotate=a) for a in (0, 90, 180, 270)) + rect(-7, -7, 14, 14, y) + rect(-4, -4, 8, 8, WHITE) + "".join(rect(x, yy, 5, 5, y) for x in (-13, 8) for yy in (-13, 8)), 29, cy)
    mid = "".join(rect(21, yy, 16, 3, c) for yy, c in ((48, y), (52, WHITE), (56, y), (94, y), (98, WHITE), (102, y)))
    return rect(9, 8, 40, 134, WHITE) + blk(30) + blk(77) + blk(122) + mid


plate("Eureka Montana Quilt Show", "#4a7ac8", lambda k: rect(0, 0, 300, 150, k.rad([(0, WHITE), (.55, "#f4f8fd"), (1, "#5a88d0")])) + quilt(k), H("#24509a", 170, 168, 28, 34, "'Bodoni 72','Didot',Georgia,serif", "900"), XI(74, 226, y=43, h=64, s=6), T("Montana Quilter", 21, "#1f4a9a", 196, x=170, y=139, family="'Cooper Black','Bodoni 72',Georgia,serif", weight="900"), low=True)


def aspens(x0, xs, h=150):
    return "".join(path(f"M{x} 0L{x + 1} {h}H{x + w}L{x + w - 1} 0Z", "#f2eee8", stroke="#a89ab0", sw=.8) + "".join(path(f"M{x + 1} {yy}q{w * .4:.0f} -3 {w * .7:.0f} 1", "none", stroke="#4a4050", sw=1.6) for yy in range(8 + x % 9, int(h), 17)) for x, w in xs)


def five_valleys(k):
    fl = lambda x, y, r, c, d: "".join(g(path("M0 0C-4 -5 -3 -10 0 -12C3 -10 4 -5 0 0Z", c, stroke=d, sw=.5), x, y, r / 12, rotate=a) for a in range(0, 360, 36)) + circle(x, y, r * .26, d)
    bed = "".join(fl(x, 134 + (x * 7) % 9, 12 + x % 5, *c) for x, c in zip(range(8, 262, 19), (("#f2c02a", "#8a5a1c"), ("#e8602a", "#7a2a14"), ("#f2d04a", "#a8701c"), ("#c83a5a", "#6a1a34"), ("#7a5ac0", "#3a2a7a")) * 3))
    bear = path("M242 150C238 110 236 70 246 48C250 34 262 30 270 38C286 40 300 50 300 66V150H284L282 116L266 118V150Z", "#2a2050") + path("M246 48L232 56L238 64L250 62Z", "#2a2050") + circle(252, 48, 1.6, "#f2d04a")
    return meadow(0, 300, 140, "#a8b84a", 3, 26, 120) + blooms(60, 30, 40, 240, 110, ("#f0e08a", "#e8d470", "#d8d86a"), 4, (6, 14)) + aspens(0, ((228, 16), (254, 14), (280, 16))) + path("M0 30L40 14L44 20L4 60L0 100V60Z", "#7a4a34") + g(path("M0 26C-4 10 6 0 18 2L26 6L20 12C24 24 18 36 6 40L-6 50Z", "#8a8a94") + path("M8 12C14 10 20 14 18 24C14 32 8 32 6 26Z", "#f2d02a") + path("M12 16L20 20L14 24Z", INK) + path("M24 5L32 7L24 9Z", INK), 26, 6, .95) + bed + bear


plate("Five Valleys Land Trust", [(0, "#f4ecc0"), (.5, "#f6e87a"), (1, "#c8c84a")], five_valleys, H("#2a1f4a", 164, 144, 33, 36, "'Papyrus','Optima',serif", "800"), dict(fill="#2a1f3a", x0=20, x1=212, y=41, h=66), T("PRESERVE THE PLACE", 13, "#2a1f4a", 124, x=146, y=142, family="'Papyrus','Optima',serif", weight="800", stroke="#f4ecc0", sw=1.6))

plate("Flathead County Search and Rescue", "#1f1f21", topo("#c8742a", .9, 9, ((70, 40), (170, 90), (270, 50)), 10, 9) + path("M2 150L14 128C22 118 20 104 12 96L0 92V24C6 10 22 10 28 22C32 28 32 36 30 42C40 46 48 60 48 74L54 96L46 100L40 86C40 96 44 104 52 110L66 122L68 128L52 126L36 116L24 134L20 150Z", "#fbfbfb"), H(), X(66, 248, y=41, h=68), T("Search and Rescue", 14.6, WHITE, 146, x=152, y=137))

plate("Flathead County Sheriff's Posse", "#303134", "".join(rect((i * 37) % 290, (i * 23) % 146, 18 + i % 3 * 10, 8, "none", stroke="#3f4044", sw=1) for i in range(46)) + rect(0, 58, 300, 26, "#1f7ac0") + rect(0, 58, 300, 4, "#1a5f98") + rect(0, 80, 300, 4, "#1a5f98") + border(14, 5, 268, 134, "#d8dade", 1.6, top=(66, 236)) + T("BACK", 11, "#14365a", 30, x=26, y=69, family=FAT, weight="900") + T("MONTANA", 5, "#14365a", 28, x=26, y=74.4) + T("BLUE", 11, "#14365a", 30, x=26, y=83.6, family=FAT, weight="900"), H(), X(80, 216, y=43, h=60, s=6.2))


@mt("Flathead Valley Community College")
def fvcc(k):
    import mt as M
    k.face = "#d5d6d8"
    navy = "#1f4a7a"
    k.add(path("M0 0H300V32L270 28L240 34L210 28L170 34L120 28L96 33L66 26L48 32L30 24L16 28L0 22Z", navy), border(14, 8, 272, 114, "#a5a7aa", 2.4, top=(60, 240), foot=(112, 200)))
    k.add(H(WHITE, 152, 150, 30, 34, MY, "700"), M.tab())
    d = path("M0 -30L24 0L0 30L-24 0Z", navy) + path("M-22 -26H22V26H-22Z", "none", stroke="#a8242c", sw=1.6) + path("M-16 0L0 -20L16 0L8 6L0 0L-8 6Z", WHITE) + path("M-14 8L0 0L14 8L0 24Z", "#a8242c")
    k.over(g(d, 44, 62, .92), T("FVCC", 14.6, navy, 42, x=44, y=101, family=OLDSERIF), M.N(k, INK, 86, 280, 41, 68), T("Flathead Valley", 12.4, navy, 92, x=156, y=129, weight="800"), T("Community College", 12.4, navy, 120, x=170, y=142, weight="800"), holes(WHITE))


def ftbc(k):
    r = circle(46, 90, 28, "#d8c08a", stroke="#a8342a", sw=2) + circle(46, 90, 20, "#c8442c") + path("M26 90H66V96H26Z", "#e8c04a") + ins.arc_text("FT. BELKNAP", 21.6, 0, 6, "#5a1f14", span=110, family=SANS, cx=46, cy=90) + T("college", 7, "#5a1f14", 24, x=46, y=95.4) + T("EST. 1984", 5, WHITE, 20, x=46, y=103)
    return montana(4, 10, 290, 126, "none", stroke="#d8e4f4", sw=1.6) + r + path("M2 90H88M8 86L2 90L8 94M82 86L90 90L82 94", "none", stroke="#a8742a", sw=1.8) + "".join(path(f"M{x} {y}C{x - 5} {y + 8} {x - 4} {y + 16} {x} {y + 20}C{x + 4} {y + 16} {x + 5} {y + 8} {x} {y}Z", "#f4ecdc", stroke="#5a2a1c", sw=.8) + path(f"M{x - 3} {y + 14}L{x} {y + 20}L{x + 3} {y + 14}Z", "#5a2a1c") for x, y in ((24, 108), (34, 114), (46, 116), (58, 114), (68, 108))) + circle(46, 82, 4.6, "#a8603a", stroke="#5a2a1c", sw=.8)


college("Fort Belknap College DBA Aaniiih Nakoda College", "#3f8fe8", "none", T("Fort Belknap College", 14, "#3a3f4a", 130, x=172, y=134, family=OLDSERIF, weight="400"), "FTBC", ftbc, number="#1a1010", x0=100, x1=262, name=T("MONTANA", 32, WHITE, 142, x=86, y=27, family=MY, weight="700"))


def fbic(k):
    sh_ = circle(34, 28, 20, "#e8c02a", stroke="#a8342a", sw=2) + path("M14 28A20 20 0 0 0 54 28Z", "#3a8a3a") + circle(34, 28, 12, "#c8302a") + put(skull(WHITE, INK), SKULL, 34, 28, w=20) + "".join(path(f"M{x} {y}l-3 10l3 6l3 -6Z", WHITE, stroke=INK, sw=.5) for x, y in ((20, 44), (28, 48), (40, 48), (48, 44)))
    chief = bonnet("#8a8684", "#e8e6e4", "#4a4846", "#6a6664", "#5a5654", "#a8a4a0")
    return sh_ + put(chief, BONNET, 28, 106, h=84) + put(chief, BONNET, 272, 112, h=78, flip=True) + "".join(put(bison("#d8242c"), BISON, x, 118, w=30) for x in (116, 154, 190)) + rect(66, 127, 168, 2.4, "#a81c24") + path("M234 124L242 128L234 132Z", "#d8242c")


plate("Fort Belknap Indian Community", "#2f3335", fbic, H("#2f3335", 158, 152, 30, 34, FAT, "900", WHITE, 2.4), X(58, 246, y=41, h=66), T("Home of the Aaniiih and Nakoda Nations", 11.4, WHITE, 170, x=152, y=142, family=CON))

plate("Fossil Rims", "#4a4d50", rect(4, 4, 292, 142, WHITE, rx=9) + topo("#c4c6c8", .7, 6, ((180, 90), (260, 60), (100, 60)), 10, 8) + peaks(14, 290, 44, 14, 14, 8, WHITE, "#d8dadc", "#4a4d50", floor=46) + border(14, 7, 272, 130, "#3a3d40", 2.4, top=(66, 232)) + path("M14 112C30 104 50 108 60 120L74 150H4V110Z", "#3a3d40") + g(path("M0 50C-2 34 14 22 34 22C50 18 64 20 72 26L96 18L82 32L104 30L86 42C88 50 82 56 74 54L64 50C58 58 60 70 58 78H50L48 62L30 60L24 78H16L18 56L6 54L-12 70Z", "none", stroke="#2a2d30", sw=2) + "".join(path(f"M{x} 26C{x - 4} 36 {x - 2} 48 {x + 4} 56", "none", stroke="#2a2d30", sw=2.4) for x in range(16, 56, 6)) + path("M62 20C56 8 66 2 76 8L78 24Z", "#2a2d30") + circle(76, 36, 3, "#2a2d30"), 12, 44, .82) + T("406", 7, "#a8aaac", 14, x=56, y=52, rotate=-30) + T("406", 7, "#a8aaac", 16, x=262, y=114, rotate=20), H(DK), XD(100, 288))


def heron():
    b = path("M26 150C10 130 0 110 4 80C10 62 28 58 34 46C24 42 20 34 26 28C36 20 52 20 60 28L114 34L60 44C52 58 46 70 48 90C50 114 46 134 54 150Z", "#6f86a0", stroke="#2a3a4a", sw=1) + path("M60 29L114 34L60 40Z", "#e8962a", stroke="#7a4a14", sw=.6) + path("M30 28C22 20 8 18 -2 22M34 26C26 14 14 10 4 10", "none", stroke="#1f2a3a", sw=3, cap="round") + path("M36 30C44 26 54 28 60 32L56 42C46 44 38 40 36 30Z", WHITE) + circle(50, 32, 2.6, "#e8c02a") + circle(50, 32, 1.2, INK)
    return b + "".join(path(f"M{10 + i * 6} {84 + i % 3 * 6}C{8 + i * 5} {104 + i * 3} {12 + i * 5} {124} {16 + i * 5} 150", "none", stroke=c, sw=1.6) for i, c in enumerate((WHITE, "#2a3a4a", "#c8d4e0", "#2a3a4a", WHITE, "#c8d4e0")))


plate("Friends of Lee Metcalf National Wildlife Refuge", [(0, "#c4dcf0"), (.4, "#f0eef4"), (.7, "#a8c4dc"), (1, "#5a7a5a")], peaks(60, 300, 74, 36, 9, 5, "#a8b0d0", "#dfe4f0") + spires(80, 300, 82, 4, 14, "#7f9a8a", 8, 3, 86) + rect(60, 84, 240, 40, "#b8d0e4") + path("M50 118C120 108 220 122 300 112V150H50Z", "#4a6a44") + meadow(40, 300, 140, "#24401f", 3, 30, 170, 1.2) + heron(), H("#3a5a44", 156, 156, 28, 34, "'Optima','Gill Sans',serif", "500"), XI(92, 276, y=42, h=66), T("WILDLIFE REFUGES", 15, WHITE, 152, x=175, y=141, weight="800", stroke="#24401f", sw=2))

# ------------------------------------------------------------------ page 8

plate("Friends of Montana PBS", [(0, "#3a1f7a"), (.35, "#5a3ab0"), (.55, "#3a9a7a"), (.78, "#5ad86a"), (1, "#0f1a14")], path("M30 0C60 40 40 80 60 110H120C100 70 110 30 90 0Z", "#8a3ac0", .35) + path("M200 0C220 40 210 80 240 110H300V0Z", "#2a2a7a", .5) + path("M0 100C80 84 200 90 300 60V116H0Z", "#7af08a", .4) + path("M0 112L24 108L40 102L60 106L90 112L140 116L200 120L250 118L300 122V150H0Z", "#0c1210"), H(), dict(fill="#2f2f3c", x0=84, x1=216, y=48, h=54, s=6.4), T("Montana", 11.4, WHITE, 44, x=134, y=141, weight="800") + circle(165, 137, 6.4, "#2a6ad8") + path("M162 141V133C168 132 170 138 164 138", "none", stroke=WHITE, sw=1.6) + T("PBS", 11.4, WHITE, 20, x=183, y=141, weight="800"))

plate("Frontier Institute", "#1f1f20", border(12, 6, 278, 138, WHITE, 3.4, top=(74, 228), foot=(106, 230)) + path("M92 140L112 122L122 128L142 106L154 118L164 124L180 114L196 108L212 124L230 140L200 134L188 122L172 130L158 126L146 120L128 134L114 132Z", WHITE) + path("M150 126C162 132 144 138 156 146H168C158 138 172 134 160 126Z", WHITE), H(WHITE, 120, 151, 29, 32, FAT, "900"), X(66, 250, y=36, h=66))

plate("Gallatin County Open Lands Board", [(0, "#eaf2f8"), (.4, "#e8dcec"), (.7, "#a8c8b4"), (1, "#8fb49a")], path("M30 44L70 26L100 36L140 22L180 38L220 24L260 34L300 26V90H30Z", "#d0b8dc") + path("M30 60C100 50 200 62 300 48V100H30Z", "#e4d4ea") + "".join(conifer(x, 104, h, c) for x, h, c in ((18, 88, "#4a8a6a"), (40, 72, "#5a9a7a"), (4, 70, "#3f7a5c"), (62, 50, "#6aa88a"), (288, 60, "#4a8a6a"), (270, 50, "#5a9a7a"))) + path("M0 98C60 84 120 112 160 124C200 132 260 116 300 104V150H0Z", "#6aa886") + path("M150 150C170 130 220 128 300 120V140C260 144 220 146 210 150Z", "#dfeaf4") + path("M0 128C40 112 60 128 90 150H0Z", "#c88a6a") + path("M0 140C40 128 50 138 70 150H0Z", "#dca888"),
      T("M", 42, "#1f7ac0", 32, x=80, y=37, family=OLDSERIF, weight="900") + T("ONTANA", 30, "#1f7ac0", 124, x=161, y=36, family="'Optima','Gill Sans',serif", weight="800"), XI(56, 262, y=56, h=42, s=5.2, chars="GCW.417"), T("OPEN LAND", 14.6, "#1f7ac0", 90, x=147, y=129, weight="800"), low=True)

plate("Gallatin River Task Force", "#5ab4e8", path("M220 56C250 54 280 46 300 50V150H200Z", "#8ad04a") + path("M80 80L130 50L160 58L190 44L240 80V104H80Z", WHITE) + path("M84 84L130 56L156 70L186 52L230 84Z", "#a8d0ec") + path("M0 100C40 80 80 84 120 108C180 140 240 128 300 104V150H0Z", "#3a4a64") + g(path("M0 22C20 2 60 -4 110 -4C170 -4 220 10 252 18L292 -4L284 26L292 56L250 34C200 46 130 54 70 46C36 42 14 34 0 22Z", "#f4f8fb", stroke="#3a4a64", sw=2) + path("M20 24C80 14 180 14 250 26C190 36 90 38 20 24Z", "#f07a6a") + path("M30 14C80 0 170 0 230 14C160 8 90 8 30 14Z", "#8ad04a") + circle(22, 16, 4, "#3a4a64") + path("M52 6C58 18 58 30 50 40", "none", stroke="#3a4a64", sw=2) + path("M110 -4L130 -20L160 -2ZM120 48L132 62L150 46Z", "#c4dcec", stroke="#3a4a64", sw=1.4), 8, 78, .98), H("#3a4a64", 152, 152, 33, 38, MY, "700"), dict(fill="#3a4456", x0=58, x1=248, y=37, h=68), T("FRIEND OF THE GALLATIN", 11.4, "#f08a5a", 110, x=152, y=138, family=CON))


def wolf(k):
    f = put(wolf_face("#7a7060", "#1c1a18", "#c8bca4", "#e8c02a"), WOLFACE, 150, 78, h=168)
    return "".join(path(f"M{x} {y}l{-16 + i % 5 * 8} 24", "none", stroke=("#8a7f6c", "#4a443a", "#a89c86", "#2a2622")[i % 4], sw=2) for i, (x, y) in enumerate(((a * 17 % 260 + 20, a * 29 % 130) for a in range(150)))) + f + rect(0, 0, 50, 150, "#2a3a24", opacity=.7) + "".join(path(f"M0 {y}L44 {y - 16}M10 {y}l6 -16M22 {y - 6}l8 -14", "none", stroke="#3f5a34", sw=1.6) for y in range(14, 160, 14)) + rect(230, 0, 70, 150, k.lin([(0, "#0c0a08", 0), (1, "#0c0a08", .95)], 0, 0, 1, 0))


plate("Foundation for Wildlife Management", "#2a2622", wolf, H(WHITE, 148, 150, 31, 34, OLDSERIF, "700"), X(60, 242, y=46, h=66))

plate("Chase Hawks Memorial Association", "#303236", border(16, 9, 270, 116, WHITE, 2.4, top=(56, 236), foot=(130, 180)) + put(mascots.bronc_rider(WHITE), (-6.3, 3, 86.3, 87), 42, 78, h=94) + g(sh.hiker(WHITE), 224, 106, .56), H(weight="700", w=154), X(90, 280, y=41, h=66), T("CHASE", 9.6, WHITE, 34, x=202, y=122, family=SLAB, weight="900") + T("HAWKS", 9.6, WHITE, 34, x=202, y=131, family=SLAB, weight="900") + T("Memorial Association", 4.6, WHITE, 46, x=208, y=138), bolts=WHITE)

plate("Chicks n Chaps", "#363436", montana(14, 6, 272, 138, "#6a5a58") + "".join(oval((i * 53) % 230 + 50, (i * 31) % 90 + 24, 30, 6, ("#7a6866", "#5a4c4a")[i % 2], opacity=.5) for i in range(16)) + g(path("M-40 -40C-50 -14 -30 2 -10 0H10C30 2 50 -14 40 -40C42 -22 28 -12 12 -12H-12C-28 -12 -42 -22 -40 -40Z", "#3a3032") + path("M-10 0L-6 80C-8 100 -2 108 0 90C2 108 8 100 6 80L10 0Z", "#8a7a74", .8), 150, 40, 1.05), T("MONTANA", 34, WHITE, 154, x=152, y=31, family=OLDSERIF, weight="400"), X(70, 230, y=41, h=66), T("Big Sky", 10, "#d8ccc8", 36, x=50, y=26, family=SCRIPT, rotate=-14) + T("ChicksnChaps.Org", 5.4, WHITE, 42, x=206, y=129) + path("M225 128C221 122 229 122 225 128L221 139M225 128L229 139", "none", stroke="#e84a9a", sw=1.6))


def flathead(k):
    hill = path("M0 60C40 44 90 56 140 60C200 50 260 60 300 52V90H0Z", "#5a7ab4") + path("M0 76C40 60 80 70 120 78L60 96H0Z", "#c8c04a") + path("M200 78C240 66 280 70 300 74V100H220Z", "#6a9a4a") + path("M0 78C100 86 200 84 300 88V120H0Z", "#4a7ac8") + path("M0 100C80 92 200 108 300 98V150H0Z", "#3f7a3f") + blooms(90, 0, 104, 300, 148, ("#5a9a4a", "#2f6234", "#7ab45a", "#c85a7a"), 4, (2, 4))
    branch = path("M300 14C270 16 250 24 236 34M280 16L276 34M262 22L256 38M292 16L294 40", "none", stroke="#6a4a2a", sw=2) + "".join(circle(x, y, 5, "#d8302a") + circle(x - 1.4, y - 1.4, 1.3, "#f4a08a") for x, y in ((256, 42), (276, 38), (292, 46), (240, 38), (286, 26))) + "".join(oval(x, y, 7, 3, "#4a8a3a", rotate=r) for x, y, r in ((248, 26, 30), (268, 14, -20), (290, 8, 20), (270, 28, 60)))
    bird = g(path("M0 20C-2 6 10 -2 18 4L26 8L18 10C20 22 12 30 4 32L-6 44Z", "#f2c83a", stroke="#4a3a1c", sw=.8) + path("M4 32L-6 44L0 20C4 18 8 22 6 30Z", INK) + circle(16, 6, 3, "#e8502a"), 22, 10, .8)
    return hill + branch + path("M0 44C20 36 40 34 60 36", "none", stroke="#6a4a2a", sw=2) + bird


plate("Citizens for a Better Flathead", [(0, "#a8b8ec"), (.4, "#e4ecf8"), (1, "#8fb4dc")], flathead, H("#d8245a", 172, 152, 30, 34, SLAB, "900", INK, 2.6), XI(74, 232, y=42, h=66, s=6), T("Flathead Lake", 25, "#f2e02a", 168, x=90, y=139, weight="800", stroke=INK, sw=3) + T("Keep it", 18, WHITE, 70, x=222, y=126, family=BRUSH, stroke="#2a4a9a", sw=3) + T("Blue", 18, WHITE, 44, x=210, y=144, family=BRUSH, stroke="#2a4a9a", sw=3))


def balanced(k):
    jeep = path("M0 30V14L6 12L10 0H30L34 12H40V30Z", "#2a2c30") + rect(12, 3, 16, 9, "#a8b8c8") + "".join(rect(x, 16, 2, 10, "#8a8c90") for x in (14, 18, 22, 26)) + circle(7, 18, 3, "#e8e4c8") + circle(33, 18, 3, "#e8e4c8") + rect(2, 28, 9, 10, INK) + rect(29, 28, 9, 10, INK)
    strip = "".join(rect(x, 116, 42, 26, c) for x, c in ((30, "#4a8ac0"), (72, "#5a7a3a"), (114, "#c89a5a"), (156, "#8a6a4a"), (198, "#a88a5a")))
    return peaks(0, 300, 84, 26, 9, 5, "#7f9ac0", WHITE, "#5f7ca8") + rect(0, 90, 300, 60, WHITE) + oval(150, 74, 120, 44, WHITE, opacity=.75) + path("M0 116C10 104 24 108 30 116V142H0Z", "#3f7a3a") + strip + fit("shapes.bear", 90, 130, w=26) + fit("motifs.moto", 128, 130, h=20, c=INK) + put(skier("#d8342c", "#2b2f3a"), SKIER, 16, 58, h=32) + g(path("M0 10L10 4L24 6L30 12L24 16H4Z", "#d8342c") + rect(0, 16, 30, 2, INK), 4, 78, .8) + g(jeep, 262, 78, .95) + fit("shapes.deer_head", 282, 18, h=36, c="#6a4a2a", antler="#4a3420") + circle(280, 54, 10, "#6a8a3a") + river([(50, 118), (44, 128), (56, 142)], 8, 14, "#a8d0ec")


plate("Citizens for Balanced Use", "#6fa8dc", balanced, T("Montana", 37, "#2a7a5a", 140, x=130, y=32, family=ROUND, weight="800", stroke=WHITE, sw=2.4) + T("Share", 17, "#3a3a4a", 42, x=30, y=26, family=SCRIPT, rotate=-24) + T("Enjoy", 17, "#3a3a4a", 42, x=230, y=22, family=SCRIPT, rotate=20), XD(56, 244, y=40, h=66), low=True)


def color_bison(k):
    c = ("#e8502a", "#2a7ad8", "#d83a8a", "#f2a02a", "#3ab0a0", "#7a3ac0", "#f2d84a", "#c8302a")
    k.defs.append(f'<clipPath id="{k.id("b")}">' + path("M-4 34C8 14 28 6 48 10C62 8 74 18 77 32C84 44 88 58 87 74C90 86 88 98 80 104C74 110 68 110 63 107C62 122 54 138 42 150H-4Z", WHITE) + "</clipPath>")
    streak = "".join(path(f"M{100 + (i * 41) % 200} {10 + (i * 29) % 136}h{20 + i % 5 * 9}", "none", stroke=("#1f5ac0", "#2a8ad8", "#0f2f7a")[i % 3], sw=4 + i % 3, cap="round", opacity=.7) for i in range(44))
    return streak + stars(20, 90, 0, 240, 40) + g(f'<g clip-path="url(#{k.id("b")})">' + rect(0, 0, 90, 150, "#8a3a6a") + blooms(260, 0, 4, 84, 146, c, 6, (3, 7)) + "</g>" + path("M34 40C20 34 16 20 24 8C28 20 38 26 48 30ZM72 32C82 30 86 20 82 10C92 20 90 36 78 42Z", "#f0482c", stroke="#1c1c2a", sw=1.4) + path("M44 58C50 54 56 55 60 59C56 63 48 63 44 58ZM74 58C78 54 82 55 84 58C82 62 77 62 74 58Z", INK) + path("M62 92C68 86 80 86 84 92C82 100 66 101 62 92Z", "#1c1c2a") + "".join(path(f"M{x} {y}c-3 14 -8 22 -14 30", "none", stroke="#1c1c2a", sw=1.6, cap="round", opacity=.6) for x, y in ((18, 56), (30, 74), (40, 88), (52, 104), (14, 92), (26, 112))), 0, 14, .88)


plate("City of Laurel", "#071028", color_bison, H(weight="700"), X(80, 262, y=43, h=66), T("LAUREL  PARKS", 14, WHITE, 128, x=152, y=141, family=OLDSERIF, weight="400"))


def zoo(k):
    tower = g(path("M0 40V16L8 0L16 16V40Z", WHITE, stroke="#4a5a6a", sw=.8) + path("M0 16L8 -8L16 16Z", "#4a7a9a") + circle(8, 24, 3, "#c8a04a"), 46, 24, .9)
    trees = blooms(120, 0, 78, 300, 148, ("#4a8a3a", "#7ab04a", "#e8b82a", "#3f7a34", "#c8d04a", "#e8d04a"), 7, (4, 9))
    return peaks(0, 300, 50, 30, 6, 4, "#5a8ab0") + path("M0 50C80 24 200 34 300 26V90H0Z", "#c8c04a") + path("M160 40C200 24 260 28 300 34V90H160Z", "#e0b83a") + tower + path("M126 54L133 24L140 54Z", "#c8602a") + rect(126, 54, 14, 18, "#d8885a") + trees + "".join(path(f"M{x} {y}l12 -9l12 9v14h-24Z", c, stroke="#5a4a2a", sw=.6) for x, y, c in ((26, 82, "#f2ecc8"), (176, 84, "#e8d8a8"), (76, 90, "#f4e4c0"))) + conifer(248, 106, 98, "#2f6a4a") + rect(290, 26, 8, 40, "#c8764a") + put(sh.bear_head("#1c1a1c", "#a8845a"), (3, 3, 54, 55), 8, 62, w=36) + path("M0 80C14 80 20 100 18 150H0Z", "#1c1a1c") + path("M190 150C210 128 260 130 300 118V150Z", "#a8d4e4") + path("M24 0L40 18M12 0L20 16M40 0L30 14", "none", stroke="#2f5a2c", sw=2)


plate("City of Missoula Parks & Recreation Department", [(0, "#4a9ad8"), (.4, "#a8d4ec")], zoo, H(WHITE, 156, 150, 28, 32, ROUND, "800", INK, 3), X(74, 226, y=42, h=66, s=6.2, edge="#2f5a2c", ew=.6), T("ZOO  CITY", 13, WHITE, 146, x=150, y=145, family=ROUND, stroke="#2f5a2c", sw=2), low=True)

plate("Clark Fork Coalition", [(0, "#e8c8a0"), (.4, "#d8b8d0"), (1, "#c8a8d8")], peaks(0, 300, 60, 22, 6, 5, "#c898b8") + path("M200 30L250 10L300 26V80H180Z", "#6a4a7a") + rect(0, 66, 300, 84, "#dcc8ec") + "".join(path(f"M{60 + (i * 37) % 180} {74 + i * 5}h{30 + i % 3 * 16}", "none", stroke=(WHITE, "#b898d0")[i % 2], sw=2.4) for i in range(15)) + blooms(90, 0, 10, 50, 140, ("#c8902a", "#e8b83a", "#8a6a2a", "#5a6a2a"), 3, (4, 8)) + blooms(70, 256, 30, 300, 140, ("#e8a82a", "#f2c83a", "#a86a2a"), 5, (4, 8)) + path("M0 116C20 108 40 120 56 150H0Z", "#4a3a2a") + path("M52 138C54 126 66 122 74 128C80 130 80 136 76 140L56 144Z", "#6a4020"), H("#3a1a4a", 170, 152, 31, 36, OLDSERIF, "500"), dict(fill="#24101c", x0=62, x1=246), T("Rivers", 20, "#3a1a4a", 60, x=152, y=141, family=OLDSERIF, style="italic", weight="500"), low=True)

plate("Cody Dieruf Benefit Foundation", "#fbfbfb", topo("#d5d6d8", .7, 8, ((110, 60), (210, 90), (280, 30)), 11, 8) + rect(0, 0, 60, 150, "#333437"), H(DK), XD(88, 270), T("406", 40, WHITE, 92, x=45, y=76, family=FAT, weight="900", rotate=-90) + T("BREATHINISBELIEVIN.ORG", 9.6, DK, 154, x=152, y=140, family=FAT))


def local(k):
    peas = "".join(g(path("M0 0C10 -14 34 -14 44 0C34 10 10 10 0 0Z", "#3f8a34", stroke="#1f4a1c", sw=1) + "".join(circle(x, -2, 4, "#7ac04a") for x in (12, 21, 30)), x, y, s, rotate=r) for x, y, s, r in ((6, 60, .9, 60), (38, 100, .9, 30), (20, 116, 1, 70), (60, 126, .8, 10), (4, 20, .8, 40)))
    pinks = "".join(circle(x, y, 5, "#e88ac0") + circle(x + 4, y - 3, 4, "#f8d0e4") for x, y in ((62, 40), (70, 50), (92, 128), (106, 132), (118, 126), (226, 126), (240, 132), (254, 124), (268, 130)))
    return rect(0, 0, 300, 150, "#f0a818") + path("M6 10L60 6L292 4L286 130L296 144L8 146Z", k.lin([(0, "#6ab4e4"), (.5, "#a8d8f0"), (.7, "#6a9a5a"), (1, "#3f7a34")])) + peaks(60, 290, 84, 46, 7, 5, "#7a8a8a", WHITE) + path("M50 84C120 76 220 88 290 80V128H50Z", "#5a9a4a") + blooms(120, 4, 6, 64, 146, ("#2f7a2c", "#4a9a3a", "#1f5a24"), 5, (4, 9)) + blooms(80, 60, 118, 290, 146, ("#2f7a2c", "#4a9a3a", "#6ab04a"), 6, (3, 6)) + peas + pinks + g(fit("motifs.honeybee", 0, 0, h=44), 30, 78, 1, rotate=20)


plate("Community Food and Agriculture Coalition", "#f0a818", local, H(), X(90, 272, y=42, h=66), T("LOCAL", 17, WHITE, 60, x=176, y=142, family=SLAB, weight="900", stroke="#4a6a1c", sw=2))


def bigfork(k):
    br = "".join(path(f"M{x} 40V104M{x} 40L{x + 26} 104M{x + 26} 40L{x} 104", "none", stroke="#c8dce8", sw=1.4) for x in range(66, 250, 26)) + path("M66 40H250M66 104H250", "none", stroke="#c8dce8", sw=2.4)
    return peaks(60, 300, 44, 22, 8, 5, "#7f86c0", WHITE) + spires(60, 280, 70, 12, 30, "#2f7a5a", 8, 3, 110) + rect(60, 70, 230, 42, "#3f8a6a") + br + rect(0, 108, 300, 42, "#4ab0c8") + "".join(path(f"M{40 + (i * 43) % 220} {112 + i * 3}h{20 + i % 4 * 9}", "none", stroke=("#c8ecf4", "#2a8aa8")[i % 2], sw=1.6) for i in range(12)) + aspens(0, ((18, 18), (50, 14), (2, 10))) + blooms(110, 248, 30, 300, 146, ("#f2d02a", "#e8b81c", "#f4e05a"), 7, (3, 7)) + blooms(50, 0, 112, 100, 148, ("#e87a3a", "#4a9a4a", "#f2c83a", "#8a5ab0"), 5, (3, 6)) + blooms(16, 0, 0, 80, 20, ("#f2d02a", "#a8c83a"), 3, (3, 6))


plate("Community Foundation for Better Bigfork", "#5ab0e8", bigfork, H("#1c1c3a", 138, 150, 28, 32, SLAB, "800"), dict(fill="#1f1f34", x0=76, x1=226, y=42, h=64, s=6), T("BIGFORK", 16, "#12122a", 108, x=149, y=128, family=SLAB, weight="900") + T("\"Far from the common place\"", 9.6, "#12122a", 132, x=150, y=140, family=OLDSERIF, style="italic"))


def compassion(k):
    words = (("GREAT", 40, 7), ("FALLS", 46, 7), ("BILLINGS", 54, 8), ("FORSYTH", 61, 6), ("MISSOULA", 78, 8), ("BOZEMAN", 94, 7), ("KALISPELL", 100, 5), ("HELENA", 114, 10), ("BUTTE", 122, 7), ("LIBBY", 129, 6))
    return stars(40, 0, 0, 236, 60, seed=5) + path("M28 20L52 26L60 38L78 34M180 20L200 30L196 50L214 60", "none", stroke="#6a6a70", sw=.6) + "".join(path(f"M{x} 150L{x + 26} {104 + i % 3 * 8}L{x + 54} 150M{x + 26} {104 + i % 3 * 8}L{x + 20} 128L{x + 32} 140", "none", stroke="#4a4a50", sw=1) for i, x in enumerate(range(-10, 230, 34))) + rect(238, 0, 62, 150, "#f4f4f4") + topo("#d5d6d8", .6, 4, ((270, 70),), 7, 9).replace("<path", f'<path clip-path="url(#{k.id("r")})"') + "".join(T(w, s, INK, min(44, len(w) * s * .62), x=268, y=y + 6, family=FAT) for w, y, s in words) + heart(270, 16, 12, "#d8d8da")


@mt("Compassion Montana")
def compassion_mt(k):
    from mt import N, tab
    k.face = "#070709"
    k.defs.append(f'<clipPath id="{k.id("r")}">{rect(238, 0, 62, 150, WHITE)}</clipPath>')
    k.add(compassion(k), H(), tab())
    k.over(N(k, WHITE, 42, 224, 39, 66))


plate("Council on Wildlife and Fish", "#050505", zia(150, 122, 9, WHITE, "#050505", .2, 1.6) + "".join(path(f"M{x} {y}" + "".join(f"q7 -5 14 0q7 5 14 0" for _ in range(2)), "none", stroke=WHITE, sw=2) for x in (76, 168) for y in (118, 126)), H(w=162), X(58, 242, y=36, h=64))

plate("Creating Community Montana", "#050505", g(trex("#5a5a5e", "#050505"), 0, 38, 1.05).replace("#5a5a5e", "#6a6a6e") + path("M92 136L120 134L136 128L146 120L152 126L160 124L172 134L206 136Z", WHITE), T("MONTANA", 34, WHITE, 152, x=150, y=30, family=FAT, weight="900") + T("MONTANA", 34, "#050505", 152, x=150, y=30, family=FAT, weight="900").replace('fill="#050505"', 'fill="none" stroke="#050505" stroke-width=".8"'), X(98, 284))


def custer(k):
    man = path("M0 96C2 70 12 62 26 60L24 52C16 46 16 34 20 28H50C52 38 48 50 42 54L42 60C58 62 66 74 68 96Z", "#3a2a24") + path("M2 28C16 22 50 20 68 26C54 32 50 30 48 30H20C16 30 8 32 2 28Z", "#2a1c18") + path("M16 24C16 8 26 2 34 4C44 2 52 10 52 24Z", "#2a1c18") + path("M22 30H46C46 40 42 50 34 50C26 50 22 40 22 30Z", "#d8b8a4") + path("M24 40C30 38 38 38 44 40C44 50 40 56 34 58C28 56 24 50 24 40Z", "#8a5a3c") + "".join(circle(x, y, 1.6, "#e0c08a") for x in (28, 40) for y in (68, 76, 84))
    chief = path("M0 96C4 74 14 64 28 60L26 50C18 40 20 22 32 20C46 20 50 36 44 50L44 60C58 64 64 76 66 96Z", "#4a342a") + path("M24 30C26 22 40 20 44 30C46 42 42 52 34 52C28 52 22 42 24 30Z", "#a87a60") + path("M22 34C20 50 16 66 18 84L24 84C24 66 26 50 26 40ZM46 34C48 50 52 66 50 84L44 84C44 66 44 50 43 40Z", "#1c1210") + path("M32 20L22 -10L28 -12L36 18ZM36 20L38 -14L44 -12L40 20Z", "#f0e4dc", stroke="#5a3a30", sw=.7)
    run = "".join(g(sh.horse_running("#a87a70"), x, y, .56) for x, y in ((84, 100), (130, 106), (176, 98)))
    return peaks(0, 300, 118, 90, 9, 6, "#d8b8ae") + run + g(man, -4, 62, .94) + g(chief, 240, 62, .94)


plate("Custer Battlefield Museum", [(0, "#c8a094"), (.4, "#f4e8e2"), (1, "#c89c90")], custer, H("#5a3428", 168, 152, 28, 34, WEST_, "900"), XD(60, 248, y=40, h=64), T("CUSTER BATTLEFIELD MUSEUM", 10.4, "#4a2418", 126, x=149, y=130, family=OLDSERIF) + T("www.custermuseum.org", 7, "#4a2418", 74, x=149, y=139, family=OLDSERIF))

college("Dawson Community College", "#b8383c", "#1f1f22", rect(100, 118, 26, 25, "#b8383c") + T("D", 26, WHITE, 19, x=113, y=139.6, family=SLAB, weight="900") + T("AWSON", 19, INK, 78, x=167, y=136, family=OLDSERIF, weight="500") + T("COMMUNITY COLLEGE", 5.6, "#b8383c", 72, x=172, y=144) + "".join(T(c, 19, "#b8383c", 15, x=x, y=y, family=SLAB, weight="900") for c, x, y in (("D", 21, 71), ("C", 33, 91), ("C", 43, 111))), "", x0=88, x1=278, foot=(100, 214), name=T("MONTANA", 32, WHITE, 142, x=83, y=27, family=FAT, weight="900"))


def deap(k):
    cols = ("#f8dc8a", "#f4b8b0", "#c8e0b0", "#a8d4ec", "#f2a8c8", "#fbe8b8")
    o = ""
    for i in range(7):
        for j in range(4):
            x, y = i * 46 - 8, j * 34 - 6
            o += path(f"M{x} {y}h17c-6 -9 18 -9 12 0h17v12c9 -6 9 16 0 10v12h-17c6 9 -18 9 -12 0h-17v-12c-9 6 -9 -16 0 -10Z", cols[(i * 2 + j * 3) % 6], stroke="#c89a8a", sw=.8)
    arch = path("M0 124C60 100 240 100 300 124", "none", stroke="#6a86a8", sw=3) + path("M0 132H300", "none", stroke="#6a86a8", sw=2.4) + "".join(path(f"M{x} 132V{round(124 - 18 * (1 - ((x - 150) / 150) ** 2), 1)}", "none", stroke="#6a86a8", sw=1) for x in range(10, 300, 14))
    return o + rect(0, 126, 300, 24, "#f2d8a0") + arch


plate("DEAP: Developmental Educational Assistance Program", "#fbf0d0", deap, H(INK, 146, 150, 30, 34, "'Gill Sans','Optima',sans-serif", "700"), XI(66, 240, y=40, h=62), "".join(T(w, 13, "#2f7ac0", x=29, y=y, family=HAND) for w, y in (("Focus", 24), ("on", 45), ("Autism", 66))) + T("BUILDING         BRIDGES", 9.6, INK, 118, x=142, y=134, family=HAND) + T("FOR BETTER TOMORROWS", 9.6, INK, 120, x=142, y=145, family=HAND))

plate("DeliverFund", "#14294a", "".join(path(f"M{x} 0L{x + 2} {90 + (x * 7) % 50}L{x + 9} {80 + (x * 5) % 60}L{x + 11} 0Z", "#4a5f80") for x in (22, 40, 58, 76)) + "".join(star(96 + i % 3 * 18, 14 + i * 9, 4, "#4a5f80") for i in range(9)) + path("M264 84V74C264 66 280 66 280 74V84H275V76C275 72 269 72 269 76V84Z", WHITE) + path("M252 76L292 73V76L252 80Z", "#d8242c"), H(w=154), X(62, 238, y=43, h=66), T("END HUMAN TRAFFICKING", 11.4, WHITE, 150, x=150, y=128, family=CON) + T("DELIVERFUND.ORG", 9, WHITE, 80, x=150, y=140, weight="800"), bolts=WHITE)


def dtmt(k):
    return peaks(0, 300, 84, 38, 9, 4, "#1f1f22", "#3a3a3e") + spires(0, 300, 104, 8, 24, "#141416", 7, 3, 110) + topo("#26262a", .6, 5, ((200, 110),), 8, 9) + border(12, 7, 276, 136, WHITE, 2.4, top=(66, 236), foot=(116, 118)) + put(gadsden(WHITE, "#0c0c0e"), GADSDEN, 36, 84, h=74) + "".join(T(t, 6, WHITE, x=36, y=y) for t, y in (("406", 80), ("1776", 96), ("1889", 109)))


plate("Don't Tread on MT", "#0c0c0e", dtmt, H(w=156, weight="600"), X(82, 266, y=39, h=68), T("DON'T TREAD ON MT", 14, WHITE, 150, x=152, y=124, family=CON, weight="800"))

plate("Dress for Success", [(0, "#f6f6f8"), (1, "#d8d6d8")], f'<g transform="translate(-10 -8) skewY(24) skewX(-10)">{flag(0, 0, 100, 150, "#c82a34", WHITE, "#24407a", n=(5, 5), canton=.66)}</g>' + border(60, 12, 226, 110, "#d0303a", 2, top=(74, 222)), H("#d0303a", 154, 150, 31, 37, MY, "700"), XD(96, 284, y=38, h=66))
