"""Rhode Island's own specialty plates (sailboat, electric/hybrid, firefighter)
and its military plates, drawn against dmv.ri.gov (Dec 2026); the helpers and the
charity plates are in ri.py. The state's samples leave the number blank."""

import dies
import insignia as ins
from ct_orgs import heart_medal
from kit import OLDSERIF, SANS, circle, ellipse, g, line, path, rect, star
from lettering import lab
from newengland import INK, WHITE, pen, put
from ri import SLABF, anchor, dash, name, number, ri

SKY, RED = "#1f6cb0", "#dc3434"
DARK = "#1c4f86"


def old_name(k, y=0):
    """RHODE over ISLAND in red slab letters, run out to the edges with fine bars."""
    k.add("".join(rect(4, 6 + y + i * 3.4, 63, 2, RED) for i in range(5)), "".join(rect(233, 21 + y + i * 3.4, 62, 2, RED) for i in range(5)))
    k.over(lab(111, 20 + y, "RHODE", 19, RED, 84, SLABF, "900"), lab(189, 35 + y, "ISLAND", 19, RED, 88, SLABF, "900"))


def star_bar(k, y):
    k.add(rect(4, y, 292, 9.6, SKY), "".join(star(14 + i * 24.7, y + 4.9, 3.4, WHITE) for i in range(12)))


@ri("Reliance optional")
def sailboat(k):
    k.face = WHITE
    c = "#cbc6b8"
    k.add(path("M101 24C104 60 118 92 134 114L128 116C110 94 100 60 101 24Z", "none", stroke=c, sw=1.8), path("M106 32C112 60 128 84 142 108L136 112C122 92 108 62 106 32Z", c), path("M100 26L128 118", "none", stroke=c, sw=2.4), path("M122 112C136 104 156 102 168 116C170 122 168 128 160 130C144 130 128 122 122 112Z", WHITE, stroke=c, sw=2), path("M130 114C142 110 154 110 164 118M140 118L148 108M150 122L158 112", "none", stroke=c, sw=1.4))
    k.add("".join(pen(p, c, 1.6) for p in (((78, 112), (90, 108), (100, 112), (114, 110)), ((86, 120), (100, 117), (118, 121)), ((172, 110), (186, 106), (198, 110), (214, 108)), ((174, 118), (190, 115), (206, 119)), ((120, 126), (134, 131), (152, 134), (176, 128)))))
    old_name(k)
    number(k, 42, 258, DARK, y=42, h=66, lift=False)
    k.over(lab(108, 132, "Ocean", 14, SKY, 43, OLDSERIF, "700"), lab(193, 132, "State", 14, SKY, 35, OLDSERIF, "700"))
    star_bar(k, 135.6)


@ri("Electric/Hybrid")
def electric(k):
    k.face = WHITE
    c = "#86b594"
    k.add(path("M4 112C50 74 110 40 164 40C190 40 208 46 221 57C204 52 190 50 178 54C160 60 148 72 152 90C156 110 180 118 206 114C240 108 270 86 296 62V150H4Z", c))
    k.add(anchor(30, 21, 1.0, SKY))
    name(k, SKY, 150, 31, 162, 30, "'Bodoni 72',Didot,Georgia,serif", "700")
    number(k, 42, 258, DARK, y=42, h=66, lift=False)
    k.over(lab(150, 135, "Electric / Hybrid", 22, "#4a7a68", 150, "'Bodoni 72',Didot,Georgia,serif", "700"))
    dash(k, 267, 127, SKY)


