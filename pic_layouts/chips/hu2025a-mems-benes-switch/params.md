# Parameter sheet: Hu et al. 2025, 64 x 64 silicon photonic MEMS Benes switch array

Source: Y. Hu, Y. Sun, Y. Lu, H. Li, L. Liu, Y. Shi, D. Dai, "Silicon photonic MEMS switches based on split waveguide
crossings", Nature Communications (2025), doi:10.1038/s41467-024-55528-9; arXiv 2305.17366 v3. Atlas source id
`lit:hu2025a`. Locators: page numbers of the arXiv v3 PDF (52 pages: main text p.1-25, supplement p.26-52).

Licenses as recorded: arXiv copy, arXiv non-exclusive distribution license 1.0
(http://arxiv.org/licenses/nonexclusive-distrib/1.0/); published article (Nature Communications, open access), Creative
Commons Attribution-NonCommercial-NoDerivatives (CC BY-NC-ND; version not in the record). Both from the publisher /
arXiv record, not printed in the arXiv text.

Tags: `[paper: p.N ...]`, `[atlas: component_id]`, `[measured: ...]` (on Fig. 4a, panel px, origin top left, unless
another figure is named), `[estimate: range]`, `[assumed: reason]`. Scale 7.25 um/px (config/scale.yaml). Full
per-value tags and px readings: config/scale.yaml, config/placement.yaml (anchors), config/cells.yaml (cell values).

## Die picture

| Item | Value | Locator / tag |
|---|---|---|
| Figure | Fig. 4a, optical micrograph of the 64 x 64 Benes switch array, with 10 mm and 5.3 mm dimension arrows and a 500 um scale bar | [paper: p.25 Fig. 4] |
| Embedded image | `img_p25_1.png`, 1489 x 1655 px (panels a-g); panel a cut at box (24, 33, 1464, 794) to `references/fig4a.png`, 1440 x 761 px (local copy, not committed) | [measured] |
| Vector graphics | none over the image (pdfscale found no lines) | [measured] |
| Rotation | 0 deg (top track y 50.61 px left, 50.25 px right: 0.015 deg, not corrected) | [measured] |
| Die outline | not in the panel; the gold surface continues beyond it on every side. The DIE layer draws the stated 10 mm x 5.3 mm footprint between the arrow end bars: x 41.97-1426.37 px, y 16.5-752.45 px | [paper: p.12] [measured] |
| Close-ups used | Fig. 4b switch cell (20 um bar, 0.2783 um/px); Fig. 4c connection shuffle (30 um bar, 0.644 um/px); Fig. 4d crossing (its 10 um bar reads 0.172 um/px, but the Fig. 4c lattice it is cut from gives 0.235 um/px: the bar reads 1.3-1.4x short, not used); Fig. S16b shuffle (300 um bar, 5.073 um/px); Fig. S18b output grating with the alignment loop (no bar; 0.27 um/px from its routing band read as the Fig. 4b band) | [paper: p.25 Fig. 4b-d; p.44 Fig. S16b; p.48 Fig. S18b] [measured] |
| Fig. 4d band widths | read about 10 % wide even at the lattice scale (core plus trenches 7.8 um, gold-free opening 13.2 um at 0.235 um/px); the Fig. 4b / 4c values are drawn (7.0 um band, 10.9 um opening) | [measured: Fig. 4b, 4c, 4d] |

## Scale

| Line | px | physical | implied um/px | Locator / tag |
|---|---|---|---|---|
| Fiber-array pitch, 64 coupler lines (strong) | 11.0304 (rms 0.10; right column 11.0298) | 80 um | 7.21-7.30 (7.253) | [paper: p.17 Methods, 66-channel fiber array spaced 80 um] [measured: least-squares pitch] |
| 10 mm arrow (medium) | 1384.4 | 10000 um | 7.19-7.26 (7.223) | [paper: p.12 footprint 10 mm x 5.3 mm] [measured: arrow end-bar centres] |
| 5.3 mm arrow (medium) | 735.95 | 5300 um | 7.13-7.27 (7.202) | [paper: p.12] [measured] |
| 500 um scale bar (check) | 68.56 | 500 um | 7.24-7.35 (7.293) | [paper: p.25 Fig. 4a] [measured: half-intensity bar ends] |
| Lattice layer pitch (check) | 4.8925 | 35.6 um | 7.20-7.36 (7.28) | [measured: FFT on Fig. 4a; 35.7 um on Fig. 4c, 35.67 um on Fig. S16b] |

Result: 7.25 um/px, range 7.20-7.30. The fiber-array line and both arrows agree within their errors; the scale bar
is consistent with the interval within its reading error and is not used as the primary line.

## Topology

| Item | Value | Locator / tag |
|---|---|---|
| Architecture | 64 x 64 Benes array, 11 stages of 32 2 x 2 switch cells (352), 10 connection shuffles | [paper: p.12; p.42 Fig. S16a] [atlas: cmp_lit_hu2025a_benes_64x64] |
| Crossings | 1824 varied-width MMI crossings | [paper: p.42] [atlas: cmp_lit_hu2025a_vw_mmi_crossing] |
| Ports | 64 inputs (left), 64 outputs (right), grating couplers | [paper: p.12] [measured: coupler columns on Fig. 4a] |
| Shuffle maps | shuffles 1-5: block unshuffles over blocks of 64, 32, 16, 8, 4 lines; shuffles 6-10 the inverse block shuffles over 4, 8, 16, 32, 64 | [paper: p.42 Fig. S16a] |
| Shuffle realisation | odd-even transposition lattice: crossing layers 31, 15, 7, 3, 1 (and mirrored); every line crosses on consecutive layers in one direction | [measured: lattice columns on Fig. 4a, Fig. 4c, Fig. S16b] |
| Crossings per path | 0-98 per input-output path in the all-OFF state; per-path counts of the drawn lattice equal Supplementary Table 2 Nc (and the bend counts N1, N2) for all 64 paths (sum 3648 = 2 x 1824); every build asserts it (blocks/table2.py, config/table2.yaml) | [paper: p.45-46 Table 2] |
| All-OFF routing | input i to output i (OFF = bar in every cell) | [paper: p.12, transmission T(i,i) in the all-OFF state] |

## Platform

| Item | Value | Locator / tag |
|---|---|---|
| Wafer | 220 nm SOI, 2 um BOX | [paper: p.16 Methods] |
| Device layer | one 220 nm silicon layer for the waveguides and the MEMS (shuttle, aligners, springs, anchors, combs, signal island): all drawn on WG, the etch layers beside them, never over them | [paper: p.16 Methods; p.22 Fig. 1c; p.25 Fig. 4b] |
| Unetched silicon in the openings | where the gold is open and nothing is etched, the 220 nm silicon is drawn on SI_UNETCHED (1/1) by the cell that owns the guide: each route, crossing and grating cell draws the band beside its trenches (1.95 um each side: the 4.85 um ground margin minus the 2.9 um trench), flat at its port planes like the trenches, so repeated cells share one definition; each switch cell draws its opening and the guide margin around its strips and MEMS (minus both etches minus WG). The band runs 0.04 um under the trench and 0.08 um under the gold (both drawn above it) and is smoothed within 20 nm, so it never leaves a gap; the switch cell's margin reaches 0.5 um further under the gold, past the field's smoothed outline. A drawing layer only, so WG stays the cores and MEMS the optical connectivity reads | [measured: Fig. 4b light silicon inside the opening; Fig. 4d light band between trench and gold] |
| Etches | 220 nm through etch (FULL_ETCH: MEMS, split crossing, strip guides near them, the isolation ring around each signal island), 150 nm partial etch (SHALLOW_ETCH: rib routing, crossings, gratings); every rib guide ends in a rib-to-strip slab taper over the mode converter | [paper: p.16; p.42 ridge waveguides between the switches] [measured: Fig. 4b] |
| Metal | Cr/Au 50/300 nm | [paper: p.16 Methods] |
| Lithography | EBL for the ridge and strip waveguides (manual process); photolithography for the metal | [paper: p.12; p.16] |
| Release | HF vapour | [paper: p.16] |

## Routing and connection shuffles

| Item | Value | Locator / tag |
|---|---|---|
| Waveguide width | 1.2 um in bends, crossings, short straights and fans; 3 um on shuffle straights of 170 um and longer (20 um tapers inside); 600 nm on one section per central fan (paths 23-42); every rib guide with 2.9 um partial-etch trenches each side (band 7.0 um) | [paper: p.42; p.45-46 Table 2 L1 / L2 / L3] [atlas: cmp_lit_hu2025a_routing_wg_w1200, cmp_lit_hu2025a_routing_wg_w3000, cmp_lit_hu2025a_routing_wg_w600] [estimate: Table 2 fit below] [measured: Fig. 4b band] [assumed: taper lengths] |
| Shuffle bends | Euler 45 deg, Rmin 20 um, Rmax infinite; p = 1 (full Euler) | [paper: p.42 Fig. S16d; p.47 S-bend 62.8 um = 2 Rmin (pi/4)(1 + p) needs p = 1] [atlas: cmp_lit_hu2025a_euler_sbend] |
| Layer pitch D | 35.41 um | [measured: least-squares fit of the ten stage-to-stage gaps as 2a + (n - 1)D; residuals within 1.4 um] |
| Stage to first layer a | 215.46 um | [measured: same fit; direct reading 217 um] |
| Track pitch P | 83.33 um | [measured: track / coupler pitch ratio 1.0416 x 80 um] |
| Crossing-to-crossing segment | 45 deg straight e = 2.99 um, Euler 45 deg, across-track straight f = 15.30 um, Euler 45 deg back, e | [estimate: derived from the fitted D 35.41 um and P 83.33 um (rows above), Rmin 20 um and p = 1 (p.42, p.47) and the crossing arm L 5.74 um (p.43): e = (D - 2 x 11.533) / sqrt(2) - L, f = P - 2 x 27.843 - sqrt(2) (L + e)] |
| Entry / exit | one Euler 45 deg bend from the track and a 45 deg straight (36.87 um) to the crossing arm, half a track pitch across | [estimate: derived from P 83.33 um, Rmin 20 um, p = 1 and L 5.74 um; the straight closes half a track pitch] |
| Track centre line | y 379.37 px (tracks), 378.92 px (couplers: first line 31.66 / 31.26 px left / right, rms 0.15 / 0.10); one common centre line, their mean | [measured: line-profile fits] |
| Stage columns | x 182.84, 388.99, 516.71, 605.52, 674.72, 734.18, 793.54, 862.79, 951.52, 1079.38, 1285.17 px; drawn at 1325.6 ... 9317.4 um from the fitted gaps, symmetric about 734.0 px; the build asserts each drawn column within 0.3 px of its centroid | [measured: column centroids of the 32 cells per stage] |

## Varied-width MMI crossing

| Item | Value | Locator / tag |
|---|---|---|
| Arm length L | 5.74 um (drawn 5.7403 so ports sit on the 1 nm grid) | [paper: p.43] [atlas: cmp_lit_hu2025a_vw_mmi_crossing] |
| Widths w1..w13 | 1.200, 1.521, 1.772, 1.792, 1.704, 1.711, 1.642, 1.779, 1.744, 1.871, 2.078, 2.075, 0.700 um, cubic-spline edges | [paper: p.43 Fig. S16g] |
| Orientation | arms at 45/135/225/315 deg: the two guides cross at 90 deg, each at 45 deg to the tracks | [paper: p.25 Fig. 4c; p.44 Fig. S16c, S16f] |
| Crossing etch | 150 nm partial-etch trench 2.9 um each side of the crossing core (as the rib routing), bounded by the four port planes; the abutting route cells continue core and trench from there, so the core runs unbroken through every crossing | [paper: p.42 ridge routing; p.25 Fig. 4c-d; p.44 Fig. S16c] [measured: Fig. 4b trench width] |

## Switch cell (SWX MEMS switch)

| Item | Value | Locator / tag |
|---|---|---|
| SWX MMI | multimode 2.68 x 19.54 um, 6 um tapers to 0.4 um, at 45 deg | [paper: p.8; p.29 Fig. S1a] [atlas: cmp_lit_hu2025a_mmi_crossing_unsplit_design] |
| Split facet teeth | triangular, period 290 nm, depth 300 nm, complementary on the two halves; drawn along the whole facet to the crossing outline at both ends | [paper: p.8; p.22 Fig. 1d] [assumed: complementary, "matched well" p.8] [assumed: teeth to both ends. Fig. 3b (p.24) shows each half ending in a flat facet at mid tooth depth past the last tooth, at least 0.81 um long (x 678-870 px at 4.23 nm/px) and running out of the frame, so the flat run's length is not fixed and it is not drawn] |
| OFF-state gap | 900 nm (drawn state) | [paper: p.9; p.31] [atlas: cmp_lit_hu2025a_swx_switch_2x2] |
| SWX position | facet (crossing centre) 1.25 um below the cell origin, which is the Fig. 4b reading frame of the springs, trench ring and combs | [measured: Fig. 4b, gap between the halves at 910-913 px, frame origin 907 px] |
| Mechanical stoppers | withheld, not drawn: the paper places a small bump at both sides (ends) of the movable facet, 15 nm above the tooth tips (the ON-state gap); Fig. 3b shows it as the flat facet end past the last tooth, running out of the SEM frame, so its length along the facet is not fixed, and the 15 nm step is below Fig. 4b's 0.28 um/px | [paper: p.8; p.9-10 15 nm; p.22 Fig. 1d; p.24 Fig. 3b] [measured: Fig. 3b] |
| Strip width | 0.4 um | [paper: p.29 Fig. S1a; p.34] |
| Spring waveguide | 45 deg arc R1 5 um, two 180 deg arcs R2 3 um with L 15 um between | [paper: p.34 Fig. S6a] |
| Upper arms | 45 deg arc R1 to horizontal | [assumed: R1 not stated for the stationary arms] |
| Spring-guide rows | rows at y -16.15 / -22.15 / -28.15 um (cores read at -16.14 / -22.26 / -28.39 um), outer bend x 25.9 um | [measured: Fig. 4b core peaks] [paper: p.34, rows 2 R2 apart] |
| Mode converter (rib-to-strip transition) | x 26.7-35.9 um: core 0.4 -> 1.2 um linear; the partial-etch slab tapers from the 7.0 um rib band at x 35.9 um to the strip at x 26.7 um, with the through-etch trench outside it (the wedge of Fig. 4b) | [measured: Fig. 4b] [assumed: linear core and slab tapers] |
| Upper / lower track | +22.63 um / -60.70 um from the cell origin | [measured: Fig. 4a / 4b] |
| Lower ridge guide | straight, 90 deg Euler down from the converter row y -28.15 um (Rmin 10.2 um), vertical at x 57.4 um (y -42.6 to -48.1 um), 90 deg Euler back (Rmin 8.9 um), 7.5 um straight to the port at x 77.5 um | [measured: Fig. 4b vertical band] [estimate: port x from the Table 2 80.0 um entry straights] [assumed: p 0.5] |
| Cell guide pieces | arms, springs and ridge guides are their own route cells (wg_swx_*), checked for tangent breaks with floors R1 5 um, R2 3 um, 8.5 um | [paper: p.34 Fig. S6a] |
| Shuttle | 6 um wide, perforated (5.8 um cells, 0.6 um truss), y -2.4 to -81 um | [paper: p.35] [measured: Fig. 4b; lower end on the x 0 profile at -80.7..-81.0 um, just past the lowest spring beam, inside the panel] [assumed: truss width] |
| Aligners | Lb 7 um, wb 0.1 um, truss 1 um; beams 1.25 um from the facet into each half (window 7.5 um tall) | [paper: p.35] [measured: Fig. 4b window] [assumed: beam root] |
| Folded springs | Lb1 30 um, Lb2 22 um, wb 0.2 um, gap 1.5 um, truss 1 um; per side a parallel-guided pair of Lb1 beams from the shuttle to the truss and an outer pair of Lb2 beams back to the anchors (four beams per spring, pitch 1.7 um); springs at y -39.1 and -79.9 um | [paper: p.6; p.35 Fig. S7a] [measured: Fig. 4b, beams at pitch 1.75 um, truss 29.5 um from the shuttle edge] |
| Anchors | per spring side two blocks x 5.0-12.0 um (from the shuttle trench to the Lb2 beam ends), 5.8 um tall, above and below the beams; at the upper spring they run into the unreleased silicon (no trench on their outer sides); at the lower spring they stand in the comb cavity, the lower ones ending at y -88.35 um with 2 um of through etch below them (see Signal island) | [measured: Fig. 4b at 2x: blocks 5.1-11.0 um, 5.7-5.9 um tall; lower-anchor bottom at -88.35 um, one dark pixel above the panel edge] |
| Combs | 40 units; finger 3.2 x 0.5 um, gap 0.3 um, overlap 0.2 um; movable handle 3 um at y -67.8 um; stationary handles 6 um | [paper: p.9-10; p.36-37] [measured: handle y on Fig. 4b] |
| Comb rows | innermost finger (stationary) centred 5.3 um from the trunk, its movable partner at 6.1 um (1.6 um unit), at the slot edge | [measured: Fig. 4b at 0.2783 um/px] |
| Handle release holes | 16 square holes per side along the movable comb handle, 1.0 um, pitch 2.02 um, first at 5.3 um from the trunk; through etch; no other shuttle bar shows holes | [measured: Fig. 4b] |
| Signal island | silicon box x +-49.15 um from y -49.5 um down past the pad, minus the comb cavity (x +-40.1 um, down to y -90.35 um) and the shuttle slot (x +-5.15 um: 2.2 um of through etch each side of the 6 um shuttle); stationary fingers on its strip; the only silicon not grounded: no grounded piece touches it (asserted by the cell build and by localchecks.py on the GDS; the SI_FIELD conductor model shows a contact as a sig / gnd short) | [paper: p.8] [measured: Fig. 4b] [assumed: cavity bottom -90.35 um = the lower-anchor bottom (-88.35 um, Fig. 4b) minus one 2 um through-etch trench. Below the panel edge (-88.8 um) no close-up shows the cavity; drawn only so that the grounded anchors stay clear of the island] |
| Trench ring | 1.8 um isolation trench (through etch, FULL_ETCH) around the island, x +-49.15 to +-50.95 um, top y -48.1 to -49.5 um, 1.5 um below the pad | [measured: Fig. 4b] [assumed: the sides below -88.8 um and the lower side, 1.5 um below the pad as the top side's gold-to-ring spacing. No close-up shows them and the 1.8 um ring is under a pixel of Fig. 4a (7.25 um/px); drawn because the ring must close to isolate the island] |
| Signal gold | island strip y -57.4 to -51.5 um from x +-6.9 um outward, arms x +-40.4 to +-46.9 um down both sides of the cavity to the pad | [measured: Fig. 4b] |
| Signal pad | x -47.5 to 47.5 um, y -132 to -90.35 um (top at the cavity bottom, 0.1 um below the reading of 89 um under the SWX centre at y -1.25 um), Cr/Au; no passivation is stated, so the pad is open to the probe (one probe-contact box covers the whole die); terminal e1 | [measured: Fig. 4a] [paper: p.12-13 probes] |
| Ground terminal | port e2 on the ground field at x 105 um, y -111 um (mirrored to the west in stage 11, whose east side is the fan-out), no geometry of its own: nothing is drawn there on Fig. 4a / 4b | [paper: p.8; p.22 Fig. 1c ground and signal pads] [assumed: position not stated] |
| Cell opening | gold-free area: released structures and strip guides grown by 1.8 um (gaps under 12 um closed), plus the trench ring with the island, plus every through-etch shape of the cell (the converter blade tips reach past the grown outline; the gold stops at the etch edge) | [measured: Fig. 4b margin 1.6-2 um] [assumed: closing] |
| Cell silicon as a conductor | the field's SI_FIELD covers the die box minus each cell's trench-ring box (it overlaps the cells' grounded silicon and joins it; the through-etched trenches inside the openings are not cut out of it, since only the island's isolation matters to the nets); SI_FIELD inside the opening: the opening minus the through etch and the movable comb fingers, kept where it reaches the opening edge (grounded, joined to the field silicon; the shuttle through the upper anchors) or is the signal island; silicon pieces enclosed by the through etch (inside the spring-guide loops) carry no terminal and are left out. The movable fingers are left out because their 0.3 um actuator gap to the stationary fingers is below the 1.2 um metal spacing rule, which is a gold rule | [paper: p.8; p.36 gap 300 nm] [assumed: the conductor model] |

## Input / output couplers and fans

| Item | Value | Locator / tag |
|---|---|---|
| Coupler type | grating couplers at all ports; focusing (curved-tooth) gratings on Fig. S18b | [paper: p.12; p.48 Fig. S18b] [atlas: cmp_lit_hu2025a_gc_array_chip] |
| Drawn grating | gdsfactory `grating_coupler_elliptical_trenches`, fiber angle 8 deg, 1.55 um, 1.2 um feed; first line after 18 periods, 25 periods at 0.594 um: 26 shallow-etched lines (gdsfactory draws n_periods + 1) bounding 25 teeth, 14.85 um from the first line to the last (set through the tooth index 2.81), sector 40 deg, taper 10.8 um (28.85 um of silicon in all); 2.9 um rib trenches along the taper and around the sector, as beside the routing | [paper: p.17 8 deg; p.12 1550 nm] [estimate: Fig. S18b at 0.27 um/px: the lines span 55 px = 14.9 um and repeat every 2.20 px (FFT peak 0.454 cycles/px over rows 150-180), 25.0 periods; the alias 1.83 px (0.49 um) would need a tooth index above silicon's, and the lines (2.2 px apart) are too fine to count one by one] [assumed: line / tooth split is the gdsfactory default; shallow etch for the lines] |
| Coupler pitch | 80 um, columns at x 44.0 px (left) and 1424.0 px (right, mirrored about the stage centre) | [paper: p.17] [measured] |
| Fans | coupler row to track row with one jog per channel at x = centre -/+ (c - m abs(k - 31.5)), left c 169.5 / m 0.51, right c 1298.1 / m 0.49 px | [measured: darkest column, residual <= 0.6 px] |
| Fan bends | Euler p 0.5, Rmin 20 um; a single S-bend when the rise is within 56.65 um, else two 90 deg bends and a vertical straight; on Fig. 4a some central lines rise gradually over 90-110 um before the first stage (1 px or less), drawn as the one short S-bend | [assumed: p 0.5 gdsfactory default; Rmin as the shuffles] |
| 600 nm fan sections | fans of paths 23-42: one 600 nm section of 160.0 + rise um (rise = abs(k - 32.5) x 3.333 um) around the S-bend, 10 um tapers outside it | [estimate: Table 2 L1 fit] [assumed: position and tapers] |
| Alignment loop | at channels 0 and 65 (one pitch beyond ports 1 and 64) an outer coupler feeds a 14.5 um hairpin and a loop line that runs along the column outboard of the 64 gratings to the other end; measured line x 42.44 / 1424.65 px, drawn 6.5 um (core centre) outboard of the far end of the drawn grating silicon, at least at the measured x: drawn at 41.68 / 1426.32 px, 0.76 / 1.67 px outboard of the measured line (the drawn grating is the limit); the grating and loop trenches merge into one band, as on Fig. S18b; core 2.4 um with 10 um tapers from 1.2 um, rib trenches as the routing | [paper: p.17 66-channel fiber array; p.48 Fig. S18b] [measured: Fig. 4a line and hairpins] [estimate: width 2.2-2.8 um and grating gap on Fig. S18b at 0.27 um/px] [assumed: tapers] |

## Electrical

| Item | Value | Locator / tag |
|---|---|---|
| Drive | voltage on the stationary comb of each cell, one signal pad per cell, contacted by probes | [paper: p.8; p.12 pair of electrical probes; p.22 Fig. 1c] |
| Nets | 352 signal nets, one per switch cell, and one ground net | [paper: p.12 352 cells; p.8] |
| Ground field | Cr/Au over the whole picture panel (the gold reaches every panel edge) minus a band 4.85 um each side of every guide core (10.9 um gold-to-gold at 1.2 um core, Fig. 4b), the grating and loop openings, and each cell opening; on the silicon device layer, which joins the gold pieces into one ground (p.8: all silicon except the stationary comb grounded); drawn in tiles under 4000 points | [paper: p.8; p.16 Cr/Au 50/300 nm; p.25 Fig. 4a, d] [measured: Fig. 4b opening; Fig. 4a panel edges] [assumed: 20 nm outline smoothing] |
| Global routing | none visible at 7.25 um/px; not drawn | [measured] |

## Atlas rows (`lit:hu2025a`)

15 components, 98 metrics. Used here: cmp_lit_hu2025a_benes_64x64 (64 x 64, footprint 53 mm2), cmp_lit_hu2025a_swx_switch_2x2
(SWX 2.68 x 19.54 um, gap 900 nm), cmp_lit_hu2025a_mmi_crossing_unsplit_design, cmp_lit_hu2025a_vw_mmi_crossing
(L 5.74 um), cmp_lit_hu2025a_euler_sbend (1.2 um, Rmin 20 um, 62.8 um), cmp_lit_hu2025a_routing_wg_w1200,
cmp_lit_hu2025a_gc_array_chip. Not drawn (test structures, variants or not located): cmp_lit_hu2025a_circular_bend_90,
cmp_lit_hu2025a_gc_switch_chip, cmp_lit_hu2025a_mode_converter_pair, cmp_lit_hu2025a_routing_wg_w3000,
cmp_lit_hu2025a_routing_wg_w600, cmp_lit_hu2025a_swx_flat_facet_test, cmp_lit_hu2025a_swx_switch_gap500,
cmp_lit_hu2025a_swx_switch_swt200_design.

## Not stated by the paper

- Grating-coupler design (period, fill, focusing geometry, taper length).
- Ridge slab width of the routing; mode-converter slab outline.
- Bend shape of the fans and of the lower ridge guide in the switch cell.
- Pad size and passivation; where the ground probe lands; the opening widths around gratings and cells (read on Fig. 4b, 4d).
- Where the 3 um and 600 nm sections of Table 2 run, and their taper lengths (fitted below).
- The die outline beyond the 10 mm x 5.3 mm footprint.

## Supplementary Table 2 fit (lengths per path)

Reading of Table 2 (p.45-46): L1 600 nm, L2 1.2 um, L3 3 um routing per input-output path; paths 1 and 64 have
L2 = 0 and L3 = 6428 um, so long straights are 3 um and bends / crossings / short pieces 1.2 um. Rule drawn: a shuffle
straight (through piece, first straight of an entry piece, last straight of an exit piece) of 170 um or more is 3 um,
shorter ones 1.2 um (drawn lengths fall at 80-150.8 um or at 186.2 um and longer, nothing between); lattice segments,
entry / exit bends and fans are not counted. Residuals (drawn - Table 2, all 64 paths; the build prints and asserts
them):

| Quantity | Paths | Mean | RMS | Range |
|---|---|---|---|---|
| N1, N2, Nc | 64 | equal | | |
| L1 (600 nm) | 20 (23-42) | -0.0 um | 0.3 um | -0.4 to +0.3 um |
| L2 (1.2 um straights) | 64 | +0.9 um | 1.1 um | -0.1 to +2.0 um |
| L3 (3 um straights) | 44 | +11.4 um | 14.6 um | -6.9 to +25.5 um |
| L3 | 20 (23-42) | -1183.5 um | | -1189.9 to -1178.8 um |

Not fixed: paths 23-42 list about 1182 um more 3 um guide than the drawn rule gives; where it runs (fans, couplers, or
a different fan route of the central paths) is not resolved. The 600 nm section position inside each fan is assumed
(around the S-bend).
