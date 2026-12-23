"""US service seals, medals, campaign ribbons and small military emblems, shared
by the states whose military plates print them (Georgia, Louisiana,
Mississippi). Drawn by hand from the plates' own reference images.

Seals draw in a box of radius 100 round the origin: seal("army", cx, cy, r).
Medals draw hanging from (x, y), the middle of the ribbon's top edge, about
34 wide and 62 tall at s=1: medal("bronze_star", x, y, s)."""

import math

from lettering import width as _width
from kit import OLDSERIF, SANS, circle, ellipse, g, line, path, poly, rect, star

GOLD, GOLD_D, GOLD_L = "#d9b23c", "#8a6a1c", "#f6e39a"
BRZ, BRZ_D, BRZ_L = "#b08a4a", "#6a4c20", "#e2c78c"
SIL, SIL_D, SIL_L = "#b4bac2", "#5e666f", "#eef1f4"
RED, BLUE, NAVY = "#c8202e", "#1a4f9c", "#1d2a5c"


def r1(v):
    return round(v, 1)


def arc_text(body, r, mid, size, fill, step=None, span=None, family=OLDSERIF, weight="700", inside=False, cx=0, cy=0):
    """Letters set one by one round a circle, centred on angle `mid` (degrees,
    0 at the top, clockwise). `inside` sets them to be read along the bottom."""
    n = len(body)
    adv = [_width(c, size) or size * .3 for c in body]
    if span is None:
        span = step * (n - 1) if step else math.degrees(sum(adv) * 1.06 / r)
    # letters take their own widths; what is left of the span is shared as tracking
    room = math.radians(span) * r - (sum(adv) - (adv[0] + adv[-1]) / 2)
    gap = room / max(1, n - 1)
    fit = 1.0
    if gap < -.04 * size:
        fit = max(.55, (math.radians(span) * r) / (sum(adv) - (adv[0] + adv[-1]) / 2))
        gap = 0
    at, spots = 0, []
    for i in range(n):
        spots.append(at)
        if i < n - 1:
            at += (adv[i] + adv[i + 1]) / 2 * fit + gap
    out = ""
    for i, ch in enumerate(body):
        if ch == " ":
            continue
        off = math.degrees((spots[i] - at / 2) / r)
        a = mid + (-off if inside else off)
        t = math.radians(a - 90)
        rr = r + size * .72 if inside else r
        px, py = cx + rr * math.cos(t), cy + rr * math.sin(t)
        rot = a + 180 if inside else a
        ch = "&amp;" if ch == "&" else ch
        sq = f" scale({fit:.2f} 1)" if fit < 1 else ""
        out += f'<text transform="translate({r1(px)} {r1(py)}) rotate({r1(rot)}){sq}">{ch}</text>'
    return (f'<g font-family="{family}" font-weight="{weight}" font-size="{size}" fill="{fill}" text-anchor="middle">'
            f'{out}</g>')


def rope(r, gold=GOLD, dark="#3a2c0c", w=9, n=60):
    """A twisted gold rope border: a gold ring with slanting dark ticks."""
    d = ""
    for i in range(n):
        a, b = math.radians(i * 360 / n), math.radians(i * 360 / n + 7)
        d += (f"M{r1((r - w / 2) * math.cos(a))} {r1((r - w / 2) * math.sin(a))}"
              f"L{r1((r + w / 2) * math.cos(b))} {r1((r + w / 2) * math.sin(b))}")
    return circle(0, 0, r, "none", stroke=gold, sw=w) + path(d, "none", stroke=dark, sw=2)


def eagle_up(c, dk, head="#ffffff", beak=GOLD, shield=True):
    """A spread eagle, wings raised, head to its right, about 90 wide and 74
    tall round the origin."""
    wing = ("M4 -10 C8 -22 20 -36 45 -42 C44 -36 42 -32 39 -29 C41 -28 41 -25 37 -21 C39 -19 37 -15 33 -13 C34 -10 31 -6 27 -5 "
            "C27 -1 23 2 19 2 C17 7 12 10 7 10 Z")
    out = path(wing, c, stroke=dk, sw=1) + g(path(wing, c, stroke=dk, sw=1), s=-1, sy=1)
    lines = "M9 -6 C16 -16 27 -25 39 -29 M10 -1 C18 -9 27 -16 37 -21 M11 4 C18 -2 26 -8 33 -13"
    out += path(lines, "none", stroke=dk, sw=.9) + g(path(lines, "none", stroke=dk, sw=.9), s=-1, sy=1)
    out += path("M-7 18 L-12 32 L-5 29 L0 35 L5 29 L12 32 L7 18 Z", head, stroke=dk, sw=.8)
    out += path("M-9 -8 C-10 6 -8 18 0 24 C8 18 10 6 9 -8 Z", c, stroke=dk, sw=.9)
    if shield:
        out += shield_us(0, -3, 8.5, 22)
    out += path("M-6 -8 C-8 -18 -4 -25 3 -25 C8 -25 10 -22 10 -20 L15 -17 L9 -15 C8 -12 8 -10 7 -8 Z", head, stroke=dk, sw=.8)
    out += path("M9 -21 L16 -17 L14 -14.5 L9 -15.5 Z", beak) + circle(5, -20, 1.1, dk)
    return out


def shield_us(x, y, hw, h, stripes=7):
    """A stars-and-stripes shield: top middle at (x, y), half width hw."""
    d = (f"M{x - hw} {y} L{x + hw} {y} L{x + hw} {r1(y + h * .55)} C{x + hw} {r1(y + h * .8)} {r1(x + hw * .4)} {r1(y + h * .93)} {x} {y + h} "
         f"C{r1(x - hw * .4)} {r1(y + h * .93)} {x - hw} {r1(y + h * .8)} {x - hw} {r1(y + h * .55)} Z")
    out = path(d, "#ffffff")
    w = 2 * hw / stripes
    for i in range(0, stripes, 2):
        x0 = x - hw + i * w
        lo = [y + h * (1 - .42 * abs(xx - x) ** 2 / hw ** 2) for xx in (x0, x0 + w)]
        out += poly([(x0, y + h * .3), (x0 + w, y + h * .3), (x0 + w, lo[1]), (x0, lo[0])], RED)
    return out + rect(x - hw, y, 2 * hw, r1(h * .32), BLUE) + path(d, "none", stroke=NAVY, sw=.8)


# ------------------------------------------------------------------ seals

def _air():
    out = circle(0, 0, 97, "#ffffff", stroke="#c9a94a", sw=5) + circle(0, 0, 97, "none", stroke="#f4e08a", sw=2.4)
    out += circle(0, 0, 74, "#0e62ae", stroke="#8a9ab0", sw=1.2)
    out += "".join(star(r1(66 * math.cos(math.radians(a))), r1(66 * math.sin(math.radians(a))), 4.6, "#ffffff")
                   for a in [-90 + i * 24.5 for i in range(-5, 6)])
    # cloud, eagle, crest bar, shield with the winged thunderbolt
    out += path("M-17 -44 C-14 -57 14 -57 17 -44 L23 -20 L-23 -20 C-24 -28 -20 -36 -17 -44 Z", "#ffffff", stroke="#9fb4c8", sw=.8)
    out += path("M-41 -55 C-30 -50 -20 -48 -10 -40 C-6 -38 6 -38 10 -40 C20 -48 30 -50 41 -55 C38 -44 28 -36 17 -34 L12 -20 "
                "L-12 -20 L-17 -34 C-28 -36 -38 -44 -41 -55 Z", "#e8813a", stroke="#8a4a1c", sw=.9)
    out += path("M-5 -44 C-5 -53 5 -53 5 -44 L4 -37 L-4 -37 Z", "#ffffff", stroke="#7a8a9a", sw=.6)
    out += path("M-2 -36 L-3 -21 M3 -36 L4 -21 M-8 -36 L-8 -21 M9 -36 L9 -21", "none", stroke="#a8561f", sw=.8)
    out += rect(-24, -20, 48, 5, "#ffffff", 2, stroke="#7f97ad", sw=.8)
    sh = "M-23 -13 L23 -13 L33 -4 C27 8 31 22 30 34 C28 46 12 50 0 57 C-12 50 -28 46 -30 34 C-31 22 -27 8 -33 -4 Z"
    out += path(sh, "#a9cfe0", stroke="#e8f0f4", sw=1.6)
    out += path("M-30 32 C-27 28 -23 28 -20 32 C-17 35 -13 35 -10 32 C-7 28 -3 28 0 32 C3 35 7 35 10 32 C13 28 17 28 20 32 C23 35 27 35 30 32 "
                "C29 46 12 50 0 57 C-12 50 -29 46 -30 32 Z", "#ffffff")
    out += path("".join(f"M0 9 L{r1(19 * math.cos(math.radians(a)))} {r1(9 + 15 * math.sin(math.radians(a)))}" for a in range(15, 360, 30)),
                "none", stroke="#d8c24a", sw=1)
    out += path("M-23 4 C-14 4 -8 6 -3 9 L-2 4 L2 4 L3 9 C8 6 14 4 23 4 C18 11 10 14 3 14 L0 22 L-3 14 C-10 14 -18 11 -23 4 Z", "#d9a92e",
                stroke="#8a6a1c", sw=.6)
    return out + arc_text("UNITED STATES", 78, 0, 17, "#1f3550", span=86, weight="400") + \
        arc_text("AIR FORCE", 78, 180, 17, "#1f3550", span=60, weight="400", inside=True)


