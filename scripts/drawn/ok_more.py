"""Oklahoma special interest plates, last third of the catalog's list (O to U)."""

import math
import random

import badges
import insignia as ins
import motifs as mo_
from kit import OLDSERIF, SANS, SERIF, SLAB, circle, ellipse, g, line, path, rect, star
from lettering import lab
from ok import HUMAN, INK, frame, head, num, ok, panel, split, stack, stickers, tag, word
from ok_general import BRUSHY, FUT, NARROW, WHITE
from tn_college import span

WIDE = "'Arial Black','Helvetica Neue',Arial,sans-serif"


def _glow_word(k, fill, halo, sw=1.4, **kw):
    x0, x1, y = kw.get("x0", 77), kw.get("x1", 223), kw.get("y", 14)
    k.over(word(x0, y, x1 - x0, fill, halo, sw))


@ok("Oklahoma Aviation")
def aviation(k):
    sky = k.lin([(0, "#f7a81c"), (.35, "#f7b92c"), (.62, "#f2962c"), (.76, "#d8703a"), (.8, "#5a3a6a"), (1, "#4a3a6e")])
    r = random.Random(3)
    cl = "".join(path(f"M{x:.0f} {y:.0f}C{x + 26:.0f} {y - 5:.0f} {x + 60:.0f} {y + 4:.0f} {x + 96:.0f} {y - 2:.0f}C{x + 60:.0f} {y + 9:.0f} {x + 26:.0f} {y + 3:.0f} {x:.0f} {y:.0f}Z", r.choice(("#f7d04a", "#e8802c", "#f7c43a", "#ee8f3a")), .6) for x, y in [(r.uniform(-30, 260), r.uniform(14, 108)) for _ in range(46)])
    city = path("M0 118H20V113H34V118H60V115H78V118H120V112H128V118H190V114H204V118H240V112H252V118H300V126H0Z", "#4a2f5a")
    run = path("M0 124H300V150H0Z", "#4a3f74") + path("M96 124H204L262 150H38Z", "#2f2a4a") + path("M96 124L38 150M204 124L262 150", "none", stroke="#f0e6d2", sw=1.6) + path("M60 124L0 138M240 124L300 138", "none", stroke="#c9bfe0", sw=1.2, opacity=.7) + "".join(circle(x, y, 1.5, "#f7e05a") + circle(x, y, 3.2, "#f7e05a", ) .replace("<circle", '<circle opacity=".3"') for i in range(8) for x, y in ((12 + i * 11, 121 - (i % 2)), (212 + i * 11, 121 - (i % 2))))
    frame(k, INK, sky, cl, city, run, sticker=INK, hole="#d9a45a", edge="#e8b85a", x0=-900, x1=-800)
    _glow_word(k, INK, "#f7dc8a", 1.1)
    # an airliner climbing out at the left, a high-wing light plane at the right
    dk = "#5a4a5e"
    jet = path("M0 0C4 -4 12 -2 18 2L60 24C66 27 72 30 74 33C70 35 62 33 56 30L16 11C8 8 2 5 0 0Z", "#f0ece8", stroke=dk, sw=.9, join="round") + path("M56 28L64 14L68 15L66 30Z", "#d8703a", stroke=dk, sw=.8, join="round") + path("M26 16L6 26L11 28L42 24ZM36 12L50 -6L54 -5L48 18Z", "#d9d2d0", stroke=dk, sw=.8, join="round") + path("M10 3L52 24", "none", stroke="#6a8ab8", sw=1.1) + path("M20 20L25 24L30 22L26 18Z", "#b8b0b4", stroke=dk, sw=.6)
    k.add(g(jet, 26, 50, .95, .95))
    pl = path("M0 4L70 -10L72 -7L4 9Z", "#e9e6e2", stroke=dk, sw=.9, join="round") + path("M22 6C28 0 40 -2 46 2L66 4C70 5 70 8 66 9L44 14C34 18 24 16 21 11Z", "#f4f1ec", stroke=dk, sw=.9, join="round") + path("M62 5L70 -4L74 -3L70 8Z", "#c8503a", stroke=dk, sw=.7) + path("M28 4L40 1L43 5L30 8Z", "#7a9ac0", stroke=dk, sw=.6) + path("M22 6L22 18M18 12H26", "none", stroke=dk, sw=1) + circle(29, 20, 3, dk) + circle(41, 20, 3, dk) + path("M29 16V19M41 14V19M12 6L30 14M56 -3L42 12", "none", stroke=dk, sw=.9)
    k.add(g(pl, 226, 66, .86))
    num(k, 51, 250, 6, 51, 62)
    for s in (1, -1):
        k.over(g(path("M0 0L-15 -6L-13 -3.4L-19 -4.6L-15 -1L-19 -1.4L-13 2L-15 2.6L-8 5L-6 6.6H0Z", WHITE, stroke="#2f2a4a", sw=.5, join="round"), 150 - s * 60, 129, s, 1))
    k.over(lab(150, 135.4, "AVIATION", 15, WHITE, 114, "Optima,Candara,'Palatino Linotype',serif", "700", stroke="#2f2a4a", sw=1.4))


@ok("Oklahoma Blood Institute")
def blood(k):
    b = "#1f9ade"
    frame(k)
    s = path("M8 0H34V10H14C11 10 11 14 14 14H10V26C4 24 0 20 0 14V8C0 3 3 0 8 0Z", INK) + path("M26 40H0V30H20C23 30 23 26 20 26H24V14C30 16 34 20 34 26V32C34 37 31 40 26 40Z", INK) + path("M17 29C10 24 8 20 9 17C10 14 15 14 17 18C19 14 24 14 25 17C26 20 24 24 17 29Z", "#e8248c")
    k.add(g(s, 25, 39, 1.02, .98))
    for i, (t, w) in enumerate((("Oklahoma", 66), ("Blood", 38), ("Institute", 56))):
        k.over(lab(43, 92 + i * 13.6, t, 12, INK, w, SANS, "800"))
    num(k, 85, 284, 6, 48, 62)
    tag(k, "FEEL GOOD. GIVE BLOOD.", b, 137.4, 11, 72, 227, WIDE, "900")


