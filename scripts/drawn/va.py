"""Virginia specialty plates, drawn against the DMV plate search pages
(dmv.virginia.gov/vehicles/license-plates/search/<plate>). This module holds
the frame every Virginia module shares and the DMV's scenic plates;
va_military.py, va_college.py, va_campus.py, va_orgs.py and va_causes.py hold the rest.

Virginia's frame: a pale face; VIRGINIA in blue flared-serif capitals between
small MONTH and YEAR boxes; four bolt holes, black on the older samples; a navy
serial in tall dies whose letters carry small serifs (the newest plates use a
plain, serifless die); a picture at the left and the cause along the bottom."""

import dies
import insignia as ins
import motifs
from emblems import ellipse
from kit import SANS, circle, drawn, g, line, path, poly, rect, star, text

VA = "Virginia"
BLUE = "#2b4fa8"
NAVY = "#1c2f66"
INK = "#17171b"
RED = "#c8202e"
WHITE = "#ffffff"
PALE = "#f8f9fc"
GREY = "#e4e6ea"
ROMAN = "'Minion Pro','Times New Roman',Times,serif"
GOUDY = "'Goudy Old Style','Sorts Mill Goudy',Georgia,serif"
FRIZ = "'Friz Quadrata Std','Friz Quadrata',Optima,'Times New Roman',serif"
NARROW = "'Arial Narrow','Helvetica Neue Condensed','Roboto Condensed',Arial,sans-serif"
MYRIAD = "'Myriad Pro','Segoe UI','Helvetica Neue',Arial,sans-serif"


def va(design):
    return drawn(VA, design)


# ------------------------------------------------------------------ lettering

# VIRGINIA's letters on a 100-unit cap height: (width, outline)
_CAPS = {
    "V": (98, "M0 0H38V6C30 7 29 10 32 18L53 72L73 18C76 10 74 7 66 6V0H98V6C91 8 89 11 86 18L56 102H44L11 18C8 11 6 8 0 6Z"),
    "I": (44, "M4 0H40V6C33 7 31 9 31 16V84C31 91 33 93 40 94V100H4V94C11 93 13 91 13 84V16C13 9 11 7 4 6Z"),
    "R": (92, "M2 0H46C68 0 80 10 80 27C80 41 72 50 58 53L77 84C81 91 85 93 92 94V100H64L37 55H31V84C31 91 33 93 40 94V100H4V94"
              "C11 93 13 91 13 84V16C13 9 11 7 2 6ZM31 9V46H40C54 46 60 40 60 27C60 15 53 9 40 9Z"),
    "G": (98, "M90 3V30H84C80 15 71 8 58 8C36 8 22 24 22 50C22 77 35 92 56 92C62 92 68 91 72 88V68C72 61 69 59 62 58V52H98V58"
              "C92 59 90 61 90 68V93C80 99 68 102 55 102C23 102 2 82 2 51C2 19 25 -2 57 -2C68 -2 77 0 84 4Z"),
    "N": (100, "M0 0H30L76 66V16C76 9 73 7 66 6V0H98V6C91 7 88 9 88 16V102H80L24 24V84C24 91 27 93 34 94V100H2V94C9 93 12 91 12 84V12C9 8 6 7 0 6Z"),
    "A": (102, "M44 -2H57L90 82C93 90 95 93 102 94V100H64V94C72 93 73 90 70 82L65 69H33L28 82C25 90 27 93 35 94V100H0V94C7 92 10 89 13 82ZM49 25L36 60H62Z"),
}


def virginia(fill=BLUE, x=150, y=9, h=20.5, w=140, stroke=None, sw=None):
    """VIRGINIA in the plate's flared capitals, centred on x, y its top."""
    s, gap = h / 100, 5
    total = sum(_CAPS[c][0] for c in "VIRGINIA") + gap * 7
    sx, out, px = w / total, "", 0
    for c in "VIRGINIA":
        out += g(path(_CAPS[c][1], fill, stroke=stroke, sw=sw), px, 0)
        px += _CAPS[c][0] + gap
    return g(out, x - w / 2, y, round(sx, 4), round(s, 4))


# where each die letter carries a serif: (share of the width, top or bottom, half width)
_FEET = {
    "A": ((.12, 1), (.88, 1)), "B": ((.02, 0), (.02, 1)), "D": ((.02, 0), (.02, 1)), "E": ((.02, 0), (.02, 1)), "F": ((.1, 0), (.12, 1)),
    "H": ((.12, 0), (.88, 0), (.12, 1), (.88, 1)), "J": ((.86, 0),), "K": ((.12, 0), (.9, 0), (.12, 1), (.9, 1)), "L": ((.12, 0), (.04, 1)),
    "M": ((.06, 0), (.94, 0), (.1, 1), (.9, 1)), "N": ((.06, 0), (.9, 0), (.12, 1)), "P": ((.02, 0), (.12, 1)), "R": ((.02, 0), (.12, 1), (.94, 1)),
    "T": ((.5, 1),), "U": ((.12, 0), (.88, 0)), "V": ((.12, 0), (.88, 0)), "W": ((.08, 0), (.92, 0)), "X": ((.14, 0), (.86, 0), (.14, 1), (.86, 1)),
    "Y": ((.12, 0), (.88, 0), (.5, 1))}
# arm ends that flare: (left or right end, top or bottom, down or up)
_ARMS = {"E": ((1, 0, 1), (1, 1, -1)), "F": ((1, 0, 1),), "L": ((1, 1, -1),), "T": ((0, 0, 1), (1, 0, 1)), "Z": ((0, 0, 1), (1, 1, -1))}


def serial(chars, x0, x1, fill=NAVY, y=43, h=64, s=5.8, ratio=.74, serif=True, w=None):
    """A run of Virginia dies between x0 and x1; letters carry small serifs."""
    n = len(chars)
    pitch = (x1 - x0) / (n - 1 + ratio)
    w = w or pitch * ratio
    out = dies.run(chars, round(x0, 2), y, round(w, 2), h, s, round(pitch, 2), fill)
    if serif:
        d = ""
        for i, ch in enumerate(chars):
            px, b = x0 + i * pitch, s * .92
            for u, low in _FEET.get(ch, ()):
                cx, yy, e = px + w * u, y + h * low, -1 if low else 1
                d += f"M{cx - b:.1f} {yy:.1f}H{cx + b:.1f}V{yy + e * 1.5:.1f}L{cx + s * .4:.1f} {yy + e * 3.6:.1f}H{cx - s * .4:.1f}L{cx - b:.1f} {yy + e * 1.5:.1f}Z"
            for right, low, e in _ARMS.get(ch, ()):
                ax, yy, q = px + w * right, y + h * low, -1 if right else 1
                d += f"M{ax + (.8 if right else -.8):.1f} {yy:.1f}V{yy + e * s * 2.1:.1f}L{ax + q * s * .9:.1f} {yy + e * s * .6:.1f}V{yy:.1f}Z"
        if d:
            out += path(d, fill)
    return out


