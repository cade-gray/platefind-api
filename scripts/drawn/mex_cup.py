"""Mexico: the 2026 World Cup commemorative plates of Mexico City, San Luis
Potosí, Puebla, Baja California (national and border), Nuevo León, Guerrero and
Tlaxcala. The tournament's own marks become plain lettering."""

import random

from kit import CONDENSED, circle, drawn, ellipse, g, path, poly, rect
from lettering import lab
from mex import (AUTO, BORDER, INK, WHITE, auto, axolotl, ball, confetti, corner, jaguar_face, pol, qr, seal, serial)

CDMX, SLP, PUE, BC, NL, TLX = ("Ciudad de México", "San Luis Potosí", "Puebla", "Baja California", "Nuevo León", "Tlaxcala")


# ------------------------------------------------------------- Mexico City
def folk_flora(x0, x1, y0, y1, seed=5, dark=False):
    """The band of flowers, birds, cactus, maize and axolotls along the top."""
    rnd = random.Random(seed)
    green, blue = ("#3fae5a", "#4a9ad8") if dark else ("#2f8a4a", "#2f7ac0")
    cols = ("#e0762a", "#d23a7a", blue, "#e8b02e", green)
    o, step, i = "", 12.4, 0
    x = x0 + 5
    while x < x1:
        for row, y in enumerate((y0 + 6, (y0 + y1) / 2 + 1, y1 - 4.5)):
            px, py = x + (6 if row % 2 else 0) + rnd.uniform(-1.4, 1.4), y + rnd.uniform(-1, 1)
            if px > x1 - 2:
                continue
            kind, c = (i * 5 + row * 3) % 7, cols[(i * 3 + row * 2) % 5]
            if kind in (0, 3):                                  # flower
                o += "".join(circle(*pol(2.6, a, round(px, 1), round(py, 1)), 1.8, c) for a in range(0, 360, 60)) + circle(round(px, 1), round(py, 1), 1.4, "#f7e08a")
            elif kind == 1:                                     # leafy sprig
                o += g(path("M0 6C0 0 1 -4 3 -7M0 2C-4 1 -5 -2 -5 -4C-1 -4 0 -1 0 2ZM1 -1C5 -1 6 -4 6 -6C2 -6 1 -3 1 -1Z", green, stroke=green, sw=.8), round(px, 1), round(py, 1), rotate=rnd.randint(-40, 40))
            elif kind == 2:                                     # bird
                o += g(path("M-6 1C-3 -2 0 -2 2 -1C3 -4 6 -4 6 -2L8 -1L6 0C5 4 0 5 -3 3L-7 5ZM-2 0L-5 -5L2 -2Z", c), round(px, 1), round(py, 1), rotate=rnd.randint(-25, 25))
            elif kind == 4:                                     # axolotl
                o += g(path("M-9 2C-5 4 -3 2 0 0C2 -3 7 -4 9 -1C9 2 5 3 3 3L1 5L0 3C-3 4 -6 5 -9 2ZM6 -3L5 -6M8 -3L9 -5M4 -2L2 -5", "#d23a7a", stroke="#d23a7a", sw=.8), round(px, 1), round(py, 1))
            elif kind == 5:                                     # maize
                o += g(ellipse(0, -1, 2, 5, "#e8b02e") + path("M-3 5C-5 0 -3 -2 -1 1L0 5L1 1C3 -2 5 0 3 5Z", green), round(px, 1), round(py, 1), rotate=rnd.randint(-30, 30))
            else:                                               # cactus
                o += g(path("M0 6V-6M0 2H-3.6V-2M0 0H3.6V-4", "none", stroke=green, sw=2.2, cap="round", join="round"), round(px, 1), round(py, 1))
        x += step
        i += 1
    return o


