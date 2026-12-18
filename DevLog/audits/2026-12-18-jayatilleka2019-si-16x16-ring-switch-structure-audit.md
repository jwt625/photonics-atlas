---
title: "Structure audit: jayatilleka2019-si-16x16-ring-switch (Jayatilleka et al., Optica 2019, 16 x 16 silicon microring crossbar switch with photoconductive heaters)"
date: 2026-12-18
mode: read-only, fresh context, structure lens (skill pic-layout-reconstruct step j)
---

# Structure audit: jayatilleka2019-si-16x16-ring-switch

Run 2026-12-18. No edits to the chip folder, harness, references or data; no git, network or servers. Everything that writes
ran in a scratch copy (not committed). Chip folder, web files and harness hashed before and after (58 files): identical.

## Verdict

No high finding: the drawn layout is connected as the netlist says, the build is deterministic and every published name agrees.
Four medium findings to fix before publishing: a ring moved off one of its buses passes every check, guard and LVS (S1); the
outer heater contact (n++ region and contact) of all 256 cells lies on fully etched area, outside the drawn slab (S2); the root,
ground and 15 of 16 tile views are below the pane text target (S3); the unit-cell and tile views carry 7565 wire clashes, among
them an optical guide drawn through the Lead box (S4). Seven low findings. Of the builder's three harness-gap claims, the metal
claim is confirmed with its root cause (H1, medium), the guide-block claim is partly right (H2, low) and the sibling claim is the
documented design, not a gap (H3).

## Results

| Item | Evidence | Result |
|---|---|---|
| Determinism | two builds into scratch, sha256 | both equal `outputs/layout.gds` byte for byte (991d0f45...), so XOR is 0 on every layer; build guards clean, 1024 seams |
| Generator | `netlist_gen` run in a scratch copy | byte-equal to `netlist.yaml`: 274 blocks, 2417 instances, 2096 connections, 257 nets; graph check L1 (1, 15), L16 (1, 30), diagonal (31, 30) |
| Checks | 9 classes on the scratch build | PASS, 0 everywhere (79 s; `active` 70 s of it) |
| Self-test | `checks --selftest` | PASS (143 cases) |
| Chip negtests | 19 cases + 9 guard cases, `--out` scratch | 28 / 28 caught |
| LVS | strict export `--check` | 2369 exact, 48 none (all withheld), 0 strict findings, 0 errors; 8 stated counts ok; nets 257 = 257 |
| Manifest vs GDS | own hierarchy walk | 2628 instance paths, none unnamed; 2417 components = netlist ids; every drawn path resolves and is used once; each id equals its joined path (`/u05_05/ring` -> `u05_05_ring`, CONVENTIONS "joined id"); the 48 withheld ids (`in`, `bar`, `cr`) are not in the GDS; 2624 connections, no unknown end |
| `chip.yaml` counts | GDS, manifest | 111 cells, 2417 components, 2624 connections (2096 + 528 via halves): equal |
| Names | lvs.yaml, lyp.yaml, chip.yaml, manifest `design.gdsFile` | all `jayatilleka2019-si-16x16-ring-switch_layout_20261218.*`; chip.yaml `date` 2026-12-18 |
| lyp | `lyp --check` | verified, 14 layers in 5 groups, equal to the config; M1 and M2 pattern I5 (light hatch), PADOPEN I1, NET_LABEL hidden |
| Preview | re-rendered from the scratch build | byte-equal to `app/static/.../layout.png` (1600 x 1469) |
| `build_pic_layouts.py --check` | script | 18 chips valid |
| Core | KLayout merged WG | 257 pieces (grid + 256 rings), 481 holes (256 rings + 225 meshes), smallest gap 200 nm |
| Bends | `bends`, `smooth`, zoom renders of one cell and one crossing | no route bend on the chip (all 544 bus guides straight, 66 guide cells, 0 vertex turn); ring 8 um drawn with 512 vertices, measured 7.86 um at the inner edge against the 7.5 um floor. Crossing arms are linear tapers (S10) |
| Layers over core | own measurement | SLAB90 under every core; DOPE_N 1606 um2 (the heater quarter); M1 4117 um2 in 512 pieces (256 leads over their ring, 256 strip crossings of the column guides); M2 and PADOPEN 650 / 636 um2 in 16 pieces, only under the ground bus. Every `over_core` reason is true; NPP, CONT, VIA1, MARK layers never touch the core |
| Polygons | all layers | at most 454 vertices, 0 holes |
| Vias and contacts | own measurement | VIA1 inside M1 and M2 everywhere; CONT inside NPP and M1 everywhere; NPP outside the slab: S2 |
| Schematic | 275 views rendered with `--pane`, `--clashes` | wires show their kind (electrical dashed, optical solid, guides as their wire); fit and clashes: S3, S4 |
| Hygiene | committed files, manifest, lyp, GDS strings | no absolute paths, names, e-mail, emoji, DevLog or decision ids, agent names; `[atlas: cmp_...]` only in params.md source tags; the only non-ASCII character is the printed (C) in `micrograph.license`. outputs, references and `.scratch` ignored by `.gitignore` |

