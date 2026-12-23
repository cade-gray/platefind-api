"""Georgia's cause, health, profession, sports, fraternity and sorority plates.
Team, charity and fraternity marks are not traced: lettering in the right
colours, or a plain emblem of the same kind, stands where the mark sits."""

import random

import emblems as em
import varsity as v
from emblems import clip, clouds, coat, compass, cyclist, dimples, ellipse, ghost, grass, helm, laurel, pt, ribbon, scroll, torch
from ga import INK, PX0, bottom, county, decal, finish, ga, number, panel, top
from ga_nature import GEO, HUMAN, MINION, STATE, tag
from insignia import arc_text
from kit import BRUSH, CONDENSED, SANS, SERIF, SLAB, circle, g, line, path, poly, rect, star
from lettering import lab

HEAVY = "'Arial Black','Helvetica Neue',Arial,sans-serif"
TRAJAN = "'Trajan Pro',Optima,'Times New Roman',serif"


def state(fill, x, y, w, h, stroke=None, sw=None):
    """Georgia's outline in a w by h box."""
    return g(path(STATE, fill, stroke=stroke, sw=sw, join="round"), x, y, round(w / 99, 3), round(h / 100, 3))


# ---------------------------------------------------------- service and cause

@ga("Educator")
def educator(k):
    red = "#c8242c"
    panel(k)
    k.add(arc_text("EDUCATORS", 25.6, 0, 11.4, red, span=140, family=MINION, weight="500", cx=42.6, cy=76), arc_text("Make a Difference", 25.6, 180, 9, INK, span=156, family=SANS, inside=True, cx=42.6, cy=76),
          path("M42.6 66 C38 62.6 29 64 28.6 74 C28.4 84 34 91.4 39.6 91 C41.6 90.8 43.4 90.8 45.6 91 C51 91.4 57 84 56.6 74 C56.2 64 47 62.6 42.6 66 Z", red, stroke="#5a0d12", sw=1),
          path("M34 70 C31.6 73 31.6 77.6 33.4 81", "none", stroke="#ffffff", sw=2, cap="round"), path("M42.6 67 C42 63 42.6 60 45 57.6", "none", stroke="#4a2a14", sw=1.7, cap="round"),
          path("M42 62.6 C38 63 34 61 32.6 57 C37 56 41.4 58.6 42 62.6 Z", "#2f8a3c", stroke="#123a18", sw=.7), path("M38 67.4 C40 69 45 69 47.4 67.4", "none", stroke="#5a0d12", sw=.9))
    finish(k)
    tag(k, "SUPPORT EDUCATION", 134.4, 17, INK, 138, CONDENSED, "700")


@ga("Back the Badge")
def back_the_badge(k):
    blue = "#1467a8"
    panel(k, "#ffffff", rect(PX0, 6, 288, 30, k.lin([(0, blue), (.72, blue), (1, "#ffffff")])), rect(PX0, 108, 288, 37, k.lin([(0, "#ffffff"), (.3, blue), (1, blue)])))
    rib = path("M40 55 L31 78 L13 126 L24 141 L46 92 Z", INK) + path("M22 24 C32 14 44 22 43 40 C42 54 50 74 74 100 L66 122 C48 100 32 80 26 62 C22 70 14 60 12 46 C11 36 14 30 22 24 Z", INK) + path("M27 28 C36 26 37 36 34 46 C32 50 30 52 27 54 C22 50 20 46 20 40 C20 34 22 30 27 28 Z", "#ffffff")
    rib = path("M9 128 C13 112 17 98 24 84 L40 90 C36 106 30 122 23 141 Z", INK) + path("M46 90 L60 80 C66 90 71 96 77 100 L70 122 C60 114 52 104 46 90 Z", INK)
    loop = path("M12 44 C8 28 14 17 26 16.6 C40 16.4 46 28 44 44 L36 44 C38 34 35 25 27 25 C20 25 19 34 22 44 Z", INK)
    edge = lambda b: b.replace("/>", ' stroke="#ffffff" stroke-width="2.4" stroke-linejoin="round" paint-order="stroke"/>')
    k.add(g(rib + loop, 1.6, 1.2).replace(INK, "#0f4f86"), edge(rib + loop))
    box = clip(k, "ga", "M0 0 L53 -.4 L49 6 L54.6 11 L58 11.4 L61 17 L65 22 L72 27 L78.6 33 L79.2 37 L82.6 40 L87 43.4 L89.4 52 L94 62 L99 64 L95.6 67 L94 71.6 L91.4 73.4 L91 79.6 L88.6 80.6 L88.4 87 L86 88.4 L86.8 92.4 L74.6 91.6 L75.6 96 L74.4 100 L71 98.6 L71.2 95.4 L15.6 92.4 L12.4 87 L11.8 82 L9 75 L11.6 70 L10.4 63 L13 58 L9.6 53 L10.4 48.6 L7.6 45 Z")
    fl = rect(-4, -4, 110, 110, "#ffffff") + "".join(rect(-4, y, 110, 9, INK) for y in (4, 20, 36, 69, 86)) + rect(-4, 52.6, 110, 9, "#1467a8") + rect(-4, -4, 48, 56, INK)
    fl += "".join(star(5 + i * 8.4 + (j % 2) * 4.2, 6 + j * 8, 3, "#ffffff") for i in range(5) for j in range(6) if 5 + i * 8.4 + (j % 2) * 4.2 < 42)
    k.add(g(box(fl) + path(STATE, "none", stroke="#ffffff", sw=2.4, join="round"), 11, 48, .6, .52, rotate=-7), lab(44, 125.4, "poab.georgia.gov", 6.6, "#ffffff", 33, SANS, "500"))
    finish(k, outline="#ffffff", x0=79, box="#ffffff")
    tag(k, "BACK THE BADGE", 135.6, 17.6, "#ffffff", 158, HUMAN)


@ga("Choose Life")
def choose_life(k):
    r = random.Random(4)
    wash = "".join(ellipse(r.uniform(0, 300), r.uniform(0, 150), r.uniform(14, 40), r.uniform(6, 14), "#ffffff", .35) for _ in range(26)) + "".join(ellipse(r.uniform(0, 300), r.uniform(0, 150), r.uniform(14, 36), r.uniform(5, 12), "#bfe6e0", .35) for _ in range(20))
    panel(k, k.lin([(0, "#c4e9e4"), (.4, "#eef8f6"), (1, "#cfeeea")], x2=1, y2=1), wash)
    big = path("M28 92 L27.6 80 L24 74", "none", stroke="#1a9c82", sw=1)
    c = "#17a084"
    big = "".join(line(*q, c, w) for q, w in (((28, 66, 21.6, 54.6), 6.2), ((34, 60, 29.6, 41.6), 6.2), ((42, 59, 43.4, 37.4), 6.4), ((49, 64, 57, 46), 6))) + path("M25 64 C30 56 50 54 55 64 C57 70 58 74 62 72.6 C64 70.8 66 70.4 68 71 C70 72 69 75 66 77 C61 82 57 86 53 88 L52 92.6 L29 92.6 C29.4 84 25 74 25 64 Z", c)
    small = "".join(line(*q, "#eef9f7", w) for q, w in (((41, 74, 32.6, 73), 3.2), ((43, 72, 34.6, 66.4), 3.2), ((45, 70, 39.6, 61.6), 3.2), ((48, 70, 47.6, 61.4), 3.2), ((43, 78, 38.6, 80.6), 3.2))) + path("M41 72 C43 68 50 68 52 72 C54 75 58 76 61 75 L62.6 78 C58 82 53 84 48 82.6 C43 81 40 77 41 72 Z", "#eef9f7")
    k.add(big, small, lab(42.6, 104, "CHOOSE", 9.4, "#1f4f66", 45, GEO, "700"), lab(46, 117.6, "Life", 17, c, 26, "'Bradley Hand','Segoe Script',cursive", "700"))
    finish(k, x0=79)
    tag(k, "ChooseLifeGA.org", 130.4, 14.4, "#1f4f66", 133, GEO, "700")


@ga("Amateur Radio")
def amateur_radio(k):
    panel(k)
    k.add("".join(lab(35.4, 47 + i * 11.2, c, 10.6, INK, None, SANS, "700") for i, c in enumerate("AMATEUR")), "".join(lab(50.4, 58.4 + i * 11.2, c, 10.6, INK, None, SANS, "700") for i, c in enumerate("RADIO")))
    finish(k)
    county(k)


@ga("America First")
def america_first(k):
    red = k.lin([(0, "#e4a4a8"), (1, "#c84850")])
    fl = path("M0 0 L170 0 C176 30 182 48 196 64 C130 66 60 70 0 86 Z", k.lin([(0, "#8590b4"), (.6, "#a9b2cc"), (1, "#7f8bb0")], x2=1, y2=.4))
    fl += "".join(star(x, y, r, "#eef0f5", rot=-76) for x, y, r in ((32, 22, 9), (64, 18, 8), (98, 14, 7), (22, 50, 10), (56, 46, 9), (92, 40, 8), (126, 32, 7), (150, 18, 6), (38, 74, 9), (76, 64, 8), (112, 56, 7), (144, 46, 6)))
    fl += "".join(path(f"M{168 + i * 7} {i * 18} C{210 + i * 6} {24 + i * 16} {250 + i * 2} {6 + i * 18} 300 {-6 + i * 18} L300 {5 + i * 18} C{252 + i * 2} {17 + i * 18} {212 + i * 6} {36 + i * 16} {172 + i * 7} {10 + i * 18} Z", "#d98c92") for i in range(4))
    fl += path("M0 112 C60 94 130 102 190 110 C230 114 270 108 300 100 L300 118 C262 124 230 130 190 126 C130 118 60 112 0 130 Z", red) + path("M0 144 C60 128 140 134 200 142 L200 150 L0 150 Z", "#b83840") + path("M196 142 C240 144 276 136 300 128 L300 150 L200 150 Z", "#c44a52")
    panel(k, "#f3f3f5", fl, path("M0 86 C70 68 140 70 196 66 C240 70 270 60 300 56 L300 82 C240 92 200 88 160 84 C110 82 60 88 0 104 Z", "#ffffff", .75))
    finish(k, x0=50, x1=250)
    tag(k, "AMERICA FIRST", 131.4, 11.6, INK, 108, SANS, "700")


