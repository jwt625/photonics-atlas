---
title: "Scorecard audit: doerr2011b-si-mcf-diversity-rx"
date: 2026-12-18
mode: fresh-context, read-only (skill step j2, scorecard audit)
---

# Scorecard audit: doerr2011b-si-mcf-diversity-rx (2026-12-18 01:17 PST)

**Verdict: 6 of 7 scores agree.** The one disagreement is scale: card 3, mine 5 (C1).

| | Card | Mine |
|---|---|---|
| Overall | 3.9 (27/7 = 3.86) | 4.1 (29/7 = 4.14) |
| Above the 3.0 gate | yes | yes |

The card's overall follows the rubric's formula. I scored each aspect from the record and the rubric, then compared with the card. Read:
`pic_layouts/SCORECARD.md`, `params.md`, `config/` (scale, placement, cells), `netlist.yaml`, `chip.yaml`, `outputs/lvs/report.md`, the run logs
`.scratch/run_{checks,lvs,negtests,build}_20261218-010125.log`, the fidelity, structure and final audits of 2026-12-18, DevLog-041 (D1700-D1705) and
the 17 other scorecards. Opened: `references/fig3_layout.png` (Fig. 3, layout drawing), `references/fig4_deskew.png` (Fig. 4, photograph, turned
0.25 deg) and the preview `app/static/pic_layouts/doerr2011b-si-mcf-diversity-rx/layout.png`. Paths are relative to the chip folder unless they
start with `DevLog`, `pic_layouts` or `app`. Picture px are px of `references/fig4_deskew.png`; drawing px (dpx) are px of Fig. 3.

## Per aspect

| Aspect | Given | Mine | Agree | Reason |
|---|---|---|---|---|
| Scale | 3 | **5** | no | Two independent stated lines along x agree: 125 um pad pitch (4.026-4.030) and the 4.0 mm arrow of Fig. 3, whose ends (the outer U-turns) are located on the photograph (4.04; 3.99-4.09 with rounding). Used range 4.01-4.05 (+-0.5 %). The die-size caption is one conflicting statement along the same axis, so the exception gives 5 with the conflict named. See C1 |
| Placement | 4 | 4 | yes | Every anchor in `config/placement.yaml` is `[measured]` (35 tags, no estimate or assumed). F3 (end frames 12 px too tall) found and fixed; residuals within 1 px (fidelity audit), heater centroid -0.12 px TE, -0.30 px TM (final audit). Not 5: an offset above a feature width was found. TE row 1 and one lane follow from fits, compared afterwards; see C3 |
| Geometry | 3 | 3 | yes | Stated: guide widths 1.3 / 0.6 um, grating (11 um, 1.4 um gap, 15 grooves, 770 nm), germanium 8 x 21 um, pad pitch. The demultiplexer, 14 of the main devices, has its coupler lengths and upper arms measured, lower arms `[estimate]`, coupler width 6 um `[assumed]` (`config/cells.yaml` lines 31, 42, 46). A coupler width is the defining dimension of the coupler, not a minor part, so anchor 4 "most stated ... a few minor parts assumed" fails; `config/cells.yaml` has 8 paper, 32 measured, 5 estimate, 17 assumed tags |
| Optical | 5 | 5 | yes | 7 gratings to 14 interferometers to 14 photodiodes as Fig. 2 and Fig. 3 (fidelity audit); checks 9 classes 0, conn 0 over 84 optical connections; 7 core pieces, 140 mated port pairs (structure audit). Nothing on the optical path withheld; the photodiode spots, if taper ends, are a width detail on a guide drawn continuous (rubric: geometry) |
| Electrical | 4 | 4 | yes | 45 pads (29 lower, 14 heater, 2 corner) and all heaters, photodiodes, bias lines, bar and return bars traced and drawn; nets 30 = 30. Photodiode contact plan and widths `[assumed]`, which the rubric puts at "a few widths assumed" (4) |
| Completeness | 5 | 5 | yes | `outputs/lvs/report.md`: exact 226, none 1 (die lettering, withheld), total 227 = 99.56 % |
| Review | 3 | 3 | yes | Fidelity (0 high / 1 medium / 7 low), structure (0 / 2 / 4) and final audit (0 / 0 / 5) passed; N1-N4 checked by the coordinator (DevLog-041, 01:02). No owner review, so not 4 |

## Basis lines checked

