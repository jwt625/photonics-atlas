# Structure audit: hu2025a-mems-benes-switch (2026-12-11)

Read-only, fresh context, structure lens (skill `pic-layout-reconstruct` step j). Builds, chip copies, broken GDS
copies, scripts and logs in `pic_layouts/chips/hu2025a-mems-benes-switch/.scratch/audit_structure/`. The chip's
`outputs/` and `netlist.yaml` were not written: sha256 of `outputs/layout.gds` (`f271d2ca...`), the `.lyp`, the three
`outputs/lvs/` files and `netlist.yaml` (`4b5d0f05...`) identical before and after (`hashes_before.txt`).

## Result lines (reruns, 2026-12-11)

| Step | Result | Time |
|---|---|---|
| build x2 (`build --out`, separate processes) | both byte-identical to each other and to `outputs/layout.gds` (sha256 `f271d2ca...`), so XOR 0 on every layer; 287 cells | 3.2 s each |
| `lvs_export` on a chip copy of build 1 | manifest, `golden_paths.json` and `report.md` byte-identical to `outputs/lvs/`; 10147163 bytes; exact 6720, none 7 (7 withheld); strict findings 0; errors 0 | 28 s |
| `netlist_gen.py` (into a copy) | `netlist.yaml` byte-identical; 6727 instances, 4418 connections, crossings per path 0-98, sum 3648 = 2 x 1824 | 3 s |
| `checks` | `CHECKS PASS {'wg': 0, 'optical': 0, 'metal': 0, 'ports': 0, 'bends': 0}`; 11648 mated port pairs; 352 nets / 352 labels; smooth: 259 `^wg_` cells, max vertex turn 0.702 deg, min centre-line radius 19.941 um | 55.6 s |
| `checks --selftest` | `SELFTEST PASS (68 cases)` | 3.2 s |
| chip `negtests.py` (last coordinator run, log `run_negtests_20261211-215954.log`) | 9/9 caught | 117 s |
| `lvs_export --check` | strict findings 0, errors 0; stated counts 352 / 1824 / 64 / 64 ok; nets 352 expected, 352 labelled, match | 11.8 s |
| `lyp --check` | 7 layer entries in 4 groups parsed, 7 sources resolved, 1 hidden | 0.3 s |
| `scripts/build_pic_layouts.py --check` | `7 chips valid` | 0.6 s |
| `schematic netlist.yaml --png --pane` | netlist ok: 6727 instances, 191 blocks, 4418 connections; 192 views, every view main >= 9.0 px and secondary >= 7.2 px at the 540 x 250 pane | 17 s |

## Passed

- Manifest vs GDS (own script `manifest_audit.py`): 6871 instance paths in the GDS, no duplicate path; all 6720 exact
  paths exist and are unique; the 7 withheld ids (`ground_metal`, `gci_top`, `gci_bottom`, `loop_in`, `gco_top`,
  `gco_bottom`, `loop_out`) are neither instance nor cell names in the GDS; no duplicate ids, none differing only in
  case; the only named GDS instances not mapped are the 24 block cells (mapped as hierarchy) and the grating
  coupler's inner `grating`. GDS placements: `switch_cell_swx` 352, `crossing_varied_width` 1824,
  `grating_coupler_focusing` 128, `wg_*` 4416. Manifest: 352 nets, 352 unique names; 8836 connections (= `chip.yaml`
  `counts.connections`); components 6727, cells 287 match `chip.yaml`.
- Topology: the permutation is computed, not tabled. `swaps_unshuffle(B)` builds each odd-even transposition lattice
  from the block-unshuffle map and asserts it realises it; every line's crossings are asserted consecutive and in one
  direction; every exit is asserted to land on its target track; `crossings_per_path()` asserts input i -> output i
  (all-OFF). Only the recursion schedule `SHUFFLE_B = [64, 32, 16, 8, 4, 4, 8, 16, 32, 64]` is a literal (the Benes
  definition). Independent check: I parsed Supplementary Table 2 (p.45-47) from `references/hu2025a/text.md`; the
  drawn per-path crossing counts equal Nc for all 64 paths (sum 3648).
