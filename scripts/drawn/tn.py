"""Tennessee specialty plates, drawn against the Department of Revenue's
plate gallery (tn.gov/revenue/title-and-registration/license-plates/
available-license-plates.html). Most share one frame: state name across the
top, two stacked letters beside a four-digit number, the cause along the
bottom, and the registration-decal boxes in the corners.

Coordinates are the 300x150 frame, read off each reference. The helpers below
set the serial in Tennessee's tall narrow dies (`dies`, `stk`), lines of text
pinned to the width they have on the plate (`ln`, `arc`), and smooth outlines
through hand-placed points (`sm`)."""

import math

from kit import (BLOCK, BRUSH, CONDENSED, OLDSERIF, SANS, SCRIPT, SERIF, SLAB, circle, decals, drawn, ellipse,
                 esc, g, line, path, poly, rect, star, text)

TN = "Tennessee"
NAVY = "#1b2c55"
INK = "#141414"
ROUND = "'Avenir Next','Avenir','Nunito','Helvetica Neue',Arial,sans-serif"
GEO = "Futura,'Avenir Next','Century Gothic','Helvetica Neue',Arial,sans-serif"
CHANCERY = "'Apple Chancery','Snell Roundhand','Segoe Script',cursive"
MARKER = "'Marker Felt','Chalkboard SE','Comic Sans MS',cursive"


def tn(design):
    return drawn(TN, design)


def ln(x0, x1, y, body, size, fill, family=SANS, weight="700", style=None, stroke=None, sw=None, sx=1,
       opacity=None, ls=None):
    """A line of text spanning exactly x0..x1, in dies `sx` as wide as the font."""
    a = f' stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" paint-order="stroke"' if stroke else ""
    a += f' font-style="{style}"' if style else ""
    a += f' opacity="{opacity}"' if opacity else ""
    a += f' letter-spacing="{ls}"' if ls else ""
    t = (f'<text x="{x0 / sx:.1f}" y="{y}" font-family="{family}" font-size="{size}" font-weight="{weight}" '
         f'fill="{fill}" textLength="{(x1 - x0) / sx:.1f}" lengthAdjust="spacingAndGlyphs"{a}>{esc(body)}</text>')
    return t if sx == 1 else f'<g transform="scale({sx} 1)">{t}</g>'


_NARROW = {**dict.fromkeys("Iil.,'!|", .3), **dict.fromkeys("Jfrt -", .4), **dict.fromkeys("MWmw", .92),
           **dict.fromkeys("ELTPFB", .62), **dict.fromkeys("NDHKOQGCUAVR", .72), "S": .56}


def arc(cx, cy, r, a0, a1, body, size, fill, family=SANS, weight="700", inside=False, sx=1, style=None,
        stroke=None, sw=None):
    """Letters around a circle from angle a0 to a1 (degrees, 0 = up, clockwise).
    `inside` turns them upright along the bottom of a ring."""
    wid = [_NARROW.get(c, .56) for c in body]
    span = sum(wid) - wid[0] / 2 - wid[-1] / 2
    out, pos = "", 0.0
    for i, ch in enumerate(body):
        if i:
            pos += (wid[i - 1] + wid[i]) / 2
        a = a0 + (a1 - a0) * (pos / span if span else 0)
        rad = math.radians(a)
        if ch == " ":
            continue
        out += (f'<g transform="translate({cx + r * math.sin(rad):.2f} {cy - r * math.cos(rad):.2f}) '
                f'rotate({a + 180 if inside else a:.1f}){f" scale({sx} 1)" if sx != 1 else ""}">'
                + text(0, 0, ch, size, fill, weight, family, style=style, stroke=stroke, sw=sw) + "</g>")
    return out


# Plate dies: the same monoline forms tn_college.py uses, with free ends run out to the
# full height and the diagonal letters cut square at top and bottom as the state's are.
def _glyph(ch, x, y, w, h, p):
    """One die in the box x, y, w, h with strokes p wide: (centre-line data, filled data)."""
    e = p / 2
    l, r, t, b, c, m = x + e, x + w - e, y + e, y + h - e, x + w / 2, y + h / 2
    x1, y1 = x + w, y + h
    v = r - l
    q = v * .9
    z = q / 3
    k = v * .5
    q2 = min(q, h * .3)
    z2 = q2 / 3
    if ch in "0O":
        return (f"M{l:.1f} {t + q:.1f}C{l:.1f} {t - z:.1f} {r:.1f} {t - z:.1f} {r:.1f} {t + q:.1f}V{b - q:.1f}"
                f"C{r:.1f} {b + z:.1f} {l:.1f} {b + z:.1f} {l:.1f} {b - q:.1f}Z", "")
    if ch in "AV":
        a, s = p * .62, p * 1.12

        def pt(px, py):
            return f"{px:.1f} {py if ch == 'A' else y + y1 - py:.1f}"

        def edge(py, side):  # the inner edge of a leg at height py
            d = (w / 2 - a) * (1 - (py - y) / h) + s
            return x + d if side < 0 else x1 - d

        top = y + h * (1 - (w / 2 - s) / (w / 2 - a))
        if ch == "V":
            return "", (f"M{pt(x, y1)}L{pt(c - a, y)}L{pt(c + a, y)}L{pt(x1, y1)}L{pt(x1 - s, y1)}L{pt(c, top)}L{pt(x + s, y1)}Z")
        hi, lo = y + h * .66, y + h * .66 + p * .92
        return "", (f"M{x:.1f} {y1:.1f}L{c - a:.1f} {y:.1f}H{c + a:.1f}L{x1:.1f} {y1:.1f}H{x1 - s:.1f}L{edge(lo, 1):.1f} {lo:.1f}"
                    f"H{edge(lo, -1):.1f}L{x + s:.1f} {y1:.1f}ZM{c:.1f} {top:.1f}L{edge(hi, -1):.1f} {hi:.1f}H{edge(hi, 1):.1f}Z")
    if ch == "W":
        s, a, b0, b2 = p * .98, p * .5, x + w * .27, x1 - w * .27
        return "", (f"M{x:.1f} {y:.1f}H{x + s:.1f}L{b0 + p * .1:.1f} {y + h * .7:.1f}L{c - a:.1f} {y + h * .24:.1f}H{c + a:.1f}L{b2 - p * .1:.1f} {y + h * .7:.1f}"
                    f"L{x1 - s:.1f} {y:.1f}H{x1:.1f}L{b2 + a:.1f} {y1:.1f}H{b2 - a:.1f}L{c:.1f} {y + h * .56:.1f}L{b0 + a:.1f} {y1:.1f}H{b0 - a:.1f}Z")
    if ch == "N":
        s = p * 1.1
        return f"M{l:.1f} {y1:.1f}V{y:.1f}M{r:.1f} {y1:.1f}V{y:.1f}", f"M{x:.1f} {y:.1f}H{x + s:.1f}L{x1:.1f} {y1:.1f}H{x1 - s:.1f}Z"
    if ch == "M":
        return (f"M{l:.1f} {y1:.1f}V{y:.1f}M{r:.1f} {y1:.1f}V{y:.1f}",
                f"M{x:.1f} {y:.1f}H{x + p * 1.05:.1f}L{c:.1f} {y + h * .42:.1f}L{x1 - p * 1.05:.1f} {y:.1f}H{x1:.1f}L{c + p * .3:.1f} {y + h * .68:.1f}H{c - p * .3:.1f}Z")
    if ch == "K":
        s = p * 1.15
        return f"M{l:.1f} {y1:.1f}V{y:.1f}", (f"M{x1 - s:.1f} {y:.1f}H{x1:.1f}L{x + p:.1f} {y + h * .7:.1f}V{y + h * .47:.1f}Z"
                                              f"M{x1 - s:.1f} {y1:.1f}H{x1:.1f}L{c + p * .42:.1f} {y + h * .35:.1f}L{c - p * .5:.1f} {y + h * .52:.1f}Z")
    d = {
        "B": f"M{r - k:.1f} {m:.1f}H{l:.1f}V{t:.1f}H{r - k:.1f}C{r + v * .1:.1f} {t:.1f} {r + v * .1:.1f} {m:.1f} {r - k:.1f} {m:.1f}"
             f"C{r + v * .16:.1f} {m:.1f} {r + v * .16:.1f} {b:.1f} {r - k:.1f} {b:.1f}H{l:.1f}V{m:.1f}",
        "D": f"M{l:.1f} {t:.1f}H{r - k:.1f}C{r + v * .02:.1f} {t:.1f} {r:.1f} {t + q * .5:.1f} {r:.1f} {t + q:.1f}V{b - q:.1f}"
             f"C{r:.1f} {b - q * .5:.1f} {r + v * .02:.1f} {b:.1f} {r - k:.1f} {b:.1f}H{l:.1f}Z",
        "E": f"M{x1:.1f} {t:.1f}H{l:.1f}V{b:.1f}H{x1:.1f}M{l:.1f} {m:.1f}H{x1 - v * .16:.1f}",
        "F": f"M{x1:.1f} {t:.1f}H{l:.1f}V{y1:.1f}M{l:.1f} {m:.1f}H{x1 - v * .16:.1f}",
        "H": f"M{l:.1f} {y:.1f}V{y1:.1f}M{r:.1f} {y:.1f}V{y1:.1f}M{l:.1f} {m:.1f}H{r:.1f}",
        "I": f"M{x:.1f} {t:.1f}H{x1:.1f}M{x:.1f} {b:.1f}H{x1:.1f}M{c:.1f} {t:.1f}V{b:.1f}",
        "L": f"M{l:.1f} {y:.1f}V{b:.1f}H{x1:.1f}",
        "T": f"M{x:.1f} {t:.1f}H{x1:.1f}M{c:.1f} {t:.1f}V{y1:.1f}",
        "1": f"M{x + w * .12:.1f} {t + v * .62:.1f}L{c:.1f} {t:.1f}V{y1 - e:.1f}M{x:.1f} {b:.1f}H{x1:.1f}",
        "U": f"M{l:.1f} {y:.1f}V{b - q2:.1f}C{l:.1f} {b + z2:.1f} {r:.1f} {b + z2:.1f} {r:.1f} {b - q2:.1f}V{y:.1f}",
        "C": f"M{r:.1f} {t + q2 * 1.05:.1f}C{r:.1f} {t - z2:.1f} {l:.1f} {t - z2:.1f} {l:.1f} {t + q2:.1f}V{b - q2:.1f}"
             f"C{l:.1f} {b + z2:.1f} {r:.1f} {b + z2:.1f} {r:.1f} {b - q2 * 1.05:.1f}",
        "S": f"M{r:.1f} {t + q2 * .95:.1f}C{r:.1f} {t - z2:.1f} {l:.1f} {t - z2:.1f} {l:.1f} {t + q2:.1f}"
             f"C{l:.1f} {m + h * .04:.1f} {r:.1f} {m - h * .04:.1f} {r:.1f} {b - q2:.1f}"
             f"C{r:.1f} {b + z2:.1f} {l:.1f} {b + z2:.1f} {l:.1f} {b - q2 * .95:.1f}",
    }
    bowl = (f"M{l:.1f} {y1:.1f}V{t:.1f}H{r - k:.1f}C{r + v * .16:.1f} {t:.1f} {r + v * .16:.1f} {m + h * .06:.1f} "
            f"{r - k:.1f} {m + h * .06:.1f}H{l:.1f}")
    d["P"] = bowl
    if ch == "R":
        s, my = p * 1.1, m + h * .06
        return bowl, f"M{c - p * .55:.1f} {my:.1f}H{c + p * .55:.1f}L{x1:.1f} {y1:.1f}H{x1 - s:.1f}Z"
    if ch == "G":
        return d["C"] + f"V{m + h * .06:.1f}H{c:.1f}", ""
    return d[ch], ""


def _strike(k, glyphs, pen, fill, stroke=None, sw=None):
    """Put dies on the plate, over a thin edge of `stroke` if given."""
    lines, solid = "".join(a for a, _ in glyphs), "".join(a for _, a in glyphs)
    if stroke:
        k.over(f'<path d="{lines}" fill="none" stroke="{stroke}" stroke-width="{pen + sw:.1f}" stroke-miterlimit="1.6"/>')
        if solid:
            k.over(path(solid, stroke, stroke=stroke, sw=sw))
    k.over(f'<path d="{lines}" fill="none" stroke="{fill}" stroke-width="{pen}" stroke-miterlimit="1.6"/>')
    if solid:
        k.over(f'<path d="{solid}" fill="{fill}" fill-rule="evenodd"/>')


def dies(k, chars, x, pitch=36, top=42, h=68, w=28, fill=INK, stroke=None, sw=None):
    """The serial: each character centred on x, x+pitch, ... (or on a list of
    centres), w wide and h high. `stroke` puts a thin edge round the dies."""
    xs = x if isinstance(x, (list, tuple)) else [x + pitch * i for i in range(len(chars))]
    pen = round(w * .265, 1)
    _strike(k, [_glyph(ch, cx - w / 2, top, w, h, pen) for ch, cx in zip(chars, xs)], pen, fill, stroke, sw)


def stk(k, two, x, top=42, h=68, w=20, fill=INK, stroke=None, sw=None):
    """The two stacked letters centred on x, together as tall as the digits."""
    pen = round(w * .285, 1)
    lh = h * .44
    wide = [w * (1.15 if ch in "WM" else .92 if ch in "FLE" else 1) for ch in two]
    _strike(k, [_glyph(ch, x - wd / 2, top + i * (h - lh), wd, lh, pen) for i, (ch, wd) in enumerate(zip(two, wide))], pen, fill,
            stroke, sw)


def boxes(color, which="tl tr bl br", sw=.7, fill="none"):
    """The four decal boxes at the size Tennessee prints them."""
    at = {"tl": (11, 7), "tr": (256, 7), "bl": (11, 121), "br": (256, 121)}
    return "".join(rect(*at[w], 32, 24, fill, rx=5, stroke=color, sw=sw) for w in which.split())


def year(yy, color=INK, fill="none", box=None):
    """The sample's two-digit year in the top right decal box."""
    return (rect(256, 7, 32, 24, fill, rx=5, stroke=box or color, sw=.9)
            + text(272, 26.5, yy, 21, color, "400", SANS))


def sm(pts, close=True, t=1.0):
    """Path data for a smooth cubic outline through hand-placed points; a point
    given as (x, y, 1) is a sharp corner."""
    n = len(pts)

    def tangent(i):
        if not close and i in (0, n - 1):
            return 0, 0
        p, q = pts[(i - 1) % n], pts[(i + 1) % n]
        return (q[0] - p[0]) * t / 6, (q[1] - p[1]) * t / 6

    d = f"M{pts[0][0]:g} {pts[0][1]:g}"
    for i in range(n if close else n - 1):
        a, b = pts[i], pts[(i + 1) % n]
        ta = ((b[0] - a[0]) / 3, (b[1] - a[1]) / 3) if len(a) > 2 else tangent(i)
        tb = ((b[0] - a[0]) / 3, (b[1] - a[1]) / 3) if len(b) > 2 else tangent((i + 1) % n)
        # a tangent longer than its segment would make the curve loop
        seg = math.hypot(b[0] - a[0], b[1] - a[1])
        for v in (0, 1):
            m = math.hypot(*(ta if v == 0 else tb))
            if m > seg * .45 and m:
                f = seg * .45 / m
                if v == 0:
                    ta = ta[0] * f, ta[1] * f
                else:
                    tb = tb[0] * f, tb[1] * f
        d += (f"C{a[0] + ta[0]:.1f} {a[1] + ta[1]:.1f} {b[0] - tb[0]:.1f} {b[1] - tb[1]:.1f} {b[0]:g} {b[1]:g}")
    return d + ("Z" if close else "")


def sl(x0, y0, x1, y1, bend=0, w=1):
    """A sliver: a hair, feather barb or grass blade, pointed at both ends."""
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2
    dx, dy = x1 - x0, y1 - y0
    n = math.hypot(dx, dy) or 1
    nx, ny = -dy / n, dx / n
    return (f"M{x0:g} {y0:g}Q{mx + nx * (bend + w):.1f} {my + ny * (bend + w):.1f} {x1:g} {y1:g}"
            f"Q{mx + nx * (bend - w):.1f} {my + ny * (bend - w):.1f} {x0:g} {y0:g}Z")


def slivers(rows, fill, opacity=None):
    return path("".join(sl(*r) for r in rows), fill, opacity)


from kit import hills, mountains, pine, tristar  # old
import shapes as sh  # old


@tn("In the Black")
def in_the_black(k):
    import build_plate_svgs as B
    k.face = "#0a0a0a"
    k.add(boxes("#6a6a6a"), B.state_shape(TN, 89, 8, 124, stroke="#ececec", sw=2.6))
    k.add(ln(102, 180, 27, "TENNESSEE", 10.5, "#ececec", SANS, "600", ls=1))
    dies(k, "BLK000", 65, 34, 48, 62, 26, "#e8e8e8")
    k.over(ln(112, 189, 136, "IN THE BLACK", 9, "#8c8c8c", SANS, "600", ls=1.5))


