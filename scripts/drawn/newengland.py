"""Helpers and animals shared by the northeastern states' modules (ct, de, dc,
ma, me, nh, ri, vt): clipping, fitting a drawing into a box, smooth curves, a
state's outline, small stacked lettering and split plate numbers."""

import dies
from al_college import sm
from build_plate_svgs import STATE_SHAPES
from kit import SANS, circle, g, line, path, rect
from lettering import lab

INK, WHITE = "#17171b", "#ffffff"

# outlines build_plate_svgs doesn't have: (width, height, path)
SHAPES = {
    **STATE_SHAPES,
    "Maine": (100, 150, "M4 92L10 84L8 76L14 66L12 54L16 44L15 34L22 22L26 6L32 10L38 4L46 1L56 6L62 28L68 52L78 56L77 66L84 70L92 72L99 80L94 86L88 87L85 92L78 92L74 98L68 95L64 100L58 98L56 106L50 104L49 112L43 110L40 118L34 119L30 126L24 130L20 142L14 149L10 142L8 124Z"),
    "New Hampshire": (62, 124, "M34 2L40 6L42 22L44 46L48 80L52 96L60 104L56 112L46 114L42 120L4 122L6 108L4 96L10 84L10 70L16 58L18 46L26 38L28 26L24 14L28 4Z"),
    "Vermont": (74, 124, "M4 4L72 2L70 14L72 24L66 36L62 50L56 58L54 70L50 82L48 96L46 108L48 120L18 122L14 90L12 66L8 58L10 44L4 32L6 18Z"),
}


def clip(k, body, d):
    k._n += 1
    i = k.id(f"c{k._n}")
    k.defs.append(f'<clipPath id="{i}"><path d="{d}"/></clipPath>')
    return f'<g clip-path="url(#{i})">{body}</g>'


def blob(pts, fill, **kw):
    """A smooth closed shape through plain (x, y) points."""
    return path(sm([(*p, False) for p in pts]), fill, **kw)


def pen(pts, c, sw=1, **kw):
    return path(sm([(*p, False) for p in pts], close=False), "none", stroke=c, sw=sw, cap="round", join="round", **kw)


def put(body, box, cx, cy, w=None, h=None, **kw):
    """A drawing whose local box is (x, y, w, h), scaled to `w` or `h` and centred at (cx, cy)."""
    s = w / box[2] if w else h / box[3]
    return g(body, round(cx - (box[0] + box[2] / 2) * s, 2), round(cy - (box[1] + box[3] / 2) * s, 2), round(s, 4), **kw)


def shape(name, cx, cy, w, fill, **kw):
    """A state's outline, w wide, centred."""
    bw, bh, d = SHAPES[name]
    s = w / bw
    return g(path(d, fill, **kw), round(cx - w / 2, 2), round(cy - bh * s / 2, 2), round(s, 4))


def lines(x, rows, fill="#1b2356", family=SANS, weight="700", **kw):
    """Small stacked lines of lettering: (text, y, size, width)."""
    return "".join(lab(x, y, b, s, fill, w, family, weight, **kw) for b, y, s, w in rows)


def stack(k, letters, x, y0, y1, w, s, fill, ratio=.8, gap=None):
    """Plate-die letters one above the other, w wide, filling y0 to y1."""
    n = len(letters)
    gap = gap or (y1 - y0) * (1 - ratio) / max(1, n - 1)
    h = (y1 - y0 - gap * (n - 1)) / n
    k.over("".join(dies.run(c, round(x - (w * 1.16 if c in "MW" else w) / 2, 2), round(y0 + i * (h + gap), 2), round(w * 1.16 if c in "MW" else w, 2), round(h, 2), s, w, fill) for i, c in enumerate(letters)))


def split(k, a, b, x0, x1, y, h, s, fill, dot=None, lift=None, share=.445, ratio=.84):
    """Two runs of dies with a dot (radius `dot`) between them; `lift` is an embossed edge colour."""
    w = (x1 - x0) * share
    for dx, c in ((-.9, lift), (0, fill)) if lift else ((0, fill),):
        o = dies.fit(a, x0, x0 + w, y, h, s, c, ratio) + dies.fit(b, x1 - w * len(b) / len(a), x1, y, h, s, c, ratio)
        if dot:
            o += circle(round((x0 + w + x1 - w * len(b) / len(a)) / 2, 1), y + h / 2, dot, c)
        k.over(g(o, dx, dx, opacity=.75) if dx else o)


