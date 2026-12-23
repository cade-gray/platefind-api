"""Virginia's college plates, Radford to Wytheville, in the DMV's order; see
va_college.py for the first half of the alphabet and the rules on school marks."""

import math

import insignia as ins
import mascots
import varsity as v
from emblems import ellipse
from kit import SANS, circle, g, path, rect, star, text
from va import GOUDY, GREY, INK, MYRIAD, ROMAN, WHITE, band, caps, clip, lab, tag
from va import plate as college
from va_college import AZURE, BODONI, FUT, ICE, OPT, SLABF

COND = "'Avenir Next Condensed','Gill Sans','Arial Narrow',sans-serif"
TRAJAN = "'Trajan Pro','Times New Roman',serif"


def stretch(x, y, body, size, fill, sx, family=SANS, weight="800", sy=1, skew=0, **kw):
    """Lettering widened or narrowed about its centre."""
    return f'<g transform="translate({x} {y}) skewX({-skew}) scale({sx} {sy})">{text(0, 0, body, size, fill, weight, family, **kw)}</g>'


def spots(*xy, r=2.7, fill=WHITE):
    return "".join(circle(x, y, r, fill) for x, y in xy)


def scallop(cx, cy, r, c, n=36, bump=2.2):
    return "".join(circle(round(cx + r * math.cos(i * math.tau / n), 2), round(cy + r * math.sin(i * math.tau / n), 2), bump, c) for i in range(n))


# ------------------------------------------------------------------ R to S

@college("Radford University Highlanders", plain=True, face="#f5f5f6", head="#c8203a", box="#c8203a")
def _(k):
    r, n = "#d0203a", "#2a4a66"
    k.add("".join(g(text(0, 0, c, 17, r, "900", "'Avenir Next Condensed',Impact,sans-serif", sx=.74), x, y, 1, rotate=a) for c, x, y, a in
                  (("R", 18, 72, -14), ("A", 26, 70, -9), ("D", 34, 69, -4), ("F", 42, 68.4, 0), ("O", 50, 69, 5), ("R", 58, 70.4, 10), ("D", 66, 72.6, 15))),
          path("M20 76C34 70 50 70 63 76C62 88 57 97 51 102L41.5 106L32 102C26 97 21 88 20 76Z", r), path("M24 78L31 76V94C27 90 25 84 24 78ZM59 78L52 76V94C56 90 58 84 59 78Z", n), path("M24.6 82H31M52 82H58.6M26 87H31M52 87H57", "none", stroke="#dfe4e8", sw=1.1),
          path("M32 78C38 74 46 74 51 77V103L41.5 99L32 103Z", r, stroke="#dfe4e8", sw=1.1), stretch(41.6, 96, "R", 25, "#f6f7f8", .95, "Impact,'Arial Black',sans-serif", "900", stroke="#9b1b2c", sw=1.4, skew=4), path("M38 103L41.5 101L45 103L41.5 105Z", n))
    tag(k, "HIGHLANDERS", "#c8203a", 13, 104, OPT, y=135, weight="800")


@college("Randolph College", digits="#1a2a80", head="#2430c0", box="#2f3fc8", face="#fdfdfe")
def _(k):
    y, d = "#f6e81c", "#5a551c"
    k.add(ellipse(44, 80, 26, 36, y, stroke=d, sw=1.2), ellipse(44, 80, 19, 28, "none", stroke=d, sw=1.4), ellipse(44, 80, 16.6, 25, "none", stroke=d, sw=.6), ellipse(44, 81, 13, 21, y, stroke=d, sw=1.3),
          ins.arc_text("RANDOLPH COLLEGE", 20.6, 0, 5, d, cx=44, cy=69.6, span=176), lab(44, 114, "1891", 4.8, d, 13, ROMAN),
          clip(k, "M31 81A13 21 0 1 0 57 81A13 21 0 1 0 31 81Z", rect(28, 58, 32, 13, y) + path("M30 71.6H58", "none", stroke=d, sw=1) + "".join(path(f"M30 {b}L44 {b - 11}L58 {b}", "none", stroke=d, sw=1.6) for b in (86, 90.4, 94.8))),
          path("M44 62.6V71M41 65.6H47", "none", stroke=INK, sw=2.6), path("M37 93C38 91 41 93 44 93C47 93 50 91 51 93C51 97 48 100 44 100C40 100 37 97 37 93Z", INK))
    caps(k, "RANDOLPH COLLEGE", 150, 137, 128, 15, "#2a2c36", GOUDY)


@college("Randolph Macon Col - Sch Seal", mid=(18, 282, 114, 185), dots=True, digits="#24307c", face=ICE, head="#2f45b8", box="#3a52bc", low=False)
def _(k):
    dk, br, lt = "#3a2a1a", "#a87a3c", "#dcb878"
    k.add(rect(7.6, 7.6, 284.8, 134.8, "none", rx=6, stroke="#3a52bc", sw=1.2), circle(150, 80, 25.6, dk), circle(150, 80, 24, br), circle(150, 80, 18.4, lt, stroke=dk, sw=1.4), ins.arc_text("RANDOLPH-MACON COLLEGE", 20, 0, 4.4, "#f2deb0", cx=150, cy=80, span=236, weight="800"),
          clip(k, "M150 62A18 18 0 1 0 150.1 62Z", path("M130 74C134 60 166 60 170 74L160 70H140Z", dk) + path("M132 84H168V88H132ZM136 74H164V84H136Z", br) + path("M150 66V88M143 74H157", "none", stroke="#fff2d0", sw=2) + path("M138 88L134 100H166L162 88Z", dk) + path("M142 90V98M146 90V99M150 90V99M154 90V99M158 90V98", "none", stroke=br, sw=1)), ins.arc_text("1830", 20, 180, 4.4, "#f2deb0", cx=150, cy=80, span=34, inside=True))
    k.over(lab(150, 128, "RANDOLPH-MACON COLLEGE", 11.6, "#3a4c9c", 158, GOUDY, "600"), lab(150, 138, "ASHLAND, VIRGINIA", 8.6, "#3a4c9c", 86, GOUDY, "600"), spots((60, 133), (240, 133), fill="#5b6a74"))


@college("Randolph Macon College - Yellow Jack", plain=True, low=False, face="#f6f6f7", head="#1f3a66", box="#1f3a66")
def _(k):
    y = "#f2c41c"
    k.add(v.word("RMC", 13, 46, 57, 19, INK, y, s=5, ew=1.1, edge2=INK, ew2=1, lift=(2, 0, 1), foot=False), g(mascots.hornet_strike(), 18, 64, .56))
    band(k, INK, 116, 28)
    k.over(stretch(150, 136, "Randolph-Macon College", 18, y, 1.12, SLABF, "800"), spots((62, 140), (238, 140), r=2.2))


