---
title: "Fidelity audit: rombouts2025-inp-8x8-bs-switch"
date: 2026-12-14
mode: fresh-context, read-only (skill step j, fidelity lens)
---

# Fidelity audit: rombouts2025-inp-8x8-bs-switch (2026-12-14)

Chip `pic_layouts/chips/rombouts2025-inp-8x8-bs-switch/`, paper Rombouts et al., J. Lightwave Technol. 43(22), 10079
(2025), text and figures in `references/rombouts2025/`. Audited GDS `outputs/layout.gds`, sha1
8a225b82f455a33e9aa490b6c6911d832ff8aea5. Picture: Fig. 2, `references/fig2.png` (1149 x 1008 px, byte-identical to
`references/rombouts2025/figures/img_p02_1.png`). All px are px of that file; um at 4.0 um/px. Path "4-2" means input 4
to output 2. The raster has a white frame that hides x 245-258 and 620-632 (y 14-982).

Method: the plan (links, devices, leads) was dumped in px and compared with the picture on crops, with line profiles
across guides and leads, and with least-squares fits of two equal arcs (S-bends) or a circle (corners) to tracked guide
centres. Scripts and crops are in the session scratch folder `audit_rom_fid/`, not committed. The checks, LVS and build
results were read from the existing logs, not rerun.

## Verdict

The topology is right: no wrong connection in 48 paths, and no contradiction with the paper. The bends are not: most are
drawn at half the radius seen on the picture, and the config calls the tight ones measured. Fix F1 before acceptance.

## Summary

| # | Severity | Finding |
|---|---|---|
| F1 | high | Fitted S-bends are mostly about 90-125 um radius on the picture, drawn at 42-68 um minimum; the `[measured]` reasons for the bends under 100 um are wrong |
| F2 | medium | First combiner MMI of outputs 2, 4, 6, 8 (probably also 3, 5, 7) is about 6-7 px (25 um) too far east |
| F3 | medium | Seven shuffle columns or turns are off by 2-4 px |
| F4 | medium | Lead corners are cut or rounded by 25-28 um on the picture, drawn square |
| F5 | medium | Contact metal of booster 1 is about 80 um too short at its west end |
| F6 | medium | The paper's path lists are not recorded: Fig. 3(b) "all paths" shows 29, the layout has 42 gated paths; the 6 paths without a gate cannot be switched off |
| F7 | low | Guide stubs on the west side of the 4 unconnected gates are missing |
| F8 | low | Bottom-edge mark is cut-off lettering in groups, drawn as uniform ticks |
| F9 | low | Lead width note understates the raw reading |
| F10 | low | Lead b4 and contact bars 4, 5 and 8 follow the bent guide, drawn flat |
| F11 | low | Light stubs at the right edge and the colour step on the 1-6 metal are not listed |
| F12 | low | Pixel coordinates in two kinds of visible names; gate symbols do not show their output |

Counts: 1 high, 5 medium, 6 low.

## Findings

### F1 (high) S-bends are drawn too tight

| Bend | Picture radius, um (fit rms, px) | Layout minimum radius, um |
|---|---|---|
| 4-4, west of gate | 103 (0.18) | 53-64 |
| 4-8, west of gate | 103 (0.45) | 59 |
| Input 3, first to second splitter | 99 (0.19) | 51 |
| Input 6, first to second splitter | 107 (0.20) | 49 |
| Input 6, to second splitter, upper / lower | 90 (0.02) / 119 (0.05) | 42 / 45 |
| Input 1, branch to its last splitter | 108 (0.08) | 44 |
| Output 4 fork, up / down | 96 (0.08) / 110 (0.12) | 50 |
| Output 6 fork, down | 95 (0.12) | 50 |
| 4-2, near the splitter | 96 (0.11) | 59 |
| 7-6, west of gate | 108 (0.04) | 58 |
| 8-7, west of gate | 111 (0.11) | 63 |
| 1-7 | 102 (0.08) | 61 |
| 1-5 | 126 (0.17) | 68 |

- Maximum slope, picture / layout: 4-4 1.29 / 1.81; 4-8 1.46 / 2.23; input 3 split 1.93 / 3.51; input 6 split
  1.30 / 2.79; output 4 fork 0.93 / 1.34. Guide positions inside these bends differ by up to 3-6 px.
- Some bends do read below 100 um: input 3 third-stage fork 73 (0.14), input 4 first split 72 (0.16), gate 1-1 to
  splitter 76 (0.11, layout 48). 5-4 at x 588 is the tightest, 51 um (0.12, layout 54.5).
- So the 179 pieces under 100 um are mainly a drawing artefact, not a property of the die. Not all 179 were fitted.
- Cause: Euler S-bends placed in waypoint windows that are too short. An offset dy at radius R needs
  dx = 2 sqrt(R dy - dy^2 / 4): 15.5 px offset at 25 px (100 um) needs 36 px; the layout uses 30 px.
