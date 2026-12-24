"""New York's picture plates: wildlife and open space, I Love NY fishing, hunting
and parks, the ten region plates and the twelve zodiac plates."""

import math

import clubs
import dies
import flora
import motifs
import ok_parks
from clubs import both, pol
from insignia import arc_text
from kit import OLDSERIF, circle, ellipse, g, line, path, rect, star
from lettering import lab
from ny import HEAD, INK, WHITE, WIDE, at, clip, frame, num, ny, tag
from ny_orgs import loveny
from ny_sports import bare

FACE = "M0 0H300V150H0Z"


def fit(art, box, x, y, w, rotate=None, flip=False):
    """Place a drawing whose own box is (left, top, width) with its top left at x, y."""
    s = w / box[2]
    return g(g(art, round((box[0] + box[2] if flip else -box[0]) * s, 2), round(-box[1] * s, 2), round(-s if flip else s, 4), sy=round(s, 4)), x, y, rotate=rotate)


def sky(k, stops, y1=1):
    return rect(0, 0, 300, 150, k.lin(stops, 0, 0, 0, y1))


def tuft(x, y, c, n=7, h=12, seed=0):
    return "".join(path(f"M{x + i * 2.2:.1f} {y}Q{x + i * 2.2 + (i - n / 2) * .5:.1f} {y - h * .6:.1f} {x + i * 2.2 + (i - n / 2) * 1.4:.1f} {y - h * (.7 + ((i * 7 + seed) % 5) * .1):.1f}", "none", stroke=c, sw=.9, cap="round") for i in range(n))


def trees(y, c, n=26, h=12, x0=0, x1=300, seed=3, opacity=None):
    """A soft treeline along y."""
    pts = f"M{x0} 150V{y}"
    step = (x1 - x0) / n
    for i in range(n):
        t = h * (.55 + ((i * 37 + seed * 11) % 10) / 20)
        pts += f"Q{x0 + (i + .5) * step:.1f} {y - 2 * t:.1f} {x0 + (i + 1) * step:.1f} {y}"
    return path(pts + "V150Z", c, opacity=opacity)


def spray(x, y, s=1.0):
    """Water thrown up round a leaping fish."""
    drops = "".join(circle(a, b, r, WHITE, .95) for a, b, r in ((-30, -14, 1.6), (-24, -24, 1.2), (-18, -8, 1.8), (22, -16, 1.6), (28, -8, 1.3), (17, -26, 1.1), (-34, -4, 1.2), (32, -20, 1), (-12, -20, 1)))
    d = "M-36 8C-34 0 -30 -6 -32 -14C-26 -8 -24 -2 -20 -2C-20 -10 -16 -14 -16 -20C-10 -12 -10 -2 -6 0C-2 -4 2 -4 6 0C10 -4 12 -14 18 -18C17 -10 18 -4 21 -2C25 -4 28 -8 32 -12C31 -4 34 2 38 8C24 13 -22 13 -36 8Z"
    return g(path(d, WHITE, stroke="#7ab8d8", sw=1.1) + path("M-28 6C-14 1 12 1 30 6M-22 9C-8 6 10 6 24 9", "none", stroke="#9accdf", sw=1.2) + drops, x, y, s)


# ------------------------------------------------------------------ open space and wildlife

def bluebird():
    """An eastern bluebird flying up to the right, 84 wide, centred."""
    b, d, lt = "#2f5fb8", "#17305f", "#5a8ad8"
    out = path("M-14 14C-24 20 -34 24 -42 32L-30 31L-34 37C-24 34 -12 28 -4 20Z", b, stroke=d, sw=1) + path("M-36 32L-10 18M-31 34L-8 20", "none", stroke=d, sw=.8)
    out += path("M4 6C10 14 14 24 12 38C2 34 -8 24 -12 12Z", b, stroke=d, sw=1) + path("M4 12C8 20 10 28 10 36M-1 13C2 20 5 28 7 34M-6 13C-4 19 0 26 4 31", "none", stroke=d, sw=.8)
    out += path("M-18 16C-10 6 4 -2 16 -5C24 -8 33 -6 35 0C35 5 31 8 26 9C16 14 0 21 -18 16Z", b, stroke=d, sw=1) + path("M-10 17C2 10 14 6 26 3C31 4 31 7 26 9C16 14 2 20 -10 17Z", "#d8783a") + path("M-14 17C-6 17 0 16 6 14L2 18C-4 19 -10 19 -14 17Z", WHITE)
    out += path("M-2 6C-14 0 -24 -14 -28 -34C-22 -32 -14 -30 -8 -24C2 -18 10 -10 12 -2Z", b, stroke=d, sw=1) + path("M4 2C-6 -8 -16 -18 -24 -30M0 5C-10 -4 -18 -14 -25 -24M8 -3C0 -12 -8 -20 -16 -27", "none", stroke=d, sw=.9) + path("M6 -2C0 -8 -6 -14 -12 -18", "none", stroke=lt, sw=1.6)
    return out + path("M34 -1L41 2L34 4Z", "#2a2a30") + circle(29.6, -.6, 1.5, INK) + circle(29.2, -1, .45, WHITE)


def blossom(x, y, s=1.0):
    return g("".join(g(path("M0 0C-6 -4 -6 -12 0 -12C6 -12 6 -4 0 0Z", "#fdf4f6", stroke="#e0b8c4", sw=.6), rotate=a) for a in range(0, 360, 72)) + circle(0, 0, 2.4, "#e8c84a"), x, y, s)


@ny("NY Bluebird")
def ny_bluebird(k):
    br = path("M0 96C8 110 14 120 10 142H26C28 124 40 120 62 124L60 119C44 116 32 112 28 102C20 96 24 80 40 70L36 66C22 72 12 84 0 78Z", "#7a5a40", stroke="#4a3424", sw=.8) + path("M4 100C12 112 18 124 16 142M24 104C32 114 44 116 58 121", "none", stroke="#a88460", sw=1.2)
    lf = "".join(clubs.leaf(x, y, 7, 13, r, "#6a9a4a", "#3f6a2a") for x, y, r in ((24, 50, 60), (52, 44, 100), (6, 74, 20), (64, 128, 80), (72, 119, 120), (40, 132, 30), (6, 124, 150)))
    bl = "".join(blossom(x, y, s) for x, y, s in ((10, 52, .9), (26, 62, .8), (40, 50, .85), (60, 50, .8), (74, 57, .7), (8, 88, .8), (48, 128, .8), (62, 118, .7), (22, 134, .8)))
    frame(k, k.lin([(0, "#a9cdf0"), (.55, "#e4eef4"), (.8, "#faf4dc"), (1, "#f4e6b8")]), br + lf + bl + g(bluebird(), 52, 86, .98))
    num(k, k.number(3) + "CAC")
    tag(k, "Conserve Open Space", 151, 15.4, "#1f7a5a", HEAD, "700", y=134, x=153)


GROUSE = motifs.quail_wings("#8a5a30", "#a8703c", "#3a2010", "#b89a78").replace("#f4efe2", "#a87844").replace("#5a5d64", "#4a3420")


@ny("Conserve Habitat")
def conserve_habitat(k):
    fl = "".join(path(f"M{x} 142C{x + 2} {130 - i % 3 * 4} {x - 2} {118 - i % 4 * 5} {x + 3} {104 - i % 3 * 9}", "none", stroke="#6a8a3a", sw=1.2) + "".join(circle(x + 2 + math.sin(j * 2) * 4, 104 - i % 3 * 9 + j * 4, 2, c) for j in range(4)) for i, (x, c) in enumerate(((10, "#f0d03a"), (20, "#e8508a"), (62, "#f0d03a"), (72, "#e8508a"), (34, "#e8508a"))))
    fl += "".join(clubs.leaf(x + dx, y + dy, 7, 14, a, c, "#8a1a3a", .6) for x, y, c in ((8, 134, "#d83a6a"), (24, 130, "#e86a94"), (42, 136, "#c82a5a"), (58, 132, "#f08a5a"), (74, 136, "#d83a6a"), (12, 118, "#e86a94")) for dx, dy, a in ((-5, 0, -50), (0, -5, 0), (5, 0, 50)))
    frame(k, k.lin([(0, "#b8a8d8"), (.45, "#e8dcec"), (.8, "#fdf6e0"), (1, "#f8ecc0")]), fl + fit(GROUSE, (0, 4, 77), 14, 46, 80))
    num(k, k.number(3) + "HAB", 107, 282)
    tag(k, "CONSERVE HABITAT", 146, 14, "#1f5a3a", WIDE, y=132.4)


