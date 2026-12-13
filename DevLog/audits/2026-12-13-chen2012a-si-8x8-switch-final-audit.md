# Final re-audit: chen2012a-si-8x8-switch (2026-12-13)

Fresh-context, read-only re-audit before public release of `pic_layouts/chips/chen2012a-si-8x8-switch/` (Chen and
Chen, Opt. Express 20(17), 18977 (2012)), after the fix pass recorded in DevLog-031 ("chen2012a fix pass done").
GDS audited: `outputs/layout.gds` (2026-12-13 00:55, sha256 0a9ceb81...). All audit files are in
`pic_layouts/chips/chen2012a-si-8x8-switch/.scratch/audit_final/` (below: `AF/`). Px are Fig. 2(a) image px
(3.1225 um/px) unless a close-up is named.

## Verdict

**Publish.** No high and no medium finding. Every fix claimed (F1-F14, S1, S5, S7, S8) is present in the GDS and
matches the picture at the scales checked. The wider leads introduce no short, split or spacing violation. Checks,
strict LVS, lyp, negative tests and the build reproduce. Three low findings (R1-R3) are text or schematic polish; none
changes the GDS geometry and none needs to block tonight's release. R1 and R2 touch only params.md and a config
comment, so they can go in before staging without changing the published files. R3 changes the manifest, so it is
either done before staging or left for a later release.

## Reruns

| Item | Command / evidence | Result |
|---|---|---|
| Outputs untouched | `AF/sha256_before.txt`, `shasum -c` at the end | all 6 files OK |
| Build determinism | `python -m pic_layouts.chips.chen2012a-si-8x8-switch.build --out AF/build_a.gds` (log `AF/build_a_20261213-012857.log`) | sha256 equal to `outputs/layout.gds`; 385 cells; joints plain 52, loop above the row 5, loop past the vertical 7; crossings per path 0-49 |
| Checks | `checks --chip <chip> outputs/layout.gds` (`AF/checks_20261213-012200.log`) | `CHECKS PASS` all 8 classes 0; conn 2000 connections, 784 crossings, 112 MZI, 256 tapers; nets 448; smooth 123 cells on `^(wg_|mzi_1x2)`, smallest radius 8.949 um |
| LVS | `lvs_export --chip <chip> --check` (`AF/lvs_check_20261213-012210.log`) | strict, 0 findings, 0 errors, exact 3844, 0 withheld; stated counts 112 / 224 / 2 / 8 / 8 / 256 ok; nets 226 = 226 |
| lyp | `lyp --chip <chip> --check` (`AF/lyp_check_20261213-012210.log`) | 11 layers, 3 groups, equal to the config, NET_LABEL hidden |
| Negative tests | `python -m ...negtests --gds AF/build_a.gds --out AF/negtests` (`AF/negtests_20261213-012903.log`) | 14 / 14 caught, including the new bus cut (o, metal 2) and bus short (s, metal 1) |
| Schematic | `schematic netlist.yaml --png AF/sch/s.png --pane` (`AF/schematic_20261213-012948.log`) | 358 views (root + 357), 0 errors; root pane 9.02 / 7.22 px, `in1` 9.11 / 7.28 px |
| chip.yaml | `scripts/build_pic_layouts.py --check` | 9 chips valid |
| Core merge | `AF/merge_core.py` (`AF/merge_core_20261213-012235.log`) | WG 3280 shapes merge to **3 polygons with no grow**; WG space, notch and width under 50 nm: 0; SHALLOW_ETCH over WG: 0 um2 |
| Metal merge | same | M2 900 shapes merge to 226 islands = 226 nets (224 signal + 2 ground): no short joins two nets, no net is split |

## Fix verification

