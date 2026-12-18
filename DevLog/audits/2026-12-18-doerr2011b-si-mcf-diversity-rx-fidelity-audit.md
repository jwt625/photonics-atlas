---
title: "Fidelity audit: doerr2011b-si-mcf-diversity-rx"
date: 2026-12-18
mode: fresh-context, read-only (skill step j, fidelity lens)
---

# Fidelity audit: doerr2011b-si-mcf-diversity-rx (2026-12-18)

Chip `pic_layouts/chips/doerr2011b-si-mcf-diversity-rx/`. Source: C. R. Doerr and T. F. Taunay, "Silicon Photonics Core-, Wavelength-, and
Polarization-Diversity Receiver", IEEE Photon. Technol. Lett. 23(9), 597-599 (2011), read in `references/doerr2011b/text.md` and the page renders
(p.1 lattice equation, p.2 PD dimensions, both lost in the text extraction). Audited: the built `outputs/layout.gds`, the LVS manifest and
`report.md`, `netlist.yaml`, `netlist_gen.py`, `config/`, `cells/devices.py` (arm geometry), `params.md`, `chip.yaml`, the schematic views (rendered to
scratch). Nothing rebuilt or edited; `checks` rerun read-only (all classes 0).

Frame: px of `references/fig4_deskew.png` (1025 x 464, the Fig. 4 photograph turned 0.25 deg), 4.028 um/px. Drawing px = px of
`img_p02_2.png` (Fig. 3). Crops: harness `render --compare --no-grow` on the `enhance` copy at 4-12x, `enhance --clahe` at 8x.

## Verdict

Pass after F1. No high finding. Topology, every stated count and dimension, the grating offsets, the MZI rows, fans, U-turns, lanes, photodiodes and
all electrical regions of the photograph agree with the paper and the picture; the capacitor is read the right way up (ground leads run into the
bright bar, bias lines stop at dark lower-metal tabs). The one medium finding is physics: the drawn arm path differences do not give the stated
20 nm channel spacing with a realistic group index, and the picture cannot fix them.

| Id | Severity | Finding |
|---|---|---|
| F1 | medium | MZI path differences drawn as fitted (TE 17.27 um, TM 14.72 um) imply group indices 3.26 / 3.83; realistic values give about 14.9 / 13.6 um, within half a pixel of the fit |
| F2 | low | Two bright spots on the lane at every photodiode, 5 px either side of the germanium, neither drawn nor listed as withheld |
| F3 | low | Lower-metal end frames of the bias plate drawn 12 px below what the picture shows (both ends) |
| F4 | low | Die height also reads 2.7 percent over the stated 1.5 mm; the uniform excess is not recorded |
| F5 | low | Groove duty assumed 0.5 where the Fig. 3 close-up resolves about 0.55 |
| F6 | low | Die text withheld with an inaccurate reason ("bright metal", "beyond reading") |
| F7 | low | gdsjam draw order puts HEATER (47/0) over M2 (45/0): heater ends show on top of the leads and return bars |
| F8 | low | "fibre" in the chip.yaml name; paper, netlist and manifest say "fiber" |

## Stated values against the build

