"""Emblems and pictures used by more than one Oklahoma module."""

import math

import insignia as ins
from kit import SANS, circle, ellipse, g, line, path, poly, rect

STATE = ("M0 0H100L101 18L103 47L93 43L86 41L80 44L74 42L68 44L62 42L55 42L50 39L44 38L38 35L34 34V7H0Z")


def thunderbird(c="#f2c21c"):
    """The 45th Infantry's thunderbird: square stepped wings, fanned tail; 34 wide, 33 tall round the origin."""
    return path("M-3 -9V-13C-3 -17.4 3.4 -18.2 4 -14L7.6 -12.2L3.6 -10.8L3.4 -9H17V8H9.8V-1H6.6C6.4 4 7 9 9.2 13.4L5.6 12L3 15.4L0 12.8L-3 15.4"
                "L-5.6 12L-9.2 13.4C-7 9 -6.4 4 -6.6 -1H-9.8V8H-17V-9Z", c)


def diamond45(cx, cy, r, field="#b7212c", bird="#f2c21c", edge=None):
    """The thunderbird on its square, standing on a corner."""
    return poly([(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy)], field, stroke=edge, sw=.6 if edge else None) + g(thunderbird(bird), cx, cy + r * .03, round(r / 31, 3))


def oak_wreath(w, h, c, dk, n=9):
    """An open oval wreath of oak leaves, w by h round the origin, open at the top."""
    out = ""
    for side in (-1, 1):
        for i in range(n):
            a = math.radians(90 - side * (8 + i * 148 / (n - 1)))
            x, y = w / 2 * math.cos(a), h / 2 * math.sin(a)
            rot = math.degrees(math.atan2(h * math.cos(a), -w * math.sin(a)))
            for off in (-22, 22):
                out += (f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="4.3" ry="1.9" fill="{c}" stroke="{dk}" stroke-width=".5" '
                        f'transform="rotate({rot + off:.0f} {x:.1f} {y:.1f})"/>')
    return out


def cib(blue="#1f93d0", sil="#8c9298", dk="#23262b"):
    """The Combat Infantryman Badge: a long rifle on a blue bar before a wreath; 66 wide, 24 tall."""
    out = oak_wreath(38, 24, sil, dk) + rect(-33, -7, 66, 13, dk, .8) + rect(-31.4, -5.4, 62.8, 9.8, blue, .4)
    out += path("M-29 -1.4H8L11 -2.6H18L28 1.2C29.4 2 29 3.6 27.4 3.4L19 1.2L15 1L13.6 2.6H12L12.4 .8L6 .2H-29Z", "#e9ecef", stroke=dk, sw=.7)
    return out


def cab(sil="#c3c7cd", lt="#eceef1", dk="#4b4f57"):
    """The Combat Action Badge: a bayonet and grenade on a bar before a wreath; 62 wide, 34 tall."""
    out = oak_wreath(56, 32, sil, dk, 11) + rect(-30, -9.4, 60, 17, dk, 1) + rect(-28.8, -8.2, 57.6, 14.6, sil, .6)
    out += path("M-27 -2.6L-20 -5H6V.6H-20Z", lt, stroke=dk, sw=.6) + line(-25, -2.6, 5, -2.6, dk, .5) + rect(6, -7, 2.4, 9.4, lt, .4, stroke=dk, sw=.5)
    out += rect(8.4, -5, 16, 5.6, "#8f949c", .8, stroke=dk, sw=.6) + path("M11 -5V.6M14 -5V.6M17 -5V.6M20 -5V.6", "none", stroke=dk, sw=.6)
    out += ellipse(1, 2.4, 5.4, 6, lt) + f'<ellipse cx="1" cy="2.4" rx="5.4" ry="6" fill="none" stroke="{dk}" stroke-width=".7"/>'
    return out + path("M-4.2 .6H6.2M-4.2 4.2H6.2M-1.4 -3.2V8.2M2.6 -3.2V8.2M-1 -4H3V-6.4H-1ZM3 -6L7 -3", "none", stroke=dk, sw=.6)


