"""Utah's plates, drawn against the Division of Motor Vehicles' plate pages
(dmv.utah.gov/plates/license-plates, Dec 2026); references are in
reference-images/utah/. The state redrew nearly all of its special group plates
in 2026 to one pattern, so most of this file is that pattern: a block UTAH, an
emblem at the left, five thin tall digits and a letter, and a band along the
foot that rises into a small mountain with a beehive in a hexagon. This module
has the frame, the state's own plates and the scenic ones; ut_groups.py has the
schools, causes, service and organization plates."""

import math

import dies
from greatlakes import INK, WHITE
from kit import OLDSERIF, SANS, circle, drawn, ellipse, g, line, path, rect, star
from lettering import lab

GRO = "'Work Sans','Franklin Gothic Medium','Helvetica Neue',Arial,sans-serif"
CON = "'DIN Condensed','Arial Narrow','Helvetica Neue',Arial,sans-serif"
SLB = "'Rockwell','Roboto Slab',Georgia,serif"


def ut(design):
    return drawn("Utah", design)


def utah(x, y, c, s=1.0):
    """The block UTAH of the 2026 plates, 88 wide and 24 tall, from its top left."""
    return g(path("M0 0L10 .6V5.6H8.4V17.4H13.6V5.9H12V.9L22 1.2V6H20V22.4L2 24V5.2H0Z"
                  "M23.6 1.3H44.6V8.8H40.2V6.6H37.2V16.6H39.6V21.6H28.6V16.6H31V6.6H28V8.8H23.6Z"
                  "M48 1.3H59L64 16.6H65.6V21.6H56.4V16.6H57.6L57 14.4H51.4L50.8 16.6H52V21.6H42.8V16.6H44.6L49.6 6H48ZM52.7 10.4H55.8L54.4 5.2Z"
                  "M66 1.2L76 .9V5.7H74.6V9.4H79.6V5.5H78V.7L88 0V5H86.4V18.8H88V24L78 23V18.2H79.6V14.2H74.6V17.8H76V22.8L66 22V17H67.6V6H66Z", c), x, y, s)


def hexa(x, y, c, s=1.0):
    """A beehive of five courses over a star, in a hexagon outline."""
    b = path("M0 -11L9.6 -5.5V5.5L0 11L-9.6 5.5V-5.5Z", "none", stroke=c, sw=1.1)
    b += "".join(rect(-w, yy, 2 * w, 1.5, c, .7) for w, yy in ((2, -7), (3.7, -4.9), (4.9, -2.8), (5.7, -.7), (6.2, 1.4))) + rect(-6.2, 3.5, 4.6, 1.5, c, .4) + rect(1.6, 3.5, 4.6, 1.5, c, .4) + star(0, 7.4, 1.5, c)
    return g(b, x, y, s)


def holes(k, solid=False):
    k.over("".join(circle(x, y, 3.3, WHITE, stroke="#d4d6da" if not solid else "none", sw=.7) for x in (59, 241) for y in (12.4, 137.4)))


def serial(slug):
    return "".join(str((sum(map(ord, slug)) * 7919 >> i * 3) % 10) for i in range(5)) + dies.letters(slug, 1)


def number(k, fill, x0=84, x1=274, y=41, h=65, s=5.3, chars=None, edge=None, ew=.8):
    k.over(dies.fit(chars or serial(k.slug), x0, x1, y, h, s, fill, .74, edge=edge, edge_w=ew))


def band(k, c, label, ink=WHITE, size=11, w=None, family=GRO, weight="700", style=None, x=150, hexc=None):
    k.over(path("M0 124.5H243L246 122.6L249 123.4L254 119.6L258 121L262 117.4L265 118.6L272 113.6L278 117L281 116L288 121.4L292 120.4L296 123.6H300V140H0Z", c), hexa(273, 128, hexc or ink, .98))
    k.over(lab(x, 136.2, label, size, ink, w, family, weight, style=style))


