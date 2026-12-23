"""Louisiana's organisation and service plates, drawn against the OMV Special
Plates Viewer: the uniform white plate with the group's emblem at the left of
its letter code and its name along the bottom. Emblems are generic redrawings
(a Maltese cross, a five-pointed star, a square and compasses, a round seal),
never traced marks."""

import math

from kit import BLOCK, BRUSH, CONDENSED, OLDSERIF, SANS, SERIF, circle, ellipse, g, line, path, poly, rect, star, text, W
from la import (BLUE, FACE, NAVY, RED, caps, code, la, la_outline, pelican, plain, rim, script, serial, sticker, words,
                us_flag)
from la_college import band, fleur, round_seal, scales


def org(design, cd=None, n=4, x0=None, x1=287, digits=NAVY, face=FACE, head=RED, edge=None, cd_x=None, cd_fill=None,
        y=106, h=66):
    """The shared organisation plate; the decorated function adds emblem and words."""
    def deco(fn):
        @la(design)
        def plate(k):
            plain(k, face, head, edge)
            start = x0 if x0 is not None else (124 if cd else 96)
            if cd:
                code(k, cd, cd_x or start - 27, 42, 104, fill=cd_fill or digits)
            if n:
                serial(k, n, start, x1, y, h, digits)
            fn(k)
        return plate
    return deco


def maltese(c="#e87a1a", edge="#7a2a0a", letter=None, ink="#ffffff"):
    """A firefighter's Maltese cross, 48 across, centred on (0, 0)."""
    arm = "M-7 -6 L-12 -24 C-4 -20 4 -20 12 -24 L7 -6 Z"
    out = "".join(g(path(arm, c, stroke=edge, sw=1.2), 0, 0, rotate=a) for a in (0, 90, 180, 270))
    out += circle(0, 0, 9, c, stroke=edge, sw=1.2)
    if letter:
        out += text(0, 4.6, letter, 13, ink, "900", SANS)
    return out


def eastern_star(s=1):
    """The five-pointed star of the Eastern Star, a colour in each point."""
    out = ""
    for i, c in enumerate(("#2a6ac8", "#f2c020", "#ffffff", "#2a8a3a", "#c8202a")):
        a = -90 + i * 72
        out += g(path("M0 0 L-6 -10 L0 -24 L6 -10 Z", c, stroke="#3a3a3a", sw=.6), 0, 0, rotate=a + 90)
    return g(out + star(0, 0, 9, "#ffffff", .4, stroke="#3a3a3a", sw=.5), 0, 0, s)


def square_compass(c="#1d3a8a", letter="G"):
    """A square and compasses round a letter, 46 wide."""
    return (path("M0 -24 L-18 14 M0 -24 L18 14", "none", stroke=c, sw=3, cap="round") + circle(0, -24, 3, c) +
            path("M-22 4 L0 24 L22 4", "none", stroke="#c8a040", sw=3.4, join="miter") +
            text(0, 8, letter, 15, c, "900", OLDSERIF))


def ribbon(c="#c8202a", s=1):
    """An awareness ribbon, 30 wide and 52 tall at s=1, centred on (0, 0)."""
    d = ("M0 -14 C-6 -26 -16 -22 -12 -10 C-9 -2 -4 4 2 12 L14 26 L8 28 L-1 16 C-6 22 -10 26 -14 28 L-20 24 "
         "C-14 18 -8 10 -4 4 C-8 -2 -12 -8 -12 -14 M0 -14 C6 -26 16 -22 12 -10 C10 -4 6 0 2 6 L-1 2 C2 -2 6 -8 6 -12 "
         "C6 -18 2 -18 0 -14 Z")
    return g(path(d, c, stroke="#5a1a1a" if c != "#2a1a4a" else "#1a0a2a", sw=.8, join="round"), 0, 0, s)


def puzzle_ribbon(s=1):
    out = ribbon("#2a6ac8", s)
    cols = ("#c8202a", "#f2c020", "#2a8a3a", "#2a6ac8")
    for i, (x, y) in enumerate(((-11, -16), (8, -14), (-6, 2), (6, 14), (-14, 20))):
        out += circle(x * s, y * s, 3.4 * s, cols[i % 4])
    return out


def police_star(c="#c8a040", field="#1d3a8a", s=1):
    return g(star(0, 0, 22, c, .52, stroke="#5a4a10", sw=1) + circle(0, 0, 10, field, stroke="#5a4a10", sw=.8) +
             star(0, 0, 6, c, .45), 0, 0, s)


