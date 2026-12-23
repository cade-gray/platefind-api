"""More team mascots, beside varsity.py's: whole animals, riders and faces that
Louisiana's and Mississippi's school plates print. All generic, in whatever
colours the school wears; no school's own mark is traced. Each notes its box."""

from kit import circle, g, line, path
from varsity import both


def roaring_bear(c="#17171a", hi="#8d9096", white="#f4f4f6", red="#b01f2a"):
    """A bear's head thrown back roaring, one paw raised beside it, claws out;
    84 wide and 54 tall from the top left."""
    out = path("M4 34 C0 26 2 16 8 12 L36 14 C44 20 44 34 38 42 C30 52 14 52 8 44 Z", c)
    for x, y, a in ((8, 16, -26), (15, 11, -12), (23, 10, 2), (31, 13, 16)):
        out += g(path("M-3.4 4 C-4.4 -4 -2 -11 1.6 -15 C3.6 -9 4 -2 3.2 4 Z", white, stroke=c, sw=1.3), x, y, rotate=a)
        out += g(path("M-3.6 3 C-4 10 4 10 3.6 3 C2 1 -2 1 -3.6 3 Z", hi), x + 1, y + 6, rotate=a)
    out += path("M12 32 C16 26 28 26 33 31 C37 38 31 45 23 45 C14 45 9 39 12 32 Z", hi)
    out += path("M36 48 C32 42 36 38 34 32 L38 32 C36 24 40 18 46 15 C44 9 48 4 54 6 C57 7 58 10 58 12 C63 10 68 9 72 5 C76 3 82 5 83 10 C81 13 78 14 75 14 "
                "L68 21 C66 26 67 31 71 35 L80 38 C82 42 79 47 74 49 C64 54 48 54 36 48 Z", c)
    out += path("M74 14.4 L66 20 C62 27 64 33 70 36 L78.6 39 C80 35 78 33 75 31 C71 27 71 20 76 14 Z", red)
    out += path("M74 14.4 L71.6 21 L70.4 17 Z M78 39 L73.4 32.6 L74 37.6 Z", white)
    out += path("M60 14.6 L67 14 L62 17.6 Z", white) + path("M50 9 C53 8 55 10 54.6 13 L50 14 Z", hi)
    return out + path("M42 22 C47 24 50 22 53 19 M41 30 C48 32 53 29 56 25 M41 38 C50 40 56 37 59 33 M47 45 C56 47 62 45 66 42", "none", stroke=hi, sw=1.6, cap="round")


def lion_face(mane="#0c4a33", face="#e3b81a", dark="#0c3a28", grey="#c9ccce"):
    """A lion's face from the front, heavy mane; about 96 wide, 110 tall round
    the origin."""
    half = path("M0 -50 L9 -46 L19 -48 L26 -41 L37 -38 L40 -27 L47 -17 L44 -6 L47 6 L41 16 L40 27 L30 33 L24 43 L12 47 L0 58 Z", mane)
    half += path("M0 -50 L9 -46 L19 -48 L26 -41 L37 -38 L40 -27 L47 -17 L44 -6 L47 6 L41 16 L40 27 L30 33 L24 43 L12 47 L0 58", "none", stroke=grey, sw=2.6, join="round")
    half += path("M20 -34 C22 -42 34 -42 35 -33 C35 -28 32 -24 28 -23 Z", face, stroke=dark, sw=1.4) + path("M24 -32 C26 -36 31 -36 31 -31 L28 -27 Z", dark)
    half += path("M-.4 -30 L8 -26 C15 -31 24 -28 27 -17 L24 0 C22 8 18 12 17 18 L10 32 L-.4 36 Z", face)
    half += path("M4 -14 L10 -15 L24 -21 L22 -12 L12 -7 L6 -7 Z", dark) + path("M11 -11 L20 -14 L18 -9 L13 -8.4 Z", "#ffffff") + circle(16, -11, 1.5, dark)
    half += path("M5 -6 L7 9 M0 -29 L4 -20", "none", stroke=dark, sw=1.8, cap="round")
    half += path("M-.4 13 L8 11 C17 13 19 22 14 27 L7 29 L-.4 25 Z", grey) + path("M-.4 9 L9 9 L5 17 L-.4 20 Z", dark)
    half += path("M0 19 L0 26 C4 30 10 29 14 26", "none", stroke=dark, sw=1.7, cap="round") + path("M-.4 31 L7 32 L4 40 L-.4 43 Z", grey)
    half += "".join(circle(x, y, .8, dark) for x, y in ((8, 19), (11, 22), (12, 18)))
    return both(half)


def _spots(pts, c, r=1.9):
    return "".join(circle(x, y, r, "none", stroke=c, sw=1.5) for x, y in pts)


def jaguar_crouch(coat="#c99a45", c="#1c2350", belly="#f4ecd8"):
    """A jaguar crouched over a ledge, facing right, one paw reaching; 94 wide
    and 46 tall from the top left."""
    out = path("M4 46 C-2 30 6 12 24 5 C38 0 52 3 60 5 C65 0 76 0 80 7 C88 10 90 18 85 23 L88 27 L78 31 C71 32 65 30 62 27 C54 34 44 32 36 30 C26 30 18 36 14 46 Z",
               coat, stroke=c, sw=2.4, join="round")
    out += path("M64 27 L88 30 C94 31 95 38 89 39 L62 38 C58 36 58 30 64 27 Z", coat, stroke=c, sw=2.2, join="round")
    out += path("M88 31.6 L93 33.4 M87 34.4 L93 35.8", "none", stroke=c, sw=1.2)
    out += path("M84 20 L88 27 L78 30 C74 28 74 24 77 22 Z", belly, stroke=c, sw=1.2) + path("M79 24 L87 25.4 L79.6 28 Z", "#a82a34", stroke=c, sw=.8)
    out += path("M74 12 L82 14 L76 17 Z", belly, stroke=c, sw=1.1) + circle(78.4, 14.3, 1.1, c) + path("M83 9 L88 13 L84 14 Z", c)
    out += path("M62 5 C60 0 66 -3 69 1 L67 7 Z", coat, stroke=c, sw=1.8)
    return out + _spots(((13, 28), (12, 38), (18, 18), (22, 27), (28, 11), (32, 21), (40, 8), (44, 18), (51, 25), (53, 12), (64, 17), (68, 24), (71, 7)), c)


