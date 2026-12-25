"""Indiana's organization plates, on the frame in ind.py. Marks are plain
lettering and generic shapes; people are anonymous figures."""

import math

import clubs
import insignia as ins
from fitted import fit
from greatlakes import HAND, INK, NARROW, WHITE, WIDE, car_front, flag_stripes, flame, outline, ring, rows, shield, stethoscope
from ind import SLABBY, ind
import ind as I
from kit import OLDSERIF, circle, ellipse, g, line, path, poly, rect, star
from lettering import lab
from newengland import clip
from varsity import word

X, Y = 46, 74
FUT = "Futura,'Avenir Next','Trebuchet MS',sans-serif"
GILL = "'Gill Sans','Trebuchet MS',sans-serif"
IN = "Indiana"


def hoosier(cx, cy, h, fill, **kw):
    return outline(IN, cx, cy, h, fill, **kw)


ind("4-H Foundation", fit("motifs.clover", 47, 68, h=62, c="#0f9d57") + rows(47, ("www.in4h.org", 110, 8, 56, "#0f9d57"), family=OLDSERIF), None, "4-H Foundation", 100, line="#2fae5e", family=OLDSERIF, size=14)
ind("500 Festival", path("M22 42L74 46L68 104L14 98Z", "#1757a4") + path("M22 58C38 50 56 66 70 60L68 104L14 98Z", "#e3202b") + g(path("M0 10L6 4L16 3L20 -1H26L28 4L38 7L40 12H34A4 4 0 0 1 26 12H14A4 4 0 0 1 6 12H0Z", WHITE), 22, 70) + rows(41, ("500 FESTIVAL", 98, 9, 48, WHITE), family=WIDE, weight="900", rotate=4) +
    "".join(rect(64 + (i * 7) % 19, 42 + (i * 5) % 22, 2, 2, c) for i, c in enumerate(("#e3202b", "#f7b71d", "#1757a4", "#f7b71d", "#e3202b", "#1757a4", "#f7b71d", "#e3202b"))), "#0f56a8", "500FESTIVAL.COM", 134, size=14)


def bearded(c="#8a1f34"):
    """An anonymous bearded man in a bow tie, line work in an oval."""
    return (ellipse(0, 0, 31, 40, c) + ellipse(0, 0, 29.6, 38.6, "#fdfdfe") + path("M-24 24C-14 14 -8 14 -6 12H8C10 15 18 16 24 24C18 34 8 38.6 0 38.6C-8 38.6 -18 34 -24 24Z", c) + path("M-7 12L0 20L7 12L6 20L0 23L-6 20Z", WHITE) + path("M-5 18L0 21L5 18V24L0 21.6L-5 24Z", c) +
            path("M-13 -8C-14 -22 -6 -28 2 -27C12 -26 15 -18 13 -6C13 2 10 12 1 13C-8 13 -12 2 -13 -8Z", WHITE, stroke=c, sw=1.2) + path("M-15 -4C-19 -22 -8 -33 4 -31C16 -29 18 -16 15 -4C13 -12 12 -18 4 -20C-4 -18 -10 -20 -13 -12Z", c) + path("M-13 -4C-11 4 -7 3 -4 4C0 2 4 4 7 3C10 2 12 0 13 -4C14 6 9 16 1 16C-8 16 -12 6 -13 -4Z", c) +
            path("M-8 -8H-3M4 -8H9M0 -6L2 -1H-2M-3 7H5", "none", stroke=c, sw=1.3) + circle(-5.4, -5, 1.2, c) + circle(6.4, -5, 1.2, c))


ind("Abraham Lincoln's Boyhood Home", g(bearded(), 47, 75), "#8a1a2a", "Lincoln's Boyhood Home", 126, weight="500", size=11, chars="AL 4183", family=GILL)
ALZ = "#4a2168"
ind("Alzheimer's Association", rect(12, 45, 56, 57, ALZ) + rows(40, ("END", 71, 23, 46, WHITE), ("ALZ", 93, 23, 46, WHITE), weight="900"), ALZ, "ALZHEIMER'S ASSOCIATION", 152, family=GILL, size=11)
ind("American Diabetes Association", path("M31 80C28 74 24 68 26 66C29 64 32 70 33 72L31 52C31 48 35 48 36 52L38 64L38 46C38 42 43 42 43 46L44 64L46 49C47 45 51 46 50 50L49 66L52 57C54 54 57 56 56 59C55 68 55 76 50 82V88H34V84Z", WHITE, stroke="#5a5d63", sw=1.4) + circle(33.6, 50.5, 2, "#e3202b") +
    rows(44, ("STOP", 98, 12, 36, "#d3202f"), ("DIABETES", 108, 11, 60, INK)), "#d3182b", "American Diabetes Association", 146, size=10)
ind("American Foundation for Suicide Prevention", fit("clubs.lifebuoy", 47, 75, h=66, c="#3a7cc4", ink="#3a7cc4"), "#3f84cc", "American Foundation for Suicide Prevention", 152, family=NARROW, size=10)
ind("American Legion", fit("clubs.american_legion", 47, 75, h=66, blue="#1f3f7a", maroon="#1f3f7a"), None, "HOOSIER LEGIONNAIRE", 146, line="#27408a", family=OLDSERIF, style="italic", size=14, dated=INK, thin=True, low=False, weight="500")
ind("American Legion Auxiliary", rows(51, ("AMERICAN", 65, 9, 44, "#1c3a78"), ) + rows(43, ("LEGION", 80, 18, 66, "#1c3a78"), family=GILL) + rows(43, ("AUXILIARY", 93, 10, 66, "#c8202e"), family=GILL) + line(10, 84, 76, 84, "#c8202e", .8) + flag_stripes(11, 58, 15, 7), "#173a72", "AMERICAN LEGION AUXILIARY", 156, ink="#e0343f", dated="top", family=GILL, size=12)


def arts():
    return hoosier(50, 75, 70, "#2a7fc4") + circle(42, 55, 10, "#f7b71d") + path("M24 44C28 56 34 62 44 66C52 62 58 56 70 56C62 66 56 72 54 80C46 84 36 84 28 92C32 80 34 72 32 64C28 58 24 52 24 44Z", "#e3342c") + path("M30 88C44 90 60 82 68 72C66 88 50 98 36 96Z", "#b4cf3c") + path("M34 100C48 102 60 96 66 86C64 102 48 110 36 106Z", WHITE)


ind("Arts Trust", arts(), "#e3242f", "CELEBRATE THE ARTS", 148, family=WIDE, size=10)


def jigsaw():
    o = ""
    for x, y, c, d in ((-26, -26, "#3a86c8", (1, 1)), (1, -26, "#f2c21c", (0, 1)), (-26, 1, "#e3442c", (1, 0)), (1, 1, "#2f5fa8", (0, 0))):
        o += rect(x, y, 26, 26, c, stroke=INK, sw=1.4)
    for x, y, c in ((2, -12, "#3a86c8"), (-13, 2, "#3a86c8"), (13, -1, "#2f5fa8"), (-1, 13, "#e3442c"), (-28, 14, "#e3442c"), (14, 28, "#2f5fa8"), (28, -14, "#f2c21c"), (-14, -28, "#3a86c8")):
        o += circle(x, y, 5, c, stroke=INK, sw=1.4)
    return o