def badge(c="#8a8a8a", ink="#3a3a3a", s=1):
    """A police shield badge, 30 wide."""
    return g(path("M0 -16 C6 -12 10 -12 14 -14 C14 -4 16 4 10 10 C6 14 2 16 0 18 C-2 16 -6 14 -10 10 C-16 4 -14 -4 "
                  "-14 -14 C-10 -12 -6 -12 0 -16 Z", c, stroke=ink, sw=1) + star(0, 0, 6, ink), 0, 0, s)


def scimitar(s=1):
    """The Shrine's emblem: a scimitar over a crescent with a star."""
    out = path("M-26 -10 C-14 -22 10 -22 22 -8 L18 -6 C8 -16 -10 -16 -22 -6 Z", "#c8a040", stroke="#6a4a10", sw=.8)
    out += path("M18 -10 L28 -16 L26 -6 Z", "#8a6a2a")
    out += path("M-12 -4 C-16 8 -8 22 6 22 C-2 18 -6 10 -4 0 Z", "#c8a040", stroke="#6a4a10", sw=.8)
    out += circle(0, 4, 9, "#c8202a") + star(0, 5, 5, "#ffffff")
    out += path("M-6 -12 C-8 -6 -2 -4 0 -8 C2 -4 8 -6 6 -12 Z", "#c8202a")
    return g(out, 0, 0, s)


def dog_head(c="#ffffff", ink="#3a3a3a"):
    return (path("M-10 -16 L-4 -28 L2 -18 C8 -18 14 -12 18 -4 L26 2 C24 8 18 10 12 8 C8 12 2 16 -6 16 C-14 16 -18 8 "
                 "-16 0 C-16 -8 -14 -12 -10 -16 Z", c, stroke=ink, sw=1.2) + circle(4, -8, 1.8, ink) +
            circle(25, 2, 2.2, ink))


# ------------------------------------------------------------------ plates

@org("Agricultural Education", "AE", n=4)
def ag_ed(k):
    k.add(circle(42, 76, 27, "#c8a040", stroke="#1d3a8a", sw=2.4), circle(42, 78, 17, "#1d3a8a"),
          path("M20 56 C30 50 38 54 42 48 C46 54 54 50 64 56 C56 60 48 58 42 62 C36 58 28 60 20 56 Z", "#3a3a3a"),
          path("M34 78 C38 70 46 70 50 78 C46 86 38 86 34 78 Z", "#c8a040"))
    k.over(text(42, 82, "FFA", 8, "#1d3a8a", "900", SANS))
    words(k, "LEADERSHIP GROWTH SUCCESS", 139, 10.5, NAVY, SANS, "700", .6, x=128, fit=170, style="italic")


@org("Amateur Radio Operator", n=7, x0=14)
def amateur_radio(k):
    words(k, "AMATEUR  RADIO", 140, 19, NAVY, SANS, "800", 3.4, x=150, fit=190)


@org("Association of Firefighters", "FF", n=4, digits="#1a1a1a", head=None, x0=128)
def iaff(k):
    caps(k, "#c8202a", 150, 30, 21, SANS, "900", 2)
    k.add(g(maltese("#e8a030", "#8a2a0a"), 44, 76, 1.15), circle(44, 76, 9, "#c8202a"))
    k.over(text(44, 80, "F", 12, "#ffffff", "900", SANS))
    words(k, "Union Firefighter", 139, 18, "#3a3a3a", OLDSERIF, "400", .4, x=158, fit=160)


@org("Autism Society", "AC", digits="#c8202a", cd_fill="#c8202a", edge="#c8202a")
def autism(k):
    k.add(g(puzzle_ribbon(1), 42, 76, 1.25))
    words(k, "AUTISM SOCIETY LA", 139, 14, "#1a1a1a", SANS, "800", 1, x=160, fit=150)
    k.over(rect(90, 134, 10, 3, "#1a1a1a"), rect(226, 134, 10, 3, "#1a1a1a"))