@ri("Firefighter")
def fire(k):
    k.face = WHITE
    p, e = "#eeaaa2", "#a4a4b8"
    arm = "M-15 -14C-18 -28 -24 -36 -32 -41C-16 -48 16 -48 32 -41C24 -36 18 -28 15 -14Z"
    o = "".join(g(path(arm, p, stroke=e, sw=2), 0, 0, 1, rotate=a) for a in (0, 90, 180, 270)) + circle(0, 0, 34, p, stroke=e, sw=2) + circle(0, 0, 28.6, "#f2b8b0", stroke="#f8dcd8", sw=1.2)
    o += lab(0, -35, "FIRE", 10, WHITE, 26, SANS, "700") + lab(0, 43, "RESCUE", 10, WHITE, 44, SANS, "700") + "".join(g(star(0, -22.6, 3.6, WHITE), 0, 0, 1, rotate=a) for a in range(0, 360, 28) if a < 350)
    o += anchor(0, -2, 1.25, WHITE) + path("M-18 10Q0 16 18 10V17Q0 23 -18 17Z", p, stroke=WHITE, sw=1.4) + lab(0, 19, "HOPE", 5.4, WHITE, 17) + path("M-42 -8V8M-38 -8V8M-42 -4H-38M-42 0H-38M-42 4H-38", "none", stroke=WHITE, sw=1.2) + "".join(g(rect(-1.4, -6, 2.8, 12, WHITE), 41, 0, 1, rotate=a) for a in (0, 60, 120))
    k.add(g(o, 150, 76, 1.0), anchor(30, 21, 1.0, DARK))
    name(k, SKY, 150, 31, 162, 30, "'Bodoni 72',Didot,Georgia,serif", "400")
    number(k, 42, 258, DARK, y=42, h=66, lift=False)
    k.over(lab(150, 140, "FIREFIGHTER", 18, DARK, 133, SLABF, "900", stroke=WHITE, sw=1.6))
    dash(k, 267, 127, SKY)


def flag(k):
    """A flag drawn in fading brushwork from the upper left down to the lower right."""
    cant = k.lin([(0, "#3f6aa8"), (.6, "#86aad4"), (1, "#dce8f4")], 0, 0, .3, 1)
    k.add(path("M6 16C24 22 44 8 66 14C80 18 90 20 108 22L122 66C104 72 84 58 62 62C50 64 40 74 26 72C20 52 12 34 6 16Z", cant), "".join(star(18 + c * 14 + r * 2.4, 26 + r * 9 + (c % 3) * 1.6 - c * .6, 3, WHITE) for r in range(4) for c in range(7)))
    red = k.lin([(0, "#f0dcd4"), (.45, "#e4a898"), (.8, "#cf4f3c"), (1, "#c22c22")], 0, 0, 1, .4)
    for i, d in enumerate(("M27 82C44 86 56 74 74 74C98 74 116 86 138 82C158 78 176 88 200 96V101C176 96 158 88 138 92C116 96 98 84 74 84C56 84 44 94 26 90Z",
                           "M26 100C44 104 56 92 74 92C98 92 116 104 138 100C158 98 180 104 208 112L210 118C182 110 158 106 138 110C116 114 98 102 74 102C56 102 44 112 25 108Z",
                           "M25 117C44 121 58 110 76 110C100 110 118 122 140 118C162 116 190 122 214 128L217 134C190 128 162 124 140 128C118 132 100 120 76 120C58 120 44 130 24 126Z",
                           "M160 134C180 130 200 132 220 138L223 142C204 138 184 138 164 142Z",
                           "M110 26C122 28 130 36 142 38V46C130 46 122 38 113 34ZM116 44C130 46 140 58 158 58C166 58 174 56 182 60V66C170 62 160 68 146 66C134 64 126 54 119 52ZM122 62C136 66 148 74 164 74C174 74 182 72 190 78V82C176 78 162 84 148 80C138 78 130 72 124 70Z")):
        k.add(path(d, red))


def vet(design, body, w):
    @ri(design)
    def paint(k):
        k.face = WHITE
        flag(k)
        v = "Verdana,'DejaVu Sans',Geneva,sans-serif"
        k.over(lab(150, 24, "Rhode Island", 19, DARK, 132, v, "700", stroke=WHITE, sw=2))
        number(k, 60, 268, DARK, y=42, h=66, lift=False)
        k.over(lab(150, 139, body, 17, DARK, w, v, "700", stroke=WHITE, sw=2))
        dash(k, 268, 130, DARK, w=19)


