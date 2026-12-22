"""Louisiana's special interest plates, L to W (Louisiana Black Bear to WWOZ
Guardians of the Groove), drawn against the OMV Special Plates Viewer. Team,
school and charity marks are generic: a gold fleur-de-lis, a pelican's head, a
gear wheel, a child at prayer."""

import math

from kit import BLOCK, BRUSH, CONDENSED, OLDSERIF, SANS, SERIF, circle, ellipse, g, line, path, poly, rect, star, text, W
from la import FACE, NAVY, RED, caps, code, la, la_outline, pelican, plain, script, serial, sticker, us_flag, wave_flag, words
from la_college import band, fleur, round_seal
from la_orgs import org, badge, maltese, police_star
from la_special import grass_strip
import shapes as sh


def lighthouse(x, base, h, band_c="#1a1a1a", body="#ffffff", ink="#1a1a1a"):
    w0, w1 = h * .16, h * .1
    out = poly([(x - w0, base), (x + w0, base), (x + w1, base - h), (x - w1, base - h)], body, stroke=ink, sw=1)
    for i in range(1, 5, 2):
        y0, y1 = base - h * i / 5, base - h * (i + 1) / 5
        a0, a1 = w0 - (w0 - w1) * i / 5, w0 - (w0 - w1) * (i + 1) / 5
        out += poly([(x - a0, y0), (x + a0, y0), (x + a1, y1), (x - a1, y1)], band_c)
    out += rect(x - w1 - 1, base - h - 8, 2 * w1 + 2, 8, "#f2e060", stroke=ink, sw=.8)
    out += path(f"M{x - w1 - 2} {base - h - 8} L{x} {base - h - 14} L{x + w1 + 2} {base - h - 8} Z", ink)
    return out


def gear(r=24, c="#e8b830", ink="#1d3a8a", teeth=24):
    pts = []
    for i in range(teeth * 2):
        a = math.pi * i / teeth
        rr = r if i % 2 == 0 else r * .86
        pts.append((round(rr * math.cos(a), 2), round(rr * math.sin(a), 2)))
    out = poly(pts, c, stroke=ink, sw=.8) + circle(0, 0, r * .62, ink) + circle(0, 0, r * .22, c)
    for i in range(6):
        a = math.pi * i / 3
        out += line(round(r * .22 * math.cos(a), 1), round(r * .22 * math.sin(a), 1), round(r * .6 * math.cos(a), 1),
                    round(r * .6 * math.sin(a), 1), c, 2.4)
    return out


def oak(c="#2a6a2a", trunk="#5a3a1a"):
    out = rect(-4, 0, 8, 30, trunk)
    for x, y, r in ((-16, -6, 14), (12, -8, 15), (0, -20, 16), (-6, 2, 12), (16, 4, 10)):
        out += circle(x, y, r, c)
    return out


def figure(c="#1a1a1a"):
    """A standing soldier, 26 wide and 90 tall from the feet at (0, 0)."""
    return (circle(0, -82, 6, c) + path("M-7 -86 C-7 -92 7 -92 7 -86 Z", c) +
            path("M-10 -74 L10 -74 L12 -40 L8 -40 L7 0 L1 0 L0 -36 L-1 0 L-7 0 L-8 -40 L-12 -40 Z", c) +
            line(-12, -70, -16, -36, c, 3))


def cyclist(c="#1a1a1a"):
    return (circle(-12, 0, 10, "none", stroke=c, sw=2) + circle(14, 0, 10, "none", stroke=c, sw=2) +
            path("M-12 0 L0 -2 L8 -16 L-6 -16 Z M0 -2 L14 0", "none", stroke=c, sw=1.8) + circle(4, -34, 4, c) +
            path("M2 -30 L-6 -18 L4 -10 L0 -2 M-6 -18 L8 -20", "none", stroke=c, sw=3, cap="round"))


def child_prayer(c="#c8202a"):
    return (circle(0, -20, 6, c) + path("M-8 -12 C-12 0 -12 12 -10 22 L10 22 C12 12 12 0 8 -12 Z", c) +
            path("M-2 -12 L0 -2 L2 -12", "none", stroke="#ffffff", sw=1.2))