ind("Autism Awareness", g(jigsaw(), 46, 76), "#3a5fb4", "AUTISM AWARENESS", 148, size=13, weight="900")
ind("Black Expo", g(circle(0, 0, 32, INK) + path("M-31 -8A32 32 0 0 1 6 -31.4L-26 18.6A32 32 0 0 1 -31 -8Z", "#d8242f") + path("M-31 -8A32 32 0 0 1 -8 -31L-31 2Z", "#f2d21c") + path("M10 -30A32 32 0 0 1 31 4L-4 32A32 32 0 0 1 -12 29Z", "#6a4028") + path("M31 6A32 32 0 0 1 2 32L28 -14Z", WHITE), 47, 72) + hoosier(47, 72, 44, INK, stroke=WHITE, sw=1) + g(path("M-6 -8C-2 -10 4 -9 6 -6L10 -2L6 2C6 6 4 10 1 12C-2 8 -2 4 -3 1C-8 0 -9 -4 -6 -8Z", "none", stroke=WHITE, sw=1.2), 47, 70),
    "#1d1b1c", None, more=lambda k: k.over(rect(74, 123, 154, 12, "#e8a01c"), rect(74, 123, 154, 4, "#d8242f"), rect(74, 131, 154, 4, "#2f8a44"), rows(151, ("INDIANA BLACK EXPO, INC.", 133.4, 11, 146, WHITE), family=WIDE, weight="900", stroke=INK, sw=2)))
ind("Boys and Girls Club in Indiana Inc", path("M12 74L36 56C44 52 52 58 60 64L54 69C46 64 42 62 38 65L26 74L38 83C42 87 48 84 54 80M80 74L56 56C48 52 42 56 34 62L38 67C46 61 50 62 54 65L66 74L54 83C46 90 40 92 34 88L27 83", "none", stroke="#1f93d0", sw=4, join="round") + "".join(line(40 + i * 5, 68 + i * 1.6, 34 + i * 5, 76 + i * 1.6, "#1f93d0", 2.6) for i in range(4)),
    "#1f8fd0", "BOYS & GIRLS CLUBS", 144, dated=WHITE, size=13)
ind("Boy Scouts", fit("badges.scout_fleur", 47, 74, h=72, line_c="#c8242f", eagle="#1f3f8f", paper="#ffffff"), "#2f4aa8", "Scouting America", 134, dated=True, size=15)
RAY = "".join(g(path("M-1.4 -8L0 -19L1.4 -8Z", "#1f4fd0"), 26, 76, 1, rotate=r) for r in range(-180, 1, 20))
ind("Breakthrough T1D", RAY + rows(50, ("Breakthrough", 75, 9.4, 52, "#1c3aa8"), ("T1D", 84, 9.4, 17, "#1c3aa8"), ("Formerly JDRF", 91, 5, 28, "#1c3aa8")), "#0f4bf0", "Leading the movement to cure type 1 diabetes (T1D).", 158, dated=True, family=OLDSERIF, weight="500", size=10)
ind("Breast Cancer Awareness", path("M54 72C36 58 34 40 46 38C54 37 58 46 57 56C62 42 74 40 74 52C73 66 58 76 52 92L62 112L54 116L46 100C52 84 48 78 54 72Z", "none", stroke="#f08cb4", sw=6, opacity=.95) + rows(43, ("BREAST", 76, 12, 46, "#55565c"), ("CANCER", 90, 12, 46, "#55565c"), ("AWARENESS", 104, 12, 60, "#55565c"), family=OLDSERIF, weight="500"), "#ef79a8", "INDIANA BREAST CANCER AWARENESS TRUST", 158, size=8, weight="500", x0=108, x1=284)
ind("Cancer Support Community", "".join(g(path("M-1.8 -8L0 -20L1.8 -8Z", "#d3202f"), 45, 78, 1, rotate=r) for r in range(-80, 81, 20)) + path("M36 78A9 9 0 0 1 54 78Z", "#d3202f") + rows(45, ("CANCER SUPPORT", 87, 9, 66, INK), ("COMMUNITY", 97, 11, 72, INK)) + rows(45, ("COMMUNITY IS STRONGER THAN CANCER", 103, 4, 72, "#d3202f")), "#d32027", "CANCER SUPPORT", 150, size=16, family=GILL, weight="800", y=138)
ind("D.A.R.E. Indiana Trust", path("M10 42L78 40L80 104L62 102L10 106Z", "#1b191a") + rows(44, ("D.A.R.E.", 70, 23, 60, "#e3202b"), family=HAND, rotate=-14, stroke="#e3202b", sw=1) + rows(45, ("DRUG ABUSE", 86, 9, 56, WHITE), ("RESISTANCE", 93.6, 9, 56, WHITE), ("EDUCATION", 101, 9, 56, WHITE)), None, "D.A.R.E. INDIANA", 138, line="#e3202b", family="Impact,'Arial Black',sans-serif", weight="500", size=16, y=138)
ind("Delta Research and Educational Foundation", fit("greek.delta_crest", 43, 74, h=78, c="#d8342c"), "#e3242b", None, more=lambda k: k.over(rows(150, ("SISTERHOOD ▲ SCHOLARSHIP ▲ SERVICE", 134, 9, 148, WHITE), family=SLABBY), line(76, 136.6, 224, 136.6, WHITE, .7), rect(6, 116.8, 288, 3, "#f7a8a0")))
ind("Donate Life", fit("clubs.donate_life", 47, 68, h=36) + rows(46, ("Indiana", 109, 21, 62, INK), family="'Snell Roundhand','Apple Chancery',cursive", weight="600", rotate=-8), "#a4d46c", "Be an Organ, Tissue & Eye Donor!", 152, ink=INK, size=11)
ind("Down Syndrome Indiana", path("M34 112C40 96 56 84 58 62C58 48 50 42 45 50C38 62 42 84 60 104L54 110", "none", stroke="#f2b21c", sw=8) + path("M22 112C36 92 56 78 57 60C57 52 54 47 50 46", "none", stroke="#27436f", sw=8), "#f4b51c", "DOWN SYNDROME AWARENESS", 152, dated=WHITE, family=HAND, size=13, line=INK)
ind("Ducks Unlimited", hoosier(42, 72, 66, "none", stroke="#a9c48a", sw=1.4) + fit("motifs.duck_line", 47, 66, w=56, c="#4a7a34"), "#4d7a34", "DUCKS UNLIMITED", 106, family=OLDSERIF, weight="500", size=13)
ind("Environmental", circle(52, 66, 26, "#f7ad3c") + fit("fauna.dove_flying", 44, 76, w=8, c="#9fd8f0", dk="#9fd8f0", lt="#9fd8f0") + path("M16 38C24 40 32 48 38 58C48 60 60 62 70 74C74 76 78 80 82 86L74 88C68 92 60 96 52 98L36 104L26 114L24 104L30 94C22 84 16 60 16 38Z", INK) + path("M66 76C74 76 80 80 82 86L74 88L66 86Z", WHITE) + path("M78 84L86 88L78 90Z", "#f2b21c") + path("M30 96L36 104L26 114L22 106Z", WHITE) + path("M20 46L34 66M20 58L34 76M24 72L36 86", "none", stroke="#4a4f58", sw=1.4),
    None, "ENVIRONMENT", 110, line="#0f7a44", family=SLABBY, size=15, face="#bfe4f8", weight="900")


