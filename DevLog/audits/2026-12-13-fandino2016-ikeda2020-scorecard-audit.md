---
title: Scorecard audit, fandino2016-inp-mwp-filter and ikeda2020-si-wss-16ch
date: 2026-12-13
mode: read-only
---

# Scorecard audit: fandino2016-inp-mwp-filter and ikeda2020-si-wss-16ch (2026-12-13)

Scope: skill step j2, eval step 2. Every aspect re-scored from the record the `basis:` lines cite (params.md,
netlist.yaml, chip.yaml, outputs/lvs/report.md, the final `.scratch` run logs, the six audits of 2026-12-13, DevLog-033
decisions D1520-D1528 and its progress log), against `pic_layouts/SCORECARD.md` and the nine other scorecards. No
picture or paper reads, no edits outside this file.

Files checked: `fandino2016-inp-mwp-filter/.scratch/run_{checks,lvs,negtests}_20261213-211104.log`,
`run_build_20261213-211202.log`; `ikeda2020-si-wss-16ch/.scratch/run_{checks,lvs,negtests}_20261213-212510.log`;
netlist source-tag and `withheld:` counts recounted with grep.

## Verdict

- No score disagreement on either chip: 14 of 14 aspects agree (fandino 3/3/3/4/4/4/3, overall 3.4; ikeda
  4/3/4/4/3/3/3, overall 3.4).
- D1527 (fandino electrical 5 -> 4): outcome upheld, but on a different reason than the liu2023 chamfer analogy.
- D1528 (ikeda all kept; electrical 3, scale 4): upheld.
- Every basis line is true to its cited file (one wording inaccuracy in a scale reasoning line).
- Four notes need a wording fix: fandino scale (misstates what the die gives), fandino completeness (list incomplete),
  ikeda geometry ("grating coupler" names the wrong device), plus one unrecorded open item on ikeda.
- All 14 notes are one line, 85-104 characters, no internal ids.

## fandino2016-inp-mwp-filter

