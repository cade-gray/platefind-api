"""Louisiana's high school plates and its sorority and fraternity plates. See
la.py for the frame; mascots and crests are generic drawings in the school's
colours (mascots.py, varsity.py, greek.py), never the school's own artwork."""

import emblems as em
import greek as gr
import insignia as ins
import mascots as mm
import motifs as m
import varsity as v
from kit import CONDENSED, OLDSERIF, SANS, circle, g, path, rect, star
from la import NAVY, code, fleur, la, num, rim, script, slots, sticker, words
from la_college import PALE, SLABF, bands, ring_words
from la_special import BLK, CURSIVE, inside
from lettering import lab

ORANGE_RED = "#c0561f"
BRUSH2 = "'Brush Script MT','Segoe Script',cursive"


def school(design, cd, cx, x0, x1, n=4, face=PALE, head=None, top=None, low=None, edge=NAVY, digits=NAVY, cfill=None, cw=20, ctop=40, cbot=112, cfam=SANS, cweight="700", y=45, h=62,
           hole=("#fdfdfe", "#a9adb8"), mark=False, light=None):
    """A school plate: ground and colour bands, `head` the script's colour,
    the three-letter code, the serial; the decorated function adds the rest."""
    def deco(fn):
        @la(design)
        def draw(k):
            bands(k, face, top, low)
            if edge:
                rim(k, edge, 1.8)
            if head:
                script(k, head, *((None, None, 1) if not top else (150, 31, .86)), sw=3.3 if not top else 3)
            slots(k, *hole)
            fn(k)
            if cd:
                code(k, cd, cx, cw, ctop, cbot, cfill or digits, cweight, 4, cfam)
            if n:
                num(k, n, x0, x1, y, h, digits, light=light)
            if mark:
                sticker(k)
        return draw
    return deco


def shadow(k, x, y, t, size, fill, w, family, weight, dx=.9, c=BLK):
    k.over(lab(x + dx, y + dx, t, size, c, w, family, weight), lab(x, y, t, size, fill, w, family, weight))


@school("Acadiana High School", "UAC", 109, 131, 274, top=(35, "#14553c"), low=(118, "#14553c"), edge="#14553c", digits=BLK, cfill="#14553c", cfam=SLABF, cweight="800", cw=16, ctop=44, cbot=105, hole=(BLK, "#4a5a50"))
def acadiana(k):
    gd, gn = "#d9a85a", "#14553c"
    k.add(g(ram_side(gd, gn), 9, 38, 1.0))
    k.over(lab(148, 30, "LOUISIANA", 21, gd, 152, SLABF, "900"), lab(149, 131, "ACADIANA HIGH SCHOOL", 11, gd, 175, SLABF, "900"), lab(147, 142, "GO RAMS!", 11, gd, 69, SLABF, "900"))


def ram_side(horn="#d9a85a", body="#14553c", w="#f4f4f2"):
    """A charging ram's head in profile, facing right, neck streaming back; 90
    wide, 66 tall."""
    d = "M0 22 C16 16 30 10 40 10 C46 0 66 -4 78 6 C86 14 86 26 82 34 L80 44 L74 54 C72 62 62 62 60 54 C56 50 50 50 47 42 C36 38 18 30 0 22 Z"
    out = path(d, horn, stroke=horn, sw=5, join="round") + path(d, body, stroke=body, sw=1)
    out += path("M58 50 C60 46 64 44 68 45 L74 40 C74 50 72 58 66 58 C61 58 58 55 58 50 Z", w) + circle(66.4, 55, 1, body) + circle(71, 53, .9, body) + path("M74 28 L79 32 L75 34 Z", w)
    return out + path("M56 40 C40 38 36 22 44 10 C52 -2 72 -2 78 10 C82 20 74 30 64 28 C56 26 56 16 63 15 C67 15 69 19 66 21 C70 22 73 18 71 13 C67 6 54 8 51 18 C48 28 52 34 58 36 Z", horn, stroke=body, sw=1.3)


@school("Archbishop Chapelle High", "UCP", 97, 116, 276, digits="#1b6a4a", edge="#1b6a4a", cfam=OLDSERIF, cweight="500", cw=17, ctop=42, cbot=96, y=43, h=56)
def chapelle(k):
    gn, w = "#2c8a60", "#eef0f2"
    inside(k, path("M0 0 L68 0 L56 12 L56 60 C40 34 20 30 0 34 Z", gn) + path("M60 100 L76 86 L76 92 L90 107 L300 107 L300 150 L0 150 L0 118 Z", "#1b6a4a"))
    slots(k)
    k.over(lab(151, 28, "LOUISIANA", 18, "#1b6a4a", 158, SLABF, "900"))
    k.add(circle(35, 72, 37, w, opacity=.0) if False else path("M-2 40 C20 28 54 30 70 44 L74 74 L68 100 C50 116 16 116 -2 104 Z", w))
    # a bishop's hat and tassels over a shield, on scrolls
    k.add(path("M4 46 L10 38 C26 32 46 32 60 40 L64 48 L58 46 C44 40 24 40 10 46 Z", w, stroke=gn, sw=1.1), lab(34, 42.6, "CHAPELLE", 6.4, gn, 34, OLDSERIF, "700"), path("M60 44 C70 48 74 60 72 72 L66 70 C66 60 64 54 58 50 Z", w, stroke=gn, sw=1),
          em.ellipse(34, 50, 9, 2.4, gn), path("M27 50 L29 45 L39 45 L41 50 Z", gn), path("M25 51 C14 54 10 58 10 66 M43 51 C54 54 58 58 58 66", "none", stroke=gn, sw=1), "".join(path(f"M{x} 66 l6 18 l-12 0 Z", gn, stroke=w, sw=.5) + path(f"M{x - 4} 78 l8 0 M{x - 2} 72 l4 0", "none", stroke=w, sw=.8) for x in (10, 58)),
          path("M18 56 C24 58 30 57 34 54 C38 57 44 58 50 56 L50 76 C48 88 40 92 34 96 C28 92 20 88 18 76 Z", w, stroke=gn, sw=1.6), path("M18 74 L34 64 L50 74 M18 81 L34 71 L50 81", "none", stroke=gn, sw=1.6), path("M34 56 L34 66 M29 60 L39 60", "none", stroke=gn, sw=1.6), circle(27, 86, 1.6, gn), circle(41, 86, 1.6, gn),
          path("M4 96 C20 106 48 106 64 96 L62 104 C46 113 22 113 6 104 Z", w, stroke=gn, sw=1), ins.arc_text("DEUS PROVIDEBIT", 62, 180, 5.6, gn, span=46, inside=True, cx=34, cy=43))
    k.over(lab(153, 125, "CHAPELLE", 17, w, 126, SLABF, "900"), lab(147, 133.6, "CHIPMUNKS", 7, w, 78, SANS, "900"))


