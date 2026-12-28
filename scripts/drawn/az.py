"""Arizona's plates, drawn against ADOT's plate gallery (azmvdnow.gov/plates,
Dec 2026); references are in reference-images/arizona/. The gallery shows blank
templates, so the numbers here are samples in the state's style: three letters
and four digits. This module holds the shared frame and the state's own and
scenic plates; az_causes.py has the causes, az_clubs.py the schools, teams and
organizations, az_service.py the veteran, police, fire and tribal plates.

The frame: ARIZONA in wide capitals across the top, a rounded YEAR sticker box
at the upper right, an emblem at the left and one line along the foot. About
half the plates also show four round bolt holes."""

import math

import dies
from fitted import fit
from greatlakes import INK, WHITE
from kit import OLDSERIF, SANS, circle, drawn, ellipse, g, line, path, rect, star
from lettering import lab

BLACK = "#201f1f"
EXT = "'Helvetica Neue',Arial,sans-serif"
MONT = "'Montserrat','Avenir Next','Futura','Helvetica Neue',Arial,sans-serif"
CON = "'DIN Condensed','Arial Narrow','Helvetica Neue',Arial,sans-serif"
ITAL = "'Avenir Next','Gill Sans','Helvetica Neue',Arial,sans-serif"
HAND = "'Bradley Hand','Chalkboard SE','Comic Sans MS',cursive"


def az(design):
    return drawn("Arizona", design)


def saguaro(x, base, h, c="#17130f", hi=None, flip=1, arms=((.38, .74, -1), (.5, .84, 1)), w=.13):
    """A saguaro standing on `base`; arms are (height of the elbow, height of the tip, side)."""
    t = h * w
    o = path(f"M{-t / 2:.1f} 2V{-h + t / 2:.1f}A{t / 2:.1f} {t / 2:.1f} 0 0 1 {t / 2:.1f} {-h + t / 2:.1f}V2Z", c)
    for a, b, s in arms:
        reach, q = (h * .12 + t) * s, t * .74
        o += path(f"M0 {-h * a:.1f}H{reach * .55:.1f}Q{reach:.1f} {-h * a:.1f} {reach:.1f} {-h * (a + .1):.1f}V{-h * b + q / 2:.1f}", "none", stroke=c, sw=round(q, 1), cap="round")
    if hi:
        o += "".join(line(round(d * t, 1), -2, round(d * t, 1), round(-h + t * .6, 1), hi, round(t * .1, 2)) for d in (-.22, .06, .3))
    return g(o, x, base, flip, 1)


def head(k, fill=WHITE, w=135, size=22, y=33, family=EXT, weight="700", body="ARIZONA", x=149.5, edge=None, ew=1.4, over=False, **kw):
    (k.over if over else k.add)(lab(x, y, body, size, fill, w, family, weight, stroke=edge, sw=ew if edge else None, **kw))


def year(k, c=WHITE, fill="none", ink=None):
    k.add(rect(257, 10, 32, 26, fill, stroke=c, sw=1, rx=3.4), lab(273, 25.8, "YEAR", 7.2, ink or c, 18.6, SANS, "700"))


def holes(k, c="#8b8d90", fill="#fbfbfa"):
    k.over("".join(circle(x, y, 3.3, fill, stroke=c, sw=.9) for x in (60.5, 239) for y in (15.5, 134.5)))


def sample(slug):
    return dies.letters(slug, 3) + "".join(str((sum(map(ord, slug)) * 7919 >> i * 3) % 10) for i in range(4))


def number(k, fill=WHITE, x0=94, x1=286, y=44, h=62, s=6.6, chars=None, edge=None, ew=.8):
    k.over(dies.fit(chars or sample(k.slug), x0, x1, y, h, s, fill, .76, edge=edge, edge_w=ew))


def foot(k, body, fill=WHITE, size=11, w=None, y=139, x=149.5, family=EXT, weight="700", style=None, edge=None, ew=1.2, stretch=None):
    k.over(lab(x, y, body, size, fill, w, family, weight, style=style, stroke=edge, sw=ew if edge else None, stretch=stretch))


