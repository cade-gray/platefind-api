"""Indiana's plates, drawn against the BMV's plate gallery (in.gov/bmv, Dec 2026);
references are in reference-images/indiana/. Nearly every plate is a white sheet
with INDIANA in black slab letters, an emblem at the left and a coloured band
along the bottom: `ind()` draws that, and ind_college.py and ind_orgs.py use it.
Here: the state's own plates and the military series."""

from fitted import fit
from greatlakes import INK, NARROW, SCRIPT, WHITE, WIDE, medal, recycle, ribbon, rows, seal, spread
from insignia import wave
from kit import SANS, circle, drawn, g, path, rect, star, text
from lettering import lab

SLABBY = "'Century Schoolbook','Bookman Old Style',Georgia,serif"
BAND = "M6 118H294V139C294 143.6 291 146 287 146H13C9 146 6 143.6 6 139Z"


def indiana(design):
    return drawn("Indiana", design)


def heading(k, fill=INK, y=31.4):
    k.over(lab(150, y, "INDIANA", 25, fill, 134, SLABBY, "700"))


def holes(k, low=True, c="#ffffff", edge="#8f949c"):
    k.over("".join(circle(x, y, 3.2, c, stroke=edge, sw=.6) for x in (62, 238) for y in ((16, 136) if low else (16,))))


def dates(k, fill=INK, low=None):
    """The sample expiry marks printed on the newer sheets."""
    k.over(lab(30, 32, "00-00", 19, fill, 44, NARROW, "700"), lab(266, 31.6, "00", 19, fill, 30, WIDE, "900"))
    if low:
        k.over(lab(266, 140, "00", 19, low, 30, WIDE, "900"))


def sheet(k, face="#fdfdfe", rim="#a9adb4"):
    k.face = face
    k.add(rect(5.5, 5.5, 289, 139, "none", rx=8, stroke=rim, sw=.9))


def tagline(k, words, fill, w, size=11, y=136, family=SANS, weight="700", x=150, **kw):
    k.over(lab(x, y, words, size, fill, w, family, weight, **kw))


def ind(design, art=None, band=None, words=None, w=120, ink=WHITE, size=11, chars=None, x0=95, x1=285, dated=False, thin=False, face="#fdfdfe", family=SANS, weight="700", y=136, number=INK, more=None, low=True, head=INK, tx=150, **kw):
    """One plate. `art(k)` returns the emblem; `band` is the bottom band's colour (None for no band)."""
    @indiana(design)
    def paint(k):
        sheet(k, face)
        if band:
            k.add(path(BAND, band))
        if art:
            k.add(art(k) if callable(art) else art)
        heading(k, head)
        if dated:
            dates(k, INK, {True: ink if band else INK, "top": None}.get(dated, dated))
        holes(k, low)
        k.over(recycle(20, 132, ink if band and ink != "#e8c84c" else INK))
        spread(k, chars or k.number(4, 2), x0, x1, 43, 61, 5 if thin else 7.6, number)
        if words:
            tagline(k, words, ink if band else kw.get("line", INK), w, size, y, family, weight, tx, **{a: b for a, b in kw.items() if a != "line"})
        if more:
            more(k)
    return paint


# ------------------------------------------------------------------ the state's own plates

def mast(k):
    return (g(circle(0, 0, 27, "#8fc4e4") + "".join(path(f"M{s * a} -15A{a} {a} 0 0 {1 if s > 0 else 0} {s * a} 5", "none", stroke="#e8f4fb", sw=2) for a in (6, 12, 18) for s in (-1, 1)) +
              path("M-27 6C-14 2 14 2 27 6A27 27 0 0 1 -27 6Z", "#3f8a4c") + "".join(path(f"M{x} {y}L{x + 4} {y + 13}H{x - 4}Z", "#2f6f3c") for x, y in ((-20, 2), (-13, 4), (14, 3), (21, 2), (-24, 8), (24, 8))) +
              path("M-7 26L-1 -8H1L7 26M-5 16H5M-6 21L5 16M-3.4 6L4 16M-2 0L3 7M-4 8H4", "none", stroke=INK, sw=1.4), 46, 71))


ind("Amateur Radio", mast, INK, "AMATEUR RADIO OPERATOR", 150, size=10, dated=True, chars="W97KBV", weight="700")


@indiana("Blackout")
def blackout(k):
    k.face = "#0b0b0d"
    k.add(rect(4, 4, 292, 142, "none", rx=8, stroke="#6d7077", sw=.8))
    heading(k, WHITE)
    dates(k, WHITE, WHITE)
    holes(k)
    k.over(recycle(20, 132, WHITE))
    spread(k, "738KTB", 62, 238, 43, 63, 7.6, WHITE)


