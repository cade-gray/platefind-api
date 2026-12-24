"""Massachusetts' charity plates, drawn against the samples in the RMV's
Passenger Plates Manual (mass.gov, Dec 2026); references are in
reference-images/massachusetts/. Every plate shares the italic state name, the
month die at the upper left, the blue year sticker, two stacked red letters and
four tall red digits. Team and charity marks are plain lettering beside original
pictures of what the plate is about. The military plates are in ma_military.py."""

import clubs
import dies
import fauna
import insignia as ins
import ok_parks
from kit import OLDSERIF, SANS, circle, drawn, ellipse, g, line, path, rect, star
from lettering import lab
from newengland import INK, WHITE, baseball, blob, clip, hockey, pen, put, ribbon

MA = "Massachusetts"
BLUE, NAVY, RED = "#1f62b4", "#2a2a86", "#cf1f24"
ITAL = "'Iowan Old Style','Palatino Linotype',Palatino,Georgia,serif"
SLABF = "Rockwell,'Bodoni 72',Georgia,serif"


def ma(design):
    return drawn(MA, design)


def name(k, fill=BLUE, y=30, x=150, w=162, size=28):
    k.over(lab(x, y, "Massachusetts", size, fill, w, ITAL, "700", style="italic", stroke=fill, sw=.7))


def month(k, c=RED, word="OCT"):
    k.over(dies.run(word, 14, 14, 9.6, 16, 2.4, 15, c))


def year(k, c=BLUE, ink="#8fc0ec", x=253, y=15):
    k.over(rect(x, y, 29, 8.4, c), lab(x + 14.5, y + 6.6, "YEAR", 6.2, ink, 16, SANS, "400"))


def holes(k, c="#ffffff", edge="#b9bdc4"):
    k.over("".join(circle(x, y, 3.4, c, stroke=edge, sw=.7) for x, y in ((64, 18), (237, 18), (64, 135), (237, 135))))


def digits(k, n=4, x0=121, x1=286, c=RED, y=41, h=70, chars=None, lift=WHITE):
    chars = chars or k.number(n)
    ratio = .7
    k.over(g(dies.fit(chars, x0, x1, y, h, 8, lift, ratio), -1, -1, opacity=.8), dies.fit(chars, x0, x1, y, h, 8, c, ratio))


def pair(k, letters, c=RED, x=94.5, w=31, y0=36, y1=118):
    for dx, col in ((-.9, WHITE), (0, c)):
        for i, ch in enumerate(letters):
            ww = 7 if ch == "I" else w
            k.over(g(dies.run(ch, x - ww / 2, y0 + i * 45, ww, 37, 5.6, ww, col), dx, dx))


def tag(k, body, w, fill=BLUE, y=139, size=18, x=151, family=ITAL, weight="700", style="italic", **kw):
    k.over(lab(x, y, body, size, fill, w, family, weight, style=style, **kw))


def base(k, letters=None, face="#eceef0", blue=BLUE, red=RED, dots=WHITE, mon="OCT", at=(121, 286), sticker=None, ink="#8fc0ec"):
    k.face = face
    name(k, blue)
    if mon:
        month(k, red, mon)
    year(k, sticker or blue, ink)
    holes(k, dots, "#8a8e94" if dots != WHITE else "#b9bdc4")
    if letters:
        pair(k, letters, red)
    digits(k, 4, *at, c=red)


@ma("Massachusetts 250")
def anniversary(k):
    k.face = "#17297c"
    name(k, "#c02434")
    month(k, "#eef0f2")
    year(k, "#b81f30", "#e88a90")
    k.over("".join(circle(x, y, 3.4, WHITE) for x, y in ((64, 18), (237, 18), (64, 135), (237, 135))))
    k.add("".join(g(star(0, -30, 4, "#eef0f4"), 42, 71, 1, rotate=i * 360 / 13) for i in range(13)), g(lab(0, 0, "1776", 21, "#a9a06c", 34, "'Snell Roundhand','Apple Chancery',cursive", "400", style="italic"), 42, 78, 1, rotate=-6))
    pair(k, "MA", "#f4f5f7")
    digits(k, c="#f4f5f7", lift="#0f1c5a")
    tag(k, "250 Years of Independence", 156, "#c9d4ec", size=15)


@ma("Cape Cod and the Islands")
def cape(k):
    base(k, "CI", k.lin([(0, "#dfe6f6"), (.6, "#d3dcf2"), (1, "#eef1f8")]), NAVY)
    r = "#c8203c"
    k.add(path("M44 94L64 78L90 104V108H40Z", "#c8a42c", stroke=INK, sw=.8), path("M30 142V100L38 94H54L66 82L86 102V142Z", "#ece4b4", stroke=INK, sw=.8), path("M63 79L90 106", "none", stroke=INK, sw=1.6), rect(61, 94, 6, 9, INK))
    k.add(path("M18 142L22 58H38L43 142Z", "#f2f2f4", stroke=INK, sw=.9), path("M21.6 62L20 92H40.2L38.4 62Z", r), path("M33 58L38 142H43L38 58Z", INK, opacity=.28), rect(16, 54, 28, 3.6, INK), path("M17 54V46H43V54M22 46V54M27 46V54M33 46V54M38 46V54", "none", stroke=INK, sw=1), rect(24, 42, 12, 12, "#c9ced8", stroke=INK, sw=1.4), path("M21 43C23 36 27 34 30 33C33 34 37 36 39 43Z", INK), line(30, 34, 30, 28, INK, 1.4), rect(29, 100, 3, 6, INK), rect(28, 72, 3, 6, INK))
    k.add(path("M0 150V134C10 128 16 134 24 130C34 126 42 134 54 132C62 130 68 138 76 150Z", INK), path("M222 150C236 142 244 132 258 130C270 128 280 122 298 118V150Z", "#b89a3c"), path("M226 146L240 138M246 150L254 132M262 150L268 128M278 150L282 124", "none", stroke="#6a5420", sw=1.2), path("M234 138C246 128 262 128 274 120C284 116 292 118 300 112V122C286 124 276 128 262 130C252 132 244 134 234 138Z", INK))
    tag(k, "Cape Cod & Islands", 131, NAVY)


