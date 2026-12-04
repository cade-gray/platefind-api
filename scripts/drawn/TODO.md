# Specialty plate redraw: state-by-state checklist

Every US state's stack in PlateFind should hold its **20 most common specialty
plates**, each **drawn by hand against an official reference image**. The
first theme-composed stand-ins in `scripts/specialty_plates.py` didn't look
like the real plates. Tennessee, Florida, Virginia, North Carolina,
Pennsylvania, Alabama, Arkansas, Georgia, California and Arizona are done the new way. Work one or two states per
branch and PR.

## What every state needs

1. **Roster: the top 20 specialty plates.**
   - Rank by the state's own numbers: active registrations or sales from the DMV,
     revenue department or a state dashboard. Fall back to news reports that cite
     the state. Use the newest data, and note its date and source in
     `design_reasoning`.
   - Leave out standard-issue plates (those are in `us-license-plates-imp.csv`),
     disability plates and fleet, dealer or government plates.
   - **Never rename an existing row.** Production matches rows on
     (state, country, design_name), and users' found-plate progress is keyed to
     those rows. Add new plates and redraw existing ones; don't delete or rename.
   - When no ranking is published, pick the plates the state names as most
     popular and leave `popularity_rank` empty (unranked).
2. **CSV rows** in `us-specialty-plates-imp.csv`:
   - `stack_order` runs 2, 3, 4, ... (1 is the standard plate).
   - `popularity_rank` counts the standard plate as #1, so the top specialty
     plate is 2. Leave it empty when the state publishes no ranking.
   - `design_description`: what the plate is, plus its rank and count.
     `design_reasoning`: the source and date.
3. **Reference images from an official source**: the DMV gallery, plate
   brochure PDF or plate pages. Save them numbered (`000.jpg`, ...) next to a
   `roster.json` (`[{"design": ...}]`) in a scratch folder.
4. **Drawing.** Put each plate in `scripts/drawn/<abbr>.py` using the kit
   (`kit.py`), shared silhouettes (`shapes.py`) and `@drawn(state, design)`.
   Then register the module with an import in `drawn_spec()` in
   `scripts/specialty_plates.py`.
   - Match the reference's background colours and gradient, header lettering
     (font style, colour, placement), picture and its position, tagline, serial
     colour and layout. Include the state's quirks: Tennessee's stacked letters,
     Florida's split serials and DECAL box, the decal corners.
   - **Never trace logos or trademarks.** Team, school and charity marks become
     plain lettering in the school's colours or a generic shape (a generic
     gator, a basketball with flame, a pirate flag, a castle). Real people
     become anonymous figures.
   - Gradient and clip ids come from the kit and are prefixed with the slug;
     don't hand-write ids.
5. **Check every drawing against its reference** with
   `python3 scripts/drawn/compare.py <roster.json> <imgdir> <out.html> <State> [first] [count]`,
   then screenshot the HTML and fix anything that doesn't read as the same plate.
6. **Regenerate.** Point `STACK_SQL_PATH` in `scripts/build_plate_svgs.py` at
   the next migration number, update the header note, then run
   `python3 scripts/build_plate_svgs.py`.
   - Migrations 005, 006 and 007 already ran in production. Never edit or
     regenerate an old migration; each batch gets a new file (008, 009, ...),
     and each one is a full idempotent upsert.
   - Never hand-edit generated SQL or SVGs.
7. **Branch, PR, migration.** Branch from an up-to-date `main`
   (`feature/<state>-plate-art`). The PR lists the roster with counts, the
   sources and any gaps, and gives the `psql -d platefind_db -f migrations/NNN_*.sql`
   line. The owner runs the SQL; the app needs no deploy.

## Finding data and images cheaply

- Respect site blocks. If a server refuses automated downloads (Virginia's
  ActiveVehicleRegistrations.pdf returns 403), don't work around it; use
  another source.
