# Parameter sheet: Chen and Chen 2012, 8 x 8 broadband silicon switch-and-select optical switch

Source: L. Chen and Y.-K. Chen, "Compact, low-loss and low-power 8x8 broadband silicon optical switch", Optics Express
20(17), 18977-18985 (2012), doi:10.1364/OE.20.018977. Atlas source id `lit:chen2012a`. Locators: page numbers of
the 9-page article (p.1 = journal page 18977).

License as printed: "(C) 2012 Optical Society of America" (p.1), "(C) 2012 OSA" (page footers); Optics Express is
open access.

Tags: `[paper: p.N ...]`, `[measured: ...]` (on Fig. 2(a), image px, origin top left, unless another figure is
named), `[estimate: range]`, `[assumed: reason]`. Scale 3.1225 um/px (config/scale.yaml). Full per-value tags and px
readings: config/scale.yaml, config/placement.yaml (anchors), config/cells.yaml (cell values), config/layers.yaml.

## Die picture

| Item | Value | Locator / tag |
|---|---|---|
| Figure | Fig. 2(a), photograph of the entire switch chip, labels IN, OUT1, OUT8 | [paper: p.4 Fig. 2(a)] |
| Embedded image | `img_p04_1.png`, 2546 x 2585 px, used whole as `references/fig2a.png` (local copy) | [measured] |
| Scale bar | none on Fig. 2(a); vector bars only over Fig. 2(b) 300 um, 2(c) 50 um, 2(e) 80 um, 2(f) 80 um | [paper: p.4] [measured: pdfscale] |
| Rotation | 0 deg: no single rotation fits (the long network verticals lean 0.21 deg, the top pad rows step down 8-11 px between x 300 and 1500 px, the right pad column steps 16 px near y 1400 px); the photograph is not one rigid frame, residual offsets up to about 10 px (30 um) | [measured] |
| Die outline | the photograph is cropped to the 8 mm x 8 mm die; the DIE layer draws the photograph extent, 7950 x 8072 um at the drawn scale | [paper: p.1, p.3 footprint 8 mm x 8 mm] [measured] |
| Close-ups used | Fig. 2(b) a 1x8 unit, 1.873 um/px (300 um bar = 160.15 px); Fig. 2(c) a 1x2 switch cell, 0.4722 um/px (50 um bar = 105.9 px); Fig. 2(d) part of the crossover network, no bar, about 3.62 um/px from the 80 um pitch (22.1 px); Fig. 2(e) a bend joint, 0.4563 um/px (80 um bar = 175.32 px); Fig. 2(f) a loop joint, 0.4448 um/px (80 um bar = 179.84 px) | [paper: p.4 Fig. 2(b)-(f)] [measured: pdfscale and bar lengths] |
| Fig. 2(b) unit | the bottom input unit I8: its bus wedge is the narrow one (about 47 um at the top), as on Fig. 2(a) at y 1610-1830 px | [measured: Fig. 2(b) against Fig. 2(a)] |

## Scale

| Line | px | physical | implied um/px | Locator / tag |
|---|---|---|---|---|
| Network vertical pitch (strong) | 25.6206 (least-squares over 60 visible verticals, rms 1.0 px) | 80 um | 3.118-3.127 (3.1225) | [paper: p.5 Sec. 3.2, waveguide pitch 80 um] [measured: y 1840-1900 px] |
| Input-unit pitch (medium) | 204.7 | 640 um (8 outputs x 80 um) | 3.11-3.14 (3.127) | [paper: p.2 Sec. 2; p.5] [measured: left loop rows] |
| Die width (weak) | 2546 | 8000 um | 3.10-3.18 (3.142) | [paper: p.1] [measured: picture width; edges not crisp] |
| Die height (weak) | 2585 | 8000 um | 3.06-3.13 (3.095) | [paper: p.1] [measured: picture height] |

Result: 3.1225 um/px, range 3.118-3.127. The die size is a consistency check only.