@college("Regent University", mid=(14, 280, 111, 188), digits="#17285c", head="#1c2f70", box="#22357c", face="#fdfdfe")
def _(k):
    b, n, o = "#5b7fc8", "#22357c", "#f0a020"
    k.add(path("M134 78C126 88 118 92 110 97L118 98L128 94L140 86ZM164 78C172 88 180 92 188 97L180 98L170 94L158 86Z", o, stroke="#b9cbe8", sw=1), circle(149, 76, 22, "#f4f7fc", stroke=n, sw=1.8), circle(149, 76, 17, "none", stroke=b, sw=1), ins.arc_text("REGENT UNIVERSITY", 18.4, 180, 3.6, b, cx=149, cy=76, span=200, inside=True),
          path("M136 62H162V78C162 86 156 90 149 94C142 90 136 86 136 78Z", WHITE, stroke=n, sw=1.2), path("M136 62H149V77H136ZM149 77H162C162 86 156 90 149 94Z", n), path("M155 66V74M152 69H158", "none", stroke=b, sw=1.4), clip(k, "M136 62H162V78C162 86 156 90 149 94C142 90 136 86 136 78Z", path("M130 62L138 58L170 92L162 96Z", o)),
          path("M136 60C132 54 134 48 140 48C143 48 146 50 149 53C152 50 155 48 158 48C164 48 166 54 162 60Z", "#f4f7fc", stroke=b, sw=2.2), path("M149 45V58M137 60H161", "none", stroke=n, sw=2.4), circle(149, 44, 1.8, n), "".join(circle(x, y, 1.2, b) for x, y in ((140, 48), (158, 48), (135, 54), (163, 54))),
          path("M142 96L149 88L156 96L152 99L149 96L146 99Z", o))
    tag(k, "Regent University", "#24386f", 15.4, 142, GOUDY, y=136)


@college("Roanoke College", digits="#1c2a5c", head="#15161a", box="#1f2126", face="#fbfdff", low=False)
def _(k):
    k.add(path("M6 60L22 44L40 52L74 62L120 68L180 78L240 70L294 78V120H6Z", "#e4f2fa"), path("M6 72C40 58 70 72 110 78C160 84 220 82 294 90V120H6Z", "#d2e9f6"), path("M6 62C20 56 30 64 34 74C40 88 60 82 74 88C96 98 130 106 180 104C230 102 270 104 294 108V122C200 118 120 120 78 122L6 130Z", "#c9e06a"), path("M60 118C100 108 200 112 294 112V126H60Z", "#a9cc4a"))
    k.add(path("M6 86L22 82L62 106L68 112L46 104L40 102Z", "#3a3d4a"), path("M34 92L66 106V112L44 104Z", "#4a4d5c"), path("M38 92V100M52 98V105", "none", stroke=WHITE, sw=2.2), path("M44 104L70 111V126L44 122Z", "#e8743c", stroke=INK, sw=.8), "".join(path(f"M{x} {y}l5 1.4v9l-5 -1.4Z", "#33364a", stroke=WHITE, sw=.8) for x, y in ((48, 107.6), (56, 109.6), (63.6, 111.6))),
          path("M4 100L22 84L48 112H4Z", INK, stroke=WHITE, sw=2.4), path("M12 106C14 99 19 102 22 95C25 102 30 99 33 106Z", "none", stroke="#c9ccd4", sw=1.4), circle(22, 101, 2, "none", stroke="#c9ccd4", sw=1), rect(4, 111, 46, 3, WHITE), rect(4, 114, 44, 9, INK), "".join(rect(x, 115, 3.6, 8, "#d6d8de") for x in (8, 16, 24, 32, 40)), rect(4, 122.4, 48, 1.6, "#8a8d98"))
    k.add(path("M4 124C100 116 200 128 296 118V146H4Z", "#c9e06a"))
    tag(k, "ROANOKE COLLEGE", "#24262e", 17, 156, OPT, y=139, weight="600")


@college("Sentara College of Health Sciences", sx=(82, 262), digits="#33365f", face=GREY, head="#2f78bc", box="#3a86c4", low=False)
def _(k):
    o, d = "#f0b850", "#3a3c42"
    k.add(path("M28 62C28 55 48 54 48 61C48 67 36 68 34 64C38 65 42 64 42 61.6C42 59 32 59 32 64C32 67 36 68 38 68.4C32 68 28 66 28 62Z", o), lab(38, 78, "SENTARA", 11.5, d, 53, BODONI, "500", ls=.6), lab(38, 87, "College of Health Sciences", 6, d, 53, ROMAN, "400"), lab(38, 98.4, "sentara.edu", 8, INK, 38, MYRIAD, "800"))
    k.over(lab(150, 130, "Sentara College of Health Sciences", 10.6, "#2c2e34", 166, SANS), lab(150, 140.6, "Est. 1892", 8.6, "#2c2e34", 38, SANS), spots((58, 133), (242, 133), fill="#fafafa"))


@college("Shenandoah University", digits="#26356c", sx=(80, 283), face=lambda k: k.lin([(0, "#c4d3e6"), (.45, "#dfe7f0"), (.8, "#b9cade"), (1, "#a8bdd6")]), head="#2a4a94", box="#4a66a4", low=False)
def _(k):
    r, n = "#c4342c", "#26305c"
    k.add(ellipse(200, 60, 60, 9, "#eef2f7", opacity=.7), ellipse(120, 92, 50, 8, "#eef2f7", opacity=.7), ellipse(250, 98, 44, 7, "#eef2f7", opacity=.6))
    k.add(path("M4 4H60C74 34 62 62 68 88C74 110 110 121 160 121C210 121 260 118 296 112V146H4Z", r), path("M4 112C20 128 60 140 120 146H4Z", n), path("M4 108C22 126 66 138 130 146", "none", stroke="#e9e4e0", sw=1.2),
          ins.arc_text("SHENANDOAH UNIVERSITY", 24.6, 0, 5, "#f7ece6", cx=36, cy=81, span=186), ins.arc_text("WINCHESTER, VIRGINIA", 24.6, 180, 5, "#f7ece6", cx=36, cy=81, span=146, inside=True), circle(8.8, 81, 1, "#f7ece6"), circle(63.2, 81, 1, "#f7ece6"))
    sh = "M21 67H51V82C51 92 44 98 36 103.4C28 98 21 92 21 82Z"
    k.add(clip(k, sh, rect(18, 60, 36, 46, "#fbf6ea") + path("M18 64H54V82C46 72 32 78 18 73Z", n) + path("M18 90C26 84 46 84 54 90V110H18Z", r) + path("M36 85V108H54V90C48 86 42 85 36 85Z", "#fbf6ea")), path(sh, "none", stroke="#8d99a4", sw=1.8), star(44, 72.4, 1.8, "#fbf6ea"), circle(38.6, 70.4, .9, "#fbf6ea"), lab(30.6, 94, "18", 6, "#fbf6ea", 8, ROMAN), lab(41.6, 94, "75", 6, r, 8, ROMAN))
    tag(k, "SHENANDOAH UNIVERSITY", "#fdf3ee", 13.6, 172, OPT, y=139.4, weight="600")


@college("Southwest Virginia Community College", digits="#1f2f54", head="#1f4a90", box="#26529a", face="#f7f7f8", low=False)
def _(k):
    r, n = "#a62c2e", "#27406c"
    k.add(path("M8 42C16 56 32 56 40 66C45 72 47 77 49 77C52 72 60 70 66 80V83C62 79 58 82 54 85C50 88 45 88 43 92C42 82 40 76 34 71C24 64 12 62 8 42Z", r), path("M9 57C16 68 28 66 35 76C40 84 41 94 39 101C37 96 36 90 33 85C27 74 13 74 9 57Z", r), path("M10 71C15 79 25 78 31 86C36 94 34 104 29 109C24 114 15 112 14 103C18 109 26 108 28 101C30 92 24 88 18 85C13 82 10 78 10 71Z", n))
    k.over(lab(150, 129.6, "Southwest", 19, "#26406c", 96, GOUDY), lab(150, 140, "Virginia Community College", 9.6, "#26406c", 96, GOUDY))