| Aspect | Scorecard | My score | Agree? | Reason with evidence |
|---|---|---|---|---|
| Scale | 3 | 3 | yes | params.md Scale: no bar; die width / height are one-sided (right and bottom edges are photo cuts), giving only upper bounds 7.82 / 7.83 um/px; the lower end 7.74 rests on an estimate (pad-row symmetry); the 150 um bend fit (7.59-8.03) is a check (stated minimum radius, assumed to be the drawn corner radius). The die line is located at one end only, so anchor 4 ("one stated line") is not fully met. No conflict and interval about 1 %, so no lower anchor matches either; next level below 4 is 3. Consistent with poet (4: die width located at both ends) and rombouts (3: conflict) |
| Placement | 3 | 3 | yes | Fidelity audit Passed checks: overlay within about 1-2 px (8-16 um) on routes, rings, PDs, pads; final N1 (5 px laser 2 line) fixed, coordinator viewed the 8x compare (DevLog 21:12). Residuals 1-1.8 px on the south-east fan, 0.5 px convention offset. Anchor 3 holds: the 8 edge-bundle runs are spread at 1 px pitch inside a saturated band (params.md Edge waveguide bundles; 8 `[estimate` tags, all on edge_n1-4 / edge_s1-4). Note: this 3 rests on the edge bundles (not part of the paper's circuit); the circuit alone would sit on the 3/4 border. Same level as poet / rizzo / ikeda |
| Device geometry | 3 | 3 | yes | params.md Platform: only cross-section values stated (1.5 um width, 150 um bend, 3.6 um etch); MMIs, ring couplers, racetracks, electrodes, lasers, PDs, pads measured; MMI / coupler widths estimate, heater strip and contacts assumed. Tags: paper 102, measured 316, assumed 17, estimate 8. "Mostly measured" = 3; same situation as rizzo2023 (3: only the waveguide stated) |
| Optical connectivity | 4 | 4 | yes | checks log: conn 61 optical connections, findings 0; final audit Other checks: lasers, Input, aux I/O, Output, MZM, PM, 2 x 3 MZI and 4 PDs form one network. Withheld on the optical side: 7 spot-size converters (end parts) and the coupler stub termination (end part); 8 crossings drawn plain [assumed] with reason. Anchor 4 (end parts withheld, a few links assumed with a stated reason). Same as gehl / rombouts / ikeda (4) |
| Electrical | 4 | 4 | yes, other reason | checks log: nets 29 / 29, findings 0; final audit Electrical regions: every region correct or acceptable, "No electrical line a human can follow on the picture is missing". Withheld: substrate return (back side; rombouts2024 scored 5 with its n-contact not drawn, so this does not count), and four unresolved features on the metal: the strips between laser sections 3 and 4 (final audit: "would join two separately padded sections; layer not resolved"), the MZM gold segment, the four lead dots. If none is electrical, anchor 5 holds literally; since each may be short metal and is withheld, take the lower (4). The RF pad 2 / 3 arm order is a pad-name assignment (lines drawn as seen), not a tracing gap; it does not by itself lower the score. D1527's analogy (liu2023 chamfers = "short joints") is loose: chamfers are electrode shape, not joints. See rubric item R4 |
| Completeness | 4 | 4 | yes | LVS log / report.md: exact 178, alias 0, geometry 0, none 16, total 194 = 91.8 % -> 90-98 % band |
| Review | 3 | 3 | yes | Structure (0 high), fidelity (1 high, F1) fixed per D1524; final re-audit accepted, its N1 (medium) fixed in the second fix pass and checked by the coordinator (rubric allows coordinator check). No owner review (DevLog Request is the run order only; TODO "Owner go" open). Level 4 needs owner feedback addressed -> 3 |

## ikeda2020-si-wss-16ch

| Aspect | Scorecard | My score | Agree? | Reason with evidence |
|---|---|---|---|---|
| Scale | 4 | 4 | yes | params.md Scale: 70 um bar located on Fig. 1 (re-measured 1.0159 vs 1.0152 um/px, fidelity audit); carried to Fig. 2 by two lengths measured on both pictures (bus pitch 4.28-4.37, U-turn span 4.33-4.42), intersect 4.33-4.37 (about +-0.5 %). One stated line, not two independent ones -> not 5. Table 1 "L about 500 um" (about 4.5) is approximate and its extent assumed: a check, not a conflict (params: "the Fig. 1 cell is 3 % shorter"). The transfer assumes the Fig. 1 cell has the Fig. 2 cell's layout (params Open doubts; the two transfers agree within 1 %). See rubric item R1 |
| Placement | 3 | 3 | yes | Final audit F1: lead top-band centres within 0.1-1.0 px; F5 rows about 0.5 px (2.2 um) south, upper buses -0.7 to -1.0 px, left as is (below the guide band width of about 2.5 px). Anchor 3 holds: second-pass leads inside bands spread by equal width / gap estimates (DevLog 21:27: 18-24 um widths, 4 um gaps), ch05 / ch11 order estimated. Same level as fandino (edge runs by pitch) and poet |
| Device geometry | 4 | 4 | yes | params.md: contra-directional coupler W1, W2, G, L, periods, dW1 / dW2, Gaussian apodization stated (Table 1); MZ switch and heater pads measured on the 1 um/px Fig. 1; assumed: switch coupler gap 300 nm, polarizer gap / widths / taper, routing width, apodization width, grating alignment. Same pattern as chen2012a (splitter gap assumed), hu2025a (grating, tapers assumed), liu2023 (reflector, tapers assumed), all 4. See rubric item R5 |
| Optical connectivity | 4 | 4 | yes | checks log: conn 104 optical connections, findings 0, 5 drawn ends abutting a withheld end; final audit lanes: I1 -> cells 1-6, 12-7, 13-16 -> O1 and I2 -> O2, drop and switch walks reach both outputs. Withheld: 5 edge couplers (end parts) and ref_rest (reference guide past the picture top, outside the WSS chain). Anchor 4 |
| Electrical | 3 | 3 | yes | report.md / LVS log: 38 / 38 nets; all 32 heaters, contact pads, 6 strips and the on-picture leads drawn (final audit Electrical regions, plus the second pass). Withheld: 40 bond pads and 6 strip lines (about 800 um, off the picture, Fig. 3) and lead_ch02_hl_rest; no heater net reaches a drawn pad. Not "a few short joints" (4); not "mostly withheld" (2): the on-picture metal is drawn. Same as gehl2017 (lines to pads withheld) and poet (TIA pad-row traces withheld), both 3. Off-picture pads count against: the rubric scores the layout, not the picture coverage (same rule as completeness) |
| Completeness | 3 | 3 | yes | LVS log / report.md: exact 238, none 53, total 291 = 81.8 % -> 75-90 % band. Withheld recounted: 40 pads + 6 lines + 1 lead remainder + 5 edge couplers + ref_rest = 53 |
| Review | 3 | 3 | yes | Structure (0 high), fidelity (2 high, F1 / F2) fixed per D1523; final re-audit accepted; its N1 (high) and N2 (medium) fixed in the second pass and checked by the coordinator (checks and LVS rerun, compares viewed). No owner review -> 3. Open defect not recorded in the scorecard: see disagreement 4 |

## Basis lines against their cited files

All checked lines match their files, including: tag counts (fandino paper 102 / measured 316 / assumed 17 / estimate
8 / atlas 4, 16 withheld; ikeda 202 / 636 / 0 / 13 / 0, 53 withheld), checks and LVS logs (fandino 211104: checks 0 in
8 classes, 61 optical, 29 nets, exact 178 / none 16, stated counts 7 of 7; ikeda 212510: checks 0, 104 optical, 127
electrical, exact 238 / none 53, 38 nets, stated counts 5 of 5, negtests pass), audit counts (fandino structure 0 / 1 /
4, fidelity 1 / 7 / 8, final 20 fixed / 3 partly, new 0 / 1 / 4; ikeda structure 0 / 2 / 1, fidelity 2 / 2 / 3, final 8
fixed / 2 partly, new 1 / 1 / 3), the final-audit quotes, and D1527 / D1528 as written in DevLog-033.

Minor inaccuracies:
- fandino basis, scale reasoning: "between anchors 4 and 2, take the lower that holds". No lower anchor holds (anchor 2,
  "assumed physical sizes only", does not: the die size is stated). The score is right; the reasoning should read
  "misses anchor 4, matches no lower anchor: one level below, 3".
- ikeda basis, placement line cites "ch12_hl join under the turn guides estimated" to DevLog progress 21:27; that entry
  does not say it (params.md Open doubts does). Re-point to params.md.
- D1528 text calls Fig. 2 "the die figure"; it is the circuit micrograph (the die edges are not on it, chip.yaml
  scale_note). DevLog wording only.

## Disagreements and recommendations

No score changes. Note and basis corrections:

1. fandino scale note (wording, medium). "stated 6 x 4 mm die gives 7.81 um/px (7.74-7.83) as upper bounds" says the
   die gives the value and the range; it gives only the upper bounds (7.82 / 7.83), the lower end is the pad-row
   estimate. Proposed (97 characters):
   `No scale bar; 6 x 4 mm die, right and bottom edges cut: at most 7.83 um/px; 7.81 used (7.74-7.83)`
2. ikeda geometry note (wording, medium). "Grating coupler widths, gap, periods, depths stated" names a fiber grating
   coupler; the device is the contra-directional (grating-assisted) coupler, and "coupler gaps" is ambiguous between
   it and the switch's directional couplers. Proposed (102 characters):
   `Contra-directional coupler widths, gap, periods stated; switch measured; switch gap, polarizer assumed`
3. fandino completeness note (wording, low). "16 withheld: facet converters and unidentified marks" omits the stub
   termination and the substrate return. Proposed (101 characters):
   `178 of 194 components drawn (92 %); 16 withheld: facet converters, unresolved marks, substrate return`
4. ikeda open item not recorded (low, no score change). params.md lists "Other dark lines and areas" (faint line at
   x 797 px, dark area x 896-928 / y 43-50 px, bands at x 671-696 and 778-803 px near the top edge) in the table
   headed "Not drawn (withheld in the netlist)", but none has a netlist entry (the 53 `withheld:` entries are pads,
   lines, ch02 remainder, edge couplers, ref_rest). The final audit's N2 rule ("a feature a human sees is drawn, or
   withheld with a specific reason") is met only in params.md, so the manifest and Chips tab do not mention them. It
   keeps review at 3 ("known open defects") and electrical at 3. Recommend: a basis line recording it, a DevLog TODO
   (netlist entries or a corrected table heading), and optionally the review note
   `Three audits passed after two fix passes; not yet reviewed live; a few dark lines unresolved` (91 characters).
5. D1527 reasoning (record only). Keep electrical 4, but record the reason as "unresolved, possibly metal features
   withheld (laser section strips, MZM gold segment, lead dots); between anchors 5 and 4 take the lower", not the
   chamfer analogy and not the RF arm order (a pad-name assumption with the lines drawn as seen).
6. Older chip, rombouts2024 basis (low, no score change). Its scale line reads "anchor 3 'stated device lengths only'
   holds literally", wording of the anchor before D1481. Under the current anchor its 3 rests on the die-size conflict
   (its own params line: "stated die size 2.58 / 3.19 um/px, conflict"). Recommend rewording that basis line.
7. Older chip, rombouts2024 vs fandino2016 electrical (observation, no change). rombouts (5) drew its uncertain tan
   segments as traces (fidelity audit F7, "record as an interpretation"); fandino (4) withheld its uncertain
   features. Under the anchors both scores are right, but drawing an interpretation scores higher than withholding
   it. Rubric item R4 makes the rule explicit.

## Rubric anchors found ambiguous, with proposed wording

- R1 Scale, partly located or transferred lines. Add to the clarification paragraph: "A stated length located at one
  end only (the other end cut off by the photograph) gives a one-sided bound: it counts as a line only together with a
  second located line that sets the other bound. A scale bar on a companion picture counts as one line on this
  picture when two or more lengths measured on both pictures carry it over and agree within the interval."
  (fandino scale 3, ikeda scale 4 under this wording.)
- R2 "Between two anchors take the lower" when no lower anchor matches. Scale 3 lists only defect conditions, so a
  case that misses anchor 4 for another reason matches nothing. Proposed: "A level applies when its anchor holds; a
  case that misses an anchor and matches none below it takes the next level down."
- R3 Placement "about one feature width". For a 1.5 um guide at 7.81 um/px the physical width is 0.2 px; the picture
  shows about 2 px. Proposed: "one feature width on the picture (the larger of the drawn width and the picture's line
  width)". Also say whether regions outside the paper's circuit (decorative or test structures, such as fandino's edge
  bundles) count; proposed: "they count when drawn".
- R4 Electrical level 4 "a few short joints withheld" is applied to electrode chamfers (liu2023), an assumed bus wire
  width (chen2012a), withheld ring heaters (rizzo2023) and unresolved metal features (fandino). Proposed level 4:
  "drawn, with a few short joints, small metal features or devices withheld, or a few widths assumed"; add to level 5:
  "nothing on the metal withheld; a feature drawn by interpretation counts as drawn when an audit accepted it; a
  back-side or substrate contact is not an electrical I/O".
- R5 Geometry level 4 "the rest measured": chen2012a, hu2025a, liu2023 and ikeda2020 score 4 with a few minor parts
  assumed. Proposed: "most stated, the rest measured; a few minor parts (tapers, gaps, terminations) assumed".
