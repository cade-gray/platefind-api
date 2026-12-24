"""Connecticut's specialty plates, drawn against the DMV's special plate pages
(portal.ct.gov/dmv, Dec 2026); references are in reference-images/connecticut/.

The sheet is sky blue fading to pale grey or cream, with "CONNECTICUT" in
condensed capitals (or "Connecticut" in a book face beside a small outline of
the state), a blank decal panel at the upper right and an embossed navy number,
three dies either side of a raised dot. This module has the frame, the picture
plates and the University of Connecticut; ct_orgs.py has the organizations."""

import dies
import insignia as ins
import va_military
from clubs import both
from kit import CONDENSED, OLDSERIF, SANS, circle, drawn, ellipse, g, line, path, poly, rect, text
from lettering import lab
from newengland import blob, clip, pen, put, shape

CT = "Connecticut"
NAVY, INK, WHITE, RED = "#1b2356", "#16161c", "#ffffff", "#d3222a"
BOOK = "'Adobe Garamond Pro',Garamond,'EB Garamond','Times New Roman',serif"
WIDE = "'Arial Black','Helvetica Neue',Arial,sans-serif"

FACES = {
    "std": ((0, "#6ea6dd"), (.3, "#a8c9ea"), (.62, "#dbe5ef"), (1, "#e9e8e2")),
    "cream": ((0, "#6d9fe2"), (.32, "#a9c6ee"), (.62, "#e6e9ea"), (1, "#eee9d2")),
    "grey": ((0, "#4f9fce"), (.3, "#8fbcdb"), (.62, "#c6d4de"), (1, "#d6d6d4")),
    "pale": ((0, "#7bb4e2"), (.35, "#b5d6ee"), (.7, "#d9ecf1"), (1, "#e6f0ec")),
    "violet": ((0, "#6670cc"), (.35, "#97a2e0"), (.68, "#cfcdee"), (1, "#e6dcee")),
    "cyan": ((0, "#0fb0ee"), (.16, "#3dbff2"), (.42, "#c9ecfb"), (.55, WHITE), (1, WHITE)),
    "bright": ((0, "#2ea4e4"), (.3, "#7cc5ee"), (.6, "#dbeaf0"), (1, "#e8e6e2")),
    "teal": ((0, "#2b95a2"), (.3, "#7dbcc4"), (.6, "#c3d6d8"), (1, "#d8dad4")),
    "deep": ((0, "#1470b8"), (.35, "#3f93cc"), (.65, "#9cc3da"), (1, "#d3d9db")),
    "blue": ((0, "#3b82c8"), (.5, "#6ea6d8"), (1, "#a9c9e4")),
}


def ct(design):
    return drawn(CT, design)


def face(k, name="std"):
    k.face = k.lin(FACES[name]) if isinstance(name, str) else k.lin(name)


def head(k, style="C", fill=NAVY, outline=None, x=150, box=True, holes=None):
    """The state's name (C condensed capitals, S book face), decal panel, outline and bolt holes."""
    if box:
        k.add(path("M257 3V32H299", "none", stroke="#ffffff", sw=1, opacity=.55), path("M258 3V31H299V3Z", "#3f6f9c", opacity=.13))
    if style == "C":
        k.add(dies.fit("CONNECTICUT", x - 78, x + 76, 6.4, 19.6, 3.7, fill, .74))
    else:
        k.add(lab(x + 3, 26, "Connecticut", 27, fill, 136, BOOK, "600"))
    if outline or (outline is None and style == "S"):
        k.add(shape(CT, 28, 20.6, 30, fill))
    if holes:
        k.over("".join(circle(px, py, 3.3, holes) for px in (59, 242) for py in (12, 139)))


def number(k, x0, x1, fill=NAVY, fmt="dot", y=43.6, h=64, s=9.6, chars=None):
    """The number: `dot` three dies either side of a raised dot, `run` six dies, `one` a digit each end."""
    a, b = dies.letters(k.slug), dies.letters(k.slug + "/2")
    if chars is None and fmt == "one":
        chars = k.number(2).replace("0", "4")
        chars = chars[0] + a + chars[1]
    for dx, c in ((-.9, "#ffffff"), (0, fill)):
        op = .75 if dx else None
        if fmt == "dot":
            w = (x1 - x0) * .445
            out = dies.fit(a, x0, x0 + w, y, h, s, c, .85) + dies.fit(b, x1 - w, x1, y, h, s, c, .85) + circle(round((x0 + x1) / 2, 1), y + h / 2, 5, c)
        else:
            out = dies.fit(chars or a + b, x0, x1, y, h, s, c, .82)
        k.over(g(out, dx, dx, opacity=op) if dx else out)


def tag(k, body, w, size=15.4, y=138, x=150, fill=NAVY, family=CONDENSED, weight="700", style=None, **kw):
    if family == CONDENSED:
        kw = {"stroke": fill, "sw": .35, **kw}
    k.over(lab(x, y, body, size, fill, w, family, weight, style=style, **kw))


L, R = (68, 291), (12, 238)


def plate(design, side, art, body=None, w=None, sky="std", name="C", nums=None, fill=NAVY, fmt="dot", holes=INK, outline=None, box=True, hfill=None, **kw):
    """The usual plate: `art(k)` drawn at the left (L) or right (R), the number beside it, one line below."""
    @ct(design)
    def paint(k):
        face(k, sky)
        pic = art(k) if callable(art) else art
        if pic:
            k.add(pic)
        head(k, name, hfill or fill, outline, box=box, holes=holes)
        number(k, *(nums or (L if side == "L" else R)), fill=fill, fmt=fmt)
        if body:
            tag(k, body, w, **{"fill": fill, **kw})
    return paint


