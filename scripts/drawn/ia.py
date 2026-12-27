"""Iowa's service, cause, wildlife and military plates, drawn against the DOT's
plate pages (ia.iowadot.gov/mvd, Dec 2026); references are in
reference-images/iowa/. Most put an emblem at the left of the City and Country
sheet: a white skyline and farmstead on blue over a band of prairie grass."""

import math

import insignia as ins
import medals
from fitted import fit
from greatlakes import INK, NARROW, WHITE, WIDE, outline, ring, rows, seal, spread
from insignia import arc_text, wave
from kit import OLDSERIF, SANS, circle, drawn, ellipse, g, line, path, rect, star
from lettering import lab
from newengland import clip, pen, put

SKY, GRASS, GREEN, PALE = "#0c82ae", "#b4bc33", "#3b7446", "#a6dbe8"
NAVY, RED = "#23306f", "#c4202c"
SMALLCAPS = "'Rockwell','Bookman Old Style','Clarendon',Georgia,serif"


def ia(design):
    return drawn("Iowa", design)


def county(k, y=140, c=INK, x=149, w=78, name="CARROLL"):
    k.over(lab(x, y, name, 17, c, w, NARROW, "700"))


def sheet(k, word="IOWA", ix=150):
    """The City and Country base."""
    k.face = PALE
    k.add(rect(0, 76, 300, 74, GREEN), rect(8, 7, 284, 136, WHITE, rx=6))
    k.add(clip(k, rect(8, 7, 284, 34, SKY), "M14 7H286A6 6 0 0 1 292 13V41H8V13A6 6 0 0 1 14 7Z"))
    city = "M8 42V34H12V24C12 17 16 15 19 14V10H20V14C23 15 27 17 27 24V34H32V26H36V17H45V27H50V33H54V22H57V15H63V22H66V30H72V24H79V34H84V26H93V21H100V32H106V38H8Z"
    farm = "M222 42V34H232V25C236 20 244 17 251 14C258 17 266 20 270 25V33H277V20C277 14 285 14 285 20V33H292V42Z"
    k.add(path(city, WHITE), path(farm, WHITE), path("M210 42L211.4 20H212.6L214 42Z", WHITE), path("M212 20L201 13L203 12L213 18ZM212 20L223 15L223 17L213 21ZM212 20L209 33L211 33L213 21Z", WHITE), rect(8, 38, 284, 5, WHITE))
    tufts = "".join(f"M{x} 122L{x + d} {122 - h}L{x + 2.4} 122Z" for x, d, h in ((8 + i * 3.02, (i * 5) % 5 - 2, 4 + (i * 7) % 11) for i in range(94)))
    k.add(clip(k, rect(8, 119, 284, 26, GRASS) + path(tufts, GRASS), "M8 90H292V137A6 6 0 0 1 286 143H14A6 6 0 0 1 8 137Z"))
    k.add(rect(12, 124, 34, 16, "#e8ebe6", rx=3))
    k.over(lab(ix, 32, word, 26, WHITE, 78, SANS, "700"))
    county(k)


def serial(k, chars, x0=106, x1=282, c=INK, y=45, h=72, s=10):
    spread(k, chars, x0, x1, y, h, s, c, .8)


def plate(design, art, x0=106, chars=None, n=(3, 2)):
    @ia(design)
    def paint(k):
        sheet(k)
        k.add(art(k) if callable(art) else art)
        serial(k, chars or k.number(*n), x0)
    return paint


def arc2(top, bottom, c, r=33, size=8, cx=51, cy=80, span=120, span2=110, fam=SANS, weight="700"):
    return (arc_text(top, r, 0, size, c, span=span, family=fam, cx=cx, cy=cy, weight=weight) if top else "") + (arc_text(bottom, r, 180, size, c, span=span2, family=fam, cx=cx, cy=cy, inside=True, weight=weight) if bottom else "")


# ------------------------------------------------------------------ causes

plate("Persons with Disabilities", ins.wheelchair(14, 42, 2.4, "#2b3a86"), 108)


def flag(x, y, w, h):
    n = h / 13
    return rect(x, y, w, h, WHITE) + "".join(rect(x, y + i * 2 * n, w, n, "#b3283a") for i in range(7)) + rect(x, y, w * .42, n * 7, "#2c3564") + "".join(star(x + w * .42 * (c + .5) / 6, y + n * 7 * (r + .55) / 5, 1.5, WHITE) for r in range(5) for c in range(6))


plate("Veteran", flag(10, 40, 80, 56) + lab(50, 113, "VETERAN", 15, INK, 78, OLDSERIF, "400"))
plate("Disabled Veteran", flag(17, 55, 66, 50) + lab(50, 52, "DISABLED", 10.4, INK, 52, SANS, "700") + lab(50, 115, "VETERAN", 10.4, INK, 50, SANS, "700"), 90, "DV4170")


