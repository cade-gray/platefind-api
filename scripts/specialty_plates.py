"""Specialty plate artwork: every plate in us-specialty-plates-imp.csv and
us-other-issuers-imp.csv.

These are not drawn one by one against a photo the way the standard plates in
build_plate_svgs.py are. There are over four hundred of them, so each one is
composed from a theme picked by its name (a university, a team, a veteran
branch, an animal, a cause, a place) on one shared specialty layout:

    state name across the top
    a picture on the left        a short serial on the right
    the plate's name along the bottom

That layout matches how most US specialty plates are built, and it gives every
plate in a state's stack a different colour and picture. Team and university
plates use the school or club colours and initials only, never a logo.

To give a plate hand-drawn art, add an entry to OVERRIDES keyed by
(state, design_name): any spec keys there replace the composed ones.

Every spec goes through build_plate_svgs.build(), so these SVGs share the
standard plates' 300x150 frame, rim and id rules. Each slug is the state slug
plus the design slug, so two plates from one state never share an id when a
stack renders them into one document.
"""

import hashlib
import math
import re

W, H = 300, 150
SANS = "'Helvetica Neue',Helvetica,Arial,sans-serif"
CONDENSED = "'Helvetica Neue',Arial,sans-serif"
SERIF = "Georgia,'Times New Roman',serif"


def slugify(value):
    value = value.lower().replace("&", " and ").replace("ʻ", "").replace("ā", "a").replace("–", "-")
    value = re.sub(r"[^a-z0-9]+", "-", value).strip("-")
    return value


# States whose plate names only differ after the usual 36 characters
# ("Distinguished Flying Cross with Valor - Air Force" / "... - Army").
LONG_SLUGS = {"Texas": 80, "Maryland": 90, "Connecticut": 80, "Delaware": 80}


def plate_slug(state, design):
    design_slug = slugify(design)[:LONG_SLUGS.get(state, 36)].strip("-")
    return f"{slugify(state)}-{design_slug}"


def _hash(value):
    return int(hashlib.sha1(value.encode("utf-8")).hexdigest(), 16)


LETTERS = "ABCDEFGHJKLMNPRSTUVWXYZ"


def serial_for(seed, length=6):
    """A plausible short specialty serial, stable per plate."""
    h = _hash(seed)
    letters = "".join(LETTERS[(h >> (i * 5)) % len(LETTERS)] for i in range(2))
    digits = str(h % 9000 + 1000)[: length - 2]
    return f"{letters}{digits}"


def esc(value):
    return (str(value).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
            .replace('"', "&quot;"))


def text(x, y, body, size, fill, weight="700", ls=0, family=SANS, anchor="middle", fit=None, extra=""):
    bits = [f'x="{x}"', f'y="{y}"', f'font-family="{family}"', f'font-size="{size}"',
            f'font-weight="{weight}"', f'fill="{fill}"', f'text-anchor="{anchor}"']
    if ls:
        bits.append(f'letter-spacing="{ls}"')
    if fit:
        bits.append(f'textLength="{fit}" lengthAdjust="spacingAndGlyphs"')
    if extra:
        bits.append(extra)
    return f'<text {" ".join(bits)}>{esc(body)}</text>'


def fitted(x, y, body, size, fill, max_w, weight="700", ls=0.6, family=SANS):
    """Text that squeezes itself into max_w once it would run longer."""
    est = len(body) * size * 0.62 + max(len(body) - 1, 0) * ls
    return text(x, y, body, size, fill, weight=weight, ls=ls, family=family,
                fit=f"{max_w:.0f}" if est > max_w else None)


# ------------------------------------------------------------------ motifs
# Each motif draws in a 64x64 box; place() moves and scales it into the badge.

def place(x, y, s, body):
    return f'<g transform="translate({x} {y}) scale({s})">{body}</g>'


def m_star(c, c2=None):
    pts = []
    for i in range(10):
        ang = math.radians(-90 + i * 36)
        r = 26 if i % 2 == 0 else 11
        pts.append(f"{32 + r * math.cos(ang):.1f},{34 + r * math.sin(ang):.1f}")
    ring = f'<circle cx="32" cy="33" r="30" fill="none" stroke="{c2 or c}" stroke-width="3"/>' if c2 else ""
    return ring + f'<polygon points="{" ".join(pts)}" fill="{c}"/>'


def m_flag(c, c2):
    stripes = "".join(f'<rect x="4" y="{10 + i * 6.6:.1f}" width="56" height="3.3" fill="{c2}"/>' for i in range(7))
    return (f'<rect x="4" y="10" width="56" height="44" fill="#ffffff" stroke="{c}" stroke-width="1.2"/>{stripes}'
            f'<rect x="4" y="10" width="26" height="23" fill="{c}"/>'
            + "".join(f'<circle cx="{8 + (i % 4) * 6}" cy="{15 + (i // 4) * 6}" r="1.2" fill="#ffffff"/>'
                      for i in range(12)))


def m_eagle(c):
    return (f'<path d="M32 22 C24 14 10 12 2 16 C10 18 16 22 20 28 C12 26 6 28 2 32 C12 32 20 34 26 38 '
            f'L24 52 L32 46 L40 52 L38 38 C44 34 52 32 62 32 C58 28 52 26 44 28 C48 22 54 18 62 16 '
            f'C54 12 40 14 32 22 Z" fill="{c}"/><circle cx="32" cy="20" r="5" fill="{c}"/>'
            f'<path d="M35 19 L40 21 L35 22 Z" fill="#e8b23a"/>')


def m_fish(c, c2="#ffffff"):
    return (f'<path d="M6 32 C16 18 38 16 50 30 L62 20 L58 32 L62 44 L50 34 C38 48 16 46 6 32 Z" fill="{c}"/>'
            f'<circle cx="16" cy="29" r="2.4" fill="{c2}"/>'
            f'<path d="M24 26 C30 30 30 36 24 40" fill="none" stroke="{c2}" stroke-width="1.6" opacity=".7"/>')


def m_deer(c):
    return (f'<path d="M16 60 L18 40 C14 36 14 30 18 28 L40 28 C44 26 46 22 46 18 L52 18 C54 22 52 26 50 30 '
            f'L48 40 L50 60 L46 60 L43 42 L24 42 L22 60 Z" fill="{c}"/>'
            f'<path d="M46 18 L42 6 M46 18 L50 4 M44 11 L38 8 M48 10 L54 6 M52 18 L58 10" stroke="{c}" '
            f'stroke-width="2.4" stroke-linecap="round" fill="none"/>')


def m_bear(c):
    return (f'<path d="M4 50 C4 36 14 26 30 26 C38 26 44 22 50 22 C56 22 60 26 60 32 C60 36 56 38 54 40 '
            f'L54 52 L48 52 L46 44 L20 44 L18 52 L12 52 L10 46 C6 50 4 52 4 50 Z" fill="{c}"/>'
            f'<circle cx="50" cy="20" r="3" fill="{c}"/>')


def m_wolf(c):
    return (f'<path d="M14 60 L20 34 L12 22 L14 6 L24 18 L40 18 L50 6 L52 22 L44 34 L50 60 L42 60 '
            f'L38 40 L26 40 L22 60 Z" fill="{c}"/><path d="M26 30 L30 34 L34 34 L38 30" stroke="#ffffff" '
            f'stroke-width="1.6" fill="none" opacity=".6"/>')


def m_bird(c, belly=None):
    belly = belly or c
    return (f'<path d="M8 40 C12 26 24 18 36 20 C40 12 50 12 54 18 L62 20 L54 24 C54 36 44 46 30 46 '
            f'L16 58 L18 46 C12 46 8 44 8 40 Z" fill="{c}"/>'
            f'<path d="M28 44 C40 44 50 36 52 26 C46 36 38 40 26 40 Z" fill="{belly}"/>'
            f'<circle cx="48" cy="19" r="1.8" fill="#ffffff"/>')


def m_duck(c, head="#1f6b3a"):
    return (f'<path d="M6 42 C10 32 22 30 34 34 C38 22 46 18 52 22 C56 24 58 28 56 32 L62 34 L56 36 '
            f'C52 40 46 40 44 38 C50 46 44 54 30 54 C16 54 6 50 6 42 Z" fill="{c}"/>'
            f'<path d="M40 24 C46 18 56 22 56 30 C52 34 44 34 40 30 Z" fill="{head}"/>')


def m_butterfly(c, c2="#1c1c1c"):
    return (f'<path d="M32 30 C24 10 6 8 6 22 C6 32 18 34 30 34 C18 36 10 44 14 52 C18 58 28 50 32 38 '
            f'C36 50 46 58 50 52 C54 44 46 36 34 34 C46 34 58 32 58 22 C58 8 40 10 32 30 Z" fill="{c}" '
            f'stroke="{c2}" stroke-width="2"/><rect x="31" y="20" width="2.4" height="30" rx="1.2" fill="{c2}"/>')


def m_bee(c="#f2c230", c2="#1c1c1c"):
    return (f'<ellipse cx="22" cy="20" rx="12" ry="8" fill="#ffffff" opacity=".85" transform="rotate(-25 22 20)"/>'
            f'<ellipse cx="40" cy="18" rx="12" ry="8" fill="#ffffff" opacity=".85" transform="rotate(25 40 18)"/>'
            f'<ellipse cx="32" cy="36" rx="20" ry="14" fill="{c}"/>'
            + "".join(f'<rect x="{22 + i * 8}" y="22" width="4" height="28" fill="{c2}"/>' for i in range(3))
            + f'<circle cx="52" cy="34" r="5" fill="{c2}"/>')


def m_flower(c, center="#f2c230", leaf="#3d8a45"):
    petals = "".join(
        f'<ellipse cx="32" cy="16" rx="7" ry="13" fill="{c}" transform="rotate({a} 32 30)"/>' for a in range(0, 360, 60))
    return (f'<path d="M32 40 L32 62" stroke="{leaf}" stroke-width="3"/>'
            f'<path d="M32 54 C24 50 18 52 14 58 C22 60 28 58 32 54 Z" fill="{leaf}"/>'
            f'{petals}<circle cx="32" cy="30" r="7" fill="{center}"/>')


