---
title: "Fidelity audit: guo2017a-si-16x16-dr-mzi-switch"
date: 2026-12-18
mode: fresh-context, read-only (skill step j, fidelity lens)
---

# Fidelity audit: guo2017a-si-16x16-dr-mzi-switch (2026-12-18)

Chip `pic_layouts/chips/guo2017a-si-16x16-dr-mzi-switch/`. Sources: Z. Guo, L. Lu, L. Zhou, L. Shen, J. Chen, J. Lightwave Technol. 36, 225-232
(2018), `references/guo2017a/` (PDF p.1-8 = journal p.225-232); companion L. Shen et al., Opt. Express 27, 16945 (2019), `references/shen2019a/`
(same chip, PDF pages). Audited: `outputs/layout.gds`, `outputs/lvs/` (manifest, report), `netlist.yaml`, `netlist_gen.py`, `config/`, `cells/`,
`blocks/`, `build.py`, `params.md`, `chip.yaml`. Nothing rebuilt or edited.

Frame: picture px = px of `references/fig4a.png` (top 940 px of `img_p04_2.png`, 2050 x 940); scale 5.377 um/px as built. Measurements on raw
grey and on a purple channel ((R + B) / 2 - G, which separates the silicon guides from the aluminium) with half-level widths on 10x interpolated
profiles; crops 2-8x (`enhance`, `render --compare`). Helpers and renders in the session scratchpad only.

## Verdict

Not accepted: two high findings. Element placement, element identity, all stated counts, the stage order and the optical lanes in the netlist are
right. The two dominant visible feature classes of the die are not drawn under reasons the picture contradicts: the 280 aluminium leads from the seven
element columns to the edge pads (C1, F1; every pad has 0 connections, so no electrical chain reaches a pad), and the stage-link and coupler guides
that run as single resolved lines in the fill-free fields between the fans (F2). C2: the 5.377 um/px isotropic scale stands; the printed 12.1 mm x 4.6
mm is the full die, which extends past the photographed area (Fig. 4(b)); the "conflict" wording must change (F3). No two-axis correction.

| Id | Severity | Finding |
|---|---|---|
| F1 | high | C1: the 280 element leads and their fans to the pads, the die-edge metal band and its leads are visible and withheld; no pad is connected |
| F2 | high | Stage-link guides resolved as 16 single lines in the open fields (A to C, G to E), withheld as "bands"; coupler bundle bands also drawable |
| F3 | medium | C2: scale 5.377 um/px confirmed (isotropic, fibre pitch); 12.1 x 4.6 mm is the whole die, larger than the photograph; texts call it a conflict |
| F4 | medium | Element port separation assumed 55 um; the guide pairs at the columns measure 8 px = 43 um |
| F5 | medium | Test-structure leads withheld though visible: 17 leads from the pad line below the couplers to the dark band, the riser of the long line |
| F6 | low | The dark rectangle drawn north of column B is the empty inner gap of its fan (fill visible); the same gap at C, D, E, F is not drawn |
| F7 | low | Reference loops: the west loop is seen (x 560-588 px); the east one lies under the authors' red box edge; tag it as stated, not seen |
| F8 | low | Edge-pad count: 175 in `params.md`, 174 in the 280 fan reasons; the SE corner 4-pad cluster round a small device is a test structure |
| F9 | low | PIN-ring side: the picture supports the builder's choice (lead at 435.2 px, none at 271 px on column B); retag `[assumed]` to `[measured]` |
| F10 | low | Dummy fill (checker tiles on most of the die, absent in the guide fields) neither drawn nor listed as withheld |

## Electrical regions of the die

| Region (picture px) | On the picture | Drawn |
|---|---|---|
| 175 edge pads, rows t1 / t2 / b1 / b2 / l1 / l2 / r1 / r2 | bright squares, one lead each | pads drawn, no lead, no port (F1) |
| Leads at the 56 elements, 5 each | 3 rows on the output side, 2 on the input side of every column | drawn to x +-97 um |
| Fans, 7 columns x 40 leads | nested L / bracket fans to the pad rows (boxes in F1) | withheld (F1) |
| Die-edge band: top y 102-115, left x 9-19, right x 1933-1943 | bright metal band; thin leads drop from it between outer pads | not drawn (F1) |
| Test pads (57) and their leads to discs, dark band, small devices | visible L-shaped and straight leads | pads drawn, leads withheld (F5) |
| Long line x 775-1572, y 588.3-594.8 with riser at x about 1570 to the pad at (1553, 518) | bright line, FWHM 6.5 px = 35 um | line drawn 8 px (43 um), no riser (F5) |
| Dark segmented band x about 775-1565, y 579.5-586.5 | dark (not aluminium), contacted from above by 17 leads | not drawn (F5) |
| Dark fields (e.g. x 165-310 y 545-750, x 1430-1770 y 270-440) | no fill; purple guides inside; not metal | correctly no metal (F2 for the guides) |

