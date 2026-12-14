---
title: "Structure audit: ikeda2020-si-wss-16ch (Ikeda et al., Opt. Express 28(18), 26861, 2020)"
date: 2026-12-13
mode: read-only, fresh context, structure lens (skill pic-layout-reconstruct step j)
---

# Structure audit: ikeda2020-si-wss-16ch

Run 2026-12-13 19:45 to 19:58. Fresh context, read-only: no edits to the chip folder, the harness, other chips,
`references/` or `data/`; no git, no network. Builds, GDS copies, config copies, scripts and logs are in the session
scratch folder `ikeda_struct/` (not committed; logs carry their timestamp in the name). The build ran with `--out`
into scratch, negtests with `--out` into scratch, the netlist generator against a scratch copy of the chip config, so
`outputs/`, `netlist.yaml` and `.scratch/` of the chip were never written. The chip folder and the web files were
hashed before and after (158 files, `sha256_before.txt` = `sha256_after.txt`).

## Verdict

No high finding. Two medium (a missing heater via at one end passes every check; duplicated fill squares inflate the
stated fill counts), one low (polarizer cell outside the smooth-bend check). Five harness gaps, three of them medium
(sub-10 nm seam gaps and 1-2 nm shifts, tangent breaks at seams, heater off its arm).

The builder's claims hold: build deterministic and byte-identical to `outputs/layout.gds`. Checks pass in all 8
classes, self-test 109, LVS strict 0 errors (192 exact, 82 withheld), negtests 14 / 14. The merged core has 45
pieces with no gap under 100 nm. Netlist: 272 instances (190 drawn, 82 withheld) + 2 fill aggregates, 212 connections
(104 optical, 108 electrical), 38 nets. `netlist.yaml` is byte-equal to the `netlist_gen.py` output.

## Results

