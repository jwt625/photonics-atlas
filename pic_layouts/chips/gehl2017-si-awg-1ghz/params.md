# Parameter sheet: 11-channel 1 GHz silicon AWG with 35 thermal phase shifters (Gehl et al., Optics Express 2017)

Source: M. Gehl, D. Trotter, A. Starbuck, A. Pomerene, A. L. Lentine, C. DeRose, "Active phase correction of high
resolution silicon photonic arrayed waveguide gratings", Optics Express 25, 6320-6334 (2017), doi
10.1364/OE.25.006320, Optica open access. Atlas source `lit:gehl2017`. Picture: Fig. 1 (p.3), embedded image
img_p03_1.png, 1512 x 1156 px: (a) photograph of the die on a copper plate with wire bonds and fibres, 2 mm bar;
(b) phase shifter (10 um bar); (c) star coupler, dark field (50 um bar); (d) shortest switchback (50 um bar);
(e) bend detail (10 um bar). License as printed: (C) 2017 Optical Society of America, Optics Express open access.
Platform: Sandia MESA silicon photonics, 250 nm Si device layer on 3 um buried oxide (p.4).

Tags: `[paper: p.N ...]` (stated), `[atlas: id]` (atlas component rows), `[measured: ...]` (on Fig. 1, image px of
img_p03_1.png, or on an inset where named; measure.py reproduces the die-picture values), `[estimate: range]`,
`[assumed: reason]`. Each value is also in `config/*.yaml`, `plan.py` or `netlist_gen.py` with its tag; this sheet
is the overview. Date 2026-12-13.

## Stated by the paper

| Item | Value | Tag |
|---|---|---|
| Channels | 11 input and 11 output channels, 1 GHz spacing | [paper: p.3] [atlas: cmp_lit_gehl2017_awg_1ghz] |
| Arrayed waveguides | 35 | [paper: p.3; Fig. 1(a) label] |
| Phase shifters | 35 integrated thermo-optic phase shifters, one per arm | [paper: p.3 Fig. 1(a) label; p.4] |
| Footprint | approximately 9 mm x 12 mm; 1.1 cm2 total area | [paper: p.3; p.5; Fig. 1(a) label] [atlas: cmp_lit_gehl2017_awg_1ghz footprint_um2] |
| Star couplers | eleven input waveguides on an arc into a Si slab free-propagation region; 35 output waveguides; about 80 % of the centre input collected | [paper: p.3 Fig. 1(c)] |
| Arm routing | from the input star the light runs along the left edge of the chip; one by one each waveguide turns right and crosses the chip | [paper: p.3] |
| Switchbacks | two sets per arm, each 16 turns of 180 deg; the length increment sits in the straight sections; number and radius of bends identical for every arm; the switchbacks are the two purple triangles of Fig. 1(a); (d) and (e) show the shortest one | [paper: p.3-4] |
| Bend radius | 6 um | [paper: p.4 (OE p.6323); Fig. 1(e) p.3] [atlas: cmp_lit_gehl2017_awg_1ghz min_bend_radius_um] |
| Straight waveguide | fully etched ridge, 1 um wide | [paper: p.4] [atlas: cmp_lit_gehl2017_wg_1um] |
| Bend waveguide | tapers to 400 nm (single mode) at each 180 deg bend; 32 bends per arm | [paper: p.4; Fig. 1(e)] [atlas: cmp_lit_gehl2017_wg_400nm] |
| Phase-shifter section | at the chip centre between the two switchbacks the waveguide tapers to a partially etched rib | [paper: p.4] |
| Heater | two n+ doped Si slab regions in series, 1.8 um from the waveguide centre on either side | [paper: p.4] [atlas: cmp_lit_gehl2017_doped_si_heater heater_gap_um] |
| Ground traces | phase shifters 1-17 share one common metal ground trace, 18-35 a separate one | [paper: p.9] |
| Electrical I/O | the 35 phase shifters are wire bonded to a breakout printed circuit board (off chip, not drawn) | [paper: p.4; Fig. 1(a) caption: wire bonds at top and bottom] |
| Optical I/O | edge coupled with inverse Si tapers; fibres in at the left, out at the right | [paper: p.3; Fig. 1(a) labels] [atlas: cmp_lit_gehl2017_inverse_taper] |
| Longest path | approximately 17.4 cm | [paper: p.5] |
| Layer stack | 250 nm Si, 3 um buried oxide | [paper: p.4] |