@school("Archbishop Rummel High School", "UAR", 104, 130, 274, top=(37, "#cf2f3e", ("#8ac0e4", 37, 3)), low=(118, "#cf2f3e", ("#8ac0e4", 115, 3)), edge="#cf2f3e", digits="#cf2f3e", cfill="#8ab4dc", cfam=OLDSERIF, cw=15, ctop=54, cbot=98, hole=("#8a9094", "#6a4a50"))
def rummel(k):
    k.over(lab(152, 31, "LOUISIANA", 22, "#f8f6f8", 130, OLDSERIF, "500"))
    k.add(v.word("R", 18, 48, 72, 55, "#cf2f3e", "#7ab2e0", s=15, ew=2.6))
    from la_special import caps_words
    caps_words(k, "Archbishop Rummel", 75, 139, 151, 17, 13, "#f8f6f8", weight="600")


@school("Archbishop Shaw High School", "UEC", 88, 109, 255, face="#dcdedf", head="#f2f4f2", top=(33, "#144a38"), low=(116, "#144a38"), edge="#144a38", digits="#144a38", cw=16, ctop=42, cbot=108, cfam="Optima,'Gill Sans',Candara,sans-serif", cweight="600", hole=(BLK, "#4a5a50"))
def shaw(k):
    gn, gy = "#14513c", "#a9b0b2"
    s = "M24 50 L36 32 C44 32 52 34 58 32 C60 38 58 42 55 44 C54 40 50 39 46 40 L40 46 L56 46 L64 56 L64 84 L48 102 L22 102 L10 90 L12 78 L30 78 L30 86 L38 86 L38 74 L28 74 L18 62 L20 52 Z"
    eagle = "M22 50 C20 36 26 24 40 24 C50 23 58 28 60 36 C54 33 48 33 42 35 C46 37 42 41 36 41 C32 44 26 46 22 50 Z"
    k.add(path(s + " " + eagle, gy, stroke=gy, sw=9, join="round"), path(s, gn, stroke=BLK, sw=2.4, join="round"), path(eagle, "#f4f5f6", stroke=BLK, sw=1.6, join="round"), path("M58 32 C64 34 64 44 57 46 C58 42 56 39 52 38 C48 37 46 38 43 40 C46 34 52 32 58 32 Z", gn, stroke=BLK, sw=1.3), circle(48, 32, 1.1, BLK), path("M26 42 L32 36 M30 40 L36 36", "none", stroke=BLK, sw=.8))
    k.over(lab(150, 135, "Archbishop Shaw High School", 14.6, "#e6ebe8", 151, OLDSERIF, "500"))


@school("Brother Martin High School", "UBM", 85, 115, 260, head="#b8343a", edge="#8a9cc4", digits="#3f527c", mark=True, cw=23, ctop=44, cbot=108, face="#eceef8")
def brother_martin(k):
    o, r = "#f0a23c", "#c2442c"
    k.add(path("M12 45 C18 50 26 48 39 43 C52 48 60 50 66 45 L66 72 C66 88 52 96 39 103 C26 96 12 88 12 72 Z", o, stroke=r, sw=1.4), rect(36, 50, 6, 46, r), rect(17, 60, 43, 6, r))
    words(k, "BROTHER MARTIN HIGH SCHOOL", 224, 14, 127, 132, "#4a5470", SANS, "500")


@school("C.E. Byrd High School", "UBH", 103, 134, 282, top=(33, "#33225c"), low=(120, "#33225c"), edge="#33225c", digits="#33225c", cw=17, ctop=46, cbot=112)
def byrd(k):
    y = "#f2df3a"
    k.over(lab(148, 30, "Louisiana", 24, y, 92, BRUSH2, "400"), lab(146, 137, "C E Byrd High School", 16, y, 158, "'Souvenir','Cooper Black',Georgia,serif", "600"), lab(40, 116.6, "City of Byrd", 9, "#2a2140", 54, "Futura,'Century Gothic',sans-serif", "500"))
    k.add(g(mm.stinger("#f0d63a", "#2c1d55"), 24, 38, .92))


