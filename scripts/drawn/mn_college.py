"""Minnesota's collegiate plates: each school's emblem on the Explore
Minnesota.com sheet, its name along the foot (dps.mn.gov, Dec 2026)."""

import math

from fitted import fit
from greatlakes import INK, WHITE, rows, shield
from kit import OLDSERIF, SANS, SLAB, circle, ellipse, g, line, path, poly, rect, star
from lettering import lab
from mn import plate
from newengland import clip, firs

MAROON, PURPLE = "#7a1230", "#4a2a86"


def college(design, art, words, ww=None, size=None, month="FEB"):
    w = ww or min(162, len(words) * 7.4)
    plate(design, art, words, "0AA00", 94, 284, ww=w, month=month, size=size or min(15, w / len(words) * 1.8))


def block(body, y, size, c, w, edge=None, sw=2, fam=SLAB, x=47, **kw):
    return lab(x, y, body, size, c, w, fam, "900", stroke=edge, sw=sw if edge else None, **kw)


def big_m(c, edge, cx=47, cy=74, s=1.0):
    d = "M-31 -20H-10L0 -4L10 -20H31V-9H26V9H31V20H9V9H13V-3L3 14H-3L-13 -3V9H-9V20H-31V9H-26V-9H-31Z"
    return g((path(d, c, stroke=edge, sw=5, join="round") if edge else "") + path(d, c, stroke=c, sw=.4), cx, cy, s)


college("Augsburg University", path("M8 118C20 116 26 108 34 94L56 56H68L76 108C77 112 80 114 84 114V118H58V114C64 114 66 112 65 106L64 98H42L38 106C34 112 38 114 44 114V118ZM46 92H63L59 66Z", "#6a1f6e"), "Augsburg University", 148, month="JAN")
college("College of Saint Benedict", block("CSB", 90, 30, "#c8202e", 62, WHITE, 4) + lab(47, 104, "BENNIES", 8, "#c8202e", 46, SANS, "900"), "College of St Benedict")
college("Saint John's University", block("SJU", 90, 30, "#c8202e", 62, WHITE, 4) + lab(47, 104, "JOHNNIES", 8, "#c8202e", 50, SANS, "900"), "Saint John's University")


def concordia(k):
    t, gr, go = "#9a5a3a", "#8d9288", "#b8a86a"
    return (poly([(18, 53), (46, 50), (46, 81), (18, 84)], t) + path("M32 55V80M24 64L40 62", "none", stroke=WHITE, sw=3) + poly([(49, 50), (77, 53), (77, 82), (49, 80)], gr) + circle(63, 66, 10, "none", stroke=WHITE, sw=1.4) + path("M53 66H73M63 56V76M57 58C54 64 54 68 57 74M69 58C72 64 72 68 69 74", "none", stroke=WHITE, sw=1) +
            poly([(18, 87), (46, 84), (46, 118), (18, 114)], go) + path("M24 111C26 100 32 92 42 88C42 98 36 106 26 108", WHITE) + poly([(49, 83), (77, 85), (77, 116), (49, 118)], "#7a8078") + circle(63, 92, 3.6, WHITE) + path("M53 94C58 100 60 100 60 112H66C66 100 68 100 73 94C66 98 60 98 53 94Z", WHITE))


