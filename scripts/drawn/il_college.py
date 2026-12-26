"""Illinois's collegiate and Pan-Hellenic plates (see il.py for the frame)."""

import greek
from fitted import fit
from greatlakes import INK, NARROW, WHITE, WIDE, cardinal_head, ring, rows, shield
from il import base, head, illinois, lincoln_small, low, num, pair, slabby
from kit import OLDSERIF, SANS, SERIF, SLAB, circle, g, line, path, rect, star
from lettering import lab
from varsity import word


def college(design, art, band, letters, words, w=150, ink=None, shadow=INK, side=INK, chars=None, family=SANS, weight="700", size=10, number=INK):
    @illinois(design)
    def paint(k):
        base(k, rect(0, 0, 300, 40, band), slots=False)
        k.over("".join(rect(x - 6, y - 2.8, 12, 5.6, WHITE, rx=2.8, stroke="#4a4d54", sw=.7) for x, y in ((63, 16.5), (238, 16.5), (63, 134), (238, 134))))
        k.over(slabby(WHITE, shadow, 95, 13, 112, 18))
        lincoln_small(k, WHITE, 14, 17.6, 7, SLAB, ("LAND", "OF", "LINCOLN"), 32, weight="900")
        k.add(art(k) if callable(art) else art)
        num(k, chars, 92, 232, number)
        pair(k, letters, side, 275, 46)
        low(k, words, ink or band, w, 138, size, family, 151, weight)
    return paint


