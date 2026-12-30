---
name: draw-specialty-plates
description: Add or redraw a US state's, Canadian province's or Mexican state's specialty license plates in platefind-api (roster, CSV rows, reference images, hand-drawn SVG, compare sheet, new migration, PR). Use for any "draw/add/redo <State> plates" request.
---

# Draw a state's specialty plates

This is the one procedure for creating plates in platefind-api. Follow it in
order. Read two things first: the state-by-state table under
"Specialty plate progress" in `readme.md` (which states are done), and
`scripts/drawn/README.md` (where earlier sessions found data and images, and
which sites block automated downloads).

The goal for each state: its stack holds **every specialty plate the state
offers**, each **drawn by hand against an official reference image** and each
with a description that meets the standard in step 2. There is no top 20 and
no ranking: don't research popularity, counts or ranks (this changed in Dec
2026; earlier states were capped at 20 and are being filled in).

What counts as a specialty plate: every plate design on the state's official
list that a private passenger vehicle can carry, including cause, collegiate,
sports, organization, and military or veteran plates that need proof of
eligibility. Leave out:

- county plates: designs for one county, or sold only by one county's office
  (in Hawaii, where the counties issue plates, take only the designs offered
  in every county);
- the standard-issue plate and its plain variants (they are in
  `us-license-plates-imp.csv`);
- disability plates and placards;
- fleet, dealer, government, official, antique/historic-vehicle, motorcycle,
  trailer and commercial plates.

A state is done when every plate on its official list is drawn. Big states
(Pennsylvania lists about 460 plates, Alabama about 400) are split across
several PRs by the official source's own categories (collegiate, military,
causes ...), each with its own migration; the progress line says how many of
the total are drawn. Work one state, or one category batch, per PR, unless the
owner asks to fold work into a PR that is still open.

To fix descriptions or links only, with no new art, edit the CSV to the
standard in step 2, then follow steps 6 and 7 (a new migration carries the
text).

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
  `009_florida_rest_art.sql`; 010 added `info_url`, so check the folder, don't count).
- **Never trace logos or trademarks.** Team, school, agency and charity marks
  become plain lettering in their colours or a generic shape (a generic gator,
  a shield, a seal ring, Greek letters on a plain shield). Real people become
  anonymous figures.
- **Respect site blocks.** If a server refuses automated downloads (403,
  Cloudflare), don't work around it. Use another official source, or open the
  page in a real browser (Claude in Chrome) and take screenshots.
- **Don't rank.** New rows leave `popularity_rank` empty. Existing ranks
  stay as they are (the app still shows them); don't remove or research them.
- **Never invent a fact.** Every design and cause statement in a description
  comes from the state's official page or the organization's own site. If you
  can't confirm one, leave it out and list the plate in the PR as unverified.

## Official sources by state

Start every state at its row here: it is the state's own gallery, brochure or
plate list. Use these, not image search or collector sites, for the roster,
the reference images and what each plate supports. Record what you used in
`scripts/drawn/README.md`. URLs were found in
search results in Dec 2026; "images" means the page itself shows the plates.
If a URL has moved, search the state DMV's site for the new one and fix the row
in the same PR.

From a cloud session, plain `curl` to state sites can be refused by the egress
proxy (CONNECT 403). Read pages with WebFetch, take images in a real browser
(Claude in Chrome screenshots), or run the download on the Mac mini.

