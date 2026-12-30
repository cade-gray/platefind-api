"""North Carolina's health, children's, sports and hobby plates on the First in
Flight base, drawn against NCDMV's guidebook pictures. Team and charity marks
stand as lettering in their colours or a generic object in the same pose."""

import math

import clubs
import dies
import emblems as em
import insignia as ins
import motifs
from clubs import blob, pen, sm
from kit import CONDENSED, OLDSERIF, SANS, SERIF, circle, g, line, path, poly, rect, star
from lettering import lab
import nc_base
from nc_base import bottom, nc, stack

WHITE = "#ffffff"
INK = "#16171b"
IMP = "Impact,'Arial Narrow Bold','Arial Black',sans-serif"
HAND = "'Chalkboard SE','Comic Sans MS','Marker Felt',sans-serif"
ROUND = "'Arial Rounded MT Bold','Helvetica Neue',Arial,sans-serif"
HUMAN = "'Gill Sans','Trebuchet MS','Helvetica Neue',Arial,sans-serif"

# North Carolina's border, longitude and latitude
_NC = [(-84.32, 34.99), (-83.11, 35), (-82.75, 35.07), (-82.35, 35.2), (-81.04, 35.15), (-81.05, 35.05), (-80.93, 35.1), (-80.78, 34.82),
       (-79.67, 34.8), (-78.55, 33.86), (-78.2, 33.93), (-77.95, 33.86), (-77.85, 34.15), (-77.4, 34.45), (-77, 34.66), (-76.53, 34.62),
       (-76.4, 34.85), (-76.75, 34.95), (-76.45, 35.05), (-76.95, 35.1), (-76.5, 35.25), (-76.1, 35.35), (-75.75, 35.2), (-75.52, 35.24),
       (-75.47, 35.6), (-75.72, 36.1), (-75.87, 36.55), (-81.68, 36.59), (-81.72, 36.35), (-82.03, 36.12), (-82.6, 36.03), (-82.95, 35.95),
       (-83.5, 35.57), (-84.02, 35.42), (-84.3, 35.2)]


def flight(k, suffix=None, x0=113, x1=240, sx=270, red=None, **kw):
    """The First in Flight base with the stacked letters at the size these plates
    print them; `red` deepens the lettering where the sheet shows it darker."""
    nc_base.flight(k, x0=x0, x1=x1, **kw)
    if red:
        k.layers, k.top = [s.replace(nc_base.RED, red) for s in k.layers], [s.replace(nc_base.RED, red) for s in k.top]
    for i, ch in enumerate(suffix or ""):
        if ch == "I":                      # printed as a bare stroke
            k.over(rect(sx - 2.5, 42 + i * 39, 5, 32, nc_base.INK))
        else:
            stack(k, ch, sx, 42 + i * 39, 18.6, 32, 5, 7)


def nc_shape(cx, cy, w, fill, **kw):
    """North Carolina's outline, w wide, centred."""
    pts = [(x * .817, -y) for x, y in _NC]
    x0, x1 = min(p[0] for p in pts), max(p[0] for p in pts)
    y0, y1 = min(p[1] for p in pts), max(p[1] for p in pts)
    s = w / (x1 - x0)
    return poly([(cx + (x - (x0 + x1) / 2) * s, cy + (y - (y0 + y1) / 2) * s) for x, y in pts], fill, **kw)


def ring(cx, cy, r, top, bottom, size, ink, spans=(None, None), family=SANS, weight="800"):
    """Words round a circle: baseline radius r above, the foot words read upright."""
    out = ins.arc_text(top, r, 0, size, ink, span=spans[0], family=family, weight=weight, cx=cx, cy=cy) if top else ""
    return out + (ins.arc_text(bottom, r, 180, size, ink, span=spans[1], family=family, weight=weight, inside=True, cx=cx, cy=cy) if bottom else "")


def hand(palm, cx, cy, h, rot=0, flip=False):
    """A painted child's hand: a broad palm and five separate long fingers, h tall."""
    out = blob("-13,2 -7,-3 0,-1 7,-3 13,1 14,9 9,18 4,24 -5,25 -11,18 -15,10", palm)
    for x, y, l, w, a in ((-10, -3, 25, 7, -22), (-3.4, -4, 31, 7.4, -7), (4.4, -4, 30, 7.4, 7), (11.6, -2, 25, 7, 23)):
        out += g(blob(f"0,0 {-w / 2},{-l * .3} {-w * .55},{-l * .8} 0,{-l} {w * .55},{-l * .8} {w / 2},{-l * .3}", palm), x, y, rotate=a)
    out += g(blob("0,2 -4,-5 -4,-13 0,-18 4,-13 4,-5", palm), 14.5, 6, rotate=52)
    s = h / 61
    return g(out, cx, round(cy + 5 * s, 2), round(-s if flip else s, 3), round(s, 3), rotate=rot)


# ------------------------------------------------------------------ health and children

@nc("Breast Cancer Awareness")
def breast_cancer(k):
    flight(k, "BC", x0=113, x1=240, sx=270)
    k.add(g(em.ribbon(0, 0, 53, "#f284bd", "#d9589c"), 58.5, 53, .84, 1), ring(58.5, 81, 31, "EARLY DETECTION", "SAVES LIVES", 10.6, INK, (142, 96), HUMAN))


@nc("Kids First")
def kids_first(k):
    flight(k, "KF", x0=112, x1=237, sx=263)
    blue = "#1f5ca8"
    k.add(hand("#e02a30", 33, 60, 44, -16, True), hand(blue, 76, 74, 46, 16),
          lab(38, 100, "Kids", 16.5, "#d42c36", 36, ROUND, "700"), lab(60.5, 117.6, "First", 16.5, blue, 34, ROUND, "700"))


@nc("ALS Research")
def als(k):
    flight(k, "LG", x0=110, x1=239, sx=272)
    cx, cy, r = 51, 78, 37
    ball = k.rad([(0, "#b52a26"), (.6, "#951a1a"), (1, "#5e0d10")], .4, .35, .7)
    k.add(circle(cx, cy, r, ball))
    for pts, side in (("57,42 66,54 77,62 87.4,70", 1), ("14.6,85 25,92 34,102 41,113.4", -1)):
        p = [tuple(map(float, a.split(","))) for a in pts.split()]
        k.add(pen(pts, "#e9c9c0", .8))
        for i in range(13):
            t = .04 + i * .077
            a, b, c, d = p
            f = lambda j: a[j] * (1 - t) ** 3 + 3 * b[j] * t * (1 - t) ** 2 + 3 * c[j] * t * t * (1 - t) + d[j] * t ** 3
            x, y = f(0), f(1)
            k.add(path(f"M{x - 3.6:.1f} {y + .2:.1f}L{x:.1f} {y:.1f}L{x + (.4 if side > 0 else -.2):.1f} {y - 3.8 if side > 0 else y + 3.6:.1f}", "none", stroke="#fbf1ec", sw=1.15, cap="round"))
    k.add(g(lab(-6, -2, "CURE", 21, "#fdf6f0", 40, IMP, "400") + lab(8, 20, "ALS", 23, "#fdf6f0", 34, IMP, "400"), 50, 76, rotate=-8))


@nc("Autism Society of North Carolina")
def autism(k):
    flight(k, "AS", x0=111, x1=236, sx=268)
    k.add(nc_shape(54, 65.5, 86, "#4fb748"), lab(55, 95, "Autism Society", 11.4, INK, 74, HUMAN, "500"), lab(55, 104, "of North Carolina", 9, INK, 69, HUMAN, "500"))


# ------------------------------------------------------------------ teams

@nc("Carolina Hurricanes")
def hurricanes(k):
    flight(k, "CH", x0=113, x1=240, sx=268.5)

    def arm(a0, sweep, c, r0=1, r1=.4, fat=.42):
        """A curling band that thins out as it winds to the middle."""
        out, inn = [], []
        for i in range(41):
            t = i / 40
            a = math.radians(a0 + sweep * t)
            ro = r0 + (r1 - r0) * t ** 1.5
            th = fat * math.sin(math.pi * min(1, .16 + t * .84)) ** .8
            out.append((ro * math.cos(a) * 41, ro * math.sin(a) * 41))
            inn.append(((ro - th) * math.cos(a) * 41, (ro - th) * math.sin(a) * 41))
        return poly(out + inn[::-1], c)
    storm = circle(0, 0, 43.4, WHITE, stroke="#b9bcc2", sw=1.2)
    storm += arm(88, 235, "#1b191b") + arm(-92, 235, "#d8202c")
    # white streaks part the bands from the eye
    storm += path("M-24 9C-27 -6 -14 -21 5 -21C-9 -17 -18 -7 -16 6Z", WHITE) + path("M24 -9C27 6 14 21 -5 21C9 17 18 7 16 -6Z", WHITE)
    storm += circle(0, 0, 15.6, "#1b191b") + circle(1.4, 0, 11.6, "#d8202c") + circle(1.4, 0, 4.6, "#1b191b")
    k.add(g(g(storm, s=1, sy=.52), 60.5, 78, rotate=-13))