@ok("Oklahoma City Bombing Victims and Survivors")
def bombing(k):
    p = "#8a2a86"
    bg = k.lin([(0, "#2f94cc"), (.3, "#8cc4e2"), (.5, "#eef4f2"), (.75, "#d8ecd8"), (1, "#b9dcc0")])
    fence = "".join(path(f"M{x} 6L{x + 40} 46M{x + 40} 6L{x} 46", "none", stroke="#d9eaf4", sw=.9, opacity=.8) for x in range(-40, 300, 8))
    frame(k, INK, bg, fence, hole="#8ab4c8", edge="#a4c8cc")
    k.over(path("M178 32.6C171 27 170 23 173 21.4C175.4 20 177.4 21.4 178 23.6C178.6 21.4 180.6 20 183 21.4C186 23 185 27 178 32.6Z", p))
    tan, dk = "#d9ac72", "#6a4422"
    r = random.Random(2)

    def bloom(x, y, s, c, e):
        return "".join(circle(round(x + s * .62 * math.cos(a), 1), round(y + s * .62 * math.sin(a), 1), round(s * .52, 1), c, stroke=e, sw=.6) for a in [i * 1.047 for i in range(6)]) + circle(x, y, round(s * .34, 1), "#f7dc6a", stroke=e, sw=.4)
    leaves = "".join(path(f"M{x} {y}q{r.uniform(-8, 8):.0f} -{r.uniform(3, 9):.0f} {r.uniform(-14, 14):.0f} -{r.uniform(2, 9):.0f}q{r.uniform(-4, 4):.0f} 7 -{r.uniform(0, 4):.0f} 8Z", "#3a8a4a", stroke="#1f5a2c", sw=.5) for x, y in [(r.uniform(66, 134), r.uniform(84, 118)) for _ in range(26)])
    bear = ellipse(100, 92, 17, 19, tan, ) + ellipse(100, 95, 11, 13, "#ecd0a0") + circle(84, 55, 5.4, tan, stroke=dk, sw=.9) + circle(109, 54, 5.4, tan, stroke=dk, sw=.9) + circle(84, 55, 2.8, "#ecd0a0") + circle(109, 54, 2.8, "#ecd0a0")
    bear += path("M81 66C80 56 88 52 96 52C105 52 113 56 112 66C112 76 104 81 96 81C88 81 81 76 81 66Z", tan, stroke=dk, sw=1) + ellipse(96, 71.6, 7, 5.6, "#ecd0a0", ) + ellipse(96, 68.6, 2.5, 1.9, "#2a1810") + path("M96 70.4V73.4M92.6 74.4C94 75.8 98 75.8 99.4 74.4", "none", stroke="#2a1810", sw=.9, cap="round") + circle(89.4, 63.6, 1.6, "#2a1810") + circle(102.6, 63.6, 1.6, "#2a1810")
    bear += path("M86 84C78 84 72 90 73 96C78 100 86 96 90 90ZM114 84C122 84 128 90 127 96C122 100 114 96 110 90Z", tan, stroke=dk, sw=.9, join="round") + path("M97 82L86 78L86 88ZM97 82L108 78L108 88Z", p, stroke="#5a1a58", sw=.7, join="round") + circle(97, 82.6, 2.6, p, stroke="#5a1a58", sw=.6) + path("M95 85L91 98M99 85L102 97", "none", stroke=p, sw=2.4)
    fl = "".join(bloom(*b) for b in ((66, 82, 7, "#c8303a", "#7a141c"), (76, 90, 6, "#c8303a", "#7a141c"), (69, 95, 5.4, "#d8505a", "#7a141c"), (74, 108, 7, "#f2c83a", "#a87a14"), (94, 110, 7.6, "#3a6ab8", "#1f3a70"), (104, 104, 5.6, "#4a80c8", "#1f3a70"),
                                     (118, 112, 6, "#fbf6f4", "#8a8a90"), (130, 84, 6, "#f2b0c8", "#a85a7a"), (136, 94, 5.6, "#f2b0c8", "#a85a7a"), (128, 100, 5.6, "#f7ccd9", "#a85a7a"), (70, 66, 5.4, "#fbf6f4", "#8a8a90"), (126, 72, 4.6, "#f7ccd9", "#a85a7a")))
    k.add(leaves, bear, fl)
    k.over(lab(33, 73, "V", 36, p, 29, SLAB, "900"), lab(33, 112, "S", 36, p, 27, SLAB, "900"))
    num(k, 151, 281, 4, 52, 62)
    tag(k, "April 19, 1995", p, 137, 15, 98, 209, "Verdana,'Helvetica Neue',Arial,sans-serif", "500")


@ok("Oklahoma History")
def history(k):
    o = "#e89c1f"
    sky = path("M0 72H8V76H16V72L20 68V76H34V84H46V92H60V86H64V92H74V84L76 78L80 76L86 80L84 88H88V104H100V108H118V104L122 100L126 104V108H146V110H190V96L194 86L198 96V104H214V96H217V84L220 78L223 84V96H232V104H246V96L252 90L258 94V80C264 72 280 72 284 82V90L300 92V150H0Z", o)
    sky += path("M72 82C74 74 86 72 90 80M80 80V92", "none", stroke=o, sw=2) + "".join(path(f"M{x} {y}h14v-5c0 -5 -12 -5 -12 0ZM{x + 15} {y - 1}h7v-3h-5Z", o) + circle(x + 3, y + 1, 2, o) + circle(x + 11, y + 1, 2, o) for x, y in ((104, 108), (134, 109)))
    frame(k, INK, WHITE, sky, sticker=WHITE, sink=WHITE, edge="#c9b48a")
    split(k, (14, 114), (188, 290), 53, 62)
    b = circle(272, 243, 172, o) + path("M195 90C120 130 90 220 104 300C116 350 150 385 188 394C168 350 158 320 166 296C176 262 210 230 232 200L236 150L252 130C240 110 220 96 195 90Z", "#2fb4dc", stroke=INK, sw=5, join="round")
    b += path("M140 166C160 150 200 146 232 148C250 150 258 172 252 196C226 192 200 186 178 176L144 180Z", WHITE, stroke=INK, sw=5, join="round") + path("M176 154L140 162C134 172 138 184 146 184C150 176 164 174 180 174Z", "#e8c83a", stroke=INK, sw=4, join="round") + circle(206, 164, 5, INK)
    b += path("M206 240C206 216 230 198 262 200C290 204 320 206 344 192C372 178 398 168 420 164C444 200 448 270 432 320C410 340 370 360 330 362L304 366C300 384 296 398 288 404C276 396 272 380 268 364C250 358 238 350 236 338C222 334 208 320 206 304C204 280 204 260 206 240Z", WHITE, stroke=INK, sw=5.5, join="round")
    b += path("M262 200C250 208 246 222 252 234C262 240 276 238 282 228M286 214C304 206 326 216 330 236C332 258 318 272 304 270M268 222C276 214 288 216 290 226M296 232C304 234 306 246 298 252M306 226C314 232 318 244 312 254", "none", stroke=INK, sw=5, cap="round") + path("M224 268C230 256 244 254 252 262C248 274 234 278 226 276Z", INK) + path("M210 304C214 298 224 300 228 308C226 314 216 314 212 312ZM232 336C242 330 252 332 258 338M264 352C276 344 290 344 304 352M320 300C330 312 332 330 326 344M346 290C352 306 352 326 344 344M244 290C250 300 250 312 244 320", INK, stroke=INK, sw=3, cap="round", opacity=1).replace('fill="#17161a"', 'fill="none"')
    b += circle(272, 243, 172, "none", stroke=INK, sw=6)
    b += path("M412 220C392 232 384 280 388 330C392 370 398 410 414 440C432 420 440 370 440 330C442 280 434 236 412 220Z", WHITE, stroke=INK, sw=5, join="round") + path("M388 344C392 384 400 418 414 440C430 420 438 380 440 344C426 352 402 352 388 344Z", INK) + path("M413 226V430M396 280L411 296M396 306L411 322M432 280L415 296", "none", stroke=INK, sw=3.4) + path("M406 184H424V222H406Z", "#e8c83a", stroke=INK, sw=4)
    k.add(g(b, 150 - 272 * .162, 83 - 243 * .162, .162))
    k.over(span(88, 213, 140, "Native History", 21, "#2a1c0c", OLDSERIF, "500", small=.84))