def m_whale(c):
    return (f'<path d="M2 36 C6 24 22 20 38 24 C48 26 54 30 56 26 L62 16 L60 30 L64 40 L54 34 '
            f'C48 44 30 48 16 46 C8 44 2 42 2 36 Z" fill="{c}"/><circle cx="12" cy="34" r="1.8" fill="#ffffff"/>'
            f'<path d="M20 8 C20 14 22 18 24 20 M28 8 C28 14 26 18 24 20" stroke="{c}" stroke-width="2" fill="none"/>')


def m_dolphin(c):
    return (f'<path d="M4 44 C10 22 34 12 52 22 L60 18 L56 26 C58 30 56 34 52 34 C44 30 30 30 20 40 '
            f'L28 50 L14 46 C10 48 6 48 4 44 Z" fill="{c}"/><path d="M30 22 L36 12 L40 22 Z" fill="{c}"/>')


def m_turtle(c, shell="#3f7a4a"):
    return (f'<ellipse cx="32" cy="34" rx="20" ry="15" fill="{shell}"/>'
            f'<path d="M22 26 L32 22 L42 26 L42 40 L32 46 L22 40 Z" fill="none" stroke="{c}" stroke-width="1.6"/>'
            f'<ellipse cx="56" cy="32" rx="7" ry="5" fill="{c}"/>'
            f'<path d="M16 22 L6 12 L18 18 Z M16 46 L6 56 L18 50 Z M44 22 L50 12 L48 22 Z M44 46 L50 56 L48 46 Z" fill="{c}"/>')


def m_manatee(c):
    return (f'<path d="M4 34 C8 24 22 20 36 22 C48 24 56 28 58 34 C56 40 46 44 34 44 C26 44 20 42 14 40 '
            f'L4 48 L6 36 Z" fill="{c}"/><circle cx="52" cy="31" r="1.6" fill="#ffffff"/>')


def m_shark(c):
    return (f'<path d="M2 36 C14 28 34 24 50 30 L62 20 L58 34 L62 46 L50 38 C38 44 18 44 2 36 Z" fill="{c}"/>'
            f'<path d="M28 27 L36 10 L40 28 Z" fill="{c}"/><circle cx="12" cy="34" r="1.6" fill="#ffffff"/>')


def m_lobster(c="#c8322a"):
    return (f'<ellipse cx="32" cy="38" rx="8" ry="16" fill="{c}"/>'
            f'<path d="M28 22 C20 18 14 10 16 4 C22 8 24 14 30 20 Z M36 22 C44 18 50 10 48 4 C42 8 40 14 34 20 Z" fill="{c}"/>'
            f'<path d="M24 54 L32 60 L40 54 Z" fill="{c}"/>'
            + "".join(f'<path d="M24 {32 + i * 5} L14 {30 + i * 6} M40 {32 + i * 5} L50 {30 + i * 6}" stroke="{c}" stroke-width="1.8"/>' for i in range(3)))


def m_horse(c):
    return (f'<path d="M12 60 L14 36 C10 32 10 24 16 22 L36 22 C40 14 46 8 52 10 L60 18 L56 22 L50 20 '
            f'L48 34 L50 60 L45 60 L42 40 L22 40 L18 60 Z" fill="{c}"/>'
            f'<path d="M36 22 C40 18 44 12 50 10" stroke="{c}" stroke-width="5" fill="none"/>')


def m_bison(c):
    return (f'<path d="M6 56 L8 38 C4 30 10 18 24 16 C34 12 44 14 50 22 C58 24 62 32 58 40 L56 56 L51 56 '
            f'L50 44 L22 44 L20 56 L15 56 L14 46 L11 56 Z" fill="{c}"/>'
            f'<path d="M50 22 L56 14 M44 18 L46 10" stroke="{c}" stroke-width="2.4" stroke-linecap="round"/>')


def m_cat(c):
    return (f'<path d="M4 54 L14 36 C20 28 30 28 38 30 L48 24 L50 16 L56 24 L60 30 L54 34 L54 54 L48 54 '
            f'L46 42 L22 44 L18 54 Z" fill="{c}"/><path d="M4 54 C0 44 4 36 12 34" stroke="{c}" stroke-width="4" fill="none"/>')


def m_sheep(c):
    return (f'<path d="M10 56 L12 38 C8 30 14 22 26 22 L40 22 C46 16 56 16 58 24 C60 30 56 34 52 34 '
            f'L50 56 L45 56 L44 42 L22 42 L20 56 L15 56 Z" fill="{c}"/>'
            f'<path d="M50 22 C42 14 36 22 42 28 C46 30 50 28 48 24" stroke="{c}" stroke-width="3" fill="none"/>')


def m_lizard(c):
    return (f'<path d="M8 40 C16 30 28 30 36 32 C44 30 52 32 58 36 C52 40 44 40 36 40 C28 42 16 44 8 40 Z" fill="{c}"/>'
            f'<path d="M18 36 L12 26 M18 38 L12 48 M42 34 L48 24 M42 38 L48 48" stroke="{c}" stroke-width="3"/>'
            + "".join(f'<path d="M{24 + i * 6} 31 L{26 + i * 6} 26 L{28 + i * 6} 31 Z" fill="{c}"/>' for i in range(4)))


def m_dino(c):
    return (f'<path d="M2 40 C10 34 18 30 26 28 L34 14 C38 8 46 8 50 12 L60 14 L54 20 L46 20 L42 30 '
            f'L44 44 L40 58 L35 58 L36 44 L28 44 L26 58 L21 58 L22 42 C14 42 8 42 2 40 Z" fill="{c}"/>'
            + "".join(f'<path d="M{18 + i * 5} 30 L{21 + i * 5} 22 L{24 + i * 5} 30 Z" fill="{c}"/>' for i in range(4)))


def m_paw(c):
    return (f'<ellipse cx="32" cy="42" rx="13" ry="11" fill="{c}"/>'
            f'<ellipse cx="16" cy="28" rx="5" ry="7" fill="{c}"/><ellipse cx="26" cy="18" rx="5" ry="7" fill="{c}"/>'
            f'<ellipse cx="38" cy="18" rx="5" ry="7" fill="{c}"/><ellipse cx="48" cy="28" rx="5" ry="7" fill="{c}"/>')


def m_ribbon(c="#e56b9b"):
    return (f'<path d="M32 4 C22 4 18 14 22 24 L8 58 L18 58 L28 34 L38 58 L48 58 L34 26 C40 18 42 4 32 4 Z '
            f'M32 10 C36 12 36 18 32 24 C28 18 28 12 32 10 Z" fill="{c}" fill-rule="evenodd"/>')


def m_heart(c):
    return f'<path d="M32 56 C10 40 4 30 4 20 C4 10 12 4 20 4 C26 4 30 8 32 12 C34 8 38 4 44 4 C52 4 60 10 60 20 C60 30 54 40 32 56 Z" fill="{c}"/>'


def m_puzzle(c):
    return (f'<path d="M10 10 L26 10 C24 4 40 4 38 10 L54 10 L54 26 C60 24 60 40 54 38 L54 54 L38 54 '
            f'C40 60 24 60 26 54 L10 54 L10 38 C4 40 4 24 10 26 Z" fill="{c}"/>')


def m_badge(c, c2="#1f4fa3"):
    return (f'<path d="M32 4 L54 12 L52 36 C50 48 42 56 32 60 C22 56 14 48 12 36 L10 12 Z" fill="{c}"/>'
            f'<rect x="12" y="29" width="40" height="6" fill="{c2}"/>')


def m_cross(c, c2="#ffffff"):
    return (f'<path d="M24 4 L40 4 L36 24 L56 20 L56 40 L36 36 L40 60 L24 60 L28 36 L8 40 L8 20 L28 24 Z" fill="{c}"/>'
            f'<circle cx="32" cy="30" r="8" fill="{c2}"/>')


def m_star_of_life(c):
    arm = f'<rect x="27" y="4" width="10" height="56" rx="1" fill="{c}"/>'
    return "".join(f'<g transform="rotate({a} 32 32)">{arm}</g>' for a in (0, 60, 120)) + \
        '<path d="M32 14 L32 50 M28 20 C36 22 36 26 28 28 C36 30 36 34 28 36" stroke="#ffffff" stroke-width="2" fill="none"/>'


def m_medical(c):
    return f'<rect x="24" y="6" width="16" height="52" rx="2" fill="{c}"/><rect x="6" y="24" width="52" height="16" rx="2" fill="{c}"/>'


def m_pennant(c, c2, label):
    size = 20 if len(label) <= 2 else 15 if len(label) <= 3 else 11
    return (f'<path d="M4 8 L60 32 L4 56 Z" fill="{c}" stroke="{c2}" stroke-width="2"/>'
            f'<text x="22" y="{36 + size * 0.1:.0f}" font-family="{SANS}" font-size="{size}" font-weight="800" '
            f'fill="{c2}" text-anchor="middle">{esc(label)}</text>')


def m_shield(c, c2, label):
    size = 24 if len(label) <= 2 else 17 if len(label) <= 3 else 12
    return (f'<path d="M32 3 L58 10 L56 34 C54 48 44 56 32 61 C20 56 10 48 8 34 L6 10 Z" fill="{c}" '
            f'stroke="{c2}" stroke-width="3"/>'
            f'<text x="32" y="{38 + size * 0.05:.0f}" font-family="{SANS}" font-size="{size}" font-weight="800" '
            f'fill="{c2}" text-anchor="middle">{esc(label)}</text>')


