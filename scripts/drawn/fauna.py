"""Animals and plants shared across states, each a function returning SVG drawn
from its own top left; the size is on the function. Place one with
g(fauna.name(), x, y, scale)."""

import math
import random

from emblems import ellipse
from kit import circle, g, line, path, rect

INK = "#17181c"


def _quill(pts, c, sw=.8, o=None):
    return path(" ".join(pts), "none", stroke=c, sw=sw, opacity=o, cap="round")


# ------------------------------------------------------------------ fish

def bass_leap(back="#1f4038", belly="#eef2ee", dk=INK, line_c="#8a9490"):
    """A largemouth thrown clear of the water after a lure, head up to the
    right, tail in the spray; 92 wide, 90 tall."""
    body = "M80 17 C72 12 60 9 48 12 C32 16 20 28 16 42 C13 52 16 62 22 70 L31 70 C31 60 36 52 46 47 C58 42 70 40 77 33 L83 28 L74 23 Z"
    out = path("M20 68 C14 74 8 76 4 76 C6 82 10 86 14 88 C18 86 22 84 25 80 C30 86 38 88 46 86 C42 80 36 74 31 68 Z", back, stroke=dk, sw=1)
    out += path(body, belly, stroke=dk, sw=1.2, join="round")
    out += path("M80 17 C72 12 60 9 48 12 C32 16 20 28 16 42 C13 52 16 62 22 70 L25.6 70 C22 58 25 46 34 38 C44 30 56 28 64 24 Z", back)
    out += "".join(path(f"M{x} {y} l{a} {b} l{c} {d} l{e} {f} Z", back) for x, y, a, b, c, d, e, f in ((27, 44, 5, -3, 3, 4, -6, 4), (34, 38, 5, -3, 4, 3, -6, 4), (42, 33, 5, -3, 4, 3, -6, 4), (51, 29.6, 5, -2, 3, 3, -6, 3), (23, 52, 5, -2, 2, 5, -6, 3)))
    # fins: spiny then soft on the back, breast and belly fins
    out += path("M56 10.6 C50 3 40 4 34 9 L33 17 Z", back, stroke=dk, sw=.9) + path("M52 6 L49 11 M46 4.6 L44 12.6 M40 6 L38.6 14.6", "none", stroke="#6f8a80", sw=.7) + path("M27 23 C19 20 12 26 9 32 L17 37 Z", back, stroke=dk, sw=.9)
    out += path("M56 41 C54 48 48 54 42 56 C44 50 45 46 46 45 Z", "#a9b8ae", stroke=dk, sw=.8) + path("M36 54 C42 58 44 64 42 70 C38 66 34 62 33 60 Z", "#a9b8ae", stroke=dk, sw=.8)
    # the head: gill, eye, gaping jaws
    out += path("M80 17 L86 13 L88 17 L78 23 Z", belly, stroke=dk, sw=1, join="round") + path("M83 28 L88 31 L86 34.6 L77 33 Z", belly, stroke=dk, sw=1, join="round") + path("M80 19 L74 23 L82 28.6 C84 26 84 21 80 19 Z", "#7a3a34", stroke=dk, sw=.8)
    out += circle(69, 19.4, 3.2, "#e8c84a", stroke=dk, sw=.8) + circle(69.4, 19.4, 1.6, dk) + path("M61 13.6 C57 20 57 30 62 37", "none", stroke=dk, sw=1.1) + path("M64 26 C67 25 70 25 73 26", "none", stroke="#8a9a94", sw=.7)
    out += path("M83 23 C86 18 88 10 92 3", "none", stroke=dk, sw=.9) + path("M86 14 L92 6 L92 12 Z", "#c8303a", stroke=dk, sw=.6)
    r = random.Random(4)
    drops = "".join(ellipse(r.uniform(2, 58), r.uniform(74, 92), r.uniform(.8, 2), r.uniform(.7, 1.6), "#f6fafb", stroke="#7f8d99", sw=.5) for _ in range(26))
    return out + drops + path("M4 84 C10 78 16 90 22 84 C28 78 34 92 40 85 C46 80 50 88 56 84", "none", stroke="#8a97a4", sw=1.1)


def seatrout(c="#c9ced2", back="#6f7a80", dk="#23272b", belly="#f1f3f3"):
    """A speckled trout from the side, head to the right; 104 wide, 40 tall."""
    r = random.Random(8)
    out = path("M18 17 C10 10 4 5 1 3 C4 12 4 24 0 34 C8 31 14 26 19 22 Z", back, stroke=dk, sw=.9) + path("M3 8 L16 18 M3 14 L15 19 M3 22 L15 20 M3 28 L16 21", "none", stroke="#4d565b", sw=.6)
    out += path("M38 10 C40 4 48 1 58 4 L62 9 Z", back, stroke=dk, sw=.8) + path("M66 9 C68 2 74 0 80 2 L84 10 Z", back, stroke=dk, sw=.8) + path("M42 9 L46 3 M48 8 L52 2.6 M54 8 L57 4 M69 8 L73 1.6 M74 8 L77 1.6", "none", stroke="#4d565b", sw=.6)
    out += path("M16 17 C30 9 50 6 70 8 C84 9 94 13 102 20 L104 23 L96 24 L102 28 C94 32 84 33 72 32 C52 33 32 28 16 22 Z", c, stroke=dk, sw=1.1, join="round")
    out += path("M16 17 C30 9 50 6 70 8 C84 9 94 13 102 20 C84 16 60 13 40 15 C30 16 22 17.6 16 19 Z", back, .8) + path("M17 22 C32 27 52 32 72 32 C84 33 94 32 102 28 L96 25 C80 28 50 27 17 22 Z", belly)
    for _ in range(34):
        x = r.uniform(20, 84)
        out += circle(round(x, 1), round(r.uniform(11 if x > 36 else 15, 19), 1), round(r.uniform(.7, 1.3), 1), dk)
    out += "".join(circle(r.uniform(3, 14), r.uniform(8, 28), .8, dk) for _ in range(8))
    out += path("M80 12 C76 18 76 26 81 32", "none", stroke=dk, sw=1) + path("M84 28 C80 34 72 38 66 38 C70 34 72 32 74 31 Z", "#d6b98a", stroke=dk, sw=.7) + path("M56 31 C54 36 50 39 46 39 L46 31 Z", "#d6b98a", stroke=dk, sw=.7) + path("M32 27 C30 32 27 34 24 34 L26 25 Z", "#d6b98a", stroke=dk, sw=.7)
    return out + circle(91, 18.6, 2.6, "#e8d27a", stroke=dk, sw=.7) + circle(91.3, 18.6, 1.3, dk) + path("M96 24 L88 25.6 M99.6 22.6 L99 25.4", "none", stroke=dk, sw=.9)


