"""Unit patches, academy crests and service medals shared by the states whose
military plates print them (Kentucky and Texas first). Everything here is this
file's own drawing in the real emblem's colours and layout, made by eye from
the states' plate images.

Emblems are drawn round their own centre at the size Kentucky prints them,
roughly 60 wide: place one with g(honors.usma(), cx, cy, scale). Medals hang
from (0, 0), the middle of the ribbon's top edge, about 28 wide and 62 tall,
like insignia.medal(): honors.medal("kosovo", x, y, s)."""

import math

import insignia as ins
from al_college import sm
from insignia import BRZ, BRZ_D, BRZ_L, _loop, _mirror, _small_eagle, arc_text, disc, r1
from kit import OLDSERIF, SANS, circle, ellipse, g, line, path, poly, rect, star, text

INK = "#17161a"
WHITE = "#ffffff"
NAVY = "#1d2a5c"
FLAG = "#1b429c"
RED = "#d8203a"


def at(body, cx, cy):
    """Shift a drawing made in plate coordinates so its centre is the origin."""
    return g(body, -cx, -cy)


def blob(pts, fill, **kw):
    return path(sm(pts), fill, **kw)


def pen(pts, c, sw=1, close=False, **kw):
    return path(sm(pts, close=close), "none", stroke=c, sw=sw, cap="round", join="round", **kw)


# ------------------------------------------------------------------ unit patches

def eagle_patch(tab="AIRBORNE"):
    """A black shield with a white eagle's head under a black and gold arc."""
    o = path("M20 45 C38 36.6 63 36.6 82 45 L82 59.4 C63 52.6 38 52.6 20 59.4 Z", INK, stroke=WHITE, sw=.6)
    o += path("M22.4 46.6 C39 39.4 62 39.4 79.6 46.6 L79.6 56 C62 50 39 50 22.4 56 Z", "none", stroke=WHITE, sw=.8)
    o += arc_text(tab, 78, 0, 9, "#f6b51e", span=36, family=SANS, weight="900", cx=51, cy=129)
    o += path("M21 60.6 L81 60.6 C78 66 76.6 71 76.6 78 L76.6 103 C76.6 108.4 71 110.4 63 110.4 C56 110.4 52.4 114 51 120.6 "
              "C49.6 114 46 110.4 39 110.4 C31 110.4 25.4 108.4 25.4 103 L25.4 78 C25.4 71 24 66 21 60.6 Z", INK)
    o += blob("38,70 44,65.6 53,66 61,71 66,79 73,86! 71,93! 67.6,92 68,99! 62.4,95.4 62,103! 57.6,99 54.6,106! 51.6,101.6 46.4,109! 45,102 "
              "46.6,94 48.4,87 45,79 40,74", WHITE)
    o += blob("27.6,78.6! 28.6,72 34,68.4 40.4,69.4 46,75.6 49.8,83.4 48.6,88! 43,84.6 36.6,83 33,82! 32,78.6 30,77.4", "#f0a81e", stroke=INK, sw=.5)
    o += blob("32.8,77.4! 36,76.6 40,79.8 44.4,80.2 44,82.6 38.6,82.6 34.6,80", "#c8202e")
    o += path("M43.6 71.2 L52 72.4 L50.6 75 L45.6 74.2 Z", INK) + circle(48.4, 73.4, .9, WHITE) + pen("42.6,69.6 47,69.4 52.4,71", INK, .9)
    return at(o, 51, 79)


def winged_rider():
    """A navy shield with a winged centaur, red sword and crescent over a scroll."""
    o = path("M14 82 L22 80 L25 101 L16 104 Z", "#8f959c", stroke="#54585e", sw=.6) + path("M87 82 L79 80 L76 101 L85 104 Z", "#8f959c", stroke="#54585e", sw=.6)
    o += path("M24 36 L77 36 L77 95 C77 98 75 99.6 71 99.6 L57 99.6 L50.5 103 L44 99.6 L30 99.6 C26 99.6 24 98 24 95 Z", "#a9afb6", stroke="#5c6167", sw=.7)
    o += path("M26 38 L75 38 L75 94 C75 96.4 73.4 97.6 70.4 97.6 L56.4 97.6 L50.5 100.8 L44.6 97.6 L30.6 97.6 C27.6 97.6 26 96.4 26 94 Z", "#262a7c")
    o += circle(66, 45.6, 6, "#f2e22c") + circle(63.6, 44, 5, "#262a7c")
    o += line(43.6, 40.6, 60, 51, "#d8322e", 2.2) + line(57, 52, 61, 48.4, "#d8dce0", 1.4)
    w = "#e9ecf0"
    e = dict(stroke="#5a6090", sw=.5)
    o += blob("70,62! 63,60 56,64 51,70 56,73 64,73 74,71! 69,69 73.6,66.6! 68,65.6", w, **e) + pen("55,68 61,65 67,63.6", "#6a70a0", .6) + pen("56,71 62,69 70,68.6", "#6a70a0", .6)
    o += blob("66,73 70,71.6 71.6,76 69.4,81! 67,77.6 63,77", w, **e)
    o += blob("31.6,44.6! 34,45.6 41,53.6 45.6,54.6 46.4,51.6 48,50 50.6,51.4 50.4,55 56,56.6 58.4,51 60,50.6 60,53 58.4,59.6 53,60.4 51.6,66 53.6,70 60,72 65,76 "
              "63.6,81 59,84 55,88 56.6,94! 53.6,94.6 51.6,88 53.4,82 47,79 43.6,81.6 41,87! 38.4,86.6 40,80 38.6,77 34.6,82.4! 32.4,81 36,74.6 42,72.6 43.4,66 "
              "43,59.6 38,55.6", w, **e)
    o += pen("44.6,61 48,62.4 51.4,60.6", "#6a70a0", .5) + pen("44,67 50,68", "#6a70a0", .5)
    o += path("M14 90 C38 104 63 104 87 90 L87 106 C63 118 38 118 14 106 Z", "#c5c9ce", stroke="#6a6f76", sw=.7)
    o += arc_text("NIGHT STALKERS", 53.4, 180, 7.8, "#262a7c", span=64, family=SANS, weight="900", inside=True, cx=50.5, cy=54)
    return at(o, 50.5, 75)


