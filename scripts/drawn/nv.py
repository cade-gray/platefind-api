"""Nevada's plates, drawn against the Department of Motor Vehicles' plate pages
(dmv.nv.gov/platesmain.htm, Dec 2026); references are in
reference-images/nevada/. The pictures there have SAMPLE printed down the right
side, which real plates don't, so it is left out. This module has the frame, the
state designs and the scenic plates; nv_causes.py has the causes, teams and
organizations, nv_service.py the military, service and "Home Means Nevada" ones.

The frame: NEVADA in heavy slab capitals, an emblem at the left, a pair of
stacked letters, four blocky digits and one line along the foot."""

import math

import dies
from fitted import fit
from greatlakes import INK, WHITE
from kit import OLDSERIF, SANS, circle, drawn, ellipse, g, line, path, rect, star
from lettering import lab

SLABF = "'Rockwell','Roboto Slab','Clarendon',Georgia,serif"
SQ = "'Eurostile','Bank Gothic','Helvetica Neue',Arial,sans-serif"
CON = "'DIN Condensed','Arial Narrow','Helvetica Neue',Arial,sans-serif"
MOD = "'Avenir Next','Montserrat','Helvetica Neue',Arial,sans-serif"
HAND = "'Bradley Hand','Chalkboard SE','Comic Sans MS',cursive"
NAVY = "#1c3a7c"


def nv(design):
    return drawn("Nevada", design)


def digits(slug, n=4):
    return "".join(str((sum(map(ord, slug)) * 7919 >> i * 3) % 10) for i in range(n))


def outline(cx, cy, h, fill, **kw):
    """Nevada's outline, h tall, its box centred at (cx, cy)."""
    pts = ((0, 0), (66, 0), (66, 83), (63, 90), (58, 87), (55.5, 91), (58, 100), (0, 43))
    return path("M" + "L".join(f"{cx + (x - 33) * h / 100:.1f} {cy + (y - 50) * h / 100:.1f}" for x, y in pts) + "Z", fill, join="round", **kw)


def holes(k, xs=(62, 238), c="#a9acb2"):
    k.over("".join(circle(x, y, 3.4, "#fcfcfb", stroke=c, sw=.8) for x in xs for y in (15.5, 134.5)))


def head(k, fill=NAVY, w=143, size=26, x=147, y=30.5, family=SLABF, weight="900", body="NEVADA", edge=None, ew=1.4, **kw):
    k.over(lab(x, y, body, size, fill, w, family, weight, stroke=edge, sw=ew if edge else None, **kw))


def foot(k, body, fill=NAVY, size=12, w=None, x=147, y=139, family=SLABF, weight="700", edge=None, ew=1.2, style=None):
    k.over(lab(x, y, body, size, fill, w, family, weight, stroke=edge, sw=ew if edge else None, style=style))


def number(k, fill=NAVY, pair="", x0=124, x1=264, n=4, y=45, h=68, s=8, px=(94, 116), chars=None, edge=None, ew=1, ratio=.8, pair_fill=None):
    k.over(dies.fit(chars or digits(k.slug, n), x0, x1, y, h, s, fill, ratio, edge=edge, edge_w=ew))
    if pair:
        hh = (h - 5) / 2
        for i, ch in enumerate(pair):
            k.over(dies.fit(ch, px[0], px[1], y + i * (hh + 5), hh, 6, pair_fill or fill, 1, edge=edge, edge_w=ew))


def plate(design, face, art="", hd=None, ft=None, num=None, bolts=True, rim=False):
    """A plate in the shared frame; `ft` is one line's settings or a list of them."""
    @nv(design)
    def fn(k):
        k.face = k.lin(face) if isinstance(face, list) else face
        a = art(k) if callable(art) else art
        if isinstance(a, str):
            k.add(a)
        head(k, **(hd or {}))
        number(k, **(num or {}))
        for f in [ft] if isinstance(ft, dict) else ft or ():
            foot(k, **f)
        if rim:
            k.over(rect(3.5, 3.5, 293, 143, "none", stroke=WHITE, sw=7, rx=10))
        if bolts:
            holes(k)
    return fn


def T(body, size=12, w=None, **kw):
    return dict(body=body, size=size, w=w, **kw)


# ------------------------------------------------------------------ state designs

RANGE = "M0 34L10 28L16 31L26 24L34 29L44 22L54 30L62 27L74 34L88 30L104 36L122 32L140 38L160 33L178 37L196 30L210 34L224 26L236 30L250 22L262 27L274 20L286 27L300 23"