def capital(k, face, ink, die, number, line=None, eco=False, dark=False):
    """The issued plates: a white tab with the city's marks in the pattern band,
    the mascot at the right and the commemorative line at the very bottom. The
    ecological ones put the mascot beside a white leaf."""
    k.face = face
    k.add(folk_flora(10, 290, 7, 36, dark=dark))
    k.add(path("M104 5H194V29C194 33 191 36 187 36H111C107 36 104 33 104 29Z", "#f7f5f6"))
    k.add(path("M112 15H123V24C123 28 119 29.5 117.5 30C116 29.5 112 28 112 24Z", "#b0283e"), rect(115, 18, 5, 7, "#f7f5f6", rx=1),
          path("M133 13C128 17 128 27 133 30C138 27 138 17 133 13Z", "#d8402e"), circle(133, 24, 3, "#f0a02e"), circle(133, 18, 2, "#5aae5a"))
    k.add(lab(166, 21.6, "CIUDAD DE MÉXICO", 5.2, "#b0283e", 46, weight="800"), lab(166, 26.6, "CAPITAL DE LA TRANSFORMACIÓN", 3.2, "#b08a4a", 46))
    k.add(circle(91, 21, 8, "#d8c07a", stroke="#a8883a", sw=.7), circle(91, 21, 5, "none", stroke="#a8883a", sw=.7), qr(203, 10, 21))
    k.add(circle(22, 22, 9.6, face), lab(22, 28, "T", 17, "#d8242e"))
    if eco:
        serial(k, number, 13, 226, 43, 58, 6, die)
        k.over(rect(234, 99, 56, 5, "#1f8a3a"), path("M254 42C240 54 236 66 238 78C240 90 250 96 258 95C268 93 274 84 272 72C270 60 262 50 254 42Z", WHITE, stroke="#1fa86a", sw=2.6),
               path("M256 58C253 72 252 86 248 99M255 66H266M253 76H266M251 87C256 87 262 85 265 82M253 74L244 68M251 86L243 80", "none", stroke="#1fa86a", sw=2.4, cap="round"))
        k.over(g(axolotl(crown=True, shorts="#1f7a4a", ball_=False), 249, 51, .6))
    else:
        serial(k, number, 13, 224, 43, 60, 6.2, die)
        k.over(rect(238, 100, 38, 3, "#2f7a3a"), g(axolotl(), 237, 47, .64))
    k.add(seal(27, 132, 12, ink), circle(273, 132, 12, "none", stroke=ink, sw=1.4), circle(273, 132, 9.6, "none", stroke=ink, sw=.6))
    k.add(lab(273, 127.6, "MÉXICO", 4.4, ink, 15), ball(273, 132.4, 3.4, ink, face), lab(273, 140.6, "2026", 4.2, ink))
    k.add(lab(150, 124, "09 CIUDAD DE MÉXICO", 11.4, ink, 150, weight="600"))
    auto(k, 150, 133, 6.6, ink, "TRANSPORTE PRIVADO VEHÍCULO ECOLÓGICO" if eco else AUTO, 170 if eco else 152, weight="500")
    k.add(lab(150, 141.4, "PLACA CONMEMORATIVA MÉXICO 2026", 5.6, line or ink, 116, weight="800"))


@drawn(CDMX, "Mundial 2026: Blanca")
def cdmx_white(k):
    capital(k, "#f1f1f0", "#8a7a3a", "#b0923a", "R47-BHN")


@drawn(CDMX, "Mundial 2026: Amarilla")
def cdmx_yellow(k):
    capital(k, "#ecca3a", INK, INK, "L82-CKR")


@drawn(CDMX, "Mundial 2026: Negra")
def cdmx_black(k):
    capital(k, "#121316", "#f4f4f2", "#e2ae2c", "D35-FKT", "#e2c04a", dark=True)


@drawn(CDMX, "Mundial 2026: Ecológica Amarilla")
def cdmx_eco_yellow(k):
    capital(k, "#f0982a", INK, "#2a1c1c", "97G-316", eco=True)


@drawn(CDMX, "Mundial 2026: Ecológica Negra")
def cdmx_eco_black(k):
    capital(k, "#121316", "#f4f4f2", "#f2dc2a", "08H-542", "#e8c83a", eco=True, dark=True)


# --------------------------------------------------------- San Luis Potosí
TILES = ("#1f5a48", "#2f8a5a", "#16402f", "#a8c83a", "#2fae8a", "#c8d84a", "#d6247a")


def slp_marks(k, ink=WHITE, x=150):
    k.add(circle(94, 19, 9.6, "#c8ae78", stroke="#f0e2c0", sw=.8), lab(94, 16.6, "COPA", 3, INK), lab(94, 19.8, "MUNDIAL", 3, INK), lab(94, 24, "2026", 4, INK))
    k.add(lab(x - 3, 17, "POTOSÍ", 6.4, ink, 23), lab(x - 9, 24, "sin límites", 7.6, ink, 37, style="italic", weight="800"))
    for a, c in ((30, "#d6247a"), (90, "#c8d84a"), (150, "#2fae8a"), (210, "#d6247a"), (270, "#c8d84a"), (330, "#2fae8a")):
        k.add(g(path("M0 -2.4L2.6 -5.4L0 -9.4L-2.6 -5.4Z", c, stroke=WHITE, sw=.5), x + 24, 18, rotate=a))
    k.add(qr(257, 11, 17))


