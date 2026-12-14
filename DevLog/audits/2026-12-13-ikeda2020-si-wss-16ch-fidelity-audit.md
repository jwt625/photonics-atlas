---
title: "Fidelity audit: ikeda2020-si-wss-16ch"
date: 2026-12-13
mode: fresh-context, read-only (skill step j, fidelity lens)
---

# Fidelity audit: ikeda2020-si-wss-16ch (2026-12-13)

Chip `pic_layouts/chips/ikeda2020-si-wss-16ch/` against Ikeda et al., "2 x 2 16-ch silicon photonics
wavelength-selective switch based on waveguide gratings", Opt. Express 28(18), 26861 (2020) (`references/ikeda2020/`).
GDS audited: `outputs/layout.gds` (2026-12-13 19:41), manifest and report under `outputs/lvs/`.
Pictures: Fig. 2 `img_p03_2.png` (1117 x 423 px, 4.35 um/px); Fig. 1 inset `img_p02_1.png` (823 x 890 px,
1.0159 um/px); Fig. 3 packaged die `img_p03_1.png` (1560 x 556 px, about 27 um/px on the die, estimate from the row-1
length). All px are Fig. 2 image px unless Fig. 1 or Fig. 3 is named. Crops and helper scripts: session scratchpad
folder `ikeda_fid/` (not committed); file names below. Most numbers are from the G channel (the picture is
blue-saturated, B = 250 everywhere); "contrast" = local background minus feature, G levels.

Blur reference: a single 11 um guide band (row-1 upper bus, x 184-222) reads 6.7-6.9 px FWHM, so the picture PSF is
about 6.3 px FWHM; widths below that are deconvolved estimates.

## Summary

| # | Severity | Finding |
|---|---|---|
| F1 | high | The heater leads are on Fig. 2 (thin lines, about 24 um, on a 112 um grid locked to the cell columns); all 32 are withheld as "a lead under one pixel" |
| F2 | high | The red segments are guides seen through the lead film: leads run on top of the west inner guides from the heater pads to the vertical leads; not drawn |
| F3 | medium | Column strips 2, 5 and 6 do not reach the top picture edge; drawn full height, and the withheld strip-line reason "runs past both picture edges" is wrong for them |
| F4 | medium | Dummy fill is one class of 104 um squares on a staggered 155 um grid; drawn as two colour classes of 83 um squares, 15 false squares (11 on strips), 19 missed, netlist counts differ from the GDS |
| F5 | low | Rows drawn 0.3-1.3 px (1-6 um) south of the measured guide minima |
| F6 | low | The dark band beside the C-DC is on the upper C-DC only, x -47 to +279 um of the cell; keep withheld with this specific reason |
| F7 | low | User-facing text and params.md repeat the false statements (two fill classes, leads not on the micrograph, strip about 76 um on Fig. 1) |

Counts: 2 high, 2 medium, 3 low.

## Passed checks

