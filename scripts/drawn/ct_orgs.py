"""Connecticut's college, military, club and cause plates; the sheet and its
helpers are in ct.py. Emblems shared with other states come from clubs.py,
insignia.py, medals.py, badges.py and shapes.py. Team, school and charity marks
are generic shapes or plain lettering in their colours."""

import math

import al_military
import clubs
import insignia as ins
import medals
import motifs
import ny
import ok_art
from ct import BOOK, CT, INK, RED, WHITE, WIDE, ct, draped, face, head, number, plate, tag
from kit import OLDSERIF, SANS, SERIF, circle, ellipse, g, line, path, rect, star, text
from lettering import lab
from newengland import baseball, blob, clip, lines, put, shape

GOLD = "#e2b02c"


# ------------------------------------------------------------------ schools

def special_olympics(k):
    """A ring of plain figures with raised arms, over the name in red."""
    c = "#1f9a7c"
    man = circle(0, -15.4, 2.7, c) + path("M-6 -16C-5 -11 -3 -9.4 0 -9.4C3 -9.4 5 -11 6 -16M0 -9.4V-3", "none", stroke=c, sw=2.5)
    ring = circle(265, 68, 23, "#f2f7f6", stroke=c, sw=1.6) + "".join(g(man, 265, 68, 1, rotate=a) for a in (0, 90, 180, 270))
    return ring + lines(266, (("Special", 104, 12, 38), ("Olympics", 114, 12, 44)), "#d03038", SANS, "700")


plate("Special Olympics", "R", special_olympics, "TRAINING FOR LIFE", 116, "pale", holes="#e8eef0", nums=(14, 235), size=14.6, y=132, fill="#191d40")


def cupola(k):
    b = "#1c1a4c"
    o = rect(242, 42, 52, 60, b)
    w = "#e9ecee"
    o += path("M268 19V30", "none", stroke=w, sw=2.6) + circle(268, 29, 3, w) + path("M255 43C255 33 262 31 268 30C274 31 281 33 281 43Z", w, stroke=b, sw=1) + rect(251, 43, 34, 5, w, stroke=b, sw=1) + rect(255, 48, 26, 34, w)
    return o + path("M262 78V60Q268 50 274 60V78Z", b) + path("M265 78V62Q268 56 271 62V78Z", w) + rect(251, 82, 34, 6, w) + rect(247, 88, 42, 12, w) + circle(268, 97, 8, w, stroke=b, sw=2.4) + lines(268, (("CENTRAL", 116, 12.6, 52), ("CONNECTICUT", 123, 6, 52), ("STATE UNIVERSITY", 129.6, 5.6, 52)), "#17163a", WIDE, "900")


plate("Central Connecticut State University", "R", cupola, "CENTRAL", 76, ((0, "#2f78bc"), (.35, "#5a9acb"), (.62, "#aecbe0"), (.8, "#dbe4ea"), (1, "#e3e7ea")), holes=None, nums=(14, 230), fmt="run", size=20, y=135, box=False, fill="#1f1b56")


def lion_shield(k):
    n = "#1a2360"
    o = path("M250 47H298V89C298 97 283 102 274 108C265 102 250 97 250 89Z", n)
    o += path("M251 66C254 64 258 63 262 64C262 60 260 58 262 55C261 52 264 50 267 51C270 50 272 53 271 56C274 54 280 52 286 53C292 53 296 57 297 63V68H251Z", "#eef0f4") + path("M264 55h1M268 55h1M265 58h3M274 57C280 60 286 58 290 60M268 62C274 65 284 65 290 64", "none", stroke=n, sw=1)
    return o + line(251, 69, 297, 69, "#eef0f4", .8) + "".join(text(x, 80, c, 9, "#dfe3ee", "400", BOOK) for x, c in ((254, "1"), (267, "8"), (280, "5"), (293, "5")))


plate("Penn State Alumni Association", "R", lion_shield, "WE ARE PENN STATE", 131, "cream", nums=(9, 239), size=15, y=138.6, fill="#181d3c")


def block_h(k):
    r = "#c01f26"
    return path("M235 34H261V48H256V59H275V48H270V34H291V48H287V87H291V101H270V87H275V74H256V87H261V101H235V87H240V48H235Z", r)


plate("University of Hartford Alumni", "R", block_h, "UNIV. OF HARTFORD", 135, ((0, "#5794d2"), (.3, "#7eaedb"), (.7, "#bccfe0"), (1, "#c9d3dc")), "S", (10, 218), holes=None, outline=False, box=False, size=17.4, y=127, x=140, fill="#28387a")


def unh(k):
    return lab(253, 70, "U", 27, "#e8b62c", 15, WIDE, "900") + lab(276, 70, "NH", 27, "#33456e", 32, WIDE, "900") + path("M244 68C256 62 272 60 292 50C276 66 260 68 246 73Z", "#eef4f8") + lines(269, (("UNIVERSITY OF", 80, 5, 48), ("NEW HAVEN", 88, 8, 48)), "#33456e")


plate("University of New Haven", "R", unh, "UNIV. OF NEW HAVEN", 136, ((0, "#1f9ce8"), (.3, "#7cc4f0"), (.42, "#e6f2f8"), (1, "#eef0f2")), nums=(16, 228), holes=None, fmt="run", size=17.4, y=135.6, x=150, fill="#33456e", box=False)


# ------------------------------------------------------------------ nature and history

def du(k):
    return lines(271, (("DUCKS", 54, 9, 30), ("UNLIMITED", 62, 9, 50)), "#5a5660", OLDSERIF, "400") + put(motifs.duck_line("#2f8a3c"), (0, 0, 76, 54), 273, 85, w=48)


plate("Ducks Unlimited", "R", du, "DUCKS  UNLIMITED", 120, "std", nums=(6, 237), holes="#4040b0", size=16, y=136, fill="#2a2440")


def preservation(k):
    c = "#1c3a6e"
    return path("M249 62H262L272 56L282 62H295M249 66H262L272 60L282 66H295M249 86H295M249 89H295", "none", stroke=c, sw=1.3) + path("M270 65Q272 58 274 65Z", c) + lines(272, (("PRESERVATION", 74, 7.4, 46), ("CONNECTICUT", 81.4, 7.4, 46)), c, "Optima,Candara,'Gill Sans',sans-serif") + lab(271, 95, "www.preservationct.org", 4.6, c, 52, SANS, "400")


plate("Preservation Connecticut", "R", preservation, "Preserving Our Past", 166, ((0, "#2f74b0"), (.35, "#5f94bf"), (.65, "#a4bccd"), (1, "#bcc5cb")), "S", (9, 240), fmt="run", holes=None, family=SERIF, size=19, y=134.6, fill="#1a1c56", box=False)

# ------------------------------------------------------------------ service