def _rattler(k):
    """The coiled timber rattlesnake of the Gadsden flag, in ink on yellow."""
    ink, skin = "#17150f", "#d9ac3c"

    def coil(cx, cy, rx, ry, w):
        out = (f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="{ink}" stroke-width="{w + 1.8}"/>'
               f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="{skin}" stroke-width="{w}"/>')
        n = round((rx + ry) * 3.14 / 5.4)
        for i in range(n):
            a = 2 * math.pi * (i + .5) / n
            x, y = cx + rx * math.cos(a), cy + ry * math.sin(a)
            tx, ty = -rx * math.sin(a), ry * math.cos(a)
            m = math.hypot(tx, ty)
            tx, ty = tx / m, ty / m
            out += poly([(x - tx * 2.4, y - ty * 2.4), (x - ty * w * .46, y + tx * w * .46),
                         (x + tx * 2.4, y + ty * 2.4), (x + ty * w * .46, y - tx * w * .46)], ink)
        return out

    # tail and rattle, behind the bottom coil
    tail = "M160 106C166 111 170 117 178 117C184 117 188 115 190.6 110.6"
    k.add(path(tail, "none", stroke=ink, sw=6.6, cap="round"),
          path("M160 106C166 111 170 117 178 117", "none", stroke=skin, sw=4.6, cap="round"),
          path("M178 117C184 117 188 115 190.6 110.6", "none", stroke="#a9803a", sw=4.4, cap="round"),
          path("M166 109L163 114M170 112.4L168 117M174.5 114.4L173 119M179 114.8L179.4 119M182.6 114.4L184 118.6"
               "M185.8 113L188 116.8M188 111L191 113.8", "none", stroke=ink, sw=1.3))
    k.add(coil(147, 111, 19.6, 8.4, 6.6), coil(147.5, 95.5, 15.8, 7.2, 6.2), coil(146.5, 82, 11, 4.6, 5.4))
    # neck rising from the top coil to the striking head
    neck = [(154.6, 85.4, 1), (155.4, 81), (153.4, 73), (149, 67), (142.6, 63.6), (137, 62.8), (130, 63.6),
            (127.6, 62.6), (128.4, 61.4), (133.6, 59.9, 1), (130, 57.8), (127.4, 57.6), (126.6, 55.8), (129, 54.2),
            (134, 55.4), (139, 58.2), (146, 59.2), (153, 62.8), (158, 69), (160.6, 77), (161, 82), (162.4, 87.6, 1), (158.6, 91, 1)]
    k.add(path(sm(neck), skin), path(sm(neck, close=False), "none", stroke=ink, sw=1.3, join="round"))
    for x, y, r in ((143, 60.8, 14), (149, 63.6, 32), (153.6, 68, 52), (156.6, 74, 72), (157.8, 81, 92)):
        k.add(f'<g transform="translate({x} {y}) rotate({r})">' + poly([(-2.6, 0), (0, -2.9), (2.6, 0), (0, 2.9)], ink)
              + "</g>")
    k.add(path("M133.6 59.9L129.4 60.6L119.8 59.6M129.4 60.6L120.4 61.6", "none", stroke=ink, sw=1, cap="round"),
          path("M128 57.6L128.6 59.6L129.4 57.9Z", ink), circle(134.2, 57.4, .9, ink))
    # the tuft of grass it sits on
    blades, x = [], 100
    while x < 193:
        lift = 3 + (x * 7 % 5) + (2 if 112 < x < 122 or 128 < x < 166 else 0)
        blades.append((x, 121.5, x + (3 if x > 146 else -3), 120 - lift, 0, 1.3))
        x += 2.3
    k.add(path("M99 119C112 116 126 117 140 118.6C156 117.4 176 116.4 194 119.6C188 122.6 170 123.4 148 123.6"
               "C128 123.4 108 122.4 99 119Z", ink), slivers(blades, ink))


@tn("Friends of Sycamore Shoals")
def sycamore_shoals(k):
    k.face = "#f5d32f"
    k.add(boxes("#8a7a2a", "tl bl br"), year("18", INK, box="#8a7a2a"))
    k.add(ln(69, 231, 27.5, "TENNESSEE", 32, INK, OLDSERIF, "400"))
    _rattler(k)
    stk(k, "FW", 24, 42, 67, 20)
    dies(k, "0000", [63, 99, 206, 242], top=42, h=68, w=28)
    k.over(ln(76, 222, 138.5, "DONT TREAD ON ME", 17, INK, OLDSERIF, "400"))


@tn("Friends of the Great Smoky Mountains")
def smokies(k):
    k.face = k.lin([(0, "#e8481f"), (.14, "#f07a2c"), (.3, "#f6d9b4"), (.36, "#f4ece6"), (.43, "#f3d6b4"),
                    (.54, "#ef7a3a"), (.7, "#ec5526"), (1, "#ea4c20")], x2=1, y2=0)
    far = k.lin([(0, "#251a78"), (.35, "#3b319a"), (1, "#8a86c8")])
    mid = k.lin([(0, "#20166c"), (.5, "#3a3094"), (1, "#7b76bd")])
    k.add(path(sm([(0, 87, 1), (30, 84), (60, 76), (74, 73.4), (84, 75.4), (92, 77.4), (100, 75), (109, 70.4),
                   (120, 69.6), (132, 71.4), (146, 75), (162, 77.6), (182, 82), (202, 84), (222, 80.4), (242, 78.4),
                   (258, 80.6), (272, 77), (284, 74), (300, 73.4, 1), (300, 150, 1), (0, 150, 1)]), far),
          path(sm([(0, 100, 1), (40, 99), (73, 97), (90, 92), (108, 90.6), (128, 94), (150, 99.6), (166, 102.6),
                   (182, 103), (194, 98), (204, 98.4), (218, 102.4), (238, 98), (256, 99.4), (272, 105), (286, 110),
                   (300, 112, 1), (300, 150, 1), (0, 150, 1)]), mid),
          path(sm([(100, 150, 1), (126, 141), (150, 137), (176, 139), (200, 131.4), (222, 128.4), (240, 129),
                   (256, 126.4), (270, 130), (284, 138), (300, 143, 1), (300, 150, 1)]), "#1d1464"))
    # black bear walking out along a rock ledge
    ink = "#08070f"
    bear = [(4.4, 68), (5.2, 61), (8, 55.6), (13, 51.4), (19.6, 49), (28, 48.2), (38, 49.4), (49, 50.2), (60, 48.9),
            (70, 48.2), (79, 47.8), (80.2, 44.6), (81.6, 43.9), (83, 46), (84.2, 48.5), (89, 50.4), (94, 54),
            (97.4, 57.4), (100, 59.4), (100.2, 61.4), (97.4, 63.8), (91.4, 65.2), (84.6, 66.4), (79.4, 68.8),
            (75.4, 71.8), (73, 75.6), (71.8, 80), (70.8, 85), (71.8, 90.6), (73.2, 96), (76, 99.4), (77, 106, 1),
            (62, 106, 1), (57.6, 104.4), (54.8, 101), (51.6, 97.6), (49.9, 93.4), (50, 88), (51.4, 82.2, 1),
            (45.6, 83.4), (40, 85), (34, 85.8), (31.2, 88), (30.6, 94), (29.5, 101), (29, 106, 1), (19.6, 106, 1),
            (19.6, 100), (18.6, 94.4), (16.6, 91.4), (13.4, 94.4), (9.2, 98.6), (6.6, 102), (7, 106, 1), (-3, 106, 1),
            (-2, 101), (1, 96), (3, 90), (4.8, 83), (5.2, 75.6)]
    k.add(path(sm(bear), ink),
          path("M-2 102.6L8 103.4L20 103.8L31 103L40 104.4L50 103.6L58 102.4L66 100.4L72 99.6L85.6 99.8L87 101.6L92.8 101.8"
               "L93.4 108L96.4 111.4L97.6 114.4L101 119.6L102.8 126L108 133L111 141L118 151L-2 151Z", ink))
    k.add(boxes("#e8d8c8"))
    k.add(ln(72, 226, 38, TN, 33, "#2a1f86", CHANCERY, "700", stroke="#f6e9e2", sw=2.2))
    dies(k, "0A00", [122, 203, 239, 275], top=48, h=68, w=28)
    stk(k, "NP", 163, 48, 67, 19)
    white = "#e9e9fb"
    k.over(ln(74, 135, 136.6, "FRIENDS", 17, white, GEO, "700"), ln(138, 146, 130, "OF", 6.6, white, GEO, "700"),
           ln(137, 147, 136.4, "THE", 6.6, white, GEO, "700"), ln(149, 222, 136.6, "SMOKIES", 17, white, GEO, "700"))


@tn("Ag Tag")
def ag_tag(k):
    k.face = "#ffffff"
    green, yel, red, ink = "#0aa562", "#fdee0a", "#ee1c2c", "#1a1617"
    rays = [((2, 54), (2, 2), (10, 2), (6, 54)), ((9, 53.6), (15, 14), (24, 10), (12.6, 54)),
            ((15.4, 54), (34, 0), (41, 1), (18.6, 55)), ((20.6, 56), (36, 27), (45, 22), (23.6, 57.6)),
            ((24, 59.4), (61, 11), (57, 27), (28, 58)), ((27, 60), (61, 33), (62, 40), (36, 56))]
    for a, b, c, d in rays:
        k.add(poly([a, b, c, d], yel), line(*a, *b, ink, .9), line(*d, *c, ink, .9))
    k.add(circle(5, 82, 25.6, yel, stroke=ink, sw=1))
    tree = [(60, 50.6), (64, 49), (64.6, 45.4), (70, 43.4), (75.6, 45.4), (78, 50), (77.6, 54, 1), (81.6, 54.4),
            (82.6, 57, 1), (86.6, 56.6), (88.6, 60), (87.6, 64, 1), (92, 65.4), (97, 68), (98, 72, 1), (102, 74.4),
            (101.4, 78, 1), (104.6, 81), (103, 84.4, 1), (103.4, 88), (100.4, 90.4), (90, 90, 1), (66, 60, 1)]
    k.add(path(sm(tree), green, stroke=ink, sw=1))
    # gambrel barn, its long side running off to the left
    k.add(path("M-2 77.6L10.6 73.4L34 54L58.4 48L32 71.4L15 79.6L12 80.8L-2 81.6Z", ink),
          path("M-2 81.6L12 80.8L15 80L15 98.4L-2 98.4Z", red, stroke=ink, sw=.7),
          path("M58.4 48L85.6 71.6L98.4 79L98.4 98.4L15 98.4L15 79.6L32 71.4Z", red, stroke=ink, sw=.7, join="round"),
          line(32, 71.4, 85.6, 71.6, ink, .8), rect(55, 55.6, 6.2, 11.2, ink, stroke="#7a0a12", sw=.4),
          rect(20.2, 86.2, 10.6, 12.2, "#fff", stroke=ink, sw=.7), rect(84.2, 85.6, 10, 12.8, "#fff", stroke=ink, sw=.7),
          path("M41 98.4L41 87.2L50 76L67 76L75.8 87.2L75.8 98.4Z", "#fff", stroke=ink, sw=.7),
          path("M41 87.2L75.8 87.2M58.8 87.2L58.8 98.4M51.8 76L51.8 87.2M55.4 76L55.4 87.2M58.8 76L58.8 87.2"
               "M62.2 76L62.2 87.2M65.6 76L65.6 87.2", "none", stroke=ink, sw=.6))
    # contour-ploughed field
    k.add(path("M-2 98.2L96 98.2C126 98 146 104 166 114C172 117 178 120.6 186 126L230 127C246 122.4 262 121 276 121"
               "C286 121 294 121.6 302 122.4L302 152L-2 152Z", green))
    for x0, x1, c in ((0, 24, 0), (6, 62, 1), (18, 96, 2), (32, 118, 3), (47, 138, 4), (62, 154, 5), (78, 170, 6)):
        k.add(path(f"M{x0} 98.6C{x0 + 20 + c * 7} {104 - c * .6:.1f} {x1 - 26 + c * 2} {126 - c * 3} {x1} 151L{x1 + 7 + c * .7:.1f} 151"
                   f"C{x1 - 19 + c * 2.4:.1f} {124.5 - c * 3} {x0 + 33 + c * 7} {102.6 - c * .5:.1f} {x0 + 5} 98.4Z", yel))
    for y in (0, 1, 2, 3):
        yy = 131 + y * 7
        k.add(path(f"M200 {yy + 7}C214 {yy + 2} 224 {yy} 232 {yy - 2}C250 {yy - 6} 268 {yy - 6} 302 {yy - 2 + y}L302 {yy + 2 + y}C268 {yy - 2} 246 {yy} 200 "
                   f"{yy + 13}Z", yel))
    k.add(boxes("#3a4a40"))
    # lettering, slung uphill then level
    strokes = ("M96.6 7C90.4 15 88 26 88.4 35.6C89 44.4 94 43 98.4 37C103.6 33 108.4 26 107.2 21.4C105.6 17 98 20.6 97.8 30"
               "C98 38.4 101.4 41 105.4 38.4C110.4 34.6 111 27 113.6 21.4C115.4 16.6 119.4 15.4 119.2 19.6L117.2 33.6"
               "M118.6 25C121 17 125 13 127.6 13C130 14 126.6 22 126 27C126 31.4 129 31.4 131.2 26.6C134 20 134.6 14 138 12"
               "C140.8 11.4 140.4 16 139.8 19.4L138 28.6M139.2 21C141 14 145 9 148 8.8C150.6 10 147.6 18 147.2 22"
               "C147 27.2 150.4 27.2 153.4 23.4C158.4 20 162.4 14 161 9C158.8 4 153 10 153.6 18C154.2 26.4 159.4 28.8 164.4 24"
               "C169 18.6 170.4 10 172.8 4.4C173.2 11.4 181.4 17.6 179.8 22C178 26.8 172 26.4 167 25M178.6 24.4"
               "C184.4 21.6 188 12 191.8 5.4C192.2 12.4 199 18 197.2 23.4C195.4 27.6 189.4 27.2 185 26.4M196.6 24.6"
               "C206 21.4 214.4 14.4 213.6 9.4C212 4.6 203 9.4 203 18C203.2 26.6 208 29 213 27C220.4 24 228.4 17 227 12.2"
               "C225 7.4 216 13 215.4 21C215.4 31.4 222.4 33 227 27.8")
    bar = "M78.6 21.4C76.8 19.6 79 17.6 82 16.6C104 9.4 130 1.8 168 2C140 4.4 118 11 94 18.4C88 20.4 82.6 22.6 78.6 21.4Z"
    k.add(path(bar, ink, stroke=ink, sw=1.7, join="round"),
          path(strokes, "none", stroke=ink, sw=6.3, cap="round", join="round"),
          path("M95.6 8.4C90.6 15 88.2 26 88.6 35.6", "none", stroke=ink, sw=8, cap="round"),
          path(bar, green), path(strokes, "none", stroke=green, sw=4.6, cap="round", join="round"),
          path("M95.6 8.4C90.6 15 88.2 26 88.6 35.6", "none", stroke=green, sw=6.3, cap="round"))
    # farm-youth emblems: a gold corn-ring seal under an eagle, and a four-leaf clover
    k.add(path(sm([(284, 47.4), (279, 45), (272.6, 43.4), (276, 47), (280, 49.4), (284, 51), (288, 49.4), (292, 47),
                   (295.4, 43.4), (289, 45)]), "#2468ae"), circle(284, 62, 12, "#f0b323", stroke="#2468ae", sw=1),
          "".join(circle(round(284 + 10 * math.cos(a * math.pi / 8), 1), round(62 + 10 * math.sin(a * math.pi / 8), 1), 1.5,
                         "#ffd75a", stroke="#2468ae", sw=.4) for a in range(16)),
          circle(284, 62, 7.4, "#f7c945", stroke="#2468ae", sw=.8), path("M277 63.6A7.2 7.2 0 0 0 291 63.6Z", "#2468ae"),
          star(284, 60, 3.6, "#2468ae"))
    leaf = "M0 0C-3.4 -2.6 -7.4 -5.4 -7.2 -10.4C-7 -14.8 -1.8 -15.6 0 -12C1.8 -15.6 7 -14.8 7.2 -10.4C7.4 -5.4 3.4 -2.6 0 0Z"
    k.add("".join(f'<g transform="translate(284 92) rotate({a})">' + path(leaf, "#2f9a63") + path("M0 -1.6L0 -9", "none", stroke="#d8f0e0", sw=.8)
                  + "</g>" for a in (45, 135, 225, 315)),
          path("M283.4 92C283.6 98 284.6 103 287 107.6L284 107.6C282.4 103 281.8 98 283.4 92Z", "#2f9a63"))
    dies(k, "A0000", 134, 29, 50, 56, 22.6)
    k.over(rect(72, 119, 156.6, 27, "#fff", rx=5), ln(75.4, 225.6, 141.6, "AGRICULTURE", 26, INK, CONDENSED, "700"))


@tn("American Eagle Foundation")
def american_eagle(k):
    k.face = "#f7f7f8"
    k.add(rect(0, 0, 300, 37, "#dc2a2c"), rect(0, 111, 300, 39, "#1d1f6b"))
    # body: dark plumage falling away to the plate's bottom edge
    dark = "#17110f"
    body = [(23, 95), (17.4, 103), (14.6, 111), (9, 110), (4, 107.6), (-3, 110, 1), (-3, 152, 1), (147, 152, 1),
            (139, 143), (128, 131), (115, 118.6), (104, 111.4), (94, 105.4), (84, 97), (76, 84, 1), (30, 84, 1)]
    k.add(path(sm(body), dark))
    # wing shoulder
    k.add(path(sm([(85, 121), (89, 114.6), (97, 112), (105, 115), (114, 122), (126, 133), (143, 152, 1), (98, 152, 1),
                   (90, 141), (85.6, 131)]), "#33261f"))
    wing = [(100, 118), (108, 122), (92, 122), (100, 126), (109, 130), (117, 130), (93, 131), (101, 135), (110, 139), (119, 138),
            (127, 139), (97, 141), (106, 146), (116, 147), (126, 147)]
    for x, y in wing:
        k.add(path(f"M{x - 4.6} {y - 2.6}C{x - 3} {y + 2.6} {x + 2} {y + 4.6} {x + 5.4} {y + 4.4}C{x + 5} {y} {x + 1} {y - 4} "
                   f"{x - 4.6} {y - 2.6}Z", "#1f1613", stroke="#8c745f", sw=.6))
    # breast feathers, each a dark pointed scale with a tawny edge
    for row, (y, xs) in enumerate(((103, (46, 53, 60)), (110, (43, 50.4, 58, 65.4)), (118, (37, 45, 53, 61, 69)),
                                   (127, (32, 41, 50, 59, 68)), (137, (28, 37, 46.4, 56, 65)), (147, (33, 42.6, 52, 62, 72)))):
        r = 3.6 + row * .28
        for x in xs:
            k.add(path(f"M{x - r} {y - r * 1.5:.1f}C{x - r} {y - 1} {x - 2} {y + 1.6} {x} {y + r + .8:.1f}C{x + 2} {y + 1.6} {x + r} "
                       f"{y - 1} {x + r} {y - r * 1.5:.1f}C{x + 1} {y - r * .4:.1f} {x - 1} {y - r * .4:.1f} {x - r} {y - r * 1.5:.1f}Z",
                       "#8f7048" if (int(x) + row) % 3 else "#a98a63"),
                  path(f"M{x - r * .8:.1f} {y - r * 1.7:.1f}C{x - r * .7:.1f} {y - 1.6:.1f} {x - 1.4:.1f} {y} {x} {y + r * .55:.1f}"
                       f"C{x + 1.4:.1f} {y} {x + r * .7:.1f} {y - 1.6:.1f} {x + r * .8:.1f} {y - r * 1.7:.1f}Z", "#2a1d14"))
    # white head and hackles
    head = [(76, 41.6), (71, 37.6), (62, 33.6), (51, 31.6), (41, 32.2), (32, 35), (24.6, 39.6), (19.4, 46), (16.2, 53),
            (14.4, 60), (16.6, 63, 1), (15.8, 71), (17.4, 78), (20.6, 87, 1), (21.6, 85, 1), (24.4, 94.6, 1), (26.4, 88, 1),
            (29.6, 98.4, 1), (32.4, 90, 1), (36, 96, 1), (37, 90.6, 1), (41, 100.6, 1), (43, 88, 1), (47, 94, 1), (49.4, 87, 1),
            (53.6, 94.6, 1), (56.6, 87, 1), (61.6, 96, 1), (64.6, 87.4, 1), (69.4, 93, 1), (74.4, 101, 1), (76, 91, 1),
            (81.6, 95.6, 1), (79.4, 87), (75.4, 80), (71.6, 73.4), (70.6, 67.6), (71.8, 62.6), (76, 58, 1)]
    k.add(path(sm(head), k.lin([(0, "#ffffff"), (.55, "#f1ece4"), (1, "#e2dacd")])))
    shade = [(40, 36, 21, 53, 4, 1), (34, 45, 17.4, 63, 3, 1.1), (30, 52, 18, 74, 2, 1.1), (38, 52, 22, 70, 3, 1.2),
             (44, 56, 24, 76, 4, 1.2), (36, 64, 24, 86, 2, 1.2), (48, 60, 28, 82, 5, 1.2), (54, 61, 34, 80, 5, 1.2),
             (44, 72, 31, 90, 2, 1.2), (60, 63, 40, 80, 5, 1), (64, 66, 47, 82, 4, 1), (22, 76, 25, 90, 0, .9),
             (47, 77, 39, 92, 2, .9), (54, 78, 50, 90, 1, .8), (62, 76, 62, 91, 0, .8), (68, 76, 72, 92, 0, .8),
             (27, 42, 18, 56, 2, .8), (72, 78, 79, 90, 0, .7), (58, 72, 55, 84, 0, .7)]
    k.add(slivers(shade, "#a59b90", .75),
          slivers([(x + 2, y + 1.4, x2 + 1.6, y2 - 3, b, w * .5) for x, y, x2, y2, b, w in shade[:11]], "#4c423b", .6))
    # throat shadow under the bill, brow and eye
    k.add(path(sm([(74.6, 60.8, 1), (66, 60), (56, 58.4), (48, 59.4, 1), (56, 61), (63, 63.6), (68, 68), (70.8, 73, 1),
                   (70.6, 67), (72, 63)]), "#a3978b"),
          path(sm([(76, 60.4, 1), (68, 59.6), (59, 58.2, 1), (65, 61.4), (69, 64), (71, 67, 1), (72, 63.4)]), "#4b4038"),
          path(sm([(35, 41.6, 1), (43, 39.8), (51, 39.4), (59, 41), (68, 43.4, 1), (62.4, 45), (58.4, 48), (53, 50.4),
                   (47.4, 48.6), (42.6, 44.4)]), "#5a4c42"),
          path(sm([(43, 42, 1), (50, 40.4), (57, 41.6), (62, 43.4, 1), (57.4, 47.4), (52.4, 49.4), (47.4, 47)]), "#2a211c"),
          circle(52.4, 45, 3.5, "#0f0c0a"), circle(52.6, 45, 2.8, "#f2cf3a"), circle(53.1, 45, 1.45, "#0b0908"),
          circle(52.4, 44.2, .45, "#ffffff"), path("M46 41.6C50 40.4 55 40.8 60.6 43.4C55 42.6 50.6 42.4 46 41.6Z", "#f4efe7"))
    # bill: yellow cere and gape, orange hook
    k.add(path(sm([(50, 54.2, 1), (55, 54), (61, 52.8), (67, 51.2), (70, 46), (72, 42), (76, 41.8), (80, 44.4), (85, 48.6),
                   (87.6, 54), (87.4, 61), (84, 69.4, 1), (82.8, 64), (80.8, 60.6), (75, 58.4), (68, 56.8), (60, 56.8),
                   (54, 57)]), k.lin([(0, "#e3cf4a"), (.5, "#f4ba20"), (.8, "#ee9414"), (1, "#f0b83a")], x2=1, y2=0)),
          path(sm([(56, 56.4, 1), (66, 56.6), (75, 58.4), (81, 61.4, 1), (75, 62.4), (67, 60.6)]), "#b9852c"),
          path("M52 55.4C59 55.6 66 54.6 72 56.4C77 57.8 80.6 59.4 82.2 63", "none", stroke="#6d4313", sw=.8, cap="round"),
          path("M71.6 49.4C73 47.2 75.4 46.8 76 47.4C75.4 49.2 73.4 50.2 71.6 49.4Z", "#2b1a08"),
          path("M77 42.6C82.4 45.4 86.6 50.6 86.6 58C84.6 52 81.4 47 77 42.6Z", "#fbe08a", .8))
    k.add(boxes("#a9a9b4"))
    k.add(ln(88, 218, 25, "TENNESSEE", 25, "#101010", OLDSERIF, "700"),
          ln(87, 217, 24, "TENNESSEE", 25, "#f4f4f6", OLDSERIF, "700", stroke="#101010", sw=1.4),
          ln(116, 186, 32.4, "WWW.EAGLES.ORG", 7.6, "#ffffff", SANS, "700"))
    stk(k, "AE", 117, 42, 67, 20)
    dies(k, "0000", 154, 36, 41, 69, 28)
    k.over(ln(64, 237, 132, "IN GOD WE TRUST", 21, "#f4f4f6", OLDSERIF, "700", stroke="#101030", sw=1.6))


@tn("Dollywood Foundation")
def dollywood(k):
    k.face = k.lin([(0, "#f3cd86"), (.28, "#f6d265"), (.5, "#f6dc6c"), (.6, "#f3e3b0"), (1, "#dfe6e6")])
    # sunset behind blue ridges in watercolour
    k.add(ellipse(84, 74, 40, 22, k.rad([(0, "#ef6a55", .95), (.5, "#f39a58", .7), (1, "#f6d265", 0)], r=.5)),
          path(sm([(56, 82, 1), (74, 79), (92, 76.4), (110, 78), (130, 82), (150, 79), (176, 83), (204, 80), (232, 84),
                   (262, 81), (300, 84, 1), (300, 150, 1), (56, 150, 1)]),
               k.lin([(0, "#aebfd0"), (.5, "#c3d0d8"), (1, "#e2e8ea")]), .9),
          path(sm([(56, 92, 1), (74, 89), (94, 93), (116, 97), (140, 92), (166, 98), (196, 93), (226, 99), (258, 94),
                   (300, 98, 1), (300, 126, 1), (56, 126, 1)]), k.lin([(0, "#6d98bb"), (1, "#c9d8e2", .3)])),
          path(sm([(56, 98, 1), (72, 96), (90, 101), (112, 107), (140, 104), (170, 110), (204, 106), (240, 111),
                   (300, 106, 1), (300, 134, 1), (56, 134, 1)]), k.lin([(0, "#2f6ba0"), (1, "#a9c4d6", .2)]), .85),

          rect(70, 126, 230, 24, k.lin([(0, "#ffffff", 0), (.6, "#eef2f3", .95), (1, "#eef2f3")])))
    # a smiling woman with big swept-up blond hair and a denim jacket (nobody in particular)
    skin, blond, deep, light = "#f0bda6", "#dcae6c", "#b07f43", "#f6deaa"
    k.add(path(sm([(20, 18), (30, 15), (41, 16.6), (53, 15.8), (63, 20), (67.4, 28), (66, 34), (73, 38), (77.4, 47),
                   (77, 58), (75, 68), (71, 80), (68, 92), (67, 104), (64, 114), (68, 124), (74, 131, 1), (62, 130), (54, 122),
                   (50, 112), (44, 100, 1), (22, 100, 1), (18, 112), (17, 124), (20, 134, 1), (10, 126), (4.4, 114), (3, 102),
                   (5, 92), (1.6, 80), (1.8, 66), (4, 52), (8, 38), (13, 26)]), deep),
          path(sm([(23, 100, 1), (42, 108, 1), (40, 122), (46, 132), (51, 151, 1), (20, 151, 1), (17, 126)]), "#dd9f88"),
          path("M24 101C28 110 35 116 43 117L42 124C33 122 25 114 23 106Z", "#bd7a66", .7))
    # jacket
    k.add(path(sm([(-2, 108, 1), (5, 107), (12, 112), (18, 123), (28, 137), (38, 151, 1), (-2, 151, 1)]), "#3f7eae"),
          path(sm([(38, 116, 1), (46, 113), (56, 118), (66, 128), (75, 139), (82, 151, 1), (48, 151, 1), (43, 136), (38, 126)]),
               "#3f7eae"),
          path(sm([(5, 107.4, 1), (12, 112), (18, 123), (28, 137), (37, 151, 1), (25, 151, 1), (13, 134), (6, 121)]), "#6da3cb"),
          path(sm([(38, 116, 1), (46, 113.4), (54, 119), (56, 130), (54, 140, 1), (47, 135), (41, 127)]), "#6da3cb"),
          path("M7.4 111C9 123 17 137 27.6 150M46.4 115.6C52 120 54 129 53 137M60 124C66 131 71 140 74 150", "none",
               stroke="#dbe8f2", sw=.5))
    # face, turned a little to the right
    k.add(path(sm([(23, 74), (30, 66), (44, 64), (57, 67), (65.6, 76), (65.4, 86), (62.4, 95), (57.6, 105), (51, 112.4),
                   (44.6, 115), (37, 112.6), (29.6, 105.6), (24.4, 96), (22, 85)]), skin),
          ellipse(31, 91, 6.4, 5.2, "#e78f86", .24, rotate=20), ellipse(59.6, 93, 4, 5, "#e78f86", .24, rotate=20))
    # brows, eyes, nose, smile
    k.add(path("M32.4 71.4C36 67.8 42 68 46.4 71.4C41.6 69.8 37 69.8 32.4 71.4ZM54.6 74.6C58 72 62 72.6 65 76.4"
               "C61.6 74.2 58 73.8 54.6 74.6Z", "#8a5a34"))
    for x, y, r, s in ((40, 76.6, 10, 1), (58.6, 80.4, 12, .86)):
        k.add(f'<g transform="translate({x} {y}) rotate({r}) scale({s} 1)">'
              + path("M-5.4 .6C-3 -2.8 3 -2.8 5.4 .8C2.6 3 -2.8 3 -5.4 .6Z", "#fffaf5")
              + circle(0, .2, 2.3, "#4f7b8c") + circle(0, .2, 1.15, "#15100e") + circle(.8, -.6, .5, "#ffffff")
              + path("M-6.6 .2C-3.4 -4.2 3.4 -4.2 6.2 1.2C3 -2.4 -3 -2.4 -5.4 .6Z", "#1d1310")
              + path("M-6.6 .2L-8 -1.4M-5.4 -1.4L-6.6 -3.2", "none", stroke="#1d1310", sw=.7, cap="round")
              + "</g>")
    k.add(path("M50.4 78C50 84 51.6 88 52.6 91.4C52.8 93.4 50.6 94.6 48.6 94.4", "none", stroke="#c98473", sw=.9, cap="round"),
          path("M45.4 91.4C44 92.4 44.4 94 45.8 94.2", "none", stroke="#c98473", sw=.8, cap="round"),
          path("M34.8 97.4C39 97.6 42.4 97.8 45 98.8C46.6 98.4 48 98.8 49 99.6C51 100 53 100.6 55 101"
               "C52.6 105.8 48.8 108 44.6 106.8C40.4 105.6 37 102 34.8 97.4Z", "#d62e68"),
          path("M37.4 98.8C42 100 47.6 101 53 101.6C50.4 104 46.8 104.6 43.6 103.6C41 102.8 39 101 37.4 98.8Z", "#fffafa"),
          path("M32.6 95.6C33 97 33.8 98 35 98.6M56.6 99.4C56.4 100.6 55.8 101.4 55 101.8", "none", stroke="#c98473", sw=.7,
               cap="round"))
    # the hair: crown, sweep across the brow, and long side locks
    k.add(path(sm([(20, 18.6), (30, 15.6), (41, 17.2), (53, 16.4), (62.6, 20.6), (66.4, 28), (65, 34), (72, 38.4),
                   (76, 47), (75.6, 57), (73.6, 67), (70, 80), (67.4, 92), (66.6, 103), (63, 113, 1), (63.4, 100), (65.4, 88),
                   (66.8, 76), (64.4, 69), (57, 66), (47, 66), (37, 67.4), (28, 71), (23.6, 78), (22.6, 89), (22, 100),
                   (17.6, 112), (16.8, 124, 1), (10, 116), (6.8, 104), (9, 92), (6, 80), (5.6, 66), (7.4, 52), (10.4, 38),
                   (14.6, 26)]), blond))
    k.add(slivers([(10, 62, 24, 26, -4, 2.2), (14, 70, 40, 30, -5, 2.4), (22, 66, 56, 32, -4, 2.2), (30, 66, 68, 42, -4, 2),
                   (44, 65, 74, 50, -3, 1.8), (8, 84, 14, 50, -3, 1.6), (12, 112, 20, 82, 3, 1.6), (71, 76, 74, 54, 2, 1.4),
                   (64.6, 108, 69, 82, 1, 1), (26, 24, 50, 20, -4, 1.4), (56, 20, 64, 32, -3, 1.3), (16, 98, 20, 78, -2, 1.2)],
                  deep, .75),
          slivers([(13, 58, 32, 24, -5, 1.6), (18, 68, 48, 28, -6, 1.8), (26, 67, 62, 35, -5, 1.6), (36, 66, 71, 44, -4, 1.5),
                   (52, 65.4, 75, 52, -3, 1.2), (8.6, 76, 12, 46, -2, 1.2), (10, 110, 15, 84, 2, 1.1), (15, 118, 21.6, 88, 3, 1.2),
                   (68, 92, 73, 64, 2, 1), (20, 24, 40, 18.6, -3, 1.2), (46, 18, 61, 25, -3, 1.2), (40, 24, 60, 32, -5, 1.2)],
                  light, .95),
          path("M13 100C10 114 13 127 22 137C18 126 16.6 114 18.6 103Z", light),
          path("M57 104C55 118 60 128 70 132C62 124 60 114 60.6 102Z", light))
    k.add(boxes("#6d6a58", "tl bl br"), year("18", INK))
    blue = "#2f6f9f"
    k.add(ln(98, 200, 33, TN, 27, blue, "'Savoye LET','Snell Roundhand','Apple Chancery',cursive", "700", stroke=blue, sw=.7),
          path("M95 31C89 35 84 31 85.6 26C87 21.6 94 21.6 94 26C94 29 90 29 89.8 26.6M85 32C80 29 74.6 31 75 34"
               "C75.6 37 80 36 79.4 33.4M82 29C80.6 26.6 80.8 24.4 82.4 23", "none", stroke=blue, sw=1.1, cap="round"),
          path("M204 27C210 31 217 29 216.4 23.6C215.8 19 208.8 19.6 209.4 24C210 26.6 213.2 26 212.8 23.6M217 30"
               "C222 27 227.4 29.6 226.8 32.6C226 35.4 222 34 222.8 31.6M219.4 26.6C221 24.4 221 22.4 219.8 21", "none",
               stroke=blue, sw=1.1, cap="round"))
    # the stacked I has slab serifs, as on the plate
    k.over(path("M92.4 45H110.6V48.6H104V71H110.6V74.6H92.4V71H99V48.6H92.4Z", INK))
    k.over(text(106.6, 111, "L", 40, INK, "700", SANS, sx=.72))
    dies(k, "0000", [143, 179, 215, 251], top=43, h=69, w=28)
    k.over(ln(102, 200, 134.6, "Dolly Parton's", 18, "#e6323f", "'Bradley Hand','Segoe Print','Marker Felt',cursive", "700",
              stroke="#ffffff", sw=1.6),
           ln(75, 229, 149 - 1.4, "IMAGINATION LIBRARY", 16, INK, OLDSERIF, "700", stroke="#eef2f3", sw=2))


def _note(x, y, s=1, r=0):
    """A music note standing in for a leaf: a tilted oval head, stem and flag."""
    return (f'<g transform="translate({x} {y}) rotate({r}) scale({s})">'
            + path("M2.6 -2.4L4.6 -11.4C6 -8.2 9 -7.4 8.4 -3.6C7.6 -5.6 5.8 -6 5 -6.4L3.6 0Z", "#3f9b3a", stroke=INK, sw=.7,
                   join="round")
            + f'<ellipse rx="3.7" ry="2.7" transform="rotate(-38)" fill="#4fae3f" stroke="{INK}" stroke-width=".7"/></g>')


@tn("Animal Friendly")
def animal_friendly(k):
    k.face = k.lin([(0, "#55a6e2"), (.6, "#6fb7ea"), (1, "#8fc8ee")])
    # a white swell of cloud on the right, green hill below
    k.add(path(sm([(108, 150, 1), (113, 104), (124, 78), (142, 60), (166, 50), (196, 44), (236, 37), (272, 33),
                   (302, 28, 1), (302, 152, 1)]), "#f3f7fc", .55),
          path(sm([(114, 150, 1), (120, 104), (131, 82), (148, 65), (172, 55), (204, 49), (240, 43), (274, 39),
                   (302, 34, 1), (302, 152, 1)]), "#f4f8fc"),
          path(sm([(-2, 100, 1), (40, 99.6), (90, 100), (130, 104), (170, 111), (204, 121), (232, 132), (256, 144),
                   (268, 152, 1), (-2, 152, 1)]), k.lin([(0, "#3fa436"), (.7, "#4aa63e"), (1, "#8cc878")], x2=1, y2=0)),
          slivers([(x, 101, x + (x * 3 % 5) - 2, 95 + x * 5 % 4, 0, .7) for x in range(9, 44, 3)]
                  + [(x, 102, x + 1, 97 + x % 3, 0, .7) for x in range(94, 116, 4)], INK))
    # carved tree with notes for leaves
    bark, ink = "#d8894a", INK
    k.add(path(sm([(-2, -2, 1), (8, -2, 1), (7.6, 14), (7.4, 28), (8, 44), (7.6, 58), (6.4, 68), (6, 82), (6.6, 98), (10, 103),
                   (17, 104.6), (22, 108, 1), (14, 107.6), (7, 106.4), (10, 111), (16, 115, 1), (8, 113), (3, 112),
                   (-2, 113, 1)]), bark, stroke=ink, sw=.8))
    for d in ("M6 14C16 9 26 6 33 -2L42 -2C36 6 24 13 7 22Z", "M6 27C18 24 26 20 33 13C37 8 42 6 46 5C42 10 37 15 31 21C25 28 16 31 7 33Z",
              "M7 42C22 38 40 27 54 16C62 10 70 8 76 12C80 15 82 12 81 8.6C80 6 77 6 75 8.4C72 6 76 3.8 79.6 4.6C85 6 85.4 12 82 14.6"
              "C78 17.4 74 15 71 13.4C64 11.4 58 18 52 23C38 34 22 43 8 48Z",
              "M7 55C22 51 38 46 50 38C46 44 38 49 28 52.6C20 55 14 57 8 63Z"):
        k.add(path(d, bark, stroke=ink, sw=.8, join="round"))
    k.add(path("M4.4 14.8L8.4 13L8.4 21L4.4 22ZM4.4 27.8L8.4 26.8L8.4 32L4.4 33.6ZM4.4 43L8.4 41.8L8.4 47.2L4.4 49ZM4.4 56L8.4 54.8L8.4 62L4.4 64Z", bark))
    k.add(path("M2 12C5 16 1 20 4 24M4.6 34C-1 38 4 44 5 48C5 53 1 55 0 52M1 60C5 64 1 68 4 72M0 78C4 78 4 84 0 84M4 88C1 92 5 96 1 100",
               "none", stroke=ink, sw=.8, cap="round"))
    for a in ((5, 2, .9, -20), (18, 1, .8, 10), (11, 38, .95, 0), (27, 31, .9, -14), (27, 44, .95, 4), (13, 51, .95, 0),
              (38, 36, .95, 4), (46, 14, 1.15, 20), (49, 29, .95, 8), (62, 17, .95, 6), (55, 38, .95, 6), (44, 47, .9, 6),
              (37, 51.6, .95, 0), (28, 54.4, .95, 0), (14.6, 63.6, .95, 0), (40, 2, .8, 6)):
        k.add(_note(*a))
    # golden retriever, head down, licking the cat
    gold, shade = "#f2ac33", "#d98f1f"
    hind = [(74, 31), (80, 27.4), (87, 27), (93.6, 30.6), (99, 36), (102.6, 41, 1), (102, 42.6, 1), (105.6, 46, 1), (105, 47.4, 1),
            (108.6, 50.6, 1), (107, 51.4, 1), (108.4, 55.6, 1), (106.4, 55, 1), (106, 59, 1), (104, 57.6, 1), (103, 61, 1),
            (101.4, 60, 1), (102, 66), (103.6, 72), (105.6, 79), (107, 87), (106.4, 95), (107, 100), (108, 103.6), (105, 104.6),
            (99, 104.4), (97.6, 102.4), (99.6, 98.6), (99.8, 91), (98.6, 85), (95.6, 80, 1), (90, 60, 1)]
    k.add(path(sm(hind), gold, stroke=ink, sw=.9, join="round"),
          path("M101 101.6L100.8 104.2M103.4 101.6L103.4 104.4M95.4 72C94.6 76 95 79 95.8 80.6", "none", stroke=ink, sw=.6, cap="round"))
    body = [(60, 60, 1), (63, 46), (66.6, 38), (72, 32), (79, 30), (86.6, 32), (92.4, 38), (96.6, 47), (98.8, 56), (97.6, 64),
            (95.4, 71), (94.4, 77), (94.4, 82, 1), (95.4, 85, 1), (93.8, 86.4, 1), (94.8, 90, 1), (93.2, 91.6, 1), (94.4, 96, 1),
            (92.8, 98, 1), (93.4, 103, 1), (92.2, 105, 1), (93, 111), (93.8, 117), (89, 118.6), (84.4, 116.6), (86, 112),
            (87, 104), (87.4, 96), (80, 88, 1), (66, 97, 1), (55, 97, 1), (54, 91, 1), (56, 92, 1), (54.8, 86, 1), (57, 86, 1),
            (56, 76, 1)]
    k.add(path(sm(body), gold, stroke=ink, sw=.9, join="round"),
          slivers([(91, 74, 91.6, 92, -1, .8), (89, 96, 89.6, 110, 0, .6), (60, 84, 61, 94, 0, .7), (92, 44, 95, 54, 1, .6)], shade))
    # bandana
    k.add(path("M55 67.4C54.6 73 53.6 78 50.4 81.6C57 80.6 64 82.4 69.4 80C66 77 62 72 60 68Z", "#dd2f2a", stroke=ink, sw=.8, join="round"),
          path("M57 70C56.4 74 55.6 76.6 54 78.8C59 78 63.6 79.4 67 78.4", "none", stroke="#fff", sw=.5))
    # head: skull and muzzle, then the two feathered ears
    k.add(path(sm([(64.4, 47), (69.6, 42.6), (76, 41.2), (82, 42.6), (86, 47), (87.4, 56), (87, 64), (84.6, 71), (81, 75.4),
                   (77.4, 76.8), (74.6, 75.6), (71.6, 76.8), (68, 75.2), (64.6, 70.6), (62.4, 63), (62, 55)]), gold, stroke=ink, sw=.9),
          path(sm([(65, 44.6, 1), (60, 44.6, 1), (60.4, 46, 1), (56.6, 48), (54, 52, 1), (52.4, 52.6, 1), (52.6, 54.4, 1), (49.6, 57, 1),
                   (49, 61.6), (50.6, 65, 1), (52.4, 65, 1), (54, 68, 1), (55.6, 67.6, 1), (58, 72, 1), (59, 71.4, 1), (61.6, 74.6, 1),
                   (62.4, 73, 1), (64, 74, 1), (64, 70), (62.6, 65), (61.8, 58), (62.4, 52), (64.6, 48.6)]), "#eda62f", stroke=ink, sw=.9,
               join="round"),
          path(sm([(82, 43, 1), (88, 44.6, 1), (87.4, 45.8, 1), (91.6, 48.6), (93.6, 53, 1), (95.6, 54, 1), (95.2, 56, 1), (97.4, 59),
                   (96.4, 64.6, 1), (95, 65, 1), (94.4, 69, 1), (92.6, 69, 1), (91.4, 73, 1), (89.6, 72.4, 1), (87.4, 75.4, 1),
                   (86.6, 73, 1), (85.4, 73.6, 1), (85.6, 69), (86.8, 63), (87, 56), (85.8, 51), (83.8, 48.4)]), "#eda62f", stroke=ink, sw=.9,
               join="round"))
    k.add(slivers([(53, 58, 57, 68, 1, .5), (56, 53, 60, 68, 2, .5), (92, 56, 90, 68, -1, .5), (89, 52, 89, 66, -2, .5),
                   (72, 46, 71, 53, 0, .4), (78, 46, 79, 53, 0, .4)], shade),
          path("M65.2 57.6C66.6 60.4 69.6 61 71.4 59.6M83.8 57.2C82.6 60 79.6 60.8 77.8 59.4", "none", stroke=ink, sw=1.1, cap="round", join="round"),
          path("M66.6 54.4C67.6 53.4 69 53.2 70.2 53.8M82.6 54.2C81.6 53.2 80.2 53 79 53.6", "none", stroke=shade, sw=.8, cap="round"),
          path("M65 67.4C65 72 68 76 71.6 76.4C73.4 76.4 74.6 75 74.6 73.4M84.2 67C84.4 71.6 81.4 76 77.6 76.4"
               "C75.8 76.4 74.6 75 74.6 73.4", "none", stroke=ink, sw=1, cap="round"),
          path("M70.8 69.4C70.8 67.4 73 67.2 74.6 67.2C76.2 67.2 78.4 67.4 78.4 69.4C78.4 72 76 73.8 74.6 74C73.2 73.8 70.8 72 70.8 69.4Z", ink),
          path("M72.6 68.8C73.8 68.2 75.4 68.2 76.6 68.8", "none", stroke="#cfcfd8", sw=.6, cap="round"))
    # tuxedo cat curled on the grass
    white = "#f6f6fa"
    k.add(path(sm([(36, 111, 1), (36, 116), (39, 121), (45, 123.6), (53, 123.6), (60, 121.8), (66, 121.4), (71, 121), (72, 118.4),
                   (71, 116), (74, 117), (80, 120), (85, 122), (89, 125), (92.4, 125), (93, 122.4), (90, 120.4), (86, 118.4),
                   (83, 116.6), (86.4, 111), (87.6, 104), (86.4, 96, 1), (74, 97, 1), (60, 104, 1)]), white, stroke=ink, sw=.9),
          path(sm([(70, 98, 1), (64, 93.4), (57, 91.4), (50, 92.8), (43, 97), (38, 103), (35.6, 111, 1), (40, 111, 1), (43, 112.4, 1),
                   (46, 112, 1), (49, 114, 1), (52, 114, 1), (55.6, 115.4, 1), (60, 113), (66, 111.6), (72, 111.8), (77, 112.6), (81.6, 111),
                   (83.6, 107.6), (81.4, 103.4), (77, 100.4)]), ink),
          path("M46 118C50 118.8 58 116.4 62 118C65.6 119.6 64.6 125.4 60.4 126C57.6 126.4 55 126 54 124.4C56.6 124.4 59.4 123.6 60 122"
               "C60.4 120.4 58 120 55 120.4C51 121 47 120.4 46 118Z", white, stroke=ink, sw=.8),
          path("M60.4 126C57.6 126.4 55 126 54 124.4C56.6 124.4 58.6 123.8 59.4 122.8C60.6 123.6 60.8 125 60.4 126Z", ink),
          path("M71 112.4C70.8 114 71 115.4 71.6 116.4M61.4 113.4C60.8 115 60.6 116.4 61 117.6", "none", stroke=ink, sw=.8, cap="round"),
          path("M78 114.4C80 117 85 118 89 118.4L88.4 120.8C84.6 119.8 80 118.4 78 114.4Z", ink),
          circle(91, 119.4, 2.7, white, stroke=ink, sw=.8), ellipse(91.2, 120.2, 1.1, .8, "#3a3036"),
          circle(89.7, 118.6, .4, "#3a3036"), circle(91, 117.9, .4, "#3a3036"), circle(92.3, 118.5, .4, "#3a3036"))
    k.add(path(sm([(70, 90, 1), (70.4, 95), (74, 98.6), (79.6, 100), (85, 98), (88.4, 93), (88, 88), (85.6, 84.4), (84.4, 76.4, 1),
                   (80, 81), (74, 83), (65, 85, 1), (67, 88.4)]), white, stroke=ink, sw=.9, join="round"),
          path(sm([(70, 90.2, 1), (67, 88.4), (65, 85, 1), (70, 84.6), (75, 82.8), (80, 81), (84.4, 76.4, 1), (85.8, 81), (86, 86, 1),
                   (83, 85.4), (79, 86.4), (76.8, 90, 1), (73.4, 89.6)]), ink),
          path("M66.6 85.8C68 88 69.6 89 71.4 88.6L71.8 86.2ZM84 78.4C82.6 80 81.8 81.6 82.2 83.2L84.8 82.6Z", "#e59ab8"),
          path("M75.8 92.6C77 94 79 94 80.2 92.8M83.4 90.6C84.8 90.6 86 89.4 86 87.8M82.6 94.6C83 95.6 84.4 95.8 84.8 95"
               "C85.4 96 86.8 95.6 87 94.4M75 96L70.6 97M75.4 97.4L71.6 99.4", "none", stroke=ink, sw=.8, cap="round"),
          path("M83 92.8L85.8 92L84.8 94.8Z", "#e2789c"))
    k.add(path("M71.2 75.8C73.4 77 75.8 77 78.2 75.8C78.8 79 79 82 77.6 83.6C75.4 85.6 71.6 85.2 69 84.2C71 82 71.6 79 71.2 75.8Z",
               "#f0559a", stroke=ink, sw=.8, join="round"), path("M75 76.8L74.6 81", "none", stroke="#b52d6c", sw=.8, cap="round"))
    k.add(boxes("#8a7d74", "tl tr"), rect(256, 121, 32, 24, "none", rx=5, stroke="#9a9a9a", sw=.7), boxes("#2f7a2c", "bl"))
    k.add(ln(97, 238, 30, TN, 27, INK, "Noteworthy,'Segoe Print','Marker Felt',cursive", "700", style="italic"))
    stk(k, "SN", 125, 39, 68, 19)
    dies(k, "0000", [162, 198, 234, 270], top=39, h=70, w=28)
    k.over(rect(95.6, 114, 147, 17.4, "#0e0e0e"),
           ln(98, 240.6, 129.2, "SPAY/NEUTER SAVES LIVES", 17, "#ffffff", BLOCK, "400"))


@tn("Alpha Phi Alpha")
def alpha_phi_alpha(k):
    k.face = "#282828"
    gold = "#c39a3c"
    # shield quartered gold and black under a helm, with mantling and a scroll
    k.add(path("M20 71H42.6V82C42.6 90 38 94.6 31.3 96C24.6 94.6 20 90 20 82Z", "#1a1a1a", stroke=gold, sw=.9),
          path("M20.4 71.4H31.3V79.6H20.4ZM31.3 79.6H42.2V84.4H31.3ZM20.4 84.4H31.3V95.6C25 94 20.8 90 20.4 84.4Z", gold),
          path("M20.4 79.6V78.4H23V79.6H25.6V78.4H28.2V79.6H31.3M31.3 79.6V78.4H34V79.6H36.8V78.4H39.6V79.6H42.2", "none", stroke=gold,
               sw=.7),
          star(25.8, 75, 2.6, "#f3ead0"), star(36.8, 75, 2.6, "#f3ead0"), star(31.3, 89, 3, "#f3ead0"),
          path("M27.6 70.4C27.4 65 28 61.4 32 60.6C35.4 61 36.4 64 35.6 67L37 70.4Z", "#77777b"),
          path("M28 65.2L34 64.4M28.2 67L33.4 66.6", "none", stroke="#2a2a2a", sw=.7))
    for s in (1, -1):
        k.add(f'<g transform="translate(31.3 0) scale({s} 1)">'
              + path("M5.6 69C7 65 10 66 10.6 62.6C8 63.6 6.6 61.6 8.4 59.4C10.6 60 12 57.6 9.6 55C13 55.4 13.4 59.6 11.6 62"
                     "C15 61.6 17 65 16 69C15 73 12.6 74 12.8 79C15 77 16 79 14.8 81C13.4 83.6 13.6 85.4 15.4 87.4C12.6 87.6 11.6 84 12 80"
                     "L12.2 70.4Z", gold) + "</g>")
    k.add(path("M27 53L36 58.6M36 53L27 58.6", "none", stroke=gold, sw=.8), circle(26.4, 51.8, 1.6, "#cf2f45"),
          circle(36.6, 51.8, 1.6, "#cf2f45"),
          path("M16 93.4C21 97 26 95.6 31.3 98.6C36.6 95.6 41.6 97 46.6 93.4L45.4 98.4C41 100 36.4 98.6 31.3 101.6C26.2 98.6 21.6 100 17.2 98.4Z", gold))
    k.add(boxes("#9c7d35"), ln(82, 220, 33.4, "TENNESSEE", 26, gold, ROUND, "700"))
    dies(k, "000", 114, 36, 43, 64, 27, "#e4dcc6")
    k.over(ln(83, 218, 126, "ALPHA PHI ALPHA", 16, gold, ROUND, "600"), ln(122.6, 177.6, 134, "FOUNDED IN 1906", 6.6, gold, ROUND, "500"))


@tn("Alpha Kappa Alpha")
def alpha_kappa_alpha(k):
    k.face = "#ef6d93"
    leaf = [(45.4, 48.6, 1), (50.6, 53), (54.4, 60), (56.8, 69, 1), (65, 67.8), (76, 70.4, 1), (72.4, 77), (70, 87), (64.6, 94), (56, 98.4),
            (49, 103), (46.6, 109.6, 1), (39.6, 109.6, 1), (42.8, 103.4), (35, 98.4), (25.6, 94), (20.6, 87), (18.4, 77), (14.4, 70.4, 1),
            (25, 67.8), (34, 69, 1), (36.6, 60), (40.4, 53)]
    def inset(f, dy=1.2):
        cx, cy = 45.4, 80
        return [(cx + (p[0] - cx) * f, cy + dy * (1 - f) + (p[1] - cy) * f, *p[2:]) for p in leaf]
    k.add(path(sm(leaf), "#14552f", stroke="#0c0c0c", sw=2.6, join="round"),
          path(sm(inset(.95)), "none", stroke="#dfe9e2", sw=.6),
          path("M45.4 57C48.6 60.4 51 67.6 52 76.4L68.6 74C67 80 65.6 86.6 61.6 89.6C55.4 92.6 49 95.6 45.4 99.6C41.8 95.6 35.4 92.6 29.2 89.6"
               "C25.2 86.6 23.8 80 22.2 74L38.8 76.4C39.8 67.6 42.2 60.4 45.4 57Z", "none", stroke="#dfe9e2", sw=.6))
    for x, y in ((0, 53.6), (4.6, 60), (7, 66.6), (9.2, 73.2), (17, 72), (25.2, 72.6), (23.4, 80.6), (20.4, 88.2), (14, 93.2), (7, 97), (0, 102)):
        for s in ((1, -1) if x else (1,)):
            k.add(circle(round(45.4 + s * x, 1), y, 1.35, "#f0f3ef"))
    pink = "#f59ab4"
    k.add(text(45.4, 74.6, "K", 10.5, pink, "700", OLDSERIF), text(32.6, 83.6, "A", 10, pink, "700", OLDSERIF, rotate=-22),
          text(58.2, 83.6, "A", 10, pink, "700", OLDSERIF, rotate=22),
          arc(45.4, 78, 30.4, -35, 35, "1908", 18.5, "#141414", OLDSERIF, "700"),
          poly([(45.4, 80), (48, 85.6), (54, 86), (49.4, 90), (45.4, 94), (41.4, 90), (36.8, 86), (42.8, 85.6)], pink))
    # a garland of ivy over the motto line
    k.add(path("M95 126C93 124 95 121.6 97.6 122.6C100.6 124 102 128 108 127C124 121 136 129 150 122C164 129 178 121 192 127"
               "C198 128 199.4 124 202.4 122.6C205 121.6 207 124 205 126M100 128C104 131 110 130 114 127M200 128C196 131 190 130 186 127",
               "none", stroke="#123d25", sw=.9, cap="round"))
    for i, (x, y, r) in enumerate(((103, 125, -20), (112, 126, 15), (122, 123.4, -8), (132, 125.6, 12), (141, 123.6, -14), (150, 121.6, 0),
                                   (159, 123.6, 14), (168, 125.6, -12), (178, 123.4, 8), (188, 126, -15), (197, 125, 20))):
        s = 1.12 if i == 5 else .95
        k.add(f'<g transform="translate({x} {y}) rotate({r}) scale({s})">'
              + path("M0 -4.4L1.6 -1.6L5 -2L3.6 1L4.6 3.6L1.4 3.2L0 5L-1.4 3.2L-4.6 3.6L-3.6 1L-5 -2L-1.6 -1.6Z", "#4f9e78", stroke="#123d25", sw=.6,
                     join="round") + path("M0 -3L0 3.6M0 1L3.4 -.8M0 1L-3.4 -.8", "none", stroke="#123d25", sw=.35) + "</g>")
    k.add(boxes("#f7b3c4"), ln(85, 218, 27, TN, 32, INK, OLDSERIF, "400"))
    dies(k, "A0000", 99, 35.7, 43, 68, 28)
    k.over(ln(70, 232, 146.4, "ALPHA KAPPA ALPHA", 22, INK, OLDSERIF, "700", style="italic"))


@tn("Appalachian Trail")
def appalachian_trail(k):
    k.face = k.lin([(0, "#b9b2de"), (.35, "#c3c2e6"), (.6, "#dbe2f3"), (1, "#e6eef8")])
    green, blue, ink = "#5cb531", "#2a3f9b", "#0c0d0c"
    # trail emblem: sunrise over a ridge and a big A, in an open ring
    k.add(path("M41.8 113A36.6 36.6 0 1 1 97.8 113", "none", stroke=green, sw=5))
    fan = [(38.4, 82, 1), (39.4, 76), (43.6, 68, 1), (74, 71, 1), (46, 65.4, 1), (54, 58, 1), (74.6, 68, 1), (61, 55.8, 1), (71, 54.6, 1),
           (77, 67, 1), (74.6, 55, 1), (84.4, 58.6, 1), (80.6, 67.2, 1), (86.4, 60, 1), (93.4, 66.6, 1), (82.8, 70, 1), (94.4, 67.8, 1),
           (97, 72, 1), (83, 71.2, 1), (98.4, 74.4, 1), (99.4, 77.4, 1), (93, 75.6), (86, 77.8), (80, 78.4), (74, 75.4), (68, 72), (62, 71),
           (54, 74.4), (46, 79)]
    k.add(path(sm(fan), blue), circle(78.6, 71, 4.5, "#dfe5f4"),
          path("M67.6 78H71.8L95.6 115.6H86L82.6 110.6H73.8V121H65.8V110.6H56L52.8 115.6H43.6ZM69.6 89.6L61.8 102H77.4Z", blue))
    k.layers[-1] = k.layers[-1].replace("<path ", '<path fill-rule="evenodd" ')
    # far hills, then the black foreground
    k.add(path(sm([(130, 150, 1), (134, 129), (146, 127.6), (160, 126.4), (172, 124.6), (184, 126), (200, 125.4), (216, 122), (240, 121),
                   (300, 124, 1), (300, 150, 1)]), "#4d6a35"),
          path(sm([(150, 150, 1), (168, 137), (184, 131), (206, 125), (222, 119.6), (236, 121), (250, 118.6), (262, 120), (276, 117.4),
                   (300, 118, 1), (300, 152, 1)]), "#28321d"),
          path(sm([(-2, 120, 1), (4, 121.6), (10, 120.8), (17, 120.6), (22, 118.8), (30, 119), (38, 118.4), (44, 117.2), (52, 117.6),
                   (58, 120.4), (64, 121), (68, 119.4), (74, 118.2), (81, 119.8), (84.6, 122.8), (85.6, 126, 1), (90, 124.8), (94, 126.6),
                   (101, 124.4), (106, 120.6), (111, 118.2), (118, 119), (124, 122.6), (130, 127, 1), (134, 129), (140, 133), (150, 138),
                   (156, 144), (160, 152, 1), (-2, 152, 1)]), ink))
    hiker = [(29.4, 62.4), (29.8, 60), (32, 58.4), (34.2, 59), (35.1, 61.4), (34.9, 64), (34.3, 66.4), (33, 68.4), (34.6, 71), (36.8, 75),
             (38.3, 79.6, 1), (35.6, 80.8, 1), (38, 83.4), (41.8, 85.4), (42.2, 83.2), (44, 82.8), (45.3, 85.4), (44.7, 88.2), (42, 88.9),
             (38.8, 88), (35.6, 85.6), (33.4, 82.4), (32.6, 80.4, 1), (31.6, 84.6), (33, 88), (33.4, 91.4), (36.2, 94), (39.6, 97.2), (40.4, 100),
             (38.6, 104.4), (36.2, 109.2), (36.1, 113), (38, 115.4), (39.8, 118), (39.8, 120, 1), (30.6, 120, 1), (30.7, 116.4), (32.4, 112),
             (33.6, 107), (33.7, 102), (31, 98.2, 1), (29.4, 104, 1), (24.6, 104.8, 1), (23.3, 109), (24, 114), (24.8, 120, 1), (20.2, 120, 1),
             (20.4, 114), (19.3, 109), (20.5, 103), (20.2, 97), (19.3, 90), (18.6, 88.8, 1), (15.2, 87, 1), (14.2, 88.4, 1), (13.4, 86.2, 1),
             (10.4, 86), (8.5, 84.6), (8.4, 81), (10, 79), (15.5, 78.8, 1), (15.4, 72), (17, 67.4), (19.6, 64.4), (23, 64), (26, 65.6), (28.8, 65.6)]
    k.add(path(sm(hiker), ink), path("M43.7 80.6L43 119", "none", stroke=ink, sw=1.2, cap="round"),
          path("M12.6 79L15.6 75.4", "none", stroke=ink, sw=.7))
    k.add(boxes("#7f9b52"))
    k.add(ln(72, 224, 28.6, "TENNESSEE", 26, INK, SLAB, "700", stroke=INK, sw=.5))
    stk(k, "AT", 130, 43, 67, 20)
    dies(k, "0000", [167, 203, 239, 275], top=42, h=68, w=28)
    k.over(ln(90, 206, 140, "appalachiantrail.org", 15.5, "#8cc25a", SLAB, "400"))


@tn("Atlanta Braves")
def braves(k):
    k.face = "#ebeeed"
    navy, red = "#2a344a", "#c8313d"
    k.add(rect(0, 0, 300, 39.6, navy), rect(0, 39.4, 300, 1.5, red), rect(0, 105.8, 300, 1.5, red), rect(0, 107.3, 300, 42.7, navy))
    k.add(boxes("#6f7888"), ln(67, 235, 30.4, "TENNESSEE", 31, "#ffffff", OLDSERIF, "400"))
    # plain script initial in the club's colours
    k.add(text(47, 94, "A", 60, red, "700", BRUSH, stroke=navy, sw=4.4))
    dies(k, "0000", 118, 35, 45, 56, 25, navy)
    k.over(ln(74, 230, 140, "Atlanta Braves", 33, red, BRUSH, "700", stroke="#ffffff", sw=3))


def _jig(cx, cy, s, sides, fill, rot=0, kn=1):
    """A jigsaw piece s across. `sides` runs top, right, bottom, left:
    1 a knob, -1 a socket, 0 a plain edge; `kn` scales the knobs."""
    out = ""
    for i, kind in enumerate(sides):
        a = math.radians(90 * i)

        def p(u, v):
            if abs(u) < .25:
                u, v = u * kn, v * (kn if v > 0 else 1)
            v = v * (kind or 1)
            x, y = u, -.5 - v
            return f"{x * math.cos(a) - y * math.sin(a):.3f} {x * math.sin(a) + y * math.cos(a):.3f}"

        if not out:
            out = f"M{p(-.5, 0)}"
        if kind:
            out += (f"C{p(-.3, -.07)} {p(-.2, -.08)} {p(-.11, -.04)}C{p(-.04, 0)} {p(-.05, .07)} {p(-.11, .13)}"
                    f"C{p(-.22, .27)} {p(-.1, .37)} {p(0, .37)}C{p(.1, .37)} {p(.22, .27)} {p(.11, .13)}"
                    f"C{p(.05, .07)} {p(.04, 0)} {p(.11, -.04)}C{p(.2, -.08)} {p(.3, -.07)} {p(.5, 0)}")
        else:
            out += f"L{p(.5, 0)}"
    return f'<path transform="translate({cx} {cy}) rotate({rot}) scale({s})" d="{out}Z" fill="{fill}"/>'


@tn("Autism Awareness")
def autism(k):
    k.face = "#eceef8"
    purple, red, blue = "#4a2090", "#e6353f", "#2869b5"
    k.add(rect(62, 0, 172, 21.6, purple))
    # two figures arching into a heart around a jigsaw piece
    left = [(14.6, 42.4, 1), (10.8, 51), (10.2, 62), (11.6, 76), (16, 92), (24, 104), (34, 111.4), (45, 114.6, 1), (36, 107), (29.4, 98),
            (25.4, 88), (24.6, 79), (27.6, 72.4), (34, 69), (40, 69.8), (45, 72.6, 1), (39.6, 68.2), (32, 66.4), (25, 67), (20.6, 67.2, 1),
            (22.2, 62.4), (21.4, 57.6), (18, 56), (15, 57.4), (13.4, 60.4, 1), (12.8, 52)]
    k.add('<g transform="translate(4 0)">', path(sm(left), red), f'<g transform="translate(90 0) scale(-1 1)">{path(sm(left), blue)}</g>',
          _jig(44.4, 93.4, 24.4, (1, 1, -1, -1), purple),
          arc(45, 102, 51, -25.5, 25, "support", 16.5, INK, SERIF, "400"),
          arc(101, 63, 90, 246.5, 281, "educate", 17.5, INK, SERIF, "400"),
          arc(-10, 63, 90.5, 78.5, 116.5, "advocate", 17, INK, SERIF, "400"), "</g>")
    # the row of jigsaw pieces along the bottom, back pieces first
    k.add(_jig(73, 136, 34, (1, 1, 1, -1), purple, -14, .8), _jig(223, 136, 34, (1, 1, 1, -1), purple, 14, .8),
          _jig(121, 133, 27, (1, 1, 1, 1), "#ee3a98", 40, .8), _jig(177, 133, 27, (1, 1, 1, 1), "#fbcd3b", 40, .8),
          _jig(96.6, 139.4, 40, (1, -1, -1, -1), "#23983a", 0, .7), _jig(147, 139.4, 38, (1, -1, -1, -1), "#1e96dd", 0, .7),
          _jig(203, 139.4, 40, (1, -1, -1, -1), "#fb2f33", 0, .7))
    k.add(boxes("#8b8d98", "tl bl br"), year("15", INK, box="#6b6d78"))
    k.add(ln(90, 208, 19.4, TN, 27, "#eceef8", OLDSERIF, "400"))
    stk(k, "AS", 108.6, 38, 68, 21)
    dies(k, "0000", [146, 182, 218, 254], top=36, h=71, w=29)
    k.over(rect(97, 134.6, 105, 17, purple), ln(111, 187, 148.8, "Autism", 20, "#eceef8", OLDSERIF, "400"))


def _shore(x0, x1, base, step, spread, seed=3):
    """A jagged far-shore treeline: conifer spikes and rounded crowns between x0 and x1."""
    d, x, i = f"M{x0} 112L{x0} {base}", x0, 0
    while x < x1:
        h = 2 + (i * seed * 7 % 11) / 11 * spread
        if i % 5 == 3:
            d += f"C{x} {base - h:.1f} {x + step * 1.6:.1f} {base - h - 1:.1f} {x + step * 1.7:.1f} {base:.1f}"
            x += step * 1.7
        else:
            d += f"L{x + step * .5:.1f} {base - h:.1f}L{x + step:.1f} {base:.1f}"
            x += step
        i += 1
    return d + f"L{x:.1f} 112Z"


def _crown(cx, cy, rx, ry, n, fill):
    """A leafy tree crown: a mass ringed with uneven sprays of leaves."""
    out = ellipse(cx, cy, round(rx * .9, 1), round(ry * .9, 1), fill)
    for i in range(n):
        a = 2 * math.pi * (i + (i * i % 5) * .13) / n
        f = .8 + (i * i * 7 % 11) * .022
        out += star(cx + rx * f * math.cos(a), cy + ry * f * math.sin(a), 4 + (i * i * 3 % 7) * .55, fill, inner=.66, rot=i * 40, points=6 + i % 3)
    return out


@tn("Friends of Bays Mountain")
def bays_mountain(k):
    navy, teal, sea, lake, gold = "#27477c", "#007c93", "#009cb6", "#00a3bb", "#ffc72c"
    k.face = "#fbab2d"
    k.add(rect(0, 17, 300, 18, "#f79429"), rect(0, 34, 300, 80, "#f47521"), circle(82.6, 31.6, 25.2, "#ffcb35"))
    # sunset water behind the far shore
    k.add(path("M-2 90C60 90 150 88 208 72C230 68 270 60 302 56L302 112L-2 112Z", "#e63c2e"),
          path("M120 98C160 96 206 92 250 85C274 82 290 82 302 82L302 112L120 112Z", "#f47521"))
    mount = [(-2, 65, 1), (8, 62), (20, 56.6), (32, 51.6), (38, 50), (44, 52, 1), (50, 48.8), (58, 47.4), (76, 46), (98, 42.6), (120, 39),
             (134, 36.8), (142, 36.4), (148, 37.4), (156, 43), (166, 46.6), (176, 49.6), (190, 49.6), (202, 48.8), (214, 49.6), (224, 51),
             (224, 70, 1), (190, 77), (150, 83.4), (100, 87.4), (40, 89.4), (-2, 90, 1)]
    k.add(path(sm(mount), navy),
          path(sm(mount[:19], close=False), "none", stroke=gold, sw=1.3),
          path("M45 51.6C40 56 33 60.4 26 61.4C34 58.6 39 54 42.6 51.6Z", gold),
          path("M184 50.4C172 55 150 54.6 131 57.8C150 56.8 174 58 184 50.4Z", gold),
          path("M34 67.6C44 63 52 60 58 55.6C70 51 84 50.4 98 46.6C104 47.6 110 45 116 45L131 46.8C126 48.6 122 49 120 49.4L146 46.4"
               "C140 51 132 52 127 55L118 60C104 58.6 98 64 90 63.4C78 62.6 70 67.4 60 66C50 65.4 42 68.6 34 67.6Z", teal),
          path("M132 63.6C142 61.4 148 61.6 156 58.6C162 60.6 172 57.6 180 58.6C188 56 194 54.4 202 54.4C200 58 192 58.6 188 60.6"
               "L202 63C190 64 186 67.6 178 67.4C168 71 152 70.6 144 69.4C146 67 138 66 132 63.6Z", teal),
          path("M-2 72C6 68 14 64 22 60C22 66 16 68 14 72C8 74 4 77 -2 78Z", teal))
    # near shore, right-hand trees and lake
    k.add(path("M-2 80L4 79L8 74.6L11 78.6L15 77L18 81L22 84L26 87.6L34 88.4L44 90L48 84L51 90L60 91L62 88L66 82.4L70 81.6L75 84L77 90L82 87"
               "L84 92L92 90L95 87L98 93L105 95L112 96L114.4 89.4L117 96L126 97L132 97.6L135 92L138 97L142 91L147 88L153 88.6L155 94L163 95L168 89.4"
               "L171 97L177 98L181 92L184 98L186 90L191 85.6L197 88L199 95L196 102L203 106L212 100L217 98.6L222 103L232 106L244 104L262 101L278 100L278 112L-2 112Z",
               sea))
    k.add(_crown(238, 58, 17, 28, 17, teal), _crown(222, 63, 17, 13, 13, teal), _crown(228, 76, 15, 9, 11, teal),
          _crown(236, 40, 14, 10, 11, teal),
          path("M247 60C249 80 249 94 246 106L253 106C251 92 252 76 253 60Z", teal), path(_shore(230, 266, 106, 4, 5), teal),
          _crown(288, 44, 40, 32, 22, navy), _crown(276, 22, 22, 14, 14, navy), _crown(266, 72, 18, 22, 15, navy), _crown(292, 78, 22, 17, 14, navy),
          path("M278 82C280 94 277 104 270 110L302 110L302 70L282 74Z", navy), path(_shore(264, 302, 104, 5, 7, 5), navy))
    k.add(rect(0, 109.6, 300, 12, navy), path("M-2 120C60 113.4 210 111.6 302 120L302 152L-2 152Z", lake))
    for x, y, w, h in ((60, 118, 150, 2.6), (150, 124, 150, 2.4), (0, 131, 96, 2), (228, 131, 74, 2.4), (30, 139, 110, 1.8), (190, 141, 112, 2),
                       (0, 146.4, 80, 1.6)):
        k.add(path(f"M{x} {y}C{x + w * .3:.0f} {y - h} {x + w * .7:.0f} {y - h} {x + w} {y}C{x + w * .7:.0f} {y + h} {x + w * .3:.0f} {y + h} {x} {y}Z",
                   "#07bccb", .85))
    k.add(boxes("#e8b93a"))
    title = "'Gill Sans','Trebuchet MS','Avenir Next',Arial,sans-serif"
    k.add(ln(70, 232, 28.4, "TENNESSEE", 27, navy, title, "800", "italic", stroke=navy, sw=.8))
    dies(k, "0000", 96, 36, 45, 58, 26, "#fff6da", stroke="#1c3560", sw=1.6)
    k.over(ln(103, 200, 128.4, "FRIENDS of", 16.4, gold, title, "800", "italic", stroke=gold, sw=.4),
           ln(76, 225, 143, "BAYS MOUNTAIN", 16.4, gold, title, "800", "italic", stroke=gold, sw=.4))


@tn("Children First")
def children_first(k):
    ink, yel, red, skin = "#251a4a", "#e2ea34", "#ea3034", "#c98a55"
    k.face = "#eff1fb"
    k.add(boxes("#a3a7b8", "tl tr br bl"))
    k.add(ln(70, 232, 29, "TENNESSEE", 31, ink, OLDSERIF, "400"))
    o = dict(stroke=ink, sw=1.1, join="round")

    def balloon(cx, cy, rx, ry, fill):
        return (f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{ink}" stroke-width="1.5"/>'
                + path(f"M{cx + rx * .3:.1f} {cy - ry * .66:.1f}C{cx + rx * .55:.1f} {cy - ry * .62:.1f} {cx + rx * .66:.1f} {cy - ry * .45:.1f} "
                       f"{cx + rx * .62:.1f} {cy - ry * .28:.1f}C{cx + rx * .48:.1f} {cy - ry * .3:.1f} {cx + rx * .36:.1f} {cy - ry * .46:.1f} "
                       f"{cx + rx * .3:.1f} {cy - ry * .66:.1f}Z", "#fff", stroke=ink, sw=.8)
                + path(f"M{cx - rx - 1.6:.1f} {cy - 4}C{cx - rx - 2.4:.1f} {cy} {cx - rx - 1.6:.1f} {cy + 4} {cx - rx} {cy + 7}", "none",
                       stroke="#8f86b8", sw=1, cap="round"))
    # strings first, so hands and balloons cover their ends
    k.add(path("M39 62C33 64 32 69 36 71C40 72.6 42 74 41.6 78M66 50C72 51 78 52 79.6 53.6C76 57 70 56 70.4 61C71 66 90 62 90.4 71"
               "C90.6 76 86 78 84 81M81 53C84 58 78 62 79 67C80 71 88 70 87 77", "none", stroke=ink, sw=.8, cap="round"),
          balloon(40, 50.6, 9, 11.2, yel), balloon(65.4, 36.4, 11.4, 13.4, red), balloon(82.4, 39, 11.8, 13.8, yel))
    # the boy
    k.add(path("M9 72.4C3 73 -2 77 -3 80L0 84L3.4 83L9.4 78.6Z", "#fff", **o),
          path("M33 80.6C37 79.4 42 82.4 44.4 86.4C44.8 88.8 42.6 89 41.4 87.4C40.6 89 38.4 89.2 37.6 87.4C35.6 86.6 34 84.6 32.6 82.4Z", "#fff", **o),
          path("M14 98L15.6 106L19 106L18.6 97.6ZM22 96.6L21.4 106L25 106L26.4 96Z", "#fff", **o),
          path("M18.8 105.6C19 109 18.6 113 13.6 113C9.6 113 7.6 109.6 9 107C10.4 105 13 106.4 15 106.6C16.4 106.4 17.2 105.8 18.8 105.6Z"
               "M20.4 105.6C20 109 21.4 113 26 113C30.4 113 32 109.6 30.6 107.4C29.2 106 27 107.6 25.2 107C23.4 106.4 22 105.8 20.4 105.6Z", ink),
          path("M9.6 88L10.4 99.4L18 98L18.4 93.6L19.4 97.6L27.6 96.6L29 88Z", red, **o),
          path("M15 72C11 71 7.4 72.6 6 75.4C6.6 77.8 8.6 79.6 11.4 79.4L13 78.6C12 82 10 86 8.4 88.4C15 89.4 23 89.6 30 89C30 85 29.6 82 28.8 79.6"
               "C30.4 81 32 82.4 33 82.4C34.8 81.4 36 78.6 35.6 76.4C33 74.8 30 74.6 28 74.4Z", yel, **o),
          path(sm([(15.4, 66), (18, 62), (24, 60.6), (29.4, 63.4), (30.4, 68.6), (27.6, 73.6), (22, 75.4), (17, 73)]), "#fff", **o),
          path(sm([(15.6, 70.4, 1), (13.8, 65), (15, 59.6), (19, 57.2), (23.4, 57.2), (26, 59.8, 1), (30.6, 61.4), (32.6, 66), (31.4, 71), (29.4, 73.4, 1),
                   (30, 69), (28, 65.4, 1), (25.6, 63.8, 1), (24.6, 64.8, 1), (24, 62.6, 1), (19.6, 63.4), (17, 66)]), ink),
          circle(20, 67, 1, ink), circle(24.8, 67, 1, ink), path("M17.8 69.4C19.4 73.4 25 73.6 27 70", "none", stroke=ink, sw=1, cap="round"))
    # the girl
    k.add(path("M46 74C42 75 39 77.4 39 80C39.4 82 41.4 81.4 42 80.4C42.6 82.4 44.6 82.6 45.6 80.6L49 79Z", skin, **o),
          path("M76 77C80 75.6 85 77 86.8 80C87.4 82.4 85.4 82.8 84 82C83.4 84 80.8 84.4 79.6 82.8C78 83 76.4 82 75.4 81Z", skin, **o),
          path("M54.6 101L56.4 108L60 108L59.6 100ZM63.6 103L63.4 108L67.4 108L67 103Z", red, **o),
          path("M60 107C60.6 111 58.4 114.6 54.4 114.4C51 114 49 111 50.4 108.6C52 107.4 54 109 56 108.6C57.4 108.2 58.6 107.4 60 107Z"
               "M63.2 106.4C62.6 110 65 112.6 68.4 112.2C71.8 111.8 73.4 109 72.4 107.2C71 106 69.2 107.4 67.4 107.2C65.8 107 64.6 106.4 63.2 106.4Z", ink))
    dress = "M52.6 78.6C50 85 46 92 43 98C41.6 101 41 104 40.8 106.6C48 105 54 101.6 61 100.6C61.4 102.6 61 104.6 60.6 106.4C66 104.8 72 101.6 76 104.4C78.4 106 80 107.6 83.4 107C81.6 99 75 88 70.6 79.6Z"
    k.add(path(dress, yel, **o),
          path("M53 81.4C58 80.8 66 81.4 71.4 82.6M50.4 86.6C58 85.6 68 86.4 73.6 88M47.4 92.4C56 91 68 91.6 76.6 94M44.4 98.6C52 96.4 66 96.6 79.6 100"
               "M57 80.6C55 88 51 96 48.6 102.4M61.6 80.4C61.6 88 60 95 59.4 100M66 81C68 88 70 95 70.4 101.6M53.4 82C52 86 47 95 45 101M69.6 81.4C73 88 77 97 79 103",
               "none", stroke=ink, sw=.75, cap="round"),
          path("M52.8 79.6C48 81.4 45 79 45.2 74.6C45.4 71 48.6 68.6 52 69.6L56 74ZM70.4 80C74.8 82.6 78 80 77.8 77C77.6 74.6 75 73.4 72.4 74.4L68 76Z", yel, **o),
          path("M46 73.6C48.6 74 51 75.6 52 78.4M49 70.4C49 73.4 48.6 77 47.6 79.8M73.6 74.4C74 76.6 74 79 73.6 81M71.6 77.4C73.6 76.8 76 76.8 77.6 77.4", "none",
               stroke=ink, sw=.7),
          path(sm([(55, 72, 1), (53.4, 75.4), (55.4, 78), (60, 77.6), (62.4, 76.2, 1), (64.4, 79), (68, 79.6), (71, 77.4), (70.4, 74, 1)]), "#fff", **o))
    hair = [(51, 69), (53.6, 66.6, 1), (51.6, 64.4), (54.6, 63, 1), (54.6, 60.4), (58, 60, 1), (60, 58), (63, 59.2, 1), (66, 58.4), (68, 60.6, 1),
            (71.4, 61), (71.6, 63.6, 1), (74.4, 65), (73, 67.4, 1), (75.2, 69.6), (73, 71.6, 1), (74, 74), (70.4, 75.4), (56, 74.6), (53, 72.6)]
    k.add(path(sm(hair), ink), path(sm([(56, 67.6), (58.6, 64), (63, 62.6), (67.4, 64), (69.6, 68), (68.6, 72.6), (65, 76), (60.4, 76), (57, 72.6)]), skin,
                                   stroke=ink, sw=.9),
          circle(60.4, 67.2, 1, ink), circle(65, 67.4, 1, ink), path("M59 70.6C60.4 74 65.4 74.2 67 71", "none", stroke=ink, sw=1, cap="round"))
    dies(k, "0000", [127, 163, 199, 235], top=44, h=66, w=27)
    stk(k, "CF", 270, 44, 66, 19)
    k.over(ln(80, 224, 142, "Children First", 24, red, "'Curlz MT'," + MARKER, "700"),
           path("M79.6 126L77.6 124.6M82.4 122.6L81 120.8M86 120.8L85.6 118.6M77.8 130L75.4 129.4M77 134.4L74.6 134.6M77.8 138.6L75.6 139.6"
                "M226 139.6L228.4 140.6M227 135.6L229.6 135.6M226 131.6L228.4 130.8M223 128.6L224.8 126.8", "none", stroke=ink, sw=1, cap="round"))


@tn("Choose Life")
def choose_life(k):
    k.face = "#fdfcf4"
    lil, lilac = "#d9d4ea", "#a9a2c8"
    # washes of cream and yellow paper behind the picture
    k.add(rect(0, 0, 110, 150, k.lin([(0, "#9c7a69"), (.5, "#cdb09f"), (1, "#f3ead0")], x2=1, y2=0)),
          rect(100, 0, 52, 150, "#f3ead0", opacity=.75), rect(150, 26, 150, 80, "#fbf8df"),
          path("M302 84L236 152L302 152Z", "#f3e69a", .8), path("M150 96L206 152L150 152Z", "#eef0c4", .8), path("M236 0L302 0L302 34L262 22Z", "#f5edb2", .8))
    # a baby's open hand reaching across the right side
    hand = [(302, 98, 1), (288, 100), (274, 110), (264, 114), (252, 112), (240, 114), (222, 118), (200, 118.6), (182, 119), (171, 116.6), (172, 111),
            (182, 108), (196, 105), (206, 99), (207, 90), (203, 82), (194, 80), (178, 74), (160, 67.4), (150, 61.6), (150.6, 55.4), (158, 53.4),
            (176, 57), (196, 62), (208, 62.6, 1), (200, 54), (184, 45), (168, 37), (163.6, 30.6), (168, 26.6), (178, 28.6), (196, 36), (212, 44), (222, 49, 1),
            (217, 36), (212, 22), (213, 13), (219, 10), (225, 14), (231, 28), (237, 44, 1), (239, 28), (240, 12), (245, 6), (251.6, 9), (254, 22), (257, 40),
            (264, 50), (276, 54), (288, 50), (302, 46, 1)]
    k.add(path(sm(hand), "#ffffff", stroke=lilac, sw=1.1),
          path(sm([(302, 98, 1), (288, 100), (274, 110), (262, 113), (250, 112), (258, 100), (268, 84), (280, 72), (302, 62, 1)]), lil, .8),
          slivers([(153, 62, 200, 79, -2, 1.8), (168, 34, 214, 47, 3, 1.6), (174, 116, 206, 109, 2, 2.4), (215, 14, 230, 40, 3, 1.2), (241, 12, 238, 42, -1, 1.2),
                   (253, 14, 262, 46, 3, 1.4), (208, 64, 209, 92, 4, 1.6), (224, 52, 236, 60, 2, .9), (236, 60, 240, 88, 7, .8), (258, 56, 246, 104, 9, .9),
                   (166, 57, 168, 68, 1, .5), (184, 61, 184, 74, 1, .5), (186, 34, 183, 43, -1, .5), (203, 42, 200, 51, -1, .5)], lilac, .85))
    # the laughing baby: shadowed cheek at the left, light falling from the right
    dark, mid, warm, pale = "#45382f", "#8a6656", "#c69c89", "#f3e3d8"
    k.add(path(sm([(-2, 58, 1), (4, 55), (9, 58), (12, 70), (14, 86), (14, 96), (6, 94), (-2, 84, 1)]), mid),
          path("M1 62C6 60 8 68 9 80C5 78 2 72 1 62Z", dark),
          path(sm([(110, 70, 1), (116, 68), (120, 72), (119, 82), (115, 90), (108, 94, 1)]), "#f6eedb", stroke="#c9b98c", sw=.8),
          path("M113 74C117 73 117 80 112.6 85", "none", stroke="#a58f6a", sw=.9, cap="round"),
          path(sm([(14, -2, 1), (96, -2, 1), (106, 14), (112, 34), (113.6, 54), (113, 70), (113.6, 86), (111, 102), (104, 117), (94, 129), (80, 138), (64, 141), (47, 138.6),
                   (32, 131), (20, 118), (13, 102), (10.4, 86), (9.4, 68), (8, 44), (9, 20)]), k.lin([(0, warm), (.42, "#ecd3c5"), (.62, "#f3f0cf"), (1, "#eef0c0")], x2=1, y2=0)),
          path("M-2 152L-2 128C10 128 22 126 28 131C40 146 62 151 80 143L92 152Z", mid, .9))
    shade = k.lin([(0, dark, .95), (.16, dark, .8), (.36, mid, .45), (.56, warm, 0)], x2=1, y2=.12)
    k.add(path(sm([(14, -2, 1), (96, -2, 1), (106, 14), (112, 34), (113.6, 54), (113, 70), (113.6, 86), (111, 102), (104, 117), (94, 129), (80, 138),
                   (64, 141), (47, 138.6), (32, 131), (20, 118), (13, 102), (10.4, 86), (9.4, 68), (8, 44), (9, 20)]), shade),
          ellipse(30, 94, 16, 17, k.rad([(0, "#e0a08e", .6), (1, "#e0a08e", 0)], r=.5)),
          ellipse(101, 95, 12, 16, k.rad([(0, "#f0bf94", .7), (1, "#f0bf94", 0)], r=.5)),
          path(sm([(78, 2, 1), (92, 12), (100, 30), (100, 44), (88, 40), (74, 34), (70, 18)]), "#fffdf0", .7),
          ellipse(40, 80, 15, 13, k.rad([(0, pale, .7), (1, pale, 0)], r=.5)), ellipse(68, 72, 6, 7, k.rad([(0, "#fffaf0", .9), (1, "#fffaf0", 0)], r=.5)),
          ellipse(67, 127, 18, 9, k.rad([(0, "#fffaf0", .8), (1, "#fffaf0", 0)], r=.5)))
    line_ = "#3a2c26"
    k.add(  # brows, laughing eyes
          path("M34 44C42 36.6 54 37 62 44C54 40.4 43 40.6 34 44ZM82 47C90 42.6 100 45 106 52C99 48.4 91 47 82 47Z", mid, .8),
          path("M36 57C41 49.4 53 48.4 59.4 56.4C53 55 43 55 36 57Z", line_), path("M82 60C87 53 98 52.6 104.4 62C98 58.6 89 58 82 60Z", line_),
          path("M38 60C44 63.4 52 63 58 59.4M84 63.4C90 66.4 97 66.6 102.6 64.4", "none", stroke=mid, sw=1, cap="round"),
          circle(50, 53.4, .8, "#fff"), circle(94, 57, .8, "#fff"),
          path("M34 56L31.4 54M35.6 59.6L32.6 60M106 63L108.4 62.4M104.6 65.4L107 67", "none", stroke=mid, sw=.8, cap="round"),
          # nose
          path("M59.6 74C57.6 76.4 57.8 80 60.4 81C62.6 81.8 64 80.6 66 81.8C68.4 83.4 71.6 83.2 73.6 82.2C76.4 83.6 79.6 82.4 80 79.4C80.2 77.6 79.4 76 78 75",
               "none", stroke=mid, sw=1.2, cap="round"),
          path("M61 78.6C62.6 76.6 65 77 66 79.4C64 80.6 62 80.4 61 78.6ZM72.6 80.4C74 78 76.4 78 77.6 79.6C76.4 81.2 74 81.6 72.6 80.4Z", line_),
          # smile folds and open mouth
          path("M51 84C46.6 88 44.4 94 45.4 99M87.6 86C91 90 92 96 90.4 101", "none", stroke=mid, sw=1.1, cap="round"),
          path(sm([(48.6, 95, 1), (56, 91.6), (66, 92), (76, 92.6), (86, 97.4, 1), (84, 105), (78, 111.4), (69, 114), (60, 112.4), (53, 106)]), "#c98279"),
          path(sm([(51.4, 96, 1), (59, 94), (67, 94.6), (76, 95), (83.4, 98.4, 1), (80.6, 105), (75, 109.6), (68, 111.2), (61, 109.8), (55, 104)]), "#3a1f1e"),
          path(sm([(56, 95.4, 1), (66, 95), (77, 96.2, 1), (74, 98.6), (66, 98.4), (59.6, 98)]), "#e6a39b"),
          path(sm([(58, 105.4, 1), (64, 101.8), (68, 102.8), (72, 102), (77, 106.6, 1), (72, 110), (67.6, 110.8), (62, 109.4)]), "#cf7f7b"),
          path("M58 118.6C64 121.6 71 121.8 77 119.4", "none", stroke=mid, sw=.9, cap="round"))
    k.add(boxes("#a5a5a8"))
    teal = "#4db49a"
    k.add(ln(75, 234, 28, "TENNESSEE", 40, teal, "Copperplate,'Copperplate Gothic Light',Optima,Arial,sans-serif", "700", stroke="#fdfcf4", sw=1.6))
    dies(k, "0000", 136, 33, 42, 66, 25, INK, stroke="#ffffff", sw=2)
    pink = "#c63a8c"
    k.over(ln(76, 164, 144, "Choose", 27, pink, SANS, "700", stroke="#fffdf8", sw=3.4),
           ln(167, 235, 143, "LiFE", 29, pink, SANS, "700", stroke="#fffdf8", sw=3.4))


def _wheel(cx, cy, rx, ry, color, spokes=14, rim=2.4):
    """A spoked artillery wheel, seen at a slight angle."""
    out = f'<ellipse cx="{cx}" cy="{cy}" rx="{rx - rim / 2:.1f}" ry="{ry - rim / 2:.1f}" fill="none" stroke="{color}" stroke-width="{rim}"/>'
    d = ""
    for i in range(spokes):
        a = 2 * math.pi * (i + .3) / spokes
        d += f"M{cx + rx * .16 * math.cos(a):.1f} {cy + ry * .16 * math.sin(a):.1f}L{cx + (rx - rim) * math.cos(a):.1f} {cy + (ry - rim) * math.sin(a):.1f}"
    return out + path(d, "none", stroke=color, sw=rim * .5) + f'<ellipse cx="{cx}" cy="{cy}" rx="{rx * .2:.1f}" ry="{ry * .2:.1f}" fill="{color}"/>'


@tn("Civil War Preservation")
def civil_war(k):
    k.face = k.lin([(0, "#cfe1f4"), (.3, "#d8e3ec"), (.55, "#e9e8dc"), (.8, "#e3ecec")])
    k.add(path(sm([(-2, 82, 1), (14, 84), (30, 79), (42, 76), (54, 73), (68, 68.4), (86, 67), (104, 67.4), (120, 71), (134, 76.6), (146, 83, 1),
                   (160, 80), (180, 79), (204, 80.4), (222, 85), (238, 90), (256, 88), (274, 82), (288, 81.4), (302, 86, 1), (302, 114, 1), (-2, 114, 1)]),
               k.lin([(0, "#5cb3a4"), (.5, "#8cc4bd"), (1, "#c9dedd")])),
          rect(0, 111, 300, 39, k.lin([(0, "#2b4a2c"), (.4, "#1f3a20"), (1, "#152c17")])),
          slivers([(round(x * 2.6, 1), 113.6, round(x * 2.6 + (x * 7 % 5) - 2, 1), 111 - (x * 11 % 5) * 1.2, 0, 1) for x in range(0, 116)], "#29482a"))
    # field gun: far wheel, barrel on its carriage with the trail running back, near wheel
    gun = "#1c2422"
    k.add(_wheel(244.6, 93.6, 16.6, 20.4, gun),
          path("M241.4 79.4C241.2 82.4 241.6 83.6 242 84L262 87.6L272 91.4C276.6 91.6 278.4 87 277.2 83.4C275 81.4 270 81.2 264 81L243.4 78.8Z", gun),
          circle(278.8, 87, 1.5, gun),
          path("M250 86L263 88L270 97L282 95L302 111L302 118L294 114L276 103L262 99L252 95Z", gun),
          path("M246 92.4L278 90.4L278 95.6L247 96.6Z", gun),
          _wheel(277, 92, 17.6, 22, gun),
          slivers([(x, 115.4, x + (x * 3 % 4) - 1.6, 108.6 - x % 3, 0, 1) for x in range(228, 300, 3)], "#24421f"))
    # the 150th anniversary banner
    k.add(rect(8.6, 34.6, 23.6, 73.4, "#eef0ec"), rect(8.6, 34.6, 23.6, 1.8, "#111"), rect(8.6, 41.4, 23.6, 19.6, "#111"), rect(8.6, 82, 23.6, 19.6, "#111"),
          rect(8.6, 106, 23.6, 1.8, "#111"),
          ln(9.4, 31.4, 40.6, "TENNESSEE", 4.4, "#111", SANS, "800"), ln(10.4, 30.4, 50.6, "CIVIL", 9.4, "#f2f3ef", CONDENSED, "700"),
          ln(10.4, 30.4, 60, "WAR", 9.8, "#f2f3ef", CONDENSED, "700"), ln(9.2, 31.6, 105.4, "SESQUICENTENNIAL", 3.3, "#111", SERIF, "700"),
          circle(16, 67, 4.6, "#c8323a"), circle(16, 67, 3.4, "#223a78"), star(16, 65.4, 1.2, "#fff"), star(14.5, 68, 1.2, "#fff"), star(17.5, 68, 1.2, "#fff"),
          _wheel(11.6, 76, 6.4, 8.2, "#151515", 10, 1.3), path("M7 67.6L9 66.6L25 71.8L24 75.8L8.6 70.6ZM20 75L32.2 82.6L31 84.6L18 78Z", "#151515"),
          _wheel(22.4, 74.6, 8.6, 10, "#151515", 12, 1.1),
          ln(17, 31, 95, "150", 11, "#bfe0dc", OLDSERIF, "700"), ln(11, 28, 100.6, "Years", 8, "#dfe8e4", SCRIPT, "400"))
    k.add(boxes("#5a7fc4", "tl bl br"), year("14", INK, box="#5a7fc4"))
    maroon = "#7c2230"
    k.add(ln(161, 227, 10.6, "THE VOLUNTEER STATE", 6.4, maroon, OLDSERIF, "700"), ln(70, 227, 33, "TENNESSEE", 27, maroon, OLDSERIF, "700"))
    stk(k, "CW", 55.4, 41, 65, 19)
    dies(k, "0000", [94, 130, 166, 202], top=39, h=68, w=28)
    k.over(ln(68, 232, 132.6, "SAVE OUR BATTLEFIELDS", 17, "#eef2ea", OLDSERIF, "400"))


@tn("Crusade Against Darkness")
def crusade(k):
    k.face = "#030303"
    white, ink = "#fbfbfb", "#030303"

    def bone(x0, y0, x1, y1):
        a = math.degrees(math.atan2(y1 - y0, x1 - x0))
        n = math.hypot(x1 - x0, y1 - y0)
        end = "C{0} -3.2 {1} -5.6 {2} -6.2C{3} -7.2 {4} -3.6 {4} -1.4C{5} -1 {5} 1.8 {4} 2C{4} 5 {3} 7.4 {2} 6.4C{1} 5.6 {0} 3.4 "
        right = end.format(*(round(n + v, 1) for v in (-6, -5, -2.4, 1.6, 2, 1)))
        d = f"M7 -2.7L{n - 8:.1f} -2.7{right}{n - 8:.1f} 2.7L7 2.7C5 3.4 4 5.8 1.6 6.4C-1.6 7.2 -3 3.6 -2.4 1.6C-1.4 1.2 -1.4 -1 -2.4 -1.6C-3 -4 -1.6 -7 1.6 -6.2C4 -5.6 5 -3.4 7 -2.7Z"
        return f'<g transform="translate({x0} {y0}) rotate({a:.1f})">' + path(d, white, stroke=ink, sw=.8, join="round") + "</g>"

    k.add(bone(13, 86, 61, 104.6), bone(13, 104.6, 61, 86))
    k.add(path(sm([(37, 40.8), (44, 41.8), (49, 46), (51.2, 52), (51.2, 58), (50, 63), (51, 67), (49.4, 70.8), (47.4, 72.4, 1), (47.6, 80), (45.4, 84),
                   (41, 86.8), (36.6, 87.4), (32, 86.4), (28.4, 83.4), (26.4, 79.4), (26.4, 72.4, 1), (23.6, 70), (22.8, 66.8), (23.6, 63), (22.4, 58),
                   (22.8, 51.6), (25.4, 46), (30.4, 42)]), white),
          path(sm([(26, 61.4), (28, 58.6), (32, 58.4), (35, 60.4), (35, 64), (32, 66.4), (28.4, 66.4), (26.2, 64.6)]), ink),
          path("M37 64.6C38 66 40.4 69.6 40 71.4C39.6 72.8 38 72.4 37 71.2C36 72.4 34.4 72.8 34 71.4C33.8 69.6 36 66 37 64.6Z", ink),
          # eyepatch and its strap
          path("M24.6 47.4C26 53 31 57 37.6 58.8", "none", stroke="#232323", sw=1.1),
          path("M37.4 58.4C41 57 46.6 57 49.8 59.2L51.4 59.2C49.6 62.6 47.4 65.4 43.4 65.6C39.8 65.4 38.4 62 37.4 58.4Z", "#232323"),
          # teeth: two rows, jaw hinge shadows
          path("M29.6 75.6C34 77.4 40 77.4 44.4 75.6L43.8 80.4C40 82.4 34 82.4 30.2 80.4Z", ink),
          path("M27.4 72.4C28.4 74.4 28.8 76 29 78M46.6 72.4C45.8 74.4 45.2 76 45 78", "none", stroke=ink, sw=1, cap="round"),
          "".join(rect(round(30.4 + i * 1.92, 2), round(76.5 + (.5 if 1 < i < 5 else .1), 1), 1.6, 2, white, rx=.5)
                  + rect(round(30.6 + i * 1.88, 2), round(79 + (.5 if 1 < i < 5 else 0), 1), 1.5, 1.7, white, rx=.5) for i in range(7)),
          path("M24.6 63.4C25 66 25 67.6 24.6 69.4M49.2 64C48.8 66.4 49 68 49.2 69.6M31 73.4L31.4 74.6M34 73.8L34.2 75M40 73.8L39.8 75M43 73.4L42.6 74.6"
               "M33 84.4C35.4 85.2 38.6 85.2 41 84.4", "none", stroke=ink, sw=.55, cap="round"))
    k.add(boxes("#c9c9c9"))
    # brush-script state name with a long tail
    k.add(ln(109, 197, 26, "ennessee", 27, white, CHANCERY, "700", style="italic"),
          path("M80 17C84 9 94 7.6 106 9C122 10.4 138 8 153 5C150 9 142 11.4 132 12.2C122 13 118 13.4 113.6 17C106 24 98 33.6 84 34.4C74 34.6 70 29 73 23.6"
               "C75.6 19 84 16.4 98 16.8C102 17 103 18.2 100 18C88 17.2 80 20 78.4 24.6C77.4 28.6 81 31 86 30C94 28 100 21 104 15.4C104.6 13.6 101 12.4 96 12.4"
               "C90 12.4 84 13.6 80 17Z", white),
          path("M193 24C202 20 210 13.4 220 12.8C227 12.6 230.6 16.4 227.6 20C226 22 223.6 22.8 222 22.6C225.6 20 226 16.4 220 16C211 15.6 204 22.6 193 25.6Z", white))
    dies(k, "0000", 112, 36, 45, 64, 27, "#f1f1f1")
    k.over(ln(84, 218, 137, "Crusade Against Darkness", 16.5, "#f1f1f1", CHANCERY, "400"))


def _greek(k, chars, x, y, size, pitch, fill, edge):
    """Fraternity letters down the side, each with an inline of the plate colour."""
    for i, ch in enumerate(chars):
        k.add(text(x, y + i * pitch, ch, size, fill, "700", OLDSERIF, stroke=fill, sw=3.6),
              text(x, y + i * pitch, ch, size, fill, "700", OLDSERIF, stroke=edge, sw=1.7))


@tn("Delta Sigma Theta")
def delta_sigma_theta(k):
    k.face = "#e3e5ee"
    red, pale = "#d5282d", "#f3eef2"
    k.add(boxes("#9a9ca8"))
    _greek(k, "ΔΣΘ", 23.4, 57.6, 23, 27, red, pale)
    # crest: plumed helm over a shield in a laurel wreath, on a scroll
    k.add(path("M60 53C59 47 62 40.6 67.4 38.4C73 41 72.4 46 71 53Z", red), path("M63 48C65 44.6 67.4 43 70 43M62.6 50.4C65.4 48 68 47.4 70.4 47.6", "none", stroke=pale, sw=.9),
          path("M52 58C55 53 60 51.6 66 51.6C72 51.6 77 53 80 58C76 60 71 59.4 66 56.6C61 59.4 56 60 52 58Z", red),
          path("M52.4 60C57 62 61.4 61.6 66 58.6C70.6 61.6 75 62 79.6 60C78 66 79 70 80 76C80.6 86 75 94 66 100C57 94 51.4 86 52 76C53 70 54 66 52.4 60Z", red, stroke=pale, sw=1.1),
          path("M57 79L66 74.6L75 79C75 86 71.6 90.6 66 94.4C60.4 90.6 57 86 57 79Z", pale), text(66, 88, "ΔΣΘ", 6, red, "700", OLDSERIF),
          star(66, 67.4, 4.6, pale),
          path("M51 57C45 66 43.6 80 48 92M81 57C87 66 88.4 80 84 92", "none", stroke=red, sw=1),
          "".join(slivers([(49.6 - dx, 62 + b * 5.4, 43.4 - dx, 58 + b * 5.4, 1, 2.2), (49.4 - dx, 64 + b * 5.4, 52.6 - dx, 58.4 + b * 5.4, 1, 1.9),
                           (82.4 + dx, 62 + b * 5.4, 88.6 + dx, 58 + b * 5.4, -1, 2.2), (82.6 + dx, 64 + b * 5.4, 79.4 + dx, 58.4 + b * 5.4, -1, 1.9)], red)
                  for b, dx in enumerate((0, 1.8, 2.8, 3, 2.4, 1.2))),
          path("M42.6 90C48 101 56 105.6 66 105.8C76 105.6 84 101 89.4 90L90 95C84.6 106 76 111 66 111C56 111 47.4 106 42 95Z", red, stroke="#e3e5ee", sw=.8),
          path("M50 100.4C55 105 60 107.6 66 108C72 107.6 77 105 82 100.4", "none", stroke=pale, sw=.7))
    k.add(ln(69, 238, 29, "TENNESSEE", 31, red, OLDSERIF, "700"))
    stk(k, "DS", 118, 40, 67, 18)
    dies(k, "000", [166, 202, 238], top=39, h=69, w=28)
    k.over(ln(73, 229, 144.6, "DELTA SIGMA THETA", 10.4, red, OLDSERIF, "700", stroke=red, sw=.4, ls=3))


@tn("Down Syndrome Awareness")
def down_syndrome(k):
    navy, sun = "#1d1f56", "#f5c33b"
    k.face = k.lin([(0, "#3fb4cf"), (.28, "#9ed5e6"), (.45, "#eaf5f3"), (.6, "#e4efc0"), (.8, "#b9da4c")])
    k.add(ellipse(90, 66, 110, 44, k.rad([(0, "#ffffff", .85), (1, "#ffffff", 0)], r=.5)))
    # a hand-cut sun: loose bars around an open middle
    for a, r0, r1, w in ((4, 14, 82, 15), (44, 12, 66, 17), (84, 12, 60, 16), (128, 14, 58, 15), (172, 14, 48, 17), (208, 14, 52, 17), (246, 14, 60, 16),
                         (292, 14, 56, 16), (330, 14, 66, 17)):
        k.add(f'<g transform="translate(235 74) rotate({a})">' + poly([(-w * .42, -r0), (-w * .5, -r1), (w * .5, -r1 - 2), (w * .4, -r0 + 1)], sun) + "</g>")
    k.add(rect(0, 116.6, 300, 34, navy), boxes("#5f86a4", "tl tr"), boxes("#6a6c9c", "bl br"))
    k.add(ln(72, 232, 35, TN, 40, navy, SCRIPT, "700"))
    for i, (x0, x1, w) in enumerate(((28, 60, "Down"), (15, 71, "Syndrome"), (13, 73, "Awareness"))):
        k.add(ln(x0, x1, 65 + i * 13.6, w, 11.4, navy, SLAB, "700"))
    dies(k, "CA0000", [91, 125.4, 162.4, 199, 235.4, 272], top=42, h=69, w=28)
    k.over(ln(63, 122, 136, "Celebrate", 13, sun, SLAB, "700"), ln(127, 146, 136, "the", 13, "#ffffff", SLAB, "700"),
           ln(149, 178, 136, "extra", 17, sun, "'Bradley Hand','Segoe Print',cursive", "400"),
           ln(178.6, 234, 136, "ordinary!", 17, "#ffffff", "'Bradley Hand','Segoe Print',cursive", "400"))


@tn("Drive Electric Tennessee")
def drive_electric(k):
    k.face = k.lin([(0, "#0b0c16"), (.35, "#0c1024"), (.62, "#0c1a48"), (.82, "#10307c"), (1, "#0d1c52")])
    k.add(ellipse(150, 128, 190, 34, k.rad([(0, "#2f7cf0", .75), (.6, "#1f56c8", .4), (1, "#1f56c8", 0)], r=.5)))
    bolts = ("M-2 118L10 119.4L20 117.6L30 118.6L38 112.6L44 111.8L50 116L55 122L64 118.6L74 125L84 124L94 126.4L104 121L112 122.4L118 118L128 119.4L134 117.4"
             "L138 121.6L152 124.4L162 121.6L168 118.6L178 121.4L188 119.6L200 121.6L208 119.8L214 122.6L221 111L224 108L234 112L246 115.4L254 118L258 113.6"
             "L266 116L276 114L288 118L302 117.4",
             "M-2 133.4L12 132.6L24 134.6L34 131L44 134L54 133L60 128L70 133L80 131.4L92 135L100 131L112 134L124 127.6L130 122L136 128L148 130L156 125L164 129"
             "L170 123L182 127L194 125L206 128.4L216 125L226 130L240 128L250 124.4L258 121L266 126L274 124L282 131L292 129.6L302 133",
             "M60 140L72 137L80 143L94 141.6L104 146L116 141L130 143.6L136 137L142 144L156 147.6L168 142L180 145L196 142.6L208 145.6L220 142L226 147.6L240 143L252 145.6"
             "L262 139L276 136L286 138.6L302 136",
             "M258 113.6L262 121L257 127L263 133L259 141M221 111L215 116L206 118M128 119.4L131 113L136 118.6M55 122L60 128M168 118.6L172 124")
    for d in bolts:
        k.add(path(d, "none", stroke="#2f80ff", sw=4.6, opacity=.28, join="round"), path(d, "none", stroke="#5aa6ff", sw=2.2, opacity=.6, join="round"))
    for i, d in enumerate(bolts):
        k.add(path(d, "none", stroke="#d8efff", sw=.95 if i < 2 else .7, opacity=.95, join="round"))
    for x, y, r in ((22, 101, .8), (56, 108, .7), (98, 100, .7), (130, 105, .9), (141, 95, .6), (188, 104, .7), (196, 112, .9), (240, 105, .7), (262, 110, 1.2),
                    (281, 103, .7), (111, 113, .7), (74, 113, .6), (152, 114, .8), (285, 124, .9)):
        k.add(circle(x, y, r * 1.9, "#4f9dff", .35), circle(x, y, r, "#9fd0ff", .8))
    k.add(boxes("#9aa6bd"))
    k.add(ln(68, 236, 23.4, "TENNESSEE", 25, "#ffffff", ROUND, "800", ls=4))
    dies(k, "0000", 96, 36, 36, 66, 27, "#f3f5fa")
    k.over(ln(62, 251, 142.4, "DRIVE ELECTRIC", 20.5, "#0a1840", ROUND, "800", ls=2.6, stroke="#0a1840", sw=3, opacity=.55),
           ln(61, 250, 141.6, "DRIVE ELECTRIC", 20.5, "#ffffff", ROUND, "800", ls=2.6))


@tn("Driving to a Cure - Breast Cancer Awareness")
def driving_to_a_cure(k):
    k.face = "#fbdedd"
    pink, deep = "#e6146f", "#ab2a66"
    # one long awareness ribbon: a loop at the left that sweeps up to the right corner
    k.add(path("M26 -2C38 24 41 48 41.4 82L27 56C36 42 34 20 25 -2Z", deep),

          path("M-2 72L30 111L26 119C16 104 6 92 -2 82Z", deep),
          path("M-2 -2L12 -2C12 18 18 40 28 58C34 68 38 74 40 80C40 52 38 24 26 -2L62 -2C72 24 78 50 75 72C74 82 71 92 69 101C90 114 116 120 146 118C180 114 206 102 226 82"
               "C244 62 256 34 264 -2L302 -2L302 68C284 96 262 116 238 130C226 138 214 146 202 152L78 152C70 146 62 140 55 133C51 140 48 146 46 152L-2 152L-2 148"
               "C10 138 22 126 28 112C18 102 6 90 -2 76Z", pink),
          path("M55 133C62 140 70 146 78 152L72 152C66 147 60 142 54 135Z", deep),
          path("M264 -2C256 34 244 62 226 82C246 66 262 34 270 -2Z", deep, .55))
    k.add(boxes("#5a3040", sw=.6))
    k.add(ln(88, 212, 31, TN, 36, pink, "SignPainter,'Brush Script MT','Snell Roundhand',cursive", "400", stroke=pink, sw=.6))
    dies(k, "0000", 99, 30, 41, 58, 23.4, "#a8195a")
    k.over(ln(103, 197, 134.6, "Driving to a Cure", 12.6, "#ffffff", ROUND, "500"))


@tn("Ducks Unlimited")
def ducks_unlimited(k):
    green = "#1f6a34"
    k.face = "#e9ecf2"
    k.add(boxes("#b4bac4"), ln(70, 236, 29.4, "TENNESSEE", 30, "#2a7a3e", OLDSERIF, "400"))
    # line drawing of a drake's head in profile, neck ring and all
    k.add(path("M19.4 101C15.6 88 17 72 24.6 62.4C31.6 53.8 43.6 52.4 51 58.6C54.6 61.8 56 66 59 69C64 73.6 71 75.6 76.4 79.4C78.2 81.2 77.4 83.4 74.6 83.4"
               "C68 83.4 61 84.4 54.6 80.4C51 82 47 83 43.4 82.6C38 83 35.4 87.4 36.2 92.4C36.8 96 38.8 98.8 41.4 101", "none", stroke=green, sw=3.2, cap="butt", join="round"),
          path("M55 65.6C53 69.6 52.6 75 54.4 79.8", "none", stroke=green, sw=2.2, cap="round"), path("M57 79C63 80.4 69 80.4 75 80.4", "none", stroke=green, sw=1.1, cap="round"),
          circle(45.4, 66, 2.1, green), path("M61.4 73.4L64.4 75", "none", stroke=green, sw=1.3, cap="round"),
          path("M19 90.6C25 94.4 31 94.4 36 91.4", "none", stroke=green, sw=1.8))
    dies(k, "0000", [122, 198, 234, 270], top=42, h=68, w=28)
    stk(k, "DU", 156, 43, 66, 18)
    k.over(rect(67.4, 123, 172, 21.6, "#2a7a3e"), ln(71.4, 235, 140.4, "Ducks Unlimited", 18.5, "#f1f5f1", OLDSERIF, "700", ls=1))


@tn("East Tennessee Children's Hospital")
def etch(k):
    k.face = "#0d4d72"
    lav = "#9a9fb8"
    k.defs.append(f'<clipPath id="{k.id("ring")}"><circle cx="49" cy="80" r="65.4"/></clipPath>')
    kids = (circle(22.6, 59, 18.4, lav),
            path("M6 82L35.6 82L49.6 131L62.6 82L89 82L105 131L97.6 134L88 106L88 160L62.4 160L62.4 106L53 141L46.4 141L35.6 106L35.6 160L6 160L6 106L-4 141L-12 138Z", lav),
            # girl: round fringe, bunches tied with bows
            path("M57.4 73C56 54 61 41 75 40.4C89 41 94 54 92.8 73C87 79 63 79 57.4 73Z", lav),
            path("M57.6 69C58 74 55.6 78.6 51.4 79.4M92.6 69C92.2 74 94.6 78.6 98.8 79.4", "none", stroke=lav, sw=3.4, cap="round"),
            path("M42.4 71L49 73.4L55 70L55.6 77L49.6 76.4L43.6 79.4ZM107.8 69L101 71.4L95 68L94.4 75L100.4 74.6L106.6 77.4Z", lav))
    k.add(f'<g clip-path="url(#{k.id("ring")})">' + "".join(kids) + "</g>", circle(49, 80, 65.4, "none", stroke=lav, sw=3.6))
    k.add(boxes("#dfe7ee", sw=.8))
    k.add(ln(69, 236, 31.4, TN, 29, "#ffffff", "'Gill Sans','Trebuchet MS','Avenir Next',Arial,sans-serif", "700", ls=3))
    dies(k, "0000", 140, 33, 45, 62, 25, "#ffffff")
    k.over(ln(65, 239, 129.6, "EAST TENNESSEE CHILDREN'S HOSPITAL", 8.4, "#ffffff", "'Gill Sans','Trebuchet MS','Avenir Next',Arial,sans-serif", "600", ls=.8))


def _iris_parts(k):
    """Gradients and one wild iris bloom, drawn about the point where its petals meet."""
    up = k.lin([(0, "#8a6bad"), (.45, "#c3aad3"), (1, "#8d6fb0")])
    arm = k.lin([(0, "#b79bcb"), (1, "#5e3c86")])
    fall = k.lin([(0, "#d9c9e4"), (.35, "#a888c2"), (.75, "#5d3a86"), (1, "#33205c")])
    dark = k.lin([(0, "#7a589f"), (.5, "#4b2c74"), (1, "#271a4e")])
    white, yel = "#f8f6fb", "#f0e63c"
    ruffle = "#4b2c74"
    return (
        # far petals reaching up and out
        path(sm([(-3, 1, 1), (-8, -6), (-14, -8.6), (-22, -10.4), (-25, -13.6), (-21, -15.8), (-14, -13.4), (-8, -9.6), (-2, -4.6)]), arm)
        + path(sm([(2, 0, 1), (4, -8), (7, -14), (11, -17.6), (16, -21), (21, -20.4), (19.4, -16.4), (14.6, -13), (12, -8), (7, -3)]), arm)
        # the standing pair
        + path(sm([(-1, 4, 1), (-6, -3), (-7.4, -10), (-5.6, -16.6), (-1.6, -18), (3.4, -16), (5, -10), (4, -3)]), up)
        + path("M-5.6 -16.6C-3.4 -18.4 1 -17.6 3.6 -15.8C1.6 -14.8 -2 -14.4 -5.6 -16.6Z", ruffle)
        + path("M-1 3C-2.4 -4 -2 -10 0 -14.4M-1 3C-4.4 -2.4 -5.2 -8 -4.8 -13M.4 2C2 -4 3 -9 2.8 -13", "none", stroke="#7a589f", sw=.45, cap="round")
        # drooping falls left and right, white and yellow at the throat
        + path(sm([(-3, 0, 1), (-8, -3), (-13.4, -1.6), (-17, 3), (-19, 9), (-22, 14.6), (-17, 17.4), (-12, 19), (-7.6, 15.6), (-7, 9), (-5.4, 4.4)]), fall)
        + path(sm([(-4, .6, 1), (-8, -2.6), (-13, -1.2), (-15, 2.6), (-12, 3.6), (-10, 5.4), (-7.6, 3.6)]), white)
        + path("M-6 -.6C-9 -1 -11.6 .6 -11.8 3C-9.4 3.4 -7 1.8 -6 -.6Z", yel)
        + path("M-14.6 5L-15.8 11M-11.8 6.6L-12.4 14M-9.4 6L-9.4 12", "none", stroke="#33205c", sw=.5, cap="round")
        + path(sm([(2, 1, 1), (7, -3), (13, -4.6), (18, -2), (21.4, 4), (25.4, 10), (21, 14.6), (15.6, 12), (13, 6), (10, 1.4), (6, 2)]), dark)
        + path(sm([(2.6, .6, 1), (7, -2.6), (12.6, -4), (17, -1.4), (18, 2.4), (14.6, 1.8), (12.4, 3.4), (10, .6), (6.4, 1.4)]), white)
        + path("M3.4 .2C6 -2.2 9.4 -2.8 11.8 -2C10.6 0 7 1.4 3.4 .2Z", yel)
        # small front petal
        + path(sm([(-1, 2, 1), (4, 1.4), (9, 3.4), (11, 8.4), (7.6, 12), (3, 11), (.4, 7)]), fall))


def _blades(k, specs):
    leaf = k.lin([(0, "#a6cf3a"), (.5, "#4d9a3a"), (1, "#1f7a4c")])
    young = k.lin([(0, "#c4dc3c"), (1, "#5fa83a")])
    out = ""
    for i, (x, y, h, lean, w) in enumerate(specs):
        out += path(f"M{x - w / 2:.1f} {y}C{x - w * .55:.1f} {y - h * .5:.1f} {x + lean * .5 - w * .3:.1f} {y - h * .8:.1f} {x + lean} {y - h}"
                    f"C{x + lean * .6 + w * .35:.1f} {y - h * .6:.1f} {x + w * .6:.1f} {y - h * .3:.1f} {x + w / 2:.1f} {y}Z", young if i % 3 == 0 else leaf)
    return out


@tn("Environment - State Parks")
def state_parks(k):
    k.face = k.rad([(0, "#f4f8fb"), (.6, "#dfeaf2"), (1, "#86bfdc")], .5, .5, .62)
    k.add(_blades(k, [(2, 152, 78, 4, 10), (10, 152, 44, 3, 9), (20, 152, 70, 6, 8), (34, 152, 48, -1, 8), (296, 152, 54, 1, 11), (286, 152, 78, -2, 11), (277, 152, 84, 5, 9),
                      (268, 152, 60, -3, 9)]))
    x, i = 40, 0
    low = []
    while x < 272:
        low.append((x, 152, 17 + (i * 7 % 5) * 2.4 - (5 if 96 < x < 204 else 0), (i * 5 % 9) - 4, 7.5))
        x += 5.6
        i += 1
    k.add(_blades(k, low))
    bloom = _iris_parts(k)
    for x, y, s, f, r in ((59, 131, .52, 1, 0), (78, 134, .5, -1, 6), (110, 120, .3, 1, 0), (188, 119, .3, -1, 0), (218, 129, .55, -1, 0), (238, 132, .52, 1, -6),
                          (12, 127, .62, 1, -8), (264, 128, .66, -1, 0), (281, 131, .6, 1, 8),
                          (25, 99, .92, -1, 4), (268, 101, .84, -1, 0), (28, 71, .96, 1, 0), (274, 70, .92, -1, -4)):
        k.add(f'<g transform="translate({x} {y}) rotate({r}) scale({s * f:.3g} {s})">{bloom}</g>')
    k.add(rect(11, 121, 32, 24, "#eef2f7", rx=5, stroke="#4a3a78", sw=.8), boxes("#4a3a78", "tl tr br", sw=.8))
    teal, plum = "#3f9fb4", "#43307c"
    k.add(arc(150, 347, 322, -13.2, 13.2, "TENNESSEE", 30, teal, OLDSERIF, "400", stroke=plum, sw=1.3))
    k.over(path("M93.4 134C124 104 176 104 206.6 134L199 146.6C172 122.6 128 122.6 101 146.6Z", "#eaf1f7", stroke="#5fa9c4", sw=.6),
           arc(150, 213, 85.4, -33, 33, "STATE PARKS", 17.6, teal, OLDSERIF, "700", stroke=plum, sw=1, sx=.92))
    dies(k, "E0000V", [70, 107, 143, 178.6, 214.4, 251], top=40, h=68, w=28)


def _tri(cx, cy, r, ring="#c8202f", field="#1d2a5c"):
    """The three stars of the state flag in their ring."""
    out = circle(cx, cy, r, ring) + circle(cx, cy, round(r * .86, 2), "#ffffff") + circle(cx, cy, round(r * .78, 2), field)
    for a in (-100, 20, 140):
        out += star(cx + r * .4 * math.cos(math.radians(a)), cy + r * .4 * math.sin(math.radians(a)), r * .32, "#ffffff", rot=a + 15)
    return out


@tn("Equity Alliance")
def equity_alliance(k):
    k.face = "#211e1f"
    k.add(boxes("#5d5a5b", sw=1.1))
    grey = "#4b494b"
    head = "'Avenir Next',Futura,'Helvetica Neue',Arial,sans-serif"
    # the last E is three bars, the top two red
    k.add(ln(84, 203, 27.4, "TENNESSE", 28, "#ffffff", head, "800"),
          rect(206, 7.4, 12.4, 4.6, "#ee2b2f"), rect(206, 15, 12.4, 4.6, "#ee2b2f"), rect(206, 22.8, 12.4, 4.6, "#ffffff"))
    dies(k, "0000", 96, 36, 40, 66, 27, "#f0f0f0")
    k.over(path("M108.6 140.6V136H112.4V132H116.2V128H120V124H123.8V119.6H127V140.6Z", grey), ln(129, 138, 119.6, "THE", 4.6, grey, head, "700"),
           ln(128.6, 192.4, 132.6, "EQUITY", 17, grey, head, "800"), ln(129, 192, 140.6, "ALLIANCE", 6.8, grey, head, "700", ls=2.4))


def _fir(x, base, h, fill, lean=0):
    """A spruce with drooping, ragged boughs."""
    n = 7
    left, right = [], []
    for i in range(1, n + 1):
        f = i / n
        y = base - h + h * f * .96
        w = h * .26 * f
        left += [(x - w - (i % 2) * 1.1, y), (x - w * .45, y - h * .035)]
        right += [(x + w + ((i + 1) % 2) * 1.1, y - .6), (x + w * .45, y - h * .04)]
    return path("M" + "L".join(f"{a:.1f} {b:.1f}" for a, b in [(x + lean, base - h)] + right + [(x + .7, base), (x - .7, base)] + left[::-1]) + "Z", fill)


@tn("Fish & Wildlife Species - Bear")
def bear_wise(k):
    k.face = k.lin([(0, "#eee4d4"), (.12, "#d9e0e0"), (.3, "#8fc3de"), (.6, "#3d9bd0"), (1, "#2f86bd")])
    for d, c0, c1 in (
            ([(-2, 18, 1), (12, 16), (26, 20), (44, 21), (60, 19), (76, 21), (96, 17), (118, 20), (150, 22), (190, 20), (226, 18), (248, 19), (270, 21), (288, 19), (302, 22, 1)],
             "#7fb6d6", "#a9d2e4"),
            ([(-2, 34, 1), (8, 32), (22, 36), (32, 37), (44, 32.4), (54, 35), (68, 41), (82, 39), (90, 35), (104, 38), (200, 34), (250, 30), (262, 32), (276, 37), (302, 36, 1)],
             "#2b73a6", "#5fa8d0"),
            ([(-2, 52, 1), (20, 56), (40, 50), (64, 44), (84, 48), (110, 56), (220, 50), (250, 46), (274, 54), (302, 50, 1)], "#1f649a", "#3f95c8")):
        k.add(path(sm(d + [(302, 152, 1), (-2, 152, 1)]), k.lin([(0, c0), (.5, c1), (1, c1)])))
    # autumn woods on the left slope, dark firs on the right
    k.add(path(sm([(-2, 58, 1), (8, 64), (20, 71), (34, 74), (50, 78), (70, 88), (90, 100), (120, 106), (170, 112), (200, 120), (200, 152, 1), (-2, 152, 1)]), "#1d4560"))
    for i in range(84):
        x = -2 + (i * i * 7 + i * 31) % 151
        y = 67 + x * .3 + (i * .62)
        r = 3 + i * i % 5 * .5
        k.add(star(x, y, r, ("#566043", "#33564f", "#6b6644", "#274b56", "#77704c", "#2f5a5c")[i * i % 6 if i % 2 else i % 6], inner=.74, rot=i * 25, points=8),
              star(x + r * .2, y - r * .3, r * .5, ("#7f7a52", "#4c7064", "#938458", "#3a6168")[i % 4], inner=.7, rot=i * 40, points=7, opacity=.7))
    for x, b, h, c in ((222, 126, 26, "#2b5c6e"), (238, 134, 38, "#20485a"), (262, 134, 40, "#2b5668"), (296, 130, 62, "#1c3c48"), (250, 138, 44, "#17353f"),
                       (276, 140, 60, "#142e36"), (288, 142, 50, "#1c3a3e"), (266, 142, 50, "#122a31"), (299, 144, 40, "#2c4438"), (4, 72, 16, "#17394f"), (14, 74, 12, "#17394f"),
                       (46, 84, 15, "#17394f"), (60, 90, 14, "#17394f"), (146, 124, 22, "#1d4458"), (154, 124, 26, "#1a3d50"), (140, 126, 18, "#1d4458")):
        k.add(_fir(x, b, h, c))
    k.add(path(sm([(-2, 136, 1), (14, 131), (34, 124), (54, 117.6), (66, 115), (84, 119), (104, 127), (118, 131), (136, 127), (160, 119), (180, 122), (200, 124), (224, 128), (250, 132),
                   (276, 134), (302, 146, 1), (302, 152, 1), (-2, 152, 1)]), "#b3b6b8"),
          path("M-2 146C40 136 90 140 140 150L140 152L-2 152ZM180 152C214 138 262 138 302 150L302 152Z", "#9a9ea1", .7),
          path("M40 126C60 122 74 124 96 132C74 130 56 130 40 126ZM206 128C232 132 250 134 270 140C244 138 222 134 206 128Z", "#d2d5d7", .7))
    # black bear in full stride
    ink = "#06070a"
    bear = [(89, 39.6), (95, 36), (103, 31), (112, 28), (121, 25.4), (130, 24.4), (140, 25.6), (148, 28), (155, 30), (165, 29.6), (180, 28.8), (195, 28.4), (210, 29), (222, 30.6),
            (229.6, 31.8, 1), (230.4, 29.2), (233.4, 27.8), (237, 29.4), (238.6, 32, 1), (240, 28.4), (243.6, 26.2), (247.6, 28), (249.4, 32), (249.8, 35.4), (253.6, 38), (258.4, 41),
            (262.4, 45), (265, 50), (268, 55), (273, 59), (277, 61.2), (278, 64), (276.4, 67), (274.6, 70), (270, 71.4), (262, 71.4), (254, 72.6), (244, 73.4), (234, 74.6), (225.6, 75.4),
            (222.2, 77.6), (221.4, 83), (220.6, 92), (220.4, 100), (223.4, 106), (229, 113), (235, 121), (240, 130), (244, 137), (248, 141.4), (246.6, 144), (238.4, 144), (238.4, 141),
            (235, 137), (229, 131.6), (221, 128), (210, 123), (201, 117, 1), (199.4, 121, 1), (197, 115, 1), (195.8, 118.6, 1), (193.4, 111.6, 1), (191.8, 113.6, 1), (190.4, 107, 1), (187.6, 113), (184, 121),
            (182.6, 129), (185, 136), (189.6, 140.6), (188.4, 144.4), (181, 146.8), (172.6, 146.8), (169, 143), (168, 136), (166, 127), (163.2, 118), (161.6, 110, 1), (163.4, 109, 1), (162.6, 104, 1), (165.4, 99.4),
            (163.6, 97.8), (157, 100.6), (150, 102.6), (142, 103.6), (134, 104.2), (131, 107), (130, 113), (128, 121), (127, 128), (128.6, 134), (133.4, 138.6), (139, 141), (141, 143.6), (139, 145.6),
            (128, 146), (115, 145.6), (109.4, 143), (108.4, 136), (107, 128), (105, 120), (101.6, 113, 1), (102.4, 111, 1), (100, 106.4, 1), (95, 105.8), (89, 110), (84, 115), (78, 120), (71, 127), (68.6, 132, 1),
            (66.6, 129.6, 1), (64, 134.6, 1), (62, 133, 1), (57.6, 138.4), (60.6, 141), (59.6, 144.2), (52, 145), (46, 143.4), (44.6, 137), (46, 128), (50, 120), (55, 112), (57, 105, 1), (59.4, 104, 1), (59.4, 98, 1), (62, 96.6, 1),
            (62, 91, 1), (64.4, 88, 1), (64, 83.4, 1), (66.4, 79), (69, 71), (74, 64), (78, 57), (80.4, 50), (84, 44)]
    k.add(path(sm(bear), ink))
    # paw print and address
    for x, y, rx, ry, r in ((14.6, 59.6, 4.1, 6.4, -4), (26, 57.6, 4.5, 8.4, 6), (37.8, 56.8, 4.5, 8.2, 8), (49.4, 59, 4.4, 7.8, 0), (60, 66.4, 4.8, 7, -14)):
        k.add(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="none" stroke="#fff" stroke-width="1.7" transform="rotate({r} {x} {y})"/>')
    k.add(slivers([(14, 51.4, 13.8, 46.6, 0, .8), (26, 47, 27.4, 42, 0, .8), (39.4, 46.4, 41, 41, 0, .8), (52.6, 50, 53.8, 45.6, 0, .8), (62.6, 58.4, 64, 54.4, 0, .8)], "#ffffff"),
          path("M55 74.6C46 70 24 69.6 15 73C5 80 3 95 9.4 105.4C20 107 32 104 42 97.6C46 95 48 92.6 49.6 91.6C56 90 60 84 57.6 75.4", "none", stroke="#ffffff", sw=1.9, cap="round"),
          ln(10, 54, 88, "BearWise", 11, "#ffffff", SANS, "700"), ln(239.6, 296.4, 91.8, "BEARWISE.ORG", 7.6, "#ffffff", GEO, "700", ls=.5))
    k.add(boxes("#e8f0f4"))
    k.add(ln(77, 219, 18.8, "TENNESSEE", 21, "#0b0b0b", SLAB, "700", ls=3))
    dies(k, "0000", 108, 30, 40, 54, 23, "#f4f6f7")
    o = dict(stroke="#1c2226", sw=1.6)
    k.over(ln(69, 139.6, 141.4, "BEAR C", 20, "#ffffff", SLAB, "700", **o), ln(158, 227, 141.4, "UNTRY", 20, "#ffffff", SLAB, "700", **o), _tri(148.6, 134.4, 7.7))


@tn("Fish & Wildlife Species - Turkey")
def turkey_plate(k):
    k.face = "#e6eff7"
    ink = "#14141a"
    cx, cy, rx, ry = 49.6, 78, 40.6, 43
    a0, a1, n = -112, 84, 19

    def at(a, f):
        r = math.radians(a)
        return cx + rx * f * math.sin(r), cy - ry * f * math.cos(r)

    def band(f0, f1, fill, opacity=None):
        pts = [at(a0 + (a1 - a0) * i / 40, f1) for i in range(41)] + [at(a1 - (a1 - a0) * i / 40, f0) for i in range(41)]
        return poly(pts, fill, opacity)

    # tail fan: buff tips, black band, barred feathers, copper centre
    step = (a1 - a0) / n
    for i in range(n):
        x, y = at(a0 + step * (i + .5), .955)
        k.add(ellipse(round(x, 1), round(y, 1), 4.3, 2.5, ink, rotate=round(a0 + step * (i + .5), 1)))
        k.add(ellipse(round(x, 1), round(y, 1), 3.7, 1.9, "#e8d3b8", rotate=round(a0 + step * (i + .5), 1)))
    k.add(band(.1, .945, ink), band(.1, .84, "#8d6a50"), band(.1, .7, "#a4633c"), band(.1, .52, "#7a3f28"))
    for f in (.6, .645, .69, .735, .78, .82):
        pts = [at(a0 + (a1 - a0) * i / 60, f + (.008 if i % 2 else -.008)) for i in range(61)]
        k.add(path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts), "none", stroke="#2a1c18", sw=.8, opacity=.85 if f > .66 else .5))
    for i in range(n + 1):
        (x0, y0), (x1, y1) = at(a0 + step * i, .3), at(a0 + step * i, .93)
        k.add(line(round(x0, 1), round(y0, 1), round(x1, 1), round(y1, 1), ink, .55, .8))
    for i in range(n):
        (x0, y0), (x1, y1) = at(a0 + step * (i + .5), .5), at(a0 + step * (i + .5), .8)
        k.add(line(round(x0, 1), round(y0, 1), round(x1, 1), round(y1, 1), "#c98d62", .6, .8))
    # legs, then the wing tips trailing on the ground, then the body
    red = "#de3040"
    k.add(path("M53 116L55.6 128L55.4 134L51 136.4M55.4 134L57.4 137.4M55.6 130L53 130.6M59.6 116L59.4 128L58.6 133.6L55 136M58.6 133.6L62.6 136.6M59.4 129.6L61.6 130.4", "none",
               stroke=red, sw=2, cap="round", join="round"),
          path(sm([(60, 114, 1), (60.4, 123), (62.4, 127), (66, 130.4, 1), (65.4, 132.4, 1), (69.6, 134, 1), (69, 136, 1), (74, 137.4), (80, 133), (84, 122), (85.8, 108), (84, 96, 1)]), ink),
          "".join(path(f"M{62 + i * 3.1:.1f} {118 - i * .7:.1f}C{66 + i * 3:.1f} {122 - i * .6:.1f} {70 + i * 2.3:.1f} {128 - i * 1.4:.1f} {73.4 + i * 1.7:.1f} {134.4 - i * 2.6:.1f}", "none", stroke="#dfe2e6",
                       sw=1, opacity=.9).replace("/>", ' stroke-dasharray="1.1 1.3"/>') for i in range(7)))
    body = [(43, 66), (48, 60.6), (55, 58), (63, 59), (71, 62.6), (77, 68.6), (81.6, 76), (85, 82), (87.8, 89), (88, 97), (86, 106), (82, 113), (74, 117.4), (64, 119), (52, 118.4), (42, 115), (35.4, 107), (33, 96),
            (33.6, 86), (36.4, 76)]
    k.add(path(sm(body), ink))
    sheen = [(37, 80, 34.6, 94, 1.5, .8), (39.6, 76, 36.6, 90, 2, .8), (42.6, 72, 39, 84, 2, .7), (46, 69, 41.6, 78, 1.5, .7), (50, 67.6, 46, 74, 1, .6), (36, 98, 38.6, 108, -1, .8), (39.6, 96, 42, 107, -1, .7),
             (44, 90, 45, 103, -1, .6), (49, 84, 49, 98, -1, .6), (84, 84, 86, 96, -1.5, .9), (81, 82, 83.4, 95, -1.5, .7), (78, 80, 80, 90, -1, .6)]
    wing = [(56.6 + i * 2.2, 94 + i * 2.6, 78 - i * .5, 99 + i * 1.7, 4.4 - i * .2, .7) for i in range(6)]
    k.add(slivers(sheen, "#8b929e", .85), slivers(wing, "#c9ced6", .9), slivers([(70, 104, 72.4, 117, 0, 1.4), (72.6, 103, 73.6, 116, 0, 1)], "#4a4a52"),
          slivers([(60 + i * 3, 66 + abs(2 - i) * .8, 59 + i * 3.2, 76, 0, .5) for i in range(5)], "#5a606c", .7))
    # head: pale crown, blue face, red wattles and snood
    k.add(path(sm([(62.4, 68), (62.6, 63.6), (65.4, 61.4), (68.8, 62.6), (70, 66.4), (70.6, 72), (72.4, 78), (74, 84), (73.4, 88), (69.4, 89), (65, 87.8), (64.4, 82), (65, 77), (63.4, 72.6)]), red),
          path(sm([(62.6, 67), (63, 63.4), (65.6, 61.6), (68.6, 62.8), (69.8, 66.4), (70, 71), (70.6, 76), (68.4, 78.6), (65.8, 77), (63.8, 72.4)]), "#4a7cc8"),
          path(sm([(63.4, 64.6), (65.6, 61.8), (68.4, 63), (69.2, 65.6), (66.4, 66.4)]), "#eef4fb"), circle(66.4, 68, .95, ink), circle(66.6, 67.8, .3, "#fff"),
          path("M68.6 67.6C71 68 73.6 69.6 74.8 72.2C73 73 71 72.8 69.4 71.8Z", "#d9b45a", stroke="#7a5a20", sw=.3), path("M69 66.4C70.8 67.4 71.8 70.6 71.2 75.4C69.8 73.6 69.2 70 69 66.4Z", "#e8505c"),
          path("M66 80C67 83 67 85 66.4 87M70 80C71 83 71.4 85 71.2 87.6", "none", stroke="#a51d2c", sw=.6, cap="round"),
          path("M46 138.4C56 137 72 137 88 138.6C74 140 58 140 46 138.4Z", "#b9a48c", .7))
    k.add(rect(16, 121, 32, 24, "#e6eff7", rx=5, opacity=.0), boxes("#8f98a4"))
    k.add(ln(76, 220, 27, TN, 26, ink, SCRIPT, "700", ls=4, stroke=ink, sw=.5))
    dies(k, "0001", [115, 186, 222, 257], top=42, h=67, w=28)
    stk(k, "WT", 150, 43, 65, 19)
    k.over(rect(89, 117, 139, 21, "#2a5db0"), ln(93, 224, 132.6, "Volunteer for Wildlife", 16, "#f2f7fc", SCRIPT, "700"))


