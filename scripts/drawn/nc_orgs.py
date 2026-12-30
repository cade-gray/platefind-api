"""North Carolina's organization plates: civic clubs, lodges and temples, the
service academies, Greek organizations, fire, rescue and police groups and
professions. Drawn against NCDMV's plate guidebook. Marks are lettering in the
owner's colours or a generic drawing of the same kind of thing."""

import badges
import clubs
import dies
import greek
import honors
import insignia as ins
import nj_orgs
from clubs import blob, both, oval, pen, pol
from kit import CONDENSED, OLDSERIF, SANS, SERIF, circle, ellipse, g, line, path, poly, rect, star
from lettering import lab
from nc_base import INK, bottom, flight, nc, serial

NAVY, BLK, WHITE = "#1c4a72", "#17171b", "#ffffff"
RED, GOLD = "#e0222c", "#f0cf2c"
SLABF = "Rockwell,'Roboto Slab',Georgia,serif"
GOTHIC = "'Arial Black','Helvetica Neue',Arial,sans-serif"


# ------------------------------------------------------------------ shared pieces

def tower(k, chars, x, y=42.6, w=17, h=30.6, s=4.6, gap=5.6, fill=INK):
    """Stacked plate letters centred on x; the I is a plain bar, as on the plates."""
    for i, c in enumerate(chars):
        t = y + i * (h + gap)
        k.over(rect(x - s / 2, t, s, h, fill) if c == "I" else dies.run(c, x - w / 2, t, w, h, s, w, fill))


def base(k, pair="", x0=113, x1=240.6, sx=268, chars=None, **kw):
    """The First in Flight base with the number between x0 and x1 and `pair` stacked at sx."""
    flight(k, chars=chars, x0=x0, x1=x1)
    if pair:
        tower(k, pair, sx, **kw)


def die_word(word, cx, y, h, w, s, fill=INK, pitch=None):
    """A word in small plate dies, centred on cx; I is a plain bar."""
    pitch = pitch or w * 1.24
    adv = [pitch * .46 if c == "I" else pitch for c in word]
    x = cx - (sum(adv) - (pitch - w)) / 2
    out = ""
    for c, a in zip(word, adv):
        out += rect(round(x, 2), y, s, h, fill) if c == "I" else dies.run(c, round(x, 2), y, w, h, s, w, fill)
        x += a
    return out


# the state from the Tennessee line to the Outer Banks: longitude and latitude
_COAST = ((-84.32, 34.99), (-83.11, 35.0), (-82.78, 35.07), (-82.4, 35.2), (-81.97, 35.19), (-81.04, 35.15), (-81.04, 35.05), (-80.93, 35.1), (-80.78, 34.82), (-79.67, 34.8),
          (-78.55, 33.86), (-77.96, 33.84), (-77.9, 34.1), (-77.55, 34.42), (-77.1, 34.64), (-76.55, 34.6), (-76.4, 34.9), (-76.95, 35.03), (-76.5, 35.1), (-76.55, 35.28), (-76.98, 35.45),
          (-76.5, 35.4), (-76.12, 35.36), (-75.78, 35.62), (-75.98, 35.93), (-76.36, 35.94), (-76.72, 35.96), (-76.38, 36.1), (-75.92, 36.18), (-75.87, 36.55), (-80.3, 36.54), (-81.68, 36.59),
          (-81.72, 36.34), (-82.03, 36.12), (-82.4, 36.08), (-82.6, 36.03), (-82.9, 35.95), (-83.2, 35.73), (-83.5, 35.57), (-83.9, 35.52), (-84.05, 35.41), (-84.29, 35.21))


def nc_shape(x, y, w):
    """Path data for the state's outline, w wide, its top left at (x, y); it stands .38 w tall."""
    s = w / 8.54
    return "M" + "L".join(f"{x + (lon + 84.32) * s:.1f} {y + (36.59 - lat) * s * 1.22:.1f}" for lon, lat in _COAST) + "Z"


def temple(blade, moon, dk, light, star_c, sw=.9):
    """A scimitar over a crescent with a hooded head and a hanging star, 66
    wide and 62 tall; the origin is the middle of the blade's top edge."""
    grip = path("M-31 -3.4C-26 -2.6 -22 -1 -18 .4L-19.4 5.6C-23 4.6 -27 3.2 -31.4 2.4Z", blade, stroke=dk, sw=sw) + circle(-32, -.8, 3.4, blade, stroke=dk, sw=sw)
    guard = path("M-11.4 -9.6C-15 -10.6 -17 -7 -15.6 -4C-14.4 -1 -17.4 1.4 -18.6 4C-20 7 -22.6 6.8 -23.4 8.6C-24.4 11.4 -21.4 13.4 -19 12C-16 10.4 -15.4 7.4 -13.8 4.6C-12.4 2 -10.6 -.6 -10.6 -4C-9 -5.4 -8.6 -8.6 -11.4 -9.6Z", blade, stroke=dk, sw=sw)
    edge = path("M-14 -.4C-6 2.2 2 3.2 10 .8C14 -.6 17 -2.4 19.4 -4.6C23 -1.6 28 .8 33.4 2C27 5.6 20 9 11 10.4C2 11.6 -7 10.6 -15.6 7.4Z", blade, stroke=dk, sw=sw, join="round")
    out = edge + path("M-11 4.2C-3 7 8 7.2 16 3.6", "none", stroke=light, sw=.8) + path("M-6 5.4C-3 3.4 0 7.6 3 5.4C6 3.8 8 6.6 10 5", "none", stroke=dk, sw=.7) + grip + guard
    ring = "M-7.6 49.4C-15.4 46 -18.4 38.6 -17.4 31C-16 22 -9 16 0 15.6C9 16 16 22 17.4 31C18.4 38.6 15.4 46 7.6 49.4C12 45 13.6 39 11.6 33.6C9.6 29 5 26.8 0 26.8C-5 26.8 -9.6 29 -11.6 33.6C-13.6 39 -12 45 -7.6 49.4Z"
    out += path(ring, moon, stroke=dk, sw=sw, join="round") + both(path("M-14.6 27C-17 35 -15 43 -10 47M-4 17.4C-9 19 -12 22 -13.4 25", "none", stroke=dk, sw=.6))
    out += path("M0 10V16", "none", stroke=dk, sw=1.6) + path("M-7.4 28.6C-8 21 -6 16.4 0 16.2C6 16.4 8 21 7.4 28.6L4 31.4L2.6 27.4H-2.6L-4 31.4Z", moon, stroke=dk, sw=.8)
    out += path("M-3.2 21C-3.2 18.4 3.2 18.4 3.2 21C3.2 24.4 1.6 26.8 0 27C-1.6 26.8 -3.2 24.4 -3.2 21Z", light, stroke=dk, sw=.6) + path("M-5.8 20L-6 27M5.8 20L6 27M-1.8 21.8H-.8M.8 21.8H1.8M-1 24.6H1", "none", stroke=dk, sw=.6)
    return out + line(0, 27, 0, 34, dk, .8) + star(0, 40, 6.8, star_c, .4, stroke=dk, sw=.6)


def lodge(metal, hi, dk, gem, letter, sw=1):
    """An engraved square and compasses, 62 wide and 72 tall, the letter G on a lozenge."""
    out = path("M0 -9L-13 5L0 20L13 5Z", gem) + path("M0 34L-31 0L-24 -6.6L0 20L24 -6.6L31 0Z", metal, stroke=dk, sw=sw, join="round") + path("M0 29.6L-26.4 .4M0 29.6L26.4 .4", "none", stroke=hi, sw=.9)
    out += "".join(path(f"M{s * (2 + i * 3.4):.1f} {31.6 - i * 3.7:.1f}l{-s * -2.2} {-2.6 if i % 2 else -4}", "none", stroke=dk, sw=.55) for s in (1, -1) for i in range(8))
    leg = path("M-2 -24L4 -22.6L-9 6L-26.4 35L-21 10Z", metal, stroke=dk, sw=sw, join="round") + path("M-.6 -19L-17.6 13L-23 27", "none", stroke=hi, sw=1) + path("M-15.6 5.6L-11.4 8.6", "none", stroke=dk, sw=.8)
    out += leg + g(leg, s=-1, sy=1)
    out += both(path("M-1 -20C-7 -18 -9 -13 -7.6 -8C-4 -7 -1.6 -9 -1 -13C-3 -14.6 -5.6 -13.6 -5.4 -11", metal, stroke=dk, sw=.7))
    out += circle(0, -30, 7.6, metal, stroke=dk, sw=sw) + circle(0, -30, 5, hi, stroke=dk, sw=.7) + line(-2.8, -32.2, 2.8, -27.8, dk, 1.2)
    return out + lab(0, 13.4, "G", 20, letter, 12.6, SLABF, "800")


def state_figures(ink, lt):
    """Two robed women, one standing with a staff, one seated beside sheaves; round (0, 0), 30 across."""
    out = path("M-14 9C-8 7 8 7 14 9L11 13H-11Z", ink, .7) + path("M-9.6 -11V11", "none", stroke=ink, sw=.9) + path("M-11.4 -10.6L-9.6 -13L-7.8 -10.6Z", ink)
    out += circle(-5.6, -7.6, 1.9, ink) + path("M-8 -5C-6.6 -6 -4.6 -6 -3.2 -5L-2.6 0L-3.4 1.4L-2.4 10H-9L-7.8 1Z", lt, stroke=ink, sw=.8) + path("M-8 -4L-9.8 -1M-3.2 -4L-.4 -1L1 -2.4M-6.6 2L-7 9M-5 2L-4.6 9", "none", stroke=ink, sw=.8)
    out += circle(5, -6, 1.9, ink) + path("M3 -3.4C4.4 -4.4 6.4 -4.4 7.6 -3.2L8.6 2.4C10 4 10.4 7 10 10H1.4L.6 3.4L3.4 2Z", lt, stroke=ink, sw=.8) + path("M3 -2.4L.6 1.4M7.4 -2L10.6 -4M3 5L2.6 9.4M6 4L6.6 9.4", "none", stroke=ink, sw=.8)
    return out + path("M11 9L12 -6M11 9L14 -5M11 9L9.8 -4", "none", stroke=ink, sw=.8) + "".join(ellipse(x, y, 1, 2.2, ink, rotate=r) for x, y, r in ((12, -7, 6), (14.2, -6, 16), (9.8, -5.4, -8)))


# ------------------------------------------------------------------ clubs, lodges and temples

@nc("American Legion")
def american_legion(k):
    base(k, "AL", sx=267)
    k.add(g(clubs.american_legion(gold="#e3bf34", blue="#123c68", maroon="#f6e7a4", dk="#b08a1c"), 56.8, 75, 1.14))


