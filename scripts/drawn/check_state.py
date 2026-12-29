"""Pre-PR check for one state's specialty plates. Not part of the build.

    python3 scripts/drawn/check_state.py . "<State>"

Lists each row of the state or province in us-specialty-plates-imp.csv,
ca-specialty-plates-imp.csv or mx-specialty-plates-imp.csv (for a territory or other US issuer, also its
standard plate in us-other-issuers-imp.csv) with its stack_order, rank and the
serial its drawing prints (scan those for words), and reports rows that are
still theme-composed stand-ins, gaps or repeats in stack_order, ranks below 2,
duplicate names, empty description or reasoning, and descriptions that miss the
skill's description standard (rank or source talk, no info_url).
"""
import csv, os, re, sys
repo, state = sys.argv[1], sys.argv[2]
sys.path[:0] = [os.path.join(repo, "scripts")]
import specialty_plates as SP
rows = [r for name in ("us-specialty-plates-imp.csv", "ca-specialty-plates-imp.csv", "mx-specialty-plates-imp.csv")
        for r in csv.DictReader(open(os.path.join(repo, name), newline="", encoding="utf-8")) if r["state"] == state]
orders = [int(r["stack_order"]) for r in rows]
problems = []
standard = [dict(r, stack_order="1", popularity_rank="") for r in csv.DictReader(open(os.path.join(repo, "us-other-issuers-imp.csv"), newline="", encoding="utf-8")) if r["state"] == state]
if sorted(orders) != list(range(2, 2 + len(rows))):
    problems.append(f"stack_order is not 2..{1 + len(rows)} without gaps or repeats: {sorted(orders)}")
rows = standard + rows
if not rows:
    problems.append(f"no rows for {state!r}")
names = [r["design_name"] for r in rows]
if len(set(names)) != len(names):
    problems.append("duplicate design_name")
for r in rows:
    if r["popularity_rank"] and int(r["popularity_rank"]) < 2:
        problems.append(f"rank below 2: {r['design_name']}")
    if not r["design_description"].strip() or not r["design_reasoning"].strip():
        problems.append(f"empty description or reasoning: {r['design_name']}")
    d = r["design_description"]
    # quoted plate text and the plate's own name can carry a company number ("Fire Company #1")
    bare = re.sub(r'"[^"]*"', "", d).replace(r["design_name"], "")
    if re.search(r"#\d|\brank(ed|ing|s)?\b|publishes no|specialty plate|Source:", bare, re.I):
        problems.append(f"description talks about rank or source (move it to design_reasoning): {r['design_name']}")
    if len(d) < 80:
        problems.append(f"description too short to say the design and what it supports: {r['design_name']}")
    if not r.get("info_url", "").startswith("https://"):
        problems.append(f"no https info_url: {r['design_name']}")
    spec = SP.drawn_spec(state, r["design_name"])
    if not spec:
        problems.append(f"not drawn (stand-in): {r['design_name']}")
        continue
    serials = re.findall(r">([A-Z0-9 \-]{3,9})</text>", spec["over"])
    print(f"{r['stack_order']:>3}  {r['popularity_rank'] or '-':>3}  {' / '.join(serials):<14} {r['design_name']}")
print(f"\n{len(rows)} rows for {state}")
print("\n".join("PROBLEM: " + p for p in problems) or "no problems found")
