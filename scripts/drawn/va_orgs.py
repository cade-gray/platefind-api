"""Virginia's special interest plates, Alpha Kappa Alpha to Move Over, in the
DMV's order; va_causes.py holds the rest. Drawn against the DMV plate search
pages. Marks are lettering in the owner's colours or a generic shape, and the
person on the Move Over plate is an anonymous firefighter."""

import math

import greek
import insignia as ins
from emblems import ellipse
from kit import SANS, circle, g, line, path, poly, rect, star, text
from va import GOUDY, GREY, INK, MYRIAD, RED, ROMAN, WHITE, band, caps, clip, lab, plate, tag, virginia
from va_campus import COND, spots, stretch
from va_college import FUT, OPT, SLABF

TREES = "#1f5a46"


def flip(body, x):
    """The drawing mirrored left to right about x."""
    return f'<g transform="translate({2 * x} 0) scale(-1 1)">{body}</g>'


def dashed(body, dash):
    return body.replace("<path ", f'<path stroke-dasharray="{dash}" ', 1)


def firs(x0, x1, base, lo, hi, c, step=6, seed=3):
    """A ragged row of firs along a base line."""
    out, x, i = "", x0, seed
    while x < x1:
        h = lo + (hi - lo) * ((i * 37) % 11) / 10
        w = h * .34
        out += path(f"M{x:.1f} {base - h:.1f}L{x + w * .5:.1f} {base - h * .62:.1f}H{x + w * .25:.1f}L{x + w * .8:.1f} {base - h * .3:.1f}H{x + w * .4:.1f}L{x + w:.1f} {base:.1f}H{x - w:.1f}L{x - w * .4:.1f} {base - h * .3:.1f}H{x - w * .8:.1f}L{x - w * .25:.1f} {base - h * .62:.1f}H{x - w * .5:.1f}Z", c)
        x += step * (.7 + ((i * 53) % 7) / 10)
        i += 1
    return out


# ------------------------------------------------------------------ A

@plate("Alpha Kappa Alpha Sorority", digits="#1f4a86", head="#2436c0", box="#2f45c4", face="#fdfefe")
def _(k):
    t = "#1f8a72"
    leaf = lambda x, y, s, r: g(path("M0 0L-3 -5L-9 -4L-6 -9L-9 -14L-3 -13L0 -19L3 -13L9 -14L6 -9L9 -4L3 -5Z", t), x, y, s, rotate=r)
    k.add(g(greek.ivy(), 44, 74, .56), lab(21, 53, "19", 12, t, 13, ROMAN, "400"), lab(68, 53, "08", 12, t, 13, ROMAN, "400"),
          path("M10 114C22 106 30 116 40 110C48 106 56 110 66 108", "none", stroke=t, sw=1.4), leaf(18, 113, .7, -30), leaf(32, 117, .7, 170), leaf(46, 111, .75, 20), leaf(56, 117, .7, 160), leaf(66, 112, .8, 40))
    tag(k, "Alpha Kappa Alpha Sorority, Inc.", "#2a7a80", 14, 172, ROMAN, y=138, weight="500")


@plate("Alpha Phi Alpha", digits="#2f3a6c", sx=(80, 283), face=lambda k: k.lin([(0, "#cdb88e"), (.6, "#c9ab70"), (1, "#c4a263")]), head="#3a4684", box=INK)
def _(k):
    k.add(path("M92 116L120 100L132 82L150 72L158 52L176 44L190 30L204 38L214 56L232 64L246 84L252 116Z", "#d8c49a", opacity=.55), g(greek.alpha_crest(k), 41, 84, .86))
    tag(k, "ALPHA PHI ALPHA FRATERNITY, INC.", "#1f1a14", 11.4, 156, ROMAN, y=138, weight="600")


@plate("Alzheimer's Association", digits="#4a4c7a", sx=(80, 262), face="#dedfe6", head="#4a78b8", box="#4a7ab4", low=False)
def _(k):
    def bloom(x, y, s, r=0):
        pet = "".join(g(ellipse(0, -6.4, 4.8, 5.4, "#a9b0dc", stroke="#7f88c4", sw=.6) + path("M0 -3V-7", "none", stroke="#5f6ab4", sw=.7), rotate=r + a) for a in range(0, 360, 72))
        return g(pet + star(0, 0, 4.4, "#f4eec0", inner=.5) + circle(0, 0, 1.7, "#4a5a3a"), x, y, s)
    gr = "#3f8a6a"
    k.add(path("M38 78C38 64 46 58 58 46", "none", stroke=gr, sw=1.8), "".join(circle(x, y, 2.6, "#cfe4dc", stroke=gr, sw=1) for x, y in ((46, 58), (50, 52), (55, 55), (56, 47), (61, 50), (62, 44), (51, 61))), bloom(33, 62, .8), bloom(20, 78, 1, 20), bloom(27, 112, .86, 10), bloom(43, 91, 1.12, 36), bloom(47, 112, 1.1, 5))
    band(k, "#5a2f74", 121.6, 23)
    loop = path("M-3 6C-10 2 -9 -6 -4 -6C0 -6 2 -2 -1 2M3 -6C10 -2 9 6 4 6C0 6 -2 2 1 -2", "none", stroke=WHITE, sw=1.8)
    k.over(text(30, 135, "forget me not", 6, "#e4d8ee", "400", "'Snell Roundhand',cursive", style="italic", fit=40), lab(104, 136.6, "alzheimer's", 11.4, WHITE, 60, MYRIAD, "700"), g(loop, 147, 133, 1), lab(187, 136.6, "association", 11.4, WHITE, 62, MYRIAD, "700"), lab(262, 136.6, "#ENDALZ", 10.4, WHITE, 46, MYRIAD, "700"), spots((60, 133), (232, 133)))


@plate("American Federation of Labor and Congress of Industrial Organizations (AFL-CIO)", dots=True, digits=INK, sx=(80, 280), head="#2f3fd0", box="#3b46c8", face="#fdfdf8")
def _(k):
    n, r = "#2f3468", "#c8242c"
    k.add(stretch(42, 45.6, "UNION", 11, r, 1.36, SANS, "800"), stretch(42, 118, "LABOR", 11, r, 1.36, SANS, "800"), circle(42, 77, 28, WHITE, stroke=n, sw=1.4), circle(42, 77, 19.4, "none", stroke=n, sw=1.1),
          ins.arc_text("VIRGINIA STATE", 21.6, 0, 7, n, cx=42, cy=77, span=160, family=SANS), ins.arc_text("AFL-CIO", 21.6, 180, 7, n, cx=42, cy=77, span=84, inside=True, family=SANS),
          path("M24 74C30 68 36 70 40 73L46 70C52 68 56 72 60 74L59 82C54 80 50 82 46 85C40 88 34 84 25 82Z", WHITE, stroke=n, sw=1.3), path("M40 73C43 76 47 77 51 78M46 85L42 81M50 83L46 79", "none", stroke=n, sw=1.1), path("M44 68C46 60 54 60 56 67C52 69 48 69 44 68ZM50 88C54 85 59 84 60 84C59 88 56 90 52 90Z", n), path("M27 70L35 69M26 85L34 88", "none", stroke=n, sw=1))
    k.over(stretch(150, 138.4, "AFL-CIO", 19, "#24264c", 1.5, ROMAN, "600"))


@plate("Appalachian Trail", sx=(17, 222), digits="#1f2a80", face=lambda k: k.lin([(0, "#dbe8f0"), (.5, "#d3e5f0"), (1, "#bcdcf0")]), head="#26339a", box="#26368c")
def _(k):
    m, lime, n = "#5a1a20", "#8fbe2c", "#24309c"
    k.add(path("M4 78C40 70 60 62 96 66C140 72 180 58 220 68C250 74 270 72 296 74V146H4Z", "#b3d6ec"), path("M4 104C60 92 120 104 170 98C220 92 260 100 296 98V146H4Z", "#a5cfea", opacity=.7),
          path("M230 73L244 66L296 60V146H292C286 128 288 116 280 98L270 88L252 84L240 79Z", m), path("M250 65L296 62M262 69L296 67M276 75L296 73", "none", stroke="#a8747a", sw=1),
          path("M243 66V58L242 52L240 48L241 42L244 40L244 36L248 34L252 36L252 40L254 44L253 52L250 54L250 66H247L246 57L245.6 66Z", m))
    k.add(circle(258, 102, 25, "#f4f8fa"), path("M243 118A22 22 0 1 1 273 118", "none", stroke=lime, sw=3.2), path("M241 97C244 86 254 82 262 84C269 86 274 92 275 98C270 94 264 92 258 94C252 95 246 95 241 97Z", n), "".join(line(262, 92, 262 + 19 * math.cos(math.radians(a)), 92 + 19 * math.sin(math.radians(a)), "#f4f8fa", 1.2) for a in (190, 208, 226, 244, 262, 280, 298, 316)), circle(262, 92, 2.4, "#f4f8fa"),
          path("M258 97L274 118H261V127H255V118H242ZM258 104L252 113H264Z", n).replace("<path ", '<path fill-rule="evenodd" '))
    tag(k, "appalachiantrail.org", "#26399a", 15.4, 138, SLABF, y=130, weight="500")


