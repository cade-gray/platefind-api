"""Wisconsin's picture plates: wildlife, woods, trades and roads (see wi.py)."""

import insignia as ins
from fitted import fit
from greatlakes import INK, NARROW, WHITE, WIDE, rows
from kit import OLDSERIF, SANS, circle, ellipse, g, line, path, rect
from lettering import lab
from newengland import firs
from wi import OBL, RED, header, holes, number, rim, tag, wi, wisconsin


def reeds(x0, x1, base, h, cols, n, seed=3):
    """Ragged grass from x0 to x1."""
    out = {c: "" for c in cols}
    for i in range(n):
        x = x0 + (x1 - x0) * ((i * 61 + seed * 17) % n) / n
        t = h * (.5 + ((i * 37 + seed) % 11) / 20)
        out[cols[i % len(cols)]] += f"M{x:.1f} {base}Q{x + (i % 5) - 2:.1f} {base - t * .6:.1f} {x + ((i * 7) % 9) - 4:.1f} {base - t:.1f}"
    return "".join(path(d, "none", stroke=c, sw=1.1, cap="round") for c, d in out.items() if d)


def dots(x0, x1, y0, y1, cols, n, r=1.8, seed=5):
    return "".join(circle(round(x0 + (x1 - x0) * ((i * 53 + seed * 7) % n) / n, 1), round(y0 + (y1 - y0) * ((i * 29 + seed) % 13) / 13, 1), round(r * (.7 + (i % 4) * .2), 1), cols[i % len(cols)]) for i in range(n))


def birches(xs, y0, y1, c="#e9e6e0", dk="#6d6a66"):
    return "".join(rect(x, y0, w, y1 - y0, c, opacity=.9) + "".join(line(x + (j * 3) % w * .4, y0 + 8 + j * 13 + x % 7, x + w * .7, y0 + 9 + j * 13 + x % 7, dk, .9) for j in range(int((y1 - y0) / 13))) for x, w in xs)


@wisconsin("International Crane Foundation")
def cranes(k):
    k.face = k.lin([(0, "#5fa8dc"), (.45, "#bfe0f0"), (.62, "#e4ecd0"), (1, "#7a9a4a")])
    k.add(rect(0, 84, 300, 30, "#7fb4d4", opacity=.8), path("M0 84C60 80 120 86 190 82C240 80 270 84 300 81V90H0Z", "#5f8a5a"), reeds(0, 300, 150, 40, ("#8a9a3c", "#5f7a34", "#b8a850"), 150), dots(0, 300, 128, 146, ("#8a5ab0", "#e8c83c", "#e88ab8"), 60))
    k.add(fit("motifs.crane", 26, 76, h=112, body="#f4f6f8", dk="#1d2126", cap="#c8303c"), fit("motifs.crane", 52, 92, h=86, body="#b0886a", dk="#4a3424", cap="#c8303c", white="#d8c0a4"), g(fit("motifs.gull", 0, 0, w=22, c="#4a5a6a"), 262, 22), g(fit("motifs.gull", 0, 0, w=16, c="#4a5a6a"), 240, 34))
    rim(k)
    header(k, INK, 150)
    number(k, k.number(4) + "CN", "", 80, 272)
    k.over(lab(152, 138, "savingcranes.org", 15, INK, 122, NARROW, "700", style="italic"))


