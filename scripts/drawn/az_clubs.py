"""Arizona's school, team and organization plates; the frame is in az.py. Team
and school marks are plain letters or generic shapes in the plate's colours."""

import math

import insignia as ins
from az import BLACK, CON, ITAL, T, paint, plate, az, saguaro
from fitted import fit
from greatlakes import INK, WHITE, ring, shield
from kit import OLDSERIF, SANS, SERIF, circle, ellipse, g, line, path, poly, rect, star
from lettering import lab

SQ = "'Eurostile','Bank Gothic','Helvetica Neue',Arial,sans-serif"
SLABF = "'Rockwell','Roboto Slab',Georgia,serif"


def planks(k):
    k.add("".join(rect(0, y, 300, 37, c) + rect(0, y + 36, 300, 1.8, "#120e0c") for y, c in ((0, "#3f342f"), (38, "#4a3f39"), (76, "#3a302b"), (114, "#443832"))))
    k.add("".join(path(f"M0 {y}C{60 + i % 40} {y - 3 + i % 5} {120 + i % 60} {y + 3 - i % 4} 180 {y}S260 {y + 2} 300 {y - 1}", "none", stroke=("#2a211d", "#6a5a50")[i % 2], sw=.7 + (i % 3) * .3) for i, y in enumerate(range(3, 150, 5))), ellipse(110, 60, 9, 3, "#1f1714"), ellipse(226, 98, 11, 3, "#1f1714"))
    k.add(path("M92 6L204 4L206 34L92 36Z", "#d8d4cc"), "".join(line(94 + (i * 29) % 108, 6 + (i * 7) % 28, 98 + (i * 29) % 108, 6 + (i * 7) % 28, "#8a8078", 1) for i in range(30)), circle(32, 19, 13, "none", stroke="#d8982c", sw=1.4), path("M20 14H44M20 24H44M32 6V32", "none", stroke="#d8982c", sw=.6), lab(32, 26, "FFA", 19, "#e0a02c", 38, SLABF, "800", stroke="#2a211d", sw=1.6))


plate("Arizona Agriculture", "#3f342f", planks, dict(fill="#4a403a", w=100, size=26, y=29, x=149, family="'Futura','Avenir Next Condensed','Arial Narrow',sans-serif", weight="600"), T("AGRICULTURE", 8, 126, fill="#d8982c", y=138, x=145, family=OLDSERIF, weight="400"), yr=dict(c=WHITE), num=dict(edge="#1a1412", x0=70, x1=280, y=46), bolts=True)


def redbird(k):
    """A crested redbird's head, a generic one, coming in from the left edge."""
    r, dk = "#9c1f40", "#141012"
    d = "M-4 22C24 26 48 44 58 64C66 76 68 88 64 98C56 104 46 100 40 104C34 112 32 120 26 126C24 116 14 112 4 108L-4 104Z"
    k.add(path(d, WHITE, stroke=WHITE, sw=7, join="round"), path(d, r, stroke=dk, sw=2.4, join="round"), path("M-4 38C14 40 30 50 38 62L10 56L-4 60ZM-4 72L16 74L24 82L-4 88Z", dk, opacity=.85), path("M22 72C30 66 40 66 48 70L58 88C48 94 40 92 34 86C28 84 24 80 22 72Z", dk), path("M42 78L60 74C68 82 70 90 66 98C60 90 50 86 42 86Z", "#f8b82c", stroke=dk, sw=1.6, join="round"), path("M42 88C50 90 58 94 60 102C52 104 46 98 42 92Z", "#f8b82c", stroke=dk, sw=1.6, join="round"), path("M28 66L46 72L40 76C34 76 30 72 28 66Z", WHITE), circle(39, 73, 1.8, INK))


plate("Arizona Cardinals", BLACK, redbird, dict(w=154, size=21, y=27), T("CARDINALS", 19, 154, y=141, weight="800"), num=dict(x0=84, y=42, h=64), bolts=True)


def coyote(k):
    """An angular coyote's head in patchwork colours."""
    t, dk = "#f0dcb4", "#1c1512"
    k.add("".join(rect(0, y, 300, h, "#f3dfae") for y, h in ((122, 2.4), (127, 7), (137, 3.4))), rect(80, 118, 140, 28, BLACK))
    k.add(path("M10 122L14 66L24 42L22 26L34 40L42 38L52 26L50 50L58 66L74 82L58 88L44 104L36 114L24 118Z", t, stroke=t, sw=4, join="round"), path("M10 122L14 66L24 42L22 26L34 40L42 38L52 26L50 50L58 66L74 82L58 88L44 104L36 114L24 118Z", t, stroke=dk, sw=2, join="round"),
          path("M34 42L52 30L49 52L58 67L72 82L56 86L42 102L32 92L28 66Z", "#c8601c", stroke=dk, sw=1.4), path("M42 60L54 74L48 84L38 76Z", "#7a2a1c", stroke=dk, sw=1.2), path("M22 30L32 42L26 54ZM30 96L42 104L32 114Z", "#5a3a7c", stroke=dk, sw=1.2), path("M16 74L24 70L26 84L16 90Z", WHITE, stroke=dk, sw=1), circle(22, 78, 2.4, INK), path("M12 120L20 108L26 116Z", INK), "".join(circle(x, y, 1, dk) for x, y in ((18, 98), (22, 102), (17, 106))))