def slp_2026(k, x, ink, year):
    k.over(lab(x, 116, "PLACA", 3.4, ink), lab(x, 120, "CONMEMORATIVA", 3.4, ink, 26), lab(x, 127, "MÉXICO", 7, ink, 27, weight="800"), lab(x, 136, "2026", 10, year, 27, weight="800"))


def slp_name(k, x, w, ink="#173f30", y=122):
    k.over(path(f"M{x - w / 2 + 4} {y}H{x + w / 2 + 3}L{x + w / 2 - 2} {y + 12}H{x - w / 2 - 2}Z", WHITE))
    k.over(lab(x, y + 9.6, "SAN LUIS POTOSÍ", 9.4, ink, w - 10, weight="800"), lab(x, y + 18.6, AUTO, 5, WHITE, w - 6))


@drawn(SLP, "Mundial 2026: Jaguar")
def slp_jaguar(k):
    k.face = "#eef0ef"
    k.add(confetti(0, 0, 300, 31, TILES, 10, 4), confetti(0, 119, 300, 31, TILES, 10, 9))
    k.add(circle(72, 74, 26, "none", stroke="#dfe3e1", sw=2), circle(226, 74, 26, "none", stroke="#dfe3e1", sw=2))
    slp_marks(k)
    corner(k, "T", 27, 26, 13, WHITE)
    k.add(g(jaguar_face(), 146, 105, .84), "".join(ellipse(x, 118, 6.4, 5, "#e08a2e") + path(f"M{x - 2.4} 119v3M{x + 1.6} 119v3", "none", stroke="#3a2212", sw=.9) for x in (127, 166)))
    serial(k, "VBA-274-E", 20, 280, 38, 62, 6.4)
    k.over(seal(26, 134, 11, WHITE, "#1f5a48"), ball(96, 131, 12))
    slp_2026(k, 268, WHITE, "#c8d84a")
    slp_name(k, 160, 104, y=121)


@drawn(SLP, "Mundial 2026: Cotorra")
def slp_parrot(k):
    k.face = k.lin(((0, "#1f7040"), (1, "#195c34")))
    b = path("M176 150C160 120 172 96 190 84C180 60 192 30 222 24C256 18 280 40 278 70C300 96 292 134 280 150Z", "#2f6a3a")
    b += path("M190 84C200 104 240 112 276 84C272 116 262 140 250 150H196C184 128 184 104 190 84Z", "#26402f")
    for r in range(5):
        for i in range(7 - r % 2):
            b += path(f"M{194 + i * 12 + (r % 2) * 6} {98 + r * 10}a6 7 0 0 0 12 0Z", ("#3a4a42", "#4f7a3a", "#33463c")[(i + r) % 3], stroke="#1c2e26", sw=.6)
    b += path("M212 22C216 10 224 6 230 4C228 12 230 16 236 10C234 18 230 22 226 26Z", "#a8c83a")
    b += path("M204 34C190 40 184 58 192 74C204 70 216 60 220 46Z", "#d8dc3a") + path("M192 74C198 78 206 76 210 68L220 50Z", "#b8a82a")
    b += path("M206 74C212 86 226 84 232 70C224 74 214 74 206 74Z", "#c8246a")
    b += path("M218 30C236 22 262 26 268 46C260 34 236 30 218 30Z", "#7ac04a")
    b += circle(243, 46, 13, "#f4efe4", stroke="#8a6ab0", sw=2) + circle(242, 47, 8, "#7a4a2a") + circle(242, 47, 4.6, INK) + circle(239, 44, 2, WHITE)
    for x, y in ((200, 92), (222, 100), (262, 96)):
        b += path(f"M{x} {y}l8 -3l-2 8Z", "#d6247a")
    b += path("M172 84C168 104 176 120 190 128C186 112 184 96 184 88Z", "#6aa83a")
    b += path("M262 122C268 116 280 116 286 122M264 124l-3 6M272 122l-1 7M280 122l2 7", "none", stroke="#e0762a", sw=3.2, cap="round")
    k.add(b)
    slp_marks(k)
    corner(k, "T", 27, 26, 13, WHITE)
    k.add(confetti(0, 143, 300, 7, TILES, 7, 2))
    serial(k, "VBG-618-E", 20, 280, 38, 62, 6.4, "#f6f7f6", edge="#0f2f26", edge_w=.7)
    k.over(seal(26, 131, 11, "#dfe8e2"), ball(271, 132, 13))
    slp_2026(k, 62, WHITE, "#c8d84a")
    slp_name(k, 160, 100, y=122)


