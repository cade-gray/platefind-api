"""My Plates' team, club and charity designs for Texas. Team and club marks are
generic: plain letters and stars in the team colours, and animals, people and
objects drawn from scratch."""

import math
import random

import shapes as sh
from insignia import arc_text
from kit import SANS, circle, ellipse, g, line, path, poly, rect
from tx import INK, SILVER, blob, clip, flag_map, head, inside, num, pen, state, tx, words
from tx_college import small_caps as caps_line
from tx_myplates import PRINT, bands, bevel, lettered_star, reg, sheet, track, wide

BRIGHT = "#eef1f7"    # the brighter sheet
W = "#e6eaf0"


def mirror(body, cx):
    return body + f'<g transform="translate({2 * cx} 0) scale(-1 1)">{body}</g>'


def dallas_star(cx, cy, r, c, w):
    """A star with a pale line running inside its edge."""
    return reg(cx, cy, r, c) + reg(cx, cy + r * .01, round(r * .8, 2), w) + reg(cx, cy + r * .015, round(r * .66, 2), c)


# ------------------------------------------------------------------ teams

@tx("Dallas Cowboys")
def cowboys(k):
    n = "#002a5a"
    sheet(k)
    k.add(inside(k, rect(78.6, 0, 230, 150, n)), dallas_star(43.6, 81, 32.4, n, SILVER), head((93.7, 11.4, 189.3, 35), W, "slab"))
    num(k, 6, 184.4, 51, "#d9dade")
    k.over(words("DALLAS COWBOYS", 84.4, 222.6, 136, 11.8, W, "slab", stroke=W, sw=.7))


@tx("Dallas Cowboys - Silver")
def cowboys_silver(k):
    n = "#062a5a"
    sheet(k, BRIGHT)
    bands(k, (0, 36.6, "#8d9093"), (113.4, 150, n), (125.4, 129, BRIGHT))
    k.add(rect(90, 114, 119, 28, n), dallas_star(50, 79, 34, n, BRIGHT), head((100, 13.6, 194, 29.6), n, "square", stroke=BRIGHT, sw=1.4), head((100, 13.6, 194, 29.6), n, "square"),
          state(255, 11, 25, n, stroke=BRIGHT, sw=5), state(255, 11, 25, n))
    num(k, 6, 188, 48.6, "#000000")
    k.over(words("COWBOYS", 95, 204, 137.4, 15.4, BRIGHT, "slab", stroke=BRIGHT, sw=1))


@tx("Dallas Cowboys - Star")
def cowboys_star(k):
    n = "#062a5a"
    sheet(k, BRIGHT)
    bands(k, (0, 39.4, n), (119.6, 150, n))
    k.add(*(reg(x, 24, 15, W) + reg(x, 24.1, 13, n) + reg(x, 24.2, 10.8, W) + reg(x, 24.3, 9.3, n) for x in (31.4, 266.6)), head((98.6, 11.4, 201.4, 35.4), W, "slab"))
    num(k, 8, 148.1, 48.6, "#000000")
    k.over(words("DALLAS COWBOYS", 80.7, 219.4, 137, 12, W, "slab", stroke=W, sw=.7))


@tx("Dallas Stars")
def stars(k):
    gr, w, m, d, b = "#00803f", "#e4e8ed", "#a9afb7", "#7d838b", "#1d1b1c"
    sheet(k, b)
    bands(k, (118.6, 122, SILVER), (122, 150, gr))
    k.add(head((73.4, 11.4, 221.4, 36.6), w, "slab"), state(253.4, 10.6, 31, w))
    s = .7
    k.add(g(clip(k, "M27.7 0H50.6V17.1L56 20L62 21.5L58 40L36 78L25 66L16 60L13 52L0 40V39.6H27.3Z", rect(-2, -2, 66, 90, gr)), 9.5, 41, s), g(state(0, 0, 100, "none", stroke=d, sw=6, join="round") + state(0, 0, 100, "none", stroke=w, sw=3, join="round"), 9.5, 41, s))
    pts = [(50, 57), (55, 71.6), (74, 72.6), (59.6, 82), (56, 99), (43, 89), (27, 99), (33, 83), (23.6, 72.6), (41, 71.4)]
    cx, cy = 47, 80
    k.add(poly(pts, b, stroke=b, sw=4), "".join(poly([(cx, cy), pts[i], pts[(i + 1) % 10]], w if i % 2 else m) for i in range(10)))
    D = "M36 68.4H56C64.6 68.4 65 76 60.6 82.6C57 88.4 52 91 45 91H23.6Z"
    hole = "M42.6 74.4H54C57.4 74.4 57.4 78 55 81.4C52.6 84.6 50 85.4 46.4 85.4H35.6Z"
    k.add(path(D, b, stroke=b, sw=3.4), path(D + hole, w).replace("<path ", '<path fill-rule="evenodd" ', 1), path("M42.6 74.4L35.6 85.4L31.6 88.4L39.6 71.4ZM54 74.4C57.4 74.4 57.4 78 55 81.4L58.4 82.6C62 77 61.6 71.6 56 71.4Z", m), path("M23.6 91H45C52 91 57 88.4 60.6 82.6L58.6 82C55.6 86.6 51.6 88.6 45 88.6H28Z", d))
    num(k, 6, 184.4, 49.8, "#d9dade")
    slant = lambda t, x, y: f'<g transform="translate({x} {y}) skewX(-14)">{t}</g>'
    k.over(slant(words("DALLAS", -26, 26, 0, 5, W, "black"), 150, 130), slant(words("STARS", -39, 39, 0, 10, "#0b4a28", "black", stroke="#0b4a28", sw=2), 147.6, 141.4), slant(words("STARS", -39, 39, 0, 10, W, "black"), 147, 141))


def bull(line_, fill, horn, spot, ew=2.4):
    """A bull's head turned to the right, one horn in colour, with a star for its eye."""
    left = "42.4,45! 34,42 22,43 14.6,50 12.6,59 15,67 20,72.6! 15.4,75.6! 24,81 27.6,90 27.4,98.6! 21.4,100! 30,103 42,105! 45,96 52,87 55,79 56,71.6! 44,69 35,63 30.6,56 32,49 42.4,45!"
    right = "56,71.6! 65,70.4 72.6,65 72,59 66.4,54.6! 75,56.4 81.4,63 81,72 74,79 63,84 55,91 48,100 42,105! 45,96 52,87 55,79 56,71.6!"
    return blob(left, fill, stroke=line_, sw=ew, join="round") + blob(right, horn, stroke=line_, sw=ew, join="round") + reg(39.6, 81, 6.8, spot, rot=-78)


@tx("Houston Texans")
def texans(k):
    n, r = "#04040f", "#c8142c"
    sheet(k, n)
    bands(k, (119.4, 150, SILVER))
    k.add(bull(W, n, r, W), head((81.7, 13.7, 217, 29.4), PRINT, "square"), state(253.6, 14, 28, PRINT))
    num(k, 6, 184.4, 46.2, "#d9dade")
    k.over(wide("HOUSTON", 105.6, 193, 130.4, 7.6, r, 2.3, 2.6), wide("TEXANS", 105.6, 193, 140.8, 7.6, "#0a0a18", 2.3, 2.6))


def h_town(design, raised, n, cx, title, y=51):
    @tx(design)
    def paint(k):
        b, r = "#0b74b4", "#d02236"
        sheet(k, "#020203")
        bands(k, (120, 122.4, b), (122.4, 150, SILVER))
        k.add(g(bull(b, "#05061c", "#05061c", r, 3.6), 14.6, 47.4, .49), state(20.4, 17.4, 26.6, b), bevel(title, "#f1f3f6", dark="#8d949c") if raised else head(title, PRINT, "square"))
        H = ("M0 1L4 0L8.4 1.6L7 4V10L13 8.6V4L11.6 1.4L16.6 0L20 2L18 4.6V20L21 23.4L16.4 26L12.4 23.4L13 20V12L7 13.4V20L8.6 23L4 26L-1 23.4L2 20V14L-.8 12.4L2 10.4V4.6Z")
        k.add(g(path(H, r, stroke=r, sw=2.6, join="round") + path(H, b, stroke="#041a34", sw=.8, join="round") + path("M4 3V22M15.6 3V22", "none", stroke="#6db4e4", sw=.8), 257.4, 15), reg(280.6, 28.4, 3, r))
        num(k, n, cx, y, "#d5dbe1")
        k.over(wide("H*TOWN", 99.4, 202.6, 138.8, 10.4, b, 3.6, 3.2, starred=b))
    return paint


