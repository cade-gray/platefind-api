"""Colorado's group and alumni plates: causes, teams, parks and colleges."""

import math

import il_scenes
from co import MONO, ROUND, digits, oval, plate
from fitted import fit
from greatlakes import HAND, INK, NARROW, WHITE, WIDE, flame, ribbon, ring, rows, shield
from insignia import arc_text, wave
from kit import BRUSH, OLDSERIF, SANS, SERIF, SLAB, circle, drawn, g, line, path, pine, poly, rect, star
from lettering import lab
from shapes import canter

STARS = [(12, 10), (30, 22), (52, 9), (70, 18), (96, 7), (226, 9), (246, 20), (262, 8), (282, 17), (18, 32), (40, 34), (240, 33), (290, 30), (118, 36), (178, 34)]


def dots(c=WHITE, r=.8):
    return "".join(circle(x, y, r, c) for x, y in STARS)


NEW = dict(style="XXX X00", hd=(WHITE, "#6a6f75"))          # the later digital plates: white title, letters first


def new(sky="#6a6f75", **kw):
    return {**NEW, "hd": (WHITE, sky), **kw}


# ------------------------------------------------------------------ animals, land and work

def wolf():
    f = path("M-13 -28L-10 -16C-14 -8 -12 -2 -6 4L0 9L6 4C12 -2 14 -8 10 -16L13 -28L5 -20H-5Z", "#c9ccd0", stroke="#6a6e74", sw=1)
    f += path("M-6 -6L-2 -4M6 -6L2 -4", "none", stroke=INK, sw=1.8, cap="round") + path("M-3 2H3L0 6Z", INK) + path("M-8 2L-2 0M8 2L2 0M0 -18V-8", "none", stroke="#8d9197", sw=1)
    return path("M-14 -2C-18 12 -14 24 -10 32H-4L-3 22H3L4 32H10C15 22 18 10 14 -2Z", "#b3b7bc", stroke="#7d8187", sw=1) + path("M12 10C26 14 38 26 48 30L34 32C24 28 16 26 11 24Z", "#8d9197", opacity=.7) + path("M-8 8L-6 22M8 8L6 22M0 12V20", "none", stroke="#e6e8ea", sw=1.6) + f


plate("Born to Be Wild", "#060607", g(wolf(), 150, 76), "BORN TO BE WILD", rules=(), band="#060607", sky_art=dots(), foot=124, cap=dict(y=139, fill=WHITE, w=126, family=SANS, size=12), **new(INK))
plate("Adopt a Shelter Pet", "#07628f", g(path("M-22 24C-26 6 -22 -4 -16 -8L-22 -22L-10 -18C-6 -20 -2 -20 2 -18L10 -22L8 -6C12 4 12 16 10 26Z", "#f3f0e6", stroke="#b9b3a0", sw=1) + circle(-9, -9, 1.6, INK) + circle(1, -9, 1.6, INK) + oval(-4, -3, 2.6, 2, INK) + path("M-7 0C-5 6 -2 6 0 0Z", "#d8707a") + line(-14, 7, 6, 7, "#2a7ab0", 2) +
      path("M12 26C10 12 12 4 15 0L14 -12L20 -6H26L32 -12L32 0C36 8 36 18 34 26Z", "#1a1a1d") + circle(20, -1, 1.5, "#e2c43a") + circle(28, -1, 1.5, "#e2c43a") + path("M16 7H32", "none", stroke="#2a7ab0", sw=2), 146, 78), "ADOPT A SHELTER PET", rules=(), ground="#a9dcef", shade="#c9ebf6", sky_art=dots("#d6eef8"), ink=WHITE, style="XXX X00", hd=("#a9dcef", "#07628f"), cap=dict(y=139, size=16, fill="#0a5a94", w=196, family=ROUND))


plate("Agriculture", [(0, "#e8912c"), (1, "#c8641c")], circle(150, 78, 27, INK) + path("M140 64C134 60 128 62 126 66C130 70 136 70 140 70ZM160 64C166 60 172 62 174 66C170 70 164 70 160 70Z", WHITE) + path("M140 62C144 58 156 58 160 62L161 80C162 94 157 100 150 100S138 94 139 80Z", INK, stroke=WHITE, sw=1.2) + path("M147 60H153L155 82L158 92C156 98 144 98 142 92L145 82Z", WHITE) + circle(146.4, 92, 1.4, INK) + circle(153.6, 92, 1.4, INK),
      None, rules=(), sky_art=path("M0 40V26L6 24V18L14 14L22 18V24L26 26H34L36 18H44L46 26L56 24V30H70L74 20H82L84 30L96 26L110 28L118 24V30H176L190 26L206 28L222 24L240 26L262 22L268 12H288L290 26H300V44H0Z", "#1a1310") + path("M118 28L122 6M126 28L123 6", "none", stroke="#1a1310", sw=1.6) + "".join(line(122, 7, 122 + 9 * math.cos(a), 7 + 9 * math.sin(a), "#1a1310", 2.4) for a in (math.radians(d) for d in range(0, 360, 45))),
      hd=(WHITE, "#8a4a14"), style="XXX X00",
      over=lambda k: k.over(lab(150, 34, "AGRICULTURE", 7, WHITE, 42), path("M0 150V132" + "".join(f"L{x} {134 + (x * 7) % 9}L{x + 3} {122 + (x * 11) % 13}" for x in range(0, 300, 6)) + "L300 134V150Z", "#d9dcb0"), path("".join(f"M{x} 150L{x + (x % 5) - 2} {126 + (x * 13) % 16}" for x in range(2, 300, 7)), "none", stroke="#b3b87a", sw=1), lab(150, 138, "FEEDING THE WORLD", 14.6, INK, 144, NARROW)))
plate("Wildlife Sporting", [(0, "#c8641c"), (.6, "#f0a02c"), (1, "#e88a24")], g(path("M-16 -18C-8 -22 0 -14 4 0C8 10 14 14 22 14L18 22C8 24 -4 18 -10 6C-14 -4 -16 -10 -16 -18Z", "#8f8a6a", stroke="#3f3a2a", sw=1) + path("M-14 -16C-8 -8 -2 6 8 16C2 16 -6 10 -10 2Z", "#e9a08c") + "".join(circle(x, y, .8, INK) for x, y in ((-8, -12), (-3, -6), (0, 0), (4, 6), (8, 10))) + path("M22 14L30 10L26 20L28 26L18 22Z", "#8f8a6a", stroke="#3f3a2a", sw=1), 146, 76, 1.1),
      "HUNTING AND FISHING FUND CONSERVATION", rules=("#2a8ac0", "#1f4a86"), band="#1f4a86", style="XXX 000", hd=("#2f5fa8", WHITE), cap=dict(size=9.6, w=192),
      sky_art=circle(150, 36, 14, "#fdf0a0") + circle(150, 36, 24, "#fbd05a", opacity=.5) + "".join(fit("shapes.buck", x, 26, h=34, flip=f, c="#1d120c", antler="#1d120c", belly="#1d120c") for x, f in ((26, False), (272, True))) + "".join(fit("shapes.buck", x, 32, h=20, flip=f, c="#1d120c", antler="#1d120c", belly="#1d120c") for x, f in ((60, False), (232, True))) + path("M0 44H76L90 50H0ZM212 44H300V52H206Z", "#1d120c"))