@drawn(SLP, "Mundial 2026: Verde")
def slp_green(k):
    k.face = k.lin(((0, "#74bc34"), (1, "#66ae2c")))
    k.add(circle(150, 78, 34, "none", stroke="#a6d03a", sw=5), circle(282, 84, 34, "none", stroke="#a6d03a", sw=5), circle(20, 84, 34, "none", stroke="#a6d03a", sw=5))
    # a dancer in silhouette, arms out, in the middle ring
    k.add(path("M150 34C146 34 145 40 148 43L146 50L122 68L108 74L124 74L144 64L142 84L120 96L142 95L146 100L144 126H156L153 100L158 95L180 94L157 84L156 64L176 76L192 76L178 70L154 50L152 43C155 40 154 34 150 34Z", "#24584a"))
    k.add(confetti(0, 141, 300, 9, TILES, 8, 6))
    slp_marks(k)
    corner(k, "T", 27, 26, 13, WHITE)
    serial(k, "VBD-905-E", 20, 280, 38, 62, 6.4, "#f6f7f6", edge="#3f7a3a", edge_w=.7)
    k.over(seal(26, 130, 11, "#e8f2e2"), ball(276, 126, 22))
    slp_2026(k, 62, "#173f30", "#173f30")
    slp_name(k, 154, 112, y=121)


