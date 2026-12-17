---
title: "Fidelity audit: geravand2025-si-mrm-iq-tx"
date: 2026-12-16
mode: fresh-context, read-only (skill step j, fidelity lens)
---

# Fidelity audit: geravand2025-si-mrm-iq-tx (2026-12-16)

Chip `pic_layouts/chips/geravand2025-si-mrm-iq-tx/`. Source: A. Geravand et al., "Ultrafast coherent dynamics of microring modulators",
Nature Photonics 19, 740-750 (2025), read in arXiv:2412.17986v1 (Fig. 4, p.8; text p.8-13, p.33-34). Audited: the built `outputs/layout.gds`, the
LVS manifest, `netlist.yaml`, `netlist_gen.py`, `config/`, `params.md`, `chip.yaml`. Nothing rebuilt or edited.

Frame: px of `references/fig4b_die.png` (2075 x 568, an integer is a pixel edge). Strip = the unannotated strip above Fig. 4(b). Close-up px = px of
`references/fig4c_*.png`.

## Verdict

Pass after F1-F4. No high finding. The optical topology, all 22 d.c. nets, the 12 RF pads, the ring, photodetector and tunable-coupler cells and the
placement agree with the paper. The medium findings are the schematic of the ring blocks, two wrong statements in the text, and visible dummy fill that is
not drawn.

| Id | Severity | Finding |
|---|---|---|
| F1 | medium | Schematic, all four ring views: ground and signal wires of the RF pads run on the same line and touch the wrong pad; two optical wires run through other symbols |
| F2 | medium | "Input and output not assigned by the paper" is wrong: Fig. 4(a) and p.13 assign them |
| F3 | medium | Scale evidence: the plain 100 um scale bar is described as the bar of the active-area width (also in the public card) |
| F4 | medium | Ten one-pair fill columns and one small patch are visible and not drawn; one drawn pair is not on the picture |
| F5 | low | Common lead of the tunable couplers: rows run 9 um past each lead, corners square |
| F6 | low | Trench columns 0.85 px (1.6 um) too far left |
| F7 | low | Short trench pieces below the lowest guide drawn at full width; on the picture about half |
| F8 | low | Page locators of the wire bonds and of the RF probe swapped |
| F9 | low | Ring close-up origin about 2 px too low: heater, implants and contacts sit about 0.5 um off the ring |
| F10 | low | Two scale conflicts and the identity of the close-ups not recorded |

## Findings

### F1 (medium) Schematic of the ring blocks

View `mrm1` (same in `mrm2` to `mrm4`), coordinates of the manifest's wire items:

| Wire | Points | Problem |
|---|---|---|
| ring e3 to "G west" | 178.6,92.5 to 51.4,92.5 to 51.4,63.5 | shares the segment y 92.5, x 56.9-178.6, with the signal wire |
| ring e4 to "S" | 182.6,92.5 to 56.9,92.5 to 56.9,86.5 | same line, and it is the upper edge of the "G east" box (y 92.5) |
| tunable coupler to ring (arm guide) | y 23.5, x 12-113.8 | runs through the spiral-end symbol (centre 67.9, 20.5, radius 4.2); reads as light entering the termination |
| ring to combiners (arm guide) | y 7, x 158.3-339.1 | runs through the photodetector box (y 4-30, x 212.6-252.6); reads as the arm passing the detector |

Signal and ground read as one shorted wire that ends on "G east". The netlist is right; only the drawing is wrong. View `comb`: the second output of the
lower combiner runs along the upper edge of the I/Q heater box. All electrical links are dashed and all optical links solid, as required.

Fix: `at` hints in `netlist_gen.py` for the ring unit: the three RF pads in one row beside or under the ring with one free track each (or on the right side,
next to e3-e5), the spiral end above the arm wire, the photodetector and loop one row above or below the output guide. In `comb`, move the I/Q heater one
row. Then look at the five views.

### F2 (medium) Input and output are assigned by the paper

