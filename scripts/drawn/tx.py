"""Texas: the shared frame, TEXAS header lettering, corner marks and number
dies. The plates themselves are in the other tx_ modules, drawn by eye
  state sponsored    tx_causes, tx_service, tx_wild, tx_campus, tx_campus2
  qualifying         tx_trades (jobs, groups), tx_military (medals, units, veterans)
  My Plates designs  tx_myplates, tx_college, tx_groups (Greek letters), tx_teams
from the plate images on myplates.com, the state's plate vendor."""

import dies
from kit import SANS, drawn, g, path, poly, rect, star
from ky import blob, clip, lab, pen, small_caps  # noqa: F401  (shared drawing helpers, re-exported)

TX = "Texas"
INK = "#1b1a1c"
WHITE = "#ffffff"
SILVER = "#dbe2ea"
BLUE = "#0a4d96"
RED = "#c8202c"

SHAPE = ("M27.7 0.0 L50.6 0.0 L50.6 17.1 L52.8 18.6 L55.2 18.7 L55.3 18.0 L56.8 20.1 L62.2 21.5 L65.0 20.6 L66.1 23.0 L68.5 22.1 L70.1 23.6 L71.9 22.7 L72.5 24."
         "5 L74.1 22.4 L75.2 23.5 L76.6 22.9 L78.3 24.7 L80.0 23.4 L84.1 22.6 L86.5 23.1 L87.0 22.3 L93.3 26.0 L96.0 26.0 L96.0 39.7 L97.7 41.6 L97.5 43.1 L100."
         "0 48.2 L98.3 52.5 L98.6 56.6 L96.9 59.0 L97.6 60.0 L90.8 62.8 L92.6 61.4 L90.5 61.2 L90.6 59.1 L89.1 59.9 L88.6 61.1 L89.5 63.3 L87.5 65.0 L90.8 63.1 "
         "L85.8 67.2 L78.5 71.1 L73.5 75.6 L70.6 82.3 L72.3 91.7 L70.7 87.5 L70.7 80.5 L72.9 75.6 L77.9 71.2 L75.9 72.0 L75.2 71.2 L74.0 73.7 L72.3 73.6 L71.8 7"
         "4.1 L73.3 74.4 L72.1 76.3 L69.7 75.8 L71.5 77.5 L70.3 80.8 L68.6 81.2 L70.3 81.3 L70.1 87.0 L72.4 92.8 L70.6 93.8 L68.5 92.2 L64.4 91.9 L57.6 88.9 L54"
         ".8 83.4 L54.3 78.6 L51.6 76.6 L51.1 75.0 L48.4 72.3 L44.6 63.8 L41.1 61.4 L39.9 59.3 L33.1 58.3 L32.4 59.3 L30.3 59.5 L28.6 64.2 L26.9 66.1 L25.6 66.2"
         " L16.3 60.4 L13.1 51.9 L9.5 49.7 L0.1 40.8 L0.2 39.6 L27.3 39.6 L27.7 0.0 Z")

