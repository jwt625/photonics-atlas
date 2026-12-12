# Structure audit: rizzo2023-kerr-dwdm-rx (2026-12-11)

Fresh-context, read-only. Scratch (scripts, logs): `pic_layouts/chips/rizzo2023-kerr-dwdm-rx/.scratch/audit_structure/`.
Builds, chip copies, config copies, negative-test GDS copies and schematic PNGs were written there and removed at the
end; logs and the probe scripts stay. `outputs/`, the chip's committed files and `app/static/pic_layouts/rizzo2023-kerr-dwdm-rx/`
were not written (sha256 identical before and after). `hu2025a-mems-benes-switch` not touched.

## Result lines

| Step | Result |
|---|---|
| Build x2 (`build.main --out` into scratch) | both `cells=188`; sha256 `e4fc7b2d...` for build 1, build 2 and `outputs/layout.gds` (byte-identical) |
| KLayout XOR build1 vs build2 | `XOR total 0`, 13 layers, texts equal per layer, 188 cells each |
| LVS export x2 (chip copies) | manifest, `golden_paths.json`, `report.md` byte-identical to each other and to `outputs/lvs/` (manifest sha256 `a0e04eee...`, 526580 bytes) |
| `checks` | `CHECKS PASS {'wg': 0, 'optical': 0, 'metal': 0, 'ports': 0, 'bends': 0}` (2.1 s) |
| `checks --selftest` | `SELFTEST PASS (68 cases)` |
| chip `negtests.py` (on the scratch build) | `NEGATIVE TESTS PASS`, 14 / 14 caught |
| `lvs_export --check` | `match {'exact': 381, 'none': 7} (7 withheld); mode strict; strict findings 0; errors 0`; 5 stated counts ok; `nets: 113 expected, 113 labelled, match` |
| `lyp --check` | `klayout: 13 layer entries in 3 groups parsed, 13 sources resolved, 1 hidden` (exit 0) |
| `scripts/build_pic_layouts.py --check` | `7 chips valid` |
| `netlist_gen.py`, `fill_scan.py` regenerated into chip copies | both byte-identical to `netlist.yaml` (236488 B) and `config/fill.yaml` (197595 B) |

## Passed

- Manifest vs GDS: 381 `exact` components, each with one path, each path present once in the GDS instance tree (391
  instance paths, none duplicated), leaf name = id. 7 `none` are all `withheld` (three RMZI ring heaters, metal fill
  dots, three logo emblems); none of the 7 ids occurs in the GDS. Netlist 388 ids = manifest 388 components. Nets 113 =
  113, no extra. Stated counts (32 filters, 32 photodiodes, 8 edge couplers, 50 d.c. pads, 3 RMZI stages) pass. Lowest
  picture-box IoU 0.06 (above the 0.05 review floor). chip.yaml counts 188 / 388 / 413 = GDS cells / manifest
  components / connections. GDS blocks `loopback` and `logos` map to netlist blocks `edge` and `field` through
  `gds_path` (alias with note).
- Label binding (own probe, `label_binding.py`): every electrical connection that names its net (48 connections, 96
  ends: pad and device) has that NET_LABEL on its pad and at its device, and no other signal label on the pad.
- Config: every allowlist entry has a reason and is used (6 `port_groups` 1-2x, disk floor exception 32 placements);
  no unused-entry warnings; `optical_open_allow`, `electrical_open_allow`, `device_joins`, `device_same_net` empty.
  FILL (82/0) and LOGO (83/0) are not in `connectivity.conductors`; HEATER is not a conductor, VIA1 not a link.
- Hygiene: 28 committable chip files plus the two web images: no absolute paths, personal data, DevLog references,
  decision ids or non-ASCII characters; `[atlas: cmp_...]` appears only in `params.md` (allowed in config/params, not
  in user-facing text); manifest, `report.md` and `.lyp` contain no paths, `cmp_` ids or DevLog references. PNG text
  chunks of `layout.png` hold only the top-cell name and extent. `git check-ignore`: `.scratch/`, `outputs/`,
  `references/`, `__pycache__/` ignored by `.gitignore` lines 64, 62, 63, 10.
