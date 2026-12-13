# Structure audit: chen2012a-si-8x8-switch (Chen and Chen, Opt. Express 20, 18977, 2012)

Date: 2026-12-13 (run 00:07 to 00:20). Lens: structure (skill `pic-layout-reconstruct` step j). Fresh context,
read-only: no edits to the chip, the harness, other chips, `references/` or `data/`. All outputs under
`pic_layouts/chips/chen2012a-si-8x8-switch/.scratch/audit_structure/` (logs carry their timestamp in the name).
The build was run with `--out` into the scratch folder, so `outputs/` was never written. Chip outputs and web images
were hashed before the audit (`sha256_before.txt`) and re-verified at the end: all 7 files identical (`shasum -c`: OK).

## Verdict

No high finding. Two medium: 70 one-nanometre core gaps in the crossover network, and the harness gap that hides them.
Six low. Every check class passes. The build is deterministic (byte-identical to `outputs/layout.gds`). The chip
negtests pass 12 / 12. Of the audit's own breaks, 22 are caught by their target class. The ones that pass silently
are the 2 nm seam (S2), the true-width crossing bar and the blob (S3), and the heater moved off its arm (S4).

## Results

| Item | Command / evidence | Result |
|---|---|---|
| Build determinism | `python -m pic_layouts.chips.chen2012a-si-8x8-switch.build --out .scratch/audit_structure/build_{a,b}.gds`, two concurrent runs (logs `build_{a,b}_20261213-000907.log`) | sha256 build_a = build_b = `outputs/layout.gds` (32861f25...); KLayout per-layer XOR (`xor.py`, logs `xor_a_b.log`, `xor_a_outputs.log`): 10 drawn layers, 0 polygons different, 452 texts equal, 3865 instances equal, 382 cells |
| Checks | `checks --chip <chip> build_a.gds` (log `checks_full_20261213-000932.log`, 50.6 s) | `CHECKS PASS {wg 0, optical 0, metal 0, ports 0, bends 0, conn 0, nets 0, etch 0}`. Conn: 2000 connections, 784 crossings on the built-in rule, 112 MZI and 256 tapers on `conn.kinds`. Nets: 448 connections. Metal: 226 nets, 452 labels. Bends: smallest centre-line radius 8.928 um (`wg_joint_hloop`, inside the 3 % tolerance of 9 um), largest vertex turn 0.896 deg |
| Self-test | `checks --selftest` (log `selftest_20261213-000932.log`) | `SELFTEST PASS (105 cases)` |
| LVS export | `lvs_export --chip <chip> --check` (log `lvs_check_20261213-000932.log`) | Strict, 0 findings, 0 errors; exact 3844, 0 withheld. Stated counts 112 / 224 / 2 / 8 / 8 / 256 ok. Nets: 226 expected = 226 labelled |
| lyp | `lyp --chip <chip> --check` (log `lyp_check_20261213-000932.log`) | 11 entries, 3 groups, 11 sources resolved, NET_LABEL hidden, equal to the config |
| Chip negtests | `python -m pic_layouts.chips.chen2012a-si-8x8-switch.negtests --gds build_a.gds --out .scratch/audit_structure/negtests_chip --keep` (log `negtests_chip_20261213-000932.log`) | 12 / 12 caught (a, b, c, d, e, h, i, n, p2, p4, p6, p7). Run as the module with `--out`, so `.scratch/negtests/` was not touched |
| Audit negtests | `audit_negtests.py` (logs `audit_neg_g1..g9_20261213-001242.log`, `audit_neg_q3_20261213-001412.log`, `audit_neg_q12m_*.log`; per-case logs in `negtests_audit/`) | Table below |
| Merged-core seams | `gaps.py build_a.gds netlist.yaml` (log `gaps_20261213-001300.log`), `seams.py` (log `seams_20261213-001325.log`) | Expected 3 disjoint core pieces (netlist: 2000 optical connections, 4112 device ports). Drawn: merged WG 73 polygons, grown 1 / 2 / 5 / 10 nm: 3. 84 edge pairs at exactly 1 dbu in 70 seams (S1) |
| Manifest vs GDS | `manifest_vs_gds.py` (outputs GDS and manifest) | 3865 named instance paths (3844 leaves + 21 blocks), 0 unnamed, 0 drawn twice. All 3844 `exact` components resolve to exactly one path, and every GDS leaf is listed. Categories wg 2000, crossing 784, taper 256, pad 226, trace 226, heater 224, mzi 112, coupler 16. `design.gdsFile` names `chen2012a-si-8x8-switch_layout_20261212.gds` |
| Polygons | `gaps.py` | Largest polygon 1249 vertices (`wg_joint_hloop`, WG); limit 8190. Raw shapes on every layer: 0 polygons with holes, 0 keyhole-like hulls (repeated hull point or reversed edge) |
| Layer roles | layers.yaml, checks `[etch_info]`, inline geometry probe of `mzi_1x2` | SHALLOW_ETCH and DEEP_TRENCH `role: etch`, 0 overlap with the core. Trench windows: 6 x 4 per lobe, rows at y +-9.44 and +-26.8 um. Their edges are 2.51 um inside and 4.93 um outside the arm edges (arm y 16.65-17.15 um); all 24 lie inside UNDERCUT. UNDERCUT (`role: other`, over_core "under the arms by design") covers the arms over abs(x) up to 78.3 um. HEATER, M2, CANTILEVER and DIE carry specific `over_core` reasons. VIA1 and PADOPEN are not over the core |
| Euler bends | checks `[bend_table]` / smooth; `cells/euler.py`, `cells/wg.py` | Every route corner, loop, hairpin and S-bend is a partial Euler bend with p 0.5 (Pen.euler / Pen.sbend); 121 `wg_` cells, 15939 vertices, 0 kinks; the MZI guides use the same S-bend but are outside the smooth regex (S5) |
| Zoom renders | `render --roi --no-grow` in `renders/`: `vloop_p18j.png` (x40), `hloop_p87j.png` (x40), `plain_joint_p12j.png` (x50), `sbend_in1_sb4_cell.png` (x10, cell in1), `crossing_x21_13.png` (x80), `transition_p11_ta_cell.png` (x20, cell network) | Looked at each. V-loop and H-loop: smooth Euler curls with straights between, no tangent break. Plain joint: one Euler 90 deg bend into the vertical taper. S-bends: smooth. Crossing: 6 um plus with the 2.3 um slab bands. Transition: exponential 0.5 -> 6 um core with the slab widening to 10.6 um; the outline has a width-slope break where it meets the straight ridge, which the exponential profile itself produces (not a centre-line kink). The full-die render puts the M2 bus over the S-bends and transitions, so the cell-only renders were used |
| Schematic | `schematic netlist.yaml --png schem/s.png --pane` (log `schematic_20261213-001555.log`, 12 s) | Validator: 3844 instances, 245 blocks, 0 errors and 0 warnings. 246 views (root + 245), all at or above the pane targets: smallest main 9.0 px, smallest secondary 7.2 px (`net_p42`). Looked at the root, `in1`, `net_p21` and `metal_in_1` panes: each is legible, and the crossing staircase of `net_p21` reads left to right |
| Hygiene, chip folder | grep over chip.yaml, params.md, netlist.yaml, netlist_gen.py, build.py, negtests.py, `__init__.py`, config/*.yaml, cells/*.py, blocks/*.py | No absolute paths or personal data; 0 non-ASCII characters (no emoji); no non-ISO dates (dates 2026-12-12 in chip.yaml, checks.yaml, scale.yaml, lvs.yaml). Internal-token hits: only `.scratch/negtests/` in the negtests.py docstring (code). `outputs/`, `references/`, `.scratch/` and `__pycache__/` are gitignored; no `.DS_Store` in the chip folder |
| Hygiene, generated and web files | grep over the manifest, report.md, lyp and the GDS bytes | 0 hits for local paths, user name, DevLog, decision ids, agent / wave / stream names, `cmp_`; 0 non-ASCII in the manifest. `layout.png` 1600 x 1624, PNG text chunks only `Cell1` (top cell name) and `Rect` (um box). `micrograph.jpg` 2546 x 2585, no EXIF |

### Audit negative tests (GDS copies; copies removed after the run except `neg_q7`, `neg_q7b`, `neg_q14` kept as evidence)

| Tag | Break | Result (counts) |
|---|---|---|
| q1 | OPEN: 1 um slice cut across signal line s_in5_m1_h1 (heater to pad) | metal 2 (split + spacing at the cut) |
| q1n | same, nets class only | nets 0. Each end keeps its label, so only metal sees it. Expected |
| q2 | OPEN: signal line s_in5_m1_h1 deleted | metal 4 |
| q3 | SHORT: 1 um M2 box across the gap between bus wires s_in5_m1_h1 and s_in5_m1_h2 on their 2541 um parallel run | metal 1: SHORT `metal_in/in5_m1_h1` + `metal_in/in5_m1_h2` |
| q4 | labels out3_m2_h1 and out6_m5_h2 swapped at both ends (consistent swap) | nets 2 |
| q5 / q5n | pad-end labels only of in2_m3_h1 / in2_m3_h2 swapped | metal 4 (SHORT on both islands, split) / nets 0 (expected: metal owns this) |
| q6 / q6c | pad instance names pt010 and pt011 swapped | nets 2 / metal 0 (expected: names, not metal) |
| q7 | crossing x21_13 -> bar (o1-o4, o2-o3), 6 um guides (true ridge width) | conn 0, NOT CAUGHT (S3) |
| q7s | shared crossing cell -> 6 um bar, all 784 crossings | conn 0, NOT CAUGHT (S3) |
| q7h | crossing x21_13 -> bar, 0.5 um guides | conn 1 (KIND) |
| q7b | crossing x21_13 -> filled 10.6 um square core | conn 0, NOT CAUGHT (S3) |
| q7p | crossing x21_13 -> o1-o3 pass-through only, 6 um | conn 1 |
| q8 | row segment names p11_r0 and p12_r0 swapped | conn 2 |
| q8b | crossing names x21_13 and x21_14 swapped | conn 14 |
| q9 / q9y / q9c | MZI in3_m5 shifted 0.5 um east / 0.5 um north / east (conn) | ports 6 / ports 6 / conn 2 |
| q10 | DEEP_TRENCH window (20.3 x 9.4 um) over the upper arm of the shared switch cell | etch 9 |
| q11 | one DEEP_TRENCH window deleted from the shared switch cell | all 8 classes 0. Expected: no check counts trench windows. The brief's "trench window over the core" case does not apply here, because no trench window lies over the core by design (q10 is the converse) |
| q12 / q12x | heater in3_m5_h1 shifted 0.5 um north / east | all 0; harmless (the 7 um bar still covers the 0.5 um arm) |
| q12m | heater in3_m5_h1 shifted 2.5 um north (bar y 17.5-24.5 um, arm 16.65-17.15 um: off the arm) | all 8 classes 0, NOT CAUGHT (S4) |
| q12f | heater in3_m5_h1 shifted 5 um north | metal 4 (its contacts leave the lead tips) |
| q13 / q13y / q13c | hairpin in3_lp45 shifted 2 nm east / 2 nm north / east (conn) | ports 4 / ports 4 / conn 0 |
| q14 / q14o / q14p | 2 nm gap cut at the east end of row segment p21_r0 (core shortened, port kept) | conn 0 / optical 0 / ports 0, NOT CAUGHT (S2) |

## Findings

### S1 (medium): 70 one-nanometre gaps in the network core; merged core is 73 pieces instead of 3

Evidence: `gaps.py` (log `gaps_20261213-001300.log`). The netlist graph (2000 optical connections, MZI groups o2-o3 /
o1-o4, tapers o1-o2, crossings all four) gives 3 disjoint core pieces. The drawn WG merges to 73 polygons, and to 3
after growing by 1 nm. `seams.py` (log `seams_20261213-001325.log`) finds 84 edge pairs at exactly 1 dbu (1 nm) in
70 seams. All of them are axis-aligned, none angled:
- 49 seams: first row segment `p<u><k>_r0` -> first crossing (`wg_ridge_h_299.067` ... `779.067`, 7 rows x 7)
- 7 seams: row segment -> row-end taper `p<u><k>_tb`
- 14 seams: plain joint `p<u><k>_j` -> vertical taper `p<u><k>_tc`

All checks pass on it, because the port centres are also 1 nm apart and the checks tolerate that (S2).

Root cause: `blocks/plan.py` coordinates are off the 1 nm grid. For example, `vert_x(0)` = 2444.9175 and
`row_y(1)` = 7466.20975, the scale 3.1225 um/px times image px. 2919 of 3236 device coordinates and 7680 of 8000 wire-end
coordinates are off the grid. Route cells are drawn relative to their first point and then placed, so two
independent roundings disagree. Example: `p85_r0` runs 2220.55 -> 2519.6175 (length 299.0675), its cell is
`wg_ridge_h_299.067`, and it ends at 2519.617. Crossing `x85_78` is centred at 2524.9175, placed at 2524.918, and its
west face is at 2519.618.

Fix (chip): snap every plan coordinate to the 1 nm grid at the source in `blocks/plan.py`: `X()`, `Y()`, `row_y()`,
`vert_x()` and the unit frame origins, `round(v, 3)`, or snap each `Dev.xy` and `Wire.pts` before return. Then tighten
`cells/wg.snap` (it accepts up to 2 nm today) to the grid. Rebuild and rerun
`gaps.py`: the merged WG must be 3 polygons at 0 nm grow, with 0 edge pairs under 50 nm. The GDS changes, so the
manifest, lyp and preview must be regenerated. If the 20261212 files were already uploaded, republish under a new date
or an `r2` suffix.

### S2 (medium, harness, coordinator): seam gaps under 10 nm at a port face pass every check class

Evidence: q14 / q14o / q14p. The east end of row segment p21_r0 was cut back by 2 nm, keeping its port, which leaves
a 2 nm gap to the next device. Conn, optical and ports all report 0. The 70 seams of S1 pass the same way.

Why each class misses it:
- conn (`lvs_conn.py`) probes the wire piece `EPS_UM` = 10 nm outside each device port, and mates bare ports within
  +-2 dbu.
- optical probes 10 nm inside each port face.
- ports matches port centres within 1 dbu.

A 2 nm shift of a whole instance is caught (q13, ports 4), because that moves the port as well.

This is the same harness gap as gehl2017 structure audit S1 (angled seams there; here, axis-aligned ones).

Fix: add a seam test to conn. For each drawn node (a wire-device port, or two mated device ports), the zero-grow
merged core of its members, clipped to a window of port width x 2 `EPS_UM` centred on the face, must be one polygon.
Otherwise report `conn SEAM` with the gap in nm.

Self-test first: two abutting 0.5 um straight guides joined by one connection.
- 1 nm axis-aligned gap: expect conn SEAM 1.
- 2 nm gap on a 30 deg seam: expect conn SEAM 1.
- Exact abutment or a 5 nm overlap: expect 0.

Then add q14 as a chip negtest (`conn`).

### S3 (low): crossing rule is topological; the 6 um bar is not a real defect class, but a merged blob passes

Evidence:
- q7 (one crossing, 6 um Bezier bar), q7s (all 784) and q7b (filled 10.6 um square) all pass conn 0.
- q7h (0.5 um bar), q7p (pass-through only) and the chip cases p4 / p7 (2 um bar) are caught.
- `crossing_geom.py` (log `crossing_geom_20261213-001441.log`):

| Drawn core | Core area | Uncovered straight corridors (port width) | Core outside the port-width plus | Mirror XOR |
|---|---|---|---|---|
| Crossing as built | 91.20 um2 | 0 | 0 | 0 |
| 6 um bar | 91.52 um2 | 0.909 um2 | 1.133 um2 | 3.90 um2 |
| Blob | 112.36 um2 | 0 | 21.16 um2 | 0 |

Decision: the builder's 6 um case is not a checker gap. A 6 um guide that turns 90 deg inside the 10.6 um crossing
box has a centre-line radius of about 5 um, below its own width. The drawn shape is the plus with two rounded inner
corners, within 0.3 um2 of it, and joins all four ports as one piece; reading it as a crossing is correct. A bar at
this pitch cannot be drawn as two separate 6 um guides, so the 2 um bar (p4 / p7) is the right test of the one-piece
rule. Its note should say that it tests that rule.

The real, narrower gap: the built-in rule cannot tell a crossing from any merged four-port junction (q7b).

Fix (optional, harness): add a straight-through corridor test to the built-in crossing rule. For each pair of
opposite ports (orientations 180 deg apart, collinear centres), the port-width rectangle between the two faces,
minus the device core, must have an area under a sliver bound (for example 0.05 um2).
- It flags the 6 um bar (0.909 um2), pass-throughs and turns.
- It passes plus and widened (MMI or elliptical) crossings, because those cover the corridors.
- It does not flag the blob. Flagging the blob would need a "core outside the plus" rule, and that rule would
  false-flag MMI crossings, so leave the blob.

Self-test: a toy plus crossing (6 um arms, half-size 5.3 um) gives 0. The same cell rewired as a 6 um Bezier bar gives
conn KIND 1. An MMI-style crossing (arms widening to twice the port width inside) gives 0.

### S4 (low): no check ties a heater to its arm

Evidence: q12m. Heater in3_m5_h1 moved 2.5 um north puts its bar at y 17.5-24.5 um, off the arm at y 16.65-17.15 um.
All 8 classes report 0, because the 6 um M2 landings still cover the moved contacts. Only a move large enough for
the contacts to leave the lead tips is caught (q12f, 5 um: metal 4). HEATER is declared over the core by design,
but nothing requires the overlap.

Fix (harness, optional): a required-overlap rule in checks.yaml. For example `etch.require_over: [{cells:
'^heater_tin', layer: HEATER, min_um2: <bar length x arm width x 0.9>, reason}]`: each instance's HEATER must overlap
the WG of its parent block by at least min_um2. Add a self-test (heater bar beside a guide: 1 finding) and q12m as a
chip negtest.

### S5 (low): the switch-cell guides are outside the smooth-bend check

Evidence: `config/checks.yaml` `bends.smooth.cells: '^wg_'` names 121 route cells. Cell `mzi_1x2` holds two guides
with four Euler S-bends each (`Pen.sbend`) and is not checked for kinks; the skill asks to name every waveguide
cell. With `'^(wg_|mzi_1x2)'` (config copy, log `bends_smooth_mzi_20261213-001727.log`) the check passes: 122 cells,
16679 vertices, the same extremes.

Fix: set `bends.smooth.cells: '^(wg_|mzi_1x2)'`.

### S6 (low): DevLog view count differs from the build

Evidence: DevLog-031, 2026-12-13 entry: "218 schematic views". The netlist gives 245 block views plus the root, 246
in total (schematic log; `outputs/lvs/report.md` "246 views"; manifest `schematic.views` 245 + root). All 246 meet
the pane targets.

Fix: correct the count in the DevLog.

### S7 (low): display names cite heater instance ids

Evidence: netlist and manifest component names "Top pad 1 (heater in1_m1_h1)" (112), "Right pad 1 (heater
out8_m1_h1)" (112) and "Signal line of heater in1_m1_h1 to top pad 1" (224). These are GDS instance names, not
tracking ids, so this is borderline. The heaters' own names are already plain words ("I1 unit, cell m1 heater on the
upper arm").

Fix (optional, in `netlist_gen.py`): "Top pad 1 (I1 unit, cell m1, upper-arm heater)" and "Signal line from the I1
unit, cell m1, upper-arm heater to top pad 1".

### S8 (low): chip negtests lack an open-line case and a bus short

Evidence: `negtests.py` covers a pad-to-pad M2 bridge (h), a moved label (i) and a label swap (n). It has no cut
signal line and no short between two bus wires, though both are caught (q1: metal 2; q3: metal 1, SHORT
in5_m1_h1 / in5_m1_h2).

Fix:
- Add q1 (`cut_metal` across the longest edge of `s_in5_m1_h1`, expect metal) and q3 (1 um M2 box across the 2 um gap
  of the in5_m1_h1 / in5_m1_h2 parallel run, expect metal). Both edits are in `audit_negtests.py`.
- After S2, add q14 (expect conn).
- Reword the p4 / p7 note to say that it tests the one-piece crossing rule (S3).

## Files

- Scratch: `pic_layouts/chips/chen2012a-si-8x8-switch/.scratch/audit_structure/`. Scripts: `xor.py`, `gaps.py`,
  `seams.py`, `crossing_geom.py`, `manifest_vs_gds.py`, `audit_negtests.py`, `probe.py`. Logs as cited. Also
  `build_a.gds`, the renders in `renders/`, the schematic PNGs in `schem/`, and the evidence GDS `neg_q7.gds`,
  `neg_q7b.gds`, `neg_q14.gds`.
- Removed after the run: the other negtest GDS copies, `build_b.gds` (identical to `build_a.gds`) and the config copy
  `cfg_smooth_mzi/`. All were named files created by this audit.
