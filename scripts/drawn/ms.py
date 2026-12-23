"""Mississippi's specialty plates: the frame every module shares. The plates are
in ms_military.py, ms_nature.py, ms_schools.py and ms_orgs.py, drawn against the
Department of Revenue's gallery (dor.ms.gov/motor-vehicle/available-license-plates/
specialty-license-plates).

The frame: MISSISSIPPI across the top in the state's lettering, its four S's
trailing into interlocking loops below the line; tall narrow plate dies; the
plate's two-letter code stacked at the right; an emblem at the left; and a line
along the bottom. Newer designs print the county's number at the top right and
a PLACE STICKER HERE block at the lower right; older ones print COUNTY, MONTH
and YEAR tabs instead.

Serial convention: the references print 0000 (or 00000, A000, 0000L ...). We
keep each reference's pattern and fill its zeros with a stable sample."""

import dies
from kit import CONDENSED, OLDSERIF, SANS, SERIF, W, circle, drawn, g, path, rect
from lettering import lab, width

MS = "Mississippi"
BLK = "#1b1b1f"
INK = "#26282e"
NAVY = "#1f3a7a"
RED = "#c8242e"
GREEN = "#1f4f42"      # the wildlife plates' serial
WHITE = "#ffffff"
FACE = "#fbfbfb"
MIST = "#dfe8ea"       # the grey-green ground of the older scans
PALE = "#e6e8f1"       # the lilac-white ground of others
TAHOMA = "Verdana,Tahoma,'DejaVu Sans',sans-serif"
MYRIAD = "'Myriad Pro','Gill Sans',Candara,Verdana,sans-serif"
CURSIVE = "'Snell Roundhand','Apple Chancery','Brush Script MT',cursive"
BRUSHY = "'Brush Script MT','Segoe Script',cursive"
SLABF = "Rockwell,'Rockwell Extra Bold','Roboto Slab',Georgia,serif"
HEAVY = "'Arial Black',Impact,Arial,sans-serif"

# ---------------------------------------------------------------- the wordmark
# The state's name, drawn at eleven units to one of the plate's.

_P = ("M1255 55 L1335 55 C1375 55 1392 78 1392 108 C1392 142 1370 160 1342 158 C1330 157 1320 150 1318 142 C1337 150 1352 138 1352 106 C1352 84 1338 72 1308 75 "
      "L1308 205 C1308 225 1312 236 1322 243 L1254 243 C1265 236 1269 225 1269 205 L1269 92 C1269 72 1266 62 1255 55 Z")
_LETTERS = (
    "M142 243 C175 232 184 215 190 190 L209 95 C211 78 206 62 195 55 L255 55 C256 62 258 70 262 82 L303 188 L346 100 C351 80 355 65 345 55 L415 55 C407 65 407 75 410 88 "
    "L440 205 C444 225 452 235 463 243 L388 243 C398 235 403 225 400 210 L370 100 L303 241 C285 235 268 225 262 210 L221 103 L206 200 C203 220 206 235 203 243 Z",
    "M472 55 L536 55 C526 62 522 72 522 92 L522 205 C522 225 524 236 531 243 L469 243 C480 236 483 225 483 205 L483 92 C483 72 481 62 472 55 Z",
    # the four S's: bowl and diagonal, each cut where the next loop crosses it
    "M663 62 C640 44 600 42 578 62 C556 82 560 108 580 130 L649 196 C666 193 686 190 705 192 L620 118 C598 98 600 70 622 64 C640 60 655 82 663 110 Z",
    "M800 62 C777 44 735 42 713 62 C690 82 694 108 715 130 L826 244 C835 232 845 220 860 208 L756 118 C733 98 735 70 757 64 C775 60 790 82 800 110 Z",
    "M1012 62 C989 44 947 42 925 62 C902 82 906 108 927 130 L1018 221 C1028 208 1038 200 1052 192 L968 118 C945 98 947 70 969 64 C987 60 1002 82 1012 110 Z",
    "M1145 62 C1122 44 1080 42 1058 62 C1036 82 1040 108 1060 130 L1163 232 C1188 258 1193 290 1168 318 C1148 338 1125 344 1101 341 L1102 351 C1150 355 1190 335 1205 295 "
    "C1216 260 1206 225 1176 195 L1101 118 C1078 98 1080 70 1102 64 C1120 60 1135 82 1145 110 Z",
    # and their loops
    "M718 228 C738 256 732 292 700 319 C660 355 590 355 556 322 C520 288 522 240 556 214 C570 204 590 199 604 200 L622 226 C600 215 575 216 558 236 C540 262 545 295 568 318 "
    "C600 345 650 345 678 312 C699 288 701 260 678 233 Z",
    "M878 245 C901 285 896 335 860 373 C815 420 700 432 650 386 C638 376 630 366 624 355 L637 351 C660 400 730 416 780 398 C840 378 860 320 849 276 C848 266 852 255 860 247 Z",
    "M613 330 C608 280 622 230 664 205 C705 186 752 200 784 243 C745 222 700 215 668 232 C636 252 626 290 632 330 Z",
    "M1080 233 C1113 270 1113 330 1070 375 C1020 425 910 430 864 387 L862 373 C905 412 985 412 1030 375 C1072 340 1078 280 1045 243 Z",
    "M838 350 C815 320 818 255 858 220 C895 188 957 190 995 243 C955 215 905 212 876 238 C848 262 840 305 838 350 Z",
    "M1055 336 C1008 318 996 265 1028 225 C1055 194 1092 195 1117 236 C1090 222 1065 222 1048 240 C1025 265 1030 300 1060 322 Z",
    "M817 52 L888 52 C876 60 872 70 872 90 L872 194 L867 199 L834 171 L834 90 C834 70 830 60 817 52 Z",
    "M1175 55 L1243 55 C1231 62 1227 72 1227 92 L1227 205 C1227 225 1230 236 1241 243 L1213 243 C1211 225 1204 208 1188 191 L1188 92 C1188 72 1186 62 1175 55 Z",
    "M1526 55 L1590 55 C1580 62 1577 72 1577 92 L1577 205 C1577 225 1580 236 1591 243 L1526 243 C1535 236 1538 225 1538 205 L1538 92 C1538 72 1535 62 1526 55 Z")


