"""Alabama's military and veteran plates, drawn against the Department of
Revenue's plate gallery. Most share one layout: a red band with ALABAMA in
white across the top, the emblem or medal at the left of a black serial, and a
black band below with a waving flag, the plate's words and a lettered Heart of
Dixie. Service emblems are redrawn as generic seals, wings and anchors in the
right colours; medals carry their real ribbon stripes and pendant shape."""

import math

from al import INK, al, alabama_shape, bands, dixie, head, heart, number
from kit import OLDSERIF, SANS, SCRIPT, SERIF, circle, ellipse, g, line, path, poly, rect, star, text

RED = "#9c2417"      # the brick red of the service plates
BRIGHT = "#b3271a"   # the brighter red of the medal and campaign plates
BLACK = "#0d0b12"
NAVY = "#1c1a6e"
WHITE = "#ffffff"
FACE = "#f0f1f1"

# ------------------------------------------------------------------ lettering on a circle

_ADV = {
    SANS: dict(zip("ABCDEFGHIJKLMNOPQRSTUVWXYZ", (.69, .7, .74, .74, .65, .59, .76, .74, .29, .56, .72, .59, .91, .74, .78,
                                                  .67, .78, .72, .65, .61, .74, .63, .94, .67, .67, .65))),
    OLDSERIF: dict(zip("ABCDEFGHIJKLMNOPQRSTUVWXYZ", (.72, .67, .72, .72, .67, .61, .78, .78, .39, .5, .78, .67, .94, .72, .78,
                                                      .61, .78, .72, .56, .67, .72, .72, 1.0, .72, .72, .67))),
}


def arc(cx, cy, r, body, mid, size, fill, family=SANS, weight="800", up=True, ls=0.0):
    """Letters set one by one round a circle, centred on the angle `mid`
    (degrees, -90 is the top). `up` reads clockwise with the feet inward;
    otherwise anticlockwise with the feet outward, for the bottom of a seal.
    r is the baseline's radius."""
    table = _ADV[family]
    adv = [(table.get(c, .5 if c.isdigit() else .28) * size) + ls for c in body]
    pos, out = -sum(adv) / 2, ""
    for c, a in zip(body, adv):
        d = math.degrees((pos + a / 2) / r)
        pos += a
        if c == " ":
            continue
        ang = mid + d if up else mid - d
        x, y = cx + r * math.cos(math.radians(ang)), cy + r * math.sin(math.radians(ang))
        out += (f'<text transform="translate({x:.2f} {y:.2f}) rotate({ang + 90 if up else ang - 90:.1f})">{c}</text>')
    return (f'<g font-family="{family}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="middle">{out}</g>')


def rope(cx, cy, r, gold, dark, sw, n=48):
    """A twisted rope ring: a gold ring with slanted dark strands."""
    out = circle(cx, cy, r, "none", stroke=gold, sw=sw)
    d = ""
    for i in range(n):
        a = 2 * math.pi * i / n
        b = a + sw / r * .8
        d += (f"M{cx + (r - sw * .48) * math.cos(a):.2f} {cy + (r - sw * .48) * math.sin(a):.2f} "
              f"L{cx + (r + sw * .48) * math.cos(b):.2f} {cy + (r + sw * .48) * math.sin(b):.2f} ")
    return out + path(d, "none", stroke=dark, sw=round(sw * .16, 2))


def flip(body, cx):
    """body and its mirror image about the vertical line x = cx."""
    return body + g(body, 2 * cx, 0, -1, 1)


# ------------------------------------------------------------------ flag, bands, frame

def flag(x, y, s=1, blue="#23264f", red="#c8392c", white="#e9c9b8", pole="#3a3440", stars="#aab0d0"):
    """The waving flag of the bottom band: blue canton at the staff, a fold,
    then the fly dropping away. 34 wide and 28 tall."""
    out = line(1.6, 1.4, 8.6, 27, pole, 1.1) + circle(1.4, 1.2, 1, pole)
    # hoist half: canton over three stripes
    out += path("M4 5 C9 7 14 3 20 3.6 L22 18 C16 20 12 22 7.4 20.8 Z", red)
    for i, t in enumerate((0, 1)):
        y0 = 13.6 + t * 3.2
        out += path(f"M{5.9 + t * .6:.1f} {y0} C11 {y0 + 1.4} 15 {y0 - 1.4} {21.2 + t * .3:.1f} {y0 - 1.7}", "none", stroke=white, sw=1.3)
    out += path("M4 5 C9 7 14 3 20 3.6 L21 11.2 C15 11.4 11 13.8 5.9 12.6 Z", blue)
    for r in range(3):
        for c in range(5):
            out += circle(round(6.4 + c * 3 + r * .6, 1), round(7 + r * 2.1 - c * .5 + (.5 if c < 2 else 0), 1), .42, stars)
    # fly half, behind the fold
    out += path("M20 3.6 C21.4 4 21.6 5.4 22 6.6 C25 5.8 28 7.4 31 8 C33 12 33.4 17 34.6 21 C30.6 21 27 21.4 23.8 23.6 L22 18 Z", red)
    for i in range(4):
        y0 = 9.4 + i * 3.4
        out += path(f"M{22 + i * .4:.1f} {y0} C25.6 {y0 - 1.2} 28.6 {y0 - .2} {32 + i * .6:.1f} {y0 + .4}", "none", stroke=white, sw=1.2)
    out += path("M20.4 3.6 L22 18 L23.8 23.4", "none", stroke="#5a1410", sw=.6)
    return g(out, x, y, s)


def color_flag(x, y, s=1, blue="#1f3f78", red="#c8322e"):
    """The flat two-colour flag of the white plates, on a blue staff: canton,
    open white stripes between red ones, a step at the fold. 40 wide, 35 tall."""
    out = path("M1.6 3.6 L9.6 33.6 L11 33.2 L3.2 3.4 Z", blue) + path("M.6 0 L3.4 2.6 L2.6 5 L.9 3.8 Z", blue)
    out += path("M3.4 4.6 C9 1.4 13 1.4 18.4 2 C19.8 5.4 19 9 20 12.4 C14.6 11.8 11.4 13.4 6.6 15.2 Z", blue)
    for r in range(4):
        for c in range(6):
            sx, sy = 5.8 + c * 2.35 + r * .5 + (r % 2) * .4, 5.6 + r * 2.35 - (c * .55 if c < 4 else 1.7)
            out += circle(round(sx, 1), round(sy, 1), .5, WHITE)
    for i in range(3):
        y0 = 4 + i * 3.7
        out += path(f"M20.4 {y0} C24 {y0 - 1.2} 27 {y0 - 1} 30 {y0 + .7} L30 {y0 + 2.4} C27 {y0 + .8} 24 {y0 + .6} 20.6 {y0 + 1.8} Z", red)
    for i in range(3):
        y0, x0 = 16.2 + i * 3.5, 7.2 + i * .9
        out += path(f"M{x0} {y0} C12.6 {y0 - 3.6} 17 {y0 - 2.6} 22 {y0 - 2} C25 {y0 - 2} 27.6 {y0 - 2.8} 30.2 {y0 - 1.6} "
                    f"L30.2 {y0 + .2} C27.6 {y0 - 1} 25 {y0 - .2} 22 {y0 - .3} C17 {y0 - .9} 12.6 {y0 - 1.9} {x0 + .4} {y0 + 1.5} Z", red)
    for i in range(7):
        y0 = 5.4 + i * 3.1
        out += path(f"M30.6 {y0} C33 {y0 + .7} 35 {y0 - .1} 37 {y0 + .1} L37.2 {y0 + 1.7} C35 {y0 + 1.5} 33 {y0 + 2.2} 30.7 {y0 + 1.5} Z", red)
    return g(out, x, y, s)


