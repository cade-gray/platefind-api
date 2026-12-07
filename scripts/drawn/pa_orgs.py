"""Pennsylvania's special organization plates, drawn against PennDOT's plate
catalog (pa.gov/services/dmv/apply-for-specialty-registration-plates).

Every one is on the 2025 Liberty Bell base from pa.py: cream face, faint
Liberty Bell, PENNSYLVANIA in red, the organization's emblem in a square at
the left, two stacked plate letters on one side of a navy number, and the
organization's name in red along the bottom. What changes is the emblem,
the letters and their side, and the bottom line, so the plates are a table
(ORGS) and the emblems are helpers.

Organization marks are never traced. Each emblem helper draws a generic
shape in the mark's colours (a fire-service cross, a seal ring, a shield
with initials, an animal) and returns a short phrase saying what the real
plate shows, used for the plate's description."""

import math

from kit import BRUSH, CONDENSED, SANS, SCRIPT, SERIF, circle, drawn, ellipse, g, line, path, poly, rect, star, text
import shapes as sh
from pa import band_base, bell_base

PA = "Pennsylvania"

COLOURS = {
    "red": "#c8202e", "maroon": "#7a1a2a", "crimson": "#a41e34", "orange": "#e8762a", "gold": "#d4a43a",
    "yellow": "#f2c230", "green": "#2a7a3a", "dark green": "#1f4a2a", "teal": "#1f8a8a", "light blue": "#5ab0e0",
    "blue": "#2a5ab8", "royal blue": "#2a3aa8", "navy": "#1c2a5a", "purple": "#5a2a8a", "pink": "#e85a9a",
    "black": "#1c1c1c", "grey": "#8a8e92", "silver": "#b8bcc0", "white": "#ffffff", "brown": "#6a4a2a",
    "tan": "#c8a878", "cream": "#f4ecd0",
}


def C(name):
    return COLOURS.get(name, name)


def _two(a, b):
    return a if a == b else f"{a}-and-{b}"


def _label(label, size, fill, cx=44, cy=82, family=SANS, weight="800"):
    if not label:
        return ""
    size = min(size, 54 / max(1, len(label)) * 1.7)
    return text(cx, cy + size * .35, label, size, fill, weight, family)


def _q(label):
    return f" marked \"{label}\"" if label else ""


# ------------------------------------------------------------------ emblem helpers: each returns (svg, phrase)

def fire(c1="red", c2="gold", label=""):
    """A fire-service cross."""
    arm = "M-7 -10 L-13 -30 L13 -30 L7 -10 Z"
    cross_ = "".join(path(arm, C(c1), stroke="#1c1c1c", sw=.8).replace("/>", f' transform="translate(44 82) rotate({r})"/>')
                     for r in (0, 90, 180, 270))
    body = cross_ + circle(44, 82, 14, C(c2), stroke="#1c1c1c", sw=.8) + _label(label, 13, C(c1) if c2 != c1 else "#1c1c1c")
    return body, f"a {_two(c1, c2)} fire-service cross{_q(label)}"


def seal(ring="navy", field="white", label=""):
    """A round seal: coloured ring, field, initials or a date in the middle."""
    tc = "#ffffff" if field in ("navy", "black", "red", "maroon", "blue", "royal blue", "green", "dark green", "purple",
                                "crimson", "brown") else C(ring)
    body = (circle(44, 82, 30, C(ring)) + circle(44, 82, 22, C(field)) + circle(44, 82, 26, "none", stroke="#ffffff", sw=.8) +
            "".join(circle(44 + 26 * math.cos(math.radians(a)), 82 + 26 * math.sin(math.radians(a)), .8, "#ffffff")
                    for a in range(0, 360, 20)) + (_label(label, 14, tc) or star(44, 82, 11, C(ring) if field != ring else "#ffffff")))
    return body, f"a round {_two(ring, field)} seal{_q(label)}"


def shield(c1="navy", c2="gold", label=""):
    """A heraldic shield with initials."""
    tc = C(c2)
    body = (path("M16 52 L72 52 L72 82 C72 100 58 110 44 116 C30 110 16 100 16 82 Z", C(c1), stroke=C(c2), sw=2.4) +
            _label(label, 22, tc, cy=80, family=SERIF, weight="900"))
    return body, f"a {_two(c1, c2)} shield{_q(label)}"


def word(label, c="navy", bg=None, family=SANS, style="block"):
    """The organization's name or initials as lettering, never its logo."""
    out = ""
    if bg:
        out += rect(12, 62, 64, 40, C(bg), rx=4)
    lines = label.split("|")
    n = len(lines)
    for i, ln in enumerate(lines):
        size = min(46 if len(ln) <= 2 else 32 if len(ln) <= 4 else 26, 60 / max(1, len(ln)) * 1.75) / (1 if n == 1 else 1.15)
        out += text(44, 84 + (i - (n - 1) / 2) * size * 1.05 + size * .1, ln, size, C(c) if not bg else "#ffffff",
                    "900" if style == "block" else "700", family)
    shown = " ".join(lines)
    return out, f"\"{shown}\" in {c} lettering" + (f" on {bg}" if bg else "")


def script(label, c="navy", ring=None):
    out = circle(44, 82, 28, C(ring)) if ring else ""
    out += text(44, 88, label, min(20, 90 / len(label) * 1.4), "#ffffff" if ring else C(c), "700", SCRIPT)
    return out, f"\"{label}\" in {c} script" + (f" on a {ring} oval" if ring else "")


def greek(label, c1="red", c2="white"):
    """A plain crest with Greek letters, for fraternities and sororities."""
    body = (path("M18 54 L70 54 L70 82 C70 98 56 108 44 114 C32 108 18 98 18 82 Z", C(c1), stroke=C("gold"), sw=2) +
            text(44, 92, label, 20, C(c2), "700", SERIF))
    return body, f"a {_two(c1, c2)} crest with the Greek letters {label}"


def crest(c1="red", c2="gold"):
    return g(sh.crest(C(c1), C(c2)), 16, 52, 1.0), f"a {_two(c1, c2)} heraldic crest"


def badge(c1="navy", c2="gold"):
    return g(sh.badge_star(C(c1), C(c2)), 16, 54, 1.0), f"a {_two(c1, c2)} star badge"


def heart(c="red", wings=False):
    out = g(sh.heart(C(c)), 20, 58, .8)
    if wings:
        out += (path("M22 68 C10 60 2 62 0 58 C6 70 14 76 24 76 Z", C("silver")) +
                path("M66 68 C78 60 86 62 88 58 C82 70 74 76 64 76 Z", C("silver")))
    return out, f"a {c} heart" + (" with wings" if wings else "")