def red_drum_logo(c="#dc262c"):
    """A redfish curling back on itself, in flat red with a white cut; 72 wide,
    64 tall."""
    out = path("M18 2 C10 12 2 22 2 34 C2 50 14 58 30 60 C44 62 58 62 66 58 C70 56 70 50 66 47 C52 40 36 34 28 22 C24 16 22 10 24 4 Z", c)
    out += path("M26 12 L32 8 L44 6 L54 11 L70 2 C67 12 68 22 71 32 L55 22 C50 26 44 28 40 28 L34 32 L32 25 C28 21 26 17 26 12 Z", c)
    out += path("M10 58 L20 70 L28 60 Z M34 28 L44 28 L38 36 Z", c)
    return out + circle(56, 50.6, 2, "#ffffff") + path("M50 44 C46 50 46 56 50 60 M66 53 L59 55", "none", stroke="#ffffff", sw=1.4) + circle(62, 20, 0.1, c)


def shark(c="#3f4c50", dk="#1f282b", belly="#e6ebea"):
    """A shark sweeping past, head to the right, fins spread; 88 wide, 74 tall."""
    out = path("M28 48 C34 52 44 52 54 50 C52 56 44 58 38 60 C36 68 32 73 28 76 C27 68 26 58 28 48 Z", c, stroke=dk, sw=1)      # tail beyond the body
    out += path("M34 14 C32 8 29 3 27 0 C35 2 43 7 47 14 Z", c, stroke=dk, sw=1)
    out += path("M24 46 C20 34 24 20 36 14 C52 8 74 12 85 22 C87 25 86 28 83 30 L76 37 C66 44 46 50 30 50 Z", c, stroke=dk, sw=1.1, join="round")
    out += path("M83 30 L76 37 C66 44 46 50 30 50 C32 44 38 42 44 41 C56 41 70 36 83 30 Z", belly) + path("M68 34 C74 34 80 31 83 29 M66 38.6 C70 39 75 37 77 35", "none", stroke=dk, sw=1.1)
    out += path("M34 40 C24 44 12 54 1 66 C14 62 30 54 44 45 Z", c, stroke=dk, sw=1) + path("M66 41 C74 45 82 51 88 58 C78 56 66 52 58 46 Z", c, stroke=dk, sw=1) + path("M12 58 C22 52 32 47 40 45", "none", stroke="#6f7e82", sw=.8)
    out += circle(72, 24, 1.7, "#0d1214") + circle(72.5, 23.5, .5, "#ffffff") + path("M50 28 C47 33 47 37 49 41 M54.4 28 C51.6 33 51.6 36 53.4 40 M46 29 C43 33 42.6 37 44.6 41.6", "none", stroke=dk, sw=1)
    return out + path("M38 17 C52 12 70 15 81 22", "none", stroke="#6f7e82", sw=1.2) + path("M69 35.4 l1.6 2 l1 -2.4 l1.6 1.8 l1 -2.4 l1.6 1.4 l.8 -2.2", "none", stroke="#ffffff", sw=.9)


def leaping_dolphin(c="#45474c", dk="#22242a", belly="#c9c6bd"):
    """A dolphin mid-leap, back arched, beak to the right; 58 wide, 66 tall."""
    out = path("M6 28 C7 20 11 15 17 12 C10 12 4 11 0 9 C8 6 17 6 24 7 C32 1 42 1 48 5 L57 8 L55 10 L46 12 C38 14 30 20 25 28 C18 38 15 48 15.6 55 C19 58 22 62 22 67 C19 65 17 63.4 15 63 C12 64 9 66 6 69 C6 63 9 58 12 55 C9 48 6 38 6 28 Z", c, stroke=dk, sw=.9, join="round")
    out += path("M46 12 C38 14 30 20 25 28 C19 37 16 48 15.6 57 C13 44 16 32 23 24 C29 17 38 12 46 10.6 Z", belly) + path("M36 15 C38 20 37 26 33 30 C31 26 30 22 31 18 Z", c, stroke=dk, sw=.8)
    return out + circle(44.6, 7.6, .9, "#0d0e10") + path("M56 9 C52 9.6 49 9.4 46.4 9", "none", stroke=dk, sw=.7)


def sea_turtle(shell="#4b5630", edge="#2f3820", skin="#8f8a62", dk="#2a2e1c", seam="#c3c69a"):
    """A sea turtle from above, swimming up; 80 wide, 78 tall."""
    fin = path("M52 24 C60 14 72 10 80 14 C78 24 68 32 56 35 Z", skin, stroke=dk, sw=1) + path("M62 20 l3 5 M68 17 l2 6 M57 24 l3 6 M73 16 l1 5", "none", stroke=dk, sw=.8)
    hind = path("M54 60 C60 62 65 68 65 75 C58 74 52 69 49 64 Z", skin, stroke=dk, sw=1)
    out = fin + g(fin, 80, 0, -1, sy=1) + hind + g(hind, 80, 0, -1, sy=1)
    out += path("M34 20 C31 14 32 4 40 2 C48 4 49 14 46 20 Z", skin, stroke=dk, sw=1) + path("M35 8 l3 3 l2 -4 l2 4 l3 -3 M36 14 l4 -2 l4 2", "none", stroke=dk, sw=.8) + circle(34.6, 9, 1, dk) + circle(45.4, 9, 1, dk)
    out += path("M40 18 C54 18 62 28 62 42 C62 56 52 68 40 74 C28 68 18 56 18 42 C18 28 26 18 40 18 Z", shell, stroke=edge, sw=1.6)
    out += path("M40 21 L46 26 L45 35 L48 41 L45 49 L46 57 L40 63 L34 57 L35 49 L32 41 L35 35 L34 26 Z M35 35 L45 35 M35 49 L45 49 M32 41 L23 41 M48 41 L57 41 M34 26 L27 24 M46 26 L53 24 M34 57 L26 60 M46 57 L54 60 M40 63 L40 70", "none", stroke=seam, sw=1.5)
    return out + path("M40 21.6 C51 21.6 58.6 31 58.6 42 C58.6 54 50 64 40 70 C30 64 21.4 54 21.4 42 C21.4 31 29 21.6 40 21.6 Z", "none", stroke=seam, sw=.9)


# ------------------------------------------------------------------ insects, birds

