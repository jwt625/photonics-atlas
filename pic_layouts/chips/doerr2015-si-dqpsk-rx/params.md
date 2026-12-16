# Parameter sheet: Bell Labs silicon dual-polarization DQPSK receiver (Doerr and Chen, 2010)

Die picture: Fig. 18 (lower panel), p.9, of C. R. Doerr, "Silicon photonic integration in telecommunications", Frontiers in
Physics 3:37 (2015), doi:10.3389/fphy.2015.00037, license as printed (p.16): "Creative Commons Attribution
License (CC BY)", linked to version 4.0. Paper of the chip: C. R. Doerr and L. Chen, "Monolithic PDM-DQPSK receiver in silicon", ECOC 2010,
doi:10.1109/ECOC.2010.5621418 (3 pages), cited below as "ECOC 2010".

Tags: `[paper: p.N ...]`, `[atlas: component_id]`, `[measured: ...]` (image px of `references/fig18_die.png`, origin top
left), `[estimate: range]`, `[assumed]` (with reason). Scale 1.75 um/px. Full per-value tags: config/cells.yaml (um),
config/placement.yaml (px), config/scale.yaml.

## Which paper shows this die

| Candidate | Finding | Verdict |
|---|---|---|
| ECOC 2010 | Fig. 4 (p.2) is the same photograph (same pads, leads, text and dust spot on the lower capacitor); Fig. 1 (p.1) is the block diagram redrawn in the review; Fig. 2 (p.2) is the layout plot that fits the photograph; chip size 4.2 mm x 2.0 mm (Fig. 2 caption), the size on the review figure | this chip, primary source |
| C. R. Doerr, N. K. Fontaine, L. L. Buhl, IEEE Photon. Technol. Lett. 24 (2012), doi:10.1109/LPT.2012.2187048 | a later die: 6.7 mm x 1.8 mm, grating in the middle, interference monitor, two controls | related, not this chip; no value used |
| Review text (Front. Phys. 2015, references 43 and 44) | cites both papers for Fig. 18 | the picture is the 2010 chip |
| C. R. Doerr et al., J. Lightw. Technol. 28, 520 (2010), doi:10.1109/JLT.2009.2028656 | earlier coherent receiver of the same group: grating lattice 590 nm, holes etched 90 nm (p.1) | related, not this chip; quoted only next to the assumed lattice |

## Die picture and frame

| Item | Value | Tag |
|---|---|---|
| Embedded image | 2835 x 1837 px on p.9; photograph area (30, 600)-(2556, 1731) px | [measured] |
| Working picture | 2526 x 1148 px, one bicubic resample by picture.py: height stretched by 1.015, turned by 0.045 deg | [measured: the 12 grating-arm guides lie at 44.57 deg before and 45.00 deg after; ECOC 2010 Fig. 2 draws them at 45 deg] |
| Orientation | drawn as published; the die text is upside down and mirrored in the picture, so the published photograph (or the plot convention) is a mirror image of the mask. ECOC 2010 Figs. 2 and 4 have the same orientation | [measured] |
| Stitch line | the brightness step at x about 1180-1200 px (bright, grainy metal to the right) is a seam between two photographs, not a feature | [measured] |
| Chip edges | not on the picture; a waveguide corner of the next die is visible at the top edge | [measured] |
| Symmetry | the chip is mirror symmetric about y = 584.6 px; the upper half is measured, the lower half is its mirror. The lower photodiode bank (pads, leads, capacitors) then lies 1.5-2 px (up to 3.5 um) lower than on the picture, see the pixel convention below | [measured] |

## Scale (no scale bar)

| Line | px | physical | implied um/px |
|---|---|---|---|
| Layout extent (die text to the east waveguides) | 2422 | inside 4.2 mm (4.25 with rounding) [paper: ECOC 2010 p.2 Fig. 2] | at most 1.755 |
| Repeat of the neighbouring die | 1128 | at least 2.0 mm (1.95 with rounding) [paper: ECOC 2010 p.2 Fig. 2], saw street not stated | at least 1.73 |
| Height arrow of the review figure | 1149.5 | 2.0 mm [paper: Front. Phys. 2015 p.9] | 1.70-1.78, agrees |
| Width arrow of the review figure | 2526.5 | 4.2 mm [paper: Front. Phys. 2015 p.9] | 1.64-1.68, rejected: the die repeat would be 1.87 mm against the stated 2.0 mm (the photograph shows more than one chip length) |
| Pad pitch (check, not evidence) | 85.65-86.04 | 150 um [assumed probe pitch; the paper states coplanar 50 ohm probes, p.2] | 1.743-1.751, agrees |

Used: 1.75 um/px, range 1.73-1.76: the two stated lengths alone give 1.73-1.755, only within their rounding (at exactly
4.2 and 2.0 mm the bounds are 1.734 from above and 1.773 from below). At 1.75 the U-turns have a 50 um radius, the
heaters are 250 um and 1500 um long and the controller guides sit 20 um off the axis, all round numbers.