@nc("Charlotte Hornets")
def hornets(k):
    flight(k, "BZ", x0=122, x1=256, sx=276)
    teal, navy, sky = "#1f93a4", "#2a2a6a", "#3fb4d8"
    ol = dict(stroke=navy, sw=.9)
    # wings, body with striped tail, arms, shoes, ball
    o = blob("45,70 38,62 30,55 23,54! 25,61 31,66 25,66! 29,72 38,76 45,75", "#f3f7fb", **ol) + pen("43,71 35,64 27,57", "#a9b8cc", .8) + pen("42,73 35,70 29,68", "#a9b8cc", .7)
    o += blob("54,70 58,62 63,58 66,59! 65,66 61,71 55,74", "#f3f7fb", **ol) + pen("56,70 60,64 64,61", "#a9b8cc", .7)
    o += blob("41,79 47,77 54,79 57,85 53,92 45,94! 35,92 38,86", sky, **ol)
    o += "".join(pen(p, navy, 1.9) for p in ("42,80 45,85 44,93", "47,79 50,85 49,93", "52,80 54,85 53,91"))
    o += pen("40,85 33,84 28,88", navy, 5) + pen("40,85 33,84 28,88", teal, 3.2) + blob("30,84 24,82 21.6,87 23,91 32,90", teal, **ol) + pen("24,91 31,90.4", WHITE, 1)
    o += pen("55,88 60,89 63,91", navy, 4.6) + pen("55,88 60,89 63,91", teal, 3) + blob("60,88 65,89 68,92 60,93", teal, **ol)
    o += pen("54,80 60,79 65,78", navy, 4.4) + pen("54,80 60,79 65,78", teal, 2.8)
    o += circle(71.6, 77, 7.4, "#e2702a", stroke="#7a2e12", sw=.9) + pen("64.6,75 71,78 78.6,75.6", "#7a2e12", .7) + pen("70,70 73,77 71,84.2", "#7a2e12", .7) + pen("66,72 68.6,77 66.6,82.6", "#7a2e12", .7)
    # head: antennae, brow, eyes and grin
    o += pen("44,63 42,57 37,55", navy, 1.3) + pen("52,63 54,57 58,55.6", navy, 1.3) + circle(37, 55, 1.4, navy) + circle(58, 55.6, 1.4, navy)
    o += blob("40,66 44,61.6 52,61.4 57,66 57.4,74 53,80 45,80 40,74", teal, **ol) + blob("39.6,67 44,60.6 52,60.4 57.6,66 53,66.6 49,69 44,67", "#5a4aa8", **ol)
    o += blob("42,68.4! 48,71! 46,74 43,72.6", WHITE, stroke=navy, sw=.6) + blob("56,68! 50,71! 52,74 55,72", WHITE, stroke=navy, sw=.6) + circle(46, 71.6, .9, navy) + circle(52, 71.6, .9, navy)
    o += blob("44,75.4! 49,77 54.6,74.8! 52,78.6 47,79", WHITE, stroke=navy, sw=.6)
    k.add(o, ring(49, 73, 28.6, "CHARLOTTE", "", 12.4, teal, (136, None), OLDSERIF, "700"), ring(49, 65, 37.6, "", "HORNETS", 12.4, teal, (None, 78), OLDSERIF, "700"))


@nc("Durham Bulls")
def durham(k):
    flight(k, "DB", x0=133, x1=257, sx=104)
    coat, hi, tan = "#2a1a16", "#6b4030", "#b06a3c"
    d = "M39 46H66C81 46 86.5 56 86.5 75.4C86.5 95 81 105 66 105H39V95H44.6V56H39Z"
    hole = "M59.6 57.4H64C71 57.4 73 63 73 75.4C73 88 71 93.6 64 93.6H59.6Z"
    o = []
    # hind quarters and tail behind the letter
    o += [pen("44,72 36,66 30,72 29,79", coat, 2), blob("30,76 27,80 27.6,85 31,83", coat),
             blob("46,68 38,72 37,80 40,88 33,92 28,99 25.4,105! 32,106.4! 33,101 41,97 46,98", coat), pen("41,76 40,82 43,89 36,94", hi, 1.2), blob("25.4,103! 32,104! 31.6,108! 24,107!", tan)]
    o += [path(d, "none", stroke="#b98a5c", sw=4.6, join="round"), path(d, "none", stroke=WHITE, sw=2.8), path(d, "#2466b4"), path(hole, coat)]
    # shoulders bursting through the bowl, head lowered to the right
    o += [blob("61,60 67,53 75,51 82,55 87,64 88,74 84,84 76,90 66,92 61,84", coat), pen("66,58 63,68 66,80", hi, 1.3), pen("72,68 70,78 74,87", hi, 1.1)]
    o += [blob("74,80 82,77 90,80 91,86 86,89 84,95 78,94.6 80,87 73,87", tan, stroke=coat, sw=.8), blob("66,84 72,85 77,91 74,97 68,98.6 69,92 64,90", tan, stroke=coat, sw=.8)]
    o += [blob("72,54 71,47 74,43.6 75,49 79,53", "#e8d6b4", stroke=coat, sw=.8), blob("85,54 90,52 92.6,46.4 93.8,52.6 90,58", "#e8d6b4", stroke=coat, sw=.8)]
    o += [blob("72,55 78,51.6 86,53.6 89.6,59 91,66 89,73 84,75.4 79,72 75,65", coat, stroke="#0d0806", sw=.6), blob("80,54 84,55 87,62 88.6,69 86,72 82,67", "#f1ece6"),
             blob("83,69 88,66 91.4,69 90,74 85,75.6", "#c98a72", stroke=coat, sw=.6), circle(86, 71.8, .8, coat), circle(89.4, 70.8, .7, coat),
             path("M76.6 59.4L82 61.6L78 63.6Z", WHITE), circle(79.6, 61.7, .9, "#c8202c"), path("M88 59.6L89.8 61.8L88.4 62.6Z", WHITE)]
    k.add(g("".join(o), 2.6, 5.4, .94))


@nc("Carolinas Golf Association")
def golf(k):
    flight(k, "CG", x0=112, x1=239, sx=266)
    cx, cy = 63, 75
    navy = "#22327e"
    fld = em.clip(k, "field", f"M{cx - 26} {cy}A26 26 0 0 1 {cx + 26} {cy}A26 26 0 0 1 {cx - 26} {cy}Z")
    k.add(circle(cx, cy, 37, navy, stroke="#a9aeb8", sw=1.4), circle(cx, cy, 26.6, WHITE),
          fld(rect(36, 48, 54, 30, "#a9cdf0"), blob("30,74 44,70 58,73 72,70.4 96,74! 96,104! 30,104!", "#4fae48"), blob("30,90 50,86 74,90 96,87! 96,104! 30,104!", "#3f9a3e")),
          ring(cx, cy, 28.7, "· CAROLINAS ·", "GOLF ASSOCIATION", 7.6, WHITE, (140, 176)), lab(47, 82, "EST", 4, "#234a2a", 7), lab(80, 82, "1909", 4, "#234a2a", 10))
    top, low = em.clip(k, "shirt", "M30 40H100V77H30Z"), em.clip(k, "legs", "M30 77H100V110H30Z")
    man = lambda c: g(motifs.golfer(c), 45, 50, .43)
    k.add(g(man("#3a2a1c"), .5, .5), top(man("#f0e2c0")), low(man("#6a4326")), rect(59.6, 76, 9, 1.6, INK))


# ------------------------------------------------------------------ plates with their own ground

def full_number(k, x0, x1, y, h, fill, s=7, n=4, inner=None, chars=None):
    k.over(dies.fit(chars or k.number(n), x0, x1, y, h, s, fill, .8, inner=inner, inner_w=.7))


@nc("Choose Life")
def choose_life(k):
    k.face = "#e6ebf1"
    k.add(rect(0, 0, 300, 34, k.lin([(0, "#1f4a9c"), (.72, "#2a56a8"), (1, "#7f9cce")])), rect(0, 115, 300, 35, k.lin([(0, "#3f7a3a"), (.2, "#1d5a22"), (1, "#154a1a")])))
    k.over(lab(152, 23.5, "CHOOSE LIFE", 20, WHITE, 138, "'Gill Sans','Trebuchet MS',sans-serif", "700"), circle(63.6, 17, 3.4, WHITE), circle(237, 17, 3.4, WHITE))
    navy = "#1c2148"
    # the boy's curls and face, then the girl's braids, bow and face
    k.add(blob("27,64 26,54 31,46 40,41 52,40.6 61,46 65,54 64,62 59,64 44,58 33,68", navy))
    k.add("".join(circle(x, y, r, navy, stroke=navy, sw=1.6) for x, y, r in ((28, 52, 3), (26, 59, 2.6), (32, 45.6, 3), (39, 41.6, 3), (47, 40, 3), (55, 41.6, 3), (61.6, 46, 3), (64.8, 52, 2.6), (28, 66, 2.6), (65, 58, 2.4))) +
          "".join(pen(p, "#737ab4", .9) for p in ("32,50 35,46 38,49", "41,46 44,43 47,46.6", "50,45 53,43 56,47", "30,58 32,55 34,58", "57,51 60,50 61,54")))
    k.add(blob("33,56 40,51 50,51 58,54 61,62 59,73 53,82 45,85 38,82 34,75 30,72 30,66 33,65", "#f3d3b8", stroke=INK, sw=1.5))
    k.add(circle(42, 61, 1.5, INK), circle(53, 60.6, 1.5, INK), pen("47.6,62 49.6,67 46.4,68.4", INK, 1.1), pen("39,71 45,76.6 53,73.6", INK, 1.5), pen("38,69.6 40,71.8", INK, 1), pen("39.4,57 42,55.6", INK, 1), pen("51,55.4 54,56", INK, 1))
    k.add(blob("66,66 74,60 88,60 96,66 99,76 97,84 101,95! 95,94 93,100! 88,92 70,92 66,99! 63,93 57,95! 61,84 62,74", navy))
    k.add(blob("66,76 72,69 84,68 91,74 92,84 88,93 80,97 71,95 66,87", "#9a5a3a", stroke=INK, sw=1.4), blob("66,76 72,66 82,65 92,74 86,73 80,70.6 73,73", navy))
    k.add(pen("70,81 73,79.6 76,81", INK, 1.4), pen("82,81 85,79.6 88,81", INK, 1.4), pen("79,82 80.6,85 78,86", INK, 1.1), pen("71.6,87.4 79,92 87,87.4", INK, 1.5))
    k.add("".join(pen(p, "#5a62a0", .8) for p in ("65,70 63,80 60,90", "95,70 96,80 97,90", "68,68 74,63", "86,63 92,67")))
    k.add(blob("81,60 74,52 74,62 75,66", "#d8262e", stroke="#7a1016", sw=.7), blob("81,60 90,51 95,58 90,65", "#d8262e", stroke="#7a1016", sw=.7), circle(81.6, 60.6, 2.8, "#e8444a", stroke="#7a1016", sw=.6))
    full_number(k, 116, 250, 39, 68, "#121216", 8.4)
    stack(k, "CL", 271, 38, 19, 30, 4.8, 7, INK)
    bottom(k, WHITE, 142, 243, 27, 148)


