"""South Carolina's organisation, cause, sports and school plates, drawn
against the SCDMV plate gallery (Dec 2026) on the shared frame in `sc.py`.
Sponsors' logos become lettering in their colours, a ring seal, a shield or a
generic shape (a fleur-de-lis, a gear wheel, a paw, a lighthouse); real
people become anonymous figures; the Greek-letter organisations get a plain
crest with their letters."""

import math

from kit import BLOCK, CONDENSED, OLDSERIF, SANS, SCRIPT, SERIF, circle, ellipse, g, line, path, poly, rect, star, text
import shapes as sh
from sc import (INK, SCBLUE, WHITE, crescent, eagle, palmetto, panel, plate, sc_flag, sc_map, seal, shield,
                us_flag)

R = "#c8202e"
NAVYB = "#1f3a8a"


def ring(ring_c, field, mark="", band=None, edge=None, r=33):
    return seal(44.5, 75, r, ring_c, field, mark=mark, band=band, edge=edge)


def crest(field, edge, letters, lc=None, motto=None):
    """A plain crest for a Greek-letter organisation: shield, helm and the letters."""
    return (path("M26 52 C26 44 34 40 44.5 40 C55 40 63 44 63 52 Z", "#8a8a8a") + rect(36, 46, 17, 3, INK) +
            shield(22, 52, 45, 48, field, edge, 2) + text(44.5, 82, letters, 14, lc or edge, "900", SERIF) +
            (path("M12 98 L77 98 L72 106 L17 106 Z", edge) + text(44.5, 104.4, motto, 4.6, WHITE, "800", SANS) if motto else ""))


def dnr_seal(cx, cy, r=8):
    """The small green round seal of the S.C. Department of Natural Resources on the wildlife plates."""
    return circle(cx, cy, r, "#2a7a3a", stroke="#c9a23a", sw=.8) + circle(cx, cy, r * .6, "#e8e2b0") + palmetto(cx - r * .3, cy - r * .5, r * .02, "#2a7a3a")


def lighthouse(x, y, s=1.0, a="#141414", b=WHITE):
    """A banded lighthouse, 20 wide and 64 tall, top-left at (x, y)."""
    body = poly([(6, 14), (14, 14), (18, 64), (2, 64)], b, stroke="#5a5a5a", sw=.6)
    stripes = "".join(poly([(6 - i * .8, 14 + i * 10), (14 + i * .8, 14 + i * 10), (14 + i * .8 + .8, 19 + i * 10), (6 - i * .8 - .8, 19 + i * 10)], a)
                      for i in range(5))
    return g(body + stripes + rect(5, 6, 10, 8, "#3a3a3a") + path("M4 6 L10 0 L16 6 Z", a) + rect(3, 13, 14, 2, a), x, y, s)


def figure_bust(c, x, y, s=1.0):
    """An anonymous head and shoulders, 50 wide and 60 tall."""
    return g(circle(25, 18, 13, c) + path("M0 60 C0 40 10 32 25 32 C40 32 50 40 50 60 Z", c), x, y, s)


def gear(cx, cy, r, c, teeth=12):
    out = circle(cx, cy, r * .82, c)
    for i in range(teeth):
        a = 2 * math.pi * i / teeth
        out += g(rect(-r * .12, -r, r * .24, r * .3, c), cx, cy, 1, rotate=math.degrees(a))
    return out


def fish(c, belly, x, y, s=1.0, spot=None):
    """A generic game fish swimming left, 60x26."""
    out = path("M0 13 C10 0 34 -2 46 8 L60 0 L56 13 L60 26 L46 18 C34 28 10 26 0 13 Z", c)
    out += path("M4 15 C16 22 34 22 46 16 C34 24 12 24 4 15 Z", belly) + circle(9, 11, 1.6, INK)
    if spot:
        out += circle(42, 11, 2.6, spot)
    return g(out, x, y, s)


def checkers(x, y, w, h, size, c, opacity=.35):
    return "".join(rect(x + i * size, y + j * size, size, size, c, opacity=opacity)
                   for i in range(int(w / size)) for j in range(int(h / size)) if (i + j) % 2 == 0)


def nascar_word(x, y, size, fill=INK):
    return text(x, y, "NASCAR", size, fill, "900", SANS, style="italic", ls=.5)


def ribbon_shape(c, x, y, s=1.0, edge=None):
    """An awareness ribbon, 30x56, top-left at (x, y)."""
    return g(path("M15 4 C6 4 4 16 10 26 L0 52 L8 56 L15 36 L22 56 L30 52 L20 26 C26 16 24 4 15 4 Z M15 10 C19 10 20 16 15 22 C10 16 11 10 15 10 Z",
                  c, stroke=edge, sw=1 if edge else None), x, y, s)


def fleur(c, x, y, s=1.0):
    """A generic fleur-de-lis, 40x50."""
    return g(path("M20 0 C28 10 28 24 22 34 L18 34 C12 24 12 10 20 0 Z", c) +
             path("M18 30 C8 34 0 26 4 16 C6 24 12 26 18 24 Z", c) + path("M22 30 C32 34 40 26 36 16 C34 24 28 26 22 24 Z", c) +
             rect(8, 34, 24, 4, c) + path("M16 38 L12 50 L18 46 L20 50 L22 46 L28 50 L24 38 Z", c), x, y, s)


def star_of_life(cx, cy, r, c):
    out = ""
    for a in (0, 60, 120):
        out += g(rect(-r * .22, -r, r * .44, r * 2, c), cx, cy, 1, rotate=a)
    return out


def dancer_pair(c):
    """A couple dancing, 40x50."""
    return (circle(12, 6, 4.4, c) + circle(28, 8, 4.4, c) + path("M8 12 L16 12 L18 30 L14 48 L10 48 L12 30 Z", c) +
            path("M24 14 L32 14 L40 44 L18 44 Z", c) + line(16, 16, 26, 18, c, 2.4))


def boat_wheel(cx, cy, r, c):
    out = circle(cx, cy, r, "none", stroke=c, sw=r * .14) + circle(cx, cy, r * .3, c)
    for i in range(8):
        a = math.pi * i / 4
        out += line(cx, cy, cx + r * 1.3 * math.cos(a), cy + r * 1.3 * math.sin(a), c, r * .1)
    return out


def tree_lines(c):
    return "".join(line(44.5, 44, 30 + i * 4, 92, c, 1.6) for i in range(8))


# ------------------------------------------------------------------ plates, in the gallery's order

plate("Alpha Kappa Alpha Sorority, Inc.", "Alpha Kappa Alpha Sorority, Inc.",
      panel("#f4b8c8") + text(44.5, 56, "1908", 10, "#2a8a4a", "800", OLDSERIF) +
      path("M44.5 60 L58 70 L54 86 L44.5 100 L35 86 L31 70 Z", "none", stroke="#2a8a4a", sw=2.4) +
      "".join(circle(44.5 + 9 * math.cos(a / 3), 80 + 12 * math.sin(a / 3), 1.6, "#2a8a4a") for a in range(0, 19)),
      "AK", hs=11)