def state_flag(x, y, s=1, c="#a8281c"):
    """Alabama's crimson saltire on a white flag with cords, 30 wide, 28 tall."""
    out = path("M5.6 3 C9 6.4 12.6 3.4 17 4.4 C21 5.2 22 2.4 25.6 1.4 C26 7 27 11.6 28.4 17.2 C25 19.6 21.4 18.6 18 17.6 C14.6 16.6 12.4 18 9.8 17.8 Z",
               WHITE, stroke=c, sw=.8, join="round")
    out += path("M6 3.6 C12 6 16 12 20.6 14.8 C23.4 16.4 26 16 28.2 15.4 L28 17.8 C24.4 19.4 21 18.4 18.4 16.4 C14.6 13.4 11 8.6 6.4 6.4 Z", c)
    out += path("M25.8 1.2 C22.6 3 20.6 7.2 18.2 9.6 C15 12.8 11.4 11.6 9.2 16.2 L9.8 18.2 C12 13.8 16 14.4 19 11.6 C22 8.8 23.4 5.2 26 3.6 Z", c)
    out += line(3.8, 1.8, 10.6, 27.6, c, 1.5) + circle(3.6, 1.6, 1.3, c)
    out += path("M3.4 3 C-.6 6 1.4 9 3.6 12 C5.2 14.6 5 18.4 2.6 20.6 M4.6 8 C8 9 11.6 13 12 17 C12.6 20 12.6 22.6 10.8 24.6", "none", stroke=c, sw=.7, cap="round")
    out += circle(2.4, 20.8, .8, c) + circle(10.7, 24.8, .8, c)
    return g(out, x, y, s)


def banded(k, words, top=RED, bottom=BLACK, size=16, x=148, y=138, serial=(64, 288), flag_at=(17, 119.4), heart_at=(265, 131.6), **kw):
    """The shared layout: bands, header, serial, flag, words and heart."""
    k.face = kw.pop("face", FACE)
    bands(k, top, bottom, 38, 118.5)
    head(k, WHITE, 28.6, 26.5)
    if serial:
        number(k, serial[0], serial[1], 114.4, 71)
    k.over(flag(flag_at[0], flag_at[1], .86), dixie(heart_at[0], heart_at[1], .93, "#c02a20" if top != RED else "#ab2a1e"))
    rows = words if isinstance(words, tuple) else (words,)
    fit = kw.pop("fit", 168)
    if len(rows) == 1:
        k.tag(rows[0], y, size, WHITE, x=x, fit=fit, ls=kw.pop("ls", .3), weight="800")
    else:
        for i, row in enumerate(rows):
            k.tag(row, 129.6 + i * 10.4, size, WHITE, x=x, fit=fit, ls=.3, weight="800")


# ------------------------------------------------------------------ service emblems, each in its own box

def delta():
    """Space Force: a silver-edged black delta with grey facets and a four-point star, over USSF."""
    out = path("M205 28 L322 382 L205 308 L88 382 Z", "#a2a4a6")
    out += path("M205 66 L303 356 L205 292 L107 356 Z", "#0c0c0e")
    half = path("M196 110 L128 330 L176 296 L190 240 Z", "#8d8f92") + path("M176 296 L128 330 L200 284 L188 268 Z", "#b9bbbd")
    out += flip(half, 205)
    out += path("M205 238 C207 252 209 255 223 257 C209 259 207 262 205 276 C203 262 201 259 187 257 C201 255 203 252 205 238 Z", "#f1f2f3")
    out += path("M42 416 L42 458 C42 474 48 480 62 480 L84 480 C98 480 104 474 104 458 L104 416 "
                "M190 421 L140 421 C120 421 120 448 140 448 L172 448 C192 448 192 480 172 480 L118 480 "
                "M280 421 L230 421 C210 421 210 448 230 448 L262 448 C282 448 282 480 262 480 L208 480 "
                "M370 421 L304 421 L304 486 M310 451 L354 451", "none", stroke="#0c0c0e", sw=13, join="round")
    return out + text(400, 430, "TM", 17, "#0c0c0e", "700", SANS)