@plate("Aviation Enthusiasts", dots=True, digits="#1f2560", sx=(82, 283), face=lambda k: k.lin([(0, "#e6e4ee"), (.3, "#b9c8ec"), (.75, "#a5bcec"), (1, "#dfe4f2")]), head="#2436c0", box="#3a4cc4")
def _(k):
    n, b, r = "#1f1c2a", "#2a3fd0", "#c8323c"
    puff = "".join(circle(x, y, q, "#f5f4f7", stroke="#8fa2dc", sw=1) for x, y, q in ((12, 126, 8), (28, 122, 7), (46, 126, 8), (64, 121, 8), (84, 125, 7), (228, 123, 7), (246, 120, 8), (264, 124, 8), (284, 121, 9)))
    k.add(puff, path("M4 126C40 118 80 126 120 122C180 118 240 126 296 122V146H4Z", "#f5f4f7"),
          path("M24 46C18 48 18 58 25 60H61C68 58 68 48 62 46C56 42 50 46 43 46C36 46 30 42 24 46Z", "#fbfaf7", stroke=n, sw=1.6), path("M15 41C24 39 62 39 71 41C68 44 60 43 54 44L32 44C26 43 18 44 15 41Z", r, stroke=n, sw=1.2), circle(43, 45, 5.6, r, stroke=n, sw=1.2), circle(43, 45, 2, "#f2c4c8"), path("M43 36V41M37 50L34 53M49 50L52 53", "none", stroke=n, sw=1.4), lab(43, 57.4, "VIRGINIA", 7.4, n, 34, ROMAN, "800"),
          path("M20 62H40L44 78L48 62H67V66H62L47 104H41L26 66H20Z", b, stroke=n, sw=1.4), path("M38 68H48L62 100H68V104H48V100H52L50 94H36L34 100H39V104H19V100H25ZM43 78L38 89H48Z", "#fbfaf7", stroke=n, sw=1.4).replace("<path ", '<path fill-rule="evenodd" '), lab(43, 112, "AVIATION", 7.8, n, 42, ROMAN, "800"))
    k.over(text(150, 138.6, "SEE IT FROM THE SKY", 15.4, "#2436c8", "800", ROMAN, style="italic", fit=158))


@plate("Bicycle Enthusiasts", sx=(18, 220), digits="#17207c", head="#2230c0", box="#2f3fc8", face="#fdfdfe")
def _(k):
    d = "#26201a"
    k.add(path("M256 48L285 77L256 106L227 77Z", "#f2e81c", stroke="#f2e81c", sw=6, join="round"), path("M256 49L284 77L256 105L228 77Z", "none", stroke=d, sw=1.8, join="round"), circle(245, 80, 7.8, "none", stroke=d, sw=1.7), circle(268, 80, 7.8, "none", stroke=d, sw=1.7),
          path("M245 80L251 68H264L258 80.6H254L245 80M251 68L258 81M264 68L268 80M262 63H267M264 68L262.4 62.6M250 68L249 64M246 64H252", "none", stroke=d, sw=1.7, join="round"))
    tag(k, "Share the Road", "#23252c", 15.6, 118, SANS, y=136)


@plate("Blue Ridge Parkway Foundation", plain=True, sx=(82, 283), digits="#1f3a66", face="#f8c81c", head="#1f6a5c", box="#1f5a6c", low=False)
def _(k):
    y, b = "#f8c81c", "#4f8fce"
    k.add(circle(56, 72, 14, "#e2582a"), path("M4 88C20 84 34 80 46 84C60 88 76 78 92 76C104 74 112 66 124 70C140 78 160 80 178 74C196 68 206 72 222 78C244 84 270 72 296 78V146H4Z", b, stroke=y, sw=1.4),
          path("M4 94L12 96L18 92L24 90L28 82L32 76L36 82L38 88L46 90L50 98L58 94L62 104L70 108L74 102L78 110L92 116L112 122C160 136 210 134 296 122V146H4Z", TREES), firs(6, 74, 112, 8, 20, TREES, 7), firs(190, 296, 134, 3, 8, TREES, 4),
          path("M64 112C78 118 66 124 54 128C40 132 40 140 72 146H100C70 142 58 138 60 134C62 130 82 126 78 118C76 114 70 112 64 112Z", y), path("M66 114C76 119 64 125 54 129C44 133 50 141 84 146", "none", stroke=TREES, sw=1.3),
          path("M150 138C180 132 240 134 262 146H200C190 140 170 138 150 140ZM176 133C216 134 250 138 270 146H262C240 138 210 136 176 136Z", y),
          path("M106 116L114 114L118 140L112 142Z", b, stroke=y, sw=1.4), path("M110 119L112 128", "none", stroke=TREES, sw=1.4))
    k.over(lab(214, 125.6, "BLUE RIDGE PARKWAY FOUNDATION", 8.6, "#f4f7f4", 138, COND, "700"), spots((58, 134), (250, 134)))


# ------------------------------------------------------------------ B to C

@plate("Boat US", digits="#1f2f7c", sx=(80, 283), low=False, face=lambda k: k.lin([(0, "#eef4f9"), (.4, "#dcecf6"), (.62, "#a4d4ec"), (1, "#3fa4d4")]), head="#2a45a8", box="#2f4aac")
def _(k):
    r, b = "#d8243c", "#2436b0"
    wash = lambda y, o: path(f"M4 {y}C30 {y - 8} 50 {y + 6} 80 {y}C110 {y - 7} 140 {y + 6} 170 {y}C200 {y - 7} 230 {y + 6} 296 {y - 2}V146H4Z", "#ffffff", opacity=o)
    k.add(wash(86, .25), wash(100, .22), wash(112, .16),
          circle(43, 53, 2.6, r), rect(37, 57, 12, 3.4, r), path("M38 60L32 82H36L41 62ZM48 60L54 82H50L45 62ZM37 66L49 74M49 66L36 76M35 74H51", r, stroke=r, sw=1.8), path("M26 82H59L57 90H27Z", r), "".join(path(f"M20 {y}C25 {y - 5} 30 {y + 4} 36 {y}C42 {y - 5} 47 {y + 4} 53 {y}C57 {y - 3} 60 {y - 1} 62 {y}", "none", stroke=b, sw=2.4) for y in (94.4, 100)), lab(41, 113, "BoatUS", 11.4, b, 46, SANS, "900", style="italic"))
    k.over(lab(150, 136.6, "Boat Owners Association of The United States", 9.4, "#fbfdff", 152, COND, "700"), spots((60, 133), (240, 133)))


@plate("Bowler", dots=True, digits=INK, sx=(80, 280), head="#2f3fd0", box="#3b46c8", face="#fdfdf8")
def _(k):
    burst = " ".join(f"{'M' if i == 0 else 'L'}{58 + (17 if i % 2 else 11) * math.cos(i * math.pi / 10):.1f} {78 + (17 if i % 2 else 11) * math.sin(i * math.pi / 10):.1f}" for i in range(20)) + "Z"
    k.add(path(burst, INK), path("M16 88L30 84M72 84L76 88", "none", stroke=INK, sw=2), path("M35 46C40 46 43 50 42 56C41 62 39 64 41 70C44 78 46 82 45 92L42 112H28L25 92C24 82 26 78 29 70C31 64 29 62 28 56C27 50 30 46 35 46Z", "#fdfdfb", stroke=INK, sw=1.3), path("M30.6 62H39.6M30.8 65.6H39.4", "none", stroke="#d8424a", sw=1.6),
          circle(54, 97, 15.4, "#b01c24", stroke=INK, sw=1), path("M43 90C46 84 53 82 58 84", "none", stroke="#e0686a", sw=2, cap="round"), circle(50, 92, 1.7, "#fdeeee"), circle(47, 98, 1.7, "#fdeeee"), circle(54, 96, 1.7, "#fdeeee"))
    tag(k, "BOWLER", "#24264c", 18, 92, ROMAN, y=138.4, weight="600")


