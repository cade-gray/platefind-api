"""Indiana's college plates, on the frame in ind.py. School marks are plain block
letters, a generic animal or a simple building in the school's colours."""

import greatlakes as gl
from fitted import fit
from greatlakes import INK, NARROW, WHITE, WIDE, cardinal_head, flame, leaf, ring, rows, shield
from ind import SLABBY, ind
from kit import OLDSERIF, circle, g, line, path, rect
from varsity import word

X, Y = 46, 75
GILL = "'Gill Sans','Trebuchet MS',sans-serif"


def letters(body, w, h, fill, edge=None, cx=X, cy=Y, **kw):
    return word(body, cx - w / 2, cy - h / 2, w, h, fill, edge, **kw)


ind("Anderson University", letters("A", 32, 38, INK, "#f59a2e", 34, 68, skew=12, ew=2) + letters("U", 28, 34, INK, "#f59a2e", 60, 82, ew=2), "#f7941d", "ANDERSON UNIVERSITY", 150, ink=INK, family=WIDE, weight="900", style="italic")
ind("Ball State University", g(cardinal_head(), 45, 76, .98), "#c32030", "BALL STATE", 122, thin=True, family=WIDE, weight="900", size=14, y=137, more=lambda k: k.add(rect(76, 121, 147, 21, INK)))
ind("Butler University", fit("varsity.bulldog_face", 46, 76, h=60, c="#ffffff", shade="#b9c2cc", dark="#13294b"), "#0c1745", "BUTLER UNIVERSITY", 130, size=13)


def east_college():
    """A Victorian college hall with a clock tower, black on gold."""
    o = rect(17, 42, 62, 75, INK) + rect(18.6, 43.6, 58.8, 71.8, "#f7c62f")
    o += path("M30 100V66L34 56V50H42V58L46 50L50 58H62V100Z", WHITE, stroke=INK, sw=1.2) + path("M30 66L38 44L42 58L52 48L62 60H30Z", INK)
    o += "".join(rect(x, y, 2.6, 7, INK) for x in (33, 38, 44, 49, 54, 58) for y in (68, 79, 90)) + path("M64 100C62 88 70 84 66 72C62 60 72 52 77 58V100Z", INK) + path("M18.6 100C34 96 60 98 77.4 94V115.4H18.6Z", INK) + path("M34 115C40 106 48 104 56 99L60 100C54 106 50 110 50 115Z", WHITE)
    return o


ind("DePauw University", east_college(), "#f7c62f", "DEPAUW UNIVERSITY", 148, ink=INK, dated=True, thin=True, family=OLDSERIF, weight="500", size=14)


def old_main():
    """The square brick tower of a college hall under a steep roof, in blue line."""
    b = "#1d5c9e"
    return (path("M28 72L37 34H40L52 72Z", b) + path("M38.4 34V24", "none", stroke=b, sw=1.4) + path("M22 72L28 58L32 72ZM48 72L53 58L58 72Z", b) + rect(24, 72, 32, 32, b) + rect(20, 104, 40, 6, b) +
            "".join(path(f"M{x} 100V84A3.4 3.4 0 0 1 {x + 6.8} 84V100Z", WHITE) for x in (27, 36.4, 46)) + rect(26, 74, 28, 2, WHITE) + circle(40, 62, 4.6, WHITE) + line(40, 62, 40, 59, b, 1) + line(40, 62, 42, 63, b, 1))


