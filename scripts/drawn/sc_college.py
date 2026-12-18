"""South Carolina's college and university plates, drawn against the SCDMV
plate gallery (Dec 2026) on the shared frame in `sc.py`. School marks become
lettering in the school's colours, a ring seal, a shield or a generic shape
(a paw print, a rooster, a bulldog, a columned building); no logo is traced."""

from kit import BLOCK, BRUSH, OLDSERIF, SANS, SCRIPT, SERIF, circle, ellipse, g, line, path, poly, rect, star, text
import shapes as sh
from sc import INK, WHITE, plate, seal, shield

GARNET = "#73000a"
ORANGE = "#f56600"
PURPLE = "#522d80"


def paw(cx, cy, s, c=ORANGE):
    """A generic paw print centred at (cx, cy), about 50*s across."""
    return (ellipse(cx, cy + 8 * s, 15 * s, 13 * s, c) +
            "".join(ellipse(cx + dx * s, cy + dy * s, 6 * s, 8 * s, c, rotate=r) for dx, dy, r in ((-20, -6, -25), (-9, -18, -8), (9, -18, 8), (20, -6, 25))))


def rooster(c=GARNET, comb="#c8202e", dark=INK):
    """A generic gamecock in profile, 50 wide and 50 tall, facing right."""
    return (path("M12 46 C4 36 6 20 16 16 C22 14 26 18 28 22 L34 14 C36 10 42 10 44 14 L48 18 L42 20 C42 28 38 36 30 40 L28 50 L22 50 L22 44 Z", c) +
            path("M36 12 C36 6 40 4 42 8 C44 4 48 6 46 12 Z", comb) + path("M44 24 L42 30 L40 24 Z", comb) +
            path("M16 16 C6 6 0 14 2 24 C4 18 8 16 12 20 C4 22 2 32 8 36 C8 28 12 26 14 28 Z", dark) + circle(40, 15, 1.4, WHITE))


def building(x, y, w, h, c, field=WHITE, cols=5, dome=False):
    """A generic columned building front, top-left at (x, y)."""
    out = ""
    if dome:
        out += path(f"M{x + w * .3} {y + h * .3} C{x + w * .3} {y} {x + w * .7} {y} {x + w * .7} {y + h * .3} Z", c)
    out += poly([(x, y + h * .42), (x + w / 2, y + h * .26), (x + w, y + h * .42)], c) + rect(x, y + h * .42, w, h * .06, c)
    cw = w / (cols * 2 - 1)
    out += "".join(rect(x + i * 2 * cw, y + h * .5, cw, h * .4, c) for i in range(cols))
    return out + rect(x - 2, y + h * .9, w + 4, h * .1, c)


def tower(x, y, w, h, c, field=WHITE):
    """A generic clock or bell tower, top-left at (x, y)."""
    return (rect(x + w * .3, y + h * .1, w * .4, h * .9, c) + poly([(x + w * .3, y + h * .1), (x + w / 2, y), (x + w * .7, y + h * .1)], c) +
            circle(x + w / 2, y + h * .3, w * .12, field) + rect(x, y + h * .6, w, h * .4, c) +
            "".join(rect(x + w * (.1 + i * .3), y + h * .7, w * .14, h * .22, field) for i in range(3)))


def badge(top, bottom, fill, edge, year=""):
    """A championship badge: a shield-like plaque with two lines of lettering."""
    return (path("M12 52 L22 44 L67 44 L77 52 L77 92 L44.5 106 L12 92 Z", fill, stroke=edge, sw=2) +
            text(44.5, 58, year, 7, edge, "800", SANS) + text(44.5, 72, top, 11, WHITE, "900", BLOCK, fit=58) +
            text(44.5, 86, bottom, 11, WHITE, "900", BLOCK, fit=58) + paw(44.5, 96, .22, edge))


def block(x, y, body, size, fill, edge=None, sw=2.4, family=BLOCK, **kw):
    return text(x, y, body, size, fill, "900", family, stroke=edge, sw=sw, **kw)


def ring(ring_c, field, mark="", band=None, edge=None):
    return seal(44.5, 75, 33, ring_c, field, mark=mark, band=band, edge=edge)


# ------------------------------------------------------------------ plates, in the gallery's order

