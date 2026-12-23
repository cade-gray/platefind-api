"""Oklahoma college, high school, fraternity and sorority plates. School marks
are plain lettering and generic mascots in the school's colours, never traced."""

import math

import al_college as alc
import ar
import greek
import insignia as ins
import mascots as ma
import varsity as va
from kit import OLDSERIF, SANS, SERIF, SLAB, circle, ellipse, g, line, path, poly, rect, star, text
from lettering import lab
from ok import HUMAN, INK, frame, head, holes, num, ok, panel, split, stickers, tag
from ok_medals import FUT, border
from tn_college import span

WHITE = "#ffffff"
NARROW = "'Arial Narrow','Helvetica Neue',Arial,sans-serif"
WIDE = "'Arial Black','Helvetica Neue',Arial,sans-serif"
CHANCERY = "'Apple Chancery','Snell Roundhand','Segoe Script',cursive"
BLACKLETTER = "'UnifrakturCook','Old English Text MT','Lucida Blackletter','Apple Chancery',serif"


def small(k, body, x0, x1, y, size, c, weight="400", family="'Palatino Linotype',Palatino,'Times New Roman',serif", low=.78):
    """A line in capitals and small capitals, set from x0 to x1."""
    k.over(span(x0, x1, y, body, size, c, family, weight, small=low))


def ring(cx, cy, r, c, top, bottom="", field=WHITE, size=None, inner=.68, ink=None, spans=(200, 90), family=OLDSERIF, sw=1.0):
    """A plain college seal: two rings with lettering between."""
    size = size or r * .24
    rr = r * (1 + inner) / 2 - size * .36
    out = circle(0, 0, r, field, stroke=c, sw=sw) + circle(0, 0, round(r * inner, 2), field, stroke=c, sw=sw * .8)
    if top:
        out += ins.arc_text(top, rr, 0, size, ink or c, span=spans[0], family=family)
    if bottom:
        out += ins.arc_text(bottom, rr, 180, size, ink or c, span=spans[1], family=family, inside=True)
    return g(out, cx, cy)


# ------------------------------------------------------------- the two big schools

def cowboy(o="#f07f1e", k_="#17161a", w="#ffffff"):
    """A mustached cowboy's head under a wide hat, turned a little to the right; 62 wide, 72 tall (no likeness)."""
    out = path("M19 58L15 72L24 66L31 74L36 66L46 70L42 57Z", o, stroke=k_, sw=1.4, join="round")
    out += path("M12 30C22 21 38 20 48 27L49 38C51 42 52 45 49 47L48 54C46 61 38 66 31 65C23 63 17 57 16 49C12 48 10 43 11 39C11 37 13 36 14 37Z", w, stroke=k_, sw=1.5, join="round")
    out += path("M16 50C20 58 26 61 33 60C40 60 45 56 47 51C48 58 40 65 32 65C24 64 18 58 16 50Z", k_, .22)
    out += path("M12 31C14 34 14 38 15 42L18 41C18 36 18 32 20 28ZM45 25L49 32V27Z", k_)
    out += path("M20 35C24 31 29 32 31 35L30 37.6C27 35.4 23 35.6 20.6 38ZM36 35C39 32 44 32 47 35L46.4 37.6C43.6 35.8 40 35.8 37 37.6Z", k_)
    out += path("M22 40.4C25 38.6 28 38.8 29.6 40.6C27 41.8 24 41.8 22 40.4ZM38 40.4C40 38.8 43 38.8 45 40.4C43 41.6 40 41.6 38 40.4Z", w, stroke=k_, sw=.8) + circle(27, 40.2, 1, k_) + circle(42.4, 40.2, 1, k_)
    out += path("M34 38C35 42 37 44 38.6 45.6C38 48 34 48.4 32 47", "none", stroke=k_, sw=1.3, cap="round")
    out += path("M35 49C31 46.6 25 47.6 21 51C18.6 53 15.6 52.6 14 50.4C14.6 55 18.6 57 22.6 56C27 55 31 53 35.4 53C39 53 42 54.6 46 54.6C50 54.6 52.4 51.6 52 48.4C50.6 50.4 48 50.6 46 49C42.6 46.6 38 46.8 35 49Z", k_)
    out += path("M29 58.6C32 57.4 37 57.4 40 58.4", "none", stroke=k_, sw=1.2, cap="round")
    out += path("M2 38C-2 30 1 22 9 19C8 11 13 3 21 4C25 -1 36 -1 40 6C46 6 49 9 49 13C56 14 62 19 61 25C60 29 55 29 50 27C40 21 24 21 15 30C10 36 5 41 2 38Z", o, stroke=k_, sw=1.6, join="round")
    return out + path("M9 19C18 12 36 9 49 13.4M21 4C22 7 25 9 28 9M40 6C37 7 35 8 34 10M5 33C10 27 18 21 28 19", "none", stroke=k_, sw=1.2, cap="round")


@ok("Oklahoma State University")
def osu(k):
    o = "#f58a1f"
    ghost = path("M150 8C170 14 188 10 204 26C216 38 206 54 218 66C232 80 260 74 268 94C276 114 250 126 232 118C214 110 206 126 186 122C160 118 150 104 134 108C112 114 90 128 70 116"
                 "M206 28C226 18 250 26 262 44M218 66C200 78 176 74 164 92M60 40C74 52 92 48 102 62", "none", stroke="#d9741a", sw=9, opacity=.38)
    frame(k, INK, o, ghost, sticker=INK, hole="#d9862c", edge="#e8a04a")
    k.add(g(cowboy(), 17, 47, .98))
    for i, ch in enumerate("OSU"):
        k.over(text(93, 63 + i * 21.6, ch, 20, WHITE, "900", "Arial,sans-serif"))
    num(k, 117, 281, 5, 46, 61, WHITE)
    k.over(path("M108 121.5H196L192.6 137H104.6Z", o), lab(150, 135.6, "STATE", 18, INK, 78, WIDE, "900", style="italic"))


@ok("University of Oklahoma")
def ou(k):
    c = "#7c1020"
    panel(k, "#fffdf6", path("M0 0H300V34H236C228 40 222 41 214 41H86C78 41 72 40 64 34H0Z", c), path("M0 110C6 116 12 120 22 120H278C288 120 294 116 300 110V150H0Z", c), edge="#c9a9ae")
    holes(k, "#a8606a")
    head(k, WHITE)
    stickers(k, WHITE, "#c98a94")
    split(k, (20, 118), (184, 282), 50, 61, c)
    o_, u_ = va.word("O", 131, 53, 25, 38, c, "#fffdf6", 6.4, 1.3, foot=False), va.word("U", 142, 66, 28, 40, c, "#fffdf6", 6.4, 1.3)
    cid = k.id("link")
    k.defs.append(f'<clipPath id="{cid}"><path d="M126 48H162V72H126Z"/></clipPath>')
    k.add(o_, u_, f'<g clip-path="url(#{cid})">{va.word("O", 131, 53, 25, 38, c, None, 6.4, foot=False)}</g>')
    k.over(va.word("SOONERS", 82, 125, 134, 13.6, WHITE, s=3.3, gap=5))


# ------------------------------------------------------------- Kansas schools

@ok("Kansas State University")
def k_state(k):
    p = "#512a7a"
    frame(k, WHITE, p, sticker=INK, hole="#7a5aa0", edge="#8a72ae")
    k.add(g(ma.wildcat_swept(WHITE, p), 14, 55, .98))
    num(k, 112, 282, 5, 48, 63, WHITE)
    tag(k, "GO WILDCATS!", WHITE, 138.6, 13.6, 92, 206, SERIF)


def big_beak(blue="#1558a8", red="#e0202c", y="#f6c61c", w="#ffffff"):
    """A long-beaked blue bird in big yellow shoes, striding right; 62 wide, 58 tall (generic)."""
    dk = "#0c3a78"
    out = path("M12 40C8 44 4 48 1 49C6 51 12 51 18 49L22 44ZM30 44L32 52L42 57H46L44 50L36 42Z", y, stroke=dk, sw=1.1, join="round") + path("M2 48C0 52 4 55 9 55C15 55 20 53 22 50L18 46ZM38 40C46 36 52 40 50 46L44 56L38 52Z", y, stroke=dk, sw=1.1, join="round")
    out += path("M20 16C12 20 6 20 2 16C4 22 4 24 1 26C5 27 7 28 7 30C5 32 4 34 5 36C10 40 16 46 26 46C38 46 44 38 44 28C43 20 32 12 20 16Z", blue, stroke=dk, sw=1.1, join="round")
    out += path("M7 30C12 31 16 33 18 37M6 24C12 24 16 26 19 29", "none", stroke=w, sw=1)
    out += path("M20 20C18 12 21 4 29 2C37 0 44 3 47 9C44 14 44 18 45 22C38 26 26 26 20 20Z", red, stroke=dk, sw=1.1, join="round")
    out += path("M42 6C50 3 58 6 62 14C63 18 60 20 57 18C52 16 47 17 44 19C40 16 39 10 42 6Z", y, stroke=dk, sw=1.1, join="round") + path("M42 13C49 11 56 12 61 16.4", "none", stroke=dk, sw=1.1) + ellipse(37.4, 8.6, 3, 3.8, w) + circle(38.4, 9.2, 1.4, dk)
    return out + va.word("KU", 17, 28, 19, 10, w, None, 2.4)


