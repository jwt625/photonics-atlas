# DevLog-035: IEEE REPP 2025 talk slides (corpus `talk`), photonics-atlas and advanced-packaging-atlas

## Request (2026-12-14, Wentao)

"now i have just downloaded REPP 2025 papers in download folder, run them thru the same workflow end to end, and add
relevant ones to advanced packaging atlas as needed etc." Program page given: https://attend.ieee.org/repp/?page_id=2110

Workflow: `.claude/skills/talk-ingest/SKILL.md` run order (steps 0-12), as written up the same day (commit 1cdb320).
"End to end" covers extraction through deploy and the live check, without the pilot stop.

## Input

- 20 slide PDFs `REPP-<session>-<slot>-<name>.pdf` in the owner's download folder (left untouched; copied by
  `talk_extract.py`). Public files at `https://attend.ieee.org/repp/wp-content/uploads/sites/244/<file>`.
- Event: IEEE Symposium on Reliability for Electronics and Photonics Packaging (REPP) 2025, SEMI World Headquarters,
  Milpitas, CA, 2025-11-20 / 21; program (sessions, titles, speakers, affiliations) from page_id=2110, fetched once.
  8 program talks have no slide file (1-6, 2-1 to 2-4, 2-7, 3-4, 3-6, 4-2, 4-3) and are not entered.
- Layouts: 6 one-up decks (1-1, 1-2, 1-4, 1-7, 4-4, 4-7; 16:9 or 4:3) and 14 two-up handouts; 484 slides in all.

## Routing

| Route | Decks | Where |
|---|---|---|
| photonics | 1-4 Kari (Celestial AI, RAS for CPO), 1-5 Tian (Goeroptics, AR diffractive waveguides), 3-2 Vert (PsiQuantum, SiPh heater reliability) | findings here |
| mixed | 1-1 McCann (Amkor, photonics packaging HVM), 3-3 Latkowski (TU/e, glass-based electronic-photonic SiP) | optical content here; packaging content in the packaging atlas |
| packaging | 1-2 Chen, 1-7 Pang, 2-5 Martinez, 2-6 Chen, 3-1 Wu, 3-5 Vecchio, 3-7 Patterson, 3-8 Jain, 4-1 Yun, 4-4 Gelb, 4-5 Opsal, 4-6 Liu, 4-7 Ghaffarian | layer 1 here; findings in the packaging atlas |
| layer 1 only | 1-3 Ma, 2-9 panel (silent data corruption in AI hardware: neither photonics nor packaging) | registry and summary here only |

## Plan

1. photonics-atlas: cache (done), talks rows (program titles; deck titles that differ in notes; title-slide authors in
   notes), registry rows, summaries for the layer-1 decks.
2. Five extractors (one per photonics / mixed deck), fresh auditors, rulings, merge, citations, standards.
3. advanced-packaging-atlas (its DevLog-020): talk tables as new files only (`data/talks/`, schema, validator, merge,
   view `app/static/data/talks.json`, a Talks tab). The uncommitted paper-ingest work of earlier sessions there (14
   data / schema files, DevLog-017 batch b100) is not touched, not rebuilt into views and not committed.
4. Packaging extractors (13 decks plus the packaging parts of 1-1 and 3-3), auditors, merge there.
5. Checks, local screenshots, commit, deploy, live check in both repos.

## Decisions

| id | decision | by |
|---|---|---|
| D1556 | talk_id `repp2025_<session>_<slot>_<name>`: `talk_extract.py --strip-prefix REPP-` drops the file prefix | coordinator |
| D1557 | Speakers as on the program page; other authors on the title slide go into talks `notes` | coordinator |
| D1559 | Kari audit rulings: modelled or assumed failure-rate budgets are performance_value (field_data only for observed fleet or test statistics); system operating targets (uptime, failover, MTTR, diagnostics coverage, hot-plug) are design_rule, qualification_rule only for targets parts are qualified against; a footnote naming the source of one model input makes only that row relayed, derived rows keep the link with cited empty | coordinator |
| D1560 | Vert / Tian audit rulings: model or simulation output is basis speaker_statement (speaker_data only for measured, test or field data); gridline brackets stay in value / value_max when honest, a marker on a gridline is approx at that gridline; bare URL paths are not served as printed citations (site name and date instead) | coordinator |
| D1561 | Packaging-deck audit rulings (apply to both atlases): a table becomes one row per lookup (one row per qualification test with grades and sample plan in condition, not one per grade); acronyms and region codes stay as printed unless the slide expands them (ME, NA, HTD, BPM); a value without a printed unit moves to notes; protocol labels on a diagram are not cited works; vehicle-architecture, marketing and generic intro rows are removed; a modelled number with an explicit hedge keeps the hedge | coordinator |
| D1558 | Packaging atlas gets separate talk tables (new files), not papers.csv rows (papers need a DOI, venue enum and test vehicles; its data files carry uncommitted work) | coordinator |

## TODO

