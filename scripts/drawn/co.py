"""Colorado's plates, drawn against the images on dmv.colorado.gov (standard,
group, military, alumni and special-use pages, Dec 2026); references are in
reference-images/colorado/. Nearly all share one frame: a coloured sky, the
snowy range, a serial split round a centre emblem, a caption, thin rules and a
coloured band. This module holds the frame and the plates the state itself
designs; co_groups.py and co_military.py hold the rest."""

import math

import dies
from greatlakes import INK, WHITE, spread
from insignia import wheelchair
from kit import circle, drawn, ellipse, g, path, rect
from lettering import lab

ROUND = "'Avenir Next Rounded','Arial Rounded MT Bold','Nunito','Varela Round','Helvetica Neue',Arial,sans-serif"
MONO = "'DIN Alternate','DIN Condensed','Arial Narrow','Helvetica Neue',Arial,sans-serif"
GREEN = "#0d3f2c"

# skies: gradients read from the photographs, lighter along the top edge
SKY = {
    "blue": [(0, "#3f8fd0"), (.35, "#1d58b0"), (1, "#1f3fa0")],
    "royal": [(0, "#5f7fc4"), (.3, "#1f3fa4"), (1, "#1a2890")],
    "navy": [(0, "#24386e"), (1, "#1c2a66")],
    "purple": [(0, "#5a3f8c"), (.4, "#3b1f72"), (1, "#36176a")],
    "violet": [(0, "#6a4aa0"), (.4, "#40289a"), (1, "#36208a")],
}
RIDGE = [(0, 50), (10, 45), (22, 42), (34, 45), (48, 42), (60, 40), (72, 33), (82, 27), (88, 26), (98, 30), (108, 36), (120, 38), (132, 43), (146, 40), (158, 39), (170, 41), (182, 35), (190, 29), (200, 25), (208, 25), (218, 31), (230, 38), (242, 42), (254, 38), (262, 32), (270, 31), (280, 37), (290, 43), (300, 47)]


def height(x):
    for (a, p), (b, q) in zip(RIDGE, RIDGE[1:]):
        if a <= x <= b:
            return p + (q - p) * (x - a) / (b - a)
    return 45


def snow(ground=WHITE, shade="#6f747b", op=.75, foot=150):
    """The range: a white ridge with slanting rock strokes under it."""
    o = path("M0 150V" + "L".join(f"{x if i else ''}{' ' if i else ''}{y}" for i, (x, y) in enumerate(RIDGE)) + f"V{foot}H0Z", ground)
    d = ""
    for i in range(150):
        x = 3 + (i * 61.8) % 294
        t = ((i * .6180339) % 1) ** 1.5                      # thickest just under the ridge
        y = height(x) + 3 + t * 40
        lean = 1 if math.sin(x / 15) > 0 else -1
        n = 6 + 8 * ((i * .37) % 1) * (1 - t * .5)
        w = 1.6 + 2.6 * ((i * .71) % 1) * (1 - t * .6)
        d += f"M{x:.1f} {y:.1f}l{lean * n * .5:.1f} {n:.1f}l{lean * w:.1f} {-n * .35:.1f}l{-lean * n * .2:.1f} {-n * .3:.1f}Z"
    return o + path(d, shade, opacity=op)


def title(k, fill="#e4e7ea", edge="#3a4048", y=25, w=139, size=22, sw=1.5, family=ROUND, body="COLORADO"):
    k.over(lab(150, y, body, size, fill, w, family, "700", stroke=edge, sw=sw))


def digits(k, style, x0=20, x1=284, y=43, h=66, s=8.6, fill="#111114", gap=(112, 188)):
    """The split serial: `style` spells each half, 0 for a number and X for a letter."""
    a, b = style.split()
    n = iter(k.number(6))
    a, b = ("".join(next(n) if c == "0" else abc[i] for i, c in enumerate(part)) for part, abc in ((a, dies.letters(k.slug, 3)), (b, dies.letters(k.slug + "/2", 3))))
    spread(k, a, x0, gap[0], y, h, s, fill, .84)
    spread(k, b, gap[1], x1, y, h, s, fill, .84)


def caption(k, body, y=122, size=11.4, fill=INK, w=None, family=MONO, weight="700"):
    if body:
        k.over(lab(150, y, body, size, fill, w or min(228, len(body) * size * .59), family, weight))


def frame(k, sky, art="", words="", rules=("#d8402c", "#2a4a9c"), band=None, style="000 XXX", ground=WHITE, hd=("#e4e7ea", "#3a4048"), sky_art="", shade="#6f747b", cap=None, foot=133, ink="#111114", over=None):
    stops = SKY.get(sky) if isinstance(sky, str) else sky
    k.face = ground
    top = k.lin(stops) if stops else sky
    k.add(rect(0, 0, 300, 54, top), sky_art, snow(ground, shade))
    if band:
        k.add(rect(0, foot, 300, 151 - foot, SKY[band][-1][1] if band in SKY else band))
    for i, c in enumerate(rules):
        k.add(rect(0, foot - 4.6 + i * 2.3, 300, 1.3, c))
    k.add(art(k) if callable(art) else art)
    title(k, *hd)
    digits(k, style, fill=ink)
    caption(k, words, **(cap or {}))
    if over:
        over(k)