@ok("Kansas University")
def ku(k):
    b = "#0f62ac"
    panel(k, WHITE, rect(0, 0, 300, 37, b), rect(0, 119, 300, 31, b), edge="#8fb4d8")
    holes(k, "#4a86c0")
    head(k, WHITE)
    stickers(k, WHITE, "#3a6aa0")
    k.add(g(big_beak(), 11, 50, 1.0))
    num(k, 79, 281, 6, 47, 63, b)
    tag(k, "ROCK CHALK", WHITE, 136, 14.6, 87, 212, HUMAN, "600")


@ok("Pittsburg State University")
def pittsburg(k):
    y = "#f4de1c"
    frame(k, y, "#d6202e", sticker=INK, hole="#c84a54", edge="#e8707a")
    # a gorilla's face, one half in light and one in shadow
    r = "#d6202e"
    s = rect(0, 0, 44, 54, "none", stroke=y, sw=1.2) + path("M22 0H44V54H36C38 50 37 46 33 43C29 41 26 41 22 41Z", y)
    face = "M22 3C16 4 12 9 11 16C6 16 4 21 6 25C4 30 5 36 9 39C10 46 16 51 22 51Z"
    mark = "M22 19C17 17 12 17.4 9 21C13 21 16 22 18 24.6L22 25ZM12 25.6C14 24 16.6 24.4 18 26.6C16 28 13.4 27.8 12 25.6ZM22 28.6C18.6 28.6 16.4 31 17 34C19 34.4 21 33.6 22 33ZM22 42.6C17 42.6 13 41 10.6 37.6C10.6 43 15 46.8 22 46.8ZM16 9C18 7.6 20 7 22 7V10C20 10 18 10.6 16.4 12Z"
    s += path(face, y) + path(mark, r) + g(path(face, r) + path(mark, y), 44, 0, -1, 1)
    k.add(g(s, 23, 54))
    k.over(lab(45, 118, "OAGAAG", 9.4, y, 46, OLDSERIF))
    num(k, 80, 279, 6, 54, 62, WHITE)
    tag(k, "Pittsburg State Gorillas", y, 138.4, 14, 76, 224, OLDSERIF)


# ------------------------------------------------------------- fraternities and sororities

def _greek(name, fill, ink, header, crest, serial, letters, lx, lines, sticker=INK, sink=WHITE, hole="#b8a8a8", thin=False):
    @ok(name)
    def fn(k):
        frame(k, header, fill, sticker=sticker, sink=sink, hole=hole, edge="#d9d2cc")
        k.add(crest(k))
        num(k, *serial, 3, 50, 61, ink, 9)
        for i, ch in enumerate(letters):
            k.over(text(lx, 65.6 + i * 23, ch, 21, ink, "500" if thin else "700", HUMAN if thin else SANS))
        for body, x0, x1, y, size, c in lines:
            tag(k, body, c, y, size, x0, x1, SANS, "700" if not thin else "500")


_greek("Alpha Kappa Alpha", "#f6bbd8", "#12964a", INK, lambda k: g(greek.ivy("#3aa05a", "#cfe8c0", "#fdfdf0", "#4a9a5a"), 54, 74, .8) +
       lab(52, 116.6, "“SERVICE", 6.4, "#1f7a44", 32, OLDSERIF) + lab(53, 122.8, "TO ALL MANKIND”", 6.4, "#1f7a44", 57, OLDSERIF),
       (128, 221), "AKA", 263, (("1908", 136, 164, 126, 9.6, "#2a9a52"), ("ALPHA KAPPA ALPHA", 85, 215, 136.4, 11.4, "#2a9a52")), thin=True)
_greek("Alpha Phi Alpha", "#d3c7b0", INK, INK, lambda k: g(greek.alpha_crest(k, "#efe8d6", INK, "#b8323a"), 44, 78, .86), (101, 195), "APA", 263,
       (("ALPHA PHI ALPHA", 88, 209, 128, 10.6, INK), ("FOUNDED IN 1906", 106, 192, 137, 8.6, INK)))
_greek("Kappa Alpha Psi", "#b8141c", WHITE, "#f6dfa0", lambda k: rect(14, 38, 66, 78, WHITE, 4) + g(greek.kappa_crest("#17161a", "#d9b98a"), 47, 76.4, .92), (120, 214), "KAP", 264,
       (("KAPPA ALPHA PSI", 72, 229, 128.6, 14, "#f6dfa0"), ("FOUNDED 1911", 108, 190, 137.8, 8.6, "#f0cfa0")), sticker=WHITE, sink="#8a7a7a", hole="#c8606a", thin=True)


@ok("Delta Sigma Theta Sorority")
def dst(k):
    c = "#c01f3c"
    bg = k.lin([(0, "#c84a5c"), (.16, "#dc8a8e"), (.38, "#efcfb8"), (.6, "#f4ecc8"), (1, "#f6f2d4")])
    frame(k, "#fbf3dc", bg, sticker="#fbf3dc", sink="#c88a8e", hole="#c9a08e", edge="#d98a90")
    split(k, (18, 115), (186, 283), 49, 61)
    k.add(g(greek.delta_crest(c, "#fbf0e0"), 150.5, 81, .9))
    tag(k, "Delta Sigma Theta Sorority, Inc.", "#c83a50", 135.6, 12, 75, 229, "'Marker Felt','Segoe Script','Brush Script MT',cursive", "400", "italic")


@ok("Omega Psi Phi")
def omega(k):
    p = "#8a3a96"
    frame(k)
    split(k, (11, 108), (189, 290), 53, 61)
    s = circle(0, 0, 27, "#e8cf3a", stroke="#c9ad2a", sw=.8) + circle(0, 0, 22, WHITE, stroke="#1f7a44", sw=3.4)
    s += path("M-14 -15L14 17M14 -15L-14 17", "none", stroke="#6a6d74", sw=1.6) + path("M-11 -8H11V3C11 11 5 14 0 17C-5 14 -11 11 -11 3Z", "#8a4a9e", stroke="#4a2360", sw=1) + circle(0, 2, 5.6, "none", stroke="#d9b8e2", sw=1.2) + star(0, 2, 3.4, "#e8cf3a")
    s += path("M-6 -9C-7 -16 -3 -20 1 -20C5 -20 7 -16 6 -9Z", "#6f747c", stroke="#2a2d33", sw=.9) + path("M-1 -14H6M0 -11.6H6", "none", stroke="#2a2d33", sw=.8) + path("M-7 -9H7", "none", stroke="#e8cf3a", sw=1.6)
    s += "".join(g(star(0, -24.4, 1.4, "#7a6410"), rotate=a) for a in range(0, 360, 30))
    k.add(g(s, 149.5, 80.6))
    tag(k, "NOV. 1911", INK, 116, 8, 127, 172, SANS, "800")
    tag(k, "Omega Psi Phi Fraternity, Inc.", p, 137, 12, 75, 225, SANS, "400", "italic")


@ok("Zeta Phi Beta/Phi Beta Sigma")
def zeta_sigma(k):
    b = "#16377e"
    frame(k, WHITE, b, sticker=INK, hole="#4a66a4", edge="#5a74ae")
    k.add(g(greek.sigma_crest(b, WHITE), 27, 60, .5), g(greek.zeta_crest(b, WHITE), 58, 95, .58))
    k.over(lab(27, 89, "ΦΒΣ", 9.4, WHITE, 22, OLDSERIF), lab(59.6, 121.4, "ΖΦΒ", 9.4, WHITE, 25, OLDSERIF))
    num(k, 100, 231, 4, 55, 62, WHITE)
    tag(k, "Constitutionally Bound", WHITE, 135.4, 13, 84, 217, HUMAN, "400")


# ------------------------------------------------------------- plates with one emblem at the left

def _plain(name, art_, sx, tags, y=52, h=61, n=6, rule=0, ink=INK, before=None):
    @ok(name)
    def fn(k):
        frame(k, ink if ink != INK else INK, WHITE, *(before(k) if before else ()))
        if rule:
            border(k, INK, rule)
        k.add(art_(k))
        num(k, *sx, n, y, h)
        for t in tags:
            body, x0, x1, yy, size, c, fam, wt, *st = t
            if fam == "caps":
                small(k, body, x0, x1, yy, size, c, wt)
                continue
            tag(k, body, c, yy, size, x0, x1, fam, wt, st[0] if st else None)


