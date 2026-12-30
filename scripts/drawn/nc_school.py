"""North Carolina's college plates: the five big in-state schools, then the
alphabetical run from NC A&T to Winston-Salem State. All sit on the First in
Flight base from nc_base.py, a school mark at the left of the number.

School marks are never traced. Letters are set in plain varsity block or a
common typeface in the school's colours, and mascots are generic animals and
figures in the same pose and colours."""

import math

import mascots as ma
import tn_college
import varsity as v
from al_college import blob, sm
from fitted import fit
from insignia import arc_text
from kit import BLOCK, CONDENSED, OLDSERIF, SANS, SLAB, circle, ellipse, g, line, path, poly, rect
from lettering import lab
from md_schools import gothic_d
from nc_base import flight, nc, stack
from ok_college import ring

WHITE = "#ffffff"
INK = "#17171b"
OPTIMA = "Optima,'Gill Sans','Trebuchet MS',sans-serif"
BLACKLETTER = "'UnifrakturCook','Old English Text MT','Goudy Text MT','Lucida Blackletter',Georgia,serif"


# ------------------------------------------------------------------ layout

def single(k, letter, x0=136, x1=289):
    """One plate letter in front of the number."""
    flight(k, prefix=letter, x0=x0, x1=x1)


def paired(k, two, x0=112, x1=241, sx=268, w=19):
    """The number, then two small letters stacked at the right."""
    flight(k, chars=k.number(4), x0=x0, x1=x1)
    stack(k, two, sx, w=w, s=5.8, fill="#1b4470")


def pic(art, dx=0, dy=0, s=1.0):
    """Art drawn on a 65 by 58 grid that fills the space left of the number."""
    u = 1.538 * s
    return g(art, 6 + dx, 34 + dy, round(u, 3))


def pen(pts, c, sw=1, **kw):
    return path(sm(pts, close=False), "none", stroke=c, sw=sw, cap="round", join="round", **kw)


def limb(pts, c, edge, w, e=.5):
    """A rounded limb: an outline stroke with the colour laid over it."""
    return pen(pts, edge, w + 2 * e) + pen(pts, c, w)


def mirror(body, cx):
    return body + f'<g transform="translate({2 * cx} 0) scale(-1 1)">{body}</g>'


def outlined(d, *coats, **kw):
    """One shape painted several times, widest stroke first: (colour, stroke width)."""
    return "".join(path(d, c, stroke=c if w else None, sw=w or None, **kw) for c, w in coats)


# ------------------------------------------------------------------ the big five

@nc("NC State")
def nc_state(k):
    single(k, "S", x0=137)
    r = "#e11b2c"
    s = "M22 49H58L67 58V75H52V65H28V72L33 77H58L68 87V108L58 119H22L12 108V96H27V104H53V95L48 90H22L12 80V58Z"
    art = outlined(s, (INK, 6.4), (WHITE, 3.4), (r, 0)) + v.word("N", 28, 62, 25, 17, r, WHITE, s=5.4, ew=1.1, foot=False)
    art += rect(34, 95, 18, 13, INK) + v.word("C", 27, 88, 28, 25, r, WHITE, s=7, ew=1.2, foot=False)
    k.add(g(art, 12.5, -7.6, .97))


@nc("UNC")
def unc(k):
    single(k, "U")
    c, n = "#93c0ea", "#173a5e"
    mark = "M65 64L59 57H28C20 59 15 65 15 73C15 81 20 87 28 89H59L65 82M30 54V92M54 54V92M29 57L55 89M26 54H34M50 54H58M26 92H34M50 92H58"
    k.add(g(path(mark, "none", stroke=n, sw=10.8, join="round", cap="square") + path(mark, "none", stroke=c, sw=8, cap="square"), 4.6, -9, 1.12))


@nc("Duke")
def duke(k):
    single(k, "D", x0=137)
    b = "#1d5080"
    out = g(gothic_d(b), 17.6, 5.8, .165) + lab(33.4, 10.4, "uke", 12.4, b, 18.4, BLACKLETTER, "700", ls=1.6)
    out += path("M14.4 14.6 C16 13.2 18 14.4 20 13.4 C23 14.6 25 12.6 28 13.4 C31 12.6 33 14.6 36 13.4 C38 14.4 40 13.2 41.8 14.6 V41 C37 44.4 32 46.4 28 47.6 C24 46.4 19 44.4 14.4 41 Z", WHITE, stroke=b, sw=.8)
    # four quarters round a white cross: a small letter on each upper one, a tall window below
    for x, ch in ((16.6, "D"), (29.6, "U")):
        out += rect(x, 17, 10.2, 7.2, b) + lab(x + 5.1, 23.2, ch, 7.4, WHITE, 5.4, BLACKLETTER, "700")
    left = path("M16.6 26.8 H26.8 V43.6 C22.8 42.4 19.4 40.8 16.6 38.8 Z", b) + path("M20 30.4 H24 V40.4 H20 Z", WHITE) + path("M20 30.4 L17.4 28 M20.2 40 L17.6 38", "none", stroke=WHITE, sw=.8)
    out += mirror(left, 28.2)
    ribbon = "M12.6 38.4 L16.8 39.4 C22 44.6 34.4 44.6 39.6 39.4 L43.8 38.4 L42.8 42.6 L40.6 43.2 C35 49.6 21.4 49.6 15.8 43.2 L13.6 42.6 Z"
    out += path(ribbon, b, stroke=WHITE, sw=.7) + arc_text("ERUDITIO ET RELIGIO", 18.6, 180, 2.1, WHITE, span=72, inside=True, cx=28.2, cy=27)
    k.add(pic(out))


@nc("East Carolina")
def east_carolina(k):
    single(k, "E", x0=134)
    p, gold, bone, dk = "#5a2f8e", "#e2c43a", "#ffffff", INK
    cross = "M9 32.4 C7 29.6 11 28.2 12.6 31 L53 47.4 C56.4 45.6 58.4 49 55.4 50.4 C55.6 54 51.2 54 51.2 50.8 L11.4 35.4 C8.6 37.2 6.8 34.2 9 32.4 Z"
    bones = path(cross, bone, stroke=gold, sw=2) + path(cross, bone, stroke=dk, sw=.8)
    hat = "M13.4 33 C13 27 16.6 26 18.6 21 C20.6 15 19 9 23 2.6 C24.4 .6 26.8 .2 27 3 C27.4 6 31.4 6 32 2.6 C32.6 -.4 35 0 37.6 1.6 C44.6 6.4 46.4 13 50 18 C54.6 23.6 58 26 57.4 32.4 C51 36.6 45 36 41 35 L22 31.6 C18.6 31.4 16 32.4 13.4 33 Z"
    out = path(hat, gold, stroke=dk, sw=3.6, join="round") + path(hat, p, stroke=gold, sw=2.2, join="round") + path(hat, "none", stroke=dk, sw=.6)
    out += bones + mirror("", 0) + f'<g transform="translate(65 0) scale(-1 1)">{bones}</g>'
    out += blob("23,31! 19,30 15.6,31.4! 18,34 17,38 16.6,41! 19,38.4 22,38.4 24,38.6!", gold, stroke=dk, sw=.7)
    out += g(lab(0, 0, "ECU", 8.4, gold, 14.4, SLAB, "900"), 31, 14.4, 1, rotate=-5)
    skull = "23.4,26! 23.6,21 28,18.4 33.6,18.6 39,20 41.4,25 41,30! 41.6,33 40,34.4 39,35! 39.4,39 38,43 33,43.6 28,43.4 25.6,42 25.2,39! 24.8,36.6 24.6,35.4 24.2,34.6! 22.8,32 22.8,28.6 23.4,26!"
    out += blob(skull, bone, stroke=dk, sw=1)
    out += blob("24,22.4! 27,18 36,16.4 41.4,24! 41.4,26 41,27.4 40.4,28! 37,21.6 30,20.4 24,22.4!", gold, stroke=dk, sw=.7)
    out += blob("24.2,26.6! 27,26.8 29.4,28.6 30.2,29.6! 29,32.6 25.6,32.6 24.4,30.6! 23.8,29 23.8,27.4 24.2,26.6!", dk) + blob("32.2,29.4! 34,27 37.4,25.2 39.4,25.2! 40,28.6 38,31.8 34.6,32 32.2,29.4!", dk)
    out += path("M30.2 35.2 L31.6 32 L33 35.4 L31.6 34.6 Z", dk) + pen("35.6,23.6 38.6,22.4", dk, .6)
    out += path("M26 37.2 C30 38.4 34.6 38 38 36.6 L37.2 40 C34 41 29.6 41 26.6 40.2 Z", dk) + "".join(rect(x, 37.9, 1.5, 2.3, bone, rx=.3) for x in (27, 28.9, 30.8, 32.7, 34.6))
    out += circle(42.6, 31.6, 1.9, "none", stroke=dk, sw=1.7) + circle(42.6, 31.6, 1.9, "none", stroke=gold, sw=.9)
    k.add(pic(out, -1, 0))


@nc("App State")
def app_state(k):
    single(k, "A", x0=132)
    y, e = "#f7e017", "#6b6c70"
    k.add(v.word("A", 34, 47, 42, 44, y, WHITE, s=10.4, ew=1.2, edge2=e, ew2=1.8),
          lab(55, 107, "APPALACHIAN", 12.6, INK, 88, SLAB, "800"))


# ------------------------------------------------------------------ mascots drawn for these plates