def flash(stripes=True):
    """A Special Forces beret flash with the crest of crossed arrows and a dagger."""
    d = "M20 46 L75 46 L75 97 C75 111 64 118.6 47.5 121 C31 118.6 20 111 20 97 Z"
    o = path("M15 41 L80 41 L80 98 C80 115 66 123.6 47.5 126.4 C29 123.6 15 115 15 98 Z", WHITE, stroke=INK, sw=.8)
    o += path(d, INK)
    if stripes:
        o += path("M20 46 L42 46 L75 91 L75 97 C75 105 71 110.6 65 114.6 L20 53 Z", "#f0b01e")
        for a, b in (((25, 46), (71.6, 109.4)), ((31.4, 46), (74.4, 104.4)), ((20, 50.6), (67, 113.6)), ((37.6, 46), (75, 97))):
            o += line(a[0], a[1], b[0], b[1], "#d0342a", 1.9, cap="butt")
        o += path(d, "none", stroke=INK, sw=1.6)
    s, dk = "#c3c7cc", "#33363c"
    o += path("M34 74 C34 90 38 100 47.5 104 C57 100 61 90 61 74", "none", stroke=INK, sw=6.4) + path("M34 74 C34 90 38 100 47.5 104 C57 100 61 90 61 74", "none", stroke=s, sw=.7)
    for sx in (1, -1):
        o += g(line(0, 14, 0, -16, dk, 2.6) + line(0, 14, 0, -16, s, 1.5) + path("M0 -21 L3 -14 L-3 -14 Z", s, stroke=dk, sw=.5) +
               path("M0 10 L3 14 L3 19 L0 16 L-3 19 L-3 14 Z", s, stroke=dk, sw=.5), 47.5, 76, 1, rotate=54 * sx)
    o += path("M47.5 62 L49.4 67 L49 92 L47.5 96 L46 92 L45.6 67 Z", s, stroke=dk, sw=.5) + rect(43.4, 78, 8.2, 1.6, s, .6, stroke=dk, sw=.4)
    return at(o, 47.5, 83.5)


def cadet_command():
    """A black and gold quartered shield: sword, lamp, helmet and laurel."""
    y, k_ = "#f7cf46", INK
    body = "M17 40 C36 33.6 60 33.6 79 40 L79 111 C60 117.4 36 117.4 17 111 Z"
    o = path(body, k_) + path("M20.6 43 C38 37.4 58 37.4 75.4 43 L75.4 50.4 L20.6 50.4 Z", y) + path("M20.6 108 C38 113.6 58 113.6 75.4 108 L75.4 100.6 L20.6 100.6 Z", y)
    o += rect(20.6, 52.6, 26, 22.4, y) + rect(49.4, 76.2, 26, 22.4, y)
    o += arc_text("LEADERSHIP", 91, 0, 7.4, k_, span=30, family=SANS, weight="900", cx=48, cy=138)
    o += arc_text("EXCELLENCE", 91, 180, 7.4, k_, span=30, family=SANS, weight="900", inside=True, cx=48, cy=13.2)
    o += line(24, 56, 71, 95, k_, 2.6) + line(24, 56, 71, 95, y, .7) + line(56, 88, 62, 80.6, k_, 2)
    o += path("M53 63.6 L62 62 C64 59 66 59.4 67 62 C71 62.4 71.6 66 68 68.4 C66 70.4 63.6 71 62.6 71.4 L65.6 74 L55.6 74 L58.6 71.4 C56 70 54 66.6 53 63.6 Z", y)
    o += path("M53.4 62 C51 59 53.4 57.4 53 55 C56 57.4 56.4 60 53.4 62 Z", y) + path("M68 61.4 C73 58 74.6 66 68.6 68", "none", stroke=y, sw=1.4)
    o += path("M24 96.6 C23.4 86 29 79 36.6 79 C42 79 45 82 45.4 86.4 L39 87.4 C39.4 91 41 93 40.4 96.6 L35.4 95 C35 90 33 89 31.4 89.4 C29.4 90.4 29.4 94 30.6 96.6 Z", y)
    o += path("M27.4 82.6 C31 77 38 75.4 43.4 79", "none", stroke=y, sw=1.3)
    return at(o, 48, 75)


