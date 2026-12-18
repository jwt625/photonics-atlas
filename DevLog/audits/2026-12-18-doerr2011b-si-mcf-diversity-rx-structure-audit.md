---
title: "Structure audit: doerr2011b-si-mcf-diversity-rx (Doerr and Taunay, IEEE Photon. Technol. Lett. 2011, silicon seven-core-fibre diversity receiver)"
date: 2026-12-18
mode: read-only, fresh context, structure lens (skill pic-layout-reconstruct step j)
---

# Structure audit: doerr2011b-si-mcf-diversity-rx

Run 2026-12-18. No edits to the chip folder, harness, references or data; no git writes, network or servers. Builds, negative
tests, LVS exports and config experiments ran on copies in a scratch folder (not committed). Chip folder and web files hashed
before and after (37 files): identical.

## Verdict

No high finding. The drawn layout is connected as the netlist says, the capacitor stack is the right way up, and the published
names agree. Two medium findings to fix before publishing: the bend floor lets any route shrink to about 23.5 um (S1), and nothing
checks that a heater sits on its arm (S2). Four low findings. The builder's two harness-gap claims are true but neither is a
silent gap: each case already fails another class.

## Results

| Item | Evidence | Result |
|---|---|---|
| Determinism | two builds into scratch, sha256 | both equal `outputs/layout.gds` byte for byte (db7d3c6e...), so XOR is 0 on every layer |
| Build log | both builds | 112 seams, core 7 pieces / 28 loops / no gap under 1 um, 84 corners at their radius, 28 heater ends inside their metal |
| Generator | `netlist_gen.main()` in a package copy | byte-equal to `netlist.yaml`: 227 instances, 159 connections |
| Checks | 9 classes | PASS, 0 everywhere |
| Self-test | `checks --selftest` | PASS (143 cases) |
| Chip negtests | 20 cases + guard cases g0-g8 | 20 / 20 caught; guards 9 / 9 as expected |
| LVS | `lvs_export --check`; fresh export in a copy | 226 exact + 1 withheld, strict findings 0, errors 0; stated counts 7 / 14 / 14 ok; nets 30 = 30; `clear_wires` 0 findings in 30 views. Fresh manifest, `golden_paths.json` and `report.md` byte-equal |
| Manifest vs GDS | own walk of the GDS tree | 245 instance paths, all named; 226 manifest paths resolve, each used once; unmapped are the 19 block instances only. Instance names = netlist ids (the demultiplexer parts as `/te1/split` for `te1_split`, matched exact). Withheld `mark` (die text) not in the GDS. 274 manifest connections = 159 netlist connections + 115 `via` legs |
| Seams | merged WG, KLayout | 7 pieces, 28 holes, as `guards.py` states; raw area = merged area (208589 um2), so no shape is drawn twice; no core width under 0.55 um (98 tapers at 0.6 um by design); 196 zero-distance notch pairs are the acute corners where the 0.6 um MMI tapers meet the MMI faces, by design |
| Seam tangents | all 280 leaf optical ports in the built cell | 140 mated pairs, every port mated; worst deviation from antiparallel 0.019 deg (2 x 2 output to its S-bend) |
| Bends | centre lines from the code, 3-point radius per vertex | fan corners 30.000 um, U-turns 40, arms 80.2-82.9; at most 0.5 deg per vertex. The checks' 29.351 um (tm7_in) is the polygon-rebuild estimate, 2.2 % low (S6) |
| Zoom renders | demultiplexer with heater and bar, outer U-turn corners, grating fan | smooth Euler corners and S-bends, no kink, no jog at a seam |
| Layers | `layers.yaml`, area over the merged core | GRATING (etch) only inside the 7 grating cells, 0 um2 outside the core; GE 2352, HEATER 3752, M1 1680, M2 30672 um2 over the core, each with an `over_core` reason; VIA1 0 um2 over the core (S5); no holes on any layer; largest polygon 1086 vertices |
| Conductors | `layers.yaml` `connectivity` | M2 and M1 conductors, VIA1 between them, HEATER a resistor; PADOPEN and GE are not routing metal. Every routing metal is a conductor, so a hidden short shows (variants c1, c2, c3) |
| Capacitor stack | GDS and 8x crops of both bar ends on the photograph | M2 ground bar on top of the M1 bias plate. On the photograph the ground leads run straight into the bright bar (same metal), the bias lines stop short of it at a dark tab, and the PD Bias lines end in bright via squares inside dark frames beyond both bar ends: the lower metal is the plate, the upper the ground bar, as drawn. Pad row G S G ... G (15 ground, 14 signal) at 125 um, ground pads to the bar. A layout/picture overlay of the right end (photodiodes 12-14) matches lines, tabs and pads |
| Schematic | `schematic --png --pane`, `--clashes` | 30 views (root, gc, te, tm, 14 demultiplexers, rx, rx1-rx7, capacitor, heat, heat_te, heat_tm); all fit lines at or above 9 / 7 px; w:h 0.68-3.00; clashes 0 in 30 views. Root, TE 1, TM 1 (pane), receivers (pane), PD 1-2, capacitor, TE pads (pane) viewed: electrical wires dashed, optical solid. In the manifest the 59 wires that carry a metal line are all dashed and the 56 that carry a waveguide all solid. No separate drawing netlist (no `netlist_schematic.yaml`), so the doerr2015 build guard is not needed |
| lyp | `lyp --check`, fresh export | 10 layers in 3 groups, byte-equal. M2 and HEATER I5, M1 I9 (light hatches), PADOPEN and DIE outline, NET_LABEL hidden |
| Preview | re-rendered from the scratch build | byte-equal to `app/static/.../layout.png` (1600 x 641) |
| `chip.yaml` | `build_pic_layouts.py --check`; counts against build and manifest | 19 chips valid; cells 130, components 227, connections 274 all equal |
| Published names | lvs.yaml, lyp.yaml, manifest `design.gdsFile`, chip.yaml `files`, dates | all `doerr2011b-si-mcf-diversity-rx_layout_20261218.*`; `generated_at` and `date` 2026-12-18 |
| Hygiene | 26 committed chip files, manifest, lyp, GDS strings, web images | no absolute paths, personal data, e-mail, emoji, DevLog or decision ids, agent names. `[atlas: cmp_...]` tags only in `params.md` source columns (allowed). One non-ASCII character: the copyright sign in `params.md`. PNG holds only the KLayout cell and rect text; JPEG has no EXIF |

