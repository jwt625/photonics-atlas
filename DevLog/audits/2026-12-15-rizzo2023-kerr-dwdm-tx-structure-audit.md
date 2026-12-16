---
title: "Structure audit: rizzo2023-kerr-dwdm-tx (Rizzo et al., Nature Photonics 2023, 32-channel Kerr comb-driven transmitter)"
date: 2026-12-15
mode: read-only, fresh context, structure lens (skill pic-layout-reconstruct step j)
---

# Structure audit: rizzo2023-kerr-dwdm-tx

Run 2026-12-15 from 23:13. No edits to the chip folder, harness or data; no git writes, network or servers. Everything that
writes ran in a scratch copy of the chip and harness (`audit_w_str/`, session scratch, not committed). 172 files (chip
folder with outputs, web folder, harness) hashed before and after: identical.

## Verdict

The layout itself is sound: no high finding. The core has no cut at any seam (41 pieces, 41 expected), all 32 modulator
lanes, all 12 phase shifters and all 86 d.c. traces check out on the merged polygons, and no fill touches a guide.
Fix before publishing: two check settings that hide real defects (S1, S2), the wrong connection count in `chip.yaml` (S3),
and the schematic views (S4). Six low findings, nine harness gaps. The 1 nm seam cut and the integer-argument trap of the
receiver audit (doerr2015) are both still open in the harness; neither affects this chip.

## Results

| Item | Evidence | Result |
|---|---|---|
| Determinism | two builds, sha256 | both = `outputs/layout.gds` byte for byte (e3909d1d...), so XOR is 0 on every layer |
| Generator | `netlist_gen` in the scratch copy | byte-equal: 422 instances, 251 connections |
| Checks | all 9 classes | PASS, 0 everywhere |
| Self-test | `checks --selftest` | PASS (135 cases) |
| LVS | `lvs_export --check`, strict | 421 exact, 1 none (withheld), 0 strict findings, 0 errors; nets 150 = 150; a fresh export is byte-equal |
| lyp | `lyp --check` | 16 layers in 3 groups, equal to the config |
| Chip negative tests | 22 cases | 22 / 22 caught |
| Stated counts | 4 kinds | 32 modulators, 8 couplers, 6 (de)interleavers, 12 phase shifters: equal |
| Manifest against GDS | own hierarchy walk | 418 leaf instances outside the fill, no duplicate path; 421 paths, each used once, none empty. In no connection: pad 27 (bottom), 3 fills, the logo and its withheld crown |
| **Core pieces** | KLayout merged region | **41 = 41 expected**: 1 network + 2 tap lines + 6 rings + 32 disks. Still 41 after closing gaps up to 40 nm, so no slit at any seam |
| Seams | 194 touching leaf pairs | no overlap; every one of the 82 wire pieces has exactly 2 ends |
| Curvature | centre lines of the 94 route cells, recomputed | Euler everywhere: largest turn 0.5 deg per vertex, smallest radius 3.51 um, end faces within 0.011 deg of the port axis. No kink, no curvature step. One exception outside the routes: S5 |
| Guide spacing | every pair of unconnected cells under 6 um | 0.2 um (two taps), 0.52 um (6 ring couplers), then 1.52 and 1.92 um (splitter port pairs). No unintended neighbour |
| Grid | all placements | no complex instance transform; all on 1 nm |
| Metal | KLayout | 0 vias outside their metals (532 VIA1, 329 VIA2); smallest M3 gap 0.40 um; no piece joins when gaps up to 10 nm are closed |
| Polygons | all layers | at most 2110 vertices, 0 raw holes, primitives only, nothing traced |
| GDS size | file | 2.6 MB, 38 309 placements of which 19 949 are arrays, read by KLayout in 0.01 s; about the size of the receiver chip (3.2 MB). Loading in gdsjam not tested |
| Preview | re-rendered | identical to `layout.png` |
| Hygiene | committed text, manifest, GDS strings | no absolute paths, personal names, DevLog or decision ids, agent names or non-ASCII. `cmp_...` ids only in `params.md`. The two mentions of the receiver die are valid sources for the pad dots, not stale text |
| `build_pic_layouts.py --check`, ruff | scripts | valid (15 chips); `ruff check` passes; `ruff format --check` would change 6 of 17 files |