PINK = ("#ea6a86", "#f8b8c2", "#8a1a34", "#d83a5c")


@ny("Empire State Flower")
def flower(k):
    frame(k)
    gr, dk = "#2f8a4a", "#14502a"
    lv = "".join(clubs.leaf(x, y, w, h, r, gr, dk, .8) + g(path(f"M0 {-h * .4}V{h * .4}", "none", stroke="#8ac49a", sw=.7), x, y, rotate=r) for x, y, w, h, r in ((-24, 2, 13, 24, -40), (-30, 18, 12, 22, -80), (12, 30, 13, 26, 100), (22, 18, 12, 22, 60), (-10, 34, 11, 22, -140), (16, -2, 10, 20, 40), (30, -10, 9, 16, 120), (-4, -20, 9, 16, -30)))
    stem = path("M4 6C8 -4 12 -14 18 -22M-2 4C-6 -8 -12 -20 -16 -30", "none", stroke=gr, sw=2)
    bud = path("M-22 -24C-24 -32 -20 -38 -16 -40C-10 -36 -10 -28 -14 -24Z", "#e8607e", stroke="#8a1a34", sw=.9) + path("M-22 -24C-20 -28 -16 -28 -14 -24L-17 -20Z", gr, stroke=dk, sw=.7)
    k.add(at(stem + lv + g(flora.rose(*PINK), -6, 13, .8) + g(flora.rose(*PINK), 21, -24, .46) + bud, 58, 83))
    num(k, k.number(3) + "NYF")
    tag(k, "Empire State Flower", 142, 21, "#2f9a6a", "'Snell Roundhand','Apple Chancery','Brush Script MT',cursive", "400", "italic", y=133)


@ny("Marine and Coastal District of New York Environmental")
def marine(k):
    frame(k)
    sc = rect(-39, -36, 78, 72, k.lin([(0, "#8fc4ea"), (.4, "#dcecf4"), (.42, "#3a86b8"), (1, "#2a6aa0")]))
    lh = path("M-29 -8L-27 -26H-22L-20 -8Z", "#f4f0e8", stroke=INK, sw=.7) + path("M-28.4 -14L-27.6 -20H-21.4L-20.6 -14Z", "#a83a2a") + rect(-27.6, -30, 6.2, 4, "#2a3a4a") + path("M-28 -30L-24.5 -34L-21 -30Z", "#a83a2a")
    house = rect(-38, -13, 9, 6, "#f0e6d0", stroke=INK, sw=.5) + path("M-39 -13L-33.5 -17L-28 -13Z", "#8a3a2a")
    cliff = path("M-39 -7C-28 -10 -14 -8 -6 -2C-14 4 -28 6 -39 6Z", "#6a8a4a") + path("M-39 0C-28 -3 -16 -2 -8 0C-16 5 -28 8 -39 8Z", "#a87a4a")
    waves = "".join(path(f"M{x} {y}q5 -4 10 0t10 0", "none", stroke="#a9d8ee", sw=1.2) for x, y in ((-38, 14), (-30, 22), (-36, 30), (-16, 32), (10, 30)))
    fish = fit(ok_parks.striper(), (5, 70, 191), -16, -37, 56, flip=False)
    k.add(at(clip(k, sc + house + lh + cliff + waves, "M-39 -36H39V36H-39Z") + fish, 57, 82))
    num(k, k.number(3) + "MCD")
    tag(k, "Marine & Coastal District", 148, 12.6, "#1f6ab0", "'Gill Sans','Trebuchet MS',sans-serif", "700", y=131)


# ------------------------------------------------------------------ I Love NY

def outdoors(design, body, w, scene, suffix, name=None, x0=104, x1=280, tagx=76):
    @ny(design)
    def paint(k):
        frame(k, WHITE, scene(k), band="#23285a" if name else "#022b5b")
        num(k, k.number(3) + suffix, x0, x1)
        loveny(k, body, w, 132, tagx)
    return paint


def _bass(k):
    cl = "".join(ellipse(x, y, a, b, WHITE, .85) for x, y, a, b in ((20, 66, 26, 9), (46, 60, 20, 10), (6, 78, 18, 8), (70, 70, 16, 7)))
    return sky(k, [(0, "#8ed4d8"), (.5, "#c9eaea"), (.8, "#dff2f0"), (1, "#a9d8dc")]) + cl + rect(0, 118, 300, 32, "#9fd4da") + "".join(path(f"M{x} {y}q8 -3 16 0", "none", stroke="#dff4f4", sw=1.2) for x, y in ((110, 128), (170, 136), (230, 126), (268, 138))) + striped_fish() + spray(40, 126, .8)


def striped_fish():
    """A striped bass leaping, head up to the right."""
    g1, d = "#dfe3da", "#3a4038"
    body = "M34 116C28 100 34 78 50 62C58 54 68 48 78 45C82 44 84 46 82 50L78 53L82 58C82 64 78 68 76 74C72 92 60 108 48 122C44 126 38 124 34 116Z"
    out = path("M36 114C28 118 18 118 12 122C20 124 24 128 26 136C32 134 40 128 46 122Z", "#6a7064", stroke=d, sw=1) + path("M36 84C28 80 26 74 28 66C36 68 42 70 46 66M62 100C70 102 74 106 74 112C66 112 58 110 54 112", "#7a8074", stroke=d, sw=1)
    out += path(body, g1, stroke=d, sw=1.4, join="round") + path("M34 112C30 98 36 80 50 64C58 56 68 50 78 47C70 54 62 60 56 70C46 84 40 98 38 116Z", "#6f7a68")
    out += "".join(path(f"M{40 + i * 3} {116 + i}C{44 + i * 3.6} {98 + i} {54 + i * 3.2} {78 + i * 1.6} {68 + i * 1.4} {62 + i * 2.4}", "none", stroke=d, sw=1.2) for i in range(5))
    return out + path("M68 58C64 64 66 70 72 74", "none", stroke=d, sw=1.2) + circle(73, 54, 2.2, "#f0d84a", stroke=INK, sw=.6) + circle(73, 54, 1, INK) + path("M82 50L74 51L80 57", "none", stroke=d, sw=1.2) + path("M60 82C66 84 68 90 66 94C60 92 56 88 56 86Z", "#8a9084", stroke=d, sw=.8)


def leaper(back, side, belly, fin, spots, stripe=None, spiny=False):
    """A game fish leaping, head up to the right, mouth open; same box as striped_fish."""
    d = "#2a2a1c"
    body = "M30 114C24 98 32 76 48 60C56 52 68 46 80 41L84 44L77 51L85 55C84 62 80 68 77 74C72 92 60 108 46 122C40 126 34 122 30 114Z"
    out = path("M33 112C24 112 14 114 8 120C16 122 22 126 22 136C30 134 38 128 44 122Z", fin, stroke=d, sw=1)
    out += path("M38 70L24 62L28 74L20 74L28 82L22 86L32 90Z" if spiny else "M40 72C32 66 28 62 28 56C38 56 46 58 50 60Z", fin, stroke=d, sw=1) + path("M62 98C70 100 76 106 76 112C68 112 58 110 54 112", fin, stroke=d, sw=1)
    out += path(body, side, stroke=d, sw=1.4, join="round") + path("M30 112C25 98 33 77 49 61C57 53 68 47 80 42C70 52 60 60 53 71C44 84 37 98 37 117C34 117 31 115 30 112Z", back) + path("M46 121C58 108 70 92 75 75C77 69 80 66 82 62C80 58 78 60 76 64C68 84 56 102 42 118Z", belly)
    if stripe:
        out += path("M36 112C40 96 50 78 66 62L72 66C58 80 46 98 40 117Z", stripe, opacity=.75)
    out += "".join(circle(x, y, 1, "#1f2414", .8) for x, y in ((40, 82), (46, 76), (44, 90), (36, 94), (52, 70), (38, 104), (50, 84), (58, 66), (46, 100), (34, 86), (56, 78), (62, 58)) * (1 if spots else 0))
    return out + path("M67 56C62 63 64 71 71 75", "none", stroke=d, sw=1.3) + circle(71, 52, 2.4, "#f0d84a", stroke=INK, sw=.6) + circle(71, 52, 1.1, INK) + path("M84 44L77 51L85 55L79 57L73 52Z", "#c8505a", stroke=d, sw=.8) + path("M60 80C67 82 70 88 68 93C61 91 56 87 55 84Z", fin, stroke=d, sw=.8)