# ------------------------------------------------------------------ Puebla
def puebla(k, top, mid, lt, number, brown):
    """The two Puebla plates differ only in colour: volcanoes, Talavera, a carnival
    dancer and an old block wall in one tint under a white number."""
    k.face = "#f1f0ee"
    k.add(path("M0 0H300V121H208C200 121 200 112 192 112H118C110 112 110 121 102 121H0Z", k.lin(((0, top), (.45, top), (1, brown)))))
    s = path("M0 84C40 62 62 60 84 56L102 40C106 36 112 36 116 41L134 56C160 54 178 40 194 46C214 52 236 66 300 64V112H0Z", mid)
    s += path("M88 54L102 40C106 36 112 36 116 41L130 54L120 50L112 56L104 49Z", "#f4f2ee" if lt != "#e8506a" else "#f2b8c0")
    s += path("M178 47L194 46L210 52L196 51L188 54Z", lt) + path("M109 34C112 28 120 28 118 22C126 24 122 34 113 36Z", lt, opacity=.7)
    for cx, cy, r in ((34, 66, 13), (46, 92, 12), (18, 98, 9)):                      # Talavera plates
        s += circle(cx, cy, r, lt) + circle(cx, cy, r * .78, mid) + "".join(ellipse(*pol(r * .44, a, cx, cy), r * .2, r * .32, lt, rotate=a) for a in range(0, 360, 60)) + circle(cx, cy, r * .16, lt)
    s += path("M72 62H90C88 68 98 74 97 84C96 94 90 98 88 100H74C70 96 65 92 65 84C65 74 74 68 72 62Z", lt) + path("M68 82H95M70 90H93", "none", stroke=mid, sw=2)
    s += path("M96 100L99 92H122L130 99H138C142 100 142 110 140 110H92C90 106 92 101 96 100Z", lt) + circle(103, 110, 5, top) + circle(130, 110, 5, top) + path("M102 98L104 94H111V98ZM114 98V94H121L125 98Z", mid)
    for cx in (166, 192, 214):                                                          # dancers
        s += circle(cx, 73, 4, lt) + path(f"M{cx - 9} 70C{cx - 5} 60 {cx + 5} 60 {cx + 9} 70Z", lt) + path(f"M{cx - 4} 78H{cx + 4}L{cx + 10} 98H{cx - 10}ZM{cx - 4} 80L{cx - 12} 88M{cx + 4} 80L{cx + 12} 74", lt, stroke=lt, sw=2) + path(f"M{cx - 3} 98V108M{cx + 3} 98V108", "none", stroke=lt, sw=2.4)
    s += path("M232 72H242V66H254V60H264V54H276V108H232Z", lt, opacity=.75)              # the old block wall
    s += path("M232 80H276M232 88H276M232 96H276M242 66H276M254 73H276M240 80V88M252 72V80M264 60V72M258 80V88M246 88V96M266 88V96M238 96V108M256 96V108", "none", stroke=mid, sw=1)
    s += path("M200 50V70M200 54L186 66M200 54L214 64", "none", stroke=lt, sw=1)
    s += path("M0 104C60 92 110 112 170 102C220 94 260 108 300 100M0 110C70 100 120 118 190 108", "none", stroke=lt, sw=1.4, opacity=.8)
    k.add(g(s, opacity=.92))
    k.add(path("M0 121H102C110 121 110 112 118 112H192C200 112 200 121 208 121H300", "none", stroke="#c9a04a", sw=1.1))
    corner(k, "T", 19, 25, 14, "#e0a030", weight="400")
    k.add(lab(142, 27, "PUEBL", 20, "#f8f7f4", 74, weight="800"), path("M181 27L188.6 12.8H192.4L200 27H195L190.5 18L186 27Z", "#f8f7f4"), path("M190.5 11.6C186 8 188 4 190.5 7C193 4 195 8 190.5 11.6Z", "#e8402e"))
    k.add(qr(261, 9, 20), circle(290, 14, 2, "#f1f0ee"))
    pitch = (286 - 14) / (6 + 2 * .62 + .77)                     # the last letter is silver
    serial(k, number[:-1], 14, 286 - pitch, 38, 62, 7, "#f7f6f3", edge=brown, edge_w=.8)
    serial(k, number[-1], 286 - pitch * .77, 286, 38, 62, 7, "#b8bcc0", edge=brown, edge_w=.8)
    k.over(lab(56, 118, AUTO, 6, "#e0a030", 88, weight="600"), lab(207, 110.4, "Placa conmemorativa", 4.4, "#e0a030", 38, weight="600"), lab(207, 118.6, "2   26", 8.4, "#e0a030", 23), ball(203.9, 115.6, 2.6, brown, "#e0a030"))
    k.over(circle(150, 129, 16.6, "#9a8b80", stroke="#7a6a60", sw=1), circle(150, 129, 13.4, "none", stroke="#63544c", sw=1.6), circle(150, 129, 10, "none", stroke="#63544c", sw=.6),
           lab(150, 124.6, "MÉXICO", 5.4, "#4f423c", 20), ball(150, 129.4, 3.6, "#4f423c", "#b8aaa0"), lab(150, 138.6, "2026", 5, "#4f423c"))
    k.over(g(axolotl("#2a5a3a", "#d8644a", "#c8402e", crown=False, shorts="#f1efe8", word="PUE"), 231, 102, .47))
    k.over(seal(21, 134, 10, "#5a3a36"), lab(92, 133, "POR AMOR A", 5, "#7a2434", 28), lab(92, 139.6, "PUEBLA", 6.6, "#5a4a48", 26, weight="800"),
           lab(204, 133, "Pensar", 6.4, "#5a4a48", 22, weight="800"), lab(204, 140, "en Grande", 6.4, "#7a2434", 30, weight="800"),
           rect(270, 124, 14, 20, "none", rx=1.5, stroke="#6a5a55", sw=1), rect(273.6, 129, 7, 9, "none", rx=1, stroke="#6a5a55", sw=.8))


@drawn(PUE, "Mundial 2026: Verde")
def puebla_green(k):
    puebla(k, "#0f1714", "#1f7a58", "#55c08a", "TNM-417-C", "#33190f")


@drawn(PUE, "Mundial 2026: Roja")
def puebla_red(k):
    puebla(k, "#7a1420", "#a81c34", "#d8405a", "TPR-852-C", "#6a1018")


# --------------------------------------------------------- Baja California
RAIN = ("#5a3f9a", "#2f8a72", "#f4f2ee", "#e0602a", "#4a6ad8", "#c0a0dc", "#b8202e", "#5fae6a", "#f4f2ee", "#26366e", "#b8d84a", "#8a78d8")


