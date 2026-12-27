"""Arizona's cause and charity plates; the frame is in az.py."""

import math

from az import BLACK, CON, HAND, ITAL, MONT, T, az, dusk, flag_rays, paint, plate, saguaro
from fitted import fit
from greatlakes import INK, WHITE, recycle, ribbon
from kit import OLDSERIF, SERIF, circle, ellipse, g, line, path, rect, star
from lettering import lab

plate("4AZ Kids", BLACK, "", dict(w=137, size=23))
plate("Arizona Youth Charities", "#070506", "", dict(fill="#e8241f", w=137, size=23), T("ARIZONA YOUTH CHARITIES", 8.6, 122, fill="#c8281f", weight="400"), yr=dict(c=WHITE), num=dict(fill="#e8241f"))
plate("Empower", BLACK, "", dict(fill="#1a9be0", w=151, size=24), T("EMPOWER", 8, 39, fill="#1a9be0", y=140))


def rocker(k):
    """A long-haired singer in a top hat, an anonymous figure."""
    k.add(path("M0 150V74C8 62 18 60 28 60C48 62 66 72 72 92C76 112 76 132 74 150Z", "#0d0a0b"), path("M14 24L12 6C22 0 40 0 48 4L48 24C58 26 60 30 56 32C40 36 18 36 6 34C4 30 8 26 14 24Z", "#0d0a0b"), path("M10 32C6 50 4 66 2 84L20 92L46 90L60 84C54 66 54 48 52 32Z", "#0d0a0b"),
          path("M20 34C22 32 40 32 43 34C44 46 42 58 32 64C22 58 19 46 20 34Z", "#e9d8cc"), path("M20 41L29 40L28 46C25 48 22 46 20 41ZM43 41L34 40L35 46C38 48 41 46 43 41Z", INK), path("M27 56H37M31.4 46L30 51H33", "none", stroke="#6a3a34", sw=1), path("M20 34L16 60L24 70M43 34L48 62L40 70", "none", stroke="#0d0a0b", sw=5), path("M26 66L32 72L38 66L40 84H24Z", "#5a1218"))
    k.add("".join(lab(x, y, t, 17, "#e8241f", w, "'Papyrus','Bradley Hand','Marker Felt',fantasy", "700", stroke="#e8241f", sw=.5) for t, x, y, w in (("ALICE", 38, 92, 40), ("COOPER'S", 36, 107, 60))), path("M22 107V113M40 107V111M58 106V112M28 92V96", "none", stroke="#e8241f", sw=1.2, cap="round"))


plate("Alice Cooper's Solid Rock", [(0, "#d8201f"), (.4, "#b81a20"), (1, "#5a0c12")], rocker, dict(fill="#f8e81c", w=150, size=23, y=30), [T("SOLID ROCK", 17, 120, x=126, weight="900", y=140), T("TEEN", 7.6, 20, x=199, y=133, weight="800"), T("CENTERS", 7.6, 38, x=208, y=140, weight="800")], yr=dict(c=WHITE), num=dict(x0=98))


def chalk(k):
    k.add("".join(line((i * 53) % 300, (i * 37) % 150, (i * 53) % 300 + 40 * math.cos(i * 1.3), (i * 37) % 150 + 26 * math.sin(i * 1.3), "#7fb8a0", .5, .3) for i in range(46)), "".join(ellipse((i * 83) % 300, (i * 59) % 150, 34, 12, "#1c6a54", .28, rotate=i * 31) for i in range(14)))
    a = "M44 72C34 62 14 68 14 88C14 104 26 118 36 114C40 112 46 112 50 114C62 118 74 104 73 86C72 70 56 62 44 72Z"
    k.add(path(a, "#b8202c"), path(a, "none", stroke="#f0d8d4", sw=1.6), "".join(line(20 + (i * 11) % 44, 76 + (i * 13) % 32, 30 + (i * 11) % 44, 70 + (i * 13) % 32, "#e8606a", 1.4, .7) for i in range(16)), path("M44 72C44 64 46 58 52 52", "none", stroke="#e8e0d0", sw=2, cap="round"), path("M44 60C34 60 30 52 32 46C42 46 48 52 44 60Z", "#4aa85a", stroke="#cfe8cf", sw=1))


plate("All In For Arizona Schools", "#0f4d3c", chalk, dict(w=132, size=20, y=29, weight="500"), T("Support Our Schools", 17, 144, family=HAND, weight="400", y=128, x=152), yr=dict(c=INK, fill=INK, ink=WHITE), num=dict(fill="#f1f4ee"), bolts=True)


