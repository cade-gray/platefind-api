"""Mexico: the ecological (Vehículo Ecológico) plates for electric and hybrid
cars. Each is its state's own face with the green leaf of the federal plate
norm and a 00A-000 number from the block the norm gives that state."""

from kit import CONDENSED, SERIF, circle, drawn, ellipse, path, poly, rect
from lettering import lab
from mex import INK, LEAF_GREEN, WHITE, auto, corner, ecoleaf, pol, qr, seal, serial
from mex_border import baja_california, coahuila
from mex_new import capital, edomex, nayarit, sonora

ECO = "VEHÍCULO ECOLÓGICO"


def eco(state):
    return drawn(state, "Vehículo Ecológico")


def number(k, chars, x0=16, x1=234, y=43, h=60, s=5.8, fill=INK, leaf=(262, 73, 56), green=LEAF_GREEN, **kw):
    serial(k, chars, x0, x1, y, h, s, fill, **kw)
    k.over(ecoleaf(*leaf, green))


@eco("Aguascalientes")
def aguascalientes(k):
    k.face = "#eceff4"
    blue, sky, navy, pink, sun, lime = "#1f7ac8", "#5ac4e0", "#1f4fa8", "#e0308a", "#f6c62e", "#b8d83a"
    corner(k, "T", 16, 29, 18, pink)
    k.add(lab(150, 21, "Aguascalientes", 14.6, blue, 100, weight="900"), lab(150, 28.4, "Gente de trabajo y soluciones", 5, sky, 80), lab(149, 36.6, ECO, 5.4, "#3a4a5a", 62, weight="700"))
    k.add(path("M206 12H224V26C224 30 218 32 215 33C212 32 206 30 206 26Z", "#e8603a", stroke=blue, sw=1.6), path("M210 16H220V21H210Z", "#7ad0e8"), path("M210 24H220V26C220 28 217 29 215 30C213 29 210 28 210 26Z", "#f2c83a"))
    k.add(path("M240 20l5 3v5l-5 3l-5 -3v-5Z", "#2f8ad0"), lab(240, 27.6, "01", 5, WHITE), qr(260, 11, 20))
    # the folded-paper zigzag, both sides of the slogan
    k.add(poly(((0, 119), (20, 119), (0, 137)), pink), poly(((86, 119), (116, 119), (101, 132)), sun), poly(((30, 137), (44, 119), (74, 119), (88, 137), (74, 137), (59, 126), (44, 137)), sky),
          poly(((0, 137), (16, 130), (32, 137), (46, 150), (0, 150)), navy), poly(((72, 150), (86, 137), (101, 133), (126, 142), (118, 150)), blue), poly(((48, 150), (59, 140), (71, 150)), pink))
    k.add(poly(((184, 119), (214, 119), (199, 134)), pink), poly(((258, 119), (288, 119), (273, 134)), lime), poly(((222, 137), (236, 119), (262, 131), (250, 137), (243, 130), (236, 137)), sky),
          poly(((172, 134), (186, 134), (199, 142), (214, 130), (230, 142), (222, 150), (186, 150)), navy), poly(((246, 150), (262, 134), (274, 142), (300, 124), (300, 150)), blue), poly(((228, 150), (240, 140), (250, 150)), sun))
    k.add(lab(134, 122.6, "el", 5, navy), lab(148, 129, "gigante", 11, navy, 36, weight="800"), lab(133.6, 138, "de", 5, navy), lab(153.6, 138, "México", 11, navy, 32, weight="800"))
    k.add(seal(21, 135, 11, "#3a4a5a", "#eceff4"))
    number(k, "07A-462", 18, 232, leaf=(263, 73, 56), green="#1fc08a")


@eco("Baja California")
def baja_california_eco(k):
    baja_california(k, ECO)
    number(k, "28A-317", 13, 220, 43, 60, 6, "#8a2a22", leaf=(263, 74, 58), green="#3f9a4a")