plate("Arizona Coyotes", BLACK, coyote, dict(fill="#c8601c", w=150, size=22, y=29, weight="900"), T("COYOTES", 25, 118, fill="#c8601c", y=141, family="Impact,'Arial Black',sans-serif", weight="400"), yr=dict(c=WHITE), num=dict(x0=84, x1=286, y=40, h=66), bolts=True)
plate("Arizona Diamondbacks", "#060405", path("M20 40H66V106H52L14 90L16 82L14 74L20 66L18 54L22 48Z", "none", stroke="#2fb0b8", sw=1.8) + path("M12 92L34 44H56L70 92H54L52 82H38L34 92ZM42 72H50L47 58Z", "#a71930", stroke="#2fb0b8", sw=1.6) + path("M26 82L36 78L44 84L54 76L62 84", "none", stroke="#060405", sw=2),
      dict(fill="#a71930", w=137, size=25, y=30, family=SQ, edge="#2fb0b8"), T("DIAMONDBACKS", 22, 152, fill="#a71930", y=142, family=SQ, edge="#2fb0b8"), yr=dict(c=WHITE), num=dict(x0=88), rim=("#2fb0b8", 1))
plate("Arizona PBS", [(0, "#0f7fd0"), (1, "#0a4a94")], rect(0, 0, 72, 34, "#4a1040") + rect(72, 0, 156, 34, "#f0661c") + rect(220, 0, 80, 34, "#f8b41c") + path("M0 150V128L22 104L36 116L48 98L66 124L78 150Z", "#f8a01c") + path("M22 104L36 116L20 150H0V128ZM48 98L66 124L78 150H58Z", "#f07a1c") + lab(39, 62, "ARIZONA", 14, WHITE, 62, ITAL, "700") + circle(20, 72, 9, WHITE) + path("M14 72C14 66 22 64 24 70L26 74L24 76V80H16Z", INK) + circle(20, 71, 1.4, WHITE) + lab(49, 79, "PBS", 19, WHITE, 34, SANS, "800") + rect(7, 84, 64, .8, WHITE) + lab(39, 91, "ARIZONA STATE UNIVERSITY", 4, WHITE, 62),
      dict(w=136, size=25, y=28, weight="800"), [T("YOUR ARIZONA", 9.2, 67, x=117, y=134, family=ITAL), T("CONNECTION", 9.6, 60, x=183, y=134, fill="#f8c81c", family=ITAL, style="italic", weight="800")], num=dict(x0=84, y=44, h=64))


@az("Arizona Realtors Homes for All")
def realtors(k):
    b = "#9c4a26"
    paint(k, [(0, "#8fb0b4"), (.5, "#b4ccd0"), (.86, "#e6eeee"), (1, "#e6eeee")], rect(0, 124, 300, 26, b) + path("M16 90V46L42 26L68 46V90Z", WHITE) + saguaro(42, 90, 52, "#a4c0c4", arms=((.3, .66, -1), (.42, .76, 1)), w=.2) + lab(42, 101, "ARIZONA", 10, b, 52, SANS, "800") + lab(42, 110.6, "REALTORS®", 9, b, 58, SANS, "800"),
          dict(fill=b, w=150, size=24, y=30, weight="500"), None, T("HOMES FOR ALL", 13, 150, y=141, weight="600"), dict(fill="#6a3018", x0=88, y=42, h=64), False, (b, 2.4))


def bull(k):
    rope = "#4a3f36"
    k.add("".join(path(d, "none", stroke=rope, sw=5, cap="round") + path(d, "none", stroke="#f6ead8", sw=2.6, cap="round") + path(d, "none", stroke=rope, sw=2.8) .replace('/>', ' stroke-dasharray="1.6 3"/>') for d in ("M0 16C16 26 30 30 46 32C60 34 64 24 58 20C52 18 50 28 58 32L70 34", "M224 28C232 18 240 22 236 30C230 36 222 34 230 30C244 26 252 34 270 32", "M2 132C30 136 60 132 106 132", "M192 132C230 134 262 130 298 134")))
    o, dk = "#e0702c", "#3f3530"
    k.add(path("M8 56C14 46 30 42 42 42C56 42 70 46 74 56C76 70 78 86 74 98C60 104 24 104 8 98C4 86 4 70 8 56Z", "#f3cf9c", stroke=dk, sw=1.6), "".join(path(f"M41 84L{41 + 34 * math.cos(math.radians(a)):.1f} {84 + 38 * math.sin(math.radians(a)):.1f}L{41 + 34 * math.cos(math.radians(a + 12)):.1f} {84 + 38 * math.sin(math.radians(a + 12)):.1f}Z", o) for a in range(184, 356, 24)), path("M8 78H74L73 96C56 102 26 102 9 96Z", dk), lab(17, 91, "2", 13, "#f3cf9c", 8, SLABF), lab(66, 91, "5", 13, "#f3cf9c", 8, SLABF))
    k.add(path("M22 88C20 76 26 66 38 66C48 62 56 64 60 72L66 70L64 78L58 82C56 90 58 96 62 102H56L50 92H38L34 104H28L30 92Z", "#1c1614", stroke="#f3cf9c", sw=.8), path("M36 68L34 54L30 46L38 48L44 38L48 44L44 50L48 60L52 68L46 80H42L43 70Z", "#1c1614", stroke="#f3cf9c", sw=.6), path("M34 44L52 40L48 36L42 34L38 38Z", "#1c1614"))