def head(k, fill=BLK, x=149, y=9, s=1.0, edge=None):
    """MISSISSIPPI, x its middle and y its cap line; 132 wide, loops 33 deep."""
    body = path(" ".join(_LETTERS) + " " + _P, fill, stroke=edge, sw=14 if edge else None) + g(path(_P, fill, stroke=edge, sw=14 if edge else None), 136, 0)
    if edge:
        body += path(" ".join(_LETTERS) + " " + _P, fill) + g(path(_P, fill), 136, 0)
    k.over(g(body, round(x - 867 * s / 11, 2), round(y - 55 * s / 11, 2), round(s / 11, 4)))


# ---------------------------------------------------------------- shared frame

def holes(k, fill="#fdfdfd", edge="#a7abb2", low=True, xs=(61.5, 238.5), ty=14, by=136):
    k.over("".join(circle(x, y, 3.2, fill, stroke=edge, sw=.7) for x in xs for y in ((ty, by) if low else (ty,))))


def sticker(k, c=BLK, ink=WHITE, x=251, y=121, w=32, h=18.6):
    k.over(rect(x, y, w, h, c) if c else "", *(lab(x + w / 2, y + 6.4 + i * 4.3, t, 3.3, ink, tw, SANS, "700") for i, (t, tw) in enumerate((("PLACE", 10), ("STICKER", 14), ("HERE", 8.6)))))


def county(k, c=BLK, x=258, y=10):
    k.over(dies.run("00", x, y, 6, 13.6, 1.7, 8.6, c))


def tabs(k, c="#3a3d44", ink=WHITE, month=True, year=True, box=True):
    """The COUNTY, MONTH and YEAR tabs of the older plates."""
    if box:
        k.over(rect(253, 13, 29, 8.4, c, .8), lab(267.5, 19.3, "COUNTY", 5.6, ink, 23, SANS, "700"))
    if month:
        k.over(rect(14, 128, 29, 8.4, c, .8), lab(28.5, 134.3, "MONTH", 5.6, ink, 21, SANS, "700"))
    if year:
        k.over(rect(253, 128, 29, 8.4, c, .8), lab(267.5, 134.3, "YEAR", 5.6, ink, 16, SANS, "700"))


def serial(k, pat, x0, x1, fill, y=46, h=64, s=6.6, fat=False, edge=None, chars=None):
    """The serial between outer edges x0 and x1: zeros become sample digits."""
    n = pat.count("0")
    digits = iter(chars or k.number(n)) if n else iter("")
    body = "".join(next(digits) if c == "0" else c for c in pat)
    if fat:
        s = 8.6
    m = len(body)
    ratio = 1.31 if fat else 1.4
    w = (x1 - x0) / (ratio * (m - 1) + 1) if m > 1 else x1 - x0
    w = min(w, 27)
    pitch = (x1 - x0 - w) / (m - 1) if m > 1 else 0
    if edge:
        k.over(dies.run(body, x0 - 1, y - 1, w + 2, h + 2, s + 2, pitch, edge))
    k.over(dies.run(body, x0, y, w, h, s, pitch, fill))