def two_children():
    return (circle(-10, -26, 6, "#c8202a") + path("M-18 -18 L-2 -18 L0 8 L-20 8 Z", "#c8202a") +
            line(-14, 8, -14, 20, "#1a1a1a", 2) + line(-6, 8, -6, 20, "#1a1a1a", 2) +
            circle(12, -26, 6, "#2a6ac8") + path("M4 -18 L20 -18 L22 8 L2 8 Z", "#2a6ac8") +
            line(8, 8, 8, 20, "#1a1a1a", 2) + line(16, 8, 16, 20, "#1a1a1a", 2) + line(-2, -6, 4, -6, "#1a1a1a", 2))


def ribbon_bar_flag(x, y):
    """A battle flag in a frame, generic red field with a blue saltire."""
    return (rect(x, y, 40, 30, "#c8202a", stroke="#3a3a3a", sw=1) +
            path(f"M{x} {y} L{x + 40} {y + 30} M{x + 40} {y} L{x} {y + 30}", "none", stroke="#1d3a8a", sw=6) +
            path(f"M{x} {y} L{x + 40} {y + 30} M{x + 40} {y} L{x} {y + 30}", "none", stroke="#ffffff", sw=.8))


# ------------------------------------------------------------------ plates

@org("Louisiana Black Bear", "BB")
def black_bear(k):
    k.add(g(path(
        "M-22 18 C-24 2 -18 -14 -4 -18 C0 -26 8 -28 12 -22 C18 -24 22 -18 20 -12 C24 -4 24 8 20 18 L14 18 L12 6 "
        "L-6 8 L-8 18 Z", "#3a2a1a") + circle(4, -16, 1.4, "#ffffff"), 46, 82, 1.35),
        grass_strip(10, 40, 112, 30, "#3a6a2a", 12))
    for x, y in ((246, 16), (266, 22), (284, 16)):
        k.add(ellipse(x, y, 4, 3, "#3a3a3a"), "".join(circle(x - 4 + i * 2.6, y - 4, .9, "#3a3a3a") for i in range(4)))
    k.over(text(24, 112, "SAVE", 13, "#1a1a1a", "700", OLDSERIF))
    words(k, "THE LOUISIANA BLACK BEAR", 139, 15, "#1a1a1a", OLDSERIF, "700", .4, x=150, fit=230)


@org("Large Mouth Bass", "LM", face="#e8ecf0")
def bass(k):
    k.add(rect(5, 86, 290, 59, k.lin([(0, "#a8c8e8"), (1, "#5a8ac0")])), line(24, 20, 30, 110, "#6a6a6a", 2),
          g(sh.bass("#5a6a3a", "#e8d8a0", "#3a4a2a"), 0, 40, 1.05))
    words(k, "Bass Angler", 139, 18, "#e8eef6", OLDSERIF, "400", 1, x=165, fit=150)


@org("Louisiana Motor Transport", "MT", face="#c8c8c4", digits="#1a1a1a", cd_fill="#1a1a1a")
def motor_transport(k):
    k.add(path("M14 100 L14 64 C14 56 18 52 26 52 L62 52 C70 52 74 56 74 64 L74 100 Z", "#2a2a2a"),
          rect(22, 60, 44, 16, "#c8c8c4"), rect(18, 84, 52, 6, "#8a8a8a"), circle(26, 104, 7, "#1a1a1a"),
          circle(62, 104, 7, "#1a1a1a"))
    words(k, "THANK A TRUCKER LMTA", 139, 13, "#1a1a1a", SANS, "800", .4, x=165, fit=170)


@org("Louisiana Notary", "NP", n=3, x0=124, x1=246)
def notary(k):
    k.add(g(fleur("#c8a040"), 44, 72, 2.1), circle(44, 74, 7, "#d8d8d8"), rect(250, 12, 34, 24, "#1d3a8a"),
          g(pelican("#ffffff", "#1d3a8a"), 267, 24, .5))
    k.over(text(165, 128, "CIVIL LAW", 15, "#1a1a1a", "400", OLDSERIF, ls=1),
           text(165, 139, "Louisiana Notary", 10, "#1a1a1a", "400", OLDSERIF))