def paint(k, face, art, hd, yr, ft, num, bolts, rim=None):
    k.face = k.lin(face) if isinstance(face, list) else face
    body = art(k) if callable(art) else art
    if isinstance(body, str):
        k.add(body)
    if rim:
        k.add(rect(2.4, 2.4, 295.2, 145.2, "none", stroke=rim[0], sw=rim[1], rx=8))
    head(k, **hd)
    year(k, **(yr or {"c": hd.get("fill", WHITE)}))
    number(k, **(num or {}))
    for f in [ft] if isinstance(ft, dict) else ft or ():
        foot(k, **f)
    if bolts:
        holes(k)


def plate(design, face, art="", hd=None, ft=None, yr=None, num=None, bolts=False, rim=None):
    """A plate in the shared frame. `ft` is one line's settings or a list of them."""
    @az(design)
    def fn(k):
        paint(k, face, art, dict(hd or {}), yr, ft, num, bolts, rim)
    return fn


def T(body, size=11, w=None, **kw):
    return dict(body=body, size=size, w=w, **kw)


def dusk(art, title, ink, size=13, x=214, w=130, family="'Myriad Pro','Gill Sans','Helvetica Neue',Arial,sans-serif", weight="400", hd="#0f7f8f", number_ink="#4a2f52"):
    """The desert-dusk ground several groups share: teal sky fading to white, a
    peach horizon, purple mountains and saguaros. Returns settings for paint()."""
    def scene(k):
        k.add(rect(0, 0, 300, 150, k.lin([(0, "#7fb4b6"), (.18, "#cfe2e3"), (.32, "#ffffff"), (.68, "#ffffff"), (.8, "#f7c48a"), (1, "#ee9a52")])), circle(122, 126, 11, "#fff7e4"),
              path("M0 129L12 123L26 125L40 117L52 119L66 109L74 112L82 108L90 114L100 119L112 126L132 131L180 130L240 133L300 131V150H0Z", "#6b4468"), path("M0 140C60 134 140 138 300 138V150H0Z", "#7d5578"))
        k.add("".join(saguaro(*a, c="#6b4468") for a in ((143, 131, 20), (151, 131, 11), (292, 134, 26), (140, 131, 9))), art)
    return dict(face=WHITE, art=scene, hd=dict(fill=hd, w=150, size=17, y=29, edge=WHITE, ew=2), yr=dict(c="#2a6a72"), num=dict(fill=number_ink), bolts=True,
                ft=dict(body=title, fill=ink, size=size, x=x, w=w, y=124.5, family=family, weight=weight))


# ------------------------------------------------------------------ state designs and scenes

def flag_rays(cx, cy, r, cols, a0=180, a1=360, n=13):
    out = ""
    for i in range(n):
        a, b = (math.radians(a0 + (a1 - a0) * j / n) for j in (i, i + 1))
        out += path(f"M{cx} {cy}L{cx + r * math.cos(a):.1f} {cy + r * math.sin(a):.1f}L{cx + r * math.cos(b):.1f} {cy + r * math.sin(b):.1f}Z", cols[i % 2])
    return out


plate("Arizona Centennial", "#1c3a92", flag_rays(28, 63, 330, ("#c8202c", "#f6b21c"), 180, 360, 26) + rect(0, 63, 300, 90, "#1c3a92") + path("M106 0H300V63H96Z", "#b81434", .55) + star(28, 64, 41, "#f6ab1c", .4, stroke=WHITE, sw=2.4) + path("M0 122L8 131L0 141V150H300V141L292 131L300 122V122H0Z", "#c0142e") + rect(0, 117, 300, 26, "#c0142e"),
      dict(edge="#1c2a6e", w=146, size=24, y=34), [T("CENTENNIAL", 17, 146, y=137, weight="900"), T("1912", 14, 36, x=30, y=136, weight="900"), T("2012", 14, 36, x=270, y=136, weight="900")], num=dict(edge="#0f1f5c", y=46, h=60), bolts=True)
plate("Arizona Education", [(0, "#3a3a3a"), (.5, "#5f5e5c"), (1, "#4a4948")], lambda k: flag_rays(149, 84, 260, ("#4a4a49", "#6f6e6c")) + rect(0, 0, 300, 40, k.lin([(0, "#2a2a2a"), (1, "#2a2a2a", 0)])) + rect(0, 68, 300, 82, k.lin([(0, "#1f201f"), (1, "#3a3a38")])) + star(149, 82, 53, "#8d8b87", .4), dict(w=153), T("SUPPORTING ARIZONA EDUCATION", 9, 153, style="italic", weight="400", family=ITAL))


