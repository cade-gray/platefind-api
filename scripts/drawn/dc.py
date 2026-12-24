"""The District of Columbia's specialty tags, drawn against DC DMV's specialty
vehicle tag page (dmv.dc.gov, Dec 2026); references are in
reference-images/district-of-columbia/.

Most share one layout: WASHINGTON, DC between two "SEE WINDOW STICKER" boxes, a
rule above and below the number, three stacked letters and four digits. Team
marks are plain lettering and generic shapes in their colours."""

import dies
import emblems
import insignia as ins
from ct_orgs import heart_medal
from kit import SANS, SERIF, circle, drawn, ellipse, g, line, path, rect, star, text
from lettering import lab
from newengland import INK, WHITE, basketball, blob, clip, hockey, pen, put

DC = "District of Columbia"
NAVY, RED = "#1f2f8f", "#b8242c"
NARROW = "'Arial Narrow','Helvetica Neue',Arial,sans-serif"
HEAVY = "'Arial Black','Helvetica Neue',Arial,sans-serif"


def dc(design):
    return drawn(DC, design)


def stickers(k, fill="none", ink=INK, edge="#8a8d92", at=((19, 9), (253, 9)), w=37, h=21):
    for x, y in at:
        k.over(rect(x, y, w, h, fill, stroke=edge, sw=.7), "".join(text(x + w / 2, y + 6.6 + i * 6, t, 5, ink, "700", SANS, fit=w - 6) for i, t in enumerate(("SEE", "WINDOW", "STICKER"))))


def head(k, fill=INK, w=150, x=151, y=27, size=24, family=SANS, weight="700"):
    k.over(lab(x, y, "WASHINGTON, DC", size, fill, w, family, weight))


def tall(k, letters, x, fill=INK, y0=49, y1=112, size=22, w=15):
    """Three letters one above the other."""
    n = len(letters)
    cap = size * .72
    for i, c in enumerate(letters):
        k.over(lab(x, round(y0 + cap + i * (y1 - y0 - cap) / (n - 1), 1), c, size, fill, w * (.3 if c == "I" else 1.12 if c in "MW" else 1), SANS, "700"))


def digits(k, chars=None, x0=155, x1=289, fill=INK, y=44, h=68, s=9.6, ratio=.8):
    k.over(dies.fit(chars or k.number(4), x0, x1, y, h, s, fill, ratio))


def foot(k, body, w, fill=INK, y=140, size=23, x=149, family=NARROW, weight="700"):
    k.over(lab(x, y, body, size, fill, w, family, weight, stroke=fill, sw=.3))


def rules(k, top=INK, low=None, y0=34, y1=118, x0=6, x1=294, sw=1.5):
    k.over(line(x0, y0, x1, y0, top, sw, cap="butt"), line(x0, y1, x1, y1, low or top, sw, cap="butt"))


def flag(x, y, w, c="#c41f2c"):
    """The District flag's three stars and two bars, w wide."""
    return "".join(star(x + w * (.17 + i * .33), y + w * .14, w * .15, c) for i in range(3)) + rect(x, y + w * .38, w, w * .2, c) + rect(x, y + w * .78, w, w * .2, c)


def holes(k, c="#b4b7ba", at=((61, 16), (239, 16), (61, 135), (239, 135))):
    k.over("".join(circle(x, y, 4, c) for x, y in at))


