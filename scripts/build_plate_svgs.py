#!/usr/bin/env python3
"""Draw every US, Canadian and Mexican plate design as a self-contained SVG.

Source of truth for the `plates.svg_code` column. Run it and commit what it
writes:

    python3 scripts/build_plate_svgs.py

Outputs
  plate-svgs/<slug>.svg          one file per plate, for eyeballing and editing
  migrations/002_plate_svgs.sql  UPDATE statements for the 51 US rows
  migrations/003_canada_plates.sql  INSERTs the 13 provinces/territories
  migrations/004_mexico_plates.sql  INSERTs the 31 states and Mexico City
  migrations/009_florida_rest_art.sql  adds stack_order/popularity_rank and INSERTs
                                    every US specialty plate and the other US issuers
  plate-svgs/specialty/<slug>.svg   one file per specialty or other-issuer plate
  plate-svgs/preview.html        every plate on one page

The specialty plates are composed from themes in scripts/specialty_plates.py
rather than drawn one by one; see that module.

Every SVG is a 300x150 (2:1, the real 12x6 in plate ratio) viewBox with no
external references, so it can be inlined anywhere. Gradient and clip ids are
prefixed with the state slug because a board renders all 51 into one document
and duplicate ids would cross-wire the fills.
"""

import html
import math
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SVG_DIR = os.path.join(ROOT, "plate-svgs")
SQL_PATH = os.path.join(ROOT, "migrations", "002_plate_svgs.sql")

W, H = 300, 150
SANS = "'Helvetica Neue',Helvetica,Arial,sans-serif"
CONDENSED = "'Helvetica Neue',Arial,sans-serif"
SERIF = "Georgia,'Times New Roman',serif"

US = "United States"


def country_of(spec):
    return spec.get("country", US)

# ---------------------------------------------------------------- primitives

def esc(text):
    return html.escape(str(text), quote=True)


def text(x, y, body, size, fill, weight="700", ls=0, family=SANS,
         anchor="middle", style=None, opacity=None, extra=""):
    bits = [
        f'x="{x}"', f'y="{y}"', f'font-family="{family}"',
        f'font-size="{size}"', f'font-weight="{weight}"',
        f'fill="{fill}"', f'text-anchor="{anchor}"',
    ]
    if ls:
        bits.append(f'letter-spacing="{ls}"')
    if style:
        bits.append(f'font-style="{style}"')
    if opacity is not None:
        bits.append(f'opacity="{opacity}"')
    if extra:
        bits.append(extra)
    return f'<text {" ".join(bits)}>{esc(body)}</text>'


def star(cx, cy, r, fill, rot=-90, inner=0.42, opacity=None):
    pts = []
    for i in range(10):
        ang = math.radians(rot + i * 36)
        rr = r if i % 2 == 0 else r * inner
        pts.append(f"{cx + rr * math.cos(ang):.1f},{cy + rr * math.sin(ang):.1f}")
    op = f' opacity="{opacity}"' if opacity is not None else ""
    return f'<polygon points="{" ".join(pts)}" fill="{fill}"{op}/>'


def fir(cx, base, h, w, fill, opacity=None):
    """A conifer: three stacked skirts over a trunk."""
    op = f' opacity="{opacity}"' if opacity is not None else ""
    trunk = f'<rect x="{cx - w * 0.07:.1f}" y="{base - h * 0.16:.1f}" width="{w * 0.14:.1f}" height="{h * 0.18:.1f}" fill="{fill}"/>'
    skirts = []
    for i, (top, bot, spread) in enumerate(
        ((0.00, 0.44, 0.58), (0.26, 0.70, 0.80), (0.50, 0.86, 1.0))
    ):
        ty = base - h * (1 - top)
        by = base - h * (1 - bot)
        hw = w * spread / 2
        skirts.append(
            f'<polygon points="{cx:.1f},{ty:.1f} {cx + hw:.1f},{by:.1f} {cx - hw:.1f},{by:.1f}"/>'
        )
    return f'<g fill="{fill}"{op}>{trunk}{"".join(skirts)}</g>'


def ridge(points, fill, opacity=None):
    """A closed mountain silhouette; points are (x, y) peaks, floored at H."""
    op = f' opacity="{opacity}"' if opacity is not None else ""
    body = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    return f'<polygon points="{body}" fill="{fill}"{op}/>'


def zia(cx, cy, r, fill, arm=None, opacity=None):
    """Zia sun: a ring with four groups of four rays."""
    arm = arm or r * 1.15
    op = f' opacity="{opacity}"' if opacity is not None else ""
    t = r * 0.30
    gap = r * 0.62
    rays = []
    for a in (0, 90, 180, 270):
        for i, ln in enumerate((0.62, 1.0, 1.0, 0.62)):
            off = (i - 1.5) * gap
            rays.append(
                f'<rect x="{r * 1.25:.1f}" y="{off - t / 2:.1f}" width="{arm * ln:.1f}" '
                f'height="{t:.1f}" transform="rotate({a})"/>'
            )
    return (
        f'<g transform="translate({cx},{cy})" fill="{fill}"{op}>'
        f'<circle r="{r:.1f}" fill="none" stroke="{fill}" stroke-width="{r * 0.42:.1f}"/>'
        f'{"".join(rays)}</g>'
    )


def waves(y, fill, opacity=None, rows=3, span=(6, 294), amp=5, step=26):
    op = f' opacity="{opacity}"' if opacity is not None else ""
    out = []
    x0, x1 = span
    for r in range(rows):
        yy = y + r * (amp * 1.6)
        d = [f"M{x0} {yy:.1f}"]
        x = x0
        up = True
        while x < x1:
            d.append(f"q{step / 2:.1f} {-amp if up else amp} {step} 0")
            x += step
            up = not up
        out.append(f'<path d="{" ".join(d)}" fill="none" stroke="{fill}" stroke-width="3.4" stroke-linecap="round"/>')
    return f"<g{op}>{''.join(out)}</g>"


def linear(gid, stops, x1="0", y1="0", x2="0", y2="1"):
    body = "".join(
        f'<stop offset="{o}" stop-color="{c}"{f" stop-opacity=\"{a}\"" if a is not None else ""}/>'
        for o, c, a in stops
    )
    return f'<linearGradient id="{gid}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">{body}</linearGradient>'


# ------------------------------------------------------------------ assembly

def build(spec):
    slug = spec["slug"]
    defs = spec.get("defs", "")
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="100%" '
        f'height="100%" preserveAspectRatio="xMidYMid meet" role="img" '
        f'aria-label="{esc(spec["state"])} license plate: {esc(spec["design"])}">'
    ]
    # Most plates are the 12x6 rounded rectangle; the territories' bear plates
    # pass their outline as `shape`, which then stands in for it everywhere.
    shape = spec.get("shape")
    outline = f'<path d="{shape}"' if shape else f'<rect width="{W}" height="{H}" rx="15"'
    clip = f'<clipPath id="{slug}-clip">{outline}/></clipPath>'
    parts.append(f"<defs>{clip}{defs}</defs>")
    parts.append(f'{outline} fill="{spec["face"]}"/>')
    art = spec.get("art", "")
    if art:
        # scenery runs to the edges; the clip keeps it inside the rounded corners
        parts.append(f'<g clip-path="url(#{slug}-clip)">{art}</g>')

    name_y = spec.get("name_y", 27)
    if spec.get("name"):
        parts.append(text(
            spec.get("name_x", 150), name_y, spec["name"],
            spec.get("name_size", 20), spec["name_fill"],
            weight=spec.get("name_weight", "700"),
            ls=spec.get("name_ls", 2.2),
            family=spec.get("name_family", SANS),
            style=spec.get("name_style"),
        ))

    serial = spec.get("serial")
    if serial:
        parts.append(text(
            spec.get("serial_x", 150), spec.get("serial_y", 102), serial,
            spec.get("serial_size", 46), spec["serial_fill"],
            weight="700", ls=spec.get("serial_ls", 3),
            family=CONDENSED,
        ))
    for extra in spec.get("serial_extra", []):
        parts.append(extra)

    if spec.get("slogan"):
        parts.append(text(
            spec.get("slogan_x", 150), spec.get("slogan_y", 138), spec["slogan"],
            spec.get("slogan_size", 13), spec["slogan_fill"],
            weight=spec.get("slogan_weight", "700"),
            ls=spec.get("slogan_ls", 0.8),
            family=spec.get("slogan_family", SANS),
            style=spec.get("slogan_style"),
        ))

    parts.append(spec.get("over", ""))
    rim = spec.get("rim", "rgba(0,0,0,.30)")
    rim_opacity = spec.get("rim_opacity", ".45")
    if shape:
        # an inset copy of a free-form outline is hard to compute, so stroke the
        # outline wide and let the clip keep only the inner half of the stroke
        parts.append(
            f'<path d="{shape}" fill="none" stroke="{rim}" stroke-width="{spec.get("rim_width", 5)}" '
            f'opacity="{rim_opacity}" clip-path="url(#{slug}-clip)"/>'
        )
        parts.append(f'<path d="{shape}" fill="none" stroke="rgba(0,0,0,.32)" stroke-width="1.8"/>')
    else:
        parts.append(
            f'<rect x="4.5" y="4.5" width="291" height="141" rx="11" fill="none" '
            f'stroke="{rim}" stroke-width="2" opacity="{rim_opacity}"/>'
        )
        parts.append(
            f'<rect x=".9" y=".9" width="298.2" height="148.2" rx="14.2" fill="none" '
            f'stroke="rgba(0,0,0,.32)" stroke-width="1.8"/>'
        )
    parts.append("</svg>")
    svg = "".join(parts)
    # ids are namespaced at author time; assert it so a copy-paste slip is loud
    for found in re.findall(r'id="([^"]+)"', svg):
        assert found.startswith(slug + "-"), f"{slug}: un-namespaced id {found!r}"
    return svg


# ------------------------------------------------------------------- motifs
# Each motif is authored in a local box and placed with translate/scale, so the
# same drawing can sit small in a corner or large behind the serial.

def g(x, y, s, fill, body, opacity=None):
    op = f' opacity="{opacity}"' if opacity is not None else ""
    return f'<g transform="translate({x},{y}) scale({s})" fill="{fill}"{op}>{body}</g>'


def saguaro(x, y, s, fill, opacity=None):
    body = (
        '<rect x="20" y="8" width="16" height="82" rx="8"/>'
        '<path d="M20 40 h-8 a7 7 0 0 0-7 7 v14 a7 7 0 0 0 7 7 h1 v-13 a2 2 0 0 1 2-2 h5z"/>'
        '<path d="M36 30 h7 a7 7 0 0 1 7 7 v22 a7 7 0 0 1-7 7 h-1 v-21 a2 2 0 0 0-2-2 h-4z"/>'
    )
    return g(x, y, s, fill, body, opacity)


def wheat(x, y, s, fill, opacity=None):
    grains = []
    for i in range(7):
        yy = 6 + i * 9
        grains.append(f'<ellipse cx="14" cy="{yy + 4}" rx="8" ry="5.5" transform="rotate(-32 14 {yy + 4})"/>')
        grains.append(f'<ellipse cx="36" cy="{yy + 4}" rx="8" ry="5.5" transform="rotate(32 36 {yy + 4})"/>')
    body = '<rect x="22" y="30" width="6" height="70" rx="3"/>' + "".join(grains)
    return g(x, y, s, fill, body, opacity)


def horse(x, y, s, fill, opacity=None, rear=False):
    """Stylised horse in a 100-wide box: galloping, or bucking (Steamboat)."""
    if not rear:
        body = (
            '<ellipse cx="44" cy="46" rx="29" ry="16"/>'
            '<path d="M60 38 L78 14 L90 10 L96 20 L78 30 L70 42 L62 52 Z"/>'
            '<path d="M86 8 L100 12 L97 24 L82 21 Z"/>'
            '<path d="M18 32 C6 24 0 28 0 38 C8 36 14 38 20 46 Z"/>'
            '<path d="M22 56 L12 78 L4 92 L20 94 L30 78 L38 60 Z"/>'
            '<path d="M40 58 L38 80 L34 94 L50 95 L54 80 L56 58 Z"/>'
            '<path d="M54 54 L62 72 L70 86 L82 80 L72 66 L68 50 Z"/>'
            '<path d="M62 48 L78 62 L88 72 L98 64 L84 54 L74 42 Z"/>'
        )
    else:
        body = (
            '<ellipse cx="54" cy="44" rx="29" ry="16" transform="rotate(-30 54 44)"/>'
            '<path d="M38 32 L16 58 L6 50 L30 24 Z"/>'
            '<path d="M16 58 L2 70 L0 58 L10 46 Z"/>'
            '<path d="M30 24 L27 12 L37 20 Z"/>'
            '<path d="M30 56 L16 72 L26 80 L40 66 Z"/>'
            '<path d="M44 62 L34 82 L46 88 L54 68 Z"/>'
            '<path d="M72 32 L92 20 L99 30 L78 44 Z"/>'
            '<path d="M76 46 L96 42 L99 54 L80 58 Z"/>'
            '<path d="M80 28 C92 16 100 14 100 4 C93 12 85 17 76 21 Z"/>'
        )
    return g(x, y, s, fill, body, opacity)


def bird(x, y, s, fill, opacity=None, tail="short"):
    """Perched songbird. `tail="fork"` gives the scissor-tailed flycatcher."""
    tails = {
        "short": '<path d="M34 56 L6 76 L12 82 L38 64 Z"/>',
        "fork": ('<path d="M34 54 L2 92 L10 96 L38 62 Z"/>'
                 '<path d="M36 60 L18 104 L28 106 L42 68 Z"/>'),
    }
    body = (
        '<ellipse cx="54" cy="44" rx="23" ry="15" transform="rotate(-26 54 44)"/>'
        '<circle cx="76" cy="22" r="12"/>'
        '<path d="M86 17 L104 22 L86 28 Z"/>'
        '<circle cx="80" cy="19" r="2.2" fill="#ffffff" fill-opacity=".55"/>'
        '<path d="M46 34 C58 30 70 38 72 52 C60 60 46 54 42 43 Z" fill-opacity=".55"/>'
        '<rect x="54" y="56" width="4" height="16" rx="2"/>'
        '<rect x="64" y="54" width="4" height="18" rx="2"/>'
        + tails[tail]
    )
    return g(x, y, s, fill, body, opacity)


def pelican(x, y, s, fill, opacity=None):
    """Brown pelican: the long hooked bill and throat pouch carry the read."""
    body = (
        '<path d="M10 64 C10 48 26 38 46 40 C60 42 68 50 70 60 C72 74 60 86 42 86 '
        'C24 86 10 78 10 64 Z"/>'
        '<path d="M56 48 C52 32 58 14 72 12 C84 10 92 18 92 28 L84 30 C84 22 80 18 75 21 '
        'C67 26 64 38 66 50 Z"/>'
        '<path d="M90 22 L100 27 L74 74 L64 68 Z"/>'
        '<path d="M74 74 L64 68 C60 76 66 84 74 82 Z"/>'
        '<path d="M84 32 C92 44 90 60 78 70 C76 56 78 42 82 34 Z" fill-opacity=".45"/>'
        '<circle cx="80" cy="24" r="2.6" fill="#ffffff" fill-opacity=".6"/>'
        '<path d="M18 52 C30 46 48 52 54 66 C40 78 22 70 14 58 Z" fill-opacity=".5"/>'
        '<rect x="34" y="82" width="5" height="14" rx="2"/>'
        '<rect x="50" y="82" width="5" height="14" rx="2"/>'
        '<path d="M26 96 h20 l-2 5 h-20 Z"/><path d="M42 96 h20 l-2 5 h-20 Z"/>'
    )
    return g(x, y, s, fill, body, opacity)


def guitar(x, y, s, fill, opacity=None):
    """Two bouts and a waist — the outline that actually reads as a guitar."""
    body = (
        '<circle cx="40" cy="74" r="25"/>'
        '<circle cx="40" cy="42" r="18"/>'
        '<path d="M23 40 h34 v36 h-34 Z"/>'
        '<rect x="36" y="4" width="9" height="34" rx="2" transform="rotate(24 40 22)"/>'
        '<rect x="46" y="-4" width="15" height="13" rx="3" transform="rotate(24 53 2)"/>'
    )
    detail = (
        '<circle cx="40" cy="56" r="8" fill="#ffffff" fill-opacity=".8"/>'
        '<rect x="34" y="76" width="12" height="4" rx="2" fill="#ffffff" fill-opacity=".55"/>'
    )
    return g(x, y, s, fill, body + detail, opacity)


def lighthouse(x, y, s, fill, opacity=None):
    body = (
        '<path d="M34 26 h20 l8 56 h-36 Z"/>'
        '<rect x="30" y="16" width="28" height="10" rx="3"/>'
        '<rect x="36" y="4" width="16" height="12" rx="3"/>'
        '<path d="M18 82 h52 l6 14 h-64 Z"/>'
        '<rect x="34" y="40" width="20" height="7" fill="#ffffff" fill-opacity=".55"/>'
        '<rect x="31" y="58" width="26" height="7" fill="#ffffff" fill-opacity=".55"/>'
    )
    return g(x, y, s, fill, body, opacity)


def suspension_bridge(x, y, s, fill, opacity=None):
    cables = "".join(
        f'<rect x="{18 + i * 8}" y="{58 - (26 - abs(50 - (18 + i * 8)) * 0.52):.1f}" width="2.4" '
        f'height="{(26 - abs(50 - (18 + i * 8)) * 0.52):.1f}" />'
        for i in range(1, 9)
    )
    body = (
        '<rect x="0" y="58" width="100" height="7"/>'
        '<rect x="16" y="14" width="6" height="51"/><rect x="78" y="14" width="6" height="51"/>'
        '<path d="M19 18 C40 46 60 46 81 18 L81 26 C60 52 40 52 19 26 Z"/>'
        '<path d="M0 30 C8 24 14 20 19 18 L19 26 C13 29 7 33 0 38 Z"/>'
        '<path d="M100 30 C92 24 86 20 81 18 L81 26 C87 29 93 33 100 38 Z"/>'
        + cables
    )
    return g(x, y, s, fill, body, opacity)


def arch_bridge(x, y, s, fill, opacity=None):
    """New River Gorge: a single steel arch under a straight deck."""
    posts = "".join(
        f'<rect x="{10 + i * 11.5}" y="22" width="3.4" '
        f'height="{max(4, 46 - abs(50 - (11.7 + i * 11.5)) * 0.86):.1f}"/>'
        for i in range(8)
    )
    body = (
        '<rect x="0" y="16" width="100" height="6"/>'
        '<path d="M2 74 C20 16 80 16 98 74 L88 74 C72 30 28 30 12 74 Z"/>'
        '<rect x="0" y="66" width="14" height="12"/><rect x="86" y="66" width="14" height="12"/>'
        + posts
    )
    return g(x, y, s, fill, body, opacity)


def barn(x, y, s, fill, opacity=None):
    body = (
        '<path d="M8 48 L36 24 L64 48 L64 96 L8 96 Z"/>'
        '<path d="M0 50 L36 20 L72 50 L64 58 L36 34 L8 58 Z"/>'
        '<rect x="76" y="30" width="22" height="66" rx="4"/>'
        '<path d="M74 30 q13 -16 26 0 Z"/>'
        '<rect x="26" y="64" width="20" height="32" fill="#ffffff" fill-opacity=".5"/>'
        '<path d="M26 64 L46 96 M46 64 L26 96" stroke="#ffffff" stroke-opacity=".5" '
        'stroke-width="3" fill="none"/>'
    )
    return g(x, y, s, fill, body, opacity)


def delicate_arch(x, y, s, fill, opacity=None):
    body = (
        '<path d="M10 96 C10 60 20 20 44 12 C68 4 84 30 86 60 C87 78 86 90 86 96 '
        'L70 96 C70 70 70 46 60 34 C50 22 38 34 34 56 C31 74 31 88 31 96 Z"/>'
    )
    return g(x, y, s, fill, body, opacity)


def rushmore(x, y, s, fill, opacity=None):
    """Four presidents in profile, carved into the granite face."""
    heads = []
    for hx, hy, sc in ((6, 30, 1.0), (30, 24, 1.08), (54, 32, 0.96), (76, 26, 1.02)):
        heads.append(
            f'<g transform="translate({hx},{hy}) scale({sc})">'
            # forehead, nose, lips, chin, then back of the skull
            '<path d="M20 0 C10 0 3 9 3 20 L0 25 L5 28 L3 34 L8 36 L7 43 '
            'C13 48 22 47 25 41 C28 31 28 10 20 0 Z"/>'
            '</g>'
        )
    rock = ('<path d="M0 100 L2 56 L16 38 L34 46 L52 32 L72 44 L90 36 L100 60 L100 100 Z" '
            'fill-opacity=".45"/>')
    talus = ('<path d="M0 100 L10 82 L28 90 L48 80 L70 92 L90 82 L100 98 L100 100 Z" '
             'fill-opacity=".75"/>')
    return g(x, y, s, fill, rock + "".join(heads) + talus, opacity)


def butte(x, y, s, fill, opacity=None):
    body = (
        '<path d="M4 100 L14 46 L26 40 L48 44 L58 100 Z"/>'
        '<path d="M52 100 L62 62 L74 56 L90 60 L98 100 Z"/>'
    )
    return g(x, y, s, fill, body, opacity)


def chimney_rock(x, y, s, fill, opacity=None):
    """Chimney Rock: a spire on a broad conical base."""
    body = (
        '<path d="M2 100 L26 58 L40 50 L60 50 L74 58 L98 100 Z" fill-opacity=".8"/>'
        '<path d="M36 54 L46 6 L54 6 L64 54 Z"/>'
        '<path d="M46 6 L50 0 L54 6 Z"/>'
    )
    return g(x, y, s, fill, body, opacity)


def biplane(x, y, s, fill, opacity=None):
    """Wright Flyer in side view: fuselage, stacked wings, propeller."""
    body = (
        '<path d="M8 44 L20 36 L64 34 L84 40 L94 46 L84 52 L64 56 L20 54 Z"/>'
        '<path d="M10 44 L2 20 L13 20 L24 40 Z"/>'
        '<rect x="16" y="24" width="62" height="6" rx="3"/>'
        '<rect x="16" y="60" width="62" height="6" rx="3"/>'
        '<rect x="30" y="27" width="4.5" height="36"/><rect x="62" y="27" width="4.5" height="36"/>'
        '<rect x="90" y="28" width="5" height="36" rx="2.5"/>'
    )
    return g(x, y, s, fill, body, opacity)


def torch(x, y, s, fill, opacity=None):
    rays = "".join(
        f'<rect x="47" y="-6" width="6" height="20" rx="3" transform="rotate({a} 50 40)"/>'
        for a in (-70, -50, -30, -10, 10, 30, 50, 70)
    )
    body = (
        '<path d="M50 8 C58 20 62 26 62 34 C62 44 56 50 50 50 C44 50 38 44 38 34 C38 26 42 20 50 8 Z"/>'
        '<rect x="45" y="50" width="10" height="40" rx="3"/>'
        '<rect x="36" y="48" width="28" height="7" rx="3"/>'
        '<rect x="32" y="88" width="36" height="8" rx="4"/>'
        + rays
    )
    return g(x, y, s, fill, body, opacity)


def palmetto(x, y, s, fill, opacity=None):
    """Palmetto: fronds arc out from the crown and droop, as on the state flag."""
    frond = ('<path d="M50 30 Q78 18 97 40 Q88 34 78 34 Q64 34 52 38 Z" '
             'transform="rotate({a} 50 30)"/>')
    right = "".join(frond.format(a=a) for a in (-58, -30, -4, 22, 48))
    left = f'<g transform="translate(100,0) scale(-1,1)">{right}</g>'
    crown = '<circle cx="50" cy="31" r="6"/>'
    trunk = ('<path d="M45 33 C43 56 42 78 40 99 L57 99 C56 76 55 55 55 33 Z"/>'
             '<path d="M44 52 h12 M43 66 h13 M42 80 h14" stroke="#ffffff" '
             'stroke-opacity=".35" stroke-width="2" fill="none"/>')
    return g(x, y, s, fill, trunk + right + left + crown, opacity)


