"""Utah's school, cause, organization and service plates; the frame is in ut.py.
School, team and agency marks are plain letters or generic shapes."""

import math

import insignia as ins
from al_college import bear_face
from fitted import fit
from greatlakes import INK, WHITE, ring, shield
from insignia import arc_text
from kit import OLDSERIF, SANS, circle, ellipse, g, line, path, poly, rect, star
from lettering import lab
from ok_art import cab, cib
from ut import CON, SLB, plate

X, Y = 43, 76          # the middle of the emblem
BLK = "#060607"
HAND = "'Bradley Hand','Chalkboard SE','Comic Sans MS',cursive"

# ------------------------------------------------------------------ causes and organizations

plate("Amateur Radio", "#1c2350", "AMATEUR RADIO", path("M44 40L32 114M44 40L56 114M42.6 50H45.4M41 60H47M39.6 70H48.6M38 80H50M36.4 90H52M34.6 100H53.6M33 110H55M42 50L47 60L39.6 70L50 80L36.4 90L53.6 100L33 110M46 50L41 60L48.6 70L38 80L52 90L34.6 100L55 110M29 114H37M51 114H59", "none", stroke="#1c2350", sw=1.4) + "".join(path(d, "#c8202f") for d in ("M42 36L28 32L31 28L14 22L24 27L20 31L36 37Z", "M46 36L60 32L57 28L74 22L64 27L68 31L52 37Z", "M40 41L28 42L30 46L18 49L32 48L31 44Z", "M48 41L60 42L58 46L70 49L56 48L57 44Z")), 110, hd="#a8202c")
plate("Autism Awareness", "#1c5ab4", "AUTISM AWARENESS", path("M32 52C28 44 32 38 38 38C46 38 48 44 46 50L48 53C56 52 64 48 69 42L74 58C68 58 64 64 68 72C72 72 74 74 74 80C64 78 54 80 48 88C44 98 42 106 38 112C30 112 22 110 16 106C22 102 26 98 24 92C28 86 28 80 26 76C22 82 14 80 14 72C14 64 22 62 26 66C28 62 28 58 28 54Z", "#ec1f27"), 131)
plate("Boy Scouts", "#1f2f8c", "SCOUTING AMERICA", fit("badges.scout_fleur", X, Y, h=78, line_c="#d8242f", eagle="#1f3a8c"), 124, hd="#d8242f", bar="#1f3a8c", family=SLB)


def clasped(c):
    """Two hands of four fingers each, reaching past each other."""
    half = "".join(path(f"M{9 + i * 5.4:.1f} {80 - i * 5.6:.1f}L{27 + i * 4.6:.1f} {81 - i * 7.2:.1f}Q{31 + i * 4.6:.1f} {81 - i * 7.2:.1f} {33 + i * 4.4:.1f} {78 - i * 7:.1f}L{37 + i * 5:.1f} {73.6 - i * 6.6:.1f}", "none", stroke=c, sw=2, cap="round", join="round") for i in range(4))
    half += path("M9 80L30 56Q33 53 37 53H60L79 73", "none", stroke=c, sw=2.2, cap="round", join="round")
    return half + g(half, 87, 152, -1, -1)


plate("Boys & Girls Club", "#1b94d4", "BOYS & GIRLS CLUBS", clasped("#1b94d4"), 144, family=SLB, weight="800")
plate("Cancer Research", "#1f5490", "HUNTSMAN CANCER INSTITUTE", path("M15 50H32V54H29V72L43 60L56 54H54V50H73V54H70V100H73V104H54V100H57V82L42 92L31 100H34V104H15V100H18V54H15Z", "#1f5490") + "".join(circle(x, y, r, WHITE) for x, y, r in ((38, 54, 1.6), (46, 53, 2.2), (50, 59, 2.6), (44, 64, 3), (38, 69, 2), (49, 69, 2.2), (43, 74, 2.8), (36, 78, 2.6), (48, 80, 3), (41, 84, 2.2), (35, 88, 2), (46, 90, 2.4), (39, 95, 2), (47, 98, 1.8), (53, 74, 1.8), (32, 83, 1.4))), 158, size=9.6)


def scribble():
    p = "#ec1c8c"
    return path("M27 60C22 48 34 42 44 45C54 47 56 58 50 65C42 72 30 70 27 60ZM29 48L24 41M36 45L33 36M43 44L45 36M50 47L56 40M34 56V57M44 55V56M33 62C37 66 43 66 46 60M34 69C28 78 24 88 20 98C32 101 46 101 60 97C54 88 50 78 46 69M28 82C20 84 16 90 12 90M12 90L8 86M12 90L9 95M52 80C60 82 64 88 70 88M70 88L74 84M70 88L74 92M32 100L32 111H25M46 100L47 111H54M36 78C38 82 42 82 44 78", "none", stroke=p, sw=2.8, cap="round", join="round")


