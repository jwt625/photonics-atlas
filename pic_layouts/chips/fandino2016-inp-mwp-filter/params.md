# Parameter sheet: Fandino et al. 2016, monolithic InP microwave photonic filter

Source: J. S. Fandino, P. Munoz, D. Domenech, J. Capmany, "A monolithic integrated photonic microwave filter", Nature
Photonics (2016), doi:10.1038/nphoton.2016.233; read from the arXiv copy 1612.06999 (12 pages, dated 2016-12-22,
title there "A Monolithic Integrated Microwave Photonics Filter"). Atlas source id `lit:fandino2016`. License: none
printed in the arXiv copy (no license or copyright line on any page). Locators: page numbers of the arXiv copy.

Tags: `[paper: p.N ...]`, `[atlas: component_id]`, `[measured: ...]` (on the die photograph, image px of
`references/fig1d.png`, origin top left), `[estimate: range]`, `[assumed]` (with reason). Scale for px -> um: 7.81
um/px (config/scale.yaml). Full per-value tags and px readings: config/placement.yaml (anchors), config/cells.yaml
(cell values), config/scale.yaml, config/marks.yaml.

## Die photograph

| Item | Value | Locator / tag |
|---|---|---|
| Figure | Fig. 1(d), "Picture of a fabricated die (6x4 mm2)" | [paper: p.4 figure, caption pp.4-5] |
| Embedded image | `img_p04_1.png`, 2606 x 1357 px; panel (d) cropped without resampling at (926, 792, 1706, 1312) px -> `references/fig1d.png`, 780 x 520 px | [measured] |
| Scale bar | none | [measured] |
| Rotation | 0 deg (the two upper racetrack tops read y 139.1 and 138.6 px, 300 px apart) | [measured] |
| Die outline | x 9.5-774.5 px, y 9.5-518.5 px (yellow edge line on the left and top; the right and bottom edges are photo cuts at x 775.5 and y 519.5 px, the die may extend past them) | [measured] |
| Companion views | Fig. 1(b) block diagram (p.4, page vectors: TL 1, TL 2, MZM, PM, RAMZI, 3 dB coupler, PD 1-4, RF pads 1-4, Input, Output, Aux. out 1-3); Fig. 1(c) 3D layout render; Fig. 2(a) RAMZI diagram | [paper: p.4; p.5] |

## Scale (no scale bar)

| Line | px | physical | implied um/px | Locator / tag |
|---|---|---|---|---|
| Die width (one-sided) | at least 767 | 6000 um | at most 7.82 | [paper: pp.4-5 Fig. 1 caption (d), 6x4 mm2]; [measured: right edge is a photo cut] |
| Die height (one-sided) | at least 511 | 4000 um | at most 7.83 | [paper: pp.4-5]; [measured: bottom edge is a photo cut] |
| Pad-row symmetry | about 515.5 | 4000 um | 7.74-7.77 (7.76) | [estimate: south pad row inset like the north row, 16.5 px from the edge line] |
| Routing corner, circle fit (check) | 18.7-19.8 (19.2) | 150 um | 7.59-8.03 (7.81) | [paper: p.9 tight bending radius of 150 um]; [measured: six clean corners, rms 0.06-0.10 px] |
| Racetrack perimeter (check) | about 522 | 20 GHz FSR | group index 3.67-3.69 at 7.81 (perimeters 4062-4092 um as drawn) | [paper: p.4 FSR designed to be 20 GHz]; group index not stated |

Result: 7.81 um/px, interval 7.74-7.83: the lower end from the pad-row symmetry line, the upper end the one-sided die
bounds (7.82 / 7.83 um/px, if the die is at least the nominal 6 x 4 mm2; dicing tolerance not stated).

## Platform and waveguide