def fluke(k, letters):
    base(k, letters, k.lin([(0, "#a9d0ee"), (.4, "#d4e8f6"), (1, "#e4f0f8")]), NAVY, dots=WHITE)
    k.add(path("M14 28C24 34 34 48 38 72C44 66 56 66 68 74C60 78 58 86 48 86C44 104 48 120 60 138H34C30 116 30 98 30 84C18 72 12 50 14 28Z", "#101318"), path("M36 84C34 104 40 124 50 136", "none", stroke="#8a929c", sw=1.4))
    k.add("".join(path(f"M{x} {y}C{x + 2} {y - 4} {x + 5} {y - 3} {x + 6} {y + 1}C{x + 9} {y} {x + 12} {y + 2} {x + 13} {y + 5}C{x + 9} {y + 4} {x + 6} {y + 5} {x + 4} {y + 8}C{x + 3} {y + 5} {x + 2} {y + 3} {x} {y}Z", INK) for x, y in ((42, 42), (54, 56))))
    k.add(path("M4 134C12 124 22 128 28 122C34 116 38 126 44 130C54 128 62 134 74 134C120 130 220 138 298 130V148H4Z", "#8fc4e4", opacity=.75), path("M10 138C16 128 26 132 30 126C34 134 44 134 50 138", "none", stroke=WHITE, sw=2.4))
    tag(k, "Preserve the Trust", 146, NAVY)


@ma("Right Whale")
def right_whale(k):
    fluke(k, "RW")


@ma("Roseate Tern")
def tern(k):
    fluke(k, "RT")


def small_line(k, a, w, x=151, y=137, size=8.6, fill="#22336c"):
    k.over(lab(x, y, a, size, fill, w, SANS, "700"))


@ma("Red Sox")
def red_sox(k):
    base(k, "RS", red="#b81c2c", mon=None)
    k.add(g(baseball("#b81c2c"), 41, 76, 1.5), path("M41 90C28 80 28 68 35 67C39 67 41 70 41 72C41 70 43 67 47 67C54 68 54 80 41 90Z", "#22388c", stroke=WHITE, sw=1.4))
    small_line(k, "Dana-Farber Cancer Institute", 78, 112)
    k.over(line(155, 128, 155, 141, "#5a6270", .8))
    small_line(k, "The Jimmy Fund", 44, 181, fill="#2a86b8")


@ma("United We Stand")
def united(k):
    base(k, "US", "#eceee4", NAVY)
    k.add(path("M118 0C140 30 150 60 164 108C130 96 60 92 8 96V0Z", "#a3b4d2"), "".join(star(x, y, r, "#eceee4", rot=-80) for x, y, r in ((24, 34, 9), (46, 34, 8), (72, 40, 10), (26, 78, 12), (62, 70, 10), (92, 58, 10), (100, 88, 11), (128, 82, 9), (118, 48, 9), (140, 104, 7), (84, 16, 8))))
    k.add(path("M124 6C170 2 200 26 240 26C262 26 280 18 300 12V34C270 46 240 48 210 40C180 32 160 22 132 26ZM142 48C180 44 210 66 246 66C268 66 284 60 300 56V84C276 92 250 92 222 86C196 80 180 72 152 78ZM0 124C50 112 90 122 130 130C180 142 240 136 300 118V150H0Z", "#efb4b0"))
    tag(k, "United We Stand", 131, NAVY)


@ma("New England Patriots")
def patriots(k):
    base(k, "NE")
    b, r = "#1c2f5e", "#c8202f"
    k.add(lab(31, 80, "6", 36, r, 24, "'Arial Black',Arial,sans-serif", "900", style="italic"), lab(56, 80, "X", 36, b, 28, "'Arial Black',Arial,sans-serif", "900", style="italic"), lab(43, 92, "CHAMPIONS", 11, b, 62, "'Arial Black',Arial,sans-serif", "900", style="italic"), "".join(star(26 + i * 7, 102, 3, r) for i in range(6)))
    k.over(lab(151, 128, "PATRIOTS", 5, r, 28, SANS, "700"), lab(151, 139, "FOUNDATION", 11.6, b, 56, "Impact,'Arial Narrow',sans-serif", "400"))


@ma("ALS One")
def als(k):
    base(k, "LG")
    k.add(lab(32, 77, "ALS", 21, INK, 39, SANS, "700"), lab(32, 92, "ONE", 19, "#5fb02c", 39, SANS, "400"), path("M63 63L73 75H68V92H58V75H53Z", "#4fae26"))
    tag(k, "CARE & A CURE FOR ALS", 152, size=14)


@ma("Atlantic White Shark Conservancy")
def shark(k):
    base(k, "WS")
    fish = path("M0 5C7 -1 16 -1 23 4L29 0L28 5L30 10L23 7C16 12 7 11 0 5Z", "#5f8c98", stroke="#24444e", sw=.7) + circle(4, 4.4, .8, INK) + path("M3 7C10 9 16 9 22 6", "none", stroke="#dfe8ea", sw=1.4)
    k.add(g(fauna.shark("#3f7484", "#1c3c46", "#dfe8ea"), 6, 47, .76, rotate=-14), g(fish, 11, 45, .92, rotate=-6), g(fish, 34, 89, .92), g(fish, 45, 108, .84, rotate=-28))
    tag(k, "Atlantic White Shark Conservancy", 156, INK, size=10.6, y=137, family=SANS, style=None)


@ma("Basketball Hall of Fame")
def hoops(k):
    c = "#d8482c"
    base(k, "BB", "#d5e2e3", "#3a2a98", c, "#1c2224", mon=None)
    k.add(rect(16, 26, 40, 14, "#3a2a98"), "".join(star(20.6 + i * 7.8, 33, 3.2, WHITE) for i in range(5)), "".join(path(f"M{18 + i * 7.2} 40V66C{18 + i * 7.2} 76 {24 + i * 5} 86 {20 + ((i * 2 + 2) % 6) * 6.2} 96", "none", stroke=c, sw=3 if i % 1 == 0 else 2) for i in range(6)), path("M18 72L30 84L18 94M54 72L42 84L54 94M30 72L42 84L30 96L42 72M22 98H50", "none", stroke=c, sw=1.4))
    k.add(g(circle(0, 0, 19, "#c8762c", stroke=INK, sw=1.6) + path("M-19 0H19M0 -19V19M-13 -14Q-3 0 -13 14M13 -14Q3 0 13 14", "none", stroke=INK, sw=1.5), 34, 112, .64), lab(34, 138, "HALL of FAME", 9, "#3a2a98", 42, "'Arial Narrow',Arial,sans-serif", "700"))
    k.over(lab(153, 138, "BIRTHPLACE OF BASKETBALL", 15, "#3a2a98", 154, "'Arial Narrow',Arial,sans-serif", "700"))