## Findings

### F1 (high) C1: the lead fans, the die-edge band and the pad connections

Coordinator's item C1, confirmed and sized.

Leads per column side (vertical profiles 14 px either side of the ring-pair line over the eight elements; horizontal for rows A and G):

| Column (stage) | Output side (3 per element) | Input side (2 per element) | Fan box (px, approx.) | Ends at |
|---|---|---|---|---|
| B (1) | west 24 | east 14 (16 expected; the first rows turn north beside the column) | x 520-740, y 180-440 | top pads x 330-880 |
| A (2) | south 26 | north 12 | x 150-340, y 290-560 | left pads l1 / l2 |
| C (3) | east 23 | west 13 | x 300-490, y 585-850 | bottom pads b1 / b2 |
| D (4) | east 23 | west 12 | x 835-1075, y 595-850 | bottom pads |
| F (5) | east 21 | west 13 | x 1420-1655, y 595-850 | bottom pads |
| G (6) | north 25 | south 14 | x 1600-1800, y 370-600 | right pads r1 / r2 |
| E (7) | west 24 | east 13 | x 1250-1480, y 180-440 | top pads x 1060-1660 |

Geometry measured:
- Output side, column B (x 596-610, y 270-432): three leads per element at mid -5.7, 0, +5.7 px (+-0.6 px), e.g. 317 / 323 / 328 for mid 322.75;
  groups repeat at the element pitch 20.5 px. Input side (x 636-654): one lead at the element mid and one at mid + 10.25 px, all 16 from 291 to 435 px
  except the first-row mid lead (the top rows turn north close to the column).
- Width: half-level FWHM 1.8-3.7 px; median 2.4 px on the vertical runs below column C (y 790) and 3.0 px on its east horizontal runs (x 405-425,
  y 590-760): 13-16 um, draw 14 um `[measured]` (blur included, range 10-18 um). The `params.md` lead width "Al 4 um [assumed]" is a resolved value
  assumed (pitfall: an assumed value the picture resolves is a defect).
- Fan shape: each lead leaves its element perpendicular to the column, runs out for a length that steps by one lead pitch per lead, turns 90 degrees
  toward its pad edge, so the leads form nested brackets (crop x 220-560, y 560-880, 3x: clean). Vertical-run pitch 5.0-5.3 px (27-28 um) inside an
  element group, about 10 px between groups (column C, y 770 / 790 / 805: 24 / 19 / 14 lines between x 333 and 476 as leads peel off sideways to the
  pads left and right).
- Pad ends: every edge pad has exactly one lead leaving its inner edge; the outer-row leads (t1, b2, l1, r2) pass between the inner-row pads (crop x
  440-700, y 110-290). Additional thin leads (contrast 119 vs 85 grey, FWHM 3-4 px blurred, about 8-10 um) run from the die-edge band down between
  outer-row pads into the fans: e.g. x 500 px from the band at y 102-115 down to y 152, continuous (x 497 and 503 show the dark gap, x 500 does not).
- Die-edge band: bright, top y 102-115 (13 px = 70 um) at x 500-520 (darker over the pad-free top centre, x 880-1050), left x 9-19, right x
  1933-1943 (10 px = 54 um); bottom only 2 px at y 912 (the photograph is cropped there, F3). Metal; it joins fan leads, so it is the shared return of
  part of the leads `[estimate]`.
- Pads against leads: top 49 pads for columns B + E (80 leads), bottom 75 for C + D + F (120), left 24 for A (40), right 27 for G (40): 0.61-0.68 pad
  per lead in every region, so about 40 % of the leads end on the edge band or share a lead `[estimate]`. The paper states one aluminium level (p.4),
  so the fan is planar: lead order is kept from element to pad, and the assignment follows from the order once the band leads are located.
