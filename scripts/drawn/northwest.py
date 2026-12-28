"""Scenery, animals and figures shared by the northwestern states' modules
(mt*.py, idaho*.py, wa*.py). Animals are drawn from their own top left corner in
the box named on the function, facing right unless it says otherwise; put()
sets one down by its centre."""

import math
import random

from kit import circle, ellipse, g, path, rect, star

INK, WHITE = "#17171b", "#ffffff"

# Montana's border from the northwest corner, clockwise, in hundredths of the box
_MT = [(0, 0), (100, 0), (100, 86), (42, 86), (42, 95.5), (38.6, 92.4), (37.4, 95.4), (34, 94), (31, 95.4), (27, 100), (25.4, 98.6), (24, 94), (22.6, 88), (21.4, 84.8), (18.6, 77), (17, 73.6), (15.4, 77.4), (13, 75),
       (12.4, 73), (14.2, 66.6), (12.8, 58), (13.4, 50.4), (11.6, 48), (8.4, 45.6), (5.6, 38), (3, 32.6), (2.4, 28), (0, 23)]
WEST = 4                                                 # _MT[WEST:] is the ragged side


def montana(x, y, w, h, fill="none", **kw):
    """The state's outline filling the box."""
    return path("M" + "L".join(f"{x + a * w / 100:.1f} {y + b * h / 100:.1f}" for a, b in _MT) + "Z", fill, join="round", **kw)


def border(x, y, w, h, c, sw=2, top=None, foot=None, west=True, right=True, lead=None):
    """The outline as an open line, broken from top[0] to top[1] for the state's
    name and from foot[0] to foot[1] for a slogan."""
    p = lambda a, b: (x + a * w / 100, y + b * h / 100)
    f = lambda pts: "M" + "L".join(f"{a:.1f} {b:.1f}" for a, b in pts)
    ragged = [p(*q) for q in _MT[WEST:]] + [p(0, 0)]
    base = y + .86 * h
    left = [(x + .42 * w, base)] + ragged
    d = ""
    if foot:
        d += f([(foot[0], base)] + left[0 if foot[0] > x + .42 * w else 1:]) if west else ""
    else:
        d += f([(x + w, base)] + left) if west else ""
    if top:
        d += f"L{top[0]:.1f} {y:.1f}" + (f([(top[1], y), (x + w, y), (x + w, base), (foot[1] if foot else x + w, base)]) if right else "")
    else:
        d += f"L{x + w:.1f} {y:.1f}V{base:.1f}" + (f"H{foot[1]:.1f}" if foot else "")
    return path(d, "none", stroke=c, sw=sw, cap="round", join="round")


def put(art, box, cx, cy, w=None, h=None, flip=False, rotate=None, opacity=None):
    bx, by, bw, bh = box
    s = w / bw if w else h / bh
    return g(g(art, round(-bx - bw / 2, 1), round(-by - bh / 2, 1)), cx, cy, round(-s if flip else s, 3), round(s, 3), rotate, opacity)


# ------------------------------------------------------------------ scenery

def crest(x0, x1, base, top, n, seed, jag=.45):
    """The points of a range's skyline from x0 to x1."""
    r, pts = random.Random(seed), []
    st = (x1 - x0) / n
    for i in range(n + 1):
        hi = i % 2 == 1
        y = base - (base - top) * (r.uniform(1 - jag, 1) if hi else r.uniform(.12, .5))
        pts.append((x0 + st * i + (r.uniform(-.3, .3) * st if 0 < i < n else 0), y))
    return pts