plate("Allen University", "Allen University",
      rect(18, 42, 44, 64, "#e8f0f8") + tower(24, 46, 32, 40, "#2a62b0") + rect(18, 86, 44, 16, "#f2d21e", stroke="#2a62b0", sw=1) +
      text(40, 94, "ALLEN", 6, "#2a62b0", "900", SANS) + text(40, 100, "UNIVERSITY", 4.6, "#2a62b0", "800", SANS),
      "AU", hs=17)
plate("Anderson University", "Anderson College",
      shield(16, 44, 56, 62, "#e8b830", "#8a1a2a", 2) + rect(40, 46, 8, 56, "#a8202a") + rect(18, 66, 52, 8, "#a8202a") +
      path("M30 92 C34 74 52 64 62 56 C56 70 48 84 30 92 Z", "#3a6a2a"),
      "AC", hs=17)
plate("Appalachian State University", "Appalachian State",
      block(44.5, 104, "A", 72, "#f2c21e", INK, 4, family=SERIF) + text(44.5, 86, "Mountaineers", 6.4, INK, "800", BRUSH, style="italic"),
      "AS", hs=17)
plate("Auburn University", "Auburn University", block(44.5, 96, "AU", 44, "#0c2340", "#e87722", 3, family=SERIF, fit=66), "WE", hs=17)
plate("Benedict College", "Benedict College",
      ring("#5a2a8a", "#f6f2fa", mark=rect(32, 62, 26, 18, "#f6f2fa", stroke="#5a2a8a", sw=1.2) + line(36, 68, 54, 68, "#5a2a8a", 1) +
           line(36, 73, 54, 73, "#5a2a8a", 1) + path("M44.5 50 L47 60 L42 60 Z", "#e8a82a") + rect(42, 60, 5, 6, "#5a2a8a") +
           path("M18 86 L71 86 L66 94 L23 94 Z", "#e8c02a") + text(44.5, 92, "VERITAS ET VIRTUS", 4.4, "#5a2a8a", "800", SERIF)),
      pre="A", hs=17)
plate("Bob Jones University", "Bob Jones University",
      shield(16, 46, 56, 60, "#1f3a6b", WHITE, 1.4) + line(19, 49, 69, 99, WHITE, 2.4) + line(69, 49, 19, 99, WHITE, 2.4) +
      path("M44.5 52 L44.5 64 M40 56 L49 56", "none", stroke=WHITE, sw=1.6) + rect(24, 70, 10, 8, WHITE) +
      g(sh.bear(WHITE), 52, 68, .3),
      pre="J", hs=17)
plate("Charleston Southern University", "Charleston Southern University",
      building(14, 44, 46, 50, "#2a6ab8", dome=True) + path("M14 100 C24 94 34 104 44 98 C50 94 56 100 60 98", "none", stroke="#2a6ab8", sw=1.6),
      "CS", hs=12)
plate("Claflin University", "Claflin University",
      circle(44.5, 76, 30, "#f6f2e6", stroke="#e8a82a", sw=3) + rect(34, 70, 21, 22, WHITE, stroke="#3a3a3a", sw=1) +
      "".join(rect(36 + i * 5, 74, 2.4, 14, "#3a3a3a") for i in range(4)) + path("M32 70 L57 70 L54 64 L35 64 Z", "#3a3a3a") +
      path("M38 64 C38 54 51 54 51 64 Z", "#e8e2c8", stroke="#3a3a3a", sw=1) + line(44.5, 46, 44.5, 54, "#3a3a3a", 1) +
      rect(30, 92, 29, 5, "#8a2a2a"),
      "CP", hs=17)
plate("Clemson 2016 National Football Championship", ("CLEMSON UNIVERSITY", "2016 COLLEGE FOOTBALL NATIONAL CHAMPIONS"),
      badge("NATIONAL", "CHAMPIONS", PURPLE, ORANGE, "2016"), "AI")
plate("Clemson 2018 National Football Championship", ("CLEMSON UNIVERSITY", "2018 COLLEGE FOOTBALL NATIONAL CHAMPIONS"),
      badge("NATIONAL", "CHAMPIONS", PURPLE, ORANGE, "2018"), "WIN", 4)
