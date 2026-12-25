"""Wisconsin's plates, drawn against WisDOT's special plate guide
(wisconsindot.gov, Dec 2026); references are in reference-images/wisconsin/.
The common sheet is white with a slanted red WISCONSIN, an emblem at the left,
heavy black figures and a pair of stacked letters: `wi()` draws that. The plates
with a full picture are in wi_scenes.py."""

from fitted import fit
from greatlakes import INK, NARROW, WHITE, WIDE, medal, outline, ring, rows, seal, shield, spread
from insignia import wave
from kit import OLDSERIF, SANS, circle, drawn, ellipse, g, line, path, rect, star
from lettering import lab
from newengland import stack
from varsity import word

RED, BLUE = "#c8203a", "#123a78"
OBL = "'Helvetica Neue','Arial Black',Arial,sans-serif"
X, Y = 42, 76


def wisconsin(design):
    return drawn("Wisconsin", design)


def header(k, fill=RED, x=156, y=32, w=154, size=23, slant=True):
    k.over(lab(x, y, "WISCONSIN", size, fill, w, OBL, "900", style="italic" if slant else None, stroke=fill, sw=.8))


def tag(k, words, fill=RED, w=120, x=156, y=136, size=14, style="italic", family=NARROW, weight="700"):
    k.over(lab(x, y, words, size, fill, w, family, weight, style=style))


def number(k, chars, pair="", x0=82, x1=286, fill=INK, y=44, h=64, s=8.6, ratio=.76, pair_fill=None):
    """Heavy figures, then the small letters one above the other."""
    end = x1 - 27 if pair else x1
    spread(k, chars, x0, end, y, h, s, fill, ratio)
    if pair:
        stack(k, pair, x1 - 10.5, y, y + h, 18, 5, pair_fill or fill)


def holes(k, low=True, edge="#8f949c", c=WHITE):
    k.over("".join(circle(x, y, 3, c, stroke=edge, sw=.6) for x in (62, 238) for y in ((17, 134) if low else (17,))))


def rim(k, c=WHITE, w=5):
    k.over(rect(w / 2, w / 2, 300 - w, 150 - w, "none", rx=8, stroke=c, sw=w))


def bands(k, blue=False):
    """The red (and blue) washes with white pills behind the state's name and the tagline."""
    k.face = WHITE
    low = "#1c4a86" if blue else "#b8202c"
    k.add(rect(5, 5, 290, 34, k.lin([(0, "#b8202c"), (.45, "#cf5a60"), (1, "#ffffff")]), rx=6), rect(5, 112, 290, 33, k.lin([(0, "#ffffff"), (.6, "#7f9cc4" if blue else "#cf5a60"), (1, low)]), rx=6))
    k.add(rect(62, 9, 190, 28, WHITE, rx=13), rect(70, 122, 174, 18, WHITE, rx=9))


def wi(design, art=None, words="", w=120, chars=None, pair="", x0=82, x1=286, red=RED, ink=INK, name=RED, face=WHITE, holed=False, letter="", s=8.6, more=None, **kw):
    """A plate on the white sheet; `letter` follows the five figures on one line."""
    @wisconsin(design)
    def paint(k):
        k.face = face
        k.add(rect(3.5, 3.5, 293, 143, "none", rx=8, stroke="#55585e", sw=.9))
        if art:
            k.add(art(k) if callable(art) else art)
        header(k, name)
        number(k, chars or k.number(5) + letter, pair, x0, x1, ink, s=s)
        if words:
            tag(k, words, red, w, **kw)
        if holed:
            holes(k)
        if more:
            more(k)
    return paint


# ------------------------------------------------------------------ the state's own series

@wisconsin("Collector")
def collector(k):
    r = "#e2405a"
    k.face = "#62c2ee"
    k.add(rect(3.5, 3.5, 293, 143, "none", rx=8, stroke="#2a2c30", sw=1.2))
    spread(k, "5", 137, 163, 48, 58, 9, r, 1)
    k.over(lab(150, 31, "COLLECTOR", 19, r, 130, SANS, "700", stroke=r, sw=.5), lab(150, 136, "WISCONSIN", 19, r, 118, SANS, "700", stroke=r, sw=.5))


@wisconsin("Collector motorcycle")
def collector_cycle(k):
    r = "#e2305a"
    k.face = "#5cc0ee"
    k.add(rect(3.5, 3.5, 293, 143, "none", rx=8, stroke="#2a2c30", sw=1.2))
    spread(k, k.number(4), 74, 226, 48, 56, 9, r)
    k.over(lab(150, 36, "WISCONSIN", 25, r, 190, SANS, "700", stroke=r, sw=.5), lab(150, 134, "COLLECTOR", 23, r, 176, SANS, "700", stroke=r, sw=.5))


