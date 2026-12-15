# Parameter sheet: Rombouts et al. 2025, O-band InP 8 x 8 SOA broadcast-and-select switch

Source: M. Rombouts, A. Rasoulzadeh Zali, S. Andreou, L. Augustin, N. Calabretta, "Densely Integrated Photonic 8x8
Broadcast & Select Space Switch for High-Capacity Interconnects", J. Lightwave Technol. 43(22), 10079 (2025),
doi:10.1109/jlt.2025.3608833. Atlas source id `lit:rombouts2025`. License as printed (p.1): "0733-8724 © 2025 IEEE. All
rights reserved, including rights for text and data mining, and training of artificial intelligence and similar
technologies. Personal use is permitted, but republication/redistribution requires IEEE permission." Locators: pages of
the published PDF (7 pages, first page 10079).

Companion paper, same group and platform: Rombouts et al., J. Lightwave Technol. 43(7), 3141 (2025),
doi:10.1109/jlt.2024.3521501 (4 x 4 switch). Its values are used only where a row says so, and are not statements about
this chip.

Tags: `[paper: p.N ...]`, `[atlas: component_id]`, `[measured: ...]` (on the die photograph, image px of
`references/fig2.png`, origin top left), `[estimate: range]`, `[assumed]` (with reason). Scale for px -> um: 4.00 um/px
(config/scale.yaml). Full per-value tags and px readings: config/placement.yaml (anchors and waypoints),
config/cells.yaml (cell values), config/scale.yaml, config/marks.yaml.

## Die photograph

| Item | Value | Locator / tag |
|---|---|---|
| Figure | Fig. 2, "Photograph of the fabricated chip"; inputs on the right, groups of inputs 2 and 3 merged | [paper: p.2 Fig. 2 caption] |
| Embedded image | 1149 x 1008 px, RGB -> `references/fig2.png` | [measured] |
| Port labels | i1-i8 (right, top to bottom), o1-o8 (left, top to bottom), one label with an arrow at the SOA of the path input 3 to output 3 | [paper: p.2 Fig. 2, page vectors] |
| White frame | one white rectangle is part of the image: bars at x 245-258 and 620-632 px, y 14-27 and 968-982 px; what lies under it is read from both sides | [measured] |
| Scale bar | none | [measured] |
| Rotation | 0 deg (gate bars horizontal within 0.5 px over 130 px) | [measured] |
| Die outline | x 0-1147 px, y 2-1004.5 px (half intensity of the dark outer band) | [measured] |

## Scale (no scale bar)

| Line | px | physical | implied um/px | Locator / tag |
|---|---|---|---|---|
| Die width | 1147 | 4600 um | 3.98-4.02 (4.01) | [paper: p.2 Sec. II, cell size 4 by 4.6 mm] [measured] |
| Die height | 1002.5 | 4000 um | 3.97-4.01 (3.99) | [paper: p.2 Sec. II] [measured] |
| SOA spacing, 28 gaps | 15.19 | 60 um | 3.90-4.03 (3.95) | [paper: p.2 Sec. II] [measured: bar centres] |
| Gate SOA bar (check) | 128.5 | 500 um | 3.82-3.97 | [paper: p.2 Sec. II] [measured: the lead continues one end of the bar, so the bar reads long] |
| Loop of input 3 (check, lower bound) | radius 26.5 | at least 100 um | at least 3.77 | [paper: companion paper, p.3, minimal bending radius 100 um for deeply etched guides] [measured: circle fit, rms 0.14 px] |

Result: 4.00 um/px, interval 3.90-4.03 (the span of the die-size and SOA-spacing lines).

The bottom die edge is uncertain by a few px: an unreadable line of lettering starts near the frame line and runs to the
picture edge, past the drawn edge at y 1004.5 px. The left die edge coincides with the picture border.

## Platform and waveguide

