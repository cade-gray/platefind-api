"""Pictures that turn up on several states' cause plates: animals, plants,
people, tools. Each is drawn from its own top left corner in a box whose size
is on the function; place it with g(m.name(), x, y, scale)."""

import math

import emblems as em
from kit import circle, g, line, path, rect
from lettering import lab


# ----------------------------------------------------------------- plants

def clover(c="#12958c", letter="H", ink="#ffffff"):
    """A four-leaf clover with a letter on every leaf; 56 wide, 62 tall."""
    leaf = "M0 -1 C-3 -5 -14 -10 -13.6 -19 C-13 -28 -4 -29.6 0 -24 C4 -29.6 13 -28 13.6 -19 C14 -10 3 -5 0 -1 Z"
    out = path("M27 28 C28 42 29 52 36 60 L31.6 62 C26 54 25 42 25.4 28 Z", c)
    for a in (-47, 47, 133, 227):
        out += g(path(leaf, c), 27, 28, 1.02, rotate=a)
    for a, r in ((-47, -47), (47, 47), (133, -47), (227, 47)):
        t = math.radians(a - 90)
        out += g(lab(0, 3.9, letter, 11, ink, 9, "Rockwell,'Bookman Old Style',Georgia,serif", "800"), 27 + 17.4 * math.cos(t), 28 + 17.4 * math.sin(t), rotate=r)
    return out


def iris_bloom(c="#2c2550", hi="#51488a", vein="#d8cf3a"):
    """A blue flag iris from the front, no stem; 58 wide, 68 tall."""
    out = path("M29 0 C40 6 47 18 44 28 C42 34 36 38 29 38 C22 38 16 34 14 28 C11 18 18 6 29 0 Z", c)
    out += path("M24 32 C14 30 2 34 0 44 C-1 50 4 54 9 52 C12 46 18 42 26 38 Z M34 32 C44 30 56 34 58 44 C59 50 54 54 49 52 C46 46 40 42 32 38 Z", c)
    out += path("M29 34 C36 38 40 48 38 56 C36 62 32 66 29 69 C24 66 19 60 18 53 C18 45 23 37 29 34 Z", c)
    out += path("M29 4 C31 14 31 26 29 36 M22 10 C20 20 24 30 27 36 M36 10 C38 20 34 30 31 36 M4 44 C10 38 18 36 25 35 M54 44 C48 38 40 36 33 35 M29 46 L29 64 M24 46 C23 54 25 60 27 64 M34 46 C35 54 33 60 31 64", "none", stroke=hi, sw=.9)
    return out + path("M28 28 L30 28 L30.6 42 L27.4 42 Z", vein) + path("M19 33.6 C24 36 34 36 39 33.6", "none", stroke=vein, sw=1.6, cap="round")


def trefoil(c="#11823c"):
    """A three-lobed leaf pointed at the foot; 60 wide, 56 tall."""
    return path("M30 56 C24 52 19 47 17 41 C8 44 0 38 0 28 C0 17 7 11 15 14 C14 5 20 0 30 0 C40 0 46 5 45 14 C53 11 60 17 60 28 C60 38 52 44 43 41 C41 47 36 52 30 56 Z", c)


def wheat(c="#c07b52", n=6):
    """An ear of wheat on a bent stalk; 18 wide, 62 tall."""
    out = path("M9 38 C9 50 13 58 18 62", "none", stroke=c, sw=1.5)
    for i in range(n):
        y = 40 - i * 4.8
        out += path(f"M8.4 {y:.1f} C3 {y + 1:.1f} 1 {y - 3:.1f} 1.6 {y - 6:.1f} C6 {y - 6:.1f} 8.6 {y - 3:.1f} 8.4 {y:.1f} Z M9.6 {y:.1f} C15 {y + 1:.1f} 17 {y - 3:.1f} 16.4 {y - 6:.1f} C12 {y - 6:.1f} 9.4 {y - 3:.1f} 9.6 {y:.1f} Z", c)
    y = 40 - n * 4.8
    return out + path(f"M9 {y:.1f} L9 {y - 6:.1f} M7 {y - 1:.1f} L4.6 {y - 9:.1f} M11 {y - 1:.1f} L13.4 {y - 9:.1f} M5 {y:.1f} L1 {y - 8:.1f} M13 {y:.1f} L17 {y - 8:.1f}", "none", stroke=c, sw=1, cap="round")


def oak(c="#2b5c42", dk="#1c4230", trunk="#7a4a36", seed=5, w=84, h=74, hole=None):
    """A broad live oak; w wide and h tall including its trunk."""
    import random
    r = random.Random(seed)
    out = path(f"M{w * .46:.1f} {h * .66:.1f} C{w * .47:.1f} {h * .82:.1f} {w * .46:.1f} {h * .92:.1f} {w * .38:.1f} {h} L{w * .47:.1f} {h * .975:.1f} L{w * .52:.1f} {h} L{w * .57:.1f} {h * .975:.1f} L{w * .64:.1f} {h * .99:.1f} "
               f"C{w * .56:.1f} {h * .92:.1f} {w * .55:.1f} {h * .82:.1f} {w * .56:.1f} {h * .66:.1f} Z", trunk)
    blobs = [(w * .5, h * .4, h * .32)]
    for i in range(30):
        a = math.pi * (1.08 * i / 29 - .04)
        rx, ry = w * .42, h * .56
        blobs.append((w * .5 - rx * math.cos(a), h * .66 - ry * math.sin(a), h * r.uniform(.075, .115)))
    for i in range(9):
        blobs.append((w * (.14 + .09 * i), h * r.uniform(.6, .7), h * r.uniform(.08, .11)))
    out += path(f"M{w * .08:.1f} {h * .66:.1f} C{w * .08:.1f} {h * -.02:.1f} {w * .92:.1f} {h * -.02:.1f} {w * .92:.1f} {h * .66:.1f} Z", c) + "".join(circle(x, y, q, c) for x, y, q in blobs)
    d = ""
    for i in range(34):
        a, q = r.uniform(.1, math.pi - .1), r.uniform(.15, .95)
        x, y = w * .5 - w * .4 * q * math.cos(a), h * .66 - h * .52 * q * math.sin(a)
        d += f"M{x:.1f} {y:.1f} q{r.uniform(1.6, 3):.1f} {-r.uniform(1, 2.4):.1f} {r.uniform(4, 6):.1f} 0 "
    out += path(d, "none", stroke=dk, sw=.9, cap="round")
    if hole:
        out += "".join(circle(w * r.uniform(.2, .8), h * r.uniform(.2, .6), r.uniform(.5, 1), hole) for _ in range(16))
    return out