@ok("Oklahoma Association of Realtors")
def realtor(k):
    b, y = "#1f8fd6", "#f7e05a"
    bg = k.rad([(0, "#ffffff"), (.35, "#e4f4fc"), (1, "#a9dcf4")])
    rays = "".join(path(f"M62 78L{62 + 300 * math.cos(math.radians(a)):.0f} {78 + 300 * math.sin(math.radians(a)):.0f}L{62 + 300 * math.cos(math.radians(a + 5)):.0f} {78 + 300 * math.sin(math.radians(a + 5)):.0f}Z", WHITE, .5) for a in range(0, 360, 12))
    frame(k, b, bg, rays, sticker=INK, hole="#a4cce0", edge="#a9d0e4")
    s = rect(-28, -34, 56, 68, y, stroke="#2a5a8a", sw=1.2) + rect(-21, -28, 42, 41, b, stroke="#1f3f6a", sw=1) + path("M-14 9V-24H4C12 -24 15 -20 15 -14C15 -9 12 -6 8 -5L16 9H5L-2 -4H-5V9ZM-5 -17V-11H1C5 -11 5 -17 1 -17Z", WHITE, stroke="#1f3f6a", sw=.8, join="round") + lab(0, 27, "REALTOR", 11, "#1f4a7a", 46, HUMAN, "500")
    k.add(f'<g transform="translate(48.6 80) rotate(-13)">{s}</g>')
    num(k, 111, 282, 5, 52, 62, b)
    tag(k, "Oklahoma Association of REALTORS", b, 139, 9.6, 73, 224, OLDSERIF, "500")


@ok("Oklahoma License to Educate")
def educate(k):
    sky = k.lin([(0, "#4a4a86"), (.2, "#8a5a88"), (.36, "#d8604a"), (.5, "#e87a52"), (.6, "#f2b46a"), (.7, "#a9c4d8"), (.8, "#e8d49a"), (1, "#c49a5a")])
    r = random.Random(17)
    cl = "".join(path(f"M{x:.0f} {y:.0f}C{x + 30:.0f} {y - 9:.0f} {x + 70:.0f} {y + 2:.0f} {x + 120:.0f} {y - 9:.0f}C{x + 80:.0f} {y + 8:.0f} {x + 40:.0f} {y + 6:.0f} {x:.0f} {y:.0f}Z", c, .55) for x, y, c in [(r.uniform(-30, 240), yy, r.choice(cs)) for yy, cs in [(r.uniform(12, 40), ("#3f3f7a", "#a05a80", "#6a4a80")) for _ in range(16)] + [(r.uniform(42, 78), ("#c03a4a", "#f09a5a", "#b84a5a", "#f7bc7a")) for _ in range(24)] + [(r.uniform(80, 106), ("#f7d08a", "#6a9ac0", "#f0a86a")) for _ in range(16)]])
    gr = path("M0 114C80 106 190 112 300 106V150H0Z", "#c49a5a") + "".join(path(f"M{x:.0f} 145Q{x + r.uniform(-3, 3):.0f} 126 {x + r.uniform(-8, 8):.0f} {r.uniform(102, 126):.0f}", "none", stroke=r.choice(("#e8c47a", "#8a5a2c", "#d9ac5a", "#6a4424")), sw=.9) for x in [r.uniform(8, 292) for _ in range(230)])
    rd, dk, wh = "#a83a34", "#3a1a1a", "#f4ece4"
    s = path("M2 84L36 46L64 82V128H4Z", rd, stroke=dk, sw=1, join="round") + "".join(path(f"M4 {y}H64", "none", stroke="#7a2422", sw=.6) for y in range(86, 128, 4)) + path("M-4 86L35 42L68 84L62 86L35 54L4 90Z", "#6a6f80", stroke=dk, sw=1, join="round")
    s += rect(26, 34, 18, 18, "#c4bcc0", stroke=dk, sw=.9) + path("M22 35L35 18L48 35Z", "#6a6f80", stroke=dk, sw=1, join="round") + path("M35 18V8M31.6 12H38.4", "none", stroke=dk, sw=1.1) + path("M30 50V42C30 37 40 37 40 42V50Z", "#4a3a44", stroke=dk, sw=.6) + circle(35, 45, 2.6, "#d9ac4a")
    s += rect(28, 64, 13, 13, "#d9e0e4", stroke=wh, sw=1.3) + path("M34.5 64V77M28 70.5H41", "none", stroke=dk, sw=.7) + "".join(rect(x, 94, 9, 20, "#e8d8a0", stroke=wh, sw=1.6) + path(f"M{x + 4.5} 94V114M{x} 104H{x + 9}", "none", stroke=dk, sw=.7) for x in (11, 49)) + rect(27, 94, 15, 34, "#5a2a28", stroke=wh, sw=1.8) + path("M34.5 94V128", "none", stroke=wh, sw=1)
    s += path("M22 128H48L52 134H18Z", "#c4bcb4", stroke=dk, sw=.7) + "".join(path(f"M{x} 138Q{x + 1} 124 {x + (x % 5) - 2} {120 + x % 7}", "none", stroke="#d9ac5a", sw=1.1) for x in range(-2, 72, 4))
    frame(k, WHITE, sky, cl, gr, g(s, 9, 22, .86, .9), sticker=INK, hole="#b88a8a", edge="#c49a9a")
    num(k, 81, 280, 6, 51, 63, WHITE)
    k.over(lab(151, 138, "SUPPORT EDUCATION", 17, WHITE, 147, NARROW, "500", stroke="#5a3a2a", sw=1.6))


