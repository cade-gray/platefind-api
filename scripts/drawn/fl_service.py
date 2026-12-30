"""Florida's military and veteran plates, the amateur radio plate and the two
tribal plates, drawn against the FLHSMV license plate brochure.

Most are one layout: a slightly blue pale sheet, a medal or badge at the left,
a black number and the award's name along the bottom. The scenes (gunship,
submarine, prone Marine, the flag and the sunset) and the orange-and-state
background of the older green plates are drawn here; most medals come from
insignia.py and medals.py with the ribbon colours Florida prints."""

import math

import dies
import insignia as ins
import medals
from build_plate_svgs import state_shape
from fitted import fit
from fl_base import INK, decal, fl
from kit import OLDSERIF, SANS, circle, ellipse, g, line, path, rect, star
from lettering import lab, width
from al_college import sm

SHEET = "#dbe5e8"
WHITE = "#ffffff"
SLOT = "#6f7a7c"
GREEN = "#0b7350"
WIDE = "'Arial Black','Helvetica Neue',Arial,sans-serif"
COND = "'Arial Narrow','Helvetica Neue',Arial,sans-serif"
_mirror = ins._mirror


# ------------------------------------------------------------------ the sheet

def bolts(k, c=SLOT, kind="slot", xs=(56, 240), xb=(56, 240), yt=12.6, yb=137.6):
    """Bolt slots as dark or white bars, or small round holes."""
    for row, y in ((xs, yt), (xb, yb)):
        for x in row:
            if kind == "dot":
                k.add(circle(x, y, 3.2, "#58635f", stroke="#9aa5a4", sw=.6))
            else:
                k.add(rect(x - 7.2, y - 3.2, 14.4, 6.4, c, rx=3, stroke="#c4cdcf" if c == SLOT else "#b9bdb8", sw=.7))


def head(k, x=149, y=31.4, w=117, size=25, fill="#26282a", family=SANS, weight="700", **kw):
    k.add(lab(x, y, "FLORIDA", size, fill, w, family, weight, **kw))


def spaced(k, x0, x1, y, size, fill, body="FLORIDA", family=SANS, weight="700"):
    """Letters at their own width, spread from x0 to x1."""
    ws = [width(c, size) * 1.14 for c in body]
    gap, x = (x1 - x0 - sum(ws)) / (len(body) - 1), x0
    for c, w in zip(body, ws):
        k.add(lab(round(x + w / 2, 1), y, c, size, fill, w, family, weight))
        x += w + gap


def foot(k, body, x0, x1, y=140, size=12, fill="#26282a", family=SANS, weight="700", **kw):
    k.over(lab(round((x0 + x1) / 2, 1), y, body, size, fill, round(x1 - x0, 1), family, weight, **kw))


def num(k, chars, x0, x1, y=45, h=68, s=8, fill="#17181a", ratio=.8, **kw):
    k.over(dies.fit(chars, x0, x1, y, h, s, fill, ratio, **kw))


FIXED = {"Distinguished Service Cross": "XKR6", "National Guard": "VHL1", "World War II Veteran": "GJD9"}


def four(k):
    return FIXED.get(k.design) or dies.letters(k.slug, 3) + k.number(1)


def five(k):
    return dies.letters(k.slug, 3) + k.number(2)


def shade(cx, cy, r, kind="disc"):
    """The soft shadow Florida prints down and right of a medal."""
    c, x, y = "#8496a0", cx + 2.2, cy + 2.2
    if kind == "star":
        return star(x, y, r, c, .4, opacity=.36)
    if kind == "cross":
        return path(f"M{x - 4} {y - r}H{x + 4}V{y - 4}H{x + r}V{y + 4}H{x + 4}V{y + r}H{x - 4}V{y + 4}H{x - r}V{y - 4}H{x - 4}Z", c, .36, stroke=c, sw=2, join="round")
    return ellipse(x, y, r, r, c, .32)


# ------------------------------------------------------------------ medals

def drape(stripes, w, h, foot_, side):
    return ins.ribbon(stripes, w, 0, side, foot_, h)


def pattee(r, c, dk, lt, w=.2, flare=.36, tip=0.0):
    """A cross with flaring arms of radius r round the origin; `tip` points the ends."""
    arm = f"M{-r * w:.1f} {-r * .16:.1f}L{-r * flare:.1f} {-r * (1 - tip):.1f}L0 {-r:.1f}L{r * flare:.1f} {-r * (1 - tip):.1f}L{r * w:.1f} {-r * .16:.1f}Z"
    hi = f"M{-r * w * .3:.1f} {-r * .2:.1f}L{-r * flare * .34:.1f} {-r * (.96 - tip):.1f}L{r * flare * .2:.1f} {-r * (.96 - tip):.1f}L{r * w * .2:.1f} {-r * .2:.1f}Z"
    return "".join(g(path(arm, c, stroke=dk, sw=.7, join="round") + path(hi, lt, .75), rotate=a) for a in (0, 90, 180, 270))


def air_force_cross():
    c, d, l = "#cf8434", "#6a3a12", "#f0bd78"
    out = pattee(22, c, d, l, .17, .25, .06)
    out += circle(0, 0, 12, "none", stroke="#4f6a4a", sw=4.4) + circle(0, 0, 12, "none", stroke="#9fb48c", sw=3)
    for a in range(0, 360, 20):
        x, y = medals.polar(12, a)
        out += ellipse(x, y, 2.8, 1.1, "#c3d0ac", rotate=a + 62)
    return out + circle(0, 0, 8.4, "#b9722a", stroke=d, sw=.6) + g(medals.spread_eagle(.86, l, d), 0, .4)


def service_cross():
    c, d, l = "#c98a3a", "#5a3512", "#efc684"
    out = pattee(22, c, d, l, .16, .23, .1)
    out += "".join(circle(*medals.polar(17.6, a), 2.5, l, .5) for a in (0, 90, 180, 270))
    wing = "1,3! 4,-1 8,-6 13,-13! 13.4,-7 11,-1 7,5 3,8!"
    for q in (1, -1):
        out += g(medals.blob(wing, "#a8854a", stroke=d, sw=.6) + "".join(medals.pen(p, d, .4) for p in ("3,3 8,-2 12.4,-10", "4,5 8,1 12,-5")), s=q, sy=1)
    out += medals.blob("-3,-6! 0,-9 3,-6! 4,1 2.6,7! 0,9 -2.6,7! -4,1", "#b8904c", stroke=d, sw=.6) + medals.pen("-1.6,-4 0,0 -1.2,5", d, .4) + medals.pen("1.8,-4 .8,0 1.6,5", l, .6)
    return out + path("M-8 10C-4 7.4 4 7.4 8 10L7 13C3 10.8 -3 10.8 -7 13Z", l, stroke=d, sw=.5)


def flying_cross():
    c, d, l = "#d99a62", "#6a4420", "#f6cfa2"
    out = "".join(g(rect(-9, -9, 18, 18, "#9a7a34", stroke=d, sw=.5) + "".join(line(x, -9, x, 9, "#c9ab5c", .5) for x in (-6, -3, 3, 6)), rotate=a) for a in (45,))
    out = g(out, s=.98) + rect(-11, -11, 22, 22, "#a8873e", stroke=d, sw=.5) + "".join(line(0, 0, *medals.polar(14, a), "#6f5520", .5) for a in (32, 45, 58, 122, 135, 148, 212, 225, 238, 302, 315, 328))
    out += pattee(18.6, c, d, l, .13, .33, .02)
    blade = "M0 0C2.6 -4 2.8 -9 .6 -14.4C-1.8 -10 -2 -4.6 0 0Z"
    return out + "".join(g(path(blade, l, stroke=d, sw=.5), rotate=a) for a in (0, 90, 180, 270)) + circle(0, 0, 2.3, c, stroke=d, sw=.6)


def gold_star(r, c, d, l, wreath=False):
    out = ins.facet_star(0, 0, r, c, d, l)
    if wreath:
        out += circle(0, 0, r * .3, "none", stroke=d, sw=1.7) + circle(0, 0, r * .3, "none", stroke=l, sw=.9)
    return out + star(0, 0, r * .2, l, stroke=d, sw=.5)


def bar_ribbon(stripes, w, h, c, dk):
    return drape(stripes, w, h, w, h) + rect(-w / 2 - 1.4, h - .6, w + 2.8, 2.8, c, .6, stroke=dk, sw=.4)


W_ = "#f4f6f8"
AFC = _mirror([("#d5402e", 3), (W_, 2)], [("#3f9cc8", 17)])
DSC = _mirror([("#d8402e", 3), (W_, 1.6)], [("#2440a0", 17)])
DFC = _mirror([("#26307e", 2), (W_, 2), ("#26307e", 8), (W_, 1)], [("#d2283a", 2.4)])
NAVY = [("#2a4fae", 11), (W_, 6.6), ("#2a4fae", 11)]
SILVER = _mirror([("#26408c", 2), (W_, 1), ("#26408c", 5), (W_, 5)], [("#cf2a34", 6)])
BRONZE = _mirror([("#a3121e", 14), (W_, 1)], [("#26348c", 3)])


def cross_medal(stripes, body, w, h, cy, foot_=10, side=None, loop="#c98a3a"):
    return drape(stripes, w, h, foot_, side or h * .66) + line(0, h - .4, 0, h + 3, "#6a4a1c", 2.6) + line(0, h - .4, 0, h + 3, loop, 1.4) + g(body, 0, cy)