`params.md`, Open points, last item: the couplers used as input and output "are not assigned by the paper". They are:

| Place | Fig. 4(a), p.8 | Picture and netlist |
|---|---|---|
| First tunable coupler, two inputs | one "Edge coupler", one "Grating coupler" (both labelled) | edge coupler 1, grating coupler 3 |
| Second-stage couplers, free inputs | a grating coupler each | grating couplers 1 and 2 |
| First combiners, second outputs | a grating coupler each | grating couplers 8 (upper) and 7 (lower) |
| Final combiner, two outputs | one edge coupler, one grating coupler; the 16-point constellation is drawn at this output | edge coupler 7, grating coupler 5 |

Text p.13: "We exploit edge coupling for optical coupling to and from the chip". So light enters at edge coupler 1 and leaves at edge coupler 7; the gratings are
the second ports. Every free port of the drawn circuit matches the drawing of Fig. 4(a), which is strong support for the topology and is not cited.

Fix: delete the open point; say in `params.md` (Light path) and in the `inp` / `outp` descriptions: input edge coupler 1, output edge coupler 7
[paper: p.8 Fig. 4(a), p.13]; gratings 3 and 5 are the second ports [paper: p.8 Fig. 4(a)]; add Fig. 4(a) to the sources of `tap1`, `tap2`, `ra1`, `ra4`,
`rb1`, `rb4`. Grating pairs 4-6, 9-10, 11-12 and edge pair 3-5 stay "use not stated" (alignment or test loops are likely, an inference).

### F3 (medium) The 100 um bar

The 52.0 px bar at figure x 64.25-116.26 (die x 54-106, y 35-42) is the ordinary white scale bar printed "100 um". It does not mark the active area. The
active area is the red band with the dashed frame, x 354-1490, rows 177-229: 52 px between the two dashed lines, stated as 100 um in the caption, 1.92 um/px.
Wrong in `chip.yaml` `scale_note` ("the bar drawn at the stated 100 um width of the active area"), `scale.yaml` `scale_basis` and `active_area_bar`, and the
params.md row "Active-area bar".

Fix: two evidence lines, (a) printed scale bar 52.0 px = 100 um, 1.923 (1.910-1.937), (b) height of the red active-area band 52 +- 1 px = 100 um [paper: p.8
caption], 1.92 (1.89-1.96). Card text: "From the printed 100 um scale bar (1.923), the active-area band stated as 100 um wide (1.92) and the eight grating
couplers at an assumed 127 um pitch (1.920)". The value 1.922 does not change.

### F4 (medium) Dummy fill that the picture shows

`params.md` says "some one-square columns between leads are missing". They are clear on a 6x crop:

| x (px) | y (px) | Place |
|---|---|---|
| 525 | 235-260, 288-314 | left of trench column 3 |
| 802 | 234-260, 288-313, 342-378 | between the two leads of photodetector 2 |
| 839 | 234-260, 288-313 | left of trench column 5 |
| 1160 | 234-261 | left of trench column 7 |
| 1437.5 | 236-378 | between the two leads of photodetector 4 |
| 1474.5 | 234-397 | left of trench column 9 |
| 40-46 | 240-252 | small patch left of the final combiner |

Drawn but not on the picture: one pair at (1155, 328). The gap between the two leads is 33 px = 63 um; one pair (7.3 um) leaves 28 um on each side, so the 25 um
margin allows it, and only the lattice phase drops it.
Fix: give these fields a local lattice offset (one entry per field, `[measured]` centre x), as the picture shows that the phase is not global; remove the pair at
(1155, 328); shorten the sentence in `params.md`.

### F5 (low) Wide stepped bus

`common_right.rows` end at x 1647.5, 1700.1 and 1754.0; the right edges of the three leads are at 1642.8, 1695.4 and 1749.3 px. The layout therefore has three tabs
of 4.7 px (9 um) to the right of the leads. On the picture each step is at the right edge of its lead, and the last corner is round (radius about 8 px).
The corner over pad 21 at (1378, 463.5) is round too (about 7 px); drawn square.
Fix: end the rows at the right edges of the leads; round the outer corners at (1749, 481.7) and (1378.3, 463.5).