| Basis claim | Source | Result |
|---|---|---|
| 29 pads at 31.03 px, rms 0.2 px; 4.026-4.030; used 4.028 [4.01-4.05] | `config/scale.yaml`, `config/placement.yaml` pads | true (125 / 31.03 = 4.0284) |
| Die outline 1016.3 px gives 3.886-3.984; outline 4.09 x 1.54 mm, 2.3-2.7 % over | `config/scale.yaml` die_width, die_height; fidelity F4 | true (1016.3 x 4.028 = 4094 um; 382.6 x 4.028 = 1541 um) |
| Die height 3.79-4.05, 3.92 at 1.5 mm | `config/scale.yaml` | true (1450-1550 um over 382.6 px) |
| Fig. 3 arrow "carried over by one length only", so not a line | `config/scale.yaml` drawing_arrow | incomplete, see C1 |
| placement.yaml 35 measured, none estimate or assumed | own tag count | true |
| Lead fits (TE 1, 4, 7; TM 1, 4, 6, 7), taper ends (PD 1, 2, 7, 8, 13, 14) within 1 px; F3 12 px | fidelity audit | true |
| Heater centroid TE -0.12 px, TM -0.30 px | final audit F1 section | true |
| cells.yaml: paper 8, measured 32, estimate 5, assumed 17; netlist.yaml: paper 478, measured 517, estimate 42, assumed 57, atlas 0 | own tag count | true |
| 159 connections, 84 optical, 75 electrical | `netlist.yaml` | true |
| CHECKS PASS, 9 classes 0; 23 negative cases a-w, guards g0-g14; core 7 pieces, 28 loops, no gap under 1000 nm | logs `*_20261218-010125.log` | true (23 case lines; g14 partial heater offset caught at 84 %) |
| GDS sha256 63b66022 | `shasum` of `outputs/layout.gds` | true (63b66022a550...) |
| LVS exact 226, none 1, strict 0, errors 0; stated counts 7 / 14 / 14; nets 30 = 30 | `outputs/lvs/report.md`, `.scratch/run_lvs_20261218-010125.log` | true |
| 45 pads | 29 + 14 + 2 (`config/placement.yaml`) | true |
| Audit counts 0/1/7, 0/2/4, 0/0/5 | the three audit files | true |
| N1-N3 applied | `chip.yaml` scale_note and die_note, `config/scale.yaml` method | true (no "dicing margin" as a claim; height "agrees only through its rounding") |
| Calibrated against 17 other scorecards | `pic_layouts/chips/*/scorecard.yaml` | true (18 files, jayatilleka2019 has none yet) |
| Placement precedents akazawa2026, catalalahoz2026, hu2025a at 4; geravand2025, doerr2015 at 3 | their scorecards | true |

All seven notes are true as written except the geometry note's "arms measured" (C2). All notes are plain words with no internal ids.

## Findings

### C1 (medium) Scale: the Fig. 3 arrow is a located line; score 5, not 3

The basis says the 4.0 mm arrow of Fig. 3 "is carried over by one length only (the photodiode pitch ratio 0.9764), so not a line here". That
treats the arrow like a scale bar on a companion picture. But the arrow measures a feature, and the feature is located on this picture:

| Item | Value | Source |
|---|---|---|
| Arrow tips on Fig. 3 | dpx 5 and 1021 (my read of the arrow row, y 516-529) | `references/fig3_layout.png` |
| Outermost U-turn verticals on Fig. 3 | dpx 4 and 1017 (fidelity audit: "spans the outer U-turns (drawing x 4-1017)") | fidelity audit, Scale; my column read at y 300 |
| Outermost U-turn verticals on the photograph | x 18.3 (TE, lane 1) and 1008.5 (TM, lane 1), each from a 14-line fit | `config/placement.yaml` turns; fidelity audit: U-turn columns overlay within 1 px |
| Span on the photograph | 990.2 px | 1008.5 - 18.3 |
| Implied scale | 4.040 um/px; 3.989-4.090 with the rounding of "4.0 mm" (3.95-4.05 mm) | 4000 / 990.2 |
| Reaches the used range 4.01-4.05 | yes | |

My column profiles of the photograph (rows 150-250) show the dark guide band starting at x 17-18 on the left and ending at x 1008-1009 on the
right, so the fitted columns agree with the picture to about 1 px (0.1 %).

Even under the companion-picture rule the arrow counts: the U-turn span is a second length measured on both pictures. Drawing 1013 dpx to
photograph 990.2 px is a ratio of 0.9775, against 0.9764 from the photodiode pitch (`config/scale.yaml`), 0.1 % apart. Two lengths carry it
over and agree.

So the record holds two independent stated lines along x: the 125 um pad pitch (text, p.2) and the 4.0 mm arrow (Fig. 3, p.2). They agree,
and the range used is +-0.5 %, so anchor 5 holds. The die-size caption (4.0 x 1.5 mm, p.2 Fig. 4) is one statement located on the die outline
that does not reach the range (width 3.886-3.984). It runs along x, the axis of both lines. The rubric exception then gives 5, and the note names
the conflict.

- **Doubt toward 3:** the arrow and the caption carry the same number, 4.0 mm. If the authors meant the arrow as the chip width, it is the
  caption's statement drawn a second time, and the rubric does not say whether one nominal value printed in two places is one statement
  (then it agrees at the U-turns and conflicts at the die edge) or two. As drawn, the arrow spans the U-turns, not a die edge; Fig. 3 shows no
  die edge. See R1 and R2.
- **Not 4:** the rubric has no level 4 for this case. Either the arrow is a line (anchor 5 plus the exception, 5) or it is not (a conflict, 3).
- **Effect:** overall 3.9 -> 4.1.