@indiana("In God We Trust")
def trust(k):
    k.face = k.lin([(0, "#fdfbfa"), (1, "#fbeceb")], x2=1, y2=0)
    fade = k.lin([(0, "#c8262e"), (.55, "#d8686a"), (1, "#f8dedd", .2)], x2=1, y2=0)
    k.add(path("M84 6C130 0 180 22 294 8V34C210 48 150 26 96 44Z", fade), path("M92 66C150 48 180 74 230 62L228 84C180 96 140 74 88 92Z", fade), path("M86 116C130 100 160 122 210 112V140C170 146 130 134 84 144Z", fade))
    k.add(path("M6 6H92C84 40 100 60 88 96C82 118 90 130 86 146H6Z", k.lin([(0, "#1f5f9f"), (.6, "#2f7fc4"), (1, "#123f78")], x2=1, y2=1)), path("M62 6C54 40 74 70 60 146M34 6C44 50 22 90 36 146", "none", stroke="#0f3a70", sw=5, opacity=.35),
          "".join(star(x, y, r, WHITE, rot=a) for x, y, r, a in ((20, 28, 11, -80), (52, 18, 8, -100), (64, 62, 13, -84), (24, 90, 11, -70), (68, 118, 12, -96), (32, 128, 10, -84))))
    k.over(lab(152, 31.4, "INDIANA", 25, WHITE, 134, SLABBY, "700", stroke="#33363c", sw=2.6))
    spread(k, "KTB 482", 102, 284, 43, 63, 7.6)
    k.over(text(150, 133, "IN GOD WE TRUST", 14, WHITE, "700", "Copperplate,Georgia,serif", fit=142, stroke="#5a2a2c", sw=2.4), recycle(20, 134, "#0b1f3a"))
    holes(k, False)


# ------------------------------------------------------------------ military

B, G, R, N = "#1757a4", "#175a30", "#e3202b", "#1e3768"

ind("Armed Forces Expeditionary", medal("armed_exp", 44, 36, 1.2), INK, "ARMED FORCES EXPEDITIONARY", 156, size=12, family=NARROW, x0=98)
ind("Army Medal of Honor", lambda k: medal("moh_army", 47, 38, 1.4), "#1f97d8", "ARMY MEDAL OF HONOR", 150, dated=True)


def tan(design, art, dated=False):
    """The Disabled Hoosier Veteran series: blue on tan, the access symbol before the number."""
    @indiana(design)
    def paint(k):
        blue = "#2f4aa0"
        sheet(k, "#d3bea2", "#b09a7c")
        k.add(art, fit("insignia.wheelchair", 78, 74, h=31, c=blue))
        heading(k, blue)
        if dated:
            dates(k, blue, blue)
        holes(k)
        k.over(recycle(20, 132, blue))
        spread(k, "HV" + k.number(3) + "BCDFGHJKLMNPRT"[int(k.number(4)) % 14], 97, 290, 44, 58, 7.4 if dated else 5.2, blue)
        tagline(k, "DISABLED HOOSIER VETERAN", blue, 138, 11.6, family=NARROW)


def stripe_mark(cx, cy, s=1.0):
    """A red and blue slash around the crossed-anchor shield."""
    return g(path("M-34 21L-22 -21H-17L-29 21Z", "#2a6f9f") + path("M-25 21L-13 -21H36L24 21Z", R) + fit("medals.coast_ring", 5, 0, h=32, c="#1f5f8f"), cx, cy, s)


def delta(cx, cy=74, word_w=62):
    """A plain dart with a star over the service's name."""
    return g(path("M0 -28L17 20L0 8L-17 20Z", INK, stroke="#a9adb4", sw=1) + path("M0 -16L7 7L0 3L-7 7Z", "#6d7077") + star(0, 1, 3.6, WHITE, .3, points=4), cx, cy - 14) + rows(cx, ("UNITED STATES", cy + 17, 4.6, 40), ("SPACE FORCE", cy + 26, 8.6, word_w), family=SANS)


BRANCH = (("Air Force", seal("air", 34, 74, 25)), ("Army", seal("army_mark", 34, 74, 25)), ("Coast Guard", stripe_mark(35, 74, .82)), ("Marine", seal("marine", 34, 74, 25)),
          ("Merchant Marine", fit("medals.merchant_marine", 34, 72, h=54)), ("Navy", seal("navy", 34, 74, 25)), ("Space Force", delta(38, 74, 58)))
for name, art in BRANCH:
    tan(f"Disabled Hoosier {name} Veteran", art, name == "Space Force")


@indiana("Ex-POW")
def ex_pow(k):
    b = "#24479c"
    sheet(k)
    heading(k, b)
    k.add(rows(32, ("EX", 73, 25, 25, b), ("POW", 100, 25, 46, b), family=NARROW))
    spread(k, "PW" + k.number(3) + "T", 78, 274, 43, 61, 7.6, b)
    k.over(recycle(20, 132, b))