- GDSII limit: 305 polygons, largest 2021 vertices (`switch_cell_swx`, WG); none above 4000.
- Allowlists / exceptions: 2 bend exceptions and 2 port groups, each with a reason, each used (352 / 1824
  placements; port groups 1x each); `optical_open_allow`, `electrical_open_allow`, `device_joins`,
  `device_same_net` empty.
- `bends.smooth.cells: '^wg_'` covers all 259 route cells. Cells with own WG shapes outside it: the gdsfactory grating
  (`grating_coupler_elliptical_trenches_...`), `crossing_varied_width` (spline crossing, not a route) and
  `switch_cell_swx` (see S3).
- Hygiene of the 25 committable chip files and the 2 web images: no absolute paths, personal data, non-ASCII or
  emoji, DevLog / decision / agent / wave references. Atlas ids (`cmp_lit_hu2025a_*`) only in `params.md` (allowed:
  parameter sheet) and `paper_id: lit:hu2025a` (schema field). Manifest text carries no provenance tags, atlas ids or
  paths. `git check-ignore`: `.scratch/`, `outputs/`, `references/`, `__pycache__/` ignored (rules
  `.gitignore:62-64`, `:10`); no `.DS_Store` in the chip folder.
- Code: package-relative imports for chip modules, absolute only for `pic_layouts.harness`; `params()` raises on a
  missing section; `snap()` raises above 2 nm; lattice fit raises when a piece goes negative; no `sys.path` edits.
  Stage x come from `centre_x` and the lattice gap fit; residuals against the 11 measured column centroids
  -1.4..0.0 um (0.2 px).

## Own negative tests (copies of build 1, full `checks`, all classes; LVS export on a chip copy where relevant)

Script `audit_neg.py`, runner `run_neg.sh`; logs `neg/neg_<tag>.gds.checks.log`, `cc_<tag>/lvs.log`.

| Tag | Edit | checks | LVS export | Verdict |
|---|---|---|---|---|
| p1 | fan endpoints swapped: `fi_31` redrawn to end at `fi_32`'s stage-1 port and the reverse (ports moved along) | wg 1 (`fi_32 x fi_31` 47.7 um2) | 2 strict (IoU 0.015 / 0.033) | caught |
| p2 | instance names `fo_01` <-> `fo_02` swapped, geometry unchanged (wrong permutation by name) | PASS | PASS (0 findings; IoU of the swapped boxes 0.12 > 0.05) | **not caught** (S1) |
| p3 | names `w01_02_1` <-> `w01_04_1` swapped | PASS | 2 strict (IoU 0.000) | caught by LVS |
| p4 | crossing `x05_01_02` replaced by a bar element (o2 -> o3, o1 -> o4; same four ports, same instance name): the two lines swap destinations, every port still mated | bends 1 only (bar arc 5.12 um under the 20 um floor; the variant cell name escapes the crossing exception) | PASS (0 findings) | caught only incidentally (S1) |
| s1 | crossing `x03_02_03` shifted 0.5 um in x | wg 2, ports 8 | - | caught |
| s2 | same crossing shifted 0.5 um in y | wg 2, ports 8 | - | caught |
| l1 | NET_LABEL of `sw06_16` deleted (cell cloned for that one instance) | metal 1 (net missing); bends 1 (clone escapes the switch-cell floor) | 1 strict (net missing) | caught |
| m1 | M3 bridge in the top cell between the pads of `sw06_16` and `sw06_17` | metal 1 (SHORT) | - | caught |
| k1 | 3 deg kink in fan `wg_fan_out_10` | bends 1 (3.00 deg tangent break); wg 1 (0.005 um2 rounding sliver of my redraw) | - | caught |
| k2 | grating coupler `gci_05` rotated 3 deg about its feed port (seam tangent break, port position kept) | ports 2 (orientation 180 vs 3); wg 1 | - | caught |
| d1 | switch cell `sw06_16` deleted | optical 4 (block ports `stage06.o_in_31/32`, `o_out_31/32` without WG); metal 1 (net missing); ports 0 | 2 strict (match none, net missing) | caught |

## Findings

