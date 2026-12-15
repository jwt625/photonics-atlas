---
title: "Structure audit: rombouts2025-inp-8x8-bs-switch (Rombouts et al., J. Lightwave Technol. 2025, O-band InP 8 x 8 SOA switch)"
date: 2026-12-14
mode: read-only, fresh context, structure lens (skill pic-layout-reconstruct step j)
---

# Structure audit: rombouts2025-inp-8x8-bs-switch

Run 2026-12-14 from 23:10. No edits to the chip folder, harness, references or data; no git writes, network or servers.
Everything that writes ran in a scratch copy of the chip and harness (`audit_rom_str/`, session scratch, not committed).
189 files of the chip and web folders hashed before and after: identical.

## Verdict

No high finding. The connectivity is right: all 48 paths, traced from the polygons, match the table in `params.md`.
Three medium findings: two guides run 0.56 um apart where the picture does not ask for it (S1), the bend exception
grants itself to any new tight bend (S2), and the shuffle and pad schematic views are not readable or draw wires that
end beside their port (S3). Five low findings. Seven harness gaps, four of them new.

## Results

| Item | Evidence | Result |
|---|---|---|
| Determinism | two builds, sha256 | build a = build b = `outputs/layout.gds` byte for byte (7209ff52...), so XOR is 0 on every layer |
| Generator | `netlist_gen.main()` in the scratch copy | byte-equal to `netlist.yaml`: 2123 instances, 1334 connections |
| Checks | all 9 classes | PASS, 0 everywhere |
| Self-test | `checks --selftest` | PASS (135 cases) |
| LVS | `lvs_export --check`, strict | 2084 exact, 39 none (all withheld), 0 findings, 0 errors; nets 54 = 54 |
| lyp | `lyp --check` | 7 layers, equal to the config |
| Chip negtests | `--gds` scratch build | 17 / 17 caught |
| Counts from polygons | shapes only, no manifest | 8 booster and 46 gate SOA sections, 42 splitter and 56 combiner MMIs (by which side the port pair faces), 531 crossings, 59 pad openings: all as stated |
| 54 leads | merged metal | 59 islands: 54 hold exactly one SOA bar, one pad and one label; 5 are pads alone |
| Paths | end faces matched, straight through at every crossing | 48 paths, equal to the table for all 8 inputs, including the 6 without a gate SOA. Every crossing is used by a full path. 2 branches of input 1 end on the die. The combiner input order, output 3 included, matches `params.md` |
| Joints | 4456 mated faces | all at 0 nm; every MMI has 3 guides, at 0 and +-2 um |
| Net names | traced path of each SOA against the label on its island | 54 / 54 agree |
| Guide overlaps | all shape pairs | 0; merged area = sum of the shapes |
| Core pieces | KLayout region | 5 = main network + 4 unconnected SOAs; still 5 after closing gaps of 2, 5, 10, 50 and 100 nm |
| Guide spacing | KLayout, shapely | one pair under 1 um (S1); next 1.93-2.0 um (the two arms of one MMI), then 4 um between neighbouring crossings. The 10 hits under 0.1 um are the acute corners of the 5 slanted crossings |
| Crossing angles | polygon faces | 505 at 90 deg, 21 at 89.5, 5 at 71.8 (path 2 to 2 over five guides) |
| Grid | instance transforms | 0 rotated off-axis or scaled instances; dbu 1 nm |
| Metal spacing | KLayout | 6.0 um between nets; one same-net notch of 2 um at px (516, 963), lead of path 7 to 7 (harmless) |
| SOA contacts | polygons | 54 / 54 centred on the guide over the full length; no other guide crosses under one |
| Manifest vs GDS | own hierarchy walk | 2103 instances, all named, no duplicate path; 2084 exact paths each once, the other 19 are the blocks. No dangling connection |
| `chip.yaml` counts | GDS, manifest | 1392 cells, 2123 components, 2668 connections: equal |
| Polygons | all layers | at most 2892 vertices; 0 holes, 0 keyholes |
| Draw order | layers.yaml, lyp, preview | metal hatched, die outline hollow. The frame line (solid) covers 3 um of each facet guide, by design |
| Preview | re-rendered from GDS and lyp | pixel-identical to `layout.png` |
| Hygiene | committed text files, manifest, lyp, GDS strings | no absolute paths, personal names, DevLog or decision ids, emoji. Non-ASCII only in the quoted copyright sign. `[atlas: cmp_...]` tags only in source fields of params.md and the netlist, none in the manifest |
| `chip.yaml` | `build_pic_layouts.py --check` | valid (13 chips) |
| Ignore rules | `git check-ignore` | `.scratch/`, `outputs/`, `references/`, `__pycache__/` ignored |
| ruff | `ruff check`, `ruff format --check` | check passes; format would change 8 of 14 files (S8) |