def responders():
    """A row of five overlapping profiles in caps, one colour to a service."""
    o = ""
    for x, y, s, c in ((66, 86, .72, "#e8b42c"), (56, 78, .86, "#d9dbdf"), (44, 71, 1, "#1f7a44"), (28, 62, 1.16, "#e3202b"), (12, 54, 1.3, "#1f63b4")):
        o += g(path("M-9 60V-2C-10 -6 -8 -10 -5 -12L-12 -14C-10 -18 6 -20 10 -14L16 -11L9 -10C12 -6 10 -2 14 3L10 5C11 10 8 12 4 12C6 20 12 26 12 60Z", c, stroke=INK, sw=1.2), x, y, s)
    return o


ind("First Responders", lambda k: clip(k, responders(), "M6 30H92V118H6Z"), "#2b2540", None, more=lambda k: k.over(rows(93, ("SAVING", 131, 7, 30, WHITE), ("LIVES", 138, 7, 24, WHITE)), g(path("M-6 -6C-3 -5 3 -5 6 -6C6 3 4 6 0 8C-4 6 -6 3 -6 -6Z", "none", stroke="#4a90d8", sw=1.6), 118, 132), g(path("M-2 -7H2V-2H7V2H2V7H-2V2H-7V-2H-2Z", "#e3202b"), 138, 132), g(path("M-6 -6H6L5 3L0 7L-5 3Z", "none", stroke="#3f9a54", sw=1.6), 158, 132),
                                                                                                                                star(178, 132, 8, "#d9dbdf", points=6), star(198, 132, 8, "#e8b42c"), g("".join(line(0, -7, 0, 7, "#d9dbdf", 3).replace("<line", f'<line transform="rotate({a})"') for a in (0, 60, 120)), 216, 132)), x0=106, x1=284)


def giraffe():
    return g(circle(0, 0, 26, "#0f7a64") + path("M-8 26C-10 10 -8 0 -4 -6L-14 -8L-10 -12L-3 -11L-4 -20L-1 -20L1 -12L4 -13L5 -21L8 -20L7 -11L16 -14L12 -8C18 -2 22 2 21 6C18 10 12 8 8 6C6 12 8 20 10 25Z", WHITE) + "".join(ellipse(x, y, a, b, "#0f7a64") for x, y, a, b in ((-1, 6, 2.4, 3), (4, 14, 2.4, 3), (-3, 16, 2, 3), (2, -3, 2, 1.6), (0, 23, 2.4, 2.4))), 40, 59)


ind("Fort Wayne Zoological Society, Inc", giraffe() + rows(41, ("FORT WAYNE", 94, 8, 48, "#0f7a64")) + rows(25, ("Z", 111, 18, 15, "#0f7a64"), family=WIDE, weight="900") + circle(42, 104.6, 6, "none", stroke="#7ab83c", sw=3.4) + circle(57, 104.6, 6, "none", stroke="#2f9ad0", sw=3.4) + circle(42, 104.6, 2, "#7ab83c") + circle(57, 104.6, 2, "#2f9ad0"), "#0f7a64", "INSPIRING PEOPLE TO CARE", 154, dated=True, size=11, family=FUT)
FB = "#2a86cc"
ind("Fraternal Order of Police", clubs.mono(ring(47, 71, 32, WHITE, FB, FB, "INDIANA", "FRATERNAL ORDER OF POLICE", inner=20, size=6.4, rim=FB, spans=(90, 210)) + star(47, 71, 25, FB, stroke=WHITE, sw=1.6) + circle(47, 71, 9, WHITE, stroke=FB, sw=1.2) + rows(47, ("FOP", 74, 8, 14, FB)), FB, WHITE), None, "FRATERNAL ORDER OF POLICE", 150, line=FB, family=GILL, size=11, y=132)
ind("Freemason", fit("emblems.compass", 47, 74, h=58, gold="#c9a24a", navy="#2f4a86"), "#0f2f66", "FREEMASON", 130, family=WIDE, weight="900", size=14, y=137)
ind("Future Farmers of America (FFA) Trust", fit("badges.corn_seal", 47, 72, h=76, gold="#e8c02c"), "#0f5ca8", "www.inffa.org", 76, ink="#f2d21c", size=11)
ind("Golf Foundation", g(circle(0, 0, 33, "#d9dce0") + circle(-3, -4, 28, "#eef0f2") + "".join(circle(x * 6 + (y % 2) * 3, y * 5.4, 1.5, "#c4c8ce") for y in range(-5, 6) for x in range(-5, 6) if (x * 6 + (y % 2) * 3) ** 2 + (y * 5.4) ** 2 < 900), 46, 74) + rows(46, ("INDIANA", 72, 15, 62, "#1c2b52"), ("GOLF", 88, 20, 60, "#c9a24a"), weight="900"), "#1c2748", "INDIANAGOLF.ORG", 154, dated=True, family=FUT, weight="800", size=14, y=137)
GW = "#0f6f52"
ind("Greenways Foundation", ring(46, 74, 33, GW, WHITE, WHITE, "GREENWAYS", "FOUNDATION", inner=22, size=8.4, spans=(120, 130), body=path("M-22 0A22 22 0 0 1 22 0Z", GW) + "".join(rect(x, -h, 5, h, WHITE) for x, h in ((-15, 5), (-9, 10), (-3, 14), (3, 8), (9, 11))) + path("M-22 2C-12 -2 8 8 22 1M-20 9C-8 4 6 14 20 8M-14 16C-6 12 6 19 14 15", "none", stroke="#2f7ab0", sw=2) + g(fit("motifs.moto", 0, 5, w=1, c=WHITE) + circle(-5, 4, 3, "none", stroke=GW, sw=1.2) + circle(6, 4, 3, "none", stroke=GW, sw=1.2) + path("M-5 4L-1 -1L4 -1L6 4M-1 -1L1 4L4 -1", "none", stroke=GW, sw=1.1), 0, 0)), "#0f7a55", "I SUPPORT TRAILS!", 148, size=13)
ind("Habitat for Humanity", fit("clubs.habitat", 47, 65, w=54) + rows(47, ("Habitat", 98, 15, 48, "#1f5f8f"), ("for Humanity", 107, 8.6, 50, "#1f5f8f"), weight="900"), "#0f5aa4", "Help build it!", 80, size=13, family=GILL)
ind("Health Foundation of Greater Indianapolis", path("M34 50C24 38 12 44 14 62C16 82 28 94 40 88C52 94 62 78 60 62C58 46 44 42 36 50Z", "#1f8a4c") + path("M36 50C35 42 40 36 46 34C48 42 44 48 36 50Z", "#1f8a4c") + path("M54 104C34 88 26 80 27 70C28 60 42 58 53 68C62 58 78 60 78 72C78 84 66 92 54 104Z", "#e3202b", stroke=WHITE, sw=2), None, "To Your Health", 152, line="#0f8a4a", family=WIDE, weight="900", size=14, y=138)
ind("Indiana Association of Chiefs of Police Foundation", hoosier(43, 74, 70, INK) + rect(24, 62, 36, 9, INK) + rect(25.6, 64.4, 36, 4, "#1f7ac0") + rect(25.6, 62.6, 36, 1.4, WHITE) + rect(25.6, 69, 36, 1.4, WHITE), "#174f7c")