### F6 (low) Trench columns

The green corner highlights of the rims, symmetric pairs, all ten columns:

| Column | Drawn x | Shift of the pair centre (px) |
|---|---|---|
| 1 / 2 | 316.8 / 338.7 | +1.2 / +0.9 |
| 3 / 4 | 542.6 / 632.5 | +1.1 / +0.6 |
| 5 / 6 | 859.6 / 949.7 | +0.8 / +0.9 |
| 7 / 8 | 1178.7 / 1268.8 | +0.9 / +0.7 |
| 9 / 10 | 1495.0 / 1517.0 | +1.0 / 0.0 (right dot of column 10 partly under a lead) |

The photodetector close-up agrees: with the drawn column the rim starts 5 px (close-up) before the right side of the loop, on the close-up it starts at it.
Fix: add 0.85 px to `trenches.columns[].x`.

### F7 (low) Trench pieces below the lowest guide

Columns 1, 2 (y 387-397) and 3, 4, 5 (y 333-343). The corner highlights of these pieces are 4.7 px from the axis (column 4: x 628.8 and 638.1; column 5: x 856.1 and
865.7), those of the long pieces 9.1 px. The pieces and their rims are about half as wide as drawn (opening 18.5 um, rim 44 um).
Fix: draw the five pieces with a rim of about 26 um overall, `[estimate]`, opening from the same rim rule or omitted if it closes.

### F8 (low) Locators

| Text | Cited | Right page |
|---|---|---|
| `RF` constant and `rf_pads` stated count: four-channel ground-signal-ground probe | p.12 | p.13 (p.12 says only that the RF pads were left exposed for probing) |
| d.c. pads wire-bonded (`pads` block, every `dcpad`) | p.13 | p.12 |
| `cells.yaml` edge coupler "p.12-13" | p.12-13 | p.13 |

`stated_counts`: the entry with the conflict (5 drawn, 3 stated) appears in `outputs/lvs/report.md` under the column "Paper" as 5; add the stated 3 to the kind text or
keep it out of the table.

### F9 (low) Origin of the ring close-up

Guides on the close-up: arm guide y 183.8, drop guide y 103.7, so their middle is y 143.7; the fitted heater ring has its centre at (190.5, 144.8). The cell uses
(191.5, 146.0) and puts both guides symmetric about it. Guides are drawn 2.3 px (0.6 um) below their image, or, seen from the ring, every measured layer sits
0.3-0.6 um too high. The spacing, 80.1 px for 21.4 um, gives 0.267 um/px and confirms the close-up scale 0.268.
Fix: `modulator.origin_px: [191.0, 144.2]`, then check the heater ring and the leads once more.

### F10 (low) Conflicts and identities not recorded

| Item | Measured | Proposal |
|---|---|---|
| 100 um arrow beside the strip | the strip is enlarged 1.66 times (1.155 um/px from the ring-to-ring features); its 104 px are 120 um, not 100 um | record; not usable as a scale line |
| Printed bars of the close-ups | 78.4 / 85.4 / 52.6 px, so 0.255 / 0.585 / 0.951 um/px against 0.268 / 0.622 / 0.960 used: -5 / -6 / -1 %. Carried to the die they give 1.76 / 1.81 / 1.90 | the bars disagree with each other by 8 %, so they cannot correct the die scale; the printed die bar, the band and the coupler pitch can |
| Which unit the photodetector close-up shows | leads 21 um wide and a guide at the upper edge: only ring unit 3 has both (units 2 and 4 have 10 um leads, unit 1 has no arm above) | name it in `params.md` |
| Which unit the ring close-up shows | one lead turns west at the ring, the other goes on down: ring 3 or 4 | name it |

## Scale, re-derived