def sentry(k):
    b, d = "#8a5a3c", "#3a2214"
    o = path("M12 62L14 42H38L42 60L40 92H18V70Z", b, stroke=d, sw=1) + path("M12 42C12 34 20 31 26 30C32 31 40 34 40 42Z", "#7a4a30", stroke=d, sw=1) + circle(26, 28, 2, d) + rect(11, 41, 30, 4, "#6a3e28", stroke=d, sw=.7) + rect(24, 52, 5, 13, "#241a14") + path("M14 62H42M16 72H40M17 82H40", "none", stroke=d, sw=.6)
    red = "#e0242e"
    o += path("M38 44H65V65C56 62 48 68 38 65Z", WHITE) + "".join(path(f"M38 {44 + i * 8.6}H65V{48.2 + i * 8.6}C56 {47 + i * 8.6} 48 {50 + i * 8.6} 38 {48.2 + i * 8.6}Z", red) for i in range(3)) + path("M38 44L52 54L38 65Z", "#2f86d8") + star(43, 54.4, 3.6, WHITE) + path("M38 43V68", "none", stroke=d, sw=1)
    o += path("M20 82C28 76 54 76 62 82L60 96C62 108 54 114 41 119C28 114 20 108 22 96Z", INK, stroke="#e8c22c", sw=1.8) + path("M19 84C28 77 54 77 63 84L62 75C54 69 28 69 20 75Z", INK, stroke="#e8c22c", sw=1.2) + ins.arc_text("BORINQUENEERS", 60, 0, 6, "#e8c22c", cy=139, cx=41, span=37, family=SANS, weight="800")
    m = "M0 0L-3.4 -12L0 -10L3.4 -12ZM0 0L12 -3.4L10 0L12 3.4ZM0 0L3.4 12L0 10L-3.4 12ZM0 0L-12 3.4L-10 0L-12 -3.4Z"
    return o + g(path(m, WHITE), 41, 97)


@ct("65th Infantry Regiment (Borinqueneers)")
def borinqueneers(k):
    face(k, ((0, "#5f98d6"), (.5, "#8ab4dc"), (1, "#b4cce0")))
    k.add(sentry(k))
    head(k, "C", "#1c2464", box=False)
    number(k, 74, 288, "#1c2464", s=7.6, y=42, h=62)
    k.over(lab(149, 125, "65TH INFANTRY REGIMENT", 7, "#1c2464", 84), lab(149, 136, "BORINQUENEERS", 12, "#1c2464", 100))


plate("Disabled American Veterans", "R", lambda k: put(clubs.dav("#3c4432", "#f0ead0", "#c9d4dc", "#5a2430"), (-30, -30, 60, 60), 269, 76, w=53), "DISABLED  VETERAN", 130, "std", nums=(5, 236), fill="#33527e", holes="#2f4568", size=15.4, y=138.6, x=147.6)


def foot_shield(k):
    y, r, b = "#f0c62c", "#dc4020", "#23309a"
    d = "M248 39H295V88C295 94 278 95 271.5 99C265 95 248 94 248 88Z"
    body = rect(246, 37, 52, 64, "#f3ead0") + path("M262 39H295V80Z", b, stroke=y, sw=1.4) + path("M248 60L282 97H248Z", r, stroke=y, sw=1.4)
    body += "".join(g(path("M0 0C2 -3 6 -3 6 1C8 3 5 6 3 4C0 6 -2 3 0 0Z", "#e4c860"), x, yy) for x, yy in ((252, 46), (260, 54), (268, 62), (276, 70), (284, 78), (250, 54), (276, 80), (264, 70)))
    body += path("M280 47C276 44 273 46 272 49C276 49 278 52 281 54C284 52 286 49 290 49C289 46 286 44 282 47L281 44Z", "#e8d46c") + path("M255 86V79L259 82L262 77L265 82L269 79V86Z", "none", stroke=y, sw=1.6)
    return clip(k, body, d) + path(d, "none", stroke=y, sw=2.2) + lines(271, (("FIRST", 110, 12, 31), ("COMPANY", 120, 12, 52)), INK, SANS, "700")


plate("First Company Governor's Foot Guard", "R", foot_shield, "GOVERNORS FOOTGUARD", 161, "cream", nums=(11, 240), size=15.6, y=135.6, fill="#1a1c44")


def horse_shield(k):
    y, d = "#ecc21c", "#3a4a1c"
    o = path("M250 38H293V66C293 82 282 88 271.5 95C261 88 250 82 250 66Z", y, stroke="#4a4a12", sw=1.2) + path("M253 40.6H290V66C290 79 281 85 271.5 91C262 85 253 79 253 66Z", "none", stroke="#8a7a1c", sw=.7)
    o += path("M255 44H288V50H282V47H261V50H255Z", d) + g(path("M-9 5C-10 0 -8 -5 -3 -8L-2 -11L0 -8C5 -8 8 -5 9 0L10 4L7 5L4 3C3 7 5 9 6 11H-6C-4 8 -7 6 -9 5Z", d), 271, 62)
    o += "".join(path(f"M{x} 72L{x + dx} {yy}", "none", stroke=d, sw=1.1) + path(f"M{x + dx - 2} {yy - 2}h4l-2 4Z", d) for x, dx, yy in ((264, -5, 80), (268, -3, 86), (271.5, 0, 87), (275, 3, 86), (279, 5, 80))) + path("M254 60L262 64M289 60L281 64", "none", stroke=d, sw=2)
    return o + lab(271, 108.6, "1778", 14, "#33707c", 31, SANS)


plate("First Company Governor's Horse Guard", "R", horse_shield, "1CO GOV HORSE GUARD", 153, "pale", nums=(31, 243), holes="#eef6f8", fill="#14161c", size=15.4, y=137, x=150, hfill="#4a5478")

plate("Woman Veteran", "L", lambda k: draped(7, 46, 53, 40, 24, top=34, bottom=119), "Woman Veteran", 110, "cyan", "C", (69, 290), fill="#1c2158", fmt="run", holes=None, size=16, y=139.6, family=OLDSERIF, box=False, outline=False)


@ct("Gold Star Family")
def gold_star(k):
    face(k, "cyan")
    k.add(rect(0, 124, 300, 26, "#f7b52c"), star(29, 75, 26, "#1e2a66"), star(29, 75, 23, "#f7b52c"))
    head(k, "C", "#2458a4", outline=True, box=False)
    number(k, 65, 288, "#22306e", s=7)
    tag(k, "GOLD STAR FAMILY", 152, 17, y=142.6, fill="#22306e", family=SANS, weight="700")


plate("82nd Airborne Division Association", "R", lambda k: put(medals.jump_wings(), (-44, -19, 88, 50), 266, 74, w=52), "PARATROOPER", 91, "pale", nums=(13, 234), holes="#e4ecf0", fill="#1d1c4a", size=15, y=126)


def iwo(k):
    return put(ok_art.iwo("#9c4654", "#e6bfc6"), (0, 0, 64, 68), 259, 74, h=86)


plate("Iwo Jima Survivor", "R", iwo, "IWO JIMA SURVIVOR", 121, "violet", nums=(50, 211), fmt="one", fill="#1c1a30", size=15.4, y=135, x=148)


def korea(k):
    o = circle(271.5, 77.6, 26, WHITE, stroke=INK, sw=1) + circle(271.5, 77.6, 21.6, "#6fa8e2", stroke=INK, sw=1.8)
    o += path("M279 60C283 62 284 64 280 67C277 70 274 70 274 74C278 78 280 84 278 90C274 94 270 95 268 98C266 94 269 90 268 86C264 84 266 80 268 78C262 78 264 72 268 70C272 68 274 62 279 60Z", "#f6f2e6", stroke=INK, sw=.8) + path("M268 71L276 86", "none", stroke="#d23a3a", sw=1.4)
    return o + ins.arc_text("KOREAN WAR VETERANS", 22.6, 0, 3.4, RED, cx=271.5, cy=77.6, family=SANS, span=96) + ins.arc_text("ASSOCIATION", 22.8, 180, 3.4, RED, cx=271.5, cy=77.6, family=SANS, span=60, inside=True)


plate("Korean War Veterans Association", "R", korea, "KOREAN WAR VETERAN", 147, "cream", nums=(12, 241), fill="#1c1f66", size=15.4, y=136.6)


