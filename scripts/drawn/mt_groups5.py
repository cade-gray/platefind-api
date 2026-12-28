"""Montana's sponsored plates, pages 9 and 10 of the state's list, with the two
from those pages that keep an older row's name."""

import insignia as ins
import shapes as sh
from fitted import fit
from kit import OLDSERIF, circle, g, path, rect, star
from mt import BRUSH, CON, DK, FAT, H, HAND, MY, ROUND, SCRIPT, SLAB, T, WEST_, college, oval, plate
from mt_groups1 import X, XD, XI, bitterroot
from mt_groups3 import PUP, PUSS, pup, puss
from northwest import BISON, BONNET, BULL, GADSDEN, GRIZ, HEADFRAME, HOWL, INK, RIDER, WHITE, bison, blooms, bonnet, border, bull, clouds, conifer, flag, gadsden, griz, headframe, heart, horse, howl, montana, packer, peaks, put, rider, spires, stars, topo

# ------------------------------------------------------------------ page 9

plate("Ducks Unlimited", "#2e2b2d", "".join(path(f"M{40 + i * 9} {26 - i * .6}C{110 + i * 7} {30 + i * 2} {170 + i * 4} {60 + i * 3} {190 + i * 3} {104 + i * 2}L{180 + i * 3} {106 + i * 2}C{150 + i * 5} {70 + i * 3} {100 + i * 7} {42 + i * 2} {40 + i * 9} {32 - i * .6}Z", ("#6a5448", "#4a3c36")[i % 2], .8) for i in range(9)) + path("M200 96L240 104L236 130L206 122Z", "#23306a") + path("M190 92C200 100 200 110 214 116L236 128", "none", stroke="#b8b4b0", sw=2) + g(path("M22 58C4 48 2 18 24 8C40 2 54 12 56 24C66 26 74 32 80 40C68 40 60 40 52 38C50 48 44 54 46 62M12 60C2 44 2 20 20 6", "none", stroke=WHITE, sw=3, cap="round") + circle(42, 22, 2, WHITE) + path("M56 24C52 30 52 34 52 38", "none", stroke=WHITE, sw=1.6), 10, 48, .92), H(w=144), X(108, 284, y=42, h=66), T("DUCKS UNLIMITED", 15, WHITE, 152, x=150, y=141, family="'Optima','Gill Sans',serif", weight="500"))


def bigsky(k):
    return peaks(0, 300, 82, 60, 8, 6, "#a8c0dc", WHITE) + path("M84 82L112 40L126 30L138 34L160 58L200 80L230 72L300 66V150H0V84Z", "#f2f7fc") + path("M126 30L138 34L160 58L148 60L134 46L128 60L114 56Z", "#c4d6ea") + spires(0, 70, 96, 10, 24, "#4a6a7a", 7, 4, 98) + spires(200, 300, 92, 4, 10, "#6a8a9a", 9, 4, 94) + path("M0 96C80 88 200 104 300 90V150H0Z", WHITE) + path("M10 34L28 6L38 14L48 8L62 34Z", "none", stroke=WHITE, sw=1.6) + path("M26 34L34 18L42 34M30 22L48 28", "none", stroke=WHITE, sw=2) + T("BIG·SKY", 13, WHITE, 58, x=36, y=45, family=SLAB, weight="900") + T("SKI EDUCATION FOUNDATION", 4.6, WHITE, 58, x=36, y=51) + circle(270, 20, 13, "#4ab0e4") + path("M258 26L266 14L270 20L274 16L282 26A13 13 0 0 1 258 26Z", WHITE) + T("BIG SKY", 7.4, WHITE, 30, x=270, y=39.6) + T("MONTANA", 5.6, WHITE, 28, x=270, y=46)


plate("Big Sky Ski Education Foundation", [(0, "#1f5a9e"), (.5, "#5a94cc"), (1, WHITE)], bigsky, H(), XI(72, 232, y=49, h=66, s=6), T("BIGGEST SKIING IN AMERICA®", 12.4, INK, 204, x=137, y=134), low=True)

plate("Big Sky Youth Empowerment", "#fbfbfd", peaks(0, 300, 84, 20, 11, 9, "#eceef4", None, "#c4c8d8") + spires(0, 60, 110, 20, 44, "#d5d8e2", 13, 3, 114) + spires(236, 300, 110, 20, 44, "#d5d8e2", 13, 4, 114) + "".join(path(f"M{x} {y}q10 -8 22 -2q10 -6 18 4", "none", stroke="#9aa0b0", sw=1) for x, y in ((10, 126), (240, 124), (60, 132), (200, 134), (30, 110), (256, 106))) + path("M116 150C114 130 118 118 128 118C138 118 140 130 136 150ZM156 150C152 130 156 112 166 112C176 112 180 126 176 150Z", "#4a4c5a", stroke=INK, sw=1) + path("M120 134H136M158 130H176", "none", stroke=WHITE, sw=2) + path("M0 60L84 142M300 58L212 142", "none", stroke="#2a2c34", sw=2.4) + path("M-2 58L14 74M302 56L286 72", "none", stroke="#6a6c78", sw=5), H("#1c1c20", weight="600"), XI(58, 240))


def deyoung(k):
    cols = ("#e87a2a", "#f2a84a", "#c84a2a", "#2a9a9a", "#a8dcd0", "#6a8a3a", "#f4d8a0")
    q = "".join(path(f"M{(i * 61) % 300 - 20} {(i * 37) % 150}C{(i * 61) % 300 + 20} {(i * 37) % 150 - 30} {(i * 61) % 300 + 50} {(i * 37) % 150 + 30} {(i * 61) % 300 + 90} {(i * 37) % 150}C{(i * 61) % 300 + 50} {(i * 37) % 150 + 44} {(i * 61) % 300 + 20} {(i * 37) % 150 - 10} {(i * 61) % 300 - 20} {(i * 37) % 150}Z", cols[i % 7], .75) for i in range(26))
    spots = "".join(oval(x, y, 9, 11, "#8a1f1a", stroke="#f2b04a", sw=2.4) for x, y in ((250, 22), (276, 14), (292, 40), (262, 50), (284, 66), (254, 80), (276, 94), (294, 104), (258, 112), (280, 128)))
    fly = g(oval(12, 6, 12, 3.4, "#2a4a3a") + path("M8 4C4 -8 14 -14 22 -8L16 4ZM0 6L-12 0M0 6L-12 6M2 8L-8 14M18 8L24 16M12 9L12 17", "#a8c4b4", stroke="#1c2a24", sw=1), 26, 16, 1)
    return path("M0 0H120C90 40 50 60 40 100L30 150H0Z", "#9fd8d4") + q + rect(200, 0, 100, 150, "#3a9a8a", opacity=.35) + spots + fly + T("DeYOUNG", 14, "#3a2a1c", 46, x=30, y=138, family=HAND, rotate=-3)


