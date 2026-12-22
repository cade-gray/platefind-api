"""Arkansas Game and Fish Commission wildlife plates and the second Ducks
Unlimited plate, drawn against the Department of Finance and Administration's
plate pages and the Commission's own plate images (see scripts/drawn/README.md).

These are full-scene plates, so the art is drawn on a 900x450 board (three
times the plate's 300x150) and scaled down once by `scene`. Outlines are lists
of points joined by smooth curves (`sp`); fur, feathers, leaves and grass are
short marks laid along a direction field inside an outline."""

import math
import random

from kit import circle, drawn, ellipse, g, line, path, rect, text

AR = "Arkansas"


def ar(design):
    return drawn(AR, design)


# ---------------------------------------------------------------- drawing tools

def n(v):
    """A coordinate on the 900-wide board, short enough to keep the files small."""
    s = f"{v:.1f}"
    return s[:-2] if s.endswith(".0") else s


def pts(s):
    """'x,y x,y! ...' -> [(x, y, corner)]; a trailing ! makes a sharp corner."""
    out = []
    for tok in s.split():
        hard = tok.endswith("!")
        a, b = tok.rstrip("!").split(",")
        out.append((float(a), float(b), hard))
    return out


def _segments(p, closed):
    m = len(p)
    tang = []
    for i in range(m):
        a, b, c = p[i - 1], p[i], p[(i + 1) % m]
        if b[2] or (not closed and i in (0, m - 1)):
            tang.append(None)
            continue
        d1, d2 = math.dist(a[:2], b[:2]) or 1, math.dist(b[:2], c[:2]) or 1
        # weight the nearer neighbour more, so close points turn tightly without loops
        tx = (b[0] - a[0]) / d1 * d2 + (c[0] - b[0]) / d2 * d1
        ty = (b[1] - a[1]) / d1 * d2 + (c[1] - b[1]) / d2 * d1
        ln = math.hypot(tx, ty) or 1
        tang.append((tx / ln, ty / ln))
    segs = []
    for i in range(m if closed else m - 1):
        a, b = p[i], p[(i + 1) % m]
        d = math.dist(a[:2], b[:2]) * .36
        ta, tb = tang[i], tang[(i + 1) % m]
        c1 = (a[0] + ta[0] * d, a[1] + ta[1] * d) if ta else None
        c2 = (b[0] - tb[0] * d, b[1] - tb[1] * d) if tb else None
        if c1 is None and c2 is None:
            c1, c2 = a[:2], b[:2]
        elif c1 is None:
            c1 = ((a[0] * 2 + c2[0]) / 3, (a[1] * 2 + c2[1]) / 3)
        elif c2 is None:
            c2 = ((b[0] * 2 + c1[0]) / 3, (b[1] * 2 + c1[1]) / 3)
        segs.append((a[:2], c1, c2, b[:2]))
    return segs


def curve(p, closed=True):
    segs = _segments(p, closed)
    d = f"M{n(segs[0][0][0])} {n(segs[0][0][1])}"
    for a, c1, c2, b in segs:
        if c1 == a and c2 == b:
            d += f"L{n(b[0])} {n(b[1])}"
        else:
            d += f"C{n(c1[0])} {n(c1[1])} {n(c2[0])} {n(c2[1])} {n(b[0])} {n(b[1])}"
    return d + ("Z" if closed else "")


def sp(s, closed=True):
    """Smooth path data through the listed points."""
    return curve(pts(s), closed)


def flat(s, closed=True, steps=6):
    """The same outline as a polygon, for inside tests."""
    out = []
    for a, c1, c2, b in _segments(pts(s), closed):
        for i in range(steps):
            t = i / steps
            u = 1 - t
            out.append(tuple(u ** 3 * a[j] + 3 * u * u * t * c1[j] + 3 * u * t * t * c2[j] + t ** 3 * b[j]
                             for j in (0, 1)))
    return out


def inside(poly, x, y):
    hit = False
    j = len(poly) - 1
    for i in range(len(poly)):
        (xi, yi), (xj, yj) = poly[i], poly[j]
        if (yi > y) != (yj > y) and x < (xj - xi) * (y - yi) / (yj - yi) + xi:
            hit = not hit
        j = i
    return hit


def sh(s, fill, **kw):
    """A filled smooth shape."""
    return path(sp(s), fill, **kw)


def st(s, stroke, sw=2, **kw):
    """An open smooth stroke."""
    return path(sp(s, False), "none", stroke=stroke, sw=sw, cap="round", join="round", **kw)