def chars(k, n=3, m=3):
    """A stable sample number: n consonants, then m digits."""
    return dies.letters(k.slug, n) + (k.number(m) if m else "")


# ------------------------------------------------------------------ the frame

def stickers(k, fill=BLUE, ink=WHITE, y=12.6, left=True):
    """The MONTH and YEAR boxes."""
    for x, label in ((18, "MONTH"), (253, "YEAR")):
        if x > 20 or left:
            k.over(rect(x, y, 29, 8, fill), text(x + 14.5, y + 6.1, label, 5.6, ink, "700", SANS, fit=22))


def holes(k, dark=False, low=True, light="#d5d9e0"):
    for x, y in ((64, 13), (236, 13)) + (((64, 132), (236, 132)) if low else ()):
        k.over(circle(x, y, 2.9 if dark else 2.7, "#141416" if dark else WHITE, stroke=None if dark else light, sw=None if dark else .7))


def frame(k, face=PALE, head=BLUE, box=BLUE, dots=False, low=True, ink=WHITE):
    """Face, VIRGINIA, sticker boxes and bolt holes; dots=True for black holes."""
    k.face = face
    if head:
        k.over(virginia(head))
    if box:
        stickers(k, box, ink)
    holes(k, dots, low)


def number(k, x0=76, x1=277, fill=NAVY, st=None, n=3, m=3, **kw):
    k.over(serial(st or chars(k, n, m), x0, x1, fill, **kw))


def split(k, x0=17, x1=283, a=118, b=182, fill=NAVY, st=None, **kw):
    """The serial in two halves with the emblem between them."""
    st = st or chars(k)
    k.over(serial(st[:3], x0, a, fill, **kw), serial(st[3:], b, x1, fill, **kw))


def tag(k, body, fill=NAVY, size=14, w=None, family=FRIZ, x=150, y=136, weight="700", style=None, ls=None, **kw):
    """The bottom line; w sets its exact width."""
    k.over(text(x, y, body, size, fill, weight, family, ls=ls, style=style, fit=w, **kw))


def lab(x, y, body, size, fill, w=None, family=SANS, weight="700", **kw):
    return text(x, y, body, size, fill, weight, family, fit=w, **kw)


def caps(k, body, x, y, w, size, fill, family=ROMAN, weight="700", low=.78):
    """Small capitals w wide, centred on x: initials full size, the rest smaller."""
    wide = {"I": .4, "J": .5, "M": 1.12, "W": 1.2, "N": .92, "O": .95, "Q": .95, "&": .95}
    runs, total = [], 0
    for i, ch in enumerate(body):
        if ch == " ":
            total += size * .34
            continue
        first = (i == 0 or body[i - 1] == " ") and body[i:i + 3] not in ("OF ", "AT ", "AND", "THE")
        if i and body[i - 1] != " " and body[i - 2:i] in ("OF", "AT"):
            first = False
        z = size if first else size * low
        cw = z * .74 * wide.get(ch, .86)
        runs.append((ch, total, z, cw))
        total += cw
    s = w / total
    k.over("".join(text(round(x - w / 2 + (px + cw / 2) * s, 2), y, ch, round(z * min(1, s * .95), 2), fill, weight, family) for ch, px, z, cw in runs))


def plate(design, sx=(81, 283), digits=NAVY, plain=False, mid=False, low=True, st=None, **opts):
    """One plate: the frame, the art drawn by the function, then the serial.
    `plain` is the newest base (serifless dies, no words in the sticker boxes);
    `mid` splits the serial round a centre emblem."""
    def deco(fn):
        @va(design)
        def draw(k):
            o = dict(opts)
            if callable(o.get("face")):
                o["face"] = o["face"](k)
            frame(k, low=low, **o)
            fn(k)
            if mid:
                split(k, *(mid if isinstance(mid, tuple) else ()), fill=digits, st=st)
            elif sx:
                number(k, *sx, digits, st=st, serif=not plain, s=6.8 if plain else 5.8)
        return draw
    return deco


def band(k, fill, y=119, h=24, x=6, w=288):
    k.add(rect(x, y, w, h, fill))


def clip(k, d, body):
    """Clip body to the path d."""
    k._n += 1
    cid = k.id(f"c{k._n}")
    k.defs.append(f'<clipPath id="{cid}"><path d="{d}"/></clipPath>')
    return f'<g clip-path="url(#{cid})">{body}</g>'


def flag(x, y, w, h, **kw):
    return ins.wave(x, y, w, h, **kw)


# ------------------------------------------------------------------ scenic and special plates

@va("250th American Revolution Anniversary")
def va250(k):
    frame(k, "#f3f4f6", box=None)
    k.over(rect(23, 26, 27, 7, "#1f7fb8"), rect(252, 26, 27, 7, "#1f7fb8"))
    k.add(lab(15, 84, "VA", 21, BLUE, 24, family="'Avenir Next','Arial Black',Arial,sans-serif", weight="900", anchor="start"),
          lab(40, 84, "250", 21, RED, 30, family="'Avenir Next','Arial Black',Arial,sans-serif", weight="900", anchor="start"),
          rect(15, 86.4, 56, 1.1, "#9aa3b4"),
          lab(43, 94, "VIRGINIA'S HISTORY", 7, RED, 56, weight="900"), lab(43, 101, "IS AMERICA'S STORY", 7, BLUE, 56, weight="900"))
    number(k, 82, 282, serif=False, s=7)
    tag(k, "VA250.ORG", "#24488f", 16, 98, SANS, weight="900", y=138)


