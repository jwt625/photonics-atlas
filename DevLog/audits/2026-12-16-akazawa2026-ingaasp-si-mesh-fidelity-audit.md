---
title: "Fidelity audit: akazawa2026-ingaasp-si-mesh"
date: 2026-12-16
mode: fresh-context, read-only (skill step j, fidelity lens)
---

# Fidelity audit: akazawa2026-ingaasp-si-mesh (2026-12-16)

Chip `pic_layouts/chips/akazawa2026-ingaasp-si-mesh/`. Source: T. Akazawa et al., arXiv:2609.24611v1 (2026), 10 p. Audited: the built
`outputs/layout.gds` (md5 32a79a68...), `netlist.yaml`, `config/`, `params.md`, `chip.yaml`, the manifest, the web micrograph. Nothing rebuilt
or edited.

Frames: "original" = embedded image of Fig. 3(a), 7310 x 1767 px; "working picture" = the builder's rectified copy
`references/fig3a_rect.png`. px are x, y from the top left. Mode 1-4 = mesh rows from the top; 0 and 5 = the two outer guides.

## Verdict

The layout passes: no high finding. Topology, all 68 pads, all 53 leads and common lines, gate / common roles, the phase-shifter cell and the placement
agree with the paper and the original picture. Three medium findings need a fix before publication; none changes the GDS.
The main one: the rectified picture, also the published micrograph, bends leads and guides that are straight in the paper.

| Id | Severity | Finding |
|---|---|---|
| F1 | medium | The rectified picture adds steps of up to 8 um that the original does not have; "residual about 1 px" is wrong |
| F2 | medium | Published text stops in mid-sentence (`chip.yaml` attribution) and leaves out the four extra interferometers |
| F3 | medium | Fig. 4(c) p.6 and Fig. 1(a) p.2 draw the whole circuit and are not cited; topology and counts are tagged as measured only |
| F4 | low | Port names cited to Fig. 3(a); they are printed only in Fig. 3(d), 3(e) |
| F5 | low | Scale: an independent line from Fig. 1(b) is missed; the electrode length is read 1.2 px short |
| F6 | low | Fig. 2(b) against Fig. 2(a): membrane edge 0.67 um against 2.8 um from the guide, not recorded |
| F7 | low | Stated thicknesses and measurable silicon heights missing; contact layers have no withheld entry in the netlist |
| F8 | low | Membrane end: fast taper about 1.2 um too short, 0.4 um step beyond the electrode missing |
| F9 | low | Schematic, outputs view: two lanes share one wire segment; order jumbled |
| F10 | low | "Alignment loop" is an interpretation without an `[assumed]` tag; date one day ahead |

## Findings

### F1 (medium) The rectification bends straight lines

The stitching step itself is real. On the original, vertical leads, common lines and electrode edges above y = 780 px sit on the layout
(median 0.0 to 0.4 px), everything below y = 1400 px sits 5.0 to 5.7 px to the left at every x from 1400 to 6300 px, and the leads slant in between. The pad pitch is
the same in both rows (132.15 px), so it is a shift and not a scale change. Drawing the lower half as the mirror of the upper half is right.

The control table `config/picture.yaml` is wrong in three areas. Offsets in px, picture minus layout, along x:

| Area of the picture | Original | Working picture | Cause in the table |
|---|---|---|---|
| Leads, x 700-2800, y 1200-1400 | -4.4 to -5.4, smooth | median -1.3 to -3.0, up to -4.5 | dx jumps from about -4 (y 1200) to -0.5 ... -2.4 (y 1220-1360) and back to -5 (y 1380) |
| Leads, x 4900-6300, y 1300-1400 | -5.0 to -5.3 | median -1.3 to -2.0, up to -3.4 | dx -1.7 to -3.4 at y 1340-1360, neighbours -5 |
| Loops at the right edge, x 7050-7120 (lower against upper copy) | -0.7 (y 1230-1295), -1.4 (1320-1385), -4.5 (1420-1480), -4.6 (1515-1570) | -0.6, **+5.6**, +2.4, +2.3 | dx 0 up to y 1280, then -4.3 and -6.8 |
| Filters at the left edge, x 170-400, rows at y 1211, 1307, 1403, 1499 | -3.0 in all four | +1.0, -1.25, +2.5, +2.25 | dx -4.1, -2.2, -5.2, -5.3; measured -3.0 |