@ok("Oklahoma Safe Kids Coalition")
def safe_kids(k):
    r, b = "#dc2430", "#1f78b8"
    frame(k, r)
    split(k, (20, 115), (184, 280), 52, 61)
    k.over(lab(150, 60, "Oklahoma", 10, b, 45, OLDSERIF, "500", style="italic"), lab(150, 75, "SAFE", 18, b, 46, WIDE, "900"), lab(150, 90, "KIDS", 18, b, 46, WIDE, "900"), rect(127, 93, 46, 7, b),
           "".join(circle(132 + i * 9, 95.6, 1.3, WHITE) + path(f"M{129.6 + i * 9} 97.4H{134.4 + i * 9}M{132 + i * 9} 97V99.4", "none", stroke=WHITE, sw=1) for i in range(5)), lab(150, 110, "Coalition", 10, b, 46, OLDSERIF, "500", style="italic"))
    tag(k, "SAFE KIDS ARE NO ACCIDENT!", r, 137, 10.6, 72, 228, SANS, "500")


@ok("Oklahoma Statehood Centennial")
def centennial(k):
    r, b = "#dc2430", "#17387e"
    frame(k, INK)
    k.over(rect(76, 13, 150, 25, "#fcfcfd"))
    head(k, r)
    stickers(k, "#3a3a42")
    split(k, (14, 108), (191, 286), 50, 61, b)
    s = path("M-37 -20C-24 -12 -14 -8 -4 -4M-35 -14C-24 -8 -14 -5 -4 -2M-32 -8C-24 -4 -14 -2 -4 0", "none", stroke="#1f8a4a", sw=1.8) + path("M-30 -4C-22 0 -14 1 -4 2", "none", stroke=r, sw=1.8) + path("M37 -20C24 -12 14 -8 4 -4M35 -14C24 -8 14 -5 4 -2", "none", stroke=r, sw=1.8) + path("M33 -8C24 -4 14 -2 4 0", "none", stroke="#1f8a4a", sw=1.8)
    s += path("M-27 4H27C26 18 14 28 0 28C-14 28 -26 18 -27 4Z", INK) + star(-1, -8, 14, INK) + star(11, 0, 9, "#f0b52c", rot=12) + star(-10, 1, 6, r, rot=-10) + lab(0, 13, "’07", 12, WHITE, 18, FUT, "700") + ins.arc_text("OKLAHOMA", 24, 0, 8.6, INK, span=112, cy=-4, family=NARROW) + ins.arc_text("CENTENNIAL", 20.4, 180, 5.6, WHITE, span=128, inside=True, cy=3, family=SANS)
    k.add(g(s, 149.6, 80))
    k.over(lab(150, 116.6, "1907 – 2007", 8.6, r, 55, FUT, "600"))
    tag(k, "CELEBRATE OKLAHOMA!", b, 137.6, 18, 86, 215, NARROW, "800")


@ok("Oklahoma Tennis Foundation")
def tennis(k):
    b, y = "#1f7ec0", "#d9e23a"
    frame(k, WHITE, b, sticker=INK, hole="#5aa0d0", edge="#6aa8d4")
    s = circle(0, 0, 26, y) + path("M-21 -15C-10 -8 -10 14 -19 18M4 -25.6C8 -20 10 -14 24 -10", "none", stroke=WHITE, sw=1.8)
    s += path("M-26 5L-6 1", "none", stroke=WHITE, sw=3.4, cap="round") + path("M-26 5L-6 1", "none", stroke=b, sw=1.8, cap="round") + f'<g transform="rotate(-12)"><ellipse cx="10" cy="1" rx="15" ry="9.6" fill="#a9d4ec" stroke="{WHITE}" stroke-width="3"/><ellipse cx="10" cy="1" rx="15" ry="9.6" fill="none" stroke="{b}" stroke-width="1.6"/></g>' + path("M0 -4L20 -9M-1 1L24 -5M2 6L23 1M4 -7L9 9M10 -9L15 7M16 -10L20 4", "none", stroke=b, sw=.6)
    s += lab(9, 14, "FOUNDATION", 5, WHITE, 30, HUMAN, "700", stroke=b, sw=.8) + ins.arc_text("OKLAHOMA TENNIS", 29, 0, 6.6, WHITE, span=158, family=HUMAN)
    k.add(g(s, 44, 82))
    num(k, 80, 281, 6, 48, 62, WHITE)
    k.over(lab(94.6, 138, "L", 18.6, WHITE, 9, HUMAN, "500"), circle(106.6, 132, 7, y), path("M101 128C104 130 104 134 101 136M112.4 128C109.4 130 109.4 134 112.4 136", "none", stroke="#a8b01c", sw=1), lab(126.4, 138, "VE", 18.6, WHITE, 24, HUMAN, "500"), lab(176, 138, "TENNIS", 18.6, WHITE, 67, HUMAN, "500"))


def _waves(red="#d8404a", o=1):
    return "".join(path(f"M0 {y}C60 {y - 16} 110 {y + 14} 170 {y + 4}C220 {y - 8} 260 {y - 10} 300 {y + 4}V{y + 15}C260 {y + 1} 220 {y + 4} 170 {y + 16}C110 {y + 26} 60 {y - 4} 0 {y + 12}Z", red, o) for y in (-6, 18, 42, 66, 90, 114, 138))


@ok("Oklahoma Women's Veteran")
def woman_vet(k):
    n = "#3a3f4c"
    canton = path("M0 0H64C68 24 74 48 86 72C60 70 30 80 0 88Z", "#4a62a4") + "".join(star(x, y, 4.4, WHITE, rot=x) for x, y in ((14, 52), (28, 46), (42, 30), (22, 64), (50, 14), (12, 76), (36, 12), (34, 60), (54, 38), (66, 56), (18, 40)))
    frame(k, "#2f3f74", WHITE, _waves("#e0606a"), canton, sticker=INK, hole="#b9a0a8", edge="#c4b4bc", stroke=WHITE, sw=1)
    s = path("M34 112C32 96 34 82 38 70L36 52C36 44 42 38 50 36L52 32C46 30 44 24 46 18C48 12 60 10 66 16C70 20 70 28 66 32L64 36C74 38 80 44 80 54L78 72L74 80C78 92 78 104 76 118H36Z", n)
    s += path("M42 40L24 32L16 28L14 24L42 16L46 20L32 27L50 34Z", n) + path("M42 14C48 6 64 4 70 12L74 18C66 16 54 16 42 20Z", n) + path("M66 24C70 26 70 32 66 34", "none", stroke=n, sw=4)
    k.add(g(s, 7, 37, .88, .95))
    num(k, 86, 283, 6, 53, 61)
    k.over(lab(152, 137, "WOMAN VETERAN", 11.4, "#2f3f74", 138, FUT, "800", stroke=WHITE, sw=1.2))