Replacement note (97 characters):
`125 um pad pitch and the 4.0 mm drawing arrow agree: 4.028 um/px (4.01-4.05); die width 2.3 % off`

Replacement for the basis line "Scale scored 3: ...":
`Scale scored 5: two independent stated lines along x agree, the 125 um pad pitch (4.026-4.030) and the 4.0 mm arrow of Fig. 3, whose ends are the outer U-turns located on the photograph (placement.yaml turns, 18.3 and 1008.5 px, 14-line fits; 990.2 px = 4.040, 3.99-4.09 with rounding); carried over as a companion graphic it also passes, by two lengths (photodiode pitch 0.9764, U-turn span 990.2 / 1013 = 0.9775). The die-size caption is one conflicting statement along x, outweighed by the two lines (rubric exception), as rizzo2023 tx and geravand2025 (5). Doubt toward 3: the arrow and the caption print the same 4.0 mm; if read as one statement it agrees at the U-turns and conflicts at the die edge`

and in the line "Scale, other lines: ..." replace "carried over by one length only (the photodiode pitch ratio 0.9764), so not a line here (rubric: two or more
lengths)" with `located on the photograph by its ends (outer U-turns, 990.2 px), a line`.

### C2 (low) Geometry note: "arms measured" is half true

The upper-arm offsets are measured; the lower-arm offsets, which set the path difference, are `[estimate]` from the stated 20 nm spacing and a
computed group index (`config/cells.yaml` lines 31 and 42; fidelity F1). The heater width is also `[estimate: 6-12]` (line 54). The basis line
for geometry states this correctly; only the note is loose. Score unaffected (3).

Replacement note (107 characters):
`Guides, grating, germanium stated; couplers, heaters measured; lower arms estimated, coupler widths assumed`

### C3 (low) Placement basis cites a rubric sentence that covers mirrored regions only

The basis says TE row 1 and one lane "follow from the fit; counted as measured because the audit compared them with the picture (rubric: a region
compared and fitting counts as measured)". The rubric sentence is "A mirrored region counts as placed by symmetry when ... ; when it was measured
and fits after the picture's own distortion is taken out, it counts as measured." It names mirrored regions, not regions placed by pitch or by a
line fit. The score is still 4 in my reading: the TE row 1 arm offsets were checked on an 8x crop (fidelity audit) and the heater centroid of all
TE rows sits -0.02 to -0.24 px from the drawn arm (final audit), so the region was compared and fits. Fix: cite the evidence instead of the rubric,
e.g. `TE row 1 (fit of rows 2-7) checked on an 8x crop and by the heater centroid (final audit, -0.02 to -0.24 px per row)`; see R3.

### C4 (low) Geometry: "main devices" undefined when three device kinds have similar counts

The chip has 7 gratings, 14 interferometers and 14 photodiodes. Gratings and germanium are stated; the interferometers are measured, with
the coupler width assumed. The card picks the interferometer as the main device "by count and function" and scores 3; picking the gratings and
photodiodes would argue for 4 (as chen2012a, where the stated crossing is the main device). I agree with 3, because the coupler width assumed is
not one of the "minor parts (tapers, gaps, terminations)" that anchor 4 allows, whichever device is called main. See R4.

## Proposed rubric clarifications

| Id | Topic | Proposed sentence | Effect on the other chips |
|---|---|---|---|
| R1 | Stated length on a companion drawing | "A stated length drawn on a companion picture (a dimension arrow on a layout drawing) counts as a line on this picture when the features at both of its ends are located on this picture; the carry-over rule for scale bars applies only when they are not." | doerr2011b scale 3 -> 5 (C1). geravand2025: its strip arrow is already ruled as outweighed if counted, 5 stays. Not judged on a full rescore of the other chips |
| R2 | One value printed twice | "A value printed in two places (a caption and an arrow) is judged where each copy is located: an arrow at its ends, a die size at the die outline. A copy that reaches the range used is a line, a copy that does not is a conflict." | doerr2011b as C1; none seen elsewhere in the 17 scorecards |
| R3 | Regions placed by pitch or fit | Extend the mirrored-region sentence: "A region placed by symmetry, pitch or a line fit counts as measured when it was compared with the picture and fits; otherwise it counts as placed by symmetry or pitch." | none expected: doerr2015 has a known miss, chen2012a offsets left as is; not judged on a full rescore |
| R4 | Main devices in Geometry | "The main devices are the device kinds that carry the chip's function; when the defining dimension of one of them (a coupler width, a ring radius) is assumed, anchor 4 does not hold." | none expected; doerr2011b stays 3 |

## Questions

1. Scale 5 or 3? Recommendation: 5 (overall 4.1). The arrow's ends are features measured on the photograph, and the two lengths on both
   pictures agree to 0.1 %; adopt R1 and R2 so the ruling is written down.

## Not checked

- No rerun of build, checks, negative tests or LVS; results read from the 01:01 logs and `outputs/lvs/report.md`; GDS hash matched.
- The paper text was not reopened; stated values taken from `params.md` and the fidelity audit's locators.
- gdsjam and the published Hugging Face files not opened.