plate("Clemson University", "CLEMSON", paw(44.5, 78, .95), pre="T", hs=20)
plate("Clemson University Men’s Four Time NCAA Champions", ("CLEMSON UNIVERSITY MEN'S SOCCER", "FOUR-TIME NCAA CHAMPIONS"),
      shield(14, 44, 60, 64, PURPLE, WHITE, 1.4) + "".join(rect(44 + i * 7, 44, 3.5, 60, ORANGE) for i in range(4)) +
      "".join(star(x, 52, 3.4, WHITE) for x in (22, 32, 42)) + paw(40, 82, .55, WHITE),
      "UTD", 4)
plate("Coastal Carolina University", "Coastal Carolina University",
      g(rooster("#006f71", "#a27752", "#1a2a2a"), 10, 46, 1.3),
      "CO", hs=12)
plate("Coker University", "Coker College",
      circle(44.5, 76, 32, "#2a5ab0") + building(26, 52, 37, 40, WHITE),
      "RT", hs=17)
plate("College of Charleston", "College of Charleston",
      block(44.5, 106, "C", 76, "#e8dccb", "#7a1a2a", 3, family=SERIF) + rect(12, 68, 65, 11, "#7a1a2a") +
      text(44.5, 76.8, "CHARLESTON", 7.6, WHITE, "800", SERIF),
      "CH", hs=17)
plate("Columbia College", "Columbia College",
      path("M14 64 C26 50 63 50 75 64 Z", INK) + rect(16, 64, 57, 3, INK) +
      "".join(rect(18 + i * 9.6, 67, 3.4, 30, INK) for i in range(6)) + rect(12, 97, 65, 4, INK) +
      path("M10 104 C20 100 30 106 44 102 C58 98 70 104 78 102", "none", stroke=INK, sw=1.2),
      "CL", hs=17)
plate("Converse College", "Converse College",
      tower(28, 44, 30, 58, "#6a2a8a") + rect(12, 86, 22, 16, "#6a2a8a") + path("M12 86 L23 78 L34 86 Z", "#6a2a8a") +
      path("M8 104 L78 104", "none", stroke="#6a2a8a", sw=1.4),
      pre="S", hs=17)
plate("Denmark Technical College", "Denmark Technical College",
      ring("#2a5ab0", WHITE, mark="".join(poly([(44.5 + dx, 60 + dy), (52.5 + dx, 68 + dy), (44.5 + dx, 76 + dy), (36.5 + dx, 68 + dy)], "#2a5ab0")
                                          for dx, dy in ((0, 0), (-8, 8), (8, 8), (0, 16)))) + text(44.5, 101, "1947", 4.6, "#2a5ab0", "700", SERIF),
      "BZ", hs=13)
plate("East Carolina University", "East Carolina University",
      g(sh.skull(WHITE, INK), 26, 60, .9) + line(18, 100, 70, 82, "#f2c21e", 4) + line(18, 82, 70, 100, "#f2c21e", 4) +
      path("M16 62 C20 44 70 44 74 62 Z", "#5a2a8a") + text(44.5, 58, "ECU", 11, "#f2c21e", "900", SERIF),
      "EC", hs=13)
plate("Erskine College", "ERSKINE COLLEGE",
      path("M14 104 L14 62 C14 46 75 46 75 62 L75 104 Z", "#fbeef2", stroke="#b8205a", sw=3) +
      tower(30, 50, 29, 54, "#b8205a", "#fbeef2"),
      "ER", hs=15)
plate("Florida State University", "Florida State University",
      circle(44.5, 76, 30, "#782f40") + circle(44.5, 76, 26, "none", stroke="#ceb888", sw=2) + text(44.5, 86, "FSU", 26, "#ceb888", "900", SERIF) +
      line(14, 100, 76, 50, "#ceb888", 1.6),
      "FS", hs=13)
plate("Francis Marion University", "Francis Marion University",
      ring("#2a6ab8", WHITE, mark=path("M34 92 L40 62 L52 58 L56 88 Z", "#2a6ab8") + path("M44 70 L54 62", "none", stroke=WHITE, sw=1.4) +
           text(44.5, 101, "1970", 4.6, "#2a6ab8", "700", SERIF)),
      pre="F", hs=13)
plate("Furman University", "Furman University",
      star(44.5, 75, 33, "#582c83", .55, points=4) + star(44.5, 75, 24, WHITE, .55, points=4) + star(44.5, 75, 20, "#582c83", .6, points=4) +
      text(44.5, 83, "F", 20, WHITE, "900", SERIF),
      pre="G", hs=17)