@nc("Amran Temple")
def amran(k):
    base(k, chars=k.number() + "A", x0=132.6, x1=292.6)
    k.add(g(temple(WHITE, WHITE, "#26262a", "#c9ccd2", "#26262a", .8), 60, 67.4, .87))
    k.add(f'<g stroke="#26080a" stroke-width="2.2" paint-order="stroke">{ins.arc_text("AMRAN", 66, 0, 21, RED, span=55, family=SLABF, weight="900", cx=60.6, cy=121)}</g>')


@nc("Knights of Columbus")
def knights_of_columbus(k):
    base(k, chars="K" + k.number(), x0=129.6, x1=293.6)
    y, b, r = "#efc33a", "#24506e", "#d8323a"
    # four gold angles round red corners, then the shield with its fasces, sword and anchor
    up = path("M49.4 48L25.4 72H49.4Z", r) + path("M49.4 42.6L14.6 77H34V73H24.4L49.4 48Z", y, stroke=b, sw=1.1, join="round")
    down = path("M25.4 86H49.4V110Z", r) + path("M14.6 81.6L49.4 116V110.6L24.4 85.6H34V81.6Z", y, stroke=b, sw=1.1, join="round")
    k.add("".join(g(t, 102.4, 0, -1, 1) + t for t in (up, down)))
    k.add(path("M27 60.6H41L51.2 55.6L61.4 60.6H75.4L67 71.6V83C66 91 58 95 51.2 101C44.4 95 36.4 91 35.4 83V71.6Z", y, stroke=b, sw=1.4, join="round"), path("M38.2 72.6H64.2V83C63.4 88.6 57 92 51.2 97C45.4 92 39 88.6 38.2 83Z", b))
    k.add(lab(39.4, 70.4, "K", 9.6, b, 7.6, SANS, "900"), lab(51.2, 69.6, "OF", 7, b, 8, SANS, "900"), lab(63.4, 70.4, "C", 9.6, b, 7.6, SANS, "900"))
    lt = "#dfe8ee"
    k.add(g(path("M49.4 74H53V95H49.4ZM51.2 74V95", b, stroke=lt, sw=.9) + path("M47 73.6C48.6 75 50 75 51 74.4L56.6 72.6C57.6 75 57 77.6 55.4 78.6C53.6 77 50 76.8 47 77.4Z", lt) + path("M41 75.6L57.6 91M40.6 79.4L44.2 75.6", "none", stroke=lt, sw=1.4) + path("M61 78L43.6 93M41 87C41 92.6 45 94.6 49 92.6", "none", stroke=lt, sw=1.4) + circle(62, 77, 1.8, "none", stroke=lt, sw=1), 51.2 * .14, 84 * .14 - .8, .86))


@nc("Lions Club")
def lions(k):
    base(k, "LC", 114, 241, 276)
    k.add(g(clubs.lions("#e6c62e", "#1b4a74"), 42.6, 78, .86, 1.04))


@nc("Masonic Temple")
def masonic(k):
    base(k, chars=k.number() + "M", x0=131, x1=293)
    k.add(g(lodge("#cfdbe4", WHITE, "#3c5f7c", "#12426c", WHITE), 65.4, 80.6, 1.05))


@nc("Oasis Temple")
def oasis(k):
    base(k, chars=k.number() + "T", x0=130.6, x1=291.6)
    k.add(g(temple(RED, RED, "#e2525a", "#fbd6d6", RED, .7), 61, 49.6, .95), lab(60, 116.4, "OASIS", 18.6, "#d8222c", 87, SANS, "800", ls=9))


@nc("Sudan Temple")
def sudan(k):
    base(k, chars=k.number() + "S", x0=130, x1=293)
    k.add(g(temple("#e8222a", "#e8222a", "#5c0d14", "#f4868a", "#9a1620", 1.1), 56, 49, 1.0), lab(56, 118.4, "SUDAN", 20.6, "#b01c26", 90, SANS, "800", ls=8))


@nc("NC Police Benevolent Association")
def police_benevolent(k):
    base(k, "PB", 112.6, 237.8, 267)
    b, r = "#1f4e76", "#d84450"
    shield = "M58 41.8C64 45.6 72 47.8 81 47.4L88.4 50C87.6 53 88.4 55.4 91.4 58.6C90 61 87.4 62 86 64.4C87.4 72 91.6 80 90.8 90C89.6 99 83.6 104.4 74 108.4C67 110.6 61.4 113 58 117.4C54.6 113 49 110.6 42 108.4C32.4 104.4 26.4 99 25.2 90C24.4 80 28.6 72 30 64.4C28.6 62 26 61 24.6 58.6C27.6 55.4 28.4 53 27.6 50L35 47.4C44 47.8 52 45.6 58 41.8Z"
    k.add(path(shield, WHITE, stroke=b, sw=2, join="round"), g(path(shield, "none", stroke=b, sw=.5), 58 * .06, 80 * .06, .94), lab(58, 56.4, "POLICE BENEVOLENT ASSN.", 5, b, 53, SANS, "700"), path("M31 58.4H85", "none", stroke=b, sw=.6))
    m = nc_shape(31.4, 59.4, 53)
    cid = k.id("state")
    k.defs.append(f'<clipPath id="{cid}"><path d="{m}"/></clipPath>')
    flag = rect(30, 58, 56, 24, WHITE) + "".join(path(f"M56 {60.6 + i * 3.9:.1f}C64 {57.6 + i * 3.9:.1f} 74 {64 + i * 3.9:.1f} 86 {59.6 + i * 3.9:.1f}", "none", stroke=r, sw=2) for i in range(6)) + rect(30, 58, 27.6, 24, b) + "".join(star(35 + i * 3.6, 61.6 + (i % 3) * 3.4, 1, "#b9cbdc") for i in range(6))
    k.add(f'<g clip-path="url(#{cid})">{flag}</g>', path(m, "none", stroke=b, sw=.6))
    for c, x, y, s, w in (("P", 43, 91.6, 25, 14), ("B", 55.6, 97.4, 24, 14.6), ("A", 70.4, 103.6, 24, 18)):
        k.add(lab(x, y, c, s, b, w, SERIF, "700", stroke=WHITE, sw=1.4))


@nc("Prince Hall Mason")
def prince_hall_mason(k):
    base(k, "GL", 112.6, 237.8, 266)
    k.add(g(lodge("#e8c338", "#f8e48a", "#2c2410", WHITE, "#2a2f8a", 1.2), 50, 76.4, .9))
    k.add(lab(35.6, 58, "P", 18.6, "#2a2f7c", 9, OLDSERIF, "700"), lab(65, 58, "H", 18.6, "#2a2f7c", 13, OLDSERIF, "700"), lab(50, 119.6, "F&AM", 17, "#2a2f7c", 55, OLDSERIF, "700"))


@nc("Prince Hall Shrine")
def prince_hall_shrine(k):
    base(k, "PH", 113, 241, 270)
    k.add(g(temple("#f3e62c", "#f3e62c", "#4e480c", "#fbf6a8", "#e8d822"), 59.4, 47, 1), lab(63, 109.6, "P.H.A.", 14, INK, 43, SANS, "900"))


@nc("Rotary International")
def rotary(k):
    base(k, "RI", 107, 243.6, 282)
    k.add(g(nj_orgs.rotary("#2a5caa", WHITE), 42, 76.4, 1.27))


@nc("Ruritan Club")
def ruritan(k):
    base(k, "RU", 114.4, 241, 271)
    b, r = "#1c4f7e", "#e2262e"
    out = circle(0, 0, 36.4, WHITE, stroke=b, sw=1.4) + circle(0, 0, 21, "none", stroke=b, sw=10.4) + circle(0, 0, 26.8, "none", stroke="#8fb0cc", sw=.7)
    out += ins.arc_text("RURITAN", 28.2, 0, 9, r, span=88, family=SANS, weight="700") + ins.arc_text("NATIONAL", 28.2, 180, 8.6, r, span=98, family=SANS, weight="700", inside=True)
    out += ins.arc_text("RUS", 18, -90, 8.6, WHITE, span=46, family=SANS, weight="700") + ins.arc_text("URBS", 18, 90, 8.6, WHITE, span=62, family=SANS, weight="700")
    out += path("M-4.6 -10.6C-3 -8 -3.6 -1 -4.6 4C-5.2 7.4 -6.4 9.6 -8.6 10.8C-6 13 -1.4 12.4 -.6 9.4C.2 6.4 -.6 3.4 -.4 .8C2.4 3.4 3.2 8.8 6 12C8 13.4 9.8 12 9.4 9.8C6.6 8.6 5 3.4 2.4 -.4C6.4 -1.6 8.4 -5 7 -9C5 -13 -1.6 -12.8 -6.6 -11.6ZM-.2 -9.6C2.4 -10.6 4.4 -9.4 4.2 -6.6C4 -4 2 -2.6 -.4 -2.6Z", r)
    k.add(g(out, 60.6, 78.4))


@nc("Order of the Eastern Star")
def eastern_star(k):
    base(k, x0=151, x1=281)
    tower(k, "ES", 100.6, w=12.6, h=29.4, s=3, gap=4)
    k.add(g(badges.oes_star(36.6, cols=("#fdfdfd", "#2f8a58", "#dc2a36", "#2c4684", "#f2e22c"), altar=False), 46, 81.4))
    ink = "#22222a"
    k.add(rect(41.4, 77.6, 9.2, 10, "#f0f0f2", stroke=ink, sw=.6), rect(39.8, 75.4, 12.4, 2.4, WHITE, stroke=ink, sw=.6), path("M42 74.8C43.6 73.6 45 73.8 46 74.8C47 73.8 48.4 73.6 50 74.8", WHITE, stroke=ink, sw=.6), path("M42.6 80.4H49.4M42.6 82.8H49.4M42.6 85.2H49.4", "none", stroke=ink, sw=.5),
          path("M31 62.4L38 67M33.4 66.6L36 62.6M36 66C37.4 64.6 39 65 39.4 67", "none", stroke=ink, sw=1.1), path("M57.4 70L60.6 59M55.6 66L62 62.4M58 60L61.6 66", "none", stroke="#cfd6e8", sw=.9),
          path("M22.4 86.4H33M24 86V83.6L27 85L29 83L32 86", "none", stroke=ink, sw=1.3), path("M60 86.6H68.6M61.6 86V82.6H66.8V86M62.6 82.4L64.2 79.6L65.8 82.4", "none", stroke=ink, sw=1.1), path("M43.4 96.6L44.2 101H47.8L48.6 96.6L46.8 98.4L46 95.8L45.2 98.4Z", ink),
          lab(46, 49.8, "OESPHA", 12, "#2c52a0", 33.6, "Impact,'Arial Narrow',sans-serif", "700"))