ind("Franklin College", old_main(), "#1257a0", "FRANKLIN COLLEGE", 150, family=OLDSERIF, weight="500", size=15)
ind("Hanover College", letters("C", 58, 34, "#c4122f", WHITE, s=8, ew=1) + letters("H", 40, 60, "#c4122f", WHITE, 47, 75, s=8, ew=1), "#c4122f", "HANOVER COLLEGE  EST. 1827", 152, dated=True, size=10)
ind("Huntington University", letters("H", 52, 38, "#0c4a32", None, 46, 74, skew=22, s=10) + path("M16 92C34 84 40 78 78 72L80 82C52 80 40 88 28 96Z", INK, stroke=WHITE, sw=1.6), "#0c4a32", "HUNTINGTON UNIVERSITY", 152)
ind("Indiana Institute of Technology", shield(45, 73, 50, 64, INK, INK, 2) + path("M45 41C56 46 64 47 69 46V76C68 92 58 100 45 105Z", "#f36c21") + shield(45, 73, 50, 64, "none", INK, 2.4) + letters("I", 28, 44, "#f36c21", WHITE, 45, 72, s=10, ew=2) + rect(30, 64, 30, 14, WHITE) + rows(45, ("TECH", 75.4, 11.4, 26, INK), family=WIDE, weight="900"),
    "#f36c21", None, dated=True, thin=True, more=lambda k: k.over(rows(113, ("INDIANA", 137, 17, 80, WHITE), family=SLABBY, weight="900"), rows(183, ("TECH", 137, 17, 52, INK), family=WIDE, weight="900")))
ind("Indiana State University", rect(18, 44, 54, 52, "#2f49a8") + g(leaf(WHITE), 45, 70, .7) + rows(45, ("INDIANA", 108, 11, 54, "#2f49a8"), ("STATE", 118, 11, 42, "#2f49a8"), family=SLABBY, weight="900"), "#2f49a8", "INDIANA STATE UNIVERSITY", 154, family=SLABBY)
ind("Indiana University", letters("IU", 64, 58, "#b3141d", None, 46, 74, s=13), "#b3141d", "INDIANA UNIVERSITY", 158, size=13, weight="500")
ind("Indiana Wesleyan University", letters("I", 16, 25, "#a9adb3", None, 25, 77, skew=12) + letters("U", 20, 25, "#a9adb3", None, 68, 77, skew=12) + letters("W", 38, 32, "#c8143c", WHITE, 46, 75, skew=12, ew=1.4), "#d2143a", "INDIANA WESLEYAN UNIVERSITY", 152, size=10, weight="800")
ind("Indiana University Indianapolis", fit("varsity.cat_profile", 46, 75, h=62, c=INK, mid="#d9962c", hi="#ffffff"), "#a3123f", "IU INDIANAPOLIS", 140, dated=True, size=15, family=NARROW)
ind("Ivy Tech Community College", rect(20, 41, 52, 54, "#0b6b45") + path("M46 92V72M46 72C34 72 32 60 30 48C38 50 45 58 46 72C47 58 54 50 62 48C60 60 58 72 46 72M46 60C42 56 42 50 46 44C50 50 50 56 46 60", WHITE, stroke=WHITE, sw=4.4) + rect(20, 95, 52, 20, "#8c9096") + rows(46, ("IVY TECH", 102.6, 7.4, 40, WHITE), ("COMMUNITY", 108, 4.6, 32, WHITE), ("COLLEGE", 113, 4.6, 26, WHITE), family=OLDSERIF),
    "#27865f", None, more=lambda k: k.over(rows(115, ("OUR COMMUNITIES.", 135, 11, 80, "#a8d84a"), family=NARROW), rows(190, ("YOUR COLLEGE.", 135, 11, 64, WHITE), family=NARROW)))