plate("Children's Issues", "#4a1f94", "Invest in Children", scribble(), 122, size=13, family=HAND)
plate("Civil Air Patrol", "#3a5aa8", "CIVIL AIR PATROL", shield(X, 70, 48, 58, "#f8d8a8", "#c89a3a", 2, path("M-20 -26H20V-6L8 -18L-4 -20L-14 -12L-20 6Z", "#8fc4e4") + path("M-20 10L-14 -14C-10 -22 0 -22 6 -14L10 0L4 2C2 -8 -6 -10 -8 0L-10 16Z", "#b8502c") + path("M2 -10C8 -18 14 -18 20 -20C16 -14 14 -10 8 -8L14 -4L4 -4Z", WHITE, stroke="#4a4a52", sw=.6) + path("M0 4L8 18H-8Z", "#1f3a8c") + path("M0 8L5 17H-5Z", WHITE) + path("M0 11L3 16H-3Z", "#c8202f")) + path("M8 82C10 100 28 112 43 113C58 112 76 100 78 82L72 86C70 96 58 103 43 104C28 103 16 96 14 86Z", "#f8d86a", stroke="#8a6a2a", sw=.8) + arc_text("UTAH WING", 34, 180, 8, "#1c2a5c", span=82, inside=True, cx=43, cy=74, family=SANS), 110)
plate("Donate Life", INK, "ORGAN DONATION", fit("clubs.donate_life", X, 77, h=72, sky="#8fd4f0", grass="#8dc63f"), 122)
plate("Fraternal Order", "#1f64a8", "UTAHGRANDLODGE.ORG", fit("clubs.freemason", X, 78, h=72, c="#1f64a8"), 153)
plate("Honoring Heroes", WHITE, "HONORING HEROES FOUNDATION", poly([(43 + (36 if i % 2 == 0 else 21) * math.cos(math.radians(-90 + i * 30)), 64 + (36 if i % 2 == 0 else 21) * math.sin(math.radians(-90 + i * 30))) for i in range(12)], "#d8a83a") + "".join(circle(43 + 36 * math.cos(math.radians(-90 + i * 60)), 64 + 36 * math.sin(math.radians(-90 + i * 60)), 3, "#f4d47a") for i in range(6)) + circle(43, 64, 18, "#b8862a", stroke="#f4d47a", sw=1) + circle(43, 64, 11, "#d8a83a", stroke="#7a5418", sw=.8) + star(43, 64, 8, "#7a5418") + arc_text("IN THE LINE", 13, 0, 5, "#4a300c", span=140, cx=43, cy=64, family=SANS) + arc_text("OF DUTY", 13, 180, 5, "#4a300c", span=100, inside=True, cx=43, cy=64, family=SANS) + path("M20 84L62 40L67 45L25 89Z", "#0a0a0c") + lab(43, 112, "Remember", 13, "#e8e8ea", 52, "'Snell Roundhand','Brush Script MT',cursive", "500"), 151, hd=WHITE, face=BLK, solid=True, size=9.4)
plate("Humanitarian Service", "#1a5fae", "UTAH ROTARY", fit("motifs.gear_wheel", X, Y, h=72, gold="#f0a42c", dk="#1a4f9c"), 86, size=11.6)


def live_on(k):
    t = "#74c8b0"
    k.add("".join(line(0, 6 + i * 7, 38 - (i * 13) % 14, 3 + i * 7, "#f8d81c", 4) for i in range(10)), path("M262 0C268 26 276 38 292 46L300 50V38C286 30 278 18 276 0ZM282 0C284 14 290 22 300 28V18C296 14 294 8 294 0Z", "#3f62b8"), g(rect(-33, -34, 66, 69, t) + lab(-3, -2, "Live", 27, INK, 45, "'Marker Felt','Bradley Hand',cursive", "400") + lab(4, 21, "on.", 27, INK, 36, "'Marker Felt','Bradley Hand',cursive", "400"), X, Y, rotate=2))


plate("Live On - Suicide Prevention", INK, "PREVENT SUICIDE", live_on, 113, bar="#74c8b0", on="#17171a", size=11.6)


def reach_round():
    o = circle(X, Y, 34, WHITE, stroke="#3a3a3c", sw=1)
    for a, c in ((10, "#f0d8c4"), (100, "#8a5a3c"), (190, "#c89a78"), (280, "#5a3a2a")):
        o += g(path("M-7 33C-8 26 -7 20 -5 15L-7 5C-7 1 -3 1 -2 4L0 9L6 3C9 1 11 4 9 7L6 18C6 24 7 28 8 32.6Z", c, stroke="#3a2a20", sw=.8), X, Y, rotate=a)
    return o + rect(32, 64, 22, 26, "#f8b01c", stroke="#b87a10", sw=.8) + path("M45 64H54V71H45Z", WHITE, stroke="#b87a10", sw=.8)


plate("Martin Luther King", INK, "MANY STORIES, ONE UTAH", reach_round(), 158, size=11.4, family="'Futura','Avenir Next',sans-serif")
plate("No More Homeless Pets", INK, "BEST FRIENDS ANIMAL SOCIETY", circle(30, 48, 5.6, "#f58220") + circle(57, 48, 5.6, "#f58220") + path("M9 98C22 104 34 98 36 84V68H51V84C53 98 65 104 78 98C74 108 54 110 44 98C34 110 14 108 9 98ZM30 64C36 60 52 60 58 64C60 74 54 82 44 88C34 82 28 74 30 64ZM36 68C36 74 40 78 44 80C48 78 52 74 52 68Z", "#f58220"), 158, bar="#f58220", size=9.4)