def _notes(spots):
    """Pairs and singles of eighth notes: (x, y, paired, tilt)."""
    out = ""
    for x, y, two, r in spots:
        n = ellipse(0, 0, 2.6, 1.9, INK, rotate=-20) + line(2.2, -.6, 2.2, -11, INK, .9)
        if two:
            n += ellipse(9, -1.4, 2.6, 1.9, INK, rotate=-20) + line(11.2, -2, 11.2, -12.6, INK, .9) + poly([(1.8, -11.4), (11.6, -13), (11.6, -10.4), (1.8, -8.8)], INK)
        else:
            n += path("M2.2 -11C3 -8 6.4 -7.6 5.4 -3.6C5.2 -6 3.6 -6.6 2.2 -7Z", INK)
        out += g(n, x, y, 1, rotate=r)
    return out


@va("Scenic Patriot")
def scenic_patriot(k):
    frame(k)
    red, w = "#e3232b", WHITE
    # A fifer from the waist up: cocked hat with white lace, face in outline, fife to the lips, red coat faced in black.
    k.add(_notes(((60, 26, 1, -6), (81, 34, 0, 18), (97, 44, 0, 14), (116, 42, 1, -8), (150, 50, 0, 20), (177, 42, 1, -10), (196, 43, 0, 6), (212, 47, 0, 0))))
    k.over(path("M208 143C206 122 208 106 222 100C232 95 246 94 252 96L262 98C274 95 285 100 288 112C290 122 289 134 289 143Z", red),
           path("M208 130V110C212 103 220 99 228 98L236 98C232 108 226 122 218 126C214 128 210 129 208 130Z", INK),
           path("M236 143C238 128 246 112 254 104L260 116L252 130L264 143Z", w, stroke=INK, sw=.7),
           path("M242 98L254 110L268 97L272 128L262 112L250 124L240 116L250 108Z", INK), path("M247 97L255 106L265 97L262 92H250Z", w, stroke=INK, sw=.8),
           circle(265, 127, 3, INK), circle(250, 130, .9, INK), circle(250, 136, .9, INK),
           path("M246 66C245 78 247 86 254 91C260 94 268 92 272 86C276 80 278 72 278 65Z", "#fbf7f2", stroke="#55504c", sw=.7),
           path("M240 65C238 74 240 84 248 88L250 82C246 78 247 70 249 65Z", "#4c2017"), path("M277 65C280 68 279 74 276 77Z", "#4c2017"),
           path("M257 71C259 70 261 70 263 71M268 71C270 70 272 70 274 71M266 72L268 79L265 80M261 85C264 86 267 86 269 84", "none", stroke="#55504c", sw=.8),
           path("M210 88L282 84.6V88.4L210 92Z", "#5a1c18", stroke=INK, sw=.5), rect(276, 84.2, 6, 4.8, INK),
           path("M238 92C236 86 242 83 247 86L252 84C255 88 254 94 250 97L247 112C248 120 244 126 238 124C234 122 233 116 236 108Z", w, stroke=INK, sw=.8),
           path("M229 60C228 48 234 42 246 38L258 28L272 36L286 34L289 48C284 56 278 60 276 64H240C236 64 231 63 229 60Z", INK),
           path("M239 63C246 54 248 42 262 38C270 36 280 42 287 46", "none", stroke=w, sw=1.3), path("M260 47V55M268 46L266 55", "none", stroke=w, sw=.9))
    k.over(serial(chars(k), 18, 222, NAVY))


@va("Lighthouses")
def lighthouses(k):
    frame(k, k.lin([(0, "#7f86cf"), (.45, "#c5c9ea"), (.72, "#e8dfcb"), (1, "#d9bd8c")]), "#2f3bb0", "#34407f", dots=True)
    beam = k.lin([(0, "#fdfdf4", .9), (1, "#fdfdf4", 0)], 0, 0, 1, 0)
    k.add(path("M64 32L300 22V66Z", beam), path("M0 112C24 104 60 108 92 116C150 126 230 116 300 122V150H0Z", "#dcc59a"),
          path("M34 150C40 134 58 122 62 114C78 124 92 134 96 150Z", "#8d8fc4", .75), path("M0 124C20 118 40 122 58 130", "none", stroke="#b99a62", sw=1))
    stripes = "".join(poly([(18.6 - i * .55, 58 + i * 11), (29.4 + i * .55, 58 + i * 11), (29.9 + i * .55, 63.5 + i * 11), (18.1 - i * .55, 63.5 + i * 11)], RED) for i in range(6))
    k.add(poly([(41, 70), (53, 70), (57, 116), (37, 116)], "#e6dcb6", stroke="#4a4438", sw=.8), path("M41 70C41 64 44 62 47 60C50 62 53 64 53 70Z", "#8a8272", stroke="#3a342c", sw=.8), path("M52 72L55.6 115M44 80V84M46 96V100", "none", stroke="#a89c78", sw=1.4),
          g(motifs.lighthouse(22, 90, ((0, 1, "#fbfbf6"),)), 56, 30, .92, .96),   # the black-and-white pair behind
          poly([(65.4, 50), (70, 50), (69, 82), (63.4, 82)], "#1d1d22"), poly([(60, 82), (66, 82), (65.4, 115), (58.6, 115)], "#1d1d22"), poly([(69, 82), (72.6, 82), (74, 115), (69.4, 115)], "#1d1d22"),
          poly([(19, 52), (29, 52), (33, 122), (15, 122)], "#fbfbf6", stroke="#3a3a42", sw=.6), stripes,
          rect(17.4, 50, 13.2, 2.4, "#1d1d22"), rect(20, 43, 8, 7, "#f2e6a8", stroke="#1d1d22", sw=1), path("M18.6 43L24 36L29.4 43Z", "#1d1d22"), line(24, 36, 24, 32.6, "#1d1d22", .9),
          rect(12.6, 120, 22.8, 4, "#8a2a22"))
    number(k, 84, 284)
    tag(k, "KEEP THE LIGHTS SHINING", INK, 13, 152, NARROW, y=138)


@va("Virginia Tech")
def virginia_tech(k):
    maroon = "#8a2a1e"
    frame(k, box="#3b46c8", head="#2f3fd0", dots=True)
    pyl = "".join(rect(x, 82, 4.6, 22, WHITE) for x in (32.4, 39.7, 47)) + rect(29.6, 79, 24.8, 3.2, WHITE) + rect(29.6, 104, 24.8, 3.2, WHITE)
    k.add(path("M15 53H69V95C69 107 52 113 42 121C32 113 15 107 15 95Z", maroon), path("M17.4 55.4H66.6V94.6C66.6 104.6 51 110.4 42 118C33 110.4 17.4 104.6 17.4 94.6Z", "none", stroke=WHITE, sw=1),
          lab(42, 66, "Virginia", 12, WHITE, 42, ROMAN, "400"), lab(42, 77, "Tech", 12, WHITE, 24, ROMAN, "400"), pyl)
    number(k, 74, 270, INK)
    tag(k, "GO HOKIES", maroon, 17, 116, GOUDY, y=137)


