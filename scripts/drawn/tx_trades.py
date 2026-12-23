"""Texas plates that need proof of a trade, office, award or membership: the American
Legion and Blue Knights, teachers, firefighters, peace officers, EMS, radio operators."""

import math

import motifs
from insignia import arc_text, facet_star
from emblems import ellipse
from kit import SANS, circle, g, line, path, poly, rect, star, text
from tx import INK, SHAPE, WHITE, blob, card, clip, lone_star, pen, state, words
from tx_service import NUM

CX = 184.4
NAVY = "#1f2660"


def leaves(r, c, dk, a0, a1, n, size, cx=0, cy=0, berries=None):
    """One side of a laurel spray round (cx, cy) from angle a0 to a1 (0 is up, clockwise)."""
    o = ""
    for i in range(n):
        a = a0 + (a1 - a0) * i / (n - 1)
        t = math.radians(a - 90)
        turn = 90 if a1 > a0 else -90
        for off, tilt in ((-size * .55, -28), (size * .55, 28)):
            x, y = cx + (r + off) * math.cos(t), cy + (r + off) * math.sin(t)
            o += g(path(f"M{-size:.1f} 0 Q0 {-size * .62:.1f} {size:.1f} 0 Q0 {size * .62:.1f} {-size:.1f} 0 Z", c, stroke=dk, sw=.35), round(x, 1), round(y, 1), rotate=round(a - 90 + turn + (tilt if turn > 0 else -tilt)))
        if berries and i % 2:
            o += circle(round(cx + (r + size) * math.cos(t), 1), round(cy + (r + size) * math.sin(t), 1), .5, berries)
    return o


@card("American Legion", (107.7, 12.3, 224.6, 39), INK, (258.7, 12.7, 29.6), ("STILL SERVING AMERICA", 73.6, 222, 137.2, 9.4, "#b01f2c", "sans", dict(weight="700")), cx=CX)
def american_legion(k):
    mr, gd, nv = "#6a2028", "#d9b24c", "#24346e"
    n = 36
    k.add("".join(g(path("M-3.5 -31 L-3.6 -38.4 L0 -40.4 L3.6 -38.4 L3.5 -31 Z", mr) + path("M-3.4 -31 L-3.5 -38.4 L-1.4 -39.4 L-1.2 -31 Z", "#c98a3e") + path("M1 -31 L1.2 -39.6 L2.4 -39 L2.2 -31 Z", "#c98a3e"), 51.6, 71.6, sy=1.0, rotate=360 / n * i) for i in range(n)))
    k.add(circle(51.6, 71.6, 32.6, nv, stroke=gd, sw=1.4), circle(51.6, 71.6, 23.6, mr, stroke=gd, sw=1.6))
    k.add(leaves(18.6, "#d49a5a", "#7a4420", 176, 24, 15, 3.4, 51.6, 71.6), leaves(18.6, "#d49a5a", "#7a4420", -176, -24, 15, 3.4, 51.6, 71.6))
    k.add(facet_star(51.6, 71.6, 22.4, "#c98a3e", "#6a3a18", "#efc27a"), circle(51.6, 71.6, 9.4, "#7a2a2c", stroke="#e0b060", sw=1), circle(51.6, 71.6, 7.6, "none", stroke="#e0b060", sw=.5), words("U.S.", 45.4, 58.4, 75.2, 7, "#f0cf9a", "roman", weight="700"))
    k.add(arc_text("AMERICAN", 25, 0, 6.8, gd, span=118, family=SANS, cx=51.6, cy=71.6), arc_text("LEGION", 25, 180, 6.8, gd, span=88, family=SANS, inside=True, cx=51.6, cy=71.6))
    k.add(words("AMERICAN LEGION FAMILY", 10.6, 93.4, 120, 5, "#b01f2c", "sans", weight="700"))