def swallowtail(y="#ecd23a", k=INK, blue="#5a8ac0", orange="#d8702a"):
    """A tiger swallowtail from above, wings spread; 92 wide, 84 tall."""
    fore = path("M46 26 C54 14 70 4 88 0 C92 8 86 26 74 38 C64 44 54 42 48 38 Z", k) + path("M50 28 C58 17 70 9 83 5.4 C84 12 78 24 70 32 C62 38 54 37 49.6 34 Z", y)
    fore += path("M60 17 L63 22 L58 34 L54 35.6 L57 24 Z M67 12 L71 16 L67 28 L62 32 L65 21 Z M74 8.6 L78 11 L76 18 L71 24 L73 15 Z", k) + path("M48 36 C56 40 66 40 73 33", "none", stroke=k, sw=2)
    hind = path("M48 36 C58 38 70 40 74 46 C78 54 76 64 70 70 L74 82 C72 86 67 85 66 81 L63 73 C54 70 48 58 46 46 Z", k) + path("M49 39 C58 40 66 42 69 47 C70 54 67 60 63 63 C55 60 50 52 48.6 45 Z", y)
    hind += path("M58 41 L61 42 L56 56 L53.6 53 Z", k) + "".join(circle(px, py, 1.5, y) for px, py in ((74, 54), (72.6, 61), (68, 67))) + ellipse(66, 65.4, 2.6, 1.7, blue, rotate=-40) + circle(60, 66.4, 1.7, orange)
    hind += "".join(circle(px, py, 1.1, y) for px, py in ((85, 11), (82, 19), (78, 27), (73, 34)))
    out = fore + hind
    out += g(out, 92, 0, -1, sy=1)
    return out + path("M44.4 24 C44 20 48 20 47.6 24 L48.6 40 L46.8 60 L45.2 60 L43.4 40 Z", k) + path("M45 21 C42 14 39 10 36 8 M47 21 C50 14 53 10 56 8", "none", stroke=k, sw=1) + path("M46 26 L46 56", "none", stroke=y, sw=.8)


def hummingbird(back="#2f7a3c", throat="#b8202e", dk="#1a2420", wing="#8f9aa2"):
    """A ruby-throated hummingbird hovering, bill to the left; 82 wide, 74 tall."""
    w1 = path("M46 30 C48 16 58 4 72 0 C74 10 68 26 54 36 Z", wing, stroke="#4d5a60", sw=.9, opacity=.92) + path("M50 30 C54 18 62 8 71 2 M52 32 C58 22 66 14 71.6 7 M54 34 C60 28 66 20 71 13", "none", stroke="#eef2f3", sw=.8)
    w2 = path("M50 34 C62 22 74 18 84 18 C82 30 70 40 54 42 Z", wing, stroke="#4d5a60", sw=.9, opacity=.92) + path("M54 35 C64 26 74 21 83 19.6 M55 38 C66 32 74 27 82 24", "none", stroke="#eef2f3", sw=.8)
    out = w1 + path("M0 32.6 L24 30 L24 32.4 L0 33.4 Z", dk)
    out += path("M22 31 C22 24 28 20 34 22 C40 24 44 28 50 32 C56 38 60 46 64 54 L74 70 L68 72 L62 66 L56 74 L52 71 C52 64 48 58 42 54 C34 48 28 42 24 36 Z", "#f0f1ea", stroke=dk, sw=.8)
    out += path("M22 31 C22 24 28 20 34 22 C40 24 44 28 50 32 C56 38 60 46 64 54 L74 70 L68 72 C62 62 54 52 46 45 C40 38 34 32 22 31 Z", back, stroke=dk, sw=.7) + path("M58 50 L74 70 L68 72 L60 60 Z M56 56 L60 68 L56 74 L52 71 Z", dk)
    out += path("M23 32 C28 31 34 33 39 38 C40 42 37 46 33 45 C28 43 25 39 23.4 35 Z", throat, stroke="#6a0f18", sw=.7) + "".join(f'<path d="M{x} {yy} q1.6 1.6 3.2 0" fill="none" stroke="#e06a74" stroke-width=".6"/>' for x, yy in ((26, 34), (30, 35), (34, 37), (29, 38), (33, 40)))
    return out + circle(28.4, 27.4, 1.7, dk) + circle(28.9, 27, .5, "#ffffff") + w2 + path("M44 56 L41 60 M46 57.6 L44 62", "none", stroke=dk, sw=1)


def trumpet_vine(c="#4a8a3c", dk="#28552a", bloom="#c23a3c"):
    """A bent stem with two hanging clusters of red trumpets and broad leaves; 60 wide, 100 tall."""
    out = path("M38 4 C22 8 10 16 6 30 C3 42 6 54 14 62 C24 70 30 80 32 100", "none", stroke=dk, sw=2.4, cap="round")
    def cluster(x, y, r, s=1):
        return g("".join(g(path("M-1 0 C-1.6 8 -2 12 -4 17 L0 15 L4 17 C2 12 1.6 8 1 0 Z", bloom, stroke="#7a1c22", sw=.5), rotate=a) for a in (-44, -22, 0, 22, 44)) + circle(0, 0, 2.6, c), x, y, s, rotate=r)
    out += cluster(38, 4, -70) + cluster(5, 34, -52, .9)
    leaf = "M0 0 C-9 -6 -10 -18 0 -28 C10 -18 9 -6 0 0 Z"
    for x, y, r, s in ((15, 62, 38, .74), (30, 82, 32, 1), (28, 80, -42, .92), (32, 100, 54, .86), (32, 100, -50, .8)):
        out += g(path(leaf, c, stroke=dk, sw=.9) + path("M0 0 L0 -23 M0 -7 L-4 -12 M0 -7 L4 -12 M0 -14 L-4 -18 M0 -14 L4 -18", "none", stroke=dk, sw=.7), x, y, s, rotate=r)
    return out


def mallard_rising(head="#2c7a44", chest="#7a3f26", grey="#a9adb2", dk="#24272c", bill="#d8b83a"):
    """A drake mallard springing into the air, wings thrown up and back; bill to
    the right, 86 wide and 92 tall."""
    wing = "M44 54 C34 44 26 26 24 0 C34 6 46 22 54 42 Z"
    out = path("M40 60 C26 54 10 44 0 26 C14 28 34 38 46 50 Z", "#8b9096", stroke=dk, sw=.9) + path("M4 30 L40 56 M10 30 L42 54 M18 32 L43 52 M26 36 L44 51", "none", stroke="#5a6067", sw=.8)
    # body and tail
    out += path("M34 90 C34 78 38 66 46 56 C52 48 58 44 64 42 L70 48 C72 58 66 70 56 78 C50 83 44 86 40 88 Z", grey, stroke=dk, sw=1) + path("M34 90 C33 82 35 74 38 68 L46 74 C44 80 42 85 40 88 Z", dk) + path("M35 84 C32 86 29 89 27 93 C31 93 34 92 36 90 C36 92 36 94 37 96 C40 94 41 91 41 87 Z", "#f0f1f2", stroke=dk, sw=.7)
    out += path("M44 72 C50 70 58 64 62 56 M42 78 C50 76 58 70 64 62", "none", stroke="#83888e", sw=.9)
    out += path("M57 45 C60 40 64 37 68 36 L75 42 C76 48 74 56 69 60 C63 58 58 52 57 45 Z", chest, stroke=dk, sw=.8)
    out += path(wing, "#b5b9be", stroke=dk, sw=1) + path("M26 6 L46 52 M30 10 L48 50 M35 16 L50 48 M41 24 L52 45", "none", stroke="#6a7077", sw=.8) + path("M36 38 L52 40 L50 48 L42 50 Z", "#3a5aa8", stroke="#f0f1f2", sw=1.2)
    out += path("M66 36 C66 28 68 21 74 19 C80 18 84 22 84 26 C84 31 80 33 78 36 L75 42 Z", head, stroke=dk, sw=.9) + path("M66.6 35 L76.4 41.4 L75.4 43.6 L66 37.6 Z", "#ffffff")
    return out + path("M83 22 C88 22 92 24 95 26 C93 29 88 29.6 83.6 28.6 Z", bill, stroke=dk, sw=.8) + circle(78.6, 23.4, 1.2, dk) + circle(79, 23, .4, "#ffffff")


