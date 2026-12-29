"""Mexico: the border-zone (fronteriza) plates that five northern states put on
foreign cars imported for use only in the border strip. The number runs
A00-AAA-0 with letters from the state's own border series (NOM-001-SCT-2-2016)."""

from kit import circle, drawn, path, rect
from lettering import lab
from mex import BORDER, INK, WHITE, auto, corner, pol, qr, seal, serial
from mex_new import chihuahua


def baja_california(k, vehicle=BORDER):
    """Shared with the ecological plate: crimson bands with the state's marks."""
    red, dk = "#c41f3e", "#a8163a"
    k.face = "#fbf6f6"
    k.add(rect(0, 0, 300, 33, red), "".join(rect(x, 0, 28, 33, c, opacity=.5) for x, c in ((34, "#e0708a"), (62, "#d84a6a"), (250, "#d84a6a"))), rect(0, 30, 300, 3, "#e89aa8"))
    k.add(circle(20, 18, 11, "#f0c8d0"), rect(0, 116, 300, 34, dk), rect(0, 114, 300, 2, "#e8b06a"))
    corner(k, "T", 20, 23.4, 15, dk)
    k.add(path("M103 10H117V21C117 25 113 27 110 28C107 27 103 25 103 21Z", "none", stroke="#f8e4e8", sw=1.4), path("M106 14H114M106 18H114M108 22H112", "none", stroke="#f8e4e8", sw=1.2))
    k.add(lab(136, 17, "BAJA", 8.4, "#f8e4e8", 28, weight="800"), lab(140, 24, "CALIFORNIA", 6, "#f8e4e8", 36, weight="700"), rect(167, 9, .8, 18, "#f8e4e8"))
    k.add(lab(189, 14.6, "Con el", 5, "#f8e4e8", 14), lab(198, 21.6, "corazón", 9.6, "#f8e4e8", 34, weight="800"), lab(202, 27, "por delante", 5, "#f8e4e8", 26))
    k.add(qr(262, 8, 20, "#8a2a3a", "#f0d0d4"))
    k.add("".join(path(f"M{x} {y}c-5 -7 -14 -2 -8 5l8 8l8 -8c6 -7 -3 -12 -8 -5Z", "#f3e2e4") for x in range(40, 300, 44) for y in (50, 88)))
    k.add(seal(28, 133, 11, "#e8a0b0"), lab(152, 133, "02 Baja California México", 11.4, WHITE, 152, weight="800"), rect(258, 112, 24, 19, "#d8b8c4", stroke="#8a4a5a", sw=.8), rect(265, 116, 10, 10, "#8a4a5a", rx=1))
    auto(k, 152, 142, 5.4, WHITE, vehicle, 132 if vehicle == BORDER else 84)


@drawn("Baja California", "Fronteriza")
def baja_california_border(k):
    baja_california(k)
    serial(k, "B74-NXT-5", 14, 286, 43, 62, 6.2, "#2f1218")


@drawn("Baja California Sur", "Fronteriza")
def baja_california_sur(k):
    plum, gold = "#6a1f3e", "#e8c88a"
    k.face = "#f3f4f6"
    k.add(rect(0, 0, 300, 35, plum), rect(0, 0, 40, 35, gold), rect(40, 0, 18, 35, "#a8507a"), rect(58, 0, 20, 35, "#4a1430"), rect(242, 0, 28, 35, "#8a3a5e"), rect(270, 0, 30, 35, gold), rect(0, 35, 300, 2, gold), rect(0, 141, 300, 9, plum))
    corner(k, "T", 18, 25, 17, "#4a1430")
    k.add(path("M30 9C36 9 36 14 40 17C44 21 46 25 49 32L45 34C42 28 38 26 36 21C33 17 30 14 30 9Z", WHITE), lab(59, 25, "FRONT", 4.8, WHITE, 18, weight="800"))
    k.add(lab(153, 20, "BAJA CALIFORNIA SUR", 11.6, "#f6e8d0", 130, weight="800"), qr(255, 10, 21, "#7a3a5a", "#ecc8cc"))
    auto(k, 153, 28.4, 6, "#f6e8d0", w=112, weight="600")
    k.add(seal(25, 127, 10, "#5a5a60"), rect(79, 118, 19, 18, INK, rx=1), lab(88.5, 129.6, "2024", 7, WHITE, 15, weight="800"))
    k.add(rect(266, 117, 18, 19, "#f2c83a", rx=2), path("M269 120H281V128C281 131 277 133 275 134C273 133 269 131 269 128Z", "#d8402e"), path("M272 123H278V128L275 131L272 128Z", WHITE))
    serial(k, "628-PNT-4", 14, 286, 43, 62, 6.2, "#26282c")