@college("Sweet Briar College", low=False, digits="#1f3470", head="#1f7a4a", box="#2a7f52", face="#f6fafd")
def _(k):
    gr, dg, y, r = "#5f9a4a", "#1f5a3c", "#e6d95a", "#d83a3c"
    ves = lambda a, b, w: f"M39 {a}C{39 + w} {a + 20} {39 + w} {b - 20} 39 {b}C{39 - w} {b - 20} {39 - w} {a + 20} 39 {a}Z"
    k.add(path(ves(46, 122, 38), gr), path(ves(47.4, 120.6, 36.6), "none", stroke="#d8e4a0", sw=.7), path(ves(54, 114, 27.4), dg, stroke="#d8e4a0", sw=.8), ins.arc_text("SWEET BRIAR COLLEGE", 28, 90, 4.6, "#e6ecc0", cx=33.6, cy=84, span=110), ins.arc_text("ROSAM QUAE MERUIT", 28, 270, 4.6, "#e6ecc0", cx=44.4, cy=84, span=110))
    sh = "M26 74H52V90C52 98 46 102 39 107C32 102 26 98 26 90Z"
    k.add(clip(k, sh, rect(24, 70, 30, 40, dg) + rect(39, 74, 14, 14, r) + rect(24, 88, 15, 20, r) + path("M43 74V88M48 74V88M30 88V106M35 88V106", "none", stroke=y, sw=1.6) + path("M26 78H39M26 83H39M30 74V88M35 74V88M39 93H53M39 98H53M43 88V104M48 88V104", "none", stroke="#dfe9e2", sw=1)), path(sh, "none", stroke=y, sw=1.2), rect(26, 70, 26, 5, y), "".join(circle(x, 72.4, 1.4, "#8a1c2c") for x in (30, 36, 42, 48)), path("M27 100C31 108 47 108 51 100L53 105C47 113 31 113 25 105Z", y, stroke=dg, sw=.6))
    band(k, "#1f6a44", 121, 23)
    tag(k, "SWEET BRIAR COLLEGE", WHITE, 16.6, 160, GOUDY, y=138, weight="500")
    k.over(spots((60, 133), (242, 133)))


# ------------------------------------------------------------------ T to U

@college("Texas A & M University", dots=True, digits=INK, head="#2f3fd0", box="#3b46c8", face="#fdfdf8")
def _(k):
    m = "#2e1212"
    k.add(v.word("A", 12, 74, 19, 21, m, s=4.6, ew=0), v.word("M", 52, 74, 20, 21, m, s=4.6, ew=0), v.word("T", 24, 58, 36, 45, m, WHITE, s=10, ew=1.4))
    tag(k, "TEXAS A&M UNIVERSITY", "#3a1a1a", 13.6, 156, ROMAN, y=137, weight="600")


@college("The George Washington University (redesign)", plain=True, face="#f6f7f8", head=AZURE, box=AZURE)
def _(k):
    t, n = "#d9c08c", "#1c3350"
    gee = path("M44 72L48 64L41 66C28 62 12 72 13 88C14 100 32 100 37 94L41 80H30L28 86H33L32 90C24 94 21 88 23 82C26 73 34 70 38 73L37 76Z", t, stroke=n, sw=2, join="round")
    k.add(gee, path("M39 82H48L47 95L55 82H61L59 95L66 82H73L56 108L52 100L36 108Z", t, stroke=n, sw=2, join="round"))
    tag(k, "THE GEORGE WASHINGTON UNIVERSITY", n, 12.6, 160, COND, y=136.6, weight="700")


@college("Tidewater Community College", digits="#1f3a66", face=lambda k: k.lin([(0, "#e4dcb4"), (.5, "#ddd3a4"), (1, "#e2dab0")]), head="#1f4a80", box="#26528a", low=True)
def _(k):
    n = "#22406a"
    k.add(rect(6, 6, 288, 138, "none", rx=8, stroke="#8f8430", sw=4),
          clip(k, "M40 51.6A15.2 15.2 0 1 0 40.1 51.6Z", rect(22, 50, 36, 34, n) + "".join(path(f"M20 {y}C28 {y - 5} 34 {y + 5} 42 {y}C48 {y - 4} 54 {y} 60 {y - 2}", "none", stroke="#e0d7aa", sw=2) for y in (59, 65, 71, 77))),
          "".join(lab(40, y, s, 9.4, n, w, COND, "800", ls=.8) for y, s, w in ((94, "TIDEWATER", 48), (104, "COMMUNITY", 52), (114, "COLLEGE", 38))))


@college("UNC Tar Heels", digits="#17205a", head="#2430d0", box="#2f45c8", face="#fdfdfe")
def _(k):
    c, n = "#4fa8e4", "#1a2470"
    cee = "M66 72L74 64V60H66L63 57H30L22 64V94L30 101H63L66 98H74V93L66 86H61V91H34V67H61V72Z"
    k.add(path(cee, c, stroke=WHITE, sw=5), path(cee, c, stroke=n, sw=2.6), v.word("N", 13, 60, 33, 39, c, n, s=7.4, ew=1.4, edge2=WHITE, ew2=1.6))
    tag(k, "UNC TAR HEELS", "#3f9ae0", 17, 146, OPT, y=139, weight="800")


@college("United States Air Force Academy", digits="#30386c", face=GREY, head="#3f62b0", box="#4a6cb4")
def _(k):
    br, dk = "#8a4a34", "#4a2a20"
    k.add("".join(circle(x, y, r, "#9a9c9e") for x, y, r in ((41, 52, 12), (30, 60, 7), (52, 60, 7), (34, 66, 7), (48, 66, 7), (41, 66, 8))), g(ins.eagle_up(br, dk, "#f3f3f0", br, shield=False), 41, 57, .6), path("M27 73H55", "none", stroke="#3a52a4", sw=2.6),
          path("M23 77H59L62 82L59 88C58 94 61 98 60 106C58 113 49 115 41 119C33 115 24 113 22 106C21 98 24 94 23 88L20 82Z", "#dfe1e3", stroke="#7a4a30", sw=1.4))
    sh = "M23 77H59L62 82L59 88C58 94 61 98 60 106C58 113 49 115 41 119C33 115 24 113 22 106C21 98 24 94 23 88L20 82Z"
    k.add(clip(k, sh, rect(18, 76, 46, 15, "#141519") + path("M18 91H64V104L58 102L52 106L46 102L41 105L36 102L30 106L24 102L18 104Z", "#7faccb")), path("M31 112L33.4 97L36 112ZM46 112L48.6 97L51 112Z", INK), star(41, 84, 3.2, "#f3f3f0"), path(sh, "none", stroke="#7a4a30", sw=1.2),
          path("M12 104C9 100 15 99 16 103L15 111C22 122 60 122 67 111L66 103C67 99 73 100 70 104L70 113C62 127 20 127 12 113Z", "#e9e6da", stroke="#c89a3c", sw=1.1), ins.arc_text("UNITED STATES AIR FORCE ACADEMY", 46, 180, 3.3, INK, cx=41, cy=76.4, span=66, inside=True, family=SANS))
    tag(k, "U.S. AIR FORCE ACADEMY", "#2f55a8", 13, 146, ROMAN, y=138.6, weight="500")