### Audit variants

62 broken or rebuilt GDS copies: 51 edits of the built GDS run through all 9 classes, the core guard and a strict LVS export in a
chip copy; 6 more heater, germanium and bend edits through the 9 classes; 5 builds of a code copy without block port exports.

Caught as they should be:

| Edit | Caught by |
|---|---|
| Photodiode contact vias removed (all, or the signal side only); one capacitor tab via removed; left or both plate frame vias removed; TE heater-end vias removed | metal and / or nets |
| VIA1 in the middle of the capacitor; M2 bridge from bias line 5 to the bar; capacitor drawn upside down (M1 and M2 swapped) | metal (SHORT) |
| Label sig1 moved to pad 2; labels sig1 and gnd swapped; label pd_bias deleted | metal / nets |
| Names swapped: GSG pads s1 / g1, signal pads s1 / s2, signal lines 3 / 4, heater leads, heater pads, photodiodes 3 / 4, gratings 3 / 5 | nets or conn, and strict LVS (2 findings each) |
| Grating 4 moved 2 nm; rx block moved 1 nm; photodiode 5 moved 0.5 um; tm6 moved 3 um; photodiode 5 turned 180 deg (contacts swapped) | wg / ports / conn / nets |
| Heaters moved 3 or 4 um south, 30 um along the arm; heater deleted; heater lands and vias moved 20 um | metal (heater contact) or active |
| Photodiode contacts moved 1, 2, 3 um or 10 um along; germanium deleted | ports, nets, active |
| Cuts: upper arm, phase-shifter arm, 2 x 2 body, grating guide (0.1 um and 5 nm), photodiode body | optical, wg, conn, core guard |
| Route te2_n deleted; heater lead, ground lead, bias line deleted; bias line cut; heater leads bridged | optical / conn / metal / nets, LVS exit 1 |
| 2 deg kink in route te5_n | bends (tangent break), wg, conn |