@nv("Sunset")
def sunset(k):
    k.face = k.lin([(0, "#f8a83a"), (.2, "#fbd06a"), (.24, "#8fb4d4"), (.5, "#ffffff"), (.62, "#ffffff"), (1, "#5a8cb8")])
    k.add(path(RANGE + "V46C260 40 240 48 210 44S150 48 120 44S40 48 0 42Z", WHITE), path("M26 24L20 34L30 36L38 31ZM44 22L40 34L52 36ZM250 22L242 34L256 36L262 28ZM274 20L268 32L282 34L286 27ZM196 30L190 38L204 40ZM104 36L112 42L124 40L122 32Z", "#7fa4c4"))
    head(k, "#1c2f7c", 140, 27, 151, 33, edge=WHITE, ew=2)
    b = "#2f5a9c"
    k.over(dies.fit("402", 28, 134, 52, 68, 10, b, .8), circle(149, 87, 4.4, b), dies.fit("KVD", 164, 270, 52, 68, 10, b, .8), lab(150, 140, "THE SILVER STATE", 10.5, WHITE, 95, OLDSERIF, "500"))
    holes(k)


@nv("Blue throwback")
def throwback(k):
    k.face = "#0a1f5c"
    k.add(rect(244, 9, 45, 24, WHITE))
    head(k, WHITE, 138, 27, 148, 33, family=SANS, weight="700")
    k.over(dies.fit("304", 26, 128, 49, 66, 8, WHITE, .74), dies.fit("NVK", 146, 258, 49, 66, 8, WHITE, .74))
    k.over("".join(circle(x, y, 3.8, WHITE) for x in (60, 234) for y in (14, 134)))


# ------------------------------------------------------------------ scenery

def dipper(k):
    k.add(rect(0, 0, 300, 150, k.rad([(0, "#6ac0e8"), (.5, "#1f5ab0"), (1, "#0a2a74")], .16, .4, .5)), path("M0 122L30 116L80 122L130 112L180 124L240 126L300 128V150H0Z", "#4a4a94"), path("M0 134L60 128L140 134L200 138H300V150H0Z", "#0f1f5c"))
    pts = ((18, 22), (30, 24), (38, 32), (46, 40), (44, 54), (62, 60), (66, 46))
    k.add("".join(circle(x, y, 5, "#cfe8f8", .3) + star(x, y, 4, WHITE, .22, points=4) for x, y in pts), "".join(circle((i * 61) % 110, (i * 37) % 90, .6 + i % 2 * .4, WHITE, .7) for i in range(24)))
    n = "#0f1a4c"
    k.add(path("M8 130C8 118 12 110 14 102C10 96 12 86 20 86C28 86 30 94 26 100C30 104 32 112 30 118L36 124L34 130ZM26 108L38 104V108L28 114Z", n), circle(42, 95, 5, n), path("M36 130L38 104C40 100 46 100 48 104L50 130H45L43 118L41 130ZM36 106L30 112", n, stroke=n, sw=2), circle(64, 84, 5.5, n), path("M58 130L60 110L56 108L60 92C62 89 67 89 69 92L78 74L80 76L72 98L74 110L70 112L70 130H66L65 114L62 130Z", n), path("M59 82C56 88 58 92 60 92L62 82Z", n))


plate("Friends of Nevada Wilderness - Starry Skies", "#0a2a74", dipper, dict(fill=WHITE, w=154, size=31, y=33, weight="400", x=149), T("Save Starry Skies", 15, 142, fill=WHITE, y=140, weight="400", x=149), dict(fill=WHITE, pair="SK", n=3, x0=134, x1=240, px=(94, 118)), bolts=False)


def lake_scene(k, sky="#c8d8ec", water="#dfe8f4"):
    k.add(rect(0, 0, 300, 150, k.lin([(0, sky), (.4, "#eef2f8"), (1, water)])), path("M0 44L30 30L62 42L96 26L130 38L170 24L210 38L246 26L300 40V62H0Z", "#c4b8c8"), path("M96 26L88 40L104 44L112 34ZM170 24L160 38L178 42L188 32ZM246 26L238 38L254 42Z", "#eee8f0"), rect(0, 60, 300, 2, "#a8b8d0"))


def conserve(k):
    lake_scene(k)
    k.add(g(fit("ky_causes.buck_head", 0, 0, h=86), 42, 62), path("M0 150V104C20 98 50 104 74 124L80 150Z", "#9a8468"), g(fit("shapes.trout", 0, 0, w=34, body="#7a8a5a", belly="#d8a89c", spots="#3a4a3a"), 80, 78, rotate=-24), fit("emblems.quail", 70, 118, h=30))
    k.add("".join(line(i * 5, 150, i * 5 + 3, 138 - (i * 7) % 9, "#8a7a4a", 1, .8) for i in range(22)))


plate("Conserve Wildlife", "#e4ecf6", conserve, dict(fill=INK, w=128, size=24, x=165, family=OLDSERIF, weight="800"), T("CONSERVE WILDLIFE", 11, 143, fill=INK, x=160, y=140, family=OLDSERIF), dict(fill=INK, pair="CW", x0=126, x1=268, px=(100, 122)))