@nc("Eagle Scout")
def eagle_scout(k):
    base(k, "ES", 112.6, 239, 269.6)
    s, dk = "#aeb2ba", "#33353c"
    k.add(path("M42 44C39 41.6 36.6 40 38.6 44.6L43.6 52.6M66 44C69 41.6 71.4 40 69.4 44.6L64.4 52.6", WHITE, stroke="#8d9098", sw=.9))
    k.add(path("M42.4 50V66C43 72 47 76 51.4 78.6H56.6C61 76 65 72 65.6 66V50Z", WHITE), path("M42.4 50H50V77.8C46 75.4 43 72 42.4 66Z", "#e02a30"), path("M58 50H65.6V66C65 72 62 75.4 58 77.8Z", "#1d4a7c"), path("M42.4 50V66C43 72 47 76 51.4 78.6H56.6C61 76 65 72 65.6 66V50", "none", stroke="#6a6d76", sw=.7),
          path("M41 46.4C46 50.4 62 50.4 67 46.4L67.6 51.6C62 55.6 46 55.6 40.4 51.6Z", "#3a3c44", stroke=BLK, sw=.7), ins.arc_text("BE PREPARED", 38, 180, 3.2, "#e8eaee", span=30, family=SANS, inside=True, cx=54, cy=12.4),
          path("M54 55.4V60M52.6 61C52.6 59.4 55.4 59.4 55.4 61C55.4 62.8 52.6 62.8 52.6 61Z", "none", stroke="#8d9098", sw=.7), path("M50.6 78.6H57.4L56 82H52Z", s, stroke=dk, sw=.7), circle(54, 84, 2, "none", stroke=dk, sw=1))
    wing = path("M53 90C50 86.6 45 85 39.6 84.8C40 90 41 95 44 99C46.6 101.4 49.6 102 52 101.4Z", s, stroke=dk, sw=.8) + path("M42 87.6L50 98M41.8 91L48.6 99.6M45.6 87L51 95M49 88.6L52 92.6", "none", stroke=dk, sw=.6)
    k.add(wing, g(wing, 108, 0, -1, 1), path("M51.4 90C51 87 53 85.8 55 86.4C57 87 57 89 56.4 90.6C57.8 95 57 101 54 105.4C51 101 50.2 95 51.4 90Z", "#c9ccd2", stroke=dk, sw=.8), path("M52 94C53 95 55 95 56 94M51.8 97.6C53 98.8 55 98.8 56.2 97.6", "none", stroke=dk, sw=.5), path("M55.6 87.4L58.4 88.6L55.8 89.4Z", dk), path("M50.6 103L47 108.4L51 107L54 110.4L57 107L61 108.4L57.4 103Z", s, stroke=dk, sw=.8))


@nc("Square Dance Club")
def square_dance(k):
    base(k, "SD", 110.4, 237, 265)
    b, lt = "#244e78", "#eef4f9"
    man = path("M12.6 71C11 78 10.6 88 11.4 97L12 107H16.6L18 90L21 107L21.6 117H27L26 100L25.4 72Z", b) + path("M14.4 74L14 104M22.4 74L24 112M18.4 76L18 88", "none", stroke="#8fb0cc", sw=.7) + path("M11 106.4C9.6 109 10.6 111 13 111L17 110.6V106.6ZM21.6 116.4C20 119 23 121.6 27 121.4L29.4 119.6L27 116.4Z", b)
    man += path("M13.4 48.4C9.4 50 7.6 54 7.4 59C7.6 64 9.6 68.6 12.6 71.6H25C26.6 66 26.6 62 26 58.6L33.6 63.4L36 60.6C32.6 56 29 51 24.4 48.8L20 47.6Z", lt, stroke=b, sw=1) + path("M11.6 56C12 61 13.4 65 16 69M21 51L23 62M9.6 62C12.6 64 14.6 63.6 16.4 61", "none", stroke=b, sw=.7)
    man += path("M15 47.6L15.4 43.4C13.4 40 15 36 18.6 35.4C22.6 35 24.8 37.6 24.2 40.6L24.8 42.8L23.4 43.4C23.2 45.6 22.4 47 20.8 47L20.6 49Z", lt, stroke=b, sw=.8) + path("M14.8 43.4C12.4 38 15 34.4 19 34.4C22.4 34.2 24.6 36 24.4 38C21.6 37.4 19.4 38 18.6 40L16.6 44Z", b)
    lady = path("M39.4 50.4C35 51.6 32.4 54 31 58L32.4 64L36.6 71L45.6 69.6L48 61.6L51 58.6C49.6 53.6 47 51 43.6 50.4Z", b) + path("M50 57L46.6 65L39 68.4", "none", stroke=lt, sw=1.6)
    lady += path("M39 50.6C36.6 46.6 38 41.6 42 40.6C46.4 40 49.4 43 49.2 47C50.4 50 52.6 52 52 55.6C48 56.4 44.6 53 43.4 50.4Z", b) + path("M40.2 44.4C41.6 43 44 43.6 44.2 46C44.2 48.4 42.6 50 41 49.6C39.6 48.8 39.2 46 40.2 44.4Z", lt, stroke=b, sw=.5)
    skirt = "M36.4 70.4C40 69.4 43 69.4 45.6 69.6C51 71.4 55.6 76 55 82C54 88.6 48 92.6 40 93.6C32 94 26 91.6 23.6 88.4C27 82 31.6 75.4 36.4 70.4Z"
    lady += path("M36 92L38.4 104L38 108.4H41.4L41.8 104L41.4 92ZM31.6 92L30 100L31.4 104L34 98L35 92Z", b) + path(skirt, lt, stroke=b, sw=1.1) + "".join(path(f"M{39 + i * 1.4:.1f} 71C{38 + i * 4} 78 {30 + i * 5} 84 {27 + i * 5.4:.1f} {90 - max(0, i - 2) * 1.8 + (2 if 0 < i < 4 else 0):.1f}", "none", stroke=b, sw=.7) for i in range(5)) + path("M25 86C32 90 46 90.6 54.6 80M28 82C36 85 46 85.4 53 76", "none", stroke=b, sw=.9)
    k.add(lady, man, path("M32.6 63.4L38 61.6", "none", stroke=lt, sw=2.2))
    for i, (w, x) in enumerate((("Western", 42.6), ("Square", 38.4), ("Dancer", 39.6))):
        k.add(lab(79, 74.4 + i * 12.8, w, 12, "#d42a34", x, SLABF, "800"))


@nc("Harley Owners Group")
def harley_owners(k):
    base(k, "HG", 113, 240, 267, y=43, h=33, w=15.6)
    br, dk, y, w = "#5a4028", "#1d1511", "#f2a52c", "#fbfaf6"
    wing = path("M49 66C46 58 47 50.6 42.6 46.6C38 46 33 52 28 60C22 66 15 70 10.6 73.4C10.8 75.4 12.6 76.4 14 76C13.4 78 15 79 16.4 78.6C16.6 80.6 18.4 81.2 20 80.4C20.6 82.4 23 82.8 24.6 81.6C26 83.4 28.6 83.4 30.4 82C33 83 36 82 38 79.6L49 76Z", br, stroke=dk, sw=1.1, join="round")
    wing += path("M43 48.4C41 55 35 62 26 67.6M45.6 53C43 60 37 67 28 71M46.6 59C44 66 38 71.4 31 74.6M47.4 65C45 70 41 74 36 77M14 75.6L24 70M20 80L30 74M27 82L36 76.4", "none", stroke=dk, sw=1) + path("M41.6 50C39 55 34 60 28.6 64M44 57C41 62.4 36 67 31 69.6", "none", stroke="#8a6a44", sw=.7)
    k.add(wing, g(wing, 109.6, 0, -1, 1), path("M46.6 62C48 58 61.6 58 63 62L64 78H45.6Z", br, stroke=dk, sw=1))
    side = path("M36 84C30 87 27.6 94 27.6 100.6L16.6 102.6L21 108L17.4 114.4L32 113.6L34 104C35 98 37 93 41 90Z", y, stroke=dk, sw=1, join="round") + path("M27.6 100.6L33.4 106L32 113.6", "none", stroke=dk, sw=.9)
    k.add(side, g(side, 109.6, 0, -1, 1), circle(54.8, 90.4, 19.4, dk), circle(54.8, 89.8, 11.6, w), circle(54.8, 89.8, 9.8, y, stroke=dk, sw=.8), "".join(line(54.8, 89.8, *pol(9.4, a, 54.8, 89.8), dk, .7) for a in range(0, 360, 30)), circle(54.8, 89.8, 3, y, stroke=dk, sw=.8))
    k.add(path("M39.4 81.6V98M47 81.6V98M39.4 90H47", "none", stroke=w, sw=2.8), path("M71.4 85C70.4 82.4 68.6 81.6 66.6 81.6C63.4 81.6 62 84.6 62 89.8C62 95 63.6 98 66.8 98C70 98 71.4 95.6 71.4 91H67", "none", stroke=w, sw=2.8))
    k.add(path("M34.6 101.6C46 108 63.6 108 75 101.6L74.4 111C63.6 118.4 46 118.4 35.2 111Z", y, stroke=dk, sw=1.1), ins.arc_text("OWNERS GROUP", 38, 180, 4.6, dk, span=48, family=SANS, weight="800", inside=True, cx=54.8, cy=68.6))
    k.add(path("M50.4 66.4C49.6 62.6 47.6 62.8 45 64.4C44.4 61.6 46 59.4 48.8 58.8C50.6 55.6 56 54.4 59.4 57C62.4 59.6 62.4 65 61.6 68.8L58.4 66.8L56.4 70L53.8 67.2Z", w, stroke=dk, sw=.9), path("M45 64.6C44 62 45.4 59.8 48.6 59.2L49.6 62.4C47.8 62.2 46.4 63 45 64.6Z", "#f0b42c", stroke=dk, sw=.6), circle(51.4, 59.8, .9, dk))