@card("Blue Knights", (81.3, 14.7, 218.7, 40), INK, (256, 14.7), ("Blue Knights  Int'l LEMC", 77.4, 225, 137.6, 9.6, "#2a365a", "light", dict(style="italic", weight="500")), cx=CX, n=6)
def blue_knights(k):
    n, b, w, kk, yl = "#26386e", "#1f8fd0", "#dfe6ee", "#15181f", "#efd92a"
    sh = "M43 35.6 C49 40.6 61 42.6 74.4 40.4 C76 56 77 68 74 80 C69 98 56 112 43 121 C30 112 16 98 11.6 80 C8.6 68 9.6 56 11.4 42 C24 45 36 42 43 35.6 Z"
    k.add(path(sh, w), clip(k, sh, poly([(8, 42), (20, 40), (80, 71), (74, 84), (64, 102), (8, 72)], b)), path(sh, "none", stroke=n, sw=2.8, join="miter"))
    # the wheel and its yellow wings
    k.add(circle(42, 104, 7.6, WHITE, stroke=kk, sw=2.4), "".join(line(42, 104, round(42 + 6.6 * math.cos(math.radians(a)), 1), round(104 + 6.6 * math.sin(math.radians(a)), 1), kk, .6) for a in range(0, 360, 30)), circle(42, 104, 1.6, kk), pen("43,92 42,98 42,104", kk, 1.4))
    k.add(blob("42,103! 44,97 50,93 57,90 61.6,88.4! 61,93 58.6,97 60.4,96.6! 58,101 54,103.6 55.4,103.8! 50,107 45,106!", yl, stroke=kk, sw=.7), pen("45,102 51,97 58.6,93", kk, .5), pen("46,104 52,100.6 58,97.4", kk, .5))
    # white horse rearing, facing left
    k.add(blob("48,75! 55,74 60,81 61,90! 57,92 54,90 52,93! 48,95 45,93 44,88! 40,84 38,80 38,74!", WHITE, stroke=kk, sw=.8), blob("57,77! 63,79 63,87 60.4,94! 59,88 58,84 55,81!", WHITE, stroke=kk, sw=.7))
    k.add(blob("37,83! 34,87 31,86 28.6,81! 27,82 25.4,85 25,88! 23,86.6 23.6,82 26.4,78.4! 30,78.6 32,82 35,79!", WHITE, stroke=kk, sw=.7), blob("35,78! 31,78 27,74 22.4,74.6! 20,77 21.6,80 20,81.4! 17.6,79 18,74 20.6,71.8! 26,70.6 32,71.6 37,73!", WHITE, stroke=kk, sw=.7))
    k.add(blob("36,82! 34,74 32,69 31.6,65! 29,66.6 26,68.6 23.6,68.4! 21.6,67 22.4,64 25,61.6! 26,58 29,55.6 32,54.6! 32.6,53 34,52 34.6,54! 40,56 43,62 45,69! 49,74 50,79 47,84!", WHITE, stroke=kk, sw=.8), blob("33.6,54.4! 38,55.4 41.4,60 43.4,66! 40,65 40.4,62 37.6,61.6! 38,59 35.6,58.6 34,56.4!", "#c9d2dc", stroke=kk, sw=.5), circle(28.6, 60, .8, kk), pen("23.4,66 25.4,66 26.6,64.6", kk, .5), pen("25,61.6 29,64 32,62", yl, .9), pen("29,64 36,66 43,67", yl, .9), pen("36,81 41,79 46,82", yl, .9))
    # rider in blue armour
    k.add(blob("44,71! 50,70 53,74! 50,82 47,86 46.6,92! 43,92 41,91! 42,84 43,78!", b, stroke=kk, sw=.8), blob("41,90.6! 46.6,91.6 46,94! 41,94 38,93!", "#1a5f9a", stroke=kk, sw=.7), blob("44,60! 47,57.6 52,58 54.6,61! 55,67 54,72 51,74! 47,74 44,72!", b, stroke=kk, sw=.8), blob("51,60! 54.4,61 54,66 50,69! 46,70 42,68! 42,65.6 46,66 49,64.6!", "#4ab0e6", stroke=kk, sw=.7), circle(41.6, 66.6, 1.7, b, stroke=kk, sw=.6))
    k.add(blob("46.4,58! 45.6,54 47,51 50.6,50.4! 54,51 54.6,55 53,58.4!", b, stroke=kk, sw=.8), pen("46,53.4 49,54 51,53", kk, .8), pen("46.6,55.6 49,56", kk, .5), blob("51,50.6! 49,47 51,43.6 55,43! 60,43 62,47 60,51! 58,54 56,54 55.6,51.6! 53,52.6 52,52!", "#2f7fb8", stroke=kk, sw=.7), pen("53,49 55,46.6 58.4,47", kk, .5))
    k.add(line(15.6, 58.8, 47, 67.4, kk, 2), line(18, 59.6, 46, 67.2, yl, .9), poly([(13, 58), (18, 57.4), (17.6, 61)], kk), blob("17,60.4! 22,63.4 28,63.6 31.6,65! 31,70 29,74! 25,72.4 21,74 17.6,71! 16,67 16,63!", "#26386e", stroke=kk, sw=.6), words("Blue", 19, 26, 67.2, 3, yl, "roman", weight="700"), words("Knights", 17.8, 29.8, 71, 3, yl, "roman", weight="700"))


