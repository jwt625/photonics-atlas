---
title: "Structure audit: doerr2015-si-dqpsk-rx (Doerr and Chen, ECOC 2010; picture Doerr, Front. Phys. 2015, silicon dual-polarization DQPSK receiver)"
date: 2026-12-15
mode: read-only, fresh context, structure lens (skill pic-layout-reconstruct step j)
---

# Structure audit: doerr2015-si-dqpsk-rx

Run 2026-12-15 from 22:45. No edits to the chip folder, harness, references or data; no git writes, network or servers.
Everything that writes ran in a scratch copy of the chip and harness (`audit_v_str/`, session scratch, not committed).
47 files of the chip and web folders hashed before and after: identical.

## Verdict

Not ready to publish: one high finding. All six grating arms are cut by 1 nm gaps in the merged core, and the build guard
written for exactly this cannot see them (S1). The fix is four lines and was tested. The connectivity is otherwise right: all
8 photodiode lanes and all 14 heater pad pairs trace correctly from the polygons. Three medium findings: the photodiode
pairs are wired back to back, not in series (S2); the lower capacitor plate is kept out of every electrical check (S3); four
kinds of schematic view have wires that miss their port or run through boxes (S4). Four low findings, six harness gaps.

## Results

| Item | Evidence | Result |
|---|---|---|
| Determinism | two builds, sha256 | both builds = `outputs/layout.gds` byte for byte (41cba3ee...), so XOR is 0 on every layer |
| Generator | `netlist_gen.main()` in the scratch copy | byte-equal to `netlist.yaml`: 137 instances, 92 connections, 27 nets |
| Checks | all 9 classes | PASS, 0 everywhere |
| Self-test | `checks --selftest` | PASS (135 cases) |
| LVS | `lvs_export --check`, strict | 135 exact, 2 none (both withheld), 0 strict findings, 0 errors; nets 27 = 27; a fresh export is byte-equal |
| lyp | `lyp --check` | 12 layers in 4 groups, equal to the config |
| Chip negtests | 14 cases | 14 / 14 caught |
| Stated counts | 8 kinds | all equal |
| Manifest vs GDS | own hierarchy walk | 143 instances, no duplicate path, none empty; 135 paths each used once, the other 8 are the blocks. No dangling connection; the only components in no connection are the 4 text and edge marks |
| `chip.yaml` counts | GDS, manifest | 53 cells, 137 components, 146 connections: equal |
| **Core pieces** | KLayout merged region | **7 pieces; 3 after closing 1 nm (S1)**. 3 is right: the network plus the two dropped stubs of the clean-up filters, 0.2 um from their guide |
| Port mates | 130 leaf optical ports | 62 pairs at 0 nm and 0 deg; 6 open = the allowlisted ones |
| Kinks at seams | plan centre lines against port axes | 0.000 deg at all 24 ends of the 12 route cells |
| Curvature | same centre lines | controller arms and diode fans are Euler S-bends without a curvature step. The 19 corners of the other routes are circular arcs, so curvature steps at both ends: declared, from circle fits. No tangent break |
| Guide spacing | KLayout | smallest real gap 0.2 um (clean-up filter), then 1.125 um (tapers of one 2 x 4 coupler) and 3.5 um (port pair of the 1 x 2). No unintended neighbour under 3 um |
| Guide overlaps | merged with count 2 | only the four tapers meeting at the grating (0.03 um2) and two 1 nm slivers |
| Metal | KLayout | smallest distance between nets: M1 4.45 um (photodiode contacts), M2 10.4 um. No via outside its metals; enclosure at least 0.5 um |
| Polygons | all layers | at most 2716 vertices, 0 raw holes; only rectangles, tapers, paths, bends and font glyphs, nothing traced |
| Duplicate cells | leaf cells compared | none |
| Preview | re-rendered from GDS and lyp | pixel-identical to `layout.png` |
| Hygiene | committed text files, manifest, GDS strings | no absolute paths, personal names, DevLog or decision ids, agent or wave names, emoji or non-ASCII. `[atlas: cmp_...]` only in source fields of `params.md` |
| `build_pic_layouts.py --check`, ignore rules, ruff | scripts | valid (14 chips); outputs, references, `.scratch`, `__pycache__` ignored; `ruff check` passes |

### Trace from the merged polygons

