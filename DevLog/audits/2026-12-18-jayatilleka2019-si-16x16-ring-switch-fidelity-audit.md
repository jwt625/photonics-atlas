---
title: "Fidelity audit: jayatilleka2019-si-16x16-ring-switch"
date: 2026-12-18
mode: fresh-context, read-only (skill step j, fidelity lens)
---

# Fidelity audit: jayatilleka2019-si-16x16-ring-switch (2026-12-18)

Chip `pic_layouts/chips/jayatilleka2019-si-16x16-ring-switch/`. Source: H. Jayatilleka, H. Shoman, L. Chrostowski, S. Shekhar, "Photoconductive heaters
enable control of large-scale silicon photonic ring resonator circuits", Optica 6, 84-91 (2019), read in arXiv:1812.09317 (journal pages; PDF p.1 = Optica
p.84). Audited: the built `outputs/layout.gds`, the LVS manifest and report, `netlist.yaml`, `netlist_gen.py`, `config/`, `cells/`, `blocks/`, `params.md`,
`chip.yaml`, the preview. Nothing rebuilt or edited.

Frames: die px = px of `references/fig5_die.png` (= `img_p05_1.png` x 0-1440, 1.9342 um/px). Close-up px = px of `img_p05_1.png` itself (3250 x 1403; the
close-up occupies x 1790-3100, y 200-1230; 0.12048 um/px). Cell um = the builder's cell frame (origin at close-up px (1942, 1079), x east, y north).

## Verdict

Pass after F1. No high finding. Topology, all stated counts, the 257 nets, the lattice placement (224 pads within 1.2 px rms), the unit cell against the
close-up and every electrical line of the die agree with the paper and the picture. The medium finding is a wrong conflict with the paper recorded in
`params.md` (the ring is 8 um on the close-up). The coordinator's three observations: (1) geometry and identity right, only the render colour is wrong
(F2); (2) the contact is at the right place, due north of the ring; two edges are off by 1.3-1.9 um (F3); (3) the ring radius is 7.96 um, not 7.3 (F1);
the light squares and dark rectangles stay unidentified, positions confirmed (F7 adds the sub-features).

| Id | Severity | Finding |
|---|---|---|
| F1 | medium | Ring "conflict" 7.3 um vs 8 um is a mis-measurement: the ring line on the close-up is 66.1 px = 7.96 um |
| F2 | low | M1 render class solid dark; the picture shows these metal lines as dark outlines with a field-coloured interior (identity and widths confirmed) |
| F3 | low | Outer contact box drawn 1.3 um short on its east side; white square drawn 1.9 um too far west, so in the layout it touches the box |
| F4 | low | Close-up origin about 0.9 um west / 0.4 um north of the visible crossing; slab band of the bus guides 2.7-3.0 um, not 2.0 |
| F5 | low | Doped quarter meets the outer n++ box over 2.8 um only (0.11 um overlap); Fig. 4(a), drawn to scale, is not cited for the heater layout |
| F6 | low | `chip.yaml` micrograph locator says p.87; Fig. 5 is on p.88 |
| F7 | low | Sub-features and edge marks seen but not listed: dots inside the eight light-square units; light marks at every row-guide end in both edge bands |
| F8 | low | `chip.yaml` `platform` states "two metal layers" as fact; it is a reading of the close-up |

## Findings

### F1 (medium) The ring radius is 8 um on the close-up

`params.md`, "Conflicts between text and picture", first item: "the pink ring outline on the close-up measures about 60.6 px = 7.3 um". Re-measured on
`img_p05_1.png`, G channel, rays every 3 deg from the ring centre, rays crossing the blue annotation dropped:

| Edge | Circle fit (close-up px) | Radius | rms |
|---|---|---|---|
| Pink ring line (G minimum, window r 56-76 px) | centre (2020.1, 1012.0) | 66.1 px = 7.96 um | 2.5 px (96 rays) |
| Same line, free sectors only | 126-168 deg: 65.5-68.0 px; 300-348 deg: 64.8-65.8 px | 7.8-8.2 um | |
| White band inside it (G maximum) | centre (2018.4, 1011.5) | 52.6 px = 6.3 um; outer half-level 58-60 px = 7.0-7.2 um | 3.8 px |
| Dark circle inside the white band | centre (2019.6, 1012.1) | 41.7 px = 5.0 um | 0.6 px (72 rays) |