@eco("Baja California Sur")
def baja_california_sur(k):
    k.face = "#fbf8f1"
    plum, gold = "#6a1f3e", "#e8c04a"
    corner(k, "T", 19, 27, 18)
    k.add(path("M31 9C36 9 37 14 41 17C45 21 47 25 50 32L46 34C43 28 39 26 37 21C34 17 31 14 31 9Z", "none", stroke=gold, sw=1.2), path("M31 9C36 9 37 14 39 16L35 17C32 14 31 12 31 9Z", "#d8602e"))
    k.add(lab(154, 19, "BAJA CALIFORNIA SUR", 11, "#7a2a44", 128, weight="800"), lab(154, 27, "TRANSPORTE ECOLÓGICO", 6, "#4a2a34", 82, weight="700"), qr(259, 10, 21, "#c0305a"))
    k.add(rect(0, 34, 300, 3, plum), rect(0, 141, 300, 9, plum), rect(0, 141, 22, 9, gold), rect(278, 141, 22, 9, gold), rect(22, 141, 20, 9, "#8a3a5e"), rect(258, 141, 20, 9, "#8a3a5e"))
    k.add(seal(26, 128, 10, "#5a5a60"), rect(268, 119, 17, 18, INK, rx=1), path("M271 122H282V128C282 131 278 133 276.5 134C275 133 271 131 271 128Z", gold), path("M274 124H279V128L276.5 131L274 128Z", "#d8402e"))
    k.add(rect(112, 88, 20, 19, INK, rx=1), lab(122, 98.4, "2025", 7.4, WHITE, 16, weight="800"))
    number(k, "36C-425", 15, 222, 42, 59, 5.6, "#2a2a2c", leaf=(265, 74, 58), green="#4aae5a")


@eco("Ciudad de México")
def ciudad_de_mexico(k):
    capital(k, "TRANSPORTE PRIVADO " + ECO)
    number(k, "58G-736", 16, 226, 42, 60, 5.8, "#22183a", leaf=(258, 73, 56), green="#1fb06a")


@eco("Coahuila")
def coahuila_eco(k):
    coahuila(k)
    auto(k, 150, 138.6, 5.6, INK, ECO, 58)
    number(k, "14E-583", 22, 228, 42, 59, 5.8, "#1c1612", leaf=(262, 73, 58))


@eco("Colima")
def colima(k):
    k.face = "#f1efed"
    wine, gold = "#7a1c34", "#c0924a"
    k.add(path("M150 100C120 96 90 60 40 30C60 70 90 104 130 116C100 124 70 136 60 150H100C120 136 134 124 150 120C166 124 180 136 200 150H240C230 136 200 124 170 116C210 104 240 70 260 30C210 60 180 96 150 100Z", "#e6e2e0"))
    corner(k, "T", 24, 24, 16, gold)
    for sx in (1, -1):
        p = path("M0 26C4 22 6 16 14 12C13 18 12 22 8 26C5 28 2 28 0 26ZM8 12C10 9 12 9 14 12L10 14Z", wine) + path("M4 8C6 4 10 4 11 7", "none", stroke=gold, sw=1.4)
        p += path("M22 21H60M66 21H72M34 21L38 17M34 21L38 25M44 21L48 17M44 21L48 25", "none", stroke=gold, sw=1.1) + circle(63, 21, 2.4, "none", stroke=wine, sw=1.1) + path("M72 21L68 17M72 21L68 25", "none", stroke=gold, sw=1.1)
        k.add(f'<g transform="translate(150 0) scale({sx} 1)">{p}</g>')
    k.add(path("M147 8C150 4 153 8 150 13C147 12 146 10 147 8Z", gold), qr(260, 11, 20))
    k.add(seal(26, 129, 11, gold), path("M112 112H130V126C130 131 124 133 121 134C118 133 112 131 112 126ZM117 108H125V112H117Z", "none", stroke=wine, sw=1.6), path("M116 118C118 114 124 114 126 118L123 124H119Z", wine))
    k.add(lab(163, 123, "COLIMA", 12, wine, 48, weight="900"), lab(163, 129.4, "Gobierno del Estado", 5, gold, 48), rect(112, 134.6, 74, 8, wine, rx=4))
    auto(k, 149, 140.8, 5.4, WHITE, ECO, 62)
    k.add(path("M264 118H282V131C282 136 276 138 273 139C270 138 264 136 264 131Z", "none", stroke=gold, sw=1.4), path("M268 126C270 121 276 121 278 126L275 132H271Z", gold))
    number(k, "53H-608", 14, 222, 42, 59, 5.8, leaf=(258, 72, 48), green="#4aa85a")