def eagle_globe_anchor():
    """Marine Corps: an eagle with spread wings standing on a globe crossed by a roped anchor, in silver and gold."""
    gold, dk, silver, pale = "#a8854a", "#3a2a24", "#85757a", "#b9adb0"
    # anchor behind the globe: shank and stock at upper right, arms sweeping round lower left
    out = path("M60 250 C36 330 70 430 190 474 C216 478 244 470 262 446", "none", stroke=dk, sw=30, cap="round")
    out += path("M60 250 C36 330 70 430 190 474 C216 478 244 470 262 446", "none", stroke=gold, sw=18, cap="round")
    out += path("M150 226 L58 238 L60 262 L92 268 L84 318 Z", gold, stroke=dk, sw=6, join="round")
    out += path("M264 440 L170 432 L196 462 L186 500 Z", gold, stroke=dk, sw=6, join="round")
    out += line(300, 300, 402, 226, dk, 30) + line(300, 300, 402, 226, gold, 18)
    out += line(326, 208, 384, 330, dk, 26, cap="butt") + line(328, 212, 382, 326, gold, 15, cap="butt")
    out += circle(326, 206, 17, gold, stroke=dk, sw=6) + circle(385, 332, 17, gold, stroke=dk, sw=6)
    out += circle(414, 218, 22, "none", stroke=dk, sw=16) + circle(414, 218, 22, "none", stroke=gold, sw=7)
    # the globe with the Americas
    out += circle(232, 326, 106, dk) + circle(232, 326, 100, silver)
    out += path("M138 292 C196 268 268 268 326 292 M132 326 C196 312 268 312 332 326 M138 360 C196 356 268 356 326 360 "
                "M232 226 C196 270 196 382 232 426 M232 226 C276 270 276 382 232 426", "none", stroke="#5c4c50", sw=5)
    out += path("M170 248 C196 230 244 226 268 238 L262 262 L238 268 L232 288 L214 292 L208 310 L228 322 L222 330 C202 326 188 306 182 286 "
                "C170 280 162 266 170 248 Z", "#d2ae62", stroke=dk, sw=3)
    out += path("M236 326 C262 318 290 330 312 344 C308 368 292 380 284 400 C274 416 262 422 252 420 C250 396 240 380 230 362 Z",
                "#c39a50", stroke=dk, sw=3)
    out += path("M152 270 C160 256 176 244 190 238", "none", stroke=pale, sw=8, cap="round")
    # the rope, fouled round the anchor
    rope_d = "M40 306 C14 350 40 426 78 468 C100 496 140 506 160 482 M404 240 C442 226 436 184 408 190"
    out += path(rope_d, "none", stroke=dk, sw=15, cap="round") + (
        f'<path d="{rope_d}" fill="none" stroke="#c9a968" stroke-width="8" stroke-dasharray="9 5"/>')
    # the eagle
    wing = path("M208 122 C190 98 172 90 150 98 C126 116 82 150 46 160 C54 170 74 170 90 166 C94 178 114 176 122 170 C130 182 148 178 154 170 "
                "C164 182 184 178 190 166 L208 172 Z", silver, stroke=dk, sw=6, join="round")
    wing += path("M176 108 C160 126 140 142 96 160 M190 118 C178 136 160 152 128 166 M200 132 C190 148 178 158 160 166", "none", stroke=dk, sw=4.5, cap="round")
    wing += path("M160 104 C140 122 112 142 78 156", "none", stroke=pale, sw=5, cap="round")
    out += flip(wing, 224)
    out += path("M206 118 C212 104 236 104 242 118 L250 176 L268 226 C250 236 198 236 180 226 L198 176 Z", silver, stroke=dk, sw=6, join="round")
    out += path("M212 140 L236 140 M210 156 L240 156 M208 172 L242 172 M206 190 L198 222 M224 188 L224 226 M242 190 L252 222", "none", stroke=dk, sw=4, cap="round")
    out += path("M204 118 C198 94 198 72 214 64 C232 56 248 70 244 92 C242 104 242 112 244 120 Z", pale, stroke=dk, sw=6, join="round")
    out += path("M210 68 C196 66 186 76 188 90 L200 84 L208 86 Z", gold, stroke=dk, sw=4, join="round") + circle(214, 78, 3.6, dk)
    return out


def winged_star():
    """Air Force: blue swept wings in three bands and a star with a blue disc, edged in silver."""
    s, b = "#8f949c", "#22267f"
    base = path("M78 66 L30 154 L44 178 L52 182 L80 246 L92 254 L98 274 L134 348 L206 386 L300 386 L300 324 L142 206 Z", s)
    base += path("M156 436 L200 384 L300 384 L300 542 L232 488 L244 474 L204 480 Z", s)
    feathers = path("M79 88 L48 148 L132 202 Z", b) + path("M45 164 L130 214 L286 330 L286 348 L276 352 L82 238 L58 188 Z", b)
    feathers += path("M96 256 L270 360 L262 376 L208 376 L142 340 Z", b)
    feathers += path("M176 437 L214 398 L254 414 L238 458 L208 464 Z", b)
    out = flip(base, 300) + flip(feathers, 300)
    out += star(300, 412, 86, "#a4a8af", .42, stroke="#6a6f78", sw=2.5)
    out += path("M300 330 L300 412 L222 386 M300 412 L252 478 M300 412 L348 478 M300 412 L378 386", "none", stroke="#d2d5da", sw=3.5)
    out += circle(300, 412, 25, b, stroke="#dfe2e6", sw=4)
    return out + path("M250 484 L300 460 L350 484 L300 524 Z", b)


def army_shield():
    """The field of an army seal: breastplate over crossed arms, two flags, a red cap on a sword, cannonballs and 1775."""
    gold, dk = "#c39b2c", "#5e4711"
    out = ""
    # flags either side
    out += path("M206 158 C170 168 130 196 112 236 C104 262 110 288 104 316 C128 296 150 330 192 316 L196 300 Z", WHITE)
    for i in range(3):
        out += path(f"M{107 + i * 2} {304 - i * 15} C130 {286 - i * 15} 150 {314 - i * 15} {190 - i * 2} {302 - i * 15}", "none", stroke="#c8322e", sw=7)
    out += path("M206 158 C170 168 130 196 112 236 C108 248 107 258 107 268 C130 252 150 276 188 262 Z", "#2a3a7c")
    for x, y in ((184, 184), (164, 192), (146, 206), (130, 224), (180, 206), (162, 214), (146, 230), (124, 246), (180, 228), (162, 238), (144, 252), (178, 250)):
        out += star(x, y, 6, WHITE)
    out += path("M294 158 C330 168 370 196 388 236 C396 262 390 288 396 316 C372 296 350 330 308 316 L304 300 Z", "#f7f7fa", stroke="#8a93b4", sw=2)
    out += path("M330 226 C346 236 360 236 376 228 C378 252 378 268 372 286 C354 296 344 282 328 286 Z", "#2c3a86")
    out += path("M326 206 C344 214 362 214 378 206", "none", stroke="#c8322e", sw=7, cap="round")
    # crossed pike, sword and musket
    out += line(178, 178, 254, 300, "#17120e", 9) + line(316, 178, 246, 300, "#17120e", 9) + line(247, 170, 247, 296, "#17120e", 8)
    out += path("M168 168 L190 170 L182 190 Z M306 166 L328 164 L314 190 Z", "#17120e")
    out += path("M222 210 C222 178 232 160 250 164 C266 168 274 186 272 210 C256 216 238 216 222 210 Z", "#cf3a2c", stroke="#7a1a12", sw=3)
    # motto scroll
    out += path("M182 130 C216 108 284 108 318 130 L308 156 C280 138 220 138 192 156 Z", "#f3e7c0", stroke=dk, sw=3)
    out += path("M204 134 C228 122 272 122 296 134", "none", stroke="#4a4a4a", sw=5)
    # drapes and breastplate
    out += path("M196 316 C166 296 142 312 118 356 C128 366 136 372 150 372 C158 350 176 342 200 346 Z", gold, stroke=dk, sw=4, join="round")
    out += path("M304 316 C334 296 362 312 398 356 C388 366 376 372 364 370 C352 350 326 342 300 346 Z", gold, stroke=dk, sw=4, join="round")
    out += path("M200 300 C216 292 224 300 234 308 L266 308 C276 300 284 292 300 300 C304 324 296 346 290 362 C296 380 298 394 300 412 L200 412 "
                "C202 394 204 380 210 362 C204 346 196 324 200 300 Z", gold, stroke=dk, sw=4.5, join="round")
    out += path("M250 312 L250 360 M212 362 C236 372 264 372 288 362 M216 324 C222 344 240 346 248 332 M284 324 C278 344 260 346 252 332 "
                "M222 376 L218 406 M240 380 L238 408 M260 380 L262 408 M278 376 L282 406", "none", stroke=dk, sw=4, cap="round")
    # cannonballs and mortars
    for x, y in ((156, 394), (184, 394), (170, 370), (320, 388), (344, 388), (320, 368), (344, 368)):
        out += circle(x, y, 14, "#14110f")
    return out + text(250, 442, "1775", 34, "#a83226", "800", SERIF)