Seen side by side: in the original the loops at (7050-7120, 1180-1640) and the leads at (1300-2500, 1150-1300) are straight; in the working picture and in
`app/static/pic_layouts/akazawa2026-ingaasp-si-mesh/micrograph.jpg` the loops step right by about 6 px (8 um) at y = 1290 px and the leads kink. So the
builder's "stitching step" in the lower right is real in size (1 to 5 px) but the visible kink there is made by the correction.

All vertical M1 edges (7546 samples): working picture rms 0.70 px, 95 % below 1.4 px, maximum 4.5 px.

Fix:
1. Publish the original Fig. 3(a) as the micrograph, unmodified; drop "a stitching step of 3 to 7 px taken out" from `chip.yaml` `locator`. If the corrected
   copy is kept, fix it first and say "horizontally corrected".
2. `picture.yaml`: x 0-600, every y from 940 down: -3.0 to -3.3. x 750-2700, y 1220-1360: interpolate between the rows y 1180 and y 1380 (about -4.5 to
   -5.3). x 4800-6450, y 1340-1380: -5.0. x 7050-7310: 0 to y 1000, then -0.7 (y 1260), -1.4 (1350), -4.5 (from 1420).
3. Accept only when every area of the table above is below 1.5 px, then write the measured rms and maximum into params.md in place of "residual
   about 1 px".

### F2 (medium) Unfinished published text

`chip.yaml` `attribution` ends "...is listed but not drawn; the band it keeps clear is". It is shown in the Chips tab. The same text says "an input
layer of four interferometers and a Clements mesh, together 44 phase shifters". The Clements mesh has six interferometers = 24 phase shifters; with the input layer 32. The other 12 belong to
four extra interferometers on the two outer modes.
Fix: "...; the band it keeps clear is drawn." and "an input layer of four interferometers (8 phase shifters), a Clements mesh of six (24), and four more
interferometers on the outer modes 1 and 4 (12), together 44 phase shifters".

### F3 (medium) The paper draws this exact circuit

Fig. 4(c), p.6, and Fig. 1(a), p.2, show the full circuit. Counted on Fig. 4(c): 8 phase shifters in the input layer, then 4, 4, 4, 6, 4, 4, 4, 6 = 44; couplers 8 + 2, 2, 3, 3,
2, 2, 3, 3 = 28; the input enters the upper port and the lower one is blind; the lower output feeds the mesh; blind upper ports at the outer couplers behind columns 4 and 8; the output of mode 1 is the lower port of the upper outer
coupler. Every item agrees with the netlist. Neither figure is cited anywhere in the chip folder; params.md says "44 ... the count is not stated" and tags the extra
interferometers as measured only.
Fix: cite both figures in the "Columns", "Phase shifters", "Mesh" and "Directional couplers" rows as `[paper: p.6 Fig. 4(c), p.2 Fig. 1(a), counted on the drawing]`, in
`netlist_gen.py` `P5`, and add `stated_counts`: 44 phase shifters, 28 directional couplers. Keep `[measured]` for the free guides that
run on to the edge: the drawings show those ports open. The text gives no purpose for the outer interferometers; say so.

### F4 (low) Locator of the port names

Fig. 3(a) prints only "Input", "Output" and arrows. I1-I4 and O1-O4 stand in Fig. 3(d) and 3(e). The arrows of Fig. 3(a) point at y = 243, 350 (rows O2, O1), 746 to 1055
(I1-I4) and 1388, 1495 px (O4, O3), so the drawn use of the rows is right; which of the two outputs on each side carries which number follows from the mode order.
Fix: `[paper: p.4 Fig. 3(a), arrows; Fig. 3(d), port names] [measured: guides followed]` in params.md ("Edge guides"), `netlist_gen.py` (edge couplers and the
`named_ports` count).

