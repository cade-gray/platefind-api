"""Montana's sponsored plates, pages 3 and 4 of the state's list."""

import insignia as ins
import mascots
import shapes as sh
import varsity
from clubs import fire_union
from fitted import fit
from kit import OLDSERIF, SANS, circle, ellipse, g, path, rect, star
from mt import BRUSH, CON, COPPER, DK, FAT, H, HAND, MY, ROUND, SLAB, T, WEST_, college, plate
from mt_groups1 import X, XD, XI
from northwest import BISON, BULL, GADSDEN, INK, PLANE, RIDER, SKIER, WHITE, bison, blooms, border, bull, clouds, conifer, cow, flag, gadsden, meadow, montana, peaks, plane, put, rider, semi, skier, skull, spires, stars, topo, trex

BLOCKY = "'Eurostile','DIN Alternate','Helvetica Neue',Arial,sans-serif"


# ------------------------------------------------------------------ page 3

def rmc(k):
    c, d = "#6d696c", "#413f42"
    half = path("M150 34C120 30 92 34 78 48L52 26C30 18 16 36 20 60C24 78 40 86 50 84C40 110 60 140 84 150H150Z", c) + path("M50 34C36 32 28 44 32 58C36 68 44 72 52 70C52 58 58 50 66 46Z", d) + path("M96 104C108 96 126 100 134 112L128 120C116 120 104 116 96 104Z", d) + circle(116, 109, 4, c) + path("M84 66C104 56 130 62 144 78", "none", stroke=d, sw=4)
    return half + g(half, 300, 0, -1, 1) + path("M130 126C138 118 162 118 170 126C168 140 158 146 150 146C142 146 132 140 130 126Z", d) + T("RMC", 18, WHITE, 32, x=26, y=143, family=FAT, style="italic")


plate("Rocky Mountain College", "#413f42", rmc, H(), X(64, 246, y=52, h=68))

plate("Rocky Mountain Elk Foundation", [(0, "#e6cd98"), (.6, "#f2e6c8"), (1, "#e8d4a4")], meadow(0, 300, 148, "#c8a868", 3, 26, 170, 1) + g(path("M2 74L-6 40C-14 34 -20 24 -18 16L-10 24L-6 10H14L18 24L26 16C28 24 22 34 14 40L8 74L4 80H4Z", "#8a5a34") + path("M-20 30C-32 60 -28 90 -20 120H30C36 90 40 60 28 34L14 40L8 74L4 80L2 74L-6 40Z", "#6a4428") + path("M-6 40L2 74H6L14 40C8 34 0 34 -6 40Z", "#c08a58") + ellipse(-4, 34, 1.8, 2.4, INK) + ellipse(12, 34, 1.8, 2.4, INK) + ellipse(4, 74, 5, 4, INK) + path("M-6 12C-24 -2 -36 -18 -34 -46M-14 4L-34 -2M-24 -6L-44 -18M-32 -22L-22 -40M14 12C32 -2 44 -18 42 -46M22 4L42 -2M32 -6L52 -18M40 -22L30 -40", "none", stroke="#5a3e26", sw=3.4, cap="round"), 252, 56, .86) + meadow(200, 300, 150, "#a8863c", 5, 30, 60, 1.2),
      H(DK), XD(24, 190, y=41, h=68), ellipse(121, 132, 20, 13, "none", rotate=0) + g(ellipse(0, 0, 21, 13.4, "#4a4034") + ellipse(0, 0, 19, 11.6, "#f0e2c0") + g(path("M4 12C2 4 8 0 14 0L20 4L12 8L10 14ZM4 2C-4 2 -12 -4 -14 -14M-2 1L-10 4M-8 -4L-18 -2M6 0C6 -6 0 -12 -4 -14M5 -4L12 -12", "none", stroke="#4a4034", sw=1.6), 0, 2, .7), 121, 132) + T("RMEF", 15, "#4a4034", 50, x=175, y=137, family=FAT, weight="900"))

plate("Rocky Mountain Medical Foundation", "#050505", path("M0 62L20 54L44 48L70 58L96 46L124 40L150 34L176 48L204 44L232 56L262 46L300 60V150H0Z", "#f2f2f2") + peaks(-10, 310, 96, 50, 13, 21, "#dcdcdc", None, "#a4a4a4") + peaks(-10, 310, 150, 92, 11, 4, "#f4f4f4", None, "#c0c0c0") + path("M44 54C20 70 40 96 60 108C80 124 110 128 134 126", "none", stroke=INK, sw=1.4).replace("<path", '<path stroke-dasharray="4 3"') + T("×", 15, INK, x=44, y=58) + T("406", 14, INK, 24, x=26, y=132, family=HAND, rotate=-14), H(w=162), XI(70, 254, y=49, h=70), T("Adventure", 20, INK, 74, x=108, y=143, family=BRUSH) + T("Awaits", 20, INK, 62, x=204, y=143, family=BRUSH) + circle(155, 136, 9.4, "none", stroke=INK, sw=1.8) + path("M148 142L155 129L162 142", "none", stroke=INK, sw=1.8))

plate("Rural Resilience", "#0a070b", rect(0, 124, 300, 26, "#1fa5b8") + path("M108 126L126 116L140 119L156 112L170 119L186 122L196 126Z", "#1fa5b8") + "".join(path(f"M{150 + i * 5} 146L{136 + i * 13} 150", "none", stroke="#0a070b", sw=1.6) for i in range(-2, 6)), H("#f2a93a", 128, 150, 27, 32, FAT, "800"), X(60, 242, y=39), T("rural", 13, WHITE, 32, x=119, y=127, family=ROUND) + T("resilience", 19, INK, 92, x=147, y=143, family=ROUND) + T("RuralResilienceMT.org", 8, WHITE, 78, x=52, y=134) + T("REAL COMMUNITIES. REAL SOLUTIONS.", 4.8, WHITE, 90, x=245, y=132))


def skc(k):
    cols = ("#1a4a5f", "#8a7a4a", "#3a8ab0", "#7f3a50")
    return "".join(rect(i * 75, 0, 75, 40, c) + rect(i * 75, 142, 75, 8, c) for i, c in enumerate(cols)) + rect(0, 20, 300, 20, k.lin([(0, "#e8a87a", 0), (1, "#e8b88a", .8)])) + path("M0 36L30 32L70 34L104 30L140 38L180 40L230 34L262 30L300 36V141H0Z", "#1d1a18") + rect(0, 139.4, 300, 1.4, "#d8c08a") + put(bison("#e8cfa0"), BISON, 38, 80, w=54, rotate=8)


plate("Salish Kootenai College", "#1d1a18", skc, H(), X(82, 266, y=44, h=68), T("SALISH KOOTENAI COLLEGE", 15, "#e8cfa0", 192, x=149, y=127, family=COPPER, weight="800") + T("GROUNDED IN TRADITION. CHARGING INTO THE FUTURE.", 6, WHITE, 146, x=149, y=136))

