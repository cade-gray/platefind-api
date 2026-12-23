"""Louisiana's military and veteran plates (R.S. 47:463.4 to 463.19 and 490 ff.):
active duty, retired and veteran plates by branch, the war and campaign plates,
and the medal plates. See la.py for the frame."""


import insignia as ins
import varsity as v
from kit import CONDENSED, OLDSERIF, SANS, W, circle, g, line, path, poly, rect, star
from la import FACE, INK, NAVY, RED, boot, code, la, num, plain, rim, slots, state_seal, words
from lettering import lab

DK = "#141a4a"
GREY = "#8d8f98"

# the Louisiana sheets show these ribbons a little deeper than Georgia's
VIET = [("#1f6a3a", 2), ("#e8c62c", 9), ("#b8202c", 3), ("#e8c62c", 2), ("#b8202c", 3), ("#e8c62c", 2), ("#b8202c", 3), ("#e8c62c", 9), ("#1f6a3a", 2)]


def step(k, letters, x=8, y=13, dx=18.4, dy=19.4, w=16.4, h=19.6, fill=DK, edge="#c8303a", ew=.8, family=SANS):
    """Branch letters stepping down the left side, each edged in red."""
    out = ""
    for i, c in enumerate(letters):
        a = (round(x + w / 2 + i * dx, 2), round(y + h + i * dy, 2), c, round(h / .716, 1))
        lw = w * (1.16 if c in "MW" else 1)
        out += lab(*a, edge, lw, family, "900", stroke=edge, sw=round(1.4 + 2 * ew, 2)) + lab(*a, fill, lw, family, "900", stroke=fill, sw=1.4)
    k.over(out)


# ------------------------------------------------------ veterans, by branch

def _veteran(design, letters, cd, n, cx, x0, x1=None, retired=False, sx=8, sy=13, dx=18.4, dy=19.4):
    @la(design)
    def draw(k):
        plain(k)
        if design == "Army":
            step(k, letters, 11, 23, 0, 28, 16, 22.4)
        else:
            step(k, letters, sx, sy + 1.6, dx, dy)
        if cd:
            code(k, cd, cx, 25, 56, 113)
        num(k, n, x0, x1, chars="582" if design == "Retired Coast Guard" else None)
        if retired:
            k.over(lab(43.6, 113, "RETIRED", 14, "#c8232f", 73, OLDSERIF, "700"))
        words(k, "U S VETERAN", 146, 19.4, x=150, family="Rockwell,'Bookman Old Style',Georgia,serif", weight="700")


_veteran("Air Force", "USAF", "AF", 4, 101, 134)
_veteran("Army", "ARMY", "AR", 5, 50, 74, 268)
_veteran("Coast Guard", "USCG", "CG", 4, 102, 133, dx=20, sy=16)
_veteran("Marine Corps", "USMC", "MA", 4, 101, 133, dx=19.4, dy=18.6)
_veteran("Merchant Marine Veteran", "USMM", "MM", 3, 103, 134, dx=19, dy=17.6)
_veteran("Navy", "NAVY", "NA", 4, 101, 133, dx=20.6, dy=18)
_veteran("Retired Air Force", "USAF", "FR", 4, 101, 135, retired=True, dx=18, dy=17, sy=12)
_veteran("Retired Army", "ARMY", "RA", 4, 98, 128, retired=True, dx=17.4, dy=17, sx=8, sy=12)
_veteran("Retired Coast Guard", "USCG", "RG", 3, 101, 133, retired=True, dx=19, dy=17, sy=12)
_veteran("Retired Marine Corps", "USMC", "", 5, 0, 95, 276, retired=True, dx=18, dy=17, sy=12)
_veteran("Retired Navy", "NAVY", "RN", 4, 101, 133, retired=True, dx=19.4, dy=17, sy=12)


# ---------------------------------------------------------------- medals

SLABF = "Rockwell,'Bookman Old Style',Georgia,serif"