| Path | Result |
|---|---|
| Grating to combiners | NW taper and SE taper (through the crossing) to the upper combiner; SW and NE to the lower. Straight through at the crossing. Opposite arms meet, as stated. Joined only when shapes 1 nm apart count as touching (S1) |
| Combiner to 2 x 2 couplers | combiner, filter, coupler 1 to 4, upper and lower guide at each stage |
| Each delay interferometer | coupler 4, 1 x 2 splitter, short and long arm, inputs 3 and 4 of the 2 x 4 coupler |
| 8 photodiode lanes | in each half the 2 x 4 outputs go, outer to inner side of the chip, to photodiodes 1, 3, 4, 2; outputs 1 and 4 feed the outer pair, 2 and 3 the inner pair. 8 / 8 |
| 14 heater pad pairs | 7 pads per row each reach one heater; the far ends all reach the one common net with both pads 8. 14 / 14. Each strip covers its own guide only: 263-264 um (12) and 1513 um (2) |
| Photodiode wiring | signal on pads 3 and 6, bias on pads 2 + 4 and 5 + 7 (S2) |

### Exceptions in `config/checks.yaml`

| Entry | Reason true? | Hides a defect? |
|---|---|---|
| Open ports `mzdi/hybrid` o1, o2 | yes, two of four input tapers unused | no. It is two per interferometer, not four; the four lines printed are these plus the two filter ports |
| Open ports `frontend/filter_u`, `filter_l` o3 | yes, dropped stub | no |
| Bend `wg_ps1`, 10 um | yes for the first corner | yes: it covers the whole cell (S5) |
| Bend `wg_ps_arm`, 26.5 um | yes, drawn 26.76 um | no |
| Bend `cleanup`, 9.5 um | estimate, says so | the cell is outside the smooth check (S5) |
| Etch over core, grating | yes | no, 22.97 um2 in one cell |
| Electrical ports | empty list | no |
| `CAP_BOT` not in `conductors` (`layers.yaml`) | no, see S3 | yes |

### Audit variants (all 9 classes per case)

| Break | Result |
|---|---|
| Via removed: heater tab / common strip / drop to heater 3 / photodiode signal, one or both / bias / pad 1 and 8 frame / lead of photodiode 3 | all caught, metal or nets |
| Labels swapped: both biases / both plate labels / two heater leads | nets 16 / 4 / 2 |
| Pad names swapped / photodiodes 1 and 2 / guides 3 and 4 / couplers 2 and 3 / heaters 2 and 3 | nets 2 / conn 8 + nets 4 / conn 4 / conn 12 / nets 2 |
| **Names of two heater leads swapped (pairs 2 and 3; the two arm heaters)** | **all 0, strict LVS passes: NOT CAUGHT (H3)** |
| Names `sig_a` and `sig_b` leads swapped | all 0, strict LVS fails |
| Photodiode port shifted 0.3 um / 5 nm; hybrid input port moved to its neighbour | optical + ports + conn / ports 4 / ports 1 + conn 2 |
| Photodiode bias terminal moved 60 um to the west | all 0: it still lands on metal of the same net |
| Heater strip 3 or 4.5 um / 5 or 6 um off its guide | all 0 (10 um strip still covers it) / active 6 |
| Whole heater 12 um off / on the twin guide | metal 1 + active 1 / metal 2 + nets 2 |
| Photodiode lead cut by 5 um or 10 nm; each bias lead cut; heater lead, common bar, common strip cut | all caught |
| Photodiode lower metal shifted 3, 12, 20, 40 um | metal + active each time |
| Germanium shifted 3 um / 8 um / deleted | all 0 (silicon body is 7 um wider per side) / active 4 / active 4 |
| Bias finger on the germanium deleted / short between the two contacts | active 4 / metal 2 |
| Neck of the plate cut / upper plate deleted / lower plate deleted | metal 2 / nets 4 / **all 0, only strict LVS fails (S3)** |
| Guide cut by 2 nm | optical 1 + conn 2 |
| Block moved 1 nm / 5 nm | all 0 (strict LVS fails) / ports 8 |
| **Second corner of `wg_ps1` drawn at 10 um instead of 42 um, rebuilt** | **all 0, build guard passes: NOT CAUGHT (S5)** |
| **The published GDS itself: 8 gaps of 1 nm across guides** | **all 0: NOT CAUGHT (S1, H1)** |

## Findings

### S1 (high): the merged core is cut at eight 45 degree joints