def m_mountains(c, c2="#ffffff"):
    return (f'<path d="M0 58 L20 22 L30 36 L42 14 L64 58 Z" fill="{c}"/>'
            f'<path d="M42 14 L49 27 L45 25 L42 30 L38 25 L35 27 Z M20 22 L25 31 L20 29 L16 31 Z" fill="{c2}"/>')


def m_tree(c):
    return (f'<path d="M32 2 L46 22 L40 22 L52 38 L44 38 L58 56 L6 56 L20 38 L12 38 L24 22 L18 22 Z" fill="{c}"/>'
            f'<rect x="28" y="56" width="8" height="6" fill="{c}"/>')


def m_sun_water(c, c2):
    return (f'<circle cx="32" cy="30" r="16" fill="{c}"/>'
            + "".join(f'<path d="M4 {42 + i * 7} Q18 {38 + i * 7} 32 {42 + i * 7} T60 {42 + i * 7}" '
                      f'stroke="{c2}" stroke-width="3" fill="none"/>' for i in range(3)))


def m_lighthouse(c, c2="#c8322a"):
    return (f'<path d="M24 58 L28 16 L36 16 L40 58 Z" fill="{c}"/>'
            f'<path d="M25.5 40 L38.5 40 L39.2 48 L24.8 48 Z M27 24 L37 24 L37.6 32 L26.4 32 Z" fill="{c2}"/>'
            f'<rect x="26" y="8" width="12" height="8" fill="{c2}"/><path d="M24 8 L32 2 L40 8 Z" fill="{c}"/>'
            f'<path d="M38 11 L62 4 L62 18 Z" fill="#f2c230" opacity=".7"/>')


def m_bridge(c):
    return (f'<rect x="0" y="44" width="64" height="4" fill="{c}"/>'
            f'<rect x="14" y="10" width="5" height="46" fill="{c}"/><rect x="45" y="10" width="5" height="46" fill="{c}"/>'
            f'<path d="M0 30 Q16 44 16.5 12 Q32 44 47.5 12 Q48 44 64 30" stroke="{c}" stroke-width="2" fill="none"/>')


def m_skyline(c):
    return (f'<path d="M2 58 L2 40 L10 40 L10 30 L16 30 L16 20 L22 20 L22 34 L28 34 L28 10 L34 4 L40 10 '
            f'L40 30 L46 30 L46 24 L54 24 L54 38 L62 38 L62 58 Z" fill="{c}"/>')


def m_car(c, c2="#1c1c1c"):
    return (f'<path d="M4 44 L6 34 L18 32 L26 22 L44 22 L52 32 L60 34 L60 44 Z" fill="{c}"/>'
            f'<path d="M28 25 L42 25 L48 32 L22 32 Z" fill="#ffffff" opacity=".7"/>'
            f'<circle cx="17" cy="45" r="7" fill="{c2}"/><circle cx="47" cy="45" r="7" fill="{c2}"/>'
            f'<circle cx="17" cy="45" r="3" fill="#cfcfcf"/><circle cx="47" cy="45" r="3" fill="#cfcfcf"/>')


def m_shield66(c, c2="#ffffff"):
    return (f'<path d="M10 6 L54 6 C56 14 60 16 60 24 C60 42 46 50 32 60 C18 50 4 42 4 24 C4 16 8 14 10 6 Z" '
            f'fill="{c2}" stroke="{c}" stroke-width="3"/>'
            f'<text x="32" y="22" font-family="{SANS}" font-size="9" font-weight="800" fill="{c}" text-anchor="middle">US</text>'
            f'<text x="32" y="46" font-family="{SANS}" font-size="22" font-weight="800" fill="{c}" text-anchor="middle">66</text>')


def m_snake(c="#1c1c1c"):
    return (f'<path d="M14 50 C4 46 6 36 18 36 C34 36 48 38 48 28 C48 20 36 18 30 22 C26 26 30 30 34 28" '
            f'stroke="{c}" stroke-width="7" fill="none" stroke-linecap="round"/>'
            f'<path d="M14 50 C26 54 44 54 56 48" stroke="{c}" stroke-width="7" fill="none" stroke-linecap="round"/>'
            f'<path d="M34 28 L42 24 L40 32 Z" fill="{c}"/>')


def m_wheat(c):
    grains = "".join(
        f'<ellipse cx="{32 + side * 6}" cy="{12 + i * 8}" rx="3" ry="6" fill="{c}" '
        f'transform="rotate({side * 30} {32 + side * 6} {12 + i * 8})"/>'
        for i in range(4) for side in (-1, 1))
    return f'<path d="M32 8 L32 62" stroke="{c}" stroke-width="2.4"/>{grains}'


def m_barn(c, c2="#ffffff"):
    return (f'<path d="M6 60 L6 28 L18 12 L46 12 L58 28 L58 60 Z" fill="{c}"/>'
            f'<rect x="22" y="36" width="20" height="24" fill="{c2}"/>'
            f'<path d="M22 36 L42 60 M42 36 L22 60" stroke="{c}" stroke-width="2"/>'
            f'<rect x="27" y="20" width="10" height="9" fill="{c2}"/>')


def m_palette(c):
    return (f'<path d="M32 4 C14 4 4 18 4 32 C4 48 16 60 30 60 C36 60 36 52 32 48 C28 44 32 38 38 40 '
            f'C48 42 60 40 60 28 C60 14 48 4 32 4 Z" fill="{c}"/>'
            f'<circle cx="18" cy="24" r="4" fill="#d83a3a"/><circle cx="30" cy="16" r="4" fill="#f2c230"/>'
            f'<circle cx="44" cy="18" r="4" fill="#2b7bd6"/><circle cx="16" cy="40" r="4" fill="#3d9a55"/>')


def m_apple(c="#c8322a"):
    return (f'<path d="M32 18 C24 10 8 14 8 32 C8 48 20 60 32 56 C44 60 56 48 56 32 C56 14 40 10 32 18 Z" fill="{c}"/>'
            f'<path d="M32 18 L34 6" stroke="#5b3a22" stroke-width="3"/><path d="M34 12 C40 4 48 6 50 8 C44 12 38 14 34 12 Z" fill="#3d8a45"/>')


def m_coal(c="#1c1c1c"):
    return (f'<path d="M8 50 L18 30 L34 26 L50 32 L58 50 L40 58 L20 58 Z" fill="{c}"/>'
            f'<path d="M18 30 L28 44 L34 26 M28 44 L50 32 M28 44 L20 58 M28 44 L40 58" stroke="#5a5a5a" stroke-width="1.4" fill="none"/>')


def m_ship(c):
    return (f'<path d="M2 44 L62 44 L54 56 L8 56 Z" fill="{c}"/><rect x="16" y="34" width="30" height="10" fill="{c}"/>'
            f'<rect x="24" y="24" width="14" height="10" fill="{c}"/><rect x="30" y="12" width="2.4" height="12" fill="{c}"/>'
            f'<path d="M46 38 L60 32" stroke="{c}" stroke-width="2.4"/>')


def m_skier(c):
    return (f'<circle cx="38" cy="10" r="5" fill="{c}"/><path d="M36 16 L26 30 L34 36 L28 50 M30 22 L44 26 '
            f'M26 30 L16 32" stroke="{c}" stroke-width="5" stroke-linecap="round" fill="none"/>'
            f'<path d="M6 52 L58 40" stroke="{c}" stroke-width="3" stroke-linecap="round"/>')


def m_canoe(c):
    return (f'<path d="M2 40 C14 52 50 52 62 40 L56 46 C44 54 20 54 8 46 Z" fill="{c}"/>'
            f'<path d="M20 40 L30 10 L30 40 Z M34 40 L44 14 L44 40 Z" fill="{c}" opacity=".85"/>'
            f'<path d="M6 54 Q20 50 32 54 T58 54" stroke="{c}" stroke-width="2" fill="none"/>')


def m_trident(c):
    return (f'<path d="M30 20 L34 20 L34 60 L30 60 Z" fill="{c}"/>'
            f'<path d="M18 4 L18 22 C18 28 46 28 46 22 L46 4 L42 4 L42 20 L22 20 L22 4 Z M30 4 L34 4 L34 22 L30 22 Z" fill="{c}"/>')


def m_cap(c, c2="#f2c230"):
    return (f'<path d="M2 24 L32 12 L62 24 L32 36 Z" fill="{c}"/><path d="M14 30 L14 44 C22 52 42 52 50 44 L50 30 L32 37 Z" fill="{c}"/>'
            f'<path d="M58 26 L58 44" stroke="{c2}" stroke-width="2"/><circle cx="58" cy="46" r="3" fill="{c2}"/>')


def m_rodeo(c):
    return (f'<path d="M8 60 L14 38 C8 34 6 26 14 22 C22 18 28 26 34 24 L44 14 L52 18 L48 28 L52 40 L56 60 '
            f'L50 60 L44 44 L26 46 L16 60 Z" fill="{c}"/><path d="M34 24 L36 10 L42 8 L40 16" stroke="{c}" stroke-width="3" fill="none"/>')


def m_hand(c):
    return (f'<path d="M20 60 L16 34 C14 28 20 26 22 32 L24 38 L24 10 C24 6 30 6 30 10 L30 30 L30 6 C30 2 36 2 36 6 '
            f'L36 30 L36 10 C36 6 42 6 42 10 L42 32 L42 18 C42 14 48 14 48 18 L48 42 C48 52 44 60 38 60 Z" fill="{c}"/>')


def m_sculpture(c):
    return (f'<path d="M30 4 C34 4 36 8 34 12 L40 26 C48 20 58 22 62 28 C52 30 46 34 42 40 L40 60 L24 60 '
            f'L22 40 C18 34 12 30 2 28 C6 22 16 20 24 26 L30 12 C28 8 28 4 30 4 Z" fill="{c}"/>')