def dove_flying(c="#8f8b92", dk="#4d4a52", lt="#c3bfc6"):
    """A mourning dove on the wing, head to the left; 48 wide, 46 tall."""
    out = path("M20 22 C18 14 22 4 30 0 C32 8 30 18 26 25 Z", c, stroke=dk, sw=.8) + path("M24 6 L24 22 M28 3 L25 22", "none", stroke=dk, sw=.6) + path("M20 26 C22 34 28 42 34 46 C35 38 32 30 28 24 Z", c, stroke=dk, sw=.8) + path("M26 32 L32 43 M28 28 L33 40", "none", stroke=dk, sw=.6)
    out += path("M2 18 C4 14 8 14 11 17 C18 18 26 22 32 25 L48 30 L46 33 L32 31 C24 32 14 29 8 23 Z", lt, stroke=dk, sw=.8) + path("M34 26.4 L47 31.6 M36 30 L44 32.4", "none", stroke=dk, sw=.7)
    return out + path("M2 18 L-2 19.6 L3 20 Z", dk) + circle(6, 17.6, .8, dk)


def cottontail(c="#a4794c", dk="#4a3220", lt="#e8d9c0"):
    """A cottontail sitting, facing right; 50 wide, 46 tall."""
    out = path("M34 16 C30 8 29 2 31 0 C35 2 38 8 38 15 Z", c, stroke=dk, sw=.9) + path("M38 15 C37 7 39 1 42 0 C44 5 43 11 41 16 Z", c, stroke=dk, sw=.9) + path("M33 12 C32 8 31.6 5 32 3 M40 13 C40 8 41 5 41.6 3", "none", stroke="#d9a08c", sw=1)
    out += path("M31 20 C32 15 38 13 43 16 C47 18 49 22 48 25 C46 28 42 29 38 29 L36 36 L40 44 L32 45 L28 41 C24 45 16 46 8 45 C2 42 0 34 4 28 C10 20 22 18 31 20 Z", c, stroke=dk, sw=1, join="round")
    out += path("M8 45 C4 38 8 30 16 30 C23 31 25 38 21 44 Z", "#94693e", stroke=dk, sw=.8) + circle(3, 36, 4, lt, stroke=dk, sw=.6) + path("M36 29 C34 34 34 38 36 42 C32 40 30 34 31 28 Z", lt)
    out += path("M7 26 l3 -1.6 M12 23.6 l3 -1 M18 22 l3 -.6 M14 27 l3 -1 M21 25 l3 -.6 M25 29 l2.6 -.4 M10 33 l2 -2 M14 38 l3 0", "none", stroke="#6d4a2c", sw=.8)
    return out + circle(42.6, 20.6, 1.3, "#14100c") + circle(43, 20.2, .4, "#ffffff") + path("M48 23 l-1.6 1.6 l1 1.4", "none", stroke=dk, sw=.8) + path("M12 45.6 L40 45.6", "none", stroke="#5f6a4a", sw=1.6)


def gobbler(c="#2c2a2c", hi="#6a4a36", dk="#121114", head="#7f9cc0", red="#b8303a", turf="#8fc23c"):
    """A wild gobbler stepping right, tail folded, beard hanging; 80 wide, 82 tall."""
    out = ellipse(40, 77, 18, 4, turf) + path("M24 78 l1 -5 l1.6 5 l1.4 -6 l1.6 6 M50 78 l1 -6 l1.6 6 l1.4 -5 l1.6 5 M37 80 l1 -4 l1.6 4", "none", stroke="#5a8a24", sw=1.1)
    out += path("M37 56 L34 68 L35 76 L30 77.4 M35 76 L40 77.6 M46 56 L46 68 L47 76 L42 77.6 M47 76 L52 77.4", "none", stroke="#a5645a", sw=2, join="round", cap="round")
    out += path("M0 52 C10 46 16 38 24 32 C34 25 48 24 58 24 C62 20 64 14 64.6 8 L69.6 10 C70 18 69 26 67 32 C68 42 62 54 52 59 C42 62 32 60 26 56 C18 56 8 56 0 56 Z", c, stroke=dk, sw=1, join="round")
    out += path("M26 34 C36 28 50 30 56 36 C54 46 44 52 32 51 C28 46 26 40 26 34 Z", hi, .85) + path("M29 38 q4 4 8 0 q4 4 8 0 q4 4 8 0 M30 43 q4 4 8 0 q4 4 8 0 q3 3 6 0 M33 48 q4 3 7 0 q4 3 7 0", "none", stroke=dk, sw=.9)
    out += path("M2 53 L24 42 M4 55 L26 48 M10 50 L25 36 M14 55.4 L28 53", "none", stroke="#8a6a4e", sw=.9) + path("M66 38 C68 44 71 50 74 54 L71 55 C68 50 65 45 63.6 41 Z", dk)
    out += path("M64.6 9 C63 3 67 0 70 1 C73 2 74 5 73 8 L70 11 L70 19 C69 23 66 23 65 19 Z", head, stroke=dk, sw=.7) + path("M66 13 C68 12 71 14 70.6 18 C70 24 67 26 65 24 C64 20 64.6 16 66 13 Z", red) + path("M72.6 4 L77 5.6 L73 7 Z", "#d8c07a", stroke=dk, sw=.5) + path("M71.6 6.6 C73 9 73 12 71.6 13", "none", stroke=red, sw=1.4)
    return out + circle(70, 4.4, .8, dk)


