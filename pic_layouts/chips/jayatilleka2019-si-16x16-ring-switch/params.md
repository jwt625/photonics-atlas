# Parameter sheet: 16 x 16 silicon microring crossbar switch with photoconductive heaters (Jayatilleka et al., Optica 2019)

Source: H. Jayatilleka, H. Shoman, L. Chrostowski, S. Shekhar, "Photoconductive heaters enable control of large-scale
silicon photonic ring resonator circuits", Optica 6(1), 84-91 (2019), doi 10.1364/OPTICA.6.000084; read from
arXiv:1812.09317v2, which carries the journal pages (page numbers below are those of the PDF, 1-8 = Optica p.84-91).
Printed on p.1: "(C) 2019 Optical Society of America under the terms of the OSA Open Access Publishing Agreement".
Atlas source `lit:jayatilleka2019`.

Picture: Fig. 5 (p.5; the text calls the switch Fig. 5(a) and the unit cell Fig. 5(b), the caption calls the latter the inset), one embedded image of 3250 x 1403 px. Its left 1440 px are the microscope picture of the
whole switch (the die picture used here, same px, not resampled); its right part is a close-up of one unit cell with
the 80 um contact pad (the cell picture). The authors drew on both: the input / bar / cross arrows, the L1, L16 and
diagonal light paths, three white rounded boxes, a frame with two leader lines to the close-up, and on the close-up
blue wires with a resistor symbol, a dot for the pad terminal and labels. These are annotations, not chip features;
cells under them are placed from the lattice. The printed "2.35 mm", "2.6 mm", I1-I16, B1-B16, C1-C16 and the inset
labels are vector text of the page.

Tags: `[paper: p.N ...]` stated, `[atlas]` atlas component rows, `[measured: ...]` on the die picture (image px) or on
the close-up (its px, where named), `[estimate: range]`, `[assumed: reason]`. Every value is also in `config/*.yaml`
or `netlist_gen.py` with its tag; this sheet is the overview.

## Stated by the paper

| Item | Value | Tag |
|---|---|---|
| Circuit | 16 x 16 switch, 256 unit cells in a cross grid, one add-drop ring and one waveguide crossing per cell | [paper: p.4 Sec. 3; p.5 Fig. 5] |
| Ring | radius 8 um, add-drop; similar to the ring of Fig. 4 | [paper: p.3 Sec. 2B, p.4 Sec. 3] [atlas: cmp_lit_jayatilleka2019_ring_r8]; [measured: close-up, circle fit of the pink ring line, 66.1 px = 7.96 um, rms 2.5 px over 96 rays; consistent] |
| Heater layout | doped disc inside the ring, doped quarter of the ring, highly doped region from the arc out to a contact block on the far side of the ring from the crossing; ring "similar to" the switch cell (p.4 Sec. 3) | [paper: p.4 Fig. 4(a), drawn to scale] |
| Ring figures (not used for the layout) | FSR 12.1 nm, 3 dB bandwidth 44 GHz, 48 mW to tune across the FSR (ring of Fig. 4) | [paper: p.4] [atlas: cmp_lit_jayatilleka2019_ring_r8] |
| Photoconductive heater | n-doped quarter of the ring perimeter (p.3), 12.55 um long (p.4); lightly doped core (5e17 cm^-3), highly doped contact sides (p.2 Fig. 1); the same contact pad tunes and senses (p.3) | [paper: p.2-4] [atlas: cmp_lit_jayatilleka2019_photoconductive_heater] |
| Contact pads | 80 um x 80 um, one per ring | [paper: p.4 Sec. 3] |
| Footprint | 6.11 mm2; printed 2.35 mm (height) and 2.6 mm (width) on Fig. 5 | [paper: p.4; p.5 Fig. 5] [atlas: cmp_lit_jayatilleka2019_ring_switch_16x16] |
| Ports | inputs I1-I16 at the top of the columns, bar outputs B1-B16 at the bottom, cross outputs C1-C16 at the right of the rows | [paper: p.5 Fig. 5] |
| Routes | L1 and L16: one ring each (their ends are read from the drawn paths: I1 to C1 and I1 to C16); diagonal I1 to C16 through 31 rings and 30 crossings | [paper: p.4-5; p.5 Fig. 5] |
| Losses (not used for the layout) | crossing 0.4 dB, ring 0.3 dB | [paper: p.5] [atlas: cmp_lit_jayatilleka2019_crossing] |
| Process | foundry process with no change (Advanced Micro Foundry, ref. 35) | [paper: p.7, ref. 35] |

Not stated: guide width, slab, ring-bus gap, crossing design, metal stack and widths, lead and ground routing, via
size, the couplers of the 48 optical ports, the die outline beyond the photograph.

## Stated counts against the picture

