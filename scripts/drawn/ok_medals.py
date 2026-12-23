"""Oklahoma medal, campaign, Gold Star and National Guard plates."""

import math

import insignia as ins
import ok_art as art
from kit import OLDSERIF, SANS, SERIF, SLAB, circle, ellipse, g, path, poly, rect, star, text
from lettering import lab
from ok import GARAMOND, HUMAN, INK, PX0, PX1, PY0, PY1, chars, frame, holes, num, ok, panel, split, stack, tag

RED = "#b8202c"
WHITE = "#ffffff"
FUT = "Futura,'Avenir Next','Century Gothic','Helvetica Neue',Arial,sans-serif"

ins.MEDAL_RIBBON.setdefault("ok_oif", ins._mirror([("#c8202e", 5), ("#ffffff", 1.6), ("#17161a", 5)], [("#cdbb94", 13)]))
ins.MEDAL_RIBBON.setdefault("ok_jscm", ins._mirror([("#1f7a4a", 3), ("#ffffff", 1.4), ("#1f7a4a", 2.4), ("#ffffff", 1), ("#2f7ab8", 3), ("#ffffff", 1)], [("#1f7a4a", 4)]))
ins.MEDAL_RIBBON.setdefault("ok_cgdsm", ins._mirror([("#5c2a6e", 4.4), ("#ffffff", 1.6)], [("#27b4e4", 19)]))
ins.MEDAL_RIBBON.setdefault("ok_ddsm", ins._mirror([("#1f86c8", 6), ("#f8e21c", 6)], [("#d8281c", 4)]))
ins.MEDAL_RIBBON.setdefault("ok_kdsm", ins._mirror([("#2f8f8a", 5), ("#cfe0c0", 1.4), ("#17161a", 1), ("#d9c84a", 1.6), ("#2f8f8a", 3)], [("#2458a8", 8)]))


def cg_dsm(x, y, s):
    """The Coast Guard's medal: a gold disc with a cutter under sail."""
    c, dk, lt = "#dcb44c", "#7a5c1c", "#f8e2a0"
    ship = path("M-8 5C-3 8 5 8 9 4L6 9H-5Z", dk) + path("M-6 3L-1 -8L0 3ZM1 2V-9L7 3Z", lt, stroke=dk, sw=.5) + path("M-11 10C-6 8.6 6 8.6 11 10", "none", stroke=dk, sw=.6)
    return g(ins.ribbon(ins.MEDAL_RIBBON["ok_cgdsm"], 32, 0, 20, 9, 28) + ins._m_disc(c, dk, lt, 47.6, 14.6, g(ship, 0, 47)), x, y, s)


def jscm(x, y, s):
    """Joint Service Commendation Medal: a green hexagon under an eagle, wreathed in gold."""
    y0 = 43.6
    out = ins._loop(28.6) + "".join(ellipse(round(13.4 * math.cos(a), 1), round(y0 + 13.4 * math.sin(a), 1), 3.2, 1.7, "#3f9a4c", rotate=round(math.degrees(a) + 60)) for a in (i * math.pi / 9 for i in range(18)))
    out += circle(0, y0, 13.4, "none", stroke="#8a6a1c", sw=.8) + poly([(11.4 * math.cos(math.radians(a)), y0 + 11.4 * math.sin(math.radians(a))) for a in range(30, 390, 60)], "#1f8a3c", stroke="#d9b43a", sw=1.3)
    return g(ins.ribbon(ins.MEDAL_RIBBON["ok_jscm"], 26, 0, 18, 7, 27) + out + ins._small_eagle(y0, .86, "#e8c84a", "#5a4310", "#d8e4f0"), x, y, s)


def ddsm(x, y, s):
    """Defense Distinguished Service Medal: a gold eagle on a blue pentagon in a round frame."""
    y0 = 45
    out = ins._loop(28.6) + circle(0, y0, 14.6, "#d9ae3a", stroke="#5a4310", sw=.8) + circle(0, y0, 11.8, "#12283a", stroke="#5a4310", sw=.5)
    out += poly([(10.4 * math.cos(math.radians(a)), y0 + 10.4 * math.sin(math.radians(a))) for a in range(-90, 270, 72)], "#2f86c0", stroke="#e8c84a", sw=.8)
    return g(ins.ribbon(ins.MEDAL_RIBBON["ok_ddsm"], 27, 0, 18, 7, 27) + out + ins._small_eagle(y0, .95, "#e8c84a", "#5a4310", "#f4f4f6"), x, y, s)