@ga("BlazeSports")
def blazesports(k):
    p, gold = "#5b3a9c", "#e8b83a"
    panel(k)
    flame = lambda x, y, s, r=0: g(path("M0 0 C-8 -3 -9 -11 -4 -16 C-3 -13 -1 -13 -1 -15 C-1 -19 2 -23 5 -26 C5 -21 10 -18 9 -11 C9 -5 6 -1 0 0 Z", "#d8262c", stroke=gold, sw=1) + path("M0 -2 C-4 -5 -3 -9 0 -12 C1 -9 4 -9 4 -6 C4 -3 2 -2 0 -2 Z", "#f7c52c"), x, y, s, rotate=r)
    bird = path("M59 50 C64 56 64 66 58 74 C54 84 46 92 38 98 L30 94 C26 88 20 86 14 86 C11 80 13 72 19 71 C25 68 30 70 33 66 L37 60 C40 58 44 60 47 63 C52 66 56 58 59 50 Z", p, stroke=gold, sw=1.2, join="round")
    bird += path("M36 62 C38 56 42 54 45 56 C43 60 44 66 47 70 L38 74 Z", "#f7c52c", stroke=gold, sw=.6) + path("M27 74 C33 72 38 74 41 70 C44 72 50 70 54 66 C54 74 50 80 47 86 L44 80 L41 87 L38 80 L34 85 L33 78 Z", "#24a4b4", stroke=gold, sw=.8)
    bird += path("M14 86 C20 82 26 84 30 80 M18 80 C24 76 28 78 32 75 M56 72 C52 80 48 86 42 92", "none", stroke=gold, sw=.8)
    bird += path("M27 60 C23 57 24 53 27 53 C26 49 30 48 31 51 C32 47 36 47 36 51 C39 49 41 52 39 55 C41 58 38 62 35 62 C32 64 28 63 27 60 Z", "#d8262c", stroke=gold, sw=.8) + path("M31 58 L23 61 L31 62.6 Z", "#f7c52c", stroke="#8a5a14", sw=.6) + circle(33.4, 56.6, 1, "#ffffff") + circle(33.2, 56.6, .5, "#111111")
    bird += path("M37 96 L35 104 M44 90 L46 100", "none", stroke=gold, sw=2, cap="round")
    k.add(path("M58 52 C70 68 68 92 48 107 C62 98 76 78 66 56 C64 52 61 50 58 52 Z", "#d8262c"), bird, flame(52, 50, .82, 8), flame(34, 110, .84, -14), flame(47, 111, .7, 12))
    finish(k)
    tag(k, "BlazeSports Georgia", 131, 16, p, 133, "'Cooper Black',Georgia,serif", "700")


@ga("Breast Cancer Awareness")
def breast_cancer(k):
    r = random.Random(6)
    wash = "".join(ellipse(r.uniform(80, 300), r.uniform(0, 150), r.uniform(12, 36), r.uniform(8, 18), r.choice(("#ffffff", "#ee7fa6", "#fbd5e2")), .3) for _ in range(46))
    big = path("M16 20 C20 6 34 -6 50 -8 C68 -8 78 6 80 22 C78 42 66 62 54 82 C44 100 30 126 22 152 L2 152 C10 128 24 100 38 78 C52 56 62 36 62 24 C58 16 42 14 32 22 C26 28 28 44 40 66 C56 92 72 122 80 152 L62 152 C54 128 42 104 30 82 C16 58 10 38 16 20 Z", "#ffffff")
    panel(k, k.lin([(0, "#f7bccd"), (.6, "#f3a3bd"), (1, "#fbd0dd")], x2=1, y2=.6), wash, rect(PX0, 6, 70, 138, "#f8c3d2"), big)
    k.add(ribbon(49, 45.6, 62, "#dc1a6c", "#a80f4e"))
    finish(k, x0=79, box="#d3eaf5")
    tag(k, "Fight Breast Cancer", 131, 12.6, "#2b1a22", 128, SLAB, "500")


@ga("Certified Firefighters")
def firefighters(k):
    red = "#cc2229"
    tread = "".join(g(path("M-5 0 L5 0", "none", stroke="#dfe0e2", sw=1.4, cap="round"), 10 + i * 13 + (j % 2) * 6.5, 12 + j * 13, rotate=45 if (i + j) % 2 else -45) for i in range(23) for j in range(9))
    panel(k, "#ffffff", tread, bottom(k, "#c8202a", 126.8))
    quad = "M-14 -29.6 C-8 -26.6 8 -26.6 14 -29.6 L19 -23 L12 -12 C6 -16.6 -6 -16.6 -12 -12 L-19 -23 Z"
    cross = "".join(g(path(quad, red, stroke=INK, sw=.9, join="round") + path("M-13 -27.2 C-8 -24.6 8 -24.6 13 -27.2 L16.4 -22.6 L11 -14.4", "none", stroke="#ffffff", sw=.8), rotate=a) for a in (0, 90, 180, 270))
    cross += circle(0, 0, 15.6, "#ffffff", stroke=INK, sw=1)
    axe = path("M-11 9 L8 -8", "none", stroke=red, sw=1.8) + path("M4 -9.6 L9.6 -12 L12 -6 L9 -3.8 Z", red, stroke=INK, sw=.5)
    cross += g(path(STATE, "#ffffff", stroke=INK, sw=5), -7.4, -11, .15, .2) + axe + g(axe, s=-1, sy=1) + path("M-10 1 C-8 -7 -4 -8.6 0 -8.6 C4 -8.6 8 -7 10 1 C6 4 -6 4 -10 1 Z", INK) + path("M-3 -8 L3 -8 L2.4 -1 L-2.4 -1 Z", red) + path("M-7 -3 C-3 -1.4 3 -1.4 7 -3", "none", stroke="#8a8a8a", sw=.7)
    k.add(g(cross, 43, 75.8, .92), arc_text("CERTIFIED", 30.6, 0, 9.4, INK, span=104, family=SERIF, cx=43, cy=75.8), arc_text("FIREFIGHTER", 30.6, 180, 9.4, INK, span=120, family=SERIF, inside=True, cx=43, cy=75.8))
    k.over(rect(72, 115.4, 156, 20.6, "#ffffff", 2.4, stroke=INK, sw=1.4))
    finish(k)
    county(k)


@ga("Children's Healthcare of Atlanta")
def childrens(k):
    blue, green, red = "#1c7fd0", "#1fa04a", "#e2321f"
    panel(k)
    face = lambda x, c: circle(x, 62.4, 8, c) + circle(x - 2.8, 61.6, 1.2, "#ffffff") + circle(x + 2.8, 61.6, 1.2, "#ffffff") + path(f"M{x - 4} 65 C{x - 2} 68 {x + 2} 68 {x + 4} 65", "none", stroke="#ffffff", sw=1.1, cap="round")
    girl = path("M20 74 L12.6 62.6 M31 74 L40 83.4", "none", stroke=blue, sw=3.4, cap="round") + "".join(line(12.6, 62.6, x, y, blue, 1.3) for x, y in ((9.4, 60.4), (11, 58), (14.4, 58.4))) + path("M20.6 73 L30.4 73 L36 90.4 L15 90.4 Z", red) + rect(18.6, 91, 4.8, 8, blue) + rect(27, 91, 4.8, 8, blue)
    girl += path("M14.4 102 C15 98.6 20 98 23.6 99.4 L23.6 102 Z M36 102 C35.4 98.6 30.4 98 26.8 99.4 L26.8 102 Z", green) + face(25.4, blue) + path("M16.6 61 C16 51 24 48.6 29 50.4 C34 49 35 52 36 55 C40 56 40.6 62 38.6 66 C36.6 64 35.4 61 34.6 58 C30 58 26 57 24 55.4 C22 58 19 60 16.6 61 Z", green)
    boy = path("M51 74 L42 82.4 M61 73 L69.6 62.4", "none", stroke=green, sw=3.4, cap="round") + "".join(line(69.6, 62.4, x, y, green, 1.3) for x, y in ((68.6, 58), (72, 58.6), (73.4, 61.4))) + path("M48 73 L64 73 L66.4 79 L63 80 L63 88 L49.4 88 L49.4 80 L45.6 79 Z", red) + path("M49.4 88.6 L63 88.6 L64 98.6 L57.6 98.6 L56.2 92 L54.8 98.6 L48.4 98.6 Z", blue)
    boy += path("M44.6 102 C45 98.6 50 98 54.4 99.4 L54.4 102 Z M67.6 102 C67 98.6 62 98 57.8 99.4 L57.8 102 Z", green) + face(56.2, green) + path("M48 58.6 C48 50 54 48.6 58 49 C63 49.6 65.6 53 65.6 58.6 Z M46 57.4 L58 57.4 L58 59.4 L45.4 59.4 Z", blue)
    k.add(girl, boy)
    finish(k)
    tag(k, "Children’s Healthcare of Atlanta", 130, 10.4, "#168a3c", 157, GEO, "600")


HUES = ("#e8488a", "#b0409c", "#6a3a9c", "#2f4aa8", "#1f78c0", "#1f9ab0", "#1f9a6a", "#4aa83c", "#a4c02c", "#f0c81c", "#f0861c", "#e02c2c")


@ga("Fight Against Cancer")
def fight_cancer(k):
    big = "".join(g(ribbon(0, 0, 62, c, c), 70, 72, rotate=i * 40) for i, c in enumerate(("#f3a8c0", "#cda4d4", "#a8a4d0", "#a4c0e0", "#a4d4d4", "#b4dcb4", "#e4e8a8", "#f8dca4", "#f6b8a4")))
    panel(k, k.lin([(0, "#ffffff"), (.35, "#f3eef6"), (.8, "#c4b0d4"), (1, "#b49cc8")], x2=1, y2=0), ghost(big, .4))
    k.add("".join(g(ribbon(0, -31, 21, HUES[i], HUES[i]), 41, 75, rotate=i * 30) for i in range(12)))
    finish(k, x0=79, box="#d3eaf5")
    tag(k, "All Together  Stop Cancer", 131.6, 13, INK, 152, HUMAN)


@ga("Georgia Council on Substance Abuse")
def recovers(k):
    panel(k)
    hue = k.lin([(0, "#3a6ec4"), (.2, "#8a4ab0"), (.36, "#e0307c"), (.52, "#f08a3c"), (.68, "#e8d82c"), (.84, "#a4c83c"), (1, "#58b848")], x2=1, y2=.5)
    k.add(path("M56 51.6 C52 43.6 42 44.6 38 48 C31 54 26 61 23.6 65.6 C28 74 34 81 41 83.6 C49 86 56 80 56 71 C56 69 55.6 68 55 67 M46 67 L61.6 67", "none", stroke=hue, sw=4.8, cap="round", join="round"),
          lab(42, 98, "GEORGIA", 8.4, "#4a4a4c", 44, GEO, "600"), lab(42, 108.6, "RECOVERS", 8.4, "#4a4a4c", 52, GEO, "600"))
    finish(k, x0=80)
    tag(k, "RECOVERY IS REAL", 131.6, 14, "#4a4a4c", 143, GEO, "600")


@ga("Boys & Girls Clubs")
def boys_girls(k):
    b, lt = "#0a7ec0", "#aacbe6"
    hand = "".join(path(d, "none", stroke=lt, sw=5, cap="round", join="round") for d in ("M2 56 L26 34 C30 31 34 31 38 34 L66 60", "M42 31 C46 31 50 32 54 36 L80 60", "M58 31 C62 31 66 32 70 36 L96 62", "M74 31 C80 31 86 38 104 56", "M104 56 L80 82 C74 88 68 86 64 82 L46 63 C40 57 36 57 30 62 L8 82 C2 90 8 94 12 98 L24 108 C28 112 34 111 40 110",
             "M16 78 L44 106 C48 110 54 111 58 110", "M26 70 L62 106 C66 110 70 111 76 110", "M36 63 L78 106 C84 111 90 111 96 106 L108 92"))
    panel(k, k.lin([(0, "#1287c8"), (.17, "#8cc2e2"), (.24, "#ffffff")]), hand, bottom(k, b, 112.6))
    finish(k, mark="#063f62", x0=81, x1=284)
    tag(k, "Great Futures Start Here", 130, 12.8, "#ffffff", 144, HUMAN)