def highways(k):
    k.add("".join(path(f"M{-20 + (i * 71) % 300} {18 + i * 7}C{40 + (i * 71) % 300} {10 + i * 7} {90 + (i * 71) % 300} {24 + i * 7} {150 + (i * 71) % 300} {15 + i * 7}C{100 + (i * 71) % 300} {30 + i * 7} {40 + (i * 71) % 300} {22 + i * 7} {-20 + (i * 71) % 300} {18 + i * 7}Z", ("#f0603a", "#5a1f4a", "#f89a3a", "#8a2348")[i % 4], .55) for i in range(14)))
    k.add(path("M0 128C40 122 90 130 150 125S260 130 300 123V150H0Z", "#120c0e"), saguaro(62, 134, 92, "#120c0e", arms=((.34, .76, -1), (.4, .82, 1)), w=.17), saguaro(236, 134, 122, "#120c0e", arms=((.42, .74, -1), (.36, .62, 1)), w=.13), saguaro(124, 130, 44, "#120c0e", arms=((.4, .64, -1), (.5, .8, 1))), saguaro(180, 130, 42, "#120c0e", flip=-1), saguaro(266, 130, 28, "#120c0e"), saguaro(286, 130, 40, "#120c0e"), saguaro(28, 130, 22, "#120c0e"))


plate("Arizona Highways", [(0, "#4a2458"), (.25, "#9a2f5c"), (.5, "#d63a44"), (.72, "#f0702c"), (.88, "#f8b42c"), (1, "#f8c84a")], highways, dict(w=153, size=20, edge=INK), T("ARIZONA HIGHWAYS MAGAZINE", 8.6, 128, weight="800", family=ITAL), num=dict(edge="#3a0f1c", y=46, h=60))


def golden_rule(k):
    k.add(flag_rays(150, 42, 220, ("#6a2f7c", "#f8d02c"), 180, 360, 15), circle(150, 42, 17, "#fdf08a"),
          path("M0 40L30 36L52 40L100 38L170 40L230 36L300 40V150H0Z", "#4a2a72"), path("M0 62L36 40L70 44L92 72L60 100L20 112L0 104Z", "#d8622c"), path("M60 42L112 40L96 62L120 76L84 104L56 92L74 70Z", "#e88a3a"), path("M118 42L172 40L150 60L172 78L128 106L92 98L118 74Z", "#b83a3a"),
          path("M176 42L236 38L204 62L226 84L172 108L136 100L172 78Z", "#e88a3a"), path("M238 38L300 42V104L240 108L206 94L232 76Z", "#c02f5c"), path("M0 96L60 90L130 100L200 94L300 100V150H0Z", "#8a2a1c"), path("M0 110L80 104L180 112L300 108V118L180 122L80 114L0 120Z", "#6a1f16"))
    k.add("".join(path(f"M{x} {y}L{x + 24} {y - 3}L{x + 20} {y + 1}Z", "#f6c06a") for x, y in ((20, 60), (74, 54), (100, 86), (130, 56), (186, 58), (180, 88), (246, 60), (30, 88), (252, 84))), circle(272, 47, 13, "#fff4d0"), circle(272, 47, 17, "#fbe7a0", .5), saguaro(274, 142, 88, "#5fa84a", "#2f6a2c", w=.13, arms=((.34, .6, -1), (.42, .72, 1))))


plate("Golden Rule", "#e8702a", golden_rule, dict(family=OLDSERIF, size=32, w=184, y=37, edge="#8a3a1c", ew=1), T("LIVE THE GOLDEN RULE", 13.6, 206, fill="#f8d42c", family=OLDSERIF, weight="900", edge="#5a1f0f", ew=1.6, y=131), num=dict(edge="#4a1a10", x0=80, x1=262, y=46, h=62), bolts=True)
plate("In God We Trust", [(0, "#2f78b4"), (.55, "#4a94c4"), (.8, "#9ab89a"), (1, "#d8c06a")], lambda k: "".join(path(f"M42 132L{42 + 320 * math.cos(math.radians(a)):.1f} {132 + 320 * math.sin(math.radians(a)):.1f}L{42 + 320 * math.cos(math.radians(a + 8)):.1f} {132 + 320 * math.sin(math.radians(a + 8)):.1f}Z", WHITE, .13) for a in range(190, 356, 17)) + circle(42, 128, 44, k.rad([(0, "#fdf3a0"), (1, "#f8e88a", 0)], .5, .5, .5)) +
      path("M0 128L24 118L48 124L74 126L110 120L142 122L176 114L204 118L236 116L262 110L300 117V150H0Z", "#34393f") + path("M0 134C60 130 160 136 300 128V150H0Z", "#272b30") + "".join(lab(40, y, t, z, "#e9ecee", w, OLDSERIF, "700", stroke="#1c2a36", sw=1.4) for t, y, z, w in (("IN", 53, 12, 13), ("GOD", 69, 20, 48), ("WE", 79, 10, 16), ("TRUST", 97, 20, 64))),
      dict(family=OLDSERIF, size=20, w=122, y=30, edge="#1c1c1c"), num=dict(fill="#17222c", x0=96), bolts=True)