@tn("Fisk University")
def fisk(k):
    navy, gold = "#1f2f68", "#f4bd1c"
    k.face = k.lin([(0, gold), (.12, "#f2c23a"), (.2, "#cfc48e"), (.3, "#a9bcc4"), (.45, "#c4cbbd"), (.62, "#f0d489"), (1, "#e8c778")])
    # sunset clouds
    for x, y, w, h in ((52, 46, 60, 4), (112, 41, 54, 6), (150, 36, 60, 3.4), (100, 53, 60, 4), (120, 66, 40, 4), (214, 38, 50, 3), (232, 52, 60, 4), (274, 46, 40, 5), (0, 56, 30, 3), (150, 78, 50, 4),
                       (226, 72, 50, 4), (280, 62, 30, 5), (96, 82, 40, 3)):
        h *= .62
        k.add(path(f"M{x} {y + h * .5:.1f}C{x + w * .1:.0f} {y - h} {x + w * .25:.0f} {y - h * .4:.1f} {x + w * .35:.0f} {y - h}C{x + w * .5:.0f} {y - h * 1.8:.1f} {x + w * .6:.0f} {y - h} {x + w * .72:.0f} {y - h}"
                   f"C{x + w * .86:.0f} {y - h * 1.2:.1f} {x + w:.0f} {y} {x + w} {y + h * .5:.1f}C{x + w * .7:.0f} {y + h:.1f} {x + w * .3:.0f} {y + h:.1f} {x} {y + h * .5:.1f}Z", "#f8c44e", .85))
    brick, dbrick, slate, stone, dstone, pane = "#b9694a", "#8e4a36", "#8d8580", "#b8ae90", "#968c70", "#e9ecec"
    # hip-roofed brick hall
    k.add(path("M48 128V82L64 72L70 78V65H99V128Z", brick), path("M48 82L62 73L71 74L71 82Z", slate), path("M69 66L78 51H86L99.6 67L70 65Z", slate), path("M78 51V47M86 51V47.6", "none", stroke=dbrick, sw=.8),
          path("M48 84H71V82H99", "none", stroke=dbrick, sw=1.2), "".join(rect(81.4 + i * 4.4, 71.6, 3, 6, pane, stroke="#f7efe2", sw=.5) for i in range(3)),
          path("M60.4 109V98C60.4 93 65.6 93 65.6 98V109Z", pane, stroke="#f3e3cf", sw=.7), path("M82.6 113V101C82.6 94.6 92 94.6 92 101V113Z", dbrick), path("M84.6 113V102C84.6 98 90 98 90 102V113Z", "#4a2f28"),
          path("M99 85L110 87V128H99Z", dbrick))
    # chapel with its steepled tower
    k.add(path("M96 104L112 80H130V104L160 104V128H100Z", "#776c69"), path("M96 104L112 80H130L136 104Z", "#8b817d"), path("M112 80L104 100M118 80L112 104M124 80L122 104", "none", stroke="#6b6260", sw=.6),
          path("M129 71V101H151V71L140 66Z", "#6d5b57"), path("M128.4 72L140 42L151.6 72C144 69.6 136 69.6 128.4 72Z", "#8a817f"), path("M140 42V70M134.4 57L134 71M145.6 57L146 71", "none", stroke="#6b6260", sw=.5),
          path("M131.4 97V80C131.4 76 136 76 136 80V97ZM141.6 97V80C141.6 74.6 148.4 74.6 148.4 80V97Z", "#c9b1a0", stroke="#4b3c3a", sw=.6), path("M145 77V97M141.6 86H148.4M133.7 78V97", "none", stroke="#4b3c3a", sw=.5))
    # stone tower block
    k.add(path("M152 128V88L172 87.4V128Z", dstone), path("M173.4 128V56H178V54H184V56H186V42H190V40.4H198V42H204V40.4H212V42H218V56H220V54.4H228V56H230V128Z", stone),
          path("M173.4 58H186V128H180V100H173.4Z", dstone, .5), path("M212 56H218V82H212Z", dstone, .6),
          "".join(rect(189.6 + c * 5.4, 48 + r * 7, 2.6, 4.6, pane, stroke=dstone, sw=.4) for c in range(5) for r in range(5)),
          "".join(rect(x, 60 + r * 9, 2.4, 5, pane, stroke=dstone, sw=.4) for x in (178.4, 222.6) for r in range(4)), line(184, 82, 220, 82, "#d9d0b6", 1),
          "".join(rect(188 + c * 11.4, y, 5, 7, pane, stroke=dstone, sw=.5) for c in range(3) for y in (90, 103)), path("M198 128V120C198 114 207 114 207 120V128Z", "#5d523c"))
    # brick hall with a spired cupola
    k.add(path("M229 128V89L238 87H302V128Z", "#a65f42"), path("M229 92L236 86H302V95L292 97L284 92L272 97H252L245 91L238 97Z", "#4c4a58"), path("M239 108V98L245 90L251 98V108ZM274 108V98L280 90L286 98V108Z", brick, stroke="#e2c3a6", sw=.6),
          "".join(rect(x, 100, 3, 6.4, pane) for x in (243.4, 278.4, 292)), path("M255 128L260 86H271L277 128Z", "#6b4032"), path("M258.6 87H272.6L273.4 82H257.8Z", dbrick),
          rect(258.6, 68, 14, 14, "#7b4a3a"), "".join(rect(259.6 + i * 3.4, 69, 1.8, 13, "#efe9dc") for i in range(4)), path("M256 68L257 60L259.6 64L262 60.4L265.6 63.4L269 60.4L271.6 64L274.2 60L275 68Z", dbrick),
          path("M258.4 63L265.6 35L272.8 63Z", "#9d553c"), line(265.6, 36, 265.6, 32.6, dbrick, .8), "".join(rect(x, 81, 3, 7, dbrick) for x in (233, 288)))
    # shrubs, fade into navy
    k.add("".join(ellipse(94 + i * 9.4, 116 + (i % 2) * 3, 8, 8, ("#6d7450", "#7d8158")[i % 2]) for i in range(8)),
          rect(0, 96, 300, 54, k.lin([(0, navy, 0), (.4, navy, .62), (.6, navy, .96), (1, navy)])))
    # the cupola in silhouette at the left
    lit = "#e9d9b4"
    k.add(path("M27.8 21L31 28L29.6 30L31.6 33L30 36C36 48 42 60 47.4 70L49.6 71L51 76L48.6 81L49 91H46.6V97L47.4 101L45 103L46 116L50 126H5.6L9.6 116L10.6 103L8.2 101L9 97V91H6.6L7 81L4.6 76L6 71L8.2 70"
               "C13.6 60 19.6 48 25.6 36L24 33L26 30L24.6 28Z", navy),
          path("M27.8 62L30 66.6L27.8 71L25.6 66.6ZM25 40L16 74L9.6 76L22 46ZM30.6 40L39.6 74L46 76L33.6 46Z", lit),
          path("M27.8 72L36.4 87L34 90.6L27.8 79L21.6 90.6L19.2 87ZM12 79L18.6 90H15L12 84.4L9.6 90L8.6 86ZM43.6 79L37 90H40.6L43.6 84.4L46 90L47 86Z", lit),
          path("M13.6 113V99C13.6 95 17.6 95 17.6 99V113ZM20.6 113V97C20.6 91.6 25.6 91.6 25.6 97V113ZM30 113V97C30 91.6 35 91.6 35 97V113ZM38 113V99C38 95 42 95 42 99V113Z", lit, .8),
          path("M10 117H45.6", "none", stroke=lit, sw=1.4))
    k.add(boxes("#93907a"))
    k.add(ln(82, 228, 24.6, "TENNESSEE", 24, navy, SERIF, "400"))
    dies(k, "0000", 108, 34, 47, 58, 25, "#ffffff", stroke=navy, sw=2.2)
    k.over(ln(49, 260, 139.4, "FISK UNIVERSITY", 21.4, "#ffffff", SERIF, "400"), ln(63, 237, 147, "“Her Sons and Her Daughters are Ever on the Altar”", 7, gold, ROUND, "400", "italic"))


