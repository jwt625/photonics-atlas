# Parameter sheet: Kerr comb-driven 32-channel DWDM transmitter (Rizzo et al., Nature Photonics 2023)

Source: A. Rizzo et al., "Massively scalable Kerr comb-driven silicon photonic link", Nature Photonics 17, 781-790
(2023), doi 10.1038/s41566-023-01244-7, CC BY 4.0. Atlas source `lit:rizzo2023`. Picture: Fig. 3d (p.5), full-die
microscope image of the transmitter before wire bonding, 1524 x 420 px embedded image, with six close-ups (microdisk
modulator, waveguide crossing, interleaver, four-port 3 dB splitter, thermo-optic phase shifter, three-port 3 dB
splitter). Platform: AIM Photonics 300-mm MPW, 220 nm Si on 2 um buried oxide, Si3N4 layers for edge couplers and
escalators (p.11).

Tags: `[paper: p.N ...]` (stated in the paper), `[atlas]` (atlas component rows), `[measured: ...]` (on the Fig. 3d die
picture in image px, or on a close-up where named), `[estimate: range]`, `[assumed: reason]`. Each value below is also
in `config/*.yaml` or `netlist_gen.py` with its tag; this sheet is the overview.

## Stated by the paper

| Item | Value | Tag |
|---|---|---|
| Die | 4.15 mm x 1.1 mm transmitter chip | [paper: p.4; arrows in Fig. 3d p.5] |
| Channels | 32 wavelength channels; two de-interleaver stages split the comb into four groups; four banks of eight cascaded microdisk modulators; two interleaver stages recombine the groups onto one fibre | [paper: p.4] |
| (De)interleavers | asymmetric ring-assisted MZIs (RMZIs), "an identical binary tree" for the recombination | [paper: p.4, p.11] |
| RMZI heaters | a thermo-optic phase shifter in both the ring and the bottom arm; 25 mW on the bottom arm gives FSR/2; FSR 210 GHz | [paper: p.12; p.15 Extended Data Fig. 2f] |
| First-stage tap | 10 % power tap in the bottom arm of the first de-interleaver stage, looped back to an output edge coupler | [paper: p.12] |
| Last-stage tap | a tap before the last interleaver stage for the final alignment | [paper: p.12] |
| Bus taps | power taps at the end of each bus | [paper: p.12] |
| Optical I/O | one fibre in, one fibre out, six ancillary ports; eight-channel fibre array at 127 um pitch | [paper: p.4, p.12] |
| d.c. I/O | 96 d.c. wirebonds around the periphery at 100 um pitch | [paper: p.4] |
| RF I/O | inner high-speed pads left exposed for multi-contact wedge probes | [paper: p.5] |
| Modulators | AIM PDK microdisk modulators, embedded vertical p-n junction, integrated heater, FSR about 25.6 nm, four nominal wavelength designs (1550, 1556.4, 1562.8, 1569.4 nm) | [paper: p.11-12] |
| Waveguide | single-mode Si strip, 480 nm nominal width, 220 nm Si | [paper: p.11] [atlas: cmp_lit_rizzo2023_aim_si_strip_wg] |

Atlas rows for this chip (`data/components/components.csv`): `cmp_lit_rizzo2023_aim_si_strip_wg`,
`cmp_lit_rizzo2023_rmzi_deinterleaver`, `cmp_lit_rizzo2023_rmzi_heater`, `cmp_lit_rizzo2023_aim_edge_coupler_packaged`,
`cmp_lit_rizzo2023_microdisk_resonator`, `cmp_lit_rizzo2023_microdisk_heater`. None gives a disk radius, a gap or a
(de)interleaver dimension.

Not stated: disk radius and gap, splitter, coupler, crossing and phase-shifter dimensions, arm and ring lengths, bend
radii, metal stack, pad size, trace width, fill rules, which bank carries which wavelength design.

## Stated counts against the picture

| Item | Stated | On the picture and drawn |
|---|---|---|
| Microdisk modulators | 32 (4 x 8) | 32 |
| RF probe pads | not counted in the text | 64 (two per modulator) |
| (De)interleaver cells | 6 (1 + 2 and 2 + 1) | 6 |
| Phase shifters | 12 (ring and bottom arm of each cell) | 12 |
| Edge couplers | 8: one input, one output, six ancillary | 8, all followed to their devices: input at coupler no. 7, output at coupler no. 3, ancillary at nos. 1, 2, 4, 5, 6 and 8 (numbered from the top) |
| d.c. wirebonds | 96 | 88 pads (40 top, 9 left, 39 bottom) on Fig. 3d, and bonds at the same 88 positions on Fig. 3c, where all four die edges are in view; the stated 96 is contradicted, see open points |
| Crossings, 10 % taps, bus taps | not counted in the text | 2, 2, 4 |

