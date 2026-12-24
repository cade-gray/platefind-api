"""Maryland's organizational plates: the shared white sheet (the state's name in
black script, black bolt dots, an emblem at the left, stacked letters, four
embossed digits, the group's name along the bottom) and the emblem builders the
themed tables use. Drawn against the MVA's organizational plate list
(mva.maryland.gov, Dec 2026).

Each table row is (design, letters, tag, emblem). An emblem is an Em: its
drawing, centred on (0, 0) in a 74-unit box, and the words that describe the
real plate's emblem. `python3 md.py` is not run; the CSV text is written from
ROWS, so drawing and description can't drift apart.

The tables are md_fire, md_service, md_schools, md_groups and md_life; md_state
draws the state's own picture plates."""

import colorsys

import dies
from build_plate_svgs import STATE_SHAPES
from clubs import pol
from insignia import arc_text
from kit import OLDSERIF, SANS, circle, drawn, g, path, rect, star
from lettering import lab, width

MD = "Maryland"
INK, WHITE, GOLD, RED, NAVY, BLUE, GREY = "#17171a", "#ffffff", "#e8b52c", "#c8202e", "#22357a", "#2458b0", "#8d8f92"
SCRIPT = "'Snell Roundhand','Apple Chancery','URW Chancery L','Zapf Chancery',cursive"
ROWS = {}
NAMES = {INK: "black", WHITE: "white", GOLD: "gold", RED: "red", NAVY: "navy", BLUE: "blue", GREY: "gray"}


class Em:
    """A drawing and the words for it. `art` may be a function of the plate's kit."""

    def __init__(self, art, words):
        self.art, self.words = art, words

    def draw(self, k):
        return self.art(k) if callable(self.art) else self.art

    def scaled(self, s, x=0, y=0):
        return Em(lambda k: g(self.draw(k), x, y, s), self.words)


def say(em, words):
    """The same drawing with its own description."""
    return Em(em.art, words)


def hue(c, name):
    """Register a colour's plain name and return the colour."""
    NAMES[c] = name
    return c


SKY, GREEN, PURPLE, BROWN, ORANGE, MAROON, SILVER, YELLOW, TEAL, TAN = (hue(c, n) for c, n in (
    ("#4fa8dc", "light blue"), ("#1f7a4a", "green"), ("#5a3a92", "purple"), ("#7a4a2a", "brown"), ("#e8782a", "orange"),
    ("#7a1f2e", "maroon"), ("#c4c6c8", "silver"), ("#f6d92e", "yellow"), ("#3fae98", "teal"), ("#b98a35", "bronze")))

PEW = hue("#6b685c", "pewter gray")
DARK = hue("#3c3b38", "dark gray")
PALE = hue("#d8d6c8", "pale gray")


def colour(c):
    """A colour's plain name: the registered one, or one read off its hue."""
    if c in NAMES or not (isinstance(c, str) and c.startswith("#")):
        return NAMES.get(c, "")
    h = c[1:] if len(c) == 7 else "".join(x * 2 for x in c[1:])
    hu, li, sa = colorsys.rgb_to_hls(*(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)))
    hu *= 360
    if li > .93:
        return "white"
    if li < .13:
        return "black"
    if sa < .14:
        return "pale gray" if li > .72 else "dark gray" if li < .32 else "gray"
    if 18 <= hu < 70 and sa < .42:
        return "cream" if li > .82 else "tan" if li > .45 else "brown"
    name = next(n for top, n in ((14, "red"), (24, "red" if li < .4 else "orange"), (38, "brown" if li < .4 else "orange"),
                                 (50, "gold"), (68, "yellow"), (160, "green"), (190, "teal"), (252, "blue"), (300, "purple"), (342, "pink"), (361, "red")) if hu < top)
    if name == "red" and li > .75:
        return "pink"
    if name == "red" and li < .27:
        return "maroon"
    if name == "blue" and li < .24:
        return "navy"
    return ("light " if li > .7 else "dark " if li < .24 else "") + name


