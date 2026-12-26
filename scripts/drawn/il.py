"""Illinois's plates, drawn against the Secretary of State's License Plates Guide
(ilsos.gov, Dec 2026); references are in reference-images/illinois/. Every sheet
is white with the picture inside a thin rounded frame, heavy narrow figures and
two thin capitals stacked at the right. Here: the shared frame, teams, clubs and
causes. il_scenes.py has the picture plates, il_college.py the campuses and
fraternities, il_military.py the service plates."""

from fitted import fit
from greatlakes import INK, NARROW, SCRIPT, WHITE, WIDE, ribbon, ring, rows, spread
from insignia import wave
from kit import OLDSERIF, SANS, SERIF, SLAB, circle, drawn, ellipse, g, line, path, rect, star, text
from lettering import lab
from newengland import clip

FRAME = "M15 6.5H285C290 6.5 293.5 10 293.5 15V135C293.5 140 290 143.5 285 143.5H15C10 143.5 6.5 140 6.5 135V15C6.5 10 10 6.5 15 6.5Z"


def illinois(design):
    return drawn("Illinois", design)


def base(k, body="", face=WHITE, edge="#2a2c30", slots=True):
    """The white sheet, `body` clipped to the inner frame."""
    k.face = WHITE
    k.add(clip(k, rect(0, 0, 300, 150, face) + body, FRAME), path(FRAME, "none", stroke=edge, sw=.9))
    if slots:
        k.over("".join(rect(x - 6, y - 2.8, 12, 5.6, WHITE, rx=2.8, stroke="#4a4d54", sw=.8) for x in (63, 238) for y in ((16.5, 134) if slots is True else slots)))


def thin(letters, fill, x, y, h, gap, weight="400", family=SANS):
    """The stacked capitals; wide ones are held to 29 units so they stay inside the frame."""
    size = round(h / .716, 1)
    return "".join(lab(x, y + h + i * (h + gap), c, size, fill, 29, family, weight) if c in "MW" and h > 24 else text(x, y + h + i * (h + gap), c, size, fill, weight, family) for i, c in enumerate(letters))


def pair(k, letters, fill=INK, x=277, y=44, h=34, gap=6, weight="400", family=SANS):
    """Thin capitals one above the other."""
    k.over(thin(letters, fill, x, y, h, gap, weight, family))


def num(k, chars=None, x0=92, x1=238, fill=INK, y=45, h=74, s=10, ratio=.74, n=4):
    spread(k, chars or k.number(n), x0, x1, y, h, s, fill, ratio)


def head(k, fill, w=130, y=29, size=22, family=SANS, x=152, weight="900", words="ILLINOIS", edge=None, sw=1.6, style=None):
    k.over((lab(x, y, words, size, edge, w, family, weight, stroke=edge, sw=sw * 2, style=style) if edge else "") + lab(x, y, words, size, fill, w, family, weight, style=style))


def low(k, words, fill, w=120, y=138, size=11, family=SERIF, x=152, weight="700", style=None, edge=None):
    k.over(lab(x, y, words, size, fill, w, family, weight, style=style, **({"stroke": edge, "sw": .8} if edge else {})))


def lincoln_small(k, fill, x=20, y=18, size=7, family=SANS, lines=("LAND OF", "LINCOLN"), w=34, anchor="start", weight="700"):
    k.over("".join(lab(x, y + i * size * 1.12, t, size, fill, w * (len(t) / 7 if len(t) < 5 else 1), family, weight, anchor) for i, t in enumerate(lines)))


def flourish(k, fill="#1f4f94", dark=None, x=152, y=32, w=126, size=36):
    """The state's name in script with a long looping capital."""
    k.over(path(f"M{x - 66} 25C{x - 92} 36 {x - 84} 10 {x - 40} 9C{x - 14} 8 {x + 6} 10 {x + 20} 12", "none", stroke=fill, sw=1.4) + lab(x + 6, y, "Illinois", size, fill, w, SCRIPT, "700"))


def old_abe(c="#a9bfe4", cx=152, cy=80, s=1.0, opacity=.7):
    """A faint bearded man in a bow tie, the ghosted portrait of the old standard sheet."""
    o = path("M-15 -22C-14 -36 12 -38 15 -22C18 -14 16 -4 14 4C12 16 6 24 0 25C-7 24 -12 16 -14 4C-18 -4 -18 -14 -15 -22Z", c)
    o += path("M-10 -18C-6 -24 6 -24 10 -18C11 -8 10 0 6 4C2 1 -2 1 -6 4C-11 0 -11 -10 -10 -18Z", WHITE) + path("M-8 -12H-2M2 -12H8M0 -10V-2L2 -1M-5 4H5", "none", stroke=c, sw=1.6) + path("M-26 40C-20 28 -10 24 0 26C10 24 20 28 26 40Z", c) + path("M-8 28L0 32L8 28V36L0 32L-8 36Z", WHITE)
    return g(o, cx, cy, s, opacity=opacity)


def il(design, art=None, letters="", hd=None, lw=None, body="", face=WHITE, n=4, x0=92, x1=238, ink=INK, side=INK, more=None, chars=None, px=277, sx=None, slots=True, edge="#2a2c30", **kw):
    """One plate: `hd` are head()'s arguments, `lw` low()'s, `letters` the stacked pair."""
    @illinois(design)
    def paint(k):
        base(k, (body(k) if callable(body) else body) + ((art(k) if callable(art) else art) or ""), face(k) if callable(face) else face, edge, slots)
        if hd:
            head(k, **hd)
        num(k, chars, x0, x1, ink, n=n, **kw)
        if letters:
            pair(k, letters, side, px, **(sx or {}))
        if lw:
            low(k, **lw)
        if more:
            more(k)
    return paint


