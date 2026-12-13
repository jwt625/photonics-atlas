# Fidelity audit: chen2012a-si-8x8-switch (2026-12-13)

Fresh-context, read-only audit (skill step j, fidelity lens) of `pic_layouts/chips/chen2012a-si-8x8-switch/` against
Chen and Chen, Opt. Express 20(17), 18977 (2012) (`references/chen2012a/`). GDS audited: `outputs/layout.gds`
(2026-12-13 00:04). Figures: `pic_layouts/chips/chen2012a-si-8x8-switch/.scratch/audit_fidelity/` (below: `AF/`).
All px are Fig. 2(a) image px (2546 x 2585, 3.1225 um/px) unless a close-up is named; close-up scales as in
params.md (2b 1.873, 2c 0.4722, 2d 3.62, 2e 0.4563, 2f 0.4448 um/px). Widths of periodic bars were taken as the
half-level duty cycle (robust to blur); isolated-line widths are half-level widths, with the picture's blur
(about 6.5 px FWHM: a 10.5 um slab band reads 7.5 px at (700-720, 472-479)) stated where it matters.

## Passed checks

| Item | Result | Locator / evidence |
|---|---|---|
| 112 switch cells, 224 heaters, 2 ground pads, 8 in, 8 out, 256 transitions | netlist `stated_counts` equal the paper's | p.3 Table 1; p.4 Sec. 3.1; p.6 Fig. 4(b) |
| 64 paths input unit -> row -> joint -> vertical -> output unit | 64 of 64 continuous (port-level walk of `netlist.yaml`, crossings straight through); each coupler reaches its unit's stage-1 cell | own script over `netlist.yaml` |
| Crossings per path 0..49, total 784 | min 0, max 49, I1-O1 0, I1-O8 49, sum/2 = 784 | p.5 (N-1)^2; p.6 I1-O1 no crossings and longest path |
| 80 um pitch, W = 6 um | drawn | p.5 |
| Heater separation about 50 um | 94 um pitch - 2 x 22 um outer heater edge = 50 um | p.4; cells.yaml |
| Ground line width at the units | 2b dark line 343-349 2b px (9-11 um); 2c ground line 18 px = 8.5 um; drawn 9.4 um | p.4 Fig. 2(b), 2(c) |
| Contact landing | 2c contact dot about 12.5 px = 5.9 um; drawn M2 tab 6 um | p.4 Fig. 2(c), `AF/f2c_right_4x.png` |
| Left bus wedge | picture vs drawn x extent at y 400: 431-564 / 431-567; y 900: 478-567 / 479-567; y 1400: 524-572 / 527-567 | profiles, `AF/c6_unit_I8.png`, `AF/c7_top_left.png` |
| Pad rows and columns, both ground pads, couplers | positions within 2-10 px | `AF/c1_topright_pads.png`, `AF/c3_topbus_east_rightpads.png`, `AF/c5_bottom_right.png`, `AF/c9_westbar_4x.png` |
| Network verticals | picture - layout dx median -1.5 px (y 500-540, 12 lines), 0.0 (y 1000-1040, 29), +3.0 (y 1500-1540, 48), +4.0 (y 1860-1890, 59), max 6 px (19 um) | profiles against `AF/layout_1x.png` |
| Plain-word text | chip.yaml, manifest (`outputs/lvs/*.json`) and golden paths: no DevLog refs, decision ids, local paths, agent words or non-ASCII characters | grep |
| Withheld items | none in the netlist; nothing drawn that the netlist withholds | `netlist.yaml` |

## Rulings on the coordinator's five questions

1. Wire widths: the pad leads are wide (F1), the unit heater leads are about 6 um (F2), the bus/wedge bundles are
   unresolved bands whose outer edges agree and whose lead-side edges sit 6-16 px further out (F1), the bottom bus sits
   6-11 px too far north (F9), the ground routes outside the units read wider than 9.4 um (F8).
