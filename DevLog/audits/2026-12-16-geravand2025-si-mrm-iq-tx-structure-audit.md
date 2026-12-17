---
title: "Structure audit: geravand2025-si-mrm-iq-tx (Geravand et al., Nature Photonics 2025, silicon I/Q transmitter with four microring modulators)"
date: 2026-12-16
mode: read-only, fresh context, structure lens (skill pic-layout-reconstruct step j)
---

# Structure audit: geravand2025-si-mrm-iq-tx

Run 2026-12-16. No edits to the chip folder, harness, references or data; no git writes, network or servers. Everything
that writes ran in a scratch copy (not committed). Chip and web files hashed before and after: identical.

## Verdict

No high finding: the drawn layout is connected as the netlist says. Four medium findings to fix before publishing: the ring
and tunable-coupler schematic views mislead (S1), and the checks cannot see a broken or displaced ring (S2), a photodetector
without germanium (S3) or an arm bend at the wrong radius (S4). Eight low findings, seven harness gaps.

## Results

| Item | Evidence | Result |
|---|---|---|
| Determinism | two builds, sha256 | both equal `outputs/layout.gds` byte for byte (3e4ef0b0...), so XOR is 0 on every layer |
| Generator | `netlist_gen.main()` in the copy | byte-equal to `netlist.yaml`: 189 instances, 100 connections, 30 nets |
| Checks | 9 classes | PASS, 0 everywhere |
| Self-test | `checks --selftest` | PASS (143 cases) |
| LVS | strict export | 189 exact, 0 strict findings, 0 errors, nets 30 = 30; fresh manifest byte-equal |
| lyp | `--check`, fresh export | 19 layers in 4 groups; byte-equal |
| Preview | re-rendered | byte-equal to `layout.png` |
| Chip negtests | 27 cases | 27 / 27 caught |
| Core pieces | KLayout merged region | 19, as expected: 1 circuit, 4 rings, 4 drop guides with detector and loop, 4 coupler loops, 4 idle edge couplers, 2 neighbour guides. 14 closed loops |
| Core gaps | space check | none under 199 nm; smallest is the 200 nm ring gap |
| Metal | own extraction M1, VIA1, M2 | 31 islands: 22 d.c. nets, 8 RF nets, 1 cut neighbour pad. One label name per island. No via outside M2 |
| Conductors | `layers.yaml` | M1 and M2 both conductors; HEATER a resistor. No other routing metal |
| Polygons | all layers | at most 3134 vertices, 0 holes |
| Manifest vs GDS | own hierarchy walk | 189 paths, all resolve, each used once; no dangling connection. Unmapped: 13 blocks and the 4 inner loop cells. In no connection: trenches, fill, idle edge couplers, neighbour parts |
| `chip.yaml` counts | GDS, manifest | 109 cells, 189 components, 174 connections: equal |
| Names | lvs.yaml, lyp.yaml, chip.yaml, `design.gdsFile` | consistent (`..._layout_20261217`) |
| Draw order | KLayout, layers sorted as in gdsjam | core visible everywhere; only germanium and grating teeth cover it, by design. No trench over metal or guide |
| Bend radii | layout outline on the die and the three close-ups | tunable-coupler arcs, detector loop, drop corner and the visible part of the arm steps follow the guides. No kink |
| Schematic fit | 19 views | no wire end off its box, electrical wires dashed, optical solid; wires through boxes: S1 |
| `build_pic_layouts.py --check`, ruff check | scripts | 17 chips valid; pass |
| Hygiene | committed files, manifest, GDS strings | no absolute paths, names, e-mail, emoji, DevLog or decision ids; `[atlas: cmp_...]` only in source fields. outputs, references, `.scratch`, `__pycache__` ignored; nothing else to ignore |

### Exceptions in `config/checks.yaml`

| Entry | Reason true? | Needed? |
|---|---|---|
| Bend floor `spiral_end` 1.8 um | yes, measured turns 3.55 / 2.7 / 1.85 | yes (2 findings without it) |
| Global floor 3.55 um | no: no route is that tight (S4) | lower than needed |
| Floating metal, cut pad | yes | yes (1 finding without it) |
| Open ports `nb_outer`, `nb_inner` | yes | yes, used 4 times |
| Etch over core, gratings | yes | yes, 12 cells |
| `port_groups` ring, "a piece of its own" | yes, but not enforced (S2) | yes |
| `over_core` DOPE_C, VIA1 | no, they never touch the core (S7) | no |

### Audit variants

82 broken copies, all 9 classes plus strict LVS on each. 57 fail the checks or strict LVS. The 25 that pass both:

| Escape | Cases | Finding |
|---|---|---|
| Ring cut by 0.1 um / 2 um; ring moved 0.1 um (gaps 0.3 / 0.1) / 0.2 um (touches the drop guide) | 4 | S2 |
| Loop behind the detector, or spiral end, cut by 0.1 um | 2 | S2 |
| Germanium deleted / moved 3 um; ring implant deleted; ring slab deleted | 4 | S3 |
| Arm 3 step redrawn at 40, 10 and 4 um | 3 | S4 |
| Ring heater moved 1, 2, 3 um; ring contacts moved 0.5, 1, 3 um; phase-shifter heater moved 1 um | 7 | H4 |
| Lead names swapped: phase shifters 1 and 2; both leads of photodetector 1 | 2 | H1 |
| Heater lead connection of ring 3 removed from the netlist | 1 | H2 |
| Detector contact heads moved 5 um off their vias | 1 | H5 |
| Trench box over a d.c. pad | 1 | H5 |

Four more pass the checks but fail strict LVS: two gratings of one loop swapped, idle edge couplers swapped, trench columns
swapped, trench column deleted.
Caught as they should be: 5 nm cut in a guide, ring bus and loop; unit moved 1 / 3 / 5 nm; pad labels swapped at one end and at
every end; pad names swapped; lead broken; heater leads bridged; signal to ground at the ring in M2, in M1 and by a stray via; RF
pads bridged; each via of every underpass, ring and detector removed; heater line and leg cut; detector deleted in the GDS and in
the netlist; arms, ring units, phase shifters and couplers swapped; trench, grating and fill over a guide; coupler body cut; net
names, pads and detector contacts exchanged in the netlist.

## Findings

### S1 (medium): schematic views with wires through boxes

| View | Problem |
|---|---|
| Ring 1 to 4 | the arm guide to the combiners runs through the Ge PD box, so the modulated light seems to pass the detector. The input guide runs through the spiral end. The signal wire and the west ground wire lie on each other for most of their length and look like one solid line |
| Coupler 1, 2, 3 | the upper arm runs through the heater box and shares line pieces with the heater arm |
| Coupler 1, 2 | the free input port leaves "3 dB in" as a third output and runs through "Heater" and "3 dB out" |
| Root | for the same reason "Other couplers" reads as a fifth output of the tunable couplers. Grating couplers 1 and 2 sit at free input-side ports |
| Combiners | the second output of the lower combiner runs through the I/Q heater box |

Fix in `netlist_gen.py`, tested in scratch (9 classes at 0, strict LVS 0 findings, these views clean):
1. Draw `tc<i>_up`, `arm<k>_w` and `ra1` as components: `symbol: box`, `ports: {optical: [o1, o2]}`, a `short` such as
   "Upper arm" or "Arm guide", no `schematic: false`; two connections each in place of one with `via`.
2. List `tc<i>_up` and its connections before `tc<i>_ht`.
3. RF connections from the pad to the ring with `route: flow`.
4. `tap1`, `tap2` from the grating coupler to the tunable coupler (drop the swap of ends for `tap`).

Left after the fix: in "Tunable couplers" the two free inputs run along the lower edge of Coupler 3 and one d.c. wire crosses
Coupler 2; in "Other couplers" the wires of gratings 1 and 2 cross a symbol. Try the instance order there, else H6.

### S2 (medium): nothing checks that the rings are whole and 200 nm from both guides

Radius and gap are the stated dimensions of this chip. A ring cut open, moved to gaps of 0.3 and 0.1 um, or joined to the
drop guide passes every class and strict LVS. The same holds for a 0.1 um cut in the loop or the spiral.
Fix: a guard in `build.py` on the merged core, with these counts measured on the variants:

| Layout | Pieces | Closed loops |
|---|---|---|
| As built | 19 | 14 |
| Ring cut / detector loop cut | 19 | 10 |
| Ring touches the drop guide | 15 | 14 |
| Spiral cut | 23 | 14 |

Require 19 pieces, 14 holes and no core gap under 195 nm (now 0; this also stops the moved ring, whose gap falls to 100 nm).
State the make-up of the 19 in the comment and add the four cases as negative tests of the guard.

### S3 (medium): germanium, implant and slab are outside every check

Fix in `checks.yaml` `active.devices`, tested: passes as built, and fails for germanium moved 3 um and for each layer deleted.

    - {cells: '^photodetector', layers: [GE], min_overlap_um: 1.0, reason: "germanium on the guide [paper: p.10]"}
    - {cells: '^ring_modulator', layers: [DOPE], min_overlap_um: 0.4, reason: "p-n junction in the ring [paper: p.12]"}
    - {cells: '^ring_modulator', layers: [SLAB90], min_overlap_um: 0.4, reason: "slab under the ring [measured: microring close-up]"}