def moose(c="#7a4628", dk="#2e160a", hi="#a8703f", antler="#e2b070"):
    """A bull moose from the side, facing right; its box is (3, 6, 82, 80)."""
    o = path("M44 54L43 70L42 82H47L48 68L54 52ZM10 56L16 68L14 82H18L21 68L26 60Z", "#4a2412", stroke=dk, sw=.7)
    o += path("M5 37C10 31 20 32 28 34C33 29 42 27 50 29C54 28 60 27 64 29C69 32 71 37 74 41C77 44 76 48 71 48C67 48 65 46 62 46C60 49 60 53 59 57C57 54 57 51 56 50C53 56 48 59 43 61C41 68 38 74 34 85H28C30 74 31 68 30 62C24 63 18 62 14 60C12 66 12 74 9 85H4C6 74 6 64 4 54C3 48 3 42 5 37Z", c, stroke=dk, sw=.9, join="round")
    o += path("M9 38C16 36 24 38 30 40M34 35C40 33 46 35 50 40M12 44C16 46 18 50 17 55M36 42C40 46 40 52 37 58M26 42C28 46 28 50 26 54", "none", stroke=hi, sw=1.4, cap="round", opacity=.75) + path("M5 48C10 60 22 60 34 60", "none", stroke="#4a2412", sw=1.6, opacity=.5)
    o += path("M60 30C54 28 48 24 44 19C41 17 38 14 37 10L42 13L42 9L47 14L48 9L51 15L54 13C56 18 59 22 62 27Z", antler, stroke=dk, sw=.8, join="round")
    o += path("M64 29C64 24 63 20 60 16L64 17L62 11L67 15L68 9L71 15L75 11L76 17L81 14L80 19L85 18C83 23 77 27 70 28Z", antler, stroke=dk, sw=.8, join="round") + path("M46 17L56 25M66 25L72 18M70 26L79 20", "none", stroke="#8a5a2a", sw=.8)
    return o + path("M58 28L52 30L57 33Z", c, stroke=dk, sw=.7) + circle(66, 34, 1, dk) + path("M74 42L72 44M66 45L71 45.6", "none", stroke=dk, sw=.8)


def loon_swimming():
    """A common loon on the water, facing right; its box is (0, 0, 74, 50)."""
    d, w = "#1c2422", "#eef0ee"
    o = path("M4 30C1 34 0 40 3 45C14 50 44 50 60 45L72 38C62 36 50 32 40 30C32 28 26 30 22 30L20 24C16 24 8 26 4 30Z", "#4a4644", stroke=d, sw=.7)
    o += path("M4 30C1 34 0 40 3 45C10 48 22 48 28 46C26 40 26 34 22 30L20 26C14 26 8 27 4 30Z", w) + path("M22 32C34 28 50 32 72 38L60 45C46 48 34 47 28 45C26 40 25 35 22 32Z", d)
    o += "".join(rect(28 + i * 4 + (r % 2) * 2, 33 + r * 3 + i * .5, 2, 1.4, w) for r in range(4) for i in range(8 - r))
    o += path("M6 24C5 12 10 1 22 0C31 0 36 5 38 11L54 14L39 17C34 20 28 19 24 21L23 30L8 30Z", d) + path("M9 8C13 1 20 -.6 26 1C31 2 35 5 37 9C28 6 18 5 9 8Z", "#1f7a50") + path("M38 11L54 14L39 17L36 14Z", "#2c2a2c") + circle(29, 9, 1.4, "#c8322c")
    return o + path("M8 22L23 21L23 26L8 27Z", "#5a5654") + "".join(line(10 + i * 3, 22, 10 + i * 3, 26.4, w, .9) for i in range(5))