def plate(design, sky, art="", words="", **kw):
    @drawn("Colorado", design)
    def paint(k):
        frame(k, sky, art, words, **kw)
    return paint


# ------------------------------------------------------------------ emblems shared by the three modules

def oval(x, y, rx, ry, fill, **kw):
    """An ellipse that can carry an outline."""
    return path(f"M{x - rx} {y}A{rx} {ry} 0 1 1 {x + rx} {y}A{rx} {ry} 0 1 1 {x - rx} {y}Z", fill, **kw)


def big_c(cx, cy, r, red="#c8202e", gold="#f5c518", w=None):
    """The state flag's red C round its gold disc."""
    w = w or r * .5
    a = math.radians(38)
    x, y = (r - w / 2) * math.cos(a), (r - w / 2) * math.sin(a)
    return circle(cx, cy, r * .5, gold) + path(f"M{cx + x:.1f} {cy - y:.1f}A{r - w / 2:.1f} {r - w / 2:.1f} 0 1 0 {cx + x:.1f} {cy + y:.1f}", "none", stroke=red, sw=round(w, 1))


def model_t():
    """An open touring car of the 1920s, side on; 62 wide and 38 tall from the top left."""
    return (path("M10 8L44 5L46 9L12 13Z", "#23305c") + path("M13 12L15 21M43 9L41 20M27 11V20", "none", stroke=INK, sw=1) + path("M6 20H38L42 16L58 17V26L52 29H8L4 26Z", "#a9a7a0", stroke=INK, sw=1) +
            path("M2 28C4 22 14 22 18 28M44 28C46 21 58 21 61 28L54 28M18 28H44", "none", stroke=INK, sw=2.6) + "".join(circle(x, 30, 6.4, "none", stroke=INK, sw=2) + circle(x, 30, 1.6, INK) for x in (10, 52)) + circle(58, 20, 2.6, "#e8c65a", stroke=INK, sw=.7))


def state_shield():
    """The peaks, stripes and mining tools of the state's arms, 34 wide and 40 tall, centred."""
    return (path("M-17 -18H17V6C17 14 8 18 0 21C-8 18 -17 14 -17 6Z", "#f2c21c", stroke="#23305c", sw=1.4) + rect(-16.4, -17.4, 32.8, 14, "#c8202e") + path("M-16 -4L-10 -15L-5 -7L0 -16L6 -7L11 -14L16 -4Z", WHITE, stroke="#2f5f9c", sw=1) +
            path("M-8 -14L-5 -12M4 -15L8 -12", "none", stroke=WHITE, sw=1.6) + path("M-8 14L7 1M8 14L-7 1", "none", stroke=INK, sw=2.4) + path("M4 -2L11 5M-4 -2L-11 5", "none", stroke=INK, sw=2.8))


# ------------------------------------------------------------------ the state's own designs

plate("Collector passenger", [(0, "#7fc4ec"), (.3, "#1f70d0"), (1, "#1d3fb0")], g(model_t(), 122, 62, .92), "COLLECTOR  VEHICLE", rules=("#e2b84a", "#e2b84a"), band="#1f3fa4")
plate("Colorado 150th Anniversary", "navy", g(state_shield(), 150, 76, 1.12) + lab(150, 108, "1876   2026", 4.6, INK, 28), "THE CENTENNIAL STATE", rules=("#c8202e", "#ffffff"), band="navy", style="XXX X00", hd=(WHITE, "#1c2a66"), sky_art=big_c(42, 34, 27), cap=dict(fill="#5a4f4a", size=10.6, w=158))
plate("Electric Vehicle", "blue", lambda k: circle(150, 76, 25, "none", stroke="#7ab82c", sw=5) + circle(178, 66, 5, "#e9ecef") + path("M154 52L136 80H148L143 102L166 71H153L160 52Z", "#f6e01c", stroke="#5a7a1c", sw=1.6, join="round"), "ELECTRIC VEHICLE", rules=("#8ac43c", "#e6d83a"), band="#1f5fae", style="XXX X00",
      sky_art=circle(150, 34, 27, "#f0e63a", opacity=.55) + circle(150, 36, 18, "#f6ee3c", opacity=.9))