| Item | Stated | On the picture and drawn |
|---|---|---|
| Unit cells, rings, crossings, heaters, pads | 256 each | 178 pads fully visible, the rest under the annotations; 256 drawn on the measured lattice |
| Inputs, bar outputs, cross outputs | 16 each | 16 column guides leave the top and bottom photograph edges, 16 row guides the right edge; drawn to the edges, couplers withheld |
| Ground connection | ground symbol on the close-up | 16 row strips into one bright vertical bus at the right; drawn |
| Dark rectangles east of the last pad column | not mentioned | 16, one per row; drawn on their own layer, nature not identified |
| Rows of eight light squares beside every pad | not mentioned | 256; drawn on their own layers, nature not identified |

## Picture and scale

| Item | Value | Tag |
|---|---|---|
| Frame | origin at the upper left corner of the die picture; x_um = x' s, y_um = (1403 - y') s after turning the picture back 0.09 deg | [measured] |
| Scale s | 1.9342 um/px, range 1.928-1.940 | [estimate] |
| Height line | photograph y 95.5-1310.5 px (the rows of the printed arrow tips) = 2.35 mm: 1.934 (1.928-1.940) | [measured] against [paper: p.5 Fig. 5] |
| Width line | photograph x 72.5-1401.5 px = 2.6 mm: 1.956 (1.919-1.994 with +-0.05 mm) | [measured] against [paper: p.5 Fig. 5] |
| Pad line | 41.3 px = 80 um: 1.937 (1.89-1.98), consistency only | [measured] against [paper: p.4] |
| Rotation | cell rows rise 0.117 px per column (0.087 deg), columns lean 0.120 px per row (0.090 deg); turned back 0.09 deg | [measured: lattice fit] |
| Lattice | pad centres x = 135.797 + 76.669 j + 0.120 i, y = 127.298 - 0.117 j + 76.737 i px; pitch 148.3 x 148.4 um. Fit of the sharp cell features against the drawn cell, 255 cells: x on the column-guide line south of each crossing, the dark bar, the light square and the pad's right edge (952 values), y on the light square and the pad's top edge (487 values), pad edges corrected for the opening inside the metal; residual rms 0.81 / 0.74 px, maximum 2.55 / 2.27 px (x / y). The bright pad centroids used first grow to the right with the light rim of the pad metal (40.7 px wide in column 2, 44.1 px in column 16) and gave a pitch 0.3 px per column too short: right columns drawn up to 3 px west of the picture | [measured] |
| Picture distortion (not drawn) | left after the uniform lattice: per-column medians of the cell offset (picture minus drawn) -0.82 to +1.02 px, U-shaped (columns 1-2 +1.0 / +0.9, columns 5-9 -0.5 to -0.8, column 16 +0.6); per-row medians -0.55 to +1.01 px (rows 1-2 +1.0 / +0.9, rows 5-11 -0.2 to -0.6, row 16 +0.8); per cell rms 0.79 / 0.66 px. Up to about 2 um, a property of the photograph; the cell pitch is one value. No comparison shift is applied; the published micrograph is the original | [measured] |
| Close-up scale | 0.12048 um/px (80 um pad = 664 px); the ring line (7.96 um at this scale, 8 um stated) gives 0.1210, +0.5 % | [measured] against [paper: p.4] |
| Close-up origin | crossing centre at close-up px (1949.5, 1082): column guide slab band between x 1938.5 / 1961 (rows 1170-1220), row guide between y 1071 / 1096 (west) and 1068.5 / 1093 (east), crossing star on an 8x crop at about (1949, 1083) | [measured] |

## Unit cell (frame: crossing centre, x east, y north)

