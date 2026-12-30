# Drawn specialty plates

Every US state's stack in PlateFind should hold **every specialty plate the
state offers** (county plates excluded), each **drawn by hand against an
official reference image**, with a description of the design and what it
supports plus a link to the organization (see the skill's description
standard). There is no top 20 and no ranking. The
first theme-composed stand-ins in `scripts/specialty_plates.py` didn't look
like the real plates, so this folder replaces them state by state.

- **How to draw a state:** follow the procedure in
  [`.claude/skills/draw-specialty-plates/SKILL.md`](../../.claude/skills/draw-specialty-plates/SKILL.md).
  Claude sessions in this repo load it as the `draw-specialty-plates` skill.
- **Which states are done:** the table under
  [Specialty plate progress](../../readme.md#specialty-plate-progress) in the
  repo readme.
- **Where each state's data and images came from:** below. Add a line for
  every state you finish.

| File | What it is |
| --- | --- |
| `kit.py` | Drawing kit: `Kit`, the `@drawn(state, design)` registry, primitives and fonts |
| `shapes.py` | Reusable silhouettes, each in its own local box |
| `emblems.py`, `badges.py`, `insignia.py`, `greek.py` | Seals, badges, service emblems and medals, Greek letter crests |
| `honors.py`, `medals.py` | Unit patches, academy crests and service medals shared by Kentucky and Texas; use these before drawing a new one |
| `clubs.py` | Veterans' groups, service clubs, unions and lodges that repeat from state to state (Kiwanis, Lions, Freemasons, Knights of Columbus ...) |
| `mascots.py`, `varsity.py`, `sports.py` | Mascots, block-letter marks, and helmets, balls and script lines for team plates |
| `fauna.py`, `flora.py` | Wildlife and scenery; flowers, fruit, leaves and pond life |
| `motifs.py`, `lettering.py`, `dies.py` | Small cause symbols, fitted lettering, embossed serial dies |
| `<abbr>.py` | One module per state (big states are split by theme, with the shared base in `<abbr>_base.py` for Florida and North Carolina) |
| `can.py`, `can_*.py` | Canada: shared motifs, then Ontario (two files), Manitoba, the west with Quebec and the territories, and the Atlantic provinces |
| `mex.py`, `mex_*.py` | Mexico: shared pieces, then the World Cup (`mex_cup.py`), ecological (`mex_eco.py`), border-zone (`mex_border.py`) and newer standard (`mex_new.py`) plates |
| `compare.py` | Side-by-side sheets of reference images and drawings |
| `check_state.py` | Pre-PR check of one state's CSV rows, drawings and serials |

Reference images are in `reference-images/<state>/` at the top of the repo,
numbered in the order of the `roster.json` beside them (Kentucky, Texas, Ohio,
New Jersey, West Virginia, New York, Maryland, the six New England states, Delaware and
the District of Columbia, Indiana, Wisconsin, Illinois, Michigan, Minnesota, Iowa, North Dakota, South
Dakota, Colorado, Kansas, Nebraska, Wyoming, New Mexico, Arizona, Utah, Nevada,
Montana, Idaho, Washington, Alaska, Hawaii, Oregon, California, Florida, North Carolina, Canada's provinces and territories and Puebla so far; add each state you draw).

## Finding data and images cheaply

- Respect site blocks. If a server refuses automated downloads (Virginia's
  ActiveVehicleRegistrations.pdf returns 403), don't work around it; use
  another source.
- What worked so far:
  - California: one static DMV page (`dmv.ca.gov/.../license-plates/special-interest-special-license-plates/`, "Choosing
    Your License Plate") shows every special interest and special plate with plain-download images (mostly 154x78; the
    49ers sample is 1024x520). It has no text about the plates: eligibility for the special recognition plates is on
    page 3 of REG 17A (`dmv.ca.gov/portal/file/special-recognition-license-plate-application-reg-17a-pdf/`), and the
    49ers plate's beneficiaries are in the team's own release on 49ers.com (49ersplates.com refuses scripted requests).
    Nothing on dmv.ca.gov was blocked in Dec 2026. Special recognition plates link the DMV page (no beneficiary).
  - Missouri: the roster is the DOR's plate chart PDF (`dor.mo.gov/motor-vehicle/plates/documents/SpecialtyPlateChart.pdf`, 181 rows,
    with each plate's requirement, fee and RSMo section). Images come from the Preview Specialty Plates widget on
    `dor.mo.gov/motor-vehicle/plates/personalized-specialty.html`: its `platescript.js` maps each plate to
    `dor.mo.gov/motor-vehicle/plates/images/<code>.gif` (302x151, about 1:1 with the frame), plain downloads, nothing blocked.
    Don't Tread on Me is only on plates4u (`sa.dor.mo.gov/mv/plates4u/Images/DontTreadOnMe.jpg`). What each plate supports is
    in its statute on `revisor.mo.gov/main/OneSection.aspx?section=301.xxx` (the chart drops trailing zeros: 301.304 is
    301.3040); plates under 301.3150 only name the sponsor. St. Louis Community College's plate has no image on the DOR or
    its own site. By Dec 21, 2026 the widget had added Wilson's Creek (`wilcreek.gif`); Korea Defense Service Medal, Retired Merchant
    Marine and St. Louis Community College still have no image code. The Wilson's Creek foundation's site doesn't resolve, so
    that plate links the park's NPS page. Several org sites (momason.org, missourinurses.org) don't answer curl but are their official sites.
  - West Virginia: `dmv.wv.gov/license-plate-collection-special-plates` links four static collection pages
    (`/special-plates-associations-and-organizations`, `-colleges-and-universities`, `-general-interest`, `-military`,
    101 entries in Dec 2026). Their images are only 183x94, but every plate on the list except four newer ones (Medal of
    Valor, Gas & Oil, Hoops, Realtors) is in the DMV's plate poster PDF
    (`webapps.transportation.wv.gov/.../DMVFormSearch/PLATE-POSTERS.pdf`, 3 pages, ~430px images): match each caption
    span to the image above it and render the clip at 300 dpi. Each plate's own page (`/node/N` links on the collection
    pages) gives eligibility, fee and serial format, but never what the fee funds; WV Code 17A-3-14b to 14h (special
    plates) names only the wildlife plates' Nongame Wildlife Fund. Nothing was blocked, but dmv.wv.gov and
    code.wvlegislature.gov answer slowly (up to two minutes a page). Drawings are in `wv.py` (frames and general
    interest), `wv_orgs.py` and `wv_military.py`. Plates with no sponsor site link their DMV page.
  - South Carolina: the SCDMV plate gallery (`dmv.sc.gov/vehicle-owners/registration/plate-gallery`) is one static
    HTML page with 239 `<article class="plate gridder-list">` entries, each with a category list, an 800x400 PNG
    (`data-src` under `/sites/scdmv/files/media/Images/Plates/...`) and the eligibility, fee and beneficiary text.
    Nothing was blocked in Dec 2026. Where the gallery names no recipient, the plate's own article in S.C. Code
    Title 56 ch. 3 (`scstatehouse.gov/code/t56c003.php`) often does: colleges get $40 of the $70 fee for academic
    scholarships (56-3-3710); Lions, Shriners and Blackout fees go to the State Highway Fund. Drawings are in `sc.py`
    (frame, serial layouts, state designs), `sc_military.py`, `sc_college.py` and `sc_orgs.py`. Some sponsors'
    sites refuse scripted requests (403/429); a few sponsors (Chase Away Childhood Cancer, Motorcycle Awareness
    Alliance, Protect Wild Dolphins, SC Technology Alliance) have no working site, so they link the gallery.
  - Tennessee: Tableau dashboard (`data.tn.gov`), whose bootstrap JSON lists plate
    names; the plate gallery at tn.gov lists every plate with an image. Per-plate
    counts only show on hover. Each plate's own tn.gov page names the beneficiary.
    The gallery's list is plain JSON (`/content/dam/tn/revenue/images/licenseplates/plates-gallery-search/plates.json`,
    211 entries in Dec 2026, name, category and page path); each page holds a 1280px image (`tn_image.img.jpg`) and the
    eligibility, fee and "Proceeds Benefit" text. In Dec 2026 nothing was blocked or rate-limited at 1-1.5 s between
    requests (an earlier session was rate-limited). Collegiate plates' proceeds go to the Tennessee Arts Commission
    (80%) and the Highway Fund (20%), not the school. Some schools' sites refuse scripted requests (403) but load in a
    browser. Later plates are in `tn_military.py` (2021, 2023, era-flag and medal layouts as helpers), `tn_college.py`
    and `tn_orgs.py`. Where a plate page names only a cause, the Tennessee Code section for the plate (Title 55,
    ch. 4, part 3) names the recipient (Crusade Against Darkness, Promote Peace, Save the Bees). East Tennessee
    Children's Hospital is now Dolly Parton Children's Hospital (dollychildrens.org).
  - Florida: the `services.flhsmv.gov/specialtyplates` Excel export of active
    plates (truncated after "Tampa Bay"), and the FLHSMV brochure PDF, with
    crops cut by caption in PyMuPDF. The brochure (FLORIDA LICENSE PLATES, HSMV 80003, rev. Dec 2026, 27 pages)
    embeds each plate as its own image, so match each 10pt SourceSansPro-Semibold
    caption to the image just above it and render that clip at 300 dpi. Its OCR
    text has typos ("Oficers", "Sherifs", "Mofitt"): fix names by hand. The
    cloud proxy refuses services.flhsmv.gov (403). Military plates are on pages
    15-23; who can get them and where the money goes is in Fla. Stat. 320.089 to
    320.0894 (flsenate.gov), and cause plates' fees are in 320.08058. "Vets of the
    U.S. Armed Forces" is the flag plate marked VETERAN; the eagle plate is
    "Salutes Veterans". floridavets.org, gktw.org and miccosukee.com refuse
    scripts (403). `fl_base.py` has the shared frame; the plates are in the
    `fl_campus`, `fl_wild`, `fl_teams`, `fl_groups` and `fl_service` modules.
  - Virginia: `dmv.virginia.gov/vehicles/license-plates/search?page=N` is static
    HTML with every plate's name and image (35 pages, 343 entries in Dec 2026; robots.txt asks for a 30 s
    crawl delay, so the listing takes ~17 minutes and the 258 images ~2 hours). Its counts report PDF
    refuses automated downloads. Filter by category with `?f%5B0%5D=plate_category%3AN` (301 Special
    Interest, 286 College, 291 Military, 296 Other). Each plate's page (`/search/<slug>`) gives the fee,
    eligibility and, for revenue-sharing plates, the beneficiary and its share. The full-size image is the
    card's `src` with `/styles/max_650x650/public` removed (mostly 216x144). Locality plates (Chesapeake,
    Manassas, Fairfax City, Poquoson, Virginia Beach, Vienna) count as county plates and are left out.
    The images have a white margin, and a white plate's left edge is lost in it: crop by the drop
    shadow, or an automatic crop can cut off the emblem at the left. All drawn: `va.py` (the shared
    frame, the `plate` decorator and the first 21), `va_military.py` (Military and Other),
    `va_college.py` and `va_campus.py` (College), `va_orgs.py` and `va_causes.py` (Special Interest). Some schools' and charities' sites refuse automated requests (403); those links are
    listed in the PR as not checked by script.
  - Oklahoma: Service Oklahoma's *Specialty Plates Catalog* PDF ("UPDATED 10-16-26") downloads with plain
    curl. Its table has 288 rows on pages 3-38 with each plate's image, form, price and a note on who can get it
    or where the fee goes; the images are embedded, so take them with PyMuPDF. The fee split and
    funds are in 47 O.S. 1104.x, 1135.2, 1135.3, 1135.5 and 1135.6. Three rows show one plate per service branch and are one
    CSV row per branch. Drawn in `ok.py` and the `ok_*.py` modules. Plates whose sponsor has no working site link the
    Service Oklahoma page.
  - North Carolina: no web gallery (it's behind the myNCDMV sign-in), but NCDMV's
    Special Registration Plate Guidebook PDF (milvets.nc.gov, March 2025) has
    every plate. Crop the image under each heading. Many images stack three
    versions (First in Flight, First in Freedom, In God We Trust bases); take
    the top band. The PDF downloads with plain curl from
    `milvets.nc.gov/documents/mvr-33a-and-special-plates-guidebook/open`
    (111 pages); crop with PyMuPDF from each heading's text block down to the
    next. Each entry's "Requirements for issuance" gives the eligibility rule
    and the statute; fee recipients are in G.S. 20-81.12 and plate authority in
    G.S. 20-79.4, both plain HTML on ncleg.gov. Most plates share the First in
    Flight base (`nc_base.flight`). `nc_base.py` also has the state name's own
    capitals (`wordmark`); the plates are in `nc_school.py`, `nc_service.py`,
    `nc_orgs.py`, `nc_causes.py`, `nc_museum.py` and the four `nc_scenes*.py`.
    Acrocanthosaurus (Dec 2025) isn't in the guidebook; its picture is the Museum
    of Natural Sciences' own artwork, seen in a Carscoops article and so not kept in
    `reference-images/`. Coastal
    Conservation Association is on NCDMV's inactive list (lapsed under G.S.
    20-79.8 for lack of applications) and has no official image.
  - Pennsylvania: pa.gov's plate search is a Coveo widget. POST to
    `/cv-pxy/rest/search/v2?organizationId=commonwealthofpennsylvaniaproductiono8jd9ckm`
    from the page with `numberOfResults: 500` to get all 462 plates, each with an
    image URL (`copapwpimage`) and category. Encode spaces in the image URLs.
    Filter with `"aq": "@copapwpimage"` to get only plates (463 results: 462 plates plus one
    event). `copapwpregistrationplates` is the category (Special Organization, Military,
    Special Fund Plates, Specialty) and `copapwpshortdescription` the official text; for
    military and fund plates it names the medal or beneficiary, for organization plates
    it says nothing. 27 organization plates show an "(image to come)" placeholder.
    Organization plates are one table in `pa_orgs.py`; a contact sheet of 24 catalog
    images per page (headless Chrome screenshot) was enough to read each plate's
    letters, bottom line and emblem.
  - Louisiana: the OMV's Special Plates Viewer (`expresslane.dps.louisiana.gov/SpecialPlatesPublic/
    SpecialPlatesViewer.aspx`) shows every plate with its image. Fees, eligibility and recipients are in the OMV's
    public policies on PowerDMS (`public.powerdms.com/ladpsc/documents/<id>`); the policies for groups of plates
    (universities, organisations, military) end in fee charts. A few plates have no policy. All drawn in `la.py`
    (frame), `la_military.py`, `la_college.py`, `la_orgs.py`, `la_special.py`, `la_more.py` and `la_schools.py`.
  - Mississippi: dor.ms.gov's HTML pages refuse curl (403) but load in a real browser; the gallery
    (`/motor-vehicle/available-license-plates/specialty-license-plates`, 306 images) and the Special Tag Fee
    Distribution table (`.../special-tag-fee-distribution`: title, fee, each share and its Code section, Title 27
    ch. 19) were read there. The image files under `/sites/default/files` download with curl (one a second).
    `ms.py` holds the two frames (the older one with COUNTY, MONTH and YEAR tabs, the newer one with a sticker
    box); the plates are in `ms_military.py`, `ms_nature.py`, `ms_schools.py`, `ms_orgs.py` and `ms_causes.py`.
  - Alabama: revenue.alabama.gov's WordPress REST API lists every plate
    (`/wp-json/wp/v2/license-plates?per_page=100`, 405 plates), but its `/media`
    endpoint returns 403. Each plate's public page (`/license-plates/<slug>/`)
    links the image in several sizes; take the `-1024x` one. Counts aren't on the
    site: the Montgomery Advertiser and Bama Buzz (Mar 2026) printed the FY2025 list.
  - Arkansas: dfa.arkansas.gov sits behind Cloudflare and refuses automated downloads (403;
    dfa-site.ark.org and agfc.com too), but the gallery
    (`/office/motor-vehicle/specialty-plates-placards/?sf_paged=N`, 7 pages) and detail
    pages (`/specialty-plates/<slug>/`) load in a real browser. The references were
    taken there as screenshots and cropped to 600x300. Game and Fish designs not in the DFA gallery
    (Black Bear 2023, Brown Trout 2025, American Alligator 2027) are on agfc.com's conservation plate
    page and DFA's Game and Fish order form. Fraternity and sorority plate pages say "the college
    receives $25"; Ark. Code 27-24-1207 (quoted on DFA's fraternity/sorority application form) sends
    it to the endowments of four historically black colleges, so the rows say that.
  - Georgia: the DOR's plate list (`mvd.dor.ga.gov/motor/plates/PlateSelection.aspx`) is static HTML
    linking every plate's `PlateDetails.aspx?PlateCode=XX` page, which shows the image
    (`images/2004/XX_Large.jpg`, 432x216) and the eligibility rules. DOR publishes no counts;
    SIXT (via WSB-TV) and the AJC (July 2025) printed figures from DOR data.
    Each page also names where the fee goes ("Funds Benefit") and who qualifies. Nothing was blocked in
    Dec 2026. `ga.py` holds the frame and the first 20; the rest are in `ga_military.py`,
    `ga_college.py`, `ga_nature.py` and `ga_causes.py`. Names the DOR cuts short or misspells
    ("Rotary Internati", "Distinquished") are written out in full, and the row's reasoning gives the DOR's.
  - California: the DMV's Special Interest License Plates page (dmv.ca.gov) is static HTML with
    every plate's image in `/portal/uploads/`. Most are only 150px wide; Breast Cancer and Snoopy
    have larger files.
  - New Mexico: the MVD's plate pages (`mvd.newmexico.gov/vehicles/license-plates/<category>/`:
    organizations-and-causes, military-and-veterans, police-firefighters-and-emt-plates, collegiate-plates) are
    static WordPress HTML with every plate's image in `/wp-content/uploads/` and the statute's fee split, which
    names what the money funds. The Chapter 7 Special Plates manual (`/chapter-7-special-plates/`, rev. Nov 2017)
    still lists a few plates the category pages dropped (Mounted Patrol, Ranger, Blood Donor, Amigos, Active
    Duty, 4-H, POW, MOH, Purple Heart). Nothing was blocked. The discontinued Santa Fe 400th plate is shown only
    on the index page (`/vehicles/license-plates/`).
  - Arizona: azdot.gov is behind Cloudflare and refuses automated downloads (the top-10 blog posts
    and the plate pages). The official gallery is ADOT's MVD Now app (`azmvdnow.gov/plates`); its
    images were captured in a real browser. The blog posts give rank order only, never counts.
    Each plate's detail names the fund and its recipient. Don't link sancarlosapache.com: a gambling site has it
    now (the tribe is at scat-nsn.gov). The White Mountain Apache Tribe's site did not load.
  - Kentucky: the KYTC Plate List (`secure2.kentucky.gov/kytc/plates/web/`) is a Knockout app over plain JSON, and
    nothing was blocked. `LicensePlate/GetCategories` lists the categories; `LicensePlate/GetLicensePlates?categoryId=
    00000000-0000-0000-0000-000000000000&renewableOnly=false` returns all 367 plates with `Active`, `Eligibility`, `KRS`
    and `Remarks` (the fee recipient and its website), and `LicensePlate/GenerateImage?imageId=<ImageId>&licensePlateId=
    <LicensePlateId>` serves each plate's 860x430 PNG. The 127 "Flat Plate" entries sit in a category the list doesn't
    name; they are older versions of current plates. A few remark links are dead or wrong (Quail Unlimited points to a
    hotel site, alz.org/kyin is 404, kentucky-nurses.nursingnetwork.com fails TLS), so those rows link KYTC's own plate
    page (`LicensePlate/Index/<LicensePlateId>`). Private colleges' remarks all link AIKCU; their rows link the school.
    `ky.py` holds the frame; plates are split into `ky_causes.py`, `ky_college.py`, `ky_military.py` (flag swoosh
    and Army unit star-band bases), `ky_special.py` and `ky_wild.py`.
  - Texas: My Plates (`myplates.com`), the TxDMV's plate vendor, serves its whole catalog as JSON (647 designs) and
    an image and page per plate; nothing there was blocked. A plate page with a wrong slug silently shows the "Black &
    White Premium Embossed" page with status 200, so check the page title, not the status. Eligibility comes from the
    plate pages, the TxDMV Specialty Plate Guide (rev. 12/2025) and Transportation Code ch. 504, which also names where
    each fee goes. Some vendor images don't match their plate's name (disabled-veteran Air Force shows the Academy
    crest; disabled-veteran Air Force Cross and Army Distinguished Service Cross show other emblems); the drawings follow
    the images and `design_reasoning` says so. Some sponsor sites answer 403 to scripts but open in a browser.
    `tx.py` holds the frame and lists the other `tx_` modules. Texas file names keep 80 characters of the design
    name instead of 36 (`LONG_SLUGS` in `scripts/specialty_plates.py`), because many medal plates differ only at the end.
  - New Jersey: the MVC's pages (`nj.gov/mvc/vehicles/`) are static HTML with an image per plate and nothing was
    blocked: one page per dedicated plate, plus `community`, `serviceorg`, `alumni`, `military`, `volunteer`,
    `professionals`, `nfl`, `mlb`, `nba`, `nhl` and `nascar`. The dedicated plates' pages say where the fee goes; the
    sports pages name no beneficiary. `nj.py` holds the frame and stacked letters; plates are split into
    `nj_dedicated.py`, `nj_orgs.py` and `nj_sports.py`.
  - New York: the DMV's galleries (`dmv.ny.gov/plates/picture-plates?page=N` and
    `dmv.ny.gov/plates/professional-custom-plates`) are static HTML with an image and a page per plate that gives
    eligibility, fees and, for cause plates, the fund. About 26 sponsor sites (.mil, nascar.com, cmohs.org, lionsclubs.org
    and others) refuse scripts but are the official sites. `ny.py` holds the frame and lists the other `ny_` modules.
  - Maryland: the MVA's organizational list (`mva.maryland.gov/title-registration/license-plates/organizational-license-plates/view-all-organizational-plates`,
    44 pages of 18, 778 results counting both vehicle types), the military list
    (`/your-mva-guide/military-service-members/license-plates/view-all-military-veteran-license-plates`, 75) and the
    specialty page. Images come from signed `cdn.maryland.gov` links that expire after ten minutes, so download each
    page's images as you read it. Many images are 400px sketches in muted colours; the drawings follow the image shown.
    The MVA gives a name, a category and an image, never what a group does or how money is used, so descriptions stop at
    who the plate supports. Check page titles as well as status codes when linking groups: several old club domains now
    belong to strangers. `md.py` holds the sheet, the emblem builders and `ROWS`, the wording the descriptions were built
    from; plates are in `md_fire.py`, `md_service.py`, `md_schools.py`, `md_groups.py`, `md_life.py` and `md_state.py`.
    Maryland file names keep 90 characters (`LONG_SLUGS`).
  - New England, Delaware and DC (migration 031): `newengland.py` holds the helpers the eight share (`put` fits a drawing
    into a place by its box, plus moose, loon, firs, ribbon, hockey and ball drawings).
    - Connecticut: `portal.ct.gov/dmv/vehicle-services/get-vanity-special-plates` and its plate pages, static HTML with
      an image and, for cause plates, the fund. `ct.py` has the sheet and picture plates, `ct_orgs.py` the rest.
    - Delaware: `citizen.dmv.de.gov/VehicleServices/tags/specialty-plates/`. The background plates say where the fee goes;
      the organizational, educational and military galleries only name each plate. `de.py` has the frame (`org()`),
      `de_orgs.py`, `de_schools.py` and `de_military.py` the plates. `delawarenationalguard.com` now belongs to a
      gambling site; don't link it. Connecticut and Delaware file names keep 80 characters (`LONG_SLUGS`).
    - DC (`dc.py`), Maine (`me.py`) and Vermont (`vt.py`): static HTML, nothing blocked. Vermont's page cuts several
      sentences short; 23 V.S.A. 304b and 304c say where the conservation and Building Bright Futures fees go.
    - Massachusetts (`ma.py`, `ma_military.py`), Rhode Island (`ri.py`, `ri_state.py`) and New Hampshire (`nh.py`): the
      state sites answer 403 to scripts, so images are browser screenshots. The source for Massachusetts is the Passenger
      Plates Manual (`mass.gov/doc/passenger-plates-manual-0/download`), which names every beneficiary. Rhode Island's
      statutes (`webserver.rilegislature.gov`, Title 31 ch. 3) aren't blocked and cover every charity plate.
  - Minnesota, Iowa, North Dakota and South Dakota (migration 033): the helpers in `greatlakes.py` serve these too.
    - Minnesota: DVS's `dps.mn.gov/.../license-plates/specialized-license-plates` links a page per group with 1500 px
      images; the brochure PDF (`assets.dps.mn.gov`) has eligibility and who gets each contribution. Plain curl works.
    - Iowa: `iowadot.gov/registration-plates/license-plates/personalized-specialty-plates` has small images and links
      each plate's page on `ia.iowadot.gov` for fees and funds; Iowa Code 321.34 says what each fund pays for.
    - North Dakota: the plate search at `apps.nd.gov/dot/mv/mvrenewal/plateSearch.htm` has every plate's image, with no
      number on it. N.D.C.C. 39-04-10.8 to 10.18 gives eligibility, and 10.13 sends $15 of an organization plate's $25
      to the group. `dot.nd.gov` needs `curl -4`.
    - South Dakota: three pages on `dor.sd.gov` (personalized and specialty, veteran/tribal/active duty, specialty
      military). Some tribal veteran images are tiny. No image for Yankton Sioux Tribe Veteran or the organization plate.
    - Check a link's page title, not only its status: `oglalalakotanation.net` and `cheyenneriversiouxtribe.org` still
      load but now belong to someone else. The tribes use `oglala.gov` and `cheyenneriversioux.com`.
  - Colorado, Kansas, Nebraska and Wyoming (migration 034): `co.py` has the shared mountain frame, `ks.py` and `ne.py` the
    shared sheets.
    - Colorado: every `dmv.colorado.gov` plate page has images, donation and eligibility, but Cloudflare refuses scripts, so
      they were read and screenshotted in a browser (`/group-special-license-plates-new`, `/license-plates-military`,
      `/license-plates-alumni`, `/other-license-plates`, `/standard-license-plates`).
    - Kansas: `ksrevenue.gov/dovplates.html` links each plate's page; state plates have an image and rules there, sponsored
      ones only on the sponsor's site. The 2022 Kansas License Plate Guide hosted by Leavenworth County
      (`files.leavenworthcounty.gov`) shows many of the rest. The wildlife plates' page (`ksoutdoors.gov`) needs a browser.
    - Nebraska: one static page per plate under `dmv.nebraska.gov/dvr/` with the image and the exact fee split. Fees for
      organizational plates go to the DMV and highway funds, not to the organization. Nothing blocked.
    - Wyoming: WYDOT's site did not answer. The University of Wyoming's parking office shows the whole 2025 series on
      `uwyo.edu/transportation/parking/licenseplateformat-wyspec.html`; Platte and Fremont counties explain who qualifies.
  - Indiana, Wisconsin, Illinois and Michigan (migration 032): `greatlakes.py` holds the helpers the four share (state
    outlines, spread numbers, lettered rings, small emblems). `fitted.py` lists the shared emblems with their measured
    boxes: `fit("clubs.lions", 48, 74, h=64)` centres any of them at a size, in any state.
    - Indiana: the BMV's gallery (`in.gov/bmv/registration-plates/license-plates-overview/license-plate-designs/`), the
      plate list and the military page beside it, all static HTML. The list says who gets each group fee, rarely what it
      pays for. `ind.py` (`in` is a Python keyword) has the frame and military plates, `ind_college.py` and `ind_orgs.py`
      the rest. Don't link infop.org (domain for sale), ionl.org or isrc.org (both Illinois groups).
    - Wisconsin: `wisconsindot.gov/pages/dmv/vehicles/title-plates/special-list.aspx` links a page per plate with an image
      and the donation's use. Campus plates other than Madison show only a logo, so their layout follows UW-Madison's.
      `wi.py` has the frame, `wi_scenes.py` the full-picture plates.
    - Illinois: ilsos.gov disallows scripts, so pages and images were read in a browser from
      `ilsos.gov/departments/vehicles/license-plate-guide/licenseplates.html` and its `collegiate`, `military`,
      `pan-hellenic` and `sporting-series` pages. Eligibility the guide leaves out is in 625 ILCS 5/3-600 onwards.
      `il.py` has the frame, teams and causes; then `il_scenes.py`, `il_college.py` and `il_military.py`.
    - Michigan: `michigan.gov/sos/vehicle/license-plates/` (standard, legacy, fundraising, university, organization and
      military pages), nothing blocked. Fundraising pages name the fund. `mi.py` has the frame, `mi_military.py` the
      service plates. Don't link michiganlighthouse.org: a gambling site has it now.
  - Ohio: the BMV's gallery (`bmv.ohio.gov/vr-sp-geninfo.aspx`, and `military-license-plates.aspx` and
    `military-veteran-license-plates.aspx`) lists every plate with an image, fees, eligibility and its Revised Code
    section. The images are small, so tiny lettering was read from the plate's caption where possible. `codes.ohio.gov`
    disallows all robots; two sections (4501.21 and 4503.29) were read before that was noticed, so don't fetch it
    again and use search results for the recipient of each fee. The BMV cites the wrong section for P.A.W.S. (it is
    4503.582). `oh.py` holds the frame and tagline, `oh_layout.py` the measured tagline boxes, and plates are split into
    `oh_military.py`, `oh_college.py`, `oh_schools.py`, `oh_orgs.py`, `oh_causes.py` and `oh_nature.py`. Don't link
    buckeyecorvettes.com or ohiocitizensforthearts.org: both now belong to other sites.
  - New Mexico, Arizona, Utah and Nevada (migration 035): `nm.py`, `az.py`, `ut.py` and `nv.py` hold the frames and
    state designs; `nm_service.py`, `az_causes.py`, `az_clubs.py`, `az_service.py`, `ut_groups.py`, `nv_causes.py` and
    `nv_service.py` the rest. New Mexico and Arizona are described above.
    - Utah: `dmv.utah.gov/plates/license-plates/` links a page per plate with the image, contribution and who
      qualifies. It answers scripts with 403, so read it in a browser; robots.txt asks for 10 seconds between pages.
    - Nevada: everything is in the plate list at `dmv.nv.gov/platesmain.htm`, with a details panel per plate. Its
      robots.txt disallows Claude's crawlers, so don't script it. The references print SAMPLE down the right side; the
      drawings leave it off. The Pyramid Lake Paiute Tribe's site fails its TLS handshake, so that plate links the DMV.
  - Montana, Idaho and Washington (migration 036): `northwest.py` has the shared animals, flags, peaks and lettering
    helpers.
    - Montana: `mvdmt.gov/license-plate-lookup/` lists every plate by type, and each plate's page
      (`/portfolio-item/<slug>/`) has the image, the sponsor and what the fee does. It answers scripts with 403, so read
      it in a browser. `mt.py` has the frame, colleges and standard designs, `mt_groups1.py` to `mt_groups5.py` the
      sponsored plates in list order, `mt_military.py` the service plates. Lewis and Clark is no longer listed and has
      no reference image. Don't link eastgatefire.com: a gambling site has it now.
    - Idaho: ITD's interactive guide (`apps.itd.idaho.gov/Apps/Fund/Dealer/InteractivePlateProgramsGuide/`) is a slide
      deck with an image, fees and eligibility for each plate. The yearly Special License Plate Fund Information PDF on
      itd.idaho.gov names the organization that gets each fee and is clearer than the guide. `idaho.py` has them all.
    - Washington: static HTML at `dol.wa.gov/vehicles-and-boats/license-plates/get-custom-plates/special-design-plates/`,
      nothing blocked. `washington.py` has them all.
  - Alaska, Hawaii, Oregon and California (migration 037):
    - Alaska: `dmv.alaska.gov/vehicle-services/license-plates` has every plate with its picture, eligibility and
      beneficiary on one page. It answers scripts with 403, so read it in a browser. `ak.py` has them all.
    - Hawaii: `honolulu.gov/csd/special-plates/` has pictures of the four full designs and of each organization's decal,
      but not of a decal on a plate. The Office of Veterans' Services has one picture of the veteran plates
      (`dod.hawaii.gov/ovs/files/2018/10/HI-Veteran-Plates.jpg`). `hi.py` has them all.
    - Oregon: the License Plate Manual PDF (Form 735-6726) has every design, including ones no longer issued, and page
      20 the veteran insignia and medals. The DMV's special background plate fee chart names who gets each surcharge.
      `oregon.py` has them all. Don't link oregonpva.org: it now redirects to an unrelated site.
    - California: the DMV's plate pages have small pictures. Chapter 21 and Appendix 1E of its Vehicle Industry
      Registration Procedures Manual cover the older designs. `ca.py` has them all.
  - Territories, federal, diplomatic and tribal plates (migration 038): `territories.py` has the territories, U.S.
    Government and Diplomatic, `tribes_ok.py` the nations in Oklahoma, `tribes.py` those in Wisconsin, North Dakota and
    Washington. Standard plates are rows in `us-other-issuers-imp.csv`, everything else in the specialty CSV.
    - Territories: no issuer has a gallery, so the standard plates come from Commons and news photos. No photo of
      Puerto Rico's 2023 plate turned up; it is drawn from the 1980s plate it copies. Guam's plates and who gets them are
      in 16 GCA chapter 7 (`col.guamcourts.gov`). `dps.gov.mp` asks for a login; `dev.dps.gov.mp/bmv` loads.
    - Federal and diplomatic: GSA's license plates guide (Figure 5 is the current plate) and the State Department's
      chart of old and new plates.
    - Wisconsin's nations: one WisDOT page (`wisconsindot.gov/Pages/dmv/vehicles/title-plates/tribal.aspx`) has every
      design, small. The Oneida Nation's flyers are larger.
    - Oklahoma's nations: `tagoffice.cherokee.gov` and `anadisgoi.com` (Cherokee), the 2022 series booklet on
      `modocnation.com/modoc-tag-agency/`, the Muscogee tag office's personalized plate form, `potawatomi.org`. Osage
      News is behind a CAPTCHA. The state's own Choctaw and Chickasaw plates are in Oklahoma's stack.
    - Washington's nations: the State Patrol's plate guide PDF (Aug 2021), page 11.
    - Commons answers scripts with 429 after a few images; open the file pages in a browser. Don't link stcciw.com (St.
      Croix) or govguam.com: a gambling site and a domain seller have them now.
  - Canada (migration 040): rows are in `ca-specialty-plates-imp.csv`. `can_on.py` and `can_on_badges.py` have Ontario,
    `can_mb.py` Manitoba, `can_west.py` Alberta, British Columbia, Saskatchewan, Quebec, Yukon and the Northwest
    Territories, `can_atlantic.py` the rest. The registry's own page has the pictures and text unless noted.
    - Ontario: `ontario.ca/page/choose-licence-plate-graphic` shows every graphic on a sample plate. It says who sponsors
      a few of them but not where the fees go, so the descriptions say what each organization does.
    - Manitoba: MPI's specialty plate pages (`mpi.mb.ca`), a picture and beneficiary for each.
    - Alberta (`alberta.ca/licence-plates`), British Columbia (`icbc.com/vehicle-registration/licence-plates`), Quebec
      (`saaq.gouv.qc.ca`) and Saskatchewan (`sgi.sk.ca/personalized-plates`): one page or a few, with pictures.
    - Nova Scotia: a page per plate under `novascotia.ca/sns/`. The two active volunteer plates and the career
      firefighter one have no page; they are drawn from Commons photos, with eligibility from the regulations and a 1999
      news release.
    - Prince Edward Island: the Types of PEI License Plates publication has every design on one page.
    - New Brunswick: the Wildlife Trust Fund (`nbwtf.ca`) shows the conservation plates and the Legion the veteran one.
      No picture of the New Brunswick or Newfoundland and Labrador firefighter plates turned up.
    - Many of the organizations' sites refuse scripts; open their links in a browser to check them. Don't link opffa.org
      (it doesn't load); the Ontario fire fighters' association is at `ontariofirefighters.org`.
  - Mexico (migration 041): rows are in `mx-specialty-plates-imp.csv`. The states publish no galleries.
    - `mexicoplates.moini.net` has a page per state with a dated photo of every plate type, and one for the 2026 World Cup
      plates. It asks for 10 seconds between requests, and its images may not be used elsewhere, so they were only looked
      at and are not in `reference-images/`. Puebla's two are the state government's own photos.
    - NOM-001-SCT-2-2016 on `dof.gob.mx` has the ecological leaf (5.1.6.4, figure 33), the border layout (figure 8) and
      the number blocks for each state. Keep sample numbers inside them.
    - World Cup plates: news releases from Mexico City, San Luis Potosí, Puebla and Nuevo León, and the press for Baja
      California and Tlaxcala. Guerrero's is known only from the photo. The issued Mexico City and San Luis Potosí plates
      differ from the prototypes in the news, so draw from photos of real plates.
    - Government sites of Mexico City (`semovi`, `jefaturadegobierno`), Tlaxcala and Estado de México did not connect from the
      US, and Sonora's blocks visitors, so their links go to pages that load.
  - Wikipedia and Commons have standard and vintage plates only, almost never
    specialty plates (Canada's service plates are an exception).
- What didn't work: image search (results ignored the plate name), plate
  collector sites (serial formats only) and DMV media APIs (blocked).
- Prefer one official gallery or brochure per state over per-plate searching.