def anchor(x, y, s, fill, opacity=None):
    body = (
        '<circle cx="50" cy="14" r="10" fill="none" stroke-width="7" stroke="currentColor"/>'
        '<rect x="46" y="20" width="8" height="62" rx="3"/>'
        '<rect x="26" y="32" width="48" height="8" rx="4"/>'
        '<path d="M12 58 C12 84 30 96 50 96 C70 96 88 84 88 58 L78 58 C78 78 66 86 50 86 '
        'C34 86 22 78 22 58 Z"/>'
    )
    return g(x, y, s, fill, body.replace("currentColor", fill), opacity)


def dome(x, y, s, fill, opacity=None):
    cols = "".join(f'<rect x="{26 + i * 10}" y="52" width="5" height="26"/>' for i in range(5))
    body = (
        '<rect x="14" y="78" width="72" height="22"/>'
        '<rect x="20" y="70" width="60" height="9"/>'
        '<path d="M22 52 C22 26 78 26 78 52 Z"/>'
        '<rect x="44" y="12" width="12" height="16" rx="3"/>'
        '<rect x="47" y="0" width="6" height="14"/>'
        + cols
    )
    return g(x, y, s, fill, body, opacity)


def lincoln(x, y, s, fill, opacity=None):
    """Lincoln in profile — the stovepipe hat and beard do the identifying."""
    body = (
        '<path d="M33 2 h36 l3 32 h-42 Z"/>'
        '<rect x="17" y="33" width="66" height="8" rx="3"/>'
        '<path d="M40 41 C33 42 30 50 31 59 C32 67 35 72 39 76 L37 86 L70 90 L66 74 '
        'C71 68 73 58 71 50 C69 43 62 41 56 41 Z"/>'
        '<path d="M70 52 L80 60 L69 66 Z"/>'
        '<path d="M38 70 C46 84 66 88 73 78 C75 70 71 64 69 62 C68 73 55 79 40 68 Z"/>'
        '<path d="M36 84 L30 96 L14 100 L86 100 L78 92 L68 86 Z"/>'
    )
    return g(x, y, s, fill, body, opacity)


def orange_fruit(cx, cy, r, peel="#f0891f", leaf="#3d8a45"):
    return (
        f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{peel}"/>'
        f'<circle cx="{cx - r * 0.3:.1f}" cy="{cy - r * 0.3:.1f}" r="{r * 0.42:.1f}" fill="#ffffff" fill-opacity=".22"/>'
        f'<path d="M{cx} {cy - r} q {r * 0.9:.1f} {-r * 0.75:.1f} {r * 1.15:.1f} {-r * 0.05:.1f} '
        f'q {-r * 0.85:.1f} {r * 0.5:.1f} {-r * 1.15:.1f} {r * 0.05:.1f} Z" fill="{leaf}"/>'
    )


def peach(cx, cy, r, skin="#f2a15c", blush="#e3663f", leaf="#3d8a45"):
    return (
        f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{skin}"/>'
        f'<path d="M{cx} {cy - r} a {r} {r} 0 0 0 0 {r * 2}" fill="{blush}" fill-opacity=".5"/>'
        f'<path d="M{cx} {cy - r * 0.98:.1f} v{r * 1.9:.1f}" stroke="{blush}" stroke-width="{r * 0.16:.1f}" fill="none"/>'
        f'<path d="M{cx} {cy - r} q {r * 0.9:.1f} {-r * 0.7:.1f} {r * 1.1:.1f} {0} '
        f'q {-r * 0.8:.1f} {r * 0.45:.1f} {-r * 1.1:.1f} {0} Z" fill="{leaf}"/>'
    )


def md_flag_band(h=22):
    """Maryland's quartered flag, run as a repeating band across the top."""
    cells = []
    for i in range(4):
        x = i * 75
        if i % 2 == 0:  # Calvert: gold and black bendy
            for j in range(10):
                x0 = x - 14 + j * 9.4
                fill = "#f0c33c" if j % 2 == 0 else "#141414"
                cells.append(
                    f'<polygon points="{x0:.1f},0 {x0 + 9.4:.1f},0 {x0 - 4.6:.1f},{h} {x0 - 14:.1f},{h}" fill="{fill}"/>'
                )
        else:  # Crossland: red and white cross
            cells.append(f'<rect x="{x}" y="0" width="75" height="{h}" fill="#c8102e"/>')
            cells.append(f'<rect x="{x}" y="{h * 0.38:.1f}" width="75" height="{h * 0.24:.1f}" fill="#ffffff"/>')
            for j in range(4):
                cells.append(f'<rect x="{x + 6 + j * 19}" y="0" width="{h * 0.24:.1f}" height="{h}" fill="#ffffff"/>')
    return f'<g clip-path="none">{"".join(cells)}</g>'


# ------------------------------------------------------- shared plate helpers
# Used by both the US and Canadian designs.

def tall_serial(cx, baseline, body, size, fill, length, stretch, weight="600"):
    """Embossed dies are far taller than they are wide: squeeze the run to
    `length` and stretch it vertically by `stretch` about its baseline."""
    return (
        f'<g transform="translate(0 {baseline}) scale(1 {stretch})">'
        + text(cx, 0, body, size, fill, weight=weight, family=CONDENSED,
               extra=f'textLength="{length}" lengthAdjust="spacingAndGlyphs"')
        + "</g>"
    )


def split_serial(left, right, baseline, size, fill, stretch, weight="600"):
    """Two die groups either side of a separator graphic.
    `left`/`right` are (text, centre x, run length)."""
    return "".join(
        tall_serial(cx, baseline, body, size, fill, length, stretch, weight)
        for body, cx, length in (left, right)
    )


def squeeze(x, y, body, size, fill, length, weight="700", family=SANS, style=None, ls=0):
    """A line of text fitted to an exact width, for wordmarks measured off a photo."""
    return text(x, y, body, size, fill, weight=weight, family=family, style=style, ls=ls,
                extra=f'textLength="{length}" lengthAdjust="spacingAndGlyphs"')


# State outlines from us-atlas (10m), simplified, each in a box 100 units on
# its long side: name -> (width, height, path).
STATE_SHAPES = {
    "Montana": (100.0, 55.7, "M0.0 0.0 L99.9 0.0 L100.0 48.0 L41.6 48.0 L41.7 54.3 L38.9 50.9 L38.0 51.5 L38.1 53.5 L31.4 53.1 L30.5 54.6 L27.2 54.1 L26.7 55.7 L25.4 54.5 L24.3 50.7 L21.6 49.6 L21.6 47.3 L19.2 44.0 L18.7 40.7 L17.2 39.5 L14.2 42.5 L12.5 41.2 L12.4 38.7 L13.9 37.3 L12.7 34.5 L14.3 28.1 L10.7 27.6 L6.0 20.9 L2.4 18.9 L3.5 18.2 L2.6 17.5 L2.7 15.6 L0.0 12.3 L0.0 0.0 Z"),
    "Kentucky": (100.0, 44.1, "M5.8 36.0 L5.3 34.5 L7.7 31.9 L14.6 34.5 L14.4 29.3 L19.6 27.8 L18.6 24.6 L20.3 22.4 L21.9 22.2 L21.9 20.3 L22.9 21.1 L24.9 20.7 L25.5 21.9 L25.9 19.5 L27.2 20.6 L28.8 20.1 L32.1 22.6 L33.7 20.4 L36.5 19.2 L37.1 20.5 L38.5 20.6 L38.6 21.7 L39.2 20.4 L40.3 20.2 L40.9 17.4 L42.7 16.9 L42.4 15.8 L44.7 18.9 L46.3 19.7 L47.6 19.0 L49.2 14.5 L51.3 14.1 L52.1 11.8 L54.6 10.1 L54.2 7.3 L56.7 6.8 L58.1 7.6 L62.6 5.9 L63.0 4.6 L62.0 4.1 L61.5 1.6 L63.3 0.0 L65.4 1.2 L67.4 0.5 L69.0 2.0 L70.5 5.7 L73.9 6.0 L77.7 8.6 L79.6 7.4 L82.4 9.1 L84.4 8.7 L87.8 6.5 L88.4 9.2 L91.6 11.4 L92.0 14.7 L91.2 16.8 L93.5 19.4 L93.0 20.2 L95.7 24.5 L100.0 26.8 L94.9 31.3 L90.0 33.8 L88.0 37.6 L85.5 38.1 L84.6 40.0 L77.3 42.6 L22.6 41.8 L19.8 41.1 L20.0 44.1 L2.0 44.0 L2.6 42.0 L4.1 42.9 L5.4 41.3 L5.8 36.0 Z"),
    "Florida": (100.0, 96.5, "M76.6 95.7 L81.4 92.1 L84.1 94.1 L76.6 95.7 Z M34.6 0.0 L36.4 4.3 L71.3 6.4 L71.9 9.5 L73.6 9.4 L73.6 3.7 L74.8 2.6 L81.6 4.5 L81.4 7.4 L83.8 17.7 L88.0 28.1 L92.9 35.9 L93.5 37.8 L92.5 39.2 L93.0 43.2 L100.0 62.6 L98.7 77.8 L98.4 79.4 L98.0 78.2 L96.5 80.0 L95.7 84.4 L95.6 85.0 L96.6 84.5 L98.1 82.1 L95.7 87.0 L91.8 90.8 L94.6 86.5 L93.6 86.0 L86.2 87.5 L85.4 86.8 L85.6 83.6 L83.5 79.1 L79.1 75.9 L78.2 76.6 L75.8 68.8 L73.4 66.2 L72.7 67.2 L71.7 64.3 L72.9 64.5 L73.1 60.1 L71.8 60.8 L72.2 62.7 L70.6 63.7 L64.4 51.5 L64.9 52.1 L66.6 50.5 L68.9 47.1 L68.7 46.1 L67.7 45.8 L67.9 47.3 L66.9 46.9 L66.9 45.1 L65.1 44.2 L64.6 45.4 L66.4 47.4 L64.5 50.4 L62.9 46.7 L62.8 41.4 L63.8 43.8 L63.6 41.9 L65.3 38.1 L65.1 31.2 L63.6 27.6 L61.0 27.1 L60.2 27.8 L60.0 26.0 L55.7 22.1 L55.5 19.8 L53.9 19.0 L52.6 16.6 L47.5 13.4 L44.3 13.4 L43.0 14.8 L43.3 16.4 L40.7 16.2 L36.2 18.9 L35.8 18.1 L34.7 19.1 L33.1 19.1 L34.5 20.5 L38.7 18.4 L34.0 21.0 L31.7 19.7 L30.0 20.0 L29.2 17.2 L30.2 19.5 L30.7 17.7 L29.0 15.6 L22.5 11.3 L17.6 9.5 L11.6 9.1 L1.5 10.7 L3.5 8.4 L2.5 7.0 L3.0 4.9 L0.1 2.3 L0.5 0.1 L34.6 0.0 Z"),
    "Minnesota": (89.9, 100.0, "M0.1 6.5 L24.2 6.6 L24.2 0.0 L26.5 0.2 L28.0 1.5 L30.1 10.9 L39.5 12.9 L40.0 14.8 L43.8 14.2 L45.1 12.9 L49.3 12.9 L53.4 14.3 L52.5 15.7 L54.9 15.9 L56.5 19.8 L57.5 19.4 L57.8 17.5 L60.1 17.4 L61.4 19.6 L64.1 20.1 L64.1 21.6 L65.9 21.7 L65.8 22.8 L69.5 22.1 L73.7 19.4 L75.2 21.9 L82.4 21.6 L85.4 23.8 L89.9 23.3 L75.5 29.9 L59.7 44.1 L60.6 45.5 L59.8 44.8 L58.3 46.5 L57.4 46.2 L57.4 56.2 L52.5 59.3 L50.8 62.2 L50.5 64.7 L52.4 65.3 L53.3 67.0 L52.0 69.6 L51.6 79.0 L54.5 81.9 L57.1 82.2 L58.1 83.9 L61.1 85.2 L62.2 88.0 L67.3 91.5 L69.5 95.3 L69.9 100.0 L9.1 100.0 L9.1 69.4 L6.5 67.5 L4.4 64.2 L7.7 60.5 L7.9 56.5 L7.4 51.9 L5.2 46.8 L4.5 30.1 L1.2 21.2 L0.9 14.2 L1.7 11.9 L0.1 6.5 Z"),
    "New Jersey": (52.5, 100.0, "M0.0 71.1 L4.5 64.0 L6.4 62.5 L13.6 60.0 L13.6 57.6 L22.0 52.4 L23.4 50.6 L24.5 50.9 L26.5 49.5 L19.4 41.8 L18.7 39.4 L15.8 38.8 L15.6 33.8 L14.5 32.5 L11.5 32.2 L11.3 29.2 L12.1 28.2 L11.2 27.4 L12.2 23.9 L13.5 24.0 L16.1 20.0 L13.3 15.8 L18.7 11.1 L18.2 10.3 L21.4 7.3 L23.0 2.9 L25.4 0.5 L27.3 0.0 L52.1 14.8 L48.4 26.7 L46.9 28.7 L42.7 29.9 L40.9 35.2 L40.9 36.7 L43.1 37.7 L44.9 37.1 L49.2 39.0 L49.6 37.4 L49.8 44.4 L46.1 65.7 L41.6 74.2 L39.3 76.2 L39.7 77.3 L38.6 79.3 L29.1 87.9 L24.2 97.4 L21.9 99.5 L18.5 99.5 L21.3 90.5 L16.2 88.2 L14.1 88.3 L13.3 89.6 L12.3 88.7 L12.1 87.1 L9.7 84.7 L8.6 85.1 L2.9 79.0 L0.8 78.1 L1.5 73.1 L0.0 71.1 Z"),
    "New York": (100.0, 77.4, "M0.0 47.1 L7.8 42.2 L9.0 39.9 L11.5 38.3 L9.5 33.5 L8.7 33.2 L8.8 30.1 L16.1 28.1 L24.9 28.7 L28.2 30.5 L37.5 29.3 L42.3 25.6 L43.8 25.8 L45.0 24.7 L44.7 20.8 L43.8 20.2 L46.0 19.2 L42.9 16.9 L43.6 14.0 L48.7 11.1 L56.3 3.1 L62.4 0.0 L81.2 0.1 L80.6 6.5 L81.8 9.9 L80.0 16.6 L81.1 21.3 L80.1 24.4 L81.7 23.8 L82.4 25.1 L82.2 38.9 L79.1 50.2 L78.6 63.8 L79.4 65.2 L76.4 67.1 L77.2 69.1 L75.3 71.5 L75.7 72.4 L79.4 69.8 L82.6 70.5 L83.7 69.4 L90.1 69.2 L94.6 66.1 L94.0 67.0 L96.9 69.0 L100.0 67.6 L84.8 74.6 L73.6 76.7 L72.3 74.2 L74.1 68.9 L64.1 62.7 L63.5 61.5 L60.5 60.6 L59.3 58.5 L59.3 55.2 L56.9 54.0 L55.7 51.7 L0.0 51.7 L0.0 47.1 Z"),
    "Texas": (100.0, 93.8, "M27.7 0.0 L50.6 0.0 L50.6 17.1 L52.8 18.6 L55.2 18.7 L55.3 18.0 L56.8 20.1 L62.2 21.5 L65.0 20.6 L66.1 23.0 L68.5 22.1 L70.1 23.6 L71.9 22.7 L72.5 24.5 L74.1 22.4 L75.2 23.5 L76.6 22.9 L78.3 24.7 L80.0 23.4 L84.1 22.6 L86.5 23.1 L87.0 22.3 L93.3 26.0 L96.0 26.0 L96.0 39.7 L97.7 41.6 L97.5 43.1 L100.0 48.2 L98.3 52.5 L98.6 56.6 L96.9 59.0 L97.6 60.0 L90.8 62.8 L92.6 61.4 L90.5 61.2 L90.6 59.1 L89.1 59.9 L88.6 61.1 L89.5 63.3 L87.5 65.0 L90.8 63.1 L85.8 67.2 L78.5 71.1 L73.5 75.6 L70.6 82.3 L72.3 91.7 L70.7 87.5 L70.7 80.5 L72.9 75.6 L77.9 71.2 L75.9 72.0 L75.2 71.2 L74.0 73.7 L72.3 73.6 L71.8 74.1 L73.3 74.4 L72.1 76.3 L69.7 75.8 L71.5 77.5 L70.3 80.8 L68.6 81.2 L70.3 81.3 L70.1 87.0 L72.4 92.8 L70.6 93.8 L68.5 92.2 L64.4 91.9 L57.6 88.9 L54.8 83.4 L54.3 78.6 L51.6 76.6 L51.1 75.0 L48.4 72.3 L44.6 63.8 L41.1 61.4 L39.9 59.3 L33.1 58.3 L32.4 59.3 L30.3 59.5 L28.6 64.2 L26.9 66.1 L25.6 66.2 L16.3 60.4 L13.1 51.9 L9.5 49.7 L0.1 40.8 L0.2 39.6 L27.3 39.6 L27.7 0.0 Z"),
    "West Virginia": (100.0, 89.6, "M0.9 57.8 L2.2 58.3 L6.4 57.1 L7.0 53.8 L9.5 52.7 L8.5 48.1 L10.1 46.9 L10.1 45.4 L12.4 42.0 L14.2 42.9 L15.0 44.7 L14.5 45.6 L15.3 46.0 L16.8 44.1 L17.4 44.7 L17.7 42.2 L16.8 40.6 L18.2 40.2 L18.0 38.0 L19.5 35.6 L21.8 35.8 L22.0 33.9 L23.8 32.2 L25.5 33.8 L29.1 32.5 L34.6 26.8 L35.8 26.5 L36.8 24.1 L36.0 23.0 L37.6 20.1 L37.3 18.8 L38.2 19.0 L38.6 14.7 L41.5 8.3 L41.5 4.6 L40.1 1.7 L40.7 0.6 L43.1 0.0 L43.1 23.9 L64.3 23.9 L64.1 37.4 L68.1 34.9 L72.0 30.4 L74.9 31.3 L78.5 26.5 L81.0 28.8 L84.8 29.3 L85.8 28.4 L85.3 27.3 L86.3 27.3 L85.5 26.6 L88.5 26.5 L90.6 24.6 L92.3 25.0 L94.2 27.0 L97.7 27.0 L96.6 28.2 L99.7 32.6 L99.3 34.0 L100.0 34.3 L97.8 39.3 L87.3 30.6 L87.4 33.7 L85.4 37.6 L86.1 38.4 L82.7 41.9 L82.1 43.7 L81.6 43.2 L78.1 46.0 L76.6 48.9 L74.1 46.6 L69.7 56.0 L67.7 58.1 L64.3 56.9 L63.1 54.4 L60.8 53.4 L60.0 57.6 L57.5 60.9 L58.0 61.8 L55.3 64.1 L54.2 68.0 L48.4 75.2 L47.7 76.8 L49.2 78.5 L47.0 80.2 L47.6 81.6 L44.0 83.9 L43.3 82.3 L42.4 82.5 L38.0 85.2 L36.2 83.7 L36.4 85.9 L35.0 86.9 L28.8 88.8 L26.0 86.1 L22.0 89.5 L19.6 89.6 L17.3 87.5 L16.0 87.4 L14.5 85.5 L14.3 83.5 L13.2 83.0 L14.5 81.5 L10.6 80.3 L7.0 77.4 L6.1 74.4 L2.8 70.6 L3.6 69.3 L0.0 65.2 L1.3 61.9 L0.9 57.8 Z"),
    "Tennessee": (100.0, 24.2, "M6.6 9.7 L8.2 8.0 L7.1 6.1 L9.0 6.1 L8.0 5.3 L9.2 4.3 L8.9 2.6 L26.0 2.6 L25.9 0.0 L76.4 1.4 L100.0 0.9 L99.3 4.8 L97.0 5.4 L95.6 7.8 L91.9 8.0 L89.5 10.3 L88.6 8.7 L86.4 10.8 L85.4 10.7 L84.5 12.9 L82.6 13.0 L78.8 15.8 L74.2 16.6 L72.6 18.1 L72.6 19.6 L69.5 20.7 L69.1 24.1 L0.0 24.0 L2.8 22.0 L1.7 19.7 L2.7 18.5 L1.6 17.9 L2.6 17.1 L2.9 18.2 L3.2 16.0 L4.5 16.6 L4.2 15.3 L5.3 14.8 L4.0 13.6 L7.0 12.0 L6.5 11.0 L7.5 11.3 L6.6 9.7 Z"),
    "Connecticut": (100.0, 73.4, "M12.4 0.1 L47.0 1.0 L46.9 3.7 L49.4 3.3 L50.0 1.0 L99.3 1.9 L100.0 31.3 L99.4 43.6 L97.2 44.1 L97.8 48.6 L96.3 50.3 L95.0 49.2 L91.9 49.1 L88.0 50.5 L84.6 50.3 L82.2 51.7 L79.3 50.1 L78.1 52.3 L69.1 54.3 L68.5 53.1 L65.7 53.1 L60.7 55.1 L59.6 53.9 L54.8 53.8 L53.5 55.3 L50.2 54.0 L42.8 55.6 L42.2 52.0 L37.0 57.9 L34.8 57.9 L30.7 62.2 L28.3 60.8 L23.9 64.3 L22.6 63.5 L18.3 65.1 L19.3 66.4 L17.4 68.3 L12.0 69.0 L8.0 72.2 L6.3 71.3 L3.5 73.4 L3.7 71.4 L0.0 65.4 L12.6 57.7 L9.1 52.0 L12.4 0.1 Z"),
    "Kansas": (100.0, 51.9, "M0.0 0.0 L90.4 0.0 L92.7 2.2 L95.5 2.0 L96.2 4.7 L95.1 4.4 L93.1 8.1 L96.2 10.8 L96.7 13.5 L100.0 14.6 L99.6 51.8 L0.1 51.9 L0.0 0.0 Z"),
    "Ohio": (92.3, 100.0, "M0.3 7.9 L29.3 6.9 L36.8 10.2 L40.5 13.0 L42.6 10.9 L43.7 12.2 L45.1 12.2 L47.3 15.4 L50.2 16.7 L60.3 12.9 L66.2 13.7 L75.9 6.1 L92.3 0.0 L92.3 37.5 L89.8 38.1 L89.1 39.3 L90.7 42.4 L90.6 46.4 L87.6 53.2 L87.2 57.9 L86.2 57.6 L86.5 59.1 L84.8 62.2 L85.7 63.4 L84.6 66.0 L83.3 66.2 L77.5 72.3 L73.7 73.7 L71.9 72.0 L70.0 73.9 L69.8 75.9 L67.4 75.7 L65.8 78.3 L66.0 80.6 L64.6 81.1 L65.6 82.8 L65.2 85.5 L64.6 84.9 L62.9 86.9 L62.1 86.4 L62.7 85.4 L61.8 83.5 L59.9 82.5 L57.5 86.2 L57.5 87.8 L55.8 89.1 L56.8 94.0 L54.2 95.2 L53.6 98.8 L49.1 100.0 L47.8 99.5 L45.0 95.7 L42.4 94.7 L41.4 90.2 L38.6 90.9 L35.7 94.0 L32.4 94.5 L31.2 92.9 L27.9 91.7 L25.9 92.2 L24.8 93.8 L22.6 93.1 L20.9 90.4 L18.6 89.3 L16.1 89.8 L13.0 88.8 L10.6 82.6 L8.4 81.8 L8.1 80.1 L4.7 81.3 L1.4 79.2 L0.0 80.4 L0.3 7.9 Z"),
}


def state_shape(name, x, y, w, fill="none", stroke=None, sw=1.5, h=None, opacity=None):
    """Draw a state outline `w` wide at (x, y). Pass `h` to stretch it to a box."""
    bw, bh, d = STATE_SHAPES[name]
    sx = w / bw
    sy = (h / bh) if h else sx
    st = f' stroke="{stroke}" stroke-width="{sw}" vector-effect="non-scaling-stroke"' if stroke else ""
    op = f' opacity="{opacity}"' if opacity is not None else ""
    return (f'<path d="{d}" transform="translate({x} {y}) scale({sx:.4f} {sy:.4f})" '
            f'fill="{fill}" stroke-linejoin="round"{st}{op}/>')


def alaska_flag(x, y, w):
    """Navy field, gold Big Dipper and North Star, drawn waving."""
    h = w * 0.68
    dipper = [(0.16, 0.74), (0.3, 0.7), (0.42, 0.62), (0.55, 0.6), (0.58, 0.78), (0.74, 0.8), (0.76, 0.6)]
    stars = "".join(star(x + w * px, y + h * py, w * 0.045, "#f2c230") for px, py in dipper)
    return (f'<path d="M{x} {y + 2} Q{x + w * 0.5} {y - 3} {x + w} {y + 2} L{x + w} {y + h + 2} '
            f'Q{x + w * 0.5} {y + h - 3} {x} {y + h + 2} Z" fill="#1c2b5e"/>'
            + stars + star(x + w * 0.84, y + h * 0.24, w * 0.07, "#f2c230")
            + f'<rect x="{x - 2.4}" y="{y - 4}" width="2.4" height="{h + 12}" fill="#1c2b5e"/>')


