---
title: "Scorecard audit: rizzo2023-kerr-dwdm-tx, and the 2026-12-16 rubric sentences over all 15 chips"
date: 2026-12-16
mode: fresh-context, read-only (skill step j2, eval step 2)
---

# Scorecard audit: rizzo2023-kerr-dwdm-tx (2026-12-16, fresh context, read-only)

**Verdict: 7 of 7 scores agree with the rubric as it stands; overall 3.7 (26/7 = 3.71), above the 3.0 gate.** The sentence about rejected values is too broad, though. With the wording in part B, scale goes from 3 to 5 and the overall to 4.0 (28/7). The chip passes the gate either way: scale 3 with geometry lowered to 2 would still give 3.6.

Part B in one line: with my wording, transmitter scale becomes 5 and the other 14 chips keep their scores. Taken literally, the present sentences would also move the receiver (5 to 3), liu2023 (4 to 3) and fandino2016 (3 to 4).

I scored from the record before opening the scorecard. I did not open the picture or the paper, and I edited nothing else. Paths are relative to `pic_layouts/chips/rizzo2023-kerr-dwdm-tx/` unless they start with `DevLog` or `pic_layouts`.

## A. The seven scores

| Aspect | Theirs | Mine | Agree | Reason |
|---|---|---|---|---|
| Scale | 3 | 3 by the letter, 5 with the part B wording | yes, rubric problem | Two independent stated pitches agree within 0.2 %, interval +-0.5 %. The drawn 1.1 mm height arrow reads 6.6 % low. See "Scale" |
| Placement | 3 | 3 (first 4) | yes, thin | Fine fill is placed by pitch with an estimated phase, as on the receiver (3). See "Placement" |
| Geometry | 3 | 3 | yes | Only the 480 nm guide is stated. Of 134 tagged lines in `config/cells.yaml`, 103 are measured, 3 estimated, 23 assumed, 5 paper |
| Optical | 5 | 5 | yes | 32 of 32 lanes traced on the polygons by two audits; 94 of 100 optical links measured, the 6 assumed ones end at terminations; nothing withheld |
| Electrical | 4 | 4 | yes | 86 traces and 64 RF pads drawn. One modulator heater reaches no pad; strap, centre contact patch and heater course are assumed |
| Completeness | 5 | 5 | yes | 421 / 422 = 99.8 %, all exact; the missing one is a logo emblem |
| Review | 3 | 3 | yes | Three audits, no high finding, final verdict "accept". No owner review |

### Scale
1. **3 is the correct reading of the present text.** The height arrow is drawn on this picture: 433.4 px for 1.1 mm, 2.54 um/px, 2.42-2.65 with rounding. The range used is 2.704-2.730.
2. **It is the wrong result.** The pads set the scale along x (2.718) and the couplers along y (2.724), so the arrow is contradicted on its own axis. The arrow is also 13 px longer than the picture, so it does not mark die edges.
3. **The stated die size itself does not conflict.** The picture is 1142 um high at 2.718, inside 1.1 mm with rounding (1.15).
4. **The close-up bars say nothing about this picture.** They miss by different factors (0.63-1.14), so they give no common scale. They matter for the sizes taken from the close-ups, and the geometry basis says so.
5. A 3 would put this chip level with gehl2017, which has one line at +-2.3 % and a bar 6.1 % off.

### Placement 3 or 4
- **For 4:** offsets were found and fixed. Traces have a 0.45 px rms residual, d.c. pads 0.2 px, RF pads 0.3 px, and splitter bodies are within 0.06 px.
- **For 3:** the grid position of 223 000 fine squares is fitted at one modulator and not resolved elsewhere. The smallest fill is copied to 32 modulators from one close-up. The rubric counts drawn regions outside the circuit, and the receiver has 3 for the same reason.

## Corrections

### Notes