2. Far-left U-loops: supported. The faint dots are the loop apexes: dots at (130, 223), (148, 243), (133, 343),
   (130, 429), (145, 447) px coincide with the drawn big-loop apexes (x 131-132, centre y 222) and small-loop apexes
   (x 148, centre y 238) within 2-5 px (`AF/c8_left_loops_3x.png`); Fig. 2(b) shows the same loops left of the
   cells (big loops reach 2b x about 30 px, small about 60 px; `.scratch/figs/cu_2b_unit.png`). No change.
3. Close-up 2c: it is not the input-cell side the figure compares it to (F3). The comb is correct for the cell that
   was compared; the comparison is wrong.
4. Builder's open points: row-start / vertical-end transitions shorter than drawn (F5, confirmed); profile concave,
   not the drawn exponential (F6, confirmed); I6-O8 and I7-O8 are plain corners on 2d (F4); rotation vs mirror is
   not resolvable and does not change the geometry (F10); residual offsets accepted (F11).

## Findings

### F1 (high) Pad leads are about 30 um wide, drawn 2 um [assumed]
Evidence:
- Top pad rows, rows y 135-170: x 1200-1500, 15 bright bars, median 9.1 px FWHM at 20.08 px pitch; x 2150-2400, 11
  bars, median 9.7 px at 20.08 px; x 300-700, pitch 20.5 px. Bar centres fall on the pad centres (140.7 + 20.1 m px;
  bar 2165.7-2175.8 px is m = 101.0), the dark bars between them are at the background level (45-50 vs 98-105). The
  bars run from the pads (y 122) into the bus (y 176-238). `AF/c1_topright_pads.png`, `AF/c2_topbus_mid.png`
  (picture: wide bright bars at about 50 % duty; layout: 2 um lines centred on them).
- Right pad columns, columns x 2340-2400, y 270-645: 19 bright bars at 20.1 px pitch, FWHM 5.2-15.0 px (median 9.0
  px, rising downward with the illumination), from the wedge (x about 2320) to the pads (x 2437). `AF/c3_topbus_east_rightpads.png`, `AF/c4_right_mid.png`.
- Duty 0.45-0.49 of the 62.8 um lead pitch = 28-31 um (range 23-33 um over the per-region medians). A 2 um line under
  the picture's 6.5 px blur would read at well under a quarter of the pad contrast, not as a pad-bright bar.
- Lead-side bus edges: top bus north edge (gap columns between leads) at x 1619 / 1800 / 2000 / 2180 / 2362 picture y
  208 / 218 / 229 / 238 / 248 vs drawn 214.0 / 225.5 / 238.3 / 249.8 / 261.4; right wedge east edge at y 300 / 800 /
  1300 / 1800 picture x 2324 / 2352 / 2387 / 2419 vs drawn 2308 / 2340 / 2372 / 2403. Outer edges agree (top bus south
  261-262 both; right wedge west 2304-2313 vs 2305). Picture top-bus height falls 1.05 px per lead east of x 1600
  (3.3 um per wire) and 1.23 px per lead west of it (3.85 um); drawn 1.28 px (4.0 um).
Fix: draw each top and right pad lead from its pad to the bus / wedge edge 30 um wide [measured: duty cycle of the
lead bars, Fig. 2(a) p.4], necking to the bus wire where it joins (the upper-row leads fit the 40 um gaps between
lower-row pads). Then re-measure the lead-side bus edges; move the remaining offset into the bus pitch (3.3-3.9 um
[measured] instead of 4.0) rather than widening bus wires the picture does not resolve.

### F2 (medium) Unit heater leads are about 6 um, drawn 2 um [assumed]
Evidence: Fig. 2(c) (p.4) half-level widths: signal leads west of the cell 12.5 px (y 60-72.5) and 13 px (y 157-170)
= 5.9-6.1 um; ground-side leads east 11 px = 5.2 um; ground line 18 px = 8.5 um. Fig. 2(b) lead lines 3.3 px FWHM =
6.2 um (blur-limited upper bound), 2 per cell at 25 px (47 um) pitch, matching the drawn contact y of +-23.2 um.
`AF/f2c_right_4x.png`, `AF/f2c_left_4x.png`, `AF/f2b_cells_3x.png`.
Fix: unit leads (contact to wedge entry, contact to ground line) 5.5 um, range 5-6 um [measured: Fig. 2(c)]; keep
2 um [assumed] only inside the wedges and buses, where 14 wires fill 56 um on Fig. 2(b) and the wires are not resolved.
Update params.md "Wires" and cells.yaml `metal.wire_width` (split into lead and bus widths).