def tortoise(k):
    k.add(rect(0, 0, 300, 150, k.lin([(0, "#c8a07c"), (.3, "#ecd4b8"), (1, "#f6e8d6")])), "".join(path(f"M{(i * 67) % 300 - 40} {18 + (i * 23) % 130}C{(i * 67) % 300} {8 + (i * 23) % 130} {(i * 67) % 300 + 50} {16 + (i * 23) % 130} {(i * 67) % 300 + 90} {22 + (i * 23) % 130}L{(i * 67) % 300 + 60} {30 + (i * 23) % 130}Z", c, .5) for i, c in enumerate(["#d8b08a", "#b88a64", "#f8ecdc"] * 5)), path("M0 118C30 108 70 120 100 116L120 124L70 134L0 140Z", "#a87a5a"))
    s, d = "#6a6450", "#2f2a20"
    k.add(path("M-4 116C-4 80 10 58 34 56C56 56 70 72 72 92C70 104 50 112 30 114Z", s, stroke=d, sw=1.4), "".join(path(p, "#857c62", stroke=d, sw=1) for p in ("M4 72L20 60L34 66L30 82L10 86Z", "M36 64L52 66L60 80L48 90L34 82Z", "M8 90L28 86L34 100L22 110L4 108Z", "M36 86L48 94L46 106L30 108Z")), path("M60 84C66 74 78 66 90 70C98 72 100 80 96 86L84 92C76 98 68 100 62 98Z", "#8a8068", stroke=d, sw=1.2), circle(88, 77, 2, INK), path("M96 83L86 84", "none", stroke=d, sw=1), path("M56 100C66 100 74 108 78 120L86 126H70C64 118 58 112 50 110ZM4 112C2 122 6 130 14 134L28 132C24 124 24 118 26 112Z", "#6f6852", stroke=d, sw=1.2), "".join(line(74 + i * 4, 122, 73 + i * 4, 128, d, 1.2) for i in range(4)), "".join(ellipse(62 + (i * 5) % 20, 104 + (i * 7) % 16, 2, 1.4, d, .6) for i in range(8)))


plate("Desert Conservation", "#f0dcc4", tortoise, dict(fill="#4a4038", w=149, size=32, y=36, x=151, family=OLDSERIF, edge="#e8d8c4", ew=.6), T("RESPECT & PROTECT", 11.5, 146, fill="#4a4038", x=151, y=140, family=OLDSERIF, edge="#f4e8d8"), dict(fill=INK, pair="DT", x0=136, x1=262, px=(108, 126), y=48))


def ducks(k):
    k.add(rect(0, 0, 300, 150, k.lin([(0, "#b08a80"), (.36, "#d8b09a"), (.5, "#b88a7c"), (.7, "#c8a08c"), (1, "#8a6460")])), "".join(ellipse((i * 71) % 300, 10 + (i * 17) % 40, 60, 6, c, .35) for i, c in enumerate(["#e8c8a8", "#8a6a70"] * 7)), path("M0 62L50 48L100 60L150 46L210 60L260 50L300 60V76H0Z", "#7a5450"), rect(0, 74, 300, 3, "#e4c0a8", opacity=.7), "".join(ellipse((i * 53) % 300, 84 + (i * 13) % 60, 24, .9, "#ecd0b8", .5) for i in range(24)))
    k.add("".join(fit("fauna.mallard_rising", x, y, h=h, head="#6a2f20", chest="#2a201c", grey="#d0c0b4", dk="#3a2a26", bill="#3a3434") for x, y, h in ((28, 24, 24), (64, 18, 22), (92, 46, 26))), "".join(path(f"M{x} {y}q4 -4 9 0l3 -4 2 3l-2 4h-10Z", "#4a3430") for x, y in ((60, 88), (78, 92), (96, 86), (110, 92))))
    k.add(path("M-4 150V112C8 104 30 106 46 112C58 116 70 116 76 110C74 98 70 86 80 78C90 72 100 78 102 88L116 98L100 100C98 114 92 126 80 134C60 144 30 146 14 150Z", "#c8b8a4", stroke="#2a201c", sw=1), path("M76 110C74 98 70 86 80 78C90 72 100 78 102 88C102 96 98 104 96 110C90 116 82 116 76 110Z", "#6a2f20"), path("M102 86L118 98L100 98Z", "#2f2a2a"), circle(91, 85, 2.4, "#d8a03a", stroke=INK, sw=1), path("M76 110C82 116 90 116 96 110C94 124 88 132 78 136C70 128 70 116 76 110Z", "#2a201c"), "".join(path(f"M{4 + i * 11} {114 + i % 2 * 4}q8 6 4 18", "none", stroke="#7a6454", sw=1.6) for i in range(6)), path("M-4 126C14 118 30 122 44 130L20 142L-4 146Z", "#6a4a3a"))


