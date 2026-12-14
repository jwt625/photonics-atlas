---
title: "Structure audit: fandino2016-inp-mwp-filter (Fandino et al., Nature Photonics 2016, monolithic InP microwave photonic filter)"
date: 2026-12-13
mode: read-only, fresh context, structure lens (skill pic-layout-reconstruct step j)
---

# Structure audit: fandino2016-inp-mwp-filter

Run 2026-12-13 19:57 to 20:10. Fresh context, read-only: no edits to the chip folder, the harness, other chips,
`references/` or `data/`; no git, no network, no servers. Builds, GDS copies, config copies, scripts and logs are in
the session scratch folder `fandino_struct/` (not committed; logs carry their timestamp in the name). The build ran
with `--out` into scratch, negtests with `--out` into scratch, the netlist generator with its `CHIP` pointed at a
scratch copy of the chip config, so `outputs/`, `netlist.yaml` and `.scratch/` of the chip were never written. The
chip folder and the web files were hashed before and after (213 files, `sha256_before.txt` = `sha256_after.txt`).

## Verdict

No high finding. One medium: the delay arm of the 2 x 3 MZI has a 1 nm slit across the full guide width at both faces
of crossing x1. Every check class passes it. Four low findings. Seven harness gaps: three repeat the ikeda2020
audit's H1-H3, and one of those (heater checks) is worse on this chip because nothing about the heater is checked.

The builder's claims hold, with one correction:
- The build is deterministic and byte-identical to `outputs/layout.gds`.
- Checks pass in all 8 classes. Self-test 109. LVS strict 0 errors (170 exact, 15 withheld). Negtests 12 / 12.
- 134 cells, 185 instances, 90 connections (61 optical, 29 electrical), 29 nets, 8 crossings, 36 pads (16 + 16 DC, 4
  RF). `netlist.yaml` is byte-equal to the `netlist_gen.py` output.
- Correction: the GDS holds 7 split route cells, not 5 (S5).

## Results