def peaks(x0, x1, base, top, n, seed, fill, snow=None, shade=None, floor=150, jag=.45, o=None):
    """A range of peaks; `shade` darkens the right-hand slopes, `snow` whitens the tops."""
    p = crest(x0, x1, base, top, n, seed, jag)
    out = path(f"M{x0} {floor}" + "".join(f"L{a:.1f} {b:.1f}" for a, b in p) + f"L{x1} {floor}Z", fill)
    r = random.Random(seed + 7)
    for i in range(1, len(p) - 1):
        (a, b), (c, d), (e, f) = p[i - 1], p[i], p[i + 1]
        if d < b and d < f:
            if shade:
                t = r.uniform(.5, .7)
                out += path(f"M{c:.1f} {d:.1f}L{e:.1f} {f:.1f}L{c + (e - c) * .55:.1f} {f + 6:.1f}L{c + 1:.1f} {d + (f - d) * t:.1f}Z", shade)
            if snow:
                t = r.uniform(.34, .5)
                lx, ly, rx, ry = c + (a - c) * t, d + (b - d) * t, c + (e - c) * t, d + (f - d) * t
                m = (ly + ry) / 2
                out += path(f"M{lx:.1f} {ly:.1f}L{c:.1f} {d:.1f}L{rx:.1f} {ry:.1f}L{c + (rx - c) * .5:.1f} {m - 2:.1f}L{c + 1:.1f} {m + 3:.1f}L{c + (lx - c) * .5:.1f} {m - 1:.1f}Z", snow)
    return g(out, opacity=o) if o else out


def spires(x0, x1, base, lo, hi, c, step=6, seed=3, floor=None, o=None):
    """A dense row of conifers from x0 to x1 with their feet at `base`."""
    r, d, x = random.Random(seed), "", x0
    while x < x1:
        h, w = r.uniform(lo, hi), step * r.uniform(.7, 1.1)
        y = base - h
        d += f"M{x:.1f} {y:.1f}"
        for t, q in ((.3, .3), (.34, .14), (.6, .55), (.64, .3), (1, .85)):
            d += f"L{x + w * q:.1f} {y + h * t:.1f}"
        for t, q in ((1, .85), (.64, .3), (.6, .55), (.34, .14), (.3, .3)):
            d += f"L{x - w * q:.1f} {y + h * t:.1f}"
        d += "Z"
        x += step * r.uniform(.55, 1)
    if floor:
        d += f"M{x0} {base - 1}H{x1}V{floor}H{x0}Z"
    return path(d, c, o)


def conifer(x, base, h, c, dk=None):
    """One full spruce with drooping boughs."""
    d = f"M{x} {base - h}"
    n = 6
    for sgn in (1, -1):
        rng = range(1, n + 1) if sgn > 0 else range(n, 0, -1)
        for i in rng:
            y, w = base - h + h * .92 * i / n, h * .27 * (i / n) ** .8
            a = (f"L{x + sgn * w:.1f} {y:.1f}", f"L{x + sgn * w * .45:.1f} {y - 1:.1f}")
            d += a[0] + a[1] if sgn > 0 else a[1] + a[0]
    return path(f"M{x - 1} {base - 4}h2V{base}h-2Z", dk or c) + path(d + "Z", c)


def topo(c, sw=.6, seed=1, spots=((60, 40), (170, 110), (260, 50)), rings=9, gap=9, o=None):
    """Contour lines looping round a few high points."""
    r, d = random.Random(seed), ""
    for cx, cy in spots:
        ph = [r.uniform(0, 6.3) for _ in range(3)]
        for i in range(1, rings + 1):
            pts = []
            for a in range(0, 360, 24):
                t = math.radians(a)
                q = i * gap * (1 + .22 * math.sin(2 * t + ph[0]) + .16 * math.sin(3 * t + ph[1] + i * .12) + .08 * math.sin(5 * t + ph[2]))
                pts.append((cx + q * math.cos(t) * 1.25, cy + q * math.sin(t) * .85))
            m = [((pts[j][0] + pts[j - 1][0]) / 2, (pts[j][1] + pts[j - 1][1]) / 2) for j in range(len(pts))]
            d += f"M{m[0][0]:.0f} {m[0][1]:.0f}" + "".join(f"Q{pts[j][0]:.0f} {pts[j][1]:.0f} {m[(j + 1) % len(m)][0]:.0f} {m[(j + 1) % len(m)][1]:.0f}" for j in range(len(pts)))
    return path(d, "none", o, stroke=c, sw=sw)


