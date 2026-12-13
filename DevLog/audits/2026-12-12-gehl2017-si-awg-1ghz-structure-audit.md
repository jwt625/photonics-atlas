# Structure audit: gehl2017-si-awg-1ghz (Gehl et al., Opt. Express 25, 6320, 2017)

Date: 2026-12-12 (run 2026-12-12 23:48 to 2026-12-13 00:00). Lens: structure (skill `pic-layout-reconstruct` step j).
Fresh context, read-only: no edits to the chip, the harness, other chips, `references/` or `data/`. All outputs under
`pic_layouts/chips/gehl2017-si-awg-1ghz/.scratch/audit_structure/` (logs carry their timestamp in the name).
Chip outputs and web images were hashed before the audit (`outputs_sha256_before.txt`) and re-verified at the end:
all 7 files identical (`shasum -c`: OK).

## Verdict

No high finding. One medium (1-2 nm gaps at the angled star-coupler seams, invisible to the checks), four low.
Every check class passes, the build is deterministic, every audit negative test of the brief is caught (one extra case
is caught only by the LVS export, not by checks).

## Results

| Item | Command / evidence | Result |
|---|---|---|
| Build determinism | `build.main()` twice with `--out .scratch/audit_structure/build{1,2}.gds` (log `build{1,2}_20261212-234838.log`) | sha256 of build1 = build2 = `outputs/layout.gds` (f5ea6ec7...); KLayout per-layer XOR (`xor.py`, log `xor_build1_build2_20261212-234850.log`): 8 layers, 0 polygons and 0 texts different. 292 cells both |
| Checks | `checks --chip <chip> build1.gds` (log `checks_20261212-234855.log`, 4.9 s) | `CHECKS PASS {wg 0, optical 0, metal 0, ports 0, bends 0, conn 0, nets 0, etch 0}`; conn 162 connections, nets 72 connections, 37/37 nets |
| Self-test | `checks --selftest` (log `selftest_20261212-234910.log`) | `SELFTEST PASS (105 cases)` |
| LVS export | `lvs_export --chip <chip> --check` (log `lvs_check_20261212-234910.log`) | strict, 0 findings, 0 errors; exact 324, none 24 (all withheld); stated counts 35 / 70 / 2 / 22 ok; nets 37 = 37 |
| lyp | `lyp --chip <chip> --check` (log `lyp_check_20261212-234910.log`) | 8 entries, 3 groups, 8 sources resolved, NET_LABEL hidden |
| Netlist validator | `schematic netlist.yaml --svg` (log `schematic_check_20261212-235933.log`) | exit 0, no error or warning lines |
| Chip negtests | `python -m pic_layouts.chips.gehl2017-si-awg-1ghz.negtests --gds build1.gds --out .scratch/audit_structure/negtests_chip` (log `negtests_chip_20261212-234917.log`) | 16 / 16 caught (a-p). Run as the module with `--out` instead of `run ... negtests` so nothing was written to `.scratch/negtests/` |
| Audit negtests | `audit_negtests.py` (log `audit_negtests_20261212-235257.log`, per-case logs in `negtests_audit/`) | 15 / 16 caught by checks; E3 caught by `lvs_export` strict (log `lvs_E3_20261212-235425.log`) |
| Manifest vs GDS | `manifest_vs_gds.py` (log `manifest_vs_gds_20261212-235056.log`) | 364 instance paths, 0 unnamed, 0 drawn twice; 324 exact paths each present exactly once with leaf = id; 24 withheld ids absent from the GDS; 0 GDS names outside the netlist; 0 non-withheld netlist ids missing |
| Polygons | same script | largest BOUNDARY 3940 vertices (`sb_r_a01`, WG), limit 8190; 0 raw polygons with holes on any layer; every GDS layer in layers.yaml and every layers.yaml layer drawn; merged layers: no holes except WG (S1) |
| Layer roles | layers.yaml, checks `[etch_info]` | all 8 layers `role: other`; no etch-role layer (the rib slab is drawn as the SLAB90 slab, not as an etch); `over_core` reasons on SLAB90, M2, DIE are specific and true (M2 return trace and bridge cross the rib core: inset b) |
| Euler bends | `euler_vs_gf.py` (log `euler_vs_gf_20261212-235521.log`) | chip `cells/euler.points` vs `gf.path.euler(p=0.5, use_eff=False)`: same end points, max deviation 2.9 nm (R 20, 90 deg), 0.9 nm (R 20, 30 deg; R 6, 90 deg) |
| Bend table | checks `[bend_table]` | 70 route cells at 20.00 um, 70 switchbacks at 6.00 um; smooth: 210 cells, 155345 vertices, largest vertex turn 0.798 deg (limit 1.6), smallest centre-line radius 5.901 um (`sb_r_a35`, inside the 3 % tolerance of 6 um) |
| Zoom renders | `render --roi --no-grow`: `roi_sb_turn.png` (x450), `roi_route_corner.png` (x250), `roi_star_fan.png` (x100), `roi_fan_corner.png` (x1200) | looked at each: switchback turns circular at 6 um with the 1 -> 0.4 um tapers on both sides, no kink; route corner a smooth 20 um Euler bend; star fan: 35 radial tapers on the array arc, 10 um radial stubs, Euler corners into the 5 um-pitch lanes, no overlap; fan corner close-up smooth |
| Hygiene, chip folder | `hygiene.py` over the 25 committed-type files (log `hygiene_chip_20261212-235849.log`) | 0 absolute paths or personal data, 0 non-ASCII characters (no emoji), 0 non-ISO dates, no `.DS_Store`; internal-id hits only `[atlas: cmp_...]` in `params.md` (allowed: CONVENTIONS keeps atlas ids out of UI text only) and `paper_id: lit:gehl2017` (schema field) |
| Hygiene, user-facing text | `userfacing.py` over manifest strings (names, notes, schematic, nets), netlist names / short / desc / withheld, chip.yaml (log `userfacing_20261212-235904.log`) | no decision ids, DevLog refs, agent / wave names, file names, atlas ids, non-ASCII; only "px" in measurement notes and the manifest `provenance.generator` path (harness convention) |
| Web folder | `app/static/pic_layouts/gehl2017-si-awg-1ghz/` | `layout.png` 1600 x 1535, PNG text chunks only `Cell1` (top cell name) and `Rect` (um box); `micrograph.jpg` 1027 x 822, no EXIF |