- What worked so far:
  - Tennessee: Tableau dashboard (`data.tn.gov`), whose bootstrap JSON lists plate
    names; the plate gallery at tn.gov lists every plate with an image. Per-plate
    counts only show on hover, so only six plates are ranked.
  - Florida: the `services.flhsmv.gov/specialtyplates` Excel export of active
    plates (truncated after "Tampa Bay"), and the FLHSMV brochure PDF, with
    crops cut by caption in PyMuPDF. The Oct 2026 brochure (FLORIDA LICENSE PLATES, 27 pages)
    embeds each plate as its own image, so match each 10pt SourceSansPro-Semibold
    caption to the image just above it and render that clip at 300 dpi. Its OCR
    text has typos ("Oficers", "Sherifs", "Mofitt"): fix names by hand. The
    cloud proxy refuses services.flhsmv.gov (403).
  - Virginia: `dmv.virginia.gov/vehicles/license-plates/search?page=N` is static
    HTML with every plate's name and image (about 34 pages). Its counts report PDF
    refuses automated downloads.
  - North Carolina: no web gallery (it's behind the myNCDMV sign-in), but NCDMV's
    Special Registration Plate Guidebook PDF (milvets.nc.gov, March 2025) has
    every plate. Crop the image under each heading. Many images stack three
    versions (First in Flight, First in Freedom, In God We Trust bases); take
    the top band.
  - Pennsylvania: pa.gov's plate search is a Coveo widget. POST to
    `/cv-pxy/rest/search/v2?organizationId=commonwealthofpennsylvaniaproductiono8jd9ckm`
    from the page with `numberOfResults: 500` to get all 462 plates, each with an
    image URL (`copapwpimage`) and category. Encode spaces in the image URLs.
  - Alabama: revenue.alabama.gov's WordPress REST API lists every plate
    (`/wp-json/wp/v2/license-plates?per_page=100`, 405 plates), but its `/media`
    endpoint returns 403. Each plate's public page (`/license-plates/<slug>/`)
    links the image in several sizes; take the `-1024x` one. Counts aren't on the
    site: the Montgomery Advertiser and Bama Buzz (Mar 2026) printed the FY2025 list.
  - Arkansas: dfa.arkansas.gov sits behind Cloudflare and refuses automated downloads (403;
    dfa-site.ark.org and agfc.com too), but the gallery
    (`/office/motor-vehicle/specialty-plates-placards/?sf_paged=N`, 7 pages) and detail
    pages (`/specialty-plates/<slug>/`) load in a real browser. The references were
    taken there as screenshots and cropped to 600x300.
  - Georgia: the DOR's plate list (`mvd.dor.ga.gov/motor/plates/PlateSelection.aspx`) is static HTML
    linking every plate's `PlateDetails.aspx?PlateCode=XX` page, which shows the image
    (`images/2004/XX_Large.jpg`, 432x216) and the eligibility rules. DOR publishes no counts;
    SIXT (via WSB-TV) and the AJC (July 2025) printed figures from DOR data.
  - California: the DMV's Special Interest License Plates page (dmv.ca.gov) is static HTML with
    every plate's image in `/portal/uploads/`. Most are only 150px wide; Breast Cancer and Snoopy
    have larger files.
  - Arizona: azdot.gov is behind Cloudflare and refuses automated downloads (the top-10 blog posts
    and the plate pages). The official gallery is ADOT's MVD Now app (`azmvdnow.gov/plates`); its
    images were captured in a real browser. The blog posts give rank order only, never counts.
  - Wikipedia and Commons have standard and vintage plates only, almost never
    specialty plates.
- What didn't work: image search (results ignored the plate name), plate
  collector sites (serial formats only) and DMV media APIs (blocked).
- Prefer one official gallery or brochure per state over per-plate searching.

## States

- [x] **Alabama**: 20 drawn (migration 008, with VA, NC, PA, AR, GA, CA and AZ). Ranked by Dept. of Revenue FY2025 registrations (Oct 2024 to Sep 2025, via the Montgomery Advertiser and Bama Buzz, Mar 2026), God Bless America 1,133,892 down to UAB 5,279. Disabled Veteran (81,619) and Firefighter (26,509, membership) are left out.
- [ ] **Alaska**: 3 plates now, theme-composed stand-ins.
- [x] **Arizona**: 20 drawn (migration 008, with VA, NC, PA, AL, AR, GA and CA). Ranks 2-11 follow ADOT's 2025 top 10 (published Jan 2026), which gives the order only, no counts. The other ten (University of Arizona, Golden Rule, In God We Trust, NAU, Diamondbacks, Suns, Mercury, Pet Friendly, Pink Ribbon, Conserving Wildlife) are unranked; they come from ADOT's 2022-2024 top-10 lists and the most visible sponsors.
- [x] **Arkansas**: 20 drawn (migration 008, with VA, NC, PA, AL, GA, CA and AZ): the 7 existing plates plus State Parks, Buffalo River, Committed To Education, In God We Trust, Choose Life, Susan G. Komen, Autism Awareness, Support Our Troops, UCA, Arkansas Tech, Harding, Cattlemen's Foundation and Agricultural Education (FFA). Unranked apart from the old ranks: Arkansas publishes no current counts (newest are 2018 DFA sales via AP: Razorbacks 37,391, Ducks Unlimited 7,492). The Game and Fish row is drawn as the 2026 painted bunting design.
- [x] **California**: 14 drawn, every special interest plate the DMV sells (migration 008, with VA, NC, PA, AL, AR, GA and AZ). Unranked: the DMV publishes no per-plate counts (its Statistics for Publication PDF has none); SIXT (July 2025) named 1960s Legacy the most popular. Added Have a Heart, Be a Star, Help Our Kids; the Environmental plate is the standard personalized plate and is left out.
- [ ] **Colorado**: 19 plates now, theme-composed stand-ins.
- [ ] **Connecticut**: 10 plates now, theme-composed stand-ins.
- [ ] **Delaware**: 1 plate now, theme-composed stand-ins.
- [ ] **District of Columbia**: 0 plates now, theme-composed stand-ins.
- [x] **Florida**: all 150 specialty plates drawn. The top 20 came in PR #9 (migration 007); the other 130 (every plate in the FLHSMV brochure rev. Oct 2026: collegiate, wildlife, military, sports, causes and the Divine Nine) in migration 009, unranked. Over the 20 cap by request. Drawings in `fl.py`, `fl_college.py`, `fl_nature.py` and `fl_causes.py`. Military-service, government, disability and fleet plates (brochure pages 15-23) are left out.
- [x] **Georgia**: 20 drawn (migration 008, with VA, NC, PA, AL, AR, CA and AZ). Ranked by July 2025 counts from DOR data: exact figures from SIXT (via WSB-TV, Sep 2025) for the top nine, University of Georgia 77,053 down to Appalachian Trail 10,478, then the AJC's rounded figures (July 2025) from the Falcons (about 10,000) to the University of Tennessee (2,500). Emergency Medical Technicians (about 3,500) is left out because it needs EMT certification.
- [ ] **Hawaii**: 5 plates now, theme-composed stand-ins.
- [ ] **Idaho**: 5 plates now, theme-composed stand-ins.
- [ ] **Illinois**: 4 plates now, theme-composed stand-ins.
- [ ] **Indiana**: 4 plates now, theme-composed stand-ins.
- [ ] **Iowa**: 10 plates now, theme-composed stand-ins.
- [ ] **Kansas**: 19 plates now, theme-composed stand-ins.
- [ ] **Kentucky**: 5 plates now, theme-composed stand-ins.
- [ ] **Louisiana**: 10 plates now, theme-composed stand-ins.
- [ ] **Maine**: 12 plates now, theme-composed stand-ins.
- [ ] **Maryland**: 3 plates now, theme-composed stand-ins.
- [ ] **Massachusetts**: 6 plates now, theme-composed stand-ins.
- [ ] **Michigan**: 19 plates now, theme-composed stand-ins.
- [ ] **Minnesota**: 11 plates now, theme-composed stand-ins.
- [ ] **Mississippi**: 7 plates now, theme-composed stand-ins.
- [ ] **Missouri**: 19 plates now, theme-composed stand-ins.
- [ ] **Montana**: 6 plates now, theme-composed stand-ins.
- [ ] **Nebraska**: 9 plates now, theme-composed stand-ins.
- [ ] **Nevada**: 11 plates now, theme-composed stand-ins.
- [ ] **New Hampshire**: 3 plates now, theme-composed stand-ins.
- [ ] **New Jersey**: 19 plates now, theme-composed stand-ins.
- [ ] **New Mexico**: 3 plates now, theme-composed stand-ins.
- [ ] **New York**: 15 plates now, theme-composed stand-ins.
- [x] **North Carolina**: 20 plates, 18 drawn (migration 008, with VA, PA, AL, AR, GA, CA and AZ). Unranked except the four old ranks. Coastal Conservation Association and Acrocanthosaurus (2025) aren't in the March 2025 guidebook, so they keep their stand-ins until a reference turns up.
- [ ] **North Dakota**: 1 plate now, theme-composed stand-ins.
- [ ] **Ohio**: 15 plates now, theme-composed stand-ins.
- [ ] **Oklahoma**: 11 plates now, theme-composed stand-ins.
- [ ] **Oregon**: 13 plates now, theme-composed stand-ins.
- [x] **Pennsylvania**: 21 drawn (20 plus the older river otter Wild Resources design, by request) (migration 008, with VA, NC, AL, AR, GA, CA and AZ). Unranked: PennDOT publishes no counts. Most plates are on the 2025 Liberty Bell base; four keep the blue-band base.
- [ ] **Rhode Island**: 5 plates now, theme-composed stand-ins.
- [ ] **South Carolina**: 5 plates now, theme-composed stand-ins.
- [ ] **South Dakota**: 2 plates now, theme-composed stand-ins.
- [x] **Tennessee**: 102 drawn (PR #8, migration 006). Over the 20 cap; trim later if wanted.
- [ ] **Texas**: 12 plates now, theme-composed stand-ins.
- [ ] **Utah**: 11 plates now, theme-composed stand-ins.
- [ ] **Vermont**: 3 plates now, theme-composed stand-ins.
- [x] **Virginia**: 21 drawn (20 plus Radford University, by request) (migration 008, with NC, PA, AL, AR, GA, CA and AZ). No current ranking is published, so all 20 are unranked; 2019 counts are in the descriptions.
- [ ] **Washington**: 8 plates now, theme-composed stand-ins.
- [ ] **West Virginia**: 8 plates now, theme-composed stand-ins.
- [ ] **Wisconsin**: 10 plates now, theme-composed stand-ins.
- [ ] **Wyoming**: 10 plates now, theme-composed stand-ins.
- [ ] **Other U.S. stack** (`us-other-issuers-imp.csv`): D.C. first, then Puerto Rico, Guam, USVI, N. Mariana Islands, American Samoa, U.S. Government, Diplomatic, Tribal. Draw each from its issuer's current plate.
