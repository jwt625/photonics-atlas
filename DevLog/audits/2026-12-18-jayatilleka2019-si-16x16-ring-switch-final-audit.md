---
title: "Final audit: jayatilleka2019-si-16x16-ring-switch"
date: 2026-12-18
mode: fresh-context, read-only (skill step j, last pass before publication)
---

# Final audit: jayatilleka2019-si-16x16-ring-switch (2026-12-18)

Chip `pic_layouts/chips/jayatilleka2019-si-16x16-ring-switch/`, build of 2026-12-18 00:43 (after fix pass 1). Source: H. Jayatilleka et al.,
Optica 6, 84-91 (2019), arXiv:1812.09317. Everything that writes ran in a scratch copy of the chip, the harness and the web folder; the 60 files
of the chip (without `.scratch`), harness and web folder have the same sha256 before and after. "Die px" = px of `img_p05_1.png` x 0-1440
(= `references/fig5_die.png`, 1.9342 um/px); "close-up px" = px of `img_p05_1.png` (0.12048 um/px); picture minus drawn, x east, y down.

## Verdict

**Hold for N1, then publish.** One medium finding: the unit cells are right, the lattice is not. The cells' interior (column guide, ring
region, light square, dark bar, pad top and right edges) sits up to 2.8 px (5.5 um) east of the drawn cells in the right columns and up
to 1.4 px west in columns 3-6, with a row trend of 2.4 px. The coordinator's offset at (1177, 676) px is that lattice error (cell row 8, column 15),
not a misplaced ring inside the cell. Three low findings (pane fit of two band views, an ambiguous short label, one stale slab edge). All
earlier findings are fixed or fixed as ruled (D1701). Build deterministic, every step passes. The scorecard (step j2) is still due.

| Id | Severity | Finding |
|---|---|---|
| N1 | medium | Lattice pitch fitted to the bright pad centroids is 0.29 px per column and 0.12 px per row short; right columns drawn up to 2.8 px west of the picture |
| N2 | low | Band views "Rows 5-8" and "Rows 9-12" at 8.24 / 8.17 px (secondary 6.59 / 6.53), below the 9 / 7 px pane target |
| N3 | low | Tile short labels "R5-6 C1-4" use C for columns, the same schematic uses C1-C16 for the cross outputs |
| N4 | low | `platform.ring_box` east edge 24.518 um (close-up x 2153 px) while the white field ends at 2150-2151 px, as the re-measured square (2150) |

## Earlier findings

| Id | Status | Own evidence |
|---|---|---|
| F1 ring radius | fixed | `params.md` conflict removed; `cells.yaml` ring row carries the 66.1 px = 7.96 um circle fit; ring-centre note (2019.6, 1012.1) px = (8.45, 8.42) um |
| F2 M1 render colour | fixed | `render.yaml` M1 [160, 182, 170] near the field, with the outline note; `params.md` "Metal look" row |
| F3 outer box and square | fixed | GDS unit cell: NPP box x 2.711-13.795 um (close-up 1972-2064 px), CONT x 3.675-12.831 (1980-2056 px), slab square x 14.397-24.156, y 12.47-24.518 (2069-2150, 878.5-978.5 px); 0.60 um slab gap between box and square at y 21 um, the dark rim. Outline overlay on the close-up: box, contact and square on their edges |
| F4 origin and slab band | fixed | Origin (1949.5, 1082) in `cells.yaml` and `params.md`; I re-converted the position values of `cells.yaml` from their quoted close-up px with x = (px - 1949.5) 0.12048, y = (1082 - py) 0.12048 (bands, taper ends, ring box, square, outer box, contact, lead, pad centre, vias, tap, strip, dot bar and squares, ring-centre note): all agree within 0.001 um. Guide slab drawn 2.800 um in all guide cells |
| F5 doped quarter to the box | fixed | NPP outer region has a circular lower edge at r 8.7 um from the ring centre; DOPE_N and NPP overlap 2.69 um tall over the box width (radially 0.3 um); Fig. 4(a) cited in `params.md`, `cells.yaml`, `layers.yaml` |
| F6 page | fixed | `chip.yaml` locator "Fig. 5, p.88" |
| F7 listed features | fixed | Withheld list in `params.md`: left-band light patches, right-band X marks, sub-micron dots, blurred close-up spots, each with place and reason. Not drawn: in die x 73-91 and 1385-1401 px only WG, SLAB90 and FLOORPLAN (strip west ends at 92 px raw, 175.9-180.2 um after the 0.11 deg turn); MARK_DOT holds the 8 squares per cell only |
| F8 metal levels | fixed | `chip.yaml` "two metal levels read on the close-up" |
| S1 ring off its bus | fixed | `core_guard` counts 512 coupling regions within 205 nm; g9 (+0.8 um x) and g10 (+0.5 um y) caught (256 of 512) |
| S2 contact on etched area | fixed | NPP minus (SLAB90 + WG) = 0 um2, CONT minus silicon = 0; `heater_guard` checks it, g11 caught |
| S3 pane text | fixed, two views short | Root 9.11 / 7.29 px, 32 tiles 9.01-9.08, 256 cells >= 9, ground fits; b2 / b3 below target: N2 |
| S4 wire clashes | partly, as ruled (D1701) | 5625 clashes in 294 of 295 views (cells 3102, tiles 2031, bands 322, ground 167, root 3): 2113 on another wire's line, 2096 ends off ring / crossing symbols, 1024 through a box, 387 through a name, 5 touching. Rest needs the harness (H5) |
| S5 guards build-only | fixed (documented) | `guards.py` docstring states where they run and that an edited GDS is guarded only by a negtests run |
| S6 heater position | fixed | `_heater_position`: centred on the north axis within 0.5 um, reaches the north edge, chord of 12.55 um; g12 (1 um north), g13 (3 um east) caught |
| S7 pad metal over the core | fixed | `pad_metal_guard` plus narrowed `over_core` text in `layers.yaml`; g14 caught |
| S8 | no fix needed | as recorded |
| S9 slab steps | fixed (recorded as measured) | `slab_full` 3.07 and `slab_half` 2.65 both tagged with their close-up measurements |
| S10 crossing taper | fixed | `cells/devices.py` docstring: linear taper, assumed, edges turn by a few degrees by design |
| S11 scorecard | open | `scorecard.yaml` still missing; due before the upload (step j2) |
| H1-H5 harness | deferred (D1701) | not re-tested |