## Picture and scale

The picture is tilted: it is turned 0.47 deg counter-clockwise on screen (scale.yaml rotation_deg) so the die is
axis-aligned; every placement value below is in px of that aligned copy. [measured: rib rows 0.41-0.43 deg, column
edges 0.51-0.54 deg, pad rows 0.26-0.53 deg clockwise in the raw picture]

| Item | Value | Tag |
|---|---|---|
| Die box | x 278.5-838.5 px, y 119.5-656.0 px (raw picture; 12.43 x 11.91 mm at the chosen scale) | [measured: die edges on 4x crops] |
| Scale | 22.1949 um/px, range 21.69-22.70 | [estimate: the longest arm 17.4 cm (p.5), read as 17.0-17.8 cm; plan.py --solve-scale]; 17.35-17.45 cm gives 22.13-22.26 |
| 2 mm bar | 96 px, 20.83 um/px (20.62-21.05) | [measured: x 68-164 px] conflict: 6.1 % below; at 20.83 um/px the longest arm is 16.3 cm and arms 192.2 um apart cannot hold a 193.96 um switchback stack |
| Arm-pitch floor | 9.229 px >= 193.96 um (16 x 12.06 + 1 um core), so at least 21.02 um/px | [measured: row pitch] [paper: p.4 16 turns, 6 um radius] [measured: inset (e) pass pitch 12.06 um] |
| Pass grid | 17 x 12.06 = 205.0 um over the 9.229 px row pitch: 22.21 um/px | consistency line: the switchback field reads as one uniform 12 um pass grid |
| Inset (d) width | shortest right switchback 126.3 um; on the die 5.69 +- 0.7 px from its column edge: 19.8-25.3 um/px | consistency line (weak); held as the end condition of the length solve |
| Footprint width | 548.9 px waveguide extent = 12.18 mm (stated: approximately 12 mm) | consistency line: 20.95-22.77 um/px for 11.5-12.5 mm |
| Free spectral range | 17.5 GHz at n_g 3.7; 15.4-18.0 GHz for n_g 3.6-4.2 | [estimate: n_g about 3.7 from p.5 "~2.5 times shorter than silica"]; Fig. 8(a) p.12 shows no second order over 1545.00-1545.14 nm, so above about 13 GHz; does not discriminate between the scales |
| Inset scales | (b) 0.1796, (c) 1.0417, (d) 0.7042, (e) 0.1695 um/px | [measured: inset bars 55.7, 48, 71, 59 px against 10, 50, 50, 10 um] |

## Placement (aligned px; full lists in config/placement.yaml)

