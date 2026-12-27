"""Nebraska's plates, drawn against the images on dmv.nebraska.gov (one page per
plate) and in the DMV's 2023 series PDF; references are in
reference-images/nebraska/. This module holds the shared sheet, the colour
choices and the plates with an emblem on the white sheet; ne_scenes.py holds
the plates with their own backgrounds."""


import insignia as ins
import medals
from co import oval
from fitted import fit
from greatlakes import HAND, INK, NARROW, WHITE, WIDE, ribbon, ring, rows, seal, spread
from insignia import arc_text, wave
from kit import OLDSERIF, SANS, SERIF, SLAB, circle, drawn, g, line, path, poly, rect, star
from lettering import lab
from newengland import clip

NAVY, DIE, FACE = "#46549a", "#16185e", "#edf1f6"
GEO = [(0, 0), (188, 0), (206, 8), (222, 6), (236, 14), (248, 34), (254, 52), (262, 62), (268, 82), (276, 104), (290, 126), (72, 126), (72, 84), (0, 84)]


def ne(design):
    return drawn("Nebraska", design)


def outline(x, y, w, fill="none", **kw):
    """The state's shape, w wide, from its top left."""
    s = w / 290
    return poly([(round(x + a * s, 1), round(y + b * s, 1)) for a, b in GEO], fill, **kw)


def border(c=NAVY, sw=2):
    """The rule round the sheet, broken for the sticker boxes at the top."""
    return path("M54 7.5H28C14 7.5 7 13 7 27V123C7 137 14 143 28 143H272C286 143 293 137 293 123V27C293 13 286 7.5 272 7.5", "none", stroke=c, sw=sw) + path("M66 7.5H172", "none", stroke=c, sw=sw)


def head(k, c=NAVY, y=30, x=150, w=138, size=21, family=SANS, weight="900", body="NEBRASKA", **kw):
    k.over(lab(x, y, body, size, c, w, family, weight, **kw))


def small(k, c=NAVY, year=(24, 134), sticker=(268, 14), year_c=None):
    if year:
        k.over(lab(*year, "2023", 8, year_c or c, 18, SANS, "700"))
    if sticker:
        x, y = sticker
        k.over("".join(lab(x, y + i * 5.4, t, 4.4, c, w, SANS, "400") for i, (t, w) in enumerate((("PLACE", 14), ("STICKER", 18), ("HERE", 12)))))


def nums(k, x0=100, x1=262, fill=DIE, y=42, h=70, s=8.6, chars=None):
    spread(k, chars or number(k), x0, x1, y, h, s, fill, .74)


def number(k):
    import dies
    return k.number(3) + dies.letters(k.slug, 2)


def sheet(k, art="", x0=100, x1=262, foot=None, foot_c=NAVY, face=FACE, edge=NAVY, hd=None, ink=DIE, year=(24, 134), foot_w=None, foot_x=150, foot_size=11.6, foot_kw=None, chars=None, small_c=None, over=None):
    k.face = face(k) if callable(face) else face
    k.add(art(k) if callable(art) else art, border(edge) if edge else "")
    head(k, **(hd or {}))
    nums(k, x0, x1, ink, chars=chars)
    small(k, small_c or edge or NAVY, year)
    if foot:
        k.over(lab(foot_x, 138, foot, foot_size, foot_c, foot_w, **(foot_kw or {})))
    if over:
        k.over(over)


def plate(design, art="", **kw):
    @ne(design)
    def paint(k):
        sheet(k, art, **kw)
    return paint


# ------------------------------------------------------------------ colour choices

def solid(design, face, ink, title=None, x0=72):
    @ne(design)
    def paint(k):
        k.face = face
        head(k, title or ink, 32, weight="700", family=SERIF if title else SANS)
        nums(k, x0, 226, ink)
        k.over(lab(32, 132, "2023", 9.4, ink, 20))
    return paint


solid("Blackout", "#24282a", "#f1f2f2", x0=66)
solid("Blue Color Choice", "#0c3f86", WHITE, x0=60)
solid("Green Color Choice", "#0a5c34", WHITE, x0=60)
solid("Scarlet and Cream", "#92100f", "#f6e9c6", "#f6e9c6")


# ------------------------------------------------------------------ emblem plates