def border(k, c=INK, sw=3):
    """The heavy rule a few plates set round the panel."""
    k.add(rect(PX0 + sw / 2, PY0 + sw / 2, PX1 - PX0 - sw, PY1 - PY0 - sw, "none", 6, stroke=c, sw=sw))


def _gold_star(name, line_, x0, x1):
    @ok(name)
    def fn(k):
        frame(k)
        split(k, (15.5, 111.5), (187, 285))
        k.add(star(148.5, 82, 30, "#fde09a", .382))
        tag(k, line_, INK, 134, 12.6, x0, x1, GARAMOND, "700")


for _n, _l, _a, _b in (("Gold Star Family", "GOLD STAR FAMILY", 76, 224), ("Gold Star Parent", "GOLD STAR PARENT", 76, 224),
                       ("Gold Star Spouse", "GOLD STAR SPOUSE", 76, 224), ("Gold Star Survivor", "GOLD STAR SURVIVOR", 74, 226)):
    _gold_star(_n, _l, _a, _b)


@ok("Purple Heart")
def purple_heart(k):
    frame(k, "#3b2f9e")
    split(k, (17, 111), (178, 272), 46, 65)
    k.add(art.ph_medal(144, 42, 1.12))
    tag(k, "PURPLE HEART", "#3b2f9e", 134.5, 13, 81, 209, SERIF)


# ------------------------------------------------------------- one medal at the left

def _medal(name, kind, cx, top, s, sx, sy, line_, lx, ribbon=None, ly=134, size=11, family=SANS, weight="700", rule=False, h=61, stretch=None):
    @ok(name)
    def fn(k):
        frame(k)
        if rule:
            border(k)
        k.add(kind(cx, top, s) if callable(kind) else ins.medal(kind, cx, top, s, ribbon))
        num(k, *sx, 6, sy, h)
        tag(k, line_, INK, ly, size, *lx, family, weight)


_medal("Afghanistan Combat Veteran", "campaign", 34, 51, 1.02, (70, 269), 49, "Afghanistan Combat Veteran", (75, 223), "afghanistan", 137, 15, HUMAN)
_medal("Bronze Star", "bronze_star", 42, 49, 1.22, (77, 270), 47, "BRONZE STAR", (76, 224), None, 135, 20.5, OLDSERIF, h=60)
_medal("Distinguished Flying Cross", "dfc", 41, 48, 1.16, (77, 270), 49, "DISTINGUISHED FLYING CROSS", (78, 222), None, 132, 11.4, "'Arial Narrow',Arial,sans-serif", "900", h=58)
_medal("Iraq Combat Veteran", "campaign", 34, 52, 1.0, (70, 269), 50, "Iraq Combat Veteran", (77, 220), "ok_oif", 132, 15, HUMAN)
_medal("Joint Service Commendation Medal", jscm, 43, 52, 1.06, (75, 273), 52, "Joint Service Commendation Medal", (77, 226), None, 136, 13, "'Arial Narrow',Arial,sans-serif", "900", True)
_medal("Korea Defense Medal", "campaign", 44, 52, 1.0, (78, 270), 53, "KOREA DEFENSE MEDAL", (78, 221), "ok_kdsm", 135.5, 11, OLDSERIF, "400")
_medal("Legion of Merit", "legion_of_merit", 38, 43, 1.2, (74, 273), 50, "LEGION OF MERIT", (75, 225), None, 134, 13.4, FUT)
_medal("Meritorious Service Medal", "msm", 44, 47, 1.2, (80, 274), 49, "Meritorious Service Medal", (77, 222), None, 133, 15, "'Arial Narrow',Arial,sans-serif", "600", h=60)
_medal("Military Air Medal", "air", 46, 45, 1.12, (84, 272), 46, "AIR MEDAL", (84, 217), None, 134, 20, OLDSERIF, h=60)


@ok("Silver Star")
def silver_star(k):
    frame(k)
    k.add(ins.medal("silver_star", 38, 48, 1.2))
    num(k, 75, 273, 6, 49, 60)
    tag(k, "SILVER STAR", INK, 135, 17, 96, 204, HUMAN, "400")


@ok("Global War on Terror Expeditionary Medal")
def gwot_exp(k):
    frame(k)
    k.add(ins.medal("campaign", 42, 52, 1.28, "gwot_exp_medal"))
    num(k, 92, 219, 4, 50, 59)
    stack(k, 252, "GWOT", 41, 86, 10.5, s=3, gap=.3)
    tag(k, "GLOBAL WAR ON TERRORISM", INK, 124.4, 9.6, 76, 224, "'Arial Black',Arial,sans-serif", "900")
    tag(k, "EXPEDITIONARY MEDAL", INK, 134.6, 9.6, 90, 210, "'Arial Black',Arial,sans-serif", "900")