def dc_flag(cx, y, w, fill="#c8202e"):
    """Three stars over two bars, as on the District flag."""
    out = "".join(star(cx + dx * w * 0.32, y + w * 0.12, w * 0.13, fill) for dx in (-1, 0, 1))
    out += (f'<rect x="{cx - w / 2}" y="{y + w * 0.3}" width="{w}" height="{w * 0.17}" fill="{fill}"/>'
            f'<rect x="{cx - w / 2}" y="{y + w * 0.58}" width="{w}" height="{w * 0.17}" fill="{fill}"/>')
    return out


def orange_blossom(cx, cy, s):
    """Two oranges with a cluster of white blossoms and leaves, Florida 2026."""
    leaf = '<path d="M0 0 C8 -10 22 -10 30 0 C22 8 8 8 0 0 Z" fill="#2f7d3a"/>'
    flower = "".join(
        f'<ellipse cx="0" cy="-5" rx="3.2" ry="5" fill="#ffffff" stroke="#c9c9c9" stroke-width=".6" '
        f'transform="rotate({a})"/>' for a in range(0, 360, 72)) + '<circle r="2" fill="#f2c230"/>'
    return (
        f'<g transform="translate({cx} {cy}) scale({s})">'
        f'<g transform="translate(-36 -24) rotate(-30)">{leaf}</g>'
        f'<g transform="translate(14 -26) rotate(-60)">{leaf}</g>'
        '<circle cx="-14" cy="6" r="22" fill="#f07c1f"/><circle cx="18" cy="12" r="18" fill="#ea6a17"/>'
        '<circle cx="-20" cy="0" r="7" fill="#ffffff" opacity=".18"/>'
        f'<g transform="translate(4 -14)">{flower}</g><g transform="translate(-8 -22) scale(.8)">{flower}</g>'
        f'<g transform="translate(14 -24) scale(.7)">{flower}</g></g>'
    )


def liberty_bell(cx, top, h, fill="#9aa1ab", opacity=None):
    """The Liberty Bell with its yoke and the crack running up from the lip."""
    s = h / 100
    op = f' opacity="{opacity}"' if opacity is not None else ""
    return (
        f'<g transform="translate({cx} {top}) scale({s})" fill="{fill}"{op}>'
        '<rect x="-34" y="0" width="68" height="10" rx="3"/>'
        '<rect x="-6" y="10" width="12" height="10"/>'
        '<path d="M-22 20 C-24 50 -30 74 -46 88 L46 88 C30 74 24 50 22 20 Z"/>'
        '<rect x="-48" y="86" width="96" height="10" rx="4"/>'
        '<path d="M6 96 L2 78 L8 66 L4 52" fill="none" stroke="#3b3f46" stroke-width="2.4"/></g>'
    )


def magnolia(cx, cy, r):
    """Mississippi's magnolia: white petals on a dark grey disc."""
    petals = "".join(
        f'<ellipse cx="0" cy="{-r * 0.42:.1f}" rx="{r * 0.24:.1f}" ry="{r * 0.44:.1f}" fill="#ffffff" '
        f'stroke="#9aa1ab" stroke-width=".6" transform="rotate({a})"/>' for a in range(0, 360, 60))
    leaves = "".join(
        f'<ellipse cx="0" cy="{-r * 0.62:.1f}" rx="{r * 0.16:.1f}" ry="{r * 0.3:.1f}" fill="#5f6b63" '
        f'transform="rotate({a})"/>' for a in range(30, 360, 120))
    return (f'<g transform="translate({cx} {cy})"><circle r="{r}" fill="#4a4f57"/>{leaves}{petals}'
            f'<circle r="{r * 0.16:.1f}" fill="#d6a84a"/></g>')


def tristar(cx, cy, r):
    """Tennessee's tristar: three white stars in a blue disc ringed white and red."""
    stars = "".join(star(cx + r * 0.42 * math.cos(math.radians(a)), cy + r * 0.42 * math.sin(math.radians(a)),
                         r * 0.3, "#ffffff", rot=a) for a in (-90, 30, 150))
    return (f'<circle cx="{cx}" cy="{cy}" r="{r * 1.25}" fill="#c8202e"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r * 1.1}" fill="#ffffff"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#1f3f9a"/>' + stars)


def moultrie_panel(x, y, w):
    """South Carolina 2026: Sgt Jasper raising the Moultrie 'Liberty' flag."""
    s = w / 100
    return (
        f'<g transform="translate({x} {y}) scale({s})">'
        '<rect width="100" height="100" fill="#ffffff" stroke="#2f5aa8" stroke-width="2"/>'
        '<path d="M0 0 H100 V44 C70 34 30 40 0 52 Z" fill="#d9333f"/>'
        + "".join(star(px, py, 4, "#ffffff") for px, py in ((10, 30), (20, 22), (82, 26), (92, 34)))
        + '<path d="M66 6 L70 6 L60 92 L56 92 Z" fill="#6b4b2a"/>'
          '<path d="M66 8 C48 2 26 14 4 22 L14 62 C34 52 52 44 62 46 Z" fill="#2f5aa8"/>'
          '<path d="M44 16 a8 8 0 1 0 6 12 a6 6 0 1 1 -6 -12 Z" fill="#ffffff"/>'
          '<text x="24" y="44" font-family="Georgia,serif" font-size="11" font-weight="700" fill="#ffffff" '
          'transform="rotate(-18 24 44)">LIBERTY</text>'
          '<circle cx="54" cy="52" r="5" fill="#f2d2b0"/>'
          '<path d="M48 58 h12 l4 22 h-20 Z" fill="#1f3f8a"/>'
          '<path d="M46 80 l-4 16 h6 l4 -14 Z M58 80 l4 16 h6 l-4 -16 Z" fill="#f4f1e6"/>'
          '<path d="M0 90 C30 84 70 86 100 90 V100 H0 Z" fill="#b9b9b9"/></g>'
    )


def okla_star(cx, cy, r):
    """The '46' star: white, navy keyline, the statehood number inside."""
    return (star(cx, cy, r, "#ffffff") +
            f'<polygon points="{star(cx, cy, r, "none").split(chr(34))[1]}" fill="none" stroke="#1c2559" stroke-width="2"/>'
            + text(cx, cy + r * 0.18, "46", r * 0.42, "#1c2559"))


def capitol_dome(x, y, s, fill):
    """The Kansas Statehouse dome with Ad Astra on top, in silhouette."""
    body = (
        '<rect x="0" y="70" width="100" height="30"/>'
        '<path d="M14 72 C14 40 30 26 50 26 C70 26 86 40 86 72 Z"/>'
        '<rect x="24" y="56" width="52" height="16"/>'
        '<rect x="38" y="14" width="24" height="14"/>'
        '<path d="M44 14 C44 6 56 6 56 14 Z"/><rect x="48.5" y="-6" width="3" height="14"/>'
        '<path d="M50 -14 L58 -10 L50 -6 Z"/>'
    )
    return g(x, y, s, fill, body)


def chile(x, y, s, fill, stem="#2f7d3a", rot=0):
    body = (f'<path d="M10 6 C30 4 46 20 52 46 C58 72 72 90 92 96 C64 100 40 86 28 62 '
            f'C18 42 8 24 10 6 Z"/><path d="M10 6 C6 0 12 -6 18 -2 L16 6 Z" fill="{stem}"/>')
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})" fill="{fill}">{body}</g>'


def wright_flyer(x, y, s, stroke):
    """The 1903 Flyer drawn as a line sketch, as on North Carolina's plate."""
    return (
        f'<g transform="translate({x} {y}) scale({s})" fill="none" stroke="{stroke}" stroke-width="2.4">'
        '<path d="M0 10 L100 4 M0 26 L100 20"/>'
        + "".join(f'<path d="M{x0} {10 - x0 * 0.06:.1f} L{x0} {26 - x0 * 0.06:.1f}"/>' for x0 in (8, 30, 52, 74, 96))
        + '<path d="M2 10 L2 26 M14 16 L4 40 M86 12 L104 36"/>'
          '<path d="M100 4 L120 0 L120 18 L100 20"/></g>'
    )


def pine_row(x0, x1, base, h, fill, step=7, seed=3):
    """A ragged band of conifers, for forest edges along the bottom of a plate."""
    out, i, x = [], seed, x0
    while x < x1:
        hh = h * (0.7 + 0.3 * ((i * 37) % 11) / 10)
        out.append(fir(x, base, hh, hh * 0.42, fill))
        x += step * (0.8 + 0.4 * ((i * 53) % 7) / 6)
        i += 1
    return "".join(out)


def low_poly_hills(y, colors, seed=1):
    """Nevada 2024: a band of faceted triangles in desert colours."""
    out = []
    n = 0
    for col in range(0, 320, 20):
        for row, top in enumerate((y, y + 14, y + 28)):
            c = colors[(col // 20 * 3 + row + seed) % len(colors)]
            jitter = ((col * 7 + row * 13) % 9) - 4
            out.append(f'<polygon points="{col - 10},{top + 14 + jitter} {col + 10},{top + jitter} '
                       f'{col + 30},{top + 14 + jitter}" fill="{c}"/>')
            out.append(f'<polygon points="{col + 10},{top + jitter} {col + 30},{top + 14 + jitter} '
                       f'{col + 30},{top - 4}" fill="{colors[(col + row + seed + 1) % len(colors)]}" opacity=".85"/>')
            n += 1
    return f'<g>{"".join(out)}<rect y="{y + 42}" width="300" height="40" fill="{colors[0]}"/></g>'


def old_man(cx, cy, s, fill):
    """New Hampshire's Old Man of the Mountain, in profile, in a small oval."""
    return (
        f'<g transform="translate({cx} {cy}) scale({s})">'
        f'<ellipse rx="22" ry="30" fill="#ffffff" stroke="{fill}" stroke-width="2"/>'
        f'<path d="M6 -24 L-4 -18 L-2 -10 L-12 -4 L-6 2 L-12 8 L-4 12 L-8 20 L4 26 L12 20 L12 -20 Z" '
        f'fill="{fill}"/></g>'
    )


def skyline(x, y, s, fill, opacity=None):
    towers = ((0, 46), (12, 30), (24, 56), (34, 22), (46, 40), (58, 12), (70, 44), (82, 34))
    body = "".join(
        f'<rect x="{bx}" y="{100 - bh}" width="10" height="{bh}"/>' for bx, bh in towers
    ) + '<polygon points="58,12 63,0 68,12"/>'
    return g(x, y, s, fill, body, opacity)


SPECS = []

# Every US design below was redrawn side by side with a photo or official
# image of the state's current standard passenger plate (late 2026).

SPECS.append(dict(
    slug="alabama", state="Alabama", design="Gulf Coast Sunset",
    defs=linear("alabama-sky", [("0", "#6d9ed6", None), ("0.34", "#f4cf72", None),
                                ("0.56", "#f29a3e", None), ("0.66", "#e5793a", None), ("1", "#e5793a", None)]),
    face="url(#alabama-sky)",
    art=(
        '<rect y="96" width="300" height="20" fill="#3d6ea6"/>'
        '<rect y="99" width="300" height="2" fill="#f4cf72" opacity=".6"/>'
        '<path d="M0 116 C80 110 200 114 300 112 L300 150 L0 150 Z" fill="#ecd3a0"/>'
        # weathered dune fence and sea oats on the left
        + "".join(f'<rect x="{6 + i * 9}" y="{92 + i * 2}" width="2.4" height="{30 - i * 2}" fill="#5b4636"/>'
                  for i in range(5))
        + '<path d="M4 102 L50 112" stroke="#5b4636" stroke-width="1.6"/>'
        + "".join(f'<path d="M{x} 128 q-3 -16 4 -30" fill="none" stroke="#7a6a3a" stroke-width="1.3"/>'
                  for x in (12, 20, 28, 40, 58))
    ),
    name="ALABAMA", name_fill="#1d2b4a", name_size=21, name_ls=1.4, name_weight="400",
    name_family=SERIF, name_y=27,
    serial=None,
    serial_extra=[tall_serial(150, 118, "1A23B4C", 54, "#141414", length=246, stretch=1.62, weight="500")],
    slogan="www.alabama.travel", slogan_fill="#1d2b4a", slogan_size=9, slogan_ls=0.6,
    slogan_weight="500", slogan_y=141,
    rim="#5c5f66", rim_opacity=".4",
))

SPECS.append(dict(
    slug="alaska", state="Alaska", design="The Last Frontier",
    face="#e9b93c",
    art=alaska_flag(135, 66, 32),
    name="ALASKA", name_fill="#1c2b5e", name_size=25, name_ls=2.4, name_weight="400",
    name_family=SERIF, name_y=34,
    serial=None,
    serial_extra=[split_serial(("JHT", 72, 108), ("482", 226, 104), 116, 54, "#1c2b5e", 1.62, "500")],
    slogan="THE LAST FRONTIER", slogan_fill="#1c2b5e", slogan_size=13, slogan_ls=1.4,
    slogan_weight="500", slogan_y=139,
    rim="#1c2b5e", rim_opacity=".7",
))

SPECS.append(dict(
    slug="arizona", state="Arizona", design="Desert Sunset Plate",
    defs=linear("arizona-sky", [("0", "#2bc3d8", None), ("0.3", "#ffffff", None), ("1", "#ffffff", None)]),
    face="url(#arizona-sky)",
    art=(
        '<rect y="108" width="300" height="42" fill="#f6b52e"/>'
        '<rect y="128" width="300" height="22" fill="#f08a2a"/>'
        + ridge([(0, 150), (0, 122), (24, 118), (50, 106), (66, 112), (84, 104), (108, 118),
                 (140, 122), (300, 124), (300, 150)], "#5a2a8c")
        + saguaro(10, 72, 0.6, "#5a2a8c")
        + saguaro(176, 112, 0.18, "#5a2a8c") + saguaro(288, 114, 0.14, "#5a2a8c")
    ),
    name="ARIZONA", name_fill="#1b8fc0", name_size=22, name_ls=2, name_y=28,
    serial=None,
    serial_extra=[tall_serial(156, 104, "CKV7428", 52, "#7a1c2b", length=232, stretch=1.45, weight="500")],
    slogan="GRAND CANYON STATE", slogan_fill="#1aa3b8", slogan_size=12, slogan_ls=0.4,
    slogan_family=CONDENSED, slogan_x=212, slogan_y=136,
    rim="#1b8fc0", rim_opacity=".5",
))

SPECS.append(dict(
    slug="arkansas", state="Arkansas", design="Diamond State Plate",
    defs=linear("arkansas-face", [("0", "#b9c8f2", None), ("0.6", "#ffffff", None), ("1", "#f4f6ff", None)]),
    face="url(#arkansas-face)",
    art=(
        '<g opacity=".85"><polygon points="150,54 178,66 166,100 150,116 134,100 122,66" fill="#dfe2e8"/>'
        '<polygon points="122,66 178,66 166,100 134,100" fill="#c9cdd6"/>'
        '<path d="M122 66 L150 54 L178 66 M134 100 L150 66 L166 100 M150 66 L150 116" fill="none" '
        'stroke="#ffffff" stroke-width="1.2"/></g>'
    ),
    name=None,
    serial=None,
    serial_extra=[
        squeeze(150, 38, "Arkansas", 32, "#b3202e", 140, weight="800"),
        split_serial(("ABC", 72, 104), ("12D", 228, 104), 116, 52, "#141414", 1.6, "500"),
    ],
    slogan="The Natural State", slogan_fill="#9a1f2b", slogan_size=15, slogan_ls=0,
    slogan_family=CONDENSED, slogan_y=140,
    rim="#7a8bb8", rim_opacity=".5",
))

SPECS.append(dict(
    slug="california", state="California", design="White Standard",
    face="#fbfbf8",
    name="California", name_fill="#c8102e", name_size=27, name_ls=0, name_y=32, name_weight="400",
    name_family="'Brush Script MT','Segoe Script',cursive", name_style="italic",
    serial=None,
    serial_extra=[tall_serial(150, 116, "130ABK1", 56, "#1b2f6e", length=244, stretch=1.6, weight="500")],
    slogan="dmv.ca.gov", slogan_fill="#1b2f6e", slogan_size=10, slogan_ls=1.2, slogan_weight="500",
    slogan_y=139,
    rim="#8a9098", rim_opacity=".45",
))

SPECS.append(dict(
    slug="colorado", state="Colorado", design="Green Mountains",
    face="#f7f9f6",
    art=(
        '<rect width="300" height="64" fill="#1f5a3a"/>'
        + ridge([(0, 64), (0, 44), (20, 30), (34, 40), (56, 18), (74, 34), (96, 22), (118, 38),
                 (140, 16), (162, 34), (186, 20), (208, 36), (230, 14), (252, 32), (276, 22),
                 (300, 36), (300, 64)], "#ffffff")
        + ridge([(0, 64), (0, 54), (40, 46), (80, 56), (130, 44), (180, 56), (230, 46), (300, 56),
                 (300, 64)], "#e3ebe5")
        + '<rect y="64" width="300" height="86" fill="#f7f9f6"/>'
    ),
    name=None,
    serial=None,
    serial_extra=[split_serial(("DIA", 82, 120), ("J37", 222, 114), 118, 56, "#1f5a3a", 1.5, "500"),
                  '<circle cx="150" cy="96" r="4" fill="#1f5a3a"/>'],
    slogan="COLORADO", slogan_fill="#1f5a3a", slogan_size=20, slogan_ls=1.6, slogan_y=141,
    rim="#1f5a3a", rim_opacity=".8",
))

SPECS.append(dict(
    slug="connecticut", state="Connecticut", design="Constitution State",
    defs=linear("connecticut-face", [("0", "#3f86d0", None), ("0.55", "#e9f1fa", None), ("1", "#ffffff", None)]),
    face="url(#connecticut-face)",
    art=state_shape("Connecticut", 16, 12, 26, fill="#16306a"),
    name="Connecticut", name_fill="#16306a", name_size=23, name_ls=0, name_weight="400",
    name_family=SERIF, name_y=31,
    serial=None,
    serial_extra=[split_serial(("AB", 54, 72), ("12345", 196, 168), 116, 56, "#16306a", 1.55, "500"),
                  '<circle cx="100" cy="94" r="3.4" fill="#16306a"/>'],
    slogan="Constitution State", slogan_fill="#16306a", slogan_size=15, slogan_ls=0, slogan_weight="400",
    slogan_family=SERIF, slogan_y=140,
    rim="#16306a", rim_opacity=".75",
))

SPECS.append(dict(
    slug="delaware", state="Delaware", design="Gold Standard",
    face="#1d1f38",
    name="THE FIRST STATE", name_fill="#d8b35c", name_size=14, name_ls=1.8, name_y=24,
    serial=None,
    serial_extra=[tall_serial(150, 112, "123456", 56, "#d8b35c", length=230, stretch=1.6, weight="500")],
    slogan="DELAWARE", slogan_fill="#d8b35c", slogan_size=20, slogan_ls=2, slogan_y=140,
    rim="#d8b35c", rim_opacity=".9",
))

DC_NAVY, DC_RED = "#1a2a8c", "#c8202e"

SPECS.append(dict(
    slug="district-of-columbia", state="District of Columbia",
    design="Taxation Without Representation",
    face="#fbfbfb",
    art=(f'<rect x="10" y="30" width="280" height="2.6" fill="{DC_RED}"/>'
         f'<rect x="10" y="121" width="280" height="2.6" fill="{DC_RED}"/>'
         + dc_flag(114, 66, 30)),
    name="WASHINGTON, DC", name_fill=DC_NAVY, name_size=17, name_ls=0.4, name_y=25,
    serial=None,
    serial_extra=[split_serial(("FN", 58, 64), ("9713", 210, 124), 114, 54, DC_NAVY, 1.55, "500")],
    slogan="END TAXATION WITHOUT REPRESENTATION", slogan_fill=DC_NAVY, slogan_size=12.5, slogan_ls=0,
    slogan_family=CONDENSED, slogan_y=141,
    rim="#8a9098", rim_opacity=".45",
))

FL_GREEN = "#237a5e"

SPECS.append(dict(
    slug="florida", state="Florida", design="Orange Blossom",
    face="#dcefe9",
    art=state_shape("Florida", 86, 12, 132, fill="#c3e3da") + orange_blossom(150, 96, 0.62),
    name="FLORIDA", name_fill="#3d6b62", name_size=19, name_ls=1.6, name_y=26,
    serial=None,
    serial_extra=[split_serial(("ABC", 66, 104), ("D12", 236, 104), 114, 54, FL_GREEN, 1.6, "500")],
    slogan="SUNSHINE STATE", slogan_fill=FL_GREEN, slogan_size=15, slogan_ls=0.8, slogan_y=141,
    rim="#9ab8b0", rim_opacity=".6",
))

SPECS.append(dict(
    slug="georgia", state="Georgia", design="Standard Plate",
    face="#f7f6f1",
    name="GEORGIA", name_fill="#1a1a1a", name_size=19, name_ls=1.6, name_weight="400",
    name_family=SERIF, name_y=26,
    serial=None,
    serial_extra=[tall_serial(150, 112, "TDA9755", 54, "#1a1a1a", length=250, stretch=1.6, weight="500")],
    slogan="BRYAN", slogan_fill="#1a1a1a", slogan_size=14, slogan_ls=1.2, slogan_y=138,
    rim="#8a9098", rim_opacity=".45",
))

SPECS.append(dict(
    slug="hawaii", state="Hawaii", design="Rainbow Plate",
    face="#ffffff",
    art='<g opacity=".75">' + "".join(
        f'<path d="M-6 150 A 156 {116 - i * 7} 0 0 1 306 150" fill="none" stroke="{c}" stroke-width="7"/>'
        for i, c in enumerate(("#ef4a4a", "#f39a3a", "#f6d33f", "#5dbb63", "#3f8fd6", "#8a5cc8"))
    ) + "</g>",
    name="HAWAIʻI", name_fill="#111111", name_size=22, name_ls=1, name_y=29,
    serial=None,
    serial_extra=[split_serial(("ABC", 76, 120), ("123", 222, 120), 118, 56, "#111111", 1.62, "600")],
    slogan="ALOHA STATE", slogan_fill="#111111", slogan_size=17, slogan_ls=0.8, slogan_y=142,
    rim="#8a9098", rim_opacity=".45",
))

SPECS.append(dict(
    slug="idaho", state="Idaho", design="Scenic Idaho",
    defs=linear("idaho-top", [("0", "#d9262b", None), ("0.6", "#e8494c", None), ("1", "#ffffff", None)]),
    face="#ffffff",
    art=(
        '<rect width="300" height="40" fill="url(#idaho-top)"/>'
        + ridge([(0, 150), (0, 112), (20, 100), (40, 108), (62, 94), (86, 106), (110, 92), (138, 104),
                 (164, 96), (190, 108), (214, 94), (240, 104), (266, 96), (300, 106), (300, 150)], "#8fb8e8")
        + '<g fill="#ffffff">'
        + "".join(f'<polygon points="{x},{y} {x + 6},{y + 6} {x - 6},{y + 6}"/>'
                  for x, y in ((62, 94), (110, 92), (164, 96), (214, 94), (266, 96)))
        + "</g>"
        + pine_row(-4, 304, 132, 22, "#1d3a8a")
        + '<rect y="130" width="300" height="20" fill="#1d3a8a"/>'
    ),
    name=None,
    serial=None,
    serial_extra=[
        text(118, 30, "Scenic", 18, "#ffffff", weight="400", style="italic", family=SERIF, anchor="end"),
        text(122, 30, "IDAHO", 24, "#ffffff", weight="700", family=SERIF, anchor="start"),
        tall_serial(150, 112, "1A 23456", 52, "#111111", length=226, stretch=1.6, weight="500"),
    ],
    slogan="FAMOUS POTATOES", slogan_fill="#ffffff", slogan_size=11, slogan_ls=1, slogan_weight="400",
    slogan_family=SERIF, slogan_y=143,
    rim="#1d3a8a", rim_opacity=".6",
))

SPECS.append(dict(
    slug="illinois", state="Illinois", design="Land of Lincoln",
    defs=linear("illinois-sky", [("0", "#ffffff", None), ("0.5", "#cfe3f6", None), ("1", "#9cc6ec", None)]),
    face="url(#illinois-sky)",
    art=(
        skyline(56, 36, 0.9, "#ffffff", ".95")
        + '<g fill="#8a8f97" opacity=".8"><path d="M0 150 C4 128 18 118 34 114 L40 106 C30 100 26 88 28 74 '
          'C30 58 40 50 52 52 C64 54 70 66 68 82 C66 94 60 104 52 108 L56 114 C72 118 84 128 88 150 Z"/>'
          '<path d="M30 88 C34 104 44 112 50 110 C58 108 66 98 67 86 C60 96 40 98 30 88 Z" fill="#5f646c"/>'
          '<path d="M28 70 C30 54 44 46 58 52 C50 50 36 56 32 72 Z" fill="#5f646c"/></g>'
        + dome(232, 34, 0.6, "#ffffff", ".95")
    ),
    name="ILLINOIS", name_fill="#2a3a6a", name_size=22, name_ls=1.6, name_weight="400",
    name_family=SERIF, name_y=29,
    serial=None,
    serial_extra=[split_serial(("DC", 70, 70), ("20314", 200, 168), 116, 54, "#8a1f3a", 1.6, "500")],
    slogan="LAND OF LINCOLN", slogan_fill="#2a3a6a", slogan_size=13, slogan_ls=0.8, slogan_weight="400",
    slogan_family=SERIF, slogan_y=141,
    rim="#8a9098", rim_opacity=".45",
))

SPECS.append(dict(
    slug="indiana", state="Indiana", design="Covered Bridge",
    defs=linear("indiana-sky", [("0", "#4aa0e0", None), ("0.45", "#e8f3fb", None), ("1", "#ffffff", None)]),
    face="url(#indiana-sky)",
    art=(
        '<path d="M0 132 C40 112 90 120 130 126 C170 132 220 112 300 120 L300 150 L0 150 Z" fill="#8cc46a"/>'
        + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>' for x, y, r, c in (
            (14, 122, 14, "#5aa84a"), (34, 128, 10, "#7cc25c"), (270, 120, 13, "#5aa84a"),
            (290, 126, 11, "#7cc25c"), (110, 128, 8, "#7cc25c"), (196, 130, 8, "#5aa84a")))
        + '<path d="M120 142 C140 136 160 136 182 142 L182 150 L120 150 Z" fill="#59a6e0"/>'
        # the red covered bridge
        + '<rect x="122" y="128" width="58" height="12" fill="#c0392b"/>'
          '<path d="M118 128 L151 118 L184 128 Z" fill="#8e2a20"/>'
          '<rect x="126" y="131" width="50" height="3" fill="#7a1f18"/>'
    ),
    name="INDIANA", name_fill="#2a3f8a", name_size=22, name_ls=1.6, name_weight="400",
    name_family=SERIF, name_y=28,
    serial=None,
    serial_extra=[tall_serial(150, 110, "123ABC", 52, "#1c2f6e", length=224, stretch=1.6, weight="500")],
    slogan=None,
    rim="#8a9098", rim_opacity=".45",
))