def layout(design, art, tag, x0, x1, *, n=(118, 250), chars=None, bold=False, serif=False, wide=False, ty=140, ts=12, tf=SANS, slots="slot", ink="#26282a", hw=None, hx=None, hy=None,
           ny=45, nh=68, xs=(61, 239), yt=12.6, yb=137.6):
    """One of the pale award plates: art at the left, a number, the name along the bottom."""
    @fl(design)
    def paint(k):
        k.face = "#e5e8e6" if serif else SHEET
        bolts(k, WHITE if serif else SLOT, slots, xs, xs, yt, yb)
        decal(k, x=252 if serif else 250, y=14 if serif else 16.6, w=35, h=11, ink="#b9c0c0" if serif else "#6f7678")
        if serif:
            head(k, hx or 147.4, hy or 29, hw or 109, 27, INK, OLDSERIF, "900")
        elif wide:
            spaced(k, 80, 224, 28.6, 24.4, "#26282a")
        else:
            head(k, hx or 150, hy or 32, hw or 117)
        k.add(art() if callable(art) else art)
        num(k, (chars or four)(k), *n, ny, nh)
        foot(k, tag, x0, x1, ty, ts, ink, tf, "400" if serif else "700")
    return paint


layout("Air Force Cross", lambda: shade(62, 93.6, 20, "cross") + g(cross_medal(AFC, air_force_cross(), 32, 31, 55), 62, 38.6), "AIR FORCE CROSS", 94, 209, wide=True, ty=138, ts=13.6, tf=COND, n=(119, 249), ny=46, nh=67)
layout("Distinguished Service Cross", lambda: shade(62, 95.6, 20, "cross") + g(cross_medal(DSC, service_cross(), 33, 33, 57), 62, 38.6), "DISTINGUISHED SERVICE CROSS", 75, 231, wide=True, ty=143, ts=13.6, tf=COND, n=(121, 254), ny=46, nh=71, yb=140)
layout("Navy Cross", lambda: shade(61, 95, 16.6, "cross") + g(drape(NAVY, 35, 34, 14, 14) + ins._loop(35, "#d8a45c", "#6a4a1c") + g(navy_cross(), 0, 55.6), 61, 39.4), "NAVY CROSS", 108, 190, wide=True, ty=138, ts=13.6, tf=COND, n=(119, 248), ny=46, nh=67)
layout("Silver Star", lambda: shade(62.4, 100.6, 20, "star") + g(drape(SILVER, 32, 37, 9, 27) + ins._loop(37.4, "#d8a45c", "#6a4a1c") + g(gold_star(20, "#cf9434", "#6a4312", "#f2cb7c", True), 0, 58), 62.4, 42.6), "SILVER STAR", 110, 192, wide=True, ty=140.6, ts=13.6, tf=COND, n=(120, 249), ny=46, nh=68)


def navy_cross():
    c, d, l = "#cf9a4e", "#6a4a1c", "#efcf94"
    arm = "M-4 -4L-6.6 -14.6C-6 -18.6 6 -18.6 6.6 -14.6L4 -4Z"
    out = "".join(g(path(arm, c, stroke=d, sw=.8, join="round") + path("M-2 -6L-3.4 -14.8C-2 -16.6 1 -16.6 2 -15.4L1 -6Z", l, .7), rotate=a) for a in (0, 90, 180, 270))
    out += "".join(ellipse(*medals.polar(9.4, a), 3.6, 1.7, "#a8853e", rotate=a) for a in (45, 135, 225, 315))
    return out + circle(0, 0, 7, l, stroke=d, sw=.7) + path("M-5 2.4H5L3.6 4.8H-3.4ZM-.4 1.8V-4.8L-4 1.8ZM.6 1.8V-4L4 1.8Z", d) + medals.pen("-5,5.6 -2,5 1,5.8 5,5.2", d, .5)


layout("Army of Occupation", lambda: g(occupation(), 32.6, 24.8), "Army of Occupation", 89, 205, serif=True, chars=five, n=(115, 283), ny=44, nh=73, ty=138, ts=14.4, tf=OLDSERIF, xs=(56.6, 239), yb=141)
layout("Bronze Star", lambda: shade(53, 107, 23, "star") + g(drape(BRONZE, 42, 43, 8, 36) + rect(-4, 43, 8, 3.2, "#8f8234", .6, stroke="#3f3a14", sw=.5) + g(gold_star(23, "#8d7f33", "#3a3411", "#c9bd6c"), 0, 71), 53, 36), "BRONZE STAR", 94, 201, serif=True, chars=five,
       n=(116, 285), ny=46, nh=72, ty=138.4, ts=14.4, tf=OLDSERIF, xs=(58, 242), yb=140.6)


def occupation():
    c, d, l = "#a1985a", "#4a4522", "#c9c18a"
    rib = [(W_, 5), ("#141416", 18), ("#a5121e", 18), (W_, 5)]
    out = drape(rib, 47, 49, 7, 36) + ins._loop(50, l, d) + g(circle(0, 0, 27, c, stroke=d, sw=.9) + circle(-4, -5, 19, l, .4) + circle(0, 0, 25, "none", stroke=d, sw=.4), 0, 78.6)
    coin = ins.arc_text("ARMY OF", 19, 0, 4.4, d, span=62, family=SANS)
    # the bridge at Remagen: two towers either side of the span
    coin += path("M-23 6C-14 3 -6 4 0 1C8 -2 16 -2 23 -5L24 -1C16 2 8 3 1 6C-6 9 -14 8 -22 11Z", "#7d7540", stroke=d, sw=.6)
    for x, y in ((-15, -5), (-7, -7), (6, -11), (13, -12.4)):
        coin += rect(x - 3, y, 6, 11.4, l, .4, stroke=d, sw=.6) + rect(x - 3.8, y - 1.6, 7.6, 2.2, c, stroke=d, sw=.5) + rect(x - 1, y + 5, 2, 6, d, 1)
    coin += medals.pen("-21,13 -12,11 -3,13 6,10 16,11 22,8", d, .6) + medals.pen("-17,17 -8,16 2,17.6 12,15 18,15", d, .5) + medals.pen("-10,21 0,20.4 10,20", d, .5)
    return out + g(coin, 0, 78.6)


def service_medal(kind, w, cy, r, tint=()):
    """A campaign medal hung from a drape w wide, its coin of radius r centred cy below the top."""
    b = g(medals.PENDANT[kind](), 0, cy, round(r / 13.6, 3))
    for a, c in tint:
        b = b.replace(a, c)
    h = cy - r - 2.6
    return drape(RIB[kind], w, h, 8, round(h * .56, 1)) + ins._loop(h + 1.2, "#d2a04c", "#5a3f10") + b


_n, _y = "#1b2a66", "#efd428"
RIB = {
    "sw_asia": _mirror([(INK, 1.6), ("#e2cf96", 4), ("#2c62b0", 2), (W_, 2.2), ("#c8402e", 2.2), ("#e2cf96", 5), ("#2c7a48", 3)], [(INK, 2)]),
    "korea_service": _mirror([(W_, .8), ("#79b6de", 18)], [(W_, 4)]),
    "afghanistan": _mirror([("#2c7a48", 1.6), ("#c2352e", 5.6), (INK, 4.4), (W_, 5), ("#c2352e", 1.8), (W_, 1)], [("#26408c", 1.6)]),
    "iraq": _mirror([("#c2352e", 5), (W_, 1.8), ("#2c7a48", 1.4), (W_, 1.8), (INK, 4.6)], [("#d9bf74", 11)]),
    "vietnam": _mirror([("#3a8a4a", 3), (_y, 10), ("#d05a2c", 2), (_y, 3.6)], [("#d05a2c", 2)]),
    "ww2": _mirror([("#4a3a90", 2), ("#3a7ab0", 1.4), ("#4aa05a", 1.4), (_y, 1.6), ("#d9702c", 1.4), ("#4a3a90", 1.6), (W_, 1)], [("#c22a34", 15)]),
}
BRASS = ((medals.PEW, "#c79a48"), (medals.PEW_L, "#ecca84"), (medals.PEW_D, "#4f3512"))
DARKBRASS = ((medals.PEW, "#a67c32"), (medals.PEW_L, "#d4ab58"), (medals.PEW_D, "#2f2008"))


def campaign(kind, x, y, w, cy, r, tint=()):
    return lambda: shade(x, y + cy, r) + g(service_medal(kind, w, cy, r, tint), x, y)


layout("Korean War Veteran", campaign("korea_service", 58.6, 39, 38, 61, 18.4, BRASS), "KOREAN WAR VETERAN", 75, 228, n=(117, 249), ty=139.6, xs=(61, 240))
layout("Operation Desert Shield", campaign("sw_asia", 59.6, 41, 38, 58.4, 17.4, DARKBRASS), "OPERATION DESERT SHIELD", 82, 220, n=(152, 283), ty=136.6, ts=9, slots="dot", ny=47, nh=68, xs=(60, 239), yt=15, yb=135)
layout("Operation Desert Storm", campaign("sw_asia", 59.6, 43, 38, 58.4, 17.4, DARKBRASS), "OPERATION DESERT STORM", 82, 217, n=(150, 280), ty=141.4, ts=9, slots="dot", ny=48, nh=69, xs=(60, 235), yt=16, yb=139)
layout("Operation Enduring Freedom", campaign("afghanistan", 57.6, 41, 38, 60, 17.6), "OPERATION ENDURING FREEDOM", 68, 232, n=(152, 283), ty=139.6, ts=9.4, ny=46, nh=70)
layout("Operation Iraqi Freedom", campaign("iraq", 59.6, 39.6, 38, 60, 17.6), "OPERATION IRAQI FREEDOM", 82, 219, n=(151, 284), ty=139.6, ts=9.4, ny=45, nh=70)
layout("Vietnam War Veteran", campaign("vietnam", 59.8, 41, 38, 57.6, 17, DARKBRASS), "VIETNAM WAR VETERAN", 74, 230, n=(153, 285), ty=137.4, ts=11, ny=45, nh=68)


# ------------------------------------------------------------------ badges