### Trace from the merged polygons

Device boxes were cut out of the merged core and the wire pieces followed from box to box, without the harness or the netlist.

| Path | Result |
|---|---|
| Lanes | 32 / 32: coupler 7, stage 1, stage 2, bus (modulators 8 to 1), bus-end splitter, loop, stage 1 and 2 interleavers, coupler 3. 8 per bank |
| Banks A, B | upper stage-2 cell, then the lower interleaver cell; bank A through crossing 2 |
| Banks C, D | lower stage-2 cell (after the 10 % tap), then the upper interleaver cell; bank D through crossing 1 |
| Bus monitors | D to coupler 1, C to 2 (crossing 1), B to 5 (crossing 2), A to 6. As in `params.md` |
| Taps | de-interleaver tap to coupler 8, interleaver tap to coupler 4; both leave in the forward direction |
| Heaters | 44 heaters, each on exactly 2 nets through VIA1. 43 have a pad on both nets: 31 modulators and 12 phase shifters, 86 traces. The 44th is modulator C3, with no trace as stated. No net feeds two heaters |
| Pads | 88 d.c. pads: 86 nets, one of them with two pads (28 and 29, top); bottom pad 27 alone |
| RF | 64 nets, each with one pad and one modulator contact |
| Labels | 150 labelled islands, none with two names |

### Fill

| Class | Squares | Against guides | Against metal | Own spacing |
|---|---|---|---|---|
| FILL 7.9 um | 17 328 (17 334 measured, 6 dropped at guides) | none within 1 um | lies over M3 (3540 squares) and M2 (96); 810 squares touch two or more separate M3 pieces; 0 over pad openings | normally about 5 um; 10 gaps of 0.80-2.16 um (S6) |
| FILL_M 1.7 um | 224 288 in 19 545 arrays | none within 5.598 um | 0 touching M3 or M2, nearest 0.10 um | 1.23 um |
| FILL_S 0.5 um | 3776 in 999 arrays | none within 5.6 um | 0 touching; M3 over 0.1 um away | 0.39 um |

### Layers the checks do not treat as conductors, where they overlap wiring

| Layer | Over M3 / M2 (um2) | Judgement |
|---|---|---|
| FILL | 113 130 / 1393 | a short if it were on M3; see S6 |
| HEATER | 2105 / 1034 | correct, a resistor |
| SLAB | 2268 / 978 | correct, silicon |
| PADDOT | 93 389 / 0 | inside pad openings only |
| FILL_M, FILL_S, LOGO, SIN | 0 / 0 | clear |
| VIA1 | not a link in `connectivity` | true (silicon below), but then a missing contact is not seen (S2, H3) |

### Exceptions in `config/checks.yaml`

| Entry | Reason true? | Hides a defect? |
|---|---|---|
| Floating metal, bottom pad 27 | yes | no, the box is the pad |
| Floating metal, stubs of modulator C3 | yes for the two stubs | **yes: the box covers the whole modulator (S1)** |
| 7 port groups | yes | no. The modulator disk may move off its bus (H3) |
| Optical / electrical open lists, bend exceptions | empty | no |
| Active, modulator | yes | **yes: heater and contacts in one entry (S2)** |
| Active, phase shifter | yes | no. The heater is 4.6 um wide, so an offset up to 2.2 um passes |
| `min_radius_um` 3.4 | yes, smallest drawn 3.51 um | no |

### Audit variants (all 9 classes per case)