def flexing_bulldog(c="#eebb1e", dk="#2a2414", shade="#b98712", lt="#fbdc6a"):
    """A bulldog leaning at us with both fists on the ground, a spiked collar on."""
    arm = blob("25,28! 20,27.4 16.6,30.6 15.4,35.6! 11,35.6 8.4,39 8.2,43 8.6,47.4 11.6,49 14.6,48.2 16.4,45.6! 20,45.6 24.6,42.4 27,38!", c, stroke=dk, sw=1, join="round")
    arm += blob("17,33 20,30 24,29.6 21,34 17.6,36.6!", lt) + pen("16.4,45.6 17,41 15.4,35.8", dk, .7) + pen("20,40 23,37.6 24,34", shade, .8)
    arm += "".join(pen(f"{8.6 + i * .5},{38.6 + i * 3} {11.2 + i * .4},{38.4 + i * 3} {13},{39.4 + i * 3}", dk, .6) for i in range(3)) + pen("9.4,46.6 11,48", shade, .7)
    out = mirror(arm, 33.2)
    out += blob("22.6,29! 22,37 26,44.6 33.2,45.4 40.4,44.6 44.4,37 43.8,29!", c, stroke=dk, sw=1) + blob("23,34! 26,40.4 30,42 33.2,42.2 36.4,42 40.4,40.4 43.4,34! 43.6,40 39,44.6 33.2,44.8 27.4,44.6 22.8,40 23,34!", dk)
    out += "".join(poly([(x - 1, y), (x + 1, y), (x + dx, y + 2.2)], WHITE) for x, y, dx in ((26, 39.6, -.8), (29.4, 41.4, -.4), (33.2, 41.8, 0), (37, 41.4, .4), (40.4, 39.6, .8)))
    brow = path("M32.4 28.6 L31.6 26.6 C29.4 25.2 27 24.4 24.8 25 L25.6 27.4 C28 27 30.4 27.6 32.4 28.6 Z", dk) + pen("31.8,24.6 30.6,22.6 27.8,21.8", dk, .7) + pen("28.4,36.4 30.4,33.2 32.6,32.8", dk, .7)
    return out + fit("varsity.bulldog_face", 33.2, 30.4, w=21, h=None, c=c, shade=lt, dark=dk) + mirror(brow, 33.2)


def running_camel(c="#ee7f24", dk="#5a2c10"):
    """(behind, in front): a camel at full stretch to the right, neck out."""
    back = limb("29,17 22,17.4 17,18.2", c, dk, 1.3) + limb("30,22 26,24.6 22,27.6 19,30", c, dk, 2.6) + ellipse(18.2, 30, 2.7, 1.7, dk, rotate=-28) + ellipse(18.2, 30, 2.1, 1.2, c, rotate=-28)
    front = limb("43,23 47.4,26.6 51.6,27.8 54.6,29.4", c, dk, 2.4) + ellipse(55.2, 29.8, 2.7, 1.7, dk, rotate=24) + ellipse(55.2, 29.8, 2.1, 1.2, c, rotate=24)
    front += limb("37,24 41.6,26.4 41.4,29 37,29.4 34,28.8", c, dk, 2.2) + limb("32,24 34.6,27.6 38,29.8 42,29.6", c, dk, 1.9)
    body = "27.6,17! 30.4,16 32,12.4 35,10.9 38,12.4 41,16 44.4,16.9 47.4,15.6 49.4,12.9! 52,11.6 54.6,12 58.6,13.2 59.6,15 58.8,16.6 55.6,17 53,17.2! 51.6,20 48.4,22.4 44.6,23.6 40.6,25.4 35.6,25.8 30.6,25.2 27.4,22.4 27.6,17!"
    front += blob(body, c, stroke=dk, sw=.7) + blob("50.2,12.7! 49.8,10.8 51.4,10.4 52.2,11.8!", c, stroke=dk, sw=.6)
    front += circle(54.4, 13.6, .5, dk) + pen("56,15.8 58.6,15.4", dk, .4) + pen("33,20 36,23 41,22", dk, .5) + pen("34,13.6 36,13 38,14.6", "#ffb067", .8)
    return back, front


def longship(c="#215469", w=WHITE):
    """A Viking ship's horned prow under sail, a long pennant flying from its mast."""
    out = blob("36,23! 38,28 41.4,31.2 45.6,33.4! 39,32.4 33,33.4 28.6,36.6!", c)
    out += blob("12.4,47.2! 11,40 11.6,31 15.6,24.6 20.6,20.6 24.4,18.4! 26,15.6 27.6,12 29,8.6! 29.6,14 28.8,18.4 27.4,22! 30.4,18.4 32.8,13 34,7.6! 36,13 35.4,20 33,25.4 29.6,31 27,36 24.4,41.6! 23,45.6 21,47.6 19.4,46.4! 17,45.6 14.6,46.2 12.4,47.2!", c)
    out += path(sm("12,34.4 16,33.4 19.4,31.6 21,26.4 24.4,22.4 28.6,20.4", close=False) + sm("19.4,31.6 24,31.8 28.6,29.4 32,25", close=False) + sm("19.4,31.6 16.8,37 15.6,45.4", close=False) + sm("19.8,31.6 20,38 20.4,46", close=False) + sm("20,31.6 23,36.4 23.6,42", close=False),
                "none", stroke=w, sw=.8, cap="round")
    out += pen("15,18.6 20,17 24.4,14.2 22,20", c, .7) + line(19.6, 46, 19.6, 55, c, .6)
    out += poly([(44.8, 7.2), (30.6, 13), (31.8, 15), (35.4, 13.8), (22.2, 55), (24.6, 52)], w, stroke=c, sw=.7) + poly([(44.8, 7.2), (36, 13), (22.2, 55), (30.4, 36)], w, stroke=c, sw=.7)
    return out + g(lab(0, 0, "ECSU VIKINGS", 3.7, INK, 27, SANS, "900"), 34.4, 27.6, 1, rotate=-65)


def firebird(c="#8b1030", dk=INK, tan="#b3a589"):
    """A phoenix streaking down to the left like a comet, wings flung up behind it."""
    flames = "26.6,10! 20,12 14.6,17 12.6,22.6! 11,24 8,25.4 6,26! 9,26.4 10.6,26.4 11.4,26.2! 8,29.6 5,31.6 3,32.4! 9,32 13.6,29.4 16,26!"
    out = blob(flames, tan) + blob("16.6,17! 13,20 12,25 14.4,28.6! 15,24 16,20 20,16!", tan)
    out += blob("16,29.4! 11,31.6 6.4,34 3.4,38! 7,36.4 10,35.6 11.6,35.8! 9.6,37 8.4,38.4 8,39.4! 12,36.6 16,35 21,34!", tan) + blob("13.6,38.4! 18,34.6 24,33.4 30,32.4! 33,31.4 36,30 38,29! 35.6,33 31,35.4 26,35.8! 24,37 21,37.4 19.4,37.6! 20.6,36.6 21,36 21,35.6! 18,36.4 16,37.2 13.6,38.4!", tan)
    out += blob("22,15! 18,19.4 17,25 19,28.6 23,30.8 28.6,30.6!", dk)
    out += blob("51.4,3.4! 43,3.8 34.6,7.4 27,13 21.4,18.4 20.4,23.4 23,26.6! 25,24.6 28,24 29.4,24.4! 26,25.4 24.4,27 24.6,28.4! 30,31.4 38,29.2 45,25 51,19 55.6,11.4! 49,16.8 42.6,20.8 36,21.6! 36.4,18.6 40,17.2 44,15.2! 46,14.4 47,13.8 47.6,12.8! 46,13 45,13 44.6,12.8! 47,11.6 48.6,10.4 49.4,9! 45,10.4 41,12.6 38,13.6! 36,14.8 34,15.4 32.6,15.2! 35,9.4 42.6,5.4 51.4,3.4!", c, stroke=WHITE, sw=.5)
    return out + pen("22.6,20.6 25,16.4 29,12.8", "#c6405a", .7) + pen("31,27.8 38,25.8 44,22", "#c6405a", .7)


def horse_roundel(n="#1c3f77", w=WHITE, r=14.4):
    """A horse's head and streaming mane inside a disc, centred on (0, 0)."""
    out = circle(0, 0, r, w, stroke=n, sw=1.2)
    out += path(f"M0 {-r + 1.4} C-9 {-r + 1.4} -13 -7 -13 0 C-13 7 -9 11.4 -3.4 13.6 L-2 13.8 C-5 7 -3 -2 7 -10 C5 -12 3 -13 0 {-r + 1.4} Z", n)
    out += "".join(pen(p, w, 1.1) for p in ("-12,-3.4 -8.4,-6.6 -3,-8.6 1,-8.4", "-12.6,3 -9,-1.6 -4,-4.8 1.6,-6", "-10.6,8.4 -8.6,2.6 -4.4,-1.4 .6,-3.4", "-6.4,12 -6.4,6 -4,1.4 -1,-1"))
    neck = "8.6,-10.6! 9.4,-8.6 9.2,-7.6! 11.4,-6 12.4,-3 13.4,.4! 14.4,2.6 14.2,4.6 13.6,5.6 12.4,6.6! 10.6,6.6 9.4,5.6 8.4,4.2! 6,4 4,3.2 2.8,1.8! 1,5 .8,10 2.6,14! 0,14.6 -1.6,14.4 -3,14! -4.4,7 -1.6,-2.4 7,-8.2!"
    out += blob(neck, n, stroke=w, sw=.8)
    return out + ellipse(9.4, -3.6, .9, .6, w, rotate=30) + circle(12.8, 4, .5, w) + pen("10.6,5.6 12.2,5", w, .5) + pen("1,0 -.6,5 -.4,11", w, .8) + pen("6.6,-6 8,-7.6", w, .6)