@school("Caddo Parish Magnet High School", "UCM", 107, 135, 280, top=(29, "#d0404a"), low=(119, "#d0404a"), edge="#d0404a", digits="#3f4246", cw=20, ctop=38, cbot=110, hole=("#8a6a70", "#6a3a40"))
def caddo_magnet(k):
    r, y = "#d0303c", "#f4c83a"
    k.over(lab(145, 24.6, "Louisiana", 24, y, 107, BRUSH2, "400"), lab(148, 137, "CADDO PARISH MAGNET HIGH", 15, y, 152, "Impact,'Arial Narrow',sans-serif", "500"))
    k.add(v.word("M", 17, 56, 68, 44, r, r, s=15, ew=1.2), path("M16 55 C18 46 25 44 27 38 C42 32 62 32 77 38 C79 44 86 46 88 55 L78 55 C72 50 32 50 26 55 Z", r))
    k.over(ins.arc_text("MAGNET", 76, 0, 11, y, span=31, cx=52, cy=122.4, family="Impact,'Arial Black',sans-serif", weight="700"))
    # a white stallion rearing before the letter
    k.add(path("M53 56 C48 54 45 58 46 62 L43 68 L46 70 L50 67 C49 73 46 78 46 84 L42 92 L38 104 L41 105 L47 93 L51 88 L55 91 L51 99 L54 108 L57 107 L55 100 L61 92 L63 84 L70 92 L74 105 L77 104 L75 92 L68 80 C68 74 64 70 60 67 C61 62 60 58 57 56 L56 52 Z", "#f8f8f8", stroke=BLK, sw=1, join="round"),
          path("M56 53 C62 55 65 62 63 70 C61 64 59 60 55 57 Z M67 78 C73 74 76 78 76 84 C73 81 71 82 69 83 Z", BLK), circle(50, 60, .8, BLK), path("M52 70 C54 76 53 82 50 87", "none", stroke="#b9bcc4", sw=1))


@school("Capitol High School", "UCL", 92, 135, 279, top=(26, "#d11f2c"), low=(120, "#d11f2c"), edge="#d11f2c", digits="#c4202c", cw=18, ctop=40, cbot=116, hole=(BLK, "#6a2028"))
def capitol(k):
    r, o = "#8e1c22", "#e8952a"
    k.over(lab(150, 23, "Louisiana", 21, "#f8f4f4", 100, BRUSH2, "400"), lab(150, 131, "LION PRIDE", 8.6, "#f4e8e8", 54, OLDSERIF, "500"), lab(150, 141, "FOREVER BLEED RED AND GOLD", 9, "#f4e8e8", 150, OLDSERIF, "500"))
    k.add(path("M22 104 L22 62 C22 48 32 42 44 42 L56 42 L56 104 Z", r, stroke=BLK, sw=1.6), path("M24 102 L24 62 C24 50 33 44.6 44 44.6 L53.6 44.6", "none", stroke=o, sw=1.3), path("M52 48 C54 40 50 36 40 36 C38 36 37 34 34 33", "none", stroke=BLK, sw=4.6, cap="round"), path("M52 48 C54 40 50 36 40 36", "none", stroke=o, sw=3, cap="round"), path("M36 36 C32 38 28 34 31 30 C34 28 38 31 37 34 Z", BLK))
    k.add(g(mm.lion_face("#e8952a", "#f2b34a", BLK, "#f6e2b8"), 42, 72, .37))
    shadow(k, 43, 104, "CAPITOL", 11, o, 42, SLABF, "900")
    shadow(k, 43, 116, "HIGH", 14, r, 44, SLABF, "900")


@school("Captain Shreve High School", "UCS", 99, 131, 278, head=ORANGE_RED, edge="#6a6d6a", digits="#55573a", mark=True, cw=22, ctop=44, cbot=108, cfill="#4a4c40")
def captain_shreve(k):
    k.add(g(mm.gator_upright("#56702a", "#2f4014", "#e6c23a"), 9, 30, .87))
    words(k, "CAPTAIN SHREVE HIGH SCHOOL", 229, 13.6, 129, 122, "#b8562a", OLDSERIF, "600")


@school("Carencro High School", "UCH", 124, 158, 266, 3, head=ORANGE_RED, edge="#5a6a9c", digits="#3a4a86", mark=True, cw=23, ctop=42, cbot=106)
def carencro(k):
    y, n = "#d2a21f", "#46506e"
    k.add(rect(17, 97, 94, 25, n), g(path("M12 71 C18 66 22 58 28 52 C42 40 78 40 98 58 L88 66 C74 54 48 54 38 66 C32 76 40 86 54 92 C72 98 88 92 94 80 L106 80 C102 96 84 106 62 106 C40 104 26 92 22 80 C18 76 14 74 12 71 Z", y, stroke=PALE, sw=2.6), 1, 4, .96, sy=.92))
    k.over(lab(64, 119, "BEARS", 24, y, 86, SLABF, "900"))
    words(k, "Carencro High School", 132, 16.5, 128, 180, "#2c3a5e", CONDENSED, "800")


@school("Catholic High School", "USV", 109, 133, 284, head="#a5303c", edge="#3a4a80", digits="#2c4a96", cw=23, ctop=42, cbot=106, face="#e6eaee")
def catholic(k):
    o, dk = "#d8703a", "#2a1c14"
    k.add(star(48, 75, 38, o, .78, points=24), circle(48, 75, 28.4, "#f2f2ee", stroke=dk, sw=1.1), circle(48, 75, 17.6, "none"))
    k.add(g(v.bear_face("#7a4e2c", "#c89a6a", "#4a2418"), 48, 76, .42), ring_words(48, 75, 28.4, "C·B·S", "BATON ROUGE", dk, 21, 56, 122, SANS, "800", .76))
    words(k, "Catholic High School", 216, 19, 127.4, 151, "#2c4a96", OLDSERIF)