def slabby(fill, shadow=None, x=92, y=13, w=120, h=19, edge=None):
    """ILLINOIS in varsity block letters with a drop shadow."""
    at = lambda dx, c: lab(x + w / 2 + dx, y + h + dx, "ILLINOIS", round(h * 1.36, 1), c, w, "Rockwell,'Roboto Slab',Georgia,serif", "900", stroke=c, sw=1.4)
    return (at(1.5, shadow) if shadow else "") + (at(-.8, edge) if edge else "") + at(0, fill)


# ------------------------------------------------------------------ teams

def stripes(*bands):
    """Horizontal bars across the top: (y, height, colour)."""
    return "".join(rect(0, y, 300, h, c) for y, h, c in bands)


BN, BO = "#0f2348", "#e2602c"
il("Chicago Bears", fit("varsity.bear_face", 38, 80, h=58, c=BO).replace("#ffffff", "#0f2348"), "BD", dict(fill=WHITE, w=106, size=21, family="'Futura','Avenir Next',sans-serif", weight="600", x=150), dict(words="BEARS", fill=BO, w=88, size=15, family=WIDE, weight="900", y=140), body=stripes((14, 4, "#c98a66"), (21, 4, "#c98a66"), (28, 4, "#c98a66")) + rect(90, 6, 120, 30, BN), face=BN, x0=76, x1=242, ink=WHITE, side=WHITE, px=270, more=lambda k: lincoln_small(k, WHITE, 252, 132))


def feathered(k):
    """Four crossed feathers on a disc; no portrait."""
    f = path("M0 4C-6 -8 -5 -26 0 -38C5 -26 6 -8 0 4Z", "#f2b82c", stroke=INK, sw=1) + path("M-3.4 -28C-2 -34 -1 -36 0 -38C1 -36 2 -34 3.4 -28Z", "#1d1d1f") + line(0, 10, 0, -34, INK, .9)
    out = "".join(g(f.replace("#f2b82c", c), 34, 92, 1.06, rotate=a) for c, a in (("#2f8a4c", -48), ("#f2b82c", -20), ("#ee7a2c", 8), ("#ffffff", 36), ("#2f8a4c", 62)))
    return out + circle(34, 92, 10, WHITE, stroke=INK, sw=1.4) + path("M26 92L34 84L42 92L34 100Z", "#c8202e", stroke=INK, sw=1)


HR = "#d8203c"
il("Chicago Blackhawks", feathered, "BH", None, dict(words="CHICAGO BLACKHAWKS", fill=WHITE, w=126, size=11, family=SLAB, weight="900", y=137), body=stripes((21, 5, WHITE), (26, 5, INK), (31, 5, WHITE)) + rect(94, 12, 112, 28, HR), face=HR, x0=74, x1=238, ink=WHITE, side=WHITE, px=267, more=lambda k: (k.over(slabby(WHITE, INK, 104, 17, 92, 17)), lincoln_small(k, WHITE, 250, 134, lines=("LAND OF", "LINCOLN"), size=6.4)))


def bull(k):
    r = "#c8203c"
    return path("M18 62C10 74 16 82 26 80L30 74C22 76 18 72 18 62ZM62 62C70 74 64 82 54 80L50 74C58 76 62 72 62 62Z", WHITE, stroke=INK, sw=1.4) + path("M26 72H54L52 88L46 106C44 112 36 112 34 106L28 88Z", r, stroke=INK, sw=1.6) + path("M31 84L38 88L33 90ZM49 84L42 88L47 90Z", WHITE) + path("M35 104C37 100 43 100 45 104", "none", stroke=INK, sw=1.8) + path("M20 82L28 80L27 88ZM60 82L52 80L53 88Z", r, stroke=INK, sw=1)


CB = "#c8203c"
il("Chicago Bulls", bull, "BU", None, dict(words="CHICAGO BULLS", fill=WHITE, w=112, size=13, family=SLAB, weight="900", y=139), body=rect(0, 0, 300, 17, CB) + stripes((14, 3.6, WHITE), (17.6, 14, INK), (31.6, 3, WHITE), (34.6, 4.4, CB)) + rect(0, 123, 300, 30, INK) + rows(40, ("CHICAGO", 56, 9.6, 50, INK), ("BULLS", 66, 9.6, 36, INK), family=SLAB, weight="900"), x0=74, x1=242, px=269, more=lambda k: (k.over(rect(100, 14, 102, 20, INK), lab(152, 30, "ILLINOIS", 16, WHITE, 82, SLAB, "900")), lincoln_small(k, WHITE, 251, 133, size=6.4)))