@org("Louisiana Notary Association", "LN", digits="#4a4a2a", cd_fill="#4a4a2a")
def notary_assoc(k):
    k.add(round_seal(44, 74, 26, ink="#8a6a1a", field="#e8d8a8", core=la_outline(30, 64, .7, "#c8a040", "#8a6a1a", .8)))
    words(k, "Civil Law Notary", 139, 17, "#4a4a2a", SANS, "500", 1.4, x=160, fit=160)


@la("Louisiana Nurses Foundation")
def nurses(k):
    k.face = "#ffffff"
    k.over(text(190, 30, "Louisiana", 24, "#c8202a", "400", OLDSERIF))
    k.add(la_outline(8, 26, 2.6, "#2a5ac8", "#1d3a8a", .6), rect(56, 18, 82, 28, "none"),
          path("M24 72 L74 72 M48 50 L48 96", "none", stroke="#c8202a", sw=2.4),
          rect(5, 32, 40, 14, "#2a5ac8"))
    k.over(text(24, 43, "NURSE", 10, "#ffffff", "700", SANS))
    code(k, "NF", 128, 50, 104)
    serial(k, 4, 148, 287, y=106, h=60)
    k.over(text(150, 128, "\u201cCaring for Louisiana\u201d", 16, "#1d3a8a", "400", OLDSERIF),
           text(150, 141, "Louisiana Nurses", 12, "#c8202a", "400", OLDSERIF))
    k.add(rect(4, 4, 292, 142, "none", 9, stroke="#3a3a3a", sw=1.6))


@org("Louisiana Organ Donation", "DL", digits="#1a1a1a", cd_fill="#1a1a1a")
def organ_donation(k):
    k.add(path("M42 108 C24 96 14 86 14 74 C14 64 22 60 30 62 C36 64 40 68 42 72 C44 68 48 64 54 62 C62 60 70 64 70 74 "
               "C70 86 60 96 42 108 Z", "#c8202a"))
    k.over(text(34, 52, "Donate", 9, "#1a1a1a", "400", OLDSERIF, style="italic"),
           text(34, 62, "Life.", 9, "#1a1a1a", "400", OLDSERIF, style="italic"),
           text(46, 126, "Leave a Legacy.", 11, "#1a1a1a", "400", BRUSH))


@la("Louisiana Rotary")
def rotary(k):
    k.face = "#ffffff"
    k.add(rect(5, 5, 290, 140, k.lin([(0, "#2a7ad0"), (.45, "#7ac0f0"), (.5, "#ffffff"), (1, "#ffffff")], 0, 0, 1, 1), 9))
    script(k, RED)
    sticker(k)
    k.add(g(gear(26), 44, 70, 1))
    code(k, "RI", 92, 44, 104)
    serial(k, 4, 118, 287)
    words(k, "Service Above Self", 139, 17, NAVY, SANS, "500", .4, x=165, fit=170)


@org("Louisiana Seafood", "LS", head="#2a6ac8")
def seafood(k):
    k.add(path("M5 108 C40 100 80 116 120 108 C160 100 200 116 240 108 C260 104 280 108 295 106 L295 145 L5 145 Z",
               "#a8d0ec"))
    k.over(text(20, 62, "I", 14, "#1d3a8a", "800", SANS))
    k.add(path("M36 60 C30 54 26 58 28 62 L36 70 L44 62 C46 58 42 54 36 60 Z", "#c8202a"))
    k.over(text(46, 80, "LOUISIANA", 12, "#1d3a8a", "800", OLDSERIF), text(46, 94, "SEAFOOD", 14, "#1d3a8a", "800", OLDSERIF))
    words(k, "LOUISIANASEAFOOD.COM", 139, 9, NAVY, SANS, "700", 1, x=110, fit=150)