- Netlist: `pad_*` have `ports: []` and appear in no connection (0 of 232); the 280 `*_fan_*` have open `e2`. Every electrical chain therefore ends at
  the fan. Owner rule: chains connect end to end, best effort.
- Large dark fields (e.g. x 165-310 / y 545-750, x 390-520 / y 260-435, x 1430-1770 / y 270-440, x 1615-1770 / y 530-760): not metal and not ground
  planes. They are fill-free areas; the purple lines inside are the guides (F2). Nothing to draw on a metal layer there.

Fix:
1. Draw every fan lead as an M2 line cell (instance = the existing `*_fan_*` id, ports at both ends), 14 um wide, along the measured perpendicular run,
   staircase turn and pad-ward run; positions `[measured]` where a lead is separated on a 4-8x crop, `[estimate: band edges / pitch 5.1 px]` where a
   group shares a band (skill: leads sharing a band are drawn, never withheld).
2. Trace per fan, on 6-8x crops, which leads end on a pad and which on the edge band; give each pad an electrical port and connect `fan.e2 -> pad.e1`
   (or the band) with the element net; shared returns get one net with declared joins.
3. Draw the die-edge band (top, left, right as measured; bottom to the photograph edge) and its drop leads between the outer pads.
4. Update `params.md` (lead width, fan geometry, pad / band ends), the 280 withheld reasons (only the leads whose end stays ambiguous after 2 keep a
   specific reason with their px box) and `chip.yaml` attribution ("280 lead fans ... not traceable" is contradicted).

### F2 (high) Stage-link and coupler guides are resolved in the open fields

The six stage links are aggregates `withheld` with "the picture shows the guide bundle between the two columns as bands, not single 2 um guides or the
crossing positions"; the 32 coupler guides "single 2 um guides, their order and bends are not resolved". On the purple channel:
- A to C (stage 2 to 3), SW field: 16 single lines on both legs: vertical runs at y 560-570 between x 183 and 327 (pairs 8 px apart, 20.5 px period),
  horizontal runs at x 290-300 between y 596 and 751 (pairs centred within 1 px of the eight C element mids, 7.5-8.5 px apart).
- G to E (stage 6 to 7), NE field: 16 lines at x 1440 / 1480 / 1520 between y 280 and 439, running east from column E's fan edge (taper marks at x
  1430-1437) and turning south with right-angle bends to row G, ending at a row of taper marks at y about 377 above the G fan (crop x 1380-1800, y
  270-520, 3x).
- C to D: 13 lines at x 500 (y 592-727); F to G: 12 at y 600 (x 1640-1768); B to A: 10 at x 450 (partly under the B fan); the rest under the metal.
- Coupler bundle: a trapezoid of purple bands x about 700-1240, y about 280-470 (with a central vertical band at x 960-980) above the coupler row;
  inside the bands the single guides are not separated.
The crossings (88) are not visible in the open fields (the G to E bundle is crossing-free there), so they lie under the fans or the bands: withholding
the crossings and the hidden ends is right; withholding the resolved runs is not ("a feature a human sees is drawn").
Fix: split each stage link into its 16 guides; draw each guide's visible run at the measured centres (2 um wide, p.4; the taper marks as the 2 um to
500 nm taper ends, 200 um long, Shen et al. p.3), with the measured bends; keep the hidden pieces under the fans (with the crossings) as `withheld`
pieces with a specific reason and px box; the coupler bundle: draw 16 + 16 guides at the measured band edges / pitch `[estimate]` (bundle rule). Count
the lines on each run before drawing (pitfall: rombouts2025).

### F3 (medium) C2: scale and the printed 12.1 mm / 4.6 mm

Ruling: keep 5.377 um/px, isotropic. No two-axis correction. The printed values are the whole die, not the photographed area.
- Coupler pitch re-measured on the purple channel (stems y 472-492): west of the seam 612, 636, 660, 684, 707, 731, 755, 779 px (fit 23.55-23.81
  px); east 840 ... 1336 px, 20 stems, fit 23.58-23.61 px, max residual 1.9 px. Seam shift -8.2 px (builder -8.8). 23.62 px stands.