### Audit negative tests (on GDS / netlist copies; copies removed after the run, logs kept)

| Tag | Break | Caught by (counts) |
|---|---|---|
| A1 | ps_a20 only (its cell swapped for a copy): upper-left contact VIA1 removed | metal 1 (heater with VIA1 at 1 place, needs 2) |
| A2 | ps_a20 only: lower bridge VIA1 removed | metal 1 |
| A3 | ps_a20 only: all four VIA1 removed | metal 2 |
| B1 | heater-end label `sig_a20` and the arm-20 branch label `gnd_hi` swapped (positions kept) | metal 4 |
| B2 | netlist copy: `net:` of ps_a20.e1 (signal) and ps_a20.e2 (ground) swapped | nets 2 |
| B3 | netlist copy: ps_a20 e1 / e2 swapped in its two connections (nets kept) | nets 2 |
| B4 | netlist copy: pads of arms 20 and 21 swapped (pad_t04 <-> pad_t05) | nets 2 |
| C1 | sb_l_a20 moved 0.5 um in x | ports 4, wg 1, optical 1, conn 1 |
| C2 | sb_l_a20 moved 0.5 um in y | ports 4 |
| C3 | sb_r_a20 port o2 definition moved 0.5 um in y (geometry kept) | ports 2 |
| C4 | sb_r_a20 port o1 definition moved 0.5 um in x (geometry kept) | ports 2, conn 1 |
| D1 | sb_r_a20: straight pass 8 deleted (bends kept) | optical 2, conn 1 |
| D2 | sb_r_a20: pass 0 deleted | optical 2, conn 1 |
| E1 | route names wg_in_a20 / wg_in_a21 swapped between arms 20 and 21 | conn 2 |
| E2 | route names wg_out_a05 / wg_out_a30 swapped (arms in different blocks) | conn 2 |
| E3 | arm instance names arm20 / arm21 swapped in arms_hi (leaves keep their names) | checks: NOT CAUGHT (all classes 0); `lvs_export` strict: 2 errors ("hierarchy arm21: 0 of 7 mapped member paths inside its layout block") |

Gap threshold probe (`audit_gap_threshold.py`, log `audit_gap_threshold_20261212-235436.log`): wg_out_a20 shifted
0.001 / 0.002 / 0.005 / 0.01 / 0.05 um in x: all caught by optical 1 (and ports from 0.002 um). An axis-aligned seam
error of 1 nm is therefore caught; the S1 gaps are not, because they sit at seams the continuity probe does not merge.

## Findings

### S1 (medium): 1-2 nm gaps at the angled star-coupler seams; the merged core is 7 pieces, the checks pass
- Evidence: `wg_merge.py` (logs `wg_merge_20261212-235114.log`, `wg_merge_20261212-235132.log`), `seam_gap.py`
  (log `seam_gap_20261212-235928.log`). Flattened and merged, layer WG/0 gives 7 polygons instead of 1: one with
  both stars and 29 arms (27 enclosed areas instead of 34), and 6 single-arm polygons (arms 2, 11, 14, 22, 25, 34)
  that touch neither star. 13 of the 70 arm-to-star seams do not merge (both ends of those 6 arms plus arm 7 input);
  KLayout `interacting` reports no contact at 26 of the 70 seams. Sizing the core by +1 dbu (1 nm) closes every
  gap: 1 polygon, 34 enclosed areas. Cause: the star array ports are radial (angled), and the star taper end and the
  route start are rounded to the 1 nm grid independently, so their end edges do not coincide.