def tower(k):
    return (rows(38, ("AMATEUR", 53, 12, 58), ("RADIO", 65, 12, 38), fill=NAVY) + path("M39 88L31 122M39 88L47 122M36.4 98H41.6M34.6 106H43.4M32.6 114H45.4M36.4 98L43.4 106M41.6 98L34.6 106M34.6 106L45.4 114M43.4 106L32.6 114M32.6 114L47 122M45.4 114L31 122", "none", stroke=NAVY, sw=1.4) + circle(39, 85, 2.4, NAVY) +
            path("M32 80A9 9 0 0 0 32 90M46 80A9 9 0 0 1 46 90M27 76A15 15 0 0 0 27 94M51 76A15 15 0 0 1 51 94", "none", stroke=NAVY, sw=1.6))


plate("Amateur Radio", tower, x0=80, x1=280, chars="K0NTX")
plate("Breast Cancer Awareness", ribbon(266, 84, 104, "#f0a0c4", "#c85a90", "#f8c8dc") + lab(258, 94, "Breast Cancer", 9, "#5a3a4a", 62, "'Snell Roundhand','Apple Chancery',cursive", "700", rotate=10) + lab(262, 106, "Awareness", 9, "#5a3a4a", 46, "'Snell Roundhand','Apple Chancery',cursive", "700", rotate=16), x0=42, x1=206, foot="Early Detection Saves Lives", foot_c="#c8386c", foot_w=148, hd=dict(weight="400"), edge=None)
plate("Prostate Cancer Awareness", ribbon(42, 74, 120, "#8cc8ec", "#4a94c4", "#c0e2f6") + "".join(lab(48 + i * 3, 96 + i * 10, t, 9, "#23405c", w, HAND, "700", rotate=4) for i, (t, w) in enumerate((("Prostate", 38), ("Cancer", 30), ("Awareness", 44)))), x0=84, x1=248, foot="Early Detection Saves Lives", foot_c="#3f86b8", foot_w=150, foot_kw=dict(family=HAND), edge=None, year=(278, 126), hd=dict(family=SERIF, weight="700"))


def sammy(k):
    hand = "".join(line(47, 78, x, y, "#5a3f94", 6.6, cap="round") for x, y in ((28, 62), (38, 52), (49, 49), (60, 55))) + path("M34 76C32 88 38 96 48 96C58 96 62 86 60 74C54 68 40 68 34 76Z", "#5a3f94") + line(56, 84, 72, 76, "#5a3f94", 6.4, cap="round")
    return ribbon(44, 80, 100, "#f2b04c", "#d8902c", "#f8cc84") + hand


plate("Sammy's Superheroes", sammy, x0=94, x1=254, foot="childhood cancer awareness", foot_c="#e8664c", foot_w=156, foot_kw=dict(family=HAND, weight="400"), hd=dict(c="#e8664c", body="nebraska", family=HAND, weight="400", w=150, size=26), year=(22, 42), edge=None)


def downs(k):
    return path("M252 116C232 96 214 80 216 60C220 42 242 42 252 58C262 42 286 42 288 60C290 80 272 96 252 116Z", "none", stroke="#f2cc3c", sw=8) + path("M252 58C242 42 220 42 216 60C214 80 232 96 252 116", "none", stroke="#3f6ab0", sw=8) + path("M252 112L278 130L268 134L246 118Z", "#3f6ab0") + path("M252 112L226 130L236 136L258 118Z", "#f2cc3c") + rows(253, ("DOWN", 72, 14, 48), ("SYNDROME", 82, 8.4, 42), ("awareness", 91, 7.4, 34), fill="#3f5a9c", family=HAND)