The 7.3 um is the outer half-level of the white band (the slab inside the ring), not the ring. The pink line at 7.96 um is the ring; with the stated 8 um it
gives 0.1210 um/px against the 0.12048 from the 80 um pad (+0.5 %), an independent check of the close-up scale. The ring centre is 69.9 px = 8.42 um from
both guide centres (column x 1949.7, row y 1082, see F4), so radius + gap + core width is 8.42 um (drawn 8.7 with the assumed 0.2 um gap; within the
resolution). The sentence "close-up gives (8.8, 7.9)" under Ring centre uses a centre 4.6 px west of the fitted one.
Fix: delete the conflict; in `params.md` Ring row and `cells.yaml` `ring.radius` add `[measured: close-up, ring line 66.1 px = 7.96 um, circle fit]` as a
consistency line; correct the ring-centre note to (2019.6, 1012.1) px = 8.42 um from both guide centres.

### F2 (low) Metal lines rendered solid dark

Coordinator's point (1). The left band of the cell and the band along its top are one conductor:
- Widths: close-up, the band's two dark edge lines at x 1972 and 2062 px (drawn `ground_tap.x` 3.61-14.46 um = 1972-2062 px, exact). Die, mean profile of
  130 cells between pad rows: dark lines 43.5 and 29 px above the pad centre with field colour between (G 188-192 against 184-192 outside); drawn strip
  edges 43.25 and 28.5 px. Close-up lower strip edge at y 262 px, 54.2 um above the pad centre; die 56.1 +- 1 um.
- One piece, not two thin lines: the strip's lower edge line (G 22-35 at y 250-271) runs on both sides of the band (x 1820-1900, x 2100-2200) and is absent
  over it (x 2000-2040: G 132-140 continuous from y 219 to 300); at the bottom the band's two edges close on the contact box. The die shows the same U
  outline in every cell (6x enhanced crop of x 820-1000, y 400-560).
- Conductor: the authors' ground symbol and wire run down this band to the resistor (Fig. 5 close-up); the strips cross all 16 column guides (a doped or
  silicon strip could not), and their lower edge line passes over the column guide (close-up x 1820-1960, y 250-271). Not a trench (it carries the
  drawn ground path), not doped silicon.
- Level: not the pad level. The four dark vias under each pad end the signal lead, which has the same outline look in its narrow section; in Fig. 7(a)
  (p.6, same foundry) leads on the pad level appear in the pad colour, these bands do not. Lower metal (M1) is the right reading.
The only mismatch is `render.yaml` class M1 `color: [70, 85, 100]` ("dark lead and line colour on the die"): the picture's interiors are field-coloured
(close-up G 134-155 vs field 140-165) and only the edges are dark. The published preview and gdsjam use the hatched `.lyp` style and are not affected.
Fix: set the M1 render colour near the field colour (about [160, 182, 170]) and keep its edge, so compare figures read like the picture; note in
`params.md` that the metal lines show as dark outlines and that only the wide lead section (close-up x 2150-2300, y 975-1044) is solid dark (cause not
identified).

### F3 (low) Outer contact box and white square: edges

Coordinator's point (2). Close-up rows y 884-932 (half levels; the blue resistor covers x 1987-2052 in varying rows):

| Feature | Picture (close-up px) | Drawn (close-up px) | Drawn (um) | Measured (um) |
|---|---|---|---|---|
| Dark contact box, west rim | 1971-1972 | 1972 | 3.61 | 3.61 |
| Dark contact box, east rim | 2063-2066 (white square starts at 2068-2070) | 2053 | 13.37 | 14.70 |
| White square, west edge | 2069 (2068-2070) | 2053 | 13.37 | 15.30 |
| White square, east edge | 2150 (2150-2151) | 2153 | 25.42 | 25.06 |
| White square, top / bottom | 878.5 / 978.5 | 875 / 978 | 24.58 / 12.17 | 24.2 / 12.2 |

