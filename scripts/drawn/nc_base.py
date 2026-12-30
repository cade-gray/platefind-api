"""North Carolina's shared pieces, drawn against NCDMV's Special Registration
Plate Guidebook (4th ed., March 2025): the First in Flight base most plates
print, the embossed blue dies, and the stacked plate letters.

    @nc("Rotary International")
    def rotary(k):
        flight(k, suffix="RI")             # base, serial, letters, NORTH CAROLINA
        k.add(fit("clubs.rotary", 46, 76, h=62))

The emblem goes in the space left of the serial: about x 8 to 108, y 34 to 120."""

import dies
from kit import SANS, drawn, line, path, poly
from lettering import lab

NC = "North Carolina"
RED = "#d9202c"
BLUE = "#1433a6"
INK = "#1d4a78"      # the darker blue of the stacked letters
SKY = "#4aa3dc"


def nc(design):
    return drawn(NC, design)


def flyer(c="#2f94d8", opacity=.9):
    """The 1903 Wright Flyer as the plate sketches it: two long wings seen from
    below, climbing to the right behind "in", with struts and wires."""
    def at(u, v, d):                      # along the span, down between the wings, wing depth
        return 107 + u * 84 + d * 9, 29 - u * 23 + v * 21 - d * 6
    out = ""
    for v in (0, 1):
        out += poly([at(0, v, 0), at(1, v, 0), at(1, v, 1), at(0, v, 1)], c, .34, stroke=c, sw=1.1)
        out += "".join(line(*at(i / 14, v, 0), *at(i / 14, v, 1), c, .5) for i in range(15))
    for i in range(7):
        a, b = at(i / 6, 0, 0), at(i / 6, 1, 0)
        out += line(*a, *b, c, .9) + line(*at(i / 6, 0, 1), *at(i / 6, 1, 1), c, .6)
        if i < 6:
            out += line(*a, *at((i + 1) / 6, 1, 0), c, .45) + line(*b, *at((i + 1) / 6, 0, 0), c, .45)
    out += line(150, 34, 171, 40, c, 1) + line(150, 40, 171, 40, c, .8) + poly([(168, 36), (178, 33), (180, 38), (170, 41)], c, .4, stroke=c, sw=.6)
    return f'<g opacity="{opacity}">{out}</g>'


def grass(k, wash="#8fcdf0", blade="#3b9ad6", top=0):
    """Blue sea oats and spray along the bottom, tallest at the left."""
    k.add(path("M0 139 C24 132 46 142 76 137 C112 131 140 141 176 137 C214 132 250 141 300 134 L300 150 L0 150 Z",
               k.lin([(0, wash, .55), (1, blade, .95)], name="surf")))
    far, near = "", ""
    for i in range(104):
        x = -2 + i * 2.9 + (i * 37) % 5 * .5
        h = 14 + (i * 29) % 25 + (10 if x < 60 or x > 235 else 0) + top
        lean = 5 + (i * 13) % 9
        y = 140 + (i * 7) % 6
        d = f"M{x:.1f} {y} Q{x + lean * .2:.1f} {y - h * .6:.1f} {x + lean:.1f} {y - h}"
        if i % 3 == 0:                    # a seed head on some stems
            d += f" M{x + lean * .72:.1f} {y - h * .8:.1f} L{x + lean + 2.6:.1f} {y - h * .92:.1f} M{x + lean * .5:.1f} {y - h * .66:.1f} L{x + lean + 1.6:.1f} {y - h * .76:.1f}"
        if i % 2:
            near += d
        else:
            far += d
    k.add(path(far, "none", stroke=wash, sw=1.1, cap="round"), path(near, "none", stroke=blade, sw=.7, opacity=.85, cap="round"))


def serial(k, chars, x0, x1, y=40, h=73, s=6.6, fill=BLUE, ratio=.79, inner="#5f7fe0", **kw):
    """The embossed number between outer edges x0 and x1."""
    k.over(dies.fit(chars, x0, x1, y, h, s, fill, ratio, inner=inner, inner_w=.7, **kw))


def stack(k, chars, x=281, y=41, w=17, h=29, s=4.6, gap=8, fill=INK):
    """The plate letters, one above the other; x is their centre."""
    k.over("".join(dies.run(c, x - w / 2, y + i * (h + gap), w, h, s, w, fill) for i, c in enumerate(chars)))


