"""Tennessee causes, wildlife, arts, sports and college plates: the second half of
`tn.py`, split out in Dec 2026 and redrawn against the Department of Revenue's
gallery images. Everything is placed in plate units (300x150) read off the
reference; the serial is drawn as Tennessee's own tall, even-stroke dies."""

import math

from kit import (BLOCK, BRUSH, CONDENSED, OLDSERIF, SANS, SCRIPT, SERIF, circle, ellipse, g, line, path, poly,
                 rect, star, text)
from tn import tn

TN_NAME = "Tennessee"
INK = "#101014"
GREY = "#8b939d"
COURIER = "'Courier New',Courier,monospace"
HUMANIST = "'Gill Sans','Trebuchet MS','Helvetica Neue',Arial,sans-serif"
FUTURA = "'Futura','Century Gothic','Helvetica Neue',Arial,sans-serif"
CENTURY = "'Century Schoolbook','New Century Schoolbook',Georgia,serif"
GEO = "'Avenir Next',Avenir,Montserrat,'Helvetica Neue',Arial,sans-serif"
CASUAL = "'Marker Felt','Chalkboard SE','Comic Sans MS',cursive"
SLABB = "Rockwell,'Roboto Slab',Georgia,serif"
HEAVY = "'Arial Black','Helvetica Neue',Arial,sans-serif"


# ---------------------------------------------------------------- the serial
# Same tall, even-stroke dies as tn_college.py, with square letter ends and the letters that set lacks.
# Curved and right-angled glyphs, as centre lines in fractions of the glyph's width and height.
_STROKES = {
    "0": "M0 .27 C0 .08 .14 0 .5 0 C.86 0 1 .08 1 .27 L1 .73 C1 .92 .86 1 .5 1 C.14 1 0 .92 0 .73 Z",
    "B": "M0 0 L.55 0 C.86 0 .96 .08 .96 .23 C.96 .39 .84 .46 .55 .46 L0 .46 M.55 .46 C.88 .46 1 .56 1 .72 "
         "C1 .92 .88 1 .55 1 L0 1 L0 0",
    "C": "M1 .29 L1 .27 C1 .08 .86 0 .5 0 C.14 0 0 .08 0 .27 L0 .73 C0 .92 .14 1 .5 1 C.86 1 1 .92 1 .73 L1 .71",
    "E": "M1 0 L0 0 L0 1 L1 1 M0 .48 L.82 .48",
    "F": "M1 0 L0 0 L0 1 M0 .48 L.82 .48",
    "G": "M.97 .2 C.92 .06 .78 0 .5 0 C.14 0 0 .08 0 .27 L0 .73 C0 .92 .14 1 .5 1 C.86 1 1 .92 1 .73 L1 .56 "
         "L.55 .56",
    "H": "M0 0 L0 1 M1 0 L1 1 M0 .48 L1 .48",
    "I": "M.5 0 L.5 1 M.1 0 L.9 0 M.1 1 L.9 1",
    "L": "M0 0 L0 1 L1 1",
    "P": "M0 1 L0 0 L.5 0 C.88 0 1 .09 1 .28 C1 .48 .88 .57 .5 .57 L0 .57",
    "S": "M1 .26 C1 .08 .85 0 .5 0 C.16 0 .02 .08 .02 .24 C.02 .56 1 .42 1 .75 C1 .92 .85 1 .5 1 C.15 1 0 .92 0 .73",
    "T": "M0 0 L1 0 M.5 0 L.5 1",
    "U": "M0 0 L0 .73 C0 .92 .14 1 .5 1 C.86 1 1 .92 1 .73 L1 0",
    "-": "M0 .5 L1 .5",
}
_STROKES["O"] = _STROKES["0"]


def _glyph(ch, x, y, w, h, s, fill):
    """One die, its outer box at (x, y, w, h), drawn with an even stroke `s`."""
    if ch in _STROKES:
        out, xy = [], 0
        for tok in _STROKES[ch].split():
            cmd = tok[0] if tok[0].isalpha() else ""
            num = tok[len(cmd):]
            if num:
                span, off = ((w - s, x + s / 2), (h - s, y + s / 2))[xy % 2]
                num = f"{float(num) * span + off:.2f}"
                xy += 1
            out.append(cmd + num)
        return path(" ".join(out), "none", stroke=fill, sw=s, cap=None if ch in "0O" else "square")
    d, mid = s * 1.12, w / 2
    # letters with diagonals, as outlines so their feet end square on the line
    if ch == "A":
        t, yb = s * 1.3, h * .64
        edge = (w - t) / 2 * (h - yb) / h + s * .6
        pts = ((0, h), ((w - t) / 2, 0), ((w + t) / 2, 0), (w, h), (w - d, h), (mid, s * 1.4), (d, h))
        bar = rect(f"{x + edge:.2f}", f"{y + yb:.2f}", f"{w - 2 * edge:.2f}", f"{s * .85:.2f}", fill)
        return bar + poly([(x + px, y + py) for px, py in pts], fill)
    if ch == "R":
        leg = ((w * .4, h * .55), (w * .4 + d, h * .55), (w, h), (w - d * 1.05, h))
        return _glyph("P", x, y, w * .96, h, s, fill) + poly([(x + px, y + py) for px, py in leg], fill)
    if ch == "V":
        t = s * 1.3
        pts = ((0, 0), ((w - t) / 2, h), ((w + t) / 2, h), (w, 0), (w - d, 0), (mid, h - s * 1.4), (d, 0))
    elif ch == "W":
        q, t = w / 4, s * .78
        pts = ((0, 0), (q - t / 2, h), (q + t / 2, h), (mid, h * .42), (3 * q - t / 2, h), (3 * q + t / 2, h), (w, 0), (w - t, 0),
               (3 * q, h * .68), (mid + t * .45, h * .12), (mid - t * .45, h * .12), (q, h * .68), (t, 0))
    elif ch == "N":
        pts = ((0, h), (0, 0), (s * 1.1, 0), (w - s, h * .66), (w - s, 0), (w, 0), (w, h), (w - s * 1.1, h), (s, h * .34), (s, h))
    elif ch == "M":
        pts = ((0, h), (0, 0), (s * 1.1, 0), (mid, h * .5), (w - s * 1.1, 0), (w, 0), (w, h), (w - s, h), (w - s, h * .3),
               (mid + s * .4, h * .76), (mid - s * .4, h * .76), (s, h * .3), (s, h))
    elif ch == "K":
        pts = ((0, 0), (s, 0), (s, h * .44), (w - d * 1.05, 0), (w, 0), (w * .52, h * .43), (w, h), (w - d * 1.1, h),
               (w * .36, h * .55), (s, h * .68), (s, h), (0, h))
    elif ch == "Y":
        pts = ((0, 0), (d, 0), (mid, h * .42), (w - d, 0), (w, 0), (mid + s / 2, h * .58), (mid + s / 2, h), (mid - s / 2, h),
               (mid - s / 2, h * .58))
    else:
        raise KeyError(f"no plate die for {ch!r}")
    return poly([(x + px, y + py) for px, py in pts], fill)


def dies(k, chars, x, y=42, fill=INK, h=64, w=27.2, pitch=34.7, s=6.6):
    """A run of the big plate dies: outer left edge x, top y, each w wide and set `pitch` apart."""
    k.over("".join(_glyph(c, x + i * pitch, y, w, h, s, fill) for i, c in enumerate(chars)))


def stack(k, two, x, y=42, fill=INK, h=26.6, w=17.4, gap=36.4, s=5.4):
    """Tennessee's two small letters, one above the other, as tall together as the digits."""
    k.over("".join(_glyph(c, x, y + i * gap, w, h, s, fill) for i, c in enumerate(two)))


# ---------------------------------------------------------------- lettering and boxes
def lab(x, y, body, size, fill, w=None, family=SANS, weight="700", anchor="middle", style=None, ls=None, stroke=None,
        sw=None, rotate=None, opacity=None):
    """A line of lettering set to exactly `w` units wide, as measured on the reference."""
    t = text(x, y, body, size, fill, weight, family, anchor, ls, style, None, opacity, stroke, sw, None, rotate)
    if w:
        t = t.replace("<text ", f'<text textLength="{w}" lengthAdjust="spacingAndGlyphs" ', 1)
    return t


def boxes(color=GREY, tl=True, tr=True, bl=True, br=True, y0=11, y1=116, x0=17, x1=252, w=31, h=22, sw=.8):
    """The registration-decal boxes at their printed size."""
    out = ""
    for on, x, y in ((tl, x0, y0), (tr, x1, y0), (bl, x0, y1), (br, x1, y1)):
        if on:
            out += rect(x, y, w, h, "none", rx=4, stroke=color, sw=sw)
    return out


def year(two, fill=INK, x=252, y=11, w=31, h=22, weight="400", field="none", size=20, stroke=None):
    """A sample year sticker printed in the top-right decal box."""
    return (rect(x, y, w, h, field, rx=4, stroke=stroke or fill, sw=.8) +
            text(x + w / 2, y + h * .5 + size * .36, two, size, fill, weight, SANS))


def curve(d, stroke, sw=1, opacity=None):
    """An open stroke with round ends."""
    return path(d, "none", opacity, stroke, sw, "round", "round")


def scallops(x0, x1, y, r, fill, seed=0, amp=6, top=0):
    """A leafy edge: rounded clumps hanging from `top` down to about y."""
    d, x, i = f"M{x0} {top} L{x0} {y}", x0, 0
    while x < x1:
        step = r * (1.1 + .5 * math.sin(i * 2.3 + seed))
        yy = y + amp * math.sin((x + step) * .045 + seed) + 2.4 * math.sin(i * 1.7)
        d += f" A{step * .56:.1f} {step * .56:.1f} 0 0 0 {x + step:.1f} {yy:.1f}"
        x, i = x + step, i + 1
    return path(d + f" L{x:.1f} {top} Z", fill)


def arc_text(cx, cy, r, body, a0, a1, size, fill, family=SANS, weight="700", inside=False, sx=1):
    """Letters set one by one round a circle from angle a0 to a1 (degrees, 0 = east, clockwise);
    `inside` stands them on the lower arc, reading left to right."""
    wide = [{"I": .55, "S": .86, "J": .7, ".": .5, "i": .45, "l": .45, "j": .45, "f": .5, "r": .6, "t": .55, " ": .6, "N": 1.12,
             "O": 1.12, "H": 1.12, "M": 1.3, "W": 1.4, "A": 1.08, "D": 1.08, "G": 1.1, "m": 1.4, "w": 1.3}.get(c, 1) for c in body]
    span = sum(wide) - (wide[0] + wide[-1]) / 2
    out, run = "", -wide[0] / 2
    for ch, w in zip(body, wide):
        a = a0 + (a1 - a0) * (run + w / 2) / span if span else a0
        run += w
        x, y = cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))
        turn = a - 90 if inside else a + 90
        out += (f'<g transform="translate({x:.2f} {y:.2f}) rotate({turn:.1f}) scale({sx} 1)">' +
                text(0, 0, ch, size, fill, weight, family) + "</g>")
    return out


def rough(pts, amp=2.0, step=3.0, seed=0.0, close=True):
    """A torn, dry-brush edge through the points."""
    d, n = "", 0
    ring = pts + ([pts[0]] if close else [])
    for (x0, y0), (x1, y1) in zip(ring, ring[1:]):
        m = max(1, int(math.hypot(x1 - x0, y1 - y0) / step))
        for i in range(m):
            t = i / m
            j = amp * (math.sin(n * 2.39 + seed) + .7 * math.sin(n * 5.1 + seed * 2))
            q = amp * (math.cos(n * 3.1 + seed) + .7 * math.sin(n * 4.3 + seed))
            d += f"{'L' if d else 'M'}{x0 + (x1 - x0) * t + q * .7:.1f} {y0 + (y1 - y0) * t + j:.1f} "
            n += 1
    return d + ("Z" if close else "")


def blade(x0, y0, cx, cy, x1, y1, w, fill, opacity=None):
    """A tapered stroke (stripe, leaf, hair lock) from one point to the other, `w` wide at its middle."""
    n = math.hypot(x1 - x0, y1 - y0) or 1
    nx, ny = -(y1 - y0) / n * w, (x1 - x0) / n * w
    return path(f"M{x0:.1f} {y0:.1f} Q{cx + nx:.1f} {cy + ny:.1f} {x1:.1f} {y1:.1f} "
                f"Q{cx - nx:.1f} {cy - ny:.1f} {x0:.1f} {y0:.1f} Z", fill, opacity)


def slab_t(x, y, w, h, s, fill, stroke=None, sw=None, foot=.7):
    """A plain block-serif T: outer box x, y, w, h with strokes s thick."""
    c, d, f = x + w / 2, s * .95, s * foot
    return path(f"M{x} {y}H{x + w}V{y + h * .34}H{x + w - d}V{y + s}H{c + s * .6}V{y + h - s}H{c + s * .6 + f}V{y + h}H{c - s * .6 - f}"
                f"V{y + h - s}H{c - s * .6}V{y + s}H{x + d}V{y + h * .34}H{x}Z", fill, stroke=stroke, sw=sw)


def leaf(x0, y0, x1, y1, w, fill, edge, veins=4):
    """A pointed oval leaf with a midrib and side veins."""
    dx, dy = x1 - x0, y1 - y0
    n = math.hypot(dx, dy) or 1
    ux, uy = dx / n, dy / n

    def at(t, off):
        return f"{x0 + dx * t - uy * off:.1f} {y0 + dy * t + ux * off:.1f}"

    rib = f"M{at(0, 0)} Q{at(.5, w * .12)} {at(1, 0)}"
    for i in range(veins):
        t = .2 + .56 * i / max(1, veins - 1)
        rib += f" M{at(t, w * .08)} L{at(t + .14, w * .4)} M{at(t, w * .08)} L{at(t + .14, -w * .32)}"
    return (path(f"M{at(0, 0)} C{at(.2, w * .72)} {at(.68, w * .68)} {at(1, 0)} C{at(.7, -w * .56)} {at(.22, -w * .6)} {at(0, 0)} Z", fill,
                 stroke=edge, sw=.8, join="round") + curve(rib, edge, .5))


def _coach():
    """An anonymous coach with crossed arms: short fair hair, orange collar, dark jacket."""
    skin, shade, navy = "#e9b08c", "#cf8a63", "#14141f"
    return (
        # hair behind the head
        path("M240 80 C234 80 231 73 231.5 66 C231 60 234 55 238 50 C242 45 250 43.5 257 46 C264 49 267 56 266.5 61 "
             "C266 67 262 73 260 78 Z", "#6e4c2b") +
        # jacket
        path("M210 151 L209.5 139 C212 130 216 120 218.5 111 C220 104 220.5 99 224 95 C229 91 235 89.5 241 86 L263 85 "
             "C270 88 277 88.5 280.5 95 C283 104 282 113 280.5 119 C279 126 277.5 131 277 137 L278 151 Z", navy) +
        # neck and collar
        path("M241 78 L240.5 92 L243 104 L252 95 L259.5 80 Z", shade) +
        path("M241 84.5 L231 97.6 L235 98 L232 103 L239.6 112 L242 100 C241 95 240.6 90 241 84.5 Z", "#f6a63a") +
        path("M260 79.5 L264 84.5 L260 98 L253.5 98 L255 102 L243 107 L239.6 114 L240.5 104 C248 99 255 91 260 79.5 Z",
             "#ef7a1c") +
        curve("M253.5 98 L260 98 M231 97.6 L235 98", "#b9500f", .5) +
        # face
        path("M240 62 C240 58 244 56 251 56 C258 56 261.5 59 261.5 65 C261.8 72 260 77 257 81 C254 84.6 250.5 85.4 247 83.6 "
             "C242.5 81 240 76 239.6 71 Z", skin) +
        path("M239.8 66 C237 65 236.4 69 237.6 71.6 C238.4 73.4 239.4 74 240.3 73.6 Z", shade) +
        circle(238.4, 75.4, .9, "#f0c040") +
        path("M247 83.6 C250.5 85.4 254 84.6 257 81 C255 82.6 250 83 247 83.6 Z", shade, .7) +
        # features
        curve("M243.4 64 C245 62.8 247.4 62.8 249 64 M254 64 C255.6 63 257.8 63 259.2 64.2", "#7a5230", .8) +
        path("M243.8 67.4 C245.2 65.8 247.8 65.8 249 67.4 C247.6 68.6 245.2 68.6 243.8 67.4 Z M254.2 67.5 "
             "C255.4 66 257.8 66 259 67.5 C257.6 68.7 255.6 68.7 254.2 67.5 Z", "#ffffff") +
        circle(246.7, 67.2, 1, "#33404e") + circle(256.8, 67.3, 1, "#33404e") +
        curve("M243.6 67 C245.2 65.5 247.8 65.5 249.2 67.2 M254 67.2 C255.4 65.7 257.8 65.7 259.2 67.2", "#4a2f1c", .6) +
        curve("M252.6 68 C253.4 70.4 254 71.6 253.4 72.6 C252.6 73.4 251.4 73.2 250.8 72.8", "#b9714c", .7) +
        path("M246 76 C249 77.4 253 77.4 256.4 75.8 C255.4 79.4 253 80.6 251 80.4 C248.6 80.2 246.8 78.8 246 76 Z",
             "#ffffff", stroke="#b4503f", sw=.7) +
        # fringe swept across the forehead
        path("M236 66 C232.6 58 237 50 243 46.6 C250 43 259 45 263 50 C266 54 268 58 267 62 C265 59 263 57.6 260.6 56.6 "
             "C261.6 60 261.8 62 261.4 64 C260.4 60 258.6 57.6 256 56.4 C251 60 245 60.4 242.6 62.4 C240.6 64 240.4 67 239.6 70 "
             "C238 69 236.6 68 236 66 Z", "#c69a5b") +
        curve("M240 58 C245 52 252 49 259 49.6 M239 63 C243 57.6 250 55 257 53.6 M244 49.6 C249 46.8 255 47 260 50 "
              "M262 54 C264 55.6 265 57 266 59", "#8d6431", .7) +
        curve("M242 55 C247 50.6 252 48 256 48.4", "#ecd09a", .8) +
        # crossed arms: sleeve folds, then the two hands
        curve("M222 104 C221 112 220 118 219 122 M277 100 C278 110 276 120 272 127 C268 131 262 133 256 134 "
              "M229 131 C234 132 238 131 241 128 M212 138 C222 134 232 133 240 137 M250 112 C250 118 249 122 247 124",
              "#474757", .9) +
        path("M229.6 131.6 L224 122.6 C222 120.4 219.4 119 217.6 119.6 C216.8 121 219.4 122.6 221 125.2 C218.6 124 215 123.6 "
             "214.4 124.8 C214 126 215.4 126.4 217 126.8 C215 126.8 213.4 127.2 213.6 128.4 C213.8 129.4 216 129.6 217.6 130 "
             "C216.6 130.4 216.4 131.4 217.6 131.8 C221 132.8 226 132.8 229.6 131.6 Z", skin) +
        curve("M217 126.8 L223 128 M217.6 130 L223 130.2 M221 125.2 L224.6 126.4", shade, .6) +
        path("M240 129.6 C243 126.6 248 125.8 252 126 C254.4 125.4 257 125.2 257.4 126 C257.6 128 257.2 130 256 131.4 "
             "C254.4 133.4 251 135 247.4 135.4 C244.6 136 242.4 137 240.6 138.4 Z", skin) +
        curve("M252 126 C253 128.6 252.6 131.6 251.6 134", shade, .6))


@tn("Pat Summitt Foundation")
def pat_summitt(k):
    k.face = "#f7f9fa"
    pid = k.id("pebble")
    k.defs.append(f'<pattern id="{pid}" width="4" height="4" patternUnits="userSpaceOnUse">'
                  '<rect width="4" height="4" fill="#ec8228"/><circle cx="1" cy="1" r=".8" fill="#f59b45"/>'
                  '<circle cx="3" cy="3" r=".8" fill="#f59b45"/></pattern>')
    k.add(rect(0, 0, 300, 38.4, f"url(#{pid})"), rect(0, 39.4, 300, 1.5, "#4b2f92"),
          rect(0, 108.4, 300, 1.5, "#4b2f92"), rect(0, 111, 300, 39, f"url(#{pid})"),
          boxes("#5a3210", br=False), path("M277 137 L281 133 L281 120 L278 117", "none", stroke="#5a3210", sw=.6),
          _coach())
    k.add(lab(149.5, 31, "TENNESSEE", 24, "#ffffff", 152, GEO, "800"))
    dies(k, "0000", 47.6)
    stack(k, "BF", 194.4, 42.6)
    k.over(lab(104.5, 123.6, "THE", 7, "#3c2a8c", 14, SANS, "600"),
           lab(149, 132, "Pat Summitt", 19, "#3c2a8c", 78, SCRIPT, "700"),
           lab(159, 139.4, "FOUNDATION", 6.6, "#3c2a8c", 53, SANS, "600"))


@tn("Phi Beta Sigma")
def phi_beta_sigma(k):
    blue = "#3a3f96"
    k.face = "#eef0f6"
    rays = ""
    for i in range(15):
        a = math.radians(-172 + i * 164 / 14)
        rays += line(39 + 10.5 * math.cos(a), 54.5 + 9 * math.sin(a), 39 + 18 * math.cos(a), 54.5 + 16.4 * math.sin(a),
                     blue, .8)
    leaf = "M29 91 C24 90 19 88 17 82.6 C17 87 19 90 23 91 C19 90.6 16 91 13 91.6 C17 93.6 21 95 26 94.6 " \
           "C21 95 16 98 12.6 100 C18 101 24 99.6 28.6 97 Z"
    k.add(rays,
          # shield
          path("M20 58.5 L23.4 54.6 C27 58 30 54 34 55.6 C36.4 56.8 38 56 39 54 C40 56 41.6 56.8 44 55.6 C48 54 51 58 54.6 54.6 "
               "L58.4 58.5 L56.4 61.4 L56.4 82 C56.4 87 53 88.6 48 88.6 C43 88.6 40.4 89.6 39 92 C37.6 89.6 35 88.6 30 88.6 "
               "C25 88.6 21.6 87 21.6 82 L21.6 61.4 Z", "#ffffff", stroke=blue, sw=1.1),
          path("M20.4 58.6 L23.4 55.2 C25 56.4 26.4 56.8 28.4 56 L56 80.6 C56.4 85 54 88 49.6 88 L21.8 63 Z", blue),
          curve("M29.4 57.6 L55.6 81 M22.4 64.8 L48 88", "#ffffff", .5),
          lab(38.6, 74.6, "ΦΒΣ", 9.4, "#ffffff", 19, SERIF, rotate=41.5),
          star(47.6, 65.6, 4.2, blue), star(30.6, 79, 4.2, blue),
          # laurel sprays and the scroll
          path(leaf, "#ffffff", stroke=blue, sw=.8), g(path(leaf, "#ffffff", stroke=blue, sw=.8), 78, 0, -1, 1),
          path("M27.6 92 C27 101 31 107 39 107 C47 107 51 101 50.4 92 C46 94.6 32 94.6 27.6 92 Z", "#ffffff", stroke=blue,
               sw=.9),
          curve("M28.6 98.6 C34 100.6 44 100.6 49.4 98.6", blue, .6), lab(39, 98.2, "1914", 4.6, blue, 11, SERIF),
          boxes(x0=23.6, x1=254, y0=9, y1=112.6))
    k.add(lab(154, 28, "TENNESSEE", 27.6, blue, 156, OLDSERIF, "400"))
    dies(k, "PB000", 92, 36.2, h=64)
    k.add(rect(91.6, 107.6, 125, 26.2, blue))
    k.tag("PHI BETA SIGMA", 0, 0)
    k.top.pop()
    k.over(lab(154, 128.6, "PHI BETA SIGMA", 22, "#ffffff", 112, OLDSERIF, "400"))


def _conifer(x, base, h, fill, seed=0):
    """A ragged northern pine: bare trunk, uneven boughs."""
    left, right = [], []
    n = 9
    for i in range(n):
        t = i / (n - 1)
        y = base - h + h * .06 + t * h * .84
        half = h * (.05 + .2 * t) * (1 + .28 * math.sin(i * 2.7 + seed))
        left += [(x - half, y + h * .045), (x - half * .42, y + h * .035)]
        half = h * (.05 + .2 * t) * (1 + .28 * math.sin(i * 3.9 + seed + 2))
        right += [(x + half, y + h * .045), (x + half * .42, y + h * .035)]
    return poly([(x, base - h)] + right + [(x + .7, base), (x - .7, base)] + left[::-1], fill)


@tn("Promote Peace")
def promote_peace(k):
    k.face = k.lin([(0, "#5d6f80"), (.16, "#8a6a66"), (.3, "#d9653a"), (.44, "#f59a35"), (.51, "#fcc048"),
                    (.52, "#e8923c"), (.62, "#c9632f"), (.78, "#6b3a30"), (1, "#2e2526")])
    glow = k.rad([(0, "#fff6b8"), (.25, "#ffdf62", .95), (.6, "#ffb038", .6), (1, "#ff8a2a", 0)], .5, .5, .5)
    k.add(ellipse(108, 72, 104, 40, glow),
          # cloud banks
          path("M0 0 L120 0 C118 8 100 6 96 13 C84 12 78 20 66 19 C50 24 30 20 0 34 Z", "#4c3a40", .92),
          path("M0 34 C24 22 44 28 62 22 C78 20 84 26 100 23 C92 30 70 30 54 34 C36 38 20 36 0 44 Z", "#b0492e", .85),
          path("M300 0 L222 0 C212 4 214 10 200 12 C190 18 176 18 170 24 C186 22 206 26 222 22 C246 22 262 14 300 16 Z",
               "#4b4048", .92),
          path("M300 26 C284 24 272 30 258 32 C240 34 230 40 206 38 C186 38 168 34 150 38 C134 42 118 38 104 40 C122 48 150 44 172 "
               "48 C200 52 226 46 250 48 C270 48 286 44 300 46 Z", "#6a3f42", .9),
          path("M258 31 C268 24 280 27 290 24 C284 31 272 31 258 34 Z", "#f7a045", .8),
          path("M300 54 C270 50 250 58 226 58 C214 60 204 58 192 61 C214 66 240 62 262 62 C278 62 290 64 300 62 Z", "#a34a35",
               .85),
          path("M72 56 C86 52 98 56 112 57 C100 60 84 60 72 58 Z M176 52 C160 50 146 54 134 53 C146 58 164 58 176 55 Z",
               "#c95a2e", .8),
          path("M120 66 C140 62 168 64 190 66 C168 69 140 69 120 67 Z", "#f7b04a", .7),
          # sun and far shore
          circle(106, 73.6, 5, "#fffbe0"), path("M82 76 C100 73 140 73 181 74.4 L181 78 L82 78 Z", "#5d2417"),
          path("M189 78 L190 74 C196 73 197 71 203 71.4 " +
               "".join(f"L{203 + i * 3.2:.1f} {70.4 - (i % 3) * .9 - 1.2 * math.sin(i * 1.3):.1f} " for i in range(32)) +
               "L300 78 Z", "#241a1c"),
          rect(0, 78, 300, .8, "#3a1f1a", opacity=.6),
          # the sun's track and ripples
          path("M103.6 78 L108.4 78 L107.8 90 L104.4 90 Z", "#fff3b0"),
          "".join(rect(106 - (18 + i * 5) / 2 + 4 * math.sin(i * 2), 81 + i * 3.4, 18 + i * 5, 1.1, "#ffd268", rx=.5,
                       opacity=round(.85 - i * .06, 2)) for i in range(11)),
          "".join(path(f"M{(i * 47) % 260 - 10} {82 + i * 1.9:.1f} q{16 + i % 7 * 3} -1.6 {34 + i % 5 * 9} 0 "
                       f"q-{17 + i % 5 * 4} 1.6 -{34 + i % 5 * 9} 0 Z", "#3a2226" if i % 3 else "#f0a050",
                       round(.3 + (i % 4) * .08, 2)) for i in range(32)),
          # wooded point on the left, its reflection and the rocks
          path("M0 82 L0 104 C16 100 30 104 44 95 C58 96 66 88 90 81 Z", "#2a1a1a", .75),
          path("M0 84 L0 64 C20 66 50 70 70 75 L92 79.6 C70 82 30 82 0 84 Z", "#20161a"),
          "".join(_conifer(x, b, h, "#1d1518", i) for i, (x, b, h) in enumerate(
              [(5, 80, 40), (13, 80, 36), (19, 80, 42), (26, 80, 41), (34, 80, 26), (42, 80, 37), (50, 80, 24),
               (56, 80, 30), (63, 79, 20), (72, 79, 21), (83, 79, 19)])),
          path("M0 150 L0 122 C14 118 30 124 46 124 C62 122 74 130 92 131 C112 131 130 137 150 139 L170 150 Z", "#241b1c", .85),
          curve("M4 128 C24 124 40 132 62 130 M20 138 C44 132 70 140 100 139 M60 146 C90 142 110 146 140 145", "#7a4030", .8, .7),
          boxes("#ffffff"))
    k.add(lab(151, 28.6, TN_NAME, 25.5, "#ffffff", 148, COURIER, "700", style="italic", stroke="#ffffff", sw=.8))
    dies(k, "0000", 82.6, 43, "#ffffff", h=62)
    k.over(lab(150.5, 130.6, "PROMOTING PEACE", 15.6, "#ffffff", 161, COURIER, "700", style="italic", stroke="#ffffff",
               sw=.6))