def cattlemen(k):
    hat = path("M28 72C34 64 40 68 42 62C43 54 58 54 60 62C62 68 70 66 74 70C68 78 58 76 50 77C42 78 34 78 28 72Z", "#e6c98a", stroke=INK, sw=1)
    man = path("M40 76H62L60 88C56 96 46 96 42 88Z", "#c98f62", stroke=INK, sw=.8) + path("M41 86C46 90 56 90 61 86L58 95L51 99L44 95Z", "#8a5a34")
    cow = path("M24 92C22 86 32 88 36 92H44C50 90 54 94 52 102L48 116H38L32 104C28 102 25 98 24 92Z", "#5a3420", stroke=INK, sw=.9) + path("M52 98C56 92 66 94 72 90L76 94L70 100L66 114H56L54 104Z", "#1f1a18", stroke=INK, sw=.9) + ellipse(43, 113, 5.4, 3.4, "#d9a68a") + ellipse(61, 111, 5, 3.2, "#6a6462") + circle(38, 101, 1.2, INK) + circle(64, 100, 1.2, WHITE)
    return circle(51, 80, 24, "#1f8a9c") + arc_text("CATTLEMEN CARE", 28, 0, 7.6, INK, span=176, family=SANS, cx=51, cy=80) + hat + man + cow


plate("Cattlemen Care", cattlemen)
plate("Breast Cancer Awareness", circle(66, 52, 7, "#c42a7c") + path("M22 104C36 100 46 86 52 72C58 58 74 60 74 70C74 82 58 82 48 82C36 82 26 84 20 90C28 88 44 90 56 90C72 90 84 80 82 66C80 54 62 50 52 62C44 74 38 92 18 98Z", "#ef8fbb") + path("M48 82C58 88 70 98 74 106L64 110C60 100 50 90 42 86Z", "#c42a7c") + lab(50, 114, "Early detection saves lives", 5.6, "#c42a7c", 62, SANS, "700", style="italic"))


def choose(k):
    y, b = "#f7ec2c", "#2a55b8"
    kid = lambda x, yy, hair: circle(x, yy, 11.4, y, stroke=b, sw=1.4) + hair + circle(x - 3.6, yy - 1, 1.2, b) + circle(x + 3.6, yy - 1, 1.2, b) + path(f"M{x - 5} {yy + 4}C{x - 2} {yy + 8} {x + 2} {yy + 8} {x + 5} {yy + 4}", "none", stroke=b, sw=1.2)
    curls = "".join(circle(39 + dx, 58 + dy, 3.6, b) for dx, dy in ((-11, -4), (-7, -9), (0, -11), (7, -9), (11, -4)))
    fringe = path("M48 70C48 60 54 56 61 56C68 56 73 60 74 72C76 80 72 84 72 84L70 70C64 68 60 64 56 62L51 70L50 84C48 82 47 76 48 70Z", b)
    return rect(20, 42, 60, 73, y) + kid(39, 58, curls) + kid(61, 70, fringe) + path("M57 56L51 51V60ZM57 56L63 51V60Z", "#e8309a") + rows(50, ("Choose", 97, 15, 44), ("life", 111, 15, 26), fill="#e02a78", family="'Chalkboard','Comic Sans MS',sans-serif", weight="700")


plate("Choose Life", choose)
plate("Decal", rows(51, ("Apply", 72, 7, 18), ("Decal", 80, 7, 18), ("Here", 88, 7, 15), fill="#8a8f94", family=SANS, style="italic", weight="400"), 116)
plate("Ducks Unlimited", fit("motifs.duck_line", 50, 78, w=74, c="#1f8f56"))


def education(k):
    gold, dk = "#f2c21e", "#1c1a18"
    big = path("M16 98L30 84C28 70 34 58 46 54C56 52 62 58 60 66C60 78 52 88 40 90L24 96Z", gold, stroke=dk, sw=.8) + path("M16 98L34 78C42 78 46 84 38 90L22 102L14 104Z", dk) + path("M44 55C52 48 62 54 62 62L56 60C52 60 48 58 44 55Z", dk) + path("M61 60L68 62L61 65Z", "#e87a2a") + circle(56, 61, 1.2, WHITE) + path("M22 96L36 82M26 98L40 84", "none", stroke=WHITE, sw=.9)
    chick = lambda x: ellipse(x, 89, 6, 7, gold) + circle(x + 1, 80, 5, gold, stroke=dk, sw=.4) + path(f"M{x + 5} 78L{x + 10} 76L{x + 5} 81Z", "#e87a2a") + circle(x + 2.4, 79, .9, dk)
    return big + chick(67) + chick(79) + rect(18, 96, 66, 8, "#a8281f", rx=1.6, stroke="#5a120c", sw=.8) + rect(20, 104, 64, 7, "#26303a", rx=1.6) + rect(18, 111, 68, 6, "#c23a2a", rx=1.6) + path("M22 98V102M80 98V102", "none", stroke="#e8c84a", sw=1.4)