def low(k, label, ink=WHITE, size=11, w=None, family=GRO, weight="700", style=None, x=150, y=136.2, ls=None, hexc=None):
    k.over(lab(x, y, label, size, ink, w, family, weight, style=style, ls=ls), hexa(273, 128, hexc or ink, .98))


def plate(design, ink, foot, art, w=None, hd=None, bar=None, face=WHITE, solid=False, on=WHITE, size=11, num=None, **kw):
    """One plate in the pattern. `ink` colours the serial, `hd` the UTAH and
    `bar` the band; a `solid` plate has a coloured face and no band."""
    @ut(design)
    def fn(k):
        k.face = k.lin(face) if isinstance(face, list) else face
        a = art(k) if callable(art) else art
        if isinstance(a, str):
            k.add(a)
        k.add(utah(106, 8.6, hd or ink))
        number(k, ink, **(num or {}))
        if solid:
            low(k, foot, on, size, w, **kw)
        else:
            band(k, bar or hd or ink, foot, on, size, w, **kw)
        holes(k, solid)
    return fn


# ------------------------------------------------------------------ the state's own plates

@ut("In God We Trust standard")
def in_god(k):
    import insignia as ins
    k.face = "#eeeff2"
    b, r = "#1c2a5c", "#c8202f"
    k.add(g(ins.wave(0, 0, 66, 46, amp=.09, phase=.3), 15, 30), g(lab(0, 0, "Utah", 39, r, 72, "'Brush Script MT','Snell Roundhand','Apple Chancery',cursive", "700", stroke=r, sw=.6), 143, 39, rotate=-3))
    k.add(lab(21, 99, "In", 12, b, 11, OLDSERIF), lab(49, 101, "GOD", 18, b, 42, OLDSERIF), lab(78, 99, "We", 11, b, 16, OLDSERIF), lab(49, 117, "TRUST", 17, b, 58, OLDSERIF), lab(152, 142, "UNITED WE STAND", 13, r, 145, SLB, "700"))
    k.over(dies.fit("402BV", 97, 285, 55, 67, 8.4, b, .7, edge="#c4c8d4", edge_w=.6))
    k.over("".join(circle(x, y, 3.4, "#fbfbfc", stroke="#c0c4cc", sw=.7) for x in (63, 241) for y in (15, 136)))


@ut("Skier standard")
def skier(k):
    k.face = "#e9e6ec"
    k.add(rect(0, 44, 300, 106, k.lin([(0, "#d4cee0"), (.5, "#f4f2f6"), (1, "#dcd8e4")])), path("M0 62L22 50L46 58L70 46L98 56L124 48L160 60L196 48L230 58L262 48L300 60V74L260 66L232 76L200 64L166 78L128 64L96 74L66 60L30 74L0 70Z", "#bdb3cc"), path("M70 46L62 58L74 64L84 56ZM196 48L188 60L204 66L214 57ZM22 50L16 60L30 66Z", "#9c90b4", opacity=.6))
    k.add(rect(0, 0, 300, 45, k.lin([(0, "#c85a24"), (.7, "#a8421c"), (1, "#8f3a1c")])), "".join(path(f"M{8 + i * 24} 12h6v6h-4v4M{16 + i * 24} 30l5 -5l5 5M{4 + i * 24} 36h5", "none", stroke="#e08a4a", sw=1, opacity=.55) for i in range(12)))
    s = "#8d80a6"
    k.add(g(circle(0, -34, 6, s) + path("M-6 -28C-16 -22 -20 -10 -14 0L-20 12L-30 26L-22 30L-8 14L4 4L12 18L2 34L10 38L24 18L14 -2L10 -14L22 -20L34 -14L36 -20L22 -28L6 -27Z", s) + path("M-46 36C-30 28 -10 34 20 44M-30 44C-8 38 20 44 44 54", "none", stroke="#6f6290", sw=3, cap="round") + path("M34 -16L20 24M-14 -8L-34 14", "none", stroke="#6f6290", sw=1.4), 150, 86, .92), "".join(circle(120 + (i * 17) % 60, 118 + (i * 7) % 16, 1.4 + i % 3, WHITE, opacity=.9) for i in range(24)))
    k.add(utah(98, 9, WHITE, 1.18), lab(150, 42.6, "LIFE ELEVATED", 6, "#f4e4d8", 78, SANS, "700"), lab(150, 139.6, "GREATEST SNOW ON EARTH", 8.6, "#3a2c5c", 158, SANS, "700"))
    b = "#231c5c"
    k.over(dies.fit("B72", 20, 125, 53, 67, 9, b, .68, edge="#f4f2f8", edge_w=.8) + dies.fit("4KD", 172, 278, 53, 67, 9, b, .68, edge="#f4f2f8", edge_w=.8))
    k.over("".join(circle(x, y, 3.4, "#fbfbfc", stroke="#c0c4cc", sw=.7) for x in (61, 237) for y in (12, 137)))