CU = "#0f4f9c"
il("Chicago Cubs", circle(38, 80, 27, WHITE) + circle(38, 80, 24, CU) + circle(38, 80, 20, WHITE) + circle(38, 80, 17, "none", stroke="#c8202e", sw=5.4) + rect(41, 72, 18, 16, WHITE) + lab(47, 86.5, "UBS", 13, "#c8202e", 24, SANS, "900"), "CC", dict(fill=WHITE, w=138, size=24, family=WIDE, x=152, y=31), dict(words="CHICAGO CUBS", fill=WHITE, w=134, size=15, family=SANS, weight="800", y=139), body=stripes((19, 2.4, "#d8303c"), (22.6, 2, WHITE), (25.8, 2.4, "#d8303c")) + rect(76, 8, 150, 28, CU), face=CU, x0=82, x1=224, ink=WHITE, side=WHITE, px=270, more=lambda k: lincoln_small(k, WHITE, 252, 133))
FR = "#e0262e"
il("Chicago Fire", circle(38, 72, 27, "#7ac4ec", stroke=WHITE, sw=1.4) + circle(38, 72, 19, WHITE) + path("M46 62H33L29 66V78L33 82H46V77H36L35 75V69L36 67H46Z", FR) + star(42, 72, 4.6, FR, inner=.5, points=6), "CF", dict(fill=WHITE, w=124, size=24, family="'Futura','Avenir Next',sans-serif", weight="700", y=31), dict(words="CHICAGO  FIRE  FC", fill=WHITE, w=150, size=11, family=WIDE, weight="700", y=135), face=FR, x0=90, x1=222, ink=WHITE, side=WHITE, px=270, more=lambda k: lincoln_small(k, WHITE, 252, 131))


def sox(k):
    return "".join(lab(x, y, c, s, WHITE, w, OLDSERIF, "700", stroke=WHITE, sw=.8) for c, x, y, s, w in (("S", 28, 78, 46, 28), ("o", 38, 96, 30, 18), ("x", 50, 114, 32, 22)))


il("Chicago White Sox", sox, "WS", dict(fill=WHITE, w=124, size=23, family=WIDE, y=31), dict(words="WHITE SOX", fill=WHITE, w=86, size=13, family=SANS, weight="800", y=138), face="#0c0c0d", x0=88, x1=226, ink=WHITE, side=WHITE, px=270, more=lambda k: lincoln_small(k, WHITE, 250, 131, family=SLAB, weight="900", size=6.8))

CR = "#b8243c"
il("St. Louis Cardinals", lambda k: path("M30 60C38 56 48 60 50 70C54 82 50 98 38 108L26 120L22 116L30 102C22 94 20 72 30 60Z", CR, stroke=INK, sw=1.2) + path("M30 62L26 50L36 58L38 50L44 60Z", CR, stroke=INK, sw=1.2) + path("M46 64L58 68L47 74Z", "#f2c62c", stroke=INK, sw=1) + path("M40 62L48 64L46 74L40 72Z", INK) + circle(42, 65, 1.4, WHITE) + path("M32 78C40 80 42 92 34 102", "none", stroke=INK, sw=1.2) + path("M18 98L70 118C76 120 78 114 72 112L22 93C18 92 16 96 18 98Z", "#f2c62c", stroke=INK, sw=1) + path("M38 104V112M44 103V112", "none", stroke="#8a6414", sw=2.4), "STL",
   dict(fill=CR, w=152, size=24, family=WIDE, edge="#152a54", sw=.6, y=29, x=150), dict(words="St. Louis Cardinals", fill=CR, w=104, size=16, family=SCRIPT, y=138, edge="#152a54"),
   body=path("M20 32H86M214 32H282M20 126H92M208 126H282", "none", stroke="#17171b", sw=1), edge="#152a54", x0=92, x1=246, ink="#152a54", side=CR, px=271, sx=dict(h=20, gap=5, weight="800"), more=lambda k: (k.add(path(FRAME, "none", stroke="#152a54", sw=3)), k.over(lab(150, 38, "LAND OF LINCOLN", 8, "#152a54", 128, SANS, "800"))))

# ------------------------------------------------------------------ causes and clubs on a plain or shaded sheet

PU = "#6a3f9c"
il("Alzheimer's Awareness", rows(36, ("END", 72, 18, 40, PU), ("ALZ", 94, 18, 44, PU)), "DA", dict(fill="#e6dbf2", w=110, size=20, family=SANS, weight="600", y=26, edge=PU, sw=.5), dict(words="alzheimer's  association", fill=PU, w=136, size=11, family=SANS, y=138), body=lambda k: rect(0, 0, 300, 38, k.lin([(0, "#55308a"), (.4, "#8f6cb8"), (1, "#ffffff")])), ink=PU, side=PU, px=273, x0=76, x1=226, more=lambda k: (lincoln_small(k, PU, 254, 133, w=32), k.over(path("M150 130C146 128 146 134 150 135V140M150 135C155 136 156 128 151 129", "none", stroke=PU, sw=1.4))))
AR = "#d8323c"
il("Amateur Radio", lambda k: old_abe() + rect(0, 86, 300, 64, k.lin([(0, "#ffffff", 0), (1, "#24569c")])), "", None, dict(words="Land of Lincoln", fill=WHITE, w=80, size=11, family=OLDSERIF, y=139), n=6, chars="W9KRTB", x0=52, x1=284, ink=AR, more=lambda k: (flourish(k), pair(k, "HAM", AR, 19, 42, 17, 5), pair(k, "RADIO", AR, 38, 20, 17, 5)))


def puzzle(k):
    cs = ("#2a4f9c", "#f2d02c", "#c8202e", "#ffffff", "#2a8ad0", "#f2d02c", "#2a4f9c", "#c8202e")
    o = ""
    for r in range(2):
        for i in range(14):
            x, y, c = i * 22 - 4, 121 + r * 15, cs[(i * 3 + r * 5) % 8]
            o += path(f"M{x} {y}H{x + 8}c-3 -7 9 -7 6 0H{x + 22}V{y + 5}c6 -2 6 7 0 5V{y + 15}H{x}Z", c, stroke="#8a93a4", sw=.5)
    return o