@ma("Blackstone Valley")
def blackstone(k):
    base(k, "BV", k.lin([(0, "#4a68a8"), (.2, "#a9bcdc"), (.45, "#e4ebf6"), (1, "#eef2f8")]), "#24326c", "#d02a24")
    w, d = "#c07c34", "#4a2a10"
    k.add(path("M0 66C24 56 50 64 78 52V110H0Z", "#5a8a44"), path("M0 54C28 46 50 54 78 42V54C50 66 24 58 0 68Z", "#c8c070"), path("M0 74C20 68 40 74 78 66V84H0Z", "#2f6a34"))
    k.add(path("M4 118V78L46 62L56 84V118Z", "#8a5420"), path("M2 80L50 62L56 72L6 90Z", "#a86828", stroke=d, sw=.8), path("M36 122V88L54 62L76 90V122Z", w, stroke=d, sw=.9), path("M34 90L54 60L78 92", "none", stroke=d, sw=2.2), "".join(rect(x, y, 6.4, 9, "#e8f0f6", stroke=d, sw=.9) for x in (46, 59) for y in (86, 102)), path("M40 92V120M44 82V120M66 82V120M71 88V120", "none", stroke="#8a5420", sw=.7))
    k.add(circle(20, 108, 18, "none", stroke=d, sw=4.4), circle(20, 108, 18, "none", stroke="#a86828", sw=2.4), circle(20, 108, 3, d), "".join(g(line(0, 0, 0, -17, "#8a5420", 1.8), 20, 108, 1, rotate=a) for a in range(0, 360, 45)), path("M0 122C14 114 26 126 40 120C54 114 66 124 80 120L92 150H0Z", "#4a74b4"), path("M4 130Q18 122 30 130T58 128T84 134M8 140Q24 132 38 140T74 138", "none", stroke="#c4d6ec", sw=1.8))
    tag(k, "Preserve the Trust", 146, "#24326c")


@ma("Boston Celtics")
def celtics(k):
    base(k, "CS", red="#b81c2c")
    gr = "#1f7f4c"
    leaf = path("M0 2C-10 -2 -13 -12 -6 -14C-2 -15 0 -12 0 -10C0 -12 2 -15 6 -14C13 -12 10 -2 0 2Z", gr)
    k.add(circle(41, 79, 25.4, WHITE, stroke=gr, sw=10.4), g("".join(g(leaf, 0, 0, 1, rotate=a) for a in (0, 118, 242)) + path("M0 2Q2 10 7 14", "none", stroke=gr, sw=2.4), 41, 79, .92))
    k.add(ins.arc_text("BOSTON", 22.8, -88, 7, WHITE, cx=41, cy=79, family=SANS, weight="700", span=92), ins.arc_text("CELTICS", 22.8, 88, 7, WHITE, cx=41, cy=79, family=SANS, weight="700", span=100))
    small_line(k, "Boston Children's Hospital", 116, 152, 139, 9.4)


@ma("Bruins/Youth Hockey")
def bruins(k):
    base(k, "BR", mon=None)
    k.over(lab(34, 29, "MAY", 17, RED, 44, SANS, "700"))
    k.add(circle(41, 78, 29, "#e0a82c", stroke=INK, sw=2.4), circle(41, 78, 24, WHITE, stroke=INK, sw=1.6), g(hockey(INK, "#e0a82c"), 41, 79, .66))
    tag(k, "Invest in Youth Hockey", 158, INK, family="'Bookman Old Style',Rockwell,Georgia,serif", style=None, size=15)


@ma("Cape Ann")
def cape_ann(k):
    base(k, "CA", "#f2f3f4")
    def tile(x, y, c, body):
        return clip(k, rect(x, y, 28.6, 30, c) + g(body, x, y), f"M{x + 4} {y}H{x + 24.6}Q{x + 28.6} {y} {x + 28.6} {y + 4}V{y + 26}Q{x + 28.6} {y + 30} {x + 24.6} {y + 30}H{x + 4}Q{x} {y + 30} {x} {y + 26}V{y + 4}Q{x} {y} {x + 4} {y}Z")
    k.add(tile(11, 45, "#4fc0dc", circle(13, 14, 7.6, "none", stroke=INK, sw=1.8) + "".join(g(line(0, 0, 0, -11, INK, 1.2), 13, 14, 1, rotate=a) for a in range(0, 360, 45)) + path("M10 25H17L19 30H8Z", INK)))
    k.add(tile(41.6, 45, "#d8a82c", path("M3 23H26L22 28H7Z", INK) + path("M12 4V23M20 7V23", "none", stroke=INK, sw=1) + path("M11 6V21H3ZM13 5C18 10 19 16 19 21H13ZM21 9L26 21H21Z", WHITE)))
    k.add(tile(11, 78, "#2f7fc8", path("M4 12L14 4L25 12V24H4Z", "#c8242c") + path("M3 13L14 4L26 13", "none", stroke=WHITE, sw=1.6) + rect(12, 14, 5, 6, WHITE) + rect(0, 24, 29, 6, "#1c3f6c")))
    k.add(tile(41.6, 78, "#3fae3c", path("M3 12L14.4 5L26 12Z", "#6a6e70") + path("M5 12V24M10 12V24M14.4 12V24M19 12V24M24 12V24M4 23H25", "none", stroke=WHITE, sw=1.7) + rect(0, 25, 29, 5, "#2a6cb0")))
    tag(k, "LOVECAPEANN.COM", 125, x=135, size=15, weight="400")
    k.over(path("M202 134C202 127 212 123 220 126C228 129 228 138 220 140C216 141 216 137 212 138C206 141 202 139 202 134Z", INK), "".join(circle(x, y, 1.7, c) for x, y, c in ((207, 132, "#e8c42c"), (212, 129, "#d8302c"), (218, 130, "#3f8ad8"), (222, 134, "#4fae3c"))), line(214, 136, 231, 124, "#c87a2c", 1.6))