## Topology

| Item | Value | Locator / tag |
|---|---|---|
| Architecture | switch-and-select: 8 input 1x8 units, 8 output 8x1 units, passive crossover network; input i to output j through output j of unit Ii and input i of unit Oj | [paper: p.2 Sec. 2, Fig. 1] |
| Switch cells | 2N(N-1) = 112 MZI 1x2 cells, 7 per unit in 3 stages (log2 N), tightly folded | [paper: p.3 Table 1; p.4 Sec. 3.1, Fig. 2(b)] |
| Cells per path | 2 log2 N = 6 | [paper: p.3 Table 1; p.6 six 1x2 cells on I1-O1] |
| Crossings | 784 in all; per path 0 to (N-1)^2 = 49; I1-O1 has none | [paper: p.5 Sec. 3.2 maximum (N-1)^2; p.6 I1-O1 no crossings] [measured: every build asserts I1-O1 0 and I1-O8 49] |
| Row and vertical order | row of path (u, k) at row index 8(u-1)+k from the top; its vertical at index 8(8-k)+(8-u) from the left, so each row ends at a joint and turns south to output unit k | [paper: p.2 Fig. 1] [measured: Fig. 2(a), Fig. 2(d) joint staircase] |
| Joint kinds | 52 plain bends; 5 loops above the row (paths I1-I5 to O8: vertical run too short; Fig. 2(f) shows one such loop at an unstated place, Fig. 2(a) does not resolve these joints); 7 loops past the vertical (row run too short, paths I8 to O1-O7, small loops on Fig. 2(d)). I6-O8 and I7-O8 are plain corners on Fig. 2(d) (2d (181, 120) and (158, 294) px, no loop above either row), drawn with a short vertical transition | [paper: p.5 s-bends where space is limited, Fig. 2(e)-(f)] [measured: Fig. 2(d)-(f)] [estimate: the five loops above the row] |
| Loop shape | from the row-end transition tip (20 um before the vertical) one left Euler turn of about 149 deg (minimum radius 10.2 um, the S-curve west) and one right Euler turn of about 239 deg (minimum radius 14.8 um) that ends on the vertical heading south 31 um above the row; loop 36 um across, top 61 um above the row; no straights, curvature-continuous. Loops past the vertical are its mirror across the joint's diagonal | [measured: Fig. 2(f), least-squares fit to 21 centre-line points, rms 1.7 um] |
| Transitions | 4 per path (row start, before the joint, after the joint, vertical end): 256 | [paper: p.5 transitions before any joint; p.6 four ridge-rib transitions on I1-O1] |
| Input / output order | inputs I1-I8 top to bottom on the left edge; outputs O8 to O1 left to right on the bottom edge | [paper: p.4 Fig. 2(a) labels IN, OUT1, OUT8] [measured] |

## Platform and cross-section