def m_potato(c="#a77a4a"):
    return (f'<path d="M10 34 C8 20 24 12 38 14 C54 16 60 28 54 40 C48 52 26 54 16 48 C12 44 10 40 10 34 Z" fill="{c}"/>'
            + "".join(f'<circle cx="{x}" cy="{y}" r="1.6" fill="#6b4a2a"/>' for x, y in ((22, 26), (36, 22), (44, 36), (28, 42))))


def m_salmon(c="#d9644a"):
    return m_fish(c)


def m_fire(c="#e2582a", c2="#f2c230"):
    return (f'<path d="M32 60 C16 60 8 50 8 38 C8 26 18 20 20 6 C28 14 30 22 30 28 C34 22 38 18 38 10 '
            f'C50 20 56 30 56 40 C56 52 46 60 32 60 Z" fill="{c}"/>'
            f'<path d="M32 60 C24 60 20 54 20 48 C20 40 28 38 30 30 C36 38 44 42 44 50 C44 56 38 60 32 60 Z" fill="{c2}"/>')


def m_thunder(c):
    return f'<path d="M36 2 L12 36 L28 36 L22 62 L52 22 L34 22 L42 2 Z" fill="{c}"/>'


def m_ball(c, seam="#ffffff"):
    return (f'<circle cx="32" cy="32" r="26" fill="{c}"/>'
            f'<path d="M14 14 C26 24 26 40 14 50 M50 14 C38 24 38 40 50 50" stroke="{seam}" stroke-width="2.4" fill="none"/>')


def m_puck(c):
    return (f'<path d="M8 40 L8 50 C8 56 56 56 56 50 L56 40" fill="{c}"/><ellipse cx="32" cy="40" rx="24" ry="8" fill="{c}" '
            f'stroke="#ffffff" stroke-width="1.4"/><path d="M14 8 L36 34" stroke="{c}" stroke-width="5" stroke-linecap="round"/>')


def m_football(c, lace="#ffffff"):
    return (f'<ellipse cx="32" cy="32" rx="28" ry="17" fill="{c}" transform="rotate(-30 32 32)"/>'
            f'<path d="M22 40 L42 24" stroke="{lace}" stroke-width="2.4"/>'
            + "".join(f'<path d="M{25 + i * 4} {34 - i * 3.2} l3 3" stroke="{lace}" stroke-width="2"/>' for i in range(4)))


def m_wave(c, c2):
    return (f'<path d="M2 50 C10 20 40 10 56 24 C44 20 34 28 40 38 C46 46 58 42 62 36 C60 52 46 60 30 60 '
            f'C18 60 6 58 2 50 Z" fill="{c}"/><path d="M2 58 L62 58" stroke="{c2}" stroke-width="3"/>')


def m_globe(c):
    return (f'<circle cx="32" cy="32" r="26" fill="none" stroke="{c}" stroke-width="3"/>'
            f'<ellipse cx="32" cy="32" rx="12" ry="26" fill="none" stroke="{c}" stroke-width="2"/>'
            f'<path d="M6 32 L58 32 M10 18 L54 18 M10 46 L54 46" stroke="{c}" stroke-width="2"/>')


def m_latte(c, flower="#c8322a"):
    return (f'<path d="M24 60 L26 30 L38 30 L40 60 Z" fill="{c}"/><path d="M14 30 C14 20 50 20 50 30 Z" fill="{c}"/>'
            + "".join(f'<circle cx="{x}" cy="{y}" r="4" fill="{flower}"/>' for x, y in ((48, 44), (54, 50), (46, 54))))


def m_rock(c):
    return (f'<path d="M14 58 L18 30 C20 20 26 14 32 14 C38 14 42 22 44 30 L48 58 Z" fill="{c}"/>'
            f'<path d="M0 58 Q16 52 32 58 T64 58 L64 64 L0 64 Z" fill="#2b7bd6"/>'
            f'<circle cx="50" cy="16" r="6" fill="#f2c230"/>')


def m_seal(c):
    inner = "".join(
        f"{32 + (11 if i % 2 == 0 else 4.6) * math.cos(math.radians(-90 + i * 36)):.1f},"
        f"{32 + (11 if i % 2 == 0 else 4.6) * math.sin(math.radians(-90 + i * 36)):.1f} "
        for i in range(10))
    return (f'<circle cx="32" cy="32" r="28" fill="none" stroke="{c}" stroke-width="3"/>'
            f'<circle cx="32" cy="32" r="21" fill="none" stroke="{c}" stroke-width="1.4"/>'
            f'<polygon points="{inner.strip()}" fill="{c}"/>')


def m_book(c):
    return (f'<path d="M4 14 C14 10 24 12 32 18 C40 12 50 10 60 14 L60 54 C50 50 40 52 32 58 C24 52 14 50 4 54 Z" fill="{c}"/>'
            f'<path d="M32 18 L32 58" stroke="#ffffff" stroke-width="2"/>')


def m_arch(c):
    return (f'<path d="M6 60 L10 32 C12 14 22 8 32 8 C44 8 52 16 54 32 L58 60 L48 60 L46 34 C44 24 40 20 32 20 '
            f'C24 20 20 26 18 36 L16 60 Z" fill="{c}"/>')


def m_sunrise(c, c2):
    rays = "".join(
        f'<path d="M32 46 L{32 + 30 * math.cos(math.radians(a)):.1f} {46 - 30 * math.sin(math.radians(a)):.1f}" '
        f'stroke="{c}" stroke-width="2.4"/>'
        for a in range(15, 180, 30))
    return f'{rays}<path d="M10 46 A22 22 0 0 1 54 46 Z" fill="{c}"/><rect x="0" y="48" width="64" height="4" fill="{c2}"/>'


def m_cardinal():
    return m_bird("#c8202e", "#c8202e") + '<path d="M44 20 L50 24 L44 26 Z" fill="#1c1c1c"/>'


# ----------------------------------------------------------------- palettes

TEAM = {
    # school or club: (primary, secondary, initials)
    "University of Alabama": ("#9e1b32", "#ffffff", "UA"),
    "Auburn University": ("#0c2340", "#e87722", "AU"),
    "Arizona State University": ("#8c1d40", "#ffc627", "ASU"),
    "Arizona Cardinals": ("#97233f", "#ffffff", "AZ"),
    "University of Arkansas Razorbacks": ("#9d2235", "#ffffff", "UA"),
    "Arkansas State University": ("#cc092f", "#000000", "AS"),
    "UA Pine Bluff": ("#000000", "#ffb300", "UAPB"),
    "University of Connecticut": ("#000e2f", "#ffffff", "UC"),
    "University of Florida": ("#0021a5", "#fa4616", "UF"),
    "Florida State University": ("#782f40", "#ceb888", "FSU"),
    "Miami Heat": ("#98002e", "#000000", "MH"),
    "Tampa Bay Buccaneers": ("#d50a0a", "#34302b", "TB"),
    "University of Georgia": ("#ba0c2f", "#000000", "UGA"),
    "Atlanta Falcons": ("#a71930", "#000000", "ATL"),
    "Atlanta Braves": ("#13274f", "#ce1141", "ATL"),
    "Atlanta United": ("#80000a", "#000000", "ATL"),
    "Alpha Kappa Alpha": ("#ff8fb1", "#2e8b57", "AKA"),
    "Chicago White Sox": ("#27251f", "#c4ced4", "CWS"),
    "Chicago Blackhawks": ("#cf0a2c", "#000000", "CHI"),
    "Chicago Cubs": ("#0e3386", "#cc3433", "CUB"),
    "University of Illinois": ("#13294b", "#e84a27", "UI"),
    "Indianapolis Colts": ("#002c5f", "#ffffff", "IND"),
    "University of Iowa": ("#000000", "#ffcd00", "UI"),
    "Iowa State University": ("#c8102e", "#f1be48", "ISU"),
    "University of Kentucky": ("#0033a0", "#ffffff", "UK"),
    "University of Louisville": ("#ad0000", "#000000", "UL"),
    "LSU": ("#461d7c", "#fdd023", "LSU"),
    "2019 LSU National Champions": ("#461d7c", "#fdd023", "LSU"),
    "2009 World Champions New Orleans Saints": ("#101820", "#d3bc8d", "NO"),
    "New Orleans Saints": ("#101820", "#d3bc8d", "NO"),
    "University of Maine System": ("#003263", "#b0d7ff", "UM"),
    "Red Sox": ("#bd3039", "#0c2340", "BOS"),
    "New England Patriots": ("#002244", "#c60c30", "NE"),
    "Michigan State University": ("#18453b", "#ffffff", "MSU"),
    "University of Michigan": ("#00274c", "#ffcb05", "UM"),
    "Detroit Lions": ("#0076b6", "#b0b7bc", "DET"),
    "Detroit Tigers": ("#0c2340", "#fa4616", "DET"),
    "Minnesota Vikings": ("#4f2683", "#ffc62f", "MIN"),
    "Minnesota Wild": ("#154734", "#a6192e", "MIN"),
    "Twins": ("#002b5c", "#d31145", "MN"),
    "Timberwolves": ("#0c2340", "#78be20", "MIN"),
    "Lynx": ("#0c2340", "#78be20", "MIN"),
    "Mississippi State University": ("#5d1725", "#ffffff", "MSU"),
    "Ole Miss": ("#ce1126", "#14213d", "UM"),
    "Southern Miss": ("#000000", "#ffab00", "USM"),
    "University of Missouri": ("#000000", "#f1b82d", "MIZ"),
    "Montana State": ("#003875", "#b9975b", "MSU"),
    "University of Montana": ("#70002e", "#999999", "UM"),
    "Husker Spirit": ("#e41c38", "#ffffff", "N"),
    "Vegas Golden Knights": ("#333f48", "#b4975a", "VGK"),
    "Las Vegas Raiders": ("#000000", "#a5acaf", "LV"),
    "University of Nevada, Reno": ("#003366", "#807f84", "UNR"),
    "UNLV": ("#cf0a2c", "#666666", "UNLV"),
    "Philadelphia Eagles": ("#004c54", "#a5acaf", "PHI"),
    "New York Yankees": ("#0c2340", "#ffffff", "NY"),
    "New Jersey Devils": ("#ce1126", "#000000", "NJ"),
    "New York Giants": ("#0b2265", "#a71930", "NYG"),
    "Brooklyn Nets": ("#000000", "#ffffff", "BKN"),
    "Philadelphia Phillies": ("#e81828", "#002d72", "PHI"),
    "Philadelphia Flyers": ("#f74902", "#000000", "PHI"),
    "New York Jets": ("#125740", "#ffffff", "NYJ"),
    "Buffalo Bills": ("#00338d", "#c60c30", "BUF"),
    "Carolina Panthers": ("#0085ca", "#101820", "CAR"),
    "NC State": ("#cc0000", "#000000", "NCS"),
    "UNC": ("#7bafd4", "#13294b", "UNC"),
    "Duke": ("#00539b", "#ffffff", "D"),
    "East Carolina": ("#592a8a", "#fdc82f", "ECU"),
    "App State": ("#222222", "#ffcc00", "APP"),
    "Collegiate": ("#1f3f74", "#f2c230", "U"),
    "Ohio State University": ("#bb0000", "#666666", "OSU"),
    "Ohio State University Spirit Mark": ("#bb0000", "#ffffff", "O"),
    "University of Cincinnati": ("#e00122", "#000000", "UC"),
    "Ohio University": ("#00694e", "#ffffff", "OU"),
    "Miami University Block M": ("#c3142d", "#ffffff", "M"),
    "Oklahoma State University": ("#ff7300", "#000000", "OSU"),
    "University of Oklahoma": ("#841617", "#fdf9d8", "OU"),
    "OKC Thunder": ("#007ac1", "#ef3b24", "OKC"),
    "Kansas State University": ("#512888", "#ffffff", "KSU"),
    "Portland Trail Blazers": ("#e03a3e", "#000000", "POR"),
    "Oregon Ducks": ("#154733", "#fee123", "UO"),
    "OSU Beavers": ("#dc4405", "#000000", "OSU"),
    "Providence Bruins": ("#000000", "#fcb514", "PB"),
    "Rhode Island FC": ("#002d62", "#ffc72c", "RI"),
    "University of South Carolina": ("#73000a", "#ffffff", "USC"),
    "Clemson University": ("#f56600", "#522d80", "CU"),
    "Texas A&M University": ("#500000", "#ffffff", "TAM"),
    "University of Texas": ("#bf5700", "#ffffff", "UT"),
    "Texas Tech University": ("#cc0000", "#000000", "TTU"),
    "Dallas Cowboys": ("#041e42", "#869397", "DAL"),
    "Dallas Stars": ("#006847", "#8f8f8c", "DAL"),
    "Houston Texans": ("#03202f", "#a71930", "HOU"),
    "University of Utah": ("#cc0000", "#ffffff", "U"),
    "Utah State University": ("#0f2439", "#ffffff", "USU"),
    "Brigham Young University": ("#002e5d", "#ffffff", "BYU"),
    "Utah Jazz": ("#002b5c", "#f9a01b", "UTA"),
    "Real Salt Lake": ("#b30838", "#013a81", "RSL"),
    "Virginia Tech": ("#630031", "#cf4420", "VT"),
    "Washington State University": ("#981e32", "#5e6a71", "WSU"),
    "University of Washington": ("#4b2e83", "#b7a57a", "UW"),
    "Seattle Seahawks": ("#002244", "#69be28", "SEA"),
    "Green Bay Packers": ("#203731", "#ffb612", "GB"),
    "UW–Madison": ("#c5050c", "#ffffff", "W"),
    "Milwaukee Brewers": ("#12284b", "#ffc52f", "MIL"),
    "University of Wyoming Mountain": ("#492f24", "#ffc425", "UW"),
    "University": ("#1f3f74", "#f2c230", "U"),
    "University plates": ("#1f3f74", "#f2c230", "U"),
}

