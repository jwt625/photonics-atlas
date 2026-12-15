---
title: "Scorecard audit: catalalahoz2026-bto-fppga"
date: 2026-12-15
mode: fresh-context, read-only (skill step j2, eval step 2)
---

# Scorecard audit: catalalahoz2026-bto-fppga (2026-12-15)

Scope: the seven scores of `pic_layouts/chips/catalalahoz2026-bto-fppga/scorecard.yaml`, re-scored from the cited record
(params.md, `config/`, netlist tags, `.scratch` logs of 23:23 and 23:36, `outputs/lvs/report.md`, the three audits of
2026-12-14, DevLog-036) against `pic_layouts/SCORECARD.md` and the other 11 scorecards. No paper or picture reads, no
rebuild. `scorecard check`: 12 valid, this chip 3.4 overall.

## Verdict

Six of seven scores agree. One disagreement: scale 4, mine 5. It depends on how the interval percentage is read, which
the rubric does not say; the reading used here contradicts the POET and infinera scores. With scale 5 the overall goes
from 3.4 to 3.6. One basis line is out of date (item 2); two notes should be reworded.

| Aspect | Given | Mine | Evidence | Verdict |
|---|---|---|---|---|
| Scale | 4 | 5 | Two stated lines with both ends on the picture: 350 um phase shifter (electrode ends, 92.6 px directly on Fig. 1(e), 3.78; 3.79 through the close-up) and 10 mm die width between the two sawn edges (3.76). They agree within 1 %; the fidelity audit re-measured both. No stated value in conflict. Result 3.77 [3.73-3.82]: +-1.2 % about the value, 2.4 % from end to end | disagree, item 1 |
| Placement | 4 | 4 | Fidelity F1 (16 leads 1.0-2.0 px off), F2, F5 fixed; final audit: 122 vertical lead runs, median 0.0 px, largest 0.8 px = 3 um, below the 9 um lead. Cells are drawn on a fitted grid, residual at most 0.83 px. Not 3: lead and port-guide bundles were measured, none spread by pitch as in fandino2016 and ikeda2020. Not 5: offsets were found, and bend shapes are estimates. Same as hu2025a | agree |
| Device geometry | 3 | 3 | Stated: shifter and cell length, core cross-section. Measured: coupler length, arm spacing, electrodes, contacts, window, pads. Estimated: coupler width, slot range, broad-section width, bend radii. Assumed: access guides, tapers, contact openings. "Most stated" (4) fails. Same as rizzo2023, fandino2016, rombouts2024; ikeda2020 (4) has a table of its main device's dimensions | agree |
| Optical connectivity | 4 | 4 | 58 cells, 99 links, 34 ports equal Fig. S3 and Fig. 4(b) (fidelity audit); checks 0 in 9 classes; LVS strict 0. Withheld: 34 port couplers, end parts. Same as ikeda2020, rombouts2024, fandino2016. Doubt: item 3 | agree |
| Electrical | 3 | 3 | 116 of 116 leads drawn, 25 to a pad, 91 to the picture edge (69 top, 22 bottom); 90 pads, 1 joint and 4 ground-strip ends withheld with reasons. More than "a few short joints" (4). Same as ikeda2020 and gehl2017 | agree |
| Completeness | 3 | 3 | Exact 924, alias 0, geometry 0, none 136 of 1060 = 87.2 %, band 75-90 %. Withheld recounted: 90 pads, 34 couplers, 7 test remainders, 4 ground joins, 1 joint = 136 | agree |
| Review | 3 | 3 | Fidelity (0 high, 3 medium, 6 low) and structure (0 high, 2 medium, 5 low) fixed; final audit accepts, 0 high, 0 medium. No owner review recorded. Same as chen2012a and ikeda2020 | agree |

## Disagreements and recommendations

1. **Scale 4 -> 5 (recommended), or rule on the interval first.** The only ground given for 4 is that the full width, 2.4 %,
   exceeds the 2 % of anchor 5. Everything else in anchor 5 holds. The rubric does not say full or half width:

   | Chip | Range um/px | Full width | Half width | Score | Fits full width | Fits half width |
   |---|---|---|---|---|---|---|
   | poet-800g | 14.70-15.71 | 6.6 % | 3.3 % | 4 (limit 5 %) | no | yes |
   | infinera | 0.26-0.32 | 20.7 % | 10.3 % | 2 (limit 20 %), note says 10 % | no | yes |
   | liu2023 | 0.941-0.970 | 3.0 % | 1.5 % | 4 | yes | yes |
   | gehl2017 | 21.69-22.70 | 4.6 % | 2.3 %, note says +-2.3 % | 3 (conflict) | yes | yes |
   | hu2025a, rizzo2023, chen2012a | - | 1.4, 0.5, 0.3 % | 0.7, 0.25, 0.15 % | 5 | yes | yes |

   Half width is the only reading that keeps every existing score. Recommendation: score 5, and add to the rubric "interval
   = half the range over the value (+-)". If the ruling is full width instead, 4 stands here, but poet-800g drops to 3 and
   infinera to 1. The basis calls this the "poet-800g level-4 situation"; it is not: POET has one stated line (press die
   width), this chip has two.
2. **Basis line "Open at scoring" is out of date (record only).** It says no run log after the 23:36 edit was read. Logs of
   23:36 exist for build, checks, LVS, negtests, lyp and preview: checks identical to 23:23 apart from run times, LVS exact
   924 / none 136, nets 122 of 122, negtests 20 of 20. Both items are done: the build log prints the broad-section guard
   ("all 116 arms, 680 um long, inside their windows"), and the `lvs.yaml` source note names the broad section and the
   omitted taper. Cite the 23:36 logs and close N2 and N4. The final audit predates this build; N2 and N4 were not
   re-audited.
3. **Optical 4, wording only.** The taper at both window ends of each arm is not drawn and sits inside the light path. Read
   literally, "parts inside the chains withheld" is anchor 3. I agree with 4: the core runs through unbroken and only a
   width profile is missing, unlike the rings missing in rizzo2023. Recommendation: add to the rubric "an unresolved width
   detail of a guide drawn continuous counts under geometry".

## Basis lines checked

All other lines match their sources: scale lines and tags, stitching and lead offsets, netlist tag counts (1215 / 1844 / 3 /
116 / 0, recounted), 136 withheld, the 23:23 logs, audit finding counts, D1581 and D1584, and the quoted levels of the
other chips. The three [assumed] tags are the schematic groups. The last line's "audit and calibration pending" needs
closing after the ruling. No file `outputs/report.md` exists; the report is `outputs/lvs/report.md`, as the basis has it.

## Notes

All seven are one line, 76-98 characters, with no internal tokens. Proposed rewording:

| Note | Reason | Proposed |
|---|---|---|
| Scale | "2.4 % wide" is not how the other notes give it | `No scale bar; stated 350 um shifter and 10 mm die width agree: 3.77 um/px (3.73-3.82, +-1.2 %)` |
| Review | "owner" was ruled out of the notes (D1484); similar chips say "not yet reviewed live" | `Three audits passed, the last one after the fixes; not yet reviewed live` |
| Electrical (optional) | "not joined to a pad in the picture" is hard to read | `All 116 leads drawn, 25 of them to a pad; the other 91 leave the picture, 90 pads withheld` |
| Placement (optional) | "a lattice" is unclear | `Leads within 0.8 px (3 um), cells within 0.83 px of an even grid; a 1-2 px offset in one column fixed` |