SPECS.append(dict(
    slug="iowa", state="Iowa", design="Iowa Skyline",
    defs=linear("iowa-field", [("0", "#ffffff", None), ("0.6", "#ffffff", None), ("0.78", "#d9ec7a", None),
                               ("1", "#e8d74a", None)]),
    face="url(#iowa-field)",
    art=(
        # city skyline and a farmstead with a wind turbine, in pale blue
        '<g fill="#8ec5e8">'
        + "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{44 - y + 4}"/>' for x, y, w in (
            (6, 18, 14), (22, 10, 10), (34, 22, 16), (52, 14, 12), (66, 24, 18), (86, 20, 10)))
        + '<rect x="0" y="40" width="300" height="10"/>'
          '<path d="M200 40 L200 26 L214 18 L228 26 L228 40 Z"/><rect x="232" y="16" width="10" height="24"/>'
          '<path d="M232 16 q5 -8 10 0 Z"/><rect x="262" y="10" width="2" height="30"/>'
          '<path d="M263 10 l14 -6 l1 2 Z M263 10 l-8 12 l-2 -1 Z M263 10 l-4 -14 l2 0 Z"/></g>'
        + "".join(f'<path d="M{x} 150 l2 -16" stroke="#7aa63a" stroke-width="1.2"/>' for x in range(2, 300, 5))
    ),
    name="IOWA", name_fill="#3a8fd0", name_size=24, name_ls=2, name_y=36,
    serial=None,
    serial_extra=[split_serial(("NSW", 82, 110), ("026", 220, 104), 116, 56, "#141414", 1.55, "500")],
    slogan="CARROLL", slogan_fill="#141414", slogan_size=14, slogan_ls=1.4, slogan_y=141,
    rim="#8a9098", rim_opacity=".45",
))

SPECS.append(dict(
    slug="kansas", state="Kansas", design="To the Stars",
    defs=linear("kansas-sky", [("0", "#b9c7d6", None), ("0.42", "#ffffff", None), ("0.7", "#fbe6a8", None),
                               ("1", "#f2b84a", None)]),
    face="url(#kansas-sky)",
    art=capitol_dome(2, 96, 0.5, "#1f2b40"),
    name="KANSAS", name_fill="#3a3f47", name_size=22, name_ls=2, name_y=29,
    serial=None,
    serial_extra=[tall_serial(164, 110, "024ADK5", 52, "#111111", length=212, stretch=1.6, weight="600")],
    slogan="to the stars", slogan_fill="#1f2b40", slogan_size=16, slogan_ls=0.4, slogan_weight="400",
    slogan_family=SERIF, slogan_style="italic", slogan_x=164, slogan_y=140,
    rim="#1f2b40", rim_opacity=".5",
))

KY_BLUE = "#2a62c4"

SPECS.append(dict(
    slug="kentucky", state="Kentucky", design="Bluegrass State",
    defs=linear("kentucky-face", [("0", "#ffffff", None), ("0.6", "#ffffff", None), ("1", "#3aa5e8", None)]),
    face="url(#kentucky-face)",
    art=state_shape("Kentucky", 10, 64, 60, fill="#ffffff", stroke="#2a62c4", sw=1.4),
    name=None,
    serial=None,
    serial_extra=[
        text(150, 13, "BLUEGRASS STATE", 5.5, KY_BLUE, ls=0.6),
        text(150, 33, "KENTUCKY", 22, KY_BLUE, weight="400", family=SERIF, ls=1.6),
        tall_serial(194, 114, "KNT418", 52, KY_BLUE, length=172, stretch=1.65, weight="500"),
        f'<rect x="96" y="124" width="108" height="16" fill="#1f56b8"/>',
        text(150, 137, "PERRY", 12, "#ffffff", ls=1.2),
    ],
    slogan=None,
    rim="#8a9098", rim_opacity=".45",
))

SPECS.append(dict(
    slug="louisiana", state="Louisiana", design="Sportsman's Paradise",
    face="#f7f8fa",
    art=('<circle cx="150" cy="90" r="13" fill="#ffffff" stroke="#a3192e" stroke-width="1.4"/>'
         '<path d="M140 92 C144 82 156 82 160 92 Z" fill="#a3192e"/>'
         + text(150, 100, "AMERICA250", 3.8, "#1a2a5a")),
    name="Louisiana", name_fill="#a3192e", name_size=27, name_ls=0, name_weight="400",
    name_family="'Brush Script MT','Segoe Script',cursive", name_style="italic", name_y=32,
    serial=None,
    serial_extra=[split_serial(("228", 72, 104), ("HWH", 230, 106), 116, 54, "#1a2a5a", 1.6, "600")],
    slogan="Sportsman's Paradise", slogan_fill="#a3192e", slogan_size=15, slogan_ls=0, slogan_weight="400",
    slogan_family=SERIF, slogan_y=140,
    rim="#1a2a5a", rim_opacity=".8",
))

ME_NAVY, ME_GREEN = "#102a4c", "#1e5a32"

SPECS.append(dict(
    slug="maine", state="Maine", design="Vacationland",
    face="#ffffff",
    art=(f'<rect x="250" y="14" width="30" height="8" fill="{ME_NAVY}"/>'
         f'<rect x="250" y="128" width="30" height="8" fill="{ME_NAVY}"/>'
         + text(265, 20.4, "MONTH", 4.4, "#ffffff") + text(265, 134.4, "YEAR", 4.4, "#ffffff")),
    name="MAINE", name_fill=ME_GREEN, name_size=24, name_ls=1, name_y=31,
    serial=None,
    serial_extra=[
        # white dies with a navy keyline, as the 2025 plate prints them
        f'<g stroke="{ME_NAVY}" stroke-width="5" stroke-linejoin="round">'
        + tall_serial(150, 114, "4821 KT", 54, ME_NAVY, length=236, stretch=1.5, weight="600") + "</g>",
        tall_serial(150, 114, "4821 KT", 54, ME_NAVY, length=236, stretch=1.5, weight="600"),
    ],
    slogan="VACATIONLAND", slogan_fill=ME_GREEN, slogan_size=19, slogan_ls=1, slogan_y=142,
    over=(f'<rect x="4" y="4" width="292" height="142" rx="12" fill="none" stroke="{ME_NAVY}" '
          f'stroke-width="5"/>'),
    rim=ME_NAVY, rim_opacity="0",
))


def md_flag_wave():
    """Maryland's flag rippling across the bottom of the plate, quarters and all."""
    cells = []
    for i in range(4):
        x = i * 75
        if i % 2 == 0:
            for j in range(9):
                cells.append(f'<polygon points="{x + j * 9.5 - 8:.1f},0 {x + j * 9.5 + 1.5:.1f},0 '
                             f'{x + j * 9.5 - 12:.1f},60 {x + j * 9.5 - 21.5:.1f},60" '
                             f'fill="{"#f0c33c" if j % 2 == 0 else "#141414"}"/>')
        else:
            cells.append(f'<rect x="{x}" y="0" width="75" height="60" fill="#c8102e"/>'
                         f'<rect x="{x}" y="24" width="75" height="10" fill="#ffffff"/>'
                         f'<rect x="{x + 33}" y="0" width="10" height="60" fill="#ffffff"/>')
    return ('<clipPath id="maryland-wave"><path d="M0 104 C60 86 120 118 180 100 C230 86 270 96 300 92 '
            'L300 150 L0 150 Z"/></clipPath>'
            f'<g clip-path="url(#maryland-wave)" opacity=".9"><g transform="translate(0 92)">'
            f'{"".join(cells)}</g></g>')


SPECS.append(dict(
    slug="maryland", state="Maryland", design="Maryland Flag",
    face="#f4f4f2",
    art=md_flag_wave(),
    name="Maryland", name_fill="#b3262f", name_size=22, name_ls=0, name_weight="400",
    name_family=SERIF, name_style="italic", name_y=27,
    serial=None,
    serial_extra=[tall_serial(150, 106, "7DC0657", 52, "#141414", length=250, stretch=1.55, weight="500")],
    slogan=None,
    rim="#8a9098", rim_opacity=".45",
))

SPECS.append(dict(
    slug="massachusetts", state="Massachusetts", design="Spirit of America",
    face="#f7f7f5",
    name="Massachusetts", name_fill="#1f5fbf", name_size=25, name_ls=0, name_weight="700",
    name_family=SERIF, name_style="italic", name_y=31,
    serial=None,
    serial_extra=[tall_serial(150, 114, "1ABC23", 54, "#d62828", length=228, stretch=1.6, weight="500")],
    slogan="The Spirit of America", slogan_fill="#1f5fbf", slogan_size=16, slogan_ls=0,
    slogan_weight="400", slogan_family=SERIF, slogan_style="italic", slogan_y=140,
    rim="#8a9098", rim_opacity=".45",
))

SPECS.append(dict(
    slug="michigan", state="Michigan", design="Pure Michigan",
    face="#ffffff",
    art=('<path d="M0 122 C80 110 200 132 300 114 L300 150 L0 150 Z" fill="#1d5fc8"/>'
         '<path d="M0 118 C80 106 200 128 300 110" fill="none" stroke="#7fb0ec" stroke-width="3"/>'),
    name=None,
    serial=None,
    serial_extra=[
        text(118, 26, "PURE", 13, "#1a2a5a", weight="500", ls=1.2, anchor="end"),
        text(140, 30, "M", 24, "#1d5fc8", weight="400", family=SERIF, style="italic"),
        text(151, 26, "ICHIGAN", 13, "#1a2a5a", weight="500", ls=1.2, anchor="start"),
        split_serial(("DNJ", 76, 108), ("0955", 214, 128), 112, 52, "#1d4fb8", 1.6, "600"),
    ],
    slogan="michigan.org", slogan_fill="#ffffff", slogan_size=13, slogan_ls=0.4, slogan_weight="600",
    slogan_y=142,
    rim="#8a9098", rim_opacity=".45",
))

SPECS.append(dict(
    slug="minnesota", state="Minnesota", design="Explore Minnesota",
    defs=linear("minnesota-lake", [("0", "#ffffff", None), ("0.62", "#ffffff", None), ("1", "#7fd0e6", None)]),
    face="url(#minnesota-lake)",
    art=(
        '<rect x="10" y="8" width="280" height="24" fill="#3db7c9"/>'
        + pine_row(226, 290, 32, 18, "#1d4a3a", step=6)
        + state_shape("Minnesota", 140, 72, 22, fill="#1c2b5e")
    ),
    name=None,
    serial=None,
    serial_extra=[
        text(46, 28, "EXPLORE", 8, "#1c2b5e", ls=0.6),
        text(128, 29, "Minnesota", 22, "#1c2b5e", weight="400", family=SERIF),
        text(196, 29, ".com", 12, "#1c2b5e", weight="400", family=SERIF, anchor="start"),
        split_serial(("AYP", 72, 108), ("197", 222, 104), 116, 56, "#111111", 1.55, "500"),
    ],
    slogan="10,000 lakes", slogan_fill="#1c2b5e", slogan_size=15, slogan_ls=0, slogan_weight="400",
    slogan_family=SERIF, slogan_y=140,
    rim="#8a9098", rim_opacity=".45",
))

SPECS.append(dict(
    slug="mississippi", state="Mississippi", design="Magnolia",
    face="#f2f3f4",
    art=magnolia(150, 82, 19),
    name="MISSISSIPPI", name_fill="#6b707a", name_size=18, name_ls=1.4, name_weight="400",
    name_family=SERIF, name_y=26,
    serial=None,
    serial_extra=[split_serial(("PJB", 72, 108), ("228", 228, 104), 112, 52, "#3a4560", 1.6, "500")],
    slogan="PIKE", slogan_fill="#3a4560", slogan_size=15, slogan_ls=1.6, slogan_y=140,
    rim="#8a9098", rim_opacity=".45",
))

SPECS.append(dict(
    slug="missouri", state="Missouri", design="Bicentennial",
    face="#f6f7fa",
    art=(
        '<rect width="300" height="7" fill="#c8202e"/>'
        '<circle cx="150" cy="80" r="34" fill="none" stroke="#c7cde0" stroke-width="2"/>'
        '<circle cx="150" cy="80" r="26" fill="none" stroke="#d6dbe9" stroke-width="1.4"/>'
        + "".join(f'<path d="M0 {126 + i * 6} q25 -5 50 0 t50 0 t50 0 t50 0 t50 0 t50 0" fill="none" '
                  f'stroke="{c}" stroke-width="2.6"/>' for i, c in enumerate(("#c8202e", "#2a3f8a", "#c8202e", "#2a3f8a")))
    ),
    name=None,
    serial=None,
    serial_extra=[
        text(150, 24, "MISSOURI", 17, "#2a3f8a", weight="500", ls=1.4),
        text(150, 32, "BICENTENNIAL", 6.5, "#2a3f8a", weight="600", ls=1),
        split_serial(("XD1", 74, 104), ("E0W", 226, 104), 112, 54, "#2a3f8a", 1.55, "500"),
        text(150, 124, "1821 ★ 2021", 7, "#2a3f8a", weight="600", ls=0.6),
    ],
    slogan=None,
    rim="#8a9098", rim_opacity=".45",
))

MT_NAVY = "#1f2a7a"

SPECS.append(dict(
    slug="montana", state="Montana", design="Treasure State",
    face=MT_NAVY,
    # the state's own outline runs the full plate as its border
    art=state_shape("Montana", 10, 10, 280, stroke="#ffffff", sw=2.2, h=132),
    name="TREASURE STATE", name_fill="#ffffff", name_size=13, name_ls=1, name_x=130, name_y=25,
    serial=None,
    serial_extra=[
        tall_serial(46, 106, "6", 50, "#ffffff", length=22, stretch=1.6, weight="500"),
        '<path d="M62 70 l6 4 l6 -4 l-2 8 l-4 6 l-4 -6 Z" fill="#ffffff"/>',
        tall_serial(172, 106, "68450B", 50, "#ffffff", length=186, stretch=1.6, weight="500"),
    ],
    slogan="MONTANA", slogan_fill="#ffffff", slogan_size=15, slogan_ls=1.4, slogan_y=128,
    rim=MT_NAVY, rim_opacity="0",
))

NE_NAVY = "#1f3474"

SPECS.append(dict(
    slug="nebraska", state="Nebraska", design="Nebraska 2023",
    face="#fbfbfb",
    art=('<g fill="none" stroke="#d3d6dc" stroke-width="2.4">'
         '<path d="M20 120 C60 80 100 110 140 70 C170 40 220 60 260 30"/>'
         '<path d="M30 140 C80 110 120 130 170 96 C210 70 250 90 290 70"/>'
         '<circle cx="230" cy="80" r="26"/><path d="M40 60 C70 40 110 52 120 30"/></g>'
         f'<rect x="230" y="12" width="20" height="16" fill="#2a6fd0"/>'
         + text(240, 25, "3", 13, "#ffffff")),
    name="NEBRASKA", name_fill=NE_NAVY, name_size=20, name_ls=1.2, name_y=27,
    serial=None,
    serial_extra=[split_serial(("APD", 82, 112), ("718", 220, 104), 116, 56, NE_NAVY, 1.55, "500"),
                  text(26, 140, "2023", 8, NE_NAVY)],
    slogan=None,
    rim=NE_NAVY, rim_opacity=".7",
))

SPECS.append(dict(
    slug="nevada", state="Nevada", design="Home Means Nevada",
    defs=linear("nevada-sky", [("0", "#3b8fd6", None), ("1", "#a8d3f0", None)]),
    face="url(#nevada-sky)",
    art=(
        ridge([(0, 150), (0, 110), (30, 96), (52, 104), (80, 86), (104, 98), (130, 90), (160, 102),
               (190, 88), (220, 100), (250, 90), (300, 104), (300, 150)], "#c9cfd8")
        + low_poly_hills(108, ("#e8a33a", "#f2c24a", "#d6672f", "#b9472a", "#7fa04a", "#e88a3a"))
    ),
    name="NEVADA", name_fill="#1a1f3a", name_size=24, name_ls=1.4, name_weight="700",
    name_family=SERIF, name_y=30,
    serial=None,
    serial_extra=[split_serial(("245", 74, 104), ("X64", 224, 104), 112, 52, "#111111", 1.6, "500"),
                  '<rect x="147" y="84" width="6" height="7" fill="#111111"/>'],
    slogan="Home Means Nevada", slogan_fill="#1a1f3a", slogan_size=13, slogan_ls=0.2,
    slogan_weight="700", slogan_family=SERIF, slogan_y=142,
    rim="#1a1f3a", rim_opacity=".5",
))

NH_GREEN = "#1d5a3a"

SPECS.append(dict(
    slug="new-hampshire", state="New Hampshire", design="Live Free or Die",
    face="#f7f8f6",
    art=ridge([(0, 150), (0, 118), (60, 100), (110, 114), (170, 96), (230, 112), (300, 100), (300, 150)],
              "#e3e8e4") + old_man(150, 84, 0.62, NH_GREEN),
    name="LIVE FREE OR DIE", name_fill=NH_GREEN, name_size=15, name_ls=0.6, name_y=24,
    serial=None,
    serial_extra=[
        split_serial(("299", 74, 104), ("9873", 220, 118), 112, 52, NH_GREEN, 1.6, "500"),
        text(116, 130, "New", 12, NH_GREEN, weight="400", family=SERIF, style="italic", anchor="end"),
        text(150, 142, "HAMPSHIRE", 17, NH_GREEN, weight="400", family=SERIF, ls=0.6),
    ],
    slogan=None,
    rim="#8a9098", rim_opacity=".45",
))

SPECS.append(dict(
    slug="new-jersey", state="New Jersey", design="Garden State",
    defs=linear("new-jersey-face", [("0", "#ece3a0", None), ("1", "#f8f3d6", None)]),
    face="url(#new-jersey-face)",
    art=state_shape("New Jersey", 142, 64, 15, fill="#141414"),
    name="New Jersey", name_fill="#141414", name_size=23, name_ls=0, name_weight="700",
    name_family=SERIF, name_y=29,
    serial=None,
    serial_extra=[split_serial(("C90", 74, 108), ("ELE", 222, 110), 114, 56, "#141414", 1.55, "500")],
    slogan="Garden State", slogan_fill="#141414", slogan_size=17, slogan_ls=0, slogan_y=141,
    rim="#8a8460", rim_opacity=".5",
))

SPECS.append(dict(
    slug="new-mexico", state="New Mexico", design="Chile Plate",
    face="#111111",
    art=chile(30, 30, 0.6, "#d62a2a", rot=12) + chile(14, 34, 0.56, "#3f9a3a", rot=4),
    name="CHILE CAPITAL OF THE WORLD", name_fill="#f2d21c", name_size=11, name_ls=0.4, name_y=22,
    serial=None,
    serial_extra=[
        tall_serial(176, 100, "AMNH24", 52, "#f2d21c", length=196, stretch=1.55, weight="600"),
        text(160, 122, "New Mexico USA", 16, "#d62a2a", weight="700", family=SERIF),
    ],
    slogan="Land of Enchantment", slogan_fill="#3fae4a", slogan_size=12, slogan_ls=0, slogan_y=139,
    over=('<rect x="4" y="4" width="292" height="142" rx="12" fill="none" stroke="#f2d21c" '
          'stroke-width="4"/>'),
    rim="#f2d21c", rim_opacity="0",
))

NY_NAVY, NY_GOLD = "#1a2a6c", "#e0a82a"

SPECS.append(dict(
    slug="new-york", state="New York", design="Excelsior",
    face="#fbfbfb",
    art=(
        f'<rect x="10" y="10" width="280" height="2.4" fill="{NY_GOLD}"/>'
        '<rect y="118" width="300" height="32" fill="#bfe0f2"/>'
        f'<rect y="116" width="300" height="2.4" fill="{NY_GOLD}"/>'
        # Niagara Falls on the left, the Manhattan skyline on the right
        '<path d="M0 132 C10 126 22 124 34 130 L34 150 L0 150 Z" fill="#2a4fae"/>'
        + "".join(f'<rect x="{6 + i * 5}" y="132" width="2" height="18" fill="#ffffff" opacity=".8"/>'
                  for i in range(5))
        + f'<g fill="{NY_NAVY}">' + "".join(
            f'<rect x="{x}" y="{y}" width="{w}" height="{150 - y}"/>' for x, y, w in (
                (214, 134, 8), (224, 128, 6), (232, 122, 5), (239, 132, 9), (250, 126, 6),
                (258, 136, 10), (270, 130, 6), (278, 136, 12)))
        + '<path d="M234 122 L234.5 112 L235 122 Z"/></g>'
        + state_shape("New York", 140, 70, 22, fill=NY_NAVY)
    ),
    name="NEW YORK", name_fill=NY_NAVY, name_size=24, name_ls=0.4, name_weight="400",
    name_family=SERIF, name_y=33,
    serial=None,
    serial_extra=[split_serial(("DHX", 76, 108), ("7803", 220, 116), 110, 52, NY_NAVY, 1.6, "500")],
    slogan="EXCELSIOR", slogan_fill=NY_GOLD, slogan_size=16, slogan_ls=1, slogan_weight="700",
    slogan_family=SERIF, slogan_y=141,
    rim="#8a9098", rim_opacity=".45",
))