SPORT = [
    (r"Heat|Nets|Thunder|Blazers|Jazz|Timberwolves|Lynx", "ball_b"),
    (r"Sox|Cubs|Braves|Yankees|Tigers|Phillies|Brewers|Twins", "ball"),
    (r"Blackhawks|Wild|Devils|Flyers|Golden Knights|Stars|Bruins", "puck"),
    (r"Cardinals|Buccaneers|Falcons|Saints|Patriots|Lions|Vikings|Raiders|Eagles|Giants|Jets|Bills|Panthers|"
     r"Cowboys|Texans|Seahawks|Packers|Colts", "football"),
    (r"United|FC|Real Salt", "ball"),
]

NAVY, RED, WHITE, CREAM = "#1b2c55", "#b3222c", "#f6f5f0", "#f3ecd9"

# (pattern, theme) checked in order; the first match wins
THEMES = [
    (r"\bblackout\b|^black\b|in the black|classic black|black retired|black-and-white|black & white", "black"),
    (r"retired-style|historic|year of manufacture|year plates|legacy|throwback|retro|1960s|"
     r"green and white mountains|pacific wonderland|water wonderland|collector|hobbyist|antique|vintage|cars and coffee",
     "retro"),
    (r"gadsden|don't tread", "gadsden"),
    (r"breast cancer|conquer cancer", "ribbon"),
    (r"autism", "puzzle"),
    (r"donate life|organ donor|children's trust|keep kids|building bright|children's hospital|special olympics|"
     r"empower|nurses", "heart"),
    (r"pet|animal|shelter|paw", "paw"),
    (r"police|law enforcement|back the blue|metro pd|fraternal order", "badge"),
    (r"fire", "fire_cross"),
    (r"emergency medical|ems\b|emt|ambulance|first responder|search and rescue", "life"),
    (r"medical doctor", "medical"),
    (r"veteran|military|army|navy|marine|air force|armed forces|purple heart|pow|national guard|troops|"
     r"war on terror|vets\b|support your troops|freedom", "military"),
    (r"250|semiquincentennial|1776|bicentennial|150th|anniversary|400th", "anniversary"),
    (r"god bless|in god we trust|one nation|united we stand|patriot|flying our colors|first in freedom|9/11|"
     r"memorial|honoring|scenic patriot", "patriotic"),
    (r"eagle|bird of prey", "eagle"),
    (r"trout|bass|fishing|sportsman|fish\b|salmon", "fish"),
    (r"deer|buck|hunting|elk|wildlife sporting", "deer"),
    (r"bear|smokey", "bear"),
    (r"wolf|born to be wild", "wolf"),
    (r"mountain lion", "cat"),
    (r"bighorn", "sheep"),
    (r"moose", "deer"),
    (r"quail|bluebird|goldfinch|cardinal|loon|bunting|conservation plate, loon", "bird"),
    (r"ducks unlimited|duck", "duck"),
    (r"butterfly|monarch", "butterfly"),
    (r"bee|pollinator", "bee"),
    (r"bluebonnet|columbine|flower|arbor|treasure our trees|forests|tree|greenways", "flora"),
    (r"turtle", "turtle"),
    (r"manatee", "manatee"),
    (r"dolphin", "dolphin"),
    (r"whale|orca|whale tail", "whale"),
    (r"shark", "shark"),
    (r"lobster", "lobster"),
    (r"horned lizard", "lizard"),
    (r"acrocanthosaurus", "dino"),
    (r"horse", "horse"),
    (r"bison|pioneers of the prairie|prairie", "bison"),
    (r"lighthouse", "lighthouse"),
    (r"bridge", "bridge"),
    (r"las vegas|tulsa|meadowlands|skyline", "city"),
    (r"route 66", "route66"),
    (r"ski\b|skier|ski country", "ski"),
    (r"agricultur|ag tag|ag in the|cattlemen|farm|potato", "farm"),
    (r"\barts?\b|artistic|cultural|museum|wine", "arts"),
    (r"education|educator|environmental education", "education"),
    (r"coal", "coal"),
    (r"battleship|uss", "ship"),
    (r"voyaging|canoe", "canoe"),
    (r"weather", "weather"),
    (r"rodeo", "rodeo"),
    (r"indigenous|wabanaki|tribal|cajun|czech|heritage", "heritage"),
    (r"dignity", "sculpture"),
    (r"electric vehicle", "ev"),
    (r"motorsport|road america|share the road|motorcycle", "car"),
    (r"lake|sound|bay|coast|shore|island|cape cod|great lake|water|whitewater|endless summer|summer", "water"),
    (r"park|trail|glacier|yosemite|crater|smoky|blue ridge|appalachian|haleakal|mountains?|sunset|arch|"
     r"wonderland|peninsula|delicate|habitat|wildlife|conserv|nongame|natural resources|game and fish|"
     r"keep .* beautiful|scenic|lewis and clark|wild", "scenic"),
]


def theme_for(design):
    if design in TEAM:
        return "team"
    for pattern, theme in THEMES:
        if re.search(pattern, design, flags=re.I):
            return theme
    if re.search(r"universit|college|state\b", design, flags=re.I):
        return "team"
    return "plain"


SOFT = ["#f6f5f0", "#eef3f8", "#f4efe2", "#eef4ee", "#f1edf6"]
INKS = ["#1b2c55", "#1f5136", "#6e1f2c", "#2b2b28", "#123a63"]


def pick(seed, seq):
    return seq[_hash(seed) % len(seq)]


def retro_colors(design, seed):
    d = design.lower()
    if "blue" in d or "pacific" in d or "1914" in d:
        return "#1c3f94", "#f4f1e6"
    if "red" in d or "1915" in d:
        return "#a8241c", "#f6efe0"
    if "green" in d or "water wonderland" in d:
        return "#1f5f3a", "#f2f0e2"
    if "teal" in d:
        return "#f5f6f2", "#14706b"
    if "hobbyist" in d:
        return "#1f5f3a", "#f2c230"
    if "collector" in d:
        return "#cfe3f2", "#b3222c"
    return pick(seed, [("#1d1d1f", "#f2c230"), ("#f2c230", "#1d1d1f"), ("#1c3f94", "#f4f1e6"),
                       ("#7a1f1f", "#f6efe0")])