def curl(cx, cy, r, c, w, turns=2.1, a0=0):
    pts = []
    for i in range(int(turns * 12) + 1):
        a = math.radians(a0 + i * 30)
        q = r * (.12 + .88 * i / (turns * 12))
        pts.append((round(cx + q * math.cos(a), 1), round(cy + q * math.sin(a), 1), False))
    return path(sm(pts, close=False), "none", stroke=c, sw=w, cap="round")


@nc("Donate Life")
def donate_life(k):
    k.face = "#dfe8e6"
    lime = "#d3e08a"
    for y, h, name in ((0, 38, "top"), (118, 32, "foot")):
        k.add(rect(0, y, 300, h, "#b9c79a"))
        c = em.clip(k, name, f"M0 {y}H300V{y + h}H0Z")
        spots = ((50, 22, 15, 20), (122, 21, 14, 200), (190, 24, 14, 90), (256, 18, 14, 300)) if y == 0 else ((17, 132, 12, 60), (118, 134, 14, 0), (196, 138, 13, 140), (284, 130, 11, 250))
        k.add(c(*(curl(x, yy, r, lime, 4.2, 2, a) for x, yy, r, a in spots)))
    k.over(lab(151, 28, "Organ Donors Save Lives", 16.4, INK, 162, CONDENSED, "700"))
    k.add(g(clubs.donate_life("#8fc4de", "#b9d46a", w=66), 60, 78), lab(97, 48, "®", 5, INK))
    full_number(k, 120, 246, 44, 67, "#15181c", 7.4)
    stack(k, "DL", 275, 44, 18, 29, 4.6, 8, "#15181c")
    bottom(k, "#15181c", 143, 252, 27, 150)


# ------------------------------------------------------------------ places and people

@nc("Historic Lighthouse")
def lighthouse(k):
    flight(k, chars=k.number(4) + "H", x0=128, x1=286)
    tower = "M38.6 57H43.4L47.2 107H34.8Z"
    c = em.clip(k, "tower", tower)
    k.add(blob("26,116 34,112.6 48,112.6 62,115.6 50,117.6 34,117.6", "#8d9196"), path(tower, WHITE), c(*(poly([(30, 66.6 + i * 13 + 5), (52, 56.6 + i * 13), (52, 63.2 + i * 13), (30, 73.2 + i * 13 + 5)], INK) for i in range(-1, 5))),
          path(tower, "none", stroke=INK, sw=.7), path("M34.6 106.6H47.4L48.4 114.6H33.6Z", "#a8262a", stroke=INK, sw=.6), path("M36.8 107V114M39.6 107V114M42.4 107V114M45.2 107V114", "none", stroke="#5e1114", sw=.7),
          rect(37, 55.4, 8, 2, INK), rect(38, 53.6, 6, 1, INK), rect(39.4, 47.6, 3.2, 6.4, "#4a4c52", stroke=INK, sw=.6), path("M38.4 48L41 44L43.6 48Z", INK), line(41, 44, 41, 41.6, INK, .8))
    k.add("".join(lab(80, y, t, 9.6, INK, w, CONDENSED, "700", style="italic") for y, t, w in ((59, "GUARDIAN", 38), (70.6, "OF THE", 26), (82.2, "GRAVEYARD", 44), (93.8, "OF THE", 26), (105.4, "ATLANTIC", 36))))


@nc("Home Care and Hospice")
def home_care(k):
    k.face = k.lin([(0, "#235a8e"), (.5, "#2b659b"), (1, "#22568a")])
    swoop = "#7da6d6"
    k.add(path("M92 0C112 26 100 74 62 120C78 104 150 60 158 0H148C142 48 104 80 88 92C104 58 106 24 100 0Z", swoop, .55),
          path("M6 62C2 30 40 22 60 36C52 32 20 34 12 62C6 92 40 126 70 142L62 146C34 130 4 104 6 62Z", swoop, .6), path("M96 116C100 130 96 142 88 150H104C108 138 106 124 102 114Z", swoop, .5))
    k.add(rect(107, 30, 200, 91, "#e6ebf0", rx=6))
    heart = "M57 104C30 98 8 86 8 66C8 50 28 46 38 62C40 48 56 36 68 42C74 45 76 50 75 56L64 68V100Z"
    house = "M64 72L80 56L98 73V102H64Z"
    k.add(path(heart, "#161718", stroke="#161718", sw=9, join="round"), path(house, "#161718", stroke="#161718", sw=6, join="round"), rect(87.4, 53.6, 6, 12, "#161718"))
    k.add(path(heart, "#e5342f"), path("M12 66C13 55 25 52 33 62", "none", stroke="#f47a6c", sw=1.6, cap="round", opacity=.8), path("M61.6 72L60 104L70 104", "none", stroke="#f2b8a8", sw=.8), path(house, "#eef2f4"))
    k.over(lab(148, 19, "HOME CARE & HOSPICE", 20.5, "#eef3f6", 170, OLDSERIF, "700"))
    full_number(k, 122, 261, 37, 75, "#141ba0", 8, inner="#5a63d8")
    stack(k, "HH", 279.6, 38, 19, 33, 5.2, 7, "#1b4f7c")
    bottom(k, "#eef3f6", 145, 262, 27.5, 150)


@nc("HOMES4NC")
def homes(k):
    flight(k, "RE", x0=123, x1=255, sx=272, red="#a5121e")
    navy, gold = "#23386f", "#f4d92a"

    def person(x, y, h, arms=True):
        s = h / 20
        out = circle(0, -17.6, 2.5, gold) + path("M-2.6 -14.4H2.6L3.4 0H-3.4Z", gold)
        return g(out + (path("M-2 -13L-6 -19M2 -13L6 -19", "none", stroke=gold, sw=1.9, cap="round") if arms else ""), x, y, s)
    k.add(*(person(x, y, h, a) for x, y, h, a in ((26, 90, 22, 1), (38, 90, 25, 1), (49, 90, 22, 0), (59, 90, 24, 1), (68, 90, 21, 0), (94.6, 90, 22, 1), (105, 90, 23, 1))))
    k.add(circle(82, 65.4, 3.2, gold), path("M78 70H86.6V83.6H90V89H86.6V96.6H79.6V89H72.6V83.6Z", gold, stroke=WHITE, sw=.7), path("M79.6 77L76.6 83.6H79.6Z", WHITE))
    for x, t, w in ((47, "HOMES", 50), (101, "NC", 20)):
        k.add(lab(x, 91, t, 17.4, WHITE, w, OLDSERIF, "700", stroke=WHITE, sw=1.6), lab(x, 91, t, 17.4, navy, w, OLDSERIF, "700"))
    k.add(line(22.6, 95.4, 76, 95.4, "#8d9cc4", .9), line(91.6, 95.4, 111, 95.4, "#8d9cc4", .9))


@nc("Juvenile Diabetes Research Foundation")
def jdrf(k):
    flight(k, "JD", x0=112, x1=240, sx=265)
    red = "#e0262b"
    shoe = "38,45 44,48.6 47,43.6! 49,49 58,46.6! 54.6,52 57,57! 52.6,58 54,64 57,70 63,75 69,77.6 71.6,82 71,86.4! 42,86.4! 39,80 38,72 34.6,64 33,56 37,53!"
    k.add(pen("27,86.6 36,86 42,87.8 56,88 74,86.6", INK, 2), pen("33,54 31,64 36,74 38,84", INK, 1.6))
    k.add(blob(shoe, red, stroke=INK, sw=2), blob("60,76 66,76.6 71,81 70.6,85.6! 58,85.6! 58,80", WHITE, stroke=INK, sw=1.2), pen("42,83.6 58,83.6", WHITE, 1.3))
    k.add(circle(42, 59.4, 2.9, WHITE, stroke=INK, sw=1), "".join(pen(p, INK, 1.7) + pen(p, WHITE, .7) for p in ("48,60 54,58.6", "49,65.6 55,64", "51,71 57.6,69.4", "54,76 60.6,74")),
          pen("41,66 43,75 48,82", "#a5161c", 1.2), pen("40,50.6 46,53 52,52", "#a5161c", 1))
    k.add(lab(61, 113, "JDRF", 26, "#1b86c8", 68, SANS, "700", style="italic"))


@nc("Keeping the Lights On")
def lights_on(k):
    k.face = "#fdfdfd"
    k.add(path("M0 97C14 90 28 90 40 94C54 90 64 90 76 98C88 102 96 110 110 113C126 114 138 122 152 124V150H0Z", "#6f86c8"), path("M0 116C22 108 44 112 66 118C92 116 112 122 136 130V150H0Z", "#5670b4"),
          path("M196 124C230 118 266 124 300 122V150H200Z", "#7cc8cc"), path("M206 134C240 126 270 130 300 126V150H200Z", "#f0dc9c"), path("M214 142C246 134 276 138 300 134V150H214Z", "#e8c878"),
          path("M118 126C140 114 164 122 184 118C204 116 222 128 240 134C228 142 214 146 200 150H112Z", "#7ba068"), path("M112 138C140 128 172 134 204 128C216 134 220 142 214 150H112Z", "#5f8a50"))
    b = "#0d0d10"
    k.add(rect(34.4, 8, 8.8, 107, b), rect(10, 14.6, 57, 4.6, b), rect(10, 27.6, 57, 4.6, b))
    for x in (14, 25, 53, 63):
        for y in (14.6, 27.6):
            k.add(path(f"M{x - 2.6} {y}V{y - 3.4}H{x - 1.6}V{y - 5.4}H{x + 1.6}V{y - 3.4}H{x + 2.6}V{y}Z", b))
    k.add(path("M18 19L35 38M59 19L42 38M22 32L35 44M55 32L42 44", "none", stroke=b, sw=1.5))
    # the lineman: hard hat, back leaning off the belt, knees bent, spikes in the wood
    k.add(blob("48,51 49.6,46.4 53.6,44.8 58,46.6 59.6,51! 47,52!", b), blob("49,51 58,51 57.6,55.6 54,57.6 49.6,56", b),
          blob("52,56 60,55 66,60 69,69 70,79 68,87 61,89 55,86 55,76 53,66", b), pen("60,60 52,64 44,60", b, 4), pen("62,63 53,71 44,69", b, 4), pen("66,82 55,79 40,82", b, 1.6),
          pen("63,84 52,84 49,90 49.6,98 46,103", b, 5.6), pen("64,86 57,90 52,93 53,100 47,107", b, 5), pen("44,104 51,103", b, 2.6), pen("44,108 52,107", b, 2.6), blob("65,79 73,80 72.6,90 67,90", b))
    k.over(lab(152, 15.6, "KEEPING THE LIGHTS ON", 13.4, b, 160, "Futura,'Avenir Next','Helvetica Neue',Arial,sans-serif", "700", stroke=b, sw=.5))
    full_number(k, 112, 243, 36, 70, b, 7.4)
    stack(k, "LW", 277.6, 36, 18, 32, 4.8, 6, b)
    bottom(k, b, 143, 257, 26, 151.6)


