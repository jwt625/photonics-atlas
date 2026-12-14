# DevLog-034: conference talk slides ingest (IEEE REPP 2026 pilot)

Created 2026-12-13. Decision range reserved: D1540-D1559 (above DevLog-033's D1520-D1539).

## Request (2026-12-13, Wentao)

"read paper ingest skill and PIC reconstruction skill, and sample 2~3 slides in tmp/repp2026_slides to read. I want to
ingest the slides as well, propose how to ingest them to make the info better reachable in photonics atlas?" ... "they
could be a new category, could be sourcing for more papers to cache and ingest, could extract key metrics and figures
or methodologies and learnings etc."

Proposal accepted the same day with three answers:

1. Rights: "public download, no login required. No need to publish slide image. Extract and publish numbers and info
   etc. This site is educational."
2. Packaging-only decks go to the advanced-packaging-atlas: "sounds good, add as a TODO item there."
3. New reliability findings table and Components-tab panel instead of forcing criteria into component metrics: "sounds
   good".

## Input

- 26 PDFs (69 MB, 356 pages) of IEEE Symposium on Reliability for Electronics and Photonics Packaging (REPP) 2026,
  UCLA, 2026-11-12 / 13, sessions 1-4, downloaded 2026-12-12 by the owner into `tmp/repp2026_slides/` (left untouched;
  the pipeline copies). Public files at `https://attend.ieee.org/repp/wp-content/uploads/sites/244/<file>.pdf`;
  titles, speakers, affiliations and abstracts on the abstracts page `https://attend.ieee.org/repp/?page_id=2609`
  (fetched once, 2026-12-13).
- Layout: 25 decks are 2-up portrait handouts (612 x 792 pt, slide frames at about y 79-369 and 422-713, REPP header
  and footer outside the frames); `4-1-Tan-Rao` is 1-up landscape (720 x 405 pt). Text layers are clean
  (pdftotext / PyMuPDF); `4-5-Gelb` embeds movies (placeholder frames).
- Content (sampled: Chambers, Panel, Gelb, CL Lou): mostly packaging reliability (failure analysis, TCB, TIMs,
  liquid cooling, X-ray CT). Photonics-heavy decks: 3-2 CL Lou (SiPh reliability, JESD264), 3-4 Agnihotri (DFT for
  CPO), 2-7 Reza (HALT of opto-electronics for space), 1-6 Tao Yang (MediaTek, data-center reliability), 1-1 Chambers
  (NVIDIA roadmap incl. CPO), 3-1 Sahasrabudhe / Tandon (electronics and photonics packaging resilience).
- Most numbers on the slides are relayed from cited sources (Cisco, SemiAnalysis, Meta, NVIDIA, JLT) and many are
  generic ranges; the slides add methods, stress conditions, end-of-life criteria, standards structure and failure
  mechanism tables, plus explicit "Source:" lines (13 of 26 decks).

## Plan (four layers)

| # | Layer | Output | Decks |
|---|---|---|---|
| 1 | `talk` corpus | `data/registry/sources.csv` rows `talk:<talk_id>`; `data/talks/talks.csv` (event, session, title, speakers and affiliations as printed, org ids, routing, one-line summary); local cache `references/talk/<talk_id>/` (source.pdf, text.md split per slide, slide PNGs, source.json; only source.json committed) | all 26 |
| 2 | Findings | `data/talks/findings.csv`: one row per claim (kind, component families, subject, plain statement, optional value / unit / condition, standard, basis speaker data / speaker statement / standard / relayed, cited source) | photonics decks |
| 3 | Sourcing | `data/talks/citations.csv`: every cited work (printed string, type, DOI / URL when confirmed, route lit queue / packaging atlas / standard / none, status) | photonics decks |
| 4 | Component metrics | existing pic-component-distill staging, only for values the speaker measured on a named device; locator `p.N slide M` | photonics decks, low yield expected |

App: findings served in a new view file; Components tab gets a per-family reliability panel; talks are publication
records ("Slides", event, date, link).

Pilot: CL Lou, Agnihotri, Chambers through layers 1-4, fresh audit, then the owner reviews the local build before the
remaining photonics decks (Tao Yang, Reza, Sahasrabudhe / Tandon).

## Decisions

| id | decision | by |
|---|---|---|
| D1540 | New corpus `talk` (registry corpus enum, source_id pattern); source id `talk:<talk_id>`, talk_id `<event><year>_<file stem slug>` (e.g. `repp2026_3_2_cllou`); source_type `slides`, access `public_web`, redistribution `restricted_local_only` (no licence printed: facts, numbers and plain-word statements published, no slide images, no verbatim text beyond a few words) | owner answer 1 + coordinator |
| D1541 | Locator for slides: `p.N slide M` (N = PDF page, M = slide index in PDF order, 2 per page on 2-up handouts, empty halves keep their index); passes the existing `p.N` locator patterns | coordinator |
| D1542 | All 26 talks get layer 1 here (shared registry); findings / citations / metrics here only for the photonics decks; packaging content goes to an advanced-packaging-atlas TODO (new DevLog-019 there, no other file touched) | owner answer 2 |
| D1543 | Findings are a new table family `data/talks/` with schema `data/schema/talks.schema.yaml`; reliability criteria and stress conditions are findings, not component metrics | owner answer 3 |
| D1544 | Relayed numbers (slide cites another source) are findings with basis `relayed` and the printed citation, never component metrics (component rule: values cited from earlier work are not entered) | coordinator |
| D1545 | `standards.csv` is generated from the packaging atlas (`build_supply_seed.py`): findings link `standard_ids` only to existing rows (GR-468 exists) and always carry `standard_printed`; JESD264 is not added by hand in the pilot | coordinator |
| D1546 | The owner's PDFs in `tmp/repp2026_slides/` stay untouched; `talk_extract.py` copies each into `references/talk/<talk_id>/source.pdf` | coordinator |
| D1547 | Agnihotri audit rulings: all four recommendations accepted (keep the slide 20 merge: design values of a test structure in one row; keep the AI-illustration row with its note; dimensionless ratios get an empty unit with the ratio named in `parameter`; statements of about 240 characters accepted) | coordinator |
| D1548 | Chambers audit rulings: non-optical roadmap rows (electrical NVLink bandwidth, non-CPO switch, network adapter speeds) are not findings of a mixed talk; they appear only as the baseline in the CPO rows' text and notes. Ids keep their gaps after removals. A number repeated without attribution from a relayed slide is entered once (on the relayed row). DVS left as printed | coordinator |
| D1549 | Subagents cannot write `.md` report files here: extractors and auditors return the report as their final message; the coordinator saves it (batch REPORT.md, DevLog/audits/) | coordinator |
| D1550 | Audited copies are merged from `<batch>/audited/`; the extractor's CSVs stay beside them for traceability | coordinator |
| D1551 | Revises D1545: `build_supply_seed.py` merges append-only (existing rows kept, ids it does not rebuild only reported), so designation-level rows printed on talk slides are added by hand: JESD264, JESD22-A108, JESD61, JESD63, JESD202, JESD92 (body JEDEC), JS-050 (body empty: not named by the designation). JEP001-1A not added (its trailing letter collides with the revision-letter rule; printed form stays in `standard_printed`). Findings' `standard_ids` filled from `standard_printed` after the CL Lou merge | coordinator |
| D1552 | CL Lou audit rulings (two auditors, `DevLog/audits/2026-12-13-talk-talk_p1_cllou-audit.md`): slide 23 laser rows stay speaker_statement (a clause printed on another slide does not make a restated standard); slide 36 repeatability merged into one row; idealized L-I curves not entered; standard-basis rows link to their standard citation; standard_ids filled from standard_printed (JEP001-1A unlinked); unidentifiable citation ("IEEE JLT (2023)") routed none; one citation row per cited work; cited authors kept, the name of a person quoted in a press piece removed | coordinator |
| D1553 | Sahasrabudhe / Tandon audit rulings: framework filler row removed (photonics only one tag among 16); undefined "4 dB (Substrate)" kept in notes; figure-source convention: speaker_statement row illustrated by another source's figure links it in citation_id with cited empty | coordinator |
| D1554 | Reza audit rulings: extractor judgment calls kept (switch count 3, cycles not combined, "8739.11" as printed, LIDAR rows without family); number-less standard citations ("Telcordia standards", "MIL-STD") kept as standard rows; Steinberg stays packaging_atlas; workshop talk citation routes none; switch_fabric for discrete MEMS / EO switches. OIF-Co-Packaging-FD (edition 01.0, body OIF) added to standards.csv by hand (D1551 route) for the Tao Yang slide 11 targets | coordinator |
| D1555 | Tao Yang audit rulings: rows under a jointly credited slide (several sources, panels unmarked) get no citation link; a citation whose only slide is hidden text is removed (slide 21 JESD264 column covered in the render, f56 / f57 removed); micro-LED rows use family laser; continuation slides may sit in a citation's locators; system-scale failure rates are field_data with the stress in condition; zero-failure FITs marked as bounds | coordinator |

## TODO

- [x] Layer 1: 26 talks cached (`references/talk/`), registered (`sources.csv` +26), `talks.csv` with routing and summaries
- [x] Schema, rules, merge / register / extract scripts, tests (`tests/test_talks.py`)
- [x] Pilot findings + citations: Agnihotri, Chambers, CL Lou; each audited by fresh agents, merged from `audited/`
- [x] Standards rows added (D1551); `standard_ids` filled
- [x] Citation resolution: 1 DOI confirmed (Reed 2010) and queued in `config/literature/curation/talks_repp2026.yaml`; 2 already in the registry
- [x] App: Components tab Reliability mode, findings table, detail panel, deep link `#<finding id>`
- [x] Full `build_views.py`, validate_db, pytest (talks + views), ruff, mypy, pnpm check / test / build, privacy grep
- [x] Final fresh-context audit of the whole pilot (19 items, all fixed or ruled): `DevLog/audits/2026-12-14-talk-pilot-final-audit.md`
- [x] advanced-packaging-atlas TODO (its DevLog-019)
- [ ] Layer 4 (component metrics from the speakers' own device data): pilot and phase 2 decks gave 0 rows (after audit the only speaker-data finding is the CL Lou prober repeatability, test equipment, not a photonic device)
- [x] Owner review of the local build (owner go 2026-12-14 for phase 2, commit and deploy)
- [x] Remaining photonics / mixed decks: Tao Yang, Reza, Sahasrabudhe / Tandon (phase 2, 2026-12-14)
- [ ] Org requests for printed affiliations not in the registry: Covalent, Envicool, Weldtone, Rivian/VW, QuRIuS, STAr Technologies, HFC, Actnano, U Florida, Test-way, Sigray, Tufts
- [ ] JEP001-1A standards row (needs a pattern change for its trailing letter)
- [ ] `citation_ids` as a list: 8 relayed rows print several sources at once (CL Lou f14-f16, f42; Tao Yang f36-f39) and stay unlinked (validator warnings)
- [x] Commit and deploy (2026-12-14)

## Progress

- 2026-12-13 Before 23:44: owner answers recorded; schema, rules, scripts built; 26 PDFs extracted (627 slides, 25 two-up
  portrait handouts and 1 landscape deck); abstracts page fetched once; sources registered; talks.csv with 25 summaries;
  validate_db 0 errors, 334 warnings (baseline unchanged).

- 2026-12-13 23:44 Agnihotri audit: 19 ok, 6 imprecise, 2 over-split (merged), 0 wrong, 0 misses; audited batch
  merged (25 findings, 1 citation). Audit: `DevLog/audits/2026-12-13-talk-talk_p1_agnihotri-audit.md`.
- 2026-12-13 23:45 Local check (dev server tmux `atlas_talks_47613`, http://127.0.0.1:47613/components?view=reliability):
  Reliability mode, family counts, detail panel, PDF page link work; Components mode unchanged; 0 console errors.
  Fixed: missing separator before "abstract", column widths (Talk column was off-screen at 1600 px).
- 2026-12-13 23:46 Chambers: extractor 20 findings / 6 citations / 17-item packaging-atlas list; audit 7 ok, 7
  imprecise, 6 removed (out of route scope), 0 misses; audited batch merged (14 findings). Audit:
  `DevLog/audits/2026-12-13-talk-talk_p1_chambers-audit.md`.
- 2026-12-13 23:48 CL Lou: extractor 132 findings (speaker statement 81, standard 33, relayed 14, speaker data 4), 32
  citations (4 literature queue, 11 standards, 17 none; 2 already in the registry), 0 component rows. Standards
  missing from `standards.csv`: JESD264, JESD22-A108, JESD61, JESD63, JESD202, JESD92, JEP001-1A, JS-050. Audit split
  in two fresh agents (slides 1-22 + citations + summary; slides 23-41).
- 2026-12-13 23:53 CL Lou audit (two fresh agents): slides 1-22 49 ok, 10 imprecise, 3 added; slides 23-41 47 ok, 19
  imprecise, 3 wrong (basis on slide 23 laser rows), 4 removed; citations 29 ok, 3 imprecise, 1 split. No wrong number.
  Rulings D1552. Audited batch merged: totals 170 findings, 40 citations, 0 errors.
- 2026-12-13 23:55 Reed 2010 DOI confirmed (1 Crossref request); curation add dry run accepted. Full build_views: talks.json
  140 KB; registry / supply views change only in standards count (24 -> 31). validate_db 0 errors / 334 warnings;
  pytest talks + views 20 passed; ruff, mypy, pnpm check (0/0), pnpm test (728 passed), pnpm build pass.
- 2026-12-13 23:57 Local screenshots retaken (0 console errors). Fixes: qualifier symbols (≤ ≥), Value column 110 px,
  Slide column 64 px. Final fresh-context audit of code, view and data launched.
- 2026-12-14 00:08 Final audit (fresh agent, read only): 3 bugs (merge without citations.csv deleted citations; id
  sort as strings; deep link without ?view), 6 rule gaps, 3 data (2 verbatim statements, 1 unit), 7 nits; no wrong
  number in a 21-finding spot check. All fixed; id order closed by rule (auditor rows f201+, app sorts by slide).
  Validator gained layout, citation-status, contact / emoji / token and verbatim checks; `talk` in
  RESTRICTED_CORPORA; 2 new tests. Checks: validate_db 0 errors / 338 warnings (+4 relayed-without-link), pytest 22,
  ruff / format / mypy, pnpm check 0/0, test 728, build pass. Screenshots: deep link reveals its row and keeps
  ?view after close; 0 console errors. Views regenerated after midnight: components.json / people.json differed
  only in generated_on and were restored from HEAD. Stop point: owner review of the local build.

## Phase 2: remaining mixed decks (owner go 2026-12-14: "go on with Tao Yang, Reza and Sahasrabudhe decks, and then cmt and deploy when done")

Plan: one extractor agent per deck (batches `talk_p2_taoyang`, `talk_p2_reza`, `talk_p2_shubhada`; mixed route:
photonics, optical-link and CPO content only, packaging-only items listed for the advanced-packaging-atlas DevLog-019),
then one fresh auditor per deck, rulings, merge from `audited/`, citation resolution (Crossref, one request per work),
full build_views and checks, local screenshots, commit (own files only: the DevLog-033 session's uncommitted files stay
out), push and deploy, live check after the Cloudflare edge settles.

- 2026-12-14 Phase 2 started; three extractors launched.
- 2026-12-14 00:56 Sahasrabudhe / Tandon: extractor 8 findings, 5 citations; audit 3 ok, 3 imprecise, 1 wrong
  (family), 1 removed; merged 7 findings, 5 citations (totals 177 / 45). Reza co-author Alireza Azizi (title slide)
  added to talks.csv speakers; sources row refreshed. Reza extractor 41 findings / 8 citations, audit running.
- 2026-12-14 00:59 Reza: audit 31 ok, 8 imprecise, 2 wrong (kinds / wording), 0 removed, 0 added, no number wrong;
  merged 41 findings, 8 citations (totals 218 / 53). Tao Yang extractor 58 findings / 23 citations; two auditors
  running (slides 5-14 + citations; 15-22). advanced-packaging-atlas DevLog-019: pointers to the packaging parts of
  the four mixed decks appended; that file alone committed and pushed there (5f93670).
- 2026-12-14 01:04 Tao Yang: two auditors (slides 5-14 + citations + summary: 17 ok, 9 imprecise; slides 15-22: 23
  ok, 7 imprecise, 2 removed), no number wrong; merged 56 findings, 22 citations. Totals 274 findings, 75 citations
  over 6 talks. Citations resolved this phase (Crossref, one request each): Lalovic JINST 2023, Hempel pssr 2021,
  Jimenez C. R. Physique 2003, Walker PTL 2002; all queued in talks_repp2026.yaml (5 adds). validate_db 0 errors,
  342 warnings (+4: slide 17 joint-credit rows).
- 2026-12-14 01:08 Full build_views (talks.json 218 KB; components / people views differed only in generated_on,
  restored); ruff, format, mypy, pytest talks + views 22, pnpm check 0/0, test 728, build pass; privacy grep clean
  on every committed file (contact data only in the git-ignored text.md caches). Local screenshots: Reliability 274,
  switch fabric 31, Tao Yang deep link reveals its row, 0 console errors; fixed the detail panel running value and
  parameter together. Committed and pushed to main (deploy workflow on push).
- 2026-12-14 09:15 UTC Deployed: commit 439edcd pushed to main, deploy workflow run succeeded (09:08 UTC). Live check
  after 5 min: https://outside5sigma.com/photonics-atlas/components?view=reliability returns 200, data/talks.json is
  217,647 bytes (same as the local build); headless check shows Reliability 274, the Tao Yang deep link reveals its
  row and keeps ?view after close, 0 console errors. Local dev server (tmux atlas_talks_47613) stopped.
