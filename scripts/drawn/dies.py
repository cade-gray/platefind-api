"""Plate-number dies shared across states: tall, narrow, even-stroke letters and
digits drawn as paths, so a serial keeps the look of a real embossed plate
whatever fonts the viewer has.

    k.over(dies.run("ABC123", x=76, y=43, w=28, h=66, s=7.2, pitch=37.2))

x, y are the first die's outer top left; w, h its outer size; s the stroke;
pitch the distance from one die to the next. `inner` adds the light centre
line of a hollow, embossed die (Louisiana, Mississippi). fit() spreads a run
between two edges."""

from kit import _hash, path

# three-consonant runs that read as a slur, an insult or a crude abbreviation
_BAD = {"KKK", "FGT", "FCK", "CNT", "NGR", "NGG", "NGA", "SHT", "KYS", "WTF", "DCK", "PMS", "STD", "BJS", "FKK", "PNS",
        "VGN", "CLT", "TTS", "SLT", "GSP", "FKN", "FKR", "SXY", "SXX", "XXX", "BTC", "CKS", "NZS", "HTL", "DMN", "BCH",
        "DTF", "GTF", "STF", "LSD", "KGB", "FCC", "SSS", "SNM", "JZZ", "TRD", "PSS", "PRC", "KNT", "DKS", "DYK", "PDF"}


def letters(slug, n=3):
    """n sample letters for a plate: consonants only, so they never spell a word."""
    abc = "BCDFGHJKLMNPRSTVWXYZ"
    h = _hash(slug + "/letters")
    while True:
        out = "".join(abc[(h >> (i * 7)) % len(abc)] for i in range(n))
        if out not in _BAD:
            return out
        h = _hash(str(h))


def _n(v):
    return f"{v:.2f}".rstrip("0").rstrip(".")


def _d(*parts):
    return " ".join(p if isinstance(p, str) else _n(p) for p in parts)


def _pts(points):
    return "M" + " L".join(f"{_n(a)} {_n(b)}" for a, b in points) + " Z"