### Exceptions in `config/checks.yaml`

| Entry | Reason true? | Needed? |
|---|---|---|
| `bends.min_radius_um` 7.5 | yes, ring inner edge 7.75 um | yes |
| `smooth.cells '^guide_L'` | yes, the 66 straight guide cells | yes (negtest g) |
| `metal.min_spacing_um` 2.0, "closest 7 um" | yes, lead to outer landing 7.8 um | loose (a 5 um shift passes spacing) |
| `port_groups` ring, crossing, guide | yes | yes |
| `optical_open_allow` x 4 | yes, 16 uses each, at the picture edges | yes |
| `active` DOPE_N `min_overlap_um` 0.4 | yes | yes (v16: one heater without doping caught) |
| `active` NPP `max_gap_um` 4.0 | yes (inner disc 3.41 um, outer box 0.64 um from the core) | the outer box may move 3.3 um before it fails |

### Audit variants

48 copies of the GDS (47 breaks and one control; single-instance breaks through a private copy of the cell, plus shared-cell breaks), each run
through the checks and the three build guards; deletions also through strict LVS. A control copy with the cloned cells and no
edit passes everything. A 0.7 um shift of the inner n++ disc is not counted (any shift inside the ring brings it nearer the core). Single-instance clones of `unit_cell` were run with a config copy whose `containers` regex also names the
clone (without it the clone is not a container and the metal check reads the whole unit cell as one device; first-batch results
for v01, v25, v27 with that artefact were discarded).

Caught as they should be:

| Break | Caught by |
|---|---|
| All four vias under one pad | metal FLOATING, nets, guard |
| Strip joint via removed; strip deleted | metal, nets, guard; LVS |
| Signal label swapped with `gnd` / with a far pad; label deleted | nets (530 / 4); metal + nets |
| Guide shifted 0.3 um sideways / 0.5 um along; unit cell shifted 1 nm | optical, ports, conn, guard; wg, ports, conn, guard; wg, guard |
| Guide cut 6 nm / 2 um in one instance; guide deleted | wg, optical, conn, guard; optical, conn, guard |
| One crossing deleted; one crossing turned to a bar | optical, ports, conn, guard; bends, conn, guard |
| Ring touching the column bus; ring 0.1 um nearer | conn + guard; guard only |
| Ring cut (one cell, all cells) | guard only (as in negtest g1) |
| Heater doping deleted in one cell | active, guard |
| Heater moved 3 um north; outer contact 3 / 5 um north (one cell, all) | ports (port left off metal), nets, guard |
| Inner contact or inner n++ disc removed in one cell | guard only |
| One via of four removed | guard only (count) |
| Pad deleted; lead to ground-tap bridge; M1 box near the ring; M2 box on a guide | metal (+ nets); metal; metal SPACING; metal FLOATING piece |
| Unit-cell names u05_05 / u05_06 swapped | conn 14, nets 4 |
| Mark or dot row deleted | strict LVS only (component path missing) |
| Signal lead or ground tap cut (one cell, all cells) | nets only: H1 |

Pass every check, guard and strict LVS:

| Escape | Cases | Finding |
|---|---|---|
| Ring moved 0.8 um east (column coupling gap 1.0 um) or 0.5 um north (row gap 0.7 um), all cells | 2 | S1 |
| Ring moved 200 um to another guide | 1 | S1 |
| Whole heater moved 1 um north (one cell, all cells) or 3 um east | 3 | S6 |
| Pad metal extended across the column guide | 1 | S7 |
| Pad opening of the ground bus deleted | 1 | H4 |

## Findings

### S1 (medium): a ring that leaves its bus passes everything

The ring-bus gap is `[assumed]` 200 nm, but the add-drop function is the topology of the paper (p.4-5) and the graph check in
`netlist_gen.py` relies on it. `core_guard` stops a gap under 195 nm and a ring joined to its bus, but not a gap that grows: rings
moved 0.8 um east or 0.5 um north (all 256) give the same 257 pieces and 481 holes and no gap under 195 nm; `conn` sees the ring
ports through the bus sections, which stay in place. Moved 1 um diagonally, the ring was caught only by chance (it runs into the
outer n++ box, `etch` COVER).
Fix in `guards.py` `core_guard`, tested on the build (512) and the variants (256, 256, 510):

    pieces = sorted(reg.each(), key=lambda p: p.area(), reverse=True)
    grid = kdb.Region(pieces[0]); rings = kdb.Region(); [rings.insert(p) for p in pieces[1:]]
    near = (rings.sized(round(0.205 / dbu)) & grid).merged()
    if near.count() != 2 * N * N:
        out.append(f"{near.count()} ring-bus coupling regions within 205 nm, expected {2 * N * N}")