@la("Boy Scouts of America")
def boy_scouts(k):
    k.face = "#f2f2f4"
    band(k, 5, 22, "#c85a6a")
    band(k, 124, 145, "#7ab8d8")
    k.over(text(150, 19, "L O U I S I A N A", 16, "#ffffff", "400", OLDSERIF, ls=1))
    sticker(k, 248, 96, h=24)
    k.add(g(fleur("#c8202a"), 42, 70, 1.6), path("M30 80 L54 80 L52 90 L42 94 L32 90 Z", "#1d3a8a"),
          star(36, 70, 2, "#ffffff"), star(48, 70, 2, "#ffffff"))
    k.over(text(42, 110, "Prepared. For Life.", 7, "#c8202a", "600", SANS))
    code(k, "BA", 102, 40, 104, fill="#2a2a2a", weight="400")
    serial(k, 4, 124, 287, fill="#3a3a3a")
    k.over(text(150, 140, "BOY SCOUTS OF AMERICA", 14, "#ffffff", "400", OLDSERIF, ls=1))


@org("Civil Air Patrol", n=4, digits="#1a1a1a", head=None, x0=124)
def civil_air_patrol(k):
    k.over(text(165, 24, "CIVIL AIR PATROL", 16, "#c8202a", "700", SANS, ls=1))
    k.add(round_seal(48, 76, 30, ink="#1d2a6e", field="#ffffff",
                     core=circle(48, 76, 18, "#1d2a6e") + poly([(48, 62), (62, 86), (34, 86)], "#ffffff") +
                     poly([(48, 68), (56, 82), (40, 82)], "#c8202a") + path("M44 76 L52 76 M48 72 L48 80", "none",
                                                                            stroke="#ffffff", sw=1.4)))
    words(k, "LOUISIANA", 140, 19, "#1a1a1a", OLDSERIF, "700", 1.6, x=165, fit=150)


@org("Commissioned Police Officer", "LO", face="#dfe3ea", digits=NAVY)
def police_officer(k):
    band(k, 120, 145, "#1d2a5a")
    k.add(la_outline(12, 54, 1.5, "#2a5ab8", "#1d2a5a", .8), g(police_star("#e8e8e8", "#1d2a5a"), 34, 66, .7))
    words(k, "Law Enforcement Officer", 139, 16, "#e8e8e8", SANS, "400", .4, x=150, fit=190)


@org("Esther Grand Chapter, Order of the Eastern Star", "EG")
def eastern(k):
    k.add(g(eastern_star(), 42, 76, 1.45))
    k.over(text(20, 54, "O", 7, "#3a3a3a", "800", SANS), text(42, 46, "E", 7, "#3a3a3a", "800", SANS),
           text(64, 54, "S", 7, "#3a3a3a", "800", SANS), text(22, 104, "P", 7, "#3a3a3a", "800", SANS),
           text(42, 112, "H", 7, "#3a3a3a", "800", SANS), text(62, 104, "A", 7, "#3a3a3a", "800", SANS))
    words(k, "Esther Grand Chapter", 139, 17, "#c8202a", OLDSERIF, "400", .4, x=160, fit=160)


@org("Fraternal Order of Police", "FP", n=4)
def fop(k):
    k.add(g(star(0, 0, 26, "#e8c060", .46, stroke="#7a5a10", sw=1) + circle(0, 0, 11, "#1d3a8a") +
            star(0, 0, 7, "#e8c060", .45), 42, 74, 1))
    k.over(text(42, 46, "F", 7, "#1d3a8a", "900", SANS), text(18, 66, "O", 7, "#1d3a8a", "900", SANS),
           text(66, 66, "P", 7, "#1d3a8a", "900", SANS))
    words(k, "FRATERNAL  ORDER  OF  POLICE", 139, 15, "#5a6a8a", OLDSERIF, "400", 1.4, x=150, fit=240)


@org("Gold Star", "GF", x0=124)
def gold_star(k):
    band(k, 5, 22, "#e8d8b0")
    k.add(circle(38, 72, 19, "#ffffff", stroke="#1a1a1a", sw=2), star(38, 72, 15, "#e8c040", .42, stroke="#5a4a10", sw=.8),
          poly([(244, 124), (290, 124), (267, 102)], "#1d2a6e"), star(260, 118, 2.4, "#ffffff"), star(272, 118, 2.4, "#ffffff"),
          star(266, 110, 2.4, "#ffffff"))
    k.over(text(28, 48, "GOLD", 9, "#1a1a1a", "800", SANS), text(36, 102, "STAR", 9, "#1a1a1a", "800", SANS),
           text(36, 111, "FAMILY", 9, "#1a1a1a", "800", SANS))
    script(k, RED, y=34)
    words(k, "REMEMBER THE FALLEN", 139, 16, "#c8202a", CONDENSED, "700", .4, x=160, fit=150)