@plate("Butterfly Heritage", dots=True, digits=INK, sx=(18, 226), head="#2f3fd0", box="#3b46c8", face="#fdfdf8", low=False)
def _(k):
    y, d = "#ecd62c", "#17140f"
    k.add(path("M243 56C238 64 236 80 238 90L234 84M238 92C240 102 246 108 254 108C258 104 256 92 252 84C248 72 246 62 243 56Z", y, stroke=d, sw=2.4), path("M252 84C254 72 262 56 270 54C276 58 276 78 272 88C282 92 286 104 281 112L288 116L279 114L281 119L275 114C266 116 258 104 252 84Z", y, stroke=d, sw=2.4),
          path("M270 55C276 60 275 78 271 88L267 87C270 76 270 64 268 57ZM272 88C283 94 285 106 280 112C274 116 266 110 262 102C268 100 272 96 272 88Z", d), "".join(circle(*c, y) for c in ((276, 95, 1.6), (279, 102, 1.6), (277, 108, 1.5), (270, 107, 1.6), (272.4, 63, 1), (272.8, 70, 1), (272, 77, 1))),
          path("M243 62L240 70M247 70L239 78M249 77L240 86M251 85L243 95M254 92L248 103M265 60L259 70M268 66L255 80M268 76L256 88M266 87L258 95", "none", stroke=d, sw=2.2), circle(252.6, 86, 1.6, RED), circle(268, 84.6, 1.4, RED))
    k.over(lab(150, 127, "TIGER SWALLOWTAIL-", 10, "#3a3d5c", 112, ROMAN, "500"), lab(150, 137.6, "STATE INSECT", 10, "#3a3d5c", 72, ROMAN, "500"), spots((60, 134), (240, 134), fill="#16171c", r=2.9))


@plate("Choose Life", head=None, box="#2f3a6c", digits="#1f2a5c", sx=(78, 280), low=False, face="#ddd61a")
def _(k):
    n, m = "#2a2f7c", "#b8203c"
    k.add(circle(26, 71, 12, "#e6df2a", stroke=n, sw=1.2), "".join(circle(26 + 12.6 * math.cos(math.radians(a)), 70 + 13 * math.sin(math.radians(a)), 3.2, "none", stroke=n, sw=1.7) for a in range(172, 372, 18)), circle(22, 70, 1.4, n), circle(31, 68.6, 1.4, n), path("M21 76C24 80 29 80 32 75", "none", stroke=n, sw=1.3),
          path("M39 94C35 82 38 64 50 64C64 64 68 82 63 94L59 95C62 84 58 74 50 74C43 75 40 84 43 95Z", n), circle(50.6, 83, 11, "#e6df2a", stroke=n, sw=1.2), path("M40 80C44 74 48 72 52 69C54 74 58 76 61 79C62 72 56 66 50 66C44 66 40 73 40 80Z", n), circle(46.4, 81, 1.3, n), circle(55, 80.6, 1.3, n), path("M45 87C48 91 53 91 56 86", "none", stroke=n, sw=1.3), path("M48 68L40 62L42 72ZM48 68L57 60L58 70Z", m), circle(48.6, 67, 2, m))
    k.over(path("M95 14C88 10 80 18 83 24C85 28 92 28 96 24M101 10V28M101 21C104 17 108 18 108 28M117 20C112 18 111 27 116 28C121 28 121 20 116 20M128 20C123 18 122 27 127 28C132 28 132 20 127 20M144 18C138 17 137 21 141 23C145 25 142 29 136 27M149 24H157C158 18 150 17 149 23C149 28 155 29 158 26M174 9V28M180 19V28M180 14V15M192 11C187 9 186 13 186 29M182 20H191M197 24H205C206 18 198 17 197 23C197 28 203 29 206 26", "none", stroke=m, sw=2.5, cap="round", join="round").replace("<path ", '<path transform="translate(-24 -3.4) scale(1.17 1.24)" '),
           virginia(m, 150, 119, 21, 140), spots((60, 134), (240, 134)))


@plate("Class J No. 611 Steam Locomotive", dots=False, digits="#26305c", sx=(80, 283), face=lambda k: k.lin([(0, "#c4dbe4"), (.45, "#cfe2e8"), (.62, "#a9d6d4"), (1, "#8fccc6")]), head="#a02a4a", box="#a83a58", low=False)
def _(k):
    d, w, m = "#17181d", "#e6ecef", "#8a2440"
    k.add(path("M4 60C40 44 70 62 110 54C150 44 200 62 296 46V90H4Z", "#dfecf0", opacity=.7), path("M4 74C60 58 100 78 160 66C210 58 250 72 296 64V92H4Z", "#b7d3da", opacity=.7), path("M4 92C80 88 180 96 296 90V122H4Z", "#9ad2cb"),
          path("M66 82L104 92V97L66 104Z", m), path("M66 92L104 95", "none", stroke="#e0b84a", sw=1.2),
          path("M26 54C28 40 56 38 60 54L62 74C70 78 70 94 70 104L72 116H14L18 104C18 94 18 78 25 74Z", d), path("M29 50C34 42 52 42 57 50", "none", stroke="#8f979d", sw=1.4), circle(43.4, 57, 4, "#f0c84a", stroke=w, sw=1.2), circle(33, 55, 1.6, w), circle(53.6, 55, 1.6, w), path("M26 64H60L58 72H28Z", "#2c2f36", stroke=w, sw=1), path("M27 76L43.4 92L60 76", "none", stroke=w, sw=2), path("M22 78V102M65 78V102M25 80V100M62 80V100", "none", stroke="#aab2b8", sw=1.2),
          rect(34, 92, 6, 12, w), rect(46.4, 92, 6, 12, w), path("M22 104H64L68 112H18Z", "#2c2f36", stroke=w, sw=.9), path("M10 122L20 112H66L78 122Z", "#4a4d54"), path("M14 119H74M18 115H70", "none", stroke="#aab2b8", sw=1.1))
    band(k, "#8a2242", 121, 23)
    k.over(rect(6, 120.4, 288, 1.4, "#d8a83c"), lab(154, 131.6, "Virginia Railway Heritage", 11.4, "#f0c44a", 144, SLABF, "700"), lab(154, 141, "Norfolk and Western Class J No. 611", 8.6, "#f0c44a", 156, SLABF, "700"), spots((61, 134), (242, 134), fill="#26201f"))


@plate("Colonial Williamsburg", digits="#26449a", sx=(81, 283), head="#2a4cc0", box="#2f55c4", face="#eceff5")
def _(k):
    b, lt = "#3a5cc4", "#a9bce8"
    k.add("".join(ellipse(41 + 28 * math.cos(a * math.pi / 18), 78 + 28 * math.sin(a * math.pi / 18), 1.7, 2.8, "#eceff5", rotate=a * 10, stroke=b, sw=1.1) for a in range(36)), circle(41, 78, 31, "none", stroke=b, sw=1), circle(41, 78, 24.6, "#f3f5fa", stroke=b, sw=1),
          path("M40 57H42V64H43.4V72H38.6V64H40Z", b), path("M22 84V74L26 70L32 70L36 74V72H46V74L50 70H56L60 74V84Z", lt, stroke=b, sw=1.1), path("M22 75H36M46 75H60", "none", stroke=b, sw=1.8), "".join(rect(x, 78, 2, 3, b) for x in (24.6, 29, 33, 38, 42, 47, 51, 55.6)), rect(20, 84, 42, 1.4, b), path("M20 88H36L30 96M62 88H46L52 96M36 88L41 100L46 88", "none", stroke=b, sw=1.2), circle(27, 88, 3, lt), circle(55, 88, 3, lt))
    k.over(text(150, 136.6, "Colonial Williamsburg", 17, "#3a5cb8", "500", "'Snell Roundhand','Apple Chancery',cursive", style="italic", fit=126), path("M126 121C150 117 190 118 204 125", "none", stroke="#3a5cb8", sw=.8))


@plate("Community Peacebuilding", digits="#26509c", sx=(80, 283), head="#2a6cae", box="#2f70b4", face="#fcfdfe", low=False)
def _(k):
    b, sk, sk2 = "#1f62ac", "#d9a07a", "#8a5638"
    k.add(circle(40, 76, 27, k.rad([(0, "#7cc4ea"), (.6, "#3a94cc"), (1, "#1f4a78")])), path("M26 56C34 50 44 52 48 56C44 62 38 60 36 66C32 72 24 68 20 72C20 64 22 60 26 56Z", "#c8a878"), path("M46 76C54 72 62 78 62 84C58 92 52 96 48 92C46 86 42 82 46 76Z", "#5f9a5c"), path("M16 80C24 76 34 84 42 80M18 88C28 92 34 88 44 96M30 54C40 48 52 54 60 62", "none", stroke="#eef6fa", sw=2.4), path("M58 56C64 62 66 72 65 82", "none", stroke="#17304c", sw=2, opacity=.5),
          path("M12 88C16 94 22 96 26 96L24 104L20 122H12L16 104C12 100 11 94 12 88Z", sk), path("M27 98C30 102 34 102 37 101L36 110L32 122H25L28 110Z", sk2), path("M39 102L48 100L46 108L50 122H42L41 110Z", sk), path("M67 86C66 94 60 98 54 98L56 106L66 122H76L64 104C68 98 69 92 67 86Z", sk2))
    k.add(path("M4 121L8 119L14 121L22 117L30 121L40 119L48 122L58 120L62 124L70 124V126H78V128L88 128V130H110V127H113V130H118V127C121 124 125 126 126 128V130H134V126C138 124 141 126 142 130H150V126H157V130H170V127H178V130H236V126L241 123L246 126V120C246 116 254 116 254 120V130H296V146H4Z", b), rect(4, 131.6, 292, .8, "#a9cbe8"))
    k.over(lab(150, 140, "COMMUNITY  PEACEBUILDING", 10.4, "#eef5fb", 152, OPT, "700"), spots((60, 134.6), (236, 134.6)))


