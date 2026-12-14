---
title: Audit of talk batch talk_p1_agnihotri (repp2026_3_4_agnihotri, Agnihotri, design-for-test in photonics)
date: 2026-12-13
mode: read-only
patch: data/_staging/talks/talk_p1_agnihotri/audited/ (corrected copies of the batch CSVs)
---

# Audit: talk_p1_agnihotri

Summary: 27 findings checked: 19 ok, 6 imprecise, 2 over-split (merged into a neighbour), 0 wrong; no misses. Summary
and citation ok. Corrected batch: 25 findings, 1 citation, 1 summary; `talk_merge_staging.py --dry-run` 0 errors.

Checked: full text.md; every slide PNG 5-26 (every cited slide and the skipped slides 5 and 18); slides 1-4 by text
layer plus slide 4 PNG.

## Per-finding verdicts (original ids)

| verdict | n | findings |
|---|---|---|
| ok | 19 | f02, f04, f06, f07, f08, f09, f10, f12, f13, f14, f15, f17, f18, f21, f22, f23, f24, f25, f26 |
| imprecise | 6 | f01, f03, f05, f11, f16, f27 |
| over-split (merged, row removed) | 2 | f19, f20 |
| wrong | 0 | - |

Locators all correct for the 2-up layout (slide M on page ceil(M/2)). Basis: all rows correctly `speaker_statement`
(no measured data, no standard named, no attributed figure besides the OpSIS image credit). No component metric is
warranted: slide 20 radii, FSRs, period and magnification are design values without a measured spectrum. Vernier
numbers (slide 20): printed 67.19 nm; rounded FSRs give 4.7 x 4.4 / 0.3 = 68.9 nm and 4.4 / 0.3 = 14.7 (15 printed);
both rings imply the same group index (about 3.71 at 1550 nm), so the printed values are mutually consistent; kept as
printed.

## Changes

| finding (old id) | field | old -> new | why | slide |
|---|---|---|---|---|
| f01 | statement | "Fabrication variation changes waveguide dimensions through over-etching and mask misalignment; ... branch point is displaced from its ideal position." -> "Fabrication process variation shows up as changed waveguide dimensions, over-etching and mask misalignment; the example is a Y-junction whose branch point is shifted by a distance d from its ideal position." | slide lists the three as parallel bullets, not cause and effect; figure labels the shift d | p.3 slide 6 |
| f03 | statement | "...long-term heater use and temperature cycling..." -> "...long-term heater use and temperature fluctuations..." | slide says fluctuations; cycling is a stress-test term the slide does not use | p.4 slide 8 |
| f05 | statement | "...aging shows as rising dark current and electromigration in thin metal contacts, giving lower modulation efficiency..." -> "Carrier-induced or electrical-stress aging: rising dark current and electromigration in thin metal contacts (listed as its causes) lower modulation efficiency and degrade overall performance." | the table puts dark-current rise and electromigration in the Causes column | p.4 slide 8 |
| f11 | families | modulator;resonator;phase_shifter -> modulator;resonator;splitter;phase_shifter | the comparator is a Y-combiner (splitter family) | p.6 slide 12 |
| f16 | condition / notes | condition "carrier distribution shown at 0 V and -4 V bias" -> empty; notes -> "Slide shows a simulated pn-junction carrier map at 0 V and -4 V bias; no measured values." | no value on the row, so the bias labels are not a condition | p.9 slide 17 |
| f19 | row | removed; 21.9 um radius and 4.7 nm FSR moved into f21 | over-split: one test-cell design over three rows | p.10 slide 20 |
| f20 | row | removed; 23.4 um radius and 4.4 nm FSR moved into f21 | same | p.10 slide 20 |
| f21 | subject / statement / condition | "Vernier test cell envelope period" -> "Vernier test cell design values"; statement and condition now carry both rings (radius, FSR), the 0.3 nm mismatch and the 67.19 nm envelope period (value unchanged) | merge target | p.10 slide 20 |
| f27 | statement | adds built-in self-test and post-fabrication tuning, security for photonics generally (not only co-packaged optics) | old text dropped two bullets | p.13 slide 26 |
| f21-f27 | finding_id | renumbered f19-f25 | contiguous ids in slide order after the removals | - |

## Misses added

None. Slide 5 (generic introduction) is covered by f01-f02 and f09; slide 18 (textbook depletion / injection /
thermal tuning) correctly skipped; slide 11 benefits box covered by f09 / f10; slide 13 control bit implied by f12.

## Coordinator questions (rulings in DevLog-034)

1. Keep the f19 / f20 merge (design values of a test structure, not component data)? Recommended: keep.
2. f10 rests on a figure the slide credits to AI image generation: keep with its note? Recommended: keep.
3. Dimensionless ratio (slide 20 magnification, printed "15 x"): unit empty, parameter names the ratio. Recommended:
   empty unit for dimensionless ratios in all talk batches; note it in the skill.
4. Four statements at 243-246 characters vs the "about 240" guide. Recommended: accept.
