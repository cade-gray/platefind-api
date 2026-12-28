"""Montana's plates, drawn against the pictures in the Motor Vehicle Division's
License Plate Lookup (mvdmt.gov, Dec 2026); references are in
reference-images/montana/. Sponsored plates are free designs by about 230
organizations over one layout: MONTANA across the top, three letters and three
numbers in tall thin dies, and a box for the registration tab. This module has
that layout, the college frame, the reissued standard plates and the plate no
longer listed; mt_groups1.py to mt_groups5.py hold the sponsored plates in the
order the state lists them, and mt_military.py the service plates."""

import dies
from kit import OLDSERIF, SANS, circle, drawn, g, path, rect
from lettering import lab
from northwest import INK, WHITE, border, montana, peaks, put, SKULL, skull

DK = "#37393c"
MY = "'Myriad Pro','Gill Sans','Helvetica Neue',Arial,sans-serif"
SLAB = "'Rockwell','Roboto Slab','Clarendon',Georgia,serif"
FAT = "'Arial Black','Helvetica Neue',Arial,sans-serif"
CON = "'DIN Condensed','Arial Narrow','Helvetica Neue',Arial,sans-serif"
SCRIPT = "'Snell Roundhand','Apple Chancery',cursive"
BRUSH = "'Brush Script MT','Snell Roundhand',cursive"
HAND = "'Bradley Hand','Marker Felt','Comic Sans MS',cursive"
WEST_ = "'Rosewood','Playbill','Rockwell','Clarendon',Georgia,serif"
ROUND = "'Arial Rounded MT Bold','Nunito','Helvetica Neue',Arial,sans-serif"
COPPER = "'Copperplate','Copperplate Gothic Bold','Times New Roman',serif"


def oval(cx, cy, rx, ry, fill, stroke=None, sw=None, rotate=0, opacity=None):
    """An ellipse that can carry an outline and be turned."""
    k = .5523
    x, y = rx * k, ry * k
    p = path(f"M{-rx} 0C{-rx} {-y:.2f} {-x:.2f} {-ry} 0 {-ry}C{x:.2f} {-ry} {rx} {-y:.2f} {rx} 0C{rx} {y:.2f} {x:.2f} {ry} 0 {ry}C{-x:.2f} {ry} {-rx} {y:.2f} {-rx} 0Z", fill, stroke=stroke, sw=sw)
    return g(p, cx, cy, rotate=rotate or None, opacity=opacity)


def mt(design):
    return drawn("Montana", design)


def T(body, size, fill, w=None, x=150, y=140, family=SANS, weight="700", **kw):
    """A line of lettering at a place on the plate."""
    return lab(x, y, body, size, fill, w, family, weight, **kw)


def H(fill=WHITE, w=157, x=150, y=31.6, size=39, family=MY, weight="500", edge=None, ew=2, body="MONTANA", **kw):
    """The state's name."""
    if family == MY and weight in ("800", "900"):  # Gill Sans jumps to an ultra bold there
        weight = "700"
    return lab(x, y, body, size, fill, w, family, weight, stroke=edge, sw=ew if edge else None, **kw)


def N(k, fill=WHITE, x0=58, x1=242, y=41.5, h=68, s=7.4, chars=None, ratio=.74, edge=None, ew=1):
    """The sample number: three letters and three digits."""
    chars = chars or dies.letters(k.slug, 3) + k.number(3)
    if " " in chars or "." in chars:
        a, b = chars.replace(".", " ").split()
        n = len(a) + len(b) + .7
        p = (x1 - x0) / (n - 1 + ratio)
        out = "".join(dies.run(t, round(q, 2), y, round(p * ratio, 2), h, s, round(p, 2), fill, edge=edge, edge_w=ew) for t, q in ((a, x0), (b, x0 + p * (len(a) + .7))))
        return out + (circle(round(x0 + p * (len(a) + .2), 1), y + h * .5, 3, fill) if "." in chars else "")
    return dies.fit(chars, x0, x1, y, h, s, fill, ratio, edge=edge, edge_w=ew)


def tab(c="#9a9da2", low=False, o=.8):
    """The tab box, top right or low on the right."""
    return rect(258, 111, 32, 21, "none", stroke=c, sw=.7, opacity=o) if low else path("M255 0V27H300", "none", stroke=c, sw=.8, opacity=o)


def holes(c=WHITE):
    return "".join(circle(x, y, 3.6, c) for x in (58, 242) for y in (9.6, 139.8))