plate("Bighorn River Alliance", "#e8a45a", deyoung, H("#2a2f33", 154, 150, 31, 36, "'Optima','Gill Sans',sans-serif", "700", "#f4e4c4", 1.6), XD(58, 246, y=46, h=66), T("WILD TROUT", 25, "#1f2428", 160, x=152, y=143, family="'Optima','Gill Sans',sans-serif", weight="700", stroke="#f4e4c4", sw=2.4))

plate("Billings Christian School Education Foundation", [(0, "#7f98b4"), (.35, "#dfe6ee"), (.6, "#a8b8c8"), (1, "#5a7a4a")], clouds(((60, 30, 60), (180, 50, 80), (260, 24, 60)), WHITE, .6) + peaks(0, 150, 124, 86, 6, 5, "#3f5f86", "#dfe8f2", "#2f4a6c") + path("M130 118C180 100 220 112 300 114V150H110Z", "#2f4a34") + path("M0 124C60 116 140 126 300 122V150H0Z", "#5f7a3a") + path("M96 126L70 150H124L104 126Z", "#c8a87a"), H(WHITE, 128, 150, 30, 34, SLAB, "800", "#5a6f8a", 1), XD(58, 246, y=36, h=68), T("God's Country", 24, WHITE, 130, x=222, y=136, family=BRUSH, stroke="#2a3a2c", sw=1.4))


def magic(k):
    return stars(14, 0, 30, 300, 56, "#f4e8a0", 4, (.8, 1.8)) + "".join(star(x, y, 5, "#fbf4c8", points=4) for x, y in ((14, 60), (52, 50), (86, 44), (226, 50), (240, 22))) + path("M0 60L10 52L16 62L30 54L40 66L56 62L66 76L78 74L84 88V150H0Z", "#0c0a10") + path("M80 92L120 84L170 70L200 76L230 58L262 64L300 54V150H80Z", "#1f8ae0") + path("M0 112C40 100 90 112 130 118C180 126 230 118 300 128V150H0Z", "#e8782a") + path("M0 126C60 116 100 134 160 134C220 134 260 128 300 138V150H0Z", "#b84a1c") + path("M60 106C100 98 140 112 170 108", "none", stroke="#f2b84a", sw=2) + path("M110 128C160 120 220 146 300 134V146C220 150 150 146 110 134Z", "#2a9ae8")


plate("Billings City Council", [(0, "#3a1a6a"), (.25, "#5a3a9a"), (.4, "#f2e02a"), (.7, "#c8d84a"), (1, "#2a8ad8")], magic, H("#c8642a", 156, 160, 34, 40, WEST_, "900", "#3a1408", 3), XI(76, 226, y=49, h=62, s=6), T("BILLINGS", 22, "#d8782a", 78, x=42, y=43, family=WEST_, weight="900", stroke="#3a1408", sw=2.4, rotate=-10) + T("THE MAGIC CITY", 19, "#e8843a", 150, x=152, y=143, family=WEST_, weight="900", stroke="#3a1408", sw=2.6))

plate("Biomimicry Institute", [(0, "#1f7ac0"), (.6, "#2a9ad8"), (1, "#1a6aa8")], "".join(path(f"M{x} {y}l12 -7l12 7v14l-12 7l-12 -7Z", "none", stroke="#8ad0f0", sw=1, opacity=.6) for x, y in [(150 + i * 24 + (12 if j % 2 else 0), 6 + j * 21) for i in range(7) for j in range(6)]) + rect(0, 119, 300, 31, "#0f4a74", opacity=.85) + "".join(g(path("M0 0C-16 -18 -14 -50 0 -64C14 -50 16 -18 0 0Z", "#f8b81c", stroke="#d8861c", sw=1), 14, 96, 1, rotate=a) for a in (-10, 24, 56, 88, 120, 150)) + circle(14, 96, 18, "#e8961c") + g(fit("motifs.honeybee", 0, 0, h=62), 52, 48, 1, rotate=30), H(WHITE, 156, 150, weight="600"), X(102, 260, y=42, h=66), T("INSPIRED BY NATURE", 14.6, WHITE, 142, x=149, y=140, family=CON), low=True)

plate("Bitter Root Humane Association", [(0, "#b8ccec"), (.5, "#e0e8f6"), (1, "#c8d8f0")], g(bitterroot(0, 0, 40, "#f0b8c8", "#d88aa4", "#f0d08a", 10), 120, 52, 1, opacity=.6) + g(bitterroot(0, 0, 30, "#f0c4d0", "#d88aa4", "#f0d08a", 10), 186, 86, 1, opacity=.5) + put(pup("#2a221e", "#14100e", "#c88a4a"), PUP, 34, 78, h=118) + put(puss("#8a7a6a", "#4a3c30", "#f4eee4", "#8ab04a"), PUSS, 282, 70, h=88) + rect(262, 104, 10, 46, "#f4eee4") + rect(284, 104, 10, 46, "#f4eee4") + g(circle(0, 0, 14, WHITE, stroke=INK, sw=1.4) + fit("motifs.paw_print", 0, 0, h=15, c=INK), 24, 134), H(INK, 122, 150, 27, 31, SLAB, "900"), XI(78, 240, y=40, h=66, s=6), T("Proud to Adopt!", 21, "#d8242c", 132, x=151, y=142, family=HAND, weight="800", stroke=WHITE, sw=2))

plate("Blackfeet Tribe", [(0, "#d8b878"), (.5, "#ecd8a8"), (1, "#d0a864")], clouds(((90, 60, 60), (220, 90, 80), (180, 30, 60)), "#f4e8c8", .6) + put(bonnet("#8a6a4a", "#f4ead4", "#5a3a24", "#a85a3a", "#7a5a3c", "#9a6a4a"), BONNET, 36, 72, h=136), H("#c87a3a", 184, 178, 42, 46, HAND, "800", "#6a3a14", 2.4, "Montana", rotate=-3), XD(92, 254, y=46, h=66, s=6), T("BLACKFEET", 17, "#2a8a9a", 148, x=86, y=132, family=FAT, weight="900", stroke=INK, sw=2.4, rotate=-7) + T("NATION", 19, "#f2c01c", 100, x=162, y=143, family=FAT, weight="900", stroke=INK, sw=2.6, style="italic"), low=True)


