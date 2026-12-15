"""North Carolina plates on the First in Flight base, drawn against NCDMV's
Special Registration Plate Guidebook (4th ed., March 2025).

Most NC civic club, collegiate, military and cause plates print the same
base (red "First in Flight" over a faint Wright Flyer, blue sea grass, red
NORTH CAROLINA, hollow blue dies) with the sponsor's emblem at the left. What
changes is the emblem, the plate letters and where they sit, so the plates
are one table (PLATES) and the emblems are helpers.

Logos, seals and medals are never traced. Each emblem helper draws a generic
shape in the real mark's colours (a ring seal with initials, a shield, a
ribbon and pendant, a school's letters) and returns a short phrase saying
what the real plate shows, used for the plate's description."""

import math

from kit import BLOCK, CONDENSED, OLDSERIF, SANS, SCRIPT, SERIF, circle, drawn, ellipse, g, line, path, poly, rect, star, text
import shapes as sh
from nc import BLUE, RED, flyer, sea_grass

NC = "North Carolina"
INK = "#1a3a6a"     # the dark blue of the plate letters

COLOURS = {
    "red": "#d02a2a", "crimson": "#a8102a", "maroon": "#7a1a2a", "garnet": "#73000a", "orange": "#f26a1e",
    "burnt orange": "#d8661a", "gold": "#d9a62a", "old gold": "#b8963a", "yellow": "#f2c230", "green": "#1f7a3a",
    "dark green": "#18452b", "teal": "#00707a", "light blue": "#7bafd4", "blue": "#1f5ab8", "royal blue": "#1f3aa8",
    "navy": "#13294b", "purple": "#4b2a84", "black": "#1a1a1a", "grey": "#7a8088", "silver": "#b4b8bc",
    "white": "#ffffff", "brown": "#6a4422", "tan": "#c8a46a", "pink": "#ea8ab4", "cream": "#f4ecd0",
}


def C(name):
    return COLOURS.get(name, name)


def _two(a, b):
    return a if a == b else f"{a}-and-{b}"


def lines(rows, x=46, y=110, size=7, fill="navy", weight="800", family=SANS, lh=1.12, ls=None):
    """Small caption lines, first line at y."""
    return "".join(text(x, y + i * size * lh, r, size, C(fill), weight, family, ls=ls) for i, r in enumerate(rows))


def vstack(x, y, word, size, fill, weight="700", family=SANS, gap=1.0):
    """Letters stacked one above the other, first at y."""
    return "".join(text(x, y + i * size * gap, ch, size, C(fill), weight, family) for i, ch in enumerate(word) if ch != " ")


# ------------------------------------------------------------------ emblem helpers: each returns (svg, phrase)

def seal(ring="navy", field="white", label="", tc=None, r=26, cy=78, caption=(), cap_fill=None, ring_text=True):
    """A round seal: a coloured ring with dotted lettering, a field, initials."""
    tc = C(tc) if tc else (C(ring) if field in ("white", "cream", "gold", "yellow", "silver") else "#ffffff")
    body = circle(46, cy, r, C(ring)) + circle(46, cy, r * .72, C(field)) + circle(46, cy, r * .86, "none", stroke="#ffffff", sw=.7)
    if ring_text:
        body += "".join(circle(46 + r * .86 * math.cos(math.radians(a)), cy + r * .86 * math.sin(math.radians(a)), .9, "#ffffff")
                        for a in range(-160, 180, 22))
    if label:
        size = min(r * .9, r * 1.35 / max(1, len(label)) * 1.9)
        body += text(46, cy + size * .36, label, size, tc, "900", SERIF if len(label) < 3 else SANS)
    else:
        body += star(46, cy, r * .45, C(ring) if field != ring else "#ffffff")
    if caption:
        body += lines(caption, y=cy + r + 9, fill=cap_fill or ring, size=6.4)
    shown = f" marked \"{label}\"" if label else ""
    return body, f"a round {_two(ring, field)} seal{shown}"


def shield(c1="navy", c2="gold", label="", cy=56, caption=(), family=SERIF):
    body = (path(f"M20 {cy} L72 {cy} L72 {cy + 26} C72 {cy + 44} 58 {cy + 54} 46 {cy + 60} C34 {cy + 54} 20 {cy + 44} 20 {cy + 26} Z",
                 C(c1), stroke=C(c2), sw=2.4))
    if label:
        size = min(24, 44 / max(1, len(label)) * 1.7)
        body += text(46, cy + 30 + size * .35, label, size, C(c2), "900", family)
    if caption:
        body += lines(caption, y=cy + 68, fill=c1)
    return body, f"a {_two(c1, c2)} shield" + (f" with \"{label}\"" if label else "")


def word(rows, fill="navy", size=None, y=None, family=BLOCK, weight="900", stroke=None, phrase=None, x=46, lh=1.02):
    """A school's or club's name or initials as lettering, never its logo."""
    rows = rows.split("|")
    n = len(rows)
    out = ""
    for i, r in enumerate(rows):
        s = size or min(44, 74 / max(1, len(r)) * 1.75)
        yy = (y if y is not None else 84 - (n - 1) * s * .5) + i * s * lh + s * .35
        out += text(x, yy, r, s, C(fill), weight, family, stroke=C(stroke) if stroke else None, sw=1.4 if stroke else None)
    return out, phrase or f"\"{' '.join(rows)}\" in {fill} lettering"