## N1 (medium): the lattice, not the cell

The coordinator's reading (bright square at about (1177, 676) px, ring 2-3 px east and 1 px north of the drawn ring) is correct for that cell,
which is row 8, column 15, the boxed cell of the close-up. Measured on that cell: column guide line +2.73 px, light-square centroid (+2.66, -1.70)
px, mean of the interior features (+2.71, -1.11) px. The cause is the lattice.

Method (scripts in the scratch folder, not committed): 210 of 256 cells (46 under the authors' paths, boxes and the left frame line excluded by
correlation with the median cell); per cell, on the raw picture: dark-line centroid of the column guide 4-12 px south of the crossing, centroid of
the dark bar west of the pad, half-level centroid of the light square, half-level pad edges (top and right; the left edge, see below), all minus
the drawn position (`blocks/plan.py` through the chip frame; checked against `render --compare` crops of cells 10.5, 10.16, 12.14 and 8.15).

Per column x and per row y, median over the cells of each column / row (px):

| Column | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Interior x (guide, bar, square) | -0.76 | -1.09 | -1.34 | -1.42 | -1.30 | -0.67 | -0.75 | -0.60 | +0.23 | +0.66 | +1.34 | +1.85 | +2.26 | +2.60 | +2.83 |
| Pad right edge | -1.71 | -1.91 | -2.08 | -2.16 | -1.67 | -1.47 | -1.30 | -0.83 | -0.35 | +0.14 | +0.61 | +1.25 | +1.75 | +1.81 | +2.62 |

| Row | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Interior y (square, pad top edge) | -0.53 | -1.01 | -1.51 | -1.69 | -1.63 | -1.70 | -1.37 | -1.05 | -0.91 | -0.61 | -0.20 | +0.07 | +0.38 | +0.73 | +0.27 | +0.37 (5 cells) |

Column 1 is under the authors' frame line and not measured. The row ground strip lines (two per row) and the row-guide line give the same row
trend within 0.3 px.

- The cell is rigid and right: light square minus column guide per cell, median -0.08 px (std 1.19); pad right edge minus guide -0.2 to -0.95 px
  in every column; dark bar and guide equal per column within 0.45 px. The close-up blurred to the die scale and registered on the mean of the 210
  cells: pad region (-0.15 to -0.30, -1.15 to -1.55) px, ring with square and contact (-0.35, -0.80), ring with lead (-0.60, -0.70 to -0.90),
  square (+0.20 to +0.45, -1.05 to -1.20) for blurs of 1.0-1.8 die px: the regions differ by at most 0.65 px in x and 0.75 px in y (1.3 / 1.5 um).
  The drawn ring-to-pad vector (-73.59, -35.94) um equals the close-up's (-73.84, -36.22) um (ring circle fit, pad outline centre) within 0.3 um.
- The lattice is off: interior x against drawn rms 1.58 px (max 2.96), y rms 1.07 (max 2.26). A uniform refit gives +0.29 px per column and
  +0.12 px per row (column pitch about 76.62 px instead of 76.329, row pitch about 76.61 instead of 76.489, i.e. 148.2 x 148.2 um, a square cell,
  against 147.6 x 147.9 drawn), residual rms 0.75 / 0.73 px; per-column and per-row offsets (the tables) leave rms 0.64 / 0.59 px.