def longleaf(trunk="#8a4420", c="#2f5c2c", w=60, h=118, grass="#d4603a"):
    """A tall pine with needle tufts to the right and wiregrass at its foot."""
    import random
    r = random.Random(4)
    out = path(f"M12 6 L21 6 L22 {h * .6:.0f} L23 {h - 6} L11 {h - 6} L12 {h * .5:.0f} Z", trunk)
    out += path("".join(f"M{12 + (i % 3) * 3.4:.1f} {10 + i * (h - 20) / 24:.1f} l2.4 2.6" for i in range(24)), "none", stroke="#5a2a14", sw=1)
    out += path("M20 18 C28 16 36 10 46 6 M20 30 C30 30 38 26 50 24 M13 14 C8 14 6 18 4 22 M21 40 L27 44", "none", stroke=trunk, sw=1.4)
    for x, y in ((4, 6), (10, 3), (17, 2), (24, 4), (31, 7), (38, 5), (46, 4), (52, 7), (3, 14), (8, 20), (4, 27), (28, 12), (34, 15), (42, 12), (30, 26), (37, 24), (44, 22), (51, 24), (30, 33), (40, 30), (50, 16)):
        d = ""
        for i in range(9):
            a = math.radians(i * 40 + r.uniform(-10, 10))
            d += f"M{x} {y} l{4.4 * math.cos(a):.1f} {4 * math.sin(a):.1f}"
        out += path(d, "none", stroke=c, sw=1.5, cap="round")
    d = "".join(f"M{x:.1f} {h} q{r.uniform(-2, 2):.1f} {-r.uniform(4, 8):.1f} {r.uniform(-9, 9):.1f} {-r.uniform(9, 17):.1f}" for x in [2 + i * 1.7 for i in range(32)]) if grass else ""
    return out + (path(d, "none", stroke=grass, sw=1.1, cap="round") if d else "")


# ------------------------------------------------------------------ birds

def duck_line(c="#3c4f1c"):
    """A duck's head in one line, facing right; 76 wide, 54 tall."""
    return path("M0 54 C-1 24 8 0 30 0 C40 0 49 5 51 13 C53 20 52 24 47 26 C36 31 24 27 23 39 C23 46 26 51 32 54 L25 54 C19 50 17 45 18 39 C19 26 30 25 39 23 C44 22 48 19 47 14 "
                "C45 7 38 3 30 3.4 C14 4 7 24 8 54 Z", c) + path("M50 13 C52 20 74 32 76 36 C72 39 56 34 47 28", "none", stroke=c, sw=1.8, join="round") + path("M36 11 C40 9 45 10 49 13", "none", stroke=c, sw=1.5) + circle(35.6, 11, 1.9, c)


def duck_flight(c="#3d4242"):
    """A diving duck flying right, wings up; 66 wide, 48 tall."""
    return path("M0 46 C8 42 16 40 24 40 C20 34 10 38 2 28 C2 24 10 24 16 24 C10 18 6 12 7 6 L11 8 L11 2 L15 5 L16 0 L20 4 L22 2 C27 12 30 24 38 33 C44 36 48 37 52 36 C57 35 60 39 66 41 C61 43 56 41 52 41 "
                "C44 42 38 46 30 47 C20 49 10 48 0 46 Z", c)


def crane(body="#aeb2ba", dk="#1d2126", cap="#b8262c", white="#e9ebef"):
    """A tall grey crane standing, facing right, red-capped; 62 wide, 104 tall."""
    out = path("M36 74 L31 99 M42 72 L42 99", "none", stroke=dk, sw=2.6) + path("M31 99 L25 101 M31 99 L35 102 M42 99 L37 101.6 M42 99 L48 102", "none", stroke=dk, sw=1.4, cap="round")
    out += path("M47 12 C42 14 44 22 45 28 C46 38 44 46 36 52 C26 56 12 62 3 70 C-1 76 1 84 4 90 L10 96 L12 88 C22 84 32 78 40 74 C48 68 51 58 51 46 C51 36 47 26 49 19 Z", body, stroke=dk, sw=1.3, join="round")
    out += path("M46 24 C48 34 48 44 45 52 C42 60 34 66 28 68 C38 60 42 50 43.6 40 Z", white)
    out += path("M2 80 C8 74 20 70 28 68 C22 74 14 82 11 94 L7 92 L8 86 L4 89 L6 82 Z M30 70 C36 66 42 60 46 60 C46 66 40 72 32 76 Z", dk)
    return out + path("M43 14 C43 8 48 6 53 8 L64 12.6 L53 14 C52 18 49 20 46 19 C44 18 43 16 43 14 Z", white, stroke=dk, sw=1.1) + path("M44 10 C46 6 51 6 54 9 L49 11 Z", cap) + circle(50.4, 12, .9, dk) + path("M53 8.4 L65 12.8 L53 13.4 Z", dk)


def pelican_post(body="#8f8794", dk="#241f26", neck="#6a4238", white="#eceaf0", bill="#c8bfc4", post="#b9b3ba", sea=None):
    """A brown pelican at rest on a piling, facing left; 52 wide, 92 tall."""
    out = path("M20 78 C26 74 44 74 50 78 L47 94 L22 94 Z", post, stroke=dk, sw=1) + path("M18 78 C18 72 52 72 52 78 C50 84 47 80 44 84 C40 86 38 81 34 85 C30 87 28 81 25 84 C21 84 19 82 18 78 Z", white, stroke=dk, sw=1)
    out += path("M36 68 L35 75 M41 68 L41 75 M35 75 L30 77 M41 75 L46 77", "none", stroke=dk, sw=2, cap="round")
    # body, folded wing, tail
    out += path("M26 32 C34 30 46 36 54 48 C60 56 62 68 64 78 L58 78 C52 72 44 72 36 70 C26 66 20 56 20 46 C20 40 22 34 26 32 Z", body, stroke=dk, sw=1.4, join="round")
    out += path("M30 36 C42 38 52 50 58 66 C48 64 38 62 32 54 C28 48 27 40 30 36 Z", white, stroke=dk, sw=.8) + path("M34 40 C44 46 50 54 55 63 M32 46 C40 54 46 58 52 62 M26 58 l3 6 M31 62 l3 5 M37 64 l3 5 M43 66 l3 4", "none", stroke=dk, sw=.9)
    # neck, white head, long bill resting on the breast
    out += path("M27 6 C36 8 38 16 33 22 C28 28 27 34 31 40 C34 46 24 50 20 44 C17 38 20 28 24 20 Z", neck, stroke=dk, sw=1) + path("M18 9 C20 2 28 0 34 4 C38 7 36 10 32 10 C28 10 28 16 26 20 C22 22 17 18 18 9 Z", white, stroke=dk, sw=1)
    out += path("M18 10 C14 20 6 32 2 42 C6 42 10 40 13 36 C18 30 24 22 24 14 C24 10 20 8 18 10 Z", bill, stroke=dk, sw=1.1, join="round") + path("M21 13 C16 24 10 32 4 40", "none", stroke=dk, sw=.8)
    return out + circle(24, 9, 1.3, "#f0e8d0", stroke=dk, sw=.8)