| Break | Result |
|---|---|
| Each of the 4 VIA2 of modulator A1 / VIA2 of a phase shifter, one or all | caught (metal) |
| VIA1 of A1 at either heater end / all VIA1 of a phase shifter | caught (metal) |
| **VIA1 of A1: centre contact, or all 8 of the ring contact** | **0 findings (H3)** |
| **Lower metal of A1, or of all 31 modulators, deleted** | **0 findings, strict LVS passes (H3)** |
| **Heater deleted: A1, or all 31 modulators** | **0 findings, strict LVS passes (S2)** |
| **Any of the 4 VIA2 of modulator C3 deleted** | **0 findings, strict LVS passes (S1)** |
| Labels swapped at both ends: RF pair of A1 / the two leads of a heater / arm and ring | caught, nets 2 each |
| Names swapped: pads 5 and 6, A1 and A2, arm and ring, RF pads, two loops, tap line and input line, crossings | all caught (nets or conn) |
| Names swapped: two d.c. traces | checks 0; strict LVS fails for B2 / C5. A pair beside each other (A1 heater leads) passes the checks too |
| Optical port shifted 5 / 2 / 1 nm | caught / caught / 0 (within tolerance) |
| Electrical port shifted 8 um; RF port moved to the other finger | caught |
| Phase-shifter heaters off by 1, 2, 2.2 / 2.3, 3, 6 um | 0 / caught |
| Heater of A1 off by 1, 1.5 / 2, 3, 5 um | 0 / caught |
| Whole comb metal off by 6 um | caught |
| d.c. trace cut by 1 nm, 10 nm; M2 trace cut by 2 um | caught |
| M3 square of 1.7, 5 or 7.9 um between two neighbouring traces | caught, metal 2-3 |
| The same square on FILL or FILL_M | 0, as declared |
| RF pad deleted | caught (metal, ports, nets) |
| Bus cut by 1 nm or 5 nm in the middle of a cell | caught (optical, conn) |
| **Bus cut by 1, 2, 5 or 9 nm at its end (cell seam)** / 20 nm | **0 (H1)** / caught |
| Bank B moved 1 nm / 2 nm | 0 / caught |
| `shift_layer(cell, "HEATER", 0, 12)` with integers | shapes stay in place, no error, reads as "not caught" (H2) |
| Disk of A1 deleted / moved 0.4 um away from the bus | caught / 0 (H3) |
| Extra guide 0.12 um beside a bus | 0 (H4) |
| Silicon nitride of a coupler deleted; large fill deleted | checks 0; strict LVS fails |

The committed negative tests pass floats to `shift_layer` and `move`, and the fill positions were compared one by one with
`fill.yaml`: the integer trap does not affect this chip.

## Findings

### S1 (medium): the floating-metal box at modulator C3 hides broken vias

The box (382, 248.5)-(391.5, 257) px covers the whole modulator, while its reason names only two lead stubs. With any one of
the four VIA2 of C3 deleted, all checks and strict LVS pass. In every other modulator the same break is caught.

Fix, tested in scratch:
1. `blocks/optics.py` `bank_block`: for a modulator without leads, put the labels `modC3_ht1` and `modC3_ht2` on the two
   stubs.
2. `netlist_gen.py`: add both names to `nets`.
3. `checks.yaml`: delete the box.

With this the layout passes (0 everywhere) and each of the four vias is caught. Add one as a negative test.

### S2 (medium): the modulator `active` entry cannot see a missing heater

The entry lists `[HEATER, VIA1]` together, so the silicon contacts satisfy it alone. Deleting the heater of all 31
modulators passes every check and strict LVS, although the reason says the embedded heater sits on the disk.
Fix: two entries for `^modulator`, one with `[HEATER]` and one with `[VIA1]`. Tested: 31 findings when the heaters are
deleted, 0 on the real layout. Add this case to `negtests.py`.

### S3 (medium): wrong connection count in `chip.yaml`