@ok("Organ, Eye and Tissue Donor")
def donor(k):
    frame(k)
    s = path("M0 0H54V24C40 18 14 30 0 24Z", "#5ab4e0") + path("M0 25C14 31 40 19 54 25V52H0Z", "#8ac43a") + rect(0, 0, 54, 52, "none", stroke=INK, sw=2) + lab(27, 16, "DONATE", 13, INK, 47, HUMAN, "700") + lab(27, 47, "LIFE", 23, INK, 45, HUMAN, "700") + circle(20, 23, 4.4, "#5ab4e0", stroke=INK, sw=1.2) + path("M20 20V26M17 23H23", "none", stroke=INK, sw=1)
    k.add(g(s, 17.4, 54.6))
    num(k, 86, 285, 6, 52, 61)
    tag(k, "Be an Organ, Eye & Tissue Donor", INK, 135, 13, 79, 229, HUMAN, "700")


@ok("Original State Flag")
def first_flag(k):
    r, b = "#bf2028", "#1f4a8a"
    frame(k, WHITE, r, sticker=INK, hole="#d8767a", edge="#d8868a")
    split(k, (17, 114), (187, 284), 53, 61, WHITE)
    k.add(star(150, 84, 34, WHITE, stroke=b, sw=1.8))
    k.over(lab(150, 91, "46", 18, b, 20, HUMAN, "700"))
    tag(k, "LABOR OMNIA VINCIT", WHITE, 137.4, 12.4, 76, 221, HUMAN, "700")


@ok("Pancreatic Cancer Research")
def pancreatic(k):
    b = "#2f2f96"
    frame(k, b, WHITE, rect(0, 119.4, 300, 32, b), edge="#a9aacc")
    s = path("M1398 270L1396 340L1412 338L1414 272Z", "#2f8a4a") + path("M1310 150C1306 96 1340 50 1396 48C1450 48 1482 90 1480 146L1444 152C1446 116 1436 90 1396 88C1360 90 1346 116 1348 150C1352 180 1384 212 1420 236L1520 296L1494 390L1400 300C1350 250 1314 204 1310 150Z", b)
    s += path("M1480 146C1476 196 1440 246 1396 290L1286 406L1242 314L1360 218C1404 184 1438 142 1450 92L1470 96Z", b, stroke=WHITE, sw=4, join="round")
    s += f'<g transform="translate(1334 296) rotate(-43)">{lab(0, 17, "HOPE", 56, WHITE, 150, HUMAN, "700")}</g>'
    for x, y in ((1330, 66), (1276, 116), (1302, 196), (1428, 96), (1378, 148)):
        s += "".join(circle(round(x + 20 * math.cos(i * 1.257 - .5), 1), round(y + 20 * math.sin(i * 1.257 - .5), 1), 15, "#7ad0f4", stroke="#2f7ac0", sw=3) for i in range(5)) + circle(x, y, 8, "#f2e05a", stroke="#5a8a3a", sw=2)
    k.add(g(s, -233.3, 30, .202))
    num(k, 84, 279, 6, 47, 62, b)
    tag(k, "FORGET ME NOT", b, 118, 6.8, 117, 182, HUMAN, "700")
    tag(k, "PANCREATIC  CANCER", WHITE, 134, 13.6, 77, 223, HUMAN, "700")


@ok("Patriot")
def patriot(k):
    canton = path("M0 0H128C124 20 116 48 112 84C76 92 40 104 0 118Z", k.lin([(0, "#2f62a8"), (1, "#4a80c0")])) + "".join(star(x, y, 5.4, WHITE, rot=x * 3) for i, (x, y) in enumerate(((60, 20), (78, 30), (94, 44), (84, 60), (66, 44), (100, 22), (20, 62), (10, 94), (70, 78), (88, 76), (12, 40), (106, 62))))
    folds = path("M124 0C118 40 112 70 114 100C150 86 160 40 190 0Z", "#8a8f9a", .18) + path("M210 0C190 50 200 100 240 150H280C240 100 230 50 250 0Z", "#6a2a34", .16)
    frame(k, INK, WHITE, _waves("#e0242e"), canton, folds, sticker=INK, hole="#c4a4ac", edge="#c4b4bc")
    y, dk = "#f7e2b0", "#8a6a2a"
    rib = path("M20 130C36 110 60 86 68 66C74 50 66 38 48 38C30 38 18 48 20 64C24 88 50 116 72 138V122C56 104 40 84 36 66C34 54 40 50 48 50C56 50 58 56 54 66C48 84 32 104 18 118Z", y, stroke=dk, sw=.9, join="round") + path("M54 66C48 84 32 104 18 118L20 130C36 110 60 86 68 66C70 60 70 54 68 50L58 56C57 60 56 62 54 66Z", y, stroke=dk, sw=.8, join="round")
    i = k.id("arc")
    k.defs.append(f'<path id="{i}" d="M25 123C42 104 58 82 64 60"/>')
    k.add(rib, f'<text font-family="{BRUSHY}" font-size="10.4" font-weight="700" fill="#2a2010" text-anchor="middle"><textPath href="#{i}" startOffset="50%" textLength="68" lengthAdjust="spacingAndGlyphs">Support Our Troops</textPath></text>')
    num(k, 100, 274, 6, 50, 62)
    k.over(lab(152, 138, "PATRIOT", 17, "#1f62a0", 123, "'Bodoni 72',Rockwell,'Playbill',serif", "900", stroke=WHITE, sw=1.4))


@ok("Red Cross Volunteer")
def red_cross(k):
    r = "#c01f28"
    frame(k, r)
    split(k, (16, 116), (185, 284), 52, 62, r)
    k.add(path("M142 60H160V74.6H174V91.4H160V106H142V91.4H128V74.6H142Z", r))
    tag(k, "AMERICAN RED CROSS", INK, 138.6, 12.4, 72, 228, SANS, "500")