plate("Arizona Rodeo", [(0, "#7fc4b8"), (.2, "#dcebdc"), (.4, "#fdf6e0"), (.62, "#fbe0b4"), (1, "#f07a6a")], bull, dict(fill="#2f8a80", w=140, size=23, y=28, family=SLABF, weight="800"), T("RODEO", 16, 64, fill="#5a463c", y=138, weight="800"), yr=dict(c="#6a5a50"), num=dict(fill="#5a3a2c", x0=86, y=44, h=64))


def matrix(k):
    k.add("".join(rect(x, 0, 6 + x % 5, 150, "#0c4a1c", opacity=.35) for x in range(4, 300, 23)))
    cols = ("#1f8a3a", "#0f5a24", "#3fc85a", "#176a2c", "#8fe04a")
    d = {c: "" for c in cols}
    for i in range(34):
        x = 5 + i * 8.9
        size = (5.4, 6.4, 8.6)[(i * 7) % 3]
        rows = "".join(f'<tspan x="{x:.1f}" y="{y:.0f}">{(i * 5 + j * 3 + i * j) % 2}</tspan>' for j, y in enumerate(range(4 + (i * 3) % 8, 150, int(size + 2))) if (i * 13 + j * 7) % 11 > 1)
        d[cols[(i * 3) % 5]] += f'<text font-size="{size}">{rows}</text>'
    k.add("".join(f'<g fill="{c}" font-family="Menlo,Consolas,monospace" font-weight="700" opacity=".85">{t}</g>' for c, t in d.items()))


plate("Arizona Science Center", "#050c07", matrix, dict(w=112, size=17, y=24, edge="#050c07", ew=3), T("ARIZONA SCIENCE CENTER", 10.4, 150, y=133, edge="#050c07", ew=3), yr=dict(c="#8fc49a", ink=WHITE), num=dict(edge="#050c07", ew=2.4, x0=24, x1=276, y=42, h=64), bolts=True)


def trident(c, edge, w=1.0):
    """A plain three-tined fork with flared points, 48 wide and 108 tall, centred."""
    d = "M0 -54L6 -40L4 -18L4 0C14 -2 18 -10 17 -20L13 -28L22 -46L25 -28L24 -10C22 6 12 12 5 13L8 20L5 26L7 34L3 40L0 54L-3 40L-7 34L-5 26L-8 20L-5 13C-12 12 -22 6 -24 -10L-25 -28L-22 -46L-13 -28L-17 -20C-18 -10 -14 -2 -4 0L-4 -18L-6 -40Z"
    return path(d, c, stroke=edge, sw=3, join="round") + path("M0 -46L2 -38V14H-2V-38ZM-4 24L4 28L-3 34", "none", stroke=edge, sw=1.4) if edge else path(d, c)


plate("Arizona State University", BLACK, g(trident("#8c1d40", "#ffb21c"), 43, 70, .98) + g(trident("#8a8987", None), 150, 78, 1.12), dict(body="Arizona", fill="#f8a82c", w=88, size=23, y=24, weight="800"), T("Arizona State University", 11.4, 145, fill="#f8a82c", y=126, weight="800"), yr=dict(c="#f8a82c"), num=dict(edge=BLACK, ew=2, x0=78, x1=286, y=40, h=64), bolts=True)
plate("Barrett-Jackson Auto Auction", BLACK, rect(20, 0, 20, 150, "#d41446") + rect(45, 0, 22, 150, "#d41446") + rect(0, 55, 86, 28, BLACK) + g(lab(0, 0, "Barrett-Jackson", 17, "#d41446", 70, "'Brush Script MT','Snell Roundhand',cursive", "700", stroke=WHITE, sw=2.2) + path("M-30 5C-8 1 16 0 36 2", "none", stroke=WHITE, sw=1), 43, 73, rotate=-3), dict(w=109, size=22, y=30, weight="600"), T("BARRETT-JACKSON", 25, 145, y=137, family=CON), num=dict(x0=94, y=42, h=64), bolts=True)
plate("Boy Scouts of Arizona", "#cfdff4", path("M0 26L40 22L70 34L110 48L160 36L210 40L250 24L300 10V150H0Z", "#c0d5f0") + path("M0 64L50 58L100 72L150 84L200 62L240 40L300 26V150H0Z", "#a9c6ea") + path("M0 110L70 100L130 106L200 92L260 100L300 88V150H0Z", "#8fb4e0") + path("M0 130L80 118L160 126L300 112V150H0Z", "#7fa8d8") + fit("badges.scout_fleur", 34, 77, h=72, line_c="#e0202c", eagle="#1c5ab0"), dict(fill="#2a2430", w=96, size=25, y=30, family=OLDSERIF, weight="400"), T("BOY SCOUTS OF AMERICA", 14.6, 168, fill="#2a3a5c", y=139.6, family=OLDSERIF, weight="400", x=153), yr=dict(c=INK), num=dict(fill="#1c3a6c", x0=82), bolts=True)