def curly_kids():
    a = circle(-11, -8, 14, "#4a3fa8") + "".join(circle(-11 + 15 * math.cos(t), -8 + 15 * math.sin(t), 4, "#4a3fa8") for t in (i * .52 for i in range(12))) + circle(-11, -4, 11.4, "#a8784a") + circle(-15, -7, 1.6, INK) + circle(-7, -7, 1.6, INK) + path("M-15 0C-12 3 -10 3 -7 0", "none", stroke=INK, sw=1.4)
    b = path("M4 4C4 -8 28 -8 30 6C32 18 32 26 26 30L22 22H8L4 30C0 24 2 12 4 4Z", "#4a3fa8") + circle(16, 12, 11, "#f2dcae") + circle(12, 10, 1.6, INK) + circle(20, 10, 1.6, INK) + path("M11 16C14 20 18 20 21 16", "none", stroke=INK, sw=1.4) + path("M10 -10L18 -4L26 -10V2L18 -3L10 2Z", "#f0288c")
    return a + b


ind("Indiana Association of Pregnancy Centers", g(curly_kids(), 40, 72, 1.06), None, "Choose Life", 94, line="#f0289c", family=HAND, size=18, y=136)
RB = "#1f5fb0"
ind("Indiana Association of Realtors, Inc.", hoosier(43, 76, 78, "none", stroke="#5a93d0", sw=1) + rect(30, 45, 30, 30, RB) + rows(45, ("R", 71, 31, 22, WHITE), family=SLABBY, weight="900") + rows(45, ("REALTOR", 83, 7, 32, RB)), "#0f56a4", "INDIANA ASSOCIATION OF REALTORS", 154, dated="top", family=OLDSERIF, size=9.4, y=132)


def wheelman(c="#f2b21c"):
    return circle(-13, 10, 10, "none", stroke=c, sw=2.4) + circle(14, 10, 10, "none", stroke=c, sw=2.4) + path("M-13 10L-5 -2H9L0 10ZM9 -2L14 10M-5 -2L-8 -8M9 -2L8 -7L13 -8M-6 -8C-4 -18 6 -20 10 -14L8 -7M-6 -8L2 -2L0 10", "none", stroke=c, sw=2.4, join="round") + circle(12, -21, 4, c)


ind("Indiana Bicycle Coalition", path("M66 58V96C60 98 58 104 52 104C46 110 40 106 34 110C28 108 24 112 18 108L24 98", "none", stroke="#1f5f9f", sw=2.6) + rows(48, ("bicycle", 56, 13, 50, "#1f5f9f"), ("i n d i a n a", 62.6, 6, 48, "#1f5f9f"), family=FUT) + g(wheelman(), 44, 86, .92), "#1262a8", None, more=lambda k: k.over(rows(90, ("I", 137, 16, 5, WHITE)), rows(117, ("Share", 137, 16, 42, WHITE), style="italic"), rows(183, ("The Road", 137, 16, 70, WHITE))), low=False)
ind("Indiana Coal Mining Institute", rect(10, 38, 58, 76, "#1d1c1f", rx=5) + ellipse(39, 72, 30, 19, WHITE, rotate=-14) + path("M12 92C30 104 56 92 70 66C64 96 38 110 14 100Z", WHITE) + rows(40, ("Friends", 71, 14, 46, "#1f86c8"), ("of Coal", 83, 12, 36, "#1f86c8"), rotate=-12), "#1f1d1f", "COAL KEEPS THE LIGHTS ON!", 130, dated=True, thin=True, family=NARROW, size=11, y=133)


def owls():
    def owl(b, bl, s, book):
        o = path("M-15 -14L-20 -28L-8 -24C-4 -26 4 -26 8 -24L20 -28L15 -14C20 0 18 22 0 24C-18 22 -20 0 -15 -14Z", b) + ellipse(0, 8, 9, 12, bl) + circle(-7, -10, 8, WHITE, stroke="#5fae3c", sw=2) + circle(7, -10, 8, WHITE, stroke="#5fae3c", sw=2) + circle(-6, -9, 3, INK) + circle(6, -9, 3, INK) + path("M-3 -4H3L0 2Z", "#f2a51c") + path("M-10 24H-3M3 24H10", "none", stroke="#f2a51c", sw=3)
        return g(o + (path("M-12 4L0 7L12 4V16L0 19L-12 16Z", "#5fae3c", stroke="#2f7a2c", sw=1) if book else rect(-4, 5, 8, 11, "#e9ecef", stroke="#7a7f86", sw=1)), 0, 0, s)
    return g(owl("#6a3a1c", "#c98a4a", 1.12, True), 34, 76) + g(owl("#9a5428", "#f0c48a", .68, False), 66, 88)


ind("Indiana Department of Education", owls(), "#8bc540", "Hoosier Family of Readers", 134, size=11, family=GILL)
ind("Indiana Emergency Medical Services Association (IEMSA)", ring(48, 74, 33, WHITE, "#1f4f9f", "#1f4f9f", "EMERGENCY", "MEDICAL SERVICES", inner=21, size=8, rim="#1f4f9f", spans=(120, 200), body=fit("motifs.star_of_life", 0, 0, h=34, blue="#e8d42c", gold="#1f4f9f")), "#1d1b1c", None, more=lambda k: k.over(rect(74, 122, 150, 16, WHITE), rows(149, ("Supporting EMS", 134.6, 14, 144, "#1f4fa8"))))
ind("Indiana Fever", fit("sports.basketball", 30, 82, h=30, c="#d8242f", seam="#f4f4f6") + g(path("M0 0C14 -10 30 -8 52 -26C48 -10 38 -8 30 -6L27 6H40L36 14H24L20 34H8L15 -2C8 0 4 4 2 8Z", "#0c2340", stroke="#f7b71d", sw=2.4) + path("M6 0C18 -8 32 -8 46 -18C40 -10 32 -10 25 -8L21 10H34M20 13L15 30H12L19 -2Z", "#d8242f"), 24, 72), "#c8202e", "FEVER FUND", 118, dated=True, family=FUT, weight="800", size=16, y=138)
ind("Indiana Motor Truck Association", rows(42, ("PUT THE", 57, 21, 62, "#1c3f80"), ("PHONE", 82, 24, 60, "#d8202e"), ("DOWN", 114, 32, 60, "#d8202e"), family="Impact,'Arial Narrow',sans-serif", weight="500") + line(12, 62, 72, 62, "#d8202e", .8) + line(12, 86.4, 72, 86.4, "#d8202e", .8), "#174a86", "INTRUCKING.ORG", 126, size=13, weight="800")
ind("Indiana Music Education Association Foundation", g(fit("motifs.apple", 0, 0, h=80, c="#a01f3a", hi="#a01f3a", leaf="#a8b43c", stem="#a8b43c"), 45, 74) + path("M50 54V96C50 104 40 104 40 98M50 54C56 60 56 66 48 72C36 78 34 88 44 92C56 94 58 80 48 80C42 80 42 88 48 88", "none", stroke=WHITE, sw=2.6), "#b0a838", "MUSIC IN OUR SCHOOLS", 150, ink=INK, family=GILL, size=12)
ind("Indiana Organization for Nursing Leadership", g(stethoscope(), 44, 74, 1.02), "#0b0a0c", "BE A NURSE", 124, dated=WHITE, family=WIDE, weight="900", size=15, stroke="#c8202e", sw=2.4, y=137)


