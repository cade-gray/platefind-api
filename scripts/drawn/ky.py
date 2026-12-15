"""Kentucky specialty plates, drawn against the KYTC Plate List app
(secure2.kentucky.gov/kytc/plates/web/, Dec 2026), which shows "a list and
image of all plates".

Kentucky's frame: KENTUCKY in large semi-bold sans capitals centred across
the top between two bolt holes, a thin barcode strip at the top right, a
white PLACE DECAL HERE box at the lower right, the sponsor's picture at the
left and its line along the bottom between two bolt holes. The catalog images
leave the serial off; the drawings put a sample serial in the open middle.

This module holds the frame and helpers and the first half of the Special
License Plates list; `ky_causes.py`, `ky_college.py` and `ky_military.py`
hold the rest. Logos, crests and seals are never traced: each becomes a
generic shape (a ring seal, a shield, a ribbon) in the real mark's colours."""

import math

from kit import (BLOCK, BRUSH, CONDENSED, OLDSERIF, SANS, SCRIPT, SERIF, circle, drawn, ellipse, g, hills, line,
                 path, poly, rect, star, text)
import shapes as sh

KY = "Kentucky"
INK = "#1b1d24"      # the near-black of KENTUCKY on most plates
NAVY = "#1d2f6b"
BLUE = "#1f5a9a"


def ky(design):
    return drawn(KY, design)


# ------------------------------------------------------------------ frame

def frame(k, face="#ffffff", head=INK, size=26, family=SANS, weight="500", ls=1.6, x=150, y=31,
          holes="ring", decal=True, barcode=True, stroke=None, sw=None, under=""):
    """Face, KENTUCKY header, bolt holes, barcode strip and decal box.
    `holes`: "ring" (hollow, light plates), "dot" (white dots, dark plates) or None.
    `under` is drawn before the header (colour bands behind KENTUCKY)."""
    k.face = face
    if under:
        k.add(under)
    k.head("KENTUCKY", y, size, head, family, weight, ls, x=x, fit=164, stroke=stroke, sw=sw)
    if barcode:
        k.add("".join(rect(232 + i * 1.9, 2.2, 1.1 if i % 3 else .6, 3.6, "#2a2a2a") for i in range(28)))
    if holes:
        for hx in (62, 238):
            k.add(hole(hx, 14, holes))
        for hx in (62, 238):
            k.over(hole(hx, 134, holes))
    if decal:
        k.over(decal_box())


def hole(x, y, kind="ring"):
    if kind == "dot":
        return circle(x, y, 2.6, "#ffffff")
    return circle(x, y, 2.6, "#ffffff", stroke="#7d838a", sw=.6)


def decal_box(x=257, y=118, fill="#ffffff"):
    return (rect(x, y, 26, 21, fill, rx=1.5, stroke="#c4c8cc", sw=.4) +
            "".join(text(x + 13, y + 6.4 + i * 5, w, 4, "#2a2a2a", "700", SANS) for i, w in enumerate(("PLACE", "DECAL", "HERE"))))


def num(k, fill=INK, x=180, y=96, size=36, chars=None, sx=.62, family=SANS, stroke=None, sw=None):
    """The sample serial, in the open middle of the plate."""
    k.serial(x, y, size, fill, chars=chars or k.number(3, 3), sx=sx, family=family, ls=1.5, stroke=stroke, sw=sw)


def tag(k, body, fill=INK, size=11, family=SANS, weight="700", y=137, x=150, fit=168, style=None, ls=.4, stroke=None, sw=None):
    k.tag(body, y, size, fill, family, weight, ls, style, x=x, fit=fit, stroke=stroke, sw=sw)


def band(k, fill, y=124, h=18, x=0, w=300):
    """A colour band across the bottom, under the tagline."""
    k.add(rect(x, y, w, h, fill))


# ------------------------------------------------------------------ generic emblems

def seal(cx, cy, r, ring, field="#ffffff", label="", tc=None, dots="#ffffff", inner=None, size=None, family=SERIF):
    """A round seal: ring with dotted lettering, a field, initials or a star."""
    out = circle(cx, cy, r, ring) + circle(cx, cy, r * .72, field)
    out += "".join(circle(cx + r * .86 * math.cos(math.radians(a)), cy + r * .86 * math.sin(math.radians(a)), r * .035, dots)
                   for a in range(-170, 190, 20))
    if inner:
        out += inner
    elif label:
        s = size or min(r * .8, r * 2.6 / max(1, len(label)))
        out += text(cx, cy + s * .36, label, s, tc or ring, "900", family)
    else:
        out += star(cx, cy, r * .42, ring)
    return out


def shield(x, y, w, h, fill, edge=None, sw=2, label="", tc="#ffffff", size=None, family=SERIF):
    """A heater shield with its top-left corner at (x, y)."""
    d = (f"M{x} {y} L{x + w} {y} L{x + w} {y + h * .45} C{x + w} {y + h * .78} {x + w * .7} {y + h * .9} {x + w / 2} {y + h} "
         f"C{x + w * .3} {y + h * .9} {x} {y + h * .78} {x} {y + h * .45} Z")
    out = path(d, fill, stroke=edge, sw=sw if edge else None)
    if label:
        s = size or min(h * .4, w * 1.5 / max(1, len(label)))
        out += text(x + w / 2, y + h * .5 + s * .35, label, s, tc, "900", family)
    return out


