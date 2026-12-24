"""Massachusetts' military, medal and other special plates, drawn against the
Passenger Plates Manual (mass.gov, Dec 2026); the shared frame is in ma.py."""

import dies
import insignia as ins
import ok_art
from ct_orgs import heart_medal
from kit import OLDSERIF, SANS, circle, g, line, path, rect, star
from lettering import lab
from ma import BLUE, INK, RED, WHITE, base, digits, holes, ma, name, tag, year
from newengland import put

def three(k, face, blue, sticker=None):
    """The plates with words at the left and three digits at the right."""
    k.face = face
    name(k, blue)
    year(k, sticker or "#2a72b8", WHITE)
    holes(k)
    digits(k, 3, 161, 278)


ARIAL = "'Arial Narrow',Arial,sans-serif"


def spirit(k, fill="#2a72b8"):
    tag(k, "The Spirit of America", 158, fill, y=139, size=16)


@ma("Medical Doctor")
def doctor(k):
    base(k, None, sticker="#2a72b8", ink=WHITE, at=(103, 268))
    k.over(dies.fit("MD", 27, 88, 59, 34, 5.2, RED, .84))
    spirit(k)


@ma("Bronze Star")
def bronze(k):
    c = "#c8505a"
    base(k, "VB", "#f1f8f7", "#3f4a94", c, "#4a5a5a", mon=None, ink=WHITE)
    k.add(lab(36, 30, "BRONZE STAR", 6, "#5a6470", 45, SANS, "700"), g(ins.medal("bronze_star", 0, 0, 1.9), 36, 35))
    tag(k, "Veteran", 77, "#5a609c", family=OLDSERIF, weight="400", style=None, size=19)


@ma("Congressional Medal of Honor")
def honor(k):
    k.face = "#5b9fd6"
    name(k, "#f2f6fa", y=138, x=151, w=166)
    k.over("".join(circle(x, y, 3.4, "#f2f6fa", stroke="#3f7cb0", sw=.7) for x, y in ((64, 16), (237, 16), (64, 135), (237, 135))))
    digits(k, 3, 90, 209, "#f7f9fb", lift="#4a86ba")
    k.add(star(151, 11, 4.4, "#f2f6fa"), "".join(star(x, y, 6.4, "#f2f6fa") for p in ((49, 41), (62, 58), (52, 71), (76, 74), (62, 86), (49, 100)) for x, y in (p, (301 - p[0], p[1]))))
    k.over(lab(150, 24, "CONGRESSIONAL", 9, "#f2f6fa", 86, OLDSERIF, "400"), lab(150, 37, "MEDAL OF HONOR", 13, "#f2f6fa", 137, OLDSERIF, "400"))


@ma("Distinguished Flying Cross")
def dfc(k):
    base(k, "DF", "#d9e5e6", "#1f5a98", "#b01c22", mon=None)
    k.add(ins.arc_text("DISTINGUISHED", 24, 0, 5.8, INK, cx=40, cy=57, family=SANS, weight="700", span=112), ins.arc_text("FLYING CROSS", 25, 180, 5.8, INK, cx=40, cy=97, family=SANS, weight="700", span=96, inside=True), g(ins.medal("dfc", 0, 0, 1.62), 40, 41))
    tag(k, "Veteran", 72, "#2a62a0", family=OLDSERIF, style=None, size=17, y=138)


@ma("Ex-POW")
def pow_(k):
    three(k, "#e9e9ec", "#1f4fb4")
    r = "#b81c2c"
    k.add(path("M27 10C32 22 21 30 27 42C33 54 21 62 27 74C33 86 21 94 27 106C32 118 22 126 28 136", "none", stroke=r, sw=1.6), path("M29 10C22 22 33 30 27 42C21 54 33 62 27 74C21 86 33 94 27 106C22 118 32 126 26 136", "none", stroke=r, sw=1.2), "".join(path(f"M{12} {y - 8}L27 {y}L44 {y + 1}M14 {y + 9}L27 {y}L38 {y - 10}M18 {y + 2}L36 {y + 9}", "none", stroke=r, sw=2) for y in (46, 100)))
    k.over(lab(97, 76, "EX", 31, r, 41, SANS, "700"), lab(96, 108, "POW", 31, r, 73, SANS, "700"))
    spirit(k, "#1f5cb8")