def wagon(k):
    return g(path("M130 74C128 58 136 50 150 50S172 58 170 74Z", "#e4c79a", stroke="#5a3a1c", sw=1.2) + path("M140 73C138 60 142 52 146 50M152 73C152 60 152 54 153 50M162 73C162 62 160 54 157 51", "none", stroke="#8a6438", sw=1) + rect(128, 74, 46, 9, "#7a3a24", stroke="#3a1c10", sw=1) +
            "".join(circle(x, 92, r, "none", stroke="#3a1c10", sw=2) + "".join(line(x, 92, x + r * math.cos(a), 92 + r * math.sin(a), "#3a1c10", 1) for a in (math.radians(d) for d in range(0, 360, 45))) for x, r in ((139, 8), (165, 10))) +
            path("M108 78C104 76 104 82 108 84L112 98H115L116 90L124 90V98H127L128 82L120 78Z", "#8a3a24", stroke="#3a1c10", sw=.8) + path("M106 78L102 74M109 77L110 72", "none", stroke="#e4d3b0", sw=1.4), 20, 9, .88)


plate("Pioneer", [(0, "#f2c878"), (.4, "#e8a23a"), (1, "#e09a34")], wagon, "PIONEER", rules=("#2f7a4c", "#d8dce0"), band="#8a5a34", cap=dict(size=13, w=62))


def skier(k):
    return (path("M126 62L166 106M138 58L176 98", "none", stroke="#23305c", sw=2.2, cap="round") + path("M146 72L158 68L166 78L160 88L168 96L160 102L150 90L142 86Z", "#d8282c") + path("M150 88L144 100L152 108L158 104L152 98L158 90Z", "#1f2f6a") + circle(150, 64, 5, "#d8282c") + path("M146 64H154", "none", stroke="#f2d23a", sw=2) + path("M158 74L170 70L178 78M146 76L136 82L132 92", "none", stroke="#d8282c", sw=3.4, cap="round") + path("M178 78L166 104M132 92L142 110", "none", stroke=INK, sw=1) +
            path("M128 50L138 46L144 54L136 58Z", "#f2c21c") + circle(134, 43, 3.6, "#2a5aa8") + path("M124 52L146 62", "none", stroke=INK, sw=1.4))


plate("Ski Country USA", "violet", skier, "SKI COUNTRY USA", rules=("#2f8a4c", "#c8ccd4"), band="violet", cap=dict(fill="#c8282c", size=13, w=134))


def columbine(k):
    outer = "".join(g(path("M0 -4C-9 -12 -8 -24 0 -32C8 -24 9 -12 0 -4Z", "#6f7ad0", stroke="#2f3a8c", sw=1), 150, 77, rotate=a) for a in range(0, 360, 72))
    inner = "".join(g(path("M0 0C-8 -4 -8 -14 0 -18C8 -14 8 -4 0 0Z", "#f4f4fb", stroke="#6a74b8", sw=.9), 150, 77, rotate=a) for a in range(36, 396, 72))
    return outer + inner + circle(150, 77, 5, "#f0d83c") + "".join(circle(150 + 4 * math.cos(a), 77 + 4 * math.sin(a), 1.1, "#c89a1c") for a in (math.radians(d) for d in range(0, 360, 45)))


plate("Columbine", [(0, "#8fc0e4"), (.4, "#4a90cc"), (1, "#3a74b8")], columbine, "RESPECT LIFE", rules=("#8f9ad8", "#5a3a8c"), band="#7a4a98", cap=dict(size=12.6, w=98))
plate("Breast Cancer", [(0, "#f6b8dc"), (.5, "#ec6ab4"), (1, "#e858a8")], ribbon(150, 76, 60, "#ec6fb0", "#b83a80", "#f8b8d8"), "JOIN THE CAUSE", rules=("#5a2a4a", "#d8609c"), band="#e05aa6", hd=("#f08ac8", "#6a2a54"))


# ------------------------------------------------------------------ causes

plate("ALS", "#d8203c", rows(150, ("ALS", 80, 32, 58), ("ASSOCIATION", 91, 8, 58), fill="#d8203c", family=WIDE, weight="900") + path("M120 74C130 68 140 70 150 76C158 80 168 78 178 72", "none", stroke=WHITE, sw=2.2), "THE ALS ASSOCIATION ROCKY MOUNTAIN CHAPTER", rules=("#d8203c",), band="#d8203c", cap=dict(size=9, w=198), **new("#d8203c"))
plate("American Indian Scholars", "royal", circle(150, 70, 21, INK) + path("M150 70V51A19 19 0 0 0 131 70Z", "#d8302c") + path("M150 70H131A19 19 0 0 0 150 89Z", "#f0d83c") + path("M150 70V51A19 19 0 0 1 169 70Z", WHITE) + path("M150 70H169A19 19 0 0 1 150 89Z", INK) + line(131, 70, 169, 70, INK, 1.6) + line(150, 51, 150, 89, INK, 1.6) +
      "".join(g(path("M0 0C4 5 4 14 0 20C-4 14 -4 5 0 0Z", WHITE, stroke=INK, sw=.8) + path("M2 12C2 16 1 18 0 20C-1 18 -2 16 -2 12Z", INK), x, y, .9) for x, y in ((134, 86), (142, 91), (150, 93), (158, 91), (166, 86))), "AMERICAN INDIAN SCHOLARS", rules=("#c8a060", "#c83a2c"), band="royal", cap=dict(w=160))


def aviation(k):
    plane = path("M-20 0C-14 -4 8 -4 18 -2L24 -8H27L25 0C18 3 -14 4 -20 0ZM-2 0L10 8H4L-10 1Z", "#1b2430")
    return (circle(150, 72, 26, "#d8302c") + path("M126 62H174M125 70H175M126 78H174", "none", stroke="#f6d23a", sw=2) + circle(154, 72, 9, "#f5c518") + path("M166 60A17 17 0 1 0 168 84", "none", stroke="#c8202e", sw=8) + path("M130 104L142 88H158L170 104Z", "#2a2c30") + path("M150 104V90M143 104L146 90M157 104L154 90", "none", stroke=WHITE, sw=1.2),
            g(plane, 268, 27, .8), path("M42 26L58 32M50 29L62 26M22 14C26 12 32 12 34 15L42 14M24 11L38 10", "none", stroke="#1b2430", sw=1.8))


plate("Aviation", "#3fb0e6", lambda k: "".join(aviation(k)), "SUPPORT AVIATION", rules=("#3fb0e6", "#1f6a9c"), band="#3fb0e6", cap=dict(w=100), **new("#4a7a90"))
plate("Broncos Foundation", "#f0641e", path("M122 72C134 60 152 60 164 70L180 84L176 92L166 88L160 92C158 86 150 84 142 88C146 80 140 76 122 78L134 74Z", WHITE, stroke="#1c2f5c", sw=2.2, join="round") + path("M120 60C132 56 146 58 154 64C142 62 134 66 128 70L112 68L124 65Z", "#f0641e", stroke="#1c2f5c", sw=1.4) + circle(163, 78, 1.6, "#f0641e") +
      lab(150, 102, "DENVER BRONCOS", 6, "#f0641e", 56) + lab(150, 108, "FOUNDATION", 5, "#1c2f5c", 40), "BRONCOS  COUNTRY", rules=("#f0641e", "#1c2f5c"), band="#f0641e", cap=dict(y=125, size=13, w=170), **new("#f0641e"))