@ok("Desert Storm")
def desert_storm(k):
    frame(k, INK, "#f4e4bf")
    k.add(ins.medal("campaign", 151, 41, 1.22, "southwest_asia"))
    split(k, (20, 118), (184, 280), 46, 60)
    tag(k, "DESERT STORM", INK, 137.5, 19, 78, 222, OLDSERIF, "400")


@ok("Ex Prisoner of War")
def ex_pow(k):
    b = "#1f9ad6"
    frame(k, RED)
    num(k, 38, 164, 4, 49, 59, b)
    k.add(ins.medal("campaign", 207, 47, 1.16, "pow"))
    for i, ch in enumerate("POW"):
        k.over(text(258, 64.5 + i * 24.5, ch, 23, b, "800"))
    tag(k, "EX PRISONER OF WAR", RED, 136, 14, 78, 222, HUMAN)


# ------------------------------------------------------------- distinguished service medals

def _dsm(name, kind, letters, svc, ink, s_x, st, amp, svc_x, thin, medal_s=1.3, mx=36):
    @ok(name)
    def fn(k):
        frame(k, ink, "#ececf0", edge="#d2d3da")
        k.add(kind(mx, 40, medal_s) if callable(kind) else ins.medal(kind, mx, 40, medal_s))
        num(k, s_x[0], s_x[1], 1, 47, 62, ink, 8.4, k.number(1), ratio=1)
        if thin:
            for i, ch in enumerate(letters):
                k.over(text((st[0] + st[1]) / 2, 68 + i * 36, ch, 29, ink, "400", HUMAN))
        else:
            stack(k, st[0], letters, 47, 62, st[1] - st[0], ink, 2.8, .16)
        num(k, *amp, 4, 47, 62, ink)
        tag(k, svc, ink, 124.6, 9.8, *svc_x, HUMAN)
        tag(k, "DISTINGUISHED SERVICE MEDAL", ink, 136.4, 9.8, 77, 226, HUMAN)


_dsm("Distinguished Service Medal - Army", "army_dsm", "AR", "U.S. ARMY", "#23266a", (68, 94), (111, 131), (151, 287), (122, 181), True, 1.28)
_dsm("Distinguished Service Medal - Coast Guard", cg_dsm, "CG", "U.S. COAST GUARD", "#16388a", (72, 99), (110, 129), (146, 282), (98, 202), True, 1.24)
_dsm("Distinguished Service Medal - Navy", "navy_dsm", "NV", "U.S. NAVY", "#16388a", (83, 110), (117, 129), (134, 268), (122, 178), False, 1.36, 34)
_dsm("Distinguished Service Medal - Marines", "navy_dsm", "MC", "U.S. MARINES", "#23266a", (86, 113), (119.5, 131.5), (141, 271), (114, 190), False, 1.36, 34)


# ------------------------------------------------------------- several decorations

def _bronze(x, y, s):
    return ins.medal("bronze_star", x, y, s)


@ok("Multi-Decoration Personalized 1")
def multi_1(k):
    frame(k)
    k.add(_bronze(34, 43, 1.26), ins.medal("dfc", 77, 43, 1.2), ddsm(118, 43, 1.2))
    num(k, 165, 264, 3, 51, 60, s=8.6)


@ok("Multi-Decoration Personalized 2")
def multi_2(k):
    frame(k)
    k.add(ins.medal("dfc", 36, 46, 1.2), _bronze(80, 51, 1.14), art.ph_medal(124, 45, 1.16, "#8a2f7a", "#5a1a50"))
    num(k, 165, 264, 3, 51, 62, s=8.6)


@ok("Multi-Decoration Prenumbered")
def multi_pre(k):
    frame(k)
    k.add(_bronze(35, 60, .88), _bronze(66, 60, .88), *(art.ph_medal(x, 59.5, .8, "#8a2f7a", "#5a1a50") for x in (97, 125.5)))
    num(k, 158, 260, 3, 55, 62, s=8.6)
    stack(k, 271.5, "DMP", 55, 62, 10, s=2.8, gap=.2)


# ------------------------------------------------------------- badges and ribbons

@ok("Combat Action Badge Recipient")
def combat_action_badge(k):
    frame(k)
    k.add(g(art.cab(), 48.5, 80, 1.02))
    num(k, 85, 284, 6, 51, 61)
    tag(k, "Combat Action Badge", INK, 134, 15.6, 76, 227, HUMAN)


@ok("Combat Infantry Badge")
def combat_infantry(k):
    frame(k, RED, sticker=INK)
    k.add(g(art.cib(), 48.5, 81))
    num(k, 86, 285, 6, 51, 61)
    tag(k, "COMBAT INFANTRYMAN BADGE", "#c02a34", 133.5, 14, 77, 225, "'Arial Narrow',Arial,sans-serif", "500")


