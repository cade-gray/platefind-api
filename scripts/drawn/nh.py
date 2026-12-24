"""New Hampshire's specialty and military plates, drawn against the DMV's plate
type list (dmv.nh.gov, Dec 2026) and the Moose Plate and State Parks programs'
pages; references are in reference-images/new-hampshire/. The official samples of
the military plates are only thumbnails, so their small lettering follows the
DMV's written descriptions."""

import dies
import insignia as ins
import ok_art
from ct_orgs import heart_medal
from kit import SANS, circle, drawn, ellipse, g, path, rect, star, text
from lettering import lab
from newengland import INK, WHITE, blob, moose, put, stack

NH = "New Hampshire"
GREEN, NAVY, RED = "#0c6a4a", "#1f2a78", "#c8303a"
SERIFH = "'Friz Quadrata','ITC Friz Quadrata','Palatino Linotype',Palatino,Georgia,serif"


def nh(design):
    return drawn(NH, design)


def slots(k):
    k.over("".join(rect(x - 6, y - 3.2, 12, 6.4, "#f4f6f4", rx=3, stroke="#8a9a98", sw=.6) for x in (62, 243) for y in (17, 139)))


def wordmark(k, x=152, fill=GREEN):
    """ "New" in a brush script over HAMPSHIRE in flared capitals."""
    k.over(lab(x, 145, "HAMPSHIRE", 26, fill, 133, SERIFH, "700", stroke=fill, sw=.5), g(path("M-32 5C-24 -2 -16 -8 -9 -12C-12 -5 -14 0 -16 4C-8 -5 -1 -11 5 -13C2 -6 0 -2 -1 2C1 4 5 1 8 -2C5 -5 9 -9 12 -7C15 -4 9 -1 7 -1C7 3 13 2 17 -3C17 1 18 3 21 0C22 3 25 2 28 -2C34 -4 40 -3 46 -4", "none", stroke=fill, sw=2.5, cap="round", join="round"), x - 6, 121))


def sky(k, soft="#e8dcd4"):
    k.face = k.lin([(0, "#9cc2e6"), (.45, "#b4d2ec"), (.75, "#d4e4f0"), (1, "#bcdcd8")])
    k.add("".join(ellipse(x, y, rx, ry, c, opacity=.5) for x, y, rx, ry, c in ((40, 14, 60, 9, "#eef4fa"), (220, 30, 70, 10, "#d6e6f4"), (120, 62, 90, 12, "#cfe2f2"), (250, 84, 70, 12, soft), (90, 100, 80, 12, soft), (190, 118, 100, 10, "#eaf2f6"))))


def badge(x, y, s=1.0):
    """The State Parks panel: firs and a peak over the name; 42 wide, 61 tall."""
    p = "#d4e6f0"
    o = rect(0, 0, 42, 61, GREEN, rx=4) + rect(2, 2, 38, 57, "none", rx=3, stroke=p, sw=1)
    o += path("M4 18L8 12L11 6L14 14L18 13C23 8 28 7 32 10L38 14V28H4Z", p) + path("M4 22L7 16L9 20L11 10L14 19L16 16L18 21L21 24L24 15L27 22L29 19L32 24L34 26H38V31H4Z", GREEN) + path("M30 23H38M31 25.6H38M33 28H38", "none", stroke=p, sw=.8)
    return g(o + lab(21, 36, "NEW HAMPSHIRE", 4.8, p, 33) + lab(21, 46, "STATE", 12.4, p, 34, "Futura,'Avenir Next','Century Gothic',sans-serif", "700") + lab(21, 56.4, "PARKS", 12.4, p, 34, "Futura,'Avenir Next','Century Gothic',sans-serif", "700"), x, y, s)


def tabs(k, fill=GREEN, at=((13, 128), (266, 129)), w=20, h=9.6):
    for (x, y), t in zip(at, ("MONTH", "YEAR")):
        k.over(rect(x, y, w, h, fill), text(x + w / 2, y + h * .74, t, 5.2, "#d8e8ee", "700", SANS, fit=w - 4))