def triangle_flag():
    return path("M46 52L80 94H12Z", "#f2d21c") + path("M46 56L73 90H19Z", "#1f5aa8") + "".join(star(x, y, 3.4, WHITE) for x, y in ((46, 65), (39, 74), (53, 74), (33, 83), (46, 83), (59, 83))) + rows(46, ("PATRIOT", 73, 5, 22, "#f2d21c"), ("GUARD RIDERS", 80, 6, 36, "#f2d21c")) + rect(12, 92, 68, 6, "#1f8a4c") + rows(46, ("Riding With Honor and Respect", 96.8, 5, 62, "#f2d21c"))


ind("Indiana Patriot Guard Riders", triangle_flag(), "#f9c21c", "PATRIOT GUARD RIDERS", 164, ink="#1f5aa8", family=WIDE, weight="900", size=11, y=133)
ind("Indiana Sheriffs' Association", star(46, 78, 34, "#b98a4a", .44, stroke="#6a4a1c", sw=1.4) + "".join(circle(46 + 34 * math.cos(a), 78 + 34 * math.sin(a), 3, "#d9b06a", stroke="#6a4a1c", sw=.8) for a in (math.radians(-90 + 72 * i) for i in range(5))) + circle(46, 78, 13, "#6a4a1c") + circle(46, 78, 11, "#3f7a4a") + circle(46, 75, 5, "#f2b21c") + path("M36 80C42 76 50 82 56 79L54 86H38Z", "#8ab84a") +
    g(ins.arc_text("SUPPORTER", 40, 0, 10, INK, span=78, family=GILL, weight="800"), 46, 88), "#1d1b1d", "LAW ENFORCEMENT, CORRECTIONS, COURT SECURITY", 152, family=NARROW, size=10, y=134)
ind("Indiana Shrine Association", fit("badges.scimitar", 46, 75, h=60), None, "Indiana Shriner", 124, line=INK, family=SLABBY, size=14, y=134)
ind("Indiana Soccer", shield(47, 74, 60, 66, "#f4f4f6", "#1c2f5f", 3) + "".join(rect(x, 58, 6, 34, "#1c2f5f") for x in (22, 34, 54, 66)) + rect(18, 48, 58, 14, "#1c2f5f") + rows(47, ("Indiana", 56, 11, 44, "#e3323c"), ("SOCCER", 62, 5.4, 26, WHITE), weight="900") + path("M38 66H56C56 76 52 80 49 82V88H54V91H40V88H45V82C42 80 38 76 38 66Z", "#f2c21c", stroke="#8a6a1c", sw=.8) + path("M12 92C30 86 64 86 82 92L79 102C62 96 32 96 15 102Z", "#d8242f") + rows(47, ("LIVE WITH GOALS", 97.4, 6, 54, WHITE), family=OLDSERIF), "#10254f", None,
    more=lambda k: (k.add("".join(rect(6 + i * 11, 118 + (i % 2) * 9, 11, 9, "#1f3f78") for i in range(26))), k.over(rows(120, ("WE SUPPORT INDY", 136, 14, 104, WHITE), family=FUT, weight="800"), star(179, 131, 6, "#d8242f"), rows(208, ("ELEVEN", 136, 14, 46, WHITE), family=FUT, weight="800"))), low=False)
RT = "#1f3f9a"
ind("Indiana Society for Respiratory Care", ring(46, 74, 33, WHITE, RT, RT, "RESPIRATORY", "THERAPIST", inner=22, size=8, rim=RT, spans=(150, 130), sw=2, body=rows(0, ("RT", 7, 21, 34, WHITE)) + path("M0 -18V18M-10 -14C-4 -16 4 -16 10 -14M-4 -8C6 -4 -6 2 4 8C-2 12 2 14 0 18", "none", stroke="#a9c4f0", sw=1.6)), "#1c3f98", "RTs SAVE LIVES", 136, dated="top", size=15, family=GILL, weight="800", y=134)
ind("Indiana State Council Knights of Columbus Charity Fund Inc.", hoosier(43, 75, 78, "none", stroke=INK, sw=1.4) + fit("clubs.knights_of_columbus", 43, 69, h=60), None, "INDIANA KNIGHTS OF COLUMBUS", 154, line=INK, dated=INK, thin=True, size=12, family=NARROW, y=134)


def trooper_badge():
    return ins.wave(14, 48, 62, 44, .08, 0, .8) + g(path("M-26 -22C-14 -18 -6 -26 0 -26C6 -26 14 -18 26 -22L22 -8H-22Z", "#c9ccd2", stroke=INK, sw=1) + rect(-24, -8, 48, 28, "#d9dce1", stroke=INK, sw=1.2) + circle(0, 4, 8, "#f4f4f6", stroke=INK, sw=1) + rect(-26, -4, 52, 7, INK) + rows(0, ("INDIANA", -10, 6.6, 34, INK), ("STATE POLICE", 18, 6.6, 42, INK), family=OLDSERIF), 45, 78)


@I.indiana("Indiana State Police Memorial")
def police_memorial(k):
    I.sheet(k, k.lin([(0, "#6fb0e0"), (.7, "#a9d2ee"), (1, "#9ccaea")]))
    k.add("".join(ellipse(x, y, a, b, "#ffffff", .55) for x, y, a, b in ((110, 40, 50, 9), (220, 66, 60, 12), (150, 100, 70, 10), (60, 118, 40, 8), (270, 108, 30, 7), (180, 84, 40, 8))), trooper_badge())
    I.heading(k)
    I.dates(k, INK, INK)
    k.over(I.recycle(20, 132, INK))
    I.spread(k, k.number(4, 2), 95, 283, 43, 61, 7.6)
    I.tagline(k, "REMEMBERING OUR HEROES", INK, 150, 13, 134, NARROW)


ind("Indiana Volunteer Firefighter", ring(47, 74, 35, "#c8303c", "#f6e9e6", WHITE, "INDIANA VOLUNTEER FIREFIGHTER'S", "ASSOCIATION, INC.", inner=25, size=6, spans=(200, 120), body=hoosier(0, 0, 42, "#8fc8e4", stroke="#2f6a9a", sw=.8) + flame(2, 2, 30, "#e3342c", "#f7a51c")), None, "SAVING INDIANA LIVES", 128, line="#d8303c", family=OLDSERIF, style="italic", size=12, chars="VF 3862", y=134)
ind("ISTA", rect(26, 48, 40, 58, "#d3202b", rx=7) + "".join(rows(x, (t, y, 26, w, WHITE), family=FUT, weight="800") for t, x, y, w in (("is", 46, 75, 28), ("ta", 46, 98, 29))) + rect(39, 40, 13, 9, "#d3202b", rx=3) + path("M46 40C46 36 50 35 53 36C52 40 49 41 46 40Z", "#d3202b") + rows(46, ("FOUNDATION", 113, 6, 40, "#d3202b")), "#d3202b", "SUPPORT STUDENT SUCCESS", 156, dated=True, family=NARROW, size=13)