def loon_bust():
    """A loon's head and folded wings, facing right; its box is (0, 0, 76, 78)."""
    d = "#10141c"
    o = path("M1 78V46C4 44 8 42 11 40C8 28 8 14 14 6C22 -2 38 0 43 8C46 10 52 12 70 17L69 19L46 21C40 24 36 28 37 36C48 38 58 44 62 54C64 62 63 72 63 78Z", d, stroke="#f2f4f4", sw=2.6, join="round")
    o += path("M14 6C22 -2 38 0 43 8L36 22C28 26 20 24 12 30C8 20 10 12 14 6Z", "#1d2f6a", opacity=.55) + path("M12 78L4 54L14 50H40L38 78Z", "#c9ccca") + path("M42 9C48 12 56 14 70 17L46 21L36 19Z", "#6d98a4") + path("M38 17.6L68 17.6", "none", stroke=d, sw=.8) + circle(33.6, 12.6, 2.4, "#d8302c") + circle(33.6, 12.6, 1, d)
    o += "".join(line(11 + i * 2.6, 39 + i * .3, 11.6 + i * 2.6, 45 + i * .3, "#eef0ee", 1.1) for i in range(10)) + "".join(path(f"M{40 + i * 1.6} {44 + i * 5}Q{50 + i * .6} {47 + i * 5} {60} {54 + i * 4.4}", "none", stroke="#e4e8e8", sw=.9) for i in range(6))
    return o + "".join(path(f"M{3 + i * 1.4} {54 + i * 4}L{9 + i} {58 + i * 4.4}", "none", stroke="#e4e8e8", sw=.9) for i in range(5)) + "".join(path(f"M{16 + i * 5} 54L{14 + i * 5} 77", "none", stroke="#a6aaa8", sw=.8) for i in range(5))


def firs(x0, x1, base, lo, hi, c, step=5, seed=3):
    """A ragged row of spires from x0 to x1."""
    d, x, i = f"M{x0} {base}", x0, seed
    while x < x1:
        h = lo + (i * 37 % 11) / 10 * (hi - lo)
        d += f"L{x + step * .3:.1f} {base - h * .5:.1f}L{x + step * .2:.1f} {base - h * .5:.1f}L{x + step * .5:.1f} {base - h:.1f}L{x + step * .8:.1f} {base - h * .5:.1f}L{x + step * .7:.1f} {base - h * .5:.1f}L{x + step:.1f} {base}"
        x, i = x + step, i + 1
    return path(d + "Z", c)


def ribbon(c, dk, hi=None):
    """An awareness ribbon crossing low, its loop open; its box is (-19, -38, 38, 76)."""
    o = path("M-7 -38C-15 -32 -12 -18 -6 -8L11 37L19 30L4 -8C-3 -20 -5 -27 -1 -31Z", dk) + path("M-7 -38C0 -41 8 -40 11 -34C14 -26 8 -14 4 -6L-11 38L-19 31L-4 -9C2 -20 6 -28 2 -31C-1 -33 -4 -32 -5 -30Z", c)
    return o + (path("M5 -34C9 -27 4 -16 0 -7L-14 32", "none", stroke=hi, sw=1.6, opacity=.7) if hi else "")


# Plain sports gear, for the plates whose real picture is a team's mark.
def hockey(c=INK, blade="#c8963c", puck=INK):
    """Two crossed sticks over a puck; its box is (-30, -28, 60, 56)."""
    stick = path("M-24 -26L-19 -28L10 16L26 17C30 18 30 24 26 24H8C5 24 4 22 3 20Z", c) + path("M10 16L26 17C30 18 30 24 26 24H14Z", blade)
    return stick + g(stick, 0, 0, -1, 1) + path("M-9 -21V-16C-9 -12 9 -12 9 -16V-21Z", puck) + path("M-9 -21A9 3.4 0 1 1 9 -21A9 3.4 0 1 1 -9 -21Z", puck, stroke=WHITE, sw=.8)


def baseball(c="#c8242c"):
    """A stitched ball; its box is (-20, -20, 40, 40)."""
    o = circle(0, 0, 19, "#fbfaf6", stroke=c, sw=1.8)
    for f in (-1, 1):
        o += path(f"M{f * 14} -13Q{f * 3} 0 {f * 14} 13", "none", stroke=c, sw=1.4) + "".join(path(f"M{f * (11.6 - 3.4 * (1 - (y / 11) ** 2)):.1f} {y - 1.6:.1f}l{f * -3.4} {1.4 if y > 0 else -1.4}", "none", stroke=c, sw=1.1) for y in (-9, -5.4, -1.8, 1.8, 5.4, 9))
    return o


def basketball(c="#d8702c", seam=INK):
    """A ball with its seams; its box is (-20, -20, 40, 40)."""
    return circle(0, 0, 19, c, stroke=seam, sw=1.6) + path("M-19 0H19M0 -19V19M-13 -14Q-3 0 -13 14M13 -14Q3 0 13 14", "none", stroke=seam, sw=1.5)