### F5 (low) Scale lines, re-derived

| Line | My value | um/px |
|---|---|---|
| 500 um bar, Fig. 3(a) (vector, 23.946 pt) | 380.4 px | 1.3145 |
| 100 um bar, Fig. 3(b) (vector) | 76.23 px | 1.3118 |
| 600 um electrodes, half level, nine columns | 453.3 px (452.3-453.8); builder 452.1 | 1.3236 |
| Edge guides at 127 um | 95.97 px | 1.3233 |
| **Fig. 1(b): pad pitch against its own 1 mm bar** (26.09 px; bar 149.0 px, about 1 px uncertain) | 175.1 um (+-1.2) on this circuit, 175.0-175.3 on three others | 1.325 (1.316-1.334) |

1.324 um/px is right. Both the 1.327 of the electrode line and "175 um: assumed, round value" get better: the first becomes 1.3236, the second is
supported by a printed bar. The drawn 600 um electrode (453.2 px) meets both picture edges within 1 px. The range 1.314-1.328 is honest and the mismatch
with the 500 um bar is stated in `scale.yaml`, params.md and `chip.yaml`.
Fix: add the Fig. 1(b) line, correct the electrode length, tag "the stated length is that of the electrodes" `[assumed]` (the membrane is 100 um longer), and mention in the Scale section that the bar of Fig. 2(a) is 2.0 percent short, not only "0.7 to 0.9".
Note that the 0.0686 um/px of Fig. 2(a) is taken from the tab-to-guide distance of Fig. 3(a); the agreement of that distance is therefore no check.

### F6 (low) Two membrane outlines in the paper

On the micrograph of Fig. 2(b) the membrane ends 0.67 um from the middle of the rib on one side. On Fig. 2(a) it ends 2.8 um (common) and 4.7 um (gate) from
it. The cell follows Fig. 2(a), which is the right choice for a plan view. Fix: record the conflict in params.md; the
section shown may be from another device.
The rib top is 0.51 um against the printed 200 nm scale bar (0.58 um if the membrane is taken as 200 nm thick), inside the stated 0.45-0.60 um. "Against its 200 nm
layer bar" should read "against the printed 200 nm scale bar".

### F7 (low) Layer data left out

- Stated on p.8 and missing in params.md: InP 20 nm, n++-InGaAs 100 nm, oxide cladding 610 nm, Al2O3 8 nm (8.1 nm in Fig. 2(b)).
- "Silicon heights: not stated" is right, but Fig. 2(b) gives them: 0.19 um total, 0.07 um slab, 0.13 um rib. Add as `[measured]`.
- The n-InP / n++-InGaAs contact layers are a named part of the device (p.2 Fig. 1(d)). Not drawing them is right; add a withheld entry in the netlist as for
  the dummy fill, so that the viewer says so.

### F8 (low) Membrane end, Fig. 2(a) px

The wide taper starts at x = 1400-1415 (drawn 1433): 15 um, not 13.6. Under the gate the membrane steps out at x = 1623-1625, 0.4 to 0.5 um beyond the electrode end at 1631; drawn
flush. Fix: `mem_open: 14.8`, range 14-16; wide part 0.4 um longer on the gate side. Everything else in the cell is within 0.25 um.

### F9 (low) Outputs view of the schematic

- The wires of "O1" and "Free 9b" run on the same line between the two filter columns (view x 895-937, y 639), which reads as a junction.
- The order is O2, Free 9a, O4, O1, Free 9b, O3 with several wire crossings; on the die it is O2, O1, Free 9a, (Free 5a, Free 5b), Free 9b, O4, O3 without any.
- Wires to the blind ends stop short of the circle.