def tangle(k):
    p, w = "#5a2a92", WHITE
    k.add(path("M150 40C156 74 146 88 164 88C188 88 166 46 186 46C196 46 196 60 196 84C196 122 200 112 208 112C218 112 212 60 222 60C232 60 226 118 236 134C246 150 256 136 254 104L252 18C252 0 270 4 270 20V56C270 90 294 88 292 60V30C292 14 300 14 304 16", "none", stroke=w, sw=9, cap="round"))
    k.add(path("M22 30C10 34 6 46 10 56L2 68C1 71 4 72 7 72L6 78L10 81L8 86C8 92 14 94 22 92C28 100 28 116 20 150H74C70 128 62 116 52 108C44 98 48 84 52 66L48 36Z", p), path("M150 40C140 36 124 38 114 50C104 60 98 62 92 60", "none", stroke=w, sw=9, cap="round"))
    brain = path("M20 38C10 28 20 12 34 12C44 2 64 2 72 8C88 6 104 16 104 30C112 42 102 56 90 56C84 60 94 74 90 82C84 84 82 66 74 60C62 66 52 62 50 56C36 60 20 52 20 38Z", w) + path("M30 22C40 18 44 26 38 32M50 10C48 20 58 22 60 14M70 12C66 24 78 26 82 18M90 22C84 30 92 36 98 32M28 42C36 36 46 40 44 48M56 34C62 28 72 34 66 42M78 40C84 36 92 42 86 50M48 30C54 26 60 30 58 36", "none", stroke=k.face, sw=2.2, cap="round")
    k.add(brain, path("M14 58L24 56M22 92C30 90 34 86 36 82M34 104L40 122L36 140M46 112L58 134", "none", stroke="#ffce1c", sw=2.4, cap="round"), "".join(circle(x, y, 9.4, c, stroke=WHITE, sw=2.2) for x, y, c in ((197, 53, "#b8a4d8"), (247, 27, "#7a5ab4"), (249, 104, "#7a5ab4"))))


plate("Alzheimers Awareness", "#ffce1c", tangle, dict(fill="#5a2a92", w=126, size=20, y=30, edge="#ffce1c"), T("END ALZHEIMER'S", 12, 121, fill="#5a2a92", weight="600", y=131), yr=dict(c=INK), num=dict(fill="#3f1c6e", edge="#ffce1c", y=48, h=60, x0=100, x1=288))


def night_field(k):
    k.add("".join(circle(round((i * 61.8) % 300, 1), round((i * 37.7) % 110, 1), .35 + (i % 4) * .22, "#dceaf4", .8) for i in range(110)))
    pts = ((58, 22), (66, 14), (76, 18), (86, 14), (90, 24), (84, 34), (76, 40), (68, 34), (58, 36), (52, 28))
    k.add(path("M" + "L".join(f"{x} {y}" for x, y in pts) + "Z", "none", stroke="#8fb8cc", sw=.5), "".join(star(x, y, 2, WHITE, .3) for x, y in pts))
    k.add(path("M46 150V80C46 74 50 70 54 68C50 64 50 54 58 52C68 50 74 58 70 66C78 70 80 80 78 90L74 118V150Z", "#1f86a0"), path("M52 60C60 54 68 56 72 62L78 62C74 52 62 46 54 52Z", "#1f86a0"), saguaro(20, 150, 118, "#1fae5a", "#0c5a34", arms=((.42, .66, -1), (.34, .7, 1)), w=.14), fit("motifs.clover", 36, 18, h=18, c="#1fae5a"))


plate("Arizona 4-H", [(0, "#04506a"), (.5, "#06405c"), (1, "#0a3048")], night_field, dict(w=136, size=22, y=30, x=157), T("EMPOWERING TODAY'S YOUTH", 9.6, 158, fill="#22b04a", y=137, x=148, weight="600"), yr=dict(c=WHITE), num=dict(x0=98))


def kidface(x, y, skin, hair, style=0):
    o = circle(0, 0, 11, skin, stroke="#4a2a1a", sw=.8) + "".join(ellipse(d, 1, 2.6, 3.4, WHITE) + ellipse(d, 1.4, 1.6, 2.4, "#2a1a14") for d in (-4, 4)) + path("M-3 7Q0 9 3 7", "none", stroke="#8a2a2a", sw=1.1)
    o += (path("M-12 0C-14 -14 14 -14 12 0C8 -6 -4 -8 -12 0Z", hair), path("M-13 0L-12 -10L-6 -9L-4 -15L2 -10L9 -14L10 -7L14 -2C8 -6 -6 -7 -13 0Z", hair), path("M-13 6C-18 -12 -4 -15 2 -14C16 -12 16 -2 13 6L11 -2C2 -4 -4 -8 -8 -6L-11 0Z", hair) + ellipse(15, -8, 5, 8, hair, rotate=-30), circle(0, -5, 0, hair) + path("M-14 6C-18 -16 18 -16 14 6C16 -2 8 -6 0 -6S-16 -2 -14 6Z", hair))[style]
    return g(o, x, y)


plate("Character Education", "#fdfdfc", rect(2, 2, 296, 146, "none", stroke="#8a8a8a", sw=.8, rx=9) + "".join(kidface(*a) for a in ((22, 53, "#f6d8bc", "#1f1c22", 1), (22, 79, "#f0c49a", "#7a3f1c", 2), (22, 104, "#f8e0c0", "#f0cc2c", 1), (24, 128, "#c89468", "#8f98a0", 3), (276, 53, "#f8dcc4", "#a8203a", 2), (278, 79, "#a87850", "#8f8f94", 0), (274, 103, "#d8a478", "#17171b", 2), (274, 128, "#f0cca4", "#2a1a14", 3))),
      dict(body="Arizona", fill="#c86f1c", w=124, size=29, y=30, family="'Chalkboard SE','Comic Sans MS','Marker Felt',cursive"), [T(t, 7.6, w, x=x, y=y, fill="#2fa0c8", weight="600", family=ITAL) for t, x, y, w in (("Fairness", 62, 29, 32), ("Respect", 240, 29, 32), ("Trustworthiness", 81, 121, 62), ("Caring", 137, 121, 26), ("Responsibility", 183, 121, 54), ("Citizenship", 240, 121, 42))] + [T("A State of Good Character", 13, 156, fill="#c86f1c", y=136, family="'Chalkboard SE','Comic Sans MS','Marker Felt',cursive")], yr=dict(c="#a9a9a9"), num=dict(fill="#5a3a1c", x0=52, x1=246, y=40, h=62), bolts=True)