- Why the pad fit missed it: the left half-level edge of the bright pad does not follow the trend (-1.0 to -2.0 px in most columns, -3 to -4
  px in columns 9-11), so the bright area grows from 40.7 px (column 2) to 44.1 px (column 16) with the light rim of the pad metal on its right;
  the bright-region centroids of `placement.yaml` follow that, not the pads.

Fix: refit `placement.yaml lattice` on the sharp interior features (column guide line south of each crossing, dark-bar centre, light-square
centroid, pad top and right edges) instead of the bright-pad centroids: about x0 136.5, dx_col 76.62, dx_row 0.07, y0 128.8, dy_col -0.197,
dy_row 76.613 px (re-derive `rotation_deg` from it); keep one uniform lattice (the chip's cell pitch is one value) and put the remaining
+-1.5 px curvature (columns 3-6, rows 3-6) into a comparison-only shift as for akazawa2026, or record it in `params.md` with its rms and maximum.
Update the lattice row of `params.md` (pitch, rms). Strips, bus, marks and edges are measured separately and stay; rebuild, rerun `run all`,
and check the per-column table again (target |median| < 0.7 px in every column and row).

## N2 (low): band views below the pane target

`schematic --pane`: b1 9.01 / 7.21 and b4 fit; b2 8.24 / 6.59 and b3 8.17 / 6.53 px (37 items each, the extra boundary ports of the middle
bands). On the b2 pane the tile labels are readable but struck by wires. Fix: either record the ruling (91 % of target, a further level costs a
click per cell) in the DevLog, or narrow the two views (fewer stacked `x8` boundary ports, shorter port names) until they reach 9 / 7 px.

## N3 (low): "C" for columns next to the cross outputs C1-C16

Tile short labels read "R5-6 C1-4", "R15-16 C9-12"; the same schematic labels the cross outputs "C1"-"C16" (the paper's names, Fig. 5), so
"C9-12" reads as cross outputs 9-12. The full titles ("Cells of rows 5-6, columns 1-4") are clear. Fix in `netlist_gen.py` before the upload
(the manifest is not overwritten once uploaded): for example "Rows 5-6, col. 1-4" or "R5-6 / col 1-4".

## N4 (low): white field east edge

`cells.yaml platform.ring_box` ends at 24.518 um, close-up x 2153 px, "the white square's east edge"; after the fix pass the square ends at 2150 px
and the white field beside the lead (rows 940-1056) half-levels at 2150-2151 px. 0.3 um, invisible on the die. Fix: x1 24.156 (2150 px) and
correct the comment.

## Runs

| Item | Result |
|---|---|
| Determinism | two builds in scratch, sha256 7f0ea018... both, equal to `outputs/layout.gds`; 1024 seams, guards clean |
| `run --chip ... all` (scratch) | RUN PASS: build; checks 0 in all 9 classes (wg, optical, metal, ports, bends, conn, nets, etch, active); lvs strict 2369 exact + 48 withheld, 0 strict findings, 0 errors, nets 257 / 257; lyp verified; preview; negtests 19 / 19 and guard cases g0-g14 15 / 15 |
| Outputs against the committed files | GDS, manifest, `golden_paths.json`, `report.md`, `.lyp` and `layout.png` byte-equal |
| Netlist generator | regenerated in scratch: byte-equal `netlist.yaml`, 294 blocks, 2417 instances, 2096 connections, 257 nets; L1 (1, 15), L16 (1, 30), diagonal (31, 30) |
| `checks --selftest` | PASS (143 cases) |
| `scripts/build_pic_layouts.py --check` | 19 chips valid |
| ruff check on the chip folder | all checks passed |
| Wire kinds | every cell view 4 dashed (heater to lead, lead to pad, heater to ground tap, tap to ground) and 6 solid; tiles and bands 8 dashed (ground); ground view 32 dashed; none electrical drawn solid |
| Published names | `lvs.yaml`, `lyp.yaml`, `chip.yaml` files, manifest `design.gdsFile`: all `jayatilleka2019-si-16x16-ring-switch_layout_20261218.*`; `generatedAt` 2026-12-18 |
| Plain words | `chip.yaml`, manifest names, notes and 763 distinct schematic texts: no internal ids, decision ids, DevLog references, agent names or paths (component ids only in the harness's standard connection notes and `layout.note`, as on the other chips); only non-ASCII character the printed (C) of the licence |

## Not verified

gdsjam itself (draw order and panes judged from the harness pane renders). The withheld 48 port couplers were not re-traced. The N1 offsets are
medians of feature centroids on a 1.93 um/px picture; single cells scatter by about 1-1.6 px.