| Item | Value | Tag |
|---|---|---|
| Guide core | 0.5 um rib core | [assumed: not stated, 4 px on the close-up] |
| Guide slab band | 2.8 um | [measured: close-up, dark edge lines of the band 22.5 px (column guide) and 24.5 px (row guide) apart, 2.7-3.0 um] |
| Ring centre | (8.7, 8.7) um: radius + core + gap from both buses | [paper: 8 um] [assumed: 0.2 um gap]; the close-up circle fit gives (8.45, 8.42) um, 8.42 um from both guide centres (centre at close-up px (2019.6, 1012.1)); within the resolution |
| Ring bus sections | end 14.4 um from the crossing | [assumed] |
| Crossing | two linearly tapered arms, 3 um half length, 1.2 um at the centre; white cross 5.3 um wide to 3.07 um from the centre (2.6 left arm, 3.5 lower arm), tapering to the guide slab at 8.12 um (8.0 / 8.2) | [assumed: core] [measured: slab, close-up] |
| White slab round the ring | bands along both guides, the ring box and a rounded square (14.40, 12.47)-(24.16, 24.52) north-east of the ring, separated from the contact box by a 3-5 px dark rim | [measured: close-up] |
| Slab under the outer contact | the whole dark box: it carries the pink silicon edge line on all four sides, like the guides (a contact needs silicon under it) | [measured: close-up] |
| Heater | n-doped ring sector of 12.55 um arc centred due north, radial 4.34-9.0 um | [paper: length; p.4 Fig. 4(a) topology] [estimate: position from the outer contact and the drawn resistor; radial extent] |
| Inner contact | dark disc 4.34 um radius at the ring centre with a 1.45 um green centre | [measured: close-up] |
| Outer contact | dark box (2.71, 17.95)-(13.80, 24.94) north of the ring (east rim at close-up x 2063-2066 px), contact (3.68, 18.92)-(12.83, 23.74) | [measured: close-up] [estimate: contact east edge, under the annotation] |
| Outer doped region | continues from the box over its width to 8.7 um from the ring centre (0.45 um outside the ring core), overlapping the doped quarter by 0.3 um; not visible on the close-up | [estimate: p.4 Fig. 4(a)] |
| Signal lead | lower metal from the inner contact east: 4.70 um wide at y 8.25 to x 24.16, then 8.31 um wide at y 8.74 to x 87.05, under the pad | [measured: close-up] |
| Pad | 80 um square centred (82.29, 44.64), opening 0.85 um inside; four vias 2.4 x 3.0 um at x 69.9-84.8, y 8.74 | [paper: size] [measured: close-up] |
| Ground tap | lower metal x 2.71-13.55 from the outer contact north to the row strip (y 23.94-99.79) | [measured: close-up, two dark edge lines] |
| Row ground strip | y 98.79-127.29 um in the frame of the row below; 28.5 um wide | [measured: lower edge on the close-up; width on the die, mean of 140 cells] |
| Metal look | the lower-metal lines show as dark edge lines with a field-coloured interior; only the wide lead section (close-up x 2150-2300, y 975-1044 px) is solid dark, cause not identified | [measured: close-up and die] |
| Light squares | eight 4.0 um squares at 6.483 um pitch, each a light square partly under a dark bar (24.76, 36.14)-(33.07, 89.40) | [measured: close-up] |

## Chip level

| Item | Value | Tag |
|---|---|---|
| Strips, west end | x 92 px, under the white annotation line along the left edge | [estimate: 92-105 px] |
| Strips, east end | x 1360 px, joined to the bus on a lighter joint x 1342-1357 px (vias) | [measured] |
| Ground bus | bright vertical band x 1337.5-1379.5 px over the full height, drawn as pad metal with an opening | [measured] |
| Dark rectangles | x 1314.5-1333 px, 39 px tall, 2.1 px above the pad centre of each row (lattice above; half-level top and bottom edges, rows 2-15) | [measured] |
| Top strip | cut by the top edge of the photograph | [measured] |

## Electrical nets (257)

`uRR_CC_sig` for each cell: inner contact, lead, vias, pad (the pad labelled Vn on the close-up). `gnd`: the outer
contacts of all 256 heaters through their ground taps, the 16 row strips and the bus. Traced on 7x enhanced crops of
the right bus, the left edge and single cells, and on the close-up; the close-up's blue wires and ground symbol agree.

## Drawn but not identified

The dark rectangles east of the last pad column and the rows of light squares beside each pad: positions measured,
nature unknown (layers MARK_RECT, MARK_BAR, MARK_DOT, "Not identified" group of the layer properties).

## Withheld (not drawn)

- The couplers of the 16 inputs, 16 bar outputs and 16 cross outputs: they are off the photograph and the paper does
  not state their type; the guides are drawn to the photograph edges.
- The dark bands along the left (x 73-91 px) and right (x 1385-1401 px) edges of the photograph: not identified.
- A light patch at the end of every row guide in the left edge band (die x 73-91 px, about 13 px tall, centred on the
  row guide; row 7: y 607-620 px, guide at 612): one per row, 25 x 35 um at the cut edge of the photograph; its nature
  is not identified and the paper names no port on the west side of the rows.
- An X-shaped light mark at every row-guide exit in the right edge band (die x 1385-1401 px, centred on each row guide;
  row 7: y 598-621 px, guide at 609): likely the start of the cross-output couplers, whose type the paper does not
  state; withheld with them.
- Inside each of the eight light-square units beside every pad (close-up x 2155-2224, y 340-782 px): a pink dot of
  about 6 px (0.7 um) at the square's corner, a green dot of about 8 x 10 px (1 um) in the dark bar and faint circular
  outlines in the bar. Below about 1 um, and their layer cannot be told (the pink matches the silicon edge line, the
  green the contact centres); nature not identified.
- Bond wires or probes on the pads: not stated.
- Blurred dark spots on the close-up at about (1805-1835, 620-680), (2280, 360), (3060-3090, 500) and (3050, 1020) px:
  irregular, out of focus and not repeated on the die; not chip features.

## Conflicts between text and picture

- Width: 2.6 mm over the photograph width gives 1.956 um/px, 1.1 % above the height line; within the stated precision
  of 2.6 mm. The height line is used.
- The heater position on the ring is not stated; the close-up puts the outer contact and the drawn resistor north of
  the ring centre, so the doped quarter is centred there (estimate).

## Requests for the shared harness

- Schematic: view boxes need a placement hint so a crossbar tile can be drawn as a grid (the tile and band views now
  follow the longest optical path, a sheared grid).