college("Augustana College", ring(37, 82, 24, "#e8b43c", "#e8b43c", "#24509c", "AUGUSTANA COLLEGE", "ILLINOIS", inner=16, size=5, rim="#24509c", spans=(200, 90), body=path("M-9 -4C-6 -6 -2 -6 0 -4C2 -6 6 -6 9 -4V6C6 4 2 4 0 6C-2 4 -6 4 -9 6Z", WHITE, stroke="#24509c", sw=1) + "".join(g(line(0, -9, 0, -13, "#24509c", 1), rotate=a) for a in range(-60, 61, 20))), "#0f56a4", "AT", "AUGUSTANA COLLEGE", 154, side="#1f5aac", family=SERIF)
college("Bradley University", lab(35, 93, "BU", 40, INK, 50, SLAB, "900", stroke=INK, sw=3.4) + lab(35, 93, "BU", 40, "#d8202e", 50, SLAB, "900") + lab(47, 98, "Braves", 13, WHITE, 32, "'Brush Script MT',cursive", "700", stroke=INK, sw=2.4, rotate=-14) + lab(47, 98, "Braves", 13, WHITE, 32, "'Brush Script MT',cursive", "700", rotate=-14), "#cf2044", "AB", "BRADLEY UNIVERSITY", 156, family=OLDSERIF, weight="500", size=13)
college("Concordia University", fit("varsity.cat_profile", 38, 74, h=40, c="#8a1c2c", mid="#e8a83c") + rows(38, ("COUGARS", 107, 13, 42, "#8a1c2c"), ("Founded in 1864", 115, 5.6, 40, "#8a1c2c"), family=OLDSERIF), "#8f1a2c", "AU", "CONCORDIA UNIVERSITY", 160, side="#a01c3c", family=OLDSERIF, size=13, shadow="#e8c02c")
college("DePaul University", g(path("M-25 -22C-14 -26 14 -26 25 -22C26 0 18 18 0 26C-18 18 -26 0 -25 -22Z", "#1f62a4") + path("M0 16V-14M0 14C-8 12 -14 4 -14 -8C-6 -6 0 2 0 14C0 2 6 -6 14 -8C14 4 8 12 0 14M0 -2C-5 -8 -4 -14 0 -18C4 -14 5 -8 0 -2", "none", stroke=WHITE, sw=2), 38, 82), "#0f5a9c", "AD", "DEPAUL UNIVERSITY", 156, ink="#3a5aa0", family=OLDSERIF, weight="500", size=15)
college("Elmhurst University", shield(40, 82, 54, 64, "#1f5a80") + path("M22 74C34 60 46 80 60 58M20 88C34 74 46 94 60 72M26 102C36 90 46 106 58 88", "none", stroke=WHITE, sw=5), "#1a567c", "EC", "ELMHURST UNIVERSITY", 160, size=11, weight="800")
college("Eastern Illinois University", path("M36 46L58 66H14Z", "#1f7ac0") + path("M20 80V64H25V58H29V62H33V52H39V62H43V58H47V64H53V80Z", WHITE, stroke="#1f7ac0", sw=1.2) + rows(39, ("EASTERN", 93, 13, 50, "#1f62ac"), ("ILLINOIS", 102, 9, 48, "#8a8d94"), ("UNIVERSITY", 110, 6.4, 46, "#1f62ac"), family=OLDSERIF), "#0f66ac", "AE", "EASTERN ILLINOIS UNIVERSITY", 158, family=OLDSERIF, size=11, weight="500", ink="#1f6ab4")
college("Illinois State University", g(cardinal_head("#d8202e", INK, "#f2c62c"), 40, 72, .58) + rows(38, ("ILLINOIS STATE", 104, 8, 52, INK), family=OLDSERIF) + lab(38, 115, "Redbirds", 11, INK, 40, "'Brush Script MT',cursive", "700"), "#e0203c", "AI", "ILLINOIS STATE UNIVERSITY", 152, weight="700")
college("Loyola University Chicago", rows(38, ("LOYOLA", 53, 11, 52, "#8a1c3a"), ("UNIVERSITY CHICAGO", 59, 4.6, 52, "#8a1c3a"), ("Chicago's Jesuit", 122, 6.4, 44, "#8a1c3a"), ("University", 129, 6.4, 28, "#8a1c3a"), family=OLDSERIF) + shield(38, 86, 36, 46, "#a01c44", "#8a1c3a", 1, path("M-18 -20H18V-6H-18Z", "#e8b43c") + rows(0, ("1870", -9, 8, 22, "#8a1c3a")) + path("M-9 14V2L0 -4L9 2V14M-9 6H9", "none", stroke=WHITE, sw=2)), "#a01f4a", "AL", "LOYOLA UNIVERSITY CHICAGO", 158, side="#a01f4a", family=SERIF, weight="500", size=9.6, shadow="#e8c02c")
college("Malcolm X College", ring(38, 82, 26, WHITE, "#d8303c", INK, "MALCOLM X", "COLLEGE", inner=18, size=5.8, rim="#c8202e", spans=(110, 90), body=word("MXC", -23, -9, 46, 18, WHITE, INK, s=4, ew=1)), "#d8353c", "AX", "MALCOLM X COLLEGE", 146, weight="500", size=11)
college("Millikin University", path("M22 76V58H26V54H29V58H33V46H37V42H41V46H45V56H49V50H54V76Z", "#8a93a4") + "".join(rect(x, y, 2.4, 4, WHITE) for x, y in ((25, 62), (35, 52), (41, 52), (35, 62), (41, 62), (50, 58))) + rows(38, ("MILLIKIN", 93, 14, 54, "#1f5a94"), ("UNIVERSITY", 101, 7, 40, "#1f5a94"), ("DECATUR", 109, 5.6, 24, "#1f5a94"), family=OLDSERIF), "#0f5690", "BB", "MILLIKIN UNIVERSITY", 146, weight="500", size=11)
college("Northern Illinois University", path("M20 76C22 62 32 54 44 52L48 42L54 52C62 56 66 62 66 66L56 70C54 74 48 74 44 72L34 78Z", INK) + path("M40 62C46 58 54 60 60 64L52 67C46 66 42 66 40 62ZM26 72C28 66 32 62 36 62L34 72Z", WHITE) + word("NIU", 14, 80, 46, 18, "#d8204c", INK, s=4.8, ew=1.4) + rows(37, ("HUSKIES", 107, 6, 44, INK)), "#e01a4c", "AH", "NORTHERN ILLINOIS UNIVERSITY", 156, weight="900", size=8.6)
college("Northwestern University", word("N", 14, 48, 48, 64, "#3f3594", s=14, ew=0) + g(fit("varsity.cat_profile", 0, 0, h=34, c="#3f3594", mid="#ffffff"), 42, 92), "#40359a", "AN", "NORTHWESTERN UNIVERSITY", 154, weight="700", size=9)
college("Southern Illinois University", rows(42, ("SOUTHERN ILLINOIS", 54, 5, 46, "#8f1a4c"), ("SALUKIS", 64, 11, 54, "#8f1a4c"), family=WIDE) + path("M16 112C18 94 28 86 40 82L38 70L48 80C58 82 66 88 72 98L62 98L58 106L50 100C44 104 44 110 46 114L36 108L32 116L26 108Z", "#8f1a4c") + path("M50 88L58 91L52 94Z", WHITE), "#96184e", "AZ", "SOUTHERN ILLINOIS UNIVERSITY", 144, family=NARROW, weight="800", size=10)
college("University of Illinois Chicago", rect(12, 68, 50, 30, "#143a68") + lab(37, 92, "UIC", 25, "#d8303c", 44, SANS, "900", stroke=WHITE, sw=1.6), "#0f2f5c", "AC", "UNIVERSITY OF ILLINOIS AT CHICAGO", 158, side="#143a68", size=8.4, weight="800", shadow="#d8303c", ink="#1f5aa4")
college("University of Illinois Springfield", path("M37 44V50M34 56C34 50 40 50 40 56ZM20 82C20 62 28 56 37 56S54 62 54 82Z", "#1f62ac", stroke="#1f62ac", sw=1.6) + "".join(path(f"M{37 + x} 80C{37 + x} 70 {37 + x * .7} 62 {37 + x * .3} 58", "none", stroke=WHITE, sw=1.4) for x in (-12, -7, -2.4, 2.4, 7, 12)) + rect(14, 84, 46, 3.4, "#1f62ac") + rows(37, ("UIS", 109, 25, 44, "#1f62ac"), family=OLDSERIF) + rect(14, 113, 46, 2.4, "#1f62ac"), "#0f56a0", "AP", "UNIVERSITY OF ILLINOIS AT SPRINGFIELD", 152, size=8, weight="800", ink="#1f5aa4")
college("University of Notre Dame", circle(37, 80, 25, "#123a6c") + "".join(g(circle(0, -24.6, 1.8, "#123a6c"), 37, 80, 1, rotate=a) for a in range(0, 360, 15)) + ring(37, 80, 23, "#123a6c", "#f2c62c", "#f2c62c", "UNIVERSITY OF", "NOTRE DAME", inner=15.6, size=5.6, spans=(130, 130), body=lab(0, 6, "N", 18, "#123a6c", 15, OLDSERIF, "700") + lab(0, 6, "D", 18, "#123a6c", 12, OLDSERIF, "700", stroke="#f2c62c", sw=.5)), "#0f2f5c", "ND", "UNIVERSITY OF NOTRE DAME", 158, family=SERIF, size=10, shadow="#e8c02c", number="#123a6c")
college("Western Illinois University", word("WIU", 12, 58, 48, 24, "#4a3594", "#f2c62c", s=6, skew=8, ew=1.4) + g(fit("varsity.bulldog_face", 0, 0, h=27).replace("#ffffff", "#f7dc7c"), 44, 92), "#3f3294", "AW", "WESTERN ILLINOIS UNIVERSITY", 152, side="#3f3294", family=OLDSERIF, weight="700", size=11, shadow="#e8c02c")