def oak_spray(pts, c, dk, lt, s=1.0):
    """Lobed oak leaves in a row: pts are (x, y, angle)."""
    leaf = "M-6 0C-6.4 -2 -4.6 -2.4 -3.6 -1.8C-3.8 -3.6 -1.6 -3.8 -.8 -2.4C-.6 -4 2 -3.8 2.2 -2.2C3.4 -3 5 -2.2 6.4 0C5 2.2 3.4 3 2.2 2.2C2 3.8 -.6 4 -.8 2.4C-1.6 3.8 -3.8 3.6 -3.6 1.8C-4.6 2.4 -6.4 2 -6 0Z"
    return "".join(g(path(leaf, c, stroke=dk, sw=.6) + line(-5, 0, 5, 0, dk, .5) + path("M-3 -.8L0 -1.4L3.6 -.9", "none", stroke=lt, sw=.6), x, y, s, rotate=a) for x, y, a in pts)


def infantry_badge():
    c, d, l = "#7b7c7e", "#26272a", "#c6c8ca"
    top = [(-32, -13.4, -58), (-28, -18, -32), (-21, -20.4, -8), (-14, -19.4, 12), (-25, -13.4, -20), (-17.6, -14.4, 0)]
    top += [(-x, y, -a) for x, y, a in top]
    low = [(-32, 13, 44), (-26, 17, 24), (-18.6, 19.6, 12), (-11, 20.6, 2), (-22, 13, 14), (-14, 14.6, 6), (-6, 15.6, 2)]
    low += [(-x, y, -a) for x, y, a in low] + [(0, 21, 90)]
    out = oak_spray(top + low, c, d, l, 1.06)
    out += rect(-53, -9.6, 106, 19.4, "#a7adb0", .8, stroke=d, sw=1) + rect(-51, -7.8, 102, 15.8, "#4fa9cc", .4, stroke=d, sw=.6)
    gun = "M-45 -3.4L-44 -3.8H-8L4 -4.4L14 -4.4L20 -3.4L24 -1.4L44 2.2L43 6L36 5.6L24 1.4L19 .6L17 1.6L12 1.2L2 -.2L-30 -1.6L-45 -2.2Z"
    return out + path(gun, "#8c7f78", stroke=d, sw=.8, join="round") + path("M-40 -2.8H8M22 -.4L40 3.6", "none", stroke="#cfc6c0", sw=.6) + path("M15 1.4C15.6 4 19 4 19.4 1M8 -4.6V-6.4H10.6M-38 -4V-5.4", "none", stroke=d, sw=.8)


layout("Combat Infantry Badge", lambda: g(ellipse(2, 3, 52, 16, "#8fa0a6", .3) + infantry_badge(), 60, 74), "COMBAT INFANTRY BADGE", 72, 226, wide=True, n=(134, 264), ty=140, ts=13.6, tf=COND, ny=45, nh=68, xs=(58, 236))


def action_badge():
    c, d, l = "#8b9093", "#3f4447", "#d5d9db"
    out = ""
    for q in (1, -1):
        out += g(path(sm("8,-11! 9,-17 16,-19.6 27,-18 36,-13 40,-6! 33,-6 26,-11 18,-13! 14,-9 8,-11!"), c, stroke=d, sw=.7) + "".join(medals.pen(p, d, .5) for p in ("12,-16 14,-13", "18,-18.6 18,-13", "24,-17.6 22,-12.6", "30,-15 26,-11", "35,-12 30,-8", "11,-14 22,-15.4 34,-9")), s=q, sy=1)
    out += path(sm("-40,8! -35,14 -24,18.6 -8,20 8,20 24,18.6 35,14 40,8! 30,9.4 20,12.4 6,13.4 -6,13.4 -20,12.4 -30,9.4"), c, stroke=d, sw=.7) + "".join(medals.pen(f"{x},{19 - abs(x) * .15:.1f} {x * .9:.1f},{13.6 - abs(x) * .1:.1f}", d, .5) for x in range(-32, 33, 6)) + medals.pen("-33,12 -18,15.6 0,16.6 18,15.6 33,12", l, .7)
    out += rect(-40, -8, 80, 16, "#b3b9bb", .8, stroke=d, sw=.8) + path("M-38 1L-30 -4.6H4V5H-30Z", l, stroke=d, sw=.7) + line(-34, .4, 3, .4, d, .6) + ellipse(-24, .2, 2.2, .9, d) + rect(3.6, -8.6, 4, 17, "#9aa0a3", .6, stroke=d, sw=.6)
    out += rect(8, -5, 30, 10, "#8f9598", 1.4, stroke=d, sw=.7) + "".join(line(x, -4.2, x, 4.2, d, 1.1) for x in range(12, 37, 4)) + "".join(line(x + 1.2, -4, x + 1.2, 4, l, .6) for x in range(12, 37, 4))
    out += ellipse(1, 4.6, 6, 7, "#a5abae") + "".join(path(p, "none", stroke=d, sw=.6) for p in ("M-5 4.6A6 7 0 1 0 7 4.6A6 7 0 1 0 -5 4.6Z", "M-4.6 1.6H6.6M-5 4.8H7M-4.4 8H6.4M-1.4 -1.6V10.8M3.4 -1.6V10.8", "M-1.4 -2V-5H3.4V-2M3.4 -5L8 -9"))
    return out


layout("Combat Action Badge", lambda: g(action_badge(), 59, 75.6), "COMBAT ACTION BADGE", 73, 230, n=(151, 282), ty=139.6, ts=12, ny=44, nh=70)


def medical_badge():
    c, d, l = "#85898b", "#3b3f42", "#c3c7c9"
    out = ""
    pts = []
    for i in range(12):
        a = 78 - i * 14.6
        x, y = 34 * math.cos(math.radians(a)), 22.6 * math.sin(math.radians(a))
        pts += [(x, y, a - 96 + 22), (x * .9, y * .9, a - 96 - 22)]
    out += oak_spray(pts + [(-x, y, 180 - a) for x, y, a in pts], c, d, l, .92)
    out += rect(-31, -5.6, 62, 13, "#9a9ea0", .8, stroke=d, sw=.8) + rect(-37, -8, 74, 3.2, l, 1.2, stroke=d, sw=.7) + rect(-37, 6.8, 74, 3.2, l, 1.2, stroke=d, sw=.7)
    wing = "2,0! 6,-6 13,-11 23,-15 30,-16! 28,-11 21,-6 13,-2 5,3!"
    for q in (1, -1):
        out += g(path(sm(wing), l, stroke=d, sw=.7) + "".join(medals.pen(p, d, .5) for p in ("5,-2 14,-9 27,-14", "6,0 15,-5.4 25,-10", "14,-11 13,-3", "20,-13.6 19,-5")), s=q, sy=1)
    out += path("M-3.4 -18H3.4V-12H9V-5.4H3.4V1H-3.4V-5.4H-9V-12H-3.4Z", "#d2d5d6", stroke=d, sw=.9) + line(0, 1, 0, 24, d, 3) + line(0, 1, 0, 24, l, 1.6)
    for p in ("-8,3 -4,8 6,10 4,15 -4,17 -2,21", "8,3 4,8 -6,10 -4,15 4,17 2,21"):
        out += medals.pen(p, d, 3) + medals.pen(p, l, 1.6)
    return out


layout("Combat Medical Badge", lambda: g(medical_badge(), 58.6, 79), "COMBAT MEDICAL BADGE", 69, 232, chars=five, n=(118, 283), ty=140, ts=12, ny=43, nh=71)


# ------------------------------------------------------------------ banner, hearts, honor

@fl("Gold Star Family")
def gold_star_family(k):
    k.face = "#e2ebe9"
    bolts(k, "#f6faf9", "slot", (58, 238), (59, 238), 14, 143)
    decal(k, x=249, y=16.6, w=34, h=10.6)
    head(k, 145, 28.6, 118, 26, INK)
    r, gd, d = "#c0202a", "#cfa23c", "#6a4c14"
    b = path("M17 40H70V113L43.6 111.6L17 113Z", r, stroke="#7a1016", sw=.7) + path("M25 47H62V104H25Z", "#fafafa", stroke="#d8c8a0", sw=.7)
    b += path("M28 52C34 57 52 57 60 51M30 66L36 63M50 62L56 60M29 84L35 81M52 92L58 88M34 99L42 94", "none", stroke="#b9bfc4", sw=1.4) + path("M17 40L20 113L17 113ZM66 40L70 40V113L67 113Z", "#8f1119", .55)
    b += path("M17 113L43.6 111.6L70 113V115.4L43.6 114L17 115.4Z", gd, stroke=d, sw=.4) + line(9, 38.6, 78, 38.6, d, 3) + line(9, 38.2, 78, 38.2, "#e6c56a", 1.4) + circle(9, 38.4, 2, gd, stroke=d, sw=.5) + circle(78, 38.4, 2, gd, stroke=d, sw=.5)
    b += path("M13 39C15 44 14 50 15.4 54M74 39C72 44 73 50 71.6 54", "none", stroke=gd, sw=1.2) + path("M14 53H17L16.4 58H14.4ZM70.4 53H73.4L72.8 58H70.8Z", gd, stroke=d, sw=.4)
    k.add(b, ins.facet_star(43.8, 75, 9.6, "#e8c92c", "#8a6a10", "#fbf08c"))
    num(k, four(k), 115, 246, 44, 69, 8, INK)
    foot(k, "GOLD STAR FAMILY", 70, 225, 140.4, 14)


