# Parameter sheet: POET 800G 2x400G-FR4 receive optical engine

Source: one vendor product picture (Super Photonics Xiamen, the POET and Sanan joint venture), 1181 x 464 px JPEG,
the die pasted on a stock background, as reposted in "This week's outside five sigma (#32)", outside5sigma.com,
2025-02-02. No paper. Counts and chiplet size: Lightwave 2023, "POET Technologies samples 400G and 800G receive
optical engines, reveals lead customer",
https://www.lightwaveonline.com/optical-tech/components/article/14289116/poet-technologies-samples-400g-and-800g-receive-optical-engines-reveals-lead-customer
(POET press coverage). Platform: POET Optical Interposer (the waveguide material is not stated).

Tags: `[estimate: Lightwave 2023 (POET press coverage), ...]` (stated there), `[measured: ...]` (on the deskewed
picture, image px), `[measured: owner reading 2026-12-10, ...]` (owner's reading, confirmed on the picture),
`[estimate: range]`, `[assumed]` (with reason). Scale: 15.20 um/px (config/scale.yaml). Each value below is also in
`config/*.yaml` with its tag; this sheet is the overview.

## Press coverage (Lightwave 2023)

| Item | Value | Tag |
|---|---|---|
| Function | 800G receive optical engine, 2 x 400G-FR4 | [estimate: Lightwave 2023 (POET press coverage)] |
| Content | octal TIA, 8 photodiodes, 2 demultiplexers | [estimate: Lightwave 2023 (POET press coverage)] |
| Chiplet size | 15 x 5 mm | [estimate: Lightwave 2023 (POET press coverage)] |
| Demultiplexer kind | AWG: two star couplers joined by an arm arch, per demultiplexer | [measured: owner reading 2026-12-10, confirmed on the picture] |
| Lane grid | 1271 / 1291 / 1311 / 1331 nm | [assumed] standard FR4 grid; not stated for this chip; not used in the geometry |

## Picture and scale

| Item | Value | Tag |
|---|---|---|
| Rotation | die turned 0.166 deg counter-clockwise on screen; deskewed copy (picture.py) used for all readings | [measured: four die-edge line fits, residual shear 0.04 deg] |
| Die edges | x 96.3-1082.9 px, y 62.4-398.5 px (986.6 x 336.1 px) | [measured: bright edge outline, line fits rms 0.04-0.32 px] |
| Scale | 15.20 um/px, range 14.70-15.71 | [estimate] 15 mm (read as 14.5-15.5 mm) over 986.6 px |
| Height check | 336.1 px x 15.20 = 5.11 mm against the stated 5 mm (implies 13.4-16.4 um/px over 4.5-5.5 mm) | [measured] consistent |
| Aspect | 2.94 against the stated 3.0 (2 % under: rounding of the stated size or resampling of the vendor picture) | [measured] |

## Topology on the picture (image px)

| Item | Value | Tag |
|---|---|---|
| AWG 1 (upper) | input star (970.0, 114.0) axis 155 deg; output star (785.0, 114.9) axis 40 deg; arch outer / inner edge at its top y 70.6 / 89.0 | [measured: dark star blob centroids, arch edges on a 3.5x crop; axes +-10 deg] |
| AWG 2 (lower) | input star (953.7, 143.9) axis 168 deg; output star (772.7, 166.4) axis 31 deg; arch y 110.6 / 127.7 | [measured] |
| Star blobs, arm band | blobs 21-25 x 13-15 px; the arm band of AWG 1 spans y 97.5-114 at x 945 | [measured: 6x high-pass crop] |
| Inputs | three waveguides per AWG input star: the middle one to a bright-stub edge coupler (y 141.7 / 158.5 at the edge), the outer two end at gold-coloured blobs (1058.5, 130.5), (1068.0, 148.1), (1037.8, 153.5), (1062.0, 169.4) | [measured: owner reading 2026-12-10, confirmed on the picture] |
| Output bundles | at x 712: AWG 1 six lines (y 138.8-154.4, pitch 3.12 px), AWG 2 eight lines (y 191.0-209.4, pitch 2.63 px); headings 203 / 210 deg; the four lanes in the middle | [measured: perpendicular line profiles, at the resolution limit] |
| Dummy outputs | AWG 1 one beside the lanes on each side, AWG 2 two; ends not resolved | [measured: bundle lines] [estimate] end x 700 |
| Lanes | lane y at the die 117.8, 151.0, 184.3, 217.9, 251.3, 284.7, 318.0, 351.4 (pitch 33.4 px, 507 um); the lanes leave the die horizontally (within 1 px up to x 404), hold their height and converge late | [measured: dark-line minima at x 390-395] |
| Lane tracks | y at x 460 / 500 / 540 / 580 / 620: lane 1 128.0 141.5 151.5 161.0 164.5; lane 2 157.0 161.5 166.0 169.5 170.5; lane 3 190.5 196.0 200.0 199.0 191.5; lane 4 223.5 227.5 227.5 220.0 203.0; lane 5 256.0 261.5 263.5 259.5 246.5; lane 6 290.5 293.0 289.5 277.0 256.0; lane 7 322.5 322.0 310.0 290.0 266.5; lane 8 354.0 344.5 328.5 302.0 275.0 | [measured: dark-line doublet centres in 5 px column medians, seeded by a slope-following tracker, checked on 3-6x high-pass crops; +-1.5 px] |
| Extra port of AWG 2 | one line from the lower end of the AWG 2 output star around the loopbacks (leftmost x 682 at y about 295) along y 388 to the right edge | [measured: owner reading 2026-12-10, confirmed on the picture]; purpose and coupler kind not resolved |
| Loopbacks | two waveguides from the right edge around a U-turn back to it: outer one bright stubs at y 191.7 and 353 (coupler kind 1), inner one dashed pattern at y 197 (x 1053-1077, kind 2), bottom end y 347.5 not resolved | [measured: owner reading 2026-12-10, confirmed on the picture] |
| Isolation trench | gold-coloured, metal-filled line (647.0, 213.1) to (788.0, 131.9), 2.1 px wide, between the output bundles | [measured: owner reading 2026-12-10, line fit to 530 gold px] |
| Alignment crosses | two "+" crosses at (1068.0, 117.0) and (1068.0, 224.5), 21 px tip to tip, 3 px arms, light grey with a dark rim | [measured: row and column profiles] |
| Photodiode die | flip-chip bar x 359.1-380.2, y 97.8-362.6, back side up; 16 small white bumps at its right edge (x 383.6) | [measured: owner reading 2026-12-10, half-intensity edges] |
| Teardrops | nine dark teardrops beside the die (disc centre x 406.3, radius 8.7 px, neck to x 388), y 100.7-366.7; each disc bisected by a thin vertical line | [measured]; purpose not stated (owner reading: photodiode bias, which the bisecting line fits) |
| TIA die | x 134.5-344.0, y 91.5-368.7, laser-marked back side | [measured: owner reading 2026-12-10, row / column medians] |
| TIA bumps | 17 above, 17 below, 5 more at the TIA corners and left edge (138.8, 89.4), (137.7, 371.8), (119.1, 230.6), (131.2, 225.8), (131.1, 235.0) | [measured: bright-blob centroids] |
| Gold pad ring of the TIA | top and bottom rows of 13 gold pads each (10 single, 7 px wide; 3 double, at their measured extents), y 66-75 / 388-396; gold bars x 102-144 at y 67-74 and 388-395; 23 gold pads along the left edge, 7.5 x 9 px, x 103.6, pitch 13.27 px | [measured: yellowness (R + G) / 2 - B over the rows, x extents per pad; 4x crops] |
| Grey pads | top row 21, bottom row 13, bottom right 6 (grey square, round bump, pitch 24.1 px) | [measured: centroids] |
| White squares | 358 hollow squares over the field (7.3 px outer, 3.2 px inner) | [measured]; identity not stated |
| Logo | POET Technologies logo, box (825, 238)-(1008, 293), extent only | [measured] |
| Text | "2XFR4" at x 992.5-1048, y 87-97 (glyph box; vendor font not reproduced) | [measured: 6x crop] |

## High-speed outputs of the TIA (left edge, image px)

Eight channels, as the owner reads them ([measured: owner reading 2026-12-10, 8 high-speed channels on the left
edge]). On the picture each channel is a pair of straight dark lines from two adjacent left pads to the TIA die's left
edge; one single pad separates the pairs. Pads numbered 1-23 top-down (x 103.6, y 84.53 + 13.273 (i - 1)).

| Item | Value | Tag |
|---|---|---|
| Pad count | 23 gold pads between the two gold bars (yellowness peaks along x 100-108; pitch 13.27 px, line fit rms 0.42 px, no gaps in the pitch) | [measured] |
| Line detection | straight-line scans over -60 to 60 deg in x 112-130: 16 lines with a contrast of 11-30 grey levels, in 8 pairs mirror-symmetric about y 230.7 (pad 12) | [measured] |
| Line fits | each line refitted in four x windows (108-115, 114-121, 120-127, 126-134), linear fit rms 0.06-0.52 px; the lines are straight from the pad edge (x 108) to the TIA edge (x 134.5), where their contrast ends | [measured] |
| Channel 1 | pads 1, 2; y at x 108 / 134.5: 88.3 / 118.2 and 96.7 / 126.9 (48.4, 48.7 deg) | [measured] |
| Channel 2 | pads 4, 5; 128.6 / 146.8 and 134.8 / 153.7 (34.4, 35.4 deg) | [measured] |
| Channel 3 | pads 7, 8; 166.5 / 173.7 and 172.6 / 179.5 (15.1, 14.6 deg) | [measured] |
| Channel 4 | pads 10, 11; 207.4 / 200.4 and 213.5 / 205.4 (-14.8, -17.1 deg) | [measured] |
| Channel 5 | pads 13, 14; 249.1 / 252.9 and 254.1 / 260.0 (8.1, 12.6 deg) | [measured] |
| Channel 6 | pads 16, 17; 289.3 / 281.8 and 294.1 / 287.3 (-15.7, -14.4 deg) | [measured] |
| Channel 7 | pads 19, 20; 326.2 / 307.7 and 332.8 / 314.0 (-34.9, -35.4 deg) | [measured] |
| Channel 8 | pads 22, 23; 365.6 / 333.9 and 373.3 / 342.8 (-50.1, -49.1 deg) | [measured] |
| Landing on the TIA edge | pair centres y 122.6, 150.3, 176.6, 202.9, 256.5, 284.6, 310.9, 338.4: pitch 26.3-27.7 px (about 410 um), with a double gap around the three side bumps at y 226-235 | [measured] |
| Line spacing in a pair | 5.1-5.8 px (78-88 um) centre to centre, perpendicular to the lines | [measured] |
| Line width | dark-line FWHM 1.0-1.5 px (15-23 um), at the picture's blur limit; drawn 20 um | [estimate: 15-23 um] |
| Pad pattern | S S G S S G ... S S: 16 signal pads (two per channel) and 7 single pads (3, 6, 9, 12, 15, 18, 21); 8 x 2 + 7 = 23, the measured count. Single-ended GSG would need 17 pads (shared grounds) or 24 (separate grounds); neither matches | [measured] |
| Signal and ground roles | differential pairs, G-S-S-G with shared grounds: the single pads are the grounds between the pairs, the gold bars the outer grounds; on this picture the darker regions are metal | [measured: owner reading 2026-12-11, differential, darker region is metal] |
| Ground regions | dark metal regions, outlines (px): top corner (115.6, 73.5), (144.7, 73.5), (148.0, 91.5), (134.5, 91.5), (134.5, 94.6), on the top gold bar around the three corner bumps; middle (106.9, 227.1), (134.5, 221.1), (134.5, 240.0), (106.9, 234.8), from pad 12 to the TIA edge around the three side bumps; bottom corner (114.5, 388.5), (146.3, 388.5), (148.0, 368.7), (134.5, 368.7), (134.5, 367.8), the mirror image on the bottom gold bar. Diagonal edges: x 116.9 at y 75 to 132.2 at y 92, and x 115.9 at y 387 to 133.3 at y 369 (0.9-1.0 px per px); right edges x 144.7-148.3; middle top edge y 227.1 to 221.2, bottom edge 234.8 to 240.0 over x 108-134; edges under the TIA stop at its edge | [measured: half-intensity edges between the dark level (45-65 grey) and the field beside it, per row or column] |
| Pad ends | each line meets its pad at the corner nearest the other pad of its pair; the fit puts three line ends just outside their pad (channel 3 lower line 1.6 px, channel 5 upper 1.5 px, channel 6 upper 2.5 px at x 106.6): drawn moved onto the pad, 0.9 px inside its edge | [measured]; drawing rule |
| Nets | rfout/rf<k>_s1 (upper line and its pad), rfout/rf<k>_s2 (lower), each labelled on the pad and at the TIA end; rfout/gnd1..gnd7 on the single pads (the middle ground region is on pad 12, net gnd4); rfout/gnd_top and gnd_bottom on the gold bars with their corner regions | drawing |

## Photodiode-to-TIA line pairs (image px)

Eight differential pairs, one per photodiode lane, between the TIA die's right edge (x 344.0) and the photodiode
die's left edge (x 359.1): 15.1 px (230 um) visible ([measured: owner reading 2026-12-11, 8 differential pairs between
the photodiode die and the TIA]; on this picture dark = metal). Measured on row profiles averaged over x 346-355 (0.05 px
steps), 6-12x enhanced crops (local, not committed).