@drawn("Colorado", "Colorado 150th Under 13")
def under13(k):
    k.face = k.lin([(0, "#2f7f8c"), (.22, "#8fb8a8"), (.34, "#e8d49a"), (.42, "#c9794a"), (1, "#3a4a30")])
    k.add(path("M0 52C40 44 90 40 130 44C170 38 230 42 300 50V74H0Z", "#c4562c"), path("M20 56C70 46 110 48 140 54L150 62L60 66ZM190 52C230 48 270 52 300 58V68L200 62Z", "#e07a42"), path("M0 66C60 62 120 70 170 66C220 62 260 64 300 70V150H0Z", "#6a7a48"))
    k.add(path("M0 84C50 78 96 82 128 92L104 150H0ZM300 78C250 76 216 84 186 92C206 110 214 130 212 150H300Z", "#3c4f30"), path("M112 150C108 134 150 124 172 114C188 106 178 98 156 94C132 90 122 86 130 78L144 78C142 84 160 86 184 92C212 100 204 114 182 124C164 132 162 142 166 150Z", "#e2642c"))
    k.add("".join(path(f"M{x} {b}L{x - w} {b}L{x} {b - h}L{x + w} {b}Z", "#1f3a2c") for x, b, w, h in ((10, 118, 9, 70), (24, 124, 8, 52), (2, 130, 9, 62), (288, 116, 7, 34))))
    k.add("".join(ellipse(x, y, r, r * .6, c, opacity=.8) for x, y, r, c in ((60, 128, 10, "#2a3c22"), (86, 138, 12, "#56683a"), (246, 126, 12, "#2a3c22"), (276, 138, 14, "#56683a"), (232, 104, 8, "#7a8a4c"), (40, 104, 9, "#7a8a4c"))))
    title(k, WHITE, "#3a6a6c", 25, 134, 20, .8)
    digits(k, "XXX X00", 32, 270, 42, 68, 8.6, WHITE, (118, 176))
    k.over(rect(140, 73, 12, 7, WHITE), lab(152, 136, "Sesquicentennial 1876-2026", 8, "#e9dfc4", 118, "Georgia,serif", "400"))


def embossed(k, serial, letters=None):
    """The standard green sheet: a dark green sky over the range, COLORADO at the foot."""
    k.face = "#cfd6d8"
    k.add(rect(0, 0, 300, 54, GREEN), snow("#e6eaec"), rect(3, 3, 294, 144, "none", rx=9, stroke=GREEN, sw=3))
    title(k, GREEN, GREEN, 139, 148, 20, .8)
    serial(k)


@drawn("Colorado", "Person with Disability")
def disability(k):
    embossed(k, lambda k: digits(k, "000 XXX", 14, 288, 42, 66, 8.6, GREEN, (106, 194)))
    k.over(wheelchair(122, 44, 1.94, GREEN))


@drawn("Colorado", "Amateur Call Letter")
def amateur(k):
    embossed(k, lambda k: spread(k, "K0PFX", 62, 276, 42, 66, 8.6, GREEN, .8))
    k.over("".join(lab(26, y, c, 18, GREEN, 10, MONO, "900") for c, y in (("S", 58), ("C", 82), ("L", 106))))


@drawn("Colorado", "Designer passenger")
def designer(k):
    k.face = k.lin([(0, "#4fa0b8"), (.1, "#a9d3c4"), (.3, "#3f9a70"), (.45, "#8fd0ac"), (1, "#b6dcc0")])
    k.add(path("M0 24L20 18L34 21L52 13L70 19L92 12L112 18L130 14L150 19L172 12L196 18L216 13L238 19L256 14L276 19L300 15V32H0Z", "#4a4f9c"), path("M52 13L46 18L56 17L60 20L70 19ZM92 12L86 17L98 16L104 19L112 18ZM172 12L166 17L178 16L186 19L196 18ZM216 13L210 18L222 17L230 19L238 19Z", "#e4e6f4"))
    k.add(path("M0 28C60 24 120 32 180 27C230 24 270 30 300 26V46H0Z", "#1f6a4c"), path("M0 36C70 32 130 42 200 36C240 33 270 38 300 36V56H0Z", "#2f8a60", opacity=.8), big_c(39, 27, 11))
    k.over(lab(150, 139, "COLORADO", 21, "#7fc0c8", 142, ROUND, "900", stroke="#1f3f9c", sw=2.2))
    digits(k, "000 XXX", 18, 284, 42, 64, 8.4, "#131416", (122, 178))
    k.over(rect(145, 72, 10, 8, "#131416"))


def retired(design, face, green=False):
    @drawn("Colorado", design)
    def paint(k):
        k.face = face
        if green:
            k.add(rect(5, 5, 290, 140, "none", rx=8, stroke=WHITE, sw=2), path("M7 46L20 40L30 44L44 34L54 38L66 30L84 34L96 24L108 32L124 38L142 36L156 40L170 36L186 30L200 22L214 28L230 38L246 42L262 34L278 32L293 46V9C293 7 292 7 290 7H10C8 7 7 8 7 10Z", WHITE))
            k.over(lab(150, 138, "COLORADO", 20, WHITE, 142, ROUND, "900"))
        else:
            k.over(lab(150, 27, "COLORADO", 20, WHITE, 144, ROUND, "700"))
        digits(k, "XXX X00", 34, 268, 44, 70, 9, WHITE, (126, 172))
        k.over(rect(143, 77, 12, 6, WHITE))


retired("Black retired-style", "#050506")
retired("Blue retired-style", "#1f2466")
retired("Red retired-style", "#d01f28")
retired("Green and White Mountains historical", "#0c7a5a", True)