ind("Manchester University", shield(48, 74, 58, 70, INK, INK, 2) + shield(48, 74, 48, 60, "#efb51c", WHITE, 2.4) + path("M27 50L48 74L69 50V84L60 92V74L48 88L36 74V92L27 84Z", INK, stroke=WHITE, sw=2), "#1d1b1c", "MANCHESTER UNIVERSITY", 148, ink="#e8b41c", more=lambda k: k.over(gl.recycle(20, 132, WHITE)))
ind("Marian University", rows(38, ("M", 76, 32, 28, "#1c3f7c"), family=OLDSERIF, weight="500") + rows(57, ("U", 83, 26, 19, "#1c3f7c"), family=OLDSERIF, weight="500") + rows(46, ("MARIAN", 96, 9, 42, "#1c3f7c"), ("UNIVERSITY", 107, 9, 62, "#1c3f7c"), family=OLDSERIF), "#f7b71d", "MARIAN UNIVERSITY", 140, ink="#1c3f7c", dated=INK, thin=True, family=OLDSERIF, size=15)
ind("Notre Dame", letters("D", 48, 54, "#0c2340", WHITE, 50, 76, s=9, ew=1.4) + letters("N", 62, 40, "#0c2340", WHITE, 46, 76, s=9, ew=1.4), "#0c2340", "NOTRE DAME", 134, family=SLABBY, weight="900", size=15)
ind("Purdue University", letters("P", 48, 32, "#cfb27c", INK, 46, 75, skew=18, s=10, ew=2.6), INK, "PURDUE UNIVERSITY", 142, ink="#d4b985", thin=True, size=12, more=lambda k: k.over(gl.recycle(20, 132, WHITE)))
ind("Purdue University Fort Wayne", g(gl.elephant_head(), 45, 76, .86), "#d3b981", "PURDUE FORT WAYNE", 156, ink=INK, dated=True, size=14)
ind("Purdue University Northwest", rows(29, ("P", 84, 30, 20), family=OLDSERIF) + rows(47, ("N", 84, 30, 22), family=OLDSERIF) + rows(67, ("W", 84, 30, 26, "#d9a51c"), family=OLDSERIF) + rect(38, 87, 18, 3, INK) + rect(56, 87, 24, 3, "#d9a51c"), INK, "PURDUE NORTHWEST", 152, dated=True, size=13)
ind("Rose Hulman", letters("R", 48, 66, "#a3202f", None, 47, 74, s=17), "#a3202f", "ROSE-HULMAN INSTITUTE OF TECHNOLOGY", 170, size=8.4)
SM = "#4f94c8"
ind("Saint Mary of the Woods", ring(45, 74, 32, SM, SM, WHITE, "SAINT MARY-OF-THE-WOODS", "COLLEGE", inner=21, size=6.4, rim=WHITE, spans=(230, 80), family=OLDSERIF, body=circle(0, 0, 21, "none", stroke=WHITE, sw=1) + rows(0, ("SM", -2, 17, 27, WHITE), ("WC", 14, 17, 27, WHITE), family=GILL) + line(-20, 0, 20, 0, WHITE, 1) + line(0, -20, 0, 20, WHITE, .6)), "#4f94c8", "POMEROY PRIDE", 130, thin=True, family=SLABBY, size=13)
NB = "#1c5a9c"
ind("Saint Mary's College", path("M46 42C49 36 52 41 47 45C53 41 57 46 51 48C57 50 52 54 47 50C52 56 47 60 46 52C45 60 40 56 45 50C40 54 35 50 41 48C35 46 39 41 45 45C40 41 43 36 46 42Z", "none", stroke=NB, sw=1.4) + rows(46, ("SAINT", 72, 16, 52, NB), ("MARY'S", 86, 16, 64, NB), ("COLLEGE", 97, 12, 64, NB), ("NOTRE DAME, IN", 105, 7, 64, NB), family=OLDSERIF, weight="600") + line(14, 60, 78, 60, NB, 1) + line(14, 108, 78, 108, NB, 1), "#0f5ba6", "SPES UNICA", 100, family=SLABBY, size=14)
ind("Taylor University", shield(46, 72, 52, 72, "#5b2a86", WHITE, 2) + shield(46, 72, 56, 76, "none", "#5b2a86", 1.4) + line(23, 53, 69, 53, WHITE, 1) + rows(46, ("TAYLOR", 50.6, 9, 38, WHITE), ("1846", 98, 6.4, 15, WHITE)) + path("M44 60H48V68H57V72H48V91L46 94L44 91V72H35V68H44Z", WHITE) + path("M38 64C32 72 34 82 42 88M54 64C60 72 58 82 50 88", "none", stroke=WHITE, sw=1.6), "#5b2a86", "Taylor University", 114, dated=True, size=15, y=135)
ind("Trine University", letters("T", 56, 62, "#0f3a6e", "#b9bec6", 46, 69, s=15, ew=1.4) + rows(46, ("THUNDER", 114, 11, 64, "#0f3a6e"), family=SLABBY), "#0f3f78", "TRINE UNIVERSITY", 126, family=OLDSERIF, weight="500", size=14)
UE = "#4b2a86"
ind("University of Evansville", letters("U", 40, 40, UE, "#f28a2c", 34, 68, s=9, ew=1.6) + letters("E", 38, 40, UE, "#f28a2c", 60, 82, s=9, ew=1.6), UE, "UNIVERSITY OF EVANSVILLE", 152, thin=True, size=13, family=NARROW)