plate("Carbon Fund", [(0, "#8fc4e8"), (1, "#4a90d0")], circle(150, 68, 24, "#4a9ad4") + path("M164 58A17 17 0 1 0 164 78", "none", stroke=WHITE, sw=5) + path("M142 68L152 60V65H168V71H152V76Z", WHITE) + rows(150, ("GO CARBON", 104, 10, 46), ("NEUTRAL", 115, 10, 38), fill="#3f9ad0", family=MONO), None, rules=("#3a7ac0", "#1f4a86"), band="#4a8acc",
      sky_art="".join(path(f"M{x - w} 46L{x} {46 - h}L{x + w} 46Z", c) for x, w, h, c in ((30, 14, 26, "#3a7ab8"), (48, 12, 18, "#5a9ad0"), (246, 12, 22, "#5a9ad0"), (264, 16, 32, "#3a7ab8"), (284, 14, 22, "#5a9ad0"))) + "".join(oval(x, y, 13, 3.4, "#d6eaf6") for x, y in ((28, 24), (62, 28), (240, 20), (278, 26))), **new("#3a6a9c"))
plate("Chicana/o Pride", [(0, "#d8401c"), (1, "#f0882c")], circle(150, 77, 27, "#e8942c") + "".join(rect(150 - w, y, 2 * w, 5, c) for y, w, c in ((66, 24, "#c8282c"), (72, 26, "#2a7a8c"), (78, 26, "#d8302c"), (84, 25, "#e8c62c"), (90, 22, "#1f4a6c"))) + path("M126 100L138 76C140 66 150 62 158 66L164 72L150 86L142 102Z", "#8a5230", stroke="#3a1c10", sw=1.2) + path("M174 100L162 78C160 68 152 60 144 62L138 68L152 86L160 102Z", "#6a3a20", stroke="#3a1c10", sw=1.2) + path("M140 66L152 72M143 62L156 69M149 60L160 67M138 71L148 77", "none", stroke="#3a1c10", sw=1.4, cap="round") + fit("flora.rose", 140, 102, w=20, c="#d8282c", lt="#f06a5a", mid="#a81c20") + fit("flora.rose", 160, 102, w=20, c="#d8282c", lt="#f06a5a", mid="#a81c20"),
      "CHICANA/O PRIDE", rules=("#c8202e", "#c8202e"), band="#3a1c10", cap=dict(y=125, size=9.6, w=110, family=WIDE), sky_art="".join(path(f"M{x} 46L{x + 5} 8L{x + 10} 22L{x + 16} 2L{x + 20} 46Z", c) for x, c in ((0, "#f6b03a"), (22, "#f6d04a"), (46, "#f2a02c"), (70, "#f6d04a"), (94, "#e8702c"), (190, "#e8702c"), (212, "#f6d04a"), (236, "#f2a02c"), (258, "#f6d04a"), (280, "#f6b03a"))), **new("#c8401c"))
plate("Child Loss Awareness", "#c8202e", rect(134, 70, 32, 36, "#24309c", rx=3) + path("M150 101L139 89C135 83 141 77 146 80L150 84L154 80C159 77 165 83 161 89Z", WHITE) + flame(150, 58, 18, "#f2a51c", "#f8e06a") + line(150, 66, 150, 71, INK, 1.4), "CHILD LOSS AWARENESS", rules=("#c8202e", "#2a3a8c"), band="#c8202e")
plate("Childhood Cancer Awareness", [(0, "#1468a4"), (.7, "#2f88b8"), (1, "#8fc4dc")], ribbon(150, 74, 58, "#f2b22c", "#c8841c", "#f8d878"), "CURE CHILDHOOD CANCER", rules=("#4a4a6a", "#4a4a6a"), band="#f0b42c", foot=126, cap=dict(y=116, size=7.6, w=86), **new("#1468a4"))
plate("Colorado Avalanche", [(0, "#8fa4c8"), (.4, "#3f5c96"), (1, "#3a4f86")], path("M122 92L146 54C148 50 154 50 156 54L172 82L160 80L150 64L138 86Z", "#8a2438", stroke="#cfd6de", sw=2) + path("M118 90C130 78 158 74 180 88C166 84 150 86 142 92C132 96 124 94 118 90Z", "#4a86b8", stroke=WHITE, sw=1.6) + oval(172, 88, 8, 3.4, INK) + lab(150, 106, "KSE CHARITIES", 8, "#5a5f68", 62, OLDSERIF), "AVALANCHE TERRITORY", rules=("#8a2438",), band="#8a2a44")
plate("Colorado Nurses", "#3a8ed0", path("M150 104L130 80C122 66 136 54 146 62L150 67L154 62C164 54 178 66 170 80Z", "#d8202c") + path("M142 54C140 66 146 74 154 76C162 74 164 66 160 56M154 76C156 90 150 104 140 108M154 92C162 98 166 104 172 108", "none", stroke=INK, sw=2.4, cap="round") + circle(174, 108, 3.6, "none", stroke=INK, sw=2), "NURSES CHANGE LIVES", rules=("#d8202c", "#1f5a34"), band="#2f6a3c", cap=dict(fill="#d8202c", size=14, w=196, family=WIDE), style="XXX X00")
plate("Colorado Professional Firefighter", "#17171a", fit("badges.fire_cross", 150, 76, h=60, fill="#e2b83a", edge=INK, centre="#c8282c", letter="F", ring="#e2b83a", arms=(("A", 0, -18), ("I", -23, 4), ("F", 23, 4))), "PROFESSIONAL FIRE FIGHTERS", rules=("#17171a", "#17171a"), band="#17171a", ground="#eac56a", shade="#fdf0c8", cap=dict(w=172), sky_art=path("M0 50L20 42L60 40L84 26L106 36L132 43L170 41L200 24L230 38L262 31L300 47L300 62L262 42L240 56L204 38L176 56L140 54L110 50L86 40L60 56L24 52L0 64Z", "#fbf3da"), **new(INK))
plate("Colorado Rockies", "violet", lab(143, 82, "C", 44, "#3b2a7c", 30, OLDSERIF, stroke=WHITE, sw=3.4) + lab(158, 98, "R", 44, "#3b2a7c", 34, OLDSERIF, stroke=WHITE, sw=3.4) + lab(150, 109, "Rockies Foundation", 7, "#3b2a7c", 56, BRUSH, "400"), "BASEBALL WITH AN ALTITUDE.", rules=("#5a4a9c",), band="violet", cap=dict(fill="#5a5f8c", family=OLDSERIF, size=12, w=172))
plate("Court Appointed Special Advocates for Children", "#40527c", path("M150 70L128 56C126 44 142 42 150 52C158 42 174 44 172 56", "none", stroke="#e0503c", sw=4, cap="round", join="round") + circle(150, 63, 4.6, "#2f7ab0") + path("M134 66L146 74V80L136 94H144L150 84L156 94H164L154 80V74L166 66", "none", stroke="#2f7ab0", sw=4.6, join="round", cap="round") + lab(150, 108, "CASA", 14, "#2a4a7c", 58, SANS), "COURT APPOINTED SPECIAL ADVOCATES FOR CHILDREN", rules=("#d8402c", "#40527c"), band="#40527c", cap=dict(size=8.4, w=244), **new("#40527c"))
plate("Craig Hospital", "#0a84c8", path("M134 60C140 48 160 48 166 60L160 74L166 62C160 58 150 62 146 70Z", "#1f8ac0") + path("M166 82C160 90 142 90 136 80L144 74C148 80 158 82 164 74Z", "#8a9aa4") + path("M146 70C150 62 160 60 166 62L160 76C154 80 148 78 146 70Z", "#4ab0d4") + lab(150, 104, "CRAIG", 17, "#1f7ab0", 60, WIDE, "900"), "UNYIELDING DETERMINATION - EMPOWERING LIVES", rules=("#0a84c8",), band="#0a84c8", cap=dict(fill="#1f7ab0", size=8.6, w=196), **new("#0a84c8"))


