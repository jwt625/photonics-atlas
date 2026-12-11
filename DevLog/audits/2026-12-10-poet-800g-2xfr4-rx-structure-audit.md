# Structure audit: poet-800g-2xfr4-rx (2026-12-10)

Read-only, fresh context. Builds, copies and scripts in `pic_layouts/chips/poet-800g-2xfr4-rx/.scratch/audit_structure/`;
`outputs/` was not written (sha256 `ab6fa2ce...` before and after).

## Passed

- Determinism: two builds (separate processes) byte-identical to each other and to `outputs/layout.gds`; KLayout XOR 0 on all 11 layers; 57 cells, 71 instances each.
- `checks` PASS (all classes 0); `checks --selftest` PASS (66); chip `negtests.py` a-f all caught.
- `lvs_export --check`: strict, 0 findings, 0 errors; 60 exact, 8 none (pd1-pd8 withheld, absent from GDS); stated counts 8 / 2 / 1 ok; every manifest path exists; drawn ids = GDS instance names; max polygon 2196 vertices (`loop1_route`).
- `lyp --check` ok; `scripts/build_pic_layouts.py --check`: 4 chips valid; `netlist_gen.py` regenerates `netlist.yaml` byte-identical; schematic validator 0 errors.
- Hygiene: no absolute paths, personal data, non-ASCII, DevLog or decision ids in the 29 committable files or the two web images (no EXIF).
- Waveguides: 138 optical port faces measured on the polygons (both sides, 2 um legs): max tangent break 0.014 deg. Curvature on rebuilt centre lines ramps from about 1e-5 /um to the plateau on routes and arms (Euler, not arcs).

## Own negative tests (copies of the build)

| Edit | Result |
|---|---|
| cut `loop1_route`; delete `demux1_term1`, `demux2_ec_x`, `awg1/star_in`; shift `rx/pd_die` 0.5 um | caught (optical / ports) |
| duplicate `demux1_out2` +0.3 um; WG box across demux2 routes; across loops | caught (wg) |
| 1.0, 0.6, 3 deg kink in a route; 60 um Euler corners in `demux1_out1`, `demux2_xr` | caught (bends: tangent break / centre-line radius) |
| 0.3 deg kink in a route | not caught (below the 0.51 deg limit; by design) |
| cut the arm bundle; shift `awg1/arms` 0.5 um; 2 deg kink in an arm; one arm duplicated 0.3 um | **not caught** (exit 0) |
| M3 bridge between two top pads | not caught (no nets; `floating_metal: info`) |

## Findings

| Id | Sev | Where | Evidence | Fix |
|---|---|---|---|---|
| S1 | medium | AWG internals (`cells/awg.py`, `config/checks.yaml`) | Arms-to-star seams are not port-mated (star cells have no ports; `awg[12]` not a container), arms not in `bends.smooth.cells`, overlaps inside `awg*_arms` merge: four edits above exit 0 | Array-face ports on the star cells; add `awg[12]` to `containers`; add `awg[12]_arms` to `bends.smooth.cells`; `port_groups` for arm pairs (`separate: true`); negtests for a cut arm and an arm kink |
| S2 | medium | `chip.yaml` `counts.connections: 33` | Manifest has 50 connections; 33 is the netlist count. SCHEMA: "LVS manifest connections"; liu2023 (58) and murakowski2024 (611) use the manifest | Set 50 |
| S3 | medium | `negtests.py` case e | Only raises the minimum to 600 um; no case with real kinked or under-radius geometry (skill step e requires one) | Add a 1 deg kink and a 60 um corner case (my `my_negtests2.py` K1, `my_negtests.py` N15 edits) |
| S4 | low | `awg1`/`awg2` children | Instance names `arms`, `star_in`, `star_out` repeat (71 paths, 68 unique names), not netlist ids | `awg1_arms` etc., or note as sub-parts |
| S5 | low | manifest desc of `demux1_awg`, `demux2_awg` | "24 arms drawn [assumed]" in user-facing text (netlist.yaml:32, 48); other manifests carry no tags | "24 arms drawn (assumed, not resolved)" |
| S6 | low | config | Unused: `cells.yaml awg.lane_grid_nm`, `placement.yaml extra.y_left`; `NET_LABEL` in layers.yaml / lyp.yaml with nothing drawn (CONVENTIONS: list only drawn layers); `heater_contact_cluster_um` with no heaters | Drop or mark |
| S7 | low | `build.py:56` | `ap.parse_args([])`: the `--out` option is dead (other chips use `parse_args()`) | `parse_args()` |
| S8 | low | `cells/awg.py _apex_radius` | Clamps silently when the outer apex is unreachable (not triggered: apex within 0.25 um of target) | Raise instead |
| S9 | low | `netlist_gen.py:67`; `:49-52` | ruff UP031; px to um by dividing `um_per_px` directly, not through `geom` | `.format` / f-string; `geom.len_px_to_um` |

## Verdict

Structurally sound for the routed waveguides, blocks, LVS and publication files: deterministic, checks and strict LVS
clean, seams tangent-continuous, Euler bends everywhere. Not yet acceptable as is: the checks are blind inside both
AWGs (S1), the chip.yaml connection count is wrong (S2), and the chip negtests lack a real kink / under-radius case
(S3). No high findings.