SPECS.append(dict(
    slug="north-carolina", state="North Carolina", design="First in Flight",
    face="#ffffff",
    art=(
        "".join(f'<path d="M{x} 136 q{3 + (x % 5)} -18 {-2 + (x % 7)} -34" fill="none" stroke="#2a62d0" '
                f'stroke-width="1.6" opacity=".7"/>' for x in range(4, 300, 6))
        + wright_flyer(96, 8, 0.8, "#2a62d0")
    ),
    name="First in Flight", name_fill="#d0262b", name_size=22, name_ls=0, name_y=30,
    serial=None,
    serial_extra=[tall_serial(150, 112, "HLD-6357", 54, "#1d4fd8", length=250, stretch=1.6, weight="500")],
    slogan="NORTH CAROLINA", slogan_fill="#d0262b", slogan_size=19, slogan_ls=0.6, slogan_y=142,
    rim="#8a9098", rim_opacity=".45",
))

SPECS.append(dict(
    slug="north-dakota", state="North Dakota", design="Legendary",
    defs=linear("north-dakota-sky", [("0", "#7cb2d8", None), ("0.5", "#d8e4ea", None), ("0.72", "#ec9a4a", None),
                                     ("1", "#c4562a", None)]),
    face="url(#north-dakota-sky)",
    art=(
        ridge([(0, 150), (0, 126), (30, 120), (46, 128), (80, 116), (120, 126), (160, 118), (200, 128),
               (240, 116), (300, 126), (300, 150)], "#5a2e1e")
        + '<g transform="translate(236 104) scale(.32)" fill="#2a1a12">'
          '<path d="M8 52 C5 40 10 30 20 28 C28 16 46 12 58 18 C70 20 84 24 92 34 C97 42 95 54 90 60 '
          'L92 84 L84 84 L81 66 L70 68 L68 84 L60 84 L59 68 C48 70 40 68 34 66 L32 84 L24 84 L23 64 '
          'C17 66 11 64 9 60 Z"/></g>'
    ),
    name=None,
    serial=None,
    serial_extra=[
        text(150, 13, "LEGENDARY", 5.6, "#3a2a1e", ls=2),
        text(150, 32, "NORTH DAKOTA", 20, "#3a2a1e", weight="400", family=SERIF, ls=0.6),
        split_serial(("648", 78, 108), ("EHL", 216, 106), 114, 56, "#141414", 1.55, "500"),
    ],
    slogan="PEACE GARDEN STATE", slogan_fill="#ffffff", slogan_size=6.5, slogan_ls=0.8,
    slogan_family=SERIF, slogan_x=46, slogan_y=143,
    rim="#5a2e1e", rim_opacity=".5",
))

SPECS.append(dict(
    slug="ohio", state="Ohio", design="Birthplace of Aviation",
    face="#fbfaf4",
    art=(
        '<g fill="#f6d77a" opacity=".85">'
        + "".join(f'<path d="M150 118 L{150 + 220 * math.cos(math.radians(a)):.0f} '
                  f'{118 - 220 * math.sin(math.radians(a)):.0f} L{150 + 220 * math.cos(math.radians(a + 6)):.0f} '
                  f'{118 - 220 * math.sin(math.radians(a + 6)):.0f} Z"/>' for a in range(12, 170, 14))
        + "</g>"
        + skyline(4, 64, 0.62, "#9aa4b0")
        + '<path d="M0 114 C40 108 70 120 110 112 L110 122 L0 122 Z" fill="#5aa0d8"/>'
        + '<circle cx="262" cy="80" r="26" fill="#4f9a3a"/><rect x="259" y="92" width="6" height="26" fill="#6b4b2a"/>'
        + '<rect y="118" width="300" height="32" fill="#e2b25a"/>'
        + "".join(f'<path d="M{x} 150 l2 -20" stroke="#b9842a" stroke-width="1.2"/>' for x in range(2, 300, 5))
        + biplane(30, 12, 0.36, "#2a3a6a")
        + state_shape("Ohio", 128, 10, 22, fill="#ffffff", stroke="#c8202e", sw=1.2)
        + '<path d="M156 12 h50 l-4 6 l4 6 h-50 Z" fill="#c8202e"/>'
    ),
    name=None,
    serial=None,
    serial_extra=[
        text(139, 26, "Ohio", 8, "#c8202e", weight="700"),
        text(180, 21.4, "Birthplace of Aviation", 5, "#ffffff", weight="700"),
        tall_serial(150, 112, "JMK 4521", 52, "#1c2b5e", length=210, stretch=1.6, weight="600"),
    ],
    slogan=None,
    rim="#8a9098", rim_opacity=".45",
))

OK_RED, OK_NAVY = "#c8202e", "#1c2559"

SPECS.append(dict(
    slug="oklahoma", state="Oklahoma", design="Imagine That",
    face=OK_RED,
    art=(
        f'<rect y="138" width="300" height="12" fill="{OK_NAVY}"/>'
        f'<g fill="{OK_NAVY}">'
        '<rect x="20" y="124" width="2" height="16"/><path d="M21 124 l8 -4 l0 1 Z M21 124 l-6 6 l-1 -1 Z"/>'
        '<path d="M34 140 L40 122 L46 140 Z"/><rect x="262" y="126" width="10" height="14"/>'
        '<circle cx="280" cy="126" r="5"/><rect x="276" y="130" width="8" height="10"/></g>'
        + okla_star(150, 82, 18)
    ),
    name="OKLAHOMA", name_fill="#ffffff", name_size=22, name_ls=1, name_y=29,
    serial=None,
    serial_extra=[split_serial(("ABC", 74, 108), ("123", 226, 108), 112, 54, "#ffffff", 1.6, "500")],
    slogan="✱ IMAGINE THAT", slogan_fill="#ffffff", slogan_size=10, slogan_ls=1.2, slogan_y=132,
    over=(f'<rect x="4" y="4" width="292" height="142" rx="12" fill="none" stroke="{OK_NAVY}" '
          f'stroke-width="4"/>'),
    rim=OK_NAVY, rim_opacity="0",
))

SPECS.append(dict(
    slug="oregon", state="Oregon", design="Tree Plate",
    defs=linear("oregon-sky", [("0", "#dfe6f2", None), ("1", "#c9d4e8", None)]),
    face="url(#oregon-sky)",
    art=(
        ridge([(0, 150), (0, 70), (60, 56), (100, 64), (150, 30), (200, 62), (250, 54), (300, 66),
               (300, 150)], "#ffffff", ".8")
        + pine_row(-4, 304, 148, 20, "#3a3f5a", step=8)
        + fir(150, 140, 110, 44, "#2a8a3a")
    ),
    name="Oregon", name_fill="#2a3a6a", name_size=26, name_ls=0, name_weight="400",
    name_family=SERIF, name_y=31,
    serial=None,
    serial_extra=[split_serial(("123", 72, 110), ("ABC", 228, 110), 116, 56, "#2a2d36", 1.55, "500")],
    slogan=None,
    rim="#8a9098", rim_opacity=".45",
))

PA_RED, PA_NAVY = "#a51d2d", "#1f3474"

SPECS.append(dict(
    slug="pennsylvania", state="Pennsylvania", design="Let Freedom Ring",
    face="#f8f5ea",
    art=liberty_bell(150, 40, 80, "#c4c6ca"),
    name="PENNSYLVANIA", name_fill=PA_RED, name_size=18, name_ls=0.8, name_y=27,
    serial=None,
    serial_extra=[tall_serial(150, 114, "ABC1234", 54, PA_NAVY, length=236, stretch=1.62, weight="500")],
    slogan="LET FREEDOM RING", slogan_fill=PA_RED, slogan_size=12, slogan_ls=1.2, slogan_weight="700",
    slogan_family=SERIF, slogan_y=139,
    rim="#9a9a8a", rim_opacity=".5",
))

RI_NAVY = "#16306a"

SPECS.append(dict(
    slug="rhode-island", state="Rhode Island", design="Ocean State",
    defs=linear("rhode-island-face", [("0", "#dcecf8", None), ("1", "#bfdcf2", None)]),
    face="url(#rhode-island-face)",
    art=(
        '<path d="M0 86 C40 74 70 98 110 86 C150 74 180 98 220 86 C260 74 280 90 300 84 L300 120 '
        'C260 128 220 108 180 118 C140 128 100 108 60 118 C40 122 20 118 0 120 Z" fill="#9fcbea"/>'
        '<path d="M0 100 C50 90 90 112 150 98 C200 86 250 108 300 98" fill="none" stroke="#ffffff" '
        'stroke-width="3" opacity=".8"/>'
        + anchor(42, 8, 0.24, RI_NAVY)
    ),
    name="Rhode Island", name_fill=RI_NAVY, name_size=25, name_ls=0, name_weight="400",
    name_family=SERIF, name_x=160, name_y=30,
    serial=None,
    serial_extra=[split_serial(("123", 72, 104), ("456", 220, 108), 106, 52, RI_NAVY, 1.6, "500")],
    slogan="Ocean State", slogan_fill=RI_NAVY, slogan_size=22, slogan_ls=0, slogan_weight="400",
    slogan_family=SERIF, slogan_style="italic", slogan_y=140,
    rim=RI_NAVY, rim_opacity=".6",
))

SPECS.append(dict(
    slug="south-carolina", state="South Carolina", design="Where the Revolutionary War Was Won",
    face="#ffffff",
    art=('<rect x="10" y="6" width="280" height="2" fill="#2f5aa8"/>'
         '<rect x="10" y="30" width="280" height="2.4" fill="#d9333f"/>'
         + moultrie_panel(12, 40, 52)),
    name="Where the Revolutionary War Was Won", name_fill="#141414", name_size=12.5, name_ls=0,
    name_weight="700", name_family=SERIF, name_y=24,
    serial=None,
    serial_extra=[tall_serial(184, 102, "354AVK", 52, "#141414", length=196, stretch=1.65, weight="600")],
    slogan="South Carolina", slogan_fill="#141414", slogan_size=27, slogan_ls=0, slogan_weight="700",
    slogan_family=SERIF, slogan_x=140, slogan_y=140,
    rim="#8a9098", rim_opacity=".45",
))

SPECS.append(dict(
    slug="south-dakota", state="South Dakota", design="Great Faces Great Places",
    defs=linear("south-dakota-sky", [("0", "#4f88c6", None), ("0.4", "#c9dcef", None), ("1", "#e9e5dc", None)]),
    face="url(#south-dakota-sky)",
    art=rushmore(14, 24, 2.7, "#8a8378", ".5"),
    name="South Dakota", name_fill="#c8202e", name_size=23, name_ls=0, name_weight="700",
    name_family=SERIF, name_style="italic", name_y=26,
    serial=None,
    serial_extra=[text(150, 38, "GREAT FACES. GREAT PLACES.", 6.5, "#1a1a1a", ls=0.6),
                  tall_serial(150, 118, "7HO 352", 54, "#111111", length=232, stretch=1.62, weight="600")],
    slogan=None,
    rim="#8a9098", rim_opacity=".45",
))

TN_NAVY = "#1c2559"

SPECS.append(dict(
    slug="tennessee", state="Tennessee", design="Tennessee 2022",
    face=TN_NAVY,
    art=(state_shape("Tennessee", 90, 10, 136, stroke="#ffffff", sw=1.8)
         + tristar(150, 82, 10)
         + '<rect x="110" y="126" width="80" height="14" fill="none" stroke="#3a4580" stroke-width="1"/>'),
    name=None,
    serial=None,
    serial_extra=[
        text(18, 15, "THE", 5, "#ffffff", anchor="start", ls=0.6),
        text(18, 21, "VOLUNTEER", 5, "#ffffff", anchor="start", ls=0.6),
        text(18, 27, "STATE", 5, "#ffffff", anchor="start", ls=0.6),
        text(156, 29, "TENNESSEE", 13, "#ffffff", weight="500", ls=1.4),
        split_serial(("BHJ", 74, 104), ("4821", 222, 116), 112, 52, "#ffffff", 1.6, "500"),
    ],
    slogan=None,
    over=('<rect x="4" y="4" width="292" height="142" rx="12" fill="none" stroke="#ffffff" '
          'stroke-width="2.4"/>'),
    rim="#ffffff", rim_opacity="0",
))

SPECS.append(dict(
    slug="texas", state="Texas", design="Classic Texas",
    face="#fbfbfb",
    art=star(28, 28, 11, "none") + (
        '<polygon points="' + star(28, 28, 11, "none").split('"')[1] + '" fill="#ffffff" stroke="#141414" '
        'stroke-width="2"/>') + state_shape("Texas", 139, 74, 20, fill="#141414"),
    name="TEXAS", name_fill="#141414", name_size=27, name_ls=1, name_y=33,
    serial=None,
    serial_extra=[split_serial(("LHD", 74, 110), ("8448", 222, 124), 116, 56, "#141414", 1.6, "500")],
    slogan="The Lone Star State", slogan_fill="#141414", slogan_size=12, slogan_ls=0.2, slogan_y=141,
    rim="#8a9098", rim_opacity=".45",
))

SPECS.append(dict(
    slug="utah", state="Utah", design="Life Elevated",
    defs=linear("utah-land", [("0", "#bfe0f6", None), ("0.3", "#ffffff", None), ("0.42", "#f7d27a", None),
                              ("0.8", "#f0a43a", None), ("0.82", "#ffffff", None), ("1", "#ffffff", None)]),
    face="url(#utah-land)",
    art=(ridge([(0, 66), (0, 44), (40, 34), (80, 46), (120, 30), (170, 44), (220, 32), (260, 42),
                (300, 34), (300, 66)], "#ffffff", ".9")
         + delicate_arch(112, 34, 0.86, "#e07a2a")),
    name="UTAH", name_fill="#141414", name_size=26, name_ls=1.4, name_weight="700",
    name_family=SERIF, name_y=30,
    serial=None,
    serial_extra=[split_serial(("V57", 70, 108), ("6AE", 230, 108), 114, 54, "#141a3a", 1.6, "500")],
    slogan="L I F E   E L E V A T E D", slogan_fill="#141414", slogan_size=9.5, slogan_ls=1, slogan_y=140,
    rim="#8a9098", rim_opacity=".45",
))

VT_GREEN = "#1f9a5a"

SPECS.append(dict(
    slug="vermont", state="Vermont", design="Green Mountain State",
    face=VT_GREEN,
    art=('<rect x="12" y="34" width="276" height="86" rx="4" fill="none" stroke="#ffffff" stroke-width="2.4"/>'
         + fir(36, 30, 20, 10, "#ffffff", ".75")),
    name="Vermont", name_fill="#ffffff", name_size=21, name_ls=0.4, name_weight="700",
    name_family=SERIF, name_y=27,
    serial=None,
    serial_extra=[split_serial(("HBP", 78, 112), ("245", 218, 104), 110, 50, "#ffffff", 1.55, "500")],
    slogan="Green  Mountain  State", slogan_fill="#ffffff", slogan_size=13, slogan_ls=0.4,
    slogan_weight="500", slogan_y=140,
    rim="#ffffff", rim_opacity=".7",
))

SPECS.append(dict(
    slug="virginia", state="Virginia", design="Virginia is for Lovers",
    face="#f7f8fa",
    name="VIRGINIA", name_fill="#1d3f8c", name_size=24, name_ls=0.8, name_weight="700",
    name_family=SERIF, name_y=30,
    serial=None,
    serial_extra=[
        tall_serial(150, 112, "VGT-7519", 52, "#1d3f8c", length=246, stretch=1.6, weight="500"),
        text(150, 133, "VIRGINIA IS FOR LOVERS", 9, "#141414", weight="600", family=SERIF, ls=0.2),
        '<path d="M182 126.4 c-1.6 -2.4 -4.6 -1 -3.4 1.4 l3.4 3.4 l3.4 -3.4 c1.2 -2.4 -1.8 -3.8 -3.4 -1.4 Z" '
        'fill="#c8202e"/>',
        text(150, 141, "Virginia.org", 6, "#141414", weight="500"),
    ],
    slogan=None,
    rim="#8a9098", rim_opacity=".45",
))

WA_RED = "#c8202e"

SPECS.append(dict(
    slug="washington", state="Washington", design="Mount Rainier",
    face="#f7f7f5",
    art=(ridge([(0, 150), (0, 120), (60, 112), (110, 96), (140, 82), (160, 78), (182, 86), (220, 104),
                (260, 112), (300, 120), (300, 150)], "#a9c8ea", ".85")
         + '<path d="M140 82 L160 78 L182 86 L172 92 L160 86 L150 92 Z" fill="#ffffff"/>'),
    name="WASHINGTON", name_fill=WA_RED, name_size=20, name_ls=0.4, name_x=112, name_y=29,
    serial=None,
    serial_extra=[
        f'<rect x="216" y="13" width="26" height="20" fill="#1d3f8c"/>', text(229, 29, "4", 15, "#ffffff"),
        f'<rect x="244" y="13" width="36" height="20" fill="{WA_RED}"/>', text(262, 29, "2017", 9, "#ffffff"),
        tall_serial(150, 120, "AZM9590", 56, "#141a3a", length=246, stretch=1.62, weight="500"),
    ],
    slogan="EVERGREEN STATE", slogan_fill=WA_RED, slogan_size=12, slogan_ls=0.8, slogan_y=142,
    rim="#8a9098", rim_opacity=".45",
))

WV_NAVY, WV_GOLD = "#16306a", "#e8b23a"

SPECS.append(dict(
    slug="west-virginia", state="West Virginia", design="Wild and Wonderful",
    face="#ffffff",
    art=(f'<rect width="300" height="30" fill="{WV_NAVY}"/><rect y="30" width="300" height="3" fill="{WV_GOLD}"/>'
         + state_shape("West Virginia", 139, 78, 22, fill=WV_NAVY)
         + "".join(f'<rect x="{x0}" y="{y}" width="58" height="2.4" fill="{c}"/>'
                   for x0 in (24, 218) for y, c in ((130, WV_GOLD), (134, WV_NAVY), (138, WV_GOLD)))),
    name="West Virginia", name_fill=WV_GOLD, name_size=21, name_ls=0, name_weight="700",
    name_family=SERIF, name_y=23,
    serial=None,
    serial_extra=[
        f'<g fill="#ffffff" stroke="{WV_NAVY}" stroke-width="2.2">'
        + split_serial(("4KT", 72, 108), ("219", 226, 108), 114, 54, "#ffffff", 1.55, "500") + "</g>",
    ],
    slogan="Wild Wonderful", slogan_fill=WV_NAVY, slogan_size=15, slogan_ls=0, slogan_weight="700",
    slogan_family=SERIF, slogan_y=140,
    rim="#8a9098", rim_opacity=".45",
))

WI_RED = "#c8202e"

SPECS.append(dict(
    slug="wisconsin", state="Wisconsin", design="America's Dairyland",
    defs=linear("wisconsin-face", [("0", "#ffffff", None), ("1", "#dceaf6", None)]),
    face="url(#wisconsin-face)",
    art=(
        '<circle cx="196" cy="22" r="9" fill="#f08a2a"/>'
        '<path d="M190 34 C210 20 240 28 262 22 C276 18 288 22 296 20 L296 36 L190 36 Z" fill="#2a8a5a"/>'
        '<rect x="248" y="18" width="14" height="10" fill="#c8202e"/><path d="M246 18 L255 12 L264 18 Z" fill="#8e2a20"/>'
        '<path d="M212 14 l4 -2 l4 2 M224 10 l4 -2 l4 2" fill="none" stroke="#2a3a6a" stroke-width="1.2"/>'
        f'<rect x="10" y="36" width="280" height="2.6" fill="{WI_RED}"/>'
        '<rect x="10" y="40" width="280" height="1.2" fill="#2a3a6a"/>'
    ),
    name="WISCONSIN", name_fill=WI_RED, name_size=23, name_ls=0, name_weight="800",
    name_style="italic", name_x=96, name_y=32,
    serial=None,
    serial_extra=[tall_serial(150, 118, "AXS-2802", 52, "#2a2d36", length=252, stretch=1.55, weight="500")],
    slogan="America's Dairyland", slogan_fill=WI_RED, slogan_size=15, slogan_ls=0, slogan_weight="700",
    slogan_style="italic", slogan_y=141,
    rim="#8a9098", rim_opacity=".45",
))

WY_NAVY, WY_RED = "#1c2a5c", "#c8202e"


def bucking_horse(x, y, s, fill):
    """Wyoming's bucking horse and rider: head down, front legs folded,
    hind legs planted, rider upright with an arm thrown up."""
    body = (
        '<path d="M44 30 C34 30 26 32 22 38 L14 50 L16 56 L22 54 L28 46 C30 48 32 50 34 52 '
        'L22 56 L16 64 L20 66 L28 60 L36 58 L26 68 L24 76 L29 76 L32 69 L42 62 '
        'C48 66 56 68 62 70 L60 98 L67 98 L68 76 L74 76 L78 98 L85 98 L80 70 '
        'C86 62 84 50 76 44 C66 36 54 30 44 30 Z"/>'
        '<path d="M80 48 C92 50 98 62 96 78 C90 68 86 60 78 56 Z"/>'
        '<path d="M22 38 l-2 -7 l5 4 Z"/>'
        '<path d="M46 34 L44 14 L52 12 L54 32 Z"/><circle cx="48" cy="8" r="4.5"/>'
        '<path d="M40 4 h16 v2 h-16 Z M44 4 v-5 h8 v5 Z"/>'
        '<path d="M50 14 L64 -2 L67 1 L54 18 Z"/><path d="M48 32 L40 44 L44 46 L52 36 Z"/>'
    )
    return g(x, y, s, fill, body)


SPECS.append(dict(
    slug="wyoming", state="Wyoming", design="State Flag Design (2025)",
    face=WY_NAVY,
    art=(
        # the bison from the flag, faint behind the number, with the seal on its flank
        '<g fill="#3a4a7a" opacity=".9"><path d="M60 96 C56 74 66 56 86 50 C104 34 138 30 160 40 '
        'C184 42 212 50 228 66 C238 80 236 98 228 108 L232 134 L218 134 L214 112 L192 114 L190 134 '
        'L176 134 L174 114 C156 118 140 116 128 112 L124 134 L110 134 L108 108 C96 112 84 110 76 104 Z"/></g>'
        '<circle cx="168" cy="84" r="20" fill="none" stroke="#5a6a9a" stroke-width="2"/>'
        '<path d="M100 10 h100 l6 10 l-6 10 h-100 l-6 -10 Z" fill="#ffffff"/>'
        + bucking_horse(70, 42, 0.86, "#ffffff")
    ),
    name="WYOMING", name_fill=WY_NAVY, name_size=19, name_ls=1, name_weight="700",
    name_family=SERIF, name_y=27,
    serial=None,
    serial_extra=[tall_serial(42, 112, "22", 52, "#ffffff", length=44, stretch=1.6, weight="500"),
                  tall_serial(214, 112, "4821", 52, "#ffffff", length=136, stretch=1.6, weight="500"),
                  text(270, 140, "That's WY", 7, "#ffffff", style="italic")],
    slogan="TRAVELWYOMING.COM", slogan_fill="#ffffff", slogan_size=8, slogan_ls=1, slogan_y=140,
    over=(f'<rect x="4.5" y="4.5" width="291" height="141" rx="11" fill="none" stroke="{WY_RED}" '
          f'stroke-width="5"/><rect x="9" y="9" width="282" height="132" rx="8" fill="none" '
          f'stroke="#ffffff" stroke-width="1.6"/>'),
    rim=WY_RED, rim_opacity="0",
))


# ------------------------------------------------------------------- Canada
# Provinces and territories. Same 300x150 box as the states; the two
# territories that issue bear-shaped plates pass their outline as `shape`.

CANADA = "Canada"


def maple_leaf(x, y, s, fill, opacity=None):
    """Eleven-point maple leaf with a short stem, as on the national flag."""
    body = (
        '<path d="M50 2 L58 18 L66 14 L62 40 L77 24 L81 33 L95 29 L89 45 L98 51 '
        'L73 71 L77 81 L53 77 L53 98 L47 98 L47 77 L23 81 L27 71 L2 51 L11 45 '
        'L5 29 L19 33 L23 24 L38 40 L34 14 L42 18 Z"/>'
    )
    return g(x, y, s, fill, body, opacity)


def canada_flag(x, y, w, opacity=None):
    """The national flag at width `w`: red pales either side of a white square."""
    h = w / 2
    op = f' opacity="{opacity}"' if opacity is not None else ""
    return (
        f'<g{op}><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#ffffff" '
        f'stroke="rgba(0,0,0,.25)" stroke-width=".6"/>'
        f'<rect x="{x}" y="{y}" width="{w / 4}" height="{h}" fill="#d52b1e"/>'
        f'<rect x="{x + w * 0.75}" y="{y}" width="{w / 4}" height="{h}" fill="#d52b1e"/>'
        + maple_leaf(x + w * 0.3, y + h * 0.1, w * 0.004, "#d52b1e")
        + "</g>"
    )


