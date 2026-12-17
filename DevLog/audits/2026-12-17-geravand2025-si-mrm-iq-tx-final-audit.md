---
title: "Final audit: geravand2025-si-mrm-iq-tx"
date: 2026-12-17
mode: fresh-context, read-only (skill step j, last pass before publication)
---

# Final audit: geravand2025-si-mrm-iq-tx (2026-12-17)

Chip `pic_layouts/chips/geravand2025-si-mrm-iq-tx/`, GDS sha256 24d2a237... Source: A. Geravand et al., Nature Photonics 19, 740-750 (2025), read in
arXiv:2412.17986v1. Everything that writes ran in a scratch copy; chip, harness, web and paper folders have the same hashes before and after.
Positions are px of the die picture (2075 x 568, 1.922 um/px), x and y from the top left.

## Verdict

**Fix first: N1 only (two numbers), then publish without another audit.** No high finding, one medium (N1), five low (N2-N6). N1 changes the GDS: two guides
were measured on the authors' dashed frame line instead of on the guide, and are tagged `[measured]`. N2 is worth taking in the same rebuild.
The N1 values and the fill limits of N2 were tried in the scratch copy: all 9 check classes 0, strict LVS 0 findings, all negative and guard tests caught.
`scorecard.yaml` does not exist yet and is still due before the upload.

## Earlier findings

| Id | Status | Own evidence |
|---|---|---|
| F1 / S1 schematic wires | fixed | All 19 views looked at: no wire through a foreign box, G west, S and G east each on their own line, spiral end off the arm guide. `--clashes` 0 in 19 views |
| F2 input and output | fixed | Edge coupler 1 in, edge coupler 7 out, gratings 3 and 5 second ports; agrees with Fig. 4(a) and p.13 |
| F3 scale evidence | fixed | Printed bar and active-area band are two lines in `scale.yaml`, `params.md` and the card |
| F4 missing fill columns | fixed | Ten columns and the patch drawn where the picture has them; the pair at (1155, 328) is gone |
| F5 stepped bus | fixed | Rows end at the right edges of the leads; both corners round. The same corner on the other common lead is still square, see N4 |
| F6 / S6 trench columns | fixed | Table below. Detector loop to next opening now 9.6 / 10.1 / 11.5 / 8.9 um (was 6.8 / 8.5 / 9.8 / 6.2; close-up 11) |
| F7 short trench pieces | fixed | Five pieces drawn as rim only, on the picture at x 544, 633 and 860 and at columns 1, 2 |
| F8 locators | fixed | RF probe p.13, wire bonds p.12, edge couplers p.13 |
| F9 ring close-up origin | fixed | Guides at y 184.0 and 103.4, middle 143.7; cell uses 144.2, so 0.1 um off. Heater, contacts, slab and leads on the close-up within 1-3 px of it |
| F10 conflicts, identities | fixed | Three close-up bars, the strip arrow and the two identities are in `params.md`. Older bar readings left in one comment, see N6 |
| S2 ring whole and in place | fixed | Guard: 19 pieces, 14 loops, no gap under 195 nm; cases g1 to g5 caught |
| S3 germanium, implant, slab | fixed | Three entries in `active.devices`; cases ac, ad, ae caught |
| S4 bend floor | fixed | Floor 4.0 um, reduced radii listed with reasons, case g7 (arm 3 at 10 um) caught |
| S5 via beyond the plate | fixed | All 48 vias lie inside both of their layers |
| S7 reasons | fixed | Two unused exceptions gone, rim and contact wording corrected |
| S8 scale in code | fixed | `geom.len_um_to_px` used |
| S9, S10 | fixed | 4.05 um and the reduced radii in `params.md`; the count of five is no longer a stated count |
| S11, S12 | as ruled | Dates are the publication day; no reformatting. Scorecard open |

### Trench columns, re-measured

Own measurement: pairs of green highlights at the rim corners, straight line through all pairs of a column, read at y 205.

| Column | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Drawn | 317.65 | 339.55 | 544.10 | 633.35 | 860.45 | 950.55 | 1179.55 | 1269.65 | 1496.40 | 1517.85 |
| Measured | 317.50 | 338.95 | 544.04 | 633.20 | 860.52 | 950.72 | 1179.43 | 1269.03 | 1496.27 | 1517.37 |
| Drawn minus measured | +0.15 | +0.60 | +0.06 | +0.15 | -0.07 | -0.17 | +0.12 | +0.62 | +0.13 | +0.48 |

Columns 3 and 9, moved most, are right. Columns 2, 8 and 10 may sit about 0.5 px (1 um) too far right, at the edge of the stated +-0.5 px. Column 10 rests on four
pairs. No change asked.