def lab_bust(c="#1f1d20", hi="#54525a", dk="#0c0b0d", eye="#8a5a28"):
    """A black retriever from the chest up, looking a little to the right; 66
    wide, 104 tall."""
    out = path("M16 44 C12 58 4 74 2 104 L66 104 C65 84 58 66 50 54 L48 40 Z", c)
    out += path("M12 16 C16 6 28 1 36 2 C46 3 53 9 55 17 C58 26 54 40 47 48 C41 53 30 54 24 50 C16 42 11 28 12 16 Z", c)
    ear = path("M14 12 C6 12 1 18 0 26 C-1 34 3 40 8 39 C13 36 15 26 17 17 Z", dk, stroke=hi, sw=.6)
    out += ear + path("M52 11 C59 12 63 18 64 26 C64 33 61 38 56.6 37 C53 32 52 24 50.6 17 Z", dk, stroke=hi, sw=.6)
    out += path("M22 26 C26 22 30 24 31 29 M40 29 C41 24 45 22 49 26", "none", stroke=hi, sw=1.2, cap="round")
    out += ellipse(27, 28.4, 2.9, 2.4, eye, stroke=dk, sw=.8) + ellipse(44.6, 28.4, 2.9, 2.4, eye, stroke=dk, sw=.8) + circle(27.3, 28.4, 1.4, dk) + circle(44.9, 28.4, 1.4, dk) + circle(28, 27.6, .5, "#fff") + circle(45.6, 27.6, .5, "#fff")
    out += path("M30 33 C29 40 27 46 29 49 C33 53 41 53 45 48 C46 44 43 38 42 33 Z", "#2c2a2f") + path("M31 40 C32 37 40 37 41 40 C41 43 38 45 36 45 C34 45 31 43 31 40 Z", dk) + path("M33 39.4 C35 38.4 37 38.4 38 39", "none", stroke="#8d8b94", sw=.9) + path("M36 45 L36 48 M29 47 C32 50 40 50 44 46.6", "none", stroke=hi, sw=.9)
    out += path("M34 6 C33 14 33 20 35 26 M20 12 C22 8 26 6 30 5.6", "none", stroke=hi, sw=1)
    return out + path("M22 60 C26 66 44 66 48 58 M14 72 C11 82 10 92 10 102 M54 72 C57 82 58 92 58 102 M34 72 L34 100 M22 70 C20 80 20 90 21 100 M46 70 C48 80 48 90 47 100", "none", stroke=hi, sw=.9, opacity=.8)


def buck_profile(c="#4a2c22", dk="#17120f", antler="#d9c04c", horn_dk="#7f6a1c", buff="#c9a552"):
    """A whitetail's head and neck from the side under a heavy rack, facing
    right; 78 wide, 98 tall."""
    rack = "M38 46 C32 36 28 22 32 8 M31 30 C26 22 24 14 26 4 M33 38 C44 34 56 30 66 20 M44 34 C44 22 42 12 40 2 M52 30.6 C54 20 53 12 51 4 M59 26 C62 18 62 12 61 6 M66 20 C68 16 69 12 69 8 M38 44 C42 42 48 42 54 44"
    out = path(rack, "none", stroke=horn_dk, sw=5, cap="round", join="round") + path(rack, "none", stroke=antler, sw=3.4, cap="round", join="round")
    out += path("M26 52 C18 44 8 42 2 44 C4 52 14 60 26 60 Z", "#f1ece2", stroke=dk, sw=2) + path("M6 46 C12 48 18 52 24 56", "none", stroke=dk, sw=1)
    out += path("M28 48 C34 44 42 45 50 50 L70 60 C75 63 76 68 72 70 L60 73 C54 74 49 77 46 82 C43 88 40 94 36 98 L30 94 L26 97 L20 88 L14 86 L10 78 L2 76 C10 72 16 66 20 60 C22 55 24 51 28 48 Z", c, stroke=dk, sw=1, join="round")
    out += path("M34 47 C42 46 50 50 58 55 L70 61 C74 63 75 66 73 68 L62 65 C52 62 42 58 34 47 Z", dk) + path("M72 70 L60 73 C54 74 49 77 46 82 C44 78 46 72 52 69 C58 67 66 68 72 70 Z", buff) + path("M46 82 C43 88 40 94 36 98 L34 92 C38 86 40 80 42 76 Z", buff)
    return out + path("M70 60.6 C75 62 77 66 74 69 L69 67 Z", "#0d0b0a") + circle(47, 56, 2.2, "#0d0b0a", stroke="#c9a552", sw=.9) + circle(47.6, 55.4, .6, "#ffffff") + path("M57 71 C62 69 67 69 72 69.4", "none", stroke=dk, sw=1) + path("M24 66 C22 74 24 82 28 90 M31 64 C29 72 30 80 33 86", "none", stroke="#7a4e3a", sw=1)


def buck_standing(c="#7d6a55", dk="#3a2f25", hi="#a8957c", antler="#4a3c2e"):
    """A whitetail buck standing, head up, looking right; 74 wide, 96 tall."""
    out = path("M52 24 C44 20 42 10 45 0 M43 10 C40 8 38 4 38 0 M56 23 C66 20 71 10 69 0 M70 9 C73 7 74 4 74 1 M46 16 C50 14 51 9 50.4 5 M66 16 C63 13 62 9 62.4 5", "none", stroke=antler, sw=2, cap="round")
    out += path("M46 28 C42 25 39 25 38 27 C40 31 44 32 47 32 Z M60 26 C64 23 68 23 69 25 C67 29 63 31 60 31 Z", c, stroke=dk, sw=.8)
    leg = "M8 60 L8 74 L5 94 L9 94 L13 76 L17 62 Z M16 62 L19 78 L18 95 L22 95 L24 76 L24 62 Z M42 60 L44 78 L43 95 L47 95 L49 78 L50 58 Z M50 56 L54 74 L55 93 L59 93 L58 72 L56 54 Z"
    out += path(leg, c, stroke=dk, sw=.8, join="round")
    out += path("M4 50 C6 42 14 38 24 38 C34 40 40 40 44 36 C46 34 46 30 47 27 C49 22 56 21 59 25 L62 34 C61 37 58 38 56 37 C57 44 58 52 55 59 C50 65 40 64 32 63 C24 64 14 65 8 62 C4 58 3 54 4 50 Z", c, stroke=dk, sw=.9, join="round")
    out += path("M4 50 C2 54 2 60 4 63 L8 58 Z", "#f0eadd", stroke=dk, sw=.6) + path("M10 44 C20 41 32 43 42 42 M9 50 C18 47 28 48 38 48", "none", stroke=hi, sw=1.6, opacity=.8) + path("M52 38 C54 44 54 50 52 56 C49 52 48 44 49 39 Z", hi) + path("M57 31 L62 34 C61 37 58 38 56 37 Z", "#241c16")
    return out + circle(55, 27.6, 1.1, "#16110d")