def jaguar_walk(coat="#c8952e", c="#3a2408", belly="#f6efe0"):
    """A jaguar padding toward the viewer, head low to the left; 64 wide and 86
    tall from the top left."""
    out = path("M52 24 C60 22 64 26 63 32 C60 34 56 30 52 32 Z", coat, stroke=c, sw=1.4)
    out += path("M40 44 C46 48 50 58 56 64 C58 70 54 74 48 73 L44 66 L38 54 Z", belly, stroke=c, sw=1.5) + path("M18 48 L30 48 L30 64 C28 70 20 70 18 64 Z", belly, stroke=c, sw=1.5)
    out += path("M30 10 C32 0 48 -3 54 8 C60 20 56 36 48 46 C42 56 38 64 36 72 C40 76 38 84 32 85 L22 85 C16 84 16 77 21 74 C24 62 24 54 24 48 L18 40 Z", coat, stroke=c, sw=1.7, join="round")
    out += path("M36 72 C42 70 48 76 46 82 L38 82 Z", belly, stroke=c, sw=1.4) + path("M21 75 C18 78 18 84 24 84.4 L31 84.4 C35 83 35 77 31 75 Z", belly, stroke=c, sw=1.2)
    out += path("M25 79 L25 84 M29 79 L29 84", "none", stroke=c, sw=1)
    out += path("M2 20 C0 14 6 12 10 16 C16 12 24 12 28 18 C33 17 36 21 33 26 C36 34 34 46 28 52 C22 54 14 50 11 44 C5 38 1 30 2 20 Z", coat, stroke=c, sw=1.8, join="round")
    out += path("M6 40 C10 34 14 38 17 40 C22 38 28 38 30 42 C30 48 27 52 24 53 C17 53 10 47 6 40 Z", belly, stroke=c, sw=1.1)
    out += path("M12 38 L20 37 L17 42 Z", c) + path("M17 42 L17.6 45 M12 46 C15 48 21 48 25 46", "none", stroke=c, sw=1.2, cap="round")
    out += path("M6 28 L13 30 L8 32 Z M20 30 L28 27 L26 31 Z", "#f7e27a", stroke=c, sw=1)
    return out + _spots(((42, 8), (48, 16), (38, 18), (44, 26), (50, 32), (38, 34), (42, 42), (34, 48), (31, 58), (30, 68), (10, 22), (18, 20), (26, 22), (16, 26)), c, 1.5)


def knight_charging(c="#c98a36", dk="#4a2c10", lance="#7a7f88"):
    """A mounted knight, lance level, horse rearing to the right; 88 wide and
    86 tall from the top left."""
    out = path("M20 46 C8 42 4 52 7 60 C2 62 0 68 -2 70 C8 72 16 64 17 54 Z", c, stroke=dk, sw=1.5)
    out += path("M18 46 C18 38 26 34 36 34 C42 28 46 20 54 15 L57 9 L61 14 C67 18 72 25 74 31 L69 35 L62 31 C60 36 60 42 58 46 C64 47 70 48 74 52 L79 63 L73 63 L68 56 L58 54 "
                "L62 66 L56 67 L50 55 C44 58 38 58 34 58 C35 66 44 70 47 77 L52 84 L44 84 L39 76 L27 66 L24 74 L31 84 L22 84 L16 72 C18 64 18 54 18 46 Z", c, stroke=dk, sw=1.6, join="round")
    out += path("M54 15 C48 18 44 26 40 34 M57 20 L62 24", "none", stroke=dk, sw=1.4) + circle(63.4, 21.6, 1.1, dk)
    out += line(12, 27, 90, 25, dk, 3) + line(12, 27, 90, 25, lance, 1.6)
    out += path("M36 36 L46 49 L42 57 L48 58", "none", stroke=dk, sw=4.4, join="round") + path("M36 36 L46 49 L42 57 L48 58", "none", stroke=c, sw=2.4, join="round")
    out += path("M34 38 L31 22 C33 15 43 15 45 21 L47 34 Z", c, stroke=dk, sw=1.5) + path("M34 26 L44 28", "none", stroke=dk, sw=1.3)
    out += path("M32 13 C30 3 43 1 45 9 L45 16 L34 17 Z", c, stroke=dk, sw=1.5) + path("M38 9.6 L45 10", "none", stroke=dk, sw=1.8)
    return out + path("M35 5 C30 -3 22 0 22 6 C27 4 30 6 32 10 Z", c, stroke=dk, sw=1.2)


def bronc_rider(c="#1e3a78"):
    """A cowboy, hat on, one arm flung back, on a bucking horse; facing right,
    84 wide and 90 tall from the top left."""
    horse = ("M6 56 C-2 56 -2 64 -6 68 C-8 56 0 46 11 47 C15 38 24 34 36 33 C46 30 52 20 62 16 L63 11 L67 16 C74 21 78 30 80 38 L75 41 L69 36 L64 34 C62 41 59 46 56 49 L63 48 "
             "L70 55 L66 60 L59 55 L49 55 C42 58 35 58 31 59 L37 68 L48 72 L46 78 L33 75 L24 65 L20 77 L27 85 L21 90 L14 78 L14 61 C10 60 8 58 6 56 Z")
    rider = ("M24 36 C24 26 21 20 25 14 C22 13 19 12 16 11 L24 8 C24 2 34 1 36 7 L42 9 L36 12.4 C36 15 36 16 35 18 L48 25 L46 29 L34 25 L37 34 L42 45 L38 55 L33 54 L36 46 L28 39 Z")
    return path(horse, c, stroke=c, sw=.8, join="round") + path(rider, c, stroke=c, sw=.6, join="round") + path("M26 18 L10 31 L4 29", "none", stroke=c, sw=3.4, cap="round", join="round")


def hound(white="#ffffff", c="#6f4a86", gold="#e8b82e", cap=True):
    """A bulldog-built hound standing side on, facing right, in a kepi; 76 wide
    and 74 tall from the top left."""
    out = path("M12 34 C4 30 0 22 2 13 M12 34 C5 28 3 22 4 14", "none", stroke=c, sw=1.6, cap="round")
    out += path("M20 44 L28 46 L25 56 L29 63 L22 63 L18 54 Z M44 46 L51 46 L51 60 L55 65 L47 65 Z", c, stroke=c, sw=1)
    out += path("M10 38 C12 30 22 29 34 29 C41 27 45 22 47 15 C49 6 58 5 63 9 L74 15 C75 19 73 22 70 22 L62 23 C60 30 60 36 57 42 C58 50 57 58 58 66 L62 71 L52 71 L50 50 "
                "L41 47 C33 49 26 47 22 46 C20 53 14 57 14 64 L17 71 L8 71 L8 58 C5 50 8 44 10 38 Z", white, stroke=c, sw=1.7, join="round")
    out += path("M47 16 C42 18 42 27 46 30 C50 28 51 20 51 15 Z", c) + circle(61, 14, 1.3, c) + path("M70 14 L75 15.6 L73 18.6 Z", c) + path("M62 19.4 L71 19.6", "none", stroke=c, sw=1.2)
    out += path("M46 30 C51 33 56 33 60 29", "none", stroke=gold, sw=2.6)
    if cap:
        out += path("M46 10 C44 0 56 -4 62 3 L63 8 L70 9.6 L62 11 Z", c) + path("M47 8 L62 7", "none", stroke=gold, sw=1.6)
    return out