@ma("Gold Star Family")
def gold(k):
    base(k, "GS", "#dfe7ea", red="#c81c24")
    k.add(rect(9, 8, 61, 128, k.lin([(0, "#8a98a4"), (.25, "#2a3038"), (.4, "#0c0e12"), (.7, "#14171c"), (.85, "#5a6670"), (1, "#c4ced4")])))
    k.add(star(39.6, 74, 27, "#e0a848"), "".join(g(path("M0 0L0 -27L6.1 -8.4Z", "#b8802c", opacity=.7), 39.6, 74, 1, rotate=i * 72) for i in range(5)), "".join(star(x, y, 4.2, "#e0a848") for x, y in ((25, 56), (55, 56), (17, 82), (62, 82), (40, 99))))
    k.over(lab(153, 138, "GOLD STAR FAMILY", 17, "#d89a34", 155, "'Arial Black',Arial,sans-serif", "900", stroke="#23262c", sw=2))


@ma("Legion of Valor")
def legion(k):
    three(k, "#e9ebee", "#1f5cb4")
    k.over(lab(9, 81, "LEGION", 41, RED, 89, ARIAL, "700", anchor="start"), lab(9, 118, "OF VALOR", 41, RED, 122, ARIAL, "700", anchor="start"))
    spirit(k, "#1f66b8")


@ma("Medal of Liberty")
def liberty(k):
    base(k, "ML", "#e3dfe1", red="#c41c3c")
    b = "#8a6234"
    k.add(path("M21 38H58V62L45 78H34L21 62Z", "#5a3fa4"), path("M21 38H25V65L21 62ZM58 38H54V65L58 62Z", "#23243c"), rect(35, 77, 8, 6, "#b08a4c", stroke="#4a3010", sw=.8), path("M39 126C20 112 16 96 26 88C32 84 37 86 39 89C41 86 46 84 52 88C62 96 58 112 39 126Z", b, stroke="#4a3010", sw=1.4), path("M39 119C26 108 23 97 30 93C35 91 38 94 39 96C40 94 43 91 48 93C55 97 52 108 39 119Z", "#6a4822"), star(39, 104, 9, "#d8b888", stroke="#4a3010", sw=.6))
    tag(k, "Medal of Liberty", 117, "#2a62ac", family=OLDSERIF, style=None, size=16, y=138)


@ma("National Guard")
def guard(k):
    base(k, None, "#eef0f8", "#1f6cc0", mon=None, ink=WHITE, sticker="#2a7ac8", at=(84, 249))
    r = "#b8202c"
    k.add(put(ok_art.militia("#8c1420", "#d0404a"), (3, 2, 28, 59), 35, 80, h=88))
    k.over(dies.fit("NATIONAL", 74, 158, 121, 15, 3, r, .8), dies.fit("GUARD", 169, 228, 121, 15, 3, r, .8))