@school("Deridder High School", "UDH", 100, 135, 280, top=(35, "#4f608e"), edge="#5a6a94", digits="#55575a", cfill="#4a4c50", cw=20, ctop=42, cbot=118, face="#f2f4fa", hole=("#6a7490", "#4a5474"))
def deridder(k):
    c, w = "#4f608e", "#f2f4fa"
    k.over(lab(148, 30, "Louisiana", 27, "#f6f8fc", 138, OLDSERIF, "700"), lab(151, 139, "DHS DRAGONS", 20, c, 135, OLDSERIF, "700"))
    k.add(path("M8 58 L14 50 C32 38 62 38 80 50 L87 58 L80 60 L76 56 C60 46 34 46 18 56 L15 61 Z", c), ins.arc_text("DERIDDER HIGH SCHOOL", 62, 0, 6, w, span=58, cx=47, cy=108), lab(47, 56, "DRAGONS", 4.8, c, 24))
    leaf = "".join(g(path("M0 0 C-6 -2 -8 -8 -5 -13 C-3 -8 1 -8 1 -13 C6 -10 6 -3 0 0 Z", w, stroke=c, sw=.8), 47 + s * x, y, s * f, sy=f, rotate=s * a) for x, y, f, a in ((16, 74, 1, -30), (19, 82, 1, -70), (20, 91, 1, -90), (18, 100, 1, -120), (13, 67, .9, -10)) for s in (1, -1))
    k.add(leaf, path("M40 66 C38 62 42 58 47 60 C50 56 55 58 54 63 L58 62 L55 67 Z", w, stroke=c, sw=.9), path("M32 70 L62 70 C63 86 58 96 47 103 C36 96 31 86 32 70 Z", c, stroke=w, sw=1.4), path("M47 70 L47 103 M32.4 84 L61.6 84", "none", stroke=w, sw=2.4), star(39.6, 77, 4, w), rect(51, 73, 7, 6, w), path("M37 90 L43 90 L42 96 L39 94 Z", w), path("M51 88 L57 88 L54 95 Z", w),
          path("M22 104 C38 112 56 112 72 104 L76 110 L70 113 C54 120 40 120 24 113 L18 110 Z", c), ins.arc_text("TODAY • TOMORROW", 47.6, 180, 4.6, w, span=44, inside=True, cx=47, cy=65.2))


@school("George Washington Carver", "UCR", 82, 133, 279, head="#1f8a3e", edge="#c4242e", digits="#d0242e", cw=23, ctop=40, cbot=112, face="#e2e6ea", hole=(BLK, "#4a4c54"))
def carver(k):
    r = "#c4242e"
    k.add(g(ram_front(r, "#e2e6ea"), 38, 66, 1))
    k.over(lab(38, 108, "CARVER", 10, r, 42, SANS, "900"), lab(38, 118.6, "RAMS", 13, r, 42, SANS, "900"))
    k.add(rect(20, 126, 262, 13, r), rect(20, 128.6, 262, 7.8, "#1f8a3e"))
    slots(k, BLK, "#4a4c54", top=-20)
    k.over(lab(148, 135.2, "G.W. CARVER HIGH SCHOOL", 7.6, "#eef0f0", 150, SANS, "800"))


def ram_front(c="#c4242e", w="#e2e6ea"):
    """A ram's face from the front in line, horns curling to each side; 50 wide,
    60 tall, round the origin."""
    # half a face: brow, cheek and muzzle, then the horn that curls round the ear
    half = path("M0 -24 C6 -25 11 -22 12 -15 L12 -3 C12 6 8 12 7.6 18 C7 25 4 28 0 28", w, stroke=c, sw=1.7, join="round")
    half += path("M3 -23 C10 -33 27 -29 28 -11 C29 5 20 16 11 13 C17 9 21 1 19 -6 C17 -13 11 -13 9 -8 C7 -14 5 -18 3 -23 Z", w, stroke=c, sw=1.7, join="round")
    half += path("M13 -28 L11 -16 M21 -25.6 L15.6 -14.4 M26.6 -18 L18.6 -10 M28 -8 L19.8 -5 M26 2 L18.6 1.6 M20.6 9.4 L15.6 6.6", "none", stroke=c, sw=1.3)
    half += path("M10 -7 L3 -3.4 L4 -1 C7 0 9.6 -2 10 -7 Z", c) + path("M0 13 L5 12 L3.4 16.4 L0 18 Z", c) + path("M0 18 L0 21 C2 23 4 22.6 5.4 20.6 M2 -20 C1 -14 3 -10 2 -5 M5 4 C3 8 4 10 3 12 M2 25 L3 32 L0 34", "none", stroke=c, sw=1.2)
    return half + g(half, 0, 0, -1, sy=1)