@drawn("Colorado", "Delta Sigma Theta Sorority")
def dst(k):
    k.face = k.lin([(0, "#dc5a68"), (.35, "#e8a4aa"), (.8, "#e2dfe0"), (1, "#d9d6d8")])
    k.over(lab(150, 34, "COLORADO", 26, WHITE, 168, SERIF, "700"))
    digits(k, "XXX X00")
    k.over(fit("greek.delta_crest", 150, 76, h=62, c="#cc2430"), lab(150, 126, "Delta Sigma Theta", 12, "#cc2430", 84, "'Monotype Corsiva','Apple Chancery',cursive", "700"), lab(150, 139, "Sorority, Inc.", 12, "#cc2430", 58, "'Monotype Corsiva','Apple Chancery',cursive", "700"))


plate("Denver Nuggets", "#f3ab2c", circle(150, 76, 25, "#1c2238", stroke="#7a2438", sw=2.4) + path("M136 92L158 64M164 92L142 64", "none", stroke="#f3c04a", sw=3) + path("M132 66C138 58 146 58 150 62M168 66C162 58 154 58 150 62", "none", stroke="#f3c04a", sw=3.6) + poly([(150, 52), (156, 58), (150, 64), (144, 58)], "#f3c04a") + circle(150, 92, 5, "#f3c04a"), "MILE HIGH BASKETBALL", rules=("#1c2238", "#7a2438"), band="#241c24", cap=dict(size=9, w=100, y=121), **new("#7a5a1c"))
plate("Donate Life", [(0, "#8fc0ec"), (.4, "#2f7ad0"), (1, "#1f5fc0")], fit("clubs.donate_life", 150, 76, w=54, sky="#8fd0f0", grass="#7ad03c") + rect(123, 49, 54, 54, "none", stroke=INK, sw=2.6), "BE AN ORGAN AND TISSUE DONOR", rules=("#1f4a9c",), band="#6ac83c", cap=dict(w=162))
plate("Emergency Medical Services", "#2a40a0", fit("motifs.star_of_life", 150, 76, h=54, blue="#2a4ab0", gold=WHITE), "EMERGENCY MEDICAL SERVICES", rules=("#c8202e", "#2a40a0"), band="#2a40a0", cap=dict(w=190), hd=(WHITE, "#2a40a0"))
plate("Epilepsy Awareness", [(0, "#c8303c"), (1, "#8a3a9c")], flame(150, 60, 34, "#7a3ab0", "#d8405c") + rows(150, ("EPILEPSY", 90, 13, 62), ("FOUNDATION", 101, 11, 62), ("COLORADO", 108, 5, 24), fill="#3a3a42"), "EPILEPSY AWARENESS", rules=("#d8303c", "#d8303c", "#d8303c"), band="#6a48a8", cap=dict(w=112), **new("#a8344c"))


def fallen(k):
    k.add(rect(2, 2, 296, 146, "none", rx=10, stroke="#0a0a0c", sw=8))
    return (shield(150, 76, 48, 58, "#3a5fc0", "#1c2a6c", 2) + arc_text("COLORADO C.O.P.S.", 20, 0, 6.6, WHITE, span=150, family=SANS, cx=150, cy=78) + path("M138 94C134 84 138 72 148 68C158 66 166 74 164 84L158 96Z", "#1c2a6c") + path("M144 78L156 74M142 84L160 80M146 90L158 87", "none", stroke="#a9c0f0", sw=1.8))


plate("Fallen Heroes", [(0, "#4a9ad4"), (1, "#2a62b0")], fallen, "FALLEN HERO", rules=("#0a0a0c",), band="#0a0a0c", hd=("#4a86c8", INK), cap=dict(size=12, w=84))
plate("Firefighter", [(0, "#f08a90"), (.4, "#e8404c"), (1, "#e03a48")], circle(150, 76, 27, WHITE, stroke="#c8303c", sw=1) + fit("badges.fire_cross", 150, 76, h=50, fill="#c8303c", edge="#7a141c", centre=WHITE, letter="", ring=WHITE) + fit("badges.fire_helmet", 150, 75, h=14, fill="#c8303c", c=WHITE, n=""), "FIREFIGHTER", rules=("#2a4a9c",), band="#e04050", cap=dict(w=96))
plate("Flight For Life Colorado", "#ee5a1c", path("M150 104L140 92C137 86 144 82 150 88C156 82 163 86 160 92Z", "#d8203c") + "".join(g(path("M4 84C14 74 24 72 32 74C26 78 20 79 16 79C20 81 16 84 12 84C14 86 8 88 4 88Z", "none", stroke="#d8203c", sw=1.4), 150, 0, s, 1) for s in (1, -1)) + rows(150, ("Flight For Life", 62, 9.6, 62), ("Colorado", 71, 7, 34), fill="#2a2a30", family="'Helvetica Neue',Arial,sans-serif", style="italic"), "FLIGHT FOR LIFE", rules=("#d8203c", "#2a4a9c"), band="#ee5a1c", cap=dict(w=122))
def profiles(k):
    face = path("M8 -20C0 -22 -10 -16 -10 -4C-10 4 -7 10 -8 22H8C7 16 8 12 13 11C14 8 13 6 14 4L17 2C15 -2 14 -6 14 -10C14 -15 12 -19 8 -20Z", WHITE)
    return fit("motifs.trefoil", 150, 78, h=58, c="#2f9a50") + g(face, 140, 76, .74) + g(face, 156, 80, .74) + g(path("M8 -20C0 -22 -10 -16 -10 -4C-10 4 -7 10 -8 22", "none", stroke="#2f9a50", sw=2.6), 156, 80, .74)


plate("Girl Scouts", [(0, "#9accaa"), (.35, "#2f8a48"), (1, "#24803f")], profiles, "GIRL SCOUTS - SINCE 1912", rules=("#c8ccd0",), band="#24803f", cap=dict(w=146))
plate("Greyhound Lovers", [(0, "#c8a0d0"), (.35, "#8a3a94"), (1, "#7a2f86")], path("M114 76C118 70 124 70 128 72C134 66 148 66 158 70C166 66 172 62 178 62L186 66L178 69L172 74L186 80L184 83L166 78C156 80 150 80 144 78L128 84L112 86L110 83L126 78Z", "#e9ebee", stroke=INK, sw=1.4, join="round") + path("M116 73C108 74 104 78 102 82", "none", stroke=INK, sw=1.2) + path("M118 92H172M126 96H160", "none", stroke="#6a6e74", sw=1), "ADOPT A GREYHOUND", rules=("#7a2f86",), band="#7a2f86", cap=dict(size=12.4, w=144))
plate("Hospice and Palliative", "#8a3a78", fit("motifs.oak", 150, 76, h=30, c="#5aa03c", dk="#3a7a28", trunk="#3a5a28") + rows(150, ("HOSPICE", 58, 7.6, 34), ("PALLIATIVE", 101, 7.6, 46), ("CARE", 109, 7.6, 22), fill="#2a2a2e", family=WIDE, weight="900"), "COMFORT & COMPASSION FOR ALL", rules=("#8a3a78", "#5aa03c"), band="#f28a2c", cap=dict(y=125, family=WIDE, size=10, w=190), **new("#8a3a78"))


def flag_sky(k=None):
    return wave(-4, -18, 310, 76, .09, .5, .8, red="#c8202e", blue="#1f3f9a", canton=.36, stars=False) + "".join(star(x, y, 5, WHITE) for x, y in ((12, 12), (34, 8), (56, 16), (78, 10), (22, 28), (46, 32), (70, 30), (94, 26)))