### F3 (medium) Close-up 2c is compared against the wrong side of an input cell
Evidence: on Fig. 2(c) both heater leads on the east end terminate on one vertical metal line at x 768-786 px,
(777 - 376) x 0.4722 = 189 um east of the trench centre; the signal leads leave the frame to the west
(`AF/f2c_right_4x.png`, `AF/f2c_left_4x.png`). In the input units (Fig. 2(b)) the ground line is 188 um west and
the signal leads go east to the wedge. So 2c shows the cell mirrored with respect to 2b: an output-unit cell
(ground line drawn 60.2 px = 188 um south of the trench row, y 2264 vs 2204, on the single-port side) turned into
the page orientation, or a mirrored input cell. `.scratch/figs/cu_2c_mzi.png` sets 2c beside an upper input cell, whose
east side holds the left bus wedge (the bright wedge of Fig. 2(a), x 410-566 px at I1): the comb is correct for that
cell; the comparison pairs the wrong sides.
Fix: re-render the 2c comparison against an output-unit cell rotated into the 2c orientation (ground line east) at
2c's scale, and check contact x +-84.6 um, lead y +-23.2 um, ground line at 188 um and 8.5-9.4 um wide, lead widths
(F2). Say in the DevLog which cell 2c is taken to be and why.

### F4 (medium) I6-O8 and I7-O8 are plain corners on Fig. 2(d); the layout draws loops above the row
Evidence: Fig. 2(d) (p.4) mapped to the die (2d x 135 = vertical 1, 2d y 469 = row 64; `AF/c10_2d_overlay.png`).
Contrast along the joint verticals: I7-O8 (x 157) 0-1 above the row (y 280-292), 17-30 from the corner (y 295) down;
I6-O8 (x 179) 0-5 above (y 105-117), 11-43 from y 120 down. No loop above either row, while the same panel resolves
the 36 um loops of I8-O7, I8-O6, I8-O5 at 2d (322, 455), (495, 435), (670, 413) px (`AF/f2d_joints_6x.png`,
`AF/c11_2d_left_rows_2x.png`). The layout draws loop-above joints at 2d (152, 280) and (175, 100) (also
`.scratch/figs/cu_2d_p88_j.png`). On Fig. 2(a) the I1-I5 to O8 joints are not resolved (8 px JPEG blocks;
`AF/c12_joints_IxO8_stack.png`).
Fix: draw I6-O8 and I7-O8 as plain joints [measured: Fig. 2(d)]. For I1-I5 to O8, Fig. 2(f) shows one loop-above
joint at an unstated place; keep loops there only as [estimate: Fig. 2(f) example, location not stated; I6/I7 plain
on Fig. 2(d)], or draw them plain; record the ruling. Retire `.scratch/figs/cu_2f_p84_j.png` (it pairs 2f with the
I8-O4 loop-past-the-vertical joint, the other joint type); `cu_2f_v_p48_j.png` is the right pairing.

### F5 (medium) Row-start and vertical-end transitions are much shorter than the drawn 137 um
Evidence: Fig. 2(b) output ridges (8 rows): 50 % contrast at x 925-928 px (one row 901, one 867), 90 % at x 928-968
px (one row 1014), i.e. within 4-43 px = 7-80 um, typically about 20 um; core FWHM 4-5 px constant from x 930 to
1090. Fig. 2(d) rows: contrast steps from 0-3 to 15-19 at x 33-36 px and stays at 24-33 to x 90 (6 rows). A 137 um
transition would be a 73 px ramp on 2b and a 38 px ramp on 2d; neither is there. Fig. 3(c) (p.5) shows the slab
narrowing with the core, so the outline would narrow too (not a core taper hidden inside a constant outline). The
drawn ridge reaches full width 44 px (137 um) after the unit output (`p11_ta` box x 667.3-711.1 px).
Fix: row-start and vertical-end transitions 25 um, range 10-50 um [measured: Fig. 2(b), 2(d)], starting at the unit
output (2b x 925 px = 897 um east of the trench centre); keep the joint transitions at 137 / 116 um (Fig. 2(e)-(f)).

