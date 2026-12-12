# Parameter sheet: Kerr comb-driven 32-channel DWDM receiver (Rizzo et al., Nature Photonics 2023)

Source: A. Rizzo et al., "Massively scalable Kerr comb-driven silicon photonic link", Nature Photonics 17, 781-790
(2023), doi 10.1038/s41566-023-01244-7, CC BY 4.0. Atlas source `lit:rizzo2023`. Picture: Fig. 6a (p.8), full-die
microscope image of the receiver after wire bonding, 1904 x 644 px embedded image, with three insets (filter and
photodiode, analogue-monitor photodiode, de-interleaver). Platform: AIM Photonics 300-mm MPW, 220 nm Si on 2 um buried oxide,
Si3N4 layers for edge couplers and escalators (p.11).

Tags: `[paper: p.N ...]` (stated in the paper), `[atlas]` (atlas component rows), `[measured: ...]` (on the Fig. 6a
die picture in image px, or on an inset where named), `[estimate: range]`, `[assumed: reason]`. Each value below is
also in `config/*.yaml` or `netlist_gen.py` with its tag; this sheet is the overview.

## Stated by the paper

| Item | Value | Tag |
|---|---|---|
| Die | 3.1 mm x 1.1 mm receiver chip | [paper: p.4; arrows in Fig. 6a p.8] |
| Channels | 32 wavelength channels; two de-interleaver stages split the comb into four groups; four banks of eight cascaded microring filters with Ge photodiodes at the drop ports | [paper: p.4] |
| De-interleavers | asymmetric ring-assisted MZIs (RMZIs) | [paper: p.4] |
| RMZI heaters | a thermo-optic phase shifter in both the ring and the bottom arm; 25 mW on the bottom arm gives FSR/2 | [paper: p.12] |
| RMZI drawing | each receiver RMZI: an MZI with a racetrack ring and its heater on one arm and a heater on the other arm | [paper: p.5 Fig. 3a] |
| Monitor splitter | "Three-port 3 dB splitter": a rectangle with one waveguide in and two out (transmitter die, same platform) | [paper: p.5 Fig. 3d] |
| First-stage tap | 10 % power tap in the bottom arm looped back to an output edge coupler | [paper: p.12] |
| Bus taps | power taps at the end of each bus for alignment | [paper: p.12] |
| Optical I/O | one fibre in, seven ancillary optical I/O ports for alignment; eight-channel SMF array at 127 um pitch | [paper: p.4, p.12] |
| d.c. I/O | 50 d.c. wirebonds around the periphery at 100 um pitch | [paper: p.4] |
| RF I/O | high-speed pads to the photodiodes left exposed for multi-contact wedge probes | [paper: p.5, p.12] |
| Photodiodes | waveguide-integrated Ge-on-Si, reverse biased | [paper: p.11] |
| Waveguide | single-mode Si strip, 480 nm nominal width, 220 nm Si | [paper: p.11] [atlas: cmp_lit_rizzo2023_aim_si_strip_wg] |
| Labels on Fig. 6a | edge-coupler array, d.c. wirebonds, analogue-monitor photodiode, bus monitor photodiodes, cascaded add-drop filter/photodiode banks, add-drop resonant filter and photodiode, two-stage de-interleaver | [paper: p.8] |
| Monitor label | the dashed arrow of the "Analogue-monitor photodiode" inset starts at the bank-D bus-end monitor (image px 1710.7, 514.1); the inset's content matches the coupler-2 monitor instead (below); the label-to-device link of the figure is contradictory | [paper: p.8 Fig. 6a vector drawing] |