def pentagon_soldier():
    """A gold pentagon with a standing soldier before a globe."""
    o = poly([(50, 36), (91.6, 66.6), (76.6, 114), (23.4, 114), (8.4, 66.6)], INK) + poly([(50, 40), (87.6, 68), (74, 110.6), (26, 110.6), (12.4, 68)], "#f7b51e")
    o += poly([(50, 44.4), (83.4, 69.4), (71.4, 107), (28.6, 107), (16.6, 69.4)], "#a9abaf")
    o += circle(50, 77, 20, "none", stroke="#26306e", sw=1.6) + ellipse(50, 77, 9, 20, "none").replace('fill="none"', 'fill="none" stroke="#26306e" stroke-width="1.3"')
    for y in (66, 77, 88):
        w = (20 ** 2 - (y - 77) ** 2) ** .5
        o += line(50 - w, y, 50 + w, y, "#26306e", 1.3)
    for x, y in ((23.6, 70.6), (76.4, 70.6), (34, 101), (66, 101)):
        o += star(x, y, 4.4, "#26306e")
    o += blob("46.6,50 50,48.4 53.6,50.4 54.6,53.6 53,57 54,59 60.6,60.6 62.4,66 62,75.6 57.6,77.6 57.4,84 58.4,92 60,105! 54,105.6 53,95 51,87 48.4,95 47.4,105.6! 40.6,105.6! "
              "43.4,101 44.6,90 45,80 45,72 41.6,71.4 38,66 37,64! 39,63.6 43.4,67 46,61 47.4,58 45.8,54", INK)
    o += line(35.6, 59, 46, 68, INK, 1.7) + rect(55.6, 61, 9, 13, INK, 2)
    return at(o, 50, 76)


def recruiting():
    """A red ring round a bell and stars under a RECRUITING arc."""
    o = path("M9.6 53 C32 31.6 65 31.6 87 53 L78 73 L18.6 73 Z", "#c6243c", stroke="#7a1426", sw=.8) + path("M13.4 53.6 C34 35.4 63 35.4 83.2 53.6 L76 68 L20.6 68 Z", "#3f52b4")
    o += circle(48.3, 82, 34, "#c6243c", stroke="#7a1426", sw=.8) + circle(48.3, 82, 27.6, WHITE) + circle(48.3, 82, 26.4, "#3f52b4")
    o += arc_text("RECRUITING", 39.6, 0, 8.8, WHITE, span=78, family=SANS, weight="900", cx=48.3, cy=84)
    for i in range(13):
        a = math.radians(-90 + i * 360 / 13)
        o += star(48.3 + 21.4 * math.cos(a), 82 + 21.4 * math.sin(a), 3.1, WHITE)
    o += path("M37 70 C44 67 53 67 59.6 70 L58.6 76 C52 74 45 74 38 76 Z", WHITE) + rect(44.6, 74, 7.6, 3.4, WHITE)
    o += path("M42.6 78 L54 78 C54.4 84 56 89 59 93.4 L59 95.6 L37.6 95.6 L37.6 93.4 C40.6 89 42.2 84 42.6 78 Z", WHITE) + circle(48.3, 97.6, 2, WHITE)
    o += path("M40 92 L56.6 92 M46.4 82 L45.4 86 L47 89 L46 92", "none", stroke="#3f52b4", sw=.9)
    return at(o, 48.3, 78)


def star_pentagon():
    """A silver crest: a blue pentagon cut by rays, three stars and lilies over a motto ring."""
    o = circle(49, 75, 39, "#dfe3e6", stroke="#4a4e54", sw=.9)
    for s in (1, -1):
        o += g(path("M0 -34 C8 -30 12 -36 10 -42 C17 -40 21 -33 18 -26 C24 -30 30 -34 28 -40 C36 -34 38 -22 30 -14 L16 -18 L0 -22 Z", "#b9bec4", stroke="#3c4046", sw=.8) +
               path("M12 -28 C16 -30 16 -36 13 -40 M24 -20 C30 -24 32 -30 30 -36 M2 -30 L2 -22", "none", stroke="#5c6167", sw=.8), 49, 78, s, 1)
    o += poly([(49, 51), (77, 71.4), (66.4, 99), (31.6, 99), (21, 71.4)], "#a4aab1", stroke="#3c4046", sw=.8)
    o += poly([(49, 55), (73.2, 72.6), (64, 96), (34, 96), (24.8, 72.6)], "#2a44a4")
    for x, y in ((49, 55), (73.2, 72.6), (64, 96), (34, 96), (24.8, 72.6)):
        o += line(49, 77.6, x, y, "#c9ced4", 2, cap="butt")
    for x, y in ((37, 81.6), (61, 81.6), (49, 89.6)):
        o += star(x, y, 4, WHITE)
    o += arc_text("IT WILL BE DONE", 29.4, 180, 7.4, "#2a3f94", span=112, family=SANS, weight="800", inside=True, cx=49, cy=74.6)
    return at(o, 49, 75)