plate("Alternative Fuel", "#18a5e4", rect(3.6, 3.6, 292.8, 142.8, "none", stroke=WHITE, sw=3, rx=9) + "".join(circle(x, y, r, WHITE) for x, y, r in ((22, 95, 11), (40, 86, 13), (58, 80, 17), (78, 86, 13), (92, 97, 11), (46, 97, 14), (72, 98, 14), (124, 66, 15), (142, 50, 18), (166, 40, 26), (196, 44, 24), (222, 56, 20), (236, 70, 13), (150, 74, 17), (180, 76, 17), (212, 76, 15), (226, 122, 9), (240, 112, 13), (256, 107, 14), (272, 112, 11), (280, 124, 9), (246, 127, 11), (264, 128, 11))),
      dict(fill="#3a3a94", w=156, size=17, y=30), [T("CLEAN AIR - BLUE SKIES", 7.6, 103, fill="#2a6fa8", y=39, style="italic"), T("ALTERNATIVE  FUEL", 14, 156, fill="#1273b0", y=136, style="italic", weight="400")], yr=dict(c="#1273b0"), num=dict(fill="#2f3f94", x0=24, x1=276, y=48), bolts=True)


def environment(k):
    k.add(path("M0 50C20 36 40 34 58 44C80 56 96 30 126 32C150 34 160 52 184 44C210 30 236 38 254 44C270 34 288 34 300 42V150H0Z", "#dcd6ea"), path("M0 100C14 84 30 78 50 92C66 98 80 78 104 90C130 98 150 84 176 86C206 76 230 74 252 90C272 84 288 86 300 96V150H0Z", "#b01f8a"))
    k.add(g(path("M-9 60V-54C-9 -66 9 -66 9 -54V60Z", "#7fcfc6") + path("M-10 -4H-22Q-32 -4 -32 -16V-40M10 10H22Q32 10 32 -4V-26", "none", stroke="#7fcfc6", sw=11, cap="round") + path("M-4 -52V58M3 -56V58M-30 -36V-12M32 -22V-4", "none", stroke="#3fa8a0", sw=1.2), 154, 92, 1.0, rotate=-4))
    dancer = path("M2 -22L6 -14L0 -8L-8 -10C-12 -4 -12 2 -8 6L-16 14L-14 24H-9L-8 16L0 10L6 18L4 26H10L12 16L4 4C8 0 8 -6 6 -8L16 -12L20 -8L22 -14L12 -18L10 -26L6 -20L4 -28L0 -26L-2 -30L-4 -24L-10 -26L-6 -18Z", "#7fcfc6")
    k.add(g(dancer, 24, 112, 1.05), g(dancer, 276, 112, -1.05, 1.05))


plate("Environmental", [(0, "#b8318a"), (.12, "#e86a5a"), (.26, "#f8b83a"), (.4, "#fbd86a"), (1, "#fbd86a")], environment, dict(fill="#f8e08a", w=145, size=19, y=29, edge="#c86a5a", ew=.6), T("PROTECT OUR ENVIRONMENT", 11.4, 204, fill="#f8d86a", y=121), yr=dict(c=WHITE), num=dict(fill="#4a1a5c", y=42, h=60, edge="#f4f0fa"), bolts=True)