def _army():
    out = circle(0, 0, 99, "#cfae22") + circle(0, 0, 99, "none", stroke="#a88a14", sw=1.6)
    out += circle(0, 0, 73, "#c3d4ea", stroke="#a88a14", sw=1.6)
    # flags on slanting staffs
    out += path("M-51 -40 L-17 0 C-26 8 -36 12 -46 22 C-50 22 -56 16 -58 10 C-54 -4 -58 -20 -51 -40 Z", "#ffffff", stroke="#7a8496", sw=.6)
    out += path("M-51 -40 L-30 -15 C-36 -8 -42 -2 -50 2 C-55 -8 -57 -24 -51 -40 Z", "#26408c")
    out += path("M-29 -14 C-32 0 -46 6 -57 8 M-23 -7 C-28 6 -42 12 -52 18 M-18 -1 C-24 10 -36 14 -46 21", "none", stroke=RED, sw=3.4)
    out += "".join(circle(px, py, 1.5, "#ffffff") for px, py in ((-49, -28), (-51, -18), (-44, -22), (-46, -12), (-38, -15), (-51, -8), (-42, -5)))
    out += path("M50 -46 C62 -30 66 -8 60 8 C48 4 34 0 16 1 C26 -14 40 -28 50 -46 Z", "#ffffff", stroke="#7a8496", sw=.7)
    out += path("M32 -8 C38 -18 50 -16 54 -8 C48 0 38 4 30 0 Z", "#2a4a94") + path("M50 -46 L47 -14", "none", stroke="#c9a227", sw=1.4)
    # musket, sword and pike behind the cuirass; liberty cap; scroll
    out += path("M-34 -40 L-4 4 M22 -36 L6 4 M0 -24 L0 6", "none", stroke="#2c3444", sw=4)
    out += path("M20 -40 L26 -44 L24 -34 Z", "#2c3444")
    out += path("M-12 -30 C-12 -44 -6 -51 1 -51 C8 -49 11 -40 10 -30 C4 -27 -6 -27 -12 -30 Z", "#d4203a", stroke="#8a1424", sw=.8)
    out += path("M-28 -58 C-20 -68 22 -66 32 -56 C34 -50 28 -46 22 -48 C10 -54 -8 -54 -16 -52 C-22 -50 -28 -52 -28 -58 Z", "#ffffff",
                stroke="#b89a1c", sw=1.6)
    out += path("M-16 -58 C-4 -61 12 -60 24 -54", "none", stroke="#8a93a4", sw=1.4)
    # cannon, mortar and cuirass in gold
    out += path("M-58 36 L-18 10 L-10 22 L-34 38 L-54 46 Z", "#d9b51e", stroke="#8f7410", sw=1)
    out += path("M20 6 C32 -6 46 2 56 12 L68 26 L62 40 C56 32 48 26 38 26 L20 22 Z", "#d9b51e", stroke="#8f7410", sw=1)
    out += path("M-16 0 C-8 6 8 6 16 0 L20 10 C14 18 14 28 20 40 C24 50 14 53 0 53 C-14 53 -24 50 -20 40 C-14 28 -14 18 -20 10 Z", "#dcb920",
                stroke="#8f7410", sw=1.2)
    out += path("M-13 12 C-5 17 5 17 13 12 M-12 20 C-5 25 5 25 12 20 M0 26 L0 50", "none", stroke="#f3e07a", sw=2)
    for px, py in ((-39, 47), (-29, 47), (-34, 38), (30, 40), (43, 40)):
        out += circle(px, py, 6.2, "#20242e") + circle(px - 2, py - 2, 1.5, "#8a93a4")
    out += (f'<text x="0" y="67" text-anchor="middle" font-family="{OLDSERIF}" font-weight="700" font-size="13" letter-spacing="1.6" '
            f'fill="#c8203a">1775</text>')
    return out + arc_text("DEPARTMENT OF THE ARMY", 79, 0, 16, "#1c1c1c", span=162) + \
        arc_text("UNITED STATES OF AMERICA", 79, 180, 16, "#1c1c1c", span=162, inside=True) + \
        circle(-86, 0, 2.2, "#1c1c1c") + circle(86, 0, 2.2, "#1c1c1c")


def _navy():
    out = circle(0, 0, 90, "#0d4a94") + rope(94, "#d0a93e", "#8f6c1c", 11, 72)
    out += circle(0, 0, 67, "#ffffff", stroke="#a9c4dc", sw=1.6)
    # the chain
    for i in range(24):
        a = math.radians(i * 15)
        out += (f'<ellipse cx="{r1(61.5 * math.cos(a))}" cy="{r1(61.5 * math.sin(a))}" rx="{6.6 if i % 2 else 5}" ry="{3.2 if i % 2 else 1.4}" '
                f'transform="rotate({i * 15 + 90} {r1(61.5 * math.cos(a))} {r1(61.5 * math.sin(a))})" fill="none" stroke="#3c4450" '
                f'stroke-width="1.9"/>')
    out += path("M-36 -46 L-20 -30 M-20 -53 L-10 -30 M0 -56 L0 -32 M20 -53 L10 -30 M36 -46 L20 -30", "none", stroke="#4a5058", sw=1.6)
    # eagle over an anchor
    wing = ("M9 -6 C16 -10 18 -22 26 -28 C32 -32 40 -32 48 -36 C46 -20 42 -6 36 4 C30 14 20 18 9 14 Z")
    lines = "M14 8 C22 2 26 -10 30 -24 M17 13 C28 4 34 -8 39 -26 M26 14 C34 6 40 -8 45 -30"
    w = path(wing, "#7a4e2c", stroke="#3e2512", sw=1.2) + path(lines, "none", stroke="#c79a6c", sw=1)
    out += w + g(w, s=-1, sy=1)
    out += path("M-12 38 L0 46 L14 38 L8 28 L-8 28 Z", "#a4714a", stroke="#5a3a20", sw=.8)
    out += path("M-36 32 L38 28", "none", stroke="#c9a53c", sw=4.4)
    out += path("M-28 18 C-38 24 -40 40 -24 44 M-34 14 L-26 20 L-34 25 Z M-30 41 L-20 42 L-26 49 Z", "none", stroke="#c9a53c", sw=3.6, join="round")
    out += circle(40, 28, 5, "none", stroke="#c9a53c", sw=3) + path("M26 38 C22 26 28 14 38 16 C46 20 42 34 32 38 L30 48", "none", stroke="#b8933a", sw=2.4)
    out += path("M-16 6 L16 6 L16 -4 C10 -10 -10 -10 -16 -4 Z", "#1f2a5c") + shield_us(0, 3, 13, 29, 9)
    out += path("M-9 -4 C-9 -12 -6 -19 1 -19 C7 -19 9 -13 9 -4 Z", "#ffffff", stroke="#7a8088", sw=.9)
    out += path("M-6 -16 L-13 -14 L-11 -9 L-5 -11 Z", "#d9a92e") + circle(-2, -14.6, 1.1, "#1a1a1a")
    return out + arc_text("UNITED", 70, -53, 17, "#e6d98a", span=62) + arc_text("STATES", 70, 53, 17, "#e6d98a", span=62) + \
        arc_text("NAVY", 70, 180, 17, "#e6d98a", span=42, inside=True)


def _marine():
    out = circle(0, 0, 86, "#17161a") + rope(93, "#d2b23a", "#2a2208", 13, 56)
    out += circle(0, 0, 64, "#e01f26", stroke="#e8902c", sw=2.6)
    out += egA(0, 6, .8)
    return out + arc_text("UNITED STATES", 69, 0, 18, "#ffffff", span=122) + \
        arc_text("MARINE CORPS", 69, 180, 18, "#ffffff", span=112, inside=True)