def ribbon(c="pink", puzzle=False):
    body = g(sh.ribbon_loop(C(c)), 16, 50, .36)
    if puzzle:
        body = g(sh.ribbon_loop("#2a6ac8"), 16, 50, .36) + "".join(
            sh.puzzle(30 + (i % 3) * 14, 62 + (i // 3) * 16, 4, C(cc)) for i, cc in enumerate(("red", "yellow", "blue", "green", "red", "yellow")))
        return body, "an awareness ribbon made of coloured puzzle pieces"
    return body, f"a {c} awareness ribbon"


def clover(c="green"):
    out = "".join(circle(44 + dx, 82 + dy, 14, C(c)) + text(44 + dx, 86 + dy, "H", 12, "#ffffff", "900", SANS)
                  for dx, dy in ((-13, -13), (13, -13), (-13, 13), (13, 13)))
    return out, f"a {c} four-leaf clover"


def shamrock(c="green", flags=False):
    out = "".join(circle(44 + dx, 76 + dy, 12, C(c)) for dx, dy in ((-10, 0), (10, 0), (0, -14)))
    out += path("M44 82 C46 96 50 104 56 112", "none", stroke=C(c), sw=4)
    if flags:
        out += rect(14, 98, 16, 10, C("navy")) + rect(58, 98, 6, 10, C("green")) + rect(64, 98, 6, 10, "#ffffff") + rect(70, 98, 6, 10, C("orange"))
    return out, f"a {c} shamrock" + (" between American and Irish flags" if flags else "")


def animal(kind, c=None):
    """Generic animals from shapes.py, placed in the emblem square."""
    table = {
        "teddy bear": (lambda: g(sh.teddy(C(c or "tan"), "#e8cfa0", C("purple")), 4, 40, .78)),
        "dog": (lambda: g(sh.dog_sitting(C(c or "gold"), "#a8742a"), 18, 50, 1.0)),
        "dog head": (lambda: g(sh.dog_head(C(c or "brown"), "#5a3a1a"), 20, 58, 1.0)),
        "cat": (lambda: g(sh.cat_sitting(C(c or "black")), 26, 60, 1.2)),
        "deer": (lambda: g(sh.buck(C(c or "brown"), "#d8c4a0"), 10, 48, .95)),
        "bear": (lambda: g(sh.bear(C(c or "black")), -4, 64, .9)),
        "eagle": (lambda: g(sh.eagle_head(C(c or "brown")), 12, 50, 1.0)),
        "duck": (lambda: g(sh.duck_head_outline(C(c or "green")), 14, 58, 1.0)),
        "turkey": (lambda: g(sh.turkey(), 10, 52, .95)),
        "bass": (lambda: g(sh.bass(), 0, 52, .95)),
        "trout": (lambda: g(sh.trout(), 4, 72, .3)),
        "horse": (lambda: g(sh.horse_walking(C(c or "brown")), 4, 42, .95)),
        "tiger": (lambda: g(sh.tiger_face(), 4, 42, .95)),
        "bee": (lambda: g(sh.bee(), 20, 66, 1.6)),
        "fox": (lambda: path("M14 96 C22 80 40 74 56 78 L64 66 L66 78 C74 82 76 90 72 96 C60 100 40 102 14 96 Z", C(c or "orange")) +
                path("M14 96 C4 92 2 84 10 80 C14 86 20 90 28 92 Z", C(c or "orange"))),
        "husky": (lambda: path("M20 58 L30 70 L58 70 L68 58 L70 84 C70 100 58 112 44 114 C30 112 18 100 18 84 Z", C(c or "maroon")) +
                  path("M32 78 L44 108 L56 78 C50 82 38 82 32 78 Z", "#ffffff") + circle(36, 80, 2.4, "#ffffff") + circle(52, 80, 2.4, "#ffffff")),
        "wolf": (lambda: path("M18 60 L30 72 L58 72 L70 60 L68 86 C66 102 56 112 44 114 C32 112 22 102 20 86 Z", C(c or "grey")) +
                 circle(36, 84, 2.4, "#ffffff") + circle(52, 84, 2.4, "#ffffff")),
        "greyhound": (lambda: path("M10 92 C20 80 40 78 56 82 C62 76 70 74 76 78 L70 82 C64 86 62 94 56 98 L50 112 L46 110 "
                                   "L50 98 C40 98 30 98 22 104 L14 112 L10 110 L18 100 C14 98 10 96 10 92 Z", C(c or "grey"))),
        "elk": (lambda: g(sh.buck(C(c or "brown"), "#e8dcc0"), 10, 48, .95) + path("M44 50 L36 40 M44 50 L54 38 M40 44 L30 46 M50 42 L60 44",
                                                                                       "none", stroke="#e8dcc0", sw=2)),
        "grouse": (lambda: ellipse(44, 88, 22, 14, C(c or "brown")) + circle(62, 72, 7, C(c or "brown")) +
                   path("M22 84 L6 70 L10 92 Z", C(c or "brown")) + poly([(68, 72), (74, 74), (68, 76)], "#e8c040")),
        "lion": (lambda: circle(44, 82, 26, C(c or "gold")) + circle(44, 84, 16, "#e8c890") + circle(38, 80, 2, "#1c1c1c") +
                 circle(50, 80, 2, "#1c1c1c") + path("M40 90 Q44 94 48 90", "none", stroke="#1c1c1c", sw=1.4)),
        "panther": (lambda: path("M18 62 L28 70 L60 70 L70 62 L70 86 C68 102 56 112 44 114 C32 112 20 102 18 86 Z", C(c or "navy")) +
                    poly([(34, 80), (40, 84), (34, 86)], C("gold")) + poly([(54, 80), (48, 84), (54, 86)], C("gold"))),
        "ram": (lambda: circle(44, 84, 18, C(c or "navy")) + path("M30 72 C16 66 14 88 28 88 M58 72 C72 66 74 88 60 88", "none",
                                                                      stroke=C("gold"), sw=5)),
        "owl": (lambda: ellipse(44, 86, 20, 26, C(c or "brown")) + circle(36, 78, 7, "#ffffff") + circle(52, 78, 7, "#ffffff") +
                circle(36, 78, 3, "#1c1c1c") + circle(52, 78, 3, "#1c1c1c") + poly([(42, 86), (46, 86), (44, 92)], C("gold"))),
        "bird": (lambda: path("M10 90 C24 74 44 72 60 78 L74 72 L66 82 C60 92 46 98 28 96 L10 104 Z", C(c or "blue"))),
        "butterfly": (lambda: g(path("M30 22 C20 0 0 2 4 16 C6 24 16 26 30 22 Z", C(c or "orange"), stroke="#1c1c1c", sw=1.4) +
                                path("M30 22 C40 0 60 2 56 16 C54 24 44 26 30 22 Z", C(c or "orange"), stroke="#1c1c1c", sw=1.4) +
                                path("M30 22 C22 30 14 40 20 42 C26 42 28 32 30 22 Z M30 22 C38 30 46 40 40 42 C34 42 32 32 30 22 Z",
                                     C(c or "orange"), stroke="#1c1c1c", sw=1.2), 14, 62, 1.0)),
        "polar bear": (lambda: circle(44, 84, 26, "#f4f4f4", stroke="#9aa0a8", sw=1.4) + circle(24, 62, 7, "#f4f4f4", stroke="#9aa0a8", sw=1.4) +
                       circle(64, 62, 7, "#f4f4f4", stroke="#9aa0a8", sw=1.4) + ellipse(44, 96, 10, 8, "#c8ccd4") + ellipse(44, 92, 4, 3, "#1c1c1c") +
                       circle(36, 80, 2.4, "#1c1c1c") + circle(52, 80, 2.4, "#1c1c1c")),
        "greyhound pair": (lambda: path("M10 92 C20 80 40 78 56 82 C62 76 70 74 76 78 L70 82 C64 86 62 94 56 98 L50 112 L46 110 "
                                        "L50 98 C40 98 30 98 22 104 L14 112 L10 110 L18 100 C14 98 10 96 10 92 Z", C(c or "grey"))),
    }
    names = {"teddy bear": "a teddy bear", "dog": "a golden retriever", "dog head": "a dog's head", "cat": "a cat",
             "deer": "a white-tailed buck", "bear": "a black bear", "eagle": "an eagle's head", "duck": "a duck's head",
             "turkey": "a wild turkey", "bass": "a leaping bass", "trout": "a trout", "horse": "a horse", "tiger": "a tiger's face",
             "bee": "a honeybee", "fox": "a fox", "husky": "a husky's head", "wolf": "a wolf's head", "greyhound": "a running greyhound",
             "elk": "a bull elk", "grouse": "a ruffed grouse", "lion": "a lion's face", "panther": "a panther's head", "ram": "a ram's head",
             "owl": "an owl", "bird": "a bird in flight", "butterfly": "a butterfly", "polar bear": "a white polar bear's head", "greyhound pair": "running greyhounds"}
    phrase = names[kind]
    if c and kind not in ("dog", "teddy bear"):
        phrase = phrase.replace("a ", f"a {c} ", 1).replace("an ", f"a {c} ", 1)
    return table[kind](), phrase


def thing(kind, c="navy", c2="gold"):
    """Generic objects for the emblem square."""
    a, b = C(c), C(c2)
    table = {
        "building": rect(20, 70, 48, 40, a) + poly([(16, 70), (44, 54), (72, 70)], a) + "".join(
            rect(24 + i * 10, 78, 5, 26, "#ffffff") for i in range(5)),
        "clock tower": rect(30, 60, 28, 52, a) + poly([(26, 60), (44, 44), (62, 60)], a) + circle(44, 70, 6, "#ffffff") +
        rect(14, 86, 60, 26, a, opacity=.7),
        "dome": rect(20, 86, 48, 26, a) + path("M24 86 C24 66 64 66 64 86 Z", a) + rect(42, 56, 4, 14, a) + circle(44, 54, 3, a),
        "tent": poly([(14, 110), (44, 60), (74, 110)], a) + poly([(36, 110), (44, 84), (52, 110)], "#1c1c1c"),
        "jeep": g(sh.jeep_outline(a), 4, 54, 1.0),
        "car": path("M10 100 L14 86 L28 80 L54 78 L70 88 L78 92 L78 102 Z", a) + circle(26, 102, 7, "#1c1c1c") + circle(64, 102, 7, "#1c1c1c") +
        path("M30 82 L36 72 L52 72 L58 80 Z", "#bfe0f0"),
        "sports car": path("M8 100 C16 88 30 84 44 84 C58 82 70 88 80 98 L80 104 L8 104 Z", a) + circle(24, 104, 7, "#1c1c1c") +
        circle(66, 104, 7, "#1c1c1c") + path("M30 86 C36 78 48 78 56 86 Z", "#bfe0f0"),
        "motorcycle": circle(22, 100, 10, "none", stroke=a, sw=4) + circle(68, 100, 10, "none", stroke=a, sw=4) +
        path("M22 100 L40 84 L60 86 L68 100 M36 84 L46 74 L56 76", "none", stroke=a, sw=4),
        "train": rect(12, 76, 52, 26, a) + rect(50, 62, 16, 22, a) + rect(22, 66, 8, 12, a) + "".join(
            circle(20 + i * 14, 104, 6, "#1c1c1c") for i in range(4)) + poly([(64, 102), (78, 104), (64, 90)], a),
        "fire engine": rect(10, 80, 64, 22, a) + rect(54, 70, 20, 14, a) + "".join(circle(20 + i * 40, 104, 6, "#1c1c1c") for i in range(2)) +
        line(14, 74, 50, 74, b, 3),
        "ambulance": rect(12, 72, 50, 32, "#ffffff", stroke=a, sw=2) + rect(62, 82, 14, 22, "#ffffff", stroke=a, sw=2) +
        rect(30, 80, 14, 4, a) + rect(35, 75, 4, 14, a) + circle(26, 106, 6, "#1c1c1c") + circle(66, 106, 6, "#1c1c1c"),
        "star of life": star(44, 82, 28, a, inner=.3, points=6) + line(44, 64, 44, 100, "#ffffff", 2) +
        path("M40 70 C50 74 38 80 48 84 C38 88 50 94 42 98", "none", stroke="#ffffff", sw=1.6),
        "helicopter": ellipse(44, 88, 22, 12, a) + rect(62, 86, 18, 4, a) + line(14, 72, 74, 72, a, 2.6) + rect(42, 72, 4, 8, a) +
        line(28, 102, 60, 102, a, 2),
        "plane": path("M10 84 L78 84 L82 80 L76 78 L44 78 L30 60 L22 60 L30 78 L16 78 L12 70 L8 70 Z", a),
        "anchor": g(line(0, -22, 0, 22, a, 4) + line(-12, -12, 12, -12, a, 3.4) + circle(0, -26, 4, "none", stroke=a, sw=2.6) +
                    path("M-20 6 C-16 26 16 26 20 6", "none", stroke=a, sw=4), 44, 82),
        "sailboat": poly([(44, 52), (44, 100), (74, 100)], a) + poly([(40, 60), (40, 100), (16, 100)], b) + path("M10 104 L78 104 L70 114 L18 114 Z", a),
        "lighthouse": poly([(34, 112), (38, 60), (50, 60), (54, 112)], "#ffffff", stroke=a, sw=1.4) + rect(36, 70, 16, 8, a) +
        rect(35, 90, 18, 8, a) + rect(37, 50, 14, 10, b) + poly([(35, 50), (44, 42), (53, 50)], a),
        "tree": g(path("M0 -34 L22 6 L8 6 L26 30 L-26 30 L-8 6 L-22 6 Z", a) + rect(-4, 30, 8, 10, "#6a4a2a"), 44, 74),
        "mountains": poly([(8, 110), (32, 64), (46, 84), (58, 70), (82, 110)], a) + poly([(26, 76), (32, 64), (38, 76)], "#ffffff"),
        "keystone": poly([(18, 56), (70, 56), (62, 112), (26, 112)], a) + poly([(24, 62), (64, 62), (57, 106), (31, 106)], "none") ,
        "torch": path("M38 82 L50 82 L46 112 L42 112 Z", a) + path("M44 52 C34 62 36 74 44 80 C52 74 54 62 44 52 Z", b),
        "flag": "".join(rect(14, 60 + i * 6, 60, 3, C("red")) for i in range(7)) + rect(14, 60, 26, 21, C("navy")) +
        "".join(star(18 + (i % 4) * 6, 64 + (i // 4) * 6, 1.6, "#ffffff") for i in range(12)),
        "globe": circle(44, 82, 26, a) + ellipse(44, 82, 12, 26, "none") + path("M18 82 L70 82 M22 70 L66 70 M22 94 L66 94", "none",
                                                                                stroke="#ffffff", sw=1.2) + ellipse(44, 82, 12, 26, "none"),
        "book": path("M14 70 C26 64 38 66 44 72 C50 66 62 64 74 70 L74 106 C62 100 50 102 44 108 C38 102 26 100 14 106 Z", a) +
        line(44, 72, 44, 108, "#ffffff", 1.4),
        "cross": rect(40, 54, 8, 58, a) + rect(26, 68, 36, 8, a),
        "square and compass": g(sh.square_compass(a), 19, 60, 1.0),
        "eastern star": "".join(poly([(44, 82), (44 + 28 * math.cos(math.radians(-90 + i * 72 - 18)), 82 + 28 * math.sin(math.radians(-90 + i * 72 - 18))),
                                      (44 + 28 * math.cos(math.radians(-90 + i * 72 + 18)), 82 + 28 * math.sin(math.radians(-90 + i * 72 + 18)))],
                                     cc) for i, cc in enumerate(("#2a5ab8", "#f2c230", "#ffffff", "#2a8a3a", "#c8202e"))),
        "fez": path("M24 104 L30 66 L58 66 L64 104 Z", a) + ellipse(44, 104, 20, 5, a) + path("M58 66 C66 70 70 80 68 92", "none",
                                                                                                   stroke="#1c1c1c", sw=1.6) +
        text(44, 92, "", 10, b),
        "scimitar": path("M18 104 C30 70 54 56 74 58 C56 66 40 82 30 108 Z", a) + rect(14, 102, 10, 10, b) + star(56, 92, 8, b),
        "steering wheel": circle(44, 82, 26, "none", stroke=a, sw=5) + circle(44, 82, 6, a) + line(18, 82, 70, 82, a, 4) + line(44, 82, 44, 108, a, 4),
        "checkered flags": "".join(rect(14 + (i % 4) * 8, 58 + (i // 4) * 8, 8, 8, "#1c1c1c" if (i + i // 4) % 2 else "#ffffff")
                                   for i in range(16)) + line(14, 58, 14, 112, "#1c1c1c", 2) + rect(46, 58, 30, 30, a) + line(76, 58, 76, 112, "#1c1c1c", 2),
        "racing stripes": rect(18, 62, 12, 40, C("light blue")) + rect(32, 62, 12, 40, C("purple")) + rect(46, 62, 12, 40, C("red")),
        "music": circle(32, 100, 8, a) + circle(60, 94, 8, a) + rect(38, 62, 3, 40, a) + rect(66, 56, 3, 40, a) + poly([(38, 62), (69, 56), (69, 64), (38, 70)], a),
        "rugby ball": ellipse(44, 82, 28, 18, a, rotate=-30) + path("M30 92 L58 72", "none", stroke="#ffffff", sw=1.4),
        "golf": circle(44, 96, 10, "#ffffff", stroke=a, sw=1.4) + line(60, 56, 60, 100, a, 2) + poly([(60, 56), (80, 62), (60, 68)], b),
        "disc": ellipse(56, 66, 16, 5, a) + circle(30, 70, 6, a) + path("M30 76 L34 96 L24 112 M34 96 L46 108 M30 82 L44 74 M30 82 L18 90",
                                                                              "none", stroke=a, sw=3.4, cap="round"),
        "figures": circle(30, 64, 6, a) + path("M30 70 L26 92 L18 110 M26 92 L34 110 M28 76 L16 70 M28 76 L44 80", "none", stroke=a, sw=4, cap="round") +
        circle(58, 70, 5, b) + path("M58 75 L56 94 L50 110 M56 94 L62 110 M56 80 L46 80 M56 80 L68 74", "none", stroke=b, sw=3.6, cap="round"),
        "family": "".join(circle(24 + i * 14, 70 + (i % 2) * 6, 5, a) + rect(19 + i * 14, 76 + (i % 2) * 6, 10, 26 - (i % 2) * 6, a, rx=3)
                          for i in range(4)),
        "hands": path("M14 96 C24 80 36 76 44 82 C52 76 64 80 74 96 C62 92 52 92 44 98 C36 92 26 92 14 96 Z", a),
        "wings": path("M44 80 C30 66 14 64 6 70 C18 72 26 78 32 86 Z", a) + path("M44 80 C58 66 74 64 82 70 C70 72 62 78 56 86 Z", a) +
        circle(44, 84, 8, b),
        "badge": g(sh.badge_star(a, b), 16, 54, 1.0),
        "fleur": "",
        "paw": ellipse(44, 92, 14, 11, a) + "".join(ellipse(x, y, 5, 6.4, a) for x, y in ((26, 74), (36, 64), (52, 64), (62, 74))),
        "apple": circle(44, 86, 22, a) + path("M44 64 C46 56 52 54 56 54", "none", stroke="#6a4a2a", sw=2.4) + ellipse(52, 60, 7, 3.4, C("green"), rotate=-30),
        "bridge": path("M8 100 C24 70 64 70 80 100", "none", stroke=a, sw=3) + "".join(line(14 + i * 10, 100, 14 + i * 10, 88 - (4 - abs(i - 3)) * 3, a, 1.6)
                                                                                       for i in range(7)) + line(8, 100, 80, 100, a, 3),
        "pin": path("M44 112 C30 92 24 84 24 74 C24 62 34 54 44 54 C54 54 64 62 64 74 C64 84 58 92 44 112 Z", a) + circle(44, 74, 9, "#ffffff"),
        "candle": rect(38, 70, 12, 40, a) + path("M44 52 C38 60 40 66 44 68 C48 66 50 60 44 52 Z", b),
        "gear": circle(44, 82, 22, a) + "".join(rect(41, 54, 6, 8, a).replace("/>", f' transform="rotate({ang} 44 82)"/>') for ang in range(0, 360, 45)) +
        circle(44, 82, 9, "#ffffff"),
        "hard hat": path("M14 96 C14 72 30 62 44 62 C58 62 74 72 74 96 Z", a) + rect(8, 94, 72, 8, a, rx=3) + rect(40, 62, 8, 32, b),
        "hammer": rect(26, 60, 36, 12, a) + rect(40, 70, 8, 40, C("brown")),
        "police": g(sh.badge_star(a, b), 16, 54, 1.0),
        "derrick": poly([(36, 54), (52, 54), (66, 112), (22, 112)], "none", stroke=a, sw=2.4) + line(30, 80, 58, 80, a, 1.6) +
        line(26, 96, 62, 96, a, 1.6) + rect(54, 96, 22, 16, a) + rect(10, 104, 14, 8, a),
        "moravian star": "".join(poly([(44, 82), (44 + 30 * math.cos(math.radians(r - 9)), 82 + 30 * math.sin(math.radians(r - 9))),
                                       (44 + 34 * math.cos(math.radians(r)), 82 + 34 * math.sin(math.radians(r))),
                                       (44 + 30 * math.cos(math.radians(r + 9)), 82 + 30 * math.sin(math.radians(r + 9)))], a, stroke="#ffffff", sw=.6)
                                 for r in range(0, 360, 30)),
        "spartan helmet": path("M18 104 C14 80 24 58 46 56 C64 56 74 70 72 86 L60 86 L60 104 L48 104 L48 90 C40 90 34 96 34 104 Z", a) +
        path("M30 60 C38 46 58 44 70 54", "none", stroke=a, sw=6),
        "centurion helmet": path("M20 100 C16 76 28 60 46 60 C62 60 72 74 70 96 L58 96 L56 82 L36 82 L34 100 Z", a) +
        path("M24 62 C30 44 60 42 68 58", "none", stroke=b, sw=7),
        "banjo": circle(34, 94, 16, a) + circle(34, 94, 11, "#f4ecd0") + rect(44, 50, 6, 44, C("brown")).replace("/>", ' transform="rotate(30 47 72)"/>') +
        rect(58, 46, 10, 10, a),
        "tri-prop": circle(44, 82, 28, a) + poly([(44, 58), (66, 96), (22, 96)], "#ffffff") + "".join(
            poly([(44, 82), (44 + 18 * math.cos(math.radians(r)), 82 + 18 * math.sin(math.radians(r))),
                  (44 + 18 * math.cos(math.radians(r + 20)), 82 + 18 * math.sin(math.radians(r + 20)))], C("red")) for r in (-100, 20, 140)),
    }
    names = {"building": "a columned building", "clock tower": "a clock tower", "dome": "a domed tower", "tent": "a tent",
             "jeep": "a Jeep", "car": "a classic car", "sports car": "a sports car", "motorcycle": "a motorcycle", "train": "a steam train",
             "fire engine": "a fire engine", "ambulance": "an ambulance", "star of life": "a Star of Life", "helicopter": "a helicopter",
             "plane": "a small plane", "anchor": "an anchor", "sailboat": "a sailboat", "lighthouse": "a lighthouse", "tree": "a tree",
             "mountains": "mountains", "keystone": "a keystone", "torch": "a torch", "flag": "an American flag", "globe": "a globe",
             "book": "an open book", "cross": "a cross", "square and compass": "the Masonic square and compass",
             "eastern star": "the five-coloured star of the Order of the Eastern Star", "fez": "a fez", "scimitar": "a scimitar and star",
             "steering wheel": "a steering wheel", "checkered flags": "checkered flags", "racing stripes": "three racing stripes",
             "music": "musical notes", "rugby ball": "a rugby ball", "golf": "a golf flag and ball", "disc": "a player throwing a flying disc",
             "figures": "two leaping figures", "family": "a family", "hands": "joined hands", "wings": "a pair of wings", "badge": "a star badge",
             "paw": "a paw print", "apple": "an apple", "bridge": "a bridge", "pin": "a map pin", "candle": "a candle", "gear": "a gear",
             "hard hat": "a hard hat", "hammer": "a hammer", "derrick": "an oil derrick", "moravian star": "a Moravian star", "spartan helmet": "a Spartan helmet", "centurion helmet": "a centurion's helmet", "banjo": "a banjo", "police": "a police badge", "tri-prop": "a white triangle on a blue disc"}
    phrase = names[kind]
    if kind in ("building", "clock tower", "dome", "tent", "anchor", "tree", "keystone", "cross", "paw", "apple", "pin", "gear",
                "hard hat", "wings", "music", "derrick", "moravian star", "spartan helmet", "centurion helmet", "banjo", "car", "sports car", "motorcycle", "jeep", "train", "fire engine", "bridge", "star of life",
                "plane", "helicopter", "rugby ball", "globe", "book", "badge"):
        phrase = phrase.replace("a ", f"a {c} ", 1).replace("an ", f"a {c} ", 1) if not phrase.startswith("the") else phrase
    return table[kind], phrase


def fleur(c1="red", c2="navy"):
    body = (path("M44 52 C36 64 36 78 44 88 C52 78 52 64 44 52 Z", C(c1)) +
            path("M42 86 C32 88 22 82 22 72 C22 64 30 62 34 68 C30 70 30 78 38 80 Z", C(c1)) +
            path("M46 86 C56 88 66 82 66 72 C66 64 58 62 54 68 C58 70 58 78 50 80 Z", C(c1)) +
            rect(30, 86, 28, 5, C(c2)) + path("M38 91 L44 106 L50 91 Z", C(c2)))
    return body, f"a {_two(c1, c2)} fleur-de-lis"


def ov(emblem, phrase):
    """Keep an emblem's drawing but say what the real plate shows."""
    return emblem[0], phrase


def combo(*parts):
    """Two emblems in one square; the phrase joins them."""
    return "".join(p[0] for p in parts), " and ".join(p[1] for p in parts)


# ------------------------------------------------------------------ the table
# (design name, letters, letter side, serial, bottom line or None for the name in capitals, emblem)

R, L = "right", "left"

ORGS = [
    ("32nd Degree Masonic Learning Centers for Children", "LC", R, "0000", "32° MASONIC LEARNING CENTERS FOR CHILDREN", animal("teddy bear")),
    ("4-H Youth Program", "4H", L, "0000", None, clover("green")),
    ("82nd Airborne Division Assn.", "AB", R, "0000", "82ND AIRBORNE DIVISION ASSN", seal("red", "navy", "AA")),
    ("A Haven", "AH", R, "0000", None, script("a haven", "navy", ring="navy")),
    ("Abington Fire Company", "AT", R, "0000", None, fire("red", "gold", "100")),
    ("Acorn Acres Wildlife Rehab", "AA", L, "0000", None, animal("fox", "orange")),
    ("Action for Animals Humane Society", "HS", R, "0000", None, seal("black", "white")),
    ("Albright College", "AL", L, "0000", None, shield("red", "white", "1856")),
    ("Alliance Fire and Rescue Services", "FR", L, "0000", "ALLIANCE FIRE AND RESCUE SERVICES, INC.", fire("black", "gold", "77")),
    ("Alpha Fire Company No 1 Inc", "AC", R, "1000", "ALPHA FIRE COMPANY NO 1 INC", fire("red", "orange", "26")),
    ("Alpha Kappa Alpha Sorority Inc.", "IV", L, "0000", None, greek("ΑΚΑ", "green", "pink")),
    ("Alpha Phi Alpha Fraternity Inc.", "AF", R, "0000", "ALPHA PHI ALPHA FRATERNITY, INC", greek("ΑΦΑ", "black", "gold")),
    ("Alvernia University", "AU", R, "0000", None, word("A|ALVERNIA", "red")),
    ("American Cancer Society", "CS", R, "0000", None, word("RELAY|FOR LIFE", "purple")),
    ("American Federation of State, County and Municipal Employees Council 13", "AU", R, "0000", "AFSCME COUNCIL 13", word("AFSCME", "green")),
    ("American Fire Company #1", "AF", R, "0000", None, seal("black", "red", "FD 15")),
    ("American Hose Company No. 1", "AH", R, "0000", "AMERICAN HOSE COMPANY NO.1", seal("brown", "tan")),
    ("American Legion", "AL", L, "0000", None, seal("gold", "navy")),
    ("American Legion Auxiliary", "AX", R, "1000", None, word("AMERICAN|LEGION", "navy")),
    ("American Motorcyclist Association", "AM", L, "0000", None, word("AMA", "red")),
    ("Ancient Order of Hibernians", "IR", R, "0000", None, shamrock("green", flags=True)),
    ("Angel Flight East", "AF", R, "0000", None, heart("red", wings=True)),
    ("Animal Friends", "AF", R, "0000", None, combo(thing("figures", "gold", "gold"), word("AnimalFriends", "navy"))),
    ("Appalachian Trail Conservancy", "AT", L, "0000", None, (g(sh.hiker(), 30, 50, 1.0), "a hiker")),
    ("Arizona State University", "AS", R, "0000", None, word("ASU", "maroon")),
    ("Association of Pennsylvania State College & University Faculties", "PF", R, "0000", "APSCUF", thing("torch", "navy", "red")),
    ("Autism Awareness", "AU", L, "0000", "AUTISM SOCIETY OF AMERICA", ribbon(puzzle=True)),
    ("Avondale Fire Company", "AV", R, "0000", None, fire("orange", "navy")),
    ("Barren Hill Volunteer Fire Company", "BH", R, "1000", None, seal("red", "gold", "29")),
    ("Benevolent and Protective Order of Elks", "OE", L, "0000", "B.P. ORDER OF ELKS", word("Elks", "blue")),
    ("Berwyn Fire Company", "BF", R, "0000", None, seal("red", "navy", "BFC")),
    ("Bethlehem Township Volunteer Fire Company", "BF", R, "0000", None, seal("navy", "orange")),
    ("Big Brothers Big Sisters", "BG", L, "0000", None, thing("figures", "green", "green")),
    ("Big Run Area Vol Fire Company", "BR", R, "0000", "BIG RUN AREA VOLUNTEER FIRE COMPANY", seal("black", "orange")),
    ("Birdsboro Union Fire Department", "BU", R, "0000", None, fire("red", "orange", "BD")),
    ("Blackthorn Rugby Football Club", "BR", L, "0000", None, shield("yellow", "green", "☘")),
    ("Bloomsburg University", "BU", L, "0000", None, animal("husky", "maroon")),
    ("Blue Knights Int'l Law Enforcement Motorcycle Club", "BK", R, "0000", "BLUE KNIGHTS INT'L LAW ENFORCEMENT MOTORCYCLE CLUB", shield("blue", "white")),
    ("Blue Moon Cruisers Rod & Custom Association", "BC", R, "0000", None, thing("car", "pink")),
    ("Blue Mountain Jeep Alliance", "JP", L, "0000", None, thing("jeep", "navy")),
    ("Boy Scouts of America", "BS", R, "0000", None, fleur("red", "navy")),
    ("Brookhaven Fire Co. No. 1", "BF", R, "0000", None, fire("red", "white", "52")),
    ("Brookline Fire Company", "BF", R, "0000", None, fire("blue", "gold")),
    ("Bucknell University", "BU", L, "0000", None, thing("dome", "navy")),
    ("Bucks County Community College Fdn.", "BC", R, "0000", "BUCKS COUNTY COMMUNITY COLLEGE FDN", shield("navy", "white", "BUCKS")),
    ("California University", "CU", R, "0000", None, thing("clock tower", "red")),
    ("Camp Papillon Animal Shelter", "CP", R, "0000", None, thing("tent", "green")),
    ("Cathedral Preparatory School", "CP", R, "0000", None, seal("black", "white")),
    ("Cedar Crest College", "CC", R, "0000", None, seal("gold", "black", "1867")),
    ("Central High School Alumni", "CL", R, "0000", "ASSOCIATED ALUMNI OF CENTRAL HIGH SCHOOL", shield("red", "gold", "C")),
    ("Cetronia Ambulance Corps", "CA", R, "1000", None, thing("star of life", "blue")),
    ("ChildFirst Pennsylvania", "CF", R, "0000", None, word("CHILDFIRST", "green")),
    ("Children's Hospital of Philadelphia", "CH", R, "0000", None, word("CH", "light blue")),
    ("Christian Homeschool Association of PA", "HS", R, "0000", None, thing("family", "black")),
    ("Citizens Hose Company No. 5", "CH", R, "1000", None, shield("blue", "white", "6")),
    ("Civil Air Patrol", "CP", R, "0000", None, thing("tri-prop", "navy")),
    ("Clarion University", "CU", L, "0000", None, animal("eagle", "navy")),
    ("Colebrookdale Railroad", "RR", R, "0000", "THE COLEBROOKDALE RAILROAD", crest("red", "gold")),
    ("Colonial Park Fire Company #1", "CP", R, "0000", None, fire("gold", "black")),
    ("Commonwealth Constables Association", "CC", R, "0000", None, badge("black", "gold")),
    ("Communications Workers of America", "CW", L, "0000", None, shield("gold", "red", "CWA")),
    ("Communities in Schools Pennsylvania", "CS", R, "0000", None, word("Communities|In Schools", "navy")),
    ("Community Academy of Philadelphia", "CA", R, "0000", None, seal("navy", "white")),
    ("Community for Pittsburgh Ultimate", "SG", R, "0000", None, thing("disc", "navy")),
    ("Community LifeTeam EMS", "LT", R, "0000", None, word("LIFE|TEAM", "blue")),
    ("Concordville Fire & Protective Assn", "CF", R, "0000", None, fire("red", "black", "59")),
    ("Conshohocken Fire Company No. 2", "CF", R, "0000", None, fire("blue", "gold", "2")),
    ("Corvette Club of Delaware Valley", "CC", R, "0000", None, thing("checkered flags", "red")),
    ("Crystal Fire Department", "FD", R, "1000", None, fire("red", "white")),
    ("Cumberland Valley Corvette Club", "CV", R, "0000", None, seal("blue", "light blue")),
    ("Deborah Grand OES-PHA", "ES", L, "0000", None, thing("eastern star")),
    ("Delaware Co. Fallen Firefighter & EMS Memorial Com", "DC", R, "0000", None, fire("red", "gold")),
    ("Delaware Valley Chapter of the BMW Car Club of America", "BW", R, "0000", None, thing("racing stripes")),
    ("Delaware Valley Golden Retriever Rescue", "GR", R, "0000", None, animal("dog")),
    ("Delaware Valley Triumphs Ltd.", "TR", R, "0000", None, thing("steering wheel", "black")),
    ("Delta Sigma Theta Sorority, Inc.", "DS", R, "0000", None, greek("ΔΣΘ", "red", "white")),
    ("Delta Waterfowl", "DW", L, "0000", None, animal("duck", "brown")),
    ("DeSales University", "DU", R, "0000", None, thing("building", "red")),
    ("Dickinson College", "DC", L, "0000", None, seal("red", "white")),
    ("dlivrd Difference", "DD", L, "2000", None, thing("pin", "green")),
    ("Down Syndrome Association of Pittsburgh", "DS", L, "0000", "WWW.DSAPGH.ORG", thing("bridge", "gold")),
    ("Ducks Unlimited", "DU", L, "0000", None, animal("duck", "green")),
    ("Duquesne University", "DU", L, "0000", None, shield("red", "gold", "D")),
    ("Eagle Scout", "EA", L, "0000", None, (rect(30, 50, 28, 22, C("red")) + rect(37, 50, 14, 22, "#ffffff") + rect(41, 50, 6, 22, C("navy")) + g(sh.eagle_head(C("silver"), "#e8e8e8", C("silver")), 14, 70, .7), "the Eagle Scout medal: a silver eagle hanging from a red, white and blue ribbon")),
    ("East Allen Twp. Vol. Fire Dept.", "EA", R, "0000", None, fire("blue", "red")),
    ("East Brandywine Fire Company", "EB", R, "1000", None, seal("navy", "gold", "49")),
    ("East Stroudsburg University", "ES", L, "0000", None, word("ESU", "red")),
    ("Eastern Berks Fire Department", "EB", R, "0000", None, fire("red", "gold", "97")),
    ("Eastern University", "EU", R, "0000", None, shield("maroon", "silver", "E")),
    ("Eddington Fire Co.", "ED", L, "0000", "EDDINGTON FIRE COMPANY", fire("black", "gold", "28")),
    ("Edge Hill Fire Co.", "EH", R, "0000", "EDGE HILL FIRE COMPANY", shield("green", "gold")),
    ("Edinboro Volunteer Fire Department", "ED", R, "5000", None, shield("black", "red")),
    ("Edward Francis Cancer Foundation", "EF", L, "0000", "THE EDWARD FRANCIS CANCER FOUNDATION", ov(ribbon("pink"), "pink and blue awareness ribbons beside a sketched portrait")),
    ("Elizabeth City State University Alumni", "EC", R, "0000", "ELIZABETH CITY STATE UNIV ALUMNI", word("ECSU", "blue")),
    ("Elizabethtown College", "EC", L, "0000", None, word("ETOWN", "navy")),
    ("Elle's Angels Foundation", "EA", R, "0000", None, ov(thing("wings", "pink", "purple"), "a pair of rainbow-coloured angel wings")),
    ("Emergency Medical Services", "EM", "band-left", "0000", None, thing("star of life", "blue")),
    ("Enterprise Fire Company", "VF", R, "0000", None, shield("green", "red")),
    ("Erie Yacht Club", "EY", R, "0000", None, seal("navy", "gold", "1895")),
    ("Eureka Volunteer Fire and Ambulance", "EU", R, "1000", None, shield("red", "blue")),
    ("Exeter Twp. Fire Department", "ET", R, "0000", "EXETER TWP. FIRE DEPARTMENT", shield("navy", "red")),
    ("Fairfield Hose Company", "FH", L, "0000", None, seal("navy", "gold")),
    ("Fairview Township Fire Department", "FT", R, "0000", "FAIRVIEW TOWNSHIP FIRE DEPT.", fire("red", "white", "68")),
    ("Fearnots Volunteer Fire Company", "FN", R, "0000", None, fire("red", "white")),
    ("FFA Association", "FA", R, "0000", None, seal("gold", "navy", "FFA")),
    ("Fire Fighter", "FF", R, "0000", None, fire("navy", "white", "FF")),
    ("Flourtown Fire Company", "FF", R, "0000", None, fire("red", "black")),
    ("Fort Mifflin on the Delaware", "FM", R, "0000", None, seal("green", "white", "1777")),
    ("Franklin & Marshall College", "FM", R, "0000", None, ov(word("LUX ET LEX|1787", "black"), "two profiles in black ink with \"LUX ET LEX\" and \"FOUNDED 1787\"")),
    ("Fraternal Association of Professional Paramedics", "AP", R, "0000", None, ov(thing("star of life", "blue"), "a round black-and-white seal with a blue Star of Life")),
    ("Fraternal Order of Police - Survivor", "FP", R, "0000", "FRATERNAL ORDER OF POLICE", ov(badge("navy", "gold"), "a gold star badge in a wreath")),
    ("Friends of Drake Well Inc.", "DW", R, "0000", None, thing("derrick", "black")),
    ("Friends of Valley Forge Park", "VF", R, "0000", None, ov(seal("red", "white"), "a round red seal with a log cabin")),
    ("Friends of Washington Crossing Park", "WC", R, "2000", None, word("Washington|Crossing|250", "navy")),
    ("Geneva College", "GC", L, "0000", None, shield("black", "gold")),
    ("Gettysburg College", "GC", L, "0000", None, ov(word("G", "orange"), "a big orange-and-navy G")),
    ("Gettysburg College Orange & Blue Club", "GC", R, "0000", None, word("O&B", "orange")),
    ("Gettysburg Fire Department", "GF", R, "0000", None, shield("red", "white")),
    ("Gilbertsville Fire & Rescue Company", "GF", R, "0000", None, fire("red", "gold", "67")),
    ("Girl Scouts of the USA", "GS", R, "0000", None, word("Girl|Scouts", "green")),
    ("Gladwyne Fire Company", "GF", R, "0000", None, shield("navy", "red", "24")),
    ("Going Home Greyhounds", "GH", L, "0000", None, ov(animal("greyhound", "black"), "a black greyhound on a red heart in a round seal")),
    ("Good Intent Fire Company #1", "GI", R, "0000", "GOOD INTENT FIRE CO. #1", seal("red", "white", "11")),
    ("Goshen Fire Company", "GF", R, "0000", None, shield("green", "gold")),
    ("Grand Commandery of Knights Templar of PA", "KT", R, "0000", None, thing("cross", "black")),
    ("Greenfield Twp VFC of Lackawanna County", "GT", R, "0000", None, fire("red", "white")),
    ("Gwynedd Mercy University", "GM", L, "0000", None, ov(word("Gwynedd Mercy|University", "navy"), "a red griffin over \"Gwynedd Mercy University\"")),
    ("Hampden Township Volunteer Fire Company", "HF", R, "0000", None, fire("red", "gold")),
    ("Harcum College", "HC", R, "0000", None, animal("polar bear")),
    ("Harleysville Community Fire Co.", "HF", R, "0000", "HARLEYSVILLE COMMUNITY FIRE CO.", fire("red", "black", "89")),
    ("Harmonville Fire Company No. 1", "PT", R, "0000", "HARMONVILLE FIRE COMPANY NO.1", fire("red", "gold", "44")),
    ("Harrisburg University of Science and Technology", "HU", R, "0000", None, ov(word("H", "gold"), "a gold swirled H")),
    ("Hartsville Fire Company", "HF", R, "0000", None, fire("gold", "red")),
    ("Heritage Region Jeep Alliance", "HR", R, "0000", None, thing("jeep", "black")),
    ("Holy Family University", "HF", R, "0000", None, seal("navy", "white")),
    ("Horsham Fire Company No. 1", "HF", R, "0000", "HORSHAM FIRE COMPANY NO. 1", fire("blue", "gold")),
    ("Hummelstown Chemical Fire Company No. 1", "HC", R, "0000", "HUMMELSTOWN CHEMICAL FIRE COMPANY NO.1", shield("navy", "red", "48")),
    ("Huntingdon Valley Fire Company", "FC", L, "0000", None, seal("black", "gold", "8")),
    ("Indiana County Humane Society", "HS", R, "0000", None, ov(animal("dog head", "black"), "a black-and-white dog and cat with a red heart")),
    ("Indiana University of PA Alumni Association", "IN", L, "0000", "IUP ALUMNI ASSOCIATION", ov(thing("keystone", "maroon"), "a maroon keystone framing a white campus building")),
    ("Ingomar Vol. Fire Co. No. 2", "VF", R, "0000", None, shield("red", "gold")),
    ("Intl Assn Fire Fighters", "PF", L, "0000", None, fire("red", "black", "IAFF")),
    ("Intl Brotherhood of Boilermakers", "BM", R, "0000", None, seal("black", "gold")),
    ("Intl Union of Operating Engineers", "OE", L, "0000", None, seal("red", "white")),
    ("Jefferson Fire Company", "JF", R, "0000", None, shield("red", "blue")),
    ("Keystone Elk Country Alliance", "KE", L, "0000", None, ov(animal("elk", "black"), "a black bull elk over \"KEYSTONE ELK COUNTRY\" in red")),
    ("Keystone State Corvette Club", "CC", R, "0000", None, ov(thing("checkered flags", "red"), "a white keystone with crossed checkered flags")),
    ("King's College", "KC", L, "2000", None, animal("lion", "gold")),
    ("Knights of Columbus", "KC", L, "0000", None, shield("red", "gold", "KC")),
    ("Kuhl Hose Company Inc.", "KH", R, "0000", "KUHL HOSE COMPANY", fire("red", "navy")),
    ("Kutztown University", "KU", L, "0000", "www.kutztown.edu", word("KUTZTOWN", "maroon")),
    ("La Roche University", "LR", R, "0000", None, seal("navy", "gold")),
    ("La Salle College High School Alumni", "LS", L, "0000", "LA SALLE COLLEGE HIGH SCHOOL", seal("navy", "white")),
    ("La Salle University", "LU", L, "0000", None, ov(word("L|LASALLE", "navy"), "a big gold L over \"LASALLE\" in navy")),
    ("Lafayette College", "LC", L, "0000", None, word("LAFAYETTE|COLLEGE", "maroon")),
    ("Lake Erie College of Osteopathic Medicine", "LE", R, "0000", None, word("LECOM", "navy")),
    ("Lancaster Bible College", "LB", L, "0000", None, ov(animal("horse", "black"), "a charging horse's head in red, white and black")),
    ("Lancaster Twp. Fire Dept.", "LT", R, "0000", "LANCASTER TWP. FIRE DEPT.", shield("gold", "red")),
    ("Lansdowne Fire Company", "LF", R, "0000", None, fire("red", "black", "19")),
    ("Lebanon Valley College", "LV", L, "0000", None, thing("clock tower", "gold")),
    ("Lehigh Township Volunteer Fire Company No 1", "LT", R, "0000", "LEHIGH TOWNSHIP VOLUNTEER FIRE COMPANY NO 1", thing("keystone", "red")),
    ("Lehigh University Alumni", "LU", R, "0000", None, shield("brown", "gold")),
    ("Lily's Hope Foundation", "LH", L, "0000", "LILY'S HOPE FOUNDATION", script("Lily's Hope", "pink")),
    ("Limerick Fire Company", "LF", R, "0000", "LIMERICK FIRE DEPARTMENT", fire("green", "black", "51")),
    ("Lincoln University", "LU", R, "0000", None, ov(animal("lion", "orange"), "an orange lion leaping")),
    ("Linglestown Fire Co. #1", "LF", R, "0000", "LINGLESTOWN FIRE CO. #1", shield("navy", "gold", "35")),
    ("Lock Haven University", "LH", L, "0000", None, word("LOCK|HAVEN", "maroon")),
    ("Lower Frederick Fire Company", "FF", R, "0000", None, seal("black", "gold", "52")),
    ("Lower Macungie Fire Department", "LM", R, "0000", None, fire("red", "navy", "30")),
    ("LVHN MedEvac", "LV", L, "0000", "LVHN MedEvac", word("MedEvac", "red")),
    ("Lycoming College", "LC", R, "0000", None, seal("blue", "gold")),
    ("M Club Foundation, Univ of Maryland", "LW", R, "0000", "M CLUB FOUNDATION, UNIV OF MARYLAND", word("M|CLUB", "red")),
    ("Malvern Fire Company", "MF", R, "0000", None, shield("red", "gold", "M")),
    ("Malvern Retreat House", "MR", R, "0000", None, ov(thing("cross", "red"), "a red cross beside \"Malvern Retreat House\"")),
    ("Mansfield University", "MU", L, "0000", None, ov(word("MU", "red"), "a mountaineer mascot in black and red")),
    ("Marine Corps League", "ML", L, "0000", None, ov(thing("anchor", "gold"), "a gold eagle, globe and anchor")),
    ("Mario Lemieux Foundation", "LF", R, "0000", None, seal("black", "gold")),
    ("Marshall University Alumni", "MU", R, "0000", "MARSHALL UNIVERSITY ALUMNI", ov(word("M", "green"), "a bison over a green M")),
    ("Marshalls Creek Fire Co", "MC", R, "2000", "MARSHALLS CREEK FIRE COMPANY", fire("gold", "black", "29")),
    ("Marywood University", "MU", L, "0000", None, seal("green", "white")),
    ("Mayflower Descendant", "MD", R, "0000", None, ov(thing("sailboat", "red", "red"), "a red sailing ship over \"SMDPA\"")),
    ("McDonald Volunteer Fire Company", "MV", R, "0000", None, fire("red", "white")),
    ("Mercedes Benz Club of America", "MB", R, "0000", None, ov(seal("blue", "white"), "a round blue club badge around a three-pointed star")),
    ("Mercyhurst University", "MU", L, "3000", None, shield("green", "white")),
    ("Michigan State Alumni", "MS", R, "0000", "MICHIGAN STATE ALUMNI", thing("spartan helmet", "green")),
    ("Mid-Atlantic Consortium of Education Foundations", "MA", R, "0000", "PA CONSORTIUM OF EDUCATION FOUNDATIONS", thing("apple", "red")),
    ("Middletown Vol. Fire Dept.", "MV", L, "0000", "MIDDLETOWN VOL. FIRE DEPT.", shield("red", "navy")),
    ("Millersburg Fire Company", "MF", R, "0000", None, shield("red", "navy", "20")),
    ("Millersville University of Pennsylvania", "MU", L, "0000", None, ov(word("M", "gold"), "a gold M with a sword")),
    ("Milton Hershey Alumni Association", "MH", L, "0000", "MILTON HERSHEY SCHOOL ALUMNI ASSOCIATION", word("MHS", "brown")),
    ("Misericordia University", "MU", R, "0000", None, ov(thing("building", "light blue"), "a light blue gateway arch")),
    ("Monroeville Vol. Fire Dept.", "FD", R, "0000", "MONROEVILLE VOL FIRE DEPT", shield("navy", "red")),
    ("Moravian University", "MO", L, "0000", None, thing("moravian star", "blue")),
    ("Mount Aloysius College", "MA", R, "3000", None, thing("dome", "blue")),
    ("Mount Penn Fire Company", "MP", R, "0000", "MT PENN FIRE COMPANY", fire("gold", "red", "1")),
    ("Mount St. Mary's University", "MT", R, "0000", None, word("MOUNT|ST. MARY'S", "navy", bg="navy")),
    ("Narberth Ambulance", "VM", R, "0000", None, ov(seal("brown", "gold"), "a round brown-and-gold Narberth Ambulance badge with a Star of Life")),
    ("National Association of Watch & Clock Collectors", "WC", R, "0000", "NAWCC.ORG", thing("clock tower", "tan")),
    ("National Constitution Center", "NC", R, "0000", None, thing("flag")),
    ("National Law Enforcement Officers Medal", "OM", R, "0000", "NATIONAL LAW ENFORCEMENT OFFICERS MEMORIAL", ov(thing("police", "blue", "navy"), "a blue police shield with a red rose")),
    ("National Ovarian Cancer Coalition", "CS", R, "0000", None, ov(word("OVARIAN.ORG", "teal"), "a teal sunburst over \"OVARIAN.ORG\"")),
    ("National Police Defense Foundation", "PF", R, "0000", None, seal("blue", "white")),
    ("National Rifle Association Foundation", "NRA", R, "0000", "NRA FOUNDATION", seal("red", "white")),
    ("National Ski Patrol", "SP", R, "0000", None, shield("navy", "white", "+")),
    ("National Wild Turkey Federation", "WT", L, "0000", None, animal("turkey")),
    ("Neumann University", "NU", R, "0000", None, word("N|U", "navy", bg="gold")),
    ("New Kingstown Fire Company", "NK", L, "0000", None, shield("red", "gold", "33")),
    ("Newtown Fire Association", "NF", R, "0000", None, seal("navy", "red")),
    ("NicNac Charities Inc.", "NN", L, "0000", "NICNAC CHARITIES INC.", word("NICNAC", "white", bg="blue")),
    ("North Penn Vol. Fire Company", "NP", R, "0000", "NORTH PENN VOL. FIRE CO.", fire("red", "white", "62")),
    ("North Strabane Fire Department", "NS", R, "1000", None, shield("gold", "red", "48")),
    ("Northampton Fire Department", "NF", R, "1000", None, fire("gold", "red")),
    ("Northampton Township Volunteer Fire Company", "NT", R, "0000", None, fire("gold", "navy")),
    ("Norwin Band Aides", "NB", L, "0000", None, ov(word("N", "blue"), "a blue geometric N")),
    ("Norwood Fire Company", "NF", R, "0000", None, ov(word("NF", "black"), "an interlocking gold-and-black NF monogram")),
    ("Oakmont Fire Company", "OF", R, "0000", None, fire("black", "red", "1")),
    ("Ohio River Trail Council", "OR", R, "0000", None, seal("navy", "green", "ORTC")),
    ("Ohio State Alumni", "OS", L, "0000", None, ov(word("O", "red"), "a red block O with a buckeye leaf")),
    ("Omega Psi Phi Fraternity, Inc.", "OF", R, "0000", "OMEGA PSI PHI FRATERNITY, INC", greek("ΩΨΦ", "purple", "gold")),
    ("Oreland Volunteer Fire Company", "OF", R, "0000", None, shield("blue", "red")),
    ("Organ Donors Save Lives", "DN", L, "0000", None, word("DONATE|LIFE", "white", bg="black")),
    ("PA Hazmat Association", "HM", R, "0000", None, ov(thing("keystone", "navy"), "a navy keystone with a hazardous-materials diamond")),
    ("Passavant Memorial Homes Family of Services", "PM", R, "0000", None, ov(word("P", "navy"), "a large navy P")),
    ("Peace Love Worldwide", "PL", R, "0000", None, ov(heart("red"), "a red hand making a peace sign over a heart")),
    ("Penn Alumni", "UP", R, "0000", None, shield("navy", "red")),
    ("Penn State University", "PS", R, "0000", None, ov(animal("lion", "navy"), "the navy Nittany Lion head")),
    ("Penn Wynne Overbrook Hills Fire Company", "PW", R, "0000", None, fire("gold", "black")),
    ("Pennsylvania Association of REALTORS", "RE", L, "0000", "PA ASSOCIATION OF REALTORS", ov(word("R", "white", bg="blue"), "the blue REALTOR block R")),
    ("Pennsylvania Career Fire Chiefs Association", "FC", R, "0000", None, thing("keystone", "gold")),
    ("Pennsylvania Chiropractic Association", "DC", R, "0000", "PA CHIROPRACTIC ASSOCIATION", word("PCA", "black")),
    ("Pennsylvania Choose Life", "CL", R, "0000", "PA CHOOSE LIFE", ov(thing("family", "brown"), "two smiling children's faces")),
    ("Pennsylvania Coal Alliance, Inc.", "PC", R, "0000", None, word("Friends|of Coal", "blue")),
    ("Pennsylvania Council on Independent Living", "IL", R, "0000", "PA COUNCIL ON INDEPENDENT LIVING", word("PCIL", "orange")),
    ("Pennsylvania District Kiwanis International", "KI", R, "0000", "PA DISTRICT KIWANIS INTERNATIONAL", seal("gold", "navy", "K")),
    ("Pennsylvania DUI Association", "DU", R, "0000", None, word("TEAM|DUI", "red")),
    ("Pennsylvania Equine Council", "PE", R, "0000", None, ov(animal("horse", "blue"), "a blue horse inside a Pennsylvania outline")),
    ("Pennsylvania Fraternal Order of Constables", "OC", R, "0000", None, ov(seal("black", "gold"), "a round black-and-gold seal with a star")),
    ("Pennsylvania Masons", "MB", L, "0000", None, thing("square and compass", "navy")),
    ("Pennsylvania Recycling Markets Center", "RE", R, "0000", None, ov(seal("green", "black", "RMC"), "a green recycling-arrow ring around a black keystone marked \"RMC\"")),
    ("Pennsylvania Resources Council", "LB", R, "0000", None, ov(word("DON'T BE A|LITTERBUG", "green"), "a cartoon litterbug with \"DON'T BE A LITTERBUG\"")),
    ("Pennsylvania Society of Physician Assistants", "PP", R, "3000", "PA SOCIETY OF PHYSICIAN ASSOCIATES", seal("navy", "white", "PSPA")),
    ("Pennsylvania Society of Professional Engineers", "PE", R, "0000", "PA SOCIETY OF PROFESSIONAL ENGINEERS", ov(thing("keystone", "red"), "a red keystone marked \"PE\"")),
    ("Pennsylvania Society Sons of the American Revolution", "RW", L, "0000", "PA SOCIETY SONS OF AMERICAN REVOLUTION", ov(thing("cross", "navy"), "the society's white cross with an eagle")),
    ("Pennsylvania SPCA - Society for the Prevention of Cruelty to Animals", "PH", R, "1000", "PENNSYLVANIA SPCA", word("SPCA", "navy")),
    ("Pennsylvania State Corrections Officers Assn", "CO", L, "0000", "PA STATE CORRECTIONS OFFICERS ASSN", badge("silver", "navy")),
    ("Pennsylvania State Nurses Association", "RN", L, "0000", "PANURSES.ORG", word("NURSES|SAVE|LIVES", "red")),
    ("Pennsylvania State Society Daughters of the American Revolution", "DR", R, "0000", "DAUGHTERS OF THE AMERICAN REVOLUTION", ov(word("DAR", "navy"), "a red-and-blue flag with a star over \"DAR\"")),
    ("Pennsylvanians for Nebraska Alumni Chapter", "NU", R, "0000", "PENNSYLVANIANS FOR NEBRASKA ALUMNI CHAPTER", word("N", "red")),
    ("Perseverance Volunteer Fire Company No. 1", "PV", R, "0000", "PERSEVERANCE VOLUNTEER FIRE COMPANY NO. 1", fire("red", "gold")),
    ("Phi Beta Sigma Fraternity, Inc", "PB", L, "0000", "PHI BETA SIGMA FRATERNITY, INC", greek("ΦΒΣ", "blue", "white")),
    ("Philadelphia Centurions Motorcycle Club", "PC", R, "0000", None, thing("centurion helmet", "gold", "royal blue")),
    ("Philadelphia Fire Fighters Union", "PF", L, "0000", "PHILA FIRE FIGHTERS' UNION", fire("red", "navy", "22")),
    ("Philadelphia Folksong Society", "FS", R, "0000", None, thing("banjo", "red")),
    ("Philadelphia Museum of Art", "PM", L, "0000", None, word("Philadelphia|Museum of|Art", "black")),
    ("Pittsburgh Central Catholic", "CC", R, "0000", None, ov(word("CCHS", "navy"), "a navy outline of a church over \"CCHS\"")),
    ("Pittsburgh Harlequins Rugby Football Association", "HR", R, "0000", "PITTSBURGH HARLEQUINS RUGBY FOOTBALL ASSOC.", ov(thing("rugby ball", "red"), "a jester in red and blue")),
    ("Pittsburgh Vintage Grand Prix", "GP", L, "0000", None, ov(thing("sports car", "black"), "a black-and-white shield with a vintage race car")),
    ("Pleasant Hall Volunteer Fire / EMS", "PH", R, "0000", None, shield("blue", "white")),
    ("Plymouth Fire Company #1", "PF", R, "0000", None, fire("red", "gold", "43")),
    ("Po-Mar-Lin Fire Company", "PO", L, "0000", None, fire("red", "black", "36")),
    ("Pocono Mountain Volunteer Fire Company", "PM", R, "0000", None, seal("gold", "red", "PMVFC")),
    ("Point Park University", "PP", R, "0000", None, ov(word("P", "green"), "a green swash P")),
    ("Police Athletic League of Philadelphia", "PP", R, "0000", None, word("PAL", "navy")),
    ("Porsche Club of America", "PC", L, "0000", None, seal("red", "blue", "pca")),
    ("Pottsville Area EMS", "PE", R, "0000", None, shield("blue", "orange", "+")),
    ("Presque Isle Partnership", "PI", R, "0000", None, word("PRESQUE|ISLE", "blue")),
    ("Prince Hall Masonic Lodge", "MM", L, "0000", None, thing("square and compass", "blue")),
    ("Purdue University", "PC", R, "0000", None, ov(thing("train", "black"), "a black-and-gold locomotive marked \"PURDUE\"")),
    ("Quality Deer Management Association", "QD", R, "0000", "QUALITY DEER MANAGEMENT ASSOC.", ov(animal("deer", "black"), "a black buck's head over \"QDMA\"")),
    ("Radnor Fire Company of Wayne", "RF", R, "0000", None, fire("red", "navy")),
    ("Reading Buccaneers, Inc.", "RB", R, "0000", None, word("Buccaneers", "navy")),
    ("Reliance Hook and Ladder Co. 1", "HL", R, "0000", "RELIANCE HOOK & LADDER CO.1", fire("gold", "red", "61")),
    ("Rescue Hose Company No. 1", "RH", R, "1000", "RESCUE HOSE COMPANY NO.1", shield("red", "white", "No.1")),
    ("Ridley School District", "RD", L, "0000", None, seal("green", "white", "R")),
    ("Ringing Hill Fire Company", "RH", R, "0000", None, shield("black", "gold")),
    ("Robert Morris University", "RM", L, "0000", None, word("RMU", "navy")),
    ("Rocky Mtn. Elk Foundation", "EF", L, "0000", "ROCKY MTN. ELK FOUNDATION", animal("elk", "navy")),
    ("Roman Catholic High School", "RC", R, "0000", None, seal("purple", "gold")),
    ("Rose Tree Fire Company No. 1", "RT", R, "0000", "ROSE TREE FIRE COMPANY NO.1", fire("red", "black", "73")),
    ("Rosedale Technical College", "RI", R, "0000", None, word("ROSEDALE", "blue")),
    ("Rothsville Volunteer Fire Company", "RF", L, "0000", None, fire("red", "blue")),
    ("Royersford Fire Department", "RF", R, "0000", None, fire("red", "gold", "R")),
    ("Ruffed Grouse Society", "RG", L, "0000", None, animal("grouse", "brown")),
    ("Rutgers University", "RU", R, "0000", None, word("R", "red")),
    ("Saint Charles Borromeo Seminary", "CB", R, "0000", "ST. CHARLES BORROMEO SEMINARY", crest("green", "red")),
    ("Saint Francis University", "SF", L, "0000", None, seal("red", "white")),
    ("Saint James Alumni Association", "SJ", L, "1000", "ST. JAMES ALUMNI", ov(word("BULLDOGS", "navy"), "a bulldog under \"BULLDOGS\"")),
    ("Saint Joseph's University", "SJ", L, "0000", None, word("SJU", "red")),
    ("Sanatoga Fire Company", "SF", R, "0000", None, fire("gold", "red", "58")),
    ("Saxonburg Volunteer Fire Company", "SF", R, "0000", None, shield("navy", "red")),
    ("Second Alarmers Rescue Squad", "SA", R, "0000", None, ov(fire("red", "yellow"), "a yellow square with a red fire-service cross over \"www.SARS.org\"")),
    ("Seton Hill University", "SH", L, "0000", None, ov(word("GRIFFINS", "red"), "a griffin over \"GRIFFINS\"")),
    ("Shippensburg University Alumni", "SU", L, "0000", None, ov(word("SHIPPENSBURG", "navy"), "a red-and-navy pennant over \"SHIPPENSBURG UNIVERSITY\"")),
    ("Sigma Gamma Rho Sorority", "SG", R, "2000", "SIGMA GAMMA RHO SORORITY INC.", greek("ΣΓΡ", "royal blue", "gold")),
    ("Slippery Rock University", "SR", L, "0000", None, word("SRU", "green")),
    ("Sons of the American Legion", "SL", R, "0000", None, seal("gold", "navy")),
    ("South Newtown Twp Vol Fire Co.", "SN", R, "0000", "SOUTH NEWTON TWP VOL FIRE CO", ov(seal("green", "white"), "a round green seal with the Liberty Bell and a hydrant")),
    ("Southampton Fire Company No. 1", "SF", L, "1000", "SOUTHAMPTON FIRE COMPANY NO 1", fire("red", "black", "2")),
    ("Spay and Neuter Assistance Program, Inc.", "SN", L, "0000", "SPAY/NEUTER SAVES LIVES", ov(animal("dog"), "a cartoon dog and cat")),
    ("Sports Car Club of America", "SC", R, "0000", None, seal("black", "white", "SCCA")),
    ("Spring Mill Fire Company No. 1", "SM", R, "0000", "SPRING MILL FIRE COMPANY NO.1", fire("red", "gold", "45")),
    ("Springfield Fire Company", "SF", R, "3000", None, fire("gold", "orange", "44")),
    ("Stat MedEvac", "SM", L, "2000", None, word("STAT|MedEvac", "navy")),
    ("Steel Worker", "SW", L, "0000", None, ov(seal("silver", "white", "Steel"), "a round \"Steel\" emblem with yellow, red and blue four-pointed stars")),
    ("Support Our Troops", "ST", R, "0000", None, ov(thing("flag"), "an American flag behind a soldier's silhouette")),
    ("Susquehanna University", "SU", L, "0000", None, ov(thing("building", "blue"), "a blue classical column")),
    ("Swarthmore Fire & Protective Assn.", "SF", L, "0000", "SWARTHMORE FIRE & PROTECTIVE ASSN.", fire("red", "white")),
    ("Swedeland Volunteer Fire Co. No. 1", "SF", R, "0000", "SWEDELAND VOLUNTEER FIRE CO. NO. 1", thing("keystone", "green")),
    ("Swing Phi Swing Social Fellowship Inc.", "SP", L, "1000", None, greek("ΣΦΣ", "black", "white")),
    ("Tall Cedars of Lebanon", "TC", L, "0000", None, thing("tree", "green")),
    ("Temple University Alumni", "TU", L, "0000", None, ov(word("T", "white", bg="navy"), "a white T on a blue square")),
    ("Therapy Dogs United", "TD", R, "0000", None, ov(thing("paw", "red"), "a red paw print with a heart-shaped pad")),
    ("Thiel College", "TC", R, "0000", None, ov(animal("panther", "navy"), "a snarling tomcat's head in navy and gold")),
    ("Thomas Jefferson University", "TJ", R, "0000", None, ov(seal("light blue", "navy"), "a blue profile of Thomas Jefferson")),
    ("TIM Heroes, Inc.", "TH", L, "0000", "TIM HEROES, INC.", ov(seal("gold", "white"), "a round gold seal reading \"MOVE OVER, SLOW DOWN, SAVE LIVES\"")),
    ("Tinicum Township Fire Company", "TF", R, "0000", None, fire("navy", "gold", "48")),
    ("Trevose Fire Company", "TF", R, "0000", None, shield("red", "gold")),
    ("Trout Unlimited", "TU", L, "4000", None, ov(animal("trout"), "a leaping trout over \"TROUT UNLIMITED\" in green")),
    ("Twin Valley Fire Department", "TV", R, "0000", None, shield("black", "red", "69")),
    ("U.S. Coast Guard Auxiliary", "AX", R, "0000", None, seal("blue", "white")),
    ("U.S. Submarine Veteran, Inc.", "SV", R, "0000", "U.S. SUBMARINE VETERANS INC.", ov(seal("navy", "gold"), "a gold-and-blue submarine badge")),
    ("Union Fire Company No. 1", "UF", R, "0000", "UNION FIRE COMPANY NO. 1", seal("red", "navy", "UFC")),
    ("Union Hose Company of Annville Inc.", "UH", R, "0000", "UNION HOSE COMPANY OF ANNVILLE INC.", shield("silver", "blue")),
    ("United Bowhunters of Pennsylvania", "UB", L, "0000", "UNITED BOWHUNTERS OF PA", seal("brown", "black")),
    ("United Brotherhood of Carpenters", "CU", L, "0000", None, shield("red", "gold")),
    ("University of Notre Dame", "ND", R, "0000", None, seal("navy", "gold", "ND")),
    ("University of Scranton", "US", L, "0000", "THE UNIVERSITY OF SCRANTON", word("S", "purple")),
    ("University of Wisconsin Alumni", "UW", R, "0000", "WISCONSIN ALUMNI ASSOCIATION", ov(word("W", "red"), "a cartoon badger in a red W sweater")),
    ("Upper Gwynedd Township Fire Department", "UG", L, "0000", None, fire("red", "white", "80")),
    ("Ursinus College", "UC", L, "0000", None, shield("red", "gold", "U")),
    ("Valley Forge Military Academy & College Alumnus", "VF", L, "0000", "VALLEY FORGE MILITARY ACADEMY & COLLEGE ALUMNI", ov(crest("red", "navy"), "an eagle over a stars-and-stripes shield")),
    ("Video Game Clubs of America", "VG", L, "0000", "THE VIDEO GAME CLUBS OF AMERICA", word("VGC|USA", "navy")),
    ("Vietnam Vets of America", "VN", L, "0000", None, ov(seal("navy", "gold"), "a round seal with the yellow-and-red Vietnam service ribbon")),
    ("Villanova University", "VU", R, "0000", None, word("V", "navy")),
    ("Virginia Tech", "VT", R, "0000", None, word("VT", "maroon")),
    ("Warwick Twp. Vol. Fire Co. No. 1", "WT", R, "0000", "WARWICK TWP. VOL. FIRE CO. NO.1", shield("blue", "gold")),
    ("Washington & Jefferson College", "WJ", L, "0000", None, ov(word("WASHINGTON|& JEFFERSON", "black"), "a red shield over \"WASHINGTON & JEFFERSON COLLEGE\"")),
    ("Waynesburg University", "WU", R, "0000", None, word("W", "orange")),
    ("West Chester University", "WC", L, "0000", None, animal("ram", "purple")),
    ("West Grove Fire Company", "WG", R, "0000", None, ov(seal("red", "gold"), "a red-and-gold wreath around a fire helmet")),
    ("West Lake Fire Department", "WF", L, "0000", None, shield("red", "black")),
    ("West Manchester Twp. Fire Dept.", "WM", R, "0000", "WEST MANCHESTER TWP FIRE DEPT", seal("navy", "red")),
    ("West Shore EMS", "WS", R, "0000", None, thing("star of life", "navy")),
    ("West Virginia University Alumni", "WV", L, "0000", "WEST VIRGINIA ALUMNI", ov(word("WV", "gold"), "the gold flying WV")),
    ("Western Berks Fire Department", "WB", R, "0000", None, shield("black", "red")),
    ("Westminster College", "WC", L, "0000", None, thing("clock tower", "navy")),
    ("WHYY", "YY", R, "0000", None, seal("blue", "blue", "Y")),
    ("Wilkes University", "WU", L, "2000", None, word("W", "gold")),
    ("William Penn Charter School", "PC", R, "0000", None, seal("green", "white")),
    ("Williamson College of the Trades", "WC", R, "0000", None, seal("navy", "red", "W")),
    ("Wissahickon Fire Company", "WF", R, "0000", None, fire("red", "white", "7")),
    ("Women in Transition Inc.", "WT", R, "0000", "WOMEN IN TRANSITION INC.", seal("pink", "white")),
    ("York College", "YC", R, "0000", "YORK COLLEGE OF PENNSYLVANIA", shield("green", "white", "Y")),
    ("Zeta Phi Beta Sorority", "ZP", R, "0000", "ZETA PHI BETA SORORITY, INC.", greek("ΖΦΒ", "royal blue", "white")),
]


def _register(design, letters, side, serial, tag, emblem):
    tag = tag or design.upper()
    size = 17 if len(tag) <= 22 else 15 if len(tag) <= 30 else 13 if len(tag) <= 38 else 11

    def draw(k):
        if side.startswith("band"):
            band_base(k, tag, letters, emblem[0], side=side[5:], serial=serial)
        else:
            bell_base(k, tag, letters, emblem[0], side=side, serial=serial, tag_size=size)
    drawn(PA, design)(draw)


# Plates applied for directly through PennDOT rather than through an organization, per the catalog.
APPLY = {
    "Emergency Medical Services": "For emergency medical services personnel; the application (Form MV-904SP) is signed by the "
                                  "chief ambulance officer or emergency department director.",
    "Fire Fighter": "For firefighters; the application (Form MV-904SP) is signed by the fire chief.",
    "Steel Worker": "For steelworkers, who apply to PennDOT directly on Form MV-910.",
}


def describe(design, letters, side, serial, tag, emblem):
    """The plate's description, from the same table that draws it."""
    tag = tag or design.upper()
    where = "beside" if side.endswith(R) else "in front of"
    if side.startswith("band"):
        return (f"A white plate with PENNSYLVANIA on a blue band across the top, {emblem[1]} at the left, navy numbers with "
                f"\"{letters}\" stacked {where} them, and \"{tag}\" on a yellow band along the bottom. {APPLY[design]}")
    if design in APPLY:
        return (f"A cream plate with a faint Liberty Bell behind navy numbers, PENNSYLVANIA in red across the top, {emblem[1]} at the "
                f"left, \"{letters}\" stacked {where} the numbers and \"{tag}\" in red along the bottom. {APPLY[design]}")
    return (f"A cream plate with a faint Liberty Bell behind navy numbers, PENNSYLVANIA in red across the top, {emblem[1]} at the "
            f"left, \"{letters}\" stacked {where} the numbers and \"{tag}\" in red along the bottom. It is a special organization "
            f"plate for members and supporters of {design.rstrip('.')}, issued through the organization.")


for _row in ORGS:
    _register(*_row)

_ = (BRUSH, CONDENSED, ellipse, line, poly, star)