college("Concordia University, St. Paul", concordia, "Concordia University St Paul", 158)
college("Hamline University", lab(40, 96, "H", 54, MAROON, 48, OLDSERIF, "700") + lab(58, 116, "U", 50, MAROON, 44, OLDSERIF, "700", stroke=WHITE, sw=1.4), "Hamline University", 134)
college("Minnesota State University, Mankato", path("M36 76C24 70 26 60 34 54C32 60 38 60 40 52C48 60 46 70 42 76Z", "#eeb42c", stroke="#3b2064", sw=1) + block("MSU", 103, 32, "#3b2064", 68, "#eeb42c", 3), "Minnesota State Mankato", 160)
college("St. Cloud State University", path("M76 78H64C62 70 56 66 46 66C32 66 24 74 24 84C24 94 32 102 46 102C56 102 62 98 64 90H76C74 104 62 112 46 112C24 112 12 100 12 84C12 68 24 56 46 56C62 56 74 64 76 78Z", "#c8202e", stroke=INK, sw=3) + path("M76 78H64C62 70 56 66 46 66C32 66 24 74 24 84C24 94 32 102 46 102C56 102 62 98 64 90H76C74 104 62 112 46 112C24 112 12 100 12 84C12 68 24 56 46 56C62 56 74 64 76 78Z", "#c8202e", stroke=WHITE, sw=.8) + block("ST", 93, 25, INK, 34, WHITE, 2, x=47), "St Cloud State University")
college("St. Olaf College", path("M38 58C44 62 52 62 58 58V68C54 72 44 72 38 68Z", INK) + path("M40 71C46 73 54 72 58 69C58 78 54 84 48 87C42 84 40 78 40 71Z", "#e8a92c") + lab(47, 100, "ST. OLAF", 14, INK, 64, OLDSERIF, "400") + lab(47, 110, "COLLEGE", 8, "#d9962c", 62, SANS, "400"), "St Olaf College", 108, 15)
college("University of Minnesota Duluth", block("MINNESOTA", 67, 15, MAROON, 68, WHITE, 2) + block("DULUTH", 118, 15, MAROON, 58, WHITE, 2) + fit("varsity.bulldog_face", 47, 87, h=40, c="#f0c04a", shade="#c9922a", dark="#2a1c14"), "University of Minnesota")
college("University of Northwestern - St. Paul", shield(47, 84, 48, 58, "#2a2350", "#8d8aa8", 1.6, path("M-14 -4C-14 -12 -12 -16 -8 -18L-6 -8L-2 -20H2L6 -8L8 -18C12 -16 14 -12 14 -4Z", "#d9a53a") + lab(0, 18, "N", 22, WHITE, 18, OLDSERIF, "700")), "University of Northwestern-St Paul", 162)
college("Bemidji State University", ellipse(47, 72, 18, 17, "#2f7a5a") + ellipse(47, 72, 16, 15, WHITE) + firs(36, 56, 78, 10, 24, "#2f7a5a", 6) + path("M32 78C40 76 54 80 62 78M34 82H60", "none", stroke="#2f7a5a", sw=1.6) + lab(47, 101, "BEMIDJI", 16, "#26407e", 68, OLDSERIF, "700") + lab(47, 109, "STATE UNIVERSITY", 6.4, "#26407e", 68, OLDSERIF, "700"), "Bemidji State University")


def scholastica(k):
    b, y = "#4f8fc4", "#e2dc5a"
    return shield(47, 84, 54, 66, "#c9ced2", "#8a9098", 1.2) + shield(47, 84, 46, 58, b, y, 1.2, path("M-16 -2C-10 -6 -4 -5 0 -2C4 -5 10 -6 16 -2V14C10 11 4 11 0 14C-4 11 -10 11 -16 14ZM0 -2V14M-12 3H-4M-12 7H-4M4 3H12M4 7H12", "none", stroke=y, sw=1.6) + "".join(circle(x, yy, 2.6, "none", stroke=y, sw=1.2) for x, yy in ((-10, -14), (0, -18), (10, -14))) + path("M0 -14V-6M-6 20H6", "none", stroke=y, sw=1.4))


