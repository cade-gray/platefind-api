"""Mississippi specialty plates, drawn against the Department of Revenue's
specialty plate gallery (dor.ms.gov/motor-vehicle/available-license-plates/
specialty-license-plates), and the frame every Mississippi module shares.

The frame: a white plate in a thin grey rim with MISSISSIPPI across the top in
an old-style serif whose middle letters loop below the line, a tall condensed
serial, the plate's two-letter code stacked at the right, the sponsor's emblem
at the left and its words along the bottom between a dark MONTH tab at the
lower left and a YEAR box at the lower right. A county box (or 00) sits at the
top right.

Serial convention: the references print 0000 (sometimes 000, 00000, or a
letter in place). We keep each reference's pattern and fill its zeros with a
stable sample from k.number(n). Scan marks and embossing are left out."""

from kit import (BLOCK, BRUSH, CONDENSED, OLDSERIF, SANS, SCRIPT, SERIF, SLAB, circle, drawn, ellipse, g, line, path,
                 poly, rect, star, text, W)
from al_military import army_seal, navy_seal, eagle_globe_anchor, coast_guard, pendant, ribbon_drape
from la import ring_seal, seal_at, wheelchair, us_flag, wave_flag

MS = "Mississippi"
INK = "#1f2433"
NAVY = "#1f3170"
BLUE = "#2a4fa0"
RED = "#c4202e"
GREEN = "#1f6a3a"
FACE = "#f7f8f6"
RIM = "#9ea4ab"


def ms(design):
    return drawn(MS, design)


# ---------------------------------------------------------------- shared frame

def head(k, fill=INK, y=29, size=27, x=152, body="MISSISSIPPI", loops=True):
    """MISSISSIPPI in a heavy old-style serif, the S's of its middle trailing
    into a chain of interlocking loops below the line."""
    k.over(text(x, y, body, size, fill, "700", OLDSERIF, ls=-.4, fit=136))
    if loops:
        k.over("".join(ellipse(x - 26 + i * 13, y + 3.5, 8.5, 6.2, "none") for i in range(5)).replace(
            'fill="none"', f'fill="none" stroke="{fill}" stroke-width="1.3"'))


def serial(k, pat="0000", x=170, y=112, fill=INK, size=88, fit=None, family=CONDENSED, weight="700", stroke=None,
           sw=None):
    """The serial: zeros in pat become sample digits, other characters stay."""
    digits = iter(k.number(pat.count("0")))
    body = "".join(next(digits) if c == "0" else c for c in pat)
    fit = fit or {2: 60, 3: 110, 4: 146, 5: 170, 6: 184}.get(len(pat), 170)
    k.top.insert(0, text(x, y, body, size, fill, weight, family, fit=fit, stroke=stroke, sw=sw))


def code(k, cd, x=268, top=44, bottom=100, fill=INK, family=SANS, weight="800"):
    """The stacked code, one line per '|' part (or per letter if no '|')."""
    rows = cd.split("|") if "|" in cd else list(cd)
    n = len(rows)
    gap = 4
    cap = (bottom - top - gap * (n - 1)) / n
    size = round(cap / .72, 1)
    for i, r in enumerate(rows):
        base = top + cap * (i + 1) + gap * i
        k.over(text(x, round(base, 1), r, size, fill, weight, family, sx=.86 if len(r) < 2 else .78,
                    fit=30 if len(r) > 1 else None))


def frame(k, face=FACE, rim=RIM, county="box", month=True, year=True, year_c=NAVY):
    k.face = face
    k.add(rect(3, 3, W - 6, 144, "none", 8, stroke=rim, sw=1.6))
    if county == "box":
        k.over(rect(256, 10, 28, 13, "none", 1.5, stroke="#9aa0a8", sw=.7), text(270, 19, "COUNTY", 5, "#7a808a", "700"))
    elif county:
        k.over(text(272, 26, county, 15, INK, "500", SANS))
    if month:
        k.over(rect(12, 125, 22, 9, "#3a3d44", 1), text(23, 131.6, "MONTH", 4.6, "#ffffff", "700"))
    if year:
        k.over(rect(258, 123, 28, 14, year_c, 1.5), text(272, 132, "YEAR", 5, "#ffffff", "700"))


def tag(k, body, fill=RED, size=12, family=SERIF, weight="700", y=132, x=150, fit=190, ls=.8, style=None):
    k.over(text(x, y, body, size, fill, weight, family, ls=ls, fit=fit, style=style))