@college("United States Military Academy", dots=True, digits=INK, head="#2f3fd0", box="#3b46c8", face="#fdfdf8")
def _(k):
    y, r = "#f2dc1c", "#c8442c"
    k.add(path("M20 66H64V88C64 100 52 108 42 113C32 108 20 100 20 88Z", INK), "".join(rect(x, 86, 3.4, h, WHITE) for x, h in ((23, 12), (30, 19), (37, 23), (44, 23.6), (51, 19), (58, 12))),
          path("M16 56C26 62 34 58 42 62C50 58 58 62 68 56C66 64 60 70 52 71L42 74L32 71C24 70 18 64 16 56Z", INK, stroke="#fdfdf8", sw=1), path("M40 60L44 58L43 63Z", y),
          "".join(g(path("M0 0C6 -4 10 2 16 -2M0 4C6 0 10 6 17 3M1 8C6 5 10 10 15 8", "none", stroke=r, sw=1.8), x, 66, s, sy=1) for x, s in ((54, 1), (30, -1))), "".join(g(path("M0 0L17 0M0 4L18 4", "none", stroke=y, sw=.7), x, 67, s, sy=1) for x, s in ((55, 1), (29, -1))),
          g(v.spartan(y, INK), 42, 89, .27))
    tag(k, "U.S. MILITARY ACADEMY", INK, 13.6, 156, ROMAN, y=137.4, weight="600")


@college("United States Naval Academy", dots=True, digits="#24307c", face=ICE, head="#2f45b8", box="#3a52bc")
def _(k):
    b, lt, d = "#4f62b0", "#a8b8e6", "#4a5068"
    k.add(path("M41 47V58M36 50V56H46V50M34.6 51L36 48.6L37.4 51M44.6 51L46 48.6L47.4 51M39.6 48L41 45.6L42.4 48", "none", stroke=b, sw=1.5), rect(31, 60, 20, 5, d), rect(33, 64, 16, 7, lt, stroke=b, sw=1), path("M35 67H47", "none", stroke=b, sw=1.6),
          path("M24 72H58V94C58 102 48 106 41 111C34 106 24 102 24 94Z", lt, stroke=d, sw=1.6), path("M27 76H55V93C55 99 47 103 41 107C35 103 27 99 27 93Z", b), path("M31 90H51L48 95H34ZM34 88V80M40 88V78M46 88V80", lt, stroke="#e8eefb", sw=1.3), path("M35 80H45M36 84H45", "none", stroke="#e8eefb", sw=2),
          path("M21 74C14 84 16 98 25 106M61 74C68 84 66 98 57 106", "none", stroke=d, sw=3.4), path("M21 74C14 84 16 98 25 106M61 74C68 84 66 98 57 106", "none", stroke="#d6def6", sw=1.2), "".join(circle(x, y, 2.2, "#b9a45c") for x, y in ((22, 72), (60, 72))), path("M24 108C32 114 50 114 58 108L60 111C50 119 32 119 22 111Z", "#d6def6", stroke=d, sw=1), path("M41 116V120M37 117L36 120M45 117L46 120", "none", stroke=b, sw=1.2))
    tag(k, "U.S. NAVAL ACADEMY", "#4a5a94", 14, 146, ROMAN, y=138, weight="600")


@college("Univ of Virginia - Rotunda", digits="#1a2a80", head="#2430c0", box="#2f3fc8", face="#fdfdfe")
def _(k):
    br, d, gr = "#7c2c22", "#2a2c30", "#8d9094"
    k.add(rect(14, 55, 56, 14, "#2c5a34"), rect(14, 67, 56, 38, br), path("M20 68C22 54 62 54 64 68Z", WHITE, stroke=gr, sw=1), path("M26 62C32 56 52 56 58 62", "none", stroke="#c3c6ca", sw=1), rect(38, 55, 8, 2, gr),
          path("M14 76L42 65L70 76Z", WHITE, stroke=d, sw=1.2), circle(42, 72, 1.6, "none", stroke=d, sw=.8), rect(13, 76, 58, 4, WHITE, stroke=d, sw=.8), "".join(rect(x, 80, 5, 25, WHITE, stroke="#a5a8ac", sw=.6) for x in (15, 25, 34.6, 44.6, 54, 64)), "".join(rect(x, 84, 2.6, 6, d) + rect(x, 94, 2.6, 7, d) for x in (21.4, 31, 50.8, 60.4)), rect(40.6, 86, 3, 19, "#c9ccd0", stroke=d, sw=.5), rect(12, 105, 60, 2.6, gr), rect(10, 108, 64, 2.6, "#6d7075"))
    k.over(text(147, 138, "UNIVERSITY", 15, "#2a3470", "600", ROMAN, "end", fit=74), lab(153, 138, "of", 10, "#2a3470", None, ROMAN, "400", style="italic"), text(160, 138, "VIRGINIA", 15, "#2a3470", "600", ROMAN, "start", fit=62))


@college("Univ of Virginia - Sabre", digits="#1f4a86", head=AZURE, box=AZURE, face="#f6f6f7")
def _(k):
    n, o = "#26406c", "#f0702c"
    sab = path("M0 0C10 12 24 18 46 16L50 14.6L51.6 18L47 19.4C24 22 8 14 0 0Z", n) + path("M45 17C46 23 53 24 57 19M44 15.6L62 17.6", "none", stroke=n, sw=2, cap="round")
    k.add(path("M22 51H36.6L43.4 71L50 51H65L46 87H41Z", n), path("M25.4 53H35L43.4 76L52 53H61.6L44.6 84H42.4Z", o), g(sab, 13, 74), f'<g transform="translate(74 74) scale(-1 1)">{sab}</g>')
    tag(k, "GO HOOS", "#26406c", 15, 74, OPT, y=137, weight="800")


@college("Univ of Virginia - Wise", digits="#1f4a86", head="#1f62b0", box="#2f6cb8", face="#f7fafe")
def _(k):
    r, d = "#dc3454", "#2f3840"
    k.add(rect(20, 47, 40, 70, WHITE, stroke=d, sw=2.4), rect(24.6, 51.6, 30.8, 31.6, r), path("M27 64C29 53 51 53 53 64", "none", stroke=WHITE, sw=1.4), path("M27 69L40 61L53 69Z", WHITE), rect(26, 70, 28, 1.6, WHITE), "".join(rect(x, 72.4, 2, 7.4, "#f6b6c2") for x in (28, 32.4, 36.8, 41.2, 45.6, 50)), rect(26, 80.4, 28, 1.4, WHITE),
          lab(40, 98, "UVA", 15.6, d, 30, OPT, "500"), rect(25, 100.6, 30, 1.3, r), lab(40, 113.6, "WISE", 13.6, d, 30, OPT, "500"))
    tag(k, "The University of Virginia's College at Wise", "#d0304e", 11.4, 168, GOUDY, y=137, weight="500")


@college("University of Florida", sx=(81, 283), low=False, digits="#1f4090", head="#f4f6fc", box="#e8ecf8", ink="#2a46b0", face="#fafbfc")
def _(k):
    b, o, gr = "#2350b8", "#ee5a24", "#1f6a3a"
    for d, e in (("M4 4H296V38C200 32 100 32 4 38Z", "M4 38C100 32 200 32 296 38V41C200 35 100 35 4 41Z"), ("M4 119C100 124 200 124 296 119V146H4Z", "M4 116C100 121 200 121 296 116V119.4C200 124.4 100 124.4 4 119.4Z")):
        k.add(path(d, b), path(e, o))
    k.add(path("M70 58C54 46 24 44 14 60C4 80 26 92 44 91C56 90 66 87 69 82", "none", stroke=o, sw=4.4), path("M70 58C54 46 24 44 14 60C4 80 26 92 44 91C56 90 66 87 69 82", "none", stroke=b, sw=1), g(v.gator(gr, b), 43, 70, .6, rotate=-6), text(43, 104, "The Gator Nation", 7.6, "#2a3a6c", "600", "'Bradley Hand','Segoe Print',cursive", fit=54))
    tag(k, "UNIVERSITY OF FLORIDA", WHITE, 13.4, 160, OPT, y=138.4, weight="700")
    k.over(spots((60, 134), (240, 134)))