plate("Search and Assist", [(0, "#6a6880"), (.3, "#d8d6e4"), (.55, "#8f8da4"), (1, "#3a3848")], "".join(path(f"M150 0L{x} 110H{x + 14}Z", WHITE, .16) for x in range(-40, 330, 34)) + peaks(0, 300, 84, 44, 9, 8, "#a5a3b8", o=.8) + peaks(0, 300, 112, 72, 9, 11, "#6f6d84", None, "#5a586e") + peaks(0, 300, 142, 96, 7, 4, "#3f3d4c", None, "#2f2d3a") + path("M8 134H20V146H8ZM12 134V130H16V134M20 138H24V142H20M12 146V150H16V146", "none", stroke=WHITE, sw=1.2), H("#2f2d36", 156, 150, 31, 36, ROUND, "800"), X(54, 246, y=41, h=70))

college("Montana State", "#24386f", "#f2b04a", T("Mountains & Minds", 12, "#24386f", 118, x=173, y=130, family=SLAB), "MSU",
        path("M20 86V66H27L36 78L45 66H52V86H45V77L36 88L27 77V86Z", "#24386f") + path("M16 90C24 82 48 82 56 90L54 93C44 88 28 88 18 93ZM36 50C30 58 32 64 36 66C41 63 41 58 36 50Z", "#f2b04a") + T("MONTANA", 13, "#24386f", 66, x=35, y=106, family=SLAB, weight="800") + T("STATE UNIVERSITY", 7.4, "#24386f", 66, x=35, y=115, family=SLAB), x0=106, x1=268, foot=(112, 236))

college("Montana State University-Billings", "#24386f", "#f2c02a", T("MONTANA STATE UNIVERSITY BILLINGS", 8.4, INK, 142, x=177, y=136, weight="800"), "", put(mascots.hornet_strike("#f2b82a", INK, "#f4f4f6"), (0, 0, 74, 76), 40, 86, h=70) + varsity.word("B", 46, 84, 26, 40, "#24386f", "#f2b82a", ew=2), number=INK, x0=106, x1=288, foot=(108, 109))


def light(k):
    y = "#fdc30f"
    return circle(50, 98, 48, y) + "".join(path(d, "none", stroke=WHITE, sw=w, cap="round") for d, w in (("M10 116C40 90 60 96 90 116", 5), ("M6 104C36 80 64 84 94 104", 3.4), ("M18 130C40 108 60 110 82 130", 6), ("M34 82L62 36M44 86L74 34M54 88L84 40", 5))) + circle(50, 98, 44, "none", stroke=WHITE, sw=3)


college("Montana State University-Northern", "#7a2a3c", "#fdc30f", T("MSU–Northern", 14.6, "#7a2a3c", 134, x=199, y=132, family=SLAB, weight="800"), "MSUN", light, x0=118, x1=276, foot=(128, 270))

plate("Montana Stockgrowers Foundation", [(0, "#a8c4dc"), (.4, "#dfe6ea"), (.6, "#a8a84a"), (1, "#8a8a34")], peaks(0, 300, 84, 38, 9, 16, "#8fa3bc", WHITE, "#6f86a4") + path("M0 84C80 62 170 60 220 72L300 84V150H0Z", "#9a9f42") + blooms(70, 90, 72, 290, 128, ("#7f8a34", "#b8a84a", "#6f7f2c", "#c8b45a"), 6, (3, 6)) + g(path("M-20 98V44C-20 24 -10 18 4 18C18 18 30 24 32 44L36 78L46 92L42 98H34L28 82V98Z", INK) + circle(4, 8, 9, INK) + path("M-16 6C-8 2 -8 -14 4 -14C16 -14 16 2 26 6C16 12 -8 12 -16 6Z", INK), 16, 52, 1.05) + g(path("M-12 60V24C-10 14 -4 12 2 12C10 12 16 14 18 24V60Z", INK) + circle(3, 4, 7, INK) + path("M-13 2C-6 -2 -4 -12 3 -12C10 -12 12 -2 19 2C10 8 -6 8 -13 2Z", INK), 72, 104, 1), H(INK, 158, 151, 30, 34, OLDSERIF, "800"), X(100, 258, y=48, h=64), T("HERITAGE · INTEGRITY · TRADITION", 9, WHITE, 148, x=150, y=138, family=OLDSERIF))


def troops(k):
    w = "M300 0H60C120 30 200 10 300 40Z"
    return path(w, "#2438a0") + path("M180 24C220 26 260 34 300 50V30C260 14 220 16 180 14Z", "#d8262c") + "".join(star(x, y, 6, WHITE) for x, y in ((194, 34), (216, 40), (240, 32), (264, 26), (286, 14))) + rect(0, 4, 80, 3, "#d8262c", opacity=.4) + rect(0, 10, 80, 3, "#d8262c", opacity=.4) + rect(20, 48, 72, 64, "#d8262c") + "".join(rect(20, y, 72, 5, WHITE) for y in range(53, 110, 10)) + rect(20, 48, 34, 30, "#2438a0") + "".join(star(x, y, 2.6, WHITE) for x in (26, 36, 46) for y in (54, 63, 72)) + path("M26 112C28 96 36 90 42 88C38 82 36 74 40 68C46 58 62 60 66 72L62 76C62 82 60 86 58 88C66 92 68 100 68 112ZM68 112C66 104 70 100 74 98C70 92 72 86 78 86C86 86 86 94 82 98C88 100 90 106 90 112Z", "#2438a0") + T("SupportOurTroops.org", 6.4, "#2438a0", 56, x=56, y=119)


plate("Montana Support Our Troops", [(0, "#f6f6f8"), (1, "#e2e3e6")], troops, H("#d8262c", 172, 153, 30, 32, FAT, "900", "#22307a", 3), XI(94, 252, y=44, h=68, s=6.2), T("Support Our Troops!", 25, "#d8262c", 166, x=152, y=143, family=BRUSH, stroke="#22307a", sw=1.6), low=True)


def tech(k):
    c = "#b0743c"
    return border(12, 10, 270, 134, c, 2.4, top=(62, 236), foot=(156, 238)) + path("M11 58H51V68H46V64H36V86H40V90H22V86H26V64H16V68H11Z", c) + path("M16 70H24L31 80L38 70H46V88H40V80L31 91L22 80V88H16Z", c, stroke="#393b3d", sw=1.2) + T("MontanaTech", 9, c, 50, x=31, y=101, weight="800")


plate("Montana Tech", "#393b3d", tech, H("#b0743c", 156, weight="600"), X(90, 280), T("GO DIGGERS", 14, "#b0743c", 78, x=197, y=133, family=ROUND, weight="600"), bolts=WHITE)