def alligator(c="#2f8a4e", dk="#1c5a34", eye="#ffffff"):
    """An alligator stretched out, tail to the right, facing left; 104 wide and
    30 tall from the top left."""
    out = path("M0 21 C8 18 14 17 20 15 C22 10 27 9 30 12 C40 8 52 7 62 10 C76 13 90 9 104 3 C100 13 88 21 74 22 L78 28 L68 28 L64 23 C54 25 44 25 38 24 L36 29 L25 29 L30 23 "
               "C20 25 8 26 1 25 Z", c, stroke=dk, sw=1, join="round")
    out += path("M34 10 L37 6 L40 9 L44 5 L47 8 L51 4.6 L54 8 L58 5 L61 9 L66 7 L69 11 L74 9 L77 12 L82 9 L84 11", "none", stroke=dk, sw=1.4, join="round")
    out += path("M2 23 L20 20 L28 21", "none", stroke=dk, sw=1.2) + path("M5 22.6 L6.4 25 L8 22 L9.6 24.6 L11.4 21.6 L13 24.2 L15 21", eye, stroke=dk, sw=.4)
    return out + circle(25.6, 12.6, 1.3, eye) + path("M40 14 L44 17 M48 13 L52 16 M56 13 L60 16 M66 14 L70 17", "none", stroke=dk, sw=1.2)


def privateer(navy="#2c4a8c", blue="#2f53e0", white="#ffffff", grey="#a9b2c4"):
    """A bearded privateer in a cocked hat, from the front; 104 wide and 104
    tall round the origin."""
    sil = "M0 -52 C14 -49 24 -36 52 -34 C49 -20 40 -13 31 -9 L50 -4 C46 0 52 8 54 14 L46 12 C44 18 38 20 32 20 C30 26 26 30 20 30 C14 40 6 46 0 53 Z"
    half = path("M27 -36 C34 -31 42 -30 47 -29.6 C43 -21 36 -17 27 -14 C33 -21 32 -30 27 -36 Z", blue) + path("M-.4 -16 C10 -20 20 -18 26 -13 C16 -13 8 -13 -.4 -10 Z", blue)
    half += path("M4 -5 L20 -9 L17 1 L9 3 L6 0 Z", white) + path("M8 -4.6 L16 -6.4 L13 -2.4 Z", navy) + path("M-.4 1 L3 3 L4 8 L-.4 9 Z", white)
    half += path("M-.4 12 C6 8 12 10 16 14 C10 16 4 15 -.4 16 Z", blue) + path("M34 -1 L46 0 C46 5 48 8 49 10 C42 10 36 6 34 -1 Z", white)
    half += path("M-.4 21 L10 19 C12 28 6 36 -.4 44 Z", blue) + path("M0 18.4 L6 19", "none", stroke=white, sw=1.4)
    crest = path("M0 -43 C4 -38 4 -33 1.4 -29 L-1.4 -29 C-4 -33 -4 -38 0 -43 Z M3 -29 C5 -34 10 -33 9 -29 C7 -30 6 -28 4 -27 Z M-3 -29 C-5 -34 -10 -33 -9 -29 C-7 -30 -6 -28 -4 -27 Z "
                 "M-6 -26.4 L6 -26.4 L6 -24.6 L-6 -24.6 Z M0 -17 L2.4 -23.4 L-2.4 -23.4 Z", white)
    return both(path(sil, grey, stroke=grey, sw=5, join="round")) + both(path(sil.replace("M0", "M-.4"), navy)) + both(half) + crest


def swept_eagle(gold="#f0b41c", ink="#17171a", white="#ffffff"):
    """A swept-back eagle's head facing right; 104 wide and 50 tall round the
    origin."""
    out = path("M-53 9 C-37 -14 -10 -27 14 -25 C27 -24 34 -19 39 -15 C51 -10 55 5 50 24 C46 13 40 9 30 9 C22 11 13 17 7 25 L6 16 C-6 24 -22 22 -35 16 L-28 9 C-37 7 -45 7 -53 9 Z", ink)
    out += path("M-41 3 C-28 -11 -8 -21 14 -20 C22 -19 28 -16 33 -13 L21 -11 C4 -15 -20 -9 -41 3 Z", gold) + path("M-30 5 C-16 -5 0 -8 14 -5 L10 0 C-4 -1 -16 2 -30 5 Z", gold)
    out += path("M25 -9 L38 -11 C47 -7 49 4 48 14 C43 6 35 3 23 4 L19 0 Z", gold) + path("M12 -7.4 L24 -5 L21 -1.6 L14 -3 Z", white)
    return out + path("M30 -2 C36 -3 41 -1 44 2", "none", stroke=ink, sw=1.4)


def mustang(c="#ffffff", dk="#17171a"):
    """A horse galloping right, mane and tail streaming; 86 wide and 62 tall
    from the top left."""
    d = ("M14 26 C8 20 2 22 -3 28 C-2 18 6 12 16 17 C22 14 34 16 44 15 C50 12 54 5 62 3 L63 -1 L67 3 C74 7 78 14 82 20 L78 25 L71 21 L66 20 C64 27 61 31 58 34 C66 36 74 34 80 39 "
         "L86 47 L82 50 L76 43 L62 42 L70 50 L66 58 L62 56 L64 51 L52 40 C44 41 36 39 31 38 C28 44 20 46 14 47 L6 55 L2 52 L10 42 L20 37 L15 34 L4 38 L-2 46 L-6 43 L1 33 L14 29 Z")
    return path(d, c, stroke=dk, sw=1.8, join="round") + path("M61 4 C54 5 50 10 44 11 M60 9 C54 11 51 15 46 16", "none", stroke=dk, sw=1.6) + circle(71, 11, 1.2, dk)