def wheel_star():
    cols = ("#e3202b", "#f28a1c", "#f2d21c", "#3f9a44", "#2f6fc4", "#6a3f9a", "#8a5a34", "#17171b", "#7ac8e8", "#f29ac0")
    o = "".join(path(f"M{31 * math.cos(a):.1f} {31 * math.sin(a):.1f}A31 31 0 0 1 {31 * math.cos(b):.1f} {31 * math.sin(b):.1f}", "none", stroke=c, sw=5) for i, c in enumerate(cols) for a, b in ((math.radians(i * 36 - 90), math.radians(i * 36 - 53)),))
    return o + "".join(g(line(0, -4, 0, -17, "#6a4fa8", 4), rotate=r) for r in range(45, 360, 45)) + circle(-5, -14, 5, "#f7b71d")


ind("IYG Group", g(wheel_star(), 46, 74), "#5a2a8c", "www.IYG.org", 90, dated=True, size=15, weight="500", family=GILL)
ind("Indianapolis Colts", path("M22 50L18 44H38L36 52C32 58 29 66 29 74A17 17 0 0 0 63 74C63 66 60 58 56 52L54 44H74L70 50C73 58 75 66 75 74A29 29 0 0 1 17 74C17 66 19 58 22 50Z", "#0f3f86") + "".join(circle(x, y, 1.5, WHITE) for x, y in ((23, 74), (69, 74), (26, 60), (66, 60), (28, 88), (64, 88), (46, 97))), "#0f3f7c", "INDIANAPOLIS  COLTS", 150, dated=True, size=13, family=WIDE, weight="900")


def winged_wheel():
    """A figure on a pedestal: an anonymous racing trophy in grey."""
    return path("M40 78C34 70 36 62 40 58C36 54 38 46 43 47C48 48 47 54 45 57L56 50L58 53L48 62C52 70 52 74 50 78Z", "#8a8d93") + circle(42, 43, 3.6, "#8a8d93") + path("M54 48L62 44M34 78H56L58 84H32Z", "#6d7077", stroke="#6d7077", sw=1.6) + "".join(rect(24 + i * 5, 72 + (i % 2) * 4, 5, 4, "#3a3c42") for i in range(3))


ind("Indianapolis Motor Speedway Museum", winged_wheel() + rows(45, ("INDIANAPOLIS", 91, 9, 62, INK), ("MOTOR", 99, 9, 34, INK), ("SPEEDWAY", 107, 9, 50, INK), ("MUSEUM", 115, 9, 42, "#d3202b"), weight="900"), "#1f1d1f", "www.indyracingmuseum.org", 126, size=11, y=134)
ind("Indianapolis Zoological Society", rect(36, 60, 44, 44, "#2a4a2c") + fit("varsity.tiger_face", 58, 83, h=42) + rows(48, ("INDIANAPOLIS", 57, 13, 64, INK), family=NARROW, weight="900") + rows(25, ("ZOO", 70, 14, 20, INK), family=NARROW, weight="900"), "#6abf1c", "PROTECTING NATURE", 152, dated=True, size=13, family=NARROW)
ind("IUOE Local 150 Scholarship Fund, Inc.", ring(47, 74, 33, "#d8303c", WHITE, WHITE, "INTERNATIONAL UNION OF", "OPERATING ENGINEERS", inner=24, size=6, spans=(190, 150), body=circle(0, 0, 24, "#1f4f9f") + circle(0, 0, 17, WHITE) + "".join(g(line(0, -17, 0, -13.6, INK, .8), rotate=r) for r in range(0, 360, 20)) + path("M-10 8L12 -8", "none", stroke="#d8303c", sw=2) + circle(-3, 3, 3, "#d8303c")), "#fbbf1c", "OPERATING ENGINEERS", 152, ink=INK, dated=True, size=12)
ind("Kids First Trust", rows(46, ("Kids First", 58, 17, 66, "#d8303c"), family=HAND, rotate=-3) + g(fit("clubs.handprint", 0, 0, h=42, palm="#0f7a4a", fingers=("#0f7a4a",) * 4, thumb="#0f7a4a"), 30, 86, 1, rotate=-14) + g(fit("clubs.handprint", 0, 0, h=42, palm="#0f7a4a", fingers=("#0f7a4a",) * 4, thumb="#0f7a4a"), 62, 86, -1, 1, rotate=14), "#fbf21c", "PREVENTING CHILD ABUSE", 154, ink="#1f7a3c", thin=True, family=FUT, size=11, y=133)


def expedition():
    return (rect(18, 38, 54, 74, "#f7e23c") + path("M34 38H66V104L40 112L18 108V62Z", "#f2d21c") + path("M16 112C14 90 18 74 26 66C20 62 22 54 28 52L22 46C30 38 42 40 46 48L38 52C42 56 40 64 36 66C44 72 50 82 62 84L60 90C52 90 46 88 42 84L44 112Z", "#1f5fa8") + path("M46 112C46 98 50 90 56 86C52 80 56 74 62 75C68 76 68 84 64 87C72 92 74 100 74 112Z", "#1f5fa8") + star(24, 108, 7, "#e3202b") +
            g(ins.arc_text("Where it Began", 40, 0, 9, "#e3202b", span=80, family=HAND, weight="700"), 48, 88))


ind("Lewis and Clark Expedition", expedition(), "#f0342c", "LEWIS and CLARK EXPEDITION", 160, size=11, family="Impact,'Arial Narrow',sans-serif", weight="500", y=134)
ind("Lions of Indiana", fit("clubs.lions", 48, 74, h=68), None, "WE  SERVE", 84, line=INK, dated=INK, size=14, style="italic", y=136, low=False)
ind("Little Red Door Cancer Agency", rows(26, ("little", 58, 19, 32, INK), family=OLDSERIF, weight="500") + rows(36, ("red", 74, 19, 24, INK), family=OLDSERIF, weight="500") + rows(26, ("door", 90, 19, 34, INK), family=OLDSERIF, weight="500") + rows(61, ("cancer", 66, 7.4, 22, INK), ("agency", 74, 7.4, 22, INK), family=OLDSERIF, weight="500") + rect(46, 80, 24, 30, "#d8242f") + path("M50 84L60 80V114L50 110Z", WHITE, stroke="#d8242f", sw=2) + circle(57, 98, 1.6, "#d8242f"), "#d8242f", None, more=lambda k: k.over(rows(150, ("Making the most of life and", 129, 11, 152, WHITE), ("the least of cancer since 1945.", 140, 11, 150, WHITE), family=HAND)))
ind("Marine Foundation of Indiana", hoosier(36, 80, 62, "#a9c4e8", stroke="#c8303c", sw=1.4) + rows(24, ("M", 60, 11, 10, "#2f5fb0"), ("F", 73, 11, 7, "#2f5fb0"), ("I", 86, 11, 4, "#2f5fb0"), weight="900") + path("M34 76L58 62L40 74Z", WHITE) + star(39, 73, 7, WHITE) + rows(64, ("MARINE", 104, 8, 34, "#e3202b"), ("FOUNDATION", 110.6, 6, 38, "#e3202b"), ("OF INDIANA, INC.", 116, 4.4, 38, "#e3202b")), "#e3202b", "HELPING MARINES", 126, size=12, y=134)
MW = "#0f4a66"
ind("Meals on Wheels", g(car_front(MW), 41, 58, .9) + rows(41, ("MEALS", 87, 18, 44, MW), family=NARROW, weight="900") + circle(41, 95, 8, "#a8cf3c") + rows(41, ("on", 98, 10, 11, MW)) + rows(41, ("WHEELS", 117, 17, 54, MW), family=NARROW, weight="900"), "#0c3f5c", "Together We Deliver", 142, size=14, family=SLABBY, weight="900")
TEAL = "#14a0a4"
ind("National Ovarian Cancer Coalition", path("M34 112C42 96 52 90 50 70C48 56 38 58 38 68C38 78 50 86 50 100C50 106 44 110 40 114", "none", stroke="#7fd0dc", sw=5) + path("M44 60C52 60 54 74 48 86", "none", stroke=TEAL, sw=5) + "".join(g(line(0, -8, 0, -15, "#7fd0dc", 1.8), 44, 58, 1, rotate=r) for r in (-60, -30, 0, 30, 60)), "#129a9e", "NATIONAL OVARIAN CANCER COALITION", 154, dated="top", size=8.6, family=GILL, y=132)
ind("National Rifle Association", ring(47, 74, 33, "#d3202b", "#d3202b", WHITE, "NATIONAL RIFLE ASSOCIATION", "OF AMERICA", inner=24, size=6.6, rim=INK, spans=(230, 80), body=circle(0, 0, 24, "#d3202b") + fit("medals.spread_eagle", 0, 0, w=42, c="#1f1b1c", dk="#000000")), "#e3202b", "TEACHING FREEDOM", 146, ink="#f7e21c", size=15, weight="500", y=138)
ind("National Sisterhood United for Journeymen Linemen", hoosier(46, 74, 66, "none", stroke="#8d9199", sw=1, opacity=.9) + rect(44, 40, 5, 74, INK) + rect(27, 41, 38, 3.4, INK) + path("M36 72L30 84L34 96M34 74C30 68 34 62 38 64L44 74L38 84L44 92", "none", stroke=INK, sw=5) + circle(35, 62, 4, INK) + "".join(star(x, y, 4, "#f2a51c", stroke=INK, sw=.5) for x, y in ((26, 50), (22, 62), (20, 76), (22, 92), (30, 104), (58, 50), (66, 58), (68, 72), (68, 86), (62, 98), (56, 66))), "#1c2f66", "National Sisterhood United for Journeymen Linemen", 158, family=OLDSERIF, size=9.4, weight="500", y=133)