def _bacone(k):
    c = "#d8246a"
    s = ins.arc_text("BACONE COLLEGE", 28, 0, 7, INK, span=112) + ins.arc_text("SINCE 1880", 28, 180, 7, INK, span=78, inside=True)
    s += circle(0, 0, 25, c) + circle(0, 0, 21, "none", stroke=WHITE, sw=1.2) + path("M-20 0H20M0 -20V20", "none", stroke=WHITE, sw=3.6) + circle(0, 0, 5, WHITE, stroke=c, sw=1.4) + circle(0, 0, 1.8, c)
    for a in (45, 135, 225, 315):
        s += g(path("M0 -9V-17M-3 -14L0 -17L3 -14M-4 -9H4", "none", stroke=WHITE, sw=1.4, join="round"), rotate=a) + g(circle(0, -18.6, .8, WHITE), rotate=a + 22) + g(circle(0, -18.6, .8, WHITE), rotate=a - 22)
    return g(s, 41, 76) + lab(41, 117.4, "Muskogee, OK", 5, INK, 39, OLDSERIF)


_plain("Bacone College", _bacone, (74, 281), (("Bacone College", 79, 227, 138, 21, INK, "caps", "400"),))


def _cameron(k):
    s = path("M-13 6L-6 -4L-2 0L3 -7L13 6Z", INK) + path("M-15 -2C-10 -12 10 -12 15 -2", "none", stroke=INK, sw=2.2) + path("M-10 -2C-6 -8 6 -8 10 -2", "none", stroke=INK, sw=1.6) + path("M-12 9H12M-9 12H9", "none", stroke=INK, sw=1.4) + path("M-6 -4L-4 6M3 -7L6 6", "none", stroke=WHITE, sw=1.1)
    return ring(40, 83, 21, INK, "CAMERON UNIVERSITY", "1908", spans=(230, 40), size=5, sw=.9, inner=.7) + g(s, 40, 83, .92)


_plain("Cameron University", _cameron, (75, 274), (("CAMERON UNIVERSITY", 90, 208, 136.4, 11, INK, SANS, "400"),))


def viking_bust():
    """A bearded viking behind a round shield, a fist on his axe; 50 wide, 46 tall."""
    dk, sk = "#2a2020", "#d9a07a"
    out = path("M2 24C6 16 14 13 22 15L36 15C44 14 50 20 50 30L44 44H8L2 36Z", "#2a68b0", stroke=dk, sw=1.1, join="round")
    out += path("M14 17C10 24 12 32 18 38M36 17C42 24 41 32 36 39", "none", stroke="#17427a", sw=1.4)
    out += path("M15 14C14 22 17 32 25 36C33 32 37 22 35 13Z", "#8a5a34", stroke=dk, sw=1.1, join="round") + path("M20 20C21 25 23 30 25 34M30 20C29 25 27 30 25 34", "none", stroke="#4a2c18", sw=1)
    out += path("M17 8H33L34 15C31 19 28 18 25 18C22 18 19 19 16 15Z", sk, stroke=dk, sw=.9) + path("M20 12H23M27.4 12H30.4", "none", stroke=dk, sw=1.5) + path("M18 17C22 14.6 28 14.6 32 17L29 19H21Z", "#8a5a34", stroke=dk, sw=.6)
    out += path("M15 9C15 1 20 -3 25 -3C30 -3 35 1 35 9Z", "#8f969f", stroke=dk, sw=1.1) + rect(14, 7, 22, 3.4, "#5a6068", .8, stroke=dk, sw=.7) + line(25, -3, 25, 8, dk, 1)
    out += path("M15 3C10 3 7 -2 9 -8C11 -5 14 -4 17 -1ZM35 3C40 3 43 -2 41 -8C39 -5 36 -4 33 -1Z", "#efe6d2", stroke=dk, sw=1, join="round")
    out += circle(10, 28, 10.6, "#c9252f", stroke=dk, sw=1.2) + circle(10, 28, 6.6, "#efe6d2", stroke=dk, sw=.8) + circle(10, 28, 2.6, "#8f969f", stroke=dk, sw=.8)
    return out + path("M40 22C46 22 48 28 44 32C40 34 36 31 36 27C36 24 38 22 40 22Z", sk, stroke=dk, sw=1) + path("M42 34L39 44", "none", stroke="#6a4424", sw=2.4)


def _carl_albert(k):
    b = "#1f62b0"
    s = g(viking_bust(), 238, 53, .98)
    s += path("M233 82L288 74L283 86C274 100 262 110 250 118C244 108 238 96 233 82Z", WHITE, stroke=b, sw=1.6, join="round")
    s += f'<g transform="rotate(-10 261 92)">{lab(260, 99, "VIKINGS", 23, "#c9252f", 53, "Impact,Arial Black,sans-serif", "700", style="italic", stroke=WHITE, sw=1)}</g>'
    return s + path("M247 108C258 104 270 96 278 88L272 98C266 106 258 112 251 117Z", b)


@ok("Carl Albert State College")
def carl_albert(k):
    frame(k)
    num(k, 13, 222, 6, 52, 61)
    k.over(_carl_albert(k))
    tag(k, "CARL ALBERT STATE COLLEGE", "#1f62b0", 136, 14, 75, 225, NARROW, "900")


@ok("Connors State College")
def connors(k):
    o = "#e8751f"
    panel(k, WHITE, rect(0, 0, 300, 37.4, o), rect(0, 111, 300, 40, o), edge="#e8b48a")
    holes(k, "#c9803e")
    head(k)
    stickers(k)
    k.add(g(ma.bronc_rider(INK), 15, 47, .72))
    num(k, 88, 287, 6, 44, 61)
    small(k, "Connors", 93, 206, 130, 23, INK, "700")
    k.over(lab(149.6, 137.4, "STATE COLLEGE", 6.6, INK, 52, OLDSERIF), line(94, 135, 120, 135, INK, .9), line(180, 135, 205, 135, INK, .9))


def knight_helm(red="#c21a2e", sil="#a3a7ad", dk="#1b1b20"):
    """A plumed knight's helm, turned a little to the left; 84 wide, 96 tall."""
    lt, md = "#d3d6da", "#6f747c"
    out = path("M24 20C28 8 44 4 58 6C68 7 78 4 84 -4C86 8 80 18 70 22C76 22 80 21 83 19C80 28 70 33 58 31C48 29 38 24 30 27Z", red, stroke=dk, sw=2.4, join="round")
    out += path("M34 16C46 10 60 14 74 10M36 21C48 18 58 24 70 20", "none", stroke="#8a0f20", sw=1.6, cap="round")
    out += path("M6 78L14 70H50L62 80L36 98L30 99L4 84Z", dk, stroke=dk, sw=2, join="round") + path("M9 80L16 74L30 90L50 75L58 80L35 94H30Z", md)
    out += path("M8 44C8 28 20 20 32 20C46 20 58 30 59 46C60 58 57 70 52 78L34 92H28L12 78C9 68 8 56 8 44Z", sil, stroke=dk, sw=2.6, join="round")
    out += path("M32 21C45 22 57 31 58 46C59 58 56 69 51 77L42 84C48 70 48 56 44 46C42 36 38 28 32 21Z", md)
    out += path("M13 43C18 40 24 40 28 44L29 50C24 47 18 47 13 49ZM48 43C43 40 37 40 33 44L32 50C37 47 43 47 48 49Z", dk) + path("M28 44H33L34 84L30 88L27 84Z", lt, stroke=dk, sw=1.2)
    out += path("M18 56V72M22 57V76M39 57V76M43 56V72", "none", stroke=dk, sw=2.2, cap="round") + path("M14 34C20 28 28 28 30 34M34 34C38 29 45 29 50 35", "none", stroke=dk, sw=1.4)
    return out + path("M12 38C14 30 20 25 27 24", "none", stroke=lt, sw=2.4, cap="round")


@ok("Crossings Christian School")
def crossings(k):
    body = k.lin([(0, "#c9cacc"), (.3, "#f2f2f2"), (.62, "#fafafa"), (1, "#d3d4d6")], 0, 0, 1, .3)
    panel(k, body, path("M0 0H300V53C250 38 60 38 0 53Z", "#dc1f34"), edge="#d9a0a8")
    holes(k)
    head(k)
    stickers(k)
    split(k, (14, 111), (188, 284), 54, 60)
    k.over(g(knight_helm(), 121, 36, .95))
    tag(k, "CROSSINGS CHRISTIAN SCHOOL", "#7a1420", 135.4, 9.6, 77, 223, OLDSERIF, "800")
    tag(k, "EST", INK, 137, 13.4, 17, 43, OLDSERIF)
    tag(k, "2001", INK, 137, 13.4, 247, 281, OLDSERIF)