def _trout(k):
    m = path("M0 78L30 60L52 70L84 52L112 68L150 56L200 76L300 66V110H0Z", "#c3d2de") + path("M84 52L96 60L88 62L80 58Z", WHITE)
    return sky(k, [(0, "#d8e2ee"), (.5, "#e6ecf2"), (1, "#cfdce4")]) + m + trees(94, "#9fb0a0", 30, 6) + rect(0, 96, 300, 54, "#b8ccd8") + "".join(path(f"M{x} {y}q10 -2 20 0", "none", stroke="#e4eef4", sw=1.4) for x, y in ((100, 108), (160, 118), (220, 106), (250, 124), (120, 130))) + trees(60, "#b9c8a8", 5, 26, 270, 306, 4, .7) + leaper("#5a7a4a", "#c9c07a", "#f0e8d0", "#6a7a4a", True, "#e8606a") + spray(34, 126, .84)


def _walleye(k):
    return sky(k, [(0, "#9fc8ea"), (.5, "#cfe4f2"), (1, "#a9cde0")]) + trees(100, "#7aa884", 22, 11) + rect(0, 102, 300, 48, "#9cc6de") + "".join(path(f"M{x} {y}q10 -2 20 0", "none", stroke="#dcecf6", sw=1.4) for x, y in ((100, 114), (150, 124), (220, 112), (260, 128))) + leaper("#5a4a1c", "#c49a3a", "#f0e2b0", "#a87a2c", False, spiny=True) + spray(34, 126, .9)


def _deer(k):
    return sky(k, [(0, "#b8d8ee"), (.42, "#dfe8e4"), (.6, "#f4e2c4"), (1, "#e8c894")]) + trees(100, "#e0c498", 30, 14, opacity=.8) + trees(118, "#c9a468", 40, 6, opacity=.8) + fit(ok_parks.buck(), (1920, 588, 405), 12, 43, 78) + "".join(tuft(x, 142, c, 9, h, x) for x, c, h in ((0, "#a8843c", 30), (12, "#c9a45a", 38), (26, "#8a6a2c", 26), (44, "#c9a45a", 24), (58, "#a8843c", 26), (70, "#8a6a2c", 20)))


def _duck(k):
    m = (ok_parks.mallard(), (406, 54, 218))
    return sky(k, [(0, "#f4dc9a"), (.4, "#f8c49a"), (.62, "#f0a898"), (.64, "#8a7a98"), (1, "#c0a0b0")]) + "".join(ellipse(x, y, a, 3, "#f08a6a", .5) for x, y, a in ((60, 56, 40), (180, 64, 50), (260, 54, 40), (120, 76, 40))) + trees(97, "#6a5a7a", 34, 5) + path("M100 110H180M200 122H280M20 124H70M130 134H210", "none", stroke="#f8d0b0", sw=1.6, opacity=.7) + fit(*m, 12, 46, 80, flip=True)


def _turkey(k):
    return sky(k, [(0, "#f8e8b8"), (.5, "#fbf4dc"), (1, "#f4ecc4")]) + trees(104, "#c9cf9a", 20, 8) + path("M0 112C60 102 120 122 180 114C230 108 270 112 300 108V150H0Z", "#9ac04a") + path("M0 124C60 116 140 132 300 120V150H0Z", "#6a9a34") + "".join(tuft(x, 142, "#4a7a24", 8, 16, x) for x in range(0, 100, 14)) + fit(motifs.strutter(), (-2, 1, 71), 6, 48, 80)


outdoors("I Love NY Fishing - Striped Bass", "NY FISHING", 128, _bass, "FSB", True)
outdoors("I Love NY Fishing - Trout", "NY FISHING", 128, _trout, "FTR")
outdoors("I Love NY Fishing - Walleye", "NY FISHING", 128, _walleye, "FWL", True)
outdoors("I Love NY Hunting - Deer", "NY HUNTING", 128, _deer, "HDR", True)
outdoors("I Love NY Hunting - Duck", "NY HUNTING", 128, _duck, "HDK", True)
outdoors("I Love NY Hunting - Turkey", "NY HUNTING", 128, _turkey, "HTK", True)


def _beach(k):
    return sky(k, [(0, "#a9c4e0"), (.4, "#dfe0e0"), (1, "#f4d8a0")]) + path("M170 74H300V112C270 116 230 116 196 112C190 100 180 86 170 74Z", "#7ab0d0") + path("M196 112C230 116 270 116 300 112V116C270 121 230 120 196 116Z", WHITE, .85) + path("M160 72C176 82 190 100 200 122L230 150H0V80C50 60 110 64 160 72Z", "#eac98a") + path("M196 114C240 122 270 120 300 116V150H214Z", "#f4d8a4") + "".join(tuft((i * 31) % 184, 82 + (i * 13) % 62, ("#d09a3a", "#e0b45a", "#b8842c")[i % 3], 6, 14, i) for i in range(46)) + path("M0 72C40 58 90 60 140 70", "none", stroke="#b8a05a", sw=4, opacity=.6)


def _bearmtn(k):
    br = "M176 118C214 112 246 100 262 84C276 96 290 100 300 100"
    out = sky(k, [(0, "#a9dcec"), (.5, "#cdeae4"), (1, "#9fd4c4")]) + path("M0 60C40 48 70 56 110 50C160 42 220 52 300 44V84C240 90 200 82 150 92C100 100 40 96 0 104Z", "#6ab89a") + path("M50 56C80 62 70 78 110 82C140 86 130 96 170 100C200 104 250 96 300 104V128C220 134 120 128 60 134C30 116 80 104 60 88C44 76 40 66 50 56Z", "#9fd8ee")
    out += path("M0 66C24 70 34 84 30 98C26 114 60 124 72 142H0Z", "#4aa884") + trees(136, "#7ac46a", 26, 8, 160, 300) + trees(116, "#5ab088", 8, 8, 0, 50)
    return out + path(br, "none", stroke=WHITE, sw=1.6) + path("M176 122L300 104", "none", stroke=WHITE, sw=2.4) + "".join(line(x, y0, x, y1, WHITE, .6) for x, y0, y1 in ((196, 115, 119), (208, 112, 117.4), (220, 109, 115.6), (232, 104, 113.8), (244, 98, 112), (254, 91, 110.6), (272, 92, 108), (282, 97, 106.6), (292, 99, 105))) + path("M258 124V82H266V124M258 90H266M258 98H266M258 106H266", "none", stroke=WHITE, sw=2)