plate("Gardner-Webb University", "Gardner-Webb University",
      g(sh.dog_head("#c8202e", INK), 10, 44, 1.3),
      "BH", hs=13)
plate("Georgia Tech Foundation", "Georgia Tech",
      block(44.5, 104, "GT", 40, "#b3a369", INK, 2.6, family=SERIF) + g(sh.bee("#f2c21e", INK, WHITE), 40, 40, .9),
      "YJ", hs=17)
plate("Lander University", "Lander University",
      ring("#c8b06a", "#e8dcae", mark=rect(36, 64, 8, 18, "#1f3a6b") + rect(45, 64, 8, 18, "#1f3a6b") + line(40, 68, 40, 78, WHITE, 1) +
           line(49, 68, 49, 78, WHITE, 1) + text(44.5, 96, "1872", 4.6, "#1f3a6b", "700", SERIF), edge="#1f3a6b"),
      pre="L", hs=17)
plate("Mississippi State", "Mississippi State University",
      path("M12 60 L28 60 L44.5 78 L61 60 L77 60 L77 98 L62 98 L62 80 L44.5 98 L27 80 L27 98 L12 98 Z", "#660000") +
      rect(8, 66, 73, 14, "#660000", stroke=WHITE, sw=1.4) + text(44.5, 77, "STATE", 11, WHITE, "900", SERIF),
      "BD", hs=13)
plate("Morris College", "Morris College",
      ring("#2a6ab8", "#fbf6dc", mark=poly([(44.5, 56), (62, 88), (27, 88)], "#f2d21e", stroke="#2a6ab8", sw=1.4) +
           text(44.5, 82, "KNOWLEDGE", 3.4, "#2a6ab8", "800", SANS), band="#f2d21e"),
      "MH", hs=17)
plate("MUSC", "Medical University of",
      path("M12 58 L40 46 L40 108 L12 104 Z", "#1f4a7a") + path("M40 46 L66 56 L66 104 L40 108 Z", "#2a6ab0") +
      "".join(line(14, 64 + i * 7, 38, 58 + i * 7.4, WHITE, 1.2) for i in range(6)) +
      "".join(line(42, 60 + i * 7, 64, 66 + i * 6.4, WHITE, 1.2) for i in range(6)),
      "MU", hs=17)
plate("Newberry College", "Newberry College",
      rect(12, 46, 66, 58, "#e85a5a", opacity=.85) + text(45, 102, "N", 76, WHITE, "900", SERIF, opacity=.5) +
      path("M30 102 L32 80 L26 72 L30 60 L36 66 L44 64 L50 74 L54 102 Z", "#8a8a8a"),
      "NC", hs=17)
plate("North Carolina State University", "NC State University",
      rect(14, 46, 60, 58, "#cc0000", rx=4, stroke=INK, sw=2) + block(44.5, 90, "NC", 30, WHITE, INK, 2),
      "PK", hs=17)
plate("North Greenville University", "North Greenville University",
      ring("#c8202e", WHITE, mark=path("M40 90 L44.5 60 L49 90 Z", INK) + path("M40 64 C38 54 44.5 48 44.5 44 C46 50 52 54 49 64 Z", "#e8822a") +
           path("M22 88 L67 88 L62 96 L27 96 Z", "#c8202e")),
      "NU", hs=13)
plate("Presbyterian College", "Presbyterian College", block(44.5, 96, "PC", 46, "#1f4ab0", "#c8202e", 3, family=SERIF), "PC", hs=17)
plate("Purdue University", "Purdue University",
      path("M14 104 L30 46 L62 46 C76 46 78 70 64 76 L42 78 L36 104 Z", INK) + path("M18 100 L32 50 L60 50 C70 50 72 68 60 72 L40 74 L34 100 Z", "#cfb991") +
      path("M42 58 L56 58 C60 58 60 66 56 66 L40 66 Z", INK),
      "PU", hs=17)
plate("SC State University", "SC State University",
      block(44.5, 108, "S", 80, "#8a1a2a", "#2a4ab0", 3) + g(sh.dog_head("#e8e8e8", "#8a1a2a"), 26, 56, .7),
      pre="D", hs=17)
plate("Sherman College of Chiropractic", "Sherman College of Chiropractic",
      ring("#d8d8d8", WHITE, edge="#8a8a8a", mark=path("M38 58 L51 58 L51 69 L62 69 L62 82 L51 82 L51 93 L38 93 L38 82 L27 82 L27 69 L38 69 Z", "#8a1a2a")),
      "BL", hs=11)
