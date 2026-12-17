# Parameter sheet: Akazawa et al. 2026, 4 x 4 programmable silicon photonic circuit with InGaAsP membrane

Source: T. Akazawa, R. Tang, H. Tang, M. Okano, Y. Wan, N. Matsuda, K. Toprasertpong, S. Takagi and M. Takenaka,
"Ultralow-power, high-speed programmable Si photonic circuits with InGaAsP membrane", arXiv:2609.24611v1 (2026), 10 pages;
page numbers below are pages of that PDF. The supplement it refers to is not part of the arXiv file. Atlas source id
`eo:akazawa2026`. License as recorded by arXiv: arXiv nonexclusive license to distribute 1.0; none printed in the PDF.

Tags: `[paper: p.N ...]`, `[measured: ...]` (px of the comparison copy `references/fig3a_rect.png`, origin top left, unless another
panel is named), `[estimate: range]`, `[assumed: reason]`. Scale 1.324 um/px. Per-value tags: config/cells.yaml,
config/placement.yaml, config/scale.yaml, config/layers.yaml.

## Pictures

| Item | Value | Locator / tag |
|---|---|---|
| Circuit picture | Fig. 3(a), microscope picture of one whole circuit, 7310 x 1767 px without the labels drawn over it; a 500 um bar is printed | [paper: p.4 Fig. 3(a)] |
| Comparison copy | `references/fig3a_rect.png`, same frame and size. The figure is stitched: its lower half sits 5 px (6.6 um) to the left of the upper half, with a slanted, uneven transition at y = 780-1400 px, and it is tilted by 0.017 deg; towards the right the lower half is a blend of two exposures. The copy takes out a coarse shift by height, with one value each for the loops at the right and the filters at the left edge (`picture.py`, `config/picture.yaml`). It serves comparison only; the published micrograph is the figure itself | [measured on the original figure against the layout, 14289 places on vertical metal edges, one every 6 px]: after the shift rms 0.94 px, 95 % below 2.16 px, maximum 4.55 px. The maximum lies in the transition at x = 3400-4300 px (rms 1.96); rows with y < 780 px rms 0.27, rows with y > 1400 px rms 0.48. Medians by area: leads x 700-2800, y 1200-1400 px -0.7; leads x 4900-6300, y 1300-1400 px -0.6; left filters about 0.6, up to 1.5 (weak fit); right loops, lower part: the figure shows them twice, 5.9 px apart, the copy follows a value between the two |
| Phase-shifter close-up | Fig. 2(a), one end of a phase shifter, 2880 x 2160 px, 20 um bar; 0.0686 um/px from the distance tab - guide (63.5 um on both pictures), 0.0672 from its bar | [paper: p.3 Fig. 2(a)] [measured] |
| Cross-section | Fig. 2(b), electron micrograph of the rib with the membrane on it | [paper: p.3 Fig. 2(b)] |
| Whole chip | Fig. 1(b): this circuit, named "SU4 ONE 1 P2" on the die, beside other circuits and test fields | [paper: p.2 Fig. 1(b)] |
| Second circuit | Fig. 3(b) is a turned detail of another circuit of the chip; used only to check topology of one interferometer and the bar | [paper: p.4 Fig. 3(b)] |

## Scale

| Line | px | physical | implied um/px | Locator / tag |
|---|---|---|---|---|
| Phase-shifter length (strong) | 453.3 | 600 um | 1.322-1.327 (1.324) | [paper: p.4] [measured: nine columns, 452.3-453.8 px] [assumed: the stated length is that of the electrodes; the membrane is 100.8 um longer] |
| Fibre-array pitch (medium) | 95.97 | 127 um | 1.322-1.325 (1.323) | [paper: p.5, a fiber array is attached] [assumed: 127 um standard pitch] |
| Pad pitch (medium) | 132.155 | 175 um | 1.316-1.334 (1.324) | [measured: p.2 Fig. 1(b), the same pads 26.09 px apart against its 1 mm bar of 149.0 px: 175.1 +-1.2 um] |
| Printed bar (medium) | 380.4 | 500 um | 1.310-1.319 (1.314) | [paper: p.4 Fig. 3(a)] |
| Printed bar of Fig. 3(b) (weak) | 76.24 | 100 um | 1.295-1.329 (1.312) | [paper: p.4 Fig. 3(b)] |