@ok("Deer Creek School Foundation")
def deer_creek(k):
    b = "#5a5cc0"
    panel(k, "#fdfdff", path("M0 0H300V41H236L233 46.4H64L61 41H0Z", b), rect(0, 122, 300, 30, b), edge="#a4a5dc")
    holes(k, "#8486cc")
    head(k, WHITE)
    stickers(k, WHITE, "#a4a5dc")
    split(k, (13, 108), (191, 287), 53, 61, b)
    d = path("M10 18C5 16 2 10 3 4M3 4L6 9M8 2L9 11C9 15 11 18 14 20M16 5L14 12M36 20C42 19 47 14 49 7M49 7L45 12M43 5L41 13C40 16 38 18 35 20M33 7L36 13", "none", stroke=b, sw=2, cap="round", join="round")
    d += path("M14 22L9 21C10 25 13 27 16 27M34 22L40 21C39 25 36 27 33 27M19 28C18 33 21 38 24 43C27 45 32 44 34 41M30 27C33 32 37 35 40 37C41 40 38 42 34 41M24 31L27 32.4", "none", stroke=b, sw=2, cap="round", join="round")
    d += path("M20 41C16 45 12 50 11 57C12 61 15 65 19 67M29 48C33 53 34 59 32 64", "none", stroke=b, sw=2, cap="round")
    k.add(g(d, 125, 50, 1.0))
    tag(k, "DEER CREEK", WHITE, 137.4, 16, 88, 210, SLAB, "800")


def _ecu(k):
    o = "#ee8a22"
    s = ellipse(0, 0, 31, 23, INK) + ellipse(0, 0, 30, 22, WHITE) + ellipse(0, 0, 24.4, 15.4, o)
    s += ins.arc_text("EAST CENTRAL UNIVERSITY", 30.4, 0, 3.8, INK, span=104, cy=11.4) + ins.arc_text("ADA, OKLAHOMA", 30.4, 180, 3.8, INK, span=60, inside=True, cy=-12.4)
    s += path("M-22 3C-10 -5 6 9 22 -3", "none", stroke=INK, sw=2) + lab(0, 7, "ECU", 20, WHITE, 38, OLDSERIF, stroke=INK, sw=1)
    return g(s, 46, 76) + lab(46, 110, "GO TIGERS!", 11, o, 62, OLDSERIF)


_plain("East Central University", _ecu, (84, 284), (("EAST CENTRAL UNIVERSITY", 72, 228, 138, 12.4, "#ee8a22", SERIF, "700"),), 49, 62)


def mountaineer(y="#f4b223", b="#12549a", w="#ffffff"):
    """A bearded mountain man glaring from under a slouch hat; 70 wide, 50 tall."""
    dk = "#0c2f5c"
    out = path("M18 24C16 32 18 38 22 42L20 45L26 46L28 50L33 47L37 50L41 46L46 46L45 42C50 37 51 31 50 24Z", y, stroke=dk, sw=1.2, join="round")
    out += path("M20 22H48L47 31C44 34 40 34 38 36H30C28 34 23 34 21 31Z", w, stroke=dk, sw=1, join="round")
    out += path("M21 24L31 27L30 30C27 31 23 29 21 24ZM47 24L37 27L38 30C41 31 45 29 47 24Z", dk) + circle(28, 28.4, .9, w) + circle(40, 28.4, .9, w) + path("M33 28L31.4 34H36.6L35 28", "none", stroke=dk, sw=1)
    out += path("M34 35C30 34 26 36 23 40C27 39 31 39 34 38C37 39 41 39 45 40C42 36 38 34 34 35Z", y, stroke=dk, sw=.9, join="round") + path("M29 41H39L37 43.6H31Z", dk) + path("M25 42L27 46M43 42L41 46M33 45L34 48L35.6 45", "none", stroke=dk, sw=.9)
    out += path("M1 17C5 13 12 14 19 15L22 4C26 0 30 3 34 2C38 1 43 1 46 4L49 15C56 14 64 13 69 15C66 21 58 24 50 23.4C40 20 28 20 18 23.4C10 24 3 22 1 17Z", b, stroke=w, sw=1.2, join="round")
    return out + path("M20.4 11.6C28 9 40 9 47.8 11.6L48.8 15C40 12.6 28 12.6 19.4 15Z", y, stroke=dk, sw=.7) + rect(31.6, 9.6, 5, 4.4, "none", stroke=dk, sw=1)


@ok("Eastern Oklahoma State College")
def eastern(k):
    y, b = "#f4b223", "#12549a"
    panel(k, y, rect(0, 45.4, 300, 76, b), edge="#e8c878", box=(4, 4, 296, 146))
    stickers(k, INK, y=9, x0=9.4, x1=252, w=38, h=26)
    k.over(lab(150, 38, "OKLAHOMA", 36, b, 154, OLDSERIF, "400"))
    k.add(g(mountaineer(), 9, 58, 1.0))
    num(k, 86, 291, 6, 51, 66, WHITE)
    tag(k, "EASTERN OKLAHOMA STATE COLLEGE", b, 138.6, 9.6, 66, 221, "Impact,'Arial Black',sans-serif", "400")


@ok("Frederick Douglass High School")
def douglass(k):
    frame(k, INK, "#f7951f", hole="#d98a2c", edge="#f0b060")
    import random
    r = random.Random(3)
    pts = []
    for i in range(30):
        a = math.radians(i * 12)
        m = 1 if i % 2 else 1.13 + r.random() * .1
        pts.append((47 + 26 * m * math.cos(a), 78 + 32 * m * math.sin(a)))
    k.add(poly(pts, "#f7951f", stroke=INK, sw=1.7), g(va.spartan(INK, "#f7951f"), 49, 79, .5) + path("M32 66C36 58 44 56 50 57", "none", stroke="#8f96a8", sw=1.3, opacity=.8))
    num(k, 90, 257, 5, 52, 61)
    tag(k, "DOUGLASS HIGH SCHOOL", INK, 132, 12, 70, 229, SANS, "400")
    tag(k, "ESTABLISHED 1891", INK, 139, 5.6, 121, 180, SANS, "400")


@ok("Langston University")
def langston(k):
    o = "#f49a22"
    frame(k, WHITE, "#17347e", sticker=INK, hole="#4a62a0", edge="#5a72ae")
    k.add(va.word("L", 21, 43, 23, 36, o, WHITE, 6.4, 1.2, edge2="#17347e", ew2=1), va.word("U", 39, 60, 25, 36, o, WHITE, 6.4, 1.2, edge2="#17347e", ew2=1))
    k.add(g(ar._lion_head(o, "#17171c"), 153, 61, -.44, .44))
    num(k, 83, 280, 6, 52, 61, WHITE)
    tag(k, "LANGSTON UNIVERSITY", WHITE, 132.6, 12.4, 76, 224, FUT, "700")


def _macu(k):
    c = "#c0202c"
    d = "M0 0H22L36 30L50 0H72V11H66L70 58H75V68H50V58H54L52 28L36 62L20 28L18 58H22V68H-3V58H2L6 11H0Z"
    return g(path(d, INK, stroke=INK, sw=7, join="miter") + path(d, WHITE, stroke=WHITE, sw=3.4) + path(d, c), 17.6, 50, .93)


_plain("Mid-America Christian University", _macu, (100, 276), (("MID-AMERICA", 121, 186, 125, 10, INK, HUMAN, "400"), ("CHRISTIAN UNIVERSITY", 101, 206, 137.4, 10, INK, HUMAN, "400")), n=5)


def _murray(k):
    b, gr = "#1f7ab8", "#b8d49a"
    s = rect(0, 0, 60, 45, WHITE, stroke=b, sw=1.3) + path("M6 16C16 8 30 8 48 2L44 12C32 14 20 16 10 24ZM20 30C32 22 40 24 50 14L48 26C38 30 30 32 22 36Z", gr)
    s += path("M4 34L15 14L21 26L27 14L30 34", "none", stroke=b, sw=4, join="miter") + path("M41 6H31V12H41V19H30M50 23H34V34H50", "none", stroke=b, sw=3) + rect(1, 37, 51, 8, b)
    s += lab(26.6, 43.8, "MURRAY STATE", 7.4, WHITE, 48, NARROW, "900") + rect(52.4, 1, 7, 44, b) + "".join(text(55.9, 7.4 + i * 6, c, 5.6, WHITE, "900") for i, c in enumerate("COLLEGE"))
    return g(s, 11.6, 57)


_plain("Murray State College", _murray, (81, 288), (("MURRAY STATE COLLEGE", 76, 224, 137, 13, "#1f7ab8", SLAB, "900"),))


def viking_profile(red="#8f1a24", dk="#1d1d22", w="#f6f6f6", sil="#9da2aa"):
    """A viking's head from the side, facing right, horn swept back and beard braided; 66 wide, 90 tall."""
    out = path("M20 40C14 52 8 62 2 68C12 68 20 64 26 58L22 74C30 72 36 66 38 58L44 50L30 34Z", sil, stroke=dk, sw=2, join="round") + path("M24 44C20 52 14 60 8 65M30 48C29 58 27 66 25 71M36 50L34 62", "none", stroke=dk, sw=1.4)
    out += path("M18 40C16 26 28 14 44 18C56 20 62 28 61 36L66 40L54 44L48 40L34 46Z", red, stroke=dk, sw=2.2, join="round") + path("M20 38C32 30 48 30 61 36", "none", stroke=dk, sw=2) + path("M24 30C32 22 44 20 54 25", "none", stroke="#c86a72", sw=1.6, cap="round")
    out += path("M28 32C14 32 4 24 3 10C6 8 9 4 9 -2C14 2 18 10 26 13C36 16 38 24 34 30C32 32 30 32 28 32Z", w, stroke=dk, sw=2.2, join="round") + path("M9 14C14 22 22 26 31 25M12 6C16 14 22 18 29 19", "none", stroke=sil, sw=2)
    out += path("M46 42L60 39L63 47C66 50 65 53 61 53L60 58C56 62 48 62 42 58L38 50Z", w, stroke=dk, sw=1.9, join="round") + path("M52 45L59 44M56 53C58 52 60 52 62 53", "none", stroke=dk, sw=1.7)
    return out + path("M40 54C44 58 52 58 60 57L58 66L54 78L48 90L46 80L42 70Z", w, stroke=dk, sw=1.8, join="round") + path("M43 66L56 68M46 73L55 75M47 80L52 82", "none", stroke=dk, sw=1.5)