plate("In God We Trust", "#c8202e", star(150, 80, 29, "#f2c21c", stroke="#d89a1c", sw=1) + rows(150, ("IN", 58, 7, 9), ("GOD", 75, 20, 46), ("WE", 80, 5, 8), ("TRUST", 94, 17, 46), fill="#1f3a9c", family=OLDSERIF, weight="900", stroke=WHITE, sw=2), "“IN GOD WE TRUST”", rules=(WHITE, "#d8202c"), band="#1f2f9a", cap=dict(fill="#1f2f9a", size=13, w=138, family=SANS), sky_art=flag_sky(), style="XXX X00", hd=("#f2d21c", "#2a2a1c"))
plate("Italian American Heritage", [(0, "#8fc0e4"), (.35, "#2f7ac0"), (1, "#2468b0")], g(wave(0, 0, 32, 20, .12, 0, .9, stars=False), 116, 64, rotate=-6) + line(115, 62, 122, 100, "#8a6a34", 1.6) + g(path("M0 2C5 -1 8 4 12 1L13 22C9 25 5 20 1 23Z", "#1f8a4c") + path("M12 1C16 -2 20 4 24 1L25 22C21 25 17 20 13 22Z", WHITE) + path("M24 1C28 -2 32 4 36 1L37 22C33 25 29 20 25 22Z", "#d8282c") + path("M0 2C12 -4 24 6 36 1L37 22C25 26 13 18 1 23Z", "none", stroke="#8d9198", sw=.6), 148, 63) + line(147, 62, 142, 102, "#8a6a34", 1.6), "ITALIAN AMERICAN", rules=("#c8ccd0", "#2f8a4c"), band="#e0504c", cap=dict(w=124))
plate("Juvenile Diabetes Research Foundation", "violet", lab(150, 86, "JDRF", 27, "#2f7ac8", 62, WIDE, "900", style="italic") + path("M118 94C136 88 160 98 182 90", "none", stroke="#2f7ac8", sw=1.6), "IMPROVING LIVES - CURING TYPE 1 DIABETES", rules=("#4a8ad0",), band="violet", cap=dict(fill="#2f6ac0", size=9.8, w=174))


def hand(cx, cy, c, r, s=.5):
    f = "".join(line(x0, 0, x1, y, c, 6.4, cap="round") for x0, x1, y in ((-7, -11, -20), (-2.4, -3.4, -25), (2.6, 4, -24), (7, 11, -18)))
    return g(f + path("M-10 -4C-10 8 -6 16 0 16C8 16 11 8 10 -4Z", c) + line(9, 6, 19, -4, c, 6, cap="round"), cx, cy, s * 1.1, rotate=r)


plate("Kids First", "purple", hand(136, 70, "#e8402c", -20, .74) + hand(164, 82, "#1f7ac0", 24, .74) + hand(136, 98, "#f2c22a", 0, .5), "Kids 1st", rules=("#c8a0d8", "#6a2f9c"), band="#5a1f94", cap=dict(family=HAND, size=17, w=72), hd=("#d9c4ea", "#4a1f7c"))
plate("Mesa Verde National Park", [(0, "#4f94cc"), (1, "#bcd8ea")], path("M126 104V90L134 86V64L140 62V52L150 50V60L158 58L166 62V92L172 96V104Z", "#d8843c", stroke="#5a2c14", sw=1.6, join="round") + path("M150 60V104M134 86H150M158 58V74", "none", stroke="#5a2c14", sw=1.2) + "".join(rect(x, y, w, h, "#3a1c10") for x, y, w, h in ((143, 56, 3, 5), (140, 72, 4, 6), (156, 66, 4, 7), (155, 82, 5, 8), (138, 92, 4, 7))), None, rules=(), hd=(INK, INK), style="XXX X00",
      sky_art="".join(oval(x, y, w, h, WHITE, opacity=.7) for x, y, w, h in ((40, 12, 30, 6), (90, 26, 26, 6), (240, 14, 34, 7), (276, 28, 26, 7), (150, 8, 20, 4))),
      over=lambda k: k.over(path("M0 122C40 118 60 126 100 122C150 118 200 126 240 120C270 118 290 122 300 120V150H0Z", "#e88a6a"), path("M0 134C60 130 120 138 180 133C230 130 270 136 300 132V150H0Z", "#d8542c"), rows(150, ("MESA VERDE", 124, 13, 122), ("NATIONAL PARK", 134, 8.6, 88), family="'Bauhaus 93','Futura','Avenir Next',sans-serif")))
plate("Pikes Peak Hill Climb", "#2f4aa8", g(rows(0, ("THE", -8, 6, 14), ("RACE", 6, 18, 48), ("CLOUDS", 20, 14, 52), fill="#2f5ab8", family=WIDE, weight="900", stroke=WHITE, sw=1.6) + path("M-28 -10C-34 6 -30 20 -20 26M28 -12C36 0 34 18 22 28", "none", stroke="#8fb0e0", sw=1.4), 150, 76, rotate=-5), "PIKES PEAK HILL CLIMB", rules=(WHITE,), band="#1f3a86", cap=dict(size=7.4, w=88, y=124),
      sky_art="".join(path(f"M150 46L{150 + 260 * math.cos(a - .07):.0f} {46 + 260 * math.sin(a - .07):.0f}L{150 + 260 * math.cos(a + .07):.0f} {46 + 260 * math.sin(a + .07):.0f}Z", "#d3dbf2") for a in (math.radians(d) for d in (186, 206, 226, 246, 294, 314, 334, 354))) + circle(150, 44, 16, "#d8302c") + circle(150, 44, 9, "#f5c518") + g(path("M0 10L4 4H18L24 10H28V15H0Z", "#1f2f6a") + circle(6, 15, 3, INK) + circle(22, 15, 3, INK) + rect(-2, 1, 8, 2, "#1f2f6a"), 38, 26) + g(path("M0 10L4 4H18L24 10H28V15H0Z", "#1f2f6a") + circle(6, 15, 3, INK) + circle(22, 15, 3, INK) + rect(-2, 1, 8, 2, "#1f2f6a"), 262, 26, -1, 1), **new("#2f4aa8"))
plate("Protect Our Rivers", [(0, "#4f94d4"), (1, "#a9d0ee")], path("M122 70C130 56 168 54 178 68L180 98C170 106 130 108 120 98Z", "#5aa84c") + path("M150 62C164 66 146 74 156 80C172 86 160 100 152 108H132C140 98 150 92 142 86C132 78 146 70 150 62Z", "#5ac0e8") + "".join(pine(x, y, h, "#1f6a3c") for x, y, h in ((126, 82, 24), (134, 78, 22), (142, 72, 18), (166, 76, 22), (174, 82, 26))), "PROTECT OUR RIVERS", rules=("#2f6ac0", "#2f5a34"), band="#2f5a34", cap=dict(w=136), hd=("#eef2f6", "#5a6470"))


def chile(k):
    return ("".join(g(path("M0 0C-6 -10 -5 -26 2 -34C7 -24 6 -8 0 0Z", c, stroke="#7a1c14", sw=.8), 150, 92, rotate=a) for a, c in ((-54, "#e8702c"), (-34, "#d8302c"), (-16, "#c8202c"), (0, "#e8402c"), (18, "#d8302c"), (36, "#e8702c"), (56, "#c8202c"))) +
            path("M150 92C140 84 134 88 130 94M150 92C160 84 166 88 170 94", "none", stroke="#4a8a3c", sw=3) + path("M122 90C136 100 164 100 178 90L180 100C164 110 136 110 120 100Z", "#1f3a4a", stroke="#e2c43a", sw=1) + lab(150, 105, "PUEBLO CHILE", 6, WHITE, 40))