@ut("America 250")
def america(k):
    k.face = "#050810"
    c = k.id("f")
    k.defs.append(f'<clipPath id="{c}"><path d="M0 0H102C92 14 98 34 90 56C82 84 70 104 60 124L54 150H0Z"/></clipPath>')
    k.add(rect(0, 0, 300, 150, k.rad([(0, "#1c2c4c"), (1, "#04060c")], .3, .4, .5)))
    k.add(f'<g clip-path="url(#{c})">' + rect(0, 0, 110, 150, k.lin([(0, "#0f1f4c"), (.4, "#1f3a7c"), (.7, "#0c1838")], 0, 0, 1, 0)) + path("M0 86C20 76 44 88 66 78L98 70V94C70 102 40 94 0 112Z", "#e4dcd4") + path("M0 108C30 94 60 106 98 90V116C60 122 30 118 0 134Z", "#a81c28") + path("M0 130C30 116 60 124 96 110V136C60 136 30 134 0 146Z", "#e8e0d8") + path("M0 144C30 132 60 138 96 130V152H0Z", "#a81c28") + path("M74 0C64 30 74 60 60 90S44 130 40 150H60C70 110 100 60 104 0Z", "#04060c", opacity=.45) + path("M20 0C26 30 12 60 20 90", "none", stroke="#8fa8d8", sw=5, opacity=.25) + "</g>")
    k.add("".join(star(round(42 + 32 * math.cos(math.radians(a)), 1), round(33 + 27 * math.sin(math.radians(a)), 1), 5, "#eef0f4", .42, rot=a) for a in range(-90, 270, 28)), lab(41, 39, "1776", 18, "#f4f4f6", 34, OLDSERIF, "500"))
    k.add(utah(107, 11, WHITE))
    k.over(dies.fit("USA250", 97, 288, 49, 64, 6.4, WHITE, .72), lab(150, 136, "AMERICA 250", 12.6, WHITE, 95, OLDSERIF, "500"), hexa(273, 130, WHITE, .9))
    holes(k, True)


@ut("Historic Utah")
def historic(k):
    k.face = "#060607"
    k.add(dies.fit("UTAH", 103, 199, 15, 23, 3, WHITE, .66))
    number(k, WHITE, 58, 242, 52, 64, 5.4)
    holes(k, True)


@ut("White and Black Classic")
def classic(k):
    k.face = WHITE
    k.add(utah(106, 8.6, INK))
    number(k, INK, 58, 243, 52, 64, 5.4)
    holes(k)


# ------------------------------------------------------------------ scenes

def reeds(x0, x1, y, h, cs, n=16):
    return "".join(path(f"M{x0 + (x1 - x0) * i / n:.1f} {y}Q{x0 + (x1 - x0) * i / n + (i % 5 - 2) * 2:.1f} {y - h * .6:.1f} {x0 + (x1 - x0) * i / n + (i * 7 % 9 - 4) * 2.4:.1f} {y - h * (.6 + (i * 5 % 7) / 15):.1f}", "none", stroke=cs[i % len(cs)], sw=1.5, cap="round") for i in range(n + 1))


