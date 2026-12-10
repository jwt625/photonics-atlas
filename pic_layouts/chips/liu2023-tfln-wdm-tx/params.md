# Parameter sheet: Liu et al. 2023, four-channel TFLN WDM transmitter

Source: H. Liu, B. Pan, Y. Huang, J. He, M. Zhang, Z. Yu, L. Liu, Y. Shi, D. Dai, "Ultra-compact lithium niobate
photonic chip for high-capacity and energy-efficient wavelength-division-multiplexing transmitters", Light: Advanced
Manufacturing 4, 13 (2023), doi:10.37188/lam.2023.013. Atlas source id `eo:liu2023`. License as printed (p.1):
Creative Commons Attribution 4.0 (CC BY 4.0). Locators: page numbers of the published PDF (10 pages).

Tags: `[paper: p.N ...]`, `[atlas: component_id]`, `[measured: ...]` (on the deskewed die picture, image px),
`[estimate: range]`, `[assumed]` (with reason). Scale for px -> um: 0.9556 um/px (config/scale.yaml).

## Die picture

| Item | Value | Locator / tag |
|---|---|---|
| Figure | Fig. 3a, optical microscopy image of the fabricated chip | [paper: p.6 Fig. 3(a)] |
| Embedded image | `img_p06_12.png`, 3346 x 1379 px, RGB | [measured: PDF page 6 image xref 697] |
| Placement on page | 424.659 x 175.017 pt at (82.303, 86.798) pt, isotropic 0.126916 pt/px | [measured: PDF image transform] |
| Scale bar | 200 um, white vector line 437.742-464.304 pt (butt caps) = 209.29 image px | [paper: p.6 Fig. 3(a)] [measured: PDF vector] |
| Rotation of the picture | content turned 0.063 deg clockwise on screen; deskewed copy used for all measurements | [measured: straight bus fit, slope 1.097e-3, rms 0.16 px over 2580 px] |
| Die edges | not in the picture (the picture shows only part of the die) | [measured] |
| Annotations | page overlay only (labels, dashed boxes, bar are PDF vectors, not in the embedded image) | [measured] |

## Topology

| Item | Value | Locator / tag |
|---|---|---|
| Channels | 4 wavelength channels, 4 FP-cavity modulators, 4-channel WDM filter | [paper: p.1 abstract; p.3 Fig. 1(a)] |
| Filter stage | mode (de)multiplexer (adiabatic dual-core taper, waveguides A and B) + MWG | [paper: p.3 Fig. 1(c); p.4] |
| Filter cascade order | lambda1 < lambda2 < lambda3 < lambda4 from left (output side) to right | [paper: p.5; p.3 Fig. 1(a)] |
| Filter port use | TE0 in at left of B, converted to TE1 at right of A, reflected by MWG to TE0, out at left of A | [paper: p.4] |
| Modulator | 2 x 2 FP cavity: mode (de)multiplexer, MWG reflector, straight Lwg, MWG reflector; G-S electrodes on both sides | [paper: p.5; p.3 Fig. 1(b)] |
| Modulator port use | input TE0 at left of B, reflected output R at left of A | [paper: p.3 Fig. 1(b)] |
| Modulator output to filter | modulator A port to filter stage B port of the same channel | [paper: p.3 Fig. 1(a)] |
| Fiber I/O | grating couplers ("low coupling efficiency of the grating couplers") | [paper: p.7]; also p.6 (reference straight waveguide with two grating couplers) |
| Electrical drive | GS pads, 67 GHz RF probe | [paper: p.8 Methods] |
| Modulator through port | waveguide continues past the electrodes to a grating coupler (one per channel) | [measured: picture, 4 routes ending at y 1077-1099 px] |
| Bus far end | waveguide continues past stage 4, bends down to a grating coupler | [measured: picture, route at x 3302 px] |

## Platform

| Item | Value | Locator / tag |
|---|---|---|
| Wafer | X-cut LNOI (NANOLN), 400 nm LN, 3 um buried oxide | [paper: p.4; p.5] |
| Waveguide | ridge, 200 nm etch depth (about 180 nm in 250 nm trenches), air up-cladding | [paper: p.4; p.5 Fig. 3(e)] |
| Sidewall | 30 deg from vertical | [paper: p.4] |
| Lithography | single EBL step for all waveguide patterns (so grating couplers share the 200 nm etch) | [paper: p.8 Methods] |
| Metal | Ti/Au 10/150 nm, liftoff | [paper: p.8 Methods] |
| Slab | 200 nm LN slab outside the ridges (400 nm film, 200 nm etch); no separate slab mask | [paper: p.4] film and etch; no slab mask inferred from the single EBL step [paper: p.8 Methods] |

## Mode (de)multiplexer (same design in filter stages and modulators)