@tn("Protecting Rivers and Clean Waters")
def protecting_rivers(k):
    k.face = k.lin([(0, "#8fc0df"), (.55, "#a9d3ea"), (1, "#8cc3e2")])
    b = "#0a0a12"
    k.add(circle(47, 63, 24, "#dcebf3", .8),
          path("M190 58 C230 54 262 66 300 62 L300 74 C262 78 226 66 190 66 Z M180 78 C230 72 260 86 300 82 L300 90 C256 96 220 "
               "82 180 84 Z", "#74b2dc", .7),
          # heron gliding over the river
          path("M147 83 C158 86 172 94 181 101 C186 99 192 94 196 90 C202 85 208 82 213 81 C206 86 200 94 194 100 C191 104 190 107 "
               "185 109 C180 109 172 108 163 110 C170 106 176 104 178 102 C168 97 156 89 147 83 Z", "#4d92cf"),
          # river bank
          path("M0 118 L30 118 L30 136 L0 136 Z", "#8cc63a"),
          path("M150 132 C176 114 212 102 250 103 C270 103 288 100 300 97 L300 150 L150 150 Z", "#8cc63a"),
          path("M176 134 C206 118 246 112 300 118 L300 150 L176 150 Z", "#6fb12f"),
          "".join(path(f"M{x} 142 C{x - 3} 130 {x - 10} {y + 14} {x - 22} {y} C{x - 6} {y + 8} {x + 5} 128 {x + 7} 142 Z",
                       "#2c6b2a") for x, y in ((232, 118), (248, 112), (264, 108), (281, 104), (296, 100))),
          path("M0 134 C40 128 90 130 120 128 C160 130 200 138 300 130 L300 150 L0 150 Z", "#2f6d76"),
          # overhanging leaves
          scallops(0, 300, 40, 9, "#2d5c2b", 1.2, 5), scallops(142, 300, 38, 10, "#22491f", 4.4, 7),
          "".join(path(f"M{x} {y} q2 -2.4 4 -1.6 q-1 1.4 .4 2.6 q-2.6 1 -4.4 -1 Z", "#8fc0df") for x, y in
                  ((18, 9), (48, 16), (56, 26), (66, 21), (70, 27), (160, 30), (178, 34), (240, 26), (222, 24), (286, 15), (150, 10))))
    # two paddlers and a child in a canoe, all one silhouette
    k.add(
        # paddles
        path("M37 73 L43.4 56 L45.4 57 L39 74 Z M24 101 L28.6 100 L24.6 109 L20 109 Z", b),
        path("M12 118 C8 124 3 131 2.4 135 C2.4 139 6 140 9 138 C13 134 15 126 16 119 Z", b),
        path("M97.6 62 C98.6 60 101.6 61 101.6 63 L118.6 98 C122 107 129 116 134 123 C137 128 137 133 133.6 134.4 C130 135.4 127.4 "
             "132 126 128 C123 118 119 108 115.6 99 L98.6 66 Z", b),
        # the standing stern paddler, both hands on the shaft
        path("M38.4 57 C37.6 55 37.8 52.6 39.4 52 L44.6 51.4 C46.4 52.4 46.2 55 46 57.6 C49.6 58.6 51.4 62 53 66.4 "
             "C55 69.6 57 72.6 56.6 76 C56 80 53.4 82.6 52 86 C50.4 92 49.4 96.6 48.6 101.6 L48.2 113 L14 113 "
             "C15.4 108 22 109 26 108.6 L28.4 101.6 C24.6 100.6 20.6 98 20.4 93.6 C20.6 89 23.4 85.6 24.6 81.6 "
             "C25.6 77.6 28 75.6 32 75 C35 74.6 36.6 74.6 38.4 74 L39.2 67 C38.6 63 38.6 60 38.4 57 Z", b),
        path("M46.2 73.8 C47.4 72.2 49.6 71.8 50.2 72.6 C49.6 74.2 47.6 74.6 46.2 73.8 Z", "#dcebf3"),
        path("M25.6 95 C25.6 93 26.4 92.4 27 93 C27 95 26.6 95.8 26 95.8 Z", "#a9d3ea"),
        # child in a sun hat
        path("M56 98 C55.6 96.8 57 96 58.8 95.6 C60 92.6 63 91.4 65.4 91.4 C69 91.6 71 94 71 97.4 L71.8 100 L75 100.4 "
             "C76.6 101.4 75.6 103.4 74.4 104 L75.6 108.6 L78 108 L78 116 L56 116 L57.4 111 L48 105.6 C46.6 104.4 47.8 103 49.4 103.6 "
             "L58.4 109 L58.2 104.6 C58.6 103.6 59.4 103 59.4 102 L59 100 C57.6 99.6 56.4 99 56 98 Z", b),
        # bow paddler
        path("M78 114 C79 102 78.4 88 78.6 79 C79 74 83 72 85.6 70.4 C85.4 64 87.6 59.8 93 59 C97 59 99.4 61 100 64 "
             "C100.6 68 99.6 70 98.6 73 C98.4 75.6 99 76.4 101 78 C104.4 82 106.6 86.6 110 90.6 C113 90.4 115.6 91 116 93.4 "
             "C116.2 95.6 114 96.6 111.6 96.4 C106 95 102 91.4 99.4 89 C99 94 98 98 97.4 103 L97 114 Z", b),
        # hull: high ends, rounded bow
        path("M14 107 C22 111 46 113 56 111.6 L78 108 C92 105 104 100.6 114.6 95.4 C115.4 106 115.4 116 113.6 123 "
             "C111.6 129.4 104 133 94 136 C74 141 40 142.6 22 140 C16 138.6 14.6 132 14.4 126 Z", b))
    k.add(boxes("#e8f0ea", bl=False, tr=False, x0=14.6, x1=247.6, y1=118), year("16", "#e6ece8", 247.6, 12, 31, 22),
          lab(152, 38, "TENNESSEE", 33, "#1a3a1c", 160, HUMANIST, "400"),
          lab(151, 37, "TENNESSEE", 33, "#f1f4f2", 160, HUMANIST, "400"))
    dies(k, "0000", 154.4, 53.4, h=62.6)
    stack(k, "RW", 130.4, 55, h=26.6)
    k.over(lab(148, 139.6, "Protecting Rivers and Clean Water", 9.8, "#ffffff", 150, CENTURY, "400"))


@tn("Radnor Lake Preservation")
def radnor_lake(k):
    k.face = k.lin([(0, "#5aaee6"), (.5, "#74bdea"), (1, "#5aaee6")])
    mist = k.lin([(0, "#7e9a94"), (.45, "#8a9a9c"), (.8, "#a9b6c4"), (1, "#74b9e8")])
    slope = k.lin([(0, "#2f6a5c"), (.6, "#4a776e"), (1, "#8a9a9c", 0)])

    def treeline(pts, floor, fill):
        d = f"M{pts[0][0]} {floor} L{pts[0][0]} {pts[0][1]}"
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            n = max(1, int((x1 - x0) / 3))
            for i in range(n):
                x, y = x0 + (x1 - x0) * (i + 1) / n, y0 + (y1 - y0) * (i + 1) / n
                d += f" Q{x - (x1 - x0) / n * .5:.1f} {y - 2.2 - (i % 3) * .5:.1f} {x:.1f} {y:.1f}"
        return path(d + f" L{pts[-1][0]} {floor} Z", fill)

    k.add(  # cream cloud bank and the small clouds
        path("M0 50 C14 46 22 50 34 44 C48 42 56 34 74 33 C90 30 120 38 150 36 C176 36 196 34 212 26 C226 24 226 14 236 8 "
             "C250 4 280 4 294 8 C288 14 286 24 276 24 C262 24 256 30 246 26 C244 34 236 38 226 36 C214 34 208 44 200 46 C190 54 176 "
             "52 166 52 C150 54 132 48 112 52 C98 54 82 58 80 66 C76 76 84 82 98 82 C92 96 60 100 0 100 Z", "#ece6d3"),
        path("M84 82 C110 76 134 78 158 74 C172 70 180 78 196 74 C212 68 226 70 236 74 C230 82 222 88 212 92 L84 98 Z", "#ead9ac"),
        circle(247.6, 67, 8, k.lin([(0, "#c9173f"), (1, "#f2a0b2")])),
        treeline([(0, 101), (60, 101), (90, 97), (106, 89), (150, 85), (196, 88), (216, 88)], 136, "#7d918f"),
        treeline([(214, 90), (232, 82), (252, 70), (270, 58), (286, 44), (300, 38)], 136, slope),
        rect(0, 98, 300, 38, mist, opacity=.62), rect(0, 128, 300, 22, "#5fb1e8", opacity=.75),
        curve("M0 130 C60 128 100 133 170 130 C220 128 260 132 300 130", "#cfe4f2", .8, .8),
        boxes("#c3d6e4", y0=9, y1=116.6, x0=18, x1=252.6))
    k.add(lab(152, 32.6, "Tennessee", 31, "#5b8f8a", 152, BRUSH, "400", stroke="#5b8f8a", sw=1.2),
          lab(152.8, 33.4, "Tennessee", 31, "#101418", 152, BRUSH, "400"),
          lab(149, 41, "Preserving Natural Areas", 7.4, INK, 90, HUMANIST, "700"))
    dies(k, "0000", 81, 48.6, h=63)
    stack(k, "RL", 43.6, 50)
    k.over(lab(149.6, 133.6, "Radnor Lake", 20.4, "#101418", 112, BRUSH, "400"))


def _singer():
    """An anonymous 1950s singer mid-song with a dreadnought guitar: pale jacket, dark shirt."""
    ln, skin, sh, pale = "#4a2c1c", "#e2a06e", "#b06a40", "#fbf6ee"
    return (
        # trousers, then the jacket's right side
        path("M49 151 C51 144 55 134 60 126 L70 119 C71 128 75 138 80 151 Z", "#8c4c2c") +
        path("M60 126 L70 119 L73 131 C68 128 62 128 58 131 Z", "#1a1214") +
        path("M69 78 C74 76 78 80 80 84 L79.6 116 C82 126 80.6 138 82.4 151 L79 151 C74 138 71 128 70 118 Z", pale, stroke=ln, sw=.6) +
        # strumming arm and shoulder
        path("M54 73 C47 76 41 77 35 77 C29 84 21 93 14 99 C10 106 14 113 24 115 L46 108 L56 84 Z", pale, stroke=ln, sw=.6) +
        # dark shirt and collar
        path("M54 73 L56 84 L70 90 L74 85 C73 78 70 72 67 70 Z", "#16161c") +
        path("M57 76 L66 86 L68 73 Z", sh) +
        path("M54 73 L58.5 86 L52 82 Z M69 77 L75 80 L73 87 Z", pale, stroke=ln, sw=.5) +
        # guitar body, waist, soundhole, bridge
        path("M21 110 C30 108 41 103 45.6 93 C49 84 58 80 63.4 84.4 C67 88 66 94 71 95.6 L75.4 98 C79 108 76 117 68.4 121 "
             "C59 124.6 54 131 48 138 C42 144.4 32 144.6 26 140.4 C18.4 133 17.6 118 21 110 Z", "#f4e8d4", stroke="#2a1a14", sw=1.1) +
        curve("M66 96 C70 106 66 114 58 117 C48 120 44 128 37 135 C33 138.6 29 140 26 140.4", "#8c5a34", .8) +
        path("M47 96 C52 92 58 95 57.6 102 C57 110 50 113 44 119 C43 112 42 104 47 96 Z", "#a97c54") +
        ellipse(51.4, 103.4, 5, 6.6, "#1b1310", rotate=12) + ellipse(51.4, 103.4, 6.4, 8, "none", rotate=12) +
        g(rect(-2.1, -9, 4.2, 18, "#1b1310", rx=1.6) + rect(-.7, -6, 1.4, 12, "#e8d8bc"), 39.4, 112, rotate=-13) +
        # neck and headstock with pegs
        path("M50.4 99.6 L86.6 77.4 L90 85 L55 107 Z", "#17120f") +
        "".join(line(60 + i * 5, 95 - i * 3.06, 62.4 + i * 5, 100.4 - i * 3.06, "#8c7a5c", .5) for i in range(6)) +
        path("M92 74.6 L118.6 61.4 L122.4 69.4 L95.4 81.6 Z", "#5a2c1c") +
        "".join(line(100 + i * 6, 70 - i * 2.8, 98.8 + i * 6, 67.4 - i * 2.8, "#d8c8a8", 1.3) +
                line(104 + i * 6, 77 - i * 2.8, 105.4 + i * 6, 79.8 - i * 2.8, "#8a6a4a", 1.3) for i in range(3)) +
        curve("M40 112 L86 81.6 L118 66", "#e8dcc4", .4) +
        # fretting arm and hand
        path("M79 88 C80 98 83 108 88 111 C93 111 97.6 102 97.4 96 L96.6 84 L89 86 C88 94 88 96 86 99 Z", pale, stroke=ln, sw=.6) +
        curve("M88 111 C86 105 86 102 86 99 M91 109 C95 104 96 99 96 93", ln, .5) +
        path("M87.6 86 C86 81 85.6 77 88 73.6 C90 72 91 74 92 75 C93.6 73.4 95.6 74 96 76 C98 76 99.4 78 98.8 80 C99 83.6 97.8 86 96.6 "
             "88 L89 88.4 Z", skin, stroke=ln, sw=.5) +
        curve("M92 75 C93 77.6 93.4 80 93 82.4 M96 76 C96.6 79 96.4 81 95.8 83", ln, .5) +
        # strumming hand
        path("M31 95 C32 91 38 88 44.6 87 C47 87.6 46.6 90 45 91 C47.6 93 47.4 96 45.4 98 C43.6 101 38 102.6 33.4 101.6 C31 100 30.4 97.4 "
             "31 95 Z", skin, stroke=ln, sw=.5) +
        curve("M45 91 C41 91 38 93 36.6 95 M45.4 95 C42 95 40 96.4 38.6 98", ln, .5) +
        path("M16 104 C20 98 26 94 31.4 94 L33.6 102.6 C29 104 24 108 20 112 C14 112 13 108 16 104 Z", pale, stroke=ln, sw=.6) +
        # head, tipped back and singing
        path("M52 56 C52 52 58 49 64 51 C68 53 69.4 58 69 64 C68.6 70 66 76 61.6 79 C58.6 80.4 55.8 78.6 54.2 75 C52.4 70 51.6 63 52 56 Z",
             skin) +
        path("M62 79 C66 76 68.6 70 69 64 L70.4 72 L67 82 L62 86 Z", sh) +
        path("M68 60.6 C70.6 58.6 72.2 60.6 71.6 63.6 C71 66 69.6 67.4 68 67 Z", skin, stroke=sh, sw=.4) +
        path("M51 62 C49 57 49.6 53 51 51.6 C49.4 48 53 44.6 58 45.2 C64 43.6 70 47 72 52 C74.6 56 74.6 61 72.6 65 C71.4 60 69.6 59 68.6 60.6 "
             "C68 57 67 54.6 65 53 C60 54.6 55 53 52.6 55 C51.4 57 51.6 59.6 51 62 Z", "#181218") +
        curve("M53 49 C57 46.6 62 47 66 50 M55 51.4 C59 49.4 62 50 65 52", "#5a4a54", .6) +
        curve("M53.4 59.4 C54.8 58.4 56.4 58.4 57.6 59.2 M61 58.6 C62.6 57.4 65 57.4 66.4 58.6", "#181218", .9) +
        curve("M53.8 62 C55 62.8 56.4 62.8 57.6 62 M61.4 61.6 C62.8 62.4 64.6 62.4 66 61.4", "#181218", .7) +
        curve("M59 61.6 C58.6 64 57.8 65.2 58 66.2 C58.8 67 60 66.8 60.8 66.4", sh, .7) +
        path("M56.4 70 C57.6 68.8 61.6 68.6 63 69.8 C63.4 72.6 62.4 75.4 60 75.8 C57.6 75.8 56.4 73 56.4 70 Z", "#5a1a18") +
        path("M57 70 C58.4 69.2 61.4 69.2 62.6 70 L62.4 71 L57.2 71 Z", "#ffffff"))


@tn("Regional One Health (Elvis Presley Trauma Center)")
def elvis_trauma(k):
    navy = "#17173c"
    k.face = "#eef0f6"
    k.add(lab(27.4, 72, "Elvis", 24, INK, 38, SCRIPT, "700", rotate=-16),
          lab(98, 60, "Presley", 23, INK, 47, SCRIPT, "700", rotate=-14),
          _singer(), boxes(bl=False, y0=9, y1=118.6))
    k.add(lab(153.6, 32, "TENNESSEE", 32, navy, 152, CONDENSED, "700", ls=3))
    dies(k, "0000", 156.6, 41, h=64)
    stack(k, "EP", 126.6, 42)
    k.over(lab(154, 133.6, "Elvis Presley Memorial Trauma Center", 10.6, navy, 144, CONDENSED, "700"),
           rect(109, 137, 7.4, 6.4, navy, rx=1.4), rect(112, 138.2, 1.4, 4, "#ffffff"), rect(110.7, 139.5, 4, 1.4, "#ffffff"),
           lab(158.6, 142.6, "Regional Medical Center at Memphis", 5.4, navy, 81, SANS, "700"))


def _honeybee():
    """A foraging honey bee, side on and facing right, in a box about 38 x 28."""
    dk, br = "#2a1712", "#5a2f20"
    legs = "".join(curve(d, dk, 1.1) for d in (
        "M21 17 L15.6 20.6 L13.6 24 L10.6 25.6", "M22.6 18 L19.4 22.6 L18.6 26 L15.4 27.6", "M25.6 18 L25.8 23 L27.6 27",
        "M29 17.6 L31 21.6 L33.6 24.6", "M30.6 16.6 L35 19.4 L37 22.4"))
    return (legs +
            # abdomen with amber bands
            path("M19 9 C12 6.6 3.6 9.6 .6 16.4 C.2 17.4 1 17.8 2.4 17.6 C9 18.4 15.6 17.6 21 14.6 Z", dk) +
            path("M4.2 11.6 C6 13 6.8 15.4 6.6 17.8 L3 17.6 C2.4 15.6 2.6 13.6 4.2 11.6 Z M8.6 9.2 C10.8 11 11.6 14.6 11.2 17.8 "
                 "L8.6 17.9 C9 14.8 8.2 12 6.6 10.4 Z M13.6 8 C15.8 10.4 16.6 13.6 16 17 L13.6 17.5 C14 14 13.4 10.8 11.6 8.4 Z",
                 "#dd8a3a") +
            # furry thorax and head
            path("M18 9.6 C19.6 6.6 25 6.4 28 9 C30.4 11 30.6 15 28.6 17 C25.6 19.4 20.6 18.6 18.6 16 C17.2 14 17 11.6 18 9.6 Z", br) +
            "".join(line(18.6 + i * 1.2, 9 - 1.6 * math.sin(i * .36), 18.2 + i * 1.24, 7.6 - 1.8 * math.sin(i * .36), "#8a5a3a", .5)
                    for i in range(9)) +
            curve("M20 12 C23 10.4 26 11 28 13", "#8a5a3a", .8) +
            path("M29 10.6 C31.4 8.6 35 9.6 35.6 13 C36 16.4 33.4 19.4 31.4 18.4 C29.4 17.4 28.4 13 29 10.6 Z", dk) +
            ellipse(32.6, 12.4, 1.2, 2, "#6a4436", rotate=20) +
            curve("M34 10 C36 9.4 37 11 37.4 14 M33.4 9.6 C35 7.6 37.4 8 38.4 10.6", dk, .7) +
            # wings, swept back
            path("M24 9 C20 3 12 -2.4 7.4 -1.4 C4.8 -.4 7 3.4 11 5.6 C15.4 8 20 9.6 24 9 Z", "#efe0d8", .82, "#a07a70", .5) +
            path("M25 8.6 C22.6 2 17 -5 12.4 -5 C9.8 -4 12 1.4 16 4.6 C19 7 22 8.6 25 8.6 Z", "#f8efea", .85, "#a07a70", .5) +
            curve("M24 8 C19.6 4.6 15 1.4 10.6 .4 M25 8 C21.6 4 18 -.6 14 -3 M19 4 L16.4 5.6 M16 1.6 L13.6 3.6", "#a07a70", .35))


def _iris(k):
    """Two bearded irises, buds and sword leaves climbing the left edge."""
    v = k.lin([(0, "#8e4fc4"), (.6, "#6a2fa2"), (1, "#54228a")])
    pk = k.lin([(0, "#a94ab8"), (1, "#c2589c")])
    lf = k.lin([(0, "#8fa45c"), (1, "#5f8a50")])
    dk = "#431a70"
    return (
        # leaves
        path("M70 38 C64 62 57 90 55 118 L58 150 L46 150 C48 118 58 74 70 38 Z", lf) +
        path("M36 96 C46 112 54 132 58 150 L44 150 C42 130 40 112 36 96 Z M78 111 C68 108 62 114 59 124 L57 150 L50 150 C52 128 "
             "60 104 78 111 Z", "#7c9a5c") +
        path("M14 108 C24 100 34 108 40 122 L48 150 L38 150 C34 132 26 112 14 108 Z M14 117 C24 114 30 124 34 150 L22 150 C22 134 20 "
             "122 14 117 Z", "#94ac6c") +
        curve("M69 42 C62 66 54 96 52 146 M40 104 C48 120 52 136 53 148 M20 107 C30 112 38 128 43 148", "#4c7040", .6) +
        curve("M48 64 C53 78 54 92 56 114 M33 92 C36 110 38 126 44 148", "#7d8a46", 2.4) +
        # pink lower bloom at the far left
        path("M4 66 C10 64 10 76 9 88 C16 92 26 90 28 98 C24 112 12 120 4 118 Z", pk) +
        path("M36 74 C44 78 46 90 46 98 C56 98 62 104 60 114 C52 112 46 104 40 96 Z", pk) +
        curve("M5 92 C10 98 14 104 13 112 M42 82 C44 90 46 96 52 104", "#8a2f86", .6) +
        # back bloom
        path("M13 36 C11 46 14 56 22 60 C16 60 8 66 8 74 C8 80 12 82 15 82 C18 90 26 92 32 86 C38 78 36 66 30 60 C34 52 33 42 26 36 "
             "C22 32 20 38 22 44 C20 38 17 30 13 29 Z", v) +
        curve("M15 82 C14 72 18 62 26 58 M22 44 C24 50 26 54 28 60 M13 40 C15 48 18 54 22 60 M24 66 C28 72 30 78 28 88", dk, .7) +
        curve("M19 80 C19 72 22 66 27 63", "#c79be6", .7) +
        # front bloom: standards, falls, beard
        path("M33 56 C26 46 22 38 25 33 C30 32 34 36 36 42 C36 34 44 28 50 30 C54 36 56 44 55 54 C58 60 54 68 50 68 C46 72 42 62 38 60 "
             "C36 62 34 60 33 56 Z", v) +
        path("M48 66 C47 56 54 52 60 54 C70 56 75 64 74 72 C73 76 70 76 67 73 C62 70 60 60 54 58 C52 60 51 64 48 66 Z", v) +
        path("M48 66 C44 58 36 56 32 62 C28 68 27 76 30 78 C36 74 34 64 39 61 C43 60 45 64 48 66 Z", v) +
        curve("M36 42 C36 50 38 56 43 60 M50 31 C47 40 46 50 47 62 M44 33 C41 42 42 52 45 61 M55 54 C53 58 51 62 49 66 "
              "M60 55 C66 58 70 66 70 73 M32 64 C30 68 29 72 30 77", dk, .7) +
        curve("M41 36 C39 44 39 50 41 56 M58 56 C63 58 67 64 68 70", "#c79be6", .8) +
        path("M48 66 C49 61 52 58 55 57.4 C53 60 52 63 51 68 Z M47.6 66 C46 62 43 60 40.6 60.4 C43 62 45 65 46.6 69 Z", "#f2c14a") +
        path("M46 66 C47 74 50 80 53 84 L56 84 C54 78 52 72 52 66 Z", "#7a5a3a"))