def bus(k):
    y = "#f8c81c"
    k.add(path("M10 58C8 50 14 46 22 47L68 50C76 51 78 58 77 66L74 92C73 97 70 98 66 98L18 96C13 95 11 92 11 86Z", y, stroke=INK, sw=2), path("M10 70L76 74M11 80L75 84", "none", stroke=INK, sw=1.6), "".join(path(f"M{x} {53 + i * .8:.1f}H{x + 11}V{67 + i * .8:.1f}H{x}Z", "#eef4fa", stroke=INK, sw=1.6) for i, x in enumerate((14, 28, 42))), rect(56, 57, 14, 27, "#dfeaf4", 1, stroke=INK, sw=1.6), "".join(circle(x, yy, 4, c) + rect(x - 3.6, yy + 3, 7.4, 6, c2) for x, yy, c, c2 in ((20, 58, "#3a2a24", "#c8202f"), (34, 59, "#8a5a3a", "#1f6ac0"), (48, 60, "#2a2422", "#3a9a4a"))), circle(63, 62, 4.4, "#2a2422"), path("M57 72C59 66 67 66 69 72V76H57Z", "#4a5a8c"))
    k.add("".join(circle(x, yy, 7.6, INK) + circle(x, yy, 3.2, "#d8dade") for x, yy in ((24, 98), (62, 100))), poly([(59 + 6.4 * math.cos(math.radians(22.5 + i * 45)), 87 + 6.4 * math.sin(math.radians(22.5 + i * 45))) for i in range(8)], "#d8202c", stroke=WHITE, sw=.8), lab(59, 88.6, "STOP", 4.2, WHITE, 9.6), circle(76, 54, 3, "#e0302c", stroke=INK, sw=.8))


plate("Public Education Support", INK, "I Support Public Education", bus, 158, on="#f8d81c", size=12, family="'Cooper Black','Rockwell',Georgia,serif", weight="800")


def sprout_hive(k):
    n = "#4a2a14"
    c = k.id("h")
    k.defs.append(f'<clipPath id="{c}"><path d="M13 100V84C13 58 28 48 43.5 48C59 48 74 58 74 84V100H50V94A6.500 6.5 0 0 0 37 94V100Z"/></clipPath>')
    k.add(f'<g clip-path="url(#{c})">{rect(10, 46, 68, 12, "#a4d8a0")}{rect(10, 59, 68, 10, "#74b86c")}{rect(10, 70, 68, 10, "#4f9a50")}{rect(10, 81, 68, 10, n)}{rect(10, 92, 68, 10, n)}</g>', path("M43.5 82C42 72 42 66 43.5 60M43 80C30 80 24 74 23 67C33 66 41 70 43 80ZM44 80C57 80 63 74 64 67C54 66 46 70 44 80ZM43.5 66C37 62 37 54 43.5 50C50 54 50 62 43.5 66Z", WHITE), path("M43.5 82V92M43.5 84L36 90M43.5 84L51 90M40 87L38 92M47 87L49 92", "none", stroke=WHITE, sw=1.1), rect(9, 100, 28, 6, n), rect(50, 100, 28, 6, n))


plate("Soil Conservation", "#4a2a14", "SOIL CONSERVATION", sprout_hive, 140, hd="#5fa85a", bar="#5fa85a", size=11.6)
plate("Utah Lunch Debt Relief", WHITE, "FEED UTAH KIDS", path("M21 42H52V55H71V106H21Z", WHITE) + g(path("M-6 24C-14 18 -16 8 -14 0L-20 -10C-22 -14 -18 -17 -15 -14L-8 -6L-9 -22C-9 -26 -4 -26 -3 -22L-1 -9L4 -24C5 -28 10 -27 9 -23L6 -7L15 -18C18 -21 21 -18 19 -15L11 -1L20 -5C24 -7 26 -3 23 -1L10 10C8 18 4 24 -6 24Z", "#3f5bb0"), 48, 82, .92) + path("M31 84C32 98 42 104 54 98", "none", stroke="#3f5bb0", sw=3, cap="round"), 121, face="#3f5bb0", solid=True, size=12.4)
plate("Utah Housing Opportunity (Realtor)", "#1a6fc0", "UTAH REALTORS®", fit("clubs.realtor", X, 74, h=72, blue="#1a6fc0"), 142, size=13, weight="800")


def vote(k):
    p, y = "#5a3a9c", "#f0d85a"
    k.add(path("M11 40H75V94L43 114L11 94Z", p), path("M14 90L43 109L72 90", "none", stroke=WHITE, sw=.8), path("M26 74A17 17 0 0 1 60 74Z", y), "".join(path(f"M{43 - r} 74A{r} {r * 1.05:.1f} 0 0 1 {43 + r} 74", "none", stroke=p, sw=1) for r in (5, 9, 13)), rect(12, 73, 62, 11, WHITE), lab(43, 81.6, "FIRST to VOTE", 7.6, p, 56, "'Futura','Avenir Next',sans-serif"), lab(43, 53, "1870", 7, WHITE, 17), "".join(star(43 + 26 * math.cos(math.radians(a)), 74 + 26 * math.sin(math.radians(a)), 2.4, WHITE) for a in (-170, -150, -130, -112, -68, -50, -30, -10)), lab(43, 93, "UTAH", 7, WHITE, 16), lab(43, 101, "WOMEN", 7, WHITE, 26))


