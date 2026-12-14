---
title: "Final re-audit: fandino2016-inp-mwp-filter (after the fix pass)"
date: 2026-12-13
mode: read-only, fresh context (structure and fidelity lenses; skill pic-layout-reconstruct steps e-j)
---

# Final re-audit: fandino2016-inp-mwp-filter (2026-12-13)

Scope: verify every finding the fidelity audit (F1-F16) and the structure audit (S1-S5) raised and D1524 accepted, and
find what the fix pass broke or introduced. Read-only on the chip and the repo, except one deterministic rebuild of
the chip's own `outputs/` (byte-identical, see below). Scratch files, scripts and logs: session scratch folder
`fandino_final/` (not committed). Picture: `references/fig1d.png` (780 x 520 px). um at 7.81 um/px.

## Verdict

**Accept after listed fixes.** Every accepted structure finding is fixed and verified. Seven fidelity findings and
nine low items are fixed. One accepted item is partly fixed (F7, edge bundles) and two low items are partly fixed
(F9, F14).

The fix pass left one new medium finding. The laser 2 line runs about 5 px (35-39 um) north of its picture row, and
its upper corner, which the picture resolves, is drawn as an unresolved Euler corner (N1). Four new low findings.

Before publish, fix N1, the north-east part of F7 that N1 touches, and F14. The rest can ride along or be recorded.

Counts:
- Accepted findings: 20 fixed, 3 partly fixed, 0 not fixed.
- New findings: 0 high, 1 medium, 4 low.

## Reproduced results

| Item | Command / evidence | Result |
|---|---|---|
| Build determinism | copy of `outputs/`, then `run --chip <chip> build` | GDS sha256 f9a95cf6... before = after; `diff -r` of `outputs/` empty; 143 cells |
| Checks | `checks --chip <chip> outputs/layout.gds` | PASS, all 8 classes 0. Details below the table |
| LVS | `lvs_export --chip <chip> --check` (strict) | 0 findings, 0 errors. Details below the table |
| lyp | `lyp --chip <chip> --check` | 7 layers, 4 groups, NET_LABEL hidden, equal to config |
| Self-test | `checks --selftest` | PASS (109 cases) |
| Atlas | `scripts/build_pic_layouts.py --check` | 11 chips valid |
| Chip negtests | `negtests --gds outputs/layout.gds --out <scratch>` | 12 / 12 caught (a-l) |
| Netlist vs generator | `netlist_gen.main()` with its write redirected to scratch | byte-equal (sha256 1ab6437f...); 194 instances, 68 waveguides, 29 leads |
| Manifest counts | `outputs/lvs/*.lvs.json` | 194 components, 178 connections, 29 nets; chip.yaml counts (143 / 194 / 178) equal |

Checks details:
- 61 optical connections, 29 / 29 nets.
- 36 metal islands, 29 labels.
- 7 pads without a lead, classed as wirebond.
- 68 smooth cells, 31 at an exception floor. Largest vertex turn 0.360 deg. Smallest radius 47.32 um (wg_r_mo2_6,
  floor 46.4).

LVS details:
- 178 exact, 16 withheld.
- Stated counts all equal the paper: 2 lasers, 4 photodiodes, 4 RF pads, 6 RAMZI heaters, 2 RAMZI 3 dB couplers,
  2 MZM phase shifters, 3 photodiodes at the 2 x 3 MZI.
- Nets 29 = 29.

## Accepted findings: status

### Structure

| Finding | Status | Evidence |
|---|---|---|
| S1 1 nm slits at crossing x1 | **fixed** | Details below the table |
| S2 heater check inert (comment) | **fixed** (wording) | `checks.yaml metal.heater_contact_cluster_um` now says "not used: no VIA1 / M2 on this chip ... the HEATER contact check is skipped". The harness part (H3) stays deferred |
| S3 per-group floors, silent reductions | **fixed** | Details below the table |
| S4 racetrack end-face tilt | **fixed** | `plan.ring` uses `R = D2 - 0.01` (10 nm stub). `wg._strips` builds both end faces from the port axes. Face probe over all 136 route ends: 0 tilted faces at mated seams. Only the open angled facet ends tilt, 0.011-0.037 deg (grid rounding on 7 deg faces) |
| S5 split count, docstring | **fixed** | The `wg._strips` docstring now names the 8190-point GDSII limit and CHUNK 1500. The DevLog records 7 split cells |