| Quantity | Value | Locator / tag |
|---|---|---|
| Platform | SMART Photonics O-band InP active/passive platform, standard building blocks of the process design kit | [paper: p.2 Sec. II] |
| Waveguide width | 2.0 um | [assumed] not stated; generic InP guides are 1.5-2 um wide, far under the picture's resolution |
| Etch | shallow guides in the shuffle crossings; the rest not stated | [paper: p.2 Sec. II]; one waveguide layer drawn, no etch layer |
| Minimum bend radius | 100 um | [paper: companion paper, p.3]; this paper states none |
| Bend shape | circular arcs at corners; S-bends of two equal arcs | [measured: the input 3 loop fits a circle to 0.14 px rms over 160 deg; two-arc fits of the isolated S-bends, rms 0.02-0.5 px, radii 90-126 um] |
| S-bend radius | 101 um where a 100 um fit describes the tracked guide as well as a free fit (most S-bends); the fitted radius where it is larger | [measured: every S-bend fitted on 6-8x crops in its own window] [estimate: +-10 um; about +-25 um where a lead or a neighbouring guide covers part of the bend] |
| Bends under 100 um | 4 of 1260 guide pieces: path 5 to 4, two turns of 51 um at x 588 px; input 2, upper turn between the first and second splitter, 66 um at x 951 px; path 3 to 2, turn of 72 um at x 590 px; path 1 to 1, offset of 76 um at x 842-867 px | [measured: own circle or two-arc fit each, rms 0.11-0.29 px; path 3 to 2 read between the dark gaps on both sides]; config/cells.yaml `tight_bends` |
| Fits that read below 100 um but are drawn at 101 um | third-stage fork of input 3 (73 um) and first split of input 4 (72 um) | [measured: a 100 um S-bend describes the two arms of the fork together as well, residual 0.23 against 0.24 px for input 3; 0.43 against 0.37 px for input 4] |
| Guide spacing | at least 5.5 um edge to edge outside crossings and the first 60 um of two MMI arms; the closest place lies beside the crossings of the slanted run of path 2 to 2, 5.7 um | drawn value, checked at each build; the picture does not resolve gaps of this size |

## Topology and stated counts

| Item | Value | Locator / tag |
|---|---|---|
| Architecture | broadcast and select: booster SOA, three stages of 1 x 2 MMIs per input, gate SOAs, shuffle with waveguide crossings, three stages of MMIs per output | [paper: p.1 Fig. 1; p.2 Sec. II] |
| Inputs / outputs | 8 / 8 | [paper: p.1] [atlas: cmp_lit_rombouts2025_switch_8x8] |
| Boosters | 8 | [paper: p.2 Sec. II] |
| Gate SOAs | Fig. 1 shows one per path (64 for a full switch); 46 gate bars on the die | [paper: p.1 Fig. 1]; [measured] |
| Connected paths | 48 of 64: 42 with a gate SOA, 6 without an SOA (4 to 2, 4 to 3, 5 to 1, 5 to 4, 6 to 2, 6 to 3) | [measured: every guide followed from the splitter to the combiner]; the paper says the layout is sparse and not all ports could be connected, and gives no count [paper: p.6] |
| Gate bars without a guide to a path | 4: one in the input 3 group, two in the input 6 group, one in the input 7 group; each has a pad, a lead, a guide stub of 7-11 px on the east side and one of 9-12 px on the west side | [measured: east stubs]; [estimate: west stubs, the lead is brighter there for 9-12 px beyond the bar] |
| Combiner MMIs | 56 (7 per output, all present) | [paper: p.2 Sec. II] [measured] |
| Combiner inputs without a path | 16: the guide ends on the die, right after the fan (11, three of them at output 2, x 212 px) or inside the shuffle (5: output 1 for inputs 3, 4 and 6, output 2 for input 5, output 3 for input 7) | [measured]; [estimate: the ends of the open inputs of outputs 1 and 3 in the shuffle, hidden under leads or the printed frame] |
| Splitter MMIs | 42; a full set would be 56. Branches that feed no path are left out on the die, one MMI of input 1 is present with both outputs ending on the die | [measured] |
| Waveguide crossings | 519 | counted from the drawn guides: every place where two of them cross; not stated in the paper |
| Bond pads | 59 (31 top, 28 bottom), 54 with a lead (8 boosters, 46 gates), 5 in the top rows without one | [measured] |

Connected outputs per input (read on the picture; the paths named in the paper's text, tables and figures are all
among them, see the next table):

| Input | Outputs | Without SOA |
|---|---|---|
| 1 | 1, 5, 6, 7, 8 | |
| 2 | 1 to 8 | |
| 3 | 2 to 8 | |
| 4 | 2 to 8 | 2, 3 |
| 5 | 1, 3 to 8 | 1, 4 |
| 6 | 2, 3, 6, 7, 8 | 2, 3 |
| 7 | 1, 6, 7, 8 | |
| 8 | 1, 3, 6, 7, 8 | |