@nc("National Rifle Association")
def rifle_association(k):
    base(k, "RA", 113, 239.6, 267)
    r, dk, w = "#e3202a", "#2c2019", "#fbfbfa"
    # a scalloped white ring in lettered panels round a red field
    k.add(g("".join(circle(*pol(33.6, a), 5, w, stroke="#5a5c62", sw=.8) for a in (-42, -30, -18, 18, 30, 42, 138, 150, 210, 222, 122, 238)) + circle(0, 0, 33.6, "none", stroke="#5a5c62", sw=7.8) + circle(0, 0, 33.6, "none", stroke=w, sw=6.4) + circle(0, 0, 30.2, r, stroke=dk, sw=.8)
            + ins.arc_text("NATIONAL", 31.4, -74, 6, BLK, span=54, family=OLDSERIF) + ins.arc_text("RIFLE", 31.4, 0, 6, BLK, span=28, family=OLDSERIF) + ins.arc_text("ASSOCIATION", 31.4, 78, 6, BLK, span=66, family=OLDSERIF) + ins.arc_text("OF AMERICA", 31.4, 180, 6, BLK, span=50, family=OLDSERIF, inside=True), 63, 77.6))
    # crossed rifles, a small shield and an eagle coming down onto them
    rifle = path("M-17 8.6L-12.6 5L14 -6.6L14.8 -5L-10 7L-14.6 12Z", "#c0843c", stroke=dk, sw=.7) + path("M-4 2.6L18 -7", "none", stroke="#d8d8dc", sw=1.1)
    k.add(g(rifle, 62.6, 86.6), g(rifle, 62.6, 86.6, -1, 1), path("M56.4 80H68.4V87C68.4 91 65 93 62.4 94.4C59.8 93 56.4 91 56.4 87Z", w, stroke=dk, sw=.7), path("M56.4 80H68.4V83.4H56.4Z", "#4aa0cc"), path("M59 84V92M61.4 84V93.6M63.8 84V93.4M66.2 84V91.6", "none", stroke=r, sw=1.1))
    k.add(path("M53 66C49 64 45 59.6 43.4 54.6C48 57 54 57.6 60 56.4C68 54.6 76 55.2 84 58.6C82 60 80.6 60.6 79 60.8C80 62 79 63.6 77 63.8C77.4 65.6 76 67 74 66.8C73.6 69 71.6 70 69.6 69.6C70 74 68.6 78.4 64.6 81C60 82.6 55.6 80 54.4 75.6C53.6 72 54 69 53 66Z", dk),
          path("M58 59.4C65 57.6 73 58 80 59.6M60 62.6C66 61 72 61.4 77 63M61 66C65 64.6 70 65 74 66.4M47 58.4C50 60.6 53 61.6 56 61.6", "none", stroke="#8a6a48", sw=.8),
          path("M55.6 66.4C53.6 63.4 50 63 47.6 65.4C46.4 67.4 44.6 67.8 44 70C46 69.6 47.6 70 49 71.4C51 73 54 73.4 56.4 72.4Z", w, stroke=dk, sw=.6), path("M47.6 66C45.6 66.6 44.2 68 44 70.2C45.4 69.4 46.6 69.4 48 70Z", "#eab43a"), circle(50, 66.6, .7, dk), path("M66 77.4L77 73.6L78.6 77L76 79.6L67.4 81Z", w, stroke=dk, sw=.6), path("M69 78.6L77 76", "none", stroke=dk, sw=.5), path("M59.6 81L58 85M64 81.6L65 85.4", "none", stroke="#eab43a", sw=1.6))
    k.add(lab(63, 100.6, "INCORPORATED", 4.6, w, 30, OLDSERIF, "700"), lab(63, 106, "1871", 4.6, w, 9, OLDSERIF, "700"))


@nc("Piedmont Airlines")
def piedmont(k):
    base(k, "PA", 111.8, 239.8, 269.6)
    b = "#3b80c4"
    # a plain swept tail fin on the line of a fuselage, and the airline's name
    k.add(path("M43 86L70.6 52.6V58L48.6 86ZM51 86L70.6 61.4V66.6L56.6 86Z", b, stroke=b, sw=.8), path("M59 86L70.6 70V77L64.6 86Z", b, stroke=b, sw=.8))
    k.add(path("M20.6 91.4C24 88 30 86.6 38 86.6H68C71 87 73.4 88 74.4 88.6C70 90.6 62 92.4 50 92.8C38 93 26 93 20.6 91.4Z", b), path("M26 90.6C40 92 60 91.4 73 88.8", "none", stroke="#2a62a0", sw=.8))
    k.add(g(lab(0, 0, "PIEDMONT", 11, "#dc2430", 54, "'Arial Black','Helvetica Neue',sans-serif", "900", style="italic"), 46.6, 104.4, 1))


# ------------------------------------------------------------------ the service academies

@nc("U.S. Air Force Academy")
def air_force_academy(k):
    base(k, "ZZ", 118, 253, 279, y=35, h=31, gap=6, fill="#1f2750")
    k.add(g(honors.usafa("#8b8f98"), 53, 73, 1.02))


@nc("U.S. Coast Guard Academy")
def coast_guard_academy(k):
    base(k, x0=140.6, x1=275)
    tower(k, "CG", 107, h=31, gap=6, fill="#232a52", y=39)
    k.add(g(honors.uscga().replace("#f4e02c", "#cf9a5a").replace("#1b4298", "#262e68"), 53.4, 76, .94))


@nc("U.S. Merchant Marine Academy")
def merchant_marine_academy(k):
    base(k, x0=140, x1=275)
    tower(k, "KP", 113.6, h=31, gap=6, fill="#1f2750", y=39)
    k.add(g(honors.usmma().replace("#1b4298", "#262e68"), 58, 76.6, 1.02))


@nc("U.S. Military Academy")
def military_academy(k):
    base(k, "WP", 117, 253, 282, y=39, h=31, gap=6, fill="#1f2750")
    red, dk, gr = "#c42a32", "#4a1216", "#2f7a4a"
    # ribbon ends, the shield of stripes, a bronze eagle and a gold helmet
    end = path("M60 52.6C66 50.6 72 50.4 77.4 51.6L76.6 56.6L82 54.4C82 51.6 85 50.6 86 53L85 56C88 55 90 57.6 87.4 59.8L84 60.4C86.6 63.4 85 66.4 82 65.4L80 62.4C79.4 66 76 66.6 75.4 63.4L76 59.6C70 58 65 58.4 60 60Z", red, stroke=dk, sw=.8, join="round") + path("M61 55C67 53.4 72 53.4 77 54.6M79 58L84 57M80 60.6L82 63", "none", stroke="#f0a0a0", sw=.6)
    k.add(g(end, -.2, 5), g(end, 93.6, 5, -1, 1))
    sh = "M22 62H71.4V84C71 94 60 103.6 46.8 111C33.6 103.6 22.4 94 22 84Z"
    cid = k.id("arms")
    k.defs.append(f'<clipPath id="{cid}"><path d="{sh}"/></clipPath>')
    k.add(f'<g clip-path="url(#{cid})">' + rect(20, 60, 54, 54, WHITE) + "".join(rect(22 + i * 7.6, 80, 3.8, 34, "#d42a34") for i in range(7)) + rect(20, 60, 54, 20.6, "#25439a") + "</g>", path(sh, "none", stroke="#4a4038", sw=1.2))
    wing = path("M44 44C36 44 28 40 17.4 35C19 40 21.6 43 24.6 44.6C23.6 47 26 50 29 50.4C29 53.4 31.4 55.6 34 55.6C35 58.6 39 60.6 43 60Z", "#5a3420", stroke="#20120a", sw=.9, join="round") + path("M22 39.6C29 45 36 48 43 48.6M26.4 46.6C32 50 38 52 43 52.6M31 52.6C35 54.6 39 56 43 56.4", "none", stroke="#a87048", sw=.7)
    k.add(wing, g(wing, 93.6, 0, -1, 1), path("M40 47C40 56 41 64 46.8 70C52.6 64 53.6 56 53.6 47Z", "#4a2a18", stroke="#20120a", sw=.8), path("M42 48C41 41.6 43 37 47 37C50 37 52 39.4 51.6 42L50.6 48Z", "#f0f0ea", stroke="#20120a", sw=.8), path("M51 39.8L54.6 42.4L50.8 43.2Z", "#e8b02c"), circle(48.6, 40.6, .7, BLK))
    leaf = blob("33,53 39,54 41.6,60 40,67 35.6,66 34.6,60", gr, stroke="#123a20", sw=.7) + pen("35,55 38,60 38.6,65", "#8fc49c", .6)
    k.add(leaf, g(leaf, 93.6, 0, -1, 1), line(33, 68, 62, 94, "#e8c42c", 2.2), path("M31.4 71.4L36.4 66.6", "none", stroke="#e8c42c", sw=2.2))
    k.add(path("M34.6 93C38 92 39.6 89 39.4 85C38 76 43 71 50 71.4C57 72 60 77.6 58.6 84C58 89 60 92.6 62 95C56 97.4 52.6 96 50.8 92.6L46 92C44.4 95 40 96.4 34.6 93Z", "#f2d424", stroke="#6a5010", sw=.9), path("M40 78C40 70 47 64.6 55 66.4C62 68.4 64.6 76 61.6 84", "none", stroke="#6a5010", sw=4.4), path("M40 78C40 70 47 64.6 55 66.4C62 68.4 64.6 76 61.6 84", "none", stroke="#f2d424", sw=2.6), path("M43 84C46 82 50 82.4 51.4 85L49 88.6M44 77.6C48 75.6 53 76.6 55.6 80", "none", stroke="#6a5010", sw=.9))