def egA(x, y, s=1, c="#e4c22e", dk="#7a5c10", globe="#f4f4f6", sea="#8b90ac"):
    """The eagle, globe and anchor, about 100 wide and 110 tall at s=1."""
    # anchor on its slant behind the globe
    a = path("M42 -34 L-30 46", "none", stroke=dk, sw=9) + path("M42 -34 L-30 46", "none", stroke=c, sw=6.4)
    a += path("M27 -40 L50 -17", "none", stroke=dk, sw=9.4) + path("M28 -39 L49 -18", "none", stroke=c, sw=6.6)
    a += circle(48, -39, 6.6, "none", stroke=dk, sw=6) + circle(48, -39, 6.6, "none", stroke=c, sw=3.8)
    a += path("M-62 2 C-66 32 -44 58 -6 60 L-2 70 L16 54 L-6 44 L-6 50 C-30 50 -46 32 -46 8 L-38 10 L-50 -12 L-68 6 Z", c, stroke=dk, sw=1.8,
              join="round")
    # globe
    a += circle(-2, 20, 29, globe, stroke="#4a4e60", sw=1.8)
    a += path("M-27 5 L23 5 M-30 13 L26 13 M-31 21 L27 21 M-30 29 L26 29 M-26 37 L22 37", "none", stroke=sea, sw=2)
    a += path("M-16 -4 C-8 -8 0 -4 1 3 C-1 10 -7 9 -9 16 C-14 16 -20 8 -22 2 Z", c, stroke=dk, sw=1)
    a += path("M-3 17 C6 13 19 19 20 27 C17 35 8 39 5 46 C0 40 -2 30 -5 24 Z", c, stroke=dk, sw=1)
    # eagle on top
    w = "M3 -28 C12 -38 28 -44 54 -42 C48 -34 42 -31 36 -30 C32 -25 26 -23 21 -23 C17 -18 10 -17 5 -18 Z"
    ln = "M8 -25 C20 -34 32 -37 45 -38 M8 -21 C18 -27 26 -29 36 -30"
    wing = path(w, c, stroke=dk, sw=1.5, join="round") + path(ln, "none", stroke=dk, sw=1.2)
    a += wing + g(wing, s=-1, sy=1)
    a += path("M-7 -30 C-8 -20 -6 -12 -9 -6 L0 -9 L9 -6 C6 -12 8 -20 7 -30 Z", c, stroke=dk, sw=1.4, join="round")
    a += path("M-5 -29 C-6 -38 -1 -44 5 -43 C8 -42 9 -40 9 -38 L14 -36 L8 -34 C7 -32 6 -30 5 -28 Z", c, stroke=dk, sw=1.3, join="round")
    return g(a, x, y, s)


def _coast():
    out = circle(0, 0, 91, "#5aa7dc") + rope(95, "#eac52c", "#b08a14", 9, 72)
    one = path("M34 -46 L-26 38", "none", stroke="#c98a14", sw=13) + path("M34 -46 L-26 38", "none", stroke="#f6d21c", sw=9.6)
    one += path("M16 -65 L64 -22", "none", stroke="#c98a14", sw=14) + path("M17 -64 L63 -23", "none", stroke="#f6d21c", sw=10.4)
    one += circle(52, -56, 8, "none", stroke="#c98a14", sw=5.6) + circle(52, -56, 8, "none", stroke="#f6d21c", sw=3.4)
    one += path("M-64 6 L-46 26 L-54 26 C-52 40 -42 50 -24 52 L-28 44 L-4 57 L-10 69 L-14 65 C-30 62 -48 60 -58 54 C-62 44 -64 34 -66 28 L-70 26 Z",
                "#f6d21c", stroke="#c98a14", sw=2.2, join="round")
    out += one + g(one, s=-1, sy=1)
    out += circle(0, 0, 49, "#ffffff", stroke="#1f5fa4", sw=2.6) + circle(0, 0, 31, "#ffffff", stroke="#1f5fa4", sw=2)
    out += shield_us(0, -20, 18, 40, 9)
    return out + arc_text("UNITED STATES COAST GUARD", 35, 0, 11.6, "#24466e", span=236) + \
        arc_text("1790", 35, 180, 12, "#24466e", span=36, inside=True)


def minuteman(f="#efe9da", k="#1c1a1c", wood="#cfc6b0", fold="#8f8672"):
    """The Minute Man: hat, open shirt, breeches, musket across the body, plough at
    his feet; 80 wide and 136 tall round the origin."""
    b = path("M36 -46 L-22 28 L-26 36 L-20 34 L40 -44 Z", wood, stroke=k, sw=1.2)
    b += path("M-20 70 L-12 28 C-14 14 -8 8 -4 2 L18 2 C20 16 18 28 16 40 L22 70 L6 70 L4 36 L-6 70 Z", f, stroke=k, sw=1.6, join="round")
    b += path("M-12 28 L-4 30 L-8 44 L-14 40 Z M4 34 L16 36 L18 48 L6 48 Z", k)
    b += path("M-14 -38 C-22 -28 -26 -14 -24 -6 L-10 6 L-6 0 L-14 -10 L-10 -22 L-8 4 L18 4 L16 -18 L24 -12 L28 -22 L16 -38 C8 -44 -4 -44 -14 -38 Z", f,
              stroke=k, sw=1.6, join="round")
    b += path("M-2 -40 L2 -8 L6 -40 M-8 -20 L-6 0 M10 -26 L12 0", "none", stroke=fold, sw=1.6)
    b += path("M-6 -42 L-6 -52 C-8 -60 8 -62 10 -52 L10 -46 L4 -40 Z", f, stroke=k, sw=1.4)
    b += path("M-14 -54 C-8 -58 -6 -66 2 -66 C10 -66 12 -60 18 -58 C12 -53 -6 -51 -14 -54 Z", f, stroke=k, sw=1.6)
    b += path("M-8 -52 C-10 -46 -8 -42 -4 -42 L-4 -50 Z", k)
    b += path("M-36 70 C-28 62 -18 64 -14 70 Z M22 44 C30 40 34 46 42 44 L24 52 L26 70 L16 70 Z", f, stroke=k, sw=1.2)
    return b


def _guard(ring="#0f5a9e", field="#e8192c"):
    out = circle(0, 0, 100, ring) + circle(0, 0, 71, field, stroke="#c4d2ea", sw=1.8)
    out += minuteman()
    out += star(-85, 14, 9, "#ffffff") + star(85, 14, 9, "#ffffff")
    return out + arc_text("NATIONAL GUARD", 76, 0, 25, "#ffffff", span=138, family="'Arial Narrow',Arial,sans-serif", weight="900") + \
        arc_text("ALWAYS READY ALWAYS THERE", 80, 180, 12.4, "#ffffff", span=122, family=SANS, weight="800", inside=True)


def _space():
    out = circle(0, 0, 97, "#0d1a3c", stroke="#c3c9d2", sw=5) + circle(0, 0, 71, "#122a5a", stroke="#c3c9d2", sw=2)
    out += "".join(circle(px, py, 1.5, "#e8edf4") for px, py in ((-40, -34), (-52, 4), (34, -44), (48, -14), (42, 30), (-30, 46), (16, 54), (-18, -54)))
    out += path("M-58 26 C-30 48 38 34 60 -16", "none", stroke="#dfe5ec", sw=4)
    out += path("M0 -48 L26 44 L0 24 L-26 44 Z", "#c3c9d2", stroke="#5a6472", sw=1.6) + path("M0 -48 L0 24 L-26 44 Z", "#eef1f5")
    return out + arc_text("UNITED STATES", 78, 0, 16, "#eef1f5", span=92, family=SANS) + \
        arc_text("SPACE FORCE", 78, 180, 16, "#eef1f5", span=80, family=SANS, inside=True)


def _merchant():
    out = circle(0, 0, 97, "#f4f1e4", stroke="#c9a53c", sw=5) + circle(0, 0, 71, "#12356e", stroke="#c9a53c", sw=2.4)
    out += path("M0 -44 L0 48 M-22 -26 L22 -26", "none", stroke="#e0bd4a", sw=8)
    out += circle(0, -51, 8, "none", stroke="#e0bd4a", sw=5) + path("M-42 14 C-38 40 -18 54 0 54 C18 54 38 40 42 14", "none", stroke="#e0bd4a", sw=8)
    out += path("M-52 24 L-42 2 L-32 22 Z M52 24 L42 2 L32 22 Z", "#e0bd4a") + shield_us(0, -18, 17, 42, 9)
    return out + arc_text("MERCHANT MARINE", 78, 0, 16, "#12356e", span=112) + arc_text("UNITED STATES", 78, 180, 16, "#12356e", span=88, inside=True)