def salt_lake(k):
    k.add("".join(ellipse((i * 67) % 300, 8 + (i * 13) % 30, 46, 4, c, .6) for i, c in enumerate(["#c8506a", "#f08a5a", "#7a3f7c", "#f8a86a"] * 6)), circle(232, 40, 12, "#fbd88a"), circle(232, 40, 22, "#f8b86a", .4),
          path("M0 32L18 22L34 30L56 14L70 26L88 20L108 34L130 38L160 42L300 44V54H0Z", "#3a3058"), path("M150 46L190 40L236 45L300 40V54H150Z", "#7a4668"), rect(0, 50, 300, 62, k.lin([(0, "#e8825a"), (.4, "#b85f70"), (1, "#5a4a78")])), "".join(ellipse((i * 53) % 300, 56 + (i * 11) % 50, 26, 1.1, c, .6) for i, c in enumerate(["#f8c08a", "#4a3a6c", "#f0a07a"] * 10)),
          path("M300 78C270 84 260 92 230 98C190 104 160 112 120 120L60 132L0 128V150H300Z", "#c88a4a"), path("M300 90C270 96 250 106 210 112C240 112 270 104 300 102ZM200 118C160 122 130 130 100 134C150 134 200 128 240 122Z", "#8a5a30"))
    k.add("".join(ellipse(x, y, r, r * .7, c) for x, y, r, c in ((200, 132, 16, "#5a5a34"), (222, 138, 18, "#7a6a34"), (180, 142, 16, "#6a4a2c"), (246, 144, 16, "#4a4a2c"), (290, 126, 18, "#6a6a38"), (280, 142, 18, "#8a5a34"), (150, 146, 14, "#7a6a34"), (120, 146, 14, "#5a4a2c"), (60, 146, 16, "#4a3a34"), (90, 148, 14, "#6a5a34"))), reeds(0, 34, 150, 40, ("#c8a05a", "#8a6a3a", "#5a4a2c"), 14), reeds(276, 300, 150, 60, ("#c8a05a", "#8a5a34"), 8))
    k.add("".join(g(path("M0 0C3 -4 9 -4 11 0L8 2H3ZM11 -1L15 -2M5 2V7M8 2V7", "#5a3a3a", stroke="#5a3a3a", sw=.8), x, y, .8) for x, y in ((28, 112), (40, 108), (52, 114), (62, 108), (44, 116))))
    k.add(g(path("M6 4C-4 -10 -18 -26 -24 -44C-14 -40 -8 -34 -4 -28C-6 -38 -6 -46 -4 -50C6 -40 10 -26 12 -10Z", "#17151f") + path("M0 -4C-4 -16 -8 -24 -14 -32C-4 -28 6 -16 10 -6Z", WHITE) + path("M-30 22C-22 10 -8 4 4 2C14 0 20 -2 22 -10C20 -20 24 -28 32 -28C38 -28 42 -24 42 -20C38 -20 34 -18 34 -12C34 0 28 10 18 16C6 22 -12 22 -30 22Z", WHITE, stroke="#c8c4d0", sw=.7) + path("M41 -23L66 -14C56 -10 46 -12 38 -18Z", "#f8b84a", stroke="#c8782c", sw=.6) + circle(35, -23, 1.3, INK) + path("M-30 22L-40 26L-28 27Z", "#f08a3a") + path("M10 -10C16 -24 18 -34 26 -42C28 -30 24 -14 18 -4Z", "#17151f"), 37, 76, .84))


plate("Great Salt Lake", WHITE, "GREAT SALT LAKE", salt_lake, 119, face=[(0, "#6a3f70"), (.2, "#d85f5a"), (.34, "#f8a86a"), (1, "#5a4a78")], solid=True, size=12, x=157, num=dict(edge="#7a3f4c"))