@fl("Purple Heart")
def purple_heart(k):
    p = "#443a9a"
    k.face = "#dce8ee"
    bolts(k, SLOT, "slot", (61, 240), (61, 240), 11.6, 137)
    decal(k, "#4a45a4", "#a9b0e0", x=252, y=16, w=33, h=10)
    head(k, 151, 22.6, 144, 21, p, WIDE, "900")
    for i, (a, b) in enumerate(zip("PURPLE", ("H", "E", "A", "R", "T"))):
        k.add(lab(30, round(48 + i * 12.2, 1), a, 9.6, p, 6.6))
        k.add(lab(70, round(48 + i * 15.2, 1), b, 9.6, p, 6.6))
    k.add(lab(30, 109, "E", 9.6, p, 6.6))
    m = path("M-12.6 1.6C-6 -.6 6 -.6 12.6 1.6C14 9 13.6 15 8 23.6L4 31H-4L-8 23.6C-13.6 15 -14 9 -12.6 1.6Z", "#3f3596") + path("M-15 4C-16 10 -14.4 14 -13 17M15 4C16 10 14.4 14 13 17", "none", stroke="#8f8ac4", sw=1.2)
    m += rect(-7, 30, 14, 7, "#7fae9a", .8, stroke="#4a6a5a", sw=.5) + "".join(rect(-5 + i * 2, 31, 1, 5.4, "#e08a8a") for i in range(5))
    hrt = "M0 {b}C-{w} {m} -{w} {t} -{q} {t}C-{h} {t} -2 {n} 0 {n}C2 {n} {h} {t} {q} {t}C{w} {t} {w} {m} 0 {b}Z"
    m += path(hrt.format(b=71, w=19, m=54, t=37.4, q=8, h=4, n=40), "#ecc23a", stroke="#a67c12", sw=.7) + path(hrt.format(b=66, w=15, m=53, t=41, q=6.6, h=3, n=43.4), p)
    m += path(sm("-3.4,59! -2.6,55 -5.2,53! -4.4,50.4 -4.6,48 -1.4,45.4 2.4,45.8 5,48.6 4.6,53 3.4,55 5.6,59!"), "#ecc23a", stroke="#a67c12", sw=.4) + path("M-4 59.4H6L3 62H-1Z", "#ecc23a")
    k.add(g(m, 50.4, 41))
    num(k, k.number(9)[4:], 118, 283, 45, 71, 6.6, ratio=.7, inner="#4c5054", inner_w=1.4)
    foot(k, "COMBAT WOUNDED VETERAN", 10, 292, 143.4, 19, p, COND)


def honor_mark(kind):
    """The three Medal of Honor pendants in the plate's blue and gold."""
    b, gd, d, pale = "#2d4c9e", "#d6c25a", "#54501f", "#8fa0c0"
    st = star(0, 0, 25, pale, .42, 90, stroke=gd, sw=1.6)
    st += "".join(line(0, 0, *medals.polar(r, a), c, w) for a in range(90, 450, 72) for r, c, w in ((22, b, 1.2),)) + "".join(line(0, 0, *medals.polar(10, a), b, .8) for a in range(54, 414, 72))
    st += "".join(circle(*medals.polar(25, a), 2.5, gd, stroke=d, sw=.6) for a in range(90, 450, 72))
    out = ""
    if kind != "navy":
        r = 23 if kind == "air" else 20
        for q in (1, -1):
            for i in range(9):
                a = 82 - i * 17
                x, y = medals.polar(r, a)
                out += ellipse(round(q * x, 1), y, 5, 2.8, gd, rotate=q * (a - 90)) + ellipse(round(q * x, 1), y, 4.2, 2, b, rotate=q * (a - 90))
    if kind == "army":
        out += g(st, 0, 1, .9) + circle(0, 1, 9.4, b, stroke=gd, sw=1.2) + g(medals.spread_eagle(.72, gd, d), 0, 1)
        out += rect(-16, -26, 32, 7, gd, .8, stroke=b, sw=1.2) + lab(0, -20.4, "VALOR", 5, b, 21, SANS, "800") + path("M-13 -19L-9 -12M13 -19L9 -12", "none", stroke=b, sw=1.6)
        wing = "1,-29! 4,-36 9,-42 17,-47! 16,-41 13,-34 8,-29 3,-26!"
        for q in (1, -1):
            out += g(path(sm(wing), b, stroke=gd, sw=.7) + "".join(medals.pen(p, gd, .5) for p in ("4,-31 9,-37 15,-44", "6,-29 11,-34 14,-39")), s=q, sy=1)
        return out + path(sm("-3,-27! -3.4,-33 -2,-38 0,-41 3,-40 5,-37.6! 2.6,-37.4 3.4,-32 3,-27!"), b, stroke=gd, sw=.7)
    if kind == "air":
        out += g(st, 0, 0, .98) + circle(0, 0, 9.6, b, stroke=gd, sw=1.2) + path(sm("-3,7! -2,3 -4.6,1! -3.4,-3 -1,-6 3,-5.4 5,-2 4,3 5,7!"), pale, stroke=gd, sw=.6) + path("M-3 -4L-4.4 -7L-1.6 -5.8L0 -8.6L1.6 -6L4 -7.4L4 -3Z", gd)
        out += rect(-17, -39, 34, 6.4, gd, .8, stroke=d, sw=.7) + lab(0, -34.2, "VALOR", 5, b, 20, SANS, "800") + path("M-13 -32H13L9 -25L15 -20L5 -22L0 -16L-5 -22L-15 -20L-9 -25Z", b, stroke=gd, sw=.8) + line(0, -32, 0, -20, gd, 1.4) + path("M-9 -30L-3 -26M9 -30L3 -26", "none", stroke=gd, sw=.8)
        return out
    out += g(st, 0, 0, 1.04) + circle(0, 0, 10.4, b, stroke=gd, sw=1.2) + "".join(circle(*medals.polar(8.8, a), .5, gd) for a in range(0, 360, 24))
    out += path(sm("-5,6! -5.4,1 -4,-3 -5,-5 -3,-6.4 -1.4,-4.6 -1.4,0 -1,6!"), gd, stroke=d, sw=.3) + path(sm("1.4,6! 2,1 1.4,-3 2.6,-5.6 4.6,-4 6,0 6.4,5!"), pale, stroke=gd, sw=.5)
    out += path("M-6 -18C-4 -12 4 -12 6 -18L4 -10H-4Z", gd, stroke=d, sw=.5) + line(0, -20, 0, -28, gd, 2) + circle(0, -31, 3.6, "none", stroke=d, sw=2) + circle(0, -31, 3.6, "none", stroke=gd, sw=1.2)
    return out


def honor(design, kind, at, n):
    @fl(design)
    def paint(k):
        k.face = "#f1f5ec"
        b, o = "#2747ae", "#cf4a26"
        k.add(path("M10 5H33V145H10C6 145 3.6 142 3.6 138V12C3.6 8 6 5 10 5Z", b), "".join(star(18.6, round(17 + i * 22.6, 1), 9.6, WHITE, .4) for i in range(6)))
        for i in range(6):
            y = 5 + i * 25.6
            k.add(rect(267, y, 27, 12.8, o) if 0 < i < 5 else path("M267 5H287C292 5 294 8 294 12V17.8H267Z", o) if i == 0 else path("M267 132.2H294V138C294 142 292 145 287 145H267Z", o))
        bolts(k, kind="dot", xs=(60, 239), yt=13.6, yb=135.6)
        k.add(rect(252, 17.6, 34, 10, "#3553b4"), lab(269, 25.2, "DECAL", 6, "#b9c6ee", 21, SANS, "400"))
        head(k, 152, 27.4, 143, 20.4, b, WIDE, "900")
        for i, (t, w) in enumerate((("MEDAL", 71), ("OF", 26), ("HONOR", 72))):
            k.add(lab(79, round(61 + i * 20, 1), t, 17, o, w, "Rockwell,'Roboto Slab',Georgia,'Times New Roman',serif", "700"))
        k.add(g(honor_mark(kind), *at))
        num(k, dies.letters(k.slug, 1) + k.number(1), *n, 44, 68, 8, "#2a2a86")
        foot(k, "SUNSHINE STATE", 79, 218, 140.6, 13.6, b, SANS, "900", stroke=b, sw=.7)
    return paint


honor("Medal of Honor (Air Force)", "air", (150.4, 83, 1.06), (187, 252))
honor("Medal of Honor (Army)", "army", (149.4, 82, .98), (185, 249))
honor("Medal of Honor (Navy)", "navy", (148.6, 79.4, .92), (187, 252))


# ------------------------------------------------------------------ guard, reserve, paratrooper

def minute_man():
    """The Minute Man in ink and shadow: hat, coat, musket across him, his coat over the plough behind. About 40 by 76, centred."""
    n, p, m = "#1b2036", "#d8e0e4", "#5d6880"
    out = path(sm("-18,37.4! -12,34 -2,35 8,33.6 20,35 26,37.4!"), n)
    # the plough: its beam and handle, with a coat thrown over it
    out += path("M8 34L12 20L22 9L24.6 10.6L16 21L14 34Z", n) + path(sm("7,35! 8,24 10,15 14,12.6 19,16 21,24 22.4,35!"), n) + path("M12 18C11 24 11 29 12 34M16 17C16.4 23 17 29 18 34", "none", stroke=m, sw=.7)
    # legs apart, breeches to the knee, stockings, shoes
    out += path(sm("-9.4,2! -11.4,10 -11.6,19! -5.6,20 -3.6,12 -.6,6! 2,13 3.4,20! 9,19 9.6,10 9.4,2!"), n)
    out += path(sm("-11.2,19.6! -12,25 -11,32! -6.6,32 -5.8,26 -5.8,20.4!"), m, stroke=n, sw=.9) + path(sm("3.6,20.4! 3.8,26 4.6,32! 9,32 9.4,26 8.8,19.6!"), m, stroke=n, sw=.9)
    out += path("M-16.6 35.4C-15.6 32.4 -11 31.4 -6.4 32V35.6ZM4.4 35.6V32C8 31.4 12.6 32.4 14 35.4Z", "#0d101c")
    # coat, open shirt, sleeves; the right hand on the barrel, the left at his side
    out += path(sm("-6,-24.4! 5,-24.4 11,-20.6 13.6,-11 13.4,1 12,8! 3,6.6 -7.6,8! -9,0 -8.4,-7! -11.6,-3.6 -14.6,-3.4 -16,-7 -13,-16 -10.4,-22!"), n) + path("M-4.4 -23.4L-1.4 -10L1.4 -23.4Z", p) + path("M5 -20C8.6 -13 9.4 -4 8.6 5M-7 -18C-8.4 -11 -7.4 -1 -7.4 5", "none", stroke=m, sw=.9)
    out += path("M-15 -5C-14 -1 -11 2 -7 3.4L-5 1C-8.4 -.6 -10.4 -3 -11 -6Z", p, stroke=n, sw=.7)
    # head under a round hat
    out += path(sm("-4,-33! -4,-29 -1.8,-25 1.4,-25 3.6,-29 3.6,-33!"), p, stroke=n, sw=.7) + path("M-3 -30.6L-1 -30.2M1 -30.2H3M-.4 -28.6V-27.8M-1.6 -26.6H1.2", "none", stroke=n, sw=.7) + path("M3 -33C5.4 -29 4.6 -25 2.4 -23.6H5C7 -26 6.4 -30.4 5 -33Z", n)
    out += path(sm("-9,-32! -5.4,-33.6 -4.6,-37.4 0,-38.8 4.4,-37.4 5.4,-33.4 9.4,-31.6! 4,-30.8 -4,-31"), n) + path("M-4.6 -33.8C-2 -34.8 3 -34.8 5.2 -33.8", "none", stroke=m, sw=.8)
    # musket: butt low at the left, muzzle over the shoulder
    out += path("M15.4 -30.6L16.8 -29.8L-6.6 11L-10 20L-14 18L-10.6 9.4Z", "#3a4056", stroke="#0d101c", sw=.7) + line(15, -28.4, -8, 11, "#d3dade", .7)
    return out + path("M4 -12.6C7 -14.4 10 -13 11.4 -10L7 -7.4L3.4 -9Z", p, stroke=n, sw=.7)