- Fix: use two-arc circular S-bends at 100 um and widen the windows to the start and end seen on the picture. Keep a
  `tight_*` exception only where a fit supports it, with the fitted radius as its reason. Then correct the `[measured]`
  reasons in `config/checks.yaml`, the rows "Bend shape" and "Bends under 100 um" in `params.md`, and the scale note in
  `chip.yaml`, whose "above the 100 um minimum" conflicts with the 179 tight pieces.

### F2 (medium) First combiner MMI too far east

Guide centres (y px) of the two arms just east of the first MMI:

| Output | x | Picture | Layout |
|---|---|---|---|
| 2 | 107 | 236.0 / 262.0 | 241.2 / 257.8 |
| 4 | 103 | 495.9 / 509.4 | 500.0 / 507.0 |
| 6 | 104 | 700.1 / 715.0 | 704.0 / 713.0 |
| 8 | 104 | 882.3 / 897.7 | 886.0 / 895.0 |

The arms start at x about 85-86 on the picture, 92 in the layout. Outputs 2, 4, 6 and 8 were profiled; 3, 5 and 7
were not, so check them before moving theirs. Output 1 fits within about 2 px. Fix: move the MMI 6-7 px west, which also gives F1 its longer window.

### F3 (medium) Shuffle columns

| Guide | Picture x | Layout x |
|---|---|---|
| 3-4 | 351.5 | 354 |
| 3-5 | 359 | 361 |
| 3-6 | 364 | 367 |
| 5-8 | about 503 | 506 |
| 8-3 | about 512 | 513.5 (510.5 at y 681-685) |
| Open input of output 3 (place of input 7) | about 517 | 520.5 |
| 8-3, turn at (513-545, 815-873) | wider turn | 3-4 px off |

The pairs 5-7 / 5-8 and 8-3 / output 3 stub have a pitch of about 4-5 px on the picture, not 7. The other columns
checked fit within about 2 px. Fix: set these columns individually and redraw the 8-3 turn.

### F4 (medium) Lead corners

The outer corner is cut or rounded by about 6-7 px (25-28 um) on the lead corners seen, for example x 56-64, y 464-471.
Fix: chamfer or round the outer corner by 25 um.

### F5 (medium) Booster 1 contact metal

Bright metal runs x 988-1085 (97 px, 388 um); the layout starts at x 1008. The lead comes from the east, so it does not
explain the extra length. Fix: extend the contact metal west to x 988. Do not extend the active section: the stated
booster range is 170-300 um (p.2). Boosters 6 and 7 also start about 5 px further west (x 1004-1005, drawn 1009-1010).

### F6 (medium) Path evidence not recorded