def bryce(k):
    k.add(path("M0 14L30 6L60 12L100 4L140 10L180 8L220 16V36H0Z", "#2f6f9c"), path("M30 6L40 14L56 11ZM100 4L112 13L136 10Z", "#e8f2f8"), path("M0 26L40 20L90 26L140 22L200 28V44H0Z", "#1f4f6c"))
    k.add("".join(path(f"M{x} {y + h}V{y + 5}L{x + w * .2:.0f} {y}H{x + w * .75:.0f}L{x + w} {y + 6}V{y + h}Z", c) for x, y, w, h, c in ((34, 38, 12, 40, "#e8782c"), (46, 32, 14, 46, "#c85024"), (60, 40, 10, 38, "#f0983c"), (70, 34, 16, 50, "#d8602c"), (86, 42, 12, 40, "#f0a04a"), (98, 36, 14, 50, "#b84420"), (112, 44, 12, 40, "#e8803a"), (124, 38, 16, 50, "#d06030"), (140, 48, 14, 40, "#f0a050"), (154, 42, 16, 46, "#c04a20"))))
    k.add(path("M0 60C20 54 40 66 70 72C110 80 140 84 180 80L200 150H0Z", "#f0a848"), path("M0 84C30 78 60 92 90 98C120 104 150 106 190 100V150H0Z", "#d87a34"), path("M0 106C16 98 40 104 50 116C54 126 30 132 10 134L0 136ZM0 150C40 140 74 130 60 118C90 126 90 142 70 150Z", "#f4dcc0"), path("M168 150C172 110 190 80 200 60L196 40L212 30L206 12L230 2L300 -2V150Z", "#b03c1c"), path("M212 30L236 36L230 60L252 70L240 100L262 120L250 150H210C196 120 206 90 200 60Z", "#d85a28"), path("M252 -2L262 30L250 50L272 74L264 104L290 150H300V-2Z", "#8a2c1a"), path("M200 60L214 66L208 96L220 118L214 150H196C190 116 192 84 200 60Z", "#e8803a"))
    k.add("".join(line(204 + i * 9, 12 + (i * 17) % 40, 202 + i * 9 + (i % 3) * 3, 60 + (i * 23) % 70, "#7a2416", 1.2, .6) for i in range(11)), reeds(222, 300, 150, 34, ("#5a7a3a", "#8a9a4a", "#3a5a34", "#c8a84a"), 26))
    k.add(g(circle(-12, 16, 10, "none", stroke=INK, sw=2) + circle(13, 16, 10, "none", stroke=INK, sw=2) + path("M-12 16L-4 4L8 4L0 16ZM8 4L13 16", "none", stroke="#2f2a2a", sw=1.8) + path("M-8 2C-10 -10 -2 -18 8 -18L12 -12L14 -4L10 -3L6 -9L0 -4L4 6L0 14L-4 13L-2 6Z", "#1f8ab8", stroke="#14506c", sw=.6) + path("M-6 2L4 6L0 15L-4 14L-2 8Z", INK) + circle(10, -23, 5, "#17455c"), 43, 116, .95))


plate("Share the Road", WHITE, "SHARE THE ROAD", bryce, 143, face="#8fc4dc", solid=True, size=13, num=dict(edge="#7a2c16"))


def dusk_peaks(k, sky, far, near):
    k.add("".join(ellipse((i * 71) % 300, 10 + (i * 19) % 60, 54, 8, c, .45) for i, c in enumerate(sky * 5)), path("M60 96L92 74L112 84L140 58L158 72L176 62L200 78L226 56L250 74L276 60L300 72V120H60Z", far), path("M140 58L134 70L144 74L150 66ZM226 56L218 70L230 76L238 66ZM176 62L170 72L180 76ZM276 60L270 70L282 74Z", "#c8d0dc", opacity=.7), path("M0 104C60 92 130 104 200 98S280 100 300 96V126H0Z", near))