@college("University of Mary Washington", sx=None, digits="#1f3a80", head="#2f5cb4", box="#3a66ba", face="#eef2f7")
def _(k):
    from va import serial
    n = "#1f2f6a"
    k.add(path("M230 66C240 70 246 64 236 60L250 66L237 55L254 64L245 52L258 65L252 55C262 62 268 74 268 88L276 86C268 78 270 70 268 66L274 74L273 52L277 72L279 52L283 70L286 58L287 73L292 66L290 77L297 70L292 84L286 90L278 102L279 108C276 112 270 113 262 110C256 106 250 102 250 97L252 92C254 90 257 90 260 90C250 78 240 74 230 66Z", n),
          path("M252 91C245 91 240 97 243 104L246 100C250 101 252 99 253 97Z", "#f4f6fa", stroke=n, sw=1), circle(249.6, 95, .9, n), path("M243 109L250 106L248 113M252 113L254 108L257 114M280 104L288 104L285 112L279 114M286 104L290 109", "none", stroke="#6a76a4", sw=1.3), path("M272 90L269 98M276 92L272 101", "none", stroke="#aab4d4", sw=1))
    k.over(serial("MW4728", 18, 224, "#1f3a80"))
    caps(k, "UNIVERSITY OF MARY WASHINGTON", 150, 137, 164, 12.6, "#2a3a80", GOUDY)


@college("University of Maryland", digits="#1a2a80", head="#2430c0", box="#2f3fc8", face="#fdfdfe")
def _(k):
    y, dk, r = "#f0b43c", "#2a1c14", "#d4202e"
    k.add(path("M22 52C10 58 10 82 20 92L34 90V52Z", "#7a2a1c", stroke=dk, sw=1.6), path("M16 60L28 66M14 72L28 74M16 84L28 82", "none", stroke=dk, sw=1.2), path("M28 88L20 103H38L42 95L50 95L54 103H70C72 96 66 90 64 84L58 78H34Z", y, stroke=dk, sw=1.6), path("M40 98C42 94 50 94 52 98", "none", stroke=dk, sw=1.2),
          path("M28 58C34 50 60 50 66 60C72 66 74 74 68 80L58 82L58 72L34 76L20 72C18 64 22 60 28 58Z", y, stroke=dk, sw=1.6), path("M34 52C30 42 44 34 56 40C66 42 71 48 68 53C64 53 60 52 58 54C62 58 66 56 69 58C64 64 56 66 48 62C40 62 36 58 34 52Z", y, stroke=dk, sw=1.6), path("M53 47C56 44 60 46 60 48ZM44 45L52 47", dk, stroke=dk, sw=1.2), path("M55 55C58 60 64 58 68 58L66 54Z", "#a81c24", stroke=dk, sw=.8),
          v.word("M", 20, 63, 34, 24, r, WHITE, s=7.4, ew=1.2, edge2=dk, ew2=1, skew=10), path("M60 70C66 74 66 80 60 82L54 79C50 77 52 72 56 73Z", y, stroke=dk, sw=1.4), path("M16 78C20 76 24 80 22 84L16 86C12 84 12 80 16 78Z", y, stroke=dk, sw=1.4))
    tag(k, "UNIVERSITY OF MARYLAND", "#d0303c", 13, 158, ROMAN, y=137.4, weight="600")


@college("University of Michigan", digits="#1f2a7c", head="#22243c", box="#2a2c48", face="#f7f9fc")
def _(k):
    b, y = "#2a2f80", "#f2dc1c"
    k.add(v.word("M", 15, 56, 50, 35, b, "#a8953c", s=11, ew=1), rect(9, 69, 62, 8.6, y, stroke="#8a7a24", sw=.8), stretch(40, 76, "MICHIGAN", 7.4, b, 1.25, SANS, "800"), lab(40, 104, "GO BLUE", 14, "#33386c", 54, OPT, "500"))
    caps(k, "UNIVERSITY OF MICHIGAN", 150, 137, 156, 14, "#2e315c", GOUDY)


@college("University of Notre Dame", digits="#1f2f80", head="#2436b8", box="#2f45bc", face="#fcfdfe")
def _(k):
    b, y = "#2350a0", "#d8bc72"
    k.add(path("M14 64H54L63 72V86L54 94H14M24 64V94", "none", stroke=b, sw=6.6), path("M14 64H54L63 72V86L54 94H14M24 64V94", "none", stroke=y, sw=2.6), v.word("N", 21, 57, 38, 43, b, y, s=8.6, ew=1.3))
    tag(k, "UNIVERSITY OF NOTRE DAME", "#3a62b4", 13, 160, ROMAN, y=137.4, weight="500")


@college("University of Richmond - Crest", digits="#1a2a80", head="#2430c0", box="#2f3fc8", face="#fcfdfe")
def _(k):
    b, r = "#3a72dc", "#e8202c"
    sh = "M17 68H65V80C65 94 54 101 41 108C28 101 17 94 17 80Z"
    k.add(rect(17, 49.6, 48, 1.7, b), lab(41, 56, "UNIVERSITY OF", 4.4, b, 44, ROMAN, "500", ls=1), lab(41, 65, "RICHMOND", 10, b, 48, GOUDY, "500"),
          clip(k, "M19.6 70H62.4V80C62.4 92 53 99 41 105.4C29 99 19.6 92 19.6 80Z", "".join(rect(19 + 8.8 * c, 70 + 9 * q, 8.8, 9, r) for q in range(4) for c in range(5) if (c + q) % 2)), path(sh, "none", stroke=b, sw=1.7))
    tag(k, "UNIVERSITY OF RICHMOND", "#3a62c4", 13.4, 158, ROMAN, y=137.4, weight="500")


@college("University of Richmond - Spider", digits="#1f4090", head="#2450b8", box="#2f5cc0", face="#fcfdfe")
def _(k):
    n = "#20386c"
    legs = "M40 72C32 72 20 72 12 58M41 70C28 66 24 56 26 45M44 69C46 60 42 50 32 42M50 70C58 64 56 52 53 47M49 76C58 74 66 80 70 86M48 78C62 78 64 96 61 109M40 78C30 80 24 88 19 100M42 80C28 88 30 104 36 115"
    k.add(path(legs, "none", stroke=n, sw=2.8, cap="round"), ellipse(45, 80, 8.6, 11, n, rotate=-14), ellipse(43, 69.4, 5, 5.4, n), path("M39 65V61M43 64V60", "none", stroke=n, sw=1.8))
    k.over(text(146, 138, "RICHMOND", 14.4, "#26407c", "800", OPT, "end", style="italic", fit=80), text(151, 138, "SPIDERS", 14.4, "#26407c", "800", OPT, "start", style="italic", fit=66))