plate("Down Syndrome Awareness", downs, x0=28, x1=188, face=lambda k: k.lin([(0, "#f4d776"), (.5, "#f8e7b0"), (1, "#f2cf66")], 0, 0, 1, 1), foot="Celebrate the EXTRA ordinary", foot_c="#46589c", foot_w=152, foot_kw=dict(family=HAND), hd=dict(family=HAND, w=150, size=24), year=(278, 112))
plate("Donate Life", lambda k: path("M0 24L46 62V104L106 120H300V150H0Z", "#5470b4") + path("M0 118H300V150H0Z", "#3f5aa4") + fit("clubs.donate_life", 58, 74, w=58, sky="#8ab8d8", grass="#7ab04c"), x0=106, x1=266, foot="GIVE THE GIFT OF LIFE.", foot_c=WHITE, foot_w=152, foot_kw=dict(weight="900"), edge=None, small_c="#c9d4ec", hd=dict(weight="700", w=130))
plate("Ducks Unlimited", lambda k: rect(0, 0, 300, 36, "#8d8a78") + path("M0 0H300V34C240 42 60 42 0 34Z", "#a5a18a") + "".join(line(x, 0, x, 38, "#8a866f", .7, opacity=.6) for x in range(4, 300, 5)) + path("M0 118C80 108 220 108 300 118V150H0Z", "#7c6a4a") + "".join(oval(x, y, 9, 4, c, opacity=.8) for x, y, c in ((90, 124, "#4a4030"), (130, 132, "#a08a5c"), (190, 126, "#4a4030"), (230, 134, "#a08a5c"), (110, 142, "#5c5038"), (260, 142, "#4a4030"))) +
      "".join(circle(x, 124, 13, "#c9a24a", stroke="#6a4e1c", sw=1.4) + circle(x, 124, 5, "#8a6a2c") for x in (40, 272)) + path("M34 0C28 10 22 20 14 26M34 0C40 12 48 18 56 22M34 0L32 28", "none", stroke="#4a4630", sw=1.4) + fit("shapes.duck_head_outline", 250, 66, h=38, c="#4a4c50") + rows(256, ("DUCKS", 98, 12, 44), ("UNLIMITED", 110, 12, 72), fill="#4a4c50", family=OLDSERIF, weight="400"),
      x0=40, x1=202, face="#dcd6c2", foot="NE.DUCKS.ORG", foot_c="#f4ecd2", foot_w=132, foot_size=17, foot_kw=dict(family=SLAB, weight="900", stroke="#3a3424", sw=3), hd=dict(family=SLAB, stroke="#dcd6c2", sw=1.4), edge=None, year=(280, 36))
plate("Disabled Veteran", lambda k: line(18, 24, 32, 132, "#4a66a8", 3) + circle(18, 23, 2.6, "#4a66a8") + g(wave(0, 0, 66, 56, .08, 0, .9, red="#e86a54", blue="#4a66a8"), 22, 30, rotate=12), x0=98, x1=272, foot="DISABLED VETERAN", foot_c="#e0604a", foot_w=126, hd=dict(weight="700"), year=(36, 18))
plate("Creighton University", lambda k: rect(0, 6, 300, 38, "#5a76b8") + path("M248 52H282V64H262C252 64 248 70 248 82S252 100 262 100H282V112H254C238 112 230 100 230 82S238 52 248 52Z", "#1f4a9c", stroke=WHITE, sw=2) + g(fit("mascots.jay", 0, 0, w=46, blue="#5a9ad8", dk="#1c2f66"), 256, 80, -1, 1), x0=28, x1=190, foot="CREIGHTON BLUEJAYS.", foot_c="#3f62ac", foot_w=150, foot_size=13, foot_kw=dict(weight="900", style="italic", stroke="#c3d2ee", sw=2), hd=dict(c=WHITE, style="italic", w=158), small_c=WHITE, edge=None, year=(30, 30))
plate("Josh the Otter-Be Safe Around Water", lambda k: rect(0, 126, 300, 24, "#f0e488") + circle(54, 80, 45, "#7ab4e0", stroke="#4a86c0", sw=2.4) + arc_text("Be Safe Around Water", 33, 0, 11, "#f8e24a", span=178, family=WIDE, cx=54, cy=78) + arc_text("Josh the Otter", 33, 180, 12, "#f8e24a", span=128, family=WIDE, cx=54, cy=80, inside=True) +
      path("M30 84C28 72 34 63 44 62C50 60 58 60 64 62C74 63 80 72 78 84C76 95 66 99 54 99S32 95 30 84Z", "#7a5c42", stroke="#3f2c1e", sw=1.2) + circle(33, 70, 3.4, "#7a5c42", stroke="#3f2c1e", sw=1) + circle(75, 70, 3.4, "#7a5c42", stroke="#3f2c1e", sw=1) + path("M36 88C36 80 46 80 54 80S72 80 72 88C72 96 62 98 54 98S36 96 36 88Z", "#e2d2b6") + circle(43, 74, 2.2, INK) + circle(65, 74, 2.2, INK) + path("M48 79C50 76 58 76 60 79C60 83 56 85 54 85S48 83 48 79Z", INK) + path("M54 85V89M54 89C50 93 46 92 44 90M54 89C58 93 62 92 64 90M42 86L26 83M42 89L26 90M66 86L82 83M66 89L82 90", "none", stroke="#3f2c1e", sw=1) + path("M80 90C78 86 84 84 84 88C86 84 92 86 88 92L84 96Z", "#d8302c"),
      x0=118, x1=280, hd=dict(c="#5a9ad0"), edge=None, year=(24, 138))