@fl("National Guard")
def national_guard(k):
    n, r = "#1c3057", "#d92e3a"
    k.face = "#e0e8ea"
    k.add(rect(0, 0, 300, 150, "#c9d2d4"), rect(6, 6, 288, 137.6, "#e2e9eb", rx=6), path("M12 6H288C292 6 294 9 294 13V39H6V13C6 9 8 6 12 6Z", r), path("M6 117.6H294V137C294 141 292 143.6 288 143.6H12C8 143.6 6 141 6 137Z", n))
    bolts(k, kind="dot", xs=(63, 239), xb=(63, 239), yt=16.6, yb=135)
    k.add(rect(252, 17.6, 33, 10, "#4a1a20"))
    head(k, 151.6, 33, 116, 24, "#f4f1f0")
    k.add(lab(45, 75, "Since", 21, n, 58, OLDSERIF, "700", style="italic"), lab(43, 95.6, "1565", 21, n, 48, OLDSERIF, "700", style="italic"), g(minute_man(), 91, 78.4, 1.0))
    num(k, four(k), 152, 281, 47, 68, 8)
    foot(k, "NATIONAL GUARD", 79, 224, 136, 14.4, "#f2f4f6")


def small_seal(field, ring, edge, body, r=15.4):
    return circle(0, 0, r, edge) + circle(0, 0, r - 1.2, ring) + circle(0, 0, r - 4.2, field, stroke=edge, sw=.7) + "".join(circle(*medals.polar(r - 2.7, a), .5, edge, .9) for a in range(0, 360, 12)) + body


def reserve_seals():
    gd, n = "#d8ab3c", "#1f3560"
    army = small_seal("#4a3a24", "#33261c", gd, g(medals.spread_eagle(.94, gd, "#4a3210"), 0, 1) + circle(0, -1.6, 3.4, "#f0cf74", stroke="#4a3210", sw=.6))
    coast = small_seal("#274a78", n, "#4a6a90", g(path("M-1.4 -8H1.4V5H-1.4ZM-4.6 -6H4.6V-4H-4.6ZM-8 1C-6 7 6 7 8 1L6.4 1.4C4 4.6 -4 4.6 -6.4 1.4Z", "#e0964a", stroke="#5a3010", sw=.4), rotate=38) + g(path("M-1.4 -8H1.4V5H-1.4ZM-4.6 -6H4.6V-4H-4.6ZM-8 1C-6 7 6 7 8 1L6.4 1.4C4 4.6 -4 4.6 -6.4 1.4Z", "#e0964a", stroke="#5a3010", sw=.4), rotate=-38) + ins.shield_us(0, -3.6, 3.4, 8))
    navy = small_seal("#eef2f2", "#2a7f9a", gd, g(medals.spread_eagle(.86, "#6a4a30", "#2a1a10", shield="#c8302c"), 0, .4))
    marine = small_seal("#c92f2c", n, "#8a94a4", fit("insignia.egA", 0, 0, h=17))
    air = path("M-11 -14C-6 -11.6 6 -11.6 11 -14L13 -11.6C11.6 -6 14 2 8 9L0 14.4L-8 9C-14 2 -11.6 -6 -13 -11.6Z", "#1f62ae", stroke=gd, sw=1.4) + path("M-2 7C-8 2 -8 -5 -5.6 -10L-3.6 -8C-5 -3 -3.6 0 -1 3L-1 -8H1V3C3.6 0 5 -3 3.6 -8L5.6 -10C8 -5 8 2 2 7L0 11Z", "#eef2f4", stroke="#123a6a", sw=.4) + circle(0, -4.6, 2.2, "#f0c23a")
    air += path("M-15 8C-8 16 8 16 15 8L14.6 12C8 19.4 -8 19.4 -14.6 12Z", "#f0eecb", stroke="#2a7f9a", sw=.8)
    return "".join(g(b, x, y, s) for b, x, y, s in ((army, 64.6, 51.4, 1), (coast, 38, 71.6, 1), (navy, 91.2, 72, 1.02), (air, 48.4, 102, .94), (marine, 81.4, 103, .94)))


layout("U.S. Reserve", reserve_seals, "U.S. RESERVE", 93, 215, chars=five, n=(121, 283), ty=140.4, ts=14.6, ny=46, nh=69, hx=153, hw=114, xs=(66, 242))


def glider_wings():
    """The glider badge: a glider head-on between curled wings, in black line work; 88 wide."""
    w = "6,17! 15,20 27,19 37,13 43,4 43,-7 38,-16 29,-20 20,-19 15,-13 16,-7! 20,-6 23,-10 28,-9 31,-5! 12,-4! 9,4 5,9!"
    out = path(sm(w), WHITE, stroke=INK, sw=1.9)
    out += "".join(medals.pen(p, INK, 1.5) for p in ("24,-19 24,-11", "31,-19 28,-10", "37,-15 31,-7", "42,-8 33,-4", "43,0 33,-1 14,0", "41,7 30,4 12,5", "35,14 26,9 11,9", "26,19 20,13 10,12", "16,20 13,16 7,14"))
    out += g(out, s=-1, sy=1)
    out += path("M-42 -6.4L-8 -7.4H8L42 -6.4V-3.4L8 -2.6H-8L-42 -3.4Z", WHITE, stroke=INK, sw=1.4) + path("M-24 -3L-8 9M24 -3L8 9", "none", stroke=INK, sw=1.5)
    out += path(sm("-7.4,-7! -5,-13 0,-16.6 5,-13 7.4,-7! 9.4,0 9.6,9! 6,17 0,19 -6,17 -9.6,9! -9.4,0"), WHITE, stroke=INK, sw=1.6)
    out += path("M-5.4 -6.4L-3.6 -11H3.6L5.4 -6.4Z", "#8f9496", stroke=INK, sw=.9) + path("M-8 0H8L8.6 6H-8.6Z", "#5b6063", stroke=INK, sw=1) + path("M-3 0V6M3 0V6", "none", stroke=WHITE, sw=.9)
    return out + path("M-8.4 9.6H8.4M-6.6 13.4H6.6M-4 19L-5 23H5L4 19", "none", stroke=INK, sw=1.5)


@fl("U.S. Paratrooper")
def paratrooper(k):
    b, r = "#2a56b0", "#d8452e"
    k.face = "#dfe8ea"
    k.add(rect(5, 6.6, 288, 137.6, "none", rx=11, stroke=r, sw=3.6))
    bolts(k, SLOT, "slot", (60, 236), (62, 237), 15.6, 138)
    decal(k, x=249, y=18.4, w=33, h=9.6)
    k.add(lab(148.6, 34.6, "FLORIDA", 27, b, 145, "Rockwell,'Roboto Slab',Georgia,'Times New Roman',serif", "900"))
    k.add(g(medals.jump_wings(), 55, 57, .82), g(glider_wings(), 55, 97.4, .83))
    num(k, five(k), 120, 279, 49, 66, 6.8)
    k.over(dies.fit("US", 66, 83, 126, 15, 2.6, b, .76), dies.fit("PARATROOPER", 91, 232, 126, 15, 2.6, b, .76))


# ------------------------------------------------------------------ the scenes

def gunship():
    """A four-engined gunship head-on, high wing, propellers turning, fuselage at the origin."""
    c, d, l, y = "#6f8aa8", "#3b4f6c", "#a9bfd4", "#d9a94a"
    out = path("M-3 -46L3 -46L5 -18H-5Z", d) + path("M-3 -46L0 -47L1 -18H-5Z", l, .5) + path("M-60 -32H60L56 -28H-56Z", d, .8)
    out += path("M-124 -20L-20 -15H20L230 -14.6V-10.6L20 -4H-20L-124 -13Z", c) + path("M-124 -20L-20 -15H20L230 -14.6V-13L20 -12H-20L-124 -17Z", l, .8) + path("M-124 -13L-20 -4H20L230 -10.6", "none", stroke=d, sw=1)
    for x, s in ((-88, .86), (-50, 1), (56, 1), (106, .9)):
        out += g(circle(0, 0, 15, "#e6eef6", .3) + "".join(path("M-1.2 0L-2 -15L1 -16L1.4 0Z", d, .75) if False else g(path("M-1.2 0L-2 -14.6L.8 -15.4L1.4 0Z", d, .7), rotate=a) for a in (18, 108, 198, 288)) + ellipse(0, 0, 5, 6, c) + ellipse(0, 1, 3.4, 4.2, d) + circle(0, 0, 1.6, y), x, -8, s)
    out += path(sm("-20,-8! -22,4 -21,18 -14,28 -4,33 6,32 15,26 20,14 21,2 18,-9! 8,-17 -8,-17"), c) + path(sm("-20,-8! -22,4 -21,18 -14,28 -4,33! -8,20 -10,4 -8,-16!"), l, .55) + path(sm("8,-15! 14,0 13,16 6,32! 15,26 20,14 21,2 18,-9!"), d, .5)
    out += path("M-14 -7L-5 -10H5L14 -7L15 -1L6 -3H-6L-15 -1Z", "#22304a") + path("M-6 -10V-3M0 -10V-3M6 -10V-3", "none", stroke=l, sw=.8) + ellipse(0, 14, 9.4, 9, d, .6) + ellipse(-2, 12, 5, 5, l, .5)
    out += path("M-25 8C-28 14 -28 22 -23 26L-18 22L-20 8Z", y, .7) + path("M22 6C27 12 27 20 22 24L18 20L20 6Z", y, .6) + path("M7 29L13 37L16 36L11 27Z", d) + circle(-4, 25, 2, "#22304a")
    return out