def _army_mark():
    """The Army's dark emblem: the arms' eagle on green inside a black lettered ring."""
    out = circle(0, 0, 97, "#15201a", stroke="#b59a2e", sw=5) + circle(0, 0, 69, "#1d4a3a", stroke="#b59a2e", sw=2)
    out += "".join(star(r1(83 * math.cos(math.radians(a))), r1(83 * math.sin(math.radians(a))), 5, "#e8dfa0")
                   for a in (-14, 4, 22, 40, 140, 158, 176, 194))
    out += circle(0, -44, 13, "#2a4f9c", stroke="#e8ecf0", sw=3) + "".join(
        circle(r1(7 * math.cos(math.radians(a))), r1(-44 + 7 * math.sin(math.radians(a))), 1.8, "#ffffff") for a in range(0, 360, 60))
    out += g(eagle_up("#5a4428", "#2a1e10"), 0, 4, 1.06)
    return out + arc_text("UNITED STATES", 76, 0, 21, "#d9c24a", span=112) + arc_text("ARMY", 76, 180, 21, "#d9c24a", span=44, inside=True)


_SEALS = {"air": _air, "army": _army, "army_mark": _army_mark, "navy": _navy, "marine": _marine, "coast": _coast, "guard": _guard, "space": _space,
          "merchant": _merchant}


def seal(kind, cx, cy, r):
    return g(_SEALS[kind](), cx, cy, round(r / 100, 4))


# ------------------------------------------------------------------ ribbons

def bar(x, y, w, h, stripes, edge="#17161a", sw=1):
    """A campaign ribbon bar; stripes are (colour, relative width)."""
    tot = sum(n for _, n in stripes)
    out, px = "", x
    for c, n in stripes:
        ww = w * n / tot
        out += rect(round(px, 2), y, round(ww + .1, 2), h, c)
        px += ww
    return out + rect(x, y, w, h, "none", stroke=edge, sw=sw)


def _mirror(half, mid):
    """Stripes that read the same from either edge."""
    return half + mid + half[::-1]


T = "#e0bf8a"
RIBBONS = {
    "southwest_asia": _mirror([("#17161a", 2), (T, 9), ("#1c76a8", 4), ("#ffffff", 4), ("#c8322c", 4), (T, 13), ("#2f8a45", 7)], [("#17161a", 3)]),
    "gwot": _mirror([("#2a4a9c", 5), ("#e8c62c", 5), ("#c8202e", 3), ("#ffffff", 4), ("#5a80cc", 14)], [("#5a80cc", 2)]),
    "gwot_exp": _mirror([("#5a9ad4", 6), ("#e8c62c", 3), ("#1f3a8a", 3), ("#e8c62c", 3), ("#c8202e", 3)], [("#ffffff", 8)]),
    "korea": _mirror([("#ffffff", 1), ("#4f8fd0", 14)], [("#ffffff", 3)]),
    "vietnam": _mirror([("#1f7a44", 4), ("#f2c21c", 16), ("#c8322c", 2), ("#f2c21c", 5), ("#c8322c", 2)], [("#f2c21c", 6)]),
    "afghanistan": _mirror([("#3f7a35", 3), ("#d8202e", 8), ("#17161a", 6), ("#ffffff", 9), ("#d8202e", 2), ("#ffffff", 1)], [("#2a5aa8", 3)]),
    "iraq": _mirror([("#d8202e", 6), ("#ffffff", 3), ("#1f7a44", 2), ("#ffffff", 3), ("#17161a", 5)], [(T, 14)]),
    "ww2": _mirror([("#2a4a9c", 2), ("#2f9a8a", 3), ("#e8c62c", 3), ("#e07a2c", 3), ("#2f9a8a", 2), ("#2a4a9c", 2), ("#ffffff", 1)], [("#e01f2c", 17)]),
}
P = "#4a2a6e"
MEDAL_RIBBON = {
    "af_cross": _mirror([("#b8323c", 2.2), ("#eef2f4", .7)], [("#7fb4c4", 19)]),
    "air": _mirror([("#26407e", 2.4), ("#e0a548", 3.8)], [("#26407e", 12)]),
    "bronze_star": _mirror([("#ffffff", .7), ("#c8203c", 10.2), ("#ffffff", 1.3)], [("#1f5a9c", 2.8)]),
    "defense_dsm": _mirror([("#8fbbdc", 6), ("#f6e01c", 5.8)], [("#c8281c", 3)]),
    "defense_ssm": _mirror([("#f0d62c", 3), ("#6f9cc0", 4.4), ("#ffffff", 4.2)], [("#d8202e", 3)]),
    "dfc": _mirror([("#24509c", 1.6), ("#eef2f6", 2.4), ("#24509c", 7.6), ("#ffffff", 1)], [("#c8202e", 1.6)]),
    "af_dsm": _mirror([("#d0ab4c", 1.4), ("#27448e", 4.4), ("#d0ab4c", 1)], [("#f4f0e8", 8.4)]),
    "cg_dsm": _mirror([("#5c2a66", 5), ("#ffffff", 1.4)], [("#4a64c4", 21)]),
    "navy_dsm": _mirror([("#34246e", 10.4)], [("#f0cc2c", 5.6)]),
    "dsc": _mirror([("#c83440", 1.8), ("#eef0f4", 1)], [("#2a5cb4", 19)]),
    "army_dsm": _mirror([("#dc3038", 6.4), ("#ffffff", .5), ("#2a3f8c", 1)], [("#eceef0", 10.6)]),
    "homeland": _mirror([("#22509c", 3), ("#a4d0f0", 4), ("#ffffff", 4), ("#b82438", 1.6), ("#ffffff", .8)], [("#4a4a52", 1)]),
    "legion_of_merit": _mirror([("#f6e8ec", .7)], [("#cc2448", 22)]),
    "msm": _mirror([("#b8203c", 2.4), ("#ffffff", 4)], [("#b8203c", 11)]),
    "navy_cross": _mirror([("#26396e", 11.6)], [("#f6f6f8", 5.8)]),
    "purple_heart": _mirror([("#f4eef8", 1.8)], [("#7a48a8", 22)]),
    "silver_star": _mirror([("#24509c", 1.6), ("#ffffff", .7), ("#24509c", 4.4), ("#ffffff", 4.6)], [("#c42030", 4)]),
    "soldiers": _mirror([("#2a50ac", 7)], [("#b8243c", 1), ("#f4eef0", 1)] * 6 + [("#b8243c", 1)]),
    "navy_marine": [("#26396e", 8), ("#f0cc2c", 8), ("#c42030", 8)],
    "army_commend": _mirror([("#ffffff", 1), ("#2a7a4a", 6), ("#ffffff", 1), ("#2a7a4a", 1), ("#ffffff", 1)], [("#2a7a4a", 6)]),
    "joint_commend": _mirror([("#2a7a4a", 4), ("#ffffff", 2)], [("#8fbbdc", 14)]),
    "pow": _mirror([("#c42030", 1), ("#ffffff", 1.6), ("#26396e", 1.6), ("#ffffff", 3)], [("#17161a", 11)]),
    "gallantry": _mirror([("#2a7a4a", 1), ("#f2c21c", 7)], [("#c42030", 9)]),
    "civilian_freedom": _mirror([("#2a4a9c", 5), ("#ffffff", 1.6), ("#c42030", 1.6), ("#ffffff", 1.6)], [("#c9a24a", 6)]),
}
MEDAL_RIBBON.update(RIBBONS)
MEDAL_RIBBON.update({
    "iraq_medal": _mirror([("#b8242e", 6), ("#ffffff", 2.4), ("#2a6a45", 1.2), ("#ffffff", 2.4), ("#17161a", 5)], [("#e2e4da", 13)]),
    "gwot_exp_medal": _mirror([("#7fc0e4", 4.6), ("#1f2f5c", 1.6), ("#ffffff", .8), ("#1f2f5c", 1.4), ("#d8d84a", 1.8), ("#3a6ab0", .9), ("#d8d84a", 1)],
                              [("#c8202e", 3.4)]),
    "korea_defense": _mirror([("#1c3a34", 5.4), ("#ffffff", 3.6), ("#17161a", 1), ("#a9a04a", .9), ("#17161a", 2)], [("#1f2a6e", 9)]),
})