plate("Montana Timber Legacy Foundation", [(0, "#cfdce4"), (.35, "#a8b87a"), (.7, "#e8d45a"), (1, "#e6e2d4")], peaks(0, 300, 76, 8, 6, 8, "#8fa584", "#f2f4f2", "#7f9674") + path("M0 80C100 70 200 84 300 76V104H0Z", "#d8b82a", .7) + path("M0 112C100 104 200 124 300 116V150H0Z", "#ece8dc") + g(rect(0, 0, 90, 14, "#8a6a4a", rx=6) + circle(90, 7, 8, "#c8a47a", stroke="#5a4028", sw=1) + circle(90, 7, 4, "none", stroke="#8a6a4a", sw=1), 120, 118, 1, rotate=3) + g(sh.horse_standing("#7a4a24"), 312, 52, -1.02, 1.02) + path("M224 66C232 58 244 58 250 66L246 88H230Z", "none", stroke=INK, sw=2.4) + path("M250 92L212 124", "none", stroke=INK, sw=1) + path("M246 54L268 50L276 58L262 70Z", "#f2e8d4", .9), H("#a8502c", 160, 152, 29, 30, SLAB, "900", "#4a2414", 1.6), XD(20, 208), T("TIMBER HERITAGE", 15, "#a8502c", 144, x=150, y=147, family=SLAB, weight="900", stroke="#4a2414", sw=.8))