@va("Chesapeake Bay")
def chesapeake(k):
    frame(k, "#fbfdfb", NAVY, "#3a48a8")
    grass = "".join(path(f"M{x} {128 + (i * 5) % 7}C{x - 5 + (i * 7) % 11} {118 - (i * 3) % 6} {x + 5 - (i * 5) % 9} {106 - (i * 5) % 9} {x + ((i * 7) % 13) - 6} {92 + (i * 11) % 17}",
                         "none", stroke="#3fb283", sw=1.5, cap="round") for i, x in enumerate(range(76, 292, 6)))
    tall = "".join(path(d, "none", stroke="#4fbf90", sw=2, cap="round") for d in
                   ("M22 78C14 66 26 58 18 44", "M30 74C24 62 40 54 32 38", "M40 72C38 60 52 54 46 38", "M50 74C54 60 62 60 66 44", "M58 78C66 70 62 62 72 56"))
    blue, dk = "#4a7ed0", "#1f2a70"
    legs = "".join(path(d, "none", stroke=dk, sw=5, cap="round", join="round") + path(d, "none", stroke=blue, sw=3.2, cap="round", join="round") for d in (
        "M20 98C12 100 8 106 6 112", "M22 104C16 108 14 114 14 120", "M28 108C24 114 26 120 28 124",
        "M58 98C66 100 70 106 72 112", "M56 104C62 108 64 114 64 120", "M50 108C54 114 52 120 50 124", "M18 90C8 88 6 80 12 74", "M60 90C70 88 72 80 66 74"))
    claw = path("M10 76C4 68 8 58 17 57C13 62 15 66 19 68C22 64 20 60 21 58C27 63 25 74 17 78Z", blue, stroke=dk, sw=1)
    k.add(tall, grass, legs, claw, g(claw, 78, 0, -1, 1),
          path("M8 92C18 78 28 74 39 74C50 74 60 78 70 92C62 102 52 109 39 109C26 109 16 102 8 92Z", "#57b98c", stroke=dk, sw=1.2),
          path("M16 90C24 84 32 90 39 86C46 90 54 84 62 90M28 98C34 94 44 94 50 98M34 80C36 84 42 84 44 80", "none", stroke=dk, sw=.9),
          path("M24 81L27 76M31 78L33 73M47 78L45 73M54 81L51 76", "none", stroke=dk, sw=1.1), circle(33, 73, 1.7, dk), circle(45, 73, 1.7, dk),
          path("M34 134C36 126 46 124 54 128C58 132 54 138 44 138C38 138 34 137 34 134Z", "#e8c23a", stroke=dk, sw=.8),
          path("M38 134C40 130 48 129 51 132", "none", stroke=dk, sw=.7),
          path("M250 126C250 116 264 112 278 116C290 119 294 128 286 133C274 138 252 136 250 126Z", "#f0d24a", stroke=dk, sw=1),
          path("M256 126C258 120 270 118 280 122M260 130C266 126 278 126 285 129M256 122C262 116 272 116 278 118", "none", stroke=dk, sw=.8),
          path("M242 134C246 130 256 131 258 135C254 139 244 139 242 134Z", "#f6ecc0", stroke=dk, sw=.8))
    number(k, 78, 280)
    tag(k, "FRIEND OF THE CHESAPEAKE", "#2a3a9a", 10, 146, GOUDY, y=134)


@va("Clean Special Fuel")
def clean_fuel(k):
    green = "#1f8f5c"
    frame(k, k.lin([(0, "#f1f9fc"), (1, "#c3e3f3")]), "#2f55b8")
    k.add(path("M150 52C162 60 172 70 178 78C172 88 162 97 150 105C138 97 128 88 122 78C128 70 138 60 150 52Z", green),
          circle(150, 78, 15.6, "#bfe2f0", stroke="#0f5c3a", sw=1),
          path("M138 70C142 64 150 63 154 66C152 70 148 70 148 74C144 76 142 80 138 78C136 76 136 73 138 70ZM148 82C154 80 160 82 160 86C157 91 152 93 150 92C148 88 146 85 148 82ZM158 68C162 70 164 74 164 78C160 78 157 74 158 68Z", "#137046"),
          path("M126 78C134 82 140 84 144 90M174 78C166 74 160 72 156 66", "none", stroke="#8fd0b0", sw=1.4))
    split(k)
    tag(k, "Clean Special Fuel", green, 16, 154, SANS, y=138)


@va("Scenic: Mountains to Seashore")
def scenic(k):
    frame(k, k.lin([(0, "#a9dff2"), (.45, "#dff3f8"), (.62, "#f3f9f8"), (1, "#eef6f6")]), "#2f3fb8")
    k.add(path("M0 104L18 98L36 102L60 92L78 98L104 88C112 85 118 88 124 92L146 100L170 96L186 90C194 88 200 92 206 95L232 102L262 95L300 104V116H0Z", "#a3cfe6"),
          path("M0 106L40 104L84 100L130 104L180 101L240 106L300 104V118H0Z", "#c3e2ee"),
          path("M0 108C40 104 80 108 130 112C190 117 250 110 300 113V128C240 132 200 128 150 124C100 120 50 114 0 116Z", "#5cc88f"),
          path("M0 116C50 114 100 120 150 124C200 128 240 132 300 128V135C240 139 190 134 140 130C90 126 40 121 0 124Z", "#f0dcae"),
          path("M0 124C40 121 90 126 140 130C190 134 240 139 300 135V150H0Z", "#c9e8f4"), path("M0 129C50 125 90 131 140 135C190 139 250 142 300 140", "none", stroke=WHITE, sw=2))
    number(k, 48, 252)


