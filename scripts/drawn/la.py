"""Louisiana specialty plates, drawn against the Office of Motor Vehicles'
Special Plates Viewer (expresslane.dps.louisiana.gov/SpecialPlatesPublic/
SpecialPlatesViewer.aspx), and the frame every Louisiana module shares.

The frame, from R.S. 47:463's uniform plate: a white plate with "Louisiana" in
red brush script across the top, the plate's two- or three-letter code stacked
in tall blue capitals before a blue serial in hollow, rounded dies, the
sponsor's emblem at the left, its words along the bottom, and a pale sticker
square with a red dash at the bottom right. Most military plates add the
branch's letters stepping down the left edge in blue with a red shadow.

Serial convention: the references print 0000 (or 000, 00000). We print a
stable sample of the same length from k.number(n), digits only, after the
plate's own letter code, which is part of the design. Bolt holes, scan marks
and the plate's faint embossing are left out."""

import re

from kit import (BLOCK, BRUSH, CONDENSED, OLDSERIF, SANS, SERIF, circle, drawn, ellipse, g, line, path, poly, rect,
                 star, text, W)
from al import _DIES
from al_military import (army_seal, eagle_globe_anchor, navy_seal, pendant, ribbon_drape, winged_star, coast_guard,
                         merchant_marine)

LA = "Louisiana"
NAVY = "#1d2a6e"
BLUE = "#26368a"
RED = "#c8283a"
FACE = "#f3f4f7"


def la(design):
    return drawn(LA, design)


# ---------------------------------------------------------------- shared frame

def script(k, fill=RED, x=160, y=38, size=41, stroke=None, sw=None, body="Louisiana"):
    """"Louisiana" in the red brush script, about 140 wide."""
    k.over(text(x, y, body, size, fill, "400", BRUSH, stroke=stroke, sw=sw, fit=None))


def caps(k, fill=NAVY, x=165, y=31, size=24, family=OLDSERIF, weight="400", ls=2.2, body="LOUISIANA"):
    """The serif LOUISIANA of the older college and high school plates."""
    k.over(text(x, y, body, size, fill, weight, family, ls=ls))


_LDIES = dict(_DIES)
_LDIES["D"] = "M4 4 L4 66 L13 66 C22 66 26 59 26 47 L26 23 C26 11 22 4 13 4 Z"
_LDIES["V"] = "M2 4 L15 66 L28 4"


def die(ch, x, y, sx, sy):
    """A die's centre line, scaled into plate units so its stroke stays even."""
    nums = iter(re.findall(r"-?[\d.]+|[A-Za-z]", _LDIES[ch]))
    out, xy = [], 0
    for t in nums:
        if t.isalpha():
            out.append(t); xy = 0
        else:
            v = float(t)
            out.append(f"{x + v * sx:.2f}" if xy % 2 == 0 else f"{y + v * sy:.2f}")
            xy += 1
    return " ".join(out)


def serial(k, n=4, x0=118, x1=287, y=106, h=66, fill=NAVY, inner=None, chars=None, sw=11.5, iw=3.2, solid=False,
           gap=5.5):
    """The serial in hollow rounded dies: a thick `fill` outline with a light
    centre line. n digits; the first die's outer left edge at x0, the last
    die's outer right edge at x1, standing on y, h tall overall."""
    chars = chars or k.number(n)
    m = len(chars)
    outer = (x1 - x0 - gap * (m - 1)) / m
    cell = outer - sw
    sx, sy = cell / 30, (h - sw) / 62
    d = ""
    for i, ch in enumerate(chars):
        x = x0 + sw / 2 + i * (outer + gap)
        d += die(ch, x - 4 * sx * 0, y - h + sw / 2 - 4 * sy, sx, sy) + " "
    inner = inner or k.face
    layer = path(d, "none", stroke=fill, sw=sw, join="round", cap="round")
    if not solid:
        layer += path(d, "none", stroke=inner, sw=iw, join="round", cap="round")
    k.top.insert(0, layer)


def code(k, letters, x=97, top=40, bottom=104, fill=NAVY, size=None, family=SANS, weight="800", sx=.72,
         stroke=None, sw=None):
    """The plate's letter code stacked between top and bottom (cap tops and
    baselines), centred on x."""
    n = len(letters)
    if n > 2 and sx == .72:
        sx = .95
    gap = 3 if n < 3 else 2
    cap = (bottom - top - gap * (n - 1)) / n
    size = size or round(cap / .72, 1)
    out = ""
    for i, c in enumerate(letters):
        base = top + cap * (i + 1) + gap * i
        out += text(x, round(base, 1), c, size, fill, weight, family, sx=sx, stroke=stroke, sw=sw)
    k.over(out)


def sticker(k, x=248, y=108, red="#d8202c", edge="#d5d8de", w=36, h=32):
    """The registration sticker square with its red dash."""
    k.add(rect(x, y, w, h, "none", 2, stroke=edge, sw=.9), rect(x + w - 19, y + h - 12, 10, 4.2, red, .8))