plate("Alpha Phi Alpha Fraternity", "Alpha Phi Alpha Fraternity, Inc.", crest("#e8c84a", INK, "ΑΦΑ", INK, "ALPHA PHI ALPHA"), "EF", hs=11)
plate("Amateur Radio", "Amateur Radio",
      path("M38 104 L44.5 58 L51 104", "none", stroke="#8a8a8a", sw=1.6) +
      "".join(line(39 + i * .9, 98 - i * 7, 50 - i * .9, 98 - i * 7, "#8a8a8a", 1) for i in range(6)) +
      "".join(path(f"M{44.5 - r} {58 - r * .2} A{r} {r} 0 0 1 {44.5 + r} {58 - r * .2}", "none", stroke="#3a8ad8", sw=2.2) for r in (8, 15, 22)),
      n=7, cx=180)
plate("American Red Cross", "PROUD SUPPORTER",
      circle(44.5, 70, 22, WHITE, stroke="#d8d8d8", sw=2) + rect(39, 56, 11, 28, "#ed1b2e") + rect(30.5, 64.5, 28, 11, "#ed1b2e") +
      text(44.5, 100, "American", 8, "#6a6a6a", "700", SANS) + text(44.5, 108, "Red Cross", 8, "#6a6a6a", "700", SANS),
      "VL")
plate("Ancient Free Masons", "",
      g(sh.square_compass("#8a7a5a"), 19.5, 46, 1.0) + text(44.5, 106, "A. F. M.", 8, INK, "700", OLDSERIF), "HA")
plate("Association for Pupil Transportation", "SC Association for Pupil Transportation",
      ring("#1f8ad8", WHITE, mark=rect(29, 66, 31, 18, "#f2c21e", rx=3) + rect(32, 69, 25, 6, "#a8d8f0") + circle(35, 86, 3, INK) + circle(54, 86, 3, INK) +
           text(44.5, 100, "DON'T BE PASSIN'", 4.4, R, "900", SANS) + text(44.5, 52, "WHEN THE LIGHTS ARE FLASHIN'", 3.6, WHITE, "900", SANS)),
      "APT", cx=208, hs=11)
plate("Autism Awareness", "Autism Awareness",
      lambda k: crescent(20, 50, 6, "#c8a820") + palmetto(26, 44, 1.25, k.lin([(0, "#e8202a"), (.2, "#f2c21e"), (.4, "#2aa84a"), (.6, "#2a6ad8"),
                                                                              (.8, "#e8202a"), (1, "#f2c21e")], x2=1, y2=1)),
      "AN")
plate("Autistic/ Neurodivergent", "Autistic / Neurodivergent",
      circle(44.5, 70, 26, WHITE, stroke=INK, sw=3) +
      "".join(circle(44.5 + dx, 70 + dy, 8.5, INK) for dx, dy in ((-8, -8), (8, -8), (-8, 8))) +
      circle(52.5, 78, 8.5, "#f2c21e") + "".join(line(46, 74 + i * 4, 60, 74 + i * 4, INK, 1.6) for i in range(3)) +
      text(44.5, 107, "Just Bee", 9, INK, "500", SANS),
      "AND", hs=13)
plate("Back The Badge", "BACK THE BADGE",
      star(44.5, 66, 24, "#c9a23a", .45) + ribbon_shape("#1f3a8a", 28, 46, 1.1, edge="#8ab8e8") + text(44.5, 52, "F O P", 6, "#1f3a8a", "900", SANS),
      "SL", hfill="#3a3a3a")
plate("Beaufort Water Festival", "Beaufort Water Festival",
      boat_wheel(44.5, 70, 18, "#1f5aa8") + path("M38 66 L51 66 L44.5 86 Z", "#1f5aa8") +
      rect(16, 94, 57, 10, "#1f5aa8") + text(44.5, 102, "BEAUFORT, SC", 7, WHITE, "900", OLDSERIF) +
      text(44.5, 50, "ANNUAL WATER FESTIVAL", 4.4, "#1f5aa8", "700", SANS),
      "WF")
plate("Beekeepers Association", ("South Carolina", "Beekeepers Association"),
      rect(13, 42, 63, 64, "#f2c21e", rx=2, stroke=INK, sw=1.6) + text(44.5, 56, "SAVE", 12, INK, "900", SANS) +
      text(28, 66, "the", 8, INK, "700", SCRIPT) + g(sh.bee("#f2c21e", INK, WHITE), 34, 56, 1.1) +
      text(44.5, 90, "Honey", 12, INK, "900", SANS) + text(44.5, 103, "Bees", 12, INK, "900", SANS),
      "HB")
plate("Boy Scouts of America", "Boy Scouts of America",
      fleur("#c8202e", 22.5, 46, 1.1) + g(eagle("#1f3a8a"), 30, 64, .5),
      "BP", hs=13)
plate("Boykin Spaniel Foundation", "BOYKIN SPANIEL FOUNDATION",
      g(sh.dog_head("#7a4a2a", "#4a2a14"), 8, 44, 1.35),
      "BY", hs=11)
plate("Breast Cancer Awareness", "Breast Cancer Awareness",
      path("M12 48 C30 42 52 52 74 44 L74 86 C52 94 30 84 12 90 Z", SCBLUE) + palmetto(34, 52, .5, WHITE) + crescent(20, 56, 4, WHITE, SCBLUE) +
      ribbon_shape("#f08ab8", 34, 58, .9),
      "CB", hs=13)
plate("Camp Sertoma", ("Camp Sertoma", "Serving South Carolina's Children"),
      ring("#1f5aa8", "#f2d21e", mark=circle(44.5, 75, 14, WHITE) + path("M36 80 L44.5 70 L53 80 L53 86 L36 86 Z", "#1f5aa8") +
           text(44.5, 53, "SERVICE TO MANKIND", 4.2, WHITE, "800", SANS)),
      "KS")
plate("Carolina Panthers", "Carolina Panthers",
      path("M12 70 C16 54 34 46 50 50 L66 46 L60 56 C68 62 70 72 64 80 L56 76 L50 84 C36 88 18 84 12 70 Z", "#0085ca", stroke=INK, sw=1.6) +
      path("M22 66 L30 64 L28 68 Z", WHITE) +
      text(44.5, 100, "KEEP POUNDING", 8.6, "#0085ca", "900", SANS, style="italic"),
      "CF")
plate("Catawba Nation", "CATAWBA NATION",
      ring("#c8202e", "#2a8a3a", mark=circle(44.5, 75, 17, "#f2e6b0") + path("M38 88 L44.5 62 L51 88 Z", "#c88a2a") + circle(44.5, 68, 3, "#8a4a1a"),
           band="#f2c21e"),
      "CNN", hfill="#3a3a3a")
plate("Charleston Animal Society", "Charleston Animal Society",
      text(44.5, 66, "No Kill", 15, "#8ac83a", "500", SANS) + text(44.5, 78, "South Carolina", 8, "#8ac83a", "500", SANS) +
      path("M18 98 C14 86 26 82 30 90 C34 82 46 86 40 98 L29 106 Z", "#8ac83a") + text(56, 100, "2024", 13, "#8ac83a", "500", SANS),
      "NS", hs=12)
plate("Chase Away Childhood Cancer", "Chase Away Childhood Cancer",
      sc_map(10, 50, 70, "#7a2a8a") + ribbon_shape("#f2c21e", 38, 56, .7),
      "AQ", hs=11)
plate("Children's Hospital of Greenville Health System", "Children’s Hospital",
      circle(44.5, 75, 32, "#8ad8a8") + circle(44.5, 75, 28, "none", stroke=WHITE, sw=1.4) +
      "".join(g(path("M0 0 L-3 -22 L3 -22 Z", WHITE), 44.5, 78, 1, rotate=a) for a in range(-70, 71, 20)) +
      path("M30 80 C30 98 59 98 59 80 Z", WHITE) + text(44.5, 92, "GHS", 9, "#4aa86a", "800", SERIF),
      "BB")