- [x] Cache 20 decks, talks rows, registry rows (validate 0 errors)
- [x] Summaries (layer-1 decks)
- [x] Extract + audit + merge: 1-1, 1-4, 1-5, 3-2, 3-3
- [x] Citations resolved, curation adds, standards rows
- [x] Packaging atlas talk route (infrastructure) + 13 decks + packaging parts of 1-1, 3-3
- [x] Checks, local screenshots, commit, deploy, live check (both repos)

## Progress

- 2026-12-14 09:38 Cached (`talk_extract.py --strip-prefix REPP-`), 20 talks rows, 20 sources rows; validate_db 0
  errors, 342 warnings (unchanged).
- 2026-12-14 09:42 Summaries for the 15 non-extracted decks (one agent; 236-259 characters, longest shared run with a
  slide 8 words) merged from `talk_r25_summaries`. Panel deck holds three panelists' slides (Lerner, Dixit, Haggag):
  talks notes updated. Agent notes kept in mind for the packaging extractors: 1-7 Pang text-thin (picture slides),
  3-1 Wu slides 5-6 missing from the text layer, 4-4 Gelb three movie placeholders, 4-6 Liu and 4-4 Gelb print contact
  data (not entered), 4-5 Opsal is ellipsometry theory without measured data. Five extractors and the packaging-atlas
  infrastructure agent running.
- 2026-12-14 09:47 Kari: extractor 38 findings / 1 citation; audit 21 ok, 14 imprecise, 0 wrong, 3 removed; rulings
  D1559; merged 35 findings (totals 309 / 76). McCann (25 / 6), Vert (27 / 1) and Tian (70 / 4, two auditors) in audit.
- 2026-12-14 09:48 McCann: extractor 25 / 6; audit 18 ok, 6 imprecise, 0 wrong, 1 removed (slide 20 OSAT model, to the
  packaging atlas), 1 citation added (slide-level credit); f01 industry age cleared; merged 24 findings, 7 citations
  (totals 333 / 83).
- 2026-12-14 09:50 Vert: audit 19 ok, 8 imprecise, 0 wrong; merged 27 / 1. Tian: two auditors (A 19 ok, 12 imprecise,
  2 wrong wording, 1 removed; B 31 ok, 5 imprecise); merged 69 / 4. Rulings D1560. Totals 429 findings, 88 citations.
  Component metric to stage: Vert slide 10 Ppi 15 mW room temperature, 12.5 mW cryogenic.
- 2026-12-14 10:05 Latkowski: extractor 50 / 19; audit 36 ok, 4 imprecise, 3 wrong (hidden-label wording, scan
  planes), 7 removed to the packaging atlas (no optical part), 1 added; merged 44 / 19. All five photonics decks
  merged: totals 473 findings, 107 citations. Packaging atlas: route built (DevLog-020 there), 15 talks rows, 9 + 2
  extractors running.
- 2026-12-14 10:09 Photonics side complete. Vert component staged (1 component, P_pi 15 mW room temperature and
  12.5 mW cryogenic, band unspecified: no wavelength printed; fab GlobalFoundries borderline from the acknowledgement,
  PsiQuantum not entered as fab) and merged after a zip backup of `data/components/`. Citation: Minkenberg et al., IET
  Optoelectronics 2021 (10.1049/ote2.12020) confirmed on Crossref, added to `config/literature/curation/talks_repp2025.yaml`
  (curator dry-run accepted). Standards rows added (append-only): DR 4.14, DR-4.5, openEPDA-PDF, openEPDA-PMDF, IEEE
  P3112 (ids follow D59: no body prefix); Latkowski f42 `standard_ids` set. Views rebuilt (people.json restored:
  generated_on only); validate_db 0 errors, 343 warnings (baseline 342 + 1 relayed row without a link); pytest talks /
  views 22 passed; ruff, format, mypy clean on `talk_extract.py`; `pnpm check` 0 / 0, `pnpm test` 728 passed, `pnpm
  build` ok. Local check on port 5291 (`shot.mjs`, finding `fd_repp2025_3_2_vert-f05`, Phase shifter): Reliability 473,
  detail and deep link fine, 0 console errors.
- 2026-12-14 10:09 Packaging atlas: 13 of 15 decks merged (455 findings, 70 citations; audits in its DevLog/audits);
  McCann and Latkowski packaging items in audit. Rulings D1561.
- 2026-12-14 10:15 Photonics commit 13cd37b pushed; Pages deploy succeeded; after the edge wait the live
  `data/talks.json` is byte-identical to the committed view (383053 bytes); `shot.mjs` against
  https://outside5sigma.com/photonics-atlas (finding `fd_repp2025_3_2_vert-f05`): Reliability 473, 12193 components,
  deep link opens the row and keeps `?view=reliability`, 0 console errors. Local dev server stopped.
- 2026-12-14 10:15 Packaging atlas: all 15 batches merged (492 findings, 80 citations; 14 citations resolved on
  Crossref); commit d2b09b7 there (talk files only; its uncommitted paper-ingest work untouched); deploy running.
- 2026-12-14 10:23 Packaging atlas live: deploy of d2b09b7 succeeded, live talks.json identical to the committed view,
  `/talks` shows 15 talks and 492 findings, deep link works, 0 console errors (DevLog-020 there). Run complete.