@ok("Northeast High School")
def northeast_hs(k):
    c = "#8f1a24"
    grey = k.lin([(0, "#c4c5c7"), (.5, "#cfd0d1"), (1, "#bfc0c2")])
    panel(k, grey, "".join(ellipse((i * 71) % 300, (i * 43) % 150, 18, 7, WHITE, .1) for i in range(34)), edge="#a4a6aa", box=(3, 3, 297, 147))
    stickers(k, "#4a4c52", "#d9dade", y=5.6, x0=10, x1=257)
    small(k, "OklahomA", 74, 230, 24, 27, c, "400")
    k.add(g(viking_profile(), 21, 30, .98))
    num(k, 104, 237, 4, 38, 72, c, 7.6)
    for i, ch in enumerate("NEHS"):
        k.over(f'<g transform="translate(274 {44.6 + i * 24.6:.1f}) scale(1.36 1)">{text(0, 0, ch, 21, "#17161a", "900", WIDE)}{text(-.8, -.8, ch, 21, "#b01f2a", "900", WIDE)}</g>')
    tag(k, "NORTHEAST HIGH SCHOOL", c, 131.4, 12, 54, 247, "'Bodoni 72','Playbill',Rockwell,serif", "900")
    tag(k, "Established 1936", c, 143, 10, 111, 192, SANS)


@ok("Northeastern Oklahoma A&M College")
def neo(k):
    b, y = "#1f4aa0", "#e8d43a"
    frame(k)
    s = path("M10 0H98L86 36H-2Z", b, stroke=y, sw=1.6, join="round") + path("M14 7H92L83.6 32H5.6Z", b, stroke=WHITE, sw=1.1)
    s += va.word("NEO", 16, 11, 66, 18, WHITE, None, 5.4, skew=16, foot=False) + lab(35, 6, "NORTHEASTERN", 4.6, WHITE, 40, style="italic") + lab(70, 35.6, "OKLAHOMA", 4.4, WHITE, 24, style="italic")
    k.add(g(s, 13, 61), lab(52, 104, "A&M COLLEGE", 8, b, 49, "Impact,sans-serif", "400", style="italic"))
    num(k, 114, 241, 4, 51, 60)
    for i, ch in enumerate("NEO"):
        k.over(text(260, 63.6 + i * 27.4, ch, 26, INK, "400", HUMAN))
    tag(k, "Northeastern Oklahoma A&M College", b, 124, 10, 76, 226, CHANCERY, "700", "italic")
    k.over(lab(150, 134.4, "Miami", 7.6, b, 23, OLDSERIF, style="italic"), line(78, 132, 134, 132, b, 1), line(166, 132, 222, 132, b, 1))


@ok("Northeastern State University")
def nsu(k):
    gr = "#128a68"
    panel(k, gr, rect(0, 0, 300, 36.6, "#111214"), rect(0, 113, 300, 38, "#111214"), edge="#6fae9c")
    holes(k, "#5a5c62")
    head(k, WHITE)
    stickers(k, WHITE, "#55585e")
    s = path("M4 4C14 -2 40 -2 50 4L46 32H56L50 44H4L-2 32H8Z", INK, stroke=WHITE, sw=1.3, join="round") + lab(27, 30, "NSU", 33, WHITE, 36, "Rockwell,'Roboto Slab','Courier New',serif", "900", stroke="#5a5e66", sw=1.6)
    k.add(g(s + rect(2, 34, 50, 7, INK) + lab(27, 39.6, "NORTHEASTERN STATE", 4.4, WHITE, 44), 15.6, 54, 1.0))
    num(k, 81, 281, 6, 44, 62, WHITE)
    tag(k, "NORTHEASTERN STATE UNIVERSITY", WHITE, 132.6, 11.4, 74, 224, NARROW, "800")


def _noc(k):
    c = "#d0303a"
    s = "".join(g(circle(0, -22, 2.6, WHITE, stroke=c, sw=1), rotate=a) for a in range(0, 360, 18)) + circle(0, 0, 21.6, WHITE, stroke=c, sw=1.1) + circle(0, 0, 14, WHITE, stroke=c, sw=.9)
    s += star(0, 0, 13, "none", .5, stroke=c, sw=1.5) + circle(0, 0, 4.4, WHITE, stroke=c, sw=1.1) + text(0, 2.2, "N", 6, c, "800", OLDSERIF) + ins.arc_text("NORTHERN OKLAHOMA COLLEGE", 16, 0, 4.4, c, span=250) + ins.arc_text("1901", 16, 180, 4.4, c, span=36, inside=True)
    return g(s, 41, 108.6) + lab(41, 69, "Tonkawa", 11.6, c, 42, CHANCERY, "600", style="italic")


_plain("Northern Oklahoma College", _noc, (76, 276), (("Northern Oklahoma College", 80, 221, 134, 13.6, "#c81f2c", CHANCERY, "700", "italic"),), 51, 61)


def _nwosu(k):
    d = "M0 0H18L31 40V9H26V0H46V9H41V74H28L15 34V65H20V74H0V65H5V9H0Z"
    s = g(path(d, INK, stroke=INK, sw=3.4) + path(d, "#e0242e"), 16, 45)
    return s + g(ma.bronc_rider(INK).replace(f'stroke="{INK}" stroke-width="0.8"', f'stroke="{WHITE}" stroke-width="1"'), 18, 62, .52) + lab(40, 129.4, "Rangers!", 6, "#5a5c62", 23)


_plain("Northwestern Oklahoma State University", _nwosu, (78, 278), (("Northwestern State University", 80, 221, 133.4, 11, INK, OLDSERIF, "700"), ("Alva, OK", 140, 161, 138.8, 4.8, INK, SANS, "700")))


def cardinal(red="#c4202c", dk="#1c1a1d", hi="#e0505a"):
    """A male cardinal on a twig, crest up, facing right; 54 wide, 48 tall."""
    out = path("M20 26C12 32 6 40 2 48L10 46L26 34Z", "#8a1520", stroke=dk, sw=1, join="round")
    out += path("M34 2C38 5 42 8 44 12C47 15 48 19 46 23C46 30 41 37 33 39C26 41 19 38 17 33C18 26 24 20 28 15C30 10 32 6 34 2Z", red, stroke=dk, sw=1.1, join="round")
    out += path("M29 17C24 22 17 30 11 41C20 38 29 32 32 25Z", "#9a1824", stroke=dk, sw=.9, join="round") + path("M27 22L16 36M30 24L20 36", "none", stroke=dk, sw=.7) + path("M34 6C33 10 32 13 31 16M37 8L36 13", "none", stroke=hi, sw=1)
    out += path("M44 12C48 12.6 51 15 51 17.6C49 19.4 46 19.8 43.6 19C42 17 42 14 44 12Z", dk) + path("M45.4 13C49 13 52 15 53 17.4C50.4 18.6 47.6 18.8 45.6 18.2Z", "#f2a62c", stroke=dk, sw=.7) + circle(41.6, 13.4, 1.2, dk)
    return out + path("M31 39L32 44M35 38L37 43", "none", stroke=dk, sw=1.2) + path("M-2 47C14 48 36 45 58 40M40 44C46 46 50 47 54 46M20 47L14 51", "none", stroke="#3a3034", sw=1.6, cap="round")


def _central_hs(k):
    c = "#a9abb2"
    b = "".join(rect(x, 20, 20, 38, "#f3f3f5", stroke=c, sw=.6) + "".join(rect(x + 2 + i * 5.8, 23 + j * 11.4, 4, 8.6, "#c9cbd1") for i in range(3) for j in range(3)) for x in (0, 53))
    b += rect(20, 10, 33, 48, "#f8f8fa", stroke=c, sw=.7) + "".join(rect(x, -1, 8, 59, "#ebebee", stroke=c, sw=.7) + path(f"M{x - 1} -1h10v-2.4h-2v1.4h-2v-1.4h-2v1.4h-2v-1.4h-2Z", c) + rect(x + 2.6, 6, 2.8, 8, "#b9bbc2") for x in (22, 43))
    b += path("M31 58V44C31 38 42 38 42 44V58Z", "#c9cbd1", stroke=c, sw=.7) + "".join(rect(31.6 + i * 3.6, 15 + j * 10, 2.6, 7, "#c9cbd1") for i in range(3) for j in range(2)) + line(-1, 58, 74, 58, c, 1)
    return g(b, 9, 47, .99) + g(cardinal(), 15, 53, .98)


