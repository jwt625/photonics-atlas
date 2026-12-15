---
title: "Scorecard audit: rombouts2025-inp-8x8-bs-switch"
date: 2026-12-15
mode: fresh-context, read-only (skill step j2, eval step 2)
---

# Scorecard audit: rombouts2025-inp-8x8-bs-switch (2026-12-15, fresh context, read-only)

**Verdict: 7 of 7 scores agree; overall 3.9 (27/7 = 3.86).** Scale 5 and electrical 5 are the two thin ones. The scale evidence in the record has two weak points and one wrong figure; neither weak point changes the score. `scorecard check`: 13 valid. I did not open the picture or the paper, and I edited nothing.

Paths below are relative to `pic_layouts/chips/rombouts2025-inp-8x8-bs-switch/` unless they start with `DevLog`.

| Aspect | Given | Mine | Agree | Reason |
|---|---|---|---|---|
| Scale | 5 | 5 | yes, thin | Two independent stated lines: die size (3.97-4.02) and 60 um SOA spacing (bar centres, so both ends located). Interval is tighter than 2 % on any reading. See "Scale" |
| Placement | 3 | 3 | yes | `params.md` Routing: eight output 1 guides and the combiner rows are at an even pitch, and one output 5 arm is a mirror image. That is anchor 3 word for word |
| Geometry | 3 | 3 | yes | Stated: gate length (39 of 46), spacing, booster range. Not stated: 98 MMIs (estimate), 519 crossings, guide width, MMI port offset (assumed). The 100 um bend radius is from the companion paper. "Most stated" (4) fails |
| Optical | 4 | 4 | yes | 48 of 48 paths confirmed (fidelity, structure and final audits); 02:01 checks 0 in 9 classes. 16 facet couplers and 26 guide ends withheld, all end parts |
| Electrical | 5 | 5 | yes, thin | 54 of 54 nets traced and drawn; no netlist metal withheld. See "Electrical" |
| Completeness | 4 | 4 | yes | 2051 / 2095 = 97.90 %; 98 % needs 2054. I recounted the 44 withheld: 16 facet couplers, 26 guide ends, 2 texts |
| Review | 3 | 3 | yes | The final audit said "not yet" (1 high). N1, N2, N4-N7 were fixed and the coordinator checked the two regions (D1586, D1587), which the rubric accepts. No owner review; N3 open |

## Scale
1. **The SOA spacing is a real second line.** It is a different stated length on different features, measured centre to centre.
2. **The mean in the record is slightly wrong.** The bar positions in `config/scale.yaml` give 425.4 px over 28 gaps = 15.19 px, so 3.95 um/px, not 15.16 px / 3.96.
   - Only the first group (8 gaps) reads 4.02. The other five groups (20 gaps) read 3.90-3.95.
   - The two lines therefore agree within 1.3 %, not "about 1 %".
   - The `method` text says 3.91-4.03; the evidence and `params.md` say 3.90-4.03.
3. **The interval 3.95-4.05 does not follow from the lines.** No line reaches 4.05, and the SOA line goes down to 3.90. The span of both lines is 3.90-4.03, or +-1.6 %, still inside 2 %.
4. **The die edges are less certain than "strong" suggests.**
   - The left edge is at x 0, which is the picture border.
   - The cut-off lettering at y 997-1008 px runs past the drawn bottom edge at y 1004.5 px. Either it is not on this die, or the bottom edge is not where it is drawn.
   - For the outline: the frame line sits 10-13 px inside all four sides, and the aspect is 1.144 against 1.15.
   - If the die line is only a one-sided bound (at most about 4.0), the SOA spacing sets the other bound. That gives about 3.90-4.01, +-1.4 %. The rubric's one-sided clause then still counts both lines, so 5 holds.
5. **The 500 um gate bar (3.82-3.97) is not a conflict.**
   - A lead continues one end, so the bar reads long and the value is a lower bound. It also overlaps the interval at 3.95-3.97.
   - Fidelity audit F7 says ordinary bars start 3 px before the drawn end. Taking 3 px off gives 125.5 px, or 3.98 um/px. The basis should cite this.

