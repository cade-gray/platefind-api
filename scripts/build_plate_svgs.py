#!/usr/bin/env python3
"""Draw every US and Canadian plate design as a self-contained SVG.

Source of truth for the `plates.svg_code` column. Run it and commit what it
writes:

    python3 scripts/build_plate_svgs.py

Outputs
  plate-svgs/<slug>.svg          one file per plate, for eyeballing and editing
  migrations/002_plate_svgs.sql  UPDATE statements for the 51 US rows
  migrations/003_canada_plates.sql  INSERTs the 13 provinces/territories
  plate-svgs/preview.html        every plate on one page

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


SPECS = []

SPECS.append(dict(
    slug="alabama", state="Alabama", design="Standard White Plate",
    defs=linear("alabama-face", [("0", "#ffffff", None), ("1", "#c8dcef", None)]),
    face="url(#alabama-face)",
    art='<rect y="117" width="300" height="5" fill="#17427a" opacity=".12"/>',
    name="ALABAMA", name_fill="#17427a", name_size=21, name_ls=3.4,
    serial="1AB2C34", serial_fill="#15305c",
    slogan="Sweet Home Alabama", slogan_fill="#15305c", slogan_size=15,
    slogan_family=SERIF, slogan_style="italic", rim="#17427a",
))

SPECS.append(dict(
    slug="alaska", state="Alaska", design="The Last Frontier",
    face="#e8b53a",
    art=(
        ridge([(0, 150), (0, 110), (40, 70), (68, 92), (110, 54), (150, 96),
               (196, 62), (240, 100), (272, 84), (300, 108), (300, 150)], "#ffffff", ".34")
        + ridge([(0, 150), (0, 126), (56, 100), (104, 120), (150, 104), (200, 124),
                 (252, 106), (300, 126), (300, 150)], "#14356b", ".13")
    ),
    name="ALASKA", name_fill="#14356b", name_size=22, name_ls=4,
    serial="AAA 123", serial_fill="#14356b",
    slogan="The Last Frontier", slogan_fill="#14356b", slogan_size=13, rim="#14356b",
))

SPECS.append(dict(
    slug="arizona", state="Arizona", design="Desert Sunset Plate",
    defs=linear("arizona-sun", [("0", "#f7b93c", None), ("0.55", "#e2603c", None), ("1", "#8e3060", None)]),
    face="#fbfaf6",
    art=(
        '<rect y="92" width="300" height="58" fill="url(#arizona-sun)"/>'
        + ridge([(0, 150), (0, 104), (40, 90), (80, 103), (120, 87), (170, 104),
                 (220, 89), (262, 102), (300, 91), (300, 150)], "#3a1330", ".45")
        + saguaro(12, 70, 0.62, "#2a0f24", ".92")
        + saguaro(248, 76, 0.54, "#2a0f24", ".92")
    ),
    name="ARIZONA", name_fill="#8a2432", name_size=22, name_ls=3, name_y=30,
    serial="ABC1234", serial_fill="#1b3a6b", serial_size=40, serial_y=76,
    slogan="Grand Canyon State", slogan_fill="#ffffff", slogan_size=12, slogan_y=136,
    rim="#8a2432",
))

SPECS.append(dict(
    slug="arkansas", state="Arkansas", design="Diamond State Plate",
    defs=linear("arkansas-face", [("0", "#ffffff", None), ("1", "#edf3e9", None)]),
    face="url(#arkansas-face)",
    art=(
        '<g opacity=".3"><polygon points="150,42 190,74 150,126 110,74" fill="#2f6b3f"/></g>'
        '<g opacity=".45" fill="none" stroke="#ffffff" stroke-width="2.2">'
        '<path d="M110 74 h80"/><path d="M128 58 L136 74 L128 92"/><path d="M172 58 L164 74 L172 92"/>'
        '<path d="M136 74 L150 126 L164 74"/></g>'
    ),
    name="ARKANSAS", name_fill="#2f6b3f", name_size=21, name_ls=3,
    serial="123 ABC", serial_fill="#1f3a2a",
    slogan="The Natural State", slogan_fill="#2f6b3f", slogan_size=13, rim="#2f6b3f",
))

SPECS.append(dict(
    slug="california", state="California", design="White Standard",
    defs=linear("california-face", [("0", "#ffffff", None), ("1", "#eef1f6", None)]),
    face="url(#california-face)",
    name="California", name_fill="#d0342c", name_size=27, name_ls=0, name_y=33,
    name_family=SERIF, name_style="italic",
    serial="7ABC123", serial_fill="#123c8c", serial_size=48, serial_y=106,
    slogan="dmv.ca.gov", slogan_fill="#5c6472", slogan_size=9, slogan_ls=1.8, slogan_y=136,
    rim="#123c8c",
))

SPECS.append(dict(
    slug="colorado", state="Colorado", design="Green Mountains",
    defs=linear("colorado-face", [("0", "#ffffff", None), ("1", "#e6efe3", None)]),
    face="url(#colorado-face)",
    art=(
        ridge([(0, 150), (0, 130), (34, 106), (60, 120), (96, 92), (134, 118), (168, 98),
               (206, 122), (240, 104), (272, 124), (300, 110), (300, 150)], "#2f7a4a", ".22")
        + '<polyline points="0,130 34,106 60,120 96,92 134,118 168,98 206,122 240,104 272,124 300,110" '
          'fill="none" stroke="#2f7a4a" stroke-width="2.4" opacity=".4"/>'
    ),
    name="COLORADO", name_fill="#1e5c34", name_size=22, name_ls=3.4,
    serial="ABC-D12", serial_fill="#1e5c34", rim="#1e5c34",
))

SPECS.append(dict(
    slug="connecticut", state="Connecticut", design="Constitution State",
    defs=linear("connecticut-face", [("0", "#b9d5ee", None), ("0.58", "#ffffff", None), ("1", "#ffffff", None)]),
    face="url(#connecticut-face)",
    name="CONNECTICUT", name_fill="#123a6b", name_size=18, name_ls=2,
    serial="AB 12345", serial_fill="#123a6b", serial_size=44,
    slogan="Constitution State", slogan_fill="#123a6b", slogan_size=12, rim="#123a6b",
))

SPECS.append(dict(
    slug="delaware", state="Delaware", design="Gold Standard",
    face="#0f1c33",
    name="DELAWARE", name_fill="#e8c25a", name_size=17, name_ls=5,
    serial="123456", serial_fill="#f2d477", serial_size=50, serial_ls=5,
    slogan="THE FIRST STATE", slogan_fill="#e8c25a", slogan_size=11, slogan_ls=2.6,
    rim="#e8c25a", rim_opacity=".5",
))

SPECS.append(dict(
    slug="district-of-columbia", state="District of Columbia",
    design="Taxation Without Representation",
    defs=linear("district-of-columbia-face", [("0", "#ffffff", None), ("1", "#eff3f8", None)]),
    face="url(#district-of-columbia-face)",
    art="".join(star(cx, 45, 6.2, "#b3282d") for cx in (130, 150, 170)),
    name="WASHINGTON, D.C.", name_fill="#b3282d", name_size=15, name_ls=1.6, name_y=26,
    serial="AB 1234", serial_fill="#17325e", serial_size=44, serial_y=110,
    slogan="TAXATION WITHOUT REPRESENTATION", slogan_fill="#b3282d",
    slogan_size=9, slogan_ls=0.6, slogan_y=139, rim="#17325e",
))

SPECS.append(dict(
    slug="florida", state="Florida", design="Sunshine State",
    defs=linear("florida-face", [("0", "#ffffff", None), ("1", "#f3f7f1", None)]),
    face="url(#florida-face)",
    art=orange_fruit(150, 88, 15),
    name="FLORIDA", name_fill="#1f6b3a", name_size=22, name_ls=3.4, name_y=30,
    serial=None,
    serial_extra=[
        text(80, 104, "ABC", 40, "#123c6b", family=CONDENSED, ls=2),
        text(222, 104, "D12", 40, "#123c6b", family=CONDENSED, ls=2),
    ],
    slogan="Sunshine State", slogan_fill="#1f6b3a", slogan_size=12, rim="#1f6b3a",
))

SPECS.append(dict(
    slug="georgia", state="Georgia", design="Peach State",
    defs=linear("georgia-face", [("0", "#ffffff", None), ("1", "#f6f0e8", None)]),
    face="url(#georgia-face)",
    art=peach(150, 86, 16),
    name="Georgia", name_fill="#17427a", name_size=22, name_ls=1.4, name_y=30,
    serial=None,
    serial_extra=[
        text(76, 104, "ABC", 37, "#17427a", family=CONDENSED, ls=2),
        text(224, 104, "1234", 37, "#17427a", family=CONDENSED, ls=2),
    ],
    slogan="Peach State", slogan_fill="#17427a", slogan_size=12, rim="#17427a",
))

SPECS.append(dict(
    slug="hawaii", state="Hawaii", design="Rainbow Plate",
    defs=linear("hawaii-face", [("0", "#ffffff", None), ("1", "#edf4fa", None)]),
    face="url(#hawaii-face)",
    art='<g opacity=".55">' + "".join(
        f'<path d="M2 150 A 152 {112 - i * 6} 0 0 1 298 150" fill="none" stroke="{c}" stroke-width="6.4"/>'
        for i, c in enumerate(("#e4443a", "#ef8b2c", "#f2c93f", "#3f9b52", "#2f6fb5", "#6b4a9e"))
    ) + "</g>",
    name="HAWAII", name_fill="#17427a", name_size=22, name_ls=4.4,
    serial="ABC 123", serial_fill="#17427a", serial_size=38, serial_y=115,
    slogan="Aloha State", slogan_fill="#17427a", slogan_size=12, slogan_y=141, rim="#17427a",
))

SPECS.append(dict(
    slug="idaho", state="Idaho", design="Scenic Idaho",
    defs=linear("idaho-sky", [("0", "#b3d8f2", None), ("1", "#e9f4fb", None)]),
    face="url(#idaho-sky)",
    art=(
        ridge([(0, 150), (0, 110), (40, 82), (74, 104), (112, 74), (150, 102), (190, 72),
               (232, 100), (268, 80), (300, 104), (300, 150)], "#8ea8bf", ".8")
        + '<g fill="#ffffff" opacity=".9"><polygon points="112,74 123,84 117,85 112,81 107,85 101,84"/>'
          '<polygon points="190,72 201,82 195,83 190,79 185,83 179,82"/>'
          '<polygon points="40,82 50,92 45,93 40,89 35,93 30,92"/></g>'
        + ridge([(0, 150), (0, 128), (50, 116), (110, 130), (170, 114), (230, 128),
                 (300, 112), (300, 150)], "#3f6f45", ".95")
        + fir(268, 128, 28, 19, "#28502e") + fir(290, 130, 22, 15, "#28502e")
    ),
    name="Idaho", name_fill="#b8352c", name_size=23, name_ls=1.6, name_y=29,
    serial="1A 12345", serial_fill="#14355e", serial_size=42, serial_y=100,
    slogan="Scenic Idaho", slogan_fill="#ffffff", slogan_size=13, slogan_y=140, rim="#14355e",
))

SPECS.append(dict(
    slug="illinois", state="Illinois", design="Land of Lincoln",
    defs=linear("illinois-face", [("0", "#ffffff", None), ("1", "#e4edf7", None)]),
    face="url(#illinois-face)",
    art=lincoln(10, 40, 0.72, "#17427a", ".18") + dome(222, 44, 0.7, "#17427a", ".18"),
    name="Illinois", name_fill="#17427a", name_size=22, name_ls=1.6,
    serial="AB 12345", serial_fill="#17427a", serial_size=44,
    slogan="Land of Lincoln", slogan_fill="#17427a", slogan_size=12, rim="#17427a",
))

SPECS.append(dict(
    slug="indiana", state="Indiana", design="In God We Trust",
    defs=linear("indiana-face", [("0", "#ffffff", None), ("1", "#d9e7f6", None)]),
    face="url(#indiana-face)",
    art=torch(114, 26, 0.74, "#17427a", ".15"),
    name="INDIANA", name_fill="#17427a", name_size=21, name_ls=3.4,
    serial="123ABC", serial_fill="#17427a",
    slogan="In God We Trust", slogan_fill="#17427a", slogan_size=12, rim="#17427a",
))

SPECS.append(dict(
    slug="iowa", state="Iowa", design="Farm Heritage",
    defs=linear("iowa-face", [("0", "#ffffff", None), ("1", "#e8f1fa", None)]),
    face="url(#iowa-face)",
    art=(
        ridge([(0, 150), (0, 120), (60, 110), (130, 122), (200, 108), (260, 118),
               (300, 110), (300, 150)], "#3f6f45", ".9")
        + barn(16, 68, 0.56, "#1e3a1c", ".95")
        + fir(228, 122, 26, 18, "#22421f", ".9") + fir(250, 124, 20, 14, "#22421f", ".9")
        + '<g stroke="#ffffff" stroke-width="1.6" opacity=".28" fill="none">'
          '<path d="M0 132 h300"/><path d="M0 140 h300"/></g>'
    ),
    name="IOWA", name_fill="#17427a", name_size=22, name_ls=4,
    serial="ABC 123", serial_fill="#17427a", serial_size=44, serial_y=96, rim="#17427a",
))

SPECS.append(dict(
    slug="kansas", state="Kansas", design="Ad Astra",
    defs=linear("kansas-face", [("0", "#ffffff", None), ("1", "#f7f2e2", None)]),
    face="url(#kansas-face)",
    art=(wheat(6, 30, 0.66, "#c99a2e", ".45")
         + '<g transform="translate(300,0) scale(-1,1)">'
         + wheat(6, 30, 0.66, "#c99a2e", ".45") + "</g>"),
    name="KANSAS", name_fill="#17427a", name_size=22, name_ls=3.4,
    serial="123 ABC", serial_fill="#17427a",
    slogan="Ad Astra Per Aspera", slogan_fill="#17427a", slogan_size=11, rim="#17427a",
))

SPECS.append(dict(
    slug="kentucky", state="Kentucky", design="Unbridled Spirit",
    defs=linear("kentucky-face", [("0", "#ffffff", None), ("1", "#e5eef8", None)]),
    face="url(#kentucky-face)",
    art=horse(88, 40, 1.16, "#17427a", ".15"),
    name="Kentucky", name_fill="#17427a", name_size=22, name_ls=1.6,
    serial="ABC 123", serial_fill="#17427a",
    slogan="Unbridled Spirit", slogan_fill="#17427a", slogan_size=14,
    slogan_family=SERIF, slogan_style="italic", rim="#17427a",
))

SPECS.append(dict(
    slug="louisiana", state="Louisiana", design="Sportsman's Paradise",
    defs=linear("louisiana-face", [("0", "#ffffff", None), ("1", "#ecf4f0", None)]),
    face="url(#louisiana-face)",
    art=pelican(104, 36, 0.86, "#4a3a24", ".2"),
    name="Louisiana", name_fill="#17427a", name_size=22, name_ls=1.6,
    serial="123 ABC", serial_fill="#17427a",
    slogan="Sportsman's Paradise", slogan_fill="#17427a", slogan_size=12, rim="#17427a",
))

SPECS.append(dict(
    slug="maine", state="Maine", design="Pine Tree Plate",
    defs=linear("maine-face", [("0", "#ffffff", None), ("1", "#eaf2ea", None)]),
    face="url(#maine-face)",
    art=(fir(150, 120, 70, 50, "#2f6b3f", ".2")
         + fir(58, 122, 44, 30, "#2f6b3f", ".16")
         + fir(242, 122, 44, 30, "#2f6b3f", ".16")),
    name="MAINE", name_fill="#17427a", name_size=22, name_ls=4.4,
    serial="1234 AB", serial_fill="#17427a",
    slogan="Vacationland", slogan_fill="#2f6b3f", slogan_size=13, rim="#2f6b3f",
))

SPECS.append(dict(
    slug="maryland", state="Maryland", design="War of 1812",
    face="#ffffff",
    art=md_flag_band(22) + '<rect y="22" width="300" height="2" fill="#17427a" opacity=".3"/>',
    name="Maryland", name_fill="#17427a", name_size=21, name_ls=1.6, name_y=48,
    serial="1AB2345", serial_fill="#17427a", serial_size=44, serial_y=110,
    slogan="War of 1812", slogan_fill="#17427a", slogan_size=12, slogan_y=140, rim="#17427a",
))

SPECS.append(dict(
    slug="massachusetts", state="Massachusetts", design="Spirit of America",
    defs=linear("massachusetts-face", [("0", "#ffffff", None), ("1", "#f0f4fa", None)]),
    face="url(#massachusetts-face)",
    name="Massachusetts", name_fill="#c0272d", name_size=23, name_ls=0, name_y=32,
    name_family=SERIF, name_style="italic",
    serial="1ABC23", serial_fill="#17427a", serial_size=46, serial_y=106,
    slogan="The Spirit of America", slogan_fill="#17427a", slogan_size=12, rim="#c0272d",
))

SPECS.append(dict(
    slug="michigan", state="Michigan", design="Pure Michigan",
    defs=linear("michigan-face", [("0", "#ffffff", None), ("1", "#c9def1", None)]),
    face="url(#michigan-face)",
    art=suspension_bridge(12, 46, "2.7,0.78", "#17427a", ".18"),
    name="Michigan", name_fill="#17427a", name_size=22, name_ls=1.6,
    serial="ABC 1234", serial_fill="#17427a", serial_size=42,
    slogan="Pure Michigan", slogan_fill="#17427a", slogan_size=14,
    slogan_family=SERIF, slogan_style="italic", rim="#17427a",
))

SPECS.append(dict(
    slug="minnesota", state="Minnesota", design="10000 Lakes",
    defs=linear("minnesota-face", [("0", "#ffffff", None), ("1", "#e7f0fa", None)]),
    face="url(#minnesota-face)",
    art=waves(114, "#2f6fb5", ".3", rows=3),
    name="Minnesota", name_fill="#17427a", name_size=22, name_ls=1.6,
    serial="ABC 123", serial_fill="#17427a", serial_size=44, serial_y=96,
    slogan="10,000 Lakes", slogan_fill="#17427a", slogan_size=12, slogan_y=143, rim="#17427a",
))

SPECS.append(dict(
    slug="mississippi", state="Mississippi", design="Guitar Plate",
    defs=linear("mississippi-face", [("0", "#ffffff", None), ("1", "#f3f1eb", None)]),
    face="url(#mississippi-face)",
    art=guitar(106, 32, 0.9, "#17427a", ".15") + lighthouse(12, 40, 0.66, "#17427a", ".2"),
    name="Mississippi", name_fill="#17427a", name_size=20, name_ls=1.4,
    serial="ABC 123", serial_fill="#17427a",
    slogan="Birthplace of America's Music", slogan_fill="#17427a", slogan_size=10, rim="#17427a",
))

SPECS.append(dict(
    slug="missouri", state="Missouri", design="Bluebird Plate",
    defs=linear("missouri-face", [("0", "#ffffff", None), ("1", "#ebf2fa", None)]),
    face="url(#missouri-face)",
    art=bird(96, 32, 0.92, "#2f6fb5", ".22"),
    name="MISSOURI", name_fill="#17427a", name_size=22, name_ls=3.4,
    serial="AB1 C2D", serial_fill="#17427a",
    slogan="Show-Me State", slogan_fill="#17427a", slogan_size=12, rim="#17427a",
))


def liberty(x, y, s, fill, opacity=None):
    spikes = "".join(
        f'<polygon points="50,44 {50 + 13 * math.cos(math.radians(a)):.1f},'
        f'{44 + 13 * math.sin(math.radians(a)):.1f} '
        f'{50 + 5 * math.cos(math.radians(a + 16)):.1f},{44 + 5 * math.sin(math.radians(a + 16)):.1f}"/>'
        for a in range(-160, 1, 20)
    )
    body = (
        '<path d="M38 96 h26 l5 8 h-36 Z"/>'
        '<path d="M42 52 h14 l7 44 h-28 Z"/>'
        '<circle cx="50" cy="44" r="8"/>'
        '<rect x="62" y="22" width="6" height="32" transform="rotate(16 65 38)"/>'
        '<polygon points="72,10 78,24 64,24"/>'
        '<rect x="26" y="58" width="16" height="6" transform="rotate(-20 34 61)"/>'
        + spikes
    )
    return g(x, y, s, fill, body, opacity)


def skyline(x, y, s, fill, opacity=None):
    towers = ((0, 46), (12, 30), (24, 56), (34, 22), (46, 40), (58, 12), (70, 44), (82, 34))
    body = "".join(
        f'<rect x="{bx}" y="{100 - bh}" width="10" height="{bh}"/>' for bx, bh in towers
    ) + '<polygon points="58,12 63,0 68,12"/>'
    return g(x, y, s, fill, body, opacity)


SPECS.append(dict(
    slug="montana", state="Montana", design="Treasure State",
    defs=linear("montana-sky", [("0", "#2b6ba8", None), ("0.46", "#a9cee8", None), ("1", "#f2f8fc", None)]),
    face="url(#montana-sky)",
    art=(
        ridge([(0, 150), (0, 88), (38, 54), (72, 82), (114, 46), (156, 80), (200, 48),
               (244, 80), (276, 58), (300, 84), (300, 150)], "#2f5568", ".7")
        + '<g fill="#ffffff" opacity=".8"><polygon points="114,46 127,58 120,60 114,55 108,60 101,58"/>'
          '<polygon points="200,48 213,60 206,62 200,57 194,62 187,60"/></g>'
        + ridge([(0, 150), (0, 116), (70, 104), (150, 118), (230, 102), (300, 114), (300, 150)],
                "#3f6f45", ".85")
    ),
    name="MONTANA", name_fill="#ffffff", name_size=22, name_ls=3.4,
    serial="4-12345", serial_fill="#14355e", serial_size=42, serial_y=100,
    slogan="Treasure State", slogan_fill="#ffffff", slogan_size=13, slogan_y=140, rim="#14355e",
))

SPECS.append(dict(
    slug="nebraska", state="Nebraska", design="Scenic Heritage",
    defs=linear("nebraska-face", [("0", "#eaf3fb", None), ("1", "#ffffff", None)]),
    face="url(#nebraska-face)",
    art=(
        chimney_rock(104, 26, 0.96, "#9a7a52", ".3")
        + ridge([(0, 150), (0, 116), (80, 110), (170, 118), (250, 108), (300, 116), (300, 150)],
                "#8a9a5e", ".3")
    ),
    name="NEBRASKA", name_fill="#17427a", name_size=21, name_ls=3.4,
    serial="1-A2345", serial_fill="#17427a", serial_size=40,
    slogan="Nebraska.gov", slogan_fill="#17427a", slogan_size=11, rim="#17427a",
))

SPECS.append(dict(
    slug="nevada", state="Nevada", design="Silver State",
    defs=linear("nevada-face", [("0", "#b9bec6", None), ("1", "#edeff2", None)]),
    face="url(#nevada-face)",
    art=ridge([(0, 58), (0, 42), (36, 18), (70, 42), (110, 20), (150, 44), (196, 16),
               (240, 44), (276, 24), (300, 42), (300, 58)], "#5f6b78", ".38"),
    name="NEVADA", name_fill="#14355e", name_size=22, name_ls=3.4, name_y=32,
    serial="123 ABC", serial_fill="#14355e",
    slogan="The Silver State", slogan_fill="#14355e", slogan_size=12, rim="#14355e",
))

SPECS.append(dict(
    slug="new-hampshire", state="New Hampshire", design="Live Free or Die",
    defs=linear("new-hampshire-face", [("0", "#ffffff", None), ("1", "#e7efe6", None)]),
    face="url(#new-hampshire-face)",
    art=ridge([(0, 150), (0, 112), (54, 84), (100, 108), (150, 80), (208, 106),
               (256, 86), (300, 110), (300, 150)], "#2f6b3f", ".16"),
    name="NEW HAMPSHIRE", name_fill="#2f6b3f", name_size=17, name_ls=2.4,
    serial="123 4567", serial_fill="#2f6b3f", serial_size=44,
    slogan="Live Free or Die", slogan_fill="#2f6b3f", slogan_size=13, rim="#2f6b3f",
))

SPECS.append(dict(
    slug="new-jersey", state="New Jersey", design="Garden State",
    defs=linear("new-jersey-face", [("0", "#f4e4ac", None), ("1", "#e6d18c", None)]),
    face="url(#new-jersey-face)",
    name="New Jersey", name_fill="#1f2328", name_size=21, name_ls=1.6,
    serial="A12-BCD", serial_fill="#1f2328", serial_size=44,
    slogan="Garden State", slogan_fill="#1f2328", slogan_size=13, rim="#7a6428",
))

SPECS.append(dict(
    slug="new-mexico", state="New Mexico", design="Chile Plate",
    defs=linear("new-mexico-face", [("0", "#3aacb0", None), ("1", "#1d8a92", None)]),
    face="url(#new-mexico-face)",
    art=zia(150, 50, 9, "#f2d477", arm=11),
    name="NEW MEXICO USA", name_fill="#f7e9a8", name_size=15, name_ls=2, name_y=26,
    serial="123-ABC", serial_fill="#fbf3cf", serial_size=42, serial_y=114,
    slogan="Land of Enchantment", slogan_fill="#f7e9a8", slogan_size=11, slogan_y=140,
    rim="#f2d477", rim_opacity=".45",
))

SPECS.append(dict(
    slug="new-york", state="New York", design="Excelsior",
    face="#ffffff",
    art=(
        '<rect width="300" height="32" fill="#17427a"/>'
        '<rect y="110" width="300" height="40" fill="#d7e6f4"/>'
        + liberty(12, 78, 0.42, "#17427a", ".62")
        + skyline(96, 82, 0.4, "#17427a", ".5")
        + waves(126, "#2f6fb5", ".45", rows=2, span=(214, 296), amp=4, step=20)
        + '<rect y="110" width="300" height="2" fill="#c9a227"/>'
    ),
    name="NEW YORK", name_fill="#ffffff", name_size=19, name_ls=3, name_y=23,
    serial="ABC-1234", serial_fill="#17427a", serial_size=42, serial_y=93,
    slogan="EXCELSIOR", slogan_fill="#8a6d1f", slogan_size=11, slogan_ls=2.4, slogan_y=141,
    rim="#17427a",
))

SPECS.append(dict(
    slug="north-carolina", state="North Carolina", design="First in Flight",
    defs=linear("north-carolina-face", [("0", "#ffffff", None), ("1", "#eaf1f9", None)]),
    face="url(#north-carolina-face)",
    art=(biplane(198, -4, 0.92, "#17427a", ".3")
         + '<rect y="120" width="300" height="3" fill="#c8102e" opacity=".65"/>'),
    name="First in Flight", name_fill="#c8102e", name_size=17, name_ls=1.2, name_y=26,
    serial="ABC-1234", serial_fill="#17427a", serial_size=42, serial_y=104,
    slogan="North Carolina", slogan_fill="#17427a", slogan_size=14, slogan_y=140, rim="#17427a",
))

SPECS.append(dict(
    slug="north-dakota", state="North Dakota", design="Legendary",
    defs=linear("north-dakota-sky", [("0", "#2c5f9e", None), ("0.44", "#cfe0ef", None), ("1", "#e8b95a", None)]),
    face="url(#north-dakota-sky)",
    art=(
        butte(4, 74, "1.1,0.72", "#7a5a3c", ".55")
        + butte(196, 76, "1.05,0.68", "#7a5a3c", ".45")
        + ridge([(0, 150), (0, 126), (70, 118), (150, 128), (230, 116), (300, 126), (300, 150)],
                "#6b4a2e", ".55")
    ),
    name="NORTH DAKOTA", name_fill="#ffffff", name_size=18, name_ls=2.6,
    serial="123 ABC", serial_fill="#14355e", serial_size=42, serial_y=100,
    slogan="Legendary", slogan_fill="#ffffff", slogan_size=15, slogan_y=140,
    slogan_family=SERIF, slogan_style="italic", rim="#14355e",
))

SPECS.append(dict(
    slug="ohio", state="Ohio", design="Birthplace of Aviation",
    defs=linear("ohio-face", [("0", "#ffffff", None), ("1", "#f2f5f9", None)]),
    face="url(#ohio-face)",
    art=(
        '<rect x="4" y="4" width="292" height="142" rx="12" fill="none" stroke="#c8102e" stroke-width="7"/>'
        + '<circle cx="58" cy="60" r="19" fill="#f2c33c" opacity=".45"/>'
        + biplane(186, 8, 0.92, "#17427a", ".28")
    ),
    name="Ohio", name_fill="#17427a", name_size=22, name_ls=1.6, name_y=30,
    serial="ABC 1234", serial_fill="#17427a", serial_size=40, serial_y=104,
    slogan="Birthplace of Aviation", slogan_fill="#c8102e", slogan_size=11, slogan_y=136,
    rim="#c8102e", rim_opacity="0",
))

SPECS.append(dict(
    slug="oklahoma", state="Oklahoma", design="Native America",
    defs=linear("oklahoma-face", [("0", "#ffffff", None), ("1", "#f1efe8", None)]),
    face="url(#oklahoma-face)",
    art=bird(94, 22, 0.9, "#8a6a45", ".26", tail="fork"),
    name="Oklahoma", name_fill="#17427a", name_size=22, name_ls=1.6,
    serial="ABC 123", serial_fill="#17427a",
    slogan="Native America", slogan_fill="#17427a", slogan_size=12, rim="#17427a",
))

SPECS.append(dict(
    slug="oregon", state="Oregon", design="Pacific Wonderland",
    defs=linear("oregon-sky", [("0", "#d5e8f4", None), ("1", "#ffffff", None)]),
    face="url(#oregon-sky)",
    art=(
        ridge([(0, 150), (0, 96), (48, 62), (92, 90), (150, 54), (208, 90), (256, 64),
               (300, 94), (300, 150)], "#8fa6b8", ".55")
        + ridge([(0, 150), (0, 120), (70, 112), (150, 122), (230, 110), (300, 120), (300, 150)],
                "#3f6f45", ".55")
        + fir(150, 124, 66, 46, "#2f6b3f", ".7")
        + fir(52, 126, 40, 28, "#2f6b3f", ".55") + fir(250, 126, 40, 28, "#2f6b3f", ".55")
    ),
    name="Oregon", name_fill="#17427a", name_size=22, name_ls=1.6,
    serial="123 ABC", serial_fill="#14355e", serial_size=42, serial_y=100,
    slogan="Pacific Wonderland", slogan_fill="#1e5c34", slogan_size=12, slogan_y=141, rim="#1e5c34",
))

SPECS.append(dict(
    slug="pennsylvania", state="Pennsylvania", design="Keystone State",
    face="#ffffff",
    art=(
        '<rect width="300" height="27" fill="#17427a"/>'
        '<rect y="123" width="300" height="27" fill="#f2c33c"/>'
        '<path d="M126 46 h48 l16 56 h-80 Z" fill="#17427a" opacity=".11"/>'
    ),
    name="Pennsylvania", name_fill="#ffffff", name_size=17, name_ls=1.6, name_y=20,
    serial="ABC-1234", serial_fill="#17427a", serial_size=44, serial_y=100,
    slogan="visitPA.com", slogan_fill="#1f2328", slogan_size=12, slogan_y=142, rim="#17427a",
))

SPECS.append(dict(
    slug="rhode-island", state="Rhode Island", design="Ocean State",
    defs=linear("rhode-island-face", [("0", "#ffffff", None), ("1", "#e7f0f9", None)]),
    face="url(#rhode-island-face)",
    art=waves(112, "#2f6fb5", ".32", rows=3) + anchor(16, 48, 0.46, "#17427a", ".2"),
    name="Rhode Island", name_fill="#17427a", name_size=21, name_ls=1.4,
    serial="AB-123", serial_fill="#17427a", serial_size=44, serial_y=96,
    slogan="Ocean State", slogan_fill="#17427a", slogan_size=12, slogan_y=143, rim="#17427a",
))

SPECS.append(dict(
    slug="south-carolina", state="South Carolina", design="Palmetto State",
    defs=linear("south-carolina-face", [("0", "#ffffff", None), ("1", "#e4ecf7", None)]),
    face="url(#south-carolina-face)",
    art=(palmetto(108, 26, 0.94, "#17427a", ".17")
         + '<path fill-rule="evenodd" fill="#17427a" opacity=".3" '
           'd="M38 49 m-17 0 a17 17 0 1 0 34 0 a17 17 0 1 0-34 0 '
           'M48 49 m-15 0 a15 15 0 1 0 30 0 a15 15 0 1 0-30 0 Z"/>'),
    name="South Carolina", name_fill="#17427a", name_size=20, name_ls=1.4,
    serial="ABC 123", serial_fill="#17427a",
    slogan="Smiling Faces. Beautiful Places.", slogan_fill="#17427a", slogan_size=10, rim="#17427a",
))

SPECS.append(dict(
    slug="south-dakota", state="South Dakota", design="Great Faces Great Places",
    defs=linear("south-dakota-sky", [("0", "#cfe4f4", None), ("1", "#ffffff", None)]),
    face="url(#south-dakota-sky)",
    art=rushmore(84, 32, "1.32,1.1", "#6f6659", ".42"),
    name="South Dakota", name_fill="#17427a", name_size=21, name_ls=1.4,
    serial="1AB 234", serial_fill="#17427a",
    slogan="Great Faces. Great Places.", slogan_fill="#17427a", slogan_size=11, rim="#17427a",
))

SPECS.append(dict(
    slug="tennessee", state="Tennessee", design="Blue Tennessee",
    face="#1d4e8f",
    art=(
        '<circle cx="42" cy="46" r="17" fill="none" stroke="#ffffff" stroke-width="3" opacity=".3"/>'
        + star(42, 38, 7, "#ffffff", opacity=".3")
        + star(34, 52, 7, "#ffffff", opacity=".3")
        + star(50, 52, 7, "#ffffff", opacity=".3")
    ),
    name="Tennessee", name_fill="#ffffff", name_size=22, name_ls=1.6,
    serial="A12-34B", serial_fill="#ffffff", serial_size=46,
    slogan="In God We Trust", slogan_fill="#cfe0f2", slogan_size=12,
    rim="#ffffff", rim_opacity=".45",
))

SPECS.append(dict(
    slug="texas", state="Texas", design="Classic Texas",
    defs=linear("texas-face", [("0", "#ffffff", None), ("1", "#f0f2f5", None)]),
    face="url(#texas-face)",
    art=(
        star(150, 84, 36, "#1f2328", opacity=".08")
        + star(74, 22, 9, "#17427a", opacity=".85")
        + '<rect y="120" width="300" height="3" fill="#c8102e" opacity=".75"/>'
        '<rect y="123" width="300" height="3" fill="#17427a" opacity=".75"/>'
    ),
    name="TEXAS", name_fill="#1f2328", name_size=22, name_ls=4.4,
    serial="ABC-1234", serial_fill="#1f2328", serial_size=42,
    slogan="The Lone Star State", slogan_fill="#1f2328", slogan_size=12, slogan_y=141,
    rim="#1f2328",
))

SPECS.append(dict(
    slug="utah", state="Utah", design="Life Elevated",
    defs=linear("utah-sky", [("0", "#f7e4cb", None), ("1", "#ffffff", None)]),
    face="url(#utah-sky)",
    art=(delicate_arch(16, 30, 0.94, "#b5562c", ".3")
         + '<rect y="118" width="300" height="4" fill="#b5562c" opacity=".22"/>'),
    name="Utah", name_fill="#14355e", name_size=22, name_ls=2,
    serial="A12 3BC", serial_fill="#14355e",
    slogan="Life Elevated", slogan_fill="#b5562c", slogan_size=13, rim="#b5562c",
))

SPECS.append(dict(
    slug="vermont", state="Vermont", design="Green Mountain State",
    defs=linear("vermont-face", [("0", "#ffffff", None), ("1", "#e3ede1", None)]),
    face="url(#vermont-face)",
    art=(ridge([(0, 150), (0, 106), (52, 74), (104, 102), (150, 68), (200, 100),
                (252, 78), (300, 104), (300, 150)], "#2f6b3f", ".18")
         + fir(40, 128, 34, 24, "#2f6b3f", ".28") + fir(262, 128, 34, 24, "#2f6b3f", ".28")),
    name="Vermont", name_fill="#1e5c34", name_size=22, name_ls=1.6,
    serial="ABC 123", serial_fill="#1e5c34",
    slogan="Green Mountain State", slogan_fill="#1e5c34", slogan_size=12, rim="#1e5c34",
))

SPECS.append(dict(
    slug="virginia", state="Virginia", design="Virginia is for Lovers",
    defs=linear("virginia-face", [("0", "#ffffff", None), ("1", "#e8eef8", None)]),
    face="url(#virginia-face)",
    art='<path d="M150 110 C118 84 120 60 137 56 C145 54 150 60 150 65 C150 60 155 54 163 56 '
        'C180 60 182 84 150 110 Z" fill="#c8102e" opacity=".13"/>',
    name="Virginia", name_fill="#17427a", name_size=22, name_ls=1.6,
    serial="ABC-1234", serial_fill="#17427a", serial_size=42,
    slogan="Virginia is for Lovers", slogan_fill="#17427a", slogan_size=12, rim="#17427a",
))

SPECS.append(dict(
    slug="washington", state="Washington", design="Mount Rainier",
    defs=linear("washington-sky", [("0", "#d5e8f4", None), ("1", "#ffffff", None)]),
    face="url(#washington-sky)",
    art=(
        ridge([(0, 150), (0, 104), (56, 80), (104, 96), (150, 42), (200, 94), (250, 78),
               (300, 102), (300, 150)], "#93aec4", ".7")
        + '<polygon points="150,42 172,64 162,66 150,58 138,66 128,64" fill="#ffffff" opacity=".95"/>'
        + ridge([(0, 150), (0, 122), (70, 114), (150, 124), (230, 112), (300, 122), (300, 150)],
                "#2f6b3f", ".5")
        + fir(34, 128, 42, 28, "#28502e", ".8") + fir(264, 128, 42, 28, "#28502e", ".8")
        + fir(60, 130, 30, 20, "#28502e", ".7") + fir(240, 130, 30, 20, "#28502e", ".7")
    ),
    name="Washington", name_fill="#1e5c34", name_size=22, name_ls=1.6,
    serial="ABC1234", serial_fill="#14355e", serial_size=42, serial_y=104, rim="#1e5c34",
))

SPECS.append(dict(
    slug="west-virginia", state="West Virginia", design="Wild and Wonderful",
    defs=linear("west-virginia-face", [("0", "#ffffff", None), ("1", "#e4ecf7", None)]),
    face="url(#west-virginia-face)",
    art=arch_bridge(16, 40, "2.7,1.06", "#17427a", ".22"),
    name="West Virginia", name_fill="#17427a", name_size=20, name_ls=1.4,
    serial="1AB 234", serial_fill="#17427a",
    slogan="Wild, Wonderful", slogan_fill="#17427a", slogan_size=13, rim="#17427a",
))

SPECS.append(dict(
    slug="wisconsin", state="Wisconsin", design="America's Dairyland",
    defs=linear("wisconsin-face", [("0", "#ffffff", None), ("1", "#ecf2f8", None)]),
    face="url(#wisconsin-face)",
    art=(
        ridge([(0, 150), (0, 118), (70, 110), (150, 120), (230, 108), (300, 118), (300, 150)],
              "#3f6f45", ".9")
        + barn(96, 62, 0.62, "#1e3a1c", ".95")
        + '<g stroke="#ffffff" stroke-width="1.6" opacity=".26" fill="none">'
          '<path d="M0 132 h300"/><path d="M0 140 h300"/></g>'
    ),
    name="Wisconsin", name_fill="#17427a", name_size=22, name_ls=1.6,
    serial="ABC-1234", serial_fill="#17427a", serial_size=42, serial_y=96,
    slogan="America's Dairyland", slogan_fill="#ffffff", slogan_size=12, slogan_y=143, rim="#17427a",
))

SPECS.append(dict(
    slug="wyoming", state="Wyoming", design="State Flag Design (2025)",
    defs=linear("wyoming-face", [("0", "#ffffff", None), ("1", "#eef1f6", None)]),
    face="url(#wyoming-face)",
    art=(
        horse(88, 30, 1.14, "#17427a", ".16", rear=True)
        + '<rect y="118" width="300" height="4" fill="#c8102e" opacity=".8"/>'
          '<rect y="122" width="300" height="4" fill="#17427a" opacity=".8"/>'
    ),
    name="WYOMING", name_fill="#17427a", name_size=21, name_ls=3.4,
    serial="22 1234", serial_fill="#17427a",
    slogan="Forever West", slogan_fill="#17427a", slogan_size=13, slogan_y=142, rim="#17427a",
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


# -------------------------------------------------------------------- output

SQL_HEADER = """-- Plate artwork for every US state plus the District of Columbia.
--
-- GENERATED by scripts/build_plate_svgs.py -- edit the generator, not this file.
--
-- Matches on `state`, so it is safe to re-run: every execution overwrites
-- svg_code with the current artwork and touches nothing else.
--
--     psql -d platefind_db -f migrations/002_plate_svgs.sql
--
-- Each SVG is dollar-quoted because the markup contains single quotes.