CAR = [("#1f9ad6", 7), ("#f5d02c", 12), ("#c8302e", 2), ("#ffffff", .8), ("#2a4a9c", 2), ("#f5d02c", 12), ("#d8302e", 7)]


@ok("Combat Action US Marines")
def car_marines(k):
    frame(k)
    k.add(ins.bar(13, 76, 50, 13, CAR, "#d8c26a", .3))
    k.over(lab(38.4, 95, "USMC Combat Veteran", 5.4, "#3a3c42", 51, weight="500"))
    num(k, 76, 277, 6, 52, 61)
    tag(k, "COMBAT ACTION RIBBON", INK, 134.6, 12, 75, 225, HUMAN)


@ok("Combat Action US Navy")
def car_navy(k):
    frame(k)
    k.add(ins.bar(13, 52, 50, 61, [("#24408e", 7)] + CAR[1:], "#d8c26a", .3), ins.seal("navy", 38.4, 82, 24))
    num(k, 77, 277, 6, 52, 61)
    tag(k, "COMBAT ACTION RIBBON", INK, 133.6, 12, 80, 220, HUMAN)


@ok("Congressional Medal of Honor")
def medal_of_honor(k):
    panel(k, "#7cb8e8", edge="#a8cdec")
    holes(k, "#8fb9d8", 17, 132)
    k.over(lab(150, 40.4, "CONGRESSIONAL MEDAL OF HONOR", 17.6, WHITE, 276, weight="500"))
    gold = "#e0b03a"
    ring = circle(0, 0, 30, "#f4e8c8", stroke="#8a6a1c", sw=1) + circle(0, 0, 23.6, "#17161a", stroke=gold, sw=.8)
    ring += "".join(g(circle(0, -21, .7, WHITE), rotate=a) for a in range(0, 360, 12))
    ring += star(0, 1, 22, "#fbfaf4", .42, stroke=gold, sw=1.4) + circle(0, 1, 7, "#f2c65a", stroke="#8a6a1c", sw=.7) + circle(0, 1, 4.4, "#5a8ac0")
    ring += ins.arc_text("GREAT SEAL OF THE STATE OF OKLAHOMA", 25.4, 0, 4, "#4a3a10", span=250) + ins.arc_text("1907", 25.4, 180, 4, "#4a3a10", span=28, inside=True)
    k.add(g(ring, 46, 80))
    r = circle(0, 0, 30, "#f7f7f2", stroke=gold, sw=1) + circle(0, 0, 23.6, "#2a67b8", stroke=gold, sw=1)
    r += "".join(g(star(0, -20, 1.5, WHITE), rotate=a) for a in range(0, 360, 28)) + circle(0, 0, 16.4, "#d4e4f4", stroke="#17357f", sw=.8)
    r += g(ins.eagle_up("#8a5a1c", "#2c1a08"), 0, 1, .34)
    r += ins.arc_text("CONGRESSIONAL MEDAL OF HONOR", 25.2, 0, 4, "#17357f", span=200) + ins.arc_text("UNITED STATES", 25.2, 180, 4, "#17357f", span=92, inside=True)
    k.add(g(r, 254, 80))
    num(k, 80, 220, 4, 52, 61, WHITE, 9.4)
    k.over(lab(35.5, 131, "OKLA.", 19, WHITE, 43, "'Arial Narrow',Arial,sans-serif", "500"), lab(267, 132, "USA", 19, WHITE, 33, "'Arial Narrow',Arial,sans-serif", "500"))


@ok("D-Day Survivor")
def d_day(k):
    frame(k, RED)
    for x, y in ((20, 62), (44, 84), (68, 103)):
        k.add(rect(x - 6.4, y, 12.8, 142 - y, "#c0202c"), star(x, y - 13.4, 12, "#2148a8", .4))
    num(k, 85, 288, 6, 54, 61, "#1f43a8")
    tag(k, "D-DAY SURVIVOR", "#c0202c", 137.5, 13, 98, 203, HUMAN)