# TEXAS in the header faces the plates use, each letter by letter in its own box: (width, height, path)
HEADS = {
    "gothic": (140, 25, "M0 0H25.4V7H17V25H8.4V7H0Z M28 0H52.4V6H37V8.8H51V14.4H37V18.6H53.6V25H28Z M58 0H68L71 6.4 75.4 0H84.4L76.2 11.8 83.6 25H73L69.8 17.4 64.8 25H55.4L64.8 12Z "
               "M94 0H103.8L112.6 25H103L101.5 20.6H93L91.4 25H84.8Z M94.8 15.2H99.8L97.4 7.8Z "
               "M138.6 8L131 8.6C130.6 6.4 129 5.4 126.6 5.4C124.4 5.4 123.4 6.2 123.4 7.3C123.4 8.4 124.4 8.9 127.4 9.6C135.4 11.2 140 13 140 17.6C140 22.8 135.4 25.3 127.6 25.3"
               "C119 25.3 115.2 22 114.8 16.8L122.6 16.2C122.9 18.9 124.4 20.2 127.6 20.2C130.2 20.2 131.8 19.2 131.8 17.8C131.8 16.4 130.8 15.8 127 15C119.6 13.6 115.8 11.6 115.8 7.6"
               "C115.8 2.8 120 -.3 127 -.3C134.4 -.3 138 2.4 138.6 8Z"),
    "square": (132, 17, "M0 0H20.4V4.4H13V17H7V4.4H0Z M27.4 0H47V4.2H33.4V6.8H45.8V10H33.4V12.8H47.4V17H27.4Z M53 0H60.6L65.6 5.6 70 0H77.4L69.4 8.4 77 17H69.4L65 11.6 60.2 17H52.4L61 8.4Z "
               "M90.6 0H98.6L108.6 17H101.6L99.8 13.6H89.2L87.4 17H80.8Z M91.4 9.6H97.6L94.6 4.2Z "
               "M132 0V4.2H118V6.6H127.4C131 6.6 132 8 132 10V13.4C132 16 131 17 128 17H112V12.8H126V10.2H116C113 10.2 112 9 112 6.8V3.6C112 1 113.4 0 116 0Z"),
    "slab": (124, 20, "M0 0H20V9H14.6V6.4H13V15.6H16V20H4.4V15.6H7V6.4H5.4V9H0Z M25.6 0H45.4V8H40V5H34.6V7.6H39.6V12.4H34.6V15.2H40V12H45.4V20H25.6V15.6H28V4.4H25.6Z "
             "M49 0H62V4.4H60.6L63.6 7.6 66.6 4.4H65V0H77V4.4H74.4L68 10.2 74.6 15.6H77.6V20H64V15.6H65.6L62 12.4 58.4 15.6H60V20H48.6V15.6H51.4L58 9.8 51.6 4.4H49Z "
             "M84.6 0H97.6L104.4 15.6H107V20H95V15.6H97L96.2 13.4H89.6L89 15.6H91V20H80.6V15.6H83L88 4.4H84.6Z M91 9.6H95L93 4.8Z "
             "M123 0V7H118.4C117.6 5 116.4 4.4 114.8 4.4C113.4 4.4 112.8 5 112.8 5.8C112.8 7 114.4 7.2 117 8C121.6 9.4 124 11 124 14C124 18 121 20.3 116.8 20.3C115 20.3 113.4 19.8 112.4 19"
             "L112 20H108V12.8H112.6C113.4 15 114.8 16 116.4 16C117.8 16 118.6 15.4 118.6 14.4C118.6 13.2 117 12.8 114.4 12C110 10.6 107.6 9 107.6 5.8C107.6 2 110.6 -.3 114.4 -.3"
             "C116 -.3 117.6 .2 118.6 1L119 0Z"),
    "western": (134, 17, "M0 0H22V6.4H18.4V4H13.6V13.2H16.8V17H5.2V13.2H8.4V4H3.6V6.4H0Z M28 0H49V6H45.4V3.9H35.8V6.7H43.4V10.3H35.8V13.1H46V10.8H49.6V17H28V13.2H30.6V3.8H28Z "
                "M55 0H65.4V3.6H63.6L67.4 6.6 71.2 3.6H69.4V0H79.4V3.6H76.6L70.6 8.4 77 13.4H79.8V17H69V13.4H70.8L66.8 10.3 62.8 13.4H64.6V17H54.2V13.4H57L63.4 8.3 57.4 3.6H55Z "
                "M89 0H101.8L107.6 13.4H110.2V17H99.4V13.4H101.8L100.8 11H91.4L90.4 13.4H92.8V17H82V13.4H84.8L90.2 3.6H89Z M93.2 7.6H99.2L97.2 3.2H95.6Z "
                "M134 0V5.8H130.4V3.9H119.4V6.7H130C133 6.7 134 8 134 10V13.6C134 16 132.6 17 130 17H113.4V11.2H117V13.1H129V10.3H118.4C115.4 10.3 114 9.2 114 7V3.4C114 1.2 115.4 0 118 0Z"),
}
# where the state's own plates print TEXAS, the corner star and a six-character number
HEAD = (80.5, 14.5, 220, 39.5)
STAR = (254.5, 15, 288.5, 45.5)