def crouching_bulldog(w=WHITE, dk=INK, red="#e21a28", grey="#d5d8dc"):
    """A bulldog in a red sweater, nose to the ground, hindquarters bunched; facing left."""
    out = limb("54.6,31.6 57.6,32.4 58.6,30.4", w, dk, 1.6, .55) + blob("42,41! 47,37.6 53,36.6 57.6,35.4! 59.4,37 58.4,41 55.6,42.4! 50,43 45,45 41,45!", w, stroke=dk, sw=.9)
    out += blob("44,21! 50,23 54,28.6 53.6,34.4 51,39.6 45.6,43.4 41,47 35.6,47.4 31.4,45.4! 32,40 36,34 40,31!", w, stroke=dk, sw=1)
    out += blob("26,40! 28,46 32,47.4 37,47.6! 38.4,45 37.6,41.6 35,39.4!", w, stroke=dk, sw=.9) + pen("31,47 31.4,44.6", dk, .6) + pen("34,47.4 34.2,45", dk, .6)
    out += blob("20.6,21.4! 24,15.6 29.6,12.8 35,13 41,14.8 45.6,18 48.6,21.6! 46.4,26 44,30.4 42.6,31.4! 38.6,31 36,34.4 34.6,38! 32,41.4 30,43 28,43.4! 25,36 24,28 20.6,21.4!", red, stroke=dk, sw=1)
    out += pen("41,24 42.4,28 41.6,31", dk, .6) + pen("30,36 31.6,33 34,31.6", dk, .6) + arc_text("GWU", 21, 6, 4.4, WHITE, span=30, family=SLAB, weight="900", cx=33.4, cy=39)
    out += blob("22,21.6! 27.4,23.6 31.4,30 31.4,37 29,42.4 24,45.4!", dk)
    # the head: brow folds, a pushed-in nose, jowls that hang past the jaw
    out += blob("23.6,23! 19,20.6 14.6,22.4 12.4,25.4! 9.4,28 8.8,30.6 8.4,32.4! 5.4,34 4.4,37.4 5.4,39.6! 7.4,40.8 7.8,42.4 9.4,43.4! 14,45 19,45.6 22.4,44.4! 26.6,42.4 28.6,37.4 28,32 26.8,27 23.6,23!", w, stroke=dk, sw=1.1)
    out += blob("14.6,23.6! 15,20.6 17.6,18.6 20,18.4! 20.4,20.4 20,22 19,23.4!", w, stroke=dk, sw=.9) + blob("22,22.6! 25.4,21.4 28,23 28,26.4! 26,27.4 24,26 22,22.6!", grey, stroke=dk, sw=.8)
    out += blob("5,35.4! 6,32.6 9,31.6 10.6,33! 10.4,35.4 8,36.6 5,35.4!", dk) + blob("9.6,40.4! 13,37.6 17.4,36.4 21,37.2! 21.6,40 21.4,42.4 20.4,44.4! 16.4,45 12.6,44.4 9.4,43.4!", grey, stroke=dk, sw=.7)
    out += blob("11.4,29.8! 13.6,28.4 16.4,28.6 17.4,30! 16,31.8 13,32 11.4,29.8!", dk) + circle(13.6, 30.6, .55, WHITE) + blob("9.8,30.4! 12.4,28.8 15.4,27.4 19,27.4! 18.6,25.8 15,25 11.6,26.6 9.8,30.4!", dk)
    out += pen("17,33.4 20.6,30.4 22,26.8", dk, .7) + pen("10.6,34 13.6,34.6 17.4,33.6 21,34.6 22,38", dk, .8) + pen("15,24.4 18,23.6 20.4,24.4", dk, .6) + pen("11,33 15,32.8 19,31 21,28.4", dk, .6) + pen("8.4,37.6 11.6,35.8 15.6,35.6", dk, .6) + pen("24.6,31 25,36 23.4,41", dk, .6)
    return out + path("M11.6 40.4 L12.4 37.6 L13.8 39.6 Z M17 38.6 L18 36 L19 38.4 Z", WHITE, stroke=dk, sw=.4) + "".join(circle(x, y, .35, dk) for x, y in ((9.4, 38), (11, 37), (9.8, 36.6)))


# ------------------------------------------------------------------ NC A&T to High Point

@nc("NC A&T")
def nc_at(k):
    single(k, "T", x0=139)
    y, e = "#f3c81f", "#6d6a52"
    k.add(lab(57, 63, "A&T", 30, WHITE, 58, OLDSERIF, "700", stroke=e, sw=3.4), lab(57, 63, "A&T", 30, y, 58, OLDSERIF, "700", stroke="#c39a12", sw=.6), pic(flexing_bulldog()))


@nc("Auburn University")
def auburn(k):
    paired(k, "AU", w=21)
    o, n = "#ee6a25", "#10284f"
    u = "M21.4 57 H35.6 V62.4 H32 V82 C33 90 63 90 64 82 V62.4 H60.4 V57 H75 V62.4 H72.4 V84 C71 102 25 102 23.6 84 V62.4 H21.4 Z"
    a = "M42.6 51 H53.6 L69.8 81.4 H75.4 V86.6 H54.6 V81.4 H58 L55 75.4 H41 L38 81.4 H41.6 V86.6 H20.8 V81.4 H26.6 Z"
    art = outlined(u, (o, 4.6), (WHITE, 2.2), (n, 0)) + outlined(a, (o, 4.6), (WHITE, 2.2), (n, 0)) + path("M48.1 60.4 L52.6 69.4 H43.6 Z", WHITE, stroke=o, sw=1)
    k.add(g(art, -5.6, -20.4, 1.26))


@nc("Campbell University")
def campbell(k):
    paired(k, "CU")
    c, dk = "#ee7f24", "#2a1c14"
    back, front = running_camel()
    cee = v.word("C", 28.6, 5.4, 19.6, 26.6, dk, "#ee7f24", s=4.6, ew=.5, foot=False)
    bar = rect(28.1, 9, 5.6, 19.4, c) + rect(28.6, 8, 4.6, 21.4, dk)
    k.add(pic(back + cee + front + bar), lab(64, 101, "CAMPBELL", 15.6, c, 80, OLDSERIF, "700"), line(24, 103.6, 104, 103.6, "#7d7468", 1), lab(64, 110.6, "UNIVERSITY", 7, c, 78, OLDSERIF, "700"), line(24, 113, 104, 113, "#7d7468", 1))


@nc("Clemson University")
def clemson(k):
    flight(k, chars=k.number(4) + "C", x0=130, x1=286)
    o, p = "#f58a4b", "#5b2d86"
    k.add(g(v.paw(p), 60.2, 76.6, .73), g(v.paw(o), 63, 78.4, .73))


@nc("Davidson College")
def davidson(k):
    paired(k, "DA", x0=117, x1=244, w=20)
    r = "#cf1f2b"
    k.add(lab(46, 73, "D", 33, r, 23, OLDSERIF, "700"), lab(59, 80, "C", 33, WHITE, 21, OLDSERIF, "700", stroke=WHITE, sw=2.6), lab(59, 80, "C", 33, r, 21, OLDSERIF, "700"),
          lab(56, 95, "DAVIDSON", 16.4, INK, 98, OLDSERIF, "700"), lab(56, 106, "COLLEGE", 11, INK, 58, OLDSERIF, "700"))


@nc("Elizabeth City State University")
def elizabeth_city(k):
    paired(k, "EC")
    k.add(pic(longship(), 0, -1, .93), lab(82, 117, "ECSU", 22, "#1c4a60", 47, BLOCK, "900"))


@nc("Elon University")
def elon(k):
    paired(k, "EU")
    m = "#8b1030"
    k.add(pic(firebird()), lab(50, 105, "ELON", 11.4, m, 71, SLAB, "900", stroke=m, sw=.7), lab(50, 113.6, "PHOENIX", 5.4, INK, 60, OLDSERIF, "700", style="italic"))


@nc("Fayetteville State University")
def fayetteville(k):
    paired(k, "FS")
    n = "#1c3057"
    let = []
    for ch, x, y, size, w in (("B", 26, 73, 39, 17), ("R", 39.6, 71, 28, 13), ("O", 50.6, 67.6, 25, 11.4), ("N", 61, 66.6, 25, 11), ("C", 71, 67.6, 25, 10), ("O", 81, 71, 28, 11.6), ("S", 94, 73, 39, 15.6)):
        let.append((x, y, ch, size, w))
    word = lambda c, sw: "".join(lab(x, y, ch, size, c, w, OLDSERIF, "700", stroke=c, sw=sw) for x, y, ch, size, w in let)
    curl = lambda c, sw: "".join(path(d, "none", stroke=c, sw=sw, cap="round") for d in ("M22 70 C15 75 14.6 87 22 88.4 C29 89 32 80.6 26.4 79 C23 78.6 22 82 24 83.4", "M98.6 68 C106 74 105.4 87 98 88.4 C91 89 88 80.6 93.6 79 C97 78.6 98 82 96 83.4"))
    k.add(curl(n, 6), word(n, 4), curl(WHITE, 3.4), word(WHITE, 1.4), lab(60, 45.6, "FAYETTEVILLE STATE", 6.6, n, 47, CONDENSED, "900", stroke=n, sw=.3), g(horse_roundel(), 60.4, 87.4, 1.52))


@nc("Florida State University")
def florida_state(k):
    paired(k, "NL")
    k.add(g(v.profile_roundel("#7d1233", "#c9b07a", "#ffffff"), -.2, -31, 1.42))


@nc("Gardner-Webb University")
def gardner_webb(k):
    paired(k, "GW", w=22)
    k.add(pic(crouching_bulldog(), 0, -4))


@nc("Georgia Tech")
def georgia_tech(k):
    paired(k, "GT")
    gold, n = "#eeb21c", "#17171b"
    gee = "M54 76V84C46 84 47 81 41 80C32 80 27 86 27 92C27 99 33 102 41 102C46 102 49 100 50 97V94H43V89H57V96C56 104 50 109 40 109C27 109 18 103 18 92C18 81 27 74 38 74C44 74 47 76 49 78L50 76Z"
    art = outlined(gee, (n, 5), (WHITE, 2.6), (gold, 0), join="round") + v.word("T", 45, 86, 31, 25, gold, WHITE, s=7, ew=1.1, edge2=n, ew2=1.2)
    bee = tn_college._hornet().replace("#c9a227", "#f2b41e").replace("#101426", "#17171b")
    k.add(g(art, 6, -.6, .99), g(bee, 25, 1.4, .93))


@nc("High Point University")
def high_point(k):
    paired(k, "HU")
    p, t = "#5a4a9c", "#4a3f8a"
    hall = rect(23, 64, 12, 13, p) + rect(75, 64, 12, 13, p) + rect(35, 66, 40, 11, p) + rect(46, 63, 18, 14, p)
    hall += path("M22 64 H36 L34.6 61.6 H23.4 Z M74 64 H88 L86.6 61.6 H75.4 Z M35 66 H46 V64.4 H35 Z M64 66 H75 V64.4 H64 Z M44.6 63 L55 58.4 L65.4 63 Z", p)
    hall += path("M51.4 60 V52.6 H58.6 V60 Z M52.4 52.6 V48.4 H57.6 V52.6 Z M53 48.4 C53 46 57 46 57 48.4 Z M54.6 46.6 L55 39 L55.4 46.6 Z", p) + rect(53.6, 54, 2.8, 4, WHITE) + circle(55, 50.6, 1, WHITE)
    hall += "".join(rect(x, y, 1.5, 3.2, WHITE) for y in (66.6, 71.8) for x in (25, 28.2, 31.4, 37.6, 40.6, 43.4, 65.2, 68, 71, 77, 80.2, 83.4)) + "".join(rect(x, 64.6, 1.2, 9.6, WHITE) for x in (48.4, 51.6, 54.4, 57.2, 60.4)) + rect(22, 77, 66, 1.4, p)
    k.add(hall, lab(64, 94.6, "HIGH POINT", 16, t, 83, "Futura,'Avenir Next',Optima," + SANS, "500"), lab(64, 109, "UNIVERSITY", 16, t, 83, "Futura,'Avenir Next',Optima," + SANS, "500"))


