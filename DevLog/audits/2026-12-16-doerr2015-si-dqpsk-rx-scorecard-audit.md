---
title: "Scorecard audit: doerr2015-si-dqpsk-rx"
date: 2026-12-16
mode: fresh-context, read-only (skill step j2, eval step 2)
---

# Scorecard audit: doerr2015-si-dqpsk-rx (2026-12-16, fresh context, read-only)

**Verdict: 7 of 7 scores agree; overall 3.7 (26/7 = 3.71), above the 3.0 gate.** Scale, placement and electrical each sit between two levels, and the scorecard took the lower one every time. No single score moves the chip below the gate: geometry at 2 would give 3.6, and all three borderline scores one level up would give 4.1. `scorecard check`: 14 valid. One note is wrong by a few tenths of a px, two should say more, and six basis lines need correcting. I did not open the picture or the paper, and I edited nothing else.

I scored from the record before reading the scorecard. My first pass had placement 4 and electrical 5, both marked thin. The rubric's rule "between two anchors take the lower" brings them to 3 and 4; the reasons are below.

Paths below are relative to `pic_layouts/chips/doerr2015-si-dqpsk-rx/` unless they start with `DevLog`.

| Aspect | Theirs | Mine | Agree | Reason |
|---|---|---|---|---|
| Scale | 3 | 3 | yes | The 4.2 mm arrow is a stated value in conflict (1.66 against 1.75 um/px). Without the arrow the score is 4 at most. See "Scale" |
| Placement | 3 | 3 (first 4) | yes, thin | The lower half is a mirror image, and it misses the lower photodiode bank by 1.5-2 px, left as is. See "Placement" |
| Geometry | 3 | 3 | yes | Of 52 cell values 1 is stated, 19 measured, 11 estimated, 21 assumed. "Most stated" (4) fails; "mostly measured" holds for the main devices. See "Geometry" |
| Optical | 5 | 5 | yes | 36 of 36 optical links, none assumed; 8 of 8 lanes traced on the polygons; 23:59 checks 0 in 9 classes; the only optical input, the grating, is drawn |
| Electrical | 4 | 4 (first 5) | yes, thin | Every pad is traced and drawn, but the contacts inside the photodiodes are assumed. See "Electrical" |
| Completeness | 5 | 5 | yes | 141 / 142 = 99.3 %, all exact. The missing one belongs to the next die, so this chip itself is complete |
| Review | 3 | 3 | yes | Fidelity, structure and final audits done, high findings closed, final verdict "accept". No owner review |

## Scale
1. **The arrow counts as a conflict.** It is a stated length with both ends on the picture, and it reads 5.0 % below the scale used. The rubric has no exemption for a conflict that is explained. gehl2017 (bar 6.1 % off) and rombouts2024 (die size does not fit) are both 3 in the same situation.
2. **The case for 4 is better than the basis says.** The arrows measure 2526.5 x 1149.5 px and the picture is 2526 x 1148 px, so they span the photograph, not the chip. They also disagree with each other: 1.662 um/px in width, 1.740 in height.
3. **The two bounds are weaker than "tight".** At the stated values they contradict each other:

   | Bound | At the stated value | With rounding |
   |---|---|---|
   | Layout extent, 2422 px (upper) | 4.20 mm: at most 1.734 | 4.25 mm: at most 1.755 |
   | Die repeat, 1128 px (lower) | 2.00 mm: at least 1.773 | 1.95 mm: at least 1.729 |

   The window 1.73-1.755 exists only because of the rounding allowance. At 1.75 um/px the layout extent is 4.24 mm, longer than the stated chip. The record gives the allowance but does not say that the window depends on it.
4. **Not 5 in any case.** Both bounds come from one statement, the chip size, and neither has both ends on a cut edge.
5. **The free spectral range is a second open disagreement, not a second conflict.** 7419.7 um and 10.7 GHz give a group index of 3.776 (recomputed). It can be explained by a wider guide, so it belongs under geometry. It is one more reason not to go to 4.

## Placement 3 or 4
- **For 4:** offsets were found and fixed, and every residual is below a feature width (at most 2 px, against about 7 px for the narrowest leads). The final audit compared both halves with the picture.
- **For 3:** `config/placement.yaml` says the lower half is the mirror of the upper half. That is anchor 3, "by symmetry". The result is known to be off by 1.5-2 px (up to 3.5 um) in one region and was not redrawn.
- Both anchors hold, so the lower one applies. murakowski2024 and rombouts2025 are 3 with regions by symmetry.

## Geometry 3 or 2
Share of assumed values, counted from the tags in `config/cells.yaml`:

| Part | Stated | Measured | Estimated | Assumed |
|---|---|---|---|---|
| Couplers (2 x 1, 2 x 2, 2 x 4) | 0 | 5 | 5 | 0 |
| Heaters | 0 | 3 | 2 | 1 |
| Photodiodes | 1 | 3 | 3 | 7 |
| Grating and its tapers | 0 | 3 | 0 | 4 |
| Clean-up filter, crossing | 0 | 2 | 1 | 4 |
| Pads | 0 | 3 | 0 | 2 |
| Guide cross-section | 0 | 0 | 0 | 3 |
| **Total (52)** | **1** | **19** | **11** | **21** |

- **3 holds.** Couplers, heaters and the delay lines (lengths and radii in `config/placement.yaml`) are measured or estimated from the picture. 40 % of the cell values are assumed, but they sit in the grating holes, the photodiode contacts and the filter.
- **The guide width is the real doubt.** 0.5 um is assumed, and the stated free spectral range points to 1.0-1.5 um, two to three times wider. It is one value, recorded openly, but a user of the layout should see it in the note.
- **murakowski2024 (2) is a weaker case:** bend radius, input slab and group index are assumed there.

