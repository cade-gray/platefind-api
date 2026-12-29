"""Drawing kit for specialty plates drawn one by one against the state's own
reference image (see scripts/drawn/README.md).

Every drawn plate is a function taking a Kit and returning nothing: it paints
layers onto the kit (k.add) and sets the header, serial and tagline. The kit
turns that into a spec for build_plate_svgs.build(), so drawn plates share the
standard plates' 300x150 frame, rim and id rules. Gradient and clip ids are
prefixed with the plate's slug, so plates rendered into one document never
collide.

Logos and trademarks are never traced. Team, school and charity plates keep
their colours, layout and lettering style, with a generic shape where the
logo sits.
"""

import hashlib
import math

SANS = "'Helvetica Neue',Helvetica,Arial,sans-serif"
CONDENSED = "'Arial Narrow','Helvetica Neue',Arial,sans-serif"
SERIF = "Georgia,'Times New Roman',serif"
OLDSERIF = "'Times New Roman',Times,Georgia,serif"
SCRIPT = "'Snell Roundhand','Apple Chancery','Segoe Script','Brush Script MT',cursive"
BRUSH = "'Brush Script MT','Segoe Script','Snell Roundhand',cursive"
SLAB = "Rockwell,'Roboto Slab','Courier New',Georgia,serif"
BLOCK = "Impact,'Arial Black','Helvetica Neue',Arial,sans-serif"

W, H = 300, 150


def esc(value):
    return (str(value).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
            .replace('"', "&quot;"))


def _attrs(**kw):
    out = []
    for key, value in kw.items():
        if value is None:
            continue
        out.append(f'{key.rstrip("_").replace("_", "-")}="{value}"')
    return " ".join(out)


def text(x, y, body, size, fill, weight="700", family=SANS, anchor="middle", ls=None, style=None,
         fit=None, opacity=None, stroke=None, sw=None, sx=None, rotate=None):
    """A line of text. `fit` squeezes it into that many units once it would
    run longer; `sx` scales it horizontally (narrow plate dies)."""
    est = len(str(body)) * size * (0.5 if family in (CONDENSED, BLOCK) else 0.6) + (ls or 0) * len(str(body))
    if sx:
        est *= sx
    length = None
    if fit and est > fit:
        length = fit / sx if sx else fit
    a = _attrs(x=x if not sx else f"{x / sx:.1f}", y=y, font_family=family, font_size=size,
               font_weight=weight, fill=fill, text_anchor=anchor, letter_spacing=ls, font_style=style,
               opacity=opacity, stroke=stroke, stroke_width=sw, paint_order="stroke" if stroke else None)
    if length:
        a += f' textLength="{length:.0f}" lengthAdjust="spacingAndGlyphs"'
    t = f"<text {a}>{esc(body)}</text>"
    if sx:
        t = f'<g transform="scale({sx} 1)">{t}</g>'
    if rotate:
        t = f'<g transform="rotate({rotate} {x} {y})">{t}</g>'
    return t


def rect(x, y, w, h, fill, rx=None, opacity=None, stroke=None, sw=None):
    return f"<rect {_attrs(x=x, y=y, width=w, height=h, rx=rx, fill=fill, opacity=opacity, stroke=stroke, stroke_width=sw)}/>"


def circle(cx, cy, r, fill, opacity=None, stroke=None, sw=None):
    return f"<circle {_attrs(cx=cx, cy=cy, r=r, fill=fill, opacity=opacity, stroke=stroke, stroke_width=sw)}/>"


def ellipse(cx, cy, rx, ry, fill, opacity=None, rotate=None):
    t = f' transform="rotate({rotate} {cx} {cy})"' if rotate else ""
    return f"<ellipse {_attrs(cx=cx, cy=cy, rx=rx, ry=ry, fill=fill, opacity=opacity)}{t}/>"


def path(d, fill, opacity=None, stroke=None, sw=None, cap=None, join=None):
    return (f"<path {_attrs(d=d, fill=fill, opacity=opacity, stroke=stroke, stroke_width=sw, stroke_linecap=cap, stroke_linejoin=join)}/>")


def line(x1, y1, x2, y2, stroke, sw=1, opacity=None, cap="round"):
    return f"<line {_attrs(x1=x1, y1=y1, x2=x2, y2=y2, stroke=stroke, stroke_width=sw, opacity=opacity, stroke_linecap=cap)}/>"