@school("Holy Cross School", "UHS", 97, 119, 269, face="#dcdce8", head="#e6e6ee", top=(33, "#1c2450", ("#b89a5e", 35, 1.4)), low=(118, "#1c2450", ("#b89a5e", 114.6, 1.4)), edge="#1c2450", digits="#1c2450", cfill="#b89a5e", cfam=OLDSERIF, cweight="500", cw=15, ctop=48, cbot=106)
def holy_cross(k):
    n, gd = "#1c2450", "#b89a5e"
    k.add(v.word("C", 15, 54, 56, 40, gd, "#dcdce8", s=10, ew=1.2, edge2=n, ew2=.7), v.word("H", 25, 44, 40, 60, n, "#dcdce8", s=10, ew=1.2, edge2=n, ew2=.7), path("M64 64 L70 60 L70 66 L60 66 Z", gd), rect(16.4, 66, 9.4, 18, gd))
    k.over(lab(154, 131, "HOLY CROSS SCHOOL", 13, "#e6e6ee", 142, OLDSERIF, "500"), lab(154, 140.6, "• EST. 1849 •", 7.4, "#e6e6ee", 50, OLDSERIF, "500"))


@school("JC Christian", "UJC", 91, 114, 264, face="#dcdde4", edge="#26305c", digits="#26305c", cfam=OLDSERIF, cw=17, ctop=44, cbot=118)
def jc_christian(k):
    r, n = "#c0242e", "#26305c"
    k.over(lab(143, 34, "LOUISIANA", 22, r, 148, OLDSERIF, "500", style="italic"))
    k.add(v.word("J", 14, 48, 24, 28, r, n, s=8, ew=1.3), v.word("C", 40, 59, 30, 30, n, r, s=8.4, ew=1.3))
    k.over(lab(41, 104, "CHRISTIAN", 13, r, 60, SLABF, "900", stroke=n, sw=2), lab(41, 104, "CHRISTIAN", 13, r, 60, SLABF, "900"), lab(146, 137, "2012 NATIONAL CHAMPIONS", 13.6, n, 113, OLDSERIF, "700"))
    k.add(fleur(78, 131, 21, BLK), fleur(214, 131, 21, BLK), rect(252, 113, 38, 27, "none", 1.4, stroke="#b9bcc6", sw=.7))


@school("Jesuit High School", "UJS", 111, 134, 284, face="#d6d6ea", head="#dcdcec", top=(36, "#26269a"), low=(114, "#26269a"), edge="#26269a", digits="#24248a", cw=15, ctop=42, cbot=108, cfam="Optima,'Gill Sans',Candara,sans-serif")
def jesuit(k):
    k.add(v.word("J", 14, 30, 58, 92, "#26269a", "#dcdcec", s=17, ew=2.4, edge2="#26269a", ew2=2))
    k.over(lab(152, 134.6, "Jesuit High School", 18, "#dcdcec", 142, OLDSERIF, "500"))


@school("Louisiana School for Math, Science, and the Arts", "UMA", 96, 114, 262, face="#dcdae8", head="#a51d2a", edge="#26285c", digits="#26285c", cfill="#3a3a4c", cfam=OLDSERIF, cweight="400", cw=18, ctop=46, cbot=106, mark=True)
def lsmsa(k):
    n, gd, gn = "#1f2550", "#c9a05a", "#2a5a4c"
    k.add(em.laurel(38, 78, 25, gn, "#173a30", 118, 206, 8, 1.1), em.laurel(38, 78, 25, gn, "#173a30", 62, -26, 8, 1.1), g(sh_eagle(), 38, 46, 1), path("M16 60 C24 62 32 60 38 57 C44 60 52 62 60 60 C58 82 50 90 38 96 C26 90 18 82 16 60 Z", n, stroke=gd, sw=2), path("M38 78 L38 96 M38 78 L17 64 M38 78 L59 64", "none", stroke=gd, sw=1.6),
          lab(27, 78, "π", 14, gd, None, OLDSERIF, "700"), circle(49, 73, 1.4, "#eef0f4"), *(em.ellipse(49, 73, 6, 2.2, "none", stroke="#eef0f4", sw=.7, rotate=a) for a in (0, 60, 120)), path("M35 84 C35 91 41 91 41 84 M36.4 84 L36.4 89 M39.6 84 L39.6 89", "none", stroke=gd, sw=1.2),
          path("M14 96 C28 106 48 106 62 96 L66 104 C50 114 26 114 10 104 Z", n), ins.arc_text("LOUISIANA SCHOOL", 43.4, 180, 5, gd, span=56, inside=True, cx=38, cy=62.7))
    k.add(rect(10, 124.6, 60, 1.6, gd), rect(230, 124.6, 18, 1.6, gd))
    k.over(lab(148, 125, "Louisiana School", 19, BLK, 160, OLDSERIF, "500"), lab(148, 137, "for Math, Science, and the Arts", 12, BLK, 157, OLDSERIF, "500"))


def sh_eagle(b="#6a3424", beak="#e6c86a", dk="#1f1512"):
    """An eagle's head and neck in profile, facing right; 22 wide, 24 tall."""
    return path("M-9 14 C-11 4 -8 -8 0 -10 C6 -11 10 -7 9 -3 C7 0 8 3 9 8 L8 13 L5 11 L3 15 L0 12 L-3 15 L-5 12 Z", b, stroke=dk, sw=.8, join="round") + path("M7 -8 C12 -9 14 -5 12 0 C10 -3 8 -3 6 -3 Z", beak, stroke=dk, sw=.7) + circle(4, -6, 1.1, "#f6f0e0", stroke=dk, sw=.6)


