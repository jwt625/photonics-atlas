# DevLog-043: conference paper scoping (OFC, ECOC, ISSCC, IEDM, VLSI, ECTC, CLEO, IPC and related)

Created 2026-12-18. Decision range reserved: D1760-D1779 (above DevLog-042's D1740-D1759).

## Request (2026-12-18, Wentao)

"let's start proposing and scoping the next batch focusing on conference papers, e.g., iedm, isscc, ecoc, ofc etc. ...
dispatch subagents to obtain catalog of the conference publications from these conferences. Starting from this year and
backward. Scope top 500 optics/photonics/lasers/packaging relevant papers for each year."

## Starting point

The literature pipeline of DevLog-006 (S1 enumerate, S2 regex prefilter, S3 LLM scoring, S4 curation, S5 rule-based
selection) already harvested conference venue-years 2016-2025 into the git-ignored pool `cache/literature/pool/`
(`config/literature/venues_conferences.yaml`, lane `conferences`). Records per year in the pool (2016 -> 2025):

| Conference | Pool now | Gap |
|---|---|---|
| OFC | 679-785 per year, 2016-2025 | 2026 is a local corpus (830 presentations, `ofc2026:` sources), not in the pool |
| CLEO | 1553-2712 per year, 2016-2025 | 2026 |
| ECOC | 2016: 32 (incomplete), 2017-2021: 278-475, 2023: 451 (IET), 2025: 533 | 2022, 2024, 2026; 2016 incomplete |
| IEEE Photonics Conference (IPC) | 204-369, 2016-2025 | 2026 |
| Group IV Photonics / Silicon Photonics Conference | GFP 2016-2019, 2021; SiPhotonics 2023-2025 | GFP 2020, 2022; 2026 |
| Advanced Photonics Congress (IPR) | 155-806, 2016-2025 | 2026 |
| IEDM | 223-298, 2016-2025 (whole program) | 2026 (held 2026-12) |
| VLSI Symposia | 53-249, 2016-2024 | 2025, 2026 |
| ISSCC | none | 2016-2026 |
| ECTC | none here (left to the advanced-packaging atlas, whose pool holds ECTC 2022-2026, 369-424 per year) | 2016-2021 harvest; 2022-2026 import |

## Plan

1. Catalogs (this step, four agents in parallel): fill every gap above, newest year first, and audit the coverage of
   the existing 2016-2025 pool against official paper counts. Metadata only (Crossref, OpenAlex, official program /
   table-of-contents pages for counts); no PDFs, no browser, generic User-Agent, rate limits of `litfetch`.
2. Scoping rubric (coordinator, after the catalogs): the DevLog-006 rubric scores integrated-photonics component
   results; conference scoping widens it to optical interconnect circuits and links (transceiver EIC / PIC, optical
   I/O, SerDes for optics), co-packaged optics and photonic packaging, lasers and laser sources, and photonic devices
   on CMOS / BEOL processes. Regex prefilter per conference (IEDM / ISSCC / VLSI / ECTC are mostly not photonics), then
   LLM scoring 0-10, then rank.
3. Selection: top 500 per year across all conferences (reading of the request; per-conference counts are tabled so a
   per-conference cut can be taken instead), from 2026 backward. Then retrieval queue rows (routes as DevLog-006:
   arXiv, IEEE twin, Optica OA, manual) and daily distill batches.

## Decisions

| id | decision | by |
|---|---|---|
| D1760 | Conference scoping starts with catalog completion in four parallel agents: (A) ISSCC 2016-2026, VLSI 2025-2026, IEDM 2026; (B) ECTC 2016-2026 (2022-2026 imported read-only from the advanced-packaging atlas pool, 2016-2021 harvested); (C) 2026 photonics conferences (OFC 2026 mapped onto the local corpus, CLEO, ECOC, IPC, Silicon Photonics, Advanced Photonics Congress); (D) gaps ECOC 2016 / 2022 / 2024, GFP 2020 / 2022, and a coverage audit of the 2016-2025 pool against official counts. New venue keys go in per-agent config files `config/literature/venues_conf_<group>.yaml` (lane `conferences`); pool files stay git-ignored; coverage tables committed under `data/_staging/literature/conferences/` | coordinator |
| D1761 | Scoping design accepted (`config/literature/scoring_prompt_conferences.md`, `config/literature/buckets_conferences.yaml`, `scripts/conf_prefilter.py`; prefilter 2026: pool 5,763 -> 4,429 candidates in 30 batches, 161 already in the atlas (145 OFC 2026 presentations with component rows); 2025: 5,520 -> 4,313 in 29 batches; topic-filter survivors 2026 / 2025: ISSCC 19 / 20, IEDM 30 / 37, VLSI 17 / 17, ECTC 54 / 28). Coordinator ruling on the rubric: the request names optics, photonics, lasers and packaging, so (a) a quantum / LiDAR / microwave-photonics / photonic-computing chip with its own measured component metrics takes no adjacent penalty (only application-level demonstrations do), (b) fiber lasers / amplifiers move from out of scope to adjacent; laser material processing, fiber sensors, image sensors stay out. Pilot of 104 records (scored before the ruling) projects about 450 papers at 8+ and 560 at 7+ in 2026 (+-50 %). Selection rule proposed by the design agent (score order, 7+ eligible, topic cap 30 %, floors 25 for packaging and link circuits, 4 per senior author per topic, title-only records need 8) held until the first five 2026 batches are scored | coordinator |
| D1762 | Calibration (2026 batches 01-05, 740 records, three scorers): 95 at 8+ (12.8 %), 113 at 7+ (15.3 %); projection for 2026's 4,429 candidates about 570 at 8+ and 680 at 7+, so the top 500 fills from score 8 down. Pilot overlap: 5 of 5 identical. Rubric ruling on the cases the scorers split on: only optical-component metrics lift the adjacent penalty (sensor sensitivity, quantum-state, RF-domain and dynamics figures keep it); free-space SNSPD / SPAD cameras out, single-photon detector devices in; 'proposed ... achieving' without a stated measurement is not measured. The calibration batches are re-checked for these calls in the final consistency pass on records scored 6-9; remaining 25 batches of 2026 dispatched | coordinator |
| D1763 | Fiber ruling after 23 batches: the batch 12-13 wording (fiber lasers / amplifiers with own metrics take no penalty) pushed ultrafast fiber oscillators and metrology combs to 8. Now: fiber designs, splices, fiber lasers and combs with own metrics take no penalty but cap at 7 (medium tier); transmission-band doped / Raman / parametric fiber amplifiers stating gain or noise figure score as components; ultrafast / mode-locked / spectroscopy fiber lasers keep the penalty. Batches scored before this go through the consistency pass for every fiber record | coordinator |
| D1764 | 2026 scoring complete: 4,429 records, 30 batches, check ok 0 errors; 559 at 8+, 685 at 7+, 943 at 6-9, 9 capped rows. Consistency ruling written into the prompt from the scorers' hard calls: photonic-die packaging high tier with mechanical metrics, electrical CPO packaging adjacent; free-space metasurfaces / bulk optics adjacent, bulk lasers out; industrial platform papers with own measured link hardware are dedicated; own-hardware test by institution; UTC-PD THz emitters adjacent. Consistency pass rechecks the 6-9 records and every fiber row (restoring flags dropped to reach the cap) before selection | coordinator |
| D1765 | Selection rule adopted as proposed (D1761) and coded as `conf_prefilter.py select`: score 7+ eligible (8+ without abstract); rank by score, then record claim, industrial, conditions, numbers, then a fixed hash; floors 25 packaging and 25 link circuits (`eic_for_optics`) taken first; at most 30 % per topic; 4 per last author per topic. Already-in-atlas papers are not candidates and are counted per conference. Dry run on 2026 before the consistency pass: 500 selected, cut inside score 8 except the link-circuit floor, which only 13 papers at 8+ can fill (12 taken at 7); senior-author limit drops 7 papers | coordinator |
| D1766 | Measured reading corrected: my scorer briefs since batch 22 said "present or propose with no word of measurement is not measured"; conference abstracts say "we present" for fabricated hardware, so clear devices lost +3 (e.g. a 192 GBd graphene detector and a Ge photodiode at OFC 2025 scored 5-6). Now: stated device performance figures mean `measured` unless the record says design / simulation / model / concept / proposal. Consistency pass scope widened to rows with numbers but not measured and not sim_only | coordinator |
| D1767 | 2026 consistency pass done (three agents, about 1,330 rows rechecked, 100 changed, logs consistency_A/B/C.jsonl): 8+ 559 -> 558, 7+ 685 -> 698. Ambiguities ruled as the agents kept them: fiber connectors are packaging (8), splices capped 7; LCoS wavelength-selective switches are switches (not bulk optics); a fiber amplifier with only pump efficiency is capped 7; a metasurface fiber-to-chip coupler is a coupler; photon-pair rate counts as efficiency. 2026 selection written (`selection_2026.md`): 500 of 4,429; CLEO 171, ECOC 106, ACP 64, CLEO-PR 41, OFC 36 (+145 already in the atlas), Silicon Photonics 29, ECTC 17, Advanced Photonics Congress 12, IEDM 8, ISSCC 8, VLSI 8; lowest score 7 only through the link-circuit floor (17 eligible, all taken) | coordinator |
| D1768 | 2026 selection audit ([audit](audits/2026-12-19-conference-selection-2026-audit.md): precision 3 clear misses / 60, recall 3 / 40 at 7-8, 22 strong 7-8 left out, 14 strong below 7) accepted with these fixes: (1) new `fit` 0-3 field from a separate pass (`config/literature/fit_prompt_conferences.md`) ranks score ties (423 papers at 8 were cut by hash) and lets fit-3 records with an abstract enter at 6; (2) `industrial` left out of the rank (no affiliations on Optica venues); affiliation backfill deferred; (3) invited industry talks keep the review penalty and go to a separate talk-ingest list (`talk_route`); (4) every fiber amplifier capped at 7, distributed amplification in transmission fiber is system_level; (5) packaging floor 45; (6) link-circuit floor only for rows measured with optics; (7) per-author limit only below score 9 | coordinator |
| D1769 | Fit pass done on 2026 (967 rows at 6+ plus audit rows; fit 0/1/2/3 = 3/389/331/244; 11 score changes: fiber amplifiers capped, distributed parametric amplification system_level, CPO optical-engine assembly 6 -> 8; 5 talks to the talk-ingest list). Ranking by score then fit still cut core papers at 7 below medium-tier 8s, so the rank is now score + fit, then score. 2026 selection final: 500 (CLEO 153, ECOC 112, ACP 71, CLEO-PR 42, OFC 34 + 145 in the atlas, Silicon Photonics 27, ECTC 26, APC 13, VLSI 8, IEDM 7, ISSCC 7); packaging 45, transceivers and links 53, modulators 89; 77 papers at 8+ left out, 72 of them fit 1 (quantum, sensing, nonlinear, fiber) | coordinator |
| D1770 | 2025 consistency + fit pass done (three agents, about 1,870 rows rechecked, 69 score changes; fit on 1,029 rows at 6+; 12 talks to the talk-ingest list). 2025 selection: 500 of 4,313 (CLEO 134, OFC 114, ECOC 87, ACP 73, IPC 31, Silicon Photonics 28, ECTC 11, APC 11, VLSI 5, IEDM 4, ISSCC 2; packaging 33 = all eligible). The talk list now leaves out papers that are already selected. Diode lasers in free-space external cavities are adjacent (bulk optics), not out | coordinator |
| D1771 | 2024 consistency done: two passes on batches 01-14 (16 score changes), final hard-case pass on all 35 batches (86 rows: 11 score changes, 76 adjacent rows set to fit 0) and two coordinator fixes (a design-rule waveguide paper not measured, 8 to 5; a UTC photodiode whose abstract states achieved figures measured, 2 to 8). Rulings: an invited talk presenting the speaker's own new device with figures is dedicated + measured; a transceiver paper about the equalizer is system_level; adjacent rows take fit 0; micro-LED ruling added to the prompt (guided short-reach links high tier, free-space visible-light links adjacent, displays out). 2024 selection: 500 of 5,241 (CLEO 154, OFC 117, Silicon Photonics 52, ACP 46, IPC 38, CLEO-PR 34, ECOC 26, ECTC 17, APC 7, IEDM 3, ISSCC 3, VLSI 3; packaging 43 = all eligible; lowest score 7); 5 talks to the talk-ingest list | coordinator |
| D1772 | 2023 scored: 27 batches, 3,996 candidates (prefilter D1771 commit); final hard-case pass over all batches (61 rows, 19 score changes: kW fiber lasers out as materials processing, discrete resonators and metasurfaces adjacent, electronic ICs never measured with optics not eic_for_optics, deployment papers without figures to the talk list, switch fabrics as components, adjacent rows fit 0). 2023 selection: 500 of 3,996 (CLEO 162, OFC 96, ECOC 74, ACP 54, IPC 35, Silicon Photonics 33, APC 19, ECTC 17, IEDM 4, VLSI 4, ISSCC 2; packaging 29 = all eligible; lowest score 7); 5 talks to the talk-ingest list. 2022 prefilter: 6,354 records -> 5,305 candidates in 36 batches; scoring under way. Briefs now also state: packaging with no optical element is out; discrete resonators are bulk optics; imaging photodetectors out; SFDR is a modulator metric | coordinator |
| D1773 | 2022 scored: 36 batches, 5,305 candidates; final hard-case pass over all batches (17 rows, 54 field changes: five kW fiber lasers out as materials processing, a phototransistor with electrical gain only and a multicore-fiber skew measurement out, measured dropped on four records with no stated figures (one interposer record moves to the talk list), two electronic ICs never measured with optics to other, fiber cap 7 on a fan-in / fan-out). 2022 selection: 500 of 5,305 (CLEO 201, OFC 96, IPC 54, ACP 48, CLEO Pacific Rim 31, ECOC 30, APC 27, ECTC 6, IEDM 3, VLSI 3, ISSCC 1; packaging 25 = all eligible; lowest score 7); 9 talks to the talk-ingest list. 2021 prefilter: 4,946 records -> 3,833 candidates in 26 batches; scoring under way. Owner 2026-12-19: pause the scoping after 2020 | coordinator |
| D1774 | 2021 scored: 26 batches, 3,833 candidates; final hard-case pass (28 rows, 77 field changes: measured off for 7 records with no or only simulated figures, 4 receiver / DSP schemes to system_level, 4 fiber-measurement or free-space / IR detector records out, ultrafast Er amplifier from out to adjacent (peak power of pulses is not the kW-class rule), cap 7 on pump-diode minibars, 3 electronic ICs never measured with optics to other, adjacent rows fit 0). 2021 selection: 500 of 3,833 (CLEO 157, OFC 116, ACP 59, ECOC 50, IPC 42, Group IV Photonics 31, APC 26, ECTC 7, VLSI 7, IEDM 4, ISSCC 1; packaging 23 = all eligible; lowest score 7); 6 talks to the talk-ingest list. 2020 prefilter: 5,726 records -> 4,659 candidates in 32 batches; scoring under way. Scorer brief kept in one shared file from this point (same text as the 2022 briefs plus: no stated figures = not measured, DSP-subject transceivers system_level, sensors out) | coordinator |
| D1775 | 2020 scored: 32 batches, 4,659 candidates; final hard-case pass (126 rows, 263 field changes: measured off on 73 rows at score 6+ with no stated figure, ratio-only or qualitative claims; cap 7 removed from 41 non-fiber rows that the scorers had capped (integrated lasers and combs; the brief wording 'lasers, combs' was read too widely, fixed to 'fiber items only'); cap added to a multicore-fiber switch and a 364 W fiber laser (sub-kW, no longer out); invited overview talks with own device figures counted as device papers). Score 8+ 443 -> 463, 7+ 613 -> 605. 2020 selection: 500 of 4,659 (CLEO 176, OFC 126, IPC 54, ACP 40, ECOC 38, APC 26, CLEO Pacific Rim 26, ECTC 4, VLSI 4, IEDM 3, ISSCC 3; packaging 17 = all eligible; lowest score 7); 6 talks to the talk-ingest list. Same paper at two conferences: 9 pairs found; one pair is selected twice (CLEO JTh2F.17 and CLEO Pacific Rim C2C_3), to be merged at ingestion. Known difference between years: the no-figure scan for measured ran over all 2020 rows at 6+, while 2021-2024 applied it to hard cases only. Owner 2026-12-19: scoping paused here (2019 not started) | coordinator |

## TODO

- [ ] Catalog agents A-D; coverage tables checked by the coordinator
- [ ] Scoping rubric and prefilter for conference papers
- [ ] Scoring 2026, then 2025, 2024, ... ; top 500 per year
- [ ] Owner review of the proposal and the per-year lists; then queue rows

## Progress log

- 2026-12-18 22:57: plan written; catalog agents A-D dispatched.
- 2026-12-18 23:04: catalog C done ([coverage_c](../data/_staging/literature/conferences/coverage_c.md)): 2026 pool 4,462 records, 97.3 % with
  abstract: OFC 793 / 793, CLEO 1574 / 1575, ECOC 673 / 673 (Optica publishes ECOC from 2026, prefix 10.1364/eceoc.2026), Advanced Photonics Congress
  189 / 189, Silicon Photonics 74 / 74, ACP 651 / 651, CLEO-PR 508 / 508; IPC 2026 not indexed yet (left in the config). OFC 2026: all 793 papers map to
  presentation codes of the local corpus; 37 corpus presentations have no paper (withdrawn, plenary, symposium, invited / panel talks). Coordinator
  recounted the pool files (lines, unique DOIs, abstracts): as reported. Optica records carry no affiliations in Crossref.
- 2026-12-18 23:06: catalog B done ([coverage_b](../data/_staging/literature/conferences/coverage_b.md)): ECTC 2016-2026 in the pool, 4,150 records
  (4,051 papers after front matter; every paper with an abstract). 2022-2026 imported read-only from the advanced-packaging atlas (100 % of the
  Xplore table of contents, session in `notes` for 1,840 papers); 2016-2021 from Crossref by proceedings title + OpenAlex abstracts (92-99 % of the
  printed program counts; 2019 / 2021 programs give only "over 350"). Front matter to drop in the prefilter. Coordinator recounted the pool files;
  the advanced-packaging atlas working tree is unchanged.
- 2026-12-18 23:13: catalog A done ([coverage_a](../data/_staging/literature/conferences/coverage_a.md)): ISSCC 2016-2026 (268-343 records a year
  incl. session overviews and forums; paper-like 206-272 vs official 195-257, the excess being plenary and invited papers; no official 2023 count),
  VLSI 2025 (272) and 2026 (255), all through OpenAlex with a Crossref completeness cross-check (3 Crossref-only papers added). IEDM 2026 is not
  indexed yet: 279 records (276 papers + 3 keynotes) parsed from the official program PDF of 2026-11-24, flagged program-only, no DOI; photonics in
  sessions 8 and 26. Coordinator recounted the pool files. Front matter labelled as papers stays in the pool for the prefilter to drop.
- 2026-12-18 23:14: catalog D done ([coverage_d](../data/_staging/literature/conferences/coverage_d.md)): ECOC 2024 (516), 2022 (456) and 2016
  (427) equal the official proceedings tables of contents; these years have no DOIs (IEEE Xplore without DOI; Crossref / OpenAlex empty), so the
  records come from the printed tables of contents (title, authors, page, paper code; no abstracts). GFP 2020 not held; no GFP 2022 (the Silicon
  Photonics Conference starts in 2023). ECOC 2017-2021 within 2 % of official counts. Below 85 % or structural: VLSI Circuits 2016-2021 missing
  (separate symposium before 2022), VLSI Technology 2021 53 / 107, GFP 2019 81 %, GFP 2018 85 % (publisher side), ACP 2019 none. CLEO 2019 and CLEO-PR 2022
  hold IEEE copies of Optica papers (title dedupe in the prefilter). Coordinator recounted the three new files. Re-harvest of VLSI Circuits
  2016-2021, VLSI Technology 2021, GFP 2019, ACP 2019 and a committed table-of-contents parser sent back to the same agent.
- 2026-12-18 23:20: catalog D re-harvest done: VLSI Circuits 2016-2021 (108-144 a year, equal to the Crossref deposits), VLSI Technology 2021
  107 / 107 and ACP 2019 574 / 574 from the printed tables of contents, GFP 2019 165 / 165. The table-of-contents route is now
  `scripts/conf_toc_parse.py` (needs poppler `pdftotext`; PDFs git-ignored under `cache/literature/conf_toc/`, source URL and sha256 in
  `config/literature/venues_conf_d.yaml`); it reproduces the three ECOC files byte for byte. Coordinator ran ruff on the script, checked the ignore
  rule and recounted the new files. Every gap of the catalog plan is closed except IPC 2026 (not indexed yet) and the IEDM 2026 DOIs (program only).
- 2026-12-18 23:28: scoping design done (D1761); rubric ruling applied; 2026 batches 01-05 dispatched to three scorer agents as the calibration step (one also re-checks the pilot overlap).
- 2026-12-18 23:35: calibration batches 01-05 scored and validated (D1762); rubric clarified; batches 06-15 dispatched to five scorers.
- 2026-12-18 23:41: 2026 batches 12-13 scored (15 + 24 at 8+, 23 + 27 at 7+). Prompt wording clarified (D1762 unchanged): a fiber laser or amplifier stating its own gain / power / linewidth takes no adjacent penalty; a Raman PCF amplifier (25.9 dB gain) scored 6 under the old wording is flagged for the consistency pass.
- 2026-12-18 23:48: 2026 batches 06-11, 14-23 scored (out_batch files, all check ok). Fiber ruling D1763 written into the prompt.
- 2026-12-18 23:52: 2026 batches all scored (D1764); 7+ by conference: CLEO 236, ECOC 142, ACP 90, CLEO-PR 60, OFC 53 (+145 OFC already in the atlas), Silicon Photonics 34, ECTC 26, Advanced Photonics Congress 18, VLSI 9, IEDM 9, ISSCC 8. `conf_prefilter.py check` accepts an optional `cap` key.
- 2026-12-18 23:53: consistency pass on 2026 started (three agents, batches 01-10 / 11-20 / 21-30, rows at 6-9, fiber and capped rows, hard-case list); `select` coded and dry-run (D1765). 2025: batches 01-08 scored.
- 2026-12-18 23:59: 2026 selection done (D1767). 2025: batches 01-18 scored, 19-29 running. 2024 prefilter written: 6,400 records -> 5,241 candidates in 35 batches (IPC 2024 included); scoring started.
- 2026-12-19 00:05: selection audit back; fixes D1768 coded in `select` (fit rank, floors, author limit, talk list); fit pass on 2026 (960 rows at 6+) dispatched.
- 2026-12-19 00:11: 2026 selection final (D1769). 2025 consistency + fit pass running (3 agents); 2024 batches 01-10 scored, 11-18 running.
- 2026-12-19 00:16: 2025 selection done (D1770). 2024: batches 01-14 scored, 15-26 running.
- 2026-12-19 00:40: 2024 selection done (D1771). 2023: batches 01-12 scored, 13-27 running; hard cases logged for a final pass.
- 2026-12-19 01:09: 2023 selection done (D1772). 2022: batches 01-14 scored, 15-22 running.
- 2026-12-19 01:20: 2022 batches 15-36 scored (all 36 done, hard cases logged); 2022 final hard-case pass dispatched. 2021 prefilter run: 26 batches (prefilter_2021.md); scoring of batches 01-14 dispatched.
- 2026-12-19 01:23: owner: pause the conference scoping after 2020 (finish 2022, 2021, 2020 selections; do not start 2019).
- 2026-12-19 01:24: 2022 selection done (D1773). 2021: batches 01-14 scoring.
- 2026-12-19 01:41: 2021 selection done (D1774). 2020: batches 01-18 scored, 19-32 running.
- 2026-12-19 01:47: cap check: the scorer briefs since 2022 listed "lasers, combs" among capped items; the Fiber ruling caps fiber items only. Capped rows of 2022 (19) and 2021 (11) checked by title: all are fiber items (fiber lasers, FOPA / BDFA / EYDFA amplifiers, supercontinuum and splices in fiber, fiber-cell and fiber-interferometer devices) or score below 7, except one doubtful row (2022 vortex isolator, 7); no integrated laser was held down, so the 2021 and 2022 selections stand. Shared brief wording fixed (fiber items only); 2020 final pass told to remove caps from non-fiber rows. 2020: all 32 batches scored; final pass running.
- 2026-12-19 01:53: 2020 selection done (D1775). Conference scoping paused after 2020 as the owner asked; 2019-2016 not started.