def medal(stripes, kind="star", metal="gold", caption=(), cap_fill="navy", top=44, phrase=None):
    """A ribbon (stripes as colour names, left to right) with a pendant."""
    w = 24
    n = len(stripes)
    rib = "".join(rect(34 + i * w / n, top, w / n + .3, 16, C(c)) for i, c in enumerate(stripes))
    rib += path(f"M34 {top + 16} L46 {top + 22} L58 {top + 16}", C(stripes[0]))
    cy = top + 36
    m = C(metal)
    edge = "#5a4214" if metal in ("gold", "old gold", "bronze", "#b07a3a") else "#4a4e52"
    if kind == "star":
        pend = star(46, cy, 14, m, stroke=edge, sw=1) + star(46, cy, 5, "#ffffff", opacity=.5)
    elif kind == "cross":
        pend = (poly([(40, cy - 15), (52, cy - 15), (50, cy - 4), (61, cy - 6), (61, cy + 6), (50, cy + 4), (52, cy + 15),
                      (40, cy + 15), (42, cy + 4), (31, cy + 6), (31, cy - 6), (42, cy - 4)], m, stroke=edge, sw=1) +
                circle(46, cy, 5, C(stripes[n // 2]), stroke=edge, sw=.8))
    elif kind == "flying":
        pend = (poly([(46, cy - 16), (50, cy - 4), (62, cy), (50, cy + 4), (46, cy + 16), (42, cy + 4), (30, cy), (42, cy - 4)], m,
                     stroke=edge, sw=1) + line(32, cy - 10, 60, cy + 10, edge, 1.6) + circle(46, cy, 4, m, stroke=edge, sw=.8))
    elif kind == "compass":
        pend = (star(46, cy, 15, m, inner=.35, points=16, stroke=edge, sw=.6) + circle(46, cy, 6, m, stroke=edge, sw=.8) +
                path(f"M42 {cy - 2} L46 {cy - 6} L50 {cy - 2} L46 {cy + 4} Z", edge, opacity=.6))
    elif kind == "heart":
        pend = (path(f"M46 {cy + 16} C30 {cy + 6} 28 {cy - 10} 38 {cy - 12} C42 {cy - 13} 45 {cy - 10} 46 {cy - 8} "
                     f"C47 {cy - 10} 50 {cy - 13} 54 {cy - 12} C64 {cy - 10} 62 {cy + 6} 46 {cy + 16} Z", "#6a3a9a", stroke=m, sw=2.4) +
                ellipse(46, cy, 4, 6, m))
    elif kind == "legion":
        pend = (star(46, cy, 15, "#ffffff", inner=.5, stroke="#a8102a", sw=2.4) + circle(46, cy, 6, "#1f3aa8") +
                star(46, cy, 3, "#ffffff"))
    else:  # a disc
        pend = circle(46, cy, 13, m, stroke=edge, sw=1) + circle(46, cy, 9, "none", stroke=edge, sw=.8)
    body = rib + pend
    if caption:
        body += lines(caption, y=cy + 26, fill=cap_fill, size=6.6)
    names = ", ".join(dict.fromkeys(stripes))
    return body, phrase or f"a {metal} medal on a {names} ribbon"


def service_ribbon(top_word, stripes, bottom="VETERAN", fill="red", phrase=None):
    """A campaign ribbon bar between two words (VIETNAM / VETERAN)."""
    w = 72
    n = len(stripes)
    bar = "".join(rect(10 + i * w / n, 66, w / n + .3, 20, C(c)) for i, c in enumerate(stripes))
    body = (text(46, 60, top_word, 15 if len(top_word) < 9 else 11, C(fill), "800", CONDENSED, ls=.5) + bar +
            text(46, 104, bottom, 14, C(fill), "800", CONDENSED, ls=.5))
    body = f'<g transform="translate(46 80) scale(.84) translate(-46 -80)">{body}</g>'  # fif scales emblems back up
    return body, phrase or f"\"{top_word}\" and \"{bottom}\" in {fill} above and below the campaign ribbon"


def military_seal(field="#e8eef6", ring="#3a4e8a", caption=("US AIR FORCE", "VETERAN"), centre="eagle", phrase=None, r=21, cy=72):
    """A blue-grey service seal with a small caption under it."""
    c = C(ring)
    body = circle(46, cy, r, "#f4f6fa", stroke=c, sw=2.6) + circle(46, cy, r - 5, "none", stroke=c, sw=.7)
    body += "".join(circle(46 + (r - 2.6) * math.cos(math.radians(a)), cy + (r - 2.6) * math.sin(math.radians(a)), .7, c)
                    for a in range(0, 360, 15))
    if centre == "eagle":
        body += (path(f"M30 {cy - 2} C36 {cy - 10} 42 {cy - 8} 46 {cy - 4} C50 {cy - 8} 56 {cy - 10} 62 {cy - 2} "
                      f"C56 {cy - 2} 52 {cy} 50 {cy + 4} L46 {cy + 12} L42 {cy + 4} C40 {cy} 36 {cy - 2} 30 {cy - 2} Z", c) +
                 circle(46, cy - 7, 2.6, c))
    elif centre == "anchor":
        body += (circle(46, cy - 9, 2.4, "none", stroke=c, sw=1.4) + line(46, cy - 6, 46, cy + 10, c, 2) + line(39, cy - 3, 53, cy - 3, c, 1.6) +
                 path(f"M36 {cy + 4} C38 {cy + 12} 54 {cy + 12} 56 {cy + 4}", "none", stroke=c, sw=1.8))
    elif centre == "globe":
        body += (circle(46, cy, 9, "none", stroke=c, sw=1.2) + ellipse(46, cy, 4, 9, "none") +
                 path(f"M37 {cy} L55 {cy} M46 {cy - 9} L46 {cy + 9}", "none", stroke=c, sw=.8) +
                 line(36, cy + 10, 56, cy - 10, c, 1.4))
    elif centre == "star":
        body += star(46, cy, 10, c)
    body += lines(caption, y=cy + r + 8, fill=c, size=6.2, family=SERIF, weight="700")
    return body, phrase or f"a blue-grey seal over \"{' '.join(caption)}\""


def scimitar(blade="#e8e8ec", crescent="#d9a62a", stone="#d02a2a", caption="", cap_fill="red", cap_y=112):
    """A curved sword over a crescent and star, the Shriners' generic emblem."""
    body = (path("M24 50 C40 46 58 52 68 66 C58 58 44 56 30 58 Z", blade, stroke="#6a6a70", sw=.8) +
            rect(18, 46, 10, 6, "#d9a62a", rx=2) +
            path("M30 66 C24 80 32 98 50 100 C40 94 36 80 42 70 C38 70 34 68 30 66 Z", crescent, stroke="#7a5a14", sw=.8) +
            path("M50 76 L54 72 L58 76 L54 92 Z", stone) + star(54, 98, 6, stone))
    if caption:
        body += text(46, cap_y, caption, 13, C(cap_fill), "900", SANS, ls=2)
    return body, "a scimitar over a crescent and star" + (f" above \"{caption}\"" if caption else "")


def compass(c="#9aa4b2", g_fill="#1f3aa8", caption=(), cap_fill="navy"):
    body = g(sh.square_compass(c), 18, 50, 1.12) + circle(46, 76, 7, g_fill) + text(46, 80, "G", 10, "#ffffff", "900", SERIF)
    if caption:
        body += lines(caption, y=118, fill=cap_fill, size=9, family=SERIF)
    return body, "a square and compasses with a G"


def cog(c="royal blue", hub="gold", caption=()):
    """A generic geared wheel with spokes."""
    cc = C(c)
    teeth = "".join(rect(43, 46, 6, 8, cc).replace("/>", f' transform="rotate({a} 46 78)"/>') for a in range(0, 360, 15))
    body = (teeth + circle(46, 78, 28, cc) + circle(46, 78, 20, "#ffffff") + circle(46, 78, 18, C(hub)) +
            "".join(line(46, 78, 46 + 17 * math.cos(math.radians(a)), 78 + 17 * math.sin(math.radians(a)), cc, 3) for a in range(0, 360, 60)) +
            circle(46, 78, 6, cc))
    return body, f"a {_two(c, hub)} geared wheel"


def greek(letters, c1="red", c2="white", cy=52, caption=(), phrase=None, edge="gold"):
    body = (path(f"M20 {cy} L72 {cy} L72 {cy + 26} C72 {cy + 44} 58 {cy + 54} 46 {cy + 60} C34 {cy + 54} 20 {cy + 44} 20 {cy + 26} Z",
                 C(c1), stroke=C(edge), sw=2.2) + text(46, cy + 36, letters, 19, C(c2), "700", SERIF))
    if caption:
        body += lines(caption, y=cy + 70, fill=c1)
    return body, phrase or f"a {_two(c1, c2)} crest with the Greek letters {letters}"


def wheelchair(c="#1f3aa8"):
    """The international symbol of access."""
    body = (circle(34, 52, 5, C(c)) + path("M30 60 L36 60 L38 78 L54 78 L60 96 L54 98 L50 86 L34 86 Z", C(c)) +
            path("M26 74 C18 84 22 100 34 102 C44 104 52 98 52 92", "none", stroke=C(c), sw=4.4, cap="round"))
    return body, "the blue wheelchair symbol"


def paw(c="orange"):
    cc = C(c)
    body = (ellipse(46, 88, 17, 14, cc) + ellipse(26, 68, 6.5, 9, cc, rotate=-20) + ellipse(38, 58, 6.5, 9.5, cc, rotate=-6) +
            ellipse(54, 58, 6.5, 9.5, cc, rotate=6) + ellipse(66, 68, 6.5, 9, cc, rotate=20))
    return body, f"an {c} paw print" if c[0] in "aeiou" else f"a {c} paw print"


def bulldog_head(c="#a8a8ae", collar="#d02a2a"):
    """A generic bulldog's head, facing out, centred at (46, 80)."""
    body = (path("M22 70 C20 54 34 46 46 46 C58 46 72 54 70 70 C74 82 66 98 46 100 C26 98 18 82 22 70 Z", c, stroke="#3a3a3e", sw=1.4) +
            path("M24 56 L18 46 L32 52 Z M68 56 L74 46 L60 52 Z", c, stroke="#3a3a3e", sw=1.2) +
            circle(38, 66, 2.6, "#141414") + circle(54, 66, 2.6, "#141414") + ellipse(46, 78, 8, 5, "#3a3a3e") +
            path("M32 88 C40 94 52 94 60 88", "none", stroke="#3a3a3e", sw=2) + rect(30, 98, 32, 6, collar, rx=2))
    return body


def horse_head(c="navy", mane="#9aa8c0"):
    cc = C(c)
    return (path("M30 104 C30 88 32 76 38 66 C40 58 46 50 56 48 L60 42 L62 50 C70 56 72 64 68 70 C64 74 58 72 54 74 "
                 "C52 84 56 94 62 104 Z", cc) +
            path("M38 66 C32 62 28 54 32 46 C34 56 40 58 44 56", mane) + circle(58, 58, 1.8, "#ffffff"))


def eagle(c="#a8102a", phrase="an eagle with spread wings"):
    cc = C(c)
    body = (path("M46 64 C36 50 22 46 10 50 C18 54 24 60 30 66 C22 64 16 66 12 70 C24 72 34 74 40 80 L46 90 L52 80 "
                 "C58 74 68 72 80 70 C76 66 70 64 62 66 C68 60 74 54 82 50 C70 46 56 50 46 64 Z", cc) +
            circle(46, 60, 5, "#ffffff") + poly([(50, 59), (56, 61), (50, 62)], "#f2c230"))
    return body, phrase


NC_MAP = [(0, 34), (10, 26), (20, 22), (28, 16), (36, 12), (60, 8), (84, 4), (96, 2), (100, 8), (94, 14), (98, 18), (90, 24),
          (84, 30), (74, 34), (62, 38), (50, 34), (38, 30), (24, 30), (12, 32)]


def nc_map(x, y, w, fill, stroke=None):
    """A plain outline of North Carolina, w wide, top-left at (x, y)."""
    s = w / 100
    return poly([(x + px * s, y + py * s) for px, py in NC_MAP], fill, stroke=stroke, sw=1 if stroke else None)


def minuteman(c="#3a4e8a"):
    """A colonial Minuteman standing with a musket, 30x66, near x 20-40."""
    return (circle(30, 58, 5, c) + path("M22 52 L38 52 L36 56 L24 56 Z", c) +
            path("M24 64 C24 62 36 62 36 64 L38 90 L34 90 L33 112 L29 112 L30 92 L27 112 L23 112 L24 90 L22 90 Z", c) +
            line(40, 48, 38, 112, c, 1.8) + line(36, 70, 40, 66, c, 2.4))


def mascot_letters(rows, fill, edge=None, size=None, y=None, extra="", phrase=None, family=BLOCK):
    """Letters plus an optional generic shape drawn first."""
    svg, ph = word(rows, fill, size=size, y=y, stroke=edge, family=family)
    return extra + svg, phrase or ph


def ov(emblem, phrase):
    """Keep the drawing, say what the real plate shows."""
    return emblem[0], phrase


def combo(*parts):
    """Join emblems (or plain svg strings); the first part's phrase is kept."""
    return "".join(p if isinstance(p, str) else p[0] for p in parts), parts[0][1]


# ------------------------------------------------------------------ the base

def fif(k, emblem, letters="", layout="R", serial="0000", serial_x=None, extra="", over="", scale=1.2):
    """Draw the First in Flight base with an emblem and the plate letters.

    layout R: two letters stacked at the right (most plates).
    layout L: two letters stacked in front of the serial.
    layout S: no separate letters (they are part of `serial`).
    layout V: two letters stacked at the right of a narrow serial, with a
              word printed upright between (Bronze Star Valor)."""
    k.face = "#fbfcfe"
    k.add(flyer())
    sea_grass(k)
    k.head("First in Flight", 30, 21, RED, SANS, "700", 0.8, x=150, stroke="#ffffff", sw=1.4)
    # emblems are drawn around (46, 80); the real ones fill the left of the plate
    k.add(f'<g transform="translate(46 80) scale({scale}) translate(-46 -80)">{emblem}</g>')
    if extra:
        k.add(extra)
    n = len(serial)
    size = 80 if n <= 5 else 70 if n == 6 else 62
    width = n * size * 1.16 * .6 * .62
    if serial_x is None:
        serial_x = {"R": 188, "L": 212, "S": 198 if n >= 5 else 196}.get(layout, 188)
        if layout == "S" and n >= 6:
            serial_x = 190
    k.serial(serial_x, 113, size, "#ffffff", chars=serial, sx=.62, stroke=BLUE, sw=7.5)
    if layout == "R" and letters:
        k.over(g(vstack(274 / .8, 76, letters, 38, INK, family=CONDENSED, gap=.92), 0, 0, .8, 1))
    elif layout == "L" and letters:
        k.over(g(vstack((serial_x - width / 2 - 12) / .8, 78, letters, 36, INK, family=CONDENSED, gap=.92), 0, 0, .8, 1))
    if over:
        k.over(over)
    k.tag("NORTH CAROLINA", 140, 26, RED, SANS, "900", 0.4, stroke="#ffffff", sw=2.4, fit=236)


R, L, S = "R", "L", "S"

# Each row: design, letters, layout, serial, emblem (svg, phrase) and optional extra kwargs for fif().
PLATES = [
    # ---------------------------------------------------------------- civic clubs
    ("American Legion", "AL", R, "0000", seal("gold", "navy", "US", tc="gold", caption=())),
    ("Amran Temple", "", S, "0000A", ov(combo(scimitar(), word("AMRAN", "red", size=15, y=44, family=SERIF)),
                                        "a scimitar, crescent and star under \"AMRAN\" in red")),
    ("Knights of Columbus", "", S, "K0000", ov(shield("navy", "gold", "KofC", cy=50), "a blue-and-gold shield marked \"K of C\"")),
    ("Lions Club", "LC", R, "0000", seal("navy", "gold", "L", r=22)),
    ("Masonic Temple", "", S, "0000M", compass()),
    ("Oasis Temple", "", S, "0000T", scimitar(caption="OASIS")),
    ("NC Police Benevolent Association", "PB", R, "0000",
     ov(shield("navy", "white", "PBA", cy=50), "a white shield with a flag and \"PBA\" in navy")),
    ("Prince Hall Mason", "GL", R, "0000", ov(combo(compass(c="#d9a62a", g_fill="#1f3aa8"), lines(["P H"], y=50, size=12, family=SERIF),
                                                     lines(["F&AM"], y=118, size=11, family=SERIF)),
                                               "a gold square and compasses with a G between \"PH\" and \"F&AM\"")),
    ("Prince Hall Shrine", "PH", R, "0000", ov(combo(scimitar(crescent="#f2d23a"), lines(["P.H.A."], y=114, size=10, fill="navy")),
                                              "a scimitar, crescent and star over \"P.H.A.\"")),
    ("Rotary International", "RI", R, "0000", cog("royal blue", "gold")),
    ("Ruritan Club", "RU", R, "0000", seal("royal blue", "white", "R", tc="red")),
    ("Sudan Temple", "", S, "0000S", scimitar(caption="SUDAN")),
    # ---------------------------------------------------------------- collegiate
    ("NC A&T", "", S, "T0000", ov(combo(word("A&T", "gold", size=22, y=46, stroke="navy"), (bulldog_head("#f2c230", "#1f3aa8"), "")),
                                  "a gold bulldog under \"A&T\" in gold and blue")),
    ("Auburn University", "AU", R, "0000", word("AU", "navy", size=42, stroke="orange", phrase="the interlocking AU in navy and orange")),
    ("Campbell University", "CU", R, "0000", ov(combo(word("C", "orange", size=44, y=56, stroke="black"),
                                                      lines(["CAMPBELL"], y=112, size=10, fill="orange", family=SERIF)),
                                                "an orange C with a camel over \"CAMPBELL UNIVERSITY\"")),
    ("Clemson University", "", S, "0000C", paw("orange")),
    ("Davidson College", "DA", R, "0000", ov(combo(word("DC", "red", size=30, y=52, family=SERIF),
                                                   lines(["DAVIDSON", "COLLEGE"], y=102, size=10, fill="black", family=SERIF)),
                                             "a red DC over \"DAVIDSON COLLEGE\"")),
    ("Elizabeth City State University", "EC", R, "0000", ov(word("ECSU", "teal", size=18, y=96),
                                                            "a blue Viking ship's prow over \"ECSU\"")),
    ("Elon University", "EU", R, "0000", ov(combo((path("M14 82 C30 50 70 48 82 56 C62 56 46 64 40 76 C56 66 70 66 78 72 C58 72 44 80 38 92 "
                                                        "C30 92 20 90 14 82 Z", "#8a1a2a"), ""),
                                                  lines(["ELON"], y=112, size=12, fill="maroon", family=SERIF)),
                                            "a maroon phoenix over \"ELON PHOENIX\"")),
    ("Fayetteville State University", "FS", R, "0000", ov(combo((horse_head("navy"), ""), lines(["BRONCOS"], y=58, size=14, fill="navy", family=SERIF)),
                                                          "a navy bronco's head under \"BRONCOS\"")),
    ("Florida State University", "NL", R, "0000", ov(seal("garnet", "gold", "FS", r=27), "a garnet-and-gold round head mark")),
    ("Gardner-Webb University", "GW", R, "0000", ov(combo((bulldog_head("#d8d8dc", "#d02a2a"), ""), lines(["GWU"], y=56, size=9, fill="white")),
                                                    "a red-capped bulldog marked \"GWU\"")),
    ("Georgia Tech", "GT", R, "0000", ov(word("GT", "old gold", size=36, stroke="navy"), "a gold GT beside a yellow jacket")),
    ("High Point University", "HU", R, "0000", ov(combo(word("HIGH POINT|UNIVERSITY", "navy", size=11, y=80, family=SANS),
                                                        (rect(36, 52, 20, 18, "#4b2a84") + poly([(34, 52), (46, 42), (58, 52)], "#4b2a84"), "")),
                                                  "a purple building over \"HIGH POINT UNIVERSITY\" in navy")),
    ("Lenoir-Rhyne University", "LR", R, "0000", ov(combo(word("LR", "maroon", size=36, y=52, family=SERIF),
                                                          lines(["LENOIR-RHYNE", "UNIVERSITY"], y=102, size=8, fill="black")),
                                                    "a maroon LR over \"LENOIR-RHYNE UNIVERSITY\"")),
    ("Meredith College", "NC", R, "0000", ov(seal("maroon", "white", "1891", r=26), "Meredith College's round maroon seal")),
    ("Methodist University", "MU", L, "0000", ov(word("METHODIST|UNIVERSITY", "dark green", size=9, y=96, family=SANS),
                                                "a green-and-gold lion over \"METHODIST UNIVERSITY MONARCHS\"")),
    ("Michigan State University", "EL", R, "0000", ov((path("M26 104 L26 76 C26 58 38 48 54 50 C66 52 72 62 70 74 L56 74 L56 84 L66 84 "
                                                            "L66 104 Z", "#18453b") +
                                                       path("M30 56 C40 40 62 40 70 50 C58 46 44 48 30 56 Z", "#18453b"), ""),
                                                      "a green Spartan helmet")),
    ("NC Central University", "", S, "0000E", ov(combo(eagle("maroon"), lines(["NCCU"], y=110, size=13, fill="maroon", family=BLOCK)),
                                                 "a maroon eagle over \"NCCU\"")),
    ("Penn State University", "PS", R, "0000", ov(shield("navy", "white", "1855", cy=48), "a navy shield with a lion and \"1855\"")),
    ("Purdue University", "", S, "B0000", ov(combo(seal("black", "old gold", "", r=22), word("PURDUE", "old gold", size=11, stroke="black")),
                                             "a black locomotive marked \"PURDUE\" in gold")),
    ("Shaw University", "SU", R, "0000", ov(combo(shield("maroon", "white", cy=46), lines(["SHAW", "BEARS"], y=110, size=10, fill="maroon")),
                                            "a maroon crest over \"SHAW BEARS\"")),
    ("UNC Charlotte", "", S, "Q0000", ov(word("C", "dark green", size=60), "a green C with a pick-axe cut")),
    ("UNC Greensboro", "", S, "G0000", ov(word("UNCG", "navy", size=22, y=50), "\"UNCG\" in navy over a gold Spartan")),
    ("UNC Pembroke", "", S, "P0000", ov(combo(circle(46, 66, 16, "#c8a46a"), lines(["UNC", "PEMBROKE"], y=100, size=10, fill="old gold", family=SERIF)),
                                        "a Brave's head over \"UNC PEMBROKE\"")),
    ("UNC Wilmington", "", S, "W0000", ov(combo(word("UNCW", "navy", size=22, y=80), (path("M46 46 L34 70 L46 64 L58 70 Z", "#00707a"), "")),
                                          "a teal seahawk over \"UNCW\" in navy")),
    ("University of Alabama", "UA", R, "0000", word("A", "crimson", size=60, family=OLDSERIF, phrase="a crimson script A")),
    ("University of Florida", "UF", R, "0000", ov(combo(ellipse(46, 74, 34, 14, "#1f7a3a"), word("Gators", "orange", size=13, y=70, family=SCRIPT),
                                                        lines(["The Gator Nation"], y=104, size=7, fill="navy")),
                                                  "an orange-and-blue gator's head over \"The Gator Nation\"")),
    ("University of Georgia", "GA", R, "0000", ov(combo((ellipse(46, 80, 36, 26, "#1a1a1a"), ""), word("G", "red", size=40, stroke="white")),
                                                  "a red G on a black oval")),
    ("University of Kentucky", "UK", R, "0000", word("UK", "blue", size=42, stroke="navy", phrase="a blue UK")),
    ("University of Michigan", "UM", R, "0000", ov(combo((rect(12, 50, 68, 62, "#00274c"), ""), word("M", "yellow", size=40, y=60),
                                                         lines(["UNIVERSITY OF", "MICHIGAN"], y=100, size=6.6, fill="yellow", family=SERIF)),
                                                   "a maize block M on a blue square over \"UNIVERSITY OF MICHIGAN\"")),
    ("University of South Carolina", "SC", R, "0000", ov(combo((rect(14, 48, 64, 66, "#1a1a1a", rx=6) + rect(28, 62, 40, 38, "#ffffff"), ""),
                                                               (path("M38 98 C38 80 48 70 60 72 L58 66 L66 70 C64 80 54 86 50 98 Z", "#73000a"), "")),
                                                         "a garnet gamecock inside a black block C")),
    ("Virginia Tech", "", S, "V0000", ov(combo(word("VT", "maroon", size=36, y=56, stroke="orange"),
                                               lines(["HOKIES"], y=108, size=13, fill="maroon", family=BLOCK)),
                                         "a maroon-and-orange VT over \"HOKIES\"")),
    ("Wake Forest University", "", S, "F0000", ov(combo((rect(32, 44, 28, 20, "#1a1a1a") + rect(26, 62, 40, 4, "#1a1a1a") +
                                                         circle(46, 80, 14, "#f4f4f4", stroke="#1a1a1a", sw=1.6), ""),
                                                        lines(["WAKE FOREST"], y=112, size=9, fill="black", family=SERIF)),
                                                  "a Demon Deacon in a top hat over \"WAKE FOREST\"")),
    ("Western Carolina University", "", S, "C0000", ov(word("WCU", "purple", size=24, stroke="old gold"),
                                                       "\"WCU\" in purple and gold under a catamount's head")),
    ("Winston-Salem State University", "WS", R, "0000", ov(combo(circle(46, 66, 16, "#d02a2a"), word("WSSU", "red", size=18, y=92, family=BLOCK)),
                                                           "a red ram's head over \"WSSU\"")),
    # ---------------------------------------------------------------- military
    ("82nd Airborne", "AA", R, "0000", ov(seal("dark green", "white", "AA", tc="red", r=26), "the red-white-and-blue AA patch inside a green wreath")),
    ("Afghanistan Veteran", "AV", R, "0000", service_ribbon("AFGHANISTAN", ["green", "black", "white", "red", "white", "green", "black",
                                                                            "white", "red", "white", "black", "green"], fill="red")),
    ("Air Medal Recipient", "AM", R, "0000", medal(["navy", "orange", "orange", "navy"], "compass", caption=["AIR MEDAL"],
                                                   phrase="the Air Medal, a gold compass rose on a blue and orange ribbon, over \"AIR MEDAL\"")),
    ("Bronze Star Medal Recipient", "BS", R, "0000", medal(["red", "white", "royal blue", "white", "red"], "star", "#b07a3a",
                                                           caption=["BRONZE STAR"],
                                                           phrase="a bronze star on a red, white and blue ribbon over \"BRONZE STAR\"")),
    ("Bronze Star Combat Valor", "", S, "0000V", medal(["red", "white", "royal blue", "white", "red"], "star", "#b07a3a",
                                                       caption=["WITH COMBAT V"],
                                                       phrase="a bronze star on its ribbon between \"BRONZE STAR\" and \"WITH COMBAT V\""),
     dict(serial_x=180, over=vstack(280, 58, "VALOR", 13, INK, family=SERIF))),
    ("Congressional Medal of Honor", "", S, "00", ov(combo(word("MEDAL|OF|HONOR", "navy", size=17, y=50, family=CONDENSED, x=40),
                                                           (g(medal(["light blue"], "star", "gold")[0], 58, 0), "")),
                                                     "\"MEDAL OF HONOR\" in blue beside the medal on its light blue ribbon"),
     dict(serial_x=244)),
    ("U.S. Army Special Forces", "UA", L, "0000", ov(combo(shield("black", "silver", cy=48), (line(24, 54, 68, 104, "#c8c8cc", 3) +
                                                                                            line(68, 54, 24, 104, "#c8c8cc", 3), "")),
                                                     "the black Special Forces crest with crossed arrows and \"DE OPPRESSO LIBER\""),
     dict(serial_x=214)),
    ("Desert Storm Veteran", "GV", R, "0000", medal(["tan", "black", "white", "red", "white", "green", "black", "tan"], "disc",
                                                    phrase="the Southwest Asia Service Medal, a gold disc on a tan, green, black and red ribbon")),
    ("Disabled Veteran", "DV", R, "0000", combo(wheelchair(), (vstack(70, 54, "DISABLED", 6.6, INK, gap=1.0), ""),
                                                (vstack(80, 54, "VETERAN", 6.6, INK, gap=1.14), ""))),
    ("Distinguished Flying Cross Medal", "FC", R, "0000", medal(["royal blue", "white", "red", "white", "royal blue"], "flying", "#b07a3a",
                                                                caption=["DISTINGUISHED", "FLYING CROSS"],
                                                                phrase="the Distinguished Flying Cross on its blue, white and red ribbon over "
                                                                       "\"DISTINGUISHED FLYING CROSS\"")),
    ("Distinguished Service Cross", "DC", R, "0000", ov(combo(medal(["royal blue", "white", "red", "white", "royal blue"], "cross", "#b07a3a",
                                                                    top=44)),
                                                        "the Distinguished Service Cross on its ribbon beside \"DISTINGUISHED SERVICE CROSS\""),
     dict(extra=lines(["DISTINGUISHED", "SERVICE", "CROSS"], x=88, y=62, size=7, fill=INK, lh=1.5))),
    ("Ex-Prisoner of War", "", S, "POW0000", combo((vstack(12, 52, "PRISONER", 8, INK, gap=1.0), "\"PRISONER OF WAR\" printed upright at "
                                                    "the left of a POW serial"), (vstack(24, 52, "OF WAR", 8, INK, gap=1.2), "")),
     dict(serial_x=172)),
    ("Gold Star Lapel Button", "GS", R, "0000", ov(combo(seal("old gold", "#7a5aa0", "", r=24, cy=72), (star(46, 72, 10, "#d9a62a"), ""),
                                                         lines(["Gold Star"], y=112, size=14, fill="old gold", family=OLDSERIF)),
                                                   "a gold star on a purple disc inside a gold laurel wreath over \"Gold Star\"")),
    ("Iraq Veteran", "IV", R, "0000", service_ribbon("IRAQ", ["red", "white", "black", "green", "black", "white", "red"], fill="red")),
    ("Korean Conflict Veteran", "KV", R, "0000", service_ribbon("KOREAN", ["light blue", "white", "light blue", "white", "light blue"],
                                                               fill="red")),
    ("Legion of Merit Medal", "LM", R, "0000", medal(["#8a1a4a"], "legion", caption=["LEGION", "OF MERIT"], cap_fill="navy",
                                                     phrase="the Legion of Merit, a white star cross on a crimson ribbon, over \"LEGION OF MERIT\"")),
    ("Legion of Valor", "", S, "0000", ov(combo(shield("royal blue", "white", cy=52), (rect(26, 72, 6, 30, RED) + rect(38, 72, 6, 34, RED) +
                                                                                     rect(50, 72, 6, 34, RED) + rect(62, 72, 6, 30, RED), "")),
                                          "a stars-and-stripes shield with eagle wings beside \"LEGION OF VALOR\""),
     dict(serial_x=226, extra=lines(["LEGION", "OF", "VALOR"], x=114, y=62, size=12, fill=INK, lh=1.25, family=CONDENSED))),
    ("Partially Disabled Veteran", "PD", L, "0000", wheelchair(),
     dict(serial_x=230, over=vstack(156, 56, "VETERAN", 7, INK, gap=1.1))),
    ("Pearl Harbor Survivor", "", S, "0000", ov(combo(seal("royal blue", "white", "", r=26, cy=78), eagle("royal blue")),
                                               "a round blue Pearl Harbor Survivors seal with an eagle, beside \"PEARL HARBOR SURVIVOR\""),
     dict(serial_x=228, extra=lines(["PEARL", "HARBOR", "SURVIVOR"], x=110, y=64, size=10, fill=INK, lh=1.5, family=CONDENSED))),
    ("Purple Heart Recipient", "PH", L, "0000", ov(medal(["purple", "white", "purple"], "heart", "gold"),
                                                   "the Purple Heart medal at the left, \"PH\" stacked in front of the serial and \"PURPLE HEART "
                                                   "VETERAN · COMBAT WOUNDED\" at the right"),
     dict(serial_x=184, over=lines(["PURPLE", "HEART", "VETERAN", "• • •", "COMBAT", "WOUNDED"], x=272, y=52, size=6.4, fill=INK, lh=1.45))),
    ("Silver Star Disabled Veteran", "SD", L, "0000", ov(combo(wheelchair(), (star(46, 104, 7, "#b4b8bc"), "")),
                                                         "the wheelchair symbol under a red, white and blue ribbon, with \"Silver Star\" below"),
     dict(serial_x=222)),
    ("Silver Star Medal", "SS", R, "0000", medal(["royal blue", "white", "red", "white", "royal blue"], "star", "silver",
                                                 caption=["SILVER STAR", "FOR GALLANTRY"],
                                                 phrase="the Silver Star on its ribbon over \"SILVER STAR FOR GALLANTRY\"")),
    ("Air Force Veteran", "VF", R, "0000", military_seal(caption=("US AIR FORCE", "VETERAN"))),
    ("Army Veteran", "VA", R, "0000", military_seal(caption=("US ARMY", "VETERAN"), centre="star")),
    ("Coast Guard Veteran", "VC", R, "0000", military_seal(caption=("US COAST GUARD", "VETERAN"), centre="anchor")),
    ("Marine Corps Veteran", "VM", R, "0000", military_seal(caption=("SEMPER FIDELIS", "VETERAN"), centre="globe",
                                                            phrase="a blue-grey Marine Corps seal ringed with \"SEMPER FIDELIS\" and \"VETERAN\"")),
    ("Navy Veteran", "VN", R, "0000", military_seal(caption=("US NAVY", "VETERAN"), centre="anchor")),
    ("Vietnam Veteran", "VV", R, "0000", service_ribbon("VIETNAM", ["yellow", "green", "yellow", "red", "yellow", "red", "yellow", "red",
                                                                    "yellow", "green", "yellow"], fill="red")),
    ("War on Terror Veteran", "WT", R, "0000", service_ribbon("WAR ON TERROR", ["light blue", "white", "royal blue", "red", "gold", "red",
                                                                                "royal blue", "white", "light blue"], fill="red")),
    ("World War II Veteran", "WV", R, "0000", ov(combo(word("WW II|VETERAN", "navy", size=16, y=48, family=CONDENSED),
                                                       (rect(12, 92, 72, 14, "#d02a2a") + rect(12, 92, 8, 14, "#1f7a3a") + rect(76, 92, 8, 14, "#1f7a3a") +
                                                        rect(28, 92, 4, 14, "#1f3aa8") + rect(60, 92, 4, 14, "#1f3aa8"), "")),
                                                 "\"WW II VETERAN\" in blue over a campaign ribbon")),
    ("Air Force Reserve", "", S, "000", military_seal(caption=(), r=24, cy=78, phrase="the Air Force seal beside \"AF\" over \"AIR FORCE RESERVE\""),
     dict(serial_x=230, extra=word("AF", "navy", size=28, y=62, x=158, family=SANS)[0] +
          lines(["AIR FORCE", "RESERVE"], x=158, y=96, size=7, fill="navy"))),
    ("Army Reserve", "", S, "000", military_seal(caption=(), r=24, cy=78, centre="star", phrase="the Army seal beside \"AR\" over \"ARMY RESERVE\""),
     dict(serial_x=230, extra=word("AR", "navy", size=28, y=62, x=158, family=SANS)[0] + lines(["ARMY", "RESERVE"], x=158, y=96, size=7, fill="navy"))),
    ("Coast Guard Auxiliary", "CG", L, "0-000", ov(word("COAST|GUARD|AUXILIARY", "navy", size=8.4, y=60, family=SANS, lh=1.9),
                                                    "\"COAST GUARD AUXILIARY\" in blue at the left"), dict(serial_x=222)),
    ("Coast Guard Reserve", "", S, "000", military_seal(caption=(), r=24, cy=78, centre="anchor",
                                                        phrase="the Coast Guard seal beside \"CG\" over \"COAST GUARD RESERVE\""),
     dict(serial_x=230, extra=word("CG", "navy", size=28, y=62, x=158, family=SANS)[0] +
          lines(["COAST GUARD", "RESERVE"], x=158, y=96, size=7, fill="navy"))),
    ("Marine Corps League", "AF", R, "0000", ov(combo(seal("black", "red", "", r=26), (circle(46, 78, 9, "#d9a62a"), "")),
                                                "the Marine Corps League's round black-and-red seal")),
    ("Marine Corps Reserve", "", S, "000", military_seal(caption=(), r=24, cy=78, centre="globe",
                                                         phrase="the Marine Corps seal beside \"MC\" over \"MARINE CORPS RESERVE\""),
     dict(serial_x=230, extra=word("MC", "navy", size=28, y=62, x=158, family=SANS)[0] +
          lines(["MARINE CORPS", "RESERVE"], x=158, y=96, size=6.4, fill="navy"))),
    ("Naval Reserve", "", S, "000", military_seal(caption=(), r=24, cy=78, centre="anchor", phrase="the Navy seal beside \"NR\" over \"NAVAL RESERVE\""),
     dict(serial_x=230, extra=word("NR", "navy", size=28, y=62, x=158, family=SANS)[0] + lines(["NAVAL", "RESERVE"], x=158, y=96, size=7, fill="navy"))),
    ("Retired Air Force", "", S, "0000", military_seal(caption=("US AIR FORCE", "RETIRED"))),
    ("Retired Army", "", S, "0000", military_seal(caption=("US ARMY", "RETIRED"), centre="star")),
    ("Retired Coast Guard", "", S, "0000", military_seal(caption=("US COAST GUARD", "RETIRED"), centre="anchor")),
    ("Retired Marine Corps", "", S, "0000", military_seal(caption=("SEMPER FIDELIS", "RETIRED"), centre="globe",
                                                         phrase="a blue-grey Marine Corps seal ringed with \"SEMPER FIDELIS\" and \"RETIRED\"")),
    ("Retired National Guard", "", S, "0000", ov((minuteman(), ""), "a Minuteman beside \"NC\" over \"NATIONAL GUARD RETIRED\""),
     dict(serial_x=228, extra=word("NC", "navy", size=34, y=50, x=124, family=SANS)[0] +
          lines(["NATIONAL", "GUARD", "RETIRED"], x=124, y=94, size=7.6, fill="navy"))),
    ("Unassigned National Guard", "NG", R, "0000", ov(combo((g(minuteman(), 18, 0), ""),
                                                           lines(["National", "Guard"], x=30, y=74, size=9, fill="navy", family=SERIF)),
                                                     "a Minuteman beside \"National Guard\"")),
    ("Retired Navy", "", S, "0000", military_seal(caption=("US NAVY", "RETIRED"), centre="anchor")),
    ("U.S. Navy Submarine Veteran", "SV", R, "0000", ov((ellipse(46, 78, 38, 22, "#1f3a8a") + ellipse(46, 78, 31, 16, "#f4f6fa") +
                                                         nc_map(16, 70, 60, "#2a6a3a") +
                                                         path("M22 76 C28 70 62 70 68 76 C62 80 28 80 22 76 Z M40 70 L44 64 L50 64 L50 70 Z", "#3a3e44"),
                                                         ""),
                                                        "an oval \"UNITED STATES NAVY SUBMARINE VETERAN\" badge with a submarine over the "
                                                        "map of North Carolina")),
    ("Veterans of Foreign Wars", "FW", R, "0000", ov(medal(["red"], "cross", "#d9d9dc"), "the VFW's red, white and blue cross badge")),
    ("U.S. Air Force Academy", "ZZ", R, "0000", ov(combo(shield("navy", "silver", cy=60), eagle("#5a5a60")),
                                                   "an eagle over the Academy's shield in a ring of stars")),
    ("U.S. Coast Guard Academy", "CG", L, "0000", ov(seal("navy", "white", "", r=26), "the Coast Guard Academy's round navy seal"),
     dict(serial_x=214)),
    ("U.S. Merchant Marine Academy", "KP", L, "0000", ov(seal("navy", "gold", "", r=26), "the Merchant Marine Academy's round navy and gold seal "
                                                                                       "marked \"KINGS POINT\""), dict(serial_x=214)),
    ("U.S. Military Academy", "WP", R, "0000", ov(combo(shield("royal blue", "white", cy=58), eagle("#1a1a1a")),
                                                  "West Point's crest: an eagle over a helmet and a red, white and blue shield")),
    ("U.S. Naval Academy", "NA", L, "0000", ov(shield("navy", "gold", cy=50), "the Naval Academy's navy and gold crest"), dict(serial_x=214)),
    # ---------------------------------------------------------------- special interest on the First in Flight base
    ("Alpha Kappa Alpha Sorority", "KA", R, "0000", ov(combo(greek("ΑΚΑ", "green", "white", cy=48, edge="green"),
                                                             lines(["19", "08"], x=20, y=50, size=10, fill="green")),
                                                       "a green ivy shield marked 1908 in green and pink")),
    ("ALS Research", "LG", R, "0000", ov(combo((circle(46, 78, 30, "#a8102a"), ""),
                                               word("CURE|ALS", "white", size=18, family=CONDENSED)), "a red baseball marked \"CURE ALS\"")),
    ("Autism Society of North Carolina", "AS", R, "0000", ov(combo((nc_map(8, 56, 78, "#3ab83a"), ""),
                                                                   lines(["Autism Society", "of North Carolina"], y=100, size=8, fill="black")),
                                                             "a green map of North Carolina over \"Autism Society of North Carolina\"")),
    ("Carolinas Golf Association", "CG", R, "0000", ov(seal("dark green", "light blue", "", r=26), "the round green Carolinas Golf Association seal "
                                                                                                    "with a golfer")),
    ("Delta Sigma Theta Sorority", "DS", R, "0000", ov(greek("ΔΣΘ", "crimson", "white", cy=48), "a crimson crest with an elephant and \"ΔΣΘ\"")),
    ("Durham Bulls", "DB", L, "0000", ov(combo(word("D", "royal blue", size=50, y=60, family=SERIF),
                                               (path("M20 88 C24 74 40 70 54 76 L58 70 L62 78 C60 90 46 96 32 94 Z", "#3a2214"), "")),
                                         "a bull charging through a blue D"), dict(serial_x=214)),
    ("Eagle Scout", "ES", R, "0000", ov(combo(medal(["red", "white", "royal blue"], "disc", "silver", top=46),
                                              (path("M30 92 C38 84 44 86 46 90 C48 86 54 84 62 92 C54 92 50 96 46 100 C42 96 38 92 30 92 Z",
                                                    "#8a8e92"), "")),
                                        "a silver eagle hanging from a red, white and blue ribbon")),
    ("Eastern Band of Cherokee Indians", "EB", R, "0000", ov(seal("#3a6a2a", "#e8c84a", "", r=28, cy=78),
                                                             "the round Eastern Band of Cherokee Indians seal in green, red and gold")),
    ("Order of the Eastern Star", "ES", L, "0000", ov(combo(star(46, 82, 28, "#f2c230", inner=.5, rot=90),
                                                            lines(["OESPHA"], y=52, size=8, fill="royal blue")),
                                                      "the five-coloured Eastern Star under \"OESPHA\""), dict(serial_x=214)),
    ("Firefighter", "VF", L, "0000", word("FIRE|FIGHTER", "navy", size=18, x=42, family=CONDENSED), dict(serial_x=216)),
    ("Firefighter Rescue Squad", "RF", L, "0000", word("FIRE|FIGHTER|RESCUE|SQUAD", "navy", size=13, x=40, family=SANS, lh=1.0),
     dict(serial_x=216)),
    ("Fraternal Order of Police", "FP", R, "0000", ov(combo(star(46, 80, 30, "#1f3aa8", inner=.55), (circle(46, 80, 14, "#d9a62a"), "")),
                                                      "the Fraternal Order of Police's blue and gold star")),
    ("Harley Owners Group", "HG", R, "0000", ov(combo(eagle("#4a3222"), shield("#4a3222", "#f26a1e", "HOG", cy=66)),
                                                "an eagle over a brown and orange shield marked \"H.O.G.\"")),
    ("Historic Lighthouse", "", S, "0000H", ov(combo((rect(20, 54, 10, 56, "#1a1a1a") + "".join(rect(20, 60 + i * 12, 10, 6, "#ffffff")
                                                                                                for i in range(4)) +
                                                      rect(18, 48, 14, 6, "#1a1a1a"), ""),
                                                     (lines(["GUARDIAN", "OF THE", "GRAVEYARD", "OF THE", "ATLANTIC"], x=62, y=56, size=7.2,
                                                            fill="black", family=SERIF), "")),
                                               "a black-and-white lighthouse beside \"GUARDIAN OF THE GRAVEYARD OF THE ATLANTIC\"")),
    ("HOMES4NC", "RE", R, "0000", ov(combo(word("HOMES 4 NC", "royal blue", size=12, y=80, family=SERIF),
                                           ("".join(g(sh.child("#f2c230"), 14 + i * 16, 50, .6) for i in range(4)), "")),
                                     "\"HOMES 4 NC\" with a row of small figures, in blue and gold")),
    ("International Association of Fire Fighters", "PF", R, "0000", ov(combo((g(sh.maltese_cross("#d02a2a", "#ffffff"), 18, 50, 1.0), ""),
                                                                       word("IAFF", "black", size=11, y=74, family=SANS)),
                                                                 "a red fire-service cross marked \"IAFF\"")),
    ("Juvenile Diabetes Research Foundation", "JD", R, "0000", ov(combo((path("M30 52 C46 44 60 52 56 66 C66 70 62 88 48 86 C36 86 30 76 36 68 "
                                                                              "C26 66 24 56 30 52 Z", "#d02a2a"), ""),
                                                                        word("JDRF", "royal blue", size=20, y=98, family=SANS)),
                                                                  "a red figure over \"JDRF\" in blue")),
    ("Kick Cancer for Kids", "KC", R, "0000", ov(combo(("".join(g(sh.ribbon_loop(c), 10 + i * 12, 46, .2) for i, c in
                                                                enumerate(("#f2c230", "#3ab8e8", "#f26a1e", "#3ab83a"))), ""),
                                                       word("KICK CANCER|FOR KIDS", "royal blue", size=11, y=98, family=CONDENSED)),
                                                 "a bunch of coloured awareness ribbons over \"KICK CANCER FOR KIDS\"")),
    ("Litter Prevention", "LP", R, "0000", ov(combo((circle(46, 78, 30, "#ffffff", stroke="#d02a2a", sw=6) + line(26, 58, 66, 98, "#d02a2a", 6), ""),
                                                    word("Litter", "black", size=18, family=SANS)),
                                              "\"Litter\" behind a red no-symbol")),
    ("NC Maritime Museum", "MM", R, "0000", ov(combo(seal("navy", "#f2d23a", "", r=30), (path("M24 84 C34 70 56 66 70 74 L60 80 C48 76 36 80 30 88 Z",
                                                                                               "#5a8ab8"), "")),
                                               "a dolphin on a gold sun ringed with \"PROTECT WILD DOLPHINS\"")),
    ("NC Master Gardener", "MG", L, "0000", ov(combo((path("M20 60 L46 60 L46 86 L20 86 Z M46 66 L64 54", "#7a8088", stroke="#4a4e52", sw=2), ""),
                                                     (lines(["Extension", "Master", "Gardener"], x=72, y=62, size=8, fill="maroon", family=SERIF), "")),
                                               "a watering can beside \"Extension Master Gardener\""), dict(serial_x=216)),
    ("Mountains-to-Sea Trail", "HK", R, "0000", ov(combo((rect(14, 46, 64, 64, "#7a4a22", rx=4) + rect(14, 46, 64, 16, "#1f7a3a", rx=4), ""),
                                                         (lines(["MOUNTAINS-TO-", "SEA TRAIL"], y=53, size=6.4, fill="white"), ""),
                                                         word("MST", "white", size=18, y=94, family=SANS)),
                                                   "a brown trail sign with green \"MOUNTAINS-TO-SEA TRAIL\" and \"MST\"")),
    ("National Multiple Sclerosis Society", "MS", L, "0000", ov(combo(word("MS", "orange", size=30, y=54, family=SANS),
                                                                      (lines(["National", "Multiple Sclerosis", "Society"], y=88, size=6.4,
                                                                             fill="black"), "")),
                                                                "an orange \"MS\" over \"National Multiple Sclerosis Society\""),
     dict(serial_x=216)),
    ("National Rifle Association", "RA", R, "0000", ov(combo(seal("#d02a2a", "#d02a2a", "", r=30), eagle("#1a1a1a")),
                                                        "the NRA's round red seal with an eagle")),
    ("Native American", "AI", L, "0000", ov(combo((circle(46, 74, 22, "#ffffff", stroke="#1a1a1a", sw=2) +
                                                   "".join(line(46, 74, 46 + 20 * math.cos(math.radians(a)), 74 + 20 * math.sin(math.radians(a)),
                                                                "#1a1a1a", 3) for a in range(200, 345, 20)), ""),
                                                  (lines(["American Indians"], y=108, size=6.4, fill="black"), "")),
                                            "a feather headdress over \"American Indians\""), dict(serial_x=216)),
    ("Nurses", "", S, "N0000", ov(combo(seal("navy", "white", "", r=28), word("First|in|Nursing", "red", size=11, family=SERIF)),
                                  "a round navy seal with \"First in Nursing\" and \"100 YEARS OF NURSING IN NC\"")),
    ("Olympic Spirit", "", S, "0000G", ov(combo(word("USA", "red", size=24, y=52, family=SANS),
                                                ("".join(circle(20 + i * 13, 88 + (i % 2) * 7, 7, "none", stroke=c, sw=2)
                                                         for i, c in enumerate(("#1f5ab8", "#f2c230", "#1a1a1a", "#1f7a3a", "#d02a2a"))), "")),
                                          "\"USA\" in red over five interlocking rings")),
    ("Omega Psi Phi Fraternity", "", S, "0000Q", ov(combo(seal("#4b2a84", "#d9a62a", "ΩΨΦ", r=26), (line(18, 50, 74, 106, "#1a1a1a", 2) +
                                                                                                   line(74, 50, 18, 106, "#1a1a1a", 2), "")),
                                                    "a purple and gold shield on crossed swords")),
    ("Phi Beta Sigma Fraternity", "SI", R, "0000", ov(combo(greek("", "royal blue", "white", cy=52), (vstack(16, 56, "ΦΒΣ", 14, "royal blue", family=SERIF), "")),
                                                      "\"ΦΒΣ\" stacked beside a blue and white crest")),
    ("Piedmont Airlines", "PA", R, "0000", ov(combo((path("M18 92 L64 50 L56 76 L80 76 L72 84 L48 84 Z", "#1f5ab8"), ""),
                                                    word("PIEDMONT", "red", size=11, y=104, family=SANS)),
                                              "a blue speed-wing over \"PIEDMONT\" in red")),
    ("Pilot Mountain State Park", "GG", R, "0000", ov(combo(seal("navy", "#7a5aa0", "", r=30), (path("M30 90 L36 68 L56 66 L62 90 Z", "#3a2a1a"), "")),
                                                      "a round seal of Pilot Mountain's knob at dusk, ringed with \"PILOT MOUNTAIN NATIONAL LANDMARK\""),
     dict(serial_x=190)),
    ("Rescue Squad", "RS", L, "0000", word("RESCUE|SQUAD", "navy", size=17, x=42, family=CONDENSED), dict(serial_x=216)),
    ("Retired Highway Patrol", "HP", R, "0000", ov(seal("navy", "#d9a62a", "", r=26), "the Highway Patrol's round navy and gold seal marked "
                                                                                       "\"SHP - RETIRED\"")),
    ("Retired Law Enforcement Officer", "LE", R, "0000", ov(combo(shield("navy", "gold", cy=48), (star(46, 80, 12, "#d9a62a"), "")),
                                                             "a gold police badge in a ring marked \"Retired Law Enforcement Officer\"")),
    ("Ronald McDonald House", "RH", R, "0000", ov(combo((poly([(20, 74), (46, 50), (72, 74)], "#d02a2a") + rect(24, 74, 44, 34, "#ffffff",
                                                                                                         stroke="#d02a2a", sw=2), ""),
                                                        (path("M46 50 C40 40 30 46 38 54 L46 60 L54 54 C62 46 52 40 46 50 Z", "#d02a2a"), "")),
                                                  "a red-roofed house with a heart above it")),
    ("Save the Honey Bee", "HB", R, "0000", ov(combo((poly([(46, 52), (68, 64), (68, 90), (46, 102), (24, 90), (24, 64)], "#f2c230",
                                                           stroke="#5a3a14", sw=2), ""), (g(sh.bee(), 28, 66, 1.2), ""),
                                                     lines(["HONEY BEE"], y=116, size=9, fill="maroon")),
                                               "a honeybee on a gold hexagon ringed with \"SAVE THE\" and \"HONEY BEE\"")),
    ("SCUBA", "DI", R, "0000", ov(combo((rect(12, 48, 68, 52, "#d02a2a") + poly([(12, 48), (22, 48), (80, 92), (80, 100), (70, 100), (12, 56)],
                                                                                  "#ffffff"), ""),
                                        word("SCUBA", "navy", size=18, y=106, family=SERIF)),
                                  "the red dive flag with its white diagonal over \"SCUBA\"")),
    ("Shag Dancing", "SG", L, "0000", ov(combo((path("M22 82 C30 74 44 74 52 80 L64 82 C66 90 60 94 50 92 L24 90 Z", "#7a2a14") +
                                                path("M30 92 C38 84 50 86 58 90 L68 92 C68 100 62 102 54 100 L32 98 Z", "#9a3a1a"), ""),
                                               (lines(["I'd Rather Be"], y=56, size=8, fill="maroon", family=SCRIPT), ""),
                                               (lines(["SHAGGIN'"], y=114, size=8, fill="maroon", family=SERIF), "")),
                                         "a pair of loafers between \"I'd Rather Be\" and \"SHAGGIN'\""), dict(serial_x=216)),
    ("Share the Road", "SR", R, "0000", ov(combo((poly([(46, 46), (74, 74), (46, 102), (18, 74)], "#f2d23a", stroke="#1a1a1a", sw=2) +
                                                  circle(36, 80, 6, "none", stroke="#1a1a1a", sw=2) + circle(56, 80, 6, "none", stroke="#1a1a1a", sw=2) +
                                                  path("M36 80 L44 70 L56 80 M44 70 L50 70", "none", stroke="#1a1a1a", sw=2), ""),
                                                 (rect(26, 104, 40, 14, "#f2d23a", stroke="#1a1a1a", sw=1) +
                                                  lines(["SHARE", "THE ROAD"], y=110, size=5.6, fill="black"), "")),
                                           "a yellow bicycle warning sign over a \"SHARE THE ROAD\" sign")),
    ("Square Dance Club", "SD", R, "0000", ov(combo((g(sh.paper_dolls("#1a3a6a"), 6, 58, .7), ""),
                                                    (lines(["Western", "Square", "Dancer"], x=60, y=74, size=9, fill="red", family=SERIF), "")),
                                              "a square-dancing couple beside \"Western Square Dancer\" in red")),
    ("Support Soccer", "FB", R, "0000", ov(combo((rect(14, 46, 64, 64, "#1f7a3a") + circle(46, 74, 18, "#ffffff", stroke="#1a1a1a", sw=1.6) +
                                                  poly([(46, 66), (54, 72), (51, 81), (41, 81), (38, 72)], "#1a1a1a"), ""),
                                                 (lines(["SOCCER"], y=104, size=10, fill="white"), "")),
                                           "a soccer ball in a green net over \"Support SOCCER\"")),
    ("The V Foundation", "JV", R, "0000", ov(combo((path("M24 68 C30 56 34 70 40 78 C48 60 60 52 74 50", "none", stroke="#1f8acb", sw=4, cap="round"), ""),
                                                   word("V FOUNDATION", "navy", size=10, y=96, family=SERIF),
                                                   (lines(["Victory Over Cancer"], y=110, size=6, fill="red", family=SCRIPT), "")),
                                             "a blue swoosh V over \"V FOUNDATION\" and \"Victory Over Cancer\"")),
    ("Tobacco Heritage", "TH", R, "0000", ov(combo((path("M46 46 C64 56 66 86 46 108 C26 86 28 56 46 46 Z", "#c8962a", stroke="#6a4422", sw=1.4) +
                                                    line(46, 50, 46, 106, "#6a4422", 1.4), ""),
                                                   (path("M16 70 L32 64 L34 70 Z", "#1a1a1a") + path("M64 82 L80 78 L80 84 Z", "#1a1a1a"), "")),
                                             "a golden tobacco leaf on a stick")),
    ("Watermelon", "WM", R, "0000", ov((path("M14 66 L76 66 C76 92 62 108 46 108 C30 108 14 92 14 66 Z", "#1f7a3a") +
                                        path("M18 66 L72 66 C72 88 60 102 46 102 C32 102 18 88 18 66 Z", "#e8384a") +
                                        "".join(ellipse(26 + (i % 5) * 10, 74 + (i // 5) * 10, 1.4, 2.4, "#1a1a1a") for i in range(10)), ""),
                                       "a red watermelon wedge with black seeds")),
    ("Wrightsville Beach", "WB", R, "0000", ov(seal("#d02a2a", "white", "", r=28), "the round Town of Wrightsville Beach seal with a lifeguard "
                                                                                    "stand and the sea")),
    ("Zeta Phi Beta Sorority", "ZP", R, "0000", ov(seal("royal blue", "royal blue", "ΖΦΒ", r=24, caption=()),
                                                   "a royal blue Zeta Phi Beta crest marked \"ZΦB\"")),
    ("NC Zoological Society", "ZS", R, "0000", ov(combo((path("M18 110 L20 72 C20 56 30 48 40 50 L46 44 L50 54 C58 58 60 70 54 78 L54 110 Z",
                                                              "#f4f4f4", stroke="#1a1a1a", sw=1.4) +
                                                         "".join(line(22 + i * 6, 60 + i * 3, 30 + i * 6, 108, "#1a1a1a", 2.6) for i in range(5)), ""),
                                                        (lines(["Support", "the NC", "ZOO"], x=70, y=56, size=8, fill="navy", family=SANS), "")),
                                                  "a zebra beside \"Support the NC ZOO\"")),
]


PLACE = {"R": "stacked at the right", "L": "stacked in front of the number"}


def describe(design, letters, layout, serial, emblem, kw=None):
    """The look half of the plate's description, from the same table that draws it."""
    if layout == "S":
        if serial.isdigit():
            lt = "no letters with the number"
        else:
            lt = f"a sample number {serial}"
    else:
        lt = f"\"{letters}\" {PLACE[layout]}"
    return (f"{emblem[1][0].upper() + emblem[1][1:]} at the left of the red and blue First in Flight base, with the Wright Flyer and sea "
            f"grass behind a hollow blue serial and NORTH CAROLINA in red along the bottom, and {lt}.")


def _register(design, letters, layout, serial, emblem, kw=None):
    kw = kw or {}

    def draw(k):
        fif(k, emblem[0], letters, layout, serial, **kw)
    drawn(NC, design)(draw)


for _row in PLATES:
    _register(*_row)

_ = (ellipse, poly, rect)