## Picture and scale

| Item | Value | Tag |
|---|---|---|
| Frame | right die edge (facet) at x 1520 px from the picture edge; left, top and bottom are the picture edges (no die edge visible there); y down; x_um = x_px s, y_um = (420 - y_px) s. Positions in config/placement.yaml are pixel indices (integer = pixel centre); blocks/plan.py adds the half pixel | [measured] |
| Scale s | 2.718 um/px, range 2.704-2.730 | [estimate] two long pad rows, edge couplers within 0.2 % |
| Top d.c. pad row | 36.793 px pitch over 39 intervals: 2.718 um/px | [measured: pad edge fits] against [paper: p.4 100 um] |
| Bottom d.c. pad row | 36.791 px over 38 intervals: 2.718 um/px | [measured] against [paper: p.4] |
| Left d.c. pad column | 36.978 px over 8 intervals: 2.704 um/px | [measured] against [paper: p.4] |
| Edge couplers | 46.62 px over 7 intervals: 2.724 um/px | [measured: window centres] against [paper: p.12 127 um] |
| Keystone | pad rows that are straight on the die run at a slope on the picture: top d.c. row +0.36 px per 1000 px, RF rows -0.17 / -1.00 / -0.82 / -1.04 (banks A to D), bottom d.c. row -1.54. The same effect gives 2.704 um/px at the left pad column and 2.724-2.730 at the edge couplers. Rows are drawn straight at their y in the middle of the picture (x 760 px); fill, traces and couplers are drawn where the picture shows them, up to 1.1 px (3.0 um) off the straight bottom row at its ends | [measured: pad edge fits, residual 0.02-0.10 px] |
| Die arrows | 4.15 mm over 1528.7 px (2.715 um/px), 1.1 mm over 433.4 px (2.54 um/px, two digits) | consistency only |
| Built field | 4131 x 1142 um | [measured] |
| Close-up scales | interleaver 0.4637, crossing 0.375, phase shifter 0.243, four-port 0.314, three-port 0.189, modulator 0.1007 um/px | [measured: the 2.93 um fine-fill pitch seen on every close-up, anchored on the interleaver close-up, which correlates with the die at 0.945, and on the crossing close-up, 0.964] |
| Printed scale bars of the close-ups | disagree with the die by 0.63-1.14x; not used | [measured] |

## Optical path (followed on the picture)

| Section | Course |
|---|---|
| Input | coupler no. 7 (counted from the top) to the three-port splitter of de-interleaver stage 1 |
| Stage 1 to 2 | upper output to the upper stage-2 cell; lower output through the 10 % tap to the lower cell; tap line to coupler no. 8 |
| Feeds | upper cell to buses A and B, lower cell to buses C and D, entering each bus at its east end |
| Banks | modulators 8 to 1 from east to west, then a four-port 3 dB splitter at the west end, its fourth port unused |
| Loops | eight lines, two per bus, around the left side and along the top |
| Recombination | banks C and D into the upper stage-1 interleaver, A and B into the lower one; then stage 2 and the output, coupler no. 3; tap on the lower arm before the last stage to coupler no. 4 |
| Bus monitors | the other output of each bus-end splitter: bank D to coupler no. 1, C to no. 2, B to no. 5, A to no. 6 |
| Crossings | crossing 1: bank-D lane over the line to coupler no. 2; crossing 2: bank-A lane over the line to coupler no. 5 |

[measured: fill-free windows followed on 6-14x crops]. Which output of a symmetric bus-end splitter goes on and which
is the monitor follows from the line ends, not from a label. Banks A to D are named from top to bottom.

## Placement (image px; full lists in config/placement.yaml)