BEGIN;

WITH designs(state, svg) AS (VALUES
"""

SQL_FOOTER = """)
UPDATE plates AS p
   SET svg_code = d.svg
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


def write_sql(built):
    built = [(spec, svg) for spec, svg in built if country_of(spec) == US]
    rows = []
    for i, (spec, svg) in enumerate(built):
        assert "$svg$" not in svg, f"{spec['slug']}: markup collides with the dollar quote"
        state = spec["state"].replace("'", "''")
        cast = "::text" if i == 0 else ""
        comma = "," if i < len(built) - 1 else ""
        rows.append(f"  ('{state}'{cast}, $svg${svg}$svg${cast}){comma}")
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


def sql_str(value):
    return "'" + str(value).replace("'", "''") + "'"


def write_canada_sql(built, seeds):
    rows = []
    canada = [(spec, svg) for spec, svg in built if country_of(spec) == CANADA]
    for i, (spec, svg) in enumerate(canada):
        assert "$svg$" not in svg, f"{spec['slug']}: markup collides with the dollar quote"
        seed = seeds[spec["state"]]
        assert seed["design_name"] == spec["design"], (
            f"{spec['state']}: CSV calls it {seed['design_name']!r}, artwork says {spec['design']!r}")
        cells = [sql_str(seed[k]) for k in
                 ("state", "country", "design_name", "design_description", "design_reasoning")]
        comma = "," if i < len(canada) - 1 else ""
        rows.append(f"  ({', '.join(cells)},\n   $svg${svg}$svg$){comma}")
    with open(CA_SQL_PATH, "w") as fh:
        fh.write(CA_SQL_HEADER + "\n".join(rows) + CA_SQL_FOOTER)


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