def army_seal():
    """A blue field in a gold lettered ring, r=224 about (250, 285)."""
    cx, cy = 250, 285
    out = circle(cx, cy, 226, "#a5851d") + circle(cx, cy, 220, "#c9a83a", stroke="#8a6d14", sw=4)
    out += circle(cx, cy, 170, "#4f97c4", stroke="#6e5510", sw=5) + g(army_shield(), 25, 25, .9, .9)
    out += arc(cx, cy, 180, "DEPARTMENT OF THE ARMY", -90, 36, "#17120c", OLDSERIF, "700", ls=1)
    out += arc(cx, cy, 208, "UNITED STATES OF AMERICA", 90, 34, "#17120c", OLDSERIF, "700", up=False, ls=1.6)
    return out + circle(cx - 193, cy + 10, 6, "#17120c") + circle(cx + 193, cy + 10, 6, "#17120c")


def navy_seal():
    """A navy ring edged in gold rope round an eagle over an anchor, r=235 about (286, 294)."""
    cx, cy, gold = 286, 294, "#d9bd55"
    out = circle(cx, cy, 234, NAVY) + rope(cx, cy, 226, gold, "#9a7a1c", 17, 72)
    out += circle(cx, cy, 166, WHITE)
    # chain ring
    out += circle(cx, cy, 158, "none", stroke="#8a7428", sw=16)
    out += (f'<circle cx="{cx}" cy="{cy}" r="158" fill="none" stroke="{gold}" stroke-width="11" stroke-dasharray="19 8.6"/>'
            f'<circle cx="{cx}" cy="{cy}" r="158" fill="none" stroke="#fff" stroke-width="3" stroke-dasharray="10 17.6" stroke-dashoffset="-4.4"/>')
    out += arc(cx, cy, 180, "UNITED STATES NAVY", -90, 44, "#e8d88c", OLDSERIF, "700", ls=5)
    out += arc(cx, cy, 211, "1775", 90, 44, "#e8d88c", OLDSERIF, "700", up=False, ls=4)
    for a in (176, 4, 118, 62):
        out += star(round(cx + 196 * math.cos(math.radians(a)), 1), round(cy + 196 * math.sin(math.radians(a)), 1), 11, "#e8d88c")
    # arrows fanned above the eagle
    for a, r0 in ((-128, 84), (-114, 74), (-102, 70), (-90, 68), (-78, 70), (-66, 74), (-52, 84)):
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
        x0, y0 = cx + r0 * c, cy - 6 + r0 * s
        r1 = 142 if a % 2 == 0 else 136
        out += poly([(x0 - 3 * s, y0 + 3 * c), (cx + r1 * c - 6 * s, cy - 6 + r1 * s + 6 * c), (cx + r1 * c + 6 * s, cy - 6 + r1 * s - 6 * c), (x0 + 3 * s, y0 - 3 * c)], "#1a1826")
    # anchor lying behind
    out += path("M196 352 L400 372", "none", stroke="#c9ad4c", sw=11) + path("M212 322 L182 350 L206 388", "none", stroke="#c9ad4c", sw=13, join="round")
    out += circle(392, 356, 20, "none", stroke="#c9ad4c", sw=9) + line(352, 336, 346, 398, "#c9ad4c", 10)
    # eagle, wings raised
    wing = path("M254 300 C244 268 236 242 214 230 C196 222 178 214 170 204 C166 232 170 262 180 284 C190 312 214 330 250 338 Z", "#1b1418")
    wing += path("M182 226 C188 254 202 286 238 310 M178 250 C186 278 206 306 240 324 M200 232 C210 256 224 282 246 298", "none", stroke="#6d5a50", sw=3.4, cap="round")
    out += flip(wing, 281)
    out += path("M252 372 C250 396 262 410 281 412 C300 410 312 396 310 372 Z M240 376 C232 392 240 398 252 396 M322 376 C330 392 322 398 310 396", "#1b1418")
    out += path("M248 300 L314 300 L314 352 C308 370 294 376 281 382 C268 376 254 370 248 352 Z", "#b8372c", stroke="#1b1418", sw=3)
    for i in range(4):
        out += rect(256 + i * 14.4, 318, 6, 52, "#f3e3dc")
    out += path("M248 296 L314 296 L314 320 L248 320 Z", "#262a78")
    out += path("M262 298 C256 274 262 252 278 246 C296 242 306 256 304 274 L306 298 C292 292 276 292 262 298 Z", "#f7f7f5", stroke="#1b1418", sw=3.4, join="round")
    out += path("M264 256 C254 256 248 264 250 276 C256 272 262 272 268 272 Z", "#e0a92c", stroke="#1b1418", sw=2.4) + circle(274, 260, 3.4, "#1b1418")
    return out


def anchor_upright(cx, top, h, c, dk, sw=1):
    """A straight admiralty anchor, h tall."""
    s = h / 100
    d = "M0 14 L0 92 M-24 24 L24 24 M-36 62 C-32 84 -18 94 0 94 C18 94 32 84 36 62"
    fl = "M-46 72 L-38 50 L-24 68 Z M46 72 L38 50 L24 68 Z"
    out = path(d, "none", stroke=dk, sw=13) + circle(0, 7, 7, "none", stroke=dk, sw=8) + path(fl, dk, stroke=dk, sw=5, join="round")
    out += path(d, "none", stroke=c, sw=8) + circle(0, 7, 7, "none", stroke=c, sw=4.4) + path(fl, c)
    return g(out, cx, top, round(s, 3))