def rim(k, c=NAVY, sw=2.2, inset=3.6):
    k.add(rect(inset, inset, W - 2 * inset, 150 - 2 * inset, "none", 9, stroke=c, sw=sw))


def words(k, body, y=139, size=17, fill=NAVY, family=OLDSERIF, weight="400", ls=1.5, x=165, fit=200, **kw):
    k.tag(body, y, size, fill, family, weight, ls, x=x, fit=fit, **kw)


def stepped(k, letters, x0=14, y0=38, dx=14.5, dy=12.5, size=27, fill=NAVY, shadow=RED, family=SANS, weight="900"):
    """Branch letters stepping down the left edge, each with a red drop shadow.
    y0 is the first letter's cap top."""
    out = ""
    for i, c in enumerate(letters):
        x, y = x0 + i * dx, y0 + i * dy + size * .72
        if shadow:
            out += text(x + 2.6, y + 2.2, c, size, shadow, weight, family, sx=.95)
        out += text(x, y, c, size, fill, weight, family, sx=.95)
    k.over(out)


def column(k, letters, x=15, top=38, bottom=110, size=None, fill=NAVY, shadow=RED, family=SANS, weight="900"):
    """Letters stacked straight down the left edge (ARMY on the Army plates)."""
    n = len(letters)
    cap = (bottom - top) / n - 1.5
    size = size or round(cap / .72, 1)
    out = ""
    for i, c in enumerate(letters):
        y = top + (cap + 1.5) * (i + 1) - 1.5
        if shadow:
            out += text(x + 1.4, y + 1.2, c, size, shadow, weight, family, sx=1.1)
        out += text(x, y, c, size, fill, weight, family, sx=1.1)
    k.over(out)


def plain(k, face=FACE, head=RED, edge=None):
    """The white uniform plate: face, script, sticker."""
    k.face = face
    if head:
        script(k, head)
    sticker(k)
    if edge:
        rim(k, edge)


# ------------------------------------------------------------- small emblems

def wheelchair(x, y, s=1, c=NAVY):
    """The access symbol, 26 tall, from its top left."""
    body = (circle(9, 3.2, 3.2, c) +
            path("M8 8 L8.6 17.5 L17 17.5 L20.5 25 L23.5 23.6", "none", stroke=c, sw=3, cap="round", join="round") +
            path("M5.6 12.6 A8.6 8.6 0 1 0 16.4 22.4", "none", stroke=c, sw=2.4, cap="round") +
            line(8.4, 12.6, 14.6, 12.6, c, 2.6))
    return g(body, x, y, s)


def us_flag(x, y, w=34, h=20, red="#c8283a", blue="#1d2a6e", white="#f6f6f6", stars=True):
    """A flat flag, from its top left."""
    out = rect(x, y, w, h, white)
    for i in range(0, 13, 2):
        out += rect(x, y + i * h / 13, w, h / 13, red)
    out += rect(x, y, w * .42, h * 7 / 13, blue)
    if stars:
        for r in range(4):
            for c in range(5 - r % 2):
                out += circle(x + w * .42 * (c + .5 + (r % 2) * .5) / 5, y + h * 7 / 13 * (r + .5) / 4, .6, "#ffffff")
    return out


def wave_flag(x, y, w=36, h=24, red="#c8283a", blue="#1d2a6e", white="#f6f6f6", pole=None):
    """A waving flag, from its top left; the fly dips by h/6."""
    out = ""
    steps = 12

    def band(v0, v1, u0, u1, fill):
        pts = []
        for i in range(steps + 1):
            u = u0 + (u1 - u0) * i / steps
            pts.append((x + u * w, y + v0 * h + h / 6 * (1 - __import__("math").cos(u * 3.3)) / 2))
        for i in range(steps, -1, -1):
            u = u0 + (u1 - u0) * i / steps
            pts.append((x + u * w, y + v1 * h + h / 6 * (1 - __import__("math").cos(u * 3.3)) / 2))
        return poly([(round(a, 1), round(b, 1)) for a, b in pts], fill)
    out += band(0, 1, 0, 1, white)
    for i in range(0, 13, 2):
        out += band(i / 13, (i + 1) / 13, 0, 1, red)
    out += band(0, 7 / 13, 0, .42, blue)
    if pole:
        out = line(x - 1, y - 4, x - 1, y + h + 18, pole, 1.4) + out
    return out


def ring_seal(cx, cy, r, ring, field, body="", edge="#c8a040", lettering="#ffffff"):
    """A round seal: a coloured lettered ring round a field, both edged."""
    out = circle(cx, cy, r, ring, stroke=edge, sw=1) + circle(cx, cy, r * .72, field, stroke=edge, sw=.8)
    for i in range(26):
        a = 3.14159 * 2 * i / 26 - 1.57
        import math
        out += circle(round(cx + r * .86 * math.cos(a), 2), round(cy + r * .86 * math.sin(a), 2), r * .045, lettering)
    return out + body