### F6 (medium) Transition profile: concave on the pictures, drawn convex exponential [assumed]
Evidence: Fig. 2(f) horizontal taper, bright-core half-level width against distance from the tip (x 340 px): 18 um
0.9, 27 um 1.8, 36 um 2.2, 44 um 3.1, 62 um 3.6, 89 um 4.0, 116 um 4.4, 125 um 4.9 um (the full 6 um ridge reads 4.9
um); normalised 0.11, 0.31, 0.40, 0.60, 0.71, 0.80, 0.88, 1.0. Half of the full width is reached about 40 um from the
tip of a 125 um taper; the drawn w0 (w1/w0)^s reaches it at s = 0.75 (about 94 um), a linear taper at s = 0.5. Fig.
2(e) gives the same trend (core 2.7 um at x 240-280, 4.1-4.6 um from x 80-200). Fig. 3(c) (p.5) draws the same
bullet-nose outline (fastest widening at the narrow end).
Fix: replace the profile with w = w1 - (w1 - w0) exp(-d / L), L about 40-50 um, rescaled to end at w1 [measured:
Fig. 2(f) core widths; paper: p.5 Fig. 3(c) outline], or a spline through the points above; same for the slab band.

### F7 (low-medium) The bright "film" over both unit arrays is a withheld feature without a specific entry
Evidence: Fig. 2(a) bright band x 316-566 px over the input units (L 114-117 at (470, 1700) vs background 52-82) and
y 2051-2290 px over the output units (L 103-147), with the narrow heater leads as dark lines in it (input side 14.7 px
= 46 um pitch, matching 2b); it is the pink region of Fig. 2(b) (x 345-760 2b px; 2b colour pink 98/94/85 vs
green 85/97/83). The 15-17 px bright band at x 311-333 on Fig. 2(a) is this region's west edge, not a wide ground
bus (2b fixes the ground line at 9-11 um). `AF/c6_unit_I8.png`, `AF/c14_bottom_bus_west.png`.
Fix: in params.md "Not drawn", replace the 2b-only entry with the 2a extents on both arrays (input x 316-566 px, y
170-1830; output x about 1000-2420, y 2051-2290) and the reason (not named by the paper; identity not resolved).

### F8 (low) Ground routes outside the units and the southern band
Evidence: input ground pad-down arm x 95.7-109.4 px (13.7 px) vs drawn 103.5-106.5; horizontal arm y 177.7-188.0
(10.3 px) vs drawn 178.5-181.5; with the 6.5 px blur these read 25-37 um vs 9.4 um drawn (`AF/c9_westbar_4x.png`).
Output ground line bright y about 2257-2271 (12-14 px) vs drawn 2262.7-2265.7. Southern band (rows 2300-2400) bright
x 2410.5-2431.5 vs drawn ground + 7 wires 2405.5-2421.3 (5 px west).
Fix: measure the ground route on 6-8x enhanced crops away from the units; if confirmed, draw it about 30 um wide
outside the units [measured] and keep 9.4 um along the cells [measured: Fig. 2(b)-(c)]; shift the southern band
+5 px.

### F9 (low) Bottom bus drawn 6-11 px north of the picture
Evidence: half level between the bus (204-216) and the film below (103-147): north edge 2020-2026 px, south edge
2047 / 2072 / 2096 / 2119 / 2141 at x 1000 / 1300 / 1600 / 1900 / 2150; drawn 2015 and 2035 / 2060 / 2087 / 2113 /
2135. Heights agree within 2-5 px. placement.yaml `bottom_bus_north_y: 2015` is the low end of its own 2015-2023
reading.
Fix: `bottom_bus_north_y` about 2022 [measured: film-aware half level, x 1000-2150].