def merchant_marine():
    """A black eagle with drooping wings perched on a rope-ringed seal with an anchor on a striped shield."""
    cx, cy = 273, 352
    out = circle(cx, cy, 176, WHITE) + rope(cx, cy, 172, "#dcae35", "#7a5a10", 15, 60) + circle(cx, cy, 163, "none", stroke="#8a6a1c", sw=2)
    out += arc(cx, cy, 129, "UNITED", 203, 31, "#1a1720", SANS, "800", ls=1.5)
    out += arc(cx, cy, 129, "STATES", -23, 31, "#1a1720", SANS, "800", ls=1.5)
    out += arc(cx, cy, 151, "MERCHANT MARINE", 90, 33, "#1a1720", SANS, "800", up=False, ls=1.5)
    # shield
    rest, out = out, ""
    sh = "M176 262 C192 272 206 262 214 256 L334 256 C342 262 356 272 372 262 C368 290 376 330 372 366 C366 410 318 418 273 446 C228 418 180 410 176 366 C172 330 180 290 176 262 Z"
    out += path(sh, "#b13426", stroke="#3a3440", sw=5)
    for i in range(6):
        x = 203 + i * 28
        out += rect(x - 3, 318, 6, 92 if i in (0, 5) else 104 if i in (1, 4) else 116, WHITE)
    out += path("M178 264 C192 272 206 262 214 257 L334 257 C342 262 356 272 370 264 C368 284 370 300 371 318 L175 318 C176 300 178 284 178 264 Z", "#25235f")
    out += anchor_upright(273, 276, 148, "#e3a92e", "#7a4d10")
    out = rest + g(out, 273 * .1, 256 * .1, .9)
    # eagle
    wing = path("M273 96 C254 82 226 64 194 66 C166 70 144 98 124 128 C102 162 78 184 50 206 L86 200 L78 212 L112 196 L108 208 L142 190 L140 202 L172 184 "
                "L172 196 L202 182 L206 194 L226 188 L240 222 L273 232 Z", "#1a1115")
    wing += path("M196 84 C170 118 140 158 104 188 M210 96 C186 130 160 160 136 184 M222 110 C204 140 186 162 168 182 M232 130 C222 150 212 166 202 178",
                 "none", stroke="#4d3a3c", sw=4, cap="round")
    out += flip(wing, 273)
    out += path("M226 218 C214 230 216 252 230 260 L252 262 L262 244 L284 244 L294 262 L316 260 C330 252 332 230 320 218 Z", "#1a1115")
    out += path("M232 254 L228 266 M242 258 L240 270 M252 258 L252 270 M294 258 L294 270 M304 258 L306 270 M314 254 L318 266", "none", stroke="#d9a42c", sw=5, cap="round")
    out += path("M250 88 C254 70 272 64 286 70 C304 78 306 98 302 116 L306 138 L292 128 L284 142 L274 128 L264 134 C258 118 246 106 250 88 Z", "#fbfbfa",
                stroke="#1a1115", sw=4, join="round")
    out += path("M252 74 C240 72 232 80 236 98 C242 92 250 92 256 90 Z", "#e8b32c", stroke="#1a1115", sw=3, join="round") + circle(264, 82, 3.8, "#1a1115")
    return out


def cg_mark(cx, cy, s=1, c="#ecebea", dk="#26212c"):
    """Crossed anchors behind a lettered ring and striped shield, 168 across at s=1."""
    d = "M0 -92 L0 70 M-22 -72 L22 -72 M-34 40 C-30 62 -16 72 0 72 C16 72 30 62 34 40"
    fl = "M-44 50 L-36 24 L-20 46 Z M44 50 L36 24 L20 46 Z"
    a = (path(d, "none", stroke=dk, sw=22) + path(fl, dk, stroke=dk, sw=8) + circle(0, -98, 11, "none", stroke=dk, sw=14) +
         path(d, "none", stroke=c, sw=14) + path(fl, c, stroke=c, sw=2) + circle(0, -98, 11, "none", stroke=c, sw=7))
    out = g(a, 0, 0, rotate=43) + g(a, 0, 0, rotate=-43)
    out += circle(0, 0, 57, dk) + circle(0, 0, 53, c) + circle(0, 0, 33, dk) + circle(0, 0, 30, c)
    out += arc(0, 0, 37.5, "UNITED STATES COAST GUARD", -90, 13.5, dk, SANS, "800", ls=-.6) + arc(0, 0, 48, "1790", 90, 14, dk, SANS, "800", up=False)
    out += path("M-22 -18 L22 -18 L22 4 C20 18 8 22 0 27 C-8 22 -20 18 -22 4 Z", "#c93c30", stroke=dk, sw=2)
    for x in (-13, -4.4, 4.2, 12.8):
        out += rect(x - 1, -6, 3, 24, WHITE)
    return g(out + rect(-22, -18, 44, 13, "#27317c"), cx, cy, s)


def coast_guard():
    """A slanted black bar and red bar with crossed anchors, 560 square."""
    return (path("M212 62 L250 62 L62 505 L24 505 Z", BLACK) + path("M278 62 L526 62 L338 505 L90 505 Z", RED) + cg_mark(296, 299, .92))


def minuteman(c, hi):
    """A militiaman standing by a plough, musket in hand, 84 wide and 212 tall."""
    out = path("M30 24 C28 8 38 0 50 2 C60 4 64 14 62 24 L70 26 L58 32 C58 42 54 46 48 48 C38 48 32 42 32 32 L22 28 Z", c)              # hat and face
    out += path("M38 46 L58 46 C72 52 76 64 76 82 L74 112 L64 112 L66 84 L62 80 L64 120 C70 126 66 134 64 138 L62 184 L74 194 L74 200 L52 200 L52 150 "
                "L46 138 L40 186 L46 196 L44 202 L20 202 L26 190 L28 142 C22 134 24 122 26 116 L24 90 C16 92 8 84 12 72 C16 58 26 48 38 46 Z", c)
    out += line(82, 30, 58, 128, c, 6) + path("M66 200 L78 128 C86 122 96 120 104 124 L98 134 C92 132 88 136 88 146 L92 200 Z", c)
    out += path("M44 52 L46 112 M56 52 L58 108 M30 66 L34 90 M34 120 L60 120 M36 142 L34 178 M56 142 L56 180", "none", stroke=hi, sw=3.4, cap="round")
    return out


def guard_seal(k, retired_style):
    """Alabama's crimson saltire behind the state's outline and a minuteman, in a grey ring. Two printings:
    the thin serif ring of the banded plates and the heavy sans ring of the white ones."""
    old = retired_style == "serif"
    ink = "#2d2a5c" if old else "#1f2a78"
    cx, cy, ring = 250, 250, "#8f9296"
    cid = k.id(f"guard{len(k.defs)}")
    k.defs.append(f'<clipPath id="{cid}"><circle cx="{cx}" cy="{cy}" r="178"/></clipPath>')
    out = circle(cx, cy, 246, ring, stroke=INK if old else ink, sw=8 if old else 10) + circle(cx, cy, 180, WHITE)
    out += (f'<g clip-path="url(#{cid})">' + line(60, 124, 440, 376, "#b8301f", 52, cap="butt") + line(440, 124, 60, 376, "#b8301f", 52, cap="butt") + "</g>")
    out += circle(cx, cy, 180, "none", stroke=INK if old else "#b8301f", sw=6 if old else 8)
    out += alabama_shape(168, 104, 5.7, ring, None if old else ink, None if old else .7)
    out += g(minuteman("#15131a" if old else ink, "#77797f" if old else "#aeb4d0"), 210, 122, 1.0)
    fam = OLDSERIF if old else SANS
    out += arc(cx, cy, 192, "ALABAMA", -90, 60 if old else 54, ink, fam, "400" if old else "800", ls=6 if old else 3)
    out += arc(cx, cy, 236 if old else 232, "NATIONAL GUARD", 90, 57 if old else 53, ink, fam, "400" if old else "800", up=False, ls=2 if old else 1)
    for sx in (-1, 1):
        for dy in ((-2,) if old else (-54, -8)):
            out += star(cx + sx * (212 - abs(dy) * .1), cy + dy, 21 if old else 15, "#c4352a")
    return out