- Fig. 3(b) (p.3, caption "for all paths") has 29 paths; Fig. 13(a) (p.6; p.5 text "All available paths have been
  tested") has 26. All are in the connection table with a gate SOA.
- 13 gated paths of the layout are not in Fig. 3(b): 1-6, 2-1, 2-3, 2-4, 2-6, 2-7, 3-2, 3-6, 4-6, 4-7, 4-8, 5-5, 8-3.
  The SOA of 2-7 is named in Figs. 7-9 (p.4). This is not a contradiction, but `params.md` says only that the paper
  gives no count.
- None of the 6 paths without a gate (4-2, 4-3, 5-1, 5-4, 6-2, 6-3) appears in the paper's data.
- Fix: record 29 and 26 with locators next to 42 and 48 in `params.md`. State in `params.md` and `chip.yaml` that the
  6 ungated guides are seen on the picture, have no SOA of their own, and so cannot be blocked one by one.

### Low findings

- **F7.** The bright bar of the unconnected gates starts at x 677 (input 6 and 7 groups) and 715 (input 3 group), drawn
  from 689.5 and 729.5. Ordinary bars start 3 px before the drawn end. This suggests a guide stub of 9-12 px (36-48 um)
  under the lead on the west side. Fix: draw it as an estimate, or list it as withheld.
- **F8.** The mark at x 432-690, y 997-1008 has groups with gaps at x about 481-491, 504-520, 537-550, 612-622 and
  650-662: a line of lettering cut by the picture edge. The 7 px tick pitch is a guess. Fix: withhold it.
- **F9.** Isolated leads read 12.9-14.2 px FWHM (52-57 um); b6, b7 and the leads at x 854 / 872 read 11.2-12.3 px
  (45-49 um). Leads at x 560.5 / 572 / 583.5 have 11.5 px pitch, so at most about 44 um there. The drawn 40 um stays
  inside its estimate; correct "12-13 px" in `params.md`.
- **F10.** Deviation up to 4 px. Fix: follow the guide, or note it.
- **F11.** Light stubs outside the frame line at x 1136-1149, y about 273, 665, 717 and 940. The 1-6 metal is yellow at
  x 363-387 and white at 387-411; the cause is unknown. Fix: list both as seen, not drawn.
- **F12.** Examples: "Bond pad, top rows, at x 62 px", "Two lines of gold text near (1014, 741) px". In the per-input
  gate views every symbol reads only "SOA". Fix: number the pads by row and position; label gates "SOA to output N".

## Paths

Followed on the picture: 48 of 48. Confirmed 48, wrong 0, not resolvable 0. Parts hidden by the white frame, with both
sides seen: 7-1 (column at x 620), 2-2 (x 618-632), 1-7 and 1-8 (next to x 245-258).

| Input | Outputs confirmed |
|---|---|
| 1 | 1, 5, 6, 7, 8 |
| 2 | 1 to 8 |
| 3 | 2 to 8 |
| 4 | 2 to 8 (2 and 3 without a gate) |
| 5 | 1, 3 to 8 (1 and 4 without a gate) |
| 6 | 2, 3, 6, 7, 8 (2 and 3 without a gate) |
| 7 | 1, 6, 7, 8 |
| 8 | 1, 3, 6, 7, 8 |

Not resolvable, outside the 48 paths: the end of the open input of output 1 (place of input 6), whose column would lie
under the white frame at x about 628; the exact x of the last input 2 splitter (its connection is clear).

## Settled doubts

| Doubt | Result | Evidence (px) |
|---|---|---|
| Input 8, three lower rows | y 872 to output 1, y 887 to output 6, y 902.5 to output 3 | Columns at x 605.5 and 613 (y 836-846); at y 854-858 the right one moves to x 616+ into row 872, the left stays at 604.5 and goes to row 887 |
| 8-3 | Confirmed | Row 902.5, diagonal (618,893)-(605,880), row 873, up at x about 513, diagonal (513,655)-(535,637), x 537, row 387 |
| 5-1 and 5-4 | Confirmed | One guide at y 540 forks at x about 656; upper arm turns up at x 636.5, lower arm goes to x about 589 and up to y 507.5 |
| Paths without a gate | Real through guides, no gate missed | No contact bar on rows y 447 / 454.5, 540, 638 / 649 |
| Output 3 input order 1, 2, 3, 6, 7, 8, 5, 4 | Confirmed | Four nested arcs at x 491, 536, 545, 553.5; input 4 joins from below |
| Open input of output 3 (place of input 7) | A separate guide | Still seen at y 803-806, ends under the lead at y 806-826 |
| Other open inputs | Ends of the output 1 stubs for inputs 3 and 4 and the output 2 stub for input 5 fit | Gone by y 370-372, 401-403; last seen near y 497 |
| Diagonal near x 620-650, y 215-225 | Guide of path 2-2 | y 211.5 at x 594, 214.5 at 606, 227 at 645, 232 at 662; layout within about 1 px |
| Loop under "TU/e" | Input 3 guide from booster to first splitter, not a logo | Circle fit in `params.md` agrees with the overlay |
| 4 unconnected gates | Confirmed at y 408, 696.9, 712.2, 804.7 | No guide west of the lead, short stub to the east |

## Verified correct

- **Stated values (p.2):** gates 500 um, some 340-700; boosters 170-300 um; spacing 60 um, groups 120-160 um; three MMI
  stages; shallow crossings; angled inputs and straight outputs. p.6: sparse layout, not all ports connected. The 100 um
  minimum radius comes from the companion paper (p.3) and is for deep-etched guides.
- **SOA order:** Figs. 7-9 (p.4) give 2-7, 2-8, 3-3, 3-4, 3-5; the rows at y 289.2, 304.5, 319.9, 334.7, 350.4 match.
- **Counts on the picture:** 46 gate bars, 8 boosters, 42 splitter MMIs, 56 combiner MMIs, 59 pads, 54 leads.
- **Scale:** horizontal side 1147 px = 4.6 mm, vertical side 1002.5 px = 4 mm; aspect 1.144 against 1.15; 4.0 um/px.
- **Estimates kept as estimates:** guide width 2 um (not resolvable), MMI 64 x 8 um, plain crossings.
- **Marks:** "TU/e", "Designed by AREF", "SPANKE", "By Aref", numbers 0-3 and 10-15. Withholding the two gold text lines
  (x 990-1038, y 725-757) is right; they are not readable with certainty.
- **Visible text:** no decision ids, DevLog references, internal codes or local paths in the manifest.

## Electrical regions

| Region | State | Comment |
|---|---|---|
| Top pads and leads | Drawn | 31 pads; 5 without a lead (x 360, 427, 460, 839, 907), confirmed |
| Bottom pads and leads | Drawn | 28 pads, confirmed |
| East leads to the boosters | Drawn | Confirmed |
| Gate contact bars | Drawn | Every bar lies on its guide; see F7, F10. Bar length of 2-3 not resolvable (white to x 528) |
| Booster contact bars | Drawn | See F5 |
| Ground (n) contact | Withheld | Not stated and not seen; correct |

All 54 leads reach the SOA they are drawn to, and no lead crosses another.