_plain("OKC Central High School", _central_hs, (92, 268), (("Central High School", 91, 209, 124.6, 13.4, INK, BLACKLETTER, "900"), ("Est. 1892", 126, 174, 136.6, 10.6, INK, BLACKLETTER, "700")), 45, 61, 5)


def bison_front(k_="#141416", gr="#0f8a44", w="#ffffff"):
    """A buffalo's head from the front, half in green light, horns curving up; 62 wide, 80 tall round its middle line."""
    half = path("M0 -30C8 -36 16 -34 19 -27C23 -26 26 -28 26 -34C32 -28 31 -17 22 -14C24 -8 23 0 20 6L24 5L18 16L21 16L14 27L15 30L7 38L0 48Z", k_)
    edge = path("M0 -30C8 -36 16 -34 19 -27C23 -26 26 -28 26 -34C32 -28 31 -17 22 -14C24 -8 23 0 20 6L24 5L18 16L21 16L14 27L15 30L7 38L0 48Z", w, stroke=w, sw=4, join="round")
    out = edge + g(edge, 0, 0, -1, 1) + half + g(half, 0, 0, -1, 1)
    horn = path("M19 -24C24 -23 27 -26 27 -30C29 -24 27 -18 21 -16.6Z", w)
    out += horn + g(horn, 0, 0, -1, 1)
    out += path("M0 -26C-8 -28 -12 -22 -11 -15C-15 -8 -15 2 -11 9C-10 17 -6 22 0 24Z", gr) + path("M0 -20L5 -17L2 -12L6 -8L2 -2L5 4L0 8Z", gr)
    out += path("M-14 -8L-4 -3L-5 0L-12 -3ZM14 -8L4 -3L5 0L12 -3Z", w) + path("M-12 -6L-5 -2.6L-6 -1L-11 -3.4ZM12 -6L5 -2.6L6 -1L11 -3.4Z", k_)
    out += path("M-8 14C-4 11 4 11 8 14C8 19 5 23 0 24C-5 23 -8 19 -8 14Z", k_, stroke=w, sw=1.1) + path("M-5 15.6L-1.6 18M5 15.6L1.6 18", "none", stroke=w, sw=1.6, cap="round")
    return out + path("M-6 28L-3 38M6 28L3 38M0 30V43", "none", stroke="#5a5c62", sw=1.2)


@ok("Oklahoma Baptist University")
def obu(k):
    gr = "#0f8a44"
    ghost = g(bison_front("#4aa870", gr, gr), 238, 66, 1.9, opacity=.6)
    frame(k, WHITE, gr, ghost, sticker=INK, hole="#4aa870", edge="#6fba8c")
    k.add(g(bison_front(), 42, 78, .96))
    num(k, 80, 284, 6, 53, 62, WHITE)
    tag(k, "Oklahoma Baptist University", WHITE, 136.6, 13, 74, 226, NARROW, "800")


@ok("Oklahoma Christian University")
def oc(k):
    r = "#c4181e"
    panel(k, WHITE, rect(0, 0, 300, 40.6, r), edge="#c9a0a4")
    holes(k)
    head(k, WHITE)
    stickers(k, WHITE, "#c98a90")
    k.add(g(va.eagle_head("#1d1a1d", WHITE, "#a9adb4", "#f0b52a", WHITE), 47, 74, .56) + path("M24 66C32 62 42 62 52 66L36 68Z", r),
          span(11, 80, 105, "Eagles", 28, "#c4202c", OLDSERIF, "900", small=.84, stroke=INK, sw=2.2))
    num(k, 100, 274, 6, 52, 61)
    small(k, "Oklahoma Christian University", 72, 228, 137.6, 16, r, "700", NARROW, .82)


@ok("Oklahoma City Community College")
def occc(k):
    c = "#d8202c"
    frame(k)
    s = circle(0, 0, 25, c) + "".join(g(path("M-1.4 -9L-2.2 -20C-2.2 -23.4 2.2 -23.4 2.2 -20L1.4 -9Z", WHITE), rotate=a) for a in range(0, 360, 20)) + circle(0, 0, 9, c) + circle(0, 0, 7, WHITE) + circle(0, 0, 25, "none", stroke=WHITE, sw=1)
    k.add(g(s, 55, 72, .98), line(10, 95, 102, 95, c, 1.2))
    k.over(span(21, 91, 105.6, "Oklahoma City", 9.4, c, small=.8), span(10, 102, 115, "Community College", 9.4, c, small=.8))
    num(k, 109, 281, 5, 49, 61)
    tag(k, "IN IT FOR ME", c, 136.6, 17, 72, 145, NARROW, "700")
    tag(k, "O-TRIPLE-C", c, 136.6, 17, 161, 227, NARROW, "700")
    k.over(rect(147.6, 126.6, 11, 9.4, "none", 1, stroke=c, sw=.8), lab(153.1, 134.2, "AT", 7.4, c, 8, NARROW, "700"))


def _stars(k):
    b, dk = "#4aa8dc", "#26303c"
    s = f'<g transform="rotate(-13 40 80)">{lab(43, 90, "Stars", 27, b, 58, "Brush Script MT,Marker Felt,cursive", "700", style="italic", stroke=dk, sw=2)}</g>'
    return s + star(56, 91, 10, WHITE, .44, -60, stroke=dk, sw=1.5) + path("M14 98C26 94 38 91 48 90L46 94C36 95 26 98 16 102Z", b, stroke=dk, sw=1) + rect(73, 126, 11.6, 12.4, "#1f78b8") + path("M78.8 128V134.6M76.6 130.4H81M76 136.4H81.6", "none", stroke=WHITE, sw=1.1)


_plain("Oklahoma City University", _stars, (82, 281), (("Oklahoma City University", 88, 228, 137.6, 13, "#1f78b8", "caps", "700"),
                                                         ))


@ok("Oklahoma Military Academy Alumni")
def oma(k):
    b, y = "#1f9ad6", "#f0c21c"
    frame(k, b)
    split(k, (15, 114), (184, 285), 53, 61, b)
    s = ellipse(0, 0, 27, 38.6, INK) + '<ellipse cx="0" cy="0" rx="25" ry="36.4" fill="none" stroke="#f0c21c" stroke-width="1"/>' + ellipse(0, 0, 18.4, 28, y) + ellipse(0, 0, 17, 26.4, "#1d1a10")
    top = [(-19, -21, -44, "M"), (-13, -27.4, -30, "I"), (-7, -31, -16, "L"), (0, -32.4, 0, "I"), (7, -31, 16, "T"), (13, -27.4, 30, "A"), (18, -22, 42, "R"), (21, -15.6, 56, "Y")]
    s += "".join(g(text(0, 1.6, c, 6.4, y, "800"), x, yy, rotate=a) for x, yy, a, c in top)
    left = "OKLAHOMA"
    right = "ACADEMY"
    s += "".join(g(text(0, 1.8, c, 5.2, y, "800"), round(-21.6 * math.cos(math.radians(a)), 1), round(-32 * math.sin(math.radians(a)), 1), rotate=-90 + a * .8) for c, a in zip(left[::-1], range(14, -90, -12)))
    s += "".join(g(text(0, 1.8, c, 5.2, y, "800"), round(21.6 * math.cos(math.radians(a)), 1), round(-32 * math.sin(math.radians(a)), 1), rotate=90 - a * .8) for c, a in zip(right, range(8, -90, -13)))
    s += path("M-11 -4H11V8C11 15 5 18 0 21C-5 18 -11 15 -11 8Z", y, stroke=INK, sw=1) + path("M-8 -1L8 14M8 -1L-8 14", "none", stroke=INK, sw=2.4) + circle(0, 6.4, 3, y, stroke=INK, sw=1.2)
    s += path("M-6 -6C-8 -14 -3 -20 3 -19C8 -18 9 -13 7 -9L3 -10L4 -6Z", y, stroke=INK, sw=.8) + path("M-7 -16C-4 -22 5 -23 10 -17", "none", stroke=y, sw=2.4)
    k.add(g(s, 149.5, 85, .97))
    tag(k, "O.M.A. ALUMNI", b, 137, 14, 75, 226, SLAB, "800")


@ok("Oklahoma Panhandle State University")
def opsu(k):
    b, r = "#17357e", "#c4202c"
    panel(k, WHITE, rect(73, 0, 230, 150, b), edge="#a9b2c9")
    holes(k)
    head(k, WHITE, 77, 223)
    stickers(k, r, "#f0c0c4")
    d = "M12 0H62C74 0 78 10 74 22C70 36 62 42 48 42H32L28 52H36L33 60H0L3 52H9L22 10H9Z"
    s = path(d, WHITE, stroke=b, sw=8, join="round") + path(d, WHITE, stroke=WHITE, sw=4.6, join="round") + path(d, r, stroke=b, sw=1.4) + path("M30 11H62L61 24C58 28 54 26 51 28.6C47 28 44 27 42 24.6L43 15.6H29Z", WHITE)
    k.add(g(s, 28, 51, 1.0))
    num(k, 116, 280, 5, 51, 61, WHITE)
    tag(k, "OKLAHOMA", WHITE, 122.6, 6, 120, 176, FUT, "500")
    tag(k, "PANHANDLE STATE", WHITE, 132.6, 11.4, 78, 220, FUT, "800")
    tag(k, "UNIVERSITY", WHITE, 139.6, 6, 116, 181, FUT, "500")