| Item | Value | Tag |
|---|---|---|
| Edge couplers | y 43.4 / 90.0 / 136.7 / 183.3 / 230.0 / 276.6 / 323.3 / 369.9; Si side at x 1407 | [measured: window centres]; start of the Si3N4 overlap read from the widening of the window |
| (De)interleaver cells | four-port splitter centres: L1 (1141.75, 323.25), L2 upper (917.9, 299.2), L2 lower (917.7, 347.26), U1 (1191.7, 136.27), U2 upper (967.15, 112.61), U2 lower (967.1, 160.39); the three upper cells are mirrored top to bottom | [measured: bright splitter bodies] |
| Crossings | (908.48, 71.04), (849.3, 162.0) | [measured] |
| Modulators | x 237.35 + 73.67 k, y 94.77 / 208.62 / 251.47 / 365.42; banks A and C are the cell of B and D turned by 180 deg | [measured: RF pad pairs, correlation of the modulator close-up] |
| Bus-end splitters | x 164.5, y 95.37 / 211.75 / 252.4 / 368.81 | [measured: bright bodies, rows 211-212 in bank B and 252-253 in bank C] |
| Hooks at the bus ends | outer rows y 97.4 / 214.0 / 254.4 / 370.8; inner rows of banks B, C, D y 210.2 / 250.5 / 367.5 | [measured: edges of the fill-free window]; inner row of bank C [estimate: 250-251] |
| d.c. pads | rows y 19.03 and 392.1, column x 36.24 | [measured: edge fits] |
| d.c. traces | 86 paths pad to device, each row and line an intensity peak | [measured] |
| Large fill squares | 17380 centres, all drawn; at the facet column the squares are moved in by up to 0.96 um so that none passes the die edge | [measured: fill_scan.py] |

## Unit cells (um; config/cells.yaml)

| Cell | Value | Tag |
|---|---|---|
| Waveguide | width 0.48 | [paper: p.11] |
| Bend radius | long routes 20 minimum radius (corners take 24-27 per side on the die); inside the (de)interleaver cells limited by the hooks, smallest 3.44; every corner a partial Euler bend with p = 0.5 | [measured: die corners; interleaver close-up, hook runs 9.95-10.3 apart] |
| (De)interleaver cell | delay arm with two hooks on each side and a phase shifter, second arm with the ring coupler, ring with two hooks and a phase shifter; all runs at the close-up positions | [measured: interleaver close-up at 0.4637 um/px] |
| Four-port 3 dB splitter | one body 94.4 x 5.0; two tapered guides with a slit at each end, 14 long, 2.4 apart at the ends | [measured: four-port and interleaver close-ups] |
| Three-port 3 dB splitter | body 11.0 x 3.5; two 17 long tapers 2.0 apart, one 14 long taper | [measured: three-port close-up] |
| Ring coupler | two parallel lines 41.3 long | [measured]; spacing 1.0 [estimate: 0.9-1.2, not fully resolved] |
| 10 % taps | two parallel lines 8 long, gap 0.2 | [assumed: not resolved]; position +-4 px [measured: branch of the window] |
| Phase shifter | comb of ten fingers 52 long on a widened section 5.7 wide with 20 long tapers; five fingers joined to a continuous bar, five to a segmented bar; two leads 2.4 wide, 0.6 west of their fingers where they widen | [measured: phase-shifter close-up at 0.243 um/px] |
| Phase shifter, hidden parts | heater element 4.6 wide under the comb, lower-metal strap joining the segmented bar, vias | [assumed: not visible] |
| Crossing | four equal arms, 4.5 wide at the centre, narrowing to the strip width at 37 | [measured: crossing close-up, half-level widths] |
| Microdisk modulator | disk radius 4.03 (3.9-4.2); bus 3.1 below the disk centre, running down to 4.56 below it (1.44 deeper) within 5.5 to each side, drawn as Euler S-bends; two RF fingers, broken ring contact, bar, riser and two heater lines as on the close-up | [measured: modulator close-up at 0.1007 um/px] |
| Modulator, hidden parts | bus gap 0.29 [estimate: 0.2-0.5, from the measured bus line and disk edge; the metal bar hides the disk edge at that point]; heater as a half ring of radius 2.25 between the two heater-line ends; vias | [assumed: not visible] |
| RF pads | 60 x 60, pairs 100 apart, centre 75.2 from the disk; triangular leads | [measured: die and modulator close-up] |
| d.c. pads | 60 x 60 | [measured: 22.2-22.5 px] |
| Pad openings | 3.0 inside the pad edge | [assumed] |
| Pad dot array | dark dots inside every pad opening, square lattice turned by 45 deg, pitch 6.35; own layer, nature not identified | [measured: spectrum over 88 + 64 pads]; dot size 3.2 [estimate: from the receiver die] |
| d.c. traces | 5.2 wide; modulator leads 2.2 | [measured: line profiles 5.0-5.9; modulator close-up] |
| Edge coupler | Si3N4 taper 0.2 to 1.0 over 150, overlap with the Si taper 90 | [assumed: dimensions not stated]; overlap [estimate: 80-100, widening of the window] |

## Fill classes