@ma("Choose Life")
def choose_life(k):
    base(k, "CL", "#e4f0f2", "#2a4ab4", "#d8482c", "#1c2224")
    s = "#eebf98"
    k.add(path("M42 124C2 96 -2 60 12 44C22 34 36 38 42 50C50 38 66 36 70 52C74 78 62 104 42 124Z", "#f0b43c"))
    k.add(path("M10 122C6 100 10 84 24 78C38 78 46 88 48 100L44 124C32 130 18 130 10 122Z", "#2f56b0", stroke=INK, sw=1), path("M14 118C12 104 18 94 28 90M24 122C22 110 28 102 36 98", "none", stroke="#1c3a84", sw=1.6))
    k.add(blob(((28, 52), (38, 50), (43, 58), (42, 68), (36, 74), (28, 70)), s, stroke=INK, sw=.8), path("M40 48C34 40 20 42 16 54C12 64 10 74 8 86C16 88 22 82 26 76C30 70 28 60 34 56C38 54 42 54 43 50Z", "#2a221e"), path("M34 62Q37 64 40 61", "none", stroke=INK, sw=1))
    k.add(circle(44, 78, 9, s, stroke=INK, sw=.8), path("M38 72Q44 66 51 72", "none", stroke="#a86a3c", sw=2.4), path("M40 80Q43 82 46 79", "none", stroke=INK, sw=.9), blob(((40, 86), (52, 86), (58, 96), (56, 108), (46, 112), (38, 104)), s, stroke=INK, sw=.8), path("M40 100L57 100L55 110L45 112Z", "#f6f7f8", stroke=INK, sw=.8), path("M14 104C24 110 36 108 50 96L54 100C42 116 26 120 16 116Z", "#3a64c0", stroke=INK, sw=.8), path("M50 96L57 91L58 95L54 100Z", s))
    tag(k, "Choose Life", 116, INK, family="'Bookman Old Style','Iowan Old Style',Georgia,serif", weight="400", style=None, size=19)


@ma("Conquer Cancer")
def conquer(k):
    base(k, "CC", "#e4f1f3", "#1f52b8", dots="#1c2224", mon="JAN")
    y, b, c = "#f0a82c", "#2456b4", "#3fb0e4"
    k.add(path("M8 126V78C16 56 50 54 62 82V126Z", y), path("M4 104H70V108H4ZM4 113H70V117H4ZM8 122H64V126H8Z", b), path("M26 86C8 70 34 60 18 32C46 40 56 72 36 86Z", c, stroke=WHITE, sw=1), path("M28 82C22 72 34 68 32 54C42 66 42 76 34 84Z", "#e4f4fa"), path("M18 88Q29 82 40 88V126H18Z", b), path("M20 94Q28 88 38 94", "none", stroke=c, sw=1.6), path("M32 102C36 110 38 114 35 119C32 121 28 119 28 114Z", "#cfeaf6"))
    k.add(path("M58 105H72L68 110H61ZM64 92V104H57ZM66 95V104H73Z", b), "".join(pen(((x, yy), (x + 3, yy - 3), (x + 5, yy), (x + 8, yy - 3), (x + 11, yy)), b, 1.1) for x, yy in ((44, 82), (54, 87))), star(66, 42, 6, "#f0a42c", stroke="#d8482c", sw=.8))
    tag(k, "Conquer Cancer", 122, "#1f52b8", x=131, y=133, size=18)
    k.over(lab(131, 142, "CONQUER CANCER COALITION OF MASSACHUSETTS", 6, "#b8302c", 122, SANS, "700", style="italic"))
    k.over(path("M198 123H214L217 120L222 123L220 127L224 131L229 132L228 128L231 131L229 136L223 135L220 138L217 134H198Z", "#b8302c"), path("M208 133C202 129 203 124 206 124.6L208 126.6L210 124.6C213 124 214 129 208 133Z", WHITE))


@ma("Cure Breast Cancer")
def cure(k):
    base(k, "BC", "#d6e4e4", red="#d23a26", dots="#1c2224")
    k.add(put(ribbon("#efb4cc", "#e098b8"), (-19, -38, 38, 76), 45, 82, h=98), lab(44, 91, "Cure", 27, "#1f52b4", 49, "'Apple Chancery','Brush Script MT',cursive", "700", style="italic"))
    tag(k, "Cure Breast Cancer", 146, "#1f5cb8", family=OLDSERIF)


@ma("Dr. Seuss")
def seuss(k):
    base(k, "DR")
    r = "#c8242c"
    k.add("".join(rect(x, y, w, 9, c, rx=1.4, stroke=INK, sw=1) + rect(x + 4, y + 2, 3, 5, WHITE) + rect(x + w - 8, y + 2, 2, 5, WHITE) for x, y, w, c in ((14, 108, 56, "#2f7a9c"), (18, 98.4, 50, r), (13, 88.8, 54, "#e0b03c"))))
    k.add(path("M41 62C32 54 20 54 12 58V84C20 80 32 80 41 87C50 80 62 80 70 84V58C62 54 50 54 41 62Z", "#fbfaf4", stroke=INK, sw=1.4), path("M41 62V87M18 63Q28 60 36 66M18 69Q28 66 36 72M18 75Q28 72 36 78M46 66Q54 60 64 63M46 72Q54 66 64 69M46 78Q54 72 64 75", "none", stroke=INK, sw=1))
    tag(k, "SeussInSpringfield.org", 149, INK, size=14, family=SANS, style=None)


