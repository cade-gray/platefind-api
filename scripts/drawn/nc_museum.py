"""North Carolina's Acrocanthosaurus plate, first issued in December 2025 and
so not in the March 2025 guidebook. Drawn against the N.C. Museum of Natural
Sciences' own picture of it."""

from kit import SERIF, circle, ellipse, path, rect, text
from lettering import lab
from nc_base import nc, serial, stack

BONE = "#1d1a1b"
PALE = "#d5e8b5"
LEAF = "#bcdb85"
BLUE = "#0a69b3"


def _teeth(p, q, n, size, up=False):
    """A row of curved teeth from p to q, longest a third of the way along."""
    out = ""
    for i in range(n):
        t = i / (n - 1)
        x, y = p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t + (1.6 * t * (1 - t) if not up else 0)
        s = size * (1.15 - abs(t - .4) * .8) * (1 if i % 3 else .8)
        d = -1 if up else 1
        if up:
            out += f"M{x:.1f} {y:.1f} Q{x + s * .9:.1f} {y - s * .15:.1f} {x + s * 1.05:.1f} {y + d * s * .8:.1f} Q{x + s * .5:.1f} {y:.1f} {x + .6:.1f} {y + 1.7:.1f} Z"
        else:
            out += f"M{x:.1f} {y:.1f} Q{x + .4:.1f} {y + s * .7:.1f} {x - s * .55:.1f} {y + s:.1f} Q{x + s * .8:.1f} {y + s * .8:.1f} {x + 1.9:.1f} {y + .5:.1f} Z"
    return out


def acro_skeleton(c=BONE, light=PALE):
    """An Acrocanthosaurus skeleton's head and neck, jaws open, facing right,
    with the tall neck spines; in plate coordinates, x 0 to 101, y 28 to 122."""
    spines = ""
    for bx, by, tx, ty, w in ((3, 66, -4, 56, 3), (11, 60, 3, 48, 3.2), (20, 53, 10.5, 40.5, 3.4), (29, 47, 22, 32.5, 3.6),
                              (37, 44, 37, 30, 3.9), (44.5, 45, 44, 31.5, 3)):
        spines += path(f"M{bx} {by} L{tx} {ty}", "none", stroke=c, sw=w, cap="round") + ellipse(tx, ty, w * .86, w * .7, c, rotate=20)
    neck = path("M-2 66 C8 60 18 50 31 45 C40 41.5 47 43 50 47 L46 62 L32 66 C27 70 24 77 19 84 C14 91 7 92 -2 92 Z", c)
    ribs = "".join(path(f"M{x} {y} C{x - 2} {y + 7} {x - 5} {y + 11} {x - 8} {y + 15}", "none", stroke=c, sw=1.5, cap="round")
                   for x, y in ((32, 62), (28.5, 66), (25, 71), (21, 77), (17, 83), (12, 88)))
    ribs += path("M4 90 C4 98 3 106 0 114 M10 88 C9 95 8 101 7.6 104", "none", stroke=c, sw=1.9, cap="round")
    shoulder = path("M-2 116 C4 114 6 115 7 112 L9 115 L11.5 111.5 L13 114 C18 114 20 118 20.5 123 L-2 123 Z", c)
    skull = path("M47 48 C50 43 53 43 54.5 41.5 C57 39.6 60.6 40.4 62 43.4 C66 42.8 68.6 45 71 45 C74.6 44.8 76.6 48.6 79 52.4 "
                 "C85 60.6 92 69.6 96.4 77 C99.6 82.4 102 87.4 101 91 C100 94 96 94 92.6 91.6 C87 90 80.6 88.4 75 84.6 C70.6 81.8 66 78 62 77.4 "
                 "L58 78.6 C52 76.4 47 74 42.6 73.4 C38 73 34 71 32 66 C33 58 40 50 47 48 Z", c)
    holes = (path("M41.4 61.4 C41.6 57.4 45.6 54.6 49.2 54.4 C50.4 58 49 63.4 46.4 65.6 C43.8 65.8 41.6 64 41.4 61.4 Z", light) +
             path("M58.2 54 C59.6 56.6 59.4 61 58.4 64.8 C56.6 64.4 56 62.8 56.2 61.4 Z", light) +
             path("M67.2 53.4 C73 53.8 79.6 62.6 81.4 70 C77 69.8 70.4 68.4 67 66.4 C68 62 66 58 67.2 53.4 Z", light) +
             path("M59.8 69.8 C62.6 69 65 70 66.2 71.6 C63.8 72.2 61.2 71.6 59.8 69.8 Z", light) +
             path("M68.8 72.8 C71 71 74 72.4 74.8 74.4 C72.6 74.8 70.2 74.2 68.8 72.8 Z", light) +
             path("M91.6 76 C95 77.6 97 82 96.4 85.4 C93.4 84 91.4 80 91.6 76 Z", light))
    jaw = path("M33 70 C34 79 37 87 41 92 C46 97 54 96.4 60 100.6 C66 106 69 114 74 118.6 C77.6 121 83 119 85.2 115.6 C83 110 78 102 73 96.6 "
               "C70.6 91 67.6 85 63.6 78 L57.6 76 C59.6 82 63.4 89 66.6 95.6 C60 95 55 89 51.6 84.4 C48.6 80.4 44 76 42 73 Z", c)
    gap = path("M42 73 C47 73.6 52 75.6 56 76.4 C60 82 63.4 89.6 66.4 95.8 C60.4 94.4 55.4 88.4 52 84 C48.8 80 44 76.4 42 73 Z", light)
    slot = path("M40.6 81.6 C42.4 83 43.2 85.4 42.6 87.4 C41.2 86 40.4 84 40.6 81.6 Z", light)
    teeth = path(_teeth((64.4, 77.4), (97, 92.4), 17, 4.4), c) + path(_teeth((73, 96.6), (84.6, 114.6), 11, 3.3, up=True), c)
    return spines + neck + ribs + shoulder + jaw + gap + slot + skull + holes + teeth