def poly(points, fill, opacity=None, stroke=None, sw=None):
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    return f"<polygon {_attrs(points=pts, fill=fill, opacity=opacity, stroke=stroke, stroke_width=sw)}/>"


def g(body, x=0, y=0, s=1, sy=None, rotate=None, opacity=None):
    tr = []
    if x or y:
        tr.append(f"translate({x} {y})")
    if rotate:
        tr.append(f"rotate({rotate})")
    if s != 1 or sy is not None:
        tr.append(f"scale({s} {sy if sy is not None else s})")
    t = f' transform="{" ".join(tr)}"' if tr else ""
    o = f' opacity="{opacity}"' if opacity is not None else ""
    return f"<g{t}{o}>{body}</g>"


def star(cx, cy, r, fill, inner=0.42, rot=-90, opacity=None, points=5, stroke=None, sw=None):
    pts = []
    for i in range(points * 2):
        ang = math.radians(rot + i * 180 / points)
        rr = r if i % 2 == 0 else r * inner
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    return poly(pts, fill, opacity, stroke, sw)


def tristar(cx, cy, r, ring, field, stars="#ffffff"):
    """Tennessee's flag device: a ring around three stars."""
    out = circle(cx, cy, r, field, stroke=ring, sw=r * 0.16)
    for a in (-90, 30, 150):
        x = cx + r * 0.42 * math.cos(math.radians(a))
        y = cy + r * 0.42 * math.sin(math.radians(a))
        out += star(x, y, r * 0.36, stars, rot=a + 180)
    return out


def hills(y, fill, amp=10, phase=0, opacity=None, waves=2.5):
    """A rolling ridge from the left edge to the right, floored at the plate's bottom."""
    pts = [f"M0 {H}"]
    for i in range(0, 61):
        x = i * 5
        yy = y + amp * math.sin((x / W) * math.pi * waves + phase)
        pts.append(f"L{x} {yy:.1f}")
    pts.append(f"L{W} {H} Z")
    return path(" ".join(pts), fill, opacity)


def ridge(points, fill, opacity=None, floor=H):
    pts = [(points[0][0], floor)] + list(points) + [(points[-1][0], floor)]
    return poly(pts, fill, opacity)


def mountains(y, fill, peaks, opacity=None):
    """A jagged range: peaks are (x, height above y)."""
    pts = [(0, y)]
    for x, h in peaks:
        pts.append((x, y - h))
    pts.append((W, y))
    return ridge(pts, fill, opacity)


def pine(cx, base, h, fill, opacity=None):
    w = h * 0.5
    pts = [(cx, base - h)]
    for i in range(1, 5):
        t = i / 4
        pts.append((cx + w * t * 0.5 + 1.5, base - h + h * t * 0.9))
        pts.append((cx + w * t * 0.3, base - h + h * t * 0.9))
    pts.append((cx + 1, base))
    pts.append((cx - 1, base))
    for i in range(4, 0, -1):
        t = i / 4
        pts.append((cx - w * t * 0.3, base - h + h * t * 0.9))
        pts.append((cx - w * t * 0.5 - 1.5, base - h + h * t * 0.9))
    return poly(pts, fill, opacity)


def decals(color="#8f9aa6", tl=True, tr=True, bl=False, br=True, top=10, bottom=118):
    """Registration-decal boxes in the corners, as printed on most plates."""
    out = ""
    style = dict(fill="none", stroke=color, sw=1.1, rx=3)
    if tl:
        out += rect(12, top, 24, 16, **style)
    if tr:
        out += rect(264, top, 24, 16, **style)
    if bl:
        out += rect(12, bottom, 24, 16, **style)
    if br:
        out += rect(264, bottom, 24, 16, **style)
    return out


REGISTRY = {}


def drawn(state, design):
    """Register a function as the drawing for one (state, design_name)."""
    def deco(fn):
        assert (state, design) not in REGISTRY, f"drawn twice: {state} / {design}"
        REGISTRY[(state, design)] = fn
        return fn
    return deco


def _hash(value):
    return int(hashlib.sha1(value.encode()).hexdigest(), 16)