@nc("Kick Cancer for Kids")
def kick_cancer(k):
    flight(k, "KC", x0=99, x1=234, sx=278, red="#c81a26")
    gold = k.lin([(0, "#f29a2e"), (.45, "#f7b52c"), (1, "#f6e23a")])
    k.add(hand("#2f8fd4", 36, 40, 28, 12), hand("#a5cf3e", 18.6, 58, 27, -22, True), hand("#e85aa8", 56, 66, 22, 14), hand("#6fc04a", 31, 85, 21, -8))
    k.add(blob("17,83! 9,74! 24,62 31,49 38,38 45,44 42,50 37,49 30,63 26,75", gold), blob("52,87! 38,81! 33,64 26,50 25,37 34,28 44,33 47,43 41,59 45,74", gold), blob("30,49 30,41 36,37 42,42 41,50 36,58", WHITE),
          pen("33.6,48 35,42.6 38.6,43.6 38,49.6 35,52", "#2f7ac8", 2.2), pen("40,64 33,74 24,82", "#e08a1e", .9))
    purple = "#4a3590"
    k.add(lab(40, 107, "KICK CANCER", 13.4, purple, 73, HAND, "700"), lab(43, 120.4, "FOR KIDS", 13.4, purple, 50, HAND, "700"))


@nc("Litter Prevention")
def litter(k):
    flight(k, "LP", x0=112, x1=239, sx=261)
    k.add(circle(54, 78, 34.6, "#ffffff", .75), lab(55, 86.6, "Litter", 27, INK, 64, HUMAN, "600"), line(31, 55, 77, 101, "#e02229", 5.4, cap="butt"), circle(54, 78, 35, "none", stroke="#e02229", sw=5.4))


@nc("NC Maritime Museum")
def maritime(k):
    flight(k, "MM", x0=114, x1=240, sx=270)
    navy, blue, lt = "#1a2c4c", "#5f86ae", "#a9c4dc"
    f = em.clip(k, "sun", "M-26.6 0A26.6 26.6 0 0 1 26.6 0A26.6 26.6 0 0 1 -26.6 0Z")
    disc = circle(0, 0, 36.6, navy) + circle(0, 0, 35, "none", stroke="#8fa0b8", sw=.6) + circle(0, 0, 27.4, WHITE)
    sea = blob("-30,14! -14,12 4,14 18,11 30,14! 30,30! -30,30!", "#8fb2cc") + "".join(pen(p, c, 1.4) for p, c in (("-8,17 4,18.6 14,16.6", "#f6e81e"), ("2,21 12,20 20,21.4", "#f6e81e"), ("-14,22 -4,23.6 6,24", WHITE), ("14,14 20,15 26,13.6", WHITE)))
    fish = blob("-17,14 -14,4 -7,-5 1,-11 10,-13 18,-11 22,-7.6 27,-5.6 24,-3.6 19,-4 14,0 6,3 -2,8 -8,16", blue, stroke=navy, sw=1.1)
    fish += blob("-16,10 -13,3 -6,-6 2,-11.4 10,-13 16,-11.8 8,-10 -2,-3 -10,6", navy) + blob("4,2 12,-1 19,-4.4 23,-4 18,-2.4 12,1.6 4,4 -4,9 -7,14 -9,13 -3,6", lt) + blob("-2,-9.6 -4,-16.6 -9,-19! 0,-19.4 7,-12.6", navy)
    fish += blob("4,1 3,8 -3,13! 0,5 1,0", navy) + blob("10,-1 10.6,4 7,8.6! 7,2", navy) + circle(17.6, -7.6, 1, navy) + pen("19,-5 23,-5.8 26,-5.4", navy, .7)
    splash = blob("-25,15 -24,10 -20,12 -19,7 -15,10 -12,8 -9,13 -5,13 -4,17 -9,20 -20,20", WHITE, stroke=navy, sw=.6) + "".join(circle(x, y, .8, WHITE) for x, y in ((-20, 4), (-16.6, 4.6), (-10, 5.6), (-23, 6.6)))
    k.add(g(disc + f(rect(-28, -28, 56, 56, "#f6e81e"), sea, fish, splash) + ring(0, 0, 28.4, "PROTECT WILD", "DOLPHINS", 7.4, WHITE, (150, 88)), 57, 77.6, 1.17, 1))


@nc("NC Master Gardener")
def gardener(k):
    flight(k, "MG", x0=136, x1=261, sx=118)
    zinc = k.lin([(0, "#b9bcc0"), (.25, "#ffffff"), (.55, "#f0f1f2"), (.85, "#8c9096"), (1, "#54575c")], 0, 0, 1, 0)
    ol = dict(stroke=INK, sw=1)
    red, navy = "#b8323c", "#23386f"
    k.add(pen("24,68 16,60 18,49 28,44 37,48 39,57", INK, 3) + pen("24,68 16,60 18,49 28,44 37,48 39,57", "#eceef0", 1.3))
    k.add(blob("38,72! 46,66 53,53! 55.4,54.4! 49,70 39,82!", zinc, **ol), blob("50.6,49.6! 58.6,44.6! 60,48 57.6,57! 52.6,53", "#cfd2d6", **ol), pen("58.4,45 60.4,50 58,56.4", INK, 1.4))
    k.add(path("M21 58C27 55 35 55 40 58L42.6 91C37 95.6 24 95.6 18.6 91Z", zinc, **ol), em.ellipse(30.5, 58, 9.5, 2.6, "#6a6d72", stroke=INK, sw=.9), pen("20.2,66 30,69 40.6,66", "#6a6d72", .8), pen("19.4,85 30,88.6 42,85", "#6a6d72", .8),
          "".join(line(x, 70 + i % 2 * 3, x + .5, 84, "#7d8187", .6) for i, x in enumerate((36, 37.6, 39.2, 40.4))))
    k.add("".join(lab(54, y, t, 11, red, w, SERIF, "500", anchor="start") for y, t, w in ((72, "Extension", 47), (82.4, "Master", 34), (92.6, "Gardener", 46))))
    k.add(rect(14.4, 98, 87, 1.7, red), rect(14.4, 101, 87, 1.9, navy), lab(58, 110.6, "NC COOPERATIVE EXTENSION", 6.4, INK, 87, SANS, "800"))


@nc("Mountains-to-Sea Trail")
def mst(k):
    flight(k, "HK", x0=114, x1=241, sx=266)
    green, brown = "#1b7a4a", "#8c5217"
    sign = em.clip(k, "sign", "M11 43H90A2.6 2.6 0 0 1 92.6 45.6V113.4A2.6 2.6 0 0 1 90 116H11A2.6 2.6 0 0 1 8.4 113.4V45.6A2.6 2.6 0 0 1 11 43Z")
    ridge = "M4 78L20 65L24.6 62.4L34 70L40 67.6L52 74L57 74C58 78 62 78 63.4 75C65 79 69 79 70.6 75.6C72 79 76 79 77.6 75.6C79 79 83 79 84.6 75.6C86 78 90 78 96 76"
    k.add(sign(rect(8, 43, 86, 74, green), path(ridge + "V120H4Z", brown), path(ridge, "none", stroke=WHITE, sw=1.7, join="round"), g(path(ridge, "none", stroke=WHITE, sw=1, join="round"), 0, -3)))
    k.add(lab(50.6, 55, "MOUNTAINS-TO-", 9, WHITE, 66, CONDENSED, "700"), lab(51.6, 65, "SEA TRAIL", 9, WHITE, 40, CONDENSED, "700"), lab(71.6, 109, "MST", 21, WHITE, 37, CONDENSED, "700"))

    def walker(stick):
        o = circle(9.4, 3.4, 3, WHITE) + blob("5.6,1.6 9,-.6 13,2 14.6,3.6 9,2.8", WHITE) + blob("6,7 10.6,7 12.6,13 12,20 6.6,20 6,13", WHITE) + blob("5.4,6.6 1,8 -.6,13 .6,19.6 5,19.6", WHITE)
        o += pen("10.4,20 13,26 11.6,32 13,36.6 15.6,37", WHITE, 3.4) + pen("7.6,20 7,27 3.4,31 1,36", WHITE, 3.2) + pen("1,35.6 4,37.6", WHITE, 2.2) + pen("11,10 15.6,14.6 19,14", WHITE, 2)
        return o + (line(18, 11, 23, 37, WHITE, 1) if stick else "")
    k.add(g(walker(False), 13, 74, .98), g(walker(True), 31.6, 72, 1.06))


@nc("National Multiple Sclerosis Society")
def ms_society(k):
    flight(k, "MS", x0=137, x1=265, sx=109)
    k.add(lab(45, 68.4, "MS", 31, "#f08a24", 49, "'Trebuchet MS','Gill Sans',sans-serif", "700"),
          path(sm("13,62.4! 26,64.2 40,63.4 56,59 76,49.6! 60,61 42,67.4 25,67.8 13,65!"), INK))
    k.add("".join(lab(20.6, y, t, 6.6, INK, w, HUMAN, "600", anchor="start") for y, t, w in ((82, "National", 24), (89.4, "Multiple Sclerosis", 49), (96.8, "Society", 20), (108.6, "1-800 FIGHT MS", 43))))