@tn("Save the Bees")
def save_the_bees(k):
    k.face = k.rad([(0, "#fbe6c4"), (.5, "#fac987"), (1, "#f5b45c")], .5, .75, .75)
    comb = k.lin([(0, "#f6d25a"), (.3, "#f2935c"), (.65, "#f2935c"), (1, "#f6d25a")], x2=1, y2=0)
    r, d = 20.6, ""
    for row in range(-1, 6):
        for c in range(-1, 10):
            x = 126.5 + (c - 4) * r * 1.732 + (r * .866 if row % 2 else 0)
            y = 16 + row * r * 1.5
            d += (f"M{x - r * .866:.1f} {y - r / 2:.1f} L{x:.1f} {y - r:.1f} L{x + r * .866:.1f} {y - r / 2:.1f} "
                  f"L{x + r * .866:.1f} {y + r / 2:.1f} ")
    k.add(path(d, "none", .8, comb, 1.5), _iris(k), g(_honeybee(), 58, 28, .5), g(_honeybee(), 11, 77, 1.0),
          g(_honeybee(), 214.6, 106.4, .58))
    wing = ("M241 66 C233 63 222 70 222.6 75 C223.4 79 232 78 238.6 74 C233 75.6 227 76 226.4 73.4 C226 69.6 234 66.4 241 67 Z")
    k.add(  # the round honey bee mark, with the flag's three stars on its back
        ellipse(235, 71, 6, 3.4, "#fff3dc", .85), ellipse(263, 71, 6, 3.4, "#fff3dc", .85),
        path(wing, INK), g(path(wing, INK), 498.6, 0, -1, 1),
        curve("M247.6 62 C247 58 244.4 56 241.6 55.6 M251 62 C251.6 58 254.2 56 257 55.6", INK, 1.1),
        path("M244.6 64.6 C243.6 62 246 60.6 249.3 60.6 C252.6 60.6 255 62 254 64.6 C251 63.4 247.6 63.4 244.6 64.6 Z", INK),
        circle(249.3, 73, 9, INK), star(246.4, 69.6, 3.2, "#f6d9a4", rot=-100), star(253, 73.2, 3.2, "#f6d9a4", rot=-65),
        star(247.6, 78, 3.2, "#f6d9a4", rot=-80),
        path("M241.4 81.6 C244 86.4 254.6 86.4 257.2 81.6 C256 90 242.6 90 241.4 81.6 Z M245.4 88 C247.6 89.4 251 89.4 253.2 88 "
             "C252 90.6 250.4 91.6 249.3 91.6 C248.2 91.6 246.6 90.6 245.4 88 Z", INK),
        arc_text(249.3, 74, 23.6, "HONEYBEE", -153, -27, 10.4, INK, SLABB, "700"),
        arc_text(249.3, 72, 31, "TENNESSEE", 155, 25, 10.4, INK, SLABB, "700", True),
        boxes("#5a4320", x0=9, x1=258.6, y0=2.6, y1=119, h=24, w=32))
    k.add(lab(148.6, 26, "TENNESSEE", 22.6, "#17100c", 156, SERIF, "700"))
    dies(k, "000", 111.7, 36.6, h=70, w=29.6, pitch=36, s=7.6)
    stack(k, "SH", 78.6, 43, w=20, h=26.4, gap=35, s=5.6)
    k.over(lab(149.6, 136, "SAVE THE HONEY BEE", 17.4, "#17100c", 169, OLDSERIF, "700"))


def _retriever():
    """A golden retriever's head and chest in profile, looking right."""
    mid, dark, deep, lt, cream = "#c07a42", "#8c4b27", "#4a2718", "#e6b27a", "#f6e2c0"
    return (
        # whole head, ruff and chest
        path("M0 151 L0 58 C5 52 8 42 14 37 C20 31 30 28 38 25.4 C46 21.4 60 21 68 25.6 C76 29.4 82 38 83.4 50 C88 56 95 62 99 69 "
             "C102.6 72.6 104 77 103 82 C103 86.6 101 89.4 100 92 C99.6 97 97 101.4 93 102 C90 102.6 88 104 85 106.6 C87 112 89 122 "
             "90.6 130 C92 138 93.6 145 95 151 Z", lt) +
        # pale crown and brow
        path("M14 37 C22 30 34 27 42 23.6 C52 20.6 62 21.4 68 25.6 C76 29.4 82 38 83.4 50 C78 46 74 44 70 43 C66 38 58 36 50 38 "
             "C42 40 36 44 34 50 C30 44 22 40 14 37 Z", cream) +
        # chest and neck in shadow
        path("M34 88 C44 92 56 96 64 103 C70 107 76 108.6 84 107 C82 116 80 132 80 151 L0 151 L0 112 C14 114 30 106 34 88 Z", dark) +
        path("M36 74 C40 84 48 88 52 92 C56 98 62 102 68 106 C60 112 44 112 34 106 C32 96 32 84 36 74 Z", deep) +
        path("M62 106 C68 108 71 108.6 74 108 C70 120 68 134 68 151 L58 151 C60 134 63 120 62 106 Z", deep, .8) +
        path("M78 108 L85 106.6 C87 112 89 122 90.6 130 C92 138 93.6 145 95 151 L78 151 C76 134 75 120 78 108 Z", "#f0cf98") +
        # cheek and jaw modelling
        path("M36 50 C42 44 50 41 54 43 C50 47 49 52 51 58 C58 64 66 62 70 64 C74 72 78 80 82 88 C78 96 70 98 62 96 C54 96 50 90 46 86 "
             "C38 80 34 64 36 50 Z", mid) +
        path("M44 62 C52 68 62 66 66 70 C62 76 54 78 48 76 C44 72 43 66 44 62 Z M50 82 C58 86 68 86 76 84 C74 90 66 94 58 92 C54 90 51 "
             "86 50 82 Z", dark, .75) +
        # nose bridge and lip
        path("M66 42 C74 46 82 56 88 63 C92 67 95 70 96 72 C90 72 85 74 84 79 C80 72 74 66 68 62 C70 56 70 48 66 42 Z", cream) +
        path("M66 80 C72 76 79 78 84 84 C84 90 86 93 90 94 C84 99 74 99 64 96 C62 90 62 84 66 80 Z", "#edbf85") +
        curve("M70 83 C75 83 80 86 84 90 M66 87 C72 87 78 89 83 93 M66 91.6 C72 92 77 93 82 95", cream, .7) +
        # mouth and lower jaw
        path("M61 97 C68 101 80 100.6 88 96.4 C92 94 95 92.4 98 92 C98 94 96 95 94 96 C97 98 97 101 93 102 C90 102.8 88 104 85 106.6 "
             "C78 108 66 106 61 97 Z", "#33190f") +
        path("M63 100.6 C70 104.6 78 105 85 102 C87 98 91 95.6 94 96 C97 98 96.6 101 93 102 C90 102.6 88 104 85 106.6 C78 109 67 107 63 100.6 "
             "Z", "#b9714a") +
        path("M86 101.6 C88 98 91 96 93.6 96.4 C95.4 98.4 94 100.6 91.6 101 Z", "#d99a86") +
        # nose leather
        path("M84 79 C83 74 89 71.4 95 72 C101 72.4 104 77 103 82 C102.6 87 100 89 97.6 91.4 C95 92 92 91 90 88 C87 86 84.6 83 84 79 Z",
             "#2a1a18") +
        path("M87 78 C89 74.4 94 73.4 98 74.4 C101.6 75.6 102.6 78.4 102 80 C99.6 77.6 96.6 77.4 94.6 79 C93.6 81.6 91.6 83.6 90 83.6 "
             "C88 82.4 86.6 80.4 87 78 Z", "#a5767a") +
        curve("M89 76.6 C92 75 95.6 74.8 98.4 75.6", "#e2bcbc", .9) +
        ellipse(94.6, 82.2, 2, 2.6, "#0f0808", rotate=20) + ellipse(101, 81.6, 1.1, 2, "#0f0808") +
        # near eye, brow; far eye
        path("M51 55 C53 50 59 48.4 65 51 C67.6 53 67 58 65.6 60 C61 60 54 59.4 51 55 Z", "#f2d3a0") +
        path("M52.6 55.4 C54 51 60 49.6 64.6 52.4 C65.6 55 65 57.6 63.4 58.2 C59 58.6 55 57.6 52.6 55.4 Z", "#24120c") +
        circle(59.8, 54.2, 2.6, "#5a2f18") + circle(60, 54.2, 1.5, "#0c0604") + circle(61, 53, .8, "#ffffff") +
        curve("M51 55.6 C53.4 50.4 60 48.8 65.6 51.8", "#1c0e08", 1) + curve("M57 43.6 C60 44 63 46 64.6 48.6", dark, 1.6) +
        path("M77.6 50.6 C78.6 47.6 81 47.4 82.6 49.4 C83 51.6 82 53.4 80.4 53.4 C79 53 78 52 77.6 50.6 Z", "#24120c") +
        circle(80.6, 49.8, .5, "#ffffff") +
        # long feathered ear
        path("M30 40 C20 38 11 46 7 58 C3 70 2 84 3 96 C2 104 4 110 8 112 C14 113 19 111 22 106 C28 98 33 88 33 74 C34 62 38 50 36 44 "
             "C34 41 32 40 30 40 Z", mid) +
        path("M31 46 C29 56 30 66 28 78 C26 90 21 102 14 109 C20 111 24 105 28 98 C33 88 34 78 34 68 C35 58 37 50 36 44 Z", deep, .85) +
        path("M10 56 C6 70 4 88 6 104 C9 92 8 74 14 58 Z", dark, .8) +
        "".join(curve(d, c, w) for d, c, w in (
            ("M28 44 C20 54 18 72 19 92", cream, 1.6), ("M24 44 C16 56 14 76 15 100", lt, 1.4), ("M31 50 C26 64 26 80 22 96", lt, 1),
            ("M20 48 C12 62 11 84 11 106", cream, .9), ("M27 58 C23 70 23 86 19 102", "#fbf0da", .8),
            # crown, cheek and chest fur
            ("M40 28 C48 24 58 25 64 29 M34 34 C44 28 56 29 64 34 M44 36 C52 32 60 34 66 39", "#fffaf0", .9),
            ("M40 48 C38 58 40 68 46 76 M46 48 C44 56 46 62 52 66", lt, .8), ("M54 72 C60 74 66 73 72 77", lt, .8),
            ("M12 118 C16 130 18 140 18 150 M26 114 C32 126 34 138 34 150 M42 114 C46 126 48 138 48 150", mid, 1.6),
            ("M20 116 C26 128 27 140 26 150 M36 112 C42 124 43 138 42 150 M54 112 C54 126 54 138 53 150", lt, 1),
            ("M80 114 C81 126 84 138 86 150 M85 114 C86 126 89 138 91 150", "#fff6e2", .8))))


def _spatter():
    """White paint flecks, thickest where the red and blue meet the bare patch."""
    out = ""
    for i in range(150):
        a = i * 2.39996
        wob = 1 + .16 * (math.sin(i * 1.7) + math.sin(i * 4.1)) + .1
        ca, sa = math.cos(a), math.sin(a)
        m = max(abs(ca), abs(sa)) ** .55
        x, y = 196 + 84 * wob * ca / m, 76 + 33 * wob * sa / m
        r = .5 + .8 * abs(math.sin(i * 7.7))
        out += ellipse(round(x, 1), round(y, 1), round(r * 1.5, 2), round(r, 2), "#fdfdfb", .9, rotate=(i * 37) % 180)
    return out


@tn("Service Dogs")
def service_dogs(k):
    k.face = "#fdfdfb"
    red = k.lin([(0, "#d3302c"), (1, "#c22a28")])
    k.add(path(rough([(-6, -6), (306, -6), (306, 66), (288, 62), (282, 48), (270, 42), (236, 40), (210, 43), (180, 42), (150, 43), (124, 43),
                      (110, 48), (105, 60), (96, 70), (-6, 84)], .9, 1.6), red),
          path(rough([(-6, 156), (-6, 84), (90, 60), (104, 58), (114, 64), (109, 78), (114, 92), (120, 107), (150, 111), (180, 109),
                      (210, 111), (240, 108), (264, 110), (279, 103), (278, 84), (285, 72), (286, 58), (306, 62), (306, 156)], .9, 1.6,
                     2.1), "#3a50a8"),
          path(rough([(118, 126), (170, 122), (230, 126), (306, 118), (306, 156), (118, 156)], 1.6, 4, 1), "#2f4294", .7),
          # paint spatter thrown off the edges of the bare patch, and dry-brush streaks
          _spatter(), "".join(curve(f"M{x} {y} q{w / 2} -1.6 {w} .4", "#f3b9a8" if y < 60 else "#93a4dc", .7, .7)
                              for x, y, w in ((232, 9, 20), (240, 14, 34), (228, 20, 18), (252, 24, 30), (246, 31, 40), (270, 40, 22),
                                              (284, 52, 10), (8, 12, 14), (6, 20, 18), (284, 82, 10), (280, 98, 14), (130, 114, 24),
                                              (210, 114, 30), (244, 138, 30), (172, 143, 26), (100, 104, 14), (102, 72, 10))),
          _retriever(), rect(69, 13.8, 158, 29.6, "#fdfdfb", rx=3), boxes("#3a3a3e", x1=252, bl=False))
    k.add(lab(148, 37, "TENNESSEE", 24.4, "#2a2a2e", 133, SANS, "700"))
    # sponsor line: a plain standing dog under a mountain line
    dog = path("M0 2 C1.6 5 3 5.6 4 5.8 C7 5 10 5 12 4 C12.6 1.4 14 .4 15.8 .6 C17.4 1 18.6 1.6 19 2.2 C18.4 3.6 16.8 3.6 16.2 4 "
               "C15.6 6 15.4 7.4 14.8 9 L15 14 L12.8 14 L12.4 9.8 L11.4 9.8 L11.6 14 L9.6 14 L9.2 9 L5.4 9 L4.6 11 L5.4 14 L3.2 14 "
               "L2.6 11 L1.6 14 L-.2 14 L1.6 9 L1.8 7 C.6 6 0 4 0 2 Z", "#ffffff")
    k.over(g(dog, 11.6, 112), curve("M27 119.4 C34 117 39 113 43 108.6 L46.4 113.6 M44.6 108 L46.4 104 L53.4 114 M50.6 112 L52.6 109 "
                                    "C56 113 60 117 66 120", "#ffffff", .9),
           lab(45.6, 122, "SMOKY MOUNTAIN", 4.2, "#ffffff", 35, SERIF, "700"), rect(27.6, 122.7, 35.6, .5, "#ffffff"),
           lab(45.6, 126.4, "SERVICE DOGS", 4, "#ffffff", 35, SERIF, "700"))
    dies(k, "0000", 128, 47, h=59, w=26, pitch=34)
    for x, y, t, w in ((147.6, 122.6, "Serving Wounded Veterans", 136), (147.6, 133.8, "Smoky Mountain Service Dogs", 155)):
        k.over(lab(x + .6, y + .7, t, 9.8, "#15151f", w, HEAVY, "900", stroke="#15151f", sw=2.6, opacity=.85),
               lab(x, y, t, 9.8, "#ffffff", w, HEAVY, "900"))


@tn("Share the Road")
def share_the_road(k):
    b = "#0c0c0c"
    k.face = "#e6eae8"
    k.add(ellipse(58.4, 77.6, 46.6, 32, b), ellipse(58.4, 77.6, 44.8, 30.2, "#ece23c"),
          lab(50, 71.4, "3", 30.6, b, 15.4, SANS, "700"), lab(73.4, 67, "FEET", 14.6, b, 30, SANS, "700"),
          # car seen from behind, its driver, the road
          path("M22 72.6 L24.4 66.4 L42 66.4 L44 72.6 M32.4 66.4 L32.4 68", "none", stroke=b, sw=1.2, join="round"),
          circle(27, 69.6, 1.6, b), path("M24.6 72.8 C25 71 29 71 29.4 72.8 Z", b), rect(18.4, 70.6, 3.2, 1.4, b), line(21, 71.4, 23.4, 72.6, b, .7),
          rect(19.8, 72.2, 26, 10.6, b, rx=1.4), rect(21.4, 82, 3.4, 5.4, b), rect(40.6, 82, 3.4, 5.4, b),
          rect(20.4, 86.6, 75.6, 1.9, b, rx=.9),
          # the three-foot gap
          rect(52, 74.4, 32, 2, b), path("M46.4 75.4 L55.4 71.8 L53.4 75.4 L55.4 79 Z M88.2 75.4 L79.2 71.8 L81.2 75.4 L79.2 79 Z", b),
          # cyclist from behind
          circle(93.6, 64.8, 1.8, b),
          path("M91.4 67.4 L95.8 67.4 C97 67.6 97.2 69 97.4 70.4 L98 75 L96.8 75 L96 71 L95.8 79.6 L96.4 84 L95 84 L94.4 79.8 L92.8 79.8 "
               "L92.6 85.4 L91.2 85.4 L91.4 79.6 L91.2 71 L90.4 75 L89.2 75 L89.8 70.4 C90 69 90.2 67.6 91.4 67.4 Z", b),
          rect(88.6, 75, 10, 1.1, b), rect(93, 78, 1.1, 9.4, b), rect(90.6, 84.8, 2.6, .9, b), rect(94.6, 83, 2.6, .9, b),
          lab(58.4, 98, "IT'S THE LAW", 10.6, b, 61, SANS, "700"),
          arc_text(58.4, 22, 83.4, "jeffrothcyclingfoundation.org", 105.4, 74.6, 4, b, SANS, "400", True),
          boxes("#a8b0b4", tr=False, y0=10, x0=16), year("13", INK, 253, 11, 31, 21, "700", size=16, stroke="#a8b0b4"))
    k.add(lab(150.6, 34.6, TN_NAME, 32.6, "#141414", 150, HUMANIST, "400"))
    dies(k, "0000", 148, 45, h=64, pitch=34.4)
    stack(k, "SR", 113, 45, w=16.8, h=26.8, gap=37)
    k.over(lab(150, 138.4, "Share the Road", 22, "#141414", 122, CONDENSED, "400", style="italic"))


def _smallmouth(k):
    """A smallmouth bass leaping down to the right after a crayfish."""
    body = k.lin([(0, "#3c3216"), (.38, "#6f5a22"), (.7, "#a08434"), (1, "#c7ae72")], .75, 0, .35, 1)
    fin, edge = "#5b3a22", "#2a2010"
    flank = [(30, 64, 27, 80), (37, 63.4, 34, 84), (44, 64, 41, 90), (51, 66, 47, 96), (58, 69, 53, 101), (65, 73.6, 59, 105),
             (72, 79, 65, 107)]
    bars = "".join(path(f"M{x0} {y0} C{x0 + 1.6} {y0 + (y1 - y0) * .3:.1f} {x1 + 4.6} {y0 + (y1 - y0) * .5:.1f} {x1 + 1} {y1 - 4} "
                        f"C{x1 + 1.4} {y0 + (y1 - y0) * .5:.1f} {x0 - 3} {y0 + (y1 - y0) * .3:.1f} {x0 - 2.6} {y0 + .6} Z", "#33260f", .75)
                   for x0, y0, x1, y1 in flank)
    scales = ""
    for i in range(13):
        for j in range(5):
            t = i / 12
            x = 26 + 44 * t - (j - 2) * (1.2 + 4 * t)
            y = 70 + 24 * t ** 1.5 + (j - 2) * (2.6 + 1.8 * t)
            scales += f"M{x:.1f} {y - 1.5:.1f} q1.8 1.4 .4 3 "
    return (
        # fins behind the body
        path("M37 65 C38 60 35.6 55 33.4 52.6 C42 49.6 53 55 58 67 Z", fin, stroke=edge, sw=.6) +
        curve("M41 64 C41 59 39 55 37.4 52.6 M45.6 64.4 C45.6 60 44 56 42.4 53.2 M50 65.4 C50 62 48.6 58 47.4 55.2", "#8f6a40", .6) +
        path("M57 67 L60.6 65.8 L61.4 68 L64.8 66.8 L65.6 69.4 L69 69 L69.4 72 L72.6 72.2 L72.6 75 L75.6 75.6 L75.2 78 L78.4 79.2 L76.8 82 "
             "C70 74 63 70 57 67 Z", fin, stroke=edge, sw=.5) +
        path("M22 77.4 C17.6 79 16.6 83 19 85 C24 88 31 87 36 86 C32 81 27 78 22 77.4 Z", "#8a5a34", stroke=edge, sw=.6) +
        curve("M24 79.4 C21.6 81 20.6 83 21 85 M28 81 C26.6 83 26.4 85 27 86.6", "#c08a54", .6) +
        path("M49 99 C45 101 42.6 104 43.6 105.6 C48 107 54 106.8 58 106 Z", "#c89a4a", stroke=edge, sw=.5) +
        curve("M50 101 C47.6 102.6 46.4 104 46 105.8 M53.6 103 L51.6 106.2", "#8a5a2a", .5) +
        # tail, body
        path("M8.6 57.4 C14 59 20 62 24 66 L24 77 C18 77 13 78.6 9 81.6 C11 76 12.4 72 12 69 C12 65 10.6 61 8.6 57.4 Z", fin, stroke=edge,
             sw=.6) +
        curve("M11.6 61 C15 64 19 66.6 23 68.6 M13 66 C16 67.6 20 69.6 23 70.6 M13 73 C16 72.6 20 72.6 23 72.8 M11.4 78 C15 75.6 19 74.8 "
              "23 75", "#94683c", .6) +
        path("M22 65 C30 62 42 62.4 50 65 C60 68 68 73 75 80 C83 88 88.6 100 91 112 C91.8 116 92.6 119 94 122 C90 122 88 121 86 121.4 L79 120 "
             "L77.6 126 C72 120 66 115 60 109.6 C53 104 44 96 38 88 C34 83 28 78.6 22 77.4 Z", body, stroke=edge, sw=.7) +
        path("M38 88 C44 96 53 104 60 109.6 C66 115 72 120 77.6 126 L78.6 119 C72 112 66 108 60 103 C52 97 45 91 38 86 C32 81 27 78 "
             "23 77.4 C29 79 34 83 38 88 Z", "#e6dcc0", .9) +
        bars + curve(scales, "#c9b050", .55, .75) +
        # head: cheek, gill cover, jaws
        path("M70.6 97.4 C76 98 86 106 90.4 113 L93.8 121.6 C88 121 84 118.6 79 119.6 C74 116 70 112 68 108 C67.6 103 68.6 100 70.6 97.4 Z",
             "#6a4a20") +
        path("M70.6 97.4 C66 101 65.4 107 68.4 112 C71 115.6 75 118 78.8 119.6 C76 113 74 109 73 104.6 C72.4 101.6 72.4 99.6 70.6 97.4 Z",
             "#b98a3c", stroke=edge, sw=.7) +
        curve("M74.6 102 C75 108 77 113 80.4 116.6", "#3a2810", .7) +
        path("M77.4 119 C82 117.4 88 117.8 93.9 121.9 C89 122.6 86.6 122.6 85.8 124.6 C86.6 128 86 131 83.6 131.2 C80.6 130.6 77.6 126.6 "
             "77.4 119 Z", "#f0dcc0", stroke=edge, sw=.8) +
        path("M79.6 120.4 C83 118.8 87.6 119.6 90.6 121.4 C87 121.8 85 122.6 84.4 125 L83.4 129 C81 127.4 79.6 124 79.6 120.4 Z", "#b5533c") +
        path("M80.6 122 C82 120.8 84.4 121 85.6 121.8 C84 123 83.4 125 83 127.4 C81.6 126 80.6 124 80.6 122 Z", "#7a2a22") +
        # eye
        circle(83.4, 109.6, 2.7, "#c8541e", stroke=edge, sw=.6) + circle(83.6, 109.8, 1.4, "#0c0806") + circle(84.2, 109, .5, "#ffffff"))


@tn("Small Mouth Bass")
def small_mouth_bass(k):
    k.face = k.rad([(0, "#f3f7fb"), (.4, "#d3e6f4"), (1, "#8cc3ea")], .62, .5, .55)
    bark, moss = "#3a2f14", "#a8942c"
    k.add(  # sunken log and roots in the corner
        path("M0 74 C5 80 8 86 12 92 C8 92 7 96 9 104 C10 112 14 120 22 126 C30 130 40 130 48 134 C56 138 66 137 80 142 C84 145 84 150 84 "
             "150 L0 150 Z", bark),
        curve("M3 82 C6 92 4 104 8 114 C12 124 22 130 34 133 M2 104 C6 118 14 130 26 136 C40 140 56 141 74 146", moss, 1.8),
        curve("M9 90 C8 98 11 110 17 118 M14 134 C28 140 42 142 56 148 M4 124 C8 134 16 142 28 148", "#d6c04c", .8),
        _smallmouth(k),
        # crayfish
        curve("M91 131 C93 130.4 95 131 96.4 133 M91 135.4 C93 134.4 95 134.6 97 135", "#b9853a", 1.3),
        path("M96 132.6 C99 133 101 134.6 104 135 L107.4 134.4 L106.6 136 L107.4 137.6 L103.6 137 C100 137.6 97 136.8 95.6 135.4 Z", "#9a5a28"),
        curve("M98 137 L97 139.4 M100 137.4 L99.8 139.6 M102 137.4 L102.8 139.4 M96 132 L93.6 128.6 M97 132 L96 128.4", "#9a5a28", .5),
        boxes("#7e8c96", bl=False, y0=12, x0=20.6, x1=248.8, y1=117.6, w=30))
    k.add(lab(148, 33, TN_NAME, 28.6, "#121212", 148, "Palatino,'Palatino Linotype',Georgia,serif", "700"))
    dies(k, "0000", 132, 46)
    stack(k, "SB", 94.6, 46.4, w=16.8)
    k.over(lab(166, 139, "Where Smallmouth is King", 11.6, "#121212", 108, BRUSH, "400"))


@tn("Sons of Confederate Veterans")
def sons_confederate(k):
    red, blue, gold = "#dd2f36", "#232a68", "#e0962e"
    k.face = "#eff0f5"
    x0, y0, x1, y1 = 23.4, 51.6, 70.6, 92.4
    cx, cy = 47, 72
    bar = "M26 41.4 L68 41.4 L71 45 L66 50 L28 50 L23 45 Z"
    side = "M11.4 55 L15.4 52 L21.4 57 L21.4 87 L15.4 92 L11.4 89 Z"
    stars = star(cx, cy, 2.6, "#ffffff")
    for sx in (-1, 1):
        for sy in (-1, 1):
            for i in (1, 2, 3):
                stars += star(cx + sx * 5.6 * i, cy + sy * 4.9 * i, 2.5, "#ffffff")
    k.add(path(bar, "#ffffff", stroke=INK, sw=2), path(bar, "#ffffff", stroke=gold, sw=1),
          path("M26 102.6 L68 102.6 L71 99 L66 94 L28 94 L23 99 Z", "#ffffff", stroke=INK, sw=2),
          path("M26 102.6 L68 102.6 L71 99 L66 94 L28 94 L23 99 Z", "#ffffff", stroke=gold, sw=1),
          path(side, "#ffffff", stroke=INK, sw=2), path(side, "#ffffff", stroke=gold, sw=1),
          g(path(side, "#ffffff", stroke=INK, sw=2) + path(side, "#ffffff", stroke=gold, sw=1), 94, 0, -1, 1),
          lab(47, 47.8, "confederate", 6, gold, 32, SANS, "400"), lab(18.6, 72, "sons of", 6, gold, 20, SANS, "400", rotate=-90),
          lab(75.4, 72, "veterans", 6, gold, 24, SANS, "400", rotate=90), lab(47, 100.4, "1896", 5.6, gold, 13, SANS, "400"),
          rect(x0, y0, x1 - x0, y1 - y0, red),
          poly([(x0, y0), (x0 + 8, y0), (x1, y1 - 7), (x1, y1), (x1 - 8, y1), (x0, y0 + 7)], blue, stroke="#ffffff", sw=1.2),
          poly([(x1, y0), (x1 - 8, y0), (x0, y1 - 7), (x0, y1), (x0 + 8, y1), (x1, y0 + 7)], blue, stroke="#ffffff", sw=1.2),
          poly([(x0, y0), (x0 + 8, y0), (x1, y1 - 7), (x1, y1), (x1 - 8, y1), (x0, y0 + 7)], blue), stars,
          rect(x0 - .6, y0 - .6, x1 - x0 + 1.2, y1 - y0 + 1.2, "none", stroke=INK, sw=1.2),
          boxes("#a4aab2", x0=22, x1=256.6, y0=10, y1=114))
    k.add(lab(151.6, 28.4, "TENNESSEE", 28.6, "#8f2430", 150, "Palatino,'Palatino Linotype',Georgia,serif", "400"))
    dies(k, "0000", 98, 40.2, h=63.4, pitch=35.2)
    stack(k, "CV", 249.4, 39.6)
    k.over(lab(154.6, 124, "SONS OF THE CONFEDERATE VETERANS", 12.6, "#8f2430", 199, CONDENSED, "400"))