Result: 1.324 um/px, range 1.314-1.328. The bars of Fig. 3(a) and 3(b) are 0.7 to 0.9 percent shorter than
the dimensions say, the 20 um bar of Fig. 2(a) 2.0 percent. The scale of Fig. 2(a) is taken from a distance on Fig. 3(a), so the
agreement of that distance is no check.

## Topology

| Item | Value | Locator / tag |
|---|---|---|
| Architecture | input vector layer of four interferometers, then a Clements mesh of 2 x 2 interferometers with internal (theta 1, 2) and external (phi 1, 2) phase shifters in push-pull pairs | [paper: p.5; p.4 Fig. 3(a), 3(b)] |
| Columns | 9: column 1 input layer (8 phase shifters), then 4, 4, 4, 6, 4, 4, 4, 6 | [paper: p.6 Fig. 4(c), p.2 Fig. 1(a), counted on the drawing] [measured: every slot counted on Fig. 3(a)] |
| Phase shifters | 44 = 8 + 2 x (4 + 4 + 4 + 6) | [paper: p.6 Fig. 4(c), p.2 Fig. 1(a), counted on the drawing] [measured]; no number in the text |
| Mesh | six 2 x 2 interferometers as in a 4-mode Clements mesh, on modes (1, 2), (3, 4), (2, 3), (1, 2), (3, 4), (2, 3); plus four more on the outer modes 1 and 4, each with one blind input and one free output. The text gives no purpose for these four; on the two drawings their free outputs stay open, on the picture the guides run on to the edge | [paper: p.5, Clements mesh; p.6 Fig. 4(c), p.2 Fig. 1(a), the circuit drawn] [measured: guides followed] |
| Directional couplers | 28 = 8 (input layer) + 20 (behind columns 2-9: 2, 2, 3, 3, 2, 2, 3, 3) | [paper: p.6 Fig. 4(c), p.2 Fig. 1(a), counted on the drawing] [measured] |
| Edge guides | 14 on a 16-row lattice (rows 5 and 10 empty): alignment loop, O2, O1, free, free, I1-I4, free, free, O4, O3, alignment loop | [paper: p.4 Fig. 3(a), arrows; Fig. 3(d), port names] [measured: guides followed] [assumed: "alignment loop", a loop without filters at the two outer fibre positions; the paper does not name it] |
| TE-pass filter | two couplers in series on every edge guide but the alignment loop, 24 in all; the second guide of each ends blind at both ends | [paper: p.4 Fig. 3(a), label] [measured] |
| Pads | 34 above, 34 below: 44 gates, 9 x 2 commons, 6 without a lead (1, 33 and 34 of each row) | [measured: every lead followed; 53 separate nets] |
| Gate and common | the outer electrode of each slot is the gate (on the membrane side), the wide electrode between two slots the common (silicon side) | [paper: p.2 Fig. 1(c), 1(d)] [measured: Fig. 2(a), membrane contact under the outer electrode; the fine contact line on Fig. 3(a) lies on the wide electrode in both arms] |

## Phase shifter