### Audit variants (all 9 classes per case)

| Break | Result |
|---|---|
| Names of two guides in the shuffle bundle swapped (3 to 6, 3 to 7) | conn 2 |
| The same two guides physically swapped (they cross without a crossing cell) | wg 5, optical 2, bends 2, conn 1 |
| All guide and SOA names of paths 3 to 6 and 3 to 7 swapped | conn 55, nets 2 |
| Crossing replaced by a bar, both ways | conn 1 + bends 1 each |
| Crossing with one guide missing / crossing deleted / two crossing names swapped | optical 2 + conn 1 / ports 4 + conn 1 / conn 14 |
| Lead cut by 5 um / by 10 nm | metal 1 + nets 1 / metal 2 + nets 1 |
| Two pad names swapped / two labels swapped / used pad and free pad swapped | nets 2 / nets 2 / nets 1 |
| **Two lead names swapped** | **all 0, strict LVS passes: NOT CAUGHT (H3)** |
| SOA contact shifted 20.5 um or 30 um | active 1 |
| SOA contact shifted 15 um or 19 um (bar half width is 20) | all 0 (S5) |
| Gate SOA cut to half: whole cell / metal and active / metal only | optical + metal + conn / metal / metal (the lead is left hanging) |
| **Gate SOA contact 40 um long at the lead end, rest missing** | **all 0: NOT CAUGHT (H4)** |
| **Active section halved, or missing** | **all 0, strict LVS passes when missing: NOT CAUGHT (H4)** |
| Lead deleted, with or without its label; unconnected SOA too | metal 2, nets 1 |
| Used pad deleted / free pad deleted | metal 1 / all 0, but strict LVS fails |
| Guide / open stub / facet guide / MMI / SOA deleted | ports + conn (MMI also optical) |
| Guide cut by 2 nm or 1 um | optical 1, conn 1 |
| Block `split4` moved by 1-2 nm / 5 nm / 50 nm | all 0 (H6) / ports 14 / ports 14 + conn 7 |
| Metal bridge between two leads / metal box 3 um from a lead | metal 1 (short) / metal 1 (spacing) |
| **Two shuffle corners of path 2 to 3 set to 45 and 40 um, rebuilt** | **all 0: NOT CAUGHT (S2)** |

## Findings

### S1 (medium): guides of paths 2 to 5 and 2 to 6 run 0.56 um apart

At px (698, 282), `i2o5_w1` and `i2o6_w2` come within 0.56 um edge to edge, and stay under 2 um for about 4 px (17 um)
of height. Two 2 um guides that close would couple, and on screen they look like a crossing. The cause is two S-bends
whose runs overlap (x 724-680 and 718-672 px). The picture blurs the spot, so it does not fix this gap.
All check classes pass (H1).
Fix: move the S-bend of path 2 to 6 right by 4 px, `[722, 274.3], [676, 300]`. This is inside the +-4 px stated for
bends. Tested in scratch: the gap becomes 13.5 um, the next guide stays 19 um away, checks PASS. Compare it with the
crop before accepting.

### S2 (medium): the 38 um bend floor is self-granting

`plan.py` names a route cell `tight_*` whenever its radius is below 100 um, and `checks.yaml` exempts every `tight_*`
cell. So any new bend between 38 and 100 um excepts itself. Shown: two shuffle corners that fit 100 um were set to 45
and 40 um, and the rebuild passes every class with one more exempted cell. The 100 um floor only holds for cells that
already meet it.
The three entries are also broader than what is drawn:

| Group | Cells | Smallest drawn (um) |
|---|---|---|
| Splitter trees | 28 | 41.6 |
| Combiner fans, output 1 / outputs 2 to 8 | 2 / 14 | 87.2 / 50.0 |
| Facet guide of output 1 | 1 | 74.8 |
| Combiner stub (6 to 1) | 1 | 45.0 |
| Paths: splitter to gate or first crossing | 44 | 40.0 |
| Paths: gate to shuffle or combiner | 22 | 45.2 |
| Paths: between crossings, and open ends | 22 | 42.1 |
| Paths: last crossing to combiner | 44 | 43.3 (most are 71.3) |
| Paths: crossing to gate | 1 | 60.8 |

Fix: list the tight cells in the config (by id or a narrow regex per group) with the group's drawn minimum, and let
`build.py` stop when a route goes below 100 um without being listed. Splitting the combiner group and raising the
floors to 41 / 49.5 / 74 / 44.5 / 39.9 was tested: 0 findings. Add a negtest: a shuffle corner at 45 um must fail.