| Item | Command / evidence | Result |
|---|---|---|
| Build determinism | `python -m pic_layouts.chips.ikeda2020-si-wss-16ch.build --out build_{a,b}.gds`, two concurrent runs (logs `build_{a,b}_20261213-194516.log`, 5.4 s each) | sha256 build_a = build_b = `outputs/layout.gds` (37e62a06...). KLayout per-layer XOR (`xor.py`, logs `xor_a_b_20261213-195519.log`, `xor_a_outputs_20261213-195519.log`): 8 layers, 0 polygons different, 38 texts equal, 52 cells each |
| Checks | `checks --chip <chip> build_a.gds` (log `checks_full_20261213-194532.log`, 4.1 s) | `CHECKS PASS {wg 0, optical 0, metal 0, ports 0, bends 0, conn 0, nets 0, etch 0}`. Conn: 104 connections, 99 wire pieces, kinds cdc 32 / mz 16 / polarizer 5 on `conn.kinds`. Nets: 108 connections, 70 checked on labelled metal, 38 with both ends withheld. Metal: 38 nets = 38 labels, 32 heaters contact-checked. Smooth: 19 cells, 5690 vertices, largest vertex turn 0.353 deg, smallest radius 6.946 um (within 3 % of 7 um) |
| Self-test | `checks --selftest` (log `selftest_20261213-194532.log`, 3.2 s) | `SELFTEST PASS (109 cases)` |
| LVS export | `lvs_export --chip <chip> --check` (log `lvs_check_20261213-194546.log`, 0.55 s) | Strict, 0 findings, 0 errors; exact 192, none 82 (all withheld). Stated counts 16 / 32 / 32 / 4 / 4 ok. Nets 38 = 38 |
| lyp | `lyp --chip <chip> --check` (log `lyp_check_20261213-194546.log`, 0.17 s) | 8 layers in 4 groups, 8 sources resolved, NET_LABEL hidden, equal to the config |
| Chip negtests | `python -m pic_layouts.chips.ikeda2020-si-wss-16ch.negtests --gds build_a.gds --out negtests_chip` (log `negtests_chip_20261213-194546.log`, 17.2 s) | 14 / 14 caught (a, b, c, d, e, h, i, n, o, v, p2, p4, p5, p6) |
| Audit negtests | `scripts/audit_neg.py` on build_a copies, all 8 classes per case, about 4 s each (log `audit_neg_20261213-194903.log`; `audit_neg_s2_20261213-195125.log` re-ran s2 as a true 1 nm cut, the first s2 line was a 1 um cut, now `s2w`) | Table below |
| Merged core | `scripts/core.py build_a.gds` (log `core_20261213-194648.log`) | Raw WG 722 polygons; merged 45 at 0, 1, 2, 5, 10 and 50 nm grow. Expected 45 from the netlist: 32 drop rings (drop guide + 2 U-turns + MZ guide each) + 3 through guides (I1, I2, reference) + 10 polarizer taps. `isolated_check` and `notch_check` under 100 nm: 0 edge pairs. 32 merged pieces enclose a hole (the rings, by topology); 0 raw polygons with holes or repeated hull points on any layer; largest polygon 2004 vertices (limit 8190) |
| Grid and seams | plan probe (inline) | 99 wires: 0 of 198 ends and 0 of 91 device origins off the 1 nm grid (`plan.g()` snaps at the source); end-segment heading vs port heading at most 0.0037 deg |
| Layers over the core | `core.py` | FILL_MAG 0, FILL_VIO 0, VIA1 0. HEATER 32 pieces, 1434 um2 (one arm each, about 45 um2), M2 142 pieces (contact pads and column strips), both with `over_core` reasons. No etch layer. Build stops on fill within 5 um of a core |
| Euler bends | `cells/euler.py`, `cells/wg.py`, `cells/devices.py`; grep | Every corner is a partial Euler bend (p 0.5) through `euler.smooth` or `euler.points`; no `gf.path.arc`, no circular bend. Renders `renders/uturn_corner.png` (x80, U-turn into the drop guide and bus taper) and `renders/pol_ref.png` (x25, reference polarizer): smooth corners, no tangent break; the stage-2 tap end runs under the start of the route bend without touching it |
| Smooth coverage | WG cells in the GDS vs `bends.smooth.cells` | 36 cells carry WG: 18 `rt_*` and `mz_switch` covered; `polarizer_dc` and the 16 `cdc_PN*` not (S3) |
| Manifest vs GDS | `scripts/manifest_vs_gds.py` (log `manifest_vs_gds_20261213-195258.log`) | 198 named instance paths (192 leaves + 6 blocks), 0 unnamed, 0 drawn twice. Every `exact` component resolves to one path, every GDS leaf is listed, no withheld id in the GDS. Netlist ids = manifest ids (274). Withheld: trace 38, pad 38, ssc 5, wg 1, each with a reason. `design.gdsFile` = `ikeda2020-si-wss-16ch_layout_20261213.gds` |
| Generator | `netlist_gen.main()` with its CHIP pointed at a scratch copy of config + yaml (log `netlist_gen_20261213-195312.log`) | Output byte-equal to the committed `netlist.yaml` (sha256 973c439d...); bus walks I1 -> O1 and I2 -> O2 pass the 16 cells in order 1-6, 12-7, 13-16 |
| Hygiene, chip folder | grep over the 25 committed files (chip.yaml, params.md, netlist.yaml, `*.py`, config/*.yaml) | No absolute paths, user names or personal data; no emoji. One non-ASCII character: the copyright sign in chip.yaml `micrograph.license` (as printed in the paper). `[atlas: cmp_...]` tags only in params.md (allowed there). `.scratch/negtests/` only in a negtests.py docstring. No decision ids, DevLog references, agent or wave names. `outputs/`, `references/`, `.scratch/` and `__pycache__/` are gitignored |
| Hygiene, generated and web files | manifest, report.md, golden_paths.json, lyp, GDS bytes; PNG / JPEG metadata | 0 hits for local paths, user name, DevLog, decision ids, agent / wave names, `cmp_`. `layout.png` 1600 x 638, text chunks only `Cell1` (top cell) and `Rect` (um box). `micrograph.jpg` 1117 x 423, JFIF only, no EXIF |

### Audit negative tests (GDS copies in `negtests_audit/`, all 8 classes per case)

| Tag | Break | Result (non-zero classes) |
|---|---|---|
| v1 | VIA1 removed from the own (west) contact pad of heater ch01_hu only (per-instance copy of `heater_mz`) | all 0, NOT CAUGHT (S1) |
| v2 | VIA1 removed from the strip (east) contact pad of ch01_hu only | all 0, NOT CAUGHT (S1) |
| v3 | one of the two VIA1 bars removed in the west pad (pad still contacted) | all 0, expected |
| v1-v3 with `heater_contact_cluster_um: 10` (config copy, log `cluster10_20261213-195125.log`) | same GDS copies; baseline also run | baseline metal 0; v1 metal 1, v2 metal 1 ("VIA1 to M2 at 1 place(s), needs 2"); v3 metal 0 |
| l1 | labels ch01_hu_w and ch02_hu_w swapped (consistent) | nets 2 |
| l2 | strip labels strip_c1 and strip_c2 swapped | nets 14 |
| l3 | label ch01_hu_w deleted | metal 1 (NET missing), nets 1 |
| p1 | C-DC ch05_cdc_u shifted 0.2 um north | ports 8 |
| p2 | MZ switch ch05_mz shifted 2 nm east | all 0, NOT CAUGHT (H1) |
| p3 | polarizer pol_i2 shifted 1 nm north | all 0, NOT CAUGHT (H1) |
| h1 | heater ch01_hu deleted | metal 1 (its label on no conductor) |
| h2 / h3 | heater ch01_hu shifted 2.5 um / 5 um north (bar off the 0.45 um arm, pads still under the strip) | all 0, NOT CAUGHT (H3) |
| h4 | heater ch01_hu shifted 37.88 um north onto the drop guide | metal 1, nets 1, etch 1 (VIA1 over a guide) |
| h5 | heater ch05_hu shifted 12 um west along its arm | etch 1, only because a VIA1 bar lands on the arm riser |
| s1 | 1 nm cut at the east end of input route wg_i1 (seam to ch01_cdc_u.o2), port kept; merged core 46 pieces | all 0, NOT CAUGHT (H1) |
| s2 | 1 nm cut at the start of the shared U-turn cell `rt_uturn_uw` (16 seams to the upper drop guides); merged core still 45 pieces (rings), notch_check 27 edge pairs at 1 nm | all 0, NOT CAUGHT (H1) |
| s2w | control: the same cut 1 um long | optical 1, conn 16 |
| s3 | 2 nm cut at the east end of link cell `rt_link_47.042` (6 seams); merged core 51 pieces | all 0, NOT CAUGHT (H1) |
| t1 | link cell `rt_link_49.042` redrawn as a circular arc between the same two ports, leaving and entering at 2 deg (radius 703 um, no kink inside the cell) | all 0, NOT CAUGHT (H2) |
| n1 | route names ch01_r_uw and ch02_r_uw swapped (same cell) | conn 2 |
| n2 | turn names t12_o and t12_i swapped | conn 2 |
| n3 | bus link names ch01_ch02_bu and ch01_ch02_bl swapped | conn 2 |
| n4 | C-DC names ch01_cdc_u and ch02_cdc_u swapped | conn 14 |
| m1 | column strip strip_c3 deleted | metal 7, nets 6 |
| e1 | FILL_VIO box over bus link ch01_ch02_bu | etch 1 |
| c1 | C-DC ch05_cdc_u given the 351 nm cell of channel 1 (period swap) | all 0, and LVS matches by name, NOT CAUGHT (H5) |

Which class catches what: a via break is caught by metal only once the contact clustering is fixed (S1). Label swaps
and deletions: nets (and metal for a missing label). A port shift of 0.2 um: ports. A deleted heater: metal. A heater
moved off its arm: nothing (H3). Seam gaps of 1-2 nm and shifts of 1-2 nm: nothing (H1). A seam tangent break:
nothing (H2). Route-name and device-name swaps: conn. A deleted strip: metal and nets. Fill over the core: etch.

## Findings

### S1 (medium): one heater end without vias passes every check; the contact cluster is smaller than the via spacing

Evidence: v1 and v2. The heater cell has two VIA1 bars per contact pad (`via_dx` 4.5 um, `via_w` 4 um: bar centres
9 um apart, edges 5 um apart). `checks.yaml metal.heater_contact_cluster_um` is 2.0. The check grows each via by
half of that (1 um), so the two bars of one pad stay two places, and one contacted pad alone counts as the 2 places
the check needs. The comment beside the value says "the two contact bars of one pad are 5 um apart: one contact
place", the intended behaviour, but 2.0 does not produce it. The chip negtest `v` removes VIA1 from the shared cell,
so all four bars of every heater go and the case is caught (metal 32); it does not exercise a one-ended loss. The
layout itself is complete: all 128 bars are drawn.

Fix (chip): set `metal.heater_contact_cluster_um: 10.0`. That is above the 5 um bar gap and far below the 128.5 um
between the two pads of a heater. Verified on a config copy: baseline metal 0; v1 and v2 metal 1; v3 metal 0. Then
add a per-instance case to `negtests.py`: VIA1 removed from one pad of `ch01_hu` through a copy of `heater_mz`
assigned to that one instance (as `heater_copy` in the audit script), expect `metal`. No GDS change.

### S2 (medium): duplicated fill detections; stated fill counts 35 / 34 are 34 / 33 squares

Evidence: `config/fill.yaml` holds two near-identical centres in each class: magenta (931.5, 351.3) and (930.8,
351.4), violet (367.6, 260.3) and (368.0, 260.3), 0.4-0.7 px apart with 19 px squares. The build merges each pair into
one polygon: FILL_MAG has 34 shapes (one with 8 vertices, a 19.7 px blob), FILL_VIO 33 shapes. The netlist aggregates
(`fill_mag count: 35`, `fill_vio count: 34`), their sources, params.md (35 / 34 squares) and the published manifest
all carry the duplicated counts.

Root cause: `measure.py fill_squares` takes every pixel where `core == minimum_filter(core)`. Two adjacent pixels with
equal minima (a plateau) both qualify and give two centroids.

Fix (chip): keep one detection per plateau. Either label `(core == mn) & (core < SCORE)` with `nd.label` and take one
pixel per label, or drop a centre within `MIN_SEP` px of one already kept. Rerun `measure.py`, then `netlist_gen.py`.
Update params.md (34 / 33), rebuild, and rerun checks, LVS export and lyp. The manifest changes, so republish under a
new date or an `r2` suffix if the 20261213 files are already on Hugging Face.

### S3 (low): `polarizer_dc` is outside `bends.smooth.cells`; the C-DC exclusion has no stated reason

Evidence: `bends.smooth.cells` is `'^(rt_|mz_switch)'`. The skill asks for every waveguide cell to be named there, with
measured tight bends on a cell floor that the smooth check also applies. `polarizer_dc` has four Euler corners at the
3 um floor (`bends.exceptions[0]`) and is not smooth-checked: the log line "0 cells at an exception floor" says so.
On a config copy with `'^(rt_|mz_switch|polarizer_dc)'` it passes (log `smooth_extended_20261213-194731.log`): largest
vertex turn 0.801 deg, smallest radius 2.952 um, inside the 3 % tolerance of the 3 um floor. Adding `cdc_PN` fails 32
times (about 5000 vertices each at 91 deg). These are the sidewall-corrugation steps of the gratings, not bends: the
C-DC cells are straight with straight tapers, so excluding them is right, but the file does not say why.

Fix (chip): `smooth.cells: '^(rt_|mz_switch|polarizer_dc)'` and a comment: `cdc_PN*` are straight corrugated guides
(the grating steps read as tangent breaks), no bends, not smooth-checked.

## Harness gaps (coordinator)

### H1 (medium): seam gaps and shifts of 1-2 nm pass every class; piece counting is blind inside rings

Evidence: s1 (1 nm), s2 (1 nm at 16 seams), s3 (2 nm at 6 seams), p2 (MZ shifted 2 nm), p3 (polarizer shifted 1 nm):
all 8 classes report 0. The chip itself has none of these (0 edge pairs under 100 nm). This is the same gap as
chen2012a structure audit S2 and gehl2017 S1, still open. Two additions from this chip:
- `unconnected_ports` mates ports closer than `tol_um = 0.002` (strict `<`). A 2 nm shift is caught or not depending
  on float rounding: chen2012a q13 (2 nm) was caught, p2 here was not. Conn mates bare ports within +-2 dbu.
- The skill's "merge the whole core layer to count pieces" does not see a gap inside a ring. On this chip 32 of 45
  pieces are rings (drop guide, two U-turns, one MZ guide). s2 cut all 16 upper rings and the count stayed at 45;
  only `notch_check` showed the 27 one-nanometre edge pairs.

Fix: add the seam test proposed in the chen2012a audit (S2): `conn SEAM`, with the zero-grow merged core inside a port
width x 2 `EPS_UM` window at each node required to be one polygon. Set the port mate tolerance to 1 dbu. In the skill
pitfall, add: "and run isolated and notch checks under 10 nm on the merged core (ring topologies hide gaps from the
piece count)".

Self-test cases: the chen2012a set (1 nm axis-aligned gap, 2 nm gap on a 30 deg seam, exact abutment, 5 nm
overlap). Add a closed ring of two route cells with a 1 nm gap at one seam: expect conn SEAM 1, piece count unchanged.
Add a device shifted 2 nm along its port axis: expect ports 1 or conn SEAM 1.

### H2 (medium): a tangent break at a seam between two cells is not checked

Evidence: t1. A straight link replaced by an arc between the same two port points meets both C-DC buses at 2 deg. All
8 classes report 0. The smooth check rebuilds centre lines inside each named cell only. Ports compare declared
orientations, not the drawn core direction. The skill requires "no tangent break anywhere, including seams between
routes and cells". This chip has no such break by construction: end segments are axis-aligned, at most 0.0037 deg off
their port heading.

Fix: at each mated optical port pair and each wire-device node, take the core centre-line direction over the first
1-2 um inside each face (the smooth check's centre-line rebuild, clipped to a window) and compare it with the port
axis. Report `bends SEAM_KINK` above the per-vertex limit.

Self-test cases: a straight guide and an arc guide whose ports coincide, the arc leaving at 2 deg: expect bends 1.
The same pair with the arc tangent at the port: expect 0.

### H3 (medium): a heater moved off its arm passes every class

Evidence: h2 and h3. ch01_hu shifted 2.5 um and 5 um north: the 3.5 um bar no longer covers the 0.45 um arm, and the
30.5 um pads still sit under the strip and keep their labels. All classes report 0. HEATER over the core is declared
(`over_core`), so etch does not look at where the heater lies. Same gap as chen2012a structure audit S4, still open.

Fix: a HEATER placement check. Each contacted HEATER polygon, minus its M2 pads, must overlap the optical core along
at least `metal.heater_on_core_min_um` of length (a new config key with a reason; here about 100 um, the arm between
the corners). Alternatively, a netlist `on:` (arm device id) checked against the heater bbox.

Self-test cases: a heater bar 2.5 um beside its guide: expect metal HEATER placement 1. The same bar on the guide:
expect 0.

### H4 (low): HEATER contact places are counted by a distance cluster, not by contact pad

Evidence: S1. The cluster distance is a per-chip guess that must exceed the via spacing inside a pad. Below that, one
pad counts as two places, and the "both ends" rule silently weakens.

Fix: count the separate pieces of (HEATER and M2 overlap) that carry VIA1, one per contact pad. No distance parameter
is needed; keep `heater_contact_cluster_um` only for pads that are themselves split.

Self-test case: a heater with two via bars per pad 5 um apart, cluster 2 um, vias removed from one pad: expect
HEATER contact 1 (today 0).

### H5 (low): a per-instance cell (parameter) swap is invisible to the checks and the LVS

Evidence: c1. C-DC ch05_cdc_u was given the 351 nm grating cell of channel 1. All classes report 0, and the LVS
matches by instance name, so the manifest still says "period 360 nm". On chips whose instances differ only by
parameters (16 grating periods here; AWG arm lengths), the GDS can disagree with the netlist without any finding.

Fix: an optional netlist `cell:` (a regex for the GDS cell name) per instance, set by the generator (`cdc_PN{period}`)
and checked by the LVS export in strict mode.

Self-test case: an instance whose GDS cell does not match its `cell:` gives 1 strict error.

## Not findings (checked)

- Hygiene: the copyright sign in chip.yaml `micrograph.license` is the license as printed (skill: "record the license
  as printed"), not an emoji. The short schematic labels `P1`-`P6` (pads of the column strips) are plain labels, not
  internal codes.
- The strips overlap 69-100 % of each shared contact pad they cover (strip_c2 69 %, c5 / c6 100 %). Joined as metal,
  no SHORT or SPACING. Whether the pads stick out of the strips as on the picture is for the fidelity lens.
- `conf: I` bboxes come from the plan geometry at measured anchors and say so in their source; the manifest's
  "IoU 0.97" notes are therefore self-referential, as the skill permits for conf I.