| Fix | Verified on the current GDS | Evidence |
|---|---|---|
| F1 pad leads 28 um, bus pitch 3.85 um | Pad leads 28.0 um and centred on their pads (pr003 lead y 7130.31-7158.31, pad centre 7144.31). Bus gaps 1.85 um everywhere (331 edge pairs). The lead bars sit on the picture's bright bars on the top rows and on both right columns. My own top-bus fit, using picture north and south edges at 6 gap columns (south 259-264 px vs drawn 262), gives a 3.93 um pitch plus a constant 6.6 px excess, which agrees with params.md (3.74-3.92 um, 7.4-7.6 px). Right wedge, unsaturated rows y 567-1047: the excess is 7.4-8.7 px, and the picture's west edge is 3-7 px east of the drawn 2305 px. This agrees with the "Bundle edges" residual in params.md. Saturated rows read 10-14 px (bloom). | `AF/r2_topright_pads_4x.png`, `AF/r2b_topright_pads_4x_roi.png`, `AF/r3_right_pads_upper_4x.png`, `AF/r3b_right_pads_mid_4x.png`, `AF/wedge_edge_20261213-012557.log` |
| F2 heater leads 5.5 um | 224 lead pieces 5.5 um wide (112 in each ground block), e.g. s_out8_m1_h1 x 2416.97-2422.47 um | `inst_probe.py` and the width histogram |
| F3 Fig. 2(c) vs output cell | Rendered against a different output cell from the fix pass's (out2_m6, turned +90 deg) at 0.4722 um/px. Picture vs layout, in 2c px: lobes x 213-540 vs 210-540; leads y 65 / 160 vs 63 / 160; ground line x 768-786 vs 763-783; contact dots x 195 / 555 vs 195 / 553; 6 x 4 trench windows | `AF/cu_2c_out2_m6.png` |
| F4 I6 / I7-O8 plain | Corners on the 2d render at (179, 118), (157, 292), (132, 468) 2d px vs picture (180, 120), (157, 295), (135, 468), with no loop above. The three I8 loops at (322, 450), (492, 425), (672, 405) vs (322, 455), (495, 435), (670, 413) | `AF/cu_2d_p88.png` |
| F5 25 um transitions | Row start (ta) and vertical end (td): 25 um, 64 each. Joints: tb 137 / 116 / 104 um (52 / 5 / 7), tc 137 / 104 / 116 / 25 um (50 / 5 / 7 / 2). The ridge starts at 2b x about 925 px on both picture and layout | `AF/cu_2b_in8.png`, transition table |
| F6 concave profile | L = 200 um, recorded as poorly constrained in params.md. The 2f taper outline matches by eye | `AF/cu_2f_p48.png` |
| F7 film withheld | Specific "Not drawn" entry with the 2a extents of both arrays and the reason | params.md |
| F8 ground routes | Input route 25.0 um (plus an 18.6 um corner piece); output route two 25.0 um pieces. Southern band drawn x 2411-2440 px vs picture 2412-2432 / 2444 (was 5 px west) | `AF/r5_topleft_ground_4x.png`, `AF/r6_bottomright_ground_4x.png` |
| F9 bottom bus | North edge at about 2020 px on the layout vs about 2017 px on the picture. The south edge sits 6-7 px north of the picture's (the disclosed bundle residual) | `AF/r4_bottom_bus_4x.png` |
| F10 | The rotation-vs-mirror reason is now the symmetry argument | params.md "Output units" |
| F12 loop shape | Joint I4-O8 at the scale of 2f: the loop, the S-curve and the taper overlay the picture closely. The vertical east of the joint sits at 559 vs 555 2f px. Joint I1-O8 has no such neighbour, so 2f shows one of I2-I5 to O8 | `AF/cu_2f_p48.png`, `AF/cu_2f_p18.png` |
| F13 / S7 names | "I1 unit, switch cell 1 (stage 3)", "I1 unit, loop from switch cell 4 to switch cell 3", "Top pad 1: I1 unit, switch cell 1 (stage 3), upper-arm heater", "Signal line, top pad 1 to the I1 unit, ..." | manifest name patterns |
| F14 heaters with their cells | Each cell is its own block ("switch cell 4 (stage 1) and its two heaters") with SW and both H in one view (see R3) | `AF/sch/s.in1.pane.png`, `AF/sch/s.in1_cell4.pane.png` |
| S1 grid snap | Merged core is 3 polygons at 0 nm grow; 0 edge pairs under 50 nm | merge log |
| S5 | `bends.smooth.cells: '^(wg_|mzi_1x2)'`, 123 cells checked | checks log |
| S8 | Cases o and s are in negtests.py and caught | negtests log |

## Regression scan (wider leads, new shapes)

- Shorts and overlaps: none. 226 M2 islands for 226 nets. The flat merged M2 has no spacing under 1.5 um (the
  checks floor). Spacings under 3 um are 1.85 um (331: bus gaps, and 28 um leads beside the next bus wire, 220 of
  these), 2.0 um (1: the top-most right pad lead to the next lead), 2.38 um (111, left wedge), 2.5 um, 2.85 um (111,
  bottom-bus heater leads to the next wire) and 2.9 um (`AF/space_clusters_20261213-012502.log`). M2 width
  minimum 2.0 um. HEATER spacing at least 5 um.
- Top-most right pad lead (s_out8_m1_h1): 24.84 um wide (y 7222.73-7247.57 um). It is 6 um clear of the top bus
  south edge and 2.0 um clear of the pr002 lead, and it enters the lower part of pr001, hanging 6.3 um below the
  pad's lower edge by design (`blocks/plan.py` comment). The picture shows the bar at the pad's lower edge
  (`AF/r2b_topright_pads_4x_roi.png`). The width text in params.md differs (R1).
- Joint and transition shapes: the 5 loops above the row and the 7 loops past the vertical are the fitted
  two-Euler loop, with no tangent break (smooth check 0). The slab bands of the transitions taper to a point
  (512 zero-width tip edge pairs on SHALLOW_ETCH, 2 per transition): expected geometry, not slivers between shapes.
- Die compare (`AF/r1_die_compare.png`): every block, both wedges, both pad arrays, both ground pads, the couplers
  and the network staircase sit on the picture. The rows that the picture barely shows are drawn (topology).