def ribbon(stripes, w=26, top=0, side=17, foot=6, bottom=27):
    """A hanging ribbon centred on x=0: straight to `side`, then tapering to `foot` wide at `bottom`."""
    tot, x, out = sum(n for _, n in stripes), -w / 2, ""

    def low(px):
        a = abs(px)
        return bottom if a <= foot / 2 + 1e-6 else bottom - (bottom - side) * (a - foot / 2) / (w / 2 - foot / 2)
    for c, n in stripes:
        x2 = x + w * n / tot
        pts = [(x, top), (x2, top), (x2, low(x2))]
        pts += [(b, bottom) for b in (foot / 2, -foot / 2) if x < b < x2] + [(x, low(x))]
        out += poly([(round(a, 2), round(b, 2)) for a, b in pts], c)
        x = x2
    edge = [(-w / 2, top), (w / 2, top), (w / 2, side), (foot / 2, bottom), (-foot / 2, bottom), (-w / 2, side)]
    return out + poly(edge, "none", stroke="#3a3f4a", sw=.35) + line(-w / 2, top + .3, w / 2, top + .3, "#ffffff", .5, .5)


def _bar_ribbon(stripes, w, h, c=GOLD, dk=GOLD_D):
    return ribbon(stripes, w, 0, h, w, h) + rect(-w / 2 - 1.2, h, w + 2.4, 2.6, c, .8, stroke=dk, sw=.4) + \
        line(-w / 2, h + .8, w / 2, h + .8, "#ffffff", .5, .6)


def _loop(y, c=GOLD, dk=GOLD_D):
    return circle(0, y, 1.7, "none", stroke=dk, sw=1.3) + circle(0, y, 1.7, "none", stroke=c, sw=.7)


def disc(cy, r, c, dk, lt, rings=1):
    out = circle(0, cy, r, c, stroke=dk, sw=.8) + circle(-r * .18, cy - r * .22, r * .66, lt, .35)
    if rings:
        out += circle(0, cy, r * .82, "none", stroke=dk, sw=.45)
    return out


def _wreath(cy, r, c="#5c8a5c", dk="#2f5a3a", n=22, size=2.6, gap=0):
    out = circle(0, cy, r, "none", stroke=dk, sw=1.2)
    for i in range(n):
        a = 360 / n * i
        if gap and abs((a + 90) % 360 - 0) < gap:
            continue
        t, off = math.radians(a), .9 if i % 2 else -.9
        out += ellipse(r1((r + off) * math.cos(t)), r1(cy + (r + off) * math.sin(t)), size, size * .42, c, rotate=r1(a + (52 if i % 2 else 128)))
    return out


def _small_eagle(cy, s, c, dk, shield=None):
    """A spread eagle seen from the front, 20 wide at s=1."""
    d = ("M0 -5.6 C1.6 -5.6 2 -4 1.7 -2.8 C4 -5.4 7 -6.6 10.4 -6.2 C9.8 -3 7.4 0 3.2 1.4 L2.2 4.6 L4 7 L0 5.8 L-4 7 L-2.2 4.6 L-3.2 1.4 "
         "C-7.4 0 -9.8 -3 -10.4 -6.2 C-7 -6.6 -4 -5.4 -1.7 -2.8 C-2 -4 -1.6 -5.6 0 -5.6 Z")
    out = path(d, c, stroke=dk, sw=.5, join="round") + path("M3 -1.6 C5 -3.4 7 -4.6 9.4 -5.2 M-3 -1.6 C-5 -3.4 -7 -4.6 -9.4 -5.2", "none", stroke=dk, sw=.4)
    if shield:
        out += path("M-1.9 -1.6 L1.9 -1.6 L1.9 1.4 L0 3.2 L-1.9 1.4 Z", shield, stroke=dk, sw=.35)
    return g(out, 0, cy, s)


def facet_star(cx, cy, r, c, dk, lt, inner=.4, rot=-90):
    """A five-pointed star with each point split light and dark."""
    out = ""
    for i in range(5):
        a = math.radians(rot + i * 72)
        tip = (cx + r * math.cos(a), cy + r * math.sin(a))
        for sgn, col in ((-1, lt), (1, c)):
            b = a + sgn * math.radians(36)
            out += poly([(cx, cy), tip, (cx + r * inner * math.cos(b), cy + r * inner * math.sin(b))], col)
    return out + star(cx, cy, r, "none", inner, rot, stroke=dk, sw=.6)


def _pattee(cy, r, c, dk, lt, w=.2, flare=.42):
    """A cross with flaring arms."""
    d = ""
    for a in range(0, 360, 90):
        t = math.radians(a)
        cs, sn = math.cos(t), math.sin(t)
        pts = [(r * .16, -r * w), (r * .62, -r * w * 1.15), (r, -r * flare), (r * 1.03, 0), (r, r * flare), (r * .62, r * w * 1.15), (r * .16, r * w)]
        d += _p([(px * cs - py * sn, cy + px * sn + py * cs) for px, py in pts])
    return path(d, c, stroke=dk, sw=.7, join="round") + circle(0, cy, r * .24, c) + \
        path(f"M0 {r1(cy - r * .9)} L0 {r1(cy + r * .9)} M{r1(-r * .9)} {r1(cy)} L{r1(r * .9)} {r1(cy)}", "none", .55, lt, 1)


def _p(pts):
    return "M" + "L".join(f"{r1(a)} {r1(b)}" for a, b in pts) + "Z"


def _rays(cy, r, n, inner, c, dk, sw=.5):
    pts = []
    for i in range(2 * n):
        a = math.radians(-90 + i * 180 / n)
        rr = r if i % 2 == 0 else r * inner
        pts.append((rr * math.cos(a), cy + rr * math.sin(a)))
    return poly(pts, c, stroke=dk, sw=sw)


def _starry(w, h, c="#6fa8d8"):
    """The Medal of Honor's light blue neck pad with thirteen stars."""
    k = 5
    out = poly([(-w / 2 + k, 0), (w / 2 - k, 0), (w / 2, k), (w / 2, h - k), (w / 2 - k, h), (-w / 2 + k, h), (-w / 2, h - k), (-w / 2, k)], c,
               stroke="#4a86b8", sw=.5)
    for px, py in ((0, .14), (-.24, .26), (.24, .26), (0, .4), (-.32, .5), (.32, .5), (-.13, .58), (.13, .58), (0, .74), (-.26, .78), (.26, .78),
                   (-.13, .92), (.13, .92)):
        out += star(r1(px * w), r1(py * h), 1.3, "#ffffff")
    return out


# each pendant hangs below its ribbon; y=0 is the ribbon's top edge
def _m_af_cross():
    c = 44
    a = "#c08a3c"
    out = rect(-2.8, c - 17, 5.6, 34, a, stroke="#6a4414", sw=.7) + rect(-16.6, c - 2.8, 33.2, 5.6, a, stroke="#6a4414", sw=.7)
    out += line(-1, c - 16, -1, c + 16, "#f0d48a", .9) + line(-15.6, c - 1, 15.6, c - 1, "#f0d48a", .9)
    return _loop(24.4, SIL, SIL_D) + out + _wreath(c, 9.6, "#a9b88a", "#6a7a4a", 22, 2.3) + _small_eagle(c, .82, "#eab54a", "#7a4e14")


def _m_air():
    c = 49.5
    return _loop(26) + path("M0 28 L2.2 32 L0 37 L-2.2 32 Z", BRZ, stroke=BRZ_D, sw=.5) + _rays(c, 13.6, 16, .74, BRZ, BRZ_D) + \
        disc(c, 9.2, "#c6a468", BRZ_D, BRZ_L, 0) + path(f"M-7 {c + 3} C-3 {c - 6} 2 {c - 6} 7 {c - 4} C4 {c - 1} 2 {c + 1} 1 {c + 5} C-2 {c + 3} -5 {c + 5} -7 {c + 3} Z",
                                                       "#a5834a", stroke=BRZ_D, sw=.5) + path(f"M-3 {c + 1} L4 {c - 2} M-2 {c + 3} L2 {c}", "none", stroke=BRZ_L, sw=.6)


def _m_bronze():
    return _loop(27.6) + facet_star(0, 42.6, 14.6, "#8e8a2a", "#4a4410", "#d6d07a", .4) + facet_star(0, 42.6, 3.4, "#b8b048", "#4a4410", "#eeeaa8")


def _m_defense(c, dk, lt, bird, sh):
    y = 48
    out = path("M0 26 L4 31 L6 35 L-6 35 L-4 31 Z", c, stroke=dk, sw=.6) + circle(0, y, 13.6, c, stroke=dk, sw=.9) + circle(0, y, 10.6, "#a4c4de", stroke=dk, sw=.6)
    out += "".join(circle(r1(12.1 * math.cos(math.radians(a))), r1(y + 12.1 * math.sin(math.radians(a))), .8, lt) for a in range(0, 360, 24))
    out += path(f"M-9 {y + 8} L8 {y + 3} M9 {y + 8} L-8 {y + 3} M0 {y + 10} L0 {y + 3}", "none", stroke=dk, sw=1.1)
    return out + _small_eagle(y - 1.4, 1.36, bird, dk, sh)