@org("Grand Lodge", "GL", x0=124)
def grand_lodge(k):
    k.add(g(square_compass(), 40, 72, 1.15))
    k.over(text(40, 108, "Freemasonry", 8, "#c8202a", "700", SANS, style="italic"))
    words(k, "The Grand Lodge of the State of Louisiana, F&AM", 125, 10.6, NAVY, SANS, "600", .1, x=165, fit=200)
    k.over(text(165, 138, "Established 1812", 9, NAVY, "400", OLDSERIF, style="italic"))


@la("Grotto")
def grotto(k):
    k.face = "#f0e030"
    k.add(rect(5, 5, 290, 140, k.rad([(0, "#f6ec60"), (1, "#e8d420")]), 9))
    k.over(text(150, 34, "GROTTO", 28, "#2a2a2a", "700", "'Courier New',monospace", ls=2))
    serial(k, 4, 96, 210, 104, 50, "#2a2a2a", "#f0e030", sw=8, iw=2.4)
    k.over(text(150, 136, "LOUISIANA", 26, "#2a2a2a", "700", "'Courier New',monospace", ls=2))


@org("K9s4COPS", "CK")
def k9s4cops(k):
    band(k, 120, 145, "#c8202a")
    k.add(path("M14 40 L72 40 L72 86 C72 104 54 116 43 120 C32 116 14 104 14 86 Z", "#c8202a", stroke="#ffffff", sw=2),
          g(dog_head(), 44, 92, 1))
    k.over(text(43, 58, "K9's", 15, "#ffffff", "900", SANS), text(43, 68, "4 COPS", 8, "#ffffff", "900", SANS),
           text(160, 138, "SUPPORTING LAW ENFORCEMENT K9 UNITS", 9.6, "#ffffff", "700", SANS))
    script(k, RED)


@org("Knights and Ladies of Peter Claver", n=3, x0=104, x1=234, digits="#2a2a2a")
def peter_claver(k):
    k.add(path("M22 56 L56 56 L56 74 C56 84 48 90 39 94 C30 90 22 84 22 74 Z", "#e8c020", stroke="#6a5a10", sw=1),
          path("M30 62 L48 80 M48 62 L30 80", "none", stroke="#3a3a3a", sw=2),
          path("M260 58 L276 76 L260 94 L244 76 Z", "#e8c020", stroke="#6a5a10", sw=1),
          rect(258, 64, 4, 24, "#3a3a3a"), rect(252, 70, 16, 4, "#3a3a3a"))
    words(k, "KNIGHTS/LADIES OF PETER CLAVER", 139, 15, "#5a5a5a", SANS, "400", .4, x=150, fit=250)


@org("Knights of Columbus", n=5, x0=96, digits=NAVY)
def knights_columbus(k):
    k.add(g("".join(g(path("M-6 -6 L-10 -28 L10 -28 L6 -6 Z", "#c8202a", stroke="#7a1a1a", sw=.8), 0, 0, rotate=a)
                    for a in (0, 90, 180, 270)), 44, 76, 1.05),
          path("M30 62 L58 62 L58 80 C58 90 50 96 44 98 C38 96 30 90 30 80 Z", "#2a4ab8", stroke="#e8c040", sw=1.6))
    k.over(text(44, 76, "K of C", 7, "#e8c040", "800", SANS))
    words(k, "KNIGHTS  OF  COLUMBUS", 139, 15, "#3a3a3a", SANS, "700", 1.6, x=160, fit=180)


@org("LA Coalition Against Violence", "FV", face="#c8c6d0", digits="#1a1a1a", head="#1a1a2a")
def coalition(k):
    k.add(rect(5, 5, 290, 140, k.lin([(0, "#e0dee6"), (1, "#bab6c6")]), 9))
    k.add(g(ribbon("#2a1a4a"), 42, 82, 1.5))
    k.add(circle(34, 50, 3, "#3a3a3a"), circle(48, 48, 3, "#3a3a3a"), path("M31 54 L37 54 L36 66 L32 66 Z M45 52 L51 52 L50 64 L46 64 Z",
                                                                             "#3a3a3a"))
    k.over(text(190, 136, "www.lcadv.org", 7, "#3a3a3a", "600", SANS),
           text(262, 124, "Hope.", 7.6, "#1a1a1a", "600", SANS), text(262, 132, "Strength.", 7.6, "#1a1a1a", "600", SANS),
           text(262, 140, "Courage.", 7.6, "#1a1a1a", "600", SANS))