@nc("U.S. Naval Academy")
def naval_academy(k):
    base(k, x0=127, x1=261.6)
    tower(k, "NA", 87.6, h=31, gap=6, fill="#1f2750", y=39)
    y, d, lt, n = "#dfc63c", "#4a3c10", "#f6ec9c", "#1c2150"
    k.add(line(42.4, 30, 42.4, 110, d, 3.4), line(42.4, 30, 42.4, 110, y, 1.8), path("M36 28.6L37 36C38 39 46.8 39 47.8 36L48.8 28.6L46.2 30.4L45.6 34.4H43.8V28L42.4 24.4L41 28V34.4H39.2L38.6 30.4Z", y, stroke=d, sw=.8), path("M39.6 104L42.4 111.4L45.2 104Z", y, stroke=d, sw=.7))
    side = path("M20 52.6C15 54 13.6 60 14.4 70C13.6 80 14.6 86.6 20 90L25 93.6L27 89.6L21 85C18.4 80 18.6 62 21 57.4Z", y, stroke=d, sw=.9) + path("M15.6 60H19.4M15 66H19M15 72H19M15.2 78H19.2M17 84L20.4 82M16 75H18.6M16 63H18.8", "none", stroke=d, sw=.7)
    side += path("M22 56H26.4L25.4 94H23Z", y, stroke=d, sw=.9) + path("M22.4 60L26 62.4M22.4 65L26 67.4M22.4 70L26 72.4M22.6 75L25.8 77.4M22.6 80L25.8 82.4M22.8 85L25.6 87.4", "none", stroke=d, sw=.7) + path("M20 52.6H28.4L27 56.6H21.4Z", "#b7bcc2", stroke=d, sw=.8) + path("M20.4 51.6C18.6 47.6 23 46.6 23.4 42.8C27 45.4 30 48.6 28 51.6Z", y, stroke=d, sw=.9) + path("M22.8 50.6C22.6 48.6 24.2 48 24.2 46C26 47.6 26.6 49.4 25.8 50.6Z", lt)
    k.add(side, g(side, 84.8, 0, -1, 1))
    k.add(path("M29 41C34 39.4 38 39 42.4 39C46.8 39 50.8 39.4 55.8 41L55 49L51.6 53.4H33.2L29.8 49Z", y, stroke=d, sw=1), path("M33.4 42.4C39 41 45.8 41 51.4 42.4L50.8 46.4C45.6 45.2 39.2 45.2 34 46.4Z", lt, stroke=d, sw=.6), lab(42.4, 45.6, "U·S", 4, d, 9, OLDSERIF, "700"), path("M32 48C35 50 37 48 38.4 50.4M52.8 48C49.8 50 47.8 48 46.4 50.4M39 49H45.8", "none", stroke=d, sw=.8), path("M31 52.6C36 56.6 48.8 56.6 53.8 52.6L55 57.6H29.8Z", y, stroke=d, sw=.9))
    k.add(path("M29.6 56.6H55.2V80C55 85 48 87.4 42.4 91C36.8 87.4 29.8 85 29.6 80Z", n, stroke=lt, sw=1.6), path("M29.6 56.6H55.2V80C55 85 48 87.4 42.4 91C36.8 87.4 29.8 85 29.6 80Z", "none", stroke=d, sw=.5))
    k.add(path("M34.6 61.4C39 63 45.8 63 50.4 61.4C49.4 64.6 49.4 68 50.4 71C45.8 69.6 39 69.6 34.6 71C35.6 68 35.6 64.6 34.6 61.4Z", "#e8ecf6"), path("M42.4 59V74", "none", stroke="#e8ecf6", sw=1), path("M31.8 74.6L36 76H49L53.4 73.6C52.6 78 50 80.4 46.6 80.6H37.6C34.4 80.4 32.4 78 31.8 74.6Z", "#b9c0dc"), path("M35 79L33.4 83M38 80L36.6 84M41 80.4L40 84.4M44 80.4L44 84.4M47 80L47.8 83.6M50 79L51.2 82.6", "none", stroke="#b9c0dc", sw=.8), ellipse(42.4, 86.2, 3.4, 1.3, y))
    k.add(path("M29 90C32 94 37 93 42.4 95.4C47.8 93 52.8 94 55.8 90L56.6 97C51 102 47 101.4 42.4 103.4C37.8 101.4 33.8 102 28.2 97Z", y, stroke=d, sw=1), lab(42.4, 99.6, "SCIENTIA", 4.4, d, 21, OLDSERIF, "800"))


# ------------------------------------------------------------------ fraternities and sororities

def _ivy_leaf(c):
    return path("M0 -10C2 -7 3 -5 3 -3C6 -5 9 -5 12 -4C10 -1 9 1 6 3C6.6 6 5 9 2 12C.6 9 -1 7 -3 6C-6 7 -9 6 -11 4C-8 2 -7 0 -7 -3C-6 -4 -4 -4 -2.6 -3C-3 -6 -2 -8 0 -10Z", c)


@nc("Alpha Kappa Alpha Sorority")
def alpha_kappa_alpha(k):
    base(k, "KA", 111, 238.6, 267, w=19)
    gr = "#17904e"
    k.add(g(greek.ivy(gr, "#eec0b0", WHITE, "#4aa870"), 47.6, 64.6, .76, .84), g(path("M-1 -9H1.6L1 6L5 8.6V10H-5V8.6L-1.4 6ZM-9 -4C-6 -6 -3 -5 0 -2C3 -5 6 -6 9 -4", WHITE, stroke=WHITE, sw=.8), 47.6, 70, .5))
    k.add(lab(28.4, 47.6, "19", 13.6, "#227a50", 12, OLDSERIF, "700"), lab(68.4, 47.6, "08", 13.6, "#227a50", 12.4, OLDSERIF, "700"))
    k.add(path("M30 108C38 112 42 110 48 104C54 98 60 98 68 106", "none", stroke="#7ab890", sw=.8), g(_ivy_leaf(gr), 29, 108.6, 1, rotate=-10), g(_ivy_leaf(gr), 58.6, 99.6, 1, rotate=34), g(_ivy_leaf(gr), 52, 109, .8, rotate=-20), g(_ivy_leaf(gr), 69, 109, 1, rotate=12))


@nc("Alpha Phi Alpha Fraternity")
def alpha_phi_alpha(k):
    k.add(rect(0, 0, 300, 150, k.lin([(0, "#0b0a09"), (.14, "#1c1812"), (.5, "#5e4a26"), (.8, "#a88034"), (1, "#c89a3c")])))
    k.add("".join(rect(258 - i, 6 - i, 39 + 2 * i, 26 + 2 * i, WHITE, rx=2 + i, opacity=.34) for i in (2.4, 1.4)), rect(258.6, 6.6, 38, 25, WHITE, rx=2),
          "".join(rect(119 - i, 41 - i, 178 + 2 * i, 66 + 2 * i, WHITE, rx=2 + i, opacity=.34) for i in (2.6, 1.4)), rect(119, 41, 177, 66, WHITE, rx=2))
    k.add(lab(151, 30, "Alpha Phi Alpha", 24, "#c8963a", 153, "'Snell Roundhand','Apple Chancery','Segoe Script',cursive", "400", style="italic"))
    k.add(path("M59.6 34L71 50M72.4 34L61 50", "none", stroke="#e8e4da", sw=1.6), g(greek.alpha_crest(k, "#c89a34", "#141210", "#e0283a"), 66, 77, .9, 1), greek.em.scroll(66, 108.6, 40, 7, "", WHITE, BLK, BLK, 3, .5), ins.arc_text("ALPHA PHI ALPHA", 62, 180, 4, BLK, span=32, inside=True, cx=66, cy=49.4))
    serial(k, k.number(), 128, 264.6, 41.6, 66, 7, BLK, inner=None)
    tower(k, "AP", 285, 43, 12.4, 29, 3.4, 5, BLK)
    bottom(k, BLK, 141, 252, 24, 151)


@nc("Delta Sigma Theta Sorority")
def delta_sigma_theta(k):
    base(k, "DS", 113, 240.8, 271)
    r, m, dk, br, w = "#e2243c", "#b8203c", "#5a1018", "#9a6a4c", "#fffafa"
    side = path("M39 56C31 56.6 26.6 61 25 68C23.6 76 25 83 29 90L37 88L38 60Z", m)
    side += "".join(g(path("M0 0C-3.6 -2.6 -4.6 -7 -2 -11C1 -7.6 2 -3.6 0 0Z", c, stroke=dk, sw=.6), x, y, rotate=a) for x, y, a, c in ((29, 90, -22, m), (27, 85, -34, r), (31, 84, 8, m), (26, 79, -30, m), (30, 77, 12, r), (26, 73, -24, r), (30, 70, 16, m), (27, 67, -14, m), (32, 64, 26, r), (30, 62, 4, m), (36, 59, 40, m)))
    k.add(side, g(side, 94.8, 0, -1, 1))
    k.add(path("M22 88.6L30.6 86.6C34 95 40 100 47.4 102.4C54.8 100 60.8 95 64.2 86.6L72.8 88.6C71 98 65 104.6 57.4 107L58 113C51 115 43.8 115 36.8 113L37.4 107C29.8 104.6 23.8 98 22 88.6Z", br, stroke=dk, sw=1), ins.arc_text("DELTA", 24, 231, 5.6, "#f4e2d2", span=46, family=SANS, weight="800", inside=True, cx=47.4, cy=79.4), ins.arc_text("THETA", 24, 129, 5.6, "#f4e2d2", span=46, family=SANS, weight="800", inside=True, cx=47.4, cy=79.4), lab(47.4, 111.4, "SIGMA", 6, "#f4e2d2", 17, SANS, "800"))
    sh = "M33 58.6C38 62 56.8 62 61.8 58.6C62 62 62.6 66 64 71C66.6 86 60 95 47.4 102C34.8 95 28.2 86 30.8 71C32.2 66 32.8 62 33 58.6Z"
    k.add(path(sh, w, stroke=dk, sw=2.4), path("M31.4 86C29.6 79 30.6 73 31.8 69.6H63C64.2 73 65.2 79 63.4 86C58 84 52 81.4 47.4 79C42.8 81.4 36.8 84 31.4 86Z", r, stroke=dk, sw=.7), path("M35.4 63.6C41 66 53.8 66 59.4 63.6L60 71.6H34.8Z", w, stroke=dk, sw=.9))
    k.add(path("M38 66.6H42.4M40 66.6V71M54 71C52 68.4 54 65.6 56.8 66.4M56 71V68.6H58", "none", stroke=BLK, sw=1.2), line(47.4, 74, 47.4, 98, "#7a5a28", 1.8), path("M44.8 73.6H50L48.8 78.4H46Z", "#a88038", stroke=dk, sw=.5), path("M47.4 73.4C44.2 70 47.8 68 46.8 64.8C50.8 67.4 51 70.4 47.4 73.4Z", r, stroke=dk, sw=.4), path("M38.4 94L43 85M41 90.4L45 92M51 88C54.6 86.4 57.4 88.6 56 91.6C54 94.4 50.4 93 51.2 90", "none", stroke=BLK, sw=1.4))
    # a lady's head in profile, facing left, her hair gathered up
    k.add(path("M39.8 57.6C40.4 55.4 42 54 43.4 53.2C41.4 53 40.2 51.6 40.6 50C39.6 49.6 39.4 48.8 40 47.8C39.4 45 41 42.4 44 41.4L52 50L54.6 57.6C50 60.4 44 60.4 39.8 57.6Z", w, stroke=dk, sw=.9), path("M41 44.6C41.6 40.6 45 38.6 48.4 38.8C49 36.4 53 35.6 55 38C57.4 40.4 56 44 53.4 44.8C54.6 48 53.6 51 55 54.4C56 56 56.4 57 55.6 57.8C51 58 49 55 49.4 50C48.6 47 46 45.4 41 44.6Z", r, stroke=dk, sw=.9), path("M48.6 39C50.6 41 53 42.6 55.4 42.4M45 41.4C48 42 51 44.6 52 48", "none", stroke=dk, sw=.6), path("M41.6 47.4L43 47.2M40.8 50.4H42.4", "none", stroke=dk, sw=.7))


