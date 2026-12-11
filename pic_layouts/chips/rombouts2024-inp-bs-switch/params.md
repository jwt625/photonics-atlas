# Parameter sheet: Rombouts et al. 2025, O-band InP 4 x 4 SOA broadcast-and-select switch

Source: M. Rombouts, A. Rasoulzadeh Zali, S. Andreou, L. Augustin, N. Calabretta, "Design and Demonstration of an
O-Band InP Monolithically Integrated SOA-Based Broadcast and Select Optical Space Switch", J. Lightwave Technol.
43(7), 3141 (2025), doi:10.1109/jlt.2024.3521501. Atlas source id `lit:rombouts2024`. License as printed (p.1): "©
2024 The Authors. This work is licensed under a Creative Commons Attribution 4.0 License." Locators: page numbers of
the published PDF (12 pages, first page 3141).

Tags: `[paper: p.N ...]`, `[atlas: component_id]`, `[measured: ...]` (on the die photograph, image px, origin top
left), `[estimate: range]`, `[assumed]` (with reason). Scale for px -> um: 2.89 um/px (config/scale.yaml). Full
per-value tags and px readings: config/placement.yaml (anchors), config/cells.yaml (cell values), config/scale.yaml.

## Die photograph

| Item | Value | Locator / tag |
|---|---|---|
| Figure | Fig. 2(a), photograph of the fabricated 4 x 4 switch | [paper: p.3 Fig. 2] |
| Embedded image | `img_p03_1.png`, 782 x 1452 px, RGB; local copy `references/fig2a.png` (identical pixels) | [measured: PDF page 3 image] |
| In-image labels | "MMI", "wg", "wg c5", "1x8" in white boxes (figure annotation, not drawn); "SPANKE 4X4", "Designed by:" (etched text) and "SMP01" / "23C19" (gold text) on the die (drawn, see Text and marks) | [measured] |
| Not in the image | port labels i1-i4 / o1-o4 and the MMI / SOA schematics of Fig. 2 (page vectors) | [measured] |
| Rotation | 0 deg (fabric rows horizontal within 0.3 px over 400 px) | [measured] |
| Die outline | x 2.5-777.5 px, y 4.0-1446.5 px (outer bright edge band); inner frame line at x 21 / 765, y 32 / 1427 | [measured] |
| Bond wires | dark wires on most pads (north and south rows) | [measured]; not drawn (not part of the die) |

## Scale (no scale bar)

| Line | px | physical | implied um/px | Locator / tag |
|---|---|---|---|---|
| Fabric SOA bars, sum of 14 | 2400 | 6956 um | 2.86-2.94 (2.898) | [measured: butt-joint dips +-2 px]; [estimate: p.5 Fig. 10 SOA length axis readings, matched by rank; only 600 and 550 um are printed] |
| 1 x 8 SOA bars, 500 + 450 + 200 um | 399 | 1150 um | 2.84-2.92 (2.875) | [paper: p.3 Sec. II] |
| Named SOAs i3o1 (600 um) + i1o2 (550 um) | 395 | 1150 um | 2.88-2.94 (2.911) | [paper: p.4; p.6] |
| 90 deg bend, circle fit (check) | 34.57 | 100 um | 2.84-2.95 (2.893) | [paper: p.3 minimal bending radius 100 um, deep etch]; [measured: rms 0.15 px] |
| Stated die size (conflict, not used) | 775 x 1442.5 | 2 x 4.6 mm | 2.58 (width), 3.19 (height) | [paper: p.3 Sec. III "2 x 4.6 mm2 PIC"] |

Result: 2.89 um/px, interval 2.83-2.95. At 2.89 the outline reads 2.24 x 4.17 mm; the stated 2 x 4.6 mm2 does not fit
any single scale (aspect 0.43 stated vs 0.54 measured). Open question.

## Topology