S1 evidence:
- x1 is built in chip axes (`devices.crossing(..., rot=th)`, instance rotation 0). The instance walk finds no
  non-Manhattan instance.
- Every route end is on the 1 nm grid.
- Seam window probe, at every route end, of uncovered core in a (1.48 um x 20 nm) window across the face: 0 at all
  mated seams. The only uncovered windows are the 24 open ends (facets, the coupler stub, the edge bundles), by design.
- `notch_check` / `isolated_check` under 10 nm on the merged core:
  - No pair with edges of 1 um or more.
  - 2 zero-distance pairs of 3-17 nm edges at the x1 arm junction (the acute corners of a 55 deg crossing).
  - 8 pairs of 9 nm with 1-4 nm edges at the racetrack stubs.
- The build's core guard runs on every build. On a scratch GDS it catches:
  - a 1 nm shift of mzi_d2: 2 gaps, 1.0 nm across 1.50 / 1.50 um edges at x1;
  - a 1 nm shift of r_mo1_2: a 1.0 nm notch.

  The check classes still pass both shifts (harness gap H1, deferred).

S3 evidence:
- 31 cell-only exceptions, one per cell. Each floor is the drawn minimum x 0.98; I recomputed 6 of them, all equal.
- All 31 are used once. No drawn radius is below its floor (bends 0).
- 13 reductions in 11 cells are logged on every build. All 13 are Euler corners; no measured circular corner is
  reduced.
- Guard tests, in memory with configs edited in the process only:
  - exception of wg_r_tl2 removed: raises "corner reduced to fit but not listed" and "not listed";
  - exception of wg_mzi_p2 removed: raises;
  - floor of wg_mzi_lo1 raised to 72: raises "under its floor";
  - r_tl1 row squeezed to y 60 px (a cell with no exception): raises.

  So the build fails on an unlisted reduction, as claimed.

Bend floors, justification:
- The reasons give the measured room (px) that forces each tight bend.
- Four floors rest partly on estimates. wg_edge_n1-n4 depend on the estimated run rows. wg_r_c3_2 and wg_mzi_d2 rest
  on Euler corners whose picture fits are not clean (rms 0.96 / 1.1 px). Their tag `[measured]` is generous but the
  reasons say so.
- wg_r_tl2's floor (133.6 um) exists only because of the misplaced row (N1).

### Fidelity

| Finding | Status | Evidence (px and um) |
|---|---|---|
| F1 DC leads 30 um | **fixed** | Details below the table |
| F2 corners as measured circles | **fixed**, with one inconsistency (N3) and one missed corner (N1) | Details below the table |
| F3 DC pads 12 x 12 px | **fixed** | `cmp_padsN.png`, `cmp_padsS.png` (3x): 16 + 16 pads, drawn 12 px (94 um) squares on the picture's pads; north centres y 25.3, south 508.8. Count 32 DC + 4 RF in the netlist and the GDS |
| F4 MZM west electrode y 197-290.6 | **fixed** | Details below the table |
| F5 3 dB coupler | **fixed**; face at y 267 confirmed | Details below the table |
| F6 right-facet aux inputs | **fixed** | `cmp_rfacet.png` (8x): both guides horizontal west of x 732-735 px, then straight at 6.8 deg to the die box, on the picture's ridges. The converters are withheld with a specific reason. The ports are allowlisted with a paper locator |
| F7 edge bundles | **partly fixed** | Details below the table |
| F8 laser lead routes | **fixed**; the builder's rows are right | Details below the table |
| F9 scale one-sided | **partly fixed** (N5) | `scale.yaml` evidence lists both die lines as upper bounds (7.82 / 7.83 um/px) and adds the pad-row symmetry line. But `um_per_px_range` [7.74, 7.88] and the chip.yaml `scale_note` still call 7.74-7.88 "the likely range", above both stated maxima |
| F10 electrode width, FWHM note | **fixed** | Details below the table |
| F11 RF pad numbering wording | **fixed** | netlist `pad_rf*` source: "numbered by function from Fig. 1(b) and p.9; on the die they run south to north ... which MZM arm is pad 2 and which pad 3 is [assumed]" |
| F12 pad 3 bump | **fixed** | `tr_rf3` with rounded corners at top y 234.5; `cmp_mzm.png` overlay on the omega |
| F13 logo hollow | **fixed** | `marks.yaml outline_px: 1.0` on both logo entries; die compare shows outlined letters |
| F14 laser phase section in params.md | **partly fixed** (N4) | The manifest `tl1` desc is right ("a phase section is stated (p.6 Fig. 3 caption, p.7)"). params.md is not, see N4 |
| F15 heater lead dots | **fixed** | withheld `heater_lead_dots` with the four measured positions and "identity not resolved" |
| F16 small offsets | **fixed** | aux input 1 row y 437.6 px; 2 x 3 MZI verticals x 472.5 / 476.0; r_in_2 vertical x 572.2 (placement.yaml) |