@indiana("Gold Star Family")
def gold_star(k):
    sheet(k)
    k.add(rect(6, 106, 288, 3, R), rect(6, 110.4, 288, 2.4, "#22386f"), path("M6 114.4H294V139C294 143.6 291 146 287 146H13C9 146 6 143.6 6 139Z", "#c9a23c"))
    k.add(fit("clubs.folded_flag", 43, 70, w=70, blue="#22386f"), rows(43, ("HONORING OUR", 97, 8.4, 48), ("FALLEN HERO", 105, 8.4, 38), family=WIDE, weight="900"))
    from insignia import arc_text
    k.add(g(arc_text("SOME GAVE ALL", 40, 0, 9, INK, span=92, family=WIDE, weight="900"), 43, 88))
    heading(k)
    dates(k, INK, INK)
    holes(k)
    k.over(recycle(20, 132, INK))
    spread(k, "GF" + k.number(4), 88, 278, 43, 58, 7.6)
    tagline(k, "GOLD STAR FAMILY", INK, 150, 12.6, 136, SLABBY)


def hoosier(name, art, band, words, w, **kw):
    ind(f"Hoosier {name} Veteran", art, band, words, w, family=WIDE, weight="900", size=12, **kw)


hoosier("Air Force", seal("air", 48, 75, 34), B, "AIR FORCE VETERAN", 142)
hoosier("Army", seal("army_mark", 48, 75, 34), G, "ARMY VETERAN", 152)
hoosier("Coast Guard", stripe_mark(50, 74, 1.12), R, "COAST GUARD VETERAN", 150, x0=96)
hoosier("Marine", seal("marine", 45, 75, 33), R, "MARINE CORPS VETERAN", 152)
hoosier("Merchant Marine", fit("medals.merchant_marine", 46, 72, h=72), "#26366a", "MERCHANT MARINE VETERAN", 154)
hoosier("Navy", seal("navy", 48, 75, 35), "#123f7c", "NAVY VETERAN", 150)
ind("Hoosier Space Force Veteran", delta(45, 72), "#b4b7bd", "SPACE FORCE VETERAN", 122, ink=INK, size=11, dated=True, family="Futura,'Trebuchet MS',sans-serif", weight="600", y=132)


# the older single row for the series, now sold as one plate per branch: the Army plate stands for it
ind("Hoosier Veteran", seal("army_mark", 48, 75, 34), G, "ARMY VETERAN", 152, family=WIDE, weight="900", size=12)


@indiana("National Guard")
def guard(k):
    b = "#1d6cb4"
    sheet(k)
    k.add(fit("honors.minuteman", 45, 80, h=52, hat=b, skin="#ffffff", coat=b, vest="#ffffff", legs=b, ink=b), rows(45, ("NATIONAL", 50, 7, 48, b), ("GUARD", 117, 7, 34, b), family=WIDE, weight="900"))
    heading(k, b)
    k.over(recycle(20, 132, b))
    spread(k, "NG" + k.number(3) + "T", 78, 274, 43, 60, 7.6, b)


ind("Pearl Harbor Survivor", fit("clubs.pearl_harbor", 45, 62, h=46, ink="#1d6cb4", paper="#ffffff") + rows(45, ("Pearl Harbor", 97, 11, 64, "#1d6cb4"), ("Survivor", 108, 11, 42, "#1d6cb4"), family=SLABBY))

PH = "#a02f7c"
ind("Purple Heart", medal("purple_heart", 28, 26, 1.5), None, "PURPLE HEART", 148, line=PH, size=20, family=NARROW, y=137, chars="PH482T", x0=80, x1=276, low=False)
ind("Purple Heart Disability", medal("purple_heart", 30, 32, 1.3) + fit("insignia.wheelchair", 82, 82, h=42, c=INK), None, "PURPLE HEART", 148, line=PH, size=20, family=NARROW, y=140, chars="PH715", x0=122, x1=282, low=False)


@indiana("Support Our Troops")
def troops(k):
    sheet(k)
    k.add(g(wave(6, 14, 170, 118, .1, .6, .9, red="#c8505a", blue="#2f4f94"), opacity=.8), rect(6, 6, 290, 139, k.lin([(0, "#ffffff", 0), (.18, "#ffffff", .05), (.62, "#ffffff", 1), (1, "#ffffff", 1)], x2=1, y2=0), rx=8))
    k.add(ribbon(45, 78, 86, "#f2d21c", "#c79a10", "#fff08a"))
    heading(k)
    k.over(recycle(20, 132, INK), lab(152, 138, "Support Our Troops", 17, "#2f86c0", 140, SCRIPT, "700"))
    spread(k, k.number(4, 2), 92, 282, 43, 60, 7.6)
