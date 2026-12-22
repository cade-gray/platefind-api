"""Louisiana's high school plates (R.S. 47:462, OMV policy 88.00) and sorority
and fraternity plates (R.S. 47:463.88, policy 80.00), drawn against the OMV
Special Plates Viewer. Each is the college frame in the school's or chapter's
colours, with its three-letter code (U and two letters) stacked before the
serial. School letters are drawn as plain block or serif letters; mascots and
crests are generic shapes in the right colours."""

from kit import BLOCK, BRUSH, CONDENSED, OLDSERIF, SANS, SERIF, circle, ellipse, g, line, path, poly, rect, star, text
from la_college import (band, bear_roar, college, eagle_head, fleur, horse_rider, jaguar_head, knight, lion_head,
                        round_seal, tiger_face)
from la_orgs import eastern_star
import shapes as sh


def letters(body, size, fill, edge=None, sw=2, family=BLOCK, x=44, y=100, sx=1, style=None):
    return text(x, y + size * .1, body, size * 1.3, fill, "900", family, stroke=edge, sw=sw, sx=sx, style=style, fit=70)


def shield(field="#1d3a8a", edge="#c8a040", charge=None):
    """A generic heraldic shield, 44 wide and 54 tall, centred on (0, 0)."""
    out = path("M-22 -27 L22 -27 L22 2 C22 16 10 24 0 28 C-10 24 -22 16 -22 2 Z", field, stroke=edge, sw=2)
    out += path("M-22 -10 L22 -10 M0 -27 L0 28", "none", stroke=edge, sw=1.2)
    return out + (charge or "")


def crest(field, edge, greek, ink="#ffffff"):
    """A chapter crest: a shield under a helm-like crown, with its Greek letters."""
    return (path("M-12 -34 L-8 -40 L-4 -34 L0 -42 L4 -34 L8 -40 L12 -34 Z", edge) +
            shield(field, edge) + text(0, 2, greek, 11, ink, "900", SERIF))


def ram_head(c="#c8a020", ink="#1a3a1a"):
    return (path("M-6 -16 C4 -20 14 -14 16 -4 C18 8 10 16 0 18 L-10 18 C-16 14 -16 4 -12 -4 Z", c, stroke=ink, sw=1.2) +
            path("M-10 -12 C-24 -18 -30 -4 -22 4 C-16 10 -8 6 -10 0", "none", stroke=ink, sw=4) +
            circle(4, -4, 1.8, ink))


def oval(cx, cy, rx, ry, fill, stroke=None, sw=None):
    """An ellipse that can take an outline (kit's ellipse can't)."""
    return path(f"M{cx - rx} {cy} A{rx} {ry} 0 1 0 {cx + rx} {cy} A{rx} {ry} 0 1 0 {cx - rx} {cy} Z", fill, stroke=stroke, sw=sw)


def bee_mascot():
    return (oval(0, 6, 14, 18, "#f2c020", stroke="#1a1a1a", sw=1.4) +
            "".join(rect(-14, -2 + i * 9, 28, 4, "#1a1a1a") for i in range(3)) +
            circle(0, -16, 9, "#f2c020", stroke="#1a1a1a", sw=1.2) +
            oval(-16, -4, 10, 6, "#e8eef6", stroke="#1a1a1a", sw=.8) + oval(16, -4, 10, 6, "#e8eef6", stroke="#1a1a1a", sw=.8))


def gator(c="#3a8a2a", ink="#1a3a1a"):
    return path("M-26 20 C-24 6 -16 -6 -4 -10 L4 -24 L10 -10 C20 -8 26 0 26 10 L18 8 L20 20 L10 14 L4 24 L-4 16 "
                "L-14 22 Z", c, stroke=ink, sw=1.2) + circle(2, -14, 1.8, "#ffffff")


def dragon_crest():
    return round_seal(0, 0, 26, ink="#1d3a8a", field="#ffffff", core=g(shield("#e8eef6", "#1d3a8a"), 0, 0, .6))