def big406(k):
    k.defs.append(f'<clipPath id="{k.id("n")}"><rect x="0" y="0" width="300" height="150"/></clipPath>')
    return topo("#c8cace", .7, 3, ((60, 40), (170, 90), (260, 40)), 11, 9) + T("406", 190, WHITE, 330, x=150, y=140, family=FAT, weight="900", stroke="#4a4c50", sw=3) + topo("#dcdee0", .6, 5, ((40, 90), (150, 50), (270, 100)), 9, 9)


plate("Blackfoot Challenge", "#eceef0", big406, H(INK, weight="600"), XI(56, 246))

plate("Bob Marshall Foundation", [(0, "#d8c8e4"), (.3, "#f0dce0"), (.6, "#f2dcc4"), (1, "#d8b83a")], path("M60 60C100 40 200 34 300 50V104H40Z", "#e8c8bc", .8) + "".join(path(f"M{x} 58L{x + 8} 98", "none", stroke="#d0a8a8", sw=1.4) for x in range(80, 300, 22)) + path("M0 112C100 100 200 112 300 100V150H0Z", "#d8b41c") + path("M0 134C100 126 200 138 300 130V150H0Z", "#c89a1c") + "".join(conifer(x, 128, h, "#5a6a3a", "#8a5a2a") for x, h in ((10, 54), (24, 44))) + put(rider("#3a2a4a"), RIDER, 40, 122, h=46) + "".join(g(sh.horse_standing(c) + path("M40 22C46 10 72 10 80 22L76 44H44Z", c2), x, 102, .5) for x, c, c2 in ((62, "#5a3a4a", "#7a6a8a"), (126, "#6a3a3a", "#5a5a8a"), (164, "#4a3a4a", "#8a5a4a"), (200, "#5a3a3a", "#6a7a9a"))),
      H("#2a1a4a", 158, 154, 28, 34, OLDSERIF, "700"), dict(fill="#2a1a3a", x0=62, x1=252, y=43, h=66), T("BOB MARSHALL WILDERNESS", 9.6, "#2a1a4a", 166, x=154, y=39.6, weight="800"), low=True)

plate("Boone and Crockett Club", "#343538", g(path("M-34 -34C-54 -40 -66 -20 -56 -4C-48 8 -34 4 -34 -6C-34 -14 -44 -16 -46 -8M34 -34C54 -40 74 -20 66 10C58 40 30 40 30 14C30 0 46 0 46 12", "none", stroke="#8a8c90", sw=2) + path("M-24 -28C-14 -36 14 -36 24 -28L26 -6L14 12L12 44L4 60H-4L-12 44L-14 12L-26 -6Z", "none", stroke="#8a8c90", sw=2) + oval(-15, -2, 6, 5, "none", stroke="#8a8c90", sw=1.6) + oval(15, -2, 6, 5, "none", stroke="#8a8c90", sw=1.6) + path("M0 -30V50M-4 20L-2 44M4 20L2 44M-20 -22L-6 -10M20 -22L6 -10", "none", stroke="#6a6c70", sw=1.2), 52, 62, 1.12) + path("M150 20C190 10 200 60 176 90C150 118 120 90 134 66C144 48 170 56 164 76M156 28C180 30 184 60 168 80M146 24L160 40M180 30L166 44M190 56L172 58M184 84L170 74", "none", stroke="#6a6c70", sw=1.8), H("#c84a34", 148, 150, 30, 36, OLDSERIF, "500"), X(74, 228, y=43, h=66, s=6), T("Boone and Crockett Club", 12.4, "#9a9ca0", 142, x=148, y=138, family=OLDSERIF), low=True)


def bridger(k):
    return path("M0 40L40 34L90 26L130 34L180 24L230 30L300 36V80H0Z", "#dfe8ee") + "".join(path(f"M{x} {32 + x % 5}L{x + 8} 62L{x - 6} 74", "none", stroke="#a8bcc8", sw=1.6) for x in range(14, 300, 20)) + blooms(180, 0, 60, 300, 116, ("#5a7a6a", "#7a9a8a", "#c8d8d4", "#4a6a5a", "#e4ecec"), 4, (1.6, 4)) + rect(0, 114, 300, 36, "#f4f8f8") + "".join(rect(x, 0, w, 150, WHITE, opacity=.5) for x, w in ((0, 5), (295, 5))) + rect(8, 40, 82, 74, WHITE, opacity=.75) + path("M32 84C32 60 42 46 50 42C58 46 70 60 70 84H62C62 68 56 58 50 54C46 58 40 68 40 84Z", INK) + path("M43 84C43 72 47 64 50 61C54 64 58 72 58 84Z", "#d8242c") + star(50, 77, 5, WHITE, points=6) + T("Ski", 12.4, INK, 18, x=20, y=84) + T("BRIDGER", 17, INK, 80, x=50, y=99, family=OLDSERIF, weight="700") + T("B  O  W  L", 6, INK, 52, x=50, y=108, family=OLDSERIF) + g(path("M0 10C10 2 18 6 22 14L34 6L30 20L20 30L10 26L-2 34L4 20Z", "#3a2a24"), 266, 4, .8)


plate("Bridger Ski Foundation", "#4a86b4", bridger, H(WHITE, 158, 151, 28, 34, OLDSERIF, "500", "#2a5a84", 1.4), XI(96, 256, y=42, h=66, s=6), T("A WORLD CLASS COMMUNITY SKI AREA", 11.4, "#b8242c", 164, x=149, y=139, family=HAND, weight="800"), tab_="#c8d4dc")

plate("Bridgercare", "#050505", topo("#a8a8aa", .7, 12, ((40, 60), (150, 20), (240, 90), (120, 130)), 12, 8, .8), H(weight="600"), X(60, 242, y=46, h=66), T("YOUR LIFE. YOUR WAY.", 12.4, WHITE, 148, x=150, y=142, weight="700"))

plate("Buffalo Field Campaign", "#94a8dc", path("M24 14C16 18 16 30 24 34C14 34 12 16 24 14Z", "#f2ecc8") + path("M0 124C60 108 120 116 170 124C220 118 260 130 300 146V150H0Z", "#5a8a4a") + path("M0 130C60 118 120 130 180 134C230 128 270 140 300 148V150H0Z", "#46743a") + g(path("M0 60C-2 30 14 6 40 2C62 0 78 14 80 34C86 46 84 62 76 72C76 86 66 98 56 100C44 98 42 88 34 84C26 92 10 94 2 90Z", "#6a4428") + path("M20 14C38 2 62 8 68 22C60 34 48 34 40 46C30 52 20 46 16 36C14 28 14 20 20 14Z", "#4a2c18") + path("M40 26C34 18 36 10 44 8C42 16 46 22 54 24Z", "#d8cba8") + circle(62, 46, 2.6, "#f0e4c8") + circle(62.4, 46, 1.6, INK) + oval(68, 74, 4, 2.6, INK) + path("M52 84C56 96 62 104 60 112C52 106 48 96 48 86Z", "#2a1a10"), 0, 38, 1), H("#e8c02a", 200, 146, 33, 40, "'Papyrus','Optima',serif", "800", "#8a6a14", 1), XD(94, 278, y=41, h=66), T("Let Buffalo Roam", 16, "#e8d04a", 138, x=149, y=143, family="'Papyrus','Optima',serif", weight="700"), low=True)