@eco("Durango")
def durango(k):
    k.face = "#eceaf0"
    corner(k, "T", 21, 22, 15)
    k.add(path("M111 5H122C137 5 137 32 122 32H111C115 24 115 13 111 5ZM119 11V26C127 27 127 10 119 11Z", k.lin(((0, "#f28a2a"), (1, "#d8242e")))).replace("<path ", '<path fill-rule="evenodd" transform="translate(9 0)" ', 1),
          path("M163 12C156 3 140 5 140 19C140 33 157 36 164 27V17H152V22H157V25C152 28 147 25 147 19C147 12 154 10 158 15Z", k.lin(((0, "#8a3a9a"), (.5, "#3a4ac0"), (1, "#2a8ad8")))))
    k.add(circle(179, 18, 10.6, "none", stroke=k.lin(((0, "#1f9ad8"), (1, "#5ac04a"))), sw=6.6), circle(195, 28, 3, "#3aae5a"), circle(191, 33, 1.8, "#2a8ad0"), circle(186, 34, 2.4, "#8ad04a"))
    k.add(qr(262, 8, 19, "#4a5a8a", "#dfe0ec"))
    k.add(lab(153, 118.4, "DURANGO", 14.6, "#3a3a42", 96, weight="600", ls=1))
    # the footer: two scorpion-like fruits with leaves, orange left and lemon right
    for sx, a, b in ((1, "#f07a2a", "#f6b04a"), (-1, "#d8d02e", "#f2e46a")):
        q = path("M0 150V120C10 116 18 122 22 130L30 150Z", "#5aae5a") + path("M8 150C10 138 20 132 30 138L26 150Z", "#c8402e") + path("M40 150C34 128 48 118 70 121C92 124 100 138 92 150Z", a)
        q += path("M50 150C48 134 58 127 72 129C84 131 90 142 84 150Z", b) + path("M58 150C60 140 66 136 74 137M66 150C68 145 72 142 78 143", "none", stroke=WHITE, sw=1.1)
        q += path("M96 128C100 121 112 121 122 126C132 130 136 140 134 150H98C102 142 101 134 96 128Z", "#2a5ab8") + path("M104 126C112 128 120 136 122 150M100 134C108 136 112 142 112 150M114 124L132 134", "none", stroke="#a8d4f0", sw=1) + path("M96 122L104 118L100 126Z", "#2fae7a")
        k.add(q if sx > 0 else f'<g transform="translate(300 0) scale(-1 1)">{q}</g>')
    k.add(rect(100, 127, 106, 8, "#eceaf0", rx=2, opacity=.85))
    auto(k, 153, 133.4, 5.6, "#3a3a42", "TRANSPORTE PRIVADO ECOLÓGICO", 100)
    k.add(seal(28, 120, 11, "#5a6a62", "#e4ece8"), path("M268 114H284V126C284 130 279 132 276 133C273 132 268 130 268 126Z", "none", stroke="#6a7a72", sw=1.4), path("M272 126C272 118 280 118 280 126Z", "#6a7a72"))
    number(k, "82H-549", 16, 226, 41, 58, 5.8, "#2f4a3e", leaf=(268, 65, 55), green="#3aae6a")