def gull(c="#1f2a3a", w=14):
    """A small gull on the wing, w wide."""
    s = w / 14
    return path(f"M0 {2 * s:.1f} C{3 * s:.1f} {-1.4 * s:.1f} {6 * s:.1f} 0 {7 * s:.1f} {3 * s:.1f} C{8 * s:.1f} {-.6 * s:.1f} {11 * s:.1f} {-1.6 * s:.1f} {14 * s:.1f} {.4 * s:.1f} C{11 * s:.1f} {.2 * s:.1f} {9 * s:.1f} {2 * s:.1f} {7.4 * s:.1f} {5 * s:.1f} C{5 * s:.1f} {2 * s:.1f} {3 * s:.1f} {1 * s:.1f} 0 {2 * s:.1f} Z", c)


def stork_heart(heart="#d2303a", dk="#2c2c34", bundle="#7ab0e4", skin="#f0a48c", bill="#f0df3a"):
    """A white pelican carrying a baby in a sling before a heart; 76 wide, 72 tall."""
    out = path("M38 72 C26 58 0 44 0 20 C0 4 24 -6 38 12 C52 -6 76 4 76 20 C76 44 50 58 38 72 Z", heart, stroke=dk, sw=.8)
    wing = "M34 14 C22 6 6 12 2 26 C0 36 4 46 10 50 C13 51 13 47 14 46 C15 51 20 52 20 47 C23 51 27 49 27 45 C31 47 33 43 33 38 Z"
    out += path(wing, "#fbfbfc", stroke=dk, sw=1.1, join="round") + g(path(wing, "#fbfbfc", stroke=dk, sw=1.1, join="round"), 77, 0, -1, sy=1)
    out += path("M8 24 C7 34 9 42 14 46 M15 20 C14 30 16 40 20 46 M22 20 C22 30 24 38 27 44 M69 24 C70 34 68 42 63 46 M62 22 C63 32 61 40 57 45", "none", stroke="#a9a9b2", sw=.9)
    out += circle(19, 47.6, 4, skin, stroke=dk, sw=.7) + circle(53, 47, 6.4, skin, stroke=dk, sw=.8)
    out += path("M36 18 C44 26 52 36 52 46 C50 56 38 58 31 54 C24 48 28 32 36 18 Z", bundle, stroke=dk, sw=1) + path("M37 20 C40 32 42 44 36 55 M35 24 C32 34 30 44 32 52", "none", stroke="#4a78b0", sw=.9)
    out += path("M27 14 C26 4 38 2 41 9 C42 14 38 18 35 20 C33 24 32 28 30 30 C26 28 27 20 27 14 Z", "#fbfbfc", stroke=dk, sw=1.1)
    return out + path("M38 10 C46 12 54 18 59 26 C52 30 42 26 37 18 Z", bill, stroke=dk, sw=1, join="round") + path("M38 13 C46 16 52 20 58 25.6", "none", stroke=dk, sw=.7) + circle(34, 9, 1.4, dk)


def quail_wings(b="#8f4a20", b2="#b8752e", dk="#3a1f10", tail="#8f9298"):
    """A bobwhite flying right, seen from above; 78 wide, 70 tall."""
    out = path("M22 40 C14 38 4 36 0 42 C0 50 4 58 14 60 C20 60 24 54 26 48 Z", tail, stroke="#5a5d64", sw=.9) + path("M4 40 L18 48 M2 46 L18 50 M5 54 L19 52 M11 58 L21 53", "none", stroke="#5a5d64", sw=.8)
    out += path("M28 32 C22 24 10 20 4 14 C8 8 18 4 26 4 C32 6 34 14 38 24 Z", b2, stroke=dk, sw=.9, join="round") + path("M8 12 L22 22 M12 8 L26 22 M18 6 L30 20", "none", stroke=dk, sw=.6)
    out += path("M42 34 C54 36 68 44 74 54 C78 62 78 70 74 72 C66 70 58 64 52 58 C44 54 36 50 32 44 Z", b2, stroke=dk, sw=.9, join="round")
    out += path("M46 40 L70 68 M42 44 L62 64 M52 38 L74 62 M56 38 L75 56", "none", stroke=dk, sw=.7)
    out += path("M22 44 C24 34 34 26 46 22 C52 20 56 24 54 30 C50 38 38 48 24 50 C20 50 20 46 22 44 Z", b, stroke=dk, sw=1) + path("M28 30 C32 24 40 22 46 22 M44 36 C54 38 62 42 68 50", "none", stroke=dk, sw=.7)
    out += path("M28 42 l4 -2 M34 38 l4 -2 M40 34 l4 -2 M32 45 l4 -2 M38 41 l4 -2", "none", stroke="#e8c890", sw=1)
    return out + path("M48 24 C50 16 56 11 62 12 C68 14 72 18 74 20 L68 21 C64 26 58 30 52 30 Z", "#f4efe2", stroke=dk, sw=1) + path("M50 22 C54 18 60 16 68 18 M58 12 C62 10 66 13 68 16", "none", stroke=dk, sw=1.8) + circle(64, 15.6, 1, dk)


# ----------------------------------------------------------------- mammals, fish