@nc("Kappa Alpha Psi Fraternity")
def kappa_alpha_psi(k):
    k.face = "#d3dddf"
    k.add(rect(0, 0, 300, 150, k.lin([(0, "#b9c4c7"), (.3, "#cfdadc"), (.6, "#dbe6e8"), (1, "#d3dee0")], 0, 0, 1, .4)))
    # an anonymous young man's face under a cap, faded into the grey at the left
    k.add(g(path("M70 31C70 14 84 3 98 4C114 5 122 16 121 32C106 25 86 25 70 31Z", "#97a5a9", .75) + path("M76.4 30C90 25 108 26 120 32C122 44 120 58 112 66C105 72 95 73 88 70C83 67.6 81.4 64 81 61C79 60 78.8 57.6 79.8 56.2C77.8 55 75.8 53.4 75.4 51.4C76.6 48 77 44 76.6 40Z", "#c2ced1") + path("M104 30C113 36 113 54 100 70C112 68 119 58 121 44C121.6 38 121 34 120 32Z", "#9fadb1", .8) + path("M70 31C86 25 106 25 121 32C122 34 122 36 121 37C104 30 88 30 72 34Z", "#84949a", .8)
                + path("M78.6 41C81 39.6 84 39.8 86 41.4C84 43 81 43 78.6 41ZM93 41.6C96 39.4 101 39.6 103.6 41.8C100.6 43.8 96 43.8 93 41.6Z", "#7b8b90", .8) + path("M77.6 37.4C80 36 84 36 86 37.4M92 37.4C96 35.4 101 35.6 105 38M81 57.8C84 56.6 86 57.2 88 57C91 57 93 57.8 94.4 58.8M82.4 62C85 63 89 63 91 62M83 50.4C84.4 51.6 86.4 51.4 87.4 50.4", "none", stroke="#84949a", sw=1.1, cap="round")
                + path("M92 72C100 72 108 69 114 62L124 72C120 90 118 104 122 120H60C70 106 88 98 92 72Z", "#a6b4b8", .55) + path("M93 78L112 68M91 84L108 96", "none", stroke="#8a989d", sw=1, opacity=.6), 0, 0, opacity=.85))
    k.add(rect(113, 31, 184, 87, "#e9f2f3", rx=4, opacity=.72))
    k.add(lab(150.6, 25, "KAPPA ALPHA PSI", 21, "#9a2028", 155, CONDENSED, "800"))
    r, y, w = "#8c2a28", "#ecc23c", "#fbfbf8"
    k.add(path("M36 40C34.6 34 38 29.6 43.6 29.6C49 29.6 52.6 34 51 38.6C50 42 47 44.6 44 44.6C40 44.6 37 43 36 40Z", y, stroke=BLK, sw=1), path("M38 38C40 34 46 33 49 36M40 41C43 38 47 38 50 39M41 33L45 37", "none", stroke=BLK, sw=.8))
    d = "M22.4 45C30 48.4 38 47.4 45.6 43C53 47.4 61 48.4 68.6 45C67 52 65.6 56 66.4 64C67 78 58 88 45.6 92.6C33 88 24 78 24.6 64C25.4 56 24 52 22.4 45Z"
    k.add(path(d, w, stroke=BLK, sw=1.8), path("M25 60H39V89C31 85 25.6 77 25 66Z", r), path("M52 60H66L66 66C65.4 77 60 85 52 89Z", y), path("M25 60H66M39 60V89.4M52 60V89.4", "none", stroke=BLK, sw=1), ellipse(45.6, 51.6, 5.4, 1.8, w), path("M40 51.6C40 49.6 51 49.6 51 51.6C51 53.8 40 53.8 40 51.6ZM33 57.6H58", "none", stroke=BLK, sw=.9), star(30.6, 51, 1.8, y, stroke=BLK, sw=.4), star(60.6, 51, 1.8, y, stroke=BLK, sw=.4))
    k.add(path("M42 66C42 64 49 64 49 66V81C49 83 42 83 42 81Z", w, stroke=BLK, sw=.9), path("M43.6 69H47.4M43.6 72H47.4M43.6 75H47.4M43.6 78H47.4", "none", stroke=BLK, sw=.7), path("M27.6 72C30 70 33 73.6 36.4 71.4V74.4C33 76.4 30 73.6 27.6 75Z", w, stroke=BLK, sw=.4), path("M56.6 69.4C57.6 73.6 61 74 62.4 70.6", "none", stroke=w, sw=1.6))
    side = path("M35 87C28 83 18 86 8.6 85L13 89.6L10.6 94C18 94.6 26 92 32 94Z", r, stroke=BLK, sw=1, join="round")
    k.add(side, g(side, 91.2, 0, -1, 1), path("M27 89.6C33 97.6 58 97.6 64.2 89.6L67 95C58 104.6 33 104.6 24.2 95Z", w, stroke=BLK, sw=1), ins.arc_text("PHI NU PI", 32, 180, 3.6, BLK, span=40, family=OLDSERIF, inside=True, cx=45.6, cy=66.4))
    k.add(lab(49, 107.6, "“Achievement In Every", 7, BLK, 57, SANS, "900", style="italic"), lab(49, 114, "Field Of Human Endeavor”", 7, BLK, 66, SANS, "900", style="italic"))
    serial(k, k.number(), 121, 256.4, 39.6, 69, 7, BLK, inner=None)
    tower(k, "KN", 274.6, 37.6, 17, 35, 4.6, 4, "#262c30")
    bottom(k, "#1f2a2c", 142, 243, 24, 151)


@nc("Omega Psi Phi Fraternity")
def omega_psi_phi(k):
    base(k, chars=k.number() + "Q", x0=129, x1=287)
    gn, p, dk, gd, st = "#1f4a42", "#7a5098", "#4a2f62", "#cfae72", "#efeaf4"
    k.add(circle(53, 75.4, 30, "none", stroke=gn, sw=6.4), "".join(circle(*pol(30, a, 53, 75.4), .9, "#4a7a6e") for a in range(0, 360, 15)))
    sword = path("M-1 -26V39L0 41L1 39V-26Z", "#b49cc8", stroke=dk, sw=.7) + path("M-5 -27.6H5V-25.4H-5Z", "#b49cc8", stroke=dk, sw=.6) + path("M-1.4 -37H1.4V-27.6H-1.4Z", "#b49cc8", stroke=dk, sw=.6) + circle(0, -38.4, 1.8, "#b49cc8", stroke=dk, sw=.6)
    k.add(g(sword, 53, 75.4, rotate=44), g(sword, 53, 75.4, rotate=-44))
    sh = "M53 58.4C58 61.6 64 61.8 69.4 59.6C71.6 65 68.4 70 69.6 76C70.4 85 65 91.6 53 97C41 91.6 35.6 85 36.4 76C37.6 70 34.4 65 36.6 59.6C42 61.8 48 61.6 53 58.4Z"
    k.add(path(sh, gd, stroke=dk, sw=1), "".join(circle(53 + s * x, y, 1.2, "#fbf4e0") for s in (1, -1) for x, y in ((0, 61.6), (6, 63.8), (12.6, 63.8), (14.4, 69.4), (14, 75.4), (13.6, 81), (10, 86.6), (5, 90.6), (0, 93.4))), g(path(sh, p, stroke=dk, sw=1.6), 53 * .42, 76.6 * .42, .58))
    k.add(star(53, 71.4, 2, "#e8dff0"), lab(53, 78.6, "ΩΨΦ", 5, "#e8dff0", 12, OLDSERIF, "700"), path("M49 82.4C51 81.4 55 81.4 57 82.4", "none", stroke="#e8dff0", sw=1))
    k.add(path("M44 57.4C46 54 45.6 51 46 48C43 47.6 44 44.4 46.4 43.6C48 40 57 39.4 59.6 43.6C61.6 47 60 50 60.4 53C61 55 62.6 56.4 63.6 57.6C58 60.6 49 60.6 44 57.4Z", st, stroke=p, sw=1.1), path("M46 48L55 45.4C54.6 49 52 51.6 48.4 52.4M47.6 47.4L49.6 51.6M50.4 46.8L52 50.4M47 56C51 58 57 57.8 61 55.6M52 41.4C55 41.4 57.6 43 58.4 46", "none", stroke=p, sw=.8), path("M52 40.6C47 34.6 40.6 38 40 43", "none", stroke="#b49cc8", sw=1.6))
    k.add(path("M43.6 100.6C47 97.6 50.6 98.6 53 99.6C55.6 98.4 59 97.6 62.6 100.6C61 104 57 105.6 53 105.4C49 105.6 45 104 43.6 100.6Z", "#c4b0d6", stroke=dk, sw=.8), path("M49 100L55.6 103.4M52 99.6L58 102.4", "none", stroke=dk, sw=.6), path("M49.6 106H56.4L57.6 111.6L53 110L48.4 111.6Z", st, stroke=p, sw=.8))


@nc("Phi Beta Sigma Fraternity")
def phi_beta_sigma(k):
    base(k, "SI", 113.4, 241.6, 271)
    b, w = "#5b84aa", "#fbfdff"
    for i, c in enumerate("ΦΒΣ"):
        k.add(lab(33.6 - (i == 0) * .4, 60.4 + i * 24, c, 29.4, INK, (22, 18, 18)[i], OLDSERIF, "700"))
    a = "".join(line(*pol(9, t), *pol(20.6, t), b, .8) for t in range(-82, 83, 12))
    a += path("M-9 -1C-6 -5 -4 -2 -1 -3C2 -6 5 -2 8 -3C6 2 2 2 -1 3C-5 4 -8 2 -9 -1Z", w, stroke=b, sw=.8)
    out = g(a, 70.4, 64) + path("M55.4 70C61 72 66 71.4 70.6 69.4C75 71.4 80 72 85.6 70L85 93C80 95 74 95.6 70.6 98C67 95.6 61 95 56 93Z", w, stroke=b, sw=1) + path("M55.4 70L61 68L85.4 89.4V96L80 96.4L55.8 75.4Z", "#3f6f9c", stroke=INK, sw=.6)
    out += lab(0, 0, "ΦΒΣ", 5.6, "#dfeaf4", 15, OLDSERIF, "700", rotate=41).replace("<g transform=\"rotate(41 0 0)\">", '<g transform="translate(70 84) rotate(41)">')
    out += path("M74 73.6H82M76 76.6H82.6M78 79.4H82.4M58 85H66M58.6 88H68M60 91H66", "none", stroke=b, sw=1) + star(80, 84, 0.1, b)
    out += path("M56 94C52 95 50.6 98 53.6 100.6L50 104C54 104.6 58 104 60 101.4M85 94C89 95 90.4 98 87.4 100.6L91 104C87 104.6 83 104 81 101.4", w, stroke=b, sw=.9) + path("M58.6 98C62 103.6 79 103.6 82.4 98L82 106C78 112 63 112 59 106Z", w, stroke=b, sw=1) + lab(70.5, 107.6, "1914", 5.6, b, 14, OLDSERIF, "700")
    k.add(out)