# ------------------------------------------------------------------ mascots, second half

def crowned_lion(gr="#0f4a2c", y="#f3c63a", lt="#fbe9a0"):
    """A crowned lion standing tall and looking right, his mane down his chest."""
    out = limb("37,24 40.6,23.4 42,20 39.4,18.4 38.4,15.8 41,14.6 43.4,16.4", y, gr, 1.5, .6)
    out += blob("27,18! 32,17.6 36,20 37.6,24! 37,27 38,30 39.6,32! 30,32 22,32 18,32! 21.6,28.6 23,25!", y, stroke=gr, sw=1)
    out += blob("31,24! 33.6,25.4 34.6,28.6 34.4,32! 31,32 28.6,31.6 26.6,31!", "#f0a52a") + pen("28.6,19 28,24 24.4,28 21,31.4", gr, .9)
    out += blob("25,6.6! 20,9 17.4,14 17.6,18! 15,19 13,21.4 13.6,24.6! 15.6,25.4 17.6,24.4 18.6,23! 18.6,26 20,28 22.6,28.6! 26,26 29,21 29.4,16.6! 31.4,12 30,7 25,6.6!", lt, stroke=gr, sw=1)
    out += "".join(pen(p, gr, .8) for p in ("23.6,8.6 20.4,13 20.4,19 22,24", "25,11 23,15 23.4,20 25,23.4", "27,14.4 26,17 27,20", "17.6,18 17,21 15,23"))
    out += blob("25.4,7! 28,5.8 31,6.4 32,8.4! 33.4,10 34,11.6 33,12.8! 32.6,14.6 31,15.8 29,16! 27,14.6 25,11 25.4,7!", y, stroke=gr, sw=.9)
    out += pen("28.6,9 30.8,9.4", gr, .8) + blob("30.6,9.6! 33,9.4 35,10.4 35.4,12! 35.2,13.2 34,13.4 33.4,13.2! 34,15.4 32.6,16.4 30.6,16! 29.4,14 29.6,11.4 30.6,9.6!", lt, stroke=gr, sw=.7) + blob("33.6,9.8! 35,9.8 35.8,10.6 35.4,11.8! 34.4,11.6 33.6,11 33.6,9.8!", gr) + pen("30.8,13.4 33.4,13.2", gr, .8)
    return out + path("M25 6.6 L24.2 2.6 L26.6 4.4 L28.4 1.8 L29.8 4.4 L32.4 3 L31.4 6.8 C29.4 5.8 27 5.8 25 6.6 Z", y, stroke=gr, sw=.7, join="round")


def swooping_eagle(c="#c0103c", w=WHITE):
    """An eagle dropping in to land, wings thrown up, talons out; facing right."""
    out = blob("39.4,18! 38,12.6 41,8.6 44.6,6.4! 46,5 47.4,4 48.8,3! 48.6,5 49.6,5.4 50.4,4.4! 51,8 49.6,11.4 47.6,13.4! 46,16.6 43.4,19 41.6,22!", c)
    out += blob("14,6.8! 19,4.6 25,6 30,9.4! 34.6,12 37.6,17 38.4,22! 40.4,24.4 42.4,26.6 43.4,29! 40,32 34.4,31 31.6,27.4! 30,22 28.6,17 25,12.4! 21.6,9.4 17.6,8.8 14,6.8!", c)
    out += blob("33,27.4! 27,28.8 21,29.2 16.8,30.4! 18.4,31.2 19.4,31.6 20.4,31.8! 19.6,32.6 19.4,33.4 19.6,34! 21.4,34 22.4,34.2 23.2,34.6! 23,35.6 23,36 23.4,36.4! 28,37.2 33,36.4 37,34!", c)
    out += blob("32,27! 36,23.6 41,24 44,28! 46,31 46,34 44,36.4! 40,38 35,36 32,31!", c)
    # flight feathers, neck, leggings
    out += "".join(pen(p, w, .45) for p in ("17,6.6 25,9 31,15 33.4,22", "20,7 27,11 32,18", "24.6,11.4 28,12.4", "26.4,14 30,14.4", "27.8,16.6 31.4,16.8", "29,19.6 32.6,19.4", "29.8,22.4 33.6,22", "40.4,16.6 43,11 48.4,6", "41,19 45,13.6 49.6,8.4", "42.6,10.6 45,10.8", "41,13.6 44,13.4", "20,31 27,30.6 33,30", "22,33 28,33 34,32.4", "24.4,35.2 30,35 35,34"))
    out += blob("40,24! 43,22.4 47,22.8 48.6,25! 48.6,28 46,29.6 43.6,29.4! 41.4,28 40,26.4 40,24!", w, stroke=c, sw=.8) + blob("47.8,23.8! 50,23.4 51.6,25 51,28.2! 50,26.8 49,26.6 47.8,26.8!", c)
    out += circle(46, 25.2, .55, c) + pen("44.6,24.2 46.8,24", c, .4) + blob("38,32! 40,31.4 41.6,32.4 41.4,34.6! 39.6,35.4 38,34.6 38,32!", w)
    return out + "".join(pen(p, c, .9) for p in ("39.4,34 39.6,37.4 38,39.4", "39.6,37.4 40.6,39.6", "39.6,37 42,38.6", "43.6,34.6 46,36 48.4,35.4", "46,36 47.4,37.8", "46,36 47,34.2"))


def shrine_lion(w=WHITE, n="#0b2358"):
    """A mountain lion in stone, resting on a rock and looking left."""
    out = blob("18.6,20.8! 22,19.4 26,18.6 28.6,17.4! 32,18.4 38,18.8 41.6,19! 47,19.6 51,20.2 53.4,20.8!", w)
    out += blob("29.8,18.6! 33,17.4 35.4,17 36.8,15.8! 35.6,14.6 35,12.8 35.2,11.4! 39,11.6 44,11.6 48.4,12.8! 52,14 53.6,16.4 53.4,19.6! 47,20 41.6,19.6 38.4,17.8! 36,19.4 32.4,20 29.8,18.6!", w)
    out += blob("27,9.4! 27.6,7.8 28.4,7.6 29.4,8.4! 31,7.8 32.8,8 33.8,8.6! 34.8,7.6 35.8,8 35.8,9.6! 36.4,11.6 35.4,13.6 33.6,14.4! 32,15.6 29.8,15.4 29,14.2! 27.4,13 26.8,11 27,9.4!", w, stroke=n, sw=.5)
    out += pen("28.6,10.8 30.4,11.4", n, .7) + pen("32.4,11.4 34.2,10.8", n, .7) + path("M30.4 13.2 H32.6 L31.4 14.2 Z", n) + pen("36.6,12.6 38.8,15.4 38.4,17.8", n, .6)
    return out + pen("46.4,13.4 44.6,16 46.6,19.2", n, .6) + pen("49.6,18.6 51.4,16.8", n, .5) + pen("31.4,18.4 33,19.2", n, .4)


def boiler_special(gold="#cf9f2f", dk="#1c1a1b", grey="#9a9ca0"):
    """A steam engine running at us with its smoke laid back to the left, on a
    pointed name board."""
    smoke = "7.4,31! 12,27 17,22 20,17.6! 20.6,12 22.6,7 26,4! 28.6,1.4 33,.6 36.6,1.8! 41,2.4 43.6,5 42.8,8.4! 40,6.6 36.6,6.4 34.4,8.4! 34,12 31.6,14.6 29,16.4! 25,19 21,22.6 18.6,26! 15,28.6 11,30.4 7.4,31!"
    out = blob(smoke, WHITE, stroke=grey, sw=.8) + pen("24,10 27,6.4 31,4.4", grey, .6) + pen("22.4,15.4 25.6,12 29,10", grey, .6)
    # boiler running back to a gold cab, then the smokebox front
    out += blob("21.6,20.4! 24,16.6 27,15 31,14.6! 33,17 33,21 31.4,24! 27,24 23.6,23.6 21.6,20.4!", dk) + blob("22.6,18.6! 25,15.8 28,15 30.6,15.2! 29.4,17.4 26.6,18.6 23.8,20.4!", gold, stroke=dk, sw=.5)
    out += path("M34.4 13.4 L35 9.6 C33.6 8.6 33.6 7 35 6.4 C37.4 5.6 40 5.8 41.4 6.8 C42.6 7.8 42 9 41 9.8 L41.8 13.4 Z", dk) + pen("34.8,8.2 38,7.4 41.4,8.2", grey, .6)
    out += circle(39.2, 18, 7.2, grey) + circle(39.2, 18, 6.6, dk) + circle(39.2, 18, 5, "none", stroke=grey, sw=.5) + circle(39.2, 17.8, 3, gold, stroke="#f3dc9a", sw=.6) + circle(39.2, 17.8, 1.4, WHITE)
    out += "".join(circle(round(39.2 + 5.8 * math.cos(a), 2), round(18 + 5.8 * math.sin(a), 2), .35, gold) for a in (i * math.tau / 12 for i in range(12)))
    out += path("M25 20.6 H30 V24.4 H25 Z M47.4 21 H50.4 V24.4 H47.4 Z", dk) + circle(28, 21.6, 1.5, grey) + circle(28, 21.6, .8, dk)
    board = "M24 24 L40.8 23.4 L53.2 24 L55.2 33 L41.6 45.4 L22.4 32 Z"
    out += path(board, dk, stroke=dk, sw=2, join="round") + path(board, dk, stroke=gold, sw=.7, join="round") + path("M40.9 24 L41.6 44.4", "none", stroke=gold, sw=.6)
    # the letters grow toward the ridge of the board
    let = lambda ch, x, y, w, h, skew, c: f'<g transform="translate({x} {y}) skewY({skew})">{lab(0, 0, ch, round(h / .76, 1), c, w, BLOCK, "700", "start")}</g>'
    left = "".join(let(*a, 16, gold) for a in (("P", 24.6, 32.6, 4.8, 7), ("U", 29.8, 35.6, 5, 10), ("R", 35.2, 38.8, 5.2, 13.4)))
    return out + left + "".join(let(*a, -18, gold) for a in (("D", 42, 40.2, 4.4, 14), ("U", 46.8, 37.2, 3.8, 10.8), ("E", 51, 34.2, 3, 7.6)))