def place(k, body, x, y, s):
    k.add(g(body, x, y, round(s, 4)))


def draw_emblem(k, name):
    """Each service emblem at its place left of the serial."""
    if name == "space":
        place(k, delta(), 1.4, 38, 1 / 7.6)
    elif name == "marines":
        place(k, eagle_globe_anchor(), 2.4, 45.2, 1 / 8)
    elif name == "air":
        place(k, winged_star(), 3, 43.4, 1 / 10.2)
    elif name == "army":
        place(k, army_seal(), 2.6, 38.5, 1 / 8.4)
    elif name == "navy":
        place(k, navy_seal(), 1.8, 40.4, 1 / 9.05)
    elif name == "merchant":
        place(k, merchant_marine(), .4, 39.6, 1 / 8.6)
    elif name == "coast":
        place(k, coast_guard(), 1.6, 48, 1 / 9.4)
    elif name == "guard":
        place(k, guard_seal(k, "serif"), 3.4, 49.5, 1 / 9)


SERVICE = {
    "US Space Force": ("space", "U.S. SPACE FORCE™", 14.4),
    "US Marine Corps": ("marines", "U.S. MARINE CORPS", 17),
    "US Navy": ("navy", "U. S. NAVY", 12.6),
    "US Merchant Marine": ("merchant", "U. S. MERCHANT MARINE", 12.6),
    "US Coast Guard": ("coast", "U. S. COAST GUARD", 12.6),
    "US Army": ("army", "U. S. ARMY", 12.6),
    "US Air Force": ("air", "U. S. AIR FORCE", 12.6),
}
for branch, emblem in (("Air Force", "air"), ("National Guard", "guard"), ("Army", "army"), ("Coast Guard", "coast"),
                       ("Merchant Marine", "merchant"), ("Navy", "navy"), ("Marine Corps", "marines")):
    SERVICE[f"Disabled Veteran US {branch}"] = (emblem, "DISABLED VETERAN", 17.6)
    if branch != "Merchant Marine":
        SERVICE[f"Armed Forces Retired US {branch}"] = (emblem, "U.S. ARMED FORCES RETIRED", 11.6)


def service(design, emblem, words, size):
    @al(design)
    def fn(k):
        banded(k, words, size=size, y=138.4 if size > 15 else 137.6)
        draw_emblem(k, emblem)
    return fn


for _design, _row in SERVICE.items():
    service(_design, *_row)


# ------------------------------------------------------------------ medals, campaigns and the white-face plates

def ribbon_drape(stripes, x=12, y=41, w=26, h=26):
    """A medal ribbon hanging from the band: equal vertical stripes, w wide, h tall, narrowing to a clasp."""
    n = len(stripes)
    out = "".join(rect(x + i * w / n, y, w / n + .2, h, c) for i, c in enumerate(stripes))
    return out + rect(x, y, w, h, "none", stroke="#5a5a5a", sw=.5) + rect(x + w / 2 - 3, y + h, 6, 4, "#b8902a")


def pendant(kind, cx=25, cy=88, metal="#c8902a", dark="#6a4a10"):
    if kind == "star":
        return star(cx, cy, 16, metal, .44, stroke=dark, sw=.8) + star(cx, cy, 6, "#e8e8ec", .44)
    if kind == "bronze_star":
        return star(cx, cy, 16, "#b87a3a", .44, stroke="#5a3a10", sw=.8) + star(cx, cy, 5, "#d8a050", .44)
    if kind == "disc":
        return circle(cx, cy, 15, metal, stroke=dark, sw=1) + circle(cx, cy, 11, "none", stroke=dark, sw=.8) + star(cx, cy, 6, dark, .45)
    if kind == "compass":
        out = "".join(g(path("M0 -17L3 -4L0 0L-3 -4Z", metal, stroke=dark, sw=.4), cx, cy, rotate=a) for a in range(0, 360, 45))
        out += "".join(g(path("M0 -11L2 -3L0 0L-2 -3Z", "#a87a2a"), cx, cy, rotate=a) for a in range(22, 360, 45))
        return out + circle(cx, cy, 4, "#e8c060", stroke=dark, sw=.5)
    if kind == "heart":
        h = "M0 15C-12 6 -15 -2 -12 -8C-9 -13 -3 -12 0 -7C3 -12 9 -13 12 -8C15 -2 12 6 0 15Z"
        return g(path(h, "#c8a040", stroke=dark, sw=.8) + g(path(h, "#5a1a6a"), 0, 1, .74) + circle(0, -1, 4, "#c8a040"), cx, cy)
    if kind == "cross":
        arm = "M-4 -4L-6 -17H6L4 -4Z"
        out = "".join(g(path(arm, "#b07a3a", stroke="#4a2a10", sw=.6), cx, cy, rotate=a) for a in (0, 90, 180, 270))
        out += g(path("M-14 -2C-6 -4 6 -4 14 -2L14 2C6 4 -6 4 -14 2Z", "#d8a860"), cx, cy, rotate=45)
        return out + circle(cx, cy, 3.4, "#d8a860", stroke="#4a2a10", sw=.5)
    return ""


def medal(k, stripes, kind, x=12):
    k.add(ribbon_drape(stripes, x, h=30), g(pendant(kind, 0, 0), x + 13, 94, 1.3))


def medal_plate(design, words, stripes, kind, top=RED, bottom=BLACK, size=13, rows=None):
    @al(design)
    def fn(k):
        banded(k, rows or words, top, bottom, size=size, y=138.2)
        medal(k, stripes, kind)
    return fn