def write_preview(built):
    sections = []
    for country in (US, CANADA):
        cards = "".join(
            f'<figure><div class="p">{svg}</div>'
            f'<figcaption><b>{esc(s["state"])}</b>{esc(s["design"])}</figcaption></figure>'
            for s, svg in built if country_of(s) == country
        )
        sections.append(f'<h2>{esc(country)}</h2><div class="grid">{cards}</div>')
    with open(os.path.join(SVG_DIR, "preview.html"), "w") as fh:
        fh.write(PREVIEW.format(n=len(built), sections="".join(sections)))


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
    for country, name in ((US, "us-license-plates-imp.csv"), (CANADA, "ca-license-plates-imp.csv")):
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

    write_sql(built)
    write_canada_sql(built, seeds)
    write_preview(built)
    sizes = sorted(len(svg) for _, svg in built)
    print(f"{len(built)} plates -> {SVG_DIR}")
    print(f"  svg bytes: min {sizes[0]}, median {sizes[len(sizes) // 2]}, max {sizes[-1]}, "
          f"total {sum(sizes) / 1024:.1f} KiB")
    print(f"  sql: {os.path.relpath(SQL_PATH, ROOT)}, {os.path.relpath(CA_SQL_PATH, ROOT)}")
    print(f"  preview: {os.path.relpath(os.path.join(SVG_DIR, 'preview.html'), ROOT)}")


if __name__ == "__main__":
    main()