@ok("Red Dirt Jeeps")
def jeeps(k):
    t, r, dr = "#1f8fa4", "#d8222c", "#8a1c22"
    hill = path("M0 88C30 82 60 90 90 86C130 80 170 92 210 84C240 80 270 88 300 82V120H0Z", dr) + path("M0 100C60 94 110 102 160 98C210 94 260 100 300 96V122H0Z", r) + rect(0, 116, 300, 40, "#0f0f11")
    jp = path("M0 12L4 4H14L17 -4H30L34 4L46 6V14H42C42 8 32 8 32 14H16C16 8 6 8 6 14H0Z", dr) + circle(11, 15, 5, dr) + circle(37, 15, 5, dr) + circle(11, 15, 2, r) + circle(37, 15, 2, r) + path("M17 -4L14 4M30 -4L33 4", "none", stroke=dr, sw=1.4)
    frame(k, INK, t, hill, g(jp, 232, 68, 1.0), hole="#5a8a94", edge="#4a7a84", x0=-900, x1=-800)
    k.over(word(77, 14, 146, INK, r, 1.6))
    s = "".join(path("M0 0L-4 -9L-7 -8L-6 -12L-9 -13L-6 -16L-7 -20L0 -18L7 -20L6 -16L9 -13L6 -12L7 -8L4 -9Z", INK).replace("<path", f'<path transform="translate({x} {y}) rotate({a})"') for x, y, a in ((-20, -16, -48), (20, -16, 48), (21, 17, 132), (-21, 17, -132)))
    s += "".join(g(path("M0 0C-5 6 -5 16 0 24C5 16 5 6 0 0Z", WHITE, stroke=INK, sw=.9) + path("M-3.6 15.6C-3 19 -1.4 22 0 24C1.4 22 3 19 3.6 15.6Z", INK) + line(0, 2, 0, 18, INK, .7), x, y, rotate=a) for x, y, a in ((-17, 17, 16), (-8.6, 22, 8), (0, 24, 0), (8.6, 22, -8), (17, 17, -16), (-26, -2, 22), (26, -2, -22)))
    s += circle(0, 0, 26, WHITE, stroke=INK, sw=1.6) + circle(0, 0, 14.6, WHITE, stroke=INK, sw=1.2) + ins.arc_text("RED DIRT", 17, 0, 8.4, r, span=136, family=WIDE) + ins.arc_text("JEEPS", 17, 180, 8.4, r, span=86, inside=True, family=WIDE)
    s += path("M-9 4L-8 -1H-1L1 -7H8L10 -1V5H-9Z", "#3a3d44", stroke=INK, sw=.7, join="round") + path("M0 -1L2 -5.6H7L8.6 -1Z", "#d9e4ea") + circle(-5, 5.4, 3, INK) + circle(6, 5.4, 3, INK) + circle(-5, 5.4, 1.2, WHITE) + circle(6, 5.4, 1.2, WHITE)
    k.add(g(s, 46, 74, .9))
    num(k, 84, 285, 6, 45, 61)
    tag(k, "RED DIRT JEEPS", r, 131.6, 12, 92, 211, HUMAN, "700")


@ok("Rotarian")
def rotary(k):
    b, y = "#1f3f8c", "#e8a82c"
    frame(k, b)
    k.add(rect(18, 44, 61, 72, "#fdfdfd", stroke="#d9dce6", sw=.7), "".join(g(line(0, -23, 0, -30, "#d9d2b8", .8), 48.6, 71, rotate=a) for a in range(0, 360, 9)), g(mo_.gear_wheel(), 48.6, 71.4, .6), path("M18 102C34 96 60 106 79 99V114C60 121 34 111 18 117Z", b))
    k.over(lab(48.6, 113, "100 Years", 12, WHITE, 52, BRUSHY, "700"))
    for x, a, tx in ((15.6, -90, "A CENTURY OF SERVICE"), (82, 90, "A NEW CENTURY OF SUCCESS")):
        k.over(f'<g transform="translate({x} 80) rotate({a})">{lab(0, 1.4, tx, 4.2, b, 70, SANS, "700")}</g>')
    num(k, 87, 284, 6, 52, 61, b)
    k.over(lab(151, 139, "SERVICE ABOVE SELF", 15, INK, 267, WIDE, "900"))


@ok("Route 66 Centennial")
def r66_centennial(k):
    n, o = "#4ad4f7", "#f7805a"
    panel(k, "#0b0b0e", edge="#4a4a50", box=(11, 11, 281, 133))
    k.over("".join(circle(x, y, 3.4, WHITE, stroke="#8a8a90", sw=.5) for x in (63.6, 228) for y in (19, 125.4)))
    head(k, WHITE, 82, 209, 19)
    k.over(rect(14.6, 14.6, 28, 14, WHITE, 1), lab(28.6, 20.6, "MONTH", 5.2, "#9a9ca4", 18, weight="500"), lab(28.6, 26.4, "STICKER", 5.2, "#9a9ca4", 21, weight="500"), rect(249, 14.6, 28, 14, WHITE, 1), lab(263, 25, "2026", 9, "#8a8c94", 21, SANS, "700"))
    split(k, (19, 112), (179, 273), 44, 58, WHITE)
    d = "M118 45C123 42 128 47 133 45C138 42 142 43 147 40C152 43 156 42 161 45C166 47 171 42 176 45C172 54 177 62 177 74C177 88 169 94 159 96C154 97 150 99 147 102C144 99 140 97 135 96C125 94 117 88 117 74C117 62 122 54 118 45Z"
    k.add(path(d, "none", stroke=n, sw=7, opacity=.22, join="round"), path(d, "none", stroke=n, sw=2.4, join="round"), path(d, "none", stroke="#d9f7ff", sw=.8, join="round"), line(124, 61, 170, 61, n, 1.4))
    k.over(lab(147, 57.4, "ROUTE", 10.6, o, 41, SANS, "700", stroke="#5a1f14", sw=1.4), lab(147, 87.6, "66", 27, "#0b0b0e", 36, HUMAN, "700", stroke=n, sw=2.4))
    k.over(lab(36, 122, "1926", 8.6, WHITE, 23, FUT, "600"), lab(146, 122.6, "CENTENNIAL", 11.6, WHITE, 103, FUT, "800"), lab(254, 122, "2026", 8.6, WHITE, 25, FUT, "600"))