- Fig. 2(b) at its own scale (`AF/cu_2b_in8.png`, unit I8, the narrow wedge as on 2b): ground line 345, trench
  445, lead ends 725-755 vs picture 735-760, big and small left loops at 30 / 55 vs 30 / 60, right loops at 835 vs
  about 830, cell rows within 3 px (2b px).

## Text and names

- chip.yaml against SCHEMA.md: every field is valid. Counts 385 / 3844 / 4448 equal the GDS and the manifest. The
  date is 2026-12-13, and the micrograph license is recorded as printed.
- Published names agree on `_20261213`: chip.yaml `files`, lvs.yaml `published_gds_name`, lyp.yaml `output` and
  `hf_name`, and the manifest `design.gdsFile`. The served `app/static/data/pic_layouts.json` carries the same URLs.
- Grep of chip.yaml, params.md, netlist.yaml, the manifest, report.md, golden_paths.json, the lyp and config/*.yaml
  found no absolute paths, no user name, 0 non-ASCII characters and no non-ISO dates. It found no DevLog or
  decision ids, no audit or agent words and no coined cell labels (`hairpin m`, `cell m<N>`) in user-facing text.
  The only internal-looking token is `paper_id: lit:chen2012a`, which is the schema's atlas source-id field.
  Hierarchy, view titles and component names are plain words.

## Findings

### R1 (low) params.md gives the top-most right pad lead as 24.6 um; the GDS draws 24.84 um
Evidence: s_out8_m1_h1 pad-lead polygon y 7222.73-7247.57 um (`inst_probe.py`). The width is computed in
`blocks/plan.py` (`plw = top - lo`) and is not set from a config value.
Fix: params.md "Pad leads": "the top-most right pad's lead 24.8 um". Text only; the GDS does not change.

### R2 (low) Stale reason on `metal.min_spacing_um`
Evidence: `config/checks.yaml` says "the bus lanes are 2 um wires at 4 um pitch (2 um gaps)". The pitch is now
3.85 um and the gaps are 1.85 um (331 edge pairs). The 1.5 um floor still holds.
Fix: change the comment to "2 um wires at 3.85 um pitch (1.85 um gaps)". Not user-facing; no output changes.

### R3 (low) In the cell and unit views, each heater's ground and signal ends merge into one "Top pads" / "Right pads" wire
Evidence: in `AF/sch/s.in1_cell4.pane.png`, each H symbol has one wire to the boundary port "Top pads" (`x2`).
`metal_in_gnd` (short "Ground") is a child of `metal_in` (short "Top pads"), so the heater-to-ground-pad connection
(`in1_m4_h1.e1 -> gpad_in.e1`, net `metal_in/gnd`) is merged with the signal connection. A reader cannot see that
every heater goes to ground. The same netlist structure holds on the output side (`metal_out_gnd` under
`metal_out`). The netlist and LVS are correct; only the drawing hides this.
Fix (optional; changes the manifest): in `netlist_gen.py`, make `metal_in_gnd` and `metal_out_gnd` top-level
blocks (or siblings of the pad blocks), so the views show a separate "Ground" boundary port. Then rerun the LVS
export and look at a cell pane again. If it is done after staging, publish under a new date or `r2`.

### Notes (no action needed for release)
- Harness items S2 (seam test), S3 (crossing corridor) and S4 (heater-over-arm rule) are still open as coordinator
  work. They do not block this chip: the S1 geometry was verified directly (3 merged core pieces at 0 grow, no gap,
  notch or width under 50 nm). They guard against future regressions.
- `outputs/chen2012a-si-8x8-switch_layout_20261212.lyp` is still present next to the `_20261213` file (identical
  bytes, gitignored). `publish stage` copies by the lyp.yaml name, so it is harmless. It can be removed by name.
- Component names count from 0 ("I1-O1 row, ridge segment 0"). These are plain words, so no change is needed.
- Open readings disclosed in params.md and confirmed here: the bundle lead-side edges (7-9 px on unsaturated rows),
  the vertical ends on Fig. 2(d) (about 54 um), and the transition constant L.
- Process note: one read-only `git check-ignore` was run to confirm that `outputs/` and `.scratch/` are
  gitignored. Nothing else in git was touched.

## Audit files (all figures cited were looked at)

`AF/r1_die_compare.png`, `AF/r2_topright_pads_4x.png`, `AF/r2b_topright_pads_4x_roi.png`,
`AF/r3_right_pads_upper_4x.png`, `AF/r3b_right_pads_mid_4x.png`, `AF/r4_bottom_bus_4x.png`,
`AF/r5_topleft_ground_4x.png`, `AF/r6_bottomright_ground_4x.png`, `AF/cu_2b_in8.png`, `AF/cu_2c_out2_m6.png`,
`AF/cu_2d_p88.png`, `AF/cu_2f_p48.png`, `AF/cu_2f_p18.png`, `AF/sch/s.in1.pane.png`, `AF/sch/s.in1_cell4.pane.png`.
Scripts: `closeups.py`, `merge_core.py`, `metal_space.py`, `space_clusters.py`, `inst_probe.py`. Logs as cited.
The scratch rebuild `build_a.gds` was removed after the hash comparison.