def dog_cat(dog="#dfa02c", cat="#5b5a5e", dk="#3a2a1a", collar="#b0352c"):
    """A big yellow dog with a cat walking before it; 82 wide, 104 tall."""
    out = path("M12 30 C4 22 5 8 16 7 C24 7 27 15 22 21 C22 14 16 12 14 17 C13 22 17 27 22 30 C29 31 34 34 38 38 C36 30 39 25 44 27 C51 24 61 24 68 29 C74 24 83 26 80 31 C78 34 75 34 72 35 C72 43 71 48 68 53 "
               "C67 62 66 68 62 74 L61 97 C62 101 57 103 54 101 L52 84 L48 84 L47 100 C44 103 38 102 40 97 L40 78 C32 78 25 76 20 72 L19 86 C17 89 11 88 11 84 L10 66 C3 58 2 42 12 30 Z", dog, stroke=dk, sw=1, join="round")
    out += path("M44 27 C40 29 39 34 41 39 M68 29 C72 30 73 33 72 35 M22 30 C20 36 20 40 22 44", "none", stroke=dk, sw=.9)
    out += circle(51, 41, 1.9, "#ffffff", stroke=dk, sw=.7) + circle(63, 41, 1.9, "#ffffff", stroke=dk, sw=.7) + circle(51.2, 41.2, .9, dk) + circle(62.8, 41.2, .9, dk)
    out += path("M54 46 L60 46 L57 49.6 Z", dk) + path("M57 49 L57 51.6 M50.6 50 C52 55 56 54 57 51.6 C58 54 62 55 63.6 50", "none", stroke=dk, sw=1)
    out += path("M42 53 C48 60 60 62 68 55", "none", stroke=collar, sw=3) + circle(56, 62, 1.8, "#e8d27a", stroke=dk, sw=.5)
    out += path("M15 43 C13 38 17 36 21 38 C28 41 28 48 24 55 L23 62 C30 59 36 61 39 65 L40 62 L44 65 L49 65 L52 62 L54 72 C54 77 51 80 48 81 L48 95 C48 99 43 100 43 96 L41 86 L39 87 L39 100 C38 103 34 103 34 99 L33 84 "
                "C29 82 26 82 24 80 L24 92 C24 95 20 95 20 92 L19 86 L16 92 C15 94 12 93 13 90 C16 82 12 74 15 66 C18 60 20 54 21 47 C21 43 18 42 17 44 Z", cat, stroke=dk, sw=.8, join="round")
    return out + circle(44, 71, 1, "#e8d27a") + circle(50, 71, 1, "#e8d27a") + path("M46 74.6 L48.4 74.6 L47.2 76 Z", "#c8635a") + path("M41 80 C44 82 47 82 49 80", "none", stroke=collar, sw=1.3)


def paw_print(c="#2d3142"):
    """A dog's paw print; 10 wide and 10 tall."""
    return path("M5 5 C7.6 5 9 7.6 8 9 C7 10.4 3 10.4 2 9 C1 7.6 2.4 5 5 5 Z", c) + em.ellipse(1.4, 4.4, 1.1, 1.7, c, rotate=-20) + em.ellipse(3.7, 2.2, 1.1, 1.8, c) + em.ellipse(6.4, 2.2, 1.1, 1.8, c) + em.ellipse(8.7, 4.4, 1.1, 1.7, c, rotate=20)


def bear_palmetto(c="#4a3518", hi="#f4f4f6", leaf="#26452c"):
    """A black bear walking toward you beside a palmetto; 80 wide, 60 tall."""
    out = path("M28 34 C28 18 38 4 50 4 C52 0 56 0 57 3 C61 3 64 6 65 9 C72 10 78 22 79 36 C80 46 79 54 77 59 L67 60 C65 58 66 56 68 55 L66 44 L64 38 L63 56 C62 58 54 58 54 56 L54 38 C46 42 38 38 34 48 L32 52 C28 48 28 40 28 34 Z", c)
    out += path("M57 6 C54 10 56 14 62 17 C67 20 65 26 58 26 C64 30 65 36 64.6 44 L66 54 M46 12 C46 8 49 6 51 7 M61 5 C64 6 65 8 64 11", "none", stroke=hi, sw=1.1) + circle(60.6, 14, .8, hi) + path("M62.6 21 L66 20 L64.6 24 Z", hi)
    d = "".join(f"M26 56 L{26 + 30 * math.cos(math.radians(a)):.1f} {56 - 30 * math.sin(math.radians(a)):.1f} L{26 + 25 * math.cos(math.radians(a + 5)):.1f} {56 - 25 * math.sin(math.radians(a + 5)):.1f} Z" for a in range(8, 176, 11))
    return out + path(d, leaf, stroke=leaf, sw=.8)


def whitetail(coat="#8a6a4e", dk="#2c2018", antler="#6e4e34", belly="#f4efe4"):
    """A whitetail buck, head on, wide rack, shoulders below; 66 wide, 88 tall."""
    out = path("M28 40 C22 50 22 62 26 70 C32 80 40 88 44 88 C52 86 58 74 58 62 C58 54 50 48 44 48 Z", coat, stroke=dk, sw=1) + path("M48 52 C54 60 54 70 48 80 M44 58 C48 66 46 74 42 82 M30 56 C30 64 34 72 38 78", "none", stroke=dk, sw=.7)
    rack = "M29 36 C24 32 10 34 4 26 C-1 18 1 6 4 0 M8 30 C6 22 8 14 12 8 M15 32 C14 24 16 18 20 13 M22 33 C22 28 23 25 25 22"
    out += path(rack, "none", stroke=antler, sw=2.8, cap="round") + g(path(rack, "none", stroke=antler, sw=2.8, cap="round"), 66, 0, -1, sy=1)
    ear = "M26 38 C20 36 15 38 12 43 C18 46 24 45 28 43 Z"
    out += path(ear, coat, stroke=dk, sw=.9) + g(path(ear, coat, stroke=dk, sw=.9), 66, 0, -1, sy=1)
    out += path("M26 37 C29 34 37 34 40 37 C43 43 40 50 38.6 56 C38 62 28 62 27.4 56 C26 50 23 43 26 37 Z", coat, stroke=dk, sw=1) + path("M28.4 56 C28 62 38 62 37.6 56 C36 53 30 53 28.4 56 Z", belly) + path("M30.4 53 L35.6 53 L33 57 Z", dk)
    return out + path("M31 62 C32 66 35 66 36 62 L37 68 C34 71 32 71 30 68 Z", belly) + em.ellipse(28.4, 44, 1.7, 1.3, dk) + em.ellipse(37.6, 44, 1.7, 1.3, dk) + path("M26.4 41.6 L30 42 M36 42 L39.6 41.6", "none", stroke=belly, sw=.9)


