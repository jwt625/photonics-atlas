# Fidelity audit: gehl2017-si-awg-1ghz (skill step j, fidelity lens)

Date 2026-12-12 (run into 2026-12-13). Fresh context, read-only. Chip `pic_layouts/chips/gehl2017-si-awg-1ghz/`,
paper Gehl et al., Opt. Express 25, 6320 (2017), `references/gehl2017/`. Built GDS `outputs/layout.gds` (build log
of 2026-12-12 23:45). Picture: `img_p03_1.png` (1512 x 1156 px), all px below are image px of that file.
Figures made for this audit (all looked at): `<chip>/.scratch/audit_fidelity/*.png`, named per finding. Numbers come
from short numpy / klayout reads of the picture and the GDS (no scripts kept).

## Summary

| # | Severity | Finding |
|---|---|---|
| F1 | high | Signal traces run vertically through the column interior and through the dark triangles between the wedge pairs; the picture shows no metal there |
| F2 | high | The column rims are drawn as the two common ground traces; the picture does not resolve them as metal (they behave like the switchback inner-bend columns) |
| F3 | high | The four metal wedges and the pad risers are not drawn as seen; the "fine comb" withheld entry has wrong numbers and is the pad risers |
| F4 | medium | Picture is tilted about 0.47 deg clockwise; `rotation_deg` is 0 and the column edges are constant x |
| F5 | medium | Shortest switchback drawn 81 um; die (with the tilt) and inset (d) both give 126 um |
| F6 | medium | Input lane bundle is visible 8-10 px left of the drawn lanes; the mirrored input star follows the wrong x |
| F7 | low | Phase-shifter ground leads drawn 1.7-2.3 px off the rib row; the bright row metal lies on the row |
| F8 | low | Scale: 22.22 um/px confirmed; evidence lines and two locators / arithmetic to correct |
| F9 | low | Arm numbering is paper-backed (Fig. 6(b), p.11), not only assumed |
| F10 | low | Star-coupler fans drawn as straight radial lines; inset (c) shows curved fans |
| F11 | low | Schematic root: input and output edge couplers lumped in one block right of the output star |
| F12 | low | User-facing manifest text: false precision, a bracket tag, an unsupported "wire bonds land" claim |

Checked and found consistent: counts (35 arms, 35 phase shifters, 70 switchbacks, 2 stars, 22 edge couplers, 11 x
1 GHz) against p.3-4; star-to-star chain for every arm and ec_in -> sc_in -> arm -> sc_out -> ec_out in
netlist.yaml (`sc_in.oaNN -> wg_in -> sb_l -> rib_l -> ps -> rib_r -> sb_r -> wg_out -> sc_out`); switchback band
positions against the picture at 1:1 (outer stair edge within 1-1.7 px at x 627-640, y 440-530); insets (b), (c)
aperture and slab, (e) against their cells at the inset scales; pad rows (IoU 1.00); 2 mm bar re-measured.

## Coordinator questions

### Q1. Scale: 22.22 um/px is the one the evidence supports (keep it)

- 2 mm bar: raster overlay, crisp grey-127 rectangle with no anti-aliasing, half-intensity edges x 67.5 and 163.5 px
  = 96.0 px, rows 743-754 -> 20.83 um/px. `pdfscale --page 3 --image-name img_p03_1.png`: 0 vector lines over the
  image, so there is no hidden vector bar. Inset bars re-measured: (b) 55, (c) 48, (d) 71, (e) 59 px.
- p.5 wording (OE p.6324): "Additionally, achieving 1 GHz channel spacing requires quite long optical path lengths.
  The longest path length on this chip is approximately 17.4 cm." "On this chip", not "longest arm"; it is a physical
  length (an optical path of 17.4 cm would mean a 5-7 cm arm and a die near 4 mm wide, against the stated 9 x 12 mm
  footprint). Whether it includes the I/O routes is not stated; those add about 1-4 mm (1-2 %), inside the
  17.0-17.8 cm interval already used. The length is dominated by measured px: 17 passes x (206.7 + 209.7 px) of the
  top arm's two switchbacks = 157 mm at 22.22 um/px, so 17.4 cm cannot be met near 20.8 um/px (16.3 cm).