plate("Education", education)
plate("Emergency Medical Services", put(fit("motifs.star_of_life", 0, 0, h=50, blue="#23408c", gold=WHITE), (-25, -25, 50, 50), 51, 78, h=46) + arc2("EMERGENCY", "MEDICAL SERVICES", "#23408c", 27, 7.4, cy=78, span=116, span2=162))
plate("Fallen Peace Officer", lambda k: lab(51, 52, "Honoring Our Fallen Officers", 7, INK, 76, OLDSERIF, "700") + clip(k, outline("Iowa", 50, 82, 50, "#111318") + rect(8, 77, 90, 10, "#2c56b0"), IOWA_D) + lab(51, 117, "In Valor There is Hope", 6.4, INK, 56, OLDSERIF, "700"))
IOWA_D = outline("Iowa", 50, 82, 50, INK).split('d="')[1].split('"')[0]


def iaff(k):
    gold = "#d8a63a"
    arm = path("M-13 -25C-6 -28 6 -28 13 -25L7 -13H-7Z", gold, stroke=INK, sw=1.6)
    o = "".join(g(arm, rotate=a) for a in (0, 90, 180, 270)) + circle(0, 0, 14.6, "#a8281f", stroke=INK, sw=1.6) + circle(0, 0, 10, "#c8402c", stroke=gold, sw=1.2) + lab(0, 5, "F", 14, WHITE, None, OLDSERIF, "700", stroke=INK, sw=1)
    o += "".join(lab(x, y, ch, 9, INK, None, OLDSERIF, "700") for ch, x, y in (("I", -20, 3.4), ("A", 0, -16.4), ("F", 20, 3.4)))
    return g(o, 51, 78, .92) + arc2("PROFESSIONAL", "FIREFIGHTER", "#a8281f", 28.6, 7.6, cy=78, span=150, span2=138)


plate("Professional Firefighter", iaff)


def god_bless(k):
    usa = "M10 62C22 66 40 67 56 66L64 70L72 66L78 71L88 62L92 66L86 76L88 84L80 94L84 106L78 104L74 96L60 98L56 106L48 98L38 96L28 92L16 86L10 74Z"
    return lab(50, 55, "God Bless America", 10, NAVY, 78, OLDSERIF, "900") + clip(k, flag(8, 60, 86, 50), usa) + path(usa, "none", stroke="#7a2430", sw=.7) + path("M52 108V84L50 74L53 72L52 62L55 66L56 60L57 66L60 63L58 72L61 76L60 84V108Z", "#8fa8b4", stroke="#5a6f7a", sw=.6)


plate("God Bless America", god_bless)


def agriculture(k):
    o, gn, br = "#eab87c", "#7ab648", "#5a4030"
    arcs = "".join(path(f"M{51 + 24 * math.cos(a):.1f} {79 + 24 * math.sin(a):.1f}A24 24 0 0 1 {51 + 24 * math.cos(b):.1f} {79 + 24 * math.sin(b):.1f}", "none", stroke=br, sw=5) for a, b in ((math.radians(188), math.radians(352)), (math.radians(8), math.radians(172))))
    ticks = "".join(line(51 + 22.6 * math.cos(a), 79 + 22.6 * math.sin(a), 51 + 25.4 * math.cos(a), 79 + 25.4 * math.sin(a), "#d9c49a", .9) for a in (math.radians(d) for d in range(0, 360, 6)) if abs(math.sin(a)) > .2)
    ag = path("M35 92V70C35 66 37 64 41 64H44C47 64 49 66 49 70V92M35 80H49M66 71V69C66 66 64 64 60 64H58C54 64 52 66 52 70V86C52 90 54 92 58 92H60C64 92 66 90 66 86V79H60", "none", stroke=gn, sw=3.6)
    return circle(51, 79, 32, "none", stroke=o, sw=2) + arcs + ticks + rect(12, 77.4, 24, 3.4, gn) + rect(66, 77.4, 24, 3.4, gn) + ag + ellipse(51, 97, 3, 2, "#e89a3a")


plate("Iowa Ag Literacy, FFA and 4-H", agriculture)


def heritage(k):
    b = "#3a4a9a"
    h = path("M20 84L32 72H76L84 84Z", "#dfe3f4", stroke=b, sw=1.2) + rect(24, 84, 56, 18, WHITE, stroke=b, sw=1.2) + path("M40 84L51 62L62 84Z", WHITE, stroke=b, sw=1.4) + path("M48 82V74C48 70 54 70 54 74V82Z", WHITE, stroke=b, sw=1) + path("M51 71V82M48 77H54", "none", stroke=b, sw=.7) + path("M24 88H80M30 84V102M40 88V102M62 88V102M72 84V102", "none", stroke=b, sw=1) + rect(47, 90, 8, 12, "#c9cfe8", stroke=b, sw=.8) + rect(66, 91, 5, 7, b) + rect(32, 91, 5, 7, b) + path("M18 103H86", "none", stroke=b, sw=1.6)
    return g(h, 0, 2) + arc_text("American Gothic House", 38, 0, 8, b, span=138, family=OLDSERIF, cx=52, cy=94) + lab(52, 116, "Iowa Heritage", 9.6, b, 62, OLDSERIF, "900")