def band(k, y0, y1, fill, trim=None):
    k.add(rect(3.8, y0, W - 7.6, y1 - y0, fill))
    if trim:
        k.add(line(3.8, y0, W - 3.8, y0, trim, 1.6), line(3.8, y1, W - 3.8, y1, trim, 1.6))


TABLE = {}   # design -> its table entry, read by the rows generator


def plate(design, e=None, s="0000", sc=INK, cd="", cc=None, t="", tc=RED, tf=SERIF, ts=12, tw="700", tstyle=None,
          hc=INK, county="box", face=FACE, bands=(), sx=170, sy=112, ssize=88, sfit=None, cx=268, ctop=44, cbot=100,
          month=True, year=True, year_c=NAVY, extra=None, sfam=CONDENSED, sstroke=None, ty=132):
    """Register one plate from its table entry. e(k) draws the emblem."""
    TABLE[design] = dict(s=s, sc=sc, cd=cd, cc=cc or sc, t=t, tc=tc, hc=hc, face=face, bands=bands)

    @ms(design)
    def draw(k):
        frame(k, face, county=county, month=month, year=year, year_c=year_c)
        for b in bands:
            band(k, *b)
        head(k, hc)
        if e:
            e(k)
        if s:
            x, fit = sx, sfit
            if cd and len(s) >= 5 and sfit is None and sx >= 170:
                x, fit = 162, 150   # leave the stacked code its column
            serial(k, s, x, sy, sc, ssize, fit, family=sfam, stroke=sstroke, sw=1 if sstroke else None)
        if cd:
            code(k, cd, cx, ctop, cbot, cc or sc)
        if t:
            tag(k, t, tc, ts, tf, tw, y=ty, style=tstyle)
        if extra:
            extra(k)
    return draw


def at(body, x, y, s=1, rotate=None):
    """Place a drawing whose own origin is its centre."""
    return g(body, x, y, s, rotate=rotate)


def emb(*parts):
    """An emblem callback from SVG parts."""
    def e(k):
        k.add(*parts)
    return e


# ------------------------------------------------------------- branch seals

def air_seal(cx=46, cy=78, r=30):
    """The Air Force seal: a gold-ringed blue disc, an eagle over a cloud arc
    and a ring of stars."""
    import math
    out = circle(cx, cy, r, "#f2efe2", stroke="#c8a040", sw=1.6) + circle(cx, cy, r * .7, "#1d3a8a", stroke="#c8a040", sw=1)
    out += "".join(star(round(cx + r * .56 * math.cos(a), 2), round(cy + r * .56 * math.sin(a), 2), r * .05, "#f2f2f2")
                   for a in [math.pi * (1.1 + i * .08) for i in range(10)])
    eagle = ("M-13 -1 C-10 -9 -5 -11 -2 -8 L0 -13 L2 -8 C5 -11 10 -9 13 -1 C8 -4 5 -3 3 0 L4 8 L0 6 L-4 8 L-3 0 "
             "C-5 -3 -8 -4 -13 -1 Z")
    out += g(path(eagle, "#e8c860", stroke="#8a6a20", sw=.4) + path("M-12 9 C-6 4 6 4 12 9", "none", stroke="#f2f2f2", sw=2),
             cx, cy, r / 26)
    for i in range(30):
        a = math.pi * 2 * i / 30
        out += circle(round(cx + r * .86 * math.cos(a), 2), round(cy + r * .86 * math.sin(a), 2), r * .03, "#1d3a8a")
    return out


def army_s(cx=46, cy=78, r=30):
    return seal_at(army_seal(), 250, 285, 224, cx, cy, r)


def navy_s(cx=46, cy=78, r=30):
    return seal_at(navy_seal(), 286, 294, 235, cx, cy, r)


def marine_s(cx=46, cy=78, r=30):
    return (circle(cx, cy, r, "#b8202a", stroke="#c8a040", sw=1.4) + circle(cx, cy, r * .72, "#f2efe6", stroke="#c8a040", sw=1) +
            g(eagle_globe_anchor(), cx - 260 * .05 * r / 25, cy - 250 * .05 * r / 25, .05 * r / 25))


def cg_s(cx=46, cy=78, r=30):
    return (circle(cx, cy, r, "#f2f2f2", stroke="#c8a040", sw=1.4) + circle(cx, cy, r * .78, "#1d3a8a") +
            circle(cx, cy, r * .6, "#f6f6f6") + g(coast_guard(), cx - r * .5, cy - r * .5, r / 52))


