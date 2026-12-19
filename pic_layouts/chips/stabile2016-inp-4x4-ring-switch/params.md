# Parameter sheet: InP 4 x 4 crosspoint switch matrix of third-order ring resonators (Stabile et al., 2016)

Paper: R. Stabile, P. DasMahapatra and K. A. Williams, "4 x 4 InP Switch Matrix With Electro-Optically Actuated Higher
Order Micro-Ring Resonators", IEEE Photon. Technol. Lett. 28(24), 2874-2877 (2016), doi:10.1109/LPT.2016.2625746.
License as printed (p.1): "1041-1135 (c) 2016 IEEE. Personal use is permitted, but republication/redistribution requires
IEEE permission." Fabrication: SMART Photonics multi-project wafer run, generic InP active-passive platform (p.2 Sec. II);
COBRA Research Institute, Technische Universiteit Eindhoven (p.1).

Tags: `[paper: p.N ...]`, `[atlas: component_id]`, `[measured: ...]` (image px of the embedded Fig. 2 image
`img_p02_1.png`, 1319 x 488 px, origin top left, y down; or px of the Fig. 1 element drawings), `[estimate: range]`,
`[assumed: reason]`. Scale 8.695 um/px. Full per-value tags: config/cells.yaml (um), config/placement.yaml (px),
config/scale.yaml; per-instance tags in netlist.yaml (netlist_gen.py).

## Figures

| Figure | Embedded image | Use |
|---|---|---|
| Fig. 2(a), p.2, "Mask details of the 4 x 4 switch matrix, including the optical wiring (blue) and the metal wiring (red)" | img_p02_1.png, x 120-675 px | die picture: every placement, guide, track and pad |
| Fig. 2(b), p.2, "Photograph of the full fabricated chip" | img_p02_1.png, x 775-1319 px | consistency check only (below) |
| Fig. 1(a)-(c), p.1, mask details of one switch element, micro-bend, electrode layout | img_p01_1.png, 749 x 794 px | element cell: bend, taper and S-bend lengths, deep-etch windows, electrode extents |

## Die picture and frame

| Item | Value | Tag |
|---|---|---|
| Panel used | (a), the mask drawing; every placement is measured there | |
| Cell outline | green frame band, midline x 132.25-661.1 px, y 18.15-477.4 px (528.85 x 459.25 px) | [measured: band edges 126.0 / 138.5, 654.25 / 667.95, 12.0 / 24.3, 470.8 / 484.0 px] |
| Rotation | 0 deg | [measured: the four input buses level within 0.2 px over 400 px] |
| Pixel convention | x_um = x_px * s, y_um = (488 - y_px) * s | |
| Annotations | text labels (SOA in/out, PIN, Cell-ID) and the panel letter are annotations, not drawn | |

## Scale (no scale bar)

| Line | px | physical | implied um/px | Use |
|---|---|---|---|---|
| Horizontal element pitch (three steps on ring bends and output buses) | 97.78 | 850 um [paper: p.2 Sec. II] | 8.68-8.71 | primary |
| Vertical element pitch (four input buses, line fit) | 28.84 | 250 um [paper: p.2 Sec. II] | 8.64-8.70 | primary |
| Generic cell frame, long side horizontal | 528.85 | 4.6 mm [paper: p.2 Sec. II, "4 x 4.6 mm2"] | 8.69-8.72 | primary |
| Generic cell frame, short side | 459.25 | 4.0 mm [paper: p.2] | 8.710 | agrees |
| SOA metal boxes | 57 | 500 um [paper: p.2 Sec. II] | 8.62-8.93 | consistency (metal outline, not the active ends) |
| Upper pad pitch (22 pads) | 23.02 | 200 um [assumed: a common wire-bond pitch, not stated] | 8.6-8.8 | consistency only |

Used: 8.695 um/px, range 8.68-8.71 (intersection of the three primary intervals). No disagreement between stated lengths.

## Stated values

| Quantity | Value | Tag |
|---|---|---|
| Function | 4 x 4 crosspoint switch matrix of third-order ring resonator switch elements, electro-optic actuation, integrated SOAs | [paper: p.1 abstract] [atlas: cmp_lit_stabile2016_ring_switch_4x4] |
| Switch elements | 16, identical, on 4 rows and 4 columns; input bus left to right, output bus vertical on the right of each element | [paper: p.1-2 Sec. II] [atlas: cmp_lit_stabile2016_switch_element] |
| Element pitch | 850 um horizontal, 250 um vertical | [paper: p.2 Sec. II] |
| Rings per element | three racetrack rings, total circumference 1305 um each, FSR 62.5 GHz | [paper: p.1 Sec. II] [atlas: cmp_lit_stabile2016_third_order_ring] |
| Directional couplers | 450 um long, two 2 um wide shallow-etched guides; four per element | [paper: p.1-2 Sec. II] |
| Coupler gaps | 1.1 um bus to outer arm, 1.56 um outer arm to inner arm (targeted) | [paper: p.1-2 Sec. II] |
| Bends | deep-etched whispering-gallery bends, 20 um radius; S-bends between coupler ends and the 180 deg bends; four tapers and two bends per ring | [paper: p.1 Sec. II; p.3] [atlas: cmp_lit_stabile2016_wg_bend_180] [atlas: cmp_lit_stabile2016_deep_shallow_taper] |
| Electrodes | three per element on the four couplers: one over each outer arm coupler, the third over the two inner arms; 48 control electrodes in total | [paper: p.2 Sec. II, Fig. 1(c)] |
| SOAs | 500 um long, after each input and output port (8) | [paper: p.2 Sec. II] [atlas: cmp_lit_stabile2016_soa_500um] |
| Cell size | single generic cell 4 x 4.6 mm2; on-chip circuitry for calibration and monitoring | [paper: p.2 Sec. II] |
| Metal | tracks leave the pads and reach the chip edges for wire bonding (red lines and rectangles in Fig. 2(a)) | [paper: p.2 Sec. II] |