def crest(x, y, w=56, h=64, field="#1a1a1a", trim="#d4a83a", quarters=("#d4a83a", "#1a1a1a"), motto="#d4a83a"):
    """A fraternal crest: helm and mantling over a quartered shield and a motto scroll."""
    cx = x + w / 2
    out = (path(f"M{x + 4} {y + 18} C{x - 4} {y + 30} {x + 2} {y + 46} {x + 8} {y + 52} L{cx} {y + 30} Z", trim, .9) +
           path(f"M{x + w - 4} {y + 18} C{x + w + 4} {y + 30} {x + w - 2} {y + 46} {x + w - 8} {y + 52} L{cx} {y + 30} Z", trim, .9) +
           ellipse(cx, y + 9, 8, 9, trim) + rect(cx - 6, y + 7, 12, 3, field))
    out += shield(x + 10, y + 18, w - 20, h - 26, field, trim, 1.6)
    q1, q2 = quarters
    out += (rect(x + 13, y + 21, (w - 26) / 2, (h - 30) * .4, q1) + rect(cx, y + 21 + (h - 30) * .4, (w - 26) / 2 - .5, (h - 30) * .4, q1))
    out += path(f"M{x + 2} {y + h - 6} C{x + 16} {y + h + 2} {x + w - 16} {y + h + 2} {x + w - 2} {y + h - 6} L{x + w - 4} {y + h} "
                f"C{x + w - 16} {y + h + 8} {x + 16} {y + h + 8} {x + 4} {y + h} Z", motto)
    return out


def ribbon(x, y, s=1, c="#ec8cb0"):
    """Awareness ribbon, 30x46 at s=1, top-left at (x, y)."""
    d = "M15 2 C6 2 4 14 10 22 L0 44 L7 46 L15 30 L23 46 L30 44 L20 22 C26 14 24 2 15 2 Z M15 8 C20 8 20 15 15 21 C10 15 10 8 15 8 Z"
    return g(path(d, c), x, y, s)


def ky_map(c="#1f5a9a", opacity=None):
    """Kentucky's outline, 120x50, west at left."""
    d = ("M2 40 L6 34 L10 36 L14 30 L22 32 L26 26 L34 28 L40 22 L50 22 L56 16 L64 18 L72 10 L80 12 L86 6 L96 8 L104 4 "
         "L110 10 L118 14 L116 22 L108 28 L100 34 L90 36 L60 38 L30 42 L14 44 L4 46 Z")
    return path(d, c, opacity)


def stacked(x, y, rows, size, fill, family=SANS, weight="800", lh=1.05, anchor="middle", ls=None, style=None):
    return "".join(text(x, y + i * size * lh, r, size, fill, weight, family, anchor, ls, style) for i, r in enumerate(rows))


def nature_tag(k, fill="#ffffff"):
    """The Kentucky Heritage Land plates' "Nature's Finest" line, between two dots."""
    tag(k, "Nature’s Finest", fill, 17, CONDENSED, "800", y=139)


# ------------------------------------------------------------------ Special License Plates (first half)

@ky("Alpha Kappa Alpha Sorority")
def aka(k):
    frame(k, k.lin([(0, "#5cb848"), (.3, "#f0a2c4"), (1, "#f5a8c8")], x2=1, y2=0))
    k.add(shield(12, 38, 42, 50, "#1f8a4a", "#f2b8d0", 2.2), rect(30, 44, 6, 38, "#f2b8d0"),
          stacked(33, 54, "AKA", 9, "#1f6a3a", SERIF, "900", 1.15),
          path("M6 92 C20 102 46 102 60 92 L62 98 C46 108 20 108 4 98 Z", "#f4f4f0", stroke="#1f6a3a", sw=.6))
    num(k, INK, 184)
    tag(k, "Alpha Kappa Alpha Sorority, Inc.®", INK, 8.5, OLDSERIF, "400", y=131, x=150, style="italic")


@ky("Alpha Phi Alpha")
def alpha_phi_alpha(k):
    frame(k, k.lin([(0, "#0e0e0e"), (.45, "#2a2214"), (1, "#c49a3c")]), "#ffffff", holes="dot")
    k.add(crest(20, 30, 50, 62, "#141414", "#c9a23a", ("#c9a23a", "#141414"), "#c9a23a"))
    num(k, "#ffffff", 184, chars="BDX115")  # the hashed serial spelled a word
    tag(k, "Alpha Phi Alpha", "#141414", 22, SCRIPT, "400", y=136, x=158)


@ky("Alzheimer's")
def alzheimers(k):
    frame(k, "#d9cbe6", "#2b2f6e")
    for a in range(0, 360, 72):
        r = math.radians(a - 90)
        k.add(ellipse(260 + 15 * math.cos(r), 66 + 15 * math.sin(r), 13, 10, "#7a6ac8", rotate=a))
    k.add(circle(260, 66, 6, "#f2c230"), circle(260, 66, 2.6, "#e86a1e"))
    num(k, "#2b2f6e", 150)
    tag(k, "END ALZHEIMER’S", "#2b2f6e", 12, BLOCK, "900")


@ky("Amateur Radio")
def amateur_radio(k):
    frame(k, k.lin([(0, "#ffffff"), (.5, "#ffffff"), (1, "#28b4ea")]), NAVY)
    k.add(path("M44 46 L30 108 M44 46 L58 108 M36 80 L52 80 M33 94 L55 94 M40 64 L48 64 M30 108 L58 108", "none",
               stroke="#141414", sw=2.2), circle(44, 44, 3, "#141414"))
    for r in (8, 13, 18):
        k.add(path(f"M{44 - r} {44 - r * .8} C{44 - r * 1.3} {44 - r * .2} {44 - r * 1.3} {44 + r * .4} {44 - r} {44 + r * .8}", "none", stroke="#141414", sw=1.6),
              path(f"M{44 + r} {44 - r * .8} C{44 + r * 1.3} {44 - r * .2} {44 + r * 1.3} {44 + r * .4} {44 + r} {44 + r * .8}", "none", stroke="#141414", sw=1.6))
    num(k, NAVY, 176)
    tag(k, "Amateur Radio Operator", "#f2d23a", 15, CONDENSED, "800", stroke=NAVY, sw=.4)