def cloud(x, y, s, c=WHITE, o=.8):
    """A ragged bank of cloud, 90 wide, with no hard edge along the bottom."""
    a = "-46,4 -36,-6 -24,-5 -16,-15 -2,-17 8,-9 18,-13 30,-7 34,0 46,4 36,10 20,9 10,15 -6,11 -20,16 -34,10"
    b = "-28,2 -18,-4 -8,-10 4,-9 12,-3 24,-4 30,2 16,5 2,8 -14,6"
    return g(path(sm(a), c, o * .6) + path(sm(b), c, o), x, y, s)


@fl("Air Force Combat Action Medal")
def combat_action_medal(k):
    k.face = k.lin([(0, "#7fa4d2"), (.35, "#a6c1e2"), (.65, "#cddcf0"), (1, "#86a5d6")])
    k.add(cloud(236, 104, 1.9, "#eef3fb", .7), cloud(128, 96, 1.7, "#f4f7fc", .85), cloud(66, 122, 1.4, "#eef3fb", .6), cloud(262, 56, 1.1, "#eef3fb", .6), cloud(26, 34, .8, "#dfe9f6", .6), cloud(180, 134, 1.6, "#c3d5ee", .5), path("M180 48C220 54 262 66 300 92L300 98C258 74 216 62 180 54Z", "#e0b26a", .55), path("M0 72C24 78 40 92 44 114C28 106 10 100 0 100Z", "#4a84c0", .7), path("M0 60C20 56 60 52 82 58L60 66C40 62 16 66 0 70Z", "#e0b26a", .4))
    k.add(g(gunship(), 86, 48, .98))
    bolts(k, WHITE, "slot", (58, 239), (58, 239), 14.4, 136)
    decal(k, x=253, y=17, w=34, h=10.4)
    head(k, 147, 32, 118, 25, "#1d2430")
    k.add(g(medals._combat_af_ribbon(), 40.4, 44, 1.36, 1.34), g(ins._loop(0, "#c9ccd0", "#33363c"), 40.4, 82, 1.2), g(medals.PENDANT["combat_af"](), 40.4, 97.6, 1.06))
    num(k, five(k), 116, 285, 44, 69, 8.2)
    foot(k, "AIR FORCE", 122, 180, 129.4, 9.6, "#1d2430")
    foot(k, "COMBAT ACTION MEDAL", 88, 214, 140.4, 9.6, "#1d2430")


def prone_marine():
    """A helmeted Marine lying behind a machine gun aimed left, in faded browns."""
    a, b, c, d = "#b5aaa9", "#988c8c", "#776b6d", "#5c5153"
    out = path(sm("196,62! 214,50 236,58 262,62 286,74 300,78! 300,150! 176,150! 170,128 186,112 180,92 184,74"), b, .75)
    out += path(sm("206,52! 204,34 214,20 232,15 250,18 262,30 264,48! 250,54 232,46 216,50"), a) + path(sm("206,52! 204,34 214,20 232,15 250,18 262,30 264,48!"), "none", stroke=c, sw=1.6) + path("M212 32L222 24L232 30L226 38ZM238 20L250 24L248 34L238 30ZM250 38L260 40L258 48L248 46Z", b, .9) + medals.pen("208,46 226,40 246,44 263,42", d, 1.6)
    out += path(sm("212,52! 210,62 216,72 228,75 238,70 244,54!"), "#c4b7b2") + path("M212 60H224M214 58L222 56", "none", stroke=d, sw=1.6)
    out += path(sm("244,56! 262,64 278,82 288,106 290,130! 262,126 246,110 238,88"), a, .8) + medals.pen("252,66 266,84 274,112", c, 1.6) + medals.pen("262,66 280,88 286,120", c, 1.2) + path(sm("214,92! 226,84 242,88 250,98 240,108 222,108"), "#c4b7b2", .9) + medals.pen("222,90 226,104", c, 1) + medals.pen("230,88 234,105", c, 1)
    out += path("M104 80.6L150 78V75H196L212 70L236 74L240 86L214 90L196 86H150V84L104 84.4Z", d) + path("M150 80H196V83H150Z", a, .5) + path("M160 86L150 112M168 86L176 112M188 70V75M196 86L190 98H200L206 88Z", d, stroke=d, sw=2.2)
    return out


@fl("Combat Action Ribbon")
def combat_action_ribbon(k):
    k.face = k.lin([(0, "#a89c9d"), (.4, "#b9aeb0"), (1, "#cdc5c8")])
    bush, dk = "#8d7f81", "#6f6264"
    k.add(path(sm("0,20! 14,12 30,16 48,10 66,18 84,14 104,22 128,18 150,26 190,20 230,10 262,14 300,8! 300,0! 0,0!"), "#c3b9b9", .6),
          "".join(path(sm(f"{x - w},{y}! {x - w * .8},{y - h * .7} {x - w * .2},{y - h} {x + w * .5},{y - h * .8} {x + w},{y}! {x + w * .3},{y + h * .3} {x - w * .5},{y + h * .26}"), c, .8) for x, y, w, h, c in ((22, 24, 26, 13, bush), (66, 30, 34, 12, dk), (124, 26, 24, 10, bush), (40, 40, 44, 9, bush), (168, 34, 30, 9, dk), (106, 42, 40, 7, bush), (276, 30, 28, 14, dk), (240, 12, 24, 9, dk))),
          path(sm("0,56! 60,50 130,54 200,48! 200,60! 120,64 50,60 0,66!"), "#d5ccce", .5), prone_marine(),
          "".join(path(f"M{x} 150L{x - 4} {150 - h}L{x + 1} {150 - h * .6}L{x + 5} {150 - h * .95}L{x + 5} 150Z", dk, .7) for x, h in ((246, 18), (256, 26), (266, 30), (276, 24), (286, 32), (230, 12))))
    bolts(k, "#8d8887", "slot", (62, 239), (62, 239), 13, 137)
    decal(k, x=252, y=15.6, w=33, h=9.6)
    head(k, 150, 30.6, 117, 25, "#2c292b")
    bar = [("#252a72", 17), ("#ece14a", 17), ("#d5303a", 1.8), (W_, 1.8), ("#252a72", 1.8), ("#ece14a", 16), ("#d5303a", 17)]
    bar2 = [("#252a72", 13), ("#ece14a", 17.4), ("#d5303a", 1.6), (W_, 4), ("#d5303a", 0.01), ("#252a72", 2), (W_, 1.4), ("#ece14a", 17), ("#dc3048", 13)]
    k.add(ins.bar(18, 47.4, 75, 22.4, bar, "#55484a", .5), ins.bar(18, 80, 75, 22.4, bar2, "#55484a", .5))
    num(k, five(k), 120, 284, 45, 70, 8)
    foot(k, "COMBAT ACTION RIBBON", 73, 230, 141.6, 12, "#2c292b")


@fl("Distinguished Flying Cross")
def distinguished_flying_cross(k):
    k.face = k.lin([(0, "#8fc0d4"), (.45, "#79b1cb"), (1, "#8dbdd0")])
    for x, y, rx, ry, c, o in ((60, 54, 70, 7, "#b5d6e2", .45), (190, 40, 100, 6, "#6aa6c2", .4), (250, 70, 70, 9, "#a9cfdd", .5), (120, 84, 90, 7, "#649fbd", .35), (40, 108, 60, 8, "#b5d6e2", .5), (170, 112, 110, 7, "#a9cfdd", .5), (260, 128, 60, 8, "#6aa6c2", .4), (90, 132, 90, 6, "#b9d8e3", .4), (110, 30, 70, 5, "#b5d6e2", .4)):
        k.add(path(sm(f"{x - rx},{y} {x - rx * .4},{y - ry} {x + rx * .2},{y - ry * .5} {x + rx},{y - ry * .2} {x + rx * .5},{y + ry * .7} {x - rx * .3},{y + ry}"), c, o))
    bolts(k, SLOT, "slot", (60, 240), (60, 240), 14, 137)
    decal(k, x=252, y=15.6, w=34, h=10, ink="#6f7678")
    head(k, 150, 31, 117, 25)
    gd, d = "#cfa968", "#5a4014"
    k.add(shade(49, 103, 16, "cross"), g(bar_ribbon(DFC, 33, 33, gd, d) + path("M-1.6 35H1.6L1 41H-1Z", gd, stroke=d, sw=.5) + g(flying_cross(), 0, 66), 49, 37))
    num(k, four(k), 153, 284, 46, 70, 8)
    foot(k, "DISTINGUISHED FLYING CROSS", 71, 231, 140.4, 10)