@org("Louisiana Special Olympics", n=5, x0=96, digits="#3a3a4a")
def special_olympics(k):
    c = "#c8202a"
    k.add(circle(44, 52, 6, c), path("M44 60 L44 82 M30 50 C36 62 52 62 58 50 M44 82 L34 100 M44 82 L54 100", "none",
                                      stroke=c, sw=4, cap="round"),
          "".join(circle(44 + 24 * math.cos(math.radians(a)), 76 + 24 * math.sin(math.radians(a)), 2.6, c)
                  for a in range(200, 341, 28)))
    words(k, "SPECIAL OLYMPICS", 139, 16, "#3a3a4a", OLDSERIF, "400", 1.6, x=165, fit=170)


def _lsu_champs(design, line1, ball=None):
    @la(design)
    def plate(k):
        k.face = "#3a2a6a"
        k.add(rect(5, 5, 290, 140, k.lin([(0, "#4a3478"), (1, "#2e2058")]), 9))
        script(k, "#f2c020")
        k.add(circle(48, 76, 30, "#f2c020", stroke="#ffffff", sw=1.6), circle(48, 76, 24, "#3a2a6a"),
              star(48, 56, 6, "#f2c020"))
        if ball:
            k.add(circle(48, 82, 8, "#ffffff"), path("M42 78 C46 80 46 86 42 88 M54 78 C50 80 50 86 54 88", "none",
                                                      stroke="#c8202a", sw=.8),
                  line(30, 96, 66, 60, "#c8a040", 3), line(30, 60, 66, 96, "#c8a040", 3))
        k.over(text(48, 72, "NATIONAL", 7.4, "#ffffff", "900", SANS), text(48, 82, line1, 7.4, "#f2c020", "900", SANS))
        serial(k, 5, 92, 287, fill="#ffffff", inner="#3a2a6a")
        k.over(text(165, 140, "LSU", 26, "#f2c020", "900", BLOCK, sx=1.3))
    return plate


_lsu_champs("LSU Baseball National Champs", "CHAMPIONS", ball=True)
_lsu_champs("2019 LSU National Champions", "CHAMPIONS")
_lsu_champs("LSU Women's Basketball", "CHAMPIONS")


@la("Lung Cancer")
def lung_cancer(k):
    k.face = "#2a6ab8"
    k.add(rect(5, 5, 290, 140, k.lin([(0, "#3a7ac8"), (1, "#1d4a98")]), 9))
    k.over(text(150, 34, "Louisiana", 24, "#e8eef6", "500", SANS, ls=1))
    lung = "M0 -22 C-12 -22 -22 -6 -22 10 C-22 20 -14 24 -4 22 L-2 -18 Z"
    k.add(g(path(lung, "none", stroke="#e8eef6", sw=3), 30, 80, 1.1), g(path(lung, "none", stroke="#e8eef6", sw=3), 58, 80,
                                                                     -1.1, sy=1.1))
    code(k, "LU", 100, 44, 104, fill="#e8eef6")
    serial(k, 4, 122, 287, fill="#e8eef6", inner="#2a6ab8")
    k.over(text(150, 140, "Shine a Light on Lung Cancer", 12, "#e8eef6", "500", SANS))


@org("Motorcycle Awareness", "WM")
def motorcycle(k):
    k.add(path("M44 46 L76 78 L44 110 L12 78 Z", "#f2c020", stroke="#1a1a1a", sw=2),
          circle(32, 88, 6, "none", stroke="#1a1a1a", sw=2), circle(56, 88, 6, "none", stroke="#1a1a1a", sw=2),
          path("M32 88 L40 78 L52 78 L56 88 M44 70 L42 78", "none", stroke="#1a1a1a", sw=2.4), circle(44, 66, 3.6, "#1a1a1a"))
    words(k, "Watch for motorcycles", 139, 16, NAVY, SANS, "800", .4, x=165, fit=190, style="italic")