def stinger(gold="#f0b323", dk="#2c1d55", white="#ffffff"):
    """A yellowjacket flying, fists up, stinger out; facing right, 62 wide and
    76 tall from the top left."""
    out = path("M22 26 C8 18 -4 20 -6 28 C-4 38 10 40 24 36 Z M26 24 C16 8 4 4 -2 10 C-4 20 10 28 24 32 Z", white, stroke=dk, sw=1.6)
    out += path("M26 36 C16 42 10 54 14 64 L10 76 L20 68 C32 64 42 52 42 40 Z", gold, stroke=dk, sw=1.8, join="round")
    out += path("M20 42 C26 48 34 50 40 48 L37 54 C30 56 22 53 16 48 Z M13.6 56 C20 60 26 61 31 60 L25 65 C20 66 16 65 14 63 Z", dk)
    out += circle(34, 32, 10.4, gold, stroke=dk, sw=1.8) + path("M40 34 L52 38 L50 45 M28 38 L38 47 L46 48", "none", stroke=dk, sw=3.6, cap="round", join="round")
    out += circle(51, 43, 3.6, white, stroke=dk, sw=1.4) + circle(47, 50, 3.6, white, stroke=dk, sw=1.4)
    out += path("M32 6 C42 0 58 6 58 17 C57 26 46 30 38 27 C28 24 26 11 32 6 Z", gold, stroke=dk, sw=1.8) + path("M40 11 C46 8 52 10 54 15 L44 18 Z", white, stroke=dk, sw=1.3)
    out += path("M39 9 L56 14", "none", stroke=dk, sw=2.2) + circle(50, 14.6, 1.4, dk) + path("M44 23 C48 24 52 23 55 20", "none", stroke=dk, sw=1.6)
    return out + path("M38 4 C38 -4 44 -7 50 -6 M46 4 C48 -2 54 -4 59 -1", "none", stroke=dk, sw=1.5, cap="round")


def plume_helm(gold="#d9ae3e", plume="#6b3f8c", dk="#2f2416"):
    """A knight's closed helm with a trailing plume, facing right; 46 wide and
    50 tall from the top left."""
    out = path("M20 8 C12 -4 -6 0 -6 16 C-6 28 0 34 -4 44 C6 42 12 32 10 22 C14 18 20 16 24 12 Z", plume, stroke=dk, sw=1)
    out += path("M10 14 C14 4 32 2 38 12 L42 24 L38 34 L36 44 L12 46 C14 38 8 26 10 14 Z", gold, stroke=dk, sw=1.5, join="round")
    return out + path("M22 18 L41 20 L40 24 L22 23 Z", dk) + path("M26 30 L38 30 M26 35 L37 35 M18 8 L20 44", "none", stroke=dk, sw=1.4)


def jay(blue="#3f7fd0", dk="#1c2f66", white="#f4f6fa"):
    """A blue jay's crested head, facing right; 60 wide and 56 tall from the
    top left."""
    out = path("M2 40 L-2 24 L4 26 L0 8 L12 14 L14 0 C26 2 38 8 44 18 L60 24 L46 30 C44 42 34 52 18 56 L16 48 L8 52 Z", blue, stroke=dk, sw=2, join="round")
    out += path("M26 24 C32 20 40 20 44 24 C44 34 38 42 28 44 C22 40 22 30 26 24 Z", white) + path("M42 19 L60 24 L46 30 C42 27 41 23 42 19 Z", dk)
    return out + path("M28 22 L40 20 L36 27 Z", dk) + circle(35, 23.4, 1.5, white) + path("M22 14 C18 24 18 36 22 46 M10 18 L16 26 M8 32 L15 36", "none", stroke=dk, sw=2)


def eagle_strike(c="#b8202c", dk="#5a0f16", white="#ffffff", beak="#e8b030"):
    """An eagle striking downward to the right, wings high; 92 wide and 72 tall
    from the top left."""
    wing = "M40 40 C28 36 14 26 2 4 C14 8 26 10 36 14 C46 20 52 28 54 38 Z"
    out = path("M50 36 C52 18 62 6 80 -2 C80 8 76 16 72 20 L78 20 C74 28 68 34 62 40 Z", c, stroke=dk, sw=1.6, join="round") + path(wing, c, stroke=dk, sw=1.6, join="round")
    out += path("M10 8 L36 28 M18 11 L44 30 M27 12 L48 28 M75 5 L58 28 M72 19 L60 33", "none", stroke=dk, sw=1.2)
    out += path("M36 40 C26 44 20 52 12 56 L20 58 L16 64 L28 60 L30 66 C38 62 44 56 48 50 Z", c, stroke=dk, sw=1.6, join="round")
    out += path("M38 42 C46 32 60 32 68 40 C72 48 66 56 56 56 C48 56 40 52 38 42 Z", c, stroke=dk, sw=1.6)
    out += path("M58 36 C66 32 76 36 78 44 C78 50 72 54 66 52 C58 50 54 42 58 36 Z", white, stroke=dk, sw=1.5) + path("M74 40 C82 40 86 46 84 54 C81 50 78 49 74 50 Z", beak, stroke=dk, sw=1.2)
    out += circle(70, 42.6, 1.5, dk) + path("M66 39.4 L73 41", "none", stroke=dk, sw=1.6)
    return out + path("M50 55 L52 64 L48 70 M52 64 L56 70 M52 64 L60 66 M58 55 L64 62 L62 69 M64 62 L70 66", "none", stroke=beak, sw=2.4, cap="round", join="round")


def gator_upright(c="#3f7a3a", dk="#1d3f1f", belly="#d8c98a"):
    """An alligator up on its hind legs, arms out, tail behind; facing right,
    72 wide and 80 tall from the top left."""
    out = path("M30 58 C18 68 6 72 -4 62 C-4 72 2 80 16 79 C28 78 36 72 40 66 Z", c, stroke=dk, sw=1.6, join="round")
    out += path("M24 28 C16 38 16 56 26 66 L22 76 L38 77 L38 70 L46 70 L46 77 L62 77 L56 68 C60 54 56 38 46 28 Z", c, stroke=dk, sw=1.6, join="round")
    out += path("M34 32 C30 42 30 56 37 66 L46 66 C52 56 50 42 46 32 Z", belly) + path("M33 40 L49 40 M32 48 L50 48 M33 56 L49 56", "none", stroke=dk, sw=.9)
    out += path("M22 32 C10 34 8 44 14 50 L20 46 C18 42 20 40 26 40 Z M50 32 C60 34 66 32 70 26 L66 22 C62 26 56 26 50 26 Z", c, stroke=dk, sw=1.5, join="round")
    out += path("M20 10 C20 2 28 0 31 5 C35 -1 43 1 42 8 L64 12 C70 14 69 20 64 20 L46 22 L64 25 C64 30 56 32 46 31 L28 31 C20 28 18 18 20 10 Z", c, stroke=dk, sw=1.6, join="round")
    out += path("M46 21 L49 25 L52 20.6 L55 24.6 L58 20.2 L61 24 L63 20", "none", stroke="#ffffff", sw=1.5)
    return out + circle(26.6, 7, 2.6, "#f4e27a", stroke=dk, sw=1) + circle(37, 7, 2.6, "#f4e27a", stroke=dk, sw=1) + circle(27.2, 7, 1, dk) + circle(37.6, 7, 1, dk) + circle(65, 14.6, 1, dk)