def seal_at(body, src_cx, src_cy, src_r, cx, cy, r):
    s = r / src_r
    return g(body, round(cx - src_cx * s, 2), round(cy - src_cy * s, 2), round(s, 4))


def medal(k, stripes, kind, x=14, y=40, w=24, h=30, s=1.45, metal="#c8902a"):
    """A medal on its ribbon at the left of the code."""
    k.add(ribbon_drape(stripes, x, y, w, h), g(pendant(kind, 0, 0, metal=metal), x + w / 2, y + h + 21 * s, s))


def ribbon_bar(x, y, stripes, w=28, h=8):
    n = len(stripes)
    return "".join(rect(x + i * w / n, y, w / n + .15, h, c) for i, c in enumerate(stripes)) + \
        rect(x, y, w, h, "none", stroke="#6a6a6a", sw=.4)


def la_outline(x, y, s=1, fill="#ffffff", stroke=NAVY, sw=1.2):
    """Louisiana's boot, 40 wide and 34 tall at s=1, from its top left."""
    d = ("M1 1 L20 1 L20.5 4 L19 8 L18 12 L19.5 14 L27 14 L30 14.5 L31 18 L33 19.5 L34 22.5 L37 23 L39.5 26 L38 28 "
         "L35.5 27 L36 30 L33.5 32 L31 30 L28.5 31.5 L26 29.5 L23 30.5 L20 28.5 L16 29.5 L12 27.5 L8 29 L4.5 27.5 "
         "L2.5 28 L1.5 22 L2.5 17 L1 12 Z")
    return g(path(d, fill, stroke=stroke, sw=sw / s, join="round"), x, y, s)


def pow_mia(x, y, s=1):
    """The POW / MIA - KIA state outline of the Vietnam plates."""
    return (la_outline(x, y, s, "#ffffff", NAVY, 1) +
            g(text(14, 11, "POW", 5.6, NAVY, "800", SANS) + text(14, 17, "MIA - KIA", 4.2, NAVY, "800", SANS), x, y, s))


# Ribbon stripes, left to right.
VIETNAM = ["#e8c22a", "#2a7a3a", "#e8c22a", "#c8202a", "#e8c22a", "#c8202a", "#e8c22a", "#2a7a3a", "#e8c22a"]
SWA = ["#c8a46a", "#1a1a1a", "#e8e8e8", "#c8202a", "#2a6a3a", "#c8202a", "#e8e8e8", "#1a1a1a", "#c8a46a"]
KOREA = ["#7fb8e0", "#7fb8e0", "#e8e8e8", "#7fb8e0", "#7fb8e0"]


# ------------------------------------------------------------- military plates
# The veteran branch plates: letters stepping down the left, a stacked code,
# and U S VETERAN (or RETIRED over it) along the bottom.

BRANCH = {
    "Air Force": ("USAF", "AF", 4),
    "Army": ("ARMY", "AR", 5),
    "Coast Guard": ("USCG", "CG", 4),
    "Marine Corps": ("USMC", "MA", 4),
    "Navy": ("NAVY", "NA", 4),
    "Merchant Marine Veteran": ("USMM", "MM", 3),
}


def branch_letters(k, letters, retired=False, straight=False):
    if straight:
        column(k, letters, 15, 26, 136, size=29)
    elif retired:
        stepped(k, letters, 14, 20, 23, 15, 31)
    elif letters in ("NAVY", "ARMY"):
        stepped(k, letters, 14, 22, 23.5, 16.5, 34)
    else:
        stepped(k, letters, 14, 22, 24.5, 16.5, 34)


def _veteran(design, letters, cd, n, retired=False):
    @la(design)
    def plate(k):
        plain(k, edge=NAVY)
        branch_letters(k, letters, retired, straight=design == "Army")
        x0 = 130 if n < 5 else 112
        if cd:
            code(k, cd, 108 if n < 5 else 92, 42, 104)
        else:
            x0 = 104
        serial(k, n, x0, 287 if n > 3 else 246)
        if retired:
            k.over(text(40, 116, "RETIRED", 15, RED, "700", OLDSERIF, sx=.94))
        words(k, "U S VETERAN", 139, 20, NAVY, OLDSERIF, "400", 1.4, x=162, fit=150)
    return plate


for _d, (_l, _c, _n) in BRANCH.items():
    _veteran(_d, _l, _c, _n)

for _d, _l, _c, _n in (("Retired Air Force", "USAF", "FR", 4), ("Retired Army", "ARMY", "RA", 4),
                       ("Retired Coast Guard", "USCG", "RG", 3), ("Retired Marine Corps", "USMC", "", 5),
                       ("Retired Navy", "NAVY", "RN", 4)):
    _veteran(_d, _l, _c, _n, retired=True)


