"""Oklahoma plates for the service branches: active, reserve, retired, veteran,
Korean War and World War II versions, and the Air Force Academy and Association."""


import al_military as alm
import insignia as ins
import ok_art as art
from kit import OLDSERIF, SANS, SERIF, circle, ellipse, g, line, path, poly, rect, star
from lettering import lab
from ok import GARAMOND, HUMAN, INK, chars, frame, head, holes, num, ok, panel, split, stack, stickers, tag
from ok_medals import border

NAVY = "#17398f"
RED = "#b8141c"
WHITE = "#ffffff"


# ------------------------------------------------------------- emblems

def army_tile(x, y, s=1.0, bar=True):
    """The Army star on its black tile, with the lettered bar below; 48 wide, 71 tall."""
    y1, k_ = "#e8d81c", "#121214"
    out = rect(0, 0, 48, 46, k_, 4) + rect(1.6, 1.6, 44.8, 42.8, "none", 3, stroke=y1, sw=1.1)
    out += star(24, 24.6, 18.4, "none", .42, stroke=y1, sw=1.5) + star(24, 24.6, 13, "#c9ccd2", .42) + star(24, 24, 11.6, WHITE, .42)
    if bar:
        out += rect(0, 49.6, 48, 20.6, k_, 4) + rect(1.6, 51.2, 44.8, 17.4, "none", 3, stroke=y1, sw=1.1) + lab(24, 64.2, "U.S.ARMY", 11.6, WHITE, 38, "'Arial Narrow',Arial,sans-serif", "900")
    return g(out, x, y, s)


def af_wings(k, cx, cy, w, hi="#4aa4d4", lo="#155a8a", edge="#eef2f6"):
    """The Air Force's swept wings and star in shaded blue."""
    grad = k.lin([(0, hi), (1, lo)], 0, 0, 1, 1)
    body = alm.winged_star().replace("#22267f", grad).replace("#8f949c", edge).replace("#a4a8af", "#f6f8fa").replace("#6a6f78", "#9fb4c4")
    s = w / 540
    return g(body, round(cx - 300 * s, 1), round(cy - 304 * s, 1), round(s, 4))


def navy_veteran(cx, cy, s=1.0):
    """A silver eagle over red stripes and an anchor, a plaque lettered NAVY VETERAN below; 62 wide, 62 tall."""
    dk, sil = "#2a2d35", "#d7dade"
    out = "".join(star(x, y, 3, "#2a5ab0") for x, y in ((-28, -17), (-15, -24), (0, -28), (15, -24), (28, -17)))
    out += path("M-21 -20V-8M-8 -24V-8M8 -24V-8M21 -20V-8", "none", stroke="#b9bdc6", sw=2.6) + path("M0 -24V-8", "none", stroke="#c9ad5a", sw=2.4) + line(-10, -14, 10, -14, "#c9ad5a", 2)
    out += "".join(rect(-31 + i * .6, 1 + i * 4.2, 62 - i * 1.2, 2.4, "#e0454e") for i in range(3))
    for d in (1, -1):
        w = path("M3 -8C9 -13 16 -18 28 -18C27 -13 25 -9 22 -5.6C23 -3 21 0 18 1.4C16 4.6 12 6 8 6L3 4Z", sil, stroke=dk, sw=1, join="round")
        w += path("M7 -8C13 -12 19 -14.6 26 -15.4M7 -4C13 -7 18 -9 24 -9.6M7 0C12 -2 16 -3 21 -3.4", "none", stroke=dk, sw=.8)
        w += path("M12 24C20 22 27 17 30 9L31.4 15C28 23 20 29 11 30Z", "#8a8f98", stroke=dk, sw=.8)
        out += g(w, 0, 0, d, 1)
    out += path("M-4 -13C-4 -17 4 -17.4 5 -13L9 -11.4L5 -10.2L5.4 -4H-5Z", WHITE, stroke=dk, sw=.9, join="round") + circle(2, -13.4, .8, dk) + path("M5 -13L9.4 -11.4L5 -10Z", "#e8b83a", stroke=dk, sw=.5)
    out += path("M-7 -5H7V1C6 6 2 8 0 9C-2 8 -6 6 -7 1Z", WHITE, stroke=dk, sw=.7) + "".join(rect(x, 0, 1.8, 6, "#d8303a") for x in (-5, -1, 3)) + rect(-6.6, -4.6, 13.2, 4.4, "#2a4a9c")
    out += path("M0 34L-7 28H7Z", "#5a5e66", stroke=dk, sw=.8)
    out += path("M-19 11C-10 7 10 7 19 11C24 14 24 24 19 27C10 31 -10 31 -19 27C-24 24 -24 14 -19 11Z", "#c4c8ce", stroke=dk, sw=1.1)
    out += lab(0, 18, "NAVY", 7, INK, 18, weight="900") + lab(0, 25.6, "VETERAN", 7, INK, 32, weight="900")
    return g(out, cx, cy, s)