def rearing_horse(c=INK, eye=WHITE):
    """A horse on its hind legs, facing right, in one colour; its box is (18, 45, 51, 63)."""
    horse = ("33.4,55! 35,52 40,48.6 43.6,47.8 44.4,45.4! 46.6,47.2 50,48 53.6,53 55.4,60 56,67 60,72 64,76! 68.4,77.4 69,82 66.4,86 66,91 61.6,93.4! 63.6,88 62,84.6! 62.4,89 60,93 "
             "58.4,97 53,100.6 54.4,105.6! 50.4,107.4 49.6,104 51,98.6 53.6,93.6 51,90 46,91.6 43.6,95 43,101 40.6,104.6! 37.4,103.6 39.4,99 39.6,93 44,87 46,81 41,78 38,72.4! 34,76 "
             "29,74.6 23,78.6 18.4,79! 19.4,76 25,73.6 28.6,70 33,70.6! 31.4,67 29.6,64.4 27,69.6! 24,68.6 26.6,63 30,60.4 35,62.6 38.4,64 40.4,59.4 39.6,57.4 36,58.6")
    return blob(horse, c) + circle(40.6, 52, .8, eye)


def cavalry_shield():
    """A shield split red and white with a rearing black horse."""
    o = path("M-30 -36 L30 -36 L30 6 C30 24 14 32 0 38 C-14 32 -30 24 -30 6 Z", WHITE, stroke=INK, sw=2.6)
    o += path("M-28.6 -34.6 L28.6 -34.6 L-28.4 14 C-28.6 11 -28.6 8 -28.6 6 Z", "#d3202c")
    o += g(rearing_horse(), -42.6, -80)
    return o


def winged_sword(tab="AIRBORNE"):
    """A blue shield with a white wing gripping a red sword, under an AIRBORNE arc."""
    b = "#2a3a9c"
    o = path("M-26 -44 C-10 -51 10 -51 26 -44 L26 -31 C10 -37 -10 -37 -26 -31 Z", b, stroke=WHITE, sw=.8)
    o += arc_text(tab, 66, 0, 8.6, WHITE, span=36, family=SANS, weight="900", cy=28)
    o += path("M-19 -31 C-6 -35 6 -35 19 -31 L21 38 C8 42 -8 42 -21 38 Z", b, stroke=WHITE, sw=1.4)
    w = dict(stroke="#1a2a74", sw=.6)
    o += blob("-4,-27! 2,-22 7,-13 10,-3 9.4,6 6,14 2,19! -4,20 -7,17! -3,14 -9,14! -5,10 -12,9! -6,5.6 -13,3! -6.6,.6 -12.6,-4! -6,-5 -11,-11! -4,-11 -8,-18! -2.4,-18", WHITE, **w)
    o += "".join(pen(p, "#6a78c0", .8) for p in ("-3,-23 3,-13 5,-3 3,10", "-6,-15 .6,-8 2,2 1,12", "-9,-8 -2,-2 -1,8", "-11,0 -4,4 -3,12"))
    o += line(-17, 25, 13, 31, "#d3202c", 3) + path("M13 29 L19 32.4 L12.4 33 Z", "#d3202c") + line(-12, 22, -10.4, 30, "#d3202c", 2.2)
    o += blob("-5,18! 0,17 5,20 6,25 2,28 -3,26! 1,24 0,21.6", WHITE, **w)
    return o


def arrowhead_t():
    """A blue-grey arrowhead with an olive T, the 36th Division's patch."""
    d = "M0 42 C-14 36 -26 18 -25 0 C-25 -8 -21 -12 -23 -18 C-26 -24 -25 -31 -21 -34 C-15 -35 -9 -33 0 -37 C9 -33 15 -35 21 -34 C25 -31 26 -24 23 -18 C21 -12 25 -8 25 0 C26 18 14 36 0 42 Z"
    return (path(d, "#5d86ae", stroke="#3f3a26", sw=2.6) + path("M-14 -17 L14 -17 L14 -8.6 L4.6 -8.6 L4.6 25 L-4.6 25 L-4.6 -8.6 L-14 -8.6 Z", "#6a5f3a", stroke="#3f3a26", sw=1.4))


def ranger_shield():
    """A quartered blue and green shield with sun, star and a red lightning bolt."""
    gold = "#e2cf4a"
    k_ = "M-29 -30 L-17 -34 L0 -30 L17 -34 L29 -30 C30 -8 24 20 0 37 C-24 20 -30 -8 -29 -30 Z"
    o = path(k_, "#2a6a44", stroke=gold, sw=2.4)
    o += path("M-29 -30 L-17 -34 L0 -30 L0 2 L-27.6 2 C-29 -8 -29.4 -18 -29 -30 Z", "#24448c") + path("M0 2 L27.6 2 C25 16 16 27 0 37 Z", "#24448c")
    o += line(0, -30, 0, 37, gold, 1) + line(-28, 2, 28, 2, gold, 1)
    o += star(-14, -14, 9.6, WHITE, .66, points=12) + circle(-14, -14, 4.4, "#24448c") + circle(-14, -14, 3.4, WHITE) + star(12, 15, 7.4, WHITE)
    o += path("M14 -25 L20 -24 L9 -8 L16 -6.6 L-18 17 L-3 .6 L-10 -.6 Z", "#d3202c", stroke=gold, sw=1.3)
    return o


def ranger_tab(w=58):
    """The curved black and gold RANGER tab, w wide."""
    s = w / 58
    o = path("M-29 -1 C-12 -11 12 -11 29 -1 L29 12 C12 3 -12 3 -29 12 Z", "#e6c62c", stroke=INK, sw=.9) + path("M-26.4 .4 C-11 -8 11 -8 26.4 .4 L26.4 8 C11 .6 -11 .6 -26.4 8 Z", INK)
    return g(o + arc_text("RANGER", 58.5, 0, 7.6, "#e6c62c", span=38, family=SANS, weight="900", cy=60.2), 0, 0, s)