Eight 1 nm slits run across the full 0.5 um guide width:

| Joint | um | px |
|---|---|---|
| Crossing, four faces | (1525.88, 989.49), (1532.95, 989.49), (1525.88, 982.41), (1532.95, 982.41) | (872, 582.6), (876, 582.6), (872, 586.6), (876, 586.6) |
| Upper combiner, both inputs | (1171.52, 1585.07), (1174.34, 1582.24) | (669.4, 242.2), (671.1, 243.9) |
| Lower combiner, both inputs | (1171.52, 386.83), (1174.34, 389.66) | (669.4, 927.0), (671.1, 925.3) |

So no grating arm reaches a combiner in the drawn silicon, and the crossing is an island. Cause: at 45 deg the face corners
of the two cells are rounded to the 1 nm grid separately and land 1 nm apart, although the ports mate at 0 nm.
`core_guard` in `build.py` says it finds "slits at cell seams that the check classes do not see", but it only reports edges of
at least 1 um (`EDGE_UM = 1.0`). Guide faces are 0.5 um, so it can never report a cut guide.

Fix, tested in scratch:
1. `cells/wg.py` `route()`: move the first and last drawn point 2 nm outwards along the port axis when that axis is not a
   multiple of 90 deg; keep the ports where they are.
2. `build.py`: `EDGE_UM = 0.4`. Alone, this stops the present build with the eight gaps listed.

With both: 3 core pieces, no 1 nm gap, build guard and all 9 check classes pass. Also state the expected count (3 pieces) in
the guard, and add a negative test of the guard.

### S2 (medium): photodiode pairs are connected back to back, not in series

The paper says "two pairs of Ge p-i-n photodiodes (PDs) connected in series with bias controls" (ECOC 2010 p.2). In a series
pair the signal node joins the n side of one diode to the p side of the other. In the drawing all 8 diodes have the bias on
the germanium and the signal on the silicon beside it:

| Diode | On the germanium | On the silicon |
|---|---|---|
| 1 / 3 | bias, pads 2 + 4 | signal, pad 3 / 6 |
| 2 / 4 | bias, pads 5 + 7 | signal, pad 3 / 6 |

So the signal node joins two like terminals and one diode of each pair would be forward biased. The contact plan is marked
assumed, but the stated series connection excludes it. No check reads polarity.
Fix: in `photodiode(kind="edge")` swap the roles: signal tab to the germanium finger (around the west end), bias from the east
to the two side strips. Update the docstring, the "Photodiode contacts" row of `params.md` and the comments in `cells.yaml`.
Not tested. If the plan is not redrawn, say in `params.md` and in the diode description that polarity is not represented.

### S3 (medium): the lower capacitor plate is outside every electrical check

`layers.yaml` calls `CAP_BOT` "a capacitor plate inside one device, not wiring". But it is wiring: the netlist connects pads 1
and 8 to it through the M1 necks. Every overlap with another conductor, per half (the halves are mirror images):

| Overlap | Net | Area (um2) | Via drawn there |
|---|---|---|---|
| M1 neck of pad 1 / pad 8 | plate_west / plate_east | 944 / 941 | none |
| M2 upper plate, its tabs, pads 2 and 4 | bias_west | 242 663 | one VIA1 box, pad 4 edge |
| M2 upper plate, its tabs, pads 5 and 7 | bias_east | 246 592 | two VIA1 boxes, pad 5 and 7 edges |
| M1 under pad 2 / 4 / 5 / 7 | bias_west, bias_west, bias_east, bias_east | 186 / 1318 / 1326 / 1318 | VIA1 at 4, 5, 7 |

No overlap with heaters, waveguides or germanium.
- If VIA1 is taken to contact the plate, the checker reports bias_west and bias_east shorted, in both halves (run).
- If the plate is a conductor touching M1 only at the necks, plate_west and plate_east are one net (run). They carry two names
  now, although they are one piece of metal.
- If it touches M1 at every overlap, all four nets join: both biases and the ground.

The same M1-over-plate overlap therefore means "connected" at pads 1 and 8 and "isolated" at pads 2, 4, 5 and 7, with nothing
drawn to tell them apart. The plate can be deleted or moved with the metal and nets checks at 0.
The text in `params.md` is honest about pads 2, 4, 5 and 7; the layer comment is not.