college("College of St. Scholastica", scholastica, "The College of St. Scholastica", 162)
college("Crown College", shield(47, 84, 64, 68, WHITE, INK, 1.2) + shield(47, 84, 58, 62, "#552a82", None, 1, path("M-20 -4L-14 -16L-7 -8L0 -20L7 -8L14 -16L20 -4C8 -8 -8 -8 -20 -4Z", "none", stroke=WHITE, sw=2.4, join="round") + path("M16 2C2 -4 -18 0 -18 8C-18 14 4 14 14 8", "none", stroke=WHITE, sw=2.8)), "Crown College", 104, 15)
college("Macalester College", lambda k: lab(47, 60, "MACALESTER", 9.6, "#7a7468", 72, OLDSERIF, "400") + lab(47, 71, "COLLEGE", 9.6, "#7a7468", 50, OLDSERIF, "400") + clip(k, "".join(line(20 + i * 7, 76, 56 + i * 7, 118, "#a8323c", 3) + line(74 - i * 7, 76, 38 - i * 7, 118, "#a8323c", 3) for i in range(-3, 5)), "M32 78H62V98C62 108 54 113 47 117C40 113 32 108 32 98Z"), "Macalester College", 140, 14)


def dragon(k):
    r = "#d2232c"
    return circle(50, 86, 26, "none", stroke=INK, sw=7) + "".join(g(path("M-4 -28L0 -36L4 -28Z", INK), 50, 86, rotate=a) for a in range(20, 330, 28)) + path("M34 80C44 66 60 62 70 58L68 50L78 56L86 54L82 62C84 70 78 74 70 76L58 82C50 90 44 92 38 90Z", INK, stroke=WHITE, sw=1.4) + circle(74, 62, 1.8, WHITE) + path("M52 78C40 84 34 96 22 98C18 98 14 96 12 100C16 112 32 112 40 102C46 94 48 86 56 82Z", r, stroke=WHITE, sw=1.2)


college("Minnesota State University Moorhead", dragon, "Minnesota State University Moorhead", 162)
college("Southwest Minnesota State University", fit("ky_causes.foal_portrait", 47, 76, h=50) + block("SMSU", 114, 25, "#6a3a1e", 70, "#e0c088", 3, style="italic"), "Southwest Minnesota State", 160)
college("University of Minnesota Morris", big_m(MAROON, None, 47, 74, .98) + lab(47, 113, "MORRIS", 14, MAROON, 62, SLAB, "700"), "University of Minnesota")
college("University of St. Thomas", shield(47, 85, 60, 68, "#56308a", WHITE, 1, "") + shield(47, 85, 54, 61, "none", WHITE, 2) + lab(47, 100, "S", 42, WHITE, 32, SLAB, "900") + path("M31 66H63V76H58V72H50V104H55V109H39V104H44V72H36V76H31Z", WHITE, stroke="#56308a", sw=1.8), "University of St. Thomas")
college("Bethel University", rect(12, 55, 71, 36, "#17171a") + rect(12, 92, 71, 20, "#2f5fa8") + rect(12, 90.4, 71, 1.4, "#d9b04a") + lab(47, 73, "BETHEL", 14, WHITE, 58, OLDSERIF, "400") + lab(47, 84, "UNIVERSITY", 8.6, WHITE, 58, OLDSERIF, "400"), "Bethel University", 124, 15)
college("Concordia College, Moorhead", path("M76 80L66 82C62 76 56 72 48 72C38 72 30 78 26 86C30 94 38 100 48 100C56 100 62 96 66 90L76 92C70 102 60 108 48 108C32 108 22 98 14 86C22 74 32 64 48 64C60 64 70 70 76 80Z", MAROON, stroke="#f0d06a", sw=2), "Concordia College Moorhead", 160)


def crown(x, y, s):
    c = "#eab72c"
    return g(path("M-14 12L-16 -4C-14 -8 -10 -6 -9 -3L-6 2C-8 -4 -6 -8 -2 -8V-14H2V-8C6 -8 8 -4 6 2L9 -3C10 -6 14 -8 16 -4L14 12Z", c) + rect(-12, 6, 24, 2, WHITE), x, y, s)