plate("Choose Life SC", "Choose Life S.C.",
      circle(30, 70, 16, "#f6dcc0", stroke="#2a4ab8", sw=2) + circle(58, 76, 16, "#8a5a3a", stroke="#3a2a1a", sw=2) +
      "".join(circle(30 + 14 * math.cos(a / 3), 70 + 14 * math.sin(a / 3), 3.4, "none", stroke="#2a4ab8", sw=1.6) for a in range(-12, 0, 2)) +
      path("M66 60 L74 56 L72 64 Z", "#e8206a") + circle(25, 70, 1.6, INK) + circle(35, 70, 1.6, INK) + circle(53, 76, 1.6, INK) +
      circle(63, 76, 1.6, INK) + path("M25 77 C28 80 32 80 35 77", "none", stroke=R, sw=1.2) + path("M53 83 C56 86 60 86 63 83", "none", stroke=R, sw=1.2),
      "PL", hs=19)
plate("Coastal Conservation Association", "Coastal Conservation Association",
      circle(36, 88, 15, "#f6e8c8", stroke="#a82a2a", sw=3) + text(36, 92, "CCA", 8, "#a82a2a", "900", SERIF) +
      g(path("M0 22 C0 6 14 0 28 4 C44 8 52 18 54 24 L66 14 L64 28 L68 42 L54 32 C44 42 20 46 6 36 C2 32 0 28 0 22 Z", "#2aa86a") +
        path("M4 30 C16 42 40 42 54 30 C42 46 14 46 4 30 Z", "#f2d21e") + path("M8 4 C16 -4 34 -2 40 6 C30 2 18 4 8 4 Z", "#1f7a4a") +
        circle(10, 16, 2.2, INK), 10, 44, .95),
      "MW", hs=11)
plate("Connie Maxwell Children's Ministry", "Connie Maxwell Children’s Ministries",
      circle(44.5, 76, 28, "none", stroke="#2aa8c8", sw=3) + star(30, 52, 6, "#2aa8c8", .3, points=4) +
      g(sh.paper_dolls("#2aa8c8"), 17, 58, 1.0),
      "CM", hs=11)


def raceway_bg(k):
    return rect(4, 36, 110, 100, k.lin([(0, "#d8d8d8"), (1, "#ffffff")], x2=1, y2=0)) + checkers(4, 36, 110, 100, 10, "#8a8a8a", .25)


plate("Darlington Established 1950",
      "", under=raceway_bg,
      art=path("M14 70 L22 58 L68 58 L76 70 L68 88 L22 88 Z", "#3a3a3a", stroke=WHITE, sw=1.6) + text(44.5, 70, "DARLINGTON", 8.4, WHITE, "900", CONDENSED) +
      rect(30, 73, 29, 5, R) + text(44.5, 77, "EST. 1950", 4.4, WHITE, "800", SANS) + text(44.5, 85, "RACEWAY", 6, WHITE, "800", SANS),
      stack="DR", over="".join(poly([(108 + i * 7, 26), (114 + i * 7, 12), (118 + i * 7, 12), (112 + i * 7, 26)], c)
                            for i, c in enumerate(("#1f1f1f", "#f2c21e", R, "#2a6ad8"))) + nascar_word(176, 25, 18))
plate("Darlington Raceway", "DARLINGTON RACEWAY", under=raceway_bg,
      art=text(44.5, 76, "DARLINGTON", 13, R, "900", CONDENSED, style="italic", stroke=WHITE, sw=1) +
      text(44.5, 88, "too tough to tame", 7.4, R, "700", SCRIPT, style="italic"),
      stack="DR", hfamily=CONDENSED, hs=17)
plate("Darlington: Too Tough To Tame", "",
      under=lambda k: rect(4, 36, 112, 104, k.lin([(0, "#8a9aa8"), (.6, "#d8d8d8"), (1, "#ffffff")], x2=1, y2=0)) +
      path("M4 100 C40 70 80 60 116 56 L116 76 C80 80 40 100 20 140 L4 140 Z", "#7a7a7a", opacity=.6) +
      text(40, 118, "DAR", 34, "#c8202e", "900", BLOCK, style="italic", opacity=.8),
      art=rect(10, 42, 50, 14, "#1f1f1f") + "".join(rect(12 + i * 4, 42, 2, 14, c) for i, c in enumerate(("#f2c21e", R, "#2a6ad8"))) +
      nascar_word(42, 54, 9.6, WHITE),
      stack="DA",
      over=text(150, 22, "DARLINGTON", 13, R, "900", CONDENSED, style="italic") + text(150, 30, "too tough to tame", 6, R, "700", SCRIPT, style="italic"))
plate("Delta Sigma Theta", "Delta Sigma Theta Sorority, Inc.", crest(WHITE, "#c8202e", "ΔΣΘ", "#c8202e", "DELTA SIGMA THETA"), "DP", hs=11)
plate("Donate Life", "Become an organ and tissue donor",
      rect(13, 44, 63, 62, "#c8e8b8", stroke=INK, sw=3) + rect(13, 44, 63, 28, "#2a8ad8", stroke=INK, sw=3) +
      text(44.5, 64, "DONATE", 14, WHITE, "900", BLOCK, stroke=INK, sw=1.2) + text(44.5, 100, "LIFE", 26, "#2a8ad8", "900", BLOCK, stroke=INK, sw=1.4),
      "DL", hs=11)
plate("Dr. Mary McLeod Bethune", ("Dr. Mary McLeod Bethune", "1875 - 1955"),
      lambda k: rect(9, 40, 71, 70, k.lin([(0, "#e8e8ea"), (1, "#a8b0b8")], x2=1, y2=1)) + figure_bust("#5a4a42", 20, 50, .95) +
      path("M28 66 C28 54 50 52 54 62", "none", stroke="#f2f2f2", sw=4),
      "MM", hs=11)
plate("Driven By The Arts", "Driven by the Arts",
      sc_map(10, 50, 70, "#2a6ad8") + "".join(line(14 + i * 6, 56 + (i % 3) * 3, 18 + i * 6, 96 - (i % 4) * 6, "#5a9ae8", 2, .7) for i in range(10)) +
      palmetto(38, 58, .55, WHITE) + crescent(30, 60, 4, WHITE, "#2a6ad8"),
      "BE", hs=17)
plate("Drivers For a Cure", "Drivers For A Cure",
      "".join(g(ribbon_shape(c, -7.5, -32, .5), 44.5, 70, 1, rotate=a)
              for a, c in ((0, "#8a8a8a"), (45, "#2aa8a8"), (90, "#e8822a"), (135, "#7a2a8a"), (180, "#f2c21e"), (225, "#2a6ad8"), (270, "#e84a8a"), (315, "#3a8a3a"))) +
      text(44.5, 108, "CANCER", 9, INK, "900", SANS),
      "AY", hs=17)
plate("Ducks Unlimited", "Ducks Unlimited", g(sh.duck_head_outline("#5a7a2a"), 12, 48, 1.1), "DU", 4, hs=17)
plate("Eagle Scouts of America", "Eagle Scouts of America",
      ellipse(44.5, 75, 30, 34, "#c8202e") + ellipse(44.5, 75, 23, 27, WHITE) + g(eagle("#1f3a8a"), 26, 62, .62) +
      text(44.5, 52, "EAGLE SCOUT", 5, WHITE, "800", SANS),
      "BP", hs=13)