Pass all 9 classes:

| Escape | Finding |
|---|---|
| Route te4_s U-turns redrawn at 26 um and at 36 um (drawn 40); fan route te3_in at 24 um (drawn 30) | S1 |
| TE heaters moved 3, 4, 5 um north (the 5 um copy covers 29 % of the arm it covered as built) | S2 |
| Germanium moved 6 or 9 um along the guide (one third off the silicon body at 9 um), 3 um north | S4 |
| M1 box joining the plate to ground lead 5 without a via | correct: no via, no short |

## Findings

### S1 (medium): the bend floor lets every route shrink to about 23.5 um

`checks.yaml` `bends.min_radius_um` is 25 with `smooth.radius_tolerance` 0.06, so the smooth check accepts a centre-line radius
down to 23.5 um on every route. The drawn corners are 30 um (fan), 40 um (U-turns) and 80-83 um (arms). Fan route te3_in redrawn at
24 um (checks read 23.7) and U-turn te4_s redrawn at 26 um (read 25.5) and 36 um pass every class. The bend table does not help:
it prints the `min_bend_radius` cell info written at build time (still 30.00 / 40.00 for the redrawn copies), not the geometry.
`guards.radius_guard` only compares the radius the code asks for with the radius the code draws; it never sees the GDS.

Fix in `config/checks.yaml`, tested on a config copy (built layout passes; 24 um fan, 26 and 36 um U-turn and the 2 deg kink fail):

    bends:
      min_radius_um: 30.0              # [measured: build] fan corners drawn at 30 um, the smallest on the chip
      exceptions:
        - {cell: '^t[em]\d_(n|s)$', min_radius_um: 40.0, reason: "output U-turns and lane corners drawn at 40 um [estimate: 30-55]"}
        - {cell: '^(arm_up|phase_shifter)_t[em]$', min_radius_um: 75.0, reason: "arm S-bends drawn at 80.2-82.9 um; the check reads the lower arms up to 6.4 % low (75.06 um)"}

Keep `radius_tolerance` 0.06 (the check reads the lower arms 6.4 % low, so an 80 um arm floor fails the built layout). Add two
negative tests: te3_in at 26 um and te4_s at 36 um, both `bends`. Update the `min_radius_um` comment and `cells.yaml`
`waveguide.min_radius_um` reason accordingly. The two cell entries print "exempts nothing (stale entry?)" because they raise the
floor (H3).

### S2 (medium): nothing checks that a heater sits on its arm

The `active` rule for `phase_shifter_t[em]` (HEATER, `min_overlap_um` 1.0) passes when any part of the heater crosses the guide by
1 um. The lower arm is curved, so a heater moved north keeps crossing it on the sloped parts: TE heaters moved 3, 4 and 5 um north
pass all classes. At 5 um the heater line (8 um wide) no longer covers the arm at its trough, and the heater-over-core area falls
from 272 to 78 um2 per cell. Moves to the south are caught today only because each tab ends at its via centre (S3): the via
loses contact. The skill lists heater centring as a `guards.py` item.

Fix: a `heater_guard` part on the GDS in `guards.py`, run from `build.py` after the core guard: for each `phase_shifter_t[em]`
cell, shrink the HEATER region by (width / 2 - 1.0) um (keeps a 2 um centre strip) and require its overlap with the cell's WG to be
at least 0.95 of the as-built value (272.3 um2 TE; read TM the same way), or equivalently the heater centre line within 1 um of
the arm centre line over 95 % of its length. Negative tests: heaters 2 um north and 2 um south (both must fail the guard
independently of the via contact).