SEALS = {"AF": air_seal, "AY": army_s, "CG": cg_s, "MR": marine_s, "NV": navy_s}
BRANCH = {"AF": "Air Force", "AY": "Army", "CG": "Coast Guard", "MR": "Marine", "NV": "Navy"}

# medal ribbons (left to right)
RIB = {
    "afghan": ["#2a7a3a", "#f2f2f2", "#c8202a", "#1a1a1a", "#c8202a", "#f2f2f2", "#2a7a3a"],
    "air": ["#f2b830", "#1d3a8a", "#1d3a8a", "#f2b830", "#1d3a8a", "#1d3a8a", "#f2b830"],
    "bronze": ["#c8202a", "#f2f2f2", "#1d3a8a", "#f2f2f2", "#c8202a"],
    "dfc": ["#c8202a", "#f2f2f2", "#1d3a8a", "#1d3a8a", "#f2f2f2", "#c8202a"],
    "gulf": ["#c8a070", "#1a1a1a", "#2a7a3a", "#f2f2f2", "#c8202a", "#2a7a3a", "#1a1a1a", "#c8a070"],
    "iraq": ["#c8202a", "#f2f2f2", "#2a7a3a", "#1a1a1a", "#c8a040", "#1a1a1a", "#2a7a3a", "#f2f2f2", "#c8202a"],
    "silver": ["#1d3a8a", "#f2f2f2", "#c8202a", "#f2f2f2", "#1d3a8a"],
    "vietnam": ["#2a7a3a", "#f2d040", "#c8202a", "#f2d040", "#c8202a", "#f2d040", "#2a7a3a"],
    "purple": ["#f2f2f2", "#5a1a6a", "#5a1a6a", "#5a1a6a", "#f2f2f2"],
    "navy_mc": ["#1d3a8a", "#f2d040", "#c8202a"],
    "defense": ["#5a1a6a", "#c8202a", "#f2f2f2", "#1d3a8a"],
}


def hung(kind, ribbon, x=30, y=38, w=28, h=30, s=1.5, metal="#c8902a"):
    """A medal on its ribbon, ribbon top-left at (x, y)."""
    return ribbon_drape(RIB[ribbon], x, y, w, h) + g(pendant(kind, 0, 0, metal=metal), x + w / 2, y + h + 20 * s, s)


def dv_mark(k):
    k.over(wheelchair(12, 9, .62, INK))


# ------------------------------------------------------------ military plates

for b, name in BRANCH.items():
    seal = SEALS[b]
    plate(f"100% Disabled Veteran {name}", emb(seal()), cd=f"V|{b}", t="100% DISABLED", county="00", ts=11,
          extra=dv_mark)
    plate(f"Disabled American Veteran {name}", emb(seal()), cd=f"D|{b}", t="DISABLED VETERAN", county="00", ts=11,
          extra=dv_mark)
    if b != "NV":
        plate(f"Female Veteran {name}", emb(seal()), cd=f"F|{b}", t="FEMALE VETERAN", county="00", ts=11)
    plate(f"Combat Veteran {name}", emb(seal()), cd=f"{b}|C", t="COMBAT VETERAN", county="00", ts=11)
    plate(f"Veteran {name}", emb(seal()), cd=f"{b}|T", t="VETERAN", county="00", ts=11)


