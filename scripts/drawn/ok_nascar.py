"""Oklahoma's NASCAR plates: the shared checkered-flag base and one driver panel
each. Signatures are plain flourishes and team or sponsor marks are left out."""

import math

from kit import SANS, circle, ellipse, g, line, path, rect
from lettering import lab
from ok import INK, holes, num, ok, panel

WHITE = "#ffffff"
SERIFY = "'Times New Roman',Garamond,serif"
HEAVY = "'Arial Black','Helvetica Neue',Arial,sans-serif"


def _flag():
    """A grey checkered flag rippling across the right of the plate."""
    def at(u, v):
        return 104 + u * 33 + 12 * math.sin(v * 1.05 + .4) - v * 5, -6 + v * 30 + 7 * math.sin(u * 1.1 + .6)
    out = ""
    for u in range(6):
        for v in range(-1, 6):
            if (u + v) % 2 == 0:
                a, b, c, d = at(u, v), at(u + 1, v), at(u + 1, v + 1), at(u, v + 1)
                p, q, r, s = at(u + .5, v), at(u + 1, v + .5), at(u + .5, v + 1), at(u, v + .5)
                f = lambda m, x, y: (2 * m[0] - (x[0] + y[0]) / 2, 2 * m[1] - (x[1] + y[1]) / 2)
                qs = [f(p, a, b), b, f(q, b, c), c, f(r, c, d), d, f(s, d, a), a]
                out += path(f"M{a[0]:.1f} {a[1]:.1f}" + "".join(f"Q{qs[i][0]:.1f} {qs[i][1]:.1f} {qs[i + 1][0]:.1f} {qs[i + 1][1]:.1f}" for i in range(0, 8, 2)) + "Z", "#a3a4a8", round(min(1, .14 + u * .2), 2))
    return out


def _bars(x, y, w, h=16, first="#f2c21c"):
    """Slanted colour bars and the word NASCAR in plain italic capitals."""
    s, n = "", w * .27
    for i, c in enumerate(("#f7d86a", first, "#ee8a1c", "#d8242c", "#a81c5a")):
        x0 = x + i * n / 5
        s += path(f"M{x0 + 3:.1f} {y}h{n / 5 - .7:.1f}l-3 {h}h{-n / 5 + .7:.1f}Z", c)
    return s + path(f"M{x + n + 3:.1f} {y}H{x + w}L{x + w - 3} {y + h}H{x + n:.1f}Z", "#2a86c8") + lab(x + n + (w - n) / 2 + .6, y + h * .84, "NASCAR", h * .96, WHITE, w - n - 6, HEAVY, "900", style="italic")


def _base(k, ink=INK, art="", first="#f2c21c", logo=True):
    panel(k, k.lin([(0, "#f7f7f8"), (1, "#fdfdfd")], 0, 0, 1, 0), _flag(), art, edge="#b4b6bc")
    holes(k, "#8a8c92", 16.4, 134, 63, 236)
    k.over(lab(154, 32.6, "OKLAHOMA", 25, ink, 131, SERIFY, "700"))
    for y, t in ((18, "MONTH"), (119.6, "YEAR")):
        k.over(rect(250, y, 30, 11, "#b04aa4"), lab(265, y + 8.4, t, 8, WHITE, 24 if t == "MONTH" else 19, SANS, "500"))
    num(k, 113, 244, 4, 48, 63)
    if logo:
        k.over(_bars(113, 121, 73, first=first))


def flourish(x, y, w, c, seed=0):
    """A signature-like flourish; nobody's signature."""
    s = w / 60
    d = (f"M0 6C4 -8 10 -8 8 4C7 10 3 8 6 2C10 -4 14 -2 14 4C18 -4 21 -2 21 4C24 -6 30 -8 29 2C33 -4 36 0 36 4C42 -6 48 -4 46 3C50 0 55 0 {60} -3",
         "M0 0C8 -10 14 -6 8 4C4 12 -2 8 6 0C14 -8 20 -8 18 2C24 -8 28 -4 26 4C34 -10 40 -8 34 4C40 0 48 2 60 -6M10 8C26 4 40 6 54 2",
         "M4 8C2 -4 10 -12 14 -6C16 0 8 6 4 4M16 4C20 -4 24 -4 24 4C28 -2 32 -2 32 4M34 -8C32 0 34 6 40 2C44 -4 48 -2 48 3C52 0 56 0 60 2")[seed % 3]
    return g(path(d, "none", stroke=c, sw=round(1.3 / s, 2), cap="round", join="round"), x, y, round(s, 3))