@nc("Zeta Phi Beta Sorority")
def zeta_phi_beta(k):
    base(k, "ZP", 103.4, 243, 275, y=32, h=37, w=19, gap=5, fill="#2b2f7c")
    b, w = "#2a2b88", "#c9d2f0"
    cx = 37
    d = "M37 38.4C48 38.6 56 44 58.4 56C61.4 57.4 61 59.6 58.6 61C57.4 70 60 76 59 84C57 94 46 99.4 37 106.4C28 99.4 17 94 15 84C14 76 16.6 70 15.4 61C13 59.6 12.6 57.4 15.6 56C18 44 26 38.6 37 38.4Z"
    k.add(path(d, b, stroke="#17185a", sw=1), "".join(line(*pol(9, a, cx, 56), *pol(15.6, a, cx, 56), "#7f88cc", .7) for a in range(-84, 85, 12)), path("M28 50.4C32 49 34 52 37 51C39 48 43 47 47 47.6C44 50 42.6 53.4 38.6 54.4C34 55 30 53.6 28 50.4Z", w))
    k.add(path("M14.6 57.4C22 59 30 58.6 37 55.6C44 58.6 52 59 59.4 57.4L58.8 60.6C51 62.4 44 62 37 59.4C30 62 23 62.4 15.2 60.6Z", w), path("M28.6 62V96M45.4 62V96", "none", stroke=w, sw=1.1), "".join(star(x, y, 2.4, WHITE) for x, y in ((32, 65), (42, 65), (37, 70))))
    k.add("".join(path(f"M{x - 1.6} 68H{x + 1.6}L{x + 1} 86H{x - 1}Z", w) + circle(x, 65.6, 1.9, w) for x in (21.6, 52.4)), lab(cx, 83, "ΖΦΒ", 11.4, WHITE, 19, OLDSERIF, "700"), path("M29.6 88C32 86.6 35 87 37 88.4C39 87 42 86.6 44.4 88V94.6C42 93.6 39 93.6 37 95.4C35 93.6 32 93.6 29.6 94.6Z", "none", stroke=w, sw=1.1))
    ink = "#3a3d5a"
    k.add(ins.arc_text("Zeta Phi Beta", 26.4, 0, 7.6, ink, span=104, family=SCRIPTY, weight="700", cx=cx, cy=61.6), ins.arc_text("Sorority, Inc.", 27, 180, 7.6, ink, span=96, family=SCRIPTY, weight="700", inside=True, cx=cx, cy=82.4))


SCRIPTY = "'Apple Chancery','URW Chancery L',Georgia,serif"


# ------------------------------------------------------------------ fire, rescue and police

@nc("Firefighter")
def firefighter(k):
    base(k, x0=134.6, x1=260)
    tower(k, "VF", 117, h=31.4)
    k.add(die_word("FIRE", 49, 43, 21, 9.6, 2.7, pitch=13.4), die_word("FIGHTER", 48, 82.6, 21, 9.6, 2.7, pitch=12.8))


@nc("Firefighter Rescue Squad")
def firefighter_rescue(k):
    base(k, x0=133.4, x1=258)
    tower(k, "RF", 113.4, w=20)
    k.add(*(lab(x, y, t, 17, INK, w, SANS, "800") for t, x, y, w in (("FIRE", 44.4, 55, 38), ("FIGHTER", 48.4, 74.4, 73), ("RESCUE", 48.8, 93.8, 71), ("SQUAD", 49.4, 113, 60))))


@nc("Rescue Squad")
def rescue_squad(k):
    base(k, x0=135.4, x1=262.6)
    tower(k, "RS", 117.6, w=19.4, h=32, gap=5)
    k.add(die_word("RESCUE", 51, 54.6, 18.6, 10, 2.6, pitch=14.6), die_word("SQUAD", 50, 87.6, 18.6, 11, 2.6, pitch=15))


@nc("Fraternal Order of Police")
def fraternal_order_of_police(k):
    base(k, "FP", 111.8, 236.4, 271.6, y=26, h=35, gap=11)
    y, b, w = "#f2cf30", "#2548a0", "#fbfbfd"
    cx, cy = 59.6, 73.4
    arc = circle(cx, cy + 1, 30, "none", stroke=b, sw=6.4) + circle(cx, cy + 1, 30, "none", stroke=y, sw=5)
    pts = [(0, -44.6), (10, -12.8), (39.4, -12.6), (16, 5), (25.4, 38), (0, 20.4), (-25.4, 38), (-16, 5), (-39.4, -12.6), (-10, -12.8)]
    k.add(arc, poly([(cx + x, cy + v) for x, v in pts], y, stroke=b, sw=1), poly([(cx + x * .78, cy + v * (.76 if v < 0 else .8)) for x, v in pts], b))
    k.add(g(oval(15, 19, w, stroke=b, sw=.8) + oval(11, 14.8, "none", stroke=b, sw=.6), cx, cy), g(ins.arc_text("FRATERNAL ORDER OF POLICE", 12, 0, 3.2, b, span=290, family=SANS, weight="700"), cx, cy, 1, 1.27))
    k.add(g(path("M-6 -8.4H-4V-6.6H-1.4V-8.8H1.4V-6.6H4V-8.4H6V-3.6H-6Z", y, stroke=b, sw=.7) + path("M-7 -2.4H7V3C7 7.4 3.4 9.6 0 11.4C-3.4 9.6 -7 7.4 -7 3Z", y, stroke=b, sw=.8) + path("M-7 1.6H7M0 -2.4V11", "none", stroke=b, sw=.8) + path("M-9.4 -4V7M9.4 -4V7", "none", stroke=b, sw=1), cx, cy, .95))
    k.add(lab(cx, 60 - 3.4, "O", 9.6, y, None, SANS, "800"), lab(cx - 22.4, 68.4, "F", 9, y, None, SANS, "800", rotate=-66), lab(cx + 22.4, 68.4, "P", 9, y, None, SANS, "800", rotate=66),
          g(oval(4, 2.7, w) + circle(0, 0, 1.4, b), cx - 14.6, cy + 21.6, 1, rotate=-28), g(path("M-4 -1.4L1 -2.6L4.4 -.6L3.6 2L-1 2.6L-4.4 1.4Z", y, stroke=w, sw=.5), cx + 14.4, cy + 21.4, rotate=-24))


@nc("International Association of Fire Fighters")
def fire_fighters_union(k):
    base(k, "PF", 110, 228, 260, y=34, h=34, gap=8, w=16)
    r, dk, w = "#dc2430", "#6a0f16", "#fbf6f6"
    cx, cy = 64.4, 71.6
    # flared arms divided by four white bars, and an upright oval ring
    d = "M0 -41C6 -40.6 11 -37.6 15 -33.4L22.4 -31.4C22.6 -27.6 23.6 -24 26 -21C30 -14 32.6 -7 32.6 0C32.6 7 30 14 26 21C23.6 24 22.6 27.6 22.4 31.4L15 33.4C11 37.6 6 40.6 0 41C-6 40.6 -11 37.6 -15 33.4L-22.4 31.4C-22.6 27.6 -23.6 24 -26 21C-30 14 -32.6 7 -32.6 0C-32.6 -7 -30 -14 -26 -21C-23.6 -24 -22.6 -27.6 -22.4 -31.4L-15 -33.4C-11 -37.6 -6 -40.6 0 -41Z"
    o = path(d, r, stroke=dk, sw=1.2, join="round") + "".join(line(sx * 9, sy * 13, sx * 23, sy * 29.6, w, 2.8, cap="butt") for sx in (1, -1) for sy in (1, -1))
    o += oval(17.4, 22.4, w, stroke=dk, sw=.9) + oval(12.2, 16.8, r, stroke=dk, sw=.9) + g(ins.arc_text("INTERNATIONAL ASSOCIATION", 13.4, 0, 3.4, BLK, span=196, family=SANS, weight="700") + ins.arc_text("FIRE FIGHTERS", 13.4, 180, 3.4, BLK, span=112, family=SANS, weight="700", inside=True), 0, 0, 1.02, 1.36)
    o += "".join(lab(x, y, c, s, BLK, wd, SLABF, "900") for c, x, y, s, wd in (("A", 0, -25.6, 18, 13), ("I", -23.6, 8, 22, 6), ("F", 23.6, 8, 22, 10), ("F", 0, 9.6, 27, 13)))
    k.add(g(o + path("M-9 30C-5 27.6 5 27.6 9 30M-7 34C-4 32 4 32 7 34M-3 27V36M3 27V36", "none", stroke="#8c121c", sw=1.2), cx, cy))


@nc("Retired Highway Patrol")
def retired_highway_patrol(k):
    base(k, "HP", 107.8, 236, 267)
    n, tan = "#1b3a62", "#efc68c"
    seal = circle(0, 0, 27, n, stroke="#0f2240", sw=.8) + circle(0, 0, 17.6, tan, stroke=WHITE, sw=.9) + state_figures("#2a2118", "#d8b48c")
    seal += ins.arc_text("NORTH CAROLINA", 19.8, 0, 6.4, WHITE, span=142, family=SANS, weight="800") + ins.arc_text("HIGHWAY PATROL", 19.8, 180, 6.4, WHITE, span=138, family=SANS, weight="800", inside=True) + star(-22.4, 0, 1.8, WHITE) + star(22.4, 0, 1.8, WHITE)
    k.add(g(seal, 61.6, 69.4, 1, 1.12), g(ins.arc_text("SHP - RETIRED", 31.6, 180, 7, "#3a3a40", span=88, family=SANS, weight="800", inside=True), 61.6, 69.4, .92, 1.08))


