---
title: "Final audit: stabile2016-inp-4x4-ring-switch"
date: 2026-12-19
mode: fresh-context, read-only (skill step j, last pass before publication)
---

# Final audit: stabile2016-inp-4x4-ring-switch (2026-12-19)

Chip `pic_layouts/chips/stabile2016-inp-4x4-ring-switch/`, GDS sha256 3dec9886d947035831e8c6c50714d1a4fd4da15ae370d142c99ac111fecbc0aa
(as claimed by the fix pass; measured on the committed file and on both of my builds). Source: R. Stabile, P. DasMahapatra and K. A.
Williams, IEEE Photon. Technol. Lett. 28(24), 2874 (2016), Fig. 2 (`img_p02_1.png`, 1319 x 488 px: (a) mask drawing at 8.695 um/px,
(b) photograph) and Fig. 1 (element drawings). Everything that writes ran in a copy of the harness and the chip folder in a scratch
directory with the repository venv's Python, no network, no servers. The chip folder and its two web files hash the same before and after
(31 files outside `.scratch/` and `__pycache__/`). Picture px are px of `img_p02_1.png`.

## Verdict

**PUBLISH AFTER N1-N4.** No high finding. All seventeen earlier findings (F1-F8, S1-S9) are fixed as claimed, each checked on my own
measurement or probe. Three new medium findings, all placement errors of 4-10 px that both earlier audits passed: the tap 1-3 loops lie
3.7-4.6 px outside the drawn loops and run 90 um under the output SOA contact metal (N1); the tap 4 riser is drawn vertical 2-7 px west of
the drawn slanted riser, its photodiode facing north instead of west (N2); the eight east pads are drawn 4.3 px (plain) and 10.3 px (PIN)
too far west (N3). One low finding that must be fixed before upload because it is published text that contradicts the layout: the
manifest provenance still says the calibration circuits are withheld and the crossing plan assumed (N4). Four further low findings
(N5-N8), text and one 6 px lead jog. The calibration ring is a fair same-design inference, not a guess (N5 asks only for a stronger tag).

## Runs

| Item | Result |
|---|---|
| `run --chip ... all` (copy) | RUN PASS: build, checks (9 classes 0), lvs, lyp, preview, negtests 19 / 19 (a-s), guards 23 / 23 (g0-g18 incl. five g0 cases for the new guards) |
| Determinism | two builds byte-equal to each other and to the committed `outputs/layout.gds` (3dec9886...); manifest (ed37703f...), `golden_paths.json`, `report.md`, `.lyp` and `layout.png` byte-equal to the committed files |
| Build log | 120 seams; core 61 pieces / 61 loops, no gap under 1000 nm; 52 rings at 1305.02 um; 7 Euler corners; whispering-gallery bends on their radius; couplers 44 at 1.1 um and 32 at 1.56 um; ACTIVE / PADOPEN in their cells; tracks over guides as listed; 48 electrodes over their couplers; 161 cells |
| Generator | `netlist_gen.main()` on the copy: `netlist.yaml` byte-equal (345 instances, 168 connections) |
| `checks --selftest` | PASS (143 cases) |
| Checks | wg 0, optical 0, metal 0 (72 nets / 72 labels, 0 short, 0 floating), ports 0 (16 allowlisted open ends: 8 facets, 4 calibration hooks, 4 tap hooks, each pattern used), bends 0, conn / nets / etch / active 0 |
| LVS strict `--check` | 336 exact + 9 withheld (8 facets, cell label), strict findings 0, errors 0; stated counts 16 / 48 / 8 ok; nets 72 = 72; `clear_wires` 0 findings in 37 views |
| `lyp --check` | 7 entries in 3 groups, 1 hidden (NET_LABEL) |
| `scripts/build_pic_layouts.py --check` | 22 chips valid |
| `ruff check` on the chip folder | all checks passed |
| Counts | chip.yaml 161 cells / 345 components / 320 connections = build and manifest |
| Hygiene | 28 text files of the chip and web folder: no absolute paths, personal data, decision ids, DevLog references, agent names or non-ASCII; `[atlas: cmp_...]` only in params.md source columns; manifest names / descs / notes free of coordinate shorthand and route codes; `micrograph.jpg` 1319 x 488, no EXIF; `gdsjam_example_id` not set |
| Schematic | panes of root, `cal` and `cal1b` looked at: calibration ring, two photodiodes and pads, optical solid, electrical dashed; text 9-17 px |