@la("New Orleans Pelicans")
def pelicans(k):
    k.face = "#ffffff"
    band(k, 5, 24, "#1d2a5a")
    band(k, 120, 145, "#1d2a5a", "#c8202a", 3)
    script(k, "#ffffff", y=24, size=30)
    sticker(k, h=10, y=106)
    k.add(g(fleur("#c8a040"), 40, 76, 1.4),
          path("M14 64 C24 54 40 54 52 62 L74 66 L52 70 C42 74 26 74 14 64 Z", "#1d2a5a"), circle(40, 62, 1.6, "#ffffff"))
    serial(k, 5, 86, 287, fill="#c8202a")
    k.over(text(150, 139, "NEW ORLEANS PELICANS", 14, "#ffffff", "800", SANS, ls=.6))


@la("2009 World Champions New Orleans Saints")
def saints(k):
    k.face = "#f4f4f4"
    band(k, 5, 34, "#c8b078")
    k.over(text(165, 28, "LOUISIANA", 20, "#1a1a1a", "500", SANS, ls=1))
    sticker(k)
    k.add(g(fleur("#1a1a1a"), 44, 78, 2.6), g(fleur("#c8b078"), 44, 78, 2.2))
    serial(k, 5, 90, 287, fill="#1a1a1a")
    k.add(rect(112, 124, 34, 18, "#1d2a6a"), rect(146, 124, 22, 18, "#c8202a"))
    k.over(text(64, 139, "WORLD", 16, "#1a1a1a", "900", OLDSERIF, ls=1), text(222, 139, "CHAMPIONS", 16, "#1a1a1a", "900",
                                                                             OLDSERIF, ls=1),
           text(140, 136, "XLIV", 8, "#ffffff", "900", SANS))


@org("Professional Geoscientist", "GO", n=5, x0=104, head="#1a1a1a", digits="#2a2a2a", cd_fill="#2a2a2a")
def geoscientist(k):
    k.add(round_seal(42, 76, 26, ink="#3a3a3a", field="#ffffff", core=la_outline(30, 66, .65, "#ffffff", "#3a3a3a", 1)))
    words(k, "Professional Geoscientist", 139, 13, "#3a3a3a", SANS, "500", .4, x=165, fit=170)


@org("Protect Our Forest", "OF", digits="#1d2a6e", face="#e8e8e8")
def forest(k):
    k.add(g(oak(), 50, 84, 1.2), path("M22 120 L22 40 M14 52 L30 52 M12 64 L32 64 M10 76 L34 76", "none",
                                                   stroke="#1a3a1a", sw=4))
    k.over(text(165, 129, "FORESTRY", 14, "#1a1a1a", "700", OLDSERIF, ls=1),
           text(165, 139, "RENEWABLE\u2022SUSTAINABLE", 7.4, "#1a1a1a", "700", SANS))


@org("Wild Dolphins", "DP", digits="#1a1a1a", cd_fill="#1a1a1a")
def dolphins(k):
    k.add(rect(5, 5, 290, 140, k.lin([(0, "#f8f0d0"), (.55, "#f2b030"), (.75, "#2a6ab8"), (1, "#1a4a98")]), 9),
          g(path("M-30 20 C-24 -4 -6 -22 12 -24 C18 -24 22 -20 20 -14 C10 -12 0 -4 -8 8 L-2 16 L-14 14 Z", "#8a9aa8",
                 stroke="#3a4a58", sw=1) + path("M-4 -18 L2 -28 L6 -18 Z", "#8a9aa8"), 40, 78, 1.2),
          g(path("M-14 10 C-10 -2 0 -8 8 -6 C10 -4 8 0 4 2 L2 10 Z", "#a8b4c0", stroke="#3a4a58", sw=.8), 64, 104, 1))
    script(k, "#1a1a1a")
    words(k, "Protect Wild Dolphins", 139, 13, "#e8eef6", BRUSH, "400", .4, x=165, fit=150)