h_town("Houston Texans H-Town Embossed", True, 7, 177.1, (89, 16.7, 214.3, 37.3))
h_town("Houston Texans H-Town", False, 7, 167.5, (81.3, 14.7, 219, 30.4), 49.8)


@tx("Austin FC")
def austin(k):
    gr, b = "#0fa24b", "#020203"
    sheet(k, b)
    bands(k, (123.4, 150, SILVER))
    sh = "M13.4 32H79V83C79 104 66 113 46.2 117.6C26.4 113 13.4 104 13.4 83Z"
    k.add(path(sh, b, stroke=gr, sw=1.7), path("M17.4 36H75V82.6C75 101 63.6 109 46.2 113.4C28.8 109 17.4 101 17.4 82.6Z", "none", stroke=gr, sw=1.6), line(17.4, 54, 75, 54, gr, 1.6, cap="butt"), words("AUSTIN", 22, 70.4, 49.8, 9.6, W, "narrow"))
    half = "".join(pen(p, gr, sw) for p, sw in (("45,94 45,84 42.6,78 36,75.4 29,76 24.4,73.6", 2.3), ("44.8,84 43,74 38,68.6 31,66 28.6,62.6", 2.1), ("45.4,80 44.6,71 41.4,65 40.8,60.4", 2), ("41,77 36,81.6 28,82.6 24.6,81", 1.7), ("34,75.6 30,71.6 24.6,69.6", 1.5), ("38.6,69 36.4,64.4 36.6,60.6", 1.4), ("44,87 38,87.4 33,86", 1.4), ("44.4,72 46,67", 1.4)))
    leaf = lambda x, y, a: g(path("M0 0C-1.3 -1.2 -1.3 -3 0 -4.2C1.3 -3 1.3 -1.2 0 0Z", gr), x, y, 1, rotate=a)
    half += "".join(leaf(*q) for q in ((26.6, 74.8, -150), (28.6, 76, -20), (31, 72.4, -10), (27.4, 70.4, -140), (32.4, 66.6, -130), (32, 66.2, 0), (37.6, 66, -80), (42, 66, 30), (41.4, 63, -60), (31, 82.4, -20), (28.6, 82.6, 200), (35.6, 81.6, 170), (36.6, 87, 180), (34, 75.8, 200)))
    roots = blob("46.2,92! 43.6,92! 42.6,98 38,103 31,106.4! 38,110.6 46.2,113!", gr) + pen("43,92 40,98.6 33,102.6 24,102.4", gr, 2.2) + pen("44.6,99 41,105 36.4,108.4", b, 1)
    k.add(mirror(half + roots, 46.2), path("M46.2 102L43.4 114H49Z", b), words("F", 32.6, 37.4, 97.6, 6.8, gr, "narrow"), words("C", 55.4, 60.6, 97.6, 6.8, gr, "narrow"))
    k.add(head((79.4, 12.3, 219.7, 38), PRINT), state(250, 12, 31, gr, stroke=W, sw=3), state(250, 12, 31, gr))
    num(k, 6, 184.4, 49.8, "#d9dade")
    k.over(words("AUSTIN FC", 105, 192, 137.6, 11.4, gr, "narrow", weight="900", stroke=gr, sw=.4))


def horse_ball(k, ring, ball, navy="#071a2a"):
    """A white horse's head and mane in front of a basketball, about 68 across, centred on (47.6, 79)."""
    gy = "#a9b3bc"
    o = circle(47.6, 79, 34, ring) + circle(47.6, 79, 32.6, navy)
    b = circle(47.6, 79, 28.6, ball) + pen("52,52 56,64 57,80 53,106", navy, 1.9) + pen("44,62 58,63 72,60 78,57", navy, 1.9) + pen("50,58 62,70 72,84 75,100", navy, 1.9) + pen("46,68 58,80 64,94 63,108", navy, 1.9)
    o += clip(k, "M46 48C70 48 78 66 78 79C78 96 66 108 48 108L52 96L49 80Z", b)
    o += path("M46 45.6C24 48 14 64 14.6 80C15.4 98 30 110 47 111.4C58 112 70 106 76 96C66 104 54 106 44 103C52 101 56 96 55 90L51.4 76L55.6 70L50 62L52 54Z", navy)
    # mane, in locks falling behind the face
    o += "".join(blob(p, c) for p, c in (("40,49! 28,54 20,66 18.4,80! 23,70 30,60 40,54!", gy), ("38,55! 28,62 21.6,76 21,90! 26,80 31,70 38,62!", W), ("34,66! 27,76 25,88 27,100! 29.4,90 32,82 36,74!", gy), ("33,78! 30,88 31,98 36,105! 35,96 36,90 38,84!", W), ("20,86! 22,98 32,106 46,108.6 58,107! 44,105 32,99 24,90!", W)))
    o += blob("41,53! 42.6,48 46,43.6! 47.4,48 46,53 48,58! 51.4,62 52,68 50.6,74 51.6,82 54,90 54.4,95 51,99 46.4,100 42.6,97 40.4,90 37.4,82 34.6,74 34.4,66 36.4,59!", W)
    o += blob("46,53! 50,52 53.6,49! 53,55 50.6,60! 48,58!", gy) + blob("44.4,60! 45,70 44,80 46.6,90! 42.6,84 40.6,74 41.4,65!", gy)
    o += blob("36.6,69! 39,66.6 43,67.6 44,70.4! 41,71.6 38,71.4!", navy) + circle(40.8, 69.2, .8, W) + blob("50.6,69! 52.4,68 53,70! 52,71.2 50.8,71!", navy)
    o += blob("44.6,94! 45.6,91.4 48,92.4 47.6,95.2!", navy) + blob("52.4,92.6! 53.6,91.4 54,93.6!", navy) + pen("45.4,98.4 49,97.6 52.6,97.4", navy, .9) + pen("43,49.6 45,46.8", navy, .7)
    return o + blob("41,53! 45,56 48,62 47.6,67! 44,62 40.6,60 38,62!", navy) + blob("41,51.6! 45,55 46.6,60! 42.6,57.4 38,57!", W)


def mavericks(design, bg, title, chart, y, ink, tag, face="sans"):
    @tx(design)
    def paint(k):
        sheet(k, bg)
        bands(k, (117.4, 150, SILVER))
        k.add(horse_ball(k, W if bg[1] == "0" and bg != "#0067b0" else "#0a1420", "#0b63b0"), head(title, W, "slab"), chart(k))
        num(k, 6, 184.4, y, ink)
        k.over(tag)
    return paint


mavericks("Dallas Mavericks", "#020203", (97.3, 13.4, 203, 32), lambda k: state(255, 14, 27.4, W), 47.4, "#d9dade", words("DALLAS MAVERICKS", 78, 222, 136.6, 9, "#141416", "sans", weight="800"))
mavericks("Dallas Mavericks Crossover", "#0067b0", (93.7, 11.3, 205.7, 30.4), lambda k: flag_map(k, 258.4, 11, 25, "#ffffff"), 47.4, "#ecf1f5", words("DALLAS MAVERICKS", 98.7, 203, 137.6, 15.4, "#0666ae", "narrow", weight="900", stroke="#0666ae", sw=.5))