# ------------------------------------------------------------------ academies

def _torch(x, y, h, flip=1):
    return g(rect(-1.7, 0, 3.4, h, "#f0cf3a", .6, stroke="#7a5a14", sw=.5) + rect(-3, -2.4, 6, 3, "#f0cf3a", .6, stroke="#7a5a14", sw=.5) +
             path("M-2.4 -2.4 C-4 -6 0 -7 -1 -10.6 C3 -8 4 -5 2.4 -2.4 Z", "#f4dc52", stroke="#7a5a14", sw=.5) +
             "".join(line(-1.7, 4 + i * 4, 1.7, 5.6 + i * 4, "#7a5a14", .5) for i in range(int(h / 4) - 1)), x, y, flip, 1)


def usna():
    """The Naval Academy's crest: a trident, a galley on a blue shield, two torches."""
    y, d = "#f0cf3a", "#6a4c12"
    o = line(48.6, 44, 48.6, 118, d, 3) + line(48.6, 44, 48.6, 118, y, 1.8)
    o += path("M43 42 L43.6 50 C44 52.6 53.2 52.6 53.6 50 L54.2 42 L51.8 44 L51 49 L49.8 49 L49.8 40 L48.6 36.6 L47.4 40 L47.4 49 L46.2 49 L45.4 44 Z", y, stroke=d, sw=.6)
    o += path("M37 55 C44 51.6 53 51.6 60 55 L59 60.6 C53 57.6 44 57.6 38 60.6 Z", y, stroke=d, sw=.6) + text(48.6, 58.2, "U. S.", 4.6, INK, "800", OLDSERIF)
    o += path("M36 65 C42 61 55 61 61 65 L61 68 L36 68 Z", y, stroke=d, sw=.6)
    for sx, body in ((-1, "NAVAL"), (1, "ACADEMY")):
        o += _torch(48.6 + sx * 17.4, 64, 38)
        o += path(f"M{48.6 + sx * 22} 70 C{48.6 + sx * 27} 72 {48.6 + sx * 28} 86 {48.6 + sx * 24} 96 L{48.6 + sx * 19.6} 94 C{48.6 + sx * 23} 86 {48.6 + sx * 22} 76 {48.6 + sx * 20} 72 Z",
                  y, stroke=d, sw=.6)
        o += g(text(0, 1.4, body, 3.6, INK, "800", OLDSERIF, fit=18), 48.6 + sx * 24.4, 83, 1, rotate=86 * sx)
    o += path("M36.6 67.6 L60.6 67.6 L60.6 88 C60.6 93 54 95 48.6 98 C43 95 36.6 93 36.6 88 Z", "#22366e", stroke=WHITE, sw=1.1)
    o += path("M42 73 L56 73 C54.4 77 54.4 80 56 83.4 L42 83.4 C43.6 80 43.6 77 42 73 Z", WHITE) + path("M39.6 85 L58 84 C57 88.6 54 89 48.6 89 C44 89 41 88.6 39.6 85 Z", WHITE)
    o += "".join(line(43 + i * 2.8, 87.4, 41.4 + i * 2.8, 91, WHITE, .6) for i in range(5))
    o += path("M30 92 L38 99 L36 103 L27 97 Z", y, stroke=d, sw=.6) + path("M67 92 L59 99 L61 103 L70 97 Z", y, stroke=d, sw=.6)
    o += path("M35 101 C44 104 53 104 62 101 L62 106.6 C53 109.4 44 109.4 35 106.6 Z", y, stroke=d, sw=.6) + text(48.6, 107, "SCIENTIA", 4.4, INK, "800", OLDSERIF, fit=22)
    return at(o, 48.6, 77)