def butte(k):
    roofs = "".join(rect(x, 116 + (x * 3) % 7, 11, 16, c, stroke="#3a1a14", sw=.5) + "".join(rect(x + 2 + j * 4, 120 + (x * 3) % 7, 2, 3, "#e8d8c4") for j in range(2)) for x, c in zip(range(196, 246, 12), ("#a8402f", "#8a3024", "#c0503a", "#7a2a20", "#a84434")))
    return peaks(60, 300, 100, 60, 9, 5, "#cfdce8", WHITE) + rect(0, 104, 300, 46, "#8a7a6a") + put(headframe("#2a2a32"), HEADFRAME, 40, 66, h=104) + path("M4 118H70L62 92H20Z", "#5a4a44", stroke="#2a2a32", sw=1) + rect(244, 84, 44, 38, "#c8ccd4", stroke="#5a5e68", sw=.8) + "".join(rect(x, 92, 4, 8, "#6a7a94") + rect(x, 106, 4, 8, "#6a7a94") for x in (250, 260, 270, 280)) + path("M286 60C286 54 292 54 292 60L294 84H284Z", "#a8a49c") + roofs + rect(4, 116, 176, 16, "#1f6a3a") + rect(60, 131, 188, 17, "#1f6a3a") + heart(14, 124, 9, "#e8c02a") + heart(168, 124, 9, "#e8c02a")


plate("Butte Silver Bow Government", [(0, "#8ac8e8"), (.45, "#dfeef6"), (1, "#c8d4dc")], butte, H("#2f3f5a", 166, 152, 28, 34, "'Optima','Gill Sans',serif", "500"), dict(fill="#24182c", x0=92, x1=280, y=41, h=66), T("THE MINING CITY", 11.4, WHITE, 126, x=91, y=128.4, family=HAND, weight="800") + T("·BUTTE · AMERICA·", 14.6, WHITE, 172, x=154, y=144.6, family=FAT, weight="900"))


def sunrise(k):
    return "".join(circle(150, 110, r, c) for r, c in ((170, "#a8342a"), (146, "#c84a2c"), (122, "#e07a2c"), (98, "#f0a43a"), (72, "#f4c45a"))) + path("M0 88L30 64L60 92L100 56L140 96L180 60L214 94L250 62L300 100V150H0Z", "#6ab0ac") + path("M0 110L40 84L80 112L120 86L160 116L200 88L240 116L280 92L300 104V150H0Z", "#3a8a94") + path("M0 128L50 106L100 130L150 108L200 132L250 110L300 130V150H0Z", "#1f5a6c") + path("M22 130L46 34C50 12 24 6 22 26C22 60 40 110 56 134L48 136C30 108 12 60 14 26C16 -2 60 0 54 34L32 134Z", WHITE)


plate("Cancer Support Community of Montana", "#8a241f", sunrise, H(WHITE, 148, 150, 30, 34, SLAB, "900") + rect(76, 31.6, 148, 2, WHITE), X(92, 278, y=42, h=64), T("HOPE.STRENGTH.COURAGE.", 11.4, WHITE, 152, x=149, y=128, family=SLAB, weight="700") + T("Take on", 8.4, WHITE, 30, x=118, y=138, family=SCRIPT) + T("CANCER", 8.4, WHITE, 34, x=151, y=138) + T("Together", 8.4, WHITE, 30, x=185, y=138, family=SCRIPT), bolts=WHITE)

college("Carroll College", "#6a2a7a", "#f2d02a", T("CARROLL   COLLEGE", 15.4, "#6a2a7a", 164, x=194, y=134, family=OLDSERIF, weight="700"), "CC", path("M8 50H60V54C62 78 56 96 34 110C12 96 6 78 8 54Z", "#6a2a7a", stroke="#f2d02a", sw=1.6) + "".join(path(d, "none", stroke="#f2d02a", sw=2.6, cap="round") for d in ("M18 60C24 56 30 60 28 66C24 70 30 74 26 82C22 86 24 92 30 96", "M50 60C44 56 38 60 40 66C44 70 38 74 42 82C46 86 44 92 38 96", "M20 72L28 74M48 72L40 74M18 82L26 82M50 82L42 82", "M34 58V100")), x0=100, x1=260, foot=(108, 109))

plate("Cascade County Sheriffs Foundation", "#040404", border(22, 6, 254, 134, WHITE, 3, top=(66, 226), foot=(96, 97)) + g(star(0, 0, 27, "#c8a468", points=6, stroke="#6a4a1c", sw=1.2) + circle(0, 0, 13, "#a8844a", stroke="#5a3c14", sw=1) + circle(0, 0, 8.6, "#4a8ab4") + path("M-8 2L-2 -4L2 0L5 -3L8.4 2A8.6 8.6 0 0 1 -8 2Z", "#5a8a4a"), 28, 86), H(w=132, x=150, size=32, y=30, weight="700"), X(84, 262), T("SUPPORT YOUR LOCAL SHERIFF", 9.6, "#c8a468", 142, x=200, y=128, family=SLAB, weight="800"))

plate("Catalyst for Change", "#04120a", lambda k: rect(0, 0, 300, 150, k.lin([(0, "#02140a"), (.45, "#1c0806"), (1, "#050a24")], 0, 0, 1, 0)) + border(8, 5, 282, 128, k.lin([(0, "#2ab84a"), (.5, "#c8302a"), (1, "#2a5ad8")], 0, 0, 1, 0), 2, top=(66, 236), foot=(76, 230)) + path("M18 26A18 16 0 0 1 52 26", "none", stroke="#f2a02a", sw=2.4) + path("M16 32L28 18L34 24L40 16L54 32Z", WHITE) + path("M14 34C28 28 40 40 56 32C48 44 22 44 14 34Z", "#2a9a5a"), H(), X(58, 252, y=37, h=66), T("Suicide Prevention", 12, WHITE, 106, x=155, y=124, weight="600") + T("Mental Health Awareness", 12, WHITE, 146, x=155, y=136.6, weight="600"))