plate("Arbor Day", lambda k: rect(0, 0, 300, 42, "#3f6a5a") + circle(38, 90, 28, "none", stroke="#2f5a4a", sw=2.4) + fit("motifs.oak", 38, 84, h=34, c="#2f5a4a", dk="#2f5a4a", trunk="#2f5a4a") + path("M36 92H40V108H36ZM16 106C28 100 48 100 60 106", "#2f5a4a", stroke="#2f5a4a", sw=2) + "".join(lab(74, 74 + i * 13.4, t, 11, "#2f5a4a", w, SANS, "700", "start") for i, (t, w) in enumerate((("HOME", 34), ("OF", 16), ("ARBOR", 40), ("DAY", 26)))),
      x0=118, x1=290, face="#f0f1ea", hd=dict(c=WHITE, w=152, weight="700"), edge=None, year=(32, 136), small_c="#8a9a92")
plate("Autism Family Network", lambda k: "".join(oval(x, y, 60, 14, WHITE, opacity=.25) for x, y in ((60, 60), (220, 90), (140, 130))) + clip(k, "".join(rect(x, y, 22, 20, c) for x, y, c in ((0, 48, "#f06a4c"), (22, 48, "#8ac44c"), (44, 48, "#c86ab8"), (0, 68, "#f2a83c"), (22, 68, "#e8f4f8"), (44, 68, "#d85a9c"), (0, 88, "#4ab0d8"), (22, 88, "#f06a4c"), (44, 88, "#f2c83c"), (0, 108, "#8ac44c"), (22, 108, "#4ab0d8"))) + "".join(circle(x, y, 5, c, stroke=WHITE, sw=1) for x, y, c in ((22, 58, "#8ac44c"), (44, 78, "#d85a9c"), (22, 98, "#f06a4c"), (34, 68, "#8ac44c"), (55, 88, "#d85a9c"), (11, 88, "#f2a83c"))), "M4 124C0 110 0 60 6 58C18 46 32 54 36 64C42 52 64 50 70 66C74 88 40 112 4 124Z") + path("M4 124C0 110 0 60 6 58C18 46 32 54 36 64C42 52 64 50 70 66C74 88 40 112 4 124Z", "none", stroke=WHITE, sw=2.4) + path("M66 50C62 46 66 42 69 45C72 42 76 46 72 50L69 53Z", "#f0705c"),
      x0=100, x1=262, face=lambda k: k.lin([(0, "#bfe4f2"), (.5, "#6cc0e6"), (1, "#2f94cc")]), foot="Autism Family Network", foot_c=WHITE, foot_w=94, foot_size=9.6, hd=dict(c="#ee6a54", w=152), edge=None, year=(278, 132))


# ------------------------------------------------------------------ organisations