| Item | Value | Locator / tag |
|---|---|---|
| Wafer | 220 nm silicon, 200 mm wafers, CMOS-compatible processes, TE only | [paper: p.3-4 Sec. 3] |
| Ridge waveguide | shallow-etched, W = 6 um, in the splitters and the network; slab band 2.3 um each side (10.5 um outer edges) | [paper: p.4; p.5 W = 6 um] [measured: Fig. 2(e)] |
| Narrow waveguide | fully etched, at the joints and in the units' routing; width 0.5 um | [paper: p.5 fully-etched narrow rib waveguides] [assumed: width not stated; p.5 compares a 500 x 220 nm guide] |
| Transition profile | core 0.5 to 6 um and outer slab edge 0.5 to 10.6 um, w = w1 - (w1 - w0) (exp(-d / L) - exp(-T / L)) / (1 - exp(-T / L)) at distance d from the narrow end of a transition of length T, L = 200 um: concave (fastest widening at the narrow end), close to linear | [paper: p.5 exponential tapers, Fig. 3(c)] [measured: least-squares fit to the outer (core + slab) half-level width of the Fig. 2(f) horizontal and Fig. 2(e) vertical transitions, T 125-137 um: L 126-400 um, rms 0.5-0.75 um; the bright-core width gives L 120-900 um] |
| Transition length | 137 um at plain joints; 25 um (range 10-50 um) at the row starts and vertical ends, starting at the unit output (Fig. 2(b) x 925 px, 897 um from the trench centre); loop joints 116 um before the loop and 104 um after it; 25 um after the I6-O8 and I7-O8 corners | [measured: Fig. 2(e) 137-157 um; Fig. 2(b) output ridges at full contrast within 7-80 um (typically about 20 um) of x 925 px; Fig. 2(d) rows within 11 um; Fig. 2(f) horizontal 116 um, vertical from the loop end 31 um above the row to full width 73 um below it] |
| Minimum bend radius | 9.0 um (Euler, p 0.5, 90 deg footprint 12.8 um) | [measured: Fig. 2(e); Fig. 2(f) loop bends about 10 um] |
| Bends | Euler p 0.5 everywhere, one S-bend per lateral offset; 25 um minimum radius on the input and output fans | [assumed: p 0.5; fan radius 2.8x the minimum on sparse fans] |
| Network pitch | 80 um | [paper: p.5] |
| Crossing | plus-shaped 6 um ridge crossing, cell half size 5.3 um (ridge half width plus slab band), slab corners; about 0.015 dB calculated | [paper: p.5 Fig. 3(a), 3(d)] [assumed: cell boundary] |

## 1x2 switch cell