@plate("Cure Childhood Cancer", digits="#34406c", sx=(76, 283), head="#3f66ae", box="#4a70b4", face=GREY)
def _(k):
    c = "#cf9a44"
    k.add(path("M31 90C22 76 20 64 24 54C28 44 48 44 50 54C52 66 46 78 38 92L30 118C26 113 22 112 15 112C16 104 24 98 31 90ZM36 80C42 70 44 62 42 55C40 50 33 50 31 55C29 62 31 72 36 80Z", c).replace("<path ", '<path fill-rule="evenodd" '), path("M31 73C36 88 46 96 63 97C58 102 56 106 54 113C42 106 32 94 28 80Z", c), path("M31 75C33 81 36 86 39 89", "none", stroke="#b07f30", sw=1))
    tag(k, "Cure Childhood Cancer", "#3f62b0", 15, 156, "'Comic Sans MS','Comic Neue','Chalkboard SE',sans-serif", y=137, weight="500")


# ------------------------------------------------------------------ D to F

@plate("Delta Sigma Theta Sorority", dots=True, digits=INK, sx=(76, 280), head="#2f3fd0", box="#3b46c8", face="#fdfdf8")
def _(k):
    k.add(g(greek.delta_crest(), 41, 78, .78))
    tag(k, "DELTA SIGMA THETA SORORITY, INCORPORATED", "#e0342c", 10, 122, ROMAN, y=137, weight="700")


@plate("Diabetes", digits="#2f5a84", sx=(80, 283), face=lambda k: k.lin([(0, "#4a78dc"), (.22, "#9ab4ea"), (.42, "#f4f7f8"), (.68, "#f0f6f0"), (1, "#5fc48a")]), head="#e0304c", box="#3f66c8")
def _(k):
    y, r, b, d = "#f0dc2c", "#d8323c", "#2f55c0", "#3a4a80"
    k.add(path("M20 60C12 74 10 92 22 114L18 110M22 114L26 106", "none", stroke=y, sw=3.4), path("M20 60C12 74 10 92 22 114", "none", stroke=d, sw=.7),
          path("M17 66C20 50 34 38 52 38L60 42L56 46C54 54 40 58 30 60L26 58Z", y, stroke=d, sw=1), "".join(path(f"M{x} {q}L{x + 7} {q - 5}L{x + 11} {q + 6}L{x + 4} {q + 11}Z", c, stroke=WHITE, sw=.5) for x, q, c in ((20, 54, r), (28, 48.4, b), (36, 44, r), (44, 41, "#3a9a4a"))), "".join(lab(x, q, c, 6, WHITE, None, SANS, "900") for x, q, c in ((26, 60, "J"), (34, 55, "D"), (42, 50.6, "R"), (50, 47.6, "F"))),
          path("M58 44L52 66M60 44L64 92", "none", stroke=d, sw=.8), path("M28 80L18 78M30 82L38 80L42 96L38 106H28Z", r, stroke=d, sw=1), circle(33, 74, 5.4, "#f6e4d4", stroke=d, sw=.8), path("M27 74C27 66 39 66 39 73L33 71Z", b), path("M30 104V116M36 104V116", "none", stroke=b, sw=4), path("M27 118H33M34 118H40", "none", stroke=d, sw=2.4),
          path("M46 84H54L68 102C60 110 44 110 36 106Z", y, stroke=d, sw=1), path("M46 86L54 66M48 86L38 88L28 96", "none", stroke="#f0d2bc", sw=2.6), circle(48, 78, 5.4, "#f6e4d4", stroke=d, sw=.8), path("M41 80C40 70 48 68 54 74L48 74Z", r), circle(51, 93, 2.4, r), path("M46 109V118M56 108V116", "none", stroke="#f0d2bc", sw=2.4), path("M43 120H49M55 118L61 117", "none", stroke=r, sw=2.6))
    k.over(text(152, 135, "drive out diabetes", 13.6, "#e02c48", "800", "'Comic Sans MS','Comic Neue','Chalkboard SE',sans-serif", fit=132), lab(258, 131, "Juvenile Diabetes", 5, "#2a6a5c", 38, SANS, "700"), lab(258, 137, "Research Foundation", 5, "#2a6a5c", 42, SANS, "700"))


def _coil(y, d):
    """A rattlesnake coiled to strike, head up at the left."""
    body = lambda w, c, extra="": "".join(f'<path d="{p}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" {extra}/>' for p in
                                             ("M128 107C120 100 130 93 150 94C172 95 178 104 166 109C152 114 134 113 128 107", "M131 94C124 88 134 81 150 82C168 83 174 92 164 97", "M134 82C128 76 136 69 150 70C164 71 170 78 164 86", "M164 78C172 68 164 50 144 46"))
    out = body(11, d) + body(8, y) + body(5, d, 'stroke-dasharray="3 5"') + path("M170 104C178 108 184 112 192 111M180 107V113M184 108.6V114M188 109V114", "none", stroke=d, sw=1.8)
    return out + path("M150 51C142 53 134 52 128 49L134 47L127 43C132 38 142 38 150 42Z", y, stroke=d, sw=1.8, join="round") + circle(139, 43.4, 1.3, d) + path("M127 46C122 46 119 48 116 46M119 47L116 49", "none", stroke=d, sw=1)


@plate("Don't Tread On Me", mid=(16, 284, 112, 190), digits="#1f3254", face="#f5ca1c", head="#1f1a10", box="#26201a", low=True)
def _(k):
    d, y = "#1c170d", "#f5ca1c"
    k.add(path("M108 112C124 106 180 106 194 112C186 120 124 120 108 112Z", "#2f6a34"), "".join(path(f"M{x} 112l-2 -6l3 5l2 -7l1 7l3 -5l-1 7Z", "#2f6a34") for x in range(110, 192, 7)), _coil(y, d), "".join(path(f"M{x} 119l-1.4 -5l2.4 4l2 -5l.8 5Z", "#2f6a34") for x in range(116, 186, 6)))
    tag(k, "DONT TREAD ON ME", d, 15.4, 150, SANS, y=138)


@plate("Drive Smart", sx=(47, 255), digits="#2f3a9c", face="#e4e3f0", head="#2436b8", box="#2f45c0")
def _(k):
    y, gr = "#e6c04a", "#b3aec4"
    k.add("".join(line(150 + 50 * math.cos(math.radians(a)), 78 + 36 * math.sin(math.radians(a)), 150 + 84 * math.cos(math.radians(a)), 78 + 56 * math.sin(math.radians(a)), y, 1.6, opacity=.8) for a in range(0, 360, 12)))
    sh = "M118 44H182L198 62V96C186 104 164 112 150 121C136 112 114 104 102 96V62Z"
    k.add(path(sh, gr, stroke=y, sw=2.4), path("M112 60H188M150 46V52M130 48V54M170 48V54M140 94H160", "none", stroke="#d3cfe0", sw=2), rect(72, 62, 156, 28, "#b9c8d2", rx=4, stroke=y, sw=2), stretch(150, 83, "DRIVE SMART", 19, "#dfe3ee", 1.02, SANS, "900"), lab(150, 102, "VIRGINIA", 9, "#dfe3ee", 50, ROMAN))
    tag(k, "drivesmartva.org", "#2430a4", 15.4, 146, "Verdana,'DejaVu Sans',sans-serif", y=135)


@plate("Ducks Unlimited", dots=True, digits=INK, sx=(80, 280), head="#2f3fd0", box="#3b46c8", face="#fdfdf8")
def _(k):
    y = "#f0d820"
    k.add(rect(14, 43, 52, 69, "#14183c"), rect(14, 74, 52, 38, "#1f5a2a"), path("M14 72H66M14 77H66", "none", stroke="#2f7a3a", sw=1.2), lab(40, 54, "DUCKS", 9, "#a9b3e0", 34, ROMAN, "500"), lab(40, 62.6, "UNLIMITED", 9, "#a9b3e0", 46, ROMAN, "500"),
          path("M15 112C15 98 20 82 34 81C46 80 50 88 54 94L68 99L52 101C44 99 38 98 34 102C32 108 38 111 44 111.6Z", "#fdfdf8", stroke=y, sw=1.8), circle(41, 87.6, 1.4, y))
    caps(k, "DUCKS UNLIMITED", 150, 137.6, 152, 16, "#2f3468", GOUDY, "500")


