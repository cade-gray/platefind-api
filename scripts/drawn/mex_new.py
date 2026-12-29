"""Mexico: the newer standard plates of Mexico City, Nayarit, Sonora and
Veracruz, whose older design already has a row. Each state's face is a function
so that mex_eco and mex_border can put the ecological or border number on it;
Chihuahua's and Estado de México's faces are here only for that."""

import random

from kit import SCRIPT, circle, drawn, ellipse, g, path, rect
from lettering import lab
from mex import AUTO, INK, MAROON, WHITE, auto, corner, pol, qr, sct, seal, serial

CDMX, NAY, SON = "Ciudad de México", "Nayarit", "Sonora"


# ------------------------------------------------------------- Mexico City
def meadow(x0, x1, y0, y1, seed=11):
    """The strip of small flowers, leaves and birds down the left side."""
    rnd = random.Random(seed)
    cols = ("#e88ab0", "#8a6ac8", "#f0b83a", "#e8703a", "#4a9ad0", "#5aae5a")
    o, row, y = "", 0, y0 + 5
    while y < y1 - 3:
        x, col = x0 + 5 + (5 if row % 2 else 0), 0
        while x < x1 - 2:
            c, a, kind = rnd.choice(cols), rnd.randint(-50, 50), (row * 2 + col * 3 + rnd.randint(0, 1)) % 5
            px, py = round(x, 1), round(y, 1)
            if kind < 2:
                o += "".join(circle(*pol(2.5, b, px, py), 1.7, c) for b in range(0, 360, 72)) + circle(px, py, 1.3, "#fbe9a0")
            elif kind == 2:
                o += g(path("M0 5C-4 1 -3 -4 0 -6C3 -4 4 1 0 5Z", "#5aae5a") + path("M0 5V-4", "none", stroke="#d8f0d0", sw=.6), px, py, rotate=a)
            elif kind == 3:
                o += g(path("M-6 1C-3 -2 0 -2 2 -1C3 -4 6 -4 6 -2L8 -1L6 0C5 4 0 5 -3 3L-7 5ZM-2 0L-5 -5L2 -2Z", c), px, py, .9, rotate=a / 2)
            else:
                o += g(path("M0 5V-5M0 2C-4 1 -5 -2 -5 -4M0 0C4 -1 5 -4 5 -6", "none", stroke="#5aae5a", sw=1.3, cap="round"), px, py, rotate=a)
            x, col = x + 10, col + 1
        y, row = y + 8.6, row + 1
    return o


def capital(k, vehicle=AUTO):
    k.face = "#e9ecee"
    k.add(meadow(8, 50, 8, 142))
    k.add(rect(6, 6, 48, 138, k.lin(((0, "#e9ecee", 0), (.7, "#e9ecee", 0), (1, "#e9ecee", 1)), 0, 0, 1, 0)))
    corner(k, "T", 34, 34, 22)
    k.add(path("M95 14H108V24C108 28 103 30 101.5 31C100 30 95 28 95 24Z", MAROON), rect(98.5, 18, 6, 8, "#e9ecee", rx=1))
    k.add(path("M120 13C114 17 114 28 120 31C126 28 126 17 120 13Z", "#5aae5a"), circle(120, 24, 4, "#e8703a"), circle(120, 18, 2.6, "#e88ab0"))
    k.add(lab(159, 21.5, "CIUDAD DE MÉXICO", 5.8, MAROON, 50, weight="800"), lab(159, 27, "CAPITAL DE LA TRANSFORMACIÓN", 3.4, "#b08a4a", 50))
    k.add(qr(209, 9, 22, "#3a3d42", "#dfe3e6"), sct(273, 16, 5))
    k.add(seal(29, 133, 11, "#7a6a4a", "#e9ecee"))
    k.add(path("M268 140C267 130 272 126 270 120H284C282 126 287 130 286 140ZM271 118C271 112 283 112 283 118Z", "#a8864a"),
          path("M274 124H280M273 130H281M272 136H282", "none", stroke="#e9ecee", sw=1.2))
    k.add(lab(156, 134.5, "09 CIUDAD DE MÉXICO", 11.6, "#b8322e", 154, weight="700"))
    auto(k, 152, 143, 6.6, "#b8322e", vehicle, 148, weight="600")


@drawn(CDMX, "Ciudad de México 2025")
def cdmx_2025(k):
    capital(k)
    serial(k, "F48-BKT", 52, 262, 46, 60, 6)