plate("Ducks Unlimited", "#c8a08c", ducks, dict(fill="#3a3436", w=138, size=30, y=30, x=150, weight="500", edge="#d8c0b4", ew=.6), T("DUCKS UNLIMITED", 13, 123, fill="#3a3436", x=151, y=139, family=OLDSERIF, weight="500"), dict(fill="#2f2a2c", pair="DU", n=3, x0=136, x1=248, px=(100, 122), y=46, h=66), bolts=False)


def climbers(k):
    t = "#1f5a6c"
    k.add(rect(0, 0, 300, 150, k.lin([(0, "#7fb8dc"), (.45, "#eaf2ee"), (.75, "#f8c04a"), (1, "#f08a1c")])), path("M96 126L130 116L160 120L190 108L214 118L240 112L270 120L300 116V150H60Z", "#e0701c"), path("M60 134L120 128L200 134L300 128V150H60Z", "#c8581c"), "".join(line(205, 118, 205 + 9 * math.cos(math.radians(a)), 118 + 9 * math.sin(math.radians(a)), "#2f5a3a", 1.6) for a in range(-170, 0, 24)), path("M205 118V130M280 132V114M280 124H274V118M280 126H286V120", "none", stroke="#2f5a3a", sw=2.6, cap="round"))
    k.add(path("M0 66L14 62L30 66L46 70L48 86L38 96L46 108L56 124L70 134L74 150H0Z", t), circle(27, 24, 5.5, t), path("M8 66L16 48L14 36C16 30 24 28 30 32L40 44L58 54L56 58L38 50L30 44L30 52L40 62L38 68L26 58L18 68Z", t), circle(72, 65, 5.5, t), path("M66 72L58 56L62 55L72 70L80 78L78 96L86 110L84 122H79L80 112L70 98L60 108L62 120L56 122L54 106L66 90Z", t))


plate("Golden Rule", "#e8f0ec", climbers, dict(fill="#1f5a6c", w=144, size=32, y=33, x=148, family=OLDSERIF, weight="500"), T("Live The Golden Rule", 14, 145, fill="#1f5a6c", x=148, y=140, weight="500"), dict(fill=INK, pair="LG", x0=130, x1=258, px=(104, 122), y=45))


def dam(k):
    k.add(rect(98, 0, 202, 150, k.lin([(0, "#ffffff", 0), (.2, WHITE), (1, WHITE)], 0, 0, 1, 0)), rect(0, 0, 118, 150, "#c4b4b8"), path("M0 0H118V26L90 30L60 24L20 32L0 28Z", "#a8b4d0"), path("M0 20L20 14L44 24L62 18L80 26L118 20V46H0Z", "#8a7a80"), path("M0 34L22 40L34 60L26 84L34 104L30 150H0Z", "#8a6a5c"), path("M118 30L96 40L88 62L94 86L82 112L88 150H118Z", "#a08474"), path("M20 44C40 36 80 36 98 44C96 66 90 88 84 102C68 108 46 108 32 102C28 86 22 64 20 44Z", "#f0e8e0"), "".join(path(f"M{24 + i * 8} {43 - (4 - abs(i - 4)) * .8:.1f}L{34 + i * 6} 103", "none", stroke="#c8b8ac", sw=.8) for i in range(9)), path("M20 44C40 36 80 36 98 44", "none", stroke="#6a5a5c", sw=2.4), "".join(rect(x, 30, 5, 14, "#d8ccc4", stroke="#8a7a74", sw=.6) for x in (38, 48, 68, 78)), path("M30 104H84L78 114H36Z", "#c8b4a0"), path("M36 114H78L70 150H44Z", "#5a7484"), path("M26 104L38 112L46 150H20ZM88 104L76 112L70 150H94Z", "#7a5a4c"))
    k.add(rect(84, 0, 60, 150, k.lin([(0, "#fdfdfd", 0), (1, "#fdfdfd")], 0, 0, 1, 0)))


plate("Hoover Dam", "#fdfdfd", dam, dict(fill="#1c3a7c", w=133, size=29, y=32, x=147, family=OLDSERIF, weight="700", edge=WHITE, ew=2), T("HISTORIC HOOVER DAM", 11.5, 138, fill="#1c3a7c", x=147, y=138, family=OLDSERIF, edge=WHITE, ew=2), dict(pair="BC", x0=128, x1=272, px=(99, 122), edge=WHITE), rim=True)