def digits(n, cx, base, size, fill, edges, w=None):
    """A slanted race number, outlined twice."""
    out = ""
    for c, sw in edges:
        out += lab(cx, base, n, size, c, w, HEAVY, "900", style="italic", stroke=c, sw=sw)
    return out + lab(cx, base, n, size, fill, w, HEAVY, "900", style="italic")


def driver(name, n, fill, edges, bg, stripe=(), sig=WHITE, seed=0, size=42, w=60, base=74, ink=INK, art="", x1=78, first="#f2c21c", sy=94, label=None):
    @ok(name)
    def fn(k):
        side = rect(0, 0, x1, 150, bg(k) if callable(bg) else bg) + (art(k) if callable(art) else art)
        x = x1
        for c, wd in stripe:
            side += rect(x, 0, wd, 150, c)
            x += wd
        side += digits(n, 42, base + 3, round(size * 1.2, 1), fill, edges, w)
        side += lab(42, sy + 6, label, 9, sig, 62, "'Arial Narrow',Arial,sans-serif", "700", style="italic") if label else flourish(14, sy, 56, sig, seed)
        _base(k, ink, side, first)
    return fn


B = "#111114"
driver("NASCAR 3: Dale Earnhardt", "3", WHITE, (("#d8202c", 6),), B, (("#d8202c", 7),), size=62, w=58, base=88, sy=100, label="Dale Earnhardt")
driver("NASCAR 5: Mark Martin", "5", "#f5a21c", ((WHITE, 3), (B, 1.4)), B, (("#d9dc1c", 6),), seed=0, size=64, w=44, base=82, sy=106)
driver("NASCAR 6: David Ragan", "6", "#f2a61c", (("#f7d88a", 5.6), (B, 3.4)), "#3a1712", (("#f2a61c", 2.4),), seed=1, size=62, w=46, base=78, sy=100, sig="#f0e4d8",
       art=path("M10 0C30 30 60 30 78 12M8 20C30 50 70 40 78 34M60 70C76 90 74 120 40 150M8 108C30 120 60 128 78 150M8 122C26 128 40 136 52 150", "none", stroke="#e89a1c", sw=1.8))
driver("NASCAR 11: Denny Hamlin", "11", WHITE, (("#5a2a8a", 5), (B, 2)), B, (("#f07a1c", 6),), seed=0, size=52, w=52, base=81, sy=106)
driver("NASCAR 14: Tony Stewart", "14", WHITE, ((B, 5),), "#dc2028", (("#a81820", 1),), sig=B, seed=2, size=54, w=62, base=84, sy=110,
       art=path("M8 100L22 78L18 92L30 80V118L8 126ZM50 0L38 28L46 24L34 42L60 26L52 30L64 8L58 12L62 0Z", B) + path("M50 0L40 26L48 22L38 38", "none", stroke=WHITE, sw=1.1))
driver("NASCAR 16: Greg Biffle", "16", "#dc2430", ((WHITE, 4),), B, (("#d9c01c", 7),), seed=1, size=44, w=58, base=74, sy=102)
driver("NASCAR 17: Matt Kenseth", "17", WHITE, ((B, 5),), "#17121c", (("#e8c21c", 1.6), ("#5a3a9a", 2)), seed=2, size=52, w=58, base=82, sy=108,
       art=path("M0 14L80 4V22L0 34ZM0 42L80 28V50L0 66ZM0 74L80 58V84L0 92Z", "#6a4ab4") + path("M0 12L80 2M0 37L80 25M0 70L80 54M0 95L80 87", "none", stroke="#e8c21c", sw=1.3))
driver("NASCAR 18: Kyle Busch", "18", WHITE, ((B, 6),), "#f7c81c", (("#b4b6ba", 7),), sig=B, seed=1, size=54, w=62, base=84, sy=108)
driver("NASCAR 20: Joey Logano", "20", WHITE, ((B, 6),), "#f58a1f", (), sig=B, seed=1, size=46, w=66, base=76, sy=106,
       art=path("M78 0L68 150H78Z", B) + path("M74 0C76 40 70 90 62 150", "none", stroke=WHITE, sw=1.6))