# ------------------------------------------------------------------ the sheet

def sheet(k, name=INK):
    k.face = WHITE
    k.add("".join(circle(x, y, 3.4, INK) for x in (62, 249) for y in (10, 141)))
    k.over(lab(171.5, 27, "aryland", 27, name, 81, OLDSERIF, "400", style="italic"))
    k.over(path("M104 26C107 17 109 11 111 6.4C113 12 115 18 117 24.6C121 18 125 11 130 5.6C129 13 127 20 127 24C127 26.4 128.6 26.8 130.6 25.4", "none", stroke=name, sw=2.3, cap="round", join="round").replace("M104", "M101", 1), path("M111 6.4C104 5 95 8 91 15C88 21 91 27 97 26C101 25 102 21 99 19", "none", stroke=name, sw=1.7, cap="round"))


def stack(k, letters, x=104, fill=INK):
    """Two or three bold letters one above another."""
    n = len(letters)
    size, step = {0: (0, 0), 1: (34, 0), 2: (31, 29), 3: (28, 26), 4: (20, 18)}[n]
    top = 77 - step * (n - 1) / 2 + size * .36
    for i, c in enumerate(letters):
        w = size * (.26 if c == "I" else .84 if c in "MW" else .7)
        k.over(lab(x, round(top + i * step, 1), c, size, fill, round(w, 1), SANS, "700", stroke=fill, sw=.8))


def digits(k, chars, x0=128, x1=292):
    k.over(dies.fit(chars, x0, x1, 42, 68, 7.2, INK, .74))


def foot(k, tag, bold=False):
    size = 15
    w = min(172, width(tag, size) * .92)
    k.over(lab(156, 144, tag, size, INK, round(w, 1), OLDSERIF, "700" if bold else "400", style="italic"))


def put(design, letters, tag, em, n=4, line_=False, mark=None, x=39, y=78, s=1.0):
    """Register one plate. `line_` sets the letters in the number instead of stacked."""
    assert design not in ROWS, design
    tag = " ".join(tag.split()).replace(" ,", ",")
    ROWS[design] = (letters, tag, em.words, line_)

    @drawn(MD, design)
    def paint(k):
        chars = mark or k.number(n).replace("69", "68").replace("666", "667")
        sheet(k)
        k.add(g(em.draw(k), x, y, s))
        if not letters:
            digits(k, chars, 88)
        elif line_:
            digits(k, (letters + chars) if line_ == 1 else chars + letters, 12 if line_ == 1 else 88)
        else:
            stack(k, letters)
            digits(k, chars, 128 if n == 4 else 156)
        if tag:
            foot(k, tag)
    return paint


def table(rows):
    for r in rows:
        put(*r[:4], **(r[4] if len(r) > 4 else {}))


# ------------------------------------------------------------------ small parts

def words(body, y, size, fill, w=None, family=SANS, weight="700", x=0, **kw):
    """One centred line, squeezed to `w` only when it would run wider."""
    if not body:
        return ""
    if w and width(body, size) <= w:
        w = None
    return lab(x, round(y, 1), body, size, fill, w and round(w, 1), family, weight, **kw)


def arch(body, r, size, fill, top=True, span=None, family=SANS, cx=0, cy=0, weight="700"):
    """Lettering round a ring, squeezed to at most `span` degrees."""
    if not body:
        return ""
    want = width(body, size) * 57.3 / r * 1.04
    return arc_text(body, r, 0 if top else 180, size, fill, span=min(want, span or 170), family=family, inside=not top, cx=cx, cy=cy, weight=weight)


def ringed(body, r, a, size, fill, span=60, family=SANS):
    """Lettering centred on any angle, reading outward (clockwise)."""
    want = width(body, size) * 57.3 / r * 1.04
    return arc_text(body, r, a, size, fill, span=min(want, span), family=family) if body else ""


def clip(k, d, body):
    i = k.id(f"c{len(k.defs)}")  # a plate may clip more than once
    k.defs.append(f'<clipPath id="{i}"><path d="{d}"/></clipPath>')
    return f'<g clip-path="url(#{i})">{body}</g>'