@ga("Georgia Association of Realtors")
def realtors(k):
    b, tan = "#0a7ec0", "#d9cd92"
    panel(k)
    k.add(lab(43, 43.6, "Georgia", 6.4, b, 25, SANS, "400"), lab(43, 50.4, "Association of", 6.4, b, 43, SANS, "400"), lab(43, 57.2, "REALTORS®", 6.4, b, 40, SANS, "400"), rect(21, 59.6, 44, 44, b),
          rect(27, 65, 10, 33.4, tan), path("M40 65 L48 65 C62 65 62 84 48 84.6 L40 84.6 Z M44 86 L59 98.4 L42 98.4 Z", tan), lab(43, 112.4, "REALTOR", 9, b, 45, GEO, "500"))
    finish(k)
    county(k)


@ga("Emergency Medical Technicians")
def ems(k):
    b = "#0a7ec0"
    grid = "".join(line(x, 6, x, 124, "#cfe6f4", .4) for x in range(8, 296, 5)) + "".join(line(6, y, 294, y, "#cfe6f4", .4) for y in range(8, 124, 5))
    ecg = path("M6 70 L178 70 L183 62 L188 80 L193 40 L198 106 L204 66 L208 70 L238 70 L243 52 L248 92 L254 70 L294 70", "none", stroke="#a9d4ec", sw=1)
    panel(k, k.lin([(0, "#cfe8f6"), (.4, "#ffffff"), (.8, "#d8ecf7")]), grid, ecg, bottom(k, b, 126.6))
    k.add("".join(rect(35.4, 35, 15.6, 64, b) if a == 0 else g(rect(-7.8, -32, 15.6, 64, b), 43.2, 67, rotate=a) for a in (0, 60, 120)), rect(42, 41, 2.4, 52, "#ffffff", 1.2),
          path("M44 43 C38 43 37.6 49 41.4 51 C46 53.6 49 57 44.6 61 C40 64 39 68 42.6 71 C46.6 74 46 77.6 43.4 80 C41 82 41.4 85 43.4 87", "none", stroke="#ffffff", sw=1.8, cap="round"), lab(43.2, 116, "EMS", 15.4, b, 40, HEAVY, "900"))
    k.over(rect(71.6, 114.6, 156, 22, "#ffffff", 2.4))
    finish(k)
    county(k)


@ga("Georgia Nurses Foundation")
def nurses(k):
    red = "#e0144c"
    panel(k)
    k.add(path("M17.6 67.4 L20 67.6 C26 70.4 42 69.6 66.4 66.6 C56 70.6 48 74 42 77 C32 81.6 20 82 18 74 C17.4 72 17.4 69 17.6 67.4 Z", red), path("M27.6 71.4 C35 72.8 43 72.4 50 71 C43 74 34 77.6 28.6 76.8 C26 76.4 26 73 27.6 71.4 Z", "#ffffff"),
          path("M57 63 C52.6 59.6 53.6 55 55.4 51.6 C56 54 57.4 54.4 58 52.6 C58.6 49 59 46.6 61 44.4 C60.6 49 63.6 52 63 57 C62.6 60.6 60 62.8 57 63 Z", red), path("M58 61.6 C56.4 59.6 57 57.4 58.4 55.8 C60 57.8 60 60.4 58 61.6 Z", "#ffffff"),
          lab(41.4, 97, "NURSES SAVE LIVES", 6.4, "#2f3a8c", 62, SANS, "700"))
    finish(k)
    tag(k, "georgianurses.org", 131.6, 14.4, INK, 115, MINION, "500")


@ga("Historic Preservation")
def historic(k):
    brown, tan, rd = "#5c4a40", "#d8c09a", "#a83a2c"
    cornice = lambda x0, x1: "".join(rect(x0, y, x1 - x0, h, c) for y, h, c in ((10, 2.4, "#6a5236"), (12.4, 3, "#d4b484"), (15.4, 1.6, "#6a5236"), (17, 12.6, "#8a7c70"), (29.6, 2.6, "#6a5236"))) + "".join(circle(x, 23.4, 2.6, "none", stroke="#c9bcae", sw=.7) for x in range(int(x0) + 5, int(x1), 7))
    leaf = "".join(g(path("M0 0 C14 -22 40 -24 56 -4 C44 -4 36 2 30 12 C20 8 8 6 0 0 Z", "#dba48c", .5, stroke="#c98a70", sw=.8), 170, 78, 1.1, rotate=a) for a in (-20, 50, 130, 200, 290))
    ground = rect(0, 0, 300, 150, k.lin([(0, "#fbf2de"), (.55, "#f6e6cc"), (.78, "#a8bcd4"), (1, "#2a6cb4")], x1=.5, y1=.3, x2=1, y2=1)) + rect(0, 0, 160, 150, k.lin([(0, "#b8362a"), (.5, "#dd8e74"), (1, "#f6e6cc", 0)], x2=1, y2=0)) + path("M160 150 L300 60 L300 150 Z", k.lin([(0, "#6f9ccc", 0), (1, "#2a6cb4", .9)], x2=1, y2=1))
    panel(k, "#f6e6cc", ground, leaf, cornice(6, 70), cornice(232, 294))
    cx, cy = 42, 76
    scene = clip(k, "scene", f"M{cx} {cy - 33} A33 33 0 1 1 {cx - .1} {cy - 33} Z")
    b = rect(0, 40, 90, 74, "#9cc8e6") + rect(8, 54, 18, 56, "#a8583c") + rect(11, 62, 6, 9, "#e8e4da", stroke="#5a2a1a", sw=.6) + rect(11, 78, 6, 9, "#e8e4da", stroke="#5a2a1a", sw=.6) + rect(62, 62, 16, 48, "#b87a58") + rect(66, 68, 6, 8, "#cfe0e8", stroke="#6a3a24", sw=.6) + path("M63 82 C64 76 76 76 77 82 Z", "#4f8a6a")
    b += rect(22, 54, 40, 54, rd) + path("M20 54 L64 54 L64 57 L20 57 Z M34 54 L42 46 L50 54 Z M22 50 L25 50 L25 54 L22 54 Z M59 50 L62 50 L62 54 L59 54 Z", tan, stroke="#6a4a2c", sw=.5) + rect(20, 60, 44, 1.8, tan)
    b += "".join(rect(x, 64, 7, 13, "#2f3a44", stroke=tan, sw=1) + line(x, 70.4, x + 7, 70.4, tan, .7) for x in (25, 33.6, 42.2, 50.8)) + rect(20, 79, 44, 3, tan) + rect(22, 82, 40, 5, "#7a2418")
    b += "".join(rect(x, 88, w, 16, "#24303a", stroke="#d29a5c", sw=.9) for x, w in ((24, 11), (48, 12))) + rect(37, 87.6, 9.6, 20, "#5a1f14", stroke="#d29a5c", sw=.9) + rect(39, 90, 5.6, 9, "#24303a") + rect(0, 107, 90, 8, "#c4b8a8")
    k.add(circle(cx, cy, 45, brown, stroke="#f0e4d0", sw=1.4), circle(cx, cy, 34, "#f0e4d0"), scene(b), arc_text("PRESERVE", 37, 0, 7.4, "#ffffff", span=54, family=HUMAN, cx=cx, cy=cy), arc_text("GEORGIA DOWNTOWNS", 37, 180, 6.8, "#ffffff", span=122, family=HUMAN, inside=True, cx=cx, cy=cy))
    finish(k, outline="#fbf2de", x0=88)
    tag(k, "HISTORIC PRESERVATION", 131, 11.4, INK, 153, GEO, "800")


@ga("Pediatric Cancer Research (Joanna)")
def joanna(k):
    panel(k)
    girl = path("M36 76 C37 66 37.6 60 38 54 L25 46 L18 43 L16 40.6 L20 41.4 L18.6 39 L22.4 42 L27.4 43.4 L38 48.4 L41 47.6 C37 45 37.6 40 41 39 C44 37 49 38 49.4 42 C50 45 48.4 47 46.6 47.8 L50 48.6 L60 44 L64.6 42 L66 39.8 L66.4 42 L69 41.4 L66.6 44.2 L60 47.6 L50.6 54 C51 62 52.4 70 53.6 77 L52 83 L52.6 86 L48.4 86 L47.6 82.4 L43.6 82.4 L43 86 L37.6 86 L39 82.4 Z", INK)
    girl += path("M37.6 42.4 C35 40 37 37 40 39 Z M49 41 C52 38.4 53 42 50 44 Z M37 43 C41 40 46 40 51 43 L49.6 44 L38 44.6 Z", INK)
    mound = path("M8 86 C18 84 26 87 36 85 C46 87 58 84 76 86 C72 102 58 110 42 110 C26 110 12 102 8 86 Z", INK) + grass(9, 34, 88, 26, INK, 46, 3, .9, 6) + grass(53, 76, 88, 26, INK, 42, 5, .9, 6) + grass(30, 58, 88, 7, INK, 40, 8, .8, 2)
    mound += "".join(ellipse(x, y, .9, 3, INK, rotate=r) for x, y, r in ((15, 62, -8), (20, 65, 4), (11, 68, -14), (66, 62, 6), (71, 66, 12), (62, 68, -4)))
    k.add(girl, mound)
    finish(k)
    red = "#b0303c"
    k.over(lab(150, 125.8, "Joanna McAfee", 10.6, red, 97, "'Comic Sans MS','Chalkboard SE',cursive", "700"), lab(149, 134.6, "Childhood Cancer Foundation", 8, red, 126, "'Comic Sans MS','Chalkboard SE',cursive", "400"))


@ga("Public Safety First Responder")
def first_responder(k):
    y = "#f2c81c"
    cx, cy = 42.8, 75.6
    panel(k)
    inner = clip(k, "disc", f"M{cx} {cy - 21} A21 21 0 1 1 {cx - .1} {cy - 21} Z")
    fl = rect(20, 54, 46, 44, "#ffffff") + rect(20, 54, 30, 24, "#24408c") + rect(50, 54, 20, 12, "#c8202a") + rect(20, 90, 46, 10, "#c8202a") + "".join(star(*[float(q) for q in pt(38, 66, 11.6, a).split()], 1.7, "#ffffff") for a in range(0, 360, 36))
    arch = path("M-8 8 L-8 -3 L8 -3 L8 8 L4.6 8 L4.6 1 A4.6 4.6 0 0 0 -4.6 1 L-4.6 8 Z M-9.4 -6 L9.4 -6 L9.4 -3 L-9.4 -3 Z M-6 -9 L6 -9 L8 -6 L-8 -6 Z M-10 8 L10 8 L10 10 L-10 10 Z", y, stroke="#7a5a0c", sw=.6) + path("M-2.4 8 L-2.4 2 M2.4 8 L2.4 2", "none", stroke=y, sw=1.2)
    k.add(circle(cx, cy, 32.6, y, stroke=INK, sw=1.6), "".join(path(f"M{pt(cx, cy, 21, a)} L{pt(cx, cy, 32.4, a)}", "none", stroke=INK, sw=1) for a in (-150, -30, 40, 140)), inner(fl, g(arch, 38, 66, .8), rect(20, 77.6, 46, 13, y), line(20, 77.6, 66, 77.6, INK, .9), line(20, 90.6, 66, 90.6, INK, .9)),
          circle(cx, cy, 21, "none", stroke=INK, sw=1.4), lab(cx, 83.4, "FIRST", 5.6, INK, 16, HEAVY, "900"), lab(cx, 89.6, "RESPONDER", 5.8, INK, 34, HEAVY, "900"), arc_text("LAW ENFORCEMENT", 24.4, 0, 5.6, INK, span=104, family=SANS, weight="800", cx=cx, cy=cy),
          arc_text("FIRE", 24.4, 180, 6, INK, span=28, family=SANS, weight="800", inside=True, cx=cx, cy=cy), arc_text("9-1-1", 24.4, 262, 5.8, INK, span=30, family=SANS, weight="800", inside=True, cx=cx, cy=cy), arc_text("EMS", 24.4, 98, 5.8, INK, span=24, family=SANS, weight="800", inside=True, cx=cx, cy=cy))
    finish(k)
    tag(k, "Injured in the Line of Duty", 131, 11.4, INK, 147, SERIF)