def wood_duck_head(green="#2f4a3c", dk="#141518", red="#d23a2c", eye="#8a2420"):
    """A drake wood duck's crested head in ink, bill to the right; 70 wide, 52 tall."""
    out = path("M2 46 C6 38 2 28 6 18 C12 6 26 0 38 2 C48 4 54 10 57 18 L66 32 L70 37 L68 40 L60 36 L50 33 C46 36 44 38 40 40 L52 49 C44 48 34 46 26 46 C16 46 8 48 2 46 Z", dk)
    out += path("M10 38 C10 24 18 10 34 6 M7 40 C8 32 6 26 10 18", "none", stroke="#ffffff", sw=1.6) + path("M27 12 C35 6 46 8 51 16 C46 12 36 12 27 12 Z M14 18 C18 12 22 10 26 9 C20 16 16 24 15 34 C12 28 12 22 14 18 Z", green)
    out += path("M23 22 C20 30 24 38 32 40 C27 40 20 42 14 40 C20 46 32 44 46 47 C40 42 34 40 36 36 C40 36 44 34 46 31 C40 34 28 34 23 22 Z", "#ffffff")
    out += circle(36, 18, 3.4, eye, stroke="#ffffff", sw=.8) + circle(36.4, 18, 1.6, "#0b0b0c")
    return out + path("M51 17 C55 21 60 28 66 34 L60 36 C56 34 53 32 50 32 C52 27 52 22 51 17 Z", red) + path("M54 24 L61 34 L57 34 Z", "#ffffff") + path("M66 32 L70 37 L68 40 L64 37 Z", dk)


def canvasback(c="#6b3a26", hi="#a8683c", dk="#241a16", bill="#4a4d4c"):
    """A duck's head and shoulder calling, bill open to the right; 68 wide, 40 tall."""
    out = path("M2 40 C-2 22 6 8 22 3 C32 -1 42 1 47 8 L66 22 L62 23.6 L46 18 C44 19 42 20 40 19 L62 38 L56 39 L32 27 C28 30 22 34 19 40 Z", c, stroke=dk, sw=1, join="round")
    out += path("M47 8 L66 22 L62 23.6 L46 18 C43 14 44 10 47 8 Z", bill, stroke=dk, sw=.8) + path("M40 19 L62 38 L56 39 L32 27 C36 26 39 23 40 19 Z", bill, stroke=dk, sw=.8) + path("M28 4 C36 2 42 4 45 9 C40 9 32 10 28 14 Z", "#c9a45a")
    return out + path("M8 32 C8 22 14 12 24 8 M13 34 C14 26 19 18 27 14", "none", stroke=hi, sw=1.8) + circle(34, 9.4, 1.9, "#e0b83a", stroke=dk, sw=.8) + circle(34.3, 9.4, .9, dk)


def tiger_portrait(o="#d9822e", k="#4a4a5c", w="#fdfbf6"):
    """A tiger sitting square to the front, in clean lines; 40 wide, 68 tall."""
    half = path("M20 4 C24 3 28 3 31 5 C34 2 38 4 37 9 C36 11 35 12 34 12 C36 18 36 26 33 31 C38 40 40 54 40 68 L20 68 Z", w) + path("M31 5 C34 2 38 4 37 9 L34 12 Z", o)
    half += path("M20 6 C24 6 28 7 30 11 L24 14 L22 22 L20 22 Z", o) + path("M31 9 L34 14 L33 18 L30 13 Z M34.6 20 L32 22 L34 26 Z M33 30 C37 40 39 54 39.4 68 L34 68 C35 54 34 42 31 33 Z", o) + path("M20 15 L20 28 L24 25 L25 17 Z", "#f6d9b0")
    half += path("M20 5 C25 4 29 5 31 6 C32 10 35 13 35.4 18 C36 24 34 29 31 31 C28 34 24 34 20 34", "none", stroke=k, sw=1) + path("M35 6 C34 5 32.6 5.4 32.4 7.4 C33.4 8.6 34.4 9 35 8.6 Z", k)
    half += path("M25 18 C27 16.6 30 17 31 19 C29 20.6 26.4 20.4 25 18 Z", k) + path("M20 27 L23.4 25 L22 28.6 L20 29.6 Z", "#c85a4a") + path("M20 30 C22 33 26 33 28 30 M24 11 L28 9 M22 8.6 L26 6", "none", stroke=k, sw=1.2)
    half += "".join(path(f"M20 {y} C{25 + i} {y - 1} {30 + i} {y - 5} {33 + i * .9:.1f} {y - 10} L{33.8 + i * .9:.1f} {y - 6.4:.1f} C{31 + i} {y - 1} {25 + i} {y + 3} 20 {y + 3.4:.1f} Z", k) for i, y in enumerate((46, 53, 60, 67)))
    return half + g(half, 40, 0, -1, sy=1)


# ------------------------------------------------------------------ plants

def daisies(petal="#e6cf3c", eye="#6a4a1c", stem="#5c6f2c", dk="#33421a"):
    """A bunch of yellow coneflowers; 64 wide, 84 tall."""
    heads = ((16, 8, 8), (32, 14, 7), (47, 18, 7.4), (8, 28, 7), (24, 28, 7), (40, 32, 7), (56, 32, 7), (50, 56, 6))
    out = "".join(path(f"M{x} {y} C{x + (30 - x) * .3:.1f} {y + 22} {30 + (x - 30) * .24:.1f} 60 {30 + (x - 30) * .16:.1f} 82", "none", stroke=stem, sw=1.8) for x, y, _ in heads)
    r = random.Random(5)
    out += "".join(g(path("M0 0 C-3 -8 -3 -18 0 -28 C3 -18 3 -8 0 0 Z", stem, stroke=dk, sw=.5), 30 + r.uniform(-9, 9), 82, r.uniform(.7, 1.1), rotate=r.uniform(-34, 34)) for _ in range(14))
    for x, y, q in heads:
        out += "".join(g(path(f"M-1.7 -1 L-2 {-q} L0 {-q - .8:.1f} L2 {-q} L1.7 -1 Z", petal, stroke="#a88a1c", sw=.4), x, y, rotate=a) for a in range(0, 360, 30)) + circle(x, y, q * .36, eye) + circle(x - .6, y - .6, q * .12, "#a87a34")
    return out