## Earlier findings

| Id | Status | Own evidence |
|---|---|---|
| F1 calibration circuits | fixed | Drawn as one racetrack ring between the folded input guide and the drop guide in all four columns; 12x `--no-grow` compare of column 4: the three lines at 314.1 / 318.8 / 323.8 px against the drawing's 314.4 / 319.4 / 324.3, hook at 332.4 against 332.75, west and east outputs on the drawn verticals, both left U-bends and the right U-bend where the drawing has them. Withheld count 13 -> 9 |
| F2 fan tracks | fixed | Picture red mask against the GDS M3 raster (my threshold R - (G + B) / 2 > 18): top fan, electrode tracks (x 280-622, y 106-197) picture metal more than 3 px from the layout 0.65 %, maximum 5.0 px; layout metal more than 2 px from the picture 0.1 %, maximum 3.0; bottom fan (y 336-388) 0.02 % over 3 px, maximum 3.2 px (was 13.4 and 9.8). 8x overlay of the column 4 east fan: the tracks follow the drawn curves |
| F3 tap stubs | fixed | Stubs on the photodiode nets at x 229-232.5 / 221.5-225 / 214.5-218 px to 180 / 150.5 / 121.5 px; the drawing's pink bars at 228-231.5 / 220-223.5 / 214-217 px; within 1-1.5 px |
| F4 electrode length | fixed | cells.yaml 450 um with the p.2 locator and the 1.20 um/px horizontal Fig. 1(c) scale in the header |
| F5 deep windows | fixed | `ring_element` adds the vertical-arm windows below the b turn, above the a turn and at the row 1 north turn, minus the core; etch 0 |
| F6 crossing | fixed | "plain 90 deg intersection of two 2 um guides [measured: Fig. 1(a), 1(c)]; arm 10 um [assumed]" in cells.yaml and params.md |
| F7 shorthand | fixed | calibration notes gone (drawn); cell label note reads "between columns 3 and 4 above row 1" |
| F8 cell label | fixed | reason names the framed bright text block on the photograph |
| S1 self-certified bends | fixed | `wgm_guard` and `ring_length_guard` in guards.py; g11 (ob1 right angle), g12 (ca1a right angles), g13 / g14 (ring-1 east bend at 5 um, 12 rings: 1307.94 um) caught; `bends.smooth.cells` includes `tap` |
| S2 tracks along guides | fixed | `track_guard` (crossing at most 65 um along a guide) with six listed exceptions, each with a reason; g18 (track laid 120 um along h11) caught. The lane-band metal mask agrees with the drawing to 0.3 / 0.5 % over 2 px, so where the layout runs a track over a guide the drawing does too |
| S3 gap guard | fixed | `gap_guard` 44 x 1.1 + 32 x 1.56 um at 0.01 um; g15 (ring 1 moved 0.5 um north) caught with 26 findings |
| S4 active overlap | fixed | `min_overlap_um: 1.9` on all five entries; negtest p now 1.5 um (caught, 8) |
| S5 stray ACTIVE / PADOPEN | fixed | `layer_guard`; g16 and g17 caught |
| S6 negtest e | fixed | note now honest ("every cell under it is reported"); new case s (pr2 with two right-angle jogs) caught by `bends` |
| S7 manifest text | fixed | facets "facet of input guide 1", element descs append "with the input bus to the next element ... and the output bus from the element below" |
| S8 dual-name allowlist | fixed | in-block alternatives dropped; each of the three patterns used (8 / 4 / 4) |
| S9 floor | n/a | 20 um floor, `exceptions: []`, no self-granted floor |