@nc("Native American")
def native(k):
    flight(k, "AI", x0=136, x1=265, sx=106)
    cx, cy, bk, gy = 60.6, 67, "#17171a", "#8d8d94"
    dome = em.clip(k, "dome", "M33 66C33 50 44 39 60.6 39C77 39 88 50 88 66C88.6 80 86 86 84 90H37C35 86 32.6 80 33 66Z")
    # the bonnet's feathers fan up from the brow band, white with black tips
    fan = ""
    for i in range(9):
        a = -80 + i * 20
        fan += g(blob("0,0! -4.6,-10 -5,-22 0,-29 5,-22 4.6,-10", WHITE, stroke=bk, sw=.8) + blob("-4,-23.4 -2.8,-27 0,-29 2.8,-27 4,-23.4 0,-20.6", bk) + line(0, -3, 0, -17, gy, .8) + path("M-3.6 -10L-1 -7.6M3.4 -13L1 -10.4", "none", stroke=gy, sw=.7), cx, cy, rotate=a)
    k.add(path("M33 66C33 50 44 39 60.6 39C77 39 88 50 88 66C88.6 80 86 86 84 90H37C35 86 32.6 80 33 66Z", WHITE, stroke=bk, sw=1.6), dome(fan))
    k.add(rect(57, 69, 7.6, 25, "#f0d322", stroke=bk, sw=.8), "".join(circle(60.8 + d, y, 1, c) for d, y, c in ((-1.4, 78, "#1f8a4c"), (1.6, 82, "#d8262e"), (-1, 86, "#2a62b4"), (1.4, 90, "#1f8a4c"))))
    for x in (41, 49.6, 71.6, 80.4):       # trailers hanging either side
        k.add(blob(f"{x - 3.6},71 {x - 4.4},82 {x - 4.2},95 {x},105 {x + 4.2},95 {x + 4.4},82 {x + 3.6},71", WHITE, stroke=bk, sw=.9), blob(f"{x - 4.3},90 {x - 3.8},98 {x},105 {x + 3.8},98 {x + 4.3},90 {x},87.6", bk),
              line(x, 74, x, 88, gy, .8), blob(f"{x - 3},72 {x},69 {x + 3},72 {x + 2},78 {x},80 {x - 2},78", bk))
    k.add(rect(33.4, 63.4, 27.4, 5.6, bk), rect(60.8, 63.4, 27, 5.6, "#d8262e", stroke=bk, sw=.7), "".join(path(f"M{x} 69L{x + 3} 63.6L{x + 6} 69Z", WHITE) for x in (36, 44, 52)),
          "".join(path(f"M{x} 63.8L{x + 3} 69L{x + 6} 63.8Z", "#f0d322") for x in (64, 72, 80)), circle(cx, 66, 4, "#f0d322", stroke=bk, sw=.9), circle(cx, 66, 1.5, "#d8262e"))
    k.add(lab(60.6, 113, "American Indians", 7, "#3a3b40", 55, SANS, "700"))


@nc("Nurses")
def nurses(k):
    flight(k, prefix="N", x0=130, x1=288)
    navy, pale = "#1b3a68", "#a9cdea"
    lamp = blob("-22,-4 -14,-3 0,-4 13,-6! 14,0 6,8 -4,10 -13,7 -19,1", pale) + path("M-6 9H4L6 15H-8Z", pale) + rect(-10, 14.6, 18, 2.4, pale) + pen("12,-5 19,-13 25,-9 23,1 11,3", pale, 2.8) + blob("-22,-5 -25,-9 -22.6,-14 -20,-9", pale)
    seal = circle(0, 0, 38, WHITE) + circle(0, 0, 33.8, "none", stroke=navy, sw=8.4) + ring(0, 0, 31.4, "100 YEARS OF NURSING IN NC", "MARCH 3, 1903", 6.6, WHITE, (196, 96)) + lamp
    k.add(g(seal, 54.5, 77, 1.08, 1))
    for y, t, w in ((67.6, "First", 34), (81.4, "in", 13), (95.2, "Nursing", 50)):
        k.add(lab(55, y + .6, t, 13.6, "#5a1016", w, SERIF, "700"), lab(54.4, y, t, 13.6, "#c41f2c", w, SERIF, "700"))


@nc("Olympic Spirit")
def olympic(k):
    flight(k, chars=k.number(4) + "G", x0=127, x1=291)
    k.add(lab(54, 75, "USA", 33, "#e0202c", 56, IMP, "400"))
    # five plain discs stand where the rings' mark is printed
    k.add("".join(circle(x, y, 8.6, c) + circle(x, y, 5, WHITE, .28) for x, y, c in ((32, 90, "#2f86c8"), (54.6, 90, INK), (77.2, 90, "#d8323c"), (43.3, 103, "#f0b429"), (65.9, 103, "#2f9a52"))))


@nc("Order of the Long Leaf Pine")
def long_leaf(k):
    k.face = "#fdfdfd"
    navy = "#17426f"
    k.add(rect(0, 0, 300, 35, "#ec1f2b"), rect(0, 119, 300, 31, navy))
    k.over(lab(154, 14.6, "The Order of the", 13.4, WHITE, 121, SANS, "700"), lab(156, 30.4, "Long Leaf Pine", 13.4, WHITE, 111, SANS, "700"))
    gold, dk, pale, green = "#c9a56a", "#8a6632", "#efe0c0", "#1f5a42"
    cx, cy = 54.4, 77.4
    disc = circle(0, 0, 37.6, green, stroke="#12382a", sw=.8) + circle(0, 0, 36, "none", stroke=gold, sw=.7) + circle(0, 0, 28.6, gold, stroke=pale, sw=.9)
    disc += ring(0, 0, 30.3, "ORDER OF THE LONG LEAF PINE", "", 5.8, pale, (190, None))
    # long needles sweeping up both sides from a pair of cones
    for sg in (1, -1):
        for a in range(104, 176, 5):
            x, y = clubs.pol(32.4, a * sg)
            x2, y2 = clubs.pol(35, (a - 13) * sg)
            x3, y3 = clubs.pol(29.8, (a - 13) * sg)
            disc += path(f"M{x} {y}L{x2} {y2}M{x} {y}L{x3} {y3}", "none", stroke=pale, sw=.8, cap="round")
        disc += g(blob("0,-5 3,-2 3,3 0,6 -3,3 -3,-2", gold, stroke=dk, sw=.6) + path("M-2.6 -1L2.6 1.6M-2.6 1.6L2.6 -1", "none", stroke=dk, sw=.5), 5.4 * sg, 32.6, rotate=64 * sg)
    # the middle: Liberty standing with her pole and scroll, Plenty seated with a sheaf, hills and a ship behind
    disc += circle(0, 0, 24.4, k.rad([(0, "#dcbf8a"), (.7, "#cda870"), (1, "#b08848")], .4, .35, .7), stroke=dk, sw=.7) + circle(0, 0, 26.6, "none", stroke=dk, sw=.5)
    disc += "".join(line(*clubs.pol(24.8, a), *clubs.pol(27.8, a), pale, .8) for a in range(0, 360, 12))
    disc += pen("-23,-2 -14,-9 -6,-4 2,-10 12,-5 22,-8", dk, .8) + pen("-22,14 -8,17 8,17 21,13", dk, .8) + path("M10 -10L14 -10L13 -8H11ZM12 -10V-17L16 -11Z", pale, stroke=dk, sw=.4)
    disc += line(-13, -17, -13, 15, pale, 1.3) + path("M-15.6 -17C-15 -21 -11 -21 -10.4 -17Z", pale)
    disc += circle(-6, -11.4, 2.6, pale, stroke=dk, sw=.5) + blob("-8.6,-8 -3.4,-8 -2,-2 -2.4,6 0,15! -11,15! -9.4,4 -9.8,-3", pale, stroke=dk, sw=.6) + pen("-8,-6 -12,-4 -13,-7", pale, 1.8) + pen("-4,-6 0,-4 3,-7", pale, 1.8) + path("M1.6 -10L6 -11L7 -5L3 -4Z", pale, stroke=dk, sw=.5) + pen("-7,0 -7.6,8 -9,14", dk, .5) + pen("-4.4,0 -4.6,8 -3,14", dk, .5)
    disc += circle(9, -1.4, 2.5, pale, stroke=dk, sw=.5) + blob("6.4,2 11.6,2 13,7 18,9 19,15! 4,15! 5,8", pale, stroke=dk, sw=.6) + pen("11,4 15,3 17,-2", pale, 1.8) + "".join(line(17, 0, 17 + d, -7, pale, .8) for d in (-3, -1, 1, 3)) + pen("8,6 10,10 9,14", dk, .5) + pen("12,8 14,11 14,14", dk, .5)
    k.add(g(disc, cx, cy))
    full_number(k, 112, 237, 43, 65, "#2a47a4", 7)
    stack(k, "LL", 271.4, 44, 13, 29, 3.4, 5, "#1f1a5c")
    bottom(k, WHITE, 143.4, 278, 27.5, 149.4)


@nc("Prisoner of War")
def pow_plate(k):
    k.face = k.lin([(0, "#c3c8cc"), (.5, "#b7bdc1"), (1, "#aeb4b9")], 0, 0, 1, 1)
    b, grey = "#0d0d10", "#bcc2c6"
    cx, cy = 49, 71
    disc = em.clip(k, "disc", f"M{cx - 32} {cy}A32 32 0 0 1 {cx + 32} {cy}A32 32 0 0 1 {cx - 32} {cy}Z")
    k.add(circle(cx, cy, 32.4, b))
    # bowed head and shoulder in the plate's grey, the tower behind
    head = blob("44,50 50,45 58,44.6 65,48 69,54 70.6,60 72,64 75,68.6! 72,70.4 72.6,73.4 71,75.4 71.4,78.6 68,81.6 62.6,81 59.6,84 60,89 63,94 64,106! 14,106! 19,97 29,91 38,86 43,78 41.6,68 40.6,58", grey)
    tower = path("M26 58H37V68H26Z", grey) + path("M24 58L31.5 52L39 58Z", grey) + rect(28.4, 60, 6.2, 4.6, b) + path("M27 68V92M36 68V88M27 69L36 77L27 85M36 69L27 77L36 85", "none", stroke=grey, sw=1.5)
    k.add(disc(tower, head), disc(blob("52,81 58,83.6 60,88 58,92 52,88", b, opacity=.0)))
    k.add(path("M58 86C63 92 70 91 76 88L81 88L74 97L62 99Z", b))
    # wire strung below, then the motto
    for a in range(106, 256, 9):
        x, y = clubs.pol(35.4, a, cx, cy)
        k.add(g(em.ellipse(0, 0, 3.2, 1.7, "none", stroke=b, sw=1), x, y, rotate=a))
    k.add(ring(cx, cy, 40, "", "YOU ARE NOT FORGOTTEN", 7, b, (None, 136), SANS, "800"))
    # tall letters whose feet follow the disc
    for ch, x, w, foot in (("P", 15.6, 7.6, 51), ("O", 25, 7.6, 43), ("W", 34.4, 10.4, 38.4), ("M", 53, 9.6, 38.6), ("I", 63.6, 5, 41.6), ("A", 71, 9, 49.6)):
        k.add(dies.run(ch, x, 12.4, w, foot - 12.4, 1.9, w, b))
    k.add(star(48.6, 25, 3, b))
    k.over(lab(181.6, 27.6, "BRING THEM HOME", 17.4, b, 147, SANS, "800"))
    full_number(k, 110, 245, 36, 76, b, 9)
    stack(k, "PW", 282, 33, 19, 33, 5.2, 8, b)
    bottom(k, b, 144.6, 268, 27, 151)


