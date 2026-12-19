# Parameter sheet: InGaAsP/InP 4 x 4 dilated Benes hybrid MZI-SOA switch (Ding et al., 2018)

Paper: M. Ding, A. Wonfor, Q. Cheng, R. V. Penty and I. H. White, "Hybrid MZI-SOA InGaAs/InP Photonic Integrated
Switches", IEEE J. Sel. Topics Quantum Electron. 24(1), 3600108 (2018), doi:10.1109/JSTQE.2017.2759278, 8 pages.
License as printed (p.1): "1077-260X © 2017 IEEE. Personal use is permitted, but republication/redistribution requires
IEEE permission." Fabrication: open-access generic InGaAsP foundry within the EU FP7 PARADIGM project, multi-project
wafer (p.3 Sec. III).

Tags: `[paper: p.N ...]`, `[atlas: component_id]`, `[measured: ...]` (image px of `references/fig3b_work.png`, origin top
left, y down), `[estimate: range]`, `[assumed: reason]`. Scale 3.448 um/px. Full per-value tags: config/cells.yaml (um),
config/placement.yaml (px), config/scale.yaml.

## Figures

| Figure | Embedded image | Use |
|---|---|---|
| Fig. 3(b), p.3, "Photograph of the 4 x 4 dilated Benes hybrid switch", with 6 mm and 4 mm arrows | img_p03_1.png (2000 x 2314 px, both panels), panel (b) at x 150-2000, y 1180-2314 | die picture: placement of pads, SOAs, modulators, lanes, crossings, shuffle |
| Fig. 3(a), p.3, "Layout ... folded to fit into a 4 mm x 6 mm sector" | img_p03_1.png, upper panel | topology: shuffle (which output feeds which input, nesting, 8 crossings), in-block crossings |
| Fig. 2, p.3, schematic of the 4 x 4 dilated Benes switch | | topology check: four 2 x 2 dilated blocks of four MZIs and eight SOAs |
| Fig. 1, p.3, basic operation of the hybrid MZI-SOA switch | | one MZI: 2 x 2 MMI, both arms biased, 2 x 2 MMI, an SOA on each output |
| Fig. 5, p.4, power budget of one path | | bend kinds: S-bends and circular bends only |

Black boxes and lettering on the photograph (block frames, port labels) are annotations, not chip features.

## Die picture and frame

| Item | Value | Tag |
|---|---|---|
| Working picture | 1850 x 1232 px: panel (b) cropped and stretched vertically by 1.0862 (bicubic) by picture.py | [measured: die 1739.9 x 1067.9 px on the embedded image against the 6 mm x 4 mm arrows] |
| Web picture | the unstretched panel crop (references/fig3b_panel.png), not the working copy | |
| Die outline | x 50.0-1789.9 px, y 65.4-1225.6 px | [measured: half-intensity edges] |
| Orientation | as published: inputs and outputs at the west edge, shuffle at the east edge | [paper: p.3 Sec. III] |
| Pixel convention | x_um = x_px * s, y_um = (1232 - y_px) * s | |

## Scale (no scale bar)

| Line | px | physical | implied um/px | Use |
|---|---|---|---|---|
| Die width, half-intensity edges (arrow ticks 1723.5 px) | 1739.9 | 6 mm [paper: p.3 Fig. 3(b) arrow; Sec. III sector] | 3.448 (3.481 from the ticks) | primary |
| Die height, embedded image | 1067.9 | 4 mm [paper: p.3 Fig. 3(b) arrow] | 3.746 (3.824 from the ticks) | sets the vertical stretch 1.0862, not the scale |
| Pad columns of the 1000 um modulators | 287.5 | 1000 um [paper: p.3 Sec. III] | 3.40-3.55 (3.478) | agrees, assumes pads at the electrode ends |
| Pad columns of the 900 um modulators | 259.7 | 900 um [paper: p.3 Sec. III] | 3.39-3.54 (3.466) | agrees, same assumption |
| Slopes of the 8 in-block 45 deg diagonals, printed panel | 0.896-0.930 (mean 0.917) | slope 1 if the crossings are 90 deg | stretch 1.075-1.116 | supports the vertical stretch |
| Round pads, ellipse fits on the printed panel | x/y 1.019 median (IQR 0.957-1.103) | round if drawn as circles (not stated) | stretch 0.96-1.10 | contradicts the vertical stretch |

