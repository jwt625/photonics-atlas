---
title: "Scorecard audit: stabile2016-inp-4x4-ring-switch"
date: 2026-12-19
mode: fresh-context, read-only (skill step j2, scorecard audit)
---

# Scorecard audit: stabile2016-inp-4x4-ring-switch (2026-12-19)

**Verdict: 7 of 7 scores agree** (scale 5, placement 3, geometry 4, optical 4, electrical 4, completeness 4, review 3; overall 3.9,
above the 3.0 gate). Two notes and two basis lines are stale or miss a rubric requirement (C1, C2); one record inconsistency (C3); two
rubric clarifications proposed so the scale and facet calls are written down (R1, R2).

| | Card | Mine |
|---|---|---|
| Overall | 3.9 (27/7) | 3.9 (27/7 = 3.86) |
| Above the 3.0 gate | yes | yes |

Read: `.claude/skills/pic-layout-reconstruct/SKILL.md` step j2, `pic_layouts/SCORECARD.md` in full, the chip's `scorecard.yaml`, `params.md`,
`config/scale.yaml`, `config/placement.yaml`, tag counts of `config/cells.yaml` and `netlist.yaml`, the 2026-12-18 fidelity and structure
audits and the 2026-12-19 final audit of this chip, DevLog-042 (D1744, D1750, progress lines 23:16-01:05), the scorecards of ding2017,
jayatilleka2019, doerr2011b (plus the scale and optical lines of rombouts2025, chen2012a, catalalahoz2026) and the ding2017 scorecard audit
as format example. No paper, picture or compare image opened (step j2: record only). Paths are relative to the chip folder unless they
start with `DevLog` or `pic_layouts`.

## Run

`uv run python -m pic_layouts.harness.run --chip pic_layouts/chips/stabile2016-inp-4x4-ring-switch all` (2026-12-19 01:05; the slug alone
fails with "no config/lvs.yaml", the path form works): RUN PASS: build, checks 9 classes 0, LVS strict `{'none': 9, 'exact': 336}`, strict
findings 0, errors 0, nets 72 = 72, `clear_wires` 0 in 37 views, lyp, preview, negtests pass, guards g0-g19 pass. `outputs/layout.gds` sha256
f75fdc06764500aa351d2ebcbcd3e1f13b674c77a9ba87c7cf20f08d80d27452, equal to the fix pass 2 line (DevLog-042 00:47). Logs:
`.scratch/run_*_20261219-010534.log`. `scorecard check`: 21 scorecards valid, this chip "overall 3.9 (5, 3, 4, 4, 4, 4, 3)".

## Per aspect