plate("Emergency Medical Services", "Emergency Medical Services",
      star_of_life(44.5, 74, 32, "#2a6ad8") + palmetto(38, 56, .45, WHITE),
      "EA", hs=11)
plate("Emergency Medical Technician", "EMT", "", pre="EM", cx=142, hs=17)
plate("Endangered Species", "SC Protects Endangered Species",
      g(ellipse(20, 18, 16, 12, "#6a6a3a") + ellipse(20, 18, 12, 9, "#8a8a4a") + ellipse(38, 12, 6, 5, "#6a6a3a") +
        path("M8 10 L0 2 L6 12 Z", "#6a6a3a") + path("M30 26 L36 34 L28 28 Z", "#6a6a3a") + path("M6 24 L0 32 L10 28 Z", "#6a6a3a"), 10, 58, 1.1) +
      dnr_seal(64, 92, 10),
      pre="K", hs=11)
plate("Firefighter", "South Carolina Firefighter", g(sh.maltese_cross("#c8202e", WHITE), 10, 41, 1.24), "FF", 4, hs=13)
plate("First in Golf", "First in Golf",
      text(44.5, 48, "SOUTH CAROLINA", 5, INK, "800", SANS) + sc_map(12, 60, 66, "#2a8a6a") + rect(14, 68, 34, 8, "#c8202e") +
      text(31, 74, "JUNIOR GOLF", 4.6, WHITE, "800", SANS) + g(sh.hiker(INK), 44, 50, .45) + text(44.5, 108, "FOUNDATION", 5, INK, "700", SANS),
      "GF", hs=17)
plate("Forestry Association of South Carolina", "Forestry Association of SC",
      tree_lines("#2a8a5a") + text(44.5, 100, "Forestry", 11, "#2a8a5a", "500", SERIF) + text(44.5, 108, "Association", 8.6, "#2a8a5a", "500", SERIF),
      "FR", hs=13)
plate("Fraternal Order of Police", ("Fraternal Order of Police", "Law Is A Safeguard of Freedom"),
      star(44.5, 75, 34, "#c9a23a", .5) + circle(44.5, 75, 14, "#2a5ab0") + text(44.5, 80, "FOP", 11, "#f2c21e", "900", SERIF),
      "LE", hs=11)
plate("Friends of Hunting Island State Park", "Friend of Hunting Island",
      rect(14, 44, 60, 62, "#c8dcea") + lighthouse(36, 46, .9, "#3a4a6a", "#e8eef4") +
      "".join(g(palmetto(0, 0, .45, "#3a5a6a"), x, 82) for x in (16, 54, 62)),
      "HI", 4, hs=13)
plate("Gone Fishing", "Gone Fishing",
      fish("#c86a2a", "#f2c88a", 10, 52, 1.1, INK) + dnr_seal(60, 94, 10),
      "RF", 4, hs=17)
plate("Heritage Classic Foundation", "Heritage Classic",
      circle(28, 52, 4.4, "#e8c4a0") + rect(23, 46, 10, 3, INK) + path("M22 58 L34 58 L36 82 L20 82 Z", "#c8202e") +
      path("M22 82 L26 104 M34 82 L31 104", "none", stroke=WHITE, sw=4) + path("M22 82 L26 104 M34 82 L31 104", "none", stroke="#3a3a3a", sw=1) +
      line(38, 62, 30, 100, "#5a5a5a", 1.4) + rect(46, 70, 20, 28, "#1f3a8a") + text(56, 87, "PGA", 5.4, WHITE, "800", SANS),
      "HH", 4, hs=13)
plate("HL Hunley", "H.L. Hunley",
      sc_map(12, 50, 66, "#a8cce8") + g(path("M0 8 C0 2 6 0 30 0 C44 0 50 4 50 8 C50 12 44 16 30 16 C6 16 0 14 0 8 Z", "#5a6a7a") +
                                        rect(14, -4, 4, 5, "#5a6a7a") + rect(32, -4, 4, 5, "#5a6a7a"), 18, 66, .9),
      "HL", 4, hs=17)
plate("Homeownership: The American Dream", "Homeownership: The American Dream",
      rect(16, 44, 56, 50, "#1f5aa8") + path("M26 74 L44.5 56 L63 74 L63 88 L26 88 Z", WHITE) + rect(40, 76, 9, 12, "#1f5aa8") +
      text(44.5, 104, "REALTOR", 9, "#1f5aa8", "700", SANS),
      "AH", hs=11)
plate("In Reason We Trust", "In Reason We Trust", us_flag(12, 54, 62, 36, 4), "FT", 4, hs=13)
plate("Kappa Alpha Psi", "Kappa Alpha Psi",
      crest("#f2ead8", "#a8202a", "ΚΑΨ", "#a8202a") + path("M6 96 L22 90 L22 100 Z", "#a8202a") + path("M83 96 L67 90 L67 100 Z", "#a8202a"),
      "KM", hs=17)
plate("Kiwanis International Foundation", "Kiwanis International",
      ellipse(44.5, 75, 34, 22, "#1f3a8a") + circle(44.5, 75, 16, "#f2c21e") +
      text(44.5, 83, "K", 22, "#1f3a8a", "900", SERIF) + text(44.5, 60, "KIWANIS", 4.4, WHITE, "800", SANS),
      "KI", hs=17)
plate("Lions International", "“We Serve”",
      circle(44.5, 75, 25, "#f2c21e") + circle(44.5, 75, 18, "#4a2a8a") + text(44.5, 86, "L", 26, "#f2c21e", "900", SERIF) +
      text(44.5, 58, "LIONS", 6, "#4a2a8a", "900", SANS) + text(44.5, 98, "INTERNATIONAL", 4.4, "#4a2a8a", "800", SANS) +
      ellipse(15, 74, 6, 10, "#c8902a") + ellipse(74, 74, 6, 10, "#c8902a"),
      "LN", hs=17)
plate("Marine Corps League", "Marine Corps League",
      ring("#c8202e", WHITE, mark=circle(44.5, 75, 14, "#c9a23a") + line(44.5, 62, 44.5, 90, "#5a4a1a", 2) + g(eagle("#5a4a1a"), 32, 58, .42) +
           text(44.5, 52, "MARINE CORPS LEAGUE", 4, WHITE, "800", SANS) + text(44.5, 103, "SEMPER FIDELIS", 4, WHITE, "800", SANS), edge=INK),
      "SF", 4, hs=13)
plate("Morris Island Lighthouse", "Morris Island Lighthouse",
      lambda k: rect(12, 42, 64, 66, k.lin([(0, "#f4f0f4"), (1, "#d8a0c8")], x2=1, y2=0)) + lighthouse(34, 44, 1.0) +
      rect(12, 104, 64, 4, "#5a6a7a"),
      "LH", hs=13)
plate("Mothers Against Drunk Driving", "Mothers Against Drunk Driving",
      path("M12 70 L22 50 L30 62 L40 42 L46 58 L60 46 L58 64 L76 62 L64 76 L74 92 L56 86 L52 104 L42 90 L28 102 L28 86 L10 88 L22 76 Z", "#e8202a") +
      path("M34 66 L48 66 L44 80 L38 80 Z", WHITE) + rect(40, 80, 2, 10, WHITE),
      "DS", hs=11)