@va("Scenic: Autumn Leaves")
def autumn(k):
    frame(k, "#fdfdfb", None, "#3a3426", dots=True)
    leaf = ("M0 -13L3 -7L7 -9L6 -3L12 -4L10 0L13 2L6 4L7 7L2 6L1 11L-1 11L-2 6L-7 7L-6 4L-13 2L-10 0L-12 -4L-6 -3L-7 -9L-3 -7Z")
    vein = "M0 15V-10M0 3L9 -3M0 3L-9 -3M0 5L6 6M0 5L-6 6M0 -2L4 -6M0 -2L-4 -6"
    warm = [k.lin([(0, "#f7e92a"), (.5, "#f59a1f"), (1, "#e0301c")], *d) for d in ((0, 0, 1, 1), (1, 0, 0, 1), (0, 1, 1, 0))] + [k.lin([(0, "#fdf04a"), (1, "#f2a81e")])]
    for i, (x, y, s, r) in enumerate(((14, 42, 1.5, 30), (8, 76, 2.1, -20), (18, 104, 1.2, 70), (18, 134, 1.7, 100), (52, 22, 1.9, 60), (56, 130, 1.8, -60),
                                      (92, 138, 1.3, 80), (128, 134, 1.4, -70), (166, 137, 1.5, 110), (200, 134, 1.3, -100), (252, 134, 2.1, 20), (284, 118, 1.6, -40),
                                      (287, 86, 1.8, 15), (278, 54, 1.8, 140), (290, 32, 1.3, 40), (242, 18, 1.7, -50), (264, 12, 1.1, 20), (30, 12, 1.1, -30), (222, 139, 1.1, 40))):
        k.add(g(path(leaf, warm[i % 4]) + path(vein, "none", stroke="#a83a12", sw=.6, opacity=.6), x, y, s, rotate=r))
    k.over(text(136, 30, "Virginia", 27, INK, "400", "'Lucida Calligraphy','Apple Chancery','Zapfino','Monotype Corsiva',cursive", style="italic", fit=104))
    number(k, 40, 246, INK)


@va("Great Seal")
def great_seal(k):
    gold, dk = "#e9bd4f", "#3a4a78"
    frame(k, "#fbfcfd", "#c03a40", "#2f4470")
    # Virtue, a generic robed figure with spear and sword, one foot on the fallen tyrant.
    fig = (path("M-5 -12C-6 -17 2 -18 2 -12L4 -8L7 4L3 5L4 12H-6L-5 4L-9 0L-7 -7Z", dk) + circle(-1, -15.6, 2.8, dk) + path("M-5 -18C-2 -21 3 -20 3 -16Z", dk) +
           line(-10, -20, -10, 13, dk, 1) + line(5, -4, 11, 4, dk, 1.2) + path("M-14 13C-8 9 6 9 15 13L10 15H-12Z", dk) + circle(12, 10.6, 1.8, dk) + path("M-3 -8V3M0 -8V3M3 -4V3", "none", stroke=gold, sw=.7))
    k.add(circle(150, 77, 27, dk), circle(150, 77, 25.6, gold), circle(150, 77, 24, "none", stroke=dk, sw=.6), circle(150, 77, 19, "#f0cb68", stroke=dk, sw=.7),
          ins.arc_text("VIRGINIA", 20.6, 0, 5.4, dk, cx=150, cy=77, span=66),
          ins.arc_text("SIC SEMPER TYRANNIS", 20.6, 180, 3.8, dk, cx=150, cy=77, span=96, inside=True), g(fig, 150, 77, .78))
    split(k, 16, 283, 115, 185)


@va("In God We Trust")
def in_god_we_trust(k):
    frame(k, k.lin([(0, "#2c56c4"), (.28, "#4f7ad6"), (.5, "#b8cdec"), (.7, "#f4f2f5"), (1, "#f3dcdf")]), None, "#e9eefa", ink="#2c56c4")
    red = k.lin([(0, "#d9626a", .12), (.4, "#d9626a", .75), (1, "#e58a90", .5)], 0, 0, 1, 0)
    k.add("".join(path(f"M60 {92 + i * 15}C120 {74 + i * 15} 170 {106 + i * 13} 224 {76 + i * 13}C252 {60 + i * 13} 280 {52 + i * 13} 300 {54 + i * 13}"
                       f"V{62 + i * 13}C280 {60 + i * 13} 254 {68 + i * 13} 228 {84 + i * 13}C174 {114 + i * 13} 124 {82 + i * 15} 60 {100 + i * 15}Z", red) for i in range(6)),
          path("M0 60C28 74 52 62 78 72L84 116C56 104 30 118 0 106Z", "#7e9bdc", .75),
          "".join(star(x, y, r, WHITE) for x, y, r in ((14, 72, 5), (34, 78, 6), (56, 74, 5.4), (24, 94, 6), (48, 96, 6.2), (70, 92, 5.4), (10, 104, 4), (74, 108, 4))))
    k.over(lab(150, 27, "IN GOD WE TRUST", 19, WHITE, 162, GOUDY, "400"))
    number(k, 50, 250)
    k.over(virginia(NAVY, y=118, h=17, w=136))


@va("University of Virginia")
def uva(k):
    frame(k, head="#2f3fd0", box="#3b46c8", dots=True)
    k.add(path("M16 51H38V57H33L43 93L53 57H48V51H71V57H66L49 109H37L20 57H16Z", "#f2582a"), rect(16, 71, 56, 13, WHITE),
          lab(44, 81.6, "VIRGINIA", 12.4, "#27307c", 52, "Optima,'Gill Sans','Trebuchet MS',sans-serif"))
    number(k, 75, 272, INK)
    tag(k, "University of Virginia", "#27307c", 15, 142, GOUDY, y=137)