plate("Iowa Heritage", heritage)


def kids(k):
    fig = lambda x, c, extra: circle(x, 76, 6, WHITE, stroke=c, sw=1.4) + extra + path(f"M{x} 82V96M{x} 86L{x - 8} 81M{x} 86L{x + 8} 81M{x} 96L{x - 5} 105M{x} 96L{x + 5} 105", "none", stroke=c, sw=1.5, cap="round") + circle(x - 2, 75, .8, c) + circle(x + 2, 75, .8, c) + path(f"M{x - 2.6} 78C{x - 1} 80 {x + 1} 80 {x + 2.6} 78", "none", stroke=c, sw=.8)
    bow = "".join(path(f"M{51 - r} 82A{r} {r} 0 0 1 {51 + r} 82", "none", stroke=c, sw=2) for r, c in ((36, "#c83a3a"), (34, "#f0d23a"), (32, "#5aa04a")))
    return bow + arc_text("LOVE OUR", 25, 0, 8.4, "#6a3a9a", span=104, family="'Chalkboard','Comic Sans MS',sans-serif", cx=51, cy=84) + fig(41, "#3a3f8a", path("M35 73L41 67L47 73Z", "#3a3f8a")) + fig(61, "#3a3f8a", path("M54 76C54 66 68 66 68 76", "none", stroke="#a8402c", sw=1.8)) + path("M56 94H66L68 100H54Z", WHITE, stroke="#3a3f8a", sw=1.2) + lab(51, 116, "KIDS", 9.6, "#6a3a9a", 26, "'Chalkboard','Comic Sans MS',sans-serif", "700")


plate("Love Our Kids", kids)
plate("Motorcycle Rider Education", fit("motifs.moto", 52, 92, w=66, c="#27336e") + rows(51, ("EDUCATION", 68, 8, 48), fill="#27336e", family=SANS) + arc_text("MOTORCYCLE RIDER", 60, 0, 8, "#27336e", span=74, family=SANS, cx=51, cy=118))
plate("Organ and Tissue Donor", put(fit("clubs.donate_life", 0, 0, h=72), (-36, -36, 72, 72), 49, 78, h=72))
plate("Share the Road", path("M12 44H20C30 60 44 62 46 78C48 92 40 100 38 116H10C12 98 28 92 22 76C18 66 12 60 12 44Z", "#9aa0a4") + path("M17 46C26 62 36 66 35 80C34 92 26 100 25 114", "none", stroke=WHITE, sw=1.2) + circle(70, 48, 5, INK) + path("M62 56C66 52 74 52 78 56L80 74L76 76L74 66L75 82L77 102H72L70 86L68 102H63L65 82L66 66L64 76L60 74Z", INK) + rect(68.4, 96, 3.4, 20, INK, rx=1.6) + path("M60 76H80", "none", stroke=INK, sw=2) + lab(38, 101, "SHARE", 14, "#e8842a", 46, SANS, "900", stroke=WHITE, sw=1.4) + lab(38, 113, "the ROAD", 12, "#e8842a", 46, SANS, "900", stroke=WHITE, sw=1.4))
plate("Shriners", fit("badges.scimitar", 51, 77, h=38) + arc2("SHRINERS", "HELP KIDS", "#23357a", 26, 9.4, cy=77, span=124, span2=120))
plate("Amateur Radio Call Letter", "", 58, chars="W0IOA")


@ia("Firefighter")
def firefighter(k):
    r = "#a3202a"
    k.face = "#f4f4f3"
    k.add(rect(6, 6, 288, 138, "none", rx=8, stroke=r, sw=2.4))
    arm = path("M-16 -34C-8 -37 8 -37 16 -34L9 -17H-9Z", r)
    o = "".join(g(arm, rotate=a) for a in (0, 90, 180, 270)) + circle(0, 0, 24, r) + circle(0, 0, 19.4, "none", stroke=WHITE, sw=1.2) + path("M-13 13L13 -13M-13 -13L13 13", "none", stroke=WHITE, sw=2) + path("M13 -13L18 -8L20 -14L15 -18Z", WHITE) + fit("badges.fire_helmet", 0, 1, w=26, c=r, n="")
    o += lab(0, -25.6, "FIRE", 7.6, WHITE, 15, SANS) + lab(0, 32, "DEPT.", 7.4, WHITE, 17, SANS) + path("M-31 -7V7M-27 -7V7M-31 -4H-27M-31 0H-27M-31 4H-27", "none", stroke=WHITE, sw=1.2) + rect(27, -5, 4.4, 10, WHITE, rx=1.4)
    k.add(g(o, 50, 76))
    iowa(k, 138, 38, r)
    serial(k, k.number(3) + "FD", 94, 288, r, 46, 72)
    k.over(lab(152, 138, "FIRE FIGHTER", 16, r, 122, SANS, "700"))