@plate("Eastern Shore", mid=(16, 284, 112, 188), dots=False, digits="#1f2560", face=lambda k: k.lin([(0, "#c9dde8"), (.35, "#a9d0d4"), (.6, "#c3dcd8"), (.72, "#e8d9c0"), (1, "#d9b98c")]), head="#c8202e", box="#c83440", low=True)
def _(k):
    t, o, s = "#1f8a80", "#b8742a", "#a8752f"
    reeds = lambda x0, x1, lean: "".join(path(f"M{x:.1f} 146L{x + lean * (4 + i % 5):.1f} {104 + (i * 29) % 24}", "none", stroke=(s, "#c8944a", "#8a5a20")[i % 3], sw=1.1) for i, x in enumerate([x0 + (x1 - x0) * j / 45 for j in range(46)]))
    k.add(path("M4 98C60 94 140 100 296 94V146H4Z", "#e6d3b4", opacity=.7), reeds(6, 62, 1.6), reeds(238, 294, -1.6),
          path("M155 42L174 41L183 43L178 49L171 53L166 62L161 74L158 82L151 88L146 92L144 100L140 112L137 115C133 106 134 92 138 82C142 72 146 60 150 52Z", t, stroke=o, sw=.8), path("M150 90L156 87L155 94L150 100L148 96ZM144 104L148 101L147 108L143 112Z", t, stroke=o, sw=.6), "".join(circle(x, y, r, t) for x, y, r in ((128, 45, 1.6), (132, 54, 1.6), (129, 60, 1.4), (138, 50, 1.2), (153, 104, 1.1), (150, 109, 1))))
    k.over(text(152, 138.4, "EASTERN SHORE", 15.6, "#c8202e", "800", ROMAN, style="italic", fit=138))


def _hand(c):
    return path("M233 98C230 90 228 78 224 60C223 54 229 52 231 57L236 68L235 50C235 44 242 44 242 50L244 66L247 46C248 41 254 42 254 47L252 67L259 52C261 48 267 50 265 55L260 74C262 80 266 76 274 71C280 68 284 73 279 77C270 84 264 92 258 98C250 104 240 104 233 98Z", c)


@plate("Family/Children Fund - Hand", dots=True, digits=INK, sx=(16, 218), head="#2f3fd0", box="#3b46c8", face="#fdfdf8")
def _(k):
    k.add(_hand("#14301c"))
    tag(k, "The Family & Children's Trust Fund of Virginia", "#1f2a24", 11, 154, ROMAN, y=137, weight="600")


@plate("Family/Children Fund - Heart", digits="#1f2f94", sx=(74, 282), head="#2a45c8", box=None, face="#fcfdfe")
def _(k):
    k.add(path("M39 102C23 90 16 79 16 69C16 57 33 54 39 66C45 54 62 57 62 69C62 79 55 90 39 102Z", "#e0242c"))
    tag(k, "The Family & Children's Trust Fund of Virginia", "#2a4a94", 11.4, 164, ROMAN, y=137, weight="600")


@plate("Family/Children Fund - Star", digits="#26509c", sx=(17, 222), head="#2a62c8", box="#2f66cc", face="#fcfdfe")
def _(k):
    k.add(star(256, 80, 29, "#f4ee24"))
    tag(k, "The Family & Children's Trust Fund of Virginia", "#2a4a94", 11.4, 164, ROMAN, y=137, weight="600")


@plate("Fight Terrorism", digits="#1f3a80", sx=(82, 280), head="#d02a3c", box="#2f45b8", face="#fcfdfe")
def _(k):
    d = "#1c2228"
    pent = "M42 41L75 64L64 111H20L9 64Z"
    k.add(clip(k, pent, rect(6, 82, 72, 30, WHITE) + "".join(rect(6, 84 + i * 6.6, 72, 3.3, "#d8303c") for i in range(4)) + rect(6, 82, 32, 28, "#2a3fb0") + "".join(star(x + (i % 2) * 3, 86.6 + i * 5, 1.7, WHITE) for i in range(5) for x in (15, 21.4, 27.8, 34))), path(pent, "none", stroke=d, sw=4.4, join="miter"), path("M12 81.6H72", "none", stroke=d, sw=2.8), rect(34.6, 57, 6, 24, d), rect(43.6, 57, 6, 24, d), line(46.6, 50, 46.6, 57, d, .9), lab(24, 76, "9", 13, d, None, SANS, "800"), circle(30.6, 71, 1.2, d), circle(53.4, 71, 1.2, d), lab(62, 76, "01", 13, d, 13, SANS, "800"))
    tag(k, "FIGHT TERRORISM", "#c8303c", 16, 144, ROMAN, y=137.6, weight="500")


def _gothic(k, low, c):
    """The two plain legend plates: no boxes, wide gothic lettering."""
    word = lambda y, body, w: stretch(150, y, body, 17.4, c, w, "'Copperplate Gothic Bold','Helvetica Neue',Arial,sans-serif", "700", ls=1.4)
    k.over(word(28, "VIRGINIA", 1.42), word(139, low, 1.32))


@plate("Firefighter (volunteer)", head=None, box=None, digits="#1f4684", sx=(76, 282), face="#fcfdfe", low=False)
def _(k):
    c = "#2a5a9c"
    lobe = "M-10 -13C-13 -17 -15 -19 -17 -20C-9 -29 9 -29 17 -20C15 -19 13 -17 10 -13"
    k.add(g("".join(g(path(lobe, "none", stroke=c, sw=2, join="round"), rotate=a) for a in (0, 90, 180, 270)) + circle(0, 0, 13.4, "none", stroke=c, sw=1.6) + lab(0, 4.6, "FD", 12.6, c, 18, SANS, "600"), 43, 78))
    _gothic(k, "FIRE FIGHTER", "#1f4a86")


@plate("Fox Hunting License Plate", digits="#1f3a80", sx=(47, 252), head="#1c1f28", box="#24303a", face="#fcfdfd", low=False)
def _(k):
    d, o, r = "#1c1a18", "#e0a03c", "#dc4a2c"
    k.add(path("M14 142C12 130 16 124 14 112L8 102M14 116L22 104L20 98M15 126L24 118M13 122L6 114M18 110L26 106M10 108L12 98", "none", stroke=d, sw=1.7, cap="round"), path("M26 142C40 138 50 142 64 140M214 139C236 133 260 140 290 131M224 142C246 138 270 142 284 138", "none", stroke="#e2a49a", sw=1.1),
          # a hound in full cry
          path("M36 124C44 119 58 118 70 121L76 117L82 118L90 120L88 124L80 126C76 130 70 132 66 131L76 138L82 140L74 140.6L62 133L46 131C40 134 36 138 28 140L22 140L32 134C32 130 33 126 36 124Z", "#fbf8f2", stroke=d, sw=1), path("M44 120C52 117 62 118 66 121C62 128 52 128 46 126Z", d), path("M36 124C40 121 44 120 46 121L44 129C40 130 37 128 36 124ZM76 117L82 118L80 125L75 126C72 122 73 119 76 117Z", o), path("M37 124C32 120 34 112 28 110", "none", stroke=o, sw=2, cap="round"), circle(83, 120.6, .7, d),
          # the fox looks back from the far bank
          path("M232 126C242 118 254 119 264 118L270 112L268 104L272 107L277 104L278 110L282 113L276 116C276 122 272 126 266 127L268 135L264 135L261 128L250 129L246 136L242 136L244 128C238 128 236 131 228 131C222 131 224 128 232 126Z", r, stroke="#8a2414", sw=.8), path("M228 131C222 131 224 128 230 127ZM282 113L277 115L276 112Z", "#fbf3ee"), circle(276.6, 109.6, .7, d), path("M264 135H268M242 136H246", "none", stroke=d, sw=1.6))
    k.over(stretch(156, 137, "FOXHUNTING", 12.6, "#17181c", 1.24, SLABF, "700"))


@plate("Fraternal Order of Police", sx=(16, 220), digits="#1f3f7c", head="#2a62d0", box="#2f66d4", face="#fdfdfe")
def _(k):
    y, b, dk = "#f0d21c", "#2f55c8", "#3a4420"
    k.add(circle(257, 76, 28.4, "#fbfbf8", stroke="#a89a34", sw=2), circle(257, 76, 18.6, y), star(257, 77, 23, "#8a8a24", stroke=dk, sw=1.2), "".join(poly([(257, 77), (257 + 22 * math.cos(math.radians(a)), 77 + 22 * math.sin(math.radians(a))), (257 + 9 * math.cos(math.radians(a + 36)), 77 + 9 * math.sin(math.radians(a + 36)))], "#d8c42c") for a in range(-90, 270, 72)), circle(257, 77, 7.6, WHITE, stroke=y, sw=1.6),
          ins.arc_text("MEMBER", 22.6, 0, 6, b, cx=257, cy=76, span=78, family=SANS, weight="800"), ins.arc_text("FRATERNAL ORDER OF POLICE", 22.6, 180, 5, b, cx=257, cy=76, span=196, inside=True, family=SANS, weight="800"))
    tag(k, "Fraternal Order of Police", "#2a55c0", 14, 156, SANS, y=136.4)