plate("Motorcycle Awareness Alliance", "Motorcycle Awareness Alliance",
      rect(12, 44, 66, 62, "#f2ea1e") + text(44.5, 58, "LOOK TWICE", 10, INK, "900", CONDENSED) + text(44.5, 102, "SAVE A LIFE", 10, INK, "900", CONDENSED) +
      circle(26, 86, 7, "none", stroke=INK, sw=2.4) + circle(62, 86, 7, "none", stroke=INK, sw=2.4) +
      path("M26 86 L36 74 L52 74 L62 86 M40 74 L44 64 L50 66 L50 74", "none", stroke=INK, sw=3),
      "NW", hs=11)
plate("Multiple Sclerosis Society", "National MS Society",
      path("M12 48 C30 44 60 46 76 50 C70 62 30 66 12 60 Z", "#f28a2a", opacity=.85) + text(40, 64, "MS", 22, "#f28a2a", "900", SANS, style="italic") +
      text(14, 80, "National", 6, INK, "600", SANS, anchor="start") + text(14, 88, "Multiple Sclerosis", 6, INK, "600", SANS, anchor="start") +
      text(14, 96, "Society", 6, INK, "600", SANS, anchor="start"),
      "JM", hs=15)
plate("MUSC Children's Hospital", "MUSC Children’s Health",
      crescent(48, 50, 9, "#5ab8e8") + circle(30, 62, 5, "#5ab8e8") + path("M24 70 L36 70 L38 104 L22 104 Z", "#5ab8e8") +
      line(34, 70, 44, 54, "#5ab8e8", 3) + circle(46, 74, 4, "#5ab8e8") + path("M42 80 L50 80 L52 104 L40 104 Z", "#5ab8e8") + line(48, 80, 40, 62, "#5ab8e8", 2.6),
      "MU", hs=13)
plate("NASCAR", "",
      art="".join(path(f"M{6 + i * 12} 140 L{46 + i * 12} 36 L{54 + i * 12} 36 L{14 + i * 12} 140 Z", c)
                  for i, c in enumerate(("#f2c21e", "#e8202a", "#e8202a", "#2a6ad8"))),
      stack="NZ", over=nascar_word(150, 26, 20))
plate("National Wild Turkey Federation", "National Wild Turkey Federation",
      path("M12 46 L76 46 L72 90 C60 104 30 104 18 90 Z", "#1f3a5a") +
      "".join(line(44.5, 96, 44.5 + 30 * math.cos(math.radians(a)), 96 - 44 * math.sin(math.radians(a)), WHITE, 1.2) for a in range(40, 141, 12)) +
      circle(44.5, 76, 8, WHITE) + circle(46, 68, 4, WHITE),
      "WT", hs=11)
plate("No More Homeless Pets", "No More Homeless Pets",
      rect(12, 92, 66, 12, "#2aa8a8") + g(sh.dog_sitting("#f2f2f2", "#c86a2a"), 14, 40, .9) + g(sh.cat_sitting("#9aa0a8", WHITE), 44, 52, 1.0),
      "SN", hs=13)
plate("Northwestern High School", "Northwestern High School",
      path("M18 70 C18 48 60 42 66 64 L66 96 L50 98 L50 88 L36 88 L30 104 L20 100 Z", "#5a2a8a") +
      path("M20 56 C24 40 54 34 70 48 C62 44 40 44 28 60 Z", "#f2c21e") + rect(36, 70, 26, 8, "#f2c21e") +
      circle(52, 66, 2, WHITE),
      "HS", pre="B", n=4, hs=11)
plate("Nurses Foundation", "Nurses Care",
      circle(44.5, 75, 30, "#f2c21e") + circle(44.5, 75, 26, WHITE) + sc_map(25, 58, 40, "#2a6ad8") +
      path("M30 90 C36 84 54 84 60 90 L66 86 L62 92 L28 92 Z", "#f2c21e"),
      "NF", hs=17)
plate("Omega Psi Phi", "Omega Psi Phi Fraternity",
      rect(12, 44, 66, 62, "#f2c84a") + crest("#5a2a8a", "#f2c84a", "ΩΨΦ", "#f2c84a"),
      "MS", hs=13)
plate("Our Farms Our Future", "Our Farms - Our Future",
      rect(9, 40, 71, 66, "#a8d8f0") + circle(66, 52, 9, "#f2c21e") + rect(9, 86, 71, 20, "#6ab84a") + g(sh.barn(), 12, 50, .75),
      "AG", hs=13)
plate("Palmetto Health Children's Hospital", "Palmetto Health Children’s Hospital",
      rect(18, 42, 52, 64, "#00a29a") + text(44.5, 54, "PALMETTO", 7.4, WHITE, "900", SANS) + text(44.5, 63, "HEALTH", 7.4, WHITE, "900", SANS) +
      circle(44.5, 78, 9, WHITE) + "".join(line(44.5 + 11 * math.cos(a / 2), 78 + 11 * math.sin(a / 2), 44.5 + 15 * math.cos(a / 2), 78 + 15 * math.sin(a / 2), WHITE, 1.4)
                                           for a in range(0, 13)) +
      text(44.5, 98, "Children's", 7, WHITE, "800", SCRIPT) + text(44.5, 104, "HOSPITAL", 5, WHITE, "800", SANS),
      "WD", hs=11)
plate("Parrothead", "Parrothead",
      rect(12, 42, 66, 64, "#f6eeb0") + crescent(24, 52, 6, "#c8a84a", "#f6eeb0") + palmetto(40, 46, .7, "#a8884a") +
      ellipse(32, 92, 9, 14, "#3aa84a", rotate=-30) + ellipse(52, 94, 9, 14, "#3aa84a", rotate=-30) +
      ellipse(32, 92, 6, 10, "#f2d27a", rotate=-30) + ellipse(52, 94, 6, 10, "#f2d27a", rotate=-30) + circle(34, 88, 3, "#e8502a") + circle(54, 90, 3, "#e8502a"),
      "AZ", hs=17)
plate("Penn Center", "Penn Center",
      path("M20 96 C20 76 26 60 44.5 58 C63 60 69 76 69 96 L74 104 L15 104 Z", "#e8302a") + circle(44.5, 106, 4, "#e8302a") +
      text(44.5, 54, "PENN", 13, "#e8302a", "500", OLDSERIF) + text(56, 60, "Center", 5, "#e8302a", "500", SANS) +
      text(38, 80, "18", 12, WHITE, "500", OLDSERIF) + text(50, 92, "62", 12, WHITE, "500", OLDSERIF),
      "PN", hs=17)
plate("Phi Beta Sigma", "Phi Beta Sigma Fraternity, Inc.",
      ring("#2a6ad8", WHITE, mark=shield(34, 62, 21, 24, "#a8c8f0", "#2a6ad8", 1) + text(44.5, 80, "ΦΒΣ", 8, "#1f3a8a", "900", SERIF) +
           text(44.5, 52, "PHI BETA SIGMA", 4.2, WHITE, "800", SANS)),
      "SI", hs=11)
plate("Play Tennis!", "Play Tennis!",
      ring("#1f3a8a", WHITE, mark=sc_map(22, 62, 46, "#2a8a3a") + circle(60, 64, 5, "#d8f23a") +
           text(44.5, 52, "SOUTH CAROLINA", 4.4, WHITE, "800", SANS) + text(44.5, 101, "TENNIS FOUNDATION", 4, WHITE, "800", SANS)),
      "TS", hs=17)