def _medal(design, medal, cd, cx, x0, line_, w, mx=34, my=34, ms=1.3, size=15.6, ribbon=None, family=SANS, weight="800", y=141, x=152, ctop=43, cbot=115,
           ink=NAVY, n=4, x1=None, cweight="700"):
    @la(design)
    def draw(k):
        plain(k)
        k.add(ins.medal(medal, mx, my, ms, ribbon))
        code(k, cd, cx, 25, ctop, cbot, fill=ink, weight=cweight)
        num(k, n, x0, x1, fill=ink)
        rows = line_ if isinstance(line_, tuple) else (line_,)
        for i, t in enumerate(rows):
            words(k, t, w if len(rows) == 1 else w * (1 if i == 0 else .78), size, y - (len(rows) - 1 - i) * size * .92, x, ink, family, weight)


_medal("Afghanistan Campaign Veteran", "campaign", "EF", 83, 116, "AFGHANISTAN CAMPAIGN VETERAN", 158, 38, 36, 1.36, 14, "afghanistan", CONDENSED)
_medal("Bronze Star Medal", "bronze_star", "BR", 80, 115, "BRONZE STAR MEDAL", 164, 33, 36, 1.62, 16)
_medal("Distinguished Service Cross", "dsc", "DS", 85, 119, "DISTINGUISHED SERVICE CROSS RECIPIENT", 152, 37, 31, 1.55, 12.6, family=CONDENSED, weight="900")
_medal("Iraq Campaign Veteran", "campaign", "GW", 86, 115, "IRAQ CAMPAIGN VETERAN", 150, 36, 36, 1.3, 15.6, "iraq_medal")
_medal("Global War on Terrorism", "campaign", "GT", 85, 133, ("GLOBAL WAR ON TERRORISM", "EXPEDITIONARY MEDAL"), 152, 37, 31, 1.55, 11, "gwot_exp_medal",
       SLABF, "800", ctop=35, cbot=103)
_medal("Korean Veteran Service", "campaign", "KW", 81, 116, "Korean Defense Service Veteran", 156, 34, 30, 1.6, 17, "korea_defense", OLDSERIF, "400", ctop=48)
_medal("Distinguished Flying Cross", "dfc", "FC", 87, 134, "DISTINGUISHED FLYING CROSS", 156, 40, 37, 1.35, 12.4, family="'Courier New',Courier,monospace",
       weight="700", ink="#14323e", ctop=48, cbot=108, y=140)


@la("Purple Heart")
def purple_heart(k):
    c = "#33194a"
    plain(k, edge=c)
    k.add(ins.medal("purple_heart", 27, 23, 1.3))
    k.over(lab(27, 118, "COMBAT", 9, c, 37), lab(27, 127, "WOUNDED", 9, c, 45))
    k.over(_flag(250, 11, 43, 22, 6))
    code(k, "PH", 66, 25, 45, 109, fill=c, weight="500")
    num(k, 5, 97, 284, fill=c)
    words(k, "PURPLE   HEART", 158, 18, fill=c, family=SLABF)


@la("Congressional Medal of Honor")
def medal_of_honor(k):
    k.face = "#e8f0f6"
    k.add(rect(5, 5, 290, 140, "#4a97d2", 8), rect(8.6, 8.6, 282.8, 132.8, "none", 6, stroke="#5fa6dc", sw=1))
    k.over(lab(150, 30, "LOUISIANA", 21, "#ffffff", 100, SANS, "900"))
    k.add(state_seal(65, 75, 27, INK, "#ffffff"))
    out = circle(0, 0, 97, "#f2ead0", stroke="#c9a24a", sw=5) + circle(0, 0, 63, "#4a97d2", stroke="#c9a24a", sw=4)
    out += ins.arc_text("UNITED STATES OF AMERICA", 73, 0, 17, "#8a6a1c", span=200) + ins.arc_text("VALOR", 73, 180, 17, "#8a6a1c", span=50, inside=True)
    out += g(ins.eagle_up("#d9b23c", "#8a6a1c", "#f6e39a"), 0, 4, 1.05)
    k.add(g(out, 235, 75, .27))
    k.over(lab(150, 132, "CONGRESSIONAL MEDAL OF HONOR", 13.4, "#ffffff", 210, SANS, "700"))
    slots(k, "#a9a07a", "#7d9ab4", low=121, bottom=False)


