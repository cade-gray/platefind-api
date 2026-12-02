"""Side-by-side sheets of reference photos and drawn plates, for checking
drawings by eye. Not part of the build.

    python3 scripts/drawn/compare.py <roster.json> <imgdir> <out-prefix> <state> [first] [count]

roster.json is a list of {"design": ...} in the same order as the numbered
reference images <imgdir>/000.jpg ...
"""
import html
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.dirname(HERE)]
import build_plate_svgs as B  # noqa: E402
import specialty_plates as SP  # noqa: E402

roster, imgdir, out, state = sys.argv[1:5]
first = int(sys.argv[5]) if len(sys.argv) > 5 else 0
count = int(sys.argv[6]) if len(sys.argv) > 6 else 12
rows = json.load(open(roster))[first:first + count]
cells = []
for i, r in enumerate(rows, start=first):
    spec = SP.drawn_spec(state, r["design"])
    svg = B.build(spec) if spec else "<div style='color:red'>not drawn</div>"
    cells.append(f'<div class=row><div class=p><img src="file://{imgdir}/{i:03d}.jpg"></div>'
                 f'<div class=p>{svg}</div><b>{i} · {html.escape(r["design"])}</b></div>')
open(out, "w").write('''<!doctype html><meta charset=utf-8><style>body{margin:0;padding:8px;background:#fff;font:600 13px sans-serif}
.g{display:grid;grid-template-columns:repeat(2,604px);gap:6px 14px}.row{display:grid;grid-template-columns:300px 300px;gap:4px}
.p{width:300px;height:150px;overflow:hidden}.p img{width:300px;height:150px;object-fit:cover}b{grid-column:1/3}</style>
<div class=g>''' + "".join(cells) + "</div>")