@plate("Freemason", digits="#1f4498", sx=(80, 281), head="#2a66e0", box="#2f6ae4", face="#fdfeff")
def _(k):
    b, d = "#8fbcf2", "#2a62dc"
    k.add(path("M42 44L20 104L15 110L17 101L37 44ZM42 44L64 104L69 110L67 101L47 44Z", WHITE, stroke=b, sw=1.2), path("M14 84L42 112L70 84L66 80L42 104L18 80Z", WHITE, stroke=b, sw=1.4), path("M20 88L42 109L64 88", "none", stroke=b, sw=.9), circle(42, 44, 4.4, WHITE, stroke=b, sw=1.3), path("M30 72L54 72", "none", stroke=b, sw=1.1), lab(42, 92, "G", 24, d, None, SANS, "900"))
    tag(k, "FREEMASON", "#1f4cb0", 19, 96, COND, y=139, weight="700")


@plate("Friends of Coal", digits="#1f2a94", sx=(80, 283), head="#15161a", box="#1f2126", face="#f7f8f9", low=False)
def _(k):
    k.add(ellipse(41, 76, 31, 23, "#fbfcfc", stroke=INK, sw=1.6), path("M18 64C12 76 18 92 36 93C52 93 62 82 63 72C58 82 48 89 36 88C24 86 20 76 22 63Z", INK), lab(44, 73, "Friends", 11.4, "#2436d8", 41, FUT, "800"), lab(42, 84, "of Coal", 9, INK, 28, FUT, "600"))
    band(k, "#0f1013", 113, 31)
    k.over(lab(152, 126.6, "The Power Behind America's Future.", 12.6, "#fafafa", 202, SLABF, "700"), spots((60, 134), (236, 134)))


@plate("Friends of the Blue Ridge", digits="#1f3a66", sx=(50, 250), face="#f8c81c", head="#1f5c86", box="#2f6aa0", low=False)
def _(k):
    k.add(path("M4 72C30 66 60 66 84 74C104 76 116 60 134 62C160 64 180 78 210 74C240 68 270 74 296 72V146H4Z", "#b9d8f2"), path("M4 88C30 90 56 96 80 86C110 78 130 92 170 90C210 90 250 80 296 88V146H4Z", "#7fb8ea"), path("M4 124C20 114 40 104 56 112C80 124 110 124 140 110C160 104 180 114 200 122C230 128 260 106 296 116V146H4Z", "#3a92dc"))
    k.over(text(98, 137, "FRIENDS", 12, "#fbfdff", "800", SLABF, "middle", fit=58), lab(137, 131, "of", 5.4, "#fbfdff", None, SLABF), lab(137, 137, "the", 5.4, "#fbfdff", None, SLABF), text(188, 137, "BLUE RIDGE", 12, "#fbfdff", "800", SLABF, "middle", fit=84), spots((60, 134), (240, 134)))


@plate("Friends of Tibet", digits="#26305c", sx=(48, 252), face="#e9e09a", head="#26307c", box="#26368c")
def _(k):
    r, b = "#ee7a78", "#5a9ade"
    rays = "".join(poly([(150, 84), (150 + 260 * math.cos(math.radians(a)), 84 + 260 * math.sin(math.radians(a))), (150 + 260 * math.cos(math.radians(a + 20)), 84 + 260 * math.sin(math.radians(a + 20)))], r if i % 2 else b) for i, a in enumerate(range(170, 371, 20)))
    k.add(rays, "".join(line(150 + 14 * math.cos(math.radians(a)), 84 + 14 * math.sin(math.radians(a)), 150 + 58 * math.cos(math.radians(a)), 84 + 58 * math.sin(math.radians(a)), "#ecd84a", 3, opacity=.8) for a in range(180, 361, 15)), circle(150, 84, 26, "#f2e6a4", opacity=.8),
          path("M0 100L28 86L52 98L78 84L112 94L150 72L190 94L222 84L250 98L276 86L300 98V150H0Z", "#ece4a8"), path("M28 86L44 106L62 100L78 84L96 108L120 104L150 72L178 104L204 108L222 84L238 104L258 104L276 86", "none", stroke="#d8c868", sw=1.4))
    k.over(text(119, 138.6, "FRIENDS", 18, "#26305c", "900", "Impact,'Arial Black',sans-serif", fit=70), lab(161, 136.6, "OF", 8, "#26305c", 12, "Impact,'Arial Black',sans-serif", "900"), text(193, 138.6, "TIBET", 18, "#26305c", "900", "Impact,'Arial Black',sans-serif", fit=52))


# ------------------------------------------------------------------ G to J

@plate("Gold Star", sx=(16, 220), digits="#1f4684", face=lambda k: k.lin([(0, "#f2d03c"), (.3, "#f0dc94"), (.6, "#fafaf4"), (1, "#fcfdfd")]), head="#dc2430", box="#2f7ac8", low=False)
def _(k):
    y, b, t = "#f0cc3a", "#2f66cc", "#2f7a9c"
    k.add(circle(258, 78, 25, "none", stroke=t, sw=6.6), "".join(ellipse(258 + 25 * math.cos(a * math.pi / 14), 78 + 25 * math.sin(a * math.pi / 14), 1.8, 3.6, y, rotate=a * 180 / 14 + (18 if a % 2 else -18)) for a in range(28)), circle(258, 78, 19.4, "#8fb8dc", stroke=t, sw=1), circle(258, 78, 16.4, b, stroke=y, sw=1.4), star(258, 79, 13.4, "#f6f0d8", stroke=y, sw=1), "".join(poly([(258, 79), (258 + 13 * math.cos(math.radians(a)), 79 + 13 * math.sin(math.radians(a))), (258 + 5.4 * math.cos(math.radians(a + 36)), 79 + 5.4 * math.sin(math.radians(a + 36)))], y) for a in range(-90, 270, 72)),
          lab(258, 47, "GOLD", 13, "#2f7aa8", 40, ROMAN, "800"), lab(258, 118, "STAR", 13, "#2f7ac8", 36, ROMAN, "800"),
          path("M30 112L51 136H9Z", "#d8303c"), path("M30 116.6L45 134H15Z", "#3a7ac8"), path("M30 120C33 120 33 124 31.4 125.4C36 126 37 130 38 133H22C23 129 25 126 29 125.4C27 124 27 120 30 120Z", INK))
    k.over(text(150, 137.6, "Remember the Fallen", 15.4, "#d82c3a", "600", ROMAN, style="italic", fit=152), spots((60, 139), (240, 139)))


@plate("Greyhound Adopt", dots=False, digits="#2c2f74", sx=(80, 283), face="#e6e3ec", head="#2f45b8", box="#4a5cc0", low=False)
def _(k):
    r, d = "#d8342c", "#1f1c1c"
    k.add(rect(18, 43, 46, 1.6, "#4a55b8"), rect(18, 112.6, 46, 1.6, "#4a55b8"), lab(41, 52.6, "MAKE A", 9.4, d, 26, "Impact,sans-serif", "700"), lab(41, 111, "FAST FRIEND", 9.4, d, 44, "Impact,sans-serif", "700"),
          path("M41 102L20 74C16 62 30 52 41 64C52 52 66 62 62 74Z", r), path("M24 78L36 66M27 86L44 68M32 94L56 70M38 100L62 76M44 97L58 84", "none", stroke="#e6e3ec", sw=1),
          path("M16 71L22 66.6L28 66C38 62 48 68 56 72C62 74 66 78 66 86L62 80C62 84 66 88 64 92L58 82C52 80 46 80 40 78C34 82 26 82 20 90L18 88L26 78C22 76 22 72 20 72Z", d))
    k.over(lab(150, 133, "SUPPORTER OF GREYHOUND ADOPTION", 12, "#c83034", 232, SLABF, "800"), "".join(circle(x, y, 2.7, "#17181c") for x, y in ((60, 141), (240, 141))))