def _whitetail():
    """A whitetail buck standing broadside, head turned to face us."""
    coat, dk, lt, bone = "#9a4f28", "#4a2614", "#f4e6c8", "#efe0b0"
    return (
        # far hind leg
        path("M63 101 C64 108 66 112 65.4 118 L62.6 132 L66 132 L69 118 C71 112 71 106 71 100 Z", "#74381c") +
        # tail and rump patch
        path("M81 80 C84.6 84 84.6 94 81 99 C79 96 78.6 86 81 80 Z", lt) +
        # body, neck and near legs in one outline
        path("M34 66 C33 74 31.2 82 31.2 90 C31.4 97 33.6 101 34.4 106 C34.6 112 34 117 32.4 122 L28.4 135.4 L32 136 L35.4 124.4 "
             "C37.6 118 39 112 40.4 105 C44 105.6 48 105.4 52 105 C52.4 111 52.6 117 53.6 122 L56.6 137.6 L60.6 137.6 L59.4 124 C58.4 117 "
             "58.6 110 59.4 104.4 C63 104 66 103 68.4 102 C71 105 73.6 108 73.6 113 C73.4 119 71 126 69 133.6 L73 134.2 C75.6 127 78 120 "
             "78.6 113 C78.6 106 79.4 100 81.4 95 C83.4 90 84 85 82.6 81 C80.6 75.6 76 73.6 70 73.8 C63 74 57 76 52.4 75 C50.6 72 50 69 "
             "49.6 65 Z", coat) +
        # shading: belly, shoulder, haunch, back
        path("M38 102 C46 105 60 104 68.4 102 C63 98 50 97 40 98 Z", dk, .45) +
        path("M52 75 C60 76.4 72 73 79 77 C70 77.6 60 80 52 79 Z", dk, .55) +
        curve("M53 82 C49 88 48 96 52 104 M70 84 C67 90 67.4 97 70 102", dk, 1, .6) +
        path("M71 99 C73 97.6 75.4 101 76 108 C75.6 109.6 74.6 109.6 74 108 C72.6 104.6 71 102 71 99 Z", lt) +
        path("M35 106 L39 106 C38 112 37 115 36 116 C35 113 35 110 35 106 Z", "#d9b48a") +
        # white throat and chest
        path("M36.6 75 C40 78 45 78 47.8 75 C47 79 44.6 80 42 79.8 C39 80 37 78.6 36.6 75 Z", lt) +
        path("M35 82 C37 85 40 86 42 85 C40 90 37.6 94 36 95 C34.6 91 34.4 86 35 82 Z", "#c98a5a", .8) +
        # hooves
        path("M28.4 135.4 L32 136 L31.6 138 L27.8 137.4 Z M56.6 137.6 L60.6 137.6 L61 139.6 L56.8 139.6 Z M69 133.6 L73 134.2 L72.8 136 "
             "L68.6 135.4 Z M62.6 132 L66 132 L66 133.8 L62.2 133.8 Z", "#1c1008") +
        # antlers: main beams curving forward, each with three tines
        "".join(g(curve("M38.4 61.4 C34 58.6 26 57.4 22.6 53.4 C20 50 20 46 23 41.6", bone, 1.7) +
                  curve("M22 52.6 C23.4 49.4 24.6 46.6 24 43.4 M25.4 55.8 C27.6 53.4 28.8 51 29.4 48.4 M31.6 58.2 C32 55.6 31.6 53.6 31 51.4",
                        bone, 1.3), *t) for t in ((0, 0), (83.6, 0, -1, 1))) +
        # ears
        path("M36 66 C31.6 66 27.4 63.4 26 59.8 C30 59 35 61 37.6 63.4 Z M47.6 66 C52 66 56.2 63.4 57.6 59.8 C53.6 59 48.6 61 46 63.4 Z",
             coat, stroke=dk, sw=.4) +
        path("M35 64.8 C32 64.4 29.4 62.8 28 61 C31 61.2 34 62.4 35.6 63.8 Z M48.6 64.8 C51.6 64.4 54.2 62.8 55.6 61 C52.6 61.2 49.6 62.4 "
             "48 63.8 Z", lt) +
        # face
        path("M36.4 63.4 C38 60.4 45.6 60.4 47.2 63.4 C48 66 47 69 45.8 71.4 C45.2 74.6 44.4 77 41.8 77 C39.2 77 38.4 74.6 37.8 71.4 "
             "C36.6 69 35.6 66 36.4 63.4 Z", coat) +
        path("M39 62 C40.6 61 43 61 44.6 62 C43.6 65 43.4 69 43.8 72 L39.8 72 C40.2 69 40 65 39 62 Z", dk, .75) +
        path("M38.6 72.4 C40 71.4 43.6 71.4 45 72.4 C44.8 75 44 77 41.8 77 C39.6 77 38.8 75 38.6 72.4 Z", lt) +
        path("M40 72.4 C41 71.6 42.6 71.6 43.6 72.4 C43.4 74 42.6 74.6 41.8 74.6 C41 74.6 40.2 74 40 72.4 Z", "#140c08") +
        ellipse(38.4, 66.6, 1, 1.2, "#140c08") + ellipse(45.2, 66.6, 1, 1.2, "#140c08") +
        circle(38.7, 66.2, .3, "#ffffff") + circle(45.5, 66.2, .3, "#ffffff") +
        curve("M37.2 65 C38 64.4 39 64.6 39.6 65.4 M46.4 65 C45.6 64.4 44.6 64.6 44 65.4", lt, .5))


@tn("Sportsman Wildlife Foundation")
def sportsman(k):
    k.face = k.lin([(0, "#d9b04a"), (.3, "#e3c258"), (.52, "#f0dc62"), (.56, "#e8d95a")])
    haze = [k.rad([(0, c, o), (1, c, 0)], .5, .5, .5) for c, o in (("#a5541e", .8), ("#b8742a", .6), ("#c9963a", .7))]
    grass = k.lin([(0, "#8cc63f"), (1, "#7dbb3a")])
    k.add(ellipse(42, 40, 34, 46, haze[0]), ellipse(150, 30, 70, 26, haze[2]), ellipse(262, 34, 62, 36, haze[1]),
          ellipse(236, 56, 22, 10, haze[1]), ellipse(108, 66, 30, 12, haze[2]), ellipse(276, 58, 14, 9, haze[1]),
          path("M0 82 C40 88 80 84 120 78 C170 72 210 78 240 72 C262 68 280 72 300 70 L300 150 L0 150 Z", grass),
          curve("M6 92 C40 98 90 90 130 92 M96 124 C150 116 220 126 290 118 M8 142 C80 134 200 144 296 136", "#9ed054", 1.2, .7),
          _whitetail(), boxes("#f0ead0", br=True, x0=18, x1=255, y0=10, y1=116))
    for x, y, t, size, w in ((150, 31, TN_NAME, 33, 148), (150, 131, "Sportsman", 31, 110)):
        k.over(lab(x + 1, y + 1.4, t, size, "#120c08", w, BRUSH, "400", stroke="#120c08", sw=6),
               lab(x, y, t, size, "#ee8330", w, BRUSH, "400", stroke="#ee8330", sw=.7))
    dies(k, "0000", 128, 44)
    stack(k, "00", 98, 44.8, w=15.6, h=26.8, s=5)


# A small child in profile, head bowed over open hands. Head 98 wide; the figure runs from y -17 to 160.
_CHILD = ("M113 70 C117 62 116 57 108 52 C105 50 104 48 105 45 C108 47 112 47.4 111 46 C107.6 45 104 42 104 38 C107 39.4 109.4 38 108.6 "
          "34 C102 8 118 -17 152 -17 C186 -17 206 8 202 30 C200 40 192 45 187 50 C183.6 53.6 183 56 184 60 C184.8 64 186.8 67 185.8 70 "
          "C184.8 72 181.4 71.4 180.8 73 C181.8 75.4 180 76 178.4 76.6 C179.4 79 177.4 80.2 174.8 79.8 C174.6 82 172 83.2 169 83.2 "
          "C163 85.4 158 83.6 154 81 C164 90 172 101 174 114 L175.6 131 C182 130.4 186 128 190 125 C196 120 202 113.6 207.6 112 C211.6 "
          "111.8 211 116 206 121 C211 117.4 216.6 114.4 220 115 C222.6 114.6 223.6 116 223 117.4 C225.6 117.6 226.6 119.6 225 122 C222 "
          "127 217 133 211.6 138 C206 143 200 146.6 196 160 L98 160 L98 118 C98.4 106 101 95 104 83 C104.4 76 107 72.6 113 70 Z "
          "M119.6 138 C128 126 134 119 144 118 C149 118 154 118.4 156 116.4 C156.6 113.6 154 111 150 110.8 C136 111 124 121 119.6 138 Z")


@tn("St. Jude Children's Research Hospital")
def st_jude(k):
    red, slate = "#c03238", "#50535f"
    k.face = "#fdfdfd"
    k.add(rect(2.4, 2.4, 295.2, 145.2, "none", rx=13, stroke=red, sw=8),
          path("M110 0 L196 0 L200 10 L100 10 Z M96 138 L212 138 L200 150 L96 150 Z", "#fdfdfd"),
          path(_CHILD, "#c8cbcc").replace("<path", '<path fill-rule="evenodd"', 1),
          g(path(_CHILD, red).replace("<path", '<path fill-rule="evenodd"', 1), 28, 51.8, .163),
          path("M25.6 83.8 C42 75.6 63 75.6 80 83.8 C63 77.4 42 77.4 25.6 83.8 Z", red),
          lab(51.6, 100, "St. Jude", 17.6, slate, 67, GEO, "800"), boxes("#33343a"))
    k.add(lab(149.4, 31, TN_NAME, 24.4, slate, 126, GEO, "800", stroke="#fdfdfd", sw=1.6))
    dies(k, "0000", 190.6, 47, h=54, w=20.4, pitch=25, s=5.6)
    k.over(lab(149.6, 131.6, "Finding cures. Saving children.", 10.6, slate, 150, GEO, "800", stroke="#fdfdfd", sw=1.4))


@tn("Support Our Troops")
def support_troops(k):
    red, navy, blue = "#ee3338", "#171752", "#263a8c"
    k.face = "#e6e8f0"
    fr = k.lin([(0, "#fbe3e0", 0), (.12, "#f07a74"), (.22, red), (.48, red), (.58, "#fbd0d0"), (.68, red), (1, "#e02a30")], x2=1, y2=0)
    fb = k.lin([(0, "#dfe4f2", 0), (.14, "#8d9ccc"), (.3, blue), (.44, blue), (.56, "#e8edf6"), (.68, "#5a70b0"), (.8, blue), (1, "#1e2f7c")],
               x2=1, y2=0)
    cid = k.id("pic")
    k.defs.append(f'<clipPath id="{cid}"><rect x="16" y="46.6" width="67.4" height="60.4"/></clipPath>')
    stars = "".join(star(x + .9, y + 1, r, "#141428", rot=t) + star(x, y, r, "#ffffff", rot=t) for x, y, r, t in (
        (108, 11, 5, -80), (128, 17.4, 5, -98), (153.6, 13.6, 5, -96), (183, 15.4, 5.4, -100), (209.6, 13.6, 5, -94), (243, 28.6, 8, -84),
        (202, 44.6, 4.8, -96), (225, 42.6, 6.2, -92)))
    stripes = "".join(path(d, red) for d in (
        "M57 44 L84 44 L84 48.6 C74 49 66 50 58 51.6 Z", "M61 60.6 C68 59 76 57.4 84 55.6 L84 64.6 C76 66 68 68 62 69 Z",
        "M50 80 C62 77.6 74 76 84 73 L84 82.6 C70 86.6 58 87.6 46 90 Z", "M46 96 C56 95.6 64 96 72 94 C78 92.4 80 91 84 90 L84 99 "
        "C74 99 62 101 46 99.6 Z", "M74 104 C78 102 81 101.6 84 101 L84 108 L72 108 Z", "M16 76 C20 77.6 26 78 30 82 L24 88 C22 84.6 18 82 16 81 Z",
        "M16 84.8 L25 86 L25 91 L16 92 Z", "M16 99 C20 97.6 24 97 28 97 L28 108 L16 108 Z"))
    k.add(path("M0 0 L300 0 L300 29 C270 34 240 38 212 38 C180 37 160 28 130 20 C100 12 50 10 0 9 Z", fb),
          path("M0 9 C50 10 100 12 130 20 C160 28 180 37 212 38 C240 38 270 34 300 29 L300 40 C270 45 240 49.4 212 49 C176 47 150 36 120 28.6 "
               "C90 21.6 50 19.6 0 18.4 Z", fr),
          path("M0 18.4 C50 19.6 90 21.6 120 28.6 C150 36 176 47 212 49 C240 49.4 270 45 300 40", "none", stroke="#6b6b78", sw=.8), stars,
          f'<g clip-path="url(#{cid})">' + rect(16, 46.6, 67.4, 60.4, "#f7f8fb") + stripes +
          path("M16 46 L58 46 C59 52 63 57 63.4 62 L62.6 69 C50 72.6 34 76.6 16 73 Z", "#27398c") +
          "".join(star(x, y, 2.3, "#ffffff", rot=t) for x, y, t in ((19, 54, -80), (32.4, 51.6, -95), (42.4, 49.4, -110), (51.6, 53, -96),
                                                                    (27, 58, -90), (40, 56, -85), (18, 63.4, -96), (29, 69, -88), (35.4, 62.6, -70))) +
          # soldier in a helmet, rifle slung, meeting a child
          "".join(path(d, navy, stroke="#ffffff", sw=.7, join="round") for d in (
              "M24.6 65.4 C24.4 63.6 27.4 63.4 27.6 65.4 L28 84 L24 84 Z M17.4 86.4 L24 86 L24 88.6 L17.4 88.6 Z",
              "M20 108 L21 90 C22 84 27 83.6 31 81.6 C34.6 79.8 36.4 76 36.8 72.4 C35.6 70 33.4 68 33.6 65.4 C36.4 60.4 40 56.8 46.4 56.6 "
              "C54 56.8 58.4 61.6 58.6 68 C58.4 70.4 57.6 72 58 75.8 C56.4 76.4 55 76 54 75.6 C54.4 77.6 55.4 79 54.4 80 C53 80.4 53.4 81 53 82 "
              "C52 82.6 52.2 83.4 51.4 84.4 C49.6 85.8 47 84.8 45 84.8 C47.4 88 50.4 90.6 50.8 94 C51 96.4 50.6 98 51 98.8 C53.4 98.6 55 101 "
              "57 103 C58.6 105 62 104 64 104 L66 108 Z",
              "M60 108 C62.4 105 64 101.6 67.4 99.2 C66.4 96.6 64.6 96 62.6 95 C62 93.4 63.4 92.4 62.8 91.4 C62.4 90 64 89.4 63.6 87.8 "
              "C65 85.4 68.4 83.8 71 80.4 C71.4 81.2 71 81.6 72.4 81.8 C78 82 81.4 86 81.4 90.6 C81.2 94.6 78.6 97 75.8 98 C78 101 79.4 104 "
              "79.6 108 Z")) + "</g>",
          boxes("#9ba0ad", x0=16, x1=253, y0=13, y1=118.4, w=28.4, h=20))
    for y, t, size, w, x in ((36.6, TN_NAME, 29, 136, 149), (138, "Support Our Troops!", 22.6, 141, 147.4)):
        out = lab(x, y, t, size, red, w, BRUSH, "400", stroke="#16161c", sw=4.6)
        if y < 90:
            out = lab(x, y, t, size, red, w, BRUSH, "400", stroke="#ffffff", sw=6.6) + out
        k.over(out + lab(x, y, t, size, red, w, BRUSH, "400"))
    k.add(lab(49, 113.4, "SupportOurTroops.Org", 6.8, navy, 59, HUMANIST, "700"))
    dies(k, "0000", 138, 51)
    stack(k, "US", 102.4, 50, w=17.6)


@tn("Tennesseans for the Arts")
def tn_for_arts(k):
    red, green, yel = "#f0323a", "#17503f", "#eee43a"
    k.face = "#a3d0d2"
    cid = k.id("disc")
    k.defs.append(f'<clipPath id="{cid}"><circle cx="75.4" cy="75.4" r="57.6"/></clipPath>')
    rays = ""
    for i in range(15):
        a = math.radians(i * 24 + 5)
        rays += path(f"M156 78 Q{156 + 90 * math.cos(a + .1):.1f} {78 + 90 * math.sin(a + .1):.1f} {156 + 260 * math.cos(a):.1f} "
                     f"{78 + 260 * math.sin(a):.1f} L{156 + 260 * math.cos(a + .2):.1f} {78 + 260 * math.sin(a + .2):.1f} "
                     f"Q{156 + 90 * math.cos(a + .28):.1f} {78 + 90 * math.sin(a + .28):.1f} 156 78 Z", "#6db4b1", .85)
    head = lab(152, 41, "TENNESSEE", 31, "{}", 128, SLABB, "900")
    big_a = ("M40 46 L58.6 46 L58.6 83.6 L64 83.6 L64 94.6 L42 94.6 L42 84.6 L46 84.6 L46 78.6 L36.6 78.6 L35 84.6 L39.6 84.6 L39.6 94.6 "
             "L23.4 94.6 L23.4 84.6 L27.4 84.6 L36 57 L33 57 L33 46 Z M46 59 L39.4 69.6 L46 69.6 Z")
    big_r = ("M59 46.6 L74 46.6 C83 46.6 87 53 87 61.6 C87 69 84 74.6 79.4 77 C84 79.6 85 84 85 90 L85 99 L88 99 L88 110.6 L75 110.6 L75 88 "
             "C75 84.6 73.6 83 70.6 83 L70.6 99 L74 99 L74 110.6 L59 110.6 L59 99 L62 99 L62 58 L59 58 Z M70.6 57 L70.6 73 C74.6 73 76.6 70 "
             "76.6 65 C76.6 60 74.6 57 70.6 57 Z")
    big_t = ("M68.6 53.6 L102.4 53.6 L102.4 70 L93 70 L93 65 L90.6 65 L90.6 80 L95 80 L95 90 L76 90 L76 80 L80 80 L80 65 L77.6 65 L77.6 70 "
             "L68.6 70 Z")
    rid = k.id("r")
    k.defs.append(f'<clipPath id="{rid}"><path clip-rule="evenodd" d="{big_r}"/></clipPath>')

    def cut(d, c):
        return path(d, c).replace("<path", '<path fill-rule="evenodd"', 1)

    k.add(rays, circle(75.4, 75.4, 57.6, yel), cut(big_a, red), cut(big_t, red), cut(big_r, green),
          f'<g clip-path="url(#{rid})">{cut(big_a, "#0f3a2e")}{cut(big_t, "#101a2c")}</g>',
          "".join(ellipse((i * 67) % 296 + 2, (i * 41) % 146 + 2, 1.3, .6, "#e4efd6", .5, rotate=i * 40 % 180) for i in range(70)),
          boxes("#55707a", x0=19.4, x1=254.6, y0=12.6, y1=119, w=28.4))
    k.add(head.replace("{}", "#2678a8"), f'<g clip-path="url(#{cid})">{head.replace("{}", "#2f8052")}</g>')
    dies(k, "0000", 145, 47.2, h=62.6, pitch=34.2)
    stack(k, "AW", 110.8, 48.4, w=20)
    k.over(lab(117.8, 124.6, "CREATING", 17.4, red, 48, BLOCK, "400"), lab(174.4, 124.6, "THE FUTURE", 17.4, "#1d3a52", 61, BLOCK, "400"))


def _sax_cat():
    """A striped cat in round shades and a dotted jacket, blowing a saxophone."""
    n, lt, md, li, w = "#27318f", "#7fc7bf", "#36a59b", "#9c8ccb", "#f4f6fb"
    o = dict(stroke=n, sw=1.3, join="round")
    return (
        # jacket, shirt front and lapels
        path("M-2 101 C8 94 20 95 30 97 L58 97 L72 106 L74 152 L-2 152 Z", li, **o) +
        path("M31 98 C40 103 50 102 57 96 L59.4 114 L57 130 L50.6 138 C44 124 37 110 31 98 Z", md) +
        path("M31 98 C40 103 50 102 57 96 L58 104 C50 108 42 108 36 107 Z", lt) +
        curve("M27.6 97.6 L31 116 L36 115 L34.6 120 L49 138 L43 143 M20.6 112 L24.6 128 L30 151 M57 97 L59.6 114 M43 143 C48 139 54 137 57 130", n, 1.3) +
        curve("M7.6 101 C11 98 14 97.4 18 97.4", w, 1.6) +
        "".join(ellipse(x, y, 1, 1.5, n, rotate=-20) for x, y in ((22, 101.6), (10, 106), (19, 110.6), (11, 121), (31.6, 106), (34, 135), (6, 133.6),
                                                                  (12, 140), (43, 141), (59.6, 101), (67, 97), (18, 130), (51, 143))) +
        # head with ears and stripes
        path("M12 72 C11 62 12 54 14.2 47 L27 55 C34 52.4 42 51.4 49 51.6 L55.4 38.8 C60 46 64 55 65 66 C65.4 80 60 91 53 96 C47 100 39 102 32 "
             "100 C22 96 14 86 12 72 Z", lt, **o) +
        path("M17 51.4 L22 58 L16.4 60 Z M55.4 43.6 L58.4 51 L52.6 51.4 Z", w, **o) +
        path("M28 54.6 C31 57.6 34 59.4 37 60 C35.6 57.4 34.4 55.4 34.6 53.4 C37 57 39.4 60.6 41.2 63.6 C42 59.4 41.6 55.6 41.6 52.4 C43.2 54 44.6 "
             "56 45.8 57.6 C46.6 55 48 53 49 51.6 C42 51.4 34 52.4 28 54.6 Z", n) +
        path("M13 80 C18 84 24 87 30 87 C25 89.4 20 88.4 16.6 86.6 C20 91.4 26 93 31 92.4 C27 95 22 95 19.6 93.6 C15.6 90 13.4 85 13 80 Z "
             "M63.4 76 C60 79 56.4 81 52 81.6 C55 82.8 58 82.6 60 81.6 C58.4 84 55.4 85.4 52.6 85.6 C56 86.6 59 86 61 84.4 C62.6 82 63.4 79 63.4 76 Z",
             n) +
        # muzzle: nose and the mouth round the reed
        path("M38.6 75 C41.6 71.6 47 71.6 50 74 C49.4 77 47 80.4 44.6 81.4 C41.6 80.6 39.4 78 38.6 75 Z", n) +
        curve("M42 74.4 C43.6 73.6 45 73.6 46.4 73.8", w, .9) + circle(45, 90, 4.6, n) +
        # round shades
        path("M8.6 74.6 C8 72.6 9 71.6 10.4 71 L21 67.6 L22 73 L11 77.4 C9.4 77.4 8.8 76 8.6 74.6 Z M64 62 L67.4 61.6 C68.8 62 68.8 65.4 67.4 66 "
             "L64 67 Z", md, **o) +
        path("M39 68 C42 65.6 45 65 48 65.4 L48 69.6 C45 69.4 42 70 40 72 Z", md, **o) +
        ellipse(30, 73, 11, 9.8, md, rotate=-14).replace("/>", f' stroke="{n}" stroke-width="1.3"/>') +
        ellipse(56, 67.4, 9.8, 9.4, md, rotate=-14).replace("/>", f' stroke="{n}" stroke-width="1.3"/>') +
        ellipse(29.8, 73, 8, 6.8, n, rotate=-14) + ellipse(56, 67.4, 7.2, 6.4, n, rotate=-14) +
        curve("M33 68.6 C34.6 69.4 35.4 70.6 35.8 72 M58.6 63.2 C60 64 60.8 65 61.2 66.4", w, 1.1) +
        # saxophone: body, crook, bell, keys
        path("M87 114 C84 126 88 140 92 152 L128 152 C120 144 117 136 118 130 Z", w, **o) +
        path("M69 78 C68.6 70 68 60 77 59.4 C84.6 59.4 84.8 66 85 72 L86.6 108 C88 122 88 138 87.6 152 L73.6 152 L74.4 98 C73 92 74 84 72.6 77 Z", w,
             **o) +
        path("M46.6 89.4 L60 86.4 C67 86 69 80 69 72 C71 71 73 72 73.4 74 C73.4 84 70 91.4 61 91 L47 91.4 Z", w, **o) +
        curve("M48.6 90.2 C51 88.8 53 90.6 55.4 89.2 C57.4 88 59 89.8 61 88.8 M71.4 76 C71 82 69 87.4 63 89", n, .8) +
        path("M85.8 112 C87 105.6 98 105.6 108 111 C118 116.4 123 126 119 131.6 C113 135.6 100 131 92.6 124.6 C88 120 85.4 116 85.8 112 Z", w, **o) +
        path("M90.4 114 C92 110 100 111 107 114.6 C114 118.4 117.6 124 116 128 C110 130 101 126.6 95.6 122 C92 119 90 116.4 90.4 114 Z", n) +
        path("M92.6 114.6 C95 112.4 101 113 106 115.6 C102 118 99 121 98 123.4 L96.8 119.6 L95.4 121 L94.8 117.6 L92.8 118 Z", w) +
        "".join(circle(x, y, 2.9, w, stroke=n, sw=1.1) + circle(x, y, 1.2, n) + line(x + 3, y, x + 5.6, y, n, 1.1)
                for x, y in ((79, 94), (79.4, 105), (80, 141))) +
        # paw on the keys
        path("M57.6 152 C58.6 142 58 132 59 120 C60 112 64 106 69 106 C73 106.6 75.6 108.6 76.4 110.6 C73 111.6 69 113.4 67.4 118 C71 115 76 113.4 "
             "81 114.4 C82.6 116 81.6 118 79 118.6 C74 119.4 70 121 67.6 123.6 C72 122 77 121.6 81.6 123 C83 125 81.8 127 79 127.4 C74 127.6 70 128.6 "
             "67.6 130.6 C72 130 77 130.4 81.6 132 C82.4 134.4 81 136 78 136 C74 136 71.6 138 71 142 L70.6 152 Z", lt, **o) +
        path("M60.4 137 C61.6 139 63 140.6 64.6 142 C62.6 141.6 61 140 60.4 137 Z", n))