- Not stated by the paper: FSR, diffraction order, group index, length increment. p.5 says silicon waveguides are
  "~2.5 times shorter than silica" owing to the group index, which implies n_g about 3.7 [estimate]. Per-row length
  change from the measured stairs: 17 x (5.985 + 6.079) px + lane change 3.24 + 3.15 px = 211.5 px = 4.70 mm at
  22.22 um/px, near the build's fitted dL 4654 um. FSR = c / (n_g dL) = 16.1-17.4 GHz (n_g 3.7-4.0) at 22.22, 17.0-18.6
  GHz at 20.83. Fig. 8(a) p.12: no channel repeats within the plotted 1545.00-1545.14 nm window, so FSR > about
  0.11 nm (14 GHz). Both scales pass; the FSR does not discriminate.
- Arm-pitch floor holds and is the strongest independent line: pass pitch = 2 r = 12 um for r = 6 um (p.4, Fig. 1(e));
  inset (e) 12.06 um, inset (d) 12.26 um (17 passes over 278.5 px at 0.7042 um/px). One stack = 16 pitches + 1 um core
  = 193.96 um; arm pitch 9.22888 px -> floor 21.02 um/px with zero gap (scale.yaml says 193 um / 20.9; fix the
  arithmetic). At 20.83 um/px the arms are 192.2 um apart: neighbouring 1 um guides would overlap.
- Additional consistency lines (add to `scale.yaml evidence`): (a) 17 passes x 12.06 um = 205.0 um = 9.229 px x 22.21:
  at the chosen scale the switchback field is one uniform 12 um pass grid; (b) inset (d) width 126.3 um against the
  measured 5.7 px of the shortest stair (F5) -> 22.2 um/px (weak, +-0.7 px -> 19.9-25.0); (c) 12 mm footprint width
  against the 531.6 px optical extent -> 22.6.
- Ruling: keep 22.2188 um/px, range 21.71-22.73; the bar is a conflicting line (6.3 % low), probably drawn for another
  magnification. Correct params.md "Bend radius 6 um [paper: p.5]" to p.4 (OE p.6323) and Fig. 1(e) p.3.

### Q2. Metal routing: see F1-F3 (all high)

Short answer: the picture excludes metal in the column interior and in the dark triangles; it shows metal on each rib
row from the phase-shifter step to one column edge, four filled wedges whose bases sit on the outermost rib rows and
straddle the column corners, and pad-width risers under the pads. The rims are not resolved as metal. The only path
between the row metal and the wedges that the picture does not exclude runs along the column edges, so the traces run
as bundles along the column edges into the wedges at the column corners; that segment is an inference, not a
measurement.

### Q3. Inset (d), input star, arm numbering, row-17 clamp

- Inset (d) 126 um vs 81 um drawn: the die agrees with the inset once the tilt is read (F5); fix the solve, not the
  inset.
- Input star by mirroring: the input lane bundle is visible and sits 8-10 px further left (F6); place the star under it.
- Arm numbering: paper-backed (F9).
- Row 17 (phase shifter 18) clamp of 1.37 px (30 um): acceptable. It is 1.3x the step-fit rms (1.09 px); with the
  tilt (F4) the local left column edge at row 17 is about 501.3 px, so the measured step (about 504.1 px) sits inside
  the 121 um slab taper. Keep the clamp; record it in placement.yaml as a deviation, and remove the "[assumed]" tag
  from the manifest text (F12).

## Findings

### F1 (high) Vertical signal traces through the column interior and the dark triangles

Evidence:
- `col_mid_8x.png` (enhanced, x 485-630, y 300-360), `col_bottom_6x.png` (x 490-625, y 395-470): horizontal row lines
  only, no vertical line inside the column.
- Inter-row gap profile (3 px around each gap centre, rows 1-8 and 26-33): flat 73-81 grey from x 504 to 612 (top)
  and 90-100 (bottom); no peak at the 5.6 px pitch of the build's traces.