| Item | Value | Locator / tag |
|---|---|---|
| Architecture | broadcast-and-select (Spanke) 4 x 4 | [paper: p.3 Sec. II, Fig. 2(a)] [atlas: cmp_lit_rombouts2024_switch_4x4] |
| Splitter per input | two cascaded 2 x 2 MMIs (1 + 2) to four paths | [paper: p.3 Sec. II] |
| Combiner per output | a second set of two cascaded 2 x 2 MMIs | [paper: p.3 Sec. II] |
| Gate SOAs | one per path; paths i4o1 and i4o3 have no SOA (14 SOAs) | [paper: p.3; p.4 "SOA-less paths"; p.6 Fig. 11] |
| Path labels | iXoY = input X, output Y | [paper: p.3] |
| Fibre I/O | edge couplers on the east side, two lensed fibres | [paper: p.3 Sec. II; p.3 Sec. III] [atlas: cmp_lit_rombouts2024_lensed_fiber_edge] |
| SOA pads | north and south sides | [paper: p.3 Sec. II] |
| 500 um SOAs | all on the south side, close to the optical output | [paper: p.5]; the reconstruction has its five 500 um gate SOAs on south pads s2-s6 |
| Shuffle | 36 waveguide crossings; per-path counts i1o1 9, i1o2 6, i1o3 3, i1o4 0, i2o1 6, i2o2 5, i2o3 4, i2o4 3, i3o1 3, i3o2 4, i3o3 5, i3o4 6, i4o2 3, i4o3 6, i4o4 9 | [measured: lane / row following]; cross-check [measured: Fig. 11 p.6 crossing-loss bars at 0.13 dB each give the same counts for the 14 SOA paths] |
| Crossings | shallow-etched, 0.13 dB each | [paper: p.4] [atlas: cmp_lit_rombouts2024_shallow_crossing] |
| Port use of the 2 x 2 MMIs | outer east port (o4) on the facet row, upper east port (o3) terminated in a short stub | [measured: stubs visible, shape not resolved] |
| Split row to output | outer lane (top row) -> o4, inner lane (bottom row) -> o1 | [measured: lane following] |

## Platform and cross-section

| Item | Value | Locator / tag |
|---|---|---|
| Process | SMART Photonics O-band generic InP, open-access PDK | [paper: p.3 Sec. II] |
| Waveguide | Q1.1 bulk layer 400 nm; shallow or deep etch | [paper: p.3] [atlas: cmp_lit_rombouts2024_deep_wg, cmp_lit_rombouts2024_shallow_wg] |
| Minimum bend radius | 100 um (deep etch) | [paper: p.3] |
| Bend shape | circular; an Euler corner of 100 um minimum radius would need a 49 px extent, the picture shows about 35 px | [measured: one least-squares circle fit of a clean corner, R 34.57 px, rms 0.15 px; an independent check of further corners gave extents of about 35 px (tangent circles 34.7-38.3 px)]; basis is a few clean corners, not every corner |
| Waveguide width | 2.0 um | [assumed] not stated; typical generic InP width 1.5-2 um, sub-pixel on the picture |
| Shallow / deep etch layers | one WG layer | [assumed] the picture does not separate shallow from deep sections |
| Active layer | MQW, active-passive butt-joint regrowth | [paper: p.3] |
| Planarisation | polyimide | [paper: p.3] |

## Cells

| Item | Value | Locator / tag |
|---|---|---|
| 2 x 2 MMI length | 237 um (82 px between outer end-wall dips; 74-90 px over 4 bands); one cell for every MMI | [measured]; band lengths read on the grid crops range 73-96 px (split MMIs 77-82 px), kept as one cell |
| 2 x 2 MMI width | 35 um | [estimate: 30-40 um] band FWHM 17-18 px minus a single-waveguide FWHM of 5.5 px |
| MMI access ports | +-W/6 = +-5.8 um, no access tapers | [assumed] not resolved |
| MMI loss | excess 0.9 dB, total 3.9 dB per MMI | [paper: p.4] [atlas: cmp_lit_rombouts2024_mmi_2x2]; not used for geometry |
| SOA electrode bar | 17 um wide (6 px), active marker under the whole bar | [measured] width; [assumed] active extent |
| SOA length range | 350-650 um; minimum SOA spacing 250 um | [paper: p.3 Sec. II] |
| Crossing | 90 deg, arms 20 um | [assumed] not stated; fits the 26 um pitch of the wg c5 lines |
| Pads, north row | 95 x 101 um (33 x 35 px), 8 pads at y 59.5 px | [measured] |
| Pads, south rows | 81 x 87 um (28 x 30 px), 7 at y 1393 px, 2 at y 1350 px | [measured] |
| Pad opening inset | 5 um | [assumed] not resolved |
| Trace width | 22 um (7-8 px) | [measured] |

## SOA lengths (gate SOAs)

