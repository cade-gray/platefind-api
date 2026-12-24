"""New Jersey's professional sports and NASCAR plates (form SP-4): an emblem at
the left, the stacked RM series and the team's name along the bottom. Marks are
plain lettering and generic shapes in the team's colours."""

import ok_nascar
import sports
from clubs import blob, circle, g, lab, oval, path, rect
from kit import SANS, drawn
from nj import INK, NJ, big, digits, name, sheet, small

WHITE = "#ffffff"
SLAB = "Rockwell,'Roboto Slab',Georgia,serif"
HEAVY = "'Arial Black','Helvetica Neue',Arial,sans-serif"
CONDENSED = "'Arial Narrow',Impact,sans-serif"


def team(design, x=48.6, y=76, s=1.0):
    """`fn(k)` returns (emblem centred on 0, 0, the bottom line placed around 150, 131)."""
    def deco(fn):
        @drawn(NJ, design)
        def paint(k):
            art, foot = fn(k)
            sheet(k, code=design == "New Jersey Devils")
            name(k)
            k.add(g(art, x, y, s))
            small(k, "RM", 90)
            big(k, digits(k), 130, 275)
            k.over(g(foot, 150, 131))
        return paint
    return deco


def _word(body, size, fill, w, edge=None, sw=2.4, family=SANS, weight="900", style=None, dy=6):
    return g(sports.initials(body, size, fill, edge, sw, w, family, weight, style), 0, dy)


def helmet(*a, **kw):
    return g(sports.football_helmet(*a, **kw), -35, -29)


@team("Philadelphia Eagles")
def eagles(k):
    wing = path("M-16 -4C-8 -16 8 -18 24 -13L18 -9L24 -6L15 -4L19 0L8 0C2 3 -8 2 -16 -4Z", "#c4ccd0", stroke=INK, sw=1.6) + path("M-12 -4C-4 -11 8 -13 17 -11M-6 -2C0 -7 8 -8 15 -6", "none", stroke=WHITE, sw=1.8)
    foot = path("M-30 -10L-20 -7H20L30 -10L24 -3L31 0L24 4L27 9L16 7L12 11L-12 11L-16 7L-27 9L-24 4L-31 0L-24 -3Z", "#0a5660", stroke=INK, sw=1) + _word("EAGLES", 16, WHITE, 43, INK, 2, SLAB, dy=5.6)
    return helmet("#07616b", "#c4cad0", decal=g(wing, -1, -2, .92), shade="#023238"), foot


@team("New York Giants")
def giants(k):
    foot = _word("GIANTS", 19, "#23408e", 57, "#c8202c", 1.8, CONDENSED, style="italic", dy=5) + rect(-29, 8.6, 57, 2.4, "#c8202c")
    return helmet("#1c3f94", "#a8adb5", stripe=(("#c8202c", 3),), decal=g(sports.initials("ny", 18, WHITE, None, w=19, style="italic"), -3, 1), shade="#0c1f50"), foot


@team("New York Jets")
def jets(k):
    d = oval(13.6, 8.4, "#0f5a34") + oval(12.2, 7.2, "none", stroke=WHITE, sw=.8) + lab(0, 3, "JETS", 9, WHITE, 19, HEAVY, "900", style="italic")
    foot = _word("JETS", 20, "#0f5a34", 82, None, family=HEAVY, style="italic", dy=7)
    return helmet("#ffffff", "#0f5a34", decal=d, shade="#8a9a90"), foot


@team("New York Yankees")
def yankees(k):
    r, b = "#d8303c", "#1c4a94"
    hat = path("M-6 -30L22 -32L18 -16L-2 -14Z", WHITE, stroke=r, sw=1) + "".join(path(f"M{x} {-30 - i * .4}L{x - 1.6 + i * 1.6} -15H{x + 3 + i * 1}L{x + 3.6} -30.6Z", r) for i, x in enumerate((-4, 4, 12))) + path("M-3 -17L18.4 -19L19 -13L-2 -11Z", b) + path("M-14 -12C-4 -16 14 -17 28 -15C24 -8 -4 -6 -14 -12Z", WHITE, stroke=b, sw=1.2)
    bat = blob("-17,34! -20,36 -21,33 -18.6,31! -6,6 4,-6 10,-10! 14,-8 13,-4 9,2! 0,12 -10,24 -17,34!", "#e8636c", stroke=r, sw=1)
    return sports.baseball(33, r) + hat + bat + sports.script("Yankees", 62, 21, r, WHITE, 1.6, rotate=-6), sports.script("Yankees", 63, 24, b, tail=False, rotate=-4)