| Aspect | Given | Mine | Agree | Reason (deciding anchor) |
|---|---|---|---|---|
| Scale | 5 | 5 | yes | Anchor 5: two stated lines located at both ends on 1 px design line work: 850 um column pitch (97.78 px, three steps on ring bends and vertical buses, 0.15 px spread: 8.68-8.71) and 250 um row pitch (28.84 px, line fit of four buses: 8.64-8.70); used 8.68-8.71 = +-0.17 %; no stated value in conflict (SOA box 8.62-8.93 reaches the range). The cell frame is a check, not a line: band 12.5 px wide, inner / outer edges 8.92 / 8.49 (+-2.5 %) exceed the 2 % of the level claimed (rubric: another edge criterion). The two pitches lie on different axes; the frame aspect 528.85 / 459.25 = 1.1516 against 4.6 / 4.0 = 1.15 (0.14 %) shows the drawing is isotropic, so both set one scale. Doubt toward 4: params.md files the pitches as one row ("850 um horizontal, 250 um vertical", one locator), and the precedent counts a die's width and height from one statement as one line (jayatilleka2019, rombouts2025, ding2017). I count them independent: different stated quantities read on different features, no shared reading or statement error, unlike a die outline whose two sides share the edge identification. See R1 |
| Placement | 3 | 3 | yes | Anchor 3 by the merged-region clause: the five column 4 lanes are `[estimate: +-1 px]` (`config/placement.yaml` `lanes_col4`, the only estimate tag; 36 measured, 0 assumed) where the drawing merges them into one band (final audit Not findings), as ding2017 (merged shuffle levels, 3) and jayatilleka2019 (3). Anchor 4 would also be doubtful without the lanes: fan residual maximum 5.0 px top / 3.2 px bottom (final audit F2) against a track width of 3.45 px (30 um) and a picture line width of 3.4-3.6 px, on 0.65 % of the fan metal. Every other region measured within 1-2 px; final audit N1-N3 offsets (3.7-10.3 px) fixed in pass 2 and the fixes viewed by the coordinator on overlays (DevLog-042 01:05). Basis and note stale on that point and the note does not say how many lanes (C1) |
| Geometry | 4 | 4 | yes | Main devices (ring switch element, crossing, SOA): coupler length 450 um, gaps 1.1 / 1.56 um, coupler guide width 2 um, 20 um bends, circumference 1305 um, SOA length 500 um stated; crossing a plain intersection of 2 um guides, measured on Fig. 1(a), 1(c), so no defining dimension assumed (unlike jayatilleka2019, crossing core assumed, 3; unlike ding2017, MMI assumed, 3). Bend profile, tapers, S-bends, deep-etch windows, electrode extents measured on Fig. 1. Assumed: crossing arm length, tap gap, SOA active width, photodiode body and contact, pad inset, track start (cells.yaml 11 paper / 20 measured / 2 estimate / 8 assumed; netlist 616 / 672 / 0 / 32). The card's doubt "guide width outside the couplers assumed" is weaker than stated: the fidelity audit measured the guides 6-7 px wide on Fig. 1(b) at 0.32 um/px (2 um), Not findings. Not 5: the element's bend profile and tapers are measured, not stated |
| Optical | 4 | 4 | yes | Anchor 4: topology complete (each input reaches all four outputs and the 16 photodiodes; fidelity audit walk of 96 connections), chains continuous, conn 0, ports allowlist only 8 facet ends, 4 calibration hooks, 4 tap hooks (terminations as drawn); 8 facet entries withheld (plan view not resolved, guides drawn to the frame): "end parts (facet couplers and their leads) withheld"; anchor 5 "nothing on the optical path withheld" fails. As rombouts2024 / rombouts2025 (4). The difference to ding2017 (5) is how the facet was recorded: ding2017 drew the last 20 um of guide as the facet entry, tagged assumed; here the guide runs to the frame and a separate facet entry is withheld. Same drawn content, 1 point here and 1 under completeness. By the rubric's letter 4 is right; see R2 |
| Electrical | 4 | 4 | yes | Anchor 4 by the contact clause: 72 pads, 48 electrodes, 8 SOA contacts, 16 photodiode contacts, 44 fan tracks, 5 lanes per column and 3 tap stubs drawn, nets 72 = 72, metal 0 short / 0 floating, nothing on the metal withheld (final audit), but the photodiode contact 26 x 18 um is assumed ("assumed contact dimensions inside a device count as a few widths assumed"); pad inset and track start also assumed. As ding2017 and doerr2011b (4); rombouts2025 (5) had no assumed contact |
| Completeness | 4 | 4 | yes | LVS strict (my run): exact 336, none 9 (8 facets, cell label), 345 total = 97.39 %, inside 90-98 %. As rombouts2025 (97.9 %, facet couplers withheld, 4). With the facet guides recorded as drawn entries it would be 344 / 345 (R2) |
| Review | 3 | 3 | yes | Anchor 3: fidelity (0 high / 3 medium / 5 low) and structure (0 / 2 / 7) audits passed, pass 1 fixes verified by the final audit (0 / 3 / 5), pass 2 (N1-N8) applied, run clean, the N1-N3 position fixes viewed by the coordinator on overlays at x8 / x5 (DevLog-042 01:05). No owner review, so not 4. Note and basis stale on the overlay check (C1) |

## Basis lines checked

| Basis claim | Source | Result |
|---|---|---|
| 97.78 px over three steps, spread 0.15 px, 8.68-8.71; row 28.84 px, 8.64-8.70; frame 528.85 px 8.69-8.72, short side 459.25 px 8.710; used 8.695 +-0.17 % | `config/scale.yaml`, params.md Scale | true |
| Frame inner / outer edges 8.92 / 8.49 | `config/scale.yaml` band edges 138.5-654.25 / 126.0-667.95 px: 4600 / 515.75 = 8.92, 4600 / 541.95 = 8.49 | true |
| placement.yaml: measured 36, estimate 1 (lanes_col4), no assumed | own tag count | true |
| Final audit: column 4 lanes merge into one 601-616 px band; layout lanes inside | final audit Not findings | as written; numbers inconsistent (C3) |
| Fan residual 0.65 %, maximum 5.0 px top, 3.2 px bottom | final audit F2 row | true |
| Pass 2 values: loop apex 202.3 / 202.3 / 203.5, tap 4 slanted riser, east pads 628.8-653.0 / 634.8-653.0, SOA out 2 lead at 155 px | params.md Picture-measured placement; DevLog-042 00:47 | true |
| GDS f75fdc06... equal to the pass 2 line | own sha256 after my run | true |
| "the pass-2 positions were not compared on an overlay by an auditor or the coordinator"; "no coordinator overlay check of N1-N3 is recorded in DevLog-042" | DevLog-042 01:05 | stale: the coordinator overlay check of the tap 1-4 region (x8) and the east pad column (x5) is recorded after scoring; not re-audited remains true (C1) |
| cells.yaml paper 11, measured 20, estimate 2, assumed 8; netlist 616 / 672 / 0 / 32, atlas 0 | own tag count | true |
| Checks 9 classes 0; conn 96, findings 0; ports allowlist 8 / 4 / 4 | final audit Runs, my run | true |
| LVS 336 exact / 9 none = 97.39 %, strict 0, 72 nets | my run | true |
| Audit counts 0/3/5, 0/2/7, 0/3/5 | the three audit files | true |
| Crossing "plain 90 deg intersection [measured: Fig. 1(a), 1(c)]" | params.md Element geometry, final audit F6 | true |
| Photodiode contact 26 x 18 um assumed, active 20 x 12 um estimate | params.md Assumed values | true |