def cg_emblem(cx, cy, s):
    """Crossed white anchors behind a lettered ring and shield, on the red stripe."""
    b = "#2f74b0"
    d = "M0 -96 L0 102 M-24 -76 L24 -76 M-46 66 C-40 92 -20 103 0 103 C20 103 40 92 46 66"
    fl = "M-62 80 L-50 42 L-26 72 Z M62 80 L50 42 L26 72 Z"
    a = path(d, "none", stroke=b, sw=27) + path(fl, b, stroke=b, sw=10) + circle(0, -106, 12, "none", stroke=b, sw=22)
    a2 = path(d, "none", stroke=WHITE, sw=17) + path(fl, WHITE, stroke=WHITE, sw=3) + circle(0, -106, 12, "none", stroke=WHITE, sw=11)
    out = g(a, 0, 0, rotate=42) + g(a, 0, 0, rotate=-42) + g(a2, 0, 0, rotate=42) + g(a2, 0, 0, rotate=-42)
    out += circle(0, 0, 60, WHITE, stroke=b, sw=4) + circle(0, 0, 33, WHITE, stroke=b, sw=2.4)
    out += ins.arc_text("UNITED STATES COAST GUARD", 40, 0, 15, b, span=236, family=SANS, weight="800") + ins.arc_text("1790", 40, 180, 15, b, span=44, family=SANS, weight="800", inside=True)
    out += path("M-22 -20H22V4C20 18 8 23 0 28C-8 23 -20 18 -22 4Z", WHITE, stroke=b, sw=2.4) + "".join(rect(x, -8, 5, 26 if abs(x + 2.5) < 14 else 18, "#e0342c") for x in (-20, -11.4, -2.5, 6.4, 15)) + rect(-22, -20, 44, 13, b)
    return g(out, cx, cy, s)


def helicopter(c="#4a4e56", lt="#c9ccd2"):
    """A rescue helicopter from the side, nose left; 36 wide, 21 tall."""
    out = path("M10 9C6 10 4 13 6 16C9 18.6 16 19 20 17L25 13L33 12L34 7L32 7L30 10L22 9.6C18 8 13 8 10 9Z", lt, stroke=c, sw=.9, join="round")
    out += path("M10 9.6C7.4 11 6.6 13 7.4 14.6L12.6 14V9.4Z", c) + path("M14 10H18V13.6H14Z", c, .75) + path("M15 8V4.4M0 1L32 7", "none", stroke=c, sw=1.1) + path("M8 19.6H22M11 17.6V19.6M18 17.6V19.6M33.6 5V14", "none", stroke=c, sw=.9)
    return out


def patrol_boat():
    """A cutter coming on from the right quarter in greys; 78 wide, 36 tall."""
    dk, md, lt = "#3f4349", "#8b9097", "#d4d7da"
    out = path("M1 13C14 16 34 18 60 16L78 15V33H12C7 27 3 20 1 13Z", md, stroke=dk, sw=.6) + path("M1 13C14 16.4 34 18.4 60 16.4L78 15.4V19C58 21.6 26 22 5 19.6Z", lt)
    out += path("M5 21C16 24 32 24.6 42 23L36 33H12C9 29.6 6.6 25 5 21Z", dk, .8)
    out += path("M20 15L24 6H42L48 15.6C38 17 28 16.6 20 15Z", lt, stroke=dk, sw=.8, join="round") + path("M24.6 7.4H41L43 11H23Z", dk) + path("M28 7.4V11M32 7.4V11M36.6 7.4V11", "none", stroke=lt, sw=.8)
    out += path("M27 6V3H39V6M31 3V-2M35 3V-4M29 0H37", "none", stroke=dk, sw=1) + path("M48 15L56 13H70L74 15", "none", stroke=dk, sw=.9) + path("M52 13.6V9.6H60V13.6", md, stroke=dk, sw=.7)
    return out


