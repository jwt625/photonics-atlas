---
title: "Structure audit: catalalahoz2026-bto-fppga (Catala-Lahoz et al., Nature Photonics 2026, barium titanate programmable mesh)"
date: 2026-12-14
mode: read-only, fresh context, structure lens (skill pic-layout-reconstruct step j)
---

# Structure audit: catalalahoz2026-bto-fppga

Run 2026-12-14 from 22:48. No edits to the chip folder, harness, references or data; no git writes, network or servers.
Builds, broken GDS copies, config copies, scripts and logs are in the session scratch folder `audit_cat_str/` (not
committed). The build and negtests ran with `--out` into scratch, the netlist generator with `CHIP` pointed at a scratch
config copy. 97 files of the chip and web folders (without `__pycache__`) hashed before and after: identical.

## Verdict

No high finding: the drawn layout is structurally sound and every builder claim that was tested holds. Two medium
findings: schematic wires run through device and block boxes in most views (S1), and the 91 leads that run to the
picture edge can be missing with all check classes at 0 (S2; the leads are all present in this build). Five low
findings. Five harness gaps, three of them new.

## Results

| Item | Evidence | Result |
|---|---|---|
| Determinism | two builds, sha256 and per-layer XOR | build a = build b = `outputs/layout.gds` byte for byte (9075fafe...); XOR 0 on all 14 shape layers |
| Generator | `netlist_gen.main()` on a config copy | byte-equal to `netlist.yaml`: 1060 instances (136 withheld), 813 connections (392 optical, 421 electrical), 122 nets |
| Checks | all 9 classes | PASS, 0 everywhere |
| Self-test | `checks --selftest` | PASS (135 cases) |
| LVS | `lvs_export --check`, strict | 924 exact, 136 none (all withheld), 0 findings, 0 errors; nets 122 = 122 |
| lyp | `lyp --check` | 15 layers, equal to the config |
| Chip negtests | `--gds` scratch build | 20 / 20 caught |
| Counts from polygons | no manifest or cell names used | 58 BTO windows; 116 side electrodes (350 x 9.6 um) and 58 centre electrodes (350 x 10.8 um); 116 multimode bars; 34 core pieces cross the bottom picture edge, 27 the top edge (test guides) |
| Merged core | KLayout region | 622 pieces = mesh 1 + 27 x (guide + 22 teeth). Still 622 after closing gaps of 2, 4, 10, 50 and 100 nm. Space and notch checks under 100 nm: 0. Mesh core narrower than 498 nm: 0 |
| Grid | instance transforms | 0 rotated off-axis or scaled instances; all displacements and vertices on the 1 nm grid |
| Metal islands | own union of M1 / VIA1 / M2 / VIA2 / M3 | 126 islands. 116 hold exactly one side electrode: 91 reach only the picture edge (69 top, 22 bottom), 25 a pad. 7 hold centre electrodes with their strip (8, 8, 8, 5, 5 and 4 cells; strips 3-5 with the bar 20). 3 are the spare pad, the test pad with its line and the second test line. No island holds two side electrodes, or a side and a centre electrode |
| Vias | same script | 174 VIA1, 85 VIA2; each touches one island on each side and is enclosed by both |
| Metal spacing | KLayout | M1 5.40 um (the slot); M2 between different leads above 8 um; 1 same-net notch of 2.17 um at the test pad's own lead (harmless) |
| Manifest vs GDS | own hierarchy walk | 986 instances, all named, no duplicate path. 924 exact paths, each in the GDS once; the other 62 are the 58 cells and 4 blocks. No dangling connection |
| `chip.yaml` counts | GDS, manifest | 237 cells, 1060 components, 1205 connections: equal (392 optical links count twice through their guide, plus 421) |
| Hierarchy | GDS | one `puc` cell placed 58 times, one `ps` 116 times (mirrored for the lower arm), one `mmi_2x2` 116 times; links use 8 shared cells |
| Polygons | all layers | at most 1478 vertices (CLEAR), 786 on WG; 0 holes, 0 keyholes |
| Draw order | layers.yaml, lyp, KLayout views | layers over the core are outlines or hatches; metals and BTO are hatched; nothing hides the core. M1 does not touch the core |
| Fill | KLayout | 1277 squares and 1297 patches, no overlaps or duplicates; none on electrodes, strips, pads, BTO or clear bands |
| Preview | re-rendered from GDS and lyp | pixel-identical to `layout.png` |
| Hygiene | 24 text files, manifest, lyp, GDS strings, image metadata | no absolute paths, names, DevLog or decision ids, emoji or non-ASCII. `[atlas: cmp_...]` tags only in params.md (allowed); none in generated files |
| `chip.yaml` | `build_pic_layouts.py --check` | valid (12 chips) |
| Ignore rules | `git check-ignore` | `.scratch/`, `outputs/`, `references/`, `__pycache__/` ignored |
| ruff | `ruff check`, `ruff format --check` | check passes; format would change 6 of 13 files (S7) |