| Class | Size | Pitch | Layer | Windows | Tag |
|---|---|---|---|---|---|
| Large squares (cream) | 7.9 | measured centres, about 13 | FILL 82/0 | as measured; squares within 1.0 of a drawn waveguide left out whole | [measured: die; size on the crossing close-up] |
| Fine squares (orange) | 1.7 | 2.93 square grid | FILL_M 84/0 | 5.6 from waveguides; 6.3 from the phase-shifter combs (wider at the comb ends and beside the leads, and at the three-port splitters); 8.0 from the axis along the four-port splitters and their tapers; 3.0 from pads; 0.1 from other metal; measured wider windows at the stage-1 de-interleaver and the stage-2 interleaver, at the four-port splitters of the other four cells, at the bus-end splitters and along the edge couplers (config/placement.yaml `windows`); squares hidden under the large ones not drawn | [measured: crossing, modulator, phase-shifter, four-port and interleaver close-ups; red and dark areas of the die] |
| Smallest squares (green) | 0.5 | 0.89 square grid | FILL_S 85/0 | between the fine squares beside each modulator, inside the field of the close-up | [measured: modulator close-up]; at the other modulators [estimate: not resolved on the die] |

The grid position of the fine squares is fitted at the modulator close-up and not resolved elsewhere on the die (1.1 die
px per period) [estimate].

The large squares are a metal level above the traces [measured: whole bright squares lie over the orange traces and cover
them]. The name of the level is not stated. Each square is an island; the checks treat the class as a conductor, so a
square joined to a trace would be reported.

## Withheld or not drawn

| Item | Reason |
|---|---|
| Crown emblem of the Columbia University logo | artwork of about 8 x 6 px, shape not resolved; the two text lines are drawn |
| d.c. traces of modulator 3 of bank C | the picture shows two short stubs beside the disk and no trace on either side; none drawn. Its heater is in the cell |
| Any metal at bottom pad 27 | none on the picture |
| One large fill square at (276.5, 285.5) px, between two RF pads of bank C | on the grid of its column, but partly covered: only its upper right part is seen, at about half the brightness of its neighbours; not drawn, and the fine fill runs on there |
| Large fill squares cut by the left and bottom picture edges | not whole on the picture; not drawn |
| Short bars among the smallest fill | on the modulator, crossing and phase-shifter close-ups some of the smallest squares merge into bars; irregular, not drawn |
| Smallest fill away from the modulators | seen as broken rows along window edges on the crossing and phase-shifter close-ups; extent and pitch not resolved |
| A small lighter patch between the two arms beside each 10 % tap | about 5 x 4 px; read as fine squares and drawn as such; a coupler detail is not excluded |
| Dark dots along the wide traces | the interleaver close-up shows small dark dots on some trace lines (openings or fill seen through); size and nature not resolved |
| p-n junction, doping and the silicon contact layers of the modulators | not visible; no dimension stated |

## Open points

- 96 stated wirebonds against 88 pads on the die picture (Fig. 3d) and 88 bonded positions on the package picture
  (Fig. 3c). Traced use: 62 pads for the heaters of 31 modulators, 24 for the
  twelve phase shifters, top pad 28 joined to pad 29, bottom pad 27 free. With modulator C3 connected it would be 64 + 24
  = 88, equal to the pads [estimate: a reading; the paper does not break the number down]. The remaining 8 of 96 have no
  pad on either picture (the left column ends at 9 pads, no pads on the right edge).
- The paper states that all thermal biases were addressable (p.5); on the pictured die modulator 3 of the third bank has
  no trace. Not resolved.
- The dashed arrow of the modulator close-up starts beside modulator 5 of bank D; the large squares on the close-up sit
  as at modulators D4 and B4 (one square 5 px right of the disk centre and 2.4 px above), not as at D5. The modulator cell
  is the same at all 32 positions, so only the grid position of the fine fill uses this (taken at D4).
- Three traces of the lower interleaver group cross or overlap other traces (ring leads and one arm lead of the lower
  stage-2 de-interleaver). Traces of different nets overlap side by side at x 1080-1140 px, so there are two metal levels
  [measured]. The three are drawn on the lower one [estimate: they are the darker lines].
- Three dark specks at (1403, 8), (1243, 97) and (1258, 360) px are read as dust, not as devices [estimate].
- The paper puts the second phase shifter in the "bottom arm"; on this die it is in the delay arm, which is the upper arm
  of the close-up and of the lower three cells and the lower arm of the three mirrored cells.
- The four wavelength designs of the modulators (p.12) are not told apart on the picture; one cell is used for all.