def _m_dfc():
    y, c, dk, lt = 47, "#b8ae32", "#5a5410", "#ece68c"
    ray = "".join(f"M{r1(3 * math.cos(t))} {r1(y + 3 * math.sin(t))}L{r1(12.4 * math.cos(t))} {r1(y + 12.4 * math.sin(t))}"
                  for t in [math.radians(q + d) for q in (45, 135, 225, 315) for d in (-22, -13, -4, 4, 13, 22)])
    out = line(0, 21, 0, 34, dk, 2) + line(0, 21, 0, 34, c, 1.1) + path(ray, "none", stroke=dk, sw=2.2) + path(ray, "none", stroke=c, sw=1.4)
    out += _pattee(y, 14.6, c, dk, lt, .2, .42)
    blade = f"M0 {y} C3 {y - 3} 9 {y - 3.4} 13.4 {y - 1} C9 {y + 2} 4 {y + 2} 0 {y} C-4 {y - 2} -9 {y - 2} -13.4 {y + 1} C-9 {y + 3.4} -3 {y + 3} 0 {y} Z"
    out += path(blade, lt, stroke=dk, sw=.6)
    return out + circle(0, y, 2, c, stroke=dk, sw=.6)


def _m_af_dsm():
    y = 47
    out = path("M-5 23.4 L5 23.4 L0 30 Z", "#d9b45a", stroke="#8a6420", sw=.6) + line(0, 28, 0, 34, "#8a6420", 1.6) + _rays(y, 15.4, 13, .42, "#dcae54", "#8a6420") + _rays(y, 10.6, 26, .7, "#f2d58c", "#a87c30", .3)
    out += "".join(circle(r1(11.4 * math.cos(math.radians(a))), r1(y + 11.4 * math.sin(math.radians(a))), .7, "#fbf4dc") for a in range(-76, 284, 28))
    return out + circle(0, y, 5.2, "#17203c", stroke="#8a6420", sw=.8) + ellipse(-1.4, y - 1.8, 2, 1.1, "#5a6c9c")


def _m_disc(c, dk, lt, y=47.5, r=14, body=""):
    return _loop(y - r - 2, c, dk) + disc(y, r, c, dk, lt) + body


def _m_cg_dsm():
    y = 48
    ship = (path(f"M-9 {y + 4} C-6 {y - 1} -1 {y - 3} 0 {y - 8} L2 {y - 8} L2 {y - 3} C5 {y - 2} 6 {y + 1} 8 {y + 4} C3 {y + 6} -4 {y + 6} -9 {y + 4} Z", "#4a1e10") +
            path(f"M-9 {y + 7} C-4 {y + 5} 4 {y + 9} 9 {y + 7}", "none", stroke="#8a4420", sw=1))
    return _m_disc("#e09a62", "#8a4a22", "#ffe0c0", y, 14.4, ship)


def _m_navy_dsm():
    y = 48.4
    out = circle(0, y, 12.6, "#d6c078", stroke="#7a6424", sw=.8) + circle(0, y, 10.2, "none", stroke="#26396e", sw=1.6) + circle(0, y, 8.6, "#e4d295", stroke="#7a6424", sw=.5)
    out += path(f"M-1 {y - 6} C2 {y - 6} 2 {y - 3} 1 {y - 2} L4 {y + 2} L1 {y + 2} L3 {y + 7} L-3 {y + 7} L-1 {y + 1} L-4 {y - 1} L-1 {y - 3} Z", "#a58c42")
    return out + facet_star(0, 30.6, 5.6, "#e8dcae", "#7a6424", "#fffbe8", .45) + path("M0 27.6 L0 33.4 M-1.8 29.4 L1.8 29.4 M-2.2 31.6 C-1.6 34 1.6 34 2.2 31.6", "none", stroke="#26396e", sw=.7)


def _m_dsc():
    y, c, dk, lt = 44.4, "#a89a5c", "#4a4220", "#e0d6a4"
    out = rect(-2.4, y - 16, 4.8, 33, c, stroke=dk, sw=.7) + rect(-15.4, y - 2.4, 30.8, 4.8, c, stroke=dk, sw=.7)
    for px, py, q in ((0, y - 16, 0), (15.4, y, 90), (0, y + 17, 180), (-15.4, y, 270)):
        out += g(path("M-3.2 2.4 L-3.2 0 L0 -2.6 L3.2 0 L3.2 2.4 Z", c, stroke=dk, sw=.6), px, py, rotate=q)
    out += line(-1, y - 14, -1, y + 15, lt, .8) + line(-14, y - 1, 14, y - 1, lt, .8)
    out += path(f"M-9 {y + 5} C-5 {y + 9} 5 {y + 9} 9 {y + 5} L7 {y + 8} C3 {y + 11} -3 {y + 11} -7 {y + 8} Z", c, stroke=dk, sw=.5)
    wing = f"M1.4 {y - 2} C3 {y - 7} 7 {y - 10} 10.4 {y - 11} C10 {y - 5} 7 {y} 2 {y + 3} Z"
    w = path(wing, lt, stroke=dk, sw=.6)
    return out + w + g(w, s=-1, sy=1) + path(f"M-2 {y - 4} C-2 {y - 8} 2 {y - 8} 2 {y - 4} L2.6 {y + 4} L0 {y + 7} L-2.6 {y + 4} Z", c, stroke=dk, sw=.6)


def _m_army_dsm():
    y = 50.4
    out = path("M0 29 L3.4 34 L5 38 L-5 38 L-3.4 34 Z", "#e6c69a", stroke="#8a6430", sw=.5)
    out += circle(0, y, 13.4, "#26265e", stroke="#c89a5a", sw=1) + circle(0, y, 9.4, "#ffffff", stroke="#c89a5a", sw=.9)
    out += "".join(circle(r1(11.4 * math.cos(math.radians(a))), r1(y + 11.4 * math.sin(math.radians(a))), .55, "#e6c69a") for a in range(0, 360, 15))
    return out + _small_eagle(y, 1.2, "#dca860", "#7a4c1c", "#f0d4a0")


def _m_homeland():
    y = 48.6
    out = path("M-3 28 L3 28 L2 37 L-2 37 Z", "#dcd49a", stroke="#8a8446", sw=.5) + circle(0, y, 13.2, "#8fae86", stroke="#5c7a56", sw=.8)
    out += _wreath(y, 11.6, "#b4cca6", "#6f9068", 26, 2)
    out += circle(0, y, 9.2, "#efe6b2", stroke="#a89a4c", sw=.6)
    out += path(f"M-4.6 {y - 4.6} L4.6 {y - 4.6} L4.6 {y + 1} C4 {y + 4} 1.6 {y + 5} 0 {y + 6} C-1.6 {y + 5} -4 {y + 4} -4.6 {y + 1} Z", "#1f5a94", stroke="#ffffff", sw=.6)
    return out + path(f"M-4.4 {y} C-2 {y - 2} 2 {y + 2} 4.4 {y} M-4 {y + 2.4} C-2 {y + .6} 2 {y + 4} 3.6 {y + 2.4}", "none", stroke="#7fc4e4", sw=1)


def _m_legion():
    y = 47.6
    out = circle(0, y, 11, "none", stroke="#c89a3c", sw=2.2) + _wreath(y, 11, "#d9b45a", "#8a6420", 20, 2)
    d = ""
    for i in range(5):
        t = math.radians(-90 + i * 72)
        cs, sn = math.cos(t), math.sin(t)
        pts = [(3, -2.4), (15, -6.4), (12.6, 0), (15, 6.4), (3, 2.4)]
        d += _p([(px * cs - py * sn, y + px * sn + py * cs) for px, py in pts])
    out += path(d, "#ffffff", stroke="#b83238", sw=1.3, join="round")
    out += circle(0, y, 4.4, "#2a3f7c", stroke="#d9a93a", sw=1.3)
    return _loop(29.6) + out + "".join(circle(px, y + py, .55, "#ffffff") for px, py in ((0, -2.4), (-2, -.8), (2, -.8), (-1.2, 1.4), (1.2, 1.4), (0, 0)))