| Item | Command / evidence | Result |
|---|---|---|
| Build determinism | `python -m pic_layouts.chips.fandino2016-inp-mwp-filter.build --out build_{a,b}.gds` (b with `--report-radii`), two concurrent runs (logs `build_{a,b}_20261213-195814.log`, 2.5 s each) | sha256 build_a = build_b = `outputs/layout.gds` (e0f22215...). KLayout per-layer XOR (`xor.py`, logs `xor_a_b_20261213-195909.log`, `xor_a_outputs_20261213-195909.log`): 7 layers, 0 polygons different, 29 texts equal, 134 cells each |
| Checks | `checks --chip <chip> build_a.gds` (log `checks_full_20261213-195835.log`, 1.8 s) | `CHECKS PASS {wg 0, optical 0, metal 0, ports 0, bends 0, conn 0, nets 0, etch 0}`. Conn: 61 connections, 59 wire pieces, crossing rule on 8. Nets: 29 / 29 on labelled metal. Metal: 36 islands, 29 labels, 7 pads without a lead (wirebond class); `skipped: no VIA1 layer, no M2 layer (HEATER contact check)`. Smooth: 60 cells (`^wg_`), 35401 vertices, largest vertex turn 0.388 deg, smallest radius 43.68 um (wg_r_ai2_3, inside its 40 um floor) |
| Self-test | `checks --selftest` (log `selftest_20261213-195814.log`, 3.8 s) | `SELFTEST PASS (109 cases)` |
| LVS export | `lvs_export --chip <chip> --check` (log `lvs_check_20261213-195835.log`, 0.4 s) | Strict, 0 findings, 0 errors; exact 170, none 15 (all withheld). Stated counts 2 / 4 / 4 / 6 / 2 / 2 / 3 ok. Nets 29 = 29 |
| lyp | `lyp --chip <chip> --check` (log `lyp_check_20261213-195835.log`, 0.2 s) | 7 layers in 4 groups, 7 sources resolved, NET_LABEL hidden, equal to the config |
| Chip negtests | `python -m pic_layouts.chips.fandino2016-inp-mwp-filter.negtests --gds build_a.gds --out negtests_chip` (log `negtests_chip_20261213-195835.log`, 15.2 s) | 12 / 12 caught (a-l) |
| Audit negtests | `scripts/audit_neg.py` on build_a copies, all 8 classes per case, 1.5-1.7 s each (logs `audit_neg_20261213-200350.log`, `audit_neg_r1_t1b_20261213-200459.log`, `audit_neg_t1cd_20261213-200520.log`) | Table below |
| Merged core | `scripts/core.py`, `scripts/notches.py` (logs `core_20261213-195909.log`, `notches_20261213-195946.log`) | Raw WG 105 polygons; merged **1 piece** at 0, 1, 2, 5, 10 and 50 nm grow (both lasers, the Input and the two right-facet guides join through the couplers and crossings). `isolated_check` < 10 nm: 0. `notch_check` < 10 nm: 20 edge pairs: 2 of 1.0 nm with 1.5 um edges at crossing x1 (S1); 2 of 0 nm at the x1 arm junction (same cause); 16 of 0 nm at the 8 racetrack-to-ring-coupler seams (S4) |
| Seams | `scripts/seams.py` (log `seams_20261213-200038.log`): at each of 120 route ends, the uncovered core in a (port width - 20 nm) x 10 nm window across the face; end-chord heading vs the mated port axis | Window gaps: mzi_d2.o2 and mzi_d3.o1 at x1 1480 nm2 each (1.48 um x 1 nm, a full slit); 8 racetrack ends 740 nm2 (a 2 nm wedge); 8 facet / stub ends open by design. End-chord heading vs port axis: 0 above 0.01 deg. 4 route ends off the 1 nm grid, all at x1 (rotated 55 deg). Instance displacements: 0 off the grid. Non-Manhattan instances: only `/mzi23/x1` (55 deg) |
| End faces | `scripts/faces.py` (log `faces_20261213-200133.log`) | 14 of 120 route end faces tilted above 0.01 deg against the port axis: the 8 racetrack ends at the ring couplers, 0.153 deg each (S4); 5 angled facet ends 0.008-0.037 deg and 2 ends at the x1 angled arm 0.014 deg (grid rounding) |
| Split long routes | `scripts/split.py` (log `split_20261213-200149.log`) | 7 cells split into 2 abutting pieces of at most 3000 vertices: wg_r_in_2, wg_r_c3_2, wg_r_pd4_2, wg_mzi_d3, wg_r_ao1, wg_r_ao2, wg_r_ai2_3. Each merges to 1 piece; the pieces share one exact cut edge; 0 notches under 10 nm; no tangent break (one mitred centre line, normals computed once). Merged sizes 2896-5178 vertices |
| GDSII limits | `core.py` | Largest polygon 3000 vertices (WG), 96 (M3 / PADOPEN round pads); limit 8190. No polygon with holes, no repeated hull points on any layer |
| Euler bends | `cells/euler.py`, `cells/wg.py`, `blocks/plan.py`; grep | Every route corner is a partial Euler bend (p 0.5, `euler.smooth`). Lateral offsets are one curvature-continuous S-bend (`euler.sbend`). The racetrack turns are circular (p 0), as measured and tagged in `cells.yaml ring_corner`. No `gf.path.arc`. 33 cells had corners reduced by `fit_corners` to fit between waypoints (`--report-radii`), all 33 under a `bends.exceptions` floor |
| Smooth coverage | WG cells in the GDS vs `bends.smooth.cells` | `^wg_` covers all 60 route cells. Device cells (MMIs, ring couplers, heaters, phase sections, lasers, photodiodes, crossings) are straight: no bend to check |
| Bend exceptions | `checks.yaml bends.exceptions`; checks bend table | 5 cell-only regexes, each anchored on exact cell names, 33 placements, each cell matched once (use counts 3 / 4 / 2 / 6 / 18); no path filter needed (one cell per route). Floors 40 / 45 / 50 / 70 / 100 um are per group (S3) |
| Manifest vs GDS | `scripts/manifest_vs_gds.py` (log `manifest_vs_gds_20261213-195909.log`) | 181 named instance paths (170 leaves + 11 blocks), 0 unnamed, 0 drawn twice. Every `exact` component resolves to one path, every GDS leaf is listed, no withheld id in the GDS. Netlist ids = manifest ids (185). Withheld 15, each with a specific reason: io 7, mark 6, term 1, pad 1 (substrate return). `design.gdsFile` = `fandino2016-inp-mwp-filter_layout_20261213.gds` |
| Delay-loop workaround | `scripts/walk.py`; manifest | `mzi_d2` is listed as a 2-port device (category wg) with connections x1.o2 -> mzi_d2.o2 and mzi_d2.o1 -> x1.o3. With the crossing passing o1-o3 / o2-o4, the delay arm walks mzi_mmi2.o2 -> x1.o4 -> x1.o2 -> loop -> x1.o3 -> x1.o1 -> mzi_mmi3.o4. Both lasers reach all 4 photodiodes, the MZM, the PM, the 2 x 3 MZI and its heater; 0 drawn optical devices unreached. Deleting or cutting the loop is caught (d1, d2) |
| Generator | `netlist_gen.main()` with `CHIP` pointed at a scratch copy of config + yaml (log `netlist_gen_20261213-200555.log`) | Output byte-equal to the committed `netlist.yaml` (sha256 23cefd51...); 185 instances, 60 waveguides, 29 leads |
| Heater geometry | inline KLayout probe | 7 HEATER strips (6 RAMZI + 1 MZI), each on its own waveguide piece (305-328 um2 over the core), each with 2 separate M3 contacts (24 um2 overlap each, 203-219 um apart). Drawn correctly; nothing checks it (S2, H3) |
| Metal spacing | inline KLayout `space_check` | Smallest island-to-island spacing 15.6 um (laser 1 leads), against `min_spacing_um` 5.0 |
| Hygiene, chip folder | grep over the 25 committed text files (chip.yaml, params.md, netlist.yaml, `*.py`, config/*.yaml) | No absolute paths, user names or personal data; no emoji, no non-ASCII. No decision ids, DevLog references, agent or wave names (the only hit is the class name `_Builder` in plan.py). `[atlas: cmp_...]` provenance tags in params.md and in 4 `source` fields of netlist.yaml / netlist_gen.py; none reach the manifest, report.md, golden_paths.json, the lyp or the GDS (0 hits). `outputs/`, `references/`, `.scratch/` and `__pycache__/` are gitignored |
| Hygiene, generated and web files | manifest, report.md, golden_paths.json, lyp, GDS strings; PNG / JPEG metadata | 0 hits for local paths, user name, DevLog, `cmp_`. `layout.png` 1600 x 1085, text chunks only `Cell1` (top cell) and `Rect` (um box). `micrograph.jpg` 780 x 520, JFIF only, no EXIF |

### Audit negative tests (GDS copies in `negtests_audit/`, all 8 classes per case)

| Tag | Break | Result (non-zero classes) |
|---|---|---|
| v1 | "break a via" (the chip has no via layer: M3 lies directly on the heater): lead tr_t01 opened 3-13 um above heater rz_h_ul contact e1 | metal 1, nets 1 |
| v2 | HEATER strip of rz_h_ul deleted (contacts, leads, waveguide kept) | all 0, NOT CAUGHT (H3) |
| v3 | HEATER strip of rz_h_ul moved 20 um north (off the arm and off both contacts) | all 0, NOT CAUGHT (H3) |
| h3 | HEATER strip of rz_h_ul moved 5 um north (still between the contacts, off the 1.5 um arm) | all 0, NOT CAUGHT (H3) |
| h1 | heater instance rz_h_ul deleted | ports 2, conn 1 |
| h2 | heater instance rz_h_ul moved 2 um north (its waveguide piece moves with it) | ports 4, conn 2 |
| l1 | labels tl1_e1 and pd1_e1 swapped (laser and photodiode leads) | nets 2 |
| l2 | label pd4_e1 (RF line 1) deleted | metal 2, nets 1 |
| p1 | photodiode pd1 shifted 0.2 um east | wg 1, ports 2 |
| p2 | 3 x 3 MMI mzi_mmi3 shifted 2 nm east | all 0, NOT CAUGHT (H1) |
| p3 | ring coupler rz_c_ul shifted 1 nm north | all 0, NOT CAUGHT (H1) |
| r1 | RF line tr_rf1 cut at x 5915-5925 um, under the RF pad 1 disc (control: the pad metal bridges it) | all 0, expected |
| r1b | RF line tr_rf1 cut between RF pad 1 and PD 4 (x 5888-5896 um) | metal 1, nets 1 |
| r2 | RF line tr_rf3 cut 10 um from the MZM arm 2 electrode | metal 1, nets 1 |
| m1 | M3 strap between the parallel leads tr_b05 and tr_b06 (both ends of heater rz_h_lr) | metal 2 (SHORT) |
| m2 | M3 strap between laser 1 leads tr_t07 and tr_t08 | metal 2 (SHORT) |
| s1 | 1 nm cut across route r_mo1_2 at its seam to crossing x_c682.o2, port kept | all 0, NOT CAUGHT (H1) |
| s2 | 1 nm gap at the split seam of wg_r_in_2 (second piece moved 1 dbu east) | optical 1, conn 1 |
| s3 | 1 nm slanted cut across wg_r_pd4_2 at its split seam | optical 1, bends 2, conn 1 |
| s4 | control: 1 um cut at the same place | optical 1, conn 1 |
| t1 | straight route r_mo2_2 redrawn as a 2 deg arc between the same ports (end faces normal to the arc) | wg 2 (overlap 0.010 um2 with both crossings), incidental |
| t1c | the same with a 1 deg arc | wg 2 (overlap 0.005 um2), incidental |
| t1d | the same with a 0.5 deg arc | all 0, NOT CAUGHT (H2) |
| t1b | 2 deg arc, end faces clipped flat on the port planes | bends 1 ("not one open waveguide, 0 end caps found"), incidental |
| n1 | route names r_ao1 and r_ao3 swapped | conn 2 |
| n2 | photodiode names pd1 and pd3 swapped | conn 4, nets 2 |
| d1 | delay loop mzi_d2 deleted | ports 2, conn 1 |
| d2 | delay loop mzi_d2: 1 um cut at the top of the loop | optical 1 |
| e1 | METAL_MARK box over route r_mo2_2 | etch 1 |

Which class catches what:

| Break | Caught by |
|---|---|
| Lead lifted off a heater contact; RF line cut | metal, nets |
| Label swap | nets |
| Label deleted | metal, nets |
| Port shift of 0.2 um | ports, wg |
| Shift of 1-2 nm | nothing (H1) |
| Short between two leads | metal |
| Heater instance deleted or moved | ports, conn (its waveguide piece goes with it) |
| HEATER strip deleted or moved off its arm | nothing (H3) |
| 1 nm gap at a seam between two cells | nothing (H1) |
| 1 nm gap at a split seam inside one route cell | optical (two-port one-piece rule), conn |
| Seam tangent break of 0.5 deg | nothing |
| Seam tangent break of 1-2 deg | only incidentally: WG overlap, or the smooth tracer's end-cap search (H2) |
| Route-name and device-name swaps | conn |
| Delay-loop deletion or cut | ports, optical |
| Marking over the core | etch |

## Findings

### S1 (medium): 1 nm slits across the delay arm at both faces of crossing x1; every class passes

Evidence: crossing `x1` (2 x 3 MZI delay arm crossing its own loop) is the only non-Manhattan instance in the GDS. It is
`crossing_A20_A35` placed with a 55 deg instance rotation: `plan.device` builds arm B at 35 deg in the cell, then
rotates the reference. Its four port centres come off the 1 nm grid:
- o2 (3729.27508, 767.57053)
- o4 (3729.27492, 747.56947)
- o1 and o3 likewise

The routes mzi_d1, mzi_d2 and mzi_d3 start and end exactly on those float points, then round to the grid in their own
cells. The crossing's arm vertices round separately after the 55 deg rotation. Result:
- At the vertical arm's two faces (y 747.57 and 767.57 um), a 1.0 nm gap runs across the whole 1.5 um width:
  `notch_check` gives 1.0 nm with 1.5 um edges. The seam probe finds 1480 nm2 uncovered in the face window, i.e.
  1.48 um x 1 nm.
- The angled arm (o1 / o3) overlaps instead of gapping.

All 8 classes pass:
- Ports mate within 2 nm.
- conn mates bare ports within +-2 dbu.
- The merged core stays 1 piece, because the MZI loop and the crossings join the two sides elsewhere.

This is the skill pitfall "placement coordinates off the 1 nm grid leave 1-2 nm core gaps at seams that every check
class passes". Here a non-orthogonal instance rotation is the source, not an unsnapped anchor. Optically 1 nm is
negligible, but the drawn delay arm is two open seams. Any flat DRC / connectivity tool outside this harness reads it
as an open guide.

Fix (chip):
1. Draw x1 in chip axes with no instance rotation. `devices.crossing` takes the two absolute arm angles (55 and
   90 deg). Compute the four port points in chip um, snap each to 1 nm (`plan._snap`), and build each arm polygon
   from its two snapped end points. The `crossing` branch of `plan.device` then places it with rot 0, and the routes
   meet faces on exact grid points.
2. Add a guard at the end of `build.py` until the harness seam test (H1) exists: merge WG, run `notch_check` and
   `isolated_check` at 10 nm, and raise on any edge pair whose edges are both at least 1 um long. The 16 zero-distance
   wedge pairs of S4 have 0.75 um edges, and S4 removes them anyway.
3. Rebuild. Expect `scripts/notches.py` to give 0 pairs at x1 and `scripts/seams.py` 0 uncovered at mzi_d2.o2 /
   mzi_d3.o1. Then rerun checks, LVS export and lyp.

The layout changes, so the published files need a new name if the 20261213 set is already on Hugging Face.

### S2 (low): no heater check runs on this chip; `heater_contact_cluster_um` is inert

Evidence:
- The HEATER contact check needs VIA1 and M2. This chip has one conductor (M3 lies directly on the heater, no via
  layer), so checks print `skipped: no VIA1 layer, no M2 layer (HEATER contact check)`.
- `metal.heater_contact_cluster_um: 2.0  # [assumed]` only triggers that note. Its value is never used.
- Deleting the HEATER strip of rz_h_ul (v2), moving it 20 um off the arm and off both contacts (v3), or moving it 5 um
  off the arm (h3) passes all classes.
- `negtests.py` has no heater case beyond the pad bridge (b).
- The drawn heaters are correct: 7 strips, each on its waveguide piece and each with 2 separate M3 contacts 203-219 um
  apart. The brief's cluster-vs-via-spacing question does not arise: there are no vias, and the two contacts of a
  heater are separate M3 / HEATER overlaps far apart.

Fix (chip):
1. Replace the `[assumed]` comment with the fact: "no VIA1 / M2 on this chip (M3 on HEATER); the HEATER contact check
   is skipped".
2. Once the harness checks one-metal heaters (H3), set it up for this chip and add negtest cases: the HEATER strip of
   rz_h_ul deleted, and moved 5 um off its arm.

### S3 (low): bend exception floors are per group, far below several cells' drawn minima; corner reductions are silent

Evidence: the 33 exceptions are scoped tightly. There are 5 cell-only regexes, each anchored on exact cell names, and
each cell is matched once. The floors are per group, though:

| Group floor | Cells | Smallest drawn minimum radius in the group (cell) | Largest (cell) |
|---|---|---|---|
| 40 um | 3 | 43.7 (wg_r_ai2_3) | 60.4 (wg_mzi_lo1) |
| 45 um | 4 | 47.4 (wg_r_mo2_6) | 56.0 (wg_mzi_p3) |
| 50 um | 2 | 51.4 (wg_r_c3_1) | 53.7 (wg_c3_stub) |
| 70 um | 6 | 74.3 (wg_rz_arm_l4) | 125.1 (wg_rz_arm_u1) |
| 100 um | 18 | 100.1 (wg_mzi_d3) | 137.8 (wg_mzm_a1_in) |

So a regression in, say, wg_rz_arm_u1 or wg_mzm_a1_in down to 70 / 100 um passes the radius check, including the
smooth check's floor. The drawn radii are not measurements. `wg.fit_corners` shrinks any corner that does not fit
between its waypoints in 2 % steps, and reports it only with `build --report-radii`. A new waypoint that squeezes a
corner in an excepted cell therefore lowers its radius with no message.

The coordinator's ruling for the fix pass is circular 150 um arcs where the picture fixes the corners. That removes
the 18-cell group: its own reason says the picture's corners fit 144-152 um circles, and the Euler footprint forced
106 um.

Fix (chip, fix pass):
1. After the circular-arc change, list each remaining under-floor cell on its own, with floor = its drawn minimum
   x 0.98 (or the measured value with its tag).
2. Make `build.py` print the `--report-radii` lines on every build (into the run log).
3. Raise when a corner is reduced in a cell that has no exception, or below its listed floor.

### S4 (low): racetrack ends meet the ring couplers with a 0.153 deg end-face tilt (2 nm wedges); the circular-arc fix pass will spread it

Evidence: the 8 racetrack halves (`plan.ring`) use an arc radius `D2 * (1 - 1e-6)`. That leaves a 0.25 nm straight
stub after the last arc chord, and the arc's last chord is tilted by half a sampling step (0.174 deg). KLayout's
`DPath` mitres the chord against the stub. The mitre offset (0.75 um x tan 0.087 deg = 1.1 nm) is longer than the
stub, so the end face follows the chord.

Measured:
- Faces at 0.153 deg to the port axis (for example (1185.165, 2384.205) to (1185.169, 2382.705) against the coupler
  face at x 1185.167).
- A 2 nm open wedge at one corner and a 2 nm overlap at the other, at all 8 seams.
- 16 zero-distance `notch_check` pairs, and 740 nm2 uncovered in each face window.

This is below the 0.42 deg tangent limit, so it is not a defect by the checks' own standard. A standalone `DPath`
test reproduces it: with a 0.25 nm stub the face tilts 0.174 deg, with a 10 nm stub it tilts 0.000 deg.

The fix pass will turn route corners into circular arcs. Any route whose arc ends at a port with no straight after it
will then get the same tilt.

Fix (chip): build the end faces from the port axis. Either keep an end stub of at least 10 nm (`R = D2 - 0.01` in
`plan.ring`; in general, drop the `1e-6` slack), or set the first and last normals in `wg.route` from the port
orientation, as `_strips` already does with explicit normals. Check with `scripts/faces.py`: 0 ends above 0.01 deg
apart from grid rounding.

### S5 (low): split-route record and docstring

Evidence:
- The GDS holds 7 split route cells: wg_r_in_2, wg_r_c3_2, wg_r_pd4_2, wg_mzi_d3, wg_r_ao1, wg_r_ao2, wg_r_ai2_3.
  The stated count is 5.
- The `wg._strips` docstring says the split keeps records "under the 32 kB record limit (about 4000 vertices)". A
  GDSII record holds up to 65535 bytes, i.e. 8190 points (the harness limit).
- The largest merged route has 5178 vertices, so the split is not required. It is harmless: one exact shared cut edge,
  and both s2 and s3 are caught inside a cell.

Fix (chip): correct the docstring to "8190-point GDSII boundary limit; CHUNK 1500 keeps a wide margin", and record 7 in
the DevLog.

## Harness gaps (coordinator)

### H1 (medium, repeats ikeda2020 H1; chen2012a S2, gehl2017 S1): seam gaps and shifts of 1-2 nm between cells pass every class

Evidence: s1 (1 nm cut at a route / crossing seam), p2 (MMI shifted 2 nm) and p3 (ring coupler shifted 1 nm) all pass.
So does the real defect S1. New on this chip:
- The merged core is one piece: both lasers, the Input and the auxiliary inputs join through the 3 dB coupler and the
  crossings. The skill's "merge the whole core layer to count pieces" therefore sees nothing on this chip.
- Gaps inside one cell are caught: the two-port one-piece rule catches a 1 nm split-seam gap (s2, s3). The blind spot
  is the seam between two cells.

Fix: the seam test proposed in the chen2012a and ikeda2020 audits.
- `conn SEAM`: the zero-grow merged core inside a (port width x 2 EPS) window at each node must cover the window's
  width.
- Port mate tolerance of 1 dbu.
- Skill pitfall: "run `notch_check` and `isolated_check` under 10 nm on the merged core; the piece count is blind when
  the circuit is one network".
- Self-test: a 1 nm gap at a seam inside a closed loop (piece count unchanged): expect conn SEAM 1.

### H2 (medium, repeats ikeda2020 H2): a tangent break at a seam is caught only incidentally

Evidence:
- A 0.5 deg seam break (t1d) passes.
- 1-2 deg breaks are caught only because the tilted end face overlaps the sibling crossing (t1, t1c: WG overlap
  0.005-0.010 um2), or because the smooth tracer cannot find end caps on faces clipped flat (t1b). A break against a
  non-sibling, or with a face drawn on the port plane and the caps found, would pass.

Fix: as in the ikeda2020 audit. Compare the core centre-line direction over the first 1-2 um inside each face with the
port axis at every mated pair, and report `bends SEAM_KINK` above the per-vertex limit. Self-test: a 0.5 deg arc
between two straight cells.

### H3 (medium, repeats and extends ikeda2020 H3 / H4): one-metal chips get no heater check at all

Evidence:
- The HEATER contact check runs only when VIA1 and M2 exist. Chips with the heater contacted directly by their
  conductor (here M3) skip it.
- With no placement check either, a deleted HEATER strip (v2) or one moved off its arm (v3, h3) passes all classes.
  On ikeda2020 a moved heater still had to keep its vias; here even deleting the resistor passes.

Fix:
1. Count contacts as the separate pieces of (HEATER and a conductor) when the stack has no via between them, or of
   (HEATER and M2) carrying VIA1 otherwise; need 2 per HEATER polygon. This also removes the cluster distance (ikeda
   H4).
2. Require every instance of a heater kind (`metal.heater_cells` regex, or netlist category heater) to carry HEATER
   over the optical core for at least `metal.heater_on_core_min_um`.

Self-test:
- Strip deleted under two contacts: expect HEATER missing 1.
- Strip 5 um off its guide: expect HEATER placement 1.
- One contact removed on a one-metal stack: expect HEATER contact 1.

### H4 (low, new): the schematic drops a self-loop segment that carries a via

Evidence: the builder's harness request. `schematic._Hier.segments` drops a segment whose two ends are the same
instance even when it has a via, so x1.o3 -> x1.o2 via mzi_d2 failed `lvs_export`.

The workaround (`netlist_gen.LOOPS`) lists the loop as a 2-port device of category wg:
- It keeps the chain connected (walk above), and deletions and cuts are caught (d1, d2).
- The cost: conn treats the loop as a device of kind wg/box with one member, a vacuous kind comparison, and the "via
  lies on its connection" test does not apply to it.

Fix: keep such a segment and draw it as a loop, then remove `LOOPS` from the generator. Self-test: a crossing whose
o3 -> o2 connection has a via exports with 0 errors.

### H5 (low, new): non-Manhattan instance rotations and off-grid port centres are not reported

Evidence: S1. The only 55 deg instance put all four of its ports off the 1 nm grid. No class reports either fact.

Fix: in `ports`, report optical port centres off the dbu grid. In info, list instances whose rotation is not a
multiple of 90 deg, because KLayout rounds their vertices when flattening and seams then miss by a dbu. Self-test: a
crossing at 55 deg mated to two routes: expect 1 off-grid port finding.

### H6 (low, repeats ikeda2020 H5, not exercised here)

The per-instance cell swap was not tested on this chip: its heaters, phase sections and lasers have unique cells, so a
swap moves ports and is caught by `ports`. The gap remains for chips with parameter-only differences.

### H7 (low, new): the brief's "break a via" has no target on via-less chips

Evidence: v1. The nearest analogue, a lead lifted off a heater contact, is caught by metal and nets.

Fix (skill step j): on a chip without via layers, name the analogue: open a lead at a device contact.

## Not findings (checked)

- `[atlas: cmp_...]` tags in netlist.yaml block / instance `source` fields: provenance (CONVENTIONS allows atlas tags
  in netlist.yaml). The export does not carry `source` into the manifest; 0 hits in every generated and web file.
- `width_check` at 1.49 um reports 13 zero-distance pairs: corners just under 90 deg at the angled facet ends (grid
  rounding, 0.008-0.037 deg) and at the 8 racetrack seams (S4). No guide is narrower than 1.5 um.
- 7 DC pads without a lead are wirebond terminals, not floating metal (the picture shows no lead).
- r1: a cut under the RF pad disc is bridged by the pad's own metal, so all 0 is correct. The same line cut outside the
  pad is caught (r1b).