@org("Louisiana Water & Wastewater Operators", "WE")
def water(k):
    k.add(la_outline(8, 46, 2, "#1a1a1a", "#1a1a1a", 1),
          path("M44 76 C40 84 38 88 38 92 C38 96 41 98 44 98 C47 98 50 96 50 92 C50 88 48 84 44 76 Z", "#c8202a"))
    k.over(text(26, 58, "WATER", 8, "#ffffff", "800", SANS), text(40, 110, "WASTEWATER", 7, "#ffffff", "800", SANS))
    words(k, "Professional Operator", 139, 17, "#4a4a4a", OLDSERIF, "400", .2, x=150, fit=170, style="italic")


@org("Louisiana AIDS Advocacy", "AL", digits="#1a1a1a")
def aids(k):
    k.add(g(ribbon("#c8202a"), 42, 74, 1.6))
    k.over(text(36, 114, "Louisiana AIDS", 7.6, "#1a1a1a", "700", SANS), text(36, 121, "Advocacy Network", 6, "#1a1a1a",
                                                                             "600", SANS))
    words(k, "HIV AWARENESS", 139, 17, "#c8202a", SANS, "800", .6, x=170, fit=150)


@la("Louisiana Realtors")
def realtors(k):
    k.face = "#f4f6f8"
    k.add(rect(5, 5, 290, 140, k.lin([(0, "#1d4aa8"), (.4, "#f4f6f8"), (.62, "#f4f6f8"), (1, "#2a8a4a")]), 9))
    script(k, "#ffffff", y=36, stroke="#1d3a8a", sw=.8)
    sticker(k)
    k.add(rect(16, 58, 34, 32, "#ffffff", stroke="#1d3a8a", sw=1.6),
          path("M24 84 L24 64 L36 64 C42 64 44 68 44 72 C44 76 42 78 38 78 L44 84 M24 78 L36 78", "none", stroke="#1d3a8a",
               sw=3.4))
    k.over(text(32, 100, "REALTOR", 6.4, "#ffffff", "700", SANS))
    code(k, "FS", 72, 42, 104)
    serial(k, 4, 94, 287)
    k.over(text(150, 138, "Proud Member of Louisiana REALTORS", 7, "#ffffff", "700", SANS, ls=.4))


@org("M.W. Prince Hall", "MW", edge="#1d3a8a")
def prince_hall(k):
    k.add(round_seal(44, 76, 28, ink="#1d3a8a", field="#ffffff", core=g(square_compass("#1d3a8a", ""), 44, 76, .5)))
    words(k, "PRINCE HALL AFFILIATED", 139, 14, "#c8202a", OLDSERIF, "700", .4, x=165, fit=170)


@org("Marine Corps League", "ML", n=3, x0=124, x1=246)
def mcl(k):
    k.add(circle(42, 76, 26, "#f2f2f2", stroke="#c8202a", sw=4), circle(42, 76, 17, "#c8202a"),
          circle(42, 78, 9, "#e8c040"), path("M42 64 L42 90 M34 84 C38 90 46 90 50 84", "none", stroke="#e8c040", sw=2))
    k.over(text(42, 108, "SEMPER FIDELIS", 4.6, "#1a1a1a", "800", SANS))
    words(k, "MARINE CORPS LEAGUE", 139, 15, NAVY, SANS, "800", 1, x=150, fit=210)


@org("Merchant Marine Kings Point", "KP", digits="#1a1a1a", cd_fill="#1a1a1a")
def kings_point(k):
    k.over(text(34, 22, "USMMA", 8, "#1d3a8a", "800", SANS, ls=1))
    k.add(round_seal(42, 74, 28, ink="#1d3a8a", field="#ffffff",
                     core=circle(42, 74, 16, "#4a8ad0") + path("M42 62 L42 86 M34 80 C38 86 46 86 50 80 M36 66 L48 66",
                                                                "none", stroke="#ffffff", sw=2)))
    words(k, "KINGS POINT", 139, 17, "#c8202a", OLDSERIF, "400", 1, x=160, fit=150)