def compose(state, design, seed):
    """The art, palette and text for one specialty plate."""
    theme = theme_for(design)
    face, ink = pick(seed, SOFT), pick(seed + "ink", INKS)
    accent = RED
    badge = None          # motif drawn in the left badge
    band = None           # optional colour band behind the state name
    art = ""
    serial_centered = False

    if theme == "team":
        primary, secondary, initials = TEAM.get(design, ("#1f3f74", "#f2c230", "U"))
        face, ink = WHITE, primary
        band = primary
        kind = next((k for p, k in SPORT if re.search(p, design)), None)
        if kind == "football":
            badge = m_football(primary, secondary if secondary != "#ffffff" else "#ffffff")
        elif kind == "puck":
            badge = m_puck(primary)
        elif kind in ("ball", "ball_b"):
            badge = m_ball(primary, secondary)
        else:
            badge = m_pennant(primary, secondary if secondary.lower() != "#ffffff" else WHITE, initials) \
                if len(initials) <= 3 else m_shield(primary, secondary, initials)
    elif theme == "black":
        silver = "#d7d9dc" if "silver" in design.lower() else "#f2f2ee"
        face, ink = "#141518", silver
        serial_centered = True
    elif theme == "retro":
        face, ink = retro_colors(design, seed)
        serial_centered = True
    elif theme == "gadsden":
        face, ink = "#f2cf3a", "#1c1c1c"
        badge = m_snake("#2b3a1f")
    elif theme == "ribbon":
        face, ink, badge = "#fbeef3", "#8a1f4a", m_ribbon()
    elif theme == "puzzle":
        face, ink, badge = "#eef4fb", "#1b3f7a", m_puzzle("#2b7bd6")
    elif theme == "heart":
        face, ink, badge = "#fdf6f1", "#7a1f2c", m_heart("#d8343c")
    elif theme == "paw":
        face, ink, badge = "#f4efe2", "#3b2f1e", m_paw("#7a5a3a")
    elif theme == "badge":
        face, ink, badge = "#f4f6fa", "#14213d", m_badge("#14213d")
        band = "#14213d"
    elif theme == "fire_cross":
        face, ink, badge = "#fbf3ef", "#8a1d17", m_cross("#b3222c", "#f2c230")
        band = "#b3222c"
    elif theme == "life":
        face, ink, badge = "#f4f6fa", "#1b3f7a", m_star_of_life("#1f5fbf")
    elif theme == "medical":
        face, ink, badge = "#f4f6fa", "#1b3f7a", m_medical("#1f5fbf")
    elif theme == "military":
        face, ink = WHITE, NAVY
        badge = m_star(NAVY, "#b3222c")
        band = NAVY
        art += f'<rect y="144" width="300" height="6" fill="{RED}"/>'
    elif theme == "anniversary":
        face, ink = "#1f3a7a", "#ffffff"
        nums = re.findall(r"\d{3,4}", design)
        badge = m_seal("#f2c230") if not nums else (
            '<circle cx="32" cy="32" r="28" fill="none" stroke="#f2c230" stroke-width="3"/>'
            f'<text x="32" y="40" font-family="{SANS}" font-size="{22 if len(nums[0]) == 3 else 17}" '
            f'font-weight="800" fill="#f2c230" text-anchor="middle">{nums[0]}</text>')
    elif theme == "patriotic":
        face, ink = WHITE, NAVY
        badge = m_flag(NAVY, RED)
        art += f'<rect y="0" width="300" height="6" fill="{RED}"/><rect y="144" width="300" height="6" fill="{NAVY}"/>'
    elif theme in ("eagle", "fish", "deer", "bear", "wolf", "cat", "sheep", "bird", "duck", "butterfly", "bee",
                   "flora", "turtle", "manatee", "dolphin", "whale", "shark", "lobster", "lizard", "dino", "horse",
                   "bison"):
        sky = pick(seed, ["#dbe9f2", "#e6efe0", "#f3ead8", "#e4ecf4"])
        face = sky
        ink = pick(seed + "i", ["#1f3b2a", "#1b2c55", "#3b2f1e"])
        hills = pick(seed + "h", ["#7fa36a", "#5f8f6a", "#9bb58a", "#6f9fbf"])
        if theme in ("fish", "turtle", "manatee", "dolphin", "whale", "shark", "lobster"):
            hills = "#6f9fbf"
        art += f'<path d="M0 118 C70 104 150 124 300 110 L300 150 L0 150 Z" fill="{hills}" opacity=".45"/>'
        d = design.lower()
        badge = {
            "eagle": lambda: m_eagle("#2b2118"),
            "fish": lambda: m_fish("#d9644a" if "salmon" in d else "#3f6b4a"),
            "deer": lambda: m_deer("#6b4a2a"),
            "bear": lambda: m_bear("#2b2118"),
            "wolf": lambda: m_wolf("#4a4f57"),
            "cat": lambda: m_cat("#b0844e"),
            "sheep": lambda: m_sheep("#8a6a4a"),
            "bird": lambda: (m_cardinal() if "cardinal" in d else
                             m_bird("#2f63c9", "#e07a3a") if "bluebird" in d else
                             m_bird("#e8c42a", "#e8c42a") if "goldfinch" in d else
                             m_bird("#1c1c1c", "#ffffff") if "loon" in d else
                             m_bird("#3a62c4", "#d8343c") if "bunting" in d else
                             m_bird("#8a6a4a", "#e8dcc4")),
            "duck": lambda: m_duck("#8a6a4a"),
            "butterfly": lambda: m_butterfly("#ec8a24"),
            "bee": lambda: m_bee(),
            "flora": lambda: (m_tree("#2f6b3a") if re.search(r"tree|forest|arbor|greenway", d) else
                              m_flower("#2f5fc4", "#ffffff") if "bluebonnet" in d else
                              m_flower("#7aa7e0", "#f2e27a") if "columbine" in d else
                              m_flower("#e86b8a")),
            "turtle": lambda: m_turtle("#3f6b4a", "#6b8f4a"),
            "manatee": lambda: m_manatee("#6d7b86"),
            "dolphin": lambda: m_dolphin("#5b7a99"),
            "whale": lambda: m_whale("#1c1c1c" if "orca" in d else "#3b5a7a"),
            "shark": lambda: m_shark("#5b6b7a"),
            "lobster": lambda: m_lobster(),
            "lizard": lambda: m_lizard("#8a6a3a"),
            "dino": lambda: m_dino("#6b5a3a"),
            "horse": lambda: m_horse("#6b4a2a"),
            "bison": lambda: m_bison("#4a3222"),
        }[theme]()
    elif theme == "lighthouse":
        face, ink, badge = "#e4eef6", "#1b2c55", m_lighthouse("#ffffff", "#b3222c")
        art += '<path d="M0 116 C80 108 200 122 300 112 L300 150 L0 150 Z" fill="#2f6b9a" opacity=".35"/>'
    elif theme == "bridge":
        face, ink, badge = "#e4eef6", "#14213d", m_bridge("#14213d")
    elif theme == "city":
        face, ink = "#1d1838", "#f3e6ff"
        badge = m_skyline("#f2c230")
    elif theme == "route66":
        face, ink, badge = "#f3ecd9", "#1c1c1c", m_shield66("#1c1c1c")
    elif theme == "ski":
        face, ink = "#e6f0fa", "#123a63"
        badge = m_mountains("#5f86b3") + m_skier("#123a63")
    elif theme == "farm":
        face, ink = "#f4efd8", "#3b2f1e"
        d = design.lower()
        badge = m_potato() if "potato" in d else m_barn("#a8241c") if re.search(r"cattle|ag tag|farm", d) else m_wheat("#b8892c")
    elif theme == "arts":
        face, ink, badge = "#f6f1fa", "#3a2a6b", m_palette("#e8d8b8")
    elif theme == "education":
        face, ink = "#fdf6ec", "#1b2c55"
        badge = m_apple() if "educator" in design.lower() else m_book("#2f6b3a")
    elif theme == "coal":
        face, ink, badge = "#f2f2ee", "#1c1c1c", m_coal()
    elif theme == "ship":
        face, ink, badge = "#e4eef6", "#14213d", m_ship("#4a5563")
    elif theme == "canoe":
        face, ink, badge = "#f3ead8", "#3b1f12", m_canoe("#6b3a1f")
    elif theme == "weather":
        face, ink, badge = "#e9eef6", "#1b2c55", m_thunder("#f2b62a")
    elif theme == "rodeo":
        face, ink, badge = "#f3ead8", "#3b2f1e", m_rodeo("#3b2f1e")
    elif theme == "heritage":
        face, ink, badge = "#f6f1e6", "#7a1f1f", m_hand("#b3222c")
    elif theme == "sculpture":
        face, ink, badge = "#e6eef8", "#1b2c55", m_sculpture("#2f5fc4")
    elif theme == "ev":
        face, ink, badge = "#eaf6ef", "#0f5132", m_thunder("#18a058")
    elif theme == "car":
        face, ink, badge = "#f2f2ee", "#1c1c1c", m_car("#b3222c")
    elif theme == "water":
        face, ink = "#e0eef8", "#123a63"
        badge = m_sun_water("#f2b62a", "#2f6b9a")
    elif theme == "scenic":
        face = pick(seed, ["#e2eef8", "#f3e6d4", "#e6efe0"])
        ink = "#1f3b2a" if face == "#e6efe0" else "#1b2c55"
        d = design.lower()
        badge = (m_arch("#c2622a") if "arch" in d else
                 m_sunrise("#e8892a", "#c2622a") if "sunset" in d else
                 m_tree("#2f6b3a") if re.search(r"forest|habitat|conserv|wildlife|game", d) else
                 m_mountains(pick(seed + "m", ["#4f6f8f", "#5f7f5f", "#6b5a7a"])))
        art += f'<path d="M0 120 C90 106 170 126 300 112 L300 150 L0 150 Z" fill="{pick(seed + "g", ["#7fa36a", "#c9a86a", "#6f9fbf"])}" opacity=".35"/>'
    else:  # plain
        badge = m_star(ink)

    return dict(theme=theme, face=face, ink=ink, accent=accent, badge=badge, band=band, art=art,
                serial_centered=serial_centered)