plate("Women's Suffrage", "#5a3a9c", "FIRST TO VOTE", vote, 111, size=12)

# ------------------------------------------------------------------ teams


def horn(k):
    """A half note whose head is a basketball, in purple."""
    p = "#3f2a8c"
    k.add(circle(26, 90, 14, p, stroke=WHITE, sw=1.4), path("M36 82L46 51H80L74 70H53L39 94Z", p, stroke=WHITE, sw=1.4, join="round"), circle(26, 90, 14, p, stroke=WHITE, sw=1.4), path("M13 86C22 82 32 86 39 94M26 76C22 86 24 96 28 104M16 80C24 88 34 98 37 99", "none", stroke=WHITE, sw=1.4))


plate("Utah Jazz", WHITE, "UTAH  JAZZ", horn, 71, face=BLK, bar=WHITE, on="#3f2a8c", size=13, family=CON, hexc="#17171a")


def tusker(k):
    b, d = "#71afe0", BLK
    k.add(path("M12 58L30 46L52 50L66 60L76 76L70 92L58 98L52 92L62 86L64 76L54 70L46 78L50 90L42 96L30 92L36 84L24 82L10 72L22 68Z", WHITE, stroke=b, sw=2.2, join="round"), path("M24 60L42 54L54 60L44 66L32 74ZM40 78L46 70L52 74", d, stroke=d, sw=1.4), path("M52 72C60 72 66 78 66 86C66 94 60 100 52 100", "none", stroke=b, sw=4.4, cap="round"), path("M38 86C44 96 58 98 70 90", "none", stroke=WHITE, sw=3.4, cap="round"), path("M44 60L52 62L48 65Z", b), path("M14 60L30 52M20 70L30 64", "none", stroke=b, sw=1.8))


plate("Utah Mammoth", WHITE, "UTAH MAMMOTH", tusker, 121, hd="#71afe0", bar="#71afe0", on="#0a0a0c", face=BLK, size=12.4, style="italic", weight="900")
plate("Real Salt Lake", "#1c2050", "BELIEVE", shield(X, 74, 60, 80, "#1f2350", "#a8841c", 1.6, path("M-26 -34H26V6C26 20 14 30 0 36C-14 30 -26 20 -26 6Z", "none", stroke="#a81c30", sw=3) + path("M-14 -14L-17 -28L-8 -22L0 -31L8 -22L17 -28L14 -14Z", "#e8b81c") + circle(0, 4, 18, "none", stroke="#a8842c", sw=1.2) + lab(0, 13, "RSL", 24, "#e8b81c", 34, OLDSERIF, "700") + circle(0, 24, 7, "#e8f0fa", stroke="#c81c30", sw=1) + star(0, 24, 4, "#c81c30", .5)), 78, solid=True, on="#a8202c", size=12, family="'Optima','Gill Sans',sans-serif")

# ------------------------------------------------------------------ schools


SQ = "'Eurostile','Bank Gothic','Helvetica Neue',Arial,sans-serif"
BIG = "'Rockwell','Roboto Slab',Georgia,serif"
plate("Brigham Young University - Academic", WHITE, "BRIGHAM YOUNG UNIVERSITY", lab(43, 84, "BYU", 25, WHITE, 62, BIG, "800"), 156, face="#0a2558", solid=True, size=9.2, y=135)
plate("Brigham Young University", WHITE, "BRIGHAM YOUNG UNIVERSITY", ellipse(43, 75, 33, 22, WHITE) + path("M22 60H42V65H38L45 74L52 65H48V60H66V65H61L49 80V87H54V92H35V87H40V80L27 65H22Z", "#0a4aa4"), 156, face="#0a4aa4", solid=True, size=9.2, y=135)
plate("Ensign College", "#17823c", "ENSIGN COLLEGE", rect(13, 41, 61, 71, "#f8d81c", 2) + path("M22 48H66V62H60C58 56 54 55 46 55V70H56V80H46V96C56 96 60 95 62 88H68V104H22V97H30V55H22Z", "#17823c", stroke=WHITE, sw=1.4) + rect(20, 69, 48, 13, "#17823c", stroke=WHITE, sw=1) + lab(44, 79.6, "ENSIGN", 11.6, WHITE, 43, BIG, "800"), 128, size=12, weight="600")
plate("Salt Lake Community College", "#1a5fb0", "SALT LAKE COMMUNITY COLLEGE", g(bear_face("#1a5fb0", "#1a5fb0", WHITE, WHITE), 8, 38, .7), 139, size=12, family=CON)