def hand(c, dk="#5a3424"):
    """An open hand and forearm reaching up, about 40 wide and 60 tall from the wrist's foot at the origin."""
    return path("M-9 6L-9 -14C-16 -20 -22 -26 -24 -30C-24 -35 -18 -35 -12 -27L-13 -46C-13 -51 -7 -51 -7 -46L-4 -32L-3 -53C-2 -58 4 -58 3 -53L3 -32L8 -49C10 -54 15 -52 14 -47L9 -29L17 -40C20 -44 25 -41 22 -36L13 -18C12 -12 10 -10 10 -4V6Z", c, stroke=dk, sw=1, join="round")


def reach(k):
    k.add("".join(ellipse((i * 71) % 300, (i * 43) % 150, 26, 7, c, .5, rotate=i * 40) for i, c in enumerate(["#8fbfe4", "#cfe4f4"] * 16)), rect(3, 3, 294, 144, "none", stroke="#3a4a5a", sw=1.2, rx=8))
    for x, y, r, s, c in ((0, 28, 78, 1.1, "#d8935c"), (0, 88, 84, 1.1, "#f0b45c"), (4, 142, 60, .9, "#8a4a2a"), (128, 152, -6, 1.3, "#f0c4a4"), (196, 154, 10, 1.15, "#7a3f34"), (300, 50, -78, 1.1, "#e8a03c"), (300, 82, -80, 1.0, "#c07a48"), (300, 128, -80, .9, "#b86a3a")):
        k.add(g(hand(c), x, y, s, rotate=r))


plate("Child Abuse Prevention", "#aed2ee", reach, dict(fill=INK, w=132, size=20, y=30, family=OLDSERIF, weight="400"), T("It shouldn't hurt to be a child", 18, 258, fill="#1c1a22", y=127, family=HAND, x=152, edge="#1c1a22", ew=.7), yr=dict(c=INK, fill=INK, ink=WHITE), num=dict(fill="#1f3458", x0=72, x1=240, y=42, h=58, edge="#dfeefa"), bolts=True)


def drawn_girl(k):
    p = "#4a2a8c"
    k.add(rect(0, 120, 300, 30, "#f8c81c"), "".join(path(f"M20 {60}C14 64 14 78 20 82", "none", stroke="#c8382a", sw=3) for _ in (0,)), circle(28, 74, 11, "#f8dcc0", stroke="#5a2a2a", sw=1), path("M16 74C14 58 42 58 40 74C42 78 42 82 40 84L38 72C32 66 24 66 18 72L16 84C14 82 14 78 16 74Z", "#c8382a"), circle(24, 74, 1.1, INK), circle(32, 74, 1.1, INK), path("M23 79Q28 83 33 79", "none", stroke="#c8382a", sw=1.2),
          path("M20 86H37C44 104 52 126 58 148H2C8 124 14 104 20 86Z", p), "".join(path(f"M{28 + d} 88L{28 + d * 2.6} 148", "none", stroke="#2f8a4a", sw=1.6) for d in (-6, 0, 6)), path("M20 90L8 98L8 88M37 90L52 96L52 86", "none", stroke=p, sw=5, cap="round", join="round"), "".join(path(f"M{x} 86l-3 -6M{x} 86l0 -7M{x} 86l3 -6", "none", stroke="#5a2a2a", sw=1) for x in (8, 52)), ribbon(33, 108, 18, "#f8c81c", "#d8a01c"))
    k.add(g(lab(0, 0, "Hope", 16, "#2f7a4a", 30, HAND), 21, 27, rotate=-8), fit("motifs.heart", 22, 36, w=13, c="#e0302c"), g(lab(0, 0, "Cure", 16, "#2f7a4a", 32, HAND), 23, 56, rotate=-3))


plate("Childhood Cancer Research", "#fefefe", drawn_girl, dict(fill="#c2184a", w=146, size=20, y=27, weight="800"), T("Curing Childhood Cancer", 16, 168, fill="#2f1f5c", y=140, family=HAND, x=146), yr=dict(c="#c2184a"), num=dict(fill="#c2184a", x0=72, x1=278, y=44, h=64), bolts=True)