@school("McDonogh High School", "UMC", 114, 134, 279, edge="#c4243a", digits="#c4243a", cw=17, ctop=42, cbot=106, face="#e4e8ee", hole=(BLK, "#4a4c54"))
def mcdonogh(k):
    r = "#c4243a"
    k.over(lab(150, 30, "Louisiana", 26, r, 134, "'Cooper Black','Souvenir',Georgia,serif", "700", style="italic"))
    k.add(g(mm.eagle_strike("#c4242e", "#5a0f16", "#f2f2f2", "#e8c23a"), 12, 34, .92))
    shadow(k, 58, 114, "35", 19, "#c4242e", 21, SLABF, "900", .8, "#5a0f16")
    k.over(lab(143, 129, "A Choice, Not an Echo", 8, r, 91, OLDSERIF, "700"), lab(149, 137.4, "McDonogh 35 Senior High School", 8, r, 139, OLDSERIF, "700"))


@school("McKinley Senior High School", "UMK", 102, 133, 286, face="#d5d9e4", top=(37, "#2f4a92"), low=(130, "#2f4a92"), edge="#26366e", digits="#1d1d22", cw=18, ctop=46, cbot=112, hole=("#d5d9e4", "#6a7aa0"))
def mckinley(k):
    b = "#2a4590"
    k.over(lab(148, 32, "Louisiana", 27, "#dfe4f0", 126, CURSIVE, "700"))
    k.add(v.word("M", 13, 60, 72, 52, b, "#d5d9e4", s=16, ew=1.4, edge2=b, ew2=1.2), g(v.panther_face(BLK, "#d9dce4", "#d9dce4", "#d9dce4"), 48, 84, .3))
    k.over(lab(194, 124, "McKinley Senior High School", 10.6, "#2a3a70", 190, OLDSERIF, "600"), lab(151, 141.6, "PANTHER PRIDE", 13.6, "#dfe4f0", 153, OLDSERIF, "600"))


@school("Northwood High School", "UNF", 85, 128, 278, top=(29, "#d4662a"), low=(112, "#d4662a"), edge="#d4662a", digits=BLK, cw=15, ctop=34, cbot=92, face="#e9e9f0", y=40, h=58)
def northwood(k):
    o = "#d4662a"
    k.over(lab(149, 24.6, "Louisiana", 23, BLK, 107, BRUSH2, "400"), lab(149, 130, "Northwood High School", 16, BLK, 140, CURSIVE, "600"), lab(42, 105, "PROTECT THE NEST", 6.6, BLK, 69, SANS, "800"))
    k.add(v.word("N", 11, 42, 52, 48, o, BLK, s=13, ew=1.3), g(v.eagle_head(BLK, "#f2f2f4", "#a9b0ba", "#8a919c"), 34, 66, -.5, sy=.5))


@school("St. Augustine High School", "UAS", 107, 133, 274, face="#e4e9ee", head="#a5303c", edge="#33428a", digits="#2c4a96", mark=True, cw=19, ctop=42, cbot=106)
def st_augustine(k):
    y, p = "#ecd23a", "#5a3f7a"
    # an A straddling a wide angular S, its lower stroke passing in front
    s1 = "M84 66 L84 58 L22 58 L13 66 L22 74 L74 74 L82 82 L74 90 L10 90 L10 82"
    legs = "M24 100 L46 38 L52 38 L74 100"
    feet = "M13 101 L35 101 M63 101 L85 101 M36 35 L62 35"
    for d in (s1, feet, legs):
        k.add(path(d, "none", stroke=p, sw=9.4, cap="square" if d == feet else "butt", join="miter"))
        k.add(path(d, "none", stroke=y, sw=6.8, cap="square" if d == feet else "butt", join="miter"))
    k.add(path("M50 74 L74 74 L82 82 L74 90 L42 90", "none", stroke=p, sw=9.4), path("M49 74 L74 74 L82 82 L74 90 L41 90", "none", stroke=y, sw=6.8))
    k.add(g(mm.plume_helm("#6a4590", "#e8cf4a", "#2f1f4a"), 34, 80, .7))
    words(k, "ST. AUGUSTINE HIGH SCHOOL", 154, 18, 133, 144, "#26347a", CONDENSED, "800")


@school("St. Edmund Catholic School", "UEH", 102, 126, 272, face="#d9cfc2", top=(34, "#26459c"), low=(120, "#26459c"), edge="#26459c", digits="#2a2624", cfill="#1f1b1a", cweight="900", cw=20, ctop=42, cbot=104, y=42, h=60)
def st_edmund(k):
    b, dk = "#2f55a8", "#1c1a1e"
    k.over(lab(148, 29, "LOUISIANA", 22, "#f2f2f6", 138, SLABF, "900"), lab(196, 113, "ST. EDMUND CATHOLIC SCHOOL Est: 1911", 7.6, "#2a3f86", 143, SANS, "800"), lab(149, 136.6, "Home of the Fighting Blue Jays", 13.4, "#eceef6", 154, SANS, "500", style="italic"))
    wing = "".join(path(d, w_, stroke=dk, sw=.9) for d, w_ in (("M22 48 C18 54 16 60 20 68 L30 66 C28 58 24 54 22 48 Z", dk), ("M18 66 C14 72 16 78 20 82 L32 78 L30 68 Z", "#f2f0ea"), ("M18 80 C14 86 18 92 24 95 L34 90 L32 78 Z", "#f2f0ea"), ("M22 93 C20 98 26 102 32 101 L36 94 L33 88 Z", "#f2f0ea")))
    k.add(wing, g(wing, 88, 0, -1, sy=1), path("M28 68 C36 72 52 72 60 68 C61 88 54 96 44 105 C34 96 27 88 28 68 Z", "#8ab0da", stroke=dk, sw=1), path("M28.6 74 L44 98 L44 105 C34 96 28 88 28.6 74 Z", b), path("M29 73 L44 100 L59 73 L55 71.6 L44 91 L33 71.6 Z", "#f2f0ea", stroke=dk, sw=.6), path("M41 74 L47 74 L46 84 L44 88 L42 84 Z", "#e8c83a", stroke=dk, sw=.5),
          path("M24 58 C36 68 52 68 64 58 L62 68 C52 74 36 74 26 68 Z", "#f2f0ea", stroke=dk, sw=.9), ins.arc_text("ST. EDMUND", 32, 180, 5.4, b, span=66, inside=True, cx=44, cy=36))