@ky("American Saddlebred")
def saddlebred(k):
    frame(k, k.lin([(0, "#7aa25a"), (.25, "#dfe8d8"), (.45, "#ffffff"), (1, "#ffffff")], x2=1, y2=0))
    k.add(g(sh.horse_standing("#16141c"), 84, 40, -.76, sy=.86))
    num(k, INK, 184)
    tag(k, "AMERICAN SADDLEBRED", INK, 12, SANS, "800", y=136, x=150)


@ky("Appalachian Valley Autism")
def ava(k):
    frame(k, k.lin([(0, "#ffffff"), (.5, "#f8f8e6"), (1, "#c9e07a")]), "none")
    colours = ("#e8322a", "#f2c230", "#2f9ad8", "#3aa84a", "#e8322a", "#2f6fd0")
    for i, (x, y) in enumerate(((10, 14), (34, 10), (262, 12), (286, 24), (290, 70), (292, 110), (14, 140), (290, 140))):
        k.add(sh.puzzle(x, y, 7, colours[i % 6], rot=i * 40))
    for i, ch in enumerate("KENTUCKY"):
        k.add(text(98 + i * 15.5, 32, ch, 27, colours[i % 6], "800", SANS))
    k.add(text(14, 52, "AVA Center", 11, NAVY, "600", SANS, "start"),
          text(14, 58, "Appalachian Valley Autism Center", 3.4, NAVY, "400", SANS, "start"),
          path("M14 92 C18 74 32 70 46 78 C60 70 74 74 78 92 C70 108 22 108 14 92 Z", "#e8b48a"),
          sh.puzzle(46, 80, 8, "#2f9ad8", 20), sh.puzzle(38, 84, 6, "#f2c230", -10), sh.puzzle(56, 82, 6, "#3aa84a", 30))
    num(k, NAVY, 186)
    k.over(text(48, 130, "✝PIKEVILLE", 12, NAVY, "900", SANS, "start", style="italic"),
           text(52, 137, "MEDICAL CENTER", 6.4, NAVY, "800", SANS, "start", style="italic"))


@ky("Autism Awareness")
def autism(k):
    frame(k)
    k.add(sh.puzzle(26, 42, 13, "#1fa0b0", 10), sh.puzzle(40, 70, 14, "#e8402a", -15), sh.puzzle(14, 78, 10, "#2f5ad0", 5),
          sh.puzzle(30, 112, 13, "#f2e02a", 25), sh.puzzle(270, 22, 11, "#2f6fd0", -20), sh.puzzle(212, 128, 8, "#e8402a", 15))
    num(k, INK, 178)
    tag(k, "AUTISM AWARENESS", "#2f6fd0", 13, SERIF, "400", y=136, x=146, fit=150)


@ky("Bardstown Community")
def bardstown(k):
    k.face = k.lin([(0, "#a8632a"), (.5, "#d99a5a"), (1, "#b8743a")], x2=1, y2=0)
    k.add(path("M0 0 L300 0 L300 34 C220 22 80 22 0 34 Z", "#141414"),
          path("M0 0 L300 0 L300 6 C220 -2 80 -2 0 6 Z", "#3a2a1a"))
    for x in range(30, 300, 34):
        k.add(line(x, 30, x + 2, 150, "#8a4a1a", 1.2, .6))
    k.add(circle(20, 30, 4, "#e8a060"), circle(32, 26, 4, "#e8a060"))
    frame(k, k.face, "#e8a060", holes="dot")
    num(k, "#2a1608", 160)
    k.over(text(150, 130, "—BARDSTOWN—", 9, "#141414", "800", SERIF, ls=1.4),
           text(150, 137, "BOURBON CAPITAL OF THE WORLD®", 5.6, "#141414", "800", SERIF))


@ky("Be Kind")
def be_kind(k):
    frame(k, k.lin([(0, "#ffffff"), (.5, "#ffffff"), (1, "#7cc4ee")]))
    k.add(path("M0 0 L56 0 C52 40 64 90 96 150 L0 150 Z", "#0d2250"), circle(50, 70, 32, "#1f63c4", stroke="#ffffff", sw=1.8),
          text(50, 70, "BE", 24, "#ffffff", "900", SANS), text(50, 90, "KIND", 15, "#ffffff", "800", SANS),
          g(ky_map("#7cc4ee"), 32, 96, .2))
    num(k, NAVY, 192)
    k.over(circle(110, 133, 7, "#1f63c4"), text(110, 137, "BE", 8, "#ffffff", "900", SANS),
           text(176, 137, "THE DIFFERENCE", 11, NAVY, "800", SANS))