| Note | Problem | Replacement |
|---|---|---|
| Scale (with score 5) | - | `Stated 100 um pad and 127 um coupler pitch agree: 2.718 um/px, +-0.5 %; the drawn height arrow reads 7 % low` |
| Scale (if 3 stays) | names the close-up bars as a conflict | `Stated pad and coupler pitches agree: 2.718 um/px, +-0.5 %; the drawn height arrow conflicts (7 % lower)` |
| Placement (required) | only the bottom row is 1.1 px off; the RF rows reach 0.75 px, the top row 0.3 px | `Devices, traces mostly within 1 px; bottom pad row up to 1.1 px off at its ends; fine fill phase estimated` |
| Optical (required) | reads as if the six side ports also connect input to output | `All 32 modulator lanes connect input to output, all 6 ancillary ports to their taps; checks clean` |

The other four notes are right.

### Basis
1. **Doubt toward 5 (scale)**, wrong figure: replace "its height arrow 1.60-1.78 against 1.594" with `its height arrow 1.62-1.78 and width arrow 1.600-1.653 against 1.590-1.598`. The 1.60-1.78 in the receiver's `params.md` covers both arrows.
2. **If scale becomes 5**, replace the lines "Scale scored 3: ..." and "Doubt toward 5: ..." with one line:
   `Scale scored 5: two independent stated lines located on the picture (100 um pad pitch along x, 127 um coupler pitch along y) agree within 0.3 %, interval +-0.5 %. The drawn 1.1 mm height arrow (2.42-2.65) is one conflicting statement, outweighed by the two lines, one of them on its own axis (rubric wording of 2026-12-16). The close-up bars set the close-up scales only and are counted under geometry. As the receiver of the same paper (5)`
3. **Scale conflicts line**, if scale becomes 5: start with `Scale conflict: height arrow, ...` and move the part "(2) printed scale bars ..." to the line "Geometry scored 3".
4. **Review, open items**, add: `structure audit S4 (medium, schematic views) was not judged by the final audit; the LVS log of 00:32 warns of 100 wire ends off their box in 22 views`. Delete it if the running correction closes it.

**Moved while I worked, not errors:**
- `config/cells.yaml` now has 103 `[measured`, not 102 (window box for the 13 fine squares).
- `layout.gds` is no longer 7a46e9a0; it was 9a6fcdba at my last look, with a newer build running.
- Runs of 00:32 exist: checks 0 in 9 classes, LVS pass. Cite the last run when the corrections are finished.

**Confirmed as written:**
- Pitches, px and intervals of all evidence lines; +-0.5 %; arrow 2.54 [2.42-2.65]; overall 4.0 with scale 5.
- Tag counts of `config/placement.yaml` (46 / 3) and `netlist.yaml` (574 / 886 / 12 / 66); 94 + 6 optical links.
- Placement residuals; 26 of 26 negative tests; 152 nets; 43 of 44 heaters on pads; 5 of 5 stated counts.
- 421 of 430 = 97.9 % in the completeness doubt; audit finding counts; levels quoted for the other chips.

## B. The three new rubric sentences over all chips

### What goes wrong with the present text
- **Rejected values: too broad.** It makes no difference between a value drawn on this picture and one on a separate close-up, ignores features the picture cannot resolve, and lets one bad arrow cancel two agreeing lines.
- **One-sided bounds: the example fits the wrong case.** "Chip length and chip height" describes fandino2016, where both bounds are upper bounds. Read literally they become one line, and its scale would rise to 4. The sentence was meant for doerr2015, with one upper and one lower bound.
- **Contact dimensions: works.** It should say that a width estimated from the picture is not an assumed one.

### Proposed wording
Replace the three sentences in `pic_layouts/SCORECARD.md` with:

> An upper and a lower bound from the same statement (chip length and chip height) are together one line; bounds on one side only are none. A stated value conflicts when it is drawn or located on this picture and its interval, rounding and reading error included, does not reach the range used; an audit's reasoned rejection does not remove the conflict. Two cases are not conflicts but are named in the basis: a feature at the picture's resolution limit, and a scale bar on a separate close-up, which sets the scale of that close-up only, unless two or more lengths carry it over as above. A conflict gives 3 at most, with one exception: when anchor 5 holds and one of its lines runs along the direction of the conflicting value, the lines outweigh a single conflicting statement; the score is 5 and the note names the conflict. Assumed contact dimensions inside a device count as "a few widths assumed" under Electrical; contact dimensions estimated from the picture, via positions and pad openings do not.

