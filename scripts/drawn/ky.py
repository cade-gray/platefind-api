"""Kentucky specialty plates, drawn against the KYTC Plate List app
(secure2.kentucky.gov/kytc/plates/web/, Dec 2026); the reference images are in
reference-images/kentucky/.

Kentucky's frame: a rounded colour panel inside a white margin, KENTUCKY in
wide humanist capitals across the top, the sponsor's picture at the left, its
line along the bottom, and PLACE DECAL HERE at the lower right (on a white box
when the panel is coloured there). The catalog images leave the serial off;
the app's plate mask is a symbol space and six characters, so the drawings set
six dies right of the picture.

This module holds the frame and the first part of the Special License Plates;
ky_causes.py, ky_college.py and ky_military.py hold the rest. Emblems shared
with other states come from greek.py, badges.py, insignia.py and honors.py."""

import dies
from al_college import sm
from kit import OLDSERIF, SANS, drawn, g, path, rect, text
from lettering import lab as _lab

KY = "Kentucky"
WHITE = "#ffffff"
INK = "#17161a"
NAVY = "#1f2f7a"
BLUE = "#1c5aa8"
GILL = "'Gill Sans','Gill Sans MT',Optima,Candara,'Trebuchet MS',sans-serif"
COOPER = "'Cooper Black','Bookman Old Style',Rockwell,Georgia,serif"
HAND = "'Comic Sans MS','Chalkboard SE','Marker Felt',cursive"
COPPER = "Copperplate,'Copperplate Gothic Bold','Trajan Pro',Optima,Georgia,serif"
FUT = "Futura,'Avenir Next','Century Gothic','Trebuchet MS',sans-serif"

# KENTUCKY as printed, cap line y=12, baseline y=30.7
_K = "M{0} 12 L{1} 12 L{1} 20.8 L{2} 12 L{3} 12 L{4} 20.3 L{5} 27.6 C{6} 29.2 {7} 30.3 {8} 30.7 L{9} 30.7 C{10} 30.6 {11} 29.6 {12} 28.4 L{1} 21.6 L{13} 30.7 L{0} 30.7 Z"


def _k(x):
    v = [x, x + 4.1, x + 10.8, x + 15.1, x + 7.2, x + 12.8, x + 14.2, x + 15.2, x + 16.4, x + 12.6, x + 11.4, x + 10.4, x + 9.3, x + 4.2]
    return _K.format(*(f"{a:.1f}" for a in v))


NAME = " ".join((
    _k(75.7),
    "M95.5 12 L105.8 12 L105.5 15.3 C103.6 14.8 101.6 14.8 99.5 14.8 L99.5 19.8 L105.4 19.4 L105.1 22.6 L99.5 22.1 L99.5 28.2 C102 28.4 104.4 28.2 106.4 27.9 L105.9 30.7 L95.5 30.7 Z",
    "M110.2 11.6 L122.9 23.9 L122.5 12 L126.1 12 L125.7 31.2 L112.9 19 L113.3 30.7 L109.6 30.7 Z",
    "M129.6 12 L146 12 L145.6 15.2 C143.6 14.8 141.6 14.8 139.5 14.8 L139.6 30.7 L135.5 30.7 L135.7 14.8 C133.4 14.8 131.4 14.8 129.2 15.2 Z",
    "M149 12 L153.1 12 L153.1 23.6 C153.1 26.8 154.6 28.5 157.2 28.5 C159.8 28.5 161.4 26.8 161.4 23.6 L161.3 12 L164.4 12 L164.3 23.8 C164.2 28.6 161.4 31.1 156.9 31.1 "
    "C152 31.1 149.4 28.6 149.3 23.8 Z",
    "M184.5 12.6 L184.1 16.2 C182.2 14.8 180.2 14.1 178.2 14.1 C174.2 14.1 171.7 16.9 171.7 21.2 C171.7 25.7 174.6 28.4 178.8 28.4 C180.8 28.4 182.8 27.9 184.4 27 "
    "L183.8 30.3 C182 30.9 180.2 31.1 178.4 31.1 C171.9 31.1 167.7 27.2 167.7 21.5 C167.7 15.7 172.1 11.6 178.6 11.6 C180.8 11.6 182.8 11.9 184.5 12.6 Z",
    _k(187.5),
    "M207.3 12 L212.1 12 L216.6 20 L220.4 12 L224 12 L217.8 23.4 L217.9 30.7 L213.8 30.7 L213.9 23.8 Z"))


def lab(x, y, body, size, fill, w=None, family=SANS, weight="700", **kw):
    return _lab(x, y, body, size, fill, w, family, weight, **kw)


def clip(k, d, body):
    k._n += 1
    cid = k.id(f"c{k._n}")
    k.defs.append(f'<clipPath id="{cid}"><path d="{d}"/></clipPath>')
    return f'<g clip-path="url(#{cid})">{body}</g>'


PANEL = "M18 7 L282 7 C288.6 7 293 11.4 293 18 L293 132 C293 138.6 288.6 143 282 143 L18 143 C11.4 143 7 138.6 7 132 L7 18 C7 11.4 11.4 7 18 7 Z"


def panel(k, body, d=PANEL):
    """Art clipped to the coloured panel (or to d)."""
    return clip(k, d, body)