def strutter(b="#5b3a2c", b2="#33241e", bronze="#8a4a30", band="#d9d6d0", head="#eceef2", red="#c8553a"):
    """A gobbler strutting right, fan spread behind; 78 wide, 78 tall."""
    fan = "".join(g(path("M0 0 C-5 -14 -6 -30 -4 -36 C-2 -39 2 -39 4 -36 C6 -30 5 -14 0 0 Z", b if i % 2 else bronze, stroke=b2, sw=.7) + path("M-4.6 -33 C-2 -35 2 -35 4.6 -33", "none", stroke=b2, sw=1.6) + path("M-4 -36.4 C-2 -38.6 2 -38.6 4 -36.4", "none", stroke="#a87a50", sw=1.2), 36, 40, rotate=a)
                  for i, a in enumerate(range(-112, 40, 11)))
    out = fan + path("M34 78 M44 58 L42 70 L36 73 M42 70 L46 75 M52 57 L51 70 L46 73 M51 70 L57 73", "none", stroke=red, sw=2, cap="round")
    # wing primaries dragging, barred
    out += path("M20 38 C18 50 20 62 26 68 L30 60 L32 68 L36 58 L40 62 L44 46 Z", band, stroke=b2, sw=.8, join="round") + path("M21 48 L27 65 M25 46 L31 64 M29 46 L35 60 M34 46 L39 60", "none", stroke=b2, sw=1.3)
    out += path("M18 34 C24 22 40 18 52 24 C62 30 68 42 64 52 C60 60 48 62 40 54 C32 50 20 46 18 34 Z", b, stroke=b2, sw=1) + path("M26 30 q5 -5 9 0 M36 27 q5 -4 9 1 M30 38 q5 -5 9 0 M41 35 q5 -4 9 1 M38 45 q5 -5 9 0 M49 42 q5 -4 9 1 M47 52 q4 -4 8 0", "none", stroke=bronze, sw=1.5)
    out += path("M50 26 C48 18 52 10 57 10 C62 10 64 15 62 19 C66 28 70 36 68 42 C62 42 54 36 50 26 Z", red, stroke=b2, sw=.8) + path("M51 20 C50 12 54 9 58 10 C62 11 62 16 59 18 C56 20 54 22 54 26 Z", head, stroke=b2, sw=.6)
    return out + circle(58, 13.6, .9, b2) + path("M62 14 L67 15.6 L62 17 Z", "#d9b45a") + path("M62 16 C66 20 66 24 64 27", "none", stroke=red, sw=1.8, cap="round") + path("M64 46 L67 62", "none", stroke=b2, sw=2.4)


def redfish_panel(c="#8a4a26", c2="#c8895a", dk="#2a160e", eye="#f4efe4"):
    """A red drum's head below and another's tail above it, cropped at the
    left edge; 70 wide, 92 tall."""
    out = path("M0 26 C16 28 26 22 34 14 C42 8 48 6 52 4 C50 18 50 32 53 40 C44 42 36 48 26 52 C16 52 6 48 0 44 Z", c, stroke=dk, sw=1.4, join="round")
    out += path("M30 24 L50 10 M30 28 L50 18 M31 32 L50 26 M32 36 L50 33 M30 42 L50 38", "none", stroke=dk, sw=1) + path("M0 42 C8 46 18 48 26 48 L28 52 C16 54 6 50 0 46 Z", "#efe6da")
    out += circle(18, 30, 5.6, eye, stroke=dk, sw=.8) + circle(18, 30, 3.3, dk)
    out += path("M70 42 C50 46 26 54 10 70 C4 76 6 82 12 84 C26 92 50 92 70 92 Z", c, stroke=dk, sw=1.6, join="round")
    out += path("M70 86 C50 90 28 88 12 82 L10 78 C24 82 48 82 70 78 Z", "#efe6da") + path("M9 78 C20 82 28 80 34 74", "none", stroke=dk, sw=1.6) + path("M42 56 C36 66 38 78 46 86 M48 58 C44 68 46 78 52 84", "none", stroke=dk, sw=1.2)
    out += em.scallops(50, 53, 65, 78, 5, 4.4, c2, .9) + path("M28 62 C38 54 52 50 66 48", "none", stroke=c2, sw=1.4)
    return out + circle(26, 70, 4.4, eye, stroke=dk, sw=.9) + circle(26, 70, 2.5, dk)


# ----------------------------------------------------------------- insects

def honeybee(gold="#d9a83a", dk="#1f1a14", wing="#f3ead2"):
    """A honeybee from above, wings spread; 52 wide, 48 tall."""
    out = path("M22 18 L10 6 M20 22 L6 24 M21 26 L10 38 M30 18 L42 6 M32 22 L46 24 M31 26 L42 38", "none", stroke=dk, sw=1.4, join="round")
    out += path("M22 18 C14 12 4 12 1 18 C6 24 16 22 23 21 Z M30 18 C38 12 48 12 51 18 C46 24 36 22 29 21 Z", wing, stroke=dk, sw=1) + path("M22 22 C16 22 10 26 10 30 C16 30 21 27 24 24 Z M30 22 C36 22 42 26 42 30 C36 30 31 27 28 24 Z", wing, stroke=dk, sw=.8)
    out += path("M26 24 C33 24 34 32 32 40 C30 45 27 48 26 48 C25 48 22 45 20 40 C18 32 19 24 26 24 Z", gold, stroke=dk, sw=1) + path("M19 30 C24 32 28 32 33 30 L33 33.4 C28 35.4 24 35.4 19 33.4 Z M19.6 37 C24 39 28 39 32.4 37 L31 41 C28 42.6 24 42.6 21 41 Z", dk)
    return out + em.ellipse(26, 18, 6.6, 6.4, "#4a3a1c", stroke=dk, sw=1) + circle(26, 9.6, 4.4, dk) + path("M24 6 L20 0 M28 6 L32 0", "none", stroke=dk, sw=1.2)


def bee_side(gold="#d9a83a", dk="#1f1a14", wing="#efe6cc"):
    """A small bee flying right; 18 wide, 15 tall."""
    out = path("M8 8 C5 3 8 -1 11 1 C13 3 12 7 10 9 Z M9 8 C2 6 3 1 6 2 C8 4 9 6 10 8 Z", wing, stroke=dk, sw=.5) + path("M0 12 C2 8 7 7 10 9 C10 12 5 14 0 12 Z", gold, stroke=dk, sw=.6) + path("M3 9.6 L4 13 M6 8.4 L7 12.6", "none", stroke=dk, sw=1.4)
    return out + circle(12, 9, 2.8, "#5a4520", stroke=dk, sw=.5) + circle(15.4, 8.6, 1.9, dk) + path("M9 12 L7 15 M11 12 L11 15.4 M13 11.6 L15 15 M16.6 7.6 L18.6 6", "none", stroke=dk, sw=.7)


# ------------------------------------------------------------------ people