def anchor(c="#6b4488", white="#ffffff"):
    """A stout ship's anchor, 72 wide and 82 tall round the origin."""
    d = ("M0 41 L-12 31 C-24 28 -32 18 -34 4 L-38 8 L-36 -8 L-24 4 L-30 4 C-28 14 -20 20 -6 23 L-6 -22 L-20 -22 L-20 -30 L-6 -30 C-10 -42 10 -42 6 -30 L20 -30 L20 -22 L6 -22 L6 23 "
         "C20 20 28 14 30 4 L24 4 L36 -8 L38 8 L34 4 C32 18 24 28 12 31 Z")
    return path(d, c, stroke=c, sw=1.5, join="round") + path("M-3 -20 L-3 27 M-17 -26 L17 -26 M-31 9 C-27 20 -18 27 -8 29", "none", stroke=white, sw=1.8, cap="round") + circle(0, -35, 2.4, white)


ALL = {"roaring_bear": (roaring_bear, 84, 54), "lion_face": (lion_face, 0, 0), "jaguar_crouch": (jaguar_crouch, 94, 46), "jaguar_walk": (jaguar_walk, 64, 86),
       "knight_charging": (knight_charging, 88, 86), "bronc_rider": (bronc_rider, 84, 90), "hound": (hound, 76, 74), "alligator": (alligator, 104, 30),
       "privateer": (privateer, 0, 0), "swept_eagle": (swept_eagle, 0, 0), "mustang": (mustang, 86, 62), "stinger": (stinger, 62, 76), "plume_helm": (plume_helm, 46, 50),
       "jay": (jay, 60, 56), "eagle_strike": (eagle_strike, 92, 72), "gator_upright": (gator_upright, 72, 80), "anchor": (anchor, 0, 0)}


# --------------------------------------------------------- Mississippi's teams

def pirate_hat(c="#17171a", skin="#c98a5a", red="#9a2a2c", bone="#ffffff"):
    """A scowling pirate in a cocked hat, eye patch and knife in his teeth; 84
    wide and 66 tall from the top left."""
    out = path("M22 28 L62 28 C64 40 60 52 52 59 L42 64 L32 59 C24 52 20 40 22 28 Z", skin, stroke=c, sw=1.4) + path("M22 34 L62 30 L62 27 L22 27 Z", red)
    out += path("M25 46 C30 44 36 48 42 46 C48 48 54 44 59 46 C58 54 52 60 42 65 C32 60 26 54 25 46 Z", "#3a2a22") + path("M34 51 C38 49 46 49 50 51 C47 55 37 55 34 51 Z", "#f4ede0", stroke=c, sw=.8)
    out += path("M46 34 L60 33 C60 40 56 43 52 43 C48 43 46 39 46 34 Z M24 31 L60 36", c, stroke=c, sw=1.4) + path("M27 38 C30 35 35 36 38 39 L28 41 Z", "#ffffff", stroke=c, sw=1) + circle(33, 38.6, 1.5, c) + path("M25 34 L38 37", "none", stroke=c, sw=2.4)
    out += path("M40 38 C39 42 37 44 40 46 L44 46", "none", stroke="#7a4a2c", sw=1.2)
    hat = "M2 22 C10 12 22 12 28 4 C36 -2 50 -2 56 4 C62 12 74 12 82 22 C74 32 62 30 54 26 C46 23 38 23 30 26 C22 30 10 32 2 22 Z"
    out += path(hat, c, stroke="#ffffff", sw=1) + path("M4 22 C12 28 22 27 30 23 C38 20 46 20 54 23 C62 27 72 28 80 22", "none", stroke="#c9a24a", sw=1.3)
    out += circle(42, 10.6, 4.4, bone) + path("M39.6 13 L44.4 13 L44 17 L40 17 Z", bone) + circle(40.4, 10.8, 1.1, c) + circle(43.6, 10.8, 1.1, c) + path("M34 8 L37 11 M34 17 L37 15 M50 8 L47 11 M50 17 L47 15", "none", stroke=bone, sw=1.6, cap="round")
    return out + path("M46 50 L78 57 C72 61 62 60 46 53 Z", "#cfd5da", stroke=c, sw=1) + path("M46 49.6 L36 47.4 L35 51 L46 53.4 Z", "#6a4428", stroke=c, sw=.8) + circle(22, 45, 2.6, "none", stroke="#d8b04a", sw=1.3)


def devil(blue="#1f5fb0", gold="#e6d04a", skin="#8fc0e8", dk="#0f2f6a"):
    """A hooded devil in profile, facing left, horn up and beard to a point; 52
    wide and 68 tall from the top left."""
    out = path("M20 8 C18 4 20 0 24 -4 C25 2 28 4 30 7 C42 10 50 22 50 36 C50 50 48 58 52 66 C42 66 34 62 30 56 L16 46 L10 30 C10 20 14 12 20 8 Z", blue, stroke=gold, sw=3, join="round")
    out += path("M20 8 C18 4 20 0 24 -4 C25 2 28 4 30 7 C42 10 50 22 50 36 C50 50 48 58 52 66 C42 66 34 62 30 56 L16 46 L10 30 C10 20 14 12 20 8 Z", blue, stroke=dk, sw=.8)
    out += path("M11 26 C16 22 24 22 30 26 C34 32 34 42 30 50 C26 56 20 60 14 68 C12 62 8 58 7 53 L4 50 L6 47 L3 45 L5 41 L0 38 C4 35 8 32 9 28 Z", skin, stroke=dk, sw=1, join="round")
    out += path("M8 29 L24 24 L22 29 L12 32 Z", dk) + path("M12 33 L20 31.6 L17 35.4 L12.6 36 Z", "#ffffff", stroke=dk, sw=.7) + circle(14.6, 34, 1.2, dk) + path("M7 47 C12 45 18 45 22 41 M8 51 C12 49.6 14 50 17 48.4 M20 44 C22 48 21 52 18 56", "none", stroke=dk, sw=1.2)
    return out + path("M7 52 C12 54 18 54 24 50 C22 57 18 61 14 67 C12 62 9 58 7 52 Z", dk) + path("M34 12 C42 18 46 28 45 40 M30 10 C36 18 38 28 37 38 M36 50 C38 56 42 60 48 63", "none", stroke=dk, sw=1.4)