def _m_moh_air():
    y = 45
    out = path("M-8 20 L8 20 L8 24 L-8 24 Z", "#d2a63c", stroke="#7a5a14", sw=.6) + path("M-7 25 L-2 28 L-7 31 L0 30 L7 31 L2 28 L7 25 L0 27 Z", "#d2a63c", stroke="#7a5a14", sw=.6)
    out += circle(0, y, 13, "none", stroke="#d8d29a", sw=5.4) + _wreath(y, 13, "#6fa08c", "#7a9a6a", 24, 3)
    return out + facet_star(0, y, 15.2, "#d9b84a", "#7a5a14", "#fbeeb0", .46, 90) + circle(0, y, 6, "#efd98c", stroke="#7a5a14", sw=.7) + \
        path(f"M-2 {y + 4} C-4 {y} -3 {y - 4} 1 {y - 4} C4 {y - 3} 3 {y} 4 {y + 1} L2 {y + 2} L2 {y + 4} Z", "#c39c3a", stroke="#7a5a14", sw=.4)


def _m_moh_army():
    y = 45.4
    out = circle(0, y, 11.4, "none", stroke="#4f7a4a", sw=2.4) + _wreath(y, 11.4, "#6f9a5c", "#3f6a3c", 22, 2.6)
    out += facet_star(0, y, 15, "#cf9c34", "#6a4a10", "#f4d684", .44, 90) + circle(0, y, 5, "#e6bb58", stroke="#6a4a10", sw=.7) + _small_eagle(y, .42, "#a87a24", "#5a3c0c")
    return out + rect(-7, 29, 14, 3, "#cf9c34", .8, stroke="#6a4a10", sw=.5) + _small_eagle(24, 1, "#d8a840", "#6a4a10")


def _m_moh_navy():
    y, c, dk, lt = 43.4, "#c49a60", "#6a4826", "#ecd0a0"
    out = path("M-5 25 C-2 28 2 28 5 25", "none", stroke=dk, sw=.8) + _loop(26.4, c, dk)
    out += facet_star(0, y, 17.4, c, dk, lt, .5, 90)
    out += "".join(circle(r1(17 * math.cos(math.radians(a))), r1(y + 17 * math.sin(math.radians(a))), 1.3, c, stroke=dk, sw=.5) for a in range(90, 450, 72))
    return out + circle(0, y, 7, "#d2ab72", stroke=dk, sw=.8) + path(f"M-4 {y + 4} C-5 {y - 1} -2 {y - 5} 0 {y - 3} L1 {y + 5} M5 {y + 4} C2 {y + 1} 2 {y - 2} 4 {y - 4}", "none", stroke=dk, sw=1)


def _m_msm():
    y, c, dk, lt = 41.4, "#a88846", "#4e3814", "#ecd9a0"
    out = _loop(24.4, c, dk) + _rays(y - 1, 13, 12, .84, c, dk) + "".join(line(0, y - 2, r1(12 * math.cos(math.radians(a))), r1(y - 2 + 12 * math.sin(math.radians(a))), lt, .5) for a in range(-160, -10, 20))
    out += _wreath(y + 3, 9.4, "#c4a662", dk, 16, 3)
    return out + facet_star(0, y - 3, 8, c, dk, lt, .42) + _small_eagle(y + 4, .95, "#c9a95e", dk)


def _m_navy_cross():
    y, c, dk, lt = 47, "#cfae68", "#7a5a24", "#f2dfae"
    leaf = "".join(g(path("M0 0 C3 -3 8 -4 12 -2 C8 0 9 2 5 3 Z", "#b8934c", stroke=dk, sw=.5), 0, y, rotate=a) for a in (35, 55, 125, 145, 215, 235, 305, 325))
    out = _loop(29, c, dk) + leaf + _pattee(y, 15, c, dk, lt, .28, .46) + circle(0, y, 6, "#dcc07e", stroke=dk, sw=.7)
    return out + path(f"M-4 {y + 2.4} L4 {y + 2.4} L3 {y + 4} L-3 {y + 4} Z M0 {y + 2} L0 {y - 4} L3.4 {y + 1.4} Z M-.6 {y + 2} L-.6 {y - 3} L-3.4 {y + 1.4} Z", "#8a6a30")


def heart(cy, s, c, stroke=None, sw=None):
    d = "M0 -11 C2.4 -15.4 8 -16.6 11.4 -13 C15 -9 13.6 -2 10 4 C7 9 3 13 0 16.4 C-3 13 -7 9 -10 4 C-13.6 -2 -15 -9 -11.4 -13 C-8 -16.6 -2.4 -15.4 0 -11 Z"
    return g(path(d, c, stroke=stroke, sw=sw), 0, cy, s)


def _bust(cy, s, c, dk):
    """An anonymous officer in profile, facing left."""
    d = ("M-8 13 C-8 7 -5 5 -3 3.6 L-4 1 L-6.6 1 L-6 -1 L-7.4 -2 L-5.8 -5 C-5.8 -9 -2 -11.4 2 -10.4 C6 -9.4 6.6 -5 5 -1 L6 1 L3 3 C7 5 9 8 9.4 13 Z")
    return g(path(d, c, stroke=dk, sw=.6, join="round") + path("M-3 3.6 L1 8 L3 3 M4 -7 C6 -4 6 0 4 2", "none", stroke=dk, sw=.7), 0, cy, s)


def _m_purple():
    y = 45.6
    return rect(-4.4, 26.6, 8.8, 4, "#d9c48a", 1, stroke="#8a7436", sw=.6) + heart(y, 1.02, "#dcc98c", "#8a7436", .8) + heart(y, .92, "none", "#f8efc8", 1) + \
        heart(y - .2, .74, "#3a2a7c", "#8a7436", .6) + _bust(y - .4, .72, "#f0e4bc", "#9a8448")


def _m_silver():
    y, c, dk, lt = 44.6, "#a8a040", "#4e4810", "#e8e29a"
    return _loop(26, SIL, SIL_D) + facet_star(0, y, 16.6, c, dk, lt, .4) + _wreath(y, 5, "#c8c062", dk, 14, 1.8) + star(0, y, 2.4, "#f4f4f4", stroke=dk, sw=.4)


def _m_soldiers():
    y, c, dk, lt = 41, "#b08c4a", "#5e4218", "#e0c88e"
    pts = [(13.8 * math.cos(math.radians(22.5 + i * 45)), y + 13.8 * math.sin(math.radians(22.5 + i * 45))) for i in range(8)]
    out = _loop(26, c, dk) + poly(pts, c, stroke=dk, sw=.9) + poly([(a * .88, y + (b - y) * .88) for a, b in pts], "none", stroke=lt, sw=.6)
    out += path(f"M-9 {y + 8.4} L9 {y + 8.4} L8 {y + 10} L-8 {y + 10} Z", dk, .7)
    return out + _wreath(y + 1, 9.6, lt, dk, 12, 1.8) + _small_eagle(y, 1.05, lt, dk)


def _m_campaign(c=BRZ, dk=BRZ_D, lt=BRZ_L, top=None):
    """A bronze campaign medal: an eagle on a disc inside a beaded rim."""
    y = 46
    out = _loop(29.6, c, dk) + disc(y, 14, c, dk, lt)
    out += "".join(circle(r1(12.7 * math.cos(math.radians(a))), r1(y + 12.7 * math.sin(math.radians(a))), .5, lt) for a in range(0, 360, 18))
    return out + _small_eagle(y - 1, 1.02, lt, dk) + path(f"M-7 {y + 7} C-3 {y + 9.6} 3 {y + 9.6} 7 {y + 7}", "none", stroke=dk, sw=1)


def _m_hex(c=BRZ, dk=BRZ_D, lt=BRZ_L):
    y = 45
    pts = [(14 * math.cos(math.radians(30 + i * 60)), y + 14 * math.sin(math.radians(30 + i * 60))) for i in range(6)]
    return _loop(28.6, c, dk) + poly(pts, c, stroke=dk, sw=.9) + poly([(a * .86, y + (b - y) * .86) for a, b in pts], "none", stroke=lt, sw=.6) + \
        _small_eagle(y, 1.05, lt, dk, c)


def _drape(name, w=26, side=16, foot=6, bottom=26):
    return ribbon(MEDAL_RIBBON[name], w, 0, side, foot, bottom)