@ok("Shriners Hospital for Children")
def shriners(k):
    frame(k, INK, "#cfe4f6", hole="#a9bccc", edge="#a9c0d4")
    dk, w = INK, "#fbfbf9"
    s = path("M20 52L16 96L12 132H22L28 92L32 132H42L42 92L42 52Z", dk) + path("M14 24C10 30 8 40 10 52L20 58H42L44 40L48 52L42 62L46 66L54 54L48 32C46 26 42 23 36 22H22Z", w, stroke=dk, sw=1.3, join="round") + path("M22 56C28 60 36 60 42 56M28 26V52M20 34L24 46M38 32L36 48", "none", stroke="#8a8f98", sw=1)
    s += path("M24 14C23 22 26 25 30 25C35 25 37 21 36 14Z", "#c99a76", stroke=dk, sw=1) + path("M24 14L25 2H35L36.6 14Z", "#8a1c24", stroke=dk, sw=1, join="round") + path("M31 2C36 0 39 4 39 11", "none", stroke=dk, sw=1.4) + path("M27.6 7H33", "none", stroke="#f0c83a", sw=1.5)
    s += path("M4 30C2 22 6 16 13 16L18 22L20 34L10 44L2 60L-3 66L-5 58L0 44Z", "#5a6272", stroke=dk, sw=1.2, join="round") + path("M5 14C4 6 14 3 17 9C19 15 15 19 11 19C8 19 5 18 5 14Z", "#c99a76", stroke=dk, sw=1) + path("M4 12C3 3 16 1 18 9C13 8 8 9 4 12Z", dk) + path("M16 30L24 28L22 36L14 40Z", w, stroke=dk, sw=1)
    s += path("M48 62C44 60 42 66 45 68L50 134M46 70L41 120L38 132", "none", stroke=dk, sw=1.6) + path("M42 64H51", "none", stroke=dk, sw=2.4, cap="round") + path("M10 132H22L20 136H4ZM32 132H42L48 136H32Z", dk)
    k.add(g(s, 14, 30, .82, .79))
    num(k, 82, 184, 3, 51, 61)
    stack(k, 215, "PL", 52, 60, 14, INK, 3.2, .24)
    k.add(g(badges.scimitar(), 268, 78, .72))
    tag(k, "SHRINERS HELP CHILDREN", INK, 138.6, 18, 72, 230, NARROW, "500")


@ok("Sons of the American Revolution")
def sar(k):
    bg = k.lin([(0, "#6a74b4"), (.35, "#a49ac0"), (.6, "#8a86b0"), (.8, "#4a5a94"), (1, "#3a4474")])
    glow = ellipse(60, 52, 70, 34, "#f0d8c0", .55)
    ice = "".join(path(f"M{x} {y}l{w} -5l{w * .7:.0f} 4l-{w * .5:.0f} 6Z", "#c4cce4", .6) for x, y, w in ((150, 118, 20), (200, 124, 26), (250, 114, 22), (120, 136, 24), (180, 140, 30), (260, 136, 18)))
    dk = "#2a2230"
    boat = path("M0 118C40 126 110 124 150 104L166 100L152 124C110 142 40 144 0 138Z", "#4a3424", stroke=dk, sw=1) + path("M0 122C40 130 110 128 152 108", "none", stroke="#a87a4a", sw=1.6)

    def rower(x, y, c, hat, lean=0):
        return g(path("M-9 28C-10 12 -6 4 2 3C10 4 13 14 12 28Z", c, stroke=dk, sw=.9, join="round") + circle(3, -3, 4.8, "#d9a684", stroke=dk, sw=.7) + hat + path("M6 10L18 18L24 14", "none", stroke=c, sw=4.4, cap="round", join="round"), x, y, rotate=lean)
    tri = path("M-6 -5C-2 -11 8 -11 13 -5L4 -7.4Z", "#1f2030", stroke=dk, sw=.6)
    knit = path("M-3 -4C-2 -10 8 -10 9 -4Z", "#a83a3a", stroke=dk, sw=.6)
    crew = path("M12 142L128 86M36 146L104 74", "none", stroke="#6a4a2c", sw=1.7) + path("M128 86L140 22", "none", stroke="#4a3424", sw=1.8) + path("M140 20C132 26 126 40 122 52C132 56 146 52 156 60L150 30Z", "#c4b48a", stroke=dk, sw=.8, join="round") + path("M140 24L152 32M136 34L154 42M130 44L156 52", "none", stroke="#b8504a", sw=2.4)
    crew += rower(18, 84, "#8a4a34", knit, -6) + rower(44, 92, "#5a6a4a", tri, 4) + rower(120, 88, "#3f5a86", knit, 14) + rower(100, 98, "#7a6a4a", tri, 10) + rower(74, 98, "#9a7a3a", knit, 8)
    crew += path("M52 114L56 88C56 78 60 72 66 70L74 72C80 78 80 88 78 98L88 112L80 116L70 100L62 118Z", "#b89a5a", stroke=dk, sw=1, join="round") + path("M56 72C46 80 42 96 46 112C52 104 58 98 62 96L68 74Z", "#1f2f5a", stroke=dk, sw=.9, join="round") + path("M46 112C48 100 54 92 62 88L62 96C56 100 50 106 46 112Z", "#c8303a") + path("M66 72L78 76L74 92L64 90Z", "#e8dcb8", stroke=dk, sw=.7) + circle(70, 64, 5.6, "#d9a684", stroke=dk, sw=.8) + path("M60 62C62 54 74 52 82 60C76 59 68 59 60 62Z", "#1f2030", stroke=dk, sw=.7)
    frame(k, WHITE, bg, glow, ice, g(crew + boat, 6, -10, .98), sticker=INK, hole="#8a90c0", edge="#8a90b8")
    num(k, 151, 247, 3, 53, 60, WHITE)
    stack(k, 258, "SR", 55, 55, 17, WHITE, 4, .2)
    y = "#f2d24a"
    k.over(lab(149, 127, "SONS OF THE", 9.6, y, 73, OLDSERIF, "700", stroke="#2a2a50", sw=1), lab(151, 137, "AMERICAN REVOLUTION", 9.6, y, 143, OLDSERIF, "700", stroke="#2a2a50", sw=1))


@ok("Square and Round Dance")
def dancers(k):
    r, b = "#c8242e", "#1f98d8"
    frame(k, r)
    s = path("M622 84C618 66 634 58 646 64C660 60 668 74 662 88C668 98 672 108 680 118L690 128V112C684 104 684 90 690 84L700 86C708 92 710 102 706 112L712 122L724 104C716 98 714 88 720 82C716 72 722 62 734 56C748 52 760 62 758 76C764 86 760 96 756 102C780 106 800 118 808 138L814 160L798 178C796 196 794 212 784 226L772 240C774 262 776 284 772 300L778 330L782 352L748 358L730 348L752 334L744 300L716 262L694 270L688 296L682 318L678 352L684 372L668 374L666 340L672 296L664 268L650 288L638 322L624 346L610 340L626 326L640 282L642 262C614 274 594 264 584 244C566 238 554 226 562 208L552 184L574 180C572 158 582 140 598 134C596 116 606 102 622 98Z", b, stroke=b, sw=3, join="round")
    s += path("M610 214C640 226 672 226 700 212M690 128C696 142 704 142 712 122M604 150C624 156 644 150 654 134", "none", stroke=WHITE, sw=4, cap="round", opacity=.75)
    k.add(g(s, -81, 45, .173))
    stack(k, 81, "SQ", 52, 56, 13, b, 3.2, .3)
    num(k, 107, 271, 5, 52, 61, b)
    tag(k, "SQUARE & ROUND DANCERS", r, 130.6, 12, 70, 222, SLAB, "800")