def _crowned_bulldog():
    """A generic crowned bulldog's head, three-quarters right, mouth open."""
    dk, gr, lt, gold, pur = "#3b2a4c", "#b9b4bf", "#ece9ee", "#e3b04a", "#4c2a78"
    return (path("M10 14L6 2C5 -6 12 -10 18 -8C22 -16 34 -16 38 -8C46 -10 52 -4 50 2L46 14C34 8 22 8 10 14Z", gold, stroke=dk, sw=1.6) +
            path("M10 14C22 8 34 8 46 14L45 20C34 14 22 14 11 20Z", "#f3d78a", stroke=dk, sw=1.2) + path("M20 10C18 2 18 -4 22 -10M36 10C38 2 38 -4 34 -10M28 8V-14", "none", stroke=dk, sw=1) +
            "".join(circle(x, y, 2, pur) for x, y in ((14, -2), (28, -14), (42, -2))) + circle(28, 12.6, 1.8, RED) + circle(18, 14.4, 1.3, pur) + circle(38, 14.4, 1.3, pur) +
            path("M10 20C2 20 -4 26 -4 34L4 36C0 48 2 60 10 68C18 76 34 78 44 70C56 62 60 50 54 40C58 36 58 30 52 26L46 20C34 14 22 14 10 20Z", gr, stroke=dk, sw=1.8) +
            path("M-4 34C-6 26 0 20 10 20C6 26 4 32 4 36Z", "#8f8a98", stroke=dk, sw=1.2) + path("M52 26C56 28 58 34 54 40C52 34 50 30 46 26Z", "#8f8a98", stroke=dk, sw=1.2) +
            path("M14 30C20 24 28 28 30 34C24 38 16 38 14 30ZM38 34C40 28 48 26 50 32C50 36 42 38 38 34Z", WHITE, stroke=dk, sw=1) + circle(24, 32.4, 2, dk) + circle(43, 32.6, 1.9, dk) +
            path("M12 27C18 21 28 23 32 31M36 31C40 24 46 23 51 28", "none", stroke=dk, sw=2.4, cap="round") +
            path("M26 42C28 36 44 36 46 42C46 47 40 48 36 48C32 48 26 47 26 42Z", dk) + path("M30 40C33 38.6 38 38.6 40 39.6", "none", stroke=lt, sw=1) +
            path("M8 50C10 42 22 42 34 50C44 44 54 46 55 52C54 60 48 62 42 60L22 62C12 62 6 58 8 50Z", lt, stroke=dk, sw=1.4) +
            path("M18 60C24 56 36 56 44 59C44 68 38 73 31 73C24 73 18 68 18 60Z", "#7a1c22", stroke=dk, sw=1.2) + path("M24 68C26 63 36 63 39 67C36 72 28 72 24 68Z", "#e0616a") +
            poly([(20, 61), (23, 52), (26, 60)], WHITE, stroke=dk, sw=.7) + poly([(38, 60), (41, 52), (44, 59)], WHITE, stroke=dk, sw=.7) +
            "".join(circle(x, y, .8, dk) for x, y in ((14, 52), (17, 55), (20, 52), (48, 52), (51, 55))) + path("M34 48V54M12 40C8 42 7 46 7 48", "none", stroke=dk, sw=1))


@va("James Madison University")
def jmu(k):
    frame(k, k.lin([(0, "#bdb7ad"), (.3, "#c4b48e"), (.6, "#c9a75c"), (1, "#b98f3f")]), "#3d5f94", "#4f6c98", ink="#dbe3ee")
    k.add(g(_crowned_bulldog(), 15, 58, .86))
    number(k, 76, 284, "#33325c")
    tag(k, "JAMES MADISON UNIVERSITY", "#4c3a5e", 11, 160, "Optima,'Gill Sans',sans-serif", y=138, weight="400")


@va("Marine Corps: Semper Fidelis")
def marine(k):
    frame(k, head="#27338f", box="#3a44b0", dots=True)
    k.add(g(ega("#d8762c", "#7a3214", "#f2ac2e", "#f7f7f4"), 42, 75, .62))
    number(k, 74, 274, "#161c4c")
    tag(k, "SEMPER FIDELIS", "#a5353a", 18, 138, ROMAN, y=138, weight="400")


def ega(c="#d8a030", dk="#4a3208", land="#e8b83a", sea="#f4f4f0"):
    """The eagle, globe and anchor in outline colours, about 90 by 84 round the origin."""
    anchor = (path("M24 -20L40 -34M31 -34L42 -22M36 -27L-26 30", "none", stroke=dk, sw=6.6, cap="round") + path("M24 -20L40 -34M31 -34L42 -22M36 -27L-26 30", "none", stroke=c, sw=4.2, cap="round") +
              path("M-34 0C-44 18 -36 40 -14 42C-2 43 8 40 14 34L6 33C-4 36 -18 34 -24 26C-30 18 -30 8 -26 0L-32 -8L-42 2Z", c, stroke=dk, sw=1.6) + path("M14 34L18 44L2 42Z", c, stroke=dk, sw=1.4))
    globe = (circle(4, 10, 24, sea, stroke=dk, sw=2.2) + path("M-19 4H27M-19 16H27M-14 -6H22M-13 26H21M4 -14V34M-8 -11C-16 2 -16 18 -8 31M16 -11C24 2 24 18 16 31", "none", stroke="#8d8d88", sw=.8) +
             path("M-10 -8C-4 -14 8 -14 12 -10C8 -6 6 -2 2 0C0 6 -6 4 -8 0C-12 -2 -12 -5 -10 -8ZM4 6C12 4 20 8 20 14C16 20 14 28 8 29C6 22 2 16 4 6Z", land, stroke=dk, sw=1))
    wing = "M2 -28C10 -40 26 -44 46 -42C40 -38 38 -36 32 -35C34 -32 28 -30 24 -30C24 -26 18 -25 14 -25C12 -21 6 -20 2 -20Z"
    eagle = (path(wing, c, stroke=dk, sw=1.4) + g(path(wing, c, stroke=dk, sw=1.4), 6, 0, -1, 1) + path("M-3 -30C-3 -40 9 -40 9 -30L12 -14H-6Z", c, stroke=dk, sw=1.4) +
             path("M0 -40C-2 -48 8 -48 8 -42L12 -40L7 -38Z", "#fbf6ea", stroke=dk, sw=1.2) + path("M-14 -50C-4 -56 4 -48 20 -53", "none", stroke=dk, sw=1.6))
    return anchor + globe + eagle


@va("Purple Heart")
def purple_heart(k):
    frame(k, head="#2f55c0")
    k.add(ins.medal("purple_heart", 26, 36, 1.38))
    number(k, 62, 280)
    tag(k, "COMBAT WOUNDED", "#c8262e", 18, 158, ROMAN, y=138, weight="400")