# ------------------------------------------------------------------ picture plates

def lighthouse():
    """A stout white iron light on black rocks."""
    k = INK
    o = blob(((0, 121), (8, 117), (20, 119), (34, 115), (48, 119), (62, 122), (66, 129), (0, 130)), "#2a211c")
    o += path("M4 124L12 119L18 125L28 118L36 125L46 120L56 126", "none", stroke="#8c7a66", sw=1)
    o += path("M20 58H48L52 114H15Z", "#f6f0dc", stroke=k, sw=1) + path("M36 58H48L52 114H40Z", "#d9cfae") + rect(13, 111, 41, 4, "#efe6c8", stroke=k, sw=.7)
    o += path("M12 105H55M12 105V113M19 105V113M27 105V113M35 105V113M43 105V113M50 105V113M55 105V113", "none", stroke=k, sw=.6)
    o += path("M13 56L20 51H48L55 56L50 60H18Z", k) + path("M13 48H55M13 48V56M19 48V55M26 48V55M33 48V55M40 48V55M47 48V55M55 48V56", "none", stroke=k, sw=.6)
    o += path("M26 34H43L44 51H25Z", "#f6f0dc", stroke=k, sw=.8) + rect(22, 32, 25, 3, k) + path("M23 26H46M23 26V32M29 26V32M40 26V32M46 26V32", "none", stroke=k, sw=.6)
    o += rect(28.6, 21, 12, 11, "#cfe0ee", stroke=k, sw=1) + path("M34.6 21V32M31 21V32M38 21V32", "none", stroke=k, sw=.7) + path("M26.6 21C28 15 32 13 34.6 12C37 13 41 15 42.6 21Z", k) + line(34.6, 12, 34.6, 7, k, 1)
    o += line(19.6, 56, 19.6, 8, k, .8)
    return o + "".join(rect(x, y, 5, 8, k) for x, y in ((22, 68), (41, 68), (29, 90), (30, 40), (45, 100), (20, 100)))


def reeds(x0, x1, y, n, c="#2f7d3a"):
    o = ""
    for i in range(n):
        x = x0 + (x1 - x0) * i / (n - 1)
        h = 22 + (i * 37 % 31) + 16 * i / n
        o += path(f"M{x:.1f} {y}Q{x + 1:.1f} {y - h * .6:.1f} {x + (i * 53 % 17) - 8:.1f} {y - h:.1f}Q{x + 3:.1f} {y - h * .5:.1f} {x + 2.4:.1f} {y}Z", c if i % 3 else "#1f5a2c")
    return o


@ct("Long Island Sound")
def sound(k):
    face(k, "cream")
    k.add(path("M0 126C60 121 90 130 140 127C200 124 250 130 300 126V150H0Z", k.lin([(0, "#4f97e6"), (1, "#3f7fd0")])))
    k.add(path("M4 138Q16 133 28 138T52 138M20 144Q34 139 48 144T74 144M176 131Q192 128 208 132", "none", stroke="#173a78", sw=1.6), lighthouse())
    k.add(blob(((178, 149), (206, 144), (240, 145), (300, 141), (300, 150), (180, 151)), "#c9ab7c"), path("M190 148H240M214 146H262", "none", stroke="#7a5c34", sw=.8))
    head(k, holes=INK)
    number(k, 66, 291)
    k.over(reeds(240, 299, 146, 26))
    tag(k, "PRESERVE THE SOUND", 154, x=152, y=137, fill="#14285e")


def draped(x=2.6, y=42, w=56, h=40, rot=27, pole=True, top=36, bottom=118):
    """The flag streaming from a pole, sagging to the right."""
    o = rect(x - 1.6, top, 1.8, bottom - top, "#2b2b33") + circle(x - .7, top - 1, 1.8, "#c9a23a") if pole else ""
    return o + g(ins.wave(0, 0, w, h, .09, .4, 1.15, red="#cc2230", blue="#252b5c"), x, y, 1, rotate=rot)


plate("Veteran", "L", lambda k: draped(), "VETERAN", 92, "std", holes="#3f3f9c", fill="#2a2430", size=22, y=139)