## Electrical 4 or 5
- **For 5:** 32 pads, 14 heaters and 8 photodiodes are traced; nets 25 = 25; no metal is withheld. The lowest capacitor plate is exempt (contact neither stated nor visible). The final audit accepted the reading of the bias network.
- **For 4:** 7 of the 14 photodiode values are assumed, all of them contact metal: finger, strips, tabs, joining bar. Which side of each diode gets the bias is also a choice. That is "a few widths assumed".
- Two of the chips at 5 have better evidence: rombouts2024 metal widths are measured, rombouts2025 estimated. hu2025a (5) assumes a few small gold details, so the line is not sharp. chen2012a is 4 with an assumed bus width.

## Notes
All are 94-100 characters with no internal ids. Optical, completeness and review are fine as written.

| Note | Problem | Replacement |
|---|---|---|
| Placement (required) | "within about 1 px" is too good: the western arm lead is 1.4 px off | `Upper half within about 1.4 px; lower half is its mirror image, photodiode pads there up to 2 px off` |
| Scale (recommended) | does not give the value used, as the other chips do | `No scale bar; 1.75 um/px from the stated 4.2 x 2.0 mm size; the width arrow of the review gives 1.66` |
| Geometry (recommended) | hides that the assumed guide width is in doubt | `Photodiode size stated; couplers, heaters measured; grating holes, guide width (likely wider) assumed` |
| Electrical (optional) | the contact layout is assumed, not only its widths | `All 32 pads, 14 heaters, 8 photodiodes wired; diode contacts assumed; bias and ground roles inferred` |

## Basis corrections
1. **Scale scored 3**, replace "the two one-sided bounds together count as one line and are tight, the arrow was added in the review, and its rejection was audited" with: `the two one-sided bounds together count as one line; the arrows span the photograph (2526.5 x 1149.5 px against 2526 x 1148 px), not the chip; the rejection was audited. The bounds meet only through rounding: at exactly 4.2 and 2.0 mm they are 1.734 (upper) and 1.773 (lower)`
2. **Final audit line (placement)**, replace "fidelity audit F7 (half-pixel offset) fixed" with: `fidelity audit F7 (half-pixel offset) closed in x; in y the offset of N3 remains`
3. **Placement scored 3**, replace "as hu2025a and catalalahoz2026 (4, there everything measured)" with: `as hu2025a and catalalahoz2026 (4; catalalahoz2026 had every lead and bundle measured, hu2025a has its cell bottom assumed)`
4. **Geometry scored 3**, replace "kept at 3 because the assumed values are sub-pixel details" with: `kept at 3 because the couplers, heaters and delay lines are measured or estimated from the picture; the assumed values are the guide cross-section, grating holes, filter, crossing, vias and photodiode contacts`. The old reason is wrong: the grating span is 11 um (6 px), the contact strips are 28 um (16 px) and the filter guide is 41 um (23 px) long.
5. **Optical scored 5**, replace "two unused inputs per 2 x 4 coupler and the filter stubs end open, as on the picture" with: `two unused inputs per 2 x 4 coupler end open as in the layout plot, the filter stubs as in the plot and on the picture` (`config/checks.yaml`, ports)
6. **Electrical scored 4**, replace "'a few widths assumed' holds (photodiode contacts)" with: `'a few widths assumed' holds (7 photodiode contact dimensions, and which side of each diode gets the bias)`

**Confirmed as written:**
- Scale figures: 2422, 1128 and 2526.5 px; 1.729, 1.755 and 1.64-1.68; +-0.9 %; arrow 5 % low.
- Tag counts of `config/cells.yaml`, `config/placement.yaml` and `netlist.yaml`; 28 + 8 optical links.
- Placement residuals (0.1, 0.2-0.7, 0.34, 1.4, 1.5-2 px).
- 27 metal nets = 25 + 2; LVS 141 exact of 142; 17 negative cases and 6 of the build guards; 36 optical connections.
- Audit finding counts. `outputs/layout.gds` still has sha256 3cc67e64, the file the final audit read.
- Levels quoted for the other chips.

## Calibration
No conflict that needs a score change.
- **Scale:** as gehl2017 and rombouts2024 (3, conflict). fandino2016 is also 3, with one-sided die edges and no conflict.
- **Placement:** as murakowski2024 and rombouts2025 (3).
- **Geometry:** as poet-800g, rombouts2024, rombouts2025 and rizzo2023 receiver (3).
- **Optical:** as chen2012a, hu2025a and liu2023 (5, nothing withheld).
- **Electrical:** as chen2012a (4).
- **Completeness and review:** as chen2012a and liu2023 (5 and 3).

## Questions
1. Does a stated value still count as "in conflict" when audits have rejected it with a reason? Recommendation: yes, keep 3, and add to the rubric "a rejected stated value still counts as a conflict". If you rule that an arrow drawn around the photograph does not locate the chip, scale is 4 at most and the overall 3.9.
2. Do two one-sided bounds from the same statement count as one line or two? The rubric covers a one-sided bound only together with a "second located line". Recommendation: one line, and say so in the rubric. This score does not depend on it.
3. Does anchor 3 "by symmetry" apply when the mirrored half was then compared with the picture? Recommendation: yes when a known offset is left as is (3), no when the mirrored half fits as well as the measured half (4). If you rule for 4 here, the overall is 3.9.
4. Do assumed contact dimensions inside a device count as "a few widths assumed"? Recommendation: yes, but not via positions and pad openings, which the picture rarely resolves. If you rule no, electrical is 5 and the overall 3.9.
5. Should `params.md` and `config/scale.yaml` say that the 1.73-1.755 window depends on rounding of the stated chip size? Recommendation: yes, one sentence each; no rebuild.