@ma("Pearl Harbor Survivor")
def pearl(k):
    base(k, None, "#eceef4", "#20307c", mon=None, at=(109, 273))
    c = "#d0a83c"
    k.add(ins.arc_text("· PEARL HARBOR SURVIVOR ·", 39, 4, 7.6, "#20307c", cx=54, cy=88, family=SANS, weight="700", span=212))
    k.add(path("M33 50C35 62 38 72 47 80C52 84 60 84 66 82M33 50C42 56 52 60 60 66C64 69 68 69 72 68C78 67 82 71 81 76L83 82L77 80C74 84 70 86 67 88C60 94 52 94 47 90C43 94 38 96 31 97L36 92L30 91L38 87C36 84 35 80 35 76L38 78C36 72 34 66 34 61L38 66C36 60 34 55 33 50ZM38 56L50 70M41 63L54 76M44 71L58 80M48 60L62 74M54 63L66 76M72 72C74 71 76 72 77 74L74 75ZM55 94L53 101M61 93L62 100M53 101L49 103M53 101L55 104M62 100L59 103M62 100L65 102", "none", stroke=c, sw=1.5, join="round"), path("M38 104L62 99C69 98 73 101 73 105L49 114L47 110L40 113Z", "none", stroke="#c8303c", sw=1.5))
    tag(k, "Veteran", 74, "#2a3a94", family=OLDSERIF, style=None, size=17, y=138)


@ma("Purple Heart")
def purple(k):
    k.face = "#e4eae3"
    name(k)
    year(k)
    holes(k)
    digits(k, 4, 78, 238, "#b8202c")
    k.add(put(heart_medal(k), (246, 36, 48, 111), 38, 88, h=101))
    tag(k, "Combat Wounded", 144, "#6a4a9c", family=OLDSERIF, weight="400", style=None, size=18, y=138)


@ma("Silver Star")
def silver(k):
    c = "#c8404a"
    base(k, "VS", "#dcebe7", "#3a4488", c, "#3a4a4c", mon=None, ink=WHITE)
    k.add(lab(34, 33, "SILVER STAR", 6, "#5a6470", 42, SANS, "700"), g(ins.medal("silver_star", 0, 0, 1.68), 34, 38))
    tag(k, "Veteran", 79, "#444c8c", family=OLDSERIF, weight="400", style=None, size=19, y=143)


@ma("Veteran")
def veteran(k):
    base(k, None, "#e9ebf2", "#1f5cb8", mon=None, at=(113, 277))
    k.add(line(18, 39, 18, 112, "#2a48b0", 3), g(ins.wave(0, 0, 60, 42, .12, .3, 1.1, red="#c02434", blue="#2a48b0"), 20, 42))
    tag(k, "Veteran", 73, "#2a52a8", family=OLDSERIF, style=None, size=17, y=138)


@ma("Electric Vehicle")
def electric(k):
    base(k, "VE")
    c = "#3f9a34"
    k.add(path("M27 84H20C15 83 15 77 18 74C24 72 26 62 34 62H46C54 62 54 72 58 76L58 84H51M43 84H35", "none", stroke=c, sw=2.2, join="round"), circle(31, 84, 4.2, "none", stroke=c, sw=2.2), circle(47, 84, 4.2, "none", stroke=c, sw=2.2), path("M58 84C64 86 62 78 66 77", "none", stroke=c, sw=2.2), path("M64 78L70 72L74 78L68 82ZM70 73L74 69M73 76L77 72", c, stroke=c, sw=1.4))
    k.over(lab(152, 139, "ELECTRIC VEHICLE", 15, BLUE, 148, SANS, "700"))


@ma("Ham Operator")
def ham(k):
    k.face = "#e9eaec"
    name(k, "#2a6cb0")
    year(k, "#2a72b8", WHITE)
    holes(k)
    n = k.number(1)
    k.over(dies.fit("W" + n, 48, 122, 41, 70, 7.4, RED, .82), dies.fit(dies.letters(k.slug, 2), 174, 252, 41, 70, 7.4, RED, .82), path("M162 47L152 82L148 74L136 110", "none", stroke=RED, sw=4, join="round"))
    spirit(k)


@ma("News Photographer")
def news(k):
    three(k, "#e9eaec", "#2a6cb0")
    k.over(dies.fit("NEWS", 33, 124, 45, 28, 4.4, RED, .82), dies.fit("PHOTOG", 19, 138, 80, 28, 4.4, RED, .82))
    spirit(k)