def pine_and_oak(needle="#3f6a4a", oak="#d85a34", dk="#7a2a18", cone="#6a4a34"):
    """A tuft of longleaf needles behind an orange oak leaf; 58 wide, 96 tall."""
    r = random.Random(3)
    out = ""
    for a in range(-150, 151, 5):
        q = r.uniform(30, 38) * (1 - .18 * abs(a) / 150)
        t = math.radians(a)
        x, y = 28 + q * math.sin(t) * .82, 40 - q * math.cos(t)
        out += line(28, 46, round(x, 1), round(y, 1), needle if a % 10 else "#6f9a78", .9, .9)
    out += path("M28 34 L25 92", "none", stroke="#5a3f2a", sw=2.4)
    leaf = "M0 0 C-3 -5 -8 -5 -12 -8 C-9 -11 -7 -12 -6 -15 C-10 -16 -14 -19 -16 -22 C-11 -24 -8 -25 -6 -28 C-9 -31 -11 -35 -11 -39 C-7 -38 -4 -40 -3 -44 L0 -54 L3 -44 C4 -40 8 -39 12 -40 C11 -35 9 -31 6 -28 C9 -25 12 -24 17 -23 C14 -19 10 -16 6 -15 C7 -12 9 -11 13 -9 C8 -5 3 -5 0 0 Z"
    out += g(path(leaf, oak, stroke=dk, sw=.8) + path("M0 10 L0 -48 M0 -10 L-8 -9 M0 -10 L8 -10 M0 -22 L-11 -22 M0 -22 L12 -23 M0 -34 L-7 -37 M0 -34 L8 -38", "none", stroke=dk, sw=.9), 30, 86, .94, rotate=28)
    return out + "".join(ellipse(x, y, 4, 5.2, cone, stroke="#3a2618", sw=.8) + path(f"M{x - 3} {y - 2} l6 3 M{x + 3} {y - 2} l-6 3", "none", stroke="#3a2618", sw=.6) for x, y in ((17, 80), (22, 90)))


def sprout(green="#2f8a4c", dk="#1c5a30", soil="#b87a44"):
    """Two leaves rising from tilled ground under a blue sky, for a round badge
    of radius 32 about the origin."""
    out = path("M-40 14 C-20 4 10 -2 40 -14 L40 40 L-40 40 Z", soil) + path("M-40 24 C-16 14 12 8 40 0 M-36 34 C-12 24 14 18 40 12", "none", stroke="#8f5a2e", sw=1)
    big = "M2 26 C-4 12 4 -6 32 -14 C34 4 24 22 2 26 Z"
    return out + path(big, green, stroke=dk, sw=.8) + path("M2 26 C10 12 18 0 28 -10 M10 14 L22 10 M14 6 L16 -4", "none", stroke="#a8d8b0", sw=1.2) + path("M0 27 C-4 16 -16 10 -30 14 C-26 24 -14 30 0 27 Z", green, stroke=dk, sw=.8) + path("M0 27 C-8 20 -18 16 -28 15", "none", stroke="#a8d8b0", sw=1)


# ------------------------------------------------------------------ on the land

def cattle_drive(c="#1d1c22"):
    """A rider on a horse beside a cow and calf, in silhouette; 72 wide, 78 tall."""
    rider = path("M30 0 C33 0 34 2 33.6 4 L37 5 L25 5 L27.4 4 C27 2 28 0 30 0 Z", c) + circle(30.4, 7, 2.6, c) + path("M26 10 C29 9 33 9 35 11 L36 20 L38 24 L36 34 L33 34 L33 25 L27 24 C25 20 25 14 26 10 Z", c)
    horse = path("M10 26 C14 22 26 22 36 24 C40 22 42 18 44 14 L46 12 L47 15 C50 17 53 21 54 25 L51 27 L46 25 C45 30 42 36 40 38 L40 46 L36 46 L36 40 C28 41 20 41 16 39 L15 46 L11 46 L12 38 C8 34 8 28 10 26 Z M10 27 C6 30 6 36 7 42 C4 38 4 30 8 26 Z", c)
    cow = path("M4 43 C8 39 26 40 40 40 C45 39 49 37 52 35 L48 32 L53 33 C54 31.6 57 31.6 58 33 L62 31 L59.6 35 C61 39 63 43 62.6 46 C61 48.6 58 48.6 56 47 C53 50 49 54 47 58 L47 74 L43 74 L41.6 60 L38 60 L38 74 L34 74 L33 59 C26 61 18 61 13 59 L14 74 L10 74 L8 60 L7 74 L4 74 L3 56 C1 50 1 46 4 43 Z M3 44 C0 48 -1 56 0 62 L2 62 C1 56 2 50 5 46 Z", c)
    calf = path("M53 60 C57 57 65 57 70 59 L72.6 63 L73 75 L70.6 75 L69 66 L65.6 66 L65 75 L62.6 75 L62 66 L59 65 L58 75 L55.6 75 L54.6 66 C53 69 51 71 49 71 L46.6 69.6 L48 65 L46 63 L49.6 62.6 C50.6 61.6 52 60.6 53 60 Z M72 61 L74.6 70 L73 70 Z", c)
    return horse + rider + cow + calf


def log_truck(red="#a8323a", dk="#2a2a30", grey="#6a6d74", tree="#3f6a4c"):
    """A loaded log truck from behind beside a tall fir; 78 wide, 72 tall."""
    out = path("M20 0 L14 14 L17 13 L10 28 L14 27 L4 46 L36 46 L27 27 L30 28 L23 13 L26 14 Z", tree, stroke="#22402c", sw=.8, join="round") + path("M20 8 L17 16 M20 8 L23 16 M19 22 L14 32 M21 22 L27 32 M17 36 L12 43 M22 36 L28 43", "none", stroke="#8ab095", sw=.7)
    logs = [(48, 30, 6), (58, 27, 6), (68, 30, 6), (43, 40, 6), (54, 38, 6), (65, 40, 6), (73, 41, 5), (47, 50, 6), (58, 49, 6), (69, 51, 6)]
    out += path("M38 24 L38 58 L78 58 L78 26", "none", stroke=dk, sw=2.4) + "".join(circle(x, y, r, "#b7a58c", stroke=dk, sw=1) + circle(x, y, r * .55, "none", stroke="#7a6a54", sw=.8) + circle(x, y, .8, "#7a6a54") for x, y, r in logs)
    out += path("M4 58 C4 44 8 38 14 38 L34 38 C40 38 42 44 42 58 L42 64 L4 64 Z", red, stroke=dk, sw=1.2) + path("M10 42 L36 42 L38 51 L8 51 Z", "#cfd8de", stroke=dk, sw=1) + path("M23 42 L23 51", "none", stroke=dk, sw=.8)
    out += rect(2, 62, 42, 4, grey, 1, stroke=dk, sw=.8) + rect(15, 54, 16, 8, "#3a3a42", 1) + path("M17 56 L29 56 M17 58 L29 58 M17 60 L29 60", "none", stroke="#9aa0a8", sw=.8) + circle(9, 57, 2.4, "#f4e8b0", stroke=dk, sw=.7) + circle(37, 57, 2.4, "#f4e8b0", stroke=dk, sw=.7)
    return out + rect(4, 65, 8, 7, dk, 2) + rect(34, 65, 8, 7, dk, 2) + rect(46, 60, 7, 11, dk, 2) + rect(66, 60, 7, 11, dk, 2)