| Quantity | Value | Locator / tag |
|---|---|---|
| Platform | non-insulating InP generic platform (Oclaro MPW run): InGaAsP MQW core on n-doped InP substrate, p-doped InP cladding | [paper: p.9] [atlas: cmp_lit_fandino2016_inp_waveguide] |
| Etch depth | about 3.6 um from the top of the p-doped region (deep etch) | [paper: p.9]; no etch layer drawn (one WG layer) |
| Waveguide width | 1.5 um | [paper: p.9] [atlas: cmp_lit_fandino2016_inp_waveguide] |
| Minimum bend radius | 150 um | [paper: p.9]; corners the picture resolves are circular arcs of the stated 150 um (circle fits 143-158 um; the phase modulator return corner 169 um as fitted; the 2 x 3 MZI loop bottom 169 um, fits 167-175 um; the laser 2 line's upper west corner 154 um, fits 153-158 um, the most the measured rise leaves); other corners Euler (p 0.5) at 150 um unless the measured waypoints leave less room: 30 route cells, drawn minimum 47.4-137.8 um, each with its own floor (drawn minimum x 0.98) and reason in config/checks.yaml; the build logs every corner reduction and fails on an unlisted one |
| Propagation loss | about 5.5 dB/cm | [paper: p.4, p.9] [atlas: cmp_lit_fandino2016_inp_waveguide-m1] |
| Spot-size converters | angled, vertical and lateral tapers, coupling loss below 1 dB | [paper: p.9] [atlas: cmp_lit_fandino2016_ssc]; plan view not resolved: withheld; facet points on the left facet (about 7.5 deg) and, for the two aux inputs, on the right facet (straight guides at 6.8 deg) [measured] |
| Pads | up to 48 DC pads on the upper / lower facets, up to 4 RF pads close to the right facet, wire bonded | [paper: p.9] |

## Topology and stated counts

| Item | Value | Locator / tag |
|---|---|---|
| Signal chain | TL 1 -> dual-drive MZM (SSB modulation) -> RAMZI filter input -> one output to PD 4; other input via the Input waveguide, other output via the Output waveguide, both to spot-size converters on the same facet | [paper: p.3] |
| Lasers | 2 tunable DBR lasers (TL 1 for the filter, an extra one, TL 2, for characterization) | [paper: p.3; p.4 Fig. 1(b)] |
| MZM | symmetric MZI, one electro-optic phase shifter per arm, driven through RF pads 2 and 3 | [paper: p.3; p.9] |
| Phase modulator | 1, on the TL 2 line, RF pad 4 | [paper: p.3; p.4 Fig. 1(b)] |
| RAMZI | 4th-order Chebyshev type II, symmetric MZI loaded with 4 rings of equal perimeter, 2 3 dB couplers, custom tapered-body 2 x 2 MMI ring couplers, 6 thermo-optic heaters, FSR 20 GHz | [paper: pp.3-4; p.9] [atlas: cmp_lit_fandino2016_ramzi_filter] |
| 3 dB coupler | joins the Input waveguide and the PM line before the filter | [paper: p.4 Fig. 1(b)] |
| 2 x 3 MZI | tunable, three DC photodiodes at its output (PD 1-3) with taps to Aux. out 1-3, two DC pads | [paper: p.3; p.4 Fig. 1(b)] |
| Photodiodes | 4 (PD 4 at the filter output, RF pad 1; PD 1-3 at the 2 x 3 MZI) | [paper: p.3; p.4 Fig. 1(b)] |
| RF pads | 4 | [paper: p.4 Fig. 1(b); p.9] |

## Measured component values (not stated in the paper)

| Quantity | Value | Tag |
|---|---|---|
| RAMZI 3 dB couplers | 2 x 2 MMI, length 24 px (188 um; bands 19.5 and 28 px), width 16 um | [measured]; width [estimate: 8-30 um] |
| Ring couplers | 160.5 px (1254 um) long, tapered over 51 px at each end, end / middle width 8 / 16 um | [measured]; widths [estimate] |
| Racetrack turns | circular, R 247.5-252.2 um (circle fit 29.9-32 px) | [measured]; an Euler turn of the same diameter would reach 52 px past the tangent against 32 px on the picture |
| MZM splitter / combiner | 1 x 2 MMI 12 px (94 um) / 2 x 2 MMI 41 px (320 um, body y 317.8-358.8 px; the band to y 363 px is the two outputs under the blur, from the output U circle fit) | [measured]; splitter type [assumed] (not stated) |
| MZM electrodes | arms 13.5 px apart; electrodes y 197-290.6 px (west; gold from y 199 px, bare guide above) and 150-245.6 px (east), width 28 um | [measured: width 25-33 um from edge pairs] |
| PM electrode (the phase modulator on the TL 2 line; [paper: p.3; p.4 Fig. 1(b)]) | y 108-200.3 px, width 28 um | [measured: width 25-33 um] |
| 3 dB coupler (Input / PM) | 2 x 2 MMI 42 px (328 um), body y 267-309 px, width 16 um | [measured: single band y 262-309 px; the outputs resolve above y 261 px and the east output's vertical tangent (circle fits) is at y 265-268 px, so the face is set at y 267 px]; width [estimate] |
| 2 x 3 MZI couplers | 2 x 2 MMI 45 px (351 um); 3 x 3 MMI 75 px (586 um), width 24 um | [measured]; widths [estimate] |
| Tap couplers | 1 x 2 MMI 23 px (180 um), three rows | [measured] |
| Photodiodes | stubs 15 px (117 um), contact 5 px | [measured]; absorber not resolved |
| Lasers | waveguides x 232.2-401 px at y 74.0 px (TL 1) and 422.3-592 px at y 65.9 px (TL 2), each on the centre line of its bright contact bar; four section electrodes each: a pad box (y 56-70.4 px TL 1, 47.5-62.1 px TL 2) joined to a contact strip on the ridge across the bar (y 70.4-77.6 px TL 1, 62.1-69.7 px TL 2, 56-59 um), split at the measured gaps (TL 1 x 298-299, 316.3-317.3, 381.1-385.0 px; TL 2 x 488.3-489.3, 506.2-507.2, 571.1-575.3 px); section 3's pad also joins its strip through a lower link that ends at the gap before section 4 (TL 1 x 357.5-381.1 px up to y 66.2 px; TL 2 x 548.3-571.1 px up to y 58.2 px), 0.9 px (7 um, TL 1) and 1.4 px (11 um, TL 2) short of box 4 [estimate: only a shallow dip or no clear seam on the picture; kept apart because section 4 has its own pad]; section 4 strip TL 1 x 385.0-392.6 px, TL 2 x 575.3-582.5 px; the ridge east of it is bare (blue) | [measured: half-level edges of the bar on luminance columns every 10-15 px; gaps from luminance and red-minus-blue dips along rows on the bar; the two narrow gaps per laser are under the blur, about 1 px wide [estimate: 0.6-1.3 px from the dip depth], drawn 1 px inside the pad-box gap; config/placement.yaml tl1 / tl2]; a phase shifting section of TL 1 is stated (tuned 0-150 uA, [paper: p.6 Fig. 3 caption (c, e); p.7]); which of the four electrodes it is, and the other sections' roles, are not stated |
| Heaters | lead ends 26-28 px apart (seven heaters: six RAMZI, one 2 x 3 MZI); strip 4 um, contacts 12 um | [measured] lead ends; strip and contacts [assumed] |
| Crossings | 8 (7 routing, 1 in the 2 x 3 MZI delay arm at 55 deg) | [measured]; plan view not resolved, plain crossings [assumed] |
| DC pads | 16 north (y 25.3 px), 16 south (y 508.8 px), 12 x 12 px (94 um), 32 px pitch | [measured: width median 11.91 px over 32 pads; height at least 10 px, the outer edges under the edge waveguide bundles, drawn square] |
| RF pads | 4 round, 13 px across, x 762.5 px; numbered by function (pad 1 PD 4, pads 2-3 the MZM arms, pad 4 the PM), south to north on the die | [measured]; pad 2 = west MZM arm [assumed] |
| Leads / RF lines | 25 DC leads 30 um wide (27-34 um), 4 RF lines 30 um wide (31-38 um); corners rounded at 20 um centre-line radius; pads t11, t12 and b10-b14 have no lead | [measured]; corner radius [estimate: 8-24 um] |

## Electrical regions

| Region | Drawn / withheld |
|---|---|
| North pad row: t01-t06 to the three upper heaters (upper-left and upper-right racetracks, upper arm), t07-t10 to TL 1, t13-t16 to TL 2 | drawn |
| South pad row: b01-b06 to the lower racetrack and lower arm heaters, b07-b09 to PD 1-3, b15-b16 to the 2 x 3 MZI heater | drawn |
| RF column: pad 1 to PD 4, pads 2-3 to the MZM electrodes, pad 4 to the PM | drawn |
| Substrate (n-side) return | withheld: not on the picture |
| Laser section contacts on the ridge (both lasers): pad box, contact strip over the waveguide and, for section 3, the lower link that ends at the gap before section 4, one island per section | drawn |
| Gold segment on the west MZM arm (x 710-717 px, y 151-160 px, apart from the electrode) | withheld: identity not resolved |
| Four bright dots on the lower filter arm heater leads | withheld: identity not resolved |

## Text and marks

"VLC-PARADIGM", "Run 3", "Output", "Input", the "VLC PHOTONICS" logo with its frame: drawn in the default font in
the measured glyph boxes (config/marks.yaml); the logo letters hollow (1 px outline), as on the picture. Withheld: two
faint green glyphs near the logo (not legible) and the blue layer seen at the laser east ends where the contact metal
stops (gap between sections 3 and 4 and the ridge east of section 4; the metal gaps are drawn; the blue band under the
laser rows in Fig. 1(c), p.4, function not stated, layer not resolved).

## Edge waveguide bundles

Four guides along the north edge and four along the south edge, facet to facet, not part of the paper's circuit
(drawn unconnected, block "edge"). Count [measured: four luminance maxima where each corner fan reaches a facet, on
9x enhanced crops; Fig. 1(c) p.4 draws about four lines per edge]; facet ends and fan extents [measured]; run positions
[estimate]: the band is saturated along the run, so the four guides are spread over it at 1 px pitch; S-bend shapes
not resolved (Euler). North-east fan [measured]: the guides leave the band at x 720-722 px and pass outside the laser 2
line's east corner (no crossing on the picture), reaching their facet rows by x 756-766 px. South-east [measured]: the
bundle rises about 5 px over x 570-672 px to a run whose envelope is y 507.6-517.4 px (x 672-715 px; guides spread
evenly over it [estimate]), then fans to the facet from x 715 px.

## Not stated in the paper

MMI widths and port positions, ring coupler geometry, heater and electrode sizes, laser section lengths and
functions (except the phase shifting section of TL 1, p.6-7), photodiode length, pad size and pitch, crossing design,
routing, spot-size converter dimensions, layer stack beyond the waveguide cross-section.