| Id | Sev | What | Evidence | Suggested fix |
|---|---|---|---|---|
| S1 | medium | No optical connectivity comparison (harness-wide, matters most on this chip, whose content is a permutation). Neither `checks` nor `lvs_export` compares the GDS port-mating graph with the netlist `connections`; the manifest passes connections through from the netlist. Per instance, LVS guards only name + bbox IoU >= `iou_low_note` 0.05. | p2: a name swap of `fo_01` / `fo_02` passes everything (20 wg pairs on this chip have box IoU >= 0.05, max 0.122, all edge fans; `iou_pairs.py`). p4: a wrong permutation with every port mated passes LVS and checks except an incidental bend-radius hit, which would not fire for a variant cell matching `^crossing_varied_width$` or a bar with legal radii. | Harness: extract the mated-port graph from the GDS (instance ports at shared positions through block exports) and compare it with netlist `connections` (`from` port, `via`, `to` port) in `lvs_export` strict mode; add a selftest case (two routes with swapped names) and this chip's p2 / p4 as `negtests.py` cases. Until then, raise `iou_low_note` for computed boxes (S2) to about 0.5. |
| S2 | medium | All 6720 `bbox_px` are tagged `conf: L` but are computed from `blocks/plan.py`, the same geometry the build draws (`netlist_gen.py` `dev_bbox`, `bb_px`), not measured per instance on the picture. The LVS IoU test is therefore a self-consistency check (lowest IoU 0.96), not a picture check. | Skill step d: "bbox_px is measured on the picture, never copied back from the build output; a conf I box may come from paper dimensions placed at measured anchors (say so in the source)". `netlist_gen.py` docstring: "anchors measured on the picture, extents from the stated dimensions". | Tag them `conf: I` with the source saying "plan geometry at measured anchors", or keep L only for the instances whose box was checked on the picture (die compare by region); keep the strict IoU check meaningful (S1). |
| S3 | low | `switch_cell_swx` holds waveguide routing (0.4 um spring guides with R1 5 um / R2 3 um arcs, mode converters, the 90 deg ridge Euler bend Rmin 12 um to the cell ports) but is not in `bends.smooth.cells`; only the polygon bend floor of 3 um applies, so a tangent break inside the cell is not checked. | `checks` log: smooth covers 259 `^wg_` cells; cells with WG shapes outside it include `switch_cell_swx` (2021-vertex WG polygon, merged with the SWX, so a centre-line rebuild would also need the guides split out). | Draw the cell's ridge and spring guides as their own route sub-cells (`wg_swx_*`) so `^wg_` covers them with a cell-only floor of 3 um. |
| S4 | low | The Supplementary Table 2 per-path crossing match, the main topology validation claimed in `blocks/plan.py` and `params.md`, is not encoded in committed code: `netlist_gen.py` prints only min-max and the sum. | I reproduced it (64 / 64 equal Nc) from `references/hu2025a/text.md`; no committed assertion would catch a regression. | Put the 64 Nc values (with locator p.45-47) in `config/cells.yaml` or `netlist.yaml` `stated_counts`-style data and assert `crossings_per_path()` equals them in `netlist_gen.py`. |
| S5 | low | Schematic legibility. The 14 single-layer shuffle views (for example `shuffle01_l01`, 158 items; `shuffle05`) draw 64 individual wires that overlap in the crossing columns, with no `xN` labels; the 59 views at exactly 3.00:1 (chained layer groups such as `shuffle01`, `shuffle01_g01_04`) fill about a third of the pane height, and their `xN` labels touch the boxes. Fit targets are met. | Pane renders `sch/sch.pane.png` (root: clear), `sch/sch.stage06.pane.png` (32 cells in 4 bus groups: reads as parallel), `sch/sch.shuffle01_l01.png`, `sch/sch.shuffle05.pane.png`, `sch/sch.shuffle01_g01_04.pane.png`. | Optional: draw lattice layers as two buses with taps per crossing, or stack the chained layer groups 2 x 2 instead of 1 x 4. Owner's call; not a correctness issue. |
| S6 | low | Manifest size 10.1 MB: 17x the next chip (rizzo2023 0.53 MB) and 4.8x its own GDS (2.1 MB). `schematic` holds 6.80 MB (192 views; wire items 4.36 MB as inline SVG polylines, device items 1.51 MB), `components` 1.77 MB, `hierarchy` 0.89 MB, `connections` 0.65 MB. Gzip 0.76 MB; Python parses it in 0.03 s. | `manifest_audit.log` | Not clearly needed. If gdsjam load time is a problem, the wire `draw` strings repeat the same style attributes in each of 7310 items (about 90 bytes each, about 0.66 MB), which a harness-level shared style could remove. |
| S7 | low | Committed `netlist.yaml` is 3.9 MB (16x the next chip). It is generated and regenerates byte-identically. | `git ls-files --others` sizes | Accept, or commit only the generator and run it in the build; owner's call. |
| S8 | low | Values in code, not config: `blocks/plan.py:168` `pitch_fa = 80.0` (paper p.17; also the scale evidence) and `:313` fan Euler `pF = 0.5`; `placement.yaml stages.x` (11 measured centroids) is not read by any code (evidence for the gap fit only). | grep | Move both values to `cells.yaml` (`gc.array_pitch`, `fan.euler_p`); mark `stages.x` as fit evidence in a comment, or assert the fit residual (currently <= 1.4 um) in `plan()`. |
| S9 | low | `cells/wg.py route()` returns the cached cell for a known name without checking the centre line; two different geometries under one name would be drawn as the first one, silently. Not triggered (names encode kind and length to 1 nm). | `wg.py:76-78` | Compare `pts` with the cached cell's stored centre line and raise on a difference. |
| S10 | low | Chip-specific checks are keyed on exact cell names (`^switch_cell_swx$`, `^crossing_varied_width$`): a variant cell loses its port groups and bend floor. Seen in l1 and p4 (extra bends hits on cloned cells). | neg logs l1, p4 | Informational; keep variants out, or widen the regexes when a variant is ever built. |
| S11 | low | `ruff check`: 11 findings (B023 loop-variable lambdas in `plan.py:239-268`, harmless because each lambda is called in its own iteration; B905 `zip()` without `strict=` in `switch.py:94-95`; UP033; I001 in `netlist_gen.py:75`). | `uv run ruff check pic_layouts/chips/hu2025a-mems-benes-switch` | Bind as default args or inline; `strict=True`; `functools.cache`; sort imports. |
| S12 | info | `app/static/data/pic_layouts.json` (tracked) has no hu2025a entry: only `build_pic_layouts.py --check` was run. The `files` URLs in `chip.yaml` point at Hugging Face names not yet uploaded. | `grep -c hu2025a` = 0 | Expected before publish: run `scripts/build_pic_layouts.py` (write) after the upload. |