@org("Quail Forever", "BU", n=3, x0=124, x1=232)
def quail(k):
    k.add(path("M14 120 C16 90 14 60 20 40 L30 40 C26 60 28 90 30 120 Z", "#5a3a1a"), grass_strip(30, 70, 112, 16, "#4a8a3a", 10),
          g(path("M-20 6 C-14 -8 2 -12 14 -8 C20 -14 28 -12 30 -6 L36 -4 L30 0 C26 8 16 12 4 12 C-6 12 -14 10 -20 6 Z",
                 "#8a5a2a", stroke="#3a2a1a", sw=1) +
            path("M-12 0 L-2 -8 L6 -2 L14 -8", "none", stroke="#f2e8d0", sw=1.2), 256, 72, 1.1))
    words(k, "Bring Back The Bobwhite", 139, 15, NAVY, SANS, "500", .4, x=150, fit=190)


@org("Sabine Pass Lighthouse", "SL")
def sabine_pass(k):
    k.add(path("M5 112 C30 96 60 100 90 110 L90 145 L5 145 Z", "#8ac86a"),
          path("M5 116 C40 108 70 118 120 122 L120 145 L5 145 Z", "#5aa8d8"),
          circle(30, 100, 14, "#c8202a", opacity=.8), lighthouse(46, 112, 70))
    k.add(rect(70, 124, 180, 14, "#5aa8d8", 3))
    k.over(text(160, 134, "SAVE THE SABINE PASS LIGHTHOUSE", 8, "#ffffff", "800", SANS))


@org("Seniors Our Heritage", "SO")
def seniors(k):
    k.add(g(oak("#3a8a3a"), 42, 80, 1.35), path("M262 26 C266 22 272 22 276 26 C272 24 266 24 262 26 Z", "#3a3a3a"))
    words(k, "SENIORS-OUR HERITAGE", 139, 15, NAVY, CONDENSED, "700", .6, x=165, fit=170)


@org("Seymore D. Fair", "SF", head=None, digits="#1a1a1a", cd_fill="#1a1a1a")
def seymore(k):
    k.over(text(165, 30, "LOUISIANA", 22, "#c8202a", "900", SANS, ls=1),
           text(165, 40, "IS BETTER WITH", 7, "#c8202a", "800", SANS))
    k.add(g(pelican("#ffffff", "#2a5ac8"), 40, 64, 1.6), rect(24, 82, 34, 26, "#2a5ac8", 4),
          circle(34, 92, 6, "#f2c020"), path("M276 16 C270 26 272 34 278 38 C284 34 286 26 280 16 Z", "#c8202a"))
    k.over(text(34, 95, "ME", 5, "#c8202a", "900", SANS),
           text(165, 140, "drug-free!", 22, "#1a1a1a", "400", BRUSH))


@org("Share The Road", "SB", n=5, x0=104, cd_x=82)
def share_road(k):
    k.add(path("M5 40 L60 40 L60 145 L5 145 Z", "#f2a030"),
          path("M5 140 C20 110 40 96 64 92 L64 112 C44 114 30 126 24 145 Z", "#1a1a1a"),
          path("M18 136 L24 128 M30 122 L38 116 M46 110 L54 106", "none", stroke="#ffffff", sw=2),
          g(cyclist(), 32, 74, .9), la_outline(258, 14, .7, "#f2c020", "#c8a020", .8))
    words(k, "SHARE THE ROAD", 140, 13, NAVY, SANS, "800", 1, x=165, fit=150)


@org("Sons of Confederate Veterans", "CV")
def scv(k):
    k.add(rect(14, 50, 56, 56, "#ffffff", stroke="#3a3a3a", sw=1), ribbon_bar_flag(22, 62))
    k.over(text(42, 58, "CONFEDERATE", 4.4, "#3a3a3a", "800", SANS), text(42, 102, "1896", 6, "#3a3a3a", "800", SANS))
    words(k, "SONS OF CONFEDERATE VETERANS", 139, 12, "#5a5a5a", OLDSERIF, "400", 1, x=165, fit=230)