def tahoe(k):
    k.add(rect(0, 0, 300, 150, k.lin([(0, "#8fd0ec"), (.3, "#dff0fa"), (.75, "#d8eef8"), (1, "#7cc8e8")])))
    for d, f in (("M0 84L30 52L56 74L84 42L112 70L146 40L180 74L214 46L244 72L268 44L300 74V104L262 112L230 104L196 116L160 104L128 116L90 106L56 114L24 106L0 112Z", "#c9b8e0"), ("M30 52L22 74L36 84L48 66ZM84 42L72 66L88 80L100 58ZM146 40L134 64L152 78L166 58ZM214 46L204 68L220 78L232 60ZM268 44L258 66L276 76L288 60Z", "#f4f0fa")):
        k.add(path(d, f, stroke="#7a5ab0", sw=1.6, join="round"))
    k.add("".join(ellipse((i * 47) % 300, 124 + (i * 7) % 22, 30, 1, WHITE, .7) for i in range(12)))


@nv("Lake Tahoe")
def lake_tahoe(k):
    k.face = "#c8e4f2"
    tahoe(k)
    head(k, INK, 156, 27, 148, 32, family=OLDSERIF, weight="700")
    k.over(dies.fit("LT" + digits(k.slug, 5), 16, 276, 46, 70, 8, "#1f2f7c", .8, edge="#e8f0fa", edge_w=1))
    foot(k, "Protect Lake Tahoe", INK, 15, 158, 146, 139, weight="600")
    k.over(rect(3.5, 3.5, 293, 143, "none", stroke=WHITE, sw=7, rx=10))
    holes(k)