def usma():
    """The Military Academy's arms: a dark eagle over a shield of stripes and a helmet."""
    red, dk = "#a83a38", "#5a1a1a"
    o = ""
    for s in (1, -1):
        o += g(path("M6 -14 L22 -16 L26 -10 L33 -11 L31 -4 L36 -1 L28 4 L22 0 L26 -6 L18 -7 L8 -4 Z", red, stroke=dk, sw=.7) + path("M22 -14 L24 -8 M30 -9 L27 -2", "none", stroke="#e8c0b0", sw=.7), 48.6, 72, s, 1)
    o += path("M28.6 72 L68.6 72 L68.6 84 C68.6 96 58 102.6 48.6 107 C39.2 102.6 28.6 96 28.6 84 Z", WHITE, stroke="#7a6a4a", sw=.8)
    o += "".join(path(d, "#d0504a") for d in ("M31.6 84 L35 84 L35 96.6 C32.6 93.4 31.6 89 31.6 84 Z", "M38.4 84 L41.8 84 L41.8 103 L38.4 100.4 Z", "M45.2 84 L48.6 84 L48.6 107 L45.2 105.4 Z",
                                              "M52 84 L55.4 84 L55.4 103.6 L52 105.4 Z", "M58.8 84 L62.2 84 L62.2 98.4 L58.8 101.4 Z", "M65.4 84 L68.6 84 C68.6 89 67.6 92 65.4 95 Z"))
    o += path("M28.6 70 L68.6 70 L68.6 83.6 L28.6 83.6 Z", "#2f5a80")
    ln = "M4 -10 C10 -20 22 -24 38 -26 C34 -20 30 -17 26 -15 C28 -14 26 -11 22 -10 C22 -7 18 -5 14 -4 C12 1 8 4 4 5 Z"
    o += g(path(ln, "#33463c", stroke="#121a16", sw=.8) + g(path(ln, "#33463c", stroke="#121a16", sw=.8), s=-1, sy=1) +
           path("M7 -8 C14 -15 22 -19 33 -23 M8 -3 C14 -9 20 -13 27 -15 M-7 -8 C-14 -15 -22 -19 -33 -23 M-8 -3 C-14 -9 -20 -13 -27 -15", "none", stroke="#7a9484", sw=.7) +
           path("M-6 -8 C-7 2 -4 8 0 12 C4 8 7 2 6 -8 Z", "#3c5246", stroke="#121a16", sw=.8) + path("M-3 -8 C-4 -14 -2 -18 1 -18 C4 -18 5 -15 4.4 -8 Z", "#f3f4f2", stroke="#121a16", sw=.6) +
           path("M3.6 -16 L7.4 -13.4 L3.8 -12.6 Z", "#e0a83a"), 48.6, 72)
    o += path("M37 92 C36 82 42 76 50 77 C58 78 62 84 60 90 C57 90 55 92 55 96 L50 95 C48 92 45 91 43 94 Z", "#d8b04a", stroke="#6a4c14", sw=.8)
    o += path("M43 80 C48 74 58 75 62 83", "none", stroke="#8a6a1c", sw=2) + path("M44 88 L53 88", "none", stroke="#6a4c14", sw=1) + line(34, 76, 62, 99, "#c9a24a", 1.2)
    return at(o, 48.6, 76)


def usafa(stars=INK):
    """The Air Force Academy's arms: an eagle on a cloud over a black and blue shield, a motto and a ring of stars."""
    o = "".join(star(49 + 37.6 * math.cos(math.radians(a)), 77 + 37.6 * math.sin(math.radians(a)), 2.7, WHITE if stars == INK else stars, stroke=stars, sw=.6)
                for a in (-90, -66, -114, -42, -138, -18, -162, 4, 176, 26, 154, 46, 134))
    o += "".join(circle(x, y, r, "#e3f1fa") for x, y, r in ((40, 56, 6), (49, 51, 8), (58, 56, 6), (41, 64, 5), (57, 64, 5), (49, 62, 8)))
    ln = "M3 -4 C8 -12 16 -13 25 -15 C24 -11 21 -9 18 -8 C19 -6 16 -4 13 -4 C12 -1 8 1 4 3 Z"
    o += g(path(ln, "#8a5230", stroke="#4a2a14", sw=.6) + g(path(ln, "#8a5230", stroke="#4a2a14", sw=.6), s=-1, sy=1) + path("M-4 -4 C-5 3 -3 8 0 11 C3 8 5 3 4 -4 Z", "#7a4526", stroke="#4a2a14", sw=.6) +
           path("M-2.4 -3 C-3 -8 -1 -10.4 1 -10.4 C3.4 -10 3.6 -7 3 -3 Z", WHITE, stroke="#4a2a14", sw=.5) + path("M3 -8.6 L6 -6.6 L3 -6 Z", "#f0b428"), 49, 62)
    sh = "M34 73 L64 73 L67 76 L63.6 83 L64.6 101 C60 104 54 106 49 110 C44 106 38 104 33.4 101 L34.4 83 L31 76 Z"
    o += path(sh, "#5aa6cc", stroke="#3a4048", sw=1) + path("M34 73 L64 73 L67 76 L63.6 83 L63.6 85.6 L34.4 85.6 L34.4 83 L31 76 Z", "#16151b")
    o += star(49, 79.4, 3.6, WHITE, .2, points=8)
    o += path("M33.8 94 C37 90 39 97 42 93 C44 90 46 97 49 93 C52 90 54 97 56.6 93 C59 90 61 97 64.2 94 L64.6 101 C60 104 54 106 49 110 C44 106 38 104 33.4 101 Z", WHITE)
    o += path("M41 90 L43 101 L39 100 Z", "#1c1b20") + path("M57 90 L59 100 L55 101 Z", "#1c1b20")
    o += path("M29 95 C34 104 42 106 49 112 C56 106 64 104 69 95 L72.6 98 C68 108 57 111 49 118 C41 111 30 108 25.4 98 Z", "#f2e3a4", stroke="#a07a24", sw=.7)
    return at(o, 49, 79)


def _ring(ring, words, inner=70, field=WHITE, edge=WHITE, size=16.4, ink=WHITE, family=SANS):
    o = circle(0, 0, 100, ring) + circle(0, 0, inner, field, stroke=edge, sw=2)
    for body, mid, span, inside in words:
        o += arc_text(body, 81 if not inside else 80, mid, size, ink, span=span, family=family, weight="800", inside=inside)
    return o