@tn("Fraternal Order of Police")
def fop(k):
    k.face = "#eceff8"
    blue, tan = "#2b3a9a", "#ddbb80"
    k.add(boxes("#9aa1b4", "tl bl br"), year("14", INK, box="#9aa1b4"), ln(67, 232, 31, "TENNESSEE", 30, blue, OLDSERIF, "400"))
    # member's star in a lettered ring
    cx, cy = 258, 78.4
    k.add(circle(cx, cy, 32.6, "#f2f3f8", stroke=tan, sw=1.1), circle(cx, cy, 23, tan), star(cx, cy, 29.4, tan, inner=.4), star(cx, cy, 25, blue, inner=.42), circle(cx, cy, 11.2, tan), circle(cx, cy, 10, "#f4efe4"),
          circle(cx, cy, 6.4, tan), star(cx, cy, 5, "#f4efe4"))
    for a in range(5):
        r = math.radians(-90 + 72 * a)
        k.add(line(round(cx + 13 * math.cos(r), 1), round(cy + 13 * math.sin(r), 1), round(cx + 21 * math.cos(r), 1), round(cy + 21 * math.sin(r), 1), "#8f9ad4", .7))
    k.add(arc(cx, cy, 25.2, -41, -11, "MEM", 6.6, blue, SANS, "800"), arc(cx, cy, 25.2, 11, 41, "BER", 6.6, blue, SANS, "800"),
          arc(cx, cy, 29.9, 278, 219, "FRATERNAL", 5.8, blue, CONDENSED, "700", inside=True), arc(cx, cy, 29.9, 205, 157, "ORDER OF", 5.8, blue, CONDENSED, "700", inside=True),
          arc(cx, cy, 29.9, 139, 96, "POLICE", 5.8, blue, CONDENSED, "700", inside=True))
    dies(k, "0000", [49, 86, 124, 161], top=44, h=68, w=28)
    stk(k, "FP", 204, 45, 66, 19)
    k.over(rect(67, 120.6, 165, 26.4, "#e2c18a"), ln(116, 185, 132.6, "ACTIVE MEMBER", 13, blue, CONDENSED, "500"), ln(85, 212, 144, "FRATERNAL ORDER OF POLICE", 13, blue, CONDENSED, "500"))