plate("Nebraska Center for Nursing Foundation", lambda k: rect(0, 0, 300, 36, "#3f5294") + rect(0, 126, 300, 24, "#3f5294") + rows(80, ("NURSES", 60, 19, 72), ("CARE", 79, 19, 50), fill="#8d9097", family=OLDSERIF, stroke="#5a5d64", sw=.5) + path("M18 40C14 60 20 74 28 76C38 74 40 58 32 42M27 76C26 104 34 114 50 112C64 110 66 98 78 100M78 100C86 108 60 118 56 106", "none", stroke="#c8503c", sw=3) + path("M18 40C14 60 20 74 28 76C38 74 40 58 32 42", "none", stroke="#6a6d74", sw=3) + circle(94, 104, 13, "#d6d9de", stroke="#5a5d64", sw=2.4) + circle(94, 104, 7, "#a9adb4", stroke="#5a5d64", sw=1) + outline(128, 46, 150, stroke="#d3dae6", sw=1.4), x0=124, x1=286, foot="CENTER FOR NURSING", foot_c=WHITE, foot_w=150, foot_kw=dict(weight="900"), hd=dict(c=WHITE, w=140), edge=None, small_c=WHITE, year=(26, 22))
plate("Planned Parenthood of the Heartland", lambda k: rect(0, 128, 300, 22, "#4a62ac") + "".join(rect(x, y, 300 - x, 20, c) + lab(x + (296 - x) / 2, y + 16, t, 16, WHITE, w, WIDE, "900") for x, y, t, w, c in ((236, 34, "MY", 32, "#5ab4e0"), (214, 57, "BODY", 56, "#4a62ac"), (236, 80, "MY", 32, "#5ab4e0"), (200, 103, "CHOICE", 78, "#e870a8"))) + path("M119 132V141M119 132C124 131 124 137 120 137", "none", stroke=WHITE, sw=1.8), x0=28, x1=192, foot="Planned Parenthood", foot_c=WHITE, foot_w=78, foot_size=9.6, foot_x=164, hd=dict(weight="400", w=160, x=155), edge=None, year=(24, 22))
plate("University of Nebraska-Omaha", lambda k: path("M0 0H300V34C200 40 100 44 0 46Z", "#4c4c4e") + path("M0 48C100 46 200 42 300 36", "none", stroke="#d8302c", sw=2) + path("M24 58C36 48 66 50 68 60L58 104C52 114 22 114 14 104Z", "#8d9094", stroke="#55585c", sw=1.4) + path("M27 62C36 55 60 56 62 62L53 101C48 108 26 108 20 101Z", "#d8302c", stroke=WHITE, sw=1.8) + path("M36 70C40 66 50 66 50 70L44 96C40 100 32 100 32 96Z", WHITE), x0=92, x1=254, foot="OMAHA MAVERICKS", foot_c="#3a3a3c", foot_w=140, hd=dict(c=WHITE, weight="700"), edge=None, small_c="#8d9094", year=(24, 134), foot_kw=dict(weight="700"))
plate("Wayne State College", lambda k: path("M0 0H300V44C200 32 100 32 0 44Z", "#4a4a4c") + path("M0 45C100 33 200 33 300 45", "none", stroke="#e2b23a", sw=1.6) + path("M96 118C120 60 200 40 250 56C220 60 200 70 190 90C220 74 250 78 270 96C230 90 200 104 180 130C150 134 120 134 96 118Z", "#dfe4ea") + fit("varsity.paw", 44, 84, w=62, c=INK) + rect(20, 84, 48, 18, INK, rx=4, stroke="#e2b23a", sw=1.6) + lab(44, 98.6, "WSC", 15, WHITE, 38, SLAB, "900"), x0=94, x1=268, foot="Wayne State College", foot_c="#3a3a3c", foot_w=128, foot_size=14, foot_kw=dict(style="italic", family="'Gill Sans','Trebuchet MS',sans-serif"), hd=dict(c="#f0c24a", w=128, weight="700"), edge=None, small_c="#c9ccd0", year=(272, 138))
plate("Greater Omaha Chamber of Commerce", lambda k: clip(k, "".join(g(rect(-13, -13, 26, 26, c), x, y, rotate=45) for x, y, c in ((10, 40, "#c3c8ce"), (10, 78, "#aab0b8"), (29, 59, "#d3d7dc"), (10, 116, "#c3c8ce"), (29, 97, "#8f969f"), (48, 78, "#b9bfc6"), (48, 116, "#d3d7dc"), (67, 97, "#c9ced4"), (29, 135, "#aab0b8"), (67, 135, "#8f969f"), (86, 116, "#b9bfc6"), (105, 135, "#c9ced4"), (48, 154, "#c3c8ce"))), "M6 28L118 143H20C10 143 6 138 6 128Z"), x0=94, x1=256, foot="WE DON’T COAST", foot_c="#7d8590", foot_w=88, foot_size=13, foot_x=156, foot_kw=dict(family=NARROW, weight="400"), hd=dict(c="#6a7390", weight="400", w=140), edge="#8a919c", year=(26, 22))
plate("Serious Injury and Line-of-Duty Death Response Team", lambda k: outline(16, 14, 270, "#e4a49c", stroke="#c8503c", sw=2.4) + outline(30, 26, 236, FACE) + path("M12 34H40L46 24H58L60 40H92V44L60 60V100L44 108L36 100H12L22 84H12V56H22Z", "#c8503c", stroke="#8a2a1c", sw=1.4) + path("M60 26H72V46L88 36L94 46L78 58H92V72H78L94 84L88 94L72 86V106H60Z", "#5a68b0", stroke="#2f3a7c", sw=1.4) + path("M64 34V100M60 44C70 48 70 56 62 60S58 72 66 76S68 88 62 92", "none", stroke=WHITE, sw=2.4) + rect(14, 62, 80, 12, "#2a2a2c") + lab(54, 71, "Never Forget", 8.6, WHITE, 60, OLDSERIF) + rect(70, 112, 208, 24, "#d8604c", stroke=WHITE, sw=1.6), over=lab(174, 129.5, "- Fire & Rescue -", 16, WHITE, 136, SLAB, "700", style="italic"), x0=104, x1=262, hd=dict(weight="400", x=146), edge=None, year=(24, 118))