Used: 3.448 um/px, range 3.44-3.49. The panel reads squeezed vertically on the page (1.086-1.099 from the die edges and
the 4 mm arrow ticks); the horizontal scale is checked by the stated modulator lengths (length ratio 1.107 on the picture
against 1.111 stated). Vertically, the 45 deg in-block diagonals support the 1.0862 stretch and the round pads argue
against it (round on the printed panel, 7 percent tall on the working copy): the vertical scale is right to about +-4
percent. The stretch is kept.

## Stated values

| Quantity | Value | Tag |
|---|---|---|
| Ports | 4 inputs and 4 outputs at one edge; each the outer pair of a 2 x 2 dilated block, of which only one is on at a time, so the outer ports work as 1 x 2 and 2 x 1 elements | [paper: p.3 Sec. III] |
| Function | 4 x 4 dilated Benes switch of MZIs with SOAs; two cascaded 2 x 2 dilated blocks per path | [paper: p.3 Sec. III, Fig. 2] [atlas: cmp_lit_ding2017_benes_4x4] |
| Blocks | four 2 x 2 dilated building blocks, each four MZIs and eight SOAs (16 MZIs, 32 SOAs) | [paper: p.3 Fig. 2 caption] |
| MZI | 2 x 2 MMI couplers, QCSE phase modulators; both outputs linked to short SOAs | [paper: p.3 Fig. 1, Sec. III] [atlas: cmp_lit_ding2017_mzi_element] [atlas: cmp_lit_ding2017_mmi] |
| Phase modulators | 1000 um long, or 900 um where necessary to fit the sector; Vpi 9 V and 9.5 V | [paper: p.3 Sec. III; p.4 Sec. IV-A] |
| Electrodes | transmission-line electrodes whose matched terminations are omitted ("reflections from the terminations are not significant") | [paper: p.3 Sec. III] |
| SOAs | 230 um after each MZI, 250 um for those connected to the shuffle; MQW core, shallow etched, TE gain | [paper: p.3 Sec. III] [atlas: cmp_lit_ding2017_soa_230um] [atlas: cmp_lit_ding2017_soa_250um] |
| Transitions | strong-to-weak transitions between SOAs (shallow) and deep-etched passive guides | [paper: p.3 Sec. III] [atlas: cmp_lit_ding2017_strong_weak_transition] |
| Passive guides | deep etched, bulk core; 6 dB/cm | [paper: p.3 Sec. III; p.4 Sec. IV-A] [atlas: cmp_lit_ding2017_deep_wg] |
| Bends | S-bends (0.2 dB) and circular bends (0.2 dB) on the path | [paper: p.4 Sec. IV-A, Fig. 5] [atlas: cmp_lit_ding2017_s_bend] [atlas: cmp_lit_ding2017_circular_bend] |
| Die / sector | 4 mm x 6 mm; folded: four input and four output ports at the same edge, shuffle at the opposing end | [paper: p.1 Abstract; p.3 Sec. III] |
| Coupling | lensed fibres, 2.5 um spot | [paper: p.4 Sec. IV] |

Not stated: guide width, MMI size, arm pitch, bend radii, electrode and contact plan, pad sizes, the common (substrate)
contact, spot-size converters. Each drawn value is tagged below.

## Picture findings

| Feature | Value | Tag |
|---|---|---|
| Round pads | 64, 19.1 +- 1.0 px across (66 um); 71 x 76 um on the stretched working copy, round on the printed panel; drawn as 66 um circles. Four per MZI: two columns at the modulator ends, one pad above and one below the lane, i.e. one pad at each end of each arm electrode (feed and unterminated end) | [measured: half-height masks]; [paper: p.3 Sec. III, terminations omitted] |
| Modulator class | pad columns 285.8-290.0 px apart (1000 um: input block 1, last modulator of lane 4 in the output block 3-4) or 258.7-261.4 px (900 um: the rest) | [measured] |
| Modulator band | one band 19 px wide at half depth over each modulator; the two arms are not resolved | [measured] |
| Leads | brown diagonal leads from each round pad to the end of the band | [measured] |
| L pads | 32 gold L shapes; the foot covers the SOA, the bar (28 x 29-30 px, 97 x 100 um) rises north at the west end (upper SOA) or falls south at the east end (lower SOA); gold feet 237-245 um long (68.8 px median of 8, 71 px in a second reading) over the 250 um SOAs and 203-214 um (58.9 px median of 24, 62 px) over the 230 um SOAs, shorter than the stated SOA sections | [measured: half-height lengths] |
| Transitions | dark red segments 21-24 px (75 um) on both sides of each SOA contact | [measured] |
| Lanes | the two coupler inputs part about 118 px before the modulator, the outputs about 108.5 px after it | [measured] |
| Input facets | two guides per input lane, 9-12 px apart at the edge | [measured] |
| Output facets | the two SOA guides of each last stage run straight to the west edge at the SOA pitch | [measured] |
| In-block crossings | one crossing of two 45 deg diagonals between the two columns of each block (slopes 0.96-1.10) | [measured] [paper: p.3 Fig. 2] |
| Shuffle | eight guides east of the input blocks, nested verticals, eight crossings (dots visible), circular corners about 32 px | [measured] [paper: p.3 Fig. 3(a) topology] |
| Die marks | a reddish lattice square and a pale glyph between the blocks, not legible | [measured]; withheld |
| Debris | dark specks at about (1673, 890), (1678, 949) and (1753, 422) px and a dark dash about 8 px long at about (1651, 1143) px in the shuffle field: isolated, no guide or metal shape; not chip features, not drawn | [measured] |
| In-block corners | circular-corner fits to the guide ridge: the 8 corners from the SOA rows into the diagonals 124-215 um (median 146 um; fit rms 0.4-0.8 px against 1.2-2.8 px for a sharp corner); the 8 corners from the diagonals into the coupler inputs not measurable (the corner ends 1.2 px from the other input guide of the same coupler, the ridges merge; fits 28-108 um, no better than a sharp corner) | [measured] |

