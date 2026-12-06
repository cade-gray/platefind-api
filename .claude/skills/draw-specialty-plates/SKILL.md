---
name: draw-specialty-plates
description: Add or redraw a US state's specialty license plates in platefind-api (roster, CSV rows, reference images, hand-drawn SVG, compare sheet, new migration, PR). Use for any "draw/add/redo <State> plates" request.
---

# Draw a state's specialty plates

This is the one procedure for creating plates in platefind-api. Follow it in
order. Read two things first: the state-by-state checklist under
"Specialty plate progress" in `readme.md` (which states are done), and
`scripts/drawn/README.md` (where earlier sessions found data and images, and
which sites block automated downloads).

The goal for each state: its stack holds its **20 most common specialty
plates**, each **drawn by hand against an official reference image**. Work one
or two states per PR, unless the owner asks for more (Florida has all 150 by
request) or asks to fold states into a PR that is still open.

## Hard rules

- **Never rename or delete an existing row.** Production matches rows on
  (state, country, design_name), and players' found-plate progress is keyed to
  those rows. Add new rows and redraw existing ones. If an official name
  differs from an existing row (a typo, "(NFL)" suffix), draw it under the
  existing row's name.
- **Never edit generated files by hand**: `migrations/0*.sql` written by the
  generator, `plate-svgs/*.svg`, `plate-svgs/specialty/*.svg`,
  `plate-svgs/preview.html`. Change the CSV or the Python and regenerate.
- **Never edit or regenerate a migration that is already on `main`.** Each batch
  gets a new file. The number is the next one after the highest prefix in
  `migrations/` (two files share 009: `009_user_sync.sql` and
  `009_florida_rest_art.sql`, so the next is 010).
- **Never trace logos or trademarks.** Team, school, agency and charity marks
  become plain lettering in their colours or a generic shape (a generic gator,
  a shield, a seal ring, Greek letters on a plain shield). Real people become
  anonymous figures.
- **Respect site blocks.** If a server refuses automated downloads (403,
  Cloudflare), don't work around it. Use another official source, or open the
  page in a real browser (Claude in Chrome) and take screenshots.
- **Never invent a rank or count.** No published ranking means
  `popularity_rank` stays empty.
- Leave out standard-issue plates (they are in `us-license-plates-imp.csv`),
  disability plates, and fleet, dealer or government plates.

## 1. Roster

Pick the top 20 specialty plates:

- Rank by the state's own numbers: active registrations or sales from the DMV,
  revenue department or a state dashboard. Fall back to news reports that cite
  the state. Use the newest data and note its date and source.
- With no published ranking, take the plates the state names as most popular
  and leave them unranked.
- Start from the state's existing rows (`grep '^<State>,' us-specialty-plates-imp.csv`).
  Keep every one of them; redraw them and add new ones up to 20.

## 2. CSV rows in `us-specialty-plates-imp.csv`

Columns: `state,country,design_name,design_description,design_reasoning,stack_order,popularity_rank`.

| Field | Rule |
| --- | --- |
| `state` | Full name, matching `us-license-plates-imp.csv` (`North Carolina`). |
| `country` | `United States`. |
| `design_name` | The state's official plate name. Unique within the state. Existing names never change. |
| `design_description` | What is on the plate, then its rank and count, e.g. `Alabama's #1 specialty plate, #2 counting the standard plate (1,133,892 registered in FY2025).` |
| `design_reasoning` | `Source: <who published the numbers>, <period or as-of date>, as reported by <outlet> (<date>).` plus anything left out and why, and `Image: <official gallery or brochure>`. |
| `stack_order` | 2, 3, 4, ... with no gaps or repeats (1 is the standard plate). Ranked plates first in rank order, unranked after. |
| `popularity_rank` | Counts the standard plate as #1, so the top specialty plate is 2. Empty when unranked. |

Keep the state's rows together, in `stack_order`. The file is UTF-8; quote
fields that contain commas.

## 3. Reference images

- One official gallery, brochure PDF or plate pages per state; avoid
  per-plate searching. Image search, collector sites and Wikipedia/Commons
  (standard and vintage plates only) have not worked.
- Save them in a scratch folder outside the repo, numbered in roster order
  (`000.jpg`, `001.jpg`, ...), next to a `roster.json`:
  `[{"design": "<design_name exactly as in the CSV>"}, ...]`.
- From a PDF, crop each plate by its caption (PyMuPDF) at 300 dpi. From a
  browser, screenshot and crop to 600x300.
- Reference images are never committed.

## 4. Drawing

Each state has a module `scripts/drawn/<abbr>.py` (big states split by theme:
`fl.py`, `fl_college.py`, `fl_nature.py`, `fl_causes.py`). Copy the shape of an
existing one such as `va.py`:

```python
from kit import SANS, SERIF, circle, drawn, path, rect, text  # what you use
import shapes as sh

VA = "Virginia"

def va(design):
    return drawn(VA, design)

def frame(k, ...):          # the state's shared base: face colour, header, decal boxes
    k.face = "#f6f7fa"
    k.head("VIRGINIA", 33, 26, "#1f3a9a", ...)

@va("Virginia Tech")        # exactly the CSV design_name
def virginia_tech(k):
    frame(k)
    k.add(...)              # picture layers, back to front
    k.serial(180, 108, 64, "#1b2a6b", chars=k.number(3, 3), sx=.62)
    k.tag("GO HOKIES", 140, 14, "#861f41")
```

- A new module must be registered: add `import <abbr>  # noqa: F401  (registers <State>)`
  in `drawn_spec()` in `scripts/specialty_plates.py`. That is the only edit to
  `specialty_plates.py`; `OVERRIDES` there is unused.
- Kit API (`scripts/drawn/kit.py`): `k.face` (colour or `k.lin(...)` /
  `k.rad(...)` gradient), `k.head()` header, `k.add()` layers under the serial,
  `k.over()` layers above it, `k.serial()` the number, `k.tag()` the bottom
  line, `k.number(n, letters)` a stable sample serial. Primitives: `text`,
  `rect`, `circle`, `ellipse`, `path`, `poly`, `line`, `star`, `g` (place and
  scale), `hills`, `mountains`, `pine`, `decals`. Fonts: `SANS`, `CONDENSED`,
  `SERIF`, `OLDSERIF`, `SCRIPT`, `BRUSH`, `SLAB`, `BLOCK`.
- Reusable silhouettes are in `scripts/drawn/shapes.py` (bear, eagle head,
  dog, cat, barn, bee, trout, helmet ...). Each draws in its own local box
  noted on the function; place it with `g(sh.bear(), x, y, scale)`. Add a new
  silhouette there when a second plate could use it.
- The frame is 300x150. Gradient and clip ids come from `k.lin`/`k.rad`/`k.id`,
  which prefix the plate slug; never hand-write an id.
- Match the reference: background colours and gradient, header lettering (font
  style, colour, placement), the picture and its position, tagline, serial
  colour and layout, and the state's quirks (Tennessee's stacked letters,
  Florida's split serial and DECAL box, decal corners).

## 5. Check against the references

```sh
python3 scripts/drawn/compare.py <roster.json> <imgdir> <out.html> "<State>" [first] [count]
```

It writes reference and drawing side by side (12 per sheet by default; page
with `first`/`count`). Screenshot each sheet (Playwright Chromium, full page,
deviceScaleFactor 1) and look at it. Fix anything that doesn't read as the same
plate, then re-run. "not drawn" in red means the `@drawn` name doesn't match
the roster.

Then run the state check:

```sh
python3 scripts/drawn/check_state.py . "<State>"
```

It must print `no problems found` (or only stand-ins you are leaving on purpose
and will list in the PR). Read the serial column: `k.number()` hashes the slug
and has spelled slurs before (a Florida plate got FAG11). Replace any serial
that spells a word with a fixed `chars=`.

## 6. Regenerate

1. In `scripts/build_plate_svgs.py`, point `STACK_SQL_PATH` at the new
   migration (`migrations/0NN_<short_name>.sql`) and add a sentence for this
   batch at the top of `STACK_SQL_HEADER` (states, source, ranked or not),
   keeping the earlier batches' sentences. Fix the `psql` line in the header.
2. `python3 scripts/build_plate_svgs.py`. It fails on a design that drifted
   from the CSVs, a specialty state with no standard plate, or two plates
   sharing a slug; fix the cause, don't silence the check.
3. `git status`: expect the CSV, your module, the new migration,
   `plate-svgs/specialty/*` for the state, and `preview.html`. Four unrelated
   SVGs (Arizona In God We Trust, Virginia Wildflower, Florida Conserve
   Wildlife, Florida Save the Manatee) change in the last float digit on some
   machines; `git checkout` them.
4. `python3 -m pyflakes scripts/drawn/<abbr>.py` if pyflakes is available.

## 7. Progress list, branch and PR

- Tick the state under "Specialty plate progress" in `readme.md`: `[x]`, how
  many drawn, the migration number, ranked or unranked with the source and
  date, and what was left out. A state that is only partly drawn stays `[ ]`
  with a note.
- Add a line for the state under "What worked so far" in
  `scripts/drawn/README.md`: where the data and images came from, including
  what was blocked.
- Branch from an up-to-date `main`: the session's assigned branch if it has
  one, otherwise `feature/<state>-plate-art`. If an earlier plate PR is still
  open, the owner prefers adding the new state to it, in its one migration,
  over stacking PRs; ask if unsure.
- PR title: `Draw <State>'s top 20 specialty plates`. Body: what was added
  (a table of plates with rank and count, or grouped counts for big batches),
  sources and dates, what is unranked or left out and why, any renamed-on-paper
  rows mapped to existing names, and a Migration section with
  `psql -d platefind_db -f migrations/0NN_<name>.sql` (new file; earlier ones
  untouched). Then a Checks section (build regenerated cleanly, compare sheets
  reviewed, check_state clean).
- The owner runs the SQL after merging; the API needs no deploy for data.