def specialty_spec(state, design, seed=None):
    seed = seed or f"{state}|{design}"
    slug = plate_slug(state, design)
    c = compose(state, design, seed)
    face, ink = c["face"], c["ink"]
    art = []
    name_fill = ink
    if c["band"]:
        art.append(f'<rect width="300" height="38" fill="{c["band"]}"/>')
        name_fill = "#ffffff"
    art.append(c["art"])
    serial = serial_for(slug)
    if c["serial_centered"]:
        over = text(150, 104, serial, 48, ink, weight="700", ls=3, family=CONDENSED)
    else:
        art.append(place(22, 44, 1.05, c["badge"] or ""))
        over = text(198, 102, serial, 44, ink, weight="700", ls=2.4, family=CONDENSED)
    label = design.upper()
    over += fitted(150, 138, label, 12.5 if len(label) < 26 else 11, ink, 264, weight="700", ls=0.8)
    state_label = state.upper()
    return dict(
        slug=slug, state=state, design=design, face=face,
        art="".join(art),
        name=state_label, name_fill=name_fill,
        name_size=17 if len(state_label) < 14 else 14, name_ls=2.6, name_y=26,
        serial=None, over=over,
        rim="rgba(0,0,0,.28)", rim_opacity=".4",
    )


# The other US issuers get their own simple layouts: each is that issuer's
# standard plate, so it leans on the description in us-other-issuers-imp.csv.

def issuer_spec(state, design):
    slug = slugify(state)
    if state == "Puerto Rico":
        art = ('<path d="M24 118 L24 84 L34 84 L34 78 L44 78 L44 84 L56 84 L56 74 L66 74 L66 84 L76 84 L76 118 Z" '
               'fill="#c9b58a"/><path d="M0 118 L300 118" stroke="#8aa9c8" stroke-width="2"/>')
        return dict(slug=slug, state=state, design=design, face="#f6f6f2", art=art,
                    name="PUERTO RICO", name_fill="#1b1b1b", name_size=18, name_ls=2.4,
                    serial="ABC 123", serial_fill="#1b1b1b", serial_x=196, serial_size=40,
                    slogan="ISLA DEL ENCANTO", slogan_fill="#1b1b1b", slogan_size=12)
    if state == "U.S. Government":
        return dict(slug=slug, state=state, design=design, face="#f4f4f1",
                    name="U.S. GOVERNMENT", name_fill="#1b1b1b", name_size=17, name_ls=2,
                    serial="G12 3456", serial_fill="#1b1b1b", serial_size=44,
                    slogan="FOR OFFICIAL USE ONLY", slogan_fill="#1b1b1b", slogan_size=12)
    if state == "Diplomatic":
        art = ('<path d="M0 0 L300 0 L300 30 C220 48 80 48 0 30 Z" fill="#c8202e"/>'
               '<circle cx="150" cy="22" r="11" fill="#ffffff" stroke="#1c2f5e" stroke-width="1.5"/>')
        return dict(slug=slug, state=state, design=design, face="#bcdcf2", art=art,
                    serial="D 123 ABC", serial_fill="#111111", serial_size=42, serial_y=100,
                    slogan="DIPLOMAT", slogan_fill="#111111", slogan_size=15, slogan_ls=3)
    if state == "Native American tribes":
        art = "".join(f'<path d="M{x} 132 l9 -10 l9 10 z" fill="{c}"/>'
                      for x, c in zip(range(12, 290, 18), ["#b3222c", "#1f3f74", "#e2a83f"] * 6))
        return dict(slug=slug, state=state, design=design, face="#efe4cc", art=art,
                    name="TRIBAL NATION", name_fill="#3b2f1e", name_size=17, name_ls=2.4,
                    serial="TR 1234", serial_fill="#3b2f1e", serial_size=46,
                    slogan="", slogan_fill="#3b2f1e")
    if state == "Guam":
        return dict(slug=slug, state=state, design=design, face="#f6f6f2",
                    art=place(18, 46, 1.05, m_latte("#9a9a94")),
                    name="GUAM", name_fill="#1b1b1b", name_size=20, name_ls=3,
                    serial="GU 1234", serial_fill="#1b1b1b", serial_x=192, serial_size=44,
                    slogan="TANO Y CHAMORRO", slogan_fill="#1b1b1b", slogan_size=12)
    if state == "U.S. Virgin Islands":
        art = '<rect width="300" height="22" fill="#1d9a95"/><rect y="128" width="300" height="22" fill="#ef8a2a"/>'
        return dict(slug=slug, state=state, design=design, face="#f6f8f7", art=art,
                    name="U.S. VIRGIN ISLANDS", name_fill="#ffffff", name_size=13, name_ls=2, name_y=16,
                    serial="TCA 123", serial_fill="#1b1b1b", serial_size=46, serial_y=96,
                    slogan="175TH EMANCIPATION", slogan_fill="#ffffff", slogan_size=11, slogan_y=143)
    if state == "Northern Mariana Islands":
        art = ('<circle cx="150" cy="74" r="26" fill="none" stroke="#1b2f6b" stroke-width="2" opacity=".35"/>'
               + place(130, 54, 0.62, m_star("#1b2f6b")).replace("<g ", '<g opacity=".35" '))
        return dict(slug=slug, state=state, design=design, face="#f4f6fa", art=art,
                    name="NORTHERN MARIANAS", name_fill="#1b2f6b", name_size=14, name_ls=2,
                    serial="ABC 123", serial_fill="#1b2f6b", serial_size=44,
                    slogan="HAFA ADAI", slogan_fill="#1b2f6b", slogan_size=13, slogan_ls=2)
    if state == "American Samoa":
        return dict(slug=slug, state=state, design=design, face="#e9dcc4",
                    art=place(18, 46, 1.05, m_rock("#6b4a2a")),
                    name="AMERICAN SAMOA", name_fill="#141414", name_size=16, name_ls=2.4,
                    serial="1234", serial_fill="#141414", serial_x=192, serial_size=48,
                    slogan="MOTU O FIAFIAGA", slogan_fill="#141414", slogan_size=12)
    raise KeyError(f"no layout for issuer {state!r}")


# Hand-drawn replacements: (state, design) -> spec keys that override the
# composed ones. Empty for now; this is where photo-checked art goes.
OVERRIDES = {}