### FLOATING allowlist claim: confirmed

Full check runs on config copies: without the first `electrical_open_allow` entry 91 FLOATING findings, without the
second 1 (the ground net of columns 3-5), without both 92. Both entries are needed although they report "used 0x".
The patterns name only the 91 edge leads with their phase shifters, and the 20 cells and 4 strip parts of that ground
net. Neither can be narrowed: the rule needs every terminal of the island listed.

### Audit negative tests (all 9 classes per case)

| Tag | Break | Result |
|---|---|---|
| v1 | VIA1 of one phase shifter missing (control with all redrawn: pass) | nets 2 |
| v2 | VIA2 of one centre-electrode tail missing | nets 3 |
| v3 | VIA1 of one centre electrode missing | nets 2, metal (its count includes the redraw) |
| v4 | VIA2 under one pad missing | metal 2 |
| l1, l5 | names of two leads swapped (same cell; two columns) | nets 4 each |
| l2 | ground labels a and c swapped | nets 83 |
| l3 | names of unit cells 14 and 15 swapped | conn 14, nets 8 |
| l4 | names of two pads swapped | nets 2 |
| c1, c2 | 1 um and 10 nm cut in a lead to the picture edge | metal 1, nets 1 |
| c3 | 1 um cut in a lead to a pad | metal 2, nets 1 |
| c4 | outer part of an edge lead removed | ports 1 |
| c5 | ground cross bar cut | metal 1, nets 25 |
| **c6** | **lead of cell 25, upper arm, deleted** | **all 0, NOT CAUGHT (S2, H1)** |
| **d4** | **all 91 edge leads deleted** | **all 0, NOT CAUGHT (S2, H1)** |
| d1 | a lead that ends on a pad deleted | metal 1, nets 1 |
| d2, d3 | ground strip 2 / 4 deleted | metal 7 + nets 15 / nets 12 |
| d5, d6, d7 | link / unit cell / test coupler with its guide deleted | optical + conn / metal, ports, conn, nets / conn |
| e1 | side electrode 0.5 um farther from its guide | all 0: inside the 3.0 um rule (S4) |
| e2 | side electrode 1 um farther | active |
| e3 | side electrode 2.2 um toward the guide | metal (slot spacing) |
| **e4** | **side electrode shifted 100 um along the guide** | **all 0, NOT CAUGHT (H2)** |
| e5 | centre electrode 0.5 um off centre | metal, ports, nets |
| **e6** | **half of the centre electrode deleted** | **all 0, NOT CAUGHT (H2)** |
| g1 | phase-shifter guide 1 um off its arm bends | optical 2, conn 13 |
| g2, g3, g5 | link moved 0.2 um / 5 nm; unit cell moved 2 nm | ports (g2 also wg) |
| g4 | link moved 1 nm along x | all 0, NOT CAUGHT (H3) |
| b1, b2 | link cell cut by 1 um / 2 nm | optical 1, conn 14 |
| b3, b4, b5 | port guide cut / test guide cut / port guide deleted | optical, conn |
| j1, j2 | strap between adjacent leads (one cell; two cells) | metal 1 (SHORT) |
| j3 | VIA2 added where a lead crosses a ground strip | metal 1 (SHORT) |
| x1 | names of port guides 5 and 6 swapped | conn 2 |
| x2 | BTO polygons removed from every cell | all 0; LVS also passes (H5) |
| x3 | one arm bend deleted from the unit cell | ports 2, conn 71 |

## Findings

### S1 (medium): schematic wires run through boxes and labels in most views

All 84 views (root + 83) render, each is linked exactly once, and main labels meet 9 px in the pane. But a bounding-box
test of the wires against the boxes flags 67 of 84 views. 11 of those are the lead, port and test views, where the hit
can be the symbol's own pin; the other 56 are root, group, column and cell views. Looked at: 28 pane images.
- Root and groups: the port and column links run across "Columns 1-3", "Column 1", "Column 2", "Column 5" and
  strike through the component counts.
- Cell views, e.g. cells 1 and 13: the guide from the neighbour cell to the right coupler crosses the upper phase
  shifter's box, so it reads as connected to the phase shifter. In cell 15 lead wires strike the right coupler's label.
- Column views: "Leads" sits at the left as the first stage, so every guide from the previous column runs through it.
  Columns 3 and 7 are the worst: fit scale 0.25, four 12 px rows, wires merged into solid bands.
- 48 views are padded to 3.00:1, so about half of the pane is empty while the rows are squeezed.