| Item | Value | Locator / tag |
|---|---|---|
| Type | symmetric MZI, two thermo-optic phase shifters, two adiabatic 50/50 splitters of shallow-etched ridges | [paper: p.4 Sec. 3.1] |
| Cell pitch in a unit | 94 um (7 cells) | [measured: Fig. 2(b) 50.17 px] |
| Port positions | forks at +-659 um from the trench centre, ports +-5 um about the cell axis | [measured: Fig. 2(b)] [estimate: 4-7 um port half spacing] |
| Splitter | two parallel guides, gap 0.3 um, to 137 um from the trench centre, fork S-bend 40 um | [measured: Fig. 2(c) coupled section end] [estimate: fork 30-50 um] [assumed: gap and width taper not stated, drawn as two parallel guides] |
| Arms | +-16.9 um from the axis, final separation reached 86 um from the trench centre | [measured: Fig. 2(c)] |
| Substrate-removal region | two rounded lobes, 156.6 x 36.2 um, corner radius 4 um | [paper: p.4 trenches and partial substrate removal] [measured: Fig. 2(c)] [estimate: corner 3-5 um] |
| Trench windows | 6 x 4 per cell, 20.3 x 9.44 um, column pitch 24.95 um, rows 9.44 and 26.8 um from the axis | [measured: Fig. 2(c)] |
| Heaters | TiN, 2 per cell, 224 on the chip, about 1 kOhm, bar 7 um wide (15-22 um from the axis) over each arm, 165 um long, contacts at +-84.6 um; heaters of neighbouring cells 50 um apart | [paper: p.4 224 heaters, TiN, about 1 kOhm, about 50 um apart] [measured: Fig. 2(c)] |
| Heater contacts | VIA1 3 um, M2 landing 6 um, TiN tab 4 um | [assumed: below the picture's resolution] |

## Units, couplers and fans

| Item | Value | Locator / tag |
|---|---|---|
| Unit outputs | 8 at 80 um pitch, ridge edges from 897 um east of the trench centre (Fig. 2(b) x 925 px) | [paper: p.5] [measured: Fig. 2(b)] |
| Unit loops | right loops reach 73 um, small left loops 64 um, big left loops 114 um past the fork | [measured: Fig. 2(b)] |
| Input units | trench column x 380 px, unit pitch 640 um | [measured: Fig. 2(a)] |
| Output units | input units rotated by 90 deg, trench row y 2204 px | [measured: Fig. 2(a)] [assumed: rotation rather than mirror: the 1x8 unit of Fig. 2(b) is top / bottom symmetric (left loops rows 1-3 and 5-7, right loops 3-5, the fan mirror-symmetric), so both draw the same geometry up to the order of port labels and heater leads; Fig. 2(a) does not resolve that order; Fig. 2(c) fits a rotated output cell (ground line east of the trench)] |
| Couplers | silicon inverse taper 0.2 to 0.5 um over 200 um, 281 um long, SiO2 cantilever opening 94-281 um from the facet, 40 um wide | [paper: p.6 inverse taper, 6 x 6 um SiO2 cantilever] [measured: Fig. 2(a) purple bars x 30-90 px, 12-13 px tall] [assumed: tip width and taper length] |
| Input couplers | y 860.5 + 41.0 (u - 1) px on the left edge | [measured: Fig. 2(a)] |
| Output couplers | x 1452 + 40 k px on the bottom edge | [measured: Fig. 2(a)] |
| Fan lanes | inputs on four lanes 330-375 um from the left edge (bundle x 105-125 px); outputs on four lanes 336-390 um above the bottom edge | [measured: Fig. 2(a)] [assumed: lane pitch 15 / 18 um] |

## Electrical

| Item | Value | Locator / tag |
|---|---|---|
| Nets | 224 signal nets (one per heater) and 2 ground nets (input and output sides) | [paper: p.4 224 heaters on two shared ground pads] |
| Metal | one routing level (M2) for leads, buses and pads, reached from the TiN by VIA1 | [assumed: the stack is not stated; the picture shows one metal colour and no crossing of two lines] |
| Bundle wires | 2 um wide inside the buses, wedges, west bar and south group; 3.85 um pitch on the top bus, bottom bus, west bar, right wedge and south group; 4.385 um on the left wedge | [assumed: width below the picture's resolution] [measured: Fig. 2(a) bundle height against the number of wires present: top bus 3.74-3.92 um (71 gap columns), right wedge 3.87 um (38 gap rows, y 280-1000 px), bottom bus 3.92 um (27 columns)] [estimate: left wedge 4.0-4.6 um from its width] |
| Heater leads | 5.5 um (range 5-6 um) from each heater contact to its ground line and to its bundle lane | [measured: Fig. 2(c) half-level widths 11-13 px = 5.2-6.1 um; Fig. 2(b) 3.3 px = 6.2 um, blur-limited] |
| Pad leads | 28 um from the bus or wedge edge to each pad (upper-row leads between the lower-row pads, outer-column leads between the inner-column pads); the top-most right pad's lead 24.8 um (24.84 um drawn), between the top bus and the next lead | [measured: Fig. 2(a) half-level duty cycle 0.40-0.55 of the 62.8 um lead pitch on seven regions = 25-34 um, bar centres on the pad centres] |
| Input side | heater leads east into the left wedge (east edge x 566 px), 14 wires west along a bar to the first pads, the rest up the top bus (south edge y 262 px) to two staggered pad rows of 56 | [measured: Fig. 2(a)] |
| Output side | heater leads north into the bottom bus (north edge y 2019.7 px, 2017-2022 over x 950-2250), east into the right wedge (west edge x 2305 px), to two staggered pad columns of 56; 18 wires of the lowest pads turn south, packed east of the ground line (band x 2411-2435 px) | [measured: Fig. 2(a)] |
| Pads | top upper row 106 x 112 um, top lower 84 x 106 um, pitch 40.195 px; right inner 128 x 81 um, right outer 128 x 87 um, pitch 40.09 px; openings 3 um inside the edge | [measured: Fig. 2(a)] [assumed: opening inset] |
| Ground | 9.4 um along the cells: 188 um west of the input cells, 188 um south of the output trench row, and beside the south group; 25 um (range 15-30 um) on the routes away from the units: input pad-down arm (centre x 102.8 px) and horizontal arm (centre y 183.0 px) to the top-left pad, output vertical below the south group (west edge x 2411 px) and arm into the bottom-right pad (centre y 2521.5 px) | [measured: Fig. 2(b) ground bus 5 px, Fig. 2(c) 18 px = 8.5 um; Fig. 2(a) routes 11.2-11.8 px FWHM with a peak near the pad level, deblurred with the pad-edge blur 6.7-10 px: 15-28 um] |
| Every heater | both ends on metal: signal end to its own pad, other end to its side's ground pad | [paper: p.4] |

## Not stated, and how each is handled

| Item | Handling |
|---|---|
| Narrow-waveguide width | 0.5 um [assumed] |
| Splitter gap, width taper, length of the coupled section's taper | two parallel 0.5 um guides at 0.3 um gap [assumed]; coupled-section extent measured |
| Inverse-taper tip and length | 0.2 um over 200 um [assumed] |
| Metal stack, bundle wire width, via size, pad openings | one level, 2 um bundle wires, 3 um vias, 3 um inset [assumed]; lead, pad-lead and ground-route widths measured (Electrical) |
| Profile of the transition | the form w1 - (w1 - w0) (exp(-d / L) - exp(-T / L)) / (1 - exp(-T / L)); L fitted on Fig. 2(e)-(f) [measured] |

## Not drawn

| Item | Reason |
|---|---|
| Bright strip along the left facet (x 5-25 px) | not identified (facet polish or cleave edge); not a design feature the source names |
| Bright film over both unit arrays: on Fig. 2(a) x 316-566 px, y 170-1830 px over the input units (L 114-117 against 52-82 around) and x about 1000-2420 px, y 2051-2290 px over the output units (L 103-147), with the heater leads as dark lines in it; on Fig. 2(b) the pink region x 345-760 2b px around the switch cells, its west edge on the ground line. The 15-17 px bright band at Fig. 2(a) x 311-333 px is this region's west edge over the 9.4 um ground line, not a wide ground bus | not named by the paper; its identity (cladding opening, passivation or a metal fill) is not resolved on Fig. 2(a)-(c), so no layer or outline is drawn |

## Residuals and open readings

| Item | Reading |
|---|---|
| Network placement | verticals: picture - layout dx median -1.5 px (y 500-540), 0.0 (y 1000-1040), +3.0 (y 1500-1540), +4.0 (y 1860-1890), at most 6 px (19 um), the long lines lean 0.21 deg; rows barely visible on Fig. 2(a), 14 of 59 matched at x 700-760 px within 7 px. Within the 30 um bound of scale.yaml; not corrected (the photograph is not one rigid frame) |
| Bundle edges | on the top bus, the right wedge and the bottom bus the picture's bundle reads 17-23 um wider than its wires at the measured pitch (a constant offset at every x: 7.4-7.6 px, 7.1 px and 5.5 px), so its lead-side edge sits 5-8 px further out than drawn; the pad-lead bars end there. Not resolved (a wider outer wire, wider bus wires or a feature under the bundle); not drawn |
| Vertical ends | on Fig. 2(d) the verticals keep the ridge contrast to 2d y 572 px, about 15 px (54 um) further south than the drawn ridge ends; on Fig. 2(a) the verticals show a bright end at y 1920-1950 px, 3-33 px (10-100 um) south of the drawn rib ends (y 1917 px). The output units' S-bend ends (897 um from the trench row, taken from the input units of Fig. 2(b)) may sit 40-100 um closer to the trench row; not changed |
| Transition profile reading | the fit above gives a nearly linear concave profile; a reading of the bright-core width of Fig. 2(f) at a different half level (60 % of the full width at 44 um from the tip, L about 40-50 um) was not reproduced here (0.38-0.45 at 42-44 um) |