vet("Veteran", "Veteran", 70)
vet("Disabled Veteran", "Disabled Veteran", 151)


@ri("Ex-POW")
def pow_(k):
    b = "#1f3f9c"
    k.face = "#e4e6ee"
    k.over(rect(1.4, 1.4, 297.2, 147.2, "none", rx=9, stroke="#2f56b0", sw=2.6))
    k.add(g(ins.wave(0, 0, 84, 52, .1, .1, 1.15, red="#b8242c", blue="#23285c"), 4, 42))
    for x, c in ((82, "E"), (99, "X"), (145, "P"), (171, "O"), (198, "W")):
        k.over(dies.run(c, x, 10, 13, 17, 4, 13, b))
    k.over("".join(circle(x, 26, 1.8, b) for x in (114, 163, 189, 215)), dies.fit("RHODE", 65, 139, 121, 20, 4.2, b, .72), dies.fit("ISLAND", 155, 232, 121, 20, 4.2, b, .72))
    k.over(dies.fit("P" + k.number(3), 112, 270, 40, 68, 8.4, b, .74), "".join(circle(x, y, 3.6, "#15151a") for x, y in ((57, 12), (242, 12), (57, 138), (242, 138))))


@ri("Purple Heart")
def purple(k):
    n = "#1c1f5c"
    k.face = "#dfe0ea"
    k.over(rect(1.4, 1.4, 297.2, 147.2, "none", rx=9, stroke=INK, sw=1.6))
    k.add(put(heart_medal(k).replace("#7a4a9c", "#2c2f74"), (246, 44, 48, 102), 32, 70, h=80), rect(14, 26, 40, 5, "#dfe0ea"))
    for i, c in enumerate("PH"):
        k.over(lab(74, 66 + i * 38, c, 35, n, 21))
    k.over(lab(151, 26, "COMBAT WOUNDED", 21, n, 148, "'Arial Narrow',Arial,sans-serif", "700"), lab(152, 133, "RHODE ISLAND", 21, n, 124, "'Arial Narrow',Arial,sans-serif", "700"))
    k.over(dies.fit(k.number(4).replace("0", "3"), 106, 276, 40, 70, 8.6, n, .78), rect(250, 117, 40, 25, "none", rx=2, stroke="#b4b6c4", sw=1), "".join(circle(x, y, 3.6, INK) for x, y in ((58, 17), (237, 16), (58, 134), (237, 134))))


def bald_eagle(c, y):
    """An eagle with raised wings behind a round shield, over crossed branches; its box is (-26, -24, 52, 48)."""
    wing = path("M-5 -8C-9 -18 -17 -23 -26 -23C-26 -18 -25 -14 -23 -11C-23 -7 -21 -4 -19 -2C-18 2 -14 5 -7 5Z", c) + path("M-23 -19L-8 -7M-22 -12L-8 -3M-19 -5L-8 1", "none", stroke=y, sw=1.1)
    return wing + g(wing, 0, 0, -1, 1) + path("M-5 -10C-5 -18 0 -21 5 -19L10 -15L5 -14L5 -8Z", c) + circle(2, -16, .9, y) + path("M-8 -9H8V2C8 8 3 11 0 12C-3 11 -8 8 -8 2Z", y, stroke=c, sw=1.4) + path("M-8 -4H8M-4 -4V9M0 -4V12M4 -4V9", "none", stroke=c, sw=1.2) + path("M-6 11L-10 20H10L6 11M-20 11Q-12 20 0 19Q12 20 20 11", "none", stroke=c, sw=2) + "".join(ellipse(x, 14 + abs(x) * -.1, 2.6, 1.4, c, rotate=a) for x, a in ((-19, 50), (-14, 30), (14, -30), (19, -50)))