`counts.connections` is 251, the number of netlist connections. `SCHEMA.md` defines it as the manifest's connections, which
is **432** (each connection is split at its drawn waveguide or trace). The receiver chip and rombouts2025 use the manifest
number. Cells (222) and components (422) are right. Fix: `connections: 432`.

### S4 (medium): schematic views

All 22 views were rendered with `--pane` and looked at; root, interleaver, bank A and top pad row also at full size. Main text is
at least 9.0 px and counts at least 7.2 px. No connection is missing, but many read wrongly:

| View | Problem |
|---|---|
| Root | the return wire of bank B runs through the Bank A box; the wires of banks C and D and of the interleaver run on one line through the Bank B box, above the De-interleaver and on to the couplers, so separate paths look joined |
| De-interleaver | the tap wire to the couplers runs through "Stage 2 up" and its count text |
| De-interleaver lines / interleaver lines | the line that bypasses the tap runs through the Tap box and looks connected to it |
| Interleaver | four flat boxes in the top fifth of the pane, the rest empty; a wire runs through the "Stage 2" name; "x4" labels touch wires |
| Six (de)interleaver cells | the ring wire runs through the 4P or 3P splitter and strikes the name of the arm phase shifter. Both phase shifters are called "PS" |
| Loops | a bypass line runs through each crossing symbol (X1 and X2); the wires of the crossing itself stop short of it |
| Banks A to D | the input wire runs along the top of two RF pads; wires strike all 16 pad names and the modulator names; the 8 heater wires merge into one grey band |
| Top and bottom pad rows | 38-40 wires merge into a solid block and cannot be followed; every pad name is struck; pads are not in pad order; about half the pane width is empty |
| Couplers | the wire of coupler 8 strikes the name EC7; wires of the seven outgoing couplers end on the facet side of the symbol |
| Left pad column, d.c. overview | readable |
| Field | "mfill", "sfill", "fill", "CU" (S7) |

Fix, chip side: `at` hints for the pads in pad order beside their bank, for the ring phase shifter below the coupler, for
the four cells of the interleaver in two rows, and for coupler 7 on its own row. Split the top and bottom pad rows into one
view per target (bank, interleaver). Harness side: H5.

### S5 (low): curvature step in the modulator bus

The bus bulges around the disk as a cosine. Its slope is continuous, but at both ends (5 um from the disk centre) the
curvature jumps from 0 to 1 / 4.6 um. 64 places. The cell is outside `bends.smooth.cells`, so no check sees it. The bulge
is measured, its shape is not. Fix: draw it as two Euler S-bends (`cells/euler.py` `sbend`) meeting below the disk, keep the
gap 0.2 um, and add the cell to the smooth check or say in `cells.yaml` why it is left out.

### S6 (low): large fill squares

- The right-hand column sticks out of the die by 0.145 um over the facet (x 4131.505 against 4131.360). Fix: drop or
  shift squares outside `FLOORPLAN`, as the fine fill already does (`die_margin_um`).
- 10 pairs are 0.80-2.16 um apart where the normal gap is about 5 um, at (202.8, 372.4), (202.8, 755.6), (283.8, 627.9),
  (283.8, 826.0), (283.8, 706.8), (283.8, 799.2), (202.8, 174.0), (202.8, 821.5), (242.7, 979.3) and (2322.8, 812.7) um. Look
  at these on the picture for double detections over traces.
- 810 squares would short traces if the class were on M3. Nothing in the layer description says that they lie over traces or
  that the metal level is unknown. Fix: add to the `FILL` text "lies over d.c. traces on the picture, so not on their metal
  level; level not stated".

### S7 (low): shorthand and tags in visible text

- Schematic labels "mfill" and "sfill": use "Fine fill" and "Smallest fill"; "fill": "Large fill"; "CU": "Logo".
  "PS" twice per cell: "Arm PS" and "Ring PS".