| Paper value | Locator (opened) | Build | Result |
|---|---|---|---|
| 7 cores, 7 gratings, numbered 1-7 top to bottom | p.1 Sec. II; p.2 Fig. 3 inset | 7 grating guides, gc1 north | pass |
| Lattice 38 um, rotation 10.9 deg, tilt stretch | p.1 Sec. II (page render) | offsets +7.31, -29.4, +36.7, 0, -36.9, +29.2, -7.31 um; my inset reading (bar pitch 32.33 px = 12.4 um, 0.3835 um/px) +7.29, -29.1, +36.4, 0, -36.6, +29.1, -7.29; lattice +7.29, -29.1, +36.5, 0, -36.5, +29.1, -7.29 | pass (0.3 um) |
| 15 grooves, 770 nm pitch, 220 nm Si, 170 nm deep | p.1 Sec. II; p.2 Sec. III | GDS: 15 grooves x 7, pitch 0.770, 11.0 um long across the guide; close-up of Fig. 3 counts 15 white grooves | pass |
| Guides 11 um, 1.4 um gap at the gratings | p.2 Sec. II | GDS rows 12.4 um apart, 11.0 um wide | pass |
| 1.3 um routing, 0.6 um before and after the MMIs | p.2 Sec. II | arms, fans, lanes 1.3 um; MMI ports 0.6 um with 15 um tapers [assumed length] | pass |
| TE to the left, TM to the right; TE and TM MZIs differ | p.2 Sec. II | gc o1 west -> te rows, o2 east -> tm rows; TE 2 x 2 125 um / 1 x 2 42 um, TM 89 / 35 um | pass |
| 14 MZI demultiplexers, 20 nm spacing, heaters | p.2 Sec. II | 14 (stated_counts pass), heater on each lower arm; spacing see F1 | F1 |
| 14 PDs, TE from the left, TM from the right | p.2 Sec. II | pd o1 west from te_k, o2 east from tm_k; lanes 2k-1, 2k | pass |
| Ge 8 x 21 x 0.85 um | p.2 Sec. II (page render) | GE 21.0 x 8.0 um, 21 along the lane; the dark core on the photograph is 6 px (24 um) along the lane | pass |
| GSG, 125 um pitch, on-chip bias tees | p.2 Sec. II | 29 lower pads, PADOPEN centres 124.99 um apart; bias plate under the ground bar | pass |
| 1491 / 1511 nm channels | p.2 Sec. III | params.md only (wavelength-to-output mapping is set by the heaters, p.2) | pass |
| Chip 4.0 x 1.5 mm | p.2 Fig. 4 caption | die outline 4094 x 1541 um at the pad scale | F4 |
| Delay difference about 40 ps for the outermost PDs | p.3 | PD 1: TM path about 787 px (3.17 mm) longer than TE; at group index 3.78 that is 40 ps | pass (cross-check of scale and lane order) |

Scale: I re-measured the lower pad row (28 gaps, pitch 31.04 px) and the die edges (x 4.0-1020.4, y 38.0-420.6 px), matching scale.yaml. The 4.0 mm
arrow of Fig. 3 spans the outer U-turns (drawing x 4-1017), not a die edge, so it supports the pad scale; the builder's reading of it is right.

## Electrical regions of the photograph

| Region | Status | Check |
|---|---|---|
| 29 lower pads, G S G ... S G | drawn | pad 1 "Signal", pad 2 "AC ground" as labelled on Fig. 4; widths and pitch measured |
| 14 signal tapers, pad to photodiode | drawn | taper ends 3.5-4 px at the PD, overlay within 1 px (PD 1, 2, 7, 8, 13, 14 checked at 5-12x) |
| 15 ground leads into the bar | drawn | bright and continuous into the bar on 6x crops (no dark break) |
| Capacitor bar (upper metal) over the bias plate (lower metal) | drawn | bar bright, plate seen only as end frames and tabs; bar is ground, plate is bias; plate extent under the bar assumed = bar |
| 14 photodiode bias lines and their dark tabs | drawn | dark tab 5 px, as wide as each line plus about 1 px, not across the whole span between leads (8x crop x 60-220 and 500-660) |
| 2 corner pads (PD Bias) | drawn | right one labelled on Fig. 4 |
| 2 vertical bias lines with via squares in dark frames | drawn | line, dark rim, bright square at both bar ends; square separate from the bar (gap x 74-80.5 left, 957.5-965 right); frame extent see F3 |
| 2 diagonal heater-return bars | drawn | attached to the corner pads (6x crops both corners); via dot at each heater end on the bar |
| 14 heater pads and leads | drawn | lead line fits overlay within 1 px (TE 1, 4, 7; TM 1, 4, 6, 7 checked) |
| 14 heaters on the lower arms | drawn | black arcs on the arm troughs, ends under lead tip and bar |
| Photodiode contacts | drawn, assumed plan (north bias, south signal) | see F2 for the unlisted spots |
| Die text between the fans | withheld | reason wording see F6 |

Heater returns and PD bias as one net: confirmed. Both corner pads feed the diagonal bar and the vertical bias line with bright continuous metal, the
bar carries a via dot over each heater end, and the vertical line lands in the plate frame. Nothing on the photograph separates them.

Lanes end to end: `checks` conn 0 (84 optical connections), nets 0 (75 electrical); WG merges to 7 pieces, one per core (grating, both MZIs, two
lanes, two PDs), so no lane touches another core. Schematic: root view 4 solid (optical) and 3 dashed (electrical) wires; every te/tm row view has
its heater wire dashed, every rx view has 4 solid lane wires and the rest dashed; rx_cap, heat, heat_te, heat_tm all dashed. Correct kinds.