college("Gustavus Adolphus College", crown(28, 68, .98) + crown(68, 68, .98) + crown(48, 100, .98), "Gustavus Adolphus", 136, 14.6)
college("Metro State University", "".join(path(d, c) for d, c in (("M26 88V64L36 58V88Z", "#f0a23a"), ("M36 58L47 68V80L36 70Z", "#d8572c"), ("M47 68L58 58V70L47 80Z", "#2f9a8a"), ("M58 58L68 64V88H58Z", "#1f3f6a"), ("M41 76L47 82L53 76V88H41Z", "#8ab83a"))) + lab(47, 101, "METRO STATE", 9.4, "#1c2f52", 76, SANS, "900") + lab(47, 110, "UNIVERSITY", 7, "#1c2f52", 56, SANS, "700"), "Metro State University", 146, 13, month="")


def rose_window(k):
    p = "#4a2a9a"
    o = circle(0, 0, 33, p) + "".join(g(path("M-3.4 -13L-5.4 -26A5.4 5.4 0 0 1 5.4 -26L3.4 -13Z", WHITE) + circle(0, -25, 2.8, p) + line(0, -13, 0, -22, p, 1), rotate=a) for a in range(0, 360, 30))
    return g(o + circle(0, 0, 10.6, WHITE) + "".join(circle(7 * math.cos(math.radians(a)), 7 * math.sin(math.radians(a)), 1.9, p) for a in range(0, 360, 45)) + circle(0, 0, 3.6, p) + circle(0, 0, 33, "none", stroke=p, sw=2), 47, 85)


college("St. Catherine University", rose_window, "St Catherine University")
college("Saint Mary's University of Minnesota", shield(47, 84, 48, 62, "#c0203a", "#c9ced2", 1.6, star(0, -4, 20, WHITE, .28, points=8) + circle(0, -4, 4, WHITE) + path("M0 -26V26", "none", stroke=WHITE, sw=2.4)), "Saint Mary's University", 160)
college("University of Minnesota Crookston", big_m(MAROON, "#f0b83a", 47, 75, .96) + lab(47, 112, "CROOKSTON", 10.6, MAROON, 66, OLDSERIF, "400"), "University of Minnesota")


def gopher(k):
    br, lt, dk = "#a8743a", "#ecd3a0", "#3a2010"
    o = ellipse(0, 18, 12, 16, br) + path("M-10 8C-6 4 6 4 10 8L11 26H-11Z", MAROON, stroke=dk, sw=1) + lab(0, 22, "M", 11, "#f0c04a", 12, SLAB, "900") + path("M-8 32L-12 42H-3L-2 32ZM8 32L12 42H3L2 32Z", br, stroke=dk, sw=1)
    o += circle(-9, -13, 3.6, br, stroke=dk, sw=1) + circle(9, -13, 3.6, br, stroke=dk, sw=1) + ellipse(0, -5, 12, 11.4, br) + path("M-10 0C-10 -6 10 -6 10 0C10 6 5 8 0 8S-10 6 -10 0Z", lt) + circle(-4, -8, 1.8, dk) + circle(4, -8, 1.8, dk) + ellipse(0, -2.4, 2.8, 1.8, dk) + rect(-2.4, 1, 4.8, 5, WHITE, stroke=dk, sw=.6) + path("M-10 12C-20 14 -22 22 -16 26M10 12C18 8 18 0 14 -4", "none", stroke=br, sw=4.4, cap="round")
    return big_m(MAROON, "#f0b83a", 38, 82, .72) + g(o, 66, 74, .84) + rows(47, ("MINNESOTA", 108, 7.6, 52), ("GOLDEN GOPHERS", 116, 7.6, 70), fill=INK, family=SLAB, weight="900")


college("University of Minnesota Twin Cities", gopher, "University of Minnesota")
college("Winona State University", path("M46 82C32 80 32 68 44 64C40 70 48 70 52 64C56 60 54 56 48 54C62 54 66 64 58 72C54 76 54 80 46 82Z", "#3a2f9a") + path("M26 88H36L38 106H42V88H54V106H58L60 88H70L66 118H30Z", "#3a2f9a") + path("M42 86H54", "none", stroke="#3a2f9a", sw=3), "Winona State University")
