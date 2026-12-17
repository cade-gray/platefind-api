"""Kentucky's College/University License Plates, in the KYTC list's order.
School marks are never traced: each becomes the school's letters or a plain
shape (a shield, a tower, a helmet) in its colours. Frame is in `ky.py`."""

from kit import SLAB, BLOCK, CONDENSED, OLDSERIF, SANS, SERIF, circle, ellipse, g, line, path, poly, rect, star, text
import shapes as sh
from ky import INK, band, frame, ky, ky_map, num, seal, shield, tag


@ky("AIKCU")
def aikcu(k):
    frame(k, "#ffffff", "#1f3a9a")
    k.add(star(18, 74, 7, "#1f3a9a", .4, points=8), text(24, 79, "AIKCU", 15, "#1f3a9a", "400", SERIF, "start"))
    num(k, "#1f3a9a", 186)
    k.over(text(150, 125, "Association of Independent", 8, "#1f3a9a", "700", OLDSERIF),
           text(150, 134, "Kentucky Colleges and Universities", 8, "#1f3a9a", "700", OLDSERIF))


@ky("Alice Lloyd College")
def alice_lloyd(k):
    k.face = "#ffffff"
    k.add(rect(0, 0, 90, 150, k.lin([(0, "#7aa05a"), (1, "#a8b87a")], x2=1, y2=0)),
          rect(90, 0, 40, 150, k.lin([(0, "#ffffff", 0), (1, "#ffffff")], x2=1, y2=0)),
          path("M40 36 C34 36 32 44 34 50 C26 56 24 80 26 120 L54 120 C56 80 54 56 46 50 C48 44 46 36 40 36 Z", "#7a5a3a"),
          ellipse(70, 112, 12, 18, "#d82a2a", .8), seal(22, 124, 12, "#1f2a6a", "#ffffff", "ALC", size=6))
    frame(k, k.face, "#1f5a9a")
    num(k, "#1f2a6a", 190)
    tag(k, "WWW.ALC.EDU", "#1f2a6a", 11, SANS, "800", y=136, x=176, ls=1)


@ky("Asbury University")
def asbury(k):
    frame(k, k.lin([(0, "#bcbcbc"), (.6, "#f2f2f2"), (1, "#c8c8c8")], x2=1, y2=0), INK)
    band(k, "#5a2a8a", 116, 26, 6, 288)
    k.add(path("M10 108 C20 70 40 50 56 44 L66 44 C58 70 54 90 56 108 L46 108 L46 92 L32 92 L24 108 Z M36 82 L46 82 L48 62 Z", "#5a2a8a",
               stroke="#ffffff", sw=1.6), path("M40 100 C60 104 74 96 80 86", "none", stroke="#5a2a8a", sw=4))
    num(k, "#5a2a8a", 186, 90)
    tag(k, "ASBURY UNIVERSITY", "#ffffff", 13, SERIF, "700", y=134, x=150, ls=1)


@ky("Bellarmine University")
def bellarmine(k):
    frame(k, "#0b0b0b", "#ffffff", holes="dot")
    k.add(shield(12, 40, 52, 66, "#a8263a", "#ffffff", 2), path("M14 58 L62 98", "none", stroke="#ffffff", sw=5),
          circle(26, 58, 5, "#f2c230"), path("M50 50 L56 60 L44 60 Z", "#ffffff"), circle(36, 34, 6, "#c8c8c8"))
    num(k, "#ffffff", 186)
    tag(k, "BELLARMINE UNIVERSITY", "#ffffff", 11.5, SERIF, "700", y=137, x=150, ls=.6)