## Drawn values

| Quantity | Value | Tag |
|---|---|---|
| Guide width | 2.0 um | [assumed: not stated; deep-etched generic InP guides are 1.5-2 um, under one picture px] |
| 2 x 2 MMI | 180 x 8 um, ports at +-2 um, 100 um S-bend fans to the arms | [assumed: not resolved] |
| Arm pitch, electrode | 30 um, 22 um wide electrodes on both arms | [estimate: 25-35 um and 18-26 um, from the 19 px band] |
| Leads | 12 um wide, straight from the pad centre to 45 um inside the electrode end (about 51 deg); 6 um square contact window under each pad; one lead at each end of each electrode | width [estimate: 10-17 um]; landing [measured: 40-55 um, lead centroids 12-22 px from the lane on all 64 leads, extrapolated to the arm]; window [assumed]; [paper: p.3 Sec. III, terminations omitted] |
| Round pads | 66 um diameter; opening over the pad, 5 um inside the edge | [measured]; opening [measured: bare gold on the photograph], inset [assumed: not resolved] |
| SOA | stated length, 75 um transitions each side (8 um wide markers), 4 um active marker, 6 um contact strip as long as the gold foot (window 5 um inside its ends, 1.5 um inside its sides) | length [paper: p.3]; transitions [measured: length]; marker widths, strip and window [assumed] |
| L pads | foot 208 um (230 um SOAs) or 241 um (250 um SOAs) x 50 um, centred on the SOA; bar 97 x 100 um; opening 5 um inside the bar | foot length [measured: 203-214 / 237-245 um]; foot width [estimate: 45-62 um]; bar [measured]; opening [measured: bare gold], inset [assumed] |
| In-block corners | circular: 145 um from the SOA rows into the 45 deg diagonals, 100 um from the diagonals into the coupler inputs | 145 [measured: 124-215 um, median 146]; 100 [assumed: not measurable, at most 132 um fits the straight]; circular [paper: p.4 Fig. 5] |
| Shuffle corners | circular, 110 um | [measured: about 32 px]; [paper: p.4 Fig. 5] |
| S-bends | Euler (p 0.5), one per offset run: fans 130-400 um, lanes between stages 1518-2076 um, facet routes 727-770 um | drawn: the radius follows from the run and offset between the measured SOA rows, coupler ports and facet rows (fan runs assumed); not measured on the picture |
| Crossings | 90 deg, arms 15 um | [assumed: not resolved] |
| Facets | 20 um straight stubs at the west edge; no spot-size converter | [assumed] |

## Open points

- Facets: drawn as 8 + 8 guide ends, two per counted port, both used by the dilated blocks (p.3 Sec. III, Fig. 3(a)).
- The arms, MMI couplers and fans are not resolved (one blurred band and line); their sizes are assumed.
- The vertical scale is right to about +-4 percent: the 4 mm arrow and the 45 deg diagonals support the stretch, the round
  pads (round on the printed panel) argue against it.
- Two shuffle verticals of input 4 (x 1568 and 1576 px) lie under an annotation box line and are estimated.
- The common contact of the modulators and SOAs (substrate) and any pad on it are not stated and not drawn.
