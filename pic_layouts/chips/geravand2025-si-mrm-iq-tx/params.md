# Parameter sheet: coherent transmitter with four microring modulators (Geravand et al., Nature Photonics 2025)

Source: A. Geravand et al., "Ultrafast coherent dynamics of microring modulators", Nature Photonics 19, 740-750 (2025),
doi 10.1038/s41566-025-01686-1; read and cropped from arXiv:2412.17986v1 (CC BY 4.0; the journal version carries the
publisher's own terms). Page numbers are those of the arXiv PDF. Atlas source `eo:geravand2025`. Picture: Fig. 4(b) (p.8),
micrograph of the chip before packaging, 2075 x 568 px after cropping, with the authors' drawn light paths, boxes and
scale bar on it; Fig. 4(c) (p.8), close-ups of a ring, a photodetector and a tunable coupler. The strip above Fig. 4(b)
repeats the middle of the chip without the drawn lines.

Tags: `[paper: p.N ...]` (stated in the paper), `[atlas]` (atlas component rows), `[measured: ...]` (on Fig. 4(b) in image
px, or on a close-up where named), `[estimate: range]`, `[assumed: reason]`. Every value below is also in `config/*.yaml`
or `netlist_gen.py` with its tag; this sheet is the overview.

## Stated by the paper

| Item | Value | Tag |
|---|---|---|
| Function | I/Q transmitter: two nested Mach-Zehnder interferometers, one add-drop microring in every arm | [paper: p.8, p.12] |
| Rings | four identical add-drop racetrack rings, radius 10 um, coupler length 600 nm, gap 200 nm, over-coupled | [paper: p.12] [atlas: cmp_geravand2025_mod_a, cmp_geravand2025_mod_b] |
| Ring figures of merit | FSR 9.73 nm, Q 3200 (not used for the layout) | [paper: p.8, p.9] |
| p-n junction | lateral, six implants, 2e18 to 7e18 cm^-3; which side is p is not stated | [paper: p.12] |
| Heaters | TiN above the ring; about 60 mW for a pi shift | [paper: p.10, p.12] [atlas: cmp_geravand2025_mrm_tin_heater] |
| Splitting | two-stage tunable couplers feed the four arms | [paper: p.12] |
| Interferometer heaters | two for the I and Q modulators, one between them | [paper: p.12; p.8 Fig. 4(a)] conflict with the picture, see below |
| Monitors | Ge photodetector on the drop port of each ring | [paper: p.10; p.8 Fig. 4(c)] |
| Trenches | deep trenches for thermal isolation | [paper: p.12] |
| Process | 220 nm silicon on insulator, Advanced Micro Foundry multi-project wafer through CMC Microsystems | [paper: p.12] |
| Light in and out | inverse-taper edge couplers, glass interposer with SMF-28 fibre array | [paper: p.13] [atlas: cmp_geravand2025_edge_coupler_fa] |
| Input and output | light enters and leaves through edge couplers; the second input of the first tunable coupler, the free inputs of the other two, the second output of the final combiner and those of the first combiners are grating couplers | [paper: p.8 Fig. 4(a), p.13] |
| d.c. pads | wire-bonded | [paper: p.12] |
| RF pads | left exposed, contacted by a 50 GHz four-channel ground-signal-ground probe | [paper: p.12, p.13] |
| Active area | 100 um wide | [paper: p.8 Fig. 4 caption] |

Not stated: guide width, bend radii, sizes of the couplers, phase shifters, photodetectors, pads and leads, metal stack,
fill rule, fibre-array pitch, die size.

## Stated counts against the picture

| Item | Stated | On the picture and drawn |
|---|---|---|
| Ring modulators, photodetectors | 4, one per ring | 4, 4 |
| Tunable couplers | two stages | 3 (one, then two) |
| Phase heaters of the interferometers | 3 | 5: one on every arm and one between the lower and the final combiner, each with its own lead, all on one common lead |
| RF pads | four-channel ground-signal-ground | 12 |
| d.c. pads | not counted | 22, all followed to a device; a 23rd at the left picture edge belongs to the neighbouring circuit |
| Couplers at the right edge | not counted | 12 grating couplers, 8 edge couplers |
| Trenches | not counted | 10 columns, one pair at every phase shifter and heater, two L-shaped ones per tunable coupler |

## Picture and scale

| Item | Value | Tag |
|---|---|---|
| Frame | origin at the upper left picture corner; right die edge at x 2063-2064 px, upper die edge at y 0-2 px; the left and lower picture edges cut the chip; x_um = x_px s, y_um = (568 - y_px) s | [measured] |
| Scale s | 1.922 um/px, range 1.917-1.930 | [estimate] |
| Printed scale bar | 52.0 px for 100 um: 1.923 (1.910-1.937) | [measured] against [paper: p.8 Fig. 4(b)] |
| Active-area band | red band 52 +-1 px high between its dashed lines, stated as 100 um wide: 1.92 (1.89-1.96) | [measured] against [paper: p.8 caption] |
| Grating couplers | 66.157 px over 7 intervals; at 127 um 1.920 (1.917-1.923) | [measured] against [assumed: usual fibre-array pitch] |
| Edge couplers | 10.38 px; at 20 um 1.927 | consistency only [assumed: round value] |
| Ring radius | through the ring close-up about 1.85, 4 % less | consistency only |
| Bow | lines that are straight on the chip bend by about 3 px over the width of the picture; drawn straight at their mean height, so the return guides are up to 2 px off at both ends | [measured] |
| Built field | 3967 x 1092 um | [measured] |
| Ring close-up | 0.268 um/px (0.256-0.279), from the stated radius and gap; the printed 20 um bar (78.4 px) gives 0.255. It shows ring 3 or 4: one heater lead turns west at the ring, the other runs on down | [estimate] |
| Photodetector close-up | 0.622 um/px, from the lead and arm spacing on the die; the printed 50 um bar (85.4 px) gives 0.585. It shows the unit of ring 3, the only one with 20 um leads and an arm guide above | [measured] |
| Tunable-coupler close-up | 0.960 um/px, from the fill pitch; the printed 50 um bar (52.6 px) gives 0.951 | [measured] |
| Bars not used | the three close-up bars are 5 / 6 / 1 % below the scales used and disagree with each other by 8 %; the 100 um arrow beside the strip above Fig. 4(b) is 104 px long, 120 um at the scale of the strip (1.155 um/px) | [measured] |

## Light path (followed on the picture)

| Section | Course |
|---|---|
| Inputs | the light enters at edge coupler 1; grating coupler 3 is the second input of the first tunable coupler [paper: p.8 Fig. 4(a), p.13]; couplers are numbered from the top |
| Tunable couplers | two four-port 3 dB couplers joined by two guides, the lower guide under a heater; the first feeds the other two; their free inputs come from grating couplers 1 and 2, as in Fig. 4(a) |
| Arms | four guides from right to left; each steps down by one lane between two ring units, so that all four rings sit at the same height, ring 4 on arm 4 at the right, ring 1 on arm 1 at the left |
| Ring unit | ring on the arm; drop guide to the Ge photodetector, behind it a Y branch closed by a loop; the other end of the drop guide ends in a small spiral ("Waveguide termination", Fig. 4(c)) |
| Combiners | a phase shifter in every arm; arms 1 and 2 to the upper, 3 and 4 to the lower combiner; a fifth phase shifter after the lower one; final combiner |
| Return | four guides below the circuit: both outputs of the final combiner and the second output of each first combiner; the final combiner to edge coupler 7, the output of the transmitter, and to grating coupler 5; the lower and the upper first combiner to grating couplers 7 and 8 [paper: p.8 Fig. 4(a), p.13] |
| Loops | grating couplers 4-6, 9-10, 11-12 and edge couplers 3-5 joined in pairs; edge couplers 2, 4, 6 and 8 have a guide that ends free; the use of the loops is not stated |

The bundle of the return guides was counted on an 8x crop with raised contrast: four lines, wide and bright from x 190 to
1857 px and single-mode outside.

## Placement (image px; full lists in config/placement.yaml)

| Item | Value | Tag |
|---|---|---|
| Arm levels | 53.6 px apart; 221.2 / 274.8 / 328.4 / 382.0 at the left, one lane up after each step | [measured: strip] |
| Arm steps | centres x 584.3 / 900.9 / 1220.1 | [measured: arc fit] |
| Rings | x 426.7 / 742.8 / 1061.2 / 1379.4 | [measured] |
| Tunable couplers | heater centres (1608.4, 116.5), (1608.4, 222.2), (1774.4, 169.5) | [measured] |
| Phase shifters | x 228.4 on the arms, x 93.4 for the one between I and Q | [measured] |
| Combiners | (177.2, 248.0), (177.2, 355.5), (45.5, 301.0) | [estimate: +-2 px, under the drawn lines; middle between the visible guides] |
| Trench columns | x 317.65 / 339.55 / 544.1 / 633.35 / 860.45 / 950.55 / 1179.55 / 1269.65 / 1496.4 / 1517.85 | [measured: highlight pairs at the rim corners, +-0.5 px, at half the height of the columns; the pairs lean 0.6 px per 100 px of height]. Columns 3 and 9 by three ways: highlight pairs 544.1 and 1496.2, distance from the detector loop on the strip 543.9 and 1496.5, photodetector close-up 544.5 and 1496.7 |
| d.c. pads | centre row y 519, x 61.9 to 1445.9, about 65.9 apart | [measured] |
| d.c. leads | 24 single leads and 2 common leads, corner lines in config/placement.yaml | [measured: intensity profiles] |
| Right edge | grating-coupler necks at x 1904 and 2014; edge couplers y 293.5 to 366.2 | [measured] |

## Pads and what they drive (from the followed leads)

| Pad (from the left) | Device |
|---|---|
| 1 | I/Q phase shifter; its other end on pad 2 |
| 2 | common lead of the five phase shifters |
| 3, 4, 5, 6 | phase shifters of arms 4, 3, 2, 1 |
| 7, 8 | heater of ring 1 |
| 8, 9 | heater of ring 2 (pad 8 shared) |
| 10, 11 | photodetector 1 |
| 11, 12 | photodetector 2 (pad 11 shared) |
| 13, 14 | heater of ring 3 |
| 14, 15 | heater of ring 4 (pad 14 shared) |
| 16, 17 | photodetector 3 |
| 17, 18 | photodetector 4 (pad 17 shared) |
| 19, 20, 22 | tunable couplers 1, 2, 3 |
| 21 | common lead of the three tunable couplers |

The leads of photodetectors 1 and 3 pass under other leads on a lower metal: the picture shows a contact window at each
end of a gap in the bright metal.

## Unit cells (um; config/cells.yaml)

| Cell | Value | Tag |
|---|---|---|
| Waveguide | width 0.5 | [assumed: usual single-mode width in 220 nm silicon] |
| Arm steps | two circular arcs of radius 82.5 turning 67-69 deg | [measured: fit 0.4-0.5 um rms; a pair of Euler bends fits less well, 0.5-0.6] |
| Tunable-coupler bends | circular, radius 24.4; 22 where two couplers face each other | [measured: close-up] |
| Other corners | partial Euler bends; loops 9, coupler routes 5; tightest the loop behind the photodetector, 4.05 | [measured: corner lengths]; a fit of the upper corners at the left end gives 10.1 +-0.2 |
| Lower left corners | return guides 2, 3 and 4 and the outer neighbouring guide: arcs of radius 20; the inner neighbouring guide, cut by the picture edge, keeps 6.24 where the picture shows 15 +-1 (known difference) | [measured: fit 20.0, 20.1, 20.1, 20.7, +-0.4] |
| Lower-metal links | windows 12 or 22 long and 13 across; upper metal ends on the picture's edges; lower metal 4 past each window | [measured: die, less about 2 of glare]; last one [assumed: hidden] |
| Corners drawn tighter than that | the two guides between the tunable couplers 22.3 (of 24.4), the guides into the final combiner 8.52 and 8.65 (of 9), the loop behind the photodetector 4.05 (of 5), the inner neighbouring guide 6.24 (of 9), the outer one 18.2 (of 20) | not enough room for the larger radius; the build stops at any other reduction |
| Four-port 3 dB coupler | body 8.3 x 1.6, ports 1.1 apart | [measured: length]; width [estimate: 1.2-2.0]; ports [assumed: not resolved] |
| Phase shifter | heater 2.9 wide between two leads 114 apart; trench above and below | [measured: tunable-coupler close-up]; used for the five others too, whose size on the die is the same |
| Tunable coupler | couplers 106.6 to each side and 51 above the heater | [measured: close-up and die] |
| Trenches | openings 18.5 wide, sloped rim 12.8 wide, ends 10.3 from a guide | [measured: close-ups] |
| Trench pieces below the lowest guide (columns 1 to 5) | rim only, 26 wide overall | [estimate: 24-28, corner highlights 4.7 px from the axis against 9.1 px at the long pieces; the sloped walls meet, so no opening is left] |
| Ring | radius 10, straight 0.6, gap 0.2 | [paper: p.12] |
| Ring, visible layers | heater ring 8.85-11.1 with two legs; inner contact 7.1; outer contact 12.2-14.6; tan implanted field 17.7; teal slab field 45 x 45 with tapers | [measured: ring close-up] |
| Ring, hidden parts | lower metal from the outer contact to the signal pad, under the signal finger | [assumed: not visible]; width [estimate: 6-10] |
| Photodetector | germanium 16 x 2, slab 5.5 wide with 37 long tapers, two lower-metal plates, four cream bars beside the contacts | [measured: close-up] |
| Loop behind the photodetector | Y branch, loop 29.8 tall and 11.5 wide | [measured: close-up]; read as a reflector [estimate: use not stated] |
| Spiral end | half turns of radius 3.55, 2.7, 1.85 | [measured: ring close-up]; inner end not resolved |
| RF pads | 107 wide, 126.7 apart, tapers to the ring | [measured: die]; width [estimate: 104-110] |
| d.c. pads | 100 x 100 | [estimate: 98-104] |
| Leads | ring heaters 10, phase shifters 18, photodetectors 1 and 3 20 wide | [measured: close-ups] |
| Grating coupler | fan 39 long, half angle 25.5 deg | [measured]; teeth period 0.63 [assumed: not resolved] |
| Edge coupler | taper 100 long to 0.18 | [assumed: not resolved] |
| Wide guides | 2.5 | [estimate: 2-4] |
| Pad openings | 3 inside the metal | [assumed] |

## Fill

| Class | Size | Lattice | Windows | Tag |
|---|---|---|---|---|
| Cream squares | 4.8 | 6.58 square | 25 from guides, metal and trenches; 21.5 between two arm steps | [measured: tunable-coupler close-up; pitch from the spectrum of the large fields on the die] |
| Dark-edged squares | 4.8 | the same, 2.5 right and 2.5 down of a cream one | the same; a pair is drawn or left out together | [measured: tunable-coupler close-up] |

The large fields share one lattice, fixed at the tunable-coupler close-up; on the die it is an estimate of up to half a
pitch. Most separate blocks have a position of their own:

- Tunable coupler 3: every pair is read from its close-up [measured]: one-row strips of 15 pairs above the heater, 7
  between the leads and 5 left of them, the patch of 7 pairs at the left, the single pair at the right, the two points of
  the large block (two pairs and one pair wide at the end) and the stepped block at the lower right. Only the right edge
  of that last block comes from the die.
- Tunable couplers 1 and 2: the close-up of unit 3 is used for the place of the strips. The die shows one row at all three
  units (a one-row strip fits better than two rows each time) and 6 pairs instead of 7 between the leads of unit 1. The
  number of pairs above the heater is not told apart on the die to better than one pair; 15 is taken from unit 3.
- Leads, pads, trenches and grating couplers: 10 single columns, 33 rectangles and 14 small stepped blocks with the number
  of pairs that fits the die picture best, and 9 larger stepped blocks with a fitted position and margin (22.8-26.5 um)
  [measured: die, +-0.6 px].
- On the large lattice still, because the picture does not tell better: the blocks between the arm steps (under the
  authors' lines), the fields along the upper die edge and the narrow blocks at the right die edge.

## Withheld or not drawn

| Item | Reason |
|---|---|
| Light path under the drawn lines at the combiners | the authors' lines cover the guides; guides drawn along them, +-2 px [estimate] |
| Structures below the pads, x 742-1764 px | only their fill-free window reaches into the picture |
| Polarity of the p-n junctions and photodetectors, the six implants one by one | not stated and not told apart on the picture; two visible shades drawn |
| Bright glare beside the trenches | reflection on the sloped walls, not a layer |

## Open points

- The paper has three phase heaters for the interferometers (text p.12 and the drawing of Fig. 4(a)), the picture shows
  five. Five are drawn.
- The four cream bars beside the photodetector contacts are drawn on a layer of their own; what they are is not stated.
- A lighter band 2-8.5 px below the upper die edge runs behind the pads and ends at x 1880 px. Drawn on a layer of its
  own; nature not identified.
- The scale of the ring close-up from the stated radius (0.268) and from its printed bar (0.255) differ by 5 %; the
  stated radius and gap are used.
- Guides at the left picture edge and one cut pad belong to a neighbouring circuit and are drawn as far as they are seen.