- The 127 um is stated for the fibre array only (Shen et al. p.6; the "uniform pitch of 630 nm" there is the grating period). The coupler pitch equals
  it by physics: the 34-channel array is aligned to all couplers at once (Guo p.4, Shen p.6). At 6.25 um/px (12.1 mm) the couplers would sit 147.6 um
  apart, which no 127 um array couples. The x scale of the Guo panel is therefore 5.377.
- Isotropy of the Guo panel: pad pitch 48.29 px along x (row b1) and 48.01 px along y (column l1), Fourier fits; pads 27-29 x 27-28 px. A two-axis
  correction as on ding2017 is not supported.
- Shen et al. Fig. 4(a) (`img_p07_1.png`) is the same micrograph resampled: 542.5 x 207.5 px (aspect 2.61, close to 12.1 / 4.6 = 2.63) against
  1935.6 x 811 px here (2.39); its pad pitch is 13.48 px along x and 12.13 px along y (1.11). The Shen copy is stretched about 9.5 % in x; the Guo
  copy is the undistorted one.
- Fig. 4(b) (wire-bonded die on the board, `img_p04_2.png` x 330-560, y 1060-1640): the die, rotated 90 degrees, measures about 153 x 415-425 px
  (edges +-5 px; aspect 2.7 +- 0.1, consistent with 12.1 x 4.6 = 2.63, not with 10.41 x 4.36 = 2.39). Its long axis carries, beyond the switch's pad
  ring (y about 1150-1505), an extra section y about 1097-1150 with its own structures and bond wires: the photographed switch is 0.84-0.89 of the die
  length, i.e. 10.2-10.8 mm of 12.1 mm, matching 10.41 mm. Width: the Fig. 4(a) photograph is cropped at the bottom (outer pads 4.5 px = 24 um from the
  frame, against 19 px at the top), which accounts for 4.36 vs 4.6 mm. Which end carries the extra section is not fixed (the pad gap of the top row
  maps to the left side in Fig. 4(b), placing it beyond the east end `[estimate]`).
- Other stated lengths: ring radius 10 um, coupling length 4.2 um, 200 um tapers are below or at the resolution and cannot be located as scale lines;
  no pad size or pitch is stated.
Fix: `scale.yaml` evidence `printed_width_12p1mm` / `printed_height_4p6mm`: strength `consistency`, note "whole die (Shen et al. p.6 footprint); Fig.
4(b) shows the die extends past the photograph at one end (photograph 0.84-0.89 of its length) and the photograph is cropped at the bottom"; add the
Shen-copy anisotropy and the Fig. 4(b) lines; `params.md` remove the conflict; `chip.yaml` `die_um` may stay the photographed extent but `die_note`
and `scale_note` must say "photographed area 10.41 x 4.36 mm of a 12.1 x 4.6 mm die (the rest of the die is outside the photograph)", not "values
that disagree"; `layers.yaml` FLOORPLAN desc likewise.

### F4 (medium) Element port separation

`params.md`: "Element ports: inputs and outputs 55 um apart (half the 110 um element pitch) [assumed]". The A to C guides enter column C as pairs
7.5-8.5 px apart (40-46 um), centred within 1 px of each element mid (x 290-300, y 596-751; same 8 px pairing on the vertical legs, y 560-570).
Fix: set the element port separation to 43 um `[measured: guide pairs at column C, 8 px]`, or state why the element S-bends differ, and recheck the
arm-to-port S-bends against the 20 um minimum radius.

### F5 (medium) Test-structure leads and the long line

The netlist withholds "the white L-shaped leads between the test pads and the dark discs, and the 17 leads from the pad row below the couplers to the
long metal line" as not identified. Identification of the structure is not needed to draw visible metal (owner rule). Crop x 1380-1600, y 500-620
(5x): each pad of the line at y about 518 drops a 3 px lead that turns and lands on the top edge of a dark segmented band at y 579.5-586.5 (FWHM, x
about 775-1565); the bright line below it is at y 588.3-594.8 (FWHM 6.5 px = 35 um at x 900 / 1100 / 1400), drawn 587.5-595.5 (8 px = 43 um), and
turns north at x about 1570 to the last pad of the row (1553, 518): the riser is not drawn. The L-shaped disc leads are clean on the 2x quadrant crops
(e.g. x 350-450, y 390-470).
Fix: draw the 17 leads, the riser and the disc leads as measured M2 lines with one net per pad; line width 6.5 px; the dark band on a MARK layer
"not identified"; update the withheld entry.