plate("Pueblo Chile", "#0d3344", chile, "PUEBLO CHILE", rules=("#e2b23a", "#d8302c"), band="#0d3344", cap=dict(w=104, size=12, y=123), **new("#0d3344"))
plate("Raptor", "#3a2f94", path("M124 66C130 54 146 48 160 54C170 58 178 64 184 74C178 72 174 74 170 76L160 80C160 88 158 96 154 104L150 96L146 106L142 96L136 104L134 94L126 98L128 88L118 88L126 80L118 74Z", "#f4f5f6", stroke=INK, sw=1.6, join="round") + path("M160 56C170 56 180 62 184 76C178 72 172 74 166 76C160 72 158 62 160 56Z", "#f2b82c", stroke=INK, sw=1.4) + circle(152, 64, 2.2, "#f2b82c", stroke=INK, sw=1) + path("M146 59L158 61M134 66L142 72M132 76L142 80M138 86L148 86M146 78L154 82", "none", stroke=INK, sw=1.4), "RESPECTS WILDLIFE", rules=("#e2b83a",), band="#3a2f94", hd=("#f2c83a", "#2a2050"), cap=dict(size=13, w=156))
plate("Rocky Mountain National Park", [(0, "#16305e"), (1, "#234a86")], fit("fauna.buck_standing", 154, 80, h=78, c="#7a4a28", dk="#2a160c", hi="#a8703c", antler="#3a2214"), None, rules=(), style="XXX 000", hd=(WHITE, "#16305e"),
      sky_art=dots() + path("M276 12A9 9 0 1 1 268 26A11 11 0 0 0 276 12Z", "#e9ecf4"),
      over=lambda k: k.over(path("M0 150V130" + "".join(f"L{x} {130 + (x * 7) % 6}L{x + 2} {116 + (x * 11) % 14}" for x in range(0, 300, 4)) + "L300 130V150Z", "#1f5a34"), rect(0, 134, 300, 16, "#1f5a34"), "".join(circle(x, y, 4, "#f0b82c") for x, y in ((166, 118), (172, 113), (176, 119))), lab(150, 137, "ROCKY MOUNTAIN NATIONAL PARK", 9.6, WHITE, 160, MONO)))
plate("Rotary International", [(0, "#4a7ac0"), (1, "#5a68b0")], fit("motifs.gear_wheel", 150, 74, h=52, gold="#f2a92c", dk=WHITE, words=("  ", "  ")), "ROTARY INTERNATIONAL", rules=("#f2a92c", "#f2a92c"), band="#1fa8e8", cap=dict(w=148, size=12), **new("#4a68a8"))
plate("Share the Road", [(0, "#6ab0e4"), (.4, "#2f78c4"), (1, "#2a62b0")], path("M128 108C140 96 158 96 160 80C162 72 158 68 154 64H164C176 80 172 100 176 108Z", "#8d9298") + path("M152 108C156 98 166 90 164 72", "none", stroke="#f2d23a", sw=1.6) + g(il_scenes.rider(INK), 140, 70, .5), "SHARE THE ROAD", rules=("#e2b83a", "#e2b83a"), band="#a2a6ac", cap=dict(w=124, size=12))
plate("Special Olympics", "#c02a30", "".join(g(circle(0, -13, 3.4, "#c8202e") + path("M-5 -6C-9 -12 -10 -18 -6 -21M5 -6C9 -12 10 -18 6 -21", "none", stroke="#c8202e", sw=2.2, cap="round") + path("M-4 -7H4L2 3H-2Z", "#c8202e"), 150, 66, .8, rotate=a) for a in range(0, 360, 72)) + rows(150, ("Special", 93, 11, 40), ("Olympics", 103, 11, 46), ("Colorado", 110, 7, 26), fill="#c8202e", style="italic"), "PLAY UNIFIED. LIVE UNIFIED.", rules=(INK, "#c02a30"), band="#c02a30", cap=dict(size=8.6, w=134, y=124, family=WIDE), **new("#c02a30"))


def aspen(x, y, s=1, r=0):
    return g(path("M0 -9C7 -10 11 -4 8 3C6 7 2 9 0 10C-2 9 -6 7 -8 3C-11 -4 -7 -10 0 -9Z", "#f2c22c", stroke="#c88a1c", sw=.8) + path("M0 -6V14M0 0L5 -4M0 2L-5 -2", "none", stroke="#c88a1c", sw=.9), x, y, s, rotate=r)


plate("State Parks", "#1f5f7c", path("M122 88C132 80 140 76 146 82C152 70 160 68 164 78L180 90C164 86 150 92 138 90Z", "#2f8a4c") + path("M120 94C136 90 160 98 182 93", "none", stroke="#1f6a8c", sw=2) + path("M150 72A9 9 0 0 1 162 66", "none", stroke="#f2a92c", sw=3) + lab(150, 105, "Colorado State Parks", 7.4, "#1f7a4c", 70, "'Palatino Linotype',Georgia,serif"), "VISIT YOUR STATE PARKS", rules=("#5aa8c8",), band="#f0b03c", cap=dict(fill="#1f6aa0", size=12, w=150),
      sky_art=circle(42, 48, 24, "#f2a93a") + aspen(232, 14, 1.1, 20) + aspen(254, 18, 1.2, -16) + aspen(276, 12, 1.1, 30) + aspen(268, 32, 1, 10) + aspen(290, 28, 1, -24) + aspen(244, 34, .9, 40))


def stego(k):
    plates = "".join(path(f"M{x - 5} {y + 3}L{x - 4} {y - h * .6:.1f}L{x} {y - h}L{x + 4} {y - h * .6:.1f}L{x + 5} {y + 3}Z", "#6a1f44") for x, y, h in ((128, 82, 9), (135, 76, 12), (143, 71, 15), (152, 70, 16), (161, 73, 14), (169, 79, 11), (176, 85, 8)))
    return plates + path("M112 98C110 94 113 90 118 90C122 90 124 88 127 84C134 74 144 70 152 71C164 72 170 80 176 86C182 90 188 88 191 82C192 92 184 99 174 97L170 108H162L161 99H146L143 109H135L133 97C129 98 126 99 122 99C118 101 114 101 112 98Z", "#ee5a24", stroke="#5a1c3c", sw=1.4, join="round") + circle(117, 94, 1.2, INK) + path("M187 86L192 78M190 89L198 83", "none", stroke="#5a1c3c", sw=1.8, cap="round") + "".join(circle(x, y, 1.8, "#c8401c") for x, y in ((140, 82), (150, 80), (160, 84), (154, 90)))


plate("Stegosaurus", [(0, "#e2582c"), (1, "#f0823a")], stego, "PROTECT OUR FOSSILS", rules=("#f0a02c", "#d8602c"), band="#6a1f44", cap=dict(w=116, size=11), sky_art=path("M0 12C60 0 120 30 180 14C220 4 260 6 300 0V20C240 24 200 24 160 34C100 44 50 20 0 34Z", "#f6a04a", opacity=.8) + circle(264, 32, 19, "#f8c04a") + circle(264, 32, 13, "#fbe07a"), **new("#c8502c"))
plate("Support Education", "royal", poly([(150, 48), (180, 76), (150, 104), (120, 76)], "#f2c22c", stroke=INK, sw=1.6) + rows(150, ("PUBLIC", 74, 10, 34), ("SCHOOLS", 85, 10, 40), family=MONO) + path("M172 84L178 104M178 104L174 110H182Z", "none", stroke="#c89a1c", sw=2.4), "SUPPORT EDUCATION", rules=("#d8402c", "#c8ccd4"), band="royal", cap=dict(size=12.6, w=146))