Fix: order the instances of this block by die row in `netlist_gen.py`, then look at the view again. "Free 9a" reads better as "Free, col. 9".

### F10 (low) Wording

- "Alignment loop": the paper does not name the outermost guide. Tag the role `[assumed: a loop without filters at the two outer fibre positions]`.
- `date`, file names and `generated_at` say 2026-12-17; params.md, configs and the DevLog say 2026-12-16.

## Confirmed

**Topology.** Each input goes through two filter couplers, then the upper port of its input interferometer; the lower output feeds mode 1-4, the other two ports end blind. Columns
2 / 3 and 6 / 7: external and internal phase shifters of modes (1, 2) and (3, 4). Columns 4 / 5 and 8 / 9: the same for (2, 3), and for (0, 1) and (4, 5). That is the six-unit
Clements mesh of Fig. 3(d) and 4(a) plus four outer units. From each input every one of O1-O4 is reached in the netlist. On the polygons: 37 guides with 74 ends = 14 edge
couplers + 12 blind ports + 48 filter ends, no cut within 10 nm, no crossing of guides.

**Right side.** Column 9 outputs, from the top: free port to row 4, O1 to row 3, O2 to row 2, O3 to row 15, O4 to row 14, free port to row 13 of 16; column 5 outer ports to rows 5 and 12.

**TE-pass filter.** The dashed box of Fig. 3(a) holds rows 2 to 15 without the outermost guide. 12 guides x 2 couplers = 24. Each is a dip of the through guide over a second
guide whose two legs leave at 45 deg and end blind. Outlines fit within 1 px. The assumed 0.2 um gap is not resolved on any picture.

**Electrical.** Metal segmented on the original picture: 59 islands at every threshold from 125 to 170, the same 59 in the GDS, one to one. Pads followed to the electrode without using the netlist (T = top, B = bottom row):

| Column | Gates from the top | Common |
|---|---|---|
| 1 | T5, T4, T3, T2, B2, B3, B4, B5 | T6, B6 |
| 2 | T8, T7, B7, B8 | T9, B9 |
| 3 | T11, T10, B10, B11 | T12, B12 |
| 4 | T14, T13, B13, B14 | T15, B15 |
| 5 | T18, T17, T16, B16, B17, B18 | T19, B19 |
| 6 | T21, T20, B20, B21 | T22, B22 |
| 7 | T24, T23, B23, B24 | T25, B25 |
| 8 | T27, T26, B26, B27 | T28, B28 |
| 9 | T31, T30, T29, B29, B30, B31 | T32, B32 |

Without a lead: 1, 33, 34 of each row. All 62 wired pads agree with the netlist.

**Gate and common.** Fig. 1(d): metal on the membrane stack on one side, on p++ silicon on the other. Fig. 2(a): the membrane runs under the electrode that stays 41 um high and stops 1.0 um short of the one that
continues to the common tab. The fine contact line on the common side shows in all 44 arms of Fig. 3(a), 4 to 5 px from the slot. The slot separates gate and common
everywhere, in the picture and in the GDS (5.76 um).

**Cell against Fig. 2(a).** Silicon rectangle, contact strips, rim, slab taper, membrane tip 50.5 um out, slot edges, contact lines (3.7 and 7.4 um), gate height 41.5 um: within
0.25 um except F8. The contact-edge reading of the fine lines fits: each line turns the corner at the electrode end.

**Placement, original picture above the seam.** Leads, electrodes and pads median 0.0 to 0.4 px, maximum 1.5 px; couplers, blind ends, loops, name and marks within 1 px after the 0.017 deg tilt.

**Text.** Quotes from p.2-5, 7, 8 open at the cited pages. License as recorded by arXiv. The pink flake and specks are dirt. The fill lattice re-measured by transform: 3.4 um pitch, 28.4 +-0.4 deg; withholding it is right. No internal ids
in names or labels; every electrical link is dashed (130), every optical link solid (137).

Not checked: build determinism, negative tests, the viewer.