@ma("Fallen Heroes")
def fallen(k):
    base(k, "FH")
    b, r, s = "#26336c", "#c8302c", "#23261c"
    k.add(circle(42, 78, 29, b, stroke=r, sw=2.4), clip(k, ins.wave(18, 56, 48, 44, .04, 0, 1, stars=True) + star(42, 80, 23, "#e0b83c"), "M22 78A20 20 0 1 1 62 78A20 20 0 1 1 22 78Z"), circle(42, 78, 20, "none", stroke=WHITE, sw=1))
    k.add(path("M30 94C28 88 32 84 34 78C33 74 36 70 40 71C43 72 43 76 41 78L46 82L52 82V85L44 86L42 88L46 94ZM52 96V72H54V96ZM49 73C49 69 57 69 57 73ZM48 94H58V97H48Z", s))
    k.add(ins.arc_text("MASSACHUSETTS", 23, 0, 5.2, WHITE, cx=42, cy=78, family=SANS, weight="700", span=108), ins.arc_text("FALLEN HEROES", 23.2, 180, 5.2, WHITE, cx=42, cy=78, family=SANS, weight="700", span=100, inside=True))
    tag(k, "Honor Their Sacrifice", 149, family=OLDSERIF, style=None, size=15)


def fighter(c=WHITE, ink="#c8301c"):
    """A firefighter bracing a hose, walking to the right; its box is (0, 0, 40, 52)."""
    o = path("M14 8C14 2 24 1 26 7L30 9H12ZM15 10H25C26 15 22 18 19 18C16 17 14 14 15 10Z", c, stroke=ink, sw=.6) + path("M12 19H25L28 24L38 18L40 21L28 30L25 28L26 36H11Z", c, stroke=ink, sw=.6) + path("M11 36H26L28 50H21L19 40L15 50H8Z", c, stroke=ink, sw=.6)
    return o + path("M34 22L44 16M30 26C20 30 10 26 6 34C2 42 6 46 0 52", "none", stroke=c, sw=2.6, cap="round") + path("M11 33H26M9 46H15M21 46H27", "none", stroke=ink, sw=1.2)


@ma("Firefighters Memorial")
def firefighters(k):
    base(k, "FF", "#eef8f8", "#1f4fb0", "#dc3a20", "#1c2224", mon=None)
    r = "#dc3a20"
    arm = path("M-10 -10C-11 -18 -15 -22 -19 -25C-12 -34 -6 -31 0 -35C6 -31 12 -34 19 -25C15 -22 11 -18 10 -10Z", r, stroke=INK, sw=2)
    k.add(g("".join(g(arm, 0, 0, 1, rotate=a) for a in (0, 90, 180, 270)) + rect(-14, -14, 28, 28, r) + g(fighter(), -21, -26, 1), 43, 77, .94))
    tag(k, "Firefighters Memorial", 148, "#dc4a2c", y=138, family=OLDSERIF, weight="400", size=16)


@ma("Fish and Wildlife")
def fish(k):
    base(k, "FW", k.lin([(0, "#5a74bc"), (.22, "#b4c4e4"), (.45, "#eef2fa"), (.8, "#e8eefa"), (.88, "#4a68b8"), (1, "#3f5cac")]), "#26307c")
    d = "#1d3a20"
    k.add(path("M4 132C4 92 14 58 36 44C46 36 58 30 66 34L62 42L68 46L56 56C54 78 40 102 38 132Z", k.lin([(0, "#3f7a34"), (.45, "#8fae3c"), (.7, "#e8c86c"), (1, "#e88a74")], 0, .2, 1, .6), stroke=d, sw=1.2), path("M4 118C6 84 18 56 38 44L62 34C46 42 28 58 20 84C16 98 14 110 14 124Z", "#2f6430", opacity=.7), "".join(circle(x, y, 1.5, "#ecdc6c") for x, y in ((14, 86), (18, 76), (22, 66), (29, 58), (36, 51), (12, 98), (20, 92), (26, 80), (32, 70), (40, 60), (10, 110), (18, 106), (26, 96), (34, 84))))
    k.add(circle(55, 41, 2.6, "#e8d05c", stroke=d, sw=.8), circle(55, 41, 1.1, INK), path("M46 46C50 54 50 58 46 62M58 45L67 45", "none", stroke=d, sw=1.2), path("M48 66L58 80C56 88 52 88 48 84L43 76Z", "#e8806c", stroke=d, sw=.8), path("M34 124C44 112 48 104 56 100C68 100 72 108 70 116C60 116 50 124 42 132Z", "#4a7a3c", stroke=d, sw=1), path("M40 126L60 104M44 128L68 110", "none", stroke=d, sw=.7))
    k.add(path("M2 146C6 130 18 136 24 128C32 138 40 122 48 130C56 124 60 134 72 128L80 146Z", "#eef4fc", stroke="#2f4ca4", sw=1), "".join(circle(x, y, r, "#2f56b4") for x, y, r in ((52, 120, 2), (60, 124, 1.6), (68, 121, 1.8), (30, 122, 1.4), (74, 116, 1.3), (12, 134, 2), (38, 134, 1.8), (62, 134, 1.6))))
    tag(k, "Preserve the Trust", 146, WHITE)


@ma("Freemasonry")
def masons(k):
    base(k, "MM", "#f3f4f5")
    k.add(put(clubs.freemason(INK, "G", "#f3f4f5"), (-30, -30, 60, 62), 42, 78, h=69))
    tag(k, "Freemasonry", 124, "#2a72c0", family=OLDSERIF, size=20)


@ma("Fresh and Local")
def fresh(k):
    base(k, "AG")
    o, d = "#e8842c", "#8a3f10"
    k.add(path("M46 42C54 44 60 70 58 96L44 96C40 76 42 56 46 42Z", "#ecc42c", stroke="#8a7414", sw=.8), path("M46 46V92M50 48V94M54 58V94", "none", stroke="#c89a1c", sw=.8), path("M46 36C40 50 40 80 48 104C38 96 34 70 42 50ZM58 62C62 78 56 98 50 108C64 104 72 88 70 74C66 82 62 84 60 84Z", "#4f9a34", stroke="#23501c", sw=.9))
    k.add(ellipse(35, 100, 23, 17, o), path("M35 84C28 86 24 96 28 116M35 84C42 86 46 96 42 116M35 84V117M33 84C18 82 10 98 16 111M37 84C52 82 60 98 54 111", "none", stroke=d, sw=1), path("M12 100A23 17 0 1 1 58 100A23 17 0 1 1 12 100Z", "none", stroke=d, sw=1), path("M33 85C32 80 34 77 37 75L40 78C37 80 37 83 37 85Z", "#4a7a2c", stroke="#23501c", sw=.8), circle(60, 110, 9.6, "#c8242c", stroke="#6a1014", sw=.9), path("M55 102L60 105L65 101M60 105V99", "none", stroke="#2f6a24", sw=1.8), circle(57, 107, 2, "#f08a80"))
    tag(k, "Choose Fresh & Local", 154, "#24346c", family=SANS, style=None, size=15)