@ga("Legislator Emeritus")
def legislator(k):
    st, dk = "#e2d9cc", "#b0a496"
    gold = k.lin([(0, "#fbe98a"), (.45, "#ecc944"), (1, "#c69a24")], x2=1, y2=.2)
    d = rect(30.4, 14, 1.6, 10, "#cfc6b8") + path("M28.6 24 C27.6 18 29.6 14 31.2 14 C33 14 34.6 18 33.8 24 Z M31.2 14 L34 11", "#d8d0c4", stroke=dk, sw=.7) + circle(31.2, 12.6, 1.4, "#d8d0c4") + path("M23 38 C23 30 27 26 31.2 25.6 C35.4 26 39.4 30 39.4 38 Z", gold, stroke="#a88420", sw=.6)
    d += rect(21.4, 38, 19.6, 2.4, st, stroke=dk, sw=.4) + rect(23, 40.4, 16.4, 14, st, stroke=dk, sw=.4) + "".join(rect(x, 42.4, 2.6, 10, "#3f8cc4") for x in (24.6, 29.9, 35.2)) + rect(20.6, 54.4, 21.2, 4, st, stroke=dk, sw=.5)
    d += path("M2 86 C2 66 16 58 31 58 C46 58 60 66 60 86 Z", gold, stroke="#a88420", sw=.8) + "".join(path(f"M31 58 C{31 + a * .7} 62 {31 + a} 74 {31 + a} 86", "none", stroke="#b8902a", sw=.7) for a in (-24, -16, -8, 0, 8, 16, 24)) + path("M8 82 C8 72 14 65 22 62 C16 68 13 76 13 84 Z", "#fff6c0", .7)
    d += rect(0, 86, 62, 5, st, stroke=dk, sw=.5) + rect(0, 91, 60, 16, "#ece4d8") + rect(0, 107, 62, 3.6, st, stroke=dk, sw=.4) + rect(0, 110.6, 61, 36, "#e6dccf") + "".join(circle(x, 99, 2.8, "#3f8cc4", stroke=dk, sw=.7) for x in (4, 17, 30.4, 43.6, 55.4))
    d += "".join(rect(x - 3, 113.6, 6, 17, "#3f8cc4", stroke="#ffffff", sw=.8) + path(f"M{x} 113.6 L{x} 130.6 M{x - 3} 119 L{x + 3} 119 M{x - 3} 125 L{x + 3} 125", "none", stroke="#ffffff", sw=.5) for x in (4, 17, 30.4, 43.6, 55.4)) + "".join(rect(x, 91, 1.8, 54, dk, opacity=.5) for x in (9.6, 23, 36, 49)) + rect(0, 135, 64, 10, st, stroke=dk, sw=.5)
    panel(k, k.lin([(0, "#a4dcf4"), (.6, "#d4eefa"), (1, "#eef8fc")]), clouds(((130, 60, 1.4), (230, 100, 1.6), (100, 110, 1)), o=.35), d, rect(64, 139, 60, 1, "#d8a83c"))
    finish(k)
    tag(k, "LEGISLATOR EMERITUS", 131.6, 13.4, INK, 149, SANS, "400")


@ga("Rotary International")
def rotary(k):
    b, tan = "#1a84c4", "#cdb98a"
    cx, cy = 43, 74.6
    panel(k)
    teeth = "".join(g(path("M-1.7 -30 L-1.2 -33 L1.2 -33 L1.7 -30 Z", tan, stroke=b, sw=.6), cx, cy, rotate=i * 15) for i in range(24))
    spokes = "".join(g(path("M-3 -20 L-1.7 -6 L1.7 -6 L3 -20 Z", tan, stroke=b, sw=.6), cx, cy, rotate=30 + i * 60) for i in range(6))
    k.add(teeth, circle(cx, cy, 30, tan, stroke=b, sw=.8), circle(cx, cy, 28, b), circle(cx, cy, 20.8, tan, stroke=b, sw=.6), circle(cx, cy, 18.4, "#ffffff", stroke=b, sw=.6), spokes, circle(cx, cy, 6.6, tan, stroke=b, sw=.8), circle(cx, cy, 3.4, "#ffffff", stroke=b, sw=.8), rect(cx - .8, cy + 2.6, 1.6, 2, "#ffffff"),
          path(f"M{pt(cx, cy, 20.8, 170)} L{pt(cx, cy, 28, 170)} L{pt(cx, cy, 28, 190)} L{pt(cx, cy, 20.8, 190)} Z M{pt(cx, cy, 20.8, -10)} L{pt(cx, cy, 28, -10)} L{pt(cx, cy, 28, 10)} L{pt(cx, cy, 20.8, 10)} Z", tan),
          arc_text("ROTARY", 22.4, 0, 5.4, "#f4e8c4", span=66, family=SANS, cx=cx, cy=cy), arc_text("INTERNATIONAL", 22.4, 180, 5.2, "#f4e8c4", span=128, family=SANS, inside=True, cx=cx, cy=cy),
          arc_text("“SERVICE ABOVE SELF”", 34.8, 0, 5.8, b, span=122, family=SERIF, cx=cx, cy=cy), arc_text("1905-2005", 34.8, 180, 7.4, b, span=58, family=SERIF, inside=True, cx=cx, cy=cy))
    finish(k)
    tag(k, "ROTARY INTERNATIONAL", 132.6, 15.4, b, 144, SERIF, "700")


@ga("Share the Road")
def share_the_road(k):
    streaks = "".join(line(150 + i * 5, 22 + i * 7, 290, 22 + i * 7, "#dfe3e6", 1, .6) for i in range(10))
    panel(k, "#ffffff", streaks, ghost(g(cyclist("#c4dc9c"), 176, 40, .84), .7), ghost(g(cyclist("#f4d48c"), 92, 40, .84), .75), rect(PX0, 124, 288, 20, INK),
          path("M60 20 L150 20 L150 100 L60 100 Z", k.lin([(0, "#ffffff", 0), (1, "#ffffff", 0)])))
    k.add(g(cyclist(k.lin([(0, "#2aa4e0"), (1, "#8cd0f2")], x2=1, y2=0), "#2aa4e0"), 13.6, 45, .82))
    finish(k, box="#ffffff")
    k.over(lab(149.6, 133.4, "SHARE THE ROAD", 19.6, "#f7c21c", 138, "Impact,'Arial Narrow',sans-serif", "700", stroke=INK, sw=3.6), lab(149.6, 133.4, "SHARE THE ROAD", 19.6, "#f7c21c", 138, "Impact,'Arial Narrow',sans-serif", "700"))


@ga("Shepherd Center")
def shepherd(k):
    b, y = "#0f5c88", "#e8cf4a"
    panel(k, "#ffffff", bottom(k, b, 115))
    fig = circle(42.6, 63, 3.4, "none", stroke="#ffffff", sw=1.2) + path("M33 59.6 C33.6 66 38 68 41 73 C42 76 42.2 78 42.2 80 M52.6 59.6 C52 66 48 68 45 73 C43.6 76 42.6 80 42 86", "none", stroke="#ffffff", sw=1.2, cap="round")
    hands = "".join(path(d, "none", stroke=y, sw=1.1, cap="round") for d in ("M41.6 98 C41.6 88 41 82 35 78 C28 74 22 72 18 68", "M36 80 C30 74 25 70 21.6 64", "M37 78 C33 72 29 67 26.6 62", "M18 74 C22 80 30 82 32 88 C33 92 32 95 32.6 98"))
    k.add(circle(42.6, 74.4, 30, b, stroke=y, sw=1.2), fig, hands, g(hands, 85.2, 0, -1, 1))
    finish(k, mark="#062f48", x0=78.6, hole="#ffffff")
    tag(k, "Shepherd Center", 131.6, 13.6, "#ffffff", 116, GEO, "600", 151)
    k.over(line(82, 137.6, 218, 137.6, y, .9))


@ga("Sickle Cell Foundation")
def sickle_cell(k):
    red, skin, dk = "#c8242c", "#e9b795", "#a86a4a"
    panel(k, "#dcdddf", edge=red)
    hand = path("M12 60 C16 52 22 48 27 48 C30 49 30 52 28 54 C24 58 23 63 25 68 C28 72 34 76 38 80 C42 84 43 92 42 96 C38 98 34 95 31 91 C26 84 16 80 12 74 C10 70 10 64 12 60 Z", skin, stroke=dk, sw=.7)
    hand += path("M25 68 C27 74 32 80 37 83 M20 69 C23 76 28 82 34 87 M15 69 C18 76 24 82 31 90 M27 48 C25 52 22 55 20 58", "none", stroke=dk, sw=.8, cap="round") + path("M27 49 C29 49 30 51 28.6 53 C27 53 26 51 27 49 Z", "#f7ddc8")
    k.add(hand, g(hand, 84.6, 0, -1, 1), path("M42.4 83 C28 73 25 62 28 55 C31 49 39 48.6 42.4 55 C46 48.6 54 49 57 55 C60 62 57 73 42.4 83 Z", k.rad([(0, "#f04a4a"), (.7, red), (1, "#7a0f16")], .4, .35, .75)), path("M39.6 58 L45.6 58 L45.6 63 L50.6 63 L50.6 69 L45.6 69 L45.6 74 L39.6 74 L39.6 69 L34.6 69 L34.6 63 L39.6 63 Z", "#ffffff"),
          path("M31 57 C32 53.6 35 53 37 53.6", "none", stroke="#ffffff", sw=1.4, cap="round", opacity=.8), "".join(lab(42, 104.4 + i * 9.8, t, 6.6, INK, 52, GEO, "700") for i, t in enumerate(("GIVE BLOOD.", "GET TESTED.", "SAVE LIVES."))))
    finish(k, x0=78.6)
    tag(k, "SICKLECELLGA.ORG", 134, 8, red, 100, GEO, "600", 152)