def elk(k):
    dusk_peaks(k, ["#8a94a8", "#4a5468", "#b8a08a", "#5a6478"], "#5a6478", "#3a3c34")
    k.add(rect(0, 108, 300, 42, "#6a5a34"), reeds(0, 130, 126, 18, ("#a88a4a", "#7a6434", "#c8a85a"), 40))
    b, d = "#9a6a3c", "#3a2418"
    k.add(g(path("M-26 -6C-14 -14 6 -12 16 -14C22 -18 24 -26 28 -32L42 -30L50 -24L48 -20L40 -19C38 -10 34 -2 28 4C26 14 26 26 25 44H20L18 18L12 10H-10C-14 14 -14 20 -15 26L-13 44H-18L-22 24C-28 16 -30 2 -26 -6Z", b, stroke=d, sw=.8) + path("M12 -13C18 -18 24 -26 28 -32L38 -30L38 -18C36 -8 32 0 26 6C18 2 12 -4 12 -13Z", d, opacity=.85) + path("M-26 -6C-30 -2 -30 6 -27 10C-22 6 -20 -2 -20 -8Z", "#d8b88a") + path("M30 -33L22 -36L31 -30Z", b) + circle(41, -26, 1, INK) + path("M32 -32C26 -44 14 -48 -4 -50C-10 -52 -14 -56 -14 -62M16 -47L14 -60M4 -50L-2 -62M26 -42L30 -56M36 -32C36 -46 46 -52 52 -66M42 -48L38 -62M47 -56L56 -58M38 -40L46 -42", "none", stroke="#c8a878", sw=2.6, cap="round"), 34, 84, .82))


def kestrel(k):
    k.add(rect(0, 0, 300, 150, k.lin([(0, "#8a7a78"), (.4, "#b8947a"), (.7, "#c89a6a"), (1, "#6a5a40")])), "".join(ellipse((i * 71) % 300, 60 + (i * 19) % 40, 60, 8, c, .3) for i, c in enumerate(["#e8b88a", "#8a6a5a"] * 6)), path("M80 92C140 80 220 90 300 84V126H80Z", "#7a5a44"))
    d = "#2a201c"
    k.add(path("M24 150L38 116L30 110L44 104L58 98L62 106L52 118L46 150Z", "#5a4030", stroke=d, sw=.8), g(path("M-8 -40C-2 -48 14 -48 18 -38L20 -28C24 -14 20 6 8 24L2 34C-8 36 -14 30 -16 20C-20 2 -16 -24 -8 -40Z", "#e8b480", stroke=d, sw=1) + path("M-8 -28C-22 -14 -32 14 -40 42L-28 46C-14 34 0 14 4 -10C2 -22 -2 -28 -8 -28Z", "#7f8ea4", stroke=d, sw=1) + path("M-8 -28C-18 -18 -24 -4 -28 8C-14 8 -2 0 4 -10C2 -22 -2 -28 -8 -28Z", "#c8683a") + path("M-34 22L-24 28M-37 32L-28 38M-28 12L-16 18", "none", stroke=d, sw=2.4) + "".join(circle(x, y, 1.4, d) for x, y in ((-12, -16), (-18, -4), (-6, -8), (-10, 2), (10, -14), (14, -6), (8, 0), (12, 8), (4, 14), (0, 24), (6, -22))) + path("M-10 -36C-8 -48 14 -50 18 -38L16 -34C8 -38 -2 -38 -10 -36Z", "#8494ac", stroke=d, sw=.8) + path("M0 -43C4 -46 10 -46 13 -43L10 -41H3Z", "#c8683a") + path("M-6 -37C0 -40 10 -40 17 -36L16 -28L2 -26Z", "#f4eee4") + path("M10 -38L8 -28M0 -37L-2 -27", "none", stroke=d, sw=2.2) + circle(10, -38, 2, INK) + path("M17 -38L24 -33L18 -31Z", "#4a4a52", stroke="#e8c83a", sw=.6) + path("M2 33L-2 40M6 32L6 40", "none", stroke="#e8b83a", sw=2.4), 46, 70, .92))