Atlas rows for this paper (`data/components/components.csv`): `cmp_lit_rizzo2023_aim_si_strip_wg`,
`cmp_lit_rizzo2023_rmzi_deinterleaver`, `cmp_lit_rizzo2023_rmzi_heater`, `cmp_lit_rizzo2023_aim_edge_coupler_bare`,
`cmp_lit_rizzo2023_aim_edge_coupler_packaged`, `cmp_lit_rizzo2023_microdisk_resonator`,
`cmp_lit_rizzo2023_microdisk_heater` (transmitter), `cmp_lit_rizzo2023_sin_comb`, `cmp_lit_rizzo2023_sin_edge_coupler`
(comb chip). None gives a receiver filter radius, gap or photodiode size.

Not stated: filter radius and gaps, coupler and RMZI dimensions, heater and photodiode geometry, metal stack, pad
size, trace width, fill rules.

## Picture and scale

| Item | Value | Tag |
|---|---|---|
| Frame | whole image is the die box (cropped inside the die field; no die edge on the picture), y down, x_um = x_px * s, y_um = (644 - y_px) * s | [measured] |
| Scale s | 1.594 um/px, range 1.590-1.598 | [estimate] intersection of two strong lines |
| d.c. pad pitch | bottom row 62.758 px over 24 intervals (1.5920-1.5948 um/px), top row 62.779 px (1.5916-1.5942) | [measured: pad centroids] against [paper: p.4 100 um] |
| Edge-coupler pitch | 79.64 px over 7 intervals (1.5933-1.5961 um/px) | [measured: band centres] against [paper: p.4 127 um] |
| Die arrows | 3.1 mm over 1906.1 px, 1.1 mm over 646.8 px (1.60-1.78 um/px) | consistency only: the arrows span the cropped picture |
| Built die | 3035 x 1027 um (whole image at 1.594 um/px) | [measured] |
| Inset scale bars | the two printed bars (10 um, 20 um) disagree with the die by 1.44-1.53x (features seen on both, fill pitch); inset sizes use die-calibrated inset scales: filter inset about 0.159 um/px, de-interleaver inset 0.892 um/px, monitor inset about 0.30 um/px | [measured] |

## Placement (image px; full lists in config/placement.yaml)