# ------------------------------------------------------------------ service

def service(design, art, foot):
    """The flag across the top of the sheet and a branch emblem at the left."""
    @ne(design)
    def paint(k):
        k.face = FACE
        flag = "".join(path(f"M{x0} {y0}C60 {y1} 110 {y1 - 14} 160 {y1 - 8}C210 {y1 - 2} 250 {y1 - 16} 284 {y1 - 26}L286 {y1 - 21}C250 {y1 - 6} 214 {y1 + 7} 160 {y1 + 2}C110 {y1 - 4} 62 {y1 + 12} {x0} {y0 + 10}Z", c) for x0, y0, y1, c in ((8, 88, 52, "#c04a3a"), (8, 70, 38, "#c04a3a"), (8, 54, 26, "#c04a3a")))
        k.add(flag, path("M6 8H54V12H64V8H96L88 14L108 17L84 24L122 30C90 38 50 40 6 56Z", "#4a58a4"), path("M96 10L172 8V14C150 18 120 16 96 20Z", "#4a58a4"), star(28, 28, 9, WHITE), star(56, 18, 5, WHITE), star(84, 34, 4, WHITE), star(16, 46, 4, WHITE))
        k.add(art)
        head(k, NAVY, 30, w=142, stroke=WHITE, sw=4)
        nums(k, 104, 262)
        small(k)
        k.over(lab(152, 138, foot, 9.6, NAVY, min(134, len(foot) * 5.6), SANS, "900", style="italic"))
    return paint


def disc(kind, rim="#c9a24a"):
    return circle(46, 85, 31.6, rim) + seal(kind, 46, 85, 30.4)


def army_mark():
    return rect(23, 56, 47, 42, "#2c2e2a", rx=2, stroke="#c9b87a", sw=1.6) + star(46.5, 78, 18, "#e2c34a", stroke=WHITE, sw=2) + star(46.5, 78, 10, WHITE) + rect(23, 100, 47, 15, "#2c2e2a", rx=2, stroke="#c9b87a", sw=1.2) + lab(46.5, 111.4, "U.S.ARMY", 9.4, WHITE, 40, SANS, "900")


def lettered(top, bottom, band, body, field=WHITE, ink=WHITE, rim="#c9a24a"):
    return ring(46, 85, 31.6, band, field, ink, top, bottom, size=5.8, rim=rim, body=body)