| State | Official source | Notes |
| --- | --- | --- |
| Alabama | https://www.revenue.alabama.gov/license-plates/ (paged `/page/N/`; WP API `/wp-json/wp/v2/license-plates?per_page=100`) | 20 drawn. Images on each plate page; `/media` API is 403 |
| Alaska | https://dmv.alaska.gov/vehicle-services/license-plates | All 40 drawn. Images and eligibility on one page; 403 to scripts, use a browser |
| Arizona | https://azmvdnow.gov/plates | All 101 drawn. azdot.gov is Cloudflare-blocked; images via browser |
| Arkansas | https://www.dfa.arkansas.gov/office/motor-vehicle/specialty-plates-placards/ | 20 drawn. Cloudflare-blocked; browser screenshots only |
| California | https://www.dmv.ca.gov/portal/vehicle-registration/license-plates-decals-and-placards/license-plates/special-interest-special-license-plates/ | All 28 drawn, six of them older designs still on the road. Static HTML, small images; eligibility in REG 17A and chapter 21 of the DMV's procedures manual |
| Colorado | https://dmv.colorado.gov/group-special-license-plates-new | All 119 drawn. Images; plus `/license-plates-military`, `/license-plates-alumni`, `/other-license-plates` and `/standard-license-plates`. Cloudflare-blocked to scripts, use a browser |
| Connecticut | https://portal.ct.gov/dmv/vehicle-services/get-vanity-special-plates | All 68 drawn. Static HTML, one page per plate with images |
| Delaware | https://citizen.dmv.de.gov/VehicleServices/tags/specialty-plates/index.shtml | All 153 drawn. Background, organizational, educational and military galleries |
| District of Columbia | https://dmv.dc.gov/service/specialty-vehicle-tags | All 18 drawn. Images and fund for each tag |
| Florida | FLHSMV license plate brochure PDF (HSMV 80003, rev. Dec 2026); https://services.flhsmv.gov/specialtyplates/ | All 187 drawn. Who can get the military plates is in Fla. Stat. 320.089 to 320.0894. services.flhsmv.gov blocked from the cloud |
| Georgia | https://mvd.dor.ga.gov/motor/plates/PlateSelection.aspx | All 246 drawn. Static HTML, `PlateDetails.aspx?PlateCode=XX` |
| Hawaii | https://www.honolulu.gov/csd/special-plates/ and https://vrl.hawaiicounty.gov/motor-vehicle-registration/specialty-license-plates | All 25 drawn. Plates are issued by the counties; take only designs offered in every county. Organization plates are shown as the decal alone |
| Idaho | https://apps.itd.idaho.gov/Apps/Fund/Dealer/InteractivePlateProgramsGuide/LaunchPlateGuide.html | All 62 drawn. ITD's interactive special plate guide, linked from https://itd.idaho.gov/dmv/registrations-plates-titles/license-plates/ |
| Illinois | https://www.ilsos.gov/departments/vehicles/license-plate-guide.html | All 127 drawn. robots.txt blocks scripts; use a browser. One page per plate, plus collegiate, military, Pan-Hellenic and sporting series pages |
| Indiana | https://www.in.gov/bmv/registration-plates/license-plates-overview/license-plate-designs/ | All 136 drawn. Gallery with images; the plate list and military pages beside it give fees and eligibility |
| Iowa | https://iowadot.gov/registration-plates/license-plates/personalized-specialty-plates | All 84 drawn. Links each plate's page on ia.iowadot.gov |
| Kansas | https://ksrevenue.gov/dovplates.html | 71 drawn; Bronze Star, Silver Star and Chiefs await images. No images on the list; each plate links its own page. Wildlife plates: https://www.ksoutdoors.gov/about-kdwp/distinctive-license-plates (browser only) |
| Kentucky | https://secure2.kentucky.gov/kytc/plates/web/ | All 151 drawn. KYTC Plate List app; JSON endpoints in `scripts/drawn/README.md` |
| Louisiana | https://expresslane.dps.louisiana.gov/SpecialPlatesPublic/SpecialPlates1.aspx | All 228 drawn. OMV special plates list; overview at https://expresslane.la.gov/omv/vehicles/plates/special-personalized-plates |
| Maine | https://www.maine.gov/sos/bmv/vehicles/specialty-plates | All 20 drawn. One page per plate, plus the veteran plate page |
| Maryland | https://mva.maryland.gov/title-registration/license-plates/organizational-license-plates/view-all-organizational-plates | 764 drawn; 30 show "Plate Coming Soon" and 5 show the wrong image. Plus https://mva.maryland.gov/title-registration/license-plates/specialty-personalized-license-plates and the military list, see `scripts/drawn/README.md` |
| Massachusetts | https://www.mass.gov/doc/passenger-plates-manual-0/download | All 53 drawn. RMV Passenger Plates Manual, images and beneficiaries; 403 to scripts, use a browser |
| Michigan | https://www.michigan.gov/sos/vehicle/license-plates/special-cause-fundraising-options | All 84 drawn. Images; plus the standard, legacy, university, organization, military and historical pages beside it |
| Minnesota | https://dps.mn.gov/divisions/dvs/vehicle/license-plates/specialized-license-plates | All 93 drawn. Images; brochure https://assets.dps.mn.gov/files/dvs/dvs-special-license-plates-brochure.pdf |
| Mississippi | https://www.dor.ms.gov/motor-vehicle/available-license-plates/specialty-license-plates | All 230 drawn. DOR specialty plate list; see `scripts/drawn/README.md` |
| Missouri | https://dor.mo.gov/motor-vehicle/plates/personalized-specialty.html | 154 of 158 drawn (owner marked complete). Plate chart PDF: https://dor.mo.gov/motor-vehicle/plates/documents/SpecialtyPlateChart.pdf; images from the page's preview widget, see `scripts/drawn/README.md` |
| Montana | https://mvdmt.gov/license-plate-lookup/type-plate-sponsored/ | All 262 drawn. Images, paged (`/page/N`), plus the collegiate, military and standard types beside it; 403 to scripts, use a browser |
| Nebraska | https://dmv.nebraska.gov/dvr/specialty-plates | 65 drawn; three Military Honor plates await images. One page per plate with its image and fund; list PDF https://dmv.nebraska.gov/sites/dmv.nebraska.gov/files/doc/dvr/plates/2023_Series_Plates.pdf |
| Nevada | https://dmv.nv.gov/platesmain.htm | All 74 drawn. One list with images and a details panel per plate; robots.txt disallows Claude's crawlers, don't script it |
| New Hampshire | https://www.dmv.nh.gov/vehicles-boats-and-titles/plate-types | 9 drawn; Decal Plate awaits an image. 403 to scripts, use a browser. Moose Plate program https://www.mooseplate.com/ |
| New Jersey | https://www.nj.gov/mvc/vehicles/dedicated.htm | All 113 drawn. Static HTML; plus https://www.nj.gov/mvc/vehicles/organizational.htm and the sport, military and professional pages, see `scripts/drawn/README.md` |
| New Mexico | https://www.mvd.newmexico.gov/vehicles/license-plates/ (category pages) and https://www.mvd.newmexico.gov/chapter-7-special-plates/ | All 64 drawn, with the turquoise Centennial plate from https://www.mvd.newmexico.gov/standard-plates/. Images inline, static HTML |
| New York | https://dmv.ny.gov/plates/picture-plates?page=0 | All 213 drawn. Images, paged `?page=N` (0 to ~15); plus https://dmv.ny.gov/plates/professional-custom-plates |
| North Carolina | NCDMV Special Registration Plate Guidebook PDF (milvets.nc.gov/documents/mvr-33a-and-special-plates-guidebook/open, Mar 2025) | 208 of 209 drawn; Coastal Conservation Association lapsed and has no image. No public web gallery; fee recipients in G.S. 20-81.12 |
| North Dakota | https://apps.nd.gov/dot/mv/mvrenewal/plateSearch.htm | All 44 drawn. Plate search with an image of every plate; also https://www.dot.nd.gov/motor-vehicle/license-plates and N.D.C.C. 39-04 |
| Ohio | https://www.bmv.ohio.gov/vr-sp-geninfo.aspx | All 367 drawn. BMV gallery with images, fees and code sections; military plates at https://www.bmv.ohio.gov/military-license-plates.aspx, see `scripts/drawn/README.md` |
| Oklahoma | https://oklahoma.gov/content/dam/service-oklahoma/Documents/mv-forms/SpecialtyPlatesCatalog.pdf | All 256 drawn. Service Oklahoma catalog PDF; page https://oklahoma.gov/service/all-services/auto-vehicle/specialty-plates.html |
| Oregon | https://www.oregon.gov/odot/dmv/pages/vehicle/plates.aspx | All 52 drawn. Images are in the plate manual PDF https://www.oregon.gov/odot/Forms/DMV/6726.pdf |
| Pennsylvania | https://www.pa.gov/services/dmv/apply-for-specialty-registration-plates | 425 drawn; 27 organization plates await images. Coveo search widget; POST recipe in `scripts/drawn/README.md` |
| Rhode Island | https://dmv.ri.gov/registrations-plates-titles/license-plates/charity-plates/currently-production | All 29 drawn. 403 to scripts, use a browser; plus the state and military plate pages |
| South Carolina | https://dmv.sc.gov/vehicle-owners/registration/plate-gallery | All 233 drawn. SCDMV plate gallery, static HTML with images and fee text; see `scripts/drawn/README.md` |
| South Dakota | https://dor.sd.gov/individuals/motor-vehicle/cars-trucks-vans/personalized-specialty-plates/ | 56 drawn; Yankton Sioux Tribe Veteran and the organization decal plate await images. Plus the veteran/tribal/active duty and specialty military pages beside it |
| Tennessee | https://www.tn.gov/revenue/title-and-registration/license-plates/available-license-plates.html (one page per plate) | All 206 drawn. List is plain JSON (`plates-gallery-search/plates.json`); see `scripts/drawn/README.md` |
| Texas | https://www.myplates.com/design/personalized/passenger/black-white-premium-embossed | 531 of 535 drawn (4 have no image yet). My Plates, TxDMV's official specialty plate vendor ("View all Designs"), see `scripts/drawn/README.md`; TxDMV: https://www.txdmv.gov/motorists/license-plates |
| Utah | https://dmv.utah.gov/plates/license-plates/ | All 71 drawn. One page per plate with image and contribution; 403 to scripts, use a browser |
| Vermont | https://dmv.vermont.gov/registrations/license-plates/specialty-plates | All 30 drawn. Static HTML; plus the military and veteran plate page |
| Virginia | https://www.dmv.virginia.gov/vehicles/license-plates/search?page=N | All 258 drawn. Static HTML, 35 pages; category filter in `scripts/drawn/README.md` |
| Washington | https://dol.wa.gov/vehicles-and-boats/license-plates/get-custom-plates/special-design-plates | All 68 drawn. Static HTML, one page per plate with image, fees and beneficiary |
| West Virginia | https://dmv.wv.gov/license-plate-collection-special-plates | All 96 drawn. Four collection pages (associations, colleges, general interest, military), one page per plate; see `scripts/drawn/README.md` |
| Wisconsin | https://wisconsindot.gov/pages/dmv/vehicles/title-plates/special-list.aspx | All 68 drawn. One page per plate; campus and military plates show only the logo or decal |
| Wyoming | https://dot.state.wy.us/home/titles_plates_registration/specialty_plates.html | 22 drawn. Did not load in Dec 2026; images at https://www.uwyo.edu/transportation/parking/licenseplateformat-wyspec.html, text at https://www.plattecountywyoming.com/specialty-plates |