def fleur_de_lis(x, y, s, fill, opacity=None):
    body = (
        '<path d="M50 2 C63 16 67 34 57 56 L43 56 C33 34 37 16 50 2 Z"/>'
        '<path d="M57 54 C66 30 92 28 95 46 C97 59 85 66 78 58 C85 54 83 45 75 45 '
        'C67 45 63 53 61 62 Z"/>'
        '<path d="M43 54 C34 30 8 28 5 46 C3 59 15 66 22 58 C15 54 17 45 25 45 '
        'C33 45 37 53 39 62 Z"/>'
        '<rect x="28" y="58" width="44" height="8" rx="2"/>'
        '<path d="M45 66 L55 66 L58 86 C53 82 47 82 42 86 Z"/>'
        '<path d="M42 66 C30 70 27 84 35 94 C36 83 40 76 47 72 Z"/>'
        '<path d="M58 66 C70 70 73 84 65 94 C64 83 60 76 53 72 Z"/>'
    )
    return g(x, y, s, fill, body, opacity)


def crown(x, y, s, fill, opacity=None):
    """St Edward's crown, reduced to the silhouette that reads at plate size."""
    body = (
        '<path d="M10 70 L5 28 L28 48 L38 16 L50 40 L62 16 L72 48 L95 28 L90 70 Z"/>'
        '<rect x="8" y="74" width="84" height="12" rx="3"/>'
        '<circle cx="5" cy="24" r="5"/><circle cx="38" cy="12" r="5"/>'
        '<circle cx="62" cy="12" r="5"/><circle cx="95" cy="24" r="5"/>'
        '<path d="M50 0 L55 8 L50 16 L45 8 Z"/>'
    )
    return g(x, y, s, fill, body, opacity)


def bison(x, y, s, fill, opacity=None):
    """Plains bison facing left: the shoulder hump and low head carry the read."""
    body = (
        '<path d="M8 54 C5 42 10 32 20 30 C28 18 46 12 58 18 C70 20 84 24 92 34 '
        'C97 42 95 54 90 60 L92 84 L84 84 L81 66 L70 68 L68 84 L60 84 L59 68 '
        'C48 70 40 68 34 66 L32 84 L24 84 L23 64 C17 66 11 64 9 60 Z"/>'
        '<path d="M17 32 C12 26 14 20 19 18 C19 23 21 27 24 30 Z"/>'
        '<path d="M8 56 C6 64 10 70 16 70 C14 64 14 60 15 57 Z"/>'
        '<path d="M92 38 C99 42 99 52 97 60 L94 59 C96 52 95 46 90 43 Z"/>'
    )
    return g(x, y, s, fill, body, opacity)


def schooner(x, y, s, fill, opacity=None):
    """The Bluenose under full sail: two gaff mainsails and a pair of jibs."""
    body = (
        '<path d="M2 68 L98 64 C92 76 82 80 72 80 L18 80 C10 78 5 74 2 68 Z"/>'
        '<rect x="34" y="6" width="2.4" height="62"/><rect x="62" y="10" width="2.4" height="56"/>'
        '<path d="M8 64 L33 64 L33 8 L12 18 Z"/>'
        '<path d="M38 64 L61 63 L61 12 L40 20 Z"/>'
        '<path d="M66 62 L66 14 L86 60 Z"/>'
        '<path d="M70 62 L70 26 L97 62 Z" fill-opacity=".8"/>'
        '<path d="M0 86 q8 -4 16 0 t16 0 t16 0 t16 0 t16 0 t16 0 t4 0" fill="none" '
        f'stroke="{fill}" stroke-width="3" stroke-linecap="round"/>'
    )
    return g(x, y, s, fill, body, opacity)


def prospector(x, y, s, opacity=None):
    """The 1990-base sourdough: facing out, kneeling, a gold pan at his waist.

    Drawn in the plate's cartoon style -- flat orange clothing with a black
    keyline -- in a 100x130 box.
    """
    op = f' opacity="{opacity}"' if opacity is not None else ""
    orange, line = "#e8622a", "#1a1a1a"
    return (
        f'<g transform="translate({x},{y}) scale({s})" stroke="{line}" stroke-width="2.4" '
        f'stroke-linejoin="round"{op}>'
        # pick lying at his knee
        f'<path d="M4 98 L14 128 L9 129 L0 100 Z" fill="{line}"/>'
        f'<path d="M2 114 L34 120 L33 125 L1 119 Z" fill="{line}"/>'
        # kneeling legs, then the torso and arms
        f'<path d="M26 94 L20 124 L36 125 L40 98 Z" fill="{orange}"/>'
        f'<path d="M62 98 L68 125 L84 123 L76 94 Z" fill="{orange}"/>'
        f'<path d="M28 50 C32 44 68 44 72 50 L80 92 L20 92 Z" fill="{orange}"/>'
        f'<path d="M28 52 L15 84 L26 90 L37 64 Z" fill="{orange}"/>'
        f'<path d="M72 52 L85 84 L74 90 L63 64 Z" fill="{orange}"/>'
        # the pan, gold glinting in it
        '<ellipse cx="50" cy="90" rx="30" ry="12" fill="#f2c230"/>'
        '<ellipse cx="46" cy="88" rx="13" ry="4" fill="#fbe38a" stroke="none"/>'
        # face, beard, hat
        '<path d="M38 22 h24 v14 C62 46 38 46 38 36 Z" fill="#f4dcc2"/>'
        '<path d="M37 32 C36 52 64 52 63 32 C58 40 42 40 37 32 Z" fill="#3b2a1f"/>'
        f'<circle cx="45" cy="29" r="1.6" fill="{line}" stroke="none"/>'
        f'<circle cx="55" cy="29" r="1.6" fill="{line}" stroke="none"/>'
        f'<path d="M36 22 C36 6 64 6 64 22 Z" fill="{orange}"/>'
        f'<ellipse cx="50" cy="22" rx="27" ry="5" fill="{orange}"/>'
        '</g>'
    )


def pitcher_plant(x, y, s, flower="#8e2443", leaf="#5c7d3a", opacity=None):
    """Newfoundland's pitcher plant: a nodding flower over a rosette of pitchers."""
    op = f' opacity="{opacity}"' if opacity is not None else ""
    return (
        f'<g transform="translate({x},{y}) scale({s})"{op}>'
        f'<path d="M50 96 C50 70 52 46 50 30" fill="none" stroke="{leaf}" stroke-width="3"/>'
        f'<g fill="{flower}">'
        '<path d="M28 34 C28 18 72 18 72 34 C62 30 38 30 28 34 Z"/>'
        '<ellipse cx="32" cy="42" rx="5" ry="10" transform="rotate(18 32 42)"/>'
        '<ellipse cx="44" cy="45" rx="5" ry="11" transform="rotate(6 44 45)"/>'
        '<ellipse cx="56" cy="45" rx="5" ry="11" transform="rotate(-6 56 45)"/>'
        '<ellipse cx="68" cy="42" rx="5" ry="10" transform="rotate(-18 68 42)"/>'
        '</g>'
        f'<g fill="{leaf}">'
        '<path d="M34 98 C26 86 24 72 30 64 C36 70 40 84 42 98 Z"/>'
        '<path d="M66 98 C74 86 76 72 70 64 C64 70 60 84 58 98 Z"/>'
        '<path d="M44 98 C40 84 42 74 46 70 C50 78 50 88 50 98 Z"/>'
        '</g></g>'
    )


def inuksuk(x, y, s, fill, opacity=None):
    body = (
        '<rect x="28" y="62" width="14" height="36" rx="2"/>'
        '<rect x="58" y="62" width="14" height="36" rx="2"/>'
        '<rect x="24" y="48" width="52" height="12" rx="2"/>'
        '<rect x="2" y="33" width="96" height="13" rx="2"/>'
        '<rect x="34" y="18" width="32" height="13" rx="2"/>'
        '<rect x="40" y="2" width="20" height="15" rx="3"/>'
    )
    return g(x, y, s, fill, body, opacity)


def pei_crest(x, y, s, opacity=None):
    """Island shield: a gold lion on red above an oak sheltering three saplings."""
    op = f' opacity="{opacity}"' if opacity is not None else ""
    tree = ('<rect x="{tx}" y="{ty}" width="{tw}" height="{th}" fill="#5b3a1e"/>'
            '<circle cx="{cx}" cy="{cy}" r="{r}" fill="#2f7d32"/>')
    trees = "".join(
        tree.format(tx=cx - r * 0.15, ty=cy, tw=r * 0.3, th=r * 1.2, cx=cx, cy=cy, r=r)
        for cx, cy, r in ((24, 70, 7), (36, 70, 7), (48, 70, 7), (70, 58, 17))
    )
    return (
        f'<g transform="translate({x},{y}) scale({s})"{op}>'
        '<path d="M4 4 H96 V52 C96 78 74 94 50 100 C26 94 4 78 4 52 Z" fill="#ffffff" '
        'stroke="#1d5e2c" stroke-width="3"/>'
        '<path d="M5.5 5.5 H94.5 V30 H5.5 Z" fill="#c8102e"/>'
        '<path d="M28 24 C30 14 40 12 46 16 L62 14 C68 12 72 16 70 22 L62 24 L60 18 '
        'L48 22 L40 24 Z" fill="#f2c230"/>'
        + trees +
        '<path d="M10 80 C30 74 70 74 90 80 L86 86 C62 82 38 82 14 86 Z" fill="#2f7d32"/>'
        '</g>'
    )


def bc_sun(cx, base, r, opacity=".22"):
    """The sun setting into the sea from the BC flag: half disc, rays, waves."""
    rays = "".join(
        f'<rect x="{cx - 1.6:.1f}" y="{base - r * 1.75:.1f}" width="3.2" height="{r * 0.55:.1f}" '
        f'transform="rotate({a} {cx} {base})"/>'
        for a in range(-80, 81, 20)
    )
    waves = "".join(
        f'<path d="M{cx - r * 2.2:.1f} {base + 4 + i * 9} q{r * 0.275:.1f} -5 {r * 0.55:.1f} 0 '
        + " ".join(f"t{r * 0.55:.1f} 0" for _ in range(7))
        + f'" fill="none" stroke="#1d4f9c" stroke-width="4"/>'
        for i in range(3)
    )
    return (
        f'<g opacity="{opacity}"><g fill="#e8a317">'
        f'<path d="M{cx - r} {base} a{r} {r} 0 0 1 {r * 2} 0 Z"/>{rays}</g>{waves}</g>'
    )


def fit_path(d, x0, y0, x1, y1):
    """Scale a path traced in a reference photo's pixel space into the plate
    box. (x0, y0)-(x1, y1) is the outline's bounding box in that photo; it is
    scaled uniformly to fit 300x150 and centred. Absolute commands only."""
    k = min(W / (x1 - x0), H / (y1 - y0))
    ox = (W - (x1 - x0) * k) / 2
    oy = (H - (y1 - y0) * k) / 2
    return re.sub(
        r"(-?\d+(?:\.\d+)?)[ ,](-?\d+(?:\.\d+)?)",
        lambda m: f"{(float(m.group(1)) - x0) * k + ox:.1f} {(float(m.group(2)) - y0) * k + oy:.1f}",
        d,
    )


def wild_rose(x, y, s, stroke="#c8102e", opacity=None):
    """Alberta's wild rose as screened on the plate: an outline, not a fill."""
    op = f' opacity="{opacity}"' if opacity is not None else ""
    petals = "".join(
        f'<path d="M50 50 C38 34 40 16 50 12 C60 16 62 34 50 50 Z" transform="rotate({a} 50 50)"/>'
        for a in range(0, 360, 72)
    )
    return (
        f'<g transform="translate({x},{y}) scale({s})" fill="#ffffff" stroke="{stroke}" '
        f'stroke-width="3.2" stroke-linejoin="round"{op}>{petals}'
        '<circle cx="50" cy="50" r="7"/>'
        '<path d="M80 70 C92 70 100 80 98 92 C86 90 80 82 80 70 Z"/>'
        '<path d="M18 74 C8 78 2 90 6 98 C16 96 22 86 18 74 Z"/></g>'
    )


def bc_flag(x, y, w):
    """The BC flag in miniature: Union flag over the setting sun and the sea."""
    h = w * 0.6
    top = h * 0.42
    stripes = "".join(
        f'<rect x="{x}" y="{y + top + i * (h - top) / 6:.2f}" width="{w}" '
        f'height="{(h - top) / 6:.2f}" fill="{"#1d4fae" if i % 2 == 0 else "#ffffff"}"/>'
        for i in range(6)
    )
    sun = (f'<path d="M{x + w * 0.3:.1f} {y + top + 1:.1f} a{w * 0.2:.1f} {w * 0.2:.1f} 0 0 1 '
           f'{w * 0.4:.1f} 0 Z" fill="#f2b51c"/>')
    union = (
        f'<rect x="{x}" y="{y}" width="{w}" height="{top:.2f}" fill="#1d3f8c"/>'
        f'<path d="M{x} {y} L{x + w} {y + top:.2f} M{x + w} {y} L{x} {y + top:.2f}" '
        f'stroke="#ffffff" stroke-width="{w * 0.08:.2f}"/>'
        f'<rect x="{x + w * 0.44:.2f}" y="{y}" width="{w * 0.12:.2f}" height="{top:.2f}" fill="#ffffff"/>'
        f'<rect x="{x}" y="{y + top * 0.36:.2f}" width="{w}" height="{top * 0.28:.2f}" fill="#ffffff"/>'
        f'<rect x="{x + w * 0.47:.2f}" y="{y}" width="{w * 0.06:.2f}" height="{top:.2f}" fill="#d52b1e"/>'
        f'<rect x="{x}" y="{y + top * 0.42:.2f}" width="{w}" height="{top * 0.16:.2f}" fill="#d52b1e"/>'
    )
    # the flag on the plate is drawn waving, so skew it a touch
    return (f'<g transform="skewY(-8) translate(0 {x * 0.14:.1f})">'
            f'{stripes}{sun}{union}</g>')


def galley(x, y, s, fill, opacity=None):
    """The lymphad from New Brunswick's arms: a single-masted galley with oars."""
    body = (
        '<path d="M6 60 L94 60 C88 74 76 80 62 80 L36 80 C22 80 12 74 6 60 Z"/>'
        '<rect x="47" y="10" width="5" height="52"/>'
        '<path d="M22 22 C40 16 60 16 78 22 L74 50 C58 46 42 46 26 50 Z"/>'
        '<path d="M52 2 L70 8 L52 12 Z"/>'
        '<path d="M20 80 L12 96 M34 80 L28 96 M48 80 L44 96 M62 80 L60 96 M76 80 L76 96" '
        f'stroke="{fill}" stroke-width="4"/>'
    )
    return g(x, y, s, fill, body, opacity)


def wheat_sheaf(x, y, h, fill="#c9a23a"):
    """Three upright stalks of wheat, as Saskatchewan sets between the serial
    groups: bare stems below, paired grains up the top half."""
    out = []
    for dx, lean in ((-7, -4), (0, 0), (7, 4)):
        top, bottom = y, y + h
        out.append(f'<path d="M{x + dx * 0.5:.1f} {bottom} L{x + dx + lean:.1f} {top + 4}" '
                   f'stroke="{fill}" stroke-width="1.3" fill="none"/>')
        for k in range(6):
            gy = top + 4 + k * h * 0.075
            gx = x + dx + lean * (1 - k / 12)
            for side in (-1, 1):
                out.append(f'<ellipse cx="{gx + side * 1.9:.1f}" cy="{gy:.1f}" rx="1.5" ry="3.2" '
                           f'transform="rotate({side * 24} {gx + side * 1.9:.1f} {gy:.1f})" fill="{fill}"/>')
    return "".join(out)


def outlined_schooner(x, y, s, sail="#a9cdee", line="#2853b8"):
    """The Bluenose as screened on the plate: pale sails with a blue keyline."""
    return (f'<g stroke="{line}" stroke-width="{1.6 / s:.2f}" stroke-linejoin="round">'
            + schooner(x, y, s, sail) + "</g>")


# The two territories' bears, traced from reference images on a grid and
# kept in those images' pixel coordinates so they can be re-traced later.
# They face opposite ways, as the real plates do.

# NWT, walking right: open jaw, ears laid back, four squared-off feet.
# Traced from the 2010-series passenger sample (960x480).
BEAR_NWT = fit_path(
    "M95 55 C180 35 300 38 400 32 C460 28 490 50 540 46 C600 40 700 30 760 30 "
    "C780 28 795 25 808 32 C818 38 822 55 835 70 C860 100 880 140 912 160 "
    "C922 166 918 180 905 184 C880 190 855 188 838 196 C850 205 860 215 848 222 "
    "C820 226 790 222 770 232 C748 245 742 275 752 310 C762 345 790 380 850 405 "
    "C880 418 895 440 882 455 L705 455 C700 440 698 425 690 410 C670 392 600 386 530 388 "
    "C522 400 525 445 515 455 L380 455 C372 440 378 410 360 395 C340 385 315 385 298 395 "
    "C292 410 294 445 285 455 L200 455 C195 440 198 410 186 400 C180 410 182 445 172 455 "
    "L45 455 C35 445 45 420 60 405 C70 385 74 360 74 330 C72 280 64 220 64 160 "
    "C64 110 70 70 95 55 Z",
    40, 25, 918, 457,
)

# Nunavut, walking left: low head, a front paw reaching forward, rounded
# notches between the feet. Traced from the Government of Nunavut's 2025
# release image (965x467).
BEAR_NU = fit_path(
    "M62 155 C70 140 95 112 118 96 C135 84 165 72 205 68 C260 63 340 66 440 63 "
    "C470 62 490 55 520 52 C600 44 700 40 780 42 C825 46 860 62 885 95 "
    "C905 125 910 165 900 205 C885 240 858 255 858 285 C858 320 880 350 895 380 "
    "C905 400 908 428 890 428 L800 428 C790 428 788 410 782 395 C778 380 760 372 752 388 "
    "C748 400 752 428 735 428 L660 428 C645 428 640 410 638 395 C634 370 610 352 585 352 "
    "C570 352 560 362 560 380 C560 400 568 428 548 428 L455 428 C440 428 432 415 440 400 "
    "C446 388 432 372 418 365 C390 352 330 350 300 356 C265 362 240 385 220 415 "
    "C214 424 205 428 190 428 L85 428 C68 428 62 415 72 405 C120 360 205 310 228 270 "
    "C238 250 232 215 220 200 C210 188 190 185 165 184 C130 182 95 178 75 172 "
    "C60 167 55 160 62 155 Z",
    55, 38, 917, 430,
)

AB_RED, AB_BLUE = "#c0243a", "#2a4fae"

SPECS.append(dict(
    slug="alberta", state="Alberta", country=CANADA, design="Wild Rose Country",
    face="#fbfbfb",
    art=wild_rose(200, 8, 0.3),
    name=None,
    serial=None,
    serial_extra=[
        # the government wordmark, set left of the rose
        text(130, 34, "Alberta", 30, AB_BLUE, weight="500", ls=-0.8),
        tall_serial(150, 121, "DBS-1234", 56, AB_RED, length=262, stretch=1.62),
    ],
    slogan="Wild Rose Country", slogan_fill=AB_BLUE, slogan_size=14, slogan_ls=0.2,
    slogan_weight="500", slogan_y=141,
    rim="#9aa0a6", rim_opacity=".5",
))

BC_INK = "#173f8a"

SPECS.append(dict(
    slug="british-columbia", state="British Columbia", country=CANADA,
    design="Beautiful British Columbia",
    face="#fbfbf8",
    art=bc_flag(133, 78, 34),
    name="Beautiful British Columbia", name_fill="#2a6fc4", name_size=20, name_ls=0,
    name_weight="400", name_family=SERIF, name_y=34,
    serial=None,
    serial_extra=[split_serial(("B21", 80, 112), ("4DK", 236, 110), 124, 58, BC_INK, 1.62, "500")],
    slogan=None,
    rim="#8a9098", rim_opacity=".45",
))

MB_INK = "#23306e"

SPECS.append(dict(
    slug="manitoba", state="Manitoba", country=CANADA, design="Friendly Manitoba",
    face="#fbfbf6",
    art=(
        # spruce on both banks, the river winding through, wheat in front
        "".join(fir(cx, base, h, h * 0.42, "#2a9a6a", ".85")
                for cx, base, h in ((8, 124, 66), (23, 122, 50), (37, 124, 36),
                                    (264, 124, 36), (278, 122, 50), (293, 124, 66)))
        + '<path d="M0 112 C70 104 120 120 160 110 C200 100 250 114 300 106 L300 126 L0 126 Z" '
          'fill="#a9d4ee"/>'
        + '<path d="M60 116 C110 110 150 122 190 112" fill="none" stroke="#ffffff" '
          'stroke-width="2" opacity=".8"/>'
        + '<path d="M0 124 C80 118 220 128 300 120 L300 150 L0 150 Z" fill="#eab84a"/>'
        + "".join(f'<path d="M{x} 148 l3 -18" stroke="#b9842a" stroke-width="1.4"/>'
                  for x in range(4, 300, 9))
        + bison(264, 13, 0.27, "#141414")
    ),
    name=None,
    serial=None,
    serial_extra=[
        text(133, 33, "Friendly", 18, "#263f99", weight="400", style="italic",
             family=SERIF, anchor="end"),
        text(135, 33, "Manitoba", 26, "#263f99", weight="700", family=SERIF, anchor="start"),
        # the maple leaf stands in for the dot on the i
        maple_leaf(187, 8.6, 0.08, "#d52b1e"),
        split_serial(("KBD", 80, 110), ("417", 222, 104), 107, 56, MB_INK, 1.55, "500"),
    ],
    slogan=None,
    rim="#6b6f76", rim_opacity=".35",
))

NB_RED, NB_NAVY = "#d2283a", "#1b2f6e"

SPECS.append(dict(
    slug="new-brunswick", state="New Brunswick", country=CANADA, design="Standard Plate",
    defs=linear("new-brunswick-sky", [("0", "#6fb0e6", None), ("1", "#ffffff", None)],
                x1="0", y1="0", x2="0.4", y2="1"),
    face="#fbfbfb",
    art=(
        # sky sweeping down to a gold arc across the top
        '<path d="M0 0 H300 V14 C200 12 110 26 0 48 Z" fill="url(#new-brunswick-sky)"/>'
        '<path d="M0 50 C100 30 200 16 300 16" fill="none" stroke="#e9a93a" stroke-width="6"/>'
        '<path d="M0 56 C100 36 200 22 300 22" fill="none" stroke="#f2cf72" stroke-width="2"/>'
    ),
    name=None,
    serial=None,
    serial_extra=[
        galley(140, 2, 0.2, "#c8202e"),
        text(132, 22, "New", 9, NB_NAVY, weight="500", family=SERIF, anchor="end"),
        text(168, 22, "Nouveau", 9, NB_NAVY, weight="500", family=SERIF, anchor="start"),
        text(150, 41, "Brunswick", 24, NB_NAVY, weight="400", family=SERIF),
        text(150, 49, "CANADA", 6.5, NB_NAVY, weight="600", ls=2.4),
        split_serial(("KEX", 82, 120), ("512", 224, 118), 130, 56, NB_RED, 1.75, "500"),
    ],
    slogan=None,
    rim="#9aa0a6", rim_opacity=".35",
))

NL_BLUE = "#2457c8"

SPECS.append(dict(
    slug="newfoundland-and-labrador", state="Newfoundland and Labrador", country=CANADA,
    design="Pitcher Plant",
    face="#fbfbfb",
    art=pitcher_plant(176, 92, 0.2, flower="#e0603a", leaf="#4f8a3a"),
    name=None,
    serial=None,
    serial_extra=[
        split_serial(("JWZ", 84, 112), ("417", 236, 108), 100, 58, NL_BLUE, 1.6, "500"),
        text(158, 120, "Newfoundland", 16, "#4a4a4a", weight="500", family=SERIF),
        text(158, 128, "&", 7, "#4a4a4a", weight="500", family=SERIF),
        text(158, 141, "Labrador", 16, "#4a4a4a", weight="500", family=SERIF),
    ],
    slogan=None,
    rim="#9aa0a6", rim_opacity="0",
))