plate("406 Pickleball Missoula", [(0, "#1a1c34"), (.4, "#3a3f5e"), (.6, "#141626"), (1, "#050610")], clouds(((90, 40, 70), (210, 54, 80), (260, 24, 50)), "#6a7090", .5) + peaks(0, 300, 86, 62, 8, 7, "#12131f") + spires(0, 300, 100, 6, 20, "#090a12", 6, 4, 150) + path("M60 116C120 110 200 114 260 118V126H60Z", "#3a4060", .4), H(w=140), X(64, 242, y=44, h=64), T("4", 27, WHITE, 16, x=137, y=145, family=FAT, weight="900") + circle(155, 135, 11, "#e8dc3a") + "".join(circle(155 + dx, 135 + dy, 1.7, "#6a6410") for dx, dy in ((0, 0), (5, 2), (-5, 2), (0, 6), (3, -5), (-4, -4), (7, -3), (-7, -2))) + T("6", 27, WHITE, 16, x=173, y=145, family=FAT, weight="900"))


def carousel(k):
    ho = lambda x, y, s, c, m, d: g(horse(c, m, None, m, "#f4e8d8") + path("M14 92C30 82 50 86 58 96", "none", stroke=d, sw=5) + path("M30 12L60 40M22 40L50 60", "none", stroke=d, sw=3), x, y, s)
    return "".join(rect(0, y, 300, 7, c, opacity=.85) for y, c in ((6, "#f2a81c"), (22, "#f2d02a"), (40, "#e8602a"), (58, "#f2b82a"), (100, "#f29a1c"), (120, "#f2c82a"), (136, "#e8501c"))) + ho(2, 26, 1, "#e8dce8", "#3a3a8a", "#2a9ad8") + ho(56, 20, 1.05, "#c8a8d8", "#e8502a", "#f2d02a") + ho(116, 26, 1, "#f2dcc8", "#6a2a5a", "#2ab0a0") + ho(172, 18, 1.05, "#d8c4e4", "#2a5ab8", "#e83a5a") + ho(232, 28, .98, "#f0d8e0", "#8a3a9a", "#f2b82a") + blooms(60, 0, 20, 300, 146, ("#2a6ad8", "#f2e04a", "#e83a8a", "#2ab8a0"), 5, (1, 2.6))


plate("A Carousel For Missoula Foundation", "#d82a1c", carousel, H(weight="600"), X(54, 244, y=42, h=66, edge="#4a1a2a", ew=.6), T("A Carousel for Missoula", 9, WHITE, 74, x=196, y=140, family=SCRIPT, stroke="#8a1a14", sw=1))

plate("A Heart for Horses", "#303135", path("M14 84C18 74 28 66 34 56C36 48 42 42 50 40L48 32L58 40C76 36 92 48 102 62C120 78 150 74 180 78C210 82 240 96 290 90C240 104 206 92 176 88C150 86 116 92 96 74", "none", stroke="#d8342c", sw=2.4, cap="round") + path("M50 40C70 38 84 52 90 64M58 40C80 40 92 56 100 66C90 60 80 58 74 60M60 48C76 48 84 60 88 70", "none", stroke="#d8342c", sw=1.8) + path("M14 84C14 92 22 94 28 88C40 86 46 78 52 76C60 90 58 104 66 118", "none", stroke="#e8e4e4", sw=2) + oval(41, 58, 2, 1.6, "#e8e4e4"), H("#b8342c", 156, 150, 30, 36, OLDSERIF, "400", "#e8c4c0", .8), X(104, 260, y=42, h=66), T("AHEARTFORHORSES", 14, "#a84a44", 146, x=150, y=140, family=OLDSERIF, weight="400"), low=True)


def abbie(k):
    paint = lambda x, y, s, f=1: g("".join(path(f"M{dx} {dy}C{dx - 5} {dy - 6} {dx - 3} {dy - 14} {dx + 1} {dy - 18}C{dx + 4} {dy - 12} {dx + 4} {dy - 5} {dx} {dy}Z", "#d8342a", stroke="#7a1a14", sw=.6) for dx, dy in ((0, 0), (-7, 8), (7, 8), (-3, 18), (8, 20), (-10, 24), (2, 32), (12, 32))) + path("M0 30C2 50 0 70 4 90", "none", stroke="#3a6a3a", sw=2), x, y, s * f, s)
    lily = lambda x, y: g("".join(g(path("M0 0C-4 4 -6 12 -2 16C2 12 3 6 0 0Z", "#f4d02a", stroke="#b8861c", sw=.6), rotate=a) for a in (-70, -35, 0, 35, 70)) + path("M0 0C-2 -8 4 -12 6 -18", "none", stroke="#4a7a3a", sw=1.6), x, y)
    return "".join(path(f"M176 34L{x} -10H{x + 16}Z", "#f4f0a0", .6) for x in range(40, 320, 30)) + path("M30 70C60 40 90 26 120 24L170 40L220 24C250 34 280 60 300 74V120H0V90Z", "#5a74c8") + path("M150 60L176 36L200 60L230 100H120Z", "#7a94dc") + rect(0, 96, 300, 54, "#4aa8c8") + "".join(path(f"M{x} 150C{x - 6} 130 {x + 8} 120 {x} 104", "none", stroke="#2f7a5a", sw=2.4) for x in range(60, 256, 12)) + "".join(lily(x, y) for x, y in ((78, 116), (102, 120), (126, 116), (150, 121), (174, 116), (198, 120), (222, 116))) + paint(22, 84, 1) + paint(42, 96, .8) + paint(8, 100, .8) + paint(272, 78, 1.05) + paint(290, 92, .9) + paint(254, 98, .8) + "".join(circle(22 + dx, 32 + dy, 9, "#dfe08a") for dx, dy in ((0, 0), (12, 0), (6, -12), (-8, 8), (18, 12), (4, 14), (-6, -10))) + path("M26 50C28 70 24 90 30 120", "none", stroke="#5a8a3a", sw=2.4)


plate("Abbie Shelter", "#8ac8e8", abbie, H("#1f5ab0", 158, 152, 28, 34, ROUND, "700", body="Montana"), X(76, 230, y=43, h=66, s=6.2, edge="#2f5a8a", ew=.6))

# ----------------------------------------------------------------- page 10