@tn("Friends of Shelby Bottoms")
def shelby_bottoms(k):
    k.face = k.lin([(0, "#9fd0ec"), (1, "#8fcbee")], x2=1, y2=1)
    k.add(ellipse(150, 12, 130, 80, k.rad([(0, "#f2f4f0", .95), (.5, "#dbe9f0", .6), (1, "#a8d6f0", 0)], r=.5)))
    pale, dark, green, cream = "#dff1fa", "#364a38", "#5da957", "#fbf8ea"
    # railroad trestle and through truss, pale against the sky
    k.add(rect(0, 82.4, 300, 4, pale), rect(0, 87.2, 300, 7.4, pale), path("M210 83L231 60.6C254 57 278 55.4 302 55", "none", stroke=pale, sw=3),
          path("M231.6 61V83M252.6 59V83M277 57V83M231.6 63L252 83M252.6 60L276 83M277 59L302 83M222 72L231 82M252 71.6H302", "none", stroke=pale, sw=2.2))
    for x in (30, 75):
        k.add(path(f"M{x - 7} 94L{x - 9} 138M{x + 7} 94L{x + 9} 138", "none", stroke=pale, sw=2.6), path(f"M{x - 7} 96L{x + 8} 119L{x - 9} 138M{x + 7} 96L{x - 8} 119L{x + 9} 138M{x - 8} 119H{x + 8}", "none", stroke=pale, sw=1.4))
    k.add("".join(path(f"M{x} 94H{x + 6}L{x + 7.6} 140H{x - 1.6}Z", pale) for x in (119, 163, 206)),
          path("M125 101.6H163M169 101.6H206M125 101L133 95L141 101L148 95L156 101L163 95M169 101L176 95L184 101L191 95L199 101L206 95", "none", stroke=pale, sw=1.5))
    # rolling greenway with a dark ridge line and river grass
    k.add(path("M-2 133.6C40 138 80 128 116 118C146 109 176 106 204 108.4C240 112 272 124 302 137L302 152L-2 152Z", dark), path("M-2 137C40 141 82 131 118 121C148 112 176 109.4 204 111C240 114.6 272 126 302 139L302 152L-2 152Z", cream),
          path("M-2 139C40 143 84 133 120 123C148 114.6 178 111.6 204 113C240 116.6 270 128 294 137.4C262 134 246 141 226 152L-2 152Z", green),
          path("M-2 140C12 148 40 152 70 148.6C104 144.6 136 137.6 166 142C178 144.4 186 148 192 152L-2 152Z", cream), path("M-2 144C16 152 60 152 90 149C114 146 140 141 164 145C174 147 180 149.6 184 152L-2 152Z", "#a9d9f2"),
          path("M232 152C246 142 264 136.6 302 140L302 152Z", cream), path("M240 152C252 144.4 270 140 302 143L302 152Z", "#a9d9f2"),
          slivers([(240 + i * 4.2, 152, 239 + i * 4.4, 144.4 - (i % 3), .6, .8) for i in range(15)] + [(4 + i * 5, 152, 4 + i * 5.1, 147 - (i % 3) * .6, .4, .7) for i in range(8)]
                  + [(112 + i * 5, 152, 112 + i * 5.1, 145.6 - (i % 3), .4, .7) for i in range(12)], cream),
          # a wading bird in the grass
          path("M270 142.6C273 139.6 277.6 139.6 279.6 143C282.4 145 285 148 287.6 152H278C276 149 274.4 146 273.4 144.2Z", "#eab04a"))
    k.add(boxes("#46605e"))
    k.add(ln(78, 224, 19.6, "TENNESSEE", 19.6, dark, ROUND, "700", ls=5), arc(51, 89, 42, -42, 42, "FRIENDS OF", 10.4, dark, MARKER, "700"),
          ln(9, 95, 84, "Shelby", 40, dark, "SignPainter,'Brush Script MT','Snell Roundhand',cursive", "400", stroke=dark, sw=1.8), ln(9, 94.6, 103.4, "PARK & BOTTOMS", 10.4, dark, MARKER, "700"))
    dies(k, "0000", 126, 33, 38, 60, 25, "#22372a")
    k.over(ln(146, 228, 136, "East Nashville", 18, cream, "SignPainter,'Marker Felt','Chalkboard SE',cursive", "400"))


