# Parameter sheet: Catala-Lahoz et al. 2026, barium titanate field-programmable photonic gate array

Source: C. Catala-Lahoz, J. R. Rausell-Campo, D. Perez-Lopez et al., "High-speed non-volatile barium titanate
field-programmable photonic gate array", Nature Photonics (2026), doi:10.1038/s41566-026-01934-y. Read as the preprint
arXiv:2601.07456v1 (24 pages, supplement from p.16); page numbers below are pages of that PDF. Atlas source id
`lit:catalalahoz2026`.

License: none printed in the preprint. arXiv record: non-exclusive license to distribute 1.0. Publisher record of the
article: CC BY-NC-ND.

Tags: `[paper: p.N ...]`, `[atlas: component_id]` (rows of data/components distilled from this paper),
`[measured: ...]` (image px of the rotated Fig. 1(e), origin top left, unless another panel is named),
`[estimate: range]`, `[assumed: reason]`. Scale 3.77 um/px. Full per-value tags and px readings: config/scale.yaml,
config/placement.yaml (anchors), config/cells.yaml (cell values), config/layers.yaml, config/fill.yaml.

## Pictures

| Item | Value | Locator / tag |
|---|---|---|
| Mesh picture | Fig. 1(e), stitched microscope image of the hexagonal mesh; no scale bar, no labels | [paper: p.3 Fig. 1(e)] |
| Copy used | panel box 1982, 1169 - 4724, 1836 px of the embedded figure, 2742 x 667 px, turned 0.24 deg counter-clockwise so that cell rows and pad rows are level (`references/fig1e_deskewed.png`, local copy; enhanced reading copy `fig1e_enhanced.png`) | [measured] |
| Cell close-up | Fig. 1(d), one unit cell of a test structure with a grating coupler on each of its four guides, 1139 x 314 px, 1.203 um/px | [paper: p.3 Fig. 1(d)] [measured: fill pitch 87.22 px against 27.85 px on Fig. 1(e), ratio 3.132] |
| Packaged chip | Fig. 1(c), photograph of the wire-bonded chip under the fibre array, about 19 um/px: the mesh is the upper part of a longer die; used for the ground strips and the fate of leads and port guides beyond Fig. 1(e) | [paper: p.3 Fig. 1(c)] [measured] |
| Core cross-section | Fig. S7, electron micrograph: 512.6 nm wide, 242.5 nm high | [paper: p.23] |
| Window drawn | x 29-2712.5 px (the two sawn edges), y 0-667 px (the panel frame); the die runs on beyond the top and bottom of the panel | [measured] |

## Scale

| Line | px | physical | implied um/px | Locator / tag |
|---|---|---|---|---|
| Phase-shifter length via the fill pitch (strong) | 92.3 | 350 um | 3.72-3.87 (3.79) | [paper: p.5] [measured: 289 px on Fig. 1(d) / 3.132; 92.6 px directly on Fig. 1(e)] |
| Die width (strong) | 2683.5 | 10 mm, plus 0-0.2 mm saw margin | 3.72-3.80 (3.76) | [paper: p.4, footprint 2 x 10 mm2] [assumed: saw margin] |
| Bond-pad pitch via the fibre array (medium) | 53.1 | 200.1 um | 3.74-3.80 (3.77) | [measured: Fig. 1(c)] [assumed: 127 um standard fibre pitch] |
| Cell length (weak) | 250.8 | 950 um with its bends | 3.71-3.86 (3.79) | [paper: p.5] [measured: Fig. 1(d)] |

Result: 3.77 um/px, range 3.73-3.82. The cell rows are then 200 um and the cell columns 989 um apart.

## Topology

| Item | Value | Locator / tag |
|---|---|---|
| Architecture | flattened hexagonal waveguide mesh of programmable unit cells | [paper: p.3, p.4] [atlas: cmp_lit_catalalahoz2026_hex_mesh] |
| Unit cells | 58: nine columns of 8, 5, 8, 4, 8, 5, 8, 4, 8 cells (8 + 5 + 8 + 4 + 8 + 5 + 8 + 4 + 8 = 58); columns of 5 and 4 sit half a row off and take every second row | [paper: p.4, 58 cells] [measured: contact squares of all 58 cells, lattice residual at most 0.83 px in x, 0.29 px in y] |
| Cell numbers | 0-57 down each column, left to right | [paper: p.19 Fig. S3] |
| Phase shifters | 116, one on each arm of each cell | [paper: p.3, p.4] |
| Guides between cells | 99, traced on the picture; with 34 free cell ends: 4 x 58 = 232 = 2 x 99 + 34 | [measured] [paper: p.4, 34 ports] |
| Optical ports | 34, numbered 1-34 | [paper: p.4; p.8 Fig. 4(b)] |
| Cross-checks | the light paths printed in Fig. S3 (p.19) and Fig. 4(b) (p.8) exist in the traced mesh; every port reaches all 33 others (both run on every netlist build) | [paper] [measured] |