def tab(cx, y, w, h, fill, edge, body, ink, size, bow=5, sw=1.4):
    """A curved shoulder tab, bowed up by `bow`, its lettering following the curve."""
    d = f"M{cx - w / 2} {y + bow}Q{cx} {y - bow} {cx + w / 2} {y + bow}L{cx + w / 2 - 1.5} {y + bow + h}Q{cx} {y - bow + h} {cx - w / 2 + 1.5} {y + bow + h}Z"
    r = (w / 2) ** 2 / (2 * bow)
    span = math.degrees((w - 9) / r)
    return path(d, fill, stroke=edge, sw=sw, join="round") + ins.arc_text(body, r - h * .22, 0, size, ink, span=span, family=SANS, weight="800", cx=cx, cy=round(y + r + h * .5, 1))


def arrowhead(cx, y, s=1.0, fill="#1f93cf", edge="#1a5f86", gold="#f4c52c"):
    """The Special Forces shoulder patch: a dagger crossed by lightning on an arrowhead; 26 wide, 42 tall from its tip."""
    out = path("M0 0C4 4 13 12 13 24C13 30 11 33 8.6 35C9 37 10 38.6 11 40H-11C-10 38.6 -9 37 -8.6 35C-11 33 -13 30 -13 24C-13 12 -4 4 0 0Z", fill, stroke=edge, sw=1.2, join="round")
    out += path("M0 5L1.6 9V29H4V31H1V36H-1V31H-4V29H-1.6V9Z", gold)
    out += path("M4.4 10L-3.4 15.4L.6 16.6L-5.2 21.6L-.6 22.4L-5 28L5.4 21L1.4 20L6 15.4L2 14.4Z", gold, stroke=fill, sw=.6)
    return g(out, cx, y, s)


def eagle_arms(s=1.0):
    """The national arms: a brown eagle under a gold glory, shield on its breast, olive and arrows; 60 wide, 58 tall round the origin."""
    b, dk, gd = "#8a5a2c", "#4a2c12", "#d98a2c"
    out = circle(0, -21, 8, gd) + circle(0, -21, 5.6, "#f0c878", stroke="#ffffff", sw=.8)
    for d in (1, -1):
        w = ("M3 -10C8 -14 12 -22 20 -26C24 -27 28 -24 29.6 -19C28.6 -18 29 -14 27.6 -12C27.8 -8 26 -6 24.4 -5C24 -1 21.4 1.4 19 2C17 5.4 13 7 10 6.6L4 2Z")
        out += g(path(w, b, stroke=dk, sw=.7, join="round") + path("M9 -10C15 -13 21 -17 28.4 -18M9 -6C15 -8 21 -11 27 -11.6M9 -2C14 -3 19 -5 24 -5M9 2C12 2 16 2 19 1.6", "none", stroke=dk, sw=.6), 0, 0, d, 1)
    out += path("M-6 10L-10 24L-5 21L0 26L5 21L10 24L6 10Z", "#f2efe6", stroke=dk, sw=.6, join="round")
    out += path("M-10 12C-14 15 -19 15 -22 18", "none", stroke="#3f7a3a", sw=1) + "".join(ellipse(x, y, 3, 1.4, "#3f8a44", rotate=r) for x, y, r in ((-14, 11.4, -50), (-17, 17.6, 40), (-19, 12.6, -40), (-22, 20, 50), (-24, 15.6, -20), (-25, 18.6, 10)))
    out += path("M10 12C14 15 18 16 23 20M11 11C16 12 20 13 25 16M9 14C13 17 16 19 20 23", "none", stroke="#8a8f98", sw=1) + path("M23 20l3 .4l-1.4 2ZM25 16l3 .2l-1.2 2.2ZM20 23l2.6 1l-2 1.6Z", "#8a8f98")
    out += path("M-4 -10C-5 -16 -1 -20 3 -19C6 -18.4 7.6 -16.6 7.4 -14.6L4.4 -15C4 -13 4.4 -11 5 -9Z", "#f7f5ee", stroke=dk, sw=.6) + path("M7.4 -14.8C9 -15 9.6 -13.6 8.8 -12.4C8 -13 6 -13.6 4.6 -13.6Z", "#e8b02c", stroke=dk, sw=.4) + circle(4, -16.4, .7, dk)
    out += ins.shield_us(0, -8, 8.4, 20, 7)
    return g(out, 0, 0, s)