def buoy_tender():
    """A buoy tender, side on, in greys; 64 wide, 24 tall."""
    dk, md, lt = "#2f3238", "#6f747b", "#c4c8cc"
    out = path("M0 12H64L59 21H4Z", dk) + path("M2 12L6 8H20V12ZM40 12V5H56L58 12Z", md, stroke=dk, sw=.6) + path("M18 12V3H38V12Z", lt, stroke=dk, sw=.7)
    out += path("M20 5.6H36M20 8.6H36", "none", stroke=dk, sw=1.3) + path("M28 3V-6M22 -1H34M28 -4L18 3M28 -4L38 3", "none", stroke=dk, sw=.8) + path("M42 7.4H54", "none", stroke=dk, sw=1.2)
    return out


# ------------------------------------------------------------- the branch layouts

def _tags(k, lines, ink):
    if len(lines) == 1:
        body, x0, x1, size = lines[0]
        tag(k, body, ink, 135.6, size, x0, x1, HUMAN)
    else:
        for (body, x0, x1, size), y in zip(lines, (124.6, 136.4)):
            tag(k, body, ink, y, size, x0, x1, HUMAN)


def _serial(k, x, st, last, code, y=51, h=61, w=12.8, s=3.9, five=False):
    num(k, *x, 4, y, h)
    stack(k, st, code, y, h, w, s=s, gap=.16)
    num(k, *last, 1, y, h, INK, 9, k.number(5)[-1], ratio=1)


def army(name, *lines):
    @ok(name)
    def fn(k):
        frame(k)
        k.add(army_tile(12, 48))
        _serial(k, (82, 213), 220, (240, 266), "AR", 53)
        _tags(k, lines, INK)


def navy(name, *lines, vet=False):
    @ok(name)
    def fn(k):
        frame(k, NAVY)
        k.add(navy_veteran(44.5, 80) if vet else ins.seal("navy", 43, 80, 31))
        _serial(k, (87, 219), 225.6, (244, 270), "NV")
        _tags(k, lines, NAVY)


def marines(name, *lines):
    @ok(name)
    def fn(k):
        frame(k, NAVY)
        k.add(ins.seal("marine", 43, 80 if len(lines) == 1 else 76, 31))
        _serial(k, (86, 216), 223, (243, 269), "MC", 51 if len(lines) == 1 else 48)
        _tags(k, lines, NAVY)


def air_force(name, *lines, five=False):
    @ok(name)
    def fn(k):
        b = "#1b628f"
        frame(k, b, k.lin([(0, "#dcdee2"), (.5, "#e4e4e6"), (1, "#d8dade")], 0, 0, 1, 1), "".join(circle((i * 67) % 300, (i * 41) % 150, 9 + i % 7, WHITE, .16) for i in range(40)), edge="#c9ccd2")
        k.add(af_wings(k, 48, 80, 68))
        y = 51 if len(lines) == 1 else 49
        if five:
            num(k, 104, 274, 5, y, 60)
        else:
            _serial(k, (90, 221), 233, (257, 285), "SA", y, 60)
        _tags(k, lines, b)