def eagle_spread(c="#c8202a", ink="#5a1010"):
    return (path("M0 -10 C-10 -26 -28 -26 -34 -16 C-24 -18 -16 -12 -12 -4 C-20 -6 -28 -2 -30 6 C-20 0 -10 0 -4 6 L0 20 "
                 "L4 6 C10 0 20 0 30 6 C28 -2 20 -6 12 -4 C16 -12 24 -18 34 -16 C28 -26 10 -26 0 -10 Z", c, stroke=ink,
                 sw=.8) + circle(0, -14, 5, c, stroke=ink, sw=.8) + path("M3 -14 L9 -12 L3 -10 Z", "#f2c020"))


# Each school: design, face, head (kind, colour, y), top band, bottom band, digit colour, code, digits,
# emblem, captions [(y, text, size, fill, family, weight[, fit[, x]])].

SCHOOLS = [
    ("Acadiana High School", "#ffffff", ("caps", "#f2c020", 26), (30, "#1a6a3a"), (120, "#1a6a3a"), "#1a1a1a", "UAC", 4,
     g(ram_head(), 48, 72, 2.0), [(132, "ACADIANA HIGH SCHOOL", 10, "#f2c020", SERIF, "900"), (141, "GO RAMS!", 9, "#f2c020", SERIF, "900")]),
    ("Archbishop Chapelle High", "#ffffff", ("caps", "#1a6a3a", 30), None, (124, "#ffffff"), "#1a6a3a", "UCP", 4,
     round_seal(44, 74, 26, ink="#1a6a3a", field="#ffffff"),
     [(134, "CHAPELLE", 14, "#1a6a3a", SERIF, "900"), (141, "CHIPMUNKS", 5, "#1a6a3a", SANS, "800")]),
    ("Archbishop Rummel High School", "#ffffff", ("caps", "#ffffff", 26), (32, "#c8202a"), (122, "#c8202a"), "#c8202a", "UAR", 4,
     letters("R", 64, "#c8202a", "#2a4ab8", 2.4, x=44, y=104), [(139, "ARCHBISHOP RUMMEL", 12, "#ffffff", OLDSERIF, "400")]),
    ("Archbishop Shaw High School", "#e8eae8", ("script", "#ffffff", 30), (32, "#1a5a3a"), (120, "#1a5a3a"), "#1a5a3a", "UEC", 4,
     letters("S", 68, "#1a5a3a", "#1a1a1a", 2, x=44, y=104, family=SERIF),
     [(138, "Archbishop Shaw High School", 12, "#ffffff", OLDSERIF, "400")]),
    ("Brother Martin High School", "#f4f6fa", ("script", "#c8202a", None), None, None, "#2a4ab8", "UBM", 4,
     g(shield("#e8902a", "#c8a040", path("M-4 -20 L4 -20 L4 -4 L16 -4 L16 4 L4 4 L4 22 L-4 22 L-4 4 L-16 4 L-16 -4 L-4 -4 Z",
                                           "#c8202a")), 44, 74, 1.1),
     [(139, "BROTHER MARTIN HIGH SCHOOL", 14, "#4a4a5a", SANS, "500")]),
    ("C.E. Byrd High School", "#ffffff", ("script", "#f2c020", 32), (32, "#3a2a6a"), (122, "#3a2a6a"), "#3a2a6a", "UBH", 4,
     g(bee_mascot(), 44, 74, 1.6), [(138, "C E Byrd High School", 14, "#f2c020", SERIF, "700")]),
    ("Caddo Parish Magnet High School", "#ffffff", ("script", "#f2c020", 30), (32, "#c8202a"), (120, "#c8202a"), "#3a3a3a", "UCM", 4,
     letters("M", 56, "#c8202a", "#1a1a1a", 1.6, x=40, y=104, family=SERIF),
     [(136, "CADDO PARISH MAGNET HIGH", 11, "#f2c020", CONDENSED, "800")]),
    ("Capitol High School", "#ffffff", ("script", "#ffffff", 30), (32, "#c8202a"), None, "#c8202a", "UCL", 4,
     g(lion_head("#e8b030", "#c8202a"), 42, 76, 1.6),
     [(130, "LION PRIDE", 9, "#c8202a", SERIF, "700"), (140, "FOREVER BLEED RED AND GOLD", 7.4, "#c8202a", SERIF, "700")]),
    ("Captain Shreve High School", "#ffffff", ("script", "#c8202a", None), None, None, "#4a4a2a", "UCS", 4,
     g(gator(), 44, 76, 1.8), [(139, "CAPTAIN SHREVE HIGH SCHOOL", 14, "#c8602a", OLDSERIF, "400")]),
    ("Carencro High School", "#ffffff", ("script", "#c8202a", None), None, None, "#1d2a6e", "UCH", 3,
     path("M76 58 C70 46 58 42 46 42 C26 42 14 56 14 74 C14 92 28 104 46 104 C58 104 70 98 76 88 L64 82 C60 88 54 92 46 92 "
          "C34 92 28 84 28 74 C28 62 36 54 46 54 C54 54 60 58 64 64 Z", "#f2c020", stroke="#1d2a6e", sw=1.4),
     [(124, "BEARS", 15, "#f2c020", BLOCK, "900", 40), (139, "Carencro High School", 14, "#1d2a6e", SERIF, "700", 190)]),
    ("Catholic High School", "#ffffff", ("script", "#c8202a", None), None, None, "#1d3aaa", "USV", 4,
     g(round_seal(0, 0, 26, ink="#c8602a", field="#f2c020") + g(bear_roar("#5a3a1a", "#e8c080"), 0, 0, .55), 42, 74, 1.1),
     [(139, "Catholic High School", 17, "#1d3aaa", OLDSERIF, "700")]),
    ("Deridder High School", "#ffffff", ("serif", "#ffffff", 34), (40, "#4a5a8a"), (126, "#4a5a8a"), "#3a3a3a", "UDH", 4,
     g(dragon_crest(), 44, 82, 1.0), [(141, "DHS DRAGONS", 14, "#ffffff", SERIF, "700")]),
    ("George Washington Carver", "#ffffff", ("script", "#2a8a3a", None), None, None, "#c8202a", "UCR", 4,
     g(ram_head("#ffffff", "#c8202a"), 48, 64, 1.9),
     [(108, "CARVER", 9, "#c8202a", SANS, "900", 0, 44), (117, "RAMS", 9, "#c8202a", SANS, "900", 0, 44),
      (136, "G.W. CARVER HIGH SCHOOL", 8, "#ffffff", SANS, "700")]),
    ("Holy Cross School", "#ffffff", ("script", "#ffffff", 30), (32, "#1d2a5a"), (120, "#1d2a5a"), "#1d2a5a", "UHS", 4,
     letters("HC", 46, "#c8a040", "#1d2a5a", 2, x=44, y=96, family=SERIF),
     [(132, "HOLY CROSS SCHOOL", 9, "#ffffff", SERIF, "400"), (140, "EST. 1849", 6, "#ffffff", SERIF, "400")]),
    ("JC Christian", "#ffffff", ("caps", "#c8202a", None), None, None, "#1d2a5a", "UJC", 4,
     letters("JC", 38, "#c8202a", "#1d2a5a", 2, x=42, y=88, family=SERIF),
     [(140, "2012 NATIONAL CHAMPIONS", 10, "#1d2a5a", SERIF, "700")]),
    ("Jesuit High School", "#ffffff", ("script", "#ffffff", 30), (32, "#1d2aaa"), (120, "#1d2aaa"), "#1d2aaa", "UJS", 4,
     letters("J", 80, "#1d2aaa", "#ffffff", 2.4, x=44, y=110, family=SERIF),
     [(138, "Jesuit High School", 14, "#ffffff", OLDSERIF, "400")]),
    ("Louisiana School for Math, Science, and the Arts", "#ffffff", ("script", "#c8202a", None), None, None, "#1d2a6e", "UMA", 4,
     g(crest("#1d2a6e", "#c8a040", ""), 38, 76, 1.05),
     [(126, "Louisiana School", 15, "#1a1a1a", OLDSERIF, "400"), (138, "for Math, Science, and the Arts", 9, "#1a1a1a", OLDSERIF, "400")]),
    ("McDonogh High School", "#ffffff", ("script", "#c8202a", None), None, None, "#c8202a", "UMC", 4,
     g(eagle_spread(), 42, 72, 1.25),
     [(130, "A Choice, Not an Echo", 7, "#c8202a", OLDSERIF, "400"), (138, "McDonogh 35 Senior High School", 7, "#c8202a", OLDSERIF, "400")]),
    ("McKinley Senior High School", "#ffffff", ("script", "#ffffff", 28), (30, "#1d3a8a"), (130, "#1d3a8a"), "#1a1a1a", "UMK", 4,
     letters("M", 60, "#1d3a8a", "#1a1a1a", 1.4, x=42, y=104, family=SERIF),
     [(126, "McKinley Senior High School", 9, "#1d3a8a", OLDSERIF, "400"), (142, "PANTHER PRIDE", 11, "#ffffff", OLDSERIF, "400")]),
    ("Northwood High School", "#ffffff", ("script", "#1a1a1a", 30), (32, "#d8601a"), (120, "#d8601a"), "#1a1a1a", "UNF", 4,
     letters("N", 60, "#d8601a", "#1a1a1a", 2, x=40, y=104, family=SERIF),
     [(110, "PROTECT THE NEST", 5.4, "#1a1a1a", SANS, "800", 0, 40), (138, "Northwood High School", 12, "#ffffff", BRUSH, "400")]),
    ("St. Augustine High School", "#ffffff", ("script", "#c8202a", None), None, None, "#2a3a9a", "UAS", 4,
     letters("AS", 44, "#f2c020", "#5a3a8a", 2, x=44, y=94, family=SERIF),
     [(139, "ST. AUGUSTINE HIGH SCHOOL", 14, "#5a3a8a", CONDENSED, "800")]),
    ("St. Edmund Catholic School", "#ffffff", ("caps", "#ffffff", 30), (34, "#2a4ab8"), (120, "#2a4ab8"), "#1a1a1a", "UEH", 4,
     g(shield("#e8eef6", "#2a4ab8", g(sh.bluebird_branch(), -18, -16, .5)), 44, 76, 1.1),
     [(118, "ST. EDMUND CATHOLIC SCHOOL Est. 1911", 6, "#1a1a1a", SANS, "700"), (138, "Home of the Fighting Blue Jays", 11, "#ffffff", SANS, "500")]),
    ("University High School", "#ffffff", ("script", "#1a1a1a", 28), (32, "#f2c020"), None, "#1a1a1a", "", 5,
     letters("U", 80, "#f2c020", "#1a1a1a", 2.4, x=46, y=112, family=SERIF),
     [(130, "University High", 15, "#1a1a1a", BRUSH, "400"), (141, "Est. 1915", 8, "#1a1a1a", SERIF, "700")]),
    ("Ursuline Academy", "#ffffff", ("script", "#ffffff", 30), (32, "#3a4a8a"), (122, "#3a4a8a"), "#3a4a8a", "UUA", 5,
     g(shield("#ffffff", "#3a4a8a", path("M-3 -22 L3 -22 L3 -6 L14 -6 L14 0 L3 0 L3 20 L-3 20 L-3 0 L-14 0 L-14 -6 L-3 -6 Z",
                                           "#3a4a8a")), 42, 76, 1.05),
     [(136, "URSULINE ACADEMY", 11, "#ffffff", OLDSERIF, "400"), (143, "Since 1727", 5, "#ffffff", SERIF, "400")]),
    ("West Monroe High School", "#ffffff", ("script", "#c8202a", None), None, (124, "#c8202a"), "#1a1a1a", "UWM", 4,
     letters("WM", 46, "#ffffff", "#c8202a", 3, x=44, y=96, family=SERIF),
     [(138, "WEST MONROE HIGH SCHOOL", 12, "#ffffff", OLDSERIF, "400")]),
    ("West Feliciana High School", "#ffffff", ("script", "#c8202a", None), None, None, "#1a1a1a", "UWF", 4,
     g(fleur("#1d2a6e"), 24, 80, 1.6),
     [(139, "WEST FELICIANA SAINTS", 14, "#1d2a6e", OLDSERIF, "400")]),
]