def golfer(c="#173a36"):
    """A golfer at the top of the backswing, in silhouette; 62 wide, 118 tall."""
    out = path("M50 6 L6 36", "none", stroke=c, sw=1.9) + path("M7 34 L1 33 L2 42 C4 44 7 43 8 39 Z", c) + circle(20, 22, 7.6, c)
    out += path("M20 31 C27 34 33 26 38 22 L41 9 C42 2 48 -1 52 2 C55 5 56 9 57 15 L58 28 L51 36 C55 42 59 50 61 56 L61 82 L58 108 C57 115 50 119 38 117 C35 115 41 111 46 109 L45 82 L34 108 C32 115 28 118 23 116 "
                "C22 112 27 108 30 102 L34 80 L33 58 C28 50 22 42 20 31 Z M47 13 L45 24 L50 29 L51 17 Z", c).replace("<path ", '<path fill-rule="evenodd" ')
    return out


def soldier(c="#3f4648"):
    """A helmeted soldier standing easy, rifle slung, in silhouette; 40 wide, 92 tall."""
    out = path("M13 6 C13 1 25 1 25 6 L25.6 8.6 L24 9 C24 13 22 15 21 16 C27 17 31 19 33 24 L36 38 C37 42 36 47 34 48 L31 47 L31 38 L30 48 C32 56 34 66 35 74 L38 88 C41 90 41 92 38 92 L33 92 L30 88 L27 70 L20 54 L17 68 L15 88 "
               "C15 92 8 92 6 91 C6 89 9 88 10 86 L9 68 L9 50 L8 40 L7 48 C5 50 3 48 2.6 45 L4 24 C6 19 11 17 17 16 C15 14 14 12 14 9 L12.4 8.6 Z", c)
    return out + path("M8 42 L2 66 M5 53 L9 56", "none", stroke=c, sw=1.8, cap="round")


def service_woman(c="#17181c"):
    """A servicewoman in skirt and jacket, in silhouette; 28 wide, 92 tall."""
    return path("M8 10 C7 4 11 1 15 2 C19 2 21 6 20 11 C19 14 17 15 17 17 C22 18 25 20 26 26 L28 36 L24 44 L28 46 L28 54 L23 55 L24 74 L17 75 L17 86 L20 90 C20 92 12 92 11 91 L12 84 L10 75 L4 74 L6 48 L4 38 L3 26 C4 20 8 18 12 17 C12 15 9 14 8 10 Z", c)


def child_prayer(c="#c23540", arc=True):
    """A child's head bowed over folded hands above an arc; 46 wide, 34 tall."""
    out = path("M17 12 C15 4 21 -1 26 0 C32 1 34 7 31 12 C30 14 28 15 27 16 C28 18 28 20 27 21 C30 23 33 22 36 20 L36 23 C33 27 30 28 26 28 L15 28 C14 23 15 19 19 17 C18 15 17 14 17 12 Z", c)
    return out + (path("M0 33 C14 25 34 25 46 33 C34 28.6 14 28.6 0 33 Z", c) if arc else "")


def stick_child(shirt, legs, hair, dk="#2b3170", girl=False, skirt=False):
    """A child in crayon style, arms out; 32 wide, 64 tall."""
    out = path("M11 50 L11 61 L7 62 M20 50 L21 61 L25 61", "none", stroke=dk, sw=1, cap="round") + path("M10 26 L1 38 M22 26 L31 38", "none", stroke=dk, sw=1) + "".join(path(f"M{x} 38 l{d} 3 M{x} 38 l{d * 1.6} 0", "none", stroke=dk, sw=.8) for x, d in ((1, -2), (31, 2)))
    if skirt:
        out += path("M9 38 L23 38 L25 52 L7 52 Z", legs, stroke=dk, sw=.8) + path("M9 26 L23 26 L22 38 L10 38 Z", shirt, stroke=dk, sw=.8) + circle(8, 28, 3.6, legs, stroke=dk, sw=.6) + circle(24, 28, 3.6, legs, stroke=dk, sw=.6)
    else:
        out += path("M8 42 L24 42 L25 51 L17 51 L16 47 L15 51 L7 51 Z", legs, stroke=dk, sw=.8) + path("M9 25 L23 25 L28 32 L24 35 L23 43 L9 43 L8 35 L4 32 Z", shirt, stroke=dk, sw=.8)
    out += circle(16, 14, 9.6, "#f6f1ea", stroke=dk, sw=1)
    if girl:
        out += path("M12 5 C6 -4 -2 -2 -2 6 C-2 10 2 12 2 17 C5 13 3 10 6 8 Z", hair, stroke=dk, sw=.7) + path("M12 4 L20 -2 L24 4 L16 6 Z", shirt, stroke=dk, sw=.7)
    out += path("M6.4 14 C5 4 12 2 16 3 C22 2 27 6 25.6 14 L22.6 9 L20 11 L17 8 L14 11 L11 8 L9 11 Z", hair, stroke=dk, sw=.7)
    return out + circle(13, 14, .9, dk) + circle(19.4, 14, .9, dk) + path("M12 18 C14 20.6 18 20.6 20.4 18", "none", stroke=dk, sw=1)


# -------------------------------------------------------- things and scenes

def apple(c="#c8262e", hi="#f4b8b4", stem="#4a2c18", leaf="#3f7a3a", dk="#6a1014"):
    """A red apple with a stem and leaf; 24 wide, 25 tall."""
    return path("M12 6 C6 3 0 7 0 14 C0 21 6 26 9 25 C11 24 13 24 15 25 C18 26 24 21 24 14 C24 7 18 3 12 6 Z", c, stroke=dk, sw=.9) + path("M12 7 C12 4 12.6 2 14 0", "none", stroke=stem, sw=1.5, cap="round") + \
        path("M13.6 3 C16 -.4 20 0 21 1 C20 4 16 5 13.6 3 Z", leaf) + path("M4 9 C2.6 11 2.4 14 3 17 C5 15 5 11 6.4 8.6 Z", hi)


def book(x, y, w, h, c, page="#e8e2d4", dk="#2a2220", left=True):
    """A closed book on its side, spine to one end."""
    s = 1 if left else -1
    body = rect(0, 0, w, h, c, h * .28, stroke=dk, sw=.7)
    pg = path(f"M{w * .02:.1f} {h * .16:.1f} L{w * .4:.1f} {h * .16:.1f} C{w * .43:.1f} {h * .35:.1f} {w * .43:.1f} {h * .65:.1f} {w * .4:.1f} {h * .84:.1f} L{w * .02:.1f} {h * .84:.1f} C{w * .05:.1f} {h * .6:.1f} {w * .05:.1f} {h * .4:.1f} {w * .02:.1f} {h * .16:.1f} Z", page, stroke=dk, sw=.5)
    pg += path(f"M{w * .06:.1f} {h * .4:.1f} L{w * .4:.1f} {h * .4:.1f} M{w * .06:.1f} {h * .62:.1f} L{w * .4:.1f} {h * .62:.1f}", "none", stroke="#9a9488", sw=.5) + path(f"M{w * .5:.1f} {h * .5:.1f} L{w * .92:.1f} {h * .5:.1f}", "none", stroke="#f0dfa0", sw=.7)
    return g(body + pg, x + (0 if left else w), y, s, sy=1)


