# DevLog-038: IEEE REPP 2024 talk slides (corpus `talk`)

Created 2026-12-15. Decision range reserved: D1600-D1619 (above DevLog-036's D1580-D1599).

## Request (2026-12-15, Wentao)

"I have downloaded 2024 REPP slides in local download folder few tens of min ago. Ingest them follow the talk ingest
skill, and merge & push to deploy the updates to prod photonics atlas."

Workflow: `.claude/skills/talk-ingest/SKILL.md` run order (steps 0-12), through deploy and the live check, no pilot
stop (the request names merge, push and deploy). Scope is this atlas only: packaging content is listed for the
advanced-packaging-atlas but not ingested there in this run.

## Input

- 21 symposium decks `REPP<NN><Name>.pdf` (2024-11-07 / 08) and the slides of two of the event's three on-demand
  tutorials (`eps2301a.pdf`, John H. Lau, 305 pages; `fan22.pdf`, Xuejun Fan, 56 pages), both listed on the program
  page. The download folder stays untouched; `talk_extract.py` copies.
- Program (sessions, titles, speakers, affiliations): https://attend.ieee.org/repp/?page_id=1719, fetched once.
  12 program talks have no slide file (3, 6, 8, 11, 14, 17, 19, 22, 26, 27, 28, 30) and are not entered.
- The number in the file name is the running program position over both days.

## Routing

| Route | Decks | Where |
|---|---|---|
| photonics | 13 Matres (GDSFactory, photonic design software), 21 Coenen (imec, hybrid integrated lasers), 29 Harsanyi (BME, LED optoactive materials) | findings here |
| mixed | 18 Bhattacharya (A*STAR IME, co-packaged optics), 31 Blattau (Ansys, LED solder joints), Lau tutorial (only its section on the solder sealing ring of a photonic switch) | optical content here; the rest listed for the packaging atlas |
| packaging | 01, 02, 04, 05, 07, 09, 10, 12, 15, 16, 20, 23, 24, 25, 32, 33, Fan tutorial | layer 1 here (cache, registry, summary) |

## Plan

1. Cache, talks rows, registry rows, summaries (layer 1) for all 23 decks.
2. Six extractors (one per photonics / mixed deck), one summaries agent, fresh auditors, rulings, merge.
3. Citations, standards, views, checks, local look, commit, deploy, live check.

## Decisions

| id | decision | by |
|---|---|---|
| D1600 | talk_id `repp2024_<position>_<name>`: `talk_extract.py` now separates a leading number from the name (`REPP18Bhattacharya` -> `18_bhattacharya`); older ids unchanged | coordinator |
| D1601 | The two tutorial decks are part of the event page and enter as talks of REPP 2024 (session "Tutorials", no session number); notes say they are on-demand tutorials and give the date printed on the deck | coordinator |
| D1602 | Lau tutorial: the flip-chip VCSEL case (slides 114-121) is optical content too and is extracted with the photonic-switch sealing ring (slides 159-164, solder constants on 132); the other slides are packaging only | coordinator |
| D1603 | Tutorial PDF addresses are not known (the host answered HTTP 504, then 403): the talks rows and finding links use the tutorial's page address, without a page anchor | coordinator |
| D1604 | The 17 packaging decks stay `packaging`: the only optical number in them is a relayed line on the Intel deck's slide 11 (optical loss at 1300 nm of silicon 0.5-1.5 and glass-core 0.1-0.2 dB/cm), listed here and not entered as a finding | coordinator |
| D1605 | Matres (GDSFactory): 3 design-flow rows kept; download / contributor / integration counts, the foundry logo wall, a software speed comparison and product feature lists are not findings | coordinator, audit 2026-12-15 |
| D1606 | Blattau (Ansys): all audit changes; simulated cycles are `test_method`, not `stress_test`; an unsourced market share on an intro slide is removed | coordinator, audit 2026-12-15 |
| D1607 | Harsanyi (BME): measured ageing results are `performance_value`, the test conditions have their own rows; one row per printed test condition (no merge of two conditions into a range); conditions named with a standard are entered as printed with a note that they are not checked against it | coordinator, audit 2026-12-15 |
| D1608 | Bhattacharya (A*STAR IME): no row from slide 10; a figure is `speaker_data` only when that slide says measured or fabricated; conflicting data rates (1.6 Tbps / 800G) are stated in the row itself | coordinator, audit 2026-12-15 |
| D1609 | Standards rows added with empty titles: LM-80, JESD22-A110, JESD22-A101, IEC 60749-5 (printed on Harsanyi's slides) | coordinator |
| D1610 | Lau tutorial: one row per material set and case (16 rows from 21); the simulated thermal cycle is `test_method` as in D1606; handbook footnotes keep their citation rows (route none) | coordinator, audit 2026-12-15 |
| D1611 | Coenen (imec): all changes of both audits; a reference number printed in a table copied from another paper gives no citation link; two author-year labels identified through the reference list of the group's 2023 paper | coordinator, audit 2026-12-15 |

## TODO

- [x] Cache 23 decks, talks rows, registry rows
- [x] Summaries (layer-1 decks)
- [x] Extract + audit + merge: 13, 18, 21, 29, 31, Lau section
- [x] Citations, standards rows
- [x] Checks, local look, commit, deploy, live check
- [x] Packaging items listed for the advanced-packaging-atlas (below; not ingested in this run)

## For the advanced-packaging-atlas (not ingested in this run)

- 17 packaging decks: 01, 02, 04, 05, 07, 09, 10, 12, 15, 16, 20, 23, 24, 25, 32, 33 and the Fan tutorial.
- Packaging parts of the mixed decks, listed by slide in `data/_staging/talks/talk_r24_<bhattacharya|blattau|lau>/REPORT.md`:
  Bhattacharya slides 5, 7, 11, 15-22 (bridge interposer, board-level thermal cycling table, hybrid bonding); Blattau slides 5-7, 10,
  11, 14, 18, 19 (insulated metal substrate boards, dielectric modulus, solder life equation); Lau slides 3-113, 122-158, 165-304.

## Open

- Missing orgs: Binghamton University, Scania, University of Bologna, GDSFactory, Budapest University of Technology and Economics, Lamar
  University (affiliations of the talk rows).
- The PDF addresses of the two tutorials (the host refuses automated requests).
- Standards printed only on packaging slides: JESD22-B111, JESD22-B103, IPC/JEDEC-9702, JEP154 (Lau, slide 49).
- `tests/test_supply.py::test_rebuild_reproduces_tables` keeps failing on hand-added standards rows (recorded in DevLog-007).

## Progress

- 2026-12-15 00:38: layer 1 done. 23 decks cached (21 symposium decks 503 slides, tutorials 305 and 111 slides), 23 talks
  rows, 23 registry rows (second run 0 changes; two REPP 2025 registry notes refreshed from `talks.csv`). Two decks
  needed a fallback in `talk_extract.py` `frames()` (frames narrower than 60 % of the page; picture slides whose
  clip rectangle is the frame): the frames of all 46 cached 2025 / 2026 decks are unchanged; new test
  `test_handout_frames`. Validator 0 errors.
- Missing orgs (no `org_ids`): Binghamton University, Scania, University of Bologna, GDSFactory, Budapest University of
  Technology and Economics, Lamar University; on title slides also Malardalen University and EFI-labs.
- 2026-12-15 00:39: six extractors and the summaries agent started.
- 2026-12-15 00:40: summaries of the 17 packaging decks written (numbers checked at the slides).
- 2026-12-15 00:47: six decks extracted; four audited and merged: Matres 3 findings (11 before audit), Blattau 26 (28), Harsanyi 35
  (42), Bhattacharya 16 (16), 12 citations. Totals 553 findings, 119 citations, validator 0 errors. Coenen (59 findings, two auditors)
  and the Lau tutorial's optical cases (21) are in audit. Eight cited works confirmed on Crossref; three imec laser papers go to the
  literature queue (`config/literature/curation/talks_repp2024.yaml`).
- 2026-12-15 00:48: Lau tutorial audited and merged: 16 findings, 13 citations (4 with a confirmed DOI).
- 2026-12-15 00:49: Coenen audited (two auditors) and merged: 58 findings, 11 citations. Run totals: 154 findings (177 extracted), 36
  citations, 10 cited works confirmed on Crossref, 5 laser papers for the literature queue; atlas totals 627 findings, 143 citations, 69 talks.
- 2026-12-15 00:51: views rebuilt (only talks, registry and supply changed); validator 0 errors, 370 warnings (10 more: relayed rows with a joint
  credit); ruff, mypy, talk and view tests pass; app check 0 errors. Detail panel: no page anchor for web-page decks, no leading dot
  for a session without a number, no repeated year. Local look: 0 console errors.
- 2026-12-15 00:59: commit 1b84e63 pushed and deployed (run 49501618235); after the 5 min edge wait the live `talks.json` has the local size
  (540108 bytes), the deep link to a new finding opens its panel, 0 console errors. The run is closed.