GREEK = [
    ("Alpha Kappa Alpha", "#2a8a5a", "UAK", 4, "#2a8a5a", "#e87aa0", "AKA", "Alpha Kappa Alpha Sorority, Inc."),
    ("Alpha Phi Alpha", "#1a1a1a", "UAP", 0, "#1a1a1a", "#c8a040", "AΦA", "Alpha Phi Alpha Fraternity, Inc."),
    ("Beta Sigma Phi", "#1d2a6e", "UBS", 4, "#f2e040", "#1d2a6e", "BΣΦ", "Beta Sigma Phi"),
    ("Delta Sigma Theta", "#c8202a", "UDS", 4, "#c8202a", "#ffffff", "ΔΣΘ", "Delta Sigma Theta Sorority, Inc"),
    ("Kappa Alpha Psi", "#c8202a", "UKP", 4, "#c8202a", "#ffffff", "KAΨ", "Kappa Alpha Psi Fraternity, Inc."),
    ("Omega Psi Phi", "#3a2a7a", "UOP", 4, "#5a3a8a", "#c8a040", "ΩΨΦ", "Omega Psi Phi"),
    ("Phi Beta Sigma", "#1d2a8a", "UPB", 5, "#1d2a8a", "#ffffff", "ΦBΣ", "Phi Beta Sigma Fraternity, Inc."),
    ("Zeta Phi Beta", "#1d2a8a", "UZP", 5, "#1d2a8a", "#ffffff", "ZΦB", "Zeta Phi Beta Sorority, Inc."),
]