@plate("Harley Davidson Owners Group", digits="#1f3a6c", sx=(78, 284), head="#2436b8", box="#2f45bc", face="#fdfdfe")
def _(k):
    br, d, y, w = "#b06a2c", "#2c241c", "#eab03c", "#f4f2ec"
    wing = path("M42 66C40 60 38 56 34 55C28 60 20 66 13 68C14 73 22 74 28 74L31 82L42 80Z", br, stroke=d, sw=.9) + path("M35 57C32 64 26 69 18 71M37 61C35 67 32 71 26 73M39 66C38 71 35 75 30 78", "none", stroke=d, sw=1.5) + path("M28 84C22 84 18 88 12 89L16 94L12 98C20 99 26 98 30 95Z", y, stroke=d, sw=.8)
    k.add(wing, flip(wing, 43), path("M38 62C37 56 42 54 46 56L51 59L46 60.6L47 68H38Z", w, stroke=d, sw=.8), circle(43, 81, 11.4, y, stroke=d, sw=.9), path("M28 93C36 99 50 99 58 93L57 99C49 104 37 104 29 99Z", y, stroke=d, sw=.8), text(43, 87.6, "HOG", 16, w, "800", ROMAN, "middle", fit=30, stroke=d, sw=.8))
    k.over(text(150, 138, "Harley Owners Group", 18, "#e03a4c", "700", "'Brush Script MT','Snell Roundhand',cursive", style="italic", fit=160))


@plate("Home Education", digits="#1f3f80", sx=(78, 283), face=lambda k: k.lin([(0, "#f3f9fb"), (.7, "#eef6f0"), (.85, "#f4ec8c"), (1, "#f2d93a")]), head="#2a45c0", box="#3a52b8")
def _(k):
    r, y = "#e0304a", "#f4e04a"
    k.add("".join(rect(4, q, 292, 1.2, "#7cc0dc") for q in range(18, 146, 12)), rect(33, 4, 3.4, 142, "#f2a4ae"), path("M8 82L41 54L52 63V54H60V70L74 82H68V101H15V82Z", r), path("M20 80L41 66L64 80L41 92Z", y), path("M29 86V94C36 100 46 100 54 94V86L41 93Z", "#f6f0c0"), path("M61 82V101", "none", stroke="#f6f0c0", sw=1.8))
    k.over(text(152, 139, "Education Begins at Home", 16, "#26262a", "700", "'Times New Roman Condensed','Times New Roman',serif", fit=160))


@plate("Horse Enthusiasts", dots=True, digits="#1f2a6c", sx=(17, 220), face="#e6e3ec", head="#2436c0", box="#3a4cc4", low=True)
def _(k):
    b, hi, d, dk = "#a03e2a", "#c4664a", "#241614", "#702418"
    k.add(path("M233 100C240 104 247 102 252 104L262 126C252 122 240 114 233 100Z", b, stroke=d, sw=.8), path("M268 60C280 60 288 76 287 98L288 132C278 134 268 130 262 124Z", dk, stroke=d, sw=.9),
          path("M256 54C262 49 272 48 277 54C283 62 286 74 283 84C281 92 275 96 273 104C272 114 268 121 261 122C253 122 248 116 250 107C252 100 256 96 254 88C250 80 250 62 256 54Z", b, stroke=d, sw=1), path("M276 58C282 66 284 76 281 84C278 90 274 88 272 82C270 74 272 64 276 58Z", hi),
          path("M255 57C249 54 247 44 251 38C257 42 261 48 261 54ZM270 50C270 42 274 35 279 33C284 40 284 50 279 58Z", d), path("M253 52C251 48 251 45 252 43C255 46 257 49 257 53ZM274 50C274 46 276 41 278 40C280 45 280 50 278 54Z", hi), path("M259 51C264 45 272 46 275 52C271 54 268 58 267 64C264 60 262 62 260 66C257 62 257 55 259 51Z", d),
          path("M263 66C266 74 264 86 262 96L259 108L255 106C257 96 259 88 259 78Z", "#f6ece6"), path("M251 108C254 103 262 102 267 106C270 112 266 120 260 121C254 121 249 115 251 108Z", "#3a201c"), path("M254 110C256 107 259 109 258 113ZM263 109C266 107 268 110 265 113Z", d), path("M253 116C257 118 262 118 265 115", "none", stroke=hi, sw=1), path("M272 73C276 70 280 72 281 75C278 78 274 77 272 73Z", d), circle(276.6, 74, .9, WHITE), path("M254 74C256 72 257 73 257 76L254.6 77Z", d), path("M253 96C260 94 268 94 276 92M283 86C286 100 286 116 285 130", "none", stroke=d, sw=1.3))
    k.over(lab(150, 138, "HORSE  ENTHUSIAST", 15.4, "#2f45b4", 146, "'Times New Roman Condensed','Times New Roman',serif", "500"))


@plate("Internet Capital", dots=True, digits="#1f1a6c", sx=(18, 224), face="#efedf3", head="#2430c0", box="#2f3fc8", low=False)
def _(k):
    y = "#f0ea2c"
    k.add(clip(k, "M200 20H284V136H200Z", circle(284, 84, 45, "#2430d0")), lab(263, 90, ".COM", 16, y, 38, SANS, "700"), rect(66, 121, 168, 17, y))
    k.over(lab(150, 134.6, "Internet C@pital", 15, "#1c1c24", 138, SANS, "800"), spots((60, 134), (240, 134), fill="#17181c"))


@plate("James River Park System", digits="#1f3a6c", sx=(17, 226), face="#fbfcfb", head="#1f2a2c", box="#26302f", low=True)
def _(k):
    st, sh, d, gr = "#e4dcc4", "#b9ae92", "#14211f", "#8fae5c"
    k.add(path("M60 116C90 92 130 100 170 96C210 90 250 96 292 94V122H60Z", "#dfe8b0"), path("M100 46C120 54 130 80 120 108L70 114C70 90 80 60 100 46Z", "#e6edb4", opacity=.8), path("M96 104C140 98 200 106 292 98V112C220 116 150 114 96 114Z", gr),
          path("M140 54L292 66V76C286 72 280 80 278 100H262V84C256 72 240 72 234 86V106H222V84C216 70 200 68 194 82V104H184V80C178 66 164 64 158 78V102H150V72L140 66Z", st, stroke=sh, sw=1), "".join(rect(146 + i * 8, 58 + i * .64, 3, 4, sh) for i in range(18)), path("M120 112C180 108 240 114 292 110V118H110Z", "#cfe2ea"),
          path("M224 34L234 38L230 30L240 40L252 44L240 45L232 43Z", d), path("M252 80L266 76C270 66 274 56 281 52C283 60 280 68 276 76L282 84L272 80L262 82ZM258 74L264 78", d, stroke=d, sw=1.2),
          path("M222 143C226 138 232 138 234 130C234 122 238 118 242 116C237 111 238 101 245 100C252 101 253 109 249 115C256 118 257 126 256 134C258 128 258 122 259 117L255 116L254 113L259 111C260 107 264 106 267 109L270 114C268 120 272 126 274 134L292 136C292 142 286 146 270 146H230Z", d))
    k.over(lab(148, 139, "JAMES RIVER PARK SYSTEM", 11.6, "#3a4a48", 158, OPT, "500"))


# ------------------------------------------------------------------ K to M

@plate("Kappa Alpha Psi", digits="#1f4a7c", sx=(80, 283), face="#f0f6fa", head="#1f2a30", box="#26343c")
def _(k):
    k.add(g(greek.kappa_crest(), 41, 81, .92))
    k.over(lab(150, 137.6, "KAPPA ALPHA PSI FRATERNITY, Inc.", 11.6, "#a82c3c", 134, "'Times New Roman Condensed','Times New Roman',serif", "700"))


@plate("Keeping The Lights On", digits="#262f66", sx=(82, 285), face="#a5cf6c", head="#2c3a84", box="#1c2420", low=False)
def _(k):
    d, g1, g2 = "#10140f", "#4a9a5a", "#1f6a3c"
    k.add(firs(6, 96, 134, 24, 52, "#6fb46a", 8, 5), path("M60 130C100 110 130 124 160 116C200 108 240 124 296 112V146H60Z", g1), path("M4 128C40 120 80 132 130 128C180 120 220 134 296 118V146H4Z", g2), firs(6, 110, 136, 10, 30, g2, 7, 2),
          rect(57, 0, 7.4, 146, d), path("M50 6L48 50L40 146M55 4L36 146", "none", stroke=d, sw=.9), path("M48 12H72M50 12V7M56 12V7M66 12V7M70 12V7", "none", stroke=d, sw=2),
          path("M27 50C27 44 38 44 39 50L41 53L38 55C38 58 42 60 44 63L57 62L64 60L64 66L46 70L43 76L58 75V79L42 82C46 92 50 100 54 108L58 110L57 114L50 113C46 104 40 96 36 90L38 100L52 118L48 120L34 104L28 88L20 90L16 80L24 78C24 70 24 62 30 58C28 55 27 53 27 50Z", d), path("M24 48H42V50H24Z", d))
    k.over(lab(152, 137, "KEEPING THE LIGHTS ON", 12, "#e4f0d8", 160, GOUDY, "600"), spots((60, 134), (242, 134)))