def iwo(c="#17357f", lt="#c9d3ea"):
    """Six men raising a flag on a rocky crest; 64 wide, 68 tall, its top left at the flag's tip."""
    out = path("M1 67C3 62 8 61 11 59L16 60L21 57L30 59L40 56L50 58L57 58C60 60 62 63 63 66L56 67.4L50 65L43 67.8L33 65.4L23 68L12 65.6Z", c)
    out += path("M8 64L15 62L20 64M28 63L36 61L42 63.6M48 62L55 61.4", "none", stroke=lt, sw=.7)
    out += line(0, 0, 44, 50.4, "#6b7486", 1.6)

    def man(x, y, lean, a, b, hand, s=1.0):
        # torso and pack, legs with knees, one arm out to the pole, round helmet
        o = path(f"M-1.6 0L{a[0]} {a[1]}L{a[2]} {a[3]}l3.4 .2M1.4 0L{b[0]} {b[1]}L{b[2]} {b[3]}l3.4 .2", "none", stroke=lt, sw=5, join="round")
        o += path(f"M-1.6 0L{a[0]} {a[1]}L{a[2]} {a[3]}l3.4 .2M1.4 0L{b[0]} {b[1]}L{b[2]} {b[3]}l3.4 .2", "none", stroke=c, sw=3.7, cap="butt", join="round")
        o += g(path("M-3.6 1.6C-4.8 -4 -4.4 -9 -2.6 -11.4C-.6 -12.8 2.4 -12.6 3.4 -10.6C4.4 -7 4 -2 3.4 1.6Z", c, stroke=lt, sw=.8, join="round")
               + path("M3.2 -10C6.4 -9.6 7 -5 5.6 -2.4L3.4 -2.6Z", c, stroke=lt, sw=.6), rotate=lean)
        sx, sy = 10 * math.sin(math.radians(lean)), -10 * math.cos(math.radians(lean))
        o += path(f"M{sx:.1f} {sy:.1f}L{hand[0]} {hand[1]}", "none", stroke=lt, sw=3.4, cap="round") + path(f"M{sx:.1f} {sy:.1f}L{hand[0]} {hand[1]}", "none", stroke=c, sw=2.4, cap="round")
        hx, hy = 14.2 * math.sin(math.radians(lean)) - .8, -14.2 * math.cos(math.radians(lean))
        o += circle(round(hx - .3, 1), round(hy + 1.6, 1), 1.9, c) + path(f"M{hx - 3.8:.1f} {hy + 1:.1f}C{hx - 3.2:.1f} {hy - 3.6:.1f} {hx + 2.8:.1f} {hy - 3.8:.1f} {hx + 3.2:.1f} {hy + .8:.1f}Z", c, stroke=lt, sw=.6, join="round")
        return g(o, x, y, s)
    out += man(57, 50, -38, (-5, 5, -10, 11), (3, 6, 1, 13), (-12, -2.6))
    out += man(47, 47.6, -30, (-5, 5, -9, 12), (4, 6, 4, 13), (-12, -8))
    out += man(35.6, 46.4, -8, (-4, 5, -4, 13), (4, 6, 6, 13), (-9, -13))
    out += man(26.4, 47.4, 8, (-5, 4, -9, 12), (4, 6, 2, 13), (-1, -19))
    out += man(17, 48.6, 22, (-6, 4, -12, 11), (3, 6, -1, 12), (5, -22))
    out += path("M0 0C6 3 11 2 16 4L21 14C16 13 12 13 7.6 8.6Z", "#2a4590", stroke="#17357f", sw=.5)
    out += path("M16 4C21 6 27 3.6 34 7.4C32 11 35 13 32 17C28 15.6 25 17 21 14Z", "#ffffff", stroke="#c8202e", sw=.6)
    out += path("M17 6C22 8 27 5.6 33 9.4M18.6 9C23 11 27 9 32.6 12.6M20 12C24 13.6 27 12 32.4 15.6", "none", stroke="#c8202e", sw=1.5)
    return out + "".join(circle(x, y, .6, "#ffffff") for x, y in ((6, 4), (10, 5), (14, 6.4), (10, 8.4), (14, 9.8), (17, 11)))