@la("Disabled Veteran")
def disabled_veteran(k):
    plain(k)
    num(k, 7, 15, 279, y=43, chars="DV" + k.number(5), s=9)
    words(k, "DISABLED VETERAN", 164, 17.4)


@la("100% Disabled Veteran")
def dav_100(k):
    plain(k)
    k.add(_flag(5, 19, 47.6, 28, 9), ins.wheelchair(12, 58, 1.18, NAVY))
    code(k, "DW", 70, 26, 43, 117, weight="800")
    num(k, 4, 110)
    words(k, "100% DAV", 117, 21, x=161, weight="800")


@la("Military Honors")
def military_honors(k):
    plain(k)
    k.add(ins.wheelchair(20, 59, 1.15, NAVY))
    code(k, "MH", 72, 28, 45, 111)
    num(k, 5, 98, 285)
    words(k, "MILITARY HONORS", 156, 18)


def _flag(x, y, w, h, stars=9, red="#b8202c", blue="#1b2a63"):
    """A flat printed flag with a simplified canton."""
    out = rect(x, y, w, h, "#f6f6f8")
    n = 7
    for i in range(0, n, 2):
        out += rect(x, round(y + i * h / n, 2), w, round(h / n, 2), red)
    out += rect(x, y, round(w * .38, 2), round(h * 4 / n, 2), blue)
    cols = 5 if stars > 6 else 3
    rows = 4 if stars > 6 else 2
    for r in range(rows):
        for c in range(cols):
            out += circle(round(x + w * .38 * (c + .5) / cols, 2), round(y + h * 4 / n * (r + .5) / rows, 2), .75 if stars > 6 else 1.4, "#ffffff")
    return out + rect(x, y, w, h, "none", stroke=blue, sw=.4)


# --------------------------------------------------- prisoners, wars, guard

@la("Ex-prisoner of War")
def ex_pow(k):
    c = "#164b44"
    plain(k, "#efeef8", "#c8464a", edge="#5a7a9a")
    step(k, "XPOW", 7, 31, 17.6, 11, 17, 21, "#c8443c", "#2a4a48", ew=.9)
    k.add(g(line(0, 0, 0, 48, "#2a4a48", 1.6) + ins.wave(1, 2, 32, 22, .16, -1.57, .5, "#c8444c", "#f4f2f6", "#23505e", skew=.18, stars=True), 16, 70, .95, rotate=4))
    k.over(star(26, 130, 7.4, "#1f5a58"), star(269, 129, 7.4, "#1f5a58"))
    code(k, "XP", 97, 25, 44, 110, fill=c)
    num(k, 4, 125, 271, fill=c)
    words(k, "SPORTSMAN'S PARADISE", 150, 12.6, x=149, y=138, fill="#4a86b8", style="italic", weight="600")


@la("Laos War Veteran")
def laos(k):
    plain(k, "#efeef8", "#c8464a", edge="#6a86b0")
    num(k, 5, 56, 243, fill="#2c4058")
    words(k, "LAOS WAR VETERAN", 152, 20, x=149, fill="#4a6a96", family=OLDSERIF)