def _niagara(k):
    f = k.lin([(0, "#ffffff"), (.6, "#d8eaf0"), (1, "#a9c8d0")])
    out = sky(k, [(0, "#cfe0d8"), (.3, "#e4ece4"), (1, "#8ab0a0")]) + trees(56, "#5a8a4a", 30, 5) + path("M0 62C30 58 60 62 90 58C140 52 200 60 300 54V70H0Z", "#6a9a5a")
    out += path("M0 74C30 68 60 74 90 72C104 74 112 80 116 92V124C90 118 60 116 30 122L0 124Z", f) + path("M120 58C160 52 230 56 300 60V118C260 110 220 112 190 116C160 118 140 110 124 96Z", f) + "".join(path(f"M{x} {62 + x % 5}C{x + 1} {80} {x - 1} {96} {x + 1} {112}", "none", stroke="#a9ccd4", sw=1.2, opacity=.8) for x in range(130, 300, 9)) + "".join(path(f"M{x} {76 + x % 4}V{116}", "none", stroke="#a9ccd4", sw=1.2, opacity=.8) for x in range(4, 112, 9))
    return out + path("M0 122C40 112 80 118 120 122C180 126 240 114 300 116V150H0Z", "#7aa89a") + "".join(ellipse(x, y, 22, 7, WHITE, .5) for x, y in ((40, 122), (100, 124), (170, 120), (230, 118), (280, 120))) + path("M0 104C14 100 30 110 40 124C48 132 60 136 66 142H0Z", "#5a8a3a") + trees(118, "#7aa84a", 6, 7, 0, 36)


outdoors("I Love NY Parks - Beach Scene", "NY PARKS", 129, _beach, "PBS", True, 62, 238)
outdoors("I Love NY Parks - Bridge Scene", "NY PARKS", 129, _bearmtn, "PBR", True, 62, 238)
outdoors("I Love NY Parks - Niagara Falls Scene", "NY PARKS", 129, _niagara, "PNF", False, 62, 238)


# ------------------------------------------------------------------ regions

def region(design, foot, w, scene, suffix, x=152):
    @ny(design)
    def paint(k):
        k.face = "#e8ecee"
        bare(k, clip(k, scene(k), FACE), INK, 151, 146, 31.4, 24)
        k.over(rect(1.4, 1.4, 297.2, 147.2, "none", rx=9, stroke=WHITE, sw=2.6))
        num(k, k.number(3).replace("666", "627") + suffix, fill=INK)
        k.over(lab(x, 132, foot, 12.4, INK, w, WIDE, "900"))
    return paint


def _capital(k):
    st, dk, rf = "#d8cfc8", "#8a7e78", "#b8584a"
    out = sky(k, [(0, "#bcd6ee"), (.5, "#e4eef6"), (1, "#c3d2dc")])
    out += rect(0, 64, 62, 38, "#eceae4", stroke="#a9aaa8", sw=.6) + "".join(rect(x, 68, 1.6, 32, "#a9a9a4") for x in range(2, 60, 4)) + path("M212 40C240 20 270 14 300 10V102H212Z", "#e6e4de", opacity=.8)
    out += rect(60, 62, 144, 40, st, stroke=dk, sw=.7) + "".join(path(f"M{x} 62L{x + w / 2} {62 - h}L{x + w} 62Z", rf, stroke=dk, sw=.6) for x, w, h in ((60, 16, 24), (84, 12, 14), (102, 22, 18), (128, 22, 20), (156, 14, 14), (188, 16, 24)))
    out += path("M112 62L118 46H140L146 62Z", rf, stroke=dk, sw=.6) + "".join(rect(x, y, 4, 6, "#6a6470", rx=1.6) for y in (66, 76) for x in range(64, 202, 8)) + "".join(path(f"M{x} 102V92C{x} 88 {x + 7} 88 {x + 7} 92V102Z", "#7a7078") for x in range(66, 200, 12))
    out += "".join(ellipse(x, 100, 9, 6, "#5a8a4a") for x in range(6, 300, 15)) + rect(0, 104, 300, 46, "#a9bccb") + g(rect(60, 0, 144, 22, st, opacity=.6) + path("M112 0L118 14H140L146 0Z", rf, opacity=.5), 0, 105) + rect(0, 103, 300, 2, "#d8d4cc")
    return out + "".join(path(f"M{x} {y}h{30}", "none", stroke="#dce6ee", sw=1, opacity=.8) for x, y in ((20, 116), (90, 122), (180, 114), (240, 126), (50, 136), (140, 138), (210, 140)))


def _central(k):
    au = "#d8a03a"
    out = rect(0, 0, 300, 150, k.lin([(0, "#b0a48c"), (.4, "#ccc4b0"), (1, "#a49a84")], 0, 0, 1, 1)) + "".join(rect(x, 0, w, 150, c, opacity=.7) for x, w, c in ((70, 26, "#a4967c"), (110, 20, "#dcd6c4"), (150, 34, "#8e846e"), (200, 14, "#e2dccc"), (232, 30, "#a89e88"), (276, 24, "#dcd6c6"))) + rect(84, 60, 216, 60, "#e6e0d2", opacity=.5)
    out += path("M0 48C40 48 80 52 104 60C110 62 112 66 110 70L104 128C66 116 30 114 0 116Z", "#2e2416", stroke=au, sw=3) + path("M0 54C40 54 78 58 102 65M0 111C30 109 66 111 100 121", "none", stroke="#f8e08a", sw=2).replace("<path", '<path stroke-dasharray="0.6 3.4" stroke-linecap="round"')
    out += lab(60, 72, "SYRACUSE", 14, "#f4d27a", 76, OLDSERIF, "700", rotate=4) + lab(48, 101, "LANDMARK", 28, "#f8dc8a", 108, OLDSERIF, "700", rotate=5)
    out += path("M0 116C30 114 66 116 104 128L98 150H0Z", "#5a4622") + "".join(circle(x, y, 1.6, "#f8e6a0", .95) for y in range(120, 150, 6) for x in range(4 + (y % 4) * 2, 98, 7))
    return out


def _finger(k):
    out = sky(k, [(0, "#a4b8d4"), (.4, "#dfe4ec"), (1, "#c9d2d8")]) + "".join(ellipse(x, y, a, 4, WHITE, .6) for x, y, a in ((60, 14, 50), (200, 24, 60), (270, 10, 40), (120, 36, 50)))
    out += path("M0 54C60 46 120 58 180 52C230 48 270 54 300 50V74H0Z", "#7a90b0") + path("M0 62C40 58 80 66 130 70C190 76 250 68 300 66V96H0Z", "#5a7ea8") + path("M0 72C40 70 70 78 110 84C160 90 230 92 300 82V104H0Z", "#6a7a5a")
    out += trees(92, "#b8683a", 34, 6, seed=5) + trees(100, "#c98a3a", 40, 5, seed=2) + path("M0 100C80 94 200 108 300 98V150H0Z", "#c08a4a")
    out += "".join(path(f"M{-60 + i * 24} 150L{40 + i * 14} 101", "none", stroke=("#a4662c", "#8a5a34", "#b8783a")[i % 3], sw=5 - i * .06, opacity=.8) for i in range(20)) + "".join(ellipse((i * 41) % 300, 106 + (i * 17) % 42, 4, 2, ("#d8a04a", "#8a7a3a", "#a85a2c")[i % 3], .8) for i in range(60))
    return out + "".join(rect(x, 122, 2.4, 28, "#5a4430") for x in (66, 88, 180))