def iowa(k, x, y, c, s=1.0):
    """The older wordmark: slab small capitals, the I tall."""
    k.over(lab(x - 32 * s, y, "I", 38 * s, c, None, SMALLCAPS, "900"), lab(x + 10 * s, y, "OWA", 27 * s, c, 66 * s, SMALLCAPS, "900"))


@ia("Blackout")
def blackout(k):
    k.face = "#0b0a0b"
    iowa(k, 150, 36, WHITE, 1)
    serial(k, k.number(3, 3), 48, 254, WHITE, 43, 74)
    county(k, 142, WHITE, 150, 82)


@ia("Flying Our Colors")
def colors(k):
    k.face = "#fbfbfb"
    k.add(rect(0, 0, 300, 34, "#25356f"), g(ins.eagle_up("#c9ccd0", "#e1e3e6", "#d3d6d9", "#d3d6d9", shield=False), 150, 74, 1.15, opacity=.8))
    k.add(rect(0, 116, 300, 34, "#ab2a30"), path("M46 121C80 116 220 128 254 121V141C220 148 80 136 46 141Z", k.lin([(0, "#c9ccd0"), (.3, "#ffffff"), (.7, "#ffffff"), (1, "#b9bdc2")], 1, 0)), path("M46 121L36 119L42 131L36 144L46 141ZM254 121L264 119L258 131L264 144L254 141Z", "#d9dcdf"), rect(0, 114, 300, 1.4, WHITE))
    k.over(lab(148, 28, "IOWA", 26, WHITE, 84, WIDE, "700"), lab(276, 129, "EST.", 7, WHITE, 15, SANS, "700"), lab(276, 139, "1846", 10, WHITE, 22, SANS, "700"))
    serial(k, k.number(3, 3), 52, 248, INK, 40, 68)
    county(k, 138, INK, 150, 84)


# ------------------------------------------------------------------ Natural Resources

def nature(design, animal, bg=None, word=None):
    @ia(design)
    def paint(k):
        k.face = k.lin([(0, "#9fd6f0"), (.34, "#e6f4fb"), (.5, "#ffffff"), (1, "#ffffff")])
        if bg:
            k.add(g(bg(k), opacity=.6))
        k.add(animal(k))
        iowa(k, 147, 40, INK, 1.05)
        k.over(lab(60, 33, "Natural", 11, INK, 42, SANS, "700"), lab(236, 33, "Resources", 11, INK, 62, SANS, "700"))
        serial(k, k.number(3, 2), 108, 276, INK, 46, 68)
        county(k, 137, INK, 160, 84)
    return paint


def finch(k):
    y, dk = "#f3d21f", "#17171a"
    rose = "".join(g(path("M0 0C-10 -4 -10 -18 0 -19C10 -18 10 -4 0 0Z", "#ee86b6", stroke="#c84a84", sw=.8), 62, 104, rotate=a) for a in range(0, 360, 72)) + circle(62, 104, 6, "#f2d23a", stroke="#b8862a", sw=.8)
    leaves = "".join(g(path("M0 0C-6 -8 -4 -16 0 -20C4 -16 6 -8 0 0Z", "#4f9a4a", stroke="#2f6a30", sw=.6), x, yy, rotate=a) for x, yy, a in ((44, 112, -70), (50, 124, -130), (82, 116, 120), (74, 128, 150), (60, 128, 180)))
    bird = path("M54 40C64 34 76 38 76 47L70 54C74 66 70 82 56 90C46 96 36 96 30 92C26 76 40 66 46 56C46 48 48 43 54 40Z", y, stroke="#a8861a", sw=.8) + path("M52 42C58 34 72 34 76 42C70 42 64 44 60 46Z", dk) + path("M75 43L84 47L75 51Z", "#e8873a") + circle(67, 46, 1.8, dk) + path("M44 62C36 70 26 84 14 106L22 108C36 100 50 88 54 74Z", dk) + path("M24 92L40 78M20 100L36 88M34 74L48 68", "none", stroke=WHITE, sw=1.6) + path("M20 104L6 122L14 124L30 106Z", dk) + path("M12 118L20 110", "none", stroke=WHITE, sw=1)
    return path("M62 104C56 112 58 126 66 138", "none", stroke="#4a7a3a", sw=2) + leaves + rose + bird + path("M44 92V102M52 90V100", "none", stroke="#c88a6a", sw=1.6)