def badger(k):
    n = "#1f3272"
    k.add(path("M0 0H74L24 150H0Z", "#f58220"), path("M74 0L24 150", "none", stroke=WHITE, sw=2))
    k.add(path("M6 52C2 44 8 36 16 40C26 34 48 34 58 40C66 36 72 44 68 52C74 62 74 74 66 82L58 86C54 98 46 108 37 110C28 108 20 98 16 86L8 82C0 74 0 62 6 52Z", WHITE, stroke=n, sw=2.4, join="round"),
          path("M20 40C28 50 32 62 32 76L26 86L16 84C8 76 8 60 20 40ZM54 40C46 50 42 62 42 76L48 86L58 84C66 76 66 60 54 40Z", n), path("M8 48C8 44 12 42 15 44L10 53ZM66 48C66 44 62 42 59 44L64 53Z", n), path("M18 64L29 69L27 74L20 72ZM56 64L45 69L47 74L54 72Z", WHITE), circle(25.5, 70.5, 1.5, n), circle(48.5, 70.5, 1.5, n),
          path("M31 82C34 79 40 79 43 82L40 88H34Z", n), path("M22 90C30 96 44 96 52 90L46 103C40 107 34 107 28 103Z", n), path("M26 93L29 101L32 95ZM48 93L45 101L42 95ZM33 104L35 99L37 104L39 99L41 104Z", WHITE))


plate("Snow College", WHITE, "SNOW COLLEGE", badger, 109, hd="#f58220", bar="#f58220", on="#1f3272", face="#1f3272", size=12.4, family=SQ, hexc=WHITE)
plate("Southern Utah University", INK, "SOUTHERN UTAH UNIVERSITY", lab(43, 73, "SUU", 34, "#d8202c", 68, BIG, "900", stroke="#d8202c", sw=1.6) + g(fit("varsity.eagle_head", 0, 0, w=52, c="#17171a", white=WHITE, grey="#a9adb2", beak="#d8202c", edge=WHITE), 45, 89), 158, hd="#d8202c", size=10)
def double_u(c, back):
    u = "M0 0H18V8H14V32H28V8H24V0H42V8H38V34L32 42H10L4 34V8H0Z"
    return g(path(u, c, stroke=back, sw=3), 10, 47, .98) + g(path(u, c, stroke=back, sw=3), 34, 62, .98)


def feather_u(k):
    r = "#c8102e"
    k.add("".join(g(path("M0 0C6 10 6 28 -2 44C-8 34 -8 14 0 0Z", WHITE, stroke=INK, sw=1.4) + path("M0 4L-2 40", "none", stroke=INK, sw=.8) + path("M-3 32L1 32L-2 44Z", INK), x, y, .9, rotate=a) for x, y, a in ((24, 62, 34), (26, 72, 18))), circle(48, 74, 26, INK), circle(48, 74, 24, WHITE), circle(48, 74, 21, INK), circle(48, 74, 19.6, WHITE), path("M34 62H46V67H44V80H52V67H50V62H62V67H60V82L56 87H40L36 82V67H34Z", r))


plate("University of Utah - Academic", WHITE, "UNIVERSITY OF UTAH", double_u(WHITE, BLK), 156, face=BLK, solid=True, size=9.8, family=BIG, weight="800", y=135)
plate("University of Utah", WHITE, "UTAH UTES", feather_u, 107, face="#c8102e", solid=True, size=11.6, family=BIG, weight="800")


def u_state(c, back):
    return path("M20 51H40V57H37V88H52V57H49V51H69V57H66V92L58 101H31L23 92V57H20Z", c, stroke=back, sw=1.4) + rect(8, 65, 70, 17, back) + lab(43, 80, "STATE", 19, c, 66, BIG, "900", stroke=c, sw=.6)


NV = "#0a1630"
plate("Utah State University", WHITE, "UTAH STATE AGGIES", u_state(WHITE, NV), 154, face=NV, solid=True, size=12, weight="900")
plate("Utah State University - Athletic", NV, "UTAH STATE AGGIES", u_state(NV, WHITE), 154, solid=True, on=NV, size=12, weight="900")


def ut_tech():
    d = "M9 57H25V63H22V86H34V63H31V57H77V72H70V65H62V88H66V95H46V88H51V65H44V95H18L14 90V63H9Z"
    return path(d, "#1c4a7c", stroke="#1c4a7c", sw=5, join="round") + path(d, "#c8202f", stroke=WHITE, sw=1.4)


plate("Utah Tech University", "#1c4a7c", "UTAH TECH UNIVERSITY", ut_tech(), 157, bar="#c8202f", size=9.8, weight="900")


def wolverine(k):
    n = "#175c30"
    k.add(path("M10 56L24 50L34 52L48 46L56 56L66 60L76 74L74 84L62 88L56 98L46 104L48 94L38 92L30 100L32 88L22 84L30 78L14 72L24 66Z", n, stroke=n, sw=2, join="round"), path("M26 58L44 54L52 62L40 68ZM36 74L52 70L64 74L56 80L44 82ZM56 64L64 66L58 69Z", WHITE), path("M48 86L52 82L56 87L60 82L64 86L68 80L70 86", "none", stroke=WHITE, sw=2), circle(70, 74, 2, WHITE), path("M18 60L30 56M22 74L34 72M34 84L42 84", "none", stroke=WHITE, sw=1.6))