def _longisland(k):
    out = sky(k, [(0, "#a9bccc"), (.45, "#e8dccc"), (.7, "#d8c4b0"), (1, "#b8a894")]) + path("M0 74H300V96H0Z", "#9fb0bc") + rect(80, 82, 220, 68, "#8aa0b0") + "".join(path(f"M{x} {y}q12 -3 24 0", "none", stroke="#c9d6dc", sw=1.4) for x, y in ((150, 110), (190, 122), (240, 112), (230, 136), (270, 126), (176, 140)))
    out += path("M112 88C160 78 230 80 300 72V88C250 96 190 98 150 104Z", "#8a7a54") + path("M150 104C190 98 250 96 300 88V94C250 102 200 104 162 110Z", "#c9ac84")
    out += path("M0 88C40 82 90 84 120 92C140 100 150 112 158 124C162 134 160 142 156 150H0Z", "#8a8a54") + path("M104 92C126 98 144 112 150 128C152 138 148 146 146 150H120C124 132 118 110 104 92Z", "#c49a6c") + "".join(tuft((i * 23) % 110, 104 + (i * 11) % 44, ("#6a6a3a", "#a89a5a")[i % 2], 6, 9, i) for i in range(26))
    w = "#f0ebe2"
    out += path("M24 92L28 34H42L46 92Z", w, stroke="#8a8478", sw=.7) + path("M26 72L27.4 50H42.8L44.4 72Z", "#9a4434") + rect(26, 30, 18, 3.6, "#4a4844") + rect(29.6, 20, 11, 10, "#b8c4cc", stroke="#3a3a3a", sw=.8) + path("M28 20C29 14 41 14 42 20Z", "#4a4844") + "".join(rect(34, y, 2.4, 4, "#4a4844") for y in (42, 60, 80))
    return out + path("M44 92V80L56 72L68 80V92Z", w, stroke="#8a8478", sw=.7) + path("M42 81L56 71L70 81L68 83L56 75L44 83Z", "#8a5a44") + rect(48, 83, 4, 5, "#4a4844") + rect(59, 83, 4, 5, "#4a4844") + path("M8 92V84L16 78L24 84V92Z", w, stroke="#8a8478", sw=.6) + path("M6 85L16 77L26 85Z", "#8a5a44")


def _midhudson(k):
    out = sky(k, [(0, "#8aa4c4"), (.35, "#d4c8c8"), (.6, "#e4d4b8"), (1, "#8a9a78")]) + "".join(ellipse(x, y, a, b, c, .7) for x, y, a, b, c in ((40, 16, 50, 7, "#e4e0e0"), (140, 24, 60, 6, "#c9c4cc"), (250, 14, 50, 8, "#dcd4d4"), (200, 40, 60, 5, "#f0dcc4"), (60, 38, 50, 5, "#f0dcc8")))
    out += path("M0 72C24 66 40 62 64 60C84 54 104 48 122 58C150 52 180 62 214 60C250 58 270 66 300 64V92H0Z", "#5a6f84") + path("M0 80C60 72 120 84 180 76C230 70 270 78 300 74V104H0Z", "#5f7a4c") + path("M0 80C40 76 80 82 120 82C90 88 40 90 0 92Z", "#c9b86a", opacity=.7)
    return out + path("M0 98C60 94 130 96 190 100C160 108 60 110 0 108Z", "#b8c8d4") + trees(108, "#3f5f34", 36, 8, seed=4) + trees(124, "#4a6f3a", 24, 10, seed=7) + trees(138, "#2f4a26", 18, 10, seed=2)


def _mohawk(k):
    wd, dk = "#8a7460", "#2a2018"
    out = rect(0, 0, 300, 150, k.lin([(0, "#a8a05a"), (.5, "#8a8a4a"), (1, "#7a8a44")])) + "".join(ellipse((i * 53) % 310, (i * 29) % 110, 13 + i % 7, 9 + i % 4, ("#c9a83a", "#7a8a3a", "#b8842c", "#5a6a2c", "#d8c05a")[i % 5], .6) for i in range(80)) + "".join(rect(x, 0, 3, 100, "#4a3a28", opacity=.6) for x in (126, 162, 206, 238, 276))
    out += path("M90 118C150 108 230 112 300 106V150H60Z", "#7a9a44") + path("M36 150L48 112H92L130 150Z", "#c4b49a")
    front = path("M8 60L62 34L112 58V118H94V88C92 66 34 66 30 90V122H8Z", wd, stroke=dk, sw=1) + "".join(line(x, 62 - (x - 8) * .42 if x < 62 else 36 + (x - 62) * .44, x, 118 if x < 30 or x > 94 else 72, dk, .6, .6) for x in range(12, 112, 5))
    out += path("M30 122V90C34 66 92 66 94 88V118L84 114V94C80 80 46 80 42 96V118Z", "#4a3a2c") + path("M42 118V96C46 80 80 80 84 94V114Z", "#1a1410") + path("M54 116V102C56 94 72 94 74 102V114Z", "#8a9a5a") + front
    return out + path("M0 60L62 26L122 56L118 62L62 36L4 66Z", "#5a4a3c", stroke=dk, sw=1) + path("M62 26L122 56L150 52L96 24Z", "#6a5a4a", stroke=dk, sw=.8) + path("M112 62V118L134 112V58Z", "#6f5c4a", stroke=dk, sw=.8)


def _nyc(k):
    out = sky(k, [(0, "#5a8ac0"), (.4, "#a4c4e4"), (.7, "#d4dcec"), (1, "#8a9ab4")]) + "".join(ellipse(x, y, a, 3, WHITE, .4) for x, y, a in ((180, 44, 60), (260, 30, 40), (100, 20, 40), (240, 62, 60)))
    sk = "".join(rect(x, y, w, 150 - y, c) for x, y, w, c in ((62, 92, 12, "#7a8aa8"), (72, 100, 16, "#6a7a98"), (88, 84, 10, "#8a9ab8"), (98, 96, 18, "#7a8aa8"), (116, 88, 8, "#94a4c0"), (124, 98, 20, "#8090ae"), (144, 92, 10, "#94a4c0"), (156, 100, 18, "#8a9ab8"), (174, 94, 12, "#9aaac4"), (188, 102, 20, "#8a9ab8"), (210, 96, 12, "#9aaac4"), (224, 104, 22, "#8a9ab8"), (248, 98, 12, "#9aaac4"), (262, 106, 38, "#8a9ab8"), (0, 84, 14, "#5a6a8a"), (12, 94, 14, "#6a7a98"), (24, 102, 16, "#4a5a7a")))
    win = "".join(rect(x, y, 1.6, 1.8, "#f8dc9a", opacity=.85) for i, (x, y) in enumerate((x, y) for x in range(2, 298, 5) for y in range(104, 148, 6)) if (i * 7) % 5 < 2)
    tower = path("M40 48L43 46H57L60 48L64 148H36Z", "#5a7aa8", stroke="#2a3f64", sw=.8) + path("M50 46L43 148H57Z", "#8ab0dc") + path("M50 46V10M47 46H53L51.4 38H48.6Z", "#3a4f74", stroke="#3a4f74", sw=1.4) + "".join(line(39, y, 61 + (y - 50) * .03, y, "#c9dcf0", .5, .6) for y in range(56, 146, 5))
    lib = g(path("M-5 30L-7 6C-8 0 -5 -4 -3 -5L-8 -18L-6 -19L0 -6C4 -6 6 -2 6 4L7 30Z", "#6ab09a", stroke="#2a5a4c", sw=.8) + circle(0, -9, 3, "#7ac0aa", stroke="#2a5a4c", sw=.6) + path("M-4 -11L-5 -14M-1.6 -12L-2 -16M1.6 -12L2 -16M4 -11L5.6 -14", "none", stroke="#2a5a4c", sw=.8) + path("M-9 -18H-5L-6 -22H-8Z", "#f0c040") + rect(-9, 30, 18, 16, "#b8a88a", stroke="#5a4a34", sw=.6), 34, 112, .84)
    return out + sk + win + tower + lib


def _north(k):
    out = sky(k, [(0, "#b0b8cc"), (.5, "#d0d4e0"), (1, "#a9b4c8")]) + path("M0 96C60 90 120 98 180 92C230 90 270 94 300 88V108H0Z", "#6f7a8c")
    out += path("M0 78C60 100 110 92 140 60C176 92 230 84 268 42C280 54 290 60 300 64", "none", stroke="#7f889c", sw=1.4) + path("M0 100L300 78", "none", stroke="#6f788c", sw=2.4) + "".join(path(f"M{x} 104V{t}M{x + 7} 104V{t}M{x} {t}H{x + 7}M{x} {t + 12}H{x + 7}", "none", stroke="#7a8398", sw=1.8) for x, t in ((137, 56), (265, 38)))
    out += rect(0, 104, 300, 46, "#8a9ab2") + "".join(path(f"M{x} {y}h26", "none", stroke="#c3ccdc", sw=1.2, opacity=.8) for x, y in ((10, 118), (90, 114), (150, 124), (220, 116), (120, 140), (200, 138), (262, 130)))
    return out + path("M44 10V126", "none", stroke="#4a4a52", sw=1.8) + path("M42 14C30 50 26 86 26 116H42Z", "#dcd4da", stroke="#8a8494", sw=.8) + path("M46 12C62 34 72 70 70 112C62 108 54 106 47 108Z", "#f0f4f8", stroke="#8a94a8", sw=.8) + path("M46 30C54 54 58 80 58 106M42 40H33M42 66H29M42 92H27", "none", stroke="#b8b4c4", sw=.8) + path("M22 122H72L66 134H30Z", "#e8e8ee", stroke="#3a3f4c", sw=1) + path("M24 126H70", "none", stroke="#2a4a8a", sw=1.6) + path("M34 122V116H52V122Z", "#c3c8d4", stroke="#3a3f4c", sw=.7) + path("M18 137C34 133 60 133 80 137", "none", stroke=WHITE, sw=2)