def history(k):
    k.add("".join(ellipse(x, y, a, b, c, .5) for x, y, a, b, c in ((100, 26, 60, 12, "#c8e0f4"), (150, 50, 50, 12, "#e4eef8"), (60, 60, 40, 14, "#2a5a9c"), (110, 84, 60, 12, "#24508a"), (210, 40, 56, 12, "#d8cfc4"), (250, 66, 60, 14, "#e8b88a"), (270, 90, 50, 10, "#b88a6a"), (190, 80, 44, 10, "#7f8fae"), (30, 30, 34, 12, "#5a8fd0"))))
    k.add(path("M26 52L20 62L27 66L18 80L26 84L22 104M27 66L38 72L34 82L42 90", "none", stroke="#eaf2fc", sw=1.4, join="round"), path("M0 104C60 100 100 106 160 103L230 96L262 100L300 98V150H0Z", "#2b2624"), "".join(saguaro(*a, c="#1c1816") for a in ((20, 108, 42), (236, 100, 14), (250, 100, 12), (285, 100, 14), (294, 100, 10))))
    k.add(path("M18 18L46 62M46 18L18 62M14 18H24M40 18H50M14 62H24M40 62H50M12 40H20M44 40H52M24 28H40M24 52H40", "none", stroke="#e0a06a", sw=3.4, cap="round"), path("M8 36V44M56 36V44", "none", stroke="#e0a06a", sw=2, cap="round"))


plate("Arizona Historical Society", [(0, "#4a8ad0"), (.4, "#5f9ad8"), (.7, "#8fa8c4"), (1, "#8a7a6a")], lambda k: k.add(rect(150, 0, 150, 110, k.lin([(0, "#e8c49a", 0), (1, "#e8b07a")], 0, 0, 1, 0))) and history(k), dict(w=146, size=17, y=27, edge="#24426a"), T("ARIZONA HISTORICAL SOCIETY", 10, 172, y=121, family=ITAL), num=dict(edge="#24344a", y=36, h=60))


def wildlife(k):
    k.add(rect(0, 0, 300, 150, k.lin([(0, "#8fae7c"), (.14, "#9fc4d4"), (.4, "#5f9ed0"), (.56, "#8fc0e0"), (.6, "#6f9a5a"), (.76, "#7fae4a"), (1, "#4f7f52")])))
    k.add("".join(ellipse((i * 47) % 90 - 6 + (210 if i % 2 else 0), (i * 29) % 56, 16, 9, ("#5f7a3a", "#8a9a5a", "#4a6a34")[i % 3], .8) for i in range(24)), "".join(line(x, 86 + (x * 7) % 24, x + 3, 80 + (x * 7) % 24, "#a9c86a", .8) for x in range(70, 236, 4)))
    ant = path("M14 -8C8 -18 6 -30 14 -40M14 -8C26 -14 34 -26 32 -40M9 -26L0 -34M8 -20L-4 -24M31 -28L42 -36M30 -20L44 -24M12 -34L6 -44M32 -34L38 -46", "none", stroke="#d8bf86", sw=3, cap="round")
    elk = path("M8 -8L22 -10L30 0L38 14L34 20L24 14C24 24 28 34 30 46H-14C-10 28 -4 6 8 -8Z", "#8a6844", stroke="#3a2a1c", sw=.8) + path("M8 0C2 14 -4 30 -8 46H26C24 34 20 20 18 8Z", "#4a3626") + circle(24, 2, 1.4, INK) + path("M6 -6L-4 -10L4 0Z", "#8a6844")
    k.add(g(ant + elk, 42, 34, 1.0))
    prong = path("M10 -14C6 -24 10 -30 16 -30M18 -14C18 -24 22 -28 26 -26M13 -22L20 -20", "none", stroke="#1f1a18", sw=2.4, cap="round") + path("M8 -12L22 -12L30 2L27 7L18 4C20 14 24 20 34 24V48H4C6 28 2 6 8 -12Z", "#c98a50", stroke="#4a2c18", sw=.8) + path("M10 6L20 8L20 13L8 12ZM8 18L22 20L24 26L6 24ZM24 40H34V48H20Z", "#f6ecd8") + path("M22 -8L29 3L24 0Z", "#2a201a") + circle(20, -5, 1.3, INK)
    k.add(g(prong, 8, 74, 1.02))
    ram = path("M0 0C10 -10 30 -8 40 4L52 18C54 24 48 28 42 26L28 20C20 30 4 28 -8 30V6Z", "#a98d6c", stroke="#4a3a2a", sw=.8) + path("M12 -2C-4 -12 -18 2 -10 16C-4 26 10 24 12 14", "none", stroke="#d8c49a", sw=8, cap="round") + path("M8 -4L4 -11M-3 -4L-10 -10M-9 4L-17 3M-9 12L-16 16M-3 18L-6 25M6 18L8 25", "none", stroke="#7a6440", sw=1.2) + circle(32, 7, 1.5, INK) + path("M48 21L52 20", "none", stroke=INK, sw=1.2)
    k.add(g(ram, 20, 118, .98))
    puma = path("M-14 -12L-18 -24L-8 -18C-4 -20 4 -20 8 -18L18 -24L14 -12C18 0 14 12 8 20H-8C-14 12 -18 0 -14 -12Z", "#c99a6a", stroke="#3a2a20", sw=.9) + path("M-6 8C-4 4 4 4 6 8C8 14 4 18 0 18C-4 18 -8 14 -6 8Z", "#f6ead8") + path("M-3 5H3L0 9ZM0 9V13", "#3a2a20", stroke="#3a2a20", sw=.8) + "".join(circle(x, -4, 2.2, "#e8d06a", stroke=INK, sw=.8) + circle(x, -4, .9, INK) for x in (-7, 7)) + path("M-11 -8L-4 -7M11 -8L4 -7", "none", stroke="#3a2a20", sw=1.2)
    k.add(g(puma, 224, 32, .95), fit("ky_causes.buck_head", 276, 66, h=66), fit("motifs.strutter", 276, 104, h=46), fit("shapes.trout", 192, 122, w=74, flip=True), g(path("M0 4C6 -4 14 -6 22 -2L34 -4L26 6C18 12 6 12 0 8Z", "#8a6a4a", stroke="#3a2a1c", sw=.7) + circle(0, 0, 5, "#a87a4a") + path("M-4 0L-13 2L-4 3Z", "#4a4a44"), 128, 116))
    k.add(path("M222 150C226 130 238 122 252 126C262 132 266 140 266 150Z", "#8a5a34", stroke="#3a2417", sw=.8), "".join(ellipse(228 + (i * 11) % 32, 134 + (i * 7) % 14, 3, 1.6, "#e8c896") for i in range(9)))