def camo(cols, seed=3, n=520, u=6):
    import random
    q = random.Random(seed)
    d = {}
    for _ in range(n):
        c, x, y = q.choice(cols), q.randrange(0, 300 // u) * u, q.randrange(0, 150 // u) * u
        w = q.choice((1, 2, 3)) * u
        d.setdefault(c, []).append(f"M{x} {y}h{w}v{u}h{-w + u}v{u}h{-u}Z")
    return "".join(path("".join(v), c) for c, v in d.items())


plate("Montana Veterans Alliance", "#a49a80", camo(("#7f7a62", "#5f5c4c", "#c4baa0", "#8f8a70")) + border(16, 10, 272, 128, "#2f2e2a", 2.6, top=(66, 232)), H("#3f3d38"), X(64, 246))

plate("Montana Weed Control Association", [(0, "#8fd0f0"), (.35, "#dff0f8"), (.6, "#f4f0a8"), (.8, "#b8d878"), (1, "#d8ecc0")], peaks(40, 300, 74, 26, 10, 5, "#8fb8dc", WHITE, floor=78) + blooms(40, 60, 62, 300, 78, ("#f2d83a", "#e8c42a", "#a8c85a"), 5, (3, 6)) + "".join(put(cow("#4a4a3a"), (0, 0, 60, 42), x, y, w=15) for x, y in ((100, 118), (130, 126), (164, 116), (190, 126), (214, 118), (240, 124), (262, 116))) + put(rider("#5a3420", "#e8d4b0"), RIDER, 30, 96, h=104) + path("M6 70V150M-4 100H30", "none", stroke="#c8bca4", sw=4), H("#1f4a6a", 158, 150, 30, 36, "'Optima','Gill Sans',serif", "700", WHITE, 2), XD(92, 286), T("Montana Weed Control Association", 11, "#1f4ab0", 148, x=151, y=139, family="'Papyrus','Optima',serif", stroke=WHITE, sw=1.6))

plate("Montana Wild Sheep Foundation", "#080808", topo("#5a5a5a", .7, 5, ((60, 40), (220, 110), (280, 20)), 9, 9) + g(varsity.ram("#5c5c5c", "#4c4c4c", "#2c2c2e", "#d8d8d8").replace("#ffffff", "#77787a"), 138, 80, 1.55, rotate=-18), H(weight="700", w=162), X(66, 248, y=49, h=66), T("MONTANA WILD SHEEP FOUNDATION", 9.6, WHITE, 168, x=150, y=143, weight="800"))

plate("Montana Wildlife Federation", "#f29a34", circle(34, 30, 24, "#f06a2c") + path("M0 46C80 34 200 50 300 36V150H0Z", "#c0a484") + path("M0 64C90 40 200 70 300 50V150H0Z", "#6a7a5f") + path("M90 100C160 60 240 90 300 74V150H60Z", "#4a5f4c") + path("M150 150C200 110 260 116 300 100V150Z", "#35463a") + path("M0 60C50 80 100 120 150 150H0Z", "#4aa8cc") + path("M0 84C40 100 80 130 110 150H0Z", "#2f86ac") + put(sh.trout("#0f3a4c", "#0f3a4c", "#0f3a4c"), (4, 0, 274, 64), 20, 128, w=62, rotate=-10) + put(bull(INK), BULL, 278, 96, h=72, flip=True) + fit("motifs.duck_flight", 258, 40, w=40, c=INK) + meadow(170, 300, 128, INK, 4, 20, 60, 1), H(weight="800", w=164), X(48, 232, y=43), T("Montana Wildlife Federation", 11.4, WHITE, 130, x=150, y=141) + rect(260, 122, 34, 22, INK) + T("MONTANA WILDLIFE", 4, WHITE, 30, x=277, y=127) + T("FEDERATION", 4, WHITE, 24, x=277, y=142) + put(bison(WHITE), BISON, 277, 133, w=14))

GREYFLAG = dict(red="#36373a", white="#7d7e82", blue="#2f2f33", stars="#77787c")
plate("Montana Youth Sports Association", "#36373a", lambda k: flag(0, 0, 300, 150, "#343538", k.lin([(0, "#3f4044"), (.5, "#85868a"), (1, "#3f4044")]), "#343538", "#6a6b70", (6, 6)), H(w=148), X(54, 246, y=54, h=68))

plate("Move Over Montana", "#050505", flag(0, 0, 300, 150, "#050505", "#6a7a80", "#050505", "#7a8a90", (6, 6)) + "".join(rect(x, 107, w, 17, c) for x, w, c in ((0, 54, "#f01c1c"), (54, 64, "#1c1cf0"), (118, 64, WHITE), (182, 64, "#7cf01c"), (246, 54, "#f4f01c"))) + path("M88 131L104 117V124H194V117L210 131L194 145V138H104V145Z", "#f4f01c") + rect(118, 142, 64, 8, "#6a7a80"), H(), X(58, 244, y=36, h=68), T("SLOW DOWN", 10.4, INK, 58, x=150, y=119, family=OLDSERIF) + T("IT'S THE LAW", 10.4, INK, 62, x=150, y=134.6, family=OLDSERIF) + T("MOVE OVER", 9.4, WHITE, 58, x=150, y=149, family=OLDSERIF))

plate("Mule Deer Foundation", [(0, "#d8782a"), (.4, "#c89a4a"), (.65, "#8a9a3a"), (1, "#5f6f2c")], peaks(0, 300, 96, 24, 7, 9, "#7a6f4a", None, "#6a6040", o=.7) + path("M0 106C60 98 140 100 200 112L300 90V150H0Z", "#7f8f34") + path("M0 112C60 116 120 122 170 124C220 128 260 124 300 128V150H0Z", "#3a3a34") + "".join(put(sh.buck("#3a3a2c", "#3a3a2c", "#3a3a2c"), (6, -2, 64, 70), x, y, h=h, flip=f) for x, y, h, f in ((62, 104, 42, False), (138, 104, 44, True), (176, 108, 30, False), (206, 106, 38, False), (232, 108, 32, True), (258, 102, 44, True))) + path("M36 124C40 100 30 90 20 92C28 84 34 84 38 78C30 60 14 58 12 36M22 58L8 52M16 48L22 34M38 78C48 62 58 56 56 34M50 60L62 52M56 46L50 30", "none", stroke="#4a241a", sw=4, cap="round"), H("#5a5a5c", 158, 150, 30, 32, FAT, "900", "#c8c4b8", 1.2), X(56, 248, y=41, h=66), T("MULE DEER FOUNDATION", 13, WHITE, 196, x=153, y=136, family=FAT, style="italic"), low=True)


def rex(k):
    b = "#e8d49a"
    ribs = "".join(path(f"M{112 + i * 14} {48 + i}C{100 + i * 14} 70 {104 + i * 14} 100 {116 + i * 13} {120 - i * 4}", "none", stroke=b, sw=4.4, cap="round") for i in range(9))
    spine = "".join(rect(100 + i * 13.6, round(34 + 6 * ins.math.sin(i / 3), 1), 10, 14, b, rx=3, stroke="#8a7444", sw=.6) for i in range(15))
    return clouds(((50, 30, 50), (220, 80, 60), (130, 110, 50)), "#8f9cd4", .5) + ribs + spine + g(trex(b, "#5a4a24"), 0, 44, 1.02) + rect(0, 134, 300, 16, INK)


plate("Museum of the Rockies", [(0, "#3a4a9a"), (.6, "#6a7ac0"), (1, "#4a5aa8")], rex, H("#f2b030", 172, 152, 33, 36, "'Bookman Old Style','Georgia',serif", "800", INK, 3), XI(76, 228, y=43, h=66, s=6), T("Museum of the Rockies", 17, "#f2b030", 176, x=150, y=147, family=OLDSERIF, stroke=INK, sw=2.4) + rect(0, 11, 60, 16, "#f2b030") + T("explore", 14, INK, 54, x=30, y=23.6, family=OLDSERIF))

kid = lambda c, p, h, s=1: g(circle(12, 6, 5, "#d8a07a") + path("M5 6C5 -2 20 -2 20 8L16 4Z", h) + path("M6 13H18L22 26L19 28L16 22V34H8V22L4 30L1 28Z", c) + path("M8 34H12L8 54H3ZM12 34H17L20 54H15Z", p), 0, 0, s)
plate("National Wildlife Federation", [(0, "#c8b8d8"), (.4, "#9fc0b8"), (1, "#7fb09a")], peaks(0, 240, 74, 16, 9, 6, "#8a5a9a", None, "#e8784a") + peaks(100, 300, 70, 30, 7, 9, "#6a7ab0", None, "#d8885a") + "".join(conifer(x, b, h, c) for x, b, h, c in ((96, 100, 56, "#3a6a5a"), (118, 104, 40, "#4a7f6a"), (176, 100, 34, "#4a7f6a"), (232, 96, 60, "#2f5f54"), (254, 104, 70, "#3a6a5a"), (276, 100, 48, "#4a7f6a"))) + path("M0 116C100 96 200 104 300 112V150H0Z", "#7fae7a") + path("M100 130C150 112 230 114 300 122V142C240 134 160 140 100 146Z", "#6fb0c4") + g(kid("#5a7a9a", "#3a4a6a", "#4a3424"), 2, 56, 1.3) + g(kid("#e85a8a", "#3f6ab0", "#5a2a1c"), 30, 60, 1.25) + put(sh.buck("#8a5a34", "none", "#c8a07a"), (6, -2, 64, 70), 244, 122, h=42) + fit("motifs.duck_flight", 146, 124, w=20, c="#4a4038"), H("#e23a4a", 148, 151, 29, 32, FAT, "900", "#7a1a2a", 1.4), XI(72, 230, y=42, h=64, s=6), T("no child", 17, INK, 66, x=100, y=140, family=MY, style="italic") + T("left inside", 17, INK, 80, x=196, y=140, family=MY, style="italic"), low=True)

plate("Native Ecosystems Council", "#3a3c3e", border(38, 8, 232, 130, WHITE, 2.2, top=(72, 230), foot=(144, 222)), H(), X(84, 268), T("1889", 21, WHITE, 74, x=183, y=136, family=FAT) + circle(144, 120, 1.8, WHITE) + circle(222, 120, 1.8, WHITE))

plate("Neighbor to Neighbor", [(0, "#e8923a"), (.5, "#f0a63a"), (.75, "#e88a6a"), (1, "#7a4aa8")], circle(60, 86, 52, "#fbf0a0") + peaks(0, 300, 122, 96, 13, 7, "#d86a9a") + peaks(0, 300, 132, 112, 15, 9, "#8a5ab8") + path("M0 126H60L80 136H200L240 128H300V150H0Z", "#4a2a7a") + spires(0, 50, 130, 14, 34, "#3a1f64", 9, 3) + spires(168, 196, 134, 16, 30, "#3a1f64", 8, 4) + spires(250, 300, 130, 12, 26, "#3a1f64", 9, 5) + path("M24 142C20 134 28 132 26 122C34 130 38 136 32 142Z", "#f2c02a") + path("M240 18L276 10", "none", stroke="#fbe88a", sw=2) + circle(240, 18, 2.4, "#fbf0a0") + stars(24, 100, 6, 296, 50, "#fbe8a0", 4), H(WHITE, 172, 154, 31, 34, OLDSERIF, "700"), XI(54, 256, y=41, h=60, s=6, chars="RVK.318"), T("Our Last Best Place", 17, WHITE, 160, x=150, y=143, family="'Bernhard Modern','Optima',serif"))

# ------------------------------------------------------------------ page 4

steer = lambda c=INK: cow(c) + path("M50 2C46 -4 44 -6 46 -9M56 6C60 0 64 -2 66 -6", "none", stroke=c, sw=2)
rope = lambda d, w=5: path(d, "none", stroke="#6a4a10", sw=w + 1.4, cap="round", join="round") + path(d, "none", stroke="#f0dc7a", sw=w, cap="round", join="round") + path(d, "none", stroke="#a8842a", sw=w, join="round").replace("<path", '<path stroke-dasharray="1.2 4"')
plate("Northeast Montana Fair Rodeo Committee", [(0, "#4a7ac0"), (.4, "#4aa8a0"), (1, "#6ab84a")], rope("M84 22L20 8C10 14 14 30 22 44L30 64L46 78L48 100L60 122") + rope("M220 20L274 30V138") + rope("M226 128H262") + put(rider(INK), RIDER, 28, 126, h=42) + put(steer(), (0, -9, 66, 52), 56, 130, h=24) + put(rider(INK), RIDER, 80, 126, h=42, flip=True) + put(mascots.bronc_rider(INK), (-6.3, 3, 86.3, 87), 256, 124, h=44), H("#1f8a3a", 132, 151, 30, 36, "'Cooper Black',Georgia,serif", "900", INK, 3, "Montana"), XI(66, 254, y=39, h=66), T("Rodeo", 42, "#f2c42a", 134, x=148, y=144, family="'Cooper Black',Georgia,serif", weight="900", stroke="#4a3410", sw=3, rotate=-3))

plate("Montana Trucking Association Foundation", "#060606", peaks(0, 300, 60, 32, 9, 5, "#8f8f90", "#e4e4e4", "#6f6f70", floor=66) + path("M0 58C80 50 200 66 300 56V104H0Z", "#5a5a5b") + spires(0, 300, 92, 14, 32, "#3a3a3b", 6, 4, 94) + circle(34, 28, 10, "#6f6f70") + g(semi(WHITE, "#060606"), 16, 74, .72), H("#cfcfcf", 146, 150, 27, 32, FAT, "800"), X(74, 262, y=40, h=68), T("DRIVEN", 10.4, WHITE, 36, x=151, y=140, weight="800") + montana(266, 124, 26, 18, "#7f7f80") + T("406", 6.6, WHITE, 13, x=280, y=134))

plate("Montana Mobile Museum", "#060606", topo("#3f3f3f", .7, 8, ((90, 50), (190, 90), (270, 40)), 8, 9) + border(8, 13, 284, 122, "#8f8f8f", 2.2, top=(70, 230), foot=(210, 292)) + g(path("M0 40L10 28L40 24L52 14H86L96 24L116 26L112 38L104 48H14Z", INK, stroke=WHITE, sw=1.6, join="round") + path("M54 18L-22 10V7L56 13Z", INK, stroke=WHITE, sw=1.4) + rect(-30, 5, 10, 7, INK, stroke=WHITE, sw=1.4) + "".join(circle(x, 44, 5, INK, stroke=WHITE, sw=1.4) for x in range(18, 106, 12)) + path("M8 38H114M60 20H84M66 14V8H78V14", "none", stroke=WHITE, sw=1.2), 108, 96, 1) + "".join(T(t, 5.6, WHITE, 16, x=14, y=100 + i * 6) for i, t in enumerate(("12,799", "12,649", "12,612", "12,551", "12,540", "12,469", "12,500"))) + T("1,820", 5.6, WHITE, 13, x=22, y=36) + T("406", 5.6, WHITE, 9, x=276, y=110), H(), X(62, 246, y=39, h=66))

plate("Montana Motorcycle Safety Foundation", "#040404", path("M116 122H186L182 136H112Z", "none", stroke=WHITE, sw=1.4), H(), X(58, 242, y=46, h=68), T("DIRT", 12, WHITE, 26, x=131, y=134, family=FAT, style="italic") + rect(146, 123, 38, 12, WHITE) + T("LEGAL", 11, INK, 32, x=165, y=133, family=FAT, style="italic"))


def kingfisher(k):
    b = path("M10 78C2 50 14 30 30 24L70 28L60 60C54 84 40 102 22 108Z", "#4a6f94", stroke=INK, sw=1.2) + path("M30 48C44 42 58 46 60 58C52 72 40 76 30 70Z", WHITE) + path("M26 66C38 74 52 70 58 62L54 76C44 84 32 82 24 78Z", "#b8623a") + path("M28 30C22 18 26 6 40 6C54 6 60 16 60 24L96 32L60 38C48 44 34 42 28 30Z", "#3f658c", stroke=INK, sw=1.2) + path("M30 14L18 4L30 6L24 -6L38 2L40 -8L48 6Z", "#3f658c", stroke=INK, sw=1) + path("M34 40C44 44 56 42 62 38L58 50C48 52 38 50 34 40Z", WHITE) + circle(54, 22, 2.4, INK) + path("M60 24L98 32L60 34Z", "#4a4a50")
    leaf = lambda x, y, r, s=1: g(path("M0 0C-16 -4 -20 -20 -8 -32C6 -26 12 -10 0 0Z", "#d8a83a", stroke="#6a4a14", sw=1) + path("M0 0L-7 -28M-3 -10L-12 -14M-3 -10L4 -16M-5 -18L-12 -22", "none", stroke="#6a4a14", sw=.7), x, y, s, rotate=r)
    return peaks(80, 300, 74, 36, 7, 5, "#d8d0a4", None, "#bfb884") + path("M60 92C140 84 220 90 300 84V150H0V110Z", "#8fc4dc") + "".join(path(f"M{x} {y}q20 -4 44 0t44 0", "none", stroke="#3f7a9a", sw=1) for x, y in ((90, 100), (140, 110), (80, 136), (190, 98), (150, 142))) + path("M0 116L90 104L92 110L0 126Z", "#6a4a2c") + g(b, 0, 14, .92) + leaf(30, 146, 20, 1.1) + leaf(64, 148, -10) + leaf(12, 148, -40) + leaf(262, 146, -20, 1.2) + leaf(290, 138, 30, 1.1) + leaf(296, 100, 10) + path("M272 150C280 120 290 90 296 60", "none", stroke="#5a3a1c", sw=2.4)


plate("Montana Natural History Center", [(0, "#a8d8ea"), (.4, "#f2eeb4"), (1, "#8fc4dc")], kingfisher, H(INK, 164, 158, 31, 36, ROUND, "700"), XI(88, 270), T("Montana Natural History Center", 11, INK, 134, x=166, y=127, family="'Papyrus','Optima',serif", stroke="#dff0f4", sw=2))

plate("Montana Neighborhood Development Corporation", "#0f1220", border(13, 6, 276, 134, WHITE, 2.4, top=(66, 230)), H(), X(68, 252))


def strip(k):
    q = blooms(330, 0, 6, 300, 150, ("#3f6a2c", "#4f7f34", "#2f5524", "#5f8f3c", "#38602a"), 8, (2.4, 6))
    return path("M0 0H110C60 12 20 26 0 30Z", "#6fa04a") + q + path("M150 62L166 40L172 96H160Z", "#9fb84a") + put(plane("#f0f2f4", "#5a6a7a", "#2a5a9a"), PLANE, 54, 122, w=104)


plate("Montana Pilots Association Air Safety & Education Foundation", "#47752f", strip, H(WHITE, 156, 150, 28, 34, SLAB, "800"), X(56, 250), T("MONTANA PILOTS ASSOCIATION", 12, WHITE, 146, x=184, y=139, family=OLDSERIF, weight="400"))


def blueline(k):
    k.defs.append(f'<clipPath id="{k.id("st")}">{montana(8, 6, 284, 136, WHITE)}</clipPath>')
    return f'<g clip-path="url(#{k.id("st")})">' + flag(8, 6, 284, 117, "#6a5f58", "#3f3c3c", "#4a4644", "#a59a90", (5, 4), .4) + rect(8, 68, 284, 18, "#1f6a9a") + rect(8, 122, 130, 30, "#4a4644") + "</g>" + montana(8, 6, 284, 136, "none", stroke=WHITE, sw=2.6)


plate("Montana Police Protective Association Foundation", "#343639", blueline, H(WHITE, 154, 150, 34, 32, ROUND, "800"), X(66, 260, y=44, h=68))

plate("Montana Public Policy Center", "#1c1203", put(gadsden("#4a4540", "#1c1203"), GADSDEN, 230, 78, h=150, flip=True) + put(gadsden("#f8d42a", "#1c1203"), GADSDEN, 38, 74, h=56), H("#f8d42a", 158, 150, 31, 36, ROUND, "800"), X(74, 258, fill="#f8d42a"), T("DON'T TREAD ON ME", 20, "#f8d42a", 146, x=150, y=142, family=CON, weight="800"))

plate("Montana Public Radio", [(0, "#8fb0dc"), (.35, "#f2ece0"), (.55, "#e0b85a"), (1, "#e8d078")], clouds(((150, 30, 60), (60, 24, 40), (250, 40, 50)), "#f6ece6", .9) + path("M0 62L30 52L70 50L96 62L300 70V90H0Z", "#c08a5a") + path("M196 60L236 52L270 54L300 60V74H190Z", "#b07a5a") + path("M0 74C80 70 200 84 300 74V150H0Z", "#dfae44") + path("M60 92C120 84 180 104 240 92C270 88 290 92 300 94V100C260 98 230 108 180 108C120 108 90 98 60 100Z", "#a8c4dc") + blooms(40, 0, 96, 60, 122, ("#5a7a34", "#7a8f3c", "#486428"), 3, (3, 6)) + blooms(40, 220, 84, 300, 100, ("#6a8a3c", "#4a6a2c"), 4, (2, 4)) + path("M0 122C100 112 200 126 300 118V150H0Z", "#ecd48a"), H("#6a1428", 158, 150, 30, 34, ROUND, "800"), XI(56, 246), rect(71, 121, 8, 13, INK, rx=4) + path("M68 128C68 138 82 138 82 128M75 136V141", "none", stroke=INK, sw=1.4) + T("Montana Public Radio", 16, INK, 144, x=158, y=135, family=MY, weight="500") + T("A Service of the University of Montana", 6.4, INK, 98, x=152, y=146))

plate("Montana Raptor Conservation Center", [(0, "#bfe4f4"), (.5, "#a5d8ee"), (1, "#4f9a9a")], peaks(80, 300, 100, 80, 13, 5, "#6fb0d4", "#e4f2f8") + spires(0, 300, 142, 8, 26, "#4f8f7a", 9, 6, 150) + path("M-4 36L6 32L80 150H62Z", "#c8b49c", stroke="#6a5a48", sw=1) + path("M14 106C2 80 6 56 18 46C24 40 42 40 46 50C56 66 54 92 40 106L36 128L26 130L22 108Z", "#2f2420") + path("M20 48C16 34 24 24 34 24C44 26 48 38 44 50C36 56 26 54 20 48Z", WHITE) + path("M22 30L12 34L14 42L24 38Z", "#f2b82a") + circle(28, 32, 1.6, INK), H("#5a0f6a", 196, 150, 30, 32, SLAB, "900", WHITE, 2), XI(92, 284), T("Montana Raptor Center", 13, "#f2ec8a", 182, x=151, y=133, family=SLAB, weight="800", stroke="#2f5a4a", sw=2))

plate("Montana Safety Service Council", "#3a3b3f", montana(8, 4, 278, 138, "#fafcff") + path("M18 40L36 14L52 36L62 26L74 40", "none", stroke="#3a3b3f", sw=3.4), H(DK), XD(76, 266))


def sheriffs(k):
    return rect(0, 28, 300, 100, "#d4d4d4") + "".join(rect(0, y, 300, .8, "#4a4a4a") for y in range(38, 60, 5)) + circle(152, 74, 42, WHITE) + peaks(0, 300, 128, 46, 7, 6, "#5a5a5a", "#f4f4f4", "#1f1f1f", floor=128) + put(rider(INK), RIDER, 158, 62, h=46) + spires(0, 70, 128, 20, 56, INK, 11, 3, 128) + spires(240, 300, 128, 20, 56, INK, 11, 4, 128) + rect(0, 128, 300, 22, "#050505") + rect(3, 3, 294, 144, "none", rx=12, stroke=WHITE, sw=1.4) + T("Est. 1929", 10, WHITE, 38, x=30, y=24)


plate("Montana Sheriffs and Peace Officers Association", "#050505", sheriffs, H(weight="600"), dict(fill=INK, x0=62, x1=246, y=54, h=68, edge="#e4e4e4", ew=.5), T("Montana Sheriffs and", 10, WHITE, 72, x=99, y=142) + fit("badges.sheriff_star", 148, 138, h=18, c=WHITE, paper=INK) + T("Peace Officers Assoc.", 10, WHITE, 76, x=199, y=142))

plate("Montana Snowbowl Volunteer Ski Patrol", [(0, "#c8cbe4"), (.4, "#eceef6"), (1, "#c4c4d0")], circle(50, 18, 22, "#f4f0c8") + peaks(80, 300, 84, 40, 7, 6, "#a8a4c8", WHITE) + spires(110, 300, 104, 8, 20, "#7f8a94", 8, 3) + path("M0 60L300 130V150H0Z", "#dcdce6") + put(skier("#b8402a", "#4a4a54", INK, "#5a3a2a"), SKIER, 46, 92, h=112) + put(skier("#d84a2a", "#8a8f9a", INK, "#5a4a8a"), SKIER, 270, 52, h=74, flip=True), H("#9fc0b8", 172, 152, 30, 32, SLAB, "900", "#3a4a5a", 2.4), XI(74, 236, y=43, h=64, s=6), T("SKI & BOARD", 13.6, "#d0502c", 98, x=152, y=130, family=FAT, stroke="#4a2414", sw=1) + T("THE LAST BEST PLACE", 13.6, "#d0502c", 172, x=152, y=144, family=FAT, stroke="#4a2414", sw=1), low=True)

ghost = lambda x, b, h, c="#eaf4fc", d="#8fc0e4": path(f"M{x} {b - h}C{x + h * .1:.0f} {b - h * .8:.0f} {x + h * .08:.0f} {b - h * .7:.0f} {x + h * .14:.0f} {b - h * .6:.0f}C{x + h * .1:.0f} {b - h * .5:.0f} {x + h * .2:.0f} {b - h * .3:.0f} {x + h * .2:.0f} {b}H{x - h * .2:.0f}C{x - h * .2:.0f} {b - h * .3:.0f} {x - h * .1:.0f} {b - h * .5:.0f} {x - h * .14:.0f} {b - h * .6:.0f}C{x - h * .08:.0f} {b - h * .7:.0f} {x - h * .1:.0f} {b - h * .8:.0f} {x} {b - h}Z", c, stroke=d, sw=1) + path(f"M{x + h * .05:.0f} {b - h * .7:.0f}L{x + h * .1:.0f} {b}", "none", stroke=d, sw=2)
plate("Montana Snowmobile Association", [(0, WHITE), (.25, "#2f86c8"), (.6, "#1a5fa8"), (.75, "#a8d0ec"), (1, WHITE)], "".join(ghost(x, b, h) for x, b, h in ((20, 118, 90), (44, 122, 100), (66, 118, 60), (96, 122, 104), (128, 120, 96), (160, 120, 50), (196, 120, 60), (228, 122, 76), (258, 120, 60), (284, 124, 100))) + path("M0 116C100 108 200 124 300 112V150H0Z", "#f4f9fd") + path("M0 128H300V150H0Z", WHITE), H("#e8505a", 156, 152, 30, 34, WEST_, "900", "#4a86b8", 2), XD(64, 254, y=41, h=66), T("Winter Wonderland", 15, "#d0202e", 152, x=150, y=144, family=FAT, weight="900"))


def crayon(k):
    q = blooms(200, 0, 70, 300, 150, ("#5fb83a", "#3f9a2c", "#8fd04a", "#d83a4a", "#f2e04a", "#a84ac0", "#2f7a2c", "#f08ac0"), 12, (1.6, 4))
    dog = path("M0 60L6 34C4 24 14 16 24 18L48 10L58 0L62 6L76 8L74 14L62 20C58 32 48 38 34 38L26 40L20 60H12L14 44L6 60Z", INK)
    cat = path("M0 40C2 28 8 22 16 20L20 6L26 10L32 6L32 18C28 24 28 30 26 40Z", INK)
    return peaks(60, 300, 74, 34, 6, 7, "#6a4ac8", None, "#8a6ae0") + path("M0 56C100 46 200 62 300 50V90H0Z", "#5fc4a8") + q + meadow(0, 300, 148, "#1f7a24", 4, 22, 160, 1.4) + g(dog, 14, 82) + g(cat, 62, 110)


plate("Montana Spay Neuter Task Force", [(0, "#8fc8f0"), (.4, "#b8a8f0"), (1, "#7fd04a")], crayon, H("#5a1a14", 158, 92, 30, 36, HAND, "800"), dict(fill="#2a0f0a", x0=90, x1=284, y=41, h=66), T("SPAY-NEUTER TASK FORCE", 11.4, "#f0a02a", 138, x=166, y=139, stroke="#5a2a10", sw=1.4), low=True)


def iaff_mt(k):
    arm = path("M-14 -14L-31 -34C-18 -47 18 -47 31 -34L14 -14Z", "#24305f")
    return g("".join(g(arm, rotate=a) for a in (0, 90, 180, 270)) + circle(0, 0, 24, "#d8242c", stroke="#24305f", sw=2.4) + g(skull("#f4eede", INK, "#17171b"), 0, 0, 1.25) + T("18", 11, WHITE, x=-34, y=4, family=OLDSERIF) + T("89", 11, WHITE, x=34, y=4, family=OLDSERIF) + ins.arc_text("MONTANA", 35, 0, 7, WHITE, span=56), 42, 73, .98)


UNION = lambda: fire_union("#c8242c", INK, "#c8242c", ink=WHITE)
plate("Montana State Council of Professional Fire Fighters", "#fdfdfd", iaff_mt, H(DK, 154, 145, 27, 34, ROUND, "800"), XD(90, 276, y=37, h=65), T("PROFESSIONAL", 17, "#d8242c", 138, x=145, y=127, family=SLAB, weight="900", stroke="#7a1018", sw=.6) + T("FIRE FIGHTERS", 17, "#d8242c", 156, x=147, y=143, family=SLAB, weight="900", stroke="#7a1018", sw=.6) + fit("badges.fire_cross", 273, 125, h=34, fill="#c8242c", centre="#c8242c", letter="F", lc=WHITE))

plate("Montana State Fire Chiefs' Association", [(0, "#e0402a"), (.35, "#f6b08a"), (.7, WHITE), (1, WHITE)], path("M0 150C4 118 14 108 26 104C18 96 18 88 20 82L12 80C14 70 24 66 28 62C44 60 48 72 48 80L52 84L46 88C46 96 44 102 40 104C54 108 60 114 66 126L84 114L88 120L68 138L62 150Z", "#4a2f34") + path("M76 104C84 100 92 106 92 112L84 122Z", "#4a2f34") + fit("badges.fire_cross", 34, 40, h=54, fill="#a8b0b8", centre="#d8242c", letter="FD") + rect(236, 16, 1.4, 34, "#6a4a2a") + g(flag(0, 0, 24, 16, "#d8242c", WHITE, "#24386f", n=(3, 2)), 238, 16, 1, rotate=8) + rect(292, 14, 1.4, 34, "#6a4a2a") + g(rect(0, 0, 24, 16, "#3a2a7a") + circle(12, 8, 4, "#e8c84a"), 266, 18, 1, rotate=-8), H("#a8bcc4", 154, 152, 31, 34, SLAB, "900", "#3a3a44", 2), XI(90, 280), T("Montana Firefighters", 14.6, "#f2d02a", 142, x=155, y=139, weight="800", stroke=INK, sw=2.4) + fit("badges.fire_cross", 274, 132, h=22, fill="#e8c84a", centre="#3a2f24"), low=True)

plate("Montana State Golf Association", "#f0f1f3", lambda k: "".join(ellipse(x + (9 if j % 2 else 0), y, 7, 6, "#e6e8ea") for j, y in enumerate(range(6, 150, 13)) for x in range(6, 300, 18)) + "".join(path(d, "none", stroke="#8aa0b8", sw=1.2) for d in ("M70 60L96 30L110 42L132 18L150 34L176 14L196 40L214 26L240 52L262 34L290 66", "M132 18L128 40L140 56M176 14L172 34L186 50M240 52L232 70")) + border(6, 7, 288, 134, "#24466f", 2.2, top=(78, 252), foot=(210, 294)) + rect(98, 124, 196, 3, "#4a9a3a") + circle(30, 34, 22, "#24466f", stroke="#e8eef4", sw=1) + circle(30, 34, 14, "#6ab0d8") + path("M17 40C24 32 36 34 43 38A14 14 0 0 1 17 40Z", "#4a9a3a") + path("M30 38V26L36 28L30 31", "none", stroke=WHITE, sw=1) + ins.arc_text("MONTANA STATE", 17, 0, 5.4, WHITE, span=170, family=SANS, cx=30, cy=34) + ins.arc_text("GOLF ASSOCIATION", 20.6, 180, 5.4, WHITE, span=160, family=SANS, inside=True, cx=30, cy=34) + path("M276 124V66L286 70L276 76", "#e8505a", stroke="#8a2a34", sw=1), H(INK, 134, 148, 27, 33, ROUND, "700"), XI(60, 244), T("Together, We Are Montana Golf", 13, "#24466f", 138, x=168, y=120, family=HAND))

plate("Montana State Parks Foundation", [(0, "#8a6a94"), (.25, "#f0904a"), (.45, "#f4c46a"), (.55, "#c8765a"), (1, "#4a5a78")], clouds(((60, 14, 50), (180, 24, 60), (270, 12, 40)), "#e8705a", .5) + peaks(0, 300, 70, 52, 10, 4, "#4a4a6a", floor=78) + spires(230, 300, 78, 14, 36, "#2f3a44", 8, 3, 80) + "".join(rect((i * 53) % 260, 80 + i * 4.4, 40 + (i * 17) % 60, 1.6, ("#f2b06a", "#8a7a94", "#d8845a")[i % 3], .8, .7) for i in range(16)) + put(sh.canoe_people("#1f2430"), (2, 15, 116, 66.5), 80, 118, w=70) + path("M8 20C10 6 40 6 42 20Z", "none", stroke=WHITE, sw=1.4) + peaks(9, 41, 22, 10, 4, 3, WHITE, floor=22) + rect(7, 22, 38, 12, "#1f7ab0") + T("MONTANA", 6, WHITE, 34, x=26, y=28) + T("STATE PARKS", 4.4, WHITE, 30, x=26, y=33) + T("Explore More.", 7.6, WHITE, 42, x=28, y=46, family=OLDSERIF), H("#2a86c8", 162, 150, 29, 36, SLAB, "900", INK, 2.4), X(54, 250, y=40), T("MONTANA STATE PARKS", 14, "#3a9ad8", 164, x=151, y=142, family=FAT, weight="900", stroke=INK, sw=2), low=True)

plate("Montana State University: Bobcat Club", "#283d6b", border(9, 9, 280, 130, WHITE, 3.2, top=(66, 236), foot=(122, 236)) + g(varsity.cat_profile("#c0935a", "#a87a44", "#fdfdfd"), 50, 80, .74), H(w=156), X(100, 270), T("BOBCAT CLUB", 14, WHITE, 100, x=179, y=130, family=SLAB, weight="900") + rect(126, 132.4, 106, 1, "#c0935a") + T("ANNUAL SCHOLARSHIP FUND", 8.4, "#c0935a", 98, x=179, y=141, family=CON), bolts=WHITE)

college("Montana State University: Go Cats", "#1c4f9c", "#e8a92a", T("MONTANA STATE UNIVERSITY", 14.6, "#1c4f9c", 184, x=203, y=134, family=CON, weight="800"), "MSU", g(T("Go", 22, "#1c4f9c", 26, x=34, y=66, family=BRUSH, weight="800") + T("Cats", 38, "#1c4f9c", 62, x=36, y=94, family=BRUSH, weight="800") + path("M8 106C30 94 54 98 66 92C62 104 48 106 36 107L26 114L24 107Z", "#1c4f9c"), 0, 6, 1), x0=90, x1=274, foot=(106, 294))

plate("Montana Concerns of Police Survivors", "#3a3c3e", rect(0, 117, 300, 20, "#1f63a0") + circle(39, 70, 28, "#1f4a80", stroke="#c4ccd4", sw=1.4) + circle(39, 70, 18, "#e4e8ec") + star(39, 70, 17, "#1f4a80", points=5) + path("M30 60H48V74C46 80 42 82 39 84C36 82 32 80 30 74Z", "#1f63a0", stroke=WHITE, sw=1) + T("C.O.P.S.", 8, WHITE, 26, x=39, y=65, weight="900") + ins.arc_text("CONCERNS OF POLICE SURVIVORS", 21.6, 0, 5, WHITE, span=250, family=SANS, cx=39, cy=70) + ins.arc_text("MONTANA CHAPTER", 25, 180, 5, WHITE, span=94, family=SANS, inside=True, cx=39, cy=70), H(weight="800", w=158), X(88, 282), T("HONORING   FALLEN   OFFICERS", 11, WHITE, 178, x=151, y=131, weight="800"))

plate("Montana Council of Trout Unlimited", [(0, "#cfdfe0"), (.5, "#f2e6cc"), (1, "#e4d8c8")], "".join(ellipse((i * 47) % 300, 112 + (i * 13) % 36, 18, 9, ("#d8ccc0", "#e8d4c0", "#c4ccc8")[i % 3]) for i in range(26)) + path("M8 28C28 8 60 6 90 16L118 10L150 22C200 26 240 40 276 80C262 96 240 118 226 128C200 128 160 124 130 104C90 94 50 92 34 62L10 60C16 50 22 42 8 28Z", "#e4d09a", stroke="#8a7f5a", sw=1.2) + path("M250 94L300 56V148L240 122Z", "#d8c07a", stroke="#8a7f5a", sw=1) + path("M34 62C80 70 150 84 226 128C190 126 158 122 130 104C90 96 54 92 34 62Z", "#f4e8dc") + path("M56 34C62 46 62 56 54 66C70 66 76 50 70 36Z", "#e8907a", .8) + path("M170 26L196 6L212 40Z", "#c8ac5a", stroke="#8a7f5a", sw=1) + blooms(46, 100, 20, 260, 80, ("#5a5034",), 5, (.9, 1.7)) + circle(48, 28, 6, "#f2ecd4", stroke="#5a5034", sw=1.4) + circle(48, 28, 3, INK) + path("M6 56C18 48 28 44 38 46", "none", stroke="#8a7f5a", sw=1.4), H("#b0402e", 152, 152, 25, 30, OLDSERIF, "700"), XI(76, 228, y=40, h=66, s=6), T("MONTANA", 10, "#2f7a4a", 44, x=32, y=117) + "".join(put(sh.trout("#1f5a94", "#1f5a94", "#1f5a94"), (4, 0, 274, 64), x, 123, w=18) for x in (14, 33, 52)) + T("TROUT", 17, "#2f8a5a", 56, x=32, y=140, family=OLDSERIF, weight="800"), low=True)