@ky("Beautify the Bluegrass")
def beautify(k):
    k.face = k.rad([(0, "#cfe8f2"), (.35, "#1f7aa0"), (1, "#0b2a44")], cx=.42, cy=.5, r=.7)
    for i in range(7):
        k.add(rect(0, i * 6, 48 - i * 3, 3, "#d02a2a" if i % 2 == 0 else "#ffffff"))
    k.add(rect(0, 0, 22, 18, "#1f3a8a"), "".join(star(4 + (j % 4) * 5, 3 + (j // 4) * 5, 1.4, "#ffffff") for j in range(12)),
          path("M0 150 L0 134 C40 128 120 132 300 130 L300 150 Z", "#16301a"),
          "".join(line(x, 136, x + (x % 5) - 2, 124 - x % 9, "#16301a", 1.2) for x in range(2, 300, 5)),
          g(sh.horse_standing("#0a0a0a"), 4, 58, .78), g(sh.horse_standing("#0a0a0a"), 64, 88, .5))
    frame(k, k.face, "#ffffff", holes="dot")
    num(k, "#ffffff", 196, stroke="#0b2a44", sw=.4)
    tag(k, "Beautify the Bluegrass", "#ffffff", 13, OLDSERIF, "400", x=150)


@ky("Blackout")
def blackout(k):
    frame(k, "#0b0b0b", "#ffffff", holes="dot")
    k.add(g(ky_map("#2a2a2a"), 30, 44, 2.0))
    num(k, "#ffffff", 160, 92)
    nature_tag(k)


@ky("Bobcat")
def bobcat(k):
    frame(k, k.lin([(0, "#e6eef4"), (.6, "#9ab8d4"), (1, "#7a9ab8")]), "#eef2f6", stroke="#5a6a7a", sw=.6)
    k.add(mountains_soft(k), path("M0 150 L0 100 C10 90 30 92 44 104 L58 150 Z", "#9a9aa0"),
          path("M12 100 C8 80 10 54 18 44 L16 32 L22 38 L28 32 L28 44 C36 56 38 82 34 100 Z", "#c8a46a"),
          "".join(circle(16 + (i * 7) % 18, 52 + (i * 11) % 44, 1.2, "#5a3a1a") for i in range(16)),
          circle(20, 46, 1.4, "#1a1a1a"), circle(26, 46, 1.4, "#1a1a1a"))
    num(k, "#2a3a4a", 180)
    nature_tag(k)


def mountains_soft(k):
    return (path("M40 110 C80 70 120 80 160 60 C200 44 240 70 300 56 L300 150 L40 150 Z", "#b8cce0", .6))


@ky("Breast Cancer Awareness")
def breast_cancer(k):
    frame(k, k.rad([(0, "#ffffff"), (.6, "#fde4ec"), (1, "#f4b4ca")], cx=.6, cy=.4, r=.8), BLUE)
    k.add(path("M44 40 C20 40 14 78 30 102 L8 150 L22 150 L40 116 L60 150 L74 150 L52 102 C68 78 66 40 44 40 Z "
               "M44 52 C58 54 56 78 42 98 C30 78 30 54 44 52 Z", "#f28ab0", .9))
    num(k, BLUE, 184)
    tag(k, "Driving for a Cure", BLUE, 15, SANS, "500", y=138)


@ky("Breeders' Cup")
def breeders_cup(k):
    frame(k, "#4a2a7a", "#ffffff", holes="dot")
    k.add(path("M14 50 C22 34 46 30 62 40 L70 52 L62 54 L58 48 C48 44 34 46 26 56 Z", "none", stroke="#ffffff", sw=1.4),
          path("M18 56 C26 44 42 42 54 48", "none", stroke="#ffffff", sw=1),
          text(42, 70, "BREEDERS’", 9.5, "#ffffff", "400", SERIF), text(42, 80, "CUP", 9.5, "#ffffff", "400", SERIF))
    num(k, "#ffffff", 184)


@ky("Butterfly")
def butterfly(k):
    k.face = k.lin([(0, "#a8c8e8"), (.5, "#e4eef0"), (1, "#c8d8a8")])
    k.add(hills(104, "#7ea05a", 6, 0, .8), path("M0 150 L0 118 C60 110 180 116 300 112 L300 150 Z", "#4a7a2a"),
          "".join(line(x, 150, x + (x % 7) - 3, 112 - x % 13, "#2f5a1f", 1.1) for x in range(0, 300, 4)))
    for x, y in ((50, 84), (60, 96), (42, 100), (66, 82)):
        k.add(circle(x, y, 6, "#d8327a"))
    k.add(g(path("M0 0 C-14 -16 -26 -6 -20 8 C-26 18 -10 24 0 6 C10 24 26 18 20 8 C26 -6 14 -16 0 0 Z", "#f28a1e",
                 stroke="#141414", sw=1.6), 34, 52, 1.0, rotate=-20), line(34, 44, 34, 60, "#141414", 1.6))
    frame(k, k.face, "#ffffff", stroke="#7a9ab8", sw=.4)
    num(k, "#2a3a2a", 184)
    nature_tag(k)


@ky("Child Victims")
def child_victims(k):
    frame(k, "#9fd0ee", INK)
    for i, (w, c) in enumerate((("CHILD", "#e8322a"), ("VICTIMS'", "#f27a1e"), ("TRUST", "#f2c230"), ("FUND", "#3a9a3a"))):
        k.add(text(268, 60 + i * 12, w, 12, c, "900", SANS, style="italic", rotate=-18))
    num(k, INK, 150)
    tag(k, "I Care About Kids", "#e8322a", 15, BRUSH, "400", x=154)


@ky("Choose Life")
def choose_life(k):
    frame(k, "#f2e08c", "#d22a2a")
    for cx, cy, hair in ((28, 82, "#2a3a8a"), (56, 92, "#2a3a8a")):
        k.add(circle(cx, cy, 15, "none", stroke=hair, sw=4), circle(cx, cy, 13, "#f2d23a"),
              circle(cx - 4, cy - 3, 1.4, "#141414"), circle(cx + 4, cy - 3, 1.4, "#141414"),
              path(f"M{cx - 6} {cy + 4} C{cx - 2} {cy + 9} {cx + 2} {cy + 9} {cx + 6} {cy + 4}", "none", stroke="#141414", sw=1.2))
    k.add(path("M60 74 L54 68 L60 70 L66 68 Z", "#d22a2a"))
    num(k, "#d22a2a", 184)
    tag(k, "Choose life", "#d22a2a", 22, BRUSH, "400", x=148)


@ky("Colon Cancer Prevention")
def colon_cancer(k):
    frame(k)
    k.add(path("M40 20 C30 24 28 40 40 52 L20 88 L36 82 L44 104 L52 80 L70 76 L52 60 C64 44 56 24 40 20 Z "
               "M42 30 C50 32 50 44 44 50 C36 42 36 32 42 30 Z", "#1f4fa8"))
    band(k, "#1f4fa8", 122, 22, 6, 288)
    num(k, NAVY, 180, 96)
    k.over(text(150, 131, "PREVENT COLON CANCER…", 8.5, "#ffffff", "800", SANS), text(150, 139, "GET SCREENED!", 8.5, "#ffffff", "800", SANS))


@ky("Congenital Heart Disease")
def chd(k):
    frame(k, k.lin([(0, "#ffffff"), (.6, "#ffffff"), (1, "#bfe0f2")]), "#d82a2a")
    k.add(path("M0 118 C80 108 200 128 300 112 L300 124 C200 138 80 120 0 128 Z", "#f2b8c8"),
          path("M0 126 C80 118 200 136 300 122 L300 130 C200 144 80 128 0 134 Z", "#bcd4ee"),
          g(path("M30 52 C8 38 2 26 4 16 C6 6 16 2 24 6 C27 8 29 10 30 12 C31 10 33 8 36 6 C44 2 54 6 56 16 C58 26 52 38 30 52 Z", "#1f4fa8"), 18, 60, .8),
          path("M54 64 C48 76 44 88 52 104", "none", stroke="#d82a2a", sw=4), path("M22 80 L32 80 L36 72 L40 88 L44 80 L54 80", "none", stroke="#ffffff", sw=1.4),
          text(42, 50, "CONGENITAL HEART DISEASE", 4.6, NAVY, "800", SANS))
    num(k, NAVY, 188)
    tag(k, "TOGETHER WE FIGHT", NAVY, 12, SANS, "900", y=140)


@ky("Crusade for Children")
def crusade(k):
    frame(k, k.lin([(0, "#ffffff"), (.6, "#e8ecf2"), (1, "#aab8cc")]), NAVY)
    band(k, NAVY, 124, 20, 6, 288)
    k.add(circle(48, 78, 30, "#ffffff", stroke=NAVY, sw=1.2),
          path("M40 100 C34 92 34 74 40 64 C46 54 60 56 62 66 L66 76 L62 78 C64 86 60 94 56 96 L56 104 Z", NAVY),
          text(48, 52, "WHAS CRUSADE", 6, NAVY, "900", SERIF), text(48, 112, "FOR CHILDREN", 6, NAVY, "900", SERIF))
    num(k, NAVY, 190)
    tag(k, "WHASCRUSADE.ORG", "#ffffff", 11, SANS, "800", y=139, x=166)


@ky("Curing Childhood Cancer")
def curing_cancer(k):
    frame(k, k.lin([(0, "#ffffff"), (1, "#fbd99a")]), BLUE)
    k.add(g(ky_map("#2a5ad0"), 8, 58, .62), sh.sun_rays(26, 60, 8, 16, "#f2c230", 0, 360, 12, 1.6), circle(26, 60, 7, "#f2c230"))
    for x, y in ((60, 56), (72, 66), (52, 74)):
        k.add(path(f"M{x} {y} l-4 -8 l3 -1 l2 6 l1 -9 l3 0 l0 9 l2 -8 l3 1 l-2 9 l4 -5 l2 2 l-6 8 Z", "#f2c230"),
              g(sh.heart("#f2c230", "#f2c230"), x - 3, y + 2, .12))
    num(k, NAVY, 184)
    tag(k, "Curing Childhood Cancer", INK, 14, BRUSH, "400", x=150)


@ky("Delta Sigma Theta")
def delta(k):
    frame(k, "#a51f2e", "#ffffff", holes="dot")
    k.add(rect(10, 34, 62, 92, "#ffffff"), seal(41, 72, 22, "#a51f2e", "#ffffff", inner=path("M33 84 L41 58 L49 84 Z", "#a51f2e")),
          text(41, 116, "ΔΣΘ", 13, "#a51f2e", "700", SERIF))
    num(k, "#ffffff", 190)
    k.over(text(176, 128, "Delta Sigma Theta Sorority, Inc.", 9, "#ffffff", "400", OLDSERIF, style="italic"),
           text(176, 137, "Sisterhood, Scholarship, Service", 6.4, "#ffffff", "400", OLDSERIF, style="italic"))


@ky("Down Syndrome Kentucky")
def down_syndrome(k):
    frame(k, "#ffffff", NAVY)
    for y in (24, 46, 68):
        k.add(path(f"M14 {y + 14} L28 {y} L42 {y + 14} L36 {y + 14} L28 {y + 6} L20 {y + 14} Z", "#f6e8a0"))
    k.add(path("M240 40 C226 40 226 60 240 60 L240 74 C226 74 226 94 240 94 C254 94 254 74 240 74", "#2f6fd0"),
          rect(240, 40, 14, 34, "#2f6fd0"), rect(240, 74, 14, 20, "#f2c230"), circle(254, 92, 8, "#f2c230"),
          g(sh.heart("#2fb4e8", "#2fb4e8"), 252, 24, .22), text(258, 34, "21", 5, "#ffffff", "800", SANS),
          text(246, 106, "DOWN SYNDROME", 6.6, "#2f6fd0", "800", SANS), text(246, 113, "AWARENESS™", 5.4, "#2f6fd0", "600", SANS))
    band(k, "#1f63c4", 122, 16, 6, 248)
    num(k, NAVY, 140)
    tag(k, "downsyndromeky.org", "#ffffff", 11, SANS, "700", y=134, x=130)


@ky("Ducks Unlimited")
def ducks(k):
    k.face = "#ffffff"
    k.add(rect(0, 0, 66, 66, k.lin([(0, "#1f3a6a"), (1, "#c8d4e4")])),
          text(33, 22, "DUCKS", 8.5, "#ffffff", "400", SERIF), text(33, 34, "UNLIMITED", 7.4, "#ffffff", "400", SERIF),
          path("M18 132 C10 118 12 92 28 86 C38 82 48 86 50 94 L64 98 L50 102 C46 112 40 116 30 118 C40 122 52 120 60 116",
               "none", stroke="#c8a85a", sw=4))
    frame(k, "#ffffff", "#1f5a2a", x=174)
    num(k, "#1f5a2a", 184)
    tag(k, "CONSERVE WETLANDS", "#1f5a2a", 11, SANS, "800", y=124, x=176)


@ky("Emergency Management")
def emergency_management(k):
    frame(k, "#ffffff", BLUE)
    k.add(circle(42, 76, 30, "#ffffff", stroke="#d42a2a", sw=5), circle(42, 76, 22, "#1f4fa8"),
          g(ky_map("#ffffff"), 24, 64, .3), text(42, 86, "EM", 19, "#d42a2a", "900", SANS, style="italic", stroke="#ffffff", sw=1.2),
          text(42, 51, "EMERGENCY", 5, "#d42a2a", "800", SANS), text(42, 104, "MANAGEMENT", 5, "#d42a2a", "800", SANS))
    num(k, NAVY, 184)
    tag(k, "EMERGENCY MANAGEMENT", "#d42a2a", 12, CONDENSED, "800", y=136)


@ky("EMS Memorial")
def ems_memorial(k):
    frame(k, k.lin([(0, "#ffffff"), (.7, "#ffffff"), (1, "#c4cce4")]), "#2a4a6a")
    k.add(poly([(14, 22), (34, 12), (54, 28), (58, 120), (14, 132)], "#e8e8ea", stroke="#9a9a9e", sw=.8),
          path("M20 40 L40 30 M18 70 L44 50 M24 110 L52 90", "none", stroke="#b8b8bc", sw=.6),
          path("M38 34 C56 52 56 96 38 116 C22 96 22 52 38 34 Z", "#ffffff"),
          star(38, 74, 13, "#1f7ac4", .5, points=6), line(38, 64, 38, 84, "#ffffff", 1.4))
    num(k, "#2a4a6a", 184)
    tag(k, "KENTUCKY EMS MEMORIAL", "#2a4a6a", 11.5, SANS, "800", y=135)


@ky("Firefighters")
def firefighters(k):
    frame(k, "#0e0e0e", "#d82a2a", holes="dot")
    for i in range(6):
        k.add(star(14 + i * 12, 14 + (i % 2) * 8, 4, "#e8e8e8"), star(222 + i * 12, 14 + (i % 2) * 8, 4, "#e8e8e8"))
    for i in range(5):
        k.add(rect(0, 70 + i * 9, 60, 4, "#8a8a8a" if i % 2 else "#4a4a4a"))
    k.add(g(sh.maltese_cross("#1f3a8a", "#ffffff"), 52, 52, .95), circle(80, 80, 14, "#d82a2a", stroke="#ffffff", sw=1),
          band_rect(0, 124, 300, 14, "#d82a2a"))
    num(k, "#ffffff", 196)
    tag(k, "FIREFIGHTER", "#ffffff", 13, SANS, "900", y=136, ls=1.6)


def band_rect(x, y, w, h, fill):
    return rect(x, y, w, h, fill)


@ky("Fraternal Order of Police")
def fop(k):
    frame(k, "#0b0b0b", "#1f5ab8", holes=None)
    k.add(star(48, 78, 30, "#f2c230", .5), circle(48, 78, 14, "#1f3a8a"), circle(48, 78, 9, "#e8e8e8"),
          text(48, 60, "F", 8, "#1f3a8a", "900", SERIF), text(30, 84, "O", 8, "#1f3a8a", "900", SERIF), text(66, 84, "P", 8, "#1f3a8a", "900", SERIF),
          rect(0, 142, 300, 3, "#1f5ab8"))
    num(k, "#ffffff", 186)
    tag(k, "FRATERNAL ORDER OF POLICE", "#f2c230", 9, SANS, "800", y=134)


@ky("Friend of KY Agriculture")
def agriculture(k):
    k.face = k.lin([(0, "#cfe6f6"), (.4, "#f4efd0"), (1, "#c8b45a")])
    k.add(path("M0 90 C60 70 140 86 300 72 L300 150 L0 150 Z", "#a8c46a"), path("M0 112 C80 96 200 116 300 100 L300 150 L0 150 Z", "#7aa040"),
          "".join(line(0, 100 + i * 8, 300, 92 + i * 9, "#d8c060", .8, .7) for i in range(6)))
    for i in range(7):
        k.add(rect(214 + i * 0, 4 + i * 6, 86, 3, "#d02a2a" if i % 2 == 0 else "#ffffff"))
    k.add(rect(240, 4, 30, 18, "#1f3a8a"))
    frame(k, k.face, INK)
    k.add(path("M12 50 C30 36 74 36 92 48 C74 60 30 60 12 50 Z", "#ffffff", stroke="#1f6a3a", sw=1.4),
          text(52, 50, "Kentucky", 9, "#1f3a8a", "800", SANS, style="italic"), text(56, 58, "Proud", 8, "#2f8a3a", "800", SANS, style="italic"),
          circle(32, 86, 14, "#f2c230", stroke="#1f3a8a", sw=1.2), text(32, 89, "FFA", 6, "#1f3a8a", "900", SANS),
          "".join(g(path("M0 -9 C6 -9 9 -6 9 0 C9 6 6 9 0 9 C-6 9 -9 6 -9 0 C-9 -6 -6 -9 0 -9 Z", "#2f9a3a"), 74 + dx, 86 + dy, .9)
                  for dx, dy in ((-8, -8), (8, -8), (-8, 8), (8, 8))))
    num(k, INK, 196)
    tag(k, "Friend of KY Agriculture", "#ffffff", 14, OLDSERIF, "700", style="italic", x=150, stroke="#6a5a1a", sw=.3)


@ky("Friends of Coal")
def friends_of_coal(k):
    frame(k, "#000000", "#ffffff", holes="dot")
    k.add(ellipse(50, 80, 34, 22, "#ffffff", ), ellipse(50, 80, 31, 19, "none"),
          path("M20 88 C36 102 70 100 82 80", "none", stroke="#0b1a4a", sw=2.4),
          text(54, 78, "Friends", 11, "#1f3a8a", "800", SANS), text(44, 89, "of Coal", 9.5, "#1f3a8a", "800", SANS))
    num(k, "#ffffff", 190)
    tag(k, "Coal Keeps the Lights On!", "#f2d23a", 15, BLOCK, "400", x=150, fit=160)


@ky("Governor's Office of Music")
def office_music(k):
    frame(k, k.lin([(0, "#ffffff"), (.5, "#f0f6fa"), (1, "#a8cdea")]), BLUE)
    k.add(g(sh.guitar("#a8c8e8", "#3a5a8a", "#3a3a3a"), 52, 36, .42, rotate=80),
          path("M8 30 C30 20 50 26 70 20", "none", stroke="#3a3a3a", sw=.8), path("M8 36 C30 26 50 32 70 26", "none", stroke="#3a3a3a", sw=.8),
          "".join(circle(14 + i * 12, 28 - (i % 3) * 3, 1.8, "#3a3a3a") for i in range(5)),
          text(14, 126, "TEAM", 5.5, "#4a5a7a", "600", SANS, "start"), text(14, 132, "KENTUCKY", 5.5, "#1f3a6a", "900", SANS, "start"),
          text(256, 22, "GOVERNOR’S", 4.6, "#4a5a7a", "600", SANS), text(256, 28, "OFFICE OF MUSIC", 4.6, "#4a5a7a", "600", SANS))
    num(k, NAVY, 180)
    tag(k, "SOUNDS LIKE HOME", "#1f4a7a", 13, SANS, "800", y=136, x=158)


@ky("Governor's Office of Recreation")
def office_recreation(k):
    frame(k, "#6a7a5a", "#ffffff", holes="dot")
    for i in range(6):
        k.add(path(f"M{60 + i * 40} 150 C{80 + i * 40} 120 {40 + i * 40} 80 {90 + i * 40} 40", "none", stroke="#7a8a6a", sw=1))
    k.add(circle(42, 74, 30, k.lin([(0, "#f28a3a"), (.45, "#f8d8a0"), (.5, "#7a8a6a"), (1, "#3a4a3a")])),
          path("M14 80 C24 70 32 76 42 66 C52 74 60 70 70 78 L72 90 L12 90 Z", "#4a5a3a"),
          text(16, 124, "TEAM", 5, "#e8e8e8", "600", SANS, "start"), text(16, 130, "KENTUCKY", 5.5, "#ffffff", "900", SANS, "start"),
          text(270, 20, "OFFICE OF", 4.4, "#e8e8e8", "600", SANS), text(270, 26, "OUTDOOR RECREATION", 4.4, "#e8e8e8", "600", SANS))
    num(k, "#ffffff", 182)
    tag(k, "CHOOSE ADVENTURE", "#ffffff", 13, SANS, "800", y=138, x=160)


@ky("Horse Council")
def horse_council(k):
    k.face = k.lin([(0, "#4a8ad4"), (.35, "#e8f0f8"), (1, "#ffffff")])
    k.add(g(sh.horse_head("#a8622a", "#ffffff"), -6, 26, 1.25),
          "".join(line(x, 150, x + (x % 5) - 2, 124 - x % 11, "#4a8a2a", 1.2) for x in range(150, 300, 3)))
    frame(k, k.face, INK)
    num(k, INK, 184)
    tag(k, "KY HORSE COUNCIL", INK, 15, OLDSERIF, "400", y=139, x=150)


@ky("I Support Veterans")
def support_veterans(k):
    k.face = "#ffffff"
    for i in range(7):
        k.add(path(f"M0 {50 + i * 12} C60 {40 + i * 12} 120 {70 + i * 10} 300 {60 + i * 8} L300 {66 + i * 8} C120 {76 + i * 10} 60 {46 + i * 12} 0 {56 + i * 12} Z",
                   "#d84a4a", .55))
    k.add(rect(0, 0, 300, 150, k.rad([(0, "#ffffff"), (.45, "#ffffff", .9), (1, "#ffffff", 0)], cx=.55, cy=.5, r=.5)),
          path("M0 0 L90 0 C70 20 40 40 0 50 Z", "#2a3a8a", .85))
    for x, y in ((14, 14), (40, 10), (24, 34), (62, 22)):
        k.add(star(x, y, 6, "#ffffff"))
    frame(k, k.face, BLUE, stroke="#ffffff", sw=.6)
    num(k, NAVY, 184)
    tag(k, "I SUPPORT VETERANS", "#1f3a8a", 12.5, SANS, "900", y=136)


@ky("Kappa Alpha Psi")
def kappa(k):
    frame(k, "#f2eedc", INK)
    k.add(shield(20, 42, 40, 46, "#ffffff", "#a51f2e", 2), rect(22, 44, 18, 20, "#a51f2e"), rect(40, 64, 18, 20, "#f2c230"),
          path("M8 88 C24 98 56 98 72 88 L72 96 C56 106 24 106 8 96 Z", "#a51f2e"), circle(40, 36, 6, "#f2c230"),
          text(40, 116, "ΦΝΠ", 8, "#a51f2e", "700", SERIF))
    num(k, INK, 184)
    k.over(text(176, 128, "KAPPA ALPHA PSI FRATERNITY, INC.", 7.6, "#a51f2e", "700", SERIF),
           text(176, 135, "ACHIEVEMENT IN EVERY FIELD OF HUMAN ENDEAVOR", 4.4, "#a51f2e", "400", SERIF))


@ky("Keeneland Association")
def keeneland(k):
    frame(k, k.lin([(0, "#2a5a3e"), (1, "#173a28")]), "#ffffff", holes="dot")
    k.add(g(sh.horse_running("#ffffff"), 8, 52, .64), path("M40 52 C44 46 50 46 52 50 L46 56 Z", "#ffffff"), circle(48, 45, 2.4, "#ffffff"),
          text(44, 103, "KEENELAND", 10.5, "#ffffff", "400", SERIF))
    num(k, "#ffffff", 190)


@ky("KEEP Foundation")
def keep(k):
    frame(k)
    k.add(g(sh.horse_head("#4a2412", "#6a3a1e"), -4, 22, 1.32), path("M30 70 L48 66 L56 78 L40 84 Z", "none", stroke="#c82a2a", sw=1.6), text(18, 128, "SEATTLE", 3.6, INK, "400", SCRIPT), text(18, 132, "SLEW", 3.6, INK, "400", SCRIPT))
    num(k, INK, 184)
    k.over(text(152, 125, "KEEP • FOUNDATION", 8, INK, "800", SANS),
           text(150, 137, "www.HORSESWORK.com", 11, NAVY, "900", BLOCK, fit=110))


@ky("Kentuckians for the Arts")
def kfta(k):
    frame(k, "#0b0b0b", "#ffffff", holes="dot")
    for i, c in enumerate(("#e8322a", "#f28a1e", "#f2d23a", "#3ab04a", "#2f9ad8", "#4a3aa8", "#b03aa8", "#e8327a")):
        a0, a1 = math.radians(i * 45), math.radians(i * 45 + 45)
        k.add(path(f"M{36 + 10 * math.cos(a0):.1f} {58 + 10 * math.sin(a0):.1f} L{36 + 22 * math.cos(a0):.1f} {58 + 22 * math.sin(a0):.1f} "
                   f"A22 22 0 0 1 {36 + 22 * math.cos(a1):.1f} {58 + 22 * math.sin(a1):.1f} L{36 + 10 * math.cos(a1):.1f} {58 + 10 * math.sin(a1):.1f} "
                   f"A10 10 0 0 0 {36 + 10 * math.cos(a0):.1f} {58 + 10 * math.sin(a0):.1f} Z", c))
    k.add(stacked(32, 104, ("ARTS", "CHANGE", "LIVES"), 11, "#ffffff", BRUSH, "400", 1.05))
    num(k, "#ffffff", 186)
    tag(k, "KENTUCKIANS FOR THE ARTS", "#ffffff", 9, SANS, "500", y=136, x=168, ls=1)


@ky("Kentucky Beekeepers")
def beekeepers(k):
    frame(k, "#1c1c1c", "#ffffff", holes="dot")
    k.add(g(sh.bee("#c8962a", "#3a2a14", "#e8e8e8"), 12, 50, 2.0))
    num(k, "#ffffff", 186)
    tag(k, "Protect Kentucky Bees", "#ffffff", 14, OLDSERIF, "700", style="italic", x=150)


@ky("Kentucky C.O.P.S.")
def cops(k):
    frame(k, "#0b0b0b", "#ffffff", holes="dot")
    k.add(g(ky_map("#1f5ad0"), 4, 40, .78), circle(48, 80, 26, "#ffffff", stroke="#1f5ad0", sw=4),
          path("M34 72 L62 72 L48 96 Z", "#1f5ad0"), text(48, 72, "C.O.P.S.", 7, "#1f5ad0", "900", SANS),
          "".join(star(41 + i * 5, 80, 1.6, "#ffffff") for i in range(3)))
    num(k, "#ffffff", 190)
    tag(k, "KENTUCKY C.O.P.S.", "#ffffff", 16, CONDENSED, "800", y=139, x=166)