Add two guard cases to `negtests.py` (`ring_halves` by +0.8 um in x, by +0.5 um in y) and state the rule in the module docstring.

### S2 (medium): the outer heater contact sits on etched area, outside the slab

In every cell the outer n++ box (`heater.outer_npp`, x 3.61-13.37, y 17.59-24.58 um) and its contact lie outside SLAB90: the slab
is drawn as `ring_box` up to y 17.6, the north band up to x 3.0 and the square from x 13.37 (17,440 um2 of NPP outside the slab,
the whole outer box). Per `layers.yaml` SLAB90 is the remaining silicon, so as drawn the ground contact of each heater has no
silicon under it, while the paper's heater is contacted through highly doped silicon on both sides of the guide (p.2 Fig. 1).
The doped quarter (`dope_r` up to 9.0 um) reaches the box only by a 0.11 um overlap over a 2.8 um chord at the apex; `heater_guard`
passes on any touch.
Fix, tested in scratch (guards clean, 8 classes at 0, NPP outside slab 0, netlist unchanged): in `cells/devices.py`
`ring_adddrop`, add `box(*params("heater")["outer_npp"])` to the slab list, tagged `[assumed: a contact needs silicon under it]`
in `cells.yaml`, or measure the slab edge round the dark box on the close-up. Add to `heater_guard`: `NPP - SLAB90 - WG` empty,
with a negative case. For the fidelity lens: whether the doped quarter should meet the outer box along the heater, not at a point.

### S3 (medium): root, ground and tile views are below the pane text target

Fit lines (target main 9 px, secondary 7 px): root 6.43 / 5.14 px (58 items, w:h clamped at 3.00, the lower half empty);
ground 6.6 / 5.28 px (113 items); tiles 7.60-8.65 / 6.08-6.92 px in 15 of 16 (only `t1_1` 9.0 / 7.2); cells 9.0-9.77 px, pass.
On the root pane the tile labels are unreadable and the 16 ground bundles form one hatched band under all tiles.
Fix in `netlist_gen.py`, tested in scratch: a row-band level (`b1`-`b4`, "Rows 1-4" ..., parent of the four tiles of that band)
brings root to 9.11 / 7.29 px (13 items) and ground to 9.11 / 7.29 px; adding row strips inside each tile (`r<row>_<k>`, four cells
each) brings every tile to 9.0-9.1 px. The second level costs one more click per cell; the band level alone fixes root and ground.

### S4 (medium): 7565 wire clashes, some misleading

`schematic --clashes`: 7565 in 274 of 275 views (cells 4163, tiles 2929, ground 368, root 105): 3017 wires on another wire's line,
2096 wire ends not on the ring or crossing symbol, 1598 through or along a foreign box, 592 through a name, 262 touching. Read on
the renders of cell 5.5 and tile R5-8 C5-8:
- Cell view: the row guide from the west (solid) runs straight through the Lead box, so light seems to pass the lead; the
  lead-to-pad wire (dashed) lies on that optical line; the heater-to-ground-tap wire crosses the row and ring wires.
- Tile view: the ground bundle runs through Cell 6.5, 7.6, 8.7 and 8.8 and strikes their labels; optical wires cross the tops of
  Cell 5.6 and 6.5.
Wire kinds are true everywhere (no electrical link marked optical). `clear_wires` does not finish at this size (builder) and
CONVENTIONS limits it to about 40 wires per view; the cell views have 22 items and about 12 wires.
Partial fix, tested: `route: flow` on the two signal connections (`pch.e1 -> lead.e1`, `lead.e2 -> pad.e1`) moves the electrical
chain below the optical rows (cell 5.5 clashes 17 -> 14, total 6896) but the row wire then runs along the top of the ring symbol.
Full fix needs the harness (H5). Look at the root, one tile and one cell in a local gdsjam before the upload.

### S5 (low): build guards and the GDS checks are separate

Ring cut, ring 0.1 um nearer, inner contact removed, inner n++ removed and one via of four removed pass `checks` and are caught only
by `guards.py`, which runs in the build and in `negtests.py` but not in `checks` or `lvs_export`. A GDS edited after the build
(or a rerun of `checks` on a published file) is not guarded. Fix: have `negtests.py` or the runner's `checks` step call
`guards.all_guards` on the GDS under test (`run ... checks` then fails on a guard finding), or note in the chip docstring that the
guards are build-only.