def eagle(k):
    br, dk = "#6a4630", "#2e1c12"
    wing = path("M46 66C36 60 28 48 24 34L16 24L18 36L10 30L14 44L6 40L12 54L6 52L14 66C20 76 32 82 44 84Z", br, stroke=dk, sw=1, join="round") + path("M60 60C62 44 72 28 90 14L88 26L96 20L90 34L98 30L90 44L94 44L84 56C80 66 74 74 66 78Z", br, stroke=dk, sw=1, join="round")
    feathers = path("M18 38L36 64M14 46L34 68M14 56L34 74M88 28L68 60M90 38L70 64M88 48L70 70", "none", stroke=dk, sw=1)
    body = path("M44 66C48 56 64 54 68 62C72 78 66 94 54 102C44 96 40 80 44 66Z", br, stroke=dk, sw=1) + path("M46 96L36 118L46 112L52 120L58 110L66 114L60 96Z", "#f4f2ec", stroke="#7a7468", sw=.8) + path("M56 60C58 48 72 48 76 56L74 66L66 70C60 70 56 66 56 60Z", "#f7f5ef", stroke="#8a8478", sw=.8) + path("M75 55C82 54 86 60 82 66L74 63Z", "#f0b32a", stroke="#8a5f12", sw=.7) + circle(71, 57, 1.4, INK)
    branch = path("M20 140C32 132 44 128 56 128C66 128 74 122 80 116M44 130L38 144M60 128L70 138M70 122L82 126", "none", stroke="#7a5230", sw=3.6, cap="round") + path("M58 100L52 122M64 98L64 122", "none", stroke="#e8a92c", sw=3, cap="round")
    return branch + wing + feathers + body


def deer(k):
    return fit("ky_causes.buck_head", 50, 76, h=104)


def pheasant(k):
    br, dk, cp = "#8a4a22", "#2a1810", "#b8622c"
    wing = path("M40 74C30 64 18 50 8 38L10 50L4 48L10 60L6 60L14 70L12 74L24 80L44 88Z", "#c9a878", stroke=dk, sw=.8, join="round") + path("M58 70C64 56 78 44 96 36L92 48L100 46L92 58L98 60L88 68L90 72L76 80L60 88Z", "#c9a878", stroke=dk, sw=.8, join="round") + path("M12 46L38 74M12 58L36 78M92 44L64 72M92 56L66 78M88 66L66 84", "none", stroke="#7a5a34", sw=1)
    tail = path("M40 96L20 140L28 134L30 144L38 132L42 140L54 102Z", br, stroke=dk, sw=.8) + "".join(path(f"M{36 - i * 3} {108 + i * 7}L{48 - i * 3} {112 + i * 7}", "none", stroke=dk, sw=1) for i in range(4))
    return tail + wing + path("M40 82C38 70 44 62 54 60C64 62 66 76 62 90C58 102 46 104 42 98Z", cp, stroke=dk, sw=1) + "".join(ellipse(x, y, 1.4, 2, dk) for x, y in ((48, 76), (54, 80), (50, 86), (56, 90), (48, 94), (58, 74))) + path("M46 62C48 50 52 42 60 40C68 40 70 48 64 52L60 62Z", "#1f5a56", stroke=dk, sw=.8) + ellipse(61, 46, 4.6, 3.8, "#d2232c") + path("M67 45L74 48L66 50Z", "#e6d29a", stroke=dk, sw=.6) + circle(62, 45, 1.2, dk) + path("M46 62C50 66 56 66 60 62", "none", stroke=WHITE, sw=2.6)


def trout(k):
    fish = path("M62 26C76 26 86 34 82 40C76 42 72 44 74 48C66 62 60 76 60 92C60 100 66 108 78 112L70 118L72 128L54 118C38 108 32 88 34 66C36 46 46 28 62 26Z", "#6a7a3a", stroke="#2c3418", sw=1.2) + path("M74 48C64 62 58 78 60 94C62 104 70 110 78 112L70 118L66 116C50 104 50 74 66 50Z", "#e07a34") + path("M42 66C40 84 44 104 56 116", "none", stroke="#c9b84a", sw=1.6)
    spots = "".join(circle(x, y, 1.7, c) for x, y, c in ((48, 48, "#e8d86a"), (54, 58, "#d8402c"), (46, 62, "#e8d86a"), (50, 72, "#e8d86a"), (42, 78, "#e8d86a"), (48, 84, "#d8402c"), (46, 94, "#e8d86a"), (54, 98, "#e8d86a"), (56, 38, "#e8d86a"), (60, 46, "#e8d86a")))
    fins = path("M34 66L20 80L36 86ZM62 74L76 80L60 88Z", "#c8402a", stroke="#6a1c10", sw=.8) + path("M78 112L92 112L84 120L90 132L70 120Z", "#b8502a", stroke="#5a1c10", sw=.8)
    water = "".join(pen(p, "#7fb8c8", 1.8) for p in ([(14, 124), (26, 116), (38, 126), (30, 136)], [(56, 130), (66, 136), (80, 134), (96, 138)], [(20, 138), (36, 132), (50, 140)])) + "".join(circle(x, y, 1.6, "#8fc4d4") for x, y in ((22, 108), (30, 112), (88, 104), (96, 118), (16, 116)))
    return water + fish + spots + fins + circle(69, 35, 3, "#f0d23a", stroke=INK, sw=1) + path("M82 40C74 40 70 42 68 46", "none", stroke="#2c3418", sw=1)


def sketch(d):
    return lambda k: path(d, "none", stroke="#8f979e", sw=1)