def laos(k):
    b = "#74b4e6"
    o = rect(242, 38, 51, 74, "#d09c1e", rx=6, stroke="#1c1650", sw=2.6)
    s = "M267 56C262 56 261 60 262 64C262 67 264 68 263 70C256 72 252 76 251 82C250 88 246 92 250 96C254 96 254 92 256 90V94L253 98C258 100 254 104 254 107H282C284 102 278 100 280 96C278 92 280 88 280 84C284 86 288 84 287 78L291 74L286 76L284 80L280 78C278 73 274 71 271 70C270 68 273 66 273 62C273 58 271 56 267 56Z"
    o += path(s, b, stroke="#1c1650", sw=1.1, join="round") + path("M246 50H252L254 47H259L260 50L264 48L260 51C258 53 250 53 246 50Z", b, stroke="#1c1650", sw=.7) + path("M281 41V46L276 50V51L281 49V53L279 55H284L282.6 53V49L288 51V50L283 46V41Z", b, stroke="#1c1650", sw=.7)
    return o


plate("Laos Veterans of America", "R", laos, "LAOS WAR VETERAN", 160, "grey", "S", (5, 238), fill="#1c1744", holes="#3f3f9a", family=SANS, size=17, y=142.6)
plate("Marine Corps League", "R", lambda k: circle(261, 74, 31, "#dd3320", stroke="#a87a1c", sw=1.2) + put(al_military.eagle_globe_anchor(), (30, 62, 406, 438), 261, 73, h=52), "MARINE CORPS LEAGUE", 146, "pale", nums=(50, 211), fmt="one", fill="#2f416a", holes="#2f416a", size=15, y=138, x=149)


def heart_medal(k):
    p, d = "#7a4a9c", "#c49a34"
    o = lab(270, 40.6, "PURPLE  HEART", 5.6, "#4a2a7a", 44)
    o += path("M248 44H293C293 62 288 76 276 80H266C254 76 248 62 248 44Z", p, stroke="#5a3280", sw=.6) + path("M250.6 44C250.6 60 256 74 266 78M291 44C291 60 286 74 276 78", "none", stroke="#f0e8f6", sw=2) + "".join(path(f"M{262 - i * 3} 78V56Q271 {44 - i * 2} {280 + i * 3} 56V78", "none", stroke="#9a70b8", sw=.8) for i in range(3))
    h = "M270 146C250 132 246 118 246 108C246 96 262 92 270 100C278 92 294 96 294 108C294 118 290 132 270 146Z"
    o += path("M262 84H278L280 96H260Z", d, stroke="#6a4a10", sw=.7) + path("M264 90Q270 84 276 90", "none", stroke="#6a4a10", sw=1) + path(h, d, stroke="#6a4a10", sw=.8) + g(path(h, p), 270 * .18, 118 * .18, .82)
    return o + path("M264 106C264 101 268 99 272 100C276 101 277 105 276 109L278 112L276 113C276 117 274 118 271 118L274 124C270 128 264 128 260 124C264 120 264 116 263 112Z", "#dcb95c", stroke="#6a4a10", sw=.6)


plate("Military Order of the Purple Heart", "R", heart_medal, "COMBAT  WOUNDED", 117, "std", nums=(8, 240), fill="#241c30", holes="#4a4ab0", size=15, y=139.6, x=151, hfill="#33406a")


def guard(word):
    def art(k):
        c = "#1a2356"
        o = put(ok_art.militia(c, "#dfe6f0"), (3, 2, 28, 59), 271, 86, h=76)
        o += "".join(path(f"M{x} {y}L{x - 5} {y + 12}M{x - 1} {y - 3}L{x - 5} {y + 3}L{x + 2} {y + 2}ZM{x - 7} {y + 14}L{x - 2} {y + 13}", c, stroke=c, sw=1.1) for x, y in ((256, 55), (290, 80)))
        return o + lab(268, 45.6, word, 8.6, c, 36 if word == "ACTIVE" else 42, "Rockwell,'Bodoni 72',Georgia,serif", "900") + lab(268, 133.4, "NGACT", 8.6, c, 32, "Rockwell,'Bodoni 72',Georgia,serif", "900")
    return art


plate("National Guard Association of Connecticut (Active)", "R", guard("ACTIVE"), "NATIONAL GUARD", 112, "std", nums=(7, 237), fill="#2a3a72", holes="#2a3450", size=15.6, y=139, x=148)
plate("National Guard Association of Connecticut (Retired)", "R", guard("RETIRED"), "NATIONAL GUARD", 112, "cream", nums=(8, 236), size=15.6, y=138, x=150)


def pearl_seal(k):
    c = "#33405e"
    o = circle(261, 70, 34, "none", stroke=c, sw=1.1) + circle(261, 70, 22, "none", stroke=c, sw=.7)
    o += ins.arc_text("PEARL  HARBOR  SURVIVORS", 24.6, 0, 6.8, c, cx=261, cy=70, family=SANS, span=196) + ins.arc_text("ASSOCIATION", 25.4, 180, 6.8, c, cx=261, cy=70, family=SANS, span=92, inside=True)
    b, e = "#c39a52", "#3a2a10"
    o += path("M240 47C248 49 256 53 262 59L270 57C272 53 279 52 283 57L286 60L281 60.6C280 64 277 67 273 70C274 76 271 81 266 83L259 86L249 80L257 76C248 74 240 66 238 58L243 60C240 56 239 51 240 47Z", b, stroke=e, sw=1.1, join="round")
    o += path("M244 51C250 56 256 60 262 64M243 58C250 63 256 66 262 69M247 66C252 69 257 71 262 72M270 58C268 62 268 66 270 69M255 80L262 78", "none", stroke=e, sw=.9) + circle(279, 57.4, .9, e)
    return o + path("M266 82L269 87M271 78L275 85M262 88C266 84 276 83 281 86C278 90 270 92 266 91Z", b, stroke=e, sw=1.1)


plate("Pearl Harbor 1941 Survivors", "R", pearl_seal, "PEARL  HARBOR  1941", 129, "std", nums=(46, 206), fmt="one", fill="#2f2c5c", holes="#2f3c70", size=15, y=139, x=149)


def second(k):
    d = "M239 39C249 34 289 34 299 39C299 62 292 82 270 97C247 82 239 62 239 39Z"
    d = "M241 39C252 34 283 34 294 39C294 62 286 82 267.5 95C249 82 241 62 241 39Z"
    o = path(d, "#a6c4d8", stroke=INK, sw=2.2) + path("M242 50H246V48H250V50H255V48H260V50H265V48H270V50H275V48H280V50H285V48H289V50H293V55H242Z", INK) + lab(267.5, 45.6, "2", 10, INK, 6, OLDSERIF)
    key = circle(-6, -8, 4, "none", stroke=INK, sw=1.4) + path("M-3 -5L9 9M5 9L9 5M2 6L5 3", "none", stroke=INK, sw=1.6)
    return o + g(key, 268, 70) + g(key, 267, 70, -1, 1) + lines(267.5, (("SECOND", 106, 8, 37), ("COMPANY", 114, 8, 42)), INK, OLDSERIF, "700")


plate("Second Company Governor's Foot Guard", "R", second, "GOVERNOR'S FOOT GUARD", 170, "grey", "S", (12, 237), fill="#241f4c", family=SERIF, size=12.6, y=139.6, x=149)