@wisconsin("Wisconsin County Forests Association")
def county_forests(k):
    k.face = k.lin([(0, "#f7e9d4"), (.5, "#f4d9b0"), (1, "#d88a4c")])
    k.add("".join(ellipse(x, y, a, b, c, .92) for x, y, a, b, c in ((14, 36, 30, 26, "#e0652c"), (60, 34, 24, 18, "#f0a03c"), (100, 44, 26, 14, "#e88a3c"), (150, 46, 30, 12, "#f2b85c"), (204, 44, 28, 14, "#e07a34"), (252, 38, 28, 20, "#f0a03c"), (290, 34, 24, 26, "#d8552c"))), firs(196, 300, 66, 18, 44, "#3f5a3c", 9), firs(0, 60, 66, 20, 40, "#4a5f3c", 11))
    k.add(path("M0 66C80 58 210 60 300 66V150H0Z", "#c8783c"), path("M130 62C160 66 110 76 60 88C20 98 0 104 0 112V150H300V128C250 122 190 118 170 108C150 96 210 82 200 68C190 62 160 60 130 62Z", "#6fb4d8"), path("M60 96C90 90 120 96 150 100M30 118C80 110 130 120 180 124M90 134C130 130 170 136 220 138", "none", stroke="#d4ecf6", sw=2), dots(0, 120, 100, 146, ("#b8552c", "#8a9a4c", "#d8a03c"), 40, 3), dots(210, 300, 80, 146, ("#d8652c", "#f0a83c", "#a84a24"), 70, 4))
    k.add(path("M38 32L52 86H42V120H34V86H24Z", "#1f6a3c", stroke=WHITE, sw=1.6), rows(38, ("C", 84, 26, 14, WHITE), ("F", 100, 22, 11, WHITE), family=OLDSERIF, stroke="#1f6a3c", sw=2))
    rim(k)
    header(k, INK, 150)
    number(k, k.number(4) + "CF", "", 86, 288)
    k.over(rect(68, 122, 164, 18, WHITE, rx=9), lab(150, 135.6, "SUPPORT COUNTY FORESTS", 13, "#1f6a3c", 148, NARROW, "700", style="italic"))
    holes(k, False)


@wisconsin("Keeping the Lights On")
def lights(k):
    k.face = WHITE
    k.add(rect(3.5, 3.5, 293, 143, "none", rx=8, stroke="#55585e", sw=.9), rect(8, 34, 68, 82, k.lin([(0, "#f2b08a"), (.6, "#e8805a"), (1, "#c8503c")])), path("M38 34V116", "none", stroke=INK, sw=4), path("M14 50L64 42M18 66L60 60M8 46C24 60 50 40 76 40M8 60C28 74 52 58 76 56", "none", stroke=INK, sw=1.8), "".join(rect(x, y, 3, 6, INK) for x, y in ((18, 43), (28, 41), (50, 38), (58, 37))), path("M44 72L52 78L50 92L56 106M44 78L40 88M52 78L46 90L42 104", "none", stroke=INK, sw=5, cap="round"), circle(50, 70, 4.6, INK), rect(26, 78, 9, 16, INK, rx=2))
    header(k, "#a8243a")
    number(k, k.number(5), "UT", 82, 290)
    tag(k, "KEEPING THE LIGHTS ON", "#c8203a", 156)


@wisconsin("Iola Old Car Show")
def iola(k):
    k.face = k.lin([(0, "#8d8f92"), (.3, "#b4b6b9"), (.55, "#85878a"), (1, "#9b9da0")], x2=1, y2=1)
    k.add("".join(line(0, y, 300, y, "#ffffff" if y % 4 else "#4a4c50", .5, .16) for y in range(4, 150, 3)))
    k.add(path("M44 32L46 58H42Z", INK), path("M12 60C24 54 64 54 76 60L72 80C68 92 54 98 44 102C34 98 20 92 16 80Z", "#1d1b1d", stroke="#c8303a", sw=2.4), path("M10 66H78L74 82H14Z", "#d8dadd", stroke=INK, sw=1.2), rows(44, ("IOLA", 80, 17, 40, INK), family=WIDE, weight="900"), rows(44, ("CAR SHOW", 90, 7, 34, "#e8505a")))
    rim(k)
    header(k, INK, 150, slant=False)
    number(k, k.number(5), "", 92, 252)
    k.over(lab(150, 138, "Iola Car Show", 15, INK, 116, SANS, "700"))
    holes(k, edge="#55585e")