# The state name's wide, geometric capitals, 100 tall: (width, outline). Holes
# run the other way round, so each letter is a plain fill.
_CAP = {
    "N": (100, "M0 0 L27 0 L73 42 L73 0 L100 0 L100 100 L73 100 L73 75 L27 35 L27 100 L0 100 Z"),
    "O": (108, "M54 -3 C87 -3 108 20 108 50 C108 80 87 103 54 103 C21 103 0 80 0 50 C0 20 21 -3 54 -3 Z "
               "M54 23 C38 23 28 35 28 50 C28 65 38 77 54 77 C70 77 80 65 80 50 C80 35 70 23 54 23 Z"),
    "R": (99, "M0 0 L52 0 C78 0 90 14 90 31 C90 47 80 56 68 59 C75 70 85 76 99 77 L99 100 C68 100 48 88 38 62 L27 62 L27 100 L0 100 Z "
              "M27 23 L27 41 L50 41 C58 41 62 38 62 32 C62 26 58 23 50 23 Z"),
    "T": (84, "M0 0 L84 0 L84 25 L55.5 25 L55.5 100 L28.5 100 L28.5 25 L0 25 Z"),
    "H": (94, "M0 0 L27 0 L27 34 L67 34 L67 0 L94 0 L94 100 L67 100 L67 58 L27 58 L27 100 L0 100 Z"),
    "C": (79, "M79 1 L79 25 C48 21 28 31 28 50 C28 69 48 79 79 75 L79 99 C28 107 0 84 0 50 C0 16 28 -7 79 1 Z"),
    "A": (97, "M36 0 L68 0 L97 100 L69 100 L64 82 L33 82 L28 100 L0 100 C8 62 20 28 36 0 Z M54 20 C47 34 42 48 38 62 L64 62 Z"),
    "L": (71, "M0 0 L27 0 L27 75 L71 75 L71 100 L0 100 Z"),
    "I": (27, "M0 0 L27 0 L27 100 L0 100 Z"),
}
_AT = (("N", 0), ("O", 116), ("R", 239), ("T", 346), ("H", 439), ("C", 604), ("A", 686), ("R", 800), ("O", 903), ("L", 1028),
       ("I", 1110), ("N", 1158), ("A", 1265))


def wordmark(x, y, w, h, fill, stroke=None, sw=None, opacity=None):
    """NORTH CAROLINA in the plate's own capitals: centred on x, standing on y."""
    u, v, out = w / 1362, h / 100, []
    for ch, left in _AT:
        tokens = _CAP[ch][1].replace("L", "L ").replace("M", "M ").replace("C", "C ").split()
        nums = 0
        for t in tokens:
            if t.isalpha():
                out.append(t)
            else:
                out.append(f"{x - w / 2 + (left + float(t)) * u:.1f}" if nums % 2 == 0 else f"{y - h + float(t) * v:.1f}")
                nums += 1
    d = " ".join(out)
    return (path(d, fill, stroke=stroke, sw=sw * 2, opacity=opacity) if stroke else "") + path(d, fill, opacity=opacity)


def bottom(k, fill=RED, y=143, w=250, size=26, x=147, stroke=None, sw=None, opacity=None):
    """NORTH CAROLINA across the bottom, w wide, in capitals .72 of `size` tall."""
    k.over(wordmark(x, y, w, size * .72, fill, stroke, sw, opacity))


def flight(k, suffix=None, prefix="", chars=None, x0=None, x1=None, sx=281, n=4):
    """The whole First in Flight base. `suffix` stacks two letters at the right
    ("RI"); `prefix` puts a letter in front of the number ("T" for T1234).
    x0/x1 move the number's edges; sx moves the stacked letters; chars replaces
    the sample number."""
    k.face = "#ffffff"
    k.add(flyer())
    grass(k)
    for word, x, w in (("First", 92, 50), ("in", 142, 17.5), ("Flight", 199, 64)):
        k.add(lab(x, 29, word, 23, RED, w, SANS, "700"))
    chars = chars or prefix + k.number(n)
    if x1 is None:
        x1 = 262 if suffix else 290
    if x0 is None:
        x0 = x1 - (len(chars) - 1 + .79) * (36.5 if len(chars) < 5 else 33.4)
    serial(k, chars, x0, x1)
    if suffix:
        stack(k, suffix, sx)
    bottom(k)