@team("New York Mets")
def mets(k):
    b, o = "#1c4a94", "#f06a28"
    sky = path("M-31 4V-6H-27V-12H-23V-6H-20V-17H-15V-10H-12V-20L-9 -24L-6 -20V-9H-3V-24L-1 -30L1 -24V-9H5V-19H10V-12H13V-22H18V-10H22V-15H26V-6H31V4C31 22 18 31.4 0 31.4C-18 31.4 -31 22 -31 4Z", b)
    cable = "M-31 14C-22 14 -18 6 -15 6C-11 16 11 16 15 6C18 6 22 14 31 14M-30 17H30M-29 19.4H29"
    out = circle(0, 0, 33, WHITE, stroke=o, sw=1.8) + sky + path(cable, "none", stroke=WHITE, sw=1.1) + "".join(path(f"M{x} 17V{16 - abs(abs(x) - 0) * .3:.1f}", "none", stroke=WHITE, sw=.6) for x in range(-12, 13, 3)) + rect(-16, 5, 2, 15, WHITE) + rect(14, 5, 2, 15, WHITE)
    out += path("M-24 -19C-12 -11 -8 -1 -10 12M8 30C8 20 14 12 26 9", "none", stroke=o, sw=1)
    return out + sports.script("Mets", 42, 27, o, WHITE, 1.6, rotate=-8), sports.script("Mets", 46, 27, b, o, 1, rotate=-6)


@team("Philadelphia Phillies")
def phillies(k):
    r, b = "#d8203c", "#1c4a94"
    out = path("M-33 -14L-22 -25C-8 -33 8 -33 22 -25L33 -14L0 33Z", WHITE, stroke=r, sw=1, join="round") + path("M-28.6 -13L-20 -21.4C-7 -28.4 7 -28.4 20 -21.4L28.6 -13L0 27Z", b, stroke=r, sw=2.4, join="round")
    bell = path("M-13 -20L-8 -21V-24H8V-21L13 -20C12 -14 12 -8 13 0L17 13H-17L-13 0C-12 -8 -12 -14 -13 -20Z", WHITE, stroke=b, sw=.8) + rect(-19, 12, 38, 3.4, WHITE) + circle(0, 18.4, 2.6, WHITE)
    return out + bell + sports.script("Phillies", 54, 18, r, WHITE, 1.8, rotate=0), sports.script("Phillies", 56, 21, r, WHITE, 1.4, rotate=0)


@team("Philadelphia Flyers", y=75)
def flyers(k):
    d = "M-36 -25H2C-6 -30 6 -27 14 -26C30 -24 37 -13 36 -1C35 13 24 21 11 20L6 17L2 24H-22L-19 18H-28L-24 11H-32L-28 4H-34L-31 -4C-34 -9 -36 -17 -36 -25Z"
    out = path(d, INK, stroke=INK, sw=3, join="round") + path(d, "none", stroke=WHITE, sw=1.2, join="round") + path(d, "none", stroke="#f28c5a", sw=.5, join="round")
    out += "".join(path(p, "none", stroke=WHITE, sw=1.6) for p in ("M-32 -15H-4", "M-30 -6H-8", "M-27 2H-8", "M-22 10H-9")) + circle(12, -2, 13.4, WHITE) + circle(12, -2, 6.6, "#f0824a") + path("M-6 22L-3 8C-4 0 -4 -8 0 -16", "none", stroke=WHITE, sw=1.6)
    return out, _word("FLYERS' CHARITIES", 20, "#f49a6c", 151, None, family=SLAB, weight="800", dy=7)


@team("New Jersey Devils", y=78)
def devils(k):
    r = "#e01e42"
    nj = path("M-35 34L-32 16L-26 20C-22 6 -18 -8 -14 -17C-10 -24 -3 -25 0 -17L6 4L14 -20C16 -26 13 -29 9 -30C8 -35 11 -39 15 -41C15 -36 18 -34 22 -34H26C30 -34 32 -37 32 -41C36 -38 37 -33 34 -29C31 -25 27 -24 25 -20C20 -8 18 6 12 18C9 24 1 25 -2 17L-8 -3L-15 16C-16 21 -20 25 -25 25Z", r, stroke=WHITE, sw=3.2, join="round")
    nj += nj.replace(WHITE, INK).replace('stroke-width="3.2"', 'stroke-width="1.3"')
    return circle(0, 0, 32, WHITE, stroke=INK, sw=2) + circle(0, 0, 32, "none", stroke=INK, sw=1) + nj, g(lab(-24, 4.6, "NEW JERSEY", 13.4, INK, 95, HEAVY, "900", style="italic") + lab(50, 4.6, "DEVILS", 13.4, r, 51, HEAVY, "900", style="italic"), 0, 2.6)