def plate(design, face, art="", hd=None, num=None, over="", tab_=None, low=False, bolts=None):
    """One sponsored plate. `art` lies under the number and `over` on top of it;
    either may be a function of the kit."""
    @mt(design)
    def fn(k):
        k.face = k.lin(face) if isinstance(face, list) else face
        k.add(art(k) if callable(art) else art)
        k.add(hd if isinstance(hd, str) else H(**(hd or {})))
        k.add(tab(*([tab_] if tab_ else []), low=low))
        k.over(N(k, **(num or {})), over(k) if callable(over) else over)
        if bolts:
            k.over(holes(bolts))
    return fn


def college(design, band, gold, body, lead, art="", number=DK, x0=106, x1=272, over="", mountains=True, face="#fbfbfd", top=True, chars=None, foot=(116, 232), line_w=2.4, name=None):
    """The college frame: a band across the top that a white range cuts into, the
    state's outline in gold, a mark at the left and the school's name below."""
    @mt(design)
    def fn(k):
        k.face = face
        k.add(rect(0, 0, 300, 33, band))
        k.add(border(5, 5, 288, 135, gold, line_w, top=(6, 162), foot=foot))
        k.add(name or T("MONTANA", 32, gold, 146, x=83, y=26.5, family=FAT, weight="900"))
        if mountains:
            k.add(path("M4 36L18 24L28 30L38 26L48 31L62 25L74 18L82 11L92 20L100 26L108 23L120 30L132 26L146 31L160 36L300 36V60H4Z" if top is True else top, face))
            k.add(path("M14 36L82 14L160 36Z", face))
        k.add(art(k) if callable(art) else art)
        k.add(tab(gold))
        k.over(N(k, number, x0, x1, 47, 62, 7, chars=chars or (lead + k.number(6 - len(lead)) if lead else None)), body, over)
    return fn


# ---------------------------------------------------------- the standard bases

def skull_dash(x, y, w, c):
    return put(skull(c, "none"), SKULL, x, y, w=w)


def county(k, c, x0, x1, y=41, h=62, s=6.4):
    """The reissued bases' number: a county, a skull, four digits and a letter."""
    p = (x1 - x0) / 7.36
    d = k.number(5)
    d = str(int(d[0]) % 5 + 1) + d[1:]
    k.over(dies.run(d[:1] + str(int(d[1]) % 10), x0, y, p * .72, h, s, p, c), skull_dash(x0 + p * 2.16, y + h * .5, p * .56, c), dies.run(k.number(4)[::-1] + dies.letters(k.slug, 1), round(x0 + p * 2.64, 2), y, p * .72, h, s, p, c))


@mt("Standard Alternative - 1989 Centennial")
def centennial(k):
    k.face = "#d5a857"
    k.add(montana(6, -3, 300, 146, WHITE), rect(105, 122, 195, 28, "#d5a857"))
    b = "#8a3f22"
    k.add(rect(12, 32.4, 283, 1.6, b), path("M20 33L34 24L42 20L52 13L62 10L74 5L88 9L96 14L108 16L120 23L138 29L160 36L140 33.4Z", b), path("M208 33L222 26L228 30L236 26L246 33Z", b))
    k.add(path("M36 30L52 18L60 20L50 28ZM66 24L78 10L90 16L82 28ZM94 28L106 20L118 28L104 30Z", WHITE), tab(b))
    k.over(N(k, "#24369a", 86, 236, 41, 65, 6))
    k.over(T("100", 15, b, 30, x=22, y=131, family=OLDSERIF, weight="900"), T("YEARS", 9, b, 30, x=22, y=139.6, family=OLDSERIF, weight="900"))
    k.over(T("M", 28, b, 24, x=136, y=142, family=FAT), T("NTANA", 28, b, 102, x=232, y=142, family=FAT))
    k.over(circle(164.5, 132.4, 11, b), circle(164.5, 132.4, 8.6, "none", stroke="#d5a857", sw=.6), T("1889", 6, "#e8c88a", 13, x=164.5, y=132.4), T("1989", 6, "#e8c88a", 13, x=164.5, y=138))