| Line | My px | um/px |
|---|---|---|
| Printed scale bar | 52.0 | 1.923 |
| Active-area band, between dashed lines | 52 | 1.92 |
| Eight grating couplers, correlation and straight-line fit (residual 0.11 px) | 66.06 | 1.923 at an assumed 127 um |
| Eight edge guides | 10.39 | 1.926 at an assumed 20 um |

1.922 and the range 1.917-1.930 are confirmed. Two lines are stated by the paper (bar, band); the result does not depend on the assumed pitches.

## Electrical regions, traced independently

| Pads | Result |
|---|---|
| 1 | I/Q phase shifter, west end |
| 2 | wide trunk to the east end of the I/Q phase shifter and the west ends of phase shifters 1-4 |
| 3, 4, 5, 6 | east ends of phase shifters 4, 3, 2, 1; no crossing among them |
| 7, 8, 9 | heaters of rings 1 and 2, pad 8 shared |
| 10, 11, 12 | photodetectors 1 and 2, pad 11 shared by the two lower contacts; the rows y 390 and y 404 pass under two leads between bright contact windows |
| 13, 14, 15 | heaters of rings 3 and 4, pad 14 shared |
| 16, 17, 18 | photodetectors 3 and 4, pad 17 shared by the two lower contacts; vertical underpasses x 1065 (y 332-387) and x 1102.5 (y 300-395) |
| 19, 20, 22 | heaters of tunable couplers 1, 2, 3; pad 22 leaves on its right side |
| 21 | stepped bus to the other ends of the three |

All equal to the netlist. No pad is without a lead. The cut pad at the left edge belongs to the neighbouring circuit. RF: 4 x 3 pads; the outer two meet on the
centre contact of the ring, the middle one ends on the window above the ring that feeds the outer contact. Ground = inside, signal = outside is right.

Heaters: five trench pairs, each with two leads, on arms 1-4 and between the lower and the final combiner. The text (p.12) and Fig. 4(a) have three, one on one arm of each
interferometer and one between them. Five is right for the picture; cite Fig. 4(a) with the conflict.

## Confirmed

- Light path: both inputs of tunable coupler 3; its outputs to couplers 1 and 2; arms 1-4 to rings 1-4; each ring at the same height because the arms step by one lane;
  upper combiner arms 1, 2; lower combiner arms 3, 4; final combiner. No lane broken in the netlist or on the polygons.
- Return bundle: four lines, counted at seven positions (for example y 411.5, 421.5, 432.5, 442.5 at x 1600). Left ends: final combiner (x 30.7 and 35.9), upper combiner (x 25.2),
  lower combiner. Right ends: grating 7, grating 5, edge 7, grating 8, from the top line down. They are up to 2 px off because of the bow, as stated in `params.md`.
- Couplers: 12 gratings, 8 edge guides; edge guides 2, 4, 6, 8 end free at x 1971; pairs 3-5, 4-6, 9-10, 11-12 as drawn.
- Ring cell at close-up scale: radius, gap, coupler length as stated; slab field, implant disc, heater ring with two legs, contact arcs, three windows and the metal outline fit within 2-3 px.
- Photodetector cell: plates, heads, windows, cream bars, tapers, Y branch and closed loop fit within 1-2 px. The two arms of the Y do meet in one loop; "reflector" is correctly tagged as a reading.
- Tunable-coupler cell: bends, L-shaped trenches, heater, windows and leads fit within 1-2 px.
- Trenches are interrupted at every guide they meet; the two fill classes and the coupler windows agree apart from F4.
- Under the annotations: the arm steps follow the faint real guides beside the drawn lines and the strip, not the authors' lines.
- Ring figures: FSR 9.73 nm (p.8), Q 3200 (p.9), about 60 mW (p.10), six implants and trenches (p.12). Citation, volume and pages agree with the Crossref record.
- Credit and license: arXiv version CC BY 4.0, crop and authors' annotations named. Correct.
- Still unexplained after my own look: the four cream bars and the band along the upper die edge. Leaving them as "not identified" is right.

Not checked: build determinism, negative tests, the viewer rendering.