def foster(k):
    k.add(rect(2, 2, 296, 146, "none", rx=9, stroke="#5a2a7c", sw=5))
    kids = "".join(circle(x, 33, 7, sk, stroke="#3a1c10", sw=.6) + path(f"M{x - 7.4} 33C{x - 8} 22 {x + 8} 22 {x + 7.4} 33C{x + 4} 27 {x - 4} 27 {x - 7.4} 33Z", h) + circle(x - 2.4, 34, .9, INK) + circle(x + 2.4, 34, .9, INK) + path(f"M{x - 2} 37H{x + 2}", "none", stroke="#a83a2c", sw=.9) for x, sk, h in ((22, "#f2c49a", "#c8502c"), (48, "#e8b080", "#3a2418"), (75, "#f2c49a", "#8a4a24"), (225, "#8a5a38", "#1c1410"), (252, "#f2c49a", "#6a3a1c"), (280, "#c88a5c", "#d8302c")))
    sam = path("M136 62L138 40H162L164 62Z", WHITE, stroke=INK, sw=1) + path("M140 42L139 60M146 42V60M154 42V60M160 42L161 60", "none", stroke="#d8302c", sw=3) + rect(135, 57, 30, 6, "#23408c") + oval(150, 64, 21, 3.4, "#23408c", stroke=INK, sw=.8) + circle(150, 76, 12, "#f2c49a", stroke="#3a1c10", sw=.8) + path("M138 74C138 66 146 66 150 68C156 66 162 68 162 74", "none", stroke="#d8a03a", sw=3) + circle(145.6, 77, 1.4, INK) + circle(154.4, 77, 1.4, INK) + path("M146 82C148 85 152 85 154 82", "none", stroke="#a83a2c", sw=1.4) + path("M134 108C134 94 140 89 150 89S166 94 166 108Z", "#23408c", stroke=INK, sw=1) + path("M147 89L150 98L153 89Z", WHITE) + circle(144, 100, 4, "#f2c49a", stroke="#3a1c10", sw=.8)
    k.over(lab(88, 129, "WE WANT", 16, INK, 70, NARROW, "900"), lab(143, 129, "YOU", 16, "#d8202c", 32, NARROW, "900"), lab(204, 129, "TO FOSTER", 16, INK, 80, NARROW, "900"))
    return kids + sam


plate("Support Foster Families", "#5a2a7c", foster, None, rules=(), ground="#ccd0d6", shade="#ccd0d6", sky_art=circle(150, 20, 20, "#f2902c"), hd=("#ccd0d6", "#3a1c54"), style="XXX X00")
plate("Support Pollinators", [(0, "#2fb094"), (.7, "#6fc8b4"), (1, "#c8ebe2")], "".join(g(path("M0 0C-5 -8 -5 -22 0 -28C5 -22 5 -8 0 0Z", "#c8205c", stroke="#7a1038", sw=.8), 150, 80, rotate=a) for a in range(-90, 91, 20)) + "".join(g(oval(0, -14, 5.6, 14, "#f4fafc", stroke="#5a7a88", sw=1), 150, 84, rotate=a) for a in (-68, 68)) + oval(150, 92, 9, 15, "#f2c22c", stroke=INK, sw=1) + path("M142 87H158M141 93H159M143 99H157", "none", stroke=INK, sw=3) + circle(150, 76, 6, INK) + circle(147.6, 75, 1.4, "#f2c22c") + circle(152.4, 75, 1.4, "#f2c22c"),
      "PROTECT OUR POLLINATORS", rules=(), cap=dict(size=11.6, w=152, y=125), hd=(WHITE, "#2fb094"), style="XXX X00",
      over=lambda k: k.over(path("M0 150V112" + "".join(f"L{x} {max(114, 141 - abs(x - 150) * .17) + (x * 7) % 9}L{x + 3} {max(108, 133 - abs(x - 150) * .17) + (x * 5) % 11}" for x in range(4, 300, 7)) + "L300 112V150Z", "#3fb89c")))
plate("Support the 10th Mountain Division", [(0, "#4a8a5c"), (.4, "#1f6a34"), (1, "#1a5c2c")], lambda k: g(rect(-13, -17, 26, 34, "#23398c", rx=8, stroke="#c8202e", sw=1) + path("M-8 -12L8 12M8 -12L-8 12", "none", stroke="#d8302c", sw=4.4), 140, 78) + path("M164 56C168 52 173 56 171 61L176 74L170 82L176 98M171 62L160 72L158 84M170 82L162 96", "none", stroke="#5a5f68", sw=2.2, cap="round") + path("M152 100L186 104", "none", stroke="#5a5f68", sw=1.4) + lab(152, 111, "SKI TROOPERS", 6, INK, 46), "SUPPORT THE 10th MOUNTAIN DIVISION", rules=("#c8202e",), band="#1a5c2c", cap=dict(w=190), hd=(WHITE, "#1a5c2c"))
plate("Support the Horse", [(0, "#8ac49a"), (.35, "#2f8a4a"), (1, "#24803f")], canter(150, 80, .62, "#17171a", "#2a2a2e"), "SUPPORT THE HORSE", rules=("#a9c83a",), band="#17171a", cap=dict(w=98))
plate("Support the Troops", "#c8202e", fit("shapes.ribbon_loop", 146, 80, h=52, c="#f0b42c") + g(wave(0, 0, 36, 22, .12, 0, .9, stars=False), 150, 58) + line(150, 56, 148, 92, "#8a6a34", 1.6), "SUPPORT  THE  TROOPS", rules=("#c8202e", WHITE), band="#1f2070", cap=dict(size=12, w=142), sky_art=flag_sky())


# ------------------------------------------------------------------ colleges

def college(design, sky, art, words, rules, band, **kw):
    plate(design, sky, art, words, rules=rules, band=band, **kw)