Other U.S. stack (territories, federal, diplomatic, tribal): 61 drawn. Standard
plates are rows in `us-other-issuers-imp.csv`; the rest are in the specialty CSV
under the same `state` value, with a tribal plate's name starting with its
nation. Sources are GSA's U.S. Government license plates guide, the State
Department's plate chart, WisDOT's tribal plate page, Washington State Patrol's
plate guide and each nation's tag office, all listed in
`scripts/drawn/README.md`. The territories have no galleries, so use the
Wikipedia "Vehicle registration plates of <issuer>" article and its photos.

Canada: 145 drawn. Rows are in `ca-specialty-plates-imp.csv`, with the same
columns and `country` set to `Canada`; everything else in this procedure is
the same. Nunavut offers no specialty plates.

| Province or territory | Official source | Notes |
| --- | --- | --- |
| Alberta | https://www.alberta.ca/licence-plates | All 6 drawn. One page per plate with its image |
| British Columbia | https://www.icbc.com/vehicle-registration/licence-plates | All 6 drawn |
| Manitoba | https://www.mpi.mb.ca/specialty-plates-member/ | All 19 drawn. Manitoba Parks loon plate due spring 2027 |
| New Brunswick | https://nbwtf.ca/ | 5 drawn; Firefighter awaits an image |
| Newfoundland and Labrador | https://www.gov.nl.ca/motorregistration/vehicle-ownership/plates/ | Veteran drawn; Fire Fighter awaits an image |
| Northwest Territories | https://www.idmv.inf.gov.nt.ca/Vehicles/Licence-Plate/Order-a-veteran-licence-plate | Veteran, the only one, drawn |
| Nova Scotia | https://novascotia.ca/sns/access/drivers/support-our-troops-licence-plate.asp | All 12 drawn. One page per plate; three have no image, see `scripts/drawn/README.md` |
| Ontario | https://www.ontario.ca/page/choose-licence-plate-graphic | All 70 drawn, with the Green Licence Plate from its own page |
| Prince Edward Island | https://www.princeedwardisland.ca/en/publication/types-of-pei-license-plates | All 14 drawn. Every design on one page |
| Quebec | https://saaq.gouv.qc.ca/en/vehicle-registration/registering-vehicle/veterans-licence-plate | Both drawn, with the electric vehicle plate from the page beside it |
| Saskatchewan | https://sgi.sk.ca/personalized-plates | All 8 drawn |
| Yukon | https://yukon.ca/en/veteran-plate-eligibility-application | Veteran, the only one, drawn |