def camo(k):
    c = ("#3a3a24", "#5a5638", "#1f2016", "#6a6444", "#2c3020")
    k.add("".join(path(f"M{(i * 47) % 320 - 20} {(i * 31) % 150 - 6}l{22 + i % 17} {-10 + i % 7}l{18 + i % 11} {8 + i % 5}l{-8 + i % 9} {10 + i % 6}l{-20 - i % 8} {4 + i % 5}Z", c[i % 5]) for i in range(64)), "".join(line((i * 37) % 300, (i * 23) % 124, (i * 37) % 300 + 20, (i * 23) % 124 - 12 + i % 9, "#8a8258", .8, .5) for i in range(30)))
    w = WHITE
    k.add(g(path("M-10 0C-14 -6 -12 -12 -6 -13L0 -15L6 -13C12 -12 14 -6 10 0L7 8L6 26L3 36H-3L-6 26L-7 8Z", w) + ellipse(-6.4, -2, 3, 3.6, "#2c2c1c", rotate=24) + ellipse(6.4, -2, 3, 3.6, "#2c2c1c", rotate=-24) + path("M0 14L3 24L0 30L-3 24Z", "#2c2c1c") + "".join(path(d, "none", stroke=w, sw=4, cap="round", join="round") for d in ("M-5 -13C-8 -20 -24 -18 -30 -32C-34 -44 -30 -54 -24 -60M-24 -22C-24 -34 -18 -42 -12 -48M-30 -32C-38 -36 -40 -46 -40 -52M-19 -36C-18 -44 -20 -50 -20 -56", "M5 -13C8 -20 24 -18 30 -32C34 -44 30 -54 24 -60M24 -22C24 -34 18 -42 12 -48M30 -32C38 -36 40 -46 40 -52M19 -36C18 -44 20 -50 20 -56")), 43, 80, .82))


def leaping(k):
    k.add("".join(ellipse((i * 61) % 300, 8 + (i * 29) % 90, 24, 16, c, .55) for i, c in enumerate(["#4a5a20", "#8a8a2c", "#1f2a1c", "#b8a84a", "#2c3a24"] * 7)), rect(0, 104, 300, 46, "#26302c"), "".join(ellipse((i * 47) % 300, 106 + (i * 7) % 18, 26, 1.6, "#8fa49c", .5) for i in range(16)))
    k.add(path("M0 126C6 108 16 112 22 104C28 112 36 100 44 108C54 102 62 110 70 106C78 112 92 116 100 126Z", "#dbe6ea", opacity=.9), "".join(circle(round(14 + (i * 41) % 190, 1), round(40 + (i * 23) % 70, 1), .8 + i % 3 * .5, WHITE, opacity=.85) for i in range(40)))
    k.add(g(path("M-22 48C-34 30 -30 2 -10 -18C0 -28 14 -32 28 -34L34 -40L36 -32L42 -34C40 -26 34 -20 26 -14C22 4 14 22 2 34C2 40 6 44 14 46L4 52L-4 62C-10 54 -16 50 -22 48Z", "#8a8a4a", stroke="#26261a", sw=1) + path("M26 -16C14 -10 2 2 -4 18C-8 30 -6 38 2 34C14 22 22 4 26 -14Z", "#e8d8c4") + path("M20 -22C6 -14 -10 4 -14 34", "none", stroke="#d8607a", sw=5, opacity=.85) + path("M36 -32C32 -30 28 -28 24 -28", "none", stroke="#26261a", sw=1.2) + circle(24, -30, 2, "#f8d84a", stroke=INK, sw=.9) + "".join(circle(x, y, 1.1, "#26261a") for x, y in ((8, -24), (0, -20), (-8, -14), (-14, -6), (-18, 4), (-22, 14), (-22, 26), (-4, -12), (-12, 2), (12, -28))) + path("M4 6L16 12L8 16ZM-20 0L-32 -4L-26 8Z", "#a86a4a", stroke="#26261a", sw=.7), 42, 72, .82))


def wild(design, art, face, bar_ink="#17171a"):
    plate(design, WHITE, "I SUPPORT WILDLIFE", art, 128, bar=WHITE, face=face, on=bar_ink, size=10.6, num=dict(edge="#2a2620"))