@dc("Anacostia River Commemorative")
def anacostia(k):
    s = "#14161a"
    k.face = "#eceade"
    k.add("".join(ellipse(x, y, rx, ry, "#b4b4ae") for x, y, rx, ry in ((54, 54, 18, 5), (74, 50, 17, 5), (88, 53, 10, 3.6), (62, 59, 14, 4), (44, 52, 8, 3))))
    k.add("".join(pen(((x - 4, y - 1), (x - 1, y - 2), (x, y), (x + 2, y - 2), (x + 5, y - 1.4)), s, .8) for x, y in ((56, 27), (47, 34), (66, 36), (37, 36), (30, 30), (44, 46))))
    k.add("".join(path(f"M{3 + i * 2.4} 106Q{4 + i * 2.4} {80 - (i * 7) % 20} {2 + i * 2.6 + (i * 5 % 7)} {58 - (i * 13) % 34}L{4.4 + i * 2.4} 106Z", s) for i in range(12)), "".join(ellipse(x, y, 1.3, 5, s, rotate=6) for x, y in ((13, 32), (20, 27), (26, 40), (9, 46), (31, 30))), path("M0 98C14 94 34 96 50 104V112H0Z", s))
    k.add(blob(((36, 62), (41, 61), (47, 66), (41, 66), (42, 74), (46, 82), (44, 90), (38, 88), (35, 80), (36, 72)), s), path("M36 64C39 56 46 62 48 63L38 67ZM40 88V101M43 88V101", s, stroke=s, sw=1), path("M36 84L31 92L38 90Z", s))
    k.add(path("M66 108C76 100 104 100 118 108C104 114 80 114 66 108Z", s), path("M78 104C78 92 82 86 88 84C84 80 85 75 90 75C95 75 97 80 94 84C100 86 104 90 104 96L102 104Z", s), path("M56 112L112 60", "none", stroke=s, sw=1.7), path("M108 60C112 54 118 52 120 54C120 60 114 64 110 64ZM50 113C54 108 58 108 61 110C58 115 53 117 50 113Z", s))
    k.add(path("M108 108C114 102 126 102 132 108C126 112 114 112 108 108Z", s), path("M116 105C116 98 120 96 124 96C128 98 129 102 128 105Z", s), circle(122, 95, 2.4, s), path("M114 90L128 104", "none", stroke=s, sw=1), ellipse(113, 89, 3, 1.4, s, rotate=45))
    k.add(path("M0 112C50 100 110 104 160 112C210 120 250 114 300 104V150H0Z", "#62b0e0"), path("M0 128C60 114 130 112 190 126C240 136 270 126 300 114V150H0Z", "#3a2f9a"), rect(0, 144, 300, 6, "#2f2a86"))
    k.over(line(6, 36, 294, 36, "#b8362c", 1.4, cap="butt"))
    stickers(k)
    head(k)
    tall(k, "ENV", 139, y0=50, y1=114)
    digits(k, x0=157, x1=289)
    foot(k, "END TAXATION WITHOUT REPRESENTATION", 287, size=21)
    holes(k, WHITE, ((63, 14), (241, 14), (63, 136), (241, 136)))


@dc("Breast Cancer Awareness")
def breast(k):
    k.face = "#f7d3e8"
    p, d, h = "#e0278c", "#a81464", "#f58ac0"
    k.add(path("M31 58C28 46 36 33 50 32C64 32 72 44 69 58C66 72 52 86 40 98L18 132L8 122C24 100 46 82 54 66C62 52 58 44 50 44C42 44 40 50 42 58Z", p))
    k.add(path("M30 58C34 74 58 92 82 108C104 122 126 134 146 124C170 112 200 98 230 108C254 116 276 124 292 116L291 124C270 134 244 126 220 118C196 112 172 126 150 134C126 142 100 130 78 116C54 100 34 84 30 58Z", p), path("M30 58C34 74 50 86 66 97L74 88C58 78 44 68 42 58Z", h, opacity=.8))
    k.add(path("M54 66C46 82 24 100 8 122L14 128C28 106 50 86 58 68Z", h, opacity=.7), path("M50 32C64 32 72 44 69 58L62 60C64 46 58 40 50 40Z", d, opacity=.5), path("M146 124C126 134 104 122 82 108L78 114C100 128 126 140 148 130Z", d, opacity=.45))
    rules(k, INK, y0=34, y1=117.6)
    stickers(k, at=((13, 9), (255, 9)))
    head(k)
    for i, c in enumerate("BCA"):
        k.over(lab(102, 60.5 + i * 25.6, c, 27, INK, 17, SANS, "700"))
    k.add(flag(115, 60, 34))
    digits(k, x0=155, x1=289, y=41, h=72, s=11)
    foot(k, "BREAST CANCER AWARENESS", 211, x=151)