def archer(k):
    c = "#3f6ab8"
    k.add(g(path("M-60 60C-52 30 -30 16 -6 14C4 0 20 -8 34 -10L36 -18L42 -10C54 -6 62 6 66 18L60 24L50 14C44 18 40 26 42 36L56 44L52 52L36 46C30 54 20 56 10 56L24 72H12L-4 56C-20 54 -34 60 -40 72H-50C-48 60 -40 46 -30 40C-44 40 -52 50 -60 60Z", c), 170, 80, 1.05), g(path("M-12 12C-14 -4 -10 -18 0 -24C-6 -32 0 -42 8 -40C16 -38 16 -28 10 -24L14 -16L44 -18V-12L16 -8L14 12Z", c) + path("M-20 -14L48 -16M44 -52C62 -36 62 4 44 18M44 -52L-10 -16L44 18", "none", stroke=c, sw=2.4), 160, 74, 1.05))


plate("Diné College Warriors", "#0f56a4", lambda k: archer(k) or k.add(path("M12 88A30 30 0 1 1 62 88", "none", stroke="#f8c81c", sw=1.8), circle(37, 74, 21, "none", stroke="#f8c81c", sw=1.4), path("M37 52L48 84L41 82L43 90H31L33 82L26 84Z", INK, stroke="#8a8d94", sw=.8), path("M37 56L40 78L34 78Z", "#5a5d64"), path("M10 86L24 100M64 86L50 100M8 92L18 104M66 92L56 104M30 104L44 104", "none", stroke="#f8c81c", sw=3, cap="round"), ins.arc_text("Diné College", 27, -8, 11, "#f8c81c", span=172, cx=37, cy=72, family=OLDSERIF)),
      dict(fill="#f8c81c", w=156, size=24, y=30, weight="600"), T("DINÉ COLLEGE", 17, 136, fill="#f8c81c", y=139, family=ITAL, weight="600"), yr=dict(c="#f8c81c"), num=dict(x0=84, y=42, h=64))
plate("Fiesta Bowl", "#050505", "".join(g(path("M-7 -20C-9 -36 -4 -44 0 -52C4 -44 9 -36 7 -20Z", c, stroke="#050505", sw=1.4), 22, 72, rotate=a) for a, c in zip(range(-20, 210, 23), ("#f8b81c", "#f0661c", "#f8e02c", "#f0661c", "#f8b81c", "#f8e02c", "#f0661c", "#f8b81c", "#f0661c", "#f8e02c"))) + "".join(circle(22 + 24 * math.cos(math.radians(a)), 72 + 24 * math.sin(math.radians(a)), 7, "#c8202c") for a in range(0, 360, 36)) + circle(22, 72, 23, "#c8202c") + circle(22, 72, 16, "#f0661c", stroke="#050505", sw=2) + circle(22, 72, 8, "#f8b81c", stroke="#050505", sw=2) + circle(22, 72, 3, "#c8202c"),
      dict(w=122, size=22, y=29, weight="600"), T("Fiesta Bowl", 21, 118, fill="#e0202c", y=138, family=SLABF, weight="800", style="italic"), num=dict(x0=88, y=42, h=64))


def girl_scouts(k):
    gr = "#0f9a4a"
    def profile(c=WHITE):
        """A long sweep of hair and a face looking right."""
        return path("M-16 34C-6 24 0 14 0 2C-2 -8 2 -18 12 -22C8 -16 10 -12 14 -8L18 -1L14 1L15 6L10 8C10 12 8 14 4 14C2 24 -6 32 -16 34Z", c)
    k.add(rect(2, 2, 296, 146, "none", stroke="#9a9ca0", sw=.8, rx=9), fit("motifs.trefoil", 38, 65, w=70, c=gr), g(profile(), 26, 62, .92), g(path("M-19 36C-7 26 -3 14 -3 2C-5 -8 -1 -18 9 -25L14 -22L16 -8L18 14L4 16Z", gr) + profile(), 45, 68, .86), fit("motifs.trefoil", 240, 13, w=36, c=gr), fit("motifs.trefoil", 222, 5, w=16, c=gr), fit("motifs.trefoil", 292, 30, w=20, c=gr), rect(0, 107, 300, 14, gr))


plate("Girl Scouts", "#fefefe", girl_scouts, dict(fill="#0f9a4a", w=132, size=25, y=26, weight="500"), [T("Building girls of courage, confidence and character.", 8.6, 226, y=117, family=ITAL, weight="600"), T("GIRL SCOUTS", 10.6, 75, fill=INK, y=134, weight="800")], yr=dict(c=INK, fill=WHITE), num=dict(fill="#0f7a3c", x0=84, y=40, h=60))
plate("Grand Canyon University", "#5b2a8c", path("M22 60C30 50 44 46 54 44L52 36L58 44L60 36L62 46L70 50L64 54C62 60 64 64 72 66L62 66L56 60C48 62 40 60 34 62L20 70L30 60L16 64Z", WHITE) + lab(37, 95, "GCU", 27, WHITE, 57, SQ, "800", stroke=WHITE, sw=1.4), dict(w=146, size=17, y=24, weight="800"), [T("GRAND CANYON", 13, 147, y=130, style="italic", weight="800", x=148), T("U N I V E R S I T Y", 8.6, 112, y=140, weight="500", x=150)], num=dict(x0=84, y=42, h=62), bolts=True)