F1 evidence:
- `cells.yaml trace.lead_width` 30.0 with the measured tag; corner radius 20 um.
- KLayout width check on M3: the only shapes under 29.9 um are the three 28 um electrodes.
- `cmp_bus.png` (x 90-260, y 300-420, 5x): leads sit on the picture's leads, rounded jogs, within about 1 px.
- Spacing between islands: the smallest is 12.96 um, in the south-west bus at (192-217, 320) px. The SPACING floor is
  5 um.
- My negtests on scratch GDS copies:
  - M3 strap between tr_b03 and tr_b04: caught, metal SHORT 2.
  - tr_t07 cut across its run: caught, metal 2 and nets 1.
  - labels tl2_e1 and tl2_e3 swapped: caught, nets 2.

F2 evidence:
- Resolved corners use `[x, y, R]` arcs (p 0): 150 um, and 169 um on r_pm_1.
- My calibrated fits: see "Circle fits" below.
- The audit-listed corners are drawn as circles: r_tl1 x3, r_mo1_1, r_mo2_5 x2, r_pm_1, r_c3_1, r_c3_2 x3, the r_in_2
  and r_pd4_2 row corners, and the 2 x 3 MZI loop corners.

F4 evidence: `cmp_mzm.png` (x 690-775, y 100-350, 4x):
- West electrode gold on the picture from about y 197 px. Drawn 197-290.6.
- East electrode drawn 150-245.6, on the picture's gold.
- PM electrode drawn 108-200.3.
- Gold segment at y 151-160 px withheld (`mzm_gold_w`).

F5 evidence:
- `cmp_cpl3.png` (8x); row profiles over x 636-672 (`cpl3.py`).
- The two outputs resolve as separate peaks down to y 259 px (x 650 / 655, 5 px = 39 um apart).
- The half-level run is 7-8 px wide at y 260-263, then a single band 5-6 px wide from y 264 to 309.
- With the drawn 8 um output spacing at the face and 109-150 um exit bends, back-projecting the separations measured
  at y 257-263 puts the face at y 266-268 px.
- So the band top at 264 is the two outputs merging under the blur, not the face. The first audit's 261 is the end of
  peak separation, not the face. **Drawn 267-309 px is right** (within 1 px).
- The c3_stub / r_c3_1 exception class (51-54 um) is gone.

F7 evidence:
- Four guides per edge are drawn (block `edge`, unconnected, ports allowlisted).
- Facet ends match the corner fans: north-east x 770 peaks at y 26 / 29 / 33 / 37.
- North run (envelope y 14.5-20.6 px, FWHM 6.7 px against 4.2-4.8 for a single guide) is consistent with the drawn
  15.8-18.8.
- Two gaps:
  - The north-east fan meets the laser 2 line's corner on the picture (N1).
  - The south-east fan starts about 50-80 px earlier than drawn (N2).

F8 evidence: my luminance centroids over each run (`rows.py`), drawn in brackets:

| Lead | Picture row (px) | Drawn (px) |
|---|---|---|
| t07 | 46.9 | 46.7 |
| t08 | 44.0 | 44.1 |
| t09 | 41.5 | 41.5 |
| t13 | 40.8 | 40.5 |
| t14 | 39.9 | 40.0 |
| t15 | 39.1 | 39.3 |

- All within 0.3 px.
- The first audit's 46-47 px for laser 2 is wrong: the laser 2 electrode tops are at y 47.5 px.
- `cmp_laserleads.png` (3x): down, 45 deg jog, row, rounded corner, all on the picture.

F10 evidence:
- `phase.electrode_width` 28.0, measured 25-33 um.
- The `rf_width` note reads "FWHM 4.2-4.5 px". The "about 5.5 px" claim is gone from the RF line.

The low items F9 to F16 are in the table above.

### Circle fits (resolved corners, decides the builder vs first audit disagreement)