@plate("Law Officers Memorial", plain=True, digits="#2f3a68", sx=(80, 283), face="#f5f5f6", head="#2a7ab4", box="#2a7ab4")
def _(k):
    b, o = "#2f7ac0", "#eba53a"
    k.add(ins.arc_text("VIRGINIA LAW ENFORCEMENT", 33, 0, 5, INK, cx=42, cy=80, span=84, family=SANS, weight="800"), ins.arc_text("MEMORIAL FUND", 33, 180, 5, INK, cx=42, cy=79, span=54, inside=True, family=SANS, weight="800"), path("M38 60C44 58 50 62 54 59L62 62C66 68 62 74 66 82C66 92 56 96 48 98C40 96 36 88 36 80Z", b, stroke=INK, sw=1.8),
          star(35, 82, 22, o, stroke=INK, sw=1.8), "".join(circle(35 + 22 * math.cos(math.radians(a)), 82 + 22 * math.sin(math.radians(a)), 2, o, stroke=INK, sw=1.2) for a in range(-90, 270, 72)), path("M14 88C28 80 52 90 70 68C74 70 74 76 70 80C54 96 34 86 17 96Z", INK), path("M30 58L26 52L34 55ZM54 100L62 108L56 104Z", INK))
    tag(k, "Heroes Live Forever", "#2f70b0", 14.6, 134, SLABF, y=137)


@plate("Lions of Virginia", digits="#1f2a7c", sx=(80, 283), head="#2436c0", box="#2f45c4", face="#fdfdfe")
def _(k):
    y, n, r = "#e4d82c", "#2f3a74", "#e23c40"
    lion = path("M-14 -14C-20 -18 -26 -15 -27 -10L-30 -5L-27 -2L-29 2L-25 3C-26 8 -22 9 -20 14C-18 10 -15 6 -14 2Z", y, stroke=n, sw=1.2) + path("M-25 -8L-22 -7.4M-27 2C-25 3.4 -23 3.4 -21 1.4M-19 -12C-17 -6 -17 4 -19 9", "none", stroke=n, sw=1)
    k.add(g(ellipse(0, 0, 21, 27, y, stroke=n, sw=1.6) + lion + g(lion, 0, 0, -1, 1) + circle(0, 0, 15.6, "#c26ad0", stroke=n, sw=1.8) + lab(0, 7.6, "L", 21, "#fdf6fd", None, ROMAN, "800") + ins.arc_text("LIONS", 18.4, 0, 7.4, n, span=70, family=SANS, weight="900", cy=-2) + ins.arc_text("INTERNATIONAL", 18.4, 180, 4.4, n, span=110, family=SANS, weight="900", inside=True, cy=3), 42, 80, 1), lab(42, 122.6, "WE SERVE", 10, r, 44, COND, "600"))
    tag(k, "LIONS OF VIRGINIA", r, 16, 146, OPT, y=136.6, weight="600")


@plate("Meg's Miles", digits="#2f3a5c", sx=(78, 285), face=lambda k: k.lin([(0, "#5f7cb8"), (.25, "#a9b0b8"), (.5, "#e8cc7c"), (.75, "#e6be58"), (1, "#c88a4a")]), head="#4a62a8", box="#3a4a7c", low=False)
def _(k):
    d = "#4a4860"
    k.add(path("M70 122V114H82V110H94V116H104V112H122V108H132V116H146V110H158V104H168V112H180V106H196V114H208V92H216V88H224V110H240V104H252V116H270V112H296V146H4V126C30 122 50 128 70 122Z", "#b9845c", opacity=.8), path("M4 138C40 128 90 140 150 138C210 142 250 134 262 124C274 116 286 122 296 118V146H4Z", "#8a3f3a"),
          path("M44 48C50 47 53 52 51 57C50 60 47 61 46 63C50 65 52 69 52 73L56 80L63 78L65 81L57 86L52 82L50 80C51 88 53 92 53 98C54 108 57 118 61 130L68 138L58 137L52 122L46 106C42 112 36 116 30 116L18 117L15 123L11 114L14 110L28 110C34 106 36 100 38 96C37 90 36 86 37 82L31 84L28 78L35 68C37 64 40 62 42 61C38 59 38 53 40 50L35 58L33 54C34 48 40 46 44 48Z", d), path("M36 72L33 79L38 80Z", "#dcc07c"))
    k.over(text(108, 137.6, "Meg's Miles", 9.4, "#f3e4d8", "700", OPT, style="italic", fit=46), text(180, 137.6, "RUN4MEG.COM", 9.4, "#f3e4d8", "700", OPT, style="italic", fit=68), spots((60, 134), (240, 134)))


@plate("Most Worshipful Prince Hall", dots=False, digits="#2a4590", sx=(80, 285), face="#f2fafc", head="#2a3fc0", box="#3a4cc4", low=False)
def _(k):
    y, n = "#f2e22c", "#2f3a94"
    k.add(poly([(42 + (33 if i % 2 else 23) * math.cos(i * math.pi / 22), 80 + (34 if i % 2 else 25) * math.sin(i * math.pi / 22)) for i in range(44)], y, stroke="#f2ea7c", sw=1), path("M42 52L24 96L21 100L22 94L38 54ZM42 52L60 96L63 100L62 94L46 54Z", "#c9d0e8", stroke="#6a74a8", sw=.8), circle(42, 53, 4, "#c9d0e8", stroke="#6a74a8", sw=.9), path("M16 82H24L42 100L60 82H68L42 110Z", n, stroke="#1f2866", sw=.8), "".join(path(f"M{x} {y1}l2 -2", "none", stroke="#aab4e0", sw=.8) for x, y1 in ((23, 87), (28, 92), (33, 97), (38, 102), (46, 102), (51, 97), (56, 92), (61, 87))), lab(42, 88.6, "G", 19, INK, None, SLABF, "900"))
    k.over(lab(30, 138.4, "M.W.", 12.6, "#2a3a94", 28, SANS, "800"), lab(150, 138.4, "PRINCE HALL", 13, "#2a3a94", 98, SANS, "800"), lab(268, 138.4, "G.L.", 12.6, "#2a3a94", 26, SANS, "800"), "".join(circle(x, y, 2.8, "#17181c") for x, y in ((60, 137), (240, 137))))


@plate("Move Over", digits="#1f4a7c", sx=(80, 272), face="#fbfbfc", head="#1f6c9c", box="#2a6c9c", low=False)
def _(k):
    gr, pk = "#c9cbd0", "#f0b6b8"
    k.add("".join(path(f"M{8 + (i * 7) % 12} {q}C80 {q - 1} 200 {q + 2} {290 - (i * 11) % 16} {q}L{294 - (i * 5) % 14} {q + 10}C200 {q + 12} 90 {q + 8} {6 + (i * 5) % 9} {q + 10}Z", pk if i == 4 else gr) for i, q in enumerate(range(6, 146, 20))), path("M6 6H126V66C90 64 40 68 6 65Z", "#c9cbd0"), "".join(star(14 + c * 16 + (r % 2) * 8, 12 + r * 9.6, 3.4, "#fbfbfc") for r in range(6) for c in range(7)))
    # an anonymous firefighter in a helmet, shown as a bust
    k.add(path("M12 102C12 88 22 84 30 80L33 72L31 62C31 54 44 50 52 56C56 60 54 66 55 70C55 76 50 80 46 80L45 84C56 88 66 92 66 102Z", WHITE), path("M12 104C12 90 22 86 30 82C36 88 42 88 46 84C58 88 66 92 66 104Z", INK), path("M20 100C20 94 24 90 28 88M58 100C58 94 54 91 50 89", "none", stroke=WHITE, sw=1.2), path("M32 64C31 74 34 80 40 80C48 80 53 76 53 66", WHITE, stroke=INK, sw=1.4), path("M32 62C31 70 32 78 36 80C44 84 52 80 53 72C50 76 46 74 43 73C38 74 36 70 35 64Z", INK), path("M37 66H41M45 66H49M43 66L42 70H45", "none", stroke=INK, sw=1), path("M22 62C28 58 32 56 33 50C35 42 50 42 53 50C54 56 58 58 64 61C56 65 32 66 22 62Z", "#fbfbfc", stroke=INK, sw=1.5), path("M39 44C42 49 46 49 48 44L48 54C44 57 42 57 39 54Z", "#d5d7dc", stroke=INK, sw=1),
          rect(11, 104, 56, 18, "#fbfbfc"), lab(39, 112, "HANOVER", 8.4, INK, 46, COND, "800"), lab(39, 119.4, "FIRE-EMS DEPT", 6, INK, 46, COND, "700"))
    chev = path("M8 0L0 8L8 16M16 0L8 8L16 16", "none", stroke="#d8303a", sw=2.8, join="miter")
    k.over(stretch(150, 138.8, "MOVE OVER", 17, "#d8303a", 1.12, COND, "800"), g(chev, 78, 125), flip(g(chev, 78, 125), 150), spots((62, 137), (238, 137), fill="#fdfdfd"))