### Scale, chip by chip

| Chip | Now | Present text, literally | Proposed wording | Why |
|---|---|---|---|---|
| **rizzo2023 transmitter** | 3 | 3 | **5** | Two lines, one per axis, outweigh the height arrow |
| **rizzo2023 receiver** | 5 | 3 | 5, new note | Same situation: pads along x, couplers along y, +-0.25 %. Both size arrows miss the range: height 1.62-1.78, width 1.600-1.653, against 1.590-1.598. They are one statement. Its two close-up bars are 1.44-1.53x off |
| doerr2015 | 3 | 3 | 3 | Width arrow 1.643-1.682 against 1.73-1.76. Only one line, so nothing outweighs it |
| gehl2017 | 3 | 3 | 3 | Bar 20.6-21.1 against 21.69-22.70, one line |
| rombouts2024 | 3 | 3 | 3 | Die size 2.58 / 3.19 against 2.83-2.95. Interval +-2.1 % misses anchor 5, and the amplifier lengths run along x only |
| liu2023 | 4 | 3 | 4 | Stated 5 um electrode gap reads 0.55-0.9 against 0.941-0.970, but it is at the resolution limit |
| fandino2016 | 3 | 4 | 3 | Two upper bounds, no line |
| hu2025a, chen2012a, catalalahoz2026 | 5 | 5 | 5 | All stated values reach the range |
| rombouts2025 | 5 | 5 | 5 | The 500 um bar (3.82-3.97) reaches the range 3.90-4.03 |
| ikeda2020 | 4 | 4 | 4 | Bar on the companion picture, carried over by two lengths; coupler length 4.3-4.7 includes 4.35 |
| poet-800g | 4 | 4 | 4 | Die height 13.4-16.4 includes 15.20 |
| infinera, murakowski2024 | 2, 1 | 2, 1 | 2, 1 | No scale line to conflict with |

### Electrical, chip by chip
Only the chips at 5 can be affected.

| Chip | Score | Contact dimensions | Result |
|---|---|---|---|
| hu2025a | 5 | comb and island gold measured; assumed are the hidden lower side of the isolation trench and the ground probe position, not contacts | unchanged |
| rombouts2024 | 5 | electrode bar 17 um measured; the 5 um pad opening is exempt | unchanged |
| rombouts2025 | 5 | contact bar 40 um estimated (36-48) from the picture | unchanged, if "estimated" is not "assumed" |
| chen2012a, doerr2015, fandino2016, infinera, liu2023, rizzo2023 receiver and transmitter | 4 | already at the level the sentence gives | unchanged |
| catalalahoz2026, gehl2017, ikeda2020, poet-800g, murakowski2024 | 3, 3, 3, 3, 2 | held lower by withheld metal | unchanged |

### Replacement text for the receiver
`pic_layouts/chips/rizzo2023-kerr-dwdm-rx/scorecard.yaml`, score stays 5, overall stays 3.9:
- Note: `Stated 100 um pad and 127 um coupler pitches agree: 1.594 um/px (1.590-1.598); size arrows read 2-7 % high`
- Basis, add: `Scale stays 5 (checked 2026-12-16): the drawn size arrows (3.1 mm: 1.600-1.653, 1.1 mm: 1.62-1.78 um/px) do not reach 1.590-1.598; they span the cropped picture and are one statement, outweighed by the pad pitch along x and the coupler pitch along y. The two close-up bars (1.44-1.53x off) set the close-up scales only, counted under geometry`

No other scorecard needs a change. Optional for liu2023, one basis line: `stated 5 um electrode gap reads 0.55-0.9 um/px, at the resolution limit, not a conflict`.

## Questions
1. Adopt the proposed wording? Recommendation: yes, and set transmitter scale to 5 (overall 4.0). If you keep the present text, the receiver must go to 3 (overall 3.6) and liu2023 to 3 (overall 3.9), because the same sentence applies to them.
2. Does an arrow drawn around a photograph count as "drawn on this picture"? Recommendation: yes. This keeps doerr2015 at 3 as ruled. If you rule no, doerr2015 scale becomes 4 and its overall 3.9; the two rizzo2023 chips are 5 either way.