@drawn("Chihuahua", "Fronteriza")
def chihuahua_border(k):
    chihuahua(k)
    k.over(path("M74 116H229L227 127H72Z", "#3a2f9a"))
    k.over(lab(150, 124.4, "FRONTERIZO PRIVADO AUTOMÓVIL", 6.8, WHITE, 126, weight="600"))
    serial(k, "B46-SDK-7", 15, 285, 43, 61, 6, "#e0307a")


def coahuila(k):
    """Shared by the border and ecological plates: the grey diamond weave, the
    ringed C and the PA' DELANTE arrow with its coloured chevrons."""
    k.face = "#f3f4f4"
    k.add(path("".join(f"M{x + (y // 6 % 2) * 4} {y}l2 2.4l-2 2.4l-2 -2.4Z" for y in range(8, 146, 6) for x in range(8, 296, 8)), "#dfe3e3"))
    k.add(rect(6, 6, 288, 138, "none", rx=11, stroke=INK, sw=1.4))
    corner(k, "T", 27, 25, 17, "#d8242e")
    k.add(path("M110 9C97 4 86 10 86 19C86 28 97 34 110 28L108 22C101 26 95 24 95 19C95 13 101 12 108 15Z", INK))
    for i, c in enumerate(("#d8242e", "#f0a02e", "#3aa84a", "#2a8ad0", "#f0a02e", "#d8242e")):
        k.add(path("M-1.4 -1.6L1.4 0L-1.4 1.6Z", c).replace("<path ", f'<path transform="translate({pol(9.4, 200 + i * 28, 100, 19)[0]} {pol(9.4, 200 + i * 28, 100, 19)[1]})" ', 1))
    k.add(lab(163, 27, "OAHUILA", 20, INK, 103, weight="900"), qr(254, 10, 21))
    k.add(path("M106 110H184L193 117.5L184 125H106L112 117.5Z", INK), lab(149, 121.4, "PA' DELANTE", 9, WHITE, 66, weight="700"))
    for sx in (1, -1):
        for i, c in enumerate(("#3aa84a", "#d8242e", "#f0a02e") if sx < 0 else ("#2a8ad0", "#f0a02e", "#3aa84a")):
            x = 196 + i * 5 if sx > 0 else 150 - (47 + i * 7)
            k.add(path(f"M{x - 3} 112H{x}L{x + 5} 117.5L{x} 123H{x - 3}L{x + 2} 117.5Z", c))
        for j, c in enumerate(("#3aa84a", WHITE, "#d8242e", "#2a8ad0")):
            k.add(rect(68 if sx < 0 else 215, 113 + j * 2.6, 17, 1.8, c))
        cx = 150 + sx * 93
        k.add(circle(cx, 117.5, 10, "#f3f4f4", stroke=INK, sw=1), circle(cx, 117.5, 8, "none", stroke=INK, sw=1.6), circle(cx, 117.5, 3, "#f0a02e"), "".join(path(f"M{pol(3.4, a, cx, 117.5)[0]} {pol(3.4, a, cx, 117.5)[1]}L{pol(6, a, cx, 117.5)[0]} {pol(6, a, cx, 117.5)[1]}", "none", stroke="#f0a02e", sw=1.4) for a in range(0, 360, 45)))
    k.add(seal(23, 129, 8.6, INK), rect(266, 119, 18, 18, "#d8b03a", rx=3), rect(269, 122, 12, 11, "#4a9a5a", rx=1), path("M269 128H281V133H269Z", "#a86a3a"))


@drawn("Coahuila", "Fronteriza")
def coahuila_border(k):
    coahuila(k)
    auto(k, 150, 138.6, 5.6, INK, BORDER, 120)
    serial(k, "A27-RAC-6", 16, 284, 42, 60, 7, "#f5a21c")


@drawn("Tamaulipas", "Fronteriza")
def tamaulipas_border(k):
    k.face = "#eeeef4"
    red = "#b8241e"
    k.add(path("M0 112H300V150H0Z", red), path("M0 112H60C78 116 86 128 92 146C70 132 54 146 40 150H0Z", "#ecd2a4"), path("M60 112C80 114 90 128 92 146C82 128 66 124 50 112Z", WHITE), path("M170 150C210 142 240 128 262 112H300V150Z", "#9a1a18", opacity=.6))
    corner(k, "T", 14, 30, 13, INK, weight="400")
    k.add(lab(149, 23, "Tamaulipas", 19.5, "#d0281e", 118, weight="900"), lab(151, 30.4, "MÉXICO", 6.4, INK, 28, weight="800"), qr(261, 9, 20))
    k.add(lab(163, 130.4, "TRANSPORTE PRIVADO FRONTERIZO", 6, WHITE, 130, weight="500"), lab(133, 141, "AUTOMÓVIL", 10, WHITE, 70, weight="800"))
    k.add(seal(21, 131, 9, "#fff4dc"), rect(272, 121, 16, 18, "none", stroke="#f0b0a8", sw=1.4), rect(276, 125, 8, 9, "#f0b0a8"))
    serial(k, "B35-TKM-6", 11, 287, 40, 61, 6.4, "#b8241c")