@ky("Berea College")
def berea(k):
    frame(k, "#ffffff", "#1f6aa0")
    k.add(rect(26, 66, 28, 56, "#1f5a9a"), rect(30, 44, 20, 22, "#1f5a9a"), rect(33, 30, 14, 14, "#1f5a9a"), poly([(33, 30), (40, 14), (47, 30)], "#1f5a9a"),
          line(40, 6, 40, 14, "#1f5a9a", 1.2), "".join(rect(30 + (i % 3) * 7, 72 + (i // 3) * 12, 4, 7, "#ffffff") for i in range(12)),
          rect(36, 50, 8, 10, "#ffffff"))
    num(k, "#1f5a9a", 186)
    tag(k, "BEREA COLLEGE", "#1f5a9a", 16, SERIF, "400", y=139, x=150, ls=1)


@ky("Brescia University")
def brescia(k):
    k.face = k.lin([(0, "#e8b42a"), (.5, "#f6dc8a"), (1, "#ffffff")], x2=1, y2=0)
    k.add(rect(3, 3, 294, 144, "none", rx=8, stroke="#1f6ab8", sw=2.4))
    frame(k, k.face, "#1f6ab8")
    k.add(path("M12 70 C18 56 34 52 48 56 L58 52 L60 62 L72 70 L64 80 C56 86 40 88 26 84 L16 92 Z", "#2a7ad8", stroke="#141414", sw=1.2),
          path("M40 70 L50 66 L48 74 Z", "#ffffff"), text(40, 100, "BEARCATS", 11, "#2a7ad8", "900", BLOCK, stroke="#141414", sw=.6))
    num(k, "#1f4a8a", 186)
    k.over(text(150, 128, "BRESCIA UNIVERSITY", 12, "#1f6ab8", "400", SERIF, ls=1), text(150, 136, "OWENSBORO, KENTUCKY", 6.4, "#1f6ab8", "400", SERIF, ls=.6))


@ky("Campbellsville University")
def campbellsville(k):
    frame(k, "#ffffff", INK)
    k.add(text(20, 86, "C", 38, "#7a1f2e", "400", SERIF), text(54, 86, "U", 38, "#7a1f2e", "400", SERIF),
          rect(30, 54, 4, 32, INK), poly([(28, 54), (32, 40), (36, 54)], INK), line(32, 34, 32, 40, INK, 1),
          text(40, 100, "campbellsville.edu", 6.4, INK, "400", SERIF))
    num(k, "#7a1f2e", 190)
    k.over(text(150, 128, "CAMPBELLSVILLE", 13, "#a8263a", "400", SERIF), text(150, 138, "UNIVERSITY", 13, "#a8263a", "400", SERIF))


@ky("Centre College")
def centre(k):
    frame(k, "#0b0b0b", INK, under=rect(0, 0, 300, 40, "#f6d22a") + rect(0, 116, 300, 34, "#f6d22a"))
    k.add(circle(42, 74, 34, "none", stroke="#3a3a3a", sw=1.2), rect(26, 50, 32, 4, "#ffffff"),
          "".join(rect(28 + i * 6, 54, 3, 14, "#ffffff") for i in range(5)), rect(26, 68, 32, 3, "#ffffff"),
          text(42, 88, "CENTRE", 15, "#ffffff", "400", SERIF), text(42, 96, "COLLEGE", 6, "#ffffff", "400", SERIF, ls=1.4))
    num(k, "#ffffff", 190, 90)
    tag(k, "CENTRE.EDU", INK, 14, SANS, "700", y=137, x=150)


@ky("Eastern Kentucky University")
def eku(k):
    frame(k, k.lin([(0, "#8a1f3a"), (1, "#6a0e2a")]), "#ffffff", holes="dot")
    k.add(text(40, 82, "EKU", 24, "#ffffff", "900", SANS, style="italic"), path("M14 88 L70 84 L68 87 L14 91 Z", "#ffffff"))
    num(k, "#ffffff", 186)
    k.over(text(150, 128, "EASTERN KENTUCKY", 11, "#ffffff", "700", SERIF, ls=1.6), text(150, 137, "UNIVERSITY", 11, "#ffffff", "700", SERIF, ls=1.6))


@ky("Georgetown College")
def georgetown(k):
    frame(k, "#0b0b0b", "#ffffff", holes="dot")
    k.add(shield(12, 38, 52, 64, "#f26a1e", "#ffffff", 2.4), text(30, 82, "G", 32, "#141414", "900", SERIF), text(46, 92, "C", 32, "#ffffff", "900", SERIF, stroke="#141414", sw=1))
    num(k, "#ffffff", 186)
    k.over(text(150, 128, "GEORGETOWN COLLEGE", 12.5, "#f26a1e", "900", SANS), text(150, 136, "WWW.GEORGETOWNCOLLEGE.EDU", 7, "#ffffff", "700", SANS))


@ky("KCTCS")
def kctcs(k):
    frame(k, k.lin([(0, "#1f5aa0"), (1, "#14407a")]), "#ffffff", holes="dot")
    k.add(g(ky_map("#8a9aa8", .9), 40, 40, 2.1), sh.sun_rays(214, 140, 20, 46, "#a8b4c0", 180, 360, 18, 3),
          circle(214, 140, 16, "#1f5aa0"), sh.sun_rays(42, 74, 6, 14, "#f2c230", 180, 360, 9, 2),
          text(42, 86, "KENTUCKY", 9, "#ffffff", "900", SANS), text(42, 91, "COMMUNITY & TECHNICAL", 3.4, "#ffffff", "700", SANS),
          text(42, 98, "COLLEGE SYSTEM", 6, "#ffffff", "900", SANS))
    num(k, "#ffffff", 190, stroke="#14407a", sw=.4)


@ky("Kentucky Christian University")
def kcu(k):
    frame(k, k.lin([(0, "#f6d080"), (.6, "#fbeec8"), (1, "#f6d898")], x2=1, y2=0), "#ffffff", holes="dot",
          under=rect(0, 0, 300, 38, "#a8141e") + rect(0, 118, 300, 32, "#0b0b0b"))
    k.add(sh.sun_rays(40, 76, 14, 30, "#f2a52a", 0, 360, 24, 1), text(40, 64, "KCU", 24, "#d82a2a", "900", BLOCK, stroke="#141414", sw=.8),
          path("M28 74 C28 64 52 64 52 74 L50 96 L30 96 Z", "#9a9aa0", stroke="#141414", sw=1), rect(32, 80, 16, 3, "#141414"),
          path("M50 70 C62 66 70 74 66 86", "none", stroke="#d82a2a", sw=5))
    num(k, "#141414", 186, 92)
    tag(k, "Kentucky Christian University", "#ffffff", 12.5, SERIF, "700", y=138, x=150)


@ky("Kentucky State University")
def kysu(k):
    frame(k, "#0b0b0b", "#ffffff", holes="dot")
    k.add(g(sh.horse_head("#2e2e2e", "#2e2e2e"), 14, 30, 1.0),
          path("M10 116 C14 90 22 72 34 60", "none", stroke="#1f9a3a", sw=4), path("M16 116 C20 94 28 78 38 66", "none", stroke="#f2c230", sw=2.4))
    num(k, "#ffffff", 186)
    tag(k, "KENTUCKY STATE", "#ffffff", 15, SLAB, "900", y=138, x=150, ls=.6)



@ky("Kentucky Wesleyan College")
def kwc(k):
    frame(k, "#4a3a8a", "#ffffff", holes="dot")
    k.add(rect(40, 54, 12, 18, "#ffffff"), poly([(40, 54), (46, 44), (52, 54)], "#ffffff"), line(46, 40, 46, 44, "#ffffff", 1),
          text(46, 82, "KENTUCKY", 6.4, "#ffffff", "400", SERIF), text(46, 94, "WESLEYAN", 12, "#ffffff", "400", SERIF),
          text(46, 102, "COLLEGE", 6.4, "#ffffff", "400", SERIF))
    num(k, "#ffffff", 186)
    tag(k, "KWC.EDU", "#ffffff", 18, SERIF, "400", y=139, x=150)


@ky("Lindsey Wilson University")
def lindsey(k):
    frame(k, "#1f5aa0", "#ffffff", holes="dot", under=rect(0, 0, 300, 38, "#c8b48a") + rect(0, 120, 300, 30, "#ffffff"))
    k.add(path("M190 120 L190 70 C190 40 220 40 220 70 L220 120 M230 120 L230 60 C230 30 270 30 270 60 L270 120", "none", stroke="#2a6ab8", sw=8),
          path("M20 80 L20 60 C20 46 40 46 40 60 L40 80 Z", "#ffffff"), path("M24 80 L24 62 C24 54 36 54 36 62 L36 80 Z", "#1f5aa0"),
          text(42, 92, "LINDSEY", 8.6, "#ffffff", "500", SANS, ls=2), text(42, 102, "WILSON", 8.6, "#ffffff", "500", SANS, ls=2),
          text(42, 109, "UNIVERSITY", 4.4, "#ffffff", "500", SANS, ls=1.6))
    num(k, "#ffffff", 186, 92)
    tag(k, "EVERY STUDENT EVERY DAY", "#1f5aa0", 10.5, SANS, "800", y=137, x=150)


@ky("Midway University")
def midway(k):
    frame(k, k.lin([(0, "#1f5ab8"), (1, "#1a4a9a")]), "#ffffff", holes="dot")
    k.add(shield(30, 44, 20, 22, "#f2c230", "#1f2a6a", 1), text(40, 82, "MIDWAY", 13, "#ffffff", "700", SERIF), text(40, 90, "UNIVERSITY", 6, "#ffffff", "700", SERIF))
    num(k, "#ffffff", 190)
    tag(k, "MIDWAY.EDU", "#ffffff", 12.5, SANS, "700", y=134, x=176, ls=1.2)


@ky("Morehead State University")
def morehead(k):
    frame(k, k.lin([(0, "#1f5ab8"), (1, "#123a8a")]), "#ffffff", holes="dot")
    k.add(text(36, 94, "M", 40, "#1f4aa8", "900", BLOCK, stroke="#f2c230", sw=2),
          g(sh.eagle_head("#ffffff", "#ffffff", "#f2c230"), 74, 66, -.42, sy=.42))
    num(k, "#ffffff", 190)
    tag(k, "MOREHEAD STATE", "#f2c230", 15, SANS, "900", y=139, x=150, ls=.6)


@ky("Murray State University")
def murray(k):
    frame(k, "#141a4a", "#ffffff", holes="dot")
    band(k, "#f2c230", 116, 26, 6, 288)
    k.add(text(36, 104, "M", 52, "#f2c230", "900", SERIF, stroke="#141414", sw=1.4),
          path("M30 60 C30 50 42 50 42 60 L40 80 L32 80 Z", "#1f2a6a", stroke="#f2c230", sw=1))
    num(k, "#ffffff", 186, 90)
    tag(k, "MURRAY STATE UNIVERSITY", INK, 11, SANS, "900", y=134, x=150)


@ky("Northern Kentucky University")
def nku(k):
    frame(k, "#0b0b0b", "#f2c230", holes="dot")
    k.add(path("M0 0 L44 0 L0 60 Z", "#f2c230"), path("M44 0 L56 0 L0 76 L0 60 Z", "#ffffff", .8),
          text(44, 90, "NKU", 22, "#ffffff", "400", SERIF), path("M50 66 C48 60 54 56 52 50 C58 56 56 62 54 66 Z", "#f2c230"))
    num(k, "#ffffff", 190)
    tag(k, "NORTHERN KENTUCKY UNIVERSITY", "#f2c230", 10, CONDENSED, "800", y=134, x=150)


@ky("Spalding University")
def spalding(k):
    frame(k, k.lin([(0, "#1f4ab8"), (1, "#1a3a8a")]), "#ffffff", holes="dot")
    k.add(path("M14 40 L58 40 L58 82 C58 100 46 110 36 112 C26 110 14 100 14 82 Z", "#ffffff"),
          path("M42 46 C30 46 26 58 34 66 C42 74 44 84 36 100 C48 96 54 84 48 72 C42 62 40 54 50 50 Z", "#f2c230"),
          path("M14 40 L18 40 L18 82 C18 98 28 106 36 108 L36 112 C24 110 14 100 14 82 Z", "#1f4ab8"))
    num(k, "#ffffff", 190)
    tag(k, "SPALDING UNIVERSITY", "#ffffff", 11, SANS, "700", y=134, x=150, ls=1)


@ky("Thomas More University")
def thomas_more(k):
    frame(k, "#ffffff", "#ffffff", holes="dot", under=rect(0, 0, 300, 40, "#1f5ab8") + rect(6, 124, 288, 16, "#1f5ab8"))
    k.add(shield(28, 30, 40, 48, "#1f5ab8", "#ffffff", 1.6), text(48, 66, "M", 26, "#ffffff", "700", SERIF), rect(46, 34, 4, 40, "#ffffff"),
          text(48, 92, "THOMAS", 10, INK, "400", SERIF, ls=1.6), text(48, 101, "MORE", 10, INK, "400", SERIF, ls=1.6),
          text(48, 109, "UNIVERSITY", 7, INK, "400", SERIF, ls=1.6))
    num(k, "#1f5ab8", 196, 94)
    tag(k, "THOMASMORE.EDU", "#ffffff", 11, SANS, "700", y=136, x=150, ls=.6)


@ky("Transylvania University")
def transy(k):
    frame(k, "#a8142e", "#ffffff", holes="dot")
    k.add(path("M80 0 L140 0 L120 150 L60 150 Z", "#b8243e", .8), path("M200 40 L300 20 L300 60 L200 70 Z", "#b8243e", .8),
          poly([(26, 58), (40, 42), (54, 58)], "#ffffff"), "".join(rect(28 + i * 6, 60, 3, 14, "#ffffff") for i in range(5)),
          text(40, 92, "TRANSYLVANIA", 11, "#ffffff", "800", CONDENSED), text(40, 99, "UNIVERSITY", 4.6, "#ffffff", "700", SANS, ls=1.2))
    num(k, "#ffffff", 190)
    tag(k, "FOUNDED 1780", "#ffffff", 13, SANS, "500", y=136, x=150, ls=2)


@ky("Union Commonwealth University")
def union(k):
    k.face = "#ffffff"
    k.add(path("M0 20 C30 10 50 24 70 14 C90 6 110 20 120 14 L120 30 L0 30 Z", "#9aa0a6", .7),
          path("M200 24 C220 10 250 18 270 10 C286 6 296 16 300 20 L300 34 L200 34 Z", "#9aa0a6", .7))
    frame(k, "#ffffff", INK)
    k.add(path("M8 34 L30 34 L30 90 C30 100 50 100 50 90 L50 34 L72 34 L72 92 C72 116 8 116 8 92 Z", "#f26a1e"))
    num(k, INK, 190)
    k.over(text(150, 128, "Union Commonwealth University", 10, INK, "500", SANS), text(150, 135, "unionky.edu", 5, "#f26a1e", "700", SANS))


@ky("University of Kentucky")
def uk(k):
    frame(k, "#1f45a8", "#ffffff", holes="dot")
    k.add(text(42, 100, "UK", 46, "#ffffff", "900", SERIF, stroke="#1f45a8", sw=1.6),
          path("M10 50 L36 50 M10 98 L36 98", "none", stroke="#ffffff", sw=2.4))
    num(k, "#ffffff", 196)
    tag(k, "GO BIG BLUE!", "#ffffff", 19, SANS, "900", y=139, x=176, style="italic")


@ky("University of Louisville")
def louisville(k):
    frame(k, "#000000", "#e8202a", holes="dot", decal=False)
    k.add(path("M14 40 L36 30 L44 42 C58 44 70 56 72 72 L86 80 L70 86 C66 100 52 108 36 106 L24 116 L22 100 C10 92 6 76 10 62 L4 52 Z", "#e8202a"),
          path("M40 56 L60 62 L44 70 Z", "#141414"), circle(50, 62, 3.4, "#f2c230"), path("M62 74 L84 80 L64 84 Z", "#f2c230"))
    num(k, "#ffffff", 190)
    tag(k, "UNIVERSITY OF LOUISVILLE", "#e8202a", 11.5, SANS, "900", y=124, x=150)


@ky("University of Pikeville")
def pikeville(k):
    frame(k, "#3a3a38", "#ffffff", holes="dot")
    band(k, "#f26a1e", 112, 30, 6, 288)
    k.add(text(40, 64, "UPIKE", 20, "#f26a1e", "900", BLOCK, stroke="#141414", sw=1),
          path("M20 70 C24 64 56 64 60 70 L60 84 C56 96 48 104 40 106 C32 104 24 96 20 84 Z", "#141414"),
          circle(32, 80, 2, "#f26a1e"), circle(48, 80, 2, "#f26a1e"), ellipse(40, 94, 6, 4, "#6a4a2a"))
    num(k, "#ffffff", 186, 90)
    k.over(text(150, 130, "UNIVERSITY OF PIKEVILLE", 12.5, "#ffffff", "800", CONDENSED), text(150, 137, "www.UPIKE.edu", 4.6, "#ffffff", "600", SANS))


@ky("University of the Cumberlands")
def cumberlands(k):
    frame(k, "#ffffff", "#ffffff", holes="dot", under=rect(0, 0, 300, 40, "#a8142e") + rect(6, 126, 288, 16, "#1f3a6a"))
    k.add(path("M10 54 C24 40 50 40 66 50 L58 58 L66 64 C56 66 44 62 40 58 Z", "#1f3a8a"), path("M24 52 L60 52 L58 46 Z", "#d82a2a"),
          path("M30 60 C24 72 26 90 40 96 C52 92 56 80 52 66 Z", "#f2dcc8", stroke="#1f3a6a", sw=1.4),
          text(54, 58, "UC", 10, "#ffffff", "900", SERIF, stroke="#d82a2a", sw=.6), star(30, 96, 4, "#d82a2a"))
    num(k, "#1f3a6a", 190, 92)
    k.over(text(150, 122, "GO PATRIOTS!", 8, "#a8142e", "800", SANS),
           text(150, 129, "UNIVERSITY OF THE", 3.4, "#ffffff", "500", SANS, ls=1.4), text(150, 138, "CUMBERLANDS", 10, "#ffffff", "400", SERIF))


@ky("Western Kentucky University")
def wku(k):
    frame(k, "#e8202a", "#ffffff", holes="dot")
    k.add(text(200, 110, "WKU", 80, "#d01a22", "900", SERIF, opacity=.7),
          path("M18 76 C10 60 24 40 44 46 C62 50 66 70 60 82 L76 74 L78 80 L60 92 L60 110 L52 112 L48 100 L38 102 L36 114 L28 114 L30 100 "
               "C20 96 14 88 18 76 Z M18 80 L4 70 L4 78 Z", "#e8202a", stroke="#141414", sw=1.6),
          ellipse(38, 60, 5, 6, "#ffffff", ), ellipse(50, 60, 5, 6, "#ffffff"), circle(38, 62, 2.2, "#141414"), circle(50, 62, 2.2, "#141414"),
          rect(32, 80, 22, 9, "#ffffff"), text(43, 87, "WKU", 7, "#e8202a", "900", SERIF))
    num(k, "#ffffff", 196)
    tag(k, "WESTERN KENTUCKY UNIVERSITY", "#ffffff", 12, CONDENSED, "500", y=136, x=150)