@tx("Houston Rockets")
def rockets(k):
    r, b = "#ce1141", "#1c1a1d"
    sheet(k, b)
    bands(k, (118.4, 150, SILVER))
    ring = dict(stroke=r)
    k.add(path("M14 72C16 64 80 64 82 72", "none", sw=3, **ring))
    R = "M33.4 39C34.6 34 36.6 30 38 27C39.6 30 41 34.6 41.4 38.4H49C62 38.4 62.6 53 50.6 55C54.6 56 56.4 58 56.4 63V94H50.6V63C50.6 59 48.6 57.6 45 57.4H42V96H34V41.4H24C27 39.6 30 39 33.4 39Z M42 41.6V54.4H46C54 54 54 42 46.6 41.6Z"
    streak = "".join(path(f"M{x} {y0}H{x + w}L{x + w * .7:.1f} {y1}H{x + w * .4:.1f}Z", c) for x, w, y0, y1, c in ((34, 2.2, 90, 98, r), (36.8, 2, 90, 102, r), (39.6, 2.4, 90, 105, r), (50.6, 1.8, 92, 105, r), (52.8, 1.6, 92, 110, r), (54.6, 1.9, 92, 114, r)))
    k.add(g(path(R, W).replace("<path ", '<path fill-rule="evenodd" ', 1), -.9, .4), g(streak, -.8, .6, opacity=.9).replace(r, W), streak, path(R, r).replace("<path ", '<path fill-rule="evenodd" ', 1))
    k.add(path("M14 72C17 82.4 79 82.4 82 72", "none", stroke=W, sw=5.4), path("M14 71.6C17 81.4 79 81.4 82 71.6", "none", sw=4.4, **ring), path("M14 72C14.6 69 20 67 33.4 66", "none", sw=3, **ring), path("M82 72C81.4 69 76 67 57 66", "none", sw=3, **ring))
    k.add(head((93.7, 13, 211.7, 38.3), W), state(255, 13.6, 26, W))
    num(k, 6, 184.4, 47.4, "#d9dade")
    k.over(words("HOUSTON ROCKETS", 94, 205, 135.6, 10.6, "#ae1e42", "narrow", stroke="#ae1e42", sw=.4))


@tx("San Antonio Spurs")
def spurs(k):
    b, dk, w, m = "#1c1a1d", "#0a1a20", W, "#b8c0c8"
    t, p, o = "#12a99c", "#e8487c", "#ea8428"
    sheet(k, b)
    bands(k, (123, 150, SILVER))
    zig = "M0 -12L3 -9L7 -11L7.6 -7L11.6 -6.4L10.4 -3L13 0L10.4 3L11.6 6.4L7.6 7L7 11L3 9L0 12L-3 9L-7 11L-7.6 7L-11.6 6.4L-10.4 3L-13 0L-10.4 -3L-11.6 -6.4L-7.6 -7L-7 -11L-3 -9Z M-5 -5V5H5V-5Z"
    diamond = lambda x, y, s, a: g(path(zig, o).replace("<path ", '<path fill-rule="evenodd" ', 1), x, y, s, rotate=a)
    kite = lambda x, y, a, c, s=1: g(path("M-9 -8L-2 -5L0 -9L2 -5L9 -8L5 0L3 9L0 5L-3 9L-5 0Z", c), x, y, s, rotate=a)
    k.add(inside(k, diamond(18.6, 24, 1.05, 12) + kite(37, 11, 170, p) + kite(40.6, 32, 30, t) + diamond(255, 21.6, 1.1, -12) + kite(279, 11, -20, t) + kite(281, 30, 160, p)))
    k.add(*(path(f"M19 {86 + 6 * i}L84 {71.6 + 6 * i}V{77.6 + 6 * i}L19 {92 + 6 * i}Z", c) for i, c in enumerate((t, p, o))))
    fork = "M44.6 53H56V72L45 88H57L68.4 66L72.6 53H84V72L68 100.6H52L44 111L37 105L42 100.6H29L25 93.6L39.6 70V63Z"
    rowel = "M31.6 137L27.4 124.6L16.4 131L22.6 120L11 113.4L24.6 112.4L23.6 100L32 108.6L42 97L41.6 111.4L53.6 111L43.6 119L49.6 129.6L37 124.6Z"
    k.add(path(fork, dk, stroke=w, sw=3, join="round"), path(rowel, dk, stroke=w, sw=3, join="round"), path(fork, dk), path(rowel, dk))
    k.add(path("M46.6 57.4H52L49.6 62.6H44.4ZM43.6 65.4H49V70H43Z", m), path("M43 72.6H48.6L36.4 91H60.6L71.6 72.6H76.4L62.6 95.4H45L36 113.6L34.4 112L39.6 95.4H29.6Z", m), path("M75 57.4H80.2L77.8 62.6H72.6ZM72 65.4H77.4V70H71.4Z", m), path("M31.6 129L29.6 120.6L21.6 122.6L27.4 117L22 112.6L29 113L30 106.6L33.6 112.4L40 109L37.6 115.6L44 118L37 119.6L38.4 126L33.4 121Z", m), circle(31.8, 117.4, 2.2, dk))
    k.add(head((80, 14.7, 220, 40), W, "square"))
    num(k, 6, 184.4, 51, "#ecf1f5")
    k.over(wide("SAN ANTONIO SPURS", 79.4, 223, 138, 8.4, INK, 2.1, 3))


@tx("Texas Rangers")
def rangers(k):
    n, r = "#1e2d64", "#b3202e"
    sheet(k, n)
    bands(k, (121.4, 150, SILVER))
    T = "M14.4 47H68.8V67.4H62.4C62 58 58 54.6 47.4 54.6V71L50.4 75.6L47.4 80V97.6C47.4 100 49 100.8 54.6 100.8V108.8H28.8V100.8C34.4 100.8 36 100 36 97.6V80L33 75.6L36 71V54.6C25.4 54.6 21 58 20.8 67.4H14.4Z"
    k.add(*(g(path(T, r), round(.5 * i, 2), round(.48 * i, 2)) for i in range(4, 12)), path(T, n, stroke=n, sw=3), g(path(T, n), 1.2, 1.1), path(T, W))
    tl = lambda c, **kw: "".join(words(t, x, x + w, 32.6, 17.4, c, "georgia", **kw) for t, x, w in (("T", 82, 17), ("E", 112, 15.6), ("X", 140.6, 19.6), ("A", 173, 20), ("S", 206, 13.4)))
    k.add(tl(r, stroke=r, sw=2.6), tl(n, stroke=n, sw=1.1), tl(W))
    k.add(g(path("M0 3C8 -1 14 3 22 1L25 16C17 18 11 14 3 18Z", W, stroke="#9aa3ae", sw=1) + path("M0 3C4 1 7 1 10 1.6L13 15.4C10 14.6 6 16 3 18Z", "#1e2d64") + path("M11.6 8.6C16 9.4 19 9.2 23.4 8.4L25 16C20 17 17 16 13 15.4Z", r) + reg(6.6, 9.4, 3.4, W), 255, 14.6, 1.02))
    num(k, 6, 184.4, 49.8, "#d9dade")
    k.over(words("RANGERS", 99.6, 200.6, 139.6, 14.6, r, "georgia", stroke=r, sw=2.2), words("RANGERS", 99.6, 200.6, 139.6, 14.6, W, "georgia", stroke=W, sw=1), words("RANGERS", 99.6, 200.6, 139.6, 14.6, n, "georgia"))


# ------------------------------------------------------------------ outdoors

@tx("Ducks Unlimited")
def ducks(k):
    b = "#1d1b1c"
    sheet(k, b)
    k.add(state(13.6, 50.4, 69, "none", stroke=W, sw=2.4, join="round"), blob("10,104! 8,84 14,72 26,66 40,64 52,72 58,81 70,86 76,90! 74,95 62,96 52,92 46,92 41,100 45,108!", b))
    k.add(path("M17.4 105C15.4 90 21 76 33 71C42 67.4 50 71 53 78C55 82.6 60 85.4 66 87C70 88 72.6 89.4 72.4 91.4C72 93.6 66 93.4 61 93C56 92.6 53 90.4 48.6 90C40.6 89.4 34.6 95 39.6 105H33.4C29.6 94 36 85.6 46.6 86.4C50.6 86.8 52.6 88.6 56 89.6C54 86.6 51 84 49.6 80C46.6 72.6 40 71.6 33.6 75C24.6 79.6 21.6 91 23.6 105Z", W),
          circle(42.6, 77, 2, W), path("M45 77.4L54.6 80.6L50.4 82Z", W), path("M58 88.6L62 88.8", "none", stroke=b, sw=1), pen("57.6,90.8 63,91.6 69,91.2", b, .7))
    k.add(head((76, 12.6, 221.6, 40), W, "square"), state(250.4, 12.4, 32, W))
    num(k, 6, 184.4, 49.8, "#ecf1f5")
    k.over(caps_line("DUCKS UNLIMITED", 76, 221.6, 137, 12.4, W, "roman", .8))