@college("University of South Carolina", digits="#1f3a80", head="#2f55b4", box="#3a62b8", face="#eceff2")
def _(k):
    gar = "#c8242c"
    cee = "M12 62L25 50H57L70 62V68H57V62H27V101H57V96H70V102L57 114H25L12 102Z"
    k.add(path(cee, INK, stroke=gar, sw=2.4, join="miter"), g(v.rooster(gar), 45, 81, .42))
    tag(k, "UNIVERSITY OF SOUTH CAROLINA", INK, 12.4, 162, ROMAN, y=138, weight="500")


@college("University of Tennessee", low=False, digits="#30346c", face=GREY, head="#3f66b8", box="#4a6fbc")
def _(k):
    o = "#ea6a24"
    k.add(rect(12, 50, 56, 57, o, stroke="#cfe6f4", sw=1.8), path("M18 57H62V72C58 65 52 66 48 69V90C48 95 51 98 55 99V102H25V99C29 98 32 95 32 90V69C28 66 22 65 18 72Z", "#f3f8fb"))
    band(k, o, 120, 24)
    k.over(rect(6, 119, 288, 1.2, "#cfe6f4"))
    tag(k, "THE UNIVERSITY OF TENNESSEE, KNOXVILLE", "#fbe6d8", 10.4, 158, ROMAN, y=137, weight="500")
    k.over(spots((60, 133.4), (240, 133.4)))


# ------------------------------------------------------------------ V to W

@college("Virginia Commonwealth - Ram", plain=True, low=False, sx=(84, 283), digits="#1f2a5c", face="#f3ac28", head=INK, box=INK)
def _(k):
    y = "#f2ac28"
    k.add(rect(6, 6, 67, 138, INK))
    ds = ("M22 63C28 58 32 62 33 66L36 78L42 66H49L39 90H32L26 68C22 66 17 72 18 78C19 82 23 82 24 79L25 83C22 89 13 86 13 77C13 70 17 65 22 63Z", "M58 70L56 76H49L46 88H54L52 95H42C38 94 38 90 39 88L43 75C44 71 46 70 49 70Z", "M57 76H63L58 93H62L67 76H73L67 97C66 100 64 101 61 101H54C51 101 51 98 52 95Z")
    let = lambda c, w: "".join(path(d, c, stroke=c, sw=w, join="round") for d in ds)
    k.add(g(let(y, 7.4) + let(INK, 4) + let(WHITE, .2), 1.5, 0, .9, sy=.96))
    k.over(lab(180, 135, "VIRGINIA COMMONWEALTH UNIVERSITY", 11, INK, 172, COND, "800"))


@college("Virginia Commonwealth - Seal", digits="#26356c", head="#2f62b8", box="#3a6cbc", face="#f0f3f3")
def _(k):
    o, d = "#f09a28", "#3a2c20"
    k.add(circle(40, 66, 13.4, d), circle(40, 66, 11, o), ins.arc_text("VIRGINIA COMMONWEALTH UNIVERSITY", 11.4, 0, 2.2, "#f7e6c8", cx=40, cy=66, span=300, family=SANS), path("M32 60H48L46 57H34ZM33 61.6H35.4V71H33ZM37 61.6H39V71H37ZM41 61.6H43V71H41ZM44.6 61.6H47V71H44.6ZM32 72H48V74H32Z", d), stretch(40, 106, "VCU", 27, o, 1.06, "'Helvetica Neue',Arial,sans-serif", "900"))
    tag(k, "VIRGINIA COMMONWEALTH UNIVERSITY", INK, 12, 170, COND, y=138, weight="600")


@college("Virginia Highlands Com College", digits="#2a3760", head="#3a62a8", box="#4a6eae", face="#f0f0f1", low=False)
def _(k):
    b, gr = "#6f94c8", "#5c7a5a"
    word = path("M12 69H28L33 82L36 74L34 69H45L33 95H24ZM36 95V89H39V75H36V69H51V75H48V79H56V75H53V69H68V75H65V89H68V95H53V89H56V85H48V89H51V95Z", "@@")
    k.add(clip(k, "M6 60H76V76C66 80 60 74 50 77C40 80 30 74 6 77Z", word.replace("@@", b)), clip(k, "M6 79C30 76 40 82 50 79C60 76 66 82 76 78V100H6Z", word.replace("@@", gr)))
    k.over(lab(150, 130, "Virginia Highlands", 13.6, "#6a8468", 118, GOUDY), lab(150, 139.6, "COMMUNITY COLLEGE", 8, "#6a8468", 118, SANS, "600"), spots((60, 133), (242, 133), fill="#fcfcfc"))


@college("Virginia Military Institute", dots=True, sx=(28, 226), digits="#24307c", face=ICE, head="#2f45b8", box="#3a52bc")
def _(k):
    r, y, d = "#c8242e", "#f2de2c", "#8a3a34"
    out = lambda dd, c, w=6.4: path(dd, "none", stroke=d, sw=w + 1.6, cap="butt", join="miter") + path(dd, "none", stroke=c, sw=w, cap="butt", join="miter")
    foot = lambda x, yy, c, w=13: rect(x - w / 2, yy, w, 5.4, c, stroke=d, sw=.8)
    k.add(out("M245 104L252 74L260 86L268 74L276 104", r), foot(243, 101, r), foot(277, 101, r), foot(260, 60.6, "#f6f8fa", 12), foot(260, 104, "#f6f8fa", 12), rect(257.4, 65.6, 5.2, 39, "#f6f8fa", stroke=d, sw=.8), out("M243 66L259 100M277 66L261 100", y, 5.4), foot(243, 63.6, y, 13), foot(277, 63.6, y, 13))
    tag(k, "VIRGINIA MILITARY INSTITUTE", "#a83a44", 13, 160, GOUDY, y=137.6, weight="600")


@college("Virginia State University - Seal", low=False, digits="#33365f", face=GREY, head="#2a2f7c", box="#34398a")
def _(k):
    b, o = "#4a5aa8", "#d8703c"
    band(k, "#ea6a24", 6, 33)
    band(k, "#ea6a24", 119, 25)
    k.add(circle(40, 79, 30, "#f3f4f6", stroke=b, sw=2.4), circle(40, 79, 19.6, b), circle(40, 79, 19.6, "none", stroke="#f3f4f6", sw=1), ins.arc_text("VIRGINIA STATE UNIVERSITY", 22.2, 0, 5.2, o, cx=40, cy=79, span=246), ins.arc_text("SINCE 1882", 22.2, 180, 4.6, b, cx=40, cy=79, span=62, inside=True),
          "".join(ellipse(40 + 16 * math.cos(math.radians(a)), 79 + 16 * math.sin(math.radians(a)), 1.2, 2.8, "#cfd6ee", rotate=a) for a in range(-40, 221, 16)), circle(40, 79, 11.6, "#eef1f8"), path("M33 78C36 72 38 76 40 72C42 76 44 72 47 78C46 82 42 82 40 84C38 82 34 82 33 78ZM36 86H44L46 90H34Z", b))
    tag(k, "VIRGINIA STATE UNIVERSITY", "#2a2c5c", 13, 162, OPT, y=137, weight="800")
    k.over(spots((60, 132), (242, 132)))