def _apple_books(k, x, y):
    """Red apple with a mortarboard on three labelled school books, about 74x70 from (x, y)."""
    books = [("#2b5fb5", "READING", 0), ("#3a8fc8", "WRITING", 5), ("#1f4a96", "ARITHMETIC", 1)]
    for i, (c, word, dx) in enumerate(books):
        by = y + 44 + i * 9
        k.add(rect(x + dx, by, 70, 9, c, rx=1.5), rect(x + dx + 66, by + 1, 3, 7, "#f4f1e6"),
              ln(x + dx + 8, x + dx + 60, by + 7, word, 6.4, "#ffffff", SANS, "800"))
    ax, ay = x + 36, y + 30
    k.add(path(sm([(ax, ay - 12), (ax + 10, ay - 16), (ax + 17, ay - 7), (ax + 15, ay + 7), (ax + 6, ay + 14),
                   (ax, ay + 12), (ax - 6, ay + 14), (ax - 15, ay + 7), (ax - 17, ay - 7), (ax - 10, ay - 16)]), "#d8231e"),
          path(sm([(ax - 11, ay - 10), (ax - 6, ay - 13), (ax - 4, ay - 6), (ax - 9, ay + 2), (ax - 13, ay - 3)]), "#f47e70", .8),
          path(f"M{ax} {ay - 12}L{ax + 1} {ay - 20}", "none", stroke="#5a3a1a", sw=2),
          path(sm([(ax + 2, ay - 18), (ax + 9, ay - 23), (ax + 14, ay - 20), (ax + 7, ay - 16)]), "#3a8a2a"),
          # mortarboard resting on the apple
          poly([(ax - 18, ay - 25), (ax + 2, ay - 33), (ax + 22, ay - 25), (ax + 2, ay - 18)], "#141414"),
          path(f"M{ax - 9} {ay - 23}V{ay - 17}C{ax - 3} {ay - 14} {ax + 7} {ay - 14} {ax + 13} {ay - 17}V{ay - 23}", "#141414"),
          path(f"M{ax + 2} {ay - 25}L{ax + 18} {ay - 22}V{ay - 12}", "none", stroke="#e2b53a", sw=1.1), circle(ax + 18, ay - 11, 1.6, "#e2b53a"))