def baja(k, number, border=False):
    k.face = "#f6f6f5"
    for x, y in ((52, 60), (104, 96), (160, 56), (212, 92), (252, 56), (40, 100), (140, 74)):
        k.add(g(ball(0, 0, 11, "#e6e7ea", "#f6f6f5"), x, y))
    x, i = 38, 0
    for w in (9, 13, 10, 9, 12, 8, 6, 5, 6, 5, 6, 5, 6):         # stripes, mirrored in width but not in colour
        k.add(rect(x, 6, w + .3, 21, RAIN[(i * 5 + 4) % len(RAIN)]), rect(300 - x - w, 6, w + .3, 21, RAIN[(i * 7 + 2) % len(RAIN)]))
        x, i = x + w, i + 1
    for i in range(6):                                          # the nested arches in the middle of the band
        k.add(path(f"M{139 - i * -2.4:.1f} 27V{8 + i * 3:.1f}H{161 - i * 2.4:.1f}V27Z", ("#b8202e", "#e8402e", "#c0a0dc", "#b8202e", "#f4f2ee", "#26366e")[i]))
    for i in range(13):                                         # the bow of ribbons along the bottom
        r = 150 - i * 9.6
        k.add(f'<ellipse cx="150" cy="{164 + i * .6:.1f}" rx="{r:.1f}" ry="{r * .29:.1f}" fill="{RAIN[(i * 5 + 1) % len(RAIN)]}"/>')
    k.add(rect(136, 128, 28, 22, "#b8202e", rx=5), rect(142, 133, 16, 17, "#4a6ad8", rx=4), rect(147, 139, 6, 11, "#f4f2ee", rx=2))
    corner(k, "T", 23, 27, 17, "#d8384a", weight="900")
    k.add(rect(264, 5, 23, 24, "#f6f6f5"), qr(266, 7.5, 19), lab(150, 35.4, "BAJA CALIFORNIA", 7.4, "#7a1c2a", 82, weight="800"))
    k.over(lab(9.6, 78, BORDER if border else AUTO, 4, INK, 78 if border else 62, rotate=-90))
    k.over(lab(134, 118.4, "COPA MUNDIAL DE LA FIFA", 10.6, "#7a1c2a", 172, weight="800"))
    pitch = (284 - 18) / (6 + 2 * .62 + .77)
    serial(k, number[:-1], 18, 284 - pitch, 40, 62, 6.8)
    serial(k, number[-1], 284 - pitch * .77, 284, 40, 62, 6.8, "#77797e")
    k.over(lab(249, 112, "26", 15, INK, 15, family=CONDENSED, weight="900"), lab(249, 117.4, "COPA", 4, INK, 13), lab(249, 121.6, "MUNDIAL 2026", 3.2, INK, 21))
    k.over(seal(20, 133, 8.6, "#7a1c2a", "#f6f6f5"))


@drawn(BC, "Copa Mundial 2026")
def baja_cup(k):
    baja(k, "BNR-463-C")


# -------------------------------------------------------------- Nuevo León
@drawn(NL, "Mundial 2026")
def nuevo_leon_cup(k):
    k.face = "#f1ede2"
    k.add(rect(0, 0, 300, 36, k.lin(((0, "#a8c43a"), (.18, "#d8b02e"), (.36, "#f08a24"), (.7, "#ee7a22"), (.84, "#d8a82e"), (1, "#7ab83a")), 0, 0, 1, 0)))
    k.add(poly(((20, 36), (56, 0), (78, 0), (42, 36)), "#e8d04a", .4), poly(((204, 36), (240, 0), (262, 0), (226, 36)), "#e8d04a", .4), poly(((76, 36), (112, 0), (122, 0), (86, 36)), "#f7a850", .5))
    # a plain rampant lion with a ball at its feet
    lion = circle(1, -8, 6.2, "#fdf6e6") + circle(2.6, -8, 3.6, "#ee7a22") + circle(3.8, -8.8, .7, "#fdf6e6")
    lion += path("M-3 -3C-6 3 -5 8 -3 10L-7 14H-2L1 8L5 14H10L5 8C6 4 5 -1 4 -3ZM3 -1L10 -4L11 -1L4 3ZM3 3L10 3L10 6L3 6Z", "#fdf6e6")
    lion += path("M-4 8C-11 8 -12 1 -8 -3", "none", stroke="#fdf6e6", sw=1.6, cap="round") + circle(-8, -4, 1.8, "#fdf6e6")
    k.add(g(lion, 149, 18.6, .98), ball(162.6, 30, 3, "#ee7a22", "#fdf6e6"))
    corner(k, "T", 20, 26, 14)
    k.add(qr(258, 7, 18, INK, "#a8c86a"), lab(267, 31, "2026", 5, "#fdf6e6", 14))
    serial(k, "TEH-346-C", 18, 282, 43, 62, 6.4)
    k.add(seal(24, 133, 7.6, INK), circle(42, 133, 7, "none", stroke=INK, sw=1), circle(42, 133, 4, "none", stroke=INK, sw=.8), lab(64, 129, "19", 9, INK, weight="400"))
    k.add(lab(121, 127, "NUEVO", 16, "#26262a", 58, weight="800"), lab(178, 127, "LEÓN", 16, "#ee7a22", 47, weight="800"))
    auto(k, 150, 138, 6, INK, w=112)
    k.add(lab(230, 128, "MÉXICO", 5, INK, 20), path("M266 120L274 118L282 120V130C282 135 276 137 274 138C272 137 266 135 266 130Z", "none", stroke=INK, sw=1), rect(271, 123, 6, 7, INK, rx=1))