nature("Natural Resources: Goldfinch", finch)
nature("Natural Resources: Eagle", eagle, sketch("M110 70C140 60 170 72 200 64S270 60 296 66M100 90C140 80 200 96 296 84M120 104C170 96 230 112 296 100M150 62C160 54 172 54 182 62M220 62C232 52 248 54 258 62M104 116C160 108 220 122 296 114"))
nature("Natural Resources: Deer", deer, sketch("M96 112C130 104 170 116 210 108S270 110 296 104M206 108V60C196 50 214 34 224 44C240 36 256 50 246 60C252 72 238 78 230 72V108M120 110V84C112 80 118 66 126 70C136 66 142 78 134 84V110M260 108L270 84L280 108"))
nature("Natural Resources: Pheasant", pheasant, sketch("M96 112H296M190 112V84L206 74L222 84V112M222 90H262V112M262 112V76C262 70 274 70 274 76V112M100 112L104 96M110 112L112 92M122 112L120 96M134 112L138 94M150 112L152 96M280 112L284 96M290 112L288 94"))
nature("Natural Resources: Trout", trout, sketch("M110 100C140 92 160 104 190 96S250 100 296 90M130 74C150 66 170 80 196 70M210 60C230 52 250 64 280 54M120 112C160 106 210 118 290 108M190 96C200 84 220 84 230 94"))


@ia("Natural Resources: Pollinator")
def pollinator(k):
    k.face = "#fdfdfd"
    k.add(clip(k, rect(0, 0, 112, 150, k.lin([(0, "#5fb0e2"), (.6, "#a9d8f0"), (1, "#d8eef8")])) + "".join(ellipse(x, y, w, h, WHITE, opacity=.8) for x, y, w, h in ((20, 20, 22, 9), (74, 30, 24, 10), (14, 62, 16, 12), (92, 70, 18, 14), (102, 14, 16, 16), (100, 110, 16, 22))), "M0 0H112C100 30 84 60 96 90C104 110 108 130 100 150H0Z"))
    k.add(rect(96, 0, 20, 150, k.lin([(0, WHITE, 0), (1, "#fdfdfd")], 1, 0)))
    thistle = "".join(line(84, 118, 84 + 20 * c, 118 + 20 * s, col, 2) for i in range(26) for c, s, col in ((math.cos(i * .2417), math.sin(i * .2417), ("#9a4aa8", "#c07acb")[i % 2]),)) + circle(84, 118, 9, "#7a3a8c")
    k.add(path("M84 118C80 130 74 140 72 150", "none", stroke="#4f7a3a", sw=3), thistle, "".join(line(52, 140, 52 + 13 * math.cos(i * .35), 140 + 13 * math.sin(i * .35), "#a85ab8", 2) for i in range(18)), path("M20 150C30 136 44 138 46 150M60 150C64 138 76 138 80 150", "#5a8a42"))
    k.add(fit("emblems.monarch", 46, 74, h=86, rotate=-24))
    k.over(lab(154, 38, "IOWA", 29, INK, 82, SANS, "700"), lab(60, 33, "NATURAL", 12, INK, 54, NARROW, "700"), lab(240, 33, "RESOURCES", 12, INK, 72, NARROW, "700"))
    serial(k, k.number(3, 2), 110, 276, INK, 46, 68)
    county(k, 137, INK, 160, 84)


@ia("Natural Resources: Recreation")
def recreation(k):
    k.face = "#1f5a2c"
    k.add(rect(5, 5, 290, 140, "none", rx=8, stroke=WHITE, sw=1.6))
    k.over(lab(148, 36, "IOWA", 28, WHITE, 80, SANS, "700"), lab(62, 31, "NATURAL", 12, WHITE, 54, NARROW, "700"), lab(238, 31, "RESOURCES", 12, WHITE, 70, NARROW, "700"))
    serial(k, k.number(3, 2), 66, 236, WHITE, 45, 68)
    county(k, 137, WHITE, 150, 84)


# ------------------------------------------------------------------ military

def low(name, y, s, dx=51, v=False):
    return medals.medal(name, dx, y, s, v=v)


def award(design, top, name, c=INK, s=1.0, y=44, curved=False, foot=None, fam=SANS, two=None, **kw):
    lines = [top] + ([two] if two else [])
    body = "".join(arc_text(t, 74 - i * 8, 0, 6.6, c, span=len(t) * 3, family=OLDSERIF, weight="700", cx=51, cy=124) for i, t in enumerate(lines)) if curved else lab(51, 53, top, 7.6, c, min(66, len(top) * 5.6), fam, "700")
    plate(design, body + low(name, y + (17 if two else 11), round(s * (1.06 if two else 1.14), 3)) + (foot or ""), **kw)


