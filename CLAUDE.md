# platefind-api

Go (Gin + GORM) REST API serving PlateFind's US, Canadian and Mexican plate
catalog, with each plate's SVG artwork, plus `POST /sync` for signed-in
players. See `readme.md` for endpoints, schema and deployment.

## Commands

| Task | Command |
| --- | --- |
| Run locally | `docker compose up --build` (or `go run .` with the `DB_*` variables) |
| Go tests | `go test ./...` |
| Regenerate all plate art and generated migrations | `python3 scripts/build_plate_svgs.py` (stdlib only, under a second) |
| Compare drawings with reference images | `python3 scripts/drawn/compare.py <roster.json> <imgdir> <out.html> "<State>" [first] [count]` |
| Check one state before a PR | `python3 scripts/drawn/check_state.py . "<State>"` |

## Creating or redrawing plates

Use the `draw-specialty-plates` skill (`.claude/skills/draw-specialty-plates/SKILL.md`)
for any work that adds plates or changes their art. It is the one procedure:
roster, CSV rows, reference images, drawing, checks, new migration, progress
list and PR. Progress by state is the table under "Specialty plate
progress" in `readme.md`; per-state data sources are in `scripts/drawn/README.md`.

The goal is every specialty plate each state offers (county plates excluded),
not a top 20, and there is no ranking to research. Every plate's description
says what the plate looks like and what it supports, and `info_url` links the
organization's official page; the skill's "Description standard" has the rules.

The rules that break production if missed:

- Never rename or delete a plate row. Production matches on
  (state, country, design_name) and players' progress is keyed to those rows.
- Never edit generated files (`plate-svgs/**`, the generated migrations); edit
  the CSVs or the Python and regenerate.
- Never edit a migration already on `main`. Each batch is a new numbered file;
  two files share 009, and 010 added `info_url`, so check the folder for
  the highest number rather than counting files.
- Never trace logos or trademarks; use lettering in the right colours or a
  generic shape.

## Data changes and deploys

Plate data reaches production only when the owner runs the new migration with
`psql -d platefind_db -f migrations/0NN_*.sql`; put that line in the PR. Merging
to `main` rebuilds and redeploys the Go image, which plate-only PRs don't need.