# ---------------------------------------------------------------- Tlaxcala
@drawn(TLX, "Placa Conmemorativa México 2026")
def tlaxcala_cup(k):
    k.face = "#f3f1f3"
    gr, yellow, blue, lime, orange, purple = "#2f9a3a", "#f2b41e", "#2a48a8", "#8ac42e", "#f0802a", "#8a3a94"
    band = rect(8, 8, 284, 28, purple) + path("M8 8H48C40 18 40 28 44 36H8Z", gr) + path("M48 8H110C104 18 104 28 108 36H44C40 28 40 18 48 8Z", yellow)
    band += path("M110 8H196V36H108C104 28 104 18 110 8Z", blue) + circle(190, 24, 25, lime) + path("M214 8H266C262 20 254 30 246 36H212C218 26 218 18 214 8Z", orange)
    cid = k.id("band")
    k.defs.append(f'<clipPath id="{cid}"><path d="M20 8H280C288 8 292 12 292 20V36H8V20C8 12 12 8 20 8Z"/></clipPath>')
    net = "".join(f"M{x} 8L{x + 18} 36M{x + 18} 8L{x} 36" for x in list(range(44, 100, 13)) + list(range(214, 292, 13)))
    k.add(f'<g clip-path="url(#{cid})">{band}{path(net, "none", stroke=WHITE, sw=.6, opacity=.6)}</g>')
    corner(k, "T", 30, 31, 22, "#1f3a2a", weight="900")
    k.add(path("M82 12H104V26C104 32 96 34 93 35C90 34 82 32 82 26Z", "#e8c04a", stroke=WHITE, sw=1), path("M86 15H100V26C100 29 95 31 93 32C91 31 86 29 86 26Z", "#c8242e"), path("M90 28V19H96V28Z", "#f0d88a"))
    k.add("".join(ellipse(*pol(5, a, 125, 22), 2, 4.6, "none", rotate=a).replace("<ellipse ", '<ellipse stroke="#e0b46a" stroke-width="1" ') for a in range(0, 360, 45)))
    k.add(lab(167, 22, "TLAXCALA", 10.4, "#e8b25a", 56, weight="800"), lab(167, 28, "UNA NUEVA HISTORIA", 4.2, "#e8b25a", 46))
    k.add(circle(212, 22, 11, "#e8cf9a", stroke="#b8903a", sw=1), ball(212, 23, 3.6, "#8a6a2a", "#f2e4c0"), lab(212, 17.6, "MÉXICO", 3.6, "#8a6a2a"), lab(212, 31, "2026", 3.6, "#8a6a2a"))
    k.add(qr(260, 11, 20))
    serial(k, "XUY-528-F", 20, 280, 41, 60, 7)
    k.over(lab(174, 111.6, "PLACA CONMEMORATIVA MÉXICO 2026", 6.6, "#a81c34", 134, weight="800"))
    fid = k.id("foot")
    k.defs.append(f'<clipPath id="{fid}"><rect x="52" y="113" width="204" height="30" rx="15"/></clipPath>')
    f = rect(52, 113, 204, 30, purple) + rect(52, 113, 50, 30, gr) + rect(100, 113, 40, 30, yellow) + path("M128 143C130 126 144 118 156 113H176V143Z", blue) + circle(168, 131, 18, lime) + path("M182 143C188 134 186 122 180 113H230V143Z", orange) + path("M226 143C222 132 224 120 234 113H256V143Z", purple)
    f += path("M56 124V143M56 128H66V143M80 113V143M92 113V143M92 122H100M92 136H100", "none", stroke=WHITE, sw=1) + circle(80, 130, 5, "none", stroke=WHITE, sw=1)
    f += lab(71, 124, "29", 9, WHITE, weight="800") + ball(116, 129, 8, yellow, WHITE)
    f += path("M141 141L138 131L142 134L141 123H144L146 131L147 121H150L150 131L153 123L156 124L154 133L157 130L159 132L153 141Z", WHITE)
    f += path("M160 131C160 127 166 126 168 128L176 126V129H171C172 135 166 138 162 136C160 135 160 133 160 131Z", WHITE) + circle(165, 132, 1.8, lime)
    f += path("M190 128C196 128 200 126 204 122L210 126C212 132 218 134 220 136C222 139 218 140 214 140H192C188 140 188 130 190 128Z", WHITE) + path("M202 126L206 130M199 128L203 132M192 142V140M198 142V140M206 142V140M214 142V140", "none", stroke=orange, sw=1)
    f += circle(240, 118, 2.6, WHITE) + path("M236 122L243 121L246 129L243 133L247 140L244 141L239 134L234 141L231 139L236 132Z", WHITE)
    k.over(f'<g clip-path="url(#{fid})">{f}</g>', rect(126, 114.6, 86, 8.4, "#f3f1f3", rx=3.4), lab(169, 121, AUTO, 6, "#9a1c3e", 78, family=CONDENSED))
    k.over(seal(28, 131, 8.4, "#b85a6a"), path("M266 122H280V134C280 138 275 140 273 141C271 140 266 138 266 134Z", "none", stroke="#a81c34", sw=1.1), rect(270, 126, 6, 9, "#a81c34", rx=.8))