@la("National Guard")
def national_guard(k):
    o = "#f0a860"
    plain(k, "#efeef8", "#cf6a6c", edge="#5a7096")
    k.add(g(ins.minuteman("#f6eff0", o, "#f6eff0", o), 32, 74, .56, rotate=0))
    jet = ("M0 -40 C3 -34 4.4 -28 4.6 -20 L5.6 -12 L18 0 L17.6 5 L5.4 1 L5 20 L15 27 L14 35 L5 34 L3 40 L-3 40 L-5 34 L-14 35 L-15 27 L-5 20 "
           "L-5.4 1 L-17.6 5 L-18 0 L-5.6 -12 L-4.6 -20 C-4.4 -28 -3 -34 0 -40 Z")
    k.add(g(path(jet, "#f3b46e", stroke=o, sw=1) + path("M-1.8 -26 L-1.4 38 M1.8 -26 L1.4 38", "none", stroke="#fbf6f4", sw=1.6) +
            path("M-6 -8 L-6 1 M6 -8 L6 1", "none", stroke="#e09040", sw=1), 273, 84, .98))
    code(k, "NG", 76, 25, 42, 110, fill="#33466c")
    num(k, 4, 96, 244, fill="#36496e")
    words(k, "NATIONAL  GUARD", 228, 19, x=142, fill="#36496e")


@la("Pearl Harbor Survivor")
def pearl_harbor(k):
    c = "#3f566e"
    plain(k, "#efeef8", None, edge="#8aa0c4")
    k.over(lab(150, 23, "PEARL HARBOR", 15.4, c, 126, OLDSERIF), lab(150, 37, "SURVIVOR", 14, c, 82, OLDSERIF), star(18, 24, 9, "#33567a"), star(277, 24, 9, "#33567a"))
    k.add(rect(9.4, 45, 2.8, 68, "#fbfbfd", stroke="#3f566e", sw=.6),
          ins.wave(12.4, 46, 61, 58, .075, -1.57, .5, "#b8444c", "#f6f4f8", "#2f4a6c"))
    code(k, "HS", 92, 25, 45, 111, fill=c)
    num(k, 4, 133, 278, fill=c)
    words(k, "LOUISIANA", 142, 20, x=149, fill="#4a6484", family=OLDSERIF, weight="400")


def _swoop(c=NAVY, paper=FACE):
    """An eagle stooping to the strike, wing swept high, talons out; about 50
    wide and 60 tall from its top left."""
    out = path("M2 4 L6 12 L6 2 L11 12 L12 0 L16 13 L19 1 L22 15 L26 4 L28 20 C34 24 38 30 40 36 L46 44 C49 47 48 51 44 52 L40 56 L38 52 C30 54 22 52 16 50 "
               "L8 48 L13 46 L5 43 L11 41 L3 37 L10 36 L2 31 L9 30 L1 24 L8 24 L1 17 L8 18 L1 10 L7 12 Z", c, join="round")
    out += path("M28 30 C36 22 40 16 47 8 L45 16 L49 14 L45 22 L48 21 L43 29 C41 33 38 35 35 36 Z", c)
    out += path("M9 14 L18 32 M14 13 L22 32 M20 15 L26 33 M8 24 L20 38 M9 32 L22 43 M12 40 L26 46 M24 18 L30 32", "none", stroke=paper, sw=1)
    out += path("M37 38 C41 38 45 42 46 46 L41 49 C38 47 36 43 37 38 Z", paper, stroke=c, sw=.8) + circle(42, 44, .9, c)
    return out + path("M44 34 L52 32 M44 36 L53 37 M43 34 L50 27", "none", stroke=c, sw=1.3)


@la("Reserve Forces")
def reserve_forces(k):
    plain(k)
    k.add(state_seal(32, 71, 24.6))
    code(k, "RF", 76, 25, 43, 110)
    num(k, 4, 97, 244)
    k.over(g(_swoop(), 247, 43, .92), lab(272, 41, "THE", 8.6, RED, 17), lab(276, 53, "READY", 9, RED, 34, style="italic"),
           lab(275, 65, "RESERVE", 8.8, RED, 40, stroke=FACE, sw=.3))
    words(k, "U.S. RESERVE FORCES", 154, 16, x=151, family=SLABF)