@team("Brooklyn Nets")
def nets(k):
    """No official picture of this one was found: the shared team layout with plain lettering and a ball."""
    out = path("M-26 -32C-10 -27 10 -27 26 -32C24 -14 28 4 18 18C12 26 5 30 0 34C-5 30 -12 26 -18 18C-28 4 -24 -14 -26 -32Z", INK, stroke=WHITE, sw=1.6) + lab(0, -10, "NETS", 18, WHITE, 38, HEAVY, "900")
    return out + g(sports.basketball(14, INK, WHITE, 1.4), 0, 9) + lab(0, 14.6, "B", 16, WHITE, None, HEAVY, "900"), _word("BROOKLYN NETS", 16, INK, 128, None, dy=6)


@team("New York Knicks")
def knicks(k):
    b, o = "#1c86c8", "#f0962c"
    out = path("M-35 -20H35L0 38Z", "#fdf3b0", stroke=b, sw=1.8, join="round") + path("M-29 -16H29L0 32Z", "none", stroke="#8a949c", sw=1.4) + g(sports.basketball(16, o, "#7a5a3a", 1), 0, 15)
    out += path("M-33 -4L-29 -19C-10 -26 10 -26 29 -19L33 -4C20 -11 -20 -11 -33 -4Z", INK) + lab(0, -6.4, "KNICKS", 21, b, 62, HEAVY, "900", stroke=b, sw=3) + lab(0, -6.4, "KNICKS", 21, o, 62, HEAVY, "900") + lab(0, -25.6, "NEW YORK", 6.4, b, 31, HEAVY, "900")
    return out, _word("Knicks", 20, b, 54, None, family="'Helvetica Neue Condensed','Arial Narrow',Impact,sans-serif", weight="900", dy=7)


@team("Philadelphia 76ers")
def sixers(k):
    b, r = "#1c78c0", "#e0263c"
    out = circle(0, 0, 33, WHITE, stroke=b, sw=2.6) + path("M-24 -23C-10 -8 0 8 6 32M8 -32C-6 -22 -16 -14 -31 -10M31 -10C16 -10 -4 -4 -20 26M26 20C14 4 8 -14 16 -28", "none", stroke=b, sw=1.8)
    out += "".join(circle(-15.4 + 6 * __import__("math").cos(i * .483), -11.6 + 6 * __import__("math").sin(i * .483), .9, b) for i in range(13))
    slab = "Clarendon,Rockwell,'Roboto Slab',Georgia,serif"
    for t, x, y, s, w, c in (("7", -17, 14, 29, 17, r), ("6", -1.6, 14, 29, 17, b), ("ers", 16.6, 14, 17, 22, b)):
        out += lab(x, y, t, s, WHITE, w, slab, "900", stroke=WHITE, sw=2.6) + lab(x, y, t, s, c, w, slab, "900")
    foot = "".join(lab(x, 7 - abs(i - 2.5) * -1.0, c, 18, b, 8.2 if c != "I" else 5, SLAB, "900", stroke=WHITE, sw=.4, rotate=r_) for i, (c, x, r_) in enumerate((("S", -21, -5), ("I", -13.6, -3), ("X", -5.4, -1), ("E", 4.2, 1), ("R", 13.6, 3), ("S", 22, 5))))
    return out, foot


# ------------------------------------------------------------------ NASCAR

def _logo(x=100, y=117, w=103, h=20):
    return path(f"M{x + 1} {y - 1.4}H{x + w + 1.6}L{x + w - 3} {y + h + 1.4}H{x - 3.4}Z", WHITE) + g(ok_nascar._bars(0, 0, w, h), x, y)


def nascar(design, deep=False):
    """The gold sheet with a faded chequered flag; `fn(k)` draws the left side."""
    def deco(fn):
        @drawn(NJ, "NASCAR " + design)
        def paint(k):
            c = "#8a7f4a"
            flag = path("M8 6H30L42 46C30 42 18 48 8 54Z", c) + path("M38 34C50 38 62 44 84 34L92 74C78 82 60 78 50 78Z", c) + path("M8 98C20 86 34 78 50 78L62 118C46 114 24 120 8 134Z", c) + path("M62 118C78 124 92 120 101 112L108 144H70Z", c) + path("M30 6H76L84 34C70 40 54 36 40 38Z", c, opacity=.12) + path("M76 6H96L100 40L84 34Z", c, opacity=.2)
            sheet(k, "" if design == "Fan" else g(flag, opacity=.5), code=False, top="#fbd02c" if deep else "#fee768", low="#fdf0bc" if deep else "#fdf0b8")
            name(k)
            art = fn(k)
            if art:
                k.add(art)
            small(k, "RM", 97.6)
            big(k, digits(k), 131, 274)
            if design != "Dale Earnhardt Hall of Fame":
                k.over(_logo())
        return paint
    return deco