service("Army", army_mark(), "- UNITED STATES ARMY -")
service("Army Reserve", army_mark(), "U.S. ARMY RESERVE")
service("Air Force", disc("air"), "- UNITED STATES AIR FORCE -")
service("Air Force Reserve", lettered("UNITED STATES", "AIR FORCE RESERVE", "#e8ecf4", fit("medals.af_wings", 0, 0, h=30, c="#e2b84a"), "#2a4a9c", "#2a4a9c", "#2a4a9c"), "U.S. AIR FORCE RESERVE")
service("Coast Guard", fit("medals.coast_ring", 46, 85, h=64, c="#4a78bc"), "- UNITED STATES COAST GUARD -")
service("Coast Guard Reserve", lettered("UNITED STATES COAST GUARD", "RESERVE", "#2a4a8c", fit("medals.coast_ring", 0, 0, h=40, c="#c8402c"), "#f4e4d8"), "U.S. COAST GUARD RESERVE")
service("Army National Guard", lettered("NATIONAL GUARD", "ALWAYS READY ALWAYS THERE", "#1f3f6c", fit("honors.minuteman", 0, 0, h=40, coat="#1f2c44", vest="#1f2c44", hat="#1f2c44", legs="#1f2c44", skin="#1f2c44"), "#e8603c"), "- NATIONAL GUARD -")
service("Air National Guard", path("M46 54C54 60 66 60 74 57C78 80 70 104 46 116C22 104 14 80 18 57C26 60 38 60 46 54Z", "#2a4a9c", stroke="#c9a24a", sw=2) + fit("honors.minuteman", 46, 82, h=42) + path("M24 66L34 74M68 66L58 74", "none", stroke=WHITE, sw=2) + path("M16 104C34 114 58 114 76 104L74 113C56 122 36 122 18 113Z", "#f0dc8a", stroke="#8a6a2c", sw=.8) + lab(46, 116, "AIR NATIONAL GUARD", 5.4, INK, 46), "- AIR NATIONAL GUARD -")
service("Marine Corps", disc("marine"), "- UNITED STATES MARINES -")
service("Navy", disc("navy"), "- UNITED STATES NAVY -")
service("Marine Corps Reserve", lettered("U.S. MARINE CORPS FORCES", "RESERVE", "#c9a24a", path("M-22 4C-12 -2 10 -2 22 4A22 22 0 0 1 -22 4Z", "#5a4a9c") + star(0, 0, 18, "#d8402c") + ins.egA(0, 0, .2), "#5ab0d8", "#3a2a10"), "U.S. MARINE CORPS RESERVE")
service("Navy Reserve", lettered("UNITED STATES NAVY", "NAVY RESERVE", "#1f2f6c", g(ins.eagle_up("#1f2f5c", "#0f1a3c"), 0, 2, .42)), "U.S. NAVY RESERVE")


def campaign(design, ribbon_name, words, face_words, gold=("#c9a86a", "#7a5a2c"), mark=""):
    """A wide medal ribbon down the left side with the medal laid on it."""
    @ne(design)
    def paint(k):
        k.face = FACE
        k.add(ins.bar(11, 8, 94, 134, ins.MEDAL_RIBBON[ribbon_name], edge="none", sw=0), rect(40, 6, 12, 5, FACE))
        c, dk = gold
        k.add(circle(58, 76, 41, k.lin([(0, "#ecd9a8"), (.5, c), (1, dk)], 0, 0, 1, 1), stroke=dk, sw=1.4), circle(58, 76, 37, "none", stroke=dk, sw=.8), g(mark, 58, 76), arc_text(face_words[0], 29, 0, 8.4, dk, span=150, family=OLDSERIF, cx=58, cy=76) if face_words else "")
        head(k, NAVY, 32, x=170, w=108, weight="700")
        nums(k, 124, 286)
        small(k, year=(280, 136))
        k.over("".join(lab(x, y, t, 9.4, "#2a2c34", w, NARROW, "900") for t, x, y, w in words))
    return paint