@card("Deaf Driver Awareness", (81, 14.7, 218.3, 40), INK, None, None, cx=CX, n=6)
def deaf_driver(k):
    b, n = "#1668a4", "#10375e"
    for p in ("15.6,56.4! 18,61 22,67 28,72! 40,78 56,81 74,80.4! 60,86 44,86 32,80! 24,74 17,64!", "20.6,57.4! 26,64 34,70 44,73! 52,76 62,79 74,80.4! 58,83 42,80 32,73! 26,68 21,62!", "35.6,63.8! 40,69 50,75 74,80.4! 56,80 44,76 38,70!"):
        k.add(blob(p, b, stroke="#dbe2ea", sw=.5))
    k.add(star(40.8, 70.6, 15.6, "#d0202c"))
    k.add(blob("33,72.6! 42,77 56,80 74,80.4! 66,88 56,94 44,94.4! 33,94 24,90 16.4,81.4! 22,85 28,88 34,88.6! 26,84 18,79 13.6,72.6! 20,78 27,82.6 34,84! 25,79 17,73 12.6,68.6! 20,73 28,78.6 35,80! 28,76 22,72.4 17.6,68.4! 24,71 30,75 37,77!", n))


@card("Omega Psi Phi", (107, 13.7, 221, 39.7), INK, (254.7, 14), ("“Friendship is Essential to the Soul”", 71.6, 228, 135.6, 9, "#5a3672", "script"), cx=CX)
def omega_psi_phi(k):
    gn, dk, gd, p, st = "#1f7a50", "#0e1a14", "#c9a02c", "#5b2f86", "#8d9094"
    k.add(leaves(36.6, gn, dk, 174, 18, 25, 4.4, 53.4, 78), leaves(36.6, gn, dk, -174, -18, 25, 4.4, 53.4, 78))
    sword = path("M-1.7 -34 L0 38 L1.7 -34 Z", "#d5d8dc", stroke=dk, sw=.7) + rect(-6, -36.6, 12, 2.8, st, 1.2, stroke=dk, sw=.7) + rect(-1.5, -46, 3, 9.6, st, 1, stroke=dk, sw=.7) + circle(0, -47.4, 2, st, stroke=dk, sw=.7) + pen("-1.4,-44 1.4,-42.6", dk, .5) + pen("-1.4,-41.4 1.4,-40", dk, .5)
    k.add(g(sword, 53.4, 77, 1.13, rotate=46), g(sword, 53.4, 77, 1.13, rotate=-46))
    # helm in three quarter view
    k.add(blob("45,57! 46,53 45,49 45.6,46! 44,45.4 42.6,44! 43,37 47,32 53,30.8! 60,31 63.6,37 62,44! 61.4,48 62.4,52 65.6,57.6! 58,61 50,60.6 45,57!", st, stroke=dk, sw=.9), blob("42.6,44! 45,41 50,39 55.6,40.4! 54.6,45.6 51.6,49.6 47.6,51.4! 45.6,49 45.4,47 45.6,46!", "#c9ccd0", stroke=dk, sw=.7), "".join(pen(q, dk, .7) for q in ("46.2,42.6 47.8,49.6", "48.6,41.4 50,48.4", "51.2,40.8 52,46.8")), circle(56, 40.6, 1, dk), pen("48,34 53,32.8 58.6,35 60.4,41", "#e6e8ec", .9), pen("47,53.6 54,55 62,52.4", dk, .7), pen("46,56 54,58 64,55.6", dk, .5))
    sh = "M53.4 56 C58 60 66 60.4 73 57.4 C76.4 62 71.6 66 73 73 C74.6 84 70 93 53.4 100 C36.8 93 32.2 84 33.8 73 C35.2 66 30.4 62 33.8 57.4 C40.8 60.4 48.8 60 53.4 56 Z"
    k.add(path(sh, gd, stroke=dk, sw=1.2), g(path(sh, p, stroke=dk, sw=1.2), 53.4 * .38, 76.4 * .38, .62))
    k.add("".join(circle(53.4 + s * x, y, 1.35, "#f3e9d0", stroke=dk, sw=.45) for s in (1, -1) for x, y in ((3.6, 62), (10, 63.6), (16, 62), (16.4, 69), (16.6, 76), (15.4, 83), (11, 89), (4.6, 93.6))))
    k.add(star(53.4, 70.4, 2.4, "#e6c23a"), words("ΩΨΦ", 45.4, 61.4, 79.4, 5.2, "#e6c23a", "roman", weight="700"), blob("46.6,82! 50,81.4 57,81.4 61.4,82.4! 58,85.6 52,86.4 48.4,84.4!", "#e6c23a"))
    # clasped hands, and the ribbon that ties the wreath
    k.add(blob("41,104! 46,101.4 53,102.4 59,101 65,103! 64,107 59,109 54,108.6! 49,109 44,109 41,104!", st, stroke=dk, sw=.7), pen("48,103 53,106 58,104.6", dk, .6), pen("50,107.4 54,106.6", dk, .5), blob("48,111! 51,109.6 56,109.6 59,111! 58,115 58.6,119! 54,120 49,119! 49.6,115 48,111!", "#eef0f2", stroke=dk, sw=.8), pen("51.4,111 51.6,118.6", dk, .6), pen("55.6,111 55.4,118.6", dk, .6))