def bird_scene(sky, mesa, water):
    """The Killed and Missing in Action ground: a great white bird over a blue mesa and water."""
    out = rect(0, 0, 300, 150, sky)
    out += path("M0 48L22 44L30 40L48 42L56 36L72 38L78 44L92 40L112 41L116 48L128 48V70H0ZM216 60L236 58L244 64L262 62L270 56L300 57V82H216Z", mesa)
    out += path("M0 62H215V150H0ZM210 72L240 70L252 66L270 68L300 66V150H190Z", water)
    out += path("M126 0H232C240 18 250 30 262 40.6C248 43 238 47 231 54C223 61 218 70 216.6 79C230 98 262 118 300 137V146C282 143 266 138 246 137C206 134 164 126 150 106C142 94 141 84 142 74L88 146H60L132 74C124 62 124 40 126 0Z", "#ffffff")
    out += path("M0 54C40 60 84 58 130 60V66C84 66 40 67 0 62ZM10 80C40 73 84 73 128 75C92 84 40 87 10 80Z", "#ffffff")
    out += path("M250 118C264 122 280 130 300 141L300 150L284 144C270 134 262 126 250 118Z", "#ffffff")
    return out


def okla(x, y, w, c="#17161a"):
    """The state's outline, w wide, its top left at (x, y)."""
    return g(path(STATE, c), x, y, round(w / 103, 4))


def jet_side(c, w="#ffffff"):
    """A single-seat fighter from the side, nose to the right; 58 wide, 22 tall."""
    out = path("M57 11.4C50 9 44 7.6 38 6.8C36 4.4 32 3.8 29 5.4L26 7H14L5 0H1L5 8L2 11L4 14L16 15L22 16.4H34C44 15.6 52 13.4 57 11.4Z", w, stroke=c, sw=1, join="round")
    out += path("M26 7L38 7M5 8H26M4 11.4H24L30 13.4H42M14 15L6 20.4H11L24 16.4M27 16.4L22 20H30L34 16.4", "none", stroke=c, sw=.9, join="round")
    out += path("M29 5.6C32 4.4 35 5 37 6.8H28Z", c, .55) + path("M17 5H32M15 4L17 6M20 18.6H33M34 18L36 18.6L34 19.4", "none", stroke=c, sw=1)
    return out


def transport(c, w="#ffffff"):
    """A four-engined transport from the front quarter, nose to the right; 56 wide, 24 tall."""
    out = path("M54 17C52 13 48 11.4 43 11L18 11.4L12 1H8.4L9 12L1 13L2 15L12 16.4C20 20.6 32 22.6 44 21.6C49 21.4 53 20 54 17Z", w, stroke=c, sw=1, join="round")
    out += path("M9 12H20M44 13.4L50 14L51.6 16H45ZM14 16.6L30 18.4", "none", stroke=c, sw=.9)
    out += path("M22 9.6L48 7.4V10L26 14.4Z", w, stroke=c, sw=1, join="round") + path("M26 12H31V16H26ZM35 10.4H40V14.4H35Z", c)
    return out + path("M31.6 9.4V18.6M40.6 7.8V17M46 5.6V12", "none", stroke=c, sw=.8)


def ph_medal(x, y, s=1.0, c="#3a2f98", dk="#241d6a"):
    """A Purple Heart under a gathered ribbon."""
    out = path("M-15.6 2C-10 5 10 5 15.6 2C14.6 7 13.6 11 12.6 15C10 20 5 24 4.4 28H-4.4C-5 24 -10 20 -12.6 15C-13.6 11 -14.6 7 -15.6 2Z", c, stroke=dk, sw=.5)
    out += path("M-12.6 15C-14 12 -15.6 7 -16.6 3M12.6 15C14 12 15.6 7 16.6 3", "none", stroke=c, sw=1.4, cap="round") + path("M-6 5C-6 12 -4 20 -2 27M6 5C6 12 4 20 2 27", "none", stroke=dk, sw=.6, opacity=.6)
    return g(out + ins._m_purple(), x, y, s)