def coast_guard(name, *lines):
    @ok(name)
    def fn(k):
        b, r = "#2f78b0", "#df2f27"
        panel(k, WHITE, path("M0 150V127L70 124L200 123L190 150Z", "#8f949a"), path("M0 150L20 128H200V150Z", "#a4a9ae"),
              poly([(221, 0), (243, 0), (182, 150), (160, 150)], b), poly([(243, 0), (252, 0), (184, 150), (182, 150)], WHITE), poly([(251, 0), (300, 0), (300, 90), (268, 150), (184, 150)], r),
              g(patrol_boat(), 11, 107), g(buoy_tender(), 100, 111, .94))
        k.add(g(helicopter(), 180, 37, .8), cg_emblem(256, 80, .31))
        holes(k)
        head(k, INK, 76, 224)
        stickers(k, b, INK)
        num(k, 13, 109, 3, 45, 60, body=chars(k, 5)[:3], s=9.4)
        stack(k, 116, "CG", 45, 60, 21, s=5.4, gap=.12)
        num(k, 146, 173, 1, 45, 60, INK, 9.4, k.number(2)[-1], ratio=1)
        for (body, x0, x1, size), y in zip(lines, (135,) if len(lines) == 1 else (124, 136)):
            tag(k, body, "#26282d", y, size, x0, x1, SANS, "700", stroke="#d3d6d9", sw=1.3)


def _line(body, x0, x1, size=11.6):
    return (body, x0, x1, size)


army("United States Army", _line("U.S. ARMY", 116, 186, 14))
army("United States Army Reserve", _line("U.S. ARMY RESERVE", 76, 225, 13.4))
army("United States Army Retired", _line("U.S. ARMY RETIRED", 77, 225, 13.4))
army("Korean War Veteran - Army", _line("KOREAN WAR VETERAN", 77, 225, 12))
army("World War II Veteran - Army", _line("WORLD WAR II VETERAN", 76, 225, 12))
navy("United States Navy", _line("U.S. NAVY", 100, 198, 17))
navy("United States Navy Reserve", _line("U.S. NAVY RESERVE", 77, 224, 13.4))
navy("United States Navy Retired", _line("U.S. NAVY RETIRED", 77, 225, 13.4), vet=True)
navy("Korean War Veteran - Navy", _line("U.S. NAVY", 100, 198, 17))
navy("World War II Veteran - Navy", _line("U.S. NAVY", 121, 181), _line("WORLD WAR II VETERAN", 78, 226), vet=True)
marines("United States Marines", _line("U.S. MARINES", 101, 199, 13.4))
marines("United States Marines Reserve", _line("U.S. MARINES", 112, 188), _line("RESERVE", 124, 176))
marines("United States Marines Retired", _line("U.S. MARINES", 112, 188), _line("RETIRED", 124, 176))
marines("Korean War Veteran - Marines", _line("U.S. MARINES", 103, 197), _line("KOREAN WAR VETERAN", 78, 222))
marines("World War II Veteran - Marines", _line("U.S. MARINES", 111, 189), _line("WORLD WAR II VETERAN", 75, 225))
air_force("United States Air Force", _line("U.S. AIR FORCE", 105, 195, 12))
air_force("United States Air Force Reserve", _line("U.S. AIR FORCE RESERVE", 76, 224, 12))
air_force("United States Air Force Retired", _line("U.S. AIR FORCE RETIRED", 76, 224, 12))
air_force("Korean War Veteran - Air Force", _line("U.S. AIR FORCE", 110, 192), _line("KOREAN WAR VETERAN", 87, 214))
air_force("World War II Veteran - Air Force", _line("U.S. AIR FORCE", 105, 196), _line("WORLD WAR II VETERAN", 83, 217), five=True)
coast_guard("United States Coast Guard", _line("U.S.   COAST   GUARD", 76, 226))
coast_guard("United States Coast Guard Reserve", _line("U.S. COAST GUARD RESERVE", 76, 226, 10.4))
coast_guard("United States Coast Guard Retired", _line("U.S. COAST GUARD RETIRED", 77, 226, 10.4))
coast_guard("Korean War Veteran - Coast Guard", _line("U.S. COAST GUARD", 91, 213, 10.4), _line("KOREAN WAR VETERAN", 78, 227, 10.4))
coast_guard("World War II Veteran - Coast Guard", _line("U.S. COAST GUARD", 97, 206, 10.4), _line("WORLD WAR II VETERAN", 78, 227, 10.4))