driver("NASCAR 24: Jeff Gordon", "24", "#f7ee1c", ((B, 6),), lambda k: k.lin([(0, "#e0202c"), (.6, "#d01c28"), (1, "#1a0a0c")], 0, 0, 1, 0), (("#8a8c92", 3),), sig="#e8c81c", seed=0, size=48, w=64, base=74, sy=98)
driver("NASCAR 29: Kevin Harvick", "29", WHITE, (("#d8202c", 6),), B, (("#d8202c", 6),), size=50, w=60, base=86, sy=98, ink="#dc2430", label="Kevin Harvick")
driver("NASCAR 31: Jeff Burton", "31", "#dc2430", ((WHITE, 4), (B, 1.6)), B, (("#e8c21c", 2.6), ("#dc2430", 3.4)), sig="#e8c21c", seed=1, size=50, w=62, base=80, sy=104)
driver("NASCAR 39: Ryan Newman", "39", WHITE, (("#d9ac2c", 6), (B, 2)), B, (("#f2c21c", 7),), seed=2, size=48, w=60, base=72, sy=100)
driver("NASCAR 42: Juan Pablo Montoya", "42", WHITE, (("#a8141c", 3),), "#dc1f28", ((WHITE, 2), ("#dc1f28", 2)), seed=1, size=46, w=60, base=82, sy=102, ink="#dc2430", first="#1a1a1c", sig="#f0c4c8")
driver("NASCAR 48: Jimmie Johnson", "48", WHITE, ((B, 5),), "#1f56b0", (("#c4c6ca", 7),), seed=0, size=52, w=60, base=84, sy=106, ink="#1f56b0")
driver("NASCAR 88: Dale Earnhardt Jr.", "88", "#dc2430", ((B, 6), (WHITE, 1.6)), "#b9bbc0", ((WHITE, 2), ("#1f9a3a", 2.4)), sig=B, seed=0, size=48, w=60, base=76, sy=98, ink="#1f9a3a",
       art=path("M0 150V112L16 136L14 100L36 132L44 104L52 128L78 92V150Z", "#5ac43a") + path("M0 150V132L20 146L30 128L44 148L60 120L58 140L78 112V150Z", "#1f8a34") + path("M4 112L18 140M40 110L36 140M74 100L60 134", "none", stroke=WHITE, sw=1.6))
driver("NASCAR 99: Carl Edwards", "99", WHITE, ((B, 6),), "#f4f4f6", (), seed=1, size=50, w=66, base=80, sy=104, ink="#4a8ad0",
       art=path("M0 0H78L56 150H22L0 24Z", "#3f7fcc") + path("M78 0L56 150M0 24L22 150", "none", stroke="#c8cacf", sw=1.6))


def stock_car(body, stripe, dk="#17181c", n=""):
    """A stock car from its front corner, heading left; 100 wide, 46 tall."""
    out = ellipse(52, 43, 50, 4, "#000000", .3) + path("M2 30C0 24 4 20 12 18L30 13C36 5 44 1 56 0L74 1C84 3 90 9 93 14L99 18V32L92 39H8Z", body, stroke=dk, sw=.9, join="round")
    out += path("M33 13C39 6 45 3 56 2.4L60 13C50 14 41 14 33 13ZM63 2.6L74 3.4C81 5 86 9 89 14L66 13.4Z", "#2a3a4c", stroke=dk, sw=.7, join="round") + path("M4 31L58 28L99 22V28L58 35L6 38Z", stripe) + path("M4 20C10 17 22 16 32 14C24 19 14 23 4 24Z", WHITE, .35)
    out += path("M4 35H34V39H7Z", dk) + path("M5 23L14 21L13 25L5 27ZM30 21L38 19L37 24L30 25Z", "#f4f6f8", stroke=dk, sw=.5)
    for x, r in ((48, 7.6), (86, 6.4)):
        out += ellipse(x, 36, r * .78, r, dk) + ellipse(x, 36, r * .42, r * .6, "#8f949c")
    return out + (lab(72, 27, n, 13, WHITE, 14, HEAVY, "900", style="italic", stroke=dk, sw=1.4) if n else "")