def pets(k):
    d, e = "#efd08a", "#4a3414"
    o = path("M0 112C40 109 80 113 130 111C200 109 250 113 300 111V150H0Z", k.lin([(0, "#8fd6a0"), (.3, "#4cba70"), (1, "#3aa960")]))
    o += "".join(path(f"M{x} 113l1.4 -4l1.4 4Z", "#8fd6a0") for x in range(2, 298, 5))
    o += blob(((19, 58), (39, 58), (45, 78), (46, 106), (42, 124), (30, 121), (22, 124), (10, 124), (12, 104), (14, 76)), d, stroke=e, sw=1.1)
    o += pen(((21, 76), (22, 100), (18, 121)), e, 1) + pen(((36, 78), (35, 100), (37, 118)), e, 1) + blob(((8, 121), (20, 119), (21, 126), (9, 127)), d, stroke=e, sw=1)
    o += blob(((16, 32), (22, 24), (35, 24), (42, 32), (41, 46), (36, 56), (29, 60), (22, 56), (17, 46)), d, stroke=e, sw=1.1)
    o += blob(((17, 26), (11, 30), (10, 46), (15, 50), (19, 38), (22, 27)), "#d8ac5a", stroke=e, sw=1) + blob(((40, 26), (47, 30), (48, 46), (43, 50), (39, 38), (36, 27)), "#d8ac5a", stroke=e, sw=1)
    o += ellipse(29, 47, 8, 7, "#f8e6b8") + ellipse(29, 42.6, 3.6, 2.6, "#2a1c10") + circle(23.6, 37, 1.8, "#2a1c10") + circle(34.4, 37, 1.8, "#2a1c10")
    o += path("M29 45V49M23 49Q29 55 35 49", "none", stroke="#2a1c10", sw=1) + path("M26.6 51.4H31.6Q31 57 29 57T26.6 51.4Z", "#e07a84") + path("M20 60Q30 66 40 60", "none", stroke="#8a3a2a", sw=1.8)
    c = "#dd9238"
    o += blob(((44, 82), (56, 84), (61, 100), (60, 118), (52, 125), (38, 124), (32, 114), (36, 98)), c, stroke=e, sw=1) + blob(((46, 86), (54, 87), (54, 104), (49, 108), (45, 100)), "#fbf4e4")
    o += path("M41 80L40 66L46 71H52L58 65L59 80C57 88 44 88 41 80Z", c, stroke=e, sw=1, join="round") + path("M47 80L50 72L53 80C54 86 46 86 47 80Z", "#fbf4e4") + circle(46, 77, 1.2, INK) + circle(54.4, 77, 1.2, INK) + path("M49 81h2.4l-1.2 1.4Z", "#c9606a")
    o += path("M56 121C48 128 34 127 30 120", "none", stroke=c, sw=4.4, cap="round") + circle(20.6, 131, 5, "#b5502a", stroke=INK, sw=.8) + path("M16 130Q20 126 25 129L25 132Q20 129 16 133Z", "#f3e6d0")
    return o


plate("Animal Population", "L", pets, "CARING FOR PETS", 112, "std", holes="#d6dde4", nums=(68, 294), fill="#1c2a70", size=15, x=152, y=137.6)

US = ((2, 8), (8, 4), (9, 7), (40, 7), (52, 8), (56, 10), (60, 9), (66, 12), (64, 18), (66, 24), (68, 17), (72, 14), (76, 18), (74, 22), (84, 16), (92, 10), (96, 6), (99, 10), (95, 16), (93, 20), (90, 26), (88, 32), (84, 38), (80, 44), (81, 50),
      (84, 58), (81, 58), (77, 50), (70, 49), (64, 51), (58, 51), (54, 55), (54, 60), (48, 54), (43, 50), (38, 50), (32, 45), (22, 45), (12, 42), (6, 32), (2, 22))


def map_flag(k):
    d = "M" + "L".join(f"{a} {b}" for a, b in US) + "Z"
    body = rect(0, 0, 100, 62, "#f6f2ea") + "".join(rect(0, 3 + i * 9, 100, 4.6, "#c4323c") for i in range(7)) + rect(0, 0, 46, 32, "#2a3a78")
    body += "".join(circle(8 + c * 8 + (r % 2) * 4, 10 + r * 6, 1.6, WHITE) for r in range(4) for c in range(5))
    return clip(k, body, d) + path(d, "none", stroke="#f2ead8", sw=1.4)


@ct("United We Stand")
def united(k):
    face(k, ((0, "#7fa6d8"), (.3, "#a9c0e0"), (.78, "#bccbe2"), (1, "#bccbe2")))
    head(k, "C", "#33406e", outline=True)
    k.add(rect(0, 118, 300, 32, "#28346a"), line(0, 118, 300, 118, "#5a6aa0", 1.2))
    number(k, 45, 258, "#2c3768", "run", s=8.6)
    for x in (4, 251):
        k.over(g(map_flag(k), x, 121, .44))
    gold = "#ecd9a4"
    k.over("".join(lab(x, 139, b, s, gold, w, BOOK, "600", anchor="start") for b, s, x, w in (("U", 24, 68, 13), ("NITED", 18, 82, 50), ("W", 24, 139, 19), ("E", 18, 158, 11), ("S", 24, 176, 11), ("TAND", 18, 188, 45))))
    k.over("".join(circle(x, y, 3.2, "#12142c") for x in (60, 243) for y in (12, 137)))


def crossing(k):
    e = INK
    o = blob(((0, 74), (16, 72), (30, 80), (42, 76), (56, 88), (66, 100), (66, 112), (58, 136), (0, 133)), "#5cc33a", stroke=e, sw=1) + path("M0 96H68V112H0Z", "#1c1c20") + path("M0 104H68", "none", stroke="#f2c21c", sw=1.6) + path("M0 133V112H62L60 133Z", "#5cc33a")
    o += rect(9, 32, 4.4, 60, "#f0c628", stroke=e, sw=.8) + path("M7 88H15L18 98H5Z", "#f0c628", stroke=e, sw=.8) + rect(3, 23, 15, 16, "#2a2c30", stroke=e, sw=1) + rect(5, 26, 11, 4, "#8fa88c") + rect(5, 32, 11, 4, "#6a7c68")
    o += path("M40 78H54L52 116H45L46 92L42 116H35Z", "#4a80d8", stroke=e, sw=1) + path("M40 52C48 47 54 50 55 58V80H38L39 62L30 82L26 79L35 58Z", "#d8202a", stroke=e, sw=1, join="round") + path("M43 33C52 29 58 34 56 44L58 50C52 52 46 50 44 47C41 42 40 36 43 33Z", INK) + path("M42 39C41 44 42 48 46 48L47 40Z", "#f0b890")
    o += path("M32 116H40V119H30ZM43 116H52V119H42Z", INK)
    o += path("M20 100H31L30 116H26L25.6 105L23 116H18Z", "#4a80d8", stroke=e, sw=.9) + path("M20 84C25 81 30 83 31 87V101H19V91L14 100L11 98Z", "#f2d428", stroke=e, sw=.9, join="round") + path("M29 86L33 80", "none", stroke="#f0b890", sw=2.4)
    return o + circle(24.6, 78, 5.2, "#b8262c", stroke=e, sw=.9) + path("M20 80C22 86 28 86 29 80Z", "#f0b890") + path("M16 116H23V119H15ZM26 116H32V119H25Z", INK)