@dc("Combat Wounded Veteran Purple Heart")
def purple(k):
    p = "#5f2f92"
    k.face = "#ffffff"
    k.add(rect(7, 3, 286, 30, p), rect(7, 117, 286, 27, p))
    stickers(k, WHITE, INK, None, ((13, 7), (257, 7)), 31, 21)
    k.over(lab(150, 27, "WASHINGTON, DC", 24, WHITE, 204, HEAVY, "900"), lab(150, 139, "COMBAT WOUNDED VETERAN", 21, WHITE, 278, HEAVY, "900"))
    k.add(put(heart_medal(k), (246, 36, 48, 112), 117, 77, h=80), rect(100, 36, 34, 5.6, WHITE))
    k.over(dies.fit("PH", 12, 91, 46, 62, 14, p, .86), dies.fit(k.number(4), 139, 288, 46, 62, 13, p, .84))


@dc("DC Veteran")
def veteran(k):
    y = "#d8d02c"
    k.face = k.lin([(0, "#c6c6c0"), (.3, "#dcdcd6"), (.6, "#cbcbc4"), (1, "#c2c2bc")], 0, 0, 1, .3)
    k.add(ellipse(68, 80, 50, 36, "#d8d69c", opacity=.5))
    banner = "M28 48L24 38C52 30 88 30 114 38L110 48C86 42 52 42 28 48Z"
    k.add(path("M24 44L17 46L22 52L17 58L32 55M114 44L121 46L116 52L121 58L106 55M24 108L17 106L22 100L17 94L32 97M114 108L121 106L116 100L121 94L106 97", "none", stroke=y, sw=1.4, join="round"), path("M32 56C26 70 26 84 32 96M106 56C112 70 112 84 106 96M46 100C60 96 78 96 92 100", "none", stroke=y, sw=1.4))
    k.add(path(banner, "#d6d6cc", stroke=y, sw=1.5), path("M28 104L24 114C52 122 88 122 114 114L110 104C86 110 52 110 28 104Z", "#d6d6cc", stroke=y, sw=1.5))
    k.add(g(ins.wave(0, 0, 30, 22, .1, .3, 1, red="#c83a34", white="#ddd9cf", blue="#2f3a94", stars=False), 34, 66, 1, rotate=-12))
    k.add(g(path("M0 0C10 -3 20 3 30 0V22C20 25 10 19 0 22Z", "#ddd9cf") + path("M0 9C10 6 20 12 30 9V13C20 16 10 10 0 13ZM0 17C10 14 20 20 30 17V21C20 24 10 18 0 21Z", "#c83a34") + star(6, 4.6, 2.6, "#c83a34") + star(15, 5, 2.6, "#c83a34") + star(24, 6, 2.6, "#c83a34"), 76, 59, 1, rotate=14))
    k.add(path("M75 56L62 92M62 56L76 92", "none", stroke="#a8a02c", sw=2.4))
    k.add(ins.arc_text("PROUD", 150, 0, 11.4, "#c4343a", cx=69, cy=195, family=SANS, span=19), ins.arc_text("DC VETERAN", 148, 180, 10.4, "#c4343a", cx=69, cy=-39, family=SANS, span=24, inside=True))
    stickers(k, ink="#3a449a", edge="none")
    head(k, "#2a349c")
    tall(k, "OVA", 136, "#2a349c", 41, 113, 21)
    digits(k, x0=160, x1=284, y=47, h=65, s=10, fill="#252c92")
    foot(k, "TAXATION WITHOUT REPRESENTATION", 281, "#2a349c", y=142, size=21, x=150)
    holes(k, "#eeeeea", ((63, 14), (238, 14), (63, 136), (238, 136)))