wild("Division of Wildlife Resources", elk, [(0, "#4a5468"), (.5, "#8a8a90"), (1, "#5a5a44")])
wild("Wildlife - Kestrel", kestrel, "#a88a74")
wild("Wildlife - Mule Deer", camo, "#33341f")
wild("Wildlife - Trout", leaping, "#36421f")


def camp(k):
    k.add("".join(ellipse((i * 67) % 300, 6 + (i * 11) % 36, 50, 5, c, .65) for i, c in enumerate(["#f8a03a", "#b83a2c", "#f8c85a", "#7a2c30"] * 5)), circle(24, 38, 9, "#fff0b0"), circle(24, 38, 20, "#f8c85a", .4), path("M0 50L24 44L60 48L100 30L128 38L160 28L200 40L240 34L300 48V80H0Z", "#4a3040"), path("M100 30L92 42L110 46L122 38ZM160 28L152 40L174 44Z", "#a8606a", opacity=.7), path("M0 66C60 56 160 70 300 60V150H0Z", "#1c1a18"))
    k.add("".join(path(f"M{x} {y}L{x - h * .2:.0f} {y + h}H{x + h * .2:.0f}Z", "#120f10") for x, y, h in ((12, 40, 44), (24, 48, 34), (98, 52, 28), (36, 56, 24), (270, 42, 44), (284, 50, 36), (258, 54, 28), (296, 40, 44))), "".join(line((i * 29) % 300, 100 + (i * 13) % 48, (i * 29) % 300 + 5, 95 + (i * 13) % 48, "#3a3a22", 1, .8) for i in range(60)), circle(212, 88, 5, "#f8802c", .9), circle(212, 88, 11, "#f8802c", .3))
    k.add(ellipse(43, 112, 46, 8, "#f8a02c", .28), path("M7 110C14 86 30 72 44 72C62 74 74 92 80 108L62 114H20Z", k.lin([(0, "#e88a1c"), (.6, "#fbd05a"), (1, "#f8b02c")])), path("M44 72C40 86 38 100 38 114M44 72C54 84 60 98 62 114M44 72C28 82 18 96 14 112", "none", stroke="#8a4a14", sw=1.2), path("M44 74C40 88 38 100 38 113H58C56 98 52 84 44 74Z", "#fbe48a", opacity=.7))


plate("Everyone Outdoors", WHITE, "EVERYONE OUTDOORS", camp, 140, face=[(0, "#c8482c"), (.3, "#f8a83a"), (1, "#1c1a18")], solid=True, size=11.6, num=dict(edge="#2a1814"))


def zion(k):
    n = "#1f2458"
    k.add(rect(13, 34, 61, 81, "#2f3a8c"), rect(13, 34, 61, 14, "#6a6ac0"), path("M13 58L20 46L30 48L36 42L50 40L62 44L74 42V74H13Z", "#e8662c"), path("M20 46L24 62L16 66ZM36 42L38 58L46 64L50 40ZM62 44L60 60L70 64L74 50Z", "#f8a04a"), path("M30 48L32 64M56 42L54 62M68 44L66 58", "none", stroke="#8a2c4a", sw=2), path("M13 72C24 62 34 68 44 74S62 78 74 66V115H13Z", n), "".join(path(f"M{x} {y}L{x - 4} {y + 18}H{x + 4}Z", "#141842") for x, y in ((52, 66), (60, 60), (68, 56), (72, 62), (46, 72))), rect(13, 90, 61, 25, n))
    k.add(circle(27, 100, 10, WHITE), lab(27, 105, "Z", 14, n, 9, OLDSERIF, "700", style="italic"), "".join(lab(41, y, t, 4.8, WHITE, w, SANS, "700", anchor="start") for t, y, w in (("ZION", 95, 12), ("NATL PARK", 100.4, 27), ("FOREVER", 105.8, 22), ("PROJECT", 111.2, 21))))


plate("Zion National Park", "#1f2458", "ZION FOREVER", zion, 109, size=12)