@la("Retired Reserve Force")
def retired_reserve(k):
    plain(k)
    k.add(state_seal(31, 73, 24.6))
    code(k, "RR", 72, 25, 43, 110)
    num(k, 3, 93, 206)
    k.over(g(_swoop(), 243, 41, .98), lab(268, 40, "THE", 8.6, RED, 17), lab(272, 52, "READY", 9, RED, 34, style="italic"),
           lab(271, 64, "RESERVE", 8.8, RED, 40, stroke=FACE, sw=.3))
    words(k, "U.S. RESERVE FORCES RETIRED", 208, 15.4, x=142, family=SLABF)


# ------------------------------------------------------------ active duty

def _active(design, seal, cd, cx, x0):
    @la(design)
    def draw(k):
        plain(k)
        k.add(ins.seal(seal, 46, 80, 32))
        code(k, cd, cx, 24, 47, 109)
        num(k, 4, x0)
        for i, t in enumerate(("U.S. Armed Forces", "Active Duty")):
            words(k, t, (116, 74)[i], 16.4, 127 + i * 14, 147, family=OLDSERIF, weight="400")


_active("U.S. Air Force", "air", "FN", 102, 134)
_active("U.S. Army", "army_mark", "AN", 106, 138)
_active("U.S. Marine Corps", "marine", "NM", 105, 134)
_active("U.S. Navy", "navy", "NN", 104, 131)


@la("U.S. Army Airborne")
def airborne(k):
    c = "#33383c"
    plain(k)
    half = path("M0 16 C10 22 30 23 39 13 C48 2 45 -13 34 -17 C27 -19 20 -17 16 -12 C22 -13 28 -11 30 -6 C32 1 26 6 16 6 C10 6 5 8 0 12 Z", c)
    half += path("M6 15 C18 19 32 16 37 7 M9 11 C20 14 31 10 34 1 M40 9 L44 2 M38 -1 L45 -6 M36 -6 L42 -13 M31 -9 L35 -16 M26 -11 L28 -17 "
                 "M31 12 L35 18 M25 14 L27 20 M18 14 L18 20", "none", stroke="#e6e9ec", sw=.9)
    canopy = path("M-15 0 C-15 -13 -7 -18 0 -18 C7 -18 15 -13 15 0 C12 -3 8 -3 7.4 0 C5 -3 2 -3 0 0 C-2 -3 -5 -3 -7.4 0 C-8 -3 -12 -3 -15 0 Z", c)
    canopy += path("M-14 1 L-1.6 18 M-7 1 L-.8 18 M7 1 L.8 18 M14 1 L1.6 18 M0 1 L0 18", "none", stroke=c, sw=1.3)
    canopy += path("M-7.4 -1 C-7 -8 -4 -14 0 -17 C4 -14 7 -8 7.4 -1 M0 -17 L0 -1", "none", stroke="#dfe2e6", sw=.8)
    k.add(g(half + g(half, s=-1, sy=1) + canopy + path("M-3 17 L3 17 L0 25 Z", c), 36, 74, .68))
    code(k, "AA", 81, 28, 45, 111, fill=c)
    num(k, 5, 98, 288, fill=c)
    words(k, "U.S. ARMY AIRBORNE", 158, 16.8, x=154, fill=c)


@la("U.S. Army Ranger")
def ranger(k):
    plain(k)
    d = "M5 63 C22 53 40 53 57 63 L55 78 C40 69 22 69 7 78 Z"
    k.add(path(d, "#d9c22e"), path("M8.4 64.6 C23 56.4 39 56.4 53.6 64.6 L52.4 74 C39 67 23 67 9.6 74 Z", "#17161a"))
    k.add(ins.arc_text("RANGER", 52.6, 0, 9, "#e8d24a", span=35, family=SANS, weight="800", cx=31, cy=121.4))
    code(k, "RS", 76, 25, 44, 113)
    num(k, 4, 115)
    words(k, "U.S. ARMY RANGER", 160, 17.4, x=149)