def _school(design, face, head, top, bottom, digits, cd, n, emblem, captions):
    kind = "caps" if head[0] == "serif" else head[0]

    @college(design, face=face, head=(kind, head[1]) + ((head[2],) if head[2] else ()), top=top, bottom=bottom,
             digits=digits, n=n, x0=124 if n == 4 and cd else (130 if n == 3 else 96), x1=287 if n > 3 else 250,
             cd=cd or None, cd_fill=digits, cd_x=104 if n < 5 else 80, edge=None)
    def plate(k):
        k.add(emblem)
        for c in captions:
            y, body, size, fill, family, weight = c[:6]
            fit = c[6] if len(c) > 6 and c[6] else 230
            x = c[7] if len(c) > 7 else 165
            k.over(text(x, y, body, size, fill, weight, family, fit=fit))
    return plate


for _s in SCHOOLS:
    _school(*_s)


def _greek(design, ink, cd, n, field, edge, greek, caption):
    @college(design, head=("script", "#c8202a"), digits=ink, n=n, x0=124 if (n or 4) == 4 else 104, cd=cd,
             cd_fill=ink, cd_x=104 if (n or 4) == 4 else 84)
    def plate(k):
        k.add(g(crest(field, edge, greek, edge if field != edge else "#ffffff"), 40, 78, 1.05))
        k.over(text(165, 139, caption, 14, ink, "600", SANS, fit=210))
    return plate


for _gk in GREEK:
    _greek(*_gk)