college("Air Force Academy", [(0, "#2f78b8"), (1, "#2a6cb0")], lab(141, 88, "A", 44, "#2a5ab0", 32, SLAB, "900", stroke=WHITE, sw=3) + lab(162, 98, "F", 44, "#2a5ab0", 28, SLAB, "900", stroke=WHITE, sw=3), "U.S. AIR FORCE ACADEMY", ("#d8402c", "#d8402c"), "#24609c", style="XXX XXX", hd=(WHITE, "#2a6cb0"), cap=dict(w=162))
college("Colorado School of Mines", "blue", path("M150 46C158 60 172 78 182 98C164 108 136 108 118 98C128 78 142 60 150 46Z", "#a9bce4", stroke="#2f4a9c", sw=2.6) + path("M150 58C156 68 166 82 172 93C158 99 142 99 128 93C134 82 144 68 150 58Z", "#d3def4", stroke="#2f4a9c", sw=1.4) + path("M138 90L158 72M162 90L142 72", "none", stroke="#2f4a9c", sw=2.6) + path("M154 69L163 75M146 69L137 75", "none", stroke="#2f4a9c", sw=3.4) + lab(150, 105, "1874", 6, "#2f4a9c", 16), "COLORADO SCHOOL OF MINES", ("#e2d23a",), "#1f4fa0", cap=dict(w=166))
college("Colorado State University-Pueblo", "violet", path("M118 84C120 70 128 60 142 56L146 46L154 56L164 50L164 62C174 68 184 78 188 90L176 98L166 92L170 104C156 104 150 98 146 90C138 90 132 94 126 102C126 94 120 92 114 94Z", "#40289a", stroke=WHITE, sw=2, join="round") + path("M146 74L158 70L154 77ZM166 92L186 90L176 97ZM128 80C134 74 140 74 144 80L134 84Z", WHITE), "COLORADO STATE UNIVERSITY-PUEBLO", ("#d8d8e4", "#d8d8e4"), "#e0242c", cap=dict(w=170, size=10))
college("Fort Lewis College", "#2f86cc", path("M138 50H162V82L138 100Z", "#1f6ab0") + rows(150, ("FORT", 58, 5.6, 17), ("LEWIS", 64, 5.6, 17), ("COLLEGE", 70, 5.6, 19), fill=WHITE) + path("M138 84L150 72L162 82L138 100Z", "#7ab8e4") + path("M144 80L150 74L156 80L148 86Z", WHITE), "FORT LEWIS COLLEGE", ("#3a4a5a",), "#f6b04c", style="XXX X00", hd=(WHITE, "#2f86cc"), cap=dict(w=132, size=12))
college("Regis University", [(0, "#f6ee6a"), (.4, "#f0da24"), (1, "#ecd420")], ring(150, 76, 28, "#26428c", "#dfe6f2", "#f4e9b0", "REGIS UNIVERSITY", "COLORADO", size=5.6) + shield(150, 76, 22, 26, "#26428c", "#c9a23a", 1.4, path("M-6 -4H6M-6 2H6M0 -9V8", "none", stroke="#f4e9b0", sw=1.6)), "REGIS UNIVERSITY", ("#4a6ab0",), "#f0da24", cap=dict(w=130, size=12.6), hd=("#f6ec9a", "#7a6a1c"))
college("University of Denver", "#b8202c", lab(140, 92, "D", 36, "#b8202c", 30, SLAB, "900", stroke="#c9b27a", sw=4) + lab(162, 100, "U", 32, "#c9b27a", 26, SLAB, "900", stroke="#b8202c", sw=1.4), None, (), "#b8202c", style="XXX X00", hd=(WHITE, "#b8202c"), over=lambda k: k.over(path("M84 134V126H92V122H100V126H106V118H112V112H118V120H124V116H132V122H140V114H146V120H156V116H162V110H168V120H176V122H184V116H192V124H200V120H208V126H216V134Z", "#b8202c"), lab(150, 142, "UNIVERSITY OF DENVER", 9.6, WHITE, 122, SANS)))
college("Western Colorado University", [(0, "#a9acb0"), (1, "#b9bcc0")], path("M116 60H132L140 76L150 60L160 76L168 60H184L166 88H156L150 78L144 88H134Z", "#d8303c") + path("M134 90L144 90L150 80L156 90H166L150 112Z", "#8d9298", opacity=.9), "WESTERN COLORADO UNIVERSITY", ("#d8303c",), "#aeb1b5", style="XXX X00", hd=("#f3f4f6", "#7d8187"), cap=dict(w=178, size=11))
college("Colorado College", [(0, "#f2b41c"), (1, "#f0ac1a")], path("M150 46L176 54C178 80 172 96 150 108C128 96 122 80 124 54Z", INK) + fit("varsity.tiger_face", 150, 76, h=46, c="#f2b41c"), "COLORADO COLLEGE", ("#f2b41c", "#f2b41c"), "#1c1816", style="XXX X00", hd=(WHITE, "#8a5a10"), cap=dict(w=118))
college("Colorado State University", [(0, "#8ab49a"), (.35, "#2a6a40"), (1, "#205c36")], circle(150, 76, 26, "#2f7a50", stroke=WHITE, sw=1.6) + path("M150 66C140 52 124 60 128 76C130 88 142 90 142 80C142 74 136 74 136 78M150 66C160 52 176 60 172 76C170 88 158 90 158 80C158 74 164 74 164 78", "none", stroke=WHITE, sw=4.4, cap="round") + path("M143 70H157L155 88L150 98L145 88Z", WHITE), "COLORADO STATE UNIVERSITY", ("#e2b83a",), "#205c36", cap=dict(w=166))
college("Colorado Mesa University", [(0, "#a87a86"), (.4, "#7a2438"), (1, "#6e1f32")], path("M122 88C118 76 128 62 142 64L138 54L150 62L164 60C174 60 180 52 178 46C188 54 184 68 172 72L178 84L172 94L162 90L154 100L142 104L146 94C138 98 128 96 122 88Z", "#8a2440", stroke="#4a1020", sw=1.6, join="round") + path("M152 74L164 76L158 81Z", WHITE) + path("M172 90C168 86 168 92 172 92", "none", stroke="#c9a23a", sw=2), "COLORADO MESA UNIVERSITY", ("#d8a05a", "#c8ccd0"), "#6e1f38", style="XXX 000", hd=(WHITE, "#6e1f32"), cap=dict(w=176))
college("Metropolitan State University of Denver", [(0, "#14406e"), (1, "#123a78")], path("M118 80C130 76 138 72 146 74C156 64 168 66 184 74C172 74 166 78 162 82L152 86C144 84 132 84 118 80Z", "#1f4a8c", stroke="#c9d6e8", sw=1.4) + path("M146 74C156 68 168 68 180 73L160 76ZM126 82L150 84L144 90Z", "#c8303c") + path("M152 86L158 96L150 90Z", "#c9d6e8") + circle(156, 73, 1.2, WHITE), "MSU DENVER", ("#d8303c", "#123a78"), "#123a78", hd=(WHITE, "#123a78"), cap=dict(w=74, size=12))
college("University of Colorado - Boulder", [(0, "#ecd86a"), (.35, "#d8bc28"), (1, "#d0b41f")], fit("ok_general.bison", 150, 78, w=60, body="#17171a", mane="#17171a", dk="#0a0a0c", lt="#17171a", horn="#17171a", eye="#17171a") + lab(144, 82, "C", 24, "#d8bc28", 18, SLAB, "900") + lab(155, 90, "U", 24, "#d8bc28", 19, SLAB, "900"), "UNIVERSITY OF COLORADO", ("#17171a",), "#17171a", hd=("#efe3a0", "#6a5a10"), cap=dict(w=176, size=12))
college("University of Colorado - Other Campuses", [(0, "#2a2414"), (1, "#8a7640")], lab(140, 84, "C", 38, "#c8b06a", 32, SLAB, "900", stroke=INK, sw=5) + lab(161, 98, "U", 38, "#c8b06a", 32, SLAB, "900", stroke=INK, sw=5) + lab(140, 84, "C", 38, "#c8b06a", 32, SLAB, "900"), "UNIVERSITY  OF  COLORADO", (), "#c0a86c", style="XXX X00", hd=(WHITE, "#2a2414"), cap=dict(w=164))
college("University of Northern Colorado", "#12477f", path("M150 46L176 52L180 76C176 94 164 104 150 110C136 104 124 94 120 76L124 52Z", "#1f4a8c") + fit("varsity.bear_face", 150, 78, h=50, c="#f2b42c", hi="#1f3a6c", mouth="#1f3a6c"), "UNIVERSITY OF NORTHERN COLORADO", ("#f2b42c", "#f2b42c"), "#12477f", style="XXX 000", hd=(WHITE, "#12477f"), cap=dict(w=200, size=10.6))