@school("University High School", None, 0, 101, 284, 5, face="#fdfdfd", top=(34, "#f7b915", (BLK, 34, 2)), edge=BLK, digits=BLK, y=38, h=67)
def university_high(k):
    y = "#f7b915"
    k.over(lab(152, 27, "Louisiana", 27, BLK, 144, BRUSH2, "400"))
    k.add(v.word("U", 17, 42, 72, 76, y, BLK, s=19, ew=1.6))
    k.over(lab(54, 85, "Cubs", 30, "#fdfdfd", 56, CURSIVE, "700", stroke="#fdfdfd", sw=3), lab(54, 85, "Cubs", 30, BLK, 56, CURSIVE, "700"))
    for x0, x1 in ((4, 72), (224, 296)):
        k.add(rect(x0, 121, x1 - x0, 11, BLK), rect(x0, 122.6, x1 - x0, 2.2, y), rect(x0, 127.6, x1 - x0, 2.2, y))
    k.over(lab(148, 132, "University High", 21, BLK, 142, BRUSH2, "400"), lab(149, 142, "Est. 1915", 9.6, BLK, 58, "'Souvenir','Cooper Black',Georgia,serif", "700"))


@school("Ursuline Academy", "UUA", 78, 96, 278, 5, face="#eef0f8", head="#eef0f8", top=(34, "#4f6296", ("#4f6296", 37, 1.4)), low=(116, "#4f6296", ("#4f6296", 112.6, 1.4)), edge="#4f6296", digits="#4f6296", cfam=OLDSERIF, cweight="400", cw=15, ctop=50, cbot=102, y=43, h=60, hole=("#6a7490", "#eef0f8"))
def ursuline(k):
    c, w = "#4f6296", "#eef0f8"
    d = "M10 44 C22 46 40 46 57 44 C58 70 50 86 34 97 C18 86 9 70 10 44 Z"
    k.add(path(d, w, stroke=c, sw=1.4), path("M11 45 C22 47 40 47 56 45 L56.4 60 L11 60 Z", c), "".join(star(x, y, 2.2, w) for x, y in ((17, 50), (25, 50), (33, 50), (40, 53), (50, 51), (44, 57), (51, 57))), path("M30.4 60 L37.6 60 L37.6 71 L54 71 L52 78 L37.6 78 L37.6 94 L34 97 L30.4 94 L30.4 78 L15 78 L13 71 L30.4 71 Z", c), path("M13 62 L28 62 L28 69 L14 69 Z M40 62 L55 62 L54 69 L40 69 Z", "none", stroke=c, sw=.6),
          path("M9 80 C5 82 7 86 11 85 L15 93 L10 95 C14 98 18 96 20 93 M59 80 C63 82 61 86 57 85 L53 93 L58 95 C54 98 50 96 48 93", "none", stroke=c, sw=1.2), path("M14 98 C26 104 42 104 54 98 L52 106 C42 111 26 111 16 106 Z", c), ins.arc_text("SERVIAM", 39.6, 180, 5.4, w, span=32, inside=True, cx=34, cy=64.7))
    k.over(lab(149, 131, "URSULINE ACADEMY", 13, w, 135, OLDSERIF, "500"), lab(149, 140, "- Since 1727 -", 7, w, 46, OLDSERIF, "500", style="italic"))


@school("West Monroe High School", "UWM", 87, 116, 266, face="#dcdbe6", head="#a5202c", low=(119, "#8e1f2a"), edge="#2a2c40", digits=BLK, cweight="800", cw=22, ctop=42, cbot=112)
def west_monroe(k):
    r, n = "#a5202c", "#26305c"
    f = "#eef0f4"
    k.add(v.word("M", 13, 72, 48, 28, f, r, s=8, ew=1.6, edge2=n, ew2=1), v.word("W", 9, 41, 50, 34, f, r, s=8, ew=1.6, edge2=n, ew2=1))
    k.over(lab(150, 133.6, "WEST MONROE HIGH SCHOOL", 11.4, "#ecdfe2", 156, OLDSERIF, "500"))


@school("West Feliciana High School", None, 0, 132, 278, face="#dcdce8", edge="#23264e", digits=BLK)
def west_feliciana(k):
    n = "#23295e"
    k.over(lab(148, 31, "Louisiana", 25, "#b8242e", 146, CURSIVE, "600"))
    d = m.tall_fleur(38, 73, 62, "#dcdce8", n, 1.6)
    k.add(d, path("M38 43 C42 52 46 58 45 66 C44 72 41 76 40.6 80 L38 80 Z M38 88 L41 92 L38 102 Z", n), path("M20 74 C20 66 28 62 32 70 C28 68 24 70 24 76 Z M56 74 C56 66 48 62 44 70 C48 68 52 70 52 76 Z", n), rect(31, 80, 14, 3.4, "#dcdce8", 1.4, stroke=n, sw=1))
    k.add(v.word("W", 58, 38, 44, 32, n, "#dcdce8", s=8, ew=1.2, edge2=n, ew2=.9), v.word("F", 66, 77, 26, 32, n, "#dcdce8", s=8, ew=1.2, edge2=n, ew2=.9))
    for i, (c, sz) in enumerate((("u", 24), ("w", 21), ("f", 21))):
        k.over(lab(116, 60 + i * 24, c, sz, BLK, None, OLDSERIF, "500"))
    words(k, "WEST FELICIANA SAINTS", 202, 14.6, 128, 153, n, OLDSERIF, "700")