- Phase-locked test at the 16 build trace positions (`tr_a*` vertical edges at x 506.8-600.7, read from the GDS),
  gaps of rows 0-3: on-trace minus +-2-3 px neighbours = +0.65 +- 2.17 grey (n = 64, standard error 0.27). The row
  metal of the same column adds +25-30 grey over the dim part of its own row and rows are +87 grey over the gaps. A
  trace of a tenth of that contrast would have been seen.
- Dark triangles (no pixel above 200 grey, wedge extent table): top x 503-604 at y 204 narrowing to the apex at
  (561-564, 188); bottom x 508-597 at y 517 narrowing to about (548-560, 532). The build runs 18 traces through the top
  one and 17 through the bottom one (`cmp_top_wedges_4x.png`, `cmp_bot_wedges_4x.png`, `cmp_col_bottom_4x.png`).
Fix: remove the vertical column-interior runs. Route each signal from its phase shifter along its own row to the
column edge the bright row metal shows (rows 0-17 east, rows 18-34 west), then along that column edge to the wedge at
the column corner, tagged `[assumed: the picture excludes the column interior and the dark triangles; the edge runs
are below the resolution]`. Keep both dark triangles empty.

### F2 (high) Rims drawn as common ground traces; not resolved as metal

Evidence:
- Rim peaks per row (3 px gap bands): left x 500 -> 497, right x 617 -> 614 from row 0 to row 32, peak 159-199 grey
  against the adjacent switchback field 139-192: 10-25 grey above the pink field, while pads and wedges saturate
  (255). Both rims are present on every row on both sides; the paper's ground traces are one per group (p.9) and the
  build draws them on one half each (params open point 5 already notes the mismatch).
- Bottom-right corner: the rim is as bright there (row 32: 196 vs column 91 grey) as elsewhere, but inset (d)
  (callout circle at about (617, 510), the shortest switchback at this corner) shows only the switchback's inner bends
  next to the column, no metal (`.scratch/fig/inset_d.png`, `cmp_br_corner_8x.png`).
- The rims sit on the switchback inner bends (all 70 switchbacks end at the column edges); the dense bend column is
  the natural source of a thin bright line, as the dense passes make the pink field.
Fix: rename and re-tag `gnd_lo` / `gnd_hi` routes: the paper fixes that two common ground traces exist (p.9), the
picture does not fix their path. Draw them along the column edges with `[assumed: path not resolved; rims coincide
with the switchback inner bends]`, or withhold the bus geometry with that reason and keep the netlist connection. Do
not cite the rims as `[measured]` ground traces in placement.yaml `gnd_bus_px` or chip.yaml.

### F3 (high) Wedges and pad risers not drawn as seen; "fine comb" is the risers

Evidence:
- Wedges are filled, saturated triangles (`top_wedge_right_raw_10x.png`, `top_wedge_left_raw_10x.png`,
  `bot_left_raw_9x.png`, `bot_right_raw_9x.png`). Vertices (px, +-1): top-left (433, 204), (503, 204), (561, 188);
  top-right (564, 188), (604, 204), (669, 204); bottom-left (442, 517), (508, 517), (548, 533); bottom-right
  (597, 517), (663, 517), (about 560, 530). The bases lie on rib rows 0 (203.3) and 34 (517.1) and straddle the
  column corners (501.6 / 614.0); apexes at the pad-row centre (top pad 12, x 562). Saturated cores per row: top-left
  y 190 x 529-549, y 196 x 494-527, y 202 x 453-512; bottom-left y 517 x 454-510, y 523 x 486-525, y 529 x 523-539.
- The build (`cmp_top_wedges_4x.png`) draws one thin track per pad on levels y 188-200, a staircase whose outer tracks
  run over the dark gap above the wedge edges (dark on the picture) and leave the triangle interiors empty.