def _infantry_45(name, line_, x0, x1):
    @ok(name)
    def fn(k):
        frame(k, RED)
        split(k, (19, 115), (184, 281), 51, 61, RED)
        k.add(art.diamond45(149.5, 84, 30.4, RED, "#f8d01c"))
        tag(k, line_, "#c0303a", 137, 15, x0, x1, SERIF, "400")


_infantry_45("Korean War Veteran - 45th Infantry", "KOREA", 117, 185)
_infantry_45("World War II Veteran - 45th Infantry", "WORLD WAR II", 81, 219)


@ok("Vietnam Veteran")
def vietnam(k):
    frame(k)
    border(k, INK, 1.8)
    k.add(ins.medal("campaign", 38, 46, 1.2, "vietnam"))
    num(k, 74, 273, 6, 51, 61)
    tag(k, "VIETNAM VETERAN", INK, 134.6, 15, 79, 227, OLDSERIF, "400")


# ------------------------------------------------------------- veterans of the armed forces

def _flying_eagle():
    """A bald eagle on the wing, head to the left, its broad near wing thrown up and back; 62 wide, 32 tall."""
    dk, md = "#17161a", "#3c383b"
    out = path("M34 20C38 13 44 8 52 5L49 9L54 7.6L50 11.6L54.4 11.4L49.6 15L53 15.6C48 19 43 22 38 23Z", "#26242a")
    out += path("M12 21C17 18 24 17.4 31 18.6C37 19.6 42 21 47 21.6L58 20.4L62 23L59 25L61 27.4L50 26.6C42 28.6 32 29.4 24 28C18 27 13 25 12 21Z", dk)
    out += path("M20 20C17 14 12 9 6 7L1.4 6.6L5 4.6L0 2.6L6 2L3.4 -1L10 .4L9 -3L15 0C22 2 28 6 32 11C36 15 38 19 38.6 23C32 25 25 24 20 20Z", dk)
    out += path("M9 2.6C16 5 22 9 27 15M8 5.4C14 8 19 12 23 18M15 2C22 5 28 10 32 17M20 3.4C27 7 32 12 35.4 19", "none", stroke=md, sw=.8)
    out += path("M17 18.6C13 17 9 18 7.4 20.6L7 23C10 25.4 14.6 25.6 18 23.6Z", "#f6f3ec", stroke="#c9c4ba", sw=.3) + path("M8 20C5.6 19.6 3.6 21 3.8 24.6C5 23.6 6.4 23.4 8 23.4Z", "#eab52e") + circle(9.8, 20.8, .7, dk)
    return out + path("M50 21.4L58 20.4L62 23L59 25L61 27.4L51 26.6Z", "#efebe2")


def _veteran(name, emblem):
    @ok(name)
    def fn(k):
        sky = k.lin([(0, "#c9a48a"), (.16, "#a59a9a"), (.55, "#9fa2ad"), (.78, "#c79a94"), (.86, "#a88a8a"), (1, "#8f8d90")])
        flag = g(ins.wave(0, 0, 116, 56, .1, .2, .8, "#c0303a", "#f1ece6", "#2f5678", .36), 2, 52, 1, rotate=13)
        hills = path("M0 122C30 112 70 112 100 106C130 112 160 120 200 124C240 126 270 126 300 127V150H0Z", "#6f727d") + path("M0 132C60 128 140 130 300 133V150H0Z", "#5f626c", .7)
        sun = path("M130 118C170 110 230 112 300 116V127C240 126 190 122 130 118Z", "#e08a78", .7) + path("M235 127C236 121 249 121 250 127Z", "#f8c832") + ellipse(242, 126, 14, 3, "#f8c832", .4)
        frame(k, INK, sky, path("M0 0H120C90 10 40 12 0 10Z", "#eeb878", .6), hills, sun, flag, sticker=INK, hole="#4a4c52", edge="#d9dadd")
        k.add(g(_flying_eagle(), 50, 33, .84), emblem(k))
        num(k, 120, 289, 5, 46, 63, s=9.6)
        tag(k, "VETERAN", INK, 141, 19, 96, 204, GARAMOND, "800")