@wisconsin("Golf Wisconsin")
def golf(k):
    k.face = "#eceef0"
    k.add("".join(path(f"M{x} {y}l3.4 -2l3.4 2l0 4l-3.4 2l-3.4 -2z", "none", stroke="#d4d7db", sw=.7) for r, y in enumerate(range(4, 150, 7)) for x in range(-4 + (r % 2) * 4, 300, 8)))
    c = "#4a4d54"
    k.add(rows(42, ("PGA", 76, 15, 34, c), family=OLDSERIF, weight="600"), path("M36 50L46 62M48 50L38 62M34 82C38 86 46 86 50 82", "none", stroke=c, sw=1.4), "".join(circle(x, 58, .9, c) for x in (32, 52)), rows(42, ("OF AMERICA", 82, 4.4, 24, c), ("WISCONSIN", 97, 6, 42, c), ("FOUNDATION", 104, 4.6, 36, c)))
    rim(k)
    header(k, INK, 150, slant=False)
    number(k, k.number(5) + "J", "", 88, 280, "#2a2b30")
    k.over(lab(150, 138, "AMERICA'S GOLFLAND", 13, INK, 154, SANS, "700"))
    holes(k)


@wisconsin("Harley-Davidson/Share the Road")
def share(k):
    o = "#e8722c"
    k.face = "#0c0b0d"
    k.add(rect(4, 32, 292, 82, k.lin([(0, "#b8bbc0"), (.5, "#d0d3d7"), (1, "#a4a7ac")])), line(4, 34.6, 296, 34.6, o, 1.4), line(4, 111.4, 296, 111.4, o, 1.4))
    k.add(path("M26 54H60L66 62V84C62 94 52 98 43 104C34 98 24 94 20 84V62Z", INK, stroke=o, sw=2), rect(12, 68, 62, 15, INK, stroke=o, sw=2), rows(43, ("MOTOR", 64, 8, 28, o), ("CYCLES", 94, 7, 26, o), ("SHARE THE ROAD", 78.6, 7.4, 54, WHITE)))
    header(k, WHITE, 150, 27, 126, 19)
    number(k, k.number(5), "HD", 82, 286)
    k.over(lab(150, 136, "SHARE THE ROAD", 13, WHITE, 136, OBL, "900", style="italic"))
    holes(k, edge="#0c0b0d")


@wisconsin("Ice Age Trail Alliance")
def ice_age(k):
    b = "#7a5434"
    k.face = "#3f9ad0"
    k.add(rect(0, 117, 300, 33, "#fbdc1c"), line(0, 117, 300, 117, WHITE, 1.4))
    k.add(path("M0 40C10 22 34 18 46 32C56 34 62 46 60 60C62 74 60 92 62 108L58 122L50 120C52 104 48 92 44 84C40 96 42 112 40 124L30 146H8L0 128Z", b, stroke="#3f2a18", sw=1.2), path("M42 82C44 104 70 112 90 92C92 90 90 88 88 89C74 98 58 94 54 80Z", "#f4f0e4", stroke="#8a8474", sw=1), circle(44, 56, 2.2, INK), path("M12 60C6 76 10 92 22 98C28 86 28 68 24 58Z", "#5f3f24"), "".join(line(x, y, x + 3, y + 11, "#4a3220", 1.2) for x, y in ((8, 104), (16, 110), (24, 104), (32, 100), (10, 122), (22, 124), (50, 66), (52, 82))))
    header(k, WHITE)
    number(k, k.number(5), "AT", 72, 288)
    tag(k, "IceAgeTrail.org", INK, 108, size=15)


@wisconsin("In God We Trust")
def trust(k):
    k.face = "#e9e9ee"
    k.add(ins.wave(-10, -8, 330, 170, .1, .5, 1, red="#c0283a", white="#f2f0f2", blue="#26356f", canton=.42), rect(0, 40, 300, 72, k.lin([(0, "#ffffff", .15), (.4, "#ffffff", .75), (.8, "#ffffff", .7), (1, "#ffffff", .25)], x2=1, y2=0)))
    k.add(rect(58, 6, 192, 29, WHITE, rx=13, opacity=.94), rect(64, 121, 172, 20, WHITE, rx=10, opacity=.94))
    header(k, RED)
    number(k, k.number(5), "GT", 42, 256, "#2a2a30")
    tag(k, "IN GOD WE TRUST", RED, 148, x=150, size=16)
    rim(k, "#f6f6f8", 3)
    holes(k)