NT_INK = "#1c2c6e"

SPECS.append(dict(
    slug="northwest-territories", state="Northwest Territories", country=CANADA,
    design="Polar Bear",
    shape=BEAR_NWT,
    defs=linear("northwest-territories-sky",
                [("0", "#7fb0dc", None), ("0.26", "#ffffff", None), ("0.6", "#ffffff", None),
                 ("0.8", "#86b6e2", None), ("1", "#1a2f6e", None)]),
    face="url(#northwest-territories-sky)",
    art=(
        # spruce in silhouette along the bottom edge
        "".join(fir(cx, 150, h, h * 0.4, "#0e1630")
                for cx, h in ((14, 36), (22, 26), (30, 32), (40, 22)))
    ),
    name=None,
    serial=None,
    serial_extra=[
        text(110, 34, "SPECTACULAR", 18, NT_INK, family=CONDENSED,
             extra='textLength="123" lengthAdjust="spacingAndGlyphs"'),
        tall_serial(126, 97, "351204", 48, NT_INK, length=200, stretch=1.73, weight="500"),
        text(127, 115, "NORTHWEST TERRITORIES", 14, NT_INK, family=CONDENSED,
             extra='textLength="182" lengthAdjust="spacingAndGlyphs"'),
    ],
    slogan=None,
    rim=NT_INK, rim_opacity=".85", rim_width=4,
))

NS_BLUE = "#2853b8"

SPECS.append(dict(
    slug="nova-scotia", state="Nova Scotia", country=CANADA, design="Bluenose Plate",
    face="#fbfbfb",
    art=outlined_schooner(110, 32, 0.86),
    name="NOVA SCOTIA", name_fill=NS_BLUE, name_size=22, name_ls=0.4, name_y=31,
    serial=None,
    serial_extra=[split_serial(("GBT", 58, 94), ("472", 246, 94), 118, 56, NS_BLUE, 1.6, "500")],
    slogan="CANADA'S OCEAN PLAYGROUND", slogan_fill=NS_BLUE, slogan_size=12.5, slogan_ls=1,
    slogan_y=139,
    rim=NS_BLUE, rim_opacity="0",
))

NU_BLUE, NU_YELLOW = "#2a3f9a", "#f5e01a"

SPECS.append(dict(
    slug="nunavut", state="Nunavut", country=CANADA, design="Polar Bear",
    shape=BEAR_NU,
    face="#e6e7e9",
    art=(
        star(228, 38, 6.5, "#2a62a8")
        # the two sticker boxes printed under the number
        + '<g fill="none" stroke="#6b6e74" stroke-width=".7">'
          '<rect x="143" y="103" width="31" height="22"/><rect x="211" y="103" width="31" height="22"/></g>'
    ),
    name=None,
    serial=None,
    serial_extra=[
        text(181, 31, "ᓄᓇᕗᑦ", 11, "#2a62a8", weight="700"),
        text(170, 46, "Nunavut", 22, "#2a62a8", weight="400", family=SERIF),
        tall_serial(107, 97, "017", 40, NU_BLUE, length=75, stretch=1.42, weight="600"),
        # taller than it is wide on the plate, with a dark keyline
        f'<g transform="translate(153 51) scale(0.36 0.43)" stroke="#5a1015" stroke-width="2.5">'
        + inuksuk(0, 0, 1, "#d0262b") + "</g>",
        tall_serial(232, 97, "345", 40, NU_BLUE, length=82, stretch=1.42, weight="600"),
    ],
    slogan=None,
    # yellow edge, a navy keyline, then a thin yellow halo inside it
    over=(
        f'<g fill="none" clip-path="url(#nunavut-clip)">'
        f'<path d="{BEAR_NU}" stroke="{NU_YELLOW}" stroke-width="17"/>'
        f'<path d="{BEAR_NU}" stroke="#23367f" stroke-width="13"/>'
        f'<path d="{BEAR_NU}" stroke="{NU_YELLOW}" stroke-width="9"/></g>'
    ),
    rim=NU_YELLOW, rim_opacity="0",
))

ON_BLUE = "#1d4fae"

SPECS.append(dict(
    slug="ontario", state="Ontario", country=CANADA, design="Yours to Discover",
    face="#f4f5f6",
    name="ONTARIO", name_fill=ON_BLUE, name_size=23, name_ls=1, name_weight="400",
    name_family=SERIF, name_y=31,
    serial=None,
    serial_extra=[
        split_serial(("CPBK", 86, 132), ("123", 240, 94), 123, 57, ON_BLUE, 1.85, "500"),
        crown(156, 78, 0.21, ON_BLUE),
    ],
    slogan="YOURS TO DISCOVER", slogan_fill=ON_BLUE, slogan_size=12, slogan_ls=1,
    slogan_weight="400", slogan_family=SERIF, slogan_y=137,
    rim="#9aa0a6", rim_opacity=".45",
))

PE_GREEN = "#1d8a4a"

SPECS.append(dict(
    slug="prince-edward-island", state="Prince Edward Island", country=CANADA,
    design="Island Crest",
    face="#ffffff",
    art=pei_crest(128, 54, 0.44) + canada_flag(18, 127, 30),
    name="PRINCE EDWARD ISLAND", name_fill=PE_GREEN, name_size=18, name_ls=0.4,
    name_weight="500", name_y=29,
    serial=None,
    serial_extra=[split_serial(("614", 56, 96), ("JRM", 236, 104), 114, 56, PE_GREEN, 1.6, "500")],
    slogan="CANADA", slogan_fill=PE_GREEN, slogan_size=20, slogan_ls=2.4, slogan_weight="500",
    slogan_y=142,
    # the heavy green frame is part of the design
    over=f'<rect x="3.5" y="3.5" width="293" height="143" rx="13" fill="none" '
         f'stroke="{PE_GREEN}" stroke-width="5"/>',
    rim=PE_GREEN, rim_opacity="0",
))

QC_NAVY = "#0b1470"

SPECS.append(dict(
    slug="quebec", state="Quebec", country=CANADA, design="Je me souviens",
    face="#ffffff",
    name=None,
    serial=None,
    serial_extra=[
        # the flag square: a white fleur-de-lis on navy, set before the name
        f'<rect x="91" y="9" width="23" height="23" rx="1.5" fill="{QC_NAVY}"/>',
        fleur_de_lis(94.5, 11.5, 0.16, "#ffffff"),
        text(119, 31, "Québec", 24, QC_NAVY, anchor="start"),
        # tall, narrow embossed digits that run nearly edge to edge
        tall_serial(150, 114, "AFM 27K", 56, QC_NAVY, length=262, stretch=1.6, weight="600"),
    ],
    slogan="Je me souviens", slogan_fill=QC_NAVY, slogan_size=17, slogan_ls=0.2,
    slogan_y=138,
    # the heavy navy frame is part of the design, not a rim
    over=f'<rect x="5.5" y="5.5" width="289" height="139" rx="11" fill="none" '
         f'stroke="{QC_NAVY}" stroke-width="6"/>',
    rim=QC_NAVY, rim_opacity="0",
))

SK_GREEN, SK_TEAL = "#1c7a5a", "#1f9a86"

SPECS.append(dict(
    slug="saskatchewan", state="Saskatchewan", country=CANADA, design="Land of Living Skies",
    face="#fbfbf8",
    art=wheat_sheaf(156, 44, 60),
    name="Saskatchewan", name_fill=SK_GREEN, name_size=26, name_ls=0, name_weight="400",
    name_family=SERIF, name_y=32,
    serial=None,
    serial_extra=[split_serial(("512", 76, 100), ("HBK", 232, 108), 109, 56, SK_TEAL, 1.7, "500")],
    slogan="Land of Living Skies", slogan_fill=SK_GREEN, slogan_size=18, slogan_ls=0,
    slogan_weight="400", slogan_family=SERIF, slogan_style="italic", slogan_y=139,
    rim="#9aa0a6", rim_opacity=".4",
))


def klondike_rules(red="#d0262b", orange="#e8822a"):
    """The paired rules either side of 'The Klondike', each ending in a diamond."""
    out = []
    for x0, x1, dx in ((14, 64, 70), (236, 286, 230)):
        out.append(f'<rect x="{x0}" y="19.5" width="{x1 - x0}" height="2.4" fill="{red}"/>')
        out.append(f'<rect x="{x0}" y="24" width="{x1 - x0}" height="1.6" fill="{orange}"/>')
        out.append(f'<rect x="{dx - 3.4}" y="19.4" width="6.8" height="6.8" fill="{red}" '
                   f'transform="rotate(45 {dx} 22.8)"/>')
    return "".join(out)


SPECS.append(dict(
    slug="yukon", state="Yukon", country=CANADA, design="The Klondike",
    face="#fbfbf9",
    art=(
        klondike_rules()
        + '<rect y="116" width="300" height="34" fill="#4a8fd6"/>'
        + '<rect y="118.5" width="300" height="1.6" fill="#ffffff" opacity=".9"/>'
        # printed month box; the year sticker goes opposite it
        + '<rect x="12" y="124" width="38" height="18" rx="2" fill="#1f5fae"/>'
        + text(31, 138, "SEP", 12, "#ffffff", ls=0.6)
        + prospector(9, 34, 0.7)
    ),
    name="The Klondike", name_fill="#d0262b", name_size=20, name_ls=0.4, name_y=29,
    name_family=SERIF,
    serial=None,
    serial_extra=[
        tall_serial(188, 98, "JBK37", 50, "#141414", length=190, stretch=1.6, weight="500"),
        # the red script name sits on a white drop shadow
        text(151.6, 142.4, "Yukon", 29, "#ffffff", family=SERIF, style="italic"),
        text(150, 141, "Yukon", 29, "#d0262b", family=SERIF, style="italic"),
    ],
    slogan=None,
    rim="#1a1a1a", rim_opacity=".85",
))


# ------------------------------------------------------------------- Mexico
# The 31 states and Mexico City. Each was drawn from the current private-car
# plate shown on worldlicenseplates.com (as of 2026). Mexican plates share a
# layout -- white face, tall condensed XXX-000-X serial -- and differ in their
# header and footer graphics, so the bands below are shared.

MEXICO = "Mexico"
MX_INK = "#16181d"


def mx_serial(body, fill=MX_INK, baseline=106, length=238):
    # Mexican dies are thinner than US ones
    return tall_serial(150, baseline, body, 52, fill, length=length, stretch=1.62, weight="400")


def band(y, h, fill, opacity=None):
    op = f' opacity="{opacity}"' if opacity is not None else ""
    return f'<rect y="{y}" width="300" height="{h}" fill="{fill}"{op}/>'


def triangle_band(y, h, colors, step=18):
    """A run of alternating triangles, as on Aguascalientes' 2023 footer."""
    out = []
    for i, x in enumerate(range(-step, 300 + step, step)):
        c = colors[i % len(colors)]
        out.append(f'<polygon points="{x},{y + h} {x + step / 2},{y} {x + step},{y + h}" fill="{c}"/>')
        out.append(f'<polygon points="{x + step / 2},{y} {x + step},{y + h} {x + step * 1.5},{y}" '
                   f'fill="{colors[(i + 2) % len(colors)]}" opacity=".7"/>')
    return "".join(out)


def folk_band(y, h, colors, step=14):
    """Stepped diamonds in bright colours, a folk-textile footer."""
    out = [band(y, h, colors[0])]
    for i, x in enumerate(range(0, 300 + step, step)):
        c = colors[1 + i % (len(colors) - 1)]
        cy = y + h / 2
        out.append(f'<polygon points="{x},{cy} {x + step / 2},{y + 1.5} {x + step},{cy} {x + step / 2},{y + h - 1.5}" fill="{c}"/>')
        out.append(f'<rect x="{x + step / 2 - 1.2}" y="{cy - 1.2}" width="2.4" height="2.4" fill="#ffffff"/>')
    return "".join(out)


def ornament_band(y, h, fill, ink="#ffffff"):
    """A dark band with a repeating scroll ornament (Estado de México, Campeche)."""
    out = [band(y, h, fill)]
    cy = y + h / 2
    for x in range(6, 300, 16):
        out.append(f'<path d="M{x} {cy} q4 -{h * 0.32:.1f} 8 0 t8 0" fill="none" stroke="{ink}" stroke-width="1.4" opacity=".8"/>')
        out.append(f'<circle cx="{x + 8}" cy="{cy}" r="1.3" fill="{ink}" opacity=".8"/>')
    return "".join(out)


def city_silhouette(y, fill, accent):
    """Domes, towers and arcades along a footer (San Luis Potosí)."""
    out = [f'<g fill="{fill}">']
    x = 0
    k = 0
    while x < 300:
        kind = k % 4
        if kind == 0:
            out.append(f'<rect x="{x}" y="{y - 10}" width="14" height="{150 - y + 10}"/>'
                       f'<path d="M{x} {y - 10} a7 7 0 0 1 14 0 Z"/>')
            x += 16
        elif kind == 1:
            out.append(f'<rect x="{x}" y="{y - 18}" width="6" height="{150 - y + 18}"/>'
                       f'<path d="M{x} {y - 18} l3 -6 l3 6 Z"/>')
            x += 8
        elif kind == 2:
            out.append(f'<rect x="{x}" y="{y - 4}" width="20" height="{150 - y + 4}"/>')
            x += 21
        else:
            out.append(f'<rect x="{x}" y="{y - 8}" width="10" height="{150 - y + 8}"/>')
            x += 12
        k += 1
    out.append("</g>")
    out.append(band(146, 4, accent))
    return "".join(out)


def mx_mark(cx, cy, r, colors):
    """A small stacked-chevron government mark (Chiapas 'Humanismo que transforma')."""
    out = []
    for i, c in enumerate(colors):
        dx = (i - (len(colors) - 1) / 2) * r * 0.9
        out.append(f'<path d="M{cx + dx - r * 0.45:.1f} {cy - r * 0.4:.1f} l{r * 0.45:.1f} {r * 0.4:.1f} '
                   f'l{-r * 0.45:.1f} {r * 0.4:.1f}" fill="none" stroke="{c}" stroke-width="{r * 0.28:.1f}" '
                   f'stroke-linecap="round" stroke-linejoin="round"/>')
    return "".join(out)


def mx(slug, state, design, serial, art="", header=None, footer=None, face="#fbfbfb",
       ink=MX_INK, rim="#8a9098", rim_opacity=".45", serial_baseline=106, **kw):
    """A Mexican plate: header text in `header` = (text, size, fill, y, extra kw),
    footer the same, `art` drawn under everything."""
    spec = dict(slug=slug, state=state, country=MEXICO, design=design, face=face, art=art,
                name=None, slogan=None, serial=None,
                serial_extra=[mx_serial(serial, ink, serial_baseline)], rim=rim, rim_opacity=rim_opacity)
    for key, part in (("name", header), ("slogan", footer)):
        if part:
            text_, size, fill, y = part[:4]
            spec[key] = text_
            spec[f"{key}_size"], spec[f"{key}_fill"], spec[f"{key}_y"] = size, fill, y
            spec[f"{key}_ls"] = 0.8
            for k2, v in (part[4] if len(part) > 4 else {}).items():
                spec[f"{key}_{k2}"] = v
    spec.update(kw)
    SPECS.append(spec)


mx("aguascalientes", "Aguascalientes", "Gigante de México", "AKK-180-E",
   art=triangle_band(124, 20, ("#e84a8a", "#3f8fd6", "#f2c230", "#7a4fc4")) + band(144, 6, "#e84a8a"),
   header=("Aguascalientes", 17, "#1f5fbf", 26, {"weight": "700", "family": SERIF, "ls": 0}),
   footer=("Gigante de México", 7, "#ffffff", 138, {"style": "italic"}))

mx("baja-california", "Baja California", "Baja California 2022", "BMA-335-A",
   art=('<rect width="300" height="30" fill="#c8203c"/><rect y="30" width="300" height="4" fill="#e8708a"/>'
        '<rect y="124" width="300" height="26" fill="#c8203c"/><rect y="120" width="300" height="4" fill="#e8708a"/>'),
   header=("BAJA CALIFORNIA", 15, "#ffffff", 22),
   footer=("02 Baja California México", 9, "#ffffff", 140), serial_baseline=110)

mx("baja-california-sur", "Baja California Sur", "Baja California Sur 2024", "CZZ-511-A",
   art=('<rect width="300" height="30" fill="#0f8a7a"/><rect y="30" width="300" height="3" fill="#2a5fae"/>'
        '<rect y="140" width="300" height="10" fill="#0f8a7a"/>'),
   header=("BAJA CALIFORNIA SUR", 14, "#ffffff", 22), serial_baseline=112)

mx("campeche", "Campeche", "Campeche 2026", "DKT-753-B",
   art=ornament_band(126, 24, "#d94a7a"),
   header=None)
SPECS[-1]["serial_extra"].append(
    "".join(text(84 + i * 19, 28, ch, 17, c, weight="800")
            for i, (ch, c) in enumerate(zip("CAMPECHE", ("#e84a3a", "#f2a12a", "#2fa84a", "#1f8fd6",
                                                         "#7a4fc4", "#e84a8a", "#f2c230", "#2fa8a0")))))

mx("chiapas", "Chiapas", "Humanismo que Transforma", "DLY-294-K",
   art=mx_mark(150, 132, 9, ("#d6336c", "#2f9a5a", "#d6336c")),
   header=("CHIAPAS", 13, "#d6336c", 22, {"x": 170}),
   footer=("HUMANISMO QUE TRANSFORMA", 6, "#d6336c", 146))

mx("chihuahua", "Chihuahua", "Chihuahua 2022", "ERR-211-A", ink="#1c2f6e",
   art=('<rect x="40" y="8" width="220" height="22" rx="3" fill="#2a4fa8"/>'
        '<rect y="132" width="300" height="8" fill="#2a4fa8"/>'),
   header=("CHIHUAHUA", 16, "#ffffff", 25, {"ls": 2}),
   footer=("TRANSPORTE PRIVADO AUTOMÓVIL", 5.5, "#ffffff", 138))

mx("coahuila", "Coahuila", "Pa' Delante", "FAA-887-C", face="#eef2f6",
   art=('<circle cx="98" cy="20" r="11" fill="none" stroke="#1f7a3a" stroke-width="4" '
        'stroke-dasharray="52 18" transform="rotate(40 98 20)"/>'
        '<rect x="122" y="126" width="56" height="12" rx="2" fill="#1f7a3a"/>'),
   header=("COAHUILA", 17, "#1f5a32", 27, {"x": 160, "ls": 1.6}),
   footer=("PA'DELANTE", 7, "#ffffff", 135))

mx("colima", "Colima", "Colima 2022", "FSR-246-A",
   art=('<path d="M170 150 L230 116 L300 116 L300 150 Z" fill="#2a5fae"/>'
        '<path d="M206 150 L248 126 L300 126 L300 150 Z" fill="#ffffff"/>'
        '<path d="M232 150 L262 134 L300 134 L300 150 Z" fill="#d6333f"/>'),
   header=("COLIMA", 13, "#2a2d36", 22, {"family": SERIF}))

mx("ciudad-de-mexico", "Ciudad de México", "Ciudad de México", "Z95-BER", face="#eef0f2",
   art=('<rect x="112" y="10" width="14" height="14" rx="2" fill="#2f7a4a"/>'
        '<rect x="132" y="10" width="14" height="14" rx="2" fill="#8a8f97"/>'
        '<rect x="152" y="10" width="14" height="14" rx="2" fill="#2f7a4a"/>'
        '<rect x="172" y="10" width="14" height="14" rx="2" fill="#8a8f97"/>'),
   footer=("09 CIUDAD DE MÉXICO", 11, MX_INK, 136))

mx("durango", "Durango", "Durango 2023", "GFF-030-C", ink="#3a3f47",
   art="".join(text(128 + i * 15, 30, ch, 20, c, weight="800")
               for i, (ch, c) in enumerate(zip("DGO.", ("#d6333f", "#2a5fae", "#2f9a5a", "#f2a12a"))))
       + '<rect y="142" width="300" height="8" fill="#2f9a5a" opacity=".5"/>',
   footer=("DURANGO", 11, "#3a3f47", 134, {"family": SERIF}))

mx("guanajuato", "Guanajuato", "Gobierno de la Gente", "GKB-533-G",
   art='<rect y="122" width="300" height="28" fill="#1f3a8a"/>',
   header=("GUANAJUATO", 16, "#1f3a8a", 25, {"family": SERIF, "ls": 1.4}),
   footer=("GOBIERNO DE LA GENTE", 11, "#ffffff", 138), serial_baseline=110)

mx("guerrero", "Guerrero", "Guerrero 2025", "GZT-104-J", face="#7a1f2e", ink="#f4f1ea",
   art='<rect y="130" width="300" height="20" fill="#d98aa0"/>',
   header=("GUERRERO", 10, "#f4f1ea", 20),
   footer=("TRANSPORTE PRIVADO AUTOMÓVIL", 6, "#7a1f2e", 143), rim="#ffffff", rim_opacity=".5")

mx("hidalgo", "Hidalgo", "Hidalgo 2023", "HPP-338-C",
   art='<rect y="122" width="300" height="28" fill="#8a1c2e"/>',
   header=("HIDALGO", 11, "#8a1c2e", 21),
   footer=("HIDALGO", 16, "#ffffff", 141, {"ls": 2}), serial_baseline=110)

mx("jalisco", "Jalisco", "Jalisco 2025", "JWN-340-A",
   art="".join(f'<rect x="{112 + i * 16}" y="8" width="12" height="16" rx="2" fill="{c}"/>'
               for i, c in enumerate(("#2a5fae", "#d6333f", "#f2a12a", "#2fa8a0", "#7a4fc4"))),
   footer=("JALISCO", 13, "#2a5fae", 136, {"ls": 2}))

mx("estado-de-mexico", "Estado de México", "Estado de México 2024", "MLM-797-B",
   art=ornament_band(124, 26, "#8a1c2e"),
   header=("ESTADO DE MÉXICO", 10, "#8a1c2e", 22), serial_baseline=112)

mx("michoacan", "Michoacán", "Michoacán 2022", "PUL-682-B",
   art='<rect width="300" height="30" fill="#b3194a"/><rect y="30" width="300" height="3" fill="#e8708a"/>',
   header=("GOBIERNO DE MICHOACÁN", 9, "#ffffff", 20),
   footer=("Michoacán", 15, "#b3194a", 138, {"family": SERIF, "style": "italic", "ls": 0}),
   serial_baseline=112)

mx("morelos", "Morelos", "La Tierra que nos Une", "RDK-178-E", face="#1f4a32", ink="#d9efe0",
   art='<rect y="0" width="300" height="150" fill="url(#morelos-sheen)"/>',
   defs=linear("morelos-sheen", [("0", "#2f6a48", None), ("1", "#143a26", None)]),
   header=("MORELOS", 11, "#d9efe0", 21, {"x": 230}),
   footer=("LA TIERRA QUE NOS UNE", 8, "#d9efe0", 140), rim="#d9efe0", rim_opacity=".5")

mx("nayarit", "Nayarit", "Nayarit 2022", "REE-488-A",
   art=folk_band(122, 22, ("#f6f2e8", "#d6333f", "#2a5fae", "#f2a12a", "#2fa84a", "#e84a8a"))
       + '<rect x="118" y="134" width="64" height="12" rx="2" fill="#2a5fae"/>',
   header=("Nayarit", 12, "#2a5fae", 21, {"family": SERIF, "style": "italic", "ls": 0}),
   footer=("NAYARIT", 9, "#ffffff", 143.5, {"ls": 1.6}), serial_baseline=110)

mx("nuevo-leon", "Nuevo León", "Nuevo León 2022", "SYY-677-A",
   art='<path d="M150 8 l8 4 v8 c0 6 -4 9 -8 11 c-4 -2 -8 -5 -8 -11 v-8 Z" fill="#c9a23a"/>',
   footer=("NUEVO LEÓN", 12, "#2a2d36", 138, {"x": 214, "ls": 1.2}))

mx("oaxaca", "Oaxaca", "Oaxaca 2023", "THH-070-A",
   art=folk_band(124, 26, ("#ffffff", "#d6336c", "#2a5fae", "#f2a12a", "#2fa84a", "#7a4fc4")),
   header=("OAXACA", 15, "#d6336c", 24, {"ls": 2}), serial_baseline=110)