@college("Virginia State University - Trojan", low=False, digits="#2c2a5c", face="#ea6424", head="#24307c", box="#2f3a8c")
def _(k):
    b, n, sk = "#3a4cb0", "#1c1c34", "#9a6038"
    k.add(path("M30 104C24 92 14 82 16 66C18 50 38 42 60 51L52 60C60 62 62 68 62 73H46L38 84V98Z", b, stroke=n, sw=2), path("M28 78C24 64 36 54 52 60", "none", stroke=n, sw=1.6), path("M21 60C28 50 42 46 56 51", "none", stroke="#6f80d8", sw=1.4), path("M40 74H58L61 83L58 85C59 89 58 92 55 93L48 94L50 103H34C40 98 38 90 38 84Z", sk, stroke=n, sw=1.4), path("M38 74L40 86L44 96L38 99L32 90L31 76Z", b, stroke=n, sw=1.2), circle(37, 74, 2, "#f2c8a0"), path("M51 78L57 77M54 89H58", "none", stroke=n, sw=1.3),
          path("M12 107H74L71 117H15Z", n, stroke="#dfe3f2", sw=1), stretch(43, 116, "TROJANS", 11, "#f08a4c", 1.12, "'Avenir Next Condensed',Impact,sans-serif", "900", skew=6))
    band(k, "#2f3f9c", 121, 23)
    tag(k, "VIRGINIA STATE UNIVERSITY", "#f4a070", 13, 162, OPT, y=137.4, weight="800")
    k.over(spots((60, 132.6), (242, 132.6)))


@college("Virginia Tech - Hokie Bird", digits="#2a3460", sx=(83, 283), head="#2f62b8", box="#3a6cbc", face="#e9ebee")
def _(k):
    m, d, o = "#94323c", "#3a2026", "#ee8a3c"
    k.add("".join(path(f"M54 88C{x1} {y1} {x2} {y2} {x3} {y3}C{x3 + 1} {y3 + 8} 60 96 54 88Z", "#f4f4f5", stroke=d, sw=1) for x1, y1, x2, y2, x3, y3 in ((46, 66, 52, 58, 58, 58), (56, 66, 62, 58, 67, 63), (62, 74, 70, 68, 73, 75), (64, 86, 74, 82, 73, 90), (62, 96, 70, 98, 66, 102), (52, 100, 56, 106, 55, 106))),
          path("M22 60C14 62 6 70 10 78C16 82 22 80 24 82C24 88 28 90 32 92L36 107H45L47 98C58 98 66 86 65 72C58 66 52 70 47 76C46 66 42 60 38 58Z", m, stroke=d, sw=1.4), path("M24 82C32 84 38 80 40 74M48 78C54 82 56 88 52 94", "none", stroke=d, sw=1.2), path("M30 86H40", "none", stroke=o, sw=1.6),
          path("M23 58C18 46 26 42 31 42C38 42 42 48 38 60C34 63 27 63 23 58Z", m, stroke=d, sw=1.4), path("M24 53C28 51 34 51 38 53L34 60L30 57L26 59Z", o, stroke=d, sw=1), path("M25 48L30 50M37 48L32 50", "none", stroke=WHITE, sw=2), circle(28, 49.4, .9, d), circle(34, 49.4, .9, d),
          path("M35 107L34 114L22 116L20 121H44L46 107M40 107V120", o, stroke=d, sw=1))
    tag(k, "GO HOKIES", "#4a66ae", 20, 146, GOUDY, y=139)


@college("Virginia Tech - Mountains", low=False, sx=(48, 250), digits="#1f3f7c", face="#f4f4f5", head="#26407c", box="#30498a")
def _(k):
    m = "#8a1c40"
    tree = lambda x, h: path(f"M{x} {146 - h}L{x + h * .16:.1f} {146 - h * .72:.1f}H{x + h * .08:.1f}L{x + h * .25:.1f} {146 - h * .46:.1f}H{x + h * .12:.1f}L{x + h * .34:.1f} {146 - h * .2:.1f}V146H{x - h * .34:.1f}V{146 - h * .2:.1f}L{x - h * .12:.1f} {146 - h * .46:.1f}H{x - h * .25:.1f}L{x - h * .08:.1f} {146 - h * .72:.1f}H{x - h * .16:.1f}Z", m)
    k.add(path("M4 61C30 64 50 60 66 52C90 44 110 62 140 60C180 56 210 40 240 46C264 50 280 58 296 54V146H4Z", "#d3a4b3"), path("M4 87C30 90 40 96 60 90C90 84 110 100 150 98C190 92 220 82 296 92V146H4Z", "#b35a78"),
          "".join(tree(x, h) for x, h in zip(range(6, 298, 9), (30, 40, 26, 34, 22, 42, 30, 24, 38, 28, 22, 24, 20, 22, 20, 20, 22, 20, 22, 24, 34, 26, 38, 24, 30, 36, 22, 40, 28, 34, 24, 38, 28))), rect(4, 135, 292, 11, m))
    vt = "M0 0H9L13.6 15L20 0H45L42 6.6H34L26 27H17L25 6.6H22L13 27H9.6Z"
    k.over(g(path(vt, WHITE), 108, 119, .7, sy=.62), rect(142.4, 118, .8, 18, "#e8c6d0"), lab(168, 126.6, "VIRGINIA", 9.6, "#f08a3c", 44, FUT, "800"), text(146, 136, "TECH.", 9.6, "#f08a3c", "800", FUT, "start", fit=30), spots((60, 134), (240, 134)))


@college("Virginia Tech - School Seal", mid=(16, 284, 112, 187), dots=True, digits=INK, head="#2f3fd0", box="#3b46c8", face="#fdfdf8")
def _(k):
    r, w = "#a81c1c", "#fbeeea"
    k.add(circle(149.5, 78, 27, r), circle(149.5, 78, 26, "none", stroke="#d89a94", sw=.7), ins.arc_text("VIRGINIA POLYTECHNIC INSTITUTE", 21, 0, 4.6, "#f0cac4", cx=149.5, cy=78, span=236), ins.arc_text("1872", 21, 180, 4.6, "#f0cac4", cx=149.5, cy=78, span=36, inside=True), circle(149.5, 78, 18.4, "none", stroke="#d89a94", sw=.7),
          path("M137 70H162V82C162 90 156 92 149.5 96C143 92 137 90 137 82Z", w), path("M137 70H149.5V81H137Z", r, stroke=w, sw=1.4), path("M149.5 70V95M137 81H162", "none", stroke=r, sw=1.4), circle(143, 87, 2.8, r), star(156, 87.6, 3.4, r), path("M152 75H160M156 72V79", "none", stroke=r, sw=1.6), path("M140 75L147 77", "none", stroke=w, sw=1.6), path("M149.5 60V68M146 63.6H153M144 69C146 65 153 65 155 69", "none", stroke=w, sw=1.6))
    tag(k, "TECH", "#2a36d0", 19, 62, ROMAN, y=138.6)


@college('Virginia Tech "VT"', digits="#1f3a70", head="#16171c", box="#22242a", face="#f8fafd")
def _(k):
    m = "#a8243c"
    k.add(g(path("M0 0H9L13.6 15L20 0H45L42 6.6H34L26 27H17L25 6.6H22L13 27H9.6Z", m), 12, 70, 1.28, sy=1.26))
    tag(k, "GO HOKIES", "#a8344a", 20, 146, GOUDY, y=139)


