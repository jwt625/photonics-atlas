---
title: "Structure audit: stabile2016-inp-4x4-ring-switch (Stabile, DasMahapatra and Williams, IEEE Photon. Technol. Lett. 2016, InP 4 x 4 crosspoint switch of third-order ring resonators)"
date: 2026-12-18
mode: read-only, fresh context, structure lens (skill pic-layout-reconstruct step j)
---

# Structure audit: stabile2016-inp-4x4-ring-switch

Run 2026-12-18. No edits to the chip folder, harness, references or data; no git, network or servers. Builds, probes, LVS exports,
netlist regeneration and config experiments ran on copies in a scratch folder (not committed); the chip's own negative tests wrote
their copies and logs to `<chip>/.scratch/negtests/` as designed. Chip folder hashed before and after (29 files outside `.scratch/`):
identical.

## Verdict

No high finding. The layout is deterministic, every check class, the self-test, all 18 chip negative tests and all 10 guard cases pass,
the strict LVS export is clean and reproduces byte for byte, the netlist regenerates byte for byte, and the guard claims hold on the
drawn GDS under an independent check (61 core pieces, 57 loops, 48 rings at 1305.03-1305.07 um, gaps exactly 1.1 and 1.56 um). Two
medium findings: the bend check takes the radius of the rings, the whispering-gallery routes and the taps from their own cell info, so
right-angle or 5 um corners pass every class and every guard (S1, the builder's claim, confirmed); and 50 of the 72 metal tracks run
lengthwise over guides, over 37 of the 48 rings among them, which the stated layer reason ("tracks cross waveguides") does not cover and
nothing checks (S2). Seven low findings. The port re-export, the dual-name allowlist and the routes assigned to element blocks hide no
mismatch (S7, S8).

## Results

| Item | Evidence | Result |
|---|---|---|
| Determinism | two builds into scratch, sha256 | both equal `outputs/layout.gds` byte for byte (d215138b...), so XOR is 0 on every layer |
| Build log | both builds | 108 seams; core 61 pieces, 57 closed loops, no gap under 1000 nm; rings 1305.02 um around; 7 Euler corners at their radius; 48 electrodes over their couplers; 160 cells |
| Generator | `netlist_gen.main()` in a package copy | byte-equal to `netlist.yaml`: 345 instances, 168 connections |
| Checks | 9 classes, 1.8 s | PASS, 0 everywhere. metal 72 nets / 72 labels; conn 96 optical connections, 152 via guides, 0 findings; active 5 entries, 96 pieces; smooth 8 cells, largest turn 0.378 deg (pr3), smallest radius 59.10 um (pr1) |
| Self-test | `checks --selftest` | PASS (143 cases) |
| Chip negtests | 18 cases + guard cases g0-g10 (no g3) | 18 / 18 caught, each for its stated class (logs read: b MISSING + OPEN, c two WG pieces, d cut 6.0 nm, g VIA on h11 / h21, h KIND on 8 crossings, i nets WRONG, j DEEP overlap, k SPACING, l SHORT, m FLOATING, o-r OFF-CORE); guards 10 / 10 as expected. Case e: see S6 |
| LVS | `lvs_export --check`; fresh export in a copy | 332 exact + 13 withheld (8 facets, 4 calibration circuits, Cell-ID text); strict findings 0, errors 0; stated counts 16 switch elements / 48 electrodes / 8 SOAs ok; nets 72 = 72; `clear_wires` 0 findings in 37 views. Fresh manifest, `golden_paths.json` and `report.md` byte-equal |
| Manifest vs GDS | own walk of the GDS tree (instance names from property 0) | 351 instance paths, all named, none duplicated; the 332 manifest paths all resolve, each used once; unmapped are the 19 block instances only (16 elements, guides, io, metal). The 13 withheld ids are absent from the GDS. 320 manifest connections = 168 netlist connections, 152 of them with a `via` split in two. `design.gdsFile`, lvs.yaml, lyp.yaml `hf_name` and chip.yaml `files` all `..._layout_20261218.*`; chip.yaml counts 160 / 345 / 320 equal the build and the manifest |
| Guards, independent | gdstk flatten + shapely (no KLayout region code, no chip code) | core 61 pieces, 57 holes; piece-to-piece gaps under 2 um: 1.1 um x 36 (32 bus / drop couplers + 4 taps) and 1.56 um x 32 (ring-ring), nothing else; closing of the main piece at 1.0 um fills nothing; 48 rings, drawn length (outer wall minus pi w) 1305.03-1305.07 um; 192 coupler strips within the central 450 um all under metal |
| Other layers | same flatten | ACTIVE 24 pieces (8 x 1000 um2 SOA, 16 x 240 um2 photodiode), all over the core as stated; PADOPEN 72 pieces, all inside M3, 480 um2 over the core (the four through-port guide ends under their pads, as the `over_core` reason says); DEEP over the core 0.097 um2 in total (grid slivers under `etch.sliver_um`); M3 over the core: devices 127934 um2, tracks 28185 um2 (S2) |
| Allowlists | `ports.optical_open_allow` | 8 facet ends, 12 calibration ends, 4 tap hooks, each used as stated; the in-block name alternative is never used on the built layout (S8) |
| lyp | `lyp --check` | 7 layer entries in 3 groups, NET_LABEL hidden; matches the config |
| `chip.yaml` | `build_pic_layouts.py --check` | 22 chips valid |
| Hygiene | 24 chip files, the lyp, the manifest, GDS strings, web images | no absolute paths, personal data, e-mail, emoji, DevLog or decision ids, agent names; no non-ASCII characters. `[atlas: cmp_...]` tags only in `params.md` source columns (allowed). GDS strings are cell names, kfactory metadata and net labels. `layout.png` holds only the KLayout cell and rect text; `micrograph.jpg` has no EXIF. Manifest text: S7 |

### Audit probes

55 broken GDS copies, each run through all 9 classes and the core and electrode guards; 4 config copies; 1 generator copy with a
strict LVS export.

Caught as they should be:

| Edit | Caught by |
|---|---|
| Track sw11 e1 cut 3 um next to its electrode; tracks sw11 e1, soa_in1 deleted; pad soa_in1 deleted; track pin_row1 deleted (contact on its pad) | metal OPEN / FLOATING / SHORT, nets |
| Photodiode contact metal removed (16) | active |
| Labels swapped pin_row1 / pin_tap1, soa_in1 / soa_out1; label sw44_e3 deleted; label sw11_e1 moved onto pad sw11_e2 | nets, metal |
| Names swapped: soa_in1 / soa_in2, pin_row1 / pin_row2 (conn + nets); tracks ld_sw11_e1 / e2, pads sw11_e1 / e2 (nets); routes v12 / v13 (conn); pm1 / pm3 of the inner-row element cell (nets 16, electrode guard) | as listed |
| Electrodes 3 moved 10 um along the coupler; electrodes 1 moved 20 um north onto the return guide; row-1 electrodes 1 moved 30 um north | electrode guard (active passes the first two: still on a guide) |
| SOA active moved 1.5 um; photodiode contacts moved 9.5 um | active THIN / OFF-CORE |
| Cuts: 0.5 um across output bus v12, the tap guide, drop guide b and the input bus inside the ring cell; 6 nm across the element bus stub | optical, wg, conn, core guard |
| Crossings to bars (row 1); crossings as pass-through only (row 4) | conn KIND, optical, core guard |
| Tap hooks removed (4) | optical |
| Inside blocks: route h11 moved 0.5 um; tap1 moved 0.5 um; soa_in1 deleted; route ob1 deleted; route pr1 and pin_row1 moved 3 um | ports and / or optical, conn, core guard (S7) |
| Ring 1 of the ring cell moved 0.5 um north (gaps 1.6 / 1.06 um); 0.2 um south (gap 0.9 um) | etch (the deep windows are drawn as window minus the original core, so any core shift under a window overlaps); core guard for 0.9 um |

Pass all 9 classes and both guards:

| Escape | Finding |
|---|---|
| Whispering-gallery route ob1 with a right-angle corner, route ca1a with right-angle corners (no end extensions, their deep windows removed); the east 180 deg bend of ring 1 in the ring cell (12 rings) redrawn as a right-angle U or at 5 um radius, its deep window removed | S1 |
| Electrode 2 moved 1.5 um north; track sw11 e1 moved 40 um east; SOA contacts moved 27 and 27.5 um north | correct: full cover and the same connectivity remain (the two SOA cases fail metal / nets because the track loses its end) |
| SOA active moved 0.9 um north; photodiode active moved 6 um north | S4 |
| Stray ACTIVE box and stray PADOPEN box on input bus h11 | S5 |
| (Before the escapes above were cleaned: the first versions of the bend probes were caught only by side effects: 1 um end extensions overlapping the next guide, deep windows over the new core, a keyhole from the probe's own region insert. The clean versions are listed.) | |

## Findings

### S1 (medium): bend radii of the rings, the whispering-gallery routes and the taps are taken from cell info, never from the geometry

`checks.bend_report` reads `min_bend_radius` from the cell info where present and then skips the cell's polygons. On this chip the
cells that set it themselves are `ring3`, `ring3_top` (R = 20, 16 elements: 96 racetrack bends and 44 drop-guide turns), the 12
whispering-gallery routes with corners (ob1-ob4, ca1a-ca4b, `wgm_route` writes 20 whenever it has a corner) and `tap` (hook, 20).
`bends.smooth` rebuilds centre lines only for `tp1-4` and `pr1-4`, and `checks.yaml` says why: the whispering-gallery bends widen
inward by design, so an outline-based centre line would read them wrong. The guards do not cover the gap: `ring_guard` checks the
circumference and the S-bend radius from the parameters (`geo.ring_geom()`), `radius_guard` the Euler corners from the route plan;
neither reads the GDS. Probes b1c (ob1 with a right-angle corner), b2c (ca1a, two right-angle corners), b3c (ring-1 east bend of 12
rings as a right-angle U) and b4c (the same bend at 5 um) pass every class and every guard. The builder's statement is confirmed.

Risk on this chip: the rings are the switch, the paper's two stated geometric facts about them are the 20 um deep-etched bends and the
1305 um length, and every one of their 140 bends rests on self-reported info. A regression in `wgm_corners` or `wgm_bend` (a tangent
length of 0, a sign flip) would draw sharp or wrong corners and keep the info at 20.

Fix (chip, `guards.py`), prototyped on the built layout and the four escapes (built layout 0 findings; b1c 1, b2c 2, b3c 12, b4c 12):

- `ring_length_guard(top)`: for each of the 48 ring pieces of the merged core (one hole), drawn length = outer perimeter - pi w
  (the outer wall is the centre line offset by w / 2 over a total turn of 2 pi; the inward widening is on the inner wall) within
  `RING_TOL_UM` of 1305 [paper: p.1]. Drawn now: 1305.03-1305.07 um.
- `wgm_guard(top)`: for each whispering-gallery corner (route corners from `plan.routes()` points; ring bends at (+-half, lo_k + R)
  and the drop-guide turns of each element cell, all from placement / cells.yaml, not from the drawing code), compute the bend centre
  Q from the corner and R; require 19 points of the centre line at radius R inside the core and no core farther than R + w / 2 +
  0.05 um from Q within the bend's angular sector.
- Call both in `build.py` after `core_guard`; negative guard cases: ob1 with a right-angle corner (`wgm_guard`), the ring-1 east bend
  at 5 um in `ring3` (`ring_length_guard` and `wgm_guard`).
- `checks.yaml bends.smooth.cells`: add `tap` (`'^(tp[1-4]|pr[1-4]|tap)$'`); tested on a config copy: passes, its hook reads
  19.967 um, so a tighter hook fails.

### S2 (medium): 50 of the 72 tracks lie along guides, over 37 of the 48 rings among them; the layer reason says "cross"

`layers.yaml` gives M3 the `over_core` reason "electrodes on the directional couplers and contacts on the SOAs and photodiodes by
design; tracks cross waveguides above the core". Measured on the built layout (track cells of `metal` intersected with the core): 260
overlap pieces, 28185 um2; 50 tracks have pieces longer than a crossing (core area above 75 um2, i.e. more than about 38 um along a 2 um
guide), up to 383 um (ld_sw41_e1, ld_sw42_e1, ld_sw43_e1 over the column-1/2/3 vertical buses and the east ring bends of row 4) and
227 um (ld_sw11_e3, ld_sw12_e3, ld_sw13_e3 along the vertical output buses of row 1). Tracks cover 7213 um2 of ring guide on 37 of
the 48 rings, and the deep-etch windows of the whispering-gallery bends under them by up to 2879 um2 per track: on the compare crops
(element 4 x 1 east end; element 1 x 2 bus) the vertical tracks leaving the east strips run over the outer wall of the three east
ring bends, the path the light takes in a whispering-gallery bend. No class or guard limits metal on a passive guide (`over_core` is a
blanket permit, harness H4).

Whether the mask drawing puts the tracks over the bends and buses or beside them at 1-2 px is a fidelity question (8.695 um/px, a
30 um track is 3.5 px); this audit only shows that the layout does it, unchecked, against its own stated reason. Fix: the fidelity
lens or a fix agent measures the track edges against the ring bends and the vertical buses on 8x enhanced crops of Fig. 2(a); where
the drawing shows a gap, move the tracks; where it shows them over the guide, say so in the M3 `over_core` reason with the
measurement. Then a chip guard `track_guard(top)`: every intersection of a track cell (`ld_*`) with the core is a crossing (extent
along the guide at most track width + 2 um) unless allowlisted by track and place with a reason; negative case: track sw11 e1
moved onto output bus 1 (lengthwise).

### S3 (low): the guards check thresholds and parameters, not the stated values on the GDS

`core_guard` requires no gap under 1000 nm, while the stated gaps are 1.1 and 1.56 um [paper: p.1-2]: a coupler drawn at 1.05 um
passes it (probe r1, ring 1 moved 0.5 um north to 1.6 / 1.06 um gaps, is caught only by the etch class, because the deep windows were
cut from the original core). `ring_guard` and `radius_guard` read `geo.ring_geom()` and the route plan; negtests g4-g7 exercise their
arithmetic, not the layout. The values hold on the GDS today (independent: gaps 1.1 x 36 and 1.56 x 32, rings 1305.03-1305.07 um).
Fix: with S1's `ring_length_guard`, add a gap guard: piece-to-piece distances under 2 um must be 1.1 (36) or 1.56 (32) within
0.01 um; negative case: the gap guard on probe r1 (ring 1 of `ring3` moved 0.5 um north).

### S4 (low): `active` minimum overlap 1 um lets the active sections slide half off a 2 um guide

`min_overlap_um: 1.0` passes the SOA active stripe moved 0.9 um (2 um stripe, 2 um guide) and the photodiode active box moved 6 um
(12 um box). Fix: `min_overlap_um: 1.9` on all five entries (tested on a config copy: built layout passes; the SOA active at 0.9 um
and the photodiode active at 6 um fail THIN; electrodes moved 1.5 um still pass, correct as they still cover the guide). Move negtest
p to 1.5 um so it tests the threshold, not a 40 um move.

### S5 (low): a stray active or pad-opening box on a passive guide passes

ACTIVE and PADOPEN carry blanket `over_core` reasons; a 40 x 2 um ACTIVE box or a PADOPEN box on input bus h11 passes every class and
guard. Fix: a chip guard counting ACTIVE pieces (24: 8 x 1000 um2 inside an `soa` instance, 16 x 240 um2 inside a `photodiode`
instance) and requiring each PADOPEN piece inside the M3 of a `pad_*` instance (72); negative cases: the two stray boxes above.

### S6 (low): negtest e does not test the photodiode S-bends

Case e raises the floor to 70 um and is "caught" by 27 findings, 4 of them the photodiode S-bends (pr1, pr2: info and centre line);
the other 23 are the 20 um cells and the 65 um tap loops, so it fails for any floor above 20 um whatever the S-bends are. Fix: keep it with an honest note ("floor raised to 70 um: every cell under it is reported") and add
a case that redraws pr2 as a polyline with two right-angle jogs (`sharp_route` with an inserted mid point), expected `bends` (smooth).

### S7 (low): user-facing manifest text

- Withheld notes of the facets read "facet of input guide i" and "facet of output guide j" for all eight: the generator strings in
  `netlist_gen.py` are not f-strings. Fix: f-strings, "input guide {i}", "output guide {j}".
- Calibration notes "circuit in the box x c-37 to c+41 px": `c` is undefined for a reader. Fix: "from 37 px west to 41 px east of
  output bus {j}" (or the absolute px range per column).
- Element blocks `sw<i><j>` hold the route to the next element (h, or pr for column 4) and the output bus from the element below (v)
  through `gds_path`; their `desc` says "ring device, crossing, output-bus stub, three electrodes with their tracks and pads". In
  gdsjam the element highlight then covers the bus to the next element and from the element below without saying so. Fix: append "with the input bus to
  the next element (the through-port S-bend in column 4) and the output bus from the element below".

The block assignment itself is needed and hides no mismatch: a generator copy with the h routes in their row block gives the strict
export error "wire-only components not in exactly one comps-bearing item" for the h routes (harness H5, known); `conn` verifies every
route geometrically (negtests b, g; probes n5, h1, h4, h5).

### S8 (low): dual-name allowlist; re-exported block ports

`guides_block` and `io_block` re-export every child port as a block port so that the top-level port check sees route ends meet
element and device ports in other blocks (the checks compare only the direct children of each container). The block ports are a
snapshot in the cell metadata. Probes: a child moved inside its block is reported under the in-block name `guides/h11.o2` / `io/tap1.o1`
(ports) and the stale block port as "optical port without WG" (optical); a deleted child leaves its stale block port mated, so `ports`
reports nothing (soa_in1, ob1 deleted) while `optical` and `conn` catch it. Nothing escapes on this chip.

The allowlist patterns carry both names (`guides/f_in1.o1` and `<top>/guides.f_in1_o1`). The in-block form is never used on the
built layout (tested: dropping it, the built layout passes); it matches only when a route has moved inside its block, and then the
route's other end is still reported (facet route f_in1 moved 0.5 um: 1 finding with the dual names, 2 without). Hides nothing. Fix
(optional): drop the in-block alternatives so the allowlist reads what the layout has.

### S9 (low): `info_tolerance` and the 20 um floor

`bends.info_tolerance: 0.005` and the floor 20 um [paper: p.1] are not self-granted: no exception lowers a floor, `exceptions: []`,
and the smallest drawn radius outside the info cells is 59.10 um (pr1). Listed only to record that the floor itself is right; the gap
is S1 (what the floor is compared against).

## Builder's statements

| Statement | Test | Judgement |
|---|---|---|
| The bends check trusts cell info `min_bend_radius`, so a whispering-gallery route rebuilt with right-angle corners passed | probes b1c, b2c (routes), b3c, b4c (ring bends), all classes and guards | True, and wider than stated: the 16 ring cells and the tap hooks too (S1) |
| Route ports re-exported on the guides and io blocks; dual-name allowlist | probes h1-h6, fmove; config copy without the in-block names | Needed under the current harness; hides no mismatch (S8) |
| h / pr (and v) routes assigned to the element blocks | generator copy with h in the row block, strict export | Needed (H5); hides no mismatch; `desc` should say so (S7) |

Harness observations (describe only; not changed):

- **H1 (medium):** `bend_report` takes `min_bend_radius` / `radius` from the cell info and skips the polygons of that cell. A cell
  should not certify its own radius: measure the geometry of info cells too, and let cells whose outline cannot be measured that way
  (variable-width whispering-gallery bends) name a geometric rule, e.g. `bends.outer_wall: {cells: regex, reason}` (outer wall at
  R + w / 2 over each sector, centre line at R covered), or an explicit `bends.info_only` allowlist with a reason and a use count.
  Self-test cases: an info cell with a right-angle corner, an info cell at half its stated radius.
- **H2 (low):** block ports exported from children are metadata snapshots; a deleted or moved child leaves a stale block port that
  still mates at the parent. A `ports` finding "exported port without its child port" (a block port with no child port of the same
  position, width and orientation) would report it in the ports class instead of relying on `optical` / `conn`.
- **H3 (low):** an unmated port is named `<block>/<inst>.<port>` or `<top>/<block>.<export>` depending on whether the child still sits
  at its export, so allowlists need both forms; one canonical name (the leaf path) would remove the dual patterns.
- **H4 (low, known from the ding2017 audit):** `over_core` on a non-etch layer is a blanket permit; an `over_core_cells` regex (or a
  per-layer maximum extent along the guide) would make stray active boxes and lengthwise tracks (S2, S5) fail `etch`.
- **H5 (low, known):** a wire-only `via` whose connection joins leaves of two child blocks counts in every view item it touches.

## Not verified

Track, pad, tap and calibration positions against the mask drawing beyond the two compare crops used for S2 (fidelity lens). gdsjam
was not run (no servers); schematic PNG and pane renders not looked at (the export's fit and clash lines were read: 0 clashes in 37
views). Hugging Face files not checked (not yet published).