# ------------------------------------------------------------------ Sonora
def sonora(k, vehicle="AUTOMÓVIL"):
    k.face = k.lin(((0, "#f6dcea"), (.55, "#e6dcf4"), (1, "#f4f2fb")))
    plum, dk = "#6a2a56", "#44183e"
    k.add(path("M0 122C24 112 60 118 92 114C104 108 112 118 130 116C160 112 184 118 206 116C240 110 270 114 300 106V150H0Z", "#fbf4f4"),
          path("M0 118C20 110 34 114 40 112M88 116L100 110L108 116C130 118 150 112 172 116M250 112C268 104 284 108 300 102", "none", stroke="#8a5a80", sw=.8))
    k.add(circle(215, 116, 9.5, "#f08a2a"), rect(200, 117, 30, 10, "#fbf4f4"))
    k.add(path("M30 150C32 130 38 112 46 110L72 109C82 116 84 128 92 132L106 144L112 150Z", plum),
          path("M46 110L72 109L76 118L66 126L56 116L48 128Z", "#a8486a"),
          path("M56 116L54 146M66 126L70 148M76 118L84 140", "none", stroke=dk, sw=2))
    k.add(path("M118 150C124 138 132 136 140 142C150 130 160 140 168 150Z", dk))
    for x, h in ((131, 32), (142, 22), (155, 25)):
        k.add(path(f"M{x} 146V{146 - h}M{x} {146 - h * .45:.1f}H{x - 5}V{146 - h * .75:.1f}M{x} {146 - h * .35:.1f}H{x + 5}V{146 - h * .7:.1f}",
                   "none", stroke=dk, sw=2.8, cap="round", join="round"))
    k.add(path("M168 150C186 124 206 118 230 117C262 118 286 126 300 134V150Z", "#f0b48a"))
    for i in range(7):
        k.add(path(f"M{212 + i * 3} 117.6C{200 + i * 9} 126 {182 + i * 16} 138 {170 + i * 19} 150H{180 + i * 19}C{190 + i * 16} 138 {204 + i * 9} 126 {213.4 + i * 3} 117.6Z", plum))
    corner(k, "T", 21, 29, 17)
    k.add(rect(81, 13, 16, 18, "#4a4a55"), g(seal(0, 0, 6.4, WHITE), 89, 22))
    k.add(lab(150, 25, "SONORA", 19, k.lin(((0, "#8a2a6a"), (.55, "#d6366a"), (1, "#f0862a")), 0, 0, 1, 0), 92, weight="900"))
    if vehicle == "AUTOMÓVIL":
        k.add(lab(150, 30.6, "TRANSPORTE PRIVADO", 5, INK, 78, weight="600"))
    k.add( path("M121 35L125 32.2H177L181 35L177 37.8H125Z", INK), lab(151, 36.6, vehicle, 4.2, WHITE, 34 if vehicle == "AUTOMÓVIL" else 48))
    k.add(qr(260, 12, 20), seal(27, 128, 10.6, WHITE, plum), rect(235, 114, 15, 18, WHITE, stroke=INK, sw=.8), path("M238 118H247V126L242.5 129L238 126Z", INK))


@drawn(SON, "Sonora 2025")
def sonora_2025(k):
    sonora(k)
    serial(k, "VTX-618-C", 15, 285, 43, 59, 5.8)


# --------------------------------------------------------------- Chihuahua
def chihuahua(k):
    k.face = k.lin(((0, "#f3f4f6"), (1, "#eef1ea")))
    k.add(path("M6 14C6 9 9 6 14 6H48V32H6Z", k.lin(((0, "#e0408a"), (1, "#2a4fb8")), 1, 0, 0, 1)))
    corner(k, "T", 20, 26, 17, WHITE)
    k.add(lab(150, 25, "CHIHUAHUA", 21, "#1f4a86", 156, weight="900"), path("M58 29H149L147 34H58Z", "#d6407a"), path("M152 29H243V34H150Z", "#2f52b8"))
    k.add(qr(261, 9, 20, "#4a5a7a", "#dfe4ec"))
    k.add(seal(28, 126, 14, "#4a4f58"), path("M74 116H229L227 127H72Z", "#2a48a8"))
    auto(k, 150, 124.4, 6.8, WHITE, w=126, weight="600")
    k.add(path("M262 113C268 115 272 114 274 112C276 114 280 115 286 113V128C286 134 278 138 274 140C270 138 262 134 262 128Z", "#b83a4a", stroke="#6a2a3a", sw=1),
          path("M266 118H282V127C282 131 277 134 274 135.5C271 134 266 131 266 127Z", "#6aaac8"),
          path("M266 127L271 121L275 126L279 120L282 126C281 131 277 134 274 135.5C271 134 267 131 266 127Z", "#4a6a4a"))