il("Autism Awareness", lambda k: puzzle(k) + path("M0 6C40 22 90 30 150 26C200 22 250 22 300 34V44C250 32 200 30 150 34C90 38 30 28 0 14Z", "#2a86b4") + path("M0 12C40 30 90 36 150 32", "none", stroke=WHITE, sw=2), "FA", dict(fill="#d8263c", w=140, size=24, family=SLAB, y=32, edge=WHITE, sw=1.4), dict(words="AUTISM AWARENESS", fill=WHITE, w=150, size=13, family=SANS, weight="900", y=138, edge="#24489c"), px=278, x0=92, x1=226, more=lambda k: k.over(lab(38, 36, "Land of Lincoln", 7, "#2a6ab4", 48, SERIF, "700")))
GR = "#4f7a1c"
il("Ducks Unlimited", lambda k: "".join(path(f"M{x} 146C{x + 4} {130 - h} {x - 6} {120 - h} {x + d} {100 - h}", "none", stroke="#b4b45c", sw=3, opacity=.7) for x, h, d in ((206, 30, 14), (214, 50, 24), (222, 20, 40), (230, 60, -8), (240, 34, 30), (250, 14, 26))) + fit("motifs.duck_line", 42, 80, w=62, c=GR), "DU", dict(fill="#7a8a1c", w=108, size=20, family="Optima,'Gill Sans',sans-serif", y=26, weight="900"), dict(words="DUCKS UNLIMITED", fill="#8a8a2c", w=134, size=13, family=OLDSERIF, weight="500", y=140), face=lambda k: k.lin([(0, "#ffffff"), (.45, "#fdf3d8"), (1, "#f2bf5c")]), ink=GR, side=GR, px=276, x0=82, x1=244, more=lambda k: lincoln_small(k, GR, 14, 20, w=38))


def eagle_badge(k):
    s = "#c9ccd2"
    return (path("M18 30C28 44 58 44 68 30L64 44C54 54 32 54 22 44Z", s, stroke=INK, sw=1) + lab(43, 47, "BE PREPARED", 5, INK, 36, SANS, "700") + path("M24 50H37V74L24 66Z", "#c8202e", stroke=INK, sw=.8) + path("M37 50H49V74H37Z", WHITE, stroke=INK, sw=.8) + path("M49 50H62V66L49 74Z", "#1f3f8f", stroke=INK, sw=.8) + circle(43, 82, 4, "none", stroke=INK, sw=1.4) + g(fit("medals.spread_eagle", 0, 0, w=44, c=s, dk=INK), 43, 104))


MA = "#8a2430"
il("Eagle Scout", eagle_badge, "EG", dict(fill=MA, w=106, size=21, family="Optima,'Gill Sans',sans-serif", y=26), dict(words="EAGLE SCOUT", fill=MA, w=108, size=15, family="Optima,'Gill Sans',sans-serif", weight="900", y=140), n=5, x0=76, x1=250, px=271, more=lambda k: k.over(lab(152, 37, "Land of Lincoln", 9, MA, 72, SERIF, "700")))


def alphabet(k):
    ruler = rect(0, 121, 300, 30, "#f7e82c") + line(0, 121, 300, 121, INK, 1) + "".join(line(x, 121, x, 121 + (13 if i % 4 == 0 else 7), INK, 1) for i, x in enumerate(range(10, 296, 7)))
    abc = "".join(lab(x + 1.6, y + 1.6, c, 40, "#9a9aa0", None, WIDE, "900") + lab(x, y, c, 40, f, None, WIDE, "900") for c, x, y, f in (("A", 28, 46, "#d8262e"), ("B", 40, 74, "#ee7a2c"), ("C", 26, 104, "#f2d21c"), ("D", 34, 136, "#1f8a4c")))
    nums = "".join(g(lab(0, 0, c, 30, f, None, WIDE, "900"), x, y, rotate=r, opacity=.35) for c, x, y, f, r in (("1", 244, 62, "#5a6ad0", 12), ("2", 248, 86, "#5a6ad0", -10), ("3", 242, 112, "#d86a5a", 10)))
    return ruler + abc + nums + fit("motifs.apple", 150, 82, h=74)


il("Education", alphabet, "ED", dict(fill=INK, w=102, size=25, family="'Gill Sans','Trebuchet MS',sans-serif", words="Illinois", y=33), dict(words="Land of Lincoln", fill=INK, w=122, size=14, family="'Gill Sans','Trebuchet MS',sans-serif", y=139), px=270, x0=80, x1=226)
il("Electric Vehicle", old_abe(cx=158, s=1.0), "", None, None, chars="4827 EL", x0=40, x1=290, more=lambda k: (flourish(k), k.over(lab(152, 42, "Land of Lincoln", 7.6, "#1f4f94", 54, SERIF, "700"))), edge="#a9adb4")


FF = "#d8303c"
il("Firefighters Memorial", lambda k: rect(0, 0, 300, 38, FF) + fit("badges.fire_helmet", 34, 23, w=42) + path("M10 50L62 96M66 50L16 96", "none", stroke="#6a4a2c", sw=3) + fit("badges.fire_cross", 38, 70, h=46, fill=WHITE, edge="#c8202e", centre="#f7d02c") + rows(38, ("Firefighters", 105, 8, 50, INK), ("Memorial", 114, 8, 42, INK), family=SERIF), "FF", dict(fill=WHITE, w=154, size=23, family=WIDE, y=31), dict(words="LAND OF LINCOLN", fill=FF, w=74, size=13, family=NARROW, y=138), px=276, x0=92, x1=242)
il("Hearing Impaired", lambda k: old_abe() + rect(0, 86, 300, 64, k.lin([(0, "#ffffff", 0), (1, "#24569c")])), "HI", None, dict(words="Land of Lincoln", fill=WHITE, w=82, size=11, family=OLDSERIF, y=139), ink=AR, side=AR, px=274, x0=80, x1=232, more=flourish)