def spartan_guard(n="#17305f", gold="#f3cf2f", w=WHITE, sh="#a9bcd8"):
    """A Spartan in an open helmet with a swept crest, three quarters to the right."""
    out = "".join(blob(p, w, stroke=n, sw=.9) for p in ("31.6,29.6! 31,26.4 33,23.6 36.6,22.4!  39.6,21.6 41.4,22 43,22.6! 40.4,24.4 39.4,27 39.4,29.6!", "28.6,31! 28.4,28 30.4,25 34.4,23.4! 36.4,24.4 35.4,27.6 35.4,30!"))
    out += pen("31,29 32,26.4 34,24.6", gold, 1) + pen("36.6,28.6 37.4,26 39.6,23.8", gold, 1)
    out += blob("28,33! 29.4,29.6 34,28 38.6,28.8 42.6,31 44,36.8!  43.6,37.6 43,37.8 42.4,37.6! 42.6,42 42,45.6 39.6,48.4! 37.4,49.8 34.6,49.4 32.4,47.4! 29.6,45.6 27.6,43 27,39.6 27,36 28,33!", n, stroke=n, sw=.8)
    out += blob("30.4,38! 34,37 38.6,37.2 42,38.2! 42.6,41 42,44.6 40,47.2! 37.6,48.6 35,48 33.2,46! 31,44 30.4,41 30.4,38!", w)
    out += blob("30.6,38.4! 32.6,40 33.4,43 33.6,46.4! 31.4,44.4 30.4,41.4 30.6,38.4!", sh) + blob("36.4,45.4! 38.4,44.8 40,45 41,45.4! 40,47.4 37.6,48.4 35.6,47.8!", sh)
    out += blob("29,35.4! 30.6,31.6 35,30.4 39.6,31.6! 42,33 43,34.8 43.2,36.2! 38.4,34.8 33.4,34.6 29,35.4!", gold, stroke=n, sw=.6) + pen("30.4,33.8 34.6,32.2 40.4,33.6", w, .8)
    out += blob("28.2,36.4! 29.6,37 30.2,38 30.2,39.6! 30.6,42.6 31.4,45 32.6,46.4! 30,45 28,42.4 28,39.4 28.2,36.4!", gold, stroke=n, sw=.5)
    out += path("M33.6 39.6 L37 40 L36.6 41 L34 41 Z M39.4 40 L42 39.6 L41.8 40.8 L39.6 41 Z", n) + pen("38.2,39.8 38.8,42.6 37.6,43.2", n, .6)
    return out + pen("35.6,45 38,44.4 40.2,44.8", n, .7) + pen("33.4,38.8 36.8,39", n, .5)


def braided_profile(k_="#211e20", gold="#c08a2e", w=WHITE):
    """An anonymous long-haired figure in a circle, looking left, feathers at the
    crown and beside the face."""
    out = circle(32.6, 16.2, 15.6, w, stroke="#6d6e72", sw=.9)
    out += blob("33,6! 35.4,2.6 40,1.6 44,4.6! 45.4,7 44.8,9 43.6,9.8! 40.6,8.4 36.4,7.2 33,6!", gold, stroke=k_, sw=.6) + pen("35.6,5.4 39.6,4.4 43.4,6.6", k_, .5) + pen("37,3.4 39,5.4", k_, .4) + pen("40.4,3 41.4,6", k_, .4)
    out += blob("44,9.4! 47,11.4 48,15 47.4,19! 46,21.4 44.4,20 43,17!", gold, stroke=k_, sw=.6) + pen("45,11 46.4,15 46.4,19", k_, .4)
    out += blob("27.4,12! 28,7.6 32,5.6 36.6,6.4! 41.6,8 44,12 44.6,17! 46,20 45.6,23.6 44,26! 42.4,28 41,28.4 40,28.6! 36,28.8 33,28 31.6,25!", k_)
    out += blob("28,9.6! 30.4,7.4 33.4,8 34.6,10.6! 35,14 34.4,18 33,21! 32.4,23.4 33.4,26.4 35,28.8! 32,29.2 29.6,28.8 27.4,27.8! 28.8,26 29,24 28.4,22.8! 27,22.8 26,22.2 25.8,21! 25.4,19.8 25.4,19 25.6,18.2! 24.8,17.8 24.6,17.2 25,16.4! 25.6,15.2 26,14.2 26,13.2! 26.2,11.6 27,10.4 28,9.6!", w, stroke=k_, sw=.7)
    out += pen("26.4,13.4 28.2,12.8", k_, .7) + pen("30,13 32.2,13", k_, .7) + pen("30,14.6 32,14.4", k_, .6) + pen("26.6,14.8 27.8,14.8", k_, .5) + pen("28.4,13.6 27.6,17 28.6,17.6", k_, .5) + pen("26.4,19.8 28.6,19.4 29.8,19.8", k_, .7)
    out += blob("32.6,9! 35.4,12 35.6,18 33.4,22! 36,20 38,14 36.6,9!", k_)
    for d, c in (("25.2,14! 21.4,17.4 18.4,21.4 17.2,27! 17,29.6 18.4,30.4 19.4,30! 21.6,26 24,21 25.2,14!", k_), ("25.6,15.6! 22.6,19.6 21.4,25 22,30.6! 23,32 24,31.6 24.6,30.6! 26,25.6 26.6,20 25.6,15.6!", gold)):
        out += blob(d, c, stroke=k_, sw=.6)
    return out + blob("22,26.6! 21.6,29 22,31 23,31.8 24.6,30.4 25.2,26.6!", k_) + pen("24.8,17.4 23.6,23 23.4,30", k_, .4) + pen("23,18 20.4,22.6 18.8,28.6", gold, .5)


def seahawk(n="#0f2a50", t="#1d7a68", y="#f5cf2a", w=WHITE):
    """A sea hawk's head from the front on a pointed badge, wings making its shoulders."""
    out = path(sm("14,8.4! 18,8.6 21,8 21.6,6.6! 22.4,4.4 24,3.6 25.2,3.8! 26,2.4 27.6,1.8 28.8,1! 30,1.8 31.6,2.4 32.4,3.8! 33.6,3.6 35.2,4.4 36,6.6! 36.6,8 39.6,8.6 43.6,8.4! 40,14.6 36,21 32.6,27! 30,28 27.6,28 25,27! 21.6,21 17.6,14.6 14,8.4!"), t)
    half = blob("28.8,3.6! 25.6,5 23.4,7.4 22.6,10! 21,10.8 19.6,10.8 18.4,10.6! 21.4,15.6 24.6,21.4 27.4,26.4! 27.8,26.8 28.4,26.8 28.8,26.8!", n)
    half += blob("28.8,5.6! 27,6.4 26.4,8.6 26.6,11! 25.4,10.6 24.6,9.6 24.2,8.8! 23.6,11.6 24.4,14 25.8,15.8! 26.4,17 27.4,17.2 27.6,18! 28,16.4 28.4,15.4 28.8,15!", w) + blob("24,16! 25.4,16.4 26.8,17.6 27.4,19.4! 25.6,19.6 24.4,18.2 24,16!", y, stroke=n, sw=.4) + circle(25.8, 17.8, .45, n)
    half += blob("28.8,18.6! 27.6,19 26.6,19.8 26,20.8! 27.4,21.4 28,23 28.8,25!", y)
    return out + mirror(half, 28.8) + pen("28.8,19.4 28.8,22.4", "#b88f12", .4)


def deacon(k_=INK, w=WHITE, grey="#c9cace"):
    """A lantern-jawed old gent in a tall top hat, grinning and glaring to the right."""
    ol = dict(stroke=k_, sw=.9)
    out = blob("20.6,37.6! 20.6,40 18.6,41 17.2,42! 16.4,44.4 17,46 18.4,46.6! 23,47.4 28,46.8 32,45.4!", w, **ol) + pen("17.4,42.2 13.6,41.8 10.8,42.2", k_, .8) + pen("19.4,43.6 24,44 28.6,43", k_, .5)
    out += blob("22,26! 18.4,24.6 16.4,27.6 16.8,31! 17.2,35 18.6,38 20.6,38.6! 22.4,38 23,35 22.8,31!", w, **ol) + pen("21.4,28 19,28.4 18.8,31.6 20.6,33.4 20.2,35.6", k_, .6)
    out += blob("20.8,22.6! 21.4,28 21.6,33 22.6,36.4! 25,40 28.6,42.6 32.6,44.6! 36,46.6 39,48.4 42,49.2! 45,49.6 47,48.4 48,46.4! 49,43.6 46.8,42 45.6,40! 44.8,38.4 45,37 44.4,36! 43.6,32 41.6,27 40.6,23.4!", w, **ol)
    # brows, the glare, a hooked nose, a wide grin and a jutting chin
    out += pen("25,28.6 27.6,24.6 31.6,25.4", k_, .8) + blob("28.4,28.6! 31,27.4 34.4,28.2 36.8,30.2! 35,31.8 31,32 28.4,28.6!", k_) + circle(33.6, 29.8, .6, w) + pen("27,30.4 29.4,33 33,33.2", k_, .6) + pen("36,25.2 38.4,24.6 40,26", k_, .8)
    out += blob("37.6,29.4! 40.4,28.6 42.4,30 44.2,32! 44.6,33.6 43.6,34.4 42.6,34.4! 41,35.6 38.4,35.4 37,34! 36,32 36.6,30.6 37.6,29.4!", w, **ol) + pen("38,33 39.2,32 39.4,33.8", k_, .6)
    out += blob("26.4,32.6! 28.4,35 31.4,35.6 34.6,35.4! 38.4,37 41.6,37 44,36.2! 42.6,39 38.6,41.4 34,42! 29.6,40.6 27.4,37 26.4,32.6!", k_) + blob("29.2,35.8! 33,37 38,38 42,37.4! 40,39.6 37,40.6 34.2,40.8! 31.6,39.8 30,38 29.2,35.8!", w)
    out += pen("30.4,38 34.6,39.2 40.4,38.8", k_, .4) + "".join(line(x, a, x - .3, b, k_, .4) for x, a, b in ((32, 36.8, 39.8), (34.4, 37.4, 40.6), (36.8, 37.8, 40.4), (39.2, 37.8, 39.6))) + pen("37.6,44.6 40.4,45.6 43,45", k_, .6) + pen("24.6,34 25,37 26.6,39", k_, .6)
    # the hat
    out += blob("15,20.6! 15.6,18.6 19,18.4 22.4,18.8! 28,19.6 36,21 41.4,22.4! 45,23.4 47.2,25.4 46.6,27! 45.4,28.6 42.6,28 40.4,26.6! 34,23.8 26,22.6 20,23.4! 16.6,23.4 14.6,22.2 15,20.6!", k_)
    out += blob("21.4,6.8! 26,4 36,4 43.6,9.4! 41.6,12.6 40,16 39.6,21! 34,19.4 28,18.4 23,18.4! 23.6,14 22.8,10 21.4,6.8!", k_) + blob("23.2,15! 28.6,15 34.6,16 39.8,17.6! 39.6,19 39.6,20 39.4,21! 34,19.4 28,18.4 23,18.4!", w, stroke=k_, sw=.5)
    return out + pen("35.4,6.4 34.2,11 34,14.4", w, .9) + pen("39.6,9.2 38,12", grey, .5)