| Item | Value | Locator / tag |
|---|---|---|
| Length | 600 um | [paper: p.4, 600-um-long phase shifter used in the circuit] |
| Layers | 200 nm n-InGaAsP, 20 nm n-InP, 100 nm n++-InGaAs contact layer; Al2O3 8 nm (8.1 nm on Fig. 2(b)) and SiO2 16 nm under it; oxide cladding 610 nm | [paper: p.2 Fig. 1(d), p.3 Fig. 2(b), p.8] |
| Silicon heights | 0.19 um in all, slab 0.07 um, rib 0.13 um above it | [measured: Fig. 2(b), against the printed 200 nm scale bar]; not stated |
| Rib | 0.52 um wide | [measured: Fig. 2(b), rib top 0.51-0.52 um against the printed 200 nm scale bar; 0.58 um if the membrane is taken as 200 nm thick] [estimate: 0.45-0.60] |
| Silicon rectangle | 15.1 um wide, 60.1 um beyond the electrodes at each end, then a 15.2 um taper of the thin silicon down to the guide | [measured: Fig. 2(a)] |
| Contact strips | full-height silicon, 1.66 to 6.45 um beside the guide on both sides | [measured: Fig. 2(a)] |
| Membrane | tip 50.4 um beyond the electrodes, 0.8 to 1.2 um wide over 35.6 um, opens over 14.8 um (14-16); under the gate it widens 0.45 um before the electrode begins; under the electrodes 4.7 um to the gate side, 2.8 um to the common side of the guide | [measured: Fig. 2(a)] [paper: p.3, two-step taper]; the tip aimed at is 150 nm (p.7). On the cross-section of Fig. 2(b) the membrane ends 0.67 um from the middle of the rib on one side, not 2.8 um: the section may be from another device; the plan view is drawn |
| Contact layers | the two fine lines in the gate electrode, 3.6 and 4.7 um from the guide, are read as the edge of the contact opening and the edge of the membrane; the n-InP / n++-InGaAs contact layers on the membrane have no line of their own and are not drawn (listed as withheld in the netlist) | [measured: Fig. 2(a)] [paper: p.2 Fig. 1(d), p.8] |
| Contact openings | gate side 1.92 to 3.6 um, common side 3.84 to 7.4 um beside the guide, 0.95 um beyond the contact strip there; the edges towards the slot are not visible and are put at the electrode edges | [measured: Fig. 2(a), outer edges] [assumed: inner edges] |
| Electrode slot | 5.76 um, 1.92 um on the gate side and 3.84 um on the common side of the guide | [measured: Fig. 2(a)]; mirrored in the lower arm of each pair |
| Gate electrode | 39.6 um high, in the input layer 14.8 um | [measured: Fig. 2(a), Fig. 3(a)] |
| Both ends | drawn alike | [measured: Fig. 3(a), lilac strips of the same length on both sides] |

## Guides

| Item | Value | Locator / tag |
|---|---|---|
| Arm pitch | 127.1 um in the mesh, 82.4 um in the input layer | [measured: 95.97 and 62.2 px] |
| Bend radius | 20 um circular arcs, all bends | [measured: circle fits 20 +-1 um (couplers), 18-22 um (loops)]; not stated |
| Directional coupler | arms meet in the middle between the two guides; straight part 13.6 um; gap 0.2 um | [measured: shape] [estimate: 12-16 um] [assumed: gap, not resolved] |
| Filter coupler | through guide dips by 11.7 um with four 45 deg arcs; straight part 9.3 um; gap 0.2 um; the second guide leaves at 45 deg | [measured: shape] [assumed: gap, not resolved] |
| Edge coupler | 0.2 um tip over 119 um, then a taper to the guide width at 218.5 um | [measured: contrast of the line] [estimate: tip 0.1-0.25 um]; the facet is not on the picture |
| Blind ends | 76 um long behind the coupler ports, tapered over the last 25 um | [measured: line fades] [estimate: 15-35 um] |

## Metal

| Item | Value | Locator / tag |
|---|---|---|
| Level | one level of Ni / Au for electrodes, leads and pads, by lift-off | [paper: p.2 Fig. 1(d), p.8] [measured: no step between them] |
| Pads | 120 x 140 um on a 175.0 um pitch | [measured: 89.9 x 105.2 px, 132.155 px] |
| Leads | 19.6 um wide, horizontal runs on a 50.0 um pitch, square corners | [measured: Fig. 2(a), Fig. 3(a)] |
| Contact area in the pads | 5 um inside the pad edge | [assumed: marks where bonds land; no opening is visible] |

## Field

| Item | Value | Locator / tag |
|---|---|---|
| Circuit name | "SU4 ONE 1 P2", 88 um high capitals in the default font of KLayout | [measured] |
| Edge marks | two bars with a wider block, cut by the left picture edge | [measured] |
| Band without fill | 14.5 um wide along the guides, 24.4 um along the edge couplers | [measured: grey band] |
| Dummy fill | squares about 2.0 um wide, 3.4 um pitch, lattice turned by 28.1 deg | [measured: Fig. 2(a), 988 squares, residual 0.3 px]; not drawn: under two pixels on the circuit picture, so its position is not fixed |

## Not stated, not visible or not drawn

- Gap and length of the directional couplers, splitting ratios, pad metal thickness: not stated.
- Guides, couplers and phase-shifter parts under metal are drawn continuous between the ends that show.
- A pink flake at (6730, 1627) px and dark specks on leads and electrodes are dirt and are left out.