@card("Antarctica Service Medal", (80.7, 13.7, 219.3, 39.7), INK, lambda k: lone_star(), ("ANTARCTICA SERVICE MEDAL", 72, 227.4, 136.8, 7.2, "#c0202c", "black"), n=6, cx=CX)
def antarctica(k):
    gd, dk = "#c9a01e", "#4a3808"
    rib = "M23 27 H67.8 V55.6 L52 71 Q45.4 74 39 71 L23 55.6 Z"
    col = k.lin([(0, "#0b8f96"), (.16, "#5fc0cc"), (.4, "#bcc6e0"), (.5, "#eceff6"), (.6, "#bcc6e0"), (.84, "#5fc0cc"), (1, "#0b8f96")], 0, 0, 1, 0)
    k.add(clip(k, rib, rect(23, 26, 45, 48, INK) + rect(29.4, 26, 32.2, 48, col)), path(rib, "none", stroke=INK, sw=.7))
    k.add(path("M38.4 70.4 C38.4 76 41 78 45.4 78.2 C50 78 52.6 76 52.6 70.4", "none", stroke=dk, sw=2.6), path("M38.4 70.4 C38.4 76 41 78 45.4 78.2 C50 78 52.6 76 52.6 70.4", "none", stroke="#d9ae2a", sw=1.5), rect(43.2, 76.6, 4.6, 5, gd, .8, stroke=dk, sw=.6), circle(45.4, 100.6, 20.2, gd, stroke=dk, sw=1), circle(45.4, 100.6, 18.6, "none", stroke="#e6c552", sw=.6))
    k.add("".join(pen(p, dk, .5) for p in ("31,87 38,88 42,87.4", "49,87.4 55,88.4 60,87", "28,92.6 34,91.6 40,93", "51,93 57,91.8 63,93", "30,116 37,113.4 42,115", "48,115 54,113.6 61,116", "34,117.4 45,118.4 57,117.4")))
    # the bundled explorer standing on the ice
    k.add(blob("41,102! 45.4,103 50,102! 51.4,108 51,113 49.6,116.6! 46.4,116.6 46,110 45.4,107! 44.8,110 44.4,116.6 41.2,116.6! 39.8,113 39.6,108!", "#b38a14", stroke=dk, sw=.6), blob("41,87.6! 45.4,90 50,87.6! 54,90 54.6,96 54,102! 52.8,103.6 51.4,102.6 51,99! 50.6,102 50.6,103.6 50.4,104.4! 45.4,105.4 40.4,104.4! 40,103 40,101 39.8,99! 39.4,102.6 38,103.6 36.6,102! 36,96 37,90!", "#d9b43a", stroke=dk, sw=.6), blob("42,88.4! 41,84.4 43,81.6 45.4,81.4! 48,81.6 49.8,84.4 48.8,88.4! 47,90 44,90!", "#d9b43a", stroke=dk, sw=.6), ellipse(45.4, 85.4, 2, 2.5, "#e9cd72", stroke=dk, sw=.4))
    k.add(line(45.4, 90, 45.4, 104.6, dk, .45), pen("39.8,99 40.4,94 41.6,91", dk, .45), pen("51,99 50.4,94 49.2,91", dk, .45), line(40.2, 101.6, 50.6, 101.6, dk, .6), pen("44.4,85 44.6,85", dk, .7), pen("46.2,85 46.4,85", dk, .7), blob("40.4,116! 44.6,116 44.6,118! 39.6,118.2!", dk), blob("46.2,116! 50.4,116 51.4,118.2! 46.2,118!", dk), blob("36.6,102! 38.4,103.4 38,105.6! 36.4,105.2!", dk), blob("54,102! 52.4,103.4 52.8,105.6! 54.4,105.2!", dk))
    k.add(words("ANTARCTICA", 27.2, 38.2, 106.4, 1.9, dk, "sans"), words("SERVICE", 53, 62, 106.4, 1.9, dk, "sans"))