plate("Utah Valley University", "#175c30", "UTAH VALLEY UNIVERSITY", wolverine, 156, size=10, style="italic", weight="900")


def weber(k):
    p = "#4a2a82"
    k.add(path("M0 100L20 90L40 98L62 82L80 90L104 74L122 86L150 70L172 84L196 72L220 88L246 78L270 92L300 82V126H0Z", "#cdbce4"), path("M104 74L98 88L112 92L118 84ZM150 70L144 84L160 88L166 80ZM196 72L190 86L206 88ZM62 82L58 94L72 96Z", "#ac94d0"), path("M0 112L40 106L80 114L130 104L180 112L230 102L300 110V126H0Z", "#b29ad4"))
    k.add(path("M16 42H70V86C70 100 56 108 43 114C30 108 16 100 16 86Z", p, stroke=WHITE, sw=2), path("M24 62L33 60L39 82L46 58C50 66 52 72 52 78L58 66C62 60 62 56 60 52C68 62 66 78 54 96L47 82L41 98C34 88 28 74 24 62Z", WHITE))


plate("Weber State University - Academic", "#4a2a82", "WEBER STATE UNIVERSITY", weber, 150, hd=WHITE, bar="#4a2a82", face=[(0, "#8f74bc"), (.3, "#d8cbea"), (.6, "#f4f0fa"), (1, "#ffffff")], size=10.6)


def weber_cat(k):
    k.add("".join(circle(300 - i * 7, 4 + j * 7, max(.4, 2.4 - i * .1 - j * .12), "#4a2a82") for i in range(16) for j in range(16) if i + j < 18), "".join(circle(240 + i * 7, 148 - j * 6, 1.4 - j * .2, "#4a2a82") for i in range(9) for j in range(5)))
    k.add(path("M2 60L-2 96L16 122H58L74 100L80 62L72 74Z", "#5a3a9c", stroke=WHITE, sw=1), path("M8 88L-2 104L10 104L6 116L20 114M66 88L78 102L66 104L70 116L56 114", "#8f929a", stroke=WHITE, sw=1.4, join="round"), fit("varsity.panther_face", 37, 78, h=78, c="#5c5f68", hi="#e4e6ea", edge=WHITE, eye="#f0d85a"))


plate("Weber State University - Athletic", WHITE, "WEBER STATE", weber_cat, 125, face=BLK, solid=True, size=16, weight="900", family="'Optima','Gill Sans','Helvetica Neue',sans-serif", y=137)
plate("Western Governors University", "#1f3564", "WESTERN GOVERNORS UNIVERSITY", ring(X, Y, 34, "#1f3564", "#b8842c", WHITE, "WESTERN GOVERNORS UNIVERSITY", "wgu.edu", inner=24, size=6.2, rim="#1f3564", spans=(230, 46)) + lab(43, 81, "WGU", 23, "#1f3564", 40, "'Optima','Gill Sans',sans-serif", "500"), 157, size=10.2, family=OLDSERIF, weight="500")
plate("Westminster University", "#7a52a8", "WESTMINSTER UNIVERSITY", path("M8 52H28L36 74L44 52H60L70 68V52H78V60C78 66 74 70 70 72L60 96H50L46 84L41 96H30Z", "#7a52a8") + path("M44 52L36 74L41 86L52 60Z", "#5a3488"), 156, size=9.4)

# ------------------------------------------------------------------ service


def disabled_vet():
    n = "#1f2458"
    return ring(X, Y, 34, n, WHITE, WHITE, "DISABLED VETERAN", "", inner=22, size=8, rim="#d8a83a", spans=(190, None)) + "".join(star(43 + 28 * math.cos(math.radians(a)), 76 + 28 * math.sin(math.radians(a)), 2.4, "#f0c84a") for a in (30, 60, 90, 120, 150)) + g(path("M-12 -14L-4 -18L2 -14V-6H8L14 -2L12 10L2 16L-8 14L-14 4Z", "#d8a83a", stroke="#7a5418", sw=.8) + path("M-6 2C-6 -6 6 -6 6 2V8H-6Z", WHITE, stroke=n, sw=1.2) + path("M-9 8H9V11H-9Z", n) + path("M-2 -4H2V4H-2Z", n) + path("M8 2L16 6L13 14L5 11ZM-14 8L-8 6L-6 14L-12 16Z", "#c8202f"), X, Y + 1, 1.0)


plate("Disabled Veteran", "#2a2f8c", "DISABLED VETERAN", disabled_vet(), 127, hd="#a8202c", size=11.4)