def flag(w, h, c=(INK, "#f0b81c", RED, WHITE)):
    """Maryland's flag, w by h round the origin: the Calvert black and gold with a
    bend across it, and the Crossland red and white cross, each twice."""
    k1, k2, k3, k4 = c

    def calvert():
        out = rect(0, 0, 50, 50, k2) + "".join(rect(i * 50 / 3, 0, 50 / 6, 50, k1) for i in range(3))
        a = ""
        for i in range(6):          # the bend swaps the two colours under it
            x0, x1 = i * 50 / 6, (i + 1) * 50 / 6
            a += path(f"M{x0:.1f} {max(0, x0 - 9):.1f}L{x1:.1f} {max(0, x1 - 9):.1f}V{min(50, x1 + 9):.1f}L{x0:.1f} {min(50, x0 + 9):.1f}Z", k2 if i % 2 == 0 else k1)
        return out + a

    def crossland():
        out = rect(0, 0, 25, 25, k4) + rect(25, 25, 25, 25, k4) + rect(25, 0, 25, 25, k3) + rect(0, 25, 25, 25, k3)

        def quarter(x, y, sx, sy, f):
            return g(path(f"M0 0V{sy * 21}H{sx * 3}A3.4 3.4 0 0 0 {sx * 4} {sy * 13}V{sy * 4}H{sx * 13}A3.4 3.4 0 0 0 {sx * 21} {sy * 3}V0Z", f), x, y)
        return out + quarter(25, 25, -1, -1, k3) + quarter(25, 25, 1, 1, k3) + quarter(25, 25, 1, -1, k4) + quarter(25, 25, -1, 1, k4)
    body = calvert() + g(crossland(), 50, 0) + g(crossland(), 0, 50) + g(calvert(), 50, 50)
    return f'<g transform="translate({-w / 2:.2f} {-h / 2:.2f}) scale({w / 100:.4f} {h / 100:.4f})">{body}</g>'


GREYFLAG = ("#3a3b3e", "#b9babd", "#77787c", "#e9e9ea")
HEATER = "M-15 -18H15V-2C15 9 8 15 0 19C-8 15 -15 9 -15 -2Z"


def arms(s=1.0, c=None, edge=INK):
    """The flag's quarters on a small heater shield, 30 wide and 37 tall."""
    return Em(lambda k: g(clip(k, HEATER, flag(31, 38, c or (INK, "#f0b81c", RED, WHITE))) + path(HEATER, "none", stroke=edge, sw=1.4), 0, 0, s), "a shield in the colors of the Maryland flag")


def life(c=BLUE, s=1.0):
    """A six-barred star of life with its staff and snake, 30 tall."""
    out = "".join(g(rect(-4, -15, 8, 30, c), 0, 0, 1, rotate=a) for a in (0, 60, 120))
    out += rect(-.7, -11, 1.4, 22, WHITE) + path("M2.6 -8C-4 -9 -4 -4 0 -3.4C4.4 -2.6 4 2 0 2.4C-3 2.8 -3 6 .6 6.4", "none", stroke=WHITE, sw=1.4, cap="round")
    return g(out, 0, 0, s)


def helmet(c=RED, front=GOLD, dk=INK, n=""):
    """A leather fire helmet from the front, 40 wide and 30 tall."""
    out = path("M-20 8C-20 4 -14 3 -12 0C-13 -10 -7 -16 0 -16C7 -16 13 -10 12 0C14 3 20 4 20 8C12 13 -12 13 -20 8Z", c, stroke=dk, sw=1.2) + path("M-12 0C-5 4 5 4 12 0", "none", stroke=dk, sw=1)
    return out + path("M-6 -14L0 -18L6 -14L5 3L0 6L-5 3Z", front, stroke=dk, sw=.9) + (words(n, -2, 8, dk) if n else "") + path("M-9 -9C-10 -5 -10 -2 -10 0M9 -9C10 -5 10 -2 10 0", "none", stroke=dk, sw=.7)


