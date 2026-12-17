"""Tennessee organisation plates added in Dec 2026 (Fraternal Order of Police
associate members, Sigma Gamma Rho, Tennessee Dachshund Rescue and the Police
Benevolent Association), drawn against the Department of Revenue's plate
gallery. The other organisation plates are in `tn.py`. Seals and crests are
generic shapes; no emblem is traced."""

from kit import (BRUSH, CONDENSED, OLDSERIF, SANS, SERIF, circle, decals, ellipse, mountains, path, pine, rect, star,
                 text)
from tn import tn

INK = "#141414"
GREY = "#9aa3ad"


@tn("Fraternal Order of Police - Associate Member")
def fop_associate(k):
    k.face = "#f6f7fa"
    k.add(decals(GREY, bl=True, tr=False))
    k.head("TENNESSEE", 32, 30, "#2a3a8a", OLDSERIF, "400", 0.2, x=146)
    k.add(rect(250, 10, 32, 22, "none", rx=3, stroke=INK, sw=1.2), text(266, 27, "12", 16, INK, "500", SANS))
    k.add(ellipse(46, 76, 36, 28, "#2a3a8a"), ellipse(46, 76, 32, 24, "#ffffff"), ellipse(46, 76, 24, 17, "#c8ccd8"),
          star(46, 76, 12, "#2a3a8a"), star(46, 76, 5, "#ffffff"))
    k.serial(214, 104, 58, INK, chars="0000", stack="AM", sx=.7)
    k.tag("Associate Member", 126, 13, "#d8202a", SANS, "600", 0.4, x=158)
    k.tag("Fraternal Order of Police", 142, 14, "#2a3a8a", SANS, "600", 0.4, x=158)


@tn("Sigma Gamma Rho")
def sigma_gamma_rho(k):
    k.face = k.lin([(0, "#f6b62a"), (.45, "#f8d070"), (.75, "#fbeccc"), (1, "#ffffff")], 0, 0, 1, 0)
    k.add(decals("#b0a070", bl=True))
    k.head("TENNESSEE", 32, 30, "#2a4ab0", SANS, "400", 0.2)
    k.add(text(20, 66, "Σ", 18, "#2a4ab0", "700", SERIF), text(24, 86, "Γ", 18, "#2a4ab0", "700", SERIF),
          text(28, 106, "Ρ", 18, "#2a4ab0", "700", SERIF),
          path("M44 52 L84 52 L84 80 C84 94 64 104 64 104 C64 104 44 94 44 80 Z", "#ffffff", stroke="#7a7a7a", sw=1.4),
          path("M44 64 L84 64", "none", stroke="#2a4ab0", sw=2), text(64, 84, "ΣΓΡ", 10, "#2a4ab0", "700", SERIF),
          ellipse(64, 46, 6, 5, "#f2b830"))
    k.serial(190, 98, 44, "#2a4ab0", chars="00000", sx=.7)
    k.tag("SIGMA GAMMA RHO", 128, 15, "#2a4ab0", SANS, "500", 0.4, x=150)
    k.tag("Greater Service, Greater Progress", 141, 8, "#2a4ab0", SANS, "500", 0.2, x=150)


@tn("Tennessee Dachshund Rescue")
def dachshund_rescue(k):
    k.face = k.lin([(0, "#6ab8c8"), (.6, "#3a98ac"), (1, "#1f6a7a")])
    k.add(mountains(70, "#4aa0b4", [(40, 20), (120, 14), (200, 24), (280, 12)], .7))
    for i in range(14):
        k.add(pine(12 + i * 21, 112 - (i % 3) * 4, 30 + (i % 4) * 6, "#2a6a7a", .7))
    k.add(rect(0, 108, 300, 42, "#1a5a6a"))
    k.add(path("M44 84 C40 76 46 66 56 66 L240 70 C256 70 264 78 262 88 C260 96 250 100 238 100 L70 100 "
               "C56 100 46 94 44 84 Z", "#7a4a2a"),
          path("M40 66 C32 56 32 46 42 42 C52 40 60 46 62 56 L58 72 Z", "#7a4a2a"),
          path("M34 46 C26 42 20 50 24 58 C28 62 34 60 34 54 Z", "#5a3018"),
          ellipse(28, 64, 8, 5, "#5a3018"), circle(44, 50, 1.8, INK),
          path("M52 66 C56 74 60 76 64 72", "none", stroke="#f07a2a", sw=4),
          rect(60, 96, 9, 18, "#7a4a2a"), rect(80, 96, 9, 18, "#7a4a2a"), rect(222, 94, 9, 18, "#7a4a2a"),
          rect(240, 92, 9, 18, "#7a4a2a"), path("M260 80 C272 74 280 76 286 70", "none", stroke="#7a4a2a", sw=4),
          circle(100, 110, 6, "#c8e83a"), decals("#8ac8d4", bl=True))
    k.head("Tennessee", 38, 38, "#2a2a2a", BRUSH, "700", 0, "italic", x=170)
    k.tag("TENNESSEE DACHSHUND RESCUE", 130, 13, "#6ad8b8", SANS, "900", 0.2, x=150, fit=196)
    k.tag("www.tndachshundrescue.com", 143, 9, "#ffffff", SANS, "700", 0.2, x=160)


@tn("Tennessee Police Benevolent Association")
def pba(k):
    k.face = "#f6f7fa"
    k.add(decals(GREY, bl=True, tr=False))
    k.head("TENNESSEE", 30, 28, "#1f2f8a", OLDSERIF, "700", 0.2)
    k.add(text(150, 42, "“The Voice of Law Enforcement Officers”", 8.5, "#d8202a", "700", SERIF, style="italic"))
    k.add(path("M14 56 L76 56 L76 84 C76 98 60 108 45 112 C30 108 14 98 14 84 Z", "#1f2f8a", stroke="#d8202a", sw=3),
          text(45, 64, "POLICE BENEVOLENT ASSN", 4, "#ffffff", "700", SANS),
          text(45, 96, "PBA", 20, "#ffffff", "700", OLDSERIF))
    k.serial(206, 106, 58, INK, chars="0000", stack="PA", sx=.7)
    k.tag("POLICE BENEVOLENT ASSOCIATION, INC", 139, 13, "#d8202a", CONDENSED, "700", 0.2, x=166, fit=178)