@ma("Habitat and Heritage")
def habitat(k):
    base(k, "SL", "#e6e9e3")
    k.add(rect(13, 47, 56, 65, k.lin([(0, "#d8b45c"), (.5, "#a4ac54"), (1, "#5a8a44")])), put(ok_parks.buck(), (1920, 588, 405, 472), 43, 78, h=84))
    k.over(lab(151, 130, "HABITAT & HERITAGE", 11, "#4a2c18", 129, SANS, "700"), lab(151, 140, "Sportsmen's Land Trust", 11, "#2f6a34", 129, SANS, "700"))


@ma("Invest in Children")
def invest(k):
    base(k, "TC", "#e9edf6", "#2a34a0", sticker="#2434a0", ink=WHITE)
    b = "#2a3aa4"
    k.add(rect(4, 126, 292, 24, b), circle(40, 50, 7.4, "#f0b42c", stroke="#d8401c", sw=2), "".join(g(line(0, -10, 0, -15, "#d8401c", 1.8, cap="round"), 40, 50, 1, rotate=a) for a in range(0, 360, 30)))
    k.add(circle(27, 73, 7, "#f2b8c4", stroke=b, sw=1.4), path("M21 68L18 62M24 66L22 60M27 65V59M31 66L33 61M34 69L38 65", "none", stroke=b, sw=1.3), path("M24 73.6Q27 77 31 73", "none", stroke=INK, sw=1), circle(25, 71, .9, INK), circle(29.4, 71, .9, INK))
    k.add(path("M27 80L20 84L13 90M34 84L42 78M13 90L9 88M13 90L10 94M42 78L46 75M42 78L45 81", "none", stroke=b, sw=1.6), path("M20 82H37L36 98H22Z", "#f0c02c", stroke=b, sw=1.4), path("M22 98H37L41 108H32L30 103L27 109H18Z", "#c8302c", stroke=b, sw=1.4), path("M22 109L20 120L15 121M37 108L42 118L47 116", "none", stroke=b, sw=1.8))
    k.add(circle(60, 69, 7.4, "#a8644c", stroke=b, sw=1.4), "".join(circle(60 + x, 69 + y, 2.6, b) for x, y in ((-7, -3), (-4, -7), (0, -8.6), (4, -7), (7, -3))), path("M57 70Q60 74 64 70", "none", stroke=INK, sw=1), path("M60 77L51 98H70Z", "#4fae3c", stroke=b, sw=1.4), path("M58 82L49 78L45 82M63 82L71 78L75 80M71 78L73 74M57 98L53 114L48 115M65 98L68 113L73 112", "none", stroke=b, sw=1.7))
    k.over(lab(152, 141, "Invest in Children", 17, WHITE, 143, "'Marker Felt','Comic Sans MS','Bradley Hand',cursive", "400"))


@ma("Martha's Vineyard")
def vineyard(k):
    base(k, "MV")
    k.add(rect(11, 36, 66, 81, "#2f9fb0"), path("M24 58L30 50L36 52L44 49L38 55L32 57L28 63Z", WHITE, stroke=INK, sw=.6), path("M43 52V66M50 52V66M39 58H47", "none", stroke=INK, sw=1), path("M34 63H56L58 69H32Z", WHITE, stroke=INK, sw=.8), "".join(rect(x, 64.6, 3, 2.8, INK) for x in (37, 42, 47, 52)), path("M23 70H66L69 77H20Z", INK), path("M21 77H68L67 92H21Z", WHITE), path("M21 90L36 92V78H52V94L67 92L65 100L52 99L21 95Z", INK), path("M20 77H69", "none", stroke=INK, sw=1), path("M22 104Q32 98 44 104T66 103M26 109Q38 102 48 108T62 108", "none", stroke="#bfe4ea", sw=1.6))
    tag(k, "Martha's Vineyard", 135, "#2a72b8", family=OLDSERIF, size=17)