def axes(c=SILVER, w="#8a5a2a", dk=INK):
    """Two crossed fire axes, 40 across."""
    one = g(rect(-1.4, -18, 2.8, 38, w, stroke=dk, sw=.5) + path("M-1.4 -17H-5L-10 -20V-8L-5 -11H-1.4ZM1.4 -16L8 -14L1.4 -12Z", c, stroke=dk, sw=.7), 0, 0, 1, rotate=42)
    return one + f'<g transform="scale(-1 1)">{one}</g>'


def ladder(c=INK, h=34, w=8):
    return rect(-w / 2, -h / 2, 1.5, h, c) + rect(w / 2 - 1.5, -h / 2, 1.5, h, c) + "".join(rect(-w / 2, -h / 2 + 3 + i * 5, w, 1.3, c) for i in range(int(h // 5)))


def hydrant(c=RED, dk=INK):
    """A fire hydrant, 16 wide and 26 tall."""
    return path("M-5 11V-4H-6V-6H-5C-5 -11 -2 -12 0 -13C2 -12 5 -11 5 -6H6V-4H5V11H7V13H-7V11Z", c, stroke=dk, sw=.8) + rect(-8, -1, 3, 5, c, stroke=dk, sw=.7) + rect(5, -1, 3, 5, c, stroke=dk, sw=.7) + circle(0, 1.6, 2.6, c, stroke=dk, sw=.8)


def scramble(c=GOLD, dk=INK):
    """The fire service scramble: hook, ladder, axe, trumpet and helmet, 34 across."""
    out = g(ladder(c, 34, 7), 0, 0, 1, rotate=-45) + g(rect(-1, -17, 2, 34, c) + path("M-1 -16H-7L-9 -18V-9L-7 -11H-1Z", c), 0, 0, 1, rotate=45)
    out += path("M-14 -2L4 0L12 -5V7L4 3L-14 1Z", c, stroke=dk, sw=.5) + g(helmet(c, c, dk), 0, 5, .5)
    return out


# ------------------------------------------------------------------ fire crosses

def _cross(r=36, notch=16, half=37):
    d = ""
    for a in (0, 90, 180, 270):
        x0, y0 = pol(r, a - half)
        x1, y1 = pol(r, a + half)
        m, n = pol(r * .62, a + 34), pol(notch, a + 45)
        m2 = pol(r * .62, a + 56)
        x2, y2 = pol(r, a + 90 - half)
        d += f"{'M' if not d else 'L'}{x0:.1f} {y0:.1f}A{r} {r} 0 0 1 {x1:.1f} {y1:.1f}Q{m[0]:.1f} {m[1]:.1f} {n[0]:.1f} {n[1]:.1f}Q{m2[0]:.1f} {m2[1]:.1f} {x2:.1f} {y2:.1f}"
    return d + "Z"


CROSS = _cross()


def cross(fill, edge, mid="", t="", b="", l="", r="", ink=WHITE, disc=None, dink=None, ring="", ringb="", core="", rim=None, midsize=None, wide=13.5, art=None):
    """A firefighters' cross, 72 across: words in its four arms, a disc in the middle.
    `ring`/`ringb` run round the disc; `l` and `r` may be drawings."""
    def draw(k):
        out = path(CROSS, fill, stroke=edge, sw=2.6, join="round")
        if rim:
            out += g(path(CROSS, "none", stroke=rim, sw=1.2, join="round"), 0, 0, .92)
        if art:
            out += clip(k, CROSS, art(k) if callable(art) else art) + path(CROSS, "none", stroke=edge, sw=2, join="round")
        dc = disc or fill
        rr = wide + 6 if ring or ringb else wide
        out += circle(0, 0, rr, dc, stroke=edge, sw=1.6)
        if ring or ringb:
            out += arch(ring, rr - 4.6, 4.8, dink or ink, True, 200 if ringb else 260) + arch(ringb, rr - 4.6, 4.8, dink or ink, False, 120) + circle(0, 0, rr - 6.2, dc, stroke=dink or ink, sw=.8)
        out += arch(t, 26.6, 7.4, ink, True, 64) + arch(b, 26.6, 7.4, ink, False, 64)
        for v, a in ((l, 270), (r, 90)):
            if v:
                out += g(v, -27 if a == 270 else 27, 0) if v.startswith("<") else ringed(v, 26.6, a, 7.4, ink, 54)
        ms = midsize or (19 if len(mid) < 2 else 16 if len(mid) == 2 else 12.6)
        if ring or ringb:
            ms *= .84
        if mid:
            out += words(mid, ms * .36, ms, dink or ink, rr * 1.7, weight="900")
        c_ = core.draw(k) if isinstance(core, Em) else core
        return out + (c_ or "")
    nm = f"a {colour(fill)} and {colour(edge)} firefighters' cross" if colour(edge) != colour(fill) else f"a {colour(fill)} firefighters' cross"
    if mid.isdigit():
        nm += f" with the number {mid}"
    elif mid and " " not in mid:
        nm += f" lettered {mid}"
    return Em(draw, nm)


def iaff(fill="#a9a48e", edge=INK, ink=NAVY, local="", disc="#6d6a5c", dink=WHITE, art=None, words_="the firefighters' union cross lettered I, A, F and F", ringc=None):
    """The union cross: I, A, F round a lettered F."""
    def draw(k):
        out = path(CROSS, fill, stroke=edge, sw=2.2, join="round")
        if art:
            out += clip(k, CROSS, art(k) if callable(art) else art) + path(CROSS, "none", stroke=edge, sw=2, join="round")
        out += circle(0, 0, 18, ringc or fill, stroke=edge, sw=1.2) + arch("INTERNATIONAL ASSOCIATION", 14, 4, ink, True, 210) + arch("FIRE FIGHTERS", 14, 4, ink, False, 110) + circle(0, 0, 11, disc, stroke=edge, sw=1)
        out += words("F", 6.4, 18, dink, family=OLDSERIF, weight="700") + words("A", -20.4, 14, ink, family=OLDSERIF) + words("I", 5, 14, ink, family=OLDSERIF, x=-27) + words("F", 5, 14, ink, family=OLDSERIF, x=27)
        return out + arch(local or "AFL-CIO", 26, 7.6 if len(local) and len(local) < 7 else 6.4, ink, False, 56)
    return Em(draw, words_)


# ------------------------------------------------------------------ shoulder patches, seals

SHAPES = {     # outlines about 60 wide and 74 tall, and the width free for lettering at the top and bottom
    "fan": ("M-31 -28C-18 -38 18 -38 31 -28L20 32C10 38 -10 38 -20 32Z", 50, 32),
    "bell": ("M-22 -34C-10 -38 10 -38 22 -34C22 -26 26 -14 30 -4V26C18 38 -18 38 -30 26V-4C-26 -14 -22 -26 -22 -34Z", 36, 46),
    "shield": ("M-29 -30C-20 -29 -8 -31 0 -36C8 -31 20 -29 29 -30C30 -20 30 -8 28 2C25 18 14 30 0 37C-14 30 -25 18 -28 2C-30 -8 -30 -20 -29 -30Z", 46, 24),
    "tab": ("M-24 -34C-10 -38 10 -38 24 -34C25 -30 27 -28 30 -26V26C27 28 25 30 24 34C10 38 -10 38 -24 34C-25 30 -27 28 -30 26V-26C-27 -28 -25 -30 -24 -34Z", 44, 44),
    "oval": ("M0 -37C17 -37 27 -20 27 0C27 20 17 37 0 37C-17 37 -27 20 -27 0C-27 -20 -17 -37 0 -37Z", 30, 30),
    "rect": ("M-23 -36H23C26 -36 28 -34 28 -31V31C28 34 26 36 23 36H-23C-26 36 -28 34 -28 31V-31C-28 -34 -26 -36 -23 -36Z", 48, 48),
    "square": ("M-34 -36H34V36H-34Z", 62, 62),
    "tri": ("M-34 -26C-14 -38 14 -38 34 -26C35 -20 32 -10 26 2C20 16 12 28 0 37C-12 28 -20 16 -26 2C-32 -10 -35 -20 -34 -26Z", 54, 16),
    "oct": ("M-18 -36H18L29 -25V25L18 36H-18L-29 25V-25Z", 34, 34),
    "badge": ("M0 -37C4 -32 10 -31 16 -32C18 -28 22 -26 27 -26C24 -18 24 -8 27 2C28 18 14 30 0 37C-14 30 -28 18 -27 2C-24 -8 -24 -18 -27 -26C-22 -26 -18 -28 -16 -32C-10 -31 -4 -32 0 -37Z", 34, 22),
    "drop": ("M-26 -30C-12 -38 12 -38 26 -30C28 -24 32 -12 32 0C30 18 16 32 0 37C-16 32 -30 18 -32 0C-32 -12 -28 -24 -26 -30Z", 46, 26),
    "home": ("M0 -37L30 -22V34H-30V-22Z", 26, 52),
    "wedge": ("M-32 -34H32L22 36H-22Z", 56, 38),
}
KINDS = {"oval": "oval", "rect": "patch", "square": "square", "shield": "shield", "badge": "badge"}


def patch(kind, fill, edge, top=(), bot=(), core=None, ink=WHITE, rim=None, cs=1.0, cy=0, size=6.6, left="", right="", art=None, note=None):
    """A department's shoulder patch: lettering above and below whatever `core` holds."""
    top, bot = ((top,) if isinstance(top, str) else top), ((bot,) if isinstance(bot, str) else bot)
    d, tw, bw = SHAPES[kind]

    def draw(k):
        out = path(d, fill, stroke=edge, sw=2.6, join="round")
        if art:
            out += clip(k, d, art(k) if callable(art) else art) + path(d, "none", stroke=edge, sw=2.4, join="round")
        if rim:
            out += g(path(d, "none", stroke=rim, sw=1.2, join="round"), 0, 0, .92)
        if core:
            out += g(core.draw(k) if isinstance(core, Em) else core, 0, cy, cs)
        y = -25.4 if kind not in ("oval", "home", "badge") else -21
        for i, body in enumerate(top):
            if not body:
                continue
            if i == 0 and kind not in ("square", "rect", "wedge", "home"):
                r = 52 if kind != "oval" else 27
                deg = min(tw / r * 57.3, width(body, size) * 57.3 / r * 1.04)
                out += arc_text(body, r, 0, size, ink, span=deg, family=SANS, cy=y + r - 1.4)
            else:
                out += words(body, y + i * size * .98, size * (.86 if i else 1), ink, tw - i * 4)
        yb = 31 if kind in ("rect", "square", "tab", "wedge", "home", "oct") else 27 if kind != "tri" else 23
        for i, body in enumerate(reversed(bot)):
            out += words(body, yb - i * size * .98, size * (.86 if i else 1), ink, bw + i * 6)
        if left:
            out += words(left, 2, size * .84, ink, 40, x=-21.5 if kind != "square" else -28, rotate=-90)
        if right:
            out += words(right, 2, size * .84, ink, 40, x=21.5 if kind != "square" else 28, rotate=90)
        return out
    inner = f" with {core.words}" if isinstance(core, Em) and core.words else ""
    return Em(draw, note or f"a {colour(fill)} {KINDS.get(kind, 'shoulder patch')}{' edged in ' + colour(edge) if colour(edge) and colour(edge) != colour(fill) else ''}{inner}")


def seal(top, bot="", band=NAVY, field=WHITE, ink=WHITE, core=None, rim=None, inner=24, size=7, r=36, cs=1.0, note=None, sw=1.6, family=SANS, tspan=None, bspan=None, dots=False):
    """A round seal: lettering in a ring, a drawing in the middle."""
    def draw(k):
        out = circle(0, 0, r, band, stroke=rim or INK, sw=sw) + circle(0, 0, inner, field, stroke=rim or INK, sw=sw * .7)
        base = (r + inner) / 2
        out += arch(top, base - size * .35, size, ink, True, tspan or (200 if bot else 320), family) + arch(bot, base - size * .35, size, ink, False, bspan or 140, family)
        if dots:
            out += star(-base, 0, 3, ink) + star(base, 0, 3, ink)
        return out + (g(core.draw(k) if isinstance(core, Em) else core, 0, 0, cs) if core else "")
    inner_ = f" with {core.words} in the middle" if isinstance(core, Em) and core.words else ""
    return Em(draw, note or f"a round {colour(band)} seal{inner_}")


def wordmark(*lines, c=INK, family=SANS, weight="900", size=26, w=74, gap=1.0, style=None, edge=None, esw=3, note=None, under=""):
    """Lettering on its own, one or more lines filling the emblem's width."""
    cs = c if isinstance(c, (list, tuple)) else [c] * len(lines)

    def draw(k):
        sizes = [min(size, size * w / max(1, width(t, size))) for t in lines]
        tall = sum(z * .78 * gap for z in sizes)
        y, out = -tall / 2, under.draw(k) if isinstance(under, Em) else under
        for t, z, col in zip(lines, sizes, cs):
            y += z * .74 * gap
            if edge:
                out += lab(0, round(y, 1), t, round(z, 1), edge, None, family, weight, style=style, stroke=edge, sw=esw)
            out += lab(0, round(y, 1), t, round(z, 1), col, None, family, weight, style=style)
            y += z * .04 * gap
        return out
    return Em(draw, note or f'"{" ".join(lines)}" in {colour(cs[0])} letters')


def art(body, words_, s=1.0, x=0, y=0):
    """Any drawing, placed, with its words."""
    return Em(g(body, x, y, s), words_)


def pile(*ems, note=None):
    """Several emblems or drawings on top of each other."""
    return Em(lambda k: "".join(e.draw(k) if isinstance(e, Em) else e for e in ems), note or " and ".join(e.words for e in ems if isinstance(e, Em) and e.words))


def disc(fill, edge, core=None, r=36, sw=2.4, cs=1.0, note=None):
    return Em(lambda k: circle(0, 0, r, fill, stroke=edge, sw=sw) + (g(core.draw(k) if isinstance(core, Em) else core or "", 0, 0, cs)), note or f"a {colour(fill)} disc" + (f" with {core.words}" if isinstance(core, Em) and core.words else ""))


def use(body, box, words_, size=72, x=0, y=0, tall=None):
    """A drawing from another module, scaled to fit `size` and centred. `box` is its
    (left, top, width, height)."""
    left, top, w, h = box
    s = min(size / w, (tall or size) / h)
    return Em(g(body, round(x - (left + w / 2) * s, 2), round(y - (top + h / 2) * s, 2), round(s, 4)), words_)


def outline(name, w, fill, **kw):
    """A state's outline centred on the origin, `w` wide."""
    bw, bh, d = STATE_SHAPES[name]
    s = w / bw
    return g(path(d, fill, **kw), round(-w / 2, 2), round(-bh * s / 2, 2), round(s, 4))


# Maryland in a 100 by 52 box: the Mason-Dixon line on top, the Potomac below, the Bay cut in from the south.
MDMAP = ("M0 2H78V30H93L90 40L84 45L78 44L74 39L77 35L72 31L74 27L70 25L72 20L69 17L71 12L74 8L70 7L66 13L63 18L65 23L63 28L66 33L69 41L72 46L65 44"
         "L59 40L55 35L50 33L53 28L54 23L48 19L43 16L41 11L35 9L29 7L25 11L18 11L13 14L8 19L3 24L0 25Z")


def maryland(w, fill, **kw):
    return Em(g(path(MDMAP, fill, join="round", **kw), round(-w * .465, 2), round(-w * .24, 2), round(w / 100, 4)), "a map of Maryland")