| Item | Result | Evidence |
|---|---|---|
| Fig. 1 scale bar | 68.91 px between half-level edges (x 237.39-306.30, rows 860-867): 1.0159 um/px; build 1.0152 (0.07 %) | profile |
| Transfer lines | bus pitch on Fig. 2 39.0 / 39.0 / 39.5 px (rows 1-3, six x samples 395-1050) vs 39.08; inner guides 21.5 px apart = 93.5 um vs 93.3 um on Fig. 1; scale 4.35 (4.33-4.37) stands | guide minima, parabolic refinement |
| Table 1 (p.3) | W1 / W2 350 / 450 nm, G 250 nm, L about 500 um (drawn 484.5, approximate value), Lambda 351-386 nm in 2-3 nm steps, dW 40 / 60 nm, Gaussian apodization: all in cells.yaml with locators | paper p.3 |
| Periods per channel | 351, 353, 356, 358, 360, 363, 365, 367, 370, 372, 374, 377, 379, 381, 384, 386 nm read again on Fig. 5 (p.5, period panel): equal | `img_p05_1.png` |
| Counts | 16 MZ, 32 C-DC, 32 heaters, 4 port polarizers + reference: netlist `stated_counts` pass; "one of two micro-heaters on each arm" (p.6) read as one heater per arm | report.md |
| Lanes end to end | I1: pol_i1 -> cells 1-6 (upper bus) -> 12-7 (lower) -> 13-16 (upper) -> pol_o1; I2: pol_i2 -> 1-6 (lower) -> 12-7 (upper) -> 13-16 (lower) -> pol_o2; 64 of 64 MZ ports connected; nesting of the row-end and bottom pairs matches the picture order I1, I2, O2, O1 | own walk over `netlist.yaml` |
| Electrical chain in the schematic | each heater e1 -> lead -> pad, e2 -> strip -> line -> pad: closed (leads, lines and pads withheld) | netlist |
| Fig. 1 cell at the inset scale | U-turns, west / east couplers, arms and pads of the built cell (r1c2 rendered with `--roi --no-grow --scale 4.2823`) coincide with the inset within about 2 um | `c10_fig1_vs_cell_blend.png` |
| Contact pad size | Fig. 1: block 28-30 um wide, 30-32 um tall plus a 6 um heater taper into the arm; drawn 28.4 x 30.5 um | `f1_mz_5x.png` |
| Contact pads on Fig. 2 | outer edges (west edge of west pads, east edge of east pads) at the arm levels of all 16 cells: picture minus drawn median -0.9 / -0.7 px (r1c5 / r2c5 upper west edges 5 px off where the strip edge interferes) | profiles |
| Polarizers | three dump legs per port on a 10x crop: 115 -> 122, 142 -> 136, 151 -> 158 px vs drawn 116.7 -> 121.4, 142.4 -> 137.0, 152.5 -> 157.4 | `c11_pol_i1_g10x.png`, `r3_polarizers_5x.png` |
| Plain words | chip.yaml, manifest, golden paths: no DevLog references, decision ids, local paths or agent words (the only grep hit was "magenta") | grep |

## Answers to the coordinator's questions

1. Faint lines: they are heater leads on the metal of the strips and fill, and the visible ones should be drawn as
   measured (F1). The six west lines (x 177, 203, 228, 255, 280, 306) end in L-turns at the inner-guide level of
   the first cell of each row and feed that cell's two west pads: 306 and 280 -> channel 1 upper and lower,
   255 and 228 -> row-2 first cell upper and lower, 203 and 177 -> channel 13 upper and lower. The other lines sit on
   a 25.84 px (112.4 um) grid locked to the cell columns.
2. Red segments: no new waveguide layer, doping or grating region. They are guide cores seen through the lead /
   strip film. Every lead or strip crossing a guide leaves one (red dots on the row-1 upper bus at x 280 and 306),
   and a lead runs on top of each west inner guide from the west pad to the vertical lead (F2). The core is right
   as drawn; the lead on top of it is missing.
3. Dark blocks: they are the contact pads plus the heater taper, merged with the coupler verticals and arm corners
   under the about 6.3 px blur. Their outer edges match the drawn pads within 1 px. The drawn sizes are right; they
   look small in the compare because the render draws 0.45 um cores where the picture shows 11 um bands.
4. Fill: one class (F4). Squares are 24 px (104 um) on a staggered grid (pitch 35.54 x 35.68 px, odd columns offset
   +12 px against even ones). The magenta / violet split is a colour gradient: square R/G rises linearly with x
   (1.58 -> 2.90, plane-fit residual sd 0.058, unimodal). Exclusion: about 8-10 um from cores and about 18 um or
   more from strips and leads; lead paths are empty of fill. 71 full squares in the window plus edge-cut partials.
5. Builder's doubts:
   - 17 um band beside the C-DC: on the upper C-DC only, cell x -47 to +279 um (F6).
   - Column strips: metal of the same family as the leads and fill. Strips 1, 3, 4 continue past the top; 2, 5, 6
     start at row 1. All six reach the bottom edge (F3).
   - Fainter bands over the other pad pair: these are leads on the grid positions col_x - 26.9 px (over the west
     pads) and col_x - 1.0 px, plus a wide L lead at the top right.
   - Thin L lines: the west leads (F1).

## Electrical regions of Fig. 2