def uscga():
    """The Coast Guard Academy's seal: a rope edge, an eagle and an anchor shield, radius 40."""
    b, y = "#1b4298", "#f4e02c"
    o = circle(0, 0, 100, WHITE) + ins.rope(94, y, b, 11, 40) + circle(0, 0, 88, b) + circle(0, 0, 60, WHITE)
    o += arc_text("UNITED STATES COAST GUARD ACADEMY", 67, 0, 17, WHITE, span=310, family=SANS, weight="800") + star(0, 75, 7, WHITE)
    o += g(ins.eagle_up(y, b, y, y, shield=False), 0, -22, .62)
    for s in (-1, 1):
        o += path(f"M{s * 34} -34 L{s * 34} -4 M{s * 29} -32 L{s * 29} -22 L{s * 39} -22 L{s * 39} -32", "none", stroke="#b89c14", sw=2.6)
    o += path("M-38 2 L38 2 L34 22 C32 36 14 40 0 48 C-14 40 -32 36 -34 22 Z", b)
    o += line(0, 6, 0, 40, y, 4) + line(-14, 12, 14, 12, y, 4) + path("M-22 26 C-18 40 18 40 22 26", "none", stroke=y, sw=5) + rect(-13, 18, 26, 14, WHITE, 1, stroke=b, sw=1) + text(0, 29, "1876", 10, b, "800", OLDSERIF)
    return g(o, s=.4)


def usmma():
    """The Merchant Marine Academy's seal: an eagle, laurels and an anchor shield, radius 40."""
    b = "#1b4298"
    o = circle(0, 0, 100, INK) + circle(0, 0, 98, WHITE) + circle(0, 0, 94, b) + circle(0, 0, 69, WHITE)
    o += arc_text("UNITED STATES MERCHANT MARINE ACADEMY", 75, 0, 15, WHITE, span=232, family=SANS, weight="800")
    o += arc_text("KINGS POINT", 75, 180, 15, WHITE, span=66, family=SANS, weight="800", inside=True) + star(-66, 48, 6.4, WHITE) + star(66, 48, 6.4, WHITE)
    for s in (-1, 1):
        for i in range(5):
            o += ellipse(s * (46 - abs(i - 2) * 2.4), 30 - i * 13, 11, 5, "#e0cb62", rotate=-62 * s + i * 7 * s)
        o += path(f"M{s * 26} 34 C{s * 52} 30 {s * 56} -10 {s * 38} -28", "none", stroke="#8f7a24", sw=1.4)
    o += path("M-24 -12 L24 -12 L24 18 C24 28 8 32 0 38 C-8 32 -24 28 -24 18 Z", WHITE, stroke="#5a5a62", sw=1.4) + "".join(rect(x, 0, 4.6, 26, "#d8283c") for x in (-20, -10.8, 6.2, 15.4)) + rect(-24, -12, 48, 12, b)
    o += path("M0 -10 L0 26 M-9 -4 L9 -4 M-14 14 C-10 28 10 28 14 14", "none", stroke="#d8b53a", sw=4)
    o += g(ins.eagle_up("#9a8658", "#3c3220", "#e9e2cc", "#d8a83a", shield=False), 0, -34, .62)
    o += path("M-36 36 C-14 44 14 44 36 36 L36 46 C14 54 -14 54 -36 46 Z", WHITE, stroke="#5a5a62", sw=1.2) + text(0, 50, "ACTA NON VERBA", 8, b, "800", SANS, fit=56) + text(0, 64, "1943", 12, b, "800", SANS)
    return g(o, s=.4)


# ------------------------------------------------------------------ figures and badges

def minuteman(hat=INK, skin="#f2b89c", coat="#c79a76", vest="#1d459c", legs="#8f4a14", ink=INK):
    """The militiaman at his plough, musket in hand, about 40 wide and 82 tall."""
    o = path("M19 119.6 L30 116 L44 113 L56 113 L65 118 L68 119.6 Z", ink)
    # the plough behind him
    o += path("M27 109 L54 100 L55 104 L31 111 L28.6 113.4 Z", legs, stroke=ink, sw=.9) + blob("51,112! 52,100 51.6,94 55,91.6 59.6,90! 60.4,92 56,94 54.8,97 56,101 58.6,115! 53,115!", legs, stroke=ink, sw=.9)
    # breeches and gaiters
    o += blob("37,80 48,80 45,88 41.6,97 38,107 36,115! 29.6,115! 32,108 34,98 34.4,88", legs, stroke=ink, sw=1.1)
    o += blob("45,78 53,77 54,88 51.4,98 52,107 54,114.6! 44,114.6! 45,106 44.6,95 45,86", legs, stroke=ink, sw=1.1)
    o += pen("37,89 41,90", ink, 1) + pen("46,91 51,90", ink, 1) + "".join(pen(f"{r1(35.4 - i * .8)},{r1(95 + i * 3)} {r1(39 - i * .9)},{r1(96 + i * 3)}", ink, .6) + pen(f"46.6,{r1(94 + i * 3.2)} 50,{r1(95 + i * 3.2)}", ink, .6) for i in range(6))
    # coat, waistcoat, far sleeve
    o += blob("40,51 46,53 50,53.6 52.6,59 53,70 54,79 51,80! 44,77 38,79! 38,66", vest, stroke=ink, sw=1.1)
    o += pen("46,54 47.6,64 46,76", ink, .7) + pen("42,58 44,61 43,65", ink, .6) + pen("49,60 48.4,64", ink, .6) + "".join(circle(47.8, y, .5, ink) for y in (58, 62, 66, 70))
    # near arm: sleeve, cuff, forearm crossing to the musket
    o += blob("38.6,51.4 41,52.6 39.6,59 37,65! 31,65! 32,59 34,54", coat, stroke=ink, sw=1.1) + pen("36,55 34.6,60", ink, .6)
    o += blob("31.4,65.4 36.6,65.4 38,69 43,73.6 44,76 41.6,77.6 37,75 33,70.6", skin, stroke=ink, sw=.9)
    o += path("M38.6 51.2 L46.4 53 L47 51 L42 48.6 Z", coat, stroke=ink, sw=.8)
    # musket: barrel over the shoulder side, stock at the hip
    o += line(37, 84.6, 63.6, 46, ink, 2.6) + line(38.6, 81.6, 62.6, 47, "#eef0f4", .8) + path("M35.6 81 L39.4 84.4 L33 97 L29.4 95 Z", legs, stroke=ink, sw=.9)
    o += circle(43, 75.6, 2, skin, stroke=ink, sw=.7) + pen("41,75 43,77", ink, .5)
    # head: grey queue, face turned right, cocked hat
    o += blob("40.4,41 45,40.4 48.4,41 49.2,44 50,46.4! 49,47 49.2,49 47.4,50.6 45.8,50 45.8,52.4 42.4,50 41.4,46", skin, stroke=ink, sw=.8)
    o += pen("46.8,43.8 48.6,43.8", ink, .7) + pen("47.6,48 48.8,48", ink, .5) + blob("39.4,41 42.6,40.6 43.4,43 42.4,46.6 40,47.4", "#e9ebee", stroke=ink, sw=.6)
    o += blob("38.4,47 38,41.6 40,38.4 44,37 49,37.6 51.6,40.6 51,44.6 49.6,46! 49.4,42 47,40.8 42,41.2 40,44", hat) + pen("40.6,39.8 45,38.4 49.4,39.4", vest, 1)
    return at(o, 41, 78)