Paths named in the paper, beside the 48 drawn (42 with a gate SOA):

| Where | Paths | Locator |
|---|---|---|
| Fig. 3(b), "for all paths" | 29, all drawn with a gate SOA | [paper: p.3 Fig. 3(b)] |
| Fig. 13(a), "All available paths have been tested" | 26, all drawn with a gate SOA | [paper: p.6 Fig. 13(a); p.5] |
| Drawn with a gate SOA, not in Fig. 3(b) | 13: 1 to 6, 2 to 1, 2 to 3, 2 to 4, 2 to 6, 2 to 7, 3 to 2, 3 to 6, 4 to 6, 4 to 7, 4 to 8, 5 to 5, 8 to 3; the SOA of 2 to 7 is named in Figs. 7-9 | [measured]; [paper: p.4 Figs. 7-9] |
| Drawn without a gate SOA | 6: 4 to 2, 4 to 3, 5 to 1, 5 to 4, 6 to 2, 6 to 3; none of them appears in the paper's data | [measured] |

The 6 guides without a gate SOA are continuous on the picture from the splitter to the combiner. They have no SOA of
their own, so light on them cannot be switched off one path at a time.

The combiner inputs of each output run top to bottom in input order 1 to 8, except output 3: 1, 2, 3, 6, 7, 8, 5, 4
[measured].

## Cells

| Item | Value | Locator / tag |
|---|---|---|
| Gate SOA | 500 um (39 of 46 bars) | [paper: p.2 Sec. II] [atlas: cmp_lit_rombouts2025_switch_path_soa] |
| Gate SOAs of another length | 1 to 5: 550 um; 1 to 6: 390 um; 1 to 7: 700 um; 2 to 3: 600 um [estimate: 500-700]; 2 to 4: 585 um (the bar goes on for about 17 px into the bend to the splitter, drawn as guide only); 2 to 5: 490 um; 8 to 8: 670 um | [paper: p.2 Sec. II, some between 340 and 700 um]; [measured: bar lengths, +-15 um] |
| Booster SOAs | 248-300 um | [paper: p.2 Sec. II, 170-300 um]; [measured: east ends x 1083-1085 px]; [estimate: west ends, +-30 um, the bar merges with the lead or the guide under the metal]; the contact metal of booster 1 goes on west to x 989 px, that of boosters 6 and 7 to x 1006 px [measured], drawn as metal only, not as active section |
| SOA spacing / group gap | 60 um / 120-160 um | [paper: p.2 Sec. II]; drawn rows as measured (14.9-15.4 px) |
| SOA contact bar | 40 um wide over the whole SOA | [estimate: 36-48 um]; the active section (2 um wide) is not seen under the metal [assumed] |
| 1 x 2 MMI | 64 x 8 um, output guides at +-2 um | [estimate: length 52-72 um, width 6-10 um, from the widening before each fork]; port offset [assumed]; centres from the forks, +-4 px in x |
| Crossing | plain guides, 10 um arms; 514 at 90 deg, 5 at 73 deg where path 2 to 2 runs slanted | [assumed] plan view not resolved, not described |
| Bond pad | 112 um, opening 64 um | [measured: 28 px outline, 16 px dark centre] |
| Lead width | 40 um | [estimate: 36-48 um; isolated leads read 12.9-14.2 px (52-57 um) with blur, the leads of boosters 6 and 7 and those at x 854 and 872 px 11.2-12.3 px (45-49 um); three leads at x 560.5, 572 and 583.5 px sit 11.5 px apart, so they are at most about 44 um wide] |
| Lead corners | outer corner cut by 25 um | [measured: cut or rounded by 6-7 px on the picture] |

## Routing read on the picture

- Columns in the shuffle: 36 can be compared with the picture; median offset 0.4 px, 29 under 1 px, largest 3.6 px
  (path 5 to 7 at x 499.5 px; its neighbour is 4 px away and the picture shows one ridge for both). Rows: 80;
  median 0.6 px, 52 under 1 px, 90 % under 2.5 px, largest 3.9 px (path 7 to 6 at y 728 px, seen at 3 of 22 places)
  [measured: brightness profiles along each straight piece, nearest ridge within 4 px]. The larger offsets lie in bundles
  and pairs of 4-8 px pitch where the picture does not separate the single guide, and within 2.4 px at the output facets,
  where the guides wander by 2-4 px over the last 60 px and are drawn straight.