def police_star(k):
    b = "#1f6ab8"
    o = star(38, 82, 34, b, inner=.5, stroke="#8ab4e0", sw=1.4) + rect(16, 78, 44, 14, WHITE) + "".join(rect(16 + i * 5.5, 78 + (i % 2) * 7, 5.5, 7, INK) for i in range(8)) + "".join(rect(16 + i * 5.5, 85 - (i % 2) * 7, 5.5, 7, WHITE) for i in range(8))
    return o + rows(38, ("Memorial", 70, 5.4, 22, WHITE), ("Foundation", 75.6, 5.4, 26, WHITE), ("never forget", 99, 5.4, 26, WHITE))


CP = "#114a80"
il("Chicago Police Memorial Foundation", lambda k: rect(0, 0, 300, 38, CP) + police_star(k), "CP", dict(fill=WHITE, w=150, size=23, family=WIDE, y=31), dict(words="Chicago Police Memorial Foundation", fill=CP, w=150, size=8, family=SANS, y=137), ink="#1f62a4", side="#1f5a9c", px=276, x0=82, x1=234, more=lambda k: lincoln_small(k, WHITE, 11, 17, 6, NARROW, ("LAND", "OF", "LINCOLN"), 20))


def fop_panel(k):
    return rect(0, 0, 54, 150, k.lin([(0, "#8a6430"), (.4, "#e8c690"), (.7, "#d8a860"), (1, "#a47438")])) + line(54, 0, 54, 150, "#c99a54", 1.4) + line(54, 38, 300, 38, "#c99a54", 1.4) + circle(30, 40, 25, "#f4ecd8", stroke="#1f2f5c", sw=1.2) + fit("badges.fop_star", 30, 40, h=46)


il("Fraternal Order of Police", fop_panel, "PO", dict(fill="#d8a45c", w=138, size=27, family=OLDSERIF, y=33, x=148), dict(words="LAND OF LINCOLN", fill="#c99a5c", w=128, size=13, family=OLDSERIF, y=139), face=lambda k: k.lin([(0, "#102a54"), (.55, "#123058"), (.85, "#5a7ab0"), (1, "#e4ecf6")]), ink=WHITE, side=WHITE, px=270, x0=98, x1=236, more=lambda k: k.over("".join(lab(10, 84 + i * 10, t, 7.4, "#241a10", None, SERIF, "700", "start") for i, t in enumerate(("IMPROVING", "LIFE FOR", "OFFICERS", "& PEOPLE")))))
HS = "#8a1f3a"
il("Hospice", lambda k: g(fit("motifs.oak", 0, 0, h=58, c=INK, dk=INK, trunk=INK), 34, 74) + g(fit("flora.rose", 0, 0, h=16), 50, 106) + path("M46 114C38 124 26 126 16 124M34 120L26 114M30 122L36 128", "none", stroke="#2f7a4c", sw=2.4, cap="round") + rows(36, ("HOSPICE", 31, 7.6, 38, HS), ("PROGRAMS", 40, 7.6, 48, HS), family=SERIF, style="italic"), "HS", dict(fill=HS, w=114, size=22, family=SERIF, y=28), dict(words="A Special Kind of Caring", fill=HS, w=146, size=12, family=SERIF, style="italic", y=139), px=274, x0=84, x1=234, more=lambda k: k.over(lab(152, 38, "Land of Lincoln", 8, HS, 64, SERIF, "700")))
NR = "#b8242e"
il("Illinois Nurses", lambda k: line(8, 38, 294, 38, NR, 1) + rect(9, 48, 60, 40, NR, rx=3) + path("M16 72C28 82 52 82 60 70C64 66 54 66 50 70C42 76 28 74 16 72Z", WHITE) + path("M54 68C50 60 58 58 56 52C64 58 62 64 58 68Z", WHITE) + rows(39, ("Nurses", 104, 16, 58, NR)) + rows(39, ("SAVE LIVES", 117, 11, 60, INK), weight="500"), "NF", dict(fill=NR, w=132, size=25, weight="800", y=31), dict(words="LAND OF LINCOLN", fill=NR, w=150, size=14, family=SANS, weight="800", y=140), px=274, x0=74, x1=250, n=5)


def ilpa(k):
    r = "#d8202e"
    six = lambda R, c, **kw: star(46, 84, R, c, inner=.577, points=6, **kw)
    return (rect(0, 0, 300, 150, k.lin([(0, "#ffffff", 0), (.6, "#ffffff", 0), (1, "#9a9ad0")], x2=1, y2=1)) + "".join(path(f"M0 {20 + i * 13}C40 {6 + i * 11} 90 {16 + i * 9} 150 {-20 + i * 12}", "none", stroke=r, sw=6.4) for i in range(4)) + path("M0 0H56V22C36 30 16 32 0 40Z", "#26407e") + "".join(star(x, y, 3, WHITE) for x, y in ((12, 12), (26, 11), (40, 9), (18, 22), (33, 19), (47, 18), (10, 31))) +
            path("M0 70C40 56 90 60 160 26V60H0Z", WHITE, opacity=0) + six(41, WHITE, stroke=r, sw=2.6) + six(34, "none", stroke=INK, sw=.8) + circle(46, 80, 13, "#e4e6ea", stroke=INK, sw=1) + fit("medals.spread_eagle", 46, 80, w=20, c="#8a8f98", dk=INK) + rows(46, ("ILLINOIS POLICE ASSN.", 65, 5, 42, INK), ("1901", 101, 13, 34, INK)))