def star_of_life(blue="#232b52", gold="#f0a81f", edge=None):
    """The six-barred ambulance star with rod and serpent; 72 across."""
    out = "".join(g(rect(-10, -36, 20, 72, blue, stroke=edge, sw=1.2 if edge else None), 36, 36, rotate=a) for a in (0, 60, 120))
    if edge:
        out += "".join(g(rect(-10, -35, 20, 70, blue), 36, 36, rotate=a) for a in (0, 60, 120))
    out += path("M34 10 C34 8 39 8 39 10 L37.6 60 L36 62 L35 60 Z", gold)
    return out + path("M39 17 C33 12 28 16 31 21 C34 26 42 26 42 32 C42 38 33 36 33 42 C33 47 39 46 39 51 C39 54 36 55 35 57", "none", stroke=gold, sw=2.4, cap="round")


def utensils(c="#c07b52"):
    """A spoon and a fork side by side, handles curving; 36 wide, 76 tall."""
    out = path("M9 0 C15 0 19 6 18 13 C17 20 13 24 10 25 C10 36 10 48 14 60 L18 76 L8 76 C6 62 4 46 7 25 C2 23 0 18 1 12 C2 5 5 0 9 0 Z", c)
    return out + path("M22 16 C22 10 24 4 25 0 L26.4 .4 L25 13 L27 13 L29 0 L30.4 .4 L29.4 13 L31.4 13 L33.4 1 L34.8 1.4 L33.4 14 L35 14 L37 4 L38.4 4.6 C37.6 12 36 22 28.6 25 C27 38 28 50 32 62 L36 76 L26 76 C23 62 22 44 25.4 25 C22.6 23 22 20 22 16 Z", c)


def tractor(c="#c2401f", dk="#26221f", glass="#cfd4da"):
    """A farm tractor from the front quarter, facing right; 52 wide, 32 tall."""
    out = path("M16 4 L34 2 L35 6 L33 7 L34 18 L17 18 L17 7 L15 7 Z", c, stroke=dk, sw=.9) + path("M19 7 L24 6.4 L24 17 L19 17 Z M26 6.2 L32 6 L32.4 16 L26 17 Z", glass, stroke=dk, sw=.5)
    out += path("M28 16 L46 15 C49 16 50 19 50 23 L44 27 L26 26 Z", c, stroke=dk, sw=.9) + path("M42 17 L48 17 L49 22 L43 23 Z", dk) + path("M30 19 L40 18.4 M30 22 L40 21.6", "none", stroke=dk, sw=.6)
    for x, y, r in ((12, 21, 11), (36, 26, 6.4), (49, 26, 5.4)):
        out += circle(x, y, r, dk) + circle(x, y, r * .56, "#8a8d92") + circle(x, y, r * .24, dk)
        out += "".join(line(x + r * .8 * math.cos(math.radians(a)), y + r * .8 * math.sin(math.radians(a)), x + r * math.cos(math.radians(a + 14)), y + r * math.sin(math.radians(a + 14)), "#6a6d74", .7) for a in range(0, 360, 30))
    return out


def rig_front(c="#28314c", paper="#e9e2d2"):
    """A long-nosed truck cab from the front; 62 wide, 74 tall."""
    out = path("M12 6 L16 2 L16 34 L12 34 Z M50 2 L54 6 L54 34 L50 34 Z", c) + path("M16 34 L17 12 C18 8 24 7 33 7 C42 7 48 8 49 12 L50 34 L54 40 L60 44 L60 56 L62 58 L62 64 L56 65 L56 71 L48 71 L48 66 L18 66 L18 71 L10 71 L10 65 L1 64 L1 58 L3 56 L3 44 L10 40 Z", c)
    return out + rect(20, 18, 26, 9.4, paper, 1) + rect(23, 36, 20, 21, paper, 2) + "".join(rect(25, 39 + i * 4.4, 16, 2.2, c, .8) for i in range(4)) + rect(8, 48, 9, 4, paper, 2) + rect(49, 48, 9, 4, paper, 2)


def heart(c="#b3352f"):
    """A plain heart; 60 wide, 52 tall."""
    return path("M30 52 C22 42 0 36 0 17 C0 -4 26 -6 30 12 C34 -6 60 -4 60 17 C60 36 38 42 30 52 Z", c)


def ring_part(r1, r0, a0, a1, cx=0, cy=0):
    """The path of a ring's segment, degrees clockwise from the top."""
    def at(r, a):
        t = math.radians(a - 90)
        return f"{cx + r * math.cos(t):.2f} {cy + r * math.sin(t):.2f}"
    return f"M{at(r1, a0)} A{r1} {r1} 0 0 1 {at(r1, a1)} L{at(r0, a1)} A{r0} {r0} 0 0 0 {at(r0, a0)} Z"


def foliage(spots, c, seed=1, r=(2.2, 6)):
    """Ragged leaf masses: many small jagged blots, `spots` being (x0, y0, x1,
    y1, n) boxes."""
    import random
    q = random.Random(seed)
    d = ""
    for x0, y0, x1, y1, n in spots:
        for _ in range(n):
            x, y, s = q.uniform(x0, x1), q.uniform(y0, y1), q.uniform(*r)
            pts = [(x + s * q.uniform(.45, 1.15) * math.cos(a * .7), y + s * q.uniform(.45, 1.05) * math.sin(a * .7)) for a in range(9)]
            d += "M" + " L".join(f"{u:.1f} {w:.1f}" for u, w in pts) + " Z "
    return path(d, c)