| Region | Picture (measured) | Build | Verdict |
|---|---|---|---|
| Heater contact pads, 64 | blocks at every MZ corner, edges within 1 px of drawn | drawn (M2, VIA1) | keep |
| Heaters, 32 | Fig. 1 thin line along each arm between the pads | drawn, 3.5 um [estimate] | keep |
| Column strips, 6 | 16.7-18.3 px (73-80 um) wide; all reach y 411-418; strips 2, 5, 6 absent above row 1 | drawn y 43-419 for all | F3 |
| West leads, 6 (x 177-306) | traced top edge -> L-turn -> first cell of rows 1-3 | withheld | draw, F1 |
| Through leads (x 409, 436, 461, 487, 539, 564, 588, 797, 887) | extents in the F1 table | withheld | draw, F1 |
| Top-right leads (x 951, 978, 1004, 1030, 1056, 1082) and the wide L (x 872-980, y 43-75, vertical leg 872-893 down to row 1) | top edge to row 1 (1056 to row 2) | withheld | draw, F1 |
| Leads on the west inner guides (cols 1-4) and in the col 5 cells at x 882-893 | red segments, Fig. 1 profiles | not drawn | F2 |
| Top-left dark block (x 322-387, y 43-63) and wider bands at x 562-578, 613-665, 671-696, 778-803 | same colour family (dG -30 to -50) | not drawn | trace with F1, draw what resolves |
| Bond pads | not on Fig. 2; Fig. 3 shows two rows of about 35-37 pads on the top and bottom die edges, about 800 um beyond the Fig. 2 window | withheld | keep, cite Fig. 3 in the reason |
| Dark band beside the upper C-DC | Fig. 1 only, layer unknown | not drawn | keep withheld, F6 |

## Findings

### F1 (high) Heater leads are on the picture and are withheld under a false reason

The build withholds all 32 own-end leads (`lead_chNN_hu/hl`) with the reason "the pad is under 7 px, a lead under
one pixel" and calls the background lines "layer and role not identified". The picture shows the leads.

Evidence:
- Lead width:
  - Fig. 1 has three narrow vertical bands of the strip colour, each crossing the cell: B1 at x 222.5-246.4
    (24 um), B3 at 553.6-577.3 (24 um) and B4 at 664-688.5 (24.5 um), half-level G at y 600-612.
  - Fig. 2 lines read 7.3-7.7 px FWHM against 6.7-6.9 px for an 11 um guide band, so 4-5.5 px (17-24 um), with
    contrast 28-40 G. A sub-pixel line would read at the PSF width with a fraction of that contrast.
  - Crops: `f1_inset_g.png`, `c1_left_L_g4x.png`.
- Same material as the strips and the fill. In the top band and between rows, line minus background is
  dR -13 to -19, dG -28 to -40 at x < 560 and dR +21 at x 1004. Strips read dR -23 / +7 to +11, dG -38 to -51; fill
  dR -15 to -21 / +10 to +13, dG -25 to -35. All three change colour sign along the same left-right gradient.
  - Fig. 3 (p.3) shows two rows of about 35-37 bond pads on the top and bottom die edges. Dense lead fans run from
    them toward the circuit, with nested L traces like Fig. 2's, in the colour of the fill squares.
  - Crops: `f3_die_upper_5x.png`, `f3_die_lower_5x.png`, `f3_toppads_6x.png`.
- Lead grid. In the top band (y 46-56) the thin lines sit at 177, 203, 228, 255, 280, 306, 409, 436, 461, 487, 539,
  588, 951, 978, 1004, 1030, 1056 and 1082 px, at 25.6-25.9 px spacing. The cell pitch is 129.2 px = 5 x 25.84, and
  every line falls within 2 px of x = col_x + {-52.7, -26.9, -1.0, +24.8, +50.6} px. Fig. 1's B1, B3 and B4 sit at
  -52.7, +24.8 and +50.6 in the same cell frame.
- Traced extents: thin-line minima, width under 9 px, per 6-row slab (`thin_line_map.txt`), checked on 4-8x crops
  (`c4_left_g.png`, `c12_lead_trace_overlay_2x.png`, `c13_r1c1_west_leads_g8x.png`).