def teacher(cx, cy):
    """The Learn, Teach, Inspire seal round a Texas flag apple, 58 across."""
    r = "#c8223c"

    def art(k):
        ap = "M0 -13.4 C-3 -16 -7 -16.4 -9.6 -14.4 C-13 -12 -13 -5 -11.4 0 C-9.8 5 -7 9 -3.6 8.6 C-1.6 8.4 1.6 8.4 3.6 8.6 C7 9 10 5 11.4 0 C13 -5 13 -12 9.6 -14.4 C7 -16.4 3 -16 0 -13.4 Z"
        o = circle(0, 0, 28, "none", stroke=NAVY, sw=1.3) + circle(0, 0, 25.6, "none", stroke=NAVY, sw=1)
        a = clip(k, ap, rect(-14, -18, 28, 28, WHITE) + rect(-14, -18, 13.4, 28, NAVY) + rect(-.6, -3, 15, 13, r)) + path(ap, "none", stroke=NAVY, sw=1.3) + facet_star(-6.4, -4.4, 3.6, "#aab4c4", "#8a94a8", WHITE)
        o += g(a, 1, 5.4, .94) + pen("1,-8 1.6,-12 4.4,-14.6", NAVY, 1.4) + blob("-.6,-9! -1.6,-13 -5,-14.8 -9,-14.4! -8,-10.6 -5,-8.6 -.6,-9!", NAVY) + blob("-2,-10! -3.6,-12.6 -5.4,-13.2 -7.4,-13.2! -6,-11 -4,-10!", "#2f8a4a")
        o += arc_text("TEACH", 17.4, 0, 5, r, span=54, family=SANS) + arc_text("LEARN", 17.4, -87, 5, r, span=48, family=SANS) + arc_text("INSPIRE", 17.4, 87, 5, r, span=54, family=SANS)
        o += g(star(0, 0, 2.2, NAVY), -13.4, -14.4, rotate=-20) + g(star(0, 0, 2.2, NAVY), 13.4, -14.4, rotate=20) + leaves(20.6, NAVY, NAVY, 170, 134, 6, 2.1) + leaves(20.6, NAVY, NAVY, -170, -134, 6, 2.1) + path("M-2.4 19 L0 20.6 L2.4 19 V22 L0 20.6 L-2.4 22 Z M0 20.6 L-2 24.6 M0 20.6 L2 24.6", NAVY, stroke=NAVY, sw=.7)
        return g(o, cx, cy)
    return art


@card("Classroom Teachers", (80.7, 14.3, 219.3, 40.3), INK, (253.7, 14), ("TEXAS TEACHER", 110, 189.6, 138, 9.6, "#d23a3c", "hand", dict(weight="700", style="italic")), cx=CX, n=6)
def classroom_teachers(k):
    k.add(teacher(44.6, 83)(k))


@card("Retired Classroom Teachers", (80.7, 13.7, 219.3, 39.7), INK, (253.7, 14), ("RETIRED TEXAS TEACHER", 94, 206.6, 138, 9.6, "#b8303a", "hand", dict(weight="700", style="italic")), cx=CX, n=6)
def retired_teachers(k):
    k.add(teacher(43.6, 83)(k))


@card("Emergency Medical Services Personnel", (91, 12.3, 208.7, 39.7), "#06367e", (254.3, 12.7), None, cx=CX, n=6, number=NUM)
def ems(k):
    r = "#b81c24"
    k.add(path("M17 7.6 H72.8 V121.4 H292.4 V132 Q292.4 142.4 282 142.4 H17 Q7.6 142.4 7.6 133 V17 Q7.6 7.6 17 7.6 Z", r))
    k.add(g(motifs.star_of_life("#1668b0", "#f0e22a", "#f0e22a"), 14.4, 48, .69, sy=.76))
    k.add(words("EMERGENCY MEDICAL SERVICES", 78.6, 222.6, 137.4, 12, "#f0e4e4", "narrow"))


def marshals(k, red="#e0523c", ground="#d6c874", ink="#1a4f98", centre="#1a5cae", lead="FIREMEN'S"):
    """The eight-pointed badge of the state firemen's and fire marshals' association, 80 across."""
    b = ""
    for i in range(4):
        b += g(path("M-10 -20 L-26 -29 C-20 -30 -14 -29 -10 -31 C-6 -33 -2 -36 0 -40 C2 -36 6 -33 10 -31 C14 -29 20 -30 26 -29 L10 -20 Z", ground, stroke=ink, sw=1.1, join="round")
               + "".join(line(x, -23.4, round(x * 1.24, 1), -28.2, ink, .8) for x in (-18.4, -16, -13.6, 13.6, 16, 18.4)), rotate=i * 90)
    b += "".join(line(round(26.6 * math.cos(math.radians(a)), 1), round(26.6 * math.sin(math.radians(a)), 1), round(q * math.cos(math.radians(a)), 1), round(q * math.sin(math.radians(a)), 1), ink, .8) for s in (0, 180) for a, q in ((s - 14, 32), (s - 8, 34), (s, 36.4), (s + 8, 34), (s + 14, 32)))
    b += circle(0, 0, 25.4, red, stroke=ink, sw=1.3) + circle(0, 0, 17.6, centre, stroke=ink, sw=1)
    b += leaves(12.6, "#e6d23a", ink, 170, 20, 10, 2.3, berries="#e6d23a") + leaves(12.6, "#e6d23a", ink, -170, -20, 10, 2.3, berries="#e6d23a") + facet_star(0, 0, 8.6, "#c9b878", "#6a6a5a", WHITE)
    b += arc_text(f"STATE {lead} & FIRE MARSHALS' ASS'N", 19.4, 0, 4.6, ink, span=318, family=SANS) + star(0, 21.6, 2.6, ink)
    return b + text(0, -27.6, "TEXAS", 5.4, ink, "800", SANS, fit=17) + text(0, 31, "ORG. 1876", 4.6, ink, "800", SANS, fit=22)