def wildcat_swept(c="#1f3a9a", white="#ffffff"):
    """A wildcat's head swept back in streaks, facing right, snarling; 86 wide
    and 50 tall from the top left."""
    d = "M0 4 C12 4 22 8 32 6 L36 0 C42 -2 48 1 50 5 L55 5 L62 0 C68 0 71 5 70 10 C78 13 84 17 86 22 C87 26 86 29 83 31 C78 33 74 32 71 31 C68 33 68 35 70 37 C75 37 79 40 80 45 C76 51 66 52 58 48 C54 46 52 42 51 38 C47 44 41 48 32 48 C37 44 39 40 38 36 C28 39 19 37 13 31 C20 31 25 30 28 27 C18 27 10 23 6 16 C14 18 21 17 26 15 C15 14 6 10 0 4 Z"
    out = path(d, c, stroke=white, sw=3, join="round") + path(d, c)
    out += path("M37 4 C41 2 45 3 47 7 L41 10 Z M61 4 C65 3 67 6 67 10 L62 9 Z", white) + path("M54 17 L66 21 L63 24 C59 24 56 22 54 17 Z M74 20 L81 21 L77 24 Z", white) + circle(62, 21.8, 1.2, c)
    out += path("M60 34 C66 30 74 32 82 29 C80 34 74 34 71 35 C69 37 70 39 73 40 C76 42 77 44 76 46 C68 48 60 44 60 34 Z", white) + path("M62 32.6 L65 39 L67.6 32 Z M77 31.4 L77.4 36 L80 31 Z M66 45.6 L67.6 40.6 L70 46 Z", c)
    return out + path("M32 15 C40 12 46 14 51 11 M35 25 C41 25 46 23 50 26 M41 35 C46 35 49 33 51 30 M56 28 C60 30 64 29 68 27", "none", stroke=white, sw=1.8)


def falcon_mark(c="#46307e", dk="#1a1330", gold="#e8b63a", white="#ffffff"):
    """A falcon's head bowed to the right in a dark cap; 80 wide, 60 tall."""
    d = "M0 8 C16 0 36 -2 50 4 C64 10 74 22 78 40 C80 50 78 56 74 60 C70 52 64 48 56 46 C54 54 56 58 60 62 C46 62 36 58 32 50 C22 52 12 46 8 38 L14 38 C8 32 4 24 4 18 L10 20 C6 16 2 12 0 8 Z"
    out = path(d, gold, stroke=gold, sw=5, join="round") + path(d, dk, stroke=white, sw=1.6, join="round") + path("M8 11 C22 4 40 4 52 11 C60 17 65 26 66 34 C54 26 46 30 38 42 C28 44 18 40 14 32 L20 32 C14 28 11 22 10 17 Z", c)
    return out + path("M60 34 C70 34 76 44 74 56 C70 48 64 45 56 44 Z", "#c98a2c", stroke=dk, sw=.8) + path("M46 33 L60 35 L54 40 L47 39 Z", gold) + circle(54, 37, 1.6, dk) + path("M44 30 L62 32", "none", stroke=dk, sw=2.4)


def bulldog_running(w="#ffffff", dk="#26262c", grey="#b9bdc4"):
    """A bulldog charging right in a spiked collar; 84 wide and 58 tall."""
    out = path("M6 22 C2 18 0 14 2 10 C6 14 10 18 14 18 Z", w, stroke=dk, sw=1.3)
    out += path("M12 30 C6 34 4 42 0 48 L4 53 L12 52 L10 48 C16 44 22 42 26 38 Z", w, stroke=dk, sw=1.3) + path("M48 36 C52 42 58 48 66 52 L74 50 L74 45 L67 44 C64 38 60 34 58 30 Z", grey, stroke=dk, sw=1.3)
    out += path("M8 20 C20 12 34 14 46 12 L58 18 C60 28 56 36 50 40 C44 44 38 40 32 38 C24 40 14 38 9 32 C6 28 6 24 8 20 Z", w, stroke=dk, sw=1.5) + path("M20 34 C18 42 20 48 16 54 L20 58 L29 57 L28 53 C32 48 34 42 34 37 Z", w, stroke=dk, sw=1.3) + path("M40 38 C42 46 46 50 48 56 L58 57 L58 52 L53 50 C52 44 52 38 52 34 Z", w, stroke=dk, sw=1.3)
    out += path("M44 10 C40 18 44 34 52 40 L58 36 C52 30 50 20 54 10 Z", dk) + "".join(path(f"M{x} {y} l-4 {b} l5 1.6 Z", grey, stroke=dk, sw=.6) for x, y, b in ((45, 14, 2), (45, 21, 2), (47, 28, 3), (50, 34, 4)))
    out += path("M50 10 C54 2 66 0 74 4 C80 6 83 12 82 18 C86 22 85 30 80 33 C72 37 60 36 56 30 C50 26 48 16 50 10 Z", w, stroke=dk, sw=1.6) + path("M52 8 C46 6 44 0 46 -4 C52 -4 58 -2 60 3 Z M72 3 C74 -2 78 -4 82 -4 C83 1 81 5 78 7 Z", grey, stroke=dk, sw=1.2)
    out += path("M58 14 L67 17 M76 17 L81 15", "none", stroke=dk, sw=2) + circle(64, 18.6, 1.5, dk) + circle(77.6, 18.6, 1.4, dk) + path("M69 20 C71 18 77 18 78 20 C78 23 75 24 73.6 24 C72 24 69 23 69 20 Z", dk) + path("M58 28 C62 24 69 24 73.6 27 C77 24 82 25 83 28 M61 30 C66 33 78 33 82 29", "none", stroke=dk, sw=1.4)
    return out + path("M63 31 L64.6 27 L66.6 31.6 Z M78 31.6 L79.6 27.4 L81 30.6 Z", w, stroke=dk, sw=.8) + path("M54 20 C55 24 56 27 59 29 M16 20 C14 26 16 32 20 34 M34 18 C30 24 32 32 36 36", "none", stroke=grey, sw=1.3)