## Element geometry (derived from the stated values and Fig. 1)

| Item | Value | Tag |
|---|---|---|
| Ring half straight | 225 (half coupler) + 25.74 (S-bend) + 44.1 (taper) = 294.84 um; R = 20 um; circumference 1305.02 um | [paper: p.1] with [measured: Fig. 1(b), taper and S-bend 48 and 28 px, scaled to the 69.84 um per end the circumference leaves] |
| Arm pitch at the bends | 4 um between adjacent guides leaving the bends; S-bends pull each coupler pair to its gap | [measured: Fig. 1(b), 12.5 px] |
| Whispering-gallery bend | outer wall 21 um, inner wall 19 - 2.8 sin^2(pi t) um (4.8 um wide at the apex) | [measured: Fig. 1(b)] |
| Deep-etch window | sector r 14-29 um plus 6 um along each arm, on both arms of the 90 deg turns at the output bus too | [measured: Fig. 1(c); Fig. 1(a) shades both arms of the bus turns] |
| Electrode extents | 450 um long, centred on the couplers; E1 y 117.5-165, E2 31-102.5, E3 -35-15 um (element y from the bus) | [paper: p.2, the contact runs the length of the 450 um couplers] [measured: Fig. 1(c), 373 px at 1.20 um/px = 448 um; y extents] |
| Drop / output bus | vertical bus 376 um east of the ring centre; plain 90 deg crossing of the vertical and input buses (two straight 2 um guides) | [measured: Fig. 2(a), 43.2 px; crossing Fig. 1(a) and 1(c), about 1.2 um/px, no taper or widening] |
| Track width | 30 um | [measured: Fig. 2(a) 3.4-3.6 px; Fig. 1(c) 24-25 px] |

## Picture-measured placement (summary; values in config/placement.yaml)

- Lattice: ring centres x 272.75 + 97.78 (j - 1) px, buses y 218.43-304.95 px.
- Eight SOA metal boxes x 143.5-200.5 px on the west edge (inputs rows 1-4 lower four, outputs 1-4 upper four); guide
  3.3 px above each box bottom.
- Four monitor taps on the output lines with a loop and an arrow (photodiode labelled PIN) each; four PIN photodiodes at
  the east ends of the input buses (through ports); eight PIN photodiodes below the calibration boxes (two per column).
- Pads: 72 rectangles in five groups (upper 22 + 9, lower 22 + 11, east 8). The SOA and photodiode tracks are ridge
  traces on 6-14x enhanced crops; the input SOA 1 track runs beside the column 1 output turn, not over it (pink at
  232-235 px, the guide at 236 px). Pad-to-net order: blocks/geo.py.
- Electrode tracks run in five vertical lanes beside each column (37.3-58.5 px from the column centre; column 4 at
  36-54 px). Between the lanes and the pad rows (above row 1 and below the calibration circuits) each of the 44 fan
  tracks is fitted to the drawn track: vertical from its pad, a straight slant, vertical at its lane, circular fillets
  at both corners; the two corner heights (1 px grid) and the fillet radius maximise the red of the drawing along the
  centre line, under a clearance of 5.5 um to every other track and pad (37 tracks take their best fit, 7 the best
  that keeps the clearance). Fan metal more than 2 px from the drawn metal: 0.7 % above row 1, 1.1 % below (largest
  5.4 px).
- Tap 1-3 photodiodes: a short metal bar (30 um wide, to 180, 150.5 and 121.5 px) runs south under each arrow on the
  photodiode net, as drawn (none at tap 4).
- Tap 1-3 loops: west apex at 202.3, 202.3 and 203.5 px (circle fits of the loop ridge, rms 0.1 px), clear of the output
  SOA boxes (east edge 200.5 px); two Euler corners each, minimum radius 65, 65 and 58 um, the largest that fits between
  the tap guide's west end and the apex.
- Tap 4: the guide rises as a slanted line from the tap guide (x 211.7 px at 101.5 px to 204.0 px at 81.5 px, 16x ridge
  rows), then runs west at 81.3 px into the photodiode, whose arrow points west (arrowhead 197-201 px). Drawn with two
  20 um Euler corners on a fitted line: 0.2-0.5 px from the ridge on the riser, 1.0-1.7 px at the tight bottom turn.