@la("100% Disabled Veteran")
def dav_100(k):
    plain(k, edge=NAVY)
    k.add(us_flag(10, 18, 30, 18), wheelchair(14, 64, 1.05))
    code(k, "DW", 92, 44, 104)
    serial(k, 4, 116, 287)
    words(k, "100% DAV", 139, 21, NAVY, SANS, "800", 3, x=150, fit=110)


@la("Afghanistan Campaign Veteran")
def afghanistan(k):
    plain(k, edge=NAVY)
    medal(k, ["#c8202a", "#e8e8e8", "#1a1a1a", "#2a7a3a", "#1a1a1a", "#e8e8e8", "#c8202a"], "disc", 22, 34, 22, 30)
    code(k, "EF", 80, 44, 104, size=None)
    serial(k, 4, 104, 287)
    words(k, "AFGHANISTAN CAMPAIGN VETERAN", 138, 13.4, NAVY, CONDENSED, "700", .2, x=150, fit=176)


@la("Bronze Star Medal")
def bronze_star(k):
    plain(k, edge=NAVY)
    medal(k, ["#b8202a", "#b8202a", "#e8e8e8", "#1f3a8a", "#e8e8e8", "#b8202a", "#b8202a"], "bronze_star", 18, 34, 24, 34)
    code(k, "BR", 82, 44, 104)
    serial(k, 4, 106, 287)
    words(k, "BRONZE STAR MEDAL", 140, 15.6, NAVY, SANS, "800", .8, x=152, fit=154)


@la("Congressional Medal of Honor")
def medal_of_honor(k):
    k.face = "#5aaee0"
    k.add(rect(5, 5, 290, 140, k.lin([(0, "#6cb8e8"), (1, "#4a9ed6")]), 9),
          rect(9, 9, 282, 132, "none", 7, stroke="#ffffff", sw=1.8))
    k.over(text(150, 32, "LOUISIANA", 21, "#ffffff", "700", SANS, ls=2.4))
    # the state seal (pelican feeding its young) and the Medal of Honor's star in a gold ring
    k.add(circle(62, 78, 26, "#1e2a3a"), _state_seal(62, 78, 24, ink="#1e2a3a", paper="#e8ecf0"),
          circle(238, 78, 26, "#f2e8c0", stroke="#b8902a", sw=1.6), circle(238, 78, 19, "#5a8ac8", stroke="#b8902a", sw=1),
          star(238, 79, 14, "#e8c860", .42, stroke="#8a6a1a", sw=.6), circle(238, 79, 4, "#5a8ac8"))
    k.tag("CONGRESSIONAL MEDAL OF HONOR", 128, 13.2, "#ffffff", SANS, "600", 1, fit=220)


@la("Disabled Veteran")
def disabled_veteran(k):
    plain(k, edge=NAVY)
    serial(k, 7, 14, 287, chars="DV" + k.number(5), gap=3.4)
    words(k, "DISABLED VETERAN", 140, 19, NAVY, CONDENSED, "800", .4, x=152, fit=150)


@la("Distinguished Flying Cross")
def dfc(k):
    plain(k, "#f1efe6", edge=NAVY)
    medal(k, ["#1f3a8a", "#e8e8e8", "#c8202a", "#e8e8e8", "#1f3a8a"], "cross", 22, 34, 22, 28, metal="#d8a840")
    code(k, "FC", 86, 46, 104, fill=NAVY, weight="400", family=SANS)
    serial(k, 4, 110, 287, fill="#1a4a5a")
    words(k, "DISTINGUISHED FLYING CROSS", 138, 10.6, "#1a1a1a", "Courier New,monospace", "700", .4,
          x=150, fit=150)


@la("Distinguished Service Cross")
def dsc(k):
    plain(k, edge=NAVY)
    medal(k, ["#c8202a", "#e8e8e8", "#1f2f7a", "#1f2f7a", "#1f2f7a", "#e8e8e8", "#c8202a"], "cross", 20, 32, 24, 32,
          metal="#8a6a3a")
    code(k, "DS", 86, 44, 106)
    serial(k, 4, 110, 287)
    words(k, "DISTINGUISHED SERVICE CROSS RECIPIENT", 138, 12, "#1a1a1a", CONDENSED, "700", 0, x=152, fit=176)