@org("National Rifle Association", "TF", digits="#1a1a1a", cd_fill="#1a1a1a", edge="#1d2a5a")
def nra(k):
    band(k, 128, 145, "#1d2a5a")
    k.add(circle(42, 74, 26, "#c8202a", stroke="#1a1a1a", sw=2), circle(42, 74, 18, "#1a1a1a"),
          path("M28 70 C34 64 40 66 42 60 C44 66 50 64 56 70 C50 72 46 72 42 78 C38 72 34 72 28 70 Z", "#e8e8e8"))
    k.over(text(186, 124, "THE NRA FOUNDATION", 8, "#1a1a1a", "900", SANS),
           text(150, 140, "TEACH FREEDOM", 11, "#e8e8e8", "500", SANS, ls=1.6))


@org("Private Shriner", "PS", n=0)
def private_shriner(k):
    k.add(g(scimitar(), 42, 72, 1.25))
    words(k, "SHRINER", 139, 17, NAVY, OLDSERIF, "700", 1.4, x=172, fit=120)


@org("Professional Firefighters", "PF")
def pro_firefighters(k):
    k.add(g(maltese("#e88a2a", "#7a3a0a", "F"), 42, 76, 1.25))
    k.over(text(150, 126, "PROFESSIONAL", 13, NAVY, "700", OLDSERIF, ls=1.2),
           text(150, 140, "FIREFIGHTER", 13, NAVY, "700", OLDSERIF, ls=1.2))


@org("Retired Firefighters", "FM")
def retired_firefighters(k):
    pale = "#e8a0a0"
    k.add(g(path("M-22 6 C-22 -10 -10 -20 4 -20 C16 -20 24 -12 24 2 L30 8 L-28 8 Z", "none", stroke=pale, sw=1.4) +
            text(2, -2, "7", 10, pale, "700", SANS), 40, 58, 1),
          g(maltese("none", pale, "F", pale), 38, 100, .9))
    k.over(text(160, 128, "RETIRED", 13, NAVY, "700", OLDSERIF, ls=1.6),
           text(160, 141, "FIREFIGHTER", 13, NAVY, "700", OLDSERIF, ls=1.6))


@org("Retired Law Officer", "RL", x0=92, x1=232, cd_x=74)
def retired_law(k):
    for i, c in enumerate("RETIRED"):
        k.over(text(18, 46 + i * 12, c, 11, NAVY, "700", OLDSERIF))
    k.add(g(badge(), 252, 62, .9), g(star(0, 0, 13, "#9a9a9a", .5, stroke="#3a3a3a", sw=.8) + circle(0, 0, 5, "#3a3a3a"),
                                     270, 90, 1), g(badge("#b0b0b0"), 248, 96, .7))
    words(k, "LAW OFFICER", 139, 18, "#d86a20", OLDSERIF, "700", 1.2, x=160, fit=150)


@org("Shriner", n=4, x0=96, x1=250)
def shriner(k):
    words(k, "SHRINER", 139, 17, "#3a3a3a", SANS, "700", 2.4, x=165, fit=120)


@la("Zulu Social Aid & Pleasure Club")
def zulu(k):
    k.face = "#ffffff"
    k.add(rect(4, 4, 292, 142, "none", 9, stroke="#1a1a1a", sw=5))
    band(k, 5, 26, "#1a1a1a")
    script(k, "#f2c020", y=23, size=32)
    k.add(path("M22 100 C20 84 24 70 34 66 C30 60 32 50 40 48 C48 46 54 52 52 60 C60 62 64 74 62 86 C64 92 60 100 56 104 "
               "Z", "#1a1a1a"),
          path("M50 50 C56 40 66 44 64 54", "none", stroke="#1a1a1a", sw=3),
          path("M26 70 C18 64 14 56 18 50", "none", stroke="#1a1a1a", sw=2.4))
    serial(k, 5, 92, 287, 106, 64, "#1a1a1a", "#ffffff")
    band(k, 116, 145, "#1a1a1a")
    k.add(rect(5, 116, 290, 3, "#f2c020"))
    k.over(text(150, 136, "ZULU", 22, "#f2c020", "900", OLDSERIF, ls=3, stroke="#8a6a10", sw=.6),
           text(150, 143, "SOCIAL AID & PLEASURE CLUB", 4.6, "#f2c020", "800", SANS))