def potato_barrel(o="#d9772b", dk="#241a14", wood="#6a4a34"):
    """A tipped barrel spilling sweet potatoes; 56 wide, 36 tall."""
    out = path("M24 2 C34 -1 48 2 55 6 C57 12 55 20 51 25 C42 26 32 22 26 18 Z", wood, stroke=dk, sw=1.2) + path("M28 5 L50 10 M27 10 L52 15 M28 15 L51 20", "none", stroke="#3a281c", sw=.9) + path("M39 1 C42 8 41 16 37 23 M48 3 C51 10 50 18 46 25", "none", stroke="#c3c8cc", sw=1.8)
    out += ellipse(24, 11, 7, 10, "#17110d", rotate=14, stroke=wood, sw=1.6)
    for x, y, r, s in ((18, 14, -20, 1), (26, 16, 20, 1), (12, 20, 10, 1), (22, 21, -12, 1.05), (33, 23, 14, 1), (6, 26, -16, .9), (16, 27, 14, 1.05), (28, 28, -10, 1.05), (39, 29, 10, .9), (22, 33, 6, .95), (11, 32, -8, .8), (34, 33, -4, .8)):
        out += g(path("M-9 0 C-6 -4.6 4 -5 9 -.6 L11 0 L9 1 C4 4.6 -6 4 -9 0 Z", o, stroke=dk, sw=.8) + path("M-3 -2 l2.4 1 M2 1.4 l2.4 -.8", "none", stroke="#7a3a10", sw=.7), x, y, s, rotate=r)
    return out


def lighthouse_iron(w="#fbfaf6", dk="#5a5f68"):
    """Biloxi's white cast-iron light; 16 wide, 56 tall."""
    return path("M4 14 L12 14 L14 56 L2 56 Z", w, stroke=dk, sw=.8) + path("M4 26 L12.6 26 M3.4 38 L13 38", "none", stroke="#c3c8ce", sw=.8) + rect(2, 11, 12, 3, dk, .6) + rect(4.6, 5, 6.8, 6, "#d9dfe4", stroke=dk, sw=.8) + path("M3.6 5 L8 0 L12.4 5 Z", dk) + path("M8 5 L8 11", "none", stroke=dk, sw=.7) + rect(7, 30, 2, 4, dk)


def pelican_flat(c="#b3a7a6", w="#ffffff"):
    """A great pelican's head and folded neck, bill down to the left, in one flat
    colour; 118 wide, 92 tall."""
    return path("M94 2 C108 2 118 14 114 30 C110 46 94 52 90 66 C88 76 92 84 100 92 L60 92 C54 76 58 60 70 48 C78 40 86 36 86 28 C80 24 70 26 62 30 L2 50 L0 47 L56 18 C66 8 80 2 94 2 Z", c) + path("M56 24 C64 18 74 15 82 17 M60 27 C68 23 76 21 84 23", "none", stroke=w, sw=1.6) + circle(94, 14, 2.6, w)


def turtle_side(c="#3f5f74", w="#ffffff", dk="#234a62"):
    """A green turtle swimming right, in blue line and wash; 92 wide, 56 tall."""
    out = path("M20 24 C10 26 4 30 0 34 C8 36 18 34 26 30 Z", w, stroke=dk, sw=1.2)
    out += path("M40 34 C34 42 22 50 10 54 C16 58 30 56 42 48 C48 44 52 38 52 34 Z", w, stroke=dk, sw=1.3) + path("M16 53 l4 -4 M22 51 l4 -5 M28 49 l4 -6 M34 46 l4 -6 M40 42 l4 -5 M20 55 l5 -3 M28 53 l5 -4 M36 50 l5 -5", "none", stroke=dk, sw=1.1)
    out += path("M70 32 C74 38 80 42 86 44 C84 48 76 46 68 40 Z", w, stroke=dk, sw=1.2) + path("M72 38 l3 -2 M76 42 l3 -2", "none", stroke=dk, sw=1)
    out += path("M12 26 C20 10 38 2 52 4 C64 6 72 14 74 22 C60 34 30 36 12 26 Z", c, stroke=dk, sw=1.4) + path("M24 13 L36 10 L40 17 L30 21 L21 19 Z M40 8 L52 7 L56 14 L46 18 Z M58 9 L66 13 L66 20 L59 17 Z M18 23 L30 24 L40 21 L50 22 L60 20", "none", stroke=w, sw=1.5)
    out += path("M68 18 C74 12 86 12 91 18 C93 23 90 28 84 29 C78 32 72 30 69 28 Z", w, stroke=dk, sw=1.3) + path("M72 17 l4 2 l4 -4 l4 3 l4 -2 M73 22 l4 1 l3 -3 l4 3 M76 27 l4 -2", "none", stroke=dk, sw=1)
    return out + circle(85, 20, 1.6, dk) + path("M91 23 C88 25 86 25 83 24", "none", stroke=dk, sw=1)


def dolphin_upright(c="#5f7f92", w="#ffffff", dk="#234a62"):
    """A dolphin standing out of the water, smiling to the right; 44 wide, 62 tall."""
    out = path("M0 62 C4 46 12 36 13 23 C14 9 22 0 32 1 C39 2 43 7 43 13 C47 14 54 17 57 21 C57 25 52 26 47 25.6 C44 27 42 28 40 30 C39 36 38 42 38 50 L37 62 Z", w, stroke=dk, sw=1.4, join="round")
    out += path("M0 62 C4 46 12 36 13 23 C14 9 22 0 32 1 C39 2 43 7 43 13 C38 9 33 9 29 12 C24 17 24 26 22 34 C19 44 12 50 11 62 Z", c)
    out += path("M36 34 C43 38 47 46 46 57 C40 54 36 48 34 42 Z", c, stroke=dk, sw=1.2) + path("M14 40 C8 45 4 53 5 61 C12 57 18 50 21 45 Z", "#3f5f74", stroke=dk, sw=1.2)
    return out + circle(35, 14.6, 1.9, dk) + circle(35.6, 14, .6, w) + path("M56 21.4 C50 22.6 44 22 40 20 M43 13 C41 15 41 17 42 18.6", "none", stroke=dk, sw=1.1) + path("M27 26 q4 2 8 1 M25 33 q5 2 10 1 M23 40 q4 2 9 1", "none", stroke="#9db3c0", sw=.9)


def maple_canopy(cols=("#c8502c", "#d9763a", "#b8402a"), seed=4, w=60, h=34, n=60):
    r = random.Random(seed)
    out = ""
    for _ in range(n):
        x, y = r.gauss(w / 2, w / 4.4), r.gauss(h / 2, h / 4.4)
        q = r.uniform(1.8, 4.4)
        pts = " L".join(f"{x + q * r.uniform(.5, 1.1) * math.cos(a):.1f} {y + q * r.uniform(.5, 1.1) * math.sin(a):.1f}" for a in [i * math.pi / 3.5 for i in range(7)])
        out += path(f"M{pts} Z", cols[r.randrange(len(cols))], round(r.uniform(.6, .95), 2))
    return out


__all__ = [n for n in dir() if not n.startswith("_") and n not in ("both", "circle", "ellipse", "g", "line", "math", "path", "random", "rect")]