@nascar("Fan", True)
def fan(k):
    out, w = "", WHITE

    def wave(y0, y1, c):
        f = lambda y: f"{y}C{16} {y - 8} {24} {y - 4} {32} {y + 8}C{40} {y + 16} {54} {y + 14} "
        a, b = 66 + (y0 - 40) * .14, 66 + (y1 - 40) * .14
        return path(f"M6 {f(y0)}{a:.0f} {y0 + 9}L{b:.0f} {y1 + 9}C{54} {y1 + 14} {40} {y1 + 16} {32} {y1 + 8}C{24} {y1 - 4} {16} {y1 - 8} 6 {y1}Z", c, stroke=w, sw=1.4)
    for y0, y1, c in ((41, 53, "#fcc010"), (55, 68, "#e8202c"), (69, 82, "#1ea84a"), (83, 96, "#1c9ae0"), (97, 112, INK)):
        out += wave(y0, y1, c)
    out += path("M6 112C16 104 24 108 32 120C40 128 54 126 74 121L80 146H6Z", w)
    out += path("M20 107L28 113L32 120L34 130C28 124 22 120 18 122ZM44 126.6L58 125L62 137C56 139 50 139 46 138ZM6 124C10 120 14 120 18 122L22 134C16 132 10 134 6 138ZM34 130C38 134 42 137 46 138L50 146H38ZM22 134C28 134 32 138 38 146H26ZM62 137L77 133L80 146H66Z", INK)
    return out + path("M74 121L58 125", "none", stroke=w, sw=.1)


def _num(n, cx, base, size, w, fill, edges, sig, seed, sy, extra="", sx=20, sw_=58):
    return ok_nascar.digits(n, cx, base, size, fill, edges, w) + ok_nascar.flourish(sx, sy, sw_, sig, seed) + extra


def _badge(body, y=128, w=36):
    return path(f"M{48 - w / 2} {y - 6}L{48 - w / 2 + 3} {y - 7.4}H{48 + w / 2 - 3}L{48 + w / 2} {y - 6}V{y + 1}C{56} {y + 2} {52} {y + 3} 48 {y + 5}C44 {y + 3} 40 {y + 2} {48 - w / 2} {y + 1}Z", "#8ab4d4", stroke="#3a4a5a", sw=.8) + lab(48, y - 1, body, 5, INK, w * .84, SANS, "700", style="italic")


def _hendrick():
    return lab(46, 132.6, "Hendrick", 8, INK, 26, HEAVY, "900", style="italic") + lab(49, 136.4, "MOTORSPORTS", 3, "#4a4a4a", 20, SANS, "700") + path("M54 137H58V138.6H54ZM58 138.6H62V140.2H58Z", INK)


@nascar("Dale Earnhardt Sr. #3")
def senior(k):
    r = "#e8202c"
    return _num("3", 52, 81, 58, 46, WHITE, ((WHITE, 7), (r, 4.6)), INK, 0, 96, ok_nascar.flourish(32, 107, 42, INK, 1), sx=20, sw_=50)