@az("Choose Life")
def choose_life(k):
    kids = circle(42, 71, 22, "#e0dc2c") + "".join(circle(x, 74, 9.4, "#e8e44a", stroke=INK, sw=1.4) + circle(x - 3, 73, 1.1, INK) + circle(x + 3, 73, 1.1, INK) + path(f"M{x - 4} 78Q{x} 82 {x + 4} 78", "none", stroke=INK, sw=1.2) for x in (33, 52)) + path("M24 70C24 60 34 58 43 68C36 64 28 66 24 70Z", INK, stroke=INK, sw=2.4) + path("M43 72C44 62 58 58 62 72C58 66 50 66 43 72Z", INK, stroke=INK, sw=2.4) + path("M50 62L44 58V66ZM50 62L57 58V66Z", "#e0302c")
    s = dusk(kids + lab(45, 107, "Choose life", 13, "#d8241f", 52, HAND), "Arizona Life Coalition", INK, 11.6, 210, 118)
    paint(k, s["face"], s["art"], dict(s["hd"], fill="#2f8a80"), s["yr"], s["ft"], dict(fill="#3f2f4a"), True)


def flower_heart(k):
    c = "#7a7a80"
    k.add(rect(0, 0, 300, 150, k.lin([(0, "#dcdcde"), (.4, "#e8e8ea"), (1, "#a4a4aa")], 0, 0, 1, 0)), "".join(path(f"M40 60L{40 + 320 * math.cos(math.radians(a)):.0f} {60 + 320 * math.sin(math.radians(a)):.0f}L{40 + 320 * math.cos(math.radians(a + 7)):.0f} {60 + 320 * math.sin(math.radians(a + 7)):.0f}Z", WHITE, .45) for a in range(-40, 70, 18)))
    d = "M44 34C38 8 4 14 6 40C8 58 28 70 40 82"
    k.add(path(d, "none", stroke=c, sw=.6), path("M44 34C52 14 86 18 86 44C86 62 58 72 40 82", "none", stroke=c, sw=1), "".join(g("".join(ellipse(0, -r * .6, r * .32, r * .5, f, rotate=None) if False else g(ellipse(0, -r * .6, r * .32, r * .5, f), rotate=a) for a in range(0, 360, 60)) + circle(0, 0, r * .26, "#f4e8d8", stroke=c, sw=.4) + circle(0, 0, r, "none", stroke=c, sw=.35), x, y) for x, y, r, f in ((14, 28, 7, "#b8b8be"), (26, 22, 7, "#c9b0d8"), (37, 28, 6, "#8f8f96"), (12, 42, 7, "#a9a9b0"), (24, 36, 7, "#d0d0d6"), (35, 40, 6, "#b8b8be"), (18, 54, 7, "#e8b0a0"), (30, 52, 7, "#9a9aa2"), (28, 65, 6, "#c4c4ca"), (38, 72, 5, "#a4a4ac"), (40, 18, 4, "#c0c0c6"), (80, 26, 4, "#a9a9b0"), (84, 56, 4, "#a9a9b0"), (66, 72, 5, "#b0b0b8"))))
    pulse = "".join(f"L{x} 129L{x + 2} 124L{x + 4} 129H{x + 7}L{x + 9} 132L{x + 12} 114L{x + 15} 138L{x + 17} 129" for x in (8, 38, 238, 268))
    k.add(path("M0 129" + pulse[:0] + "".join(f"L{x} 129L{x + 2} 125L{x + 4} 129H{x + 7}L{x + 9} 132L{x + 12} 116L{x + 15} 138L{x + 17} 129" for x in (6, 28, 50)), "none", stroke="#d83a3a", sw=.9), path("M230 129" + "".join(f"L{x} 129L{x + 2} 125L{x + 4} 129H{x + 7}L{x + 9} 132L{x + 12} 116L{x + 15} 138L{x + 17} 129" for x in (232, 254, 276)) + "H300", "none", stroke="#d83a3a", sw=.9), fit("motifs.heart", 193, 128, w=27, c="#e88a94"))


plate("Congenital Heart Defect Awareness", "#d8d8dc", flower_heart, dict(fill=INK, w=110, size=25, y=32, family="'Chalkboard SE','American Typewriter','Comic Sans MS',cursive"), [T("keep hearts beating", 17, 148, fill=INK, y=132, family="'American Typewriter','Chalkboard SE',cursive"), T("Congenital Heart Defects", 5.6, 71, fill=INK, y=143, weight="500")], yr=dict(c="#4a4a4e"), num=dict(fill="#3a3a40", y=42, h=62))
plate("Donate Life Arizona", [(0, "#fdfdfe"), (.35, "#e4eefa"), (1, "#7fa8dc")], rect(0, 122, 300, 28, "#a5cc3a") + fit("clubs.donate_life", 38, 75, h=72, sky="#6fb0e0", grass="#6cb33e"), dict(fill="#0f8a6a", w=135, size=26, y=32, family=OLDSERIF, weight="500"), T("BE AN ORGAN DONOR", 13, 244, fill=INK, y=135, weight="800"), yr=dict(c="#6fa8d0"), num=dict(fill="#1c4a6a"))