- Fine stripes: FFT period 6.71 px (top-left, x 432-500, y 190-201), 6.85 px (top-right, x 640-700, y 192-201), 6.64
  px (bottom-left, x 440-520, y 527-533), against `pad_comb` "about 4.4 px pitch ... top-left, x 430-500". The stripes
  come in pairs at pad centre +-3.3 px (top: 423/430 around pad 2 at 426.4, 437/443 around 440.1, 450/456 around
  453.4, 464/471 around 467.1; bottom: 453/457 around 454.4, 465/470 around 467.8, 478/484 around 481.4, 492/496
  around 495.1): the two edges of a pad-width (about 6.6 px, 147 um) lead from each pad to the wedge edge, at both pad
  rows. `top_left_stripes_12x.png`.
Fix: draw pad-width risers `[measured]` from each connected pad to the wedge's outer edge; draw the wedge as the track
bundle filling the measured triangle (tracks inside it only, none across the dark gaps); delete `pad_comb` from the
withheld list (or, if kept, correct pitch, sides and identity). The pad assignment (top pads 2-20, bottom 1-18) stays
consistent with the riser pairs (pad 2 top has one).

### F4 (medium) Picture tilt about 0.47 deg clockwise not modelled

Evidence: rib-row centroid at x 597-612 minus at x 503-520: +0.70 +- 0.39 px over 31 rows (0.43 deg). Column
half-intensity edges, row 1 -> row 30 (268 px apart): left 502.40 -> 500.03, right 614.90 -> 612.35 (0.51 / 0.55 deg).
Both say the content is turned about 0.47 deg clockwise on screen. `scale.yaml` has no `rotation_deg`; placement uses
constant column edges 501.61 / 614.03 and horizontal rows.
Fix: set `rotation_deg` (about 0.47 deg, sign per chipcfg; or `tiles deskew` and re-measure), then re-run measure.py.
Expected effect: column edges within 0.3 px on every row, F5 resolved, the stair fits lose part of their quadratic.

### F5 (medium) Shortest switchback drawn 81 um; die and inset (d) give 126 um

Evidence: band above row 34 (y 510-515): bright from x 611.9 to 617.6 (half-intensity) = 5.7 px = 126 um at 22.22
um/px; inset (d) = 126.3 um. The build uses the constant inner edge 614.03 (raw stair 4.9 px) and the exact-increment
solve then narrows the bend set to 81.3 um outer extent (`sb_r_a01` x 614.03-617.69). Bands above rows 30-33 end at
642.6, 636.6, 630.5, 624.6 px, matching the drawn outer stair within 1 px.
Fix: with F4, take the inner edges per row; impose the inset (d) width on the shortest right switchback as an end
condition of the length solve; report the residual. Drop "inset (d) may come from another die" from params.md.

### F6 (medium) Input lane bundle measured 8-10 px left of the drawn lanes; input star x

Evidence: column profiles relative to the local background, `cmp_left_lanes_5x.png`: a band +6 to +11 grey, FWHM about
6 px, centred x 287 (y 230-380), 286 (380-450), 285 (450-510), present at y 195-230 and 505-520, absent above the
top row (y 160-190) and below y 520: the 35-guide input bundle (175 um wide at 5 um pitch, not sub-pixel as a band).
Drawn lanes x 293.6-301. The right band, centred x 828 (826-830), matches the drawn output lanes (823-831).
Fix: place the input lanes on the measured band `[measured]` and the input star under it (x about 285-289 for the
array face, y as now); keep the lane pitch `[assumed]`. Update the params.md lane row ("sub-pixel") and the
`sc_in` source.

### F7 (low) Ground leads drawn off the rib row

Evidence: bright-part minus dim-part centroid of the same row: +0.39 +- 0.10 px (rows 2-15), -0.49 +- 0.33 px (rows
19-32); the tilt alone gives about +-0.37 px, so the row metal lies on the rib row within 0.1-0.2 px. Build: row 25 at
x 555.5 has the rib at y 434.05 px and the lead at 435.79-436.36 px (1.7-2.3 px off), visible in
`cmp_col_bottom_4x.png`.
Fix: run the long lead along the row line (or state why the cell forbids it and tag the offset `[assumed]`).

### F8 (low) Scale documentation