- Why it matters: anyone running KLayout net tracing, a DRC or a merged-core extraction on the published GDS sees
  6 arms disconnected from both stars. The checks miss it: optical continuity merges the core only inside two-port
  cells and inside each arm (the stars are 46-port cells probed per port), and `conn` mates ports by centre, not by
  drawn overlap.
- Fix: chip: start each route 5 nm inside its star port (extend the first and last segment of `route_in` /
  `route_out` along the port direction by 0.005 um, as `build._extend` already does for the metal), or build the
  route start from the same rounded vertices as the taper end; rebuild and confirm the merged WG is 1 polygon with
  34 enclosed areas. Harness (coordinator): a merged-core contact test per netlist optical connection (device port
  face, via piece and the next device must merge as one piece at 0 sizing), plus a self-test case with a 1 nm gap at
  an angled seam.

### S2 (low): route bends checked against the 6 um switchback floor; the switchback exception is implicit
- Evidence: `config/checks.yaml` `bends.min_radius_um: 6.0`, `bends.exceptions: []`; checks log: "0 cells at an
  exception floor". Routes are drawn at 20 um (all 70 in the bend table at 20.00 um), but `route.centreline` may
  shrink a corner to `waveguide.min_radius_um` (6 um) when it does not fit, and a 6-19 um route corner would pass.
  The circular 6 um switchback turns (a measured exception to the Euler default, documented in
  `cells/switchback.py` and `config/cells.yaml`) are covered only because the global floor equals them.
- Fix: set `bends.min_radius_um: 20.0` (the route radius, `[assumed]` 3.3x the paper minimum) and add
  `bends.exceptions: [{cell: '^sb_[lr]_a\d\d$', min_radius_um: 6.0, reason: "[paper: p.5 bend radius 6 um]
  [measured: inset (e) bend 12.46 um outer-to-outer] circular 180 deg switchback turns drawn as measured"}]`; adjust
  negtest g (3 um corners) or add one at 10 um to show the route floor works.

### S3 (low): an arm-name swap at block level passes every check class
- Evidence: E3 above. Swapping the arm instance names arm20 / arm21 in `arms_hi` gives `CHECKS PASS` with all
  classes 0 (log `negtests_audit/neg_E3.log`); the LVS export catches it (2 strict errors). The runner's `all` order
  (checks, lvs) stops it before publish, so the pipeline is safe; the checker alone is not.
- Fix: none required for this chip. Optional (coordinator): a `conn` rule that each leaf device sits under the
  netlist block named by its `block:`; or record in the skill that block-name swaps are an LVS-export class.

### S4 (low): chip negtests miss three cheap single-instance cases
- Evidence: `negtests.py` case m removes VIA1 from the shared `phase_shifter` cell (all 70 heater strips fail at
  once); there is no single-instance via break, no switchback pass deletion and no port-definition shift. The audit
  cases A1 (metal 1), D1 (optical 2, conn 1) and C3 (ports 2) show the checks catch them.
- Fix: add A1, D1 and C3 from `.scratch/audit_structure/audit_negtests.py` (`ps_via`, `cut_pass`,
  `move_port_meta`) to `negtests.py` and its docstring table.

### S5 (low): kfactory "Name conflict" ERROR printed during chip negtest g
- Evidence: `negtests_chip_20261212-234917.log`, between cases f and g: "Renaming Unnamed_292 ... to
  gehl2017_si_awg_1ghz would cause it to be named the same as ... cell_index=0". `_ports()` calls `ck.load(_gds())`
  once per cell name, loading the GDS into the same KCLayout a second time. Case g still passes; the ERROR line is
  noise a reader can take for a failure.
- Fix: cache the loaded layout once (`@cache` on a `_layout()` helper used by `_ports`), or read ports through a
  fresh KCLayout per call.

## Not findings (checked, in order)
- `[atlas: cmp_...]` ids in `params.md`: permitted (parameter sheet, not user-facing).
- 3 pads without a net (pad_t01, pad_b19, pad_b20): in the netlist with `desc: not connected`, classed `wirebond`
  terminals by the metal check; matches `placement.yaml` `top_map` / `bottom_map` nulls.
- 35 floating M2 bridges: allowlisted by one box with a specific reason (series heater bridge, inset b, p.4), used 35x.
- Merged-layer holes on WG after S1 is fixed are the 34 areas enclosed by neighbouring arms between the two stars,
  not polygon holes; raw polygons carry none.

## Files
Scripts (audit only, not for commit): `xor.py`, `manifest_vs_gds.py`, `wg_merge.py`, `seam_gap.py`,
`audit_negtests.py`, `audit_gap_threshold.py`, `euler_vs_gf.py`, `hygiene.py`, `userfacing.py`. Figures:
`roi_sb_turn.png`, `roi_route_corner.png`, `roi_star_fan.png`, `roi_fan_corner.png`. Kept GDS: `build1.gds`
(identical to `outputs/layout.gds`); `build2.gds` and all negtest GDS / config copies were removed by name after
the run.