@nc("Ronald McDonald House")
def ronald(k):
    flight(k, "RH", x0=113, x1=243, sx=272)
    red, gold = "#d3222c", "#f2b51f"
    k.add(path("M22.4 70L40.4 51.6L58.6 70.4L58.2 104.6L22 105Z", WHITE), pen("22.6,71 22,88 22.4,105.2! 40,104.4 58.6,104.8! 58,88 58.8,70", INK, 1.1), pen("20,72.4 30,62 40.4,51.6! 50,60 60.8,71.6", INK, 1.2), pen("50.4,59.6 51.4,54 54.6,53.6 54.4,64", INK, 1))
    k.add(path(sm("55,51.4! 49.4,46 50,41 53.6,40.4 55,43.4! 57,40 60.8,41.4 60.4,46.6"), WHITE, stroke=red, sw=1.3), pen("54.8,52 53.6,54", red, 1))
    # a grown-up's hand and a child's, clasped
    skin, line_ = "#efc39a", INK
    k.add(g(path("M-5.6 -15H5.6L4.6 0H-4.6Z", gold, stroke=line_, sw=.9), 46.8, 83, rotate=26), g(path("M-4.6 -14H4.6L3.8 0H-3.8Z", red, stroke=line_, sw=.9), 35.6, 83, rotate=-30))
    k.add(blob("44,80 49,82 50.4,87 48,93 42.6,96 37.6,95 35,91 37.4,86.6 41,85", skin, stroke=line_, sw=1), blob("33,83 37,81 40.6,83.6 44.6,87 44,91 39.6,92 35,89", "#d99a6c", stroke=line_, sw=.9),
          pen("40.6,92.6 44,92.8 47,91", line_, .7), pen("39.4,85.4 41.4,88.4", line_, .7), pen("46,84.4 47.4,87.6", line_, .7))
    k.add(lab(40.6, 109.4, "Ronald McDonald", 4, "#5b5e66", 34, SANS, "600"), lab(40.6, 113.4, "House Charities®", 4, "#5b5e66", 33, SANS, "600"))


@nc("Save the Honey Bee")
def honey_bee(k):
    flight(k, "HB", x0=111, x1=236, sx=266)
    cx, cy = 49, 73.6
    pts = [(cx + 28.4 * math.sin(math.radians(a)), cy - 28.4 * math.cos(math.radians(a))) for a in range(0, 360, 60)]
    hexa = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + "Z"
    cells = em.clip(k, "cells", hexa)
    comb = "".join(poly([(x + 3.4 * math.sin(math.radians(a)), y - 3.4 * math.cos(math.radians(a))) for a in range(0, 360, 60)], "#eb9f1c", (.45, .8, .25)[(i + j) % 3])
                   for i in range(8) for j in range(9) for x, y in ((cx - 25 + i * 7 + j % 2 * 3.5, cy - 26 + j * 6.4),))
    k.add(path(hexa, "#f7c63a"), cells(comb), path(hexa, "none", stroke=INK, sw=1.9, join="round"))
    for sg in (1, -1):                     # wing tips breaking the frame, drips of honey under it
        k.add(blob(" ".join(f"{cx + sg * x},{y}" for x, y in ((3, 71), (12, 62), (24, 59.6), (29.6, 62.4), (27, 68.4), (16, 72.6), (6, 74))), "#fbe9b4", stroke=INK, sw=1.2),
              blob(" ".join(f"{cx + sg * x},{y}" for x, y in ((4, 74), (13, 73), (20, 75.4), (18.6, 79.4), (10, 79.4))), "#fbe9b4", stroke=INK, sw=1),
              pen(f"{cx + sg * 5},70.6 {cx + sg * 15},64.4 {cx + sg * 26},62.4", INK, .6), pen(f"{cx + sg * 10},69 {cx + sg * 18},68.6 {cx + sg * 25},66.4", INK, .6), pen(f"{cx + sg * 6},75.4 {cx + sg * 17},76.6", INK, .5),
              pen(f"{cx + sg * 4},66 {cx + sg * 8},60 {cx + sg * 7},56", INK, 1), pen(f"{cx + sg * 4},76 {cx + sg * 10},82 {cx + sg * 11},88", INK, 1), pen(f"{cx + sg * 1.6},57 {cx + sg * 4},52.6 {cx + sg * 3},50.4", INK, .8))
    k.add(blob(f"{cx},75 {cx + 6},78.6 {cx + 6.4},86 {cx + 3},93.6 {cx},97 {cx - 3},93.6 {cx - 6.4},86 {cx - 6},78.6", "#f5bf34", stroke=INK, sw=1.2), "".join(pen(f"{cx - w},{y - .8} {cx},{y + .8} {cx + w},{y - .8}", INK, 2) for y, w in ((80.6, 5.6), (85, 6), (89.2, 5), (93, 3))),
          circle(cx, 69.6, 6, "#f5bf34", stroke=INK, sw=1.2), "".join(line(cx + d, 66.6, cx + d * .8, 72.6, INK, .6) for d in (-3, -1, 1, 3)), circle(cx, 61, 3.7, "#f5bf34", stroke=INK, sw=1.2), circle(cx - 2.4, 60.4, 1.1, INK), circle(cx + 2.4, 60.4, 1.1, INK))
    k.add(g(lab(0, 0, "SAVE", 10, INK, 25, OLDSERIF, "700"), 34.4, 53, rotate=-33), g(lab(0, 0, "THE", 10, INK, 20, OLDSERIF, "700"), 64, 52.6, rotate=33), lab(49.6, 112, "HONEY BEE", 10.6, INK, 58, OLDSERIF, "700"))


@nc("SCUBA")
def scuba(k):
    flight(k, "DI", x0=112, x1=236, sx=273)
    k.add(rect(15.6, 44.4, 82.6, 53, "#e31f2a", stroke="#a9151d", sw=.7), path("M16 44.8H33L97.8 87V97H81L16 55Z", WHITE), lab(57, 116, "SCUBA", 21, "#1c3f6e", 80, "Rockwell,Georgia,'Times New Roman',serif", "700"))


@nc("Shag Dancing")
def shag(k):
    flight(k, "SG", x0=135, x1=260, sx=106.5)
    lea, dk, hi, rose = "#7d2f2c", "#3a1012", "#b0605a", "#a8424a"

    def loafer():
        """A penny loafer seen from above and in front, toe to the lower left."""
        o = blob("0,21 3,14 11,9.6 21,6.6 29,1 37,-2.4 43,1 43.6,8 38,15 28,22 16,28 5,28.6", lea, stroke=dk, sw=1.1) + pen("1,24.6 6,30.4 17,30 29,24 39,17 44,10", dk, 1.7)
        o += blob("22,8 30,2.4 37.4,0 40.6,3 36,8 29,12.6", "#d9a49a", stroke=dk, sw=.9) + blob("26,8.6 31,5 37,2.4 38,4 33,8 29,10.6", "#5e2220")
        o += blob("7,16 14,11.6 21,9.6 26,13 22,18 14,22.6 8,21.6", "none", stroke=dk, sw=.9) + pen("8,18 13,14.6 19,12.4", hi, 1) + blob("15,10 20,8 28,14 27,19 23.6,20.4 18.6,14.4", "#6a2422", stroke=dk, sw=.8) + pen("20.4,12.4 23.4,15.4", dk, 1.5)
        return o + pen("5,25.6 14,25.4 24,21", hi, .8)
    k.add(circle(58, 80, 23.4, WHITE, stroke="#1d6b40", sw=2.6), g(loafer(), 22.6, 66.4, .98, rotate=-3), g(loafer(), 35.6, 73.6, 1.0, rotate=-3))
    k.add(ring(58, 80, 28, "I’d Rather Be", "", 11, rose, (128, None), OLDSERIF, "500"), ring(58, 80, 28.4, "", "SHAGGIN’", 11.4, rose, (None, 100), OLDSERIF, "500"))


@nc("Share the Road")
def share_road(k):
    flight(k, "SR", x0=111, x1=240, sx=264)
    lime, dk = "#c5cf2c", "#2c2f1c"
    k.add(g(rect(-18.6, -18.6, 37.2, 37.2, dk, rx=3.4) + rect(-17.6, -17.6, 35.2, 35.2, lime, rx=2.8) + rect(-16, -16, 32, 32, "none", rx=2, stroke=dk, sw=1.1), 51.4, 65.6, rotate=45))
    wheel = lambda x: circle(x, 70.4, 6.4, "none", stroke=dk, sw=1.5) + "".join(line(x, 70.4, round(x + 5.8 * math.cos(math.radians(a)), 1), round(70.4 + 5.8 * math.sin(math.radians(a)), 1), dk, .35) for a in range(0, 360, 45))
    k.add(wheel(40.6), wheel(62.2), path("M40.6 70.4L46 61.4H58L51 70.4ZM46 61.4L51 70.4M44.4 58.6L46 61.4M58 61.4L62.2 70.4M58 61.4L56.8 57", "none", stroke=dk, sw=1.5, join="round", cap="round"),
          path("M42 58.4H47.4M56.8 57H60.4C62 57 62 59.6 60 59.6", "none", stroke=dk, sw=1.5, cap="round"), circle(51, 70.4, 1.7, dk))
    k.add(rect(26.8, 92.6, 49.2, 23.4, dk, rx=2), rect(27.6, 93.4, 47.6, 21.8, lime, rx=1.6), rect(28.8, 94.6, 45.2, 19.4, "none", rx=1.2, stroke=dk, sw=.9),
          lab(51.4, 103.2, "SHARE", 8.2, dk, 27, SANS, "700"), lab(51.4, 111.8, "THE ROAD", 8.2, dk, 39, SANS, "700"))