| x px | runs y px | ends at |
|---|---|---|
| 306 | top edge - 89 | row-1 first cell (channel 1), upper inner guide, joins the red segment to the upper west pad |
| 280 | top edge - about 107, then east at y about 107 to x 299 | channel 1 lower inner guide, lower west pad |
| 255 | top edge - 197, L east to x 286 | row-2 first cell, upper inner guide (196.9) |
| 228 | top edge - 218, L east to x 286 | row-2 first cell, lower inner guide (218.6) |
| 203 | top edge - 304, L east to x 286 | channel 13, upper inner guide (304.5) |
| 177 | top edge - 326, L east to x 286 | channel 13, lower inner guide (326.3) |
| 409, 436 | top edge - 176 / 218 | row 2 (crosses row 1 at cols 1 / 2) |
| 461 | top edge - row 1 | row 1, col 2 west pad position |
| 487 | top edge - row 1 (strip 2 absent above row 1, F3), faint below | row 1 col 2 east pads |
| 539 | top edge - 326 | row 3 |
| 564 | 230-290 | between rows 2 and 3 only |
| 588 | top edge - row 1 (weak, contrast 16-18) | row 1 col 3 |
| 797 | top edge - bottom of the picture (contrast 12-14, 73-79 % of rows) | crosses all rows |
| 887 | gap 1-2 (contrast 24), continues faintly below | leg of the top-right wide L |
| 951, 978, 1004, 1030, 1082 | top edge - row-1 upper bus | row-1 col 6 cell |
| 1056 | top edge - 188 | row 2 col 6 |

- No thin line crosses y 342-418: the own leads of this picture all go to the top pad row. The bottom edge carries
  only the six strips.
- The fill avoids the lead paths. Empty grid nodes with no core within 20 um and no strip within 10 um lie on the
  lines (nodes at x 186, 222, 257, 399, 541, 897).

Fix:
- Draw each traced lead on M2 (the strip metal) at 24 um width [measured: Fig. 1 B1 / B3 / B4, p.2; Fig. 2 FWHM
  deconvolved 17-24 um]. Use the measured x (on the 25.84 px grid) and the measured end rows, with the L-turns at
  the inner-guide levels.
- Run the west leads of channel 1, the row-2 first cell and channel 13 along their inner guides to the west pads (F2).
- Give each drawn lead its heater's net, and make `lead_chNN_*` drawn instances (exact) where traced.
- Withhold only what the picture cannot separate from the guides inside the rows, naming the cell and the segment.
  Keep the pads withheld with the reason "pad rows at the top and bottom die edges (Fig. 3 p.3), outside Fig. 2".
- Map the remaining 26 own-end leads to their cells by tracing the grid lines through the rows on 6-8x G crops. A
  lead whose cell cannot be identified is drawn up to where it disappears, with its end stated.

### F2 (high) The red segments are leads lying on the inner guides; draw them as metal, not as a guide change

Evidence:
- Fig. 1, west inner guides: the guide centre is red from x 224 to about 315 (R 255, G 53 at y 688-690, upper; same
  on the lower guide at y 781-784). Unheated guide centres read R 49-68, G 68-85 (x 620, 700).
  - The upper red segment meets B1 at x 222-246. B1 is present above the upper bus (G 110-130) and between the bus
    and the upper inner guide (G 107-117), and absent between the inner guides (G 205-220 at y 704-766).
  - So the upper west pad's lead runs along the upper inner guide to B1 and up. The lower one runs west into a
    pink region (x 121-228, from the lower inner guide downward).
- Fig. 1, east inner guides: red only at x 473-542, 557-575 and 668-683, exactly under B2 (443-546), B3 and B4.
- Fig. 2:
  - Channel 1 (`c2_cell_r1c1_rgb6x.png`, `c13_r1c1_west_leads_rgb8x.png`): red on both west inner guides from x 299.5
    to the west pads at 320, and red dots where leads 280 and 306 cross the upper bus (x 280, 306, y 79).
  - Column 5 (`c2_cell_r1c5_rgb6x.png`): red only under strip 5 (831-849) and under lead 887 (882-893).
- Fig. 2 shows the same on every col 1-4 cell's west inner guides and under every strip and lead crossing. Red
  therefore marks the guide under the lead film. It is not a doping, waveguide-layer or grating region; the C-DC
  gratings are on the buses.