plate("Powering the Palmetto State", "Powering the Palmetto State",
      lambda k: rect(12, 42, 66, 66, k.lin([(0, "#7ac0e8"), (.55, "#f2c26a"), (1, "#e8902a")]), rx=6) + g(sh.lineman_pole(INK), 14, 44, .6),
      "LW", hs=12)
plate("Prince Hall Masons", "",
      rect(14, 44, 8, 52, "#e8c21e") + rect(67, 44, 8, 52, "#e8c21e") + circle(18, 42, 4, "#e8c21e") + circle(71, 42, 4, "#e8c21e") +
      rect(24, 70, 42, 22, "#1f3a8a") + g(sh.square_compass("#e8c21e"), 26, 48, .76) + rect(10, 96, 70, 6, "#e8c21e"),
      "TM")
plate("Prince Hall Order of the Eastern Star", "",
      "".join(g(poly([(0, 0), (-9, -24), (9, -24)], c), 44.5, 72, 1, rotate=a) for a, c in
              ((180, "#2a6ad8"), (252, "#f2c21e"), (324, "#f2f2f2"), (36, "#2a8a3a"), (108, "#c8202e"))) +
      circle(44.5, 72, 9, WHITE, stroke=INK, sw=.8) + text(44.5, 75, "PHA", 4.8, INK, "800", SANS) + text(44.5, 106, "PHA", 6, "#1f3a8a", "800", SANS),
      "RA")
plate("Protect Wild Dolphins Alliance", "Protect Wild Dolphins Alliance Inc.",
      lambda k: circle(44.5, 74, 32, k.lin([(0, "#f2c26a"), (.35, "#5ab8d8"), (1, "#1f6a9a")])) +
      path("M26 104 C20 84 28 62 46 56 L50 48 L54 58 C64 62 66 70 62 76 L54 74 C46 80 42 92 44 104 Z", "#8a9aa8") +
      path("M54 74 L68 70 L56 68 Z", "#8a9aa8"),
      "AX", hs=11)
plate("Public Education", "Public Education: A Great Investment",
      path("M44.5 58 C30 48 14 58 18 80 C22 98 34 106 44.5 100 C55 106 67 98 71 80 C75 58 59 48 44.5 58 Z", "#c8202e") +
      path("M44.5 58 L46 46", "none", stroke="#5a3a1a", sw=2) + path("M47 50 C54 42 64 44 66 48 C58 52 52 52 47 50 Z", "#3a8a3a"),
      "EU", hs=11)
plate("Quality Deer Management", "Quality Deer Management Association",
      g(sh.deer_head(INK, INK, INK), 12, 38, .7) + text(44.5, 108, "QDMA", 7, INK, "700", OLDSERIF),
      "QD", hs=11)
plate("Reduce Reuse Recycle", "Reduce Reuse Recycle",
      rect(12, 42, 66, 66, "#a8d8f0") + rect(12, 92, 66, 16, "#6ab84a") +
      "".join(g(path("M-14 8 L-2 -14 L6 -10 L-4 8 Z", "#6ac83a", stroke="#2a8a3a", sw=1), 44.5, 70, 1, rotate=a) for a in (0, 120, 240)),
      "CR", hs=13)
plate("Respiratory Therapy", "Respiratory Therapy",
      circle(44.5, 74, 32, "#1f3a5a", stroke="#c9a23a", sw=2) +
      path("M42 54 L42 66 C34 58 20 64 20 82 C20 96 32 100 40 92 Z", "#3a7aa8") + path("M47 54 L47 66 C55 58 69 64 69 82 C69 96 57 100 49 92 Z", "#3a7aa8") +
      line(44.5, 50, 44.5, 66, "#c86a3a", 2.4),
      "RL", hs=13)
plate("Riverbanks Zoo & Garden", "Riverbanks Society",
      "".join(g(circle(10, 4, 3, "#f2603a") + path("M10 6 C4 16 14 20 10 28 C18 30 26 26 22 20", "none", stroke="#f2603a", sw=2.6) +
                ellipse(20, 26, 9, 5, "#f2603a") + line(18, 30, 18, 48, "#f2603a", 1.2) + line(22, 30, 24, 48, "#f2603a", 1.2), x, 42)
              for x in (10, 30, 50)) +
      text(44.5, 98, "RIVERBANKS", 9, "#1f3a8a", "900", SANS) + text(44.5, 107, "ZOO & GARDEN", 8, "#1f3a8a", "900", SANS),
      "RZ", hs=17)
plate("Rocky Mountain Elk Foundation", "Rocky Mountain Elk Foundation",
      path("M10 75 C10 56 30 48 50 50 C70 52 79 64 79 75", "none", stroke=INK, sw=3) +
      g(sh.deer_head("#f2f2f2", "#f2f2f2", INK), 20, 42, .55) + text(36, 96, "RMEF", 11, "#c8202e", "900", SANS),
      "RM", hs=11)
plate("Ronald McDonald House Charities", "Ronald McDonald House Charities",
      path("M20 74 L44.5 52 L69 74 L69 96 L20 96 Z", "#f2c21e", stroke="#c8202e", sw=2) + rect(38, 80, 13, 16, "#c8202e") +
      path("M44.5 48 C40 40 32 46 44.5 54 C57 46 49 40 44.5 48 Z", "#c8202e") +
      text(44.5, 102, "Ronald McDonald", 5, INK, "700", SANS) + text(44.5, 108, "House Charities", 5, INK, "700", SANS),
      "RH", hs=11)
plate("Rotary International", "Service Above Self",
      gear(44.5, 74, 32, "#f2b21e") + circle(44.5, 74, 20, "#1f4a9a") + circle(44.5, 74, 14, "#f2b21e") +
      "".join(line(44.5, 74, 44.5 + 14 * math.cos(a * math.pi / 3), 74 + 14 * math.sin(a * math.pi / 3), "#1f4a9a", 2) for a in range(6)) +
      circle(44.5, 74, 4, "#1f4a9a"),
      pre="R", hs=17)
plate("SC Ancient Free and Accepted Masons", "",
      rect(14, 46, 62, 10, "#7a4ab8") + rect(16, 56, 6, 44, "#7a4ab8") + rect(68, 56, 6, 44, "#7a4ab8") +
      g(sh.square_compass("#c9a23a"), 23, 58, .86) + text(44.5, 106, "UZA", 5, "#7a4ab8", "800", SANS),
      "WS")
plate("SC Aviation Association- Hall of Fame", "SC Aviation Association",
      g(path("M0 10 L20 8 L34 0 L38 0 L32 8 L50 9 L56 4 L58 4 L56 12 L58 18 L56 18 L50 14 L32 15 L38 22 L34 22 L20 14 L0 13 Z", INK), 16, 44, .9) +
      text(44.5, 76, "Aviation", 11, INK, "900", OLDSERIF) + text(44.5, 90, "Hall of", 11, INK, "900", OLDSERIF) + text(44.5, 104, "Fame", 11, INK, "900", OLDSERIF),
      "HF", hs=13)
plate("SC Cattlemen's Association", "SC Cattlemans Association",
      rect(12, 42, 66, 64, "#e8f2f8") + rect(12, 94, 66, 12, "#6ab84a") + circle(66, 54, 10, WHITE, stroke=INK, sw=1) +
      g(sh.horse_standing("#8a5a2a"), 14, 58, .4) + circle(34, 60, 3, "#e8c4a0") + rect(30, 55, 8, 2, "#8a5a2a") +
      ellipse(40, 96, 10, 6, "#7a3a1a") + ellipse(60, 94, 10, 6, "#a85a2a"),
      "CA", hs=12)