Mexico: 42 drawn. Rows are in `mx-specialty-plates-imp.csv`, with the same
columns and `country` set to `Mexico`. There are no cause, college or team
plates and no state galleries. Look for four things: the ecological plate
(Vehículo Ecológico), the border-zone plate (Fronteriza) in the northern
states, commemorative plates, and a newer standard design. The federal norm
NOM-001-SCT-2-2016 (dof.gob.mx) sets the layouts and gives each state its
number blocks; https://mexicoplates.moini.net/ has a dated photo of each type
on a page per state (honour its 10-second crawl delay). Its images may not be
reused, so don't commit them to `reference-images/`. Which states still lack an
ecological or border plate is in the progress table in `readme.md`.

## 1. Roster

The roster is every specialty plate on the state's official list (see "What
counts as a specialty plate" above), in the order the official source lists
them:

- Start from the state's existing rows (`grep '^<State>,' us-specialty-plates-imp.csv`,
  `ca-specialty-plates-imp.csv` for a province, or `mx-specialty-plates-imp.csv`
  for a Mexican state).
  Keep every one of them; redraw any stand-ins and add the missing plates.
- Note the list's total and its date in the progress line, so the next session
  knows what is left.
- A plate the state has discontinued but still lets cars keep (a former design)
  is not added unless the owner asks; existing rows for one stay.

