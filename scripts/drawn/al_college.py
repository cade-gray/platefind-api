"""Alabama collegiate plates (Alabama Department of Revenue plate gallery,
category Collegiate), Dec 2026. The frame helpers come from al.py. School marks are
never traced: each mascot below is this file's own drawing of the animal, in the
school's colours and in the place and size of the real mark."""

from kit import (BLOCK, CONDENSED, OLDSERIF, SANS, SCRIPT, SERIF, SLAB, circle, ellipse, g, line,
                 path, poly, rect, star, text)


# ------------------------------------------------------------------ curves
def sm(pts, close=True, k=.36):
    """A smooth cubic path through hand-placed points: "x,y x,y! x,y".
    A point marked ! is a sharp corner."""
    p = [(float(a.strip("!").split(",")[0]), float(a.strip("!").split(",")[1]), a.endswith("!"))
         for a in pts.split()] if isinstance(pts, str) else pts
    n = len(p)

    def tan(i):
        if p[i][2] or (not close and i in (0, n - 1)):
            return None
        a, b = p[(i - 1) % n], p[(i + 1) % n]
        dx, dy = b[0] - a[0], b[1] - a[1]
        m = (dx * dx + dy * dy) ** .5 or 1
        return dx / m, dy / m

    d = f"M{p[0][0]:g} {p[0][1]:g}"
    for i in range(n if close else n - 1):
        a, b = p[i], p[(i + 1) % n]
        seg = ((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) ** .5
        ta, tb = tan(i), tan((i + 1) % n)
        u = ((b[0] - a[0]) / (seg or 1), (b[1] - a[1]) / (seg or 1))
        ta, tb = ta or u, tb or u
        d += (f"C{a[0] + ta[0] * seg * k:.1f} {a[1] + ta[1] * seg * k:.1f} "
              f"{b[0] - tb[0] * seg * k:.1f} {b[1] - tb[1] * seg * k:.1f} {b[0]:g} {b[1]:g}")
    return d + ("Z" if close else "")


def blob(pts, fill, **kw):
    return path(sm(pts), fill, **kw)


def stroke(pts, c, sw, **kw):
    return path(sm(pts, close=False), "none", stroke=c, sw=sw, cap="round", join="round", **kw)


def sym(half, cx=50):
    """Mirror a half outline (given from the top centre round to the bottom centre) into a whole one."""
    p = [(float(a.strip("!").split(",")[0]), float(a.strip("!").split(",")[1]), a.endswith("!")) for a in half.split()]
    back = [(2 * cx - x, y, c) for x, y, c in reversed(p) if abs(x - cx) > .01]
    return p + back


def both(body, cx=50):
    """A piece and its mirror image about x = cx."""
    return body + f'<g transform="translate({2 * cx} 0) scale(-1 1)">{body}</g>'


# ------------------------------------------------------------------ mascots
def gator():
    """Alligator head in profile, facing right, over an oval. 108x68."""
    green, dark, blue, orange = "#1c5a2c", "#0f3a1c", "#1d3c82", "#e4502c"
    out = ellipse(52, 36, 52, 32, blue) + ellipse(52, 36, 50.4, 30.4, orange) + ellipse(52, 36, 45, 25.6, blue)
    head = ("8,34 11,24 17,16 24,8 32,5 39,8 44,14 54,17 66,16 78,13 86,8 94,6 101,9 104,16 102,22 95,25 84,25 "
            "74,28 64,28 54,33 44,34 34,37 30,42! 40,46 52,47 66,46 82,46 97,44 101,47 98,53 86,57 70,57 56,60 "
            "40,62 25,59 14,50 9,42")
    out += path("M30 42 C40 34 60 30 84 24 L98 24 L97 45 L52 48 Z", "#6d1420")
    out += blob("34,42 46,39 60,39 74,41 80,45 60,48 42,47", orange)
    for x, y, h in ((40, 35.5, 5), (48, 33.5, 5.5), (56, 31.5, 6), (64.5, 28, 7), (73, 27.5, 7), (82, 25, 8), (90, 24.6, 8.5), (97, 23.6, 7)):
        out += path(f"M{x - 2.8} {y - 1.5} Q{x - 1.6} {y + h * .5} {x + .6} {y + h} Q{x + 2.6} {y + h * .4} {x + 2.8} {y - 1.8} Z", "#ffffff")
    for x, y, h in ((38, 46.5, 5), (46, 48, 5.5), (54, 48.5, 6), (62, 47.5, 6.5), (71, 47.5, 6), (80, 47.5, 6.5), (89, 46.6, 6.5), (96, 46, 6)):
        out += path(f"M{x - 2.7} {y + 1} Q{x - 1.8} {y - h * .4} {x} {y - h} Q{x + 2} {y - h * .4} {x + 2.7} {y + 1} Z", "#ffffff")
    out += path(sm(head), green, stroke=dark, sw=2, join="round")
    # brow, eye, nostril, jaw muscle and scutes
    out += blob("22,17 28,12 36,13 43,19 36,17.5 28,18", dark)
    out += path("M27 19.5 Q32 16.4 40 21.5 Q34 26 28.5 23.6 Z", "#ffffff") + circle(34, 21.4, 2.1, "#10203a")
    out += stroke("24,24 30,28 40,27", dark, 1.4)
    out += ellipse(96, 12.6, 3.2, 1.7, dark, rotate=-14)
    out += stroke("20,40 24,50 36,55 52,54", dark, 1.4) + stroke("54,22 66,21 80,19", dark, 1.2)
    out += stroke("22,30 20,38 24,44", dark, 1.2)
    for x, y in ((14, 30), (12.8, 37), (16, 23.5)):
        out += circle(x, y, 1.3, dark)
    return out


def lion_front(c="#1c2670", w="#ffffff"):
    """Lion's face and mane, straight on. 100x114."""
    out = path(sm(sym("50,7! 42,1 29,1 19,7 11,11 6,19 8,30 3,42 0,58! 5,55 5,68 9,82! 14,78 18,91 25,101! 28,96 38,107 50,114!")), c)
    out += path(sm(sym("50,26 38,25 28,30 23,39 22,49 25,57 30,63 33,72 38,82 45,88 50,89")), w)
    side = blob("12,25 11,18 17,15 23,17 18,20 15,27", w)                         # inner ear
    side += blob("29,9! 38,10 46,20! 38,16", w)                                   # crown lock
    side += blob("20,30! 11,42 10,58! 15,44", w)
    side += blob("19,58! 14,66 17,80! 19,70", w)
    side += blob("26,70! 25,82 34,96 42,104! 35,90 30,80", w)
    side += path("M29 43 Q36 38 45 47 Q38 50 32 47.6 Z", c)                       # eye
    side += stroke("27,38 34,36 43,41", c, 2.6)
    side += path("M44 47 Q43 57 41 63 L45 62 Q46 54 46 48 Z", c)                  # bridge of the nose
    side += stroke("50,73 47,78 41,79 36,75", c, 2.4)
    for y0, y1 in ((69, 67), (72, 72), (75, 77)):
        side += stroke(f"38,{y0} 33,{(y0 + y1) / 2 - .5} 30,{y1 - .3}", c, 1.3)
    out += both(side)
    out += path("M39.5 62 Q50 58.5 60.5 62 Q58 69 51.6 72 L51.6 76 L48.4 76 L48.4 72 Q42 69 39.5 62 Z", c)
    out += path("M43 83 Q50 80 57 83 Q50 87.4 43 83 Z", c)
    return out


def tiger_profile(c="#642012", w="#f6f3ee"):
    """Tiger's head in profile, facing left, jaws a little open. 100x92."""
    head = ("4,38 9,30 18,22 30,15 44,10 55,9 58,1! 68,3 76,11 79,18 89,24 96,37 96,52! 91,56 90,70! 83,72 78,86! 70,80 62,84! "
            "57,75 49,68 41,68 32,71 22,72 14,69 13,64 17,61 27,59 33,53! 20,55 9,52 4,46")
    out = path(sm(head), c, stroke=w, sw=8, join="round") + path(sm(head), w, stroke=c, sw=4.4, join="round")
    out += path("M8 51 Q22 55 34 53 Q28 60 15 63 Q12 57 8 51 Z", c)                                # mouth
    out += path("M12 53.6 L14.6 60 L17.4 54.4 Z", w) + path("M17 62.6 L18.6 56.6 L21.6 61.4 Z", w)
    out += path("M3 38 Q8 32 13 34 Q14 40 9 43 Q4 43 3 38 Z", c)                                   # nose
    out += path("M27 30 Q36 25 45 29 Q40 36 31 35 Z", c) + circle(35, 31, 2, w)                    # eye
    out += path("M22 26 Q34 17 50 24 L46 26.6 Q34 22.6 24 29 Z", c)
    out += path("M61 8 Q69 8 72 17 Q66 20 61 17 Z", c)                                             # ear
    for d in ("M36 13 Q42 18 53 16 Q46 12 42 11 Z", "M50 40 Q60 34 62 22 Q69 32 60 44 Q55 47 50 40 Z",
              "M54 55 Q68 48 73 26 Q83 40 72 56 Q62 64 54 55 Z", "M60 71 Q78 64 86 36 Q93 52 82 68 Q72 78 60 71 Z",
              "M40 44 Q46 43 49 38 Q50 46 44 49 Z"):
        out += path(d, c)
    for y0, y1 in ((45, 43), (48.5, 49)):
        out += stroke(f"14,{y0} 23,{y0 - 1.5} 34,{y1}", c, 1.4)
    out += stroke("33,53 40,56 45,62", c, 2)
    return out


def jaguar(c="#c8202c", w="#fbeeea"):
    """Spotted jaguar walking to the right, head low. 116x82."""
    far = blob("64,42 78,44 79,56 76,67 81,73 81,77 68,77 66,71 68,59", w, stroke=c, sw=2.4)
    far += blob("34,40 47,42 48,53 44,61 47,69 54,72 54,76 41,76 37,68 38,56", w, stroke=c, sw=2.4)
    tail = path("M15 25 C3 33 6 48 1 54 C-2 57 -6 55 -7 51 L-11 53 C-9 61 -1 63 4 58 C10 51 8 38 18 31 Z", w, stroke=c, sw=2.2, join="round")
    near = ("11,25 18,18 30,15 44,17 56,16 66,11 75,10 82,13! 82,7 88,6 92,12 100,15 106,21 112,27 113,33 109,37 109,42 102,45 "
            "93,44 88,49 92,59 98,68 107,73 108,78! 94,79 85,71 78,60 70,52 58,48 45,48 36,46 34,55 30,62 31,71 37,75 37,79! 21,79 "
            "19,69 20,60 14,51 10,40 9,32")
    out = far + tail + path(sm(near), w, stroke=c, sw=2.6, join="round")
    ros = ((18, 27, 3.6), (27, 22, 3.6), (37, 22, 3.8), (47.5, 23, 3.8), (58, 22, 3.8), (68, 18, 3.6), (22, 37, 3.6), (32, 32, 3.8),
           (43, 33, 4), (54, 33, 4), (65, 30, 4), (76, 24, 3.6), (75, 36, 3.6), (38, 41, 3), (50, 42.6, 2.8), (62, 41, 3.4), (20, 47, 3),
           (29, 43.6, 3), (84, 34, 3), (81, 46, 3), (74, 47, 2.6), (84, 56, 2.6), (89, 64, 2.2), (26, 54, 2.6))
    for i, (x, y, r) in enumerate(ros):
        out += g(path(f"M{-r} 0 A{r} {r * .8:.1f} 0 0 1 {r * .5:.1f} {-r * .7:.1f} M{r} {r * .1:.1f} A{r} {r * .8:.1f} 0 0 1 {-r * .5:.1f} {r * .75:.1f}",
                      "none", stroke=c, sw=1.9, cap="round"), x, y, rotate=i * 67 % 360)
        out += circle(x, y, .9, c)
    for x, y in ((25, 62), (24, 69), (29, 72), (93, 67), (99, 72), (73, 58), (72, 66), (42, 58), (42, 67), (89, 17), (95, 18), (86, 25),
                 (92, 38), (86, 41)):
        out += circle(x, y, 1.2, c)
    # face: ear, slanted eye, nose pad, open mouth with a fang
    out += path("M83.6 12 Q83.6 8.4 87.4 8.4 L89.4 13 Z", c)
    out += path("M95 22.6 Q100 19 105 24.4 Q100 27.4 95 22.6 Z", c) + stroke("93,19 99,17.4 105,20.6", c, 1.4)
    out += path("M107.6 26 Q112.6 25.4 113.6 30.6 Q109.6 33 106.8 29.8 Z", c)
    out += path("M97 35 Q104 37 110.4 35 Q110.6 41 104 42.4 Q98 41.4 97 35 Z", c) + path("M105 36.4 L106.6 40.4 L108 36 Z", w)
    out += stroke("108,31 105.4,34.6 98,34.6", c, 1.3) + stroke("98,29 103,30.4", c, .9) + stroke("97,31.6 102,32.4", c, .9)
    for x, y in ((25, 76.4), (30, 76.4), (99, 75.6), (103, 75.6), (45, 73.6), (49.6, 73.6), (72, 74.4), (76.4, 74.4)):
        out += line(x, y, x + .4, y + 1.8, c, 1)
    out += stroke("5,37 11,40", c, 1.8) + stroke("4,45 9.4,47", c, 1.8) + stroke("0,54 4,58", c, 1.8)
    return out


def lion_oval(c="#2a1a5e", w="#ffffff"):
    """Roaring lion in profile, facing right, inside an oval ring. 100x72."""
    out = ellipse(50, 36, 50, 35.6, c) + ellipse(50, 36, 47.4, 33, w) + ellipse(50, 36, 44.8, 30.4, c)
    # mane locks sweeping back from the brow
    for lock in ("55,12! 44,8 28,12 14,25! 28,18 42,16 52,19", "49,22! 38,19 21,27 11,42! 24,33 36,28 47,30",
                 "46,33! 36,33 24,42 19,54! 30,46 38,42 46,42", "47,45! 38,46 32,54 33,62! 38,56 43,53 49,53"):
        out += blob(lock, w)
    face = ("55,14 60,9! 65,14 71,17 77,22 83,25 89,29 89,33 86,35 87,40! 81,38 74,39 69,43 70,48 75,51 81,50! 81,55 77,60 69,60 "
            "62,57 58,61 52,65! 50,56 48,46 48,32 50,21")
    out += path(sm(face), w)
    out += path("M57.6 15 L60.4 12.4 L63 16.4 Q60 18.6 57.6 15 Z", c)
    out += path("M69 25 Q74 23.4 79 28.6 Q73.4 29.6 69 25 Z", c) + stroke("66,21.6 73,22 79,25.4", c, 1.4)
    out += path("M84.6 28.4 Q88.6 28.4 89.4 32 Q86 33 84 31 Z", c)
    out += path("M80 38 L82.4 44.4 L85 38.8 Z", w) + path("M75 51.4 L77.4 45.6 L79.6 51 Z", w)
    out += stroke("62,32 60,40 63,48 62,54", c, 1.8) + stroke("71,35 77,35.6 83,34.4", c, 1.2)
    out += stroke("55,24 53,34 55,44", c, 1.3)
    return out


def falcon(c="#2a1550"):
    """Falcon perched, seen from behind its shoulder, looking right. 44x56, claws on y=50."""
    out = blob("20,1 25,1.4 28.6,4.4 32.4,7 32.4,11! 29.4,9.8 27.6,12.6 31.6,18 34.4,27 37,37 42.6,49! 39.6,47.6 41.6,55! 37.6,51.6 36.4,55! "
               "32,48 28,43 22,44.6 14,41 8,33 6.4,24 9,16.4 14.4,11.6 15.4,5", c)
    out += path("M17 40 L16 48 L13 50.6 L21 50.6 L20 47 L21 42 Z", c) + path("M23 41 L23 48 L20.6 50.6 L28 50.6 L26 47 L27 42 Z", c)
    return out


def horse(blue="#2a63b0", ink="#10131c", w="#ffffff", shade="#c3c9d2"):
    """White horse's head facing right with a flowing blue mane. 100x104."""
    out = blob("62,12 52,3! 51,9 38,6 24,10 12,21! 22,22 10,32 3,46! 15,42 8,54 7,66! 19,60 16,74! 30,68 46,60 58,40", blue, stroke=ink, sw=3)
    for m in ("50,12 34,14 22,20", "48,21 32,25 16,38", "42,32 28,38 14,54", "36,44 26,52 20,64"):
        out += stroke(m, ink, 1.8)
    out += blob("70,14 76,3! 79,12 76,20", w, stroke=ink, sw=2.6)
    neck = ("60,15 63,2! 69,11 75,19 79,30 82,42 87,54 92,65 91,74 86,78 80,80 77,85 70,85 65,80 60,73 54,68 49,64 47,72 51,86 58,103! "
            "16,103! 17,86 22,66 30,46 42,28 52,19")
    out += path(sm(neck), w, stroke=ink, sw=3, join="round")
    out += blob("48,65! 46,73 49,87 55,101! 42,101 38,86 40,70", shade) + blob("56,56! 62,66 68,76 74,80! 64,78 58,71 52,66", shade)
    out += blob("61,13 68,11 75,20 79,33 80,42! 74,34 69,31! 69,26 62,24", blue, stroke=ink, sw=2)
    out += path("M61 13 L62.6 6 L66 12 Z", shade)
    out += path("M65 38 Q70 35 76.4 43 Q70 46 66.6 42.6 Z", ink) + circle(71.4, 41, 1.1, w) + stroke("63,34 70,33 77,40", ink, 2)
    out += path("M84 64 Q89.4 64.4 88.6 70 Q84 70.4 84 64 Z", ink) + stroke("74,79 81,77 88,75", ink, 1.8)
    out += stroke("50,46 48,56 54,64 62,64", ink, 1.7) + stroke("76,50 80,60 82,66", ink, 1.2)
    return out


def tiger_prowl(o="#d98a34", ink="#1a120c", w="#f7efe0"):
    """Tiger bounding toward the viewer. 80x84."""
    kw = dict(stroke=ink, sw=2, join="round")
    out = stroke("16,30 8,20 12,8 22,0", ink, 7.4) + stroke("16,30 8,20 12,8 22,0", o, 4.2)
    out += line(8.4, 13, 12, 15.4, ink, 1.6) + line(13, 5, 16, 8, ink, 1.6) + line(7, 21, 11, 20, ink, 1.6)
    out += path(sm("10,38 18,42 20,50 16,58 9,61 1,60 2,54 8,50"), o, **kw)
    out += path(sm("8,38 14,26 28,19 44,18 56,28 56,46 44,56 26,56 13,50"), o, **kw)
    for d in ("16,28 20,36 19,46", "23,23 27,32 25,42", "11,37 14,43", "30,48 28,54"):
        out += stroke(d, ink, 2)
    out += path(sm("26,42 40,44 42,58 43,66 49,71 49,77 34,78 30,71 28,58"), o, **kw)
    out += path(sm("50,40 62,40 66,54 73,64 80,70 79,77 66,78 61,69 53,58"), o, **kw)
    for d in ("28,54 34,56", "30,61 36,62", "31,67 37,67", "65,52 59,54", "69,59 63,62", "73,66 67,68"):
        out += stroke(d, ink, 1.8)
    for x in (38, 42, 46, 69, 73, 77):
        out += line(x, 74, x, 77, ink, 1.1)
    hx = 48
    out += both(path(sm("35,22 31,15 34,9 41,10 44,16"), o, **kw) + path("M35.6 18 Q34 13 38.6 12.6 L41 16 Z", ink), hx)
    out += path(sm(sym("48,12 40,14 33,20 30,29 32,39 37,46 43,51 48,52", hx)), o, **kw)
    s = blob("48,33 42,33 37,38 38,44 43,45 48,42", w) + blob("37,25 42,23 45,27 40,28", w)
    s += path("M37 28 Q41 25.4 45.4 30 Q40.6 32 37 28 Z", ink) + circle(41, 28.4, .9, "#f2d64a")
    s += stroke("31,30 35,32", ink, 1.7) + stroke("32,36 36,37", ink, 1.7) + stroke("38,17 41,21", ink, 1.8) + stroke("45,14 46,20", ink, 1.8)
    out += both(s, hx)
    out += path(sm("42,43 48,41 54,43 53,50 48,52 43,50"), "#8c1a1c", stroke=ink, sw=1.2)
    out += path("M43.4 43 L45 47 L46.4 42.6 Z M52.6 43 L51 47 L49.6 42.6 Z M45 51 L46 48 L47 51 Z M51 51 L50 48 L49 51 Z", "#ffffff")
    out += path("M44.6 34.4 L51.4 34.4 L48 38.6 Z", ink) + stroke("43,42.6 48,38.6 53,42.6", ink, 1.2)
    return out


def tiger_face(c="#3a1a78", o="#f0a81e", w="#ffffff"):
    """Roaring tiger's face, straight on. 100x102."""
    out = path(sm(sym("50,2 37,2 26,7 15,9! 6,21! 9,25 3,38 1,52 5,66 11,75! 14,76 22,88! 28,88 38,98 50,101")), c)
    out += path(sm(sym("50,8 39,8 29,12 20,20 13,30 8,42 8,55 13,67 20,77 29,83 38,92 50,95")), o)
    s = path("M12.6 21 L17.4 13.6 L24.6 13 Q18 17.4 15.6 23.6 Z", o)
    s += blob("26,32! 33,25 41,27 46,36! 37,31", w) + blob("9,44! 18,50 25,58 24,70! 15,64 10,56", w)
    s += blob("50,56 42,51 33,54 25,62! 30,69 40,69 50,65", w)
    # stripes run in from the edge of the face
    for d in ("50,8 47.4,8 45.8,18 50,28", "40,8! 37,17 43.6,28! 43.4,16", "29,11! 28,20 35.4,25! 35,17",
              "14,27! 20,29 25,37! 17,35", "8,38! 17,40 25,47! 15,47", "7,54! 17,55 23,64! 13,62", "13,68! 21,69 27,79! 18,77",
              "30,84! 36,82 40,88! 37,92"):
        s += blob(d, c)
    s += path("M23 33 Q34 31 47 44.4 Q37 48 29.6 43 Q26 38 23 33 Z", c)                           # eye socket
    s += path("M29.6 37.4 Q36 36 42 42.6 Q34.6 44.6 29.6 37.4 Z", w) + circle(36.4, 40.2, 2, c)
    s += stroke("44.6,43 43,49 38,52 30,53", c, 1.8)
    for y0, y1 in ((59.4, 57.6), (62.6, 62.4)):
        s += stroke(f"40,{y0} 34,{(y0 + y1) / 2 - .4} 28.6,{y1}", c, 1.1)
    out += both(s)
    out += path(sm("41,49.6 50,47.4 59,49.6 56.6,55.4 50,59.4 43.4,55.4"), o, stroke=c, sw=2.2)
    out += path(sm(sym("50,64.4 42,66.6 33,67 29.6,75 33,86 41,91 50,92")), c) + line(50, 59, 50, 66, c, 2.4)
    out += path(sm(sym("50,75 43,76 41,82 44,87.4 50,88")), w)
    out += both(path("M35.4 68.6 L41 67.4 L38.6 77.4 Z", w) + path("M36.4 87.4 L38 79.6 L41.4 89.4 Z", w) +
                path("M43.4 67.6 L46 67.2 L44.8 70.4 Z M46.8 67 L49.4 66.8 L48.2 70 Z", w))
    return out


def bear_face(c="#1c2a68", edge="#5d8299", w="#ffffff", eye="#e8c531"):
    """Bear's face, straight on, one side splashed with white fur. 100x104."""
    head = sm(sym("50,5 39,6 30,10 21,6 11,9 7,18 10,28 5,40 4,54 8,66! 11,64 15,75! 19,73 23,85 31,94 41,99 50,100"))
    out = path(head, edge, stroke=edge, sw=8, join="round") + path(head, c)
    out += blob("12,20 15,12 23,11 26,14! 19,15", w)
    out += blob("52,12! 57,18 63,14! 66,20 72,12 82,10 90,16 90,25 85,28! 94,36! 88,37 95,49! 88,48 91,60! 84,57 82,67 74,76! 79,62 77,50 71,42 "
                "63,40 55,43 51,38", w)
    out += blob("78,17 84,15 87,20 82,24", c)
    out += path(sm(sym("50,55 41,57 35,66 33,77 36,87 42,92 50,93")), w)
    out += path("M39 78 Q50 73 61 78 Q60 87 51.4 89.4 L51.4 93 L48.6 93 L48.6 89.4 Q40 87 39 78 Z", c) + path("M45 79.4 Q50 77.6 55 79.4 Q50 81.4 45 79.4 Z", w)
    out += stroke("41,94.6 50,92.6 59,94.6", c, 2)
    out += blob("57,49 65,43 74,45 76,52 68,58 60,55", c)
    out += path("M29 47.4 Q38 47 43 54.6 Q34 57 29 47.4 Z", eye) + circle(36.4, 51.4, 2.3, "#0f1636")
    out += path("M71 47.4 Q62 47 57 54.6 Q66 57 71 47.4 Z", eye) + circle(63.6, 51.4, 2.3, "#0f1636")
    out += stroke("27,42 35,42 43,49", w, 1.6) + stroke("73,43.6 65,43 58,49.4", c, 2.6)
    return out


def hawk_eyes(ink="#111111", o="#e8582a", w="#ffffff"):
    """A hawk's glare: two hooded eyes and a hooked beak. 100x74."""
    half = blob("48,18! 43,9 40,1! 38,14 30,7 17,2! 23,8 11,6 0,13! 6,20 12,31! 24,31 36,30 45,36", ink)
    half += path("M9.6 14 Q22 10.6 36.4 24.6 Q21 29.4 13.4 23 Q11 18 9.6 14 Z", w)
    half += circle(25.4, 20.2, 4.2, ink) + circle(26.6, 18.8, 1.1, w) + stroke("10,12.6 23,10.6 38,23", ink, 2.4)
    half += blob("44,32! 36,40 22,43! 31,46 36,56 44,66 50,74! 50,50", ink)
    half += blob("41,40! 36,43 31,44! 36,46 41,46", o) + blob("36,49! 41,53 46,64! 40,59", o)
    out = both(half)
    out += path(sm(sym("50,20 44,22 42,32 43,44 46,56 50,69!")), ink)
    out += path(sm(sym("50,24 46.4,26 45.4,34 46.6,46 48.6,57 50,63!")), w)
    out += path("M45.4 37 Q45 26 50 23.6 Q55 26 54.6 37 Q50 33.6 45.4 37 Z", o)
    out += path("M47 41 L47.8 46 L48.6 41.4 Z M53 41 L52.2 46 L51.4 41.4 Z", ink)
    return out


def bulldog_stand(grey="#8b9097", dark="#4c5158", ink="#15171a", w="#ffffff"):
    """Bulldog standing square, chest out, facing right. 94x100."""
    kw = dict(stroke=ink, sw=2.6, join="round")
    out = path(sm("22,62 35,64 33,75 33,88 39,94 39,99! 23,99 24,88 21,76"), dark, **kw)
    out += path(sm("68,58 82,56 83,72 80,86 84,92 90,95 90,99! 72,99 72,88 69,74"), grey, **kw)
    body = ("50,17 57,7 66,3 76,5 83,10 88,16 92,23 92,32 88,38 83,42 84,52 82,63 74,71 62,74 50,72 38,68 28,66 23,74 18,82 17,90 "
            "20,95 20,99! 2,99 4,89 8,80 8,68 11,56 18,48 28,45 38,40 45,31")
    out += path(sm(body), grey, **kw)
    out += blob("60,47 71,49 82,44 82,54 80,62 73,69 66,70 62,60", w) + blob("44,38! 52,46 54,58! 46,50 40,44", w)
    out += path("M27 66 Q42 73 60 73.4 L56 66 Q42 66 27 66 Z", dark)
    out += path(sm("40,48 52,50 58,60 57,74 55,88 61,94 61,99! 41,99 42,88 42,75 38,62"), grey, **kw) + blob("51,64 54,70 52,84! 49,74", w)
    out += path(sm("38,46 46,44 55,52 57,60! 46,56 38,58"), grey) + stroke("39,62 39,54 43,47", ink, 1.6)
    out += stroke("22,54 26,62 23,72 18,80", ink, 1.7) + blob("11,62 15,58 15,68 11,76! 10,70", w)
    for x in (7, 12, 28, 33, 47, 53, 78, 84):
        out += line(x, 94.6, x, 98, ink, 1.3)
    # head: small folded ear, wrinkled brow, short nose, hanging flews over an undershot jaw
    out += path(sm("82,34 90,32 94,35 93,40 86,44 76,45 68,42 70,36"), grey, **kw)                      # lower jaw
    out += path("M89.4 34.4 L91 29.6 L92.8 34.6 Z", w, stroke=ink, sw=.6)
    out += blob("66,6 76,7 84,13 80,15 73,12 66,11", w)
    out += path(sm("51,20! 47,10 45,5! 55,2 63,3! 64,8 60,14! 56,14 54,19!"), dark, **kw) + path("M50 8 L59 5.6 L55 12 Z", grey)
    out += path("M72 18.6 Q76 14.8 81 18.6 Q77 21.6 72 18.6 Z", ink) + stroke("69,15.4 75,12.4 82,16", ink, 1.9)
    out += path(sm("80,22 86,20 91,23 92.6,29 89,33 87,38 81,41 74,38 72,31 75,25"), "#c3c7cc", stroke=ink, sw=1.8)       # flews
    out += path(sm("85,15.6 91,15 94.6,18 93.4,22.6 89,24 85,21"), ink) + line(90.4, 24, 89.6, 30, ink, 1.4)
    for x, y in ((79, 30), (82.6, 32.4), (79.6, 34.6)):
        out += circle(x, y, .8, ink)
    out += stroke("82,17 80,20 76,23", ink, 1.4) + stroke("69,22 66,29 68,37", ink, 1.4) + stroke("48,30 56,40 66,45 76,46", ink, 1.8)
    return out


def bulldog_crouch(c="#1f2f8c", w="#ffffff"):
    """Outline bulldog in a studded collar, crouched and facing left. 112x72."""
    kw = dict(stroke=c, sw=2.4, join="round")
    out = path("M14 66 Q50 60 100 64 L96 69 L18 70 Z", c)
    out += path(sm("88,27 91,19 99,17 102,21 97,27"), w, **kw)
    out += path(sm("80,24 93,28 103,38 105,49 103,58 109,63 109,69! 90,69 89,64 94,58 90,52 80,50"), w, **kw)
    out += path(sm("38,12 50,4 64,5 78,15 90,26 96,38 94,49 84,53 72,56 56,60 40,56 32,42"), w, **kw)
    out += path(sm("7,44 14,38 25,40 26,52 23,60 27,64 26,70! 5,70 3,64 7,56"), w, **kw)
    out += path(sm("52,32 66,33 76,44 75,57 79,63 78,70! 56,70 54,65 60,58 54,50"), w, stroke=c, sw=2.2, join="round")
    for x in (11, 17, 63, 70, 96, 102):
        out += line(x, 64.6, x, 69, c, 1.5)
    out += stroke("84,34 88,42 86,48", c, 1.6) + stroke("55,33 53,41 56,48", c, 1.6)
    # collar with studs
    out += stroke("41,8 48,20 48,34 42,49", c, 6)
    for x, y in ((45, 14), (48, 24), (47.4, 34), (44.4, 43)):
        out += circle(x, y, 1.2, w)
    # head
    out += path(sm("21,14! 18,6 12,4! 7,9 5,15! 12,14 15,18!"), w, **kw) + path(sm("32,11! 35,3 42,1! 47,6 51,12! 45,12 40,17!"), w, **kw)
    out += path(sm("27,8 36,10 43,19 44,32 41,44 35,53 26,57 17,54 12,47 9,38 7,30 11,21 17,12"), w, **kw)
    out += path(sm("9,33 14,28 23,29 32,31 38,37 38,46 33,50 30,43 21,41 12,42 8,39"), w, stroke=c, sw=1.8)                         # jowls
    out += path(sm("13,42 21,41 30,43 32,49 27,53 19,52 14,48"), c) + path("M15 48 L16.6 43.4 L19 49 Z M25.4 50.6 L27.4 45 L29.4 50 Z", w)
    out += path(sm("19,49 23,47 26,50 25,54 21,55"), w, stroke=c, sw=1)
    out += path(sm("8,27 12,24.6 17,26 16,30.6 11,32 8,30"), c) + stroke("13,31 14,36", c, 1.4)
    out += path("M20.6 22.6 Q25.4 18.4 30 23.4 Q25 26.4 20.6 22.6 Z", c) + stroke("19,18.6 25,16 31,19.4", c, 2) + path("M10 20.6 L15 19 L14 23 Z", c)
    out += stroke("16,20 18,24", c, 1.2) + stroke("36,24 38,30", c, 1.4)
    return out


MASCOTS = dict(gator=(gator, 108, 68), lion=(lion_front, 100, 114), tigerp=(tiger_profile, 100, 92), jaguar=(jaguar, 116, 82),
               lionoval=(lion_oval, 100, 72), falcon=(falcon, 44, 56), horse=(horse, 100, 104), prowl=(tiger_prowl, 80, 84),
               tface=(tiger_face, 100, 102), bear=(bear_face, 100, 104), hawk=(hawk_eyes, 100, 74), bds=(bulldog_stand, 94, 100),
               bdc=(bulldog_crouch, 112, 72))


# ------------------------------------------------------------------ plates 105-134

from al import al, bands, head, heart, number  # noqa: E402
from al_causes import decal  # noqa: E402

INK = "#141414"
WHITE = "#ffffff"


def college(design, top=None, bottom=None, face="#ffffff", head_fill=INK, y1=37, y2=117, x0=68, hrt=None, dec=False):
    """Register a college plate: bands, ALABAMA, serial; fn(k) adds the mark and the name."""
    def wrap(fn):
        @al(design)
        def plate(k):
            k.face = face
            bands(k, top, bottom, y1, y2)
            fn(k)
            head(k, head_fill)
            number(k, x0, 289, 113, 70)
            if hrt:
                k.over(heart(*hrt))
            if dec:
                decal(k)
        return plate
    return wrap


def name(k, body, y, size, fill, width=200, family=SERIF, weight="400", x=150, style=None, ls=0.6):
    k.tag(body, y, size, fill, family, weight, ls, x=x, fit=width, style=style)


@college("University of Florida", face="#d4e6ea", hrt=(270, 132, .8, "#d8202a"))
def florida(k):
    k.add(g(gator(), 4, 46, .54))
    k.add(text(34, 90, "FLORIDA", 8.6, "#1f3a8a", "900", SANS, fit=48), text(34, 100, "GATORS", 8.6, "#1f3a8a", "900", SANS, fit=48))


@college("Oakwood University", top="#1f4ab0", bottom="#f2c21c", face="#ffffff", head_fill="#f2c21c", hrt=(270, 132, .8, "#d8202a"))
def oakwood(k):
    for x in (10, 22, 34):
        k.add(rect(x, 62, 8, 46, "#f2b81c"), rect(x - 1, 58, 10, 4, "#d89a10"))
    k.add(path("M8 58C8 44 46 44 46 58", "none", stroke="#f2b81c", sw=4))
    name(k, "Oakwood", 134, 17, "#1f4ab0", 80, SANS, "900")
    k.over(text(150, 142, "UNIVERSITY", 5.6, "#1f4ab0", "700", SANS, ls=2))


@college("Gadsden State Community College", top="#b8202a", bottom=INK, face="#e8e8e8", head_fill=INK, dec=True)
def gadsden(k):
    k.add(path("M8 84C14 62 40 56 56 66L50 70C40 64 24 68 20 82C30 76 44 78 52 84Z", "#c8202a"))
    name(k, "GADSDEN STATE", 131, 12, "#d8202a", 110, SANS, "900", ls=2)
    k.over(text(150, 141, "COMMUNITY COLLEGE", 6.4, "#d8202a", "800", SANS, ls=2))


@college("Calhoun Community College", top="#1f8a9a", bottom=None, face="#f0f4f4", head_fill=WHITE, hrt=(234, 21, .6, "#d8202a"))
def calhoun(k):
    k.add(rect(5, 112, 290, 8, "#1f8a9a"), g(rect(-20, -20, 40, 40, "none", stroke="#1f8a9a", sw=4) + rect(-11, -11, 22, 22, "none", stroke="#1f8a9a", sw=4)
                                              + rect(-3, -3, 6, 6, "#1f8a9a"), 34, 80, rotate=45))
    name(k, "CALHOUN", 134, 15, INK, 90, SERIF, "400", ls=2)
    k.over(text(150, 142, "COMMUNITY COLLEGE", 6, INK, "400", SERIF, ls=1.4))


@college("Wallace State Community College", top="#f04a1a", bottom="#1f2a8a", head_fill=WHITE, hrt=(234, 21, .6, "#1f2a8a"))
def wallace_state(k):
    k.add(g(lion_front("#1f2a8a"), 8, 44, .5))
    name(k, "WALLACE STATE", 132, 14, WHITE, 120, SERIF, "400", ls=1.6)
    k.over(text(150, 141, "HANCEVILLE • ONEONTA", 5, WHITE, "700", SANS, ls=1))


@college("University of West Alabama", top="#8a2a1a", bottom="#8a2a1a", head_fill=WHITE)
def west_alabama(k):
    k.add(g(tiger_profile("#8a2a1a"), 6, 40, .42), text(32, 96, "UWA", 17, "#8a2a1a", "900", SERIF, style="italic", fit=50))
    name(k, "The UNIVERSITY of WEST ALABAMA", 136, 10, WHITE, 170, SERIF)


@college("University of South Alabama", face="#ffffff", head_fill="#1f2a6a")
def south_alabama(k):
    k.add(rect(64, 116, 231, 14, "#1f2a6a"), rect(5, 130, 290, 4, "#c8202a"), rect(5, 5, 54, 140, "#ffffff"),
          g(jaguar("#c8202a"), 4, 40, .46), text(32, 118, "USA", 20, "#1f2a6a", "400", SERIF, fit=50))
    k.over(text(180, 126, "UNIVERSITY OF SOUTH ALABAMA", 6.6, WHITE, "700", SANS, ls=1.6), heart(282, 123, .4, WHITE))


@college("University of North Alabama", bottom="#3a2a8a", head_fill="#1f2a6a", hrt=(282, 131, .5, "#f2c21c"))
def north_alabama(k):
    k.add(g(lion_oval("#3a2a8a"), 6, 54, .5), text(32, 102, "ROAR", 9, "#3a2a8a", "900", SANS, fit=40), text(32, 111, "LIONS", 9, "#3a2a8a", "900", SANS, fit=40))
    name(k, "University of NORTH ALABAMA", 135, 12, WHITE, 180, SERIF)


@college("University of Montevallo", top="#f2c21c", bottom="#3a2a7a", head_fill="#3a2a7a", hrt=(270, 132, .7, "#f2c21c"))
def montevallo(k):
    k.add(g(falcon("#3a2a7a"), 14, 44, .7), text(32, 112, "M", 36, "#3a2a7a", "400", SERIF))
    name(k, "UNIVERSITY of MONTEVALLO", 136, 9, "#f2c21c", 140, SERIF)


@college("University of Mobile", top="#8a1a2a", face="#dcdcdc", head_fill=WHITE, hrt=(270, 132, .7, "#8a1a2a"), dec=True)
def mobile(k):
    k.add(path("M28 112L24 76H40L36 112Z", "#8a1a2a"), path("M22 76H42L40 70H24Z", "#8a1a2a"),
          path("M32 68C24 60 28 50 32 44C34 52 40 54 38 62C36 66 34 68 32 68Z", "#8a1a2a"))
    name(k, "UNIVERSITY of MOBILE", 134, 10.6, "#8a1a2a", 130, SERIF)


@college("University of Mississippi", hrt=(266, 132, .6, "#c8202a"))
def ole_miss(k):
    k.add(text(30, 80, "Ole", 26, "#c8202a", "700", SCRIPT, style="italic", stroke="#1f2a6a", sw=1),
          text(32, 104, "Miss", 26, "#c8202a", "700", SCRIPT, style="italic", stroke="#1f2a6a", sw=1, fit=58))
    name(k, "HOTTY TODDY", 135, 13, "#c8202a", 100, SANS, "900", ls=1.6)


@college("The University of Georgia", top=INK, bottom="#c8202a", head_fill="#c8202a", hrt=(18, 20, .7, "#c8202a"), dec=True)
def georgia(k):
    k.add(path("M8 80C8 64 20 56 34 56C48 56 60 64 60 80C60 96 48 104 34 104C20 104 8 96 8 80Z", "#c8202a"),
          path("M14 80C14 68 22 62 34 62C46 62 54 68 54 80C54 92 46 98 34 98C22 98 14 92 14 80Z", WHITE),
          text(34, 88, "UGA", 17, INK, "900", SERIF, fit=36))
    name(k, "THE UNIVERSITY OF GEORGIA.", 134, 12, INK, 220, SANS, "900", ls=.6)


@college("University of Alabama in Huntsville", face="#ffffff", head_fill="#1f6ab0", hrt=(220, 20, .6, "#1f6ab0"))
def uah(k):
    k.add(path("M5 116H295V137C295 142 292 145 287 145H13C8 145 5 142 5 137Z", "#5a8ac8", .55),
          "".join(rect(8 + i * 14, 112 - (i * 37) % 22, 11, 8 + (i * 37) % 22, "#8ab0d8", .5) for i in range(21)),
          g(horse(), 4, 38, .5))
    name(k, "THE UNIVERSITY OF ALABAMA IN HUNTSVILLE", 140, 5.6, WHITE, 160, SANS, "700")


@college("Tuskegee University", top="#c8902a", bottom="#7a1a1a", head_fill="#7a1a1a", dec=True)
def tuskegee(k):
    k.add(path("M8 52H40V60H30V90H18V60H8Z", "#7a1a1a"), g(tiger_prowl(), 18, 50, .5))
    name(k, "TUSKEGEE UNIVERSITY", 134, 15, WHITE, 180, SERIF, "400", ls=1)
    k.over(text(150, 142, "www.tuskegee.edu", 5.6, WHITE, "400", SANS))


@college("Talladega College", head_fill="#c8202a", hrt=(24, 18, .7, "#c8202a"), dec=True)
def talladega(k):
    # a painted crowd scene, faded behind the serial, in the murals' colours
    for i in range(34):
        x, y = (i * 47) % 300, 40 + (i * 29) % 70
        c = ("#a85a3a", "#3a5a8a", "#c8a050", "#6a3a2a", "#e8d0a0", "#2a3a2a")[i % 6]
        k.add(circle(x, y, 6, c, .45), path(f"M{x - 8} {y + 30}C{x - 8} {y + 12} {x + 8} {y + 12} {x + 8} {y + 30}Z", c, .45))
    name(k, "TALLADEGA COLLEGE", 134, 15, "#3a3aa8", 170, SERIF, ls=1.4)
    k.over(text(196, 143, "\"Home of the Amistad Murals.\"", 6, "#8a1a1a", "400", SCRIPT))


@college("Stillman College", top="#e8b020", bottom="#1f3a8a", face="#e0e4e8", head_fill=INK, hrt=(232, 20, .6, INK), dec=True)
def stillman(k):
    k.add(circle(32, 80, 24, "#c8902a"), circle(32, 80, 18, "#8a2a1a"), circle(32, 80, 12, "#c8902a"), text(32, 84, "SC", 10, "#8a2a1a", "900", SERIF))
    name(k, "STILLMAN COLLEGE", 136, 17, WHITE, 170, SANS, "400", ls=1)


@college("Spring Hill College", face="#ececf0", head_fill="#5a2a8a", hrt=(240, 20, .6, "#5a2a8a"), dec=True)
def spring_hill(k):
    k.add(circle(160, 76, 56, "none", stroke="#d8d8e0", sw=14))
    for i, (w, c) in enumerate((("INFLUENCE", "#3aa040"), ("INSPIRE", "#1f6ab0"), ("IGNITE", "#5a2a8a"))):
        k.add(text(32, 70 + i * 11, w, 10, c, "900", SANS, fit=52))
    name(k, "SPRING HILL COLLEGE", 138, 18, "#5a2a8a", 200, SANS, "900", ls=.6)


@al("Selma University")
def selma(k):
    k.face = "#ffffff"
    k.add(text(150, 32, "ALABAMA", 26, "#c8202a", "900", SANS, fit=130))
    k.add(circle(32, 80, 24, WHITE, stroke="#1f3aa8", sw=2), circle(32, 80, 15, "none", stroke="#1f3aa8", sw=1), text(32, 84, "FIAT LUX", 6, "#1f3aa8", "800", SERIF),
          circle(270, 24, 12, WHITE, stroke="#1f3aa8", sw=1), text(270, 27, "SU", 7, "#1f3aa8", "900", SERIF))
    from al_military import arc
    k.add(arc(32, 80, 19.6, "SELMA UNIVERSITY", -90, 4.4, "#1f3aa8"))
    number(k, 66, 289, 112, 68, "#1f3aa8")
    k.tag("SELMA UNIVERSITY", 136, 14, "#1f3aa8", SERIF, "900", .4, x=150, fit=130)
    k.over(line(84, 139, 216, 139, "#1f3aa8", 1))


@college("Samford University", top=INK, bottom="#c8202a", head_fill=WHITE, hrt=(270, 133, .7, WHITE))
def samford(k):
    k.add(g(bulldog_stand(), 2, 46, .62))
    name(k, "SAMFORD", 138, 20, WHITE, 120, SANS, "900", style="italic", ls=1)


@college("Mississippi State University", face="#e8e8ea", head_fill=INK, hrt=(240, 20, .6, "#6a1a2a"), dec=True)
def mississippi_state(k):
    k.add(rect(10, 66, 46, 28, "#6a1a2a"), text(33, 90, "M", 26, WHITE, "900", SERIF), rect(12, 75, 42, 8, WHITE), text(33, 81.6, "STATE", 6.4, "#6a1a2a", "900", SANS))
    name(k, "MISSISSIPPI STATE", 134, 11, "#6a1a2a", 120, SERIF, "700", ls=1)
    k.over(text(150, 142, "UNIVERSITY.", 5, "#6a1a2a", "700", SERIF, ls=1))


@college("Miles College", top="#1f2a8a", bottom="#f2c21c", head_fill=WHITE, hrt=(270, 133, .7, "none"))
def miles(k):
    k.add(path("M20 56H44V72C44 80 38 84 32 86C26 84 20 80 20 72Z", "#1f2a8a"), text(32, 70, "MC", 7, "#f2c21c", "900", SERIF),
          text(32, 100, "MILES", 11, "#1f2a8a", "900", SERIF, fit=44), text(32, 108, "COLLEGE", 6, "#1f2a8a", "700", SERIF))
    name(k, "The Home of Southern Beauty", 136, 12, INK, 140, SERIF, style="italic", ls=0)
    k.over(heart(270, 133, .7, "none"), path("M262 128C262 124 270 124 270 130C270 124 278 124 278 128C278 134 270 138 270 140C270 138 262 134 262 128Z", "none", stroke=INK, sw=1))


@college("Lurleen B. Wallace Community College", top="#1f2a6a", bottom="#1f2a6a", face="#ebebf0", head_fill=WHITE, hrt=(232, 20, .6, WHITE))
def lurleen(k):
    k.add(path("M32 50C26 60 26 72 32 82C38 72 38 60 32 50Z", "#1f3a8a"), path("M30 82C18 82 12 72 16 62C22 64 26 74 30 80Z", "#1f3a8a"),
          path("M34 82C46 82 52 72 48 62C42 64 38 74 34 80Z", "#1f3a8a"), rect(18, 84, 28, 4, "#1f3a8a"), path("M32 88V102", "none", stroke="#1f3a8a", sw=3))
    name(k, "Lurleen B. Wallace Community College", 136, 11, WHITE, 200, SERIF, ls=0)


@college("Louisiana State University", face="#ffffff", head_fill="#3a1a7a", hrt=(270, 132, .8, "#3a1a7a"))
def lsu(k):
    k.add(path("M8 13C8 8 8 8 13 8H287C292 8 292 8 292 13V137C292 142 292 142 287 142H13C8 142 8 142 8 137Z", "none", stroke="#f2c21c", sw=3),
          g(tiger_face(), 8, 52, .48))
    name(k, "LSU", 140, 22, "#3a1a7a", 60, SANS, "900", ls=1)


@college("Jefferson State Community College", top="#4a2a8a", bottom="#4a2a8a", head_fill=WHITE, hrt=(270, 133, .7, WHITE))
def jefferson_state(k):
    k.add(text(32, 82, "Jefferson State", 7, "#4a2a8a", "700", SCRIPT, fit=52), text(32, 90, "COMMUNITY COLLEGE", 4, "#4a2a8a", "700", SANS))
    name(k, "JEFFERSON STATE", 134, 13, WHITE, 120, SANS, "800", ls=.4)
    k.over(text(150, 142, "COMMUNITY COLLEGE", 5.4, WHITE, "700", SANS))


@college("Huntingdon College", bottom="#d8202a", face="#e8e8e8", head_fill="#c8202a", hrt=(240, 20, .6, "#c8202a"), dec=True)
def huntingdon(k):
    k.add(text(34, 102, "H", 46, "#c8202a", "900", SERIF, style="italic", stroke=INK, sw=1.2))
    name(k, "HUNTINGDON", 140, 20, WHITE, 220, SERIF, "400", ls=4)


@college("Florida State University", face="#e8e0c8", head_fill="#7a1a2a", dec=True)
def florida_state(k):
    k.add(rect(5, 116, 290, 29, "#7a1a2a", rx=6), rect(5, 116, 290, 10, "#7a1a2a"))
    k.add(path("M10 52H56V84C56 100 42 108 33 112C24 108 10 100 10 84Z", "#7a1a2a", stroke="#c8a040", sw=2.4),
          text(33, 88, "FSU", 15, "#c8a040", "900", SERIF), path("M14 60L52 60", "none", stroke="#c8a040", sw=1))
    name(k, "FLORIDA STATE UNIVERSITY", 128, 8, "#c8a040", 120, SERIF, "700", ls=1)
    name(k, "UNCONQUERED", 141, 14, "#c8a040", 140, SERIF, "900", ls=1.6)


@college("Faulkner University", top="#1f2a8a", bottom="#1f2a8a", head_fill=WHITE, hrt=(232, 20, .6, WHITE))
def faulkner(k):
    k.add(path("M14 108V64C14 50 50 50 50 64V108Z", "none", stroke="#1f2a8a", sw=3), path("M26 108V70H38V108Z", "#1f2a8a"),
          path("M26 70L32 58L38 70Z", "#1f2a8a"), text(32, 100, "F", 9, WHITE, "900", SERIF), text(32, 118, "1942", 6, "#1f2a8a", "700", SERIF))
    name(k, "FAULKNER UNIVERSITY", 136, 16, WHITE, 200, SERIF, ls=1)


@college("Bishop State Community College", top="#1f8a4a", bottom="#1f8a4a", head_fill=WHITE, hrt=(270, 133, .7, WHITE))
def bishop_state(k):
    k.add(rect(5, 114, 290, 6, "#f2c21c"), path("M30 100C20 90 24 76 30 66C32 76 38 80 36 90C40 86 40 80 38 76C44 84 42 96 30 100Z", "#f2c21c"))
    name(k, "BISHOP STATE", 134, 12, "#e8e8c8", 110, SERIF, ls=1)
    k.over(text(150, 142, "COMMUNITY COLLEGE", 5.6, "#e8e8c8", "400", SERIF, ls=1))


@college("Athens State University", top="#1f2a6a", bottom="#1f6ab0", head_fill=WHITE, hrt=(232, 20, .6, WHITE))
def athens_state(k):
    k.add(g(bear_face(), 8, 52, .48))
    name(k, "ATHENS STATE UNIVERSITY", 134, 11, WHITE, 160, SANS, "800", ls=.4)
    k.over(text(150, 142, "EST. 1822", 5, WHITE, "700", SANS, ls=1))


@college("Auburn University at Montgomery", top="#f04a1a", bottom=INK, head_fill=INK, hrt=(240, 20, .6, INK), dec=True)
def aum(k):
    k.add(rect(10, 56, 46, 12, INK), text(33, 66, "AUM", 10, WHITE, "900", SANS), g(hawk_eyes(), 8, 70, .48))
    name(k, "AUBURN UNIVERSITY", 132, 11, WHITE, 140, SANS, "800", ls=.2)
    name(k, "AT MONTGOMERY", 142, 11, WHITE, 120, SANS, "800", ls=.2)