def ems(k):
    b = "#1a6fc0"
    k.add(path("M43 34L79 55V97L43 117L7 97V55Z", b), path("M43 37L76 56V95L43 114L10 95V56Z", "none", stroke=WHITE, sw=.8), lab(43, 53, "UTAH", 11, WHITE, 38, SLB, "800"), "".join(rect(43 - w, 60 + i * 5, 2 * w, 4.4, "#f0d06a", 2) for i, w in enumerate((5, 10, 13, 15))), path("M39 80V75A4 4 0 0 1 47 75V80Z", "#5a3f10"), path("M20 90C14 80 30 76 25 68C22 62 16 64 15 68M66 90C72 80 56 76 61 68C64 62 70 64 71 68", "none", stroke="#d8a83a", sw=2.6, cap="round"), path("M24 60C16 54 10 58 9 62C14 64 20 66 25 64ZM62 60C70 54 76 58 77 62C72 64 66 66 61 64Z", WHITE), rect(22, 86, 42, 7, "#f0d06a"), lab(43, 91.8, "EMERGENCY", 5.4, "#1c3a6c", 38), g(lab(0, 0, "MEDICAL", 5.6, WHITE, 24), 26, 103, rotate=29), g(lab(0, 0, "SERVICES", 5.6, WHITE, 25), 60, 103, rotate=-29))


plate("Emergency Medical Technician (EMT)", "#1a6fc0", "EMERGENCY MEDICAL TECHNICIAN", ems, 156, size=9)


def fire(k):
    r = "#d8202c"
    k.add(rect(0, 9, 98, 6.6, r), rect(0, 19.4, 98, 6.6, r), rect(202, 9, 98, 6.6, r), rect(202, 19.4, 98, 6.6, r), circle(X, Y, 34, WHITE), circle(X, Y, 32.6, BLK))
    k.add(g(path("M-11 -33C-4 -30 4 -30 11 -33L8 -14L14 -8L33 -11C30 -4 30 4 33 11L14 8L8 14L11 33C4 30 -4 30 -11 33L-8 14L-14 8L-33 11C-30 4 -30 -4 -33 -11L-14 -8L-8 -14Z", r, stroke=WHITE, sw=1.4) + circle(0, 0, 14, r, stroke=WHITE, sw=1.6) + "".join(line(-26 * a, -24 * b, -14 * a, -13 * b, WHITE, 2.4) for a in (1, -1) for b in (1, -1)) + path("M-9 5H7L5 -2H-4ZM-6 5A2.600 2.6 0 1 0 -5.9 5ZM4 5A2.600 2.6 0 1 0 4.1 5ZM-4 -2L-2 -8H2L4 -2", "none", stroke=WHITE, sw=1.4) + lab(0, -21, "UTAH", 7, WHITE, 16) + lab(0, 23, "FIRE", 6, WHITE, 11) + lab(0, 29, "FIGHTER", 5.4, WHITE, 18) + path("M-25 4C-28 -2 -24 -4 -23 -7C-20 -3 -19 1 -22 4ZM22 4C19 -2 23 -4 24 -7C27 -3 28 1 25 4Z", WHITE), X, Y, 1.0))


plate("Utah Firefighters' Association", WHITE, "UTAH FIREFIGHTER", fire, 119, face=BLK, solid=True, size=11.4)
plate("Former Prisoner of War (POW)", WHITE, "PRISONER of WAR", ins.pow_mia(16, 37, .98, BLK), 144, face=BLK, solid=True, size=11.6, family=SQ, weight="800")
plate("Gold Star", "#d8202c", "HONORS THEIR SACRIFICE", rect(21, 41, 44, 66, "#d8202c") + rect(29, 49, 28, 50, WHITE) + star(43, 74, 8.4, "#f0b81c", stroke="#5a3f10", sw=.8) + "".join(line(22.5 + i * 2.6, 107, 22.5 + i * 2.6, 113, "#e8b02c", 2) for i in range(17)) + line(18, 40, 68, 40, "#c89a2c", 2.6) + circle(18, 40, 2.4, "#c89a2c") + circle(68, 40, 2.4, "#c89a2c") + path("M20 42V56M66 42V56", "none", stroke="#e8b02c", sw=1.6), 156, size=10.6)


def guard(k):
    k.add(ring(X, Y, 34, "#17171b", "#17171b", WHITE, "UTAH NATIONAL GUARD", "ARMY 1894 · AIR 1946", inner=24, size=6, rim="#d8dade", spans=(170, 150)))
    c = k.id("g")
    k.defs.append(f'<clipPath id="{c}"><circle cx="43" cy="76" r="23"/></clipPath>')
    k.add(f'<g clip-path="url(#{c})">{ins.wave(14, 54, 60, 44, amp=.09, phase=.6, canton=.4)}{fit("honors.minuteman", 45, 78, h=44, hat="#1c1c20", skin="#d8dade", coat="#5a5c62", vest="#e4e6ea", legs="#2f3034")}</g>')


plate("National Guard", WHITE, "ALWAYS READY, ALWAYS THERE", guard, 157, face=BLK, solid=True, size=9.8)
plate("Pearl Harbor Survivor", "#2f3f9c", "PEARL HARBOR SURVIVOR", fit("clubs.pearl_harbor", X, Y, h=70, ink="#2f3f9c", paper=WHITE), 156, size=10.4)
plate("Purple Heart", "#4a2378", "COMBAT WOUNDED", ins.medal("purple_heart", X, 36, 1.32), 115, size=11.4)