Method (`circ.py`, `circ2.py`):
- Ray-centroid ridge points (half-level centroid along 40 rays over the inner part of the quadrant), then a geometric
  circle fit.
- The same fit runs on the layout, rendered at 1x with grow and blurred (sigma 0.9 px).
- A setup counts only where the layout fit reproduces the drawn radius within about 2 % (no neighbour pull). Where it
  does not, I scale the picture value by drawn / layout fit.

| Corner (vertex px) | Picture | Layout fit (drawn) | Ruling |
|---|---|---|---|
| r_tl1 rise top (628, 34) | 19.59 px, 153 um, rms 0.08 | 149.5 (150) | 150 right |
| r_tl1 row east (720.2, 34) | 18.70 px, 146 um, rms 0.07 | 149.7 (150) | 150 right |
| r_mo2_5 U east / west | 150.8 / 159.6 um, rms 0.09 / 0.06 | 149.8 / 149.5 (150) | 150 right |
| r_c3_2 loop east / west | 148.7 / 150.6 um, rms 0.12 / 0.07 | 150.8 / 149.7 (150) | 150 right |
| r_in_2 (128, 290) | 18.39 px, 144 um, rms 0.07 | 148.4 (150) | 150 right |
| r_in_2 (572.2, 339) | 152-154 um, rms 0.07 | 150-151 (150) | 150 right |
| **r_c3_1** coupler east output (653.7, 247.6) | 20.01 px, **156 um**, rms 0.09 | 150.8 (150) | builder 132 and first audit 169 both off; **150 right** |
| **r_pd4_2 (567, 344)** | 20.45-20.80 px, **160-162 um**, rms 0.07-0.11 | 149.7-149.8 (150) | the 122 reading was pulled by r_in_2 5 px inside; **first audit (158) right**; 150 acceptable (apex 0.4 px) |
| r_pd4_2 (567, 293) | 128-130 um after the neighbour correction (raw 139-150, layout 163-173) | (150) | not clean (guide 3-5 px away); 150 within 1 px at the apex; keep |
| r_pd4_2 (642, 398) | 19.93 px, 156 um, rms 0.08 | 149.7 (150) | 150 right |
| r_pm_1 (746.4, 385.4) | 21.08 px, 165 um, rms 0.18 | 168.6 (169) | 169 right |
| mzi_d3 loop bottom (477.5, 446.5) | 21.43-21.93 px, **167-171 um**, rms 0.14-0.17 | 150.0 (150) | drawn 150 against the measured value (N3) |
| mzi_d3 second loop top (576.4, 366.1) | 17.95 px, 140 um, rms 0.11 | 150.1 (150) | 150 acceptable |
| mzi_d2 loop top | unstable (94-175 um, rms 0.31-0.51 px) | | not resolved; 150 stays |

Answer to the coordinator's question: for the two disputed corners the drawn 150 um is right or within 0.4 px of
the measured circle. The builder's 122 and 132 um readings were neighbour-pulled or end-biased. The first audit's 169
um at r_c3_1 is also off.

## New findings

### N1 (medium): laser 2 line row drawn 4.5-5 px north of the picture; its upper corner is resolved but drawn as an unresolved Euler corner

Locator: `config/placement.yaml routes.r_tl2`, `pts: [[619.5, "=", 150], ["=", 21.6], [746.4, "="]]`. Picture region
x 615-750, y 15-45 px.

Evidence:
- 12x enhanced crop `enh_tl2corner.png` and no-grow compare `cmp_tl2corner.png` (x 596-676, y 8-70, 8x). The outer S
  (laser 2 line, rising from the laser row y 65.6 at x 617-623) turns east in a round corner into a row just below the
  north band. The drawn row (y 21.6) sits inside the band, and the drawn corner turns about 6 px higher.
- Column profiles (`tl2row.py`) over x 654-714 px show a clear dip at y 23 px (175-212 against peaks of about 240)
  between the band and a separate line:
  - centroid y 25.7-25.8 px;
  - lower half-level edge y 28.89-29.04 px.

  So the line centre is at about y 26-26.7 px.
- West of the rise (x 600) there is no line at y 24-30 (values 45-54). The line starts at the r_tl2 corner, so it is
  r_tl2's row.
- `enh_necorner.png` (x 696-776, y 8-64, 12x): the PM line at x 746 turns west at its top into the same row at y about
  27-29 px.
