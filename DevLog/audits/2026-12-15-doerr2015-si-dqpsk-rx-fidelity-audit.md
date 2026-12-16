---
title: "Fidelity audit: doerr2015-si-dqpsk-rx"
date: 2026-12-15
mode: fresh-context, read-only (skill step j, fidelity lens)
---

# Fidelity audit: doerr2015-si-dqpsk-rx (2026-12-15)

Chip `pic_layouts/chips/doerr2015-si-dqpsk-rx/`. Sources: C. R. Doerr, Front. Phys. 3:37 (2015), Fig. 18, p.9 (die picture);
C. R. Doerr and L. Chen, ECOC 2010, doi:10.1109/ECOC.2010.5621418 (Figs. 1-4); C. R. Doerr et al., IEEE Photon. Technol.
Lett. 24 (2012), doi:10.1109/LPT.2012.2187048 (related die). Audited: the built `outputs/layout.gds`, `netlist.yaml`,
`config/`, `params.md`, `chip.yaml`. Nothing rebuilt or edited.

Frame: px of `references/fig18_die.png` (2526 x 1148; regenerated with `picture.py`, byte identical), continuous (pixel centre =
index + 0.5). U / L = upper / lower half. Grey levels 0-255. ECOC 2010 Fig. 2 px = native px of the embedded plot (684 x 332).

## Verdict

Fail until F1 is fixed; pass after F1-F4. Optics (topology, every lane, crossing, folds, diode pairing), heaters and
heater leads are right. The bias network is wrong: the capacitor metal is read upside down, so the nets of 12 of the 32 pads
(pads 1, 2, 4, 5, 7, 8 of both photodiode rows) are wrong or contradict the paper's own label.

