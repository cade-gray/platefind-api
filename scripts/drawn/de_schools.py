"""Delaware's school, college and Greek-letter plates: navy with a gold rim (see
org() in de.py). Schools are shown by initials, a plain shield or a plain symbol;
Greek societies by their letters."""

import al_college
import clubs
import honors as hon
import motifs
import varsity
from clubs import mono
from de import WIDE, org
from de_orgs import both, disc, feather, words
from kit import OLDSERIF, SANS, SLAB, circle, ellipse, g, line, path, rect, star
from lettering import lab
from newengland import put


def panel(letters, solid=False, w=26, y0=33, y1=108, cx=38):
    """Greek letters, one above the other, in an upright box."""
    def paint(a, b):
        step = (y1 - y0) / len(letters)
        return rect(cx - w / 2, y0, w, y1 - y0, a if solid else "none", stroke=a, sw=1.4) + "".join(lab(cx, round(y0 + step * (i + .5) + 6.4, 1), c, 18, b if solid else a, 14, OLDSERIF, "700") for i, c in enumerate(letters))
    return paint


def shield(letters, size=20, w=34, year=None, chief=None):
    """A plain shield with initials, and a date or a chief of stars."""
    def paint(a, b):
        o = path("M20 40H70V74C70 92 56 102 45 108C34 102 20 92 20 74Z", b, stroke=a, sw=2.4) + path("M24 44H66V74C66 89 54 98 45 103C36 98 24 89 24 74Z", "none", stroke=a, sw=.9)
        o += lab(45, 68 if year else 78, letters, size, a, w, OLDSERIF, "700")
        if year:
            o += line(24, 74, 66, 74, a, 1.4) + lab(45, 87, year, 11, a, 28, OLDSERIF, "700")
        if chief:
            o += "".join(star(33 + i * 12, 52, 4, a) for i in range(3))
        return o
    return paint


def block(letter, w=46, size=58, family=SLAB, y=92, outline=False, extra=None):
    """A big initial in gold."""
    return lambda a, b: lab(44, y, letter, size, "none" if outline else a, w, family, "800", stroke=a if outline else None, sw=2 if outline else None) + (extra(a, b) if extra else "")


def paw(a, b):
    return ellipse(42, 82, 17, 14, a) + "".join(ellipse(x, y, rx, 10, a, rotate=r) for x, y, rx, r in ((18, 66, 6.6, -24), (33, 51, 7, -8), (52, 51, 7, 8), (67, 66, 6.6, 24)))


def tower(a, b):
    return path("M45 30V40M41 34H49", "none", stroke=a, sw=1.6) + path("M45 40L56 66H34Z", a) + rect(35, 68, 20, 14, a) + path("M39 82V74A6 6 0 0 1 51 74V82Z", b) + rect(31, 84, 28, 26, a) + circle(45, 94, 6, b) + path("M45 90V94H48", "none", stroke=a, sw=1.2) + rect(20, 104, 50, 6, a)


def beacon(a, b):
    o = path("M34 108L38 58H52L56 108Z", a) + "".join(path(f"M{36.4 - i * .6} {72 + i * 12}H{53.6 + i * .6}", "none", stroke=b, sw=1.6) for i in range(3)) + rect(33, 54, 24, 4, a) + rect(39, 43, 12, 11, "none", stroke=a, sw=2) + path("M36 43L45 34L54 43Z", a) + rect(14, 92, 20, 16, a) + path("M11 92L24 82L37 92Z", a) + rect(20, 97, 6, 7, b)
    return o + "".join(line(45, 48, x, y, a, 1.4) for x, y in ((70, 38), (72, 50), (20, 38), (18, 50))).replace("<line", '<line opacity=".8"')


def rider(a, b):
    """A rider in a cocked hat on a rearing horse."""
    man = path("M-6 6C-8 -4 -6 -12 0 -13L8 -9L15 -11L16 -8L8 -4L5 -6L6 4L10 14L6 16L2 8Z", a, stroke=b, sw=1) + circle(2, -17, 3.6, a) + path("M-5 -19Q2 -25 9 -19Z", a)
    return put(mono(hon.rearing_horse("#222222", "#ffffff"), a, b), (18, 45, 51, 63), 46, 74, h=70) + g(man, 41, 58, 1.1)