- Offset: 4.5-5 px = 35-39 um, against the owner's 1 px placement target. The "two upper corners lie in the north
  waveguide bundle (not resolved, Euler)" note is wrong for the west corner, which the picture resolves.
- The reduction of r_tl2 corner 2 (150 -> 136.4 um) and the wg_r_tl2 exception exist only because of the row
  position.

Interaction with F7:
- On the picture the north-east bundle fan (lines reaching the right facet at y 26 / 29 / 33 / 37 px) meets the r_tl2
  corner region at about x 735-750, y 25-35 px.
- Whether the bundle crosses the laser 2 line there is not resolved at this resolution.
- With the row moved to y 26.5, the drawn fan (S-bends from x 726, y 15.8-18.8 to the facet) would cross the r_tl2
  corner.

Recommendation:
1. Set the r_tl2 row to y 26.4 px, tagged `[measured: column centroids 25.7-25.8 px and lower half-level edge
   28.9-29.0 px over x 654-714]`. Draw both west corners as 150 um arcs: the rise from y 65.6 to 26.4 is 39.2 px
   (306 um), room for two 150 um quarter circles. Keep the east corner at x 746.4 as measured.
2. Then remove the wg_r_tl2 exception.
3. For the north-east fan, either:
   - draw the fan's west part only to where it is clear of the line and withhold the crossing region with a specific
     reason ("fan meets the laser 2 corner at x 735-750, y 25-35 px; crossing or junction not resolved"); or
   - draw explicit crossings, but only if a fresh read of the crop shows them.

   Never let the two guides overlap.

### N2 (low): south-east edge-bundle fan starts about 50-80 px west of the drawn start; run drawn about 3.5 px south there

Locator: `placement.yaml routes.edge_s1..s4` (`[sh, 60.0, 515-518]`, `[700.0, "="]`, `[sh]`). Picture x 600-745,
y 488-519.

Evidence: column profiles (`south.py`):

| x (px) | Band top half-level (px) | Band lower edge (px) |
|---|---|---|
| 300 | 512.5 | at the photo cut |
| 600 | 511.5 | at the photo cut |
| 650 | 508.7 | 517.5 (visible: 222 -> 176 -> 116 at y 516-518) |
| 680-700 | 508 | 517 |
| 720 | 507 | 516 |
| 740 | 502 | 516 |

- So the bundle starts rising near x 620-650. At x 650-720 its centre is about 513 px. Drawn: horizontal at y 515-518
  to x 700, about 3.5 px (27 um) south there.
- The band's lower edge, which the netlist calls "cut by the photo edge", is visible from x 650.

Recommendation: start the south-east S-bends at x 630 px from the measured envelope (508.5-517.5 at x 650-700). Keep
the run rows as estimates.

### N3 (low): mzi_d3 loop bottom drawn 150 um against a measured 167-171 um circle

Locator: `placement.yaml routes.mzi_d3`, waypoint `[477.5, 446.5, 150]`.

Evidence:
- The route's own source note says "loop bottom 169 um (rms 0.18 px)".
- My calibrated fits read 167.4-171.2 um (rms 0.14-0.17 px; the same setup on the layout reads 150.0).
- D1524's F2 rule draws 150 um only where fits read 143-158 um and "the measured value otherwise", as done for r_pm_1
  (169).
- Effect at the apex: 0.9 px.

Recommendation: `[477.5, 446.5, 169]` if it fits between its neighbours; else keep 150 and say why in the note.

### N4 (low): params.md still says laser section functions are not stated, and cites p.6 for the phase modulator