def taper(s, widths, fill, **kw):
    """A limb: a smooth centre line whose width runs through `widths`."""
    p = pts(s)
    m = len(p)
    left, right = [], []
    for i, (x, y, hard) in enumerate(p):
        a, b = p[max(i - 1, 0)], p[min(i + 1, m - 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        ln = math.hypot(dx, dy) or 1
        t = i / (m - 1) * (len(widths) - 1)
        lo = min(int(t), len(widths) - 2)
        w = (widths[lo] + (widths[lo + 1] - widths[lo]) * (t - lo)) / 2
        left.append((x - dy / ln * w, y + dx / ln * w, hard or i in (0, m - 1)))
        right.append((x + dy / ln * w, y - dx / ln * w, hard or i in (0, m - 1)))
    return path(curve(left + right[::-1]), fill, **kw)


def field(*samples):
    """Direction field from (x, y, degrees) samples: nearest ones count most."""
    vec = [(x, y, math.cos(math.radians(a)), math.sin(math.radians(a))) for x, y, a in samples]

    def at(x, y):
        sx = sy = 0
        for px, py, cx, cy in vec:
            w = 1 / ((px - x) ** 2 + (py - y) ** 2 + 30) ** 1.5
            sx += cx * w
            sy += cy * w
        return math.atan2(sy, sx)
    return at


def scatter(outline, count, seed, gap=0):
    """Even-looking random points inside an outline (a string or a polygon)."""
    poly = flat(outline) if isinstance(outline, str) else outline
    x0, x1 = min(p[0] for p in poly), max(p[0] for p in poly)
    y0, y1 = min(p[1] for p in poly), max(p[1] for p in poly)
    rnd = random.Random(seed)
    out = []
    for _ in range(count * 40):
        if len(out) >= count:
            break
        x, y = rnd.uniform(x0, x1), rnd.uniform(y0, y1)
        if inside(poly, x, y) and (not gap or all((x - a) ** 2 + (y - b) ** 2 > gap * gap for a, b in out)):
            out.append((x, y))
    return out


def box(x0, y0, x1, y1):
    """A plain rectangle for the scattering helpers."""
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def hair(outline, count, fld, length, stroke, sw=1.4, seed=1, gap=0, bend=.12, opacity=None, jitter=12):
    """Short curved strokes along a direction field."""
    rnd = random.Random(seed * 7 + 1)
    d = ""
    for x, y in scatter(outline, count, seed, gap):
        a = fld(x, y) + math.radians(rnd.uniform(-jitter, jitter))
        ln = length * rnd.uniform(.6, 1.25)
        dx, dy = math.cos(a) * ln, math.sin(a) * ln
        b = bend * rnd.choice((-1, 1))
        d += f"M{x:.0f} {y:.0f}q{dx / 2 - dy * b:.0f} {dy / 2 + dx * b:.0f} {dx:.0f} {dy:.0f}"
    return path(d, "none", stroke=stroke, sw=sw, cap="round", opacity=opacity)


def flecks(outline, count, fld, length, width, fill, seed=1, gap=0, opacity=None, jitter=10, blunt=.5):
    """Pointed leaf-shaped marks along a direction field: feathers, leaves, scales."""
    rnd = random.Random(seed * 13 + 5)
    d = ""
    for x, y in scatter(outline, count, seed, gap):
        a = fld(x, y) + math.radians(rnd.uniform(-jitter, jitter))
        d += fleck(x, y, a, length * rnd.uniform(.75, 1.2), width * rnd.uniform(.8, 1.2), blunt)
    return path(d, fill, opacity=opacity)


def fleck(x, y, a, ln, w, blunt=.5):
    ca, sa = math.cos(a), math.sin(a)
    dx, dy = ca * ln, sa * ln
    mx, my = dx * blunt, dy * blunt
    ox, oy = -sa * w, ca * w
    if ln > 9:
        return (f"M{x:.0f} {y:.0f}q{mx + ox:.0f} {my + oy:.0f} {dx:.0f} {dy:.0f}"
                f"q{mx - dx - ox:.0f} {my - dy - oy:.0f} {round(-dx)} {round(-dy)}z")
    return (f"M{x:.0f} {y:.0f}q{n(mx + ox)} {n(my + oy)} {n(dx)} {n(dy)}"
            f"q{n(mx - dx - ox)} {n(my - dy - oy)} {n(-dx)} {n(-dy)}z")


def spots(outline, count, r, fill, seed=1, gap=0, opacity=None, squash=.8):
    """Irregular round spots."""
    rnd = random.Random(seed * 3 + 2)
    d = ""
    for x, y in scatter(outline, count, seed, gap):
        a = r * rnd.uniform(.6, 1.3)
        b = a * rnd.uniform(squash, 1.1)
        d += f"M{n(x - a)} {n(y)}a{n(a)} {n(b)} 0 1 0 {n(2 * a)} 0a{n(a)} {n(b)} 0 1 0 {n(-2 * a)} 0"
    return path(d, fill, opacity=opacity)


def blades(x0, x1, y, h, count, fill, seed=1, w=5, lean=.25, rise=0, opacity=None):
    """Grass: tapered blades standing on y (which climbs by `rise` across the run)."""
    rnd = random.Random(seed)
    d = ""
    for _ in range(count):
        x = rnd.uniform(x0, x1)
        yy = y - rise * (x - x0) / ((x1 - x0) or 1)
        hh = h * rnd.uniform(.5, 1.15)
        b = hh * rnd.uniform(-lean, lean)
        ww = w * rnd.uniform(.6, 1.1)
        d += f"M{x:.0f} {yy:.0f}q{n(b * .1)} {n(-hh * .6)} {n(b)} {n(-hh)}q{n(-b * .6 + ww)} {n(hh * .5)} {n(ww - b)} {n(hh)}z"
    return path(d, fill, opacity=opacity)


def between(p, count):
    """`count` points spread evenly along an open smooth line."""
    line_ = flat(p, False, 12) + [pts(p)[-1][:2]]
    seg = [math.dist(a, b) for a, b in zip(line_, line_[1:])]
    total = sum(seg)
    out = []
    for i in range(count):
        want = total * i / (count - 1)
        j = 0
        while j < len(seg) - 1 and want > seg[j]:
            want -= seg[j]
            j += 1
        t = min(want / (seg[j] or 1), 1)
        out.append((line_[j][0] + (line_[j + 1][0] - line_[j][0]) * t, line_[j][1] + (line_[j + 1][1] - line_[j][1]) * t))
    return out


def rays(base, tips, count, stroke, sw=2, bow=0, **kw):
    """Fin rays or wing quills running from one line of points to another."""
    d = ""
    for (x0, y0), (x1, y1) in zip(between(base, count), between(tips, count)):
        mx, my = (x0 + x1) / 2 - (y1 - y0) * bow, (y0 + y1) / 2 + (x1 - x0) * bow
        d += f"M{x0:.0f} {y0:.0f}Q{mx:.0f} {my:.0f} {x1:.0f} {y1:.0f}"
    return path(d, "none", stroke=stroke, sw=sw, cap="round", **kw)


def squiggles(outline, count, fld, length, stroke, sw=3, seed=1, gap=0, opacity=None, jitter=25):
    """Short wavy marks, for vermiculated and mottled skins."""
    rnd = random.Random(seed * 11 + 3)
    d = ""
    for x, y in scatter(outline, count, seed, gap):
        a = fld(x, y) + math.radians(rnd.uniform(-jitter, jitter))
        ln = length * rnd.uniform(.6, 1.2) / 2
        dx, dy = math.cos(a) * ln, math.sin(a) * ln
        b = rnd.choice((-.55, .55))
        d += f"M{x:.0f} {y:.0f}q{dx / 2 - dy * b:.0f} {dy / 2 + dx * b:.0f} {dx:.0f} {dy:.0f}t{dx:.0f} {dy:.0f}"
    return path(d, "none", stroke=stroke, sw=sw, cap="round", opacity=opacity)


def pebbles(x0, y0, x1, y1, count, size, colours, seed=1):
    """River stones: rounded lumps, each lit from above, back row first."""
    rnd = random.Random(seed)
    spots_ = sorted((rnd.uniform(y0, y1), rnd.uniform(x0, x1)) for _ in range(count))
    out = ""
    for i, (y, x) in enumerate(spots_):
        w = size * rnd.uniform(.6, 1.4) * (.7 + .5 * (y - y0) / ((y1 - y0) or 1))
        h = w * rnd.uniform(.5, .75)
        tilt = rnd.uniform(-.2, .2)
        ring = " ".join(f"{x + w * math.cos(a) * r:.0f},{y + h * math.sin(a) * r + w * math.cos(a) * tilt:.0f}"
                        for a, r in ((math.radians(j * 60 + rnd.uniform(-14, 14)), rnd.uniform(.85, 1.08)) for j in range(6)))
        c = colours[i % len(colours)]
        out += sh(ring, c, stroke="#2b2622", sw=1.4) + ellipse(round(x - w * .2), round(y - h * .4), round(w * .45), round(h * .25), "#ffffff", .3)
    return out


def clip(k, outline, *body, **kw):
    """Body kept inside an outline (a point list or ready path data)."""
    k._n += 1
    cid = k.id(f"c{k._n}")
    d = sp(outline) if "," in outline.split()[0] and outline[0] not in "Mm" else outline
    k.defs.append(f'<clipPath id="{cid}"><path d="{d}"/></clipPath>')
    op = f' opacity="{kw["opacity"]}"' if "opacity" in kw else ""
    return f'<g clip-path="url(#{cid})"{op}>{"".join(body)}</g>'


def scene(k, *body):
    k.add(g("".join(body), s=.33334))


# ---------------------------------------------------------------- the plate's lettering
# The wordmark, serial dies and bottom line are shared by every plate here.

INK = "#141214"
CRIMSON = "#c8193f"
LEAF = "#2f9a4a"


def gf(k, chars="AAAA", head=CRIMSON, leaf=LEAF, tag="#1c1c1c", ink=INK, year=None, box=None, holes=None):
    """Current layout: stacked GF, four characters, the Commission's name below."""
    k.head("Arkansas", 42, 40, head, "'Times New Roman',serif", "900", -1.4, fit=None)
    k.serial(206, 113, 78, ink, chars=chars, sx=.6, ls=1)
    for i, ch in enumerate("GF"):
        k.over(text(111, 76 + i * 37, ch, 38, ink, sx=.8))
    k.tag("Arkansas Game and Fish Commission", 134, 9, tag, ls=0, fit=146)


def natural(k, chars, x=95, head=CRIMSON, leaf=LEAF, tag="#ffffff", ink=INK, stack=None, box=None, holes=None, year=None):
    """Older layout: the picture at right and "The Natural State" below."""
    k.head("Arkansas", 42, 40, head, "'Times New Roman',serif", "900", -1.4, fit=None)
    k.serial(x, 113, 78, ink, chars=chars, sx=.6, ls=1)
    for i, ch in enumerate(stack or ""):
        k.over(text(33, 76 + i * 37, ch, 38, ink, sx=.8))
    k.tag("The Natural State", 137, 16, tag, "Georgia,serif", ls=0, fit=133)


# ---------------------------------------------------------------- plates

@ar("Game and Fish Barred Owl")
def barred_owl(k):
    k.face = k.lin([(0, "#e4eaec"), (.3, "#cfdfe9"), (.75, "#c3d6e0"), (1, "#8fa9b5")])
    dusk = k.lin([(0, "#20262a", .95), (.62, "#3c4a50", .8), (1, "#8fa6b0", 0)], x2=1, y2=0)
    back = (path("M0 0H225C215 60 190 110 200 190L240 330H0Z", dusk) +
            path("M20 0C60 70 80 150 70 260L92 450H140L128 250C130 150 100 60 104 0Z", "#17191a", .75) +
            path("M160 0C175 60 205 100 212 160L226 168C214 110 196 50 196 0Z", "#26302f", .55))
    needles = field((0, 40, 120), (60, 60, 60), (60, 180, 80), (0, 200, 40), (200, 60, 80), (220, 160, 85))
    pine = "".join(hair(a, c, needles, 34, col, 2.2, s, opacity=o) for a, c, col, s, o in (
        ("0,0 95,0 80,40 50,95 0,110", 70, "#3f5a3c", 3, .8), ("0,30 60,30 40,100 0,100", 40, "#728f5c", 4, .75),
        ("0,110 60,130 78,170 50,200 0,190", 60, "#4b6a43", 5, .8), ("10,120 60,135 60,180 20,180", 26, "#86a36f", 6, .75),
        ("0,220 70,240 80,290 0,300", 44, "#40593d", 7, .7), ("212,40 230,50 232,150 214,150", 26, "#9db78c", 8, .6)))
    twigs = (taper("0,250 40,246 92,256", (5, 3, 2), "#39444a") + taper("0,262 50,262 90,250", (4, 3, 2), "#4a565c") +
             taper("10,170 40,215 90,238", (5, 4, 2), "#39444a") + taper("172,92 200,64 232,32 246,0", (7, 6, 4, 3), "#5d6f79") +
             taper("0,310 60,322 110,336", (5, 6, 3), "#55656d") + taper("300,360 420,345 560,330 720,352 900,300", (3, 5, 7, 5, 3), "#8fa3ad", opacity=.55) +
             taper("620,450 660,390 720,350 770,300", (7, 5, 3, 1), "#78909b", opacity=.7) +
             taper("770,450 800,400 860,362 900,350", (9, 7, 4, 3), "#647b87", opacity=.8) +
             taper("530,450 560,400 545,350", (8, 5, 1), "#6b818c", opacity=.6) + taper("690,410 740,420 800,400", (4, 4, 2), "#647b87", opacity=.7))
    limb = "-10,330 40,326 90,340 130,356 200,372 250,362 300,356 330,372 390,398 450,428 500,460 380,460 320,430 250,412 180,408 120,398 60,384 -10,372"
    grain = field((0, 340, 5), (120, 372, 12), (220, 390, 5), (320, 390, 25), (440, 440, 35))
    bough = (path("M20 385L60 384L96 450H70Z", "#2c363b", .9) + sh(limb, "#23292d") +
             hair(limb, 70, grain, 34, "#5f6e76", 2.4, 2) + hair(limb, 50, grain, 26, "#0f1214", 2.6, 9) +
             hair("150,370 330,364 420,410 470,440 330,400", 34, grain, 24, "#8b9aa2", 1.8, 4))
    tail = clip(k, "226,340 270,340 292,425 296,460 238,460 232,440 228,410", path("M210 330H310V460H210Z", "#6a4c3c"),
                "".join(st(f"226,{y} 246,{y + 7} 266,{y + 2} 298,{y + 10}", c, 4) for y, c in ((416, "#a88a6e"), (428, "#3b2820"), (440, "#a88a6e"))))

    # body: brown shoulders, white breast with brown streaks, barred folded wing
    body = "58,150 57,185 66,212 74,248 88,290 100,322 112,352 116,376! 126,364 138,386! 148,372 160,392! 170,376 184,388! 196,374 214,380! 226,350 240,300 190,190 150,140"
    down = field((60, 200, 72), (100, 280, 70), (130, 360, 78), (190, 340, 74), (140, 220, 62))
    breast = (sh(body, k.lin([(0, "#8a6248"), (.2, "#b89c84"), (.45, "#e6ddd0"), (1, "#d9d8c4")])) +
              clip(k, body, sh("150,250 180,300 200,340 215,385 176,392 166,340 156,300", "#b9c4ae", opacity=.7),
                   flecks("62,196 130,196 150,250 160,310 158,372 118,372 92,300 72,240", 60, down, 40, 6, "#6b402b", 3, 9),
                   flecks("70,210 140,210 170,300 200,380 130,380", 34, down, 34, 4, "#ffffff", 8, 10, opacity=.85),
                   flecks("150,290 200,320 210,380 160,384", 12, down, 34, 3.4, "#8a6a4c", 5, 10)))
    wing = "150,150 186,146 208,160 236,196 256,236 271,275 279,310 281,340 285,386! 262,372 238,352 214,332 192,306 170,284 150,256 138,226 128,196"
    sweep = field((160, 180, 60), (220, 200, 65), (160, 260, 50), (240, 300, 60), (270, 340, 65))
    quills = ""
    for i in range(11):
        t = i / 10
        x0, y0 = 172 + 92 * t, 268 - 4 * t
        x1, y1 = 212 + 74 * t, 332 + 52 * t - 34 * t * t
        quills += f"M{n(x0)} {n(y0)}Q{n((x0 + x1) / 2 + 5)} {n((y0 + y1) / 2 - 8)} {n(x1)} {n(y1)}"
    bars = "".join(st(a, "#e9e2d6", w) for a, w in (
        ("180,268 200,262 228,254 262,262 274,280", 7), ("190,312 206,308 214,300 246,298 280,282", 8),
        ("212,336 232,338 240,326 262,314 282,304", 8), ("258,352 270,352 278,338 284,322", 7)))
    folded = (sh(wing, k.lin([(0, "#6f4d3b"), (.45, "#4d352b"), (1, "#332824")], x2=.8)) +
              clip(k, wing, flecks("128,160 200,150 250,230 262,262 180,262 140,240", 60, sweep, 20, 9, "#2f1f19", 11, 9, opacity=.8),
                   flecks("140,160 200,155 250,230 262,256 190,256 150,236", 46, sweep, 11, 7, "#8f6248", 12, 11),
                   flecks("150,168 200,160 246,226 258,258 186,256 150,230", 40, sweep, 8, 8, "#efe8dd", 14, 13),
                   bars, path(quills, "none", stroke="#1d1512", sw=3.4),
                   st("150,200 150,236 172,276 196,306", "#e4d8c8", 3), st("142,206 146,240 168,282", "#2a1c17", 5)))

    # head: ringed brown hood, pale facial disc with a dark rim, dark eyes, yellow bill
    head = "118,57 146,62 166,78 178,98 183,120 188,146 176,166 150,178 116,184 84,180 62,170 55,148 53,124 57,104 68,82 90,63"
    rings = ""
    for j, r in enumerate((61, 55.5, 50)):
        for i in range(34):
            a = math.radians(136 + i * 268 / 33 + j * 4)
            cx, cy = 116 + r * 1.03 * math.cos(a), 113 + r * .92 * math.sin(a)
            t = a + math.pi / 2
            rings += fleck(cx, cy, t, 11, 3, .5)
    bib = ""
    rnd = random.Random(5)
    for row in range(6):
        y = 150 + row * 7
        for i in range(12 + row // 2):
            x = 62 + i * 9 + (row % 2) * 4 + rnd.uniform(-1, 1)
            yy = y + 9 * math.cos((x - 114) / 46) - 6
            bib += f"M{n(x)} {n(yy)}q4 6 9 .5q-4 1-9-.5z"
    disc_l = "114,84 108,78 94,77 80,84 70,97 66,114 69,130 78,142 92,147 106,142 113,130 112,110"
    disc_r = "117,84 124,79 138,79 152,87 160,102 161,118 156,132 146,142 132,147 120,142 116,130 116,110"
    ray = ""
    for cx, cy, s in ((91, 112, 1), (134, 110, -1)):
        for i in range(40):
            a = math.radians(i * 9)
            r0, r1 = 13 + (i % 3) * 2, 27 + (i * 7) % 6
            ray += f"M{n(cx + r0 * math.cos(a))} {n(cy + r0 * math.sin(a))}L{n(cx + r1 * math.cos(a))} {n(cy + 1.12 * r1 * math.sin(a))}"
    disc = k.lin([(0, "#aeb6ba"), (.45, "#d3dbdf"), (1, "#a9b1b5")])
    face = (sh(head, k.rad([(0, "#6f5442"), (.75, "#5a4335"), (1, "#3d2d25")], .5, .4, .6)) +
            clip(k, head, path(rings, "#c4ae9b"),
                 path("M60 146C80 168 150 172 180 146L186 190H56Z", "#59483e"), path(bib, "#cfd6d8")) +
            sh("115,76 104,72 88,73 74,82 65,96 61,114 64,134 76,148 92,153 108,149 115,140 122,149 138,152 152,145 163,132 167,116 165,98 155,82 140,73 126,72", "#1b1614") +
            sh(disc_l, disc) + sh(disc_r, disc) +
            clip(k, disc_l, path(ray, "none", stroke="#675e59", sw=1.5), circle(91, 112, 24, "none", stroke="#a49c96", sw=2)) +
            clip(k, disc_r, path(ray, "none", stroke="#675e59", sw=1.5), circle(134, 110, 24, "none", stroke="#a49c96", sw=2)) +
            sh("100,110 97,98 88,96 77,102 73,113 80,124 92,125 100,120", "#241c19") +
            sh("124,108 128,98 137,95 149,100 154,112 146,122 134,124 126,118", "#241c19") +
            circle(91.5, 110, 10, "#050505", stroke="#5a463b", sw=1.2) + circle(134, 108, 10, "#050505", stroke="#5a463b", sw=1.2) +
            ellipse(90, 106, 3.2, 2.2, "#dfe9ee") + ellipse(132, 104, 3.2, 2.2, "#dfe9ee") +
            st("114.5,84 115,100 115.5,126", "#1b1614", 3) +
            hair("100,122 112,122 111,142 94,144", 14, field((104, 130, 118)), 13, "#8d9498", 1.3, 3) +
            hair("119,122 130,122 138,142 121,142", 14, field((126, 130, 62)), 13, "#8d9498", 1.3, 4) +
            sh("115.5,130 119,134 119,144 115.5,151! 112,144 112,134", "#d8bd6c") + st("115.5,133 116,146", "#f3e3a6", 1.4))
    toes = "".join(taper(s, (9, 8, 3), "#b3a883") for s in ("104,356 98,366 96,378", "110,358 107,372 106,384", "168,374 162,388 160,400", "178,376 176,392 176,404"))
    flies = "".join(circle(x, y, 7, "#f4ec9a", .3) + circle(x, y, 2.6, "#fbf5b5") for x, y in (
        (32, 85), (192, 110), (219, 60), (255, 170), (283, 290), (56, 244), (78, 394), (80, 411), (600, 425), (690, 415), (415, 372), (505, 350)))
    scene(k, back, pine, twigs, tail, breast, folded, face, bough, toes, flies)
    gf(k, "AGFC", head="#56694a", tag="#f3eda0")


@ar("Game and Fish Bird Dog")
def bird_dog(k):
    k.face = k.lin([(0, "#dbe8f3"), (.35, "#eef2f2"), (.6, "#eee6d6"), (.8, "#cdbb9f"), (1, "#6f6455")])
    fade = k.lin([(0, "#b98a4e"), (.45, "#c99f68", .95), (.75, "#d9bd93", .75), (1, "#e6d5b8", 0)], x2=1, y2=0)
    up = field((0, 200, -92), (300, 200, -86))
    field_ = (path("M0 90C60 80 120 98 180 90C230 84 280 96 330 100V450H0Z", fade) +
              hair(box(0, 96, 250, 380), 130, up, 56, "#a06f38", 2, 3, opacity=.6) +
              hair(box(0, 104, 230, 380), 90, up, 60, "#e2c08c", 1.8, 4, opacity=.7) +
              blades(0, 215, 112, 34, 70, "#c39a63", 9, 4, .3, opacity=.8) + hair(box(0, 170, 110, 400), 50, up, 60, "#6e4a26", 2.2, 5, opacity=.55))
    floor = path("M0 372C120 350 240 372 380 376C560 382 740 356 900 366V450H0Z", k.lin([(0, "#8a7a62", 0), (.35, "#6a5d4c"), (1, "#4a433b")]))
    lay = field((0, 400, 8), (300, 400, -8), (600, 400, 6), (900, 400, -6))
    straw = (hair(box(0, 392, 900, 446), 110, lay, 60, "#a18f70", 2.2, 6, jitter=20, opacity=.75) +
             hair(box(0, 392, 900, 446), 80, lay, 52, "#332d27", 2.6, 7, jitter=20, opacity=.7))
    # the bobwhite crouched in the grass at the lower right
    quail = (sh("742,372 745,352 756,348 772,356 786,364 800,382 815,402 842,424 850,450 736,450 740,416 748,398 736,392", "#544a40") +
             flecks("780,392 806,396 840,430 838,450 760,450 768,420", 34, field((800, 420, 40)), 13, 4, "#a3937c", 3, 6) +
             flecks("748,410 790,400 800,446 744,446", 24, field((770, 430, 60)), 10, 4, "#ddd3c2", 4, 6) +
             sh("742,376 746,356 756,347 774,356 790,370 802,392 790,384 778,374 758,370", "#3a322c") +
             sh("740,382 748,373 762,368 780,376 792,390 802,402 794,404 782,390 770,382 754,384", "#efe8d8") +
             sh("738,386 750,382 764,378 778,384 786,396 774,396 760,390 746,392", "#33291f") +
             sh("746,394 762,392 776,398 778,408 766,416 752,408", "#f3ecdf") +
             sh("740,380 734,386 729,394! 738,395 747,391", "#4a3a2c") +
             circle(761, 383, 4.6, "#120d0a") + circle(759.6, 381.6, 1.3, "#ffffff"))

    # Brittany on point, one foreleg lifted
    coat = k.lin([(0, "#fbf7f2"), (.55, "#ece6e2"), (.8, "#a9a5a6"), (1, "#8a8584")])
    shade = "#8d8a8d"
    far_leg = sh("48,300 72,310 84,340 86,362 92,376 80,380 74,362 64,344 48,330", "#8f8a88")
    tail = taper("66,250 50,242 40,230 32,220", (14, 9, 6, 1), "#f0e9e2")
    trunk = "130,200 104,214 80,232 56,242 42,256 40,282 48,316 66,338 96,350 140,362 180,362 200,346 212,324 220,292 214,262 208,240 170,250 144,234"
    rear = clip(k, trunk, sh("52,236 84,232 96,246 78,262 72,286 60,296 48,280", "#a8623a"),
                sh("36,268 58,300 70,330 110,352 170,372 120,392 30,360", shade, opacity=.75),
                sh("150,300 176,296 206,276 226,260 226,330 190,356 160,362 146,340", shade, opacity=.55),
                sh("98,300 130,318 160,316 150,352 110,340", shade, opacity=.4),
                hair("112,212 134,222 120,262 104,300 80,290 92,240", 30, field((110, 250, 120)), 8, "#6a4630", 2.2, 4, 7),
                hair("150,262 190,262 200,290 160,300", 14, field((170, 280, 130)), 9, "#7c5237", 2.2, 5, 7),
                hair("128,260 215,250 216,320 160,345 110,330", 40, field((130, 300, 70), (205, 290, 100)), 16, "#ffffff", 1.6, 6, 7, opacity=.7),
                hair("150,262 215,256 214,330 160,350", 24, field((180, 300, 95)), 18, "#6f6c70", 1.8, 7, 8, opacity=.6))
    near = "64,296 82,290 104,304 116,328 124,346 136,362 146,382 152,398 142,404 126,396 118,378 104,360 84,340 68,322"
    stand = "158,346 192,338 190,364 184,392 182,418 184,438 162,440 158,412 160,384"
    legs = (sh(stand, k.lin([(0, "#a8a3a3"), (1, "#d9d3cd")])) + st("166,360 167,390 166,430", "#77716f", 4, opacity=.6) +
            sh(near, k.lin([(0, "#f3eeea"), (.5, "#dcd6d2"), (1, "#c9c3bf")])) + st("68,318 86,340 106,362 120,382 130,398", "#8b8686", 4, opacity=.8) +
            st("132,392 142,398 150,396", "#6f6663", 2))
    neck = "134,190 150,204 180,214 206,204 210,240 200,250 170,248 146,234 130,214"
    ruff = sh(neck, "#d9d3d1") + clip(k, neck, sh("150,196 206,196 212,232 190,226 164,214", "#4b4545", opacity=.75),
                                       hair("140,204 206,214 204,244 160,240", 22, field((170, 225, 40)), 14, "#8a8486", 2, 3))
    collar = sh("132,202 140,206 148,222 164,234 184,240 200,238 200,248 184,254 162,250 142,236 133,218", "#d9601f") + st("136,206 146,226 164,240 186,246 199,244", "#f08c46", 2.4)

    liver = k.lin([(0, "#7a4327"), (.5, "#8a4d2e"), (1, "#5a2f1c")])
    ear_l = "156,120 142,115 122,123 106,137 100,150 108,168 119,188 132,203 145,208 151,192 149,168 151,146 158,132"
    ear_r = "212,122 226,123 240,133 250,150 258,170 263,188 258,199 247,196 236,182 226,172 215,170 212,150"
    skull = "150,140 156,122 170,117 186,121 200,118 214,124 221,140 219,160 211,176 207,192 206,206 198,215 184,217 170,213 160,200 152,180 148,160"
    ears = (sh(ear_l, liver) + clip(k, ear_l, sh("98,150 130,200 150,212 120,214 90,170", "#4f2816", opacity=.7),
                                    hair(ear_l, 34, field((120, 140, 140), (130, 180, 75), (146, 170, 90)), 22, "#b4714a", 1.8, 3, 7, opacity=.7),
                                    hair(ear_l, 20, field((120, 140, 140), (130, 180, 75), (146, 170, 90)), 20, "#46210f", 1.8, 4, 8, opacity=.7)) +
            sh(ear_r, liver) + clip(k, ear_r, sh("212,130 222,150 232,176 210,180", "#4a2513", opacity=.8),
                                    hair(ear_r, 26, field((225, 140, 45), (250, 180, 70)), 20, "#b4714a", 1.8, 5, 7, opacity=.7)))
    blaze = "172,117 188,122 203,119 197,136 193,150 198,166 206,182 208,206 198,217 180,218 164,206 163,192 172,176 180,162 183,146 180,132"
    face = (sh(skull, liver) +
            clip(k, skull, sh("152,140 164,160 168,184 160,200 146,180", "#4f2a19", opacity=.75), sh("212,150 206,172 214,186 224,160", "#4f2a19", opacity=.7),
                 sh(blaze, "#f6efea"), sh("162,196 176,204 190,206 208,200 206,222 176,224", "#b9adab", opacity=.8),
                 spots("172,170 200,170 206,190 200,204 168,204", 20, 1.5, "#9a6a58", 4, 5),
                 hair("154,124 176,120 180,140 172,150 156,142", 12, field((165, 130, 110)), 11, "#b97a52", 1.7, 6, 6, opacity=.8),
                 hair("200,122 216,128 216,148 202,146", 9, field((208, 135, 70)), 11, "#b97a52", 1.7, 7, 6, opacity=.8)))
    eyes = ""
    for ex, ey, s in ((165, 155, 1), (206, 156, -1)):
        eyes += (g(sh("-10,-1 -5,-6 3,-6 9,1 4,5 -5,4", "#c98e62") + sh("-9,0 -4,-4.5 3,-4.5 8,1.5 2,4 -5,3.4", "#1d0f0a") +
                   circle(0, -.4, 3.7, "#7c4a20") + circle(0, -.4, 2.1, "#0c0605") + circle(-1.2, -1.8, 1, "#ffffff") +
                   path("M-10 -4Q-2 -11 8 -5", "none", stroke="#4a2513", sw=2.4, cap="round"), ex, ey, 1 * s, 1))
    nose = (sh("176,186 182,182 194,182 201,186 200,193 194,199 188,201 182,199 177,193", "#b06a58") + st("179,186 188,184 198,186", "#dca08e", 2) +
            ellipse(182.5, 193, 2.7, 2.1, "#3c1a14") + ellipse(194.5, 193, 2.7, 2.1, "#3c1a14") + st("188.5,200 188.5,206", "#7a4a42", 1.8) +
            st("168,204 178,210 188.5,206 198,211 206,205", "#6b4640", 2))
    scene(k, field_, floor, straw, quail, far_leg, tail, sh(trunk, coat), rear, legs, ruff, collar, ears, face, eyes, nose,
          blades(20, 240, 446, 70, 34, "#8f7a56", 5, 4, .5), blades(20, 230, 450, 60, 24, "#c1a878", 8, 3, .6), blades(710, 870, 452, 40, 26, "#8b7c64", 9, 4, .6))
    gf(k, "AGFC", tag="#f5efe2")


@ar("Game and Fish Crappie Fish")
def crappie(k):
    k.face = k.lin([(0, "#f3faf2"), (.35, "#d3ecd6"), (.65, "#a9c8a0"), (1, "#5f7446")])
    haze = path("M880 0C840 60 820 160 830 300L900 330V0Z", "#a8dcc0", .5) + path("M0 250C200 230 420 262 520 250C640 270 760 330 900 320V450H0Z", k.lin([(0, "#8fae84", 0), (.5, "#7c9a68", .8), (1, "#4d5f38")]))
    ghost = "".join(taper(a, w, "#a7c58d", opacity=.55) for a, w in (
        ("60,190 80,120 50,40", (12, 18, 2)), ("80,130 130,70 150,20", (14, 14, 2)), ("40,220 20,120 24,60", (10, 14, 2)),
        ("790,130 800,80 770,30", (16, 18, 3)), ("800,110 840,70 850,30", (12, 12, 3)), ("150,240 176,150 214,60", (8, 8, 2)), ("180,240 206,170 236,120", (6, 6, 2))))
    log = (path("M0 420C120 396 220 420 330 380C430 352 560 352 700 356C790 356 850 340 900 346V400C780 410 620 392 500 410C380 440 200 446 0 450Z", "#a08e68") +
           path("M330 396C450 368 600 366 720 372C800 372 860 360 900 362", "none", stroke="#d8c9a2", sw=7, cap="round", opacity=.8) +
           path("M0 440C160 410 280 432 380 404C520 380 700 400 900 390V450H0Z", "#4c4a30", .8) +
           path("M516 262C540 268 570 300 600 330C640 350 700 352 740 352L560 360C530 330 516 300 510 270Z", "#6f7a5c", .5))
    weed = ""
    rnd = random.Random(4)
    for stem, lean in (("76,440 84,360 70,280 74,200", 1), ("126,430 116,360 128,300 120,236", -1), ("40,440 44,390 34,330", 1)):
        weed += st(stem, "#6d8a4c", 5)
        for j, (x, y) in enumerate(between(stem, 11)[1:]):
            for side in (-1, 1):
                a = math.radians(-90 + side * rnd.uniform(28, 62))
                weed += path(fleck(x, y, a, rnd.uniform(38, 56), 13, .55), ("#7f9c5a", "#94ae6c", "#64813f")[(j + side) % 3])
    front = blades(0, 250, 452, 70, 30, "#5c7a3c", 6, 8, .5) + blades(540, 880, 452, 60, 26, "#7ba04f", 7, 7, .4) + blades(0, 200, 452, 44, 20, "#8fae62", 8, 7, .6)

    body = "517,190 530,183 549,181 570,171 594,158 620,150 652,146 692,149 732,160 766,182 790,207 808,228 834,244 866,250 906,238 906,316 866,302 832,296 802,295 770,301 740,310 708,313 672,307 640,298 615,285 598,268 584,256 568,250 548,240 534,222 523,206"
    gold = k.lin([(0, "#c9a552"), (1, "#6a5426")])
    dorsal = "676,150 690,146 705,138 712,146 722,136 728,146 740,138 746,146 757,140 770,143 792,148 812,158 828,178 836,202 830,222 814,232 800,226 784,200 758,174 720,156"
    anal = "684,308 696,322 706,330 712,322 722,338 730,332 744,342 764,354 786,362 808,358 826,342 833,322 828,304 806,296 772,300 736,310"
    fins = (sh(dorsal, gold) + rays("700,152 740,166 780,196 806,224", "694,144 752,142 812,160 830,216", 17, "#2c2412", 3.4) +
            clip(k, dorsal, spots(dorsal, 34, 4, "#2a2010", 5, 11)) + sh(dorsal, "none", stroke="#3a2f16", sw=2) +
            sh(anal, gold) + rays("696,310 740,310 780,300 824,300", "704,328 744,342 790,361 830,326", 15, "#2c2412", 3.6) +
            rays("702,310 746,309 786,299 822,300", "712,326 752,345 798,358 830,332", 13, "#efd98c", 2) + sh(anal, "none", stroke="#3a2f16", sw=2) +
            sh("870,248 906,214 906,350 872,304", "#8a7034") + rays("872,250 872,302", "906,216 906,348", 12, "#2c2412", 3.6))
    back = field((560, 180, -20), (700, 160, 95), (720, 260, 100), (850, 270, 80), (620, 270, 100))
    skin = (sh(body, k.lin([(0, "#2c3329"), (.2, "#46503c"), (.42, "#aab09a"), (.7, "#eceacb"), (1, "#f2ebc0")])) +
            clip(k, body, sh("590,156 650,140 740,158 800,214 840,240 906,232 906,262 850,262 800,250 760,216 700,188 640,176 600,180", "#262c25"),
                 flecks("612,168 700,166 770,210 840,250 900,250 900,290 820,280 760,270 700,250 640,230 620,200", 115, back, 21, 6, "#20251f", 6, 8, jitter=22),
                 flecks("630,190 700,190 760,230 860,266 890,290 740,304 680,300 650,280", 80, back, 14, 5, "#262b22", 7, 11, jitter=30),
                 flecks("620,166 720,172 780,216 830,250 700,230 640,200", 52, back, 13, 3, "#d9dfd0", 8, 9, jitter=20),
                 st("606,160 650,152 700,156 750,176 786,208", "#6b776b", 5, opacity=.8),
                 sh("596,262 640,290 720,308 800,292 860,298 860,330 600,330", "#cfc98f", opacity=.55)))
    cheek = "517,190 530,183 549,181 572,172 596,172 614,186 628,208 628,226 616,242 598,250 580,252 566,249 548,240 534,222 523,206"
    head = (sh(cheek, k.lin([(0, "#6f6a42"), (.45, "#b1a873"), (1, "#d9d2a0")])) +
            clip(k, cheek, sh("517,176 600,164 620,186 590,190 560,184 530,190", "#4c4a30", opacity=.8),
                 st("590,190 594,216 590,250", "#e6e0b8", 3), st("578,206 568,226 552,236", "#7a7348", 3), st("600,184 612,206 606,240", "#8a8352", 3),
                 spots("548,206 588,206 584,246 556,240", 16, 2, "#6c6740", 3, 7), rays("604,188 622,212 610,242", "596,192 602,214 596,242", 9, "#8d8553", 1.6)) +
            sh(cheek, "none", stroke="#2f2e1d", sw=2.2) +
            sh("517,190 526,188 536,206 548,238 536,226 524,208", "#d6cea2", stroke="#3a3826", sw=1.8) + st("518,192 530,212 544,234", "#3a3826", 2) +
            circle(564, 199, 11.5, "#e3cf9a", stroke="#2a2416", sw=1.6) + circle(564, 199, 9.4, "#a3341f") + circle(564, 199, 5.4, "#0c0a08") + circle(561, 195.5, 2, "#ffffff"))
    pect = "617,251 638,239 668,232 696,234 690,254 672,279 646,274 628,264"
    pelv = "611,282 622,304 636,324 652,340 651,316 644,298 630,288"
    front_fins = (sh(pect, k.lin([(0, "#e0cf8c"), (1, "#a08a4a")]), stroke="#5b4c22", sw=1.6) + rays("620,250 626,260", "694,236 674,276", 9, "#6b5a2a", 1.6) +
                  sh(pelv, "#e9ddb0", stroke="#5b4c22", sw=1.6) + rays("613,284 630,290", "644,330 650,318", 5, "#6b5a2a", 1.6))
    scene(k, haze, ghost, log, weed, front, fins, skin, sh(body, "none", stroke="#20241c", sw=2), head, front_fins)
    natural(k, "AAA", 112, ink="#17202e", tag="#ffffff")


@ar("Game and Fish Deer (Design 3)")
def deer_three(k):
    k.face = k.lin([(0, "#cfe6ee"), (.35, "#e3efe9"), (.7, "#f4e3d2"), (1, "#d8c8a4")])
    sky = (path("M0 0H250C210 60 180 130 120 170L0 190Z", k.lin([(0, "#8fd0ee", .9), (1, "#7fa6d8", .5)])) +
           ellipse(230, 160, 90, 34, "#ffffff", .35) + ellipse(140, 60, 70, 24, "#ffffff", .3))
    up = field((0, 300, -88), (450, 420, -84), (900, 400, -90))
    meadow = (path("M0 160C40 150 90 170 130 180C200 210 280 330 420 378C600 410 760 404 900 392V450H0Z", k.lin([(0, "#d6cf8c", .75), (.5, "#b9ad6e", .8), (1, "#4a4a32")])) +
              hair("0,170 110,180 240,250 280,360 0,420", 150, up, 46, "#8d8a4c", 2, 3, opacity=.75) +
              hair("0,150 90,170 200,240 60,300 0,330", 90, up, 40, "#ecd98e", 2.2, 4, opacity=.8) +
              spots("0,170 90,180 220,240 60,280 0,280", 46, 4, "#d9b63e", 5, 9, opacity=.8) +
              blades(0, 330, 452, 120, 70, "#5b5a3a", 6, 6, .25) + blades(300, 900, 452, 56, 110, "#7d7a50", 7, 5, .25) + blades(300, 900, 452, 40, 70, "#a39a66", 8, 5, .3))

    hide = k.lin([(0, "#77704c"), (.45, "#827a54"), (.8, "#565437"), (1, "#33341f")])
    trunk = "104,150 97,176 90,206 85,246 85,290 88,340 90,400 92,460! 252,460! 262,400 265,344 262,306 250,282 230,267 204,260 186,262 173,250 162,234 155,214 150,180"
    down = field((90, 250, 88), (130, 300, 84), (170, 260, 60), (240, 290, 50), (256, 360, 95), (200, 340, 80), (120, 190, 60))
    torso = (sh(trunk, hide) + clip(k, trunk,
             sh("80,170 108,190 108,250 112,320 126,460 70,460", "#2e2f1f", opacity=.7), sh("160,226 182,258 186,300 172,340 152,460 134,460 150,330 156,270", "#3c3b26", opacity=.65),
             sh("240,264 262,300 266,460 226,460 236,380 252,330", "#33341f", opacity=.6), sh("112,268 146,272 146,340 128,370 114,330", "#a49a6c", opacity=.55),
             sh("192,276 232,284 240,320 216,350 190,330", "#a49a6c", opacity=.45),
             hair(trunk, 150, down, 17, "#3d3b26", 1.5, 3, 6, opacity=.6), hair(trunk, 90, down, 15, "#b5ab7e", 1.4, 4, 8, opacity=.6),
             sh("104,224 118,217 136,220 149,232 146,248 134,258 120,264 108,252", "#ffffff"),
             hair("104,224 148,226 142,258 114,264", 26, field((106, 240, 120), (146, 240, 60)), 13, "#dfe7ea", 2, 6)) +
             st("164,236 174,250 187,262 206,260 230,267 250,282 262,306", "#2f2f1e", 2) + st("97,176 90,206 85,246 85,292", "#23231a", 3))
    ear = "66,147 72,141 86,146 97,160 99,176 88,181 75,172 68,160"
    ear2 = "156,170 163,156 176,149 188,150 187,166 174,182 160,187"
    ears = (sh(ear, "#4a4730", stroke="#1f1e14", sw=2) + sh("72,148 82,150 92,162 94,174 84,172 76,162", "#d8d2c0") + hair("72,148 92,162 92,174 78,164", 9, field((80, 160, 50)), 12, "#7a745c", 1.5, 2) +
            sh(ear2, "#4a4730", stroke="#1f1e14", sw=2) + sh("164,168 172,158 183,154 182,164 172,177 164,180", "#d8d2c0") + hair("164,166 182,156 180,166 166,178", 9, field((172, 166, 130)), 12, "#7a745c", 1.5, 3))
    horn = "#e4d6ac"
    beams = (("107,146 92,130 72,117 59,99 57,79 68,61 92,49", (15, 13, 11, 10, 9, 7, 1)), ("70,116 82,95 112,82", (9, 7, 1)), ("60,96 71,76 88,67", (9, 6, 1)), ("104,138 105,124 103,112", (8, 5, 1)),
             ("148,146 164,131 188,123 202,108 204,88 194,69 166,53", (15, 13, 11, 10, 9, 7, 1)), ("203,108 188,97 158,96", (9, 7, 1)), ("203,90 190,80 174,79", (9, 6, 1)), ("153,140 156,126 154,113", (7, 5, 1)), ("160,134 162,122 160,111", (6, 4, 1)))
    rack = "".join(taper(a, [w + 3.4 for w in ws], "#2b2416") for a, ws in beams) + "".join(taper(a, ws, horn) for a, ws in beams)
    rack += "".join(st(a, "#9c8654", 1.6) for a in ("100,138 84,126 68,110 61,92 62,78", "156,140 172,130 194,118 199,104 200,88"))
    head_ = "104,148 112,140 128,143 144,141 153,150 159,168 168,183 176,196 176,208 168,215 152,217 138,221 120,222 106,212 99,196 98,172"
    face = (sh(head_, k.lin([(0, "#5b5538"), (.5, "#8a8159"), (1, "#a59c74")], x2=1, y2=.6), stroke="#25251a", sw=1.8) +
            clip(k, head_, sh("108,136 152,136 156,160 138,158 120,162 104,160", "#3f3b27", opacity=.7), sh("150,160 172,186 160,190 146,178", "#45412b", opacity=.7),
                 hair(head_, 56, field((110, 150, 90), (130, 190, 30), (160, 180, 50), (110, 210, 60)), 11, "#4a4630", 1.3, 7, 6, opacity=.8), hair(head_, 36, field((110, 150, 90), (130, 190, 30), (160, 180, 50)), 9, "#c2b88c", 1.2, 8, 7, opacity=.7)) +
            sh("107,178 113,170 124,170 130,177 127,186 116,189 109,185", "#f4f1e6") + sh("109,181 114,174 122,174 126,180 120,185 113,185", "#15130d") + circle(116.5, 177.5, 1.6, "#ffffff") + st("107,178 114,170 125,171 131,178", "#2b281a", 1.8) +
            sh("141,206 148,197 158,194 164,199 162,206 168,212 158,217 146,214", "#f6f2e8") + st("140,208 152,206 164,208", "#2b281a", 2) + sh("160,198 168,193 176,197 177,206 170,211 162,207", "#14120d") + ellipse(167, 198.5, 3.6, 1.6, "#6f6d66"))
    front = blades(40, 280, 456, 90, 60, "#33331f", 9, 6, .3) + blades(60, 270, 458, 70, 40, "#8a8456", 10, 5, .35) + blades(180, 215, 330, 40, 9, "#5f5a34", 3, 3, .5)
    scene(k, sky, meadow, torso, ears, rack, face, front)
    gf(k, "AAAA", head="#d20a48", leaf="#35c435", tag="#1c1a16")


@ar("Game and Fish Ivory Billed Woodpecker")
def ivory_billed(k):
    k.face = k.lin([(0, "#fdfdfc"), (.45, "#f1f1ec"), (.8, "#dbe5ea"), (1, "#bcd0da")])
    bark = k.lin([(0, "#8f7f78"), (.4, "#b3a39a"), (1, "#7d6c65")], x2=1, y2=0)
    pale = k.lin([(0, "#b7b8bd", .9), (.5, "#a4a5ab", .85), (1, "#c7c8cb", .8)], x2=1, y2=0)
    up = field((300, 200, 90), (560, 200, 92))
    trunks = (path("M238 0H360C352 120 360 300 380 450H226C250 300 246 120 238 0Z", pale) + hair("250,10 350,10 366,440 240,440", 60, up, 44, "#7f8087", 2, 2, opacity=.5) +
              path("M480 0H640C622 150 616 300 624 450H520C536 300 510 120 480 0Z", bark) + hair("490,0 632,0 612,440 534,440", 90, up, 46, "#64544d", 3, 3, opacity=.75) + hair("490,0 632,0 612,440 534,440", 60, up, 40, "#d3c5bb", 2.2, 4, opacity=.75) +
              taper("340,210 400,190 420,130 380,90", (6, 5, 3, 1), "#8d929c", opacity=.6) + taper("400,330 430,240 460,60", (5, 4, 1), "#9aa0a8", opacity=.45))
    drift = field((0, 0, 10), (300, 200, -12), (600, 300, 15), (860, 200, -8))
    zones = ((box(20, 20, 250, 430), 5), (box(360, 10, 500, 420), 6), (box(690, 30, 890, 430), 7), (box(240, 10, 520, 150), 8))
    leaves = "".join(flecks(z, c, drift, 34, 14, col, s + i * 10, 24, opacity=.62, jitter=35, blunt=.45)
                     for z, s in zones for i, (col, c) in enumerate((("#f3c884", 26), ("#eaa85a", 18), ("#f6dfa6", 20), ("#d98548", 7))))
    black = "#15171f"
    body = "624,152 636,138 660,127 690,140 690,184 676,206 667,224 664,242 684,248 704,268 718,298 727,340 731,384 736,460! 600,460! 590,412 580,370 574,330 571,296 575,272 590,264 599,258 604,240 618,218 636,200 644,186 626,178"
    sheen = k.lin([(0, "#2a2f40"), (.5, "#181b26"), (1, "#101218")], x2=1, y2=0)
    lie = field((620, 240, 110), (600, 340, 85), (660, 380, 70), (710, 300, 75))
    bird = (sh(body, sheen) + clip(k, body, hair("580,268 640,250 690,380 600,430", 80, lie, 22, "#39415a", 2, 5, 8, opacity=.7), hair("670,240 720,300 726,420 690,380", 26, lie, 22, "#39415a", 2, 6, 8, opacity=.6),
            taper("652,172 667,174 673,184 664,199 648,215 636,236 631,262 640,292 658,324 676,350 686,366", (3, 8, 9, 10, 13, 16, 18, 18, 17, 13, 1), "#f7f8f8"),
            taper("668,246 682,268 692,296 700,336 708,384 712,460", (2, 9, 18, 28, 40, 48), "#f7f8f8"),
            sh("620,364! 650,374 684,390 712,380 716,460 660,460 642,414", "#eceff0"),
            rays("650,376 700,388", "672,450 712,450", 6, "#b9c0c6", 2), st("640,276 654,306 674,340", "#c3cad0", 2), st("694,300 704,350 712,410", "#c3cad0", 2)) +
            st("576,272 590,265 602,274 612,276", "#8a90a0", 2.4))
    crest = "648,146 654,134 676,122 700,112 724,103! 710,124 702,144 699,164 692,182 681,196 675,182 668,166 656,156"
    head = (sh("618,162 625,150 638,138 660,126 690,118 716,106 690,128 668,140 660,158 672,174 640,190 624,180", black) +
            sh(crest, k.lin([(0, "#e0402f"), (.6, "#c22a22"), (1, "#8f1a18")])) + clip(k, crest, hair(crest, 34, field((660, 150, -40), (700, 120, -40), (690, 170, 110)), 18, "#f0705a", 1.8, 3, 6, opacity=.7), hair(crest, 24, field((660, 150, -40), (700, 120, -40), (690, 170, 110)), 18, "#7f1512", 1.8, 4, 7, opacity=.7)) +
            sh("552,187! 580,175 604,165 622,160 634,165 628,174 606,180 578,185", "#efe0c2", stroke="#7d6a4c", sw=1.4) + st("556,186 590,177 628,169", "#a48f68", 2) + ellipse(615, 165, 3, 1.4, "#5d4b34", rotate=-18) +
            circle(641, 158, 5.6, "#f0e2a0") + circle(641, 158, 2.9, "#0c0c10") + circle(640, 156.6, 1, "#ffffff"))
    foot = "".join(taper(a, (8, 6, 2), "#6d7178") for a in ("590,300 574,292 562,298", "588,308 570,306 558,316", "600,398 580,394 566,402"))
    scene(k, trunks, leaves, foot, bird, head)
    natural(k, "01AA", 104, tag="#b8254a")


@ar("Game and Fish Longear Sunfish")
def longear_sunfish(k):
    k.face = k.lin([(0, "#e3f4fb"), (.2, "#d9fbff"), (.75, "#def6fa"), (1, "#c2dde4")])
    flow = field((0, 30, 5), (200, 40, -8), (300, 60, 15))
    surface = (path("M0 0H240C200 40 130 66 60 74L0 84Z", "#8fa0bd", .8) + hair("0,0 230,0 120,60 0,80", 70, flow, 56, "#e9f2fb", 4, 3, jitter=8) + hair("0,0 230,0 120,60 0,80", 40, flow, 48, "#4f5f86", 3.4, 4, jitter=8))
    wood = "#77705c"
    limbs = "".join(taper(a, w, c) for a, w, c in (
        ("26,40 22,80 14,130 0,160", (6, 8, 8, 6), wood), ("0,146 30,124 56,92 74,50 96,20", (12, 12, 9, 7, 4), "#857d66"), ("0,170 40,164 90,150", (7, 7, 4), "#4e535c"), ("0,196 40,176 80,184", (7, 6, 5), "#4e535c"),
        ("0,150 50,152 84,140", (5, 5, 3), "#5a606a"), ("196,96 214,68 232,20", (5, 5, 3), "#b3b3a4"), ("0,300 60,312 120,330", (16, 14, 6), "#5b5f66"), ("0,240 40,236 70,246", (12, 12, 8), "#646a72"),
        ("205,336 270,346 380,372 480,392 570,398", (20, 22, 18, 12, 5), "#6b6a68"), ("560,390 640,378 720,372 760,376", (4, 9, 8, 3), "#77736b"), ("600,440 580,404 552,374", (7, 6, 2), "#77736b")))
    limbs += st("206,332 280,344 400,372 500,392", "#a8a59c", 3) + st("208,342 300,358 420,386", "#3b3a3a", 4)
    greys = ("#d6cfc6", "#c58f63", "#8f8a86", "#e7dccf", "#b87a52", "#6c6a6c", "#a89b8c")
    bed = (path("M0 330C100 340 180 372 300 384C440 400 560 400 700 380C780 366 850 352 900 352V450H0Z", "#4a4745") +
           pebbles(0, 340, 250, 450, 34, 17, greys, 3) + pebbles(250, 396, 700, 450, 46, 15, greys, 4) + pebbles(640, 384, 900, 450, 26, 24, greys, 5) +
           sh("770,390 800,376 850,370 910,376 910,440 850,436 800,424", "#a9b3bb", stroke="#2b2622", sw=1.6) + ellipse(840, 386, 36, 8, "#ffffff", .5) +
           taper("0,372 90,382 200,400 320,424 440,452", (34, 38, 34, 28, 24), "#5b5a5a") + st("0,362 100,372 210,392 330,416", "#97948e", 4) + st("0,384 100,396 220,416 320,438", "#363535", 5) +
           sh("666,434 676,410 700,398 726,402 742,418 730,436 700,446", "#8c6a3c", stroke="#2d1f10", sw=2) + rays("672,432 736,414", "690,402 700,398", 7, "#4b3418", 2) + sh("724,404 744,390 770,384 790,390 762,396 742,412", "#e9b9b0") + st("742,388 700,386 676,392", "#e7c3b8", 3) + st("744,384 706,376 688,376", "#e7c3b8", 3))

    body = "222,130 240,151 250,178 256,205 266,221 269,244 277,258 277,276 268,292 250,307 230,326 206,344 180,354 154,351 131,338 111,320 97,300 85,279 73,256 61,236 49,219 48,201 58,190 72,187 83,171 91,157 106,137 131,119 160,110 190,111 208,119"
    fire = k.lin([(0, "#f39a2c"), (.3, "#ef8a2e"), (.6, "#e2602c"), (1, "#b9421f")], x1=.8, y1=0, x2=.3, y2=1)
    pale = k.lin([(0, "#f6ead2"), (.6, "#eec79a"), (1, "#d9714a")], x2=1, y2=0)
    dorsal = "80,159 73,138 66,112 66,94 78,80 98,71 120,68 138,74 152,86! 157,60! 166,80! 182,58! 190,78! 201,78! 208,98! 217,94! 223,134 200,116 166,112 130,120 104,140"
    rnd_fins = (sh("36,108! 44,136 54,164 60,192 48,204 36,178 32,144", pale, stroke="#a9653c", sw=1.4) + rays("50,200 58,192", "34,150 38,116", 6, "#c0532f", 1.8, .05) +
                sh("50,206 56,234 42,256 22,278 3,288! 10,260 26,234", pale, stroke="#a9653c", sw=1.4) + rays("50,212 55,232", "8,272 24,274", 6, "#c0532f", 1.8, -.05) +
                sh(dorsal, k.lin([(0, "#f7c57a"), (.55, "#f0a05a"), (1, "#7fb8e6")])) + rays("84,158 104,138 134,118 168,111 200,115 222,130", "68,98 90,74 130,70 158,66 184,64 216,98", 25, "#c02a3a", 4) +
                rays("88,154 108,134 138,117 170,111 200,114 220,126", "72,92 96,73 134,72 162,72 188,76 212,98", 24, "#fbe9cf", 2) +
                hair("96,118 130,92 168,96 206,108 160,108 120,120", 24, field((130, 105, -70), (200, 105, -90)), 14, "#5fb0ea", 3, 5, 7) +
                sh("146,344 112,346 84,358 66,380 52,396! 88,388 122,374 154,356", pale, stroke="#8f7a4c", sw=1.4) + rays("146,346 150,354", "62,384 90,386", 7, "#8c7a4a", 1.8) +
                sh("150,350 138,372 120,408! 150,394 172,370 186,352", pale, stroke="#8f7a4c", sw=1.4) + rays("154,352 182,353", "124,402 152,392", 7, "#8c7a4a", 1.8) +
                sh("238,316 262,312 290,336 250,336", "#f3dfc4", opacity=.8))
    lay = field((80, 200, 10), (120, 150, -40), (180, 140, -65), (230, 150, -70), (120, 260, 15), (200, 300, 0))
    upper = "92,166 110,142 140,122 180,116 214,128 238,160 248,196 200,200 170,190 150,190 130,168 104,180"
    lower = "120,226 160,214 196,232 200,250 232,250 214,290 180,300 140,296 110,270 100,240"
    tail_ = "54,200 74,192 96,190 108,214 112,250 122,300 104,300 84,270 66,240 52,222"
    skin = (sh(body, fire) + clip(k, body,
            sh("200,128 230,140 246,176 240,186 214,190 200,170", "#f8bd12", opacity=.9), sh("236,176 256,196 270,240 262,262 236,246 224,206", "#5ba9e8", opacity=.9), sh("180,236 218,254 250,250 214,284 180,266", "#5ba9e8", opacity=.75),
            sh("138,200 178,198 196,226 186,250 150,248 132,232", "#a83030", opacity=.75), sh("120,316 180,336 240,310 200,360 130,350", "#8f2f1c", opacity=.55),
            squiggles(upper, 66, lay, 17, "#8fd0ee", 4.6, 3, 9), squiggles(upper, 26, lay, 12, "#e2622a", 3, 4, 10), squiggles(lower, 48, lay, 22, "#74c0f0", 4.6, 5, 10, jitter=50), squiggles("150,204 196,214 196,250 140,250", 16, lay, 18, "#8e1f28", 3.4, 6, 10, jitter=60),
            squiggles(tail_, 56, lay, 10, "#f8e2b0", 3.2, 7, 7), hair("230,190 262,220 262,246 232,236", 10, field((245, 220, 60)), 26, "#dd5a30", 4.4, 8, 9), hair("206,250 246,244 230,268 206,274", 6, field((225, 256, -30)), 26, "#dd4f28", 5, 9, 10),
            flecks("120,312 200,310 240,300 216,336 170,348 130,332", 26, field((180, 330, -40)), 10, 3, "#f6e7dc", 10, 12, jitter=40)) +
            sh(body, "none", stroke="#8c4a22", sw=1.6))
    flap = "122,172 134,177 146,194! 140,207 123,217 112,207 110,188"
    ear = sh(flap, "#0d1016", stroke="#cfe6f2", sw=3.4) + hair("118,184 136,184 138,204 120,210", 12, field((128, 195, -60)), 11, "#58b4dc", 2, 3, 5)
    pect = "131,264 100,266 60,267 6,276! 30,300 60,317 92,322 112,306 126,288"
    fin = sh(pect, k.lin([(0, "#fbf6e8"), (.6, "#f0d8b4"), (1, "#d8573c")], x2=1, y2=0), stroke="#b98a5e", sw=1.4) + rays("131,266 126,288", "12,277 94,320", 12, "#b98f62", 1.8, .03) + rays("131,268 126,286", "78,268 104,312", 9, "#cc3a2e", 2.6)
    eye = (ellipse(212, 226, 18, 20, "#8fc3ea", rotate=12) + ellipse(212, 226, 15.5, 17.5, "#e9eef2", rotate=12) + ellipse(212, 226, 13.4, 15.4, "#b5321f", rotate=12) + ellipse(213, 227, 8.6, 11, "#f0dcc2", rotate=12) + ellipse(213.5, 227.5, 6.8, 9, "#08080a", rotate=12) + ellipse(210, 221, 2.2, 3.2, "#ffffff"))
    mouth = (sh("214,284! 226,270 242,260 260,256 277,260 279,268 262,267 244,272 230,281", "#4f95e2", stroke="#26519a", sw=1.6) + sh("232,281 246,272 262,268 277,269 274,276 256,279", "#a5321f") +
             sh("216,286! 234,282 256,279 276,275 276,284 268,291 246,289 228,289", "#6aaaf0", stroke="#26519a", sw=1.6) + st("228,276 246,264 264,260", "#c5e2fb", 2.4) + st("238,286 258,284 272,282", "#c5e2fb", 2))
    scene(k, surface, limbs, bed, rnd_fins, skin, ear, fin, eye, mouth)
    gf(k, "AGFC", head="#c3143f", tag="#f0cf6e")


# ---------------------------------------------------------------- the remaining Game and Fish plates
# These are drawn straight on the 300x150 plate (no board), from a handful of shared animals.

def P(k, *body):
    k.add("".join(body))


def yr(k, year):
    """The sticker sample printed in the top right corner of the 2021-2027 plates."""
    P(k, rect(254, 8, 34, 26, "#ffffff", rx=3, stroke="#3a3a3a", sw=.7), text(268, 27, "01", 16, INK, "900"),
      f'<text transform="translate(284 21) rotate(90)" font-family="Arial,sans-serif" font-size="5.4" font-weight="700" '
      f'text-anchor="middle" fill="{INK}">{year}</text>', text(268, 32.4, "ORIGIN ARKANSAS", 2.6, INK, "700"))


def foliage(x0, y0, x1, y1, n, cols, seed=1, ln_=7, w=3, angle=-60):
    rnd = random.Random(seed)
    out = ""
    for i in range(n):
        x, y = rnd.uniform(x0, x1), rnd.uniform(y0, y1)
        a = math.radians(angle + rnd.uniform(-70, 70))
        out += path(fleck(x, y, a, ln_ * rnd.uniform(.7, 1.3), w, .5), cols[i % len(cols)])
    return out


def flower(cx, cy, r, petal, eye, n=8, rot=0):
    out = ""
    for i in range(n):
        a = math.radians(rot + i * 360 / n)
        out += ellipse(cx + r * .6 * math.cos(a), cy + r * .6 * math.sin(a), r * .55, r * .22, petal, rotate=math.degrees(a))
    return out + circle(cx, cy, r * .3, eye)


FISH = "14,22 30,10 52,4 80,4 100,8 114,14 122,22! 114,30 100,34 80,38 52,38 30,34"


def _fish(k, back, belly, fins, mark="", mouth=False, spots_=None):
    """A fish facing right, nose at (122, 22), tail at x=0: outline, fins, pattern clipped inside, eye and gill."""
    out = sh("50,6 58,-6 72,-8 86,-2 94,8", fins, stroke="#3a3020", sw=.6) + sh("64,36 70,46 82,46 88,36", fins, stroke="#3a3020", sw=.6)
    out += sh("18,18 2,2! 8,22 2,42! 18,26", fins, stroke="#3a3020", sw=.6) + rays("18,18 18,26", "3,4 3,40", 8, "#3a3020", .5)
    body = sh(FISH, k.lin([(0, back), (.45, back), (.7, belly), (1, belly)]))
    out += body + clip(k, FISH, mark, spots_ or "") + sh(FISH, "none", stroke="#2a2418", sw=.8)
    out += st("98,8 94,22 98,34", "#2a2418", .9) + sh("92,26 82,34 88,26", fins, stroke="#3a3020", sw=.5)
    out += circle(108, 16, 3.4, "#f0d070") + circle(108, 16, 2, "#141414") + circle(107.4, 15.4, .6, "#ffffff")
    if mouth:
        out += sh("106,22 124,14! 126,24 112,28 124,34! 104,28", "#2a1a14") + st("104,22 124,14", "#e8dcc0", .8)
    else:
        out += st("122,22 112,24", "#2a2418", 1)
    return out


def _duck(k, head, chest, body, wing, spec, bill="#e8c030", tail=None, stripe=False):
    """A duck flying to the left on the upstroke, both wings raised in a V, about 120x76 from the wing tips."""
    prim = "#4a4038"
    out = sh("40,46 36,22 38,4 44,-8 50,-4 50,8 54,10 52,26 56,44", prim)
    out += sh("14,52 24,44 44,40 70,42 92,48 104,54 96,60 70,64 40,64 22,60", body, stroke="#5a5a5a", sw=.6)
    out += sh(tail or "100,52 114,50 106,60", "#2a2a2a")
    out += sh("16,52 26,46 38,48 40,60 24,62", chest)
    out += taper("24,50 17,45 12,42", (12, 10, 9), chest if stripe else head) + circle(9, 39, 8.6, head)
    out += st("16,32 19,42 26,50", "#ffffff", 1.6) if stripe else st("20,47 27,51", "#ffffff", 2)
    out += sh("2,38 -11,41 -11,45 2,44", bill) + circle(7, 36.4, 1.3, "#141414")
    out += sh("46,46 52,26 62,8 76,-6 92,-14 88,-6 98,-8 90,2 98,2 86,12 92,14 76,24 70,34 64,46", wing, stroke="#4a4a4a", sw=.6)
    out += rays("70,28 78,18 86,8", "92,-12 98,-6 98,2", 5, prim, 1.4)
    out += sh("54,40 60,28 66,20 72,22 66,32 60,42", spec) + st("53,42 59,30 66,20", "#ffffff", .8) + st("61,43 67,32 73,22", "#ffffff", .8)
    return out + st("66,62 72,68 78,66", "#e88a2a", 2.2)


def _buck(k, hide="#8a7660", pale="#f4ecdc", dark="#2a1a0c", antler="#e8dcc0", flat=False):
    """A white-tailed buck standing to the left with his head turned to us, about 100x146 (antler tips at y 0, hooves at 146)."""
    def leg(s, w=(7, 4.4, 3)):
        return taper(s, w, hide) + st(s.split()[-1] + " " + s.split()[-1].replace(",", ",", 1), dark, 3)
    body = "22,78 36,70 62,68 86,72 100,80 100,112 88,116 50,116 30,110 20,96"
    out = taper("50,112 48,130 50,146", (6, 4, 3), hide) + taper("90,110 94,128 92,146", (6, 4, 3), hide)
    out += sh(body, hide)
    if not flat:
        out += clip(k, body, foliage(22, 68, 100, 116, 50, ("#7a6650", "#9a8670"), 31, 7, 1.6, 0), sh("20,104 100,104 100,120 20,120", "#5a4a38", opacity=.4))
    out += sh("32,108 60,112 88,112 84,116 36,114", pale) + sh("96,80 104,76 102,92", pale)
    out += taper("36,108 34,128 36,146", (7, 4.4, 3), hide) + taper("76,112 80,130 78,146", (7, 4.4, 3), hide)
    out += "".join(sh(f"{x - 3},142 {x + 3},142 {x + 3},147 {x - 3},147", dark) for x in (36, 78, 50, 92))
    out += taper("32,84 30,66 32,52", (22, 16, 12), hide) + sh("28,68 40,68 37,80 31,80", pale)
    out += sh("10,38 6,30 18,34 24,42", hide, stroke=dark, sw=.5) + sh("40,38 58,30 54,40 42,44", hide, stroke=dark, sw=.5)
    out += sh("13,37 10,33 18,36", "#e8c8b0") + sh("46,39 54,33 52,38", "#e8c8b0")
    out += sh("22,48 26,36 36,32 46,36 50,48 44,60 38,66 34,66 28,60", hide) + sh("30,56 42,56 40,64 32,64", pale)
    out += ellipse(36, 64, 4, 3, dark) + circle(29, 46, 1.6, dark) + circle(43, 46, 1.6, dark) + st("36,40 36,54", "#6a5440", 1.2, opacity=.6)
    for d, x in ((-1, 32), (1, 40)):
        out += st(f"{x},34 {x + d * 10},26 {x + d * 20},20 {x + d * 22},8", antler, 2.6)
        for bx, by in ((x + d * 6, 29), (x + d * 13, 23), (x + d * 19, 20)):
            out += st(f"{bx},{by} {bx + d * 1},{by - 12}", antler, 1.8)
    return out


def _bear(k, fur="#16141a", muzzle="#b08a62"):
    """A black bear facing us, three-quarter left, about 72x100 from the ear tips."""
    body = "2,50 8,30 22,22 46,22 62,32 72,50 72,100 10,100 0,80"
    head = "6,24 10,8 22,2 36,6 42,16 40,30 32,38 20,40 10,36"
    out = sh(body, fur) + clip(k, body, foliage(0, 22, 72, 100, 70, ("#2c2830", "#06040a"), 32, 7, 1.6, 90))
    out += taper("14,62 12,82 14,100", (13, 12, 12), "#0c0a10") + taper("40,66 42,84 40,100", (13, 12, 12), "#0c0a10")
    out += sh("10,10 6,0 16,2", fur) + sh("34,6 40,-2 44,8", fur) + sh(head, fur)
    out += clip(k, head, foliage(6, 2, 42, 40, 30, ("#2c2830", "#06040a"), 33, 5, 1.3, 90))
    out += sh("13,24 22,20 32,24 32,34 22,38 13,34", muzzle) + ellipse(22, 26, 4, 3, "#050505")
    out += circle(16, 16, 1.6, "#3a2410") + circle(30, 16, 1.6, "#3a2410") + circle(15.6, 15.6, .5, "#ffffff") + circle(29.6, 15.6, .5, "#ffffff")
    return out + st("18,33 22,34 26,33", "#3a2a1a", .9)


def _eagle(k):
    """A bald eagle gliding to the left: near wing raised behind, far wing lowered, about 114x110 (absolute plate units from x 186)."""
    dk, mid = "#2e2012", "#4a3320"
    out = sh("250,80 268,92 286,104 300,112 300,100 292,94 298,90 284,84 290,80 272,74", dk)
    out += sh("212,72 226,64 250,62 272,68 288,76 282,84 256,88 232,84", mid)
    out += sh("284,72 300,68 300,90 284,84", "#f4f2ea", stroke="#c8c4b8", sw=.4) + rays("286,74 286,82", "300,70 300,88", 6, "#cfc8bc", .5)
    out += sh("196,70 202,62 214,60 224,64 226,72 216,78 202,78", "#f6f4ee", stroke="#cfcac0", sw=.4)
    out += sh("197,66 186,70! 190,75 198,75", "#e8b830") + st("187,70 189,74", "#a87a10", .8) + circle(205, 66, 1.4, "#3a2a10") + st("202,64 208,63", "#c8c0b0", .7)
    out += sh("232,70 238,48 250,28 266,14 290,4 284,16 298,14 286,26 298,28 282,38 290,42 270,52 258,68", dk, stroke="#1a1008", sw=.5)
    out += rays("240,62 252,44 268,28", "262,60 280,40 292,12", 8, "#6a5238", .6)
    return out + st("240,86 244,94 250,94", "#e8b830", 2) + st("250,86 256,94 262,92", "#e8b830", 2)


def _wings(fore, hind, rim, dots="#ffffff", band=None, veins="#141414"):
    """A butterfly seen from above, centred on its body at (0, 0), about 80x56."""
    out = ""
    for d in (-1, 1):
        fw = f"{d * 2},-6 {d * 20},-26 {d * 38},-30 {d * 40},-20 {d * 30},-6 {d * 6},0"
        hw = f"{d * 2},0 {d * 24},0 {d * 32},14 {d * 22},24 {d * 6},14"
        out += sh(fw, fore, stroke=rim, sw=2.6) + sh(hw, hind, stroke=rim, sw=2.6)
        if band:
            out += st(f"{d * 10},8 {d * 22},6 {d * 28},14 {d * 20},20", band, 3.4)
        out += st(f"{d * 2},-4 {d * 36},-26", veins, .8) + st(f"{d * 3},-3 {d * 30},-12", veins, .8) + st(f"{d * 2},2 {d * 22},20", veins, .8) + st(f"{d * 3},1 {d * 28},10", veins, .8)
        out += "".join(circle(d * (38 - i * 5), -28 + i * 3.2, .8, dots) for i in range(6)) + "".join(circle(d * (28 - i * 5), 18 + i * 1.4, .7, dots) for i in range(4))
    return out + taper("0,-10 0,4 0,16", (3.6, 3, 1.6), "#141414") + circle(0, -12, 2.4, "#141414") + st("-1,-13 -8,-24", "#141414", .6) + st("1,-13 8,-24", "#141414", .6)


# ---- plates

@ar("Game and Fish Monarch Butterfly")
def monarch(k):
    k.face = k.lin([(0, "#f6f7d2"), (.6, "#e8f2b8"), (1, "#bcd88a")], x2=1, y2=1)
    leaves = foliage(0, 80, 110, 150, 46, ("#5c9a3c", "#7ab24a", "#3f7a2c"), 2, 12, 4, -80)
    blooms = "".join(circle(x + 4 * math.cos(i), y + 4 * math.sin(i), 2.2, c) for x, y in ((16, 108), (40, 116), (66, 112), (90, 124), (28, 132), (8, 128), (58, 134))
                     for i, c in zip(range(7), ("#f07a1a", "#e85a10", "#f8a030", "#f07a1a", "#e0401a", "#f8a030", "#f07a1a")))
    P(k, leaves, blooms, g(_wings("#f08a1a", "#e8781a", "#141414"), 50, 46, 1.15, rotate=-18))
    gf(k, "AGFC", tag="#ffffff")
    yr(k, "2021")


@ar("Game and Fish Red Cardinal")
def red_cardinal(k):
    k.face = "#ffffff"
    dogwood = "".join(g("".join(ellipse(0, -5, 3.4, 5, "#f8f8f4", rotate=a) .replace("<ellipse", f'<ellipse transform="rotate({a})"', 1)
                                for a in (0, 90, 180, 270)) + circle(0, 0, 1.6, "#8a9a3a"), x, y) for x, y in ((14, 20), (34, 14), (54, 26), (10, 46), (70, 12)))
    P(k, foliage(0, 6, 90, 60, 30, ("#7aa85a", "#5a8a3a"), 4, 10, 4, -20), dogwood,
      taper("0,120 30,108 70,96 96,90", (6, 5, 3), "#5a3a22"),
      taper("40,104 48,124 54,142", (8, 11, 8), "#a81a1e"),
      sh("28,70 36,58 46,52 56,58 58,74 54,92 46,106 38,108 32,96 28,82", "#d0201e"),
      sh("40,64 54,62 56,80 48,98 40,92", "#a01418"),
      sh("34,60 32,46 40,36! 42,48 50,54", "#d0201e"), sh("26,60 32,56 36,64 30,68", "#141414"),
      sh("20,61 28,58 30,64 22,64", "#f08a3a"), circle(34, 60, 1.4, "#ffffff"), st("40,108 38,114 44,114", "#6a4a3a", 1.2))
    gf(k)


@ar("Game and Fish Black Bear")
def black_bear(k):
    k.face = k.lin([(0, "#dfeee6"), (.5, "#b8d6b0"), (1, "#6a9a52")])
    P(k, path("M140 90L170 70L200 80L240 60L280 74L300 66V110H140Z", "#8ab0a0", .7),
      foliage(150, 0, 300, 60, 70, ("#5a8a4a", "#7aa85a", "#3a6a3a"), 5, 10, 4, -90),
      "".join(taper(f"{x},120 {x + 2},40 {x},0", (8, 6, 4), "#6a5a4a") for x in (176, 296)),
      path("M0 118C80 112 180 114 300 110V150H0Z", "#4a7a3a"),
      g(_bear(k), 228, 42, 1.0), g(_bear(k), 186, 104, .44),
      "".join(flower(x, y, 5, c, "#3a2a10") for x, y, c in ((176, 142, "#f0c020"), (216, 146, "#c060c0"), (12, 140, "#f0c020"), (290, 146, "#f0c020"))))
    natural(k, "AA01", 95)


@ar("Game and Fish Black Lab")
def black_lab(k):
    k.face = k.lin([(0, "#e8eef4"), (.55, "#d8e2ea"), (1, "#c8b07a")])
    P(k, path("M0 92C60 86 120 92 180 90V110H0Z", "#9ab4c6"), path("M0 100H180V108H0Z", "#c8d8e4", .6),
      blades(140, 300, 150, 64, 70, "#c8a050", 3, 2.6, .3), blades(0, 160, 150, 36, 40, "#b08a40", 4, 2.4, .3))
    lab = (sh("214,110 220,86 236,76 262,78 280,96 288,130 290,150 220,150", "#16161a") +
           taper("228,120 226,138 230,150", (12, 10, 10), "#16161a") +
           sh("228,62 236,44 254,38 270,44 276,58 268,74 252,80 238,78", "#1a1a1e") +
           sh("208,62 214,54 232,52 238,60 232,70 214,70", "#1a1a1e") + ellipse(208, 60, 4, 3.2, "#050505") +
           sh("254,42 268,44 276,62 268,82 262,66 256,50", "#0e0e12") + circle(234, 52, 1.6, "#5a3a1a") + circle(233.6, 51.6, .5, "#ffffff") +
           st("238,76 248,80 262,80", "#b8402a", 3.2) + st("214,68 224,70", "#2a2a2e", 1) + st("240,46 254,44", "#3a3a40", 1.2, opacity=.7))
    P(k, lab, blades(200, 300, 150, 22, 30, "#d8b060", 6, 2.4, .3))
    natural(k, "AAA", 118, stack="GF")


@ar("Game and Fish Butterfly")
def butterfly(k):
    k.face = k.lin([(0, "#c8dcb0"), (.5, "#9ab87a"), (1, "#5a8a3a")])
    P(k, foliage(0, 80, 300, 150, 80, ("#4a7a3a", "#6a9a4a", "#3a5a2a"), 6, 14, 4, -90),
      "".join(flower(x, y, r, c, "#4a2a10", 10) for x, y, r, c in ((14, 118, 9, "#f0c020"), (64, 128, 7, "#c060a0"), (200, 132, 9, "#c060a0"),
                                                                    (240, 124, 8, "#c070b0"), (280, 136, 9, "#f0c020"), (110, 140, 7, "#f0c020"))),
      g(_wings("#18161c", "#18161c", "#2a2a30", "#e8702a", "#4ab0e8", "#3a3a48"), 214, 82, 1.0, rotate=-12),
      g(_wings("#f09030", "#e8802a", "#3a2010", "#3a2010"), 272, 40, .6, rotate=20))
    natural(k, "AA01", 95)


@ar("Game and Fish Deer (Design 2)")
def deer_design2(k):
    k.face = k.lin([(0, "#e8dcc4"), (.5, "#dcc49a"), (1, "#c8a870")])
    P(k, foliage(0, 0, 300, 60, 90, ("#d8902a", "#c86a20", "#a8b05a", "#e8b040"), 7, 12, 5, -90),
      "".join(taper(f"{x},110 {x + 3},50 {x},0", (5, 4, 3), "#8a7a6a") for x in (20, 150, 186, 292)),
      blades(0, 300, 150, 40, 90, "#d8b878", 8, 2.6, .3), g(_buck(k), 200, 4, 1.0), blades(190, 300, 150, 16, 30, "#e0c890", 9, 2.4, .3))
    natural(k, "AAA", 118, stack="GF")


@ar("Game and Fish Deer (Design 1)")
def deer_design1(k):
    k.face = "#8a9e90"
    P(k, path("M0 0H140C120 10 90 8 70 20C50 30 30 24 0 36Z", "#e8701a"), path("M0 36C30 24 50 30 70 20L80 26C50 40 30 36 0 48Z", "#2a6a4a"),
      path("M196 0H300V150H210C236 120 200 100 226 70C236 50 206 30 196 0Z", "#1f5a3a"),
      foliage(210, 0, 300, 140, 60, ("#3a8a4a", "#2a6a3a", "#5aa05a"), 9, 12, 4, -90),
      g(_buck(k, "#a8642a", "#ffffff", "#2a1a0a", "#f4ecd8", flat=True), 196, 4, 1.0))
    natural(k, "TW01", 95, head="#1f8a5a")


@ar("Game and Fish Eagle")
def eagle(k):
    k.face = k.lin([(0, "#bcdcf2"), (.6, "#e2eef6"), (1, "#c8dcd0")])
    P(k, path("M0 98L40 84L90 92L140 80L190 90L240 82L300 92V110H0Z", "#7a9a8a"), path("M0 106H300V120H0Z", "#6aa0c8"),
      path("M0 112C60 108 120 116 200 110L300 114V124H0Z", "#9ac0d8"), foliage(0, 96, 300, 112, 40, ("#4a6a4a", "#6a8a5a"), 10, 6, 3, -90), _eagle(k))
    natural(k, "AAA", 118, stack="GH")


@ar("Game and Fish Elk")
def elk(k):
    k.face = k.lin([(0, "#e8dcc0"), (.5, "#d8c49a"), (1, "#b8985a")])
    P(k, foliage(0, 30, 300, 100, 60, ("#c8b080", "#b09a60", "#d8c8a0"), 11, 14, 5, -90), blades(0, 300, 150, 30, 80, "#c8a060", 12, 2.6, .3))
    hide, dark = "#b88a58", "#4a3220"
    body = "226,84 244,76 276,74 300,78 300,126 240,128 228,116"
    elk = (taper("250,120 250,138 252,150", (8, 6, 5), "#6a4a2a") + taper("292,118 294,138 292,150", (8, 6, 5), "#6a4a2a") +
           sh(body, hide) + sh("280,76 300,78 300,124 284,122", "#e0c498") +
           taper("236,122 234,140 236,150", (9, 6, 5), "#7a5432") + taper("278,124 280,140 278,150", (9, 6, 5), "#7a5432") +
           sh("244,80 232,74 220,70 210,74 212,88 222,104 240,108", dark) +
           sh("196,74 204,66 218,64 224,70 220,80 208,84 198,82", "#7a5432") + ellipse(197, 78, 3, 2.4, "#1a1008") + circle(210, 70, 1.4, "#1a1008") +
           sh("220,66 232,58 228,70", "#7a5432"))
    for beam, tines in (("216,64 222,46 236,30 256,18 278,12", ((222, 48, 206, 38), (234, 32, 224, 18), (254, 20, 250, 6), (272, 14, 276, 2))),
                        ("220,66 232,48 248,32 268,22 292,16", ((232, 48, 224, 34), (246, 34, 242, 20), (266, 24, 266, 10)))):
        elk += st(beam, "#5a4630", 4.4) + "".join(st(f"{a},{b} {c},{d}", "#5a4630", 3.4) for a, b, c, d in tines)
        elk += st(beam, "#f2ead6", 2.6) + "".join(st(f"{a},{b} {c},{d}", "#f2ead6", 1.8) for a, b, c, d in tines)
    P(k, elk)
    natural(k, "AA01", 95)


@ar("Game and Fish Hummingbird")
def hummingbird(k):
    k.face = k.lin([(0, "#7ab4e0"), (.7, "#b8d8f0"), (1, "#d8ecf4")])
    stems = "".join(st(f"{x},150 {x + 4},{y + 10} {x},{y}", "#3a7a3a", 1.6) for x, y in ((10, 110), (24, 100), (40, 112), (60, 104), (84, 118), (108, 112)))
    blooms = "".join(flower(x, y, 6, c, "#f0c020", 5) for x, y, c in ((10, 110, "#e8304a"), (24, 100, "#f0a020"), (40, 112, "#e8304a"), (60, 104, "#d82a3a"),
                                                                      (84, 118, "#f0a020"), (108, 112, "#e8304a"), (286, 140, "#e8304a"), (150, 134, "#f0a020")))
    bird = (sh("40,40 22,4 34,0 50,30", "#8a9aa0", opacity=.85) + sh("44,40 60,2 70,6 54,40", "#aab8bc", opacity=.9) +
            sh("10,46 24,40 44,38 62,44 66,52 52,56 30,54", "#2a8a4a") + sh("20,48 40,48 56,52 40,56", "#f2f2ea") +
            sh("8,44 16,40 22,46 16,50", "#c8102a") + circle(10, 40, 5, "#1f6a3a") + circle(9, 38.6, 1.1, "#141414") +
            st("5,40 -24,36", "#141414", 1.2) + sh("62,46 78,42 74,50 64,52", "#1a4a2a"))
    P(k, stems, blooms, foliage(0, 120, 300, 150, 40, ("#3a7a3a", "#5a9a4a"), 13, 10, 4, -90), g(bird, 222, 20, 1.5))
    natural(k, "EN84", 95)


@ar("Game and Fish Largemouth Bass")
def largemouth_bass(k):
    k.face = k.lin([(0, "#d8ecdc"), (1, "#a8d4b8")])
    reeds = "".join(taper(f"{x},150 {x - 6},90 {x - 18},{20 + (x % 30)}", (3, 2, .6), "#4a8a3a") for x in range(240, 300, 6))
    tails = "".join(ellipse(x, y, 2.6, 9, "#6a3a1a") for x, y in ((250, 40), (270, 30), (290, 46)))
    mark = sh("20,16 50,20 70,16 96,20 110,22 96,26 70,24 50,26 20,24", "#2a3a1a", opacity=.75) + foliage(20, 4, 110, 18, 30, ("#3a4a20",), 14, 6, 2, 0)
    bass = _fish(k, "#4a6a2a", "#f0ecc8", "#7a8a4a", mark, mouth=True)
    P(k, reeds, tails, path("M150 122C190 116 240 120 300 118V150H150Z", "#8ac8b8", .6),
      "".join(circle(200 + 8 * math.cos(i), 118 + 4 * math.sin(i * 2), 2 + i % 3, "none", stroke="#ffffff", sw=.8) for i in range(8)),
      g(bass, 196, 150, .92, rotate=-90),
      "".join(flower(x, y, 5, "#ffffff", "#f0c020", 6) for x, y in ((180, 140), (290, 142))))
    natural(k, "GS63", 95)


@ar("Game and Fish Mallard Duck")
def mallard(k):
    k.face = k.lin([(0, "#8ac0e8"), (.6, "#c8e0f0"), (1, "#e8e0c8")])
    trees = "".join(taper(f"{x},120 {x + 2},60 {x - 2},10", (6, 3, 1.4), "#5a4a3a") + foliage(x - 14, 8, x + 14, 60, 14, ("#c88a3a", "#a86a2a", "#7a8a4a"), x, 8, 3, -90)
                    for x in (200, 236, 262, 290))
    P(k, trees, path("M0 112C100 106 200 112 300 108V124H0Z", "#c8a860"), path("M0 120H300V150H0Z", "#9ab4c0"))
    P(k, g(_duck(k, "#1f7a3a", "#7a3a20", "#cfcfd0", "#8a7a6a", "#3a4ab8"), 186, 48, 1.1))
    natural(k, "NZ01", 95)


@ar("Game and Fish Rainbow Trout")
def rainbow_trout(k):
    k.face = k.lin([(0, "#eef4f4"), (1, "#c8dce0")])
    mark = sh("14,20 50,18 90,18 120,22 90,28 50,28 14,26", "#e8708a", opacity=.85)
    dots = "".join(circle(20 + (i * 37) % 96, 4 + (i * 13) % 30, .9, "#2a2a20") for i in range(40))
    trout = _fish(k, "#7a8a5a", "#eef0ea", "#c8b8a0", mark, mouth=True, spots_=dots)
    P(k, path("M140 120C180 110 240 116 300 112V150H140Z", "#a8c8d8", .7),
      "".join(st(f"{x},{y} {x + 10},{y - 6} {x + 18},{y}", "#ffffff", 1.2) for x, y in ((180, 120), (220, 112), (260, 118))),
      g(trout, 292, 140, .92, sy=-.92, rotate=-135))
    natural(k, "TW01", 95)


@ar("Game and Fish Red Fox")
def red_fox(k):
    k.face = "#ffffff"
    o, dk = "#d0601e", "#2a1a10"
    fox = (taper("66,98 82,96 96,86 100,72", (10, 16, 14, 8), "#c8561a") + circle(100, 70, 4.6, "#f6f2ea") +
           sh("24,84 34,72 54,68 72,74 80,88 74,100 44,102 28,98", o) + sh("22,86 30,80 36,94 28,100", "#f6f2ea") +
           taper("34,98 30,108", (5, 4), dk) + taper("70,98 72,108", (5, 4), dk) +
           sh("10,68 16,58 28,54 38,58 40,68 32,76 20,76", o) + sh("10,68 2,72! 12,76 20,76", "#f6f2ea") + circle(3, 71.6, 1.6, dk) +
           sh("20,56 18,42! 28,54", o, stroke=dk, sw=1) + sh("30,54 36,42! 38,58", o, stroke=dk, sw=1) + circle(20, 62, 1.4, dk) + st("16,64 12,66", dk, .7))
    P(k, path("M0 0H100V150H0Z", k.lin([(0, "#3a6a3a"), (1, "#1f4a2a")])), foliage(0, 0, 100, 80, 70, ("#4a8a3a", "#2a6a2a", "#7aa84a"), 15, 10, 4, -90),
      taper("0,112 50,106 104,110", (14, 12, 10), "#6a4a2a"), foliage(0, 116, 100, 150, 30, ("#3a6a2a", "#5a8a3a"), 16, 10, 4, -90), fox)
    gf(k)


@ar("Game and Fish Smallmouth Bass")
def smallmouth_bass(k):
    k.face = k.lin([(0, "#f2f2ee"), (1, "#dcdcd4")])
    bars = "".join(sh(f"{x},4 {x + 6},4 {x + 4},38 {x - 2},38", "#5a4a1a", opacity=.6) for x in range(30, 106, 12))
    bass = _fish(k, "#8a7a3a", "#e8dcb0", "#9a8a4a", bars)
    P(k, foliage(0, 100, 110, 150, 24, ("#8a9a6a", "#6a7a4a"), 17, 10, 3, -90), g(bass, 106, 46, -.8, sy=.8, rotate=8))
    gf(k)


@ar("Game and Fish Squirrel")
def squirrel(k):
    k.face = "#ffffff"
    sq = (taper("54,96 72,84 78,60 70,36 58,24 50,30", (16, 24, 24, 18, 10), "#a06a3a") +
          sh("22,64 26,48 38,42 52,50 56,70 50,92 34,96 22,86", "#8a5a30") + sh("28,72 40,64 48,76 44,92 30,90", "#e8dcc4") +
          sh("12,42 16,30 30,26 38,34 36,46 22,50", "#8a5a30") + sh("26,28 28,18! 32,28", "#8a5a30") +
          circle(22, 36, 1.6, "#141414") + ellipse(12, 42, 2, 1.6, "#2a1a10") + ellipse(24, 56, 6, 5, "#7a4a1a") + st("20,58 30,54", "#6a3a10", 1.4) +
          taper("26,92 18,100 10,102", (6, 5, 3), "#8a5a30"))
    P(k, taper("0,110 50,104 108,96", (10, 8, 5), "#5a3a22"), foliage(0, 0, 100, 40, 40, ("#c8501e", "#e8902a", "#a8301a", "#7a9a3a"), 18, 10, 5, -90),
      foliage(60, 80, 110, 110, 14, ("#c8501e", "#e8902a"), 19, 9, 4, -90), g(sq, 8, 20, 1.0))
    gf(k)


@ar("Game and Fish Wild Turkey")
def wild_turkey(k):
    k.face = "#d8ccb0"
    body = "236,80 244,64 262,58 284,66 294,84 290,106 274,118 252,118 238,104"
    turkey = (sh("280,78 298,94 300,132 284,128 286,110", "#3a2a1a") + rays("286,84 286,110", "298,96 296,128", 7, "#c8a878", 1.2) +
              taper("256,114 254,134 252,146", (3.4, 2.6, 2), "#c88a7a") + taper("272,114 274,134 276,146", (3.4, 2.6, 2), "#c88a7a") +
              st("252,146 246,148", "#c88a7a", 1.6) + st("276,146 270,148", "#c88a7a", 1.6) +
              sh(body, "#5a4630") + clip(k, body, foliage(236, 58, 294, 118, 90, ("#8a6a3a", "#2a1e14", "#6a7a3a", "#a8844a"), 34, 7, 3, 80)) +
              sh("250,82 270,78 288,90 282,106 256,100", "#4a3a26") + rays("256,88 266,90 278,96", "258,98 270,102 282,104", 8, "#e8e0d0", 1) +
              st("244,84 240,100", "#141414", 1.8) +
              taper("244,70 238,54 236,42", (10, 6, 5), "#c86a7a") + ellipse(234, 38, 5.4, 4.6, "#a8c0e0") + sh("230,36 223,38! 230,41", "#c8a070") +
              st("236,42 234,54", "#c82a2a", 2.6) + st("232,34 228,46", "#c82a2a", 1.4) + circle(233, 36.6, .9, "#141414"))
    P(k, path("M180 0H300V120H190C220 90 170 60 180 0Z", "#3a8a4a"), foliage(176, 0, 300, 110, 70, ("#4a9a4a", "#2a6a3a", "#7ab85a"), 20, 12, 4, -90),
      path("M0 118C100 110 200 114 300 112V150H0Z", "#5a9a6a"), turkey)
    natural(k, "LT62", 95)


@ar("Game and Fish Pintail Duck")
def pintail(k):
    k.face = k.lin([(0, "#e4eef0"), (.6, "#d0e0dc"), (1, "#a8c4b0")])
    P(k, path("M0 96C80 90 200 96 300 92V108H0Z", "#9ab0a0"), blades(0, 120, 150, 44, 50, "#7a9a5a", 21, 2.4, .3),
      path("M0 106H300V112H0Z", "#c8dce0", .7),
      g(_duck(k, "#6a4a2a", "#f4f2ea", "#d4d4d4", "#8a8a8a", "#2a6a4a", "#5a6a7a", tail="100,54 130,52! 106,60", stripe=True), 8, 46, .78))
    gf(k, "AGFC")


@ar("Game and Fish Black Bear (2023)")
def black_bear_2023(k):
    k.face = k.lin([(0, "#e8f2e0"), (1, "#c0dca8")])
    head = (sh("4,40 18,16 44,8 70,14 90,36 96,70 88,100 70,120 40,124 18,112 4,90", "#141218") +
            sh("12,22 6,6 22,4 28,16", "#141218") + sh("70,14 80,2 92,10 86,24", "#141218") +
            clip(k, "4,40 18,16 44,8 70,14 90,36 96,70 88,100 70,120 40,124 18,112 4,90", foliage(4, 8, 96, 124, 120, ("#2a2630", "#08060a"), 22, 7, 1.6, 90)) +
            sh("34,74 44,64 60,64 70,76 66,96 52,104 40,100 32,88", "#a8845a") + ellipse(52, 76, 8, 5.4, "#0a0808") +
            circle(34, 56, 2.6, "#3a2410") + circle(68, 56, 2.6, "#3a2410") + circle(33.4, 55.4, .7, "#ffffff") + circle(67.4, 55.4, .7, "#ffffff") +
            st("44,92 52,94 60,92", "#3a2a1a", 1.2))
    P(k, foliage(0, 0, 110, 150, 60, ("#c8501e", "#e8902a", "#d8b02a", "#7a9a3a"), 23, 10, 5, -90), g(head, 4, 26, 1.0),
      foliage(0, 120, 300, 150, 50, ("#7aa84a", "#5a8a3a", "#e8902a"), 24, 10, 4, -90))
    gf(k, "AGFC", tag="#e0a020")
    yr(k, "2023")


@ar("Game and Fish Brown Trout (2025)")
def brown_trout(k):
    k.face = k.lin([(0, "#8ab8a0"), (.5, "#6a9a80"), (1, "#3a6a50")])
    dots = "".join(circle(20 + (i * 37) % 96, 6 + (i * 13) % 28, 1.3, ("#2a1a10", "#c8301a")[i % 4 == 0]) for i in range(46))
    trout = _fish(k, "#8a6a2a", "#f0d890", "#c8a050", "", spots_=dots)
    P(k, "".join(path(f"M{x} 0L{x + 30} 0L{x - 20} 150L{x - 50} 150Z", "#ffffff", .06) for x in range(20, 320, 70)),
      pebbles(0, 120, 300, 150, 40, 9, ("#8a8a6a", "#6a6a4a", "#a8a080"), 25) if "pebbles" in globals() else "",
      g(trout, 10, 46, .84, rotate=20))
    gf(k, "AGFC", head="#1f5a3a", tag="#e8c040")
    yr(k, "2025")


@ar("Game and Fish American Alligator (2027)")
def alligator(k):
    k.face = k.lin([(0, "#a8b07a"), (.5, "#8a9a5a"), (1, "#5a6a3a")])
    hide, scute = "#3e4230", "#1e2016"
    gator = "0,94 20,86 56,82 88,84 104,80 116,82 124,86 144,88 149,93 143,97 112,99 80,102 40,104 10,102"
    beast = (taper("26,100 18,112 12,116", (8, 7, 6), hide) + taper("80,100 88,110 94,114", (8, 7, 6), hide) + sh(gator, hide, stroke="#141610", sw=.9) +
             clip(k, gator, "".join(sh(f"{x},83 {x + 5},80 {x + 6},87 {x},88", scute) for x in range(4, 100, 7)),
                  sh("0,100 150,95 150,106 0,106", "#7a7c58"), st("4,92 100,88", "#5a5e44", 1.2)) +
             sh("108,82 114,76 120,80 118,85", hide, stroke="#141610", sw=.6) + circle(114.6, 80, 2.2, "#d8c040") + ellipse(114.6, 80, .7, 1.8, "#141414") +
             circle(144, 89, 1.2, "#141414") + st("112,93 147,93", "#141610", 1.1) +
             "".join(st(f"{x},92 {x + .5},95.4", "#f4eed6", .9) for x in range(116, 146, 3)) + "".join(st(f"{x},94 {x + .4},91", "#f4eed6", .8) for x in range(118, 144, 4)))
    P(k, "".join(taper(f"{x},120 {x + 4},50 {x},0", (14, 6, 4), "#5a4a32") for x in (14, 70, 250, 292)),
      foliage(0, 0, 300, 40, 50, ("#7a8a3a", "#5a6a2a", "#a8a04a"), 26, 12, 4, -90),
      path("M0 106H300V150H0Z", "#5a7a62"), path("M0 106H300V112H0Z", "#8aa88a", .7),
      "".join(st(f"{x},{y} {x + 14},{y}", "#a8c0a0", 1, opacity=.6) for x, y in ((20, 130), (160, 124), (220, 140), (80, 144))),
      g(beast, -16, -62, .8, 1.5),
      flower(150, 132, 6, "#ffffff", "#f0c020", 8), flower(240, 136, 6, "#ffffff", "#f0c020", 8))
    gf(k, "AGFC", head="#c8a040", ink="#f4f0e4", tag="#e8c040")
    yr(k, "2027")


@ar("Ducks Unlimited (Design 2)")
def ducks_unlimited_2(k):
    k.face = k.lin([(0, "#f4dcc8"), (.5, "#f0e4d0"), (1, "#c8b890")])
    P(k, path("M0 96C80 90 200 94 300 90V108H0Z", "#c8b8a0"), blades(0, 300, 150, 40, 100, "#b8a070", 27, 2.4, .3),
      g(_duck(k, "#1f7a3a", "#7a3a20", "#cfcfd0", "#8a7a6a", "#3a4ab8"), 12, 50, .9))
    k.head("Arkansas", 42, 40, "#1f4a8a", "'Times New Roman',serif", "900", -1.4, fit=None)
    k.serial(190, 113, 76, "#9a1a3a", chars="1AJJA", sx=.62, ls=1)
    k.tag("DUCKS UNLIMITED", 137, 15, "#2a2a2a", "Georgia,serif", "400", 1, fit=150)