def flag(x, y, w, h, red, white, blue, stars=WHITE, n=(6, 5), canton=.42, r=None, bars=13, o=None):
    """A flat stars and stripes; bars of None are left out."""
    s = h / bars
    out = rect(x, y, w, h, white) if white else ""
    out += "".join(rect(x, round(y + i * s, 2), w, round(s, 2), red) for i in range(0, bars, 2))
    cw, ch = w * canton, s * (7 if bars == 13 else 5)
    out += rect(x, y, round(cw, 1), round(ch, 1), blue)
    r = r or min(cw / n[0], ch / n[1]) * .36
    out += "".join(star(round(x + cw * (i + .5 + (.25 if j % 2 else -.25)) / n[0], 1), round(y + ch * (j + .5) / n[1], 1), r, stars) for j in range(n[1]) for i in range(n[0] - (j % 2)))
    return g(out, opacity=o) if o else out


def stars(n, x0, y0, x1, y1, c=WHITE, seed=1, r=(.4, 1.1)):
    q = random.Random(seed)
    return "".join(circle(round(q.uniform(x0, x1), 1), round(q.uniform(y0, y1), 1), round(q.uniform(*r), 1), c) for _ in range(n))


def river(pts, w0, w1, c, dk=None):
    """A winding stream through (x, y) points, w0 wide at the first and w1 at the last."""
    L, R, n = [], [], len(pts) - 1
    for i, (x, y) in enumerate(pts):
        w = (w0 + (w1 - w0) * (i / n) ** 1.6) / 2
        L.append((x - w, y)), R.append((x + w, y))
    f = lambda q: "".join(f"C{a[0]:.1f} {(a[1] + b[1]) / 2:.1f} {b[0]:.1f} {(a[1] + b[1]) / 2:.1f} {b[0]:.1f} {b[1]:.1f}" for a, b in zip(q, q[1:]))
    R.reverse()
    return path(f"M{L[0][0]:.1f} {L[0][1]:.1f}" + f(L) + f"L{R[0][0]:.1f} {R[0][1]:.1f}" + f(R) + "Z", c, stroke=dk, sw=.8 if dk else None)


def meadow(x0, x1, y, c, seed=1, h=7, n=60, sw=.8):
    q = random.Random(seed)
    return path("".join(f"M{q.uniform(x0, x1):.0f} {y + q.uniform(-2, 3):.0f}q{q.uniform(-2, 2):.1f} {-h * .6:.1f} {q.uniform(-3, 3):.1f} {-h * q.uniform(.7, 1.2):.1f}" for _ in range(n)), "none", stroke=c, sw=sw, cap="round")


def blooms(n, x0, y0, x1, y1, cols, seed=1, r=(1.2, 2.4)):
    q = random.Random(seed)
    return "".join(circle(round(q.uniform(x0, x1), 1), round(q.uniform(y0, y1), 1), round(q.uniform(*r), 1), q.choice(cols)) for _ in range(n))


def clouds(spots, c=WHITE, o=.9):
    return g("".join(ellipse(x, y, r, round(r * .5, 1), c) + ellipse(x - r * .6, y + r * .2, round(r * .6, 1), round(r * .3, 1), c) + ellipse(x + r * .65, y + r * .18, round(r * .7, 1), round(r * .32, 1), c) for x, y, r in spots), opacity=o)


# ------------------------------------------------------------------ animals

BULL = (4, -4, 94, 104)