| Item | Value | Tag |
|---|---|---|
| Edge couplers | 8 bands, y 45.0 / 125.0 / 204.5 / 284.0 / 363.5 / 443.5 / 522.5 / 602.5 px; feature at x 243-247 px read as the Si3N4-to-Si escalator | [measured: profile fits] |
| Couplers in use | 5 = comb input to stage 1; 4 and 6 = stage-1 taps; 3 and 7 = stage-2 taps; 2 = coupler-2 monitor; 1 and 8 = loopback around the die | [measured: traced lines] |
| Loopback | right vertical at x 1860.5 px (band x 1856-1865, dark core 1860-1861 on column profiles at y 100-560), corner radius 19 px | [measured] |
| Stage 1 RMZI | couplers x 254.7 / 345.9 on y 363.9; loop below, outer x 235.1-361, hook run y 391.0, far run y 422.1; heater x 284.4-315.2 | [measured: die picture (waveguide band centres; the earlier inset mapping gave 394.7 and 426) and inset] |
| Stage 2a / 2b | couplers x 441 / 502.6 on y 345 / 379.6; loops above / below, outer x 428-516, far run y 312 / 410.5; heaters x 453.6-484.4 (comb centre 469.0-469.2) | [measured: die picture 6x crops; comb edges on red-channel profiles] |
| Tap couplers | X couplers at (384, 361.1), (384, 384), (550, 327), (550, 348), (550, 376.7), (550, 396.3) | [measured: X-shaped crossings] |
| Stage-1 taps | the paper places one 10 % tap in the bottom arm of stage 1 (p.12); the picture shows two X taps after the stage-1 output coupler (x 384 px) feeding couplers 4 and 6; drawn as seen | [measured] against [paper: p.12] |
| Bank buses | y 143 / 269 / 394 / 520 px (A-D); filter columns at x 709.5 + 125.5 k (8 columns), ring centre 70.5 px left of its pad column | [measured: the triangular lead tips sit 48.6 px left of the pad column (bank C column 4) and 34.07 um right of the ring centre on the ring inset] |
| Ring inset | the inset shows filter C1: normalized correlation of the inset (scaled to the die) against all 32 filter positions, best of +-3 px: C1 0.863 at (0, 0), C5 0.821, other bank-C filters 0.69-0.71, D4 0.54, every mirrored placement below 0.2; the large squares around C1 match square for square. The Fig. 6a dashed arrow ends at D4 (image px 1011.6-1024.1, 502.9-515.4): a conflict in the figure, noted. The filter cell is drawn at all 32 positions | [measured] [paper: p.8 Fig. 6a vector drawing] |
| Monitor inset | the inset shows the coupler-2 monitor in its native orientation: normalized correlation 0.864 at (1, 1) px; bus monitors 0.59-0.78 (best mirrored 0.78, bank D 0.75 / 0.74) | [measured] |
| Ring down-lead | the lower lead's vertical trace sits 16.9 um left of the ring centre on the die (bank C and D) and 14.7 um on the ring inset; the die value is kept | [measured: die column profiles; ring inset] |
| RF pad rows | A 98.8 / 165.6, B 224.2 / 290.9, C 350 / 417.3, D 476 / 541.6 px | [measured: pad centroids] |
| Bus monitors | input splitter body x 1673-1682 px on each bus end, arm splitters x 1727-1733 px, photodiode bar x 1767.5-1773 px with its contacts toward the bottom pad rows: all four (banks A-D) are mirrored top to bottom against the monitor inset (which shows the coupler-2 monitor, contacts up) | [measured: 6x crops, banks A, C, D; B by the same column] |
| Coupler-2 monitor | input splitter body x 260.8-268.3 px on the coupler-2 line (y 125.5), arm splitters x 313-318 px, bar x 355-360 px, contacts toward the top pad row: the device the monitor inset shows | [measured: 6x crops; inset correlation above] |
| d.c. pads | rows at y 30.1 and 610.0 px, 25 per row, centroids listed in placement.yaml | [measured] |
| Common heater return | spine x 573.5 px from top pad 5 to bottom pad 5, middle line y 322.2 px, verticals per column 2-8 | [measured: traced on 3-3.6x metal-mask crops] |
| Fill, large squares | 11440 lavender squares measured, each at its centroid (the squares are not on one grid: phase moves by up to half a pitch between regions); 11424 drawn: 16 that come within 1.0 um of a waveguide are dropped whole, as a fill generator would (never clipped) | [measured: fill_scan.py]; margin [assumed] |
| Fill, fine classes | two regular grids (pink metal squares, small dark squares) outside the waveguide, metal, large-square and logo windows; phase fitted on the insets inside two zones (filter C1, coupler-2 monitor), elsewhere anchored at the picture origin | [measured: insets] / [estimate: phase not resolved on the die, 1.8 die px per period] |
| Logo windows | fill-free rectangles around the Lightwave logo (x 283-457, y 168-193.3 px) and the Columbia logo (x 238-395, y 299.5-347 px): no fine fill and no large squares inside; the DARPA logo has none (large squares continue under its globe) | [measured: half-intensity edges of the blue channel] |
| Logos | text boxes for the Lightwave Research Laboratory, DARPA and Columbia University logos; the DARPA letters drawn as outlines (clear letters with pink edges on the picture), outline 1.6 | [measured: boxes]; outline width [estimate: about one die px] |

## Pad allocation (traced on the picture)

Top row 1-25 left to right: 1-2 coupler-2 monitor photodiode, 3-4 stage-2a heater, 5 common heater return, 6-21 bank A
(even) and bank B (odd) filter heaters, 22-23 bank A monitor, 24-25 bank B monitor. Bottom row: 1-2 stage-1 heater,
3-4 stage-2b heater, 5 common return, 6-21 bank D (even) and bank C (odd), 22-23 bank D monitor, 24-25 bank C
monitor. 50 = 32 filter heaters + 2 returns + 6 RMZI heater pads + 2 coupler-2 monitor + 8 bus-monitor pads.
d.c. net names: `heater_<bank><k>`, `heater_gnd`, `s1_heater_1/2` (and 2a, 2b), `monitor_bank<X>_1/2`,
`monitor_coupler2_1/2`.
[measured: traces followed pad to device on 3-3.6x metal-mask crops]