def tx(design):
    return drawn(TX, design)


def frame(k, fill=None, face=SILVER, box=(8, 7.5, 292, 142.5), r=8, rim="#bfcad2"):
    """The embossed silver sheet with its raised rim; `fill` paints the panel inside it."""
    k.face = face
    k.add(rect(3.4, 3.4, 293.2, 143.2, "none", 9, stroke=rim, sw=2.6), rect(5.6, 5.6, 288.8, 138.8, "none", 7.6, stroke=WHITE, sw=1, opacity=.8))
    if fill:
        k.add(rect(box[0], box[1], round(box[2] - box[0], 2), round(box[3] - box[1], 2), fill, r))


def inside(k, body, box=(8, 7.5, 292, 142.5), r=8):
    """Art clipped to the panel, for pictures that run to its edge."""
    x0, y0, x1, y1 = box
    return clip(k, f"M{x0 + r} {y0}H{x1 - r}Q{x1} {y0} {x1} {y0 + r}V{y1 - r}Q{x1} {y1} {x1 - r} {y1}H{x0 + r}Q{x0} {y1} {x0} {y1 - r}V{y0 + r}Q{x0} {y0} {x0 + r} {y0}Z", body)


def head(box=HEAD, fill=INK, style="gothic", **kw):
    """TEXAS filling box = (x0, y0, x1, y1)."""
    w, h, d = HEADS[style]
    x0, y0, x1, y1 = box
    return g(path(d, fill, **kw).replace("<path", "<path fill-rule=\"evenodd\"", 1), x0, y0, round((x1 - x0) / w, 4), round((y1 - y0) / h, 4))


def lone_star(box=STAR, dark=INK, light=WHITE):
    """The black and white faceted star of the military plates."""
    import math
    x0, y0, x1, y1 = box
    r = (x1 - x0) / 2 / math.cos(math.radians(18))
    cx, cy, o = (x0 + x1) / 2, y0 + r, ""
    for i in range(5):
        a = math.radians(-90 + 72 * i)
        tip = (round(cx + r * math.cos(a), 2), round(cy + r * math.sin(a), 2))
        for sg, c in ((-1, light), (1, dark)):
            b = a + sg * math.radians(36)
            o += poly([(round(cx, 2), round(cy, 2)), tip, (round(cx + r * .39 * math.cos(b), 2), round(cy + r * .39 * math.sin(b), 2))], c)
    return o + star(round(cx, 2), round(cy, 2), round(r, 2), "none", .39, stroke=dark, sw=.9)


def state(x, y, w, fill, **kw):
    """Texas in one colour, w wide from (x, y)."""
    s = round(w / 100, 4)
    return g(path(SHAPE, fill, **kw), x, y, s)


def flag_map(k, x=253, y=12, w=31, edge="#0d3f7c", blue="#0f56a4", red="#c6222c"):
    """Texas filled with its flag: the corner mark of most state sponsored plates."""
    s = w / 100
    body = rect(-2, -2, 104, 98, WHITE) + rect(-2, -2, 56.6, 98, blue) + rect(54.6, 55.4, 48, 42, red) + star(39, 47, 9.6, WHITE)
    return g(clip(k, SHAPE, body) + path(SHAPE, "none", stroke=edge, sw=2.4, join="round"), x, y, round(s, 4))


def serial(k, n=6):
    """Sample numbers in the vendor's pattern: two letters, a digit, a letter, then digits. Never a word."""
    c, d = dies.letters(k.slug, 3), k.number(6)
    return (c[:2] + d[0] + c[2] + d[1:])[:n]