def bull(c=INK, hi=None, rack=None, mane=None):
    """A bull elk standing, head up; 94 wide, 104 tall."""
    o = path("M56 68L60 98H55L50 70ZM32 66L36 98H31L26 72Z", hi or c)
    o += path("M8 52C10 44 22 45 34 46C46 47 54 45 60 41C66 36 70 30 74 24L83 21L95 30L97 35L93 38L85 37C83 47 78 57 73 63L71 98H65L63 71C52 73 40 72 30 69L24 80L27 98H21L15 79C10 70 6 62 8 52Z", c)
    if mane:
        o += path("M60 41C66 36 70 30 74 24L84 34C83 47 78 57 73 63C66 60 60 52 60 41Z", mane)
    return o + path("M78 24C74 13 62 7 46 11M75 17L80 2M68 11L71 -3M59 8L58 -4M50 10L42 3M79 23L91 13M78 20L87 7", "none", stroke=rack or c, sw=2.4, cap="round", join="round")


BISON = (0, 0, 100, 72)


def bison(c=INK, mane=None, horn=None):
    """A bison walking, head low; 100 wide, 72 tall."""
    o = path("M5 28C9 18 24 15 36 17C46 5 62 -1 74 6C85 11 91 21 94 33C97 43 95 52 89 57C86 62 80 61 77 55L73 58L73 72H67L64 58C61 58 59 57 57 56L56 72H50L47 55C40 56 34 54 29 51L28 72H22L20 56L17 72H11L13 47C8 42 4 36 5 28Z", c)
    o += path("M5 28C1 34 1 42 3 49L6 48C5 42 6 37 9 33Z", c)
    if mane:
        o += path("M50 12C60 0 76 2 84 12C91 20 96 34 95 44C94 54 88 62 82 60C76 56 72 60 66 58C56 50 48 28 50 12Z", mane)
    return o + path("M80 20C87 20 91 15 90 8C95 14 93 24 85 26Z", horn or c) + (circle(86, 34, 1.5, WHITE) if mane else "")


GRIZ = (3, 2, 97, 62)


def griz(c="#7a4a26", hi=None, dk=None, eye=True):
    """A humped grizzly walking; 97 wide, 62 tall."""
    dk = dk or c
    o = path("M36 44L34 63H46L48 47ZM70 42L74 63H86L82 40Z", dk)
    o += path("M4 32C4 16 18 11 34 13C42 3 56 1 66 10C70 6 76 5 80 9C86 11 90 17 93 23L99 29C101 34 97 37 90 36C85 41 80 43 75 43L74 63H61L58 47C49 51 38 50 31 48L27 63H14L15 48C8 46 4 40 4 32Z", c)
    if hi:
        o += path("M12 24C20 14 32 16 40 14C48 6 58 6 66 13C60 14 52 20 46 26C36 20 24 20 12 24ZM80 14C86 16 90 22 92 26C86 26 80 22 80 14Z", hi)
    return o + (circle(87, 21, 1.3, INK) + ellipse(98, 30, 2, 1.7, INK) if eye else "")


HOWL = (3, 0, 70, 100)


def howl(c=INK, hi=None):
    """A wolf sitting with its muzzle to the sky; 70 wide, 100 tall."""
    o = path("M30 98C18 100 8 96 3 87C12 90 20 88 25 82C22 70 28 58 34 48C40 40 44 32 45 24L42 12L51 18L70 0L73 4L62 24C62 38 66 52 63 68L66 98H56L53 78L47 98Z", c)
    return o + (path("M58 26C58 40 61 54 58 66L52 62C50 48 50 36 54 26ZM34 56C30 66 28 76 32 90L38 94C34 80 36 66 40 58Z", hi) if hi else "")


SKULL = (-34, -31, 68, 64)