def armed_forces(x=10, y=40):
    """The swept flag of the reserve, DAV and POW plates: a blue starred field
    and red stripes streaming right, U.S. ARMED FORCES under its tail."""
    out = path(f"M{x} {y + 6} L{x + 22} {y + 2} L{x + 24} {y + 34} L{x + 4} {y + 44} Z", NAVY)
    out += "".join(star(x + 8 + (i % 2) * 8, y + 12 + (i // 2) * 9, 3, "#ffffff") for i in range(5))
    for i, c in enumerate((RED, "#ffffff", RED)):
        out += path(f"M{x + 22} {y + 3 + i * 7} C{x + 34} {y - 4 + i * 7} {x + 44} {y + 10 + i * 7} {x + 58} {y + 2 + i * 7} "
                    f"L{x + 58} {y + 9 + i * 7} C{x + 44} {y + 17 + i * 7} {x + 34} {y + 3 + i * 7} {x + 23} {y + 10 + i * 7} Z", c)
    out += "".join(text(x + 44, y + 30 + i * 8, w, 8.5, NAVY, "900", CONDENSED) for i, w in enumerate(("U.S.", "ARMED", "FORCES")))
    return g(out, round(x * -.25, 2), round(y * -.2, 2), 1.25, 1.2)


plate("Active Reserve", emb(armed_forces(196, 38)), s="0000L", sc=NAVY, sx=100, sfit=160, t="ACTIVE RESERVE", ts=11,
      tf=SANS, tw="600", cd="")
plate("Disabled American Veteran Less than 100%", emb(armed_forces(8, 40)), s="A000", sc=NAVY, cd="A", cc=NAVY, sx=164,
      t="DISABLED  AMERICAN VETERAN", ts=10, tf=SANS, tw="600", ty=133)
plate("Killed in Action", emb(armed_forces(8, 40)), s="0000K", sc=NAVY, sx=188, sfit=160, t="KILLED IN ACTION", ts=11,
      tf=SANS, tw="600")
plate("Ex-Prisoner of War", emb(armed_forces(8, 40)), s="0000W", sc=NAVY, sx=188, sfit=160, t="EX POW", ts=15,
      tf=SANS, tw="500")

for design, rib, kind, cd, words, sc in (
        ("Afghanistan Veteran", "afghan", "disc", "AV", "AFGHANISTAN VETERAN", NAVY),
        ("Air Medal", "air", "compass", "AM", "AIR MEDAL", NAVY),
        ("Bronze Star", "bronze", "bronze_star", "BS", "BRONZE STAR", NAVY),
        ("Distinguished Flying Cross", "dfc", "cross", "DC", "DISTINGUISHED FLYING CROSS", NAVY),
        ("Gulf War Veteran", "gulf", "disc", "GW", "GULF WAR VETERAN", NAVY),
        ("Iraq Veteran", "iraq", "disc", "IV", "IRAQ VETERAN", NAVY),
        ("Silver Star", "silver", "star", "SL", "SILVER STAR", NAVY),
        ("Vietnam Veteran", "vietnam", "disc", "VV", "VIETNAM VETERAN", INK),
        ("Navy and Marine Corps", "navy_mc", "disc", "NM", "NAVY AND MARINE CORPS", NAVY)):
    plate(design, emb(hung(kind, rib, metal="#c8a040" if kind != "bronze_star" else "#b87a3a")), sc=sc, cd=cd,
          t=words, ts=11 if len(words) < 20 else 8.5, tf=SANS, tw="600")


def bronze_disabled(k):
    k.add(hung("bronze_star", "bronze", 22, 38, 22, 24, 1.1), wheelchair(52, 52, .9, NAVY))


plate("Bronze Star Disabled", bronze_disabled, s="0000", sc=NAVY, sx=180, sfit=118, cd="BS", t="BRONZE STAR", ts=11,
      tf=SANS, tw="600")


def defense_freedom(k):
    k.add(hung("disc", "defense", 28, 40, 26, 24, 1.25))
    k.over(text(160, 64, "CIVILIAN PURPLE HEART", 9, INK, "800", CONDENSED, fit=78, anchor="middle"),
           text(132, 74, "IRAQ", 8, INK, "800", CONDENSED))


plate("Defense Freedom Medal", defense_freedom, s="00", sx=245, sfit=48, cd="DM", t="SECRETARY OF DEFENSE",
      ts=8.5, tf=SANS, tw="700", extra=lambda k: tag(k, "DEFENSE OF FREEDOM MEDAL", RED, 8.5, SANS, "700", y=141))


def purple_heart_d(k):
    k.add(hung("heart", "purple", 30, 40, 24, 24, 1.15), wheelchair(64, 54, 1.1, INK))


plate("Purple Heart Disabled", purple_heart_d, s="", t="PURPLE HEART", tc=INK, ts=14, county="00")
plate("Purple Heart", emb(hung("heart", "purple", 30, 40, 24, 24, 1.15)), s="P0000", sc="#3a1a6a", sx=176, sfit=150,
      t="PURPLE HEART", tc=INK, ts=14)


def moh(k, branch):
    k.over(text(54, 58, "MEDAL", 13, "#5a6070", "500", SANS), text(54, 72, "OF", 13, "#5a6070", "500", SANS),
           text(54, 86, "HONOR", 13, "#5a6070", "500", SANS))
    k.add(ribbon_drape(["#6aa0d8"] * 3, 106, 44, 16, 12), g(star(0, 0, 13, "#c8a040", .44, stroke="#6a5418", sw=.6), 114, 76))


plate("Medal of Honor Army", lambda k: moh(k, "ARMY"), s="0A", sx=232, sfit=56, sc=NAVY, t="ARMY", tc="#6a7080", tf=SANS,
      ts=12, tw="500")
plate("Medal of Honor Marine", lambda k: moh(k, "MARINE"), s="", t="MARINE", tc="#6a7080", tf=SANS, ts=12, tw="500",
      county="00")


def gold_star(branch):
    def e(k):
        k.over(text(30, 30, "Fallen Hero", 9, "#c8202a", "400", SCRIPT, rotate=-14))
        k.add(rect(26, 44, 26, 50, "#ffffff", stroke="#c8202a", sw=5), star(39, 69, 6, "#c8a040"))
    return e


plate("Gold Star Air Force", gold_star("AIR FORCE"), s="MY SON", sx=165, sfit=150, t="AIR FORCE", tc="#7a8090",
      ts=11, extra=lambda k: tag(k, "Gold Star Family", "#8a8070", 9, SCRIPT, "400", y=121))
for b in ("Army", "Coast Guard", "Marine", "Navy"):
    plate(f"Gold Star {b}", gold_star(b.upper()), s="", t=b.upper(), tc="#7a8090", ts=11, county="00",
          extra=lambda k: tag(k, "Gold Star Family", "#8a8070", 9, SCRIPT, "400", y=121))


def marine_corps(k):
    k.add(g(eagle_globe_anchor(), 46 - 260 * .15, 76 - 250 * .15, .15))


plate("Marine Corps", marine_corps, s="00000", sc=GREEN, t="MARINE CORPS", tc=RED, tf=BLOCK, ts=15, tw="400")


def merchant(k):
    k.add(ring_seal(44, 74, 24, "#f2f2f2", "#ffffff", edge="#1d3a8a", lettering="#1d3a8a"),
          us_flag(32, 64, 24, 18), path("M44 52 L44 92", "none", stroke="#1d3a8a", sw=1.6))


plate("Merchant Marine", merchant, cd="US", t="Merchant Marine", tc=RED, ts=11, county="00")


def guard(k):
    k.add(g(path("M22 48 C26 44 30 44 32 48 L34 58 L44 52 L46 56 L35 64 L34 82 L38 98 L33 98 L28 84 L24 98 L19 98 L22 80 "
                 "L20 62 Z", NAVY) + circle(27, 41, 5.5, NAVY) + line(36, 54, 56, 30, NAVY, 2.4), -8, -14, 1.2))
    k.add(path("M250 92 L262 74 L270 62 L284 44 L288 46 L280 64 L292 66 L290 72 L278 74 L272 88 L262 84 Z", NAVY))


plate("National Guard", guard, s="00000", sc=NAVY, sx=158, sfit=150, t="NATIONAL GUARD", tc=NAVY, tf=SANS, ts=15,
      tw="600", county="00", hc=NAVY)


def pearl(k):
    k.over(text(46, 58, "PEARL", 13, RED, "700", SERIF), text(46, 72, "HARBOR", 13, RED, "700", SERIF),
           text(46, 86, "SURVIVOR", 13, RED, "700", SERIF), us_flag(12, 10, 22, 13))


plate("Pearl Harbor Survivor", pearl, s="PH00", sc=NAVY, sx=186, sfit=120, t="DECEMBER 7, 1941", tc=RED, ts=13,
      tf=SANS, tw="500")


def honoring_vets(k):
    k.add(us_flag(12, 46, 62, 36))


plate("Honoring Veterans", honoring_vets, s="000", sc=NAVY, sx=172, cd="HV", t="HONORING VETERANS", ts=11)


def american_legion(k):
    k.over(text(46, 70, "AMERICAN", 15, NAVY, "800", SANS, sx=.85), text(46, 86, "LEGION", 15, NAVY, "800", SANS, sx=.85))
    k.add(us_flag(12, 10, 26, 15), circle(118, 76, 20, NAVY), star(118, 76, 12, "#ffffff"))


plate("American Legion", american_legion, s="AA00", sc=NAVY, sx=205, sfit=120, t="", county="00", hc=NAVY)


def vfw(k):
    k.add(*(rect(10 + i * 6, 46, 3, 46, c) for i, c in enumerate(("#c8a040", "#d8c080", "#c8a040", "#e8d8a0"))))
    k.over(text(56, 80, "VFW", 20, RED, "900", SANS, sx=.9))


plate("Veterans of Foreign Wars", vfw, sx=170, t="STATE COMMANDER", tc=INK, tf=SANS, ts=11, county="00",
      bands=((116, 120, "#c8a040"),))