def school_bus():
    """A yellow school bus from its front corner, heading left; 60 wide, 36 tall."""
    y, dk = "#f7c41c", "#1b1a1c"
    out = ellipse(30, 34, 32, 2.6, "#1b1a1c", .85) + path("M20 6C24 2 34 0 44 1C52 2 58 5 59 9V28L52 31L16 31L4 28L2 20C4 16 10 14 17 13Z", y, stroke=dk, sw=1.2, join="round")
    out += path("M20 13L23 6C28 5 32 5 35 6L34 14ZM38 6L43 6.4L43 13L37.4 13.6ZM45 6.6L50 7.2V12.4L45 13ZM52 7.4L56.6 8.4V12L52 12.4Z", "#dfe8ee", stroke=dk, sw=.8, join="round") + path("M36 18L59 15M36 22L59 19", "none", stroke=dk, sw=1.1)
    out += path("M4 19H16L15 26H5Z", "#d9a01c", stroke=dk, sw=.8) + path("M6 21.6H14M6 24H14", "none", stroke=dk, sw=.7) + circle(18.6, 22, 1.7, WHITE, stroke=dk, sw=.6) + circle(3.4, 21, 1.3, WHITE, stroke=dk, sw=.6) + rect(1.6, 27, 18, 2.4, dk)
    for x, r_ in ((25, 5.2), (50, 4.6)):
        out += ellipse(x, 30, r_ * .82, r_, dk) + ellipse(x, 30, r_ * .4, r_ * .5, "#c9ced4")
    return out


@ok("Support Education")
def support_ed(k):
    frame(k)
    split(k, (20, 117), (188, 281), 52, 61)
    k.add(g(school_bus(), 122, 65, .97, 1.0))
    tag(k, "Success Through Education", "#c8242e", 135.4, 12, 73, 228, SERIF, "800")


@ok("Support Our Troops")
def troops(k):
    r, b = "#d8202c", "#1f62a8"
    bg = k.lin([(0, "#e4e5e8"), (.4, "#f7f7f8"), (1, "#eceef0")])
    top = path("M0 0H300V40C250 46 220 48 200 40C150 22 80 42 0 26Z", k.lin([(0, "#d8303a"), (.35, "#f4f1f0"), (.6, "#2a72b8"), (1, "#1f5a9e")], 0, 0, 1, .1)) + path("M150 12C190 14 240 40 300 28V40C250 48 220 48 198 40C180 34 166 26 150 24Z", "#d8503a", .8)
    top += "".join(star(x, y, s, WHITE, rot=a, stroke="#8a94a8", sw=.5) for x, y, s, a in ((170, 16, 3.6, 0), (200, 14, 3.6, 10), (222, 14, 4.4, 5), (230, 28, 7, 12), (236, 17, 4.4, 0), (224, 41, 5.6, -8), (202, 44, 4, 6)))
    low = rect(0, 124, 300, 30, k.lin([(0, "#5a94c8"), (.25, "#f4f4f6"), (.45, "#d8303a"), (.6, "#f4f4f6"), (1, "#5a94c8")], 0, 0, 1, 0)) + rect(0, 128, 300, 3, WHITE, opacity=.6) + rect(0, 136, 300, 2, WHITE, opacity=.6)
    frame(k, INK, bg, top, low, sticker=INK, hole="#9aa4b8", edge="#b4bac8", x0=-900, x1=-800)
    k.over(word(84, 20, 124, r, "#4a4e58", 1.3))
    cid = k.id("sq")
    k.defs.append(f'<clipPath id="{cid}"><rect x="19.6" y="51" width="70" height="61"/></clipPath>')
    fl = rect(19, 50, 72, 64, WHITE) + "".join(path(f"M19 {y + 8}C40 {y - 6} 60 {y + 12} 91 {y - 2}V{y + 5}C60 {y + 19} 40 {y + 1} 19 {y + 15}Z", r) for y in (44, 57, 70, 83, 96, 109)) + path("M19 50H52V74C40 72 30 76 19 80Z", b) + "".join(star(x, y, 2.4, WHITE) for x, y in ((24, 56), (33, 55), (42, 56), (28, 63), (38, 62), (47, 63), (24, 70), (34, 69)))
    m = path("M19 113V104C22 98 28 94 36 92L38 86C34 82 33 76 34 71L31 69C32 60 40 55 48 56C56 57 61 63 60 70L63 72L58 74C58 80 56 84 53 87L55 92C62 94 66 98 68 104V113Z", "#1f8fd0") + path("M24 113L22 58L25 57L30 112Z", "#1f8fd0") + path("M66 113C65 106 67 101 71 99C68 94 69 87 75 86C82 85 85 91 82 97C80 100 82 101 86 104L90 113Z", "#1f8fd0") + path("M34 71C42 68 52 68 60 70", "none", stroke=WHITE, sw=.8)
    k.add(f'<g clip-path="url(#{cid})">{fl}{m}</g>', rect(19.6, 51, 70, 61, "none", stroke="#b4bac8", sw=.6))
    k.over(lab(54.6, 118, "SupportOurTroops.org", 5.4, b, 60, HUMAN, "500"))
    num(k, 107, 279, 5, 53, 62)
    k.over(lab(149, 137.6, "Support Our Troops!", 16, r, 134, BRUSHY, "700", stroke="#2a2e38", sw=1.8))


@ok("U.S. Olympics")
def olympics(k):
    b = "#174a86"
    cols = (("#2a86c8", 0, 0), (INK, 20, 0), ("#d8303a", 40, 0), ("#e8b02c", 10, 9.4), ("#1f9a50", 30, 9.4))
    ghost = "".join(circle(x, y, 32, "none", stroke="#c4c6cc", sw=6) for x, y in ((118, 48), (190, 42), (262, 48), (166, 106), (222, 106)))
    frame(k, INK, WHITE, ghost, rect(0, 125, 300, 28, b), edge="#a9b0c0")
    k.add(lab(49, 78, "USA", 27, "#d01f3a", 53, SANS, "900"), "".join(circle(29 + x * 1.03, 93 + y, 8.6, "none", stroke=c, sw=1.9) for c, x, y in cols))
    num(k, 107, 281, 5, 52, 61)
    tag(k, "GO TEAM USA", WHITE, 138, 11.4, 113, 186, HUMAN, "500")