- East pads: plain pads x 628.8-653.0 px, PIN pads x 634.8-653.0 px (half-intensity edges on the pad rows clear of the
  PIN text). The tracks of the pads at 204-222 and 319-338 px run as their own vertical track at 624-628 px beside the
  PIN pads (a dark column at 623 px, a gap at 251-257 px) to the electrode strips at 249 and 260 px.
- Calibration circuits (12x crops, all four columns): three guide lines 5 px apart below row 4 (313.96, 318.95,
  323.93 px). One racetrack ring of the element design; its input guide comes down the output bus, runs west, folds
  back east along the ring's upper arm and turns south (through port, to the east photodiode); the drop guide under
  the ring turns south at its west end (drop port, to the west photodiode) and hooks back west at its east end (open
  end). Outputs 36.5 px west and 39.9 px east of the column centre, hook 36.4 px east, hook end 22.8 px east at 332.5 px.
- Tracks over guides: the tracks cross the guides, and run along them where the drawing does: the electrode strips
  over the east ring bends and the drop guide (Fig. 1(c)), the lane tracks along the output-bus stubs and over the east
  end of the calibration circuits, and two tracks over ring arm ends and a calibration output guide (Fig. 2(a): the guide line shows inside the pink track). guards.py track_guard holds every
  other track to a crossing.

## Connectivity (netlist.yaml)

- Lane i: facet (withheld) -> input SOA i -> input bus i through the four elements of row i -> through-port photodiode.
- Output j: vertical bus of column j north from row 4 to row 1 -> output line j -> monitor tap j (tap photodiode) ->
  output SOA j -> facet (withheld); the south end of each vertical bus feeds calibration circuit j (one racetrack ring):
  its through port to the east photodiode, its drop port to the west photodiode, the hooked end of the drop guide open.
- Electrical: 72 nets = 48 electrodes + 16 photodiodes + 8 SOAs, each one pad and one track.

## Assumed values

| Item | Value | Reason |
|---|---|---|
| Crossing arms | 10 um | the plain 90 deg crossing is drawn (Fig. 1(a), 1(c)); the arm length is a drawing choice |
| Calibration ring gaps and bends | 1.1 um gaps, 20 um whispering-gallery bends of the element design | below the drawing's resolution; the ring's straight length is measured (U-bend apexes +-35.4 to +-36.3 px from the column centre, equal to the element rings within 0.3 px; line pitch 4.98 px), so the 1305 um ring |
| Tap gap | 1.1 um | not stated or resolved; the stated bus-coupler gap |
| SOA active width | 2 um | not resolved |
| Photodiode | active 20 x 12 um (estimate), contact 26 x 18 um, 2 um stub | dark box 2-3 px; contact not resolved |
| Pad bond opening | 10 um inset | not resolved; pads are wire-bonded (p.2) |
| Track start | 8 um inside the pad | not resolved |
| Tap loop corners | Euler, minimum radius 65 / 65 / 58 um (taps 1-3), 20 um (tap 4 riser) | the loops' apex and height are measured; the corner radius is the largest that fits them; not stated |
| Guide width | 2 um everywhere | only the coupler width is stated |

## Withheld (not drawn)

| Item | Reason |
|---|---|
| Facets of the eight ports | plan view (angle, spot-size converter) not resolved; the guides are drawn to the cell edge |
| "Cell-ID" text | label of the generic cell between columns 3 and 4 above row 1; the photograph shows a bright framed text block at this place, the text illegible; not drawn |

## Not resolved by the picture

Crossing arm length, tap coupler length and gap, SOA active stripe and contact layout, photodiode body, pad openings,
the calibration ring gaps and bend radius, facet geometry, and the shallow-etch layer outline (only the deep-etch windows of the
bends are drawn, from Fig. 1(c)).

## Panel (b) consistency check (not used for placement)

The photograph shows the same arrangement: four element columns, the SOA boxes on the west edge, 11 large pads in the
inner lower row, the outer pad rows top and bottom, 8 pads on the east edge and bond balls on several pads; the
photograph outline is about 544 x 470 px (1.16), against 4.6 / 4.0 = 1.15 for the stated cell. The photograph is not
registered point by point (blur, glare over the west fan-out); no value is taken from it.

## Build checks (2026-12-19)

Run `all` passes (strict LVS): 345 components (336 exact, 9 withheld: 8 facets and the cell label), 320 connections,
72 nets labelled and matched, stated counts 16 / 48 / 8 match. Guards: core 61 pieces / 61 loops, racetracks 1305.02 um
and all 52 rings drawn at it, every whispering-gallery bend on its 20 um radius (from the config, not the drawing code),
couplers 44 at 1.1 um and 32 at 1.56 um, ACTIVE and PADOPEN only in their cells, SOA metal over its own guide only,
tracks along guides only where listed, 8 Euler corners at their radius, electrode coverage of the couplers. Negative
tests: 19 check cases and 24 guard cases. Two builds byte-equal.