| Item | Value | Tag |
|---|---|---|
| Rib rows | y = 204.919 + 9.22861 k, k = 0 (top, longest arm) .. 34 | [measured: rms 0.119 px] |
| Arm numbering | paper arm and phase shifter n = 35 - k: 1-17 = rows 18-34 (bottom), 18-35 = rows 0-17 (top); arm 35 is the longest | [paper: p.11 phase shift linear across the 35 waveguides; p.10 Fig. 6(b) cross-talk relative to waveguide 18 negative for 1-17, positive for 19-35] [measured: the top row has the widest switchbacks] |
| Switchback outer edges | left 291.80 + 6.060 k - 0.0035 k2; right 820.58 - 5.996 k + 0.0008 k2 | [measured: band above each rib row, rms 0.42 / 0.56 px] |
| Column edges (inner bends) | left 500.17 - 0.0167 k, right 612.44 - 0.0134 k | [measured: rms 0.05 / 0.28 px] |
| Phase-shifter steps | top group x = 597.44 - 5.494 k (west end); bottom group x = 598.90 - 5.596 (k - 18) (east end) | [measured: rms 1.17 / 0.52 px]; row 17 (phase shifter 18) moved 1.08 px east so its doped strips lie on the full slab |
| Row metal | east of the phase shifter in rows 0-17, west in rows 18-34; centred on the rib row within 0.2 px | [measured: step direction and centroid per row] |
| Pads | 20 top (y 176.8-186.9) and 20 bottom (y 536.2-546.0) at 13.6 px pitch, 8 px wide | [measured] |
| Pad risers | pad-width leads from each connected pad to its wedge; edge pairs at pad centre +-3.3 px | [measured: fine stripes, FFT period 6.6-6.9 px] |
| Metal wedges | four filled triangles, bases near rows 0 and 34 straddling the column corners, apexes at the pad rows; dark triangles between the pairs (top x 503-604, bottom x 508-597 at the base) carry no metal | [measured: edge-line fits rms 0.25-0.52 px; bottom-right through three measured vertices; base edges top-left 206.5, top-right 204.6, bottom-left 518.5, bottom-right 518.8 px]; the top-left base is drawn on its measured edge, the other three 21 um outside rows 0 / 34 (0.6-1.2 px from their edges) to clear the phase shifters and runs of rows 0 and 34 [assumed] |
| Wedge tails | the outer ends are 3-4 px bands along the base; top-left to x 423.2 and bottom-right to x 671.6 | [measured: band to x 430 / 662 px] [assumed: extended to the centres of top pad 2 and bottom pad 18, which the pad count needs] |
| Output star | free-propagation region centred at y 521.4; array face centre (827.10, 517.34) | [measured: callout circle (c); output lane band x 826.6-827.5] |
| Input star | array face centre (285.40, 517.34) | [measured: input lane band x 285.1-285.8, FWHM 5 px] y as the output star [assumed] |
| Lanes | 4.7 um pitch along both die edges, top arm outermost, bundles centred on the lane bands | [measured: inset (c) array fan width where it turns parallel] [assumed: the lanes keep that pitch] |

## Arm lengths and path-length check (plan.py)

| Item | Value | Tag |
|---|---|---|
| Length rule | every arm is one continuous path; L_k = L_0 - k dL exactly; per-row inner edges; the shortest right switchback held at the inset (d) width | [paper: p.4 the increment is in the switchback straights] |
| L_0 | 17.40 cm | [paper: p.5] |
| dL | 4636 um | derived: constrained fit to the measured-stair lengths, residual rms 214 um, max 447 um (row 0); outer edges moved rms 0.30 px, max 0.63 px |
| Shortest arm | 1.638 cm | derived |
| FSR | c / (n_g dL) = 15.4-18.0 GHz for n_g 3.6-4.2 (17.5 GHz at 3.7) | [estimate: n_g not stated] above the 11 GHz the 11 channels at 1 GHz need |
| Shortest right switchback | 126.3 um outer extent (W 113.9 um); shortest left 128.8 um | [measured: inset (d) 126.3 um, end condition]; inset (d) compare: the picture's loops span 124 um at 0.7042 um/px |
| Route corners | 20 um minimum radius on every lane, run, fan and I/O guide | [assumed]; the switchbacks keep their 6 um bends [paper: p.4; Fig. 1(e) p.3] |

## Pad allocation

Top row (left to right): pad 1 unconnected, pads 2-11 = signal of rows 27 .. 18 (phase shifters 8 .. 17), pads 12-19
= signal of rows 0 .. 7 (phase shifters 35 .. 28), pad 20 = common ground of phase shifters 18-35. Bottom row: pad 1 =
common ground of phase shifters 1-17, pads 2-8 = signal of rows 28 .. 34 (phase shifters 7 .. 1), pads 9-18 = signal
of rows 17 .. 8 (phase shifters 18 .. 27), pads 19-20 unconnected. [measured: risers under top pads 2-20 and bottom
pads 1-18; wedges over top pads 2-11 / 12-20 and bottom pads 1-8 / 9-18] [assumed: the right wedges carry rows 0-17
and their ground, the left wedges rows 18-34 and theirs (the only split that gives each group its count);
order-preserving, non-crossing lines; the outermost pad of the top-right and bottom-left wedges is the ground].