## Calibration ring: inference or guess

Fair same-design inference. Row profiles through the middle of the U-bends (y 316-322 px for the calibration ring, y 296-302 px for
the row 4 element rings), sub-px peak centres relative to each column centre:

| Column | Calibration ring west / east apex (px) | Row 4 element ring west / east apex (px) |
|---|---|---|
| 1 | -35.8 to -35.9 / +35.9 to +36.2 | -35.7 to -35.9 / +35.8 to +36.1 |
| 2 | -35.4 to -35.5 / +36.1 to +36.3 | -35.3 to -35.6 / +36.0 to +36.2 |
| 3 | -35.5 to -36.2 / +35.7 to +35.8 | -35.5 to -36.0 / +35.7 to +35.9 |
| 4 | -35.8 to -36.0 / +35.9 to +36.0 | -35.6 to -35.9 / +35.8 to +36.0 |

The calibration racetracks have the element rings' horizontal extent within 0.3 px (2.6 um) in all four columns and the element line pitch
(4.98 px = 43.3 um against 44 um); no electrode metal lies on them. Their straight length is therefore measured (circumference within about
+-10 um of 1305 um); only the gaps (1.1 um) and the 20 um bends rest on the element design, and those are below the drawing's resolution
anyway. Drawing it is right; the tag should say what is measured (N5).

## Placement and electrical regions

- Die compare and overlays at 4-16x (`--no-grow` for the guide crops): calibration circuits, fans (top columns 1-2, column 4 east;
  bottom columns 1-2), calibration output guides (their 20 um corners sit on the drawn curves within 1-2 px), ring bends, crossings,
  through-port S-bends, tap stubs: within 1-2 px. Exceptions N1-N3, N7.
- Electrical regions: 72 pads, 48 electrodes, 44 fan tracks, 5 lanes per column, 8 SOA contacts and tracks, 16 photodiode contacts and
  tracks, 3 tap stubs: all drawn; the east pads are mis-sized (N3). No high-speed line on the die (lumped DC electrodes). Nothing the
  drawing shows is withheld except the eight facets (plan view not resolved; the guides run to the frame) and the cell label text.

## New findings

### N1 (medium) Tap 1-3 loops drawn outside the drawn loops and under the SOA contacts

Locator: `config/placement.yaml` `taps.loop_corner_x: 199.0  # [measured: loop apex at 202.6 px (202-203); the Euler corner vertex lies
about 3.5 px beyond the apex at 65 um]`; `blocks/plan.py` route `tp<j>` (Euler, `waveguide.loop_radius_um` 65); cells.yaml
`waveguide.loop_radius_um`.

Measurement: ridge centres of the drawn loop (sub-px row peaks of (B - R) x darkness, 15-19 rows per tap) fit circles with rms 0.09-0.14
px; the layout core centre line probed on the same rows:

| Tap | Drawn circle centre (px), r | Drawn west apex (px) | Layout at mid-height (px) | Layout outside the circle, median / max |
|---|---|---|---|---|
| 1 | (213.6, 178.6), 11.28 px = 98 um | 202.3 | 199.0 | 3.7 / 4.4 px |
| 2 | (213.8, 149.8), 11.46 px = 100 um | 202.3 | 199.0 | 3.7 / 4.2 px |
| 3 | (214.0, 122.2), 10.45 px = 91 um | 203.5 | 199.0 | 4.6 / 5.5 px |