plate("Conserving Wildlife", "#6fa6c8", wildlife, dict(family=OLDSERIF, size=18, w=142, y=26, edge="#2a3a2a", ew=1.8), T("CONSERVING WILDLIFE", 13, 160, family=OLDSERIF, weight="800", edge="#1c241a", ew=2, y=136), yr=dict(c="#e8efe4"), num=dict(fill="#14201c", edge="#dfeaf2", x0=86, x1=244, y=42, h=56, s=6))


def vineyard(k):
    k.add(path("M0 26L8 24L16 40L30 62L40 84L64 98L80 106H0Z", "#c8502c"), path("M0 40L10 44L20 64L30 82L46 98L30 104H0Z", "#8a2f1c"), path("M300 84L276 90L250 94L230 104H300Z", "#c8602c"), path("M60 100L100 104L170 105L250 102V112H60Z", "#b8a8a4"))
    k.add(rect(0, 108, 300, 42, "#5f8f34"), "".join(path(f"M{150 + (x - 150) * .28:.0f} 108L{x - 7} 150H{x + 7}Z", "#c89a5a") for x in range(-120, 421, 36)), "".join(path(f"M{150 + (x - 150) * .28:.0f} 109L{x} 150", "none", stroke="#2f6a24", sw=2.6) for x in range(-102, 403, 36)))
    vine = "".join(circle(x, y, r, c) for x, y, r, c in ((4, 116, 12, "#3f7a2a"), (20, 124, 12, "#5a9a34"), (36, 132, 10, "#3f7a2a"), (6, 134, 14, "#2f6420"), (26, 142, 13, "#4f8a30"), (48, 142, 9, "#5a9a34"))) + "".join(circle(12 + a * 4 + b * 2, 124 + b * 4, 2.5, "#6a2a5c") for b in range(5) for a in range(5 - b))
    k.add(vine, g(vine, 300, 0, -1, 1), ellipse(150, 140, 68, 11, "#fff3e0", .85))


plate("Verde Valley Wine Trail", [(0, "#7fc8b0"), (.3, "#cfdcb8"), (.55, "#fbeed0"), (.72, "#f3e0cc"), (1, "#f3e0cc")], vineyard, dict(fill=INK, size=23, w=135, y=32, weight="300"), T("Take The Scenic Route", 11, 116, fill=INK, y=143, family=ITAL, weight="500"), num=dict(fill="#3a2418", x0=66, x1=268, y=40, h=56))