@wisconsin("Hobbyist")
def hobbyist(k):
    y = "#f4e62c"
    k.face = "#1f8a55"
    k.add(rect(3.5, 3.5, 293, 143, "none", rx=8, stroke="#17351f", sw=1.2))
    spread(k, "7", 137, 163, 46, 60, 9, y, 1)
    k.over(lab(150, 31, "HOBBYIST", 19, y, 106, SANS, "700", stroke=y, sw=.4), lab(150, 136, "WISCONSIN", 19, y, 118, SANS, "700", stroke=y, sw=.4))


def dairyland(k, words, w):
    """The standard sheet's strip: a setting sun, hills, a sailboat and a red barn."""
    k.face = WHITE
    k.add(rect(3.5, 3.5, 293, 143, "none", rx=8, stroke="#2a2c30", sw=1.2))
    k.add(circle(191, 21, 11.5, "#f28a2c"), path("M186 29C190 22 196 22 199 14C201 20 197 25 193 31Z", WHITE), path("M214 28C220 14 228 16 232 21C238 12 246 12 250 20C254 22 256 26 258 28Z", "#5fae4c"), path("M206 28C216 24 226 25 236 28Z", "#8a6ab8"),
          path("M252 28V18L260 11L268 18V28Z", "#c8202e"), rect(268, 20, 14, 8, "#c8202e"), path("M266 20L270 15H280L284 20Z", "#5a4a8a"), rect(257, 21, 6, 7, WHITE), line(8, 32.6, 292, 32.6, "#2f7ac0", 1.6))
    header(k, "#d8202c", 91, 28, 162, 24)
    k.over(lab(150, 136, words, 14, "#d8202c", w, SANS, "700", style="italic"))


@wisconsin("Amateur Radio")
def amateur(k):
    dairyland(k, "Amateur Radio", 112)
    spread(k, "W9KTR", 56, 254, 44, 68, 9.4, INK, .72)


@wisconsin("Collector Special")
def collector_special(k):
    dairyland(k, "Vehicle Collector", 132)
    spread(k, "48", 122, 178, 46, 66, 9.4, INK, .76)


@wisconsin("Blackout")
def blackout(k):
    k.face = "#1d1a1b"
    rim(k)
    header(k, WHITE, 150, 32, 150)
    spread(k, "ZKT-3172", 14, 286, 44, 70, 9.6, WHITE, .76)
    holes(k, edge="#1d1a1b")


@wisconsin("Retro Yellow")
def retro(k):
    k.face = "#ffe600"
    rim(k)
    header(k, "#1d1a1b", 150, 32, 160, slant=False)
    spread(k, "YKT-4826", 14, 286, 44, 70, 9.6, "#1d1a1b", .76)
    k.over(lab(150, 138, "AMERICA'S DAIRYLAND", 14, "#1d1a1b", 164, OBL, "900"))
    holes(k, edge="#b8a600")


# ------------------------------------------------------------------ service and military

def cross(cx=42, cy=76, s=.92):
    """A red fire-service cross with the state on its hub."""
    r, d = "#c8203c", "#5a0f1c"
    arm = path("M-10 -16C-11 -26 -16 -31 -21 -33C-12 -38 12 -38 21 -33C16 -31 11 -26 10 -16Z", r, stroke=d, sw=1.4)
    o = "".join(g(arm, rotate=a) for a in (0, 90, 180, 270)) + circle(0, 0, 18, r, stroke=d, sw=1.2) + circle(0, 0, 14.6, "none", stroke="#f2c4c8", sw=.8)
    return g(o + outline("Wisconsin", 0, 0, 20, "#f4d9dc") + rows(0, ("FIRE", -26, 6.4, 16, WHITE), ("RESCUE", 30, 6, 20, WHITE)) + path("M-30 -8V8M-26 -8V8M-31 -4H-25M-31 3H-25M30 -8V8M26 -8H33", "none", stroke="#f2c4c8", sw=1.4), cx, cy, s)


def life_star(c="#1f86c4"):
    return fit("motifs.star_of_life", 42, 76, h=62, blue=c, gold=WHITE)


@wisconsin("Emergency Medical Services")
def ems(k):
    bands(k)
    k.add(life_star())
    header(k, RED)
    number(k, k.number(5), "EM", 80, 288)
    tag(k, "Emergency Medical Services", RED, 152)