def habitat(k):
    k.add(path("M0 30L34 24L68 30L66 38L36 31L0 38Z", "#0f8ab0"), path("M0 27L34 21L70 27L68 35L36 28L0 35Z", WHITE))
    for x, y, s, r in ((52, 52, 1.15, 14), (26, 44, 1.2, 4), (6, 54, 1.0, -8)):
        body = circle(0, -8, 5, WHITE) + path("M-14 -14L-5 0H5L16 -16L19 -13L8 8V24L14 48H8L0 26L-8 48H-14L-6 24V8L-17 -11Z", WHITE)
        k.add(g(g(body.replace(WHITE, "#0f8ab0"), 1.6, 2) + body, x, y, s, rotate=r))


plate("Habitat for Humanity", "#0fb0dc", habitat, dict(w=146, size=18, y=25, edge="#0f8ab0"), T("Habitat for Humanity", 14.6, 164, y=130, family=ITAL, weight="800"), num=dict(x0=88, y=40, h=66))
plate("Italian American Heritage", "#1c3fa4", rect(0, 0, 300, 33, "#151a4c") + rect(0, 33, 300, 1.4, WHITE) + rect(0, 118, 300, 32, "#1f4488") + "".join(path(f"M{x} 150V{y}H{x + 17}V150H{x + 13}V{y + 12}A4.5 4.5 0 0 0 {x + 4} {y + 12}V150Z", "#6f8ab8", .8) for x, y in ((44, 128), (62, 128), (80, 128), (98, 128), (116, 128), (134, 128), (152, 128), (170, 128))) + path("M8 124L24 114L40 124V148H8ZM196 148V130C204 122 232 122 242 130V148Z", "#a89a7a") + path("M246 140C260 128 280 128 298 124M250 148V132M270 148V128M290 148V126", "none", stroke="#9ab8d8", sw=1.4) + rect(60, 118, 180, 14, "#1c3f94", opacity=.8) +
      ring(39, 73, 35, WHITE, WHITE, "#1c2a5c", "NATIONAL ITALIAN AMERICAN", "FOUNDATION", inner=23, size=5.6, rim="#8a7a4a", spans=(214, 92)) + shield(39, 73, 32, 34, WHITE, "#8a7a4a", 1.4, path("M-15 -14H15V-5H-15Z", "#1c2a7c") + star(-9, -9.4, 3, WHITE) + star(0, -9.4, 3, WHITE) + star(9, -9.4, 3, WHITE) + path("M-15 -4H-5V13C-10 11 -15 6 -15 2Z", "#1f8a3c") + path("M15 -4H5V13C10 11 15 6 15 2Z", "#c8202c") + rect(-4, -4, 8, 19, "#e4e0d4")), dict(w=137, size=23, y=28), T("ITALIAN - AMERICAN HERITAGE", 8.8, 159, y=128, edge="#1c2f6c", ew=1.6), num=dict(x0=86, y=44, h=62))
G_ = "#efe6a4"
plate("Masonic Fraternity", "#b9d8ea", path("M34 136C60 124 100 122 124 112L138 98L146 74L152 84L164 100L190 102L226 114L252 118L284 132V150H34Z", "#7fb8dc") + saguaro(20, 41, 38, "#241f5c", arms=((.4, .66, -1), (.44, .76, 1)), w=.2) + g(path("M0 -46C4 -46 6 -42 5 -38L40 32H28L3 -22L0 -16L-3 -22L-28 32H-40L-5 -38C-6 -42 -4 -46 0 -46ZM-38 -6H-28L0 18L28 -6H38L0 30Z", G_, stroke="#c8bc7a", sw=.6), 145, 72, 1.0) + fit("clubs.freemason", 37, 120, h=27, c="#241f5c") + fit("clubs.freemason", 264, 120, h=27, c="#241f5c"), dict(fill=G_, w=176, size=25, y=27, family=OLDSERIF, edge="#5a5a4a", ew=1.4), T("FREEMASON", 17, 160, fill=G_, y=134, family=OLDSERIF, edge="#5a5a4a", ew=1.4, x=151), yr=dict(c=WHITE), num=dict(fill="#241f5c", x0=40, x1=262, y=38, h=62), bolts=True)
plate("Mavericks Community Impact", "#fefefe", path("M4 143C30 136 50 138 70 130C90 126 104 122 118 126C130 120 144 118 158 124C172 126 188 128 204 134C220 130 236 138 254 138L286 143Z", INK) + saguaro(277, 143, 37, INK, arms=((.36, .66, -1), (.42, .74, 1)), w=.2), dict(fill=INK, w=137, size=24, y=31, weight="600"), yr=dict(c="#5a5a5c"), num=dict(fill=INK, x0=32, x1=268, y=44, h=64))