for name in ("Fire Protection Personnel", "Volunteer Firefighter"):
    @card(name, (92.3, 12, 207, 38.7), "#064e96", (254.3, 12.3), ("CERTIFIED FIREFIGHTER", 73.4, 226.6, 137, 10.4, "#b81e2a", "narrow", dict(weight="800")), cx=CX, n=6, number=NUM)
    def certified(k):
        k.add(g(marshals(k), 48.6, 75.4, .97))


@card("Industrial Firefighters", (80, 12.3, 219, 38.3), INK, (253.7, 12.7), ("INDUSTRIAL FIREFIGHTER", 75, 224, 136.4, 7.4, "#c8202a", "black"), cx=CX, n=6)
def industrial(k):
    steel = k.lin([(0, "#e6e8ea"), (.35, "#8a8e94"), (.55, "#d4d7da"), (1, "#6a6e74")], 0, 0, 1, 1)
    gear = ""
    for i in range(12):
        for a, r in ((-9, 28.6), (-6.4, 32), (6.4, 32), (9, 28.6)):
            t = math.radians(i * 30 + a - 90)
            gear += f"{'M' if not gear else 'L'}{r * math.cos(t):.1f} {r * math.sin(t):.1f} "
    k.add(g(path(gear + "Z", steel, stroke=INK, sw=1, join="round") + circle(0, 0, 27.4, "#0c0c0e", stroke="#5a5e64", sw=.8) + arc_text("Industrial Emergency Services Board", 23, 0, 4.4, "#8a7414", span=232, family=SANS) + arc_text("Industrial Emergency Services Board", 23.2, 0, 4.4, "#d9c04a", span=232, family=SANS)
              + g(marshals(k, "#b8322c", "#d8d4c4", "#15151a", "#4a3f9a", "FIREFIGHTERS'"), 0, 1.4, .53), 45, 82))


@card("Peace Officer", (81, 10.7, 221, 36.3), "#06427e", (254.4, 12.3), ("TO PROTECT AND SERVE", 85.8, 216, 138, 9.8, "#c0202c", "narrow", dict(weight="800")), cx=CX, number=NUM)
def peace_officer(k):
    n, gr, y = "#1a4488", "#6ab04c", "#e6c92a"
    k.add(path("M76.6 58 C75 51 71 45 64.6 43 C61 42.6 59 46.6 56 46 C53 45.6 53 43.4 51 43.4 C49 43.4 49 45.6 46 46 C43 46.6 41 42.6 38 43 C26 46 22.6 60 23.6 72 C24.6 84 29 94 32.6 101 M37 107 C42 113 46 117 51 118.6 C64 113 75 96 78.8 82", "none", stroke=n, sw=4))
    k.add(pen("26,113.6 38,102 50,91 60,81 71,73", "#dbe2ea", 5), pen("25.6,113.8 30,108.6 41,99", gr, 3.4), pen("50,91 60,82 72,74", gr, 2.2))
    leaf = lambda p, v: blob(p, gr, stroke="#dbe2ea", sw=.6) + pen(v, "#dbe2ea", .7)
    k.add(leaf("52,82! 47,78 40,72 41,60! 48,64 53,71 52,82!", "52,82 47,71 42,61"), leaf("53,81! 48,76 53,68 60,64! 63,71 61,78 53,81!", "53,81 57,73 60,65"), leaf("51,87! 45,80 38,82 36,89! 42,92 48,91 51,87!", "51,87 44,86 37,89"), leaf("66,76! 61,72 63,68 68,68! 70,71 69,75 66,76!", "66,76 66,72 67,69"), leaf("65,78! 70,76 74,79 75,83! 70,84 66,82 65,78!", "65,78 70,80 74,82"))
    k.add(blob("70,74! 69,67 73,61.6 80.4,61! 81,56.6 84.6,54.4 88,56.6! 92,57.4 94,61 92.8,64! 95.4,68 93,74.4 88,78! 82,81.4 74,80.6 70,74!", y, stroke="#b89a14", sw=.5), "".join(pen(p, "#fdf6c4", .8) for p in ("80.4,61 79.6,66 76,71 70.6,74", "80.4,61 84,65.6 89,66 92.8,64", "84.6,57.6 83.6,61 86,63 90,62", "87,57 88.6,59.6 87.4,61", "79.4,67 84,71.4 90,71 93.4,69", "76,71 80,76 86,77.6")))
    k.add(arc_text("PEACE", 53, 0, 5.8, n, span=27, family=SANS, cx=49.6, cy=116), arc_text("OFFICER", 47, 180, 5.8, n, span=37, family=SANS, inside=True, cx=50.6, cy=49))