def _af_disc(k):
    s = circle(0, 0, 97, "#221f66", stroke="#e8c83a", sw=6) + ins.rope(94, "#f0d24a", "#5a4a10", 8, 60)
    s += g(alm.winged_star().replace("#22267f", WHITE).replace("#8f949c", "#221f66").replace("#a4a8af", WHITE), -57, -72, .19)
    return g(s + ins.arc_text("U.S. AIR FORCE", 66, 180, 21, WHITE, span=150, family=SANS, weight="800", inside=True), 77, 110, .19)


for _n, _e in (("Air Force", _af_disc), ("Army", lambda k: army_tile(63, 92, .56)), ("Coast Guard", lambda k: cg_emblem(78, 109, .19)),
               ("Marines", lambda k: ins.seal("marine", 77, 110, 19)), ("Navy", lambda k: ins.seal("navy", 77, 110, 19))):
    _veteran(f"Veterans of the US Armed Forces - {_n}", _e)


# ------------------------------------------------------------- Seabees, Air Force Academy and Association

@ok("USN Seabees/Civil Engineer Corps")
def seabees(k):
    sky = k.lin([(0, "#4a9ad4"), (.45, "#7ab8e2"), (.8, "#a9d2ee"), (1, "#8fc4e8")])
    frame(k, INK, sky, "".join(ellipse((i * 83) % 300, 40 + (i * 37) % 100, 26, 5, WHITE, .08) for i in range(22)), edge="#8fc0e0", sticker=INK, hole="#8fb4cc")
    # the fighting bee in a sailor's cap, tools and a gun in its hands
    b = circle(0, 0, 18, "#17306a", stroke="#c98a3a", sw=1.6)
    b += ellipse(-6, -5, 7, 3.4, "#dbe8f6", rotate=32) + ellipse(-5, 1, 6, 2.8, "#c3d6ec", rotate=-6)
    b += path("M-1 -4C5 -5 9 0 7 6C5 11 -1 13 -4 11C-5 6 -5 0 -1 -4Z", "#f0c62c", stroke="#17161a", sw=.8) + path("M-3 1C1 -1 5 -1 8 1M-4.4 5C0 3 4 3.6 7 6M-4 9C-1 7.6 2 8 5 9.4", "none", stroke="#17161a", sw=1.7)
    b += circle(5, -7, 4.6, "#f0c62c", stroke="#17161a", sw=.8) + path("M.6 -9.6C2 -14 9 -14 10 -9.4Z", WHITE, stroke="#17161a", sw=.6) + circle(6.6, -6.6, 1.1, "#17161a") + path("M3.6 -4.4C5.4 -3.4 7.4 -3.6 8.6 -4.8", "none", stroke="#17161a", sw=.8)
    b += path("M6 1L14 -1M14 -3V2L17 1M7 5L13 9", "none", stroke="#d3d7dd", sw=1.5) + path("M11 7.6L15 11", "none", stroke="#c98a3a", sw=2)
    k.add(g(b, 28, 75))
    c = circle(0, 0, 18, "#7a7470", stroke="#c98a3a", sw=1.6) + circle(0, 0, 12, "#efe0c0", stroke="#c98a3a", sw=.8)
    c += "".join(g(path("M0 -1C2.6 -4.6 6 -4.4 8.6 -1C6 1.4 2.6 1.6 0 1Z", "#c98a3a", stroke="#6a4414", sw=.6), 0, 0, rotate=a) for a in (45, 135, 225, 315)) + circle(0, 0, 2, "#e8c26a", stroke="#6a4414", sw=.5)
    c += ins.arc_text("CIVIL ENGINEER", 13.4, 0, 3.8, WHITE, span=170, family=SANS) + ins.arc_text("CORPS", 13.4, 180, 3.8, WHITE, span=62, family=SANS, inside=True)
    k.add(g(c, 276, 75))
    num(k, 51, 251, 6, 49, 60)
    tag(k, "SEABEES", INK, 124, 11, 124, 177, "Impact,'Arial Black',sans-serif", "400")
    tag(k, "CIVIL ENGINEER CORPS", INK, 135, 11, 79, 221, "Impact,'Arial Black',sans-serif", "400")