def skull(c=WHITE, dk=INK, horn=None):
    """A bison skull from the front, about 0, 0; 68 wide, 64 tall."""
    h = path("M-10 -13C-22 -8 -30 -14 -29 -31C-39 -16 -33 0 -13 -1Z", horn or c)
    o = h + g(h, s=-1, sy=1)
    o += path("M-13 -13C-6 -18 6 -18 13 -13C15 -6 12 0 9 6L6 27C4 34 -4 34 -6 27L-9 6C-12 0 -15 -6 -13 -13Z", c)
    e = ellipse(-8, -2, 2.8, 3.8, dk, rotate=18) + path("M-1 14L-4 27L-1 25Z", dk)
    return o + e + g(e, s=-1, sy=1) + path("M0 -12V8", "none", stroke=dk, sw=.7)


LION = (0, 0, 60, 62)


def lion(c="#c08f5e", lt="#f2e6d4", dk="#3a2a20", eye="#c8a03a"):
    """A cougar's face, full on; 60 wide, 62 tall."""
    half = path("M30 6C22 4 16 8 13 12L4 6C1 12 3 20 8 24C4 34 8 46 16 52C20 58 25 62 30 62Z", c)
    half += path("M9 18L7 11L14 15Z", dk) + path("M30 38C22 36 16 42 18 50C21 56 26 60 30 60Z", lt) + path("M12 25C16 22 22 24 25 29L21 31C17 31 14 29 12 25Z", lt)
    half += path("M14 27C18 25 22 27 24 30C20 32 16 31 14 27Z", dk) + circle(19.5, 28.4, 1.9, eye) + circle(19.8, 28.4, .9, dk) + path("M18 48L6 46M18 51L7 53", "none", stroke=lt, sw=.6)
    return half + g(half, 60, 0, -1, 1) + path("M25 38C28 36 32 36 35 38L30 44Z", "#a8605a") + path("M30 44V49M30 49C27 52 24 52 22 50M30 49C33 52 36 52 38 50", "none", stroke=dk, sw=1.1)


WOLFACE = (0, 0, 60, 66)


def wolf_face(c="#8a8680", dk="#3a3836", lt="#e6e0d6", eye="#e0b030"):
    """A wolf's face, full on; 60 wide, 66 tall."""
    half = path("M30 10C25 8 20 9 16 12L8 0C4 8 4 18 6 24C0 32 2 42 6 46L12 46L16 56C20 62 26 66 30 66Z", c)
    half += path("M10 6L8 18L15 14Z", dk) + path("M30 34L22 36C14 38 10 42 12 46L18 56C22 62 27 65 30 65Z", lt) + path("M30 12C26 14 24 22 25 30L30 34Z", dk, .55)
    half += path("M13 28C17 25 22 28 24 32C19 33 15 32 13 28Z", dk) + circle(19.2, 29.6, 1.8, eye) + circle(19.4, 29.6, .8, INK)
    return half + g(half, 60, 0, -1, 1) + path("M24 50C27 47 33 47 36 50L30 56Z", INK) + path("M30 56V60M30 60C26 62 23 61 21 58M30 60C34 62 37 61 39 58", "none", stroke=INK, sw=1.1)


HORSE = (0, 0, 72, 96)


def horse(c="#a8622e", dk="#4a2a16", blaze=WHITE, mane=None, hi=None):
    """A horse's head and neck from the side; 72 wide, 96 tall."""
    m = mane or dk
    o = path("M4 96C2 70 8 40 22 22L26 8L33 16C40 18 45 24 48 32L68 56C72 62 70 69 64 70C58 72 52 69 48 64C42 62 38 60 35 57C38 70 44 84 48 96Z", c)
    if hi:
        o += path("M10 96C10 74 16 50 28 34C26 54 30 74 40 96Z", hi)
    o += path("M26 8L22 22C8 40 2 70 4 96L-4 92C-6 62 4 32 18 18Z", m) + path("M27 12C34 14 37 20 36 27L30 22Z", m)
    if blaze:
        o += path("M44 25L48 32L66 54L61 55L42 32Z", blaze)
    return o + ellipse(39, 32, 2, 2.6, INK) + circle(39.6, 31.2, .7, WHITE) + ellipse(64, 62, 1.7, 2.3, INK) + path("M62 68L53 64", "none", stroke=INK, sw=1)