def golfer(c):
    """A golfer at the top of the follow-through, club over the shoulder, at plate size."""
    return (blob("36.4,57! 40,56.4 45,57 48,56! 51,53 53.6,48.6 54,46! 53.6,44 55.4,42.6 58.6,43 59,45.4! 59.4,50 58,56 54,60 50,64.6! 51.4,72 52,79 53,85 53,92 51.4,101 50,110 47.4,119 46,126.6! 48.6,130 50.6,135! 48.4,137 45,135.6 42.4,131 40.6,128! 40.6,121 42,110 43,99! 40,106 36,114 31.6,121 29.6,127! 29,131 26,132.4 23.4,131.4! 23,127 24.4,122! 28,114 32,105 35.4,96 36,87! 37.4,80 37,73 35.4,66 34.6,60!", c)
            + ellipse(37.2, 50.6, 4.4, 5.2, c) + blob("32.8,49.6! 33,45.4 37,43.8 41,45.4 42,47.8! 45,48.6 45,49.6! 40,49.8!", c) + blob("36.4,54! 41,54! 42,58! 36,58!", c) + pen("15.4,40 32,41.6 58,44.6", c, .9) + blob("16.4,39.4! 13.6,39.4 12.8,43.2 14,44.6! 15.6,43.6 16,41.6 17,41!", c) + blob("49.6,57.6! 52,55 55,50.6! 54,55!", SILVER, opacity=.5))


@tx("I'd Rather Be Golfing")
def golfing(k):
    sheet(k, k.lin([(0, "#a4c8de"), (.5, "#c6dad9"), (.85, "#dde2cc"), (1, "#dde2cc")]))
    rnd = random.Random(9)
    tr = "#9cc4a4"
    tree = path("M76 122L78 96L70 86L79 90L80 66H83L84 88L94 80L85 96L88 122Z", tr) + "".join(ellipse(round(80 + rnd.gauss(0, 1) * w, 1), round(y + rnd.uniform(-3, 3), 1), round(rnd.uniform(3, 7), 1), round(rnd.uniform(1.6, 3.2), 1), tr) for y, w in ((36, 4), (42, 9), (50, 13), (58, 15), (66, 15), (74, 13), (82, 11)) for _ in range(9))
    grass = "".join(f"M{x} 124l{rnd.uniform(-1, 1):.1f} -{rnd.uniform(2, 4):.1f}l1.4 3.6Z" for x in range(6, 296, 2))
    k.add(inside(k, g(tree, opacity=.5) + rect(0, 122.6, 300, 30, "#0c5232") + path(grass, "#0c5232")))
    k.add(golfer("#0d0d0f"))
    k.add(head((95.6, 11.4, 206, 28), "#121214", "slab"), circle(266, 23.4, 12.6, k.rad([(0, "#ffffff"), (.6, "#e6eaec"), (1, "#a9b4b8")], .4, .35, .7)), "".join(circle(round(266 + 1.9 * (i + (j % 2) / 2), 1), round(23.4 + 1.8 * j, 1), .55, "#a7b0b5", opacity=.55) for i in range(-6, 7) for j in range(-6, 7) if math.hypot(1.9 * (i + (j % 2) / 2), 1.8 * j) < 11.4))
    num(k, 7, 177.1, 51, "#000000")
    k.over(words("I’d Rather Be Golfing", 77.4, 222, 137, 9.6, "#e8ecea", "slab"))


def fish(x, y, s, c):
    return g(path("M0 0C2 -2.4 6 -2.4 8 0C6 2.4 2 2.4 0 0ZM7.4 0L10.4 -1.9V1.9Z", c), x, y, s)


@tx("Texas Diver")
def diver(k):
    w = "#dfe5ec"
    sheet(k, k.lin([(0, "#1f86c8"), (.14, "#2584c0"), (.34, "#17365e"), (.7, "#15264c"), (1, "#1d1650")]))
    school = "".join(fish(x, y, s, w) for x, y, s in ((36, 14, .9), (55, 21, .7), (60, 26, .7), (66, 31, .6), (14, 36, .8), (22, 32, .6), (14, 27, .8), (20, 43, .5), (68, 24, .5)))
    sea = "#1b5688"
    man = (blob("33,29.6! 28,24 21,19.6 13.6,16.6! 15,21 20,26 26,30 31.6,32!", w) + pen("32,30.4 41,37 49,42.4 57,45", w, 4.2) + blob("44.4,30! 45,24 43.6,18 40.6,13.4! 39.6,19 40,25 41.6,30.6!", w) + pen("43,29.4 45.6,35.6 52,40 58,43", w, 4)
           + blob("50,38.6! 57,37 65,40 72,44.6 76,49! 73,54.4 66,55 58,51 51,46!", w) + g(rect(-10, -3.2, 19, 6.4, w, 3, stroke=sea, sw=.8) + path("M-4 -3.4V3.4M3 -3.4V3.4", "none", stroke=sea, sw=.7), 63, 38.6, 1, rotate=24)
           + pen("70,51 68.4,56.4 63.6,60.6", w, 3) + blob("64.6,59! 60.6,60.6 61.4,63.4! 65.6,62.6!", w) + circle(79.4, 52.4, 4.2, w) + blob("72,45! 77,47.4 80,49.6! 77,55! 71,52!", w) + pen("71.4,41 79,42.4 85,47.6 84.4,53.4", w, .9) + path("M80.6 50.8L84.6 53L82.8 56.2L79.2 54.2Z", sea, stroke=w, sw=.6))
    k.add(school, man)
    red = clip(k, "M27.7 0L50.6 0L50.6 17.1L55 18L62 21.5L72 24L87 22.3L93.3 26L96 26V39.7L100 48.2L97 60L85 67L73.5 75.6L71 82L72.4 92.8L64.4 91.9L57.6 88.9L54.3 78.6L44.6 63.8L39.9 59.3L32.4 59.3L28 66L16.3 60.4L13.1 51.9L0 40.8V39.6H27.3Z", rect(0, 0, 100, 94, "#d21c22") + path("M26 -8L106 64L80 80L26 18Z", w))
    k.add(state(13.6, 57.6, 66, w, stroke=w, sw=4.6, join="round"), g(red, 13.6, 57.6, .66), path("M22 126.6H43V139.6H22L29 133Z", w), path("M22 126.6H33V139.6H22L29 133Z", "#1c1f52", stroke=w, sw=.8))
    turtle = (ellipse(255, 31, 13.4, 7.8, w, rotate=8) + blob("267,28! 270,24.6 274.4,24.4 276.6,27.4! 274,30.4 268,31.6!", w) + blob("246,25.6! 239,29 236,37 239.4,45.4! 241.6,38 246,33 250.6,30!", w) + blob("244.6,27! 239,26 234.6,28.6! 239,30.4 244,30!", w)
              + blob("262,37! 264,41 268.4,43.6! 270,40 268,36 265,33.6!", w) + pen("243.6,27.6 246,33 252,37 261,38.6", "#2178b4", .8))
    k.add(g(turtle, 0, 0), "".join(fish(x, y, s, w) for x, y, s in ((245, 14.6, .7), (273, 17, .9), (270, 22.6, .6), (228, 33.6, .8), (278, 32, .7), (275, 38, .7), (262, 17, .5), (281, 24, .6))))
    k.add(head((89.6, 14, 204, 39), "#123a64", stroke="#123a64", sw=2.4), head((89.6, 14, 204, 39), w))
    num(k, 6, 184.4, 52.2, "#ecf1f5")
    k.over(words("SCUBA DIVER", 90.7, 206.3, 138.3, 11.4, w, "sans", weight="900"))


