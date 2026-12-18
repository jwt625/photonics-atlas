---
title: "Scorecard audit: jayatilleka2019-si-16x16-ring-switch"
date: 2026-12-18
mode: fresh-context, read-only (skill step j2, scorecard audit)
---

# Scorecard audit: jayatilleka2019-si-16x16-ring-switch (2026-12-18 01:33 PST)

**Verdict: 7 of 7 scores agree.** Five low findings, all wording or missing record in the basis and notes (C1-C5); no score changes.

| | Card | Mine |
|---|---|---|
| Overall | 3.9 (27/7 = 3.86) | 3.9 (27/7 = 3.86) |
| Above the 3.0 gate | yes | yes |

I scored each aspect from the record and the rubric, then compared with the card. Read: `pic_layouts/SCORECARD.md` (with the 2026-12-18
clarifications), `params.md`, `chip.yaml`, `config/` (scale, placement, cells), `netlist.yaml`, `outputs/lvs/report.md`, the run logs
`.scratch/run_{build,checks,lvs,negtests}_20261218-011718.log`, the fidelity, structure and final audits of 2026-12-18, DevLog-041 (D1701, D1704,
D1707, progress log to 01:28), the doerr2011b scorecard audit as model, and the 18 other scorecards. Opened: `references/fig5_die.png`,
`references/fig5_cell.png`, and three 4x compares of `outputs/layout.gds` (picture | layout | overlay): top-left (die px 150-330, 80-250; rows 1-2,
columns 2-3, under the authors' white bar and L1 path), top-right (1170-1345, 90-250; rows 1-2, columns 15-16, under the arrows) and bottom-right
(1170-1345, 1160-1312; rows 15-16, columns 15-16, under the diagonal path). Paths are relative to the chip folder unless they start with `DevLog` or
`pic_layouts`. "Die px" are px of `references/fig5_die.png`. My own probes (column-guide line, strip edge lines, pad extents) ran as scratch
scripts, not committed; their single-cell values are not masked for the annotations, so only medians are quoted.

## Per aspect

| Aspect | Given | Mine | Agree | Reason |
|---|---|---|---|---|
| Scale | 4 | 4 | yes | One stated line located at both ends: the printed 2.35 mm arrow, tips on the photograph's top and bottom edges (1215 px, 1.9342, 1.928-1.940, +-0.3 %); the printed 2.6 mm width is the other side of the same photograph size (one statement, as rombouts2025) and agrees (1.956, 1.919-1.994). The 80 um pad is a check, not a line: its extent on the die reads 39.0-44.9 px depending on axis and edge criterion (below), +-7 %, wider than the 2 % that anchor 5 needs. For the same reason its y reading (40.1 px, 1.995) is not a conflict. See C1, C2, R5 |
| Placement | 4 | 4 | yes | Lattice offset found (final audit N1, up to 2.8 px) and fixed by a refit on sharp features. My own probe of the refit agrees: column-guide line, per-column medians -0.55 to +0.64 px for columns 3-16 and +1.41 for column 2; row strip edge lines, per-row medians within about 1 px of each other for rows 3-16. The guide line on the die is 4-5 px wide at half depth (median profile of 144 cells), so residual medians of about 1 px and single-cell residuals up to 2.55 px are below one feature width. The cells under the authors' boxes are part of a fit compared on 255 cells and fitting (rubric: region placed by a line fit), and the three 4x compares show them on the picture. Not 5: an offset was found |
| Geometry | 3 | 3 | yes | Stated: ring radius 8 um, heater 12.55 um, pad 80 um. Assumed: crossing core (arm 3.0, centre 1.2 um), guide core 0.5 um, ring-bus gap 0.2 um (`config/cells.yaml` lines 14, 19, 25, 26). The crossing is a main device (one per cell, 15-30 on every path, its loss stated) and its defining dimensions are assumed, so anchor 4 fails (rubric: main devices). geravand2025 states ring radius, gap and coupler length and has 3; chen2012a has 4 with its crossing stated. Not 2: 6 assumed tags against 38 measured |
| Optical | 4 | 4 | yes | 256 rings and crossings; L1 (1 ring, 15 crossings), L16 (1, 30), diagonal (31, 30) traced by the fidelity and final audits; checks conn 0 over 1056 optical connections. The 48 port couplers (off the picture, type not stated) are end parts withheld, so not 5 |
| Electrical | 4 | 4 | yes | 257 nets, 257 labelled; every pad traced to its inner contact, every outer contact to the ground bus (fidelity audit, traced independently). The 0.5 um metal landing beyond each contact is `[assumed]` (`config/cells.yaml` line 50): an assumed contact dimension inside a device, "a few widths assumed" (4). See C3 |
| Completeness | 5 | 5 | yes | `outputs/lvs/report.md`: exact 2369, none 48, total 2417 = 98.014 %; 0.98 x 2417 = 2368.7, so 2369 is the least that reaches the line. Entries counted as they are (rubric). See C4 |
| Review | 3 | 3 | yes | Fidelity (0 high / 1 medium / 7 low), structure (0 / 4 / 7) and final (0 / 1 / 3) audits; the final audit's medium (N1) fixed and checked by the coordinator (D1707), which the rubric accepts for "audits passed". No owner review, and a schematic defect is open (C5), so 3 |

## Close calls ruled

| Call | Ruling | Evidence |
|---|---|---|
| Scale 4 vs 5: is the 80 um pad a located line? | No, a check | The pad's edge on the die depends on how it is read: builder 41.3 px in x (six pads of row 9, 40.4-42.2); fidelity audit 41.3 x 40.1 px (224 pads, local half level); final audit and `config/placement.yaml`: the bright area grows from 40.7 px (column 2) to 44.1 px (column 16) in x with the light rim of the pad metal; my probe (94 pads, dark level the profile minimum within 35 px) 44.9 px in x (per-column medians 43.3-46.1) and 39.0 px in y (per-row medians 38.4-39.6). On a square pad the two axes differ by 3-15 % and x drifts 8 % across the die, so the pad's ends are not located to the 2 % of anchor 5. The close-up locates the pad sharply (664 px between dark outlines) and the stated 8 um ring checks it (+0.5 %), but the close-up's scale comes from the same pad, and the carry-over to the die (final audit: regions within 0.65 / 0.75 px over a ring-to-pad vector of about 38 x 19 px, i.e. 1.7 % in x) is one length and does not agree within +-0.3 % |
| Scale 4 vs 3: does the y pad extent conflict? | No | A conflict needs the stated value located on the picture (rubric). If the pad's extent is not located (above), its y reading is not a conflict either. Counted as located, the y reading would still reach the range once reading error is included: opening 78.3 um (80 - 2 x 0.85) over 40.1 +- 0.5 px gives 1.929-1.977, which reaches 1.940; the outline reading (80 um over 40.1 +- 0.5 px, 1.970-2.020) would not. See C2 |
| Placement 4 vs 3 | 4 | The refit was not re-audited, so I probed it (Per aspect). The U-shaped medians left in (about 1 px) are a quarter of the guide line's width on the die and a fortieth of a pad. The covered cells are interpolated by one lattice compared on 255 cells, not spread by pitch where the picture does not resolve them (rombouts2025, 3) |
| Completeness 5 vs 4 | 5 | 98.014 % is over the line; the rubric counts entries as they are. The card names the edge-band marks as non-entries; the count is in C4 |
| Geometry 3 vs 4 | 3 | Crossing core assumed; R4 (main devices) applies |
| Electrical 4 vs 5 | 4 | One assumed contact dimension (landing margin) is enough under the rubric's sentence on contact dimensions; rombouts2025 (5) had none assumed |

## Basis lines checked

| Basis claim | Source | Result |
|---|---|---|
| Arrow tips at y 95.5 / 1310.5 px, 1215 px: 1.9342 [1.928-1.940] | `config/scale.yaml` printed_height_2p35mm | true (2350 / 1215 = 1.9342; 2345 / 1216 = 1.928; 2355 / 1214 = 1.940) |
| Width 1329 px: 1.956 [1.919-1.994] | `config/scale.yaml` printed_width_2p6mm | true (2600 / 1329 = 1.956; 2550 and 2650 over 1329 = 1.919, 1.994) |
| 6.11 mm2 = 2.35 x 2.6 mm, not independent | `params.md` Stated | true (2.35 x 2.6 = 6.11) |
| Pad 41.3 px (40.4-42.2): 1.937 [1.89-1.98], consistency | `config/scale.yaml` contact_pad_80um | true (80 / 42.2 = 1.896, 80 / 40.4 = 1.980) |
| Fidelity audit: 224 pads 41.3 x 40.1 px; close-up 0.12048 (664 px) and 0.1210 (66.1 px ring) | fidelity audit, Scale | true (80 / 664 = 0.12048; 8 / 66.1 = 0.12103) |
| Opening 0.85 um inside the outline; bright area 40.7 to 44.1 px | `config/cells.yaml` pad.open_inset; `config/placement.yaml` lattice | true |
| Close-up registers on 210 cells within 0.65 / 0.75 px | final audit N1 | true |
| y 40.1 px reads 1.995 and "reaches the range only if the bright area is the opening" | own arithmetic | incomplete: 78.3 / 40.1 = 1.953, which reaches 1.940 only with +-0.5 px reading error; see C2 |
| placement.yaml measured 17, estimate 1, assumed 0 | own tag count | true |
| Lattice fit 952 x / 487 y values, 255 cells, rms 0.81 / 0.74, max 2.55 / 2.27 px; 78 pads under the annotations | `config/placement.yaml` | true |
| N1: up to 2.8 px; per-cell rms 1.63 -> 0.79 (x), 1.20 -> 0.66 (y) | final audit N1; DevLog-041 D1707 | true |
| Per-column medians -0.82 to +1.02, per-row -0.55 to +1.01 px, U-shaped | `params.md` Picture distortion | true as recorded; my probe gives the same shape (Per aspect) |
| Coordinator compares at row 8 column 15 (+2.55 -> +0.66 px) and row 8 column 4 | DevLog-041 D1707 | true as recorded; my column-guide median for column 15 is +0.62 px |
| cells.yaml paper 4, measured 38, estimate 4, assumed 6; netlist.yaml paper 3945, measured 4212, estimate 0, assumed 293, atlas 0 | own tag count | true |
| Ring 8 um (fit 7.96), heater 12.55 um, pads 80 um; lead widths 4.70 / 8.31 um; six assumed values | `params.md` Unit cell; `config/cells.yaml` | true |
| netlist 2417 instances, 2096 connections, 257 nets | final audit Runs; own count of `instances` (2417) | true. Make-up: 9 entries per cell (ring, crossing, heater, lead, pad, ground tap, dot row, two guide pieces) = 2304, plus 16 bottom guide ends, 16 west row-guide ends, 48 port entries, 16 strips, 16 dark rectangles, 1 bus |
| L1 (1, 15), L16 (1, 30), diagonal (31, 30), I5 all off = B5 | fidelity audit Confirmed; final audit Runs | true |
| CHECKS PASS, 9 classes 0, conn 1056 optical connections | `.scratch/run_checks_20261218-011718.log` | true |
| NEGATIVE TESTS PASS (a-s), GUARD TESTS PASS (g0-g14, g9 / g10 ring-bus coupling) | `.scratch/run_negtests_20261218-011718.log` | true (19 case lines a-s; g9 0.8 um east, g10 0.5 um north, each 256 of 512 regions) |
| 1024 seams, 544 guides, guards clean | `.scratch/run_build_20261218-011718.log` | true |
| nets 257 expected, 257 labelled | `.scratch/run_lvs_20261218-011718.log` | true |
| exact 2369, none 48, total 2417 = 98.01 %; strict 0, errors 0; 8 stated counts | `outputs/lvs/report.md`; LVS log | true |
| rombouts2025 97.90 % (4) | its scorecard: 2051 / 2095 | true (97.90 %) |
| GDS sha256 43b2792d | `shasum -a 256 outputs/layout.gds` | true (43b2792dbfce...) |
| Audit counts 0/1/7, 0/4/7, 0/1/3 | the three audit files | true |
| N2 bands at about 8.3 px accepted | DevLog-041 D1704, D1707 (8.33 / 8.26 px) | true |
| "Open at scoring" list complete | DevLog-041 progress log 01:26 | incomplete: the local gdsjam review finding is missing; see C5 |
| Calibrated against all 18 other scorecards | `pic_layouts/chips/*/scorecard.yaml` | true (19 files including this one) |
| Precedents: akazawa2026 scale 4; rombouts2025 scale 5, placement 3, electrical 5, completeness 4; doerr2011b, catalalahoz2026 placement 4; chen2012a geometry 4 | their scorecards | true |

All seven notes are plain words with no internal ids. The scale note's "80 um pads agree" (C1) and the completeness note's rounding (C4) are the
only loose wording.

## Findings

### C1 (low) Scale note: "80 um pads agree" is half true

The x reading (41.3 px, 1.937) agrees; the y reading of the same pads (40.1 px, 1.995 at the outline) does not, and the basis itself rules the pad a
check because its edges are unclear. The note should not claim agreement.

Replacement note (99 characters):
`Printed 2.35 x 2.6 mm photograph size: 1.934 um/px (1.928-1.940); 80 um pads a check, edges unclear`

### C2 (low) Scale basis: the doubt toward 3 needs the reading error and the spread

"reaches the range only if the bright area is the opening" holds only with reading error included: the opening (78.3 um) over 40.1 px is 1.953,
above 1.940; with +-0.5 px it is 1.929-1.977 and reaches. And the reason the pad is a check is best given by its spread, not only by the
outline / opening question (0.85 um a side is 0.44 die px, about 2 %).

Replacement for the sentence from "Doubt toward 3:" to the end of the line "Scale scored 4: ...":
`Doubt toward 3: the fidelity audit's y extent 40.1 px reads 1.995 at the outline; at the opening (78.3 um) it is 1.953, reaching the range (1.929-1.977) only with +-0.5 px reading error. Ruled not a conflict, because the pad's extent is not located: it reads 39.0-44.9 px on the die by axis and edge criterion (x grows 40.7 to 44.1 px across the columns with the light rim; scorecard audit 2026-12-18 probe: 44.9 x 39.0 px median over 94 pads), +-7 %`

### C3 (low) Electrical basis: the estimated contact edge is not a reason for 4

The basis lists "the outer contact's east edge is estimated under the annotation" next to the assumed margin as the reason for 4. The rubric says
contact dimensions estimated from the picture do not count as "a few widths assumed". The assumed 0.5 um landing margin alone carries 4.

Replacement for the line "Electrical scored 4: ...", first sentence:
`Electrical scored 4: every I/O traced and drawn, nothing on the metal withheld, but the metal landing beyond each contact (0.5 um, config/cells.yaml heater.landing_margin) is assumed, a contact dimension inside the device ('a few widths assumed'), as doerr2011b and akazawa2026 (4); the outer contact's east edge, estimated under the annotation, does not count against 5 (rubric)`

### C4 (low) Completeness: print 98.01 %, and give the number behind the doubt

The note's "98.0 %" sits on the line and does not show which side; 97.96 % would print the same. The doubt names the edge-band marks as non-entries
without their effect. As withheld entries the 16 light patches at the west ends of the row guides would give 2369 / 2433 = 97.37 %; with the 16
X marks of the east band as well, 2369 / 2449 = 96.73 %; both level 4. Not counted, as doerr2011b (photodiode spots not entries, 5) and rizzo2023 tx
(8 stated bond positions not entries, 5): the rubric counts entries as they are. Note also that 272 of the drawn entries are features of unknown
nature (256 dot rows, 16 dark rectangles); without them, 2097 / 2145 = 97.76 %.

Replacement note (96 characters):
`2369 of 2417 netlist components drawn (98.01 %); 48 withheld: the port couplers off the picture`

Add to the line "Completeness scored 5: ...":
`With the 16 west-band light patches as withheld entries it would be 2369 / 2433 = 97.37 % (4), with the 16 east-band X marks too 96.73 %; not counted, as doerr2011b (photodiode spots) and rizzo2023 tx (bond positions), entries as they are. 272 drawn entries are features of unknown nature (dot rows, dark rectangles)`

### C5 (low) Review basis: the open schematic defect is missing

DevLog-041, 01:26: the sampled local gdsjam review found the band and tile views laid out as a diagonal staircase (text 5.4-7.5 px) with wires
through boxes (b1 17, b2 23, b3 23, b4 4, t1_1 17, t4_3 19, t8_4 7), confirmed by the coordinator; a schematic-only fix was sent and the upload waits.
The scorecard was written at 01:28 and its "Open at scoring" line lists only the 5665 clashes for the harness. Score unaffected (3 already covers
"known open defects").

Add to the line "Open at scoring: ...":
`; local gdsjam review (12 of 294 views): band and tile views laid out as a diagonal staircase (text 5.4-7.5 px) with wires through boxes in 7 views; schematic-only fix in progress (GDS unchanged), upload waits`

## Proposed rubric clarification

| Id | Topic | Proposed sentence | Effect on the other chips |
|---|---|---|---|
| R5 | Stated length whose edges are unclear | "A stated length counts as located when both its ends are read on the picture within the interval of the level claimed; when readings of the same feature (other instances, the other side of a square, another edge criterion) spread by more than that, it is a check, and for the same reason not a conflict; the basis gives the spread." | jayatilleka2019 stays 4 (pad spread +-7 %). Not judged on a full rescore of the other chips; liu2023 and akazawa2026 already treat a stated length with an assumed extent as a check |

## Questions

1. Scale: keep the 80 um pad as a check (4), not a second line (5) nor a conflict (3)? Recommendation: keep 4 and adopt R5, so the spread rule is
   written down; the pad's die extent reads 39.0-44.9 px depending on axis and criterion.
2. Completeness: keep counting entries as they are (5), although the 16 west-band light patches are seen and withheld without an entry (as withheld
   entries: 97.37 %, 4)? Recommendation: keep 5 and add the number to the basis (C4), as rizzo2023 tx and doerr2011b did with their non-entries.

## Not checked

- No rerun of build, checks, negative tests or LVS; results read from the 01:17 logs and `outputs/lvs/report.md`; GDS hash matched.
- The paper was not reopened; stated values taken from `params.md` and the fidelity audit's locators.
- The schematic views and the gdsjam manifest (being edited in parallel) were not opened.
- My probes are crude (no annotation masking, dark-line minima rather than the builder's edge criteria); they confirm the shape and size of the
  residuals, not single cells. A common offset of about -0.6 px in y on both strip edge lines (rows 3-16) is within my edge criterion's
  uncertainty and below the strip width (14.7 px); not a finding.