@tn("Tennessee Arts Commission - Cool Cat")
def cool_cat(k):
    n, md, li, w = "#27318f", "#36a59b", "#9c8ccb", "#f1f4fa"
    k.face = md
    k.add(path("M-2 72 C20 62 60 42 92 36 C130 28 220 28 302 52 L302 112 L302 152 L-2 152 Z", li),
          path("M-2 72 C20 62 60 42 92 36", "none", stroke=n, sw=1.4),
          path("M90 36 C130 28 220 28 302 53 L302 108 C280 108 262 104 244 108 C226 112 210 112 200 110 C186 108 170 102 156 106 C140 108 120 110 98 "
               "110 C88 100 88 80 87 66 C86 54 74 48 82 40 Z", w),
          path("M236 36 C258 38 282 46 302 51 L302 55 C284 48 272 46 258 42 C268 46 262 44 236 36 Z", n),
          path("M96 112 C140 104 200 116 244 110 L302 108 L302 152 L96 152 Z", md),
          # the tune rolling out of the horn
          path("M104 132 C112 118 126 107 142 107.6 C156 108 172 118 196 119 C222 119.6 240 108 262 107 C278 107 290 109 302 111 L302 144 C276 142 262 "
               "138 244 135 C222 132 200 142 176 141 C160 140 152 136 149 131 C147 123 140 118 132 119.6 C122 122 114 128 111 134 Z", li, stroke=n,
               sw=1.2),
          path("M142 107.6 C152 108 156 116 162 121 C172 120 184 118.6 196 119 C172 118 156 108 142 107.6 Z M262 107 C278 107 290 109 302 111 L302 114 C286 "
               "110 274 109 262 107 Z M176 141 C200 142 222 132 244 135 C222 134 204 144 176 141 Z", n),
          curve("M112 128 C118 120 128 114 138 113", w, 1.6),
          "".join(circle(x, y, r, "#cfe9ea", .75) for x, y, r in (
              (11, 15, 1.6), (21, 11, 1.4), (48, 10, 2), (37, 13, 1.2), (12, 26, 1.6), (23, 30, 1.2), (42, 27, 1.4), (60, 21, 1.6), (66, 11, 1.1),
              (76, 28, 1.4), (35, 38, 1.6), (9, 41, 1.1), (52, 37, 1.4), (73, 36, 1.1), (232, 18, 1.5), (246, 30, 1.7), (262, 20, 1.5), (282, 32, 1.4),
              (290, 14, 1.6), (274, 10, 1.2), (227, 9, 1.2), (8, 74, .9), (10, 91, 1.2), (72, 45, 1.1), (66, 47, .7), (72, 52, .8), (67, 57, .8))),
          "".join(circle(x, y, r, "#8fcfc9", .9) for x, y, r in ((102, 42, 1), (130, 37, 1.3), (188, 36, 1.1), (276, 60, 1.2), (284, 74, 1), (286, 92, 1.3),
                                                                 (278, 104, 1), (104, 104, 1.1), (241, 103, 1.2))),
          _sax_cat(), boxes("#dfeef0", x0=15.4, x1=254.6, y0=11.6, y1=119))
    k.add(curve("M158 130 L166.6 119.6 L168.6 130 M161 126 L168 126 M181 131 L183 119.6 C190 119 192 125 183 126 L190 133 M204 120.4 L219 119.4 "
                "M212 120 L210.6 131.6 M237 118 C229 117 226 120 229 123.4 C231 126.4 228 130.6 220 129.6", md, 1.8))
    k.add(lab(148, 30.4, TN_NAME, 28, n, 144, CASUAL, "400"), lab(150, 29, TN_NAME, 28, "#ffffff", 144, CASUAL, "400"))
    dies(k, "00", 102, 48.8, pitch=35.6)
    dies(k, "00", 206, 50, pitch=35.8)
    stack(k, "AC", 178, 50.6, w=18.4, gap=33)


@tn("Tennessee Arts Commission - Fish")
def arts_fish(k):
    t, a, pk, w = "#1b93a6", "#b3dcd5", "#ee7a97", "#f3f6fb"
    k.face = w
    streaks = "".join(path(d, a) for d in (
        "M0 6 C40 4 60 6 86 4 C60 14 30 26 0 50 Z", "M0 60 C14 46 34 36 52 30 C36 42 24 54 12 72 C8 78 4 84 0 88 Z", "M262 4 L300 4 L300 40 C288 30 276 18 262 4 Z",
        "M252 20 C270 26 286 36 300 48 L300 44 C286 28 270 20 252 20 Z", "M0 130 C40 124 90 130 130 126 C100 134 50 132 0 136 Z",
        "M0 140 C60 134 140 142 200 134 C250 128 280 122 300 118 L300 150 L0 150 Z"))
    k.add(streaks, curve("M8 21 L32 10 M282 6 C290 8 296 11 302 14", pk, 1.8),
          path("M94 148 C120 138 150 132 176 134 C196 135 200 138 194 138 C160 138 130 146 100 150 Z M150 150 C176 142 200 142 158 146 Z M198 144 C214 144 232 "
               "146 240 150 L206 148 Z", pk),
          curve("M0 104 C20 122 60 144 130 140 M170 144 C220 140 270 134 300 126", w, 1.6),
          # belly fins
          path("M112 121 C122 134 144 138 158 137 C172 137 176 128 168 122 C160 114 140 114 112 118 Z", a, stroke=t, sw=2.6, join="round"),
          path("M170 117 C184 128 206 130 224 128 C240 126 246 118 236 112 C216 110 190 112 170 114 Z", a, stroke=t, sw=2.6, join="round"),
          curve("M128 120 C132 126 134 132 142 136 M144 119 C148 126 152 130 158 136 M192 116 C198 121 204 124 212 128 M210 115 C216 120 222 122 228 127", t, 2),
          "".join(circle(x, y, r, t) for x, y, r in ((121, 122.4, 1.3), (125, 126, .8), (138, 122.6, 1.4), (141, 126.6, .9), (153, 122, 1.4), (157, 127, .8),
                                                     (194, 119, 1.1), (199, 121.6, .7), (212, 118.6, 1.1), (217, 121.6, .7), (227, 117.6, 1.1), (232, 121, .7))),
          # dorsal fin that carries the name
          path("M84 39 C92 30 80 22 80 14 C81 5 98 3 116 3 C170 1.6 230 3 273 5.4 C274 12 250 14 241 36 L240 38 Z", a, stroke=t, sw=2.8, join="round"),
          curve("M91 25 C93 28 92 32 91 35 M226 34 C227 30 229 27 232 24", w, 1.4),
          # body
          path("M80 44 C130 34 196 32 240 37.4 C264 42 284 50 304 56 L304 99 C286 104 268 108 250 111 C196 114 130 116 84 122 Z", pk, stroke=t, sw=3.4),
          "".join(circle(round(98 + i * 5.3, 1), round(41.4 - 3.6 * math.sin(min(1, i / 14) * 1.57) + (max(0, i - 26) ** 1.5) * .55 + (i * 7 % 5) * 1.15, 1),
                         1.0 + (i * 5 % 4) * .42, w) for i in range(39)),
          "".join(circle(round(94 + i * 5.3, 1), round(115.4 - i * .16 - (max(0, i - 28) ** 1.4) * .32 - (i * 7 % 5) * 1.2, 1), 1.0 + (i * 5 % 4) * .42, w)
                  for i in range(39)),
          # head
          path("M22 84.6 C30 76 36 67 42 60 C50 48 68 41.6 84 41 C98 41.6 102 52 95 62 C91 67 87 69.4 85 71 C97 68 105 78 105 92 C103 106 96 114 88 121 C72 131 "
               "46 129 32 117 Z", a, stroke=t, sw=3, join="round"),
          # far eye and near eye, both half-lidded
          circle(35, 64, 11, w, stroke=t, sw=2.4), path("M25 64 C25 48 46 48 46 60 L45.6 64 Z", a, stroke=t, sw=2.2),
          circle(33, 67.4, 3.2, t), circle(32, 66, .8, w),
          path("M22 84.6 C30 76 36 68 42 60.6 L56 74 L40 88 Z", a), curve("M24 82.6 C31 75.4 37 67.4 42.4 60.4", t, 2.6),
          circle(59, 68, 17, w, stroke=t, sw=2.8), path("M42.6 64 C42.6 45 75.4 45 75.4 64 Z", a, stroke=t, sw=2.4),
          line(39, 63, 78, 65, t, 2.2), circle(66, 69.4, 6.6, t), circle(64, 67.4, 1.2, w),
          curve("M61 55.4 L66 55 M61.6 58 L69 57.2 M63 60.4 L71.6 59.6 M39 56 L42.6 55.6 M39 58.8 L43 58.4", t, 1.3),
          curve("M90 48 C92 49.4 92.6 50.6 93 52 M89 54 C91.4 55 92.4 56 93 57.4 M87.4 59.6 C89.6 60 91 60.8 92 62 M56 121.4 L61 120.6 M64 121.6 L69 120.2 M72 "
                "120.6 L76.6 118.4", t, 1.6),
          curve("M88 75 C91 74.4 93 75 95 76.4", w, 1.8),
          # the grin
          path("M20 98 C36 104 64 100 86 86 C76 104 52 114 28 110 Z", w, stroke=t, sw=1.6),
          curve("M30 100 L30.6 109 M37 101 L37.4 110 M44 100.6 L45 109 M51.4 99.6 L52.6 107.6 M58.6 97.6 L60 105 M66 95 L67 101", t, 1.5),
          path("M16 88 C17 85.4 24 87 30 89 C46 93.4 66 91.6 87 85 C74 95.6 50 101 32 99 C22 97.6 15 92.6 16 88 Z", pk, stroke=t, sw=2.8, join="round"),
          path("M24 104 C22 105 20 108 22 111 C28 116 44 115.6 56 111 C70 105.6 80 96 86 87 C74 98 60 105.4 46 108.6 C38 110.4 31 109.6 27 105.4 Z", pk, stroke=t,
               sw=2.4, join="round"),
          curve("M19 89.2 C20.4 88.6 21.6 88.8 22.6 89.4 M23.6 108.4 L25.4 108", w, 1.3),
          boxes("#7d8d98", x0=23.6, x1=254.6, y0=11.4, y1=117.6, w=30))
    k.add(lab(159, 29, TN_NAME, 27, t, 124, CASUAL, "700", stroke=t, sw=.6))
    dies(k, "0000", 105.6, 46.6, pitch=34.6)
    stack(k, "AF", 251.6, 48.8, w=18.6, gap=33.4)


@tn("Tennessee Arts Commission - Rainbow")
def arts_rainbow(k):
    k.face = "#f3f7fb"
    # five bands of one arc, brightest at the left and fading out at both ends
    edges = [((13, 102), (30, 55), (74, 0)), ((21, 114), (40, 62), (94, 0)), ((30, 124), (52, 70), (113, 0)), ((42, 131), (66, 76), (137, 0)),
             ((51, 138), (78, 82), (160, 0)), ((62, 145), (92, 88), (194, 0))]
    cols = ("#ee2f4a", "#f39a4a", "#f2e27a", "#6bb877", "#7583c8")
    for (a, b, c), (d, e, f), col in zip(edges, edges[1:], cols):
        k.add(path(f"M{a[0]} {a[1]} Q{b[0]} {b[1]} {c[0]} {c[1]} L{f[0]} {f[1]} Q{e[0]} {e[1]} {d[0]} {d[1]} Z", col))
    k.add(path("M58 146 L30 124 L44 100 L92 126 Z", k.lin([(0, "#f3f7fb", 0), (1, "#f3f7fb", .75)])),
          path("M110 0 L206 0 L170 30 L120 22 Z", k.lin([(0, "#f3f7fb", 0), (1, "#f3f7fb", .8)], x2=1, y2=0)),
          lab(87, 113, "Burton Callicott", 14, "#e6c21e", 70, BRUSH, "400"), boxes("#c5b8b0", x0=19.6, x1=253, y0=14.6, y1=119, h=21))
    k.add(lab(151.6, 37, "TENNESSEE", 30, "#2a4aa2", 158, HUMANIST, "700"))
    dies(k, "0", 133.6, 42.4, h=63)
    dies(k, "00", 218, 42.8, h=63)
    stack(k, "AT", 178.6, 43, w=20, gap=35)
    k.over(lab(150.6, 138.6, "art is...a rainbow", 24, "#e0303a", 153, "Optima," + HUMANIST, "400", style="italic"))


@tn("Tennessee Association of Realtors")
def realtors(k):
    wood, navy, w = "#b23a35", "#2c1f82", "#f4f5fa"
    k.face = k.lin([(0, "#ee8f2c"), (.4, "#f3b43a"), (.62, "#f6ea4e"), (1, "#f8f06a")], x2=1, y2=0)
    sun = "".join(poly([(256, 62), (256 + 330 * math.cos(math.radians(a)), 62 + 330 * math.sin(math.radians(a))),
                        (256 + 330 * math.cos(math.radians(a + 3)), 62 + 330 * math.sin(math.radians(a + 3)))], "#fffbd0", .55)
                  for a in range(-100, 80, 10))
    turf = k.lin([(0, "#6fa83a"), (.35, "#3a6b2c"), (1, "#14301c")])
    k.add(path("M40 0 L104 0 C150 30 190 60 220 104 C170 60 110 24 40 0 Z M0 20 C70 30 140 62 200 108 C130 70 60 48 0 44 Z M0 66 C60 66 120 84 "
               "170 112 L128 112 C90 92 40 82 0 84 Z", "#f9e84c", .85),
          path("M0 0 L36 0 C100 22 160 58 210 104 C150 52 80 24 0 14 Z", "#ef8a28", .45), sun,
          path("M0 108 C70 118 150 118 210 109 C244 104 274 104 300 107 L300 150 L0 150 Z", turf),
          # sign post in perspective: post, cross-beam, finial, hanging board
          path("M239 46.4 L276.6 37.4 L276.6 48 L239 56 Z", w), path("M276.2 37.4 L277.4 37.6 L277.4 48 L276.2 48 Z", INK),
          lab(256.6, 50.6, "SOLD", 8.6, "#ee2f3a", 22, SANS, "800", rotate=-12),
          path("M231 51 L237.6 51.4 L237.6 141 L231 140.6 Z", "#1c1013"), path("M225.6 51 L232.2 49.6 L232.2 141.6 L225.6 136 Z", wood),
          path("M225.6 51 L231 49 L237.4 51.4 L232.2 51.8 Z", "#d9705a"),
          circle(231.6, 45.6, 4.4, "#1c1013"), circle(230.8, 45, 4.2, wood), ellipse(229.4, 43, 1.4, .9, "#e8906a", rotate=-35),
          path("M233 65 L280 58 L285.6 59.2 L285.6 58 L238 66 Z", "#1c1013"),
          path("M217.8 60.4 L225.6 58.8 L225.6 66.4 L217.8 68 Z M232.2 57.4 L280 48.4 L280 58.4 L232.2 65.4 Z", wood),
          path("M280 48.4 L285.6 50 L285.6 59.2 L280 58.4 Z", "#1c1013"), curve("M232.4 58 L280 49", "#d9705a", .7),
          "".join(curve(f"M{x} {y} L{x} {y + 5}", "#8a6a4a", 1) + circle(x, y + 5, .9, "none", stroke="#6a4a3a", sw=.5) for x, y in ((242, 65), (273.6, 60))),
          path("M236.6 69.6 L280.4 63.8 L281 112 L236.6 110.4 Z", INK), path("M235.8 69 L279.6 63.4 L279.6 111 L235.8 109 Z", w),
          path("M242.6 71.4 L272.4 67.6 L272.4 99.6 L242.6 99.4 Z", navy), lab(257.6, 95.6, "R", 30, w, 19, SANS, "800"),
          lab(257.6, 106.4, "REALTOR", 5.8, navy, 30, FUTURA, "400"),
          boxes("#cfe0b0", x0=10, x1=258, y0=11.4, y1=116, w=29.6, h=20))
    k.add(lab(148.4, 34.4, "TENNESSEE", 30, "#1c4a30", 160, SLABB, "700"))
    dies(k, "0000", 69.6, 45.6, navy, pitch=35.8)
    stack(k, "TR", 33.8, 45.4, navy, w=18)
    k.over(lab(143.6, 132, "Celebrating Homeownership", 13, "#eef2ec", 149, "'Lucida Calligraphy','Apple Chancery'," + SCRIPT, "400", style="italic"))


@tn("Tennessee Nurses Foundation")
def nurses(k):
    red = "#f5303c"
    k.face = k.lin([(0, "#8a3f98"), (.2, "#c2509c"), (.45, "#e2789c"), (.65, "#ee9a80"), (.82, "#f8cc6e"), (1, "#fbe08a")])
    clouds = "".join(path(f"M{x} {y} q{w * .3:.0f} -{h} {w * .6:.0f} -{h * .4:.1f} q{w * .3:.0f} -{h * .5:.1f} {w * .4:.0f} {h * .7:.1f} "
                          f"q-{w * .5:.0f} {h * .7:.1f} -{w} {-h * .3 + .0:.1f} Z", c, o) for x, y, w, h, c, o in (
        (-10, 22, 80, 9, "#6a3a92", .5), (40, 48, 70, 8, "#7a3f98", .4), (120, 14, 90, 8, "#8a3a94", .4), (200, 30, 100, 9, "#7a3a90", .4),
        (230, 12, 80, 6, "#6a3088", .45), (150, 48, 90, 6, "#b0489a", .35), (10, 66, 80, 6, "#c0509a", .3), (200, 64, 110, 7, "#f2a8b0", .5),
        (90, 74, 100, 6, "#f4b0a8", .4), (0, 100, 90, 5, "#f8c0a0", .5), (170, 92, 130, 7, "#f9c890", .5), (60, 112, 120, 6, "#fbe0a0", .6),
        (210, 118, 90, 5, "#f29a70", .5), (0, 122, 70, 4, "#fbdc98", .6)))
    trees, x, i = "M-4 152 L-4 140", -4.0, 0
    crowns = ((18, 15, 10), (82, 13, 9), (122, 9, 10), (153, 20, 9), (287, 17, 7))
    while x < 304:
        x += 2.1 + .8 * math.sin(i * 1.9)
        lift = max([hh * math.sqrt(max(0, 1 - ((x - c) / ww) ** 2)) for c, ww, hh in crowns])
        trees += f" A1.7 1.7 0 0 1 {x:.1f} {143.4 - lift - .7 * math.sin(i * 2.7):.1f}"
        i += 1
    sh = "#1a0c14"
    lamp = ("M16 76 L54 76.4 L27 81.4 C27.4 88 31 91.6 38 92 C50 92 66 81 84 74.4 C74 82 62 91.6 50 97.4 C42 101.4 32 101.6 27 98.4 C20 93.4 17 85 16 76 Z")
    flame = "M72 41 C74 45 74 53 75 58 C76.4 50 77 42 78.6 35 C81.6 44 83.6 54 83.4 61 C83.4 68 81 72.4 77 72.4 C72.4 72.4 70 68 70.4 61 C70.8 54 71.6 48 72 41 Z"
    k.add(clouds, path(trees + " L306 152 Z", "#1a0f12"),
          g(path(lamp, sh) + path(flame, sh), 1.2, 1.5), path(lamp, red), path(flame, red),
          boxes("#cbb9cc", x0=10.4, x1=254, y0=10.6, y1=111, w=29.4, h=20))
    k.add(lab(148, 30.6, "TENNESSEE", 27, "#120a14", 152, "Tahoma,Verdana," + SANS, "400"))
    dies(k, "0000", 127, 39.6, pitch=35.6)
    stack(k, "NF", 99.6, 41)
    for d, c in ((1, "#1d0f2a"), (0, "#7a3d9e")):
        k.over(lab(150 + d, 124.4 + d, "Nurses Change Lives", 17.4, c, 170, "'Cooper Black','Bookman Old Style'," + SLABB, "900", style="italic"))


@tn("Tennessee Sheriffs' Association")
def sheriffs(k):
    gr, gold, w = "#23724c", "#b07f35", "#f3f6f7"
    k.face = "#edf1f3"
    cx, cy = 51, 76

    def pt(r, a):
        return cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))

    points = [pt(35.6 if i % 2 == 0 else 15.6, -90 + 36 * i) for i in range(10)]
    laurel = "".join(path(f"M{x:.1f} {y:.1f} l-3.6 -3.4 l0 3 l3.6 3.6 l3.4 -3.6 l0 -3 Z", w) for x, y in
                     ((23.6, 78), (24, 83), (25.2, 88), (27.6, 93), (31, 97.6)))
    k.add(circle(cx, cy, 32.2, gr), circle(cx, cy, 25.8, w),
          laurel, g(laurel, 2 * cx, 0, -1, 1),
          "".join(circle(*pt(36.6, -90 + 72 * i), 2.5, gr) for i in range(5)),
          poly(points, gold, stroke=gr, sw=2.6), poly(points, gold, stroke="#e6d6b4", sw=.7),
          # the lettered bands cross in front of the star
          "".join(path("M{:.1f} {:.1f} A29 29 0 0 {} {:.1f} {:.1f}".format(*pt(29, a0), sweep, *pt(29, a1)), "none", stroke=gr, sw=6.6)
                  for a0, a1, sweep in ((-154, -26, 1), (122, 58, 0))),
          arc_text(cx, cy, 27.2, "TENNESSEE SHERIFFS'", -149, -31, 5, w, SANS, "700"),
          arc_text(cx, cy, 30.8, "ASSOCIATION", 116, 64, 5, w, SANS, "700", True),
          circle(cx, cy, 13, gr), circle(cx, cy, 10.4, "#f6efe0"),
          # agriculture and commerce, as on the state seal's two halves
          path("M43.6 72 C46 68.6 50 68.6 52 71.6 C54 68.6 57 68.6 58.6 72 Z", gold), rect(42, 74.4, 18, 1, gold),
          path("M45 80.4 L57 80.4 L55.4 83 L46.6 83 Z M50.6 80 L50.6 76.6 L54.6 79.6 Z", gold),
          boxes(tr=False, x0=16.6, x1=252.6, y0=9, y1=116), year("14", INK, 253, 9, 30.4, 21, "400", size=19, stroke=GREY))
    k.add(lab(150, 23.6, "TENNESSEE", 22.6, gr, 162, "Rockwell," + SERIF, "700"),
          lab(149, 35, "Leadership in Law Enforcement", 8.4, gold, 189, HUMANIST, "700", style="italic"))
    dies(k, "0000", 139, 47, pitch=35.2)
    stack(k, "SA", 103, 48.6, w=17.6, gap=35.4)
    k.over(lab(151, 142, "SHERIFFS' ASSOCIATION", 17.6, gr, 159, OLDSERIF, "700"))


@tn("Tennessee Titans")
def titans(k):
    navy, sil, blue, red, w = "#0e1f47", "#a7acb6", "#3f86d2", "#d02a38", "#f2f5fa"
    k.face = navy
    k.add(path("M254 0 L300 0 L300 55 Z M241 0 L248 0 L300 61 L300 67 Z", sil), path("M0 98 L0 150 L48 150 Z M0 88 L59 150 L53 150 L0 94 Z", sil),
          # a round shield trailing flames, with the flag's three stars and a plain T
          path("M60 51.6 C54 48 48 47 44 48.6 C40 43.6 33 43.4 28.4 46.4 C22 40.6 12 39.4 4.6 42 C11 45 14 50 14.8 56 C16 64 21 68 30 71.4 "
               "C29.6 80 35 86 42 89 Z", navy, stroke=w, sw=1.6, join="round"),
          circle(60.6, 75, 24.4, navy, stroke=w, sw=1.6),
          path("M61 53.4 C56 52.6 53 54.4 49 54.4 C43 54 40 51 38 47.4 C39.6 53 41 56.4 44 58.4 C36 56 26 57.6 18 48 C21 56 27 61.6 34 62.4 C30 63.6 25 "
               "63.4 21.6 62.6 C28 67.6 37 69 37 78 C36.6 80.4 35 81 33.4 81 C38 86 43 88.6 48 88 L64 54 Z", blue),
          path("M14 44 C20 45 25 49 31 53.6 C25 54.4 19 51 14 44 Z M32 46.6 C38 47.4 41 50.6 45.6 52.6 C40 53.4 35 51 32 46.6 Z M18.6 60 C24 65.6 32 65.4 35 "
               "71 C27 69.6 20.4 67 18.6 60 Z", red),
          circle(60.6, 75, 20.4, blue), circle(60, 74.6, 19.6, navy, stroke=w, sw=1.8),
          star(60, 62.6, 3.8, red), star(48.6, 81.4, 3.8, red, rot=-82), star(71.4, 81.4, 3.8, red, rot=-98),
          path("M48.6 68.6 L71.4 68.6 L71.4 73.6 L63.4 73.6 L63.4 90 L56.6 90 L56.6 73.6 L48.6 73.6 Z", w), path("M60 73.6 L63.4 73.6 L63.4 90 L60 90 Z", sil),
          boxes("#1f2f52", x0=14.4, x1=254.6, y0=7.6, y1=119.4, w=31.4, h=23.4),
          line(55, 127.6, 95, 127.6, sil, 1, cap="butt"), line(206, 127.6, 243, 127.6, sil, 1, cap="butt"))
    k.add(lab(150.6, 29.6, "TENNESSEE", 28, sil, 167, GEO, "900"))
    dies(k, "00", 103.6, 41.6, w, h=66, pitch=35.6)
    dies(k, "00", 205, 41.6, w, h=66, pitch=35.8)
    stack(k, "TT", 174.6, 44.4, w, w=18.8, h=27.6, gap=34)
    k.over(lab(150.6, 139.6, "TITANS", 31, sil, 99, SLABB, "800"))