@tx("Texas Trophy Hunters Association")
def trophy(k):
    b, y, w = "#1a181b", "#eac12c", "#eef1f5"
    sheet(k, b)
    bands(k, (120.4, 150, SILVER))
    k.add(rect(9.4, 9, 281.2, 132, "none", 8, stroke="#0c0c0e", sw=1.4))
    tines = ("39,83! 35,79.6 30,77 25,75.6 20,71 17,65.4! 21,68 27,71.4 32,73 37,77 41,81!", "19,70! 13,69 9.4,63 9,57.4! 11.6,62 15,65 20,66.6!", "18.4,68! 14,63 12.6,57 14,51.6! 15.4,57 18,61.6 22,66!", "21,69! 17.6,61 18,54 21,48.4! 20.6,55 22,61 25,66!", "24,70! 22.4,63 23.6,56 27,51.4! 25.8,57.6 26,63 28,69!", "27.6,71.4! 27,66 28.4,61.4 31,58.6! 30.2,63 30.4,67 31.4,72!", "17,68! 20,75 20.4,82 17.6,90 14.6,95 11.4,93.4! 15,88 16,81 14.4,74 13.4,69!")
    half = "".join(blob(p, y) for p in tines) + "".join(pen(p, y, 1.5) for p in ("33,78 31.4,73 32,70", "36,80 35.4,75.6 37,73", "34.6,80 31,81.6 30,84")) + "".join(circle(x, q, 1.3, y) for x, q in ((36, 79), (38.4, 80.4), (37, 82), (39.6, 82.6)))
    skull = (blob("35,83.6! 38,82 41.2,83 44.4,82 47.4,83.6! 48,87 46.4,91 45,94 44.4,99 43.4,104 41.2,107.4 39,104 38,99 37.4,94 36,91 34.4,87!", w) + mirror(blob("36.4,87.6! 38.4,86.6 39.8,88.6 38.6,91! 36.8,90.4!", b), 41.2) + blob("41.2,95! 42.8,98 42.6,102.6 41.2,105 39.8,102.6 39.6,98!", b) + pen("41.2,84 41.6,88 41.2,92.6", b, .5))
    k.add(f'<g transform="translate(39.3 0) scale(.9 1) translate(-41.2 2)">{mirror(half, 41.2)}{skull}</g>')
    k.add(head((100.7, 12.6, 202, 37.6), W, "gothic"), state(248, 11, 32, W))
    num(k, 7, 178, 51, "#d9dade")
    k.over(words("TEXAS TROPHY HUNTERS ASSOC.", 75.6, 221, 136, 9.2, "#1a191b", "slab"))


# ------------------------------------------------------------------ causes and clubs

def cause_ribbon(k, c=("#d23a8c", "#a81464", "#ec9cc8")):
    """A folded pink ribbon with swallow tails, drawn at plate size round x = 49."""
    a, b, lt = c
    right = k.lin([(0, b), (.24, a), (.42, lt), (.6, a), (1, "#b82a7c")], 0, 0, .8, 1)
    left = k.lin([(0, a), (.28, lt), (.46, b), (.7, "#c23a88"), (1, "#c83c8c")], .7, 0, 0, 1)
    return (blob("36,28! 42,25.6 54,25.4 63,31 66.4,42 63,54 56,68 45,87 36,107 29.2,128! 30.9,112.6! 16.8,110! 30,92 42,74 52,58 55.6,46 54,38 47,33!", left) + blob("36,28! 32.4,38 33,48 37,60 46,76 58,98 71.6,125.4! 70.8,109.6! 82.4,106.4! 70,90 58,72 48,57 44,47 44,38 47,33!", right)
            + blob("36,28! 42,25.6 54,25.4 60,28.4! 54,30 50,31 47,33! 44,35.6 43.6,38!", b, opacity=.7))


def pink_sheet(k):
    sheet(k, "#d5c2d5")
    s = "M-7.4 14L5 -10C8.6 -18 5 -24 0 -24C-5 -24 -8.6 -18 -5 -10L7.4 14"
    d = "".join(g(path(s, "none", stroke="#c897b8", sw=5.4, opacity=.42) + path(s, "none", stroke="#dcb2ce", sw=4.2, opacity=.55), 16 + 28 * i + (14 if j % 2 else 0), 34 + 23 * j, .95, rotate=16) for j in range(6) for i in range(11))
    k.add(inside(k, d))


@tx("Breast Cancer Ribbon")
def pink_one(k):
    pink_sheet(k)
    k.add(cause_ribbon(k), track("TEXAS", 85, 214, 30.6, 17.6, "#161416", "sans", .72))
    num(k, 6, 184.4, 51, "#000000")
    k.over(words("NationalBreastCancer.org", 80, 220.3, 137, 9.6, "#0c0a0c", "sans"))


@tx("Breast Cancer Ribbons")
def pink_two(k):
    pink_sheet(k)
    r = cause_ribbon(k)
    k.add(g(r, 7.6, 2.4, .31), g(r, 262.6, 2.4, .31), head((81.7, 15.3, 216, 32.3), "#161416", "western"))
    num(k, 8, 150, 51, "#000000")
    k.over(words("NationalBreastCancer.org", 79, 221, 133.6, 9.6, "#0c0a0c", "sans"))


@tx("Calvary Hill")
def calvary(k):
    b = "#161518"
    sheet(k)
    k.add(inside(k, path("M0 114C12 110 22 109 34 109.4C46 109 56 109 62 112C68 115.6 74 118 86 118L150 117.4L220 118.4L300 117.6V150H0Z", b)), rect(41, 42.6, 6, 70, b), rect(24.6, 60.6, 40, 6, b), rect(26.6, 73, 2.2, 38, b), rect(19, 82.6, 17.6, 2.2, b), rect(59.6, 75, 2, 38, b), rect(52, 84.4, 17.4, 2, b))
    k.add(words("TEXAS", 92, 204, 34, 22.4, b, "roman", stroke=b, sw=.5), state(250.6, 9, 28.6, b))
    num(k, 6, 184.4, 51, "#000000")
    k.over(words("ONE STATE UNDER GOD", 74.6, 221.4, 136, 8.6, "#dfe4ea", "roman"))


@tx("DPS Troopers Foundation")
def dps(k):
    gd, b = "#e2a63a", "#020203"
    sheet(k, b)
    k.add(circle(46, 80.6, 34, b, stroke=gd, sw=1.6), circle(46, 80.6, 31.4, b), circle(46, 80.6, 23, b, stroke=gd, sw=1), circle(46, 80.6, 21, b, stroke=gd, sw=.8), state(28.4, 63.6, 37, gd, stroke=W, sw=2.4), words("DPS", 34.4, 60, 84.6, 8.4, b, "sans", weight="900", stroke=W, sw=1.8), words("DPS", 34.4, 60, 84.6, 8.4, b, "sans", weight="900"),
          arc_text("TEXAS DPS TROOPERS", 25.6, 0, 6.4, W, span=128, family=SANS, weight="700", cx=46, cy=80.6), arc_text("FOUNDATION", 25.6, 180, 6.4, W, span=76, family=SANS, weight="700", inside=True, cx=46, cy=80.6), reg(18.6, 86.4, 3.6, gd), reg(73.4, 86.4, 3.6, gd))
    k.add(state(18, 11.6, 29, W), head((80.7, 10, 219.3, 36.3), PRINT), circle(268.4, 28.6, 16.6, "none", stroke=W, sw=1.1), lettered_star(268.4, 28.8, 14.4, W, 8, W, .8))
    num(k, 6, 187.3, 52.2, "#ecf1f5")
    k.over(rect(38, 126.6, 224, 13.6, W, 6.8), words("SUPPORT STATE TROOPERS", 83.6, 215.6, 136.6, 7.8, "#0c0c0e", "sans"))


@tx("Peace Officer's Memorial Foundation")
def pomf(k):
    n = "#06366e"
    sheet(k)
    k.add(inside(k, rect(0, 0, 86.4, 150, n)))
    k.add(circle(46.6, 60, 27.4, W), circle(46.6, 60, 26.2, "none", stroke=n, sw=.7), circle(46.6, 60, 18.4, "none", stroke=n, sw=.8), v_star(46.6, 60.6, 17, n, W))
    k.add(arc_text("PEACE OFFICERS", 20.4, 0, 5.4, n, span=116, family=SANS, weight="700", cx=46.6, cy=60), arc_text("MEMORIAL FOUNDATION", 20.6, 180, 5, n, span=138, family=SANS, weight="700", inside=True, cx=46.6, cy=60))
    k.add(*(g(pen("0,6 -.6,0 .4,-6", n, .6) + "".join(ellipse(sg * 1.3, q, 1.3, .7, n, rotate=-34 * sg) for q in (-4, -1.6, .8, 3.2) for sg in (-1, 1)), x, 60, .92, rotate=a) for x, a in ((24.2, 4), (69, -4))))
    k.add(path("M21 83L29 85.4V94.6L20.6 92L24 87.6ZM72.2 83L64.2 85.4V94.6L72.6 92L69.2 87.6Z", W, stroke=n, sw=.5), path("M27 85.6C38 89.4 55 89.4 66.2 85.6V93.4C55 97.4 38 97.4 27 93.4Z", W, stroke=n, sw=.6), words("CLEAT", 35.4, 57.8, 94.4, 5, n, "sans", weight="900"))
    k.add(words("ALWAYS", 25, 68, 109, 9, W, "narrow", weight="900", stroke=W, sw=.4), words("REMEMBER!", 13.4, 79.6, 121.6, 9, W, "narrow", weight="900", stroke=W, sw=.4))
    k.add(words("TEXAS", 95, 209, 33.4, 20, n, "black"), flag_map(k, 250, 12, 29))
    num(k, 6, 184.4, 51, "#000000")
    k.over(words("POMF.ORG", 111, 195, 138, 10.6, n, "black"))