@eco("Hidalgo")
def hidalgo(k):
    k.face = "#e6eef5"
    wine, tan = "#5e2244", "#d8a078"
    corner(k, "T", 22, 27, 20, "#d8242e", weight="400")
    k.add(rect(0, 111, 300, 4, "#e0aa78"), rect(0, 115, 300, 35, wine))
    k.add(path("M86 11L92 14H104L110 11L108 20C110 28 106 34 98 35C90 34 86 28 88 20Z", "#4a5058"), path("M91 19L97 21L96 25L91 23ZM105 19L99 21L100 25L105 23Z", "#e6eef5"))
    k.add("".join(path("M0 -3L2.6 -7L0 -12L-2.6 -7Z", "#b83a4a" if a % 90 else "#8a1c3a").replace("<path ", f'<path transform="translate(123 22) rotate({a})" ', 1) for a in range(0, 360, 45)))
    k.add(lab(161, 24, "HIDALGO", 13, "#8a1c3a", 52, family=SERIF, weight="700"), lab(161, 29.4, "PRIMERO EL PUEBLO", 4.4, tan, 52, weight="700"), rect(196, 13, .8, 18, "#8a1c3a"))
    for x, y, s in ((212, 22, 1), (272, 131, 1.1)):
        k.add(f'<g transform="translate({x} {y}) scale({s})">' + path("M-8 -8L-4 -5H4L8 -8L6 4C4 8 2 9 0 9C-2 9 -4 8 -6 4Z", "#d8904a") + path("M-6 -4H6L4 3H-4Z", "#3a4a6a") + path("M-8 -8L-4 -5L-6 0ZM8 -8L4 -5L6 0Z", "#7ab8d8") + "</g>")
    k.add(qr(259, 11, 21), seal(23, 133, 10.6, "#d8bccc"), lab(151, 134, "HIDALGO", 18, tan, 114, weight="800"))
    auto(k, 149, 142.6, 6.4, WHITE, ECO, 78, weight="600")
    number(k, "74M-386", 20, 228, 44, 56, 5.6, "#1a2440", leaf=(261, 71, 54), green="#2fae5a")


@eco("Jalisco")
def jalisco(k):
    k.face = "#eeebea"
    sky, orange, brown = "#6ac4e4", "#f0905a", "#7a5a38"
    corner(k, "T", 24, 24, 15, "#4a4038")
    k.add(rect(102, 7, 30, 29, sky), rect(102, 32, 30, 4, orange), path("M106 32V24H128V32ZM110 24C110 17 124 17 124 24ZM114 17H120V13H114ZM116 13L117 8L118 13Z", "#8a6a48"), path("M109 32V28A2 2 0 0 1 113 28V32ZM115 32V27A2 2 0 0 1 119 27V32ZM121 32V28A2 2 0 0 1 125 28V32Z", "#eeebea"))
    k.add(circle(150, 13, 4.6, "#8a6a48"), path("M150 17V30M142 28C139 24 141 18 145 18C147 20 146 25 144 28ZM158 28C161 24 159 18 155 18C153 20 154 25 156 28Z", "#8a6a48", stroke="#8a6a48", sw=1.4), path("M141 30C144 37 156 37 159 30", "none", stroke=orange, sw=3.4))
    k.add(rect(168, 7, 30, 29, sky), path("M168 7L176 34H168ZM170 8L180 36H176ZM183 8L176 36H188ZM198 8L186 36H198Z", orange), path("M171 7L182 36M184 7L178 36M197 7L184 36", "none", stroke="#8a6a48", sw=2.4))
    k.add(qr(261, 9, 20, "#4a3a2a"))
    k.add(seal(25, 130, 9.6, "#4a4a4e"), lab(150, 128.6, "JALISCO", 18, "#77777c", 88, weight="800"), rect(107, 132.6, 86, 8.4, orange, rx=2))
    auto(k, 150, 138.8, 5.4, WHITE, ECO, 54)
    k.add(lab(239, 130.6, "MÉXICO", 5, "#4a4a4e", 19), path("M268 122C266 126 267 130 269 131V136H281V131C283 130 284 126 282 122L278 126L275 118L272 126Z", "#8a8a90"), rect(270, 137, 10, 4, "#8a8a90"))
    number(k, "71N-408", 12, 225, 43, 58, 5.8, "#6e4f2a", leaf=(265, 71, 58), green="#4ac45a", edge="#2f2416", edge_w=.7)