@drawn(BC, "Copa Mundial 2026 Fronteriza")
def baja_cup_border(k):
    baja(k, "D41-NWK-8", border=True)


# ---------------------------------------------------------------- Guerrero
@drawn("Guerrero", "México 26")
def guerrero_cup(k):
    k.face = "#f0f0f4"
    cols = ("#2fb8c8", "#f08a2a", "#2a5ac8", "#f2c82e", "#e0342e", "#3aa84a", "#7a3aa8", "#e83a8a")
    for y, h in ((0, 33), (117, 33)):                            # slanted blocks of colour, top and bottom
        for i in range(12):
            x = -20 + i * 28
            k.add(poly(((x, y + h), (x + 24, y), (x + 54, y), (x + 30, y + h)), cols[(i * 3 + (y > 0) * 2) % 8]))
            if i % 3 == 1:
                k.add(path("".join(f"M{x + 4 + j * 6} {y + h}L{x + 28 + j * 6} {y}" for j in range(4)), "none", stroke=WHITE, sw=1.4, opacity=.7))
    for y in (33, 111):                                          # the stepped fret edge
        k.add(rect(0, y, 300, 6, "#f0f0f4"), "".join(path(f"M{x} {y + 5}v-3.6h4v2h-2", "none", stroke="#4a4a55", sw=1) for x in range(3, 298, 6)))
    corner(k, "T", 22, 26, 17, "#e0342e")
    k.add(rect(36, 15, 38, 14, "#f0f0f4", rx=2), seal(43, 22, 5, INK), lab(60, 23.6, "GUERRERO", 4.6, INK, 23, weight="800"))
    k.add(lab(151.4, 27.4, "MÉXICO 26", 21, "#17181b", 138, style="italic", weight="900", stroke="#17181b", sw=2.4), lab(150, 26, "MÉXICO 26", 21, k.lin(((0, "#8ad86a"), (1, "#1f7a4a"))), 138, style="italic", weight="900"))
    k.add(qr(255, 9, 20))
    serial(k, "HDX-518-K", 17, 283, 43, 62, 6.4)
    k.over(rect(84, 131, 124, 15, "#f0f0f4", rx=2), lab(146, 138.6, "PLACA CONMEMORATIVA", 9, "#b8842a", 116, weight="900"), lab(146, 144.4, AUTO, 4.4, INK, 74))
    k.over(rect(130, 119, 40, 11, "#f0f0f4", rx=2), ball(138, 124.5, 4), lab(156, 127, "MÉXICO", 5.4, "#1f7a4a", 22, weight="800"))
    k.over(seal(26, 132, 12.4, INK, "#e4e4ea"), circle(273, 131, 12.4, "#e8c04a", stroke="#a8842a", sw=1), circle(273, 131, 9.6, "none", stroke="#a8842a", sw=.8), ball(273, 131, 5, "#a8842a", "#f4dc8a"))