@ri("National Guard")
def guard(k):
    k.face = "#fdf8f8"
    y, b = "#e6e098", "#2f7a94"
    old_name(k)
    k.add(circle(54, 71, 38, y, stroke=b, sw=1.4), circle(54, 71, 29, y, stroke=b, sw=1.2), "".join(line(54 + 0, 68, round(54 + 27 * c, 1), round(68 + 25 * s, 1), "#8ab4a0", .6) for c, s in ((1, 0), (.9, .43), (.62, .78), (.22, .97), (-.22, .97), (-.62, .78), (-.9, .43), (-1, 0), (-.9, -.43), (-.62, -.78), (-.22, -.97), (.22, -.97), (.62, -.78), (.9, -.43))))
    k.add(ins.arc_text("RHODE ISLAND NATIONAL GUARD", 31, 0, 6.4, b, cx=54, cy=71, family=OLDSERIF, span=270), ins.arc_text("1636", 31.4, 180, 6, b, cx=54, cy=71, family=OLDSERIF, span=30, inside=True))
    k.add(put(bald_eagle(b, y), (-26, -24, 52, 48), 54, 73, w=46))
    number(k, 98, 288, DARK, y=42, h=64, lift=False)
    k.over(lab(150, 117, "NATIONAL GUARD", 10, RED, 101, SLABF, "900"))
    star_bar(k, 120)


def proof(k):
    """The outline sheet the DMV draws its newer samples on."""
    k.face = WHITE
    k.add(rect(6, 6, 288, 138, "none", rx=9, stroke="#8a8f94", sw=.8), rect(12, 11, 276, 128, "none", rx=8, stroke="#a4a9ae", sw=.8))
    k.over("".join(circle(x, y, 4, WHITE, stroke="#8a8f94", sw=.8) for x, y in ((66, 20), (234, 20), (66, 130), (234, 130))))


@ri("Gold Star Family")
def gold(k):
    proof(k)
    k.add(path("M150 18L250 110Q250 115 244 115H56Q52 115 54 110Z", "#cddaf0"), "".join(star(x, y, 9, WHITE) for x, y in ((128, 51), (102, 71), (156, 70), (77, 92), (129, 92), (182, 92), (102, 109), (154, 109), (208, 109), (205, 74), (178, 46), (150, 30))))
    s = "#222326"
    k.add(ellipse(30, 43, 10, 6, s), path("M20 43C21 36 39 36 40 43L42 46H18Z", s), path("M29 48V96M26 52H34V74L30 78M33 62L39 70L36 72", "none", stroke=s, sw=3.4), path("M26 84H36V96L48 102C52 105 52 109 48 109H27Z", s))
    k.add(path("M259 50.4A21.6 21.6 0 1 1 258.9 50.4Z", "none", stroke="#c9a83c", sw=4.4).replace("/>", ' stroke-dasharray="3 1.6"/>'), circle(259, 72, 24, "none", stroke="#a8882c", sw=.9), circle(259, 72, 18.4, "#d8c05c", stroke="#8a6a1c", sw=.8), circle(259, 72, 15, "#6a2f8c"), star(259, 72, 11.6, "#ecd05c", stroke="#8a6a1c", sw=.6))
    name(k, DARK, 150, 29, 154, 20, OLDSERIF, "700", "RHODE ISLAND")
    number(k, 58, 230, DARK, y=42, h=64, s=7, lift=False)
    k.over(lab(149, 133, "GOLD STAR FAMILY", 15, "#c9b02c", 137, "Copperplate,'Copperplate Gothic Bold',Georgia,serif", "700", stroke="#6a5a14", sw=1.2))
    dash(k, 260, 124, DARK)


@ri("Bronze Star Medal")
def bronze(k):
    proof(k)
    k.add(anchor(43, 24, .96, DARK), lab(51, 43.6, "Bronze Star Medal", 5, DARK, 33, OLDSERIF, "700"), g(ins.medal("bronze_star", 0, 0, 1.24), 51, 46))
    name(k, DARK, 150, 32, 153, 27, OLDSERIF, "700")
    number(k, 82, 272, DARK, y=42, h=66, lift=False)
    k.over(lab(150, 131, "Bronze Star Medal", 18, DARK, 151, OLDSERIF, "700"))
    dash(k, 260, 124, DARK)