@dc("DC Woman Veteran")
def woman(k):
    b, r = "#1f5aa8", "#cc2430"
    k.face = "#eef0ef"
    rules(k, r)
    stickers(k, edge="#a4a7aa", at=((11, 10), (252, 10)))
    head(k, w=147, x=152)
    cx, cy = 47, 74
    k.add(circle(cx, cy, 29.6, b), circle(cx, cy, 21, "#f2f3f2"))
    k.add(clip(k, g(rect(-17, -17, 34, 34, WHITE, stroke=b, sw=2) + rect(-16, -4, 32, 6, r) + rect(-16, 8, 32, 6, r), cx + 9, cy, .82, rotate=45) + "".join(star(cx + x, cy - 11, 2.8, r) for x in (-4, 4, 12)), f"M{cx - 21} {cy}A21 21 0 1 1 {cx + 21} {cy}A21 21 0 1 1 {cx - 21} {cy}Z"))
    k.add(path(f"M{cx + 4} {cy - 8}C{cx + 8} {cy - 6} {cx + 6} {cy - 2} {cx + 10} {cy + 3}L{cx + 7} {cy + 5}C{cx + 9} {cy + 12} {cx + 6} {cy + 13} {cx + 1} {cy + 13}L{cx + 1} {cy + 20}L{cx - 14} {cy + 14}L{cx - 14} {cy - 4}Z", "#f2f3f2", stroke=b, sw=1.2), path(f"M{cx - 21} {cy - 5}C{cx - 18} {cy - 14} {cx - 8} {cy - 18} {cx + 1} {cy - 17}L{cx + 3} {cy - 6}C{cx - 6} {cy - 8} {cx - 14} {cy - 6} {cx - 20} {cy - 1}Z", "#f6f6f6", stroke=r, sw=1.6), star(cx - 7, cy - 11, 2.8, r))
    k.add(blob(((cx - 19, cy - 1), (cx - 8, cy - 5), (cx + 2, cy - 4), (cx + 1, cy + 6), (cx - 6, cy + 12), (cx - 15, cy + 12), (cx - 20, cy + 6)), r), circle(cx - 20, cy + 11, 4.6, r), circle(cx - 24, cy + 7, 3.4, r), path(f"M{cx - 17} {cy + 1}Q{cx - 8} {cy - 3} {cx} {cy}M{cx - 17} {cy + 6}Q{cx - 8} {cy + 1} {cx - 1} {cy + 5}M{cx - 14} {cy + 10}Q{cx - 8} {cy + 5} {cx - 4} {cy + 9}", "none", stroke="#f2f3f2", sw=1.1))
    k.add(ins.arc_text("STRONG WOMAN", 22.6, 0, 7.4, WHITE, cx=cx, cy=cy, family=SANS, span=176), ins.arc_text("VETERAN", 22.8, 180, 7.4, WHITE, cx=cx, cy=cy, family=SANS, span=84, inside=True))
    tall(k, "PRD", 112, y0=41, y1=109, size=25, w=13)
    digits(k, x0=142, x1=276, y=43, h=67)
    foot(k, "END TAXATION WITHOUT REPRESENTATION", 284, size=22, x=150)
    holes(k, at=((61, 15), (239, 15), (61, 135), (239, 135)))


@dc("Disabled American Veteran")
def dav(k):
    k.face = k.lin([(0, "#cfcdc2"), (1, "#dad8cc")])
    rules(k, "#b4343a", y0=32, y1=117, x0=8, x1=292)
    stickers(k, ink="#4a549c", edge="#aaa89c", at=((11, 8), (250, 8)), w=37)
    head(k, "#262f8c", w=147, x=150)
    k.over(dies.fit("DAV", 11, 104, 43, 65, 10, "#262a86", .88), dies.fit(k.number(4), 160, 282, 43, 65, 10, "#262a86", .84))
    k.add(flag(116, 58, 33, "#bc3a34"))
    foot(k, "DISABLED AMERICAN VETERAN", 230, "#262f8c", x=148)


RAINBOW = ("#e0242c", "#f28a1e", "#f6e02c", "#1f8a3a", "#1f4fc0", "#6a2a8c", "#ffffff", "#f0a8c4", "#74c4e8", "#7a4a24", "#17171b")