@ok("United States Air Force Academy")
def af_academy(k):
    band = k.lin([(0, "#0c3f74"), (.5, "#0d5c9c"), (1, "#1b92d2")], 0, 0, 1, 0)
    chapel = path("M0 0H70L104 150H0Z", "#cfd9e8") + "".join(path(f"M{58 + i * 9} 22L{40 + i * 11} 150H{46 + i * 11}L{61 + i * 9} 22Z", c) for i, c in enumerate(("#17202e", "#5a7aa4", "#17202e", "#17202e", "#2a3a54", "#5a7aa4")))
    chapel += path("M66 30L58 122L100 122L76 36Z", "#1b2330") + "".join(path(f"M{67 + i * 1.6} {38 + i * 3}L{60 + i * 6} 122", "none", stroke="#8fa4c4", sw=.5) for i in range(7))
    chapel += path("M78 44L92 118L98 118L80 44Z", "#aebfd8") + path("M8 60L22 36L30 40L14 70ZM8 78L20 70L22 90L10 110ZM12 120L24 104L22 140H8Z", "#4a6a98") + path("M8 116L16 110L18 142H8Z", "#ece6a8")
    bolt_ = path("M70 4H98L68 40L92 38L42 82L58 80L12 146H6L28 98L10 100L44 56L32 58Z", "#1f98d6", stroke=WHITE, sw=2.2, join="round")
    panel(k, WHITE, chapel, path("M58 0H300V49H232C228 44 224 45 220 45H62Z", band), path("M0 0H66L58 20L30 40L0 46Z", band), path("M52 122H246L292 145H30Z", band), bolt_, edge="#b9cbdc")
    w = art.wingspan(7, "#e6e9ec", "#1d222b", 36, 5)
    k.add(g(path("M-41 -2C-24 1 -10 -4 0 -3C10 -4 24 1 41 -2C34 10 20 17 5 15L0 22L-5 15C-20 17 -34 10 -41 -2Z", "#1f98d6") + w + path("M0 -19C3 -14 2 -6 1.6 0H-1.6C-2 -6 -3 -14 0 -19ZM0 23C3 18 2 10 1.6 4H-1.6C-2 10 -3 18 0 23Z", "#f4f6f8", stroke="#1d222b", sw=.9) + circle(0, 2, 3, "#c3c8ce", stroke="#1d222b", sw=.9), 47, 82, .92))
    holes(k, "#7f93a8")
    head(k, WHITE, 82, 230)
    stickers(k, INK)
    num(k, 109, 283, 5, 54, 61)
    tag(k, "U.S. AIR FORCE ACADEMY", WHITE, 133.6, 10.6, 86, 220, HUMAN)
    k.over(path("M80 125.6L76.6 130H79L76 135M226 125.6L222.6 130H225L222 135", "none", stroke=WHITE, sw=1))


@ok("United States Air Force Association")
def af_association(k):
    frame(k, "#c01f28")
    b = "#173a86"
    split(k, (15, 111), (186, 284), 43, 66, b)
    w = path("M4 16C10 12 13 4 14 -4C15 -14 20 -22 28 -28C29.6 -20 29 -12 27 -5C28 -4.4 28 -3 26.4 -1C26 3 24 6.6 21.6 8.6C21 12 18 15.6 14 17C11 20 7 20 4 19Z", "#f0d81c", stroke=b, sw=1.1, join="round")
    w += path("M27 -24C24 -14 22 -4 15 4M27 -6C24 0 20 6 14 10M22 8C19 11 15 13.6 10 15M28 -16C25 -8 22 -2 17 3", "none", stroke=b, sw=1)
    k.add(g(w, 148, 77) + g(w, 148, 77, -1, 1), lab(148, 66, "AFA", 14.4, b, 23, SANS, "900", stroke=WHITE, sw=1.4))
    k.add(circle(148, 91, 12.6, WHITE, stroke=b, sw=1.4) + circle(148, 91, 10.6, b) + star(148, 91, 10.6, WHITE, .42) + circle(148, 91, 3.3, "#d8242c"))
    tag(k, "AIR FORCE ASSOCIATION", "#c01f28", 140, 23, 24, 284, "'Arial Narrow',Arial,sans-serif", "700")