def v_star(cx, cy, r, c, w):
    """A star whose points are folded, one half of each filled."""
    o = reg(cx, cy, r, w, stroke=c, sw=1)
    for i in range(5):
        t, u = math.radians(-90 + 72 * i), math.radians(-90 + 72 * i + 36)
        o += poly([(cx, cy), (round(cx + r * math.cos(t), 2), round(cy + r * math.sin(t), 2)), (round(cx + r * .382 * math.cos(u), 2), round(cy + r * .382 * math.sin(u), 2))], c)
    return o


@tx("Porsche Club of America")
def porsche(k):
    bl, r, b, gy = "#27418f", "#b8202e", "#020607", "#8d949c"
    sheet(k, b)
    bands(k, (119, 150, SILVER))
    cx, cy = 47, 77.6
    k.add(circle(cx, cy, 35.4, W), circle(cx, cy, 26.6, bl, stroke=b, sw=.7))
    k.add(arc_text("PORSCHE", 28.6, 0, 6.4, r, span=112, family=SANS, weight="700", cx=cx, cy=cy), arc_text("CLUB OF", 28.8, 222, 5.2, r, span=42, family=SANS, weight="700", inside=True, cx=cx, cy=cy), arc_text("AMERICA", 28.8, 138, 5.2, r, span=42, family=SANS, weight="700", inside=True, cx=cx, cy=cy))
    k.add(*(reg(x, y, 1.4, W) for x, y in ((34, 57), (28, 63.6), (24.6, 71), (60, 57), (66, 63.6), (69.4, 71), (26, 92), (68, 92))))
    wing = blob("46,65! 40,61.6 33,60.4 26,60! 29,63! 27.4,64! 31,66.4! 30.4,68! 34,69.6! 34.4,71! 40,72 45,71!", b, stroke=gy, sw=.3) + path("M44 69L31 63M44 70.6L33.4 66.6", "none", stroke=gy, sw=.4)
    k.add(mirror(wing, cx), blob("43.6,64! 47,61.6 50.4,64! 51,70 49,76 47,78 45,76 43,70!", b), blob("44,62.6! 44,57.6 47.4,55.8 50.4,58 50.6,63! 47,64.6!", W), blob("50,58! 52.6,58.8 52.4,61.2! 50.4,60.4!", "#d9a22a"), circle(48.6, 58.8, .5, b))
    k.add(path("M23 73H71V89H63.6C62.6 100 56 107 47 111C38 107 31.4 100 30.4 89H23Z", r, stroke=W, sw=.8))
    pca = lambda c, sw: (circle(33, 81, 5.4, "none", stroke=c, sw=sw) + line(27.4, 76, 27.4, 92, c, sw, cap="butt") + path("M51.4 77.6A5.4 5.4 0 1 0 51.4 84.4", "none", stroke=c, sw=sw) + circle(61, 81, 5.4, "none", stroke=c, sw=sw) + line(66.6, 75.4, 66.6, 87, c, sw, cap="butt"))
    k.add(pca(b, 5), pca(W, 3.8))
    k.add(clip(k, "M35 92H59V97C58 103 53 107 47 109.6C41 107 36 103 35 97Z", rect(34, 91, 26, 20, gy) + rect(34, 95, 12, 2, b) + rect(34, 99, 12, 2, r) + rect(34, 103, 14, 2, b)), g(sh.horse_running(bl), 38.4, 101.6, .19, rotate=-34))
    k.add(reg(23.4, 19.4, 11.8, W), head((84, 14.4, 215.7, 33), PRINT, "square"), state(256.4, 14.4, 24.4, W))
    num(k, 6, 184.4, 49.8, "#ecf1f5")
    k.over(words("PORSCHE CLUB OF AMERICA", 77, 221, 137.4, 12.4, "#0c0c0e", "narrow"))


@tx("Protect Wild Animals")
def wild_animals(k):
    b, s = "#131215", SILVER
    sheet(k)
    rnd = random.Random(5)
    blades = "".join(f"M{x} 124l{rnd.uniform(-2, 2):.1f} -{rnd.uniform(4, 8):.1f}l1.7 6.8Z" for x in range(4, 298, 2))
    k.add(inside(k, path("M0 121C30 119 60 121 80 124C140 126 230 127 300 124V150H0Z", b) + path(blades, b)))
    big = (blob("0,47! 8,45.6 17,46 22,51 20,56.6 12,57.6 0,56!", b) + blob("37.6,50 41,45.4 46,46.6 46,52 42,55.4 38.8,54", b) + blob("24,75 26,68 31,67.6 31,72 28,76.4 25.6,77", b) + circle(28, 71.4, 1.3, s) + blob("38.8,66! 42,69 42.4,74 40.6,76 38.4,72!", b) + circle(40, 70.4, .9, s)
           + blob("31.4,82! 35,83 39,81.6! 38.6,85.6 35,87 32,85.4!", b) + blob("34.6,79! 37.4,78.8 36.4,81!", b)
           + blob("0,56! 7,63 12,72 19,79 26,85 29.6,94 32,106 36,118! 20,120 10,112 0,104!", b) + blob("30.4,86.6! 35,89 40,86 42,79! 44.6,84 44,96 40,108 36.6,114! 36,104 33,94!", b))
    small = (blob("44,90.6 44.6,85.6 48,84 49,87 47,91", b) + blob("60,88 60,84 63.6,84 65.4,88 64,90.6", b) + blob("48,99 49.6,95.4 52.6,95 52,98.6 49.4,100.6", b) + circle(50.8, 97.2, .8, s) + blob("56.4,95 59.4,95.4 60.8,99 59.4,100.4 57,98.4", b) + circle(58.4, 97.2, .8, s) + blob("51.6,103! 54.6,103.4 57.6,102.6! 57,105.4 54,106 52,104.8!", b)
             + blob("44,99! 47,103 50,107! 45,111 41,115 36,121! 31.4,121! 35,114 40,106!", b) + blob("41,121! 40,115 43,111.6 48,112.6 50,117 49.6,121!", b) + blob("66,95! 71,97 73.4,104 72.6,111 66,117 60,119! 58.6,114 62,109 65.4,103!", b) + blob("63.4,123! 63.6,117 67,113.4 72,114 74.4,119 74,124!", b) + blob("73.4,108! 76.6,111 77,117 75,121! 74,115 72.6,112!", b))
    eagle = blob("76,64.6! 73.4,66 72,68! 68,69 65,69.4! 66,71 65.4,73.6! 63.6,71 61.6,69.6! 59.4,70.4! 60,68.6 62,67.4! 59,64.6 57,62! 53,59.4! 56,59.4! 54,57.2! 58,58! 57.4,56.4! 62,58.6 66,62.6 68.6,64.6! 71,64.4 72,62! 74,60.4 75.6,60.6! 74.6,62.6!", b)
    giraffe = blob("23.6,113.6! 25,111.4 26,112! 28,113.6 26.6,115! 24.8,115! 24.6,121 24.8,127! 24,129 24.2,138! 22.8,138! 22.6,130 20,130.4! 20.2,138! 18.8,138! 18.4,131 17,134 16.6,138! 15.4,138! 15.8,131 16,126! 19,123.4 22,122! 23,117!", s)
    eleph = blob("26,128! 30,126 38,126.4 42,128! 43.6,130 43,134! 42.4,135.6 41.6,135! 41.4,132! 40,133 39.6,138! 37.4,138! 37,134.6 32.6,134.6! 32,138! 29.4,138! 29,135! 28.6,138! 26.6,138! 26.4,132 25.4,133!", s)
    rhino = blob("44,132! 47,129.4 53,130 56,131.6! 58,133 59.6,132! 59.6,135! 57,137 55,136! 54.6,138.4! 52.8,138.4! 52.6,136 48.6,136! 48,138.4! 46,138.4! 45.8,136 44.6,134.6!", s)
    k.add(inside(k, big + small), eagle, inside(k, giraffe + eleph + rhino))
    bands(k, (0, 39.4, b))
    paw = ellipse(268.4, 29.6, 6.6, 5.6, W) + "".join(ellipse(x, y, 2.6, 4, W, rotate=a) for x, y, a in ((258.6, 23, -24), (264.4, 16.6, -8), (272.4, 16.6, 8), (278.2, 23, 24)))
    k.add(paw, head((91, 13, 199, 31.4), W, "square"))
    num(k, 6, 184.4, 51, "#000000")
    k.over(caps_line("PROTECT WILD ANIMALS", 91.6, 198.4, 137, 7, "#dfe4ea", "georgia", .8))