plate("SC Chiropractic Association", "Hands on Healing",
      ring(INK, WHITE, mark=sc_map(26, 62, 38, INK) + line(44.5, 60, 44.5, 92, WHITE, 1.4) +
           path("M40 66 C48 70 40 76 48 80 C40 84 48 88 44.5 92", "none", stroke=WHITE, sw=1)),
      "DC", 4, hs=17)
plate("SC Concerns of Police Survivors", "Carolina Concerns of Police Survivors",
      sc_map(10, 48, 66, "#2a2a2a") + "".join(rect(12, 52 + i * 6, 50, 2.2, WHITE, opacity=.8) for i in range(6)) +
      rect(12, 52 + 3 * 6, 50, 2.2, "#2a6ad8") + circle(52, 82, 13, "#2a5ab0", stroke=WHITE, sw=1.4) + text(52, 85, "C.O.P.S", 5, WHITE, "900", SANS),
      "CW", hs=11)
plate("SC Elks Foundation", "South Carolina Elks Association",
      path("M18 60 C24 40 70 40 72 62", "none", stroke="#c8202e", sw=4) +
      path("M18 88 C24 108 70 108 72 86", "none", stroke="#c8202e", sw=4) +
      text(42, 82, "Elks", 22, "#2a7ad8", "900", SANS, style="italic", rotate=-12) + text(50, 98, "usa", 8, "#2a7ad8", "800", SANS, style="italic"),
      "LK", 4, hs=11)
plate("SC Equality", "SC Equality",
      sc_map(14, 54, 62, "#9ab0c8") + path("M10 82 C14 58 60 50 76 66 C64 58 26 62 18 84 Z", "#c8d82a") +
      path("M76 66 C70 86 40 100 14 92 C40 94 64 84 76 66 Z", "#a8c81e"),
      "EQ", hs=17)
plate("SC Sheriffs' Association", "SC Sheriffs’ Association",
      star(44.5, 72, 33, "#e8c21e", .5, points=7, stroke="#8a6a1a", sw=1) + circle(44.5, 72, 13, "#c8202e", stroke="#e8c21e", sw=2) +
      circle(44.5, 72, 7, "#2a6ad8"),
      "SA", hs=17)
plate("SC Stands With Israel", "SOUTH CAROLINA STANDS WITH ISRAEL",
      line(20, 54, 54, 104, "#8a8a8a", 1.6) + line(68, 54, 34, 104, "#8a8a8a", 1.6) +
      rect(14, 52, 26, 18, WHITE, stroke="#9aa0a8", sw=.6) + rect(14, 54, 26, 2.4, "#1f5ad8") + rect(14, 66, 26, 2.4, "#1f5ad8") +
      star(27, 61, 4, "none", .58, points=6) + poly([(27, 56.5), (31, 63.5), (23, 63.5)], "none", stroke="#1f5ad8", sw=.8) +
      poly([(27, 65.5), (31, 58.5), (23, 58.5)], "none", stroke="#1f5ad8", sw=.8) + sc_flag(48, 52, 26, 18),
      "II", hs=10)
plate("SC Troopers Association", "SC Troopers Association",
      path("M22 50 C30 46 38 44 44.5 42 C51 44 59 46 67 50 L72 66 C70 84 60 98 44.5 106 C29 98 19 84 17 66 Z", "#e8d898", stroke="#a8984a", sw=1.4) +
      circle(44.5, 76, 13, "#d8c878", stroke="#a8984a", sw=1) + text(44.5, 58, "TROOPER", 6, "#7a6a2a", "800", SERIF),
      "RS", hs=13)
plate("Shag", "State Dance",
      ring("#5aa0d8", WHITE, mark=circle(44.5, 75, 20, "#f2e8c8") + g(dancer_pair(INK), 24.5, 54, 1.0) +
           text(44.5, 52, "THE SHAG", 4.6, WHITE, "800", SANS) + text(44.5, 102, "SOUTH CAROLINA STATE DANCE", 3, WHITE, "800", SANS)),
      "SH", 4, hs=17)
plate("Share the Road", "Share the Road",
      sc_map(16, 44, 64, "#5ab8e8") + circle(28, 76, 9, "none", stroke=INK, sw=2.4) + circle(62, 76, 9, "none", stroke=INK, sw=2.4) +
      path("M28 76 L40 62 L56 62 L62 76 M40 62 L36 54", "none", stroke=INK, sw=2.4) + circle(48, 48, 4, INK) + path("M40 54 L52 52 L54 62", "none", stroke=INK, sw=4) +
      text(44.5, 96, "PALMETTO", 8, "#1f6ad8", "900", SANS, style="italic") + text(44.5, 105, "CYCLING COALITION", 6, "#1f6ad8", "900", SANS, style="italic"),
      "BK", hs=17)
plate("Shriners", "Shriners",
      circle(44.5, 75, 31, "#2a8a3a") + path("M22 66 C30 98 59 98 67 66 C59 84 30 84 22 66 Z", "#f2c21e") +
      path("M34 56 L55 56 L52 70 L37 70 Z", "#c8202e") + line(52, 56, 58, 48, INK, 1.2) + star(44.5, 92, 6, "#c8202e"),
      "SR", 4, hs=17)
plate("Sigma Gamma Rho", "Sigma Gamma Rho Sorority, Inc.",
      text(14, 72, "Σ", 12, "#1f3a8a", "900", SERIF) + text(76, 72, "Ρ", 12, "#1f3a8a", "900", SERIF) +
      crest(WHITE, "#1f3a8a", "Γ", "#c9a23a") + text(44.5, 50, "FOUNDED", 4.4, "#1f3a8a", "800", SANS),
      "IN", hs=11)
plate("Sons of Confederate Veterans", "Sons of Confederate Veterans",
      rect(14, 44, 62, 62, WHITE, stroke="#1f3a8a", sw=1.4) + rect(20, 52, 50, 46, "#c8202e") +
      line(20, 52, 70, 98, WHITE, 9) + line(70, 52, 20, 98, WHITE, 9) + line(20, 52, 70, 98, "#1f3a8a", 6) + line(70, 52, 20, 98, "#1f3a8a", 6) +
      text(44.5, 50, "CONFEDERATE", 4, "#1f3a8a", "800", SANS) + text(44.5, 104, "1896", 5, "#1f3a8a", "800", SANS),
      "CV", hs=11)
plate("Special Olympics", "Special Olympics",
      circle(44.5, 62, 6, "#e8202a") + path("M44.5 70 L36 104 L40 104 L44.5 86 L49 104 L53 104 Z", "#e8202a") +
      "".join(circle(44.5 + 26 * math.cos(math.radians(a)), 70 + 26 * math.sin(math.radians(a)), 3, "#e8202a") for a in range(-160, -19, 20)) +
      line(44.5, 74, 22, 56, "#e8202a", 3) + line(44.5, 74, 67, 56, "#e8202a", 3),
      "SP", 4, hs=17)
plate("Square Dance", "Square & Round Dancers",
      rect(16, 46, 48, 48, "none", stroke="#e8402a", sw=3) + circle(48, 74, 26, "none", stroke="#8ab8e8", sw=3) + g(dancer_pair("#5a8ad8"), 26, 50, 1.0),
      "SD", 3, hs=13)