# ------------------------------------------------------------------ Greek letters

def ruled(k, body, c, rule, w=250, x=150, y0=113.6, y1=131, size=16, family=SANS, x0=None, x1=None):
    k.over(rect(x0 or x - w / 2, y0, (x1 or x + w / 2) - (x0 or x - w / 2), 1, rule), lab(x, y1 - 3.6, body, size, c, w, family, "600"), rect(x0 or x - w / 2, y1, (x1 or x + w / 2) - (x0 or x - w / 2), 1, rule))


@school("Alpha Kappa Alpha", "UAK", 110, 135, 286, face="#e4eaea", head="#a5303c", edge="#2a6a58", digits="#23614f", cw=22, ctop=46, cbot=106, hole=("#8a9090", "#6a7270"))
def aka(k):
    k.add(g(gr.ivy(), 55, 70, .92))
    ruled(k, "Alpha Kappa Alpha Sorority, Inc.", "#23614f", "#eba6a4")


@school("Alpha Phi Alpha", "UAP", 97, 122, 272, face="#e4eae8", head="#b8283a", edge="#2a2c30", digits=BLK, cw=23, ctop=42, cbot=106, hole=("#8a9090", "#6a7270"))
def apa(k):
    k.add(g(gr.alpha_crest(k), 49, 70, .94))
    ruled(k, "Alpha Phi Alpha Fraternity, Inc.", BLK, "#c9b070", 246, 148)


@school("Beta Sigma Phi", "UBS", 97, 134, 278, face="#e4e9ec", head="#a5303c", edge="#3a4a8a", digits="#27408e", mark=True, cw=21, ctop=44, cbot=108, hole=("#8a9090", "#6a7270"))
def bsp(k):
    k.add(g(gr.beta_oval(), 46, 75, 1.0))
    words(k, "Beta Sigma Phi", 152, 21, 136, 148, "#27356e", SANS, "700", style="italic")


@school("Delta Sigma Theta", "UDS", 82, 117, 265, face="#eae8f4", head="#a51d2a", edge="#b8242e", digits="#b8242e", mark=True, cw=26, ctop=41, cbot=106)
def dst(k):
    k.add(g(gr.delta_crest(), 36, 72, .94))
    ruled(k, "Delta Sigma Theta Sorority, Inc", "#a51d2a", "#a51d2a", 190, 147, 113, 128.6, 13)


@school("Kappa Alpha Psi", "UKP", 84, 118, 270, face="#e6e9e8", head="#a5202c", edge="#a5202c", digits="#b8242e", cw=25, ctop=43, cbot=105, hole=("#8a9090", "#6a7270"))
def kappa(k):
    k.add(g(gr.kappa_crest(), 37, 73, .94))
    ruled(k, "Kappa Alpha Psi Fraternity, Inc.", "#a5202c", "#a5202c", 254, 149)


@school("Omega Psi Phi", "UOP", 100, 134, 282, face="#e6eaee", head="#a5303c", edge="#33428a", digits="#26388a", mark=True, cw=24, ctop=46, cbot=108, hole=("#a9b0ae", "#6a7270"))
def omega(k):
    k.add(g(gr.omega_crest(), 45, 70, 1.0))
    words(k, "Omega Psi Phi", 134, 21, 136, 152, "#27408e", "'Apple Chancery','Lucida Calligraphy',cursive", "600")


@school("Phi Beta Sigma", "UPB", 79, 93, 284, 5, face="#d9dce8", top=(27, "#1f2c62"), low=(116, "#1f2c62"), edge="#1f2c62", digits="#1f2c62", cfam=SLABF, cweight="900", cw=17, ctop=36, cbot=108, y=46, h=62)
def sigma(k):
    w = "#e6e8f2"
    k.add(g(gr.sigma_crest(), 34, 72, .96))
    k.over(lab(149, 23, "Louisiana", 23, w, 106, BRUSH2, "400"), lab(150, 128, "Phi Beta Sigma Fraternity, Inc.", 12, w, 182, "'Souvenir',Georgia,serif", "700", style="italic"), lab(150, 135.4, "“Culture for Service and Service", 7.4, w, 122, "'Souvenir',Georgia,serif", "600", style="italic"), lab(150, 143, "for Humanity”", 7.4, w, 58, "'Souvenir',Georgia,serif", "600", style="italic"))


@school("Zeta Phi Beta", "UZP", 75, 98, 286, 5, face="#e6e8f6", head="#c4202c", edge="#2a3a80", digits="#26305c", cw=23, ctop=42, cbot=106, y=46, h=60)
def zeta(k):
    k.add(g(gr.zeta_crest(), 34, 72, .94))
    k.over(lab(34, 112, "NEF", 10, "#26305c", 21, SANS, "700"), lab(156, 126.6, "Zeta Phi Beta Sorority, Inc.", 18, "#26305c", 232, OLDSERIF, "700"))