award("Bronze Star", "BRONZE STAR", "bronze_star", RED, .98)
award("Distinguished Service Cross", "Distinguished Service", "dsc", NAVY, .82, curved=True, two="Cross Medal")
award("Legion of Merit", "LEGION OF MERIT", "legion_of_merit", RED, .96)
award("Silver Star", "SILVER STAR", "silver_star", NAVY, .98)
award("Air Force Cross Medal", "Air Force Cross Medal", "af_cross", NAVY, .9, curved=True)
award("Airman's Medal", "Airman's Medal", "airmans", NAVY, .92, curved=True)
award("Navy and Marine Corps Medal", "Navy and Marine", "navy_marine", NAVY, .82, curved=True, two="Corps Medal")
award("Navy Cross Medal", "Navy Cross Medal", "navy_cross", NAVY, .94, curved=True)
award("Soldier's Medal", "Soldier's Medal", "soldiers", NAVY, .94, curved=True)
plate("Purple Heart", lab(51, 53, "PURPLE HEART", 7.6, "#7a3a96", 60, SANS, "700") + low("purple_heart", 56, .8) + arc_text("COMBAT WOUNDED", 32, 180, 7.4, "#7a3a96", span=138, family=SANS, cx=51, cy=82, inside=True))
plate("Ex-Prisoner of War", path("M22 58C32 60 42 58 51 55C60 58 70 60 80 58V74C80 92 68 102 51 109C34 102 22 92 22 74Z", WHITE, stroke=NAVY, sw=2.4) + lab(51, 53, "EX  POW", 10, NAVY, 56, SANS, "700") + path("M51 62V100M34 68C44 64 58 64 68 68M34 68L29 82H39ZM68 68L63 82H73Z", "none", stroke=NAVY, sw=1.8) + path("M28 82A6 5 0 0 0 40 82ZM62 82A6 5 0 0 0 74 82Z", NAVY) + rows(37, ("P", 98, 9, 6), fill=NAVY, family=SANS) + rows(65, ("W", 98, 9, 9), fill=NAVY, family=SANS) + arc_text("NON SOLUM ARMIS", 33, 180, 7.4, NAVY, span=112, family=SANS, cx=51, cy=82, inside=True))
plate("Gold Star", rect(31, 57, 40, 50, WHITE, stroke="#cc2430", sw=8) + star(51, 82, 11, "#d9a53a", stroke="#2c3564", sw=1.4) + lab(51, 51, "GOLD STAR FAMILY", 7, NAVY, 64, SANS, "700") + lab(51, 118, "DUTY HONOR COUNTRY", 6.4, NAVY, 64, SANS, "700"))


def guard(k):
    o = ring(51, 80, 36, NAVY, WHITE, WHITE, "IOWA", "NATIONAL GUARD", 25, 8, rim=NAVY, sw=1.6)
    o += clip(k, rect(26, 55, 50, 50, "#dfe6f0") + wave(24, 60, 56, 42, .1, .4, 1), "M26 80A25 25 0 0 1 76 80A25 25 0 0 1 26 80Z")
    sold = lambda x, c, s: g(path("M-8 0C-8 -10 8 -10 8 0L10 2H-10Z", c, stroke=INK, sw=.8) + path("M-6 2H6V8C4 14 -4 14 -6 8Z", "#c9966a", stroke=INK, sw=.6) + path("M-14 26C-14 16 -6 14 0 14S14 16 14 26Z", c, stroke=INK, sw=.8), x, 78, s)
    return o + sold(42, "#5a6a4a", .84) + sold(60, "#4a5a7a", .84) + sold(51, "#6f7a58", .94) + circle(17, 80, 1.8, WHITE) + circle(85, 80, 1.8, WHITE)


plate("Iowa National Guard", guard, 110)
plate("Pearl Harbor", put(fit("clubs.pearl_harbor", 0, 0, h=60, ink="#b3392c", paper=WHITE, words=("PEARL HARBOR SURVIVOR", "DEC. 7, 1941")), (-30, -30, 60, 60), 51, 80, h=72))
for name, art, foot, c in (("Air Force", seal("air", 51, 80, 29), "MILITARY", "#1f4aa0"), ("Army", seal("army", 51, 80, 29), "MILITARY", "#3a3a3a"), ("Coast Guard", put(medals.coast_ring("#2c3f8a"), (-40.8, -42.4, 81.6, 81.6), 51, 80, h=60), "MILITARY", "#2c3f8a"),
                           ("Marine", seal("marine", 51, 80, 29), "MARINE", "#8a2a24"), ("Navy", seal("navy", 51, 80, 29), "MILITARY", "#23306f")):
    plate("Retired " + name, art + lab(51, 49.6, "RETIRED", 7.4, c, 32, SANS, "700") + lab(51, 117, foot, 7.4, c, 37, SANS, "700"))


def honor(design, kind):
    @ia(design)
    def paint(k):
        r = "#e01f26"
        k.face = "#fdfdfd"
        k.add(fit("insignia._m_moh_" + kind, 48, 74, h=52) + arc_text("MEDAL of HONOR", 36, 180, 8, "#23408c", span=112, family=SANS, cx=48, cy=74, inside=True))
        iowa(k, 147, 40, r, 1)
        serial(k, "MH" + k.number(2), 106, 270, r, 47, 68)
        county(k, 138, r, 152, 84)


for name, kind in (("Air Force", "air"), ("Army", "army"), ("Navy", "navy")):
    honor("Medal of Honor - " + name, kind)