### F6 (low) MARK_RECT north of column B

`placement.yaml marks [611, 217, 633, 270]`, `layers.yaml` "darker rectangle north of column B ... not identified". On 5x crops (x 580-680, y 100-290)
the rectangle is the space enclosed by the innermost fan leads, showing the fill pattern; the same gap sits at the pad-side end of every vertical
column (C x 372-392 / y 757-810, D x 950-970 / y 760-810, F x 1530-1550 / y 760-810, E north end). Fix: remove the mark once the fans are drawn.

### F7 (low) Reference loops

Guo p.4: "the outmost two channels were connected to a reference U-shape waveguide" (one); Shen p.6: two U-shaped guides at the left and right
ends, 36 couplers. Picture: a small U at x about 560-588, y 480-500 joining stems at 567 and 592 px (lattice k -2 / -1 with the seam shift); no stems
at k 32 / 33 (1359.6 / 1383.2 px); the purple profile has features at 1352 / 1364 px, right at the authors' red box edge (x 1345-1356). Drawn: two
loops. Fix: keep both (Shen), tag the east loop `[paper: Shen et al. 2019 p.6]` "under the red annotation box, not seen", the west one `[measured]`;
record that a 34-channel array cannot reach both feet of two end loops at 36 couplers (text conflict, not resolvable).

### F8 (low) Edge-pad counts

`params.md` 175 edge pads (25 + 24 + 38 + 37 + 12 + 12 + 13 + 14); the 280 fan reasons say "174 pads in the edge rows". In the SE corner, b1
(1847.1, 858.9), b1 (1910.0, 860.4), r2 (1910.0, 820.3) and test (1846.6, 821.9) form a 4-pad cluster with short leads to a small device at about
(1870, 840) (crop x 1300-1960, y 500-930, 2x): a test structure, not switch pads. Fix: one consistent count; move the three pads to the test group or
state why not.

### F9 (low) PIN-ring side

Builder: PIN ring on the image-south side of vertical columns `[assumed]`. Column B input side (x 636-654): leads at 291-435 px at mid and mid +
10.25 px, including 435.2 (south of the last mid 425.05) and none at 271 (north of the first mid): the second lead belongs to the south side, where
the P+ lead outside the PIN ring must lie (Fig. 1(a)). Fix: tag `[measured: column B input-side lead rows]`, still an inference of which ring.

### F10 (low) Dummy fill

The die shows a checker of fill tiles nearly everywhere except the guide fields and the pads. Not drawn and not in the withheld list. Fix: list it as
withheld with the reason (tile period not resolved for drawing at 5.4 um/px) or measure and draw one class.

## Confirmed

- Counts: 56 elements, 112 MMIs, 112 rings, 112 heaters, 56 PIN diodes, 88 crossings (6 aggregates 28 + 12 + 4 + 4 + 12 + 28, Fig. 3(a) Benes),
  224 taps, 36 couplers, 16 inputs, 16 outputs: all at their locators (p.3 Fig. 3(a) list, p.3 Sec. II-B; Shen p.6); LVS report 0 errors.
- Element identity (Fig. 1(a)): MZI between two MMIs, one racetrack ring per arm on the outer sides, TiN heaters on both, PIN across the upper ring
  (P+ outside, n+ inside), isolation trenches, four power taps with local gratings. Monitor photodiodes: none in either paper (taps end in gratings).
- Placement: ring pairs 11.9-12.5 px apart with the third dot at the pair midpoint (column B: 343.5 between 337.5 / 349.4), so the pairing is right;
  overlays at B and G match the dots.
- Stage order B, A, C, D, F, G, E: the three-lead side equals the third-dot side on all seven columns (table in F1), and the visible bundles run A
  south side to C west side, C to D, F to G south side, G north side to E east side. The coupler bundle splits to B and E; which of them is stage 1 is
  the network's mirror symmetry (input / output order stays `[assumed]`).
- Optical lanes in the netlist: from `gc_in01` and `gc_in16` 1190 instances reachable, all 16 `gc_out` reached.
- Mosaic seam: shift -8.2 px west of x about 800-830 (stems 779 / 800 / 816 / 840), as recorded.
- Plain words: `chip.yaml` and the manifest carry no internal ids, DevLog or decision references (the only "wave" hits are "Lightwave").