@eco("Estado de México")
def estado_de_mexico(k):
    edomex(k, "TRANSPORTE PRIVADO " + ECO)
    k.add(path("M196 26L222 40L240 22L236 50L266 40L240 72L252 96L214 84L198 100L204 70Z", "#e2e1e2", opacity=.8))
    number(k, "83J-265", 14, 216, 42, 58, 5.8, "#1c1614", leaf=(259, 71, 56), green="#1f9a6a")


@eco("Michoacán")
def michoacan(k):
    k.face = "#f5f3f5"
    wine = "#7a1f46"
    k.add(rect(0, 0, 300, 46, k.lin(((0, "#8a2a52"), (1, wine)))), circle(31, 25, 11, WHITE), lab(31, 31, "T", 16, wine))
    k.add(path("M121 12H137V28C137 33 132 36 129 37C126 36 121 33 121 28Z", "none", stroke="#c89ab0", sw=1.4), path("M124 16H134V21H124ZM125 25H133M126 29H132", "#c89ab0", stroke="#c89ab0", sw=1))
    k.add(lab(151, 20, "Gobierno", 6, "#e8c8d6", 20), lab(158, 27, "de Michoacán", 6, "#e8c8d6", 34), qr(256, 10, 22, "#5a2038", "#f0e4ea"), lab(267, 38.6, "MÉXICO", 4.6, WHITE, 18))
    k.add(rect(107, 41, 86, 9, "#2f9a5a", rx=4.5))
    auto(k, 150, 47.6, 5, WHITE, "TRANSPORTE ECOLÓGICO AUTOMÓVIL", 76)
    k.add(seal(31, 134, 11, "#b8b4ba"), lab(152, 137, "Michoacán", 19, wine, 96, weight="700"), lab(153, 143.6, "EL ALMA DE MÉXICO", 4.4, "#5a4a52", 48))
    k.add(path("M266 122H282V134C282 139 277 141 274 142C271 141 266 139 266 134Z", "none", stroke="#8a90b8", sw=1.4), path("M269 126H279V130H269ZM270 134H278", "#8a90b8", stroke="#8a90b8", sw=1))
    number(k, "14R-275", 14, 220, 55, 60, 6, "#1c1a20", leaf=(260, 85, 57), green="#2a9a6a")


@eco("Nayarit")
def nayarit_eco(k):
    nayarit(k, ECO)
    number(k, "08S-362", 15, 224, 42, 59, 6, "#2f6a2a", leaf=(261, 72, 54), green="#3f9a5a")


@eco("Nuevo León")
def nuevo_leon(k):
    k.face = "#eceef0"
    corner(k, "T", 27, 18, 13)
    k.add(path("M137 4H163V24C163 30 155 34 150 35.5C145 34 137 30 137 24Z", "#a4a83e", stroke="#7a7e2a", sw=1.2), path("M144 10C152 6 160 12 156 19C153 24 148 22 149 18M146 28L151 22L156 28", "none", stroke="#f4ecd4", sw=2.2, cap="round"))
    k.add(qr(261, 8, 20), seal(27, 125, 13, "#3a3d42"), lab(60, 130, "19", 8, INK, 11), lab(127, 129, "NUEVO", 15, "#1f3058", 64, weight="700"), lab(187, 129, "LEÓN", 15, "#a4a83e", 50, weight="700"))
    auto(k, 150, 139, 5.6, "#26292e", ECO, 66)
    k.add(lab(241, 130, "MÉXICO", 5, INK, 19), path("M266 116L274 114L282 116V128C282 133 277 136 274 137C271 136 266 133 266 128Z", "none", stroke="#3a5a78", sw=1.4), path("M270 121H278V128L274 132L270 128Z", "#3a5a78"))
    number(k, "31S-758", 13, 225, 42, 58, 5.8, "#1a1c20", leaf=(262, 71, 56), green="#5acb94")