@va("Animal Friendly")
def animal_friendly(k):
    frame(k, head="#2f3fd0", box="#3b46c8", dots=True)
    r = "#ef2b2f"
    # a black cat curled round a red-and-white puppy
    k.add(path("M26 50C20 48 20 42 22 40L30 44C36 41 44 42 48 46L56 44C58 52 56 58 52 62C62 72 66 88 60 100C54 112 40 116 28 113C44 108 50 98 46 86C42 76 32 70 28 62C25 58 25 54 26 50Z", INK),
          path("M60 96C68 92 68 80 62 76", "none", stroke=INK, sw=4, cap="round"),
          path("M14 54L26 58C34 60 40 66 38 74C46 82 48 96 40 106C34 113 20 115 10 112L16 98C12 92 14 86 18 82C12 80 8 72 8 66Z", WHITE, stroke=INK, sw=1.6),
          path("M14 54C6 54 3 64 4 74C9 76 14 72 15 66Z", r, stroke=INK, sw=1.2), path("M26 58C34 60 40 66 38 74C32 74 27 68 26 58ZM22 92C30 88 40 92 41 102C34 108 24 104 22 92Z", r),
          circle(20, 66, 1.5, INK), circle(29, 68, 1.5, INK), ellipse(22, 74, 3, 2.2, INK), path("M22 76C22 80 27 80 29 77", "none", stroke=INK, sw=1),
          path("M14 112C10 106 14 100 20 100M28 112C26 106 30 102 34 102", "none", stroke=INK, sw=1.2),
          path("M33 52L37 53M44 53L48 52M39 57L41 58L43 57", "none", stroke=WHITE, sw=1.2, cap="round"), path("M60 60L66 58M60 63L67 63", "none", stroke=INK, sw=.7))
    number(k, 72, 276, "#1a245e")
    tag(k, "I'm animal friendly", "#d92a30", 17, 150, "'Cooper Black','American Typewriter','Bookman Old Style',Rockwell,serif", y=137)


def _hand(c):
    """A child's painted handprint, palm at the origin, fingers up, about 40 tall."""
    f = lambda x, y, x2, y2, w: line(x, y, x2, y2, c, w)
    return (path("M-10 -2C-8 -8 8 -9 11 -3C13 5 10 14 2 15C-7 16 -12 8 -10 -2Z", c) + f(-8, -8, -12, -21, 4.6) + f(-2, -10, -3.4, -26, 4.8) + f(4, -10, 5.4, -25, 4.8) +
            f(10, -7, 14, -19, 4.4) + f(-10, 4, -19, -3, 4.8) + path("M-4 2C0 6 5 5 7 1M-5 8C-1 10 3 10 6 8", "none", stroke=WHITE, sw=.9, opacity=.5))


@va("Kids First")
def kids_first(k):
    frame(k, "#dfe6ee", None, "#3f6f9e", dots=True)
    cols = ("#3a5fc0", "#c8303a", "#2f9a5a", "#8a3a8a", "#3f8fc0", "#c8303a", "#2f9a5a", "#c03a78")
    for i, ch in enumerate("VIRGINIA"):
        k.over(text((80, 94, 112, 134, 156, 172, 190, 212)[i], 32, ch, 27, cols[i], "700", "'Comic Sans MS','Chalkboard SE','Marker Felt',sans-serif"))
    k.add(g(_hand("#d3202c"), 55, 60, 1.02, rotate=8), g(_hand("#d3202c"), 32, 105, 1.02, rotate=-18))
    number(k, 78, 278, "#18205c")
    for x, w, body in ((106, 66, "KIDS"), (194, 86, "FIRST")):
        for i, ch in enumerate(body):
            n = len(body)
            k.over(text(x - w / 2 + w * (i + .5) / n, 142, ch, 24, (("#c8303a", "#8a3a8a", "#3a5fc0", "#c03a78"), ("#3a5fc0", "#c8303a", "#3a5fc0", "#2f9a5a", "#3a5fc0"))[x > 150][i], "700", "'Comic Sans MS','Chalkboard SE',sans-serif"))


@va("Wildlife: Whitetail Deer")
def whitetail(k):
    frame(k, "#f7faf3", "#2f3fd0", "#3b46c8", dots=True)
    ant, dk = "#e6d23c", "#17100e"
    k.add("".join(path(d, "none", stroke=c, sw=w, cap="round", join="round") for c, w in ((dk, 4.4), (ant, 2.6)) for d in (
              "M27 72C22 66 16 60 15 52C14 47 13 44 13 41M15 52C18 48 20 44 20 40M17 58C20 54 24 52 25 49M24 66C27 62 28 58 27 53", "M33 70C36 64 42 60 44 54C46 49 45 44 48 41M44 54C40 50 37 46 35 40M41 59C46 57 50 54 52 50M35 66C34 62 33 58 32 54")),
          path("M35 73C38 68 43 65 47 63C48 68 45 74 40 76ZM26 74C22 72 19 68 19 63C23 64 27 67 29 71Z", ant, stroke=dk, sw=1),
          path("M20 80C21 74 26 70 32 71C38 72 42 77 44 82C46 84 45 88 42 89C46 92 52 91 58 90C54 98 48 104 42 109C38 113 34 118 31 122C29 114 24 106 21 98C19 92 19 86 20 80Z", dk),
          path("M24 94C28 91 34 91 40 93C36 98 32 101 28 105C26 101 24 98 24 94Z", "#6a1c14"), path("M28 78C29 74 34 74 35 77C35 80 30 81 28 78Z", "#efe2c8"), circle(32, 77.6, 1.4, dk),
          path("M36 76C39 78 41 80 42 82C39 82 36 80 36 76Z", "#7a2418"), path("M24 86C27 84 31 86 34 88C31 91 28 92 26 92C24 90 23 88 24 86Z", "#f7f4ea"), path("M36 86C38 87 40 87 42 86.6", "none", stroke="#efe2c8", sw=1.4), circle(43.4, 84, 1.3, "#4a4440"))
    number(k, 78, 272, INK)
    tag(k, "WILDLIFE CONSERVATIONIST", "#2f3fd0", 11.4, 154, GOUDY, y=133)