def tomcat(w="#ffffff", dk="#24304a", grey="#aeb6c4"):
    """A striped tomcat stalking left, fists up; 76 wide and 62 tall."""
    tail = "M56 28 C64 22 70 26 69 34 C68 42 74 46 79 41"
    out = path(tail, "none", stroke=dk, sw=9.4, cap="round") + path(tail, "none", stroke=w, sw=6.6, cap="round") + path("M62 22.6 L63 28.4 M66.6 28 L72 27 M66 35 L71.6 36 M70 43 L74 39", "none", stroke=dk, sw=2)
    out += path("M44 44 C48 50 50 56 46 60 L58 61 C62 54 60 44 56 36 Z M24 42 C22 50 24 56 18 60 L31 61 C35 54 35 48 36 42 Z", w, stroke=dk, sw=1.4) + path("M22 24 C32 16 48 14 58 22 C62 30 60 40 54 46 C44 50 32 48 25 42 Z", w, stroke=dk, sw=1.5)
    out += path("M34 20 L38 30 M42 17.6 L45 28 M50 18.6 L51 29 M57 24 L55 33 M46 48 L44 40 M53 46 L50 39 M56 50 L50 51 M31 52 L26 52", "none", stroke=dk, sw=2.4, cap="round") + path("M22 34 C14 34 6 38 2 44 C0 50 6 53 11 50 C18 48 26 46 30 40 Z", w, stroke=dk, sw=1.5) + path("M4 47 l5 -3 M7 50 l5 -3 M17 36 l3 6", "none", stroke=dk, sw=1.4)
    out += path("M8 6 L6 -4 L15 0 C19 -2 25 -2 29 0 L37 -3 L36 7 C40 14 38 24 32 28 C26 33 16 33 11 28 C5 23 4 13 8 6 Z", w, stroke=dk, sw=1.6, join="round") + path("M9 -1 L10 3 L13 1 Z M35 0 L33 4 L31 1.4 Z", grey) + path("M22 -1 L22 6 M17 0 L18 5 M27 0 L26 5 M6 14 l5 1 M6 19 l5 -1 M37 14 l-5 1 M37 19 l-5 -1", "none", stroke=dk, sw=1.7)
    return out + path("M11 11 L19 14 L18 17 C15 18 12 16 11 11 Z M33 11 L25 14 L26 17 C29 18 32 16 33 11 Z", dk) + circle(16, 14.6, 1, w) + circle(28, 14.6, 1, w) + path("M19.6 19 L24.4 19 L22 21.6 Z", dk) + path("M13 23 C17 20 20 23 22 21.6 C24 23 27 20 31 23 C29 29 15 29 13 23 Z", dk) + path("M15 23.4 L16.6 26.4 L18 23.4 Z M26 23.4 L27.4 26.4 L29 23.4 Z", w)


def bulldog_lying(c="#aab0ba", dk="#33363e", hi="#e6e9ed"):
    """A bulldog lying with its chin on its paws, facing right; 58 wide, 36 tall."""
    out = path("M2 32 C0 20 6 10 18 8 C28 6 36 8 40 12 L44 32 Z", c, stroke=dk, sw=1.3) + path("M8 32 C6 24 12 20 18 22 C23 24 24 30 22 34 L8 34 Z", hi, stroke=dk, sw=1) + path("M30 30 L54 30 C58 31 58 36 54 36 L30 36 Z", hi, stroke=dk, sw=1.1) + path("M48 31 L48 35 M52 31 L52 35", "none", stroke=dk, sw=.8)
    out += path("M30 8 C32 2 40 -1 46 1 C54 2 58 8 57 14 C60 18 60 26 55 28 C48 31 38 31 33 27 C28 22 28 13 30 8 Z", hi, stroke=dk, sw=1.4) + path("M31 9 C27 9 25 13 26 18 C30 18 33 14 34 9 Z M52 4 C56 3 59 6 60 10 C58 12 56 12 54 10 Z", c, stroke=dk, sw=1)
    return out + path("M37 11 L43 13 M54 11 L50 13", "none", stroke=dk, sw=1.6) + circle(41, 15, 1.3, dk) + circle(51.4, 15, 1.2, dk) + path("M44 17 C45 15.6 50 15.6 51 17 C51 20 48.6 21 47.4 21 C46 21 44 20 44 17 Z", dk) + path("M36 25 C39 20 45 20 47.4 23 C50 20 55 20 57 24 M39 27 C44 29.6 51 29.6 55 27", "none", stroke=dk, sw=1.2) + path("M41 27.6 L42 24.6 L43.6 28.2 Z", "#ffffff", stroke=dk, sw=.6)


def hornet_strike(gold="#e0b23a", dk="#17171a", wing="#ffffff"):
    """A hornet driving down to the left, wings back, barred tail curled under;
    76 wide and 76 tall from the top left."""
    out = path("M28 30 C40 16 56 4 72 0 C76 6 60 24 36 36 Z", wing, stroke=dk, sw=2.2) + path("M34 34 C50 26 66 20 74 20 C74 28 56 38 38 40 Z", wing, stroke=dk, sw=2.2) + path("M34 30 C46 18 58 8 70 3 M40 28 L56 16 M40 36 C52 30 64 25 72 22", "none", stroke=dk, sw=1)
    d = "M28 40 C40 38 48 46 46 56 C44 66 34 72 20 76 C24 70 26 66 24 60 C22 52 22 44 28 40 Z"
    out += path(d, gold, stroke=dk, sw=2) + path("M26 46 C34 44 42 46 46 52 L46 57 C40 50 32 50 24 53 Z M24.6 58 C32 55 40 57 43 62 L40 66 C35 61 30 61 25.4 63 Z M25 67 C29 65 33 66 36 69 L31 72 C29 70 26 70 23.6 71 Z", dk)
    out += path("M24 28 C32 26 38 32 36 40 C32 44 24 42 21 37 Z", dk) + path("M2 28 C2 18 12 12 21 15 C29 18 32 26 29 33 C24 40 12 40 7 36 L0 40 Z", gold, stroke=dk, sw=2, join="round")
    out += path("M4 28 C8 22 14 21 19 24 C17 30 10 32 5 32 Z", "#2f6a3f", stroke=dk, sw=1.2) + path("M4 25 L20 21", "none", stroke=dk, sw=2.2) + path("M14 14 C10 8 6 6 0 8 M19 14 C17 6 13 2 8 2", "none", stroke=dk, sw=1.8, cap="round")
    return out + path("M26 42 C18 46 14 52 8 54 M30 44 C22 52 18 60 12 62", "none", stroke=dk, sw=1.8, cap="round")