@wisconsin("Endangered Resources: Eagle")
def eagle(k):
    k.face = k.lin([(0, "#7f8a90"), (.4, "#a4aeb2"), (.6, "#8c979b"), (1, "#5f6a70")])
    k.add("".join(path(f"M{(i * 47) % 260 - 10} {8 + i * 7}q30 -5 62 0t60 1", "none", stroke="#d4dcde" if i % 2 else "#66727a", sw=1.3, opacity=.6) for i in range(21)))
    k.add(path("M182 4C210 10 250 6 296 26V8Z", "#3a3432"), path("M200 8L262 24M214 6L282 22", "none", stroke="#6a5f58", sw=1.2))
    k.add(path("M58 46C76 44 92 56 92 78C96 98 88 116 70 124C54 122 44 110 46 92C46 76 48 58 58 46Z", "#3a2c24", stroke="#1d1512", sw=1), path("M66 58L84 80M60 68L82 96M56 80L74 108", "none", stroke="#6a5442", sw=1.6), path("M46 40C54 30 70 34 74 46C74 56 68 64 58 66C50 66 46 60 44 54Z", "#f4f2ec", stroke="#8a8a88", sw=.7), path("M46 42C38 40 30 46 32 56C36 54 42 56 46 56Z", "#f2b21c", stroke="#7a5a10", sw=.8), circle(53, 46, 2, "#e8c02c", stroke=INK, sw=.8), path("M46 104C36 98 28 102 20 100M44 110C34 110 28 112 22 118M52 116C44 118 36 122 34 130", "none", stroke="#e8a82c", sw=4.6, cap="round"), "".join(path(f"M{x} {y}l-6 3l1 -6z", INK) for x, y in ((20, 100), (22, 118), (35, 131))))
    rim(k, "#fbfbfc", 6)
    header(k, WHITE, 150, 30, 144, 21)
    number(k, k.number(5), "ER", 98, 284)
    k.over(lab(152, 137, "Endangered Resources", 14, WHITE, 146, NARROW, "700", style="italic", stroke="#3a4248", sw=1.6))


def wolf():
    g_, d = "#8a8f8a", "#2f3432"
    return (circle(36, 54, 25, "#f0cf6a", opacity=.9) + circle(36, 54, 19, "#f7e39a", opacity=.9) + path("M22 116C18 96 26 80 32 74L34 54L44 62L54 60L58 48L64 64C68 72 72 80 74 90L68 98L58 100C56 106 54 112 52 116Z", g_, stroke=d, sw=1.2, join="round") +
            path("M34 56L36 68L42 62ZM58 51L56 62L62 65Z", d) + path("M36 78C44 76 50 80 54 88C50 98 40 100 32 96C30 90 32 82 36 78Z", "#c9ccc4") + path("M66 86L75 91L68 97L62 93Z", INK) + path("M46 72L53 74L47 76ZM62 73L67 76L62 77Z", "#e8c02c", stroke=INK, sw=.8) + path("M26 84L30 96M24 94L28 106M34 100L36 112M42 102L44 114M50 66L56 84", "none", stroke=d, sw=1.4))


wi("Endangered Resources: Wolf", wolf(), "Endangered Resources", 142, letter="E", x0=80)