big_trout = lambda c, lt, sp: g(path("M0 50C20 20 70 6 130 10C190 12 240 30 270 44L298 18V96L268 72C230 92 180 104 120 102C70 100 24 82 0 50Z", c, stroke="#6a3a34", sw=1.4) + path("M8 56C60 90 180 100 268 68C200 80 90 80 8 56Z", lt) + path("M44 24C54 40 54 66 42 80", "none", stroke="#8a3a3a", sw=2) + path("M120 10L160 -10L200 18Z", "#d8a85a", stroke="#6a3a34", sw=1) + circle(26, 42, 6.4, "#f2d88a", stroke=INK, sw=1.6) + circle(26, 42, 3, INK) + path("M0 50C14 56 28 58 38 56", "none", stroke="#6a3a34", sw=1.6) + blooms(80, 60, 18, 290, 80, (sp,), 6, (1, 2.4)))
plate("Absaroka Beartooth Wilderness Foundation", [(0, "#f2c89a"), (.4, "#a8d8d0"), (1, "#d8e4c0")], circle(286, 40, 11, "#f2d02a") + g(big_trout("#e88a7a", "#f4c8b0", "#3a1c1c"), 6, 26, 1) + put(griz("#7a5a34", "#a8844a", "#4a341c"), GRIZ, 42, 38, w=78) + peaks(0, 300, 152, 118, 12, 7, "#3f4a7a", "#8a94b8", "#2a3258"), H(INK, 154, 152, 30, 35, SLAB, "900"), XI(92, 276, y=46, h=66), T("absaroka | beartooth", 13, WHITE, 136, x=150, y=133, family=ROUND, stroke="#2a3258", sw=1.4) + T("WILDERNESS FOUNDATION", 7.4, WHITE, 136, x=150, y=143, stroke="#2a3258", sw=1))


def lynx(k):
    c, d, w = "#a8937a", "#5a4a3c", "#f0e8dc"
    head = path("M8 24L4 -4L20 10H40L56 -4L52 24C58 36 54 48 48 54L52 64L38 60C34 64 26 64 22 60L8 64L12 54C6 48 2 36 8 24Z", c, stroke=d, sw=1) + path("M4 -4L2 -14L10 0ZM56 -4L58 -14L50 0Z", INK) + path("M22 60C18 50 20 44 30 42C40 44 42 50 38 60Z", w) + oval(20, 30, 4.4, 3.4, "#d8b83a") + oval(40, 30, 4.4, 3.4, "#d8b83a") + circle(20, 30, 1.8, INK) + circle(40, 30, 1.8, INK) + path("M26 42H34L30 47Z", "#a86a5a") + path("M30 47V52M12 40L20 42M48 40L40 42M10 46L19 46M50 46L41 46M24 12L26 24M36 12L34 24", "none", stroke=d, sw=1.4)
    body = path("M10 56C0 80 2 110 8 150H60C58 120 62 90 50 58Z", c, stroke=d, sw=1) + path("M22 62C18 90 22 120 24 150H42C44 118 44 90 38 62Z", w) + "".join(oval(x, y, 2, 3, d) for x, y in ((8, 90), (12, 104), (8, 120), (14, 134), (52, 90), (54, 106), (50, 122), (54, 136)))
    snow = "".join(path(f"M{x} {y}C{x + w2 * .3} {y - 10} {x + w2 * .7} {y - 10} {x + w2} {y}Z", WHITE, stroke="#a8bcd8", sw=.8) for x, y, w2 in ((262, 50, 30), (254, 74, 46), (250, 100, 54), (244, 126, 60)))
    return peaks(60, 300, 96, 18, 7, 5, "#a8b8dc", WHITE, "#8a9cc8") + rect(0, 100, 300, 50, "#e4ecf8") + spires(60, 250, 116, 6, 22, "#6a80a8", 8, 4, 118) + conifer(277, 150, 132, "#4a6a7a") + snow + g(body + head, 2, 22, .96)


plate("Alliance for the Wild Rockies", [(0, "#e8c8c8"), (.35, "#f4dcb8"), (.7, "#c8d4ec"), (1, WHITE)], lynx, H("#4a3a6a", w=156), XD(92, 250), T("Wild Cats!", 21, "#2a2a44", 90, x=151, y=139, family="'Papyrus','Bradley Hand',cursive", weight="700"))


def aero(k):
    mill = lambda x, y, s: g(path("M-2 0L-3 100H3L2 0Z", WHITE, stroke="#8a9aa8", sw=.8) + "".join(g(path("M0 0C-4 -14 -3 -34 0 -44C3 -34 4 -14 0 0Z", WHITE, stroke="#8a9aa8", sw=.8), rotate=a) for a in (10, 130, 250)) + circle(0, 0, 3, "#c8d4dc"), x, y, s)
    rows = "".join(path(f"M{x} 150C{x + 20} 120 {x + 60} 96 {x + 120} 84L{x + 126} 84C{x + 72} 98 {x + 36} 122 {x + 16} 150Z", "#d8923a") for x in range(-80, 260, 28))
    return peaks(60, 230, 60, 38, 6, 5, "#8a94b8", floor=70) + sh.sun_rays(248, 36, 18, 30, "#f2c82a", 180, 360, 9, 4) + circle(248, 36, 14, "#f2c82a") + path("M0 70C60 54 140 58 220 72L300 60V150H0Z", "#e8d45a") + path("M0 104C60 84 160 70 240 84L300 100V150H0Z", "#c87a2a") + rows + path("M120 128C180 118 240 120 300 126V150H90Z", "#a8c46a") + blooms(18, 230, 50, 300, 66, ("#5a8a4a", "#6f9a5a"), 4, (6, 10)) + path("M222 84L250 62L278 84V124H222Z", "#c8542a") + path("M218 86L250 60L282 86L276 88L250 66L224 88Z", "#8a3418") + rect(242, 100, 16, 24, "#8a3418") + path("M218 118L240 92L256 100L236 128Z", "#5a7ab0", stroke=WHITE, sw=1) + mill(26, 24, .9) + mill(8, 34, .7) + rect(14, 112, 27, 31, INK) + rect(16, 114, 23, 20, "#e8a42a") + circle(27, 122, 5, "#c8542a") + T("AERO", 7.4, "#e8a42a", 22, x=27.5, y=141, family=FAT)


plate("Alternative Energy Resources Organization", "#a8d8ec", aero, H(INK, 162, 150, 27, 34, ROUND, "800"), XI(50, 248, y=59, h=44, s=5.4, chars="PNB.462"), T("Sustainable Communities", 13, INK, 158, x=148, y=129, weight="700"))

plate("American Red Cross Five Rivers District", [(0, "#c8301c"), (.3, "#f08a1c"), (.6, "#f8c81c"), (1, "#f8e02a")], clouds(((240, 14, 70), (60, 10, 70), (290, 40, 50)), "#a8241c", .5) + path("M0 132C40 128 120 134 200 130C240 122 270 128 300 126V150H0Z", "#14100e") + "".join(put(bison("#14100e"), BISON, x, y, w=w) for x, y, w in ((34, 120, 40), (74, 122, 34), (132, 120, 36))), H(WHITE, 154, 152, 33, 38, OLDSERIF, "800", "#3a1a10", 2.4), dict(fill="#1c0a08", x0=54, x1=244, y=38, h=66), T("SUPPORT THE AMERICAN RED CROSS", 8.4, WHITE, 162, x=150, y=144, family="'Optima','Gill Sans',serif", weight="700"), low=True)