- Code: package-relative imports throughout, no `sys.path` edits, no randomness, time or unordered iteration in the
  build path; `cells/common.params` raises on a missing section; `euler.fit_radii` raises below the minimum radius;
  `build.py` asserts every seam (edge, banks, every d.c. trace end, every return end) to 1 nm.

## Own negative tests (`audit_negtests.py`, copies of the scratch build, single instances via a duplicated cell)

| Case | Break | Expect | Result |
|---|---|---|---|
| v1 | west VIA2 (M2-M3) of de-interleaver heater s1 | metal | caught: FLOATING piece (M2 tab) |
| v2 | upper VIA2 of ring C4 heater lead | metal | caught: FLOATING piece (M2 tab) |
| v3 | upper VIA1 (heater-M2) of ring C4 | metal | caught: HEATER contact |
| v4 | upper M2 tab of ring C4 | metal | caught: HEATER contact |
| l1 | pad labels heater_C2 / s2b_heater_1 swapped | metal | caught: 2 SHORT + 2 split |
| l2 | pad labels heater_A2 (top row) / heater_D2 (bottom row) swapped | metal | caught: 4 |
| l3 | heater_C2 / heater_C3 renamed at both ends (consistent swap) | metal | NOT caught (S3) |
| p1 | route dropC5 shifted 1 um in y | ports | caught: 4 unmated |
| p2 | route busB2 shifted 1 um along its axis | ports | caught: 4 unmated |
| p3 | route feedC shifted 1 um in y | ports | caught: 3 |
| r1 | M3 lead of RF probe pad rfC4_top (photodiode C4) deleted | metal | caught: split pdC4_top + OPEN pdC4.e1 |
| k1 | busC5 with a 3 deg kink | bends | caught: tangent break 3.00 deg |
| k2 | busC5 with a 2 deg kink | bends | NOT caught (S1) |
| k3 | busC5 with a 1 deg kink | bends | NOT caught (S1) |
| k4 | busC5 with a 0.5 deg kink | bends | NOT caught (S1) |

## Findings