### Dummy fill

16359 pairs. No square overlaps another, or any guide, trench, rim, heater, implant, contact or metal shape. Smallest distances: guide 16.6 um, trench opening 23.7, heater 24.9,
implant 42.1, upper metal 21.2, lower metal 25.5 um. The 16.6 um is at (168, 320), the block left of the arm guides of the lower combiner: its place follows the picture, the guide is
under the authors' line (+-2 px), so the number is as uncertain as the guide.

| Block | Picture against drawing |
|---|---|
| Coupler 3, close-up at its own scale: strip above the heater (15 pairs), between the leads (7), left of them (5), left patch (7), single pair, both points of the large block, stepped block | number of pairs and rows equal, every outline on its square by eye (5x overlay) |
| Coupler 3 strips, die | one row each; best fit (-1.5, -1.0) px |
| Coupler 1 strips, die | one row each, 15 and 6 pairs; best fit (-1.5, -1.5) and (-1.25, -1.75) px |
| Coupler 2 strip, die | one row, 15 pairs; best fit (-1.5, -1.5) px |
| Between leads: (656, 237), (657, 291), (362, 344), (865, 375), (83, 386), (71, 266) | within 0.25 px, correlation 0.96-0.99 |
| Row above the pads, 17 blocks x 83 to 1362 | within 0.5 px, correlation 0.95-0.99 |
| Beside the signal leads, (654, 138), (972, 138), (1290, 139) | within 0.25 px, correlation 0.93-0.94 |
| Between grating couplers, (1876, 271), (1942, 271), (1942, 205), (1979, 458) | within 0.25 px, correlation 0.97-0.98 |

The common offset at the tunable couplers is not an error of the fill: the highlights of the trenches there are shifted the same way against the leads (about -1.9 px in x), and on the
close-up fill, trenches and leads agree. The differences left elsewhere are in N2.

## New findings

### N1 (medium) Two guides drawn on the authors' dashed frame line

The vertical dashed line of the "Edge/vertical coupler array" frame runs at x 1876.0. Two guides next to it were given its position:

| Guide | Value in `config/placement.yaml` | Guide on the picture | Error |
|---|---|---|---|
| Final combiner, lower output, return guide 2 to grating coupler 5, vertical run y 422-467 | `returns.turn_x[1]` 1876.0 | 1879.0 | 3.0 px = 5.8 um |
| Grating coupler 3 to the first tunable coupler, vertical run y 97-170 | `routes.gc3.x3` 1876.0 | 1874.0 | 2.0 px = 3.8 um |

Evidence: mean green profile of the rows between the dashes. Return guide 2 has its peak at 1878.5-1879.5, the other one at 1873.5-1874.5; 1876 shows only the dashes. On a 10-14x crop both
guides run clear beside the line. The neighbours (1863.8, 1869.6, 1880.5, 1887.5, 1887.9) are right.

Fix: `turn_x: [1887.5, 1879.0, 1869.6, 1863.8]` and `gc3: {..., x3: 1874.0}`; run `netlist_gen`, then every step of the runner. Tested.

### N2 (low) Fill rows missing at the lower edge, one pair too many

| Place | Picture | Drawn | Fix |
|---|---|---|---|
| Band below the lead of pad 22, x 1484-1765 | ends at y 558-559.5 (four rows) | ends at 554.9 (three rows), 82 pairs missing | `other_window_px` second entry: 557.5 to 558.6. Tested |
| Below grating coupler 8, x 1885-1940 | field starts at y 547 | starts at 551, one row of 16 pairs missing | half height of the window of this coupler 34.8 instead of 36.0. Not for all couplers: the same change adds a row at (1994-2050, 394-399) that the picture does not clearly show |
| (523, 172) | tail of the field ends at y 171.5 | ends at 174, one pair too many | drop the last pair |
| L-shaped block x 1486-1785, y 460-505 | upright part x 1766-1786 | 1763.5-1784.5, about 2 px too far left | a `shifted` entry of its own, or name it in `params.md`: the list of what stays on the large lattice leaves it out |

### N3 (low) Corners of the nested guides at the lower left too tight

Measured along the diagonal of the corner, the three return guides at (25, 443), (31, 433) and (36, 422) have a radius of about 20-23 um, the outer neighbouring guide about 20 um. They are drawn with
Euler corners of 9 um (about 9.5-11.5 um by the same measure), up to 2.5 px (5 um) off at the corner. The upper corner at (25, 226) is about 10 um and right. So
`loop_radius_um` "[measured: corners of the nested lines at the left end]" holds for the upper corners only.
Fix: about 20 um for the lower corner of `ra2`, `ra3`, `ra4` and `nb_outer`, each with its tag; or state the upper and lower values in `params.md` as a known difference.