plate("Southern Wesleyan University", "Southern Wesleyan University",
      text(44.5, 88, "SWU", 28, "#2a6ab8", "900", SANS, style="italic", stroke="#0c2a5a", sw=1.4) + rect(10, 90, 70, 3, "#0c2a5a"),
      pre="N", hs=12)
plate("Spartanburg Community College", "Spartanburg Community College",
      g(sh.dog_head("#d8d8d8", INK), 26, 40, .7) + rect(24, 74, 42, 12, "#1f3a6b", rx=3) + text(45, 83, "SCC", 8, WHITE, "900", SANS) +
      text(44.5, 98, "CHASERS", 12, "#2a8a3a", "900", BLOCK, style="italic", stroke=INK, sw=.8) + text(44.5, 106, "Dream it. Chase it. Live it.", 4.4, "#1f3a6b", "700", SANS),
      "SCC", 4, hs=12)
plate("The Citadel", "The Citadel",
      circle(36, 52, 5, "#3a3a3a") + rect(30, 46, 12, 4, "#3a3a3a") + path("M28 60 L44 60 L46 92 L26 92 Z", "#5a5a5a") +
      circle(52, 58, 5, "#8a8a8a") + path("M44 66 L60 66 L62 92 L42 92 Z", "#8a8a8a") + line(26, 66, 46, 66, WHITE, .8) +
      text(44.5, 104, "Est. 1842", 8, "#2a62b0", "700", OLDSERIF),
      pre="B", hs=17)
plate("The Ohio State University", "The Ohio State University",
      ellipse(42, 76, 22, 28, "#ba0c2f") + ellipse(42, 76, 10, 16, WHITE) +
      path("M48 70 C54 54 70 46 76 48 C72 60 62 72 48 70 Z", "#2a8a4a") +
      circle(28, 58, 4.4, "#7a3a1a"),
      "KE", hs=13)
plate("University of Alabama", "The University of Alabama",
      text(44.5, 104, "A", 70, "#9e1b32", "700", OLDSERIF, style="italic"),
      "AL", hs=13)
plate("University of Florida", "University of Florida",
      ellipse(44.5, 76, 34, 22, "#0021a5") + ellipse(44.5, 76, 31, 19, "#fa4616") + ellipse(44.5, 76, 28, 16, "#0021a5") +
      path("M18 76 C24 66 46 64 62 70 L72 76 L62 82 C46 88 24 86 18 76 Z", "#2a8a3a") + path("M30 80 L66 78", "none", stroke=WHITE, sw=1.4) +
      circle(30, 72, 2.4, WHITE),
      "UF", hs=17)
plate("University of Georgia", "The University of Georgia",
      ellipse(44.5, 76, 32, 20, INK) + text(44.5, 90, "G", 38, WHITE, "900", SANS, stroke="#ba0c2f", sw=1.2),
      "GA", hs=13)
plate("University of Mississippi", "UNIVERSITY OF MISSISSIPPI",
      text(34, 74, "Ole", 22, "#ce1126", "900", SERIF, style="italic") + text(44.5, 100, "Miss", 24, "#ce1126", "900", SERIF, style="italic", fit=68),
      "UM", hs=13)
plate("University of North Carolina", "The University of North Carolina",
      block(36, 98, "N", 50, "#7bafd4", INK, 1, family=SERIF) + block(54, 88, "C", 40, "#7bafd4", INK, 1, family=SERIF),
      "TH", hs=12)
plate("University of South Carolina", "UNIVERSITY OF",
      block(44.5, 108, "C", 80, INK, None, family=SERIF) + g(rooster(GARNET, "#c8202e", INK), 22, 50, .9),
      pre="U", hs=17)
plate("University of Tennessee", "University of Tennessee",
      path("M12 48 L76 48 L76 64 L54 64 L54 104 L34 104 L34 64 L12 64 Z", "#ff8200", stroke=INK, sw=1.2),
      "TN", hs=13)
plate("US Air Force Academy", "U.S. Air Force Academy",
      circle(44.5, 76, 32, "#1f5a9a") + "".join(line(28 + i * 4, 50, 28 + i * 4, 62, WHITE, 1) for i in range(9)) +
      path("M12 74 L44.5 70 L77 74 L44.5 80 Z", WHITE) + ellipse(44.5, 78, 4, 10, WHITE),
      "AF", pre="A", n=4, hs=13)