def charging_ram(red="#d81e2e", k_=INK, w=WHITE, grey="#b9bcc2"):
    """A ram with its head down to the right, one great curled horn filling a disc."""
    # the far horn, then the near one: a heavy ridged curl round a dark hollow
    out = blob("40,6.4! 45,8 47.6,13 46.6,19! 46,22 45,24 43.6,25.4! 42.4,19 41,12 40,6.4!", red, stroke=k_, sw=1) + pen("42.6,9.8 45.6,9.4", k_, .6) + pen("43.4,13.4 47,13", k_, .6) + pen("44,17.4 46.8,17.8", k_, .6)
    out += circle(29.6, 16.8, 13.6, red, stroke=k_, sw=1.2)
    for i in range(13):
        a = math.radians(-62 - i * 21)
        c, s = math.cos(a), math.sin(a)
        c2, s2 = math.cos(a - .13), math.sin(a - .13)
        out += path(f"M{29.6 + 13.4 * c:.2f} {16.8 + 13.4 * s:.2f} Q{29.6 + 11 * c2:.2f} {16.8 + 11 * s2:.2f} {29.6 + 7.6 * c:.2f} {16.8 + 7.6 * s:.2f}", "none", stroke=k_, sw=.8, cap="round")
    out += pen("20.6,10 24.6,6.4 29.6,5.2", "#f28a90", .8)
    out += circle(29.6, 17, 7.7, k_) + blob("24.8,22! 23.4,17.6 25.4,13.2 30,12! 33.4,11.4 36,12.8 37,15! 33,14.6 29.6,16 29,19.4! 28.8,21.8 29.8,23.4 31.6,24.4! 28.6,25 26,24.2 24.8,22!", red, stroke=k_, sw=.8) + pen("25.2,17.4 28.8,18.6", k_, .6) + pen("27.2,13.6 30,16", k_, .6)
    # ear, then a wedge of a face: flat poll, straight bridge, squared muzzle
    out += blob("34,15.4! 31.6,13.8 28.4,14.6 26,17.2! 29,18.8 32,18.6 34,17.4!", w, stroke=k_, sw=.9) + pen("28,16.8 32,16", grey, .8)
    out += blob("34.4,11.4! 37,10.4 39.6,10.8 41.4,12.4! 47.4,25.8! 48.4,27.6 48,29.6 46.6,30.8! 45,32.4 42.6,32.8 41,32! 39.4,31 38.4,29.6 37.6,27.6! 34.6,26 32.4,22.6 32.4,18.4! 32.4,15.4 33,13 34.4,11.4!", w, stroke=k_, sw=1.1)
    out += blob("32.8,18.6! 34.6,21.6 36.6,24 39.6,25.4! 39,26.6 38.4,27.4 37.8,27.6! 34.8,26 32.6,22.6 32.8,18.6!", grey) + blob("41.2,13.2! 43,17.4 44.8,21.4 46.4,25.2! 44.6,24 42.4,19 41.2,13.2!", grey)
    out += blob("35.4,15.6! 37.6,16 39.8,17.2 41,19.4! 39,20 36.6,19 35.4,15.6!", k_) + circle(38.8, 18.2, .5, red) + pen("34.6,14.4 38,14.8 41.4,17.8", k_, 1.1)
    out += pen("40.4,25.6 43.6,25.2 46.6,25.6", k_, .6) + blob("45,26.6! 46.6,26.4 47.4,27.4 47,28.6! 46,28.6 45.2,27.8 45,26.6!", k_) + pen("40.4,29.8 43.4,29.6 46.6,30.6", k_, .8) + pen("37.4,22.4 39.4,24.4", k_, .5)
    return out + blob("39,30.8! 39,33 40,35.4 41.6,37! 42,35 42.8,33.6 43.6,32.6! 42,32.6 40.4,32 39,30.8!", w, stroke=k_, sw=.8)


def sketched_crest(m="#8f2f4c", lt="#d9b3bf"):
    """An ink-drawn college arms: a tapering shield under a scroll, a torch above."""
    out = path("M21 11 C21 22 26 31 34.6 38 C43 31 48.4 22 48.6 11 Z", WHITE, stroke=lt, sw=1.6) + path("M23.6 12 C24 21 28 29 34.6 35 C41 29 45.4 21 46 12 Z", "none", stroke=m, sw=.5)
    out += path("M21 8.4 C24 6.2 27 8.2 34.6 7.6 C42 8.2 45.4 6.2 48.6 8.4 L48.4 12 C45 10.4 41 12.2 34.6 11.6 C28 12.2 24.4 10.4 21.2 12 Z", "#f3e3e8", stroke=m, sw=.6) + path("M24 9.8 H45.6", "none", stroke=lt, sw=.8)
    out += path("M34.6 12 V35 M35.6 12 V34", "none", stroke=m, sw=.6) + path("M24.4 22 H34.6", "none", stroke=lt, sw=.7)
    out += circle(29.4, 16.6, 3, "none", stroke=lt, sw=.8) + pen("27.4,14.6 31.4,18.6", lt, .7) + pen("31.4,14.6 27.4,18.6", lt, .7) + path("M28 24 L33 24 V32 L29 28 Z", lt, .6)
    out += blob("36.4,16.4! 39,14.6 41,15 44.6,13.6! 44,19 42,23.4 39.6,26.6! 38.4,24 37,21 36.4,16.4!", m, opacity=.6) + pen("37.6,18 40.4,20 43,17", WHITE, .5) + pen("38,22 40,23 41.6,21.6", WHITE, .5) + circle(39.6, 13.8, .8, m) + circle(42.4, 12.9, .8, m)
    return out + path("M33.8 9 L34.2 5.4 H35.2 L35.6 9 Z", m) + blob("34.7,5.6! 33.4,4.6 33.8,3.2 34.8,1.6! 35,3 36.2,3.8 34.7,5.6!", m)


def bear_track(c="#8c2340"):
    """One pad and four toes, about 5 units across."""
    return ellipse(0, .8, 1.9, 1.5, c) + "".join(ellipse(x, y, .5, .8, c, rotate=r) for x, y, r in ((-2.4, -1.4, -30), (-.9, -2.3, -8), (.8, -2.3, 8), (2.3, -1.4, 30)))


# ------------------------------------------------------------------ Lenoir-Rhyne to UNC Wilmington

@nc("Lenoir-Rhyne University")
def lenoir_rhyne(k):
    paired(k, "LR")
    m = "#a3213c"
    k.add(lab(41, 84, "L", 60, m, 27, OLDSERIF, "700"), lab(62, 84, "R", 60, WHITE, 32, OLDSERIF, "700", stroke=WHITE, sw=1.8), lab(62, 84, "R", 60, m, 32, OLDSERIF, "700"),
          lab(55, 97.6, "LENOIR-RHYNE", 11.4, INK, 74, SANS, "700"), lab(55, 107.6, "UNIVERSITY", 9.4, m, 59, SANS, "600"))


@nc("Meredith College")
def meredith(k):
    paired(k, "NC", w=20)
    m = "#a62a52"
    out = ring(0, 0, 37, m, "MEREDITH COLLEGE", "1891", size=7.4, inner=.68, spans=(210, 42), sw=1.8)
    seal, out = out, ""
    sh = "M-14 -16 C-9 -13 -4 -15 0 -19 C4 -15 9 -13 14 -16 C18 -4 14 12 0 20 C-14 12 -18 -4 -14 -16 Z"
    out += path(sh, WHITE, stroke=m, sw=1.4)
    # a bend lettered LUX, light rays above it and a flame, books and blades below
    out += path("M-15.4 -10 L-12.4 -15.6 L15 9 L10.4 13.4 Z", WHITE, stroke=m, sw=1) + g(lab(0, 2.4, "LUX", 7, m, 16, OLDSERIF, "700"), -.6, -1.6, 1, rotate=42)
    out += "".join(line(6 + 3 * math.cos(a), -7 + 3 * math.sin(a), 6 + 7.4 * math.cos(a), -7 + 7.4 * math.sin(a), m, .7) for a in (i * math.pi / 5 for i in range(10))) + blob("6,-12! 9,-8 9,-4 6,-2.6 3,-4 3,-8 6,-12!", m)
    out += "".join(path(f"M{x} {y} L{x + 2.6} {y + 2.4} V{y + b} L{x + 1.3} {y + b + 1.6} L{x} {y + b} Z", m) for x, y, b in ((-12, 0, 5.6), (-8.4, 3.2, 7), (-4.8, 6.6, 7), (-1.2, 9.8, 6)))
    k.add(g(seal + g(out, 0, .6, 1.13), 55, 69))


@nc("Methodist University")
def methodist(k):
    flight(k, chars=k.number(4), x0=136, x1=262)
    stack(k, "MU", 103, w=22, s=5.8, fill="#1b4470")
    gr, y = "#0f4a2c", "#ece04a"
    box = "M18 78.6 H77.4 V104 H76 V103.4 H38.6 V97 H20.4 Z"
    lion = pic(crowned_lion(), 0, 1)
    k.add(path(box, y, stroke=y, sw=4, join="round"), path(box, gr, stroke=gr, sw=1.4, join="round"), path("M30 79 L36 74 H66 L69 79 Z", gr), lion,
          lab(47.6, 88.4, "METHODIST", 10.6, WHITE, 55, SANS, "900"), lab(47.6, 97, "UNIVERSITY", 10.6, WHITE, 53, SANS, "900"), lab(57.6, 103, "MONARCHS", 6.4, y, 34, SANS, "900"))