def compass_seal(k):
    c = "#4a86b8"
    k.add(rect(0, 0, 300, 150, k.rad([(0, "#2a6498"), (1, "#1a4474")], .5, .5, .7)), circle(270, 90, 44, "none", stroke=c, sw=3, opacity=.6), circle(270, 90, 50, "none", stroke=c, sw=1, opacity=.6), g("".join(g(path(f"M0 -{n}L7 -7L0 0Z", c) + path(f"M0 -{n}L-7 -7L0 0Z", "#2f6a9c"), rotate=a) for a, n in ((45, 44), (135, 44), (225, 44), (315, 44), (0, 74), (90, 74), (180, 74), (270, 74))), 270, 90, opacity=.8))
    k.add(ring(41, 67, 34, "#1f4f84", "#1f4f84", WHITE, "MIDWESTERN", "UNIVERSITY", inner=22, size=8.6, rim=WHITE, spans=(140, 130), family=OLDSERIF), path("M24 76H58L54 82H28ZM30 74C28 66 34 62 41 60C48 62 54 66 52 74", WHITE), "".join(circle(x, y, 3, WHITE) for x, y in ((30, 62), (36, 58), (46, 58), (52, 62), (41, 55))))


plate("Midwestern University", "#1f4f84", compass_seal, dict(w=150, size=25, y=30, family=OLDSERIF, weight="600"), T("MIDWESTERN UNIVERSITY", 14, 210, y=127, family=OLDSERIF, weight="600"), num=dict(x0=86, y=42, h=62), bolts=True)
AXE = "M8 54C10 64 10 82 6 92C14 90 60 92 76 104C82 90 82 68 78 54C60 62 24 62 8 54Z"
plate("Northern Arizona University", "#0c1a44", path("M30 24C60 38 200 36 250 6L268 4C286 50 280 120 262 150H246C210 122 140 108 66 116L64 108C140 98 214 110 250 138C268 100 270 50 256 18C200 44 70 46 32 34Z", "#1f3068") + path(AXE, "#0c1a44", stroke="#f8b82c", sw=3.4, join="round") + lab(43, 86, "NAU", 21, WHITE, 60, SQ, "800", stroke=WHITE, sw=1), dict(fill="#f8b82c", w=154, size=22, y=29, weight="800"), T("LUMBERJACKS", 11.4, 121, fill="#f8b82c", y=135, family=SQ), yr=dict(c=WHITE), num=dict(x0=98, y=42, h=64))
plate("Phoenix Mercury", "#040405", circle(36, 70, 29, WHITE) + circle(36, 70, 27, "#4a2a8c") + path("M36 43A27 27 0 0 1 58 86C40 92 24 84 22 68C22 56 28 46 36 43Z", "#f0661c") + lab(37, 84, "m", 48, WHITE, 42, SERIF, "900", style="italic"), dict(w=140, size=26, y=30, family=SQ, edge=WHITE, ew=.5), T("PHOENIX MERCURY", 12, 151, y=138, family=SQ), num=dict(x0=88))
plate("Phoenix Raceway", "#050505", "".join(poly([(x + 32, 0), (x + 32 + w, 0), (x + w - 14, 150), (x - 14, 150)], c) for x, w, c in ((-8, 5, "#f8d048"), (0, 5, "#f8d048"), (12, 7, "#e0302c"), (23, 7, "#e0302c"), (36, 22, "#0f74c4"))), dict(w=108, size=20, y=26, weight="700", edge=WHITE, ew=.4), T("NASCAR", 21, 83, y=140, family=SQ, weight="800", style="italic", edge=WHITE, ew=.6), num=dict(x0=90, y=42, h=62), bolts=True)
plate("Phoenix Rising FC", "#040405", path("M4 84C4 60 20 54 22 34C28 38 30 44 28 50C36 48 38 42 38 36C46 44 48 52 44 58C54 56 58 58 58 72C60 88 48 102 30 102C14 102 4 94 4 84Z", "#e8242c") + path("M22 72L31 66L40 72L36 82H26ZM31 58V66M14 74L22 72M48 74L40 72M24 92L26 82M38 92L36 82", INK, stroke=INK, sw=2.4, join="round") + path("M10 82L14 90L20 96M52 82L48 90L42 96", "none", stroke=INK, sw=2.4), dict(w=136, size=22, y=30), T("PHOENIX RISING FC", 11.4, 154, y=138, family=SQ), num=dict(x0=84))
plate("Phoenix Suns", "#201c1a", "".join(poly([(43 + 28 * math.cos(math.radians(a - 12)), 73 + 28 * math.sin(math.radians(a - 12))), (43 + 40 * math.cos(math.radians(a)), 73 + 40 * math.sin(math.radians(a))), (43 + 28 * math.cos(math.radians(a + 12)), 73 + 28 * math.sin(math.radians(a + 12)))], "#f8a41c") for a in range(-160, 100, 26)) + "".join(path(f"M{40 - i * 6} {82 + i * 5}L{-2} {92 + i * 9}L-2 {99 + i * 9}L{44 - i * 4} {90 + i * 3}Z", "#f8a41c") for i in range(3)) + circle(43, 73, 28, "#f8a41c") + circle(43, 73, 25, "#e8661c", stroke=INK, sw=1.6) + path("M20 64C34 62 52 66 66 82M30 52C46 56 58 66 64 86M48 49C40 60 36 78 42 97M22 86C34 78 50 76 66 66", "none", stroke=INK, sw=1.8), dict(w=120, size=21, y=27, family=SQ, edge=WHITE, ew=.6), T("PHOENIX SUNS", 16, 118, y=139, family=SQ, style="italic", weight="800"), num=dict(x0=90, y=42, h=64))
plate("Rotary International", "#1c4a94", rect(0, 0, 300, 33, "#f8a81c") + fit("motifs.gear_wheel", 39, 74, h=60, gold="#f8a81c", dk="#1c4a94"), dict(fill="#1c4a94", w=136, size=23, y=28), T("SERVICE ABOVE SELF", 13, 160, y=134, family=ITAL, weight="600"), yr=dict(c="#1c4a94"), num=dict(x0=88, y=46, h=62))