Fix:
- Keep the cores as drawn.
- Add the own-end lead segment of each cols 1-4 heater: M2 on top of its west inner guide, from the west pad to the
  cell's west end or to the vertical lead (Fig. 1: pad at cell x 97.9 um, red to x 3.5 um; width up to the 11 um
  band, take 10 um [estimate: under the band width, Fig. 1]). Add the cols 5-6 equivalents where the picture shows
  them (red at x 882-893 in column 5).
- Give M2 the `over_core:` reason "leads run on the west inner guides (red segments, Fig. 1 p.2, Fig. 2 p.3)".

### F3 (medium) Strips 2, 5, 6 stop at row 1; all six reach the bottom edge

Evidence (strip interior against the 80th percentile of 14 px flanks on each side, G, y 46-72):

| Strip | Interior | Flanks | Above row 1 |
|---|---|---|---|
| 2 (486-503) | 128 | 143 / 90 | absent |
| 5 (831-849) | 117 | 121 / 114 | absent |
| 6 (960-978) | 90 | 88 / 95 | absent; only leads 951 / 978 |
| 1 | 79 | 93 / 130 | present |
| 3 | 85 | 140 / 90 | present |
| 4 | 77 | 129 / 124 | present |

- Along the strip centre, strip 2 reads 137-139 (background) from y 47 to 67, then the bus. Below row 1 every strip
  reads 50-75, down to y 411-418, contrast 34-46.
- The withheld lines `line_c2/c5/c6` give the reason "the strip runs past both picture edges", which is false.
- Fig. 3 shows about six wide lines rising from the bottom pad row.

Fix:
- End strips 2, 5 and 6 at the north edge of the row-1 pads they cover (y about 78 px).
- Reword the strip-line reasons: strips 1-6 leave the picture at the bottom edge toward the bottom pad row (Fig. 3
  p.3); strips 1, 3, 4 also leave at the top.
- Strip widths 16.7-18.3 px stand (Fig. 1's B2 is 101 um wide, x 444-545, with a lighter east third 514-545; it may
  be a strip with an adjacent lead, so take the Fig. 2 widths).

### F4 (medium) Dummy fill: one class, wrong size, false and missed squares

Evidence:
- Size: FWHM of isolated squares is 23.5-25.3 px in x and 22.3-24.5 px in y, so 24 px (104 um, range 102-107). The
  build draws 19 px (82.65 um; `side_px` 19.0).
- Grid: columns at x = 221.5 + 35.54 k px. Even k: y = 134.96 + 35.68 j; odd k: y = 147.0 + 35.68 j. Every detected
  square sits on a node (`c8_fill_detect_3x_0.png`, `c8_fill_detect_3x_1.png`).
  - 71 full squares in the window: 67 by the four-side test, 3 more by eye (x 150 y 349; x 1074 y 349 and 385), and
    1 under the "13" label (x 328 y 254). Partial squares are cut by the top, bottom and right edges.
- One class: square R/G follows the x position across the picture. Plane fit R/G = 0.00132 x + 1.30, residual sd
  0.058, unimodal histogram. Strips and leads show the same sign change of dR.
- Build vs picture:
  - 52 of the 67 drawn squares lie on a picture square, at a mean offset of 3.7 px (max 8.2 px, 36 um).
  - 15 drawn squares are on no square. Eleven of them sit on strips: x 367 / 368 / 364, 495 / 496, 621 / 624, 751
    / 752, 839 and 969. The strip G is uniform along y, with no square there. The others are (571, 152.5) on the
    562-578 band and (257.5, 192.0) on the row-2 bus.
  - 19 picture squares are not drawn, among them (790, 135 / 171 / 242 / 349 / 385), (719, 278 / 349 / 385), (648,
    349 / 385), (932 / 1003 / 1074, 242) and (150, 242 / 349).
- Count drift: the netlist `count` is 35 / 34 and params.md says 35 + 34, while the GDS holds 34 / 33 squares.
- `build.py` allows squares on strips ("other layer"). The picture shows none there.
- Exclusion: present squares come within 8-10 um of a drawn core and 18 um of M2. Nodes on leads are empty (F1).

Fix:
- Replace measure.py's colour classes with the grid: one square per occupied node, 104 um side.
- Put all fill on one layer and say in layers.yaml why one (the two colours are a gradient: the plane fit above).
- Make the netlist count equal the drawn count.
- Draw partial squares at the edges clipped to the window, or withhold them with that reason.
- The skill text says "draw at least two classes". The picture shows one fill class (the second metal family is the
  leads and strips), so the coordinator should rule.