@ok("Oklahoma Wesleyan College")
def okwu(k):
    b = "#3a9ad0"
    frame(k)
    border(k, INK, 3)
    split(k, (20, 117), (182, 280), 53, 61)
    s = path("M-18 34C-18 0 -12 -14 0 -14C12 -14 18 0 18 34", "none", stroke="#c9ccd2", sw=1, opacity=.9)
    s += path("M0 -7V-13M-10 5C-9 -3 -5 -7 0 -7C5 -7 9 -3 10 5Z", b, stroke=b, sw=1) + rect(-12, 5, 24, 3, b) + rect(-11, 9, 22, 14, WHITE, stroke=b, sw=1.4) + "".join(rect(x, 11.4, 4, 9.6, b, 1.8) for x in (-8.6, -2, 4.6))
    s += rect(-14, 23, 28, 3, b) + rect(-13, 27, 26, 16, WHITE, stroke=b, sw=1.4) + "".join(path(f"M{x} 43V33a2.6 2.6 0 0 1 5.2 0V43Z", b) for x in (-10, -2.6, 4.8)) + path("M-14 9L-14 5M14 9V5", "none", stroke=b, sw=1.4)
    k.add(g(s, 150, 60, 1.0), rect(127.6, 100.4, 45, 17.6, INK))
    k.over(lab(150, 115, "OWU", 17, WHITE, 38, OLDSERIF, "500"))
    small(k, "Wesleyan University", 80, 220, 134.4, 14.6, INK)


@ok("Oral Roberts University")
def oru(k):
    n = "#1a2c4e"
    c = "#a9b4c9"
    sky = path("M0 118H12V104C16 100 28 100 30 104V118H36V106H52V122H60V112H72V122H94V104H112V118H120V108H136V122H150C160 116 176 113 192 113C208 113 224 116 234 122V126H238V112L242 100L246 112V126H254V108L258 98L262 108V126H274V116H292V126H300V150H0Z", c)
    sky += path("M48 150C52 134 52 118 53 96L55 82L57 96C58 118 58 134 62 150Z", c) + path("M36 120C44 126 50 126 55 118C60 126 66 126 74 120L62 130H48Z", "#8d9ab4") + "".join(rect(x, 124, 2.4, 14, "#dfe4ec") for x in range(152, 234, 6)) + "".join(rect(x, 107 + j * 4, 13, 1.6, "#c9d1df") for x in (96, 121.6) for j in range(4))
    frame(k, INK, "#e4e6ea", "".join(ellipse((i * 77) % 300, (i * 29) % 110, 24, 10, WHITE, .35) for i in range(20)), sky, edge="#c9cdd6")
    k.add(lab(49, 83.4, "ORU", 24, n, 60, WIDE, "900", style="italic", stroke=WHITE, sw=1.4), g(va.eagle_head(n, "#e8c878", "#b8924a", "#e0b04a", n), 52, 93, .34))
    num(k, 85, 285, 6, 40, 62)
    tag(k, "ORAL ROBERTS UNIVERSITY", n, 137, 8.8, 73, 227, WIDE, "900", "italic")


def _rogers(k):
    return g(ar._lion_head("#c4202c", "#17161a"), 197, 14, -.66, .8)


@ok("Rogers State University")
def rogers(k):
    r = "#c4242e"
    panel(k, WHITE)
    holes(k)
    head(k)
    stickers(k, WHITE, INK, edge=INK)
    k.add(_rogers(k))
    num(k, 86, 283, 6, 47, 61)
    tag(k, "ROGERS STATE", r, 127, 17, 77, 224, OLDSERIF, "800")
    tag(k, "UNIVERSITY", "#22456e", 138.4, 9.6, 90, 210, OLDSERIF, "700")


@ok("Rose State College")
def rose(k):
    o = "#f0a83a"
    frame(k, o, "#1f3f9c", sticker=WHITE, sink="#f0c98a", hole="#5a72b8", edge="#6a80c0")
    for i, (t, w) in enumerate((("ROSE", 49), ("STATE", 49), ("COLLEGE", 50))):
        k.over(lab(49, 68 + i * 24, t, 28, WHITE, w, NARROW, "500"))
    num(k, 85, 285, 6, 49, 62, WHITE)
    tag(k, "ROSE STATE COLLEGE", o, 140, 20, 78, 224, NARROW, "600")


def _seminole(k):
    b, r = "#1f86c4", "#a01f2c"
    s = poly([(-7, -22), (11, -14), (-5, -6)], r) + poly([(16, -10), (28, 2), (12, 12)], r) + poly([(-14, 8), (4, 16), (-12, 22)], r) + path("M-12 -14L14 -17L17 14L-9 17Z", b)
    s += lab(-3, 7, "S", 18, WHITE, 10, OLDSERIF, "800") + lab(6.4, 11, "C", 17, WHITE, 10, OLDSERIF, "800")
    return g(s, 30, 82)


@ok("Seminole State College")
def seminole(k):
    b = "#1f86c4"
    frame(k)
    k.add(_seminole(k))
    num(k, 73, 272, 6, 51, 61)
    tag(k, "SEMINOLE", b, 136.6, 10, 70, 128, WIDE, "900", "italic")
    tag(k, "COLLEGE", b, 136.6, 10, 176, 227, WIDE, "900", "italic")
    k.over(f'<g transform="rotate(-9 152 131)">{lab(152, 136, "State", 19, WHITE, 42, "Brush Script MT,Segoe Script,cursive", "700", stroke=b, sw=1.6)}</g>')


def _se(x, y, s, c="#f0dc2c", o=INK):
    return g(va.word("S", 0, 0, 14, 19, c, o, 4.4, 1.2) + va.word("E", 12, 8, 14, 17, c, o, 4.4, 1.2), x, y, s)


@ok("Southeastern Oklahoma State University")
def southeastern(k):
    b, y = "#17317e", "#f0d81c"
    panel(k, WHITE, rect(0, 0, 300, 39.6, y), rect(0, 0, 300, 36.8, b), rect(0, 112, 300, 40, y), rect(0, 114.8, 300, 40, b), edge="#a9b0cc")
    holes(k, "#5a6ea8")
    head(k, WHITE)
    stickers(k)
    split(k, (18, 115), (184, 281), 45, 61)
    k.add(ellipse(149.6, 76, 26, 17, INK), ellipse(149.6, 76, 24.6, 15.6, y), ellipse(149.6, 76, 22.6, 13.6, b), _se(137.6, 64.4, .92, WHITE))
    k.over(_se(26, 118, .82), _se(252, 118, .82))
    tag(k, "SOUTHEASTERN OKLAHOMA STATE UNIVERSITY", WHITE, 133.4, 12.6, 76, 224, "'Times New Roman',serif", "500")


def _storm(k):
    c = "#6a1a28"
    return lab(43, 74, "CRIMSON", 8.4, c, 42, WIDE, "900") + va.word("STORM", 20, 76.6, 47, 16.4, c, INK, 4, .5)


_plain("Southern Nazarene University", _storm, (76, 274), (("SOUTHERN NAZARENE UNIV", 73, 227, 134.6, 13, INK, SLAB, "800"),), 51, 61, rule=2.4)


@ok("Southwestern Christian University")
def swcu(k):
    b = "#1f86c8"
    panel(k, WHITE, rect(0, 0, 300, 41, INK), rect(0, 0, 300, 37, b), rect(0, 108.6, 300, 42, INK), rect(0, 112.4, 300, 40, b), edge="#8fb8d8")
    holes(k, "#5a9ac8")
    head(k, WHITE)
    stickers(k)
    k.add(g(va.eagle_head("#241a1c", WHITE, "#a9786c", "#e0602c", None), 44, 66, .58))
    k.add(rect(10, 80, 68, 19, "#5a5f66", 2, stroke=INK, sw=1.2), lab(44, 90.4, "SOUTHWESTERN", 10.6, WHITE, 63, NARROW, "900", stroke=INK, sw=.8), lab(44, 97.4, "CHRISTIAN UNIVERSITY", 6.4, "#e8c0b0", 60, NARROW, "900"))
    num(k, 81, 287, 6, 44, 62)
    for x in (39, 261):
        k.over(ellipse(x, 129.6, 16, 8.4, "none") + f'<ellipse cx="{x}" cy="129.6" rx="16" ry="8.4" fill="none" stroke="#ffffff" stroke-width="1.1"/>' + path(f"M{x - 1} 119V140M{x - 8} 126H{x + 6}", "none", stroke=WHITE, sw=1.3) + text(x + 7, 134, "SCU", 5, WHITE, "500", style="italic"))
    tag(k, "SOUTHWESTERN CHRISTIAN UNIV", WHITE, 134.6, 14, 76, 224, NARROW, "500")