def rockwall(c, seed=0):
    out = ""
    for i in range(60):
        x, y = (i * 47 + seed) % 320 - 10, (i * 23) % 150
        out += path(f"M{x} {y}l{30 + i % 4 * 8} {-3 + i % 3 * 2}l{-3} {4 + i % 3}l-{28 + i % 4 * 8} 2Z", c[i % len(c)], opacity=.6)
    return out


def _southern(k):
    out = rect(0, 0, 300, 150, k.lin([(0, "#4a5238"), (.4, "#7a7c70"), (1, "#5a5c54")])) + rockwall(("#8a8c80", "#5a5c50", "#a4a698", "#6a7058")) + "".join(ellipse((i * 61) % 300, (i * 13) % 30, 12, 6, ("#5a7a34", "#7a9a44", "#3f5a28")[i % 3], .6) for i in range(26)) + rect(86, 40, 214, 84, "#a4a69c", opacity=.42)
    out += path("M20 28H70C74 60 70 100 74 150H22C26 110 18 70 20 28Z", "#2f3228") + path("M27 30H62C66 60 62 104 66 150H30C33 110 25 70 27 30Z", k.lin([(0, "#ffffff"), (1, "#dce4ee")])) + "".join(path(f"M{x} 32C{x + 1} 70 {x - 1} 110 {x + 2} 150", "none", stroke="#b4c4d8", sw=1.4) for x in (33, 39, 46, 52, 58))
    return out + path("M0 92C10 90 16 98 14 110C10 120 4 122 0 120Z", "#4a3f30") + path("M0 134C20 128 60 140 90 134L100 150H0Z", "#3a3c34")


def _western(k):
    f = k.lin([(0, "#e8f0f8"), (.5, "#a4cfe0"), (1, "#d8c4dc")])
    out = sky(k, [(0, "#c4a8c8"), (.4, "#dcc4d4"), (1, "#d4b4cc")]) + trees(30, "#6a6a84", 30, 5, opacity=.7) + path("M24 38C80 30 150 40 200 34C240 30 280 36 300 34V52H24Z", "#8a9cc0")
    out += path("M22 42C60 38 110 44 146 42C150 50 152 58 150 64C110 60 60 66 24 60Z", f) + "".join(path(f"M{x} 44C{x + 1} 50 {x} 56 {x + 1} 62", "none", stroke=WHITE, sw=1.6, opacity=.8) for x in range(30, 146, 7))
    out += path("M0 78C30 62 80 66 112 74C140 82 160 100 168 150H40C36 120 20 96 0 92Z", f) + "".join(path(f"M{20 + i * 12} {74 - (i % 3)}C{40 + i * 12} {92} {52 + i * 11} {120} {56 + i * 11} 150", "none", stroke=("#ffffff", "#8ac4d4", "#e4d4ec")[i % 3], sw=2.6, opacity=.75) for i in range(9))
    out += path("M168 150C160 104 200 84 300 80V150Z", "#d8b4d0") + "".join(ellipse(x, y, 34, 12, "#f4dce8", .5) for x, y in ((210, 104), (260, 92), (240, 128), (190, 134)))
    return out + path("M0 92C14 90 26 100 30 114C42 122 48 136 48 150H0Z", "#3f5f3a") + "".join(ellipse(x, y, 8, 5, c, .9) for x, y, c in ((8, 100, "#5a8a4a"), (22, 112, "#4a7a3e"), (12, 124, "#6a9a54"), (34, 128, "#4a7a3e"), (24, 142, "#5a8a4a")))


for args in (("Capital Region", "CAPITAL", 58, _capital, "CPR"), ("Central New York Region", "CENTRAL NY", 86, _central, "CNR"), ("Finger Lakes Region", "FINGER LAKES", 108, _finger, "FLR"), ("Long Island Region", "LONG ISLAND", 101, _longisland, "LNR", 148), ("Mid-Hudson Region", "MID-HUDSON", 99, _midhudson, "MHR"),
             ("Mohawk Valley Region", "MOHAWK VALLEY", 142, _mohawk, "MVR"), ("New York City Region", "NEW YORK CITY", 120, _nyc, "NCR"), ("North Country Region", "NORTH COUNTRY", 121, _north, "NTR"), ("Southern Tier Region", "SOUTHERN TIER", 144, _southern, "STR"), ("Western New York Region", "WESTERN NY", 106, _western, "WNR")):
    region(*args)


# ------------------------------------------------------------------ zodiac

PURPLE, REDDISH, BLUE, GREEN = "#6a3a7a", "#b8301c", "#1f7a9c", "#2a5a34"


def crescent(x, y, r, phase, c, light="#f0ead8"):
    """One moon: phase -5..5, 0 full."""
    if phase == 0:
        return circle(x, y, r, c)
    s, a = (1 if phase > 0 else -1), abs(phase)
    k_ = (0, .5, .1, -.3, -.52, -.68)[a]
    inner = round(r * k_, 2)
    return g(path(f"M0 {-r}A{r} {r} 0 0 0 0 {r}C{inner * 1.3:.2f} {r * .55:.2f} {inner * 1.3:.2f} {-r * .55:.2f} 0 {-r}Z", c), x, y, s, sy=1)


def zodiac(sign, glyph, c, figure, dark=None):
    @ny("Zodiac " + sign)
    def paint(k):
        frame(k, k.lin([(0, "#f6ecd4"), (.5, "#e8e8e0"), (1, "#c9def0")]))
        d = dark or c
        k.add(at(circle(0, 0, 30.4, "#fdfcf8", stroke=c, sw=1) + figure(c), 58, 83))
        n = len(sign)
        span = n * 9.4
        mid = -44
        k.add(at(arc_text(sign.upper(), 33.4, mid, 7.6, d, span=span, family=OLDSERIF, weight="700") + g(path(glyph, "none", stroke=d, sw=1.2, cap="round", join="round"), *pol(36, mid + span / 2 + 14), .74, rotate=mid + span / 2 + 14), 58, 83))
        a0, a1 = mid + span / 2 + 28, 360 + mid - span / 2 - 10
        m = 21 - n // 2
        k.add(at("".join(star(*pol(36, a0 + (a1 - a0) * i / (m - 1)), 2.1, d) for i in range(m)), 58, 83))
        k.over("".join(crescent(152 + (i - 5) * 13.6, 127, 5.4, i - 5, d) for i in range(11)))
        num(k, k.number(3) + "Z" + dies.letters(k.slug, 2))
    return paint


def pen(d, c, sw=1.1):
    return path(d, "none", stroke=c, sw=sw, cap="round", join="round")


def skin(d, c, tint="#f7efe6", sw=1.2):
    return path(d, tint, stroke=c, sw=sw, join="round")


def human(c, x, y, s=1.0, flip=False, hair=True):
    """A bust with curly hair, head at 0,0, shoulders at y=12."""
    out = skin("M-9 13C-7 8 -3 8 -2 5H3C4 8 8 8 10 13L8 26H-7Z", c) + skin("M-4 -3C-4 -8 5 -8 5 -2C5 3 3 6 0 6C-3 6 -4 2 -4 -3Z", c) + pen("M1 -1.6H2.6M2 2.8H3.6", c, .8)
    if hair:
        out += path("M-5 2C-8 -2 -6 -9 0 -9C5 -9 7 -5 5 -3C3 -5 0 -5 -2 -4C-3 -1 -3 1 -5 2Z", c)
    return g(out, x, y, -s if flip else s, sy=s)