def greyhound(c="#c9ccd2", dk="#a8123c"):
    return path("M0 14C8 10 14 4 24 2C34 0 40 -4 46 -8L52 -10C56 -10 60 -7 62 -5L56 -3C52 0 50 6 44 8C50 12 58 10 62 14L58 16C50 16 42 14 38 10C30 12 24 16 18 18C12 22 8 26 2 26L0 24C6 22 8 18 10 15C6 16 2 17 0 14Z", c, stroke=dk, sw=1.6, join="round")


ind("University of Indianapolis", letters("I", 46, 56, INK, WHITE, 48, 75, skew=14, s=17, ew=2, edge2=INK) + g(greyhound(), 6, 68, 1.0), "#b3123c", "UNIVERSITY OF INDIANAPOLIS", 152, dated=True, size=11, family=GILL)
ind("University of Saint Francis", letters("S", 34, 38, "#14529c", None, 32, 66, skew=16, s=9) + letters("F", 34, 38, "#14529c", None, 58, 88, skew=16, s=9), "#14529c", "UNIVERSITY OF SAINT FRANCIS", 156, dated=True, size=11, family=GILL)
ind("University of Southern Indiana", rows(46, ("USI", 88, 34, 60, "#12285a"), ("University of", 101, 8, 46, "#12285a"), ("Southern Indiana", 110, 8, 62, "#12285a"), family=OLDSERIF) + path("M18 60C28 44 40 58 52 50C62 44 70 52 76 54C66 54 60 54 54 58C42 64 30 52 18 60Z", "#d8232f") + line(16, 92, 76, 92, "#d8232f", 1), "#0f2150", "USI.edu", 66, size=16, family="'Trebuchet MS',sans-serif", y=137)
ind("Valparaiso University", shield(46, 68, 38, 54, "#5a3a1a", "#5a3a1a", 1) + shield(46, 68, 32, 47, "#f4c51c", WHITE, 2) + path("M34 52L46 84L58 52L52 50L46 68L40 50Z", "#5a3a1a") + flame(48, 62, 28, WHITE) + rows(46, ("VALPO", 113, 18, 62, "#5a3a1a"), family=GILL, weight="800"), "#fcd90a", "VALPARAISO UNIVERSITY", 144, ink="#5a3a1a", size=11.6, family=GILL, more=lambda k: k.over(gl.recycle(20, 132, WHITE)))
VU = "#1757a0"
ind("Vincennes University", path("M30 54H42L48 76L54 54H66L54 86H42Z", VU) + flame(48, 46, 30, "#f7b71d", "#fbe06a") + rows(47, ("VINCENNES", 98, 10, 60, VU), ("UNIVERSITY", 109, 10, 62, VU), family=OLDSERIF) + line(16, 100.6, 78, 100.6, "#f7b71d", .8), None, "INDIANA'S FIRST COLLEGE", 152, line="#1c3f7c", family=SLABBY, size=11)
ind("Wabash College", letters("W", 66, 70, "#b3141d", None, 46, 75, s=16) + rect(12, 68, 68, 13, WHITE) + rows(46, ("WABASH", 79, 13, 64, WHITE), family=SLABBY, weight="900", stroke="#b3141d", sw=2.4), "#b3141d", "WABASH COLLEGE", 128, family=SLABBY, size=13)