mx("puebla", "Puebla", "Pensar en Grande", "UEE-625-B", ink="#3a3f47",
   art='<rect y="122" width="300" height="28" fill="#8a1c46"/>',
   header=("PUEBLA", 15, "#b3194a", 24, {"ls": 2}),
   footer=("Pensar en Grande", 14, "#ffffff", 141, {"family": SERIF, "style": "italic", "ls": 0}),
   serial_baseline=110)

mx("queretaro", "Querétaro", "Querétaro 2022", "UMD-050-D", face="#f4f7fb",
   art=('<rect y="122" width="300" height="28" fill="#1f3a8a"/>'
        '<rect x="12" y="10" width="14" height="16" rx="2" fill="#2a6fd0"/>' + text(19, 22.5, "T", 11, "#ffffff")),
   footer=("QUERÉTARO", 15, "#ffffff", 140, {"ls": 1.6}), serial_baseline=110)

mx("quintana-roo", "Quintana Roo", "Quintana Roo 2026", "URH-462-P",
   art=('<circle cx="100" cy="19" r="8" fill="none" stroke="#8a1c2e" stroke-width="3"/>'
        '<rect y="140" width="300" height="10" fill="#8a3a2a"/>'),
   header=("Quintana Roo", 15, "#8a1c2e", 24, {"x": 160, "family": SERIF, "ls": 0}))

mx("san-luis-potosi", "San Luis Potosí", "San Luis Potosí 2022", "VER-050-B",
   art=city_silhouette(132, "#8cc46a", "#2a6fd0"),
   header=("SAN LUIS POTOSÍ", 13, "#2f9a3a", 23, {"ls": 1.2}), serial_baseline=110)

mx("sinaloa", "Sinaloa", "Sinaloa 2023", "VLW-829-D",
   art=('<path d="M150 128 l6 2 v6 c0 4 -3 6 -6 8 c-3 -2 -6 -4 -6 -8 v-6 Z" fill="#c8202e"/>'
        '<rect x="20" y="8" width="10" height="10" fill="#c8202e"/>'),
   footer=("SINALOA          MÉXICO", 10, "#2a2d36", 140, {"ls": 1.4}))

mx("sonora", "Sonora", "Sonora 2017", "VZW-607-A",
   art=('<path d="M90 30 C130 20 180 34 220 22" fill="none" stroke="#2a5fae" stroke-width="3"/>'
        '<path d="M0 146 C60 132 120 144 170 136 L170 150 L0 150 Z" fill="#2a5fae" opacity=".8"/>'
        '<path d="M220 150 C250 136 280 138 300 132 L300 150 Z" fill="#f08a2a"/>'),
   header=("SONORA", 14, "#2a2d36", 21, {"ls": 2.4}))

mx("tabasco", "Tabasco", "Tabasco 2026", "WNZ-900-C",
   art=('<g fill="#a8443a">' + "".join(
        f'<rect x="{x + (8 if r % 2 else 0)}" y="{120 + r * 8}" width="14" height="6" rx="1"/>'
        for r in range(4) for x in range(-8, 300, 16)) + "</g>"),
   header=("TABASCO", 14, "#8a1c2e", 23, {"ls": 2}), serial_baseline=108)

mx("tamaulipas", "Tamaulipas", "Tamaulipas 2025", "XBA-181-D", ink="#2a2d36",
   art=('<path d="M0 132 C80 118 200 140 300 124 L300 150 L0 150 Z" fill="#c8202e"/>'
        '<path d="M0 142 C90 130 200 150 300 136 L300 150 L0 150 Z" fill="#1f3a8a"/>'),
   header=("Tamaulipas", 13, "#c8202e", 22, {"family": SERIF, "ls": 0}))

mx("tlaxcala", "Tlaxcala", "Tlaxcala 2023", "XVW-646-C",
   art=('<rect y="122" width="300" height="16" fill="#8a1c46"/>'
        '<rect y="138" width="300" height="12" fill="#1f2a6a"/>'),
   header=("TLAXCALA", 10, "#2a2d36", 21, {"ls": 1.6}),
   footer=("TLAXCALA", 12, "#ffffff", 134, {"ls": 1.6}), serial_baseline=110)

mx("veracruz", "Veracruz", "Veracruz 2019", "YFJ-800-A",
   art='<path d="M120 128 l6 -6 l6 6 l-6 6 Z" fill="#2f9a5a"/>',
   header=("VERACRUZ", 16, "#1f3a8a", 24, {"ls": 1.6}),
   footer=("VERACRUZ", 10, "#1f3a8a", 135, {"x": 162}))

mx("yucatan", "Yucatán", "Yucatán 2025", "ZAV-415-F",
   art=('<rect x="106" y="9" width="88" height="17" rx="3" fill="#8a1c2e"/>'
        '<rect y="140" width="300" height="4" fill="#c9a23a"/><rect y="144" width="300" height="6" fill="#8a1c2e"/>'),
   header=("YUCATÁN", 11, "#ffffff", 21.5, {"ls": 1.6}))

mx("zacatecas", "Zacatecas", "Zacatecas 2022", "ZHA-784-C",
   defs=linear("zacatecas-hill", [("0", "#f08ab0", None), ("1", "#d6336c", None)]),
   art=ridge([(0, 150), (0, 136), (40, 128), (70, 120), (96, 126), (120, 112), (150, 118), (180, 110),
              (210, 124), (250, 120), (300, 132), (300, 150)], "url(#zacatecas-hill)"),
   header=("ZACATECAS", 14, "#8a1c2e", 23, {"ls": 2}), serial_baseline=106)


# -------------------------------------------------------------------- output

SQL_HEADER = """-- Plate artwork for every US state plus the District of Columbia.
--
-- GENERATED by scripts/build_plate_svgs.py from us-license-plates-imp.csv --
-- edit those, not this file.
--
-- Matches on `state`, so it is safe to re-run: every execution overwrites
-- svg_code and the design name, description and reasoning with the current
-- values from the generator and us-license-plates-imp.csv.
--
--     psql -d platefind_db -f migrations/002_plate_svgs.sql
--
-- Each SVG is dollar-quoted because the markup contains single quotes.

BEGIN;

WITH designs(state, design_name, design_description, design_reasoning, svg) AS (VALUES
"""

SQL_FOOTER = """)
UPDATE plates AS p
   SET svg_code = d.svg,
       design_name = d.design_name,
       design_description = d.design_description,
       design_reasoning = d.design_reasoning
  FROM designs AS d
 WHERE p.state = d.state
   AND p.country = 'United States';

COMMIT;

-- Anything listed here did not get artwork: the plates row is missing, its
-- country is not 'United States', or its state is spelled differently.
SELECT state, country
  FROM plates
 WHERE svg_code IS NULL OR svg_code = ''
 ORDER BY state;
"""


def sql_str(value):
    return "'" + str(value).replace("'", "''") + "'"


def write_sql(built, seeds):
    built = [(spec, svg) for spec, svg in built if country_of(spec) == US]
    rows = []
    for i, (spec, svg) in enumerate(built):
        assert "$svg$" not in svg, f"{spec['slug']}: markup collides with the dollar quote"
        seed = seeds[spec["state"]]
        assert seed["design_name"] == spec["design"], (
            f"{spec['state']}: CSV calls it {seed['design_name']!r}, artwork says {spec['design']!r}")
        cast = "::text" if i == 0 else ""
        cells = [sql_str(seed[k]) + cast for k in
                 ("state", "design_name", "design_description", "design_reasoning")]
        comma = "," if i < len(built) - 1 else ""
        rows.append(f"  ({', '.join(cells)},\n   $svg${svg}$svg${cast}){comma}")
    os.makedirs(os.path.dirname(SQL_PATH), exist_ok=True)
    with open(SQL_PATH, "w") as fh:
        fh.write(SQL_HEADER + "\n".join(rows) + "\n" + SQL_FOOTER)


CA_SQL_PATH = os.path.join(ROOT, "migrations", "003_canada_plates.sql")

CA_SQL_HEADER = """-- Canadian plates: all ten provinces and three territories.
--
-- GENERATED by scripts/build_plate_svgs.py from ca-license-plates-imp.csv --
-- edit those, not this file.
--
-- Unlike 002, the rows do not exist yet, so this inserts them. It is safe to
-- re-run: a province already in the table is not inserted twice, and every
-- run refreshes the design text and svg_code from the generator.
--
--     psql -d platefind_db -f migrations/003_canada_plates.sql
--
-- Each SVG is dollar-quoted because the markup contains single quotes.

BEGIN;

CREATE TEMP TABLE canada_plates (
    state TEXT, country TEXT, design_name TEXT,
    design_description TEXT, design_reasoning TEXT, svg TEXT
) ON COMMIT DROP;

INSERT INTO canada_plates VALUES
"""

CA_SQL_FOOTER = """;

INSERT INTO plates (state, country, design_name, design_description, design_reasoning, svg_code)
SELECT c.state, c.country, c.design_name, c.design_description, c.design_reasoning, c.svg
  FROM canada_plates AS c
 WHERE NOT EXISTS (
       SELECT 1 FROM plates AS p WHERE p.state = c.state AND p.country = c.country);

UPDATE plates AS p
   SET design_name = c.design_name,
       design_description = c.design_description,
       design_reasoning = c.design_reasoning,
       svg_code = c.svg
  FROM canada_plates AS c
 WHERE p.state = c.state
   AND p.country = c.country;

COMMIT;

-- Should list all 13 with has_svg = t.
SELECT state, svg_code IS NOT NULL AS has_svg
  FROM plates
 WHERE country = 'Canada'
 ORDER BY state;
"""


def write_insert_sql(built, seeds, country, path, header, footer):
    """A migration that inserts a country's plates (the rows don't exist yet)
    and refreshes their text and artwork on every run."""
    rows = []
    plates = [(spec, svg) for spec, svg in built if country_of(spec) == country]
    for i, (spec, svg) in enumerate(plates):
        assert "$svg$" not in svg, f"{spec['slug']}: markup collides with the dollar quote"
        seed = seeds[spec["state"]]
        assert seed["design_name"] == spec["design"], (
            f"{spec['state']}: CSV calls it {seed['design_name']!r}, artwork says {spec['design']!r}")
        cells = [sql_str(seed[k]) for k in
                 ("state", "country", "design_name", "design_description", "design_reasoning")]
        comma = "," if i < len(plates) - 1 else ""
        rows.append(f"  ({', '.join(cells)},\n   $svg${svg}$svg$){comma}")
    with open(path, "w") as fh:
        fh.write(header + "\n".join(rows) + footer)


MX_SQL_PATH = os.path.join(ROOT, "migrations", "004_mexico_plates.sql")
MX_SQL_HEADER = (CA_SQL_HEADER
    .replace("-- Canadian plates: all ten provinces and three territories.",
             "-- Mexican plates: all 31 states and Mexico City.")
    .replace("ca-license-plates-imp.csv", "mx-license-plates-imp.csv")
    .replace("a province already in the table", "a state already in the table")
    .replace("003_canada_plates.sql", "004_mexico_plates.sql")
    .replace("canada_plates", "mexico_plates"))
MX_SQL_FOOTER = (CA_SQL_FOOTER
    .replace("canada_plates", "mexico_plates")
    .replace("-- Should list all 13 with has_svg = t.", "-- Should list all 32 with has_svg = t.")
    .replace("WHERE country = 'Canada'", "WHERE country = 'Mexico'"))

STACK_SQL_PATH = os.path.join(ROOT, "migrations", "014_north_carolina_art.sql")

STACK_SQL_HEADER = """-- Plate stacks: every US specialty plate, plus the other US issuers
-- (Puerto Rico, the territories, federal, diplomatic and tribal plates).
--
-- Each new numbered file supersedes the last (005 to 013 already ran in
-- production): 014 adds 189 more North Carolina plates from NCDMV's Special
-- Registration Plate Guidebook (4th ed., March 2025): every civic club,
-- collegiate, military and veteran, special interest and NASCAR theme plate
-- still issued (government, antique, disability, motorcycle and
-- renewal-only plates left out), drawn against the guidebook's images, and
-- redraws the existing First in Flight rows to the same dies. 013 adds 404 more Pennsylvania plates from PennDOT's
-- catalog: every military and veteran plate, the remaining special fund
-- and specialty plates, and every special organization plate the catalog
-- shows an image for (27 still show "image to come"). 012 adds New Mexico's full list of specialty plates, 60 new
-- rows (every passenger plate on the MVD's current plate pages, plus those
-- only in its Chapter 7 Special Plates manual), drawn against the MVD's
-- images, and redraws and redescribes the three existing New Mexico rows. 011 rewrites the descriptions of the hand-drawn states'
-- plates (Alabama, Arizona, Arkansas, California, Florida, Georgia, North
-- Carolina, Pennsylvania, Tennessee and Virginia) to say what each plate
-- looks like and what it supports, checked against each state's official
-- plate pages, brochure or law (72 Tennessee designs are unchecked), and
-- fills in info_url for them; no new rows or art. 010 adds the info_url column, a link to the official page of
-- the organization or program a specialty plate supports, and carries the
-- same rows as 009 (links are filled in by later batches). 009 added the rest of Florida's specialty plates, 130 more
-- (every plate in the FLHSMV license plate brochure, rev. Oct 2026, beyond
-- the top 20 in 007), unranked and drawn against the brochure. 008 added the top 20 for Virginia (DMV plate pages), North
-- Carolina (NCDMV Special Registration Plate Guidebook), Pennsylvania
-- (PennDOT plate catalog), Alabama (ranked by the Dept. of Revenue's FY2025
-- registrations, drawn against its plate gallery), Arkansas (unranked,
-- drawn against the DFA specialty plate pages), Georgia (ranked by SIXT's
-- and the AJC's July 2025 counts from DOR data, drawn against the DOR plate
-- pages), California (all 14 special interest plates, unranked, drawn
-- against the DMV plate pages) and Arizona (ADOT's 2025 top 10 in order plus
-- ten unranked, drawn against the MVD Now plate gallery). It is the same
-- idempotent
-- upsert, so it only adds the new rows and refreshes art, text and order on
-- the rest.
--
-- GENERATED by scripts/build_plate_svgs.py from us-specialty-plates-imp.csv and
-- us-other-issuers-imp.csv -- edit those (and scripts/specialty_plates.py),
-- not this file.
--
-- Each state is now a stack of plates. stack_order puts them in order, 1 being
-- the standard plate on top; popularity_rank is the plate's place in the
-- state's latest published count (NULL when the state publishes no ranking;
-- no new ranks are added); info_url links the organization the plate supports.
--
-- Safe to re-run: the columns are only added once, a plate already in the
-- table (same state, country and design name) is not inserted twice, and every
-- run refreshes the text, order, rank, link and svg_code.
--
--     psql -d platefind_db -f migrations/014_north_carolina_art.sql
--
-- Each SVG is dollar-quoted because the markup contains single quotes.

BEGIN;

ALTER TABLE plates ADD COLUMN IF NOT EXISTS stack_order INTEGER NOT NULL DEFAULT 1;
ALTER TABLE plates ADD COLUMN IF NOT EXISTS popularity_rank INTEGER;
ALTER TABLE plates ADD COLUMN IF NOT EXISTS info_url TEXT;
-- Descriptions now run up to about 450 characters (the skill's standard);
-- the original table capped them at VARCHAR(255).
ALTER TABLE plates ALTER COLUMN design_description TYPE TEXT;

CREATE TEMP TABLE stack_plates (
    state TEXT, country TEXT, design_name TEXT, design_description TEXT,
    design_reasoning TEXT, stack_order INTEGER, popularity_rank INTEGER, info_url TEXT, svg TEXT
) ON COMMIT DROP;

INSERT INTO stack_plates VALUES
"""

STACK_SQL_FOOTER = """;

INSERT INTO plates (state, country, design_name, design_description, design_reasoning,
                    stack_order, popularity_rank, info_url, svg_code)
SELECT s.state, s.country, s.design_name, s.design_description, s.design_reasoning,
       s.stack_order, s.popularity_rank, s.info_url, s.svg
  FROM stack_plates AS s
 WHERE NOT EXISTS (
       SELECT 1 FROM plates AS p
        WHERE p.state = s.state AND p.country = s.country AND p.design_name = s.design_name);

UPDATE plates AS p
   SET design_description = s.design_description,
       design_reasoning = s.design_reasoning,
       stack_order = s.stack_order,
       popularity_rank = s.popularity_rank,
       info_url = s.info_url,
       svg_code = s.svg
  FROM stack_plates AS s
 WHERE p.state = s.state
   AND p.country = s.country
   AND p.design_name = s.design_name;

-- Every state's standard plate (the rows from 002) tops its stack and is its
-- most common plate.
UPDATE plates AS p
   SET stack_order = 1, popularity_rank = 1
 WHERE p.country = 'United States'
   AND NOT EXISTS (
       SELECT 1 FROM stack_plates AS s WHERE s.state = p.state AND s.design_name = p.design_name);

COMMIT;

-- One row per issuer: the plate count and how many still lack artwork (0).
SELECT state, count(*) AS plates, count(*) FILTER (WHERE svg_code IS NULL) AS missing_svg
  FROM plates
 WHERE country = 'United States'
 GROUP BY state
 ORDER BY state;
"""


def write_stack_sql(built_extra, rows):
    out = []
    for i, ((spec, svg), row) in enumerate(zip(built_extra, rows)):
        assert spec["state"] == row["state"] and spec["design"] == row["design_name"]
        assert "$svg$" not in svg, f"{spec['slug']}: markup collides with the dollar quote"
        rank = row.get("popularity_rank") or ""
        cells = [sql_str(row[k]) for k in
                 ("state", "country", "design_name", "design_description", "design_reasoning")]
        cells.append(str(int(row.get("stack_order") or 1)))
        cells.append(str(int(rank)) if rank else "NULL")
        url = (row.get("info_url") or "").strip()
        assert not url or url.startswith("https://"), f"{spec['slug']}: info_url must be https: {url}"
        cells.append(sql_str(url) if url else "NULL")
        comma = "," if i < len(rows) - 1 else ""
        out.append(f"  ({', '.join(cells)},\n   $svg${svg}$svg$){comma}")
    with open(STACK_SQL_PATH, "w") as fh:
        fh.write(STACK_SQL_HEADER + "\n".join(out) + STACK_SQL_FOOTER)


PREVIEW = """<!doctype html>
<meta charset="utf-8"><title>PlateFind artwork</title>
<style>
 body{{margin:0;padding:28px;background:#11151c;color:#e7ecf3;
      font:15px/1.4 -apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif}}
 h1{{font-size:19px;margin:0 0 4px}} p{{margin:0 0 24px;color:#93a0b2;font-size:13.5px}}
 .grid{{display:grid;gap:20px;grid-template-columns:repeat(auto-fill,minmax(230px,1fr))}}
 figure{{margin:0}} .p{{aspect-ratio:2/1;border-radius:10px;overflow:hidden}}
 figcaption{{margin-top:7px;font-size:12.5px;color:#93a0b2}}
 h2{{font-size:15px;margin:28px 0 12px;color:#c3ccd8}}
 b{{display:block;color:#e7ecf3;font-size:13.5px;font-weight:600}}
</style>
<h1>PlateFind plate artwork</h1>
<p>{n} designs &middot; generated by scripts/build_plate_svgs.py</p>
{sections}
"""


def write_preview(built, extra=()):
    sections = []
    for country in (US, CANADA, MEXICO):
        cards = "".join(
            f'<figure><div class="p">{svg}</div>'
            f'<figcaption><b>{esc(s["state"])}</b>{esc(s["design"])}</figcaption></figure>'
            for s, svg in built if country_of(s) == country
        )
        sections.append(f'<h2>{esc(country)}</h2><div class="grid">{cards}</div>')
    # every US stack, standard plate first, so a state's plates sit side by side
    standards = {s["state"]: svg for s, svg in built if country_of(s) == US}
    by_state = {}
    for s, svg in extra:
        by_state.setdefault(s["state"], []).append((s, svg))
    for state in sorted(set(standards) | set(by_state)):
        plates = ([({"state": state, "design": "Standard"}, standards[state])] if state in standards else [])
        plates += by_state.get(state, [])
        if len(plates) < 2 and state in standards:
            continue
        cards = "".join(
            f'<figure><div class="p">{svg}</div><figcaption>{esc(s["design"])}</figcaption></figure>'
            for s, svg in plates)
        sections.append(f'<h2>{esc(state)} &middot; {len(plates)}</h2><div class="grid">{cards}</div>')
    with open(os.path.join(SVG_DIR, "preview.html"), "w") as fh:
        fh.write(PREVIEW.format(n=len(built) + len(extra), sections="".join(sections)))


def main():
    os.makedirs(SVG_DIR, exist_ok=True)
    seen = set()
    built = []
    for spec in SPECS:
        assert spec["state"] not in seen, f"duplicate state {spec['state']}"
        seen.add(spec["state"])
        svg = build(spec)
        built.append((spec, svg))
        with open(os.path.join(SVG_DIR, f"{spec['slug']}.svg"), "w") as fh:
            fh.write(svg + "\n")

    # each country's CSV is its roster; drifting from it is the bug worth catching
    import csv
    seeds = {}
    for country, name in ((US, "us-license-plates-imp.csv"), (CANADA, "ca-license-plates-imp.csv"),
                          (MEXICO, "mx-license-plates-imp.csv")):
        with open(os.path.join(ROOT, name), newline="") as fh:
            rows = list(csv.DictReader(fh))
        seeds.update({row["state"]: row for row in rows})
        wanted = {row["state"] for row in rows}
        drawn = {spec["state"] for spec in SPECS if country_of(spec) == country}
        missing = sorted(wanted - drawn)
        extra = sorted(drawn - wanted)
        if missing:
            raise SystemExit(f"no artwork for: {', '.join(missing)}")
        if extra:
            raise SystemExit(f"artwork not in {name}: {', '.join(extra)}")

    # the rest of each US stack: specialty plates and the other US issuers
    import specialty_plates
    with open(os.path.join(ROOT, "us-specialty-plates-imp.csv"), newline="") as fh:
        specialty_rows = list(csv.DictReader(fh))
    with open(os.path.join(ROOT, "us-other-issuers-imp.csv"), newline="") as fh:
        issuer_rows = list(csv.DictReader(fh))
    unknown = sorted({row["state"] for row in specialty_rows} - {s["state"] for s in SPECS if country_of(s) == US})
    if unknown:
        raise SystemExit(f"specialty plates for a state with no standard plate: {', '.join(unknown)}")
    extra_dir = os.path.join(SVG_DIR, "specialty")
    os.makedirs(extra_dir, exist_ok=True)
    for stale in os.listdir(extra_dir):
        os.remove(os.path.join(extra_dir, stale))
    extra_specs = specialty_plates.specs(specialty_rows, issuer_rows)
    slugs = [spec["slug"] for spec in extra_specs] + [spec["slug"] for spec in SPECS]
    dupes = sorted({x for x in slugs if slugs.count(x) > 1})
    if dupes:
        raise SystemExit(f"two plates share a slug (their SVG ids would collide): {', '.join(dupes)}")
    built_extra = []
    for spec in extra_specs:
        svg = build(spec)
        built_extra.append((spec, svg))
        with open(os.path.join(extra_dir, f"{spec['slug']}.svg"), "w") as fh:
            fh.write(svg + "\n")
    extra_rows = specialty_rows + [dict(row, stack_order=1, popularity_rank="") for row in issuer_rows]

    write_sql(built, seeds)
    write_insert_sql(built, seeds, CANADA, CA_SQL_PATH, CA_SQL_HEADER, CA_SQL_FOOTER)
    write_insert_sql(built, seeds, MEXICO, MX_SQL_PATH, MX_SQL_HEADER, MX_SQL_FOOTER)
    write_stack_sql(built_extra, extra_rows)
    write_preview(built, built_extra)
    sizes = sorted(len(svg) for _, svg in built + built_extra)
    print(f"{len(built)} standard plates + {len(built_extra)} specialty and other-issuer plates -> {SVG_DIR}")
    print(f"  svg bytes: min {sizes[0]}, median {sizes[len(sizes) // 2]}, max {sizes[-1]}, "
          f"total {sum(sizes) / 1024:.1f} KiB")
    print(f"  sql: {', '.join(os.path.relpath(x, ROOT) for x in (SQL_PATH, CA_SQL_PATH, MX_SQL_PATH, STACK_SQL_PATH))}")
    print(f"  preview: {os.path.relpath(os.path.join(SVG_DIR, 'preview.html'), ROOT)}")


if __name__ == "__main__":
    main()