def rescue(k):
    b, y = "#24308c", "#f0a81c"
    k.add(path("M14 41H48V56H74V111H14Z", b, stroke=y, sw=2), circle(43, 81, 27, b), arc_text("SEARCH AND RESCUE", 23, 0, 7, WHITE, span=200, cx=43, cy=81, family=SANS), arc_text("ASSOCIATION", 23, 180, 7, WHITE, span=116, inside=True, cx=43, cy=81, family=SANS), poly([(43 + (17 if i % 2 == 0 else 10) * math.cos(math.radians(-90 + i * 30)), 81 + (17 if i % 2 == 0 else 10) * math.sin(math.radians(-90 + i * 30))) for i in range(12)], y), "".join(circle(43 + 17 * math.cos(math.radians(-90 + i * 60)), 81 + 17 * math.sin(math.radians(-90 + i * 60)), 1.8, y) for i in range(6)), lab(43, 84, "UTAH", 7.6, b, 17, SANS, "800"))


plate("Search and Rescue Teams", "#24308c", "SEARCH AND RESCUE TEAM", rescue, 152, size=10.6)


def memorial_badge(k):
    s, n = "#c8ccd4", "#1c3f7c"
    k.add(path("M31 44C36 38 50 38 55 44L64 50C72 58 74 66 73 76C72 92 64 104 43 114C22 104 14 92 13 76C12 66 14 58 22 50Z", s, stroke="#6a6e78", sw=1.4), path("M43 42C62 46 70 60 68 76C66 92 58 102 43 109C28 102 20 92 18 76C16 60 24 46 43 42Z", "#e8eaee", stroke="#c8a24a", sw=1), g(ins.wave(0, 0, 34, 24, amp=.06), 17, 52, rotate=8), path("M44 52H68V70H44Z", n), rect(26, 49, 34, 6.4, "#c8a24a", 2), lab(43, 54, "LAW", 5, n, 14), rect(22, 57, 42, 6, "#c8a24a", 2), lab(43, 61.8, "ENFORCEMENT", 5, n, 38), circle(43, 85, 14, "#f0e4c0", stroke="#c8a24a", sw=1.6), path("M31 88L38 80L43 84L49 78L55 88Z", "#5a8a5a"), path("M35 90C35 82 51 82 51 90Z", "#d8a83a"), rect(26, 98, 34, 6, "#c8a24a", 2), lab(43, 102.8, "MEMORIAL", 5, n, 28), rect(12.6, 70, 61, 11, "#0a0a0c"), rect(12.6, 74, 61, 3, "#1f5ac0"))


plate("Utah Law Enforcement Memorial", "#173a70", "LAW ENFORCEMENT MEMORIAL", memorial_badge, 154, bar="#0f3270", size=9.8)

for name_, art_ in (("Air Force", fit("medals.af_wings", X, 66, w=48, c=WHITE, edge=WHITE, ink=WHITE) + lab(43, 101, "U.S. AIR FORCE", 8, WHITE, 70, SQ, "800")), ("Army", fit("medals.army_star", X, Y, h=74)),
                    ("Coast Guard", fit("medals.coast_ring", X, Y, h=68, c="#2a86c8")), ("Marines", ins.seal("marine", X, Y, 33)), ("Navy", ins.seal("navy", X, Y, 34))):
    plate(f"Veterans - {name_}", WHITE, "HONORS VETERANS", art_, 126, face=BLK, solid=True, size=11)
plate("Veterans - American Legion", "#46479c", "HONORS VETERANS", fit("clubs.american_legion", X, Y, h=70), 126, size=11)


def af_combat(k):
    k.add(path("M22 41H64V74L43 88L22 74Z", "#e0302c"))
    c = k.id("r")
    k.defs.append(f'<clipPath id="{c}"><path d="M22 41H64V74L43 88L22 74Z"/></clipPath>')
    k.add(f'<g clip-path="url(#{c})">' + "".join(line(x, 92, x + 52, 38, "#f0b82c", 1.7) for x in range(-32, 70, 7)) + "</g>", circle(43, 100, 14, "none", stroke="#8a8e96", sw=4), circle(43, 100, 14, "none", stroke="#c8ccd2", sw=1.6), g(fit("medals.spread_eagle", 0, 0, w=30), 43, 99))


plate("Veteran Combat Theater - Air Force Combat Action Medal", "#d8202c", "COMBAT VETERAN", af_combat, 118, size=11.2)
plate("Veteran Combat Theater - Army Combat Action Badge", "#4a5228", "COMBAT VETERAN", g(cab(), X, Y, 1.12, 1.12), 118, size=11.2)
plate("Veteran Combat Theater - Army Combat Infantry Badge", "#4a5228", "COMBAT VETERAN", g(cib("#1f9ad0"), X, Y, 1.06, 1.1), 118, size=11.2)
plate("Veteran Combat Theater - Marine & Navy Combat Action Ribbon", "#a01c2c", "COMBAT VETERAN", "".join(rect(x, 66, w, 20, c) for x, w, c in ((8, 16, "#1f62b8"), (24, 15, "#f8c81c"), (39, 2, "#1f62b8"), (41, 1.6, "#d8202c"), (42.6, 2, WHITE), (44.6, 2, "#1f62b8"), (46.6, 16, "#f8c81c"), (62.6, 15, "#e0202c"))), 118, size=11.2)