def _walking_horse(c="#0d0c12", hi="#aeb2bc"):
    """A Tennessee Walking Horse in the running walk: head up, near foreleg lifted, hind foot reaching back."""
    return (
        path("M80.4 30.2 C81.2 32 81.4 33.4 81.4 35 C82 33 83 31.6 83.4 31.4 C83.8 33.6 83.6 36 84 38 C85.6 40 86.4 42.4 86.8 44.4 C87.8 48 89.6 50.6 90 "
             "52.6 C90.4 55.4 88.6 58 86.4 57.8 C84 57.6 82.8 55.6 81 54.2 C81 58.6 81.6 63 82.8 66 C84.6 69 85 73 84.8 76.4 L84.6 80.2 C88 81.8 91 82.2 "
             "93 81.6 C95 82.2 95.8 84 95.4 86.6 C94.4 90.4 94 95 93.8 99 C92.8 101 91.8 102.6 91 104.4 C89.8 106.4 88.4 108.8 86.8 108.8 C84.8 108.6 "
             "83.8 106.4 84.2 103.8 C85.4 101.6 87.8 100.8 89.6 99.4 C90.6 96 90.8 92 90.4 88 C86 88.4 82 89 79 88.8 L77 87.8 C74 88.6 72 88.6 70.8 90 C69 "
             "94 68.2 98.4 68.2 103 C68.2 108 67.4 112 67.6 116 C67.8 119 67.8 121 68.4 123 C70 125 70.8 127.8 70.6 130 L67.4 130 C65.8 128.8 65.4 127.8 65 "
             "126.4 C64.4 128.4 62 128 61 126.4 C60.8 124.6 61.8 122.8 61.4 121 C60 117 57.4 113.6 54.6 110 C55.2 105.4 54.8 101 53.2 98 C50 94 47 91.6 "
             "44.8 89.4 C42 92 39 94 36.6 95.6 C34 99 31.6 102 30 104.8 C28 109 26.6 112 25 114.8 C23.4 116 22.2 117 21.6 119 C21 120.6 19 121 17.6 120.2 "
             "C16.4 119 17 116 18.6 115 C20.6 114.4 22 112.8 22.8 110.6 C25 106 26 101.4 28.6 97 C31 90 34 82 37 75 C39 69 42 65.6 47 66 L57.6 65.4 "
             "C58 62.6 59 60.6 58.2 58.6 C60 58.4 59.2 56 59.4 54.4 C61.4 53.6 60.6 51 61 49.4 C62.8 48.6 62.4 46.4 63.6 45 C65.6 44 66 42 68 40.6 C70 38 "
             "73 37.4 76 35.6 C78 34.4 79.6 32.6 80.4 30.2 Z M59.2 92.6 C60 97 60.6 103 60.2 109 C60.4 111.4 61.8 114.4 63.6 117.6 C63.6 109 63 100 62.4 "
             "92.6 Z", c).replace("<path", '<path fill-rule="evenodd"', 1) +
        # high-set flowing tail
        path("M48 66.4 C45 62.4 40.4 62.6 38 66 C36.4 69.6 34 72.4 30.4 74.6 L33 74.8 C29.6 77 29.4 81 28.8 85 C28 88 26.6 89.4 25.4 90.4 L27.6 90.6 C27 92.4 "
             "25 93.4 22 93.8 C18.4 94.2 16 96 15 98.4 L17.2 98.2 C16.6 100.6 14 102.6 10.6 103.8 C14 104 17.4 104.8 19 103 C20.4 101 21.4 99.4 23 98.6 C26 "
             "97 29 98 32 94 C36 88 38 80 41 73 Z", c) +
        # highlights along the muscles
        curve("M51.4 67.6 C49.6 72 46.4 77 45.8 82 C45.4 85 44 87.6 42.6 89 M43.4 71 C43.4 77 41.4 82 41.8 87 M75 55.6 C74.4 61 75.6 68 75.4 74 C75 76 73.4 77 "
              "73.2 78 M71.4 67.6 C72.4 70 73.4 72 74.4 74 M81.6 85 C82 83 83 81.6 84.8 80.8 M64.6 82.6 L67 85.4 M91 82.6 C92.6 82.6 94 83.8 94.2 86 M91.6 "
              "98.6 L93 98.2 M85.6 105.6 L88.2 102.6 M19 118.6 L20.6 116.4", hi, .55) +
        curve("M73 42 C71.6 43.6 70.6 45 70.2 47 M66 47 C65 49 64.6 51 64.4 53 M81.6 38.6 L81.8 40.6 M86.8 54.4 L88 54 M85 51 C86 51.6 87 51.6 88 51", hi, .5) +
        ellipse(82.4, 43.2, 1, .7, hi, rotate=30) + ellipse(82.5, 43.2, .5, .45, c))


@tn("Tennessee Walking Horse")
def walking_horse(k):
    gr = "#2a7f45"
    k.face = "#eef2f8"
    k.add(ellipse(42, 122, 44, 7, "#d6dfd8", .8), _walking_horse(), boxes("#cfd6dd", bl=False, x0=20.6, x1=254, y0=12, y1=118, w=30))
    k.add(lab(153, 33, TN_NAME, 30.6, gr, 140, "'Bodoni 72','Bodoni MT','Bauer Bodoni'," + OLDSERIF, "700", stroke=gr, sw=1.3))
    dies(k, "00", 115, 43, pitch=35)
    dies(k, "00", 217.6, 43, pitch=35)
    stack(k, "WH", 185, 42.6, w=20.6)
    k.over(*(lab(x, 139, t, 27, gr, wd, "'Bodoni 72','Bodoni MT','Bauer Bodoni'," + OLDSERIF, "700", stroke=gr, sw=1.3)
             for x, t, wd in ((114.6, "Walking", 87), (199.6, "Horse", 62))))


def _bamboo(x, top, bottom, w, lean, fill, dark):
    """One jointed cane, drawn from the foot up."""
    out, n = "", max(2, int((bottom - top) / 26))
    for i in range(n):
        y0, y1 = top + (bottom - top) * i / n, top + (bottom - top) * (i + 1) / n
        a, b = x + lean * (bottom - y0) / 100, x + lean * (bottom - y1) / 100
        out += path(f"M{a - w * .46:.1f} {y0 + .8:.1f} C{(a + b) / 2 - w * .36:.1f} {(y0 + y1) / 2:.1f} {b - w * .4:.1f} {y1 - 3:.1f} {b - w * .56:.1f} {y1:.1f} "
                    f"L{b + w * .56:.1f} {y1:.1f} C{b + w * .4:.1f} {y1 - 3:.1f} {(a + b) / 2 + w * .36:.1f} {(y0 + y1) / 2:.1f} {a + w * .46:.1f} {y0 + .8:.1f} Z", fill)
        out += line(round(b - w * .5, 1), y1, round(b + w * .5, 1), y1, dark, .9) + line(round(a + w * .18, 1), y0 + 3, round(b + w * .2, 1), y1 - 3, dark, w * .16, .35)
    return out


def _tiger():
    """A tiger's head and shoulders, facing us with its head a touch tilted."""
    org, deep, w, cr, b = "#d9853a", "#a9581f", "#fbf8f2", "#e9dcc8", "#1c1512"

    def s(*a, c=b, o=None):
        return blade(*a, c, o)

    return (
        # shoulders and chest
        path("M-2 152 L-2 112 C6 104 14 100 24 100 C40 104 70 112 96 110 C100 122 103 136 106 152 Z", org) +
        path("M12 104 C26 108 40 112 50 118 C60 124 78 122 90 114 C96 124 98 138 100 152 L44 152 C40 138 30 122 12 104 Z", cr) +
        path("M52 116 C58 124 74 126 84 118 C88 128 86 142 84 152 L62 152 C60 140 54 128 52 116 Z", w) +
        "".join(s(*a) for a in ((2, 116, 14, 116, 26, 128, 1.8), (0, 126, 12, 126, 22, 140, 2), (8, 107, 24, 110, 40, 124, 1.8), (16, 103, 34, 108, 50, 122, 1.5),
                                (0, 138, 8, 138, 14, 150, 2), (28, 126, 38, 132, 44, 146, 1.8), (22, 140, 30, 144, 34, 152, 1.6), (48, 124, 56, 132, 60, 146, 1.5),
                                (90, 116, 82, 122, 78, 132, 1.5), (97, 122, 88, 130, 84, 142, 1.7), (101, 134, 94, 140, 90, 151, 1.6), (62, 128, 66, 136, 68, 146, 1),
                                (0, 108, 8, 106, 14, 110, 1.2))) +
        # ears
        path("M22 53 C22 45 28 42.4 34 43.4 C39 44.6 42 47 43 50 L33 63 L28 65 C24 61 22 57 22 53 Z", cr, stroke="#7a5236", sw=.6) +
        path("M25.6 53 C26 48 30 46 34 47 C38 48.4 39 50 39 52 L31 60 C27.6 59 25.6 56 25.6 53 Z", "#9b8a80") + path("M28 55 C30 51 34 50.6 37 52 L31 60 Z", "#4a2f24") +
        path("M80 46 C84 40 90 37.4 94.6 38.4 C99 40.6 99.4 47 98 52 C97 55 95.4 57 94 59 Z", cr, stroke="#7a5236", sw=.6) +
        path("M84 46.6 C87 42.4 91 40.8 94 41.8 C97 44 96.6 49 94.4 54 Z", "#a3948a") +
        # white ruff, then the orange mask
        path("M31 60 C25 72 15 88 11 102 C24 112 42 117 56 119 L82 119 C95 113 104 99 104.6 83 C104.4 73 100 64 95 57 Z", w) +
        path("M31 60 C25 72 15 88 11 102 C20 106 28 108 36 110 C26 98 25 80 33 62 Z", cr) +
        path("M31 62 C34 51 45 43.6 59 42.8 C74 42 87 46.6 94 56 C97 62 95.6 70 92.6 76 C90 84 86 90 83 96 L50 96 C45 90 39 84 35 78 C31.4 73 30 67 31 62 Z", org) +
        path("M55 64 C56 56 74 54.6 76 62 C75.6 70 78.4 80 79 88 L57.4 88.6 C56.6 80 58.6 72 55 64 Z", "#c26f2c", .85) +
        path("M60.4 71 C63 65.6 69.6 65 72.4 69.6 C73.4 76 75.4 82 76 87.4 L60 88 C60 82 61 76 60.4 71 Z", deep, .75) +
        path("M63 78 C65 74.6 69 74.4 70.8 77 C71.8 81 73 84 73.4 86.6 L62 87 C62 84 62.8 81 63 78 Z", "#7a3d15", .55) +
        # white brow patches and cheeks
        path("M43.6 65 C43 58 47.6 52 54.6 51.4 C56.6 54 53 58 54 62 C54.4 65 56 67 57.4 70 C53 66 48.6 64.6 43.6 65 Z", w) +
        path("M74 63.4 C76 60 73.6 55 71.6 51.6 C79 51.4 85.6 56.4 86.4 63 C82 61.4 77.6 62.8 74 68 Z", w) +
        path("M41 71 C37.4 78 40 88 48.4 94.6 C53 92 52.6 84 50 77 C47 75 44 73.4 41 71 Z M88.6 69.6 C92.6 76 91.4 86 84 94 C80 91 79.6 84 82 76.6 C84.6 75 86.8 72.6 "
             "88.6 69.6 Z", w) +
        # stripes: crown, brow, cheeks, ruff
        "".join(s(*a) for a in (
            (60, 54.6, 62, 58, 61, 62, .7), (68.4, 53.8, 67.4, 57.6, 68.6, 61.4, .7), (58, 60.6, 56.6, 63, 57.6, 66, .8), (72.4, 59.6, 74, 62, 73.2, 65, .8),
            (57, 47.8, 60, 49.4, 62, 52.4, .8), (72, 47.4, 69, 49, 67, 52, .8), (38, 55, 41, 50, 45, 47.6, 1.1), (93, 58, 90, 52, 86, 49, 1),
            (39.4, 82, 42, 83.4, 46.6, 81, 1), (90.6, 82, 87, 83, 83, 80.4, 1), (45, 97, 40, 92, 38, 86, 1.4), (90, 95.4, 94, 90, 95, 84, 1.4),
            (48, 47.6, 60, 43.2, 72, 46.6, 1.2), (52, 51, 62, 46.4, 74, 50.6, 1), (56, 54.6, 64, 50.4, 72, 54.6, .9), (44, 49.4, 50, 45.4, 56, 44.8, .9),
            (76, 45.4, 82, 47.4, 87, 51.6, 1), (62.6, 58, 60, 56.4, 57, 58.6, .8), (66.6, 57, 69.6, 56, 72, 58.6, .8), (64, 47.4, 64.6, 50, 64.4, 54, .8),
            (39, 63.6, 41, 56, 46, 51.6, 1.6), (44.6, 63.4, 46, 58, 52.4, 53.6, 1.5), (47, 62.6, 47.4, 60, 50.4, 58.6, 1.3), (91, 61, 87, 54.6, 82, 51.6, 1.6),
            (86, 62, 83.6, 57, 78, 53.4, 1.4), (84.6, 62, 82, 60, 79.6, 59, 1.2),
            (36.6, 66, 33, 80, 45, 93, 2.4), (31.6, 66, 28, 78, 34.6, 90, 1.6), (41.4, 77.6, 45, 78.4, 48, 76.4, 1), (42, 90, 45.4, 86, 50, 83, 1.6),
            (47, 92.6, 48.6, 88, 52, 85.6, 1.2), (43.6, 72.4, 45.6, 72.6, 47.6, 74, .9), (26, 84, 31, 94, 44, 99, 2), (23, 92, 28, 100, 38, 105, 1.6), (19, 98, 24, 104, 32, 108, 1.2),
            (90.4, 64, 97, 76, 88, 90, 2.4), (95.4, 61, 103, 74, 96, 90, 1.8), (88.6, 77, 85, 78.6, 83, 76.8, 1), (89, 88.6, 85.6, 86, 82.4, 83.4, 1.5), (100.6, 76, 102.4, 88, 95, 100, 1.4),
            (96, 93, 92, 99, 86, 102, 1.8), (99, 99, 94, 105, 88, 108, 1.4), (46.6, 104, 50, 109, 54, 110.6, 1.6), (88, 103, 85, 108, 81, 110, 1.6))) +
        # eyes, heavily lined
        path("M42.6 67.4 C46 65.4 53 65.6 58 73.4 L55.6 76 C52 75.4 45.6 73.4 42.6 67.4 Z M73.6 74.4 C73.4 67 78 62.6 87 63.6 C85.6 70 81 73 75 73.4 Z", b) +
        path("M44.6 72 C48 75.2 52 76 54.6 75.6 C51 78 46.6 76 44.6 72 Z M76.4 75 C80 74.6 84 72.4 85.6 69.6 C85.4 74 80.6 77 76.4 75 Z", w) +
        path("M46.6 69 C49 67.4 52.6 68.4 55.4 72.4 C52 73.4 48.4 72.2 46.6 69 Z M75.8 70.6 C77.4 66.6 80.6 65 84.6 65.6 C83.4 69.2 80 71.4 75.8 70.6 Z", "#d99a2c") +
        circle(51, 70.4, 1.35, "#0c0806") + circle(80.2, 68, 1.35, "#0c0806") + circle(51.6, 69.8, .45, "#fff") + circle(80.8, 67.4, .45, "#fff") +
        # muzzle, nose, mouth, chin
        path("M55.6 105 C59 101.4 64 101.4 68 101.6 C74 101.4 78 102 81 105.4 C80.4 113 75 117.6 68.4 117.8 C61.4 117.6 56 112.6 55.6 105 Z", w, stroke="#c9bfb4", sw=.5) +
        path("M49 97 C52 91 58 88.4 64 91.6 L68 97 L72 91.6 C78 88.4 85 90.6 88 96 C88 102 81.6 105.8 75 104.4 L68.2 101.4 L61.6 104.8 C55 106 49 102.6 49 97 Z", w) +
        curve("M68.2 97 L68.2 101 C66 104.6 61 105.8 56 104.4 M68.2 101 C71 104.4 76 105.4 81.4 103.8", b, 1.3) +
        path("M62 104.6 C66 102.4 71 102.4 75 104.2 C72 106 65 106.2 62 104.6 Z", b) +
        path("M57.6 88 C62 85 73 84.8 77.6 87.6 C77.4 91.4 73.6 93.6 71.4 96.4 C70 97.6 66.4 97.6 65.2 96.4 C63 93.8 58 92 57.6 88 Z", b) +
        path("M59.6 87.6 C63 85.6 72 85.4 75.4 87.2 C74 90 70.6 91.8 70 95.4 L66.6 95.4 C66 92 61.6 90.4 59.6 87.6 Z", "#d98478") +
        ellipse(63.4, 91.2, 1.6, .9, b, rotate=35) + ellipse(72.8, 90.8, 1.6, .9, b, rotate=-35) +
        "".join(circle(x, y, .45, b) for x, y in ((53, 95), (56, 94.4), (59, 95), (54, 98), (57, 97.8), (60, 98.4), (56, 101), (59, 101.2), (84, 94.6), (81, 94), (78, 94.8), (83, 97.6),
                                                  (80, 97.4), (77, 98), (81, 100.6), (78, 101))) +
        curve("M54 97 C44 97 34 101 25 108 M54 100 C46 102 38 107 32 114 M56 102 C50 105 45 111 42 117 M83 96.6 C92 96 100 98 108 103 M83 99.6 C91 101 97 105 102 111 M81 102 "
              "C86 105 90 110 92 116", "#ffffff", .45))


@tn("Tennessee Tiger Haven")
def tiger_haven(k):
    org, b = "#f68a1f", "#241410"
    k.face = "#fdfefb"
    wash = "".join(rect(x, 0, w, 150, "#dfeccb", opacity=o) for x, w, o in ((0, 26, .6), (34, 14, .35), (60, 10, .3), (122, 10, .15), (150, 14, .2), (176, 12, .3),
                                                                       (198, 26, .4), (224, 42, .4), (240, 60, .4)))
    leaves = "".join(blade(*a, c, .9) for a, c in (
        ((228, 6, 212, 14, 192, 22, 2), "#8fae5c"), ((226, 10, 206, 26, 186, 34, 2.4), "#a8c06a"), ((228, 14, 204, 34, 162, 54, 3), "#7fa05a"), ((214, 26, 198, 40, 188, 58, 2.6), "#9ab866"),
        ((226, 48, 214, 62, 202, 86, 3), "#6d9458"), ((228, 50, 222, 72, 216, 94, 2.8), "#86a85a"), ((230, 48, 238, 66, 240, 86, 2.6), "#a3bd6c"), ((230, 46, 246, 52, 256, 66, 2.4), "#7fa05a"),
        ((264, 6, 256, 20, 246, 40, 2.6), "#7a9c58"), ((264, 6, 262, 24, 262, 42, 2.6), "#96b462"), ((266, 6, 276, 16, 282, 32, 2.4), "#6d9458"), ((262, 4, 250, 10, 238, 24, 2.2), "#a8c06a"),
        ((288, 20, 280, 34, 274, 46, 2.4), "#86a85a"), ((292, 20, 298, 32, 300, 44, 2.2), "#7a9c58"),
        ((300, 52, 276, 50, 256, 56, 2.4), "#7fa05a"), ((300, 62, 276, 62, 254, 58, 2.2), "#9ab866"), ((250, 74, 238, 88, 230, 106, 2.6), "#7a9c58"), ((252, 72, 250, 92, 246, 112, 2.4), "#a3bd6c"),
        ((298, 74, 274, 78, 252, 82, 2.4), "#6d9458"), ((300, 88, 276, 86, 252, 84, 2.2), "#96b462"), ((228, 92, 210, 98, 184, 100, 2.4), "#86a85a"), ((214, 100, 200, 104, 176, 102, 2), "#a8c06a"),
        ((214, 100, 222, 106, 230, 120, 2.2), "#7fa05a"), ((300, 106, 284, 114, 272, 130, 2.4), "#7a9c58"), ((300, 118, 290, 126, 284, 140, 2.2), "#96b462"),
        ((30, 4, 18, 16, 10, 34, 2.4), "#86a85a"), ((32, 4, 28, 20, 24, 38, 2.2), "#a3bd6c"), ((36, 4, 46, 16, 48, 32, 2.2), "#7a9c58"), ((62, 6, 72, 12, 86, 14, 2), "#96b462"),
        ((60, 8, 66, 22, 74, 34, 2.2), "#7fa05a"), ((58, 6, 52, 20, 42, 32, 2), "#a8c06a"), ((36, 40, 20, 38, 6, 42, 2), "#86a85a"), ((26, 62, 16, 66, 4, 78, 2.2), "#7a9c58"),
        ((18, 86, 10, 80, 2, 82, 2), "#96b462"), ((60, 34, 48, 38, 38, 46, 1.8), "#7fa05a")))
    stems = curve("M232 0 C224 24 214 44 206 60 M228 90 C218 96 206 100 190 101 M262 0 C260 40 256 70 246 96 M62 4 L44 40", "#8fa568", .8)
    k.add(wash, _bamboo(231, -4, 154, 6, 3, "#b9c98a", "#6b7a44"), _bamboo(262, -4, 154, 5, 5, "#c6d49a", "#7a8a50"), _bamboo(276, -4, 154, 6.6, 14, "#a9ba72", "#5f6e3c"),
          _bamboo(20, -4, 100, 4.6, 3, "#c6d49a", "#7a8a50"), _bamboo(50, -4, 60, 4, 4, "#d0dcaa", "#8a9a60"), stems, leaves, _tiger(),
          boxes("#6c7466", bl=False, x0=17.6, y0=11.4, y1=116.4, w=30.6))
    k.add(lab(151, 38, "TENNESSEE", 25.6, org, 152, "'Trebuchet MS','Lucida Grande'," + SANS, "700", stroke=b, sw=1.5))
    dies(k, "0000", 117, 45, h=58.6, w=25.4, pitch=33)
    paws = "".join(g(ellipse(0, .6, 1.5, 1.2, b) + "".join(circle(x, y, .55, b) for x, y in ((-1.7, -.8), (-.6, -1.6), (.7, -1.6), (1.8, -.8))), x, y, rotate=r) for x, y, r in (
        (99, 127, 70), (106, 131.4, 95), (114, 128.8, 75), (122, 131.4, 95), (128.6, 127, 75), (136, 130, 95), (142.6, 126.4, 75)))
    k.over(lab(92.4, 129, "T", 25, org, 19, HEAVY, "900", stroke=b, sw=1.6), lab(122.6, 121.8, "iger", 18.6, org, 44, HEAVY, "900", stroke=b, sw=1.6),
           lab(156.6, 129, "H", 25, org, 19.6, HEAVY, "900", stroke=b, sw=1.6), lab(195.6, 121.8, "aven", 18.6, org, 58, HEAVY, "900", stroke=b, sw=1.6), paws,
           lab(196.4, 131, "A SAFE PLACE FOR BIG CATS", 5.2, "#5aa02c", 57, CONDENSED, "800", stroke="#1c3a10", sw=.5))


def _brook_trout(k):
    """A brook trout running the width of the plate, nose to the right."""
    body = k.lin([(0, "#1d2320"), (.35, "#38432c"), (.55, "#4a4a2c"), (.68, "#a43a26"), (.84, "#d9402c"), (1, "#e8755a")])
    red, dk = k.lin([(0, "#8e2a22"), (1, "#d63c2e")]), "#1a1414"
    fin = k.lin([(0, "#7a4a22"), (1, "#8e2c20")])

    def ray(x0, y0, pts, c="#e87058"):
        return "".join(line(x0 + i * .9, y0, x, y, c, .5, .7) for i, (x, y) in enumerate(pts))

    spots = ""
    for i in range(150):
        x = 78 + 176 * ((i * .618034) % 1)
        top, bot = 58 - 6 * math.sin((x - 70) / 190 * 3.14), 84
        y = top + (bot - top) * ((i * .754878) % 1)
        spots += ellipse(round(x, 1), round(y, 1), 1.3 + (i % 3) * .3, .9, "#b9b45c" if y < 74 else "#e8b052", .75)
    halos = "".join(circle(x, y, 1.9, "#c8332a", stroke="#8fb0dc", sw=.7) for x, y in (
        (80, 76), (90, 74), (100, 79), (112, 74), (122, 80), (146, 78), (152, 70), (180, 76), (186, 82), (214, 74), (220, 82), (246, 78)))
    return (
        # fins
        path("M132 51 C134 38 144 25 154 19 C166 24 180 36 192 47 Z", fin, stroke=dk, sw=.6) +
        "".join(curve(f"M{138 + i * 6.4:.1f} {49 - i * .5:.1f} L{147 + i * 5.2:.1f} {29 - 3 * math.sin(i * .5) + max(0, i - 3) * 3.4:.1f}", "#2e160e", .7) for i in range(8)) +
        path("M72 88 C72 100 71 112 72.6 121.6 C78 122 84 120 88 116 C94 110 102 104 111 101 Z", red, stroke=dk, sw=.5) +
        path("M72.6 121.6 C84 121.6 92 110 111 101 L107 101 C96 106 84 118 73.6 119.6 Z", "#f6ecd8") +
        path("M146 103 C140 108 138 116 139.6 124 C142 128 147 126 150 124 C156 116 164 110 172 104 Z", red, stroke=dk, sw=.5) +
        path("M139.6 124 C142 128 147 126 150 124 C156 116 164 110 172 104 L168 104 C160 110 152 120 146 124 Z", "#f6ecd8") +
        path("M222 100 C214 105 211 112 213.4 116.4 C218 118.6 224 115.6 229 112.6 C236 109 242 104 248 98 Z", red, stroke=dk, sw=.5) +
        path("M213.4 116.4 C218 118.6 224 115.6 229 112.6 C236 109 242 104 248 98 L244 99 C238 104 226 112 216 115.6 Z", "#f6ecd8") +
        ray(76, 92, [(76, 116), (80, 114), (85, 111), (90, 107), (95, 104)]) + ray(150, 106, [(142, 120), (146, 118), (151, 113), (157, 109)]) +
        ray(228, 101, [(216, 112), (221, 111), (227, 108), (233, 105)]) +
        # tail
        path("M5.6 47 C5 45 7 44.6 10 44.8 C24 47 40 51 56 56 L56 86 C40 90 24 97 9 105 C6.6 104.6 6 102 6.4 99 C8.6 90 9.4 80 8.6 70 C8 62 6.6 54 5.6 47 Z",
             k.lin([(0, "#5a1f1c"), (1, "#7e2a20")]), stroke=dk, sw=.7) +
        "".join(curve(f"M54 {59 + i * 3.1:.1f} C38 {58 + i * 3.4:.1f} 24 {52 + i * 5:.1f} {11 - abs(i - 4) * .5:.1f} {49.6 + i * 6.3:.1f}", "#a8483a" if i % 2 else "#2a1010", .8)
                for i in range(9)) +
        # body
        path("M46 53.6 C62 57 80 58 96 57 C112 55.6 126 52 142 48 C166 43 200 45 230 53 C256 58 276 63 288.6 69.6 C291 71 291 73.4 288.6 74 C284 75.4 279 76.6 276 "
             "79 C282 80 289 79 293.6 77 C295 80 292 84 287 87.6 C280 92.4 270 95.6 260 97.6 C238 102.6 200 106 166 105.4 C134 104.6 104 101 84 94.4 C70 90 58 "
             "87.4 46 88 Z", body, stroke=dk, sw=.8) +
        path("M84 94.4 C104 101 134 104.6 166 105.4 C200 106 238 102.6 260 97.6 C236 98 200 100 166 99.4 C134 99 108 97 84 94.4 Z", "#f7d9c4", .9) +
        path("M60 62 C100 66 130 60 160 58 C200 56 230 62 252 66 C224 66 196 64 164 66 C130 69 96 72 60 68 Z", "#7a8c86", .22) +
        "".join(curve(f"M{84 + i * 9} {58 - 7 * math.sin(i * .17):.1f} q4 2.4 7 .4 q-2 4 3 4.6", "#0f1410", .9, .8) for i in range(17)) + spots + halos +
        # head: gill cover, jaw, eye
        path("M250 57 C264 60 280 65 288.6 69.6 C291 71 291 73.4 288.6 74 C284 75.4 279 76.6 276 79 C282 80 289 79 293.6 77 C295 80 292 84 287 87.6 C280 92.4 270 95.6 "
             "260 97.6 C253 92 249 82 249 72 C249 66 249 61 250 57 Z", k.lin([(0, "#262a24"), (.45, "#5d6440"), (.7, "#a89a68"), (1, "#e9e0cc")])) +
        path("M276 79 C282 80 289 79 293.6 77 C295 80 292 84 287 87.6 C280 92.4 270 95.6 260 97.6 C266 92 274 90 280 86 C277 84 272 82 268 82 Z", "#e6e2dc", stroke=dk, sw=.5) +
        path("M290.6 72.8 C284 75 278 76 268 81.6 C276 80.6 284 79.6 293 77.4 C292 76 291 74.6 290.6 72.8 Z", "#6a2a26") +
        curve("M252 60 C247 70 250 86 260 97 M266 82 C260 86 258 92 260 97 M256 66 C254 74 256 82 261 88", dk, .9) +
        curve("M268 81.6 C276 77 284 75.4 290.6 73", dk, 1) +
        circle(270, 69.8, 3.4, "#c9a24a", stroke=dk, sw=.8) + circle(270.2, 69.8, 1.9, "#0b0b0b") + circle(271, 69, .6, "#ffffff"))