User-facing text: no decision ids, DevLog references, agent names, local paths or emoji in chip.yaml, the manifest names, descriptions and notes,
or the schematic labels (grep). Only F6 and F8.

## Findings

### F1 (medium) MZI path differences against the 20 nm channel spacing

Locator: p.2 Sec. II ("two-channel CWDM demultiplexers with 20-nm channel spacing"), p.2 Sec. III (1491 / 1511 nm); `config/cells.yaml` `mzi_te`,
`mzi_tm`; `cells/devices.py` `arm_lines`.

Measured on the build (`arm_lines` with the chip config): TE upper arm 354.68 um, lower 371.95 um, difference 17.27 um; TM 350.34 / 365.06 um,
14.72 um. A two-channel MZI demultiplexer with peak and trough 20 nm apart has a 40 nm free spectral range, so the difference is
lambda^2 / (n_g x 40 nm) = 56.3 um / n_g at 1.501 um. The drawn values need n_g = 3.26 (TE) and 3.83 (TM).

Group index estimate (effective-index method, slab plus lateral, Si 220 nm in SiO2, Sellmeier dispersion, 1.501 um): TE 3.78 at 1.3 um width
(3.73 at 11 um, 3.96 at 0.6 um); TM 4.15 at 1.3 um (4.10-4.11 at 0.6 and 11 um). Implied path differences: TE 14.9 um (14.2-15.1), TM 13.6 um
(13.4-14.1). The TE drawing is about 2.4 um (16 percent) long, the TM about 1.1 um.

Which is off: the drawing. The difference comes from the two arm offsets; with the chip's own arm geometry it changes by 1.15 um per um of lower-arm
offset. The offsets were fitted on Fig. 3 at 3.93 um per drawing px and on the photograph at 4.03 um/px, so half a pixel (2 um) moves the difference by
2.3 um: the fit cannot fix it, the stated spacing can. The paper states neither the path difference nor the index, so the corrected value is an
`[estimate]`.

Fix: `cells.yaml` `mzi_te.lower_offset_um` 69.0 -> 67.0 (difference 14.96 um, n_g 3.76) and `mzi_tm.lower_offset_um` 66.1 -> 65.1 (13.59 um, 4.14),
tagged `[estimate: 40 nm free spectral range from the 20 nm spacing (p.2) and a group index of 3.7-3.95 (TE) / 4.0-4.2 (TM) for a 1.3 um x 220 nm
silicon guide; 0.5 px (TE) and 0.25 px (TM) inside the measured trough]`. Both stay inside half a pixel of the measured trough (photograph 17.1 px =
68.9 um TE). Lower-arm radius stays about 82 um. Replace the "Drawn but not fitted" paragraph of params.md with this reasoning; rebuild, rerun checks
(the active check moves the heater with the arm) and LVS.

### F2 (low) Unlisted spots at every photodiode

Box: PD j at x = 83.97 + 31.03 (2j - 1), y = lane j. On the photograph every photodiode shows a dark core 6 px (24 um) along the lane and a bright
spot about 2 px across 5 px west and 5 px east of the centre, on the lane line (intensity rows through PD 1, 4, 7, 10, 14: peaks 128-155 against
a field of 88-122 at offsets -4.5 and +5.5 px; 12x crops of PD 2 and PD 7). The build draws the germanium (21 um, matching the core), a 25 x 16 um
body and north / south contacts [assumed]; nothing at the two spots, and params.md does not list them.

Fix: add a withheld line to params.md (and the photodiode note): "a bright spot on the lane about 20 um beyond each end of the germanium on all 14
photodiodes, about 8 um across; identity not resolved at 4 um/px (taper ends or contact vias); the contact plan stays assumed". If the fix agent
reads them as contacts, the plan changes to west / east contacts, which also needs the bias line and signal taper ends to reach them; I do not
recommend that on this evidence.

### F3 (low) Plate end frames drawn too tall

Boxes: left frame [64.0, 282.0, 80.5, 293.5] px, right [961.0, 283.0, 974.0, 294.5] px (placement.yaml). The GDS lower-metal piece covers x 64-80
and 957-974 down to y 306 px (bar bottom). On the 6x crops (x 50-110 and 940-1000, y 270-320) the picture below y 294 at x 64-80 and below 295 at
x 961-974 is field and lane texture, not the dark frame. The plate under the bar is invisible and may stay; the 12 px tall parts outside the bar
(x 64-80.5 and 957.4-974, y 294-306) are not on the picture.