_MEDALS = {
    "af_cross": lambda: _drape("af_cross", 25, 16, 9, 23) + _m_af_cross(),
    "air": lambda: _drape("air", 24.6, 13, 6, 25) + _m_air(),
    "bronze_star": lambda: _drape("bronze_star", 27, 12.6, 4, 26.6) + _m_bronze(),
    "defense_dsm": lambda: _drape("defense_dsm", 27.6, 16, 5, 25.4) + _m_defense(GOLD, GOLD_D, GOLD_L, "#efe0b4", "#c9922c"),
    "defense_ssm": lambda: _drape("defense_ssm", 27.4, 16, 5, 25.4) + _m_defense(SIL, SIL_D, SIL_L, "#e8ecf0", "#8a929c"),
    "dfc": lambda: _bar_ribbon(MEDAL_RIBBON["dfc"], 26.6, 19.6, "#cfc88c", "#6a6424") + _m_dfc(),
    "af_dsm": lambda: _bar_ribbon(MEDAL_RIBBON["af_dsm"], 22, 21) + _m_af_dsm(),
    "cg_dsm": lambda: _drape("cg_dsm", 33.4, 17, 10, 29) + _m_cg_dsm(),
    "navy_dsm": lambda: _drape("navy_dsm", 27, 16, 5, 24) + _m_navy_dsm(),
    "dsc": lambda: _drape("dsc", 24.6, 16, 9, 27) + _m_dsc(),
    "army_dsm": lambda: _bar_ribbon(MEDAL_RIBBON["army_dsm"], 26, 26.6, "#e6c69a", "#8a6430") + _m_army_dsm(),
    "homeland": lambda: _drape("homeland", 26.6, 16, 6, 28) + _m_homeland(),
    "legion_of_merit": lambda: _drape("legion_of_merit", 23.6, 20, 7, 28) + _m_legion(),
    "moh_air": lambda: g(_starry(23.6, 19), 0, 1.6) + _m_moh_air(),
    "moh_army": lambda: _starry(28, 24, "#8fb0dc") + _m_moh_army(),
    "moh_navy": lambda: _starry(27, 24) + _m_moh_navy(),
    "msm": lambda: _drape("msm", 24.6, 14, 6, 23) + _m_msm(),
    "navy_cross": lambda: _drape("navy_cross", 29, 17, 6.4, 27) + _m_navy_cross(),
    "purple_heart": lambda: _drape("purple_heart", 26.4, 15, 13, 25) + _m_purple(),
    "silver_star": lambda: _drape("silver_star", 27, 16, 5, 24.6) + _m_silver(),
    "soldiers": lambda: _drape("soldiers", 27.6, 13, 7, 24.6) + _m_soldiers(),
}


def medal(name, x, y, s=1, ribbon_name=None):
    """A named medal; "campaign"/"hex" pendants take any ribbon in MEDAL_RIBBON."""
    if name in _MEDALS:
        body = _MEDALS[name]()
    else:
        pend = {"campaign": _m_campaign, "hex": _m_hex, "star": _m_bronze}[name]()
        body = ribbon(MEDAL_RIBBON[ribbon_name], 26, 0, 17, 6, 28) + pend
    return g(body, x, y, s)


# ------------------------------------------------------------------ flags

def wave(x, y, w, h, amp=.12, phase=0.0, cycles=1.0, red="#c8202e", white="#ffffff", blue="#26407e", canton=.42, stars=True, skew=0.0, n=16):
    """A waving US flag as smooth bands, its top left at (x, y)."""
    def pt(u, v):
        return x + u * w + skew * v * h, y + v * h + amp * h * math.sin(2 * math.pi * cycles * u + phase) - amp * h * math.sin(phase)

    def band(v0, v1, u0, u1, c):
        a = [pt(u0 + (u1 - u0) * i / n, v0) for i in range(n + 1)] + [pt(u0 + (u1 - u0) * i / n, v1) for i in range(n, -1, -1)]
        return path(_p(a), c)
    out = band(0, 1, 0, 1, white) + "".join(band(i / 13, (i + 1) / 13, 0, 1, red) for i in range(0, 13, 2)) + band(0, 7 / 13, 0, canton, blue)
    if stars:
        rr = min(h * 7 / 13 / 9, w * canton / 11) * .85
        for r in range(5):
            for c in range(6 if r % 2 == 0 else 5):
                px, py = pt(canton * (c + (.5 if r % 2 == 0 else 1)) / 6, 7 / 13 * (r + .5) / 5)
                out += star(r1(px), r1(py), r1(rr) or .3, white) if rr > 1.1 else circle(r1(px), r1(py), round(rr * .8, 2), white)
    return out


def wheelchair(x, y, s=1, c="#1d2a6e"):
    """The international symbol of access, 26 wide and 32 tall at s=1, from its top left."""
    d = circle(9.6, 3.4, 3.4, c)
    d += path("M9.8 9 L10.6 19.4 L19.6 19.4 L23.4 28.4 L26 27.2", "none", stroke=c, sw=3.2, cap="round", join="round")
    d += line(10.6, 13.6, 17.4, 13.6, c, 2.8) + path("M6.6 14 A9.4 9.4 0 1 0 19 25.4", "none", stroke=c, sw=2.6, cap="round")
    return g(d, x, y, s)


# ------------------------------------------------------------------ emblems

def pow_mia(x, y, s=1, c="#17161a"):
    """The POW/MIA flag as a pennon-shaped badge: a bowed head in profile, a
    guard tower and the motto; 56 wide and 67 tall at s=1, from its top left."""
    sh = "M0 0 L56 0 L53 4.6 L53 47 L56 51 L28 67 L0 51 L3 47 L3 4.6 Z"
    out = path(sh, c, stroke="#ffffff", sw=1.4) + path(sh, "none", stroke=c, sw=.5) + g(path(sh, "none", stroke="#ffffff", sw=.8), 1.7, 1.6, .94)
    out += path("M9.4 4.4 C20 8 36 8 46.6 4.4", "none")
    out += ('<text x="28" y="13.6" text-anchor="middle" font-family="Impact,\'Arial Narrow\',Arial,sans-serif" font-size="12.4" textLength="38" '
            'lengthAdjust="spacingAndGlyphs" fill="#ffffff">POW·MIA</text>')
    out += circle(28, 33.4, 18.6, "#ffffff")
    out += path("M9.8 47 C10.4 43 15 39.4 18.6 36 C21 33.6 20.6 31 20 28 C18.8 20.6 23.4 17.4 28.6 17.8 C35 18 39.6 21.4 40.9 25.4 C41.2 27.4 39.4 28.6 39.2 30.4 "
                "C38.6 32.4 38.2 34 37.4 35.6 L35.8 36.4 L36.2 38 L34.4 38.6 C34.4 41 33 43 30 42.6 L26.2 41.4 C24.4 43.4 26 46.4 27.4 48.4 L30.4 52 C22 53.6 14 52 9.8 47 Z", c)
    out += path("M11.4 41.6 L13 29.4 M16.8 36.6 L16 29.4 M12.6 33 L16.6 36 M16.4 32 L12 36.6 M11.4 29.2 L17.6 29.2 L17.6 25.6 L11.4 25.6 Z M10.8 25.4 L14.5 23 L18.2 25.4",
                "none", stroke=c, sw=.8)
    out += path("M27 45.6 L44.6 46 M31 44.6 L32.4 46.8 M36 44.8 L37.4 47", "none", stroke=c, sw=.6)
    return g(out + arc_text("YOU ARE NOT FORGOTTEN", 20.6, 180, 4.2, "#ffffff", span=104, family=SANS, inside=True, cx=28, cy=34), x, y, s)


def infantryman(x, y, s=1, c="#17161a"):
    """A soldier hurrying forward under a pack, rifle level; 40 wide, 38 tall
    at s=1, facing left, from his top left."""
    d = ("M5 7 C5.4 3.6 9 1.4 12.6 2.4 L15 .6 L19.4 0 L23.6 2.6 L23.8 5.4 L22.8 9.8 L25.6 11.6 L27 14 L30 13 L30 17 L27 18.6 C28 21 28.6 23 29.6 25 C32 28.4 "
         "35.6 32 39.2 35.4 L39.2 37 L34.8 37 C32.6 34 28 31 25.4 28.6 L21.8 22.4 L17.2 24.8 L20.2 30 L23.4 33.2 L22.2 34.8 L16 35.4 L16.4 33.6 L19.4 32.4 "
         "C16.6 30 13.2 26 12.2 22.6 C12.4 20.4 13.6 18.6 13.4 16.4 L15.4 14.2 L11.4 10 L9.4 9.4 L7.2 7.4 Z")
    out = path(d, c, stroke=c, sw=.4, join="round") + path("M3 18.4 L36 20.8 L36 22.6 L30 21.8 L14 20.2 L3 19 Z", c)
    return g(out + path("M22 3 L31.4 7", "none", stroke=c, sw=1.1, cap="round"), x, y, s)