@mt("Standard Alternative - 1991")
def base91(k):
    sky = "#8fd0ee"
    k.face = k.lin([(0, "#1a9ad8"), (.3, "#bfe2f4"), (.7, WHITE), (1, WHITE)])
    r = "0 24L14 18L24 22L38 12L46 17L58 8L68 16L78 13L88 22L100 26L112 24L124 30L142 32L300 32"
    for y, c in ((0, "#f7d23a"), (3, "#f2a53a"), (6, "#8a4a9a")):
        k.add(g(path(f"M{r}V36.5H0Z", c), 0, y))
    k.add(path("M0 39L300 41V46H0Z", "#f4f9fc", .01), border(18, 16, 272, 122, sky, 2.4, top=(20, 150), foot=(176, 236)))
    k.add(T("MONTANA", 28, WHITE, 142, x=87, y=22, family=FAT, weight="900"), tab("#7a8a9a"))
    county(k, INK, 74, 246)
    k.over(T("Big Sky", 26, "#2aa2dc", 62, x=207, y=140, family=BRUSH, rotate=-6), skull_dash(256, 131, 21, "#2aa2dc"))


@mt("Standard Alternative - 2000")
def base00(k):
    k.face = k.lin([(0, "#a6cdee"), (.45, "#e3effa"), (.8, WHITE), (1, "#e2edf8")])
    k.add(path("M0 30C60 26 100 6 130 4C100 12 60 34 0 36ZM190 6C230 6 270 14 300 26V30C260 18 230 12 190 8Z", WHITE, .8))
    k.add(rect(92, 122, 208, 28, "#cfe2f4"), path("M0 118H30L34 128L44 126L48 138L58 143L70 138L78 132H92V122H300V150H0Z", "#cfe2f4"), path("M36 116L52 109L60 112L74 104L86 110L100 114L116 118Z", "#c3c0e4"), path("M96 120L130 119L138 116H170L182 119L230 120L260 124L96 126Z", "#f2c79a"))
    k.add(lab(163, 32, "ONTANA", 25, "#1b6fb4", 118, OLDSERIF, "700", anchor="middle"), T("M", 39, "#1b6fb4", 34, x=85, y=36, family=OLDSERIF), tab("#7a8a9a"))
    county(k, INK, 66, 236, 48, 64)
    k.over(T("BIG", 9, "#6fa8dc", 16, x=14, y=136, family=OLDSERIF), T("SKY", 9, "#6fa8dc", 16, x=44, y=136, family=OLDSERIF), skull_dash(29, 130, 24, "#3f8ad0"))


@mt("Standard Alternative - 2006")
def base06(k):
    k.face = k.lin([(0, "#2f6f86"), (.18, "#8fb0ba"), (.36, "#e4e7e6"), (1, "#eceeec")])
    gold = "#d8b768"
    k.add(border(14, 7, 274, 134, gold, 2.4, top=None), peaks(0, 170, 146, 112, 15, 5, "#b9ae98", "#f4f1e8", "#8a8064"), path("M0 141C60 136 160 142 300 143V150H0Z", "#4f7a34"))
    k.add(lab(148, 34, "MONTANA", 30, "#dcb03a", 132, SLAB, "800", stroke="#4a3a1a", sw=2.4), T("Big Sky Country", 9.6, "#6a4a1c", 74, x=172, y=43.6, family=SLAB), tab("#e8ecee"))
    county(k, INK, 76, 246, 52, 62)


# ---------------------------------------------------------------- no longer sold

@mt("Lewis and Clark")
def lewis_clark(k):
    k.face = k.lin([(0, "#ead8b4"), (1, "#dcc394")])
    k.add(montana(12, 10, 274, 134, "none", stroke="#e6b92e", sw=2.6))
    b = "#2c4a86"
    k.add(H("#b8302a", 150, 150, 32, 30, OLDSERIF, "700"))
    man = lambda x, s, hat: g(circle(0, -47, 5, b) + (path("M-10 -50C-4 -58 6 -58 11 -50C4 -48 -4 -48 -10 -50Z", b) if hat else path("M-5 -50C-6 -56 5 -57 6 -50L10 -40L6 -38Z", b)) + path("M-7 -41C-2 -44 4 -44 8 -40L10 -22L7 0H1L0 -18L-3 0H-9L-8 -22Z", b), x, 116, s)
    k.add(man(26, 1.05, True), man(48, 1, True), g(circle(0, -42, 4.8, b) + path("M-5 -45C-4 -51 6 -50 5 -42L8 -30L5 -28ZM-6 -37L6 -37L10 0H-10Z", b), 68, 116, 1), path("M30 90L62 60", "none", stroke=b, sw=1.6), path("M48 78L76 68L77 71L50 84Z", b))
    k.over(N(k, INK, 96, 284, 42, 64, 7), T("LEWIS AND CLARK BICENTENNIAL", 12, "#b8302a", 190, x=184, y=137, family=OLDSERIF))