@nc("Michigan State University")
def michigan_state(k):
    paired(k, "EL", x0=126, x1=257, sx=274)
    k.add(fit("varsity.spartan", 58, 75, h=70, c="#0c1f16"))


@nc("NC Central University")
def nc_central(k):
    flight(k, chars=k.number(4) + "E", x0=128, x1=289)
    c = "#c0103c"
    k.add(pic(swooping_eagle(c), 6, 2, .96), lab(59, 109, "NCCU", 19, c, 47, BLOCK, "900"))


@nc("Penn State University")
def penn_state(k):
    paired(k, "PS", x1=236, x0=112, sx=265)
    n = "#0b2358"
    k.add(pic(path("M16.4 6.8 H53.6 V37.6 C49.6 42.4 41 45 35 49.4 C29 45 20.4 42.4 16.4 37.6 Z", n, stroke="#5a6a94", sw=.5) + shrine_lion(WHITE, n) + rect(16.4, 21, 37.2, 1.2, WHITE)),
          "".join(lab(x, 78.4, ch, 10.4, WHITE, None, OPTIMA, "600") for x, ch in ((35.6, "1"), (51, "8"), (67, "5"), (82.4, "5"))))


@nc("Purdue University")
def purdue(k):
    single(k, "B", x0=134)
    k.add(pic(boiler_special()))


@nc("Shaw University")
def shaw(k):
    paired(k, "SU")
    m = "#8c2340"
    k.add(pic(sketched_crest() + g(bear_track(m), 26.6, 35.4, .95, rotate=-14) + g(bear_track(m), 41.6, 35.4, .95, rotate=14)),
          v.word("SHAW", 39, 95.4, 42, 9.6, m, s=2.7), v.word("BEARS", 39, 107, 42, 9.6, m, s=2.6))


@nc("UNC Charlotte")
def unc_charlotte(k):
    single(k, "Q", x0=126)
    gr = "#0d2a1c"
    # a slanted block C, its opening shaped like a miner's pick
    k.add(path("M31 38 H81 L87 45 L84.4 64.4 H65 L64.6 70.4 H83.6 L80 100 L71 110.6 H24 L17.6 102.4 L22.6 47 Z", gr),
          blob("65.6,42! 57.6,50 52.4,58 51.6,64.6! 48,65.4 44,67.4 41.6,70! 44.6,70.4 47.6,70.4 50.2,70.4! 49.4,82 52.4,93 58.6,102.6! 60.6,92 61.8,80 62,70.4! 70,70.4 78,70.4 88,70.4! 88,68.4 88,66.4 88,64.4! 78,64.4 70,64.4 62.4,64.4! 62.6,57 63.6,49 65.6,42!", WHITE))


@nc("UNC Greensboro")
def unc_greensboro(k):
    single(k, "G", x0=134)
    n = "#17305f"
    word = "".join(g(lab(0, h / 2, ch, round(h / .79, 1), n, w, BLOCK, "700", stroke="#c4ccdc", sw=1) + (path(f"M{-w / 2 - 1.6} {-h / 2} H{-w / 2 + 6.4} V{-h / 2 + 3} H{-w / 2 - 1.6} Z M{w / 2 - 6.4} {-h / 2} H{w / 2 + 1.6} V{-h / 2 + 3} H{w / 2 - 6.4} Z", n) if ch in "UN" else ""), x, y, 1, rotate=r) for ch, x, y, w, h, r in (("U", 26, 61, 17, 30, -13), ("N", 47, 54.6, 18, 30, -4), ("C", 68.4, 54.6, 16.4, 30, 5), ("G", 88.6, 60.4, 17, 30, 13)))
    k.add(word, pic(spartan_guard(n), 7, 3))


@nc("UNC Pembroke")
def unc_pembroke(k):
    single(k, "P", x0=139)
    k.add(pic(braided_profile(), 0, 1), lab(57, 97, "UNC", 16.4, "#b89a54", 39, "'Trajan Pro',Optima," + OLDSERIF, "400"), lab(57, 104.6, "PEMBROKE", 6.6, INK, 39, OLDSERIF, "700"))


@nc("UNC Wilmington")
def unc_wilmington(k):
    single(k, "W", x0=130)
    n, t = "#0f2a50", "#1d7a68"
    word = "".join(lab(x + w / 2, 98 + lift, ch, round((20 + 2 * lift) / .79, 1), n, w, BLOCK, "700") for ch, x, w, lift in (("U", 18.6, 14.4, 1.2), ("N", 36, 15, .2), ("C", 53.6, 13.6, .2)))
    word += path("M72.4 76.4 V96.2 H85.6 V76.4 M79 78.4 V96", "none", stroke=n, sw=5)
    k.add(pic(seahawk(n, t)), path("M20.4 69 C36 74 66 74 82 69 L85 73 C66 78.6 38 78.6 19 73 Z", t, stroke=WHITE, sw=.8), word, path("M20.4 107 C36 102 66 102 82 107 L85 103 C66 97.4 38 97.4 19 103 Z", t, stroke=WHITE, sw=.8),
          lab(51.6, 111.6, "SEAHAWKS", 5.8, n, 40, SANS, "900"))


def fighting_cock(c="#7a1a26", dk="#1f1d1f", w=WHITE):
    """A gamecock going in feet first to the right, wing up and sickle plumes flying
    behind; about x 24 to 90, y 48 to 102 on the plate."""
    ol = dict(stroke=w, sw=.9, join="round")
    out = ""
    # tail plumes, back to front, each a sickle with a pale quill
    for d, q, col in (
            ("54,82! 46,85 36,87 28,93! 27,86 34,79 44,77 54,76!", "50,80 40,82 31,88", dk),
            ("54,80! 44,79 32,79 24,86! 23,77 32,70 43,71 55,75!", "50,77 38,75 27,81", c),
            ("54,78! 46,72 34,68 24,73! 26,63 37,60 47,66 56,74!", "51,74 40,66 28,69", dk),
            ("55,77! 50,68 41,58 29,59! 34,50 47,52 53,62 58,74!", "54,72 46,58 34,56", c),
            ("56,76! 55,66 50,55 41,50! 49,46 57,52 59,62 60,74!", "57,71 55,58 47,50", dk)):
        out += blob(d, col, **ol) + pen(q, w, .7)
    # far leg, thighs, near leg: spurred shanks thrown forward
    leg = lambda pts, sw: pen(pts, w, sw + 1.4) + pen(pts, dk, sw)
    for shank, toes in (("67,87 73,88 78,84", ("78,84 82,80.6 84.6,81.4", "78,84 83,83.6 85,85.6", "78,84 81.6,86.8 81.4,89.4", "74.6,87.2 74.4,91")),
                        ("62,91 68,95 74,93", ("74,93 78.6,90.4 81,91.8", "74,93 79,94 80.6,96.6", "74,93 76.4,97 75,99.6", "69.6,94.6 68.4,98.6"))):
        out += "".join(leg(t, 1.1) for t in toes) + leg(shank, 1.9)
    out += blob("52,76! 50,83 53,90 59,93.4! 62,94.4 64.6,93 65,90.4! 68,91 70.4,89.4 70.4,86.4! 73,82 74,77 73,71!", c, **ol)
    out += "".join(pen(p, w, .6) for p in ("56,86 59,89.6 62,90", "61,84 65,87 68,86.6", "55,80 58,84 61,85"))
    # the raised wing: long primaries over short coverts
    for d in ("60,79! 56,70 55,60 58,51! 62,56 65,64 66,74!", "63,79! 61,69 61.6,59 66,51.6! 68.6,58 69.4,66 69,75!", "66,80! 66,71 68,62 73,56! 74.4,62 74,70 71.6,77!"):
        out += blob(d, dk if d[0:2] == "63" else c, **ol)
    out += pen("58.4,55 60,65 62.6,74", w, .6) + pen("66,55.4 65,65 66,74", w, .6) + pen("72.4,59.6 69.8,68 69.2,76", w, .6)
    out += blob("57,78! 60,73.6 66,72.6 71.4,74.6! 71,80 67,84.4 61,84! 58.6,82.6 57.4,80.6 57,78!", c, **ol) + "".join(pen(p, w, .6) for p in ("60,79 62.4,81.4 65,80.6", "63.4,76 66,78.4 68.8,77.4"))
    # hackle: neck feathers flared into points, head driven forward
    out += blob("67,72! 70,66 73.6,62.4 77,60.6! 80.6,59 83.4,60 84.4,62.4! 84.8,65 83.4,66.8 81.4,67.6! 80.8,70.6 80.8,72 81.4,74.6! 79.4,73.6 78.6,73.6 77.8,74! 77.8,76.4 77.4,78.4 76.8,80.6! 75.4,78.4 74.4,77.6 73.4,77.4! 72.6,79.6 71.4,81.4 69.6,83! 69.8,79 68.8,75 67,72!", c, **ol)
    out += "".join(pen(p, w, .6) for p in ("79.4,65.6 75.6,71 76.2,76.6", "77.4,64 72.6,70 72.4,76", "75,64.8 70.6,70 70.4,78", "80.4,67.4 78.8,71"))
    out += path("M76.4 61.4 L74.4 57.4 L77.6 59 L77.6 55.4 L80.2 58.4 L81.8 55.6 L82.6 59.2 L84.8 58.4 L84 61.4 C81.4 60 78.8 60 76.4 61.4 Z", c, **ol)
    out += path("M83.6 61.2 C86.4 60.8 88.6 62 89.6 64.6 C87.4 63.8 85.6 63.8 84.2 64.2 Z M83.8 65 C85.4 65.4 87 66.6 87.4 68.6 C85.4 68 83.6 67.6 82.6 66.8 Z", dk, stroke=w, sw=.7, join="round")
    return out + blob("81.6,67.2! 83.2,68.4 83.4,71 82,72.6! 80.6,71 80.6,68.8 81.6,67.2!", c, stroke=w, sw=.6) + path("M79.6 61.6 L82.8 62.8 C82.2 64 80.6 63.8 79.6 61.6 Z", w) + circle(81.7, 62.9, .5, dk)