def golfers(k):
    k.add("".join(ellipse((i * 83) % 300, 46 + (i * 17) % 50, 50, 5, c, .4) for i, c in enumerate(["#f8b86a", "#c85a7a", "#f8d08a"] * 6)), circle(160, 128, 26, "#fbf0b0"), circle(160, 128, 40, "#f8c84a", .4), path("M0 116L30 108L60 116L96 104L124 112L160 122L190 112L224 100L250 108L300 118V140H0Z", "#2a1f1c"), rect(0, 128, 300, 22, "#3f8a3a"), line(279, 84, 279, 128, "#17110f", 1.8), path("M279 84L292 88L279 96Z", "#17110f"))
    c, d = "#6a5a68", "#a89098"
    man = circle(12, 6, 6.4, c) + rect(9, 8, 6, 8, c) + path("M4 3C6 -3 18 -3 20 3L26 4H4Z", c) + path("M4 14C10 10 18 12 22 18L26 40L22 58L26 96H16L14 62L10 96H0L6 56Z", c) + path("M-10 44L32 34L36 42L-6 54Z", d) + path("M-10 44L-18 40M-10 47L-19 46M-9 51L-17 54", "none", stroke=d, sw=2)
    k.add(g(man, 58, 28, 1.08), g(man, 20, 64, .72))


plate("Southwest PGA", [(0, "#6a4a9c"), (.3, "#a0508a"), (.55, "#f0822c"), (.85, "#f8a83a"), (1, "#f8b84a")], golfers, dict(fill="#f8c04a", w=132, size=23, y=22, family=OLDSERIF), T("GAME OF A LIFETIME", 13.6, 163, fill="#f8c81c", y=137, family=OLDSERIF, x=148), yr=dict(c="#2a1f3c"), num=dict(edge="#4a2a3c", x0=94, y=38, h=58), bolts=True)
FIG = "".join(g(circle(0, -8, 2.4, WHITE) + path("M-5 -7L-1 -3H1L5 -7L6 -5L2 0V6H-2V0L-6 -5Z", WHITE), rotate=a) for a in range(0, 360, 72))
plate("Special Olympics Arizona", BLACK, ring(43, 67, 33, "#d8242f", "#d8242f", WHITE, "SPECIAL OLYMPICS", "PLAY UNIFIED", inner=21, size=7.2, spans=(180, 126), family=SANS) + g(FIG, 43, 67, 1.3) + g(FIG, 200, 126, .86), dict(w=88, size=16, y=21), [T("Special Olympics", 11, 98, x=133, y=124, style="italic", weight="800", family=ITAL), T("Arizona", 7.4, 27, x=169, y=132, style="italic", family=ITAL, weight="500")], num=dict(x0=90, y=40, h=62), bolts=True)


def forty_eight(k):
    c = "#d0785a"
    k.add(path("M12 32H64V106H50L8 88L12 76L8 66L14 58L10 46L14 40Z", c), "".join(lab(38, y, t, z, "#1c1a1a", w, "Impact,'Arial Black',sans-serif", "400") for t, y, z, w in (("STATE", 50, 20, 50), ("FORTY", 69, 20, 50), ("EIGHT", 88, 20, 50))))