Fix: clip the lower-metal end pieces to the measured frames (bottom 293.5 / 294.5 px) where they lie outside the bar outline.

### F4 (low) Die height also over the stated size

Die outline 382.6 px tall = 1541 um and 1016.4 px wide = 4094 um at 4.028 um/px: both 2.3-2.7 percent over the caption's 4.0 x 1.5 mm, a uniform
ratio rather than a fixed dicing margin (which would add the same um to both). params.md and chip.yaml `die_note` mention only the width; scale.yaml
calls the height line "agrees" because of the +-0.05 mm rounding allowance, but at 1.5 mm it implies 3.92 um/px like the width.

Fix: die_note "the photograph outline is 4.09 x 1.54 mm at the pad-pitch scale (both 2.3-2.7 percent over the caption)"; params.md Scale: record that
the width and height together prefer 3.92-3.94 um/px, and that the pad pitch (125 um, the probe standard the text states) and the Fig. 3 arrow (which
spans the outer U-turns, 4.0 mm) are kept. No scale change.

### F5 (low) Groove duty resolvable on the close-up

Box: Fig. 3 close-up, drawing x 130-310, y 60-140 (`img_p02_2.png`). 15 white grooves between 14 dark teeth plus the two dark ends; period 10.4 px,
dark teeth 4-5 px, white grooves 5.5-6 px at half intensity: groove width about 0.43 um (duty 0.55 +- 0.1). `cells.yaml` `groove_width_um: 0.385`
is tagged `[assumed] half the period`.

Fix: keep 0.385 or set 0.42, but retag as `[measured: Fig. 3 close-up, white grooves 5.5-6 px of a 10.4 px period, duty 0.5-0.65]` so the record
shows the close-up was read.

### F6 (low) Die text reason

Box (455-490, 185-220) px. On an 8x enhanced crop the two glyphs are outlines (thin bright edges, interior the same grey as the field), unlike the
filled bright metal everywhere else, and their shapes read as a serif "I" and a "D" or "A" turned 90 degrees. The netlist `withheld:` text says
"two glyphs of bright metal ... blurred beyond reading".

Fix: reason "two glyphs about 9 x 4 px each, seen as outlines only (a step edge, likely silicon or oxide, not the bright metal), letters not
certain at 4 um/px; not drawn". Netlist generator, params.md and the manifest note.

### F7 (low) Draw order in gdsjam

Layers ascend WG 1, GE 5, M1 41, VIA1 44, M2 45, PADOPEN 46, HEATER 47, DIE 64, GRATING 85. The heater hatch (I5) is drawn over the M2 hatch at
the 28 heater ends under the lead tips and return bars; on the photograph the heater disappears under the metal. Lower metal under the bar and
the core under the grooves are in the right order.

Fix: optional. Either move HEATER to a number below M1 (e.g. 39/0, `src: custom`) or accept and note that the heater ends read on top in gdsjam.
Look at the result in a local gdsjam before the upload.

### F8 (low) Spelling in chip.yaml

`chip.yaml` `name`: "Silicon seven-core fibre, ..."; the paper title and text, the netlist and the manifest use "fiber". Fix: "fiber".

## Not findings (checked)

- Grating stack centre, fan columns and slopes, row fits, U-turn columns (7.85 um apart) and lanes (20.76 um apart) overlay the photograph within
  1 px; Fig. 3 gives the same lane pitch (5.2 drawing px) and U-turn pitch (about 2 drawing px).
- Lane order: row 1 takes the outermost U-turn on both sides and so the lowest lanes, PD 1 and 2; matches Fig. 3 and the 40 ps delay of p.3.
- MMI identities: the long dark segment of each Fig. 3 row is the 2 x 2 (west for TE, east for TM), the short one the 1 x 2; the photograph shows the
  bright 2 x 2 segments at the drawn places. Arm offsets on the 8x crop of TE row 1: upper 12.2 px north, heater trough 17.2 px south.
- Fig. 2 topology (TE left, TM right, loops to the PDs at the bottom) agrees.
- A faint grey dot on the right return bar at about (948, 83) px has no counterpart on the left bar; read as a blemish, not a via.