def welcome(k):
    y = "#f8c83a"
    k.add(rect(0, 0, 300, 150, k.lin([(0, "#0c0806"), (.3, "#1c140c"), (.5, "#8a7a5a"), (.72, "#ffffff"), (1, "#ffffff")], 0, 0, 1, 0)), "".join(rect(x, 116 - h, w, h + 40, "#2a2010") + "".join(rect(x + 1.5 + (j % 3) * 3, 118 - h + (j // 3) * 5, 1.6, 2, "#f8d86a", opacity=.85) for j in range(3 * int(h // 5)) if (j * 7 + x) % 4) for x, w, h in ((2, 11, 26), (15, 11, 40), (28, 11, 18), (42, 11, 30), (56, 11, 46), (70, 11, 22), (84, 11, 34))), rect(0, 118, 110, 32, "#1a120a"), "".join(ellipse((i * 23) % 100, 122 + (i * 5) % 26, 9, 1, "#f8a83a", .7) for i in range(18)))
    k.add(line(26, 40, 26, 116, "#c8b89a", 1.6), line(74, 40, 74, 116, "#c8b89a", 1.6), path("M14 62L22 50H78L86 62L78 78L50 88L22 78Z", "#fdfaf0", stroke=y, sw=2.4, join="round"), "".join(circle(20 + i * 10, 49, 5, "#fdfaf0", stroke="#c83a2c", sw=.8) + lab(20 + i * 10, 52, ch, 7.5, "#c83a2c", 5.5) for i, ch in enumerate("WELCOME")), lab(50, 60, "to Fabulous", 7, "#1f4a9c", 34, "'Brush Script MT','Snell Roundhand',cursive"), lab(50, 71, "LAS VEGAS", 11.5, "#d8302c", 56, SANS, "800"), lab(50, 78.5, "NEVADA", 5.5, "#1f4a9c", 24), "".join(line(33, 32, 33 + (15 if i % 2 == 0 else 8) * math.cos(i * math.pi / 8), 32 + (15 if i % 2 == 0 else 8) * math.sin(i * math.pi / 8), "#f08a2c", 1.8) for i in range(16)), star(33, 32, 9, y, .4, points=8))


plate("Las Vegas Commemorative", WHITE, welcome, dict(fill="#d8b82c", w=137, size=30, y=35, x=162, family="'Gill Sans','Optima',sans-serif", weight="700", edge="#4a3a0c", ew=1.2), T("Las Vegas Centennial 1905-2005", 10.5, 163, fill="#c8a81c", x=150, y=136, family=OLDSERIF), dict(fill=INK, pair="LV", x0=129, x1=274, px=(98, 122), y=47, edge=WHITE))


def charleston(k):
    k.add(rect(0, 0, 300, 150, k.lin([(0, "#f07a1c"), (.35, "#f8b03a"), (.6, "#fbe07a"), (1, "#fbe07a")])), path("M50 104L84 78L110 88L150 54L178 40L204 62L236 84L262 76L300 92V150H40Z", "#7a4a9c"), path("M178 40L164 56L150 76L166 70L172 84L184 68L196 78L198 58ZM84 78L74 90L88 94L96 84ZM262 76L252 88L268 90L276 82ZM110 88L104 100L118 98Z", WHITE), path("M40 126C90 108 160 124 220 110L300 118V150H40Z", "#c8b0dc"), path("M40 136C100 122 180 136 300 126V150H40Z", "#f4eefa"))
    k.add(path("M34 6L42 26L38 26L50 46L44 46L58 68L51 68L66 92L58 92L72 118L62 118L74 150H-6L4 118H-2L10 92H4L16 68H10L22 46H16L28 26H25Z", "#7f9c3a", stroke="#4a641c", sw=1), "".join(path(f"M{34 - 4 - i * 3} {34 + i * 14}q{4 + i * 3} 8 {8 + i * 6} 0", "none", stroke="#4a641c", sw=1.4) for i in range(8)))


plate("Mount Charleston", "#fbe07a", charleston, dict(fill="#5a2f8c", w=156, size=30, y=33, x=151, weight="600", edge="#fbd87a", ew=1), T("MT. CHARLESTON", 14, 145, fill="#1f1a4c", x=158, y=139, weight="600"), dict(fill="#1f3a8c", pair="MT", x0=122, x1=264, px=(94, 116), edge="#f8f0fc"))


def pyramid(k):
    k.add(rect(0, 0, 300, 150, k.lin([(0, "#b4c4e4"), (.35, "#e8eef8"), (.6, "#a8bce0"), (1, "#c4d0ec")])), path("M0 30L40 18L90 30L140 20L190 32L230 24L300 34V56H0Z", "#c4c0dc"), path("M224 56C226 38 236 28 246 26C254 28 258 40 268 46L286 56L296 74L290 84H214C212 72 218 64 224 56Z", "#a89cb0"), path("M236 40L232 60L240 80M250 36L254 58L250 82M268 50L272 70", "none", stroke="#7a6c8c", sw=1.6), path("M0 70C14 58 34 62 46 78C60 84 76 98 84 118L100 150H0Z", "#b8a8b4"), path("M6 78L18 98L12 126L30 150M30 74L40 100L34 124L52 150M56 90L62 112L58 130L76 150", "none", stroke="#8a7a90", sw=2), "".join(ellipse((i * 59) % 300, 86 + (i * 11) % 58, 26, 1.2, WHITE, .6) for i in range(20)))
    for x, y, s in ((60, 26, .52), (112, 40, .4), (188, 26, .36)):
        k.add(g(path("M-40 -6C-24 -16 -10 -10 0 0C10 -12 26 -16 44 -10C30 -6 18 0 10 8L-2 10C-14 0 -26 -4 -40 -6Z", "#eef2fa", stroke="#8a98bc", sw=1.4) + path("M4 6L26 14L8 12Z", "#c8b8a8"), x, y, s))
    k.add(g(fit("shapes.trout", 0, 0, w=70, body="#8a84a8", belly="#d8a0b0", spots="#4a4468"), 252, 116, rotate=8))


plate("Pyramid Lake", "#c8d4ec", pyramid, dict(fill="#17171b", w=137, size=30, y=32, x=149, family=OLDSERIF, weight="700", edge="#e4eaf6", ew=1), T("Preserve Pyramid Lake", 17, 158, fill=WHITE, x=151, y=139, family="'Snell Roundhand','Brush Script MT',cursive", edge="#2a2a4c", ew=2.4), dict(fill=INK, pair="PL", n=3, x0=94, x1=202, px=(40, 66), edge="#e8eef8"), rim=True)


def cliffs(k):
    k.add(rect(0, 0, 118, 150, "#a87a5c"), path("M0 0H118V26L90 18L64 24L40 12L18 26L0 20Z", "#7fa8dc"), ellipse(24, 10, 24, 5, WHITE, .7), ellipse(84, 8, 22, 4, WHITE, .6), path("M0 28L18 24L40 10L64 24L90 18L118 28V56L90 48L58 56L28 46L0 54Z", "#b88a64"), path("M0 50L28 44L58 54L90 46L118 54V80L84 76L50 82L20 74L0 80Z", "#a83a34"), path("M0 60L30 56L60 66L118 62", "none", stroke="#c86a54", sw=3), path("M0 78L22 74L50 82L84 76L118 80V150H0Z", "#a88464"), "".join(path(f"M{4 + i * 12} {30 + (i * 11) % 20}L{8 + i * 12} {80 + (i * 7) % 12}L{2 + i * 12} {118 + (i * 5) % 16}L{8 + i * 12} 150", "none", stroke=("#6a4434", "#d8b08a")[i % 2], sw=1.8, opacity=.7) for i in range(10)), path("M0 128L20 118L44 130L70 120L92 134L118 126V150H0Z", "#6a4c34"), rect(66, 0, 60, 150, k.lin([(0, "#fdfdfd", 0), (.8, "#fdfdfd"), (1, "#fdfdfd")], 0, 0, 1, 0)))


plate("Red Rock Canyon", "#fdfdfd", cliffs, dict(fill="#2f3290", w=139, size=29, y=34, x=148, weight="700", edge=WHITE, ew=2), T("Red Rock Canyon", 12, 105, fill="#9a3a2a", x=148, y=138, edge=WHITE, ew=2), dict(fill="#2f3290", pair="RC", x0=130, x1=274, px=(99, 123), y=49, edge=WHITE), rim=True)


def racer(k):
    k.add(rect(0, 0, 300, 150, k.lin([(0, "#a8c0d8"), (.5, "#d8e4ee"), (.8, "#c0ccd8"), (1, "#8a98a8")])), "".join(ellipse((i * 67) % 300, 10 + (i * 23) % 100, 50, 7, WHITE, .4) for i in range(14)), path("M0 128L50 116L110 122L170 110L230 122L300 116V150H0Z", "#6a7888"), path("M0 140L90 130L190 138L300 130V150H0Z", "#4a5868"))
    d = "#1f2830"
    k.add(g(path("M-46 0C-40 -8 -16 -11 4 -9L30 -6L40 -16L44 -15L42 1L30 4C10 9 -20 10 -40 7Z", d) + path("M-14 -4L8 -62L16 -62L14 -2ZM-14 4L18 56L26 54L14 4Z", "#2f3c48", stroke="#8fa0b0", sw=.8) + path("M-8 -10C-2 -18 10 -17 14 -9Z", "#a8c8dc", stroke=d, sw=1) + path("M-47 -26L-45 26", "none", stroke="#5a6878", sw=1.6) + path("M-46 -2L-52 0L-46 3Z", "#c8202c") + path("M30 -2L40 -4L46 6L38 4Z", d) + path("M-34 1H26", "none", stroke="#c8d4e0", sw=1.4), 52, 60, .84, rotate=16))
    k.add(path("M17 80H29L36 132H10Z", "none", stroke="#1f3a7c", sw=2.4), "".join(path(f"M{17 - i * 1.7:.1f} {84 + i * 12}L{30 + i * 1.7:.1f} {94 + i * 12}M{29 + i * 1.7:.1f} {84 + i * 12}L{16 - i * 1.7:.1f} {94 + i * 12}", "none", stroke="#c8303a", sw=1.4) for i in range(4)), rect(17.5, 84, 11, 36, WHITE, stroke="#c8303a", sw=.8), "".join(lab(23, 91.5 + i * 8.4, ch, 7.5, "#c8303a", 6, SANS, "800") for i, ch in enumerate("RENO")))


plate("Reno Air Races", "#c8d8e6", racer, dict(fill=INK, w=144, size=29, y=33, x=149, weight="800", edge="#d8e4ee", ew=1), T("RENO AIR RACES", 14.5, 112, fill=INK, x=153, y=138, family=SANS, style="italic", weight="800", edge=WHITE, ew=2), dict(fill="#1c3f8c", pair="RR", x0=126, x1=268, px=(96, 120), edge="#e8eef6"), rim=True)


def horseman(k):
    k.add(rect(0, 0, 300, 150, k.lin([(0, "#a83a94"), (.3, "#d88ac4"), (.65, "#fbeaf6"), (.85, "#e8a8cc"), (1, "#c86aa8")])), circle(40, 98, 15, "#fdf6a8"), circle(40, 98, 26, "#f8d83a", .5), path("M0 120C24 108 60 112 84 124C120 132 200 128 300 134V150H0Z", INK))
    k.add(path("M4 104C2 90 8 80 18 78L44 76C54 70 60 62 66 58L70 52L74 57C80 60 86 68 90 74L86 79L76 74C74 84 70 90 66 94L68 112L64 126H59L61 112L56 98L30 98L24 112L28 126H22L16 112L14 100C10 106 8 116 4 122C0 116 2 110 4 104Z", INK), path("M30 78L26 62C26 54 32 50 38 50C44 50 46 56 46 60L58 68L56 72L44 68L44 78L50 92L48 100H43L44 92L34 82Z", INK), circle(37, 44, 5.5, INK), path("M26 41C32 38 32 32 38 32C43 32 43 38 49 40C44 43 32 44 26 41Z", INK), path("M57 70C64 74 72 72 80 70", "none", stroke=INK, sw=1))


plate("Rodeo", "#e8b8d8", horseman, dict(fill="#f8d81c", w=134, size=29, y=34, x=148, family=OLDSERIF, weight="700"), T("THE RODEO STATE", 14, 135, fill="#f8e83a", x=148, y=140, family=OLDSERIF, weight="700"), dict(fill=INK, pair="NR", x0=126, x1=270, px=(96, 118), y=47), rim=True)


def ram_portrait(k, x, y, s, flip=1, coat="#a89484", horn="#c8b49c", dk="#4a3c34"):
    """A bighorn ram's head and neck, looking right."""
    k.add(g(path("M-34 70C-38 40 -34 10 -20 -8C-10 -20 8 -22 18 -12L32 4C40 12 44 20 42 26C38 32 28 32 20 26C16 34 18 50 24 70Z", coat, stroke=dk, sw=1.4) + path("M32 4C40 12 44 20 42 26C38 32 30 31 26 28C30 22 32 14 28 6Z", "#efe6dc") + path("M41 20L36 24M30 20C34 22 38 26 38 29", "none", stroke=dk, sw=1.2) + ellipse(17, 0, 3, 2.4, "#d8a83a", None) + ellipse(17, 0, 1, 2, INK) + path("M8 -14C-8 -34 -40 -26 -42 0C-42 22 -24 34 -8 28C2 24 6 14 0 8C-6 4 -14 8 -14 14C-20 10 -20 -2 -10 -4C2 -6 14 4 12 18C8 38 -18 46 -38 34C-60 20 -58 -18 -34 -32C-16 -42 6 -36 14 -18Z", horn, stroke=dk, sw=1.4, join="round") + "".join(path(f"M{-22 + 21 * math.cos(math.radians(a)):.1f} {3 + 23 * math.sin(math.radians(a)):.1f}L{-22 + 34 * math.cos(math.radians(a)):.1f} {3 + 36 * math.sin(math.radians(a)):.1f}", "none", stroke=dk, sw=.9, opacity=.7) for a in range(60, 320, 16)), x, y, s * flip, s))


def ewe_range(k):
    k.add(rect(0, 0, 300, 150, k.lin([(0, "#d4dce8"), (.4, "#e8e4e0"), (1, "#d8c8b8")])), path("M0 48L40 34L80 46L130 28L180 44L230 30L300 44V150H0Z", "#ccc0c0"), "".join(path(f"M{(i * 47) % 300 - 20} {52 + (i * 19) % 90}l22 -8l20 6l14 10l-30 6Z", c, .6) for i, c in enumerate(["#c8a894", "#b8a8a4", "#e8dcd0", "#a89088"] * 7)))
    k.add(outline(47, 78, 108, "none", stroke=INK, sw=1.8))
    ram_portrait(k, 70, 52, .62, 1, "#8a5a34", "#b8804a", "#3a2010")
    ram_portrait(k, 34, 86, .78, 1, "#7a4a2a", "#c08a50", "#3a2010")
    k.add(rect(8, 24, 36, 22, "#3a3430"), lab(26, 42, "NBU", 17, WHITE, 31, CON, "800"))


plate("Nevada Bighorns Unlimited", "#ddd4cc", ewe_range, dict(fill=INK, w=130, size=30, y=33, x=155, weight="500"), T("ENHANCING WILDLIFE", 11.5, 155, fill=INK, x=153, y=139, family=OLDSERIF), dict(fill=INK, pair="EW", x0=130, x1=266, px=(101, 124), y=47))


def painted_ram(k):
    k.add(rect(0, 0, 300, 150, k.lin([(0, "#8fb8dc"), (.4, "#c8c4c8"), (.6, "#f4d0a0"), (.8, "#e0b078"), (1, "#a8947c")])), path("M60 118L120 108L190 116L250 106L300 114V150H60Z", "#a89478"), path("M80 134L180 126L300 132V150H70Z", "#8a8468"))
    ram_portrait(k, 44, 62, 1.12, 1, "#a8988c", "#c0ac98", "#5a4c44")
    k.add(path("M0 150V128C16 116 60 118 74 140L78 150Z", "#a8988c"))


plate("Support Wildlife", "#d8c8b8", painted_ram, dict(fill="#1c3a7c", w=143, size=30, y=34, x=153, weight="700", edge="#c8d4e4", ew=1), T("SUPPORT  WILDLIFE", 12, 164, fill="#1c2f6c", x=157, y=138, weight="600"), dict(fill="#1c3a7c", pair="SW", x0=128, x1=272, px=(98, 122), y=47, edge="#ece0d4"))


def patriot(k):
    import insignia as ins
    k.add(ins.wave(-10, -10, 330, 160, amp=.1, phase=.4, cycles=1.1, red="#f0b4ac", white="#fdf6f2", blue="#fdf6f2", canton=.01, stars=False), path("M0 0H90C74 20 60 24 44 30C28 36 14 50 0 62Z", "#1f4a94"), "".join(star(x, y, 6, WHITE) for x, y in ((12, 14), (32, 12), (54, 10), (12, 34), (32, 28), (74, 6))), fit("va_military.bald_eagle", 38, 92, h=104))


plate("United We Stand", "#fdf6f2", patriot, dict(body="Nevada", fill="#1c3a94", w=134, size=42, y=37, x=152, family="'Brush Script MT','Snell Roundhand',cursive", weight="700"), [T("United We Stand", 9.5, 70, fill="#c8202c", x=152, y=130, family=OLDSERIF, style="italic"), T("WE WILL NEVER FORGET", 7.2, 96, fill="#1c3a94", x=152, y=139.5, family=OLDSERIF)], dict(fill="#1c3a94", pair="US", x0=112, x1=262, px=(84, 106), y=44, h=66, edge=WHITE), rim=True)