@wisconsin("Firefighter")
def firefighter(k):
    bands(k)
    k.add(cross())
    header(k, RED)
    number(k, k.number(5), "FF", 80, 288)
    tag(k, "Firefighter", RED, 72)


wi("Rescue Squad Member", cross(), "Rescue Squad Member", 152, letter="R")


@wisconsin("Disabled Veteran")
def disabled_vet(k):
    bands(k, True)
    header(k, RED)
    number(k, k.number(5) + "V", "", 22, 224, "#1c4f8a", y=42, h=66)
    k.over(fit("insignia.wheelchair", 258, 76, h=54, c="#1c4f8a"))
    tag(k, "Disabled Veteran", RED, 112)


@wisconsin("Medal of Honor")
def moh(k):
    bands(k, True)
    k.add(medal("moh_army", 38, 14, 1.75))
    k.add(g(wave(196, 46, 84, 50, .1, .4, 1), 0, 0))
    header(k, "#d8202c")
    spread(k, "14", 96, 162, 44, 62, 9.4, "#1c5a92", .74)
    tag(k, "Medal of Honor", RED, 104)


@wisconsin("Ex-Prisoner of War")
def pow_plate(k):
    r, b = "#e0202c", "#2a2a9a"
    k.add(rect(3.5, 3.5, 293, 143, "none", rx=8, stroke="#2a2c30", sw=1.4))
    k.face = WHITE
    k.over(lab(150, 34, "EX-PRISONER OF WAR", 18, r, 212, SANS, "700", stroke=r, sw=.4), lab(158, 141, "WISCONSIN", 19, r, 156, SANS, "700", stroke=r, sw=.4))
    spread(k, "POW-274", 46, 264, 48, 64, 9.4, b, .76)


def corner_flag(k):
    k.add(g(wave(0, 0, 76, 32, .16, .4, .9, red="#d8202e", blue="#1f3f8a", canton=.36), 6, 6, 1, rotate=-6), path("M4 40C24 34 40 36 82 8V44H4Z", WHITE))


@wisconsin("Military group")
def military(k):
    k.face = WHITE
    corner_flag(k)
    k.add(rect(3.5, 3.5, 293, 143, "none", rx=8, stroke="#55585e", sw=.9), seal("marine", 44, 78, 30))
    header(k, "#d8202c", 156)
    number(k, k.number(5) + "M", "", 82, 288, "#163a7c")
    tag(k, "Marine Corps Veteran", RED, 130)


@wisconsin("Wisconsin National Guard")
def guard(k):
    k.face = WHITE
    corner_flag(k)
    lilac = "#b9b9ea"
    k.add(rect(3.5, 3.5, 293, 143, "none", rx=8, stroke="#55585e", sw=.9), fit("honors.minuteman", 32, 78, h=78, hat=lilac, skin=lilac, coat=lilac, vest=lilac, legs=lilac, ink="#a4a4dc"))
    header(k, "#d8202c", 156)
    number(k, k.number(5) + "N", "", 74, 276, "#163a7c")
    tag(k, "Guard Member", RED, 100)


def service_banner():
    return (rect(18, 44, 48, 3, "#8a6a2c") + path("M20 47H64V104L58 101L52 104L46 101L42 104L38 101L32 104L26 101L20 104Z", "#c8202e") + rect(28, 54, 28, 38, WHITE) + star(42, 73, 9, "#f2c21c", stroke="#8a6a1c", sw=.6) +
            path("M22 47V60M62 47V60", "none", stroke="#d9a92c", sw=1.6) + rows(42, ("Duty · Honor · Country", 113, 6, 48, "#8a6a2c"), family=OLDSERIF))