| Path | Length um | Bar px | Locator / tag |
|---|---|---|---|
| i1o1 | 500 | 170 | [paper: p.6, equal-length SOAs i1o1, i3o3, i2o4]; value [estimate: Fig. 10 axis, rank match] |
| i1o2 | 550 | 190 | [paper: p.6, 550 um SOA in the i1o2 path] |
| i1o3 | 550 | 187 | [estimate: Fig. 10 p.5 reading, rank match] |
| i1o4 | 500 | 174 | [estimate: rank match] |
| i2o1 | 450 | 157 | [estimate: rank match] |
| i2o2 | 400 | 136 | [estimate: rank match] |
| i2o3 | 450 | 152 | [estimate: rank match] |
| i2o4 | 500 | 173 | [paper: p.6, equal to i1o1, i3o3]; value [estimate] |
| i3o1 | 600 | 205 | [paper: p.4, 600 um SOA in the i3o1 path] [atlas: cmp_lit_rombouts2024_gate_soa_600um] |
| i3o2 | 500 | 177 | [estimate: rank match] |
| i3o3 | 500 | 171 | [paper: p.6, equal to i1o1, i2o4]; value [estimate] |
| i3o4 | 650 | 225 | [estimate: rank match] |
| i4o2 | 375 | 133 | [estimate: rank match] |
| i4o4 | 431 | 150 | [estimate: rank match; an axis reading, a 425-450 um design value is not excluded] |