- Eight guides of output 1: drawn at the measured edges of the bundle (y 87-105 px) with an even 2.6 px pitch [estimate].
- Output 2: five guides run east (paths 2 to 2, 3 to 2, 4 to 2, 6 to 2 and the open input for input 5); the inputs for
  inputs 1, 7 and 8 end at x 212 px [measured: their rows go dark at x 211-215 px; five separate lines between x 310
  and 345 px]. Rows east of the bend y 210.5, 215.6, 221.6 and 229.8 px [measured]; the fourth, y 226 px [estimate: a line
  of its own only at x 340-348 px, then merged with the fifth]. West of the bend they keep the 7.6 px pitch of the
  combiner; the rows at y 254 and 261 px run under a lead there [estimate]. Bends 190-224 um [measured: two-arc fits,
  rms 0.5-1.5 px].
- The rows into the other combiners have a pitch of 7.6-8.2 px [measured at the bundle edges] [estimate: even pitch].
- Path 8 to 3, turn at x 513-552 px: seen only between two leads, ridge at (523.5, 850) and (525.5, 853) px [measured].
  An arc of about 210 um fits that ridge but would bend inside the crossings at y 822-830 px and x 555-561 px; drawn as
  two 45 deg bends of 101 um between them, about 2 px from the ridge.
- Output 5, upper arm between the last and the second combiner stage (x 92-108 px): it runs under the edge of a lead,
  whose bright edge at y 588 px is not the guide; drawn as the mirror image of the lower arm, which is seen [estimate].
- Read with less confidence [estimate]: the stub of output 3 for input 7 (x 520-545 px, ends under a lead); the path 8
  to 3; the stub ends for 3 to 1 (y 368 px), 4 to 1 (y 400 px) and 6 to 1 (under the white frame); the last splitter
  MMI of input 2 (under the two leads at x 490-520 px); which of the rows y 872, 887 and 902 px of input 8 goes to
  outputs 1, 6 and 3; which output of the last splitter of input 5 goes to outputs 1 and 4.

## Metal

54 leads, one net per SOA. Every lead was followed from its pad to the contact bar on 3-5x crops; the outer
corners are cut by 25 um [measured: cut or rounded by 25-28 um on the picture]. Leads pass over guides, never over another lead. The lead
of booster 3 continues past the bar to x 1108 px [measured]. The lead of booster 4 and the contact bars of boosters
4, 5 and 8 follow the slightly bent guide on the picture, up to 4 px off the straight bars drawn here [measured]. The
ground contact is not stated and not seen: not drawn.

## Text and marks (layer ETCH_MARK 91/0)

| Item | Value | Locator / tag |
|---|---|---|
| Text | "TU/e", "Designed by AREF", "SPANKE", "By Aref" | [measured: 3-4x crops]; default font stretched to the glyph box, the chip's font is not reproduced |
| Pad numbers | 0 to 15 along the top and the bottom pads | [measured: 0-3 and 10-15 read; 4-9 partly under the white frame, taken as the sequence] |
| Frame line | x 12.8-1135.5 px, y 12-994.5 px, 12 um wide | [measured] [estimate: width 8-16 um] |

## Withheld

- Facet couplers at the 8 input and 8 output facets: the paper couples with lensed fibres, angled guides at the inputs
  and straight ones at the outputs [paper: p.2 Sec. III]; no coupler is described or resolved, so each guide runs to
  the die edge. The input guides are drawn at the measured slope (0.5 to 5 px over the last 60 px).
- The ends of 16 unconnected combiner inputs, 2 splitter outputs and 8 stubs beside the 4 unconnected SOAs: how they are
  terminated is not resolved; the guide is drawn to its end and no termination is added.
- Two lines of gold text near x 990-1038, y 725-757 px: seen, characters not readable.
- A line of lettering at the bottom picture edge, x 432-690, y 997-1008 px: only the upper part is on the picture, the
  characters cannot be read.

Seen, not drawn, function not known: light stubs outside the frame line at x 1136-1149 px, y about 273, 665, 717 and
940 px; the contact bar of path 1 to 6 is yellow at x 363-387 px and white at x 387-411 px.

## Not stated in the paper

Waveguide width and layer stack, minimum bend radius, MMI and crossing design, number of connected paths, number and
size of pads, lead widths, individual SOA lengths, ground contact.