@ga("Sons of Confederate Veterans")
def scv(k):
    red, navy, w = "#c8102e", "#14235a", "#ffffff"
    panel(k, w, rect(PX0, 126, 288, 2.4, "#e2cf8a", stroke="#a8924a", sw=.4))
    arms = "".join(g(path("M-19 -8.6 L-13 -14 L13 -14 L19 -8.6 L15 -4.6 L-15 -4.6 Z", w, stroke=INK, sw=1.1, join="round") + path("M-17 -8.8 L-12.4 -12.8 L12.4 -12.8 L17 -8.8 L14.4 -5.8 L-14.4 -5.8 Z", "none", stroke=INK, sw=.4) + lab(0, -11.2 if a == 180 else -7.8, t, 4.6, INK, tw, SANS, "500", rotate=180 if a == 180 else None), x, y, rotate=a)
                   for a, x, y, t, tw in ((0, 42.6, 54.4, "CONFEDERATE", 25), (90, 63, 75.2, "VETERANS", 20), (180, 42.6, 96, "1896", 9), (270, 22.2, 75.2, "SONS OF", 16)))
    box = clip(k, "square", "M20.6 53.4 L64.6 53.4 L64.6 97 L20.6 97 Z")
    fl = rect(20, 53, 46, 45, red) + path("M20.6 53.4 L64.6 97 M64.6 53.4 L20.6 97", "none", stroke=w, sw=10.4) + path("M20.6 53.4 L64.6 97 M64.6 53.4 L20.6 97", "none", stroke=navy, sw=7.6)
    fl += "".join(star(42.6 + a * d, 75.2 + b * d, 2.4, w) for a, b in ((1, 1), (1, -1), (-1, 1), (-1, -1)) for d in (6.4, 12.2, 18)) + star(42.6, 75.2, 2.4, w)
    k.add(arms, rect(19.4, 52.2, 46.4, 46, w, stroke=INK, sw=1), box(fl))
    pl = "M83 114.6 L217 114.6 L220 119 L217.6 121 L217.6 131 L220 133 L217 137.4 L83 137.4 L80 133 L82.4 131 L82.4 121 L80 119 Z"
    k.over(path(pl, "#e8d27c", stroke="#6a5a1c", sw=1), g(path(pl, "none", stroke="#8a7628", sw=.6), 150 * .03, 126 * .12, .97, .88))
    finish(k, box=w)
    tag(k, "SONS OF CONFEDERATE VETERANS", 131.4, 13.4, INK, 122, CONDENSED, "700")


@ga("America 250")
def america_250(k):
    navy, red = "#232c48", "#c8382c"
    fl = path("M0 34 L46 34 C52 58 48 86 34 110 C20 104 8 100 0 98 Z", "#8a86ac") + "".join(star(x, y, 3.4, "#f3e8d6", rot=-70) for x, y in ((12, 44), (24, 41), (36, 42), (10, 58), (22, 56), (12, 74), (40, 54), (10, 90)))
    fl += "".join(path(f"M{44 - i * 2} {38 + i * 18} C{76 - i * 6} {50 + i * 17} {110 - i * 14} {60 + i * 18} {160 - i * 24} {90 + i * 17} L{152 - i * 24} {100 + i * 17} C{104 - i * 14} {74 + i * 17} {76 - i * 6} {62 + i * 17} {42 - i * 2} {48 + i * 18} Z", "#dd9484") for i in range(4))
    k.face = "#f3e6d0"
    r = random.Random(2)
    k.add("".join(ellipse(r.uniform(0, 300), r.uniform(0, 150), r.uniform(8, 26), r.uniform(4, 12), r.choice(("#fbf2e2", "#e8d6b8")), .4) for _ in range(40)), ghost(fl, .8), rect(0, 34.6, 300, 1.8, red), rect(0, 5, 300, 2, "#2a4a7a"), state(navy, 13.6, 51.6, 55, 72),
          "".join(star(x, y, 4, red) for x, y in ((50, 63), (46.6, 72), (58.6, 75.6), (64, 87), (70, 97), (64.6, 101), (65.6, 111))), lab(38, 101.4, "1776", 19, "#ffffff", 37, SERIF, "400"))
    number(k, 77.6, 288, 43)
    k.over(lab(150.6, 25, "GEORGIA", 22.6, INK, 102, "'Times New Roman',Times,serif", "400"))
    k.over(lab(151, 33, "250 Year Anniversary Revolutionary War", 7, INK, 150, SERIF, "700"))
    decal(k)
    tag(k, "COUNTY", 138.6, 18, INK, 49, CONDENSED, "700", 150.6)


@ga("Support Our Troops")
def support_troops(k):
    blue, red = "#3a5fae", "#c8242c"
    band = path("M6 16 C60 10 120 14 170 26 C210 36 250 40 294 28 L294 6 L170 6 C120 4 60 6 6 14 Z", k.lin([(0, "#ffffff"), (.3, "#c4cfe8"), (1, "#2a56ac")], x2=1, y2=0)) + path("M6 24 C60 16 120 24 170 32 C210 40 250 42 294 32 L294 22 C250 34 210 28 170 20 C120 12 60 10 6 18 Z", k.lin([(0, "#fbe4e4"), (.4, "#eca4a4"), (1, "#d8302c")], x2=1, y2=0))
    stars = "".join(star(x, y, r, "#ffffff", rot=-80, stroke="#b9bcc4", sw=.4) for x, y, r in ((16, 19, 3), (28, 19, 3), (40, 21, 3), (54, 23, 3), (170, 37, 3), (184, 38, 3), (198, 38, 3.4), (212, 38, 3.6), (234, 36, 5), (254, 28, 5), (270, 18, 8), (228, 14, 5), (240, 22, 4)))
    panel(k, "#ffffff", band, stars)
    box = clip(k, "photo", "M11 42.6 L74 42.6 L74 105 L11 105 Z")
    pic = rect(11, 42, 64, 64, "#1f3a7c") + "".join(star(14 + i * 8 + (j % 2) * 4, 48 + j * 8, 2.6, "#e8ecf4", rot=-70) for i in range(6) for j in range(7)) + "".join(path(f"M{56 + i * 3} 40 L{63 + i * 3} 40 C{66 + i * 3} 62 {72 + i * 3} 84 {76 + i * 3} 106 L{69 + i * 3} 106 C{64 + i * 3} 84 {60 + i * 3} 62 {56 + i * 3} 40 Z", "#c8303a" if i % 3 == 0 else "#f3ecec") for i in range(0, 9, 1))
    pic += path("M42 78 C50 70 58 78 64 84 L58 104 L40 104 Z", "#ffffff") + path("M42 80 C48 76 54 82 60 88 M42 88 C48 84 52 90 56 96", "none", stroke="#c8303a", sw=3)
    pic += path("M15 106 L15 82 C20 78 27 76 31 74 L30 66 L28 64 C27 56 33 50 41 50 C48 50 53 55 53 62 L56 64 L53 66 L54 70 C53 76 49 78 44 78 L42 82 C46 88 48 98 48 106 Z", blue, stroke="#e8ecf4", sw=.8) + rect(18, 50, 2.4, 40, blue) + path("M46 106 C48 98 54 94 58 92 C54 86 56 78 63 76 C71 75 75 81 74 88 L75 106 Z", blue, stroke="#e8ecf4", sw=.8)
    k.add(box(pic), lab(42, 111, "SupportOurTroops.Org", 6, "#2a4a94", 57, SANS, "700"))
    finish(k, outline="#ffffff", x0=79)
    for col, sw in ((INK, 2.6), (red, .5)):
        k.over(lab(152, 134, "Support Our Troops!", 19, red, 156, BRUSH, "700", style="italic", stroke=col, sw=sw))


@ga("Thank a Lineman")
def lineman(k):
    gold = k.lin([(0, "#f7cf5a"), (.25, "#fbe08c"), (.52, "#c8912c"), (.74, "#f3d27c"), (1, "#c8922e")], x2=1, y2=0)
    panel(k, "#ffffff", top(k, gold), bottom(k, gold, 113))
    w = "#ffffff"
    k.add(state(INK, 11.4, 43, 56, 66))
    k.add(path("M11 66 C30 68 50 74 62 82 M11 72 C30 74 48 80 66 90", "none", stroke=w, sw=.9))
    man = circle(46, 67.6, 3.4, w) + path("M42 66.4 C42 62.4 50 62.4 50.4 66.6 L51.6 67.4 L41.6 67.4 Z", w) + path("M42 71.6 C46 69.6 50 71 50.4 75 C51 80 49 85 47 88 L49 95 L46 97 L42.6 89 L37.6 92 L34 97.6 L31 95.6 L35 88.6 L40.6 84.6 L41 78 L35.6 82 L31 79.8 L32 77.6 L35.6 78.8 Z", w)
    man += path("M29.6 74 L34 108", "none", stroke=w, sw=3) + path("M20 84 L38 80 M22 90 L38 86.6", "none", stroke=w, sw=1.8) + "".join(rect(x, y, 2, 3.6, w) for x, y in ((21, 80), (26, 79), (33, 77.4), (23, 86), (28, 85))) + path("M31 88 C36 92 44 92 47 86", "none", stroke=w, sw=.9)
    k.add(man)
    k.over(rect(81, 118.6, 138, 20, "#ffffff"))
    finish(k, x0=80)
    tag(k, "Thank a Lineman", 132.4, 14, INK, 124, HUMAN, "400")


# -------------------------------------------------------------------- sports

@ga("Atlanta Falcons")
def falcons(k):
    red = "#a71930"
    panel(k, "#e4e4e6", rect(PX0, 114, 288, 30, "#ffffff"), rect(PX0, 114, 288, 4.4, INK), rect(PX0, 120, 288, 17.4, red), rect(PX0, 139, 288, 6, INK))
    bird = path("M12 52 L34 47 C48 46 58 50 66 56 C72 58 75 62 74 68 C71 64 67 64 63 65 L58 70 C55 78 50 84 44 90 L42 82 L36 94 L34 84 L26 92 L28 80 L18 84 L26 72 L14 72 L26 63 L10 60 L25 56 Z", INK, stroke="#ffffff", sw=4.4, join="round")
    bird = bird + path("M12 52 L34 47 C48 46 58 50 66 56 C72 58 75 62 74 68 C71 64 67 64 63 65 L58 70 C55 78 50 84 44 90 L42 82 L36 94 L34 84 L26 92 L28 80 L18 84 L26 72 L14 72 L26 63 L10 60 L25 56 Z", INK)
    bird += path("M20 53.4 L36 50 L52 53 L38 56 Z M20 60.6 L36 58.6 L50 59 L34 64 Z M22 70 L36 64.6 L48 63.6 L32 74 Z M29 82 L38 71 L48 67 L40 78 Z M42 80 L50 69 L55 67.4 L48 80 Z", red)
    bird += path("M66 57 C72 59 74 63 73.6 67 C71 64 67.6 63.4 64 64.4 C62 61 63 58 66 57 Z", "#f0b83a", stroke=INK, sw=.8) + path("M56 55.4 C59 55 62 56.4 63 58.6 C60 59.4 57.4 58 56 55.4 Z", "#ffffff") + circle(60, 57.4, .9, INK)
    k.add(g(bird, 1.6, 3.6))
    finish(k, mark="#5a0d1a")
    tag(k, "ATLANTA FALCONS", 133, 12.6, "#ffffff", 149, SLAB, "900")


@ga("Atlanta Braves")
def braves(k):
    red, navy = "#ce1141", "#13274f"
    panel(k)
    for col, sw in ((navy, 5.4), ("#ffffff", 2.6), (red, 1.4)):
        k.add(lab(39.6, 98, "A", 54, red, 42, BRUSH, "700", stroke=col, sw=sw))
    finish(k)
    for col, sw in ((navy, 2.8), (red, .6)):
        k.over(lab(150, 134, "Atlanta Braves", 21, red, 134, BRUSH, "700", stroke=col, sw=sw))