def small_caps(x, y, body, size, fill, w, family=OLDSERIF, weight="700", low=.78):
    """Capitals and small capitals over a set width."""
    out, last = "", None
    for ch in body:
        lo = ch.islower()
        if lo != last and ch != " ":
            out += ("</tspan>" if last is not None else "") + f'<tspan font-size="{round(size * (low if lo else 1), 2)}">'
            last = lo
        out += ch.upper().replace("&", "&amp;")
    return (f'<text x="{x}" y="{y}" text-anchor="middle" font-family="{family}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
            f'textLength="{w}" lengthAdjust="spacingAndGlyphs">{out}</tspan></text>')


# consonants that never spell a word, without the I, Q and U Kentucky's mask bars
def serial(k):
    c = dies.letters(k.slug, 2)
    return c.replace("Q", "K") + k.number(4)


def plate(design, fill=WHITE, head=INK, ink=None, sx=(92, 284), decal=False, full=False, head_edge=None, decal_ink=None, edge=None, sy=45, sh=58,
          chars=None, low=True):
    """Register a plate: the panel in `fill` (a colour or k -> paint), KENTUCKY in `head`, the function's art, then the serial.
    `decal` puts the white box behind PLACE DECAL HERE; `full` drops the white margin; `low` keeps the serial above a tagline."""
    def deco(fn):
        @drawn(KY, design)
        def paint(k):
            f = fill(k) if callable(fill) else fill
            dark = _dark(fill if isinstance(fill, str) else head) if isinstance(fill, str) else head in (WHITE,)
            k.face = f if full else "#fdfdfd"
            if not full and f != WHITE:
                k.add(path(PANEL, f))
            fn(k)
            e = {} if not head_edge else dict(stroke=head_edge, sw=2, join="round")
            if head:
                k.add((path(NAME, head_edge, **e) if head_edge else "") + path(NAME, head))
            kw = dict(edge=edge) if edge else {}
            k.top.insert(0, dies.fit(chars or serial(k), sx[0], sx[1], sy, sh, 7, ink or (WHITE if dark else INK), .8, **kw))
            dc = decal_ink or (INK if decal or not dark else WHITE)
            k.over((rect(253, 118, 31, 21.4, WHITE, 1) if decal else "") +
                   "".join(text(268.4, 124.6 + i * 5.8, w, 4.7, dc, "800", SANS) for i, w in enumerate(("PLACE", "DECAL", "HERE"))))
        return paint
    return deco


def _dark(c):
    c = c.lstrip("#")
    r, g_, b = (int(c[i:i + 2], 16) for i in (0, 2, 4))
    return .3 * r + .59 * g_ + .11 * b < 120


# Kentucky's outline, drawn over x 26..271, y 20..122
STATE = ("M32 122.4 L33.6 118 L37 121 L39.6 118 L39 113 L41 110 L41.4 105 L39.4 101 L43 96.4 L47 95 L53 97.6 L61 101 L63.2 98 L61 92 L63 88.4 L70 86.2 L75.4 85 "
         "L72 78 L77 73.4 L80 68.4 L83 70 L88 69 L88.8 71.4 L90.4 66 L92.4 68.4 L97 67.4 L104 70.6 L106 73.6 L109 68 L116 65.4 L119 69 L122 71.4 L125 67 L126 63 "
         "L128 61 L131 57.6 L134 63 L138 64 L141 66.6 L145 64 L146 57 L148 54 L153 52 L155 47.4 L161 44 L160.4 37 L166 36.4 L168.6 38 L174 35 L180 33.4 L182 30 "
         "L179 26 L178 23 L183 20.4 L187 23 L193 27 L198 29 L200 33.6 L206 35 L212 35.4 L217 40.2 L222 38 L229 41.4 L235 41 L239 37 L243 35.6 L244 42 L249 44 "
         "L252 49 L252.6 55 L251 60 L255 66 L260 73 L263 78.6 L271.4 83 L260 93 L250 98 L247.4 103 L242 107 L236 109 L233 113 L225 115.6 L220 117 L216 119.4 "
         "L195 119.4 L170 118 L82 117 L75 116 L76 122.4 Z")


def ky_shape(x, y, w, fill, **kw):
    """The state's outline, w wide, its top left at (x, y)."""
    s = w / 245.4
    return g(path(STATE, fill, **kw), round(x - 26 * s, 2), round(y - 20.4 * s, 2), round(s, 4))


def blob(pts, fill, **kw):
    return path(sm(pts), fill, **kw)


def pen(pts, c, sw=1, close=False, **kw):
    return path(sm(pts, close=close), "none", stroke=c, sw=sw, cap="round", join="round", **kw)


def grass(x0, x1, y, h, c, step=2.2, sw=.9, seed=1):
    d, x, i = "", x0, seed
    while x < x1:
        i = (i * 73 + 41) % 997
        d += f"M{x:.1f} {y} Q{x + (i % 5 - 2) * .4:.1f} {y - h * .5:.1f} {x + (i % 7 - 3) * .8:.1f} {y - h * (.5 + (i % 50) / 100):.1f}"
        x += step * (.7 + (i % 60) / 100)
    return path(d, "none", stroke=c, sw=sw, cap="round")