@va("Wildflower")
def wildflower(k):
    frame(k, "#fbfbfb", RED, "#2f4fc0")

    def susan(x, y, r):
        return ("".join(g(path(f"M0 0C{-r * .3} {-r * .5} {-r * .22} {-r} 0 {-r}C{r * .22} {-r} {r * .3} {-r * .5} 0 0Z", "#f2c12a", stroke="#c88a14", sw=.4), x, y, 1, rotate=a)
                        for a in range(0, 360, 27)) + circle(x, y, r * .3, "#4a2512") + circle(x - r * .06, y - r * .08, r * .16, "#7a4522"))

    def bloom(x, y, r, c, dk, n=5):
        return "".join(g(path(f"M0 0C{-r * .7} {-r * .4} {-r * .4} {-r} 0 {-r}C{r * .4} {-r} {r * .7} {-r * .4} 0 0Z", c, stroke=dk, sw=.4), x, y, 1, rotate=a)
                       for a in range(0, 360, 360 // n)) + circle(x, y, r * .2, "#f6e06a")
    k.add(path("M24 128C22 100 34 76 22 44M22 60C32 48 46 40 40 28M24 90C44 86 54 98 60 112M20 108C8 100 6 90 10 80M260 138C274 140 286 132 282 118", "none", stroke="#5fae5a", sw=1.2),
          path("M30 88C36 82 44 84 46 88C40 92 34 92 30 88ZM16 66C8 64 6 58 8 54C14 56 18 60 16 66ZM252 136C246 132 244 128 246 124C252 126 254 130 252 136Z", "#7cc070"),
          susan(26, 56, 17), susan(12, 32, 9), susan(256, 126, 11),
          "".join(bloom(x, y, 7.4, "#5b83dc", "#2a4aa8") for x, y in ((10, 78), (22, 74), (18, 88), (32, 82), (8, 92), (28, 94))),
          "".join(bloom(x, y, 6, "#f2938a", "#c4483e", 6) for x, y in ((14, 110), (26, 106), (38, 110), (20, 120), (32, 121), (10, 122), (44, 120), (50, 108))))
    number(k, 58, 280, NAVY)
    tag(k, "WILDFLOWERS", "#d2453f", 20, 176, ROMAN, y=138, weight="400")


@va("Washington Nationals")
def nationals(k):
    r = "#d8262e"
    frame(k, "#f2f2f1", "#2f62ac", "#3a6eb0")
    # a script W in the club's red: looped entry stroke, two bowls and a closing curl
    w = ("M38 54C22 53 9 60 8 71C8 77 12 81 16 80C20 79 21 74 18 71C18 67 23 65 28 65C22 78 16 90 18 99C20 108 32 109 40 103C49 107 60 101 66 86C70 74 69 60 65 52C62 45 56 44 54 52"
         "C61 51 63 62 61 74C59 86 55 95 49 97C54 88 59 76 58 66C57 57 50 53 43 58C35 65 33 82 36 95C33 101 27 103 25 98C23 91 31 72 38 54ZM45 91C41 82 42 72 47 66C52 68 50 80 45 91Z")
    k.add(path(w, r, stroke=WHITE, sw=3, join="round"), path(w, r))
    number(k, 80, 283)
    tag(k, "WASHINGTON NATIONALS", r, 13, 154, "'Avenir Next Condensed','Gill Sans',sans-serif", y=139)


@va("Support Our Troops")
def support_troops(k):
    frame(k, k.lin([(0, "#cfd0d6"), (.4, "#eceef1"), (1, "#dcdfe4")]), None, "#3a302c", ink="#d9cfc4")
    k.add(clip(k, "M0 0H300V26C250 48 210 46 160 34C110 22 60 24 0 40Z",
               path("M0 8C60 -4 120 8 180 18C230 26 270 20 300 8V0H0Z", "#8d2a30") + path("M0 22C60 8 120 16 180 28C230 38 270 32 300 18V8C270 20 230 26 180 18C120 8 60 -4 0 8Z", "#e6d5d4") +
               path("M0 40C60 24 110 22 160 34C210 46 250 48 300 26V18C270 32 230 38 180 28C120 16 60 8 0 22Z", "#a8333a") + path("M204 0H300V30C270 40 236 42 204 34Z", "#36477c") +
               "".join(star(x, y, 5, "#e9ecf4", rot=r) for x, y, r in ((220, 12, -70), (238, 28, -90), (256, 10, -110), (276, 24, -80), (290, 6, -90)))))
    red, bl = "#d8333c", "#2743a6"
    pic = (rect(12, 50, 60, 52, WHITE) + "".join(path(f"M12 {54 + i * 11}C32 {48 + i * 11} 52 {60 + i * 11} 72 {52 + i * 11}V{57.4 + i * 11}C52 {65.4 + i * 11} 32 {53.4 + i * 11} 12 {59.4 + i * 11}Z", red) for i in range(5)) +
           path("M12 50H50V74C38 78 24 70 12 74Z", bl) + "".join(star(x, y, 2.1, WHITE) for x, y in ((18, 54), (26, 56), (17, 62), (24, 65), (46, 54), (47, 62), (17, 70), (36, 53))) +
           # a kneeling soldier in helmet and a child, in silhouette
           path("M16 102C14 88 20 80 28 78C27 76 25 73 25 69C23 60 32 56 38 57C46 58 50 64 49 70L51 72L46 74C46 78 42 80 38 80C42 84 40 92 46 96L52 102Z", bl, stroke=WHITE, sw=.9) + line(20, 64, 20, 96, bl, 2) +
           path("M52 102C52 97 55 95 57 94C52 91 52 82 60 80C68 80 71 88 66 93C70 96 72 99 72 102Z", bl, stroke=WHITE, sw=.9))
    k.add(clip(k, "M12 50H72V102H12Z", pic), lab(42, 107, "www.supporttroops.com", 4, "#6a6f86", 44, weight="400"))
    script = "'Brush Script MT','Snell Roundhand','Segoe Script',cursive"
    k.over(text(150, 33, "Virginia", 34, "#d2232c", "700", script, style="italic", fit=106, stroke=WHITE, sw=1.6), text(150, 33, "Virginia", 34, "#c9212b", "700", script, style="italic", fit=106))
    number(k, 78, 284, "#2b3a66")
    tag(k, "Support Our Troops!", "#c3262f", 19, 156, "'Brush Script MT','Marker Felt','Segoe Script',cursive", y=139, style="italic")


@va("Radford University")
def radford(k):
    r = "#d3202e"
    frame(k, "#f6f6f8", "#1f4a62", None)
    k.over(rect(23, 27, 28, 7.6, r), rect(251, 27, 28, 7.6, r))
    k.add(path("M16 62C28 62 34 58 39 57C44 58 50 62 62 62C64 80 54 92 39 100C24 92 14 80 16 62Z", r), path("M22 87C30 83 36 86 41 88C47 85 52 86 56 88C52 93 46 97 39 100C32 97 26 93 22 87Z", "#24506b"),
          path("M22 87C30 83 36 86 41 88C47 85 52 86 56 88", "none", stroke=WHITE, sw=1),
          lab(39, 82, "R", 25, WHITE, family="'Trajan Pro','Times New Roman',serif"), lab(22.4, 77, "19", 9, WHITE, family=ROMAN), lab(55, 77, "10", 9, WHITE, family=ROMAN))
    number(k, 82, 282, serif=False, s=7)
    tag(k, "Radford University", r, 16, 126, GOUDY, y=137)