def glyph(ch, x, y, w, h, s):
    """(centre-line path data, filled path data) for one die."""
    e = s / 2
    L, R, T, B = x + e, x + w - e, y + e, y + h - e
    cw, chh = R - L, B - T
    r = min(cw * .36, chh * .3)          # corner radius of the centre line
    k = r * .45                          # control-point inset for a near-circular corner
    m = x + w / 2
    end = h * .245                       # how far a terminal comes round: C, G, S, 2, 3
    x1, y1 = x + w, y + h

    def tl(px, py): return _d("L", px, py + r, "C", px, py + k, px + k, py, px + r, py)
    def tr(px, py): return _d("L", px - r, py, "C", px - k, py, px, py + k, px, py + r)
    def br(px, py): return _d("L", px, py - r, "C", px, py - k, px - k, py, px - r, py)
    def bl(px, py): return _d("L", px + r, py, "C", px + k, py, px, py - k, px, py - r)

    st, fl = "", ""
    if ch in "0OQ":
        st = _d("M", L, B - r, tl(L, T), tr(R, T), br(R, B), bl(L, B), "Z")
        if ch == "Q":
            fl = _pts(((m, y1 - h * .26), (m + s, y1 - h * .26), (x1 + 1, y1), (x1 + 1 - s, y1)))
    elif ch == "C":
        st = _d("M", R, y + end, "L", R, T + r, "C", R, T + k, R - k, T, R - r, T, "L", L + r, T, "C", L + k, T, L, T + k, L, T + r,
                "L", L, B - r, "C", L, B - k, L + k, B, L + r, B, "L", R - r, B, "C", R - k, B, R, B - k, R, B - r, "L", R, y1 - end)
    elif ch == "G":
        st = _d("M", R, y + end, "L", R, T + r, "C", R, T + k, R - k, T, R - r, T, "L", L + r, T, "C", L + k, T, L, T + k, L, T + r,
                "L", L, B - r, "C", L, B - k, L + k, B, L + r, B, "L", R - r, B, "C", R - k, B, R, B - k, R, B - r,
                "L", R, y + h * .57, "L", m, y + h * .57)
    elif ch == "D":
        st = _d("M", L, T, "L", R - r, T, "C", R - k, T, R, T + k, R, T + r, br(R, B), "L", L, B, "Z")
    elif ch in "BP":
        mid = y + h * (.485 if ch == "B" else .53)
        q = r * .85
        st = _d("M", L, mid, "L", L, T, "L", R - 1 - r, T, "C", R - 1 - k, T, R - 1, T + k, R - 1, T + r, "L", R - 1, mid - q,
                "C", R - 1, mid - q * .4, R - 1 - q * .5, mid, R - 1 - q, mid, "L", L, mid)
        if ch == "B":
            st += _d(" L", L, B, "L", R - r, B, "C", R - k, B, R, B - k, R, B - r, "L", R, mid + q, "C", R, mid + q * .4, R - q * .5, mid,
                     R - q, mid, "L", L, mid)
        else:
            st += _d(" L", L, y1)
    elif ch == "R":
        mid = y + h * .52
        q = r * .85
        st = _d("M", L, y1, "L", L, T, "L", R - r, T, "C", R - k, T, R, T + k, R, T + r, "L", R, mid - q, "C", R, mid - q * .4,
                R - q * .5, mid, R - q, mid, "L", L, mid)
        fl = _pts(((x + w * .4, mid), (x + w * .4 + s * 1.1, mid), (x1 + .6, y1), (x1 + .6 - s * 1.15, y1)))
    elif ch == "E":
        st = _d("M", x1, T, "L", L, T, "L", L, B, "L", x1, B, "M", L, y + h * .48, "L", x1 - w * .14, y + h * .48)
    elif ch == "F":
        st = _d("M", x1, T, "L", L, T, "L", L, y1, "M", L, y + h * .48, "L", x1 - w * .14, y + h * .48)
    elif ch == "H":
        st = _d("M", L, y, "L", L, y1, "M", R, y, "L", R, y1, "M", L, y + h * .48, "L", R, y + h * .48)
    elif ch == "I":
        st = _d("M", m, y, "L", m, y1, "M", m - w * .3, T, "L", m + w * .3, T, "M", m - w * .3, B, "L", m + w * .3, B)
    elif ch == "J":
        st = _d("M", R, y, "L", R, B - r, "C", R, B - k, R - k, B, R - r, B, "L", L + r, B, "C", L + k, B, L, B - k, L, B - r,
                "L", L, y1 - end * 1.1)
    elif ch == "L":
        st = _d("M", L, y, "L", L, B, "L", x1, B)
    elif ch == "T":
        st = _d("M", x, T, "L", x1, T, "M", m, y, "L", m, y1)
    elif ch == "U":
        st = _d("M", L, y, "L", L, B - r, "C", L, B - k, L + k, B, L + r, B, "L", R - r, B, "C", R - k, B, R, B - k, R, B - r, "L", R, y)
    elif ch == "S":
        st = _d("M", R, y + end, "L", R, T + r, "C", R, T + k, R - k, T, R - r, T, "L", L + r, T, "C", L + k, T, L, T + k, L, T + r,
                "C", L, y + h * .42, R, y + h * .54, R, y + h * .74, "L", R, B - r, "C", R, B - k, R - k, B, R - r, B,
                "L", L + r, B, "C", L + k, B, L, B - k, L, B - r, "L", L, y1 - end)
    elif ch == "-":
        st = _d("M", x + w * .15, y + h / 2, "L", x1 - w * .15, y + h / 2)
    elif ch == "1":
        st = _d("M", m, y, "L", m, B, "M", x + w * .02, B, "L", x1 - w * .02, B)
        fl = _pts(((m - e + .2, y), (m - e - w * .2, y + s * .75), (m - e - w * .2, y + s * 1.5), (m - e + .2, y + s * 1.5)))
    elif ch == "2":
        st = _d("M", L, y + end, "L", L, T + r, "C", L, T + k, L + k, T, L + r, T, "L", R - r, T, "C", R - k, T, R, T + k, R, T + r,
                "L", R, y + h * .3, "C", R, y + h * .54, L, y + h * .6, L, y + h * .84, "L", L, B, "L", x1, B)
    elif ch == "3":
        mid, q = y + h * .48, r * .8
        st = _d("M", L, y + end, "L", L, T + r, "C", L, T + k, L + k, T, L + r, T, "L", R - 1 - r, T, "C", R - 1 - k, T, R - 1, T + k,
                R - 1, T + r, "L", R - 1, mid - q, "C", R - 1, mid - q * .4, R - 1 - q * .5, mid, R - 1 - q, mid, "L", x + w * .34, mid,
                "M", R - q, mid, "C", R - q * .5, mid, R, mid + q * .4, R, mid + q, "L", R, B - r, "C", R, B - k, R - k, B, R - r, B,
                "L", L + r, B, "C", L + k, B, L, B - k, L, B - r, "L", L, y1 - end)
    elif ch == "4":
        a, by = x1 - w * .2 - e, y + h * .7
        st = _d("M", a, y, "L", a, y1, "M", x + s * .5, by, "L", x1, by)
        fl = _pts(((a - e * .9, y), (a + e * .4, y), (x + s * 1.02, by), (x + s * 1.02, by + e), (x, by + e), (x, by - e * .6)))
    elif ch == "5":
        top = y + h * .4
        st = _d("M", x1 - w * .06, T, "L", L, T, "L", L, top, "L", R - r, top, "C", R - k, top, R, top + k, R, top + r, "L", R, B - r,
                "C", R, B - k, R - k, B, R - r, B, "L", L + r, B, "C", L + k, B, L, B - k, L, B - r, "L", L, y1 - end)
    elif ch in "69":
        top = y + h * .42
        pts = _d("M", L, top + r, "C", L, top + k, L + k, top, L + r, top, "L", R - r, top, "C", R - k, top, R, top + k, R, top + r,
                 "L", R, B - r, "C", R, B - k, R - k, B, R - r, B, "L", L + r, B, "C", L + k, B, L, B - k, L, B - r, "L", L, T + r,
                 "C", L, T + k, L + k, T, L + r, T, "L", R - r, T, "C", R - k, T, R, T + k, R, T + r, "L", R, y + end)
        if ch == "9":                    # a six turned half round
            out, xy = [], 0
            for t in pts.split():
                if t.isalpha():
                    out.append(t)
                else:
                    out.append(_n((2 * x + w if xy % 2 == 0 else 2 * y + h) - float(t)))
                    xy += 1
            pts = " ".join(out)
        st = pts
    elif ch == "7":
        st = _d("M", x, T, "L", R, T, "L", R, y + h * .16, "C", R, y + h * .42, x + w * .4, y + h * .56, x + w * .4, y1)
    elif ch == "8":
        mid, q = y + h * .47, r * .85
        st = _d("M", L + 1 + q, mid, "C", L + 1 + q * .5, mid, L + 1, mid - q * .4, L + 1, mid - q, "L", L + 1, T + r, "C", L + 1, T + k,
                L + 1 + k, T, L + 1 + r, T, "L", R - 1 - r, T, "C", R - 1 - k, T, R - 1, T + k, R - 1, T + r, "L", R - 1, mid - q,
                "C", R - 1, mid - q * .4, R - 1 - q * .5, mid, R - 1 - q, mid, "Z",
                "M", L + q, mid, "L", R - q, mid, "C", R - q * .5, mid, R, mid + q * .4, R, mid + q, "L", R, B - r, "C", R, B - k,
                R - k, B, R - r, B, "L", L + r, B, "C", L + k, B, L, B - k, L, B - r, "L", L, mid + q, "C", L, mid + q * .4, L + q * .5, mid,
                L + q, mid, "Z")
    else:
        d = s * 1.1
        if ch == "A":
            t = s * 1.42
            by = y + h * .77
            i = (w - t) / 2 * (y1 - by) / h + s * .5
            st = _d("M", x + i, by, "L", x1 - i, by)
            fl = (_pts(((x, y1), (m - t / 2, y), (m + t / 2, y), (x1, y1), (x1 - d, y1), (m, y + s * 1.55), (x + d, y1))))
        elif ch == "V":
            t = s * 1.36
            fl = _pts(((x, y), (m - t / 2, y1), (m + t / 2, y1), (x1, y), (x1 - d, y), (m, y1 - s * 1.55), (x + d, y)))
        elif ch == "W":
            q, t = w * .25, s * .86
            fl = _pts(((x, y), (x + q - t * .62, y1), (x + q + t * .62, y1), (m, y + h * .46), (x1 - q - t * .62, y1),
                       (x1 - q + t * .62, y1), (x1, y), (x1 - t, y), (x1 - q, y1 - h * .28), (m + t * .42, y + h * .12),
                       (m - t * .42, y + h * .12), (x + q, y1 - h * .28), (x + t, y)))
        elif ch == "N":
            fl = _pts(((x, y1), (x, y), (x + s * 1.1, y), (x1 - s, y + h * .64), (x1 - s, y), (x1, y), (x1, y1), (x1 - s * 1.1, y1),
                       (x + s, y + h * .36), (x + s, y1)))
        elif ch == "M":
            c = s * .92
            fl = _pts(((x, y1), (x, y), (x + c * 1.1, y), (m, y + h * .46), (x1 - c * 1.1, y), (x1, y), (x1, y1), (x1 - c, y1),
                       (x1 - c, y + h * .3), (m + c * .42, y + h * .74), (m - c * .42, y + h * .74), (x + c, y + h * .3), (x + c, y1)))
        elif ch == "K":
            fl = _pts(((x, y), (x + s, y), (x + s, y + h * .43), (x1 - d * 1.1, y), (x1, y), (x + w * .55, y + h * .42), (x1 + .4, y1),
                       (x1 - d * 1.1, y1), (x + w * .36, y + h * .56), (x + s, y + h * .69), (x + s, y1), (x, y1)))
        elif ch == "X":
            fl = _pts(((x, y), (x + d, y), (m, y + h * .36), (x1 - d, y), (x1, y), (m + s * .62, y + h * .49), (x1, y1), (x1 - d, y1),
                       (m, y + h * .63), (x + d, y1), (x, y1), (m - s * .62, y + h * .49)))
        elif ch == "Y":
            fl = _pts(((x, y), (x + d, y), (m, y + h * .4), (x1 - d, y), (x1, y), (m + e, y + h * .57), (m + e, y1), (m - e, y1),
                       (m - e, y + h * .57)))
        elif ch == "Z":
            fl = _pts(((x, y), (x1, y), (x1, y + s * 1.15), (x + d * 1.05, y1 - s), (x1, y1 - s), (x1, y1), (x, y1), (x, y1 - s * 1.15),
                       (x1 - d * 1.05, y + s), (x, y + s)))
        elif ch != " ":
            raise KeyError(f"no plate die for {ch!r}")
    return st, fl