| Item | Value | Locator / tag |
|---|---|---|
| wa1, wa2 (A input, output width) | 1, 2 um | [paper: p.4] [atlas: cmp_liu2023_mode_demux_dualcore] |
| wb1, wb2 (B input, output width) | 0.6, 0.2 um | [paper: p.4] |
| L01, L12, L23 | 50, 100, 50 um | [paper: p.4] |
| wg1, wg2, wg3 (gaps) | 2, 0.25, 1.25 um | [paper: p.4] |
| Gap positions | wg1 at the start of L01, wg2 at L01/L12, wg3 at the end of L23 | [paper: p.3 Fig. 1(c) drawing] |
| Width changes | A widens over L12 (outer edge), B narrows over L12; gap edge straight over L12 | [paper: p.3 Fig. 1(c) drawing] |
| B convergence over L01, separation over L23 | linear between the stated gaps | [assumed] the drawing shows a smooth curve without dimensions |
| B at the end of L23 | B separates from A over L23 and ends at the end of L23 | [paper: p.3 Fig. 1(b, c) drawing] |
| End of L23 on the picture | x 408.5 / 1205.5 / 2007.5 / 2811.5 px (bus row), 407.5 / 1205.5 / 2006.5 / 2810.5 px (modulator rows); layout uses the channel mean | [measured: L23 end, line darkness drop where B ends] |

## MWG of the WDM filter

| Item | Value | Locator / tag |
|---|---|---|
| Effective width W | 2 um | [paper: p.4] |
| Teeth | protrude outward from the W body on both sides | [paper: p.3 Fig. 1(c)]; [measured: p.6 Fig. 3(b, c) SEM] |
| Top / bottom tooth offset | half a period (0.47 period measured) | [measured: Fig. 3(c) SEM, FFT phase of the two tooth rows] |
| Duty cycle (tooth fraction) | 0.6 | [measured: Fig. 3(c) SEM, bright fraction 0.65 with edge bloom; range 0.55-0.65] |
| Apodization | delta_i = delta0 exp[-b (i - N/2)^2 / N^2], i = 1..N | [paper: p.4] |
| delta0, b, N | 640 nm, 10, 450 | [paper: p.4-5] [atlas: cmp_liu2023_wdm_mwg_4ch] |
| Periods, channels 1-4 | 427, 434, 441, 448 nm | [paper: p.5] |
| Central wavelengths (design) | 1531, 1551, 1571, 1591 nm | [paper: p.5] |
| MWG lengths N x period | 192.2, 195.3, 198.5, 201.6 um | [estimate: derived] |
| Position | drawn directly after the mode (de)multiplexer (no dimension) | [paper: p.3 Fig. 1(c)] |
| Start after the end of L23 | 24.5 px = 23.4 um (stages 1-4: 20.5, 31.0, 30.5, 16.0 px; 5 % residual band 8-41.5 px, zero excluded on all four), joined by a 2 um wide straight | [measured: apodization-envelope fit of the line darkness, bus row] |

## FP-cavity modulator

| Item | Value | Locator / tag |
|---|---|---|
| delta0 (reflector MWG) | 600 nm | [paper: p.5] |
| N (each reflector) | 180 | [paper: p.5] [atlas: cmp_liu2023_mwg_reflector_fp] |
| Lwg | 20 um | [paper: p.5] |
| Electrode separation d | 5 um | [paper: p.5] |
| Reflector period | same as the filter MWG period of the channel | [assumed] not stated (atlas row notes "per-channel grating periods of the reflectors are not stated"); the cavity must resonate in its channel band |
| Reflector width W | 2 um | [assumed] same as the filter MWG and the mode (de)multiplexer A output (wa2) |
| Reflector apodization | Gaussian, b = 10 | [assumed] Fig. 1(b) draws tapered tooth depths; b stated only for the filter |
| Reflector duty, tooth offset | 0.6, half period | [assumed] as the filter MWG |
| FP length 2 N period + Lwg | 173.7, 176.2, 178.8, 181.3 um | [estimate: derived] |
| Electrodes | two Ti/Au rectangles beside the cavity; chamfered inner corners drawn in Fig. 1(b) | [paper: p.3 Fig. 1(b)]; chamfers withheld (not resolved, not dimensioned) |
| Electrode boxes (outer edges) | x 428.0-593.7 / 1225.3-1393.5 / 2026.8-2195.9 / 2832.0-3001.8 px; y 592.8 (top) and 816.7 (bottom) px (channel means) | [measured: half-intensity gold edges, deskewed picture] |
| Electrode gap on the picture | 6.9 px (about 6.6 um) | [measured]; not used (the 5 um gap is near the optical resolution and holds the dark waveguide line); paper d used |
| FP start | 7.9 px = 7.5 um after the end of L23 (channels 1-4: 9.5, 6.5, 6.0, 9.5 px; 5 % residual band 2.5-14.5 px); Fig. 1(b) draws reflector 1 at the end of L23 | [measured: apodization-envelope fit of two N 180 reflectors inside the electrode gap] |
| FP against the electrodes | FP starts 11.4-12.5 um before the electrodes and ends 3.7-6.6 um past them; Fig. 1(b) draws the electrodes spanning reflector 1 start to reflector 2 end | [estimate: derived from the FP start and the assumed reflector period] |
| Mode (de)multiplexer to FP | 2 um wide straight, 7.5 um long | [paper: p.4 wa2] width; [measured] length (FP start) |
| FP output to through route | taper 2 -> 1 um, 10 um long | [assumed] gdsfactory taper default length; widths from W and the routing width |