| Id | Severity | Finding |
|---|---|---|
| F1 | high | Capacitors and bias: the top plate is one piece and joins pads 2, 4, 5, 7; the split is in the lower metal, fed by pads 1 and 8 (the paper's "Bias pad") |
| F2 | medium | Hidden short in the drawn GDS: the lower plate joins pads 1 and 8 (two net names) and overlaps the bias leads and vias of pads 2, 4, 5, 7; the checks skip its layer |
| F3 | medium | Second text line is readable: "CDQ1 BB" (last two glyphs B B or 8 8), withheld |
| F4 | medium | The delay-length "check" of the scale is not one: group index 3.78 does not fit the drawn 0.5 um guide |
| F5 | medium | The 16 thermo-optic pads show the same dark lower-metal frame as pads 1 and 8; drawn without it |
| F6 | low | Scale evidence: pad pitch is assumed but leads the argument; the stated lines alone give 1.73-1.755 |
| F7 | low | Whole drawing sits about 0.4-0.5 px (0.8 um) left of and above the picture (pixel-centre convention) |
| F8 | low | Sizes: pads, plates, common lines 1-2 px small; western arm lead 1.2 px low |
| F9 | low | Dark smudge at the top left corner is not listed under withheld |
| F10 | low | Labels: net shorthand, couplers called multimode without a source, citation year |

## Findings

### F1 (high) Capacitor plates and bias pads

Location: plates x 590-1930, y 70-186 px (U) and mirror; pads 1-8 of both rows.

Drawn: two separate upper plates (M2), west x 593.1-1242.5 with pads 2 and 4, east x 1264.0-1926.5 with pads 5 and 7, as the
two bias nets; one lower plate (CAP_BOT) tied to pads 1 and 8, named "ground of the capacitor plate".

Measured:

| Evidence | Value | Reading |
|---|---|---|
| Strip between the two dark lines, x 1249-1257, y 85-170 | level 176 (U), 174 (L); plate beside it 182 / 179 (U), 181 / 181 (L); same grain (sd 8-9) | upper metal is present in the "gap" |
| Lower metal where no upper metal covers it: necks of pads 1 and 8, bridges of pads 4, 5, 7, common strip, line to photodiode 3 | 64-92, about the background (72-89) | the lower plate seen through a real gap would be dark grey, not 176 |
| Lines at x 1245.5 and 1261.5 | dip to 112-120, no dark line between them | same dip as pad 3 to its lead (123), the plate-to-pad joints of pads 2, 4, 5, 7 (122-141) and the crossing of the pad 3 strip over the line to photodiode 1 (84-118): upper metal running over a step. Open edges of the upper metal dip to 47-60 |
| Position of these lines | collinear with the facing edges of the dark tab outlines of pads 4 and 5 (1244.7 and 1260.9) | a 16 px (28 um) slot in the lower metal |
| Leads of pads 4, 5, 7 | upper metal stops at the pad and starts again at y 272.5; between them only lower metal (71-78) | the lead is kept off the pad and fed from below. A bridge would be pointless if both were one net |
| Lead of pad 2 | joint dips to 71 (U) / 59 (L), at or below background; the equally wide bar at thermo pad 8 dips to 82 / 95, pad 3 to 123 / 123 | probably a narrow slit too (medium confidence) |
| ECOC 2010 Fig. 4 (p.2) | the arrow "Bias pad" ends on pad 1 of the lower row | pads 1 and 8 are the bias pads |
| ECOC 2010 p.2 | diode pairs "connected in series with bias controls and on-chip capacitors"; coplanar 50 ohm probes. Related 2012 die, p.2: plus / minus 0.8 V, GSGGSG probe | pads 2-7 are G S G G S G: pads 2, 4, 5, 7 are probe grounds and cannot carry two bias voltages |

Reading that fits all of it: upper metal = one ground plate with pads 2, 4, 5, 7; lower metal = two bias plates, west (pad 1,
photodiodes 1 and 3) and east (pad 8, photodiodes 2 and 4), which run under the ground pads and come out as the bias leads.
Each diode pair then sits between the two bias supplies with its signal from the middle, as in ECOC 2010 Fig. 1. The net
assignment is an inference from this evidence; the continuous upper plate is measured.

The heater-metal plate of ECOC 2010 Fig. 2 (one piece, plot px x 154-529, four tabs 19.7 plot px = 123 um wide under pads 2, 4, 5,
7, none at pads 1 and 8, no slot) is a third, lowest plate. The tab positions suggest it belongs to the ground pads; its
contact is not visible.

Fix:
1. `capacitor`: one M2 plate x 593.1-1927.4, y 72.1-182.3, with the four tabs to pads 2, 4, 5, 7 (remove `top_west` / `top_east`).
2. Two M1 plates: west x 589.8-1245.5, east x 1261.5-1930.3, y 69.5-186.0; west with the neck of pad 1 and tabs under pads 2
   and 4, east with the neck of pad 8 and tabs under pads 5 and 7 (`lower_tabs`, to y 259.7). No via inside pads 2, 4, 5, 7.
3. `diode_leads`: M1 of the four bias leads starts in these tabs; delete the pad-edge vias at y 249.0-252.5 (pads 4, 5, 7);
   start the M2 of the pad 2 lead at y 258 instead of 254, tagged `[estimate]`. Keep the M1-M2 vias in the leads.
4. Keep CAP_BOT as the Fig. 2 plate, described as "lowest capacitor plate on the heater-metal level, contact not visible"; no
   connection to pads 1 and 8.
5. Nets per half: `bias_west` = pad 1, M1 west, photodiodes 1 and 3; `bias_east` = pad 8, M1 east, photodiodes 2 and 4;
   `ground` = pads 2, 4, 5, 7 and the M2 plate; drop `plate_west` / `plate_east`. Tag `[measured: ...]` for shapes, `[estimate]`
   for the roles, with the Fig. 4 label as locator.
6. Rewrite the pad names and `PAD_ROLE` (pads 1, 8 "bias"; 2, 4, 5, 7 "probe ground"), the capacitor rows and the last
   paragraph of "Not stated or not resolved" in params.md.

### F2 (medium) The lower plate is a hidden short as drawn

In the GDS each CAP_BOT plate is one polygon that overlaps six M1 shapes: the necks of pads 1 and 8 and the M1 of the leads of
pads 2, 4, 5 and 7 (total overlap 12068 um2 for both halves). The via boxes of pads 4, 5, 7 (x 1197-1223, 1282.5-1308.5,
1454-1480, y 249.0-252.5) lie inside its tabs. The neck joins the plate by overlap only, with no via; by the same rule pads 2,
4, 5 and 7 are joined too, so both bias nets and both plate nets are one node. Even without that, pads 1 and 8 sit on one
plate but carry two net names (`plate_west`, `plate_east`). The checks pass only because CAP_BOT is not a conductor
(`layers.yaml` connectivity).
Fix: after F1, add CAP_BOT to `connectivity.conductors` without a via to M1 or M2, so it is checked as its own island; the M1
plates are checked through M1. Add a negative test that closes the 28 um slot between the two M1 plates.

### F3 (medium) Second text line

x 41-129 and 155-198, y 593-632 px. Flipped top to bottom, on the same 22.4 px letter pitch as "BELL LABS":

| Glyph | Reading | Why |
|---|---|---|
| 1 | C | left, top and bottom stroke, no right stroke |
| 2 | D | straight left, rounded right side |
| 3 | Q | closed box with a short diagonal tail at the lower right |
| 4 | 1 | stem at x 120, flag to the left, base bar x 109-129 |
| 5, 6 | B B (or 8 8) | two closed bowls; lower left corner square and overshooting as in the B of "BELL" |

Fix: draw "CDQ1" in [41, 593, 129, 632] and "BB" in [155, 593, 198, 632] in `marks.yaml` with the same flip as "BELL LABS", tagged
`[estimate: reading of a blurred line font; last two glyphs B B or 8 8]`; remove the withheld entry in params.md and "second
text line withheld" in chip.yaml.

### F4 (medium) Free spectral range check

Path difference from the polygons: 7419.7 um (long 7724.1, short 304.4), as stated. For 10.7 GHz:

| um/px | Group index needed |
|---|---|
| 1.57 | 4.20 |
| 1.66 | 3.98 |
| 1.73 / 1.75 / 1.77 | 3.82 / 3.78 / 3.73 |

About 4.2 is expected for the drawn 0.5 um x 220 nm guide. 3.78 needs a much wider guide, which the picture does not resolve.
The line therefore does not support 1.75 um/px; taken alone with the drawn guide it would pull the scale to 1.57.
Fix: `chip.yaml` `scale_note` and `scale.yaml` `method`: replace "Check: ... gives" / "Independent check" by "The stated 10.7 GHz
would need a group index of 3.78 on the drawn path difference, lower than about 4.2 for a 0.5 um wide guide; the delay guide is
probably wider than drawn". params.md already says most of this.

### F5 (medium) Frames of the thermo-optic pads

All 16 thermo-optic pads have a black frame 4-5 px wide (minimum level 10-40), the same as pads 1 and 8 (7-28). Pads 3 and 6
have none (54-79). The build gives the lower-metal frame only to pads 1 and 8.
Fix: draw the thermo-optic pads with the `m2m1` pad kind (grow 7 um, via inside); M2 only stays for pads 3 and 6. Pads 2, 4, 5,
7 get their dark outline from the F1 tabs.

### F6 (low) Scale lines, re-derived

| Line | My px | Status | um/px |
|---|---|---|---|
| Waveguide extent, west apex to east vertical | 2398 (66.8-2464.8) | stated 4.2 mm as upper limit | at most 1.772 (4.25 mm) |
| Same including the die text (from x 42) | 2422 | stated, upper limit | at most 1.755 |
| Repeat of the next die (arc at y 16, own lowest guide y 1144; correlation peak 1127) | 1127-1128 | stated 2.0 mm, lower limit if the pitch is not below the chip size | at least 1.729 |
| Pad pitch | 86.05-86.08 and 85.58-85.62 | 150 um is assumed, not stated | 1.742-1.753 |
| Width arrow of the review | 2526 | stated, but gives a die repeat of 1.87 mm against the stated 2.0 mm | 1.66, rejection confirmed |
| ECOC 2010 Fig. 2 plot extent | 671 x 313 plot px, ratio 2.144; GDS 4196 x 1958 um, ratio 2.144 | supports the aspect correction | - |

The two stated limits alone give 1.73-1.755, so 1.75 stands without the probe pitch. Fix: say so in `scale.yaml`, make the pad pitch
a consistency check, and cut the range to 1.73-1.76 or explain 1.77.

### F7 (low) Half-pixel offset

Pad centres against the drawn ones: mean +0.33 (bias U), +0.42 (thermo U), +0.59 (bias L), +0.59 px (thermo L); leads +0.35 to
+0.55 px. The anchors were read as pixel indices, the harness frame is continuous. Fix: add 0.5 px to x and y of the anchors
measured on the picture, or note the 0.9 um offset in params.md.

### F8 (low) Sizes

Pads 61.3 px (107 um) against 59.7 (104.5). Plate y 72.1-182.3 against 73.2-181.4. Common lines 9.8-10.4 px (17-18 um) against
9.0. The western arm lead (thermo pad 1) runs 1.2 px (2 um) above the drawn line at x 760. Heater strips read 7.1-8.0 px
(12-14 um, with blur) against 10 um, inside the stated range. Fix: pad width range 104-108 um; the rest optional.

### F9 (low) Smudge

Dark spot at x 36-64, y 11-28 px, also on ECOC 2010 Fig. 4: debris. Add to the withheld table.

### F10 (low) Text and citations

- Net names shown in the viewer are shorthand: `h_a_u`, `h_b_u`, `dly_u`, `ps1_u`. Use "western arm heater", "delay heater" and so on.
- The papers call the 2 x 1 and 2 x 2 parts "couplers"; only the 2 x 4 is called multimode (ECOC 2010 p.2). Tag the type as
  measured from the box shape in Fig. 2; the 2012 paper (p.2) names 1 x 2 and 2 x 2 multimode couplers for the related die.
- Card text "Doerr, Front. Phys.", 2015 while the chip is from 2010 and `paper_id` is the 2010 paper. The full citation names both
  correctly; add "chip: ECOC 2010" to the short form if the field allows it.

## Electrical regions

| Region | Drawn | Verdict |
|---|---|---|
| Photodiode pads 3, 6 (U, L) and signal strips over diode 1 / 3 to diode 2 / 4 | yes | right |
| Photodiode pads 2, 4, 5, 7 | yes | shape right, net wrong (F1) |
| Photodiode pads 1, 8 and their necks | yes | shape right, role wrong (F1) |
| Bias leads to diodes 1-4, with the lower-metal line under the lead of pad 5 | yes | path right; source is the lower metal, not the pad (F1) |
| Upper capacitor plates | as two | one plate (F1) |
| Lower capacitor plate | as one, unchecked layer | two lower-metal plates plus the Fig. 2 plate (F1, F2) |
| Photodiode contacts | yes, plan assumed | accepted; dark blocks x 1104-1133, y 362-374 (diode 2) and x 1365-1393, y 346-359 (diode 4) match |
| Thermo-optic pads 1-7 (U, L) and leads | yes | each lead ends on its heater: west arm, crossing arm, first controller heater, delay, controller 2, 3, 4; frame missing (F5) |
| Thermo-optic pad 8 and vertical bar x 2392.8-2424.7 | yes | right, joins both rows |
| Long grey bars y 496-518 (U) and mirror | yes, lower metal | right: pass under three leads, upper metal at both ends |
| Common line: corner x 1336, row y 568.7, vertical x 632, short diagonal | yes | right, reaches all 14 heaters |
| Two drops x 1709.8, 2083.8 | yes | right |
| Heaters, 14 | yes | all on their guide, a contact at each end |
| Bright blob beside the pad 2 lead (L), spot on the lower plate (L) | withheld | right, no mirror partner |
| Seam at x 1180-1200 | withheld | right, photograph seam |

## Confirmed

- The die is the ECOC 2010 chip: Fig. 4 there is the same photograph, down to the spot on the lower plate and the corner smudge. The
  2012 paper shows another die (6.7 mm x 1.8 mm, grating in the middle, interference monitor).
- Topology: one grating with four arms; opposite arms combined (north-west with south-east, south-west with north-east); one crossing
  at (874, 584.6); clean-up filter with a stub on each side; four 2 x 2 couplers; three lenses; two delay interferometers; two
  2 x 4 hybrids; eight photodiodes. No break from grating to diode in any lane, in the netlist or on the polygons.
- The short arm enters the hybrid at port 3 and the long arm at port 4: the last U-turn fits a 50 um radius only for port 4.
- Delay folds: rows y 427.3, 484.6, 541.9, 407.9, west vertical x 1398.5, as on the picture and in Fig. 2.
- Diode pairs: outer hybrid outputs to diodes 1 and 2 (pad 3), inner outputs to diodes 3 and 4 (pad 6), as in Fig. 1.
- 14 heaters: 10 named in the text, four on the grating arms in Fig. 2 and on the picture.
- Assumed values stay assumed: guide width, grating lattice, filter gap, vias and crossing are neither stated in ECOC 2010 nor
  resolved. The 590 nm lattice and 90 nm etch of the earlier receiver are cited correctly as another die.
- The arc at the top edge (lowest point about (357, 16)) is the bottom corner of the next die; withholding it is right.
- Review references 43 and 44, the caption and the license are handled correctly.

Not checked: build determinism, the negative tests, the viewer rendering.