@dc("Pride Lives Here")
def pride(k):
    k.face = "#ffffff"
    k.add("".join(star(x, y, r, "#e2e3e5", rot=a) for x, y, r, a in ((20, 82, 16, -70), (198, 46, 16, -100), (92, 96, 12, -80), (150, 104, 11, -60), (270, 62, 13, -80), (240, 100, 14, -100), (120, 50, 9, -90), (285, 110, 8, -70))))
    k.add(rect(0, 0, 300, 30, "#1c1c1f"), rect(0, 118, 300, 32, "#1c1c1f"))
    for i, c in enumerate(RAINBOW):
        o = i * 2.5
        k.add(path(f"M0 {22 + o:.1f}C38 {20 + o:.1f} {69 - o:.1f} {46 + o * .5:.1f} {66 - o:.1f} {76 - o * .2:.1f}C{64 - o:.1f} {92 - o * .4:.1f} 40 {100 - o * .1:.1f} 0 {118 - o * .1:.1f}", "none", stroke=c, sw=2.9))
        k.add(path(f"M{0 + o * 1.2:.1f} {110 + o * .3:.1f}C{16 + o * .5:.1f} 118 {22 + o * .6:.1f} 132 {38 - o:.1f} 150", "none", stroke=c, sw=2.9))
        k.add(path(f"M300 {92 + o:.1f}C{284 - o * .3:.1f} {92 + o:.1f} {270 + o:.1f} {98 + o * .6:.1f} {274 + o:.1f} {112 + o * .2:.1f}C{278 + o:.1f} 126 290 136 300 {146 - o * .5:.1f}", "none", stroke=c, sw=2.9))
        k.add(path(f"M{8 + i * 4} 0L{0 + i * 3.4} 8", "none", stroke=c, sw=4))
    stickers(k, WHITE, INK, None, ((9, 4), (257, 4)), 33, 20)
    k.over(lab(150, 21, "WASHINGTON, DC", 22, WHITE, 149, SANS, "700"), lab(150, 141, "PRIDE LIVES HERE", 21, WHITE, 174, HEAVY, "900"))
    digits(k, "0" + k.number(3) + "P", 74, 247, y=40, h=69, s=10.6, ratio=.76)


@dc("Washington Capitals")
def capitals(k):
    b, r = "#1c2f86", "#d01f3c"
    k.face = "#eceded"
    rules(k, b, sw=1.6)
    stickers(k, ink=b, edge="#8a94c0", at=((11, 9), (250, 9)))
    head(k, b, w=149)
    k.add(g(hockey(b, r, b), 54, 80, 1.2), "".join(star(38 + i * 16, 42, 5, r) for i in range(3)))
    tall(k, "CAP", 115, b, 43, 109, 22, 12)
    digits(k, x0=144, x1=278, fill=b)
    foot(k, "WASHINGTON CAPITALS", 168, b, x=149)
    holes(k)


@dc("Washington Mystics")
def mystics(k):
    b, r = "#1c2a56", "#d8303c"
    k.face = "#ffffff"
    rules(k)
    stickers(k, at=((7, 8), (256, 8)), w=38)
    head(k, w=154)
    k.add(path("M8 48Q56 36 104 48V74C104 94 78 106 56 113C34 106 8 94 8 74Z", b, stroke=r, sw=4, join="round"), path("M8 48Q56 36 104 48V74C104 94 78 106 56 113C34 106 8 94 8 74Z", "none", stroke="#c4cad2", sw=1.4, join="round"))
    k.add(lab(56, 57, "WASHINGTON", 7.4, "#c4cad2", 62), lab(56, 78, "MYSTICS", 20, WHITE, 84, SERIF, "700", style="italic"), g(basketball("#c4cad2", b), 56, 94, .56))
    tall(k, "MYS", 125, y0=40, y1=112, size=24)
    digits(k, x0=143, x1=286)
    foot(k, "WASHINGTON MYSTICS", 156, x=150)


@dc("Washington Nationals")
def nationals(k):
    r = "#ab1f2c"
    k.face = "#ffffff"
    stickers(k, at=((10, 10), (254, 10)))
    k.over(lab(151, 27, "WASHINGTON, DC", 23, r, 150, "Impact,'Arial Black',sans-serif", "400"), lab(151, 143, "WASHINGTON NATIONALS", 18, r, 153, "Impact,'Arial Black',sans-serif", "400"))
    k.add(lab(46, 96, "W", 62, r, 66, SERIF, "700", style="italic"), path("M14 106Q46 98 82 106L80 109Q46 102 15 110Z", r))
    tall(k, "NAT", 120, y0=33, y1=116, size=25, w=11)
    digits(k, x0=150, x1=284, y=41, h=68)
    k.over("".join(circle(x, y, 4.6, WHITE, stroke="#c4c6c8", sw=.8) for x, y in ((61, 15), (241, 15), (61, 136), (241, 136))))