@tn("Trout Unlimited")
def trout_unlimited(k):
    gr, navy, w = "#4ab45c", "#22306e", "#f2f6fb"
    k.face = k.lin([(0, "#1f5aa6"), (.45, "#3186cc"), (.75, "#2766ae"), (1, "#1c3b7c")])
    head = lab(149.6, 32, "TENNESSEE", 30, gr, 155, HUMANIST, "400", stroke=w, sw=1.3)
    k.add(_brook_trout(k), head,
          # sponsor panel: a leaping trout over the river
          rect(39, 46, 37.4, 54, w),
          path("M41.6 76 C45 73.4 48 73.4 51 75 C54 76.6 57 73.6 61 74 C65 76.6 69 73 73.4 75.6 L73.4 81 L41.6 81 Z", navy),
          path("M52.6 81 C48 75 46.6 67 49 61 C51 55 58 50.4 65 49.8 C68 49.8 71 51.6 70.6 53 C68 56.6 64 58.6 61 60 L60 63.4 L57.4 61.4 C54 63 52.6 65 53 68 "
               "L58.6 68 C56.4 71 56.4 73 57.4 75.6 C56 76.6 54.6 78.6 52.6 81 Z", w, stroke=gr, sw=.9, join="round"),
          path("M50 59 L49.4 54.6 L54.6 54.4 Z", w, stroke=gr, sw=.8, join="round"), circle(66.6, 52.4, .7, gr), curve("M62.6 51.4 C61.6 53 62 54.6 63 55.4 M52 63 C54 59 58 56.4 61 56", gr, .6),
          lab(57.6, 91.6, "TROUT", 10.8, gr, 31, OLDSERIF, "700"), lab(57.6, 97, "UNLIMITED", 4.8, navy, 31, GEO, "800"),
          boxes("#12264e", x0=13.6, x1=248.6, y0=8, y1=112, w=38, h=25.4, sw=1.1))
    dies(k, "0000", 130, 42.6, w, pitch=35.4)
    stack(k, "BT", 95, 40.4, w, w=18, gap=39.4)
    k.over(lab(148.6, 137.6, "CONSERVATION", 19.6, gr, 149, HUMANIST, "400", stroke=w, sw=1.1))


def _football_helmet(o="#f4602f"):
    b, w = "#0c0c0e", "#f3f5fa"

    def bar(d, wide=2.6):
        return curve(d, b, wide + 1.8) + curve(d, w, wide)

    return (
        # dark opening, far cage and base
        path("M44 64 C48 59 58 57 68 58 L73.6 60 L77.4 66 L75.6 71.4 C71 72.4 68 74 68.4 78 L70 82 L88 82 C90 83 90.4 85 90 88 L91 108 C90 111 87 112.4 84 112.4 L24 112.4 C22 "
             "110 22 108 21 106 L44 100 Z", b) +
        path("M66 58 C67 64 66 68 63 68 L73.4 66.6 L76 66 C76 68.4 75 70 73.6 70.6 C69 71.4 66.8 74 66.6 79", "none", stroke=w, sw=1) +
        # shell
        path("M20 104 C16 105 14.6 101 13.6 97 C11 90 7.4 82 7.2 74 C7 60 14 51 26 45 C35 40 47 38 56 40.4 C63 42.6 68 46.6 69.6 51.4 L70 57 C62 56.6 53 57 47.4 61.4 C43.4 66 43.4 72 "
             "43.6 79 C50 85 54 92 53 100 C51 106.4 44 109.6 36 109.6 C29 109.4 26 105 20 104 Z", w, stroke=b, sw=1.7, join="round") +
        path("M42 41 C50 42 57 47 60.6 54 L64.6 53.6 L70 56 L69.8 51 C67 45 61 41 54 39.6 C50 38.8 46 39 42 41 Z", b) + curve("M46 40.8 C54 41.4 61 45.6 66 51.6", w, .9) +
        # plain block T on the shell, set at the angle of the reference
        g(slab_t(-11, -12.6, 22, 26, 6, o, foot=.4), 23, 66, rotate=-20) +
        ellipse(30, 87.4, 5.2, 5.8, b, rotate=-12) + curve("M23 91.4 C24 95 27 97.4 30.6 97.8", "#8f9298", 1.4) + curve("M27 101 C26.8 103.4 29.6 103.6 29.8 101.4 M44.4 94 C44.2 96.4 47 96.6 47.2 94.4", b, .9) +
        # brow pad and jaw pad
        path("M50 61.6 C56 58.4 62 58.6 67 58.8 L66.6 61 C61 60.8 56 61.6 51.6 64.4 Z", w) + path("M52 64.8 C57 62.4 61 62.2 65.6 62.4 L65 64 C60 64 56 65.4 53 68 Z", w) +
        path("M51.6 104.8 C54 106 58 105.4 61.6 104.6 C61.6 107 58 107.6 55 107.4 Z", w) +
        # cage
        bar("M88 85 L89.8 108", 2) + bar("M72.6 88.6 C74.4 96 78 100 82 102.6", 1.8) + bar("M66 87 C69 93 69 98 66.6 102", 1.2) + bar("M48 64.4 C51.6 74 55 88 60 100 C62 105.4 67 107.8 73 108 L85 108.2 "
                                                                                                                                   "L81.4 84.6 L58.6 83.8") + bar("M81.4 83.6 L88 85", 1.6) +
        # hinge and snaps
        path("M36.4 77.4 L47.6 76 L49 83 L52 83.6 L51 86 L44 85.6 L38 83.6 Z", b) + circle(39.4, 80.2, 2.1, w) + circle(39.4, 80.2, .9, b) + rect(43, 77.8, 4, 4.4, w, rx=.6) +
        path("M45 84 L51.4 82.8 L52 85 L45.6 85.4 Z", w) + path("M61.6 51.6 L66.6 51 L71 56.4 L74 56 L75.6 60 L72.6 62 L69 60 Z", b) + circle(66.4, 53.6, 1.2, w) + circle(72.4, 58.4, 1.1, w))


@tn("UT Football Championship")
def ut_football(k):
    o, w, b = "#f4602f", "#f3f5fa", "#0c0c0e"
    k.face = "#eef0f7"
    ys, squares = (113.4, 120.4, 128.4, 137, 150), ""
    for r, (y0, y1) in enumerate(zip(ys, ys[1:])):
        for c in range(-14, 14):
            if (r + c) % 2:
                continue

            def at(col, y):
                return 150 + col * 19 * (y - 38) / 75.4

            squares += f"M{at(c, y0):.1f} {y0}L{at(c + 1, y0):.1f} {y0}L{at(c + 1, y1):.1f} {y1}L{at(c, y1):.1f} {y1}Z"
    k.add(rect(0, 0, 300, 36.8, o), path(squares, o), rect(0, 112, 300, 1.7, b), _football_helmet(o),
          rect(78.4, 116.6, 141, 23.4, b, rx=6), boxes(w, tr=False, bl=False, br=False, x0=16.4, y0=10.4, y1=116),
          boxes("#8b8f96", tl=False, tr=False, bl=False, x1=252, y1=116), year("17", b, 252, 11.4, 30, 21, "700", size=17, stroke=w))
    k.add(lab(150, 32.4, "TENNESSEE", 27.4, w, 148, SLABB, "900", stroke=b, sw=4), lab(150, 32.4, "TENNESSEE", 27.4, w, 148, SLABB, "900"))
    dies(k, "A000", 130, 42.2, pitch=35)
    stack(k, "NC", 100.6, 41.4, w=16.8, gap=32.6)
    k.over(lab(89.4, 135, "N", 21.6, w, 12.4, SLABB, "700"), lab(119, 135, "ATIONAL", 15.6, w, 46, SLABB, "700"), lab(150.6, 135, "C", 21.6, w, 11, SLABB, "700"),
           lab(186.6, 135, "HAMPIONS", 15.6, w, 60, SLABB, "700"))


@tn("UT Knoxville - Alumni Program")
def ut_alumni(k):
    o = "#f79a34"
    k.face = "#fefefd"
    chk = "".join(rect(x, y, 6.9, 6.9, o) for i in range(44) for j in range(5) if (i + j) % 2 == 0
                  for x, y in ((round(i * 6.85, 1), round(116.6 + j * 6.85, 1)),))
    k.add(rect(0, 0, 300, 43.6, o), chk, rect(66, 116, 166, 34, o), rect(6, 51.6, 59.6, 59.4, o),
          slab_t(10, 57.6, 51.6, 47.6, 13, "#fefefd"),
          rect(26.4, 12, 28.6, 21, "none", rx=3.4, stroke="#3a2412", sw=.9), rect(245.4, 12, 28.6, 21, "none", rx=3.4, stroke="#3a2412", sw=.9),
          rect(23.4, 120.6, 28.6, 21, "#fdebd8", rx=3.4, stroke="#3a2412", sw=.9), rect(248, 120.6, 28.6, 21, "#fdebd8", rx=3.4, stroke="#3a2412", sw=.9))
    k.add(lab(150, 18, "THE UNIVERSITY OF", 5.6, "#ffffff", 113, SANS, "500", ls=2.4), lab(150, 38.6, "TENNESSEE", 23, "#ffffff", 155, GEO, "800"))
    dies(k, "0000", 109, 48.6, h=61)
    k.over(lab(150, 138.6, "VOLUNTEERS", 20.4, "#ffffff", 146, GEO, "700"))


@tn("UT Women's Basketball Championship")
def ut_womens_bb(k):
    b, lt, bl, w = "#0c0c0e", "#8dbbe3", "#3a90d2", "#f5f7fb"
    k.face = "#eceff6"
    fire = k.lin([(0, "#ee4a2a"), (.55, "#f7892c"), (1, "#f49a34")], x2=1, y2=0)
    word = k.lin([(0, "#f2562c"), (.35, "#f7962e"), (.7, "#ee4c2a"), (1, "#ee4c2a")], x2=1, y2=0)
    k.add(  # the ribbon that frames the serial
        path("M84 8 C104 3 128 5 142 13 L142 34 C176 40 206 36 234 26 C246 22 252 16 262 6 C246 6 232 9 220 14 L140 14 Z", bl),
        path("M140 14 L228 13 L228 30 L140 30 Z", bl), path("M86 10 C104 7 122 9 136 14 M142 36 C176 42 214 36 240 26 C250 22 256 20 262 19", "none", stroke=w, sw=1.1),
        path("M69 16 C58 25 53.6 36 54 48 L59.4 48 L59.4 70 C64 84 69 100 70 114 L70 150 L262 150 L262 143 C230 136 200 124 172 108.6 L82 108.6 L82 20 Z", lt), path("M262 143 L302 152 L262 152 Z", lt),
        path("M70 21 C62 32 62 45 70 52 C74 55 78 57 82 59 L82 32 L74 32 L74 21 Z", bl), curve("M69.6 21 C61.6 32 61.6 45 69.6 52 C74 56 78 58 82 59.6", w, 1.1),
        path("M80 33 L260 33 L260 41.6 L82 41.6 L82 56 C76 50 76 40 80 33 Z", b), path("M258 33 C262 42 284 45 302 30 L302 42 C294 48 286 49.6 274 49.6 L258 41.6 Z", b),
        curve("M60 72 C68 86 76 96 86 107 C98 118 112 130 124 150", w, 1.1),
        path("M168 108.6 C196 122 226 134 264 143 L264 150 L240 150 C214 138 188 124 164 108.6 Z", bl), curve("M170 108.6 C200 124 232 136 268 144", w, 1.2),
        path("M174 108.6 L274 108.6 L274 46 C284 46 294 44 302 38 L302 152 L282 148 C244 140 208 128 174 108.6 Z", fire),
        rect(82, 41.6, 192, 67, "#f1f3f9"),
        # basketball
        circle(271.6, 23, 18.6, k.rad([(0, "#ee4a2a"), (.6, "#f7892c"), (1, "#f0712a")], .7, .6, .8), stroke=w, sw=1.2),
        g(curve("M-18 1 C-8 -4 8 -4 18 1 M1 -18.6 C-4 -8 -4 8 1 18.6 M-13.6 -12.4 C-5 -8 5 -8 13.6 -12.4 M-12.6 13.6 C-5 5.6 5 5.6 12.6 13.6", w, 1.1), 271.6, 23, rotate=20),
        "".join(lab(282.8, 56 + i * 7.55, y, 6.7, b, 14.4, SERIF, "700") for i, y in enumerate(("1987", "1989", "1991", "1996", "1997", "1998", "2007", "2008"))),
        # block T with the team name across it
        slab_t(8.4, 50.6, 48, 49.6, 9.6, "#eceff6", "#ee4f2b", 3),
        boxes("#a2a8b0", tr=False, x0=13.4, x1=253, y0=11.8, y1=112.6, w=31.6, h=22.6))
    k.add(rect(69.6, 11, 160, 22, b), lab(149.6, 29.8, "TENNESSEE", 21, word, 152, HEAVY, "900", stroke=word, sw=.8))
    for y, t, size, wd, x in ((72, "Lady", 13, 26, 31), (83.6, "Volunteers", 11.6, 52, 32)):
        k.over(lab(x, y, t, size, "#2182c8", wd, "'Cooper Black','Bookman Old Style'," + SLABB, "700", style="italic", stroke="#eceff6", sw=2.2))
    dies(k, "0000", 129.6, 44.6, pitch=34.8)
    stack(k, "LV", 91.6, 44.8, w=18)
    k.over(lab(79.6, 144.6, "8", 50, b, 28, OLDSERIF, "700"), lab(163, 123.4, "-TIME NATIONAL", 16.4, b, 136, OLDSERIF, "700"),
           lab(161, 143.4, "CHAMPIONS", 25, b, 137, OLDSERIF, "700"))


def _bluebird():
    """An eastern bluebird on a flowering branch, inked and coloured like a field-guide plate."""
    ink, blue, gr, br = "#0d1320", "#2c62ab", "#6cb24a", "#b5623a"

    def bud(x, y, a):
        return g(path("M0 0 C-2.6 -1.6 -2 -5 0 -6.4 C2 -5 2.6 -1.6 0 0 Z", "#8cc06a", stroke=ink, sw=.7), x, y, rotate=a)

    def flower(x, y, s=1.0):
        return g("".join(g(path("M0 0 C-2 -1.6 -1.6 -4.6 0 -5.6 C1.6 -4.6 2 -1.6 0 0 Z", br, stroke=ink, sw=.6), 0, 0, rotate=a) for a in range(10, 370, 72)) + circle(0, 0, 1, "#f2c89a"), x, y, s)

    return (
        # twigs, buds and leaves, left then right
        curve("M7.6 76.4 C14 71 20 65 25 57.6 M14.6 69.6 C13.6 65 13.4 62 12.6 59.4 M19.6 62.6 C20 58 19 55 18 52.6 M25 57.6 C26 55 27 53.6 28 51.6 M25 57.6 C30 55 34 55 36 54.6 M7.6 85.4 C12 82 16 81 21 83 "
              "M14.6 81.4 C16 79 16.4 78 17 77", ink, 1.2) +
        bud(12.4, 60, -8) + bud(18, 53, -6) + bud(28, 52, 10) + bud(17, 77.4, 6) +
        leaf(25, 58, 33.6, 89.6, 13, gr, ink, 5) + leaf(33, 54.6, 47, 75, 13, gr, ink, 4) + flower(33, 61) + flower(22, 84.6) +
        curve("M70 98.4 C84 96 96 92 106 82 C112 77 124 78 136 77.4 M84.6 94.6 C87 89 87.6 84 86.6 79 M87.4 83.4 C80 82 77 87 76 94 M87.4 83.4 C92 81 95 82 96 83 M104 83.4 C102 76 102.6 70 102 65 M108 80 C112 72 114 66 "
              "114 62 M116 73 C122 64 128 60 134 60", ink, 1.3) +
        bud(86.6, 78.6, -4) + flower(100, 64) + flower(114.4, 61) +
        leaf(77, 91, 86.6, 116.4, 11, gr, ink, 5) + leaf(94, 82, 97, 112, 12, gr, ink, 5) + leaf(130, 60, 131, 90, 10, gr, ink, 5) + leaf(130, 58.6, 153.6, 65, 10, gr, ink, 4) +
        leaf(143, 78, 152, 108, 11, gr, ink, 5) + leaf(143.6, 100, 126, 105, 8, gr, ink, 3) +
        # tail below the branch
        path("M29 99 L42 99 C40 105 35 111 31 117.4 L25.4 117 C27 111 28 105 29 99 Z", blue, stroke=ink, sw=1) + curve("M35 103 C33 108 30 113 28 117", ink, .8) +
        # branch
        path("M7 102.4 C28 101.6 50 100 72.6 97.4 L73.4 101.4 C50 104.6 28 105.4 7.4 106.4 Z", "#e08a4a", stroke=ink, sw=.9) + curve("M8 104.8 C30 104 52 102.6 70 100.4 M22 101.6 L22.4 105.6 M52 99.8 L52.6 103.4", ink, .6) +
        # body
        path("M80.2 47.4 C78 44.2 74.6 42.6 70.6 42.6 C63.6 43 58.4 48.4 57 55 C54 61.4 50 68 46 74.6 C41 80.6 38.4 86.6 36.4 91.6 C33 95 30 98 28 101.4 L46 99.6 C54 100 62 98 68 94 C75 89 80 81.6 81.4 74 C83 66 81.4 58 80.4 51.4 "
             "L85.8 48.8 Z", ink) +
        path("M71 57 C74.6 54.6 78 54 79.6 55 C81 62 81.6 70 79.4 77.4 C72.6 78 66 81.4 60.4 85.4 C62 76.6 68.6 68 71 57 Z", "#d9743c") +
        path("M60.4 85.6 C66 81.8 72.6 78.6 79 78.4 C76.6 86 69.6 93 58.6 95.6 C57.8 92 58.6 88.4 60.4 85.6 Z", "#f3f4f6") +
        path("M59 53.6 C60.4 47.4 65 43.8 70.6 43.8 C74 43.8 77 45.2 78.8 47.4 L76.6 49.4 L79.4 50.4 L79.6 53.4 C75 53.4 71.6 55 69.6 58 C66 56.6 62 57.4 58.6 58.8 C58.4 57 58.4 55.4 59 53.6 Z", blue) +
        path("M57.4 60.6 C61.6 58.8 66.6 58.8 69 61 C67 69 62 76.6 55.4 82.6 C49.6 88.4 43 92.6 36.4 95.6 C38.6 88.4 43 81.6 48 74.6 C51.6 69.6 54.4 65 57.4 60.6 Z", blue) +
        # feathering
        curve("M66 62 C63 69 58 75 52 80 M62 61.6 C59 68 54 74 48 80.6 M57.6 64 C54 70 49 76.6 44.4 83 M55 80 C50 85 44 89.4 39 92 M61 47.6 C64 46 68 45.6 71 46.4 M60.6 51.6 C64 49.6 68 49 71.6 50", "#12294e", .9) +
        curve("M64 63.6 C61 70 57 74.6 53 78 M58 67 C55 72 51 77 47 81.6", "#7ba8dc", .6) +
        curve("M73 60 l1 1.6 M77 58.6 l.8 1.8 M75 64 l1 1.6 M71 66 l1 1.6 M78.6 65 l.6 1.8 M74 70 l1 1.6 M69.6 71.6 l1 1.4 M77.6 71.4 l.6 1.6 M66 76 l1.2 1.2 M71.6 75 l1 1.4", "#5a2612", .8) +
        curve("M64 87 l1.4 -.8 M69 84.6 l1.4 -.8 M66 91 l1.4 -.8 M72 86 l1.2 -1 M61.6 91.6 l1.2 -.6", "#5a6472", .7) +
        circle(75.2, 47.8, 1.5, "#0b0b0d") + circle(75.7, 47.3, .5, "#ffffff") + path("M79.6 47 L85.8 48.7 L79.8 50.6 Z", "#23262e") + curve("M79.8 48.9 L84.6 48.8", "#6a7280", .4) +
        # feet round the branch
        curve("M60 97 L59 101.4 M59 98.4 C57 99.6 56.8 102 58 104.4 M61.4 97.4 C62.6 99.6 62.4 102.4 61.2 104.6 M67 94.6 L66.8 98 M66.8 97.4 C65 99 65 101.4 66 103.4 M67.6 97 C69.4 98.6 69.6 101 68.6 103", ink, 1.4))


@tn("Watchable Wildlife")
def watchable(k):
    k.face = "#edf0f5"
    k.add(_bluebird(), boxes("#949ba4", x0=18, x1=252.6, y0=12, y1=118, w=30))
    k.add(lab(152, 37, TN_NAME, 31, "#121214", 153, "'Hoefler Text','Baskerville'," + OLDSERIF, "400", style="italic", stroke="#121214", sw=.5))
    dies(k, "000", 103.4, 44.4, pitch=34.4)
    dies(k, "0", 238.6, 44.4)
    stack(k, "WW", 206.6, 45, w=21, gap=35.6)
    k.over(rect(74.4, 115.6, 154.4, 25.6, "#101012"), lab(151.6, 136, "Watchable Wildlife", 20.6, "#ffffff", 148, OLDSERIF, "400"))


@tn("Youth Villages")
def youth_villages(k):
    b, red, w = "#0e0e12", "#ee2b33", "#f3f6fb"
    k.face = k.lin([(0, "#5aaae0"), (.6, "#5aaae0"), (.72, "#8cc4e8"), (.8, "#eef2f8"), (1, "#eef2f8")])
    k.add(path("M0 34 C6 32 12 32 18 33 C24 26 38 24 52 24.6 C66 25.6 78 32 80 39 C98 40 106 47 106 55 C105 66 90 71.6 70 71.4 C64 72 58 72 54 71 C40 74 14 74 0 72 Z", w),
          path("M108 74 C109 60 124 52 144 51 C152 42 170 37.6 190 38 C206 38.6 216 42 222 45 C236 43 252 48 258 56 C274 58 287 66 287.6 77 C287.6 86 282 91 274 93 C276 102 266 108 250 107 C230 112 170 112 150 106 C124 "
               "104 108 92 108 74 Z", w),
          path("M36 47.6 L67.6 70 L68 110 C76 115 86 114 94 109 C100 104.6 105.4 105.6 105.6 111 C105.6 115 103.6 118.4 104.6 119.4 C112 119 124 114.6 134 114.6 C140 115 145 117 149 118.6 L136 122 C126 119 116 122.6 108 125 C102 125.6 100 121.6 "
               "100.6 116.6 C101 113.6 101.6 111.6 98.6 111.6 C90 113.6 80 119 68 114 C62 109.6 58 106 54 103 L23 75 Z", red, stroke=b, sw=1.6, join="round"),
          boxes("#22323e", x0=19.4, x1=251.6, y0=11.4, y1=119.4, w=30))
    k.add(lab(149.6, 35, TN_NAME, 28, b, 137, "'Chalkboard SE','Comic Sans MS'," + CASUAL, "400"))
    dies(k, "0000", 137.6, 42.8, pitch=34.8)
    k.over(_glyph("Y", 105.6, 43.4, 17.6, 26.6, 5.4, INK), _glyph("V", 103, 79.4, 20, 26.6, 5.4, INK))
    k.over(lab(150, 140.4, "YOUTH VILLAGES", 14.6, red, 153, HUMANIST, "700", stroke=red, sw=.6))


import shapes as sh
from kit import decals, hills, tristar, SLAB, pine
from tn import TN, _college, letter


@tn("Vanderbilt University")
def vanderbilt(k):
    k.face = "#ffffff"
    k.add(rect(0, 112, 300, 38, "#cfae70"),
          poly([(14, 46), (40, 46), (50, 74), (60, 46), (86, 46), (58, 104), (42, 104)], "#cfae70",
               stroke="#141414", sw=2), decals("#9aa3ad", bl=True))
    k.head("TENNESSEE", 30, 22, "#8a8a8a", SANS, "700", 2.4)
    k.serial(196, 98, 50, "#141414", chars="0000", sx=.78)
    k.tag("VANDERBILT", 142, 26, "#141414", CONDENSED, "900", 1, sx=.9)


@tn("Firefighter")
def firefighter(k):
    k.face = "#f6f7f9"
    k.add(decals("#9aa3ad", bl=True))
    k.head("TENNESSEE", 31, 28, "#e8202a", SANS, "500", 0.6)
    k.serial(150, 106, 66, "#e8202a", chars="F-00000", sx=.6)
    k.tag("FIREFIGHTER", 140, 20, "#e8202a", SANS, "500", 0.6)


# ---------------------------------------------------------------- plates 81-101, redrawn Dec 2026
from tn import sm  # noqa: E402


def _vine_flower(x, y, s, rot, red="#d8242a"):
    """A trumpet-creeper bloom: a flared red tube, about 18 long at s=1."""
    return g(path("M0 0C4 -3 10 -4 14 -7L18 -9C19 -4 18 1 15 3L13 2C9 3 4 3 0 2Z", red) +
             path("M14 -7C16 -5 16 0 13 2", "none", stroke="#8a1414", sw=.7), x, y, s, rotate=rot)