### S3 (medium): shuffle and pad schematic views

All 81 views render and each is linked once; 789 devices are drawn once each. 36 pane images were looked at.
- **Unreadable:** `shuffle`, `shuffle_1` to `shuffle_4` fit at 5.7, 5.7, 6.9, 7.1 and 8.2 px main text (target 9) and
  4.5-6.5 px secondary (target 7). They are a chain of boxes padded to 3:1: most of the pane is empty and the wires
  strike every box name. `shuffle_5` meets the size but has the same struck boxes.
- **"Input 2 gates" box (builder's report confirmed):** in `fabric` it sits right of the shuffle, and all guides from
  the shuffle to the outputs run through its name. It belongs in the gate column.
- **Wires that end in empty space (new):** in `metal` and all 8 `pads_i*` views 2 to 5 wire ends stop beside the
  "Switch paths" port, because the port box is narrower than its wire fan. Those leads read as unconnected.
- **Wires through pads:** `pads_i1`, `pads_i4`, `pads_i6`, `pads_i8`; in `metal` through "Input 5 pads" and "Input 8 pads".
- A bounding-box test flags 56 of 81 views. In the crossing views most hits are a guide passing a neighbour's small X;
  those views are dense but can be followed.

Fix, chip side: an `at` hint for the input 2 gates; group the shuffle so that no view chains more than about 4 boxes,
or wrap the chain into two rows. Harness side: H5.

### S4 (low): eight open stubs leave their MMI with a 9.5 degree kink

`i1o3`, `i1o4`, `i6o4`, `i7o4`, `i8o4`, `i6o5`, `i7o5` and `i8o5` stubs are one straight slanted line from the combiner
port. The port axis is horizontal, so there is a 9.47 deg tangent break at the seam, and the guide is 1.973 um wide.
All other seams turn by at most 0.51 deg. The skill allows no tangent break at seams.
Fix: start each stub with an arc or S-bend tangent to the port. The bend check does not see it (H2).

### S5 (low): check limits looser than the drawing

- `active` `min_overlap_um` 1.0: the contact may sit 19 um off the guide. The drawn overlap is the full 2.0 um. Raising
  the limit to 2.0 still allows 19 um; a centring limit needs a harness option (H4).
- `plan.py` accepts crossings down to 30 deg. The smallest drawn is 71.8 deg; use 60 deg.

### S6 (low): duplicate unit cells

12 cells repeat the geometry of another: crossings with the two guides or directions exchanged (4 + 5 + 2 cells for three
shapes), and SOAs that differ only in where the lead lands (500 um: 4 cells, 300 um: 2). Names carry raw parameters
(`crossing_A180p511556_A270`). No error. Optional: normalise the crossing angles to 0-180 deg.

### S7 (low): facet guides pass the die edge

The slanted input guides end perpendicular to their own axis, so a corner sticks out of the die box by up to 0.09 um
(0.27 um2 in total). Fix: clip at the die edge, or ignore.

### S8 (low): format and dates

`ruff format --check` would change 8 of 14 files; repository practice, as in the other chips. `chip.yaml` `date` and the
three file names say 2026-12-15, `lvs.yaml` `generated_at` 2026-12-14: correct only if published on 2026-12-15.

## Harness gaps

- **H1 (medium, new):** no class checks the spacing between guides. Two guides 0.56 um apart pass. Add a
  `wg_min_spacing_um` check that skips arms of one device.
- **H2 (medium, new):** `bends.smooth` works inside a cell. A route that meets its port at an angle passes when the port
  orientation is taken from the device. Compare the first and last segment of each route with its port axis.
- **H3 (low, new):** swapped lead instance names pass checks and strict LVS. The `via` of an electrical connection is
  not checked against the metal island it lies on, as `conn` does for guides.
- **H4 (medium, first part known from the catalalahoz2026 audit):** `active` checks one overlap, not the length along
  the guide or the centring, and a missing SOA layer passes everything. Add a minimum length, a maximum offset and a
  required layer per device.
- **H5 (medium, partly known):** the schematic router has no count of wires through boxes, no check that a wire end
  touches its port, and prints views below the 9 / 7 px target without a warning.
- **H6 (low, known):** block shifts of 1 to 2 nm pass every class. Not present here (all joints at 0 nm).
- **H7 (low, new):** a free pad with no label can be deleted with all classes at 0; strict LVS catches it.

## Not verified

Positions, sizes and identities against the picture and the paper (fidelity audit); only the crop at S1 was looked at.
The look in gdsjam itself: judged from layer order, the lyp and the KLayout preview. 45 of the 81 schematic panes were
covered by the bounding-box test and the printed fit values only.