plate("American Rivers", [(0, "#f2a04a"), (.3, "#e88ab0"), (.5, "#3a8ab0"), (1, "#2a6a94")], peaks(0, 300, 58, 26, 8, 6, "#c87ab8", "#f2c8d8", "#8a5aa8") + peaks(210, 300, 66, 14, 3, 5, "#8a6ab8", "#f8d8c8", "#6a4a9a") + "".join(conifer(x, 90, h, "#1f4a5a") for x, h in ((8, 60), (20, 46), (32, 54), (286, 44), (274, 34))) + rect(0, 86, 300, 64, "#3a94b8") + "".join(path(f"M{(i * 47) % 260 - 10} {92 + (i * 13) % 54}q14 -8 30 0t34 2", "none", stroke=(WHITE, "#a8dcec", "#1f6a94")[i % 3], sw=3) for i in range(24)) + "".join(oval(x, y, w, w * .5, "#6a6a8a") for x, y, w in ((30, 130, 16), (70, 142, 18), (204, 140, 14))) + put(griz("#a8602c", "#d8904a", "#6a3818"), GRIZ, 262, 112, w=72, flip=True) + put(griz("#8a4a20", "#c07a3a", "#5a2c12"), GRIZ, 206, 132, w=26, flip=True) + put(griz("#8a4a20", "#c07a3a", "#5a2c12"), GRIZ, 230, 138, w=24, flip=True), H("#24406a", 156, 150, 33, 38, "'Optima','Gill Sans',serif", "800"), X(56, 214, y=43, h=66, s=6.2), T("Wild Rivers", 16, WHITE, 80, x=147, y=139, family=OLDSERIF, stroke="#1f4a6a", sw=1.6))


