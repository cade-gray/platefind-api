# platefind-api

A Go REST API that serves the US, Canadian and Mexican license plate catalog
behind **PlateFind** — each plate's state or province, design name, description, the reasoning behind the design, and the
SVG artwork for it. Built with Gin and GORM, backed by PostgreSQL, containerized
for deployment to a VPS.

## Features

- REST endpoints for the license plate catalog
- PostgreSQL integration via GORM
- Per-plate SVG artwork stored alongside the design metadata
- Dockerized for local and remote deployment
- Environment-based configuration
- CI/CD to GitHub Container Registry and a DigitalOcean VPS

## Endpoints

| Method | Path          | Description                     |
| ------ | ------------- | ------------------------------- |
| `GET`  | `/plates`     | List all plates                 |
| `GET`  | `/plates/:id` | Get a single plate by ID        |
| `GET`  | `/health`     | Liveness check (`{"status":"ok"}`) |
| `POST` | `/sync`       | Sync a signed-in player's trips and passport (bearer token) |

### Sync

Signing in happens at [login.cadegray.dev](https://github.com/cade-gray/login-site),
which hands PlateFind a bearer token from admin-site-api (the one-time code
flow in that repo's readme). This API keeps no accounts: it checks each token
with the auth API's `GET /me` (cached 5 minutes) and stores data under the
returned user `id`.

`POST /sync` takes the records changed on the device since its last sync and
the cursor it last got, and returns everything changed since then:

```json
{
  "cursor": 0,
  "trips": [{ "id": "uuid", "name": "Beach week", "started_at": 1764950000000,
              "ended_at": null, "updated_at": 1764950000000, "deleted": false }],
  "sightings": [{ "plate_id": 12, "trip_id": "uuid", "at": 1764950100000,
                  "updated_at": 1764950100000, "deleted": false }]
}
```

The response has the same shape, with the new `cursor`. A record only
replaces the stored one if its `updated_at` is newer (last write wins), and a
removal is a record with `deleted: true`. Tables: `migrations/009_user_sync.sql`.

| Variable | Purpose |
| --- | --- |
| `AUTH_API_URL` | Base URL of the auth API, e.g. `https://admin-api.cadegray.dev`. Unset turns `/sync` off. |
| `CORS_ORIGINS` | Comma-separated browser origins, e.g. `https://platefind.app`. Empty leaves CORS to Caddy, as today. Once set, remove Caddy's `Access-Control-Allow-Origin *` for api.platefind.app, or browsers see two values and refuse the response. |

### Plate shape

```json
{
  "id": 1,
  "state": "Alabama",
  "country": "United States",
  "design_name": "Standard White Plate",
  "design_description": "White background with county code, 'Sweet Home Alabama' text at bottom",
  "design_reasoning": "References the iconic Lynyrd Skynyrd song to promote state tourism...",
  "svg_code": "<svg viewBox=\"0 0 300 150\">...</svg>",
  "stack_order": 1,
  "popularity_rank": 1
}
```

`svg_code` is `null` for any plate whose design has not been drawn yet.

A state can have many plates. The app shows each state as a stack:
`stack_order` puts its plates in order, with `1` for the standard plate on top,
and `popularity_rank` is the plate's place in the state's latest published
count, or `null` when the state publishes no ranking. `/plates` returns them
sorted by country, state and `stack_order`.

Besides the 50 states and D.C., the US list includes the other US issuers:
Puerto Rico, Guam, the U.S. Virgin Islands, American Samoa, the Northern
Mariana Islands, the federal fleet (`U.S. Government`), diplomatic plates and
tribal plates. The app groups D.C. and these into one "Other U.S." stack.

## Getting Started

### Prerequisites

- Go 1.21+
- Docker & Docker Compose
- PostgreSQL

### Local Development

1. Clone and enter the repo:

   ```sh
   git clone https://github.com/USERNAME/platefind-api.git
   cd platefind-api
   ```

2. Set your database credentials in `compose.yaml` (or a local
   `compose.dev.yaml`, which is gitignored):

   ```yaml
   environment:
     - DB_HOST=localhost
     - DB_USER=youruser
     - DB_PASSWORD=yourpass
     - DB_NAME=platefind_db
     - DB_PORT=5432
     - DB_SSLMODE=disable
   ```

3. Build and run:

   ```sh
   docker compose up --build
   ```

4. The API is at [http://localhost:4269](http://localhost:4269).

Running without Docker works too — export the same `DB_*` variables and
`go run .`.

## Database

### Schema

`CREATE_SQLS.sql` holds the full schema (database, tables, `updated_at`
triggers, and the `gorm` role). Seed data for the US plates lives in
`us-license-plates-imp.csv`; the Canadian provinces and territories are in
`ca-license-plates-imp.csv` and reach the database through migration 003, and
Mexico's 31 states and Mexico City are in `mx-license-plates-imp.csv`, loaded by
migration 004. Provinces and Mexican states go in the same `state` column, with
`country` set to `'Canada'` or `'Mexico'`. Mexican names keep their accents
(`Nuevo León`, `Ciudad de México`), so the CSV and the database are UTF-8.

```sql
CREATE DATABASE platefind_db;
CREATE USER gorm WITH PASSWORD 'your_secure_password';
GRANT ALL PRIVILEGES ON DATABASE platefind_db TO gorm;
```

Import the seed CSV:

```sh
psql -U gorm -d platefind_db -c "\copy plates(state,country,design_name,design_description,design_reasoning) FROM 'us-license-plates-imp.csv' WITH (FORMAT csv, HEADER true)"
```

### Migrations

Incremental changes live in `migrations/`, applied in filename order:

```sh
psql -U gorm -d platefind_db -f migrations/001_add_svg_code_to_plates.sql
```

- `001_add_svg_code_to_plates.sql` — adds the nullable `svg_code TEXT` column
  that stores each plate's SVG markup.
- `002_plate_svgs.sql` — fills `svg_code` for all 51 US plates and refreshes
  their design name, description and reasoning from `us-license-plates-imp.csv`.
  Generated; see Plate artwork below.
- `003_canada_plates.sql` — inserts the 10 provinces and 3 territories with
  their artwork. Generated from `ca-license-plates-imp.csv`; safe to re-run,
  and it refreshes their design text and `svg_code` each time.
- `004_mexico_plates.sql` — the same for Mexico's 31 states and Mexico City,
  generated from `mx-license-plates-imp.csv`.
- `005_plate_stacks.sql` — adds `stack_order` and `popularity_rank`, then
  inserts every US specialty plate (`us-specialty-plates-imp.csv`) and the other
  US issuers (`us-other-issuers-imp.csv`) with their artwork. Safe to re-run.

## Plate artwork

`scripts/build_plate_svgs.py` is the source of truth for every plate design.
Running it writes three things and nothing else:

```sh
python3 scripts/build_plate_svgs.py
```

| Output | What it is |
| --- | --- |
| `plate-svgs/<state>.svg` | one file per plate, for eyeballing a single design |
| `plate-svgs/preview.html` | every plate on one page, grouped by country |
| `migrations/002_plate_svgs.sql` | the `UPDATE` statements that load the US art |
| `migrations/003_canada_plates.sql` | the `INSERT`s that add the Canadian plates |
| `migrations/004_mexico_plates.sql` | the `INSERT`s that add the Mexican plates |
| `migrations/005_plate_stacks.sql` | the new columns, plus the `INSERT`s for every US specialty plate and other US issuer |
| `plate-svgs/specialty/<slug>.svg` | one file per specialty or other-issuer plate |

Every design was drawn side by side with a photo or official image of the
current standard passenger plate. When a state or province issues a new design,
update its row in the CSV and its entry in the generator together; the script
refuses to run if the two disagree on the design name.

Edit the generator, never the SQL or the SVG files — they are overwritten on
every run. The script fails if the set of designs drifts from the rows in
`us-license-plates-imp.csv`, `ca-license-plates-imp.csv` or
`mx-license-plates-imp.csv`.

### Specialty plates

`us-specialty-plates-imp.csv` lists every specialty plate in the "Top License
Plates by State" research doc, in each state's order, with its rank and count
where the state publishes one. There are over 400, so they are not drawn one by
one. `scripts/specialty_plates.py` composes each from a theme picked by its name
(a school or team, a veteran branch, an animal, a cause, a place) on one shared
layout: state name across the top, a picture on the left, a short serial on the
right, the plate's name along the bottom. School and team plates use their
colours and initials only, never a logo.

That means the specialty art is a stand-in, not a likeness: it has not been
checked against photos the way the standard plates have. To replace one with a
hand-drawn design, add it to `OVERRIDES` in `scripts/specialty_plates.py`.

Each specialty plate's SVG ids are prefixed with the state slug plus its design
slug (`alabama-god-bless-america-clip`), and the script fails if two plates share
a slug. The app draws a whole state's stack into one document, so a shared id
would make one plate pick up another's clip or gradient.

The Mexican designs were drawn from the current private-car plates shown on
worldlicenseplates.com. They share a layout -- white face, tall condensed
`XXX-000-X` serial -- and differ in their header and footer bands.

The Northwest Territories and Nunavut issue plates cut in the shape of a polar
bear, so those two designs pass a `shape` outline that replaces the rounded
rectangle; outside the bear the SVG is transparent.

Load the artwork (safe to re-run; it only overwrites `svg_code`):

```sh
psql -U gorm -d platefind_db -f migrations/002_plate_svgs.sql
psql -U gorm -d platefind_db -f migrations/003_canada_plates.sql
psql -U gorm -d platefind_db -f migrations/004_mexico_plates.sql
psql -U gorm -d platefind_db -f migrations/005_plate_stacks.sql
```

002 matches on `state`, overwrites the artwork and design text, and finishes by
listing any plate still missing artwork — an empty result means all 51 landed. 003 finishes by listing the 13 Canadian
rows and 004 the 32 Mexican ones, each of which should show `has_svg = t`.

Each design is a 300x150 viewBox, the true 2:1 proportion of a 12x6in plate,
with `width`/`height` at 100% so it fills whatever box the UI gives it. There
are no external references, so the markup can be inlined directly. Gradient and
clip `id`s are prefixed with the state slug because the board renders every
plate into one document, and duplicate ids would cross-wire the fills.

## Deployment

### Automated (GitHub Actions)

`.github/workflows/deploy.yml` builds a multi-platform image (amd64 + arm64),
pushes it to GitHub Container Registry, and deploys it over SSH on every push to
`main`. Pull requests build to prove the image still compiles and stop there —
they never push, so they cannot move the `:latest` tag the VPS pulls.

The deploy step pulls the latest image, recreates the container from the compose
file on the VPS (`/srv/platefind-api/compose.dev.yaml`), and ensures the
container is set to restart automatically.

> **`compose.dev.yaml` has to name the published image.** It is gitignored and
> lives only on the VPS, so nothing in CI can check it. Its `server` service must
> read `image: ghcr.io/cade-gray/platefind-api:latest` — no `build:` block. If it
> names anything else, every deploy still reports success: the workflow pulls the
> new image, then compose recreates the container from whatever the file actually
> points at, and production silently keeps running old code.

#### Repository secrets

| Secret         | Value                                   |
| -------------- | --------------------------------------- |
| `GH_TOKEN`     | GitHub PAT with `write:packages`        |
| `VPS_HOST`     | VPS IP address or hostname              |
| `VPS_USER`     | SSH username (e.g. `root`)              |
| `VPS_SSH_KEY`  | Private SSH key authorized on the VPS   |

Set them with the `gh` CLI from inside the repo:

```sh
gh secret set GH_TOKEN                      # paste the token when prompted
gh secret set VPS_HOST    --body "1.2.3.4"
gh secret set VPS_USER    --body "root"
gh secret set VPS_SSH_KEY < ~/.ssh/id_ed25519
```

`gh secret set NAME` with no value prompts for it, which keeps the secret out of
your shell history. Verify with `gh secret list`.

The SSH key must be a private key whose public half is in the VPS's
`~/.ssh/authorized_keys`:

```sh
ssh-keygen -t ed25519 -C "github-actions-deploy" -f ~/.ssh/platefind_deploy
ssh-copy-id -i ~/.ssh/platefind_deploy.pub VPS_USER@VPS_HOST
gh secret set VPS_SSH_KEY < ~/.ssh/platefind_deploy
```

### Manual

```sh
docker build -t ghcr.io/USERNAME/platefind-api:latest .
docker push ghcr.io/USERNAME/platefind-api:latest
```

On the VPS:

```sh
cd /srv/platefind-api
docker compose -f compose.dev.yaml up -d
```

### Surviving a reboot

Two things have to be true for the API to come back after the host restarts:

1. **The container has a restart policy.** `compose.yaml` sets
   `restart: unless-stopped`; the compose file on the VPS needs the same line
   under its `server` service. To apply it to an already-running container
   without recreating it:

   ```sh
   docker update --restart unless-stopped <container>
   ```

2. **The Docker daemon starts on boot.** One-time host setup, done by hand —
   the deploy user cannot run `systemctl` as root, so CI cannot do this:

   ```sh
   sudo systemctl enable docker
   ```

Verify with `docker inspect -f '{{.HostConfig.RestartPolicy.Name}}' <container>`.

## Project Structure

```text
main.go                 # Entry point, DB connection, route registration
routes/plates.go        # Plate model and /plates handlers
migrations/             # Incremental SQL migrations
scripts/build_plate_svgs.py # Draws every plate; emits the SVGs and the 002-004 migrations
plate-svgs/             # Generated artwork, one SVG per plate + preview.html
CREATE_SQLS.sql         # Full schema + role setup
us-license-plates-imp.csv  # US seed data
ca-license-plates-imp.csv  # Canadian seed data (loaded by migration 003)
mx-license-plates-imp.csv  # Mexican seed data (loaded by migration 004)
Dockerfile              # Multi-stage build
compose.yaml            # Local Compose config
.github/workflows/      # CI/CD pipeline
```