@ok("NASCAR")
def nascar(k):
    sky = k.lin([(0, "#8ab8d8"), (.25, "#cfe4ec"), (.34, "#a9b48a"), (.42, "#8a9a72"), (.44, "#a9a592"), (1, "#8f8c80")])
    wall = path("M0 66C60 50 160 40 300 24V34C180 48 80 60 0 78Z", "#e4e6e2") + path("M0 78C80 60 180 48 300 34V38C180 52 80 66 0 84Z", "#6a6c66") + "".join(line(x, 0, x, 60 - x * .1, "#9aa8ac", .5) for x in range(12, 290, 14))
    track = "".join(path(f"M{(i * 53) % 280} {86 + (i * 17) % 60}h{16 + (i * 7) % 24}", "none", stroke=("#a4a194", "#7c7a6e")[i % 2], sw=.7, opacity=.6) for i in range(60)) + path("M0 150C90 128 200 112 300 104", "none", stroke="#f0eee4", sw=1.6)
    cars = g(stock_car("#c8242c", "#e8c21c"), 196, 22, .74, .56) + g(stock_car("#6ab82c", WHITE), 120, 24, 1.02, .8) + g(stock_car("#2a56a8", "#c8242c"), 6, 46, 1.36, 1.16)
    _base(k, INK, rect(0, 0, 300, 150, sky) + wall + track + cars, logo=False)
    k.over(_bars(93, 121, 104, 18))


@ok("NASCAR Dale Earnhardt Hall of Fame")
def hall(k):
    r = "#dc2430"
    s = rect(0, 0, 73, 150, B) + rect(73, 0, 4.4, 150, WHITE) + rect(75, 0, 4.4, 150, r)
    s += "".join(path(f"M{x + 3} {y}h{w}l-3 8h-{w}Z", r) for x, y, w in ((14, 40, 16), (46, 40, 17), (12, 51, 18), (47, 51, 17), (13, 62, 16), (47, 62, 15)))
    s += circle(40, 41, 4.6, B, stroke=WHITE, sw=.9) + path("M34 48L25 34L21 36L30 54L32 72H48L50 54L59 36L55 34L46 48Z", B, stroke=WHITE, sw=1, join="round") + path("M22 32L20 28M25 31L24 27M58 31L59 27M61 33L63 29", "none", stroke=WHITE, sw=1.2, cap="round")
    s += "".join(rect(18 + i * 5.6, 74 + (j * 4), 5.6, 4, r) for j in range(2) for i in range(8) if (i + j) % 2 == 0)
    s += rect(11, 84, 58, 10, WHITE) + lab(40, 92.2, "HALL OF FAME", 9, r, 54, SERIFY, "800") + flourish(16, 102, 48, WHITE, 1) + lab(40, 117, "2010", 6, WHITE, 13, SANS, "700", style="italic")
    _base(k, INK, s, logo=False)
    k.over(_bars(93, 124, 52, 10), lab(184, 133, "HALL OF FAME", 11.4, "#1f3f8a", 74, HEAVY, "900", style="italic"), lab(160, 141, "CHARLOTTE", 5, "#6a6d74", 50, SANS, "500"))


@ok("NASCAR Richard Petty Historic")
def petty(k):
    b = "#1f56a8"
    s = rect(0, 0, 78, 150, "#5ac8c4") + rect(78, 0, 2, 150, WHITE) + rect(80, 0, 5, 150, "#d8202c") + ellipse(43, 59, 28, 31, WHITE) + ellipse(43, 59, 26, 29, b)
    s += path("M18 47C24 50 32 48 34 44C34 35 40 32 46 34C52 32 58 36 58 44C62 46 66 46 69 43C66 52 56 56 44 55C32 57 22 54 18 47Z", WHITE, stroke=b, sw=.9, join="round") + path("M34 44C42 48 52 48 58 44L58 48C50 51 42 51 34 48Z", b)
    s += path("M34 55C32 60 31 66 34 72C36 79 42 83 47 82C53 80 56 74 57 68C58 62 57 58 57 55Z", WHITE) + path("M32 58H45L43 64H35ZM47 58H58L56 64H49Z", "#102a5c") + path("M45 60H48M46 64L44 70H48M38 74C42 72 48 72 53 74C49 76 42 76 38 74Z", b, stroke=b, sw=.9)
    s += flourish(12, 100, 60, b, 1)
    _base(k, "#2a62b4", s)