### S6 (low): heater position on the ring is not held

The whole heater (doping, contacts, landings) moved 1 um north in one cell or in all 256, or 3 um east in one cell, passes every
check and guard: the doping still crosses the ring, the lead and tap still reach the landings and the n++ gaps stay under 4 um.
The position is `[estimate]` (`arc_centre_deg` 90), so this is within its uncertainty; same class as the ring-centring gap noted
in the geravand2025 audit. Fix if wanted: a guard that the doped sector's centroid lies on the ring's north axis within 0.5 um.

### S7 (low): blanket `over_core` on M2 and PADOPEN

The only true M2 / PADOPEN overlap is under the ground bus (16 pieces, x 2586.8-2668.0 um), but the layer-wide reason also lets a
pad extended across a column guide pass (`etch` 0, metal one island). Fix: narrow the reason text to the bus, and add a guard that
M2 over the core lies inside the ground bus box (`p.bus`).

### S8 (low): one via of four and a missing pad opening are not electrical faults

The guard counts the four vias per pad (1040), so a single missing via is caught as a count; no check sees a pad whose opening is
missing (H4). Recorded for completeness; no fix needed beyond H4.

### S9 (low): cosmetic slab steps at the crossing

The slab cross of each crossing has 0.15 um steps where the full-width square (`slab_full` 2.8) meets the bars (`slab_half` 2.65),
visible at 10 um zoom (e.g. x 774.0 / 779.4 um, y 1825.3 / 1830.8 um at cell 5.5). Either set `slab_full` equal to `slab_half` or
note the measured difference; the picture resolves 0.12 um per px on the close-up, so the step is a measurement, not a defect.

### S10 (low): crossing arms are linear tapers

`crossing` draws each arm as a straight taper from 0.5 to 1.2 um over 3 um, a 6.7 deg edge corner at both ends, outside the
`smooth` cells. The crossing design is `[assumed]` (p.4 does not state it); say so in the crossing docstring ("linear taper,
assumed") so the corner is not read as a kink.

### S11 (low): scorecard

`scorecard.yaml` is missing (step j2, due after both audits).

## Builder's harness-gap claims

- **H1 (medium, confirmed): the metal check does not flag a cut lead.** Cutting `lead_sig` (all cells) or the lead or ground tap of
  one cell gives metal 0; only `nets` reports it (256 / 1 / 1 findings). Root cause in `checks.py`: `is_device` calls a cell with
  two electrical ports on separate conductors a device, so a cut two-port lead becomes a device itself, and the floating rule
  accepts the half-island with the heater because it now holds two devices. The chip is covered by `nets` (negtest i). Fix:
  cells whose ports carry one `net:` in the netlist connections are wiring, never devices; or report as split two terminals of one
  instance that a netlist connection with one `net:` requires on one island. Self-test case first.
- **H2 (low, partly right): a guide in the block of one of its ends.** Not required in general: `wh_05_05` placed in block
  `u05_07` and `wv_05_05` in `u07_07` pass strict LVS (0 findings, 0 errors), drawn as a port-to-port wire in an unrelated cell's
  view. It fails only when both ends fall into one node of the guide's view (`wv_02_01` in `u05_05`: both ends inside tile
  `t1_1` -> "wire-only components not in exactly one comps-bearing item: wv_02_01 (0)"). The builder's rule is the right
  practice; the harness should say why in that error and warn when a via sits in a block that holds neither end.
- **H3 (not a gap): port matching only between siblings.** Documented design (CONVENTIONS: `containers` regex, "whose direct
  children are checked against each other"; `unconnected_ports` compares a container's children and its exports). A missing
  export is reported as an unmated port inside its container, not silent; `build.py` also checks all 1024 seams.
- **H4 (low): a net without a bond opening passes** when its island holds terminals of two or more devices (the floating rule):
  deleting the ground bus opening gives 0 findings.
- **H5 (medium): no clear routing for large hierarchical views.** `clear_wires` is per netlist; allow it per view below about
  40 wires (here every cell view), and let the export report the 2096 wire ends off ring and crossing symbols that `--clashes`
  lists but `fit_ports` does not warn about.

## Not verified

Positions and identities against the picture (fidelity audit). gdsjam itself was not run: draw order judged from layer overlaps
and KLayout-based renders, schematics from the pane PNGs. The S1 guard and the S3 hierarchy were tested in scratch copies only;
the S2 slab box was tested for checks and guards, not against the close-up.