## Electrical
- **For 5:** the anchor asks for every I/O traced and drawn with nothing withheld, and that holds. The 40 um lead width is an estimate bounded by the picture (leads 11.5 px apart are at most about 44 um wide), not an assumption.
- **The comparison with rombouts2024 is not exact.** Its trace and electrode widths are tagged measured (its `params.md`, lines 76 and 82). Here the raw lead reading is 45-57 um against 40 um drawn, explained by blur.
- **chen2012a (4) is a weaker case.** Its bus width is assumed and its bus edges are 17-23 um off.
- **liu2023, rizzo2023 and fandino2016 (4)** each have metal or a device withheld.
- **One basis claim is not supported.** It says the ground contact is "not an electrical I/O in the rubric". The rubric exempts only back-side or substrate contacts, and this record says only "not stated and not seen". The five pads without a lead also have no known function.

## Placement 3 or 4
The "worst 3.9 px" comes from a search for the nearest ridge within 4 px (`params.md` Routing), so larger offsets could not show up. In bundles of 4-8 px pitch, the nearest ridge may also belong to a neighbouring guide. The basis line "residuals alone would meet anchor 4" is too strong. This supports 3.

## Notes
All are 86-102 characters with no internal ids. None is false, but four should be reworded.

| Note | Problem | Proposed |
|---|---|---|
| Scale | "agree" hides the 1.3 % difference | `No scale bar; stated 4 x 4.6 mm die (4.00) and 60 um SOA spacing (3.95) agree: 4.00 um/px, +-1.3 %` |
| Placement | "worst" is limited by the search window | `Shuffle guides mostly within 1 px, largest found 3.9 px (16 um); dense bundles spread by even pitch` |
| Electrical | does not mention the ground contact | `54 of 54 SOA nets traced pad to contact and drawn; lead width estimated; ground contact not seen` |
| Review | "false guides" is unclear | `Three audits; three wrongly drawn guides found last were fixed and checked; not yet reviewed live` |
| Optical (optional) | withheld guide ends not mentioned | `All 48 paths seen on the die connect (of 64 possible); checks clean; facet couplers, guide ends withheld` |

Geometry and completeness are fine. If the interval is changed (question 1), the +- figure in the scale note changes too.

## Basis corrections
- **Scale line:** 3.95 instead of 3.96; "within 1.3 %" instead of "about 1 %". Add the left-border and bottom-lettering doubts, and F7 as support for the gate bar explanation.
- **Placement line:** state the 4 px search limit.
- **Electrical line:** rombouts2024 widths are measured; ground location is unknown; five pads have no known function.
- **Optical line:** the three path audits predate the 02:01 build. For that build the evidence is the checks and LVS logs plus the coordinator's look at two regions.
- **Confirmed as written:** netlist tag counts (704 / 3785 / 605 / 124 / 54), the 02:01 logs, audit finding counts, and the levels quoted for other chips.

## Calibration
No conflict that needs a score change.
- **Scale:** same situation as chen2012a (5, lines agree within 1.3 %) and catalalahoz2026 (5). fandino2016 (3) had only one-sided die edges and no second located line. rombouts2024 (3) has a conflicting die size.
- **Placement:** as fandino2016 and ikeda2020 (3). catalalahoz2026 (4) had every bundle measured.
- **Geometry, optical, review:** geometry as rombouts2024 (3); optical as rombouts2024, fandino2016, ikeda2020 and catalalahoz2026 (4); review as catalalahoz2026, chen2012a, gehl2017 and ikeda2020 (3).
- **Electrical:** the only soft spot, as above.

## Questions
1. Should the scale interval be restated from the lines, 3.90-4.03 (+-1.6 %)? Recommendation: yes, in `config/scale.yaml`, `params.md`, `chip.yaml` and the note. Keep 4.00 as the drawn value with no rebuild; the score stays 5.
2. Is the die's bottom edge really at y 1004.5 px, given lettering down to y 1008? Recommendation: one look at the bottom strip of the picture, then one line in `params.md`. The score stays 5 either way.
3. Does a ground contact that is neither stated nor seen count against electrical 5? Recommendation: no, keep 5, and add "or a contact neither stated nor visible" to the rubric's exemption. If you rule that it counts, or that an estimated width on every lead is "a few widths assumed", the score is 4 and the overall 3.7.

## Rulings (coordinator, 2026-12-15, D1588)
1. Accepted: interval restated as 3.90-4.03 um/px; 4.00 stays the drawn value, no rebuild.
2. Looked at the bottom strip: the bright frame line lies at about y 993-999 px, a dark band follows, and the unreadable lettering
   starts at about y 996 and runs to the picture edge. The bottom die edge is uncertain by a few px; recorded in `params.md`.
3. Accepted: electrical stays 5; the rubric exemption now names a contact neither stated nor visible.
Notes and basis lines corrected as proposed.