## d.c. wiring

- Drawn [measured: inset (b)]: both phase-shifter leads, 12.6 um wide, run to 33 um from the core, where inset (b)
  shows them leaving its window; signal = left lead, ground = right lead (the U-shaped return trace joins the right
  lead). Rows 0 and 34 end their leads at 19 um, 2 um (the metal spacing floor) before the wedge base, which is drawn
  21 um outside those rows [assumed: inset (b) shows a lead length the wedge leaves no room for there].
- Drawn [assumed split of the measured row metal]: per row a 4 um signal run 16.5 um beside the core on the lead
  side and a 4 um ground run 13.9 um beside it on the other side. Both start 2 um beyond the inset (b) window (61.3 um
  east of the left contact column for rows 0-17, 13.8 um west of it for rows 18-34) and follow the row to the column
  edge its row metal shows (rows 0-17 east, 18-34 west). Each run has an electrical port at both ends.
- Not drawn: the joint from each lead to its run (70 withheld parts, one per lead, on the lead's net). Fig. 1(a) does
  not resolve it and inset (b) shows the leads leaving its window, so its path is not known.
- Drawn [measured outlines, assumed split]: the four wedges, each split into one sector per pad (2.5 um gaps), each
  sector ending in its pad's riser; each sector has an electrical port at its neck on the base, where its withheld
  line arrives.
- Not drawn (withheld netlist parts that keep each net connected): the 35 signal lines from the column edges to the
  wedges, and the two common ground traces of phase shifters 1-17 and 18-35 (p.9). The picture shows no metal inside
  the column or in the dark triangles between the wedges, the column rims do not read as metal, and inset (d) shows
  no metal along the bottom-right column edge, so the paths are not known.

## Unit cells (um; config/cells.yaml)

| Cell | Values | Tag |
|---|---|---|
| Waveguide | 1.0 straight, 0.4 at bends, route corners Euler p = 0.5, radius 20 um or more (route floor 20 um; the switchback bends keep 6 um) | [paper: p.4] route radius [assumed] |
| Switchback | 16 circular 180 deg turns, r = 6 um, pass pitch 12 um, 0.4 -> 1.0 um linear tapers 30 um each side of a bend, stack height 192 um | [paper: p.3, p.4] [measured: inset (e) bend outer-to-outer 12.46 um, pitch 12.06 um, taper plateau 29-39 um; inset (d) 17 passes] |
| Rib section | core 1.0, slab 14.4 wide, pointed slab taper 121 um at each switchback inner bend | [measured: inset (b) slab band 80 px; inset (d) taper] core width [assumed] |
| Phase shifter | n+ strips 1.8-7.2 um from the core, x -1.25..40.25; contact column x 0 (2.5 wide, y 1.1..7.5 and -7.2..-1.4); bridge column x 38.8 (2.9 wide, y -9.9..9.2); U-shaped return trace 2.25 wide at y 13.9 from the left contact to a right leg at x 50.0; leads 12.6 wide at x -0.55 and 50.7, from y -8.8 to -33 (rows 0 and 34: -19) | [paper: p.4 gap 1.8 um, series connection] [measured: inset (b) at 0.1796 um/px] via slots, rows 0 and 34 lead ends [assumed] |
| Star coupler | slab length 182, array pitch 2.5 (35), I/O pitch 3.1 (11), taper band 50; array guides radial for 25 um past the tapers, then Euler bends (80 um) to vertical 127 um above the slab face; I/O guides Euler-bent (40 um) to 6.4 um pitch, parallel from 126 um below the aperture | [measured: inset (c) at 1.0417 um/px] Rowland geometry, taper width 2.0, bend radii, 20 um I/O stub [assumed] |
| Pad | 8 px x 10.5 / 12 px (177.8 x 233.3 / 266.6 um), opening inset 10 um | [measured] opening [assumed] |
| Traces | row runs 4 um wide, from 2 um beyond the inset (b) window (x -13.8..61.3 about the left contact column); wedge bases as in Metal wedges; sectors 2.5 um apart, necks 8 um + 10 um steps | [assumed: sub-pixel on the die] |

Layer model (config/layers.yaml): WG 1/0 (fully etched core), SLAB90 3/0 (rib slab, partial etch), HEATER 47/0
(n+ strips), VIA1 44/0 (contacts), M2 45/0 (the one metal seen: pads, leads, runs, wedges), PADOPEN 46/0, DIE 64/0,
NET_LABEL 90/0. Layer numbers are [assumed: the paper names no process layers].

## Inset compares (at the inset's own scale, unrotated frame)

- (b) phase shifter vs ps_a16 (row 19, leads south, runs west) and ps_a20 (row 15, mirrored, runs east; inset flipped
  about its core line): slab band, core, contact and bridge columns, U trace and both leads coincide; the leads reach
  the window edge 33 um from the core as on the inset, and no run enters the window (the inset shows no metal beside
  the cell).
- (c) star coupler vs sc_out: array aperture, slab length, I/O aperture and the curved array and I/O fans coincide.
- (d) shortest switchback vs sb_r_a01: pass pitch, pass count, slab-taper tip and width (126.3 um drawn, 124 um on
  the inset) coincide. The inset shows no metal beside the switchback (one reason the lines to the wedges are withheld).
- (e) bend detail vs the second left bend of sb_r_a01: radius, pitch and taper positions coincide.

## Withheld

| Item | Reason |
|---|---|
| 22 inverse-taper edge couplers and the 22 I/O waveguides from the stars to the facets | the paper states edge coupling with inverse tapers; Fig. 1(a) does not resolve their routes or the facet positions |
| Dashed outlines above the top pads (y 157 and 167 px) and below the bottom pads (y 552 and 563 px) | identity and layer not resolved (pad-row outlines or bond marks) |
| 70 lead joints, from the end of each phase-shifter lead (33 um from the core) to the start of its row run | Fig. 1(a) does not resolve them; inset (b) shows the leads leaving its window |
| 35 signal lines from the row runs at the column edges to the wedges | path not resolved: no metal inside the column or in the dark triangles, column rims not metal, inset (d) shows no metal along the bottom-right column edge; p.4 states the shifters are wired to the pads |
| Two common ground traces (phase shifters 1-17 and 18-35) | p.9 states that they exist; Fig. 1(a) does not show their path |
| Wire bonds, breakout board, copper plate | off chip |

## Not stated by the paper

Pad size and pitch, trace widths, metal stack and layer numbers, contact and via design, rib width and etch depth,
slab taper length, star-coupler grating geometry (Rowland radius, taper widths), I/O waveguide routes, edge-coupler
positions, die size, which physical row is arm 1.

## Open points

1. Scale: the 2 mm bar of Fig. 1(a) gives 20.83 um/px, the 17.4 cm longest path 22.19 um/px (6.1 % apart). The bar
   is kept as a conflicting line; the path-length scale also respects the arm-pitch floor (21.02 um/px).
2. Lines to the wedges and the ground traces: not drawn (Withheld); the picture excludes the column interior, the dark
   triangles and (inset (d)) the bottom-right column edge, and shows no other path.
3. Leads and runs at the phase shifter: drawn as inset (b) shows them, leads to 33 um and no metal beside the cell
   inside the window; the row runs start 2 um beyond the window, and the joints between leads and runs are withheld,
   since Fig. 1(a) does not resolve where the leads go after the window. At rows 0 and 34 the leads end at 19 um
   because the wedge base is drawn 21 um outside the row [assumed].
4. Risers: the picture shows the pad risers only as faint edge pairs; they are drawn as solid pad-width bars.
5. Wedge tails to top pad 2 and bottom pad 18 are extended past where the bright band fades (7-10 px) because the pad
   count needs both pads connected.