A loop of two 90 deg Euler corners joined by a vertical straight has that straight on the corner vertex line, so `loop_corner_x` 199.0 puts
the apex at 199.0, not at the measured 202.6 (the "3.5 px beyond the apex" holds for a single 180 deg turn, not for this route). The SOA
output boxes end at 200.5 px: GDS intersection of the `soa_out1-3` M3 with `tp1-3` core is 184.5 um2 each (x 198.9-200.8, y 176.0-186.4 /
147.3-157.7 / 118.5-128.9 px), i.e. about 90 um of each loop under the SOA contact metal, where the drawing shows the loop 1.8-3 px clear of
the box. No class or guard sees it (`track_guard` reads `ld_*` tracks only). Visible on the 10x and 16x overlays (`taps10`, `soaout16`).

Fix: draw each loop at the measured position: either as the measured circular arc (the skill's measured-bend exception; centre and r per
tap above, tagged `[measured: Fig. 2(a), circle fit of the loop ridge, rms 0.1 px]`), or keep the Euler route with the vertical leg at the
measured apex (`loop_corner_x` 202.6, tap 3 203.5) and refit the corner radius to the loop height. Rerun `run ... all`; check that no SOA
M3 lies on a `tp` core (worth a line in `track_guard` or `layer_guard`: device metal of `soa` only over its own guide).

### N2 (medium) Tap 4 riser and photodiode

Locator: `config/placement.yaml` `taps.arrow` tap 4 `[202.0, 81.5]` ("heads north, its arrow at (200, 80) px is drawn 2 px east so the
turn clears the SOA box"); route `tp4`.

Measurement (16x enhanced crop `tap4_raw16`, ridge rows): the drawn guide leaves the arrow eastward along y 81 to x 204, then descends as a
slanted line: x 204.0 at y 81.5, 206.5 at 84.5, 207.5 at 88.5, 208.5 at 92.5, 209.4 at 95.5, 211.7 at 101.5 (blurred under the pink tracks
at y 96-100). The layout riser is vertical at x 202.0 from y 81.5 to 96 and turns east with a 65 um Euler corner: 3.6-7.4 px west of the
drawn guide over y 82-95. The drawn arrowhead is at x 196.5-201, y 80-83, pointing west (tip at about 197 px), reached from the east;
the layout photodiode sits at (202, 81.5) facing north at the top of the riser.

Fix: route `tp4` from the tap guide's west end along the measured slanted riser (one S-bend or two Euler corners at the measured
points), then west along y 81 into the photodiode at the drawn arrow (port facing west, about 198-200 px); adjust the `pin_tap4` track end
to the moved contact. Tags `[measured: Fig. 2(a) 16x ridge]`. The SOA out 4 box (y 89.5-106.5, x to 200.5) is clear of a riser at x 204-212.

### N3 (medium) East pads drawn too far west

Locator: `config/placement.yaml` `pads.right: {x: [624.5, 654.0], ...}` (one x range for all eight); layers.yaml PADOPEN `over_core`
("the east photodiode pads lie over the ends of the through-port guides").

Measurement: column profiles of R - G on the pad rows clear of the PIN text (rows y0 + 2-4 and y1 - 4-1 of each pad), half-intensity edges;
confirmed on the 9x pink-enhanced crop and the 7-8x overlays (`east8`, `eastpin7`, `east_pair9`):

| Pads (y px) | Drawing x (px) | Layout x (px) | West edge off |
|---|---|---|---|
| 157-175, 181-199, 204-222, 319-338 (plain) | 628.8-653.0 | 624.5-654.0 | 4.3 px (37 um) |
| 227-245, 250-268, 272-291, 296-314 (PIN) | 634.8-653.0 | 624.5-654.0 | 10.3 px (90 um) |

East edges agree within 1 px. The band at 624-628 px beside the pads is a separate vertical track on the drawing (feeders of the pads at
204-222 and 319-338 px, visible between the pad rows at y 224, 236, 314), which the layout merges into the pads. The PIN arrowheads
(631-634 px) end just west of their pads on the drawing; in the layout they lie on the pads, so PADOPEN covers the four guide ends
(480 um2) only because the pads are too wide. Metal mask: layout metal more than 2 px from the drawn metal 3.4 % in x 622-660, all on the
pads' west columns (maximum 5.4 px at x 624). The earlier audits checked pad centres along the rows, not the east pads' x extent.