def crossed_anchors(c=INK, shield=("#111318", "#c8203c"), paper=WHITE, words=True):
    """The Coast Guard's crossed anchors behind a ring, line work about 66 wide."""
    a = ""
    for s in (1, -1):
        a += g(path("M-2.6 -40 L2.6 -40 L2.6 30 C10 29 14 25 15.6 19 L12.4 20.6 L18 12.6 L21 22 L18.4 21 C16 32 8 37 0 41 C-8 37 -16 32 -18.4 21 L-21 22 L-18 12.6 L-12.4 20.6 L-15.6 19 C-14 25 -10 29 -2.6 30 Z",
                    paper, stroke=c, sw=1.2) + path("M-11 -33 L11 -33 L11 -28.6 L-11 -28.6 Z", paper, stroke=c, sw=1.1) + circle(0, -42, 4, paper, stroke=c, sw=1.4), 0, 0, .88, rotate=42 * s)
    a += circle(0, 0, 21.4, paper, stroke=c, sw=1.1) + circle(0, 0, 11.6, paper, stroke=c, sw=1)
    if words:
        a += arc_text("UNITED STATES COAST GUARD", 14.2, 0, 4.8, c, span=256, family=SANS, weight="800") + arc_text("1790", 14, 180, 4.8, c, span=40, family=SANS, weight="800", inside=True)
    a += path("M-7 -6.6 C-4 -5.4 4 -5.4 7 -6.6 L7.4 2 C7 6 3 7.6 0 9 C-3 7.6 -7 6 -7.4 2 Z", paper, stroke=c, sw=.7) + path("M-7 -6.6 C-4 -5.4 4 -5.4 7 -6.6 L7.2 -1.4 L-7.2 -1.4 Z", shield[0])
    a += "".join(rect(x, -1.2, 1.5, 7.4 - abs(x + .7) * .45, shield[1]) for x in (-6.2, -3.4, -.7, 2, 4.8))
    return a


# ------------------------------------------------------------------ medals not in insignia.py

def _coin(body="", c=BRZ, dk=BRZ_D, lt=BRZ_L, y=46, r=15.6):
    """A plain struck disc hanging from a ring, with a device on it."""
    return _loop(28.6, c, dk) + disc(y, r, c, dk, lt) + body


def _m_aerial():
    o = _coin(y=47, r=15.6) + "".join(star(r1(13.2 * math.cos(math.radians(a))), r1(47 + 13.2 * math.sin(math.radians(a))), .9, BRZ_L) for a in range(-160, -10, 15))
    o += path("M-12 60 L12 36 M12 60 L-12 36", "none", stroke=BRZ_D, sw=1.1) + _small_eagle(47, 1.7, BRZ_L, BRZ_D)
    return o + path("M-9 56 L9 56 L11 61.6 L-11 61.6 Z", BRZ, stroke=BRZ_D, sw=.6)


RIBBON = {
    "aerial_achievement": _mirror([("#17161a", 3), ("#f4d62c", 3)], [("#6aa6d4", 15)]),
}
MEDALS = {
    "aerial_achievement": _m_aerial,
}


def medal(name, x, y, s=1, ribbon=None):
    """A medal by name: ours if it is in MEDALS, otherwise the one in insignia.py."""
    if name not in MEDALS:
        return ins.medal(name, x, y, s, ribbon)
    return g(ins.ribbon(RIBBON[ribbon or name], 27, 0, 18, 6, 27) + MEDALS[name](), x, y, s)