def arise(k):
    k.defs.append(f'<clipPath id="{k.id("st")}">{montana(6, 6, 286, 136, WHITE)}</clipPath>')
    ar = "".join(path(f"M{x} {y}l12 -18m-3 -1l4 -1l0 4", "none", stroke="#5a5a5e", sw=1) for x in range(0, 300, 22) for y in range(16 + (x % 44) // 2, 170, 34))
    return f'<g clip-path="url(#{k.id("st")})">{ar}</g>' + border(6, 6, 286, 118, "#f08a1c", 3, top=(66, 234), foot=(120, 208))


plate("Arise Native Americans", "#040404", arise, H(), X(62, 242), T("ARISE", 27, "#f08a1c", 68, x=244, y=133, family="'Phosphate','Impact',sans-serif", weight="900"))

plate("Backcountry Hunters & Anglers", [(0, "#d8c84a"), (.3, "#f2f0dc"), (.6, "#a8a4c4"), (1, "#6a5a8a")], rect(0, 0, 300, 150, "#e8ecf4", opacity=.35) + spires(80, 300, 110, 16, 44, "#8a82a8", 9, 5, 116) + spires(100, 300, 116, 8, 24, "#5a5278", 9, 6, 120) + path("M0 96L40 92L62 100L78 98L92 112L110 116L112 130H300V150H0Z", "#2b2c33") + g(packer("#2b2c33"), 26, 8, 1.24) + path("M34 40C16 42 10 60 14 78M20 50L8 46M15 62L4 60M40 60C24 62 20 76 24 90", "none", stroke="#2b2c33", sw=4, cap="round") + circle(28, 132, 13, WHITE) + circle(28, 132, 11, "none", stroke="#8a2a34", sw=1) + fit("motifs.paw_print", 28, 132, h=13, c="#8a2a34"), H("#7a2430", 156, 150, 31, 36, "'Futura','Gill Sans',sans-serif", "800"), XD(88, 280, y=43, h=66), T("BACKCOUNTRY", 15, "#7a2430", 162, x=166, y=126, family="'Futura','Gill Sans',sans-serif", weight="800"), low=True)

plate("Badlands Baseball", WHITE, flag(0, 0, 300, 150, "#a5a6a8", WHITE, "#8f9092", WHITE, (7, 6), .36) + blooms(200, 0, 0, 300, 150, (WHITE,), 8, (.4, 1.1)), H(INK, 152, 150, 27, 33, "'Verdana','Helvetica Neue',sans-serif", "800"), XI(62, 246, y=43, h=66))


def baker(k):
    g_, r = "#e8d42a", "#8a2a2c"
    helm = "".join(path(f"M{34 + 24 * ins.math.cos(ins.math.radians(a)):.1f} {40 + 26 * ins.math.sin(ins.math.radians(a)):.1f}L{34 + 40 * ins.math.cos(ins.math.radians(a - 4)):.1f} {40 + 44 * ins.math.sin(ins.math.radians(a - 4)):.1f}L{34 + 40 * ins.math.cos(ins.math.radians(a + 6)):.1f} {40 + 44 * ins.math.sin(ins.math.radians(a + 6)):.1f}Z", g_, stroke=r, sw=.8) for a in range(120, 330, 10)) + path("M12 50C8 24 26 10 44 14C60 18 66 30 64 42L68 54L62 58V66L58 76L46 74L44 86H20C22 70 14 64 12 50Z", WHITE, stroke=r, sw=1.6) + path("M12 50C8 24 26 10 44 14C60 18 66 30 64 40L44 38L40 54L30 58L28 74C16 66 13 60 12 50Z", g_, stroke=r, sw=1.6) + path("M50 44L60 46M56 64H62", "none", stroke=r, sw=1.6)
    return border(20, 12, 264, 128, g_, 2, top=(56, 210), foot=(108, 109)) + g(helm, 8, 36, 1)


plate("Baker Baseball Association", "#fdfdfd", baker, H("#a8242c", 154, 150), XD(92, 254, y=36, h=78), T("Baker Spartans", 17, "#a8242c", 116, x=206, y=130, family=BRUSH, weight="800", stroke="#e8d42a", sw=.6) + T("Once A Spartan Always A Spartan", 9, INK, 102, x=180, y=141, family=CON, style="italic"))


def wolves(k):
    return path("M0 30C80 20 200 34 300 22V60H0Z", "#5a7a5a") + path("M0 46C80 40 200 56 300 44V150H0Z", "#8a8a4a") + "".join(oval(x, y, r, r * .5, WHITE, opacity=.6) for x, y, r in ((100, 40, 26), (190, 36, 30), (240, 52, 22), (150, 60, 24))) + path("M100 66C150 60 230 74 300 66V110H90Z", "#7aa8c0") + path("M110 100C160 92 220 104 300 98V126H100Z", "#4a7a9a") + spires(80, 220, 126, 10, 30, "#2a4a34", 8, 4, 150) + path("M0 120C80 110 200 126 300 118V150H0Z", "#6a5a2c") + put(howl("#8a5a34", "#b8865a"), HOWL, 40, 72, h=88) + put(howl("#a87a4a", "#c89a6a"), HOWL, 70, 112, h=46) + oval(34, 126, 22, 9, "#9a6a3c") + circle(16, 120, 6, "#9a6a3c") + put(bull("#3a2a1c", "none", "none"), BULL, 238, 128, w=26)


plate("Bear Creek Council", [(0, "#8ab0d0"), (.3, "#c8dce4"), (1, "#7a8a4a")], wolves, H(), X(76, 258, y=46, h=66), T("Wolves Belong", 15.4, WHITE, 94, x=149, y=138, stroke="#2a3a24", sw=1.4))

plate("Back Country Horsemen of Montana", [(0, "#2a94e0"), (.6, "#4ab0f0"), (1, "#7ac8f4")], path("M0 110L18 84L26 56L36 46L46 66L58 84L74 92L96 116H0Z", "#c4c8d4") + path("M36 46L46 66L58 84L52 100L40 84Z", "#7a80a0") + path("M80 120L150 88L190 64L230 40L262 30L300 12V150H70Z", "#2a4ab0") + "".join(path(f"M{110 + i * 24} {108 - i * 10}l14 26l12 -10", "none", stroke="#a8c0f0", sw=3) for i in range(8)) + path("M0 134L40 128L90 132L150 128L210 116L250 104L300 92V150H0Z", "#050507") + put(rider("#050507"), RIDER, 78, 112, h=40) + g(sh.horse_standing("#050507") + rect(42, 14, 34, 18, "#050507", rx=4), 4, 94, .48), H(WHITE, 140, 150, 28, 33, WEST_, "800", "#2a5a94", 1.4), X(86, 274, y=36, h=66), T("BACK COUNTRY HORSEMEN", 12, "#e83a3a", 160, x=150, y=142, family=OLDSERIF))


def mercy(k):
    jet = path("M-6 8L10 6L52 4C64 4 76 8 84 14L70 20H20L4 16Z", WHITE, stroke="#3a3a44", sw=.8) + path("M4 6L-6 -12H4L20 5ZM24 14L60 16L20 26ZM40 5L70 6L78 12L36 12Z", "#c8202c") + path("M-10 -12H10L6 -8H-8Z", "#c8202c")
    heli = path("M-6 0L30 6L38 -2C56 -4 72 4 78 16C80 24 70 30 56 30H36C26 28 22 18 14 14L-4 8Z", "#c8202c", stroke="#3a1418", sw=.8) + path("M54 2C66 4 74 10 76 18L58 18Z", "#8ab0cc") + path("M36 18H56L50 30H38Z", INK) + path("M6 -20L82 0M44 -10V-2", "none", stroke="#3a3a44", sw=1.6) + path("M30 38H76M40 30V38M62 30V38", "none", stroke="#3a3a44", sw=1.6) + path("M-10 -8L-2 12", "none", stroke="#3a3a44", sw=1.6)
    return path("M0 130L40 116L80 122L120 100L150 92L176 104L220 112L260 118L300 112V150H0Z", "#e88a3a") + path("M80 122L120 100L150 92L140 112L110 128ZM176 104L220 112L200 130Z", "#f2b06a") + g(jet, 6, 46) + g(heli, 6, 92, .98) + rect(246, 116, 42, 28, "#1f3a6a") + T("Benefis", 11.4, WHITE, 36, x=267, y=131, family=OLDSERIF, weight="400") + T("HEALTH SYSTEM", 4, WHITE, 34, x=267, y=138)


plate("Benefis Mercy Flight", [(0, "#5a94c8"), (.4, "#c4dcf0"), (.7, "#f4ece4"), (1, "#f0b07a")], mercy, H(WHITE, 146, 150, 32, 37, OLDSERIF, "400", "#3a6a9a", 1.2), XI(92, 274, y=43, h=66))

plate("Better the Farm", "#8f9092", border(6, 6, 288, 138, "#a85a4a", 1, foot=None) + peaks(20, 300, 120, 24, 7, 6, "#a4a5a7", "#b8b9bb", "#7f8082") + path("M0 100C80 90 200 108 300 96V150H0Z", "#77787a") + spires(0, 300, 128, 10, 32, "#3a3b3d", 10, 7, 150) + path("M0 132H300V150H0Z", "#3a3b3d"), H(weight="400"), dict(fill="#343538", x0=56, x1=246, y=42, h=66), T("BETTER THE FARM.org", 11.4, "#a5a6a8", 110, x=150, y=144, weight="400"))


def bravery(k):
    k.defs.append(f'<clipPath id="{k.id("s")}"><path d="M214 116C212 92 206 78 210 66C216 54 222 50 226 46C222 34 228 22 238 20C250 20 256 30 254 42C264 48 272 56 274 72C276 90 270 100 272 116Z"/></clipPath>')
    from mt_groups2 import camo
    return border(82, 8, 206, 114, "#6a6a5e", 1.4, top=(4, 146), foot=(82, 200)) + flag(14, 34, 50, 32, "#6a6a62", "#a8a89c", "#4a4a44", "#c8c8bc", (5, 4)) + f'<g clip-path="url(#{k.id("s")})">' + rect(200, 10, 90, 120, "#7a7a68") + camo(("#8a8a78", "#5a5a4c", "#a8a894", "#6a6a5a"), 5, 700, 4) + "</g>" + path("M196 78L262 92L262 97L196 84Z", "#4a4a40")


plate("Big Sky Bravery", "#040404", bravery, H(weight="600"), X(56, 246, y=42, h=66), T("BIGSKYBRAVERY.ORG", 10, "#b8b8a8", 92, x=61, y=125, family=CON))

# ------------------------------------------------- pages 9 and 10, older rows

plate("Bird of Prey Foundation", "#2f2d30", peaks(-10, 310, 150, 82, 13, 8, "#5a4a46", None, "#3f3534") + peaks(-10, 310, 160, 112, 12, 5, "#6a5852", None, "#4a3e3b"), H(WHITE, 120, 137, 28, 33, FAT, "900"), X(56, 232, y=38, h=66), low=True)

plate("Don't Tread on Me", "#f8d00c", put(gadsden("#e8b80a", "#f8d00c"), GADSDEN, 236, 78, h=148, flip=True) + put(gadsden(INK, "#f8d00c"), GADSDEN, 38, 74, h=58), H(DK, 158, 150, 31, 36, MY, "700"), XD(74, 258), T("DON'T TREAD ON ME", 17, DK, 146, x=150, y=138, family=CON, weight="800"), bolts=WHITE)