def navy_dolphins():
    """The submariner's badge in dark pewter: two dolphins lying nose-in either side of a surfaced boat's bow; 110 wide."""
    c, d, l, m = "#434042", "#121113", "#b4aeaa", "#6b6664"
    f = path("M27 -8C28.6 -11.4 32 -13.6 36.6 -13.6C35 -11 35 -8.6 36.6 -5.6Z", c, stroke=d, sw=.9)                 # back fin
    f += path("M46.4 2.6C46.6 -2.4 49.4 -7.4 55.4 -9.4C54.8 -5.4 53.8 -2.4 51.8 .4C54 2.4 55.4 5.4 55.4 9.4C50.8 9 47.6 6.6 46.4 2.6Z", c, stroke=d, sw=.9)  # tail
    f += path("M6.6 4.4C6.4 2.6 8 1.6 11.4 1C11 -5.4 14.6 -10 20.4 -10.4C28 -10.8 38 -6.6 48.4 .6C49.6 1.6 49.4 3.4 47.8 3.8C39 6.2 31 9.8 22.6 10C17.4 10 13.6 8.4 11.8 6C9.4 6.4 7 6 6.6 4.4Z", c, stroke=d, sw=1)  # beak, round head, body
    f += path("M12.4 6C16 5 19 5.4 24 5C32 4.4 40 3.2 47.6 2.8C39 5.6 31 8.8 22.6 9C18 9 14.4 7.8 12.4 6Z", m)               # pale belly
    f += path("M20.6 5C20.8 8 22 10.6 25 12.4C26 10 26 7.4 24.6 5Z", c, stroke=d, sw=.9)                               # flipper
    f += medals.pen("7.4,4 11,3.8 14.6,2.6", d, .9) + medals.pen("14,-5.6 17,-8 21,-8.4 29,-6.4 38,-2.4 46,1.4", l, 1.1) + medals.pen("49.6,1 52.6,-5.4", l, .7) + medals.pen("49.4,4 53,7", l, .7) + medals.pen("30.4,-9.4 34,-12", l, .7)
    f += ellipse(16.8, -1.8, 1.5, 1.1, l) + circle(16.5, -1.8, .8, d)                                                # eye
    out = f + g(f, s=-1, sy=1)
    out += path("M-34 9.6C-24 8.4 -14 9.4 -5 12H5C14 9.4 24 8.4 34 9.6C26 14.6 12 20.4 0 22.4C-12 20.4 -26 14.6 -34 9.6Z", c, stroke=d, sw=1) + path("M-27 10.8C-18 11 -10 13 -4 15.4M27 10.8C18 11 10 13 4 15.4M-14 15C-9 16.4 -4 18 0 19.6C4 18 9 16.4 14 15", "none", stroke=l, sw=.8)
    return out + path("M-5.4 13.4L-4.8 -9H-2.4V-17H2.4V-9H4.8L5.4 13.4Z", c, stroke=d, sw=1) + path("M-2.4 -7V11M0 -15V-8M2.4 -7V11", "none", stroke=l, sw=.9)


@fl("Navy Submariner")
def navy_submariner(k):
    k.face = k.lin([(0, "#7fbbd6"), (.2, "#8cc2da"), (.215, "#4d86b8"), (.42, "#5b95c4"), (.7, "#4c8cc2"), (1, "#5c9acb")])
    hull, sh, hi = "#4f7898", "#365a78", "#7fa5bd"
    wave = "".join(path(f"M{x} {y}C{x + w * .3} {y - 2} {x + w * .6} {y + 2} {x + w} {y}", "none", stroke=c, sw=1.2, cap="round", opacity=.55) for x, y, w, c in ((10, 40, 34, "#8fbcdc"), (120, 38, 40, "#8fbcdc"), (190, 44, 60, "#7fb0d4"), (30, 48, 30, "#3a70a0"), (150, 50, 50, "#3a70a0"), (240, 38, 50, "#3a70a0"), (4, 110, 40, "#8fc0e2"), (60, 122, 60, "#3a74a8"), (130, 116, 50, "#8fc0e2"), (200, 124, 70, "#3a74a8"), (20, 136, 50, "#8fc0e2"), (220, 108, 60, "#8fc0e2"), (120, 134, 70, "#3a74a8")))
    sub = path("M70 34C70 29 76 27.4 84 27.4C93 27.4 99 29 100 33L101 74C92 79 78 79 69 74Z", hull) + path("M70 34C70 29 76 27.4 80 27.4L79 77L69 74Z", hi, .6) + path("M92 28C97 28.6 99.6 30.6 100 33L101 74C98 76 95 77 92 77.4Z", sh, .7) + path("M52 47.6L72 45H98L120 47.6L98 50.4H72Z", sh) + path("M52 47.6L72 45H98L120 47.6H72Z", hi, .7)
    sub += line(80, 28, 80, 3, sh, 2.4) + line(87, 28, 87, 1, sh, 3) + line(93, 28, 93, 12, hull, 1.6) + line(76, 28, 76, 12, "#e9eef0", .8) + path("M65 11.6H75.6V17H65Z", "#e9c9cc") + path("M65 12.4H75.6M65 14.6H75.6M65 16.6H75.6", "none", stroke="#c8383e", sw=.8) + rect(71.4, 11.6, 4.2, 2.8, "#2a4a8a")
    foam = path(sm("0,62! 30,59 60,62 100,58 150,62 210,58 300,63! 300,66! 220,63 150,67 90,64 40,67 0,66!"), "#eaf2f8", .75) + path(sm("40,76! 58,72 72,74 90,70 112,74 140,72 170,76! 150,80 118,79 92,81 60,80"), WHITE, .9) + path(sm("0,79! 40,76 90,80 160,76 190,80! 130,84 60,83 0,84!"), "#eaf2f8", .7) + path(sm("118,68! 160,66 220,70 300,68! 300,71! 220,74 160,70"), "#dfeaf4", .6)
    k.add(wave, sub, foam)
    bolts(k, WHITE, "slot", (57, 239), (57, 239), 11.6, 138)
    decal(k, x=252, y=14, w=34, h=10.6)
    head(k, 147.6, 27, 119, 26, "#15171a")
    k.add(ellipse(65, 97, 48, 9, "#2a5a88", .35), g(navy_dolphins(), 65, 89))
    num(k, four(k), 150, 284, 44, 71, 8.2)
    foot(k, "NAVY SUBMARINER", 74, 222, 139.6, 13.4, "#15171a")


@fl("Vets of the U.S. Armed Forces")
def veteran(k):
    k.face = "#d6e2ee"
    b, r = "#7fa3d0", "#ee9088"
    k.add(path("M232 0H300V14C276 26 262 42 250 57L236 38C232 26 222 12 212 3Z", "#dde6ee"),
          path("M236 38C250 26 272 14 300 2V38C284 46 270 54 257 64Z", r), path("M206 0H252L226 20C222 12 214 4 206 0Z", r),
          path("M300 86C268 90 236 98 206 112C184 122 162 134 142 150H222C246 138 272 124 300 118Z", r), path("M300 86C270 88 240 96 212 109L214 114C242 102 270 94 300 92Z", "#f7bdb8", .8),
          path(sm("0,0! 206,0! 218,8 234,34 244,48 258,63! 236,74 208,76 184,82 166,94 144,108 118,122 90,132 60,134 30,138 0,146!"), b), path(sm("100,0! 150,30 170,60 166,94! 144,108 118,122 90,132! 120,100 124,60 100,0!"), "#6f95c6", .5), path(sm("206,0! 218,8 234,34 244,48 258,63! 236,74 208,76! 220,50 212,20 196,0!"), "#98b6dc", .7))
    st = "#e4ecf4"
    for x, y, s, a in ((24, 14, 6, 0), (60, 24, 9, 10), (36, 37, 11, -8), (8, 54, 9, 6), (88, 12, 8, 0), (92, 34, 8, 14), (124, 24, 7, 0), (50, 74, 11, 8), (20, 93, 14, -4), (62, 113, 10, 10), (150, 12, 7, 6), (152, 46, 8, 12), (180, 24, 7, 0), (112, 62, 8, 0), (196, 44, 7, 8), (222, 61, 9, 10), (110, 96, 8, 0), (188, 60, 7, 4), (150, 82, 7, 0)):
        k.add(star(x, y, s, st, .4, -90 + a))
    bolts(k, SLOT, "slot", (58, 239), (58, 239), 14.6, 137)
    decal(k, x=251, y=17.6, w=33, h=9.6, ink="#6f7678")
    head(k, 147, 32, 118, 25)
    num(k, five(k), 64, 232, 45, 69, 8.2)
    foot(k, "VETERAN", 106, 191, 137, 16)


def armed_woman(c="#33261c"):
    """A woman soldier in silhouette facing right, hair to her collar, a rifle held low across her."""
    out = path(sm("17,126! 17,104 15.4,88 16.6,73 20,65 28,61 34,58.6 34.4,54! 29,52 26.6,46 26.8,37 31,30.6 38,28.4 44.6,31! 48.6,33.6 48,36! 47.4,39 48,42 50,45.6! 47.8,47 48,50 46.6,53.4 42.4,54! 42.6,58 50,61 56,64 60,69! 65,73 70,78 73,84! 71,88 62,88 57,85! 52,82! 51,92 55,104 58,126!"), c)
    out += path(sm("30,32! 25.4,38 25.4,47 28,54.6 34,56! 38,54 37,44 39,34!"), c)
    gun = path("M54 70L60 64L62 68L66 65L70 68L67 71L78 80L91 88.6L105 99.4L103.6 101.4L89 92L74 86L64 80L56 82L52 78Z", c) + path("M66 79L62 90L67 91L72 83ZM74 85L73 93L77 94L79 87Z", c) + line(88, 86, 92, 84, c, 1.6)
    return out + gun + path("M44 90C54 92 66 92 78 88L80 84L74 82L60 84L48 80Z", c)


def palm_shape(x, base, top, c, s=1.0):
    out = path(f"M{x - 1.6} {base}C{x - 1} {(base + top) / 2} {x - 1.4} {top + 14} {x} {top}L{x + 2} {top}C{x + 1.4} {top + 14} {x + 2} {(base + top) / 2} {x + 2.6} {base}Z", c)
    fr = "M0 0C4 -7 11 -9 18 -5L14 -5.4L17 -1L11.6 -4L12.4 1L8 -3L7 3L4 -1Z"
    return out + "".join(g(path(fr, c), x + 1, top, s if q > 0 else -s, s, rotate=a) for q, a in ((1, 0), (1, 38), (1, -42), (1, 74), (-1, 0), (-1, -36), (-1, 42), (-1, -72)))