@college("Virginia Union University", dots=True, digits=INK, head="#2f3fd0", box="#3b46c8", face="#fdfdf8")
def _(k):
    r, d = "#c86a58", "#1c1614"
    for dx, c in ((1.6, r), (0, d)):
        k.add(g(path("M12 74H24V77H21V92C21 98 30 98 31 92V84H34V94C33 104 17 104 17 93V77H12Z", c) + path("M46 72H56V75H53V93C53 99 62 99 62 91V75H59V72H71V75H67V92C67 105 48 105 48 93V75H46Z", c) + path("M20 58H36V61H32L42 90L58 61H53L55 57H68L66 60L41 109H38L24 61H20Z", c), dx, 0))
    k.add(path("M20 66C16 60 22 54 30 56C36 52 46 54 48 60C44 62 46 66 42 68C40 74 34 72 32 76C26 76 26 70 20 66Z", "#4a564a", stroke="#1f2a20", sw=1.1), path("M24 62L30 64M36 60L42 61M30 69L38 68", "none", stroke="#c9d4c4", sw=1.4), circle(33, 62, 1.2, "#f2e6a0"), path("M28 72L30 76L32 72Z", "#f6f6f2"))
    tag(k, "VIRGINIA UNION UNIVERSITY", "#3a1c1a", 13, 152, ROMAN, y=137.4, weight="600")


@college("Virginia Western Community College", digits="#2a3a70", head="#2f62b4", box="#3a6cbc", face="#e9ebee")
def _(k):
    b = "#3a62a4"
    k.add(scallop(41, 77, 27, b), circle(41, 77, 27, "#f2f4f7", stroke=b, sw=1.4), circle(41, 77, 24.6, "none", stroke=b, sw=.7), circle(41, 77, 18.4, "#f7f9fb", stroke=b, sw=1), ins.arc_text("VIRGINIA WESTERN", 20, 0, 4.4, b, cx=41, cy=77, span=160), ins.arc_text("COMMUNITY COLLEGE", 20, 180, 4.4, b, cx=41, cy=77, span=160, inside=True),
          path("M28 67C34 69 48 69 54 67C55 80 51 88 41 93C31 88 27 80 28 67Z", "#f7f9fb", stroke=b, sw=1.6), path("M31 71H38V78H31ZM44 71H51V78H44Z", b), path("M41 69V80M31 80L51 80", "none", stroke=b, sw=1), path("M36 84C39 82 43 82 46 84L41 89Z", b), circle(34.5, 74.5, 1.6, "#f7f9fb"), path("M45.4 74.5H49.6", "none", stroke="#f7f9fb", sw=1.4))
    tag(k, "WESTERN", "#3a6cb4", 20, 128, ROMAN, y=139)


@college("Washington & Lee University", mid=(18, 282, 113, 186), dots=True, digits="#24307c", face=ICE, head="#2f45b8", box="#3a52bc", low=False)
def _(k):
    d, w = "#2a2c3c", "#eaf6f8"
    k.add(path("M142 66C140 60 146 57 145 53L141 52L146 48L150 50L157 47C156 52 158 56 156 60L158 66Z", d), path("M140 66H160M142 69H158", "none", stroke=d, sw=1.6), path("M132 72C138 74 146 71 149.5 71C153 71 161 74 167 72L164 76V90C164 100 156 103 149.5 107C143 103 135 100 135 90V76Z", w, stroke=d, sw=1.4),
          path("M135 74H149.5V88H135Z", d), rect(138, 77, 8.6, 8, "#a8b2bc"), path("M151 77H163M151 82H163M151 87H163", "none", stroke=d, sw=2.6), path("M136 91L148 101M136 96L146 104M140 89L149 96M148 89L137 98M149 94L141 102", "none", stroke=d, sw=1), path("M151 90H163V96C161 100 156 102 151 104Z", d), star(156.6, 95.4, 3.4, w),
          path("M128 96C134 100 134 108 149.5 111C165 108 165 100 171 96L170 105C164 107 162 114 149.5 116C137 114 135 107 129 105Z", w, stroke=d, sw=1.1), path("M137 108C144 113 155 113 162 108", "none", stroke="#7a8490", sw=1.2))
    k.over(text(142, 130, "WASHINGTON", 12.6, "#4a5a90", "500", ROMAN, "end", fit=70), lab(150, 130, "AND", 6, "#4a5a90", 13, ROMAN, "500"), text(158, 130, "LEE", 12.6, "#4a5a90", "500", ROMAN, "start", fit=26), rect(100, 131.8, 100, .7, "#4a5a90"), lab(150, 139, "UNIVERSITY", 7, "#4a5a90", 46, ROMAN, "500", ls=.6), spots((60, 134), (240, 134), fill="#5b6a74"))


@college("West Virginia University", digits="#1f3a80", head="#2a5cb8", box="#3a68bc", face="#f0f3f7", low=False)
def _(k):
    b = "#2448c0"
    k.add(path("M9 48H25L36 64L43 50L50 64L61 48H76V59H67L51 84L43 71L35 84L17 59H9Z", b), path("M43 77L51 92L62 77H76V88H68L51 113L36 87Z", b))
    k.over(rect(62, 121.6, 176, 20.6, "#f2d43c"), lab(150, 137, "West Virginia University", 14.4, "#2a448c", 160, OPT, "700"), spots((68, 133), (232, 133), r=2.4))


@college("William & Mary", digits="#1f3f70", head="#2a62a8", box="#3a6cae", face="#f2f3f4")
def _(k):
    gr = "#1f5a40"
    half = path("M42 72C36 84 32 92 31 98L42 78M42 74C34 60 26 56 18 57C8 60 12 72 20 70C30 68 32 82 34 100L42 82M34 100C24 104 14 104 14 96C15 88 24 90 28 96C34 104 38 106 42 108M42 66C36 60 30 62 26 60M28 62C24 66 20 76 26 80M30 112C36 104 48 112 42 116", "none", stroke=gr, sw=1.8, cap="round")
    k.add(half, f'<g transform="translate(84 0) scale(-1 1)">{half}</g>', path("M36 72L30 98M48 72L54 98M42 80V106M38 80L42 106L46 80", "none", stroke=gr, sw=2.4), path("M35 60H49L52 50C49 47 46 49 45 52L42 48L39 52C38 49 35 47 32 50Z", "none", stroke=gr, sw=1.8), path("M42 44V48M40 45.6H44M36 57H48", "none", stroke=gr, sw=1.5))
    caps(k, "WILLIAM & MARY", 150, 138, 166, 19, "#2a6a4c", ROMAN, "400")


@college("William & Mary - Athletic (redesign)", plain=True, low=False, sx=(76, 283), digits="#17365c", face="#f5b41c", head="#0f5a40", box="#0f5a40")
def _(k):
    gr, y = "#0f5a40", "#f5b41c"
    k.add(rect(6, 6, 60, 118, gr), rect(4, 124, 292, 22, "#fafaf8"), v.word("W", 13, 65, 24, 17, y, s=5.4, ew=0), v.word("M", 39, 92, 24, 17, y, s=5.4, ew=0), lab(38.4, 97, "&", 28, y, None, GOUDY, "700", style="italic"))
    tag(k, "WILLIAM & MARY", gr, 12.4, 122, GOUDY, y=138.4, weight="800")


@college("Wytheville Community College", low=False, digits="#1f3a80", head="#2a5cb0", box="#3a68b4", face="#f8f8f9")
def _(k):
    m = "#a01c48"
    k.add(path("M15 88L41 63L56 78L46 88Z", m), path("M9 86L18 74L25 79L14 88H9Z", m), path("M48 88L59 76L70 88Z", m))
    band(k, "#9c1c46", 119, 25)
    tag(k, "WYTHEVILLE COMMUNITY COLLEGE", WHITE, 11, 164, FUT, y=136.4, weight="600")
    k.over(spots((60, 132), (242, 132)))