## Routing and grating couplers (not stated in the paper)

| Item | Value | Locator / tag |
|---|---|---|
| Routing width | 1 um | [assumed] equal to wa1, the A input width the routes meet |
| Taper routing -> B input | 1 -> 0.6 um, 10 um | [assumed] gdsfactory taper default length |
| Bend radius | 92 um (circular) | [measured: circle fits of 14 bends, 93.3-98.7 px, mean 96.6 px; loop radius 96.2 px fixed by the row spacing] |
| Bus row (A centre between stages) | y 509.4 px | [measured: line centroid, deskewed] |
| Modulator row (A centre) | y 704.7 px | [measured: loop bottom and electrode gap centre] |
| B offset from A at the L01 start | 2.8 um (0.5 + 2 + 0.3) | [paper: p.4]; [measured: 3.2 px loop end offset] |
| Loop / input bend tangent x (channels 1-4) | 156.5, 953.8, 1752.9, 2559.8 px; a 40.0-42.8 um straight (last 10 um tapering into B) runs from here to the mode (de)multiplexer start (end of L23 minus 200 um) | [measured: tangent x of the loop and input bend circle fits] |
| Through bend centre x | 669.9, 1469.0, 2271.7, 3078.9 px | [measured: circle fits] |
| Bus end bend centre x | 3204.8 px | [measured: circle fit] |
| Output bend centre x | 154.2 px | [measured: circle fit] |
| Grating coupler type | straight (rectangular) grating at the end of a long linear taper | [measured: picture, 10 identical couplers]; the paper says only "grating couplers" |
| Grating region | 16.4 um wide x 20.4 um long (17.2 x 21.4 px half-maximum) | [measured: 10 couplers, spread 0.6 px] |
| Coupler taper length | 247 um (258 px, range 250-265 px) | [measured: width profile along 3 routes] |
| Grating period, fill | 0.75 um, 0.5 | [assumed] gdsfactory grating_coupler_rectangular defaults; not stated |
| Grating periods | 27 | [estimate: 26-28] 20.4 um grating region / 0.75 um period |
| Grating centres (x, y px) | out (60.7, 20.2); ch1-4 inputs (60.3, 1303.9), (856.8, 1304.2), (1657.4, 1304.3), (2463.0, 1304.8); through 1-4 (767.6, 1087.6), (1566.0, 1087.8), (2369.7, 1088.0), (3174.8, 1087.9); bus end (3302.0, 1305.0) | [measured: half-intensity box centres] |

## Other features on the picture

| Item | Value | Locator / tag |
|---|---|---|
| Small gold-coloured squares | 8, about 15 um, centres (443.5, 425), (934, 425), (2044.5, 425.5), (2535.5, 426), (443.5, 915), (934.5, 915.5), (2044.5, 916), (2535.5, 916.5) px | [measured: colour deviation boxes 17-18 px incl. blur]; gold inferred from the colour; a darker cross divides each into four bright quadrants (cross width not resolved); identity not stated; drawn as an outline, interior withheld |

## Stated counts and checks

- 4 modulators, 4 filter stages, 4 input channels, 1 output [paper: p.3 Fig. 1(a)].
- Footprint 0.3 x 2.8 mm2 [paper: p.1, p.2, p.8]: consistent with the leftmost loop (x 60 px) to the last electrode
  (x 3002 px) = 2.81 mm and bus row to electrode bottom (307 px) = 0.29 mm at 0.9556 um/px (extent interpretation
  [assumed]).
- FSR about 7 nm [paper: p.6] for cavity length; not used for geometry.

## Atlas rows (same paper)

`cmp_liu2023_mod_a` .. `_d` (modulators, channels 1-4), `cmp_liu2023_mode_demux_dualcore`,
`cmp_liu2023_mwg_reflector_fp`, `cmp_liu2023_wdm_mwg_4ch`; 109 metrics. Geometry rows used: electrode gap 5 um,
reflector N 180, filter N 450, period 427 nm (channel 1), width 2000 nm (the filter MWG W, entered on the modulator
rows). No companion paper used.

## Not stated by the paper

Grating coupler geometry, bend radius, routing width, electrode (pad) size and position, reflector period and
apodization, gap between the end of L23 and the MWG / FP (drawn adjacent), die size.