class Kit:
    """Collects one plate's layers. Draw in back-to-front order."""

    def __init__(self, slug, state, design):
        self.slug, self.state, self.design = slug, state, design
        self.defs = []
        self.layers = []
        self.top = []
        self.face = "#f4f5f2"
        self.shape = None  # an outline path for a plate that isn't a rectangle (the NWT's bear)
        self._n = 0

    # ---------------------------------------------------------- paint
    def id(self, name):
        return f"{self.slug}-{name}"

    def lin(self, stops, x1=0, y1=0, x2=0, y2=1, name=None):
        """A linear gradient; stops are (offset, colour) or (offset, colour, opacity)."""
        self._n += 1
        gid = self.id(name or f"g{self._n}")
        body = ""
        for st in stops:
            o, c = st[0], st[1]
            op = f' stop-opacity="{st[2]}"' if len(st) > 2 else ""
            body += f'<stop offset="{o}" stop-color="{c}"{op}/>'
        self.defs.append(f'<linearGradient id="{gid}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">{body}</linearGradient>')
        return f"url(#{gid})"

    def rad(self, stops, cx=0.5, cy=0.5, r=0.6, name=None):
        self._n += 1
        gid = self.id(name or f"r{self._n}")
        body = "".join(f'<stop offset="{st[0]}" stop-color="{st[1]}"' +
                       (f' stop-opacity="{st[2]}"' if len(st) > 2 else "") + "/>" for st in stops)
        self.defs.append(f'<radialGradient id="{gid}" cx="{cx}" cy="{cy}" r="{r}">{body}</radialGradient>')
        return f"url(#{gid})"

    def add(self, *svg):
        self.layers.extend(svg)
        return self

    def over(self, *svg):
        """Drawn over the serial (taglines, things the numbers sit behind)."""
        self.top.extend(svg)
        return self

    # ---------------------------------------------------------- lettering
    def head(self, body=None, y=29, size=25, fill="#1b2c55", family=SERIF, weight="700", ls=1.5,
             style=None, x=150, fit=210, stroke=None, sw=None, sx=None, anchor="middle"):
        body = self.state.upper() if body is None else body
        self.layers.append(text(x, y, body, size, fill, weight, family, anchor, ls, style, fit,
                                stroke=stroke, sw=sw, sx=sx))
        return self

    def serial(self, x=168, y=108, size=62, fill="#141414", chars=None, stack=None, sx=0.72,
               weight="700", family=SANS, ls=1, stroke=None, sw=None, stack_fill=None):
        """The plate number in tall, narrow dies. `stack` puts two small
        letters one above the other in front of it, as Tennessee does."""
        chars = chars or self.number()
        size *= 1.16  # plate dies are tall: fill the middle band the way real plates do
        self.top.insert(0, text(x, y, chars, size, fill, weight, family, "middle", ls, sx=sx,
                                stroke=stroke, sw=sw))
        if stack:
            w = len(chars) * size * 0.6 * sx
            sx0 = x - w / 2 - 13
            top = y - size * 0.70
            ss = size * 0.38
            for i, ch in enumerate(stack[:2]):
                self.top.insert(0, text(sx0, top + ss * 0.95 + i * ss * 1.08, ch, ss, stack_fill or fill, weight,
                                        family, "middle", sx=0.8))
        return self

    def number(self, n=4, letters=0):
        h = _hash(self.slug)
        digits = "".join(str((h >> (i * 4)) % 10) for i in range(n))
        if not letters:
            return digits
        abc = "ABCDEFGHJKLMNPRSTUVWXYZ"
        return "".join(abc[(h >> (40 + i * 5)) % len(abc)] for i in range(letters)) + digits

    def tag(self, body, y=139, size=13, fill="#1b2c55", family=SANS, weight="700", ls=0.8, style=None,
            x=150, fit=230, stroke=None, sw=None, anchor="middle", sx=None):
        self.top.append(text(x, y, body, size, fill, weight, family, anchor, ls, style, fit,
                             stroke=stroke, sw=sw, sx=sx))
        return self

    # ---------------------------------------------------------- output
    def spec(self):
        return dict(
            slug=self.slug, state=self.state, design=self.design,
            face=self.face, defs="".join(self.defs),
            art="".join(self.layers), over="".join(self.top),
            name=None, serial=None,
            rim="rgba(0,0,0,.28)", rim_opacity=".4", shape=self.shape,
        )