@la("Ex-prisoner of War")
def ex_pow(k):
    plain(k, "#eef1f6", edge=None)
    k.add(rect(4, 4, 292, 142, "none", 9, stroke="#a8b0c0", sw=1.4))
    for i, (c, x, y) in enumerate((("X", 12, 52), ("P", 28, 60), ("O", 44, 66), ("W", 62, 76))):
        k.over(text(x + 1.4, y + 1.2, c, 24, "#c8202a", "900", SANS, sx=.86), text(x, y, c, 24, "#1d6a5a", "900", SANS, sx=.86))
    k.add(wave_flag(14, 78, 30, 20, pole="#5a5a5a"))
    code(k, "XP", 94, 46, 104, fill="#1d6a5a")
    serial(k, 4, 116, 287, fill="#1d6a5a")
    k.over(star(36, 130, 6.5, "#1d4a3a"), star(268, 130, 6.5, "#1d4a3a"))
    words(k, "SPORTSMAN'S PARADISE", 136, 13, BLUE, SANS, "500", 1.6, x=150, fit=150, style="italic")


@la("Global War on Terrorism")
def gwot(k):
    plain(k, edge=NAVY)
    medal(k, ["#1f3a8a", "#f2c230", "#e8e8e8", "#c8202a", "#2a6a3a", "#e8e8e8", "#1a1a1a", "#f2c230", "#1f3a8a"], "disc",
          18, 30, 26, 34, metal="#c8a050")
    code(k, "GT", 86, 40, 98)
    serial(k, 4, 112, 287, y=100, h=62)
    words(k, "GLOBAL WAR ON TERRORISM", 124, 11.2, "#1a1a1a", OLDSERIF, "700", .4, x=165, fit=140)
    words(k, "EXPEDITIONARY MEDAL", 137, 11.2, "#1a1a1a", OLDSERIF, "700", .4, x=165, fit=120)


@la("Iraq Campaign Veteran")
def iraq(k):
    plain(k, edge=NAVY)
    medal(k, ["#2a6a3a", "#e8e8e8", "#1a1a1a", "#e8e8e8", "#c8202a", "#e8e8e8", "#1a1a1a", "#e8e8e8", "#2a6a3a"], "disc",
          20, 34, 24, 30, metal="#c8a050")
    code(k, "GW", 86, 44, 104)
    serial(k, 4, 110, 287)
    words(k, "IRAQ CAMPAIGN VETERAN", 139, 15.2, NAVY, CONDENSED, "700", .3, x=150, fit=170)


@la("Laos War Veteran")
def laos(k):
    plain(k)
    serial(k, 5, 50, 268, fill="#2a3a5a")
    words(k, "LAOS WAR VETERAN", 139, 18, "#2a3a5a", OLDSERIF, "400", 1, x=150, fit=160, sx=.8)


@la("Military Honors")
def military_honors(k):
    plain(k, "#e6e8ec", edge=NAVY)
    k.add(wheelchair(14, 64, 1.0))
    code(k, "MH", 64, 44, 104)
    serial(k, 5, 84, 287)
    words(k, "MILITARY HONORS", 139, 19, NAVY, CONDENSED, "800", .4, x=162, fit=150)


@la("National Guard")
def national_guard(k):
    plain(k)
    # the minuteman, pale, at the left, and a pale jet at the right
    pale = "#e8b890"
    k.add(g(path("M10 0 C14 0 15 4 13 7 L18 10 L20 26 L16 26 L15 44 L18 62 L13 62 L10 46 L7 62 L2 62 L5 44 L4 26 L1 22 "
                 "L3 10 L8 7 C6 4 7 0 10 0 Z", "none", stroke=pale, sw=1.4, join="round") +
            line(20, 4, 26, 52, pale, 1.6) + path("M-2 50 L10 46 L22 50", "none", stroke=pale, sw=1.2), 18, 44, 1.05),
          g(path("M0 -30 C3 -24 4 -14 4 -4 L14 6 L14 10 L4 6 L4 18 L9 24 L9 27 L0 24 L-9 27 L-9 24 L-4 18 L-4 6 L-14 10 "
                 "L-14 6 L-4 -4 C-4 -14 -3 -24 0 -30 Z", "#f2b880", stroke="#e89a50", sw=.8), 274, 80, .95))
    code(k, "NG", 74, 46, 104, fill="#2a3a6a", weight="400")
    serial(k, 4, 96, 252, fill="#2a3a6a")
    words(k, "NATIONAL  GUARD", 139, 19, "#2a3a6a", SANS, "500", 4, x=150, fit=200)


@la("Pearl Harbor Survivor")
def pearl_harbor(k):
    k.face = "#f2f4f8"
    sticker(k)
    k.over(text(156, 22, "PEARL HARBOR", 15, "#5a6a8a", "400", OLDSERIF, ls=1.4),
           text(156, 36, "SURVIVOR", 15, "#5a6a8a", "400", OLDSERIF, ls=1.4),
           star(22, 22, 6, NAVY), star(278, 22, 6, NAVY))
    k.add(wave_flag(12, 56, 50, 32, pole="#8a8a8a"))
    code(k, "HS", 98, 50, 108, fill=BLUE, weight="400")
    serial(k, 4, 122, 287, y=108, h=60, fill="#5a6a8a")
    words(k, "LOUISIANA", 140, 24, "#5a6a8a", OLDSERIF, "400", 2, x=165, fit=150)