@ok("Disabled American Veteran")
def dav(k):
    b = "#0f6098"
    frame(k, b)
    split(k, (22, 118), (183, 279), 53, 62)
    s = circle(0, 0, 29, b, stroke="#0a4570", sw=1) + circle(0, 0, 20.4, "#cfe4ef", stroke="#e8f0f4", sw=.8)
    s += g(ins.wave(0, -16, 19, 24, .1), 0, 0)
    s += path("M-20 5C-19 -2 -16 -5 -12 -5.4C-8 -5 -5 -3 -4 2C-3 -5 0 -8 3 -8C7 -8 9 -4 9.6 0C11 -3 13 -3.4 15 -2C18 0 19 3 19.6 6C16 15 8 20.4 0 20.4C-9 20.4 -17 14 -20 5Z", "#22303a")
    s += path("M-3 20.2C-4.6 10 -4 0 -1 -7C1 -8.6 5 -8.6 7 -7C9.4 0 10 10 8 18.6C5 20 1 20.6 -3 20.2Z", "#f4f6f7", stroke="#8a97a2", sw=.5) + path("M0 -7L3 0L6 -7", "none", stroke="#2a4a7a", sw=1.1)
    for x, y, r, hat in ((-12, -9.4, 3, "a"), (3, -12.2, 3.2, "s"), (14, -5.6, 2.7, "c")):
        s += circle(x, y, r, "#d8ab88") + path(f"M{x - 1.4} {y + .3}h.1M{x + 1.4} {y + .3}h.1", "none", stroke="#3a2a20", sw=.8, cap="round")
        s += path(f"M{x - r - .8} {y - 1}C{x - r} {y - r - 2.4} {x + r} {y - r - 2.4} {x + r + .8} {y - 1}Z", {"a": "#5a6a3a", "s": "#fbfcfd", "c": "#1a2430"}[hat], stroke="#5a6672", sw=.4)
    s += path("M-16 2L-14 14M-8 0L-7 12", "none", stroke="#4a5c68", sw=.8) + path("M-19 14L-13 -1", "none", stroke="#8a5a2c", sw=1.2)
    s += ins.arc_text("DISABLED AMERICAN", 22.6, 0, 7, "#e6eef2", span=190, family=SANS) + ins.arc_text("VETERANS", 22.6, 180, 7, "#e6eef2", span=92, family=SANS, inside=True)
    k.add(g(s, 150.4, 84))
    tag(k, "DISABLED   VETERAN", "#d8303a", 136, 12, 96, 203, OLDSERIF)


@ok("American Legion")
def american_legion(k):
    frame(k)
    num(k, 83, 111, 1, 51, 60, body=k.number(1), s=8.8, ratio=1)
    num(k, 181, 283, 3, 51, 60, body="".join(chars(k, 5)[:3]), s=8.8)
    gd, dk = "#d9b42c", "#7a5f10"
    s = circle(0, 0, 22.4, gd, stroke=dk, sw=.6) + "".join(g(path("M0 -22.6L1.5 -20H-1.5Z", dk), rotate=a) for a in range(0, 360, 9))
    s += circle(0, 0, 19, "#1f93c8", stroke=dk, sw=.6) + circle(0, 0, 12.6, gd, stroke=dk, sw=.8) + circle(0, 0, 10, "#e8c84a", stroke=dk, sw=.4)
    s += star(0, 0, 10, "#f2dc7a", .42, stroke=dk, sw=.7) + circle(0, 0, 3.6, gd, stroke=dk, sw=.6) + text(0, 1.6, "US", 4, dk, "800")
    s += ins.arc_text("AMERICAN", 14, 0, 5.6, "#fbf0b0", span=120, family=SANS) + ins.arc_text("LEGION", 14, 180, 5.6, "#fbf0b0", span=84, family=SANS, inside=True)
    k.add(g(s, 150, 82))
    tag(k, "THE AMERICAN LEGION", "#1f93d0", 135.4, 14, 73, 227, OLDSERIF)


# ------------------------------------------------------------- missing, killed, Iwo Jima, Pearl Harbor

def _bird(name, line_, cols, ny):
    @ok(name)
    def fn(k):
        frame(k, "#4a4c52", cols[0], art.bird_scene(*cols), sticker=INK, hole="#a8b4bc", edge="#cfe3ec")
        k.add(art.okla(136, ny + 16, 26))
        split(k, (24, 124), (176, 276), ny, 62)
        tag(k, line_, INK, 135, 11, 82, 222, "Arial,'Helvetica Neue',sans-serif", "800")


_bird("Killed in Action", "KILLED IN ACTION", ("#c4e5f2", "#a9d9ec", "#84cde6"), 47)
_bird("Missing In Action", "MISSING IN ACTION", ("#93d4ef", "#6fc8ea", "#48bee6"), 51)


@ok("Iwo Jima")
def iwo_jima(k):
    n = "#16378a"
    frame(k, RED)
    split(k, (20, 114), (184, 279), 52, 59, n, 8.4)
    k.add(g(art.iwo(n), 118, 49, .99))
    tag(k, "FEB", RED, 132.5, 14.6, 19, 54, SANS, "800")
    tag(k, "IWO JIMA", RED, 132.5, 14.6, 112, 188, SANS, "800")
    tag(k, "1945", RED, 132.5, 14.6, 240, 283, SANS, "800")