Fix: add a small contact layer (83/0) inside the two neck overlaps; declare `CAP_BOT` a conductor with the via pair
`[CAP_BOT, <contact>, M1]`; use one net name `plate` per half (25 nets in total); rewrite the layer comment; add a negative
test that puts a contact under pad 4 (must report a short). In the trial the only finding left was the double name.

### S4 (medium): schematic views

All 9 views were rendered with `--pane` and looked at, the four dense ones and the coupler view also at full size. Text sizes meet the target (at
least 9.0 / 7.2 px). Nothing is missing from the connections, but several read wrongly:

| View | Problem |
|---|---|
| Heater wiring | 8 of 14 lead wires end in empty space: 2 beside the "Coupler" port and 6 beside "Pol. control", because the port box is narrower than its wires. The wire of L4 runs through U6 and COM; the wire of U4 runs through L7 |
| Photodiodes, upper and lower | the bias wires of P4 and P7 run on top of each other along one line for most of the width, so the two bias supplies look shorted. They also pass behind P5 and P8. Wires strike the names P2 to P7; the name PD2 touches a wire |
| Pol. control | both optical guides run through the box of heater PS2 U, and one runs along a grey heater wire. Wires stop short of all 8 heater boxes and strike their names |
| Coupler | two heaters are named "H U" and two "H L"; wires stop short of the boxes |
| Root | the wire from "Heater wiring" to the upper delay block runs through "Pol. control" and its count text |
| Delay, upper and lower | clean. The heater wire stops short of the box |
| Text | three of four boxes say only "Text" |

Fix, chip side: `at` hints that put the controller heaters above and below the coupler row, the photodiode pads in one row in
pad order, and the two heater pad rows on separate sides; `short` names such as "Arm W U", "Arm X U", "BELL", "LABS", "Line 2".
Harness side: H5.

### S5 (low): bend exceptions wider than their reason

- `wg_ps1`: the 10 um floor is for the corner after the filter, but it also frees the second corner (42 um). Drawn at 10 um it
  passes the build guard and all checks. Fix: draw the sharp corner as its own cell, or compare every corner in `radius_guard`
  with a listed radius.
- The filter stub is a circular arc with an estimated radius. The rule allows circular arcs only where measured; use an Euler
  bend. `bends.smooth.cells` is `^wg_`, so this bend gets no kink check: use `^(wg_|cleanup)`.

### S6 (low): germanium limit looser than the drawing

The germanium is compared with the silicon body, which is 7 um wider on each side, so a 3 um shift passes. The reason text
reads as if the 7.5 um limit centred it. Say so in the reason; a centring limit needs H4.

### S7 (low): wording

`cells/euler.py` line 14 says "Same module as in the InP filter reconstruction of this project". Remove the project reference.

### S8 (low): format

`ruff format --check` would change 8 of 15 files; repository practice, as in the other chips.

## Harness gaps

- **H1 (high, new as a check):** no class merges the core and counts pieces. The optical check probes 10 nm inside each face
  and the conn check joins by port, so a 1 nm cut at a seam passes everything. Add a core gap check (gap under 10 nm with
  facing edges of at least 0.4 um), with this layout as the self-test case, and run it over the other chips.
- **H2 (medium, new):** `Variant.shift_layer` and `Variant.move` call `kdb.DTrans(dx, dy)`. With two integers KLayout reads
  this as (rotation, mirror): `shift_layer(cell, layer, 0, 12)` mirrors the shapes and does not shift them, with no error. A
  symmetric cell is then unchanged and the case looks "not caught"; an asymmetric one can be "caught" for the wrong reason.
  Use `kdb.DTrans(kdb.DVector(dx, dy))`. No committed chip test passes integers (searched); this chip's tests use floats.
- **H3 (low, known from the rombouts2025 audit):** swapped names of two metal leads pass checks and strict LVS.
- **H4 (medium, partly known):** `active` compares only with the waveguide core. It needs a target layer (contact on
  germanium) and a maximum offset. No class knows diode polarity (S2).
- **H5 (medium, known):** the schematic router does not report wires through boxes, wires on top of each other, or wire ends
  that miss their port.
- **H6 (low):** a drawn layer that overlaps conductors but is not declared one gets no notice. Print it as a warning.

## Not verified

Positions, sizes and identities against the picture (fidelity audit). The redrawn contact plan of S2. The look in gdsjam
itself: judged from the lyp and the KLayout preview. The other chips were not checked for H1.