The 500 um value of i1o1 / i2o4 / i3o3 follows from the rank match and from p.5 ("all [500 um] SOAs are located on
the south side"); the paper does not print the length of these three paths.

## Test circuits

| Item | Value | Locator / tag |
|---|---|---|
| wg c0 | simple loop (labelled "wg"), facet rows 786.1 / 884.4 px | [paper: p.3, p.4 Fig. 3] [measured] |
| wg c5 | loop with 5 shallow crossings (labelled "wg c5"); five test lines at y 1103.6-1140.5 px from x 460 px, joined by a short bar | [paper: p.3, p.4] [measured] |
| MMI p1 / p2 | single 2 x 2 MMI in a loop (labelled "MMI"), MMI at (669, 628.7) px | [paper: p.3, p.4] [measured] |
| Second MMI loop, second simple loop | MMI band x 599-672 px at y 277 (centred at x 635.5), its two arms fan over about 48 px to the facet rows by x 720-730; simple loop rows 464.6 / 538 px; neither is described in the paper | [measured: 5x crops] |
| Test-loop corners | 100 um, except the MMI p1 / p2 loop (29 px = 84 um) and the 1 x 8 loop (28 px = 81 um): the gap between the loop vertical and the MMI face bounds the corner | [measured] |
| 1 x 8 structure | 500 um SOA, three cascaded 2 x 2 MMIs, then a 450 um SOA on one output and a 200 um SOA on the other; no crossings | [paper: p.3 Sec. II] [atlas: cmp_lit_rombouts2024_test_1x8_path, cmp_lit_rombouts2024_test_1x8_soas] |
| 1 x 8 SOA bars | 500 um at (675.5, 1364), 450 um at (614.5, 1257), 200 um at (490, 1284) px | [measured] |
| 1 x 8 MMIs | three bands, in light order: (456.5, 1362.5) px (band x 416-497, FWHM 15-17 px), (352, 1350) px and, after the loop, (324, 1270) px; the Fig. 2 schematic (p.3) draws MMI, MMI, SOA on the lower row | [paper: p.3 Sec. II; p.9 Sec. IV] [measured] |
| 1 x 8 wide section | x 500-575 px between the first MMI and the 500 um SOA reads 12-14 px FWHM (wider than a 6-7 px waveguide); shape not resolved, drawn as the waveguide | [measured] |
| 1 x 8 first-to-second MMI step | 8.5 px over the 23 px between the bands, minimum radius about 33 um (bend exception, measured) | [measured] |

## Metal

17 nets, one per SOA (14 gate SOAs, 3 SOAs of the 1 x 8 structure), each pad -> trace -> SOA electrode. Pad map
(north n1-n8 west to east; south s1, s3, s5-s9 lower row, s2, s4 upper row): n1 i4o4, n2 i1o3, n3 i1o2, n4 i2o3,
n5 i2o2, n6 i2o1, n7 i3o4, n8 i3o1, s1 i4o2, s2 i1o1, s3 i3o2, s4 i1o4, s5 i2o4, s6 i3o3, s7 1 x 8 200 um, s8 1 x 8
450 um, s9 1 x 8 500 um [measured: traces followed on 2x / 3x crops, waypoints +-2 px]. Traces drawn Manhattan;
the picture's trace corners are slightly rounded. The n-side contact (n-type substrate, p.3) is not drawn.

## Tan segments read as metal

On the i2o3 (x 325-490 px, y 217), i2o1 (x 335-497, y 269) and 1 x 8 200 um (x 405-453, y 1284) rows a tan segment
continues the SOA bar. It is drawn as the M3 trace running along the waveguide to the SOA end, not as active length:
the stated SOA range is 350-650 um (p.3) and the 1 x 8 SOA is 200 um (p.3), while bar plus segment would read about
920 um, 920 um and 340 um. Which segment is the active one is an interpretation [measured: bar ends at butt-joint
dips; segments followed to the pads].

## Text and marks (block `marks`, layers ETCH_MARK 91/0 and METAL_MARK 92/0)

| Item | Value | Locator / tag |
|---|---|---|
| "SPANKE 4X4" | dark etched text, glyph box x 221-415, y 302.5-335 px | [measured: 4x grid crop] |
| "Designed by:" | dark etched text, glyph box x 333-548, y 653-693 px (with descenders) | [measured: 3x grid crop] |
| "SMP01" / "23C19" | gold text, two lines, x 339-402, y 1094-1114 and 1120-1138 px | [measured: 5x grid crop] |
| Font | gdsfactory default font stretched to each glyph box; the chip's font is not reproduced | [assumed] |
| South-edge ticks | 13 dark ticks, x 7-168 px at a 13.4 px pitch, y 1425-1439 px, 3 px wide | [measured: luminance minima; five sit under bond wires] [estimate: width] |
| Inner frame line | x 22 / 766, y 32 / 1423 px, 3 px wide | [measured: luminance dips; bottom and east dips weak] [estimate: width] |
| Round marks | two rings, 25 px across, centres (175, 347) and (705, 601) px, 2 px ring | [measured: 8x grid crops; the second is faint] [estimate: ring width] |

## Picture boxes (netlist bbox_px)

SOA boxes and 12 MMI boxes (the six split1 / split2 MMIs, the upper second-stage MMI of output 1, the two test-loop
MMIs and the three 1 x 8 MMIs) are read from band or bar ends on the picture (config/boxes.yaml); LVS box IoU against the layout 0.96-0.98
(SOAs) and 0.74-0.86 (MMIs; the bands read 73-96 px against the 82 px cell). The other 17 MMIs have band ends that
are not resolved (fans and neighbouring rows merge at 2.89 um/px): their boxes are anchor + cell length, conf I.

## Withheld

- Edge couplers at every facet end (28): stated on the east side (p.3), plan view not described. Measured extent:
  each facet row widens from 6-8 px FWHM (x 714-744 px) to 12-13 px FWHM over the last 15-35 px before the facet
  (rows o2, o3, i3; two independent readings), about 35 um wide and 45-100 um long; the taper shape and tip are not
  resolved, so the waveguides are drawn to the facet line x 762 px.
- MMI termination stubs (upper east port of every switch MMI, unused test-MMI ports): visible, shape not resolved.
- A facet waveguide at y 436.8 px that runs under the n8 trace: not resolved along its length, not drawn.
- Bond wires; the white figure labels ("MMI", "wg", "wg c5", "1x8") added on the figure.

## Stated counts (checked in the LVS manifest)

4 inputs, 4 outputs, 24 switch MMIs, 14 gate SOAs [paper: p.3 Sec. II, Fig. 2; p.4; p.6 Fig. 11]; 3 SOAs and
3 MMIs in the 1 x 8 structure [paper: p.3]; 5 crossings in wg c5 [paper: p.3, p.4].

## Atlas rows (same paper)

`cmp_lit_rombouts2024_switch_4x4`, `_gate_soa_600um`, `_mmi_2x2`, `_shallow_crossing`, `_deep_wg`, `_shallow_wg`,
`_lensed_fiber_edge`, `_test_1x8_path`, `_test_1x8_soas`; 46 metrics. Geometry rows used: minimum bend radius
100 um, SOA length 600 um (i3o1). No companion paper used.

## Not stated by the paper

Waveguide width, MMI dimensions, crossing geometry, edge coupler geometry, pad size and positions, trace widths and
routes, lengths of 12 of the 14 gate SOAs (i3o1 and i1o2 are printed), positions of every component.