@illinois("Southern Illinois University Edwardsville")
def siue(k):
    r = "#e8392c"
    base(k, rect(0, 0, 300, 41, r) + rect(0, 122, 300, 30, r) + word("SIUE", 14, 66, 56, 19, "#d8262c", INK, s=4.6, skew=10, ew=1.2) + rows(42, ("COUGARS", 101, 10.4, 54, INK)), slots=False)
    k.over("".join(rect(x - 6, y - 2.8, 12, 5.6, WHITE, rx=2.8) for x in (63, 238) for y in (21, 130)))
    head(k, WHITE, 146, 33, 26, SANS, 150)
    lincoln_small(k, WHITE, 19, 21, 7.6, SANS, ("LAND OF", "LINCOLN"), 36, weight="600")
    k.over(rows(150, ("SOUTHERN ILLINOIS UNIVERSITY", 131.6, 7, 106, WHITE), ("EDWARDSVILLE", 139.6, 7, 54, WHITE)))
    num(k, None, 98, 234)
    pair(k, "AS", r, 272, 46)


@illinois("University of Chicago")
def chicago(k):
    m = "#7f1230"
    base(k, rect(0, 0, 300, 150, k.lin([(0, "#c4bcb0"), (.5, "#e4ded4"), (1, "#c9c0b4")])) + g(path("M-10 60C-30 50 -34 30 -24 14C-40 16 -52 6 -56 -12C-44 -8 -34 -10 -28 -14C-40 -22 -44 -36 -40 -52C-30 -40 -20 -36 -10 -36C-14 -50 -4 -60 10 -58L22 -52L12 -48C14 -40 18 -36 24 -36C40 -38 52 -46 58 -60C64 -40 58 -24 46 -16C54 -14 60 -8 62 0C50 4 44 12 44 20C52 26 54 34 52 42C40 38 32 40 28 48C20 60 4 66 -10 60Z", "#b0a698"), 232, 74, 1.05) + rect(0, 124, 300, 28, m) + shield(36, 82, 46, 56, m, None, 1.6, path("M-14 -18H14V-6H-14Z", WHITE) + fit("medals.spread_eagle", 0, 8, w=30, c=WHITE, dk=m)))
    head(k, m, 90, 23, 16, SERIF, 150, "700")
    k.over(lab(150, 33, "Land of Lincoln", 8, m, 52, SANS, "500", style="italic"))
    low(k, "THE UNIVERSITY OF CHICAGO", WHITE, 154, 137, 10, SANS, 151)
    num(k, None, 78, 226, m)
    pair(k, "UC", m, 268, 44)