### S3 (low): every heater-end via hangs half off its heater

The heater tab (`devices.phase_shifter`, `tabs = box(..., q[1], ..., p[1])`) ends at the via centre, so each of the 28 heater-end
vias (6 x 6 um) overlaps HEATER by exactly 50 %; the other half sits on the M2 land only. `heater_guard` checks the via against
the metal above (bar, lead tip) but not against the heater below. Fix: run the tab to `p[1] + via_um / 2 + 1.0` (1 um enclosure)
and add to `heater_guard` that each heater-end via lies inside HEATER with at least 1 um margin, with a negative case. Do S2 at the
same time: after this fix a 3 um southward move no longer breaks the via contact, and only the S2 guard catches it.

### S4 (low): germanium is not tied to the photodiode body

The `active` GE rule (`min_overlap_um` 4.0 over the core) passes germanium moved 6 or 9 um along the guide, where up to a third of
the 21 um germanium leaves the 25 um silicon body and sits on the taper start (56 of 168 um2 outside the body at 9 um). Fix: a
guard that the photodiode cell's GE lies inside the body box (`photodiode.body_um`) with at least 1 um margin, and a negative test
moving it 3 um along the guide.

### S5 (low): stale `over_core` on VIA1

`layers.yaml` VIA1 has `over_core: "photodiode contact vias and heater-end vias above the guide"`, but no via touches the core:
the photodiode vias sit 14.8-17.8 um from the lane axis, outside the 16 um body, and the heater vias north of the arm. With the
reason in place a future via over a guide is not reported. Fix: delete the `over_core` key of VIA1; tested on a config copy,
`etch` stays 0 and all 9 classes pass.

### S6 (low): `params.md` smallest bend

"Smallest drawn bend 29.35 um centre-line radius (TM guide 7 fan) [measured: build]": the drawn centre line is 30.000 um at every
fan corner; 29.35 um is the check's reading from the polygon, 2.2 % low. Write "30.0 um drawn (fan corners); the bend check reads
29.35 um". After S1, list the three floors.

## Builder's harness-gap claims

| Claim | Test | Judgement |
|---|---|---|
| Block cells must export child optical ports by hand | builds of a code copy without the `rx` photodiode exports, and without those and the route exports | True for gdsfactory (`add_port` per child port), but not silent: missing `rx` exports give 56 `ports` findings (route ends unconnected), missing on both sides 168. A 0.5 um lateral seam offset in the no-export build is still reported only inside that flood, so the build must be clean first. No harness change needed; a small `export_ports(block, ref, prefix)` helper in the template would remove the repetition |
| A deleted route is not caught by `ports` while the block exports still mate (`conn` catches it) | te2_n deleted from `te_wg` | `ports` 0, confirmed. Also caught by `optical` (2: "optical port without WG" at both exported faces), `conn` (2) and strict LVS (exit 1, missing instance). Accurate but incomplete; not a gap |

Other harness observations:

- **H1 (low):** the bend table prints the build-time `min_bend_radius` cell info, not the drawn geometry, so an edited GDS shows the
  old radius (S1). Print the measured smooth-check radius per cell beside it, or flag a difference above the tolerance.
- **H2 (low):** `active` `min_overlap_um` takes the widest crossing anywhere on a piece; a curved heater off its arm passes (S2).
  An option such as `min_cover_frac` (share of the piece's length over the core) would cover rings and curved arms on every chip.
- **H3 (low):** a `bends.exceptions` cell floor that raises the minimum prints "exempts nothing (stale entry?)" although it is
  in force. Count such entries as used when they match a smooth cell.
- **H4 (low, known class):** no via-enclosure check against the lower conductor or resistor (S3).

## Not verified

Positions and identities against the picture beyond the capacitor ends and the right receiver end (fidelity audit). gdsjam was
not run (no servers in this audit): draw order judged from the layer numbers and the `.lyp`, schematics from the PNG and pane
renders and the dash attribute of every wire in the manifest. Hugging Face files not checked (not yet published).