def split_panther(red="#e0322c", dk="#1a1618"):
    """A panther's face from the front, half red and half black; about 76 wide
    and 84 tall round the origin."""
    half = "M0 -36 C8 -38 16 -38 20 -36 C26 -42 36 -42 38 -36 C39 -28 35 -22 32 -18 C37 -6 36 8 30 18 C24 32 12 42 0 46 Z"
    out = path(half, dk) + g(path(half, red), s=-1, sy=1) + path(half, "none", stroke=dk, sw=2) + g(path(half, "none", stroke=dk, sw=2), s=-1, sy=1)
    det = path("M24 -32 C28 -37 34 -37 35 -33 C35 -28 32 -24 29 -22 Z", red) + path("M6 -8 L25 -15 L22 -5 C16 -2 10 -3 6 -8 Z", "#f0b23a") + path("M0 6 C6 3 10 4 13 9 C10 12 6 12 0 11 Z", red) + path("M3 16 C10 13 17 14 22 10 C20 22 12 30 0 33 L0 27 C6 26 11 23 13 20 Z", red) + path("M4 -30 C8 -22 8 -14 4 -10 M14 -30 C15 -25 15 -21 12 -17 M30 0 C26 4 24 6 19 7", "none", stroke=red, sw=2)
    det2 = path("M24 -32 C28 -37 34 -37 35 -33 C35 -28 32 -24 29 -22 Z", dk) + path("M6 -8 L25 -15 L22 -5 C16 -2 10 -3 6 -8 Z", "#f0b23a", stroke=dk, sw=2) + path("M0 6 C6 3 10 4 13 9 C10 12 6 12 0 11 Z", dk) + path("M3 16 C10 13 17 14 22 10 C20 22 12 30 0 33 L0 27 C6 26 11 23 13 20 Z", dk) + path("M4 -30 C8 -22 8 -14 4 -10 M14 -30 C15 -25 15 -21 12 -17 M30 0 C26 4 24 6 19 7", "none", stroke=dk, sw=2)
    eye = circle(16, -9, 1.8, dk)
    return out + det + eye + g(det2 + eye, s=-1, sy=1)


def leaping_tiger(c="#8fa3c4", dk="#1c3a78", w="#ffffff"):
    """A tiger bounding right over a letter; 82 wide and 44 tall."""
    out = path("M10 20 C4 18 0 12 2 4 C4 0 9 0 9 4 C6 8 8 13 14 15 Z", c, stroke=dk, sw=1.3) + path("M10 18 C20 10 38 10 50 10 L58 16 C58 24 52 29 44 29 C34 30 24 30 18 34 C16 38 18 41 14 44 L6 43 C8 38 6 34 7 28 C7 24 8 20 10 18 Z", c, stroke=dk, sw=1.4)
    out += path("M46 26 C52 32 60 34 66 33 L70 37 L66 41 C56 42 46 38 40 29 Z", w, stroke=dk, sw=1.3) + path("M54 22 C60 26 68 26 74 23 L81 26 L79 31 C70 34 60 32 52 27 Z", c, stroke=dk, sw=1.3)
    out += path("M50 6 C50 1 54 -1 57 2 C61 0 66 0 69 2 C72 -1 76 1 75 6 C78 11 77 18 72 21 C67 25 58 25 54 21 C49 17 48 11 50 6 Z", w, stroke=dk, sw=1.5) + path("M52 6 C56 3 60 3 63 3 L63 9 L58 10 Z M74 6 C71 3 67 3 63 3 L63 9 L69 10 Z", c)
    out += path("M56 11 L60.6 12.6 M70 11 L66 12.6 M61 15.6 L65 15.6 L63 18 Z M57 19 C60 21 66 21 69 19 M51 11 l3 .6 M51 15 l3 -.4 M75.4 11 l-3 .6 M75 15 l-3 -.4 M61 4 l0 4 M65.4 4 l0 4", dk, stroke=dk, sw=1.3)
    return out + path("M20 13 l2 9 M27 11.4 l1.6 10 M34 10.6 l1 10 M41 10.4 l.6 9 M14 17 l3 7 M10 28 l7 1 M9 35 l7 -1 M2 9 l5 0 M58 27 l1 4 M65 28 l.6 4", "none", stroke=dk, sw=2, cap="round")


def tiger_crouch(o="#e8a63a", dk="#2a1f1a", w="#fdf6e6"):
    """A tiger's head and shoulders, turned to the right; 62 wide, 58 tall."""
    out = path("M4 58 C0 44 4 30 14 22 C20 32 34 50 46 58 Z", o, stroke=dk, sw=1.4) + path("M8 34 L18 42 M5 44 L18 51 M14 27 L22 36 M22 56 L28 50", "none", stroke=dk, sw=2.6)
    out += path("M14 8 C10 4 10 -1 15 -2 C19 -3 23 0 24 3 C30 0 38 0 44 3 C47 -1 53 -2 55 2 C57 6 54 10 52 12 C55 18 54 24 51 27 C55 32 54 40 47 43 C40 47 31 46 26 41 C17 38 11 28 12 18 Z", o, stroke=dk, sw=1.5)
    out += path("M27 30 C31 25 37 27 39 30 C43 26 49 27 51 31 C53 37 49 43 43 43 C36 45 29 42 27 30 Z M22 19 C26 15 31 16 33 20 L26 22 Z M43 20 C46 16 50 16 52 19 L48 22 Z", w) + path("M35 27 L43 27 L39 32 Z", "#c8707a", stroke=dk, sw=.8)
    out += path("M30 35 C33 39 45 39 48 35 L46 41 C42 44 36 44 32 41 Z", "#7a2430", stroke=dk, sw=1) + path("M32 36.6 L33.4 40 L35 37.6 Z M43.4 37.6 L45 40 L46.4 36.6 Z", w) + path("M24 19 L32 20.6 M51.6 18.6 L45 20.6", "none", stroke=dk, sw=1.8) + circle(29, 20.6, 1.3, dk) + circle(47.4, 20.4, 1.2, dk)
    return out + path("M34 2 L35 11 M40 2 L39 11 M28 3 L31 11 M46 4 L43 11 M13 14 L21 16 M12 21 L20 22 M14 28 L22 27 M19 35 L25 32 M15 1 L19 5 M53 3 L50 6", "none", stroke=dk, sw=2.2, cap="round")