@illinois("University of Illinois")
def urbana(k):
    o, n = "#e2582c", "#14305c"
    grey = "#d0d2d6"
    alma = circle(214, 22, 9, grey) + path("M206 18C206 6 222 6 222 18Z", "#bcbfc4") + path("M206 32C190 30 166 32 146 40L132 30L142 48C164 52 184 50 196 54L188 150H246L238 56C250 54 268 60 288 52L300 40L290 40C270 38 240 28 222 32Z", grey) + path("M200 60C206 90 200 120 196 150M212 56C216 90 214 120 214 150M228 58C230 90 234 120 238 150M160 40L176 72M250 44L262 70", "none", stroke="#b4b7bd", sw=1.6)
    base(k, alma + word("I", 17, 60, 30, 42, o, n, s=13, ew=1.8))
    head(k, o, 104, 30, 21, SANS, 151, "800")
    lincoln_small(k, n, 16, 18, 6, SANS, w=30)
    low(k, "UNIVERSITY OF ILLINOIS", n, 132, 138, 11, SANS, 150, "800")
    num(k, None, 74, 224, n)
    pair(k, "AA", n, 275, 54, 32)


# ------------------------------------------------------------------ Pan-Hellenic council

def council(design, art, letters, hd, tagc, chars=None, wash=None, ink=INK, side=INK, edge=None, more=None, at=(92, 234), px=277, **sx):
    @illinois(design)
    def paint(k):
        base(k, rect(0, 0, 300, 150, k.lin([(0, wash), (.14, wash), (.6, "#ffffff"), (1, "#ffffff")])) if wash else "")
        k.add(art(k) if callable(art) else art)
        head(k, hd, 154, 31, 25, "Copperplate,'Copperplate Gothic Bold',Georgia,serif", 152, "900", edge=edge, sw=.9)
        low(k, "LAND OF LINCOLN", tagc, 118, 139, 11, "Copperplate,'Copperplate Gothic Bold',Georgia,serif", 152, "900")
        num(k, chars, *at, ink)
        pair(k, letters, side, px, **{"y": 46, **sx})
        if more:
            more(k)
    return paint