Add one negative test that moves the germanium. A 0.5 um shift still passes, because the germanium is wider than the guide.

### S4 (medium): the bend floor lets any corner shrink, and the build shrinks corners silently

- `bends.min_radius_um` is 3.55 for the whole chip, with the detector loop as its reason. That loop is drawn at 4.05 um, the
  tightest bend outside the spiral, and 3.55 um is the first turn of the spiral, which has its own exception. An arm step
  measured at 82.5 um passes when drawn at 4 um.
- `euler.fit_radii` reduces a radius until it fits, down to 3.6 um, and prints nothing. Reduced now: `split1`, `split2` 24.4 to
  22.3; `cb5`, `cb7` 9 to 8.52; `ra2` 9 to 8.65; arm steps 82.5 to 82.09; detector loop 5 to 4.05; `nb_inner` 9 to 6.24. Only
  22 um is written down.

Fix: set `min_radius_um: 4.0` with the loop as reason (tested, passes as built). Add a radius guard in `build.py`: every drawn
corner at least 0.99 of its requested radius, except a list with the radii above and a reason each. Negative test: arm 3 at 10 um.

### S5 (low): the upper via of every photodetector sticks out of its lower metal

VIA1 reaches 1.24 um beyond the M1 plate (4 places, 51 um2; e.g. x 2805.5-2806.8, y 727.1-737.4 um). On the close-up the plate
runs on under the contact head to about 251 px. Fix: `cells.yaml` `photodetector.plate_hi_px` third value 246.0 to 251.0.

### S6 (low): trench opening too close to the detector loop

Gap between the detector loop and the next trench opening at rings 1 to 4: 6.8 / 8.5 / 9.8 / 6.2 um as drawn. On the close-up it
is 18 px = 11 um, and `trench.guide_gap_um` says 10.3. The loop itself fits the close-up, so the columns at rings 1 and 4 look
4-5 um (about 2 die px) too far west. For the fidelity audit: recheck `trenches.columns` x 542.6 and 1495.0.

### S7 (low): reasons that do not match the drawing

- `layers.yaml` `over_core` of DOPE_C and VIA1: overlap with the core is 0. Delete both (tested, `etch` stays 0), so a later
  overlap is reported.
- `layers.yaml` RIM "round every trench opening": the polygon also covers the opening. Say so.
- `checks.yaml`, photodetector M1 "2.1-2.7 um from the guide axis": drawn 2.74 and 2.86 um from the axis, 2.1-2.3 um from the
  guide edge. Write the edge distance, which is what the rule measures.

### S8 (low): scale written into the code

`netlist_gen.py` line 280 divides by `1.922`. Use `geom.len_um_to_px(t.width / 2)`; the scale belongs in `scale.yaml` only.

### S9 (low): `params.md` bend row

"Other corners ... smallest 3.6" is the limit in the code, not the drawing. Write 4.05, and list the reduced radii of S4.

### S10 (low): a count the paper does not state under stated counts

`arm_phase_shifters_drawn_not_the_stated_3` gives "Paper 5, pass" in the LVS report, while the paper names three. Remove it from
`stated_counts`; the conflict is already recorded in `params.md` and `chip.yaml`.

### S11 (low): date and scorecard

All names and `chip.yaml` `date` say 2026-12-17, one day after this build. Right only if published that day. `scorecard.yaml` is
missing (due after acceptance, step j2).

### S12 (low): format

`ruff format --check` would change 10 of 16 files; repository practice, as in the other chips.

## Harness gaps

- **H1 (low, known):** swapped names of two leads pass checks and strict LVS.
- **H2 (medium):** `nets` checks the connections that exist. A device terminal on a labelled net without any connection, and a lead
  in no connection, are not reported. Report both.
- **H3 (medium):** one-port cells and closed rings have no continuity test above 10 nm. Add an expected core piece and hole count to
  `checks.yaml` (S2).
- **H4 (low):** `active` cannot centre a ring: heater and contacts 3 um off still cross it. Needs a maximum offset between the centres.
- **H5 (low):** no via enclosure check (S5), and no check of an etch over metal.
- **H6 (medium, known):** the export does not report wires through boxes or on top of each other (S1).
- **H7 (low):** `at` hints change only the flat schematic, not the views (tried on 38 instances). The skill and the docstring offer
  them without saying so.

## Not verified

Positions and identities against the picture beyond the overlays named above (fidelity audit). gdsjam itself was not run: draw order
judged in KLayout with sorted layers, schematics from the pane renders. The arm steps lie partly under the authors' drawn lines.