@nc("Support Our Troops")
def troops(k):
    k.face = "#f3f7fb"
    navy, red = "#1f4a80", "#e0414e"
    # a flag blown out across the top right
    k.add(path("M60 0H300V20C250 22 190 26 150 14C120 8 90 8 60 12Z", k.lin([(0, "#dbe6f4", 0), (.45, "#7fa0d4"), (1, "#2a55a8")], 0, 0, 1, 0)), path("M232 0H262C250 12 244 20 226 24H206C220 16 228 8 232 0ZM284 0H300V8C280 14 262 22 246 26C262 18 276 8 284 0Z", WHITE, .55),
          path("M112 22C160 24 214 32 300 22V40C260 38 220 46 196 44C166 40 142 28 112 22Z", k.lin([(0, "#f6b8ac", 0), (.4, "#f0988c"), (1, "#dd3a44")], 0, 0, 1, 0)), path("M150 27C196 38 244 36 300 28V33C250 41 200 42 150 27Z", WHITE, .75))
    k.add("".join(star(x, y, r, WHITE, stroke="#d49a98", sw=.5) for x, y, r in ((167, 33.4, 4.6), (189, 34, 4.8), (208, 37, 4.6), (226, 39, 5), (245, 30, 6.4))))
    for c, sw in ((navy, 3.2), (WHITE, 2), (None, None)):
        k.over(lab(149, 28.6, "Support Our Troops!", 23, c or "#d5303e", 168, "'Brush Script MT','Snell Roundhand',cursive", "700", stroke=c, sw=sw))
    frame = em.clip(k, "photo", "M12.8 42.6H83.4V103H12.8Z")
    stripes = "".join(path(f"M10 {y}C32 {y - 7} 58 {y + 3} 86 {y - 8}V{y - 1}C60 {y + 10} 34 {y} 10 {y + 7}Z", red) for y in range(46, 116, 14))
    soldier = "28,103! 17.4,103! 17,92 18.4,84 26,79.4 32,75.6 31.6,71 29.8,66.6! 31,58 36,53.6 44,52.4 51,55 54.4,60.4 56.4,66.4! 53.6,66.8 54.8,71.4! 53.4,72.6 53,76 49.4,79 45,79.6! 48,84 50,91 53,98 60,100 61,103!"
    child = "64,103! 65,97 69,94 68.6,91 64.8,91! 64,88 62.4,86.6! 64.4,84 65,80 69,77.4 75,77.6 79.6,81.4 80.2,87 77.6,91.4 76,94 79,98 80,103!"
    k.add(frame(rect(12, 42, 72, 62, WHITE), stripes, path("M12 42H57.6C58 50 59 58 62.4 63.6C48 70 30 66 12 69.6Z", "#2f62ac"),
                "".join(star(x, y, 2, WHITE) for x, y in ((16, 48.6), (24, 45.6), (32, 49), (40, 45.4), (48, 48.6), (54, 53), (18.6, 57), (26, 54.6), (16, 65), (25, 63.4), (57, 60))),
                path(sm(soldier), WHITE, stroke=WHITE, sw=2.8), path(sm(child), WHITE, stroke=WHITE, sw=2.8), line(21.2, 60, 21.2, 88, WHITE, 3.8), line(21.2, 60, 21.2, 88, navy, 1.7), path(sm(soldier), navy), path(sm(child), navy),
                pen("31.6,66.8 42,64.4 55.6,66.4", "#4a74a8", .8), pen("24,86 30,84 33,92 32,103", "#4a74a8", .8)))
    k.add(lab(48.4, 110.4, "SupportOurTroops.org", 7.4, navy, 67, HUMAN, "500"))
    full_number(k, 123, 257, 41, 68, "#1a22a6", 8, inner="#5a63d8")
    stack(k, "US", 277, 47, 17, 26, 4.6, 6, "#1f6a94")
    bottom(k, "#d8303c", 139.6, 254, 25, 148)


@nc("Support Soccer")
def soccer(k):
    flight(k, "FB", x0=112, x1=238, sx=263)
    c = em.clip(k, "net", "M17 36.4H82.6V119H17Z")
    net = "".join(f"M{x} 34L{x + 34} 122" for x in range(-34, 84, 13)) + "".join(f"M14 {y}L86 {y - 34}" for y in range(48, 160, 12))
    k.add(c(rect(16, 36, 68, 84, k.lin([(0, "#2f9a4c"), (.5, "#1d8a42"), (1, "#136a30")])), "".join(rect(14, y, 60, 1.6, "#8fd09a", opacity=.35) for y in range(44, 82, 5)), path(net, "none", stroke="#d8f0dc", sw=.8, opacity=.75),
            em.ellipse(60, 73, 22, 22, "#0c3a1c", .25), g(em.soccer_ball(0, 0, 21.4, "#17181c"), 58, 68, rotate=14), circle(58, 68, 21.4, k.rad([(0, "#ffffff", 0), (.72, "#6a7080", .1), (1, "#1a1c24", .6)], .4, .32, .72))))
    k.add(lab(66, 104.6, "Support", 7.4, "#d8f0dc", 25, HUMAN, "500", style="italic"), lab(56, 115.4, "SOCCER", 11.6, WHITE, 45, HUMAN, "700"))


@nc("NC Tennis Foundation")
def tennis(k):
    navy, lime = "#22387c", "#c3cc2c"
    k.face = k.lin([(0, "#263f8c"), (1, "#1e3272")])
    pale = "#b4bfdc"
    k.add(path("M0 12L128 150H0Z", k.lin([(0, "#2f4a26"), (1, "#1c3018")])), path("M0 5L134 150H121L0 18Z", pale), path("M152 0H168L70 80L64 72Z", pale))
    k.add(path("M108 36H300V114H98V62C98 50 100 44 108 36Z", "#e3e8ec"))
    k.add(em.ellipse(62, 78, 26, 27, "#141c3c", .6), circle(33.6, 71.4, 31.6, k.rad([(0, "#dbe23e"), (.6, "#c6d02a"), (1, "#8d9a18")], .38, .35, .7)))
    seam = em.clip(k, "ball", "M2 71.4A31.6 31.6 0 0 1 65.2 71.4A31.6 31.6 0 0 1 2 71.4Z")
    k.add(seam(pen("-2,68 14,66 28,56 37,38", "#f2f4ea", 2.6), pen("29,106 34,90 47,79 68,77", "#f2f4ea", 2.6)))
    wide = "'Arial Black','Helvetica Neue',Arial,sans-serif"
    k.over(lab(143, 27.4, "PLAY TENNIS", 20, lime, 187, wide, "900"))
    full_number(k, 111, 250, 40, 66, "#101114", 9)
    stack(k, "TF", 284, 44, 16, 27, 4.8, 9, "#101114")
    k.over(lab(149, 139.6, "NORTH CAROLINA", 22.6, lime, 284, wide, "900", stroke=navy, sw=1.4))


@nc("The V Foundation")
def v_foundation(k):
    flight(k, "JV", x0=122, x1=246, sx=270, red="#a5182f")
    teal, coral, navy = "#1f97b4", "#e2553c", "#1a2c52"
    k.add(blob("35,59! 42,53.6 51,51.8 57.4,54 58,60 55.6,68 53.4,76.6! 62,69 76,60 92,52.4 104,48! 93,55 79,63.6 66,73 56.4,82 50.6,82.6! 51.4,72 53.6,62 52.6,56.6 45,56", teal),
          blob("33,86.4! 46,83.4 62,82 77.6,81.6! 62,84 47,85.4", coral))
    k.add(lab(60, 99, "V FOUNDATION", 11, navy, 98, OLDSERIF, "700"), lab(112.4, 95, "®", 4, navy), lab(58, 107.4, "Victory Over Cancer", 7.6, coral, 56, SERIF, "700", style="italic"))


@nc("Tobacco Heritage")
def tobacco(k):
    flight(k, "TH", x0=112, x1=240, sx=267)
    dk, gold = "#4a3210", k.lin([(0, "#cf9a2c"), (.6, "#c08a22"), (1, "#a9741a")], 0, 0, 1, 1)
    leaf = "45.6,54.4! 53,57 60,62 64.4,70 67.4,79 67,88 67.6,95 65,105 61.6,112 56,122.6! 51.4,112 47,103 41,93 37.6,85 36.6,76 39.4,67 42.6,61"
    k.add(pen("41.6,45 43,50 46,55.6", "#3a2a14", 1.8), path(sm(leaf), gold, stroke=dk, sw=1))
    c = em.clip(k, "leaf", sm(leaf))
    mid = [(45.6, 55), (50, 68), (53, 82), (55, 98), (56, 121)]
    k.add(c(*(pen(f"{x + (x2 - x) * t:.1f},{y + (y2 - y) * t:.1f} {x + (x2 - x) * t + sg * 7:.1f},{y + (y2 - y) * t + 2:.1f} {x + (x2 - x) * t + sg * 16:.1f},{y + (y2 - y) * t + 10:.1f}", col, w)
              for (x, y), (x2, y2) in zip(mid, mid[1:]) for t in (.1, .55) for sg in (1, -1) for col, w in (("#e2b850", 1.8), ("#5e4212", .9))), pen("45.6,55 50,68 53,82 55,98 56,121", "#5e4212", 1.3)))
    # a dark hand tool lies across it, crooked at the left, a knob at the right
    ink = "#1c1a1f"
    k.add(blob("16.6,70! 18,66.4 23,64.8 29,65.4 33,68.4 38,74 43.4,79.4 53,79.6 55,75 58.6,71.6 66,72.2 88,72.6! 88,75 66,75 60,75 58.6,79 58.4,84.6 53,86 43,84.6 36,78.6 30,72 25,68.6 20,68.4", ink),
          pen("24,67.4 30,70.4 36,76.4", "#8d8a92", .9), pen("62,73.4 86,73.7", "#77747c", .6), blob("88,71.4 91,70.8 91.6,76.6 88.4,76.4", "#f0f0f0", stroke=ink, sw=1.2), blob("52,86 58,84.6 62.6,89.6 56,89", "#eceae6", stroke=ink, sw=.7))