| Item | Value | Tag |
|---|---|---|
| Strips | 16 dark strips (49-52 grey) at 16.6 px pitch, horizontal (positions in four x windows 345-356 agree within 0.5 px); each spans the gap from the TIA edge (half intensity x 343.7-344.35, median 344.0) to the photodiode die's pad marks (x 356.4) and the die edge | [measured] |
| Strip edges (y, top-down) | 98.6-111.5, 116.0-130.2, 131.9-144.9, 149.4-162.2, 165.5-178.4, 182.7-195.7, 198.6-211.9, 216.0-229.1, 231.9-245.1, 249.6-262.7, 265.0-278.5, 282.9-295.8, 298.4-311.7, 316.1-329.5, 331.3-345.3, 349.6-362.6 | [measured: half intensity between the strip level and each light peak] |
| Strip width | 12.8-14.3 px (195-217 um), median 13.1 px (199 um) | [measured] |
| Grouping | pair k = strips 2k-1 and 2k. The light lines alternate: a single narrow line between pairs (y 98, 131, 164, 197, 230, 264, 297, 330, 363; pitch 33.1 px; the photodiode die's top and bottom edges at the first and last) and a double line inside each pair. Lane y at the die's right edge lies 3.4-4.4 px below each pair centre; the other grouping leaves half strips at both ends | [measured] |
| Gap between pairs | single light line, 1.4-3.3 px at half intensity (22-50 um; drawn 1.7-3.3 px), at the blur limit | [measured] |
| Inside a pair | 4.0-4.5 px (61-68 um) between the strips: two light lines 2.85-3.10 px apart with a dark line between them as dark as the strips (35-51 grey); the dark line is drawn as a thin metal line, 15 um wide, without a net (its role, a shield or bias line, is not resolved) | [measured]; width [estimate: 8-23 um] |
| Pad marks | 16 light C-shaped marks beside the photodiode die's left edge, x 356.4-359.1, 6 px high, one per strip at y 106.0, 121.5, 139.1, 155.0, 172.6, 188.2, 206.4, 221.9, 239.7, 254.7, 273.7, 288.3, 306.3, 321.9, 339.6, 355.2 (+-1 px); the mirror of the 16 bumps at its right edge (same y within 0.5-1.6 px) | [measured: bar midpoints and bright-excess centroids] |
| Lane order | pair k = photodiode lane k = TIA input k = TIA output channel k = left-edge channel k, all top-down | [measured] pair to lane; [assumed] TIA input to output order (circuit faces the interposer) |
| Nets | pdtia/pd<k>_s1 (upper strip), pdtia/pd<k>_s2 (lower strip), each labelled at the photodiode end and the TIA end | drawing |

## Dimensions (none stated; all `[assumed]` or `[estimate]`, see config/cells.yaml)

| Item | Value | Tag |
|---|---|---|
| Waveguide | 0.5 um wide; minimum bend radius 100 um; route corners: largest radius up to 3000 um that fits | [assumed] |
| AWG | 24 arms, array pitch 8 um, slab 300 um, I/O pitch 6 um, I/O tapers 30 um to 1.8 um | [assumed] arms; [estimate: 7-9 um] pitch from the blob width; [estimate: 280-330 um] slab from the blob length |
| AWG arms | radial port ray, fan-in bend (120 um) onto a leg parallel to the star axis at 9.5 um pitch, apex bend, mirror fan-out | [estimate: 8.5-10 um] leg pitch from the arm-band width; [assumed] model and fan radius |
| AWG fit result | AWG 1 axes 160.71 / 34.29 deg, apex radii 889-1196 um; AWG 2 axes 160.37 / 38.63 deg, apex radii 1346-1440 um; drawn band of AWG 1 at x 945: y 97.6-112.9; star cells 24.3 x 14.3 px (input stars) | build output |
| AWG phase design | not reproduced: arm length steps vary (AWG 1 -16.2 to -5.2 um, AWG 2 -16.5 to -5.5 um); the drawing matches the stars and the arch only | build output |
| Edge couplers | kind 1: inverse taper to 0.2 um under the bright stub (x 1048 to the edge); kind 2: 12 segments, duty 0.5, over x 1053-1077 | [measured] extents; [assumed] internals |
| Terminations | 60 um taper to 0.1 um under each gold blob (4 px blob) | [assumed] |
| Dummy ends | 60 um taper to 0.1 um | [assumed] |
| Waveguide under the photodiode die | 20 um past the die edge | [assumed] hidden (die face down) |
| High-speed output lines | 20 um wide on the gold pad layer, straight, pad edge to TIA edge | [estimate: 15-23 um] |
| Photodiode-to-TIA strips | measured edges on the gold pad layer, TIA edge to photodiode die edge; thin line inside each pair 15 um | [measured]; [estimate: 8-23 um] thin line |

## Withheld (not drawn)

| Item | Reason |
|---|---|
| Photodiodes pd1-pd8 | on the face of the flip-chip die, which faces the interposer; kept in the schematic and the LVS manifest at their lanes (box across the die width at the lane y, [assumed]), so each lane connects end to end |
| TIA circuits, die pads, bumps under the dies | face down, hidden |
| Output lines under the TIA | the line pairs continue under the flip-chip TIA die to its output bumps; the die back side hides them |
| Photodiode-to-TIA strips under the dies | the strips continue under the TIA die (to its input bumps) and under the photodiode die (to its pads); both die back sides hide them |
| Dark bands beyond the outer pairs | mid-dark bands 3-5 px high above pair 1 (y 94-96, x 346-352) and below pair 8 (y 364-368, x 345-358), 40-62 grey; they join the dark edge lines of the photodiode die's ends, so metal and die-edge shading are not separable |
| Bright spot between pairs 4 and 5 | elongated bright spot (peak 174 grey) in the single light line at y 230, the die's symmetry line; identity (a mark, a bump or a reflection) not resolved |
| Other ground metal of the output lines | between and beside the line pairs the field is hatched and striped tiles of mid grey, not the dark level of the metal regions; no further ground edge is resolved at about 15 um/px |
| Traces between the TIA pad rows and the die | short light strips (about 16 px, 240 um) between the top / bottom pad rows and the TIA edges, partly under the bumps; straight-line scans give angles from -48 to +47 deg that do not map one to one onto the pads |
| Traces from the grey pad rows | short vertical stubs leave some pads and merge into the striped fill within 1-2 pad widths (7x enhanced crops of x 425-560 at both rows); no path is traceable at about 15 um/px |
| Checkerboard fill | grating-like tiles over the whole field; the tiles are not resolved |
| Other text | not legible: the trailing mark after 2XFR4 (likely "-2"), a rotated label left of the logo, a label under the input stars, two labels at the right edge above the bottom pads, a line along the bottom edge |
| Wavelength order across the lanes | not resolved |
| Interior of the logo | vendor artwork, extent only |