No high findings. The GDS, manifest and netlist are deterministic; the stated counts, nets and withheld ids agree
with the GDS; the chip's own checks catch geometric breaks (shifts, kinks, seams, shorts, missing labels, dropped
cells). The gap is topological: a wrong permutation that keeps every port mated, or a name swap between overlapping
boxes, passes LVS (S1, S2).

## Commands

```sh
uv run python -m pic_layouts.chips.hu2025a-mems-benes-switch.build --out <scratch>/build1.gds
uv run python -m pic_layouts.harness.lvs_export --chip <scratch>/chipcopy
PYTHONPATH=. uv run python <scratch>/netlist_regen.py <scratch>/chipcopy
uv run python -m pic_layouts.harness.checks --chip pic_layouts/chips/hu2025a-mems-benes-switch pic_layouts/chips/hu2025a-mems-benes-switch/outputs/layout.gds
uv run python -m pic_layouts.harness.checks --selftest
uv run python -m pic_layouts.harness.lvs_export --chip pic_layouts/chips/hu2025a-mems-benes-switch --check
uv run python -m pic_layouts.harness.lyp --chip pic_layouts/chips/hu2025a-mems-benes-switch --check
uv run python scripts/build_pic_layouts.py --check
uv run python -m pic_layouts.harness.schematic pic_layouts/chips/hu2025a-mems-benes-switch/netlist.yaml --png <scratch>/sch/sch.png --pane
PYTHONPATH=. uv run python <scratch>/audit_neg.py <scratch>/build1.gds <scratch>/neg && sh <scratch>/run_neg.sh
```