@nascar("Dale Earnhardt Hall of Fame")
def hall(k):
    r = "#e8202c"
    flagb = "".join(path(d, r, stroke=INK, sw=.5) for d in ("M17 68L42 57V65L20 76L23 71ZM20 82L42 73V81L24 91L25 86Z", "M54 53C62 56 68 57 76 52L73 58L78 62C70 66 62 64 54 62ZM54 68C62 72 68 72 75 68L72 74L77 78C70 82 60 80 54 77Z")) + path("M31 92C42 86 56 86 75 84L72 96C58 94 46 98 34 99Z", INK) + "".join(rect(x, y, 3.4, 3.4, r) for x, y in ((36, 91), (43, 89), (50, 88), (57, 87), (64, 86), (39.4, 94.4), (46.4, 92.6), (53.4, 91.6), (60.6, 90.6), (67.4, 89.6)))
    man = blob("30,41! 32,38 36,40 36,45! 39,54 42,57 46,58! 45,53 46,48 50,47 54,49 54,54 53,58! 58,57 62,50 64,44! 63,40 67,38 69,42! 69,50 64,62 58,68! 57,78 58,86 58,92! 50,95 44,94 41,92! 42,82 41,74 40,68! 34,60 31,50!", INK, stroke="#fdf0b8", sw=1.2) + blob("47,52! 48,49 52,49 53,52! 53,57 50,59 47.4,57!", "#fbe9cf") + path("M46.6 52.4H53.4V54H46.6Z", INK)
    k.over(path("M89 121H137L134 132.6H86Z", WHITE), g(ok_nascar._bars(0, 0, 45, 10), 90, 121.8), lab(156, 131, "HALL", 12.4, "#1c5a9a", 34, HEAVY, "900", style="italic"),
           lab(176.6, 127, "OF", 5.6, "#1c5a9a", 7, HEAVY, "900", style="italic"), lab(200.4, 131, "FAME", 12.4, "#1c5a9a", 37, HEAVY, "900", style="italic"), lab(151, 139, "CHARLOTTE", 6, "#6a7a8a", 62, SANS, "400"))
    return flagb + man + rect(14, 98.6, 69, 13, "#fbf4e0") + lab(48, 109, "HALL OF FAME", 9.6, r, 63, SLAB, "700") + ok_nascar.flourish(16, 119, 62, INK, 0) + lab(48, 135, "2010", 6.4, INK, 14, SANS, "800", style="italic")


@nascar("Ford Racing")
def ford(k):
    return oval(25, 9.4, WHITE, 52, 67, stroke="#1c4a94", sw=1) + oval(23, 7.8, "#1c56a4", 52, 67) + lab(52, 71.6, "Ford", 13, WHITE, 28, sports.SCRIPTY, "700") + lab(51.6, 86, "RACING", 9.6, "#e8202c", 70, HEAVY, "900", style="italic")


@nascar("Danica Patrick #10")
def patrick(k):
    return _num("10", 51, 88, 55, 60, "#f0582a", ((INK, 10), (WHITE, 5.6), (INK, 3.4)), "#3a3a3a", 1, 104, _badge("Stewart · Haas"), sx=26, sw_=58)


@nascar("Kevin Harvick #29", True)
def harvick(k):
    return ok_nascar.digits("29", 51, 90, 58, "#e84a54", ((INK, 7.6), (WHITE, 5.4)), 66) + lab(50, 111, "Kevin Harvick", 11, "#e84a54", 74, sports.SCRIPTY, "700", stroke=INK, sw=1.6) + lab(50, 111, "Kevin Harvick", 11, INK, 74, sports.SCRIPTY, "700") + "".join(rect(35 + i * 2.4, 120, 1.6, 6, "#6a6a5a") for i in range(5)) + lab(57, 126, "RCR", 7, "#e84a54", 17, HEAVY, "900", style="italic")


@nascar("Jeff Gordon #24", True)
def gordon(k):
    return _num("24", 50, 91, 53, 63, "#f8ea1c", ((INK, 6),), INK, 0, 108, ok_nascar.flourish(28, 116, 50, INK, 1) + _hendrick(), sx=18, sw_=52)


@nascar("Jimmie Johnson #48", True)
def johnson(k):
    return _num("48", 50, 90, 57, 60, "#f8ea1c", ((INK, 6),), INK, 1, 106, ok_nascar.flourish(40, 100, 24, INK, 2) + _hendrick(), sx=20, sw_=58)


@nascar("Martin Truex Jr. #56", True)
def truex(k):
    return _num("56", 51, 88, 48, 64, WHITE, (("#e8302c", 6.4), ("#2a3f9c", 4)), "#2a3f9c", 2, 110, sx=14, sw_=72)


@nascar("Dale Earnhardt Jr. #88", True)
def junior(k):
    return ok_nascar.digits("88", 51, 98, 56, "#f01c28", ((INK, 9), (WHITE, 4), (INK, 1.6)), 58) + lab(52, 111, "DALE JR", 7.4, INK, 63, "Futura,'Avenir Next',sans-serif", "700", style="italic") + _hendrick()


@nascar("Tony Stewart #14", True)
def stewart(k):
    return _num("14", 50, 88, 55, 63, WHITE, ((INK, 8), ("#d8302c", 4.6), (INK, 2.4)), INK, 2, 103, ok_nascar.flourish(28, 112, 46, INK, 1) + _badge("Stewart · Haas", 126), sx=24, sw_=54)