@card("Peace Officer Purple Heart", (79.3, 13.7, 218.4, 39.7), INK, (256, 14.7), ("Peace Officer Purple Heart", 80.4, 220.6, 137.4, 9.4, "#5a4a80", "roman", dict(style="italic")), cx=CX, n=6)
def peace_purple_heart(k):
    p, gd, dk = "#5f3f92", "#d6a62c", "#3a2c10"
    rib = "M16.6 26.6 H64 V54 L49.6 71.4 H31 L16.6 54 Z"
    k.add(clip(k, rib, rect(16, 26, 49, 47, p) + rect(32.4, 26, 15.6, 47, "#eef0f8")), path(rib, "none", stroke=dk, sw=.7))
    k.add(blob("31,71! 33,77 37,79.6 40.3,79.6! 44,79.6 48,77 49.6,71! 47,74.6 44,75.6 40.3,75.6! 36,75.6 33,74.6!", gd, stroke=dk, sw=.7), ellipse(40.3, 78, 3.4, 4, gd, stroke=dk, sw=.7))
    ht = "M40.3 84 C34 79.6 24 79.6 19 86 C13 95 16 107 24 116 C29 122 35 126 40.3 129.4 C46 126 52 122 57 116 C65 107 68 95 62 86 C57 79.6 47 79.6 40.3 84 Z"
    k.add(path(ht, gd, stroke=dk, sw=1), g(path(ht, p, stroke=dk, sw=.8), 40.3 * .13, 104.6 * .13, .87), circle(40.3, 103.6, 16.6, gd, stroke=dk, sw=.8), circle(40.3, 103.6, 12, p, stroke=dk, sw=.7), state(29.6, 93.6, 21.6, gd, stroke=dk, sw=2), arc_text("TEXAS", 13, 0, 4.2, dk, span=58, family=SANS, cx=40.3, cy=103.6), arc_text("PEACE OFFICER", 13, 180, 4, dk, span=146, family=SANS, inside=True, cx=40.3, cy=103.6))


@card("Professional Fire Fighter", (92.3, 12, 207, 38.7), "#065a96", (254.3, 12.3), ("Professional Fire Fighter", 78.8, 223, 136.6, 9.8, "#0d4c8c", "roman", dict(weight="700")), cx=CX, n=6, number=NUM)
def iaff(k):
    r, b = "#c81e4c", "#1a4f92"
    arm = "M-7.4 -15 C-10 -18.6 -14 -20.6 -19 -22 C-12 -24 -6 -29.4 0 -30 C6 -29.4 12 -24 19 -22 C14 -20.6 10 -18.6 7.4 -15 C3 -17.4 -3 -17.4 -7.4 -15 Z"
    o = "".join(g(path(arm, r, stroke=b, sw=1.1, join="round"), rotate=a) for a in (0, 90, 180, 270)) + circle(0, 0, 16.6, "#e6ebf2", stroke=b, sw=1.2) + circle(0, 0, 11.4, r, stroke=b, sw=1.2)
    o += words("F", -5.6, 6, 7.4, 15, b, "slab") + words("A", -5.4, 5.4, -18.4, 9.4, b, "slab") + words("I", -24.6, -18.8, 7, 14, b, "slab") + words("F", 18.4, 26.4, 7, 14, b, "slab") + arc_text("ORGANIZED", 12.7, 0, 3, b, span=98, family=SANS)
    k.add(g(o + words("28", -1.9, 1.9, 15.2, 2.2, b, "black") + g(words("FEB", -3, 3, 1, 2.2, b, "black"), -13.6, 0, rotate=90) + g(words("1918", -3.6, 3.6, 1, 2.2, b, "black"), 14, 0, rotate=-90) + words("AFL-CIO", -10, 10, 22.4, 3.8, b, "slab") + words("CLC", -5.4, 5.4, 27.2, 3.6, b, "slab"), 38, 76.4))