@org("St. Jude Hospital", "SJ", digits="#1a1a1a", cd_fill="#1a1a1a")
def st_jude(k):
    k.add(g(child_prayer(), 36, 72, 1.2))
    k.over(text(48, 104, "St. Jude Children's", 6.4, "#c8202a", "700", SERIF), text(48, 111, "Research Hospital", 6.4,
                                                                                    "#c8202a", "700", SERIF))
    words(k, "Finding cures. Saving children.", 139, 15, "#c8202a", OLDSERIF, "400", .2, x=165, fit=190, style="italic")


@la("St. Vincent de Paul")
def st_vincent(k):
    k.face = "#ffffff"
    band(k, 5, 30, "#2a6ad0")
    band(k, 122, 145, "#2a6ad0")
    k.over(text(165, 26, "LOUISIANA", 20, "#ffffff", "500", OLDSERIF, ls=1.4))
    sticker(k, h=10, y=108)
    k.add(round_seal(44, 76, 30, ink="#2a6ad0", field="#ffffff"))
    k.over(text(44, 84, "SVdP", 15, "#2a6ad0", "900", SERIF))
    code(k, "SV", 108, 40, 104)
    serial(k, 4, 128, 287, y=110, h=70)
    k.over(text(165, 140, "SERVING IN LOVE", 15, "#ffffff", "700", SANS, ls=1))


@la("Support Our Troops")
def support_troops(k):
    k.face = "#f4f4f6"
    k.add(rect(5, 5, 290, 110, k.lin([(0, "#e8eef6"), (1, "#ffffff")]), 9),
          "".join(rect(5, 50 + i * 12, 290, 6, "#f2c8c8", opacity=.6) for i in range(5)), rect(5, 30, 110, 40, "#c8d4ea",
                                                                                             opacity=.6),
          g(figure(), 30, 118, 1.05))
    band(k, 122, 145, "#e8303a")
    script(k, RED)
    sticker(k, h=10, y=108)
    code(k, "OT", 96, 44, 104)
    serial(k, 4, 122, 287, fill="#2a4a7a")
    k.over(text(150, 140, "SUPPORT OUR TROOPS", 14, "#ffffff", "800", SANS, ls=.6))


@la("Support Our Veterans")
def support_veterans(k):
    k.face = "#f4f4f6"
    k.add("".join(rect(5, 30 + i * 14, 290, 7, "#f2c0c0", opacity=.7) for i in range(7)), rect(5, 20, 120, 50, "#c8d0e8",
                                                                                            opacity=.7),
          g(figure(), 26, 120, 1.0), circle(52, 46, 7, "#1a1a1a"),
          path("M42 54 L62 54 L66 92 L60 120 L46 120 L40 92 Z", "#1a1a1a"))
    band(k, 122, 145, "#c8202a")
    script(k, RED)
    sticker(k, h=10, y=108)
    code(k, "OV", 96, 44, 104)
    serial(k, 4, 122, 287, fill="#2a4a7a")
    k.over(text(150, 140, "SUPPORT OUR VETERANS", 13, "#ffffff", "800", SANS, ls=.6))


@la("Tchefuncte Lighthouse")
def tchefuncte(k):
    k.face = "#ffffff"
    k.add(rect(4, 4, 292, 142, "none", 9, stroke="#1a1a1a", sw=2.6),
          path("M5 100 C40 94 80 100 130 98 C180 96 220 100 295 98 L295 124 L5 124 Z", "#8a3a1a"),
          grass_strip(10, 290, 104, 16, "#5a2a12", 60), rect(5, 118, 290, 27, "#5aa8d8"),
          lighthouse(236, 104, 70, "#ffffff", "#ffffff", "#1a1a1a"))
    script(k, RED, x=160)
    k.over(text(108, 120, "SAVE THE TCHEFUNCTE LIGHTHOUSE", 7.4, "#ffffff", "800", SANS),
           text(150, 138, "SHINE ON", 15, "#ffffff", "900", SANS, ls=1))