### F10 (low) Output units: rotation vs mirror stays [assumed], with a sharper reason
Evidence: the 1x8 unit on Fig. 2(b) is top/bottom symmetric (left loops rows 1-3 and 5-7, right loops 3-5, fan
mirror-symmetric), so rotation and mirror draw the same geometry up to the order of port labels and heater leads;
Fig. 2(a) shows one bright blob per lane at y 2400-2440 (ridge-end transitions, `AF/c13_output_loops_3x.png`) and
does not resolve the leaf order. 2c is consistent with a rotated output cell (F3).
Fix: none to the geometry; replace the reason "both fit the picture" with the symmetry argument.

### F11 (low) Residual offsets accepted
Evidence: verticals as in Passed checks (0.21-0.23 deg lean, max 6 px = 19 um); rows are barely visible on Fig. 2(a)
(14 of 59 matched at x 700-760, +-7 px). The 30 um bound in scale.yaml holds.
Fix: none.

### F12 (low) Joint loop shape
Evidence: Fig. 2(f) loop: from the taper tip the narrow guide runs north along the vertical's west side, an S-curve
west, a near-circular loop about 80 px = 36 um across, then down into the vertical (`AF/f2f_loop_4x.png`). Drawn: a
rounded-rectangle hook with straights (`joint.loop_a` 11, `loop_b` 4 um); same extent (36 um wide,
`.scratch/figs/cu_2f_v_p48_j.png`), different shape.
Fix: draw the loop as an S-bend plus a circular-arc loop of 18 um radius (Euler at the ends) [measured: Fig. 2(f)].

### F13 (low) Coined cell labels in user-facing names
Evidence: manifest names "I1 unit, 1x2 cell m1 (stage 3)", "I1 unit, hairpin m4-m3".
Fix: "I1 unit, 1x2 cell 1 of 7 (stage 3)", "I1 unit, loop from cell 4 to cell 3" (ids unchanged).

### F14 (low) Heaters float apart from their cells in the unit schematic views
Evidence: `.scratch/sch2/sch.in1.pane.png`: H symbols sit in a grid away from the SW symbols; a heater is tied to
its cell only by its hover name.
Fix: place each cell's two heaters next to its SW symbol (or inside the cell block).

## Electrical regions

| Region | Status | Note |
|---|---|---|
| Top pad rows (2 x 56) | drawn | positions match; lead width F1 |
| Right pad columns (2 x 56) | drawn | positions match; lead width F1 |
| Ground pads (top-left, bottom-right) | drawn | match the picture |
| Input ground bus | drawn | 9.4 um matches 2b-2c at the units; wider outside (F8) |
| Output ground bus | drawn | 188 um south of the trench row (matches 2c); width F8 |
| Top bus | drawn | outer edge matches; lead-side edge F1 |
| Left wedge | drawn | edges within 0-3 px |
| Right wedge | drawn | outer edge matches; lead-side edge F1 |
| West bar | drawn | picture band y 144-163 px over x 140-400 includes the lower-pad lead ends; recheck after F1 |
| Bottom bus | drawn | 6-11 px too far north (F9) |
| Southern wires | drawn | band 5 px east of drawn (F8) |
| Heater leads (224) | drawn | width F2 |
| Bright film over both unit arrays | withheld | needs a specific entry (F7) |

## Audit figures (all looked at)
`AF/c1_topright_pads.png`, `AF/c2_topbus_mid.png`, `AF/c3_topbus_east_rightpads.png`, `AF/c4_right_mid.png`,
`AF/c5_bottom_right.png`, `AF/c6_unit_I8.png`, `AF/c7_top_left.png`, `AF/c8_left_loops_3x.png`,
`AF/c9_westbar_4x.png`, `AF/c10_2d_overlay.png`, `AF/c11_2d_left_rows_2x.png`, `AF/c12_joints_IxO8_stack.png`,
`AF/c13_output_loops_3x.png`, `AF/c14_bottom_bus_west.png`, `AF/e1_L_corner_6x.png`, `AF/f2b_cells_3x.png`,
`AF/f2c_left_4x.png`, `AF/f2c_right_4x.png`, `AF/f2d_joints_6x.png`, `AF/f2f_loop_4x.png`. Measurement inputs:
`AF/enh_full.png` (enhanced Fig. 2(a), CLAHE), `AF/layout_1x.png` (layout at 1:1).