plate("US Naval Academy", "U.S. Naval Academy",
      shield(22, 54, 45, 50, "#f2d21e", "#8a6a1a", 1.4) + rect(32, 64, 25, 22, "#5aa0d8") + path("M32 80 L57 80 L57 86 L32 86 Z", "#1f3a8a") +
      path("M38 50 L44.5 40 L51 50 Z", "#f2d21e") + line(16, 60, 22, 100, "#8a6a1a", 1.4) + line(73, 60, 67, 100, "#8a6a1a", 1.4) +
      path("M24 100 L65 100 L60 106 L29 106 Z", "#f2d21e"),
      "NA", hs=17)
plate("USC Association of Letterman", "USC ASSOCIATION OF LETTERMEN",
      block(44.5, 86, "C", 52, INK, None, family=SERIF) + g(rooster(GARNET, "#c8202e", INK), 30, 50, .6) +
      text(44.5, 96, "ASSOCIATION OF", 7, INK, "900", BLOCK) + text(44.5, 106, "LETTERMEN", 10, "#c8202e", "900", BLOCK),
      "GX", hs=12)
plate("USC Baseball National Champions", ("2010 & 2011", "NATIONAL BASEBALL CHAMPIONS"),
      text(34, 98, "S", 54, GARNET, "900", SERIF, style="italic", stroke=INK, sw=1) + text(56, 92, "C", 46, GARNET, "900", SERIF, style="italic", stroke=INK, sw=1),
      "NB")
plate("USC NCAAW 3x National Champions", ("University of South Carolina", "Women's Basketball 3x National Champions"),
      path("M12 56 L22 46 L67 46 L77 56 L77 92 L44.5 106 L12 92 Z", "#3a3a3a", stroke=GARNET, sw=2) +
      text(44.5, 70, "NATIONAL", 11, WHITE, "900", BLOCK, fit=58) + text(44.5, 84, "CHAMPIONS", 11, WHITE, "900", BLOCK, fit=58) +
      text(44.5, 96, "2024", 7, WHITE, "800", SANS),
      "WB", hs=9)
plate("USC Upstate", "USC UPSTATE",
      path("M22 46 L38 46 L38 82 C38 92 52 92 52 82 L52 46 L68 46 L68 84 C68 106 22 106 22 84 Z", "#00703c") +
      text(36, 78, "Upstate", 13, WHITE, "900", SCRIPT, style="italic", stroke=INK, sw=2.4) + text(36, 78, "Upstate", 13, WHITE, "900", SCRIPT, style="italic"),
      "UR", hs=17)
plate("Virginia Tech", "Virginia Tech", block(44.5, 88, "VT", 34, "#861f41", "#c64600", 1, family=SERIF, style="italic"), "HK", hs=17)
plate("Voorhees College", "Voorhees College",
      ring("#5aa0d8", WHITE, mark=circle(44.5, 75, 15, "none", stroke="#2a6ab8", sw=1.2) + path("M32 78 L44.5 66 L57 78 Z", "#2a6ab8") +
           rect(36, 78, 17, 6, "#2a6ab8")),
      "VC", hs=17)
plate("West Virginia University", "West Virginia University",
      path("M8 54 L22 54 L30 80 L40 54 L49 54 L59 80 L67 54 L81 54 L64 96 L56 96 L44.5 70 L33 96 L25 96 Z", "#002855"),
      "WV", hs=13)
plate("Winthrop University", "Winthrop University",
      path("M12 70 C16 52 36 46 52 50 L76 56 L58 64 L66 72 L48 74 C40 80 34 90 30 100 C22 94 12 84 12 70 Z", "#8a1a2a", stroke="#f2c21e", sw=2.4) +
      circle(46, 60, 2.4, WHITE),
      pre="Y", hs=17)
plate("Wofford College", "Wofford College",
      text(44.5, 86, "W", 50, "#c9b27a", "700", OLDSERIF) + rect(12, 92, 65, 2, "#c9b27a") + text(44.5, 101, "WOFFORD", 9, "#c9b27a", "700", OLDSERIF) +
      rect(12, 104, 65, 2, "#c9b27a"),
      pre="M", hs=17)