medal_plate("Operation Inherent Resolve", "OPERATION INHERENT RESOLVE", ("#c8a868", "#3a4a2a", "#141414", "#ffffff", "#c8202a", "#2a6a3a", "#c8a868"), "disc", size=10.4)
medal_plate("Air Medal", "AIR MEDAL", ("#1f2a6a", "#f2b830", "#1f2a6a", "#f2b830", "#1f2a6a"), "compass", size=14)
medal_plate("Silver Star", "SILVER STAR MEDAL", ("#1f3a8a", "#ffffff", "#1f3a8a", "#ffffff", "#c8202a", "#ffffff", "#1f3a8a", "#ffffff", "#1f3a8a"), "star", size=12.6)
medal_plate("Purple Heart", "COMBAT WOUNDED", ("#ffffff", "#5a1a6a", "#5a1a6a", "#5a1a6a", "#ffffff"), "heart", top=NAVY, bottom=NAVY, size=12.6)
medal_plate("Distinguished Flying Cross", "", ("#1f3a8a", "#ffffff", "#c8202a", "#ffffff", "#1f3a8a"), "cross", size=9.6,
            rows=("DISTINGUISHED FLYING", "CROSS"))
medal_plate("Bronze Star", "BRONZE STAR MEDAL", ("#c8202a", "#ffffff", "#1f3a8a", "#ffffff", "#c8202a"), "bronze_star", bottom=NAVY, size=12.6)


def ww2(design, words):
    @al(design)
    def fn(k):
        banded(k, words, size=11.6, y=138.2)
        for i, row in enumerate(("WORLD", "WAR II", "VETERAN")):
            k.add(text(33, 60 + i * 13, row, 11.4, "#c8202a", "800", SANS, fit=46))
    return fn


ww2("WWII European Campaign", "EUROPEAN CAMPAIGN")
ww2("WWII Asiatic Campaign", "ASIATIC PACIFIC CAMPAIGN")
ww2("WWII American Campaign", "AMERICAN CAMPAIGN")
ww2("Battle of the Bulge", "BATTLE OF THE BULGE")


@al("Pearl Harbor Survivor")
def pearl_harbor(k):
    banded(k, "DECEMBER 7, 1941", size=12.6, y=138.2)
    for i, row in enumerate(("PEARL", "HARBOR", "SURVIVOR")):
        k.add(text(32, 63 + i * 13, row, 10.4, "#c8202a", "400", SANS, fit=46))
    k.add(line(10, 72, 54, 74, "#c8202a", 1))


@al("Vietnam Veteran")
def vietnam(k):
    banded(k, "VIETNAM VETERAN", size=12.6, y=138.2)
    k.add(circle(31, 80, 26, "#1f3a8a"), circle(31, 80, 18, "#f2d23a"),
          "".join(rect(14 + i * 9, 66, 4, 28, "#c8202a") for i in range(4)),
          circle(31, 80, 18, "none", stroke="#ffffff", sw=1.2))
    k.add(arc(31, 80, 22, "VIETNAM VETERANS", -90, 5.2, WHITE), arc(31, 80, 22, "OF AMERICA", 90, 5.2, WHITE, up=False))


@al("Operation Iraqi Freedom")
def iraqi_freedom(k):
    banded(k, ("OPERATION IRAQI FREEDOM", "VETERAN"), size=9.4)
    shape = "M14 52L30 44L38 50L50 50L56 62L52 74L58 88L54 104L42 106L30 96L18 92L10 80L8 64Z"
    k.defs.append(f'<clipPath id="{k.id("iq")}"><path d="{shape}"/></clipPath>')
    k.add(f'<g clip-path="url(#{k.id("iq")})">' + "".join(rect(0, 40 + i * 6, 70, 3.4, ("#c8a868", "#8a6a3a", "#5a4a2a", "#e8d8b0")[i % 4]) for i in range(12)) + "</g>",
          path(shape, "none", stroke="#3a2a1a", sw=1))


@al("Operation Enduring Freedom – Afghanistan")
def enduring_freedom(k):
    banded(k, ("OPERATION ENDURING FREEDOM", "AFGHANISTAN VETERAN"), size=9.4)
    shape = "M8 82L18 70L30 66L40 56L54 52L60 58L52 66L50 78L40 88L32 100L20 104L12 96Z"
    k.defs.append(f'<clipPath id="{k.id("af")}"><path d="{shape}"/></clipPath>')
    k.add(f'<g clip-path="url(#{k.id("af")})">' + rect(0, 40, 24, 70, "#141414") + rect(24, 40, 16, 70, "#c8202a") + rect(40, 40, 30, 70, "#2a7a3a") + "</g>",
          path(shape, "none", stroke="#ffffff", sw=1.2))


@al("Legion of Valor")
def legion_of_valor(k):
    banded(k, "LEGION OF VALOR", bottom="#1f3aa8", size=13.6, y=138.2)
    shield = "M8 52H54V80C54 98 40 106 31 110C22 106 8 98 8 80Z"
    k.defs.append(f'<clipPath id="{k.id("lv")}"><path d="{shield}"/></clipPath>')
    k.add(f'<g clip-path="url(#{k.id("lv")})">' + "".join(rect(8 + i * 7.6, 52, 3.8, 60, "#c8202a") for i in range(7)) + rect(8, 52, 46, 14, "#1f2a6a") + "</g>",
          path(shield, "none", stroke="#1f2a6a", sw=2.4), "".join(star(16 + i * 7.5, 59, 2, WHITE) for i in range(5)),
          path("M2 58C-2 70 4 82 10 86M60 58C64 70 58 82 52 86", "none", stroke="#1f2a6a", sw=3, cap="round"))


@al("Korean War")
def korean_war(k):
    banded(k, "NEVER FORGOTTEN", size=13, y=138.2)
    k.add(path("M14 56L30 48L44 52L40 66L50 80L46 98L34 104L26 94L20 76Z", "none", stroke="#9a9a9a", sw=1.2),
          text(30, 72, "KOREAN", 11, "#c8202a", "400", SERIF, fit=50), text(30, 88, "VETERAN", 11, "#c8202a", "400", SERIF, fit=52),
          text(32, 102, "Korea", 7, "#6a6a6a", "400", SCRIPT))


def ribbon_bar(x, y, stripes, w=26, h=9):
    n = len(stripes)
    return "".join(rect(x + i * w / n, y, w / n + .2, h, c) for i, c in enumerate(stripes)) + rect(x, y, w, h, "none", stroke="#6a6a6a", sw=.4)


@al("Global War on Terrorism")
def gwot(k):
    banded(k, "GLOBAL WAR ON TERRORISM", size=11.4, y=138.2)
    k.add(ribbon_bar(8, 62, ("#1f3a8a", "#ffffff", "#c8202a", "#f2b830", "#c8202a", "#ffffff", "#1f3a8a"), 46, 11),
          ribbon_bar(8, 82, ("#f2b830", "#1f3a8a", "#ffffff", "#c8202a", "#ffffff", "#1f3a8a", "#f2b830"), 46, 11))