def musky():
    return (path("M70 118C54 112 36 92 28 68C22 50 20 40 26 32C32 36 36 44 38 52C46 66 62 84 82 98C92 106 100 116 104 124C94 128 80 124 70 118Z", "#8a8a4a", stroke="#3a3a1c", sw=1.2) + path("M34 58C44 76 62 94 88 108C80 116 68 112 58 102C44 90 34 74 30 60Z", "#d8d0a0") + "".join(line(x, y, x + 5, y - 7, "#4a4a24", 1.6) for x, y in ((40, 72), (46, 79), (53, 86), (60, 93), (68, 99), (76, 105), (84, 111))) +
            path("M26 32L20 24L30 30ZM24 40L14 36L24 46Z", "#8a8a4a", stroke="#3a3a1c", sw=1) + circle(30, 44, 2.2, INK) + path("M44 60L56 56L52 68ZM84 98L98 94L94 106Z", "#b8643c", stroke="#5a2a14", sw=.8) + dots(56, 122, 112, 126, ("#b8c4cc", "#d8a878", "#8a9aa4"), 60, 2.2))


wi("Musky Clubs Alliance", musky(), "Musky Clubs Alliance", 142, pair="MK", x0=84, red=INK, name="#a8243a")


def trout():
    return (path("M22 50C34 38 58 44 66 60C72 72 68 86 60 92L70 104L52 100C42 102 44 92 50 86C56 78 50 70 40 70C30 72 18 66 16 58Z", "#7a5a34", stroke="#2f2010", sw=1.2) + path("M22 62C30 66 40 64 46 66C56 70 56 82 50 88C58 84 62 74 58 66C52 56 36 54 22 62Z", "#e8762c") + path("M16 58L22 50L26 56L20 60Z", "#3a2a18") + circle(29, 52, 2.2, "#f2d23c", stroke=INK, sw=1) + dots(34, 62, 46, 74, ("#f2d28a", "#d8402c", "#f2e4b4"), 22, 1.3) + path("M44 46L56 40L58 52Z", "#5a4224", stroke="#2f2010", sw=.8) +
            ellipse(56, 110, 20, 4, "#9ccae8") + ellipse(56, 109, 12, 2.4, "#d8ecf8") + path("M16 92V108H30V92Z", "none") + rows(23, ("TROUT", 104, 6, 20, "#3f8a4c"), ("UNLIMITED", 109, 4, 20, "#3f8a4c")) + path("M14 98C18 90 28 90 32 98Z", "#5fae5c"))


wi("Trout Unlimited", trout(), "Trout Unlimited", 118, pair="TR", red="#2f4f9a", name="#a8243a", holed=True, x0=84)


@wisconsin("Rocky Mountain Elk Foundation")
def elk(k):
    k.face = k.lin([(0, "#c9ccc6"), (1, "#e4e2da")])
    k.add(birches(((74, 9), (96, 6), (118, 10), (146, 7), (170, 9), (196, 6), (220, 11), (250, 7), (274, 9), (290, 6), (4, 7), (58, 6)), 0, 118), rect(0, 104, 300, 46, "#e8e6de", opacity=.9), reeds(0, 300, 150, 22, ("#b8b09a", "#9a9484", "#d4cdb8"), 130), rect(0, 0, 300, 150, "#f4f3ef", opacity=.42))
    k.add(fit("fauna.buck_profile", 40, 68, h=92, c="#8a5a34", dk="#2f1d10", antler="#5a3f28", horn_dk="#2f1d10", buff="#b8895a"), path("M8 98H70L66 118H12Z", "#c8242c", stroke=INK, sw=1), rows(39, ("HUNTING IS", 107, 8, 44, WHITE), ("CONSERVATION", 115, 7, 50, WHITE)))
    k.add(circle(276, 24, 15, "none", stroke=INK, sw=1.4), path("M268 30C264 24 266 18 264 14M284 30C288 24 286 18 288 14M270 20L264 20M282 20L288 20M270 28H282", "none", stroke=INK, sw=1.8), rows(276, ("RMEF", 28, 6, 16, "#c8242c")))
    header(k, "#c0242e", 158)
    number(k, k.number(5), "EF", 78, 288)
    tag(k, "Rocky Mountain Elk Foundation", "#8a1f28", 156)