def drawn_spec(state, design):
    """The hand-drawn spec for a plate in scripts/drawn, or None."""
    import os
    import sys
    here = os.path.join(os.path.dirname(os.path.abspath(__file__)), "drawn")
    if here not in sys.path:
        sys.path.insert(0, here)
    import kit
    import al  # noqa: F401  (registers Alabama)
    import al_causes  # noqa: F401  (registers Alabama cause, organisation and wildlife plates)
    import al_military  # noqa: F401  (registers Alabama military plates)
    import al_generic  # noqa: F401  (registers Alabama generic distinctive plates)
    import al_college  # noqa: F401  (registers Alabama college plates)
    import az  # noqa: F401  (registers Arizona)
    import az_causes  # noqa: F401
    import az_clubs  # noqa: F401
    import az_service  # noqa: F401
    import ca  # noqa: F401  (registers California)
    import fl  # noqa: F401  (registers Florida)
    import fl_college  # noqa: F401  (registers Florida collegiate plates)
    import fl_nature  # noqa: F401  (registers Florida wildlife plates)
    import fl_causes  # noqa: F401  (registers Florida military, sports and cause plates)
    import ga_military  # noqa: F401  (registers Georgia military and veteran plates)
    import ga_college  # noqa: F401  (registers Georgia college plates)
    import ga_nature  # noqa: F401  (registers Georgia wildlife, pet, park and scenery plates)
    import ga_causes  # noqa: F401  (registers Georgia cause, team and organisation plates)
    import ar  # noqa: F401  (registers Arkansas)
    import ar_college  # noqa: F401  (registers Arkansas school and fraternity plates)
    import ar_orgs  # noqa: F401  (registers Arkansas organization and cause plates)
    import ar_wildlife  # noqa: F401  (registers Arkansas Game and Fish wildlife plates)
    import ar_military  # noqa: F401  (registers Arkansas military and veteran plates)
    import ar_more  # noqa: F401  (registers the rest of the Arkansas cause and group plates)
    import nc  # noqa: F401  (registers North Carolina)
    import nc_flight  # noqa: F401  (registers North Carolina plates on the First in Flight base)
    import nc_full  # noqa: F401  (registers North Carolina full-colour and NASCAR plates)
    import ky  # noqa: F401  (registers Kentucky)
    import ky_special  # noqa: F401  (registers the first part of Kentucky's special plates)
    import ky_causes  # noqa: F401  (registers Kentucky farm, safety and trade group plates)
    import ky_wild  # noqa: F401  (registers Kentucky wildlife, health and club plates)
    import ky_college  # noqa: F401  (registers Kentucky college and university plates)
    import ky_military  # noqa: F401  (registers Kentucky military plates)
    import tx  # noqa: F401  (registers Texas)
    import tx_military  # noqa: F401
    import tx_causes  # noqa: F401
    import tx_service  # noqa: F401
    import tx_wild  # noqa: F401
    import tx_groups  # noqa: F401
    import tx_trades  # noqa: F401
    import tx_college  # noqa: F401
    import tx_campus  # noqa: F401
    import tx_campus2  # noqa: F401
    import tx_myplates  # noqa: F401
    import tx_teams  # noqa: F401
    import nm  # noqa: F401  (registers New Mexico)
    import nm_service  # noqa: F401
    import pa  # noqa: F401  (registers Pennsylvania)
    import pa_military  # noqa: F401  (registers Pennsylvania military, fund and specialty plates)
    import pa_orgs  # noqa: F401  (registers Pennsylvania special organization plates)
    import tn  # noqa: F401  (registers Tennessee)
    import tn_more  # noqa: F401  (registers the second half of Tennessee)
    import tn_military  # noqa: F401  (registers Tennessee military and emergency plates)
    import tn_college  # noqa: F401  (registers Tennessee college plates added in Dec 2026)
    import tn_orgs  # noqa: F401  (registers Tennessee organisation plates added in Dec 2026)
    import sc  # noqa: F401  (registers South Carolina)
    import sc_military  # noqa: F401  (registers South Carolina military plates)
    import sc_college  # noqa: F401  (registers South Carolina college plates)
    import sc_orgs  # noqa: F401  (registers South Carolina organisation and cause plates)
    import nv  # noqa: F401  (registers Nevada)
    import nv_causes  # noqa: F401
    import nv_service  # noqa: F401
    import ut  # noqa: F401  (registers Utah)
    import ut_groups  # noqa: F401
    import va  # noqa: F401  (registers Virginia)
    import va_military  # noqa: F401  (registers Virginia military and other plates)
    import va_college  # noqa: F401  (registers Virginia college plates)
    import va_campus  # noqa: F401  (registers Virginia college plates)
    import va_orgs  # noqa: F401  (registers Virginia special interest plates, A to M)
    import va_causes  # noqa: F401  (registers Virginia special interest plates, M to Z)
    import la_military  # noqa: F401  (registers Louisiana military and veteran plates)
    import la_college  # noqa: F401  (registers Louisiana college plates)
    import la_orgs  # noqa: F401  (registers Louisiana organisation plates)
    import la_special  # noqa: F401  (registers Louisiana special interest plates, A to L)
    import la_more  # noqa: F401  (registers Louisiana special interest plates, L to W)
    import la_schools  # noqa: F401  (registers Louisiana high school and Greek plates)
    import ms_military  # noqa: F401  (registers Mississippi military and veteran plates)
    import ms_nature  # noqa: F401  (registers Mississippi wildlife and outdoors plates)
    import ms_schools  # noqa: F401  (registers Mississippi college and school plates)
    import ms_causes  # noqa: F401  (registers Mississippi health, children's and community plates)
    import ms_orgs  # noqa: F401  (registers Mississippi organisation plates)
    import oh_military  # noqa: F401  (registers Ohio military plates)
    import oh_college  # noqa: F401  (registers Ohio college and team plates)
    import oh_schools  # noqa: F401  (registers Ohio high school and district plates)
    import oh_orgs  # noqa: F401  (registers Ohio organization plates)
    import oh_causes  # noqa: F401  (registers Ohio health, children and other cause plates)
    import oh_nature  # noqa: F401  (registers Ohio wildlife, park and history plates)
    import ok_medals  # noqa: F401  (registers Oklahoma medal, campaign and Guard plates)
    import ok_service  # noqa: F401  (registers Oklahoma service-branch and veteran plates)
    import ok_college  # noqa: F401  (registers Oklahoma college, school, fraternity and sorority plates)
    import ok_general  # noqa: F401  (registers Oklahoma general, tribal and first responder plates)
    import ok_interest  # noqa: F401  (registers Oklahoma special interest plates A-F)
    import ok_clubs  # noqa: F401  (registers Oklahoma club and membership plates F-N)
    import ok_nascar  # noqa: F401  (registers Oklahoma NASCAR plates)
    import ok_parks  # noqa: F401  (registers Oklahoma wildlife, state park and zoo plates)
    import ok_more  # noqa: F401  (registers Oklahoma special interest plates O-U)
    import wv  # noqa: F401  (registers West Virginia)
    import wv_orgs  # noqa: F401  (registers West Virginia organization and college plates)
    import wv_military  # noqa: F401  (registers West Virginia military plates)
    import ny  # noqa: F401  (registers New York veteran, first responder and professional plates)
    import ny_sports  # noqa: F401  (registers New York team, NASCAR and college plates)
    import ny_orgs  # noqa: F401  (registers New York cause, club and organization plates)
    import ny_scenes  # noqa: F401  (registers New York wildlife, region, I Love NY and zodiac plates)
    import md_fire  # noqa: F401  (registers Maryland: fire companies)
    import md_service  # noqa: F401  (registers Maryland: rescue, police, military, lodges)
    import md_schools  # noqa: F401  (registers Maryland: colleges and schools)
    import md_groups  # noqa: F401  (registers Maryland: associations and causes)
    import md_life  # noqa: F401  (registers Maryland: animals, sports, clubs, faith, towns)
    import md_state  # noqa: F401  (registers Maryland: the state picture plates)
    import mo  # noqa: F401  (registers Missouri)
    import mo_military  # noqa: F401  (registers Missouri military plates)
    import mo_college  # noqa: F401  (registers Missouri college plates)
    import mo_orgs  # noqa: F401  (registers Missouri organization plates)
    import nj_dedicated  # noqa: F401  (registers New Jersey dedicated plates)
    import nj_sports  # noqa: F401  (registers New Jersey team and NASCAR plates)
    import nj_orgs  # noqa: F401  (registers New Jersey organization, military and professional plates)
    import ct  # noqa: F401  (registers Connecticut: pictures and the University of Connecticut)
    import ct_orgs  # noqa: F401  (registers Connecticut: schools, service, clubs and causes)
    import me  # noqa: F401  (registers Maine)
    import vt  # noqa: F401  (registers Vermont)
    import nh  # noqa: F401  (registers New Hampshire)
    import dc  # noqa: F401  (registers the District of Columbia)
    import ri  # noqa: F401  (registers Rhode Island: charity plates)
    import ri_state  # noqa: F401  (registers Rhode Island: state and military plates)
    import ma  # noqa: F401  (registers Massachusetts: charity plates)
    import ma_military  # noqa: F401  (registers Massachusetts: military, medal and other plates)
    import de  # noqa: F401  (registers Delaware: background plates)
    import de_orgs  # noqa: F401  (registers Delaware: organizations)
    import de_schools  # noqa: F401  (registers Delaware: schools, colleges and Greek societies)
    import de_military  # noqa: F401  (registers Delaware: military and veterans)
    import ind  # noqa: F401  (registers Indiana: state and military plates, and the shared frame)
    import ind_college  # noqa: F401  (registers Indiana: colleges)
    import ind_orgs  # noqa: F401  (registers Indiana: organizations)
    import wi  # noqa: F401  (registers Wisconsin: state, service, club, team and campus plates)
    import wi_scenes  # noqa: F401  (registers Wisconsin: picture plates)
    import mi  # noqa: F401  (registers Michigan: state designs, causes, universities, organizations)
    import mi_military  # noqa: F401  (registers Michigan: service and veteran plates)
    import il  # noqa: F401  (registers Illinois: teams, clubs and causes)
    import il_scenes  # noqa: F401  (registers Illinois: picture plates and the Sporting Series)
    import il_college  # noqa: F401  (registers Illinois: colleges and Pan-Hellenic)
    import il_military  # noqa: F401  (registers Illinois: service and veteran plates)
    import ia  # noqa: F401  (registers Iowa)
    import ia_college  # noqa: F401  (registers Iowa college plates)
    import mn  # noqa: F401  (registers Minnesota)
    import mn_college  # noqa: F401  (registers Minnesota college plates)
    import mn_military  # noqa: F401  (registers Minnesota military and first responder plates)
    import nd  # noqa: F401  (registers North Dakota)
    import sd  # noqa: F401  (registers South Dakota)
    import co  # noqa: F401  (registers Colorado)
    import co_groups  # noqa: F401
    import co_military  # noqa: F401
    import ks  # noqa: F401  (registers Kansas)
    import ks_causes  # noqa: F401
    import ks_service  # noqa: F401
    import ne  # noqa: F401  (registers Nebraska)
    import ne_scenes  # noqa: F401
    import wy  # noqa: F401  (registers Wyoming)
    import mt  # noqa: F401  (registers Montana: the frame and the state's own plates)
    import mt_groups1  # noqa: F401  (registers Montana: sponsored plates, list pages 1 and 2)
    import mt_groups2  # noqa: F401  (registers Montana: list pages 3 and 4)
    import mt_groups3  # noqa: F401  (registers Montana: list pages 5 and 6)
    import mt_groups4  # noqa: F401  (registers Montana: list pages 7 and 8)
    import mt_groups5  # noqa: F401  (registers Montana: list pages 9 and 10)
    import mt_military  # noqa: F401  (registers Montana: service plates and amateur radio)
    import idaho  # noqa: F401  (registers Idaho)
    import washington  # noqa: F401  (registers Washington)
    import ak  # noqa: F401  (registers Alaska)
    import hi  # noqa: F401  (registers Hawaii)
    import oregon  # noqa: F401  (registers Oregon)
    fn = kit.REGISTRY.get((state, design))
    if not fn:
        return None
    k = kit.Kit(plate_slug(state, design), state, design)
    fn(k)
    return k.spec()


def specs(specialty_rows, issuer_rows):
    out = []
    for row in specialty_rows:
        spec = drawn_spec(row["state"], row["design_name"]) or specialty_spec(row["state"], row["design_name"])
        spec.update(OVERRIDES.get((row["state"], row["design_name"]), {}))
        out.append(spec)
    for row in issuer_rows:
        spec = issuer_spec(row["state"], row["design_name"])
        spec.update(OVERRIDES.get((row["state"], row["design_name"]), {}))
        out.append(spec)
    return out