il("Illinois Police Association", ilpa, "IP", dict(fill=INK, w=128, size=26, family=SERIF, y=31, edge=WHITE, sw=1.4, x=150), dict(words="SUPPORT LAW ENFORCEMENT", fill=INK, w=156, size=9, family=SERIF, y=138), px=277, x0=92, x1=250, more=lambda k: lincoln_small(k, INK, 14, 131, 6.6, SERIF, w=32))
TY = "#f2a81c"


def team_seal(k):
    return rect(0, 0, 300, 34, TY) + line(0, 34, 300, 34, INK, .8) + line(0, 12, 300, 12, "#8a5a0c", .8) + line(0, 28, 300, 28, "#8a5a0c", .8) + rect(92, 8, 116, 25, TY) + g(fit("clubs.teamsters", 0, 0, h=130, ink="#a9b4d4", paper=WHITE), 172, 88, opacity=.45) + fit("clubs.teamsters", 37, 79, h=74, ink="#1f3f8f", paper="#f4d8a0") + rows(37, ("TEAMSTERS", 45, 7, 42, "#1f2f6c"), ("JOINT COUNCIL 25", 126, 7, 60, "#1f2f6c"))


il("Teamsters", team_seal, "TM", dict(fill="#1f2f6c", w=108, size=20, y=29, weight="800"), dict(words="LAND OF LINCOLN", fill="#1f2f6c", w=78, size=9, family=SANS, weight="800", y=134), side="#1f2f6c", px=274, sx=dict(weight="800", h=28), x0=74, x1=256, n=5)
SV = "#3a2f94"
il("Mammogram", lambda k: rect(0, 0, 300, 50, k.lin([(0, "#4a3a9c"), (.6, "#b8b0dc"), (1, "#ffffff")])) + ribbon(48, 76, 100, "#f08ab8", "#d8609a", "#f7b4d0", rotate=-24), "CD", dict(fill=WHITE, w=126, size=25, family=SANS, y=31, edge=SV, sw=.8), dict(words="Mammograms Save Lives", fill=SV, w=146, size=12, family=SERIF, style="italic", y=138), ink=SV, side=SV, px=276, x0=106, x1=248, more=lambda k: k.over(lab(152, 40, "LAND OF LINCOLN", 7, SV, 62, SANS, "700")))
MN = "#0f2f5c"
il("Master Mason", lambda k: rect(0, 0, 300, 36, MN) + fit("emblems.compass", 37, 71, h=52) + rows(37, ("MASTER", 111, 10, 46, MN), ("MASON", 123, 10, 40, MN), family=SERIF), "MM", dict(fill=WHITE, w=150, size=23, family=WIDE, y=30), dict(words="LAND OF LINCOLN", fill=MN, w=72, size=13, family=NARROW, y=139), ink="#123a6c", side="#123a6c", px=273, x0=82, x1=238)


MR = "#b8243c"
il("Monarch", lambda k: fit("emblems.monarch", 38, 68, h=54) + rows(38, ("PROTECT", 105, 9, 42, INK), ("MONARCHS", 116, 9, 48, INK), family=NARROW), "UP", dict(fill=MR, w=154, size=27, family=SANS, style="italic", y=33), dict(words="LAND OF LINCOLN", fill=MR, w=112, size=12, family=SANS, style="italic", weight="800", y=137), px=276, x0=78, x1=252, n=5)


def organ(k):
    o = "#f0982c"
    sun = circle(36, 34, 6, "none", stroke=o, sw=2) + "".join(g(line(0, -9, 0, -15, o, 2), 36, 34, 1, rotate=a) for a in range(0, 360, 45))
    ball = ellipse(37, 105, 18, 11, WHITE) + ellipse(37, 105, 17, 10, "#8a4a24") + path("M26 97V113M48 97V113", "none", stroke=WHITE, sw=1.4) + rows(37, ("34", 109, 10, 11, WHITE))
    return sun + ball + rows(37, ("Life Goes On", 18, 7, 42, WHITE)) + rows(37, ("CHICAGO BEARS", 123, 5.6, 40, WHITE))


il("Organ Donor", organ, "DN", dict(fill="#f0982c", w=136, size=24, family=SLAB, y=30), dict(words="BE AN ORGAN DONOR", fill="#e8923c", w=140, size=12, family=SERIF, y=130), face=lambda k: k.lin([(0, "#101f4a"), (.55, "#14285a"), (1, "#c4cde4")]), ink=WHITE, side="#f0982c", px=270, sx=dict(h=26, y=52), x0=82, x1=232, h=68, more=lambda k: k.over(lab(150, 38, "LAND OF LINCOLN", 5.6, WHITE, 54, SANS, "700")))
TE = "#1f9ca8"
il("Ovarian Cancer Awareness", lambda k: rect(0, 0, 300, 36, "#b4d48c") + rect(0, 36, 300, 3, TE) + rect(0, 116, 300, 8, "#b4d48c") + rect(0, 124, 300, 30, TE) + path("M52 104C100 84 130 120 180 96C210 84 230 70 258 52C250 90 210 112 180 116C130 124 100 100 60 112Z", "#a8dce0") + ribbon(38, 70, 122, TE, "#157a86", "#7fd0d8"), "OC", dict(fill="#1f8a98", w=100, size=28, family="'Bradley Hand','Segoe Script',cursive", words="Illinois", y=32, weight="500"), dict(words="Ovarian Cancer Awareness", fill=WHITE, w=160, size=11.6, family="Verdana,sans-serif", y=138), px=273, x0=86, x1=236, more=lambda k: lincoln_small(k, "#8ab45c", 34, 113, 6, OLDSERIF, w=26))
AG = "#1f9c4c"