def turtle():
    return "".join(ellipse(x, y, 4, 2.6, INK, rotate=r) for x, y, r in ((-10, -8, 40), (10, -8, -40), (-10, 9, -40), (10, 9, 40))) + ellipse(0, -14, 4.4, 5, "#f4f0e4") + path("M0 0V-9A9 9 0 0 0 -9 0Z", "#f4f4f4") + path("M0 0H9A9 9 0 0 0 0 -9Z", "#f2d21c") + path("M0 0V9A9 9 0 0 0 9 0Z", INK) + path("M0 0H-9A9 9 0 0 0 0 9Z", "#d3202b") + circle(0, 0, 9.4, "none", stroke=INK, sw=1.4) + ellipse(0, -14, 4.4, 5, "none") + path("M-3 -14H3M0 -18V-10", "none", stroke=INK, sw=.8)


def beadwork():
    o = rect(14, 34, 28, 78, "#c8243c", stroke=INK, sw=1)
    for y in (34, 73):
        o += poly([(14, y), (28, y + 19.5), (14, y + 39)], "#2f86c4") + poly([(42, y), (28, y + 19.5), (42, y + 39)], "#2f86c4") + poly([(28, y + 6), (35, y + 19.5), (28, y + 33), (21, y + 19.5)], INK) + poly([(28, y + 11), (32, y + 19.5), (28, y + 28), (24, y + 19.5)], "#f2d21c")
    return o + "".join(rect(14 + i * 4, 70 + (i % 2) * 3, 4, 3, "#f4f4f4") for i in range(7))


ind("Native American", beadwork() + g(turtle(), 66, 74, 1.12), None, "Land of the Indians", 124, line="#2f86c4", family=OLDSERIF, style="italic", size=14, thin=True)
ind("Pacers Foundation", word("P", 14, 45, 50, 60, "#0c2340", "#c4ccd4", s=15, skew=12, ew=2, foot=False) + fit("sports.basketball", 53, 63, h=36, c="#fdbb30", seam="#0c2340"), "#0c2a56", "PACERS FOUNDATION", 122, ink="#fdc52c", family=WIDE, weight="900", size=11, thin=True, y=133)
ind("Pet Friendly Services of Indiana", g(path("M8 60C4 44 8 34 14 30C8 24 6 14 12 8C16 2 28 2 32 8C38 14 36 24 32 30C40 38 40 52 38 60Z", WHITE, stroke=INK, sw=1.6) + path("M12 8C4 6 2 18 6 24C10 20 12 14 14 9ZM31 7C38 6 40 16 38 22C33 20 31 14 30 9Z", INK) + circle(17, 15, 2, INK) + circle(26, 15, 2, INK) + ellipse(21.5, 20, 3.6, 2.6, INK) + path("M15 24C20 29 25 28 29 24", "none", stroke=INK, sw=1.4) + rect(13, 30, 20, 4, "#6a3fa0"), 12, 48, .96) + g(path("M4 40C0 30 4 22 8 20C2 16 2 4 4 0L10 5H18L24 0C26 6 26 16 20 20C26 26 26 34 24 40Z", "#e8a04a", stroke=INK, sw=1.4) + circle(9.6, 11, 1.6, INK) + circle(18.6, 11, 1.6, INK) + path("M12 15H16L14 17ZM9 24H19M8 30H20", INK, stroke="#a8622a", sw=1.2) + rect(8, 19, 12, 3, "#6a3fa0"), 50, 66, .94),
    "#5b35a0", None, more=lambda k: k.over(rows(150, ("PET FRIENDLY", 136, 14, 100, WHITE), family=HAND), fit("motifs.paw_print", 86, 131, h=12, c=WHITE), fit("motifs.paw_print", 215, 131, h=12, c=WHITE)))
PM = "#1f9a94"
ind("Peyton Manning St Vincent", path("M32 40L41 56H23ZM32 46C24 52 24 58 28 58C34 58 36 52 32 46C28 52 30 58 36 58C40 58 40 52 32 46", "none", stroke="#4a5fc0", sw=1.6) + "".join(lab(20, y, t, 11, PM, w, "'Trebuchet MS',sans-serif", "700", "start") for t, y, w in (("Peyton", 72, 34), ("Manning", 84, 44), ("Children's", 96, 54), ("Hospital", 108, 44))), "#1c3f98", "Ascension St. Vincent", 130, dated=True, thin=True, family=OLDSERIF, size=13, y=133, x0=98)