# --------------------------------------------------------- Estado de México
def edomex(k, vehicle=AUTO, foot="#a3142e", gold="#e0a078"):
    k.face = "#f8f7f8"
    corner(k, "T", 27, 26, 15)
    k.add(path("M118 10L128 14L132 8L133 18L126 28C122 26 119 20 118 10ZM126 28L121 31L128 30ZM133 12L139 11L134 15Z", "#d81e3a"),
          path("M112 13L117 15M112 19L118 19M115 25L120 24", "none", stroke="#f0a03a", sw=1.6, cap="round"))
    k.add(lab(163, 17, "ESTADO DE", 6.4, "#3a3a40", 37, weight="800"), lab(157, 27, "MÉXICO", 11, "#d81e3a", 48, weight="900"),
          lab(152, 35, "¡El poder de servir!", 6.6, "#3a3a40", 54, style="italic", weight="800"))
    k.add(path("M184 20L188 18M184 24H189", "none", stroke="#f0a03a", sw=1.6, cap="round"), qr(261, 10, 20))
    k.add(rect(0, 104, 300, 46, foot))
    for sx in (1, -1):
        for i in range(8):
            x = 150 + sx * (16 + i * 11.6)
            for sy in (1, -1):
                k.add(path(f"M{x:.1f} 118C{x + sx * 2:.1f} {118 - 7 * sy} {x + sx * 8:.1f} {118 - 7 * sy} {x + sx * 9:.1f} {118 - 6 * sy}"
                           f"C{x + sx * 8:.1f} {118 - sy} {x + sx * 4:.1f} {118 + sy} {x:.1f} 118Z", gold))
        k.add(circle(150 + sx * 62, 118, 2, WHITE))
    k.add("".join(ellipse(*pol(6.4, a, 150, 118), 3, 5.6, WHITE, rotate=a) for a in range(0, 360, 90)),
          "".join(ellipse(*pol(5, a, 150, 118), 1.4, 4, gold, rotate=a) for a in range(45, 360, 90)), circle(150, 118, 2.4, foot))
    k.add(seal(25, 118, 10.6, "#fbd8d8"))
    auto(k, 150, 139.6, 8, WHITE, vehicle, 128 if vehicle == AUTO else 154, weight="500")
    k.add(path("M266 109H282V121C282 126 277 128 274 129C271 128 266 126 266 121Z", WHITE), path("M269 113H279V116H269ZM271 119L274 116.5L277 119V123H271Z", foot),
          lab(274, 135, "ESTADO DE", 3.6, WHITE, 16), lab(274, 139.6, "MÉXICO", 4.4, WHITE, 16))


# ----------------------------------------------------------------- Nayarit
NAY_INK = "#17694a"


def felt_flower(x, y, c, r=5):
    return "".join(ellipse(*pol(r * .6, a, x, y), r * .3, r * .55, c, rotate=a) for a in range(0, 360, 45)) + circle(x, y, r * .3, "#f7e08a")


def nayarit(k, vehicle=AUTO):
    k.face = "#eceae8"
    teal = "#1fa583"
    k.add(rect(0, 0, 300, 15, teal),
          "".join(path(f"M{x} 0L{x + 9} 15L{x + 18} 0M{x + 5} 0L{x + 9} 7L{x + 13} 0", "none", stroke="#7fd0b8", sw=.8) for x in range(0, 300, 18)))
    k.add(rect(0, 15, 300, 9, "#cfc6da"), "".join(rect(x, 17, 1.6, 5, "#a89ac0") for x in range(2, 300, 5)))
    corner(k, "T", 17, 24, 14, "#1f5a48", weight="400")
    k.add(rect(100, 9, 100, 28, "#eceae8", rx=8))
    k.add(path("M106 13H126V28C126 33 119 35 116 36C113 35 106 33 106 28Z", "#f0862a", stroke="#3a7a3a", sw=2.4),
          path("M110 17H122V28C122 30 118 32 116 32.5C114 32 110 30 110 28Z", "#f4f0e4"), path("M113 21H119V28H113Z", "#c83a2a"))
    k.add(lab(164, 29, "Nayarit", 24, "#6a5a2a", 62, family=SCRIPT, weight="700"))
    k.add(qr(262, 6, 20, "#1f8a6a", "#bfe4d8"))
    # the footer: an animal mask, birds, prickly pears and flowers in felt colours
    k.add(path("M0 150V126C16 118 30 132 48 126C64 120 80 134 96 128C120 118 176 118 200 128C216 134 232 120 250 126C268 132 284 118 300 126V150Z", "#dfeee6"))
    for x, c in ((8, "#2f8a4a"), (66, "#2fa06a"), (232, "#2fa06a"), (292, "#2f8a4a")):
        k.add(path(f"M{x - 9} 150C{x - 12} 138 {x - 5} 128 {x} 122C{x + 5} 128 {x + 12} 138 {x + 9} 150Z", c),
              path(f"M{x} 148V128M{x} 138L{x - 5} 133M{x} 138L{x + 5} 133M{x} 145L{x - 6} 140M{x} 145L{x + 6} 140", "none", stroke="#a8dc8a", sw=1))
    bird = path("M-14 3C-8 -3 -2 -4 3 -2C6 -7 11 -7 12 -3L16 -1L12 1C10 7 2 9 -4 6L-15 9ZM-3 -2C-8 -8 -6 -13 -1 -15C2 -10 4 -6 3 -2Z", "#e88a9a") + circle(9, -3, 1, INK)
    for sx in (1, -1):
        for dx, y, c in ((-104, 136, "#d6407a"), (-50, 144, "#f0862a"), (-30, 134, "#2fa84a")):
            k.add(felt_flower(150 + sx * dx, y, c))
        k.add(f'<g transform="translate({150 + sx * 76} 134) scale({-sx} 1)">{bird}</g>')
        for px, py, c in ((-24, 140, "#4aae3a"), (-33, 146, "#2f8a3a"), (-20, 149, "#6ac04a")):
            k.add(ellipse(150 + sx * px, py, 6, 8, c), circle(150 + sx * px, py - 7, 1.8, "#e8402e"))
    k.add(path("M134 150C130 138 134 128 140 125L137 117L145 122H157L165 117L162 125C168 130 170 140 166 150Z", "#d8442e"),
          circle(145, 133, 3.4, "#f7e08a"), circle(157, 133, 3.4, "#f7e08a"), circle(145, 133, 1.5, INK), circle(157, 133, 1.5, INK),
          path("M146 141C149 145 153 145 156 141L154 148H148Z", "#fbf4e4"),
          path("M138 128l4 3M164 128l-4 3M141 144l-5 1M161 144l5 1", "none", stroke="#f0b83a", sw=1.4))
    w = 106 if vehicle == AUTO else 70
    k.add(rect(139 - w / 2, 108, w + 14, 8, "#b0886a" if vehicle == AUTO else "#9a9878", rx=4))
    auto(k, 146, 114.2, 5.8, "#f7efe4", vehicle, w)
    k.add(seal(26, 124, 12, "#5a5a5a", "#eceae8"), rect(267, 114, 16, 20, "none", rx=2, stroke="#c86a3a", sw=2),
          rect(271.5, 119, 7, 10, "none", rx=1, stroke="#c86a3a", sw=1.4))