plate("St. Jude", "Finding cures. Saving children.",
      g(sh.praying_child("#d8303a"), 26, 44, .42) + text(44.5, 102, "St. Jude", 12, "#3a3a3a", "800", SANS),
      "SJ", hfill="#e8303a", hfamily=SANS, hs=12)
plate("Support Our Troops", "Support Our Troops",
      us_flag(12, 44, 64, 54) + g(sh.soldier_child("#1f3a8a"), 16, 50, .9) + text(44.5, 104, "SupportOurTroops.org", 5, "#1f3a8a", "800", SANS),
      "ST", hs=17)
plate("Surfrider Foundation", "Surfrider Foundation",
      rect(14, 44, 60, 60, INK) + "".join(path(f"M{14 + i * 4} 104 C{30 + i * 2} {80 - i * 3} {50 + i} {60 - i * 2} 74 {50 + i * 3}", "none",
                                                 stroke="#2a9ad8", sw=1.6) for i in range(9)),
      "KC", hs=17)
plate("Technology Alliance", "www.sctech.org",
      path("M12 52 L32 52 L36 58 L74 58 L74 102 L12 102 Z", WHITE, stroke="#1f3a8a", sw=3) + palmetto(38, 60, .7, "#1f3a8a") +
      crescent(26, 68, 5, "#1f3a8a") + path("M64 86 L64 106 L68 100 L74 108 L77 106 L72 98 L79 98 Z", "#3a5aa8", stroke=WHITE, sw=.6),
      "TK", hs=17)
plate("The Power of Art", "THE POWER OF ART",
      poly([(44.5, 40), (74, 56), (74, 92), (44.5, 108), (15, 92), (15, 56)], "#3a3a3a") +
      "".join(line(44.5, 66, 44.5 + 12 * math.cos(math.radians(a)), 66 - 14 * math.sin(math.radians(a)), WHITE, 1) for a in range(30, 151, 15)) +
      text(44.5, 82, "ARTFIELDS", 9.6, WHITE, "800", SANS) + text(60, 90, "LAKE CITY, SC", 3.4, WHITE, "700", SANS),
      "LC", hfill="#3a3a3a")
plate("Tree My Dog", "Tree My Dog",
      lambda k: rect(12, 42, 66, 64, k.lin([(0, WHITE), (1, "#b8d8a0")])) + crescent(24, 52, 6, "#2a6ad8") + palmetto(30, 44, 1.2, "#2a6ad8") +
      g(sh.dog_sitting("#3a3a3a", "#1a1a1a"), 50, 76, .45) + rect(12, 100, 66, 6, "#2a6ad8"),
      "TD", hs=17)
plate("Trees SC", "treesSC",
      rect(14, 42, 62, 64, "#e8eef4") + crescent(24, 52, 6, "#3a4a6a", "#e8eef4") + circle(48, 64, 16, "#4a8a3a") + circle(36, 70, 10, "#5a9a4a") +
      circle(60, 72, 10, "#3a7a2a") + rect(46, 74, 4, 18, "#6a4a2a") + path("M20 96 C30 90 60 90 70 96 C60 104 30 104 20 96 Z", "#e8c4a0"),
      "TC", hs=17)
plate("Trout Unlimited INC.", "Trout Unlimited",
      sc_map(12, 50, 66, "#2a5ab0") + fish("#c89a4a", "#e8c088", 14, 62, 1.0, "#c8502a") +
      "".join(circle(30 + i * 6, 70 + (i % 2) * 4, 1.2, "#5a3a1a") for i in range(5)),
      "TU", hs=17)
plate("United We Stand", "United We Stand",
      line(20, 46, 24, 110, "#c8a46a", 1.6) + us_flag(22, 46, 34, 22, 3) + sc_flag(24, 72, 34, 22) +
      text(44.5, 104, "September 11, 2001", 6, INK, "700", OLDSERIF),
      "USA", 4, hs=17)
plate("Volunteer Firefighter", "Volunteer Fireman",
      crescent(20, 50, 7, "#2a6ad8") + palmetto(30, 44, 1.25, "#2a6ad8"),
      "VF", hs=17)
plate("West Point", ("West Point", "Association of Graduates"),
      circle(44.5, 75, 34, INK) + circle(44.5, 75, 25, "#f2c21e") + path("M34 84 C30 66 40 58 50 60 C58 62 60 72 54 76 L52 86 Z", INK) +
      text(44.5, 52, "1802 WEST POINT 2002", 5, "#f2c21e", "800", SANS) + text(44.5, 104, "BICENTENNIAL", 5, "#f2c21e", "800", SANS),
      "WP", hs=11)
plate("Wildlife Deer", "South Carolina Wildlife",
      g(sh.buck("#8a5a2a", "#d8c4a0", "#f2ead8"), 8, 40, .85) + dnr_seal(68, 90, 9),
      "WL", pre="3", n=4, hs=17)
plate("Wildlife Painted Bunting", "South Carolina Wildlife",
      path("M14 104 C24 90 40 86 60 84", "none", stroke="#6a8a3a", sw=2) + path("M20 100 C16 92 20 86 26 88 Z", "#8ab84a") +
      g(ellipse(20, 20, 16, 11, "#c8202e") + circle(10, 10, 8, "#2a4ad8") + path("M2 10 L-4 12 L2 13 Z", "#5a5a5a") +
        path("M18 12 C28 8 38 14 40 22 C32 18 24 18 18 22 Z", "#8ad83a") + path("M34 24 L46 34 L36 28 Z", "#5a3a8a") + circle(9, 9, 1.4, INK), 20, 52, 1.0) +
      dnr_seal(66, 92, 9),
      "WL", pre="1", n=4, hs=17)
plate("Wilson High School", "Wilson High School",
      shield(26, 50, 37, 44, "#5a2a8a", "#f2c21e", 2) + rect(42, 52, 5, 40, "#f2c21e") + rect(28, 68, 33, 5, "#f2c21e") +
      ellipse(18, 72, 8, 16, "#f2c21e") + ellipse(71, 72, 8, 16, "#f2c21e") + text(44.5, 48, "WILSON", 7, "#5a2a8a", "900", SERIF) +
      path("M16 98 L73 98 L68 106 L21 106 Z", "#5a2a8a"),
      "HS", pre="A", n=4, hs=17)
plate("www.IBELIEVEsc.net", "www. I BELIEVE sc.net",
      lambda k: rect(12, 42, 66, 64, k.rad([(0, "#fff6c0"), (1, "#f2b82a")], .5, .55, .7)) +
      "".join(line(44.5, 70, 44.5 + 30 * math.cos(math.radians(a)), 70 + 30 * math.sin(math.radians(a)), "#f8d870", 3, .6) for a in range(0, 360, 20)) +
      rect(12, 42, 66, 64, "none", stroke=WHITE, sw=2) +
      path("M12 106 L12 96 C30 90 60 90 78 100 L78 106 Z", "#6a2a1a") +
      rect(43, 52, 4, 42, INK) + rect(36, 60, 18, 4, INK) + rect(24, 72, 3, 24, INK) + rect(19, 78, 13, 3, INK) +
      rect(63, 72, 3, 24, INK) + rect(58, 78, 13, 3, INK),
      "JC", hs=13)
plate("Zeta Phi Beta", "ZETA PHI BETA", crest(WHITE, INK, "ΖΦΒ", INK) + star(34, 62, 2.4, INK) + star(55, 62, 2.4, INK), "FP", hs=17)