@tn("Helping Schools")
def helping_schools(k):
    k.face = k.lin([(0, "#e9edf4"), (.5, "#f7f8fb"), (1, "#e6eaf1")])
    k.add(boxes("#9aa3b4"), ln(71, 236, 31, "TENNESSEE", 29, "#203a8c", OLDSERIF, "700"))
    _apple_books(k, 14, 44)
    dies(k, "0000G", 117, 37, 40, 76, 30)
    k.over(rect(80, 118, 146, 26, "#1d3a8a"), ln(87, 219, 138, "HELPING SCHOOLS", 17, "#ffffff", CONDENSED, "700"))


@tn("Historic Franklin")
def historic_franklin(k):
    k.face = k.lin([(0, "#cfe0ee"), (.55, "#edf2f6"), (1, "#e4e9e4")])
    dark, grey, pale = "#2b2b2b", "#6d6d6d", "#cfcfcf"
    # magnolias behind the house
    for cx, cy, r in ((12, 58, 18), (30, 46, 16), (100, 52, 15), (112, 70, 14), (6, 80, 14)):
        k.add(circle(cx, cy, r, "#3d4a3a", .85))
    # two-storey brick house with a double gallery porch
    k.add(poly([(20, 54), (58, 40), (96, 54)], dark), rect(24, 54, 70, 56, grey), rect(24, 54, 70, 3, dark),
          rect(30, 34, 6, 14, dark), rect(80, 36, 6, 14, dark))
    for i in range(4):
        x = 30 + i * 17
        k.add(rect(x, 60, 8, 12, pale, stroke=dark, sw=.8), rect(x, 82, 8, 14, pale, stroke=dark, sw=.8),
              line(x + 4, 60, x + 4, 72, dark, .5), line(x + 4, 82, x + 4, 96, dark, .5))
    k.add(rect(22, 76, 74, 2.4, dark), "".join(rect(24 + i * 11.3, 78, 2, 32, "#ececec") for i in range(7)),
          rect(22, 108, 74, 3, dark), path("M24 76H94M24 98H94", "none", stroke="#ececec", sw=1))
    # a row of sunflowers along the fence line
    k.add(rect(0, 106, 300, 14, "#5e7f3a"))
    for i in range(20):
        x, y = 8 + i * 15.4, 108 + (i % 3) * 3
        k.add(path("".join(sl(x, y, x + 6 * math.cos(a), y + 6 * math.sin(a), 0, 1.6) for a in [j * math.pi / 6 for j in range(12)]), "#f0b820"),
              circle(x, y, 2.6, "#5a3a14"))
    k.add(boxes("#8c9aa8", "tl tr br"), ln(67, 233, 33, "Tennessee", 30, "#141414", OLDSERIF, "700"))
    stk(k, "FT", 122, 40, 66, 18)
    dies(k, "0000", 160, 37, 40, 66, 30)
    k.over(ln(74, 226, 141, "Historic Franklin", 20, "#141414", OLDSERIF, "700"))


def _kneeling(k, fill, dark, hi):
    """A police officer kneeling on one knee, elbow on the raised knee and head bowed into the hand, facing right."""
    def limb(d, w, c):
        return path(d, "none", stroke=c, sw=w, cap="round", join="round")
    k.add(limb("M56 88L48 110L24 111", 11, dark), path("M14 104C18 102 24 104 26 108L26 114H12Z", dark),
          path(sm([(50, 46), (62, 44), (72, 50), (70, 70), (66, 88), (52, 90), (46, 70), (46, 56)]), fill),
          limb("M60 86L92 80L94 106", 11, fill), path("M88 104H104C108 106 108 112 106 114H88Z", dark),
          limb("M66 52L86 74", 8, dark), limb("M86 74L72 46", 7, fill), circle(70, 44, 3.6, fill),
          circle(66, 38, 7.4, fill), path("M57 34C58 26 70 25 74 31L78 36L70 35C66 33 62 34 58 36Z", dark),
          path("M48 76H68", "none", stroke=dark, sw=2.4), circle(56, 58, 2, "#e8edf6"),
          path("M50 50C52 60 52 70 50 80M64 90L88 84M90 84L92 102", "none", stroke=hi, sw=1, cap="round", opacity=.8))


@tn("Honoring Law Enforcement")
def honoring_law(k):
    k.face = k.lin([(0, "#232323"), (1, "#0d0d0d")])
    k.add(boxes("#555555"), rect(0, 63, 112, 9, "#2a57d8"))
    _kneeling(k, "#93a7cc", "#3d5180", "#e6ecf7")
    k.add(circle(226, 76, 44, "#1c1c1c", stroke="#454545", sw=4.5))
    for a in (-90, 30, 150):
        r = math.radians(a)
        k.add(star(226 + 21 * math.cos(r), 76 + 21 * math.sin(r), 15, "#454545", rot=a + 180))
    k.add(ln(116, 186, 31, "Tennessee", 19, "#ffffff", SANS, "600"))
    dies(k, "0000", 128, 27, 50, 54, 22, "#f2f2f2")
    k.over(ln(94, 206, 140, "Honoring The Fallen", 15, "#ffffff", SANS, "600"))


def _fire_cross(cx, cy, r, red, white="#ffffff"):
    """A fire-service cross: four flared, notched arms round a ring."""
    out = ""
    for a in range(4):
        arm = (f"M{-r * .22:.1f} {-r * .28:.1f}L{-r * .55:.1f} {-r * .92:.1f}L{-r * .2:.1f} {-r * .8:.1f}L0 {-r:.1f}"
               f"L{r * .2:.1f} {-r * .8:.1f}L{r * .55:.1f} {-r * .92:.1f}L{r * .22:.1f} {-r * .28:.1f}Z")
        out += f'<g transform="translate({cx} {cy}) rotate({a * 90})">' + path(arm, red) + path(arm, "none", stroke=white, sw=.9) + "</g>"
    return out + circle(cx, cy, r * .4, white, stroke=red, sw=r * .08) + circle(cx, cy, r * .3, "none", stroke=red, sw=.8)


@tn("International Association of Firefighters")
def iaff(k):
    k.face = k.lin([(0, "#eeeeee"), (.5, "#f8f8f8"), (1, "#ebebeb")])
    red = "#e0242a"
    k.add(boxes("#a0a0a0"), ln(68, 232, 32, "TENNESSEE", 29, red, OLDSERIF, "400"))
    for i, ch in enumerate("IAFF"):
        k.add(text(16 + i * 6, 58 + i * 19, ch, 17, "#c7a46a", "400", OLDSERIF))
    k.add(_fire_cross(64, 78, 30, red), text(64, 85, "F", 20, red, "800", OLDSERIF),
          text(64, 64, "IAFF", 4.6, red, "700"), text(64, 97, "AFL-CIO", 4, red, "700"))
    dies(k, "0000", 112, 36, 42, 70, 30, red)
    stk(k, "FF", 250, 42, 70, 19, red)
    k.over(ln(90, 210, 141, "FIREFIGHTER", 18, red, OLDSERIF, "400"))


@tn("Isaiah 117 House")
def isaiah_117(k):
    k.face = "#ffffff"
    k.add(rect(0, 0, 300, 40, k.lin([(0, "#d6d6d6"), (1, "#c6c6c6")])), rect(0, 40, 300, 1.8, "#c8202a"),
          rect(0, 108, 300, 42, k.lin([(0, "#cdcdcd"), (1, "#bdbdbd")])), rect(0, 107, 300, 1.8, "#c8202a"),
          boxes("#7a7a7a"), ln(76, 224, 31, "TENNESSEE", 24, "#141414", SANS, "500"))
    k.add(circle(46, 74, 25, "#ffffff", stroke="#9a2a2a", sw=1.6),
          poly([(28, 74), (46, 58), (64, 74)], "#3a3a3a"), rect(32, 74, 28, 20, "#f4f4f4", stroke="#3a3a3a", sw=.8),
          rect(35, 79, 7, 15, "#c8202a"), rect(47, 78, 9, 8, "#3a86c8"), path("M51.5 78V86M47 82H56", "none", stroke="#ffffff", sw=.8),
          path(sm([(44, 95), (50, 89), (58, 88), (64, 92), (63, 95)]), "#3aa84a"), rect(56, 62, 3.4, 8, "#3a3a3a"))
    dies(k, "0000", 140, 32, 48, 54, 25, "#1c1c1c")
    k.over(ln(80, 160, 141, "Isaiah", 27, "#141414", SANS, "800"), ln(171, 222, 141, "117", 27, "#141414", SANS, "800"),
           poly([(158, 124), (166, 116), (174, 124)], "none", stroke="#c8202a", sw=2), rect(162, 124, 8, 9, "#c8202a"))


def _jeep(c="#ffffff"):
    """An off-road jeep three-quarter front, outlined in white on black, 112x80."""
    s = dict(fill="none", stroke=c, sw=1.6, join="round", cap="round")
    out = path("M0 62L4 54L56 50L64 38L106 40L112 52L110 82L66 82L62 68L0 72", **s)
    out += path("M56 50L52 22L64 20L70 38M52 22L104 20L106 40M60 50H106", **s)
    out += path("M64 54H108V78H64Z", **s) + "".join(path(f"M{72 + i * 5} 58V74", **{**s, "sw": 1.2}) for i in range(7))
    out += circle(68, 64, 4, "none", stroke=c, sw=1.4) + circle(104, 64, 4, "none", stroke=c, sw=1.4)
    out += path("M4 54C10 42 26 42 32 54M68 82C70 70 96 70 100 82", **s)
    for cx, cy, rx in ((18, 76, 17), (86, 92, 19)):
        out += ellipse(cx, cy, rx, rx * 1.05, "#0b0b0b") + ellipse(cx, cy, rx, rx * 1.05, "none") + circle(cx, cy, rx, "none", stroke=c, sw=2.2)
        out += circle(cx, cy, rx * .45, "none", stroke=c, sw=1.4) + "".join(
            line(cx + rx * .62 * math.cos(math.radians(a)), cy + rx * .62 * math.sin(math.radians(a)),
                 cx + rx * .92 * math.cos(math.radians(a)), cy + rx * .92 * math.sin(math.radians(a)), c, 1.6) for a in range(0, 360, 30))
    return out + path("M80 40L84 30M96 41L98 31", "none", stroke=c, sw=1.2)


@tn("Explore TN (Jeep)")
def explore_tn(k):
    k.face = "#0b0b0b"
    k.add(boxes("#5a5a5a"), ln(70, 232, 33, "TENNESSEE", 30, "#ffffff", SANS, "700"), g(_jeep(), -4, 40, 1.0),
          path("M104 136L132 112L142 120L168 92L182 104L192 96L216 120L228 112L262 136", "none", stroke="#ffffff", sw=1.6, join="round"),
          path("M168 92L172 104L178 100M192 96L196 106", "none", stroke="#ffffff", sw=1.2))
    dies(k, "0000", 144, 30, 42, 50, 24, "#f2f2f2")
    k.over(ln(196, 268, 142, "explore tn", 17, "#ffffff", "'Snell Roundhand','Apple Chancery',cursive", "400", style="italic"))


def _crest(cx, cy, field, gold, ribbon):
    """A generic coat of arms: helm and mantling over a quartered shield on a ribbon, about 60x70."""
    sh_d = f"M{cx - 17} {cy - 14}H{cx + 17}V{cy + 4}C{cx + 17} {cy + 18} {cx + 8} {cy + 26} {cx} {cy + 30}C{cx - 8} {cy + 26} {cx - 17} {cy + 18} {cx - 17} {cy + 4}Z"
    out = ""
    for d in (-1, 1):
        out += path(sm([(cx + d * 6, cy - 22), (cx + d * 20, cy - 24), (cx + d * 28, cy - 14), (cx + d * 26, cy + 4), (cx + d * 20, cy + 12),
                        (cx + d * 22, cy - 2), (cx + d * 16, cy - 12)]), ribbon)
        out += path(f"M{cx + d * 10} {cy - 21}C{cx + d * 22} {cy - 20} {cx + d * 24} {cy - 8} {cx + d * 22} {cy + 2}", "none", stroke=gold, sw=1.6)
    out += path(f"M{cx - 9} {cy - 18}C{cx - 10} {cy - 34} {cx + 10} {cy - 34} {cx + 9} {cy - 18}Z", "#9a9a9a", stroke="#3a3a3a", sw=.8)
    out += "".join(path(f"M{cx - 6} {cy - 27 + i * 3}H{cx + 6}", "none", stroke="#3a3a3a", sw=.9) for i in range(3))
    out += path(sh_d, "#ffffff", stroke="#2a2a2a", sw=1)
    out += path(f"M{cx} {cy - 14}H{cx + 17}V{cy + 4}H{cx}Z", field) + path(f"M{cx - 17} {cy + 4}H{cx}V{cy + 30}C{cx - 8} {cy + 26} {cx - 17} {cy + 18} {cx - 17} {cy + 4}Z", field)
    out += star(cx - 8.5, cy - 5, 5, gold) + star(cx + 8.5, cy + 13, 5, gold) + path(sh_d, "none", stroke="#2a2a2a", sw=1)
    out += path(f"M{cx - 30} {cy + 30}C{cx - 14} {cy + 36} {cx + 14} {cy + 36} {cx + 30} {cy + 30}L{cx + 34} {cy + 38}L{cx + 28} {cy + 38}"
                f"C{cx + 12} {cy + 44} {cx - 12} {cy + 44} {cx - 28} {cy + 38}L{cx - 34} {cy + 38}Z", ribbon)
    return out


@tn("Kappa Alpha Psi")
def kappa_alpha_psi(k):
    k.face = k.lin([(0, "#ebe8c0"), (.5, "#f3f1d2"), (1, "#e6e2b8")])
    red = "#c8202a"
    k.add(boxes("#a9a37c"), ln(76, 226, 30, "TENNESSEE", 23, "#1c1c1c", SANS, "400", ls=2))
    for i, ch in enumerate("ΚΑΨ"):
        k.add(text(22, 60 + i * 22, ch, 20, red, "400", OLDSERIF))
    k.add(_crest(72, 76, red, "#c9a23a", red), text(72, 128, "1911", 9, red, "700", SERIF))
    dies(k, "000", 130, 38, 42, 70, 31)
    stk(k, "NU", 256, 44, 66, 20)
    k.over(ln(94, 206, 142, "Kappa Alpha Psi", 18, red, OLDSERIF, "400"))


@tn("Le Bonheur Children's Hospital")
def le_bonheur(k):
    k.face = "#ffffff"
    k.add(boxes("#b8bec6"), ln(98, 204, 36, "Tennessee", 27, "#1f86c8", ROUND, "500"))
    hrt = sm([(42, 64), (52, 54), (64, 56), (68, 68), (60, 84), (42, 98, 1), (24, 84), (16, 68), (20, 56), (32, 54)])
    k.add(path(hrt, "#e0242a"), path(hrt, "none", stroke="#ffffff", sw=1.1), path(sm([(25, 60), (32, 58), (26, 70)]), "#ff7a74", .7))
    k.add(g(path(hrt, "none", stroke="#ffffff", sw=1), 4.2, 3.8, .9))
    dies(k, "0000", 116, 28, 46, 52, 23, "#1f3a6a")
    k.over(ln(168, 248, 132, "Le Bonheur", 19, "#1f3a6a", SERIF, "500"), ln(174, 246, 143, "Children's Hospital", 8.5, "#e0242a", SANS, "600"))


def _climber(c):
    """A lineman strapped to the pole, leaning back, spikes in the wood."""
    return path(sm([(48, 46), (53, 42), (58, 44), (58, 50), (55, 54), (60, 58), (64, 68), (58, 72), (57, 84), (62, 98),
                    (60, 100, 1), (54, 88), (50, 96), (46, 106), (43, 105, 1), (47, 92), (48, 78), (50, 66), (47, 60),
                    (44, 54)]), c) + path("M44 62L60 62M50 52L44 40", "none", stroke=c, sw=2.4, cap="round")


@tn("Lineman Power Tennessee")
def lineman(k):
    k.face = k.lin([(0, "#e4e2ec"), (.45, "#c9c6d6"), (1, "#7d7888")])
    dark = "#141418"
    for i in range(16):
        x = 96 + i * 13.4
        k.add(_fir(x, 116, 30 + (i * 7) % 18, "#57526a", (i % 3 - 1) * .6))
    k.add(path("M70 24C140 36 220 30 302 18M70 34C140 48 220 44 302 30M18 24C10 30 4 36 -2 40", "none", stroke=dark, sw=.9),
          rect(38, 8, 6, 112, dark), rect(16, 22, 56, 4.4, dark), rect(20, 34, 48, 3.6, dark),
          "".join(rect(x, 17, 2.6, 5, dark) for x in (18, 32, 62, 68)), _climber(dark))
    k.add(rect(0, 117, 300, 33, "#151515"), boxes("#6a667a", "tl tr"),
          ln(77, 223, 30, "TENNESSEE", 25, "#f6f6fa", SANS, "500", stroke="#4a4658", sw=1.2, ls=1))
    dies(k, "0000", 92, 36, 40, 72, 30)
    stk(k, "LT", 236, 42, 68, 19)
    k.over(ln(78, 222, 133, "LINEMEN POWER TENNESSEE", 11.5, "#ffffff", SANS, "700", ls=1), ln(108, 192, 144, "POWERINGTENNESSEE.ORG", 6.6, "#cfcfcf", SANS, "600", ls=1))


@tn("Masons")
def masons(k):
    k.face = k.lin([(0, "#e8ebf2"), (.5, "#f6f7fa"), (1, "#e4e7ef")])
    navy, gold = "#1f2f8a", "#e2b53a"
    k.add(boxes("#9aa3b4", "tl bl br"), year("09"), ln(66, 236, 31, "TENNESSEE", 28, navy, OLDSERIF, "400"),
          rect(16, 46, 52, 52, navy),
          path("M42 52L22 90M42 52L62 90", "none", stroke=gold, sw=3.4, cap="round"), circle(42, 52, 3, gold),
          path("M24 74L42 92L60 74", "none", stroke=gold, sw=3.6, join="miter"), text(42, 80, "G", 12, gold, "800", OLDSERIF))
    stk(k, "ML", 92, 42, 68, 20)
    dies(k, "0000", 136, 37, 40, 70, 31)
    k.over(rect(78, 116, 150, 26, navy), ln(118, 188, 137, "MASON", 21, gold, SANS, "800"))


def _bear_face(cx, cy, s, fur="#ffffff", line_c="#1f2a44", muzzle="#c7d3e4"):
    def p(pts):
        return [(cx + x * s, cy + y * s) + tuple(r) for x, y, *r in pts]
    out = circle(cx - 18 * s, cy - 22 * s, 8 * s, fur) + circle(cx + 18 * s, cy - 22 * s, 8 * s, fur)
    out += circle(cx - 18 * s, cy - 22 * s, 4 * s, line_c) + circle(cx + 18 * s, cy - 22 * s, 4 * s, line_c)
    out += path(sm(p([(0, -28), (14, -26), (24, -16), (27, -2), (30, 4, 1), (25, 6), (22, 16), (12, 26), (0, 30), (-12, 26),
                      (-22, 16), (-25, 6), (-30, 4, 1), (-27, -2), (-24, -16), (-14, -26)])), fur)
    out += path(sm(p([(0, 2), (10, 4), (13, 14), (6, 22), (0, 23), (-6, 22), (-13, 14), (-10, 4)])), muzzle)
    out += path(sm(p([(-6, 6), (6, 6), (4, 11), (0, 13), (-4, 11)])), line_c)
    out += path(f"M{cx:.1f} {cy + 13 * s:.1f}V{cy + 17 * s:.1f}M{cx - 6 * s:.1f} {cy + 19 * s:.1f}C{cx - 2 * s:.1f} {cy + 21 * s:.1f} {cx + 2 * s:.1f} {cy + 21 * s:.1f} {cx + 6 * s:.1f} {cy + 19 * s:.1f}",
                "none", stroke=line_c, sw=1.4 * s, cap="round")
    for d in (-1, 1):
        out += path(sm(p([(d * 6, -4, 1), (d * 15, -9), (d * 18, -5, 1), (d * 12, -1)])), line_c)
        out += path(f"M{cx + d * 4 * s:.1f} {cy - 12 * s:.1f}L{cx + d * 19 * s:.1f} {cy - 16 * s:.1f}", "none", stroke=line_c, sw=2 * s, cap="round")
        out += path(f"M{cx + d * 25 * s:.1f} {cy + 2 * s:.1f}L{cx + d * 19 * s:.1f} {cy + 9 * s:.1f}M{cx + d * 22 * s:.1f} {cy + 14 * s:.1f}L{cx + d * 15 * s:.1f} {cy + 18 * s:.1f}",
                    "none", stroke=line_c, sw=1.1 * s, cap="round")
    return out


@tn("Memphis Grizzlies")
def grizzlies(k):
    k.face = k.lin([(0, "#2a3554"), (.5, "#1f2943"), (1, "#141b30")], x2=1, y2=1)
    k.add("".join(path(f"M{x} 0L{x + 40} 0L{x - 40} 150L{x - 80} 150Z", "#ffffff", .03) for x in range(0, 380, 90)),
          path("M4 92C4 112 14 118 34 118H262C280 118 292 124 296 140", "none", stroke="#f0b323", sw=2.2),
          path("M8 88C8 106 18 112 36 112H262C284 112 298 120 300 132", "none", stroke="#7d9fc8", sw=1.6))
    k.add(boxes("#4a5878"), ln(84, 226, 31, "TENNESSEE", 25, "#c9d4e6", SANS, "700", ls=1), _bear_face(62, 78, 1.15))
    stk(k, "MB", 128, 42, 66, 20, "#f2f2f2")
    dies(k, "0000", 170, 36, 40, 70, 30, "#f2f2f2")
    k.over(ln(80, 222, 141, "MEMPHIS GRIZZLIES", 15, "#7d9fc8", SANS, "800", ls=2))