@nc("Watermelon")
def watermelon(k):
    flight(k, "WM", x0=114, x1=241, sx=269)
    rind = "M34 41.6C20 52 14 72 19.4 90C25.4 111 46 126.6 66 125.6C77 125 87 119 93 111L89.4 108Z"
    out = "".join((path(rind, "#3f9a3c"), path("M34 41.6C22 54 18.4 72 23 88.6C28.6 108 48 122.4 66 121.8C76 121.4 85 116 91 109.4L88 106L38 48Z", "#cfe8a4"),
          path("M34.6 44.6C36.6 48.6 35 51 38.6 52.4C37 56.4 41 59.6 43.6 58.4C44 62.6 48 63 50.4 62.6L90 108C84 115 75.6 119.4 66 119.8C49 120.4 31 107 25.4 88C21.4 73 24.6 56 34.6 44.6Z", k.lin([(0, "#e8323a"), (1, "#d81f2c")], 1, 0, 0, 1))))
    seeds = ((38, 66, 20), (46, 66, -20), (35, 76, 10), (43.6, 74, -30), (52, 73.6, -40), (36.6, 86, 0), (45, 84, -20), (54, 82, -40), (62, 83.6, -40), (42, 95, -20), (51, 93, -30), (60, 92, -45), (69, 92.6, -50), (50, 103, -30), (60, 102, -45), (70, 101, -50), (77, 103, -55), (61, 111, -50), (73, 110, -60))
    out += ("".join(g(path("M0 -2.2C1.6 -.6 1.5 1.9 0 2C-1.5 1.9 -1.6 -.6 0 -2.2Z", "#1d1210"), x, y, rotate=a) for x, y, a in seeds))
    k.add(g(out, 3.4, 2.4, .94))


@nc("Wrightsville Beach")
def wrightsville(k):
    flight(k, "WB", x0=110, x1=237, sx=270)
    cx, cy, red, blue, green = 49, 75, "#e0442c", "#1f62a8", "#3f7a58"
    c = em.clip(k, "field", f"M{cx - 28} {cy}A28 28 0 0 1 {cx + 28} {cy}A28 28 0 0 1 {cx - 28} {cy}Z")
    k.add(circle(cx, cy, 37, WHITE, stroke="#a3a7ad", sw=1.2))
    k.add(c(rect(20, 46, 60, 60, blue), path("M20 46H53L50.6 74L47 104H78V96L62 92L48.6 88L45 74L20 62Z", red), path("M20 62L46 72L48.6 88L47 104H20Z", green), path("M20 62L32 62L31 76L20 82Z", WHITE),
            blob("54,60 55,54 60,52 63,55.4 68,55 71,60 75,62", WHITE), path("M47 104L50 78L76 96L70 106Z", red), path("M49.6 74L58 77L77 92V70H50Z", blue)),
          c(line(53, 46, 47, 104, WHITE, .5)), circle(cx, cy, 28, "none", stroke="#7d828a", sw=.8))
    # a silver sailfish leaping, tail at the lower left, and a shell
    sil, dk = "#d5d9df", "#5a6070"
    k.add(blob("29,86 33,76 34,66 38,59 45,56.6 52,57.6 57,59.6 66,59.2! 57.6,61.8 53,64.6 46,69 40,76 36,84 35.4,88", sil, stroke=dk, sw=.7), blob("34,68 32.6,60 35.6,53.6 41,51 47,52.6 48,57 40,59.4", "#aeb5c4", stroke=dk, sw=.6), blob("32,82 26,82 23,79! 25,85 30,87.6 32.6,95! 35.6,90 35.6,84", sil, stroke=dk, sw=.7),
          "".join(pen(p, dk, .45) for p in ("36,66 39,56 39,52", "39,61 43,56 43,52", "35,70 34,62 36,56", "34,84 38,73 45,65 52,61")), blob("44,67 45,73 42.6,77! 41,71", "#aeb5c4", stroke=dk, sw=.5), circle(54, 60.2, .8, INK), pen("51,58.6 50.6,61 52,63.4", dk, .5))
    k.add(g(em.ellipse(0, 0, 8.6, 5, "#e6e3e0", stroke=dk, sw=.8) + blob("-5,-1 -1,-3 4,-1.6 5,1 1,2.6 -4,1.6", "#c9a2a0", stroke=dk, sw=.5) + pen("-7,1 -2,3.6 5,3.4", dk, .5) + circle(1, 0, 1.2, "#4a4048"), 60.4, 86.4, rotate=20))
    k.add(ring(cx, cy, 30.4, "WRIGHTSVILLE BEACH", "· N. C. ·", 6, "#3a3f4c", (222, 78)))


@nc("NC Zoological Society")
def zoo(k):
    flight(k, "ZS", x0=113, x1=239, sx=260)
    bk = "#1b1a1e"
    body = "47,40.4 41,42.6 36.4,48 34.6,56 34.4,63 27,69 21.4,78 18.4,89 20,100 23.4,108 25,114.4! 77,114.4! 78.4,102 78,92 74,86 66,82 62,60 57,46 52,41.6"
    c = em.clip(k, "coat", sm(body))
    k.add(path(sm(body), "#fbfaf8", stroke=bk, sw=.7))
    # bars hang in deep U's round the shoulder, run straight down the chest, slant on the flank of the one behind
    bars = "".join(blob(f"16,{y} 21,{y + 9} 28,{y + 17.6} 34,{y + 20.6} 41,{y + 16.6} 47,{y + 7} 49,{y + 1}! 46,{y + 11.6} 41,{y + 20.6} 34,{y + 24.6} 27,{y + 21.4} 20,{y + 13.4}", bk) for y in range(56, 104, 8))
    bars += "".join(blob(f"{x},84! {x + 1.4},94 {x + .8},106 {x - .4},116! {x + 2.4},116! {x + 3.6},104 {x + 3.4},92", bk) for x in (49, 53.6, 58, 62.4))
    bars += "".join(blob(f"66,{y}! 72,{y - 2.4} 80,{y - 8}! 80,{y - 5} 73,{y + 1.4} 66.4,{y + 2.8}!", bk) for y in range(94, 122, 5)) + pen("66,90 67,102 66,116", bk, 1.2)
    # the neck's bars wrap round from the mane
    bars += "".join(blob(f"33,{y}! 38,{y - 3.4} 45,{y - 3} 51,{y + 3}! 45,{y - .4} 38,{y - .6} 33,{y + 2.6}!", bk) for y in range(54, 76, 5))
    k.add(c(bars))
    # the upright mane, barred like the neck
    k.add("".join(path(f"M{x} {y}L{x2} {y2}", "none", stroke=bk if i % 2 else "#fbfaf8", sw=2.5) for i, (x, y, x2, y2) in enumerate(
        ((34, 59, 39, 60), (34, 56.4, 39.4, 57.8), (34.2, 53.8, 40, 55.6), (34.8, 51.2, 40.8, 53.4), (35.8, 48.8, 42, 51.4), (37.2, 46.4, 43, 49.8), (39, 44, 44.4, 48.4), (41.2, 42, 46, 47.4), (43.8, 40.6, 47.6, 46.6), (46.6, 39.6, 49.4, 46.2), (49.4, 39.6, 51.2, 46.2), (52.2, 40.6, 53, 46.6)))), pen("33.6,60 33.8,52 38,43.8 45,39 53,39.8", bk, .8))
    head = "49,46.6 54,45.4 59,48.6 62.4,56 65.6,65 69.4,75 74,84 76,90 73.4,95 67,96.6 61,94 57,87 52.6,78 48.4,69 46,59 46.4,51"
    f = em.clip(k, "face", sm(head))
    k.add(path(sm(head), "#fbfaf8", stroke=bk, sw=.9))
    face = "".join(pen(p, bk, 1.7) for p in ("52,45 53.6,54 57.4,64 63,75", "56,45.6 57.6,54 61.4,64 66.4,76", "59.6,49 61.6,57 65,66 69,76", "49,47 50.6,56 54,66 59,77", "46.6,55 49.4,62 54,70"))
    face += "".join(pen(p, bk, 1.6) for p in ("47,66 53,71 57,78 60,86", "49,71 53.6,76 57,83 59,90", "46,61 53,67.6 58.6,75 63,84", "52,81 55,86 57,92"))
    k.add(f(face, blob("61,86 66,81.6 72,82 78,88 77,98 62,98 59.4,92", "#2a272b"), blob("61,83 65,78 69.6,78.4 73,82.6 68,82.6 63.4,86", "#a9a4a2")))
    k.add(blob("71.4,86 73.4,86.4 73.6,89 71.6,88.4", "#77727a"), pen("62,92.6 67,93 73,91.6", "#8d888c", .9), blob("58,60.6 61,59 63.6,61.4 61.6,64 58.6,63.4", bk), circle(61.6, 61, .7, WHITE))
    # ears
    k.add(blob("54.6,48 55,42 59,38.4 61.4,38! 61.8,44 60,50", "#fbfaf8", stroke=bk, sw=1), blob("56.6,47.6 57,43 60.4,40 60.2,45 58.8,49", bk), blob("46.6,48 44,43.6 44.6,38.6! 49,41.6 50.6,46.6", "#fbfaf8", stroke=bk, sw=1), blob("47,46.4 45.8,42.6 46.2,40.6 48.8,43.6 49.4,46.4", bk))
    green = "#1f7a72"
    script = "'Snell Roundhand','Apple Chancery',cursive"
    k.add(lab(85, 47.4, "Support", 11, green, 30, script, "700"), lab(79, 59, "the", 10, green, 11, script, "700"), lab(97.4, 59.4, "NC", 13.4, green, 20, HUMAN, "700"), lab(91.6, 72, "ZOO", 14.4, green, 31, HUMAN, "700"))