Fix, chip side first: give `el_*` an `at` hint at the right or bottom (or draw its connections from phase shifter to
lead with the leads as sinks), and split columns 3 and 7 by rows. The through-box routing itself is H4. Re-render and
look at root, the three groups, columns 1, 3, 7 and cells 1, 13, 15.

### S2 (medium): no chip-level guard for the 91 edge leads

The `electrical_open_allow` entry that FLOATING needs also lists the phase-shifter terminal `ps_[ns].e1`, so a phase
shifter with no lead at all counts as an allowed open. Cases c6 and d4 pass all 9 classes. The strict LVS export does
not close it: with one lead deleted it exits 0, because the missing lead is matched by picture-box overlap to its
neighbour (`ld_u25_n` -> `/metal/ld_u25_s`, IoU 0.85). With all 91 deleted it reports 85 strict errors.
The shipped layout is correct: the independent count finds all 116 islands from electrode to pad or edge.

Fix: in `build.py`, stop unless every side electrode's island reaches a pad or the picture edge (as it already does
for core pieces). Add a negtest once H1 is fixed.

### S3 (low): cut lines of the guide bands show as features

CLEAR and CLEAR_OUT are cut by vertical lines to avoid holes, and the lyp draws them as outlines. The cuts then show as
lines that are not on the chip: 50 seams on CLEAR (visible by default, 3.2 mm in total), 56 on CLEAR_OUT (hidden by
default, 7.1 mm). One crosses the electrodes of a column 4 cell; others cross the port-guide bundles.
Fix: give CLEAR a light hatch with a frame close to the background, or place the cuts under ground strips or leads.

### S4 (low): check limits looser than the drawn values

- `bends.min_radius_um` 10.0 applies to all 70 routed cells, but only 4 link cells are drawn at 10.5 um; all others
  are 12 um or more. A port guide that shrank to 10.1 um would pass. Tested: minimum 12.0 with a cell-only exception
  `^lk_(sw_se|ne_nw|se_sw|nw_ne)_d$` at 10.5 um passes with 0 findings. Use that (skill step e).
- `active` `max_gap_um` 3.0 against a drawn 2.45 um. 2.46 passes, 2.44 fails. Use 2.5, which also catches case e1.

### S5 (low): stated number of squares under leads does not match the GDS

`params.md` says 236 squares lie partly under leads. In the GDS 176 squares overlap M2 (200 within 5 um, 233 within
10 um). Correct the number or say what it counts.

### S6 (low): pad cells differ only by a port position

24 `pad_m3_*` cells have identical polygons; only the lead-landing port moves. The names also carry raw parameters
(`pad_m3_Sw_O3p28_CANone`). Equal shapes also appear as separate cells for 4 pairs of port guides, 6 pairs of test
guides and 2 pairs of strips. No error, but "one cell per repeated part" is not met for the pads.
Fix (optional): one full pad cell with ports on all four sides, or port-only wrappers.

### S7 (low): format and dates

- `ruff format --check` would change 6 of 13 files. Every other chip with Python files fails it too and the harness has
  15 such files, so this is repository practice, not a defect of this chip. Coordinator's choice.
- `chip.yaml` `date`, `lvs.yaml` `generated_at` and the three file names say 2026-12-15, one day after the build.
  Correct only if it is published on that date; `publish stage --date` must match.

## Harness gaps

- **H1 (medium, new):** a drawn-in-netlist instance missing from the GDS is not a finding in `nets`: its connections are
  only counted as "not drawn once" in the info line. `conn` has a MISSING class for optical guides; `nets` needs the
  same. Strict LVS should also fail when a `geometry` match claims a path that another component already holds.
- **H2 (medium, new):** `active` with `max_gap_um` checks the nearest point only. Cases e4 and e6 pass, although the
  config reason says "over its whole length". Add a minimum facing length (for example `min_length_um`).
- **H3 (medium, known from the chen2012a, ikeda2020 and fandino2016 audits):** shifts of 1 nm between cells pass every
  class. Not present in this build (0 gaps under 100 nm).
- **H4 (medium, builder's request confirmed):** the schematic router draws long wires across boxes and has no check for
  it. Add a wire-through-box count per view to the `schematic` report, then route around boxes.
- **H5 (low, new):** a cell whose polygons are gone still matches `exact` in LVS by its instance name (x2). Fail a
  matched instance that has an empty bounding box.
- Also confirmed: the use counter ignores FLOATING uses of `electrical_open_allow`, so needed entries print a "stale
  entry?" warning. A deleted port guide is not seen by `ports`, but `optical` and `conn` catch it.

## Not verified

Positions, sizes and identities against the pictures and the paper (fidelity audit). The look in gdsjam itself: draw
order was judged from layer order, the lyp and KLayout renders. 56 of the 84 schematic pane images were covered by the
bounding-box test only.