council("Alpha Kappa Alpha", fit("greek.ivy", 48, 84, h=80, green="#1f9a64", pearl="#ffffff", rim="#1f9a64"), "AK", "#1f9a64", "#1f9a64", at=(98, 238))
council("Alpha Phi Alpha", lambda k: ring(46, 82, 38, WHITE, WHITE, INK, "ALPHA PHI ALPHA FRATERNITY, INC.", "1906", inner=28, size=6, rim=INK, spans=(230, 36), body=g(greek.alpha_crest(k), 0, 2, .62)), "PA", "#c49a1c", "#a8841c", wash="#dcc074", edge=INK, at=(98, 238))
council("Delta Sigma Theta", fit("greek.delta_crest", 44, 80, h=94, c="#c8283c"), "DS", "#c8283c", "#c8283c", at=(92, 234), edge="#5a0f18")
council("Iota Phi Theta", ring(46, 80, 34, WHITE, WHITE, "#4a2a1c", "IOTA PHI THETA FRATERNITY, INC.", "1963", inner=24, size=5.6, rim="#4a2a1c", spans=(230, 40), body=shield(0, 0, 28, 34, "#5a3420", "#c9a03c", 1.4, rows(0, ("ΙΦΘ", 3, 11, 20, "#e8c86c"), family=OLDSERIF))), "IPT", "#5a3420", "#4a2a1c", wash="#f2c23c", ink="#4a2a1c", side="#4a2a1c", h=20, gap=4, weight="800", at=(92, 238), more=lambda k: k.over("".join(star(x, y, 4, "#4a2a1c") for x, y in ((269, 122), (277, 118), (285, 122), (273, 130), (281, 130)))))
council("Kappa Alpha Psi", fit("greek.kappa_crest", 46, 76, h=66) + rows(46, ("KAPPA ALPHA PSI FRATERNITY INC.", 118, 5.4, 80, INK)), "KA", WHITE, INK, wash="#e2484a", edge=INK, at=(98, 238), more=lambda k: k.over(lab(270, 139, "ΦΝΠ", 13, "#d8262e", 36, OLDSERIF, "700")))
council("Omega Psi Phi", fit("greek.omega_crest", 45, 92, h=96, letters=False), "QU", WHITE, "#7a3a94", wash="#8f3f9c", edge="#4a1f5c", at=(92, 234))
council("Phi Beta Sigma", ring(38, 80, 29, "#2a72b8", WHITE, WHITE, "PHI BETA SIGMA FRATERNITY", "INC.", inner=21, size=5, rim="#2a72b8", spans=(230, 36), body=fit("greek.sigma_crest", 0, 0, h=34)), "PB", "#1f4f9c", "#1f4f9c", wash="#8a9cd0", edge=INK, ink="#1f5aac", side="#1f5aac", weight="800", h=32, at=(78, 248))


def rho(k):
    b, y = "#1f4fa4", "#f2c62c"
    return (path("M16 58C8 76 14 104 40 116C66 104 72 76 64 58L56 66C60 82 54 98 40 106C26 98 20 82 24 66Z", b) + shield(40, 78, 36, 44, WHITE, b, 2, path("M-18 -4H18M0 -20V20", "none", stroke=b, sw=2) + path("M-14 -16L-6 -8M-6 -16L-14 -8", "none", stroke="#c8202e", sw=2.4) + star(9, 10, 5, y)) + circle(40, 50, 5, "#c8202e") + rows(18, ("Σ", 88, 12, 9, INK), family=OLDSERIF) + rows(40, ("Γ", 94, 12, 8, INK), family=OLDSERIF) + rows(62, ("Ρ", 88, 12, 8, INK), family=OLDSERIF) +
            rows(46, ("Sigma Gamma Rho Sorority, Inc.", 39, 5, 66, INK), ("Greater Service, Greater Progress", 124, 5, 68, INK)))


council("Sigma Gamma Rho", rho, "SR", "#1f4fa4", "#1f4fa4", wash="#f7c81c", at=(92, 234))
council("Zeta Phi Beta", fit("greek.zeta_crest", 40, 82, h=78, c="#1f5aac"), "ZP", WHITE, "#2a62ac", wash="#4a66b4", edge=INK, at=(82, 232))