def _swosu(k):
    n = "#1f5aa8"
    s = path("M22 84C18 88 18 96 21 101H34L36 90ZM68 84C72 88 72 96 69 101H56L54 90Z", "#c3c9d2", stroke=n, sw=1.3, join="round") + g(va.bulldog_face(), 45, 74, .52)
    return s + va.word("SWOSU", 15, 97.6, 60, 12, n, WHITE, 3, .9, skew=14, edge2=n, ew2=.7, foot=False)


_plain("Southwestern Oklahoma State University", _swosu, (87, 284), (("Southwestern Oklahoma State University", 75, 225, 134, 7.6, "#2a5a9c", SANS, "800", "italic"),))


def _uco(k):
    n, y, b = "#17305c", "#d9b52c", "#7f9dcb"
    s = g(alc.horse(b, n, "#a9bfe0", "#6f8fc0"), 60, 40, -.56, .6)
    for c, x, yy, w, h, sz in (("U", 26, 80, 16, 24, 5), ("O", 60, 80, 16, 24, 5), ("C", 41, 73, 20, 40, 6.4)):
        s += va.word(c, x, yy, w, h, n, y, sz, 1.4, foot=False, edge2=n, ew2=.9)
    return s


_plain("University of Central Oklahoma", _uco, (84, 284), (("UNIVERSITY OF CENTRAL OKLAHOMA", 73, 232, 138, 9.6, "#17305c", HUMAN, "700"),), 48, 61,
       before=lambda k: (path("M0 110C60 120 150 126 300 124V150H0Z", "#fcd012"), path("M160 124C210 126 260 126 300 124", "none", stroke="#a9adb4", sw=.8)))


@ok("University of Science and Arts of Oklahoma")
def usao(k):
    c = "#0f5a2c"
    panel(k, WHITE, rect(0, 0, 300, 37.4, c), edge="#a9c0b0")
    holes(k)
    head(k, WHITE)
    k.add(ring(43, 82, 31, c, "UNIVERSITY of SCIENCE and ARTS of OKLAHOMA", "1908", size=5.8, inner=.66, spans=(290, 28), sw=1.3))
    k.add(g(circle(0, 0, 17, c) + path("M0 -12V11M-9 -7H9M-9 -7L-13 2H-5ZM9 -7L5 2H13ZM-6 11H6", "none", stroke=WHITE, sw=1.5, join="round") + circle(0, -12, 1.8, WHITE) + path("M-14 2.4C-12 5.4 -6 5.4 -4 2.4ZM4 2.4C6 5.4 12 5.4 14 2.4Z", WHITE), 43, 82))
    num(k, 80, 288, 6, 50, 61)
    k.over(path("M118 118C114 126 118 130 124 125L132 117M127 124C126 128 130 129 134 125C138 121 140 117 146 117C150 117 142 122 146 125C147 128 140 130 136 129M146 130C152 128 160 119 164 116L158 130M152 125H162M170 117C164 120 162 129 168 129C176 129 182 118 176 116.6C174 116 172 116 170 117Z"
                , "none", stroke=c, sw=2.3, cap="round", join="round"), line(75, 132, 226, 132, c, .9))
    small(k, "University of Science & Arts", 79, 222, 140, 9.6, c, "500", low=.84)


@ok("University of Tulsa")
def tulsa(k):
    b, y = "#1fa4e0", "#e0bc3a"
    frame(k)
    d = "M0 0H46V18H41V68L32 78H14L5 68V18H0Z"
    s = path(d, y, stroke=y, sw=5, join="round") + path(d, b, stroke=WHITE, sw=2) + path("M7 7H39V14H27V54H33V60H13V54H19V14H7Z", "none", stroke=WHITE, sw=1.7) + path("M12.4 20V64L17.4 70H28.6L33.6 64V20", "none", stroke=WHITE, sw=1.5)
    k.add(g(s, 17, 46, 1.0))
    num(k, 77, 278, 6, 49, 61)
    k.over(rect(73, 123.4, 153, 15.4, b, stroke="#d9e8f0", sw=.8), rect(76.6, 126, 9.6, 10, y), rect(79, 128.4, 4.8, 5.2, b), rect(212.8, 126, 9.6, 10, y), rect(215.2, 128.4, 4.8, 5.2, b))
    tag(k, "THE UNIVERSITY OF TULSA", WHITE, 135.4, 12, 92, 208, NARROW, "800")


def _west_point(k):
    r, dk = "#c4303c", "#3a2c24"
    s = path("M-20 4C-28 0 -32 4 -34 9L-28 10L-31 16C-26 18 -22 16 -20 12ZM20 4C28 0 32 4 34 9L28 10L31 16C26 18 22 16 20 12Z", r, stroke=dk, sw=.7, join="round") + path("M-28 6L-22 10M28 6L22 10", "none", stroke=WHITE, sw=1)
    for d in (1, -1):
        s += g(path("M3 -10C8 -18 18 -24 30 -25C28 -20 25 -17 21 -14C18 -9 11 -4 4 -3Z", "#c9bfae", stroke=dk, sw=.8, join="round") + path("M8 -11C14 -17 20 -20 27 -22M8 -7C13 -11 18 -14 22 -16", "none", stroke=dk, sw=.6), 0, 0, d, 1)
    s += path("M-4 0C-6 -8 -4 -15 1 -17C5 -17 7 -14 6 -11L10 -10L5.6 -8L5 0Z", "#efe8da", stroke=dk, sw=.8) + path("M6 -13L10.4 -10.6L5.8 -9.4Z", "#e0a82c") + circle(3.4, -13.4, .7, dk)
    s += path("M-20 0C-12 2 -6 2 0 -1C6 2 12 2 20 0V10C20 22 10 30 0 36C-10 30 -20 22 -20 10Z", WHITE, stroke=dk, sw=1)
    cid = k.id("arms")
    k.defs.append(f'<clipPath id="{cid}"><path d="M-20 0C-12 2 -6 2 0 -1C6 2 12 2 20 0V10C20 22 10 30 0 36C-10 30 -20 22 -20 10Z"/></clipPath>')
    s += f'<g clip-path="url(#{cid})">' + "".join(rect(x, 9, 3.4, 30, "#d8303a") for x in (-19, -12, -5, 2, 9, 16)) + rect(-21, -2, 42, 11.6, "#2a62b0") + "</g>"
    s += path("M-9 16C-10 8 -4 3 2 4C9 5 11 11 9 16L6 15L7 22H3L2 17L-2 19L-4 24L-8 22Z", "#e8b83a", stroke=dk, sw=.9, join="round") + path("M-10 9C-6 0 6 -1 12 6", "none", stroke="#c98a1c", sw=2.4) + path("M-16 20L-6 14", "none", stroke="#b9bdc4", sw=1.6)
    return g(s, 48, 74, .96)


_plain("West Point", _west_point, (84, 283), (("1802 WEST POINT 2002", 68, 229, 134.6, 14, INK, OLDSERIF, "800"),), 52, 61, rule=4)


@ok("Western Oklahoma State College")
def western(k):
    y, gr = "#fdb515", "#2f7a34"
    frame(k, INK, WHITE, rect(0, 119, 300, 32, y))
    k.add(circle(48, 74, 31, gr), va.word("W", 26, 59, 44, 34, y, WHITE, 9, 1.3))
    num(k, 86, 284, 6, 44, 62)
    tag(k, "WESTERN OKLAHOMA STATE COLLEGE", INK, 138.4, 14.6, 76, 224, NARROW, "900")


# ------------------------------------------------------------- high schools with full-colour panels

@ok("Broken Arrow Public Schools")
def broken_arrow(k):
    gd = "#c4ab6a"
    panel(k, "#201e1f", edge="#5a5658", box=(3.6, 3.6, 296.4, 146.4))
    holes(k, "#6a6668", 13.6, 138)
    head(k, WHITE, 73, 225, 12)
    stickers(k, WHITE, "#3a3638", y=11.4, x0=15, x1=253.6, w=28.6, h=18.4)
    k.add(text(43, 104, "B", 78, gd, "700", "'Bodoni 72',Didot,'Times New Roman',serif"))
    a = path("M20 128L53 90L56 93L24 130Z", gd, stroke="#201e1f", sw=1.2) + path("M17 122L22 118L32 119L25 127L26 133L20 134L19 128Z", gd, stroke="#201e1f", sw=.9) + path("M50 86L70 112L66 115L46 90Z", gd, stroke="#201e1f", sw=1.2) + path("M62 116L73 108L76 131Z", gd, stroke="#201e1f", sw=1)
    k.add(a)
    num(k, 79, 284, 6, 50, 65, WHITE)
    tag(k, "BROKEN ARROW PUBLIC", gd, 140.4, 10, 95, 211, SANS, "400")