@eco("Puebla")
def puebla(k):
    k.face = "#f8f2f8"
    wine = "#8a1f56"
    k.add(path("M0 24C40 18 60 34 100 30C160 24 200 40 240 30C264 24 280 30 300 26V44C270 50 250 40 220 44C170 50 140 40 90 46C50 50 30 40 0 46Z", "#eedcee"))
    corner(k, "T", 24, 26, 15, wine)
    k.add(path("M103 11H120V28C120 34 114 37 111.5 38C109 37 103 34 103 28Z", "none", stroke="#8a5a78", sw=1.6), path("M107 15H116V20H107ZM108 25H115M109 30H114", "#8a5a78", stroke="#8a5a78", sw=1.2))
    k.add(lab(165, 24, "PUEBLA", 17, wine, 80, weight="900"), lab(166, 32, "Gobierno del Estado", 6.6, "#8a5a78", 80), qr(262, 10, 19, "#8a4a6a", "#f0dcec"))
    k.add(rect(0, 112, 300, 38, wine), rect(0, 111, 300, 3, "#e0a868"), path("M62 118C68 118 68 108 78 108H224C234 108 234 118 240 118V140H62Z", wine))
    k.add(lab(108, 128, "Pensar", 15.6, WHITE, 62, weight="800"), lab(150.6, 124.6, "en", 11, "#f0c088", 16, family=SERIF, style="italic"), lab(195, 128, "Grande", 15.6, WHITE, 68, weight="800"))
    auto(k, 154, 141.6, 5.6, WHITE, "TRANSPORTE PRIVADO", 72)
    k.add(seal(27, 131, 11, "#d8a8c4"), rect(269, 122, 13, 18, "none", rx=1, stroke="#d8a8c4", sw=1.4), rect(272.6, 126, 6, 8, "#d8a8c4"))
    k.over(lab(261, 109, ECO, 4.4, "#5a3a4e", 48))
    number(k, "36U-871", 16, 226, 43, 57, 5.6, "#4a2038", leaf=(261, 74, 54), green="#6a5a58")


@eco("Querétaro")
def queretaro(k):
    k.face = "#d8d6ee"
    navy, sky = "#1f5a9e", "#4ab4e8"
    k.add(path("M0 0H300V11H116L72 37H0Z", navy), path("M116 11H300V13H113Z", sky), path("M110 13H113L72 37H68Z", sky))
    k.add("".join(circle(x + (2 if y == 23 else 0), y, 1.1, "#3a7ac8") for y in (18, 23, 28, 33) for x in range(122 - (y - 18), 236, 8)), "".join(circle(x, y, 1.1, "#3a7ac8") for y in (114, 118, 122) for x in range(10, 72, 6)))
    corner(k, "T", 18, 26, 16, sky, weight="400")
    k.add(qr(256, 10, 21, "#1f4a7a", "#dfe4f4"))
    k.add(path("M0 150V146L32 132H188L206 111H300V150Z", navy), path("M32 132H190L188 134H28Z", sky))
    k.add(lab(134, 130, "QUERÉTARO", 20, "#2f9ae0", 112, family=CONDENSED, weight="800", stroke="#d8d6ee", sw=1.2))
    auto(k, 145, 141.6, 6, WHITE, ECO, 76, weight="600")
    k.add(seal(18, 134, 9, navy, "#d8d6ee"), path("M272 119H286V129C286 134 281 136 279 137C277 136 272 134 272 129Z", "none", stroke="#8ab8e0", sw=1.3), path("M275 126L279 121L283 126V131H275Z", "#8ab8e0"))
    number(k, "12V-694", 13, 224, 42, 59, 6, "#12325a", leaf=(262, 71, 57), green="#1f9a5a")


@eco("Sonora")
def sonora_eco(k):
    sonora(k, "AUTOMÓVIL ECOLÓGICO")
    number(k, "35W-208", 14, 228, 43, 57, 6, "#15161c", leaf=(263, 73, 56), green="#1f8a4a")