def troops(k):
    b = "#1f4c9c"
    d = "M5 40H57V89H5Z"
    body = rect(5, 40, 52, 50, WHITE) + "".join(path(f"M5 {40 + i * 11}C22 {34 + i * 11} 38 {48 + i * 11} 57 {40 + i * 11}V{46 + i * 11}C38 {54 + i * 11} 22 {40 + i * 11} 5 {46 + i * 11}Z", "#d8242e") for i in range(5)) + rect(5, 40, 24, 24, "#4a74bc") + "".join(star(9 + (i % 3) * 7, 45 + i // 3 * 8, 2.6, WHITE) for i in range(9))
    body += path("M5 90V80C8 72 14 70 19 69C16 64 16 58 19 54C24 48 34 50 37 55L39 58H36C36 62 36 66 33 69C40 71 43 76 44 90Z", b) + path("M38 90C38 82 42 79 45 78C42 74 44 68 49 68S56 74 53 78C57 80 58 84 58 90Z", b)
    return clip(k, body, d) + text(31, 94.4, "SupportOurTroops.org", 4.4, b, "400", fit=48)


plate("Support Our Troops", "L", troops, "Support Our Troops!", 162, "cyan", "C", (73, 280), holes=None, outline=True, fill="#1f4f9e", family="'Marker Felt','Segoe Print','Bradley Hand',cursive", style="italic", size=19, y=132, x=147, box=False, hfill="#2f68a8")


def dolphins(k):
    o = ny.oval(263, 73, 33, 22, "#bf8a24", stroke=INK, sw=1.2) + path("M240 64L243 57C256 50 270 50 283 57L286 64C272 58 254 58 240 64ZM240 83L243 90C256 96 270 96 283 90L286 83C272 88 254 88 240 83Z", "#d0a03c", stroke=INK, sw=.8)
    o += ins.arc_text("UNITED STATES", 44, 0, 5.4, INK, cx=263, cy=105, span=50, family=SANS, weight="800") + ins.arc_text("SUBMARINE VETERANS", 44.6, 180, 5, INK, cx=263, cy=43, span=58, family=SANS, weight="800", inside=True)
    return o + put(medals.dolphins(), (-31, -10, 62, 19), 263, 73, w=52)


plate("U.S. Submarine Veterans", "R", dolphins, "SILENT SERVICE", 137, "std", "S", (5, 232), fill="#2a2050", family=SANS, size=16.4, y=142, x=149, hfill="#22305e")

# ------------------------------------------------------------------ clubs and hobbies


@ct("Amateur Radio")
def radio(k):
    face(k, "pale")
    k.add(rect(2, 2, 296, 146, "none", rx=9, stroke="#22284e", sw=1.8))
    head(k, "S", "#33456e", box=False, holes="#4a4690")
    import dies
    call = "K1" + dies.letters(k.slug, 2)
    for dx, c in ((-.9, WHITE), (0, "#2a2252")):
        o = dies.fit(call[0] + dies.letters(k.slug + "/a", 1), 54, 112, 43, 66, 8.6, c, .84) + dies.fit("1", 128, 150, 43, 66, 8.6, c, .84) + dies.fit(call[2:], 187, 246, 43, 66, 8.6, c, .84) + path("M168 43L163 72H169L166 109L176 66H170L174 43Z", c)
        k.over(g(o, dx, dx, opacity=.75) if dx else o)
    tag(k, "Constitution State", 152, 19, fill="#2c3a5e", family=BOOK, weight="400", x=151, y=139.6)


def sloop(k):
    o = circle(270, 88, 20.6, "#ea7a48") + path("M249 104H292L288 114H254Z", "#3f78bc", stroke="#23407a", sw=.8) + path("M253 114H288L285 124H257Z", "#e06a40") + path("M258 116h6v6h-6ZM268 115h6v8h-6ZM278 116h5v6h-5Z", "#f6ece4")
    return o + line(265, 30, 265, 106, "#22284e", 1.2) + path("M264 34C262 60 256 86 249 102L264 100Z", "#f6f4fa", stroke="#33386e", sw=.8) + path("M266 34C274 60 278 84 280 100L266 102Z", "#e4e2f2", stroke="#33386e", sw=.8) + path("M259 74L264 76M257 80L264 82M256 86L264 88", "none", stroke="#3f78bc", sw=2)


plate("Candlewood Lake Authority", "R", sloop, "PRESERVE CANDLEWOOD", 160, "violet", nums=(7, 239), fill="#12121e", size=15.6, y=134.6)


def horse_card(k):
    """A yellow club card with a plain red sports car."""
    o = rect(243, 41, 51, 70, "#f3dede", rx=4, stroke="#d8262c", sw=2.2) + rect(247, 45, 43, 62, "#f2ca1c", stroke="#e8a0a0", sw=.8)
    o += lab(268.5, 55, "FERRARI", 7.4, INK, 27, "Bodoni MT,'Bodoni 72',Georgia,serif", "700") + lab(268.5, 59.4, "CLUB OF AMERICA", 3.4, INK, 27)
    o += path("M250 87C250 82 254 80 260 79L266 73C268 71.6 277 71.6 279 73L283 79C286 80 288 82 287.6 87Z", "#c81e24", stroke=INK, sw=.9, join="round") + path("M262.6 79L267.4 74.4H271.6V79ZM273.4 74.4H277.6L280.4 79H273.4Z", "#dfe8ec", stroke=INK, sw=.6)
    return o + "".join(circle(x, 87, 4, INK) + circle(x, 87, 1.8, "#d8dce0") for x in (258, 280)) + lab(268.5, 104, "NEW ENGLAND REGION", 3.4, INK, 32)


plate("Ferrari Club of America", "R", horse_card, "FERRARI CLUB OF NE", 158, "std", "S", (8, 236), fill="#2a2450", holes="#4a4ab4", family=OLDSERIF, size=17, y=142, x=149, hfill="#33405e")


def flying_boat(k):
    d = "#2c3238"
    body = path("M-30 -3C-26 -7 -14 -8 0 -8H20L33 -17L35 -9L28 -2C20 5 4 9 -10 8C-20 8 -28 3 -30 -3Z", "#8d979f", stroke=d, sw=1, join="round") + path("M-24 4C-14 9 6 8 22 1", "none", stroke=d, sw=.8) + path("M-25 -4L-20 -7L-14 -7.4V-3.4Z", d)
    wing = path("M-20 -13L36 -19L36.6 -15L-19 -8Z", "#6f7a83", stroke=d, sw=1, join="round") + "".join(ellipse(x, -13 - (x + 10) * .1, 5, 3, "#c4ccd2") + circle(x - 5, -13 - (x + 10) * .1, 2.4, d) + line(x - 5.4, -19 - (x + 10) * .1, x - 5.4, -7 - (x + 10) * .1, d, .7) for x in (-10, 0, 14, 24))
    o = g(body + path("M2 -8V-13M10 -8V-14", "none", stroke=d, sw=2.4) + wing, 264, 56, .84, rotate=-14)
    o += blob(((233, 81), (238, 74), (248, 74), (254, 68), (264, 70), (270, 66), (280, 70), (290, 72), (297, 80), (297, 83), (233, 84)), "#e8eef2", stroke=d, sw=.9) + path("M242 80Q250 74 256 80M262 78Q272 70 280 79", "none", stroke=d, sw=.7)
    return o + lines(266, (("SIKORSKY", 96, 8.6, 41), ("VS-44A", 105, 8.6, 29)), "#28323c")


plate("New England Air Museum", "R", flying_boat, "NEW ENGLAND AIR MUSEUM", 182, "pale", nums=(5, 226), fmt="run", fill="#262350", holes="#2f4a78", size=16.4, y=135.6, x=148)


def laurel(k):
    o = path("M271 86V106M271 92L262 84M271 92L282 84", "none", stroke="#2f5a34", sw=1.6) + "".join(path(d, "#3f7a40", stroke="#1f3f24", sw=.6) for d in ("M248 70L240 64L250 62Z", "M284 90C292 88 296 94 294 100C288 98 284 96 284 90ZM250 90L242 84L254 84Z"))
    pts = ((254, 66), (264, 60), (275, 58), (286, 62), (292, 71), (288, 81), (276, 84), (264, 82), (254, 77), (270, 71), (281, 72))
    for x, y in pts:
        o += "".join(circle(x + 4 * math.cos(math.radians(a)), y + 4 * math.sin(math.radians(a)), 3.4, "#eec0d2", stroke="#8a4a66", sw=.5) for a in range(0, 360, 72)) + circle(x, y, 3.4, "#f4d4e0") + circle(x, y, 1.2, "#b8486c")
    return lines(271, (("THE FEDERATED", 41, 6.6, 52),), "#2a2a3a", SANS, "700") + o + lines(271, (("GARDEN", 107, 12, 52), ("CLUBS", 119, 12, 40), ("CONNECTICUT", 130, 8.4, 52)), "#2a2438") + text(291, 118, "of", 7, "#2a2438", "400", OLDSERIF, style="italic")


plate("Federated Garden Clubs of Connecticut", "R", laurel, "PROTECT WILDFLOWERS", 156, "std", nums=(9, 239), fill="#241c40", holes="#4a4ab4", size=15.4, y=137.6, x=150)


def fire_rescue(k):
    r, w = "#dc3a24", "#fbe8e0"
    arm = "M-12 -8C-15 -20 -20 -27 -26 -31C-14 -36 14 -36 26 -31C20 -27 15 -20 12 -8Z"
    arms = "".join(g(path(arm, r), 0, 0, 1, rotate=a) for a in (0, 90, 180, 270))
    line_ = "".join(g(path("M-12 -10C-14 -19 -17 -25 -21 -29C-10 -32.4 10 -32.4 21 -29C17 -25 14 -19 12 -10", "none", stroke=w, sw=1), 0, 0, 1, rotate=a) for a in (0, 90, 180, 270))
    o = arms + line_ + circle(0, 0, 17, r) + circle(0, 0, 15, "none", stroke=w, sw=1.2) + lab(0, -22, "FIRE", 7.6, w, 17, WIDE, "900") + lab(0, 27.6, "RESCUE", 7, w, 26, WIDE, "900")
    o += g(path("M-8 3C-8 -5 -5 -8 0 -9C5 -8 8 -5 8 3L11 5H-11Z", w) + path("M-3 2V-5H3V2Z", r) + path("M-10 10L10 -12M10 10L-10 -12", "none", stroke=w, sw=1.4), 0, 1) + path("M-28 -7V7M-24 -7V7M-28 -4H-24M-28 0H-24M-28 4H-24", "none", stroke=w, sw=1) + path("M24 6L29 -6M26 6L31 -4", "none", stroke=w, sw=1)
    return g(o, 260, 74.6, 1.02)


plate("Firefighters of Connecticut", "R", fire_rescue, "FIREFIGHTER", 86, "std", nums=(52, 213), fmt="one", fill="#2e2c34", holes="#4a4ab4", size=16.4, y=140, x=150, hfill="#33456e")
def fop(k):
    y, d = "#d8a83c", "#2a2418"
    o = star(272, 74, 28, y, .46, stroke=d, sw=1.4) + "".join(path(f"M272 74L{272 + 26 * math.cos(math.radians(a)):.1f} {74 + 26 * math.sin(math.radians(a)):.1f}", "none", stroke="#8a6418", sw=.7) for a in range(-90, 270, 72))
    o += circle(272, 74, 12.6, d) + circle(272, 74, 9, y, stroke="#f0d48a", sw=.8) + path("M267 78V71H269V73H271V71H273V73H275V71H277V78Z", d) + ins.arc_text("GRAND LODGE", 9.6, 0, 2.6, y, cx=272, cy=74, family=SANS, span=150)
    return o + "".join(lab(x, yy, c, 6, d, 4) for x, yy, c in ((272, 58, "F"), (290, 72, "O"), (283, 92, "P"), (261, 92, "*"), (254, 72, "*")))


plate("Fraternal Order of Police", "R", lambda k: fop(k), "CONNECTICUT FOP", 132, "grey", "S", (12, 237), fill="#1c1a3c", family=SANS, size=15, y=140, x=151)


def lifesaver(k):
    o = shape(CT, 272, 78, 52, "#f2f2f4", stroke="#2b3466", sw=3) + lab(265, 72, "Connecticut", 7, "#2b3466", 30, OLDSERIF) + lines(265, (("OPERATION", 80, 8, 38), ("LIFESAVER", 87.4, 8, 32)), "#d8303c", WIDE, "900")
    return o + path("M284 72V88H288V72H292V69H280V72Z", "#2b3466") + path("M281 57L289 65M289 57L281 65", "none", stroke="#2b3466", sw=1.6) + circle(283, 67.4, 1.4, RED) + circle(288, 67.4, 1.4, RED)


plate("Operation Lifesaver", "R", lifesaver, "OPERATION LIFESAVER", 152, "std", nums=(10, 240), fill="#241f4c", size=15.6, y=140, x=151)


def commissioner(k):
    d = "M269 39C273 44 279 45 285 43L292 52C288 58 290 66 293 73C294 86 290 104 269 117C248 104 244 86 245 73C248 66 250 58 246 52L253 43C259 45 265 44 269 39Z"
    o = path(d, "#f0de86", stroke="#1f2a5a", sw=1.4) + lines(269, (("POLICE", 58, 12, 33), ("COMMISSIONER", 101.6, 7.6, 42), ("ASSOC - CONN.", 108, 5, 27)), "#1c2242")
    v = circle(0, 0, 1.4, "#8a3a7a")
    s = path("M-9 -10C-4 -12 4 -12 9 -10C10 0 7 7 0 11C-7 7 -10 0 -9 -10Z", "#f6f6f0", stroke="#1f2a5a", sw=1.1) + "".join(path(f"M{x} {y + 4}V{y - 3}M{x - 2.4} {y - 1}Q{x} {y - 4} {x + 2.4} {y - 1}", "none", stroke="#3f7a44", sw=.9) + g(v, x, y) for x, y in ((-4, -4), (4, -4), (0, 3)))
    return o + g(s, 269, 76) + path("M254 90Q269 84 284 90L281 93L284 96Q269 90 254 96L257 93Z", "#f6f6f0", stroke="#1f2a5a", sw=.8)


plate("Police Commissioners Association of Connecticut", "R", commissioner, "POLICE COMMISSIONER", 149, "cream", nums=(12, 239), size=15.6, y=135, x=149.6, fill="#1a2046", hfill="#1f2c5c")


def iaff(k):
    g_, r = "#c8a23c", "#d8302a"
    arm = "M-9 -9C-10 -18 -14 -23 -18 -26C-8 -31 8 -31 18 -26C14 -23 10 -18 9 -9Z"
    o = "".join(g(path(arm, g_, stroke="#7a2a1c", sw=1.2), 0, 0, 1, rotate=a) for a in (0, 90, 180, 270)) + circle(0, 0, 17, r, stroke="#7a2a1c", sw=1) + circle(0, 0, 10, WHITE) + lab(0, 6, "F", 17, r, 10, "Rockwell,Georgia,serif", "900")
    o += lab(0, -19, "A", 9, INK, 7) + lab(-23, 3.4, "I", 9, INK, 3) + lab(23, 3.4, "F", 9, INK, 6) + lab(0, 22.4, "AFL-CIO", 4.6, INK, 15) + lab(0, 27.4, "CLC", 4.6, INK, 9)
    return g(o, 270, 72, .93)


plate("Uniformed Professional Firefighters Association", "R", iaff, "AMERICA'S BRAVEST", 163, "teal", "S", (12, 237), fill="#2c241c", hfill="#1f3a5a", family=WIDE, weight="900", size=11.6, y=141, x=151)

# ------------------------------------------------------------------ causes


def nurses(k):
    r = "#dc3a28"
    o = rect(12, 35, 47, 88, r) + lab(35.5, 45, "NURSES CARE", 6.6, WHITE, 42)
    o += path("M35 80C26 72 23 66 24 60C25 54 32 54 35 59C39 54 45 55 45 61C45 67 42 73 35 80Z", "none", stroke=WHITE, sw=2.6, join="round")
    o += path("M22 60C18 68 18 78 20 86L24 98L27 95L25 86L31 98L34 95L29 84L35 92L37 88L31 78C26 74 22 68 24 62ZM36 56C38 50 42 50 46 52L49 46L51 47L50 53C50 62 48 70 42 76L40 72C44 68 46 62 45 58C42 54 40 56 37 59Z", WHITE)
    return o + path("M59 123V110C56 104 48 104 46 108C38 110 32 108 25 104C28 112 34 117 42 118L40 123Z", WHITE) + rect(49, 101, 4, 5, WHITE) + path("M22 103C20 101 21 99 23 97C24 99 24 102 22 103Z", WHITE)


plate("Celebrate Nursing", "L", nurses, "Celebrate Nursing", 158, "bright", "S", (62, 293), holes="#33456e", outline=False, family=BOOK, weight="400", size=19, y=143, x=151, fill="#24375e")


def kids(k):
    y, b = "#f2cc1c", "#3a2618"
    o = circle(264, 66, 26.6, y)
    curls = lambda pts: "".join(circle(x, yy, 3.6, b) for x, yy in pts)  # noqa: E731
    o += curls(((243, 56), (246, 50), (252, 47), (258, 46), (264, 48), (268, 53))) + ellipse(255, 64, 10, 13, y) + path("M245 58C250 50 262 50 266 58", "none", stroke=b, sw=1.6) + path("M265 60C270 50 288 52 289 66L292 82L286 78C288 70 284 64 280 62C274 64 270 66 268 70L267 80L263 78Z", b) + ellipse(277, 70, 9.6, 11, y, rotate=-10)
    o += "".join(circle(x, yy, 1.3, b) for x, yy in ((251, 62), (259, 61), (273, 68), (281, 67))) + path("M249 70Q255 76 262 69M271 75Q277 81 284 73M255 64V67M277 70V73", "none", stroke=b, sw=1.3, cap="round")
    o += path("M276 57L268 50L269 60ZM276 57L286 52L283 62Z", "#dc2c2c", stroke="#7a1414", sw=.7) + circle(276, 57, 2, "#dc2c2c")
    f = "'Chalkboard SE','Comic Sans MS','Marker Felt',cursive"
    return o + lab(264, 106, "Choose", 17, "#d8262c", 52, f, "400") + lab(264, 121.6, "life", 17, "#d8262c", 30, f, "400")


plate("Children First Foundation", "R", kids, "FUND-ADOPTION.ORG", 168, "std", "S", (11, 236), fill="#241f48", holes="#4a4ab4", family=WIDE, weight="900", size=13, y=139.6, x=149, hfill="#33456e")


def panel(k):
    o = rect(8, 21, 40, 91, "#58bfe4", stroke=WHITE, sw=2) + rect(8.6, 21.6, 39, 90, "none", stroke="#33405e", sw=.6)
    o += star(18, 36, 6.6, "#f4dc3c", rot=-100, stroke="#33405e", sw=.6) + star(38, 48, 6.6, "#f4dc3c", rot=-80, stroke="#33405e", sw=.6)
    o += "".join(path(f"M{x} {y}c2 -2 4 0 3 2c-2 3 -6 1 -6 -2c0 -5 7 -6 9 -1", "none", stroke="#2f5a9c", sw=.9) for x, y in ((30, 32), (40, 32), (24, 50), (38, 96), (14, 66)))
    o += "".join(circle(x, y, 7, "#d8262c", stroke="#5a1010", sw=.7) + circle(x, y, 3, "#2a2a6e") for x, y in ((34, 62), (41, 74), (15, 80), (26, 92)))
    return o + path("M19 72C24 66 30 70 29 76L34 102L28 104L24 84Z", "#e8dc3c", stroke="#5a5a14", sw=.8) + path("M20 82C28 78 38 76 46 80L45 84C36 82 28 84 22 88Z", "#e8dc3c", stroke="#5a5a14", sw=.8) + circle(24, 72, 5.4, "#9cd84c", stroke="#3a6a1c", sw=.8) + path("M20 66L16 60M24 65L24 59", "none", stroke="#33405e", sw=.8) + circle(22.6, 71, .8, INK) + circle(26, 71, .8, INK)


def panda():
    b, w = "#6f7488", "#f4f5f8"
    o = circle(-7, -13, 3.4, b) + circle(7, -13, 3.4, b) + blob(((-9, -2), (9, -2), (12, 10), (8, 17), (-8, 17), (-12, 10)), b, stroke="#4a4f62", sw=.7) + path("M-5 -1H5L0 9Z", w) + ellipse(0, -8, 9, 8, w, None)
    return o + "".join(ellipse(x, -8, 2.4, 3.2, "#3f4456", rotate=r) for x, r in ((-4, 20), (4, -20))) + ellipse(0, -4, 1.6, 1.1, "#3f4456") + ellipse(-7, 15, 5, 4, b) + ellipse(7, 15, 5, 4, b)


plate("Cure Kids Cancer", "L", lambda k: panel(k) + g(panda(), 268, 130, .92), "Cure Kids Cancer", 151, "std", nums=(62, 295), fill="#2a2660", holes="#4040b0", family=OLDSERIF, size=19, y=142.6, x=150)


def blue_ribbon(k):
    c, d = "#1f8ccc", "#166a9c"
    return path("M22 32C13 34 8 44 12 56C18 72 38 86 54 96L60 82C44 74 26 60 22 46C21 42 22 38 24 38Z", c, stroke=d, sw=.7) + path("M22 32C34 32 36 44 33 58C30 80 28 100 26 122L14 115C18 94 26 70 26 50C26 42 25 38 22 38C18 40 18 48 19 52L12 54C8 40 14 32 22 32Z", c, stroke=d, sw=.7) + path("M26 66L34 70L32 78L24 74Z", d, opacity=.5)


plate("Cure Prostate Cancer", "L", blue_ribbon, "Cure Prostate Cancer", 167, ((0, "#2f9fd4"), (.3, "#78c0dc"), (.6, "#c0dde4"), (1, "#dfe6e6")), "S", (63, 290), holes="#22305a", outline=False, family=OLDSERIF, size=18, y=136, x=152, fill="#1c3c74")


def shepherd(k):
    d, m, w = "#26221f", "#8b857e", "#ebe8e4"
    o = path("M231 70C231 67 236 64 246 61C248 57 250 55 252 53L252 37L261 48L264 50L271 36L274 54C278 62 279 72 281 82C284 92 290 100 293 107H246C250 100 250 94 246 86L237 85C232 84 230 80 231 76Z", w, stroke=d, sw=1.1, join="round")
    o += path("M231 70C232 67 238 64 246 61C248 57 250 55 252 53L258 54C258 62 254 68 248 72L238 76L231 75Z", m) + path("M231 70C231 67 234 66 237 66C238 69 237 73 235 74.6L231 74Z", d) + path("M264 50L271 36L274 54C278 62 279 72 281 82C284 92 290 100 293 107H284C278 98 274 86 272 74C268 66 264 58 262 54Z", "#4a443e")
    o += path("M253.4 41L259 48.6L255 54ZM270 41L271.6 54L266.6 52Z", d) + path("M236 79Q244 80 250 74", "none", stroke=d, sw=1.5) + path("M248 63.6L254 62L252.6 66Z", d)
    return o + "".join(path(f"M{x} {y}l1.6 6l2.4 -5l1 7", "none", stroke=c, sw=1.1) for x, y, c in ((251, 82, m), (257, 76, d), (262, 84, m), (255, 92, d), (264, 94, d), (252, 100, m), (270, 92, m), (272, 100, d), (262, 102, m), (264, 72, d)))


plate("Fidelco Guide Dog Foundation", "R", shepherd, "FIDELCO GUIDE DOG", 130, ((0, "#5a9ac8"), (.3, "#97bfdc"), (.62, "#ccd6de"), (1, "#c9c5c2")), nums=(6, 236), fill="#26396a", holes="#2c3e64", size=15.6, y=139, x=148)
plate("Lions Eye Research Foundation", "R", lambda k: put(clubs.lions("#d8a83c", "#4a2f7e"), (-34, -28, 68, 56), 270, 72, w=52), "MD23 LIONS WE SERVE", 143, "pale", nums=(9, 239), fill="#262436", holes="#4a4ab4", size=15.4, y=136, x=151)


def pizza(k):
    o = path("M247 47Q267 38 283 47L266 95Z", "#a8481c", stroke="#5a1c10", sw=1.2) + path("M246 46Q265 37 284 46L281 52Q265 45 248 52Z", "#7a2a16") + path("M250 53Q265 47 280 53L266 90Z", "#ea6a24")
    o += "".join(circle(x, y, r, "#d02a1c", stroke="#a01c14", sw=.5) for x, y, r in ((259, 58, 4.4), (272, 56, 4.4), (269, 67, 4.4), (265, 78, 3.6)))
    return o + circle(249, 106, 4, "none", stroke="#1c2a5a", sw=1.6) + lab(255, 101.6, "Supporting", 4.4, "#1c2a5a", 19, anchor="start") + lab(255, 107, "Connecticut", 6, "#1c2a5a", 29, anchor="start") + lab(255, 112, "Foodshare", 6, "#1c2a5a", 25, anchor="start")


plate("Pizza State", "R", pizza, "THE PIZZA STATE", 132, ((0, "#1f88cc"), (.4, "#3fa0d8"), (.75, "#8cc4dc"), (1, "#c4dce4")), nums=(7, 235), fmt="run", holes=None, size=22, y=145, x=149, fill="#1a1450", box=False)

# ------------------------------------------------------------------ communities


def schooner(k):
    h, s, e = "#5a3a2a", "#b8705c", "#3a2a2a"
    o = path("M2 93C14 98 40 100 58 92L55 100C40 103 18 104 8 98Z", h, stroke=e, sw=.6) + path("M24 96V58M44 95V54M2 93L24 62M24 58L44 56L56 92", "none", stroke=e, sw=.9)
    o += "".join(path(d, s, stroke=e, sw=.6) for d in ("M22 66L6 92H18Z", "M26 64L42 70L41 91H27Z", "M46 68L56 72L57 90H47Z", "M18 60L34 62L32 68L20 66Z", "M38 56L52 58L50 66L40 64Z", "M14 76L20 72L18 92H10Z"))
    return o + path("M4 101Q18 98 30 102T58 100M12 105Q28 102 44 105", "none", stroke="#3f8ab8", sw=1.4)


plate("Amistad", "L", schooner, "HOME OF THE AMISTAD", 149, "pale", nums=(60, 295), fill="#241f50", holes="#2f3f7a", size=15.4, y=140, x=150.6)


def elk(k):
    n = "#2a2660"
    o = circle(265, 73, 28.6, n) + circle(265, 68, 21, "#e4def2") + "".join(circle(265 + 18 * math.cos(math.radians(a)), 68 + 18 * math.sin(math.radians(a)), .8, "#c03a5a") for a in range(0, 360, 30))
    o += path("M262 96C258 86 256 82 257 76L252 72L258 71C261 67 269 67 272 71L278 72L273 76C274 82 272 86 268 96Z", "#8a5a3c", stroke="#3a2214", sw=.8) + "".join(path(d, "none", stroke="#6a4a34", sw=1.8, cap="round") for d in ("M259 71C252 64 246 58 248 48M250 60L244 58M248 53L243 49M254 66L254 58", "M271 71C278 64 284 58 282 48M280 60L286 58M282 53L287 49M276 66L276 58")) + star(265, 46, 3.6, "#c03a5a")
    return o + "".join(lab(x, y, c, 8, WHITE, 5.4) for x, y, c in ((241, 82, "B"), (251, 95, "P"), (279, 95, "O"), (289, 82, "E"))) + circle(261, 77, .8, INK) + circle(269, 77, .8, INK)


plate("Benevolent & Protective Order of Elks", "R", elk, "B.P.O.E. LODGE # 771", 134, "violet", nums=(4, 237), fill="#241f58", size=15.6, y=137, x=144)


def knight_bike(k):
    n = "#22305a"
    o = path("M244 52C254 51 263 49 270 45C277 49 286 51 297 52C298 78 292 98 270 111C249 98 243 78 244 52Z", WHITE, stroke=n, sw=2.2) + path("M272 49L295 55L295 72L282 92L256 100L248 88Z", "#bcd4ee", opacity=.6)
    w, y = "#e6eef8", "#d8b02c"
    o += circle(255, 74, 6.4, w, stroke=n, sw=2) + circle(280, 94, 8, w, stroke=y, sw=2.6) + circle(280, 94, 9.6, "none", stroke=n, sw=.8) + circle(280, 94, 2, n)
    o += path("M254 70L262 62L272 74L280 92M262 62L258 74L272 80", "none", stroke=n, sw=2.6, join="round") + path("M258 68L266 66L276 80L270 84L260 78Z", w, stroke=n, sw=1.1) + path("M274 72L282 68", "none", stroke=n, sw=1.8)
    o += path("M262 66C262 60 266 57 271 58L275 66L281 69L279 72L272 70L268 72L274 78L270 81L262 74Z", w, stroke=n, sw=1.1, join="round") + path("M269 48H278V57C275 59 272 59 269 57Z", w, stroke=n, sw=1.2) + rect(272, 51.6, 6.4, 1.8, n) + path("M271 48C268 44 262 44 260 47C264 47 267 49 269 51Z", "#8fb4e0", stroke=n, sw=.7)
    return o


plate("Blue Knights International", "R", knight_bike, "BLUE KNIGHTS", 92, "std", nums=(5, 236), fill="#262a5a", holes="#2f3f7a", size=15.6, y=138.6, x=148)
plate("Knights of Columbus", "R", lambda k: put(clubs.knights_of_columbus("#e2a72c", "#1c3a80", "#d8863c"), (-31, -31, 62, 62), 270, 76, w=53), "KNIGHTS OF COLUMBUS", 154, "std", nums=(5, 238), fill="#1f264e", size=15.6, y=137.6, x=148)
plate("Grand Lodge of Connecticut", "R", lambda k: put(clubs.freemason("#262c3c"), (-30, -30, 60, 61), 272, 76, h=62), "MASONIC FRATERNITY", 145, "std", nums=(8, 239), fill="#262636", holes="#4a4ab4", size=15.6, y=142, x=150)


def whale_team(k):
    """A spouting whale over the club's name; not the team's mark."""
    n, gr, w = "#1c2a6e", "#1f8a5a", "#f2f6f6"
    whale = path("M8 72C8 58 20 52 32 54C42 56 45 66 50 66C54 66 55 62 54 58C50 57 48 53 48 50C52 50 55 52 56.6 55C58 52 61 50 65 50C65 54 63 57 59 58.4C60 70 54 82 40 84H24C14 84 8 80 8 72Z", gr, stroke=w, sw=1.4, join="round")
    whale += path("M9 76C16 80 28 80 34 76M12 80C18 83 26 83 32 80", "none", stroke=w, sw=1) + circle(18, 67, 1.8, w) + path("M26 51V45M26 45C24 40 19 41 19 45M26 45C28 40 33 41 33 45", "none", stroke=n, sw=2)
    return whale + lines(36, (("HARTFORD", 95, 9, 50), ("WHALERS", 104, 9, 50)), n, WIDE, "900")


plate("Hartford Whalers", "L", whale_team, "HARTFORD WHALERS", 178, ((0, "#1f90d4"), (.35, "#4fa6d8"), (.65, "#a4c8dc"), (.8, "#d3dde2"), (1, "#dce2e5")), "S", (76, 273), fmt="run", holes=None, outline=False, box=False, family=WIDE, weight="900", size=15, y=131, x=157, fill="#1c1f70", hfill="#1f3a8c")


def gauge(k):
    r = "#e0563c"
    o = circle(271, 73, 26.4, "#f3cfc6", stroke=r, sw=1.2) + circle(271, 73, 20, INK) + circle(271, 73, 14.4, "#f6dcd4", stroke=r, sw=1) + "".join(line(271 + 13 * math.cos(math.radians(a)), 73 + 13 * math.sin(math.radians(a)), 271 + 10 * math.cos(math.radians(a)), 73 + 10 * math.sin(math.radians(a)), r, .9) for a in range(135, 406, 18))
    o += path("M261 79L281 66", "none", stroke=r, sw=1.8) + circle(271, 73, 1.8, r) + ins.arc_text("INTERNATIONAL UNION OF OPERATING ENGINEERS", 21.2, 0, 4.4, r, cx=271, cy=73, family=SANS, span=330)
    return o + ins.arc_text("ORGANIZED DEC. 7, 1896", 15.6, 0, 3.4, WHITE, cx=271, cy=73, family=SANS, span=170) + ins.arc_text("LABOR OMNIA VINCIT", 15.6, 180, 3.4, WHITE, cx=271, cy=73, family=SANS, span=130, inside=True)


plate("IUOE Local 478", "R", gauge, "IUOE LOCAL 478", 112, "grey", "S", (11, 238), fill="#241f4e", holes="#3f3f9c", size=16, y=142, x=153)


def rings(k):
    """USA over a plain torch between two laurel curves."""
    flame = path("M41 86C32 84 34 78 40 74C40 78 44 78 46 75C50 80 48 85 41 86Z", "#e8702c")
    cup = path("M35 89H47L43 108H39Z", "#b08a2c", stroke="#5a4414", sw=.8) + path("M33 86H49V90H33Z", "#d8b44c", stroke="#5a4414", sw=.8)
    bay = "".join(path(f"M{41 + f * 13} 84C{41 + f * 24} 90 {41 + f * 22} 104 {41 + f * 8} 108", "none", stroke=c, sw=2.4) for f, c in ((-1, "#2f5a9c"), (1, "#2f7a4c")))
    return lab(41, 71, "USA", 28, "#a8323c", 55, "Rockwell,'Arial Black',serif", "900") + flame + cup + bay


plate("Olympic Spirit", "L", rings, "GO TEAM USA", 97, "blue", nums=(80, 290), holes=None, fill="#33456e", size=18, y=139.6, x=146, box=False)


def clown(k):
    r = "#d02c30"
    o = circle(271, 74, 26, r)
    o += blob(((250, 66), (258, 52), (272, 48), (286, 56), (290, 70), (284, 88), (274, 98), (262, 94), (252, 82)), "#f6e8e6", stroke=r, sw=1) + "".join(circle(x, y, 5, "#f3dcd8", stroke=r, sw=.8) for x, y in ((248, 70), (251, 78), (246, 77), (291, 62), (295, 68), (290, 70)))
    o += path("M255 50C256 44 262 42 268 42L276 44L278 50C270 47 262 48 255 50Z", "#f6e8e6", stroke=r, sw=1) + path("M251 52C260 46 274 46 282 52L281 54C272 49 262 49 252 55Z", r) + circle(275, 74, 4.8, r) + circle(273.6, 72.4, 1.2, WHITE) + path("M260 66L266 63M280 65L286 66M262 66Q264 69 267 67M281 68Q283 70 286 69", "none", stroke=r, sw=1.2)
    return o + path("M262 82C268 90 280 90 285 80C284 92 278 96 273 95C267 94 263 89 262 82Z", r) + path("M265 86C270 91 279 90 283 84", "none", stroke="#f6e8e6", sw=1.6)


plate("P.T. Barnum Foundation", "R", clown, "THE BARNUM FESTIVAL", 148, "teal", nums=(6, 238), fill="#101016", holes="#2f4a78", size=15.6, y=139, x=149.6)


@ct("Red Sox Foundation")
def sox(k):
    b = "#1c2fe8"
    k.face = k.lin([(0, "#4fd8fa"), (.22, "#86e6fc"), (.5, "#e6fafe"), (.62, WHITE), (1, WHITE)])
    head(k, "C", b, outline=True, box=False)
    k.over(lab(148, 91, k.number(4).replace("0", "7"), 66, b, 146, SANS, "700"), g(baseball("#e8241c"), 264, 74, 1.2))
    tag(k, "RED SOX FOUNDATION", 142, 17, y=126, x=152, fill=b)


def crest(k):
    y, n = "#d8b43c", "#1c2450"
    o = rect(247, 41, 49, 69, INK, rx=24, stroke=y, sw=2.4) + rect(254.6, 49, 34, 53, "#f3efdf", rx=17, stroke=y, sw=.8)
    o += path("M271.5 52V98", "none", stroke="#c8862c", sw=2) + path("M264 56V64Q271.5 70 279 64V56M262 58L264 54L266 58M269.6 54L271.5 50L273.4 54M277 58L279 54L281 58", "none", stroke="#c8862c", sw=1.8) + path("M258 66C262 70 266 70 268 74M285 66C281 70 277 70 275 74", "none", stroke="#3f8a44", sw=2.2)
    o += path("M263 74H280V82C280 88 276 90 271.5 92C267 90 263 88 263 82Z", n, stroke=y, sw=.8) + star(271.5, 82, 5, y) + path("M259 90Q271.5 98 284 90L283 94Q271.5 102 260 94Z", n)
    return o + ins.arc_text("USS CONNECTICUT", 18.6, 0, 5.4, y, cx=271.5, cy=65.6, family=SANS, span=170) + ins.arc_text("SSN 22", 18.8, 180, 5.4, y, cx=271.5, cy=85.6, family=SANS, span=76, inside=True)


plate("USS Connecticut Commissioning Committee", "R", crest, "USS CONNECTICUT", 118, "cream", nums=(11, 237), size=15.6, y=135, x=152, fill="#161a38")