@ga("Atlanta United")
def atlanta_united(k):
    red, gold = "#9d2235", "#a29061"
    herring = "".join(path(f"M{62 + i * 8} 4 l4 4 l-4 4 " * 1 + "".join(f"M{62 + i * 8} {4 + j * 4} l4 4 l4 -4 " for j in range(36)), "none", stroke="#d9d6cc", sw=.4) for i in range(30))
    panel(k, "#ecebe5", herring, rect(PX0, 0, 58, 150, red), "".join(rect(x, 0, 11.4, 150, INK) for x in (15.4, 38.4)), rect(60.4, 0, 2, 150, INK))
    cx, cy = 35, 75.4
    k.add(circle(cx, cy, 25.6, INK, stroke=gold, sw=1.4), circle(cx, cy, 24, "none", stroke=gold, sw=.6), circle(cx, cy, 16, red, stroke=gold, sw=1.2), rect(cx - 5, cy - 15.6, 10, 31.2, INK), v.word("A", cx - 10, cy - 12, 20, 24, gold, INK, s=4.8, ew=.8),
          arc_text("ATLANTA", 18.4, 0, 5.4, gold, span=92, family=SANS, cx=cx, cy=cy), arc_text("UNITED FC", 18.4, 180, 5.4, gold, span=112, family=SANS, inside=True, cx=cx, cy=cy))
    k.over(rect(97, 118, 104, 16.4, "none", stroke=gold, sw=1.4), v.word("UNITE & CONQUER", 101, 121, 96, 10.4, gold, s=2.1, foot=False))
    finish(k, x0=79)


@ga("Atlanta Hawks")
def hawks(k):
    red = "#c8102e"
    panel(k)
    cx, cy = 46, 75.6
    # a hawk's head cut from a disc: beak right, throat opening to the left
    k.add(circle(cx, cy, 27, red), path(f"M{cx - 30} 58 L{cx - 4} 62 C{cx + 6} 60 {cx + 18} 68 {cx + 18} 80 L{cx + 13} 87 C{cx + 12} 82 {cx + 8} 79 {cx + 2} 80 C{cx - 8} 81 {cx - 18} 84 {cx - 30} 90 Z", "#ffffff"),
          path(f"M{cx - 9} 65.4 C{cx - 5} 65 {cx - 2} 66.6 {cx + 1} 69.4 C{cx - 3} 71.4 {cx - 8} 70 {cx - 9} 65.4 Z", red), path(f"M{cx - 21} 60.4 L{cx - 3} 63.4 C{cx + 5} 62 {cx + 15} 69 {cx + 16} 79", "none", stroke="#ffffff", sw=1))
    finish(k, x0=80, x1=284)
    tag(k, "ATLANTA HAWKS", 131.8, 17.4, INK, 141, SLAB, "900")


@ga("Georgia PGA Foundation")
def golf(k):
    cx, cy = 34.6, 98.4
    ball = clip(k, "ball", f"M{cx} {cy - 34} A34 34 0 1 1 {cx - .1} {cy - 34} Z")
    pole = path("M66 58 L58 88", "none", stroke="#3f4a2a", sw=1.6) + path("M66 62 C70 40 76 24 82 14 C62 22 44 26 22 27 C16 36 10 44 6 54 C28 50 48 54 66 62 Z", "#c9a22a") + path("M40 26 C42 34 40 44 34 51 L46 53 C52 44 52 34 50 24.6 Z M66 62 C70 40 76 24 82 14 C76 18 70 21 64 23 C64 34 62 48 58 58 Z", "#a88218", .45)
    panel(k, k.lin([(0, "#dfe9f4"), (1, "#eef3f9")]), pole, ellipse(cx, 133, 30, 5, "#6a727c", .5), circle(cx, cy, 34, "#f6f7f8"), ball(dimples(cx, cy, 34), circle(cx, cy, 34, k.rad([(0, "#ffffff", .5), (.45, "#ffffff", 0), (.8, "#7c8590", .28), (1, "#3a424c", .62)], .38, .3, .78)), ""))
    k.add(lab(44, 46, "18", 16, "#6a5210", 23, SERIF, "700", rotate=8))
    finish(k)
    tag(k, "Play Golf Georgia", 131.4, 15.4, "#4a8a2c", 127, HUMAN)


@ga("Georgia Soccer Association")
def soccer(k):
    navy, red = "#232c78", "#d8303a"
    ball = em.soccer_ball(24, 106, 41) + circle(24, 106, 41, k.rad([(0, "#ffffff", 0), (.7, "#8a96a8", .15), (1, "#2a3444", .55)], .35, .3, .8))
    net = "".join(path(d, "none", stroke="#f4f7fb", sw=1.3) for d in ("M6 62 C20 70 40 74 58 84 C66 92 68 110 62 144", "M6 90 C22 92 40 96 66 100", "M28 60 C26 84 30 110 40 146", "M46 66 C44 84 46 112 56 146", "M6 122 C26 120 46 122 66 118", "M12 60 C8 86 12 116 20 146"))
    panel(k, k.lin([(0, "#c4d4f0"), (.4, "#eef2fa"), (1, "#c9d8f2")], x2=1, y2=1), ball, net)
    small = em.soccer_ball(66, 47, 8.4, red)
    k.add(v.word("GEORGIA", 11, 31.6, 50, 9.4, navy, "#ffffff", s=2.5, ew=.6, skew=8), v.word("SOCCER", 14, 42.8, 43, 9.4, navy, "#ffffff", s=2.5, ew=.6, skew=8), path("M50 28 C62 26 70 32 71 40 C66 34 58 31 50 28 Z", red), small)
    finish(k)
    tag(k, "Your State. Your Game.", 130.6, 12, navy, 133, SLAB, "700", style="italic")


@ga("Georgia Tennis Foundation")
def tennis(k):
    olive = "#5a5a2c"
    net = rect(0, 74, 300, 32, "#cfe8f6", opacity=.5) + "".join(line(x, 74, x, 118, "#ffffff", .7, .85) for x in range(6, 296, 4)) + "".join(line(6, y, 294, y, "#ffffff", .7, .85) for y in range(78, 118, 4)) + rect(0, 73, 300, 2.8, "#ffffff")
    court = rect(0, 105, 300, 45, k.lin([(0, "#c8dc6c"), (1, "#8cb43c")])) + rect(0, 128, 300, 5, "#6a9a34") + rect(136, 125, 16, 12, "#ffffff")
    balls = "".join(circle(x, y, r, "#cfe04a", stroke="#9ab42c", sw=.6) + path(f"M{x - r * .8:.1f} {y - r * .6:.1f} C{x - r * .1:.1f} {y - r * .3:.1f} {x - r * .1:.1f} {y + r * .4:.1f} {x - r * .7:.1f} {y + r * .7:.1f} M{x + r * .8:.1f} {y - r * .6:.1f} C{x + r * .1:.1f} {y - r * .3:.1f} {x + r * .1:.1f} {y + r * .4:.1f} {x + r * .7:.1f} {y + r * .7:.1f}", "none", stroke="#ffffff", sw=1) for x, y, r in ((44, 127, 9.4), (246, 128, 9)))
    face = clip(k, "face", "M24 28 C44 24 56 38 56 58 C56 76 48 84 38 84 C22 84 8 66 7 48 C7 36 13 30 24 28 Z")
    strings = "".join(line(-40, y, 60, y, "#6a6a3a", .5) for y in range(-60, 60, 3)) + "".join(line(x, -60, x, 60, "#6a6a3a", .5) for x in range(-40, 60, 3))
    rk = face(g(strings, 32, 56, rotate=-20)) + path("M24 28 C44 24 56 38 56 58 C56 76 48 84 38 84 C22 84 8 66 7 48 C7 36 13 30 24 28 Z", "none", stroke=olive, sw=3)
    rk += path("M38 84 C46 88 50 94 54 100 M52 74 C51 84 54 92 57 99", "none", stroke=olive, sw=2.6) + path("M52 97 L58 95.6 L80 131 C80 135 76 137 73 134 Z", olive) + path("M60 108 L65 105 M64 114 L69 111 M68 121 L73 118 M72 127 L77 124", "none", stroke="#8a8a54", sw=.9)
    panel(k, k.lin([(0, "#5aa8dc"), (.5, "#c4e2f4"), (.7, "#e4f2fa")]), court, net, balls, rk)
    finish(k, x0=80)
    tag(k, "georgia.usta.com", 131.6, 14.4, INK, 121, MINION, "600")


@ga("NASCAR")
def nascar(k):
    cols = ("#f3c22c", "#e0402f", "#17966a", "#1f78c4")
    band = lambda y, h, c, dx=0: path(f"M0 {y} C22 {y - 10} 40 {y - 6} 52 {y + 8} C60 {y + 18} 74 {y + 12} 96 {y + 6} L96 {y + 6 + h} C74 {y + 12 + h} 60 {y + 18 + h} 52 {y + 8 + h} C40 {y - 6 + h} 22 {y - 10 + h} 0 {y + h} Z", c)
    fl = "".join(band(16 + i * 21, 18, c) for i, c in enumerate(cols)) + band(101, 60, "#7c7f84") + "".join(path(f"M{a} {b} l14 -4 l3 15 l-14 4 Z", "#ffffff") for a, b in ((20, 106), (50, 116), (80, 108), (6, 126), (36, 124), (66, 128)))
    panel(k, "#ffffff", fl, rect(20, 0, 84, 150, k.lin([(0, "#ffffff", 0), (.9, "#ffffff", 1), (1, "#ffffff", 1)], x2=1, y2=0)))
    finish(k, x0=78, low=True)
    k.over(path("M102 116.6 L202 116.6 L194 138 L94 138 Z", INK), "".join(path(f"M{103 + i * 5.6} 119.4 l4.2 0 l-6 15.8 l-4.2 0 Z", c) for i, c in enumerate(("#f3c22c", "#f0862c", "#d8302c", "#1f78c4"))), v.word("NASCAR", 125, 120.4, 66, 13.4, "#ffffff", s=3.2, foot=False, skew=20))


# ------------------------------------------------------- fraternal and Greek

def greek(k, body, x, y, w, size, fill, edge=None):
    k.add(lab(x, y, body, size, fill, w, SERIF, "700", stroke=edge, sw=1.4) if edge else "", lab(x, y, body, size, fill, w, SERIF, "700"))


@ga("Alpha Kappa Alpha")
def aka(k):
    gr = "#0f9a56"
    panel(k, k.lin([(0, "#f48c9c"), (.42, "#ee9ca4"), (.75, "#b4a48c"), (1, "#1fa868")]))
    out = ((42.6, 39), (48, 45), (54, 51), (55.6, 58.4), (57, 66), (64, 65), (71, 65.6), (68, 72), (63.6, 78), (61, 84), (54, 88), (47, 88.4), (42.6, 93), (38, 88.4), (31, 88), (24, 84), (21.6, 78), (17, 72), (14, 65.6), (21, 65), (28, 66), (29.6, 58.4), (31, 51), (37, 45))
    leaf = path("M42.6 41 C47 47 52 53 53 58 C53.6 63 54 68 58 68 C62 67 66 66 69 66 C65 72 61 78 59 83 C54 86 47 86 42.6 86 C38 86 31 86 26 83 C24 78 20 72 16 66 C19 66 23 67 27 68 C31 68 31.6 63 32 58 C33 53 38 47 42.6 41 Z", gr, stroke="#f9d8dc", sw=1.2)
    k.add(leaf, "".join(circle(x, y, 3.4, "#fbfaf6", stroke="#7ac49a", sw=.6) for x, y in out), path("M42.6 86 L42.6 97", "none", stroke="#fbfaf6", sw=1.4))
    k.add(*[lab(x, y, c, 13, "#ffffff", None, SERIF, "700", rotate=r) for c, x, y, r in (("K", 42.6, 62, None), ("A", 30.6, 80, -14), ("A", 54.6, 80, 14))], path("M42.6 82 L42.6 66 M36.6 70 C38 66 41 66 42.6 69 C44 66 47 66 48.6 70", "none", stroke="#ffffff", sw=1.8), lab(41.6, 114, "1908", 13, "#ffffff", 26, CONDENSED, "700"))
    finish(k)
    tag(k, "ALPHA KAPPA ALPHA", 131.4, 16, "#2a1f1c", 120, CONDENSED, "700")