plate("Keep Kids Safe", "L", crossing, "KEEP KIDS SAFE", 125, "cream", nums=(65, 294), size=14.6, x=167, y=134.6, family=SANS, fill="#20254e")


def flying_eagle(c="#6b3a1c"):
    """A small bald eagle with wings raised, 24 wide."""
    return path("M12 12C8 9 3 6 0 0C5 1 10 3 12.6 6C14 3 18 0 24 -1C22 5 19 9 15 12L17 20L13 18L10 21Z", c, stroke="#3a1c0c", sw=.6, join="round") + circle(13.4, 6.4, 2, "#f4efe4") + path("M15 6l2.4 .8L15 8Z", "#e8b02c")


@ct("Conserve Wildlife")
def wildlife(k):
    face(k, ((0, "#45b2e4"), (.25, "#9ad6ee"), (.5, "#eef6f4"), (1, "#eef8f8")))
    k.add(rect(48, 96, 252, 26, k.lin([(0, "#fdf3b0", 0), (1, "#f8dc62")], 0, 0, 0, 1)), rect(120, 96, 180, 26, k.lin([(0, WHITE, 0), (1, WHITE, .8)], 0, 0, 1, 0)))
    k.add(path("M48 112C74 118 96 124 130 121C170 118 200 113 236 118C262 120 280 116 300 117V130H48Z", k.lin([(0, "#2f8a58"), (1, "#8fcfc0")])), rect(48, 128, 252, 22, "#c9ecf2"))
    k.add(path("M4 70C14 60 40 66 52 78C60 96 62 126 60 150H0V80Z", "#241a18"), "".join(pen(((8 + i % 5 * 11, 84 + i // 5 * 14), (11 + i % 5 * 11, 90 + i // 5 * 14)), "#5a463c", 1.4) for i in range(24)))
    k.add(put(va_military.bald_eagle(), (-1, 0, 68, 64), 30, 57, w=57))
    head(k, holes=INK)
    number(k, 65, 281, h=62)
    k.over(g(flying_eagle(), 255, 121, 1.1))
    tag(k, "Conserve Wildlife", 118, 14.5, x=157, y=139, family=SANS, style="italic", fill="#1c2c58")


def rose_shield(k):
    b = "#2f4a78"
    o = path("M4 54C10 54 16 52 20 49C23 51 29 51 32 49C36 52 42 54 48 54C44 64 48 74 48 84C48 98 36 100 26 106C16 100 4 98 4 84C4 74 8 64 4 54Z", b)
    o += path("M4 98C16 84 30 74 50 71", "none", stroke="#2fa84a", sw=2.4, cap="round") + path("M16 87C12 82 6 82 3 85C8 89 12 90 16 87ZM30 77C32 82 38 84 42 82C39 77 34 75 30 77Z", "#2fa84a")
    o += path("M46 66C48 61 54 62 57 60C56 65 58 70 55 74C51 76 46 74 45 70Z", RED) + path("M48 68C51 66 54 67 56 64M48 71C51 70 54 71 56 70", "none", stroke="#8a1018", sw=1)
    return o + lab(26, 118, "NEVER", 10.4, "#33446e", 39, OLDSERIF) + lab(26, 128, "FORGET", 10.4, "#33446e", 47, OLDSERIF)


plate("Police Memorial", "L", rose_shield, "IN THE LINE OF DUTY", 152, "std", nums=(82, 292), fill="#2a2450", fmt="run", holes="#4040a4", size=14.4, y=142, hfill="#39406e")


def greenway(k):
    o = path("M24 4C36 18 18 34 26 50C36 66 52 78 46 98C40 114 30 126 20 146H58C62 126 76 104 64 84C52 66 40 56 42 40C43 26 38 14 34 4Z", "#3f9a3a")
    o += path("M24 4C34 18 16 34 24 50C34 68 48 78 42 98C36 114 26 126 16 146H22C30 128 40 114 46 98C52 78 36 66 28 50C22 34 38 18 29 4Z", "#2f6cc0")
    for x, y, r in ((50, 46, 7), (12, 98, 9), (56, 40, 5)):
        o += "".join(circle(x + a, y + b, r * .55, "#3f9f46") for a, b in ((-r * .6, 0), (r * .6, 0), (0, -r * .6), (0, r * .1), (-r * .3, -r * .5), (r * .3, -r * .5))) + rect(x - .8, y, 1.6, r * 1.3, "#2a6a30")
    for x, b, h in ((16, 52, 24), (62, 124, 34), (22, 20, 14), (10, 60, 16)):
        o += sh_fir(x, b, h, "#1f5a34" if h > 20 else "#3f9f46")
    return o + path("M38 18l5 1l3 -4l1 4l5 -1l-4 3l1 3l-5 -2Z", "#24408a")


def sh_fir(x, base, h, c):
    return poly([(x, base - h)] + [(x + (i // 2 + 1) * h * .1 + (0 if i % 2 else 1.4), base - h + (i // 2 + 1) * h * .23) if not i % 2 else (x + (i // 2 + 1) * h * .06, base - h + (i // 2 + 1) * h * .23) for i in range(8)] +
                [(x - (i // 2 + 1) * h * .06, base - h + (i // 2 + 1) * h * .23) if not i % 2 else (x - (i // 2 + 1) * h * .1 - 1.4, base - h + (i // 2 + 1) * h * .23) for i in reversed(range(8))], c) + rect(x - .8, base - h * .1, 1.6, h * .1, "#4a3420")


plate("Greenways", "L", greenway, "GREENWAYS", 78, ((0, "#a4c3e8"), (.35, "#bccde4"), (1, "#d6d9de")), nums=(74, 291), fill="#1c2c80", holes="#dfe4ea", size=13, x=155, y=133.6)


# ------------------------------------------------------------------ University of Connecticut

SHU = "#0c1f3f"


def husky(edge=RED, tongue=RED):
    """A husky's face from the front, about 60 wide and 78 tall, centred."""
    o = path("M-27 -40C-20 -36 -12 -30 -8 -25H8C12 -30 20 -36 27 -40C31 -28 31 -18 29 -10C33 0 31 12 25 20C18 28 10 36 0 40C-10 36 -18 28 -25 20C-31 12 -33 0 -29 -10C-31 -18 -31 -28 -27 -40Z", SHU, stroke=edge, sw=5 if edge else 0, join="round")
    if edge:
        o += path("M-27 -40C-20 -36 -12 -30 -8 -25H8C12 -30 20 -36 27 -40C31 -28 31 -18 29 -10C33 0 31 12 25 20C18 28 10 36 0 40C-10 36 -18 28 -25 20C-31 12 -33 0 -29 -10C-31 -18 -31 -28 -27 -40Z", SHU, stroke=WHITE, sw=1.4)
    half = path("M24 -32C25 -24 24 -19 20 -14C18 -20 15 -24 12 -26C16 -28 20 -30 24 -32Z", "#e9edf2") + path("M4 -14C10 -16 16 -13 18 -7C15 -8 9 -7 5 -4C4 -8 3.4 -11 4 -14Z", WHITE) + path("M27 -2C26 8 22 16 14 20C10 24 6 22 5 18L4 10C10 10 20 6 27 -2Z", WHITE)
    half += path("M7 -.4L13 -3.4L12 1.4Z", "#8fa3b8") + circle(10.8, -.9, 1.2, SHU)
    o += both(half) + path("M0 -20C3 -8 4 4 6 12C8 20 4 24 0 24C-4 24 -8 20 -6 12C-4 4 -3 -8 0 -20Z", WHITE) + path("M-5 11C-3 8 3 8 5 11C5 15 2 17 0 17.6C-2 17 -5 15 -5 11Z", SHU)
    return o + path("M-9 22C-5 25 5 25 9 22C8 31 4 35 0 35C-4 35 -8 31 -9 22Z", SHU, stroke=WHITE, sw=1.2) + path("M-4 28C-2 26 2 26 4 28C3 32 1.6 33.4 0 33.4C-1.6 33.4 -3 32 -4 28Z", tongue)


def uconn(design, line_, w, art, ink=SHU, num=(74, 288), rule=None, front=""):
    @ct(design)
    def paint(k):
        face(k, "cyan")
        k.add(art(k))
        k.add(rect(0, 124, 300, 26, "#0f2242"), line(0, 124, 300, 124, rule, 1.8) if rule else "")
        head(k, "C", ink, box=False)
        number(k, *num, fill="#2a3d6e", s=7.4)
        k.over(front)
        tag(k, line_, w, 17, fill=WHITE, family=WIDE, weight="900", y=143)
    return paint


@ct("University of Connecticut")
def uconn_huskies(k):
    face(k, "cyan")
    k.add(rect(0, 124, 300, 26, "#1b2a4e"), line(0, 124, 300, 124, "#8a4a68", 1.6), g(husky(), 28, 76, 1.12))
    head(k, "C", "#3d6fa4", box=False)
    number(k, 68, 292, "#3b5b94", s=6)
    tag(k, "UCONN HUSKIES", 146, 15.4, fill=WHITE, family=WIDE, weight="900", y=143, x=148)


def dome(k, light="#eef1f5", edge="#c4ccd6"):
    d = "M-6 124C20 60 80 32 150 32S300 62 320 124Z"
    net = "".join(path(f"M{150 + i * 26} 32Q{150 + i * 60} 76 {150 + i * 82} 126", "none", stroke=edge, sw=.6) for i in range(-3, 4)) + "".join(path(f"M-20 {y + 30}Q150 {y - 22} 320 {y + 30}", "none", stroke=edge, sw=.6) for y in range(56, 134, 13))
    net += "".join(path(f"M{x} 128Q{x + 60} 80 {x + 150} 40M{300 - x} 128Q{240 - x} 80 {150 - x} 40", "none", stroke=edge, sw=.5) for x in range(-60, 200, 32))
    return clip(k, path(d, k.lin([(0, light), (1, WHITE)])) + net, d)


def hoop(k):
    o = path("M-29 -18C-29 -46 29 -46 29 -18C29 6 20 14 19 44H-19C-20 14 -29 6 -29 -18Z", WHITE, stroke="#d8404a", sw=1.8)
    o += circle(0, -14, 25, WHITE, stroke=SHU, sw=2) + circle(0, -14, 15.6, WHITE, stroke=SHU, sw=2) + path("M0 -29V1M-15 -14H15M-11 -25Q-3 -14 -11 -3M11 -25Q3 -14 11 -3", "none", stroke=SHU, sw=1.2) + path("M0 -29A15 15 0 0 1 0 1Z", "#9db0c4", opacity=.6)
    o += rect(-12, -18.4, 24, 9, WHITE, stroke=SHU, sw=1.2) + text(0, -11.4, "UCONN", 6, SHU, "900", WIDE, fit=20)
    o += ins.arc_text("BASKETBALL", 18.4, 0, 6, SHU, cy=-14, family=SANS, weight="900", span=128) + ins.arc_text("CAPITAL OF THE WORLD", 18.4, 180, 4.2, SHU, cy=-14, family=SANS, weight="900", span=150, inside=True)
    return o + "".join(path(f"M{-15 + i * 7.5} 14L{-11 + (i + 1) * 5.4} 42M{15 - i * 7.5} 14L{11 - (i + 1) * 5.4} 42", "none", stroke=SHU, sw=1.4) for i in range(4)) + rect(-17, 12, 34, 2, SHU)


uconn("UConn Basketball", "UCONN HUSKIES", 206, lambda k: dome(k) + g(hoop(k), 33, 73, .98), rule="#d8404a")


def tower(c=SHU, lt="#dfe6ee"):
    """A brick library's clock tower with a cupola, 40 wide and 96 tall, its foot at y=0."""
    o = line(0, -96, 0, -76, c, 1.4) + path("M-10 -64C-10 -72 -4 -77 0 -78C4 -77 10 -72 10 -64Z", c) + rect(-12, -65, 24, 3, c) + rect(-9, -62, 18, 21, lt, stroke=c, sw=1.2) + "".join(rect(x, -59, 4.4, 16, c, rx=2) for x in (-6.6, 2.2)) + rect(-13, -42, 26, 4, c)
    o += rect(-11, -38, 22, 13, lt, stroke=c, sw=1.2) + circle(0, -31.6, 4.4, WHITE, stroke=c, sw=1.4) + rect(-17, -26, 34, 4, c) + rect(-15, -22, 30, 22, lt, stroke=c, sw=1.2) + "".join(rect(x, -19, 5, 9, c) for x in (-12, -2.5, 7))
    return o


def seated_dog(c=SHU):
    return path("M0 0C-1 -8 2 -14 6 -16C7 -20 7 -23 9 -26L10 -30L13 -27L18 -25L22 -22L18 -20C19 -14 20 -8 20 0H15L14 -8L10 0Z", c) + path("M2 0C-5 -2 -7 -8 -5 -12C-3 -6 -1 -4 3 -3Z", c)


def cross_art(k):
    return dome(k) + g(tower(), 25, 124, .98) + rect(4, 106, 42, 11, SHU) + lab(25, 115, "UCONN", 9.6, WHITE, 36, WIDE, "900") + g(seated_dog(), 48, 124, .86)


uconn("UConn Wilbur Cross Building", "BASKETBALL CAPITAL OF THE WORLD.", 284, cross_art, num=(78, 290), rule="#8a94a4")


@ct("UConn Campus")
def campus(k):
    face(k, "cyan")
    o = path("M0 62C4 59 12 59 17 62V104H0ZM21 71C26 68 36 68 41 71V108H21Z", "#e4e8ec") + path("M12 62V104H17V62ZM35 70V108H41V71Z", "#c4ccd4") + g(husky(None), 8, 74, .16) + text(31, 81, "UCONN", 4.6, SHU, "900", WIDE, fit=15)
    o += "".join(circle(x, y, r, "#3f9a44") for x, y, r in ((4, 104, 10), (16, 100, 9), (30, 104, 10), (44, 100, 9), (58, 104, 11), (70, 108, 10), (80, 116, 9))) + rect(0, 106, 84, 44, "#2f7a38")
    o += path("M204 128C230 108 262 98 300 96V150H200Z", "#4fae4a") + path("M190 124C210 116 230 112 250 114V150H190Z", "#5fbb54")
    o += "".join(circle(x, y, 5, "#3f4a3c") for x, y in ((220, 112), (227, 107), (235, 108), (240, 113), (229, 113))) + rect(229, 114, 2.4, 8, "#3a3026")
    o += g(path("M-9 -52C-9 -60 -3 -66 0 -70C3 -66 9 -60 9 -52Z", "#e0a23c", stroke="#8a5a14", sw=.6) + line(0, -86, 0, -70, "#8a6a2c", 1) + rect(-9, -52, 18, 26, "#8f949c", stroke="#5a5f68", sw=.6) + rect(-6, -48, 5, 18, "#e0a23c") + rect(1.4, -48, 5, 18, "#e0a23c") + rect(-13, -26, 26, 5, "#6a6f78") + rect(-15, -21, 30, 30, "#9aa0a8", stroke="#5a5f68", sw=.6) + "".join(rect(x, -17, 4, 8, "#4a4f58") for x in (-11, -2, 7)), 284, 112)
    o += path("M244 126L256 112L292 112L300 122V150H244Z", "#b8242c") + path("M242 127L256 110H294L304 124H270L257 113L245 128Z", "#2c2c30") + rect(251, 130, 11, 16, "none", stroke=WHITE, sw=1) + path("M251 130L262 146M262 130L251 146", "none", stroke=WHITE, sw=.9) + "".join(rect(x, 129, 5, 6, WHITE) for x in (272, 284)) + rect(272, 104, 8, 8, "#f0f0f0") + path("M270 105L276 99L282 105Z", "#2c2c30")
    o += path("M74 134C84 112 112 102 134 102S184 112 194 134Z", "#c9ced4", stroke="#8a9098", sw=.7) + "".join(path(f"M{134 + i * 7} 102Q{134 + i * 18} 114 {134 + i * 20} 134", "none", stroke="#9aa2aa", sw=.5) for i in range(-2, 3)) + "".join(path(f"M{82 - j * 2} {126 - j * 8}Q134 {112 - j * 9} {186 + j * 2} {126 - j * 8}", "none", stroke="#9aa2aa", sw=.5) for j in range(2))
    o += rect(74, 134, 120, 16, "#8a9098") + rect(110, 134, 48, 16, "#3c4048") + "".join(rect(112 + i * 7.6, 139, 5.6, 11, "#c9d4de") for i in range(6)) + path("M108 131H160V136H108Z", SHU) + circle(134, 133.4, 3.6, WHITE)
    o += lab(38, 136, "UCONN", 25, "#8d959e", 58, WIDE, "900") + lab(37, 135, "UCONN", 25, "#f2f4f6", 58, WIDE, "900")
    o += "".join(circle(12 + i * 7, 142 + (i * 5 % 4), 3, ("#e8c22c", "#d8303a", "#f0f0f0")[i % 3]) for i in range(8)) + g(seated_dog("#7b8088"), 204, 146, .9) + path("M196 144H240L246 150H190Z", "#b4bac0")
    k.add(o)
    head(k, "C", SHU, box=False)
    number(k, 58, 252, "#1b2c56", s=7, y=36, h=56)


def dog_head(kind=0, hat=False, c=SHU):
    """A sled dog's head in white and one dark line, 40 wide: the look of an old school drawing, not a mark.
    0 is short-haired and turned aside, 1 thick-ruffed, 2 the same with its tongue out."""
    if kind == 0:
        o = path("M-10 22C-15 12 -14 2 -11 -6L-12 -21L-4 -13C0 -15 4 -14 6 -12L13 -19L13 -8C16 -4 16 0 15 3L19 8C19 12 15 14 11 14C11 18 13 21 12 23C4 26 -4 26 -10 22Z", WHITE, stroke=c, sw=1.7, join="round")
        return o + path("M-10 -17L-8 -9L-5 -12ZM11.6 -15.6L11 -9L8 -11.6Z", c) + circle(3, -2, 1.4, c) + circle(11, -2, 1.3, c) + path("M15 4L19.6 7.4L17 10Z", c) + path("M5 11Q11 15 16 11M-6 4Q-8 12 -4 20M-1 14L0 21M5 17L6 23", "none", stroke=c, sw=1, cap="round")
    ruff = "M-10 -22L-6 -12Q0 -15 6 -12L11 -22L15 -9L19 -4L16 -1L21 5L17 7L20 13L15 14L15 20L10 18L7 24L2 20L-2 24L-6 19L-11 21L-12 15L-18 14L-16 8L-21 5L-16 0L-19 -5L-14 -9Z"
    o = path(ruff, WHITE, stroke=c, sw=1.5, join="round") + path("M-10 -17L-8.6 -10L-6 -12ZM10.6 -17L9.6 -10L6.6 -12Z", c) + path("M-9 -5C-7 -8 -4 -7 -3 -4M9 -5C7 -8 4 -7 3 -4", "none", stroke=c, sw=1.2) + circle(-5.6, -3, 1.6, c) + circle(5.6, -3, 1.6, c)
    o += path("M-4 3.6Q0 1 4 3.6Q3 8 0 8.6Q-3 8 -4 3.6Z", c) + path("M0 8.6V11M-7 10Q-3 15 0 11Q3 15 7 10", "none", stroke=c, sw=1.3, cap="round") + path("M-15 -2L-11 1M15 -2L11 1M-15 9L-10 9M15 9L10 9M-8 16L-5 13M8 16L5 13", "none", stroke=c, sw=.9)
    if kind == 2:
        o += path("M-3 13Q0 11.6 3 13Q3 18 0 18.6Q-3 18 -3 13Z", "#d8404a", stroke=c, sw=.6)
    if hat:
        o += path("M-20 -12C-16 -20 -8 -18 0 -27C8 -18 16 -20 20 -12C12 -9 6 -9 0 -12C-6 -9 -12 -9 -20 -12Z", c, stroke=WHITE, sw=.9)
    return o


uconn("UConn Logos", "UCONN HUSKIES", 206, lambda k: g(dog_head(), 21, 26, .98) + g(dog_head(1, True), 22, 78, .96) + g(dog_head(1), 278, 26, .98) + g(dog_head(2), 278, 78, .98), num=(56, 246),
      front=g(dog_head(1), 22, 126, .96) + g(husky(None), 278, 126, .5))


# ------------------------------------------------------------------ more pictures

def bobcat():
    """A bobcat pacing towards the viewer, 62 wide and 92 tall."""
    f, d, e = "#cfa676", "#4a3118", "#2a1a0c"
    o = blob(((6, 16), (20, 6), (40, 6), (50, 20), (50, 50), (40, 62), (10, 60), (2, 40)), f, stroke=e, sw=1.2)
    o += blob(((4, 44), (16, 46), (17, 70), (18, 88), (4, 89), (5, 72)), f, stroke=e, sw=1.1) + blob(((30, 52), (44, 50), (43, 72), (45, 90), (30, 91), (31, 74)), f, stroke=e, sw=1.1)
    o += "".join(ellipse(x, y, 1.9, 1.3, d, rotate=(x * 7) % 90) for x, y in ((8, 22), (14, 15), (20, 11), (27, 9), (10, 30), (6, 36), (16, 23), (12, 42), (8, 52), (12, 60), (8, 68), (13, 74), (9, 80), (34, 58), (39, 64), (34, 70), (40, 76), (35, 82), (20, 56), (26, 58), (5, 45), (18, 34)))
    o += path("M26 20L28 8L36 16H48L56 8L58 22L62 34L56 44L48 54H36L28 44L22 34Z", f, stroke=e, sw=1.2, join="round") + path("M29 13L30 20L34 17ZM55 13L54 20L50 17Z", "#f3e2c4")
    o += path("M24 36L20 42L28 44L27 50L34 50L36 56L42 53L48 56L50 50L57 50L56 44L64 42L60 36L54 42H30Z", "#f6eedd", stroke=e, sw=.7, join="round") + ellipse(42, 45, 8, 6, "#fbf6ea") + path("M39 40H45L42 43.6Z", "#8a4a3a", stroke=e, sw=.6) + path("M42 43.6V47M37 48Q42 51 47 48", "none", stroke=e, sw=.9)
    o += path("M31 32L38 34L36 36.4H33ZM53 32L46 34L48 36.4H51Z", "#e8d468", stroke=e, sw=.8) + path("M42 18V28M38 18L39 27M46 18L45 27M30 26L34 29M54 26L50 29M27 34L33 38M57 34L51 38", "none", stroke=e, sw=1)
    return o + path("M6 87V84M10 88V84M14 88V84M33 90V86M37 90V86M41 90V86", "none", stroke=e, sw=.9)


@ct("Conserve Wildlife (Bobcat)")
def bobcat_plate(k):
    face(k, ((0, "#49bfe4"), (.3, "#93d8ee"), (.6, "#d5eef4"), (1, "#eef6f6")))
    k.add(path("M0 0H70L64 60C70 90 90 120 120 150H0Z", "#dfe8ec"), "".join(path(f"M{x} 0L{x + 4} 130", "none", stroke="#c3d0d6", sw=5) for x in (6, 30, 56)), path("M30 40L52 12M58 50L76 20M8 50L-4 24", "none", stroke="#c3d0d6", sw=1.6), path("M0 118C40 112 70 122 120 150H0Z", WHITE))
    k.add(put(bobcat(), (2, 6, 62, 86), 38, 64, h=88))
    head(k, holes=INK)
    number(k, 72, 284, h=62)
    b = path("M0 10C4 4 12 3 18 5L26 2L28 -1L30 2C34 3 34 7 31 8L27 9L32 14L28 14L22 10L14 11L6 16L2 16L7 11Z", "#a8834e", stroke="#3a2812", sw=.8, join="round") + "".join(circle(x, y, .8, "#3a2812") for x, y in ((8, 7), (12, 6), (16, 8), (20, 6), (24, 7)))
    k.over(g(b, 243, 122, 1.2))
    tag(k, "Conserve Wildlife", 118, 14.5, x=156, y=136, family=SANS, style="italic", fill="#24305c")


@ct("Save Our Lakes")
def lakes(k):
    k.face = k.lin([(0, "#6fb2dc"), (.16, "#f0dcc4"), (.3, "#f6e4c8"), (1, "#f6e4c8")])
    k.add("".join(ellipse(x, y, rx, ry, WHITE) for x, y, rx, ry in ((12, 9, 10, 3), (22, 7, 8, 3), (84, 5, 20, 4), (262, 9, 14, 3), (278, 7, 10, 3))))
    k.add(rect(0, 38, 300, 100, k.lin([(0, "#8fbcd8"), (.3, "#3f86c4"), (.75, "#2c72b8"), (1, "#2c72b8")])), rect(0, 38, 120, 90, k.lin([(0, "#f4d9b8", .95), (1, "#f4d9b8", 0)], 0, 0, 1, 0)))
    k.add(path("M0 27C40 30 80 38 130 36C180 34 200 22 240 24C268 26 290 33 300 32V42C240 38 200 44 150 43C90 43 40 38 0 38Z", "#3c5a30"), path("M130 36C180 34 200 22 240 24C268 26 290 33 300 32V40C250 36 200 42 150 42Z", "#4c7434"))
    k.add(path("M0 100C40 104 60 118 100 118C180 118 240 124 300 112V150H0Z", k.lin([(0, "#8fbf3a"), (.5, "#4c9a34"), (1, "#3c8630")])), "".join(path(f"M{x} {118 + (x * 7 % 5) - (18 if x < 34 else 8 if x < 60 else 0)}l{(x * 13 % 7) - 3} -11l1.4 11Z", "#9cc848") for x in range(1, 300, 4)))
    c, s = "#cc4436", "#8a2a20"
    chair = "".join(path(f"M{8 + i * 5.4} {36 - (2 - abs(i - 2)) * 0}L{10 + i * 5} {4 + abs(i - 2) * 3}Q{12.4 + i * 5} {1 + abs(i - 2) * 3} {14.6 + i * 5} {4 + abs(i - 2) * 3}L{12.8 + i * 5.4} 36Z", c, stroke=s, sw=.6) for i in range(5))
    chair += path("M8 34H38L42 44H6Z", c, stroke=s, sw=.8) + path("M10 38H40M9 41H41", "none", stroke=s, sw=.6) + path("M36 28H46V31H36ZM42 31L40 42", "#3a2a22", stroke="#3a2a22", sw=1.6) + path("M10 44L2 58M36 44L30 58", "none", stroke="#33261e", sw=3) + path("M2 28H12V31H2Z", c, stroke=s, sw=.6)
    k.add(g(chair, 6, 78, .98))
    head(k, "C", "#2a3a72", holes="#2f3a78")
    number(k, 61, 294, "#1a2550")
    tag(k, "SAVE OUR LAKES", 130, 17, y=140, x=153, fill="#1c2c4e")