@eco("Tlaxcala")
def tlaxcala(k):
    k.face = "#f0ecee"
    red, plum = "#c41f34", "#7a2f8a"
    k.add(rect(6, 5, 288, 140, "none", rx=11, stroke="#7a3a44", sw=1.2))
    corner(k, "T", 26, 28, 18, "#5a5050")
    k.add("".join(ellipse(*pol(6.4, a, 101, 19), 2.6, 5.6, "none", rotate=a).replace("<ellipse ", f'<ellipse stroke="{c}" stroke-width="1.3" ') for a, c in zip(range(0, 360, 45), ("#e0a05a", "#d8804a") * 4)), path("M91 29C88 26 88 24 90 22C92 24 93 27 91 29ZM111 29C114 26 114 24 112 22C110 24 109 27 111 29Z", "#5a9a6a"))
    k.add(lab(152, 23, "TLAXCALA", 11.6, "#5a2f6a", 66, weight="800"), lab(152, 30, "UNA NUEVA HISTORIA", 4.6, "#c07a4a", 56))
    k.add(path("M191 9H213V25C213 31 206 34 202 35.5C198 34 191 31 191 25Z", "#f4efe4", stroke="#8a7a4a", sw=1.4), path("M195 13H209V25C209 28 205 30 202 31C199 30 195 28 195 25Z", "#d8301e"), path("M199 28V19H205V28Z", "#f2c84a"))
    k.add(qr(258, 10, 21, "#4a3a34"))
    cid = k.id("foot")
    k.defs.append(f'<clipPath id="{cid}"><rect x="6" y="100" width="288" height="45" rx="11"/></clipPath>')
    k.add(f'<g clip-path="url(#{cid})">' + path("M0 111H62C74 111 74 103 86 103H222C234 103 234 111 246 111H300V150H0Z", red)
          + path("M62 111C74 111 74 103 86 103H222C230 103 232 107 236 109C200 122 130 116 60 146L20 150C40 138 52 124 62 111Z", plum) + "</g>")
    k.add(lab(152, 131, "TLAXCALA", 14.6, WHITE, 90, weight="800"), lab(248, 124, "29", 13, "#f4d8d8", 18, weight="800"))
    auto(k, 152, 141, 6, WHITE, "TRANSPORTE PRIVADO " + ECO, 146)
    k.add(seal(24, 128, 9, "#f0b0b0"), path("M271 119H285V129C285 134 280 136 278 137C276 136 271 134 271 129Z", "none", stroke="#f0c8c8", sw=1.4), rect(275, 123, 6, 8, "#f0c8c8"))
    number(k, "39Y-524", 21, 226, 42, 57, 5.6, "#241c18", leaf=(264, 71, 57), green="#2a9a2f")


@eco("Zacatecas")
def zacatecas(k):
    k.face = "#f2efe6"
    red, wine = "#d8322a", "#8a1c3a"
    corner(k, "T", 20, 26, 16)
    k.add(lab(150, 24, "ZACATECAS", 18, k.lin(((0, "#5a2438"), (1, "#b8322e")), 0, 0, 1, 0), 132, weight="800"), rect(84, 35, 132, 2, "#c0483a"))
    auto(k, 150, 32.4, 6.4, "#6a4a44", "TRANSPORTE PRIVADO ECOLÓGICO", 130)
    k.add(qr(260, 9, 20))
    # the city's hill, La Bufa, with the cross on its shoulder
    k.add(path("M0 132C40 128 62 122 80 112L92 106L101 111L112 105L124 112L136 106L148 104L168 114C196 126 250 128 300 126V150H0Z", red),
          path("M92 106L101 111L112 105L118 109L108 116L98 114L88 118ZM136 106L148 104L158 109L146 114L134 112Z", "#f0705a"),
          path("M0 138C60 134 110 140 160 134C210 128 260 134 300 132V150H0Z", "#b8242a"), path("M118 118V108M114.5 111H121.5", "none", stroke="#5a1a1a", sw=1.3))
    k.add(seal(24, 133, 10.6, WHITE), path("M266 122H284V134C284 138 278 141 275 142C272 141 266 138 266 134Z", "none", stroke=WHITE, sw=1.4), path("M270 126H280V133L275 137L270 133Z", WHITE))
    number(k, "82Z-417", 15, 226, 43, 58, 5.8, "#3a1c12", leaf=(264, 72, 57), green="#1f7a44")