## Unit cell

| Item | Value | Locator / tag |
|---|---|---|
| Kind | balanced Mach-Zehnder interferometer: two 50:50 multimode couplers, a phase shifter on each arm; 950 um long, 350 um of it phase shifter; 1.48 dB, 12.73 ps | [paper: p.3, p.5] [atlas: cmp_lit_catalalahoz2026_nv_puc, cmp_lit_catalalahoz2026_bto_nv_phase_shifter] |
| Core width | 500 nm drawn | [paper: p.23, 512.6 nm on the electron micrograph] [assumed: 500 nm drawn width] |
| Multimode coupler | 43 um long, centres +-413.7 um from the cell centre | [measured: light bar at each cell end, Fig. 1(d); cell average of Fig. 1(e)] |
| Coupler width, access guides | 5.8 um wide; access guides 0.73 um apart, tapered from 0.5 to 1.2 um over 10 um | [estimate: 4-8 um, the bar reads 4-5 um; 5.8 um gives 50:50 at 43 um by paired interference with a slab index of 2.85] [assumed: access gap and tapers, not resolved] |
| Arms | +-8.1 um from the centre line, parallel within +-345 um | [measured: cell average; Fig. 1(d)] |
| Electrodes | a 9.6 um signal electrode outside each arm and one shared 10.8 um centre electrode, slots 5.4 um with the guide in the middle | [measured: Fig. 1(d)] [estimate: slot 4.5-6.5 um] |
| Contacts | dark squares 14 x 11 um at the west end of each signal electrode, 43.6 px west of the cell centre | [measured: cell average] |
| Centre-electrode tail | 9 um wide, from a contact near the east end of the electrode over the gold strip | [measured: cell average] |
| Barium titanate window | 718 x 55 um over both arms | [measured: pale box, 46 px = 55 um high on Fig. 1(d)] [estimate: half width 25-28 um; Fig. 1(e) reads 50 um with its blurred edges] |
| Broad section of the guides | inside the window each guide shows as a dark line 680 um long, from 19-20 um inside one window end to 19-20 um inside the other; only a faint thin line joins it to the window end. Drawn 2.7 um wide on a layer of its own, over the 0.5 um core | [measured: Fig. 1(d), length and ends] [estimate: 2-3.5 um wide, half-level width 2.5 px less the blur] [assumed: which film is broad there is not stated] |

## Routing

| Item | Value | Locator / tag |
|---|---|---|
| Bends | Euler shapes throughout; minimum radii 19 um (direct turn at a cell end), 10.5 um (turn that loops over the cell end), 12 um (guides that run back over a cell), 15 um (port bundles) | [measured: turn footprints on Fig. 1(e)] [estimate: 15-25, 10-20, 10-16, 12-25 um] |
| Cell ends | guides leave the coupler over a 33 um S-bend to +-4.1 px, then turn into the corridor between two columns at 130.3 and 129.2 px from the cell centre | [measured] [estimate: S-bend 28-40 um] |
| Port guides | bundles at the left and right edge and straight runs down the column corridors, all to the bottom edge of the picture | [measured: bundle levels and verticals, config/placement.yaml] |
| Bands around the guides | two outlines at 16.6 and 29.4 um from each guide, drawn on layers of their own | [measured: 4.4 and 7.8 px] [assumed: process layer not stated] |

## Metal

| Item | Value | Locator / tag |
|---|---|---|
| Levels | three drawn: electrodes, dark leads, gold strips and pads, joined by two contact levels | [paper: p.11, metallization through vias] [assumed: number and order; on the picture the three cross without joining] |
| Leads | 116, one per phase shifter, about 8 px (30 um) apart in the bundles, all traced from the contact to a pad or to the picture edge; 25 end on a drawn pad, 91 leave the picture at the top (69) or bottom (22). Drawn centres within 0.7 px of the measured ones | [measured: Fig. 1(e), intensity profiles across every run] |
| Lead width | 9 um. On Fig. 1(d), where a lead is resolved, the dark band is 12.1 um over all (10.9-12.5) and its two dark edges lie 7.2-8.4 um apart; that profile blurred to the sampling of Fig. 1(e) becomes 13-14.8 um wide, which is what the bundles show there (14.8-15.4 um), so the wider look on Fig. 1(e) is blur and edge shadow. Over the gold strips, where both edges are clear, the half-level width is 2.45-3.1 px = 9.2-11.7 um | [measured] [estimate: 7-12 um; 9-14 um if the dark edges are read as metal] |
| Bond pads | 13 at each die edge, 100 x 96 um, 200 um pitch; the first on each side is cut by the picture's top edge. 26 pads are drawn, each with its lead; the top left one belongs to the lower arm of cell 0, whose lead reaches it just above the picture's top edge | [measured: Fig. 1(e); Fig. 1(c) for the top left pad] |
| Pad metal | drawn on both the lead level and the strip level, joined by one contact field of 60 um | [assumed: a lead must reach the bonded level; the picture shows one dark square] |
| Ground strips | nine gold strips 56 um wide, one per column, over the tails of the centre electrodes; a cross bar joins the strips of columns 3, 4, 5 on Fig. 1(e) | [measured] |
| Ground nets | four: columns 1-2, 3-5, 6-7, 8-9 | [measured: Fig. 1(c), strips and their cross bars] |
| Drive nets | 116, one per phase shifter | [paper: p.4] [measured: each has its own lead] |