@tx("Support Adoption")
def adoption(k):
    n, r = "#152b54", "#cf1c24"
    sheet(k, n)
    k.add(inside(k, blob("50,61! 49,50 42,38 28,29.6 14,30.4 2,40 0,80! 12,94 28,107 44.6,118! 60,102 72,86 77.4,72 74,60 65,54 56,55.6", W, stroke=r, sw=1) + blob("44.4,82! 41,71 31,66 20,70.6 15,82 19,95 30,107 44.6,118! 55,107 62,96 62.4,86 57,78.6 49.6,79", r)))
    k.add(head((86.7, 15.3, 214.7, 37), PRINT, "square"), flag_map(k, 252.7, 11, 30, "#dfe4ea"))
    num(k, 6, 184.4, 52.2, "#ecf1f5")
    k.over(words("Support Adoption", 96.7, 204.3, 136, 9.6, "#e6ebf2", "georgia", weight="400", style="italic"))


@tx("Texas Elks")
def elks(k):
    p = "#4c337c"
    sheet(k)
    bands(k, (0, 42, p), (119.6, 150, p))
    br, dk, lt, bone = "#4a372c", "#231914", "#7a6252", "#5e4d42"
    # antlers: a sweeping beam with its points, one side mirrored
    ant = blob("41.4,75! 37,70.4 30,67 21.6,62.6 14,56 10.8,48.6 13,40.6 19.6,30.6! 17,40 14.8,47.6 17,53.6 23.6,59.4 32,64 39,68 44.4,74!", bone, stroke=dk, sw=.4) + "".join(blob(q, bone, stroke=dk, sw=.35) for q in ("19.4,58.6! 16.6,53 16.2,47 18.6,42.6! 18.4,48 19.8,53 23,60!", "30.6,65.4! 28.2,61.6 27.6,58.6 28,54.8! 29.8,59 32.4,62.6 34.4,66.6!", "38.6,70! 35.6,65 34.8,60 35.6,54.6! 37.2,60.6 39.8,65 42.4,70.6!"))
    ant += pen("13,48.4 16,55 24,61.6 34,66.6", "#9a8474", .7, opacity=.8)
    ear = blob("37.6,78.6! 32,79.4 26.4,76.4 23.4,71.6! 29,71.4 35,73.6 39.6,76!", br) + blob("36,77.4! 31.6,77 28,75 26,73! 31,73.6 35.6,75.4!", "#17100d")
    neck = "39,88! 36.6,94 35,102 34,110 33,120! 61,120! 59.4,110 57.6,101 56,94 54,88!"
    face = "39.6,76.6! 43,74 46.6,73.4 50.2,74 53.6,76.6! 54.6,80 54.2,85 52.6,90 51.8,95 50.4,100.6 46.6,103 42.8,100.6 41.4,95 40.6,90 39,85 38.6,80!"
    rnd = random.Random(3)
    hair = "".join(f"M{x:.1f} {y:.1f}l{rnd.uniform(-1, 1):.1f} {rnd.uniform(2.4, 4.6):.1f}" for x, y in ((rnd.uniform(36, 57), rnd.uniform(99, 116)) for _ in range(130)))
    k.add(mirror(ant + ear, 46.6), blob(neck, k.lin([(0, "#3d2d24"), (.6, "#33251e"), (1, "#1c1411")])), path(hair, "none", stroke="#59453a", sw=.4), blob(face, k.lin([(0, "#6a5142"), (.5, "#5a4437"), (1, "#3b2c24")]), stroke="#2c201a", sw=.35),
          blob("43,76! 46.6,75 50.4,76! 50,86 49,92 46.6,93 44.4,92 43.4,86!", lt, opacity=.6), mirror(blob("39.4,83.4! 41,82.4 42.6,83.6 42,85 40.2,84.8!", "#0e0a08") + pen("38.8,82 41,81 43,82.4", "#2a1e18", .7) + circle(41.2, 83.4, .3, "#cfc3b6"), 46.6),
          blob("42.4,92! 46.6,90.4 50.8,92! 51,95.6 48.6,97.6 46.6,98 44.6,97.6 42.2,95.6!", "#15100f"), mirror(ellipse(44.4, 94.6, 1, .7, "#3f3532"), 46.6), path("M44.6 92.4C46 91.8 47.2 91.8 48.6 92.4", "none", stroke="#6f625c", sw=.6), pen("46.6,98 46.6,99.6", "#120c0a", .7), pen("42.4,100.6 46.6,99.6 50.8,100.6", "#120c0a", .8), blob("43.4,102! 46.6,101 49.8,102! 48.6,104 44.6,104!", "#8a776a", opacity=.7))
    k.add(head((78.6, 13, 214, 34), PRINT, "square"), flag_map(k, 250.4, 11, 29, W), words("Elks", 264, 278.6, 25, 7, "#22357c", "script", stroke="#22357c", sw=.4))
    num(k, 6, 184.4, 51, "#000000")
    k.over(words("TEXAS ELKS", 111.6, 189, 138.6, 13.6, PRINT, "narrow"))


@tx("Texas State Rifle Association")
def tsra(k):
    gd, bl, b, br = "#e0ad2e", "#2a62a8", "#020203", "#5a2a18"
    sheet(k, b)
    bands(k, (117.4, 150, SILVER))
    k.add(ellipse(47.4, 80, 33.4, 25, bl), ellipse(47.4, 80, 31.8, 23.4, gd), ellipse(47.4, 80, 23.2, 15.4, bl), ellipse(47.4, 80, 22.2, 14.4, gd))
    oval = lambda t, mid, span, top: f'<g transform="translate(47.4 80) scale(1.27 .93)">{arc_text(t, 18.6 if top else 18.8, mid, 4.9, "#1c3f78", span=span, family=SANS, weight="700", **({} if top else dict(inside=True)))}</g>'
    k.add(oval("TEXAS STATE", 0, 96, True), oval("RIFLE ASSOCIATION", 180, 118, False), *(reg(x, y, 2, br) for x, y in ((20.4, 71), (19, 85.4), (74.4, 71), (75.8, 85.4))))
    k.add(blob("30,73.6! 36,72.4 44,73.4 50,71 56,72.6 60,77! 64,79.4 66,84 64.6,88.4! 61.4,88.8 58.6,85.6! 55.6,85 53.4,84.6! 52.6,88 49.4,93! 47.2,93! 49,88.6 48.6,84.6! 44,83.4 40.6,81.6! 40,86 43,91.6! 40.8,92.2! 37.4,87.6 36.4,83! 34,85.6 30,88 27.6,92.4! 25.4,91.6! 27.6,86 31,82.4 28.6,78!", br, stroke="#2c120a", sw=.4), pen("29.6,76.6 27,72 28,66.6 26.4,63.6", br, 1.1), blob("27.4,64.6! 25,64 24.4,61.6! 27.4,61.8 28.4,64!", br), blob("60,79.6! 58,78.6 57.4,76.6! 60,76.8 61.4,78.4!", br),
          pen("61.4,78.6 66,78 70.6,74", "#f3ead6", 1.3) + pen("62.4,79.8 67,80.4 71.6,78.6", "#f3ead6", 1.1), circle(62.4, 82, .5, "#f0d890"), pen("63,86 64.6,86.2", "#f0d890", .5), "".join(circle(x, y, r, "#f3ead6", stroke="#8a5a34", sw=.4) for x, y, r in ((56, 90, 1.9), (58.6, 91.4, 2), (54, 91.6, 1.6), (66, 88.6, 1.9), (68.6, 90, 1.8), (65, 90.8, 1.6))))
    k.add(words("TS", 14.6, 34, 25.4, 11.4, "#c81f2c", "black"), words("RA", 34.4, 56, 25.4, 11.4, "#2c4a98", "black"), path("M12 19.6C24 15.6 32 23 42 19.6C48 17.6 52 18.6 58 21", "none", stroke=b, sw=1.2))
    k.add(head((84.7, 13.3, 217.3, 30.3), PRINT, "square"), flag_map(k, 260.4, 12.6, 23, W))
    num(k, 6, 192.4, 48.6, "#ecf1f5")
    k.over(words("TEXAS STATE RIFLE ASSOC.", 93, 214, 137, 10.4, "#060606", "narrow", weight="900", stroke="#060606", sw=.3))