@dc("Washington Wizards")
def wizards(k):
    b, r = "#0b2a5a", "#d0303c"
    k.face = b
    rules(k, r, y0=32.6, y1=121.6, x0=0, x1=300, sw=1.8)
    k.over(lab(150, 26, "WASHINGTON, DC", 23, WHITE, 200, SANS, "700"), lab(150, 141, "END TAXATION WITHOUT REPRESENTATION", 14.6, WHITE, 261, SANS, "400"))
    k.add(lab(48, 106, "DC", 26, WHITE, 42, SANS, "700", style="italic"), g(basketball(r, b), 48, 64, .98))
    for c, x, y in (("W", 104, 67), ("I", 100, 84), ("Z", 97, 101)):
        k.over(lab(x, y, c, 20, WHITE, 24 if c == "W" else 6 if c == "I" else 15, SANS, "700", style="italic"))
    digits(k, x0=123, x1=273, fill=WHITE, y=44, h=67, s=11.6, ratio=.86)


@dc("We Demand Statehood")
def statehood(k):
    p, lt, r = "#2a1a7c", "#4a3aa4", "#d3201f"
    k.face = "#f3f3f4"
    k.add("".join(circle(60 + (i % 24) * 8, 40 + i // 24 * 6, .7, "#dcdde0") for i in range(24 * 13)))
    for s in (0, 1):
        o = path("M0 32H64L8 78Z", r) + path("M0 32H30L20 62L0 78Z", "#b81a1c") + path("M0 62L36 50L12 78L0 96Z", "#c4c6ca") + path("M0 72L8 78L36 124H0Z", r) + path("M0 84L34 124H0Z", WHITE) + path("M0 100L52 124H0Z", "#d8dadc")
        k.add(g(o, 300, 0, -1, 1) if s else o)
    k.add(rect(0, 0, 300, 32, p), rect(0, 123, 300, 27, p))
    motif = "".join(path(f"M{x} 0L{x + 10} 12L{x + 20} 0M{x + 4} 0L{x + 10} 7L{x + 16} 0M{x} 26Q{x + 10} 14 {x + 20} 26", "none", stroke=lt, sw=1.3) + circle(x + 20, 16, 2.6, "none", stroke=lt, sw=1) for x in range(0, 300, 24))
    k.add(motif, g(motif, 0, 124), "".join(star(x, 24, 4, lt) for x in range(12, 300, 48)))
    stickers(k, WHITE, INK, None, ((18, 7), (252, 7)), 31, 18)
    k.over(lab(150, 23, "WASHINGTON, DC", 21, WHITE, 153, SANS, "700"), lab(147, 145, "WE DEMAND STATEHOOD", 21, WHITE, 249, SANS, "700"))
    tall(k, "WDS", 56, y0=52, y1=113, size=21, w=14)
    k.over(lab(162, 113, k.number(4).replace("0", "3"), 86, INK, 184, SANS, "700"))


def service(design, kind, letters, body, w):
    @dc(design)
    def paint(k):
        k.face = "#ffffff"
        r = "#dc1f46"
        for i in range(-1, 5):
            y = 12 + i * 34
            k.add(path(f"M0 {y + 20}C60 {y + 2} 120 {y - 16} 180 {y}C230 {y + 12} 270 {y + 6} 300 {y - 6}V{y + 10}C270 {y + 24} 230 {y + 30} 180 {y + 18}C120 {y + 2} 60 {y + 24} 0 {y + 40}Z", r))
        k.add(clip(k, rect(0, 0, 90, 110, k.lin([(0, "#16206a"), (.5, "#2f3f9c"), (.8, "#1f2a80"), (1, "#141c60")], 0, 0, 1, 0)) + "".join(star(6 + (i % 7) * 13 + (i // 7 % 2) * 6, 8 + i // 7 * 11, 4.4, WHITE, rot=-80) for i in range(63)), "M0 0H86C84 30 84 60 84 88C60 84 30 86 0 96Z"))
        k.add(ins.seal(kind, 54, 73, 34))
        k.over(line(19, 34, 290, 34, INK, 1.4), line(19, 114.6, 290, 114.6, INK, 1.4))
        stickers(k, edge="none", ink="#5a1a2c", at=((12, 10), (250, 10)))
        head(k, w=141, x=152)
        for i, c in enumerate(letters):
            k.over(lab(113, 61 + i * 23, c, 26, INK, 5 if c == "I" else 21 if c == "M" else 18, SANS, "700"))
        k.over(dies.run("1" if k.number(1) in "05" else k.number(1), 190, 43, 25, 61, 9.4, 25, INK))
        k.over(lab(146, 135, body, 19, INK, w, NARROW, "700"))
    return paint


service("Veterans Specialty (Air Force)", "air", "AIR", "UNITED STATES AIR FORCE VETERAN", 216)
service("Veterans Specialty (Army)", "army_mark", "ARM", "UNITED STATES ARMY VETERAN", 188)
service("Veterans Specialty (Coast Guard)", "coast", "COA", "UNITED STATES COAST GUARD VETERAN", 240)
service("Veterans Specialty (Marine Corps)", "marine", "MAR", "UNITED STATES MARINE VETERAN", 200)
service("Veterans Specialty (Navy)", "navy", "NAV", "UNITED STATES NAVY VETERAN", 188)


@dc("Vision Zero Bicycle Awareness")
def vision(k):
    k.face = k.lin([(0, "#4a9ad8"), (.5, "#3a88cc"), (1, "#1f66b0")])
    d1, d2 = "#2a70b8", "#1c5ca4"
    k.add(circle(196, 44, 26, "#7ab8e4"), "".join(rect(x, y, w, 150 - y, d1) for x, y, w in ((0, 14, 58), (100, 50, 22), (124, 62, 26), (150, 46, 20), (200, 58, 22), (224, 16, 32), (258, 40, 42))), "".join(rect(x, y, w, 150 - y, d2) for x, y, w in ((0, 80, 34), (60, 72, 30), (170, 78, 34), (206, 84, 22), (240, 70, 30), (274, 76, 26))))
    r = "#d8202c"
    k.add(g(emblems.cyclist(r), 166, 47, -1.0, .98))
    k.add(g(rect(-24, -24, 48, 48, "#f6c81c", rx=4, stroke=INK, sw=1) + rect(-22, -22, 44, 44, "none", rx=3, stroke=INK, sw=1), 39, 77, 1, rotate=45))
    k.add(path("M23 66H37V71H23ZM25 66L27 60H33L35 66ZM24 71V73.4H27V71M33 71V73.4H36V71", INK), circle(48, 58, 1.8, INK), path("M48 60V68M45 63H51M48 68V73M46.4 69H49.6", "none", stroke=INK, sw=1.6), line(15, 76, 63, 76, INK, .8), "".join(lab(39, y, t, s, INK, w) for t, y, s, w in (("SHARE", 84.6, 9, 27), ("THE", 91.6, 6.4, 12), ("ROAD", 100.6, 9, 22), ("ALLOW 3 FEET", 105.4, 2.8, 14), ("IT'S THE LAW", 108.6, 2.8, 12))))
    rules(k, INK, y0=33, y1=129, x0=0, x1=300)
    stickers(k, edge="#1f4f8c", at=((14, 7), (255, 7)))
    head(k, w=156, x=155, y=26, size=22)
    for i, c in enumerate("VZA"):
        k.over(lab(127, 58 + i * 33.6, c, 34, INK, 21, SANS, "700"))
    digits(k, "0" + k.number(3), 166, 284, y=41, h=68)
    k.over(lab(149, 144, "END TAXATION WITHOUT REPRESENTATION", 14, INK, 256, SANS, "700"), "".join(circle(x, 17, 4.6, "none", stroke="#1f4f8c", sw=.8) for x in (64, 245)))