@drawn(NAY, "Nayarit 2026")
def nayarit_2026(k):
    nayarit(k)
    serial(k, "REJ-254-C", 14, 286, 41, 61, 6, NAY_INK)


# ---------------------------------------------------------------- Veracruz
def veracruz(k):
    k.face = k.lin(((0, "#f1f0f2"), (1, "#e2e2e6")))
    red = "#a81c44"
    k.add(rect(0, 0, 300, 32, red), rect(0, 32, 300, 1.4, "#d8b46a"),
          "".join(path(f"M{x} 33.4h5l-2.5 3.4Z", "#4a2a1a") for x in range(2, 300, 7)))
    corner(k, "T", 22, 27, 18, "#2a1016")
    k.add(rect(53, 13, 14, 15, "#c8b0d0", rx=1), rect(56, 16, 8, 9, "none", stroke="#7a5a90", sw=1))
    k.add(path("M76 11C80 14 90 14 94 11V23C94 29 88 32 85 33C82 32 76 29 76 23Z", "#e8b83a", stroke="#3a7a3a", sw=1.6), path("M80 15H90V22C90 26 87 28 85 29C83 28 80 26 80 22Z", "#c8303a"), path("M83 17H87V26H83Z", "#f6e6b0"))
    k.add(lab(163, 26.6, "VERACRUZ", 21, "#f8f4f4", 126, weight="900"), qr(262, 8, 21, "#4a1020", "#d8a8b6"))
    k.add(seal(28, 129, 11, red), lab(60, 130, "SICT", 10, red, 25, weight="800"), lab(240, 130, "30", 12, red, 19, weight="800"))
    k.add(path("M111 122L117 114L124 119L131 114L137 122L124 134Z", red), path("M114 122L124 130L134 122", "none", stroke="#e8a07a", sw=2.4), path("M118 118L124 124L130 118", "none", stroke="#f4d8c8", sw=1.6))
    k.add(lab(165, 120.4, "POR AMOR A", 6.6, "#5a4a50", 38, weight="700"), lab(165, 129, "VERACRUZ", 9, red, 49, weight="900"))
    auto(k, 151, 142, 6.4, INK, w=104, weight="600")
    k.add(path("M266 118H284V130C284 136 278 139 275 140C272 139 266 136 266 130Z", "none", stroke=red, sw=1.6), path("M270 122H280V129C280 133 277 135 275 136C273 135 270 133 270 129Z", red))


@drawn("Veracruz", "Veracruz 2026")
def veracruz_2026(k):
    veracruz(k)
    serial(k, "YFX-627-C", 15, 285, 42, 61, 6)