Pixel convention: the anchors in placement.yaml are pixel indices and get 0.5 px added (pixel_offset) in the continuous picture
frame. In x the centres of the four pad rows then agree with the picture to -0.34 to 0.02 px (picture minus drawn). In y one
mirror axis is used for waveguides and metal, and an offset remains:

| Region | y on the picture against y drawn |
|---|---|
| Lower photodiode bank | 1.5-2 px (up to 3.5 um) higher on the picture: pads 1.6 px (2.8 um), outer capacitor edge 1.5 px |
| Other metal | about 0.7 px (1.2 um) higher on the picture |
| Grating and delay guides | within 0.6 px (1 um) |

Open disagreement: the drawn path difference of the delay interferometers is 7.42 mm (long arm 7724.1 um, short arm 304.4 um).
The stated free spectral range of 10.7 GHz [paper: ECOC 2010 p.2] then needs a group index of 3.78 (3.75-3.82 over the scale
range). A 0.5 um x 220 nm guide has about 4.2. The free spectral range is therefore not evidence for the scale. What follows
from stated facts: the 220 nm silicon thickness (p.1) gives 3.70 for an infinitely wide guide (slab mode at 1550 nm), and 3.78
needs a guide about 1.0-1.5 um wide (effective index estimate, oxide cladding assumed). The width itself is not stated and not
resolved on the picture, so the drawn 0.5 um is kept as an assumption and not fitted.

## Stated values

| Quantity | Value | Tag |
|---|---|---|
| Chip size | 4.2 mm x 2.0 mm | [paper: ECOC 2010 p.2 Fig. 2 caption] |
| Waveguide | 220 nm silicon on 2 um oxide | [paper: ECOC 2010 p.1] [atlas: cmp_lit_doerr2010a_si_waveguide] |
| Waveguide loss | about 1 dB/cm | [paper: ECOC 2010 p.2] [atlas: cmp_lit_doerr2010a_si_waveguide] |
| Fiber coupling | one 2-D grating coupler; light is collected in all four directions, opposite directions are combined in 2 x 1 couplers; about 80 percent of the holes resolved; fiber tilted about 5 deg | [paper: ECOC 2010 pp.1-2] |
| Polarization clean-up | a directional coupler after each combiner removes stray transverse-magnetic light | [paper: ECOC 2010 p.2; label in Fig. 2] |
| Polarization controller | four pairs of waveguides with phase shifters connected by four 2 x 2 couplers | [paper: ECOC 2010 p.2, Fig. 3] |
| Delay interferometers | 2, free spectral range 10.7 GHz, second coupler a 2 x 4 multimode coupler as 90 deg hybrid | [paper: ECOC 2010 p.2] [atlas: cmp_lit_doerr2010a_mzdi] |
| Photodiodes | 8 germanium p-i-n diodes, 8 um x 35 um x 800 nm; per hybrid two pairs connected in series with bias controls and on-chip capacitors | [paper: ECOC 2010 pp.1-2] [atlas: cmp_lit_doerr2010a_ge_pd] |
| Phase shifters | thermo-optic, on all guide sections between couplers in the controller and on the long arm of each interferometer, 2.7 um above the guide | [paper: ECOC 2010 p.2] [atlas: cmp_lit_doerr2010a_to_phase_shifter] |
| Responsivity | 0.0016 A/W from fiber to photodiode | [paper: ECOC 2010 p.2] |
| Pad labels | grating coupler, bias pad (arrow on pad 1 of the lower photodiode row), Ge photodetector, capacitor, thermooptic pad | [paper: ECOC 2010 p.2 Fig. 4] |
| Probes | coplanar 50 ohm probes on the photodiode pads | [paper: ECOC 2010 p.2] |

## Measured on the picture (um at 1.75 um/px)