@ma("Massachusetts Animal Coalition")
def animals(k):
    base(k, "SN", "#dfe2f1", "#3f3a94", "#b0202c", ink="#a4a4e0")
    k.add(rect(7, 16, 64, 88, "#e4e8f8"), "".join(rect(7 + (i % 16) * 4 + (i // 16 % 2) * 2, 16 + i // 16 * 3.6, 2, 1.8, "#5a68b8") for i in range(16 * 24)), rect(7, 103, 64, 22, "#1f6a34"))
    k.add(circle(39, 72, 27, "#e08038"), path("M20 103C20 90 22 82 30 76C26 72 24 66 28 62C26 56 30 52 35 55C40 52 46 54 47 60C52 60 54 66 50 70C54 80 58 92 58 103Z", "#15151a"), path("M10 103C12 96 10 88 14 84L15 80L19 84L23 81L23 88C27 94 26 100 26 103ZM52 103C52 96 54 90 56 88L56 83L59 86L63 84L63 89C67 94 66 100 66 103Z", "#15151a"), path("M31 76Q39 80 48 75", "none", stroke="#3f4ab0", sw=1.8), circle(47, 77, 1.4, "#d8dce8"))
    tag(k, "I'm Animal Friendly", 127, "#4a44a0", y=130, family=OLDSERIF, weight="400", size=16)
    k.over(lab(158, 139, "Massachusetts Animal Coalition", 7, "#4a44a0", 72, SANS, "700"), ellipse(117, 136.6, 5, 3, "#4a44a0"))


@ma("Nantucket Island")
def nantucket(k):
    base(k, "NI", "#e9ebec")
    c = "#2f86c8"
    k.add(path("M52 51C55 50 57 54 57 58C61 70 68 82 74 92C78 98 76 103 68 104C54 104 44 106 34 102C24 100 20 96 14 95L15 91C24 92 30 92 38 89C46 86 52 82 57 76C60 70 56 60 52 51Z", c), path("M16 104C26 96 40 94 54 96C62 97 66 100 65 102C58 107 44 106 34 105C28 105 24 107 20 110L14 109Z", c, stroke="#e9ebec", sw=1.4), path("M58 80L62 84M54 86L60 88", "none", stroke="#e9ebec", sw=1.6))
    tag(k, "Nantucket Island", 126, c, family=OLDSERIF, weight="400", size=17)


@ma("Olympic Spirit")
def olympic(k):
    base(k, "OS", "#e8ebf4", "#2a2a9c")
    k.add(rect(6, 121, 288, 29, "#1f2a9c"), "".join(lab(x, 74, c, 25, r, 18, SLABF, "900") for x, c, r in ((19, "U", "#c8242c"), (41, "S", "#c8242c"), (63, "A", "#c8242c"))))
    k.add(path("M35 91H47L43 114H39Z", "#b08a2c", stroke="#5a4414", sw=.8), path("M33 88H49V92H33Z", "#d8b44c", stroke="#5a4414", sw=.8), path("M41 88C32 86 34 80 40 76C40 80 44 80 46 77C50 82 48 87 41 88Z", "#e8702c"), "".join(path(f"M{41 + f * 13} 92C{41 + f * 24} 96 {41 + f * 22} 110 {41 + f * 8} 114", "none", stroke=c, sw=2.4) for f, c in ((-1, "#1f4fb0"), (1, "#2f8a3c"))))
    k.over(lab(149, 141, "Olympic Spirit", 21, WHITE, 116, "'Snell Roundhand','Brush Script MT','Apple Chancery',cursive", "700", style="italic"))


@ma("Overdose Awareness")
def overdose(k):
    base(k, "OA", "#e2e7e2")
    p = "#5a3a94"
    wing = "".join(path(f"M{-7 - i * .4} {-18 + i * 7}C{-20 - i} {-30 + i * 8} {-32 + i * 1.6} {-22 + i * 9} {-31 + i * 2.6} {0 + i * 8.4}C{-26 + i * 2} {-8 + i * 7} {-18 + i} {-10 + i * 7} {-8} {-8 + i * 7}Z", "#f2f4f2", stroke=INK, sw=1.1) for i in (4, 3, 2, 1, 0))
    k.add(path("M34 46A8.6 3 0 1 1 51.2 46A8.6 3 0 1 1 34 46Z", "none", stroke=INK, sw=1.2), g(wing, 42.6, 76, 1), g(wing, 42.6, 76, -1, 1), put(ribbon(p, "#46297c"), (-19, -38, 38, 76), 42.6, 87, h=68))
    k.add(g(lab(0, 0, "TEAM SHARING", 5, WHITE, 32, SANS, "700"), 38.5, 104, 1, rotate=-58))
    k.over(lab(151, 138, "OVERDOSE AWARENESS", 11.6, "#5a4a94", 143, SANS, "700"))


@ma("Pan-Mass Challenge")
def panmass(k):
    base(k, "PM", "#f4f4f4")
    r = "#dc3c30"
    k.add(circle(38, 76, 27.4, WHITE, stroke=INK, sw=1), circle(38, 76, 21.6, WHITE, stroke=r, sw=9), circle(38, 76, 16.6, "none", stroke=INK, sw=.8))
    k.add(ins.arc_text("PAN-MASS CHALLENGE", 19.8, 0, 5.6, WHITE, cx=38, cy=76, family=SANS, weight="700", span=190), ins.arc_text("CLOSER BY THE MILE", 19.8, 180, 4.8, WHITE, cx=38, cy=76, family=SANS, weight="700", span=130, inside=True))
    k.add(circle(30, 78, 5.4, "none", stroke=INK, sw=1.2), circle(46, 78, 5.4, "none", stroke=INK, sw=1.2), path("M30 78L34 70H42L46 78M34 70L38 78H30M42 70L38 78M41 67H45M32 69H36", "none", stroke=INK, sw=1.2), lab(38, 88, "SINCE 1980", 3.2, r, 16, SANS, "700"))
    tag(k, "Share the Road", 143, family=OLDSERIF, size=19)


@ma("Plymouth 400")
def plymouth(k):
    base(k, "PL", "#eceeec")
    b = "#2a78c4"
    k.add(path("M42 36L52 38L42 42ZM42 36V104", b, stroke=b, sw=1.2), path("M34 44H50C52 50 52 54 53 58Q42 54 31 58C32 54 33 50 34 44ZM30 60Q42 56 54 60C56 68 57 74 59 80Q42 74 25 80C28 74 29 68 30 60ZM18 78L28 74L26 94H17ZM66 78L56 74L58 94H67Z", b), path("M18 94C24 88 60 88 66 94L62 116H22Z", b), path("M42 84C46 84 47 88 46 92L45 95C52 97 55 101 55 116H29C29 101 32 97 39 95L38 92C37 88 38 84 42 84Z", "#eceeec"), path("M16 117H68", "none", stroke=b, sw=1))
    tag(k, "An American Story, A National Legacy", 158, "#2a72b8", size=11, y=138, family=OLDSERIF)


@ma("Registered Nurse")
def nurse(k):
    base(k, "RN")
    b, gd = "#263c94", "#a8893c"
    k.add(circle(42, 77, 31, WHITE, stroke=gd, sw=2.6), circle(42, 77, 20, gd, stroke=b, sw=1.2), path("M35 58H49V70H61V84H49V96H35V84H23V70H35Z", b), path("M42 64V94", "none", stroke="#d8bc6c", sw=2), path("M42 68C32 60 26 64 25 70C32 70 36 74 42 74C48 74 52 70 59 70C58 64 52 60 42 68Z", "#d8bc6c"), path("M42 76C50 78 48 83 42 84C36 85 37 89 42 90M42 76C34 78 36 83 42 84C48 85 47 89 42 90", "none", stroke="#d8bc6c", sw=1.6))
    k.add(ins.arc_text("REGISTERED", 23, 0, 7.4, b, cx=42, cy=77, family=SANS, weight="700", span=170), ins.arc_text("NURSE", 23, 180, 7.4, b, cx=42, cy=77, family=SANS, weight="700", span=80, inside=True))
    tag(k, "Advancing Health", 138, family=SANS, style=None, size=16)


@ma("State Police Association")
def police(k):
    base(k, "PS", "#e4e4ee", red="#d2402a", mon=None)
    r, b = "#d8403c", "#26305c"
    k.add("".join(rect(19 + i * 6.1, 38, 3.5, 78, r) for i in range(7)), rect(18, 38, 24, 37, b), "".join(star(21.4 + (i % 4) * 5.6 + (i // 4 % 2) * 1.4, 42 + i // 4 * 4.4, 1.5, WHITE) for i in range(32)))
    k.add(put(ribbon("#f0b0ac", "#e08a84"), (-19, -38, 38, 76), 53, 104, h=48), put(ribbon("#5a78c8", "#3f5aac"), (-19, -38, 38, 76), 53, 104, h=43))
    tag(k, "Protect and Serve", 129, "#3f72bc", family=OLDSERIF, size=17)


@ma("Striped Bass")
def striped(k):
    base(k, "SC", "#e9ece8")
    d = "#3a4a52"
    k.add(path("M60 62C46 58 28 66 20 82C14 96 18 108 30 112C36 112 40 108 42 104L56 110L72 112C64 106 62 100 62 92C56 96 48 98 42 98C38 92 46 82 56 78C62 74 64 70 60 62Z", k.lin([(0, "#6f7f7c"), (.5, "#a9bcc0"), (1, "#e4ecec")], 0, 0, .8, 1), stroke=d, sw=1), "".join(path(f"M{54 - i * 2} {66 + i * 2.6}C{40 - i} {68 + i * 3} {28 + i * 2} {80 + i * 3} {24 + i * 2.6} {100 + i * 1.6}", "none", stroke=d, sw=.8) for i in range(5)), path("M34 68L30 58L46 60ZM22 78L14 74L20 88Z", "#8a9a94", stroke=d, sw=.8), circle(55, 66, 1.7, INK), path("M60 62L64 58L62 68Z", "#c4d0d0", stroke=d, sw=.8), path("M46 84L54 92L46 92Z", "#8a9a94", stroke=d, sw=.7))
    small = path("M0 4C6 -1 14 0 19 3L24 0L23 4L25 8L19 5C14 9 6 9 0 4Z", "#9fb4ba", stroke=d, sw=.8)
    k.add(g(small, 21, 45, .9, rotate=-18), g(small, 33, 52, .7, rotate=8), g(small, 24, 124, .92, rotate=-14))
    tag(k, "Striped Bass Conservation", 114, "#2a66a8", y=134, size=11, family=OLDSERIF)
    tag(k, "Mass Environmental Trust", 80, "#2a66a8", y=142, size=8, family=OLDSERIF)


@ma("UMass")
def umass(k):
    base(k, "UM", red="#dc2a2c", dots="#1c2224")
    m = "#8a2438"
    k.add(path("M12 80C16 70 26 70 30 62C34 54 50 54 54 62C60 70 70 70 72 80C62 74 54 76 42 76C30 76 22 74 12 80Z", m, stroke=INK, sw=1), path("M22 76C28 71 36 71 42 71C50 71 56 71 62 76", "none", stroke="#d8b8bc", sw=1.2), path("M56 64C62 58 66 58 68 52C70 60 66 66 58 70Z", WHITE, stroke=INK, sw=.8), lab(42, 105, "UMASS", 23, m, 62, SLABF, "900", stroke=WHITE, sw=1.6), rect(12, 109, 60, 2.4, m))
    tag(k, "You were. You are. UMASS.", 158, "#a8304c", family=OLDSERIF, size=14, y=138)


@ma("Welcome Home")
def welcome(k):
    base(k, "WH", "#e6eae1", red="#b81c24", mon="MAR")
    y, d = "#e4cc6c", "#2f2a20"
    k.add(clip(k, rect(10, 38, 60, 100, "#a9d8d0") + "".join(circle(x, yy, r, "#3a6a3c") for x, yy, r in ((58, 60, 12), (68, 72, 12), (50, 52, 8), (12, 60, 8))) + path("M4 74L16 50H54L70 76Z", "#4a4a44", stroke=d, sw=.8) + rect(24, 40, 7, 13, "#a84a34", stroke=d, sw=.7) + "".join(path(f"M{x} 70V58L{x + 6} 51L{x + 12} 58V70Z", y, stroke=d, sw=.8) + rect(x + 3.4, 59, 5, 8, "#dfeaf0", stroke=d, sw=.8) for x in (13, 44)) + rect(10, 76, 56, 34, y, stroke=d, sw=.8) + "".join(line(10, 79 + i * 3, 66, 79 + i * 3, "#b89c44", .5) for i in range(10)) + "".join(rect(x, 80, 8, 14, "#dfeaf0", stroke=d, sw=.9) + rect(x - 3.4, 80, 3, 14, d) + rect(x + 8.4, 80, 3, 14, d) for x in (17, 52)) + rect(34, 78, 12, 30, WHITE, stroke=d, sw=.8) + rect(36, 84, 8, 24, "#b8302c") + path("M30 112H50L54 118H28Z", "#a4a49a", stroke=d, sw=.7) + "".join(circle(x, yy, 6, "#3f7a3a") for x, yy in ((14, 106), (24, 110), (58, 108), (66, 112))) + rect(10, 116, 60, 24, "#5a9a4c") + path("M8 122H72M8 130H72", "none", stroke=WHITE, sw=1.8) + "".join(path(f"M{11 + i * 5} 137V120L{12.6 + i * 5} 117L{14.2 + i * 5} 120V137Z", WHITE, stroke="#8a8e84", sw=.4) for i in range(12)), "M10 38H70V138H10Z"))
    tag(k, "Welcome Home", 118, "#1f4f94", family="'Cooper Black','Bookman Old Style',Georgia,serif", size=16, y=138)