@la("Team Gleason")
def team_gleason(k):
    k.face = "#d8d8d8"
    k.add(rect(5, 5, 290, 140, k.lin([(0, "#e8e8e8"), (1, "#a8a8a8")]), 9), rect(10, 10, 280, 130, "none", 7,
                                                                                 stroke="#3a3a3a", sw=2))
    k.over(text(150, 30, "LOUISIANA", 20, "#2a2a2a", "700", SANS, ls=1))
    k.add(path("M30 112 L32 70 L22 58 C20 48 24 40 30 38 L34 26 C38 24 42 26 42 30 L40 40 C46 42 50 50 48 58 L42 70 "
               "L44 112 Z", "#3a3a3a"))
    k.over(text(36, 66, "37", 10, "#d8d8d8", "900", SANS), text(48, 96, "TEAM", 7, "#3a3a3a", "800", SANS),
           text(52, 104, "GLEASON", 6, "#3a3a3a", "800", SANS))
    code(k, "SG", 92, 44, 104, fill="#2a2a2a")
    serial(k, 4, 114, 287, fill="#2a2a2a", inner="#d8d8d8")
    k.over(text(165, 136, "NO WHITE FLAGS", 13, "#2a2a2a", "800", SANS, ls=1))


@org("Town of Ball", "TB")
def town_of_ball(k):
    k.add(round_seal(42, 78, 28, ink="#2a5a2a", field="#e8d8a0", core=la_outline(30, 68, .65, "#2a5a2a", "#1a3a1a", .8)))
    words(k, "TOWN OF BALL", 139, 15, "#1a1a1a", OLDSERIF, "700", 1.6, x=150, fit=170)


@org("Unlocking Autism", "AU")
def unlocking_autism(k):
    k.add(g(two_children(), 42, 86, 1.25))
    words(k, "www.UNLOCKING AUTISM.org", 139, 15, NAVY, SANS, "800", .4, x=150, fit=220)


@org("Volunteer Firefighters", "VF", n=5, x0=104, cd_x=82)
def volunteer_ff(k):
    k.add(g(maltese("#ffffff", "#c8602a", "F", "#c8602a"), 40, 74, 1.15))
    words(k, "VOL. FIREFIGHTER", 139, 17, "#3a3a3a", OLDSERIF, "400", 1, x=165, fit=170)


@org("Washington Artillery", "WA")
def washington_artillery(k):
    k.add(circle(42, 76, 28, "#c8202a", stroke="#1a1a1a", sw=1.4), circle(42, 76, 19, "#f2f2f2"),
          g(sh.cannon(), 26, 66, .36))
    k.over(text(165, 126, "WASHINGTON ARTILLERY", 11, "#c8202a", "800", SANS),
           text(165, 137, "\u201cTRY US\u201d", 9, "#c8202a", "800", SANS))


@org("White Tail Deer", "WD")
def white_tail(k):
    k.add(la_outline(6, 46, 2, "#c8501a", "#7a2a0a", .8), g(sh.deer_head(), 10, 36, .78))
    words(k, "Preserve Our Hunting Heritage", 139, 15, "#3a3a3a", BRUSH, "400", .4, x=165, fit=190)


@org("Wild Turkey Federation", "WT")
def wild_turkey(k):
    k.add(g(sh.turkey(), 6, 44, 1.0))
    k.over(text(165, 128, "PRESERVE THE", 11, "#3a3a3a", "700", OLDSERIF, ls=1),
           text(165, 139, "WILD TURKEY", 11, "#3a3a3a", "700", OLDSERIF, ls=1))


@org("WWOZ Guardians of The Groove", "OZ")
def wwoz(k):
    k.over(text(36, 54, "WWOZ", 15, "#2a6ac8", "900", SANS, stroke="#ffffff", sw=.6, rotate=-12),
           text(44, 70, "New Orleans", 9, "#2a8a3a", "800", BRUSH, rotate=-12))
    k.add(path("M20 108 C22 90 34 80 46 80 L60 80 L60 86 L48 88 C40 90 34 98 34 108 Z", "#e8b030", stroke="#8a6a10", sw=1),
          circle(26, 108, 9, "#e8b030", stroke="#8a6a10", sw=1))
    words(k, "90.7 FM | wwoz.org", 139, 15, "#1a1a1a", SANS, "800", .4, x=170, fit=170)