@la("Purple Heart")
def purple_heart(k):
    plain(k, edge=NAVY)
    k.add(us_flag(248, 14, 38, 20))
    medal(k, ["#e8e8e8", "#5a1a6a", "#5a1a6a", "#5a1a6a", "#5a1a6a", "#e8e8e8"], "heart", 14, 34, 26, 30, metal="#c8a040")
    k.over(text(28, 121, "COMBAT", 8.4, NAVY, "800", SANS), text(28, 129, "WOUNDED", 8.4, NAVY, "800", SANS))
    code(k, "PH", 74, 46, 106, fill="#3a1a5a", weight="400")
    serial(k, 5, 94, 287, fill="#3a1a5a")
    words(k, "PURPLE  HEART", 140, 18, "#3a1a5a", OLDSERIF, "700", 3, x=172, fit=150)


def _ready_reserve(x, y):
    """THE READY RESERVE beside a diving eagle."""
    ink = "#2a3a6a"
    eagle = (path("M14 30 C10 22 4 16 -2 14 C4 13 8 14 11 16 C6 10 2 4 2 -2 C8 4 13 9 16 16 C16 8 18 2 22 -2 "
                  "C22 6 21 12 20 18 C24 16 28 16 32 18 C28 20 24 24 22 30 C20 34 16 34 14 30 Z", ink) +
             path("M22 18 C24 14 28 13 31 15 L36 16 L31 18 C29 20 25 20 22 18 Z", ink) +
             path("M33 15.5 L37 16.4 L33.6 18 Z", "#e8c040") + circle(29.6, 16, .8, "#ffffff") +
             path("M14 31 L11 36 M17 32 L16 37", "none", stroke=ink, sw=1.2))
    return g(eagle, x + 2, y + 8, 1.0) + \
        text(x + 26, y + 4, "THE", 8, RED, "700", OLDSERIF, style="italic") + \
        text(x + 22, y + 13, "READY", 8, RED, "700", OLDSERIF, style="italic") + \
        text(x + 26, y + 22, "RESERVE", 8, RED, "700", OLDSERIF, style="italic")


def pelican(c="#1d2a6e", paper="#f6f6f6"):
    """The state's pelican in her piety: wings raised over a nest of three
    young, about 34 wide and 30 tall, centred on (0, 0)."""
    return (path("M-16 -2 C-14 -12 -6 -16 -2 -10 C-1 -14 2 -15 4 -13 C7 -16 13 -14 16 -6 C12 -8 8 -6 6 -2 "
                 "C4 2 2 4 -2 4 C-6 4 -10 2 -12 -2 Z", c) +
            path("M1 -12 C4 -12 6 -10 6 -7 L12 -3 L6 -4 C5 -2 3 -2 2 -4 Z", c) +
            circle(2.6, -10.6, .9, paper) +
            path("M-14 8 C-6 5 6 5 14 8 L12 13 C4 11 -4 11 -12 13 Z", c) +
            "".join(circle(x, 6, 2.6, c) + path(f"M{x} 4 L{x + 2} 1", "none", stroke=c, sw=1.2) for x in (-6, 0, 6)) +
            path("M-12 -1 L-16 -8 M12 -1 L16 -8", "none", stroke=c, sw=1.2))


def _state_seal(cx, cy, r, ink="#1d2a6e", paper="#f6f6f6"):
    """A generic round state seal: rings, lettering dots and a pelican on her nest."""
    out = circle(cx, cy, r, paper, stroke=ink, sw=1.2) + circle(cx, cy, r * .7, "none", stroke=ink, sw=.8)
    out += g(pelican(ink, paper), cx, cy, round(r / 26, 3))
    import math
    for i in range(30):
        a = math.pi * 2 * i / 30
        out += circle(round(cx + r * .85 * math.cos(a), 2), round(cy + r * .85 * math.sin(a), 2), r * .04, ink)
    return out


@la("Reserve Forces")
def reserve_forces(k):
    plain(k, edge=NAVY)
    k.add(_state_seal(28, 72, 20), _ready_reserve(240, 34))
    code(k, "RF", 68, 42, 104)
    serial(k, 4, 86, 236)
    words(k, "U.S. RESERVE FORCES", 138, 17, NAVY, OLDSERIF, "700", .6, x=150, fit=176)


@la("Retired Reserve Force")
def retired_reserve(k):
    plain(k, edge=NAVY)
    k.add(_state_seal(28, 72, 20), _ready_reserve(240, 34))
    code(k, "RR", 68, 42, 104)
    serial(k, 3, 86, 226)
    words(k, "U.S. RESERVE FORCES RETIRED", 136, 16, NAVY, OLDSERIF, "700", .2, x=146, fit=210)