def pets(k):
    dog = path("M10 112C6 98 12 92 20 92L24 88L34 92C46 88 54 92 60 88L68 92C76 96 74 104 70 112C70 126 60 136 40 136S12 126 10 112Z", "#f4ede2", stroke="#7a5a3c", sw=1) + path("M12 106L6 96L20 90L24 96ZM66 104L74 94L62 88L56 94Z", "#b8875a", stroke="#7a5a3c", sw=1) + circle(30, 108, 3.6, INK) + circle(50, 108, 3.6, INK) + ellipse(40, 118, 5, 3.6, "#4a342a") + path("M40 121V126C36 130 32 128 32 126M40 126C44 130 48 128 48 126", "none", stroke="#4a342a", sw=1.2)
    cat = path("M234 136C230 122 234 112 240 108L238 98L248 104H262L272 96L272 108C280 114 282 126 278 136Z", "#c89a6c", stroke="#5a3a24", sw=1) + path("M248 104L252 112L255 104L259 112L262 104M236 118L244 120M276 118L268 120", "none", stroke="#3a2a20", sw=1.6) + circle(248, 119, 3.4, "#3f9a4c", stroke=INK, sw=1) + circle(265, 119, 3.4, "#3f9a4c", stroke=INK, sw=1) + path("M254 126H259L256.5 129Z", "#d87a7a")
    return dog + cat


il("Pet Friendly", pets, "PF", dict(fill="#2f9a44", w=140, size=27, family="'Bradley Hand','Comic Sans MS',cursive", weight="900", y=33, edge="#2f9a44", sw=.6), dict(words="♥ I AM PET FRIENDLY ♥", fill="#2f9a44", w=146, size=12, family="'Comic Sans MS','Trebuchet MS',sans-serif", y=139), px=277, sx=dict(y=40, h=30), x0=78, x1=232, more=lambda k: lincoln_small(k, INK, 13, 20, 8, "'Comic Sans MS','Trebuchet MS',sans-serif", ("Land", "of Lincoln"), 40, weight="500"))


def pmem(k):
    return rect(0, 0, 300, 36, MN) + ring(38, 80, 32, WHITE, "#2a2c30", INK, "POLICE", "MEMORIAL", inner=19, size=8.6, spans=(110, 130), body="".join(path(f"M{x - 4} 14L{x - 3} -4H{x + 3}L{x + 4} 14Z", "#b9bcc4") + circle(x, -8, 3.4, "#b9bcc4") for x in (-9, 0, 9)))


def yellow_rose(k):
    y, d = "#f7d23c", "#c98a14"
    return path("M160 134C184 120 206 122 226 106", "none", stroke="#4a8a3c", sw=3.4, cap="round") + path("M178 126C168 114 156 114 148 119C156 130 168 131 178 126ZM196 122C200 134 212 138 220 134C214 126 206 120 196 122ZM206 117C200 108 190 106 184 109C190 117 198 120 206 117Z", "#5a9a44") + path("M218 104C214 90 222 76 236 74C250 76 254 90 248 102C240 112 226 112 218 104Z", y, stroke=d, sw=1.2) + path("M224 84C230 92 242 92 248 82M220 94C230 104 242 102 248 92M236 74C230 80 232 88 238 90C244 88 244 80 236 74", "none", stroke=d, sw=1.4)


il("Police Memorial", lambda k: pmem(k) + yellow_rose(k), "LE", dict(fill=WHITE, w=152, size=23, family=WIDE, y=30), dict(words="LAND OF LINCOLN", fill=MN, w=72, size=13, family=NARROW, y=139), ink="#2a4a80", side="#1f4a80", px=276, x0=84, x1=232)


def prince(k):
    gr = "#8a8d94"
    face = path("M18 92C16 82 24 74 36 76C48 76 54 86 52 96C54 104 50 112 46 116C40 122 30 122 24 116C18 110 18 102 18 92Z", "#e4e6ea", stroke=gr, sw=1.2) + path("M16 98C8 84 20 66 36 68C54 66 62 84 54 98C52 88 46 82 36 82C26 82 18 88 16 98Z", "#c9ccd2", stroke=gr, sw=1.2) + path("M18 94C10 92 10 104 16 108M52 94C58 92 60 104 54 108M26 95H32M40 95H46M36 96V104M31 110H41", "none", stroke=gr, sw=1.6) + path("M8 140C12 124 24 120 36 124C48 120 58 126 62 140Z", "#c9ccd2", stroke=gr, sw=1.2) + path("M30 122L36 136L42 122", WHITE, stroke=gr, sw=1)
    return fit("emblems.compass", 30, 50, h=46) + face