BR = "#7a5a2c"
campaign("Afghanistan Campaign Medal", "afghanistan", (("AFGHANISTAN", 176, 129, 62), ("CAMPAIGN MEDAL", 176, 139, 78)), ("AFGHANISTAN CAMPAIGN",), mark=poly([(-26, 2), (-20, -12), (-4, -16), (8, -14), (22, -20), (14, -6), (6, 2), (-2, 18), (-18, 20), (-22, 10)], "none", stroke=BR, sw=1.8))
campaign("Global War on Terrorism Expeditionary Medal", "gwot_exp", (("GLOBAL WAR ON TERRORISM", 176, 129, 114), ("EXPEDITIONARY MEDAL", 176, 139, 90)), None, mark=g(ins.eagle_up("#b8935a", BR, head="#e2c896"), 0, -4, .6) + path("M-24 14H24M-20 20H20", "none", stroke=BR, sw=1.6))
campaign("Iraq Campaign Medal", "iraq", (("IRAQ CAMPAIGN MEDAL", 170, 137, 98),), ("IRAQ CAMPAIGN",), mark=poly([(-10, -20), (4, -22), (12, -10), (10, 0), (22, 14), (16, 22), (2, 20), (-12, 8), (-22, 2), (-18, -6)], "#b8935a", stroke=BR, sw=1.6) + path("M-30 14C-24 24 -12 30 0 30S24 24 30 14", "none", stroke=BR, sw=3))
campaign("Southwest Asia Service Medal", "southwest_asia", (("SOUTHWEST ASIA", 176, 129, 72), ("SERVICE MEDAL", 176, 139, 68)), None, ("#d8c44a", "#7a6a1c"), mark=path("M-32 -10C-20 -16 -4 -14 8 -18C18 -20 28 -16 32 -12M-34 14H34M-30 20C-10 16 10 24 30 20", "none", stroke="#7a6a1c", sw=1.8) + rows(0, ("SOUTHWEST ASIA", 2, 8.4, 66), ("SERVICE", 11, 8.4, 36), fill="#5a4e14", family=OLDSERIF))
campaign("Vietnam Service Medal", "vietnam", (("VIETNAM SERVICE MEDAL", 176, 137, 112),), None, ("#d2a83c", "#7a5414"), mark="".join(path(f"M0 6C{x} -6 {x * 1.4} -14 {x * 1.8} -22", "none", stroke="#7a5414", sw=1.8) for x in (-14, -8, -3, 3, 8, 14)) + "".join(circle(x, y, 4, "none", stroke="#7a5414", sw=1.4) for x, y in ((-18, -20), (-6, -27), (7, -27), (19, -19), (0, -16), (-12, -10), (12, -9))) + rows(0, ("REPUBLIC OF", 14, 6.4, 38), ("VIET NAM", 21, 6.4, 34), ("SERVICE", 28, 6.4, 28), fill="#5a3c0c", family=OLDSERIF))

BLK = "#17171a"
plate("Ex-Prisoner of War", medals.medal("pow", 36, 18, 1.55), x0=100, x1=272, foot="EX-PRISONER OF WAR", foot_c="#a8202c", foot_w=156, hd=dict(c=BLK, weight="700", w=172, x=156), edge=BLK, ink=BLK, foot_kw=dict(weight="900"))
plate("Pearl Harbor Survivor", lambda k: "".join(lab(16, 70 + i * 20, t, 15, BLK, w, SANS, "700", "start") for i, (t, w) in enumerate((("PEARL", 50), ("HARBOR", 62), ("SURVIVOR", 86)))) + fit("clubs.pearl_harbor", 256, 80, h=66, ink=BLK, paper=FACE), x0=116, x1=214, hd=dict(c=BLK, weight="700", w=150), edge=BLK, ink=BLK, chars="318")
plate("Purple Heart", lambda k: medals.medal("purple_heart", 34, 22, 1.55), x0=92, x1=250, hd=dict(c=BLK, weight="700", w=150), edge="#5a3f94", ink=BLK, foot="Combat Wounded", foot_c="#5a3f94", foot_w=98, over=lab(150, 127, "Purple Heart", 11.6, "#5a3f94", 72))


@ne("Gold Star Family")
def gold_star(k):
    k.face = "#dadde0"
    k.add(rect(9, 9, 282, 132, "#d8202a", rx=10), rect(30, 28, 238, 94, "#e6e8ea", stroke=BLK, sw=1.2), star(58, 90, 23, "#f2c62c", stroke=BLK, sw=1.2))
    head(k, WHITE, 25, x=142, w=96, size=15, weight="700")
    k.over(lab(136, 45, "FALLEN HERO", 15, "#e8c01f", 108, SANS, "700"), lab(154, 136, "GOLD STAR FAMILY", 13, "#f6dc4a", 138, SANS, "900"))
    nums(k, 98, 220, BLK, y=54, h=58, s=7, chars="417KT")
    k.over("".join(circle(x, y, 3.4, WHITE) for x, y in ((21, 22), (279, 22), (21, 128), (279, 128))))
    small(k, WHITE, (42, 136), (242, 14))