### N4 (low) Common lead of pad 2 has a square outer corner

At (124.3, 234.9) the picture shows a round corner, radius about 6 px (12 um). Drawn square; the two like corners of the other common lead were rounded (F5).
Fix: the same corner cut with radius 6.0 px +-1.5.

### N5 (low) Ends of the lower-metal links

| End | Upper metal ends, picture | Drawn | Short by |
|---|---|---|---|
| Link of photodetector 1, upper contact, right end | x 640.8 | 647.8 | 13 um |
| Link of photodetector 1, lower contact, right end | x 688.3 | 693.8 | 11 um |
| Link of photodetector 3, lower end at x 1065 | y 378.8 | 382.9 | 8 um |
| Other ends | | | 2-6 um |

At the two horizontal links the bright windows are longer along the lead (about 23 x 13 um with glare) than drawn (8 x 14 um). The numbers 8.0, 4.0 and 7.0 stand in `blocks/dc.py` without a tag.
Connectivity is right.
Fix: move overlap and window size to `cells.yaml` `trace` with tags, overlap 14-20 um at the right ends; or leave the shape and record the difference.

### N6 (low) Wording

- `config/cells.yaml` `scales`: bar readings 78.2, 85 and 51.4 px against 78.4, 85.4 and 52.6 px in `scale.yaml` and `params.md`. My reading: 79, 85 and 52.3 px. Use the second set in the comments.
- Manifest: "d.c. pads of the rings 1 and 2" should read "d.c. pads of rings 1 and 2" (same for 3 and 4).
- `stated_counts.tunable_couplers` cites only the two stages of p.12 for the count 3; Fig. 4(a) p.8 draws three. Add that locator.

## Regressions

| Item | Result |
|---|---|
| Determinism | two builds byte-identical to `outputs/layout.gds`; manifest, report, golden paths, `.lyp` and preview byte-identical |
| Generator | `netlist.yaml` byte-identical |
| Checks | 9 classes, 0 findings; self-test 143 cases pass |
| LVS | strict, 189 of 189 exact, 0 strict findings, 30 nets |
| Negative tests | 30 of 30 caught, guard cases g0 to g7 as expected |
| Counts | `chip.yaml` 109 cells, 189 components, 174 connections: equal to GDS and manifest |
| Names and dates | 20261217 / 2026-12-17 in `chip.yaml`, `lvs.yaml`, manifest, `.lyp` |
| `build_pic_layouts.py --check`, ruff check | pass |

## Own look at the pictures

Die, at 4-6x with outlines: left end and combiners, pads 1-6, rings 1-2 with the arm steps, pads 7-12 with the links, ring 3 with photodetector 3, pads 16-21, stepped bus, tunable couplers, upper
edge, both ends of the coupler array. Apart from N1-N5 guides, leads, pads, trenches and fill lie on the picture.

- Electrical: 22 pads, 24 single and 2 common leads, 4 links, 12 RF pads; nothing metallic on the picture is left out. The cut pad at the left edge is the neighbour's.
- Ring close-up: guides, heater ring and legs, contact arcs, windows, slab, spiral and RF tapers on the picture.
- Photodetector close-up (ring 3): plates, heads, windows, bars, tapers, Y branch, loop, rim and trench opening within 1-2 px.
- Tunable-coupler close-up (unit 3): bends, trenches, heater, windows, leads and fill within about 1 px.

## Schematic

Light path followed in the netlist: edge coupler 1, tunable coupler 3, tunable couplers 1 and 2, rings 1-4, phase shifters 1-4, upper and lower combiner, I/Q phase shifter on the lower side, final combiner, return
guide 3, edge coupler 7; no open end. Grating coupler 3 reaches the same ports. This is the circuit of Fig. 4(a), with the two extra arm heaters of the picture. Optical wires solid, electrical dashed.
Ground and signal are separate nets and separate wires at every ring.

## Published text

`chip.yaml`, manifest names, notes and descriptions read in full: true against the paper apart from N6, plain words, no internal ids, absolute paths, e-mail, names of people other than the authors, or
non-ASCII characters. The GDS holds no local path.

## Not checked

- gdsjam itself (draw order and cross-probing in the viewer); the schematic was judged on the rendered views.
- Guides under the authors' drawn lines (arm steps, combiners, tunable couplers 1 and 2 on the die): the lines cover them.
- Fill blocks under the red band and between the arm steps: seen on the crops, no usable fit.
- The links to Hugging Face (not uploaded yet) and the other chips with the changed harness.