COW = (0, 0, 60, 42)


def cow(c=INK, hi=None):
    """A beef cow standing; 60 wide, 42 tall."""
    return path("M2 10C10 5 36 7 44 6L50 1L51 4L58 8L60 14L55 18L50 17C49 24 46 28 44 29V42H40L39 30H16L14 42H10L9 28C5 24 3 20 3 14L1 26L0 25Z", c) + (path("M16 9C24 14 34 14 40 10L36 24H20Z", hi) if hi else "")


RIDER = (0, 0, 66, 76)


def rider(c=INK, hat=None, horse_c=None):
    """A cowhand on a standing horse, facing right; 66 wide, 76 tall."""
    h = horse_c or c
    o = path("M4 38C10 31 28 33 40 32C44 25 48 20 53 17L56 14L58 18L66 27L64 31L58 29C56 35 53 41 50 45V76H46L44 49H20L17 58L19 76H15L10 59C6 53 4 46 4 38ZM40 48L42 76H38L35 49ZM8 48L9 76H5L4 50Z", h)
    o += path("M4 38C0 44 0 54 2 62C6 56 6 48 8 42Z", h)
    o += path("M23 35L22 18C23 12 34 12 36 18L38 27L46 30L45 33L35 31L36 37L40 51L39 58L34 57L33 52L26 40Z", c)
    return o + circle(29.5, 8.4, 4.4, c) + path("M19 6C24 8 35 8 40 5C38 9 34 10 29 10C24 10 20 9 19 6ZM24 6L25 1C28 -1 32 -1 34 1L35 6Z", hat or c)


SKIER = (0, 0, 70, 70)


def skier(coat="#c8342c", legs="#2b2f3a", c=INK, ski="#e8b82e", skin="#e8c4a0"):
    """A skier crouched in a turn, going down to the right; 70 wide, 70 tall."""
    o = path("M8 50L68 68L70 65M2 42L56 60", "none", stroke=ski, sw=2, cap="round", join="round") + path("M30 24L6 34M48 27L64 48", "none", stroke=c, sw=1, cap="round")
    o += path("M20 34L36 36L42 44L38 57L31 55L33 46L20 42Z", legs) + path("M22 34L30 41L28 53L21 51L22 44L16 40Z", legs, .85)
    o += path("M16 36C16 26 24 18 36 14L44 18C46 24 40 32 36 37Z", coat) + path("M36 18L50 24L49 29L34 26Z", coat) + path("M20 53L32 56M30 57L42 61", "none", stroke=c, sw=4, cap="round")
    return o + circle(44, 11, 6, skin) + path("M37 11C37 3 48 1 51 8L44 9Z", c) + rect(45, 8.4, 6, 3, c, 1)


ANGLER = (0, 0, 54, 60)


def angler(c=INK, rod=True):
    """An angler with the rod up, facing right; 54 wide, 60 tall."""
    o = circle(16, 9, 5, c) + path("M7 7C12 9 21 9 26 6C23 3 20 2 16 2C12 2 9 4 7 7Z", c) + path("M10 15H20L23 24L31 21L32 24L22 30L21 36L23 60H17L15 42L12 60H6L8 34Z", c)
    return o + (path("M29 24L42 0C50 4 54 16 53 34", "none", stroke=c, sw=.9) if rod else "")


HUNTER = (0, 0, 40, 76)