@nc("Retired Law Enforcement Officer")
def retired_law_enforcement(k):
    base(k, "LE", 110, 238.8, 271.6)
    y, dk, b, lt = "#dcb032", "#2f2710", "#4a92cc", "#f6de7c"
    cx = 48
    d = "M48 48C52 48.4 56 50 58.4 53.6C61 53.4 64 55.4 65 58.6C67.4 62 68.6 66 68.4 71C69 79 67 87 64 93.4C60 99.4 54 104 48 110.6C42 104 36 99.4 32 93.4C29 87 27 79 27.6 71C27.4 66 28.6 62 31 58.6C32 55.4 35 53.4 37.6 53.6C40 50 44 48.4 48 48Z"
    k.add(path(d, y, stroke=dk, sw=1.6, join="round"), g(path(d, "none", stroke="#8a6a1c", sw=.9), cx * .09, 78 * .09, .91))
    wing = path("M46 52.6C41 52 37 55 33 60C38 60.6 43 60.6 46.6 59Z", lt, stroke=dk, sw=.8) + path("M43 54L38 59.4M45 55.6L42 59.8M40 55L35.6 59.2", "none", stroke=dk, sw=.5)
    k.add(wing, g(wing, 96, 0, -1, 1), path("M45.6 60C45 56 45 51.4 48.4 50.6C51 50.4 51.6 53 51 55.4L50.4 60Z", lt, stroke=dk, sw=.8), path("M50.8 52.4L53.4 53.6L50.8 54.4Z", dk))
    for t, y0, w in (("RETIRED", 66.4, 25), ):
        k.add(path("M33 62.6C42 60 54 60 63 62.6L62 69C54 66.4 42 66.4 34 69Z", b, stroke=dk, sw=.8), ins.arc_text(t, 42, 0, 5.2, WHITE, span=32, family=SANS, weight="800", cx=cx, cy=108))
    k.add(circle(cx, 82.6, 14.2, y, stroke=dk, sw=1), circle(cx, 82.6, 12.4, b, stroke=dk, sw=.7), ins.arc_text("NORTH CAROLINA", 9.4, 0, 2.9, WHITE, span=210, family=SANS, weight="700", cx=cx, cy=82.6), circle(cx, 82.6, 8.4, "#6fb4e4", stroke=dk, sw=.6), g(state_figures("#5a4210", y), cx, 82.8, .56))
    k.add(path("M36 97C43 101 53 101 60 97L57 102C51 105 45 105 39 102Z", b, stroke=dk, sw=.7), lab(cx, 102.6, "OFFICER", 3.8, WHITE, 14, SANS, "800"), pen("31,72 30.6,80 33,90", lt, 1.1), pen("65,72 65.4,80 63,90", lt, 1.1))
    k.add(ins.arc_text("Retired Law Enforcement Officer", 29.4, 0, 6.6, BLK, span=176, family=SERIF, weight="700", cx=cx, cy=71.4))


@nc("NC Association of Fire Chiefs")
def fire_chiefs(k):
    k.face = "#cfd3d6"
    y, lt = "#dcb81c", "#cdd1d6"
    k.add(rect(6.6, 4.4, 284, 140.6, BLK, rx=3), rect(108, 35, 188, 82, lt), line(6.6, 18.6, 290.6, 18.6, "#c4202a", 2.6, cap="butt"))
    k.add(lab(150, 25.6, "NC FIRE OFFICER", 18, y, 181, SLABF, "900", stroke="#4a3c08", sw=.9))
    k.add(lab(57.6, 55.6, "ASSOCIATION OF", 8, lt, 84, SANS, "800"), lab(56, 109.6, "FIRE CHIEFS", 8, lt, 61, SANS, "800"), path(nc_shape(12, 62.6, 87), lt))
    # a gold roundel of bugles, bells outward
    horn = path("M-.9 -3L-1.2 -9.6C-1.8 -12 -3 -13.6 -3.6 -14.8H3.6C3 -13.6 1.8 -12 1.2 -9.6L.9 -3Z", y, stroke="#4a3a08", sw=.7)
    k.add(circle(56, 77.4, 16.4, "#6a5410"), g(clubs.spin(horn, 10), 56, 77.4), circle(56, 77.4, 15.8, "none", stroke=y, sw=1.6), circle(56, 77.4, 4.2, y, stroke="#4a3a08", sw=.7), path("M56 66V88M52.6 71H59.4M53.6 84H58.4", "none", stroke="#b03a20", sw=1.3))
    serial(k, k.number(), 118, 247, 40.6, 69, 7, BLK, inner=None)
    tower(k, "FO", 277, 45, 15, 28, 5.2, 7, BLK)
    k.over(lab(148, 140.6, "NORTH CAROLINA", 25, y, 266, SLABF, "900", stroke="#4a3c08", sw=1.1))


@nc("NC Sheriffs' Association")
def sheriffs(k):
    k.face = "#eef0f1"
    b, y, dk = "#2f74c0", "#ead24a", "#4a3c10"
    k.add(rect(6.4, 6, 288, 137, "#0a0c0a", rx=5), rect(6.4, 10.4, 288, 15.4, b))
    k.add(rect(112, 35, 177, 81, "#fbfdfd", rx=7), lab(59, 37.2, "North Carolina", 10, WHITE, 62, CONDENSED, "700"), lab(33, 47.8, "Sheriffs’", 10, WHITE, 36, CONDENSED, "700"), lab(84, 47.8, "Association", 10, WHITE, 48, CONDENSED, "700"), lab(56, 116.8, "Supporter", 11.6, WHITE, 49, CONDENSED, "700"))
    k.add(path(nc_shape(9.6, 60.4, 101), b, stroke="#5a9ad8", sw=.6))
    cx, cy = 55.4, 77
    tips = [pol(31, i * 72, cx, cy) for i in range(5)]
    k.add("".join(circle(*t, 2.5, y, stroke=dk, sw=.7) for t in tips), star(cx, cy, 30.4, y, .5, stroke=dk, sw=1.1), star(cx, cy, 25.6, "none", .5, stroke=dk, sw=.7), "".join(line(*pol(16, i * 72 + a, cx, cy), *pol(27, i * 72 + a * .16, cx, cy), dk, .6) for i in range(5) for a in (-12, 0, 12)))
    k.add(circle(cx, cy, 16.6, y, stroke=dk, sw=1), ins.arc_text("SHERIFF", 11.2, 0, 5, dk, span=112, family=SANS, weight="800", cx=cx, cy=cy), ins.arc_text("ASSOCIATION", 11.2, 180, 4.6, dk, span=150, family=SANS, weight="800", inside=True, cx=cx, cy=cy), circle(cx, cy, 9.4, "#c9ae34", stroke=dk, sw=.8), g(state_figures(dk, "#f4e48a"), cx, cy + .4, .62))
    tower(k, "SA", 125.6, 40.6, 18, 31.6, 5, 6, BLK)
    serial(k, k.number(), 146.6, 281.6, 40.4, 68)
    bottom(k, WHITE, 138.6, 246, 24, 149)


@nc("NC Society of Surveyors")
def surveyors(k):
    k.face = "#e9eef0"
    gr, b = "#2a7a4c", "#1f4fa0"
    k.add(rect(9.6, 6, 282.6, 135, k.lin([(0, "#6f9cd4"), (.32, "#7fa8d8"), (.62, "#c4dce8"), (1, "#8fc4a4")]), rx=4))
    # contour lines of a hillside
    cid = k.id("land")
    k.defs.append(f'<clipPath id="{cid}"><rect x="9.6" y="36" width="110" height="80"/></clipPath>')
    topo = "".join(path(f"M{40 + i * 4.4:.1f} 36C{36 + i * 4:.1f} {48 - i * .4:.1f} {58 + i * 3.4:.1f} {50 + i * .6:.1f} {52 + i * 3:.1f} {64 + i:.1f}C{46 + i * 2:.1f} {78 + i:.1f} {70 + i * 3:.1f} {78 + i:.1f} {66 + i * 4:.1f} {94 + i:.1f}S{78 + i * 5:.1f} 110 {74 + i * 6:.1f} 118", "none", stroke="#eef6fa", sw=1) for i in range(-6, 16))
    k.add(f'<g clip-path="url(#{cid})">{topo}</g>')
    man = "M29 41.6C32 39.4 36.4 40 38.4 42.6L43.6 41.6L44 45L42.4 46.6L43.6 49L39.4 51.4C38.4 54 36 55.6 33.6 55.4L31 58.4C33.4 60.4 35.4 64 36.6 67.6L41.4 65.6L42 68.6L35.4 73C32.6 72 30.6 69.6 29.4 67C29.6 73 28.6 78 27.8 82C28.8 90 28.4 98 28.8 106L32 113V116H22.6L21 92L18.6 106L19.6 112H11V108L13 104C12.4 94 13.6 84 13.2 76C12.4 66 13.6 58 18.6 53C21.6 50.4 24.6 49.4 27.6 48.6C26.8 46 27.2 43.4 29 41.6Z"
    k.add(path(man, gr), path("M41 45H50V52H48.4V56H43V52H41ZM41.4 56.6H50L50.6 60H40.8Z", gr), path("M43.4 60L37 98M45.6 60L42.6 116M48 60L68.4 112M46.6 60L56 86", "none", stroke=gr, sw=2.6), path("M41 85L55.6 82", "none", stroke=gr, sw=1.2))
    for i, (t, w) in enumerate((("Following", 46), ("In Their", 36), ("Footsteps", 48))):
        k.add(lab(57.4 + w / 2, 48.6 + i * 9.2, t, 9, b, w, SANS, "700"))
    k.add(rect(116.6, 36, 175.6, 80, "#dce9ec", rx=5), path("M9.6 36V10C9.6 7.6 11 6 13.6 6H288C290.6 6 292.2 7.6 292.2 10V36Z", "#2361a6"), lab(151, 27.6, "NC SURVEYORS", 17.6, WHITE, 187, SANS, "700", ls=2))
    k.add(path("M9.6 115.6H292.2V137C292.2 139.4 290.6 141 288 141H13.6C11 141 9.6 139.4 9.6 137Z", gr))
    serial(k, k.number(), 128, 263, 41, 68)
    tower(k, "LS", 281, 43, 16, 30.4, 4.2, 6)
    bottom(k, WHITE, 137.6, 253, 24, 151.6)


# ------------------------------------------------------------------ amateur radio

@nc("Amateur Radio Operator")
def amateur_radio(k):
    k.face = "#dcdfda"
    b = "#1f36b4"
    k.add(rect(9, 4.4, 286, 140, "none", rx=8, stroke=b, sw=2.6), "".join(circle(x, y, 3.2, "#4a4d4c", stroke="#9a9d9a", sw=.8) for x, y in ((66, 14), (239, 14), (66, 131.6), (239, 131.6))))
    k.add(lab(154, 29.4, "AMATEUR RADIO", 18.6, b, 156, SANS, "700", ls=2))
    k.over(dies.fit("K4" + dies.letters(k.slug), 52, 253, 38.4, 71.6, 8, b, .82))
    k.over(lab(74.4, 134, "NORTH", 17.6, b, 91, SANS, "700", ls=6), lab(212.6, 134, "CAROLINA", 17.6, b, 132, SANS, "700", ls=5))