def tall_fleur(cx, cy, h, fill, edge=None, sw=0):
    """A slender fleur-de-lis with curled arms and a pointed foot, h tall."""
    k = dict(stroke=edge, sw=sw * 100 / h, join="round") if edge else {}
    arm = "M4 16 C2 2 6 -14 22 -17 C37 -19 46 -7 43 5 C41 13 34 16 30 13 C33 7 32 0 25 -1 C16 -2 11 6 11 16 Z M4 14 C12 10 26 14 27 25 C27 33 20 37 15 34 C18 30 17 26 13 25 C9 25 7 30 7 36 L3 40 Z"
    mid = "M0 -50 C5 -34 12 -22 10 -10 C8 0 4 6 4 14 L6 34 L0 50 L-6 34 L-4 14 C-4 6 -8 0 -10 -10 C-12 -22 -5 -34 0 -50 Z"
    return g(path(arm, fill, **k) + g(path(arm, fill, **k), s=-1, sy=1) + path(mid, fill, **k), cx, cy, round(h / 100, 4))


def gear_wheel(gold="#f0d22c", dk="#1b2447", words=("ROTARY", "INTERNATIONAL")):
    """A toothed service-club wheel with six spokes; 74 across, round the origin."""
    import insignia as ins
    out = "".join(g(path("M-2.6 -29 L-1.9 -36 L1.9 -36 L2.6 -29 Z", gold, stroke=dk, sw=.7), rotate=i * 15) for i in range(24))
    out += circle(0, 0, 31, gold, stroke=dk, sw=1) + circle(0, 0, 21, "#ffffff", stroke=dk, sw=.9)
    out += "".join(g(path("M-2.4 -5 L-3.4 -21.4 L3.4 -21.4 L2.4 -5 Z", gold, stroke=dk, sw=.8), rotate=i * 60) for i in range(6))
    out += circle(0, 0, 6.6, gold, stroke=dk, sw=.9) + circle(0, 0, 3, "#ffffff", stroke=dk, sw=.9)
    for a0, a1 in ((-38, 38), (52, 128), (142, 218), (232, 308)):
        out += path(ring_part(29, 23, a0, a1), dk)
    return out + ins.arc_text(words[0], 24.2, 0, 5, gold, span=58, cx=0, cy=0) + ins.arc_text(words[1], 24.2, 180, 4.4, gold, span=70, inside=True, cx=0, cy=0)


def moto(c="#2c2b2a"):
    """A rider on a touring motorcycle, facing right, in silhouette; 66 wide, 38 tall."""
    out = circle(11, 29, 8.4, c) + circle(56, 29, 8.4, "none", stroke=c, sw=2.6) + circle(56, 29, 3, c) + path("M56 29 L46 9", "none", stroke=c, sw=2)
    out += path("M2 24 C6 18 16 18 20 20 L24 18 L30 19 L40 14 L46 14 L50 20 L52 26 L46 28 L42 34 L18 35 L10 30 Z", c) + path("M43 6 L49 8 L52 14 L46 16 Z M40 9 L46 10", c, stroke=c, sw=1)
    return out + circle(24, 3.6, 3.8, c) + path("M19 8 C22 6 27 7 28 10 L38 12 L38 14.4 L28 14 L28 18 L38 20 L36 30 L32 30 L32 23 L20 21 C17 17 17 12 19 8 Z", c)


def saxophone(gold="#c9964a", hi="#f2d79a", dk="#1b1b1f", neck=True):
    """An alto saxophone's bell and bow, bell up and right; 52 wide, 48 tall."""
    out = path("M20 0 C10 8 0 22 0 32 C0 44 12 48 22 46 C34 43 42 32 48 22 L28 6 C28 14 24 22 19 24 C15 24 17 14 24 6 Z", gold, stroke=dk, sw=.5) + path("M5 26 C2 36 8 42 16 42", "none", stroke=hi, sw=1.4, cap="round")
    out += g(em.ellipse(0, 0, 13, 7.4, gold, stroke=dk, sw=.5) + em.ellipse(0, 0, 10.6, 5.4, dk) + path("M-10 -2 C-6 -5.4 2 -5.6 8 -3.4", "none", stroke=hi, sw=1.2), 38, 14, rotate=38)
    return out + "".join(circle(x, y, r, gold, stroke=hi, sw=1) for x, y, r in ((13, 18, 3.4), (17, 9, 2.6), (24, 38, 3.8), (31, 32, 3)))


def pine(c="#17241e", trunk="#2a1a12", h=112):
    """A tall loblolly pine with a broken crown; 52 wide, 112 tall."""
    out = path("M24 14 L28 14 L31 112 L22 112 Z", trunk) + path("M26 60 L12 50 M26 48 L44 38 M26 34 L10 28 M27 66 L46 56", "none", stroke=trunk, sw=1.4)
    for x, y, rx, ry in ((26, 8, 13, 7), (16, 18, 13, 6), (36, 18, 13, 7), (24, 28, 20, 7), (42, 28, 9, 6), (12, 34, 9, 4), (34, 38, 15, 6), (14, 52, 13, 6), (34, 50, 12, 6), (44, 56, 10, 5), (22, 60, 14, 5.4), (12, 60, 8, 4)):
        out += em.ellipse(x, y, rx, ry, c) + "".join(circle(x + rx * math.cos(math.radians(a)), y + ry * math.sin(math.radians(a)), 2.1, c) for a in range(0, 360, 36))
    return out


def lighthouse(w=22, h=90, bands=((0, .24, "#ffffff"), (.24, .5, "#ffffff")), c="#1c1c20", face="#ffffff"):
    """A tapering tower with a gallery and lantern room, its foot at y=h."""
    t = w * .3
    x = w / 2
    out = path(f"M{x - t:.1f} {h * .26:.1f} L{x + t:.1f} {h * .26:.1f} L{w} {h} L0 {h} Z", face, stroke=c, sw=1.1)
    for a, b, col in bands:
        ya, yb = h * (.26 + .74 * a), h * (.26 + .74 * b)
        ha, hb = t + (x - t) * a, t + (x - t) * b
        out += path(f"M{x - ha:.1f} {ya:.1f} L{x + ha:.1f} {ya:.1f} L{x + hb:.1f} {yb:.1f} L{x - hb:.1f} {yb:.1f} Z", col, stroke=c, sw=.5)
    out += rect(x - t * 1.45, h * .215, t * 2.9, h * .045, c, .6) + rect(x - t * .95, h * .11, t * 1.9, h * .105, face, stroke=c, sw=.9) + "".join(line(x + t * f, h * .11, x + t * f, h * .215, c, .8) for f in (-.45, 0, .45))
    return out + path(f"M{x - t * 1.2:.1f} {h * .112:.1f} L{x} {h * .03:.1f} L{x + t * 1.2:.1f} {h * .112:.1f} Z", c) + circle(x, h * .025, 1.2, c) + line(x, 0, x, h * .03, c, .8)