def run(chars, x, y, w, h, s, pitch, fill="#1b1a1c", inner=None, inner_w=None, edge=None, edge_w=1.2):
    """A run of dies as one or two paths."""
    st, fl = [], []
    for i, ch in enumerate(chars):
        a, b = glyph(ch, x + i * pitch, y, w, h, s)
        if a:
            st.append(a)
        if b:
            fl.append(b)
    out = ""
    if edge:
        out += path(" ".join(st), "none", stroke=edge, sw=s + 2 * edge_w, join="round") if st else ""
        out += path(" ".join(fl), edge, stroke=edge, sw=2 * edge_w, join="round") if fl else ""
    out += path(" ".join(st), "none", stroke=fill, sw=s) if st else ""
    out += path(" ".join(fl), fill) if fl else ""
    if inner and st:
        out += path(" ".join(st), "none", stroke=inner, sw=inner_w or s * .3)
    return out


def fit(chars, x0, x1, y, h, s, fill="#1b1a1c", ratio=.78, **kw):
    """A run spread between outer edges x0 and x1; each die is `ratio` of its pitch."""
    n = len(chars)
    pitch = (x1 - x0) / (n - 1 + ratio)
    return run(chars, round(x0, 2), y, round(pitch * ratio, 2), h, s, round(pitch, 2), fill, **kw)