def _active(design, cd, emblem):
    @la(design)
    def plate(k):
        plain(k, edge=NAVY)
        k.add(emblem())
        code(k, cd, 90, 44, 104)
        serial(k, 4, 112, 287)
        k.over(text(166, 125, "U.S. Armed Forces", 14, NAVY, "400", OLDSERIF),
               text(166, 139, "Active Duty", 14, NAVY, "400", OLDSERIF))
    return plate


def _air_seal():
    return (ring_seal(38, 76, 25, "#1d2a6e", "#3a6ab8", edge="#c8a040") +
            g(path("M-14 2 C-8 -6 -2 -8 0 -12 C2 -8 8 -6 14 2 C8 0 4 2 0 8 C-4 2 -8 0 -14 2 Z", "#e8e8f0") +
              star(0, -1, 5, "#e8e8f0"), 38, 76, 1))


def _army_seal():
    return seal_at(army_seal(), 250, 285, 224, 38, 76, 25)


def _navy_seal():
    return seal_at(navy_seal(), 286, 294, 235, 38, 76, 25)


def _marine_seal():
    return (circle(38, 76, 25, "#b8202a", stroke="#c8a040", sw=1.4) + circle(38, 76, 18, "#1a1a1a", stroke="#c8a040", sw=1) +
            g(eagle_globe_anchor(), 38 - 260 * .052, 76 - 250 * .052, .052))


_active("U.S. Air Force", "FN", _air_seal)
_active("U.S. Army", "AN", _army_seal)
_active("U.S. Marine Corps", "NM", _marine_seal)
_active("U.S. Navy", "NN", _navy_seal)


@la("U.S. Army Airborne")
def airborne(k):
    plain(k, "#e9ebee", edge=NAVY)
    # the parachutist badge: a canopy over shroud lines between two curled wings
    sil = "#6a6e74"
    wing = "M0 0 C-6 -6 -18 -8 -26 -2 C-20 -2 -16 0 -14 2 C-20 2 -24 6 -26 10 C-18 6 -10 6 -4 6 Z"
    k.add(g(path("M-9 -8 C-9 -16 9 -16 9 -8 Z", sil) + line(-9, -8, -1.5, 6, sil, .9) + line(9, -8, 1.5, 6, sil, .9) +
            line(-3, -8, -.5, 6, sil, .8) + line(3, -8, .5, 6, sil, .8) + rect(-2, 4, 4, 9, sil, 1) +
            path(wing, sil) + g(path(wing, sil), 0, 0, -1, sy=1) +
            path(wing, "none", stroke="#2a2a2e", sw=.6) + g(path(wing, "none", stroke="#2a2a2e", sw=.6), 0, 0, -1, sy=1),
            34, 76, 1.05))
    code(k, "AA", 76, 44, 104)
    serial(k, 5, 92, 287)
    words(k, "U.S. ARMY AIRBORNE", 139, 18, NAVY, CONDENSED, "800", .4, x=170, fit=150)


@la("U.S. Army Ranger")
def ranger(k):
    plain(k, "#e2e4e8", edge=NAVY)
    k.add(path("M8 66 C20 60 44 60 56 66 L54 76 C42 70 22 70 10 76 Z", "#1a1a1a"),
          path("M10 66.6 C22 61 42 61 54 66.6 L53 73.6 C41 68.4 23 68.4 11 73.6 Z", "#d8b030"))
    k.over(text(32, 72, "RANGER", 7.8, "#1a1a1a", "800", SANS, ls=.6))
    code(k, "RS", 82, 44, 104)
    serial(k, 4, 112, 287)
    words(k, "U.S. ARMY RANGER", 140, 19, NAVY, CONDENSED, "800", .5, x=150, fit=160)


@la("West Point")
def west_point(k):
    k.face = "#e8d6a8"
    k.add(rect(0, 84, W, 66, "#b8c8e0"), rect(0, 0, W, 84, k.lin([(0, "#ecdcb0"), (1, "#e2cc98")])))
    k.over(text(165, 30, "LOUISIANA", 22, "#1a1a1a", "500", SANS, ls=1.4),
           text(48, 28, "WEST POINT", 8, "#1a1a1a", "800", SANS))
    # a helmeted Athena's head over a striped shield, in black and white
    k.add(path("M28 70 L68 70 L68 98 C68 112 56 120 48 124 C40 120 28 112 28 98 Z", "#ffffff", stroke="#1a1a1a", sw=1.6),
          "".join(rect(30 + i * 5, 92, 2.6, 24 - abs(i - 3.5) * 1.6, "#1a1a1a") for i in range(8)),
          path("M34 72 C34 58 42 52 50 52 C58 52 64 58 64 70 L58 66 C56 74 52 80 48 80 C42 80 38 74 38 66 Z", "#f2f2f2",
               stroke="#1a1a1a", sw=1.2),
          path("M42 52 C40 44 46 36 56 38 C52 42 54 46 58 48 C62 44 68 46 70 52 C62 50 56 52 54 56", "none",
               stroke="#1a1a1a", sw=1.4),
          path("M20 58 C28 50 34 54 36 62 M76 58 C68 50 62 54 60 62", "none", stroke="#1a1a1a", sw=1.2))
    serial(k, 4, 112, 287, y=114, h=72, fill="#1a1a1a", inner="#f2f2f2", sw=12, iw=5)
    words(k, "U.S. MILITARY ACADEMY", 137, 14.6, "#1a1a1a", SANS, "500", 1, x=170, fit=160)