def plume(a, b):
    """A broad hat with a long feather."""
    return path("M14 74C28 80 60 80 76 70C72 62 64 62 60 60C58 48 36 46 32 60C26 64 18 66 14 74Z", a) + path("M32 64Q46 70 60 63", "none", stroke=b, sw=2.6) + path("M56 58C62 40 74 34 80 40C80 50 70 58 60 62Z", a, stroke=b, sw=1.2) + path("M58 60L76 42", "none", stroke=b, sw=1) + lab(45, 98, "CA", 20, a, 28, OLDSERIF, "700")


def trident(a, b):
    return path("M45 44V102M31 44V58C31 68 59 68 59 58V44", "none", stroke=a, sw=4) + path("M45 32L51 46H39ZM31 36L36 48H26ZM59 36L64 48H54Z", a) + path("M45 104L41 98H49Z", a)


def torch(a, b):
    return path("M39 74H51L48 106H42Z", a) + rect(35, 68, 20, 6, a) + path("M45 66C32 62 34 50 44 38C44 48 52 48 52 42C60 52 58 62 45 66Z", a)


def bee(a, b):
    return put(mono(motifs.honeybee(), a, b, .5), (0, 0, 52, 48), 44, 70, h=54)


def hornet(a, b):
    o = ellipse(0, 9, 8, 14, a) + path("M-8 6H8M-8 12H8M-6 18H6", "none", stroke=b, sw=2) + path("M0 22L-1.6 31L1.6 31Z", a) + circle(0, -9, 7, a) + path("M-4 -10L-1 -8M4 -10L1 -8", "none", stroke=b, sw=1.4) + path("M-4 -15L-9 -21M4 -15L9 -21", "none", stroke=a, sw=1.4) + path("M-7 0C-24 -12 -30 0 -22 7C-16 11 -9 8 -7 4ZM7 0C24 -12 30 0 22 7C16 11 9 8 7 4Z", b, stroke=a, sw=1.6)
    return g(o, 40, 70, .9) + lab(28, 46, "GO", 8, a, 14, WIDE, "900") + lab(41, 110, "HORNETS!", 9, a, 50, WIDE, "900")


def roundel(top, bottom, letters, size=17, w=26, spans=(None, None), solid=False, ts=6.4, cx=43):
    return disc(top, bottom, lambda a, b: lab(0, size * .36, letters, size, a, w, OLDSERIF, "700"), 31, solid, ts, spans, cx, 72)


def tricorn(a, b):
    return path("M-17 4C-12 -8 -4 -12 2 -11C10 -10 14 -4 18 2C8 -1 -6 0 -17 4Z", a) + path("M-15 9H16", "none", stroke=a, sw=2) + lab(0, 21, "DHS", 9, a, 20)