@wisconsin("Whitetails Unlimited")
def whitetails(k):
    k.face = k.lin([(0, "#1d211b"), (1, "#33362a")])
    k.add(firs(0, 300, 120, 40, 120, "#12160f", 15), rect(78, 36, 222, 76, "#c4c4c0", opacity=.94), dots(0, 300, 118, 148, ("#8a8a78", "#c8c8b8", "#5a5a44"), 120, 2.2), fit("motifs.whitetail", 40, 74, h=104))
    header(k, WHITE, 152)
    number(k, k.number(5), "WU", 80, 290)
    tag(k, "Whitetails Unlimited", WHITE, 150, x=150)


@wisconsin("Spay, Neuter, Adopt")
def spay(k):
    k.face = k.lin([(0, "#9fccee"), (.7, "#d4e9f6"), (1, "#eef6f4")])
    k.add(path("M0 110C80 104 200 104 300 98V150H0Z", "#3f8a3c"), "".join(path(f"M{x} 150C{x + 30} 130 {x + 60} 118 {x + 90} 108", "none", stroke="#2a6a2c", sw=3) for x in range(-60, 300, 26)), path("M0 108C60 100 180 104 300 94", "none", stroke="#2f5a34", sw=3))
    k.add(path("M22 100C18 74 26 56 34 48L28 20C34 20 42 30 44 38H52C56 30 64 22 70 24L62 50C68 62 66 80 62 100Z", "#c8905a", stroke="#5a3a1c", sw=1.2), path("M36 56C40 70 54 70 58 56L52 72C48 76 44 76 42 72Z", "#f4e8d8"), circle(39, 50, 2.4, INK), circle(55, 50, 2.4, INK), ellipse(47, 62, 4, 3, INK))
    k.add(path("M10 116C6 100 12 90 18 88L16 78L24 84H30L38 78L36 90C42 100 42 112 38 118Z", "#8a8378", stroke="#3a352c", sw=1), path("M14 96L22 98M12 104L20 106M34 98L38 96", "none", stroke="#3a352c", sw=1.4), circle(22, 92, 1.8, "#b8d84c", stroke=INK, sw=.6), circle(31, 92, 1.8, "#b8d84c", stroke=INK, sw=.6))
    k.add(path("M44 118C40 108 44 100 50 98L46 84C52 84 54 92 55 96L60 82C64 86 62 94 60 98C68 102 70 112 66 118Z", WHITE, stroke="#9a9a98", sw=1), circle(53, 105, 1.6, "#c8303c"), circle(61, 105, 1.6, "#c8303c"))
    header(k, INK)
    number(k, k.number(5) + "A", "", 78, 288)
    k.over(lab(150, 138, "SPAY-NEUTER-ADOPT", 14, WHITE, 152, NARROW, "700", style="italic", stroke="#1f4a24", sw=1.6))


@wisconsin("Operating Engineers Local 139")
def engineers(k):
    y = "#f7c21c"
    k.face = "#0d0c0c"
    k.add(rect(0, 34, 300, 81, y))
    k.add(ellipse(42, 76, 33, 21, INK), ellipse(42, 76, 30.4, 18.4, y), ellipse(42, 76, 29, 17, INK), rows(42, ("ENGINEERS", 70, 9, 42, y), ("LOCAL 139", 88, 9, 40, y)), circle(42, 76, 4, y), "".join(g(line(0, 0, 0, -6, y, 1), 42, 76, 1, rotate=a) for a in range(0, 360, 45)))
    k.add(path("M20 28V20L28 14H36V20L46 22V28Z", y), circle(26, 29, 3.4, y), circle(40, 29, 3.4, y), path("M14 28L20 24V28Z", y), path("M284 28H266V22H274L280 24ZM268 22L256 10L250 16L254 20", "none", stroke=y, sw=2.6, join="round"), circle(270, 29, 2.6, y), circle(281, 29, 2.6, y))
    header(k, y, 152, 29, 148, 21)
    number(k, k.number(5), "EG", 80, 290)
    k.over(lab(152, 137, "OPERATING ENGINEERS", 14, y, 156, NARROW, "700"))