@ga("Delta Sigma Theta")
def dst(k):
    red = "#d0202c"
    panel(k)
    w = "#ffffff"
    k.add(laurel(42.6, 70, 25.6, w, red, 128, 214, 10, .9), laurel(42.6, 70, 25.6, w, red, 52, -34, 10, .9))
    lady = path("M32 47 C33 41 37 39 38 36 C36 32 39 29 43 29 C47 29 49 32 48 35 C49 37 48 39 46 39.6 C49 41 52 43 53 47 Z", w, stroke=red, sw=.9) + path("M38 34 C36 38 37 42 34 45 M40 30 C44 31 46 33 46 36 M37 45 C40 42 45 42 49 45", "none", stroke=red, sw=.7)
    k.add(lady, g(coat(red, w, "", "", 20, 27), 42.6, 70, 1.08), g(coat(red, red, path("M-19 -17 C-10 -14 -4 -15 0 -20 C4 -15 10 -14 19 -17 L15 -2 L0 6 L-15 -2 Z", "none", stroke=w, sw=.9), "", 19, 26), 42.6, 70), g(torch(26, w, red, w, red), 42.6, 82, .9), path("M28 62 L36 58 M31 66 L36 63 M57 62 L49 58 M54 66 L49 63", "none", stroke=w, sw=1),
          lab(30.6, 86, "Δ", 12, w, None, SERIF, "700", stroke=red, sw=.4), lab(42.6, 91, "Σ", 12, w, None, SERIF, "700", stroke=red, sw=.4), lab(54.6, 86, "Θ", 12, w, None, SERIF, "700", stroke=red, sw=.4))
    k.add(path("M13 87 L20 84 C26 96 34 100 42.6 100 C51 100 59 96 65 84 L72 87 C66 102 56 110 42.6 110 C29 110 19 102 13 87 Z", red, stroke=w, sw=.8), arc_text("ΔΕΛΤΑ ΣΙΓΜΑ ΘΕΤΑ", 27.4, 180, 6.2, w, span=126, family=SANS, weight="800", inside=True, cx=42.6, cy=74.8))
    finish(k)
    tag(k, "Delta Sigma Theta Sorority, Inc.", 125.6, 12.4, red, 149, HUMAN, "400")


@ga("Alpha Phi Alpha")
def apa(k):
    gold, dk = "#c08a24", "#5a3c08"
    faces = "".join(g(path("M-9 -4 C-9 -16 9 -16 9 -4 C9 6 5 13 0 14 C-5 13 -9 6 -9 -4 Z M-20 34 C-18 20 -8 16 0 16 C8 16 18 20 20 34 Z", "#b99480"), x, 24, 1.1) for x in (98, 128, 158, 188, 218, 248, 276))
    panel(k, k.lin([(0, "#ffffff"), (.45, "#ffffff"), (.8, "#dccf98"), (1, "#c4ad5c")]), rect(76, 6, 218, 44, "#f3e6e0", opacity=.7), ghost(faces, .5), rect(60, 30, 234, 40, k.lin([(0, "#ffffff", 0), (.6, "#ffffff", 1)])))
    mantle = "".join(g(path("M0 0 C-6 -4 -6 -10 0 -12 C6 -10 6 -4 0 0 Z", gold, stroke=dk, sw=.7), x, y, s, rotate=r) for x, y, s, r in ((26, 62, .8, -40), (25, 70, .8, -70), (26, 79, .8, -100), (28, 87, .7, -120), (59, 62, .8, 40), (60, 70, .8, 70), (59, 79, .8, 100), (57, 87, .7, 120), (31, 55, .8, -20), (54, 55, .8, 20)))
    q = clip(k, "coat", "M29 61 C35 63 39 62 42.6 59 C46 62 50 63 56.4 61 L56.4 78 C56.4 88 49 92 42.6 95 C36 92 29 88 29 78 Z")
    k.add(mantle, path("M36 41 L49 52 M49 41 L36 52", "none", stroke="#b8b8bc", sw=1.6, cap="round"), circle(36, 40.4, 2.4, "#d8302c", stroke=INK, sw=.5), circle(49, 40.4, 2.4, "#d8302c", stroke=INK, sw=.5), g(helm("#4a4a50", "#18181c"), 42.6, 60, .86),
          q(rect(28, 58, 15, 18, INK), rect(42.6, 58, 15, 18, INK), rect(28, 75, 15, 22, gold), rect(42.6, 75, 15, 22, INK), rect(28, 72, 30, 4.6, gold), "".join(rect(28 + i * 4.6, 70, 2.4, 2.6, gold) for i in range(7))), path("M29 61 C35 63 39 62 42.6 59 C46 62 50 63 56.4 61 L56.4 78 C56.4 88 49 92 42.6 95 C36 92 29 88 29 78 Z", "none", stroke=dk, sw=1),
          "".join(path(f"M{x} {y} c-1.6 -3 .4 -6 2.4 -5.6 c1.6 .6 1.4 3 .6 5.6 Z", "#f4f0e4") for x, y in ((34, 69), (49, 69), (42, 87))), scroll(42.6, 96, 27, 5, "ALPHA PHI ALPHA", gold, dk, INK, 3, .3))
    greek(k, "ΑΦΑ", 43.4, 112.6, 62, 14.6, gold, dk)
    finish(k)
    tag(k, "Alpha Phi Alpha Fraternity, Inc.", 131.6, 13, INK, 150, "'Trajan Pro','Palatino Linotype',Palatino,serif", "700")


@ga("Kappa Alpha Psi")
def kappa(k):
    red, gold = "#cc2027", "#e8c23a"
    def arms(s, o=1):
        body = coat("#ffffff", INK, "", "", 19, 27)
        q = path("M-17 -4 L0 -4 L0 25 C-8 21 -17 14 -17 3 Z", red) + path("M17 -4 L0 -4 L0 25 C8 21 17 14 17 3 Z", gold) + path("M-5.6 -4 L5.6 -4 L5.6 21 L0 24 L-5.6 21 Z", "#ffffff", stroke=INK, sw=.6) + ellipse(0, -12, 7, 2.6, "#ffffff", stroke=INK, sw=.7)
        q += rect(-2.8, 1, 5.6, 13, "#ffffff", stroke=INK, sw=.7) + path("M-1.4 4 L1.4 4 M-1.4 7 L1.4 7 M-1.4 10 L1.4 10", "none", stroke=INK, sw=.6) + path("M-15 5 C-12 3 -9 5 -7 4 L-7 8 C-10 9 -12 8 -15 8 Z", "#ffffff", stroke=INK, sw=.5) + path("M8 12 L15 2 M8 3 L13 10", "none", stroke=INK, sw=1.2) + star(-12, -12, 1.7, gold, stroke=INK, sw=.3) + star(12, -12, 1.7, gold, stroke=INK, sw=.3)
        return g(g(helm(gold, INK), 0, -17, .9) + body + q + scroll(0, 26, 40, 6, "FIDELITY", "#ffffff", INK, INK, 3.6, .5), s=s)
    ghosts = "".join(g(arms(.8), x, y) for x, y in ((92, 22), (148, 22), (204, 22), (262, 22), (120, 66), (178, 66), (234, 66), (286, 66), (92, 110), (148, 110), (204, 110), (262, 110)))
    panel(k, "#ffffff", ghost(ghosts, .13), rect(PX0, 0, 62.4, 150, red))
    k.add(arc_text("ACHIEVEMENT", 72, 0, 11.4, "#ffffff", span=42, family=CONDENSED, weight="900", cx=37.4, cy=109), g(arms(.94), 37.6, 77), arc_text("1911", 60, 180, 13.6, "#ffffff", span=32, family=GEO, weight="900", inside=True, cx=37.4, cy=55))
    finish(k)
    tag(k, "Kappa Alpha Psi", 133.6, 19, "#c8242c", 146, "'Trajan Pro','Palatino Linotype',Palatino,serif", "500")


@ga("Omega Psi Phi")
def omega(k):
    gold = "#e0b030"
    panel(k, k.lin([(0, "#7a3f88"), (.38, "#743d80"), (.66, "#9a6c50"), (.8, "#b0922e"), (1, "#b4962c")]), lab(158, 104, "Ω", 96, "#a86a5c", None, SERIF, "400", opacity=.45))
    cx, cy = 46.6, 75.6
    k.add(path(f"M{cx - 20} {cy - 24} L{cx + 20} {cy + 24} M{cx + 20} {cy - 24} L{cx - 20} {cy + 24}", "none", stroke="#c9c9cf", sw=1.5, cap="round"), path(f"M{cx - 18.6} {cy + 18} l5 5 M{cx + 18.6} {cy + 18} l-5 5", "none", stroke=gold, sw=1.6), laurel(cx, cy, 17, "#2f6a3c", "#173a20", 96, 262, 15, .86), laurel(cx, cy, 17, "#2f6a3c", "#173a20", 84, -82, 15, .86),
          "".join(circle(*[float(q) for q in pt(cx, cy, 11.4, a).split()], 1.5, gold) for a in range(0, 360, 24)), circle(cx, cy, 10.8, gold, stroke="#6a4a10", sw=.6), g(coat("#5a2470", "#f0d070", "", "", 6.4, 8), cx, cy + .6), lab(cx, cy + 2, "ΩΨΦ", 4.2, "#f0d070", 9, SERIF, "700"), g(helm("#c9c9cf", "#3a3a44"), cx, cy - 12, .5),
          arc_text("OMEGA PSI PHI", 26, 0, 6.6, gold, span=106, family=HUMAN, cx=cx, cy=cy), arc_text("FRATERNITY, INC", 26, 180, 5.6, gold, span=92, family=HUMAN, inside=True, cx=cx, cy=cy))
    finish(k, x0=82, x1=279, mark="#3a2a10")
    tag(k, "“Friendship is Essential to the Soul”", 128.6, 11, "#221608", 164, SERIF)