org("Alpha Kappa Alpha", "AKA", 3, 85, 270, panel("ΑΚΑ"), "ALPHA KAPPA ALPHA SORORITY, INC.", 178, old=True)
org("Alpha Phi Alpha", "APA", 3, 92, 274, panel("ΑΦΑ", w=44), "Alpha Phi Alpha Fraternity Inc.", 180, old=True, family=OLDSERIF)
org("Caesar Rodney Centennial", "CR", 4, 105, 283, rider)
org("Cape Henlopen High School", "CH", 4, 95, 283, beacon, "CAPE HENLOPEN HIGH SCHOOL", 176)
org("Caravel Academy", "CA", 4, 88, 275, plume, "CARAVEL ACADEMY", 96, old=True)
org("Conrad HS", "CHS", 3, 87, 275, both(disc("CONRAD HIGH", "SCHOOL", feather, 31, True, 7.6, (190, 90), 40, 66), words(("LOVE AND HONOR", 108, 6, 62), cx=40, family=OLDSERIF)), "CONRAD H.S. ALUMNI", 122)
org("East Carolina University", "ECU ", 3, 85, 274, lambda a, b: path("M22 82L68 104M68 82L22 104", "none", stroke=a, sw=5, cap="round") + path("M16 60C26 58 32 54 34 44C40 38 50 38 56 44C58 54 64 58 74 60C60 70 30 70 16 60Z", a) + lab(45, 58, "ECU", 11, b, 19, WIDE, "900") + lab(45, 84, "PIRATES", 9, a, 40, WIDE, "900", stroke=b, sw=2), "EAST CAROLINA UNIVERSITY", 156)
org("Delaware State University Alumni", "DSU", 3, 95, 270, hornet, "DELAWARE STATE UNIVERSITY ALUMNI", 148, old=True)
org("Delaware Technical Community College", "DT", 4, 84, 284, lambda a, b: "".join(g(rect(-10.6, -10.6, 21.2, 21.2, a), 46 + x, 71 + y, 1, rotate=45) for x, y in ((0, -17), (0, 17), (-17, 0), (17, 0))), "DELAWARE TECHNICAL COMMUNITY COLLEGE", 194, old=True)
org("Delmar HS", "DS ", 4, 77, 274, paw, "Delmar Wildcats", 110, family=WIDE, sub_kw=None)
org("Delta Sigma Theta", "DST", 3, 98, 272, panel("ΔΣΘ"), "DELTA SIGMA THETA SORORITY", 160, old=True)
org("Dover High School", "DHS ", 3, 93, 276, lambda a, b: g(circle(0, 0, 24, "none", stroke=a, sw=1.8) + clubs.ins.arc_text("Dover High School", 28, 0, 8, a, span=140, family=SANS, weight="700") + clubs.ins.arc_text("Senators", 28, 180, 8, a, span=62, family=SANS, weight="700", inside=True) + tricorn(a, b), 46, 74))
org("Felton High School", "FHS", 4, 78, 282, both(lambda a, b: g(trident(a, b), 0, -6, .96), words(("Green Devils", 105, 8, 54), cx=43)), "FELTON ALUMNI ASSOCIATION", 156, old=True)
org("Goldey Beacom", "GBC ", 3, 90, 281, shield("GBC", 19, 34, "1886"), "Goldey-Beacom College", 132)
org("Groove Phi Groove", "G", 5, 91, 270, panel("GΦG", w=28), "GROOVE PHI GROOVE SOCIAL FELLOWSHIP INC.", 188, old=True)
org("Harrington High School", "HHS", 3, 97, 266, lambda a, b: put(mono(al_college.lion_front(), a, b), (0, 0, 100, 114), 40, 65, h=62) + lab(40, 108, "HHS", 12, a, 30, OLDSERIF, "700"), "HARRINGTON HIGH ALUMNI", 142, old=True)
org("Indian River HS Alumni", "IR ", 4, 76, 260, lambda a, b: g(feather(a, b), 44, 62, 1.7) + lab(44, 106, "IR", 14, a, 14, OLDSERIF, "700"), "INDIAN RIVER HS ALUMNI", 142, old=True)


def quartered(a, b):
    o = path("M20 46H68V78C68 94 54 102 44 108C34 102 20 94 20 78Z", b, stroke=a, sw=2) + rect(20, 38, 48, 8, a)
    return o + path("M44 50V104M24 74H65", "none", stroke=a, sw=1.4) + "".join(path(f"M{x} {y}L{x + 8} {y}L{x + 2} {y + 9}Z", a) for x in (24, 34) for y in (52, 62)) + "".join(path(f"M{x} {y}L{x + 8} {y}L{x + 2} {y + 9}Z", a) for x in (47, 56) for y in (78, 86)) + star(55, 62, 7, a) + star(35, 86, 7, a)


org("Johns Hopkins University", "JHU", 3, 98, 262, quartered, "Johns Hopkins", 74, old=True)
org("Kappa Alpha Psi", "K", 5, 93, 271, panel("ΚΑΨ", True), "KAPPA ALPHA PSI FRATERNITY", 160, old=True)