def route66(k):
    k.add(path("M130 150C150 128 170 118 160 98C150 82 104 62 98 40C98 22 120 10 146 4L156 6C126 16 118 30 130 46C160 70 260 84 294 150Z", "#7b7977"), path("M136 14L126 20M121 26L117 33M117 40L122 50M130 58L142 68M152 76L164 88M170 98L172 112", "none", stroke="#17150f", sw=3.4))
    d = "M-29 -34C-24 -30 -20 -31 -15 -35C-11 -32 -4 -32 0 -36C4 -32 11 -32 15 -35C20 -31 24 -30 29 -34L37 -22C32 -14 37 -4 37 6C37 24 16 28 0 37C-16 28 -37 24 -37 6C-37 -4 -32 -14 -37 -22Z"
    k.add(g(path(d, WHITE, stroke=INK, sw=5) + path(d, WHITE, stroke=WHITE, sw=1.4) + path(d, "none", stroke=INK, sw=1.2), 45, 70, .92), lab(45, 54, "HISTORIC", 8.6, INK, 38), path("M14 58H76", "none", stroke=INK, sw=1.4), lab(45, 70, "ROUTE", 11, INK, 38, weight="800"), lab(45, 92, "66", 25, INK, 34, weight="900", stroke=INK, sw=.6), g(lab(0, 0, "Est 1926", 14, WHITE, 54, "'Brush Script MT','Snell Roundhand',cursive"), 45, 121, rotate=-2))


plate("Route 66", "#050505", route66, dict(body="Arizona", family="'Brush Script MT','Snell Roundhand',cursive", size=38, w=160, y=32, x=151), T("Get Your Kicks", 21, 162, family="'Brush Script MT','Snell Roundhand',cursive", y=140), yr=dict(c=WHITE), num=dict(edge="#050505", x0=96, ew=1.6), bolts=True)


def share_road(k):
    k.add(path("M0 26L30 20L60 28L96 22L110 34H0Z", "#e0702c"), path("M196 28L210 6L224 4L232 12L238 6L250 14L262 8L276 18L300 14V34H196Z", "#1fa0cc"), rect(0, 28, 300, 122, "#f8e41c"), path("M0 28H300V36L120 32L0 40Z", "#e88a2c"), path("M0 150V132C30 130 34 118 20 104C4 88 10 62 40 48C70 36 110 34 150 34C100 40 64 50 52 66C44 80 54 100 86 124L120 150Z", "#a9b0b6"), path("M4 150C48 136 28 108 20 92C16 74 40 52 90 40", "none", stroke=WHITE, sw=1.6))
    b = "#1f86c8"
    rider = path("M-6 -30C-6 -38 6 -38 6 -30C6 -26 4 -24 2 -23L8 -20L14 -4L10 -2L6 -10L6 6L10 24L6 26L0 10L-6 26L-10 24L-6 6L-6 -10L-10 -2L-14 -4L-8 -20L-2 -23C-4 -24 -6 -26 -6 -30Z", b)
    k.add(g(rider + path("M0 8V34", "none", stroke=b, sw=3), 32, 20, .5), g(rider + path("M0 8V34", "none", stroke=b, sw=3), 14, 40, .56), g(rider, 84, 21, .4), g(rider + path("M0 2V42M-3 30V42M3 30V42", "none", stroke=b, sw=3) + path("M-16 2C-10 6 10 6 16 2", "none", stroke="#d8c81c", sw=2), 27, 106, 1.3), saguaro(68, 28, 14, "#f8c41c"))
    side = circle(-20, 24, 17, "none", stroke=b, sw=2.6) + circle(26, 24, 17, "none", stroke=b, sw=2.6) + path("M-20 24L-6 4L14 4L2 24ZM14 4L26 24M-6 4L-8 -2M14 4L12 -4H20", "none", stroke=b, sw=2.4) + path("M-8 -2C-10 -16 0 -26 12 -30L18 -26L22 -12L18 -10L12 -20L2 -10L8 2L4 18L0 18L2 4Z", b, stroke=b, sw=3, join="round") + circle(18, -36, 7, b)
    k.add(g(side, 282, 116, -1.05, 1.05))


plate("Share the Road", "#f8e41c", share_road, dict(fill="#2b1c10", size=16, w=112, y=25, family=EXT, weight="800"), T("SHARE THE ROAD", 13, 152, fill="#2b2a1c", y=134, weight="800"), yr=dict(c=WHITE), num=dict(fill="#2b2a1c", x0=76, x1=246, y=48, h=56))