Identity and place are right: the dark box with the pink rim is the outer contact (the ground band lands on its full width; the paper's resistor symbol,
x 1987-2052, y about 850-960, lies over it and the top of the ring; Fig. 5 caption, p.5: "The location of the photoconductive heater is shown as a
resistor"). Its centre (2018) is 0.25 um west of the ring centre (2019.6-2020.1), i.e. due north; drawn: box centre 8.49 um, ring centre 8.70 um, also due
north. The white square is a separate silicon feature (the slab white, G 248-249, as at the crossing), not part of the heater. In the layout the square
abuts the box; on the picture a 3-5 px gap (dark rim) separates them. Die check: the white blob of 132 cells sits 0.7 +- 1.8 px east of the drawn square
centre (drawn centre 19.40 um, measured 20.18 um, +0.4 px).
Fix: `heater.outer_npp` x1 14.70, `outer_contact` x1 about 13.7 [estimate: interior under the annotation], `platform.square` [15.30, 12.2, 25.06, 24.2].

### F4 (low) Close-up origin and slab band

`cells.yaml` header: crossing centre at (1942, 1079), column guide between lines x 1936.5 / 1948, row guide between y 1071 / 1087. Mean profiles:

| Place | Dark edge lines (close-up px) | Centre |
|---|---|---|
| Column guide below the crossing, rows 1170-1220 | x 1938.5 and 1961 (22.5 px = 2.7 um) | 1949.7 |
| Column guide above the ring, rows 450-600 | x 1938.5 and about 1960 (merges with the band edge at 1972) | about 1949.5 |
| Row guide east, columns 2400-2800 | y 1068.5 and 1093 (24.5 px = 3.0 um; middle pink line 1079.3) | 1080.8 |
| Row guide west of the crossing, columns 1820-1900 | y 1071 and 1096 (middle line 1082) | 1083.5 |
| Crossing star, 8x crop | | about (1949, 1083) |

The crossing is about 7.7 px (0.93 um) east and 3 px (0.36 um) south of the origin used, so every close-up feature is drawn about 0.9 um too far east of
the guides (the tap is 2.69 um east of the column guide centre, drawn 3.61). Invisible at die scale: the column guide on the die is a dark line centred
0.0-0.5 px from the drawn guide (156 cells, in the strip and below the crossing). The guide slab band (dark edge to dark edge) is 2.7-3.0 um, not the 2.0
um of `xsection.slab_band` (16 px).
Fix: origin (1949.5, 1082); re-convert the close-up rows of `cells.yaml` (shift x by -0.93 um, y by +0.36 um) and `slab_band: 2.8 [measured: 22.5-24.5 px]`;
a sub-pixel change on the die, no re-placement.

### F5 (low) Heater: doped quarter and outer contact region

Drawn: `DOPE_N` sector r 4.34-9.0 um about the ring centre (8.7, 8.7), outer n++ box from y 17.59. The sector reaches y 17.70 only at its apex: overlap 0.11
um, contact over x 7.3-10.1 um (2.8 of the box's 9.8 um). Fig. 4(a) (p.4, "drawn to scale", ring "similar to" the switch cell, p.4 Sec. 3) shows the outer
n++ region running from the doped arc of the ring out to the contact block, on the far side of the ring from the crossing along one bus, with the doped arc
facing it; this supports the builder's heater position and is not cited.
Fix: extend `DOPE_N` (or a separate estimate polygon) radially to the box (outer radius about 9.6 um over the box width) `[estimate]`; cite `[paper: p.4
Fig. 4(a)]` for the heater topology in `params.md` and `cells.yaml heater`.

### F6 (low) Page of Fig. 5

`chip.yaml` `micrograph.locator`: "Fig. 5, p.87". Fig. 5 is on Optica p.88 (PDF page 5; the page header of `page_05.png` reads 88). Elsewhere the files use PDF pages
(p.5), consistently. Fix: "Fig. 5, p.88".

### F7 (low) Resolved features not listed

| Feature | Where | Status now | Proposal |
|---|---|---|---|
| Dots inside the eight light-square units: a pink dot (about 6 px, 0.7 um) at the square's corner and a green dot (about 8 x 10 px, 1 um) in the dark bar beside each square; faint circular outlines in the bar | close-up x 2155-2224, y 340-782 (4x crop) | not drawn, not listed | list as withheld (below 1 um, nature not identified) or draw on MARK_DOT's own sub-layer; describe each unit as a white silicon square partly under the dark bar |
| Light patch at every row-guide end in the left edge band | die x 73-91, 13 px tall centred on each row guide (row 7: y 607-620, guide 612) | lumped into "dark band not identified" | name it: one light mark per row at the row-guide end, nature not identified |
| X-shaped light mark at every row-guide exit in the right edge band | die x 1385-1401, centred on each row guide (row 7: y 598-621, guide 609) | lumped into the same item | name it: likely the start of the cross-output couplers, not identified; withheld |
| Blurred dark spots on the close-up | (1805-1835, 620-680), (2280, 360), (3060-3090, 500), (3050, 1020) | not mentioned | not chip features (irregular, out of focus, not repeated on the die); one line in `params.md` |

Positions of the drawn unidentified features are right: dark bar x 2153-2225 drawn vs 2155-2224 picture, squares at the measured 53.8 px pitch; dark
rectangles x 1314.5-1333 match the 4x compare of rows 7-8 within 1 px.

### F8 (low) "Two metal layers"

`chip.yaml` `platform`: "...waveguide crossings, two metal layers and 80 um pads". The paper states no layer stack; the two levels are the builder's
reading (vias under each pad, outline-only lines vs bright pads). Fix: "two metal levels read on the close-up".

## Scale, re-derived

| Line | My measurement | um/px |
|---|---|---|
| Printed 2.35 mm arrow | dark rows 96-1309 px at x 17-37; photograph half levels 95.5 / 1310.5 (column x 700: 95.5, 1310.5) | 1.934 |
| 80 um pads (die) | 224 pads, local half-level bright extent 41.3 x 40.1 px | 1.94-1.99 (opening slightly inside the metal) |
| Close-up pad | 664 px (builder; overlay edges agree within 2 px) | 0.12048 |
| Close-up ring | 66.1 px = 8 um stated | 0.1210 (+0.5 %) |

1.9342 (1.928-1.940) and 0.12048 confirmed.

## Placement

| Check | Result |
|---|---|
| Pad openings vs bright pad centres (local half-level), 224 of 256 pads (the rest under annotations) | offset (-0.33, -0.41) px, std 1.19 / 1.08 px; largest 4 px at (749, 282) under the diagonal path |
| Column guide (dark line) vs drawn guide, 156 cells | 0.0 to +0.5 px |
| White square (bright blob) vs drawn square, 132 cells | (+0.68, -0.32) px, std 1.8 / 1.5 (F3) |
| Unit cell vs close-up (outline overlay at 0.12048 um/px, all layers) | ring, crossing slab cross, contacts, lead (two widths), pad, opening, four vias, tap, strip edge, dark bar and squares within 2-5 px except F3, F4 |
| 4x compares: top-left, bottom-left, mid-die (x 600-900), right edge (rows 7-8), top-right, bottom-right corners | strips, taps, pads, marks, bus and joints in place |

## Electrical regions, traced independently

| Region | On the picture | Layout |
|---|---|---|
| 256 pads, 80 um | 178 fully visible, rest under annotations; one per cell | drawn |
| Signal lead per cell, inner contact to the four vias under the pad | close-up: narrow 4.7 um then wide 8.3 um, ends 56 % into the pad; die: dark bar under the pad's lower 59 % | drawn |
| Ground band per cell, outer contact north to the row strip | close-up and every die cell (U outline) | drawn |
| 16 row ground strips, about 28.5 um, the top one cut by the photograph edge | die, two edge lines per strip | drawn |
| Strip ends in the right bus with a lighter joint | x 1342-1357 px | drawn (vias) |
| Ground bus, bright, 42 px = 81 um wide, full height | x 1337.5-1379.5 | drawn (pad metal with opening) |
| Strip west ends | under the white annotation line x 92-105; not visible in the dark band x 73-91 | drawn to x 92 [estimate], correct |
| Probe or bond contacts | none visible | not drawn, correct |

All 256 pads have a lead; no line is missing. No high-speed lines on this chip (d.c. heaters). Electrical connections in the netlist: 1040 = 4 x 256 + 16.

## Confirmed

- Counts and locators: 256 cells, rings, crossings, heaters, pads (p.4); 8 um ring (p.3, p.4); quarter of the perimeter (p.3) and 12.55 um (p.4; 2 pi 8 / 4 =
  12.57); 80 um pads and 6.11 mm2 (p.4); FSR 12.1 nm, 44 GHz, 48 mW (p.4); 0.3 / 0.4 dB, 31 rings and 30 crossings (p.5, also p.2); I1-I16, B1-B16,
  C1-C16, L1, L16, diagonal (p.5 Fig. 5); foundry process unchanged (p.7, ref. 35 on p.8). Printed 2.35 mm / 2.6 mm on the page render of Fig. 5.
- Routes, traced through `netlist.yaml` connections with drop rings: L1 = I1 to C1, 1 ring, 15 crossings; L16 = I1 to C16, 1 ring, 30 crossings; diagonal =
  I1 to C16, 31 rings, 30 crossings; I5 with every ring off = B5 through 16 crossings. The close-up labels "input" (top), "bar" (bottom) and "cross"
  (right) agree with the column / row assignment; the ring sits north-east of the crossing, so a column drop leaves east toward the cross outputs.
- Heater placement: due north of the ring centre, under the paper's resistor symbol (F3); `active` check passes on all 256.
- Text: `chip.yaml`, manifest names, notes, categories and the 323 distinct schematic labels carry no internal ids, decision ids, paths or agent names
  (only `provenance.generator`, the harness module, as on every chip). The 48 withheld couplers carry specific notes.
- gdsjam draw order: no etch layers; WG 1/0 lowest; SLAB90 (3/0), DOPE_N, M1, M2 above it are hatched or hollow in the `.lyp`; solid layers (CONT, VIA1,
  MARK_*) lie off the core. The preview (`layout.png`) shows the guides through the hatching.
- Unidentified features drawn on their own "Not identified" layers, positions right (F7).

Not checked: build determinism, checks self-test and negative tests (structure lens), the gdsjam viewer itself.