wi("Gold Star Family", service_banner(), "Gold Star Family", 110, letter="P", ink="#163a7c", name="#d8202c")
wi("Lao Veterans", ring(38, 76, 27, "#f6e4e2", WHITE, "#d8322c", "LAO VETERANS", "OF AMERICA", inner=18, size=5.6, rim="#d8322c", spans=(170, 110), body=fit("medals.spread_eagle", 0, 0, w=28, c="#e8605a", dk="#d8322c")), "Lao Veterans of America", 142, chars="L20418", x0=70, name="#e0242c", red="#e0242c")
wi("Wisconsin Salutes Veterans", g(wave(18, 62, 52, 34, .1, 0, 1), 0, 0) + g(path("M42 60C30 52 20 44 12 46C16 60 24 70 34 74L36 84L30 96H52L48 84L50 74C60 70 66 58 70 46C60 46 52 54 42 60Z", "#6a4524", stroke="#2f1d0e", sw=1.2) + path("M38 58C38 48 48 48 50 56L46 66H40Z", WHITE, stroke="#2f1d0e", sw=.8) + path("M50 54L56 57L50 60Z", "#f2b21c"), 0, 0), "Salutes Veterans", 114, letter="Y", name="#e0242c", red="#e0242c")
wi("Civil Air Patrol", fit("badges.cap_shield", 42, 72, h=46, c="#1f3f8f", red="#d8202c") + path("M14 88C28 100 56 100 70 88L73 96C58 110 26 110 11 96Z", "#1f3f8f", stroke="#e8c02c", sw=1) + rows(42, ("CAP", 57, 7, 14, WHITE), ("US AIR FORCE AUXILIARY", 103, 5, 50, WHITE)), "Civil Air Patrol", 98, letter="R", x0=80)
wi("Law Enforcement Memorial", outline("Wisconsin", 40, 72, 66, WHITE, stroke="#2f5ab8", sw=1.4) + shield(42, 72, 22, 26, "#2f5ab8") + path("M22 92C34 84 44 70 54 60M38 78C32 78 30 74 32 70M46 70C52 74 56 72 58 68", "none", stroke="#2f7a3c", sw=2) + path("M50 60C48 52 56 48 61 52C64 58 58 64 50 60Z", "#d8202c", stroke="#7a0f18", sw=.8), "In Valor, There is Hope", 152, pair="LE", red="#1f3f8a", name="#c8203a", more=lambda k: k.add(rect(4, 112, 292, 2.4, "#1f3f9a"), rect(4, 115.4, 292, 2.2, INK)))

# ------------------------------------------------------------------ clubs and causes

wi("Ducks Unlimited", outline("Wisconsin", 48, 80, 58, "#f2b81c") + fit("motifs.duck_line", 46, 84, w=48, c="#1f7a3c") + fit("motifs.duck_flight", 34, 40, w=22, c=INK) + fit("motifs.duck_flight", 50, 54, w=18, c=INK), "Ducks Unlimited", 116, chars="D30617", name="#e0242c", red="#e0242c", x0=84)
wi("Freemason", fit("emblems.compass", 42, 78, h=62, gold="#c8b83c", navy="#24508a"), "Freemason", 82, chars="L27304", name="#e0242c", red="#e0242c", x0=86)
wi("Lions Foundation", fit("clubs.lions", 44, 70, h=60, gold="#e8c82c", blue="#1f5f9a") + rows(44, ("We Serve", 112, 9, 42, INK), style="italic"), "Lions Foundation", 116, pair="LC", x0=80)
wi("Donate Life", fit("clubs.donate_life", 44, 76, h=56), "Organ, Tissue & Eye", 136, letter="S", name="#a82a34", red="#a82a34", holed=True, x0=84)
wi("Nurses Change Lives", fit("motifs.heart", 42, 72, w=54, c="#d8203c") + path("M22 90C14 96 18 106 32 104C50 102 58 92 56 76", "none", stroke=INK, sw=2.4) + circle(56, 72, 7, "#d9dce0", stroke=INK, sw=1.6) + circle(56, 72, 3, "#8a8f98"), "Nurses Change Lives", 140, pair="WN", x0=80)
wi("Marquette University", word("M", 14, 50, 34, 42, "#f2b82c", "#1f4f8a", s=9, ew=1.6) + word("U", 38, 62, 32, 42, "#f2b82c", "#1f4f8a", s=9, ew=1.6), "Marquette University", 136, pair="MU", name=INK, red=INK, holed=True, x0=80)


def footprint(c="#a9a9ab", dk="#7d7e82"):
    o = path("M44 66C54 68 58 78 54 88C52 96 52 104 46 110C40 114 32 110 33 102C34 94 30 88 29 80C28 70 34 64 44 66Z", c, stroke=dk, sw=.7) + path("M36 76C40 72 48 74 48 80M38 100C42 104 46 102 47 97", "none", stroke=dk, sw=.8)
    return o + "".join(ellipse(x, y, a, b, c, rotate=r) for x, y, a, b, r in ((32, 56, 6, 8, -10), (42, 55, 3.6, 5, 6), (49, 58, 3.2, 4.4, 14), (54.6, 62.6, 2.8, 4, 24), (58, 69, 2.5, 3.4, 34)))


wi("Choose Life", footprint(), "Choose Life", 84, pair="CL", face="#f3f3f2", x0=84)