def reeds(xs, base, c, h=26):
    out = ""
    for i, x in enumerate(xs):
        t = h * (.55 + ((i * 37) % 10) / 18)
        out += path(f"M{x} {base}C{x} {base - t * .5:.1f} {x + (i % 3 - 1) * 3} {base - t * .8:.1f} {x + (i % 3 - 1) * 5} {base - t:.1f}", "none", stroke=c, sw=1.1, cap="round")
    return out


@fl("Woman Veteran")
def woman_veteran(k):
    dk = "#33261c"
    k.face = k.lin([(0, "#e3a048"), (.3, "#e59038"), (.7, "#d86a26"), (1, "#c8551f")])
    k.add(circle(99, 111, 5, "#f0c070", .95))
    land = path(sm("0,126! 40,123 80,126 120,123 160,125 200,122 240,125 300,123! 300,150! 0,150!"), dk)
    k.add(palm_shape(113, 128, 41, dk, 1.0), palm_shape(202, 126, 62, dk, .8), reeds((226, 232, 238, 246, 252, 258, 262, 268, 274, 280), 126, dk, 30), reeds((60, 70, 140, 148, 156, 172, 184, 216), 126, dk, 12), land, armed_woman(dk))
    bolts(k, "#85695a", "slot", (63, 241), (63, 241), 13.6, 140)
    decal(k, "#5a4030", "#8a6a50", x=252, y=15, w=33, h=10)
    k.add(lab(150, 26, "FLORIDA", 25, "#e8c48a", 116, stroke="#4a5a5e", sw=2.2), lab(150, 26, "FLORIDA", 25, "#e9b264", 116, stroke="#dfe6e2", sw=.7))
    num(k, five(k), 120, 284, 45, 71, 8, WHITE)
    foot(k, "WOMAN VETERAN", 95, 208, 144, 13, "#d8c8b8", SANS, "400")


@fl("World War II Veteran")
def ww2_veteran(k):
    k.face = k.lin([(0, "#8a1a24"), (.16, "#a22a32"), (.34, "#b87078"), (.5, "#d3d8e4"), (.56, "#cfe8f2"), (.72, "#4fa9d8"), (.84, "#2f7fc0"), (1, "#2f7fc0")])
    dk = "#1c1c20"
    k.add(state_shape("Florida", 6, 27, 101, "#e2e7ec", h=91), path(sm("0,122! 60,120 120,122 200,119 260,121 300,119! 300,150! 0,150!"), dk), reeds(range(12, 74, 5), 122, dk, 18), reeds(range(116, 230, 6), 122, dk, 14))
    bolts(k, WHITE, "slot", (56, 240), (57, 240), 13.6, 137)
    k.add(rect(254, 17.6, 34, 9.4, "#4a1118"), line(252, 36, 290, 36, "#d8a8ac", 1.2, .6))
    head(k, 148.6, 29, 160, 24, "#e9ecee", stroke="#4a2a30", sw=1.4)
    k.add(lab(148.6, 29, "FLORIDA", 24, "#eef0f1", 160))
    k.add(g(service_medal("ww2", 34, 51, 16.6, (("#d9b45a", "#b59a55"),)), 29, 34.4))
    num(k, four(k), 151, 287, 45, 68, 8.4)
    foot(k, "WWII VETERAN", 92, 207, 139.6, 13, "#e6eaec")


# ------------------------------------------------------------------ the orange and the state

def grove(k, dx=0.0, dy=0.0, ink=False, s=1.0, state=(82, 31.6, 114, 110), tint="#62b59c"):
    """Florida's standard scene: the state in green behind two oranges, dark leaves and blossom."""
    leaf, rib = ("#16201c", "#e9edeb") if ink else ("#146a52", "#8fd0bb")
    o, od, ol = "#ee6a26", "#1c2a24", "#f7a060"
    k.add(state_shape("Florida", *state[:3], tint, h=state[3]))
    art = circle(166, 70, 19, o, stroke=od, sw=.9) + path("M172 54C182 60 184 72 178 82", "none", stroke=ol, sw=2, opacity=.6)
    art += circle(135, 95, 20, o, stroke=od, sw=.9) + path("M121 88C118 98 122 108 132 111", "none", stroke="#c94d12", sw=2.4, opacity=.6) + ellipse(129, 85, 5, 3, ol, .7, rotate=-30)
    for d, veins in (("120,55! 128,53 137,56 145,62 151,70! 141,72 131,69 124,63", "124,57 136,63 149,69"), ("119,80! 121,70 128,63 138,61 147,63! 144,72 136,80 127,83", "121,79 132,70 145,64"), ("132,52! 140,47 150,48 158,54! 152,61 143,62 136,58", "134,53 144,54 156,54")):
        art += path(sm(d), leaf, stroke=od, sw=.8) + medals.pen(veins, rib, .7)
    petal = "M0 0C-4.4 -2.4 -4 -8 0 -8.4C4 -8 4.4 -2.4 0 0Z"
    for x, y, z, a in ((153, 86, .92, 0), (167, 90, 1.05, 24), (155, 101, .95, 50)):
        art += g("".join(g(path(petal, "#f6faf7", stroke=od, sw=.8) + line(0, -2, 0, -5.4, "#8fae9f", .5), rotate=t) for t in range(0, 360, 72)) + circle(0, 0, 1.9, "#f0b83a", stroke=od, sw=.5), x, y, z, rotate=a)
    art += path(sm("160,104! 166,102 172,106 173,111! 166,111 161,108"), leaf, stroke=od, sw=.6)
    k.add(g(art, dx, dy, s))


def web_head(k, fill="#157a5e"):
    """MYFLORIDA.COM on an arch, the capitals of the state's name taller."""
    r, cy = 330, 340
    parts, x = [("M", 22.5, 15.6), ("Y", 22.5, 11.4), ("F", 29, 12.6), ("L", 29, 13), ("O", 29, 16.4), ("R", 29, 15.6), ("I", 29, 8), ("D", 29, 16), ("A", 29, 15), (".", 27, 5.4), ("C", 22.5, 11.6), ("O", 22.5, 12.8), ("M", 22.5, 15)], 66.4
    for ch, size, w in parts:
        a = math.degrees(math.asin((x + w / 2 - 150) / r))
        px, py = 150 + r * math.sin(math.radians(a)), cy - r * math.cos(math.radians(a)) * .98
        k.add(lab(round(px, 1), round(py + 10.4, 1), ch, size, fill, w - .3, OLDSERIF, "700", rotate=round(a, 1)))
        x += w


def green_sheet(k, face="#e0ebea"):
    k.face = face
    bolts(k, SLOT, "slot", (62, 240), (63, 240), 13.4, 135)
    decal(k, GREEN, "#a9d2c4", x=250, y=17, w=33, h=9.6)


@fl("Ex-Prisoner of War")
def ex_pow(k):
    grove(k, 3, 1)
    green_sheet(k)
    web_head(k)
    k.over(dies.fit("EX-POW", 21, 141, 66, 28, 4.4, GREEN, .8))
    num(k, k.number(4), 157, 282, 46, 68, 6.8, GREEN, .7, inner="#2f9a78", inner_w=1.6)
    k.over(dies.fit("SUNSHINE", 69, 166, 124, 18, 3.4, GREEN, .8), dies.fit("STATE", 174, 233, 124, 18, 3.4, GREEN, .8))


def tribal(design, top, w):
    @fl(design)
    def paint(k):
        grove(k, 5, 2)
        green_sheet(k)
        web_head(k)
        k.add(lab(59.6, 73.4, top, 15.4, "#1d2624", w, COND), lab(59.6, 94, "INDIAN", 15.4, "#1d2624", 44 if w < 82 else 54, COND))
        num(k, k.number(4), 155, 281, 45, 68, 6.8, GREEN, .7, inner="#2f9a78", inner_w=1.6)
    return paint


tribal("Miccosukee Indian", "MICCOSUKEE", 81.4)
tribal("Seminole Indian", "SEMINOLE", 82)


def grey_sheet(k, x, w):
    k.face = "#dcdee3"
    bolts(k, "#f6f7f9", "slot", (56, 243), (55, 242), 12, 141)
    decal(k, "#151716", "#c9ccca", x=252 if w < 124 else 258, y=16, w=35, h=9.6)
    head(k, x, 28, w, 26, "#101413")


@fl("Pearl Harbor Survivor")
def pearl_harbor(k):
    grove(k, 1.6, 1, True, state=(74, 31, 128, 103), tint="#93b7ab")
    grey_sheet(k, 147.4, 122)
    for t, x0, x1, y in (("PEARL", 20, 104, 41), ("HARBOR", 16.6, 107, 69), ("SURVIVOR", 13, 111, 97)):
        k.over(dies.fit(t, x0, x1, y, 19, 3.6, GREEN, .78))
    num(k, four(k), 153, 288, 41, 73, 8.6, GREEN)
    k.over(dies.fit("SUNSHINE", 63, 163, 125, 18, 3.4, GREEN, .8), dies.fit("STATE", 172, 235, 125, 18, 3.4, GREEN, .8))


# the real plate carries the owner's call sign; suffixes from QRA to QUZ are never assigned, so this one is nobody's
@fl("Amateur Radio")
def amateur_radio(k):
    grove(k, .6, 3, True, state=(75, 31, 129, 110), tint="#93b7ab")
    grey_sheet(k, 149.4, 124)
    num(k, "W4QTB", 63, 238, 42, 74, 8.6, GREEN)
    k.over(dies.fit("AMATEUR", 64, 167, 127, 19, 3.4, GREEN, .8), dies.fit("RADIO", 175, 239, 127, 19, 3.4, GREEN, .8))