Locator: `params.md` line 77 (Lasers row: "section functions not stated") and line 72 (PM electrode row: "the phase
section of the TL 2 line; [paper: p.6, Fig. 3 caption]").

Evidence: `references/fandino2016/text.md` p.6 (Fig. 3 caption, c and e) and p.7 name the phase shifting section (PS)
of TL 1, tuned 0-150 uA. That is a laser section, not the phase modulator on the TL 2 line.

Recommendation:
- Lasers row: "a phase shifting section of TL 1 is stated (p.6 Fig. 3 caption, p.7); which of the four electrodes it
  is, and the other sections' roles, are not stated" (the manifest desc already says this).
- PM row: cite p.3 / Fig. 1(b) for the phase modulator and drop the p.6 locator.

### N5 (low): stated scale range above the one-sided die bounds

Locator: `scale.yaml um_per_px_range: [7.74, 7.88]`; `chip.yaml scale_note` ("the likely range is 7.74-7.88 um/px").

Evidence: the same files give the die lines as upper bounds of 7.82 (6 mm across, at least 767 px) and 7.83 um/px
(4 mm down, at least 511 px). Values 7.83-7.88 are excluded unless the nominal 6 x 4 mm2 is larger than the die. The
method text mentions dicing tolerance, but the user-facing note does not.

Recommendation: either 7.74-7.83, or keep 7.88 and say in `scale_note` that the upper end allows a die up to about
0.8 % larger than the nominal 6 x 4 mm2.

### Observation (no finding): unlisted white patch near the Input crossing

A bright white parallelogram at about x 96-126, y 315-327 px (read on `cmp_bus.png`, 5x) sits just north of the Input
row, east of crossing x_in. It is not in params.md, the netlist or either audit. It is not connected to any guide or
lead on the picture and is likely surface debris or a reflection. If the coordinator wants every visible feature
accounted for, list it in params.md as "not a chip feature (identity not resolved)". No layout change.

## Electrical regions of the die (re-checked)

| Region | Picture | Build | Status |
|---|---|---|---|
| North pad row (16) | 16 pads, 12 px; t11, t12 no lead | drawn 12 x 12 px | correct |
| North leads to RAMZI heaters (t01-t06) | 6 leads, 27-34 um | 30 um, rounded corners, on the picture | correct |
| North leads to lasers (t07-t10, t13-t16) | down, 45 deg jog, row, corner | drawn as seen; rows within 0.3 px | correct |
| South pad row (16) | 16 pads; b10-b14 no lead | drawn 12 x 12 px | correct |
| South leads (b01-b06 bus, b07-b09 photodiodes, b15-b16 MZI heater) | 11 leads | 30 um, bus within about 1 px | correct |
| RF column (4 round pads, lines) | pads 13 px, lines 31-38 um | 13 px / 30 um, pad 3 omega bump | correct |
| MZM electrodes | west y 197-288, east 151-245 px, 25-33 um | west 197-290.6, east 150-245.6 px, 28 um | correct |
| PM electrode | y 106-198 px | 108-200.3 px, 28 um | correct |
| Laser section electrodes (2 x 4) | 4 per laser | drawn | correct |
| Strips between laser sections 3 and 4 | thin line | withheld: would join two separately padded sections; layer not resolved | acceptable |
| Blue patches at the laser east ends | blue on the guide | withheld, reason cites Fig. 1(c) | acceptable |
| West MZM arm gold segment y 151-160 px | short gold | withheld, identity not resolved | acceptable |
| Dots on lower-arm heater leads | 4 dots | withheld with positions | acceptable |
| Heaters (6 RAMZI + 1 MZI) | strips with lead pairs | drawn | correct |
| Photodiode contacts (PD 1-4) | gold contacts | drawn, each on its lead | correct |
| Substrate (n-side) return | not on the picture | withheld (p.9 non-insulating substrate) | correct |

No electrical line a human can follow on the picture is missing.

## Other checks passed

- Lanes:
  - On the 61 optical connections (vias as nodes), both lasers, the Input, both right-facet aux inputs, all three aux
    outputs, the Output, the coupler stub termination, the MZM arms, the phase modulator, the 2 x 3 MZI heater and
    all 4 photodiodes form one network.
  - No drawn optical device is outside it. The 8 edge guides are separate by design.
  - The 29 electrical connections end on 16 devices.
  - Schematic root view (`sch.png`) looked at: blocks chained, edge bundles a separate unconnected block.
- Merged core: 9 pieces, i.e. the circuit plus 8 edge guides. The edge block's WG AND the rest is empty, and their
  spacing is above 20 um (no contact).
- Hygiene:
  - chip.yaml, the manifest, report.md, golden_paths.json and the lyp have no non-ASCII, absolute paths, user names,
    decision ids, DevLog or audit references, `cmp_` ids, or agent words.
  - Withheld notes are specific (feature, px position, reason).
  - The edge-guide schematic boxes are labelled only "w" (cosmetic; their hover names are plain words).

## Recommended order

1. N1, plus the north-east part of F7 that N1 touches.
2. F14 / N4: text only.
3. N2, N3, N5 if cheap.
4. Rebuild, then rerun checks, LVS, lyp and negtests.
5. Re-render the north-east crop at 8-12x and look at it before publish.