def reaching():
    """A small abstract child leaping over a golden arc."""
    return circle(36, 58, 5, "#f0642c") + path("M22 62C30 66 34 70 40 70C48 68 52 60 56 54C58 64 54 74 46 80C48 90 42 98 34 100C38 92 38 84 32 78C26 74 22 68 22 62Z", "#1f7fd0") + path("M20 104C40 106 58 98 68 80C72 100 48 116 20 104Z", "#f7a82c") + path("M44 44C48 42 52 44 52 48L46 52Z", "#1f7fd0")


wi("Celebrate Children Foundation", reaching(), "Celebrate Children", 126, letter="K", x0=78)


def starwoman():
    return "".join(g(line(0, -7, 0, -15, "#f2c21c", 2), 46, 50, 1, rotate=a) for a in range(0, 360, 40)) + circle(46, 50, 7.4, "#f7d23c", stroke="#d89a1c", sw=1) + path("M26 112C34 100 34 88 32 78C28 80 24 86 22 92M32 78C38 72 42 66 42 58M32 78C34 84 42 88 46 84M30 72C24 70 24 62 30 62C36 62 36 70 30 72ZM26 112C20 104 24 96 26 90", "none", stroke="#5a5ab0", sw=2.6, cap="round")


wi("Wisconsin Women's Health Foundation", starwoman(), "Women's Health Foundation", 158, chars="4RWMTK", x0=72)


@wisconsin("Cure Childhood Cancer")
def cure(k):
    p, y = "#5f3aa0", "#f7b832"
    k.face = WHITE
    k.add(path("M4 122C40 108 90 112 140 124C190 134 250 134 296 116V139C296 143 293 146 289 146H11C7 146 4 143 4 139Z", y), path("M4 122C40 108 90 112 140 124C190 134 250 134 296 116", "none", stroke="#c98a14", sw=.8))
    k.add(path("M10 128C22 100 44 84 50 60C54 44 46 24 36 24C24 24 16 40 20 54C26 82 44 100 66 122", "none", stroke="#c98a14", sw=12.6), path("M10 128C22 100 44 84 50 60C54 44 46 24 36 24C24 24 16 40 20 54C26 82 44 100 66 122", "none", stroke=y, sw=11))
    k.add(fit("motifs.heart", 42, 78, w=48, c="#8a5ac0"), g(path("M-4 14C-10 8 -10 2 -9 -1L-14 -8L-11 -10L-5 -4L-7 -14L-3 -15L0 -5L3 -15L7 -14L4 -3L11 -8L13 -5L7 4C7 10 5 13 3 15Z", "#5fc4d8"), 42, 78))
    k.add(rect(3.5, 3.5, 293, 143, "none", rx=8, stroke="#55585e", sw=.9))
    header(k, p)
    number(k, k.number(5), "CC", 82, 288)
    tag(k, "Help Cure Childhood Cancer", p, 152, style=None)


def gradient_plate(design, stops, words, w, name, art, pair="", letter="", ink=WHITE, x0=82, x2=1, y2=1, **kw):
    @wisconsin(design)
    def paint(k):
        k.face = k.lin(stops, x2=x2, y2=y2)
        if art:
            k.add(art(k) if callable(art) else art)
        header(k, name)
        number(k, k.number(5) + letter, pair, x0, 288, ink)
        tag(k, words, **{"fill": ink, "w": w, **kw})
    return paint


gradient_plate("American Foundation for Suicide Prevention", [(0, "#14b86c"), (.5, "#1f82be"), (1, "#3a2f9c")], "Save Lives. Bring Hope.", 158, WHITE,
               lambda k: circle(26, 70, 9, "none", stroke="#2f5fc0", sw=6).replace("/>", ' stroke-dasharray="9 5.1"/>') + "".join(lab(42, y, t, 7, INK, w, SANS, "700", "start") for t, y, w in (("American", 62, 28), ("Foundation", 69, 34), ("for Suicide", 76, 34), ("Prevention", 83, 34))) + lab(42, 96, "Wisconsin", 5, INK, 22, SANS, "700", "start"), letter="S", x0=86)
gradient_plate("Versiti", [(0, "#c8207a"), (.5, "#d8324a"), (.8, "#ee8a2c"), (1, "#f2b81c")], "BEACON OF HOPE", 136, "#f7d21c",
               lambda k: path("M190 4L236 146M296 6L244 146", "none", stroke="#ffffff", sw=9, opacity=.18) + path("M10 56L16 70L22 56M10 56C12 50 14 48 16 46M22 56C20 50 18 48 16 46", "none", stroke=WHITE, sw=1.6) + rows(48, ("versiti", 72, 15, 44, WHITE), family="Futura,'Trebuchet MS',sans-serif", weight="500") + rows(42, ("DONATION", 90, 8, 48, WHITE), ("SAVES LIVES", 100, 8, 56, WHITE), family="Futura,'Trebuchet MS',sans-serif", weight="500"), pair="VS", x0=80, x2=0, y2=1, style=None, family="Futura,'Trebuchet MS',sans-serif", weight="500", size=13)