def num(k, chars, x0, x1, fill="#0a6446", y=32, h=72, s=7.6, ratio=.76):
    k.over(g(dies.fit(chars, x0, x1, y, h, s, WHITE, ratio), -1, -1, opacity=.6), dies.fit(chars, x0, x1, y, h, s, fill, ratio))


def motto(k, y=26, w=166, fill=GREEN, size=17.4, x=153):
    k.over(lab(x, y, "LIVE  FREE  OR  DIE", size, fill, w, SANS, "700"))


def bank(k):
    """A mossy shore with snow-capped stones at the lower left."""
    c, d = "#4f8a6c", "#1f5a40"
    k.add(path("M2 96C20 90 40 92 56 90C66 92 74 98 80 104C70 108 60 108 62 114C54 118 44 118 40 124C34 134 22 138 18 146H2Z", c))
    k.add("".join(path(f"M{4 + (i * 17) % 70} {98 + (i * 7) % 12 + (i // 12) * 14}l1.4 -5l1.4 5Z", d) for i in range(26) if 4 + (i * 17) % 70 < 76 - (i // 12) * 22), "".join(ellipse(x, y, rx, ry, "#eef4f8", rotate=-4) + path(f"M{x - rx} {y + 1}Q{x} {y + ry * 1.5} {x + rx} {y + 1}", "none", stroke="#6f8a96", sw=.8) for x, y, rx, ry in ((36, 108, 5, 2.6), (22, 109, 4, 2), (56, 106, 6, 2.6), (14, 120, 11, 6), (34, 120, 5, 2.4), (46, 118, 4, 2))))


@nh("Conservation and Heritage Moose Plate")
def moose_plate(k):
    sky(k)
    k.add(path("M0 40C30 24 60 34 90 28C140 20 220 34 300 26V48C200 54 100 44 0 56Z", "#8fb8e0", opacity=.7))
    bank(k)
    k.add(g(moose(), 1, 14, .98))
    motto(k, 14, 166, "#4a7a68", 14, 154)
    stack(k, "CH", 87, 51, 106, 19, 5.4, "#1c5a42", ratio=.84)
    num(k, k.number(4) + "C", 126, 292, "#0c5a40", y=26, h=76, s=8.4)
    wordmark(k, 153, "#2f6a54")
    tabs(k, "#2f5a4c", ((14, 128), (270, 127)))
    slots(k)


@nh("State Parks")
def parks(k):
    sky(k, "#d8e4e0")
    k.add(path("M196 150C230 138 262 116 300 92V150Z", "#a8cdb8"), "".join(circle(222 + (i * 31) % 76, 146 - (i * 13) % 34 * ((222 + (i * 31) % 76) - 210) / 80, 1.6, "#8ab49e", opacity=.6) for i in range(30)))
    k.add(blob(((300, 40), (290, 42), (279, 47), (275, 52), (277, 58), (274, 66), (276, 74), (273, 82), (280, 86), (279, 94), (285, 100), (284, 112), (290, 118), (300, 104)), "#b4b8ac"), path("M279 48L292 44M276 57L288 54M276 75L290 70M280 86L296 78M284 100L298 90M288 48L286 64L292 80L288 98L294 110", "none", stroke="#8d9184", sw=1.4), path("M284 52L282 60M294 56L292 72M284 78L286 92", "none", stroke="#dfe2da", sw=1.4))
    k.add(badge(7, 43))
    motto(k)
    num(k, "1" + k.number(5), 58, 258)
    wordmark(k, 153)
    tabs(k)
    slots(k)


@nh("Conservation + Parks combination")
def combo(k):
    sky(k)
    k.add(path("M0 34C16 26 24 18 36 18C48 20 60 28 80 32C120 38 160 30 200 34C240 38 270 34 300 36V50C200 54 100 46 0 58Z", "#86b2de", opacity=.85), path("M60 78C110 66 170 74 230 62C260 58 280 62 300 60V76C220 88 130 80 60 90Z", "#f2dcc0", opacity=.6))
    bank(k)
    k.add(g(moose(), 1, 13, .99), badge(249, 46, 1.06))
    motto(k)
    num(k, "P" + k.number(3), 100, 238)
    wordmark(k, 170)
    tabs(k, at=((13, 128), (267, 127)))
    slots(k)


# ------------------------------------------------------------------ military and veterans

def old_man(fill="#3f8a70"):
    """A cliff in profile, facing left; 24 wide and 40 tall, centred."""
    return path("M6 -20L-2 -18L-8 -14L-9 -9L-6 -7L-7 -3L-12 2L-8 4L-10 8L-7 10L-9 14L-4 17L2 18L4 22L12 14L10 4L13 -4L11 -14Z", fill, stroke="#1f5a44", sw=.8) + path("M-2 -16L4 -12L2 -4L6 4L2 12M8 -14L8 -2L10 6", "none", stroke="#cfe2da", sw=1.1)


def small(k, body, x, y, w, size, fill, family=SANS, weight="700"):
    k.over(lab(x, y, body, size, fill, w, family, weight))


def bolts(k, c="#e6e8e8", xs=(62, 240)):
    k.over("".join(circle(x, y, 3, c, stroke="#9aa09e", sw=.6) for x in xs for y in (14, 137)))


def green_sheet(k):
    """The older white and green sheet with the cliff between the two words."""
    k.face = "#edf0ec"
    k.add(g(old_man(), 111, 18, .92))
    small(k, "NEW", 71, 29, 52, 21, "#2f7a5c")
    small(k, "HAMPSHIRE", 188, 29, 126, 21, "#2f7a5c")
    small(k, "LIVE  FREE  OR  DIE", 147, 146, 138, 13.6, "#3a7a62")
    for x in (10, 262):
        k.over(rect(x, 13, 20, 9.6, "#2a5a48"))
    bolts(k)


def us_flag(x, y, w, h, rot=6, pole=True):
    o = rect(x - 2, y - 4, 1.8, h * 1.7, "#5a5e6a") if pole else ""
    return o + g(ins.wave(0, 0, w, h, .11, .3, 1.1, red="#cc4038", blue="#27429a"), x, y, 1, rotate=rot)


@nh("Active Duty Military")
def active(k):
    k.face = "#f1f1ee"
    k.add(rect(5, 5, 25, 111, "#1c4c94", rx=2), "".join(star(17.4, y, 7, WHITE) for y in (17, 39, 61, 83, 105)))
    k.add("".join(path(f"M{252 + (i % 2) * 2} {7 + i * 20}C268 {4 + i * 20} 280 {16 + i * 20} 296 {14 + i * 20}V{24 + i * 20}C282 {27 + i * 20} 268 {13 + i * 20} {252 + (i % 2) * 2} {17 + i * 20}Z", "#c83a3c") for i in range(6)))
    small(k, "NEW  HAMPSHIRE", 151, 27, 162, 18, "#1f5a94")
    small(k, "LIVE  FREE  OR  DIE", 151, 41, 130, 12.6, "#c0444a")
    small(k, "ACTIVE  DUTY  MILITARY", 153, 140, 164, 13, "#a84048")
    num(k, k.number(3).replace("0", "4"), 103, 195, "#2248a4", y=47, h=71)
    k.over(rect(17, 120, 20, 9.6, "#1c4c94"), rect(268, 120, 20, 9.6, "#1c4c94"), "".join(circle(x, y, 2.6, INK) for x in (62, 243) for y in (14, 134)))


@nh("Former Prisoner of War")
def pow_(k):
    green_sheet(k)
    stack(k, "POW", 23, 34, 126, 22, 5.6, "#1c5a42", ratio=.9)
    wire = "".join(path(f"M50 {y}H116", "none", stroke="#4a5a54", sw=1.1) + "".join(path(f"M{x - 3} {y - 3}L{x + 3} {y + 3}M{x - 3} {y + 3}L{x + 3} {y - 3}", "none", stroke="#4a5a54", sw=1.1) for x in (60, 82, 104)) for y in (50, 80, 109))
    k.add(wire)
    num(k, k.number(3).replace("0", "8"), 158, 263, "#12503a", y=43, h=86, s=8)


@nh("National Guard")
def guard(k):
    k.face = k.lin([(0, "#dfe8e6"), (1, "#d4dedd")])
    small(k, "LIVE  FREE  OR  DIE", 154, 21, 124, 11.6, NAVY)
    small(k, "NATIONAL  GUARD", 157, 44, 154, 16, RED)
    k.over("".join(star(46 + i * 21.6 + (40 if i > 4 else 0), 25, 2.6, "#4a5a94") for i in range(9)))
    k.add(us_flag(12, 49, 58, 42, 8), put(ok_art.militia("#26519c", "#dfe8ea"), (3, 2, 28, 59), 279, 74, h=78))
    num(k, k.number(4).replace("0", "1"), 97, 226, NAVY, y=48, h=70)
    small(k, "NEW  HAMPSHIRE", 155, 140, 152, 15, NAVY)
    for x in (20, 273):
        k.over(rect(x, 123, 20, 10, NAVY))
    bolts(k)


@nh("Pearl Harbor Survivor")
def pearl(k):
    green_sheet(k)
    for t, y, w in (("PEARL", 66, 52), ("HARBOR", 82, 66), ("SURVIVORS", 98, 86)):
        small(k, t, 45, y, w, 13, "#3a7a62")
    b, e = "#9aa83c", "#2a4a24"
    k.add(circle(256, 84, 37, "#dfeee6", stroke="#4a8a78", sw=2.4), circle(256, 84, 28, "#e8f2ec", stroke="#6aa090", sw=.8))
    k.add(ins.arc_text("PEARL HARBOR SURVIVORS", 30, 0, 6, "#2f6a5c", cx=256, cy=84, family=SANS, span=200), ins.arc_text("ASSOCIATION", 30.4, 180, 6, "#2f6a5c", cx=256, cy=84, family=SANS, span=90, inside=True))
    k.add(path("M236 66C244 68 252 72 257 78L264 76C267 71 274 71 278 76L281 79L276 80C274 84 271 87 267 90C268 96 264 101 259 103L252 106L243 99L251 95C242 92 234 84 233 76L238 78C235 74 235 70 236 66Z", b, stroke=e, sw=1.2, join="round"), path("M240 70L257 82M240 78L257 88M260 100L263 107M265 96L270 104", "none", stroke=e, sw=1), path("M254 108C260 103 270 103 276 106C272 110 262 112 258 111Z", b, stroke=e, sw=1.1))
    num(k, "8" + k.number(1), 108, 175, "#12503a", y=47, h=80, s=8)


@nh("Purple Heart")
def purple(k):
    green_sheet(k)
    k.add(put(heart_medal(k), (246, 44, 48, 102), 39, 93, h=88), rect(16, 40, 46, 7, "#edf0ec"))
    small(k, "PURPLE", 78, 78, 43, 10.6, "#6a3a94")
    small(k, "HEART", 78, 92, 37, 10.6, "#6a3a94")
    num(k, k.number(4).replace("0", "2"), 123, 276, "#12503a", y=50, h=80, s=8)


@nh("Veteran")
def veteran(k):
    k.face = "#f3f3f3"
    small(k, "VETERAN", 150, 23, 76, 15, RED)
    small(k, "LIVE  FREE  OR  DIE", 150, 45, 116, 11, NAVY)
    k.over("".join(star(59 + i * 16, 30, 2.4, "#6a78b4") for i in range(12)))
    k.add(us_flag(14, 54, 54, 44, 5))
    num(k, "V", 82, 109, NAVY, y=54, h=74, ratio=1)
    num(k, k.number(4).replace("0", "3"), 160, 285, NAVY, y=54, h=74)
    small(k, "NEW  HAMPSHIRE", 150, 145, 148, 13.6, NAVY)
    for x in (16, 264):
        k.over(rect(x, 131, 21, 10, NAVY))