plate("State Forty Eight", BLACK, forty_eight, dict(fill="#d0785a", w=150, size=26, y=31, family="'Futura','Avenir Next','Helvetica Neue',sans-serif", weight="500"), T("STATE FORTY EIGHT", 10.4, 155, fill="#d0785a", y=139, family="'Futura','Avenir Next','Helvetica Neue',sans-serif", weight="500"), yr=dict(c=WHITE), num=dict(x0=82, y=42, h=64))
WORLD = ("M22 20L52 14L70 18L62 30L70 38L58 46L52 58L44 52L36 38L24 30Z", "M62 66L78 70L90 84L78 104L72 120L66 108L64 90L56 78Z", "M124 30L136 20L150 24L152 34L136 38L126 40Z", "M122 50L144 44L164 50L176 62L166 74L160 96L150 104L144 86L132 76L120 66Z", "M152 34L156 16L190 10L240 14L272 22L262 34L250 38L246 50L234 58L232 70L222 60L210 54L204 68L194 54L176 56L164 46Z", "M236 78L252 82L262 80L256 86L240 84Z", "M236 100L252 92L268 98L270 112L256 116L238 112Z", "M84 12L104 10L100 22L90 24Z")
plate("Thunderbird School of Global Management", [(0, "#1a4f94"), (.5, "#2a86bc"), (1, "#0f3a78")], "".join(path(d, "#173468", .9) for d in WORLD) + circle(44, 72, 33, "#17254c") + circle(43, 70, 32, "#f8c42c") + "".join(g(ellipse(0, -26, 2, 4.4, "#8a6a1c"), 43, 70, rotate=a) for a in range(0, 360, 20)) + circle(43, 70, 20, WHITE) + path("M43 56L48 60H60L54 66L58 72H50L52 84H34L36 72H28L32 66L26 60H38Z", "#173468") + circle(43, 68, 7, "#f8c42c", stroke="#173468", sw=.8) + path("M36 68H50M43 61V75M39 62C37 66 37 70 39 74M47 62C49 66 49 70 47 74", "none", stroke="#173468", sw=.7), dict(w=112, size=16, y=26, weight="800"), [T("THUNDERBIRD", 16.6, 117, y=126, family=OLDSERIF, weight="500", x=151), T("SCHOOL OF GLOBAL MANAGEMENT", 6.4, 117, y=137, x=151, weight="600")], num=dict(edge="#17305c", x0=88, y=42, h=62), bolts=True)
plate("Thunderbirds Charities", "#141314", g(path("M-32 4C-32 -6 -24 -10 -12 -10H12C24 -10 32 -6 32 4L24 10L20 4H12V14L16 26L8 22L4 32H-4L-8 22L-16 26L-12 14V4H-20L-24 10Z", WHITE) + path("M-14 -10L-12 -24C-8 -28 6 -28 12 -24L30 -20L12 -16L14 -10Z", WHITE) + circle(4, -21, 2, "#141314") + "".join(line(x, -8, x, 6, "#141314", 1.2) for x in (-28, -24, -20, -16, 16, 20, 24, 28)) + circle(0, 4, 8, WHITE, stroke="#141314", sw=1.4) + "".join(line(0, 4, 6 * math.cos(a), 4 + 6 * math.sin(a), "#141314", .9) for a in (i * math.pi / 4 for i in range(8))) + circle(0, 4, 2.2, "#141314") + path("M-8 16H8M-6 20H6", "none", stroke="#141314", sw=1.2), 40, 72, .98) + path("M271 114H286V138H278L268 132L269 126L268 120Z", WHITE), dict(w=136, size=24, y=31, family=OLDSERIF, weight="600"), T("THUNDERBIRDS CHARITIES", 10.4, 158, y=138, family=OLDSERIF, weight="600"), num=dict(x0=88, y=44, h=62))
RED = "#dc3f2c"
plate("University of Phoenix", "#fefefe", g(path("M2 -4C-6 -14 -4 -26 6 -30C2 -34 -2 -38 0 -44C8 -36 14 -34 16 -26L22 -24L14 -20C10 -14 12 -8 8 -2ZM-2 -2C-16 -4 -28 -16 -34 -38C-26 -28 -14 -24 -8 -22C-6 -14 -4 -8 -2 -2ZM-6 0C-18 2 -28 -4 -34 -14C-28 14 -14 14 -4 6ZM10 0C20 -6 28 -14 36 -14L30 -6L36 -4L28 0L32 4L22 6L8 6ZM0 8C-10 16 -14 26 -4 34C-8 24 2 22 2 16C6 22 0 28 4 38C14 32 14 18 6 8Z", RED), 42, 72, .96), dict(fill=RED, w=137, size=24, y=30, weight="800"), T("University of Phoenix", 14, 137, fill=RED, y=134, weight="600"), yr=dict(c="#4a4a4c"), num=dict(fill=RED, x0=86, y=44, h=62))


def beardown(k):
    r = "#a8112c"
    half = path("M0 26L22 20L40 34L34 46L14 44L0 52ZM46 24C66 30 78 46 76 66L62 50L48 44ZM12 56L38 56L48 66L34 72L16 66ZM0 72L14 78L18 92L8 98L0 96ZM56 72L80 78C78 94 70 106 58 112L62 94L50 86ZM8 106L30 100L44 110L36 126L12 120L0 122V112Z", r)
    k.add(g(half, 150, 10, 1.25), g(half, 150, 10, -1.25, 1.25), path("M0 40C20 30 44 26 60 36M0 120C30 126 50 140 60 150M300 40C280 30 256 26 240 36M300 120C270 126 250 140 240 150", "none", stroke=r, sw=14))
    d = "M12 104V92H18L32 50H26V38H56V50L66 92H72V104H46V92H50L49 86H35L33 92H37V104ZM38 74H47L43 58Z"
    k.add(path(d, "#1c3f8c", stroke=WHITE, sw=5, join="round"), path(d, "#1c3f8c", stroke="#1c3f8c", sw=1.6), g(path(d, "#c8102e", stroke=WHITE, sw=2.2), 7, 13, .84))


plate("University of Arizona", "#c8152f", beardown, dict(w=125, size=25, y=29, family=OLDSERIF, weight="500"), T("BEARDOWN", 19, 133, fill="#1c2f6c", y=133, family=OLDSERIF, weight="600"), yr=dict(c="#1c2f6c"), num=dict(x0=90, y=42, h=64, edge="#8a0f24"), bolts=True)