@tx("Mighty Fine Burgers")
def burgers(k):
    b, y, r = "#17161a", "#eaa41c", "#d8432a"
    sheet(k, BRIGHT)
    bands(k, (0, 33, b), (33, 35.4, y), (35.4, 38.4, r), (118.4, 120.4, y), (120.4, 150, b))
    bun = k.lin([(0, "#e9a848"), (.45, "#d58a30"), (.8, "#e8b468"), (1, "#f4d69a")])
    heel = k.lin([(0, "#f3d8a0"), (.3, "#dfa652"), (1, "#c47c28")])
    k.add(ellipse(53, 113.4, 40, 1.8, "#8d929c", opacity=.45))
    k.add(blob("14,99! 30,101 60,101 93,98! 94.6,104 93,110 88,113 70,113.6 36,113.6 19,113 14,109 13.4,104!", heel, stroke="#a8681e", sw=.5))
    k.add(blob("22,88! 40,91 60,92 93,94! 93.6,97 92,100! 70,98 50,95 24,93!", "#d8442c", stroke="#a02c1c", sw=.4), blob("18,85! 30,84.6 44,86! 43,89 24,89!", "#f3efe2", stroke="#c9c3ae", sw=.4), blob("58,88! 74,88.6 90,90! 92,92.6 88,94 72,93 58,91!", "#f6f2e6", stroke="#c9c3ae", sw=.4))
    k.add(path("M13.6 96" + "".join(f"Q{15.4 + 3.6 * i:.1f} {(103.6, 100.8, 102.6)[i % 3]} {17.2 + 3.6 * i:.1f} {(98.4, 99.4, 97.8)[i % 3]}" for i in range(16)) + "Q74 97 73 95C66 94 60 95 54 94C58 91 60 88 59 86C52 83 45 84 40 89C32 92 26 88 20 87C15 88 13 92 13.6 96Z", "#b4c444", stroke="#7d9428", sw=.5), "".join(pen(p, c_, w_) for p, c_, w_ in (("18,91 24,93 32,94 41,91 48,87", "#dde694", 1.3), ("19,99 21,95", "#8fa434", .7), ("28,99 29,96", "#8fa434", .7), ("37,99 38,95.6", "#8fa434", .7), ("46,98 48,94", "#8fa434", .7), ("55,98 56,95", "#8fa434", .7), ("46,94 52,91 56,87", "#e8edae", 1))))
    pat = k.lin([(0, "#6d4030"), (.5, "#54301f"), (1, "#38200f")])
    k.add(blob("17,74! 22,80 24,84 34,86 46,85 54,87.6 64,88 72,85.4 82,88.6 89,86 90.4,80 90,72! 60,68 30,68!", pat, stroke="#2c170c", sw=.5))
    rnd = random.Random(11)
    k.add("".join(circle(round(rnd.uniform(22, 88), 1), round(rnd.uniform(75, 84.6), 1), round(rnd.uniform(.4, 1), 1), rnd.choice(("#86543c", "#2e190d", "#9a6a4c")), opacity=.75) for _ in range(75)))
    k.add(blob("15,73! 26,68 40,66 56,66 74,67.6 88,71 92,76! 90,78 87,75.4! 83,76 79.6,82! 76,79 72,74.6! 64,72.6 56,73 48,79! 43,76 37,72.6! 30,74 26.4,79 24.4,84! 21.6,83 20.6,77! 17,78!", k.lin([(0, "#f8c22c"), (1, "#eea30e")]), stroke="#c47c08", sw=.4), pen("24,71.4 40,69 58,69 76,71", "#fde08a", 1.1))
    k.add(blob("14.6,69! 14,62 18,56 30,52 46,50 60,50 76,53 88,58 92.4,64 91,70! 78,67.6 64,66.6 52,67.4 38,66 26,67.6!", bun, stroke="#a8681e", sw=.5), pen("22,58 34,54 50,52.4 66,53.6", "#f3c678", 2.2, opacity=.7))
    k.add(head((97.6, 10.6, 202.4, 27), PRINT, "slab"))
    num(k, 6, 184.4, 51, "#000000")
    k.over(reg(146.6, 117, 6, "#1c1712"), reg(146.6, 117, 4.6, "#c8922c"), words("MIGHTY FINE", 106, 190, 137.6, 13, PRINT, "slab", stroke=PRINT, sw=.3))


@tx("Remax")
def remax(k):
    r, b, w = "#c8203a", "#0a4a8a", "#eef1f6"
    sheet(k)
    bands(k, (0, 39.6, r), (117.6, 150, b))
    out = "M14.6 62C15 42 30 30.6 47.4 30.6C64.8 30.6 79.8 42 80.2 62C79.6 70 72 82 64 93L55 107.4H39.8L30.8 93C22.8 82 15.2 70 14.6 62Z"
    dr, db = "#a01c30", "#1b2f72"
    k.add(path(out, w, stroke=w, sw=2.4), clip(k, out, rect(10, 28, 76, 90, w) + path("M10 28H86V60C80 52.6 72 49 64 51.6C58 47 53 46 47.4 46C42 46 37 47 31 51.6C23 49 15 52.6 10 60Z", r) + path("M31 51.6C32 42 38 34 47.4 30.6C56 34 62.4 42 64 51.6C58 47 53 46 47.4 46C42 46 37 47 31 51.6Z", "#d42a42")
                                                       + path("M10 77C18 71 25 72 31 75.6C36 71 42 70 47.4 70C53 70 58 71 64 75.6C70 72 77 71 86 77V110H10Z", "#24409a") + path("M10 77C18 71 25 72 31 75.6L42 110H10ZM86 77C77 71 70 72 64 75.6L53 110H86Z", db) + path("M10 60C15 52.6 23 49 31 51.6C32 42 38 34 47.4 30.6H10ZM86 60C80 52.6 72 49 64 51.6C62.4 42 56 34 47.4 30.6H86Z", dr, opacity=.6)))
    k.add(words("RE", 19.6, 36, 66, 9, b, "sans", weight="800"), path("M36.4 66.6L41.4 56H44L39 66.6Z", r), words("MAX", 43.6, 75.4, 66, 9, b, "sans", weight="800"), path("M44 109.4H51L50 115H45Z", "#5a5f68", stroke="#33373e", sw=.5), path("M42 107.4L44.4 110M53 107.4L50.6 110", "none", stroke="#33373e", sw=.5))
    k.add(head((82, 11.4, 207.6, 33), "#20306e", "slab", stroke="#20306e", sw=2), head((82, 11.4, 207.6, 33), w, "slab"))
    num(k, 6, 184.4, 47.4, "#000000")
    k.over(words("GET IT SOLD WITH", 70, 156, 134, 10.6, w, "narrow", weight="900", stroke=w, sw=.3), words("RE", 159, 176.6, 134, 10, w, "sans", weight="800"), path("M177 134.4L182 123.6H184.6L179.6 134.4Z", w), words("MAX", 184, 217, 134, 10, w, "sans", weight="800"), words("Each Office Independently Owned and Operated.", 92, 200, 140, 3.6, w, "light"))