Fix: `pads.right` per class: plain pads x [628.8, 653.0], PIN pads x [634.8, 653.0] `[measured: R - G half-intensity edges]`; draw the
feeder tracks at 624-628 px as the drawing shows; join each through-port photodiode contact to its pad's west edge; drop the PADOPEN
`over_core` clause if no opening covers a guide any more. Recheck metal, nets and the east 8x overlay.

### N4 (low, fix before upload) Stale provenance text

Locator: `config/lvs.yaml` `provenance.source` -> manifest `provenance.source` (gdsjam info panel): "the calibration circuits and the
facets are withheld; crossing plan, tap gap, photodiode size and contact plan are assumed". The calibration circuits are drawn (F1) and
the crossing plan is measured (F6). Fix: "the facets and the cell label are withheld; calibration ring gaps and bends, crossing arm length,
tap gap, photodiode size and contact plan are assumed". Re-export the manifest.

### N5 (low) Calibration ring tag understates the evidence

Locator: netlist `cal<j>` source `[assumed: the ring of the switch elements, 1305 um, 1.1 um gaps, 20 um whispering-gallery bends]`;
`cells/devices.py` `cal_circuit` docstring; params.md Assumed values "Calibration ring ... the crops resolve the topology, not the ring
dimensions" and "Not resolved by the picture: ... the calibration ring dimensions". Evidence: table above (apexes equal to the element
rings within 0.3 px in all four columns, pitch 4.98 px). Fix: `[measured: Fig. 2(a), U-bend apexes +-35.4 to +-36.3 px from the column
centre, equal to the element rings within 0.3 px; line pitch 4.98 px] [assumed: gaps 1.1 um and 20 um bends of the element design, below
the drawing's resolution]`; params.md "Not resolved" -> "the calibration ring gaps and bend radius".

### N6 (low) Cell label filed under the calibration block

Locator: netlist `cell_id` `block: cal`; manifest component `subsystem: cal`. The label sits between columns 3 and 4 above row 1, far from
the calibration circuits below row 4; in gdsjam it lists under "Calibration circuits". Fix: attach it to the top (or a marks block).

### N7 (low) Output SOA 2 lead joins its box 5-6 px high

Locator: placement.yaml `leads.soa_out2` (`[210.0, 150.0], [199.0, 150.0]`). The drawn lead continues south at x 208-212 to about y 157
before entering the SOA box (picture metal at (208-212, 157) 6 px from the layout metal, 16x crop `soaout16`); the layout jogs west at
y 148.4-151.7. Fix: move the jog to the measured y (about 155) if the box edge allows; else note it.

### N8 (low) Schematic short labels with a / b ids

Locator: netlist `short` of `pin_cal<j>a` / `pin_cal<j>b` ("PD cal 1a", "PD cal 1b"), visible on the `cal<j>b` panes. The full names say
west / east output; the letters are identifiers. Fix: "PD cal 1 W" / "PD cal 1 E" (or "drop" / "through").

## Not findings (checked)

- Calibration output guides: drawn with 20 um whispering-gallery corners; the drawing's corners read 2-5 px radius, at the blur; the
  overlay lies within 1-2 px along all eight.
- Thick dark-blue areas at the ring bends on the drawing are the shaded deep-etch regions; the layout bends sit inside them (16x crop).
- Picture guide pixels more than 3 px from the layout core cluster only at those shaded bends and at the taps (N1, N2).
- Column 4 lanes: on the drawing they merge into one 601-616 px band between rows; the layout's five lanes at 600-621 px lie inside it
  and the lane-band mask agrees (0.3 / 0.5 %).
- Track over guide exceptions: broad by owner (every electrode track over its own element) but each reasoned; the metal mask agreement
  supports them.
- gdsjam not run (no servers); Hugging Face files not checked (not yet published).