@card("Retired Firefighter License Plate", (80.7, 14, 219.7, 39.7), INK, (253.7, 14.7), ("RETIRED FIREFIGHTER", 72.6, 226, 136.8, 7.6, "#b01f2c", "black"), cx=CX, n=6, number=NUM)
def retired_firefighter(k):
    r, gd, kk = "#b3202c", "#c9b050", "#141214"
    arm = "M-10 -13 L-23.6 -30 C-10 -33 10 -33 23.6 -30 L10 -13 Z"
    o = "".join(g(path(arm, r, stroke=kk, sw=1.4, join="round") + "".join(line(x, -20 - abs(x) * .1, round(x * 1.5, 1), -29, kk, .9) for x in (-12, -9, -6, 6, 9, 12)), rotate=a) for a in (0, 90, 180, 270))
    for s in (0, 180):
        o += g(path("M-20 -17.6 C-10 -26.4 10 -26.4 20 -17.6 L15.6 -11.6 C8 -18.6 -8 -18.6 -15.6 -11.6 Z", gd, stroke=kk, sw=1.2), rotate=s)
    o += arc_text("RETIRED", 19.2, 0, 4.4, kk, span=66, family=SANS) + arc_text("FIREFIGHTER", 19.2, 180, 4, kk, span=86, family=SANS, inside=True)
    o += circle(0, 0, 14.6, gd, stroke=kk, sw=1.2) + clip(k, "M-12 0 A12 12 0 1 1 12 0 A12 12 0 1 1 -12 0 Z", rect(-13, -13, 26, 26, "#e6eaf2") + rect(-13, -13, 26, 13, "#2a2f86") + rect(-13, 0, 13, 13, "#c0202c")) + circle(0, 0, 12, "none", stroke=kk, sw=1) + facet_star(0, 0, 9, "#a08a3a", "#4a3f14", "#e6d88a")
    k.add(g(o + words("T", -26.4, -19, 5, 10, kk, "black") + words("X", 18.6, 27, 5, 10, kk, "black"), 47.4, 83.6))


@card("Retired Peace Officers", (80.7, 13.7, 219.3, 39.7), INK, (253.7, 14), ("RETIRED PEACE OFFICER", 76, 224, 137.6, 7.6, "#b01f2c", "black"))
def retired_peace(k):
    gy, kk, w = "#a69c9e", "#151314", "#e2e6ea"
    o = circle(0, 0, 30.6, gy, stroke=kk, sw=1.6) + circle(0, 0, 20.4, w, stroke=kk, sw=1.6) + facet_star(0, 0, 21.4, "#77696c", kk, "#c4babc") + star(0, 0, 21.4, "none", .4, stroke=kk, sw=1.2)
    o += path("M-30 -4.4 L-20 -3.6 V4.6 L-30 5.4 L-26 .4 Z M30 -4.4 L20 -3.6 V4.6 L30 5.4 L26 .4 Z", w, stroke=kk, sw=1, join="round") + rect(-21, -5.6, 42, 11, w, stroke=kk, sw=1.3) + text(0, 3, "RETIRED", 7.6, kk, "700", SANS, fit=29)
    k.add(g(o + arc_text("TEXAS", 22.6, 0, 6, kk, span=62, family=SANS) + arc_text("PEACE OFFICER", 22.6, 180, 5.8, kk, span=132, family=SANS, inside=True), 46.4, 83.4))


@card("Star of Texas", (80.7, 13.7, 221, 39.7), INK, None, ("STAR OF TEXAS", 104.8, 195, 136.6, 9.2, "#0c0c0e", "sans", dict(weight="700")), cx=CX, n=6)
def star_of_texas(k):
    kk = "#15141a"
    o = circle(0, 0, 31.4, "none", stroke=kk, sw=1.1) + circle(0, 0, 29.8, "none", stroke=kk, sw=.6) + circle(0, 0, 21, "none", stroke=kk, sw=.7)
    o += "".join(g(rect(-.8, -18.6, 1.6, 9, kk if i % 2 else "#e6e6b0", stroke=None if i % 2 else "#6a6a4a", sw=None if i % 2 else .3), rotate=i * 12) for i in range(30))
    o += g(clip(k, SHAPE, rect(-2, -2, 104, 98, "#e6ebf0") + rect(-2, -2, 54, 98, "#232a5c") + rect(52, 47, 50, 48, "#bf2a3c")) + path(SHAPE, "none", stroke=kk, sw=1.6), -19.4, -18.6, .39)
    o += facet_star(0, 1, 13.4, kk, kk, "#ece9b4")
    o += arc_text("THE STATE OF TEXAS", 23, 0, 6.6, kk, span=188, family="Georgia,serif", weight="400") + arc_text("STAR OF TEXAS AWARD", 23, 180, 4.6, kk, span=122, family="Georgia,serif", weight="700", inside=True) + star(-24.4, 7, 2, kk) + star(24.4, 7, 2, kk)
    k.add(g(o, 40.4, 75.6))


@card("Texas Constable", (91, 12.3, 208.7, 39), "#064e96", None, ("TEXAS CONSTABLE", 40.6, 259, 58.6, 14, "#b01f2c", "sans", dict(weight="600")), cx=150.7, n=8, number=NUM, y=65)
def constable(k):
    k.add(rect(236, 21, 49.6, 20.6, "#0a5a9c"))


@card("Amateur Radio Operator", (91, 11.7, 208.7, 38.7), INK, (254.7, 12.7), ("RADIO OPERATOR", 67, 231, 58.6, 14, "#b01f2c", "sans", dict(weight="600")), cx=150.7, n=8, y=65)
def radio_operator(k):
    pass


