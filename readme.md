# platefind-api

A Go REST API that serves the US, Canadian and Mexican license plate catalog
behind **PlateFind** — each plate's state or province, design name, description, the reasoning behind the design, and the
SVG artwork for it. Built with Gin and GORM, backed by PostgreSQL, containerized
for deployment to a VPS.

Progress on hand-drawing every state's specialty plates is tracked in
[Specialty plate progress](#specialty-plate-progress) below.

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
| `GET`  | `/plates`     | List all plates (gzipped; `?version=` skips an unchanged list) |
| `GET`  | `/plates/:id` | Get a single plate by ID        |
| `GET`  | `/health`     | Liveness check (`{"status":"ok"}`) |
| `POST` | `/sync`       | Sync a signed-in player's trips and passport (bearer token) |

### The plate list

The full list is tens of megabytes of JSON, nearly all artwork, so `GET /plates`
sends it gzipped and avoids sending it at all when it can:

- `X-Plates-Version` is a hash of the list. Send it back as
  `GET /plates?version=<hash>` and the reply is an empty `204` if nothing has
  changed, or the whole list with its new version if something has.
- `X-Total-Count` is the number of plates, for a progress indicator.

The compressed list is kept in memory (`routes/platelist.go`). Each request
compares a fingerprint of the table's row versions (`xmin`), so a migration run
with `psql` shows up on the next request without a restart.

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
  "popularity_rank": 1,
  "info_url": null,
  "category": null
}
```

`svg_code` is `null` for any plate whose design has not been drawn yet.

A state can have many plates. The app shows each state as a stack:
`stack_order` puts its plates in order, with `1` for the standard plate on top,
and `popularity_rank` is the plate's place in the state's latest published
count, or `null` when the state publishes no ranking (no new ranks are being
added). `info_url` links the official page of the organization or program a
specialty plate supports, or `null`. `category` says what a specialty plate is
for, and the app uses it to split a state's plates into sections: `design`,
`college`, `school`, `military`, `responders`, `nature`, `sports`, `cause`,
`organization`, `tribal` or `government`. It is `null` for standard plates.
`/plates` returns them sorted by country,
state and `stack_order`.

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
- `006_specialty_art.sql` to `008_va_nc_pa_al_ar_ga_ca_az_art.sql`,
  `009_florida_rest_art.sql` — the same full, idempotent upsert as 005, one new
  file per batch of hand-drawn states. Each supersedes the last; already-run
  files are never edited. Generated.
- `009_user_sync.sql` — the `/sync` tables (hand-written). Two files share 009,
  so the next migration is 010.
- `039_plate_categories.sql` — adds `category` and fills it in for every
  specialty plate. Written once from the CSV; later batches carry their own.
- `040_canada_specialty_plates.sql` — inserts the provinces' and territories'
  specialty plates (`ca-specialty-plates-imp.csv`) with their artwork. Run it
  after 039. Generated.
- `041_mexico_specialty_plates.sql` — inserts the Mexican states' World Cup,
  ecological, border-zone and newer standard plates
  (`mx-specialty-plates-imp.csv`) with their artwork. Run it after 040. Generated.
- `042_florida_north_carolina_redraw.sql` — Florida's and North Carolina's plates
  redrawn, with corrected descriptions, and 37 more Florida plates. Run it after
  041. Generated.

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

`us-specialty-plates-imp.csv`, `ca-specialty-plates-imp.csv` and
`mx-specialty-plates-imp.csv` list the specialty plates, each with a
description of its design and what it supports, an `info_url` to the
organization's official page, and a `category` (the build stops on a plate
without one). The first rows came from the "Top License Plates
by State" research doc; the goal is now every specialty plate each state
offers (county plates excluded). The rows not yet drawn by hand are not drawn
one by one. `scripts/specialty_plates.py` composes each from a theme picked by its name
(a school or team, a veteran branch, an animal, a cause, a place) on one shared
layout: state name across the top, a picture on the left, a short serial on the
right, the plate's name along the bottom. School and team plates use their
colours and initials only, never a logo.

That means the composed art is a stand-in, not a likeness. States are being
replaced one at a time with plates drawn by hand against official images, in
`scripts/drawn/` (see its [README](scripts/drawn/README.md)). The procedure
for drawing a state is the `draw-specialty-plates` skill in
`.claude/skills/draw-specialty-plates/SKILL.md`, and progress is in
[Specialty plate progress](#specialty-plate-progress).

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

## Specialty plate progress

Each US and Mexican state's and Canadian province's stack should hold every specialty plate it offers
(county plates excluded), each drawn by hand against an official reference
image and described to the standard in the `draw-specialty-plates` skill (see
[Specialty plates](#specialty-plates)). There is no top 20 and no ranking.
States drawn before Dec 2026 were capped at 20 and still need the rest of
their lists.

Two columns track each state, and each state's PR updates its row:

- **All drawn**: every plate on the state's official list is in the stack,
  drawn by hand and merged. Until then the notes say how many are drawn and
  what is left.
- **Described**: every plate in the stack has a description of its design and
  what it supports, checked against the state's official source, and an
  `info_url`. Plates added later need the same before the box stays ticked.

| State | All drawn | Described | Notes |
| --- | --- | --- | --- |
| Alabama | ✅ | ✅ | 180 drawn and described from the Dept. of Revenue plate gallery (Dec 2026; 399 entries in its API, less 177 vintage year-of-manufacture plates and the standard, government, dealer, disability and temporary types): 20 in migration 008 (text in 011) and 160 more in migration 024. Left out: the USS Alabama Battleship Commission plate, which only the commission's chairs can get. Redesigns announced for 2027 (Helping Schools, Alabama A&M, Florida State, the new Blackout plate) have no official image yet. |
| Alaska | ✅ | ✅ | All 40 passenger designs on the DMV's license plates page drawn and described (Dec 2026), in migration 037: 37 new, and the 3 earlier stand-ins redrawn and rewritten. Artistic License is the page's Celebrating the Arts plate, and University is the University of Alaska Southeast's, with rows of their own for Anchorage, Fairbanks and Prince William Sound. Unit Designator shows one of about 60 unit symbols. Left out: parking versions for disabled drivers, Custom Collector, Farm and Historic Vehicle. |
| Arizona | ✅ | ✅ | All 101 passenger designs in the MVD Now plate gallery drawn and described from its images and fund lines (Dec 2026), in migration 035: 81 new, and the 20 earlier rows redrawn. Left out: motorcycle and golf cart sizes and versions with the wheelchair symbol. |
| Arkansas | ✅ | ✅ | 117 drawn and described from the DFA specialty plate pages and order forms and the Game and Fish Commission's plate page (Dec 2026): 20 in migration 008 (text in 011), redrawn, and 97 more in migration 024, including the 2023, 2025 and 2027 Game and Fish designs. Left out: Justice of the Peace (an elected official's plate). |
| California | ✅ | ✅ | All 28 drawn: the 22 plates the DMV sells (Dec 2026; first drawn in migrations 008, 011 and 022), all redrawn in migration 037 against its pictures, plus six older designs that are still on the road, added in 037: Blue and Gold, Golden State Sun, Block Letter, 1984 Olympics, Bicentennial Bill of Rights and Press Photographer. Left out: Environmental (the standard personalized plate), disabled person/veteran plates, Citizens Band, Honorary Consul, Foreign Organization, historic, antique, exempt, other occupational and legislative plates, and the discontinued Olympic Training Center plate (no picture found). |
| Colorado | ✅ | ✅ | All 119 passenger designs on the DMV's group, military, alumni, special use and standard plate pages drawn and described from its images and text (Dec 2026), in migration 034: 100 new, and the 19 earlier rows redrawn and rewritten. Left out: Boy Scouts (no longer issued), Disabled Veteran with a wheelchair symbol, Horseless Carriage, Street Rod, and commercial, fleet, truck, government and legislator plates. |
| Connecticut | ✅ | ✅ | All 68 passenger plates on the CT DMV's special plate pages drawn and described from its images and text (Dec 2026), in migration 031: 58 new, and the 10 earlier rows redrawn and rewritten (Long Island Sound is Preserve the Sound; Conserve Wildlife is the eagle design and the bobcat has its own row). Left out: the Meriden, Norwich and Stafford town plates, and classic, year-of-manufacture and motorcycle plates. |
| Delaware | ✅ | ✅ | All 153 plates in the DE DMV's background, organizational, educational and military galleries drawn and described (Dec 2026), in migration 031: 152 new, and the 250th anniversary row redrawn and rewritten. The last three galleries give a name and an image but no beneficiary or eligibility text, so those descriptions stop at who the plate represents. Left out: the sample plate, a second copy of the U.S. Naval Academy plate and two wheelchair plates. |
| District of Columbia | ✅ | ✅ | All 18 plates on the DC DMV's Specialty Vehicle Tags page drawn and described from its images and text (Dec 2026), in migration 031, all new. The five Veterans Specialty branches are separate rows; the Capitals and Mystics championship versions are mentioned in those teams' rows. |
| Florida | ✅ | ✅ | 187 drawn, every specialty, military and special plate a private car can carry in the FLHSMV license plate brochure (HSMV 80003, rev. Dec 2026). All 150 earlier plates (migrations 007, 009 and 011) were redrawn against the brochure and their descriptions corrected, and 37 were added, in migration 042: the military and veteran plates, Salutes Veterans, America 250, Universal Orlando Resort, Amateur Radio, Miccosukee Indian and Seminole Indian. Drawings in the `fl_*.py` modules. Left out: disability plates (including Disabled Veteran and Paralyzed Veterans of America), Former Military Vehicle, antique, dealer, government, press and motorcycle plates, and the standard plate's variants. |
| Georgia | ✅ | ✅ | All 246 passenger specialty plates on the Dept. of Revenue's plate list drawn and described from its plate pages (Dec 2026): 20 in migration 008 (text in 011) and 226 more in migration 026, which also redraws the 20. Left out: 67 motorcycle versions, 14 discontinued designs, and the antique, disability, commercial, trailer, government and standard plates. |
| Hawaii | ✅ | ✅ | All 25 plates on Honolulu's special plates page drawn and described (Dec 2026), in migration 037: the canoe, Duke Kahanamoku and two national park plates, the 11 current organization decals and 10 veteran plates; 20 new, and the 5 earlier stand-ins redrawn and rewritten. The city shows each decal by itself, so where it sits on the plate is inferred. Former Prisoner of War has no picture and follows the wording in HRS 249-9.2. Left out: decals the city no longer lists, and the Iraq and Afghanistan veteran plates (Act 83 of 2024), which it doesn't list yet. |
| Idaho | ✅ | ✅ | All 62 passenger designs in ITD's interactive plate guide drawn and described (Dec 2026), in migration 036: 57 new, and the 5 earlier stand-ins redrawn and rewritten. Forests Forever is the guide's Timber plate. Left out: motorcycle and wheelchair versions, the standard Scenic plate, Classic, Old Timer, Year of Manufacture, Custom Vehicle, Street Rod, and plates no longer sold (Corvette, Friends of NRA, Idaho Territory, Rocky Mountain Elk Foundation, Rotary). |
| Illinois | ✅ | ✅ | All 127 passenger specialty plates in the Secretary of State's License Plates Guide drawn and described from its images and text (Dec 2026), in migration 032: 123 new, and the 4 earlier rows redrawn and rewritten. Includes Electric Vehicle and Hearing Impaired. Left out: the three office-holder plates (EMS Chief, Fire Chief, Mayor or Village President), and passenger, B-truck, disability, motorcycle, antique, autocycle, charitable vehicle, municipal fire, trailer, truck and Tinted Windows plates. |
| Indiana | ✅ | ✅ | All 136 passenger specialty plates in the BMV's plate gallery drawn and described from its images and plate list (Dec 2026), in migration 032: 133 new, and the earlier Blackout, In God We Trust and Indianapolis Colts rows redrawn and rewritten. The earlier Hoosier Veteran row stays beside the BMV's seven branch versions, so the stack has 137. Left out: A Kid Again, Insuring Foster Youth and Martin University (no image in the gallery), and truck, trailer, RV, bus, farm, disability, historic and fleet plates. |
| Iowa | ✅ | ✅ | All 84 passenger plates on the Iowa DOT's specialty plate list drawn and described from its images and plate pages (Dec 2026), in migration 033: 74 new, and the 10 earlier rows redrawn and rewritten (Persons with Disabilities is one of those and stays). Medal of Honor and Retired Armed Services have a row per branch. Left out: the regular county design (the standard plate) and the disability sticker. |
| Kansas | ⬜ | ✅ | 71 plates drawn and described from the Division of Vehicles' distinctive plate list, the Department of Wildlife and Parks and the sponsors' own pages (Dec 2026), in migration 034: 52 new, and the 19 earlier rows redrawn and rewritten. To draw when an image is posted: Bronze Star, Silver Star and Kansas City Chiefs. Branch of Service is a row for each of its six branches. Left out: Antique, Special Interest, Street Rod, personalized and disability plates. |
| Kentucky | ✅ | ✅ | 151 drawn (migration 016): every active plate in the KYTC Plate List's Special (80), College/University (28) and Military (42) categories (Dec 2026), plus the existing Disabled Veteran row (drawn from KYTC's Disabled Veteran (Fee) plate); the 5 rows from 008 are redrawn and rewritten. "Breast Cancer" is drawn under the existing Breast Cancer Awareness row. Fee recipients come from KYTC's remarks for each plate; Curing Childhood Cancer, Kentucky Nurses Foundation, Linemen, Phi Beta Sigma, Quail Unlimited and ROCK Cares say only who sponsors them. Left out: standard, disabled, commercial, motorcycle, government/official and miscellaneous (dealer, historic, street rod) plates, the inactive plates (Cardinal, Friends of Hemp, Friends of Wolfe Creek, Juvenile Diabetes, Second Chances Wildlife Center) and the older "Flat Plate" versions. Migration 028 redraws all 151 from the same images to the Tennessee standard and corrects the Lindsey Wilson description. |
| Louisiana | ✅ | ✅ | All 228 passenger plates in the OMV's Special Plates Viewer drawn and described, with fees and recipients from the OMV's public plate policies (Dec 2026; 234 entries, less Personalized, the three antique types, Street Cruiser and Street Rod): migration 025 adds 218 and redraws and rewrites the 10 earlier rows. Ten plates have no published policy (Boy Scouts, FOP, Realtors, Human Jukebox and others), so their rows give no fee. Migration 026 redraws all 228 and corrects 48 descriptions. |
| Maine | ✅ | ✅ | All 20 specialty and veteran plates on the BMV's pages drawn and described from its images and text (Dec 2026), in migration 031: 8 new, and the 12 earlier rows redrawn and rewritten. Special Veteran is one row for its 35 decals. Left out: the disability, motorcycle and souvenir versions. |
| Maryland | ⬜ | ⬜ | 764 plates drawn and described from the MVA's specialty page, military list and organizational list (Dec 2026), in migration 030: 761 new, and the 3 earlier rows redrawn and rewritten (Organizational stands for the whole series and shows the state shield). To draw when the MVA posts an image: 29 organizational plates and Veteran U.S. Coast Guard, all "Plate Coming Soon". Not drawn because the MVA shows another group's plate for them: 11th Armored Cavalry's Veterans of Vietnam and Cambodia, 167th Airlift Wing, Berlin Fire Company 100th Anniversary, Bruce High School Alumni and Williamsport Volunteer Fire Company. Left out: motorcycle versions and motorcycle-only plates, historic, street rod, and the disabled veteran plate with a wheelchair symbol. Described stays unticked until the 351 organizational plates that link to the MVA's list (no official site confirmed) get their organization's own link. |
| Massachusetts | ✅ | ✅ | All 53 plates in the RMV's Passenger Plates Manual that a private car can carry drawn and described from its images and text (Dec 2026), in migration 031: 47 new, and the 6 earlier rows redrawn and rewritten. The manual shows the same whale picture for Right Whale and Roseate Tern. Left out: standard, vanity, disability, government, official and other plates not for private cars. |
| Michigan | ✅ | ✅ | All 84 standard-option, legacy, fundraising, university, organization and military plates on the Secretary of State's plate pages drawn and described from its images and text (Dec 2026), in migration 032: 65 new, and the 19 earlier rows redrawn and rewritten. Left out: Pure Michigan (the standard plate), the permanent trailer plate, souvenir collector plates and the discontinued Great Lakes Splendor; Permanent Disabled Veteran is covered by the Disabled Veteran row. |
| Minnesota | ✅ | ✅ | All 93 passenger designs on DVS's specialized plate pages drawn and described from its images and brochure (rev. May 2025, read Dec 2026), in migration 033: 82 new, and the 11 earlier rows redrawn and rewritten (Critical Habitat is the Deer design). Plates offered in two designs have a row for each. Left out: Pioneer, Classic, Classic Motorcycle and Street Rod collector plates, and disability, van pool, limousine and motorcycle plates. |
| Mississippi | ✅ | ✅ | All 230 passenger specialty plates in the Dept. of Revenue's plate gallery drawn and described, with fees, recipients and Code sections from its Special Tag Fee Distribution table (Dec 2026; 306 gallery images, less motorcycle, dealer, trailer, government, legislator, fleet, for-hire, apportioned, heavy-truck, Historical, Street Rod and standard plates and all but one blackout): migration 025 adds 224 and redraws and rewrites the 7 earlier rows (Wildlife stands for the Wildlife, Fisheries and Parks series and is drawn with its deer). Five plates aren't in the fee table, so their rows give no fee. Migration 026 redraws all 231 rows and corrects 195 descriptions. |
| Missouri | ✅ | ✅ | 154 of 158 drawn and described from the DOR's List of Specialty Plates (SpecialtyPlateChart.pdf, Dec 3, 2026) and its Preview Specialty Plates images: migration 021 adds 135 and redraws and rewrites the 19 earlier rows (Historic is the chart's Historic Personalized, Cars and Coffee is Cars and Coffee Foundation). Year of Manufacture keeps a stand-in (an original plate from the car's model year, no single design). Wilson's Creek National Battlefield added in migration 023 once the widget gained its image (Dec 21, 2026). Marked complete by the owner (Dec 2026); not drawn because no official image exists: Korea Defense Service Medal, Retired Merchant Marine, St. Louis Community College. Left out: plates closed in 2007, fleet, vehicle-class, disability and not-yet-issued plates, renewal-only CHF Bald Eagle and Mushroom, and three widget designs not on the chart (Park University, Missouri Jaycees, the wheelchair Disabled Veteran). |
| Montana | ✅ | ✅ | All 261 passenger designs on the MVD's plate lookup drawn and described (sponsored, collegiate, military and veteran, amateur radio, and the four earlier standard designs it still offers; Dec 2026), in migration 036: 256 new, and the 5 earlier stand-ins that are on the list redrawn and rewritten. The sixth, Lewis and Clark, is no longer on the list and was redrawn from a written description. Bird of Prey Foundation is the list's Bird of Pray Foundation, Glacier National Park is the Conservancy's, Montana State is Mountains & Minds, University of Montana is Griz, and Don't Tread on Me is the 1776 Foundation's. |
| Nebraska | ⬜ | ✅ | 65 plates drawn and described from the DMV's page for each plate and its 2023 Series plate list (Dec 2026), in migration 034: 56 new, and the 9 earlier rows redrawn and rewritten. Military Honor is a row for each branch and medal. To draw when the DMV shows an image: Military Honor's Space Force, United States Veteran and Inherent Resolve Campaign. Left out: Message, County, Special Interest, Historical, handicapped, dealer and trailer plates. |
| Nevada | ✅ | ✅ | All 74 passenger designs on the DMV's veteran, charitable, collegiate and organization lists drawn and described from its images and text (Dec 2026), in migration 035: 63 new, and the 11 earlier stand-ins redrawn and rewritten. Blue throwback is the DMV's "1982 Replica". Left out: the three disabled veteran plates with the wheelchair symbol, the classic vehicle plates, Accessible and Exempt. |
| New Hampshire | ⬜ | ✅ | 9 plates on the DMV's plate type list drawn and described (Dec 2026), in migration 031: 6 new, and the 3 earlier rows redrawn and rewritten. To draw when the DMV posts an image: the Decal Plate (a blank square for an approved nonprofit's decal). Left out: the wheelchair Disabled Veteran plate. |
| New Jersey | ✅ | ✅ | All 113 passenger specialty plates on the NJ MVC's plate pages (Dec 2026) drawn and described from its images and text, in migration 029: 94 new, and the 19 earlier rows redrawn and rewritten. Brooklyn Nets is an earlier row the MVC no longer shows, so it has no official image; it is drawn on the shared team layout and its look is unverified. The MVC names no beneficiary for the team and NASCAR plates. Left out: the commercial Treasure Our Trees, Street Rod, Square Dancer and the older VFW design. |
| New Mexico | ✅ | ✅ | All 64 plates drawn: 63 redrawn in migration 035 (first drawn in 012), and the turquoise Centennial standard plate added in 036. They are every passenger plate on the MVD's plate pages (organizations and causes, police/fire/EMT, military and veterans, collegiate; Dec 2026) plus the ones only in its Chapter 7 Special Plates manual (rev. Nov 2017). "Collegiate" is the University of New Mexico and "Military" the Armed Forces Veteran plate. Santa Fe 400th Anniversary now follows the image on the MVD's license plates page. Left out: the City of Las Cruces plate (city residents only, like a county plate), motorcycle versions, the disability and wheelchair plates, horseless carriage and year-of-manufacture. |
| New York | ✅ | ✅ | All 213 passenger plates with an image in the NY DMV's picture and professional plate galleries (Dec 2026) drawn and described from its images and plate pages, in migration 030: 198 new, and the 15 earlier rows redrawn and rewritten. 84 plates with no beneficiary or no confirmed sponsor site link their DMV page. Left out: motorcycle versions, the Disabled Veteran plate with an access symbol, and Copshot, which has no image. |
| North Carolina | ✅ | ✅ | 209 plates, first drawn in migrations 008 and 014 and all redrawn, with corrected descriptions, in migration 042, from the NCDMV Special Registration Plate Guidebook (4th ed., Mar 2025). Every civic club, collegiate, military and veteran, special interest and NASCAR theme plate in the guidebook that a passenger car can still be issued (206) is drawn against its image. Left out: government and official plates (including Assigned National Guard), antique and horseless carriage, disability, motorcycle versions, the OBX plate (Manteo's regular series), and the 11 NASCAR driver plates the guidebook lists as renewal only. Acrocanthosaurus (first issued Dec 2025, after the guidebook) is drawn from the Museum of Natural Sciences' own artwork. Coastal Conservation Association keeps its stand-in: NCDMV lists its authorization as lapsed for lack of applications, so no official image exists. Fee recipients are from G.S. 20-81.12; plates whose recipient the law doesn't name say only who can get them. |
| North Dakota | ✅ | ✅ | All 44 special plates in the DOT's plate search drawn and described from its images, the state's plate pages and N.D.C.C. 39-04 (Dec 2026), in migration 033: 43 new, and the earlier Collegiate row redrawn as the North Dakota State University plate it names. Left out: standard, motorcycle, trailer, official, mobility-impaired, off-highway, antique and collector plates. |
| Ohio | ✅ | ✅ | All 367 passenger specialty plates in the Ohio BMV's plate galleries (Dec 2026) drawn and described from its images, fees and eligibility text, in migration 029: 352 new, and the 15 earlier rows redrawn and rewritten. Left out: 7 company logo plates, historical, replica and model-year, collector, commercial, bus, ambulance, limousine, truck and trailer, motorcycle, public-owned and rescue-vehicle plates, wheelchair versions and placards, and Women Veterans USPHS Retired. |
| Oklahoma | ✅ | ✅ | All 256 passenger specialty plates in Service Oklahoma's catalog (updated 10-16-26) drawn and described from its images and text (Dec 2026), in migration 027: 245 new, and the 11 earlier ones redrawn (Pioneers of the Prairie is the catalog's Bison plate, OKC Thunder is Oklahoma City Thunder, Kansas State University is K-State and Wildlife conservation is the Scissor Tail design). Left out: 34 motorcycle versions, 5 disability plates, the Municipal Official, antique, Indian Tribal and plain Personalized plates, 2 plates the catalog lists twice, and Distinguished Service Medal - Air Force, which has no official image. |
| Oregon | ✅ | ✅ | All 52 passenger designs in the DMV's License Plate Manual (Form 735-6726, Dec 2026) drawn and described, in migration 037: 39 new, and the 13 earlier stand-ins redrawn and rewritten. Five are no longer issued but still valid: Oregon Trail, Keep Kids Safe, and the previous Crater Lake, Cultural Trust and Salmon designs. The 19 "Veteran - ..." rows are the insignia and medals offered on the Veterans' Recognition plate, which the manual shows apart from the plate. Left out: the standard tree plate, custom, antique, government, dealer, motorcycle and disability parking plates. |
| Pennsylvania | ⬜ | ⬜ | 425 plates: 21 drawn in migration 008 and 404 added in migration 013, from PennDOT's plate catalog (462 entries, Dec 2026). Every military and veteran plate (50, on the Liberty Bell and blue-band bases), the special fund and specialty plates, and every special organization plate with an image; organization emblems are generic shapes in the mark's colours, not traced logos. Left out: motorcycle plates (8) and the standard plate. To do: 27 organization plates PennDOT still shows as "image to come" (Allegheny College, AMVETS, Arcadia University, Barbershopper, Edinboro University, Gannon University, Grove City College, Juniata College, Lions Club, National Greyhound Adopt. Program, Notary Public, Pennsylvania Square and Round Dancers, Rotary International, Saint Thomas More High School Alum., Saint Vincent Alumni Association, Shriners, Syria Temple, Telephone Pioneers of America, Thaddeus Stevens College of Technology, U.S. Naval Academy, University of Delaware, University of Michigan, Veterans of Foreign Wars, West Catholic High School, West Point Alumni, Widener University, Zem Zem Temple). Described stays unticked until the 161 organization plates that link to PennDOT's catalog (no official site confirmed) get their organization's own link. |
| Rhode Island | ✅ | ⬜ | All 29 charity, state and military plates on the RI DMV's pages drawn and described (Dec 2026), in migration 031: 27 new, and Atlantic Shark Institute and Reliance optional (taken to be the optional Sailboat plate) redrawn and rewritten. Three earlier rows keep stand-in art because the DMV shows no such plate: University (state law allows college plates, but only Providence College's is made), Providence Bruins and Rhode Island FC. Left out: Radio Operator (no image), the RI Hockey Hall of Fame plate (still taking preorders) and the old Wave designs. |
| South Carolina | ✅ | ✅ | All 233 plates in the SCDMV plate gallery drawn and described from its images and text (Dec 2026; 239 entries, less Antique, Disabled, Personalized Disabled, Personalized, Motorcycle and Farm Vehicle): migration 019 adds 228 and redraws and rewrites the 5 earlier rows (250th Year Anniversary Revolutionary War is the existing 250 Year Anniversary Revolutionary War specialty row, Keep it Beautiful is Keep South Carolina Beautiful). |
| South Dakota | ⬜ | ✅ | 56 drawn and described from the Department of Revenue's plate pages (Dec 2026), in migration 033: 54 new, and the 2 earlier rows redrawn and rewritten. To do when the state shows an image: Yankton Sioux Tribe Veteran, and the organization decal plate. Left out: Construction, Rear Plate Only, Personalized, disability and motorcycle plates. |
| Tennessee | ✅ | ✅ | All 206 plates in the Dept. of Revenue gallery drawn and described from its images and plate pages (Dec 2026; 210 entries, less antique, standard and motorcycle plates; Millennial Debt Foundation is the existing In the Black row and Rescue Squad Official shares the Rescue Squad design): 102 in migration 006 (text in 011) and 104 military, emergency, collegiate and organisation plates in 018, which also rewrites the descriptions of 72 earlier rows. Migration 024 redraws plates that missed the bar (the earlier dies, military medals and copied college marks) and corrects five college descriptions. |
| Texas | ⬜ | ✅ | 531 of the 535 passenger specialty plates on My Plates, the TxDMV's plate vendor (Dec 2026), drawn and described from its images and plate pages, in migration 028: 519 new, and the 12 earlier rows redrawn and rewritten. Still to draw, because the vendor serves a blank image for them: Medal of Honor (Air Force, Army and Navy) and Legion of Valor. Left out: 103 wheelchair-symbol versions, 4 pre-orders not yet issued (University of Missouri, two UFC designs, Cowgirl Museum), antique, classic, custom and street rod plates, and Log Loader. |
| Utah | ✅ | ✅ | All 71 passenger designs on the DMV's license plate pages drawn and described from the July 2026 redesign (Dec 2026), in migration 035: 60 new, and the 11 earlier stand-ins redrawn and rewritten. The skier and In God We Trust standard plates keep their rows here. Left out: Arches (standard), off-highway, disability, farm and exempt plates, and plates no longer issued. |
| Vermont | ✅ | ✅ | All 30 plates on the VT DMV's specialty and military plate pages drawn and described from its images and text (Dec 2026), in migration 031: 27 new, and the 3 earlier rows redrawn and rewritten (Other conservation designs carries the trout; deer has its own row). |
| Virginia | ✅ | ✅ | All 258 passenger plates drawn (DMV plate search, Dec 2026; city and town plates, motorcycle, truck, for-hire, commercial and antique plates left out): 21 in migration 008 (text in 011), and the Military, Other, College and Special Interest categories in 017. All 258 checked against the DMV listing images in Dec 2026; 22 were redrawn in migration 025 (crude animals, the Scenic Patriot fifer, Autumn Leaves' stars made maple leaves). Migration 027 redraws all 258 from the same images to the Tennessee standard and corrects 19 descriptions. |
| Washington | ✅ | ✅ | All 68 passenger designs on the DOL's special design plate pages drawn and described (Dec 2026), in migration 036: 60 new, and the 8 earlier stand-ins redrawn and rewritten. U.S. Armed Forces is the Army version, with a row for each other branch; Orca is Endangered Wildlife. Left out: the 988 and award emblems, Restored, Horseless Carriage, disabled parking and rideshare plates. |
| West Virginia | ✅ | ✅ | All 96 plates in the WV DMV's special plate collections drawn and described from its images, plate poster PDF and plate pages (Dec 2026; 101 entries, less Standard, Mobility Impaired, Antique Vehicle, Classic Car and Disabled Veterans Mobility Impaired): migration 020 adds 88 and redraws and rewrites the 8 earlier rows (Wildlife - Deer is the existing Wildlife: White-tailed Deer buck row, Wildlife - Bluebird is Wildlife: Bluebird, Wildlife - Eastern Elk is Eastern Elk). Migration 030 redraws all 96. |
| Wisconsin | ✅ | ✅ | All 68 passenger plates on WisDOT's special plates list drawn and described from its images and text (Dec 2026), in migration 032: 58 new, and the 10 earlier rows redrawn and rewritten. Military group is one row for its 50-plus decals. To add when WisDOT releases it: Wild Turkey Federation ("coming early 2027"). Left out: Antique, Disabled, Historic Military Vehicle, Scouting Alumni, Special Designed Vehicle, U.S. Veteran Motorcycle and tribal plates. |
| Wyoming | ⬜ | ✅ | 22 plates drawn from the 2025 series images on uwyo.edu and described from the county treasurers' pages, the statutes and the sponsors (Dec 2026; WYDOT's site did not load), in migration 034: 12 new, and the 10 earlier rows redrawn and rewritten. Veterans shows the Army version and Tribal the Eastern Shoshone one; the other branches and the Northern Arapaho have their own rows. To draw when an image turns up: Pearl Harbor Survivor. Left out: Antique, Custom Vehicle, Embossed, Pioneer, Prestige, Street Rod and disability plates. |
| Other U.S. stack (`us-other-issuers-imp.csv`, D.C. has its own row) | ⬜ | ✅ | 61 plates of the territories, federal fleet, diplomatic corps and tribal nations drawn and described from the issuers' own pages and photos (Dec 2026), in migration 038: 53 new, and the 8 standard plates redrawn and rewritten. Tribal has 47 plates from 15 nations, plus a plain stand-in for any other nation. Awaiting an image: the veteran plates of the U.S. Virgin Islands and Northern Mariana Islands, Guam's Gold Star, firefighter and new veteran designs, the Muscogee and Citizen Potawatomi veteran plates, Oneida's redrawn veteran plate (about March 2027), and the plates of other nations (Osage, MHA, Turtle Mountain, Minnesota's bands, the rest of Oklahoma). Tribal plates that a state issues are in that state's stack. Left out: discontinued commemoratives, government, disability, elder, motorcycle and commercial plates. |
| Alberta | ✅ | ✅ | All 6 plates on the province's licence plate pages (Dec 2026), in migration 040. Strong and Free, the new standard design issued from November 9, 2026, has its row here; the standard row is still Wild Rose Country. |
| British Columbia | ✅ | ✅ | All 6 on ICBC's licence plate pages (Dec 2026), in migration 040; the three BC Parks scenes are a row each. Left out: Olympic (no longer sold), collector, vintage and accessible plates. |
| Manitoba | ✅ | ✅ | All 19 passenger designs on MPI's specialty plate pages (Dec 2026), in migration 040; MMIWG2S is a row for each of its two designs. Left out: the bilingual "Bienvenue" plate, Fish Futures (trailers only) and the first gold Blue Bombers plate (discontinued). To add when MPI releases it: the Manitoba Parks loon plate (due spring 2027). |
| New Brunswick | ⬜ | ✅ | 5 drawn: the four conservation plates and Veteran (Dec 2026), in migration 040. To draw when an image turns up: Firefighter. |
| Newfoundland and Labrador | ⬜ | ✅ | Veteran drawn (Dec 2026), in migration 040. To draw when an image turns up: Fire Fighter. Left out: the Come Home 2022 and 75th anniversary plates (no longer issued). |
| Northwest Territories | ✅ | ✅ | Veteran, the only one, on the polar bear shape (Dec 2026), in migration 040. |
| Nova Scotia | ✅ | ✅ | All 12 on the Registry of Motor Vehicles' pages (Dec 2026), in migration 040. Firefighter, Volunteer Firefighter and Volunteer Ground Search and Rescue are drawn from photos of real plates. |
| Nunavut | ✅ | ✅ | Offers none. |
| Ontario | ✅ | ✅ | All 69 graphics on ServiceOntario's list plus the Green Licence Plate (Dec 2026), in migration 040. Left out: the French-language version of each and the motorcycle veteran plate. |
| Prince Edward Island | ✅ | ✅ | All 14 on the province's Types of PEI License Plates page (Dec 2026), in migration 040; Conservation is a row for each of its five pictures. Left out: earlier versions of the standard and veteran plates. |
| Quebec | ✅ | ✅ | Both SAAQ passenger designs, Veteran and Electric Vehicle (Dec 2026), in migration 040. |
| Saskatchewan | ✅ | ✅ | All 8 on SGI's specialty and personalized plates page (Dec 2026), in migration 040. Left out: Year of Manufacture (owner's own antique plate). |
| Yukon | ✅ | ✅ | Veteran, the only one (Dec 2026), in migration 040. |

Mexico has no plates for causes, colleges or teams. What each state adds to its
standard plate is an ecological plate (Vehículo Ecológico), a border-zone plate
(Fronteriza) in the north, a commemorative plate for the 2026 World Cup, and a
newer standard design where the standard row is an older one.

| State | All drawn | Described | Notes |
| --- | --- | --- | --- |
| Aguascalientes | ✅ | ✅ | Vehículo Ecológico (Dec 2026), in migration 041. |
| Baja California | ✅ | ✅ | All 4 (Dec 2026), in migration 041: Vehículo Ecológico, Fronteriza and the World Cup plate in its national and border versions. |
| Baja California Sur | ✅ | ✅ | Both, Vehículo Ecológico and Fronteriza (Dec 2026), in migration 041. |
| Campeche | ⬜ | ✅ | None drawn. To draw when a photo of the current one turns up: Vehículo Ecológico. |
| Chiapas | ⬜ | ✅ | None drawn. To draw when a photo turns up: Vehículo Ecológico, and a Fronteriza plate if the state issues one (the norm gives it a border series). |
| Chihuahua | ⬜ | ✅ | Fronteriza (Dec 2026), in migration 041. To draw when a photo of the current one turns up: Vehículo Ecológico. |
| Ciudad de México | ✅ | ✅ | All 7 (Dec 2026), in migration 041: the 2025 standard design, Vehículo Ecológico, and the World Cup plates (white, yellow, black, ecological yellow, ecological black). The standard row is still the 2022 design. Left out: a white ecological World Cup plate, seen only as a prototype. |
| Coahuila | ✅ | ✅ | Both, Vehículo Ecológico and Fronteriza (Dec 2026), in migration 041. |
| Colima | ✅ | ✅ | Vehículo Ecológico, from a sample plate (Dec 2026), in migration 041. |
| Durango | ✅ | ✅ | Vehículo Ecológico (Dec 2026), in migration 041. |
| Estado de México | ✅ | ✅ | Vehículo Ecológico (Dec 2026), in migration 041. |
| Guanajuato | ⬜ | ✅ | None drawn. To draw when a photo turns up: Vehículo Ecológico in the 2025 design (only the 2020 to 2025 one was found). |
| Guerrero | ⬜ | ✅ | México 26, the World Cup plate (Dec 2026), in migration 041. To draw when a photo of the current one turns up: Vehículo Ecológico. |
| Hidalgo | ✅ | ✅ | Vehículo Ecológico (Dec 2026), in migration 041. |
| Jalisco | ✅ | ✅ | Vehículo Ecológico (Dec 2026), in migration 041. No World Cup plate was issued. |
| Michoacán | ✅ | ✅ | Vehículo Ecológico (Dec 2026), in migration 041. |
| Morelos | ⬜ | ✅ | None drawn. To draw when a photo of the current one turns up: Vehículo Ecológico. |
| Nayarit | ✅ | ✅ | Both, the 2026 standard design and Vehículo Ecológico (Dec 2026), in migration 041. The standard row is still the 2022 design. |
| Nuevo León | ✅ | ✅ | Both, the World Cup plate and Vehículo Ecológico (Dec 2026), in migration 041. The state has no border-zone plate. |
| Oaxaca | ⬜ | ✅ | None drawn. To draw when a photo of the current one turns up: Vehículo Ecológico. |
| Puebla | ✅ | ✅ | All 3 (Dec 2026), in migration 041: the green and red World Cup plates and Vehículo Ecológico. |
| Querétaro | ✅ | ✅ | Vehículo Ecológico (Dec 2026), in migration 041. |
| Quintana Roo | ⬜ | ✅ | None drawn. To draw when a photo of the current one turns up: Vehículo Ecológico. |
| San Luis Potosí | ⬜ | ✅ | The 3 World Cup plates (Dec 2026), in migration 041. To draw when a photo of the current one turns up: Vehículo Ecológico. Left out: the personalized number plates announced in 2026 (no design or procedure published). |
| Sinaloa | ⬜ | ✅ | None drawn. To draw when a photo of the current one turns up: Vehículo Ecológico. |
| Sonora | ⬜ | ✅ | The 2025 standard design and Vehículo Ecológico (Dec 2026), in migration 041. The standard row is still the 2017 design. To draw when a photo turns up: Fronteriza in the 2025 design (only the 2014 to 2017 one was found). |
| Tabasco | ⬜ | ✅ | None drawn. To draw when a photo turns up: Vehículo Ecológico in the 2026 design (only the 2020 to 2025 one was found). |
| Tamaulipas | ⬜ | ✅ | Fronteriza (Dec 2026), in migration 041. To draw when a photo of the current one turns up: Vehículo Ecológico. |
| Tlaxcala | ✅ | ✅ | Both, the World Cup plate and Vehículo Ecológico (Dec 2026), in migration 041. |
| Veracruz | ⬜ | ✅ | The 2026 standard design (Dec 2026), in migration 041. The standard row is still the 2019 design. To draw when a photo of the current one turns up: Vehículo Ecológico. |
| Yucatán | ⬜ | ✅ | None drawn. To draw when a photo of the current one turns up: Vehículo Ecológico. |
| Zacatecas | ✅ | ✅ | Vehículo Ecológico (Dec 2026), in migration 041. |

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
routes/platelist.go     # Builds and caches the compressed plate list
migrations/             # Incremental SQL migrations
scripts/build_plate_svgs.py # Draws every plate; emits the SVGs and the generated migrations
scripts/specialty_plates.py # Theme-composed stand-ins; loads the drawn plates
scripts/drawn/          # Hand-drawn specialty plates, kit, compare and check tools
.claude/skills/         # draw-specialty-plates: the procedure for adding plates
plate-svgs/             # Generated artwork, one SVG per plate + preview.html
CREATE_SQLS.sql         # Full schema + role setup
us-license-plates-imp.csv  # US seed data
ca-license-plates-imp.csv  # Canadian seed data (loaded by migration 003)
ca-specialty-plates-imp.csv # Canadian specialty plates (loaded by migration 040)
mx-specialty-plates-imp.csv # Mexican specialty plates (loaded by migration 041)
mx-license-plates-imp.csv  # Mexican seed data (loaded by migration 004)
Dockerfile              # Multi-stage build
compose.yaml            # Local Compose config
.github/workflows/      # CI/CD pipeline
```