def code(k, cd, x=267.4, top=46, bottom=110, fill=BLK, family=TAHOMA, weight="700", edge=None, cw=22, dw=40, gap=8):
    """The stacked code, one row to a letter, or to each '|' part."""
    rows = cd.split("|") if "|" in cd else list(cd)
    cap = (bottom - top - gap * (len(rows) - 1)) / len(rows)
    for i, r in enumerate(rows):
        base = round(top + cap * (i + 1) + gap * i, 1)
        size = round(cap / .728, 1)
        w = dw if len(r) > 1 else cw * {"I": .55, "J": .62, "1": .7, "M": 1.12, "W": 1.25, "L": .8, "F": .84, "E": .86, "S": .92, "T": .96}.get(r, 1)
        if edge:
            k.over(lab(x, base, r, size, fill, w, family, weight, stroke=edge, sw=2.2))
        k.over(lab(x, base, r, size, fill, w, family, weight))


def tag(k, body, fill=RED, size=15, w=None, y=133.4, x=150, family=SERIF, weight="700", **kw):
    """The line along the bottom, w wide."""
    k.over(lab(x, y, body, size, fill, w or min(172, width(body, size)), family, weight, **kw))


def panel(k, *art, rx=8, inset=3):
    """Art clipped to the plate's rounded face."""
    cid = k.id("face")
    k.defs.append(f'<clipPath id="{cid}">{rect(inset, inset, W - 2 * inset, 150 - 2 * inset, WHITE, rx)}</clipPath>')
    k.add(f'<g clip-path="url(#{cid})">' + "".join(a for a in art if a) + "</g>")


def ms(design, s="0000", x0=102, x1=236, sc=BLK, cd="", cc=None, t="", tc=RED, ts=15, tw=None, tf=SERIF, tb="700", tx=150, ty=133.4, tk=None, hc=BLK, he=None, face=FACE, top=None, low=None,
       old=False, fat=None, tab="#3a3d44", tink=WHITE, blk=BLK, bink=WHITE, co=BLK, rim="#c3c7cd", hole="#fdfdfd", cx=267.4, ce=None, sy=46, sh=64, sedge=None, chars=None, month=True, lowhole=True,
       cfam=TAHOMA, hx=149, hs=1.0):
    """One plate: the frame from its table entry; the decorated function adds
    the art under it. `top`/`low` are (y, colour) bands; `old` picks the COUNTY,
    MONTH and YEAR tabs and heavy dies over the newer sticker block."""
    def deco(fn):
        @drawn(MS, design)
        def draw(k):
            k.face = face if isinstance(face, str) else k.lin(face)
            panel(k, rect(0, 0, W, top[0], top[1]) if top else "", rect(0, low[0], W, 150 - low[0], low[1]) if low else "")
            if rim:
                k.add(rect(3, 3, W - 6, 144, "none", 8, stroke=rim, sw=1))
            holes(k, hole, low=lowhole)
            fn(k)
            head(k, hc, x=hx, s=hs, edge=he)
            if s:
                serial(k, s, x0, x1, sc, sy, sh, fat=old if fat is None else fat, edge=sedge, chars=chars)
            if cd:
                code(k, cd, cx, fill=cc or sc, edge=ce, family=cfam)
            if t:
                tag(k, t, tc, ts, tw, ty, tx, tf, tb, **(tk or {}))
            if old:
                tabs(k, tab, tink, month=month)
            else:
                if co:
                    county(k, co)
                if blk is not None:
                    sticker(k, blk, bink)
        return draw
    return deco


def outline(fill=NAVY, stroke=None, sw=1):
    """Mississippi's outline, 41 wide and 66 tall, from its top left."""
    d = ("M15.6 0 L41 .6 L39.2 22 L37.4 43 L37.6 64.6 L36 63.6 L32 63 L27.4 64.4 L23.8 66 L22.6 62.6 L20.8 59.8 L22 55 L.4 54.8 L1.6 51.4 L3.4 49.6 L2.6 47 L5.6 44.6 L4.6 42.4 L6.6 39.6 L5.4 37.4 "
         "L8 35.4 L6.8 32.8 L5 30.6 L6.8 28.2 L5 25.6 L6.4 23 L4.4 20.6 L6.8 18 L6.4 15.4 L9.4 12.8 L9.4 10 L12.2 8.4 L12 5.4 L14.6 3.6 Z")
    return path(d, fill, stroke=stroke, sw=sw if stroke else None, join="round")


__all__ = ["BLK", "BRUSHY", "CONDENSED", "CURSIVE", "FACE", "GREEN", "HEAVY", "INK", "MIST", "MYRIAD", "NAVY", "OLDSERIF", "PALE", "RED", "SANS", "SERIF", "SLABF", "TAHOMA", "WHITE", "ms", "outline", "panel"]