@la("West Point")
def west_point(k):
    k.face = "#cfa761"
    k.add(rect(0, 0, W, 75, k.lin([(0, "#d2ab66"), (1, "#c49c55")])), rect(0, 75, W, 75, k.lin([(0, "#6a84ae"), (1, "#7d97c0")])))
    rim(k, INK, 2.2)
    slots(k, low=134)
    # a striped shield under a spread eagle, a crested helmet on it
    w = "M26 72 L78 72 L78 97 C78 112 66 122 52 129 C38 122 26 112 26 97 Z"
    k.add(path(w, INK, stroke=INK, sw=2))
    k.add("".join(poly([(x, 80), (x + 4.4, 80), (x + 4.4, lo2), (x, lo1)], "#f4f4f6") for x, lo1, lo2 in
                  ((29, 106, 112), (37.4, 115, 119), (45.8, 122.4, 125.4), (54.2, 125, 122), (62.6, 118.6, 115), (71, 111.4, 105))))
    k.add(g(ins.eagle_up("#f4f4f6", INK, "#f4f4f6", "#f4f4f6", shield=False), 52, 65, .66))
    for sgn in (1, -1):
        k.add(g(path("M12 0 C22 -5 32 3 44 -3 L40 3 L45 8 C34 11 24 4 12 8 Z", "#f4f4f6", stroke=INK, sw=.9), 52, 63, sgn, sy=1))
    k.add(f'<g stroke="{INK}" stroke-width="9" stroke-linejoin="round">' + g(v.spartan(INK, INK), 52, 97, .4) + "</g>", g(v.spartan("#f4f4f6", INK), 52, 97, .4))
    k.over(lab(52, 35, "WEST POINT", 9.6, INK, 53), lab(152, 27, "LOUISIANA", 21.4, INK, 112, SANS, "700"))
    num(k, 4, 116, fill="#141417", light="#ffffff")
    words(k, "U.S. MILITARY ACADEMY", 158, 13.2, y=138, x=153, fill=INK, weight="600")


# ------------------------------------------------------------ wars by branch

@la("World War II Veteran")
def ww2(k):
    plain(k)
    k.add(rect(10.6, 40, 2.4, 73, "#dfe3ea", stroke=NAVY, sw=.5), circle(11.8, 37.6, 2.6, "#dfe3ea", stroke=NAVY, sw=.5),
          ins.wave(13.4, 48, 46, 34, .1, -1.57, .5, "#b02a34", "#f4f4f8", "#26336e"))
    code(k, "WW", 79, 23, 45, 111)
    num(k, 3, 119)
    words(k, "WORLD WAR II VETERAN", 178, 19, x=150, family=OLDSERIF)


def _korea(x, y, r=18.6):
    """The peninsula in white on a pale blue disc."""
    land = ("M2 -46 C10 -52 22 -60 34 -56 L26 -44 C22 -36 12 -30 6 -24 C14 -16 20 -4 22 8 C24 20 18 28 8 32 L-6 38 C-16 36 -18 26 -14 16 L-18 6 C-14 0 -12 -6 -16 -14 "
            "L-24 -20 C-20 -28 -12 -32 -6 -36 Z")
    return circle(x, y, r, "#82c4ec") + g(path(land, "#f2f6fb", stroke="#5fa8d8", sw=2) + path("M-14 -8 L12 -14", "none", stroke="#82c4ec", sw=3) +
                                          path("M-16 48 L-6 46 L-8 51 Z", "#f2f6fb"), x, y + 1.4, round(r / 72, 3))