## 2. CSV rows in `us-specialty-plates-imp.csv`

Columns: `state,country,design_name,design_description,design_reasoning,stack_order,popularity_rank,info_url,category`.

| Field | Rule |
| --- | --- |
| `state` | Full name, matching `us-license-plates-imp.csv` (`North Carolina`). |
| `country` | `United States`. |
| `design_name` | The state's official plate name. Unique within the state. Existing names never change. |
| `design_description` | The description standard below. |
| `design_reasoning` | Where the facts came from: `Source: <state page or brochure, with date>.` then, only if verified from a source, `Supports: <beneficiary>, per <state page or law>.` Any eligibility rule (`Requires proof of service.`), anything left out and why. Older rows also keep their popularity count here. |
| `stack_order` | 2, 3, 4, ... with no gaps or repeats (1 is the standard plate). Existing rows keep their order; new plates follow in the official list's order. |
| `popularity_rank` | Leave empty on new rows. Don't change existing values. |
| `info_url` | The official website of the organization or program the plate supports (`https://...`): its own page about the plate if it has one, otherwise its home page. For a plate with no beneficiary (a state design such as a 1960s Legacy plate), the state's own page for that plate. Never Wikipedia, a collector site or a link shortener. Check that it loads. |
| `category` | The app section the plate goes in. Pick the first that fits: `military` (service, veterans, medals, families), `responders` (fire, police, EMS), `college`, `school` (K-12), `tribal` (issued for a tribal nation), `government` (officials, consuls), `sports` (teams, racing, golf), `nature` (wildlife, parks, pets, farming), `cause` (health, children, education, arts), `organization` (lodges, sororities, clubs, unions, professions, churches), `design` (state designs, places, history, colours, mottos). The build stops if it is missing. |

Keep the state's rows together, in `stack_order`. The file is UTF-8; quote
fields that contain commas.

### Description standard

The app shows `design_description` under the plate, `design_reasoning` below
it, and `info_url` as a link, so the description is what a player reads. Two
to four plain sentences, under about 450 characters:

1. **What the plate looks like**: the background and its colours, the picture
   and where it sits, the lettering across the top and along the bottom (quote
   the tagline exactly), anything unusual about the serial. Describe the real
   plate as shown on the state's reference, not the drawing.
2. **What it supports**: the organization, school, team or program the extra
   fee goes to, and what that money does, in the state's or the
   organization's words (scholarships, a named trust fund, wildlife grants).
   For an eligibility plate, who can get it (for example, "for Purple Heart
   recipients").

Don't put rank, counts, "specialty plate", "the state publishes no ranking" or
the source in the description. Every statement must come from the state's
page or the organization's own site; if what the money funds can't be
confirmed, say only who sponsors it, and list the plate as unverified in the
PR. Example (California, Coastal Commission Whale Tail):

> A whale's tail rises from deep blue ocean water under a pale sky, with
> "Protect Our Coast & Ocean" along the bottom. Fees fund the California
> Coastal Commission's Whale Tail Grants for coastal and marine education and
> the State Coastal Conservancy's work to restore the coast.

## 3. Reference images

- Take them from the state's row in "Official sources by state" above: one
  official gallery, brochure PDF or plate pages per state; avoid per-plate
  searching. Image search, collector sites and Wikipedia/Commons
  (standard and vintage plates only) have not worked.
- Save them in the repo as you work, in `reference-images/<state>/` (lower
  case, hyphens for spaces), numbered in roster order
  (`000.jpg`, `001.jpg`, ...), next to a `roster.json`:
  `[{"design": "<design_name exactly as in the CSV>"}, ...]`.
- From a PDF, crop each plate by its caption (PyMuPDF) at 300 dpi. From a
  browser, screenshot and crop to 600x300.
- Commit them with the batch. A redraw starts from these files, with no new
  research.

## 4. Drawing

Each state has a module `scripts/drawn/<abbr>.py` (big states split by theme:
`fl_base.py` for the shared base, then `fl_campus.py`, `fl_wild.py` ...). Copy the shape of an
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
  silhouette there when a second plate could use it. College marks and military
  medals repeat from state to state: reuse the drawing in `honors.py`,
  `medals.py`, `insignia.py`, `varsity.py`, `mascots.py`, `clubs.py` (veterans'
  groups, service clubs, lodges), `sports.py` or `flora.py` unless the state's
  image is clearly different.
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
   migration (`migrations/0NN_<short_name>.sql`; it is `None` between batches
   so a rebuild can't rewrite a migration on `main`, and goes back to `None`
   once the batch is merged), set `STACK_SQL_STATES` to
   the states this batch changed (the migration carries only their rows, so
   it never rewrites other states), and rewrite `STACK_SQL_HEADER` for this
   batch (states, source, which plates) with the right `psql` line. The
   migration is one statement with no temporary table, so it also works
   pasted into a SQL client. Since 015; migrations up to 014 carried every
   state.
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

- Update the state's row in the table under "Specialty plate progress" in
  `readme.md`. Notes: how many drawn out of the official list's total (and the
  list's date), the migration numbers, and what was left out. Tick **All
  drawn** (✅) only when every plate on the list is drawn; until then it stays
  ⬜ and the notes name what is left. Tick **Described** only when every plate
  in the state's stack meets the description standard and has an `info_url`;
  untick it if the PR adds plates without that.
- Add a line for the state under "What worked so far" in
  `scripts/drawn/README.md`: where the data and images came from, including
  what was blocked.
- Branch from an up-to-date `main`: the session's assigned branch if it has
  one, otherwise `feature/<state>-plate-art`. If an earlier plate PR is still
  open, the owner prefers adding the new state to it, in its one migration,
  over stacking PRs; ask if unsure.
- PR title: `Draw <State>'s specialty plates` (or `... <category> plates` for
  a batch). Body: what was added (a table of plates, or grouped counts for big
  batches), how many of the state's total are now drawn, sources and dates,
  any plate whose description could not be verified, what was left out and
  why, any renamed-on-paper
  rows mapped to existing names, and a Migration section with
  `psql -d platefind_db -f migrations/0NN_<name>.sql` (new file; earlier ones
  untouched). Then a Checks section (build regenerated cleanly, compare sheets
  reviewed, check_state clean).
- The owner runs the SQL after merging; the API needs no deploy for data.