@al("Desert Shield/Desert Storm")
def desert_storm(k):
    banded(k, "DESERT SHIELD DESERT STORM", size=10.6, y=138.2)
    shield = "M6 48H58V82C58 98 44 106 32 110C20 106 6 98 6 82Z"
    k.defs.append(f'<clipPath id="{k.id("ds")}"><path d="{shield}"/></clipPath>')
    k.add(path(shield, "#1a1a1a"), f'<g clip-path="url(#{k.id("ds")})">' +
          "".join(rect(10 + i * 6.4, 62, 4, 44, c) for i, c in enumerate(("#c8a868", "#141414", "#ffffff", "#2a6a3a", "#c8202a", "#ffffff", "#c8a868"))) + "</g>",
          path(shield, "none", stroke="#c8c8c8", sw=1.4), text(32, 58, "PERSIAN GULF", 5.6, WHITE, "800", SANS, fit=46),
          text(32, 104, "VETERAN", 4.4, WHITE, "800", SANS))


@al("Cold War Veteran")
def cold_war(k):
    banded(k, "• COLD WAR VETERAN •", size=14.6, y=138.6)
    wing = "M30 72C24 62 14 56 4 56C6 60 8 62 10 64C6 64 4 66 4 68C8 68 10 70 10 72C6 72 6 76 8 78C14 78 22 80 30 80Z"
    eagle = path(wing, "#8a8a90", stroke="#3a3a40", sw=.7) + flip(path(wing, "#8a8a90", stroke="#3a3a40", sw=.7), 32)
    eagle += path("M26 70H38V84C38 90 34 94 32 94C30 94 26 90 26 84Z", "#e8e8ec", stroke="#3a3a40", sw=.8)
    eagle += path("M26 70H38V74H26Z", "#6a6a74") + "".join(rect(27.4 + i * 2.4, 74, 1.2, 16, "#6a6a74") for i in range(5))
    eagle += circle(32, 64, 4.4, "#e8e8ec", stroke="#3a3a40", sw=.7) + path("M33 64L37 65L33 67Z", "#c8a040")
    eagle += path("M28 94L32 102L36 94Z", "#6a6a74") + "".join(star(26 + i * 4, 54, 1.2, "#6a6a74") for i in range(4))
    k.add(rect(250, 9, 38, 24, "#141414"), eagle, text(32, 114, "1945 - 1991", 6.6, "#3a3a3a", "400", SERIF, style="italic"))


@al("Atomic Nuked")
def atomic(k):
    banded(k, "ATOMIC VETERAN", size=12.6, y=138.2)
    k.add(alabama_shape(12, 50, 1.3, "#d8202a"))
    for a in (0, 60, 120):
        k.add(g(ellipse(0, 0, 12, 4.4, "none") .replace('fill="none"', 'fill="none" stroke="#ffffff" stroke-width="1.2"'), 32, 80, rotate=a))
    k.add(circle(32, 80, 2.4, WHITE))


@al("Active Reserve")
def active_reserve(k):
    banded(k, "ACTIVE RESERVE", size=13.2, y=138.2)
    for (x, y), c, ring in zip(((18, 68), (42, 68), (18, 92), (42, 92)), ("#1f3a6a", "#c8a040", "#2a5a2a", "#1f2a6a"), ("#c8a040", "#8a1a1a", "#e8c040", "#e8e8e8")):
        k.add(circle(x, y, 10.6, c, stroke=ring, sw=1.6), star(x, y, 4.6, ring))


def white_guard(design, words):
    @al(design)
    def fn(k):
        k.face = "#ffffff"
        k.add(text(140, 30, "Alabama", 30, NAVY, "700", SANS, fit=120), heart(214, 18, .7, "#c8202a"))
        place(k, guard_seal(k, "sans"), 3.4, 46, 1 / 9)
        number(k, 66, 290, 110, 70)
        k.over(color_flag(12, 112, .7), state_flag(258, 114, .74))
        k.tag(words, 137, 15, NAVY, x=158, fit=154, ls=.2, weight="800")
    return fn


white_guard("National Guard Retired", "RETIRED NATIONAL GUARD")
white_guard("National Guard Active", "NATIONAL GUARD")


@al("Prisoner of War")
def pow_plate(k):
    k.face = "#ffffff"
    k.add(text(150, 38, "ALABAMA", 34, "#c8202a", "400", OLDSERIF, fit=170))
    number(k, 50, 250, 110, 66)
    k.over(color_flag(8, 108, .82), dixie(268, 128, .95, "#c8202a"))
    k.tag("GOD BLESS AMERICA", 133, 15, "#c8202a", x=150, fit=150, style="italic", weight="800")


@al("Medal of Honor")
def medal_of_honor(k):
    k.face = "#ffffff"
    k.add(text(150, 30, "Alabama", 26, NAVY, "700", SANS, fit=106))
    chars = k.number(6)
    number(k, 14, 118, 112, 66, "#c83a2a", chars=chars[:3])
    number(k, 184, 288, 112, 66, "#c83a2a", chars=chars[3:])
    k.add(path("M144 42L150 50L156 42", "none", stroke="#d8b878", sw=2), star(150, 76, 20, "none", .46, stroke="#d8b070", sw=1.4),
          circle(150, 77, 6, "none", stroke="#d8b070", sw=1.2), path("M132 96C140 102 160 102 168 96", "none", stroke="#d8b070", sw=1))
    k.tag("MEDAL OF HONOR", 130, 8.4, "#d8a070", x=150, fit=80, ls=.6, weight="700")


@al("Alabama State Defense Force")
def state_defense(k):
    k.face = "#ffffff"
    k.add(rect(3, 3, 294, 144, "none", stroke="#c8202a", sw=2.4, rx=8),
          text(150, 32, "ALABAMA", 26, "#c8202a", "900", SERIF, fit=128), text(150, 43, "HEART OF DIXIE", 9, "#c8202a", "800", SERIF, style="italic", fit=86),
          heart(150, 40, .44, "#c8202a"))
    k.over(color_flag(14, 8, .8), state_flag(252, 8, .86))
    number(k, 14, 222, 112, 64)
    shield = "M236 60H284V86C284 102 270 110 260 114C250 110 236 102 236 86Z"
    k.add(path(shield, "#ffffff", stroke="#c8202a", sw=3), path("M242 66H278V86C278 98 268 104 260 108C252 104 242 98 242 86Z", "#1f3a7a"),
          text(260, 72, "ALABAMA", 4.6, WHITE, "800", SANS), alabama_shape(252, 76, .5, "#e8e8f0"))
    k.tag("WE DARE DEFEND OUR RIGHTS", 128.6, 9.6, "#c8202a", x=150, fit=126, weight="800")
    k.tag("STATE DEFENSE FORCE", 141, 13, "#c8202a", x=150, fit=134, weight="900")