PH = "#2a2470"
il("Prince Hall Freemasonry", prince, "GL", dict(fill=PH, w=104, size=20, family=SERIF, y=25), dict(words="PRINCE HALL", fill=PH, w=128, size=13, family=SERIF, y=142), ink=PH, side=PH, px=276, x0=84, x1=232, h=70, y=42, slots=(16.5,), more=lambda k: (k.over(lab(152, 129, "African-American Founder of Freemasonry", 8, PH, 164, SERIF, "700", style="italic")), lincoln_small(k, PH, 256, 128, 8.6, SERIF, ("Land of", "Lincoln"), 34)))
RB = "#2456a0"
il("Rotary International", lambda k: g(old_abe("#f2b82c", 0, 0, 1.3, .5), 152, 78) + fit("motifs.gear_wheel", 36, 79, h=54), "RI", dict(fill="#2a62b0", w=112, size=28, family=SCRIPT, words="Illinois", weight="700", y=31, edge="#2a62b0", sw=.3), dict(words="Service Above Self", fill=RB, w=108, size=12, family=OLDSERIF, y=139), face=lambda k: k.lin([(0, "#ffffff"), (.45, "#ffffff"), (1, "#f5b92c")]), n=5, x0=68, x1=250, px=274, more=lambda k: lincoln_small(k, "#2a72c0", 14, 20, 9.4, OLDSERIF, ("Land of", "Lincoln"), 36))
SM = "#2456a4"


def workers(k):
    c = "#c4c7cc"
    man = path("M-9 0L-7 -34L-12 -46C-12 -56 -6 -60 0 -60C6 -60 12 -56 12 -46L8 -34L10 0H2L0 -24L-3 0Z", c) + circle(0, -67, 6.4, c) + path("M-8 -70H8L5 -76H-5Z", c)
    return rect(92, 132, 122, 14, c) + g(man, 128, 132, 1) + g(man, 158, 132, 1.12) + g(man, 186, 132, 1) + ring(38, 80, 34, SM, "#e4ecf6", "#f2c62c", "SHEET METAL WORKERS'", "INTERNATIONAL ASSOCIATION", inner=22, size=5.8, spans=(170, 180), body=path("M-9 -10L10 10M9 -10L-10 10", "none", stroke="#c98a3c", sw=3.6, cap="round") + rows(0, ("ORGANIZED", -13, 4, 20, SM), ("JAN. 25, 1888", 18, 4, 22, SM))) + rows(38, ("PASSING KNOWLEDGE", 125, 6.4, 62, SM))


il("Sheet Metal Workers", workers, "SM", dict(fill=SM, w=152, size=24, family=WIDE, y=31), dict(words="LAND OF LINCOLN", fill=SM, w=70, size=13, family=NARROW, y=139), ink="#2a64b4", side="#2a64b4", px=273, x0=88, x1=236)


def troops(k):
    fam = rect(10, 58, 50, 44, "#2a4f9c") + "".join(rect(38, 58 + i * 6, 22, 3, "#d8262e") for i in range(7)) + circle(26, 74, 6, "#d8303c") + path("M14 100C14 86 20 81 26 81S38 86 38 100Z", "#d8303c") + circle(44, 80, 5.4, "#1c2f6c") + path("M34 100C34 90 38 86 44 86S54 90 54 100Z", "#1c2f6c") + circle(33, 88, 4, WHITE) + path("M26 101C26 95 29 92 33 92S40 95 40 101Z", WHITE)
    return g(wave(-8, -6, 330, 44, .5, .5, .8, stars=False), 0, 0) + "".join(star(x, y, 6, WHITE) for x, y in ((14, 14), (32, 22), (52, 26), (18, 32))) + path("M0 54C60 30 120 60 180 36C220 24 260 26 300 30V60H0Z", "#f4f4f6") + fam


il("Support Our Troops", troops, "TS", dict(fill=WHITE, w=106, size=24, y=30, edge="#c8303c", sw=1), dict(words="Support Our Troops!", fill="#c8202e", w=148, size=16, family="'Brush Script MT','Marker Felt',cursive", y=138, style="italic", edge=INK), face=lambda k: k.lin([(0, "#ffffff"), (1, "#dfe0e4")], x2=1), px=276, x0=92, x1=224, more=lambda k: lincoln_small(k, "#2a3f94", 14, 130, w=30))


def peace(k):
    return rect(0, 0, 300, 150, k.lin([(0, "#7ad0f2"), (.6, "#8ac4ec"), (1, "#5a5ab4")])) + g(path("M-6 20C-30 26 -44 44 -54 62C-40 60 -30 54 -24 48L-30 66C-16 60 -6 48 2 36L8 40C24 40 34 30 34 16L42 12L34 8C30 -2 20 -4 14 2C14 -20 4 -44 -14 -60C-14 -48 -20 -40 -18 -28C-26 -34 -36 -36 -44 -34C-30 -18 -20 6 -6 20Z", WHITE, opacity=.92) + path("M-10 -46C-2 -28 4 -10 8 6M-34 -28C-18 -14 -6 2 0 14M-44 56C-30 44 -16 36 -4 30", "none", stroke="#b4d8ee", sw=1.4), 108, 68, 1.05) + path("M22 48C40 44 60 34 76 22M34 46C32 38 38 34 44 36M44 42C48 48 54 46 56 40M56 34C54 28 60 22 66 24M64 30C70 34 74 30 74 24", "none", stroke="#2f8a4c", sw=2.4, cap="round")


il("Prevent Violence", None, "PV", dict(fill="#24489c", w=122, size=26, y=32, edge=WHITE, sw=1.2), dict(words="LAND OF LINCOLN", fill="#24489c", w=112, size=10, family=SANS, weight="800", y=137, edge=WHITE), body=peace, px=272, x0=66, x1=228)