@ok("Pearl Harbor Survivor")
def pearl_harbor(k):
    frame(k)
    for i, (t, w) in enumerate((("PEARL", 53), ("HARBOR", 72), ("SURVIVOR", 86))):
        k.over(lab(64, 65.4 + i * 24, t, 18.6, INK, w, HUMAN, "400"))
    num(k, 135, 272, 4, 51, 62)


@ok("Merchant Marine")
def merchant_marine(k):
    frame(k)
    split(k, (14.5, 112), (187, 285), 53, 62)
    gd, b = "#b98a4a", "#1f7ab8"
    s = circle(0, 0, 30.4, "#fbf8f0", stroke=gd, sw=3) + circle(0, 0, 19.6, "#fdfdfb", stroke=gd, sw=1.6)
    s += rect(-13, -12.4, 26, 7, "#7fa4cc", 1) + path("M-13 -10.4H13M-13 -8H13", "none", stroke="#d8e4f0", sw=.8)
    s += "".join(rect(x, -4.4, 2.7, round(math.sqrt(max(0, 18.4 ** 2 - (abs(x + 1.3) + 1.2) ** 2)) + 3.6, 1), "#d03038") for x in (-15.2, -9.8, -4.4, 1, 6.4, 11.8))
    anc = "M0 -12V14M-6 -6H6M-11 4C-10 11 -5 14.6 0 14.6C5 14.6 10 11 11 4"
    s += path(anc, "none", stroke="#7a5a14", sw=4.2, cap="round") + path(anc, "none", stroke="#f0c63a", sw=2.8, cap="round") + circle(0, -14.4, 3, "none", stroke="#d9a92c", sw=1.6)
    s += "".join(ins.arc_text(t, r, m, 7.4, c, span=sp, family=SANS, weight="800", inside=i)
                 for t, r, m, sp, i, c in (("UNITED", 22.2, -60, 50, False, b), ("STATES", 22.2, 60, 50, False, b), ("1775", 22.2, 0, 32, False, "#d9a92c"), ("MERCHANT MARINE", 22.4, 180, 152, True, b)))
    k.add(g(s, 149.5, 84.5))
    tag(k, "MERCHANT MARINE", INK, 136, 11, 92, 202, HUMAN)


# ------------------------------------------------------------- campaigns

def _stripes(k, y, h, cols, x0=PX0, x1=PX1):
    tot, yy, out = sum(n for _, n in cols), y, ""
    for c, n in cols:
        out += rect(x0, round(yy, 2), round(x1 - x0, 1), round(h * n / tot + .1, 2), c)
        yy += h * n / tot
    return out


@ok("Operation Enduring Freedom")
def oef(k):
    b = [("#2f5a9c", 5), ("#9aa89c", 1), ("#5a6f4a", 2), ("#9aa89c", 1), ("#c8303a", 3), ("#9aa89c", 1), ("#5a6f4a", 2), ("#9aa89c", 1), ("#2f5a9c", 5)]
    frame(k, INK, WHITE, _stripes(k, 122, 20.6, b))
    k.add(g(art.eagle_arms(1.0), 47, 84), rect(68, 127, 165, 11.6, WHITE))
    num(k, 100, 264, 5, 51, 62)
    tag(k, "ENDURING FREEDOM VETERAN", INK, 136.8, 11.6, 73, 227, "'Arial Narrow',Arial,sans-serif", "900")


@ok("Operation Iraqi Freedom")
def oif(k):
    b = [("#c8303a", 3), ("#ffffff", 1.4), ("#2f6a45", 1.4), ("#ffffff", 1), ("#17161a", 2.4), ("#c9b88c", 5), ("#17161a", 2.4), ("#ffffff", 1), ("#2f6a45", 1.4), ("#ffffff", 1.4), ("#c8303a", 3)]
    frame(k, INK, WHITE, _stripes(k, 121, 20.6, b))
    k.add(ins.medal("campaign", 35, 48, 1.03, "ok_oif"), rect(68, 125.6, 164, 12, WHITE))
    num(k, 71, 271, 6, 47, 61)
    tag(k, "IRAQI FREEDOM VETERAN", INK, 135.8, 12, 72, 228, "'Arial Narrow',Arial,sans-serif", "800")