def packer(c=INK, rack=True):
    """A hiker bent under a pack with antlers on it, facing left; 44 wide, 76 tall."""
    o = circle(14, 16, 5.6, c) + path("M6 14C9 9 18 8 21 13L7 16Z", c) + path("M10 24L20 22L24 30L22 46L26 60L26 76H20L18 60L14 52L10 62L6 76H1L4 58L8 44Z", c) + path("M21 20H36C40 28 40 42 36 48H24Z", c) + path("M12 28L4 38L7 41L15 34Z", c)
    return o + (path("M32 20C28 12 28 6 34 0M31 12L24 6M34 20C40 14 42 8 40 2M39 11L46 7M36 17L45 16", "none", stroke=c, sw=2, cap="round") if rack else "")


BONNET = (0, 0, 56, 84)


def bonnet(c="#6a4a30", feather=WHITE, tip=INK, band="#a8342c", robe="#8a5a34", skin="#a8704a"):
    """An unnamed man in a feathered war bonnet, in profile to the right; 56 wide, 84 tall."""
    o = path("M8 84C8 66 16 58 28 56L44 60C52 66 54 76 54 84Z", robe)
    o += "".join(g(path("M-2.6 0C-3.4 -12 -2 -22 0 -26C2 -22 3.4 -12 2.6 0Z", feather, stroke=c, sw=.5) + path("M-1.6 -19C-1 -23 -.4 -25 0 -26C.4 -25 1 -23 1.6 -19Z", tip), round(30 + 14 * math.cos(math.radians(a)), 1), round(30 + 14 * math.sin(math.radians(a)), 1), rotate=a + 90) for a in range(-60, -215, -16))
    o += "".join(g(path("M-2.4 0C-3 -10 -2 -18 0 -21C2 -18 3 -10 2.4 0Z", feather, stroke=c, sw=.5) + path("M-1.4 -16L0 -21L1.4 -16Z", tip), 17 - i * .6, 40 + i * 9, rotate=-106 - i * 6) for i in range(4))
    o += path("M20 34C18 24 28 20 38 22C42 24 43 28 43 31L48 39L44 41L44 46C43 50 39 50 36 50L36 60H22Z", skin) + path("M18 30C20 20 34 16 42 22L42 28C34 24 26 26 21 36Z", band)
    return o + path("M38 34H42M40 45H44", "none", stroke=c, sw=.9) + path("M22 36L20 62L25 62L27 38Z", c)


TRUCK = (0, 0, 84, 60)


def semi(c=WHITE, bg=INK):
    """A long-nosed truck cab from the front quarter, in line; 84 wide, 60 tall."""
    o = path("M4 50V18C4 12 8 10 14 10H36V50ZM36 24H62L78 28V50H36Z", bg, stroke=c, sw=1.8, join="round") + path("M20 14H34V26H20ZM42 28V46M50 28V46M58 28V46M66 29V46M36 36H78M8 10V2M40 24V6", "none", stroke=c, sw=1.4)
    return o + "".join(circle(x, 51, 7, bg, stroke=c, sw=2) + circle(x, 51, 2.4, c) for x in (14, 30, 66)) + rect(56, 47, 26, 5, c)


TREX = (0, 0, 110, 74)


def trex(c="#f2ddb0", dk="#5a4426"):
    """A tyrannosaur's skull, jaws apart, facing left; 110 wide, 74 tall."""
    o = path("M104 8C86 -2 60 0 44 10L10 20C2 24 0 34 4 40L20 42L52 40L70 46L92 44C104 36 110 20 104 8Z", c, stroke=dk, sw=1.2)
    o += path("M94 46L70 54L30 56L8 50C6 58 12 68 22 70L62 72C82 72 98 62 100 50Z", c, stroke=dk, sw=1.2)
    o += "".join(path(f"M{x} {41 + (i % 2)}l2.4 9l2.4 -9Z", WHITE, stroke=dk, sw=.6) for i, x in enumerate(range(8, 56, 6))) + "".join(path(f"M{x} 56l2 -7l2 7Z", WHITE, stroke=dk, sw=.6) for x in range(14, 60, 7))
    return o + ellipse(76, 18, 8, 9, dk) + path("M46 16L62 12L58 28L42 28ZM22 24L34 20L32 30L20 32ZM90 14L99 16L94 30L88 28Z", dk)