def sf_patch(cx, y, s=1.0, ranger=False):
    out = tab(0, 5, 62, 11.5, "#1f93cf", "#f4c52c", "SPECIAL FORCES", "#f6e08a", 6.8, 5)
    yy = 20.5
    if ranger:
        out += tab(0, yy, 40, 7.6, "#17161a", "#f4c52c", "RANGER", "#f4c52c", 5.6, 2.4, 1) 
        yy += 10
    out += tab(0, yy, 42, 8.6, "#17161a", "#f4c52c", "AIRBORNE", "#f4c52c", 6, 2.6, 1)
    return g(out + arrowhead(0, yy + 13.4), cx, y, s)


def wingspan(n=6, c="#f0c23a", dk="#7a5a12", w=26, drop=9):
    """A pair of swept wings, feathers laid from the shoulder out."""
    out = ""
    for d in (1, -1):
        f = "".join(path(f"M4 {i * 1.7:.1f}C{10 + (n - i) * 1.4:.1f} {i * 2 - 1:.1f} {w * .7 - i * 2.2:.1f} {-3 + i * 2.2:.1f} {w - i * 3.4:.1f} {-drop + i * 3:.1f}C{w - i * 3.2:.1f} {-drop + 3 + i * 3:.1f} {w * .7 - i * 2:.1f} {2 + i * 2.2:.1f} 5 {i * 1.7 + 2.4:.1f}Z", c, stroke=dk, sw=.5)
                    for i in range(n - 1, -1, -1))
        out += g(f, 0, 0, d, 1)
    return out


def militia(c="#1c40a6", w="#ffffff"):
    """The Minute Man in pen strokes: hat, open coat, breeches, musket held across, plough and coat at his feet; 32 wide, 62 tall."""
    out = path("M20 60C21 54 24 50 31 47M22 60C24 55 27 53 30 52M18 61H30L28 56", "none", stroke=c, sw=1.3)
    out += path("M9 34L6.4 46L7 59L3 61.4H11L11.4 58L12 47L14.4 38L16 47L16.4 59L15 61.4H22L20.4 58.6L20.8 46L20 34Z", w, stroke=c, sw=1, join="round")
    out += path("M6.6 47.6L7.2 58.4L11.2 58L11.8 47.6ZM16.2 47.6L16.6 58.6L20.2 58.4L20.6 47.6Z", c)
    out += path("M9 14C5.6 16 4 20 4.6 25L6 32L4.4 40L8 41L10 34H19L21.4 41L25 39.6L22.6 31L23.6 22C24 17.6 21.4 15 18 14Z", w, stroke=c, sw=1, join="round")
    out += path("M10.6 14.6L13.6 25L17 14.6M13.6 25V35M9.8 22L8.8 38M18.8 22L20.2 37.6M9.6 31H18.6", "none", stroke=c, sw=.9) + path("M6 20L8 31L6.4 38L4.8 38.6L6.4 32L4.8 24Z", c, .8) + path("M20.4 18L21.6 30L23.4 38L21.4 37Z", c, .8)
    out += path("M27.4 4L8.4 37", "none", stroke=c, sw=2.2) + path("M9.6 33.6L4.8 42L7.4 43.4L12 35.4Z", c)
    out += path("M4.8 22L10.6 27.4L14 25.6", "none", stroke=c, sw=3.4, join="round") + path("M5.2 22.4L10.6 27.2L13.8 25.6", "none", stroke=w, sw=1.6, join="round")
    out += path("M10.6 9.4C10.4 13 11.8 15 13.6 15C15.6 15 17 12.6 16.8 9.4Z", w, stroke=c, sw=.9) + path("M5.6 9C8 6.6 9 7.4 9.8 4.4C10.8 1.6 16.4 1.4 17.6 4.2C18.6 7 20.4 6.4 22.4 8.6C17 11 11 11 5.6 9Z", c) + path("M10 10C9.4 12.6 9.6 14 9 15.4M17.4 10C18 12.4 17.8 14 18.4 15.4", "none", stroke=c, sw=1.4)
    return out
