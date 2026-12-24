"""Shared pieces for team plates: a football helmet, a baseball, a basketball, a
swooping script line, a race-car bar. Team marks are never traced: a plate gets
the team's colours and its name or initials in plain lettering."""

from al_college import sm
from kit import SANS, circle, g, path
from lettering import lab

INK = "#1d1a1b"
WHITE = "#ffffff"
SCRIPTY = "'Brush Script MT','Segoe Script','Snell Roundhand',cursive"


def football_helmet(shell, mask="#b9bec6", edge=INK, stripe=None, decal="", shade=None):
    """A helmet in profile facing right, 72 wide and 56 tall from the top left.
    `decal` is drawn on the shell, centred on 0, 0 there; `stripe` runs over the crown."""
    s = "M5 38C-1 27 1 11 13 4.6C25 -1.6 43 -.6 51.6 9.6C55.4 14.4 56.8 20 56 25.4L43.6 26.6C39.6 28.6 38.4 32.4 39.4 37C41.4 42 41.6 47 37.8 50C31.6 54.4 22 53.4 16.6 48.4C12 46.4 7.6 43.4 5 38Z"
    out = path("M41 27L56 25.6L53 33L43 46L39 48Z", edge) + path(s, shell, stroke=edge, sw=1.5, join="round")
    if stripe:
        for c, w in stripe:
            out += path("M4.4 22C6 13 14 5.4 25 3.4C36 1.8 46.6 6 51.4 14.6", "none", stroke=c, sw=w)
    out += path("M6 36C9 42 15 45.6 21 46.6C27 48 33 47.4 38 44", "none", stroke=shade or edge, sw=1, opacity=.35)
    out += g(decal, 23, 24) + circle(29.6, 39, 3.2, edge) + circle(29.6, 39, 1.5, shell)
    bars = "M42 31L66 32C69 38 70 45 68.6 51.6M43 37.6L69 39M40 44.4L55 46.4L69.4 46M55 31.6C54 38 54 45 57 52L68.6 51.6M38 48L44 50L57 52"
    return out + path(bars, "none", stroke=edge, sw=3.6, cap="round", join="round") + path(bars, "none", stroke=mask, sw=2, cap="round", join="round")


def baseball(r=30, seam="#d8303a", edge=None, paper=WHITE):
    """A ball with its two seams, centred on 0, 0."""
    out = circle(0, 0, r, paper, stroke=edge or seam, sw=r * .06)
    a = path(f"M{-r * .62:.1f} {-r * .76:.1f}C{-r * .2:.1f} {-r * .3:.1f} {-r * .2:.1f} {r * .3:.1f} {-r * .62:.1f} {r * .76:.1f}", "none", stroke=seam, sw=r * .045)
    for i in range(7):
        t = -0.6 + i * .2
        x = -r * (.34 + .55 * t * t)
        a += path(f"M{x - r * .07:.1f} {r * t - r * .05:.1f}L{x:.1f} {r * t:.1f}L{x + r * .08:.1f} {r * t - r * .07:.1f}", "none", stroke=seam, sw=r * .035)
    return out + a + g(a, 0, 0, -1, 1)


def basketball(r=30, c="#f08a1e", seam=INK, sw=None):
    sw = sw or r * .06
    k = r * .72
    return (circle(0, 0, r, c, stroke=seam, sw=sw) + path(f"M{-r} 0H{r}M0 {-r}V{r}M{-k:.1f} {-k:.1f}C{-r * .25:.1f} {-r * .35:.1f} {-r * .25:.1f} {r * .35:.1f} {-k:.1f} {k:.1f}"
                                                         f"M{k:.1f} {-k:.1f}C{r * .25:.1f} {-r * .35:.1f} {r * .25:.1f} {r * .35:.1f} {k:.1f} {k:.1f}", "none", stroke=seam, sw=sw * .8))


def script(body, w, size, fill, edge=None, sw=2, tail=True, rotate=-7, family=SCRIPTY, weight="700"):
    """A team name in plain brush script over a swash, centred on 0, 0."""
    t = ""
    if tail:
        d = f"M{-w * .42:.1f} {size * .34:.1f}C{-w * .1:.1f} {size * .2:.1f} {w * .25:.1f} {size * .16:.1f} {w * .52:.1f} {size * .2:.1f}C{w * .2:.1f} {size * .28:.1f} {-w * .1:.1f} {size * .36:.1f} {-w * .42:.1f} {size * .34:.1f}Z"
        t = (path(d, edge, stroke=edge, sw=sw, join="round") if edge else "") + path(d, fill)
    out = (lab(0, 0, body, size, edge, w, family, weight, stroke=edge, sw=sw * 1.6) if edge else "") + lab(0, 0, body, size, fill, w, family, weight)
    return g(t + out, 0, 0, rotate=rotate)


def nascar_bars(x, y, w, h=16, first="#f2c21c"):
    """Slanted colour bars and the word NASCAR in plain italic capitals."""
    import ok_nascar
    return ok_nascar._bars(x, y, w, h, first)


def smooth(pts, fill, **kw):
    return path(sm(pts), fill, **kw)


def initials(body, size, fill, edge=None, sw=3, w=None, family=SANS, weight="900", style=None):
    return (lab(0, 0, body, size, edge, w, family, weight, style=style, stroke=edge, sw=sw) if edge else "") + lab(0, 0, body, size, fill, w, family, weight, style=style)