@ok("Somalia Combat Veteran")
def somalia(k):
    frame(k)
    border(k)
    k.add(rect(20.6, 66.6, 53, 29, "#6cb6e6", stroke="#9accea", sw=.6), star(47, 82.6, 8.4, WHITE))
    k.over(lab(47, 63, "SOMALIA", 7.6, "#c03a40", 41, OLDSERIF), lab(47, 104.6, "EAST AFRICA", 7.6, "#c03a40", 57, OLDSERIF))
    num(k, 82, 281, 6, 51, 61)
    tag(k, "SOMALIA COMBAT VETERAN", INK, 133, 11.6, 76, 225, OLDSERIF, "400")


# ------------------------------------------------------------- Guard, submarines, Special Forces, infantry units

@ok("Oklahoma National Guard")
def national_guard(k):
    frame(k)
    k.add(art.diamond45(38, 78, 28.4, "#e8202c", "#f6d81c"))
    q = ""                                              # the war bonnet streaming back
    ends = ((112, 52), (119, 58), (121, 64), (120, 70), (117, 76), (113, 82), (108, 87))
    for i, (x, y) in enumerate(ends):
        sy = 57 + i * 3.4
        q += path(f"M60 {sy:.1f}C76 {sy - 7 + i * .6:.1f} 96 {y - 6} {x} {y}C100 {y + 1} 80 {sy + 5:.1f} 61 {sy + 4:.1f}Z", WHITE, stroke="#3a3c42", sw=.7)
        q += path(f"M{x} {y}L{x - 11} {y - 3.4}L{x - 9} {y + .4}Z", INK)
    q += path("M57 57C70 50 90 50 104 58", "none", stroke=INK, sw=1.6)
    q += path("M66 80C80 86 94 88 108 93L105 96C92 93 78 92 66 88Z", "#c8202e", stroke=INK, sw=.6) + path("M66 86C76 92 82 95 88 98L84 100C76 98 70 94 65 90Z", "#f2c61c") + path("M64 87C68 93 72 96 76 100L71 101C67 97 64 93 62 90Z", "#1f6ab8")
    k.add(q)
    face = path("M62 57C53 57 48 61 47.4 66C47 69 46 71 44.6 73.4C44.2 74.4 45 75 46.2 75.2L46 77.6L47 78.4L46.6 80.6L48 81.4C48 84 50 85.4 53 85.2L55 90H70C68 84 69 78 71 72C72 64 68 58 62 57Z", "#fbf6ee", stroke=INK, sw=.9, join="round")
    face += path("M47.6 66C52 61 60 60 66 63L68 58C61 53 52 55 47.4 62Z", "#c8202e", stroke=INK, sw=.6) + path("M49 62.6L64 58.6M50 64.6L66 61", "none", stroke=WHITE, sw=.8)
    face += path("M50.6 70.2C52 69.2 53.6 69.2 54.8 70M48 78.6L51.4 78.8M58 74C57 78 58 82 60 86", "none", stroke=INK, sw=.9) + circle(52.6, 71, .7, INK)
    face += path("M62 65C60 72 60 80 57 88C56 92 54 95 52 97H66C68 90 69 80 71 71Z", INK) + path("M62 67L60 80L62 92L66 92L67 78Z", "#c8202e", .0)
    k.add(face)
    num(k, 141, 273, 4, 53, 62)
    tag(k, "NATIONAL GUARD", INK, 133.4, 12, 95, 206, HUMAN, "500")


@ok("Oklahoma Air National Guard")
def air_guard(k):
    b = "#1c40a6"
    frame(k, "#1a55a8", sticker=b)
    k.over(lab(151.5, 52.4, "AIR NATIONAL GUARD", 13.4, b, 158, weight="400"))
    k.add(g(art.jet_side(b), 19, 46, .98), g(art.transport("#1f8a4a"), 39, 79, 1.0))
    k.add(g(art.militia(b), 13, 76, 1.0))
    num(k, 114, 278, 5, 63, 61, b)