| Id | Sev | What | Evidence | Suggested fix |
|---|---|---|---|---|
| S1 | medium | Kinks up to about 2.3 deg pass the smooth check | Tangent-break limit is the default sqrt(8 dbu / R_min) = 2.29 deg (R_min 5 um, 1 nm grid) plus grid noise; k2 (2 deg), k3 (1 deg), k4 (0.5 deg) exit 0. The chip's largest real vertex turn is 0.890 deg (amon_arm1a), 2.6x below the limit. The chip negtest f uses 4 deg, so it does not show the gap. Probe on a config copy: `max_turn_deg: 1.2` keeps the build at 0 and catches the 2 deg kink; 1 deg (0.997 deg) still passes at 1.0 or 1.2 because of the grid-noise allowance | Set `bends.smooth.max_turn_deg: 1.2` in `config/checks.yaml` with its reason (measured max 0.89 deg); add a 2 deg kink case to `negtests.py` |
| S2 | medium | dc schematic view crowded and partly unreadable | Fit line: `view dc: 111 items, w:h 0.69, fit scale 0.1871, main 48.0 -> 8.98 px` (below the 9 px target), secondary 7.19 px. Full render: several `xN` wire-count labels drawn on top of each other at the GND junction next to T20 (illegible); the five boundary ports Bank D, De-interleaver, Bank A, Bank B, Bank C stacked edge to edge with their wires on one trunk; bus taps run through the T / B pad labels | Split `dc` into child blocks (top row / bottom row, or pads per served block) so each view meets 9 / 7 px near 2:1; give the common return its own group; recheck the pane PNG |
| S3 | low | A consistent net-name swap is not caught (harness gap, same as rombouts2024 audit S2) | l3: heater_C2 and heater_C3 renamed at both ends: exit 0, expected nets compare name sets only; the net of each electrical connection is only in its `source` text (`... net heater_C2`). The built chip is correct today (label-binding probe: 96 / 96 ends) | Harness: optional structured `net:` on electrical connections, checked against the label on the island of each endpoint port |
| S4 | low | A missing heater-lead VIA2 is reported only as an anonymous FLOATING piece | v1, v2: `metal FLOATING piece: island 29.4 um2 at px(292,427) (M2) carries no terminal and no label`; no net or device named. The device ports sit on the cell's M3 tab, so the heater-M2-VIA2 path is outside terminal connectivity; the catch depends on `floating_metal` staying `issue`. Chip negtests cover only the cell-wide VIA1 removal (n) | Add a single-instance VIA2 removal case to `negtests.py` (duplicate the cell for one ring, as in `audit_negtests.py`); keep `floating_metal` at issue |
| S5 | low | Curved device waveguides outside `bends.smooth.cells` | `coupler_point` (bend table 5.51 um) and `coupler_x` (8.65 um) hold curved WG and are checked only by the polygon-curvature estimate. Probe adding each to the regex on a config copy: coupler_point, coupler_x, termination, wide_section, edge_coupler, loop_heater all pass (largest turn 1.08 deg in wide_section); splitter (1x2 MMI) is not a route (4 end caps) | Add `coupler_point`, `coupler_x` (and optionally termination, edge_coupler, loop_heater) to the smooth regex; leave the MMI out. If S1's `max_turn_deg: 1.2` is adopted, wide_section (1.08 deg) still passes |
| S6 | low | Lint / format | `ruff check`: 10 (I001 dc.py:19; F401 field.py:19; F841 optics.py:81, netlist_gen.py:176; B007 dc.py:218, netlist_gen.py:358; B905 fill_scan.py:44, negtests.py:110; F541 netlist_gen.py:119, :408); `ruff format --check`: 10 files would be reformatted. None changes behaviour (zips are equal-length by construction) | `ruff check --fix`, remove unused names, `ruff format` |
| S7 | low | negtests helpers read the default GDS | `negtests._ports` loads `outputs/layout.gds` even when `--gds` names another file (harmless today: byte-identical); case g prints a kfactory `Name conflict ... Renaming Unnamed_188 to rizzo2023_kerr_dwdm_rx` ERROR line from loading the GDS twice in one process (the case still passes) | Read ports from the `--gds` GDS; load it once |
| S8 | low | Documentation drift and repo hygiene outside the chip | Skill and CONVENTIONS.md say `--selftest` has 66 cases; it runs 68. `.DS_Store` is not in `.gitignore` (root `.DS_Store` untracked, `pic_layouts/chips/murakowski2024-si-awg/.DS_Store` tracked and modified); this chip folder has none | Update the count; ignore `.DS_Store` and untrack the murakowski copy |

## Schematic pane fits (`schematic netlist.yaml --pane`)

root 9.14 / 7.31 px (2.25:1); edge 10.25 / - (2.12); amon 10.39 / 8.31 (3.00); deint 9.23 / 7.38 (3.00); bankA-D 9.0 / 7.2
(2.06); dc 8.98 / 7.19 (0.69, S2); field 13.77 / - (0.46). Looked at: root, dc (pane and full), deint and bankA panes;
deint and bankA read as chains, root as block boxes with bundled wires.

## Verdict

Deterministic, consistent and checker-clean: GDS, manifest, netlist and fill regenerate byte-identically, every exact
path is unique, withheld ids are absent, nets and counts match, and the checker catches via, label-swap, port-shift,
probe-lead and 3 deg kink breaks on single instances. No high findings. Fix S1 (one config line, verified) and S2
(dc view split) before publication; the rest are low.