def _aquarius(c):
    jug = skin("M4 -14C10 -18 18 -14 18 -8L24 -4L22 -1L15 -4C10 -2 4 -6 4 -14Z", c)
    return skin("M-14 24L-13 8C-14 2 -12 -4 -8 -8H4C7 -4 6 4 4 8L14 9C17 11 16 15 14 16L13 25H18V28H8L9 17L-2 18L-6 24H-10L-9 27H-16Z", c) + pen("M-12 8C-6 11 0 11 5 8M-10 13C-4 15 2 14 8 12M-11 18C-8 17 -4 17 -1 18M-6 -4C-6 0 -4 3 -2 5", c) + jug + skin("M-8 -6C-4 -10 2 -12 7 -11L9 -8C4 -7 -1 -4 -5 0Z", c) + human(c, -4, -17, .86) + pen("M24 -2C26 6 24 14 26 22M22 -1C22 8 20 15 22 24M20 -1C19 8 17 16 18 24", c)


def _aries(c):
    body = skin("M-19 -2C-16 -9 -2 -8 5 -9C8 -14 10 -18 12 -20L20 -17L18 -8C18 -2 16 4 13 7L14 25H10L8 10C2 12 -6 11 -10 8L-12 14L-10 25H-14L-17 12C-20 8 -21 3 -19 -2Z", c)
    legs = skin("M5 10L3 25H7L9 11ZM-9 9L-7 25H-4L-5 11Z", c)
    head = skin("M10 -20C10 -25 16 -26 19 -23L25 -17L23 -14L17 -14Z", c) + pen("M14 -24C6 -30 0 -22 4 -17C8 -14 12 -18 9 -20", c, 3.4) + pen("M14 -24C6 -30 0 -22 4 -17C8 -14 12 -18 9 -20", "#f7efe6", 1.4) + circle(18.6, -19.6, .9, c)
    wool = "".join(pen(f"M{x} {y}q2 -3 4 0q2 3 4 0", c, .9) for x, y in ((-16, -2), (-8, -3), (0, -4), (-15, 4), (-6, 3), (2, 2), (8, -6), (9, 1)))
    return legs + body + wool + head + pen("M-19 -1C-23 1 -23 5 -21 8", c, 2)


def _cancer(c):
    leg = both(pen("M11 2L21 -2L25 6M11 6L21 5L24 13M10 10L18 12L19 20M8 13L13 18L12 24", c, 2.4))
    claw = both(pen("M9 -5L17 -12L15 -18", c, 3) + skin("M14 -16C9 -18 8 -25 13 -28L14 -22L18 -27C22 -23 20 -17 14 -16Z", c, "#cfe6ec"))
    return leg + claw + skin("M-13 2C-13 -6 -7 -9 0 -9C7 -9 13 -6 13 2C13 11 7 16 0 16C-7 16 -13 11 -13 2Z", c, "#dceef2") + pen("M-7 -1C-3 2 3 2 7 -1M-8 6C-3 9 3 9 8 6M-4 -9V-13M4 -9V-13", c) + circle(-4, -14, 1.5, c) + circle(4, -14, 1.5, c)


def _capricorn(c):
    """A goat's forequarters on a curling fish tail."""
    tail = skin("M-2 -4C-14 -4 -22 4 -20 13C-18 22 -6 24 0 18C4 13 0 7 -5 9C-8 11 -7 14 -4 14C-6 17 -13 15 -13 10C-12 4 -4 3 4 6Z", c) + skin("M-3 13L6 14L11 20L4 20L3 25L-5 18Z", c) + pen("M-10 -2L-9 4M-16 3L-11 7M-20 10L-14 10M-18 17L-13 14M-11 21L-10 16", c, .9)
    legs = skin("M10 2L20 0L24 6L21 8L18 4L12 8ZM6 6L14 9L16 17L13 18L11 12L3 10Z", c)
    body = skin("M-5 -4C-4 -10 2 -11 6 -13L9 -19L16 -16C17 -8 16 0 12 5C8 9 2 8 -1 6C-5 4 -6 0 -5 -4Z", c) + pen("M0 -6C3 -2 7 -1 11 -2M8 -14C9 -10 12 -8 15 -8", c, .9)
    head = skin("M8 -19C9 -24 14 -25 17 -22L24 -16L22 -13L16 -14Z", c) + skin("M9 -21L3 -21L8 -18Z", c)
    return tail + legs + body + pen("M11 -23C9 -28 4 -30 -2 -28M14 -23C14 -29 10 -32 5 -32", c, 2.2) + head + pen("M18 -13L17 -8M20 -13L20 -9", c, 1.2) + circle(16.4, -19, 1, c)


def _gemini(c):
    base = skin("M-20 22L-19 4C-18 0 -4 0 -2 4L0 8L2 4C4 0 18 0 19 4L18 22L12 23L11 12L6 12L5 23H-5L-6 12L-11 12L-12 23Z", c)
    return base + pen("M-18 8C-14 10 -8 10 -4 8M4 8C8 10 14 10 18 8", c) + human(c, -9, -13, .86) + human(c, 10, -13, .86, flip=True) + skin("M-2 -1C2 -4 6 -3 8 -1L6 2C3 0 0 1 -2 3Z", c) + pen("M18 -1L23 -8M20 -10C27 -4 27 6 21 11M20 -10L21 11", c, 1.2) + pen("M-20 -4L-24 6", c, 2)


def _leo(c):
    """A lion walking to the right, one paw raised."""
    far = skin("M9 6L19 4L23 8L21 11L17 8L10 11ZM-9 9L-6 17L-9 24H-4L-2 17L-3 9Z", c)
    body = skin("M-20 1C-20 -5 -12 -7 -4 -6L10 -6L12 6C10 9 9 11 9 14L10 24H4L3 13C-2 13 -7 12 -11 10L-14 16L-13 24H-19L-19 14C-21 10 -21 5 -20 1Z", c)
    mane = path("M4 -8L1 -12L4 -14L2 -19L7 -19L8 -24L12 -22L16 -26L18 -22L22 -23L21 -18L23 -8L19 -2L19 3L15 1L13 7L10 2L6 4L6 -1L2 -1Z", "#efc9b4", stroke=c, sw=1.1, join="round")
    face = skin("M12 -18C15 -21 21 -20 22 -16L26 -11C26 -8 23 -6 20 -7C16 -6 12 -9 12 -13Z", c) + circle(19.4, -14.6, 1, c) + pen("M26 -11L23 -11M21 -8L24 -8M8 -16L10 -10M7 -8L11 -4M12 -3L14 1", c, .9)
    return pen("M-20 0C-27 -2 -28 -11 -23 -14", c, 1.8) + path("M-25 -18L-20 -16L-22 -12L-26 -13Z", c) + far + body + mane + face


def _libra(c):
    pan = lambda x, y: pen(f"M{x} {y - 15}L{x - 8} {y}M{x} {y - 15}L{x + 8} {y}", c) + skin(f"M{x - 9} {y}H{x + 9}C{x + 7} {y + 6} {x - 7} {y + 6} {x - 9} {y}Z", c, "#ecdff0")
    return pen("M0 -21V-12M-20 -8L20 -14", c, 2) + circle(0, -22, 2.4, "none", stroke=c, sw=1.2) + path("M-2.4 -11L0 -20L2.4 -12Z", c) + pan(-19, 8) + pan(19, 2) + circle(0, -11, 2, c)