Notes: no internal ids, decision ids, DevLog references, finding ids or `cmp_` / `lit_` tokens (grep: 0). Lengths 99-106 characters, within
"about 100" (ding2017 86-104).

## Findings

### C1 (low) Placement and review: stale overlay statement; note does not say how many lanes

The card was written at 01:05 before the coordinator recorded the overlay check of the pass 2 fixes (DevLog-042 01:05: tap loops, tap 4
slanted riser and west-facing photodiode, east pad edges and the separate vertical track sit on the picture). The placement basis ("the pass-2
positions were not compared on an overlay by an auditor or the coordinator"), the run basis ("no coordinator overlay check of N1-N3 is
recorded") and the review basis / note ("not re-checked") are now stale. The rubric's merged-region clause also asks that "the note says how
many"; the placement note says "column 4 lanes estimated" without the count, and "fans within 1-2 px" overstates the fan fit (maximum 5.0 px on
0.65 % of the metal). Scores unaffected.

```yaml
  placement:    {score: 3, note: "Lattice and pads within 1-2 px, fans mostly; tap and pad offsets fixed; the 5 column 4 lanes estimated"}
  review:       {score: 3, note: "Three audits, no high finding; last mediums fixed, checked on an overlay; not reviewed by owner"}
```

Basis "Placement scored 3: ...": replace "Also: offsets of 4-10 px found by the final audit were fixed, but the pass-2 positions were not
compared on an overlay by an auditor or the coordinator;" with
`Also: offsets of 4-10 px found by the final audit were fixed and the fixes viewed by the coordinator on x8 / x5 overlays (DevLog-042 01:05), not re-audited;`.
Basis "Run at scoring ...": replace "Pass 2 was not re-audited and no coordinator overlay check of N1-N3 is recorded in DevLog-042" with
`Pass 2 was not re-audited; the coordinator viewed the N1-N3 fixes on overlays after scoring (DevLog-042 01:05)`.
Basis "Review scored 3: ...": replace "Doubt: the pass-2 placement fixes rest on the builder's report and the clean run, not on an overlay
check" with `The pass-2 placement fixes were viewed by the coordinator on overlays (DevLog-042 01:05), not re-audited`.

### C2 (low) Geometry basis: the guide-width doubt has a measurement

Add to "Geometry scored 4: ...": `Guide width outside the couplers is tagged assumed but read 6-7 px = 2 um on Fig. 1(b) at 0.32 um/px (fidelity audit, Not findings), so the doubt toward 3 rests on the SOA active width only`.
Score unaffected.

### C3 (low, record only) Column 4 lane positions disagree across the record

`lanes_col4` 36.0-54.0 px from the column centre (566.09 px) puts the lane centres at 602.1-620.1 px. The placement comment gives the bands
"at about 603-621 px", the fidelity audit "602-615 px at y 175-185", and the final audit a band of "601-616 px" with "the layout's five lanes
at 600-621 px" said to lie "inside it". Lane 5 sits up to about 4 px east of the final audit's band edge. The score is already 3 for these
lanes; when the chip is next touched, the builder or an audit should restate one band extent and confirm lane 5.

## Proposed rubric clarifications

| Id | Topic | Proposed sentence | Effect on the other chips |
|---|---|---|---|
| R1 | Two pitches of one lattice | After "Copies of one value that both reach the range are one line, not two independent lines." add: "Two different stated lengths (a column and a row pitch) read on different features are independent lines even when printed in one sentence and lying on different axes, provided the picture is shown isotropic; a die's width and height read on its outline stay one line." | none: records stabile2016 (5); jayatilleka2019, rombouts2025, ding2017 keep the die-size reading |
| R2 | Facet recorded separately | After "A coupler left out as a whole is an end part withheld." add: "A facet entry withheld because its plan view (angle, converter) is not resolved, while its guide is drawn to the die edge, is an end part withheld; a guide drawn to the die edge with no separate facet entry is not." | none: records stabile2016 and rombouts2024 / 2025 (4) and ding2017 (5) as scored; makes visible that the 0.3 overall gap between ding2017 and stabile2016 comes from how the facet is recorded |

## Questions

1. Accept C1-C2 text edits? Recommendation: yes; no score changes, overall stays 3.9, chip stays above the 3.0 gate.
2. Adopt R1 and R2? Recommendation: yes, both record the readings already used, no rescore needed.

## Not checked

- The paper, the mask drawing, the photograph and the coordinator's overlay crops were not opened (step j2: record only); the overlay
  check is taken from the DevLog-042 01:05 line.
- Negative test cases were not reviewed one by one beyond the run's PASS lines.