@ga("Phi Beta Sigma")
def pbs(k):
    b = "#26358c"
    panel(k, "#ffffff", rect(PX0, 90, 288, 54, k.lin([(0, "#ffffff"), (.45, "#a9acd4"), (.8, b), (1, b)])), rect(PX0, 0, 55.4, 150, b))
    cx, cy = 34, 70.4
    k.add("".join(lab(cx, y, t, 6.8, "#ffffff", w, SANS, "800") for y, t, w in ((29.6, "CULTURE FOR", 45), (37.6, "SERVICE", 28), (108, "SERVICE FOR", 43.6), (116, "HUMANITY", 34))), circle(cx, cy, 24.6, "#ffffff"), circle(cx, cy, 23.6, b), circle(cx, cy, 17.8, "#ffffff"), circle(cx, cy, 16.6, "none", stroke=b, sw=.5),
          arc_text("PHI BETA SIGMA FRATERNITY, INC.", 19.2, 0, 3.6, "#ffffff", span=208, family=SANS, cx=cx, cy=cy), arc_text("BROTHERHOOD · SCHOLARSHIP · SERVICE", 19.2, 180, 2.9, "#ffffff", span=140, family=SANS, inside=True, cx=cx, cy=cy),
          path("".join(f"M{pt(cx, 63, 5, a)} L{pt(cx, 63, 11, a)} " for a in range(200, 345, 14)), "none", stroke=b, sw=.5), g(coat("#ffffff", b, path("M-11 -4 L9 10 L11 6 L-9 -8 Z", b) + lab(0, 3.4, "ΦΒΣ", 6, "#ffffff", 14, SERIF, "700", rotate=35), "", 12, 14), cx, 72, .8), scroll(cx, 84, 15, 3, "", "#ffffff", b, b, 2, .3))
    finish(k, x0=80, mark=None)
    decal(k, "#2a2a4a")
    tag(k, "PHI BETA SIGMA", 134.4, 15, "#ffffff", 123, HEAVY, "800")


@ga("Freemason")
def freemason(k):
    ghosts = "".join(g(path("M0 -34 L-22 32 M0 -34 L22 32 M-30 -6 L0 24 L30 -6 M-26 -10 L0 16 L26 -10", "none", stroke="#9aa0b8", sw=2.4), 24 + i * 27 + (j % 2) * 13, 22 + j * 30, .36) for i in range(11) for j in range(4))
    panel(k, k.lin([(0, "#f9e22c"), (.3, "#fdf6c4"), (.42, "#ffffff")]), ghost(ghosts, .3), bottom(k, "#24308c", 115))
    k.add(g(compass(), 43, 69.6, 1.02))
    pl = "M80 119.4 L218 119.4 C218.6 121.4 220 122.6 222.4 123 L222.4 134 C220 134.6 218.6 136 218 138 L80 138 C79.4 136 78 134.6 75.6 134 L75.6 123 C78 122.6 79.4 121.4 80 119.4 Z"
    k.over(path(pl, k.lin([(0, "#8a8e94"), (.3, "#f4f5f6"), (.6, "#c4c8cc"), (1, "#84888e")], x2=1, y2=.4), stroke="#3a3e48", sw=1), circle(82, 128.8, 1.3, "#4a4e56"), circle(216, 128.8, 1.3, "#4a4e56"))
    finish(k, mark="#0f1650", x0=78)
    tag(k, "FREEMASON", 133.6, 13.4, INK, 114, SERIF, "700", 149)


@ga("Prince Hall Grand Lodge")
def prince_hall(k):
    panel(k, "#d9dadc")
    k.add(state("#ffffff", 16, 47, 53, 57, stroke=INK, sw=1.8), g(compass("#c9a03c", "#24306e", False), 21.6, 58.6, .36) + lab(21.6, 60.6, "G", 6, "#24306e", None, SERIF, "700"))
    man = path("M31 85 C31 80 35 78 38 77 L38 73 C34 70 33 66 34 62 C35 57 40 55 45 56 C50 57 52 61 51 65 L52.4 68.6 L50.6 69.6 C50.6 73 49 75 46 74.6 L46 77 C50 78 52 81 52 85 Z", "#e8e4dc", stroke=INK, sw=.8) + path("M33 70 C29 68 29 62 32 59 C35 53 42 51.6 47 53.6 C51 55 52 58 51 60 C47 58 43 59 41 62 C41 66 39 70 37 73 Z", INK) + path("M31 85 L37 78 L42 84 L46 78 L52 85 Z", INK) + path("M45 63.6 L48.6 63 M46 71.6 L49.6 71 M50 65 L51 69", "none", stroke=INK, sw=.8) + circle(47, 65, .6, INK)
    es = "".join(g(poly([(0, 0), (-3.2, -4.4), (0, -13), (3.2, -4.4)], c, stroke=INK, sw=.6), 62.6, 74, rotate=180 + i * 72) for i, c in enumerate(("#ffffff", "#2f9a4c", "#d8302c", "#2f5ab0", "#f0c62c")))
    k.add(man, es, circle(62.6, 74, 3, "#ffffff", stroke=INK, sw=.6), "".join(lab(43.4, y, t, 3.7, INK, w, SANS, "700") for y, t, w in ((90.4, "F&AM", 9), (94.4, "MWPHGL of Georgia", 32), (98.2, "June 24, 1870", 21))))
    finish(k, x0=79)
    k.over(lab(151.8, 133.4, "PRINCE HALL", 12.6, "#9a9a9c", 116, SANS, "500"))
    tag(k, "PRINCE HALL", 132.8, 12.6, "#24242a", 116, SANS, "500", 151.2)


@ga("Sigma Gamma Rho")
def sgr(k):
    b, gold = "#0b4ea2", "#d8b04a"
    r = random.Random(5)
    def rose(x, y, s):
        ring = lambda n, d, a, b, cols, o: "".join(g(path(f"M{-a} {-d + b} C{-a * 1.1} {-d - b} {a * 1.1} {-d - b} {a} {-d + b} C{a * .5} {-d + b * .2} {-a * .5} {-d + b * .2} {-a} {-d + b} Z", cols[i % len(cols)], stroke="#cda64e", sw=.5),
                                                          rotate=o + i * 360 / n) for i in range(n))
        out = circle(0, 0, 21, "#e6cb80") + ring(6, 16, 13, 9, ("#f5e6b4", "#eed894"), 0) + circle(0, 0, 14, "#e2c272") + ring(5, 10, 9, 6.6, ("#f3e0a2", "#ead088"), 30) + circle(0, 0, 7.6, "#d9b45c") + ring(3, 4.4, 5.6, 4.4, ("#f0da98", "#e6ca7c"), 10)
        return g(out + ellipse(0, 0, 1.8, 1.2, "#b98e34"), x, y, s, rotate=r.uniform(0, 70))
    roses = "".join(rose(*q) for q in ((90, 26, 1.1), (142, 18, 1), (196, 28, 1.2), (250, 16, 1), (288, 44, 1), (112, 68, 1.3), (170, 66, 1.1), (226, 70, 1.3), (276, 92, 1.2), (82, 110, 1), (140, 116, 1.3), (196, 112, 1.1), (246, 126, 1.2), (100, 146, 1), (290, 136, 1)))
    panel(k, "#f0dca4", roses, rect(60, 0, 240, 150, "#fdf4d8", opacity=.28), rect(PX0, 0, 56, 150, b))
    w = "#ffffff"
    sh = coat(w, INK, "", "", 18, 27) + path("M-16 -11.8 L16 -11.8", "none", stroke=INK, sw=.5) + lab(0, -13, "FOUNDED", 4, INK, 19, SANS, "800") + path("M-10 -10 L-3 -5 M-3 -10 L-10 -5", "none", stroke="#6a6a70", sw=1.4) + "".join(star(x, y, 1.6, "#d8302c") for x, y in ((5, -9), (10, -9), (7.6, -6)))
    sh += path("M-9 7 L-9 -3 C-6 -4 -2 -4 0 -2 C2 -4 6 -4 9 -3 L9 7 C6 6 2 6 0 8 C-2 6 -6 6 -9 7 Z", gold, stroke=INK, sw=.7) + lab(0, 4.6, "Γ", 10, b, None, SERIF, "700") + lab(-14, 4.6, "Σ", 10, b, None, SERIF, "700") + lab(14.4, 4.6, "Ρ", 10, b, None, SERIF, "700") + path("M-8 13 C-4 9 4 9 8 13 L5 18 L-5 18 Z", "#ffffff", stroke=INK, sw=.7) + path("M-8 13 L8 13 M0 10 L0 18", "none", stroke=INK, sw=.5) + lab(0, 23, "1922", 4.4, INK, 9, SANS, "800")
    k.add(path("M18 50 L52 96 M52 50 L18 96", "none", stroke=w, sw=2.6, cap="round"), path("M18 50 L52 96 M52 50 L18 96", "none", stroke=INK, sw=.7), g(torch(14, w, INK, "#d8302c"), 34.8, 52), g(sh, 34.8, 70.6), lab(34.6, 108, "GREATER SERVICE", 5, "#e8ecf4", 45, SERIF, "400"), lab(34.6, 114, "GREATER PROGRESS", 5, "#e8ecf4", 49, SERIF, "400"))
    finish(k, x0=80)
    tag(k, "SIGMA GAMMA RHO SORORITY, INC.", 129, 9, b, 157, TRAJAN, "500", 149.6)


@ga("Zeta Phi Beta")
def zpb(k):
    b, w = "#0a5ea8", "#ffffff"
    panel(k, k.lin([(0, "#2a56a4"), (.52, "#eeeef0"), (1, "#2a56a4")]), rect(PX0, 0, 56, 150, b))
    d = "M-22 -18 C-14 -12 -8 -13 0 -20 C8 -13 14 -12 22 -18 C24 0 20 20 0 31 C-20 20 -24 0 -22 -18 Z"
    sh = path("".join(f"M{pt(0, -16, 6, a)} L{pt(0, -16, 15, a)} " for a in range(190, 356, 11)), "none", stroke=w, sw=.8) + path("M-9 -20 C-6 -25 -3 -22 0 -21 C3 -22 6 -25 9 -20 C5 -20 3 -18 0 -16 C-3 -18 -5 -20 -9 -20 Z", w)
    sh += path(d, b, stroke=w, sw=1.6) + g(path(d, "none", stroke=w, sw=.7), 0, .4, .9) + path("M-10 -13 L-10 19 M10 -13 L10 19", "none", stroke=w, sw=.9) + "".join(star(x, y, 2, w) for x, y in ((-5, -10), (5, -10), (0, -6), (-15, -8), (15, -8), (-15, -1), (15, -1)))
    sh += lab(0, 9, "ΖΦΒ", 10, w, 17, SERIF, "700") + "".join(g(torch(14, w, b, w, b), x, 16, .7) for x in (-15, 15)) + path("M-7 13 C-4 11.6 -2 12 0 13.4 C2 12 4 11.6 7 13 L7 19 C4 17.6 2 18 0 19.4 C-2 18 -4 17.6 -7 19 Z", b, stroke=w, sw=.8) + lab(-3.4, 17.4, "19", 3.8, w, None, SERIF, "700") + lab(3.4, 17.4, "20", 3.8, w, None, SERIF, "700")
    k.add(g(sh, 34, 73, .98), "".join(lab(34, y, t, 6.4, w, ww, TRAJAN, "500") for y, t, ww in ((25.4, "SCHOLARSHIP", 42), (35.4, "SERVICE", 24), (111, "SISTERHOOD", 39), (121, "FINER", 16), (128, "WOMANHOOD", 45.6))))
    finish(k, outline=w, x0=80)
    tag(k, "ZETA PHI BETA SORORITY, INCORPORATED", 129.6, 7.8, w, 157, TRAJAN, "500", 149.6)