@nc("Acrocanthosaurus")
def acrocanthosaurus(k):
    k.face = "#ffffff"
    k.add(rect(0, 0, 300, 125, LEAF))
    # a pale ammonite spiral behind the skull
    k.add(path("M0 0 L36 0 C14 16 0 44 0 74 Z", PALE), path("M62 0 L78 0 C38 10 12 44 12 84 C12 100 17 114 25 125 L15 125 C6 112 3 96 3 82 C4 42 28 12 62 0 Z", PALE),
          circle(63, 78, 45, PALE), path("M150 0 L300 0 L300 44 L214 44 C204 24 180 8 150 0 Z", PALE, opacity=.55),
          path("M196 0 L226 0 C240 12 250 28 254 44 L238 44 C232 26 216 10 196 0 Z", LEAF, opacity=.8))
    k.add(rect(107, 36, 200, 87, "#ffffff", rx=5))
    k.add(text(154, 14.5, "NORTH CAROLINA", 9.4, BLUE, "400", SERIF, ls=5.6, fit=181),
          lab(90, 29, "Museum", 14.5, BLUE, 55, weight="900"), lab(125.5, 29, "of", 14, BLUE, 11, SERIF, "400", style="italic"),
          lab(188.5, 29, "Natural Sciences", 14.5, BLUE, 109, weight="900"))
    k.add(acro_skeleton())
    k.add(rect(0, 122, 300, 28, "#0b70bd"), lab(150, 145, "NORTH CAROLINA", 25, "#ffffff", 276, weight="900"))
    serial(k, k.number(4), 117, 262, y=41, h=76, s=7, fill="#111111", inner=None)
    stack(k, "AC", x=282, y=41, w=15, h=34, s=4.8, gap=8, fill="#111111")