gradient_plate("Rotary International", [(0, "#1c4a94"), (.2, "#2f5fa8"), (.36, "#ffffff"), (.62, "#ffffff"), (.8, "#2f5fa8"), (1, "#1c4a94")], "• Rotary · Service Above Self •", 176, WHITE, lambda k: (rim(k), fit("motifs.gear_wheel", 44, 78, h=62, gold="#f2a82c", dk="#f2a82c"))[1], ink=INK, x0=90, x2=0, y2=1, fill=WHITE, style=None, family=SANS, size=12)


@wisconsin("Medical College of Wisconsin")
def mcw(k):
    k.face = "#0f5f55"
    k.add(path("M42 58C34 50 26 50 20 54V70C28 66 36 68 42 72C48 68 56 66 64 70V54C58 50 50 50 42 58Z", WHITE), path("M42 58V72M24 57C30 55 36 57 40 61M24 62C30 60 36 62 40 66M60 57C54 55 48 57 44 61M60 62C54 60 48 62 44 66", "none", stroke="#0f5f55", sw=1), rows(42, ("MEDICAL", 82, 10, 48, WHITE), ("COLLEGE", 92, 10, 48, WHITE), ("OF WISCONSIN", 101, 7.6, 62, WHITE), family=OLDSERIF))
    header(k, WHITE)
    number(k, k.number(5), "MC", 78, 288, WHITE)
    tag(k, "knowledge changing life", WHITE, 152, style=None)


# ------------------------------------------------------------------ teams

@wisconsin("Green Bay Packers")
def packers(k):
    n = "#1f7a4c"
    k.face = "#eebb2c"
    k.add(rect(3.5, 3.5, 293, 143, "none", rx=8, stroke="#3a2f10", sw=1.2), ellipse(43, 78, 30, 20, n), ellipse(43, 78, 27, 17, WHITE), rows(43, ("G", 90, 34, 32, n), family=WIDE, weight="900"))
    header(k, n)
    number(k, k.number(5) + "G", "", 82, 276)
    tag(k, "Green Bay Packers", n, 132, family=SANS)


def brewers(design, art, words, w, pair):
    @wisconsin(design)
    def paint(k):
        k.face = "#12284c"
        k.add(art)
        header(k, WHITE)
        number(k, k.number(5), pair, 82, 288, WHITE)
        k.over(lab(152, 137, words, 13, "#f2b92c", w, "Rockwell,'Roboto Slab',Georgia,serif", "800"))
    return paint


GLD = "#e8b84a"
brewers("Milwaukee Brewers", ring(42, 75, 30, "#12284c", "#12284c", GLD, "MILWAUKEE", "BREWERS", inner=20, size=7, rim=GLD, spans=(140, 110), sw=1.6, body=path("M-11 12C-15 0 -13 -8 -9 -12L-5 -4C-5 -10 -4 -13 -1 -13C2 -13 3 -10 3 -5L7 -12C13 -6 14 2 10 12C4 16 -6 16 -11 12Z", GLD) + circle(1, 3, 6, WHITE, stroke="#12284c", sw=1) + path("M-3 0C-1 2 -1 5 -3 7M5 0C3 2 3 5 5 7", "none", stroke="#12284c", sw=.8)), "BREW CREW", 98, "AB")
brewers("Milwaukee Brewers M logo", outline("Wisconsin", 42, 76, 62, "#f2b92c") + word("M", 22, 62, 38, 28, "#12284c", WHITE, s=8, ew=1), "MILWAUKEE BREWERS", 136, "AC")


@wisconsin("Milwaukee Bucks")
def bucks(k):
    c = "#d9c9a0"
    k.face = "#1f4a34"
    k.add(path("M14 22V12H40M260 12H286V22M14 128V138H40M260 138H286V128", "none", stroke="#1f6fa8", sw=1.4), ring(42, 78, 29, "#1f4a34", "#1f4a34", c, "", "MILWAUKEE BUCKS", inner=21, size=5.4, spans=(None, 190), body=""),
          g(path("M-7 4L-14 0L-8 -4L-4 -8H4L8 -4L14 0L7 4L4 18H-4Z", c) + path("M-5 -8C-14 -10 -18 -18 -16 -28M-16 -16L-22 -20M-12 -12L-10 -24M5 -8C14 -10 18 -18 16 -28M16 -16L22 -20M12 -12L10 -24", "none", stroke=c, sw=2.6, cap="round") + path("M-6 1L-1 3M6 1L1 3M-2 14H2", "none", stroke="#1f4a34", sw=1.6), 42, 80))
    header(k, c)
    number(k, k.number(5), "MB", 80, 288, WHITE)
    tag(k, "FEAR THE DEER", c, 114, style=None)