@ok("Oklahoma Submarine Veterans")
def submarine(k):
    sky = k.lin([(0, "#4a86bc"), (.5, "#a3c4de"), (.54, "#3f7098"), (.7, "#1d4a78"), (1, "#173a62")])
    waves = "".join(path(f"M0 {y}C40 {y - 3} 70 {y + 3} 110 {y}S190 {y - 3} 230 {y}S280 {y + 2} 300 {y}", "none", stroke=c, sw=w, opacity=.5)
                    for y, c, w in ((82, "#8fb4d0", 1), (88, "#12304e", 1.4), (94, "#6f9cc0", 1), (100, "#0f2a46", 1.8), (107, "#5a8ab0", 1.2), (114, "#0f2a46", 2), (121, "#4a7aa4", 1.4), (128, "#0c2440", 2), (135, "#4a7aa4", 1.4)))
    frame(k, INK, sky, waves, edge="#8fb4d0")
    gd, dk, sil = "#e2b93a", "#5a4310", "#c3c9cf"
    s = ""
    for d, c in ((-1, gd), (1, sil)):                   # a dolphin each side of the bow, gold and silver
        dd = path("M8 -3C14 -9 22 -10 28 -6C31 -4 35 -4 37 -1C33 1 29 2 25 4C18 9 10 8 6 4Z", c, stroke=dk, sw=.8, join="round")
        dd += path("M14 -7L17 -12L20 -8.4ZM12 6L10 12L17 8Z", c, stroke=dk, sw=.7) + circle(28, -2.4, .9, dk) + path("M10 0C16 -4 22 -4 26 0", "none", stroke=dk, sw=.6)
        s += g(dd, 0, 0, d, 1)
    s = art.oak_wreath(34, 38, gd, dk, 8) + s
    s += path("M-8 14C-9 2 -6 -10 0 -17C6 -10 9 2 8 14Z", "#2b2e35", stroke=gd, sw=1) + path("M-3 -8H3V-20H-3ZM-10 4H10", "#2b2e35", stroke=gd, sw=1) + path("M0 -4V12M-5 2C-4 8 -4 10 -3 13M5 2C4 8 4 10 3 13", "none", stroke="#8a8f98", sw=.7)
    k.add(g(s, 45, 81, .98))
    num(k, 86, 285, 6, 46, 61)
    tag(k, "SUBMARINE VETERAN", "#f2d02c", 134.6, 14, 74, 224, "Impact,'Arial Narrow',sans-serif", "700")


@ok("Special Forces")
def special_forces(k):
    frame(k, WHITE, "#6c7a33", sticker=INK, hole="#8a9650", edge="#8a9650")
    k.add(art.sf_patch(44, 45, .84, True))
    num(k, 79, 280, 6, 50, 62, WHITE)
    tag(k, "ARMY SPECIAL FORCES", WHITE, 134.6, 10.6, 76, 224, "Arial,sans-serif", "900")


@ok("Special Forces Green Beret")
def green_beret(k):
    frame(k)
    k.add(art.sf_patch(45, 44, 1.04))
    num(k, 80, 273, 6, 49, 61, "#c0161e")
    tag(k, "GREEN BERET", "#19a04c", 137, 18.6, 75, 225, HUMAN)


@ok("180th Infantry")
def infantry_180(k):
    b = "#1f9ad6"
    frame(k, RED)
    s = path("M-8 -4C-10 -12 -6 -18 0 -20C-3 -14 4 -15 6 -10C9 -9 9 -5 6 -2L4 2H-5Z", b) + path("M-4 -9C-1 -12 3 -11 4 -7M-3 -4C0 -6 3 -5 4 -3", "none", stroke=WHITE, sw=1)
    s += path("M-20 4H20V28C20 33 14 35 10 35H-10C-14 35 -20 33 -20 28Z", b) + path("M-20 4L-16 1H16L20 4Z", b) + path("M0 11L-11 28H11Z", "none", stroke=WHITE, sw=1)
    s += circle(0, 10.6, 1.7, WHITE) + circle(-11.4, 28, 1.7, WHITE) + circle(11.4, 28, 1.7, WHITE)
    s += path("M-23 36C-12 44 12 44 23 36L21 43C10 49 -10 49 -21 43Z", WHITE, stroke=b, sw=.9) + "".join(rect(x, 40.6 + abs(x) * -.09 + 1, 2.6, 2.6, b) for x in range(-16, 16, 4))
    k.add(g(s, 39.6, 72))
    k.over(lab(37, 54, "180", 11, b, 18, "'Times New Roman',serif", "800"), text(49, 49.4, "th", 5, b, "800"), lab(39.6, 130, "Infantry", 11.6, b, 46, SANS, "800"))
    num(k, 80, 277, 6, 54, 60, b)
    tag(k, "Ready In Peace or War", b, 137.4, 14, 83, 221, SANS, "400")


@ok("45th Infantry Brigade Combat Team")
def infantry_45(k):
    frame(k)
    k.add(art.diamond45(45, 72, 30.4, "#b2222c", "#f2be1c"))
    k.over(lab(45, 109.4, "“ALWAYS FORWARD”", 6, INK, 59, SLAB, "700"))
    num(k, 83, 281, 6, 47, 60)
    tag(k, "45TH INFANTRY", INK, 124, 11, 107, 189, SLAB, "700")
    tag(k, "BRIGADE COMBAT TEAM", INK, 135, 11, 87, 211, SLAB, "700")