@la("World War II Veteran")
def ww2(k):
    plain(k, edge=NAVY)
    k.add(wave_flag(18, 46, 36, 24, pole="#8a8a8a"))
    code(k, "WW", 88, 44, 104)
    serial(k, 3, 114, 248)
    words(k, "WORLD WAR II VETERAN", 139, 18, NAVY, OLDSERIF, "400", .6, x=150, fit=176)


@la("Korean Veteran Service")
def korea_defense(k):
    plain(k, edge=NAVY)
    medal(k, ["#2a6a3a", "#f2c230", "#1a1a1a", "#1a1a1a", "#1a1a1a", "#f2c230", "#2a6a3a"], "disc", 18, 32, 26, 32,
          metal="#c8a050")
    code(k, "KW", 86, 44, 104)
    serial(k, 4, 110, 287)
    words(k, "Korean Defense Service Veteran", 138, 13.6, "#1a1a1a", OLDSERIF, "400", .2, x=165, fit=176)


def _korea_dove(x, y):
    return circle(x, y, 12, "#8ac8f0") + g(path("M-6 2 C-4 -2 0 -6 6 -6 C4 -4 4 -2 6 0 C2 0 0 4 -2 6 Z", "#ffffff"), x, y, 1)


def _korean(design, letters):
    @la(design)
    def plate(k):
        plain(k)
        k.add(us_flag(12, 14, 28, 18), _korea_dove(272, 26))
        for i, c in enumerate(letters):
            k.over(text(20 + i * 3, 56 + i * 20, c, 19, "#f2d4d8", "700", OLDSERIF, stroke="#c8283a", sw=.9))
        serial(k, 4, 100, 252)
        words(k, "KOREAN WAR", 139, 19, "#8ac8f0", SANS, "700", 2, x=165, fit=124)
    return plate


for _d, _l in (("Korean War Air Force", "USAF"), ("Korean War Army", "ARMY"), ("Korean War Coast Guard", "USCG"),
               ("Korean War Marine Corps", "USMC"), ("Korean War Navy", "NAVY")):
    _korean(_d, _l)


def _desert(design, letters, cd, n):
    @la(design)
    def plate(k):
        plain(k, edge=NAVY)
        k.add(ribbon_bar(246, 12, SWA, 36, 10))
        branch_letters(k, letters)
        if cd:
            code(k, cd, 108, 44, 104, size=None)
        serial(k, n, 130 if cd else 112, 287 if n > 3 else 246)
        k.over(text(95, 141, "DESERT", 16, NAVY, "700", OLDSERIF, ls=.6), text(210, 141, "STORM", 16, NAVY, "700", OLDSERIF,
                                                                               ls=.6))
    return plate


for _d, _l, _c, _n in (("Desert Storm Air Force", "USAF", "DF", 3), ("Desert Storm Army", "ARMY", "DA", 4),
                       ("Desert Storm Coast Guard", "USCG", "DG", 3), ("Desert Storm Marine Corps", "USMC", "DM", 3),
                       ("Desert Storm Navy", "NAVY", "", 4)):
    _desert(_d, _l, _c, _n)


def _vietnam(design, letters, cd, n):
    @la(design)
    def plate(k):
        plain(k, edge=NAVY)
        k.add(us_flag(12, 13, 28, 16), pow_mia(256, 10, .86), ribbon_bar(14, 126, VIETNAM, 26, 8))
        for i, c in enumerate(letters):
            k.over(text(20 + i * 9, 54 + i * 17, c, 18, NAVY, "700", OLDSERIF))
        code(k, cd, 74 if n > 3 else 82, 46, 104, fill=BLUE)
        serial(k, n, 96 if n > 3 else 98, 287 if n > 3 else 254)
        words(k, "VIETNAM VETERAN", 139, 17, RED, OLDSERIF, "700", 1, x=162, fit=150)
    return plate


for _d, _l, _c, _n in (("Vietnam Air Force", "USAF", "VA", 3), ("Vietnam Army", "ARMY", "AV", 4),
                       ("Vietnam Coast Guard", "USCG", "VC", 3), ("Vietnam Marine Corps", "USMC", "VM", 3),
                       ("Vietnam Navy", "NAVY", "VN", 4)):
    _vietnam(_d, _l, _c, _n)