def snapping_gator(c="#1b7a45", dk="#0f3560", lt="#58b36a", mouth="#ee6a2a", w=WHITE):
    """A scowling alligator's head to the right, jaws parted along their whole length;
    about x 20 to 97, y 44 to 95 on the plate."""
    ol = dict(stroke=dk, sw=1.5, join="round")
    out = blob("31,72! 44,68 60,66 74,64 90,60! 92,64 92,68 90,71! 78,79 60,83 44,82 32,79!", mouth, stroke=dk, sw=1)
    out += blob("36,76! 50,72.6 66,72 82,69! 74,76.6 56,79.6 42,79!", "#b83a1c")
    low = "21,69! 25,75.6 31,79.4 38,81! 48,82.6 60,81.6 70,78.6! 79,76 86,72 91,67! 95,69 95.6,74 92.6,78! 84,87 70,93.4 54,94.6! 38,95 24,86 21,69!"
    up = "21,70! 19.6,62 22,55.4 28,52.4! 30,49.4 33,48.6 35.6,49.6! 38,45.4 44,44 48,47.4! 50.6,49.6 52,52.6 52.4,54! 60,56.4 68,55.6 75.6,52.4! 78,47.6 84,45.6 89.6,47.4! 95,49.4 97.4,54.4 96,60! 94.6,63 92,64 89.6,62.4! 86,60.6 82,62.6 79,65! 75,67 71,65 67.6,65.4! 62,66 58,69.4 53,69.6! 47,69.4 42,71 38,75! 32,78.6 25,76 21,70!"
    # lower teeth stand in front of the mouth, upper teeth hang over the lower jaw
    lower = ((45, 82.2, 6), (53, 82, 6.6), (61, 80.8, 7), (69, 78.6, 7), (77, 75.8, 7.4), (85, 71.8, 8.4))
    out += "".join(poly([(x - 2.7, y + 1), (x + .8, y - h), (x + 2.9, y + .2)], w, stroke=dk, sw=.7) for x, y, h in lower)
    out += blob(low, c, **ol) + blob("26,80! 34,88 46,91 57,90.4! 70,89.4 82,84 91,76! 85,86 70,92.6 54,93.6! 41,94 31,89 26,80!", lt)
    upper = ((48.6, 69.4, 6), (57, 68.4, 6.6), (65, 65.4, 7), (72.6, 65.4, 6.6), (80.6, 63.4, 8), (88.6, 61.4, 9.6), (93.6, 62.4, 6.4))
    out += "".join(poly([(x - 2.8, y - 1), (x + .2, y + h), (x + 2.8, y - 1)], w, stroke=dk, sw=.7) for x, y, h in upper)
    out += blob(up, c, **ol)
    # a heavy brow pressed down over a narrow eye
    out += blob("37.4,56! 41,54.6 46,56 50,59.4! 46,61.4 40.4,60.6 37.4,56!", "#f6d838", stroke=dk, sw=.8) + blob("44,55.6! 45.8,56.4 46,59.4 44.8,61! 43.4,59.6 43.2,57 44,55.6!", dk)
    out += blob("33.6,52.4! 38,50.4 45,52 53,59.4! 47,57.8 39,56.6 33.6,52.4!", dk) + pen("37,49.8 42,48 47,51", lt, 1.3)
    out += blob("84.6,50.4! 87,48.8 90,49.6 91.4,51.8! 89,53 86.4,52.6 84.6,50.4!", dk) + "".join(pen(p, dk, 1) for p in ("56,59.4 62,60.4 68,59", "66,56.8 72,57.6 77,55", "78,58.6 84,56 90,56.6", "25,60 29,57.6 32,60", "26,66 31,63.6 35,67", "37,66 44,64 51,64.6", "32,84 40,86.4 48,87", "58,87.4 68,85.4 78,81"))
    return out + pen("57,56.8 66,56.6 75,54", lt, 1) + pen("24,59 27,55 31,54.4", lt, 1)


# ------------------------------------------------------------------ Alabama to Winston-Salem State

@nc("University of Alabama")
def alabama(k):
    paired(k, "UA", w=20)
    c = "#a8143c"
    # a script capital A
    k.add(pen("23,96 24,103 32,105 41,98 51,82 60,62 67,43", c, 5.4), pen("67,43 60,41 52,45 50,52 54,56", c, 4.6), blob("63,42! 68,38.6 73,38 76,39.6! 73.4,58 72,76 73,92! 73.6,97 77,99 81,96!  80,103 73,107 67.4,103.4! 63,100 63,88 65,72! 66,62 66.4,52 63,42!", c), pen("41,83 51,78 62,80 74,81 82,75", c, 3.8))


@nc("University of Florida")
def florida(k):
    paired(k, "UF")
    o, b = "#f0702e", "#1c4fa0"
    k.add(g(ellipse(0, 0, 42.4, 28.6, b) + ellipse(0, 0, 41.4, 27.6, o) + ellipse(1, 1, 34.6, 21.4, b) + ellipse(2, 1, 33, 19.8, WHITE) + ellipse(2, 1.6, 32.4, 19, b), 57, 70), snapping_gator(),
          lab(54, 109, "The Gator Nation", 7.8, INK, 66, SANS, "700"))


@nc("University of Georgia")
def georgia(k):
    paired(k, "GA", w=20)
    r, n = "#d5202c", "#1f1d1f"
    k.add(ellipse(55, 74, 43.6, 28.8, r), ellipse(55, 74, 42.4, 27.6, WHITE), ellipse(55, 74, 40.4, 25.6, n),
          path("M75 85.6 C62 93.4 34 90.6 34 74 C34 57.4 62 54 75 63.6 H94 V71 H54 C48.6 71 47.4 73 47.4 75.4 C47.4 78 49 79.6 52.6 79.6 H77 Z", WHITE))


@nc("University of Kentucky")
def kentucky(k):
    paired(k, "UK")
    bl = "#1f74c4"
    u = "M8 45 L26 45 L26 53 L23 53 L23 72 C23 76 32 76 32 72 L32 53 L29 53 L29 45 L46 45 L46 53 L43 53 L43 74 C43 88 13 88 13 74 L13 53 L8 53 Z"
    kk = "M25 63 L46 63 L46 71 L42 71 L42 79 L52 71 L48.6 71 L48.6 63 L68 63 L68 71 L64 71 L53.6 80 L64.6 97 L70 97 L70 105 L49 105 L49 97 L51.6 97 L45.6 87 L42 90 L42 97 L46 97 L46 105 L25 105 L25 97 L30 97 L30 71 L25 71 Z"
    k.add(g("".join(outlined(d, (bl, 4.4), (WHITE, 2.2), (bl, 0)) for d in (u, kk)), 11, -1.6, 1.12, sy=.98))


@nc("University of Michigan")
def michigan(k):
    paired(k, "UM", w=22)
    y, n = "#f8cf12", "#12305c"
    m = "M11.6 50 H33 L44.6 67.6 L57 50 H77.4 V64.4 H72.6 V86 H77.4 V100 H52.6 V86 H57.6 V72.4 L44.6 90.8 L31.4 72.4 V86 H36.6 V100 H11.6 V86 H17 V64.4 H11.6 Z"
    k.add(rect(19, 32, 71, 78, n), g(path(m, y), 20.4, 3.4, .77), lab(54.6, 92.4, "UNIVERSITY OF", 7, WHITE, 51, OLDSERIF, "700"), lab(54.6, 101, "MICHIGAN", 9, WHITE, 51, OLDSERIF, "700"))


@nc("University of South Carolina")
def south_carolina(k):
    paired(k, "SC")
    gar = "#7a1a26"
    cee = "M12 62L25 50H57L70 62V68H57V62H27V101H57V96H70V102L57 114H25L12 102Z"
    k.add(g(path(cee, "#2a2326", stroke=gar, sw=1.8, join="miter") + path("M27 62 H57 V68 H72 V96 H57 V101 H27 Z", WHITE), 5.4, -19.4, 1.16), fighting_cock(gar, "#1f1d1f"))


@nc("Virginia Tech")
def virginia_tech(k):
    single(k, "V", x0=134)
    m, o = "#7d1f45", "#e9b48c"
    vt = "M0 0H9L13.6 15L20 0H45L42 6.6H34L26 27H17L25 6.6H22L13 27H9.6Z"
    k.add(g(outlined(vt, (o, 2.4), (WHITE, 1.3), (m, 0)), 18, 45, 1.84, sy=1.58), lab(59, 109.6, "HOKIES", 25, m, 82, CONDENSED, "900", style="italic", stroke=m, sw=.8))


@nc("Wake Forest University")
def wake_forest(k):
    single(k, "F", x0=138)
    k.add(pic(deacon(), 2, -3.4, .95), lab(55, 114.6, "WAKE FOREST", 12.4, INK, 74, OLDSERIF, "400", stroke=INK, sw=.2))


@nc("Western Carolina University")
def western_carolina(k):
    single(k, "C", x0=134)
    p, gold = "#5a2d91", "#d9b877"
    cat = ma.wildcat_swept(p, WHITE)
    k.add(g(cat, 38, 37, .74, sy=.9), g(pen("36,14 44,15 52,12", gold, 1.6) + pen("38,25 45,26 51,28", gold, 1.6) + pen("20,11 28,12 34,9", gold, 1.4) + pen("72,13 78,17 82,22", gold, 1.8), 38, 37, .74, sy=.9))
    for ch, x, y, w in (("W", 17, 53, 32), ("C", 47, 71, 24), ("U", 74, 82, 25)):
        k.add(v.word(ch, x, y, w, 22, WHITE, p, s=6, ew=1.5, edge2=WHITE, ew2=.7))


@nc("Winston-Salem State University")
def winston_salem(k):
    paired(k, "WS", x0=126, x1=254, sx=273, w=17)
    r, e = "#d81e2e", "#4a4a4e"
    w = "M3 0V21.4H15V0M9 6V21"
    initials = "".join(path(w, "none", stroke=c, sw=sw, cap="square") for c, sw in ((e, 8), (WHITE, 5.8), (r, 4.4)))
    initials = f'<g transform="translate(23 76) skewX(-12)">{initials}{v.word("SSU", 19.4, -2.2, 43, 25.8, r, WHITE, s=4.6, ew=.7, edge2=e, ew2=1.1, foot=False)}</g>'
    k.add(initials, pic(charging_ram(r), 2, 2, .96))