def garden(k):
    o = rect(6, 36, 70, 80, "#e9ddea")
    o += "".join(circle(8 + (i * 13) % 34, 40 + (i * 7) % 26, 2.4, ("#a86ab0", "#c48ac8", "#7a4a8a")[i % 3]) for i in range(34)) + "".join(ellipse(10 + (i * 17) % 62, 92 + (i * 5) % 20, 4, 2, "#4a7a3a", rotate=i * 31) for i in range(22))
    o += "".join(circle(x + 3.4 * math.cos(t), y + 3.4 * math.sin(t), 2.4, c) for x, y, c in ((44, 96, "#f28a1c"), (54, 100, "#f2a03c"), (36, 104, "#f28a1c"), (62, 108, "#8a5ab8"), (50, 110, "#f28a1c"), (68, 100, "#8a5ab8"), (24, 110, "#f2a03c")) for t in (j * 1.05 for j in range(6)))
    for x, y in ((18, 86), (40, 82), (26, 98)):
        o += "".join(g(ellipse(0, 6.4, 2.4, 5.6, "#d06a9a"), x, y, 1, rotate=r) for r in range(-80, 81, 32)) + ellipse(x, y, 5, 3.4, "#8a3a1c")
    return clip(k, o, "M6 36H84V116H6Z") + g(fit("emblems.monarch", 0, 0, h=30), 60, 62, 1, rotate=-20) + g(fit("emblems.monarch", 0, 0, h=24), 40, 48, 1, rotate=30) + fit("fauna.swallowtail", 32, 66, h=24)


ind("Pollinator Partnership", garden, "#fbd21c", None, dated=INK, more=lambda k: k.over(rect(76, 122, 42, 16, INK), rows(97, ("POLLINATOR", 129, 6, 36, "#fbd21c"), ("PARTNERSHIP", 136, 6, 38, "#fbd21c")), rows(174, ("POLLINATOR.ORG", 135, 13, 102, INK), family=GILL)), ink=INK)
ind("POW-MIA", fit("insignia.pow_mia", 44, 74, h=74), "#1b1a1c", "NOT FORGOTTEN", 130, size=14, y=135, low=False, weight="600")
ind("Professional Firefighters", rows(46, ("Career", 42, 11, 36, INK), ("Professional", 114, 11, 66, INK), style="italic") + g(clubs.fire_union("#d8242f", INK, "#d8242f", ("FIRE", "", "RESCUE", ""), ink=INK, mid="", rim=INK, size=6.4), 46, 74, .84) + fit("badges.fire_helmet", 46, 73, w=20, fill="#f2d21c", c=INK, n=""), None, "FIREFIGHTERS", 138, line="#d8242f", family=WIDE, weight="900", size=15, stroke="#4a1016", sw=1.4, y=133)


def wagon():
    r = "#e3283c"
    def kid(x, y, sk, hair):
        return circle(x, y, 8.4, hair) + circle(x, y + 1.4, 7, sk) + circle(x - 2.6, y, 1.1, INK) + circle(x + 2.6, y, 1.1, INK) + path(f"M{x - 3} {y + 4}C{x - 1} {y + 6} {x + 1} {y + 6} {x + 3} {y + 4}", "none", stroke=INK, sw=1.1)
    return kid(38, 52, "#8a5a34", INK) + kid(62, 50, "#f2c9a0", "#e8b83c") + path("M24 62L78 58L74 84L30 86Z", r) + rows(52, ("Riley", 78, 15, 38, WHITE), family=HAND, rotate=-3) + path("M24 62L16 50", "none", stroke=INK, sw=2) + "".join(circle(x, y, 7, INK) + circle(x, y, 3.6, "#f2b21c") for x, y in ((36, 91), (68, 89))) + rows(47, ("RileyKids.org", 109, 11, 66, r), family=GILL)


ind("Riley Hospital", wagon(), "#ee2840", "RILEY HOSPITAL FOR CHILDREN", 152, family=HAND, size=12, y=134)


@I.indiana("Semiquincentennial")
def semiquincentennial(k):
    I.sheet(k)
    k.add(path("M6 34V13C6 9 9 6 13 6H287C291 6 294 9 294 13V34Z", "#c4202f"), path(I.BAND, "#0f559c"))
    k.add(path("M40 42H66V96C60 100 58 106 52 106C46 112 40 108 34 112C28 110 24 114 18 112", "none", stroke="#1c3a78", sw=3), g("".join(g(line(0, -11, 0, -19, "#f2b83c", 1.2), rotate=r) for r in range(-80, 81, 20)) + "".join(star(26 * math.cos(math.radians(a)), 26 * math.sin(math.radians(a)), 2, "#f2b83c") for a in range(-170, 0, 20)) + path("M-4 0H4L2 12H-2Z", "#f2b83c") + flame(0, -6, 11, "#f2b83c"), 46, 66))
    k.add(rows(45, ("250", 97, 30, 66, "#1f63b0"), family=SLABBY, weight="900", stroke=WHITE, sw=3), rows(46, ("AMERICA", 104, 13, 60, "#c4202f"), family=SLABBY, weight="900", stroke=WHITE, sw=2.4))
    I.heading(k, WHITE, 30)
    I.holes(k)
    k.over(I.recycle(20, 132, INK))
    I.spread(k, k.number(4, 2), 90, 283, 43, 61, 8)


def athletes():
    """Five figures in a ring, arms raised."""
    fig = circle(0, -13, 3.6, "#e3202b") + path("M-10 -26C-9 -18 -5 -14 0 -8C5 -14 9 -18 10 -26M-6 -24C-5 -18 -3 -13 0 -9C3 -13 5 -18 6 -24M0 -9V0", "none", stroke="#e3202b", sw=2.4)
    return "".join(g(fig, 0, 0, 1, rotate=r) for r in range(0, 360, 72))


ind("Special Olympics", g(athletes(), 47, 74, 1.2), "#e3202b", "Special Olympics Indiana", 152, style="italic", family=WIDE, weight="900", size=11, y=134)
GT = "#e8b82c"
ind("Teamsters", fit("clubs.teamsters", 47, 74, h=78, ink="#0f4a80", paper="#e8b82c"), "#0f56a0", "TEAMSTERS", 86, ink=GT, family=OLDSERIF, weight="500", size=15, y=137)
MB = "#1c2f5c"
ind("The Milk Bank", path("M34 38H50V46H60V66H50V76H34V66H22V46H34Z", MB, stroke=MB, sw=5, join="round") + path("M42 44C36 54 33 60 34 64A8.4 8.4 0 0 0 50 64C51 60 48 54 42 44Z", WHITE) + rows(41, ("The", 96, 14, 28, MB), ("Milk Bank", 111, 16, 68, MB), family=GILL, weight="800"), "#8a2f94", "SAVING INFANT LIVES", 150, family=GILL, size=13, y=133)
ind("WFYI Public Media", rect(18, 42, 46, 54, WHITE) + path("M18 42H38V62Z", "#4a8fc0") + path("M42 42H64V44L42 64Z", "#d8722c") + path("M18 46V66H34Z", "#e8a83c") + path("M64 50V96L44 68Z", "#d8c03c") + path("M18 70H38L18 94Z", "#5a8fc4") + path("M22 96L41 72L58 96Z", "#9ab83c") + rows(41, ("wfyi", 113, 21, 38, "#6d7077"), family=OLDSERIF, weight="500"), "#dd5a24", "PUBLIC MEDIA FAN", 136, dated=True, family=FUT, size=14)
ind("Wild Turkey", lambda k: rect(14, 44, 62, 70, "#dfe6d4") + fit("fauna.buck_standing", 31, 66, h=52) + fit("motifs.strutter", 58, 76, h=48) + path("M14 92C34 86 56 96 76 90V114H14Z", "#6a8a3c") + rows(45, ("NWTF", 106, 15, 44, WHITE), weight="900", stroke=INK, sw=2), "#6a9a3c", "CONSERVATION", 136, size=15, weight="900", y=134, x0=96, more=lambda k: k.add(rect(6, 137, 288, 3, INK)))