PLANE = (0, 0, 90, 50)


def plane(c="#f0b82e", dk="#8a5a14", stripe=INK, glass="#cfe0ee"):
    """A high-winged light plane, nose to the right; 90 wide, 50 tall."""
    o = path("M4 18L14 12L18 20L56 18C66 18 76 20 80 25C80 30 74 33 62 33L22 28L6 26Z", c, stroke=dk, sw=.8) + path("M2 8L10 7L17 22L8 23Z", c, stroke=dk, sw=.8)
    o += path("M44 18L50 12H60L64 19L62 23L46 23Z", glass, stroke=dk, sw=.8) + path("M20 6L88 12L86 17L22 12C18 11 18 7 20 6Z", c, stroke=dk, sw=.8) + path("M24 25L62 28L78 27", "none", stroke=stripe, sw=1.2)
    return o + path("M52 33L46 43M62 33L66 43M82 14V37", "none", stroke=dk, sw=1.2) + circle(46, 44, 4, INK) + circle(66, 44, 4, INK)


HEADFRAME = (0, 0, 50, 90)


def headframe(c="#3a3a42", sw=1.6):
    """A mine's steel headframe with its sheave wheels; 50 wide, 90 tall."""
    o = path("M12 90L20 14H32L38 90M20 14V6H34V14M14 72H37L15 54H35L17 36H34L19 20M37 72L16 54M35 54L17 36M34 36L20 20M32 24L50 90", "none", stroke=c, sw=sw, join="round")
    return o + circle(22, 6, 5, "none", stroke=c, sw=sw) + circle(33, 6, 5, "none", stroke=c, sw=sw)


def heart(cx, cy, w, c, **kw):
    s = w / 20
    return g(path("M0 9C-14 -1 -10 -10 -5 -9C-2 -9 0 -6 0 -4C0 -6 2 -9 5 -9C10 -10 14 -1 0 9Z", c, **kw), cx, cy, round(s, 2))


def zia(cx, cy, r, c, core=None, w=.2, arm=1.0):
    o = ""
    for a in (0, 90, 180, 270):
        o += g("".join(rect(round(r * 1.12, 2), round((i - 1.5) * r * .42 - r * w / 2, 2), round(r * arm * (1 if 0 < i < 3 else .62), 2), round(r * w, 2), c) for i in range(4)), rotate=a)
    return g(o + circle(0, 0, r, core or "none", stroke=c, sw=round(r * .16, 1)), cx, cy)


GADSDEN = (0, 0, 70, 76)


def gadsden(c, bg):
    """A timber rattlesnake coiled to strike, facing left; 70 wide, 76 tall."""
    def coil(d, w=9):
        return path(d, "none", stroke=bg, sw=w + 3, cap="round", join="round") + path(d, "none", stroke=c, sw=w, cap="round", join="round") + path(d, "none", stroke=bg, sw=w * .34, join="round").replace("<path", '<path stroke-dasharray="3 3.4"')
    o = coil("M58 58C66 64 68 70 64 74", 4) + coil("M10 66C6 74 60 76 60 62") + coil("M60 62C62 52 10 58 10 66") + coil("M14 56C10 44 56 40 54 52") + coil("M54 52C52 60 16 62 14 56") + coil("M20 44C16 34 50 28 48 40C46 48 24 50 20 44")
    o += coil("M46 36C52 24 44 18 32 20C22 20 18 12 24 8", 8)
    return o + path("M30 2C22 -2 12 2 4 10L10 13L14 11L18 15C26 16 32 10 30 2Z", c, stroke=bg, sw=1) + circle(19, 6, 1.5, bg) + path("M5 10L-4 8M-4 8L-8 5M-4 8L-8 11", "none", stroke=c, sw=1.1)