def fire_scene(k):
    k.add("".join(ellipse((i * 47) % 250, 20 + (i * 31) % 100, 18 + i % 9, 26 + (i * 7) % 16, c, .5, rotate=(i * 23) % 40 - 20) for i, c in enumerate(["#f8b01c", "#fdf0a0", "#e8781c", "#fbd84a"] * 9)), rect(0, 112, 300, 38, "#17100a"), rect(0, 0, 300, 14, k.lin([(0, "#17100a"), (1, "#17100a", 0)])), path("M96 22L126 52L132 112M60 30V112M196 20V112", "none", stroke="#c8701c", sw=3, opacity=.5))
    man = path("M246 150C244 128 246 114 250 102L240 74L214 66L214 60L246 64C246 52 252 44 260 40C254 38 250 36 248 32C250 24 264 18 274 24C282 28 284 36 280 42C292 48 298 62 298 78L292 96C296 114 296 132 294 150H276L270 118L264 150Z", "#120c0a")
    k.add(man, line(140, 55, 236, 66, "#120c0a", 3), path("M196 58L214 60V67L196 64Z", "#120c0a"))


plate("Firefighter Safety Training", [(0, "#e8a01c"), (.3, "#fbe65a"), (.7, "#f8b81c"), (1, "#c8701c")], fire_scene, dict(fill=INK, w=148, size=17, y=24, weight="800"), T("Support Firefighter Training", 13, 238, y=138, family=OLDSERIF, weight="400"), yr=dict(c=INK), num=dict(fill="#17100a", x0=20, x1=214, y=42, h=62, edge="#fbe48a"), bolts=True)


def hunger(k):
    y, o = "#f8b82c", "#f0941c"
    def stalk(x, base, h, c, s=1.0, lean=0):
        ears = "".join(g(ellipse(0, -6 * s, 2.5 * s, 6.4 * s, c), (4 if i % 2 else -4) * s, -h + 6 + i * 6.4 * s, rotate=38 if i % 2 else -38) for i in range(7))
        return g(path(f"M0 0V{-h}", "none", stroke=c, sw=2.4 * s) + ears + ellipse(0, -h - 4, 2.6 * s, 7 * s, c), x, base, rotate=lean)
    k.add(path("M0 130C60 118 130 132 200 124C240 120 270 126 300 120V150H0Z", k.lin([(0, y), (1, o)])), stalk(20, 128, 92, y, 1.0, 3), stalk(30, 130, 62, y, .8, 8), stalk(16, 130, 40, y, .7, -8), stalk(282, 126, 72, o, 1.0, -2), path("M270 96C274 108 278 112 282 114", "none", stroke=o, sw=2.4))


plate("Hunger Relief", "#4c7431", hunger, dict(fill="#f0981c", w=132, size=21, y=30, weight="600"), T("ending hunger one plate at a time", 13.4, 172, y=115, family=HAND, weight="400"), yr=dict(c=WHITE), num=dict(fill="#f8d06a", x0=62, x1=256, y=42, h=56), bolts=True)


def candle(k):
    k.add(circle(41, 78, 60, k.rad([(0, "#8a6a3a"), (1, "#8a6a3a", 0)], .5, .5, .5)), rect(17, 116, 46, 34, k.lin([(0, "#d8903a"), (.5, "#f8d88a"), (1, "#b86a24")], 0, 0, 1, 0)), ellipse(40, 116, 23, 4, "#fbe4a4"), path("M40 116V100", "none", stroke="#3a2a1c", sw=1.8), path("M40 104C26 96 30 74 44 24C50 60 58 88 40 104Z", "#fbd86a"), path("M40 102C32 94 34 74 43 40C47 66 50 90 40 102Z", "#fffbe8"))
    k.add(path("M262 124L271 116L280 124V141H262Z", "none", stroke=WHITE, sw=1.4), fit("motifs.heart", 271, 129, w=8, c=WHITE), lab(271, 145.6, "BILLY'S PLACE", 3.8, WHITE, 24))


plate("In Loving Memory", "#403b3a", candle, dict(w=150, size=24, y=32, weight="600"), T("NO CHILD GRIEVES ALONE", 10.6, 160, y=139, weight="500", family=ITAL), num=dict(x0=88))


def state_sun(k):
    d = "M17 32H74V108H56L10 90L12 82L10 74L18 62L16 48L12 40Z"
    cp = k.id("s")
    k.defs.append(f'<clipPath id="{cp}"><path d="{d}"/></clipPath>')
    k.add(rect(0, 0, 300, 150, k.lin([(0, "#0fb0b0"), (1, "#0c6a72")])), f'<g clip-path="url(#{cp})">{rect(0, 20, 90, 100, "#e8f0d0")}{flag_rays(34, 74, 90, ("#f0f4d8", "#8fc03a"), 120, 420, 34)}{circle(34, 74, 18, "#f8d81c")}{g(path("M0 60V-20C0 -34 18 -34 18 -20V60Z", "#5a9a2c") + path("M-12 60V10C-12 0 -2 0 -2 10V60ZM22 60V0C22 -10 32 -10 32 0V60Z", "#7fb83a") + path("M5 -20V60M12 -22V60M-7 10V60M27 0V60", "none", stroke="#e4f0c4", sw=1.2), 46, 62)}</g>', recycle(38, 139, "#c4dc2c", 1.5), recycle(262, 139, "#c4dc2c", 1.5))