Fix in `scale.yaml` / params.md / chip.yaml: stack = 193.96 um (not 193), floor 21.02 um/px; add the pass-grid,
inset (d) and FSR lines of Q1 as consistency lines; quote the p.5 sentence and the physical-length reading; bend
radius locator p.4 (OE p.6323) and Fig. 1(e) p.3, not p.5; FSR row: n_g about 3.7 implied by p.5 "~2.5 times
shorter than silica" `[estimate]`, FSR lower bound about 14 GHz from Fig. 8(a) p.12.

### F9 (low) Arm numbering is paper-backed

Evidence: p.11 (OE p.6330) "A variation in the temperature ... creates a phase shift in each waveguide proportional to
the length of the waveguide. This results in a linearly increasing phase across the 35 waveguides"; Fig. 6(b) p.10:
relative to waveguide 18, cross-talk terms are negative for waveguides 1-17 and positive up to about +10 rad for
19-35. So length increases with waveguide number: 35 is the longest arm, the top row (widest switchbacks). With the
p.9 groups (1-17, 18-35) and the 18-row top group this fixes the mapping.
Fix: change the arm-numbering tag in params.md / placement.yaml / netlist from `[assumed]` to `[paper: p.11; p.10
Fig. 6(b)]` plus the measured row order.

### F10 (low) Star-coupler fans

Evidence: `.scratch/fig/inset_c.png` (1.0417 um/px): the 11 I/O guides first spread then converge into the aperture
(vase outline), and the 35-guide array fan flares concave above the slab; the cell draws straight radial lines
(apertures and slab length coincide).
Fix: draw the fans with smooth S-bends to the inset outline, or note in the cell docstring that the fan shape is
simplified.

### F11 (low) Schematic: edge couplers lumped at the far right

Evidence: `.scratch/sch/sch.png`: one "Edge couplers" block (22) right of the output star; the input star's x11 link
crosses the whole view to it, so the input chain reads right to left.
Fix: two blocks, "Input edge couplers" left of the input star and "Output edge couplers" right of the output star.

### F12 (low) User-facing manifest text

Evidence (outputs/lvs/...lvs.json):
- arm descs "17.4000 cm", "16.9346 cm": four decimals on a length that carries +-2.3 % from the scale. Use 3
  significant digits.
- `ps_a18` desc ends "Shifted 30 um east of the measured step so the doped strips clear the slab taper [assumed]."
  Drop the bracket tag (keep it in the netlist source).
- `pad_outlines` note says the dashed lines are "where the wire bonds land". The bright blobs above the pads are
  scattered in y (141-163 px), as highlights on the bond loops would be, and each pad square shows bright marks inside
  (`top_area_raw_4x.png`, `top_bonds_raw_10x.png`); where the bonds land is not shown. Reword to what is seen.
- `pad_comb` note: see F3.
No internal ids, script names, DevLog references or emoji found in chip.yaml or the manifest names.

## Electrical regions of the die

| Region | Picture | Build | Status |
|---|---|---|---|
| Top pad row, 20 pads, y 175-186 | pads with bright bond marks | drawn, IoU 1.00 | ok |
| Bottom pad row, 20 pads, y 534-546 | same | drawn | ok |
| Dashed lines y 157/167 and 552/563 | identity not resolved | withheld | ok, reason to reword (F12) |
| Pad risers, top and bottom | pad-width strips, edge pairs at 6.6-6.9 px | thin 12.6 um risers, staircase lengths; stripes withheld as "comb" | F3 |
| Four wedges | filled triangles, bases on rows 0 / 34 | thin track staircase | F3 |
| Dark triangles between the wedge pairs | no metal | 18 + 17 traces cross them | F1 |
| Column interior | no vertical metal | 35 vertical signal traces | F1 |
| Column rims | thin bright lines on both edges, full height | ground buses, one half each | F2 |
| Row metal, phase shifter to column edge | on the rib row, east for rows 0-17, west for 18-34 | ground leads, 1.7-2.3 px off the row | F7 |
| Phase-shifter contacts, U trace, leads | inset (b) | drawn per inset (b) | ok |
| Wire bonds, breakout board | off chip | not drawn | ok |