@wisconsin("Elkhart Lake's Road America")
def road_america(k):
    k.face = "#0a0a0b"
    k.add(path("M18 104L20 88C14 80 16 74 26 74C34 74 36 66 32 58C28 48 34 40 46 38C56 36 60 44 56 54L50 74L44 104C42 112 34 110 34 102L36 92C36 86 28 86 26 92L22 106Z", "none", stroke="#cfd2d6", sw=1.8, join="round"))
    header(k, WHITE)
    number(k, k.number(5), "RA", 80, 286, WHITE)
    k.over(lab(152, 137, "ROAD AMERICA", 15, WHITE, 134, SANS, "700"))


# ------------------------------------------------------------------ UW campuses, one layout with each campus's mark

def badger(cx, cy, s=1.0):
    """A badger's striped head over a red sweater, facing out."""
    ear = circle(17, -31, 6.6, INK) + circle(17, -31, 3, WHITE)
    side = ear + path("M5 -38C18 -36 24 -24 20 -12C17 -4 10 0 6 2C10 -8 10 -26 5 -38Z", INK) + path("M20 -22L27 -16L20 -10Z", WHITE, stroke=INK, sw=1)
    o = side + g(side, s=-1, sy=1) + path("M-6 -38C-2 -40 2 -40 6 -38C10 -26 10 -10 6 2C10 6 6 10 0 10C-6 10 -10 6 -6 2C-10 -10 -10 -26 -6 -38Z", WHITE, stroke=INK, sw=1) + ellipse(0, 4, 5, 3.4, INK) + circle(-10, -17, 3, WHITE) + circle(10, -17, 3, WHITE) + circle(-9.4, -16.6, 1.4, INK) + circle(9.4, -16.6, 1.4, INK) + path("M-16 -23L-7 -20M16 -23L7 -20", "none", stroke=WHITE, sw=1.4)
    body = path("M-22 14C-12 6 12 6 22 14L30 30L22 36L16 28V42H-16V28L-22 36L-30 30Z", "#c5202e", stroke=INK, sw=1.4) + "".join(line(-14, y, 14, y, "#f4c8cc", 1) for y in (34, 38)) + word("W", -8, 14, 16, 15, WHITE, s=3.6)
    return g(body + o, cx, cy, s)


def pillar(c="#5f3a92"):
    """A domed hall on a hill, for a round badge."""
    return path("M-22 14L0 4L22 14C16 22 -16 22 -22 14Z", c) + rect(-11, -4, 22, 10, c) + rect(-6, -12, 12, 8, c) + path("M-6 -12C-6 -20 6 -20 6 -12Z", c) + line(0, -18, 0, -23, c, 1.2) + "".join(rect(x, -2, 2, 8, WHITE) for x in (-9, -5, -1, 3, 7))


def campus(design, art, words, w, ink=INK):
    wi(design, art, words, w, letter="U", name=INK, red=ink, x0=80, size=14)


def clock_tower():
    b = "#1f2f6b"
    return circle(42, 66, 25, b) + path("M36 90V62H48V90Z", WHITE) + rect(34, 56, 16, 7, WHITE) + path("M35 56L42 42L49 56Z", WHITE) + circle(42, 72, 3.6, b) + rect(38, 57.6, 2.6, 4.4, b) + rect(43.4, 57.6, 2.6, 4.4, b) + rows(42, ("UNIVERSITY OF WISCONSIN", 98, 5, 50, b), ("STOUT", 112, 16, 50, b), family=OLDSERIF, weight="500")