## Unit cells (um; config/cells.yaml)

| Cell | Value | Tag |
|---|---|---|
| Waveguide | width 0.48 | [paper: p.11] |
| Minimum bend radius | 5.0 | [assumed: not stated; Euler p = 0.5 on every corner] |
| Add-drop filter | add-drop microring (p.4, p.11): annulus r 2.54-3.18 (grey-green ring, 16 and 20 inset px); internal heater as a disc r 2.5 inside it, rendered dark as the ring interior images | [measured: ring inset at 0.159 um/px, die-calibrated; interior dark out to r 2.23-2.54]; heater doping extent [assumed: not resolved] |
| Filter gaps | 0.25 | [assumed: not resolved] |
| Bus and drop | through bus 4.48 below the ring centre passing under the ring, drop line 5.29 above it; both bend toward the ring over 5.0 either side of the centre; the drop line arcs over the top of the ring and ends 6.87 east of the centre, narrowing to a tip | [measured: ring inset]; tip taper 1.5 x 0.1 [assumed: termination] |
| Heater leads (M3) | two parallel leads from the west, each stepping narrower twice; upper lead (2.39 / 0.96 / 0.67 wide) ends as a finger with a short cross bar at the ring centre; lower lead (1.91 / 0.95 / 0.64 wide) forms a U opening west around the finger; the lower lead turns down into the vertical trace | [measured: ring inset, metal edges at half intensity] |
| Heater contacts | two via dots on the finger's cross bar, two beside the U's right side, 0.3 square | [measured: ring inset, dark dots about 2 inset px]; M2 tabs and one VIA2 per contact [assumed: stack not resolved] |
| Drop path | U-turn side 20.7 left of the ring centre, top run 20.3 above; corners at the 5 um minimum radius | [measured: ring inset]; corner radius [assumed: they image at about 2.5-4] |
| Photodiode | Ge body x 23.56-33.42, y 5.06-17.46 relative to the ring centre (9.9 x 12.4; it ends at the outer edge of contact b, no light Ge right of it), two lighter vertical regions; the drop line bends down (radius 5) and enters the body top at x 24.06 | [measured: ring inset]; entry radius [assumed] |
| Photodiode contacts | contact a: top strip (y 14.60-17.46, from x 27.06) joined to a vertical finger x 27.06-28.33 between the two regions, fed from the upper triangle; contact b: finger x 32.62-33.42 along the right edge, fed from the lower triangle at its foot; on the top strip a pink metal square inside a dark frame (outer 32.20-33.53 x 15.79-17.40, frame 0.27), the frame drawn as an opening | [measured: ring inset]; 0.5 gap between the strip and finger b [assumed: imaged gap 1-2 inset px] |
| RF pads | 60 x 60, triangular lead to the photodiode; the upper triangle meets contact a at y 15.5 (tip 1.75 wide), the lower triangle meets contact b at y 5.61 (tip 1.1 wide) | [measured: 37-39 px; tips on the ring inset] |
| Triangle openings | 1.0 square openings (axis-aligned) on a square lattice rotated 26.6 deg (atan 1/2), pitch 2.67 (vectors (1.208, -2.385) and (2.417, 1.208)), the same, not mirrored, in both triangles; phase per triangle from one measured opening each; opening edges at least 2.0 from the triangle edge; drawn on their own layer | [measured: ring inset, lattice fitted on 7 + 8 openings (residual 0.2 inset px); sites within 1.9 um of the edge empty, from 2.1 um open] |
| Pad dot array | every d.c. and RF pad opening shows dark dots on a square lattice rotated 45 deg, pitch 6.33 (vectors (4.478, -4.478), (4.478, 4.478)), dots 3.2 square, phase locked to the pad centre (one dot at (3.64, 0.46) on d.c. pads, (3.14, 1.20) on RF pads); dots kept inside the opening; own layer, nature not identified | [measured: 2D lock-in over the 50 d.c. pads, reciprocal vectors (0.178, +-0.178) cycles/px, phase coherence 0.87-0.88; same frequency on the 64 RF pads, coherence 0.49-0.72 against row and column means; dot size from the dark half-level area (25 % of the cell), shape assumed]; caveat: a finer lattice aliasing onto this frequency at 1.594 um/px is not excluded; the triangle-opening lattice is (its aliases fall at other frequencies) |
| d.c. pads | 60 x 60 | [measured: 37-38 px] |
| d.c. traces | width 1.8 | [measured: about 1 px on the die; 1.9-2.2 um on the filter inset] |
| RMZI couplers | point couplers, gap 0.25, length 2 | [assumed: not stated or resolved] |
| Tap couplers | X couplers, leg pitch 9.0 | [measured: 5.6-7.3 px]; gap and length [assumed] |
| RMZI bottom-arm heater | comb: centre bar 49 x 3.0 with 10 fingers 1.8 wide and 10.7 tall crossing it at 5.0 pitch; the two leads (1.8 wide) continue fingers 5 and 6; drawn on its own heater layer (it images in the metal's pink); widened waveguide under the comb (the grey-green lens) 94 long with its tapers | [measured: de-interleaver inset at 0.89 um/px: bar x 115-168 / 421-475 px, finger pitch 5.55-5.72 px, fingers 12 px tall, bar 3.0-4.2 px half-maximum, lens 82-101 um]; heater material, finger-to-lead assignment, one VIA1 + VIA2 per lead, widened width and the 60 + 2 x 17 body / taper split [assumed] |
| Three-port 3 dB splitter | body 10.5 x 3.0; the two outputs run side by side 1.6 apart for 18.7 from the body end before they diverge | [measured: monitor inset at 0.302 um/px, body inset x 153-188 px, outputs to inset x 250 / 520]; input taper 10 x 1.0 [assumed: not resolved] |
| Monitor tree | input splitter, one splitter on each arm (81.2 downstream, 15.1 off axis): S-bend over 24.2 then straight; four waveguides into a four-segment Ge bar (7.2 wide, Ge 0.3-6.9 across it, four segments 12.1 long at 15.0 pitch with 3.0 separators, two M3 contacts); each line runs 2.4 above its segment top and bends down (radius 5) into the bar's left face 0.4 below the segment top | [measured: monitor inset, outputs diverge over inset x 250-330, segment half-intensity edges at inset y 71.5-111.8 / 121.6-161.3 / 171.6-210.8 / 221.2-261.3 px, light region x 639-661 px, contact lines x 647 and 659 px]; entry radius, contact width and stub [assumed] |
| Monitor "terminations" | the middle and lower dot groups near the arm outputs on the monitor inset have the size and colour of the fine fill dots and sit where the space between two diverging arms first exceeds twice the window: read as fill, produced by the fine fill grid; the upper dot is withheld (below) | [measured: monitor inset] |
| Edge coupler | Si3N4 taper 0.2 to 1.0 over 150, 30 escalator | [assumed: AIM PDK dimensions not stated] |
| Fill square | 6.2 | [measured: 3.5-4.0 px half-maximum width] |

### Fill classes

| Class | Size | Pitch, offset | Layer | Windows | Tag |
|---|---|---|---|---|---|
| Large squares (lavender) | 6.2 | measured centroids, about 13.15 | FILL 82/0 | as measured | [measured: die picture] |
| Fine metal squares (pink) | 1.8 | 2.93 square grid | FILL_M 84/0 | 5.7 from any waveguide centre (Si, Si3N4, Ge), below each filter from the straight bus line (not its dip); 1.0 from M3, pad openings, logos, openings and heaters; 0.3 from the large squares; the two logo windows; 1.0 from the die edge | size and pitch [measured: ring inset 18.5 px x 0.159, monitor inset 9.7 px x 0.302]; waveguide window [measured: 5.8 at the drop top run of C1 with the fitted phase, 5.9-6.2 elsewhere on the ring inset, 6.2-7.4 monitor inset]; straight-bus window [measured: ring inset, no squares in the dip pocket]; metal margin [measured: 0.8-1.3 ring inset]; large-square margin [estimate: two rows of fine squares per street on the monitor inset]; die margin [assumed] |
| Fine small squares (dark) | 0.9 | 2.93, offset half a pitch in x and y (centred between four metal squares) | FILL_S 85/0 | same windows | [measured: monitor inset, 3 px; ring inset 5-6 px] |

Both fine classes are arrays of one square cell (column runs merged into 2D arrays) and carry no net. Grid phase:
fitted on the insets at the die positions they show, each inside its zone (the inset footprint plus 3 px): filter C1
(2.33, 0.90) um [measured: 130 pink squares, coherence 0.98 / 0.89; the top and bottom rows differ by 0.44 um in y,
the mean is used] and the coupler-2 monitor (0.12, 0.06) um [measured: 252 squares, coherence 0.99]. The two phases
differ, so no single phase fits the die; outside the zones the grid stays anchored at the picture origin
[estimate: not resolved on the die].

## Withheld

| Item | Reason |
|---|---|
| Ring of each RMZI with its heater (3) | Fig. 3a p.5 puts a racetrack ring with a heater on one arm; the die picture and the de-interleaver inset show no closed ring at any stage, one comb heater per stage and no second lead or pad; all 50 pads are accounted for without it |
| Logo emblems (2 crowns, DARPA globe) | artwork, not resolved as shapes; the logo text is drawn |
| Photodiode bias line | none on the die: the photodiodes are reverse biased through their two probe pads (p.11, p.12) |
| Small fill squares along window edges | on the insets some small squares sit off the half-pitch sites along the window edges (spacing about 1.9); the pattern is not resolved |
| Outlined variant of the pink squares | some pink squares image with a dark outline (a second, stacked class); not separable from the plain ones |
| Fine-fill phase outside the inset zones | not resolved on the die (1.8 die px per period); the two inset phases differ, so the regional phase cannot be interpolated |
| Upper monitor dot | on the monitor inset a round pink dot about 2.3 um across sits on the upper arm splitter's axis (inset 605, 86) with a faint light streak pointing into it from the left; the lower arm shows two dark dots with a similar streak. Neither the streak (below waveguide contrast) nor the dot's material is resolved; not drawn |
| Comb finger-end ticks | each comb finger may end in a short tick (1 inset px at 0.89 um/px); not resolved |
| Pad opening inset | the pad openings are drawn 3.0 inside the pad edge [assumed]; the picture's opening edge is not resolved against the pad metal |

## Open points

- RMZI reading (decided against Fig. 3a and 3d p.5): the hooked loop of each stage is the bottom arm of the MZI, the
  straight line the top arm, the two touch points the MZI 2x2 couplers. Evidence: Fig. 3d shows the transmitter
  interleaver with long four-port 3 dB splitters (spindles about 65 die px long at this scale), none of which appear on
  the receiver; each receiver stage is one straight line plus one hooked loop touching it twice; one comb heater per
  stage, which p.12 places on the bottom arm (FSR/2 shift); no closed ring visible. The ring is withheld (above).
- Two stage-2 tap outputs (X2AL o4, X2BU o3) show no continuing line and are terminated [assumed].
- Unused coupler inputs are terminated with a 10 um taper [assumed].