def num(k, n=6, cx=184.4, y=51, fill="#101012", chars=None, h=58.5, pitch=31.4, sw=7.6, **kw):
    """The plate number, centred on cx in the state's tall dies."""
    c = chars or serial(k, n)
    w = pitch * len(c)
    k.top.insert(0, dies.fit(c, cx - w / 2 + 4.2, cx + w / 2 - 4.2, y, h, sw, fill, .72, **kw))


def line_of(body, x0, x1, base, cap, fill=RED, family="'Arial Black',Arial,sans-serif", weight="900", **kw):
    """Lettering that fills x0..x1 with capitals `cap` tall."""
    return lab(round((x0 + x1) / 2, 2), base, body, round(cap / .716, 2), fill, round(x1 - x0, 2), family, weight, **kw)


NARROW = "'Helvetica Neue Condensed','Arial Narrow'," + SANS


# the lettering the bottom lines use: (family, weight, capital height as a share of the font size)
FACE = {
    "black": ("'Arial Black',Arial,sans-serif", "900", .716), "sans": ("Arial,Helvetica,sans-serif", "700", .716), "light": ("Arial,Helvetica,sans-serif", "400", .716),
    "narrow": (NARROW, "700", .716), "thin": (NARROW, "400", .716), "serif": ("'Times New Roman',Times,serif", "700", .662), "roman": ("'Times New Roman',Times,serif", "400", .662),
    "georgia": ("Georgia,'Times New Roman',serif", "700", .692), "copper": ("Copperplate,'Copperplate Gothic Light',Georgia,serif", "400", .7), "slab": ("Rockwell,'Courier New',Georgia,serif", "700", .69),
    "hand": ("'Comic Sans MS','Chalkboard SE',cursive", "700", .73), "script": ("'Snell Roundhand','Brush Script MT',cursive", "700", .7), "impact": ("Impact,'Arial Narrow Bold',sans-serif", "400", .79),
}


def words(body, x0, x1, base, cap, fill=RED, face="black", **kw):
    """One line of lettering in a FACE, x0 to x1 wide with capitals `cap` tall."""
    fam, wt, ratio = FACE[face]
    return lab(round((x0 + x1) / 2, 2), base, body, round(cap / ratio, 2), fill, round(x1 - x0, 2), fam, kw.pop("weight", wt), **kw)


def panel(k, x1, fill, body="", y0=7.6, y1=142.4, x0=7.6, r=10):
    """The picture panel at the plate's left edge, its outer corners rounded."""
    d = f"M{x0 + r} {y0}H{x1}V{y1}H{x0 + r}Q{x0} {y1} {x0} {y1 - r}V{y0 + r}Q{x0} {y0} {x0 + r} {y0}Z"
    k.add(clip(k, d, rect(0, 0, 300, 150, fill) + body))


def band(k, fill, y0=125, y1=142.4, x0=7.6, x1=292.4, r=8, top=False):
    """A colour band along the bottom of the sheet."""
    k.add(path(f"M{x0} {y0}H{x1}V{y1 - r}Q{x1} {y1} {x1 - r} {y1}H{x0 + r}Q{x0} {y1} {x0} {y1 - r}Z", fill))


def card(design, title=(82, 13.5, 219, 39.5), ink=INK, corner=(255, 13.5), tag=None, n=5, cx=193.9, number="#101012", y=51):
    """The usual state sponsored layout round a picture: TEXAS, the flag map, the
    number and a bottom line (a words() tuple, or several). The decorated function
    draws the picture first."""
    def wrap(art):
        def paint(k):
            frame(k)
            art(k)
            if title:
                k.add(head(title, ink))
            if callable(corner):
                k.add(corner(k))
            elif corner:
                k.add(flag_map(k, corner[0], corner[1], corner[2] if len(corner) > 2 else 29))
            num(k, n, cx, y, number)
            for t in (tag if tag and isinstance(tag[0], tuple) else (tag,) if tag else ()):
                k.over(words(*t[:-1], **t[-1]) if isinstance(t[-1], dict) else words(*t))
        return tx(design)(paint)
    return wrap