campus("UW–Madison", badger(42, 76, .86), "UW-Madison", 92)
campus("UW–Eau Claire", ring(42, 74, 30, "#1f3f7a", "#d8bc8a", "#d8bc8a", "UNIVERSITY OF WISCONSIN", "EAU CLAIRE", inner=21, size=6, rim="#1f3f7a", spans=(210, 80), body=g(fit("motifs.oak", 0, -6, h=24, c="#1f3f7a", dk="#1f3f7a", trunk="#1f3f7a"), 0, 0) + rect(-20, 5, 40, 8, "#d8bc8a") + rows(0, ("EXCELLENCE", 11.4, 7, 38, "#1f3f7a"), family=OLDSERIF)), "UW-Eau Claire", 104)
campus("UW–Green Bay", g(path("M0 -20C4 -26 10 -24 9 -18C6 -16 4 -14 5 -8C14 -8 22 -18 24 -30C32 -10 28 18 0 26C-28 18 -32 -10 -24 -30C-22 -18 -14 -8 -5 -8C-4 -14 -6 -18 0 -20Z", "#0f5a43") + path("M-20 -8L-10 4M-22 2L-10 10M20 -8L10 4M22 2L10 10M-12 18L-4 10M12 18L4 10", "none", stroke=WHITE, sw=1.6), 42, 76), "UW-Green Bay", 104)
campus("UW–La Crosse", path("M42 42H56C50 48 46 54 44 62C52 60 58 60 64 60C60 70 54 76 46 80H20L30 72V50L22 42Z", "#7a1f3a") + path("M48 62L56 66L46 68Z", "#d8b06a") + rect(20, 84, 46, 22, "#7a1f3a") + rows(43, ("UWL", 101, 18, 38, WHITE), family=OLDSERIF, weight="600"), "UW-La Crosse", 100)
campus("UW–Milwaukee", ellipse(42, 76, 33, 26, "none") + path("M10 82C12 58 34 46 62 52", "none", stroke="#f2b81c", sw=4) + g(fit("mascots.split_panther", 0, 0, h=34, red=INK, dk=INK), 46, 70) + path("M8 88H76L74 100H10Z", INK, stroke="#f2b81c", sw=1.2) + rows(42, ("MILWAUKEE", 98, 11, 60, WHITE), family=WIDE, weight="900"), "UW-Milwaukee", 104)
campus("UW–Oshkosh", rows(42, ("UNIVERSITY OF", 62, 8.6, 58, INK), ("WISCONSIN", 73, 11, 62, INK), ("OSHKOSH", 98, 13, 62, INK), family="'Gill Sans','Trebuchet MS',sans-serif", weight="600") + path("M10 80C26 74 40 86 74 78", "none", stroke="#f2b81c", sw=2.4), "UW-Oshkosh", 98)
campus("UW–Parkside", path("M12 44C30 50 54 50 72 44L70 92C60 100 50 104 42 108C34 104 24 100 14 92Z", "#0f5a3c", stroke=WHITE, sw=1.6) + path("M10 41C30 48 54 48 74 41L72 94C62 102 52 106 42 111C32 106 22 102 12 94Z", "none", stroke="#0f5a3c", sw=1.6) + rows(42, ("RANGERS", 59, 9.6, 48, WHITE), family=OLDSERIF) + fit("varsity.bear_face", 42, 82, h=40, c="#0a3a28"), "UW-Parkside", 98)
campus("UW–Platteville", ring(42, 74, 30, "#1f5aa8", "#1f5aa8", WHITE, "UNIVERSITY OF WISCONSIN", "PLATTEVILLE", inner=21, size=6, rim=WHITE, spans=(210, 100), body=word("M", -15, -12, 30, 26, "#ee6a2c", WHITE, s=7, ew=1) + rows(0, ("1866", -14, 5, 12, WHITE))) + circle(42, 74, 31, "none", stroke="#1f5aa8", sw=1.4), "UW-Platteville", 104)
campus("UW–River Falls", fit("mascots.falcon_mark", 42, 65, w=54, c="#c8202e", dk=INK, gold=INK) + lab(42, 106, "UWRF", 23, INK, 60, SANS, "900", style="italic", stroke=INK, sw=2.6) + lab(42, 106, "UWRF", 23, "#c8202e", 60, SANS, "900", style="italic"), "UW-River Falls", 104)
campus("UW–Stevens Point", ring(42, 74, 30, WHITE, WHITE, "#5f3a92", "UNIVERSITY OF WISCONSIN", "STEVENS POINT", inner=22, size=5.6, rim="#5f3a92", spans=(210, 120), body=pillar()), "UW-Stevens Point", 116)
campus("UW–Stout", clock_tower(), "UW-Stout", 72)
campus("UW–Superior", fit("mascots.stinger", 42, 76, h=70, gold="#f2b81c", dk=INK), "UW-Superior", 94)
campus("UW–Whitewater", g(fit("varsity.eagle_head", 0, 0, w=66, c="#5f3a92", grey="#b9bcc4", beak="#f4f4f6"), 42, 78), "UW-Whitewater", 110, "#5f3a92")