def _hummingbird():
    """A ruby-throated hummingbird hovering, facing right, about 70x44: body slanting down to the left, wings up behind."""
    out = path(sm([(30, 20), (14, 2, 1), (8, 0), (12, 6), (22, 16)]), "#8fa8a0", .9)
    out += path(sm([(34, 18), (30, -2, 1), (38, 4), (40, 16)]), "#b8ccc4", .95)
    out += path(sm([(4, 40, 1), (14, 32), (26, 24), (36, 18), (44, 14), (50, 16), (50, 22), (44, 26), (34, 30), (22, 36), (10, 42, 1)]), "#2f7a3e")
    out += path(sm([(16, 36), (30, 30), (42, 26), (36, 32), (22, 38)]), "#f2efe4")
    out += path(sm([(43, 20), (49, 18), (52, 22), (48, 27), (42, 26)]), "#c8202e")
    out += path(sm([(42, 14), (48, 12), (52, 16), (48, 19)]), "#2a6a34")
    out += path("M51 15L70 11", "none", stroke="#1a1a1a", sw=1.4, cap="round") + circle(47, 14.6, 1.5, "#141414") + circle(47.4, 14.2, .5, "#ffffff")
    return out + path(sm([(6, 38), (-4, 44, 1), (0, 40), (-6, 40, 1), (2, 36)]), "#1f4a2a")


@tn("Tennessee Wildlife Federation - Hummingbird")
def twf_hummingbird(k):
    green = "#2a4a24"
    k.face = k.lin([(0, "#f2efc6"), (.5, "#faf8e4"), (1, "#eeeac0")])
    k.add(curve("M0 42C40 38 80 44 120 40C160 36 220 40 300 34", "#5a7a3a", 1.6),
          curve("M200 36C220 30 240 34 262 24C276 18 290 20 300 14", "#5a7a3a", 1.4))
    for x, y, a in ((224, 30, -40), (246, 24, -20), (268, 18, -60), (288, 14, -30)):
        k.add(leaf(x, y, x + 10, y - 8, 4, "#4a7a3a", "#2a4a24", 2))
    for x, y, a in ((236, 30, 200), (258, 22, 170), (280, 16, 210), (82, 56, 160), (90, 74, 200), (70, 90, 170), (96, 100, 150), (254, 118, 190), (272, 124, 160)):
        k.add(_vine_flower(x, y, 1.0, a))
    curve_ = "M100 112C94 100 92 86 84 72C80 64 76 58 70 54M86 94C78 92 72 90 66 92"
    k.add(curve(curve_, "#5a7a3a", 1.4))
    for x, y in ((74, 58), (88, 84), (60, 90), (250, 128), (278, 130), (100, 106)):
        k.add(leaf(x, y, x + 12, y + 6, 4.6, "#4a7a3a", "#2a4a24", 3))
    k.add(g(_hummingbird(), 2, 38, 1.4), boxes(GREY), lab(150, 32, "TENNESSEE", 24, green, 152, OLDSERIF, "700"))
    stack(k, "HB", 112)
    dies(k, "0000", 140)
    k.over(lab(150, 141, "WILDLIFE", 21, green, 120, OLDSERIF, "700", stroke="#f2efc6", sw=.6))


def _buck_bust():
    """A white-tailed buck's head and neck, three-quarter right, with a full rack, about 90x100."""
    hide, tan, dark, bone = "#8a5a2e", "#b88850", "#2a1a0c", "#e6d8b8"
    out = ""
    for d in (-1, 1):
        bx = 45 + d * 6
        out += curve(f"M{bx} 30C{bx + d * 6} 22 {bx + d * 18} 18 {bx + d * 30} 18C{bx + d * 38} 18 {bx + d * 40} 10 {bx + d * 38} 4", bone, 2.6)
        for i, (tx, ty) in enumerate(((10, 22), (20, 19), (30, 18))):
            out += curve(f"M{bx + d * tx} {ty}L{bx + d * (tx - 2)} {ty - 13 + i * 2}", bone, 2)
        out += path(sm([(bx + d * 8, 32), (bx + d * 22, 28), (bx + d * 24, 32, 1), (bx + d * 12, 38)]), hide)
        out += path(sm([(bx + d * 11, 33), (bx + d * 20, 30.6), (bx + d * 13, 36)]), "#efe0c8")
    out += path(sm([(22, 100, 1), (26, 76), (32, 58), (34, 42), (40, 32), (52, 32), (58, 42), (58, 56), (56, 70), (60, 80), (66, 100, 1)]), hide)
    out += path(sm([(36, 40), (46, 36), (56, 40), (54, 58), (50, 70), (44, 72), (38, 58)]), tan)
    out += path(sm([(38, 66), (52, 66), (50, 76), (44, 78)]), "#f2ebdc") + path(sm([(40, 70), (48, 70), (46, 76, 1), (42, 76, 1)]), dark)
    out += path(sm([(32, 80), (46, 84), (56, 80), (60, 100, 1), (30, 100, 1)]), "#efe6d4")
    for d in (-1, 1):
        out += ellipse(45 + d * 8, 46, 2.6, 2, dark) + circle(45 + d * 8 + .8, 45.4, .6, "#ffffff")
    return out


def _trout():
    """A brown trout swimming right, about 80x22."""
    out = path(sm([(0, 10), (8, 4, 1), (10, 10), (24, 3), (48, 1), (68, 6), (80, 11, 1), (68, 16), (48, 20), (24, 18), (10, 12), (8, 18, 1)]), "#b8904a")
    out += path(sm([(24, 14), (48, 17), (68, 15), (48, 20), (24, 18)]), "#efe0b0")
    out += "".join(circle(20 + i * 7, 8 + (i % 3) * 2.4, 1.2, "#5a3a1a") for i in range(8)) + circle(72, 9, 1.4, "#141414")
    return out + path("M64 6C62 10 62 14 64 16", "none", stroke="#6a4a22", sw=.8)


@tn("Tennessee Wildlife Federation - Multi Animal")
def twf_multi(k):
    k.face = k.lin([(0, "#f4f5f2"), (1, "#e8ebe4")])
    k.add(rect(0, 0, 300, 38, k.lin([(0, "#4a8a3a"), (1, "#2f6a2a")])), rect(0, 38, 300, 2, "#b89a4a"),
          rect(0, 112, 300, 38, k.lin([(0, "#a8a650"), (1, "#7a7a2e")])), rect(0, 111, 300, 1.6, "#4a5a20"),
          g(_buck_bust(), 4, 30, 1.0), g(_trout(), 196, 120, 1.0),
          path(sm([(236, 4), (246, 0), (254, 8), (262, 4), (258, 14), (246, 18), (238, 14)]), "#6a5a4a"), circle(255, 6, 3, "#2a6a3a"),
          boxes(GREY, tl=False), lab(158, 30, "TENNESSEE", 24, "#ffffff", 150, OLDSERIF, "700"))
    dies(k, "0000", 104)
    stack(k, "WF", 250)
    k.over(lab(150, 142, "WILDLIFE", 22, "#f4ecc0", 124, OLDSERIF, "700", stroke="#2a4a1a", sw=1.2))


@tn("Zeta Phi Beta")
def zeta_phi_beta(k):
    blue = "#2a4ab0"
    k.face = "#f6f7fa"
    k.add(boxes(GREY), rect(76, 12, 148, 26, blue), lab(150, 32, "TENNESSEE", 22, "#ffffff", 128, OLDSERIF, "400"),
          lab(54, 52, "1920", 8, blue, 20, SERIF, "700"))
    for i in range(5):
        a = math.radians(-60 + i * 30)
        k.add(star(54 + 18 * math.sin(a), 70 - 14 * math.cos(a), 3.4, blue))
    k.add(lab(54, 86, "ΖΦΒ", 24, blue, 76, OLDSERIF, "700"), path("M44 90C48 98 60 98 64 90", "none", stroke=blue, sw=1.4))
    stack(k, "00", 104)
    dies(k, "0000", 136)
    k.over(rect(76, 112, 148, 28, blue), lab(150, 132, "Zeta Phi Beta Sorority", 15, "#ffffff", 136, OLDSERIF, "400"))


@tn("UT Knoxville")
def ut_knoxville(k):
    orange = "#f28a1e"
    k.face = "#ffffff"
    k.add(ellipse(150, 75, 146, 70, orange), ellipse(186, 75, 100, 38, k.rad([(0, "#fde4c8"), (1, "#f8b878")], r=.6)),
          "".join(path(f"M110 75L{110 + 200 * math.cos(math.radians(a)):.0f} {75 + 200 * math.sin(math.radians(a)):.0f}", "none", stroke="#ffffff", sw=1.4, opacity=.35)
                  for a in range(-30, 35, 8)),
          rect(0, 42, 300, 1.4, "#141414"), rect(0, 108, 300, 1.4, "#141414"), boxes(GREY),
          lab(150, 33, "TENNESSEE", 26, "#ffffff", 156, SLABB, "800", stroke="#141414", sw=1.4),
          slab_t(18, 50, 70, 56, 17, "#e86a10", "#141414", 2.4), slab_t(18, 50, 70, 56, 17, "none", "#ffffff", .9))
    dies(k, "0", 104, 44, h=62)
    stack(k, "VO", 146, 44, h=25, gap=37)
    dies(k, "000", 176, 44, h=62)
    k.over(lab(150, 138, "VOLUNTEERS", 22, "#ffffff", 150, SLABB, "800", stroke="#141414", sw=1.4))


def _band_plate(k, top, bottom, head, head_family=OLDSERIF, head_fill="#ffffff", head_w=150, yy=None, face="#f6f7fa", band_top=36, band_bot=110):
    k.face = face
    if top:
        k.add(rect(0, 0, 300, band_top, top))
    if bottom:
        k.add(rect(0, band_bot, 300, 150 - band_bot, bottom))
    k.add(boxes(GREY, tr=yy is None), lab(150, 29, head, 25, head_fill, head_w, head_family, "700"))
    if yy:
        k.add(year(yy, "#ffffff", field="none", stroke="#ffffff"))


@tn("Middle Tennessee State University")
def mtsu(k):
    blue = "#0a3a8a"
    _band_plate(k, blue, blue, "Tennessee", band_bot=106)
    k.add(lab(52, 94, "MT", 46, blue, 76, HEAVY, "900", style="italic", stroke="#ffffff", sw=1),
          path("M86 64L104 60L98 68Z", "#8a9aa8"), curve("M10 98H90", "#8a9aa8", 1.4))
    stack(k, "MT", 116)
    dies(k, "0000", 146)
    k.over(lab(150, 125, "MIDDLE TENNESSEE", 14, "#ffffff", 132, OLDSERIF, "400"), lab(150, 141, "STATE UNIVERSITY", 12, "#ffffff", 104, OLDSERIF, "400"))


@tn("University of Memphis")
def memphis(k):
    navy = "#1f3f8a"
    _band_plate(k, navy, navy, "TENNESSEE", yy="19", band_bot=112)
    k.add(path("M100 112V90H108V80H118V96H130V74H142V100H156V86H170V94H186V78H196V98H210V88H222V104H300V112Z", "#cfe4f6"),
          curve("M200 100C220 86 244 86 264 100C278 88 292 88 300 94", "#9fc8ec", 1.6),
          lab(52, 104, "M", 64, navy, 70, SLABB, "900", stroke="#a8b4c4", sw=2.4))
    dies(k, "0", 100)
    stack(k, "TG", 140)
    dies(k, "000", 170)
    k.over(lab(150, 136, "University of Memphis", 15, "#ffffff", 150, OLDSERIF, "700", style="italic"))


@tn("East Tennessee State University")
def etsu(k):
    navy, gold = "#041e42", "#f2b81c"
    _band_plate(k, navy, k.lin([(0, "#f6c84a"), (1, "#eaa81a")]), "TENNESSEE", yy="17", band_bot=112)
    k.add(path("M14 52H68V84C68 98 52 106 41 110C30 106 14 98 14 84Z", navy, stroke=gold, sw=2.2),
          path("M28 62H56V70H38V76H52V84H38V90H56V98H28Z", gold), curve("M24 79H60", gold, 1.4))
    dies(k, "0000", 78)
    stack(k, "ET", 230, 42)
    k.over(lab(150, 133, "EAST TENNESSEE STATE UNIVERSITY", 10.5, navy, 196, OLDSERIF, "700"), curve("M52 137H248", navy, .8))


@tn("Tennessee Tech University")
def tennessee_tech(k):
    purple = "#4f2984"
    k.face = k.lin([(0, "#f8d23a"), (.5, "#f2c21c"), (1, "#eab012")], x2=1, y2=1)
    k.add("".join(poly(pts, "#ffffff", .12) for pts in ([(0, 0), (80, 0), (30, 60)], [(140, 150), (220, 70), (260, 150)], [(220, 0), (300, 0), (300, 60)])),
          boxes("#b08a10", tr=False), year("19", INK), lab(150, 30, "TENNESSEE", 23, "#1f2a5a", 150, SANS, "900"),
          path("M14 48H82V64H58V108H38V64H14Z", purple))
    gold = "#f2c21c"
    for d in (-1, 1):
        k.add(path(sm([(48 + d * 3, 72), (48 + d * 14, 60), (48 + d * 24, 50, 1), (48 + d * 22, 62), (48 + d * 18, 70), (48 + d * 8, 80)]), gold))
        k.add("".join(curve(f"M{48 + d * (10 + i * 4)} {70 - i * 4}L{48 + d * (14 + i * 4)} {76 - i * 4}", purple, 1) for i in range(3)))
    k.add(path(sm([(44, 72), (48, 66), (52, 72), (52, 86), (56, 96, 1), (40, 96, 1), (44, 86)]), gold),
          circle(48, 64, 4, gold), poly([(51, 63), (55, 65), (51, 66)], gold), circle(49, 63, .9, purple))
    stack(k, "TK", 112)
    dies(k, "0000", 142)
    k.over(lab(150, 128, "TENNESSEE TECH", 13, purple, 130, HUMANIST, "700"), lab(150, 142, "UNIVERSITY", 12, purple, 90, HUMANIST, "700"))


@tn("Tennessee State University")
def tsu(k):
    navy = "#14204a"
    k.face = "#f6f7fa"
    k.add(boxes(GREY), lab(150, 32, "TENNESSEE", 26, navy, 160, OLDSERIF, "700"),
          rect(10, 64, 28, 9, navy), rect(124, 92, 24, 9, navy), lab(82, 101, "tsu", 58, navy, 96, HEAVY, "900"), curve("M34 60H128", "#f6f7fa", 1.6))
    dies(k, "0000", 154)


@tn("Austin Peay State University")
def austin_peay(k):
    red = "#d6252d"
    _band_plate(k, red, red, "TENNESSEE", band_bot=110)
    k.add(lab(52, 98, "AP", 48, red, 72, HEAVY, "900", style="italic"), path("M28 104L60 54L66 54L34 104Z", "#ffffff"))
    stack(k, "AP", 108)
    dies(k, "0000", 140)
    k.over(lab(150, 130, "Austin Peay", 17, "#ffffff", 104, HEAVY, "800"), lab(150, 145, "State University", 12, "#ffffff", 100, OLDSERIF, "400"))


@tn("UT Chattanooga")
def ut_chattanooga(k):
    navy, gold = "#112e51", "#e0aa0f"
    _band_plate(k, navy, gold, "TENNESSEE", head_family=SANS, yy="13", band_bot=112)
    k.add(path("M88 52H40C30 52 24 58 22 68L18 90C16 100 22 106 32 106H76L80 88H50L54 70H84Z", gold, stroke=navy, sw=2.6))
    dies(k, "0000", 104)
    stack(k, "TC", 252)
    k.over(path("M66 120H240L234 144H60Z", navy), lab(150, 139, "CHATTANOOGA", 16, "#ffffff", 156, SANS, "900", style="italic"))


def _skyhawk(navy="#0e1f3a", orange="#f28a1e"):
    """A hawk swooping down to the right: one great wing raised behind with fingered primaries, fierce head low right (generic)."""
    out = ""
    # the raised wing: a fan of long feathers from the shoulder up and to the left
    for i in range(7):
        a = math.radians(-150 + i * 13)
        ln_ = 62 - i * 3
        x1, y1 = 52 + ln_ * math.cos(a), 58 + ln_ * math.sin(a)
        out += blade(52, 58, (52 + x1) / 2, (58 + y1) / 2, x1, y1, 4.6, (navy, "#24385a")[i % 2])
        if i % 2 == 0:
            out += blade(50, 60, (50 + x1) / 2 + 2, (60 + y1) / 2 + 2, x1 + 6, y1 + 6, 1.6, orange)
    out += path(sm([(36, 46), (52, 40), (64, 50), (58, 64), (42, 62)]), navy)
    # the body and far wing, then the head
    out += path(sm([(42, 64), (56, 56), (72, 60), (80, 72), (76, 86), (64, 94), (52, 90), (46, 78)]), navy)
    out += path(sm([(48, 72), (30, 80), (20, 92, 1), (36, 88), (50, 84)]), "#24385a")
    out += path(sm([(62, 60), (74, 58), (86, 64), (92, 72, 1), (84, 74), (76, 72), (66, 70)]), navy)
    out += path(sm([(70, 62), (80, 62), (86, 66), (80, 68), (72, 67)]), orange)
    out += path(sm([(86, 64), (94, 70), (92, 76, 1), (88, 72)]), "#f2c230")
    out += path(sm([(74, 63.6), (80, 63), (78, 66)]), "#ffffff") + circle(77.6, 64.6, 1.1, navy)
    out += curve("M72 61L82 62", "#0a1424", 1.4)
    return out + curve("M62 92L70 104M68 90L78 100M74 86L84 94", orange, 2.6)


@tn("UT Martin")
def ut_martin(k):
    orange = "#f28a1e"
    _band_plate(k, orange, "#2c3a52", "TENNESSEE", band_bot=108)
    k.add(g(_skyhawk(), 2, 14, 1.0))
    dies(k, "0000", 120, 48, h=54, w=23, pitch=30, s=5.6)
    k.over(lab(122, 140, "UT", 22, orange, 30, HEAVY, "900"), lab(196, 140, "MARTIN", 24, "#ffffff", 104, OLDSERIF, "400"))


@tn("Belmont University")
def belmont(k):
    navy = "#14204a"
    _band_plate(k, navy, navy, "TENNESSEE", band_bot=110)
    s = dict(fill="none", stroke=navy, sw=1.6)
    k.add(path("M22 108V62H78V108M30 62V50C30 38 70 38 70 50V62M38 40C40 28 60 28 62 40M46 28V20H54V28", **s),
          path("M26 108V76C26 70 34 70 34 76V108M42 108V76C42 70 50 70 50 76V108M58 108V76C58 70 66 70 66 76V108", **s),
          path("M34 56C34 48 66 48 66 56", **s), rect(46, 14, 8, 6, navy))
    stack(k, "BU", 106)
    dies(k, "0000", 140)
    k.over(lab(150, 133, "BELMONT", 20, "#ffffff", 106, OLDSERIF, "400"), lab(150, 145, "UNIVERSITY", 9, "#ffffff", 56, OLDSERIF, "400"))


@tn("Lipscomb University")
def lipscomb(k):
    gold = "#f2a81c"
    k.face = k.lin([(0, "#3a2a8a"), (.5, "#2f2078"), (1, "#271a64")], x2=1, y2=1)
    k.add(boxes("#6a5aa8"), lab(150, 34, "TENNESSEE", 26, "#eeeef6", 156, OLDSERIF, "400"),
          lab(52, 104, "L", 66, gold, 48, OLDSERIF, "700"))
    stack(k, "LI", 106, fill="#eeeef6")
    dies(k, "0000", 140, fill="#eeeef6")
    k.over(lab(150, 141, "LIPSCOMB", 23, gold, 150, SLABB, "900"))


@tn("Grand Ole Opry")
def opry(k):
    k.face = k.lin([(0, "#7a1010"), (.6, "#b0221e"), (1, "#5a0c0c")])
    k.add(path("M150 112V40L210 16L270 40V112Z", "#8a1616"), path("M150 40L210 16L270 40", "none", stroke="#6a0c0c", sw=2),
          "".join(rect(166 + i * 22, 56, 12, 16, "#6a0c0c") for i in range(5)),
          rect(0, 112, 300, 38, k.lin([(0, "#3a0808"), (1, "#1a0404")])), ellipse(196, 118, 90, 10, k.rad([(0, "#f2a04a"), (1, "#7a3a10", 0)], r=.5)),
          rect(234, 34, 12, 80, "#2a2a2a"), rect(230, 30, 20, 8, "#3a3a3a"), lab(240, 36, "WSM", 5.6, "#ffffff", 14, SANS, "800"),
          "".join(text(240, 52 + i * 14, ch, 10, "#e8202a", "800", SANS) for i, ch in enumerate("OPRY")),
          path("M228 114L240 106L252 114Z", "#2a2a2a"), boxes("#c8605a"), lab(150, 33, "TENNESSEE", 26, "#ffffff", 156, SANS, "700"))
    dies(k, "0000", 46, 48, fill="#ffffff", h=54, w=23, pitch=30, s=5.6)
    k.over(lab(126, 140, "OPRY", 18, "#ffffff", 46, HEAVY, "900"), lab(200, 139, "HOME OF COUNTRY MUSIC", 9, "#ffffff", 96, SANS, "700"))


@tn("In God We Trust")
def in_god_we_trust(k):
    navy = "#1f2d5c"
    k.face = navy
    k.add(rect(4, 4, 292, 142, "none", rx=10, stroke="#ffffff", sw=2.2),
          path("M98 14L236 13L272 11L266 18L258 24L252 32L246 38L100 39L96 32L100 25L96 19Z", "none", stroke="#ffffff", sw=2),
          lab(178, 32, "TENNESSEE", 15, "#ffffff", 120, SANS, "500"),
          lab(40, 20, "THE", 7, "#ffffff", 16, SANS, "700", anchor="start"), lab(40, 28, "VOLUNTEER", 7, "#ffffff", 44, SANS, "700"),
          lab(40, 36, "STATE", 7, "#ffffff", 24, SANS, "700"),
          circle(150, 82, 14, "#ffffff", stroke="#c8202f", sw=2.4))
    for a in (-90, 30, 150):
        r = math.radians(a)
        k.add(star(150 + 6.4 * math.cos(r), 82 + 6.4 * math.sin(r), 5, navy, rot=a + 180))
    k.add(rect(240, 22, 32, 22, "none", rx=3, stroke="#3a4a7a", sw=.8), rect(110, 128, 80, 16, "none", rx=3, stroke="#3a4a7a", sw=.8),
          lab(150, 120, "IN GOD WE TRUST", 13, "#ffffff", 116, SANS, "700"))


def _flag(x, y, w, h, wave=3):
    """A US flag waving from a pole at its left edge."""
    def yy(px, py):
        return py + wave * math.sin((px - x) / w * math.pi * 2)
    out = ""
    for i in range(13):
        t0, t1 = y + i * h / 13, y + (i + 1) * h / 13
        pts = [(x + j * w / 10, yy(x + j * w / 10, t0)) for j in range(11)] + [(x + j * w / 10, yy(x + j * w / 10, t1)) for j in range(10, -1, -1)]
        out += poly(pts, "#c8202a" if i % 2 == 0 else "#ffffff")
    cw, ch = w * .42, h * 7 / 13
    pts = [(x + j * cw / 6, yy(x + j * cw / 6, y)) for j in range(7)] + [(x + j * cw / 6, yy(x + j * cw / 6, y + ch)) for j in range(6, -1, -1)]
    out += poly(pts, "#1f3a8a")
    for r in range(4):
        for c in range(5):
            px = x + 3 + c * cw / 5.4
            out += circle(px, yy(px, y + 3 + r * ch / 4.3), .9, "#ffffff")
    return out + rect(x - 2.4, y - 4, 2.4, h + 30, "#8a8a8a")


@tn("Honorably Discharged")
def honorably_discharged(k):
    red = "#d6252d"
    k.face = "#f6f7fa"
    k.add(boxes(GREY, tr=False), year("08"), _flag(18, 42, 62, 34, 3.4), lab(152, 36, "Tennessee", 27, red, 150, SANS, "800", style="italic"),
          lab(48, 106, "VETERAN", 14, red, 64, SANS, "800"))
    dies(k, "0H000", 104)
    k.over(rect(76, 116, 162, 26, "#1f3a8a"), lab(157, 135, "HONORABLY DISCHARGED", 15, "#ffffff", 148, CONDENSED, "700"))


@tn("Purple Heart")
def purple_heart(k):
    purple = "#5a3a8a"
    k.face = "#f6f7fa"
    k.add(boxes(GREY, tr=False), rect(250, 11, 36, 22, "none", rx=4, stroke=purple, sw=.9), lab(268, 27, "PERM", 11, purple, 28, SANS, "500"),
          lab(140, 33, "TENNESSEE", 27, purple, 164, OLDSERIF, "400"),
          rect(146, 40, 20, 14, purple), rect(146, 40, 3, 14, "#ffffff"), rect(163, 40, 3, 14, "#ffffff"))
    hrt = "M156 64C150 54 136 56 136 68C136 80 148 90 156 100C164 90 176 80 176 68C176 56 162 54 156 64Z"
    k.add(path(hrt, "#4a2a7a", stroke="#d9b24a", sw=3), path("M156 58V54M151 56H161", "none", stroke="#d9b24a", sw=2.2),
          path(sm([(152, 68), (158, 66), (162, 72), (160, 80), (158, 88), (150, 90), (152, 80), (150, 74)]), "#d9b24a"))
    dies(k, "PH0", 22)
    dies(k, "000", 186)
    k.over(lab(150, 128, "PURPLE HEART VETERAN", 11, purple, 150, SLABB, "800", ls=1), lab(150, 142, "COMBAT WOUNDED", 11, purple, 150, SLABB, "800", ls=1))


@tn("Gold Star Family")
def gold_star(k):
    k.face = "#f6f7fa"
    k.add(boxes(GREY, tr=False), rect(250, 11, 36, 22, "none", rx=4, stroke=INK, sw=.9), lab(268, 27, "PERM", 11, INK, 28, SANS, "500"),
          lab(146, 33, "TENNESSEE", 28, INK, 164, OLDSERIF, "400"))
    cx, cy = 44, 80
    k.add(star(cx, cy, 22, "#e8862a", inner=.45), star(cx, cy, 22, "none", inner=.45, stroke="#a8521a", sw=.8))
    for i in range(5):
        a = math.radians(-90 + i * 72)
        b = math.radians(-90 + i * 72 + 36)
        k.add(poly([(cx, cy), (cx + 22 * math.cos(a), cy + 22 * math.sin(a)), (cx + 9.9 * math.cos(b), cy + 9.9 * math.sin(b))], "#f6c25a"))
    k.add(lab(cx, 54, "SUPREME", 9, "#5a3a8a", 44, SERIF, "700", rotate=-8), lab(cx, 112, "SACRIFICE", 9, "#5a3a8a", 50, SERIF, "700", rotate=8))
    stack(k, "GS", 88)
    dies(k, "0000", 116)
    k.over(rect(74, 116, 156, 26, "#d07a3a"), lab(152, 135, "GOLD STAR FAMILY", 15, INK, 138, SANS, "800"))