### F5 (low) Rows drawn about 1 px south of the guide minima

Evidence:
- Measured G minima at x 395-1050, parabolic refinement:
  - row 1: 79.4-79.7 / 88.1-88.8 / 109.5-110.7 / 118.6-118.8
  - row 2: 187.1-187.8 / 195.5-196.8 / 217.9-218.5 / 226.2-227.0
  - row 3: 294.5-295.0 / 303.7-303.9 / 325.4-325.7 / 334.0-334.7
- Drawn: 80.7 / 89.4 / 110.8 / 119.4, 188.4 / 197.0 / 218.5 / 227.1, 296.1 / 304.7 / 326.1 / 334.8.
- Offsets 0.3-1.3 px (1-6 um), largest on the upper buses. The x samples avoid the dark band of F6.

Fix: re-measure `row_y` as the mean of the four guide minima per row (not band half-level midpoints) and shift by
-0.7 to -1.0 px; recheck the polarizer y on the same method.

### F6 (low) The dark band beside the C-DC: upper C-DC only, measured extent

Evidence:
- Fig. 1, upper C-DC: at x 300 and 420 the band spans y 630-659 (G 16-60). At x 160, 600 and 700 it spans y
  640-662, the normal C-DC band. So it adds 10 um on the outer (north) side.
- Along y 636-648 it is dark (G under 45) from x 174 to about 495, that is cell x -47 to +279 um, lighter where B1
  crosses (x 225-243).
- The lower C-DC has no such band (profiles at x 160-600, y 800-845).
- On Fig. 2 it cannot be separated from the bus and the inner guide 9 px below.

Fix: keep it withheld; replace the params.md doubt with this measurement ("north side of the upper C-DC only, cell x
-47 to +279 um, 10 um wide, layer not identified, Fig. 1 p.2").

### F7 (low) User-facing text and params.md carry the false statements

Evidence:
- chip.yaml attribution: "two classes of dummy fill" and "the edge couplers, heater leads and bond pads, which are
  not on the micrograph".
- Netlist: category `trace` "heater leads and strip lines (not drawn)", block `field` "squares of two colour
  classes", instance names "magenta / violet colour class".
- Manifest: withheld reasons "a lead under one pixel".
- params.md: "Fill" rows; "Not drawn" rows; the Fig. 1 strip "about 76 um" (measured 101 um, F3); the column-strip
  row "the full height of the photograph".

Fix: rewrite with F1-F4. Leads are drawn where traced, pads stay withheld (Fig. 3), fill is one class of 104 um
squares.

## Crops and scripts (session scratchpad `ikeda_fid/`)

- Figures:
  - Full-picture views: `f2_full_g.png`, `f2_full_hpG.png`, `r0_die_compare.png`
  - Leads: `c1_left_L_g4x.png`, `c4_left_g.png`, `c4_mid_g.png`, `c4_right_g.png`, `c5_top_[a-d]_g4x.png`,
    `c9_top_*_g4x.png`, `c12_lead_trace_overlay_2x.png`, `c13_r1c1_west_leads_[g|rgb]8x.png`
  - Cells and pads: `c2_cell_r1c1_rgb6x.png`, `c2_cell_r1c5_rgb6x.png`, `r1_cell_r1c1_6x.png`,
    `c10_fig1_vs_cell_blend.png`, `f1_inset_[rgb|g|stretch].png`, `f1_mz_5x.png`
  - Fill: `c7_fill_grid_overlay_3x_[01].png`, `c8_fill_detect_3x_[01].png`
  - Fig. 3: `f3_die_upper_5x.png`, `f3_die_lower_5x.png`, `f3_toppads_6x.png`, `f3_botpads_6x.png`
  - Polarizers: `c11_pol_i1_g10x.png`, `r3_polarizers_5x.png`
- Scripts: `crop.py`, `hp.py`, `prof.py`, `bands.py`, `busw.py`, `fill2.py`, `grid3.py`, `leadfig.py`
- Data: `grid3_nodes.json`, `thin_line_map.txt`