def _guitar():
    """A semi-hollow electric guitar in sunburst, body centred on (0, 0), neck along +x."""
    body = sm([(-58, 0), (-54, -24), (-38, -36), (-16, -33), (0, -26), (14, -30), (24, -37), (31, -31), (28, -18), (34, -8, 1),
               (34, 8, 1), (28, 18), (31, 31), (24, 37), (14, 30), (0, 26), (-16, 33), (-38, 36), (-54, 24)])
    out = path(body, "url(#GUITARBURST)") + path(body, "none", stroke="#f2e4c4", sw=1.4)
    for d in (-1, 1):
        out += path(f"M-24 {d * 14}C-30 {d * 18} -18 {d * 22} -24 {d * 26}", "none", stroke="#140a04", sw=2.2, cap="round")
    out += rect(-8, -11, 9, 22, "#141414", stroke="#c9c9c9", sw=.9) + rect(9, -11, 9, 22, "#141414", stroke="#c9c9c9", sw=.9)
    out += rect(-32, -9, 3, 18, "#c9c9c9") + rect(-44, -10, 5, 20, "#a9a9a9")
    out += "".join(circle(x, y, 2.8, "#d9b24a") for x, y in ((-40, 24), (-48, 17), (-30, 30), (-38, 33)))
    out += rect(34, -5, 196, 10, "#3a2410") + "".join(rect(40 + i * 11.5 - i * i * .12, -5, .9, 10, "#d9d0bf") for i in range(18))
    out += "".join(circle(46 + i * 23, 0, 1.4, "#efe6d2") for i in range(7))
    out += path("M229 -6L262 -10L266 0L262 10L229 6Z", "#141414")
    out += "".join(circle(238 + i * 8, d * 10, 2, "#d9d9d9") for i in range(3) for d in (-1, 1))
    out += "".join(line(-42, i * 1.8 - 2.7, 240, i * 1.2 - 1.8, "#e6e6e6", .35) for i in range(4))
    return out


@tn("Memphis Rock-N-Soul Museum")
def rock_n_soul(k):
    k.face = k.lin([(0, "#2d7fd2"), (.5, "#1e66bb"), (1, "#16508f")], x2=1, y2=1)
    k.defs.append(f'<radialGradient id="{k.id("burst")}" cx=".45" cy=".5" r=".6"><stop offset="0" stop-color="#ffd14a"/>'
                  f'<stop offset=".45" stop-color="#e2801a"/><stop offset=".8" stop-color="#7a2c0c"/><stop offset="1" stop-color="#2a0e04"/></radialGradient>')
    k.add("".join(path(f"M{x} 0L{x + 30} 0L{x - 60} 150L{x - 90} 150Z", "#ffffff", .05) for x in (120, 220, 300)),
          g(_guitar().replace("GUITARBURST", k.id("burst")), 64, 84, 1, rotate=-17))
    k.add(boxes("#173f78", "tl bl br"), year("13", "#141414", "#d9e6f2", "#141414"),
          ln(70, 236, 31, "TENNESSEE", 28, "#45c94a", SANS, "800", stroke="#0f3a7a", sw=.8),
          circle(272, 108, 16, "#d9e2ec", stroke="#1f3f7a", sw=1.4), circle(272, 108, 11, "#1f3f7a"),
          ln(262, 282, 106, "ROCK", 5.6, "#ffffff", SANS, "800"), ln(262, 282, 113, "N SOUL", 4.8, "#f2c230", SANS, "800"))
    stk(k, "LP", 98, 42, 68, 20, "#f4f4f4", "#1a1a1a", 1.4)
    dies(k, "0000", 140, 36, 40, 72, 30, "#eef0f4", "#1a1a1a", 1.6)
    k.over(ln(116, 220, 126, "The State of", 15, "#ffffff", SANS, "800", style="italic"),
           ln(104, 232, 143, "American Music", 16, "#ffffff", SANS, "800", style="italic"))


def _dolls(x, y, s, c):
    """Two paper-doll children holding hands, about 50x40 at s=1."""
    out = ""
    for d in (0, 26):
        cx = x + d * s
        out += circle(cx + 12 * s, y + 7 * s, 6.5 * s, c)
        out += path(f"M{cx + 4 * s:.1f} {y + 15 * s:.1f}H{cx + 20 * s:.1f}L{cx + 22 * s:.1f} {y + 29 * s:.1f}H{cx + 18 * s:.1f}V{y + 40 * s:.1f}"
                    f"H{cx + 13.5 * s:.1f}V{y + 30 * s:.1f}H{cx + 10.5 * s:.1f}V{y + 40 * s:.1f}H{cx + 6 * s:.1f}V{y + 29 * s:.1f}H{cx + 2 * s:.1f}Z", c)
    out += rect(x - 4 * s, y + 16 * s, 62 * s, 5 * s, c, rx=2.5 * s)
    return out


@tn("Monroe Carell Jr. Children's Hospital at Vanderbilt")
def monroe_carell(k):
    k.face = k.rad([(0, "#f8d64a"), (1, "#eab814")], r=.75)
    k.add(boxes("#b08a10", "tl bl br"), year("18", "#141414", "#f6e6a0", "#141414"),
          ln(70, 228, 35, "Tennessee", 31, "#e2312a", ROUND, "500"),
          rect(50, 42, 200, 68, "#ffffff", stroke="#c9a420", sw=1), _dolls(6, 52, 1.0, "#e2312a"))
    dies(k, "0000", 80, 38, 44, 62, 30)
    stk(k, "VH", 232, 46, 58, 18)
    k.over(_dolls(78, 124, .48, "#e2312a"), ln(126, 174, 122, "Monroe Carell Jr.", 7, "#141414", OLDSERIF, "400"))
    x = 110
    for ch, c in zip("Children's", ("#e2312a", "#2a6fd0", "#3aa84a", "#7a3ab8", "#e2312a", "#f07a1a", "#2a6fd0", "#3aa84a", "#7a3ab8", "#e2312a")):
        k.over(text(x, 137, ch, 15, c, "800", ROUND, "start"))
        x += {"i": 4.6, "l": 4.6, "'": 3.6, "r": 6, "h": 9, "C": 10.5, "n": 9}.get(ch, 8.6)
    k.over(ln(x + 4, x + 54, 137, "Hospital", 15, "#e2312a", ROUND, "800"), ln(120, 172, 146, "at Vanderbilt", 8, "#141414", SANS, "600"))


@tn("Nashville Humane Association")
def nashville_humane(k):
    k.face = "#ffffff"
    sky = "#a4d6e4"
    k.add(path("M0 150V82H10V64L16 56L18 38L20 56L23 54L25 38L27 56L32 64V82H44V92H52V74H64V96H76V84H86V100H98V88H110V102H124V92H136"
               "V100H150V88H164V96H176V82H188V92H200V76H214V90H226V70H238V84H250V64H262V96H276V86H300V150Z", sky),
          rect(0, 112, 300, 38, "#bfe2ec"))
    k.add(boxes("#8a8a8a"), ln(78, 222, 33, "TENNESSEE", 22, "#3a3a3a", GEO, "400", ls=3))
    cx, cy = 264, 68
    k.add(circle(cx, cy, 24, "#ffffff", stroke="#6a4a9a", sw=.8), circle(cx, cy, 15, "#f8d23a"),
          path(sm([(cx - 12, cy - 6), (cx - 6, cy - 12), (cx + 2, cy - 8), (cx + 2, cy + 6), (cx - 4, cy + 10), (cx - 12, cy + 6)]), "#2a7ad0"),
          path(sm([(cx - 13, cy - 8), (cx - 17, cy + 2), (cx - 12, cy + 2)]), "#1f5aa0"),
          circle(cx - 5, cy - 3, 2, "#ffffff"), circle(cx - 5, cy - 3, 1, "#141414"), ellipse(cx - 9, cy + 4, 2.4, 1.8, "#141414"),
          path(sm([(cx + 3, cy - 2), (cx + 5, cy - 9, 1), (cx + 8, cy - 4), (cx + 11, cy - 9, 1), (cx + 13, cy - 1), (cx + 12, cy + 7), (cx + 4, cy + 7)]), "#e2312a"),
          circle(cx + 9, cy + 1, 1.3, "#141414"), arc(cx, cy, 19.5, -120, 120, "Nashville Humane Association", 4.2, "#6a4a9a", SANS, "700"))
    dies(k, "0000", 108, 30, 46, 52, 24, "#262626")
    k.over(ln(86, 214, 124, "NASHVILLE HUMANE", 15, "#3c4c58", SANS, "800", ls=1), ln(92, 208, 137, "HELPING HOMELESS ANIMALS", 8.6, "#3c4c58", SANS, "700", ls=.6))


@tn("Nashville Predators")
def predators(k):
    navy, gold = "#041e42", "#ffb81c"
    k.face = "#f4f5f7"
    k.add(rect(0, 0, 300, 40, k.lin([(0, "#ffb81c"), (1, "#f39a10")])), rect(0, 40, 300, 1.4, navy),
          rect(0, 110, 300, 40, k.lin([(0, "#ffb81c"), (1, "#f39a10")])), rect(0, 109, 300, 1.4, navy),
          boxes("#a07010", "tl bl br"), year("14", navy, "#ffd060", navy), ln(78, 222, 31, "TENNESSEE", 26, navy, SANS, "800", style="italic"))
    # a snarling sabre-toothed cat's head in profile, facing right (generic, not the club's mark)
    def p(pts):
        return [(218 + x, 54 + y) + tuple(r) for x, y, *r in pts]
    skull = sm(p([(4, 26), (8, 12), (20, 4), (36, 4), (48, 10), (58, 14), (66, 20, 1), (64, 26), (56, 27, 1), (40, 26), (30, 30),
                  (22, 40), (10, 40)]))
    jaw = sm(p([(30, 31), (42, 30), (54, 33, 1), (50, 38), (40, 42), (28, 42)]))
    k.add(path(sm(p([(12, 10), (16, -4, 1), (28, 6)])), navy), path(sm(p([(15, 7), (17, 2, 1), (23, 6)])), gold),
          path(jaw, gold, stroke=navy, sw=2), path(sm(p([(40, 26), (56, 27), (54, 33, 1), (42, 30)])), "#7a1a1a"),
          path(skull, gold, stroke=navy, sw=2.2),
          path(sm(p([(4, 26), (14, 22), (22, 28), (22, 40), (10, 40)])), navy),
          path(sm(p([(28, 12), (42, 10), (48, 14, 1), (36, 16)])), navy), path(sm(p([(36, 15), (44, 13), (40, 18)])), "#ffffff"),
          circle(218 + 41, 54 + 15, 1.3, navy), path(sm(p([(62, 18), (66, 20, 1), (64, 24), (60, 22)])), navy),
          path("M244 68C250 66 256 66 262 68M240 74C248 72 256 73 262 75", "none", stroke=navy, sw=1.1, cap="round"),
          path(sm(p([(48, 26), (53, 27), (51, 42), (48, 52, 1), (46, 40)])), "#ffffff", stroke=navy, sw=1))
    dies(k, "0000", 38, 37, 44, 64, 30)
    stk(k, "HL", 196, 46, 60, 18)
    k.over(ln(104, 196, 123, "NASHVILLE", 9, navy, SANS, "800", style="italic", ls=3),
           ln(84, 216, 143, "PREDATORS", 21, "#ffffff", SANS, "900", style="italic", stroke=navy, sw=2.4))


@tn("Nashville SC")
def nashville_sc(k):
    navy, lime = "#151a3e", "#ece86a"
    k.face = navy
    k.add("".join(path(f"M{x} 0L{x + 22} 0L{x - 28} 40L{x - 50} 40Z", "#232a5a") + path(f"M{x} 106L{x + 22} 106L{x - 34} 150L{x - 56} 150Z", "#232a5a")
                  for x in range(0, 340, 44)),
          rect(0, 40, 300, 2, lime), rect(0, 104, 300, 2, lime), rect(0, 42, 300, 62, navy), boxes("#4a5080"),
          ln(94, 206, 31, "TENNESSEE", 21, lime, SANS, "800", ls=1))
    oc = [(38, 52), (58, 52), (68, 62), (68, 86), (58, 96), (38, 96), (28, 86), (28, 62)]
    k.add(poly(oc, lime), poly([(x * .86 + 48 * .14, y * .86 + 74 * .14) for x, y in oc], "none", stroke=navy, sw=1.1),
          path("M39 62V82M57 62V82M39 62L57 82", "none", stroke=navy, sw=3.4), ln(36, 60, 90, "NASHVILLE", 4.4, navy, SANS, "800"))
    dies(k, "0000", 118, 30, 50, 48, 23, "#f2f2ea")
    k.over(ln(80, 222, 141, "NASHVILLE SC", 27, lime, CONDENSED, "800"))


def _eagle(cx, cy, s, c):
    """A spread eagle seen from the front, about 40x30 at s=1."""
    def p(pts):
        return [(cx + x * s, cy + y * s) for x, y in pts]
    wing = [(-2, -4), (-10, -12), (-20, -14), (-20, -8), (-14, -2), (-18, 0), (-12, 4), (-14, 8), (-6, 6), (-2, 4)]
    return (poly(p(wing), c) + poly(p([(-x, y) for x, y in wing]), c) + poly(p([(-3, -4), (0, -10), (3, -4), (3, 8), (6, 14), (-6, 14), (-3, 8)]), c))


@tn("National Rifle Association")
def nra(k):
    k.face = k.lin([(0, "#eceef3"), (.5, "#f8f8fa"), (1, "#e8eaf0")])
    navy, red = "#1f2f6e", "#e0242a"
    k.add(boxes("#9aa3b4"), ln(68, 232, 32, "TENNESSEE", 30, navy, SANS, "800"))
    k.add(circle(160, 77, 27, "#ffffff", stroke="#1a1a1a", sw=1), circle(160, 77, 18, red),
          arc(160, 77, 22.6, -130, 130, "NATIONAL RIFLE ASSOCIATION OF AMERICA", 4.4, "#1a1a1a", SANS, "700"),
          _eagle(160, 75, .8, "#141414"))
    stk(k, "NR", 30, 42, 68, 20)
    dies(k, "00", 74, 36, 40, 72, 30)
    dies(k, "00", 212, 36, 40, 72, 30)
    k.over(ln(84, 216, 141, "The National Rifle Association", 15, red, CONDENSED, "700"))


def _buck(c="#7a5230", belly="#efe4cc", antler="#d9c8a4"):
    """A white-tailed buck standing three-quarter right, head up, about 50x80."""
    body = sm([(4, 46), (14, 40), (30, 40), (36, 30), (38, 18), (44, 14), (50, 18), (48, 22), (44, 28), (42, 42), (44, 56),
               (42, 66), (40, 80, 1), (37, 80, 1), (37, 66), (32, 60), (22, 60), (14, 62), (12, 80, 1), (9, 80, 1), (9, 64), (2, 56)])
    out = path(body, c) + path(sm([(14, 58), (28, 56), (36, 60), (24, 62)]), belly)
    out += path(sm([(41, 22), (46, 18), (50, 20), (46, 26)]), belly) + circle(44.6, 19, 1, "#141414")
    out += path("M40 14C34 8 32 2 34 -4M36 9C30 8 28 4 28 0M37 4C36 0 38 -2 40 -4M44 14C48 8 52 4 54 -2M48 9C52 10 56 8 58 4M51 5C52 2 50 -2 48 -3",
                "none", stroke=antler, sw=1.6, cap="round")
    return out + path("M2 48C-2 46 -2 42 2 42", "none", stroke="#ffffff", sw=2.4, cap="round")


def _turkey(c="#2e2218"):
    """A wild turkey gobbler in full strut, facing left, about 56x56."""
    out = ""
    for i in range(13):
        a = math.radians(200 + i * 11.6)
        x, y = 34 + 30 * math.cos(a), 30 + 30 * math.sin(a)
        out += path(sl(34, 30, x, y, 0, 3.6), "#5a3a1e") + circle(x, y, 2.6, "#d9b88a") + circle(34 + 26 * math.cos(a), 30 + 26 * math.sin(a), 2, "#141414")
    out += path(sm([(14, 34), (22, 24), (36, 24), (46, 32), (44, 48), (32, 56), (20, 52)]), c)
    out += path(sm([(18, 30), (26, 28), (30, 36), (22, 40)]), "#6a4a2a") + path("M30 34L40 46M28 40L36 52", "none", stroke="#8a6a3a", sw=1)
    out += path(sm([(16, 32), (12, 22), (8, 14), (4, 12), (2, 16), (6, 24), (10, 34)]), "#5a6a8a")
    out += circle(6, 14, 4, "#c9d6ee") + path(sm([(4, 16), (2, 24), (4, 28), (6, 22)]), "#d8202a") + poly([(2, 13), (-2, 15), (2, 16)], "#c8a060")
    out += path("M14 40L10 50", "none", stroke="#141414", sw=1.6) + path("M26 54V64M34 54L36 64", "none", stroke="#c88a8a", sw=1.6)
    return out


@tn("National Wild Turkey Federation")
def nwtf(k):
    k.face = "#f6f6f4"
    k.add(rect(0, 0, 300, 40, k.lin([(0, "#d8343a"), (1, "#b8242a")])), path("M0 108C60 102 120 104 180 106C230 108 270 106 300 104V150H0Z", "#4f7a2c"),
          path("M0 112C50 108 120 110 300 108V150H0Z", k.lin([(0, "#5f8a34"), (1, "#3e6420")])),
          slivers([(4 + i * 6, 112, 3 + i * 6 + (i % 3), 102 - (i % 4) * 2, .4, .8) for i in range(18)], "#6a9a3a"))
    k.add(g(_buck(), 2, 42, .92), g(_turkey(), 44, 64, .9),
          poly([(102, 52), (108, 50), (114, 46), (112, 52), (118, 54), (110, 56), (106, 60)], "#5a3a1e"),
          poly([(86, 40), (90, 38), (94, 35), (93, 40), (98, 41), (91, 43)], "#5a3a1e"))
    k.add(ln(50, 94, 63, "NWTF", 15, "#141414", SERIF, "900"),
          path("M52 50L56 46L62 47L66 44L68 48L74 46L78 50Z", "#141414"))
    k.add(boxes("#a0a0a0", "tl bl br"), year("16", "#ffffff", "none", "#ffffff"), ln(70, 230, 31, "TENNESSEE", 26, "#ffffff", OLDSERIF, "400"))
    stk(k, "NW", 120, 44, 66, 20)
    dies(k, "0000", 158, 37, 40, 70, 30)
    k.over(ln(94, 236, 137, "Conserve. Hunt. Share.", 16, "#ffffff", SANS, "800"))


def _teddy():
    """A teddy bear in a green shirt, head and shoulders, about 100x110."""
    fur, dk, ln_c = "#b5763a", "#8a5224", "#3a2410"
    out = path(sm([(4, 110), (12, 80), (30, 70), (70, 70), (88, 80), (96, 110)], close=False) + "Z", "#4aa84a", stroke="#1f5a1f", sw=1.4)
    out += path("M36 72L50 86L64 72", "none", stroke="#1f5a1f", sw=1.4) + path("M50 86V110", "none", stroke="#1f5a1f", sw=1)
    for x in (22, 78):
        out += circle(x, 12, 12, fur, stroke=ln_c, sw=1.4) + circle(x, 12, 6.4, "#d8a060")
    out += path(sm([(50, 2), (72, 8), (84, 28), (82, 50), (66, 66), (50, 70), (34, 66), (18, 50), (16, 28), (28, 8)]), fur, stroke=ln_c, sw=1.6)
    out += ellipse(50, 50, 17, 13, "#e8c08a", ) + ellipse(50, 42, 7, 5, "#3a2410") + circle(48, 40.6, 1.4, "#ffffff")
    out += path("M50 47V53M42 54C46 59 54 59 58 54", "none", stroke=ln_c, sw=1.6, cap="round")
    out += circle(37, 32, 3.6, "#2a1a0c") + circle(63, 32, 3.6, "#2a1a0c") + circle(38, 31, 1.2, "#ffffff") + circle(64, 31, 1.2, "#ffffff")
    out += path("M30 22C34 20 38 20 41 22M59 22C62 20 66 20 70 22", "none", stroke=dk, sw=1.4, cap="round")
    return out


@tn("Niswonger Children's Hospital")
def niswonger(k):
    k.face = k.lin([(0, "#f0f3ef"), (1, "#dfe9dc")])
    k.add(path("M0 76C40 64 80 60 120 70C160 80 200 66 240 56C270 50 290 54 300 58V150H0Z", "#d8e8d2"),
          path("M0 100C50 88 110 90 160 100C200 108 250 96 300 90V150H0Z", "#c6ddbf"), boxes("#9aa79a", "tl tr bl"),
          g(_teddy(), 200, 42, 1.0), ln(84, 210, 34, "Tennessee", 29, "#141414", ROUND, "500"))
    stk(k, "AD", 24, 44, 66, 19)
    dies(k, "0000", 62, 37, 40, 70, 30)
    k.over(path("M112 121L116 115L120 121L116 133Z", "#e2312a"), path("M106 121H126", "none", stroke="#2a6fd0", sw=1),
           ln(130, 190, 120, "NISWONGER", 6.6, "#2a6fd0", SANS, "700", ls=2))
    x = 124
    for ch, c in zip("Children's", ("#2a6fd0", "#3aa84a", "#e2312a", "#f0a01a", "#7a3ab8", "#2a6fd0", "#3aa84a", "#e2312a", "#7a3ab8", "#f0a01a")):
        k.over(text(x, 136, ch, 15, c, "700", ROUND, "start"))
        x += {"i": 4.4, "l": 4.4, "'": 3.4, "r": 5.6, "h": 8.6, "C": 10, "n": 8.6}.get(ch, 8.2)
    k.over(ln(136, 186, 146, "HOSPITAL", 6, "#2a6fd0", SANS, "700", ls=2))


def _dog(cx, cy, s, coat, ear, muzzle="#f4efe6", ears="drop", mark=None):
    """A senior dog's head facing out, about 30x30 at s=1."""
    def p(pts):
        return [(cx + x * s, cy + y * s) + tuple(r) for x, y, *r in pts]
    out = ""
    if ears == "drop":
        for d in (-1, 1):
            out += path(sm(p([(d * 8, -11), (d * 16, -8), (d * 18, 6), (d * 14, 12), (d * 10, 4)])), ear, stroke="#3a2a1a", sw=.7 * s)
    else:
        for d in (-1, 1):
            out += path(sm(p([(d * 6, -10), (d * 13, -20, 1), (d * 14, -6)])), ear, stroke="#3a2a1a", sw=.7 * s)
    out += path(sm(p([(0, -13), (9, -10), (12, -1), (10, 8), (0, 13), (-10, 8), (-12, -1), (-9, -10)])), coat, stroke="#3a2a1a", sw=.8 * s)
    if mark:
        out += path(sm(p([(0, -13), (3, -6), (2, 4), (-2, 4), (-3, -6)])), mark)
    out += path(sm(p([(0, 1), (7, 4), (6, 11), (0, 13), (-6, 11), (-7, 4)])), muzzle, stroke="#3a2a1a", sw=.6 * s)
    out += path(sm(p([(-3, 3), (3, 3), (0, 6)])), "#1a1a1a")
    out += circle(cx - 4.6 * s, cy - 3 * s, 1.6 * s, "#1a1a1a") + circle(cx + 4.6 * s, cy - 3 * s, 1.6 * s, "#1a1a1a")
    out += circle(cx - 4.2 * s, cy - 3.5 * s, .5 * s, "#ffffff") + circle(cx + 5 * s, cy - 3.5 * s, .5 * s, "#ffffff")
    return out + path(f"M{cx - 3 * s:.1f} {cy + 9 * s:.1f}C{cx - 1 * s:.1f} {cy + 10.4 * s:.1f} {cx + 1 * s:.1f} {cy + 10.4 * s:.1f} {cx + 3 * s:.1f} {cy + 9 * s:.1f}",
                      "none", stroke="#3a2a1a", sw=.8 * s)


@tn("Old Friends Senior Dog Sanctuary")
def old_friends(k):
    k.face = "#ffffff"
    k.add(boxes("#8a8a8a"), ln(56, 204, 33, "TENNESSEE", 30, "#141414", SANS, "900", stroke="#efe6b8", sw=2))
    for cx, cy, s, coat, ear, kw in ((242, 30, .78, "#c88a4a", "#8a5224", {}), (274, 34, .82, "#f2efe8", "#b06a3a", {"mark": "#c88a4a"}),
                                    (226, 56, .86, "#e8c070", "#c89040", {}), (256, 60, .9, "#6a6a6a", "#3a3a3a", {"muzzle": "#cfcfcf", "ears": "up"}),
                                    (286, 62, .8, "#ffffff", "#d8a060", {}), (232, 86, .92, "#3a2a1a", "#2a1a0e", {"muzzle": "#a8a29a"}),
                                    (266, 90, .96, "#d8b080", "#a8784a", {"mark": "#ffffff"}), (290, 98, .76, "#b5763a", "#1a1a1a", {}),
                                    (222, 108, .7, "#f2efe8", "#8a8a8a", {"ears": "up"})):
        k.add(_dog(cx, cy, s * 1.1, coat, ear, **kw))
    dies(k, "0000", 92, 30, 46, 52, 24)
    k.over(rect(97, 109, 11, 11, "#2a9a4a", rx=2), circle(100, 113, 1.2, "#ffffff"), circle(105, 113, 1.2, "#ffffff"),
           ln(112, 206, 121, "OLD FRIENDS", 18, "#141414", SANS, "900"), ln(96, 206, 134, "SENIOR DOG SANCTUARY", 11.6, "#141414", SANS, "800"),
           ln(110, 192, 144, "Where Love Never Grows Old", 7.4, "#141414", SANS, "500", style="italic"))


@tn("Omega Psi Phi")
def omega_psi_phi(k):
    k.face = k.lin([(0, "#eceef2"), (.5, "#f9f9fb"), (1, "#e8eaee")])
    purple, gold, green = "#4a2a7a", "#d9b24a", "#2a7a3a"
    k.add(boxes("#a0a4ae"), ln(72, 228, 32, "TENNESSEE", 27, purple, OLDSERIF, "400"))
    for i, ch in enumerate("ΩΨΦ"):
        k.add(text(24, 62 + i * 22, ch, 19, purple, "700", OLDSERIF))
    cx, cy = 70, 82
    k.add(circle(cx, cy, 25, "none", stroke=green, sw=5))
    for i in range(22):
        a = math.radians(i * 360 / 22)
        k.add(ellipse(cx + 26 * math.cos(a), cy + 26 * math.sin(a), 3.8, 1.7, "#3a9a4a", rotate=i * 360 / 22 + 60))
    k.add(circle(cx, cy, 19, purple), path(f"M{cx - 9} {cy - 11}H{cx + 9}V{cy}C{cx + 9} {cy + 8} {cx} {cy + 13} {cx} {cy + 13}C{cx} {cy + 13} {cx - 9} {cy + 8} {cx - 9} {cy}Z",
                                           gold), text(cx, cy + 3, "ΩΨΦ", 7, purple, "800", OLDSERIF))
    dies(k, "0000", 128, 38, 40, 70, 31)
    k.over(ln(96, 210, 128, '"Friendship Is Essential to the Soul"', 8.6, purple, OLDSERIF, "400", style="italic"),
           ln(78, 222, 143, "OMEGA PSI PHI FRATERNITY", 14, purple, OLDSERIF, "700"))


def _college(k, top, band, head_fill, tag, tag_fill, mark, stack, serial_fill="#141414", face="#ffffff",
             head_family=OLDSERIF, tag_family=SANS, italic=None, sub=None):
    """The shared Tennessee college layout: coloured header band, school mark
    at left (school-coloured lettering, never the logo), coloured tag band."""
    k.face = face
    if top:
        k.add(rect(0, 0, 300, 38, top))
    if band:
        k.add(rect(0, 116, 300, 34, band))
    k.add(mark, decals("#9aa3ad", bl=True))
    k.head("TENNESSEE", 31, 26, head_fill, head_family, "700", 1, italic)
    k.serial(196, 104, 60, serial_fill, chars="0000", stack=stack)
    k.tag(tag, 140 if not sub else 134, 17, tag_fill, tag_family, "800", 0.8, italic)
    if sub:
        k.tag(sub, 146, 8, tag_fill, tag_family, "600", 0.6)


def letter(x, y, body, size, fill, stroke=None, family=SLAB, sx=None):
    return text(x, y, body, size, fill, "900", family, stroke=stroke, sw=2 if stroke else None, sx=sx)