## Test structures and dummy fill

| Item | Value | Locator / tag |
|---|---|---|
| Test couplers | 27 grating couplers with their guides at the top of the picture (a pair, a group of 18, a single one, three more pairs), one test pad and two lead pieces; not part of the mesh | [paper: p.11, p.17, test structures on the same chip] [measured] |
| Coupler shape | taper 36 um, 35 deg, 22 periods; 1565 nm, 8 deg | [measured: Fig. 1(e)] [estimate: 32-40 um, 30-40 deg, 18-26 periods] [paper: p.6, p.11] |
| Fill squares | 1275 squares of 21 um with a bright 11 x 15.5 um patch on a 105 x 125 um grid, each listed at its measured place; the grid runs on under the leads, and the 174 squares that overlap a lead are drawn where their patch shows between them | [measured: Fig. 1(d), 1(e)] [assumed: process layer] |
| Fill patches | 24 patches without a pale square in the narrow strips between two guide bands, and the visible part of 9 patches beside a guide band or a test coupler | [measured] |
| Edge lines | three bright lines, 7.5 um wide, along each sawn edge | [measured] |

## Not drawn

| Item | Reason |
|---|---|
| Grating couplers of the 34 ports (listed as withheld) | under the fibre array at the far die edge (Fig. 1(c)), outside Fig. 1(e); the guides are drawn to the picture's bottom edge |
| Pads of 90 leads (listed as withheld) | outside Fig. 1(e); the rest of each lead and its pad carry the same net |
| Joint of the lead of cell 0, lower arm, with its pad (listed as withheld) | just above the picture's top edge, seen on Fig. 1(c); lead and pad are drawn with the same net |
| Joins of the strips of columns 1-2, 6-7, 8-9 and the pads of the four ground nets (listed as withheld) | outside Fig. 1(e), seen on Fig. 1(c) at about 19 um/px only |
| Rest of the test structures (listed as withheld) | above the picture's top edge |
| Shape of the silicon taper into the barium titanate section | the paper states that a taper transfers the mode (p.11) but gives no length or tip width. Fig. 1(d) shows where it lies, the last 19-20 um inside each window end, but not its widths (a faint line about one pixel wide); the silicon core is drawn 500 nm wide throughout |
| Short dark notches in the outline of the guide band | on Fig. 1(d) at x 187-198, 253-261, 877-882 and 938-949 px, on the upper side just outside the window; about one pixel deep, purpose not stated, not resolved on Fig. 1(e) |
| Fine texture between the fill squares | tiles of about 5 um on Fig. 1(d), at the limit of the picture; their size and pitch are not resolved on Fig. 1(e) |
| Fill squares under the gold strips, and grid places where no patch shows under a lead, such as (731, 42) px | hidden; a row cut by the bottom edge of the picture (x 204-428 px) is left out too |
| Dark hook at x 2560-2572, y 15-87 px, small dark specks | debris or a piece of bond wire: crosses leads and guides without following any of them |
| Bond wires | not part of the die |

## Open doubts

- Order of the metal levels, contact openings (7 and 6 um) and pad openings are assumed; only the crossings are visible.
- The coupler width (5.8 um) and its access gap are chosen for 50:50 at the measured length, not read off the picture.
- The turns that loop over a cell end (10.5 um minimum radius) are the tightest on the chip; they span only about 5 px
  on the picture, so 10-20 um is possible.
- The width of the leads (7-12 um) and of the broad guide section (2-3.5 um) are close to the resolution of the pictures.
- The ground joins of columns 1-2, 6-7 and 8-9 are read from the packaged-chip photograph at about 19 um/px.
- The fibre pitch used for one of the scale lines is the standard 127 um, not a stated value.
- Coupler transmission window 1565 +- 15 nm (p.6) is used for the test couplers' grating period; the drawn couplers are
  standard focusing gratings of the measured outline, not the fabricated design.