| Quantity | Value |
|---|---|
| Bend radii (circular arcs) | U-turns 50 um; bus and short-arm corners 40 um (21-24 px); grating-arm corners 42 um (21-27 px); corner after the clean-up filter 10 um (5-7 px), a cell of its own |
| Lengths of the two opposite grating arms | 2129.7 um and 2130.5 um from the grating to their combiner, equal within the measuring error |
| 2 x 2 couplers | 212 um long, about 14 um wide (13-16), pitch 654.85 um |
| 2 x 1 and 1 x 2 couplers | 57.8 um long, about 8 um wide (7-9) |
| 2 x 4 couplers | 1069 um long, about 24.5 um wide (23-26), four 72 um tapers on each side (taper length from ECOC 2010 Fig. 2) |
| Grating arm tapers | 12.5 um wide at the grating, 579 um long (ECOC 2010 Fig. 2 plot) |
| Heaters | 14: 250 um (12 of them) and 1500 um (2), strip about 10 um wide (8-12.8), contact tabs 14 um beside the guide. Ten are named in the text; the four on the grating arms are in ECOC 2010 Fig. 2 and on the picture |
| Pads | 32, 104.5 x 97.5 um (width 104-108 um), pitch 150 um; a dark lower-metal frame 4-5 px wide around pads 1 and 8 of the photodiode rows and all 16 thermo-optic pads, none at pads 3 and 6 |
| Heater leads, common lines, common bar | 15.75 um, 17.5 um and 56 um wide; common lower-metal strip 39 um wide |
| Photodiode leads | signal strips 32 um wide from pads 3 and 6 over the first diode to the edge of the second; bias leads 52-56 um wide, then 13 um lines to the diodes; the bias line of diode 3 runs 18 um wide in the lower metal under the lead of pad 5 |
| Capacitors, upper plate | second metal, one piece, 2335 x 193 um, with tabs to pads 2, 4, 5 and 7. The strip between the two dark lines at x 1245 and 1261 px is as bright as the plate beside it (167-184 against 180), so the plate is not split there |
| Capacitors, lower plates | first metal, two plates of 1147 and 1171 x 204 um with a 28 um slot (the two dark lines are the steps of the upper plate over its edges). West: neck to pad 1, tabs under pads 2 and 4. East: neck to pad 8, tabs under pads 5 and 7. The bias leads leave from the tabs; their second metal starts below the pad |
| Capacitors, lowest plate | one piece of 2346 x 204 um with four 123 um wide tabs under pads 2, 4, 5 and 7, no slot, on the heater-metal mask of the layout plot (ECOC 2010 Fig. 2, plot x 154-529 px) |

## Inferred roles of the photodiode pads (both halves)

| Net | Pads and metal | Evidence |
|---|---|---|
| bias_west | pad 1, west lower plate, photodiodes 1 and 3 | [estimate: role] the "bias pad" label of ECOC 2010 Fig. 4 (p.2) points at pad 1; neck and leads measured |
| bias_east | pad 8, east lower plate, photodiodes 2 and 4 | [estimate: role] mirror position of pad 1; neck and leads measured |
| ground | pads 2, 4, 5, 7 and the upper plate | [estimate: role] pads 2-7 are in ground-signal-ground-ground-signal-ground order for the coplanar probes; one plate joins the four pads (measured) |
| signal_outer, signal_inner | pad 3 with photodiodes 1 and 2, pad 6 with photodiodes 3 and 4 | [paper: ECOC 2010 p.2, two pairs in series per hybrid] leads measured |

The lowest plate has its tabs under the ground pads, which suggests that it belongs to them. No contact is visible, so it is
drawn as an island of its own on layer CAP_BOT, connected to nothing.

## Assumed, with reason

| Quantity | Value | Reason |
|---|---|---|
| Waveguide width | 0.5 um | not stated, below one picture px; gdsfactory strip default |
| Grating lattice | 0.58 um period, 0.15 um hole radius | not stated; gdsfactory dual-polarization grating default |
| Clean-up filter | gap 0.2 um, coupled length about 22 um, stub bend 6 um minimum radius | guides not resolved from one line; the stub position is measured |
| Crossing | plain crossing | no crossing design visible |
| Coupler types | 2 x 1, 1 x 2 and 2 x 2 couplers drawn as boxes | the paper calls only the 2 x 4 couplers multimode (p.2); the others are boxes in its Fig. 2 |
| Second text line | "CDQ1 BB" | [estimate: reading] blurred line font on the letter pitch of "BELL LABS"; the last two glyphs are B B or 8 8 (square lower left corners as in the B of BELL) |
| Via sizes and positions, pad openings | inside the metal overlaps seen on the picture | vias not resolved one by one |
| Photodiode contacts | photodiodes 1 and 3: bias on the germanium, signal on the silicon; 2 and 4: signal on the germanium, bias on the silicon | leads end on the diode block, inside not resolved; the choice makes each pair a series connection with one polarity along bias_west - diode - signal - diode - bias_east [paper: ECOC 2010 p.2]. Which supply is positive is not stated. At photodiodes 2 and 4 the first-metal signal tab crosses the silicon body on its way to the germanium; no contact layer is drawn, so this reads as a crossing over the silicon, with contact only on the germanium |
| Probe pitch | 150 um | usual value; used for the scale only |

## Not stated or not resolved

Waveguide width, bend radii, coupler designs, grating lattice, heater width, pad size and pitch, metal stack and thicknesses,
capacitor dielectric and value, the contact of the lowest capacitor plate, the polarity of the bias supplies.

## Withheld

| Feature | Reason |
|---|---|
| Arc at the top picture edge (x about 350, y under 15 px) | waveguide corner of the neighbouring die |
| Bright blob beside the lead of pad 2, lower half (x about 1012, y 865-905 px), and the dark spot on the lower capacitor (x about 640, y 1080 px) | debris: no counterpart in the mirrored upper half |
| Dark smudge at the top left corner (x 36-64, y 11-28 px) | debris, also on ECOC 2010 Fig. 4; no counterpart in the lower half |