def _korean(design, letters):
    @la(design)
    def draw(k):
        plain(k, "#efeef8", "#c8464a", edge="#5a7aa0")
        k.add(line(11, 12, 11, 53, "#3c4a6a", 1.6), ins.wave(11.4, 13, 34, 25, .1, -1.57, .5, "#c05058", "#f6f3f6", "#2f3f66", skew=0))
        pale = "#b06a72" if letters != "NAVY" else "#5a6a80"
        step(k, letters, 10, 53, 11.4, 19.6, 13.4, 16.6, "#efeef8", pale, ew=1)
        k.add(_korea(270, 34))
        num(k, 4, 95, 243, fill="#2c4058")
        words(k, "KOREAN WAR", 142, 18.6, x=149, fill="#86c6f0", weight="600")


for _d, _l in (("Korean War Air Force", "USAF"), ("Korean War Army", "ARMY"), ("Korean War Coast Guard", "USCG"),
               ("Korean War Marine Corps", "USMC"), ("Korean War Navy", "NAVY")):
    _korean(_d, _l)


def _desert(design, letters, cd, n, cx, x0):
    @la(design)
    def draw(k):
        plain(k)
        step(k, letters, 8, 33, 17.4 if cd else 18.6, 17)
        # the Kuwait Liberation Medal's ribbon with its gold palm
        k.over(ins.bar(249, 14, 43, 10.4, (("#b0202a", 15), ("#1c1f4e", 9), ("#efece2", 12), ("#14231c", 28), ("#efece2", 12), ("#1c1f4e", 9), ("#b0202a", 15)), INK, .7),
               path("M267 16.6 C268.6 15 270 15.4 270.5 16.8 C271 15.4 272.4 15 274 16.6 C272.6 16.8 271.6 17.6 271 18.4 L271.2 20.6 C272.6 20.2 273.4 21 274 22.4 L267 22.4 C267.6 21 268.4 20.2 269.8 20.6 L270 18.4 C269.4 17.6 268.4 16.8 267 16.6 Z", "#e8c640"))
        if cd:
            code(k, cd, cx, 25, 52, 116)
        num(k, n, x0, y=48)
        k.over(lab(104, 141, "DESERT", 15, NAVY, 69, SLABF, "700"), lab(192, 141, "STORM", 15, NAVY, 63, SLABF, "700"))


for _a in (("Desert Storm Air Force", "USAF", "DF", 3, 105, 135), ("Desert Storm Army", "ARMY", "DA", 4, 104, 131),
           ("Desert Storm Coast Guard", "USCG", "DG", 3, 105, 134), ("Desert Storm Marine Corps", "USMC", "DM", 3, 105, 133),
           ("Desert Storm Navy", "NAVY", None, 4, 0, 98)):
    _desert(*_a)


def _vietnam(design, letters, cd, n, cx, x0):
    @la(design)
    def draw(k):
        plain(k)
        k.over(_flag(12, 14.6, 34.6, 16.6, 6))
        k.over(boot(252, 14, .94, "#f4f6fa", NAVY, 1.7), lab(261.6, 26, "POW", 5, INK, 11, OLDSERIF, "700"), lab(262, 30.6, "SSI", 3.4, INK, 5, OLDSERIF, "700"),
               lab(270.4, 36.6, "MIA - KIA", 5, INK, 24, OLDSERIF, "700"))
        step(k, letters, 13, 37, 11.4, 17.6, 12, 13.4, ew=.5, family=OLDSERIF)
        k.over(ins.bar(12, 126, 32, 10.4, VIET, "#33352a", .4))
        code(k, cd, cx, 26, 43, 107)
        num(k, n, x0)
        words(k, "VIETNAM VETERAN", 154, 16.4, x=149, fill="#b8202c", family=OLDSERIF)


for _a in (("Vietnam Air Force", "USAF", "VA", 3, 77, 95), ("Vietnam Army", "ARMY", "AV", 4, 72, 93), ("Vietnam Coast Guard", "USCG", "VC", 3, 79, 98),
           ("Vietnam Marine Corps", "USMC", "VM", 3, 74, 94), ("Vietnam Navy", "NAVY", "VN", 4, 75, 97)):
    _vietnam(*_a)