def _pisces(c):
    f = skin("M-19 1C-12 -8 6 -9 15 -3L24 -9L22 0L24 8L15 3C6 9 -12 9 -19 1Z", c, "#dceef2") + pen("M-11 -5C-8 -2 -8 3 -11 6M-4 -3C-2 -1 -2 2 -4 4M2 -3C4 -1 4 2 2 4M8 -2C10 -1 10 1 8 3M-19 1H-15M17 -3L22 -5M17 3L22 5", c) + path("M-4 -7L4 -13L6 -7ZM-2 7L4 12L5 6Z", c) + circle(-14, -1, 1.2, c)
    return g(f, 0, -11, .92) + g(f, 0, 12, -.92, sy=.92)


def _sagittarius(c):
    horse = skin("M-22 0C-18 -6 -6 -5 0 -6L10 -8C12 -2 11 4 8 7L18 6L23 14L20 15L15 10L6 12L10 21L7 22L1 12C-6 13 -11 11 -14 9L-18 15L-24 20L-26 18L-20 11C-23 8 -24 4 -22 0Z", c)
    legs = skin("M-13 9L-13 17L-19 25L-16 26L-9 18L-7 11Z", c)
    return pen("M-22 1C-28 2 -28 10 -25 14", c, 2) + legs + horse + human(c, 4, -22, .74) + skin("M6 -13L19 -16L20 -13L8 -8Z", c) + pen("M20 -27C28 -20 28 -10 21 -3M20 -27L10 -14L21 -3M10 -14L30 -15M27 -17L30 -15L27 -13", c, 1.2)


def _scorpio(c):
    seg = "".join(skin(f"M{x - w} {y}C{x - w} {y - 4} {x + w} {y - 4} {x + w} {y}C{x + w} {y + 4} {x - w} {y + 4} {x - w} {y}Z", c, "#dceef2") for x, y, w in ((-4, 12, 4), (-2, 7, 5.4), (0, 1, 6.6), (2, -5, 7), (3, -10, 6)))
    legs = "".join(pen(d, c, 1.6) for d in ("M-5 -4L-14 -8L-18 -2", "M-5 1L-15 0L-19 7", "M-6 6L-13 8L-16 15", "M8 -4L17 -6L22 0", "M7 1L16 3L19 10", "M4 6L13 10L14 17"))
    claws = pen("M-1 -13L-8 -17L-6 -22", c, 2.4) + pen("M8 -13L15 -15L15 -21", c, 2.4) + skin("M-7 -20C-12 -21 -13 -27 -8 -29L-7 -24L-3 -28C0 -24 -2 -20 -7 -20Z", c, "#dceef2") + skin("M15 -19C10 -20 10 -26 13 -28L16 -23L20 -26C22 -22 20 -18 15 -19Z", c, "#dceef2")
    return legs + claws + pen("M-4 14C-4 22 4 26 12 24C18 22 20 17 17 14", c, 3.4) + path("M17 15L13 9L20 12Z", c) + seg


def _taurus(c):
    """A bull rearing to the right, head down, horns up."""
    far = skin("M9 5L20 1L25 7L22 9L18 5L11 10ZM-12 12L-10 20L-14 26H-10L-6 20L-6 11Z", c)
    body = skin("M-20 6C-21 -2 -14 -6 -6 -7C-2 -13 5 -17 11 -15L16 -8C18 -2 16 4 11 8L15 14L23 13L24 16L14 19L7 12C1 15 -4 15 -8 14L-13 18L-18 26H-22L-18 17C-20 14 -20 10 -20 6Z", c)
    head = skin("M9 -16C12 -20 18 -20 21 -17L23 -9L26 -4C26 -1 22 0 20 -2C16 -3 13 -6 12 -10Z", c) + skin("M10 -14L4 -17L9 -19Z", c)
    horns = pen("M12 -18C7 -21 7 -27 11 -29M20 -18C25 -20 26 -25 24 -29", c, 2.6)
    return pen("M-20 5C-28 2 -27 -8 -22 -10L-24 -14", c, 1.6) + far + body + pen("M-14 0C-8 4 -4 2 -2 -4M2 -10C2 -4 6 0 11 2M-4 8C2 10 8 8 11 4M4 -6L8 -8M3 -2L8 -4", c, .9) + horns + head + circle(18.4, -13, 1.1, c) + circle(23.6, -3.4, .8, c)


def _virgo(c):
    wing = both(skin("M4 -10C14 -20 24 -16 25 -8C22 4 16 12 8 16Z", c) + pen("M22 -11L9 -2M22 -5L10 4M18 2L10 9", c))
    dress = skin("M-6 -9H6L7 2L12 28H-12L-7 2Z", c) + pen("M-6 2C-2 4 2 4 6 2M-4 6L-7 27M0 6V27M4 6L7 27", c)
    return wing + dress + skin("M-6 -9L-13 0L-15 -8L-12 -9L-11 -5L-6 -12Z", c) + skin("M6 -9L12 1L8 6L6 3L8 0L4 -5Z", c) + human(c, 0, -20, .7) + path("M-4 -17C-7 -12 -6 -9 -7 -6L-4 -9ZM4 -17C7 -12 6 -9 7 -6L4 -9Z", c) + pen("M-15 -8L-17 -17M-19 -14L-17 -17L-14 -15M-19 -17L-17 -20L-14 -18", c, 1.3)


GL = {"Aquarius": "M-5 -1L-3 -3L-1 -1L1 -3L3 -1L5 -3M-5 3L-3 1L-1 3L1 1L3 3L5 1", "Aries": "M0 5V-1C0 -6 -5 -6 -5 -2M0 -1C0 -6 5 -6 5 -2", "Cancer": "M-5 -1C-4 -5 2 -5 5 -3M-3 -1A1.6 1.6 0 1 1 -3.1 -1M5 1C4 5 -2 5 -5 3M3 1A1.6 1.6 0 1 1 3.1 1",
      "Capricorn": "M-5 -4L-3 3V-3C-1 -5 1 -4 1 -1V3C1 5 -1 5 -2 5M1 1C2 -1 5 -1 5 1C5 4 2 4 1 2", "Gemini": "M-4 -5C-2 -4 2 -4 4 -5M-4 5C-2 4 2 4 4 5M-2 -4V4M2 -4V4", "Leo": "M-2 2A2 2 0 1 1 -2.1 2M-2 1C-4 -3 -2 -5 1 -5C4 -5 4 -2 2 1C1 4 3 5 5 3",
      "Libra": "M-5 4H5M-5 1H-2C-5 -5 5 -5 2 1H5", "Pisces": "M-4 -5C-2 -2 -2 2 -4 5M4 -5C2 -2 2 2 4 5M-4 0H4", "Sagittarius": "M-4 5L4 -4M0 -4H4V0M-3 0L1 4", "Scorpio": "M-5 -4V3M-5 -3C-3 -5 -2 -4 -2 -2V3M-2 -2C0 -5 2 -4 2 -2V2C2 5 4 4 5 3M5 3L3.4 2M5 3L5 5",
      "Taurus": "M-4 -5C-3 -1 3 -1 4 -5M0 -2A3.4 3.4 0 1 1 -.1 -2", "Virgo": "M-5 -4V3M-5 -3C-3 -5 -2 -4 -2 -2V3M-2 -2C0 -5 1 -4 1 -2V3C2 5 3 5 4 5M1 -1C3 -4 6 -1 1 4"}
for sign, c, fig, dark in (("Aquarius", PURPLE, _aquarius, "#4a2a5a"), ("Aries", REDDISH, _aries, "#a81f1c"), ("Cancer", BLUE, _cancer, "#1f4a74"), ("Capricorn", GREEN, _capricorn, "#1c3a24"), ("Gemini", PURPLE, _gemini, "#4a2a5a"), ("Leo", REDDISH, _leo, "#a81f1c"),
                           ("Libra", PURPLE, _libra, "#4a2a5a"), ("Pisces", BLUE, _pisces, "#1f4a74"), ("Sagittarius", REDDISH, _sagittarius, "#a81f1c"), ("Scorpio", BLUE, _scorpio, "#1f4a74"), ("Taurus", GREEN, _taurus, "#1c3a24"), ("Virgo", GREEN, _virgo, "#1c3a24")):
    zodiac(sign, GL[sign], c, fig, dark)