def sun_shield(a, b):
    return path("M20 36H70V74C70 92 56 102 45 108C34 102 20 92 20 74Z", b, stroke=a, sw=2.4) + "".join(g(path("M-2 -9L0 -18L2 -9Z", a), 45, 64, 1, rotate=r) for r in range(-80, 81, 20)) + path("M36 64A9 9 0 0 1 54 64Z", a) + path("M26 70Q36 66 45 72Q54 66 64 70V80Q54 76 45 82Q36 76 26 80Z", a) + path("M45 100C36 94 38 86 45 90C52 86 54 94 45 100Z", a)


org("Lehigh University", "LU ", 3, 101, 266, sun_shield, "LEHIGH UNIVERSITY", 112, old=True)
org("Newark High School", "NHS", 3, 99, 270, bee, "NEWARK HIGH SCHOOL", 114, old=True)
org("Notre Dame", "ND", 4, 94, 272, roundel("UNIVERSITY OF NOTRE DAME", "ALUMNI", "ND", 22, 26, (230, 70), False, 5.6), "UNIVERSITY OF NOTRE DAME", 172, old=True)
org("Ohio State University", "OSU", 3, 98, 272, lambda a, b: rect(20, 38, 44, 68, "none", rx=14, stroke=a, sw=9) + "".join(g(path("M0 0C-5 -10 -4 -20 0 -26C4 -20 5 -10 0 0Z", a, stroke=b, sw=1.2), 42, 84, 1, rotate=r) for r in (-64, -32, 0, 32, 64)) + line(42, 84, 42, 98, a, 2.6), "OHIO STATE UNIVERSITY", 140, old=True)
org("Omega Psi Phi", "QUE", 3, 99, 265, panel("ΩΨΦ"), "Omega Psi Phi Fraternity, Inc.", 164, old=True, family=OLDSERIF, sub_kw={"style": "italic"})
org("Penn State University", "PS", 4, 95, 282, shield("PSU", 22, 36, None, True), "PENN STATE ALUMNI", 138)
org("Phi Beta Sigma Fraternity, Inc.", "PBS", 3, 97, 268, panel("ΦΒΣ", w=40), "Phi Beta Sigma Fraternity, Inc.", 150, old=True, family=OLDSERIF)
org("Purdue University Alumni", "P", 5, 92, 283, roundel("PURDUE", "UNIVERSITY", "P", 28, 18, (110, 150), False, 8), "PURDUE UNIVERSITY ALUMNI", 170)
org("Saint Joseph’s University", "SJ", 4, 102, 278, lambda a, b: motifs.tall_fleur(45, 52, 26, a) + lab(45, 96, "SJU", 34, a, 66, OLDSERIF, "700"), "SAINT JOSEPH'S UNIVERSITY", 166, old=True)
org("Saint Mark's HS", "SM ", 4, 88, 286, lambda a, b: path("M44 24V50M37 31H51", "none", stroke=a, sw=2.4) + g(clubs.ring("SAINT MARK'S", "WILMINGTON, DELAWARE", 30, 21, b, b, a, rim=a, size=6, spans=(120, 170)), 44, 77) + star(44, 77, 13, "none", stroke=a, sw=1.6), "SAINT MARK'S HIGH SCHOOL", 162)
org("Salesianum Alumni", "SA", 4, 94, 270, roundel("SALESIANUM SCHOOL", "WILMINGTON DEL", "S", 25, 16, (190, 120)), "SALESIANUM SCHOOL ALUMNI", 166, old=True, family=OLDSERIF)
org("Temple University", "TU", 4, 100, 266, lambda a, b: rect(18, 38, 48, 62, "none", stroke=a, sw=3) + lab(42, 92, "T", 60, a, 34, SLAB, "800"), "TEMPLE UNIVERSITY ALUMNI", 190, old=True)
org("University of Delaware", "UD", 4, 98, 274, lambda a, b: lab(33, 76, "U", 52, a, 40, OLDSERIF, "700") + lab(52, 108, "D", 52, a, 40, OLDSERIF, "700", stroke=b, sw=1.4), "UNIVERSITY OF", 102, old=True)
org("University of Michigan", "UM", 4, 95, 270, block("M", 54, 50, y=88), "UNIVERSITY OF MICHIGAN ALUMNI", 192, old=True)
org("University of Pennsylvania", "UP", 4, 97, 266, shield("PENN", 13, 38, "1740"), "UNIVERSITY OF PENNSYLVANIA", 174, old=True)
org("Villanova University", "VU", 4, 101, 285, block("V", 50, 60, OLDSERIF, 96), "VILLANOVA UNIVERSITY", 136)
org("Virginia Tech", "VT", 4, 103, 266, lambda a, b: path("M18 38H68V92L43 106L18 92Z", b, stroke=a, sw=2.4) + lab(43, 56, "Virginia", 12, a, 38, OLDSERIF, "700") + lab(43, 68, "Tech", 12, a, 24, OLDSERIF, "700") + rect(32, 74, 22, 14, "none", stroke=a, sw=1.4) + path("M39 88V80M43 88V76M47 88V80", "none", stroke=a, sw=2) + lab(43, 98, "1872", 7, a, 18), old=True)
org("Wesley College", "W", 5, 87, 268, lambda a, b: lab(38, 50, "WESLEY", 15, a, 56, OLDSERIF, "700") + circle(38, 74, 18, "none", stroke=a, sw=2) + path("M38 60V88M29 69H47", "none", stroke=a, sw=3.4) + lab(38, 103, "1873", 8, a, 22, OLDSERIF, "700"), old=True)
org("West Point Academy", "WP", 4, 93, 285, lambda a, b: g(clubs.mono(clubs.g(path("M0 0", "#222222")), a, b), 0, 0) + path("M20 58H66V82C66 96 52 102 43 108C34 102 20 96 20 82Z", b, stroke=a, sw=2.2) + "".join(rect(23 + i * 8.4, 70, 4.2, 24, a) for i in range(5)) + rect(20, 58, 46, 10, a) + path("M43 78L50 88H36Z", b, stroke=a, sw=1.4) + g(path("M-4 0C-12 -10 -22 -12 -30 -8C-24 0 -14 6 -4 6ZM4 0C12 -10 22 -12 30 -8C24 0 14 6 4 6Z", a) + path("M-4 8V-4C-4 -10 4 -10 8 -6L4 -4V8Z", a), 43, 48, .9), "WEST POINT", 70)
org("West Virginia University", "WVU", 3, 95, 270, roundel("WEST VIRGINIA UNIVERSITY", "ALUMNI ASSOCIATION", "WV", 20, 28, (200, 140), False, 5.4, 38), "WEST VIRGINIA UNIVERSITY", 162, old=True)
org("William Henry HS Alumni", "WHH ", 3, 82, 276, lambda a, b: put(mono(varsity.ram("#222222", "#222222", "#f0f0f0", "#f0f0f0"), a, b), (-51, -46, 98, 92), 42, 62, h=56) + lab(41, 104, "RAMS", 14, a, 44), "WILLIAM HENRY HIGH SCHOOL ALUMNI", 218)
org("Wilmington University", "WU", 4, 96, 268, tower, "WILMINGTON UNIVERSITY", 146)


def three_part(a, b):
    return path("M20 40H70V74C70 92 56 102 45 108C34 102 20 92 20 74Z", b, stroke=a, sw=2.2) + path("M20 56H70M20 82H68", "none", stroke=a, sw=1.4) + "".join(star(30 + i * 7.5, 48, 3, a) for i in range(5)) + lab(45, 76, "ΖΦΒ", 17, a, 40, OLDSERIF, "700") + path("M36 90Q45 84 54 90L45 100Z", a)


org("Zeta Phi Beta", "Z", 5, 88, 265, three_part, "ZETA PHI BETA SORORITY, INCORPORATED", 196, old=True)