plate("Keep Arizona Beautiful", "#0f9aa0", state_sun, dict(w=135, size=23, y=31, weight="800"), T("KEEP IT BEAUTIFUL", 20, 148, fill="#d8e02c", y=144, family=CON, x=151), yr=dict(c=WHITE), num=dict(x0=92, y=44, h=64))
plate("Kidney Disease Awareness", [(0, "#0f8a6a"), (.25, "#7a8a4a"), (.55, "#e0662c"), (1, "#e8702c")], path("M14 62C12 42 34 32 48 42C58 50 78 58 74 78C70 96 50 88 44 96C36 108 14 104 16 86Z", "#fdf6ec") + path("M0 140C50 130 120 142 180 134C220 130 260 136 300 132V150H0Z", "#2f1812") + saguaro(34, 140, 82, "#2f1812", arms=((.3, .62, -1), (.42, .76, 1)), w=.12) + "".join(saguaro(*a, c="#2f1812") for a in ((128, 137, 9), (206, 134, 12), (284, 134, 13), (72, 138, 8))), dict(w=135, size=23, y=30), T("NATIONAL KIDNEY FOUNDATION OF ARIZONA", 7.6, 163, y=144), yr=dict(c="#2f1812"), num=dict(x0=90))


def wishes(k):
    y = "#f8d86a"
    k.add(star(20, 27, 20, y, .5, rot=-100), star(60, 37, 8, WHITE, .5, rot=-80), star(34, 50, 5, "#8fc4e8", .5), star(56, 94, 3.4, "#8fc4e8", .5), star(93, 125, 6, y, .5), star(201, 137, 15, y, .5, rot=-80), star(280, 136, 5, WHITE, .5), star(34, 134, 4, "#8fc4e8", .5))
    pts = [(33 + 18 * (1 if i % 2 == 0 else .48) * math.cos(math.radians(-104 + i * 36)), 98 + 18 * (1 if i % 2 == 0 else .48) * math.sin(math.radians(-104 + i * 36))) for i in range(10)]
    k.add(path("M" + "L".join(f"{x:.1f} {q:.1f}" for x, q in pts) + "Z", "none", stroke=WHITE, sw=4, join="round"), line(22, 112, 2, 138, WHITE, 4.6), "".join(circle(round(52 + i * 2.1, 1), round(110 + 26 * (i / 110) ** .6 + 9 * math.sin(i * 2.4), 1), .5 + (i % 3) * .3, "#cfe4f6", .85) for i in range(110)))
    k.add(lab(43, 70, "Make-A-Wish.", 12.4, WHITE, 67, SERIF, "700"), lab(43, 77, "ARIZONA", 4, WHITE, 15), path("M36 60C42 52 50 54 54 60", "none", stroke=WHITE, sw=1))