- Six phase-shifter descriptions in the manifest contain the raw tag "[assumed: the only arm ...]". Write it as a sentence in
  `netlist_gen.py` `rmzi()`.
- The left pad column says "modulators 6 to 8 of bank B"; it has only one lead of modulator 6 (the other is on top pad 1).

### S8 (low): code leftovers

- `blocks/optics.py` docstring: `rmzi_<u>` ports are listed as `o_n` / `o_s`; the code names them `o_up` / `o_dn`.
- Never called: `common.frame`, `euler.enclosure`, `devices.sbend_radius`, the `end_taper` branch of `route_cell`. One call
  of `dv.phase_shifter_half()` in `rmzi_block` has no effect.

### S9 (low): repeated cells

The six (de)interleaver cells hold six identical copies of each route cell. Accepted: the harness needs a unique instance
name per netlist id. The skill rule "one cell instanced" cannot be met here.

### S10 (low): thin reasons

- Phase-shifter `active` reason says "the comb centred on the guide", but an offset up to 2.2 um passes, because the
  heater is 4.6 um wide. Say in the reason that the rule checks coverage, not centring.
- `params.md` gives 0.1 um as the measured fine-fill gap to metal. The spacing check (0.4 um) does not include the fill, so
  say that in the `min_spacing_um` comment.

## Harness gaps

- **H1 (high, known from doerr2015):** a cut up to 9 nm at a cell seam passes every class. Confirmed here with 1, 2, 5 and
  9 nm. Add the core gap check; this chip passes it.
- **H2 (medium, known):** `Variant.shift_layer` and `Variant.move` mirror or rotate when given two integers. Confirmed here.
  Use `kdb.DTrans(kdb.DVector(dx, dy))`.
- **H3 (medium, new):** incomplete contact stacks pass. Add to the metal class: every VIA1 must lie on M2 and every VIA2 on
  both its metals, and a device cell may state the number of contacts per electrical port. That covers the deleted lower
  metal and the deleted ring and centre contacts. A coupling-gap rule per device would cover a disk off its bus.
- **H4 (low):** no class reports an unintended guide closer than a stated distance to another one.
- **H5 (medium, known):** the schematic router does not report wires through boxes, wires on one line, wires through labels,
  or wires that miss their port.
- **H6 (medium, new): float tolerance in `lvs_export.py`, confirmed.** In `check_view` (line 1135) the group box is compared
  with the view box without tolerance. The d.c. group is padded twice by 6, exactly the view margin of 12, so there is no
  slack, and `vb[0] + vb[2]` is 2.84e-14 too small. With the pad-row names "Top pads", "Left pads", "Bottom pads" the export
  fails with "schematic.views.dc.groups.dc: bbox not ... inside the viewBox"; 25 of 60 random name sets fail, all by
  2.84e-14. Fix, tested (the same names then give 0 errors, the present manifest is unchanged):

  ```python
  tol = 1e-6  # float noise only: coordinates are rounded to 0.001
  if not (b[0] < b[2] and b[1] < b[3] and vb[0] - tol <= b[0] and b[2] <= vb[0] + vb[2] + tol
          and vb[1] - tol <= b[1] and b[3] <= vb[1] + vb[3] + tol):
  ```

  Add the failing names as a test. The chip can then use the names it wants (S7).
- **H7 (low):** an `active` entry with several layers passes when one is missing. Require at least one piece on each listed
  layer, or warn (S2).
- **H8 (low):** a `floating_metal_allow` box accepts any number of pieces. Add an expected count (S1).
- **H9 (low):** `build_pic_layouts.py --check` does not compare `counts` with the manifest (S3).

## Not verified

Positions, sizes and identities against the picture (fidelity audit). Loading and look in gdsjam. Whether the gdsjam viewer
applies the same view-box test as H6. The schematic `at` hints of S4 and the Euler bulge of S5 were not tried.