plate("Make-A-Wish Arizona", "#0f62a6", wishes, dict(w=134, size=20, y=28, weight="800"), num=dict(x0=94, y=42, h=62))
plate("No One Fights Alone", "#050505", lambda k: g(rect(-4, -6, 62, 130, "#0f0f11") + "".join(star(6 + (i % 5) * 10 + (5 if (i // 5) % 2 else 0), 6 + (i // 5) * 10, 4, "#c4c4c8") for i in range(45)), 0, 8, rotate=-10) + rect(0, 104, 60, 46, "#050505") + "".join(path(f"M{-10 + i * 13} 150C{-2 + i * 13} 124 {10 + i * 12} 108 {26 + i * 11} {92 + i * 4}L{35 + i * 11} {95 + i * 4}C{20 + i * 12} 112 {8 + i * 13} 130 {2 + i * 13} 150Z", c) for i, c in enumerate(("#8a8a5a", "#2a2a2c", "#a8a8aa", "#2a5ac8", "#c8302c", "#c8a83a", "#3a8a4a", "#8a8a8c", "#d8d8da"))) +
      g(path("M-9 -8L0 -11L9 -8V1C9 7 5 9 0 12C-5 9 -9 7 -9 1Z", "#c4c6ca", stroke="#6a6c70", sw=1) + rect(-7, 1, 14, 1.4, "#c8302c") + "".join(rect(-6 + i * 3.4, 2.6, 1.8, 6, "#c8302c") for i in range(4)) + lab(0, -4, "UNDER", 3.6, "#2a2a2c", 12) + lab(0, 0, "SHIELD", 3.6, "#2a2a2c", 13), 258, 133, 1.0), dict(w=137, size=23, y=31), T("NO ONE FIGHTS ALONE", 13.4, 163, y=139, family=OLDSERIF, weight="400", x=144), num=dict(x0=88, edge="#050505", ew=2))
plate("Ovarian Cancer Awareness", "#fefefe", rect(0, 121, 300, 21, "#0f8a92") + path("M31 98C22 88 34 72 42 62C48 54 46 44 38 44C30 46 30 56 36 64", "none", stroke="#8fd0dc", sw=6, cap="round") + path("M36 60C44 72 54 82 48 96C46 102 40 104 36 104C46 92 40 80 32 70", "#2fa8b8", stroke="#2fa8b8", sw=2) + "".join(line(38 + 15 * math.cos(math.radians(a)), 46 + 15 * math.sin(math.radians(a)), 38 + 21 * math.cos(math.radians(a)), 46 + 21 * math.sin(math.radians(a)), "#2fa8b8", 1.6) for a in (-150, -115, -80, -45, -15)), dict(fill="#0f8a92", w=137, size=23, y=31, weight="800"), T("NATIONAL OVARIAN CANCER COALITION", 10, 146, y=135.6, family=CON), num=dict(fill="#0f6f78", x0=84))


def pets(k):
    b, dk = "#3a7ad8", INK
    k.add(rect(2, 2, 296, 146, "none", stroke="#9a9a9e", sw=1, rx=9))
    k.add(g(ellipse(25, 82, 30, 4, "#17171b"), 14, 24), path("M22 106C14 96 16 82 26 78L50 80C56 90 56 100 50 106L46 98L42 108H30Z", b, stroke=dk, sw=1.4), path("M14 62C2 62 2 44 14 42C18 46 20 56 18 66Z", "#c8283a", stroke=dk, sw=1.4), path("M52 38C62 40 64 54 56 62C50 56 48 46 52 38Z", "#c8283a", stroke=dk, sw=1.4),
          path("M16 50C16 34 52 32 54 48C58 60 50 70 44 74C40 80 26 80 24 72C16 68 14 60 16 50Z", b, stroke=dk, sw=1.4), path("M22 58C26 50 44 50 48 58C46 66 40 68 35 68C28 68 24 66 22 58Z", "#a83a9c", stroke=dk, sw=1), path("M30 70C30 82 42 82 42 70Z", "#f07a9a", stroke=dk, sw=1), "".join(ellipse(x, 47, 4, 5.4, "#f8e84a", rotate=None) + circle(x + .6, 48, 1.8, INK) for x in (29, 42)))
    k.add(path("M46 106C42 92 48 84 58 82C72 82 78 94 74 106L68 98L64 107L56 107L52 99Z", "#f0b02c", stroke=dk, sw=1.4), path("M44 72L46 58L54 64C58 62 64 62 68 64L76 58L78 72C78 84 70 88 62 88C52 88 44 84 44 72Z", "#f0b02c", stroke=dk, sw=1.4, join="round"), "".join(ellipse(x, 72, 2.6, 3.4, "#7fd04a") + ellipse(x, 72, .9, 3, INK) for x in (55, 68)), path("M60 78H64L62 80ZM62 80C62 84 56 84 55 81M62 80C62 84 68 84 69 81M46 76L38 74M46 79L38 80M78 76L85 73M78 79L85 80", "none", stroke=dk, sw=.9), path("M74 104C84 104 86 92 80 88", "none", stroke="#f0b02c", sw=4, cap="round"))


plate("Pet Friendly", "#fdfdfd", pets, dict(fill="#a8486a", w=150, size=17, y=26, weight="600"), T("Pets enrich our lives", 14, 157, fill="#1f78c8", x=180, y=128, family="'Verdana','Helvetica Neue',Arial,sans-serif"), yr=dict(c="#a8486a"), num=dict(fill="#1f4a94", x0=98, y=42, h=62), bolts=True)
plate("Pink Ribbon", [(0, "#3a3a3a"), (.16, "#a8a8a8"), (.27, "#ffffff"), (1, "#ffffff")], rect(0, 122, 300, 28, "#f4a4a8") + rect(12, 45, 39, 74, WHITE, stroke=INK, sw=1.6) + ribbon(31.5, 82, 64, "#f4a0a8", "#d8707c", "#fbd0d4"), dict(fill="#f4a4a8", w=152, size=17, y=26, edge="#6a4a4c"), T("Early Detection Saves Lives", 11.4, 160, fill=INK, y=138.6), yr=dict(c="#c8c8c8"), num=dict(fill="#3a3a3c", x0=66, x1=282, y=48, h=62), bolts=True)
plate("Suicide Prevention", [(0, "#3a1a5c"), (.5, "#4a2474"), (1, "#3a1858")], "".join(ellipse((i * 67) % 300, (i * 41) % 150, 44, 10, c, .22, rotate=-24) for i, c in enumerate(["#7a4aa8", "#2a0f44"] * 13)) + lab(12, 54, "Crisis", 13, "#f8c82c", 41, MONT, "700", anchor="start") + lab(12, 67, "Lifeline", 13, "#f8c82c", 54, MONT, "700", anchor="start") + lab(12, 81, "CALL OR TEXT", 6.8, "#f8c82c", 52, MONT, "700", anchor="start") + lab(12, 101, "988", 25, "#f8c82c", 56, MONT, "800", anchor="start") + path("M126 130C120 122 108 126 112 136C114 142 124 142 126 136C124 130 116 132 118 137", "none", stroke="#6cc04a", sw=2.6, cap="round") + path("M113 126C118 120 128 122 130 130", "none", stroke="#f0a02c", sw=2.2, cap="round"), dict(w=137, size=23, y=31, weight="600"), T("Solari", 16, 46, x=160, y=140, family=ITAL, weight="500"), yr=dict(c="#7a5aa0"), num=dict(x0=88, y=44, h=62))
plate("Teen Suicide Prevention", "#050506", "".join(circle(4 + i * 9, 10 + j * 9, 2.4, "#1f5a5e", round(max(.08, .8 - (i + j) * .07), 2)) for i in range(9) for j in range(12)) + "".join(circle(212 + i * 10, 116 + j * 9, 2.8 - (3 - j) * .4, "#4a3a78", .8) for i in range(9) for j in range(4) if (i + j) > 2) + path("M16 40C16 16 58 16 58 38C56 74 34 110 14 146H-4C16 108 42 74 44 42C44 32 30 32 30 42C36 80 60 112 84 146H64C38 112 18 78 16 40Z", "#1fb8b8") + path("M16 40C16 16 58 16 58 38C58 44 57 50 55 56L43 52C44 48 44 45 44 42C44 32 30 32 30 42C36 80 60 112 84 146H64C38 112 18 78 16 40Z", "#8a5ab4"), dict(w=137, size=23, y=31), T("Teen Lifeline", 15, 106, y=140, family=MONT, weight="600"), num=dict(x0=92, y=44, h=62))


def paw_kids(k):
    """The abstract mosaic of faces down the left side."""
    k.add(rect(0, 0, 74, 150, "#17151c"), "".join(path(d, c, stroke="#17151c", sw=2.6, join="round") for d, c in (
        ("M0 0H40V24C24 30 10 26 0 20Z", "#f4a0b8"), ("M40 0H74V30C62 40 46 36 40 24Z", "#5fc0a8"), ("M0 20C16 30 28 28 40 26L30 50L0 56Z", "#f8d04a"), ("M40 26C52 40 66 38 74 32V62L48 66L32 50Z", "#8f6ac8"), ("M0 56L30 50L46 66L38 86H0Z", "#3fa8d8"), ("M48 66L74 62V96L52 98L38 86Z", "#f8d8a0"), ("M0 86H38L52 98L40 120H0Z", "#f07a5a"), ("M40 120L52 98L74 96V128L56 134Z", "#7fd0c0"), ("M0 120H40L56 134L48 150H0Z", "#c8a8e0"), ("M48 150L56 134L74 128V150Z", "#f8a04a"))))
    k.add("".join(circle(x, y, r, WHITE, stroke="#17151c", sw=2) + circle(x + 1, y, r * .5, c) for x, y, r, c in ((56, 18, 6, INK), (28, 14, 5, "#3a6ac8"), (38, 66, 8, INK), (62, 110, 6, "#c83a8a"))), path("M10 118C16 110 22 116 26 116C30 116 36 110 42 118C36 130 16 130 10 118ZM10 118H42", "#d8dc4a", stroke="#17151c", sw=2), path("M8 34C14 30 22 32 26 36M54 48H70M6 70H24M6 76H20M58 78L70 74", "none", stroke="#17151c", sw=2), path("M18 90L12 106H22", "none", stroke="#17151c", sw=2.2))
    k.add("".join(circle(round(80 + (i * 61.8) % 216, 1), round((i * 43.3) % 118, 1), .4 + (i % 3) * .3, ("#f8e88a", WHITE, "#f8b0a0")[i % 3]) for i in range(60)), "".join(rect(74, 118 + i * 5.4, 226, 3.4, c) for i, c in enumerate(("#4a4ac0", "#7a4ab0", "#c8486a", "#e0803a"))))


plate("Autism Support", "#121116", paw_kids, dict(w=137, size=22, y=30, weight="900"), T("SUPPORT AUTISM", 14, 143, y=127, weight="700", edge="#121116", ew=2), num=dict(x0=88))


def cancer_support(k):
    k.add(path("M60 92C110 84 170 100 230 92C260 88 280 94 300 90V112C240 118 160 104 60 116Z", "#a8361c", .75), "".join(circle(round(70 + (i * 61.8) % 230, 1), round(16 + (i * 31.7) % 78, 1), .7 + (i % 4) * .5, c, .75) for i, c in enumerate(["#2f8ab0", "#1f5a7c", "#c8502c", "#4aa8c4", "#7a4a5a"] * 36)), path("M0 118C80 108 130 124 190 116C230 104 270 100 300 108V150H0Z", "#050507"))
    for c, w in (("#e8a02c", 9), ("#120c0c", 6)):
        k.add(path("M26 148V30M26 92H16Q10 92 10 84V66M26 78H36Q42 78 42 70V54", "none", stroke=c, sw=w, cap="round"))
    k.add(path("M23 144V34M29 144V34", "none", stroke="#c85a1c", sw=.8), "".join(line(112 + 7 * math.cos(math.radians(a)), 140 + 7 * math.sin(math.radians(a)), 112 + (17 if i % 2 else 20) * math.cos(math.radians(a)), 140 + (17 if i % 2 else 20) * math.sin(math.radians(a)), WHITE, 2) for i, a in enumerate(range(-180, 1, 15))), path("M104 142A8 8 0 0 1 120 142Z", WHITE))


plate("Cancer Support for Families", "#07080c", cancer_support, dict(w=150, size=24, y=30, weight="500"), [T("CANCER SUPPORT", 8.6, 76, x=170, y=126, family=ITAL), T("COMMUNITY", 11.6, 76, x=170, y=136, family=ITAL, weight="800"), T("ARIZONA", 7, 38, x=151, y=143, family=ITAL)], num=dict(x0=62, x1=284, y=42, h=62))
