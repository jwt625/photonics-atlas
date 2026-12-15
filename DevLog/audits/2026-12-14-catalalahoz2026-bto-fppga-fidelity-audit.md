---
title: "Fidelity audit: catalalahoz2026-bto-fppga"
date: 2026-12-14
mode: fresh-context, read-only (skill step j, fidelity lens)
---

# Fidelity audit: catalalahoz2026-bto-fppga (2026-12-14)

Chip `pic_layouts/chips/catalalahoz2026-bto-fppga/`, paper Catala-Lahoz et al., Nature Photonics (2026),
doi:10.1038/s41566-026-01934-y, source `references/catalalahoz2026/` (page locators = preprint pages). Audited: a copy of
`outputs/layout.gds`, `netlist.yaml`, `config/`, `params.md`, `chip.yaml`, `outputs/lvs/`. Nothing was rebuilt or edited.

Frames: "px" = Fig. 1(e) deskewed (`fig1e_deskewed.png`, 2742 x 667, 3.77 um/px), continuous (0 = image edge; a pixel
centre is index + 0.5). "(d) px" = Fig. 1(d), 1.21 um/px. "(c) px" = Fig. 1(c), about 19 um/px, turned 180 deg against
Fig. 1(e). Crops and scripts stay in the session scratch folder `audit_cat_fid/` (`CF/` below, not committed).

## Verdict

Pass after fixes. No high finding. The mesh, the 34 port numbers, the 116 leads, the ground nets and the scale are right.
Three medium findings: one lead bundle is drawn up to 2 px too far left, the top left pad has a lead and a net, and the
silicon transition inside the barium titanate window is visible although the files say it is not.

| Id | Severity | Finding |
|---|---|---|
| F1 | medium | The 16 vertical leads of column 5 (cells 25-32) are drawn 1.0-2.0 px (4-7.5 um) left of the picture |
| F2 | medium | Top left pad: it is fed by the lower arm of cell 0; listed as a pad without a lead |
| F3 | medium | Transition of the guide 19-20 um inside each window end is visible; the files say the picture does not show it |
| F4 | low | Barium titanate window 50 um high, reads 55 um on Fig. 1(d) |
| F5 | low | Fill: 3 squares where there is no patch, about 14 visible patches or slivers not drawn |
| F6 | low | Ranges too narrow: lead width (9 um, reads 9-14) and coupler width (5.8 um, reads 4-8) |
| F7 | low | Small dark notches on the clear band of the unit cell neither drawn nor listed |
| F8 | low | Bond pads on two metal levels: assumption not tagged |
| F9 | low | Dates and file names say 2026-12-15 in files written on 2026-12-14 |

## Findings

**F1 (medium) Column 5 leads sit too far left.** Dark-band centres on intensity profiles against the drawn x. Other bundles
agree with the picture within about 0.3 px (median), so this is local. Not a stitching effect: the cells of column 5 sit at
0.0 px from the lattice and those of column 6 at 0 to +0.25 px. Crops `CF/z1.png`, `CF/z2.png`, `CF/o31.png`.

| Below the mesh: lead | u32.s | u32.n | u31.s | u31.n | u30.s | u30.n | u29.s | u29.n | u28.s | u28.n |
|---|---|---|---|---|---|---|---|---|---|---|
| drawn x | 1447 | 1455 | 1463 | 1471 | 1479 | 1487 | 1495 | 1503 | 1511 | 1519 |
| picture x | 1449.0 | 1456.9 | 1465.0 | 1473.0 | 1481.0 | 1488.9 | 1496.5 | 1504.2 | 1512.0 | 1520.4 |

| Above the mesh: lead | u25.n | u25.s | u26.n | u26.s | u27.n | u27.s |
|---|---|---|---|---|---|---|
| drawn x | 1461 | 1469 | 1477 | 1485 | 1493 | 1501 |
| picture x | 1462.2 | 1470.0 | 1478.0 | 1486.0 | 1494.0 | 1502.0 |

Fix: put the picture values into `config/placement.yaml`, leads u25-u32. Reading error about 0.3 px.

**F2 (medium) The top left pad belongs to cell 0, lower arm.** On Fig. 1(c) every pad of that row has a lead. With ground
strips 1 and 2 as the x reference, the lead of this pad comes down at x about 262 px, which is the drawn lower-arm lead of
cell 0 (x 262); its level is at y about -0.6 px, just above the panel frame, so the joint itself is not on Fig. 1(e). The
next pad up takes the upper arm of cell 0 (x about 270). The right side shows the same order inside the panel: the first
right pad takes the lower arm of cell 50 at y 4.3 px, and the left rows sit 6.6 px higher. Crops `CF/c_right.png`,
`CF/tl.png`. Fix: put `pad_l00` on the net of u00/s, describe the joint as withheld "just above the picture's top edge, seen
on Fig. 1(c)", drop the separate withheld pad of that lead. Text to follow: `params.md` (bond pads, leads: 26 leads have
their pad drawn, 90 do not), `chip.yaml` ("bond pads of 91 leads"), the pad's name "no lead seen", and its exception in
`config/checks.yaml`.

**F3 (medium) The transition in the window is visible.** On Fig. 1(d) each arm is thin and faint from the window end
(x 269 (d) px) to x 285, a broad dark line (2.5-3 px) from x 285 to 850, and thin again to the other end (x 867): 16-17 px,
19-20 um, at each end; the broad section is about 565 px, 680 um. Fig. 1(e) shows the same: the arm lines start inside the
pale box. `params.md` and `chip.yaml` say the picture does not show the taper. That it is the silicon taper of p.11 is an
inference; the paper gives no length. Fix: keep the taper withheld for its widths (not resolved at 1.21 um/px), but state
its measured place and correct both sentences; or draw the width step with an [assumed] tag.

**F4 (low) Window height.** Dark outline at y 137.5 and 183.5 (d) px: 46 px = 55 um. Drawn 50 um, range given 48-55 um. Fix:
55 um, or say that 50 um is the middle of the pale tone and the outline.

**F5 (low) Fill.** Of 1277 squares and 20 strip dots, three have no bright patch: (1467.5, 578.5), (1467.5, 611.7),
(1467.5, 644.9) px; the real patches are at about (1470, 585), (1470, 618), (1470, 651) and are drawn already, so these three
overlap another row grid. Remove them. Seen and not drawn: (707, 578.5), (707, 611.7), (708, 645), (695, 141), (1370, 9);
sliver (731, 42); half hidden beside the test couplers (564, 76), (1538, 76), (1649, 76), (842, 109), (1037, 109); dots on
the strips near y 124.5 at x 414, 2372, 2429, 2456. Add, or list as partly hidden. Crops `CF/miss.png`, `CF/low.png`.

**F6 (low) Two ranges.** Lead: 2.3-2.75 px between the dark-edge centres (9-10 um; 8.5-9 um on Fig. 1(d)), outer dark band
3.8 px median (14 um; 12.6 um on Fig. 1(d)). Nine um is defensible; state 9-14 um. Coupler bar: the bright core is 4.5 (d) px
wide at half level (5.4 um), the dark edges 6-6.5 px apart (7.3-7.9 um). 5.8 um fits 50:50 at the measured 43 um length
(paired interference, index 2.85, gives about 41 um before the mode-width correction); state 4-8 um instead of 4-6.

**F7 (low) Notches.** Short dark marks on the upper side of the clear band at x 187-198, 253-261, 877-882, 938-949 (d) px,
y about 148. Function unknown. Fix: one line in the not-drawn list.

**F8 (low) Pad levels.** Pads are drawn on both the lead metal and the strip metal. They read black on Fig. 1(e) and pale on
Fig. 1(c); neither picture fixes the level. Fix: add to the [assumed] entry on metal levels.

**F9 (low) Dates.** `chip.yaml` (`date`, file names), `config/lvs.yaml` `generated_at` and the manifest report say
2026-12-15; the config files say 2026-12-14. If the 15th is the planned publication day, no change; otherwise align.

## Passed checks

| Item | Result | Evidence |
|---|---|---|
| Stated values | pass | Opened: 58 cells, 116 shifters, 34 ports, 2 x 10 mm2 (p.4); two 50:50 couplers and a shifter per arm (p.3); 950 um, 350 um, 1.48 dB, 12.73 ps (p.5); 1565 +- 15 nm (p.6); 220 nm silicon, 3 um oxide, vias, 8 deg, test structures (p.11, p.17); core 512.6 x 242.5 nm (p.23). Atlas rows agree |
| Scale, electrodes | pass | 423-714 (d) px = 290-291 px against 289; fill pitch 87.37 (d) px (builder 87.22) and 27.85-27.99 px in the three middle windows of (e) (27.85); ratio 3.12-3.14 (3.132). The end windows gave weak, unusable peaks |
| Scale, pads and fibres | pass | pads 53.18-53.20 px (53.1); Fig. 1(c): pads 10.330-10.345 px (10.335), fibres 6.57-6.58 px (6.56) -> 199.5-200 um -> 3.75-3.76 um/px. The 127 um fibre pitch is the standard value, not stated |
| Scale, die width | pass | edge shadows at about 23-29 and 2713 px; choice of edge inside the left shadow moves the scale by at most 0.2 % |
| Stitching | pass | contact and centre-electrode offsets of all 58 cells from one lattice: -0.75 to +0.5 px in x, +-0.25 px in y. Largest step between neighbouring columns 0.25-0.75 px (columns 2-3, 4-5). Nothing at the tone changes at x 1272 and 1496 |
| Mesh | pass | Cells and links extracted again from Fig. S3 (p.19): 58 cells in columns 8/5/8/4/8/5/8/4/8, 99 links, 34 free ends; equal to the netlist at cell-end and at upper / lower port level. The picture shows a guide band along every drawn link |
| Port numbers | pass | all 34 against Fig. 4(b) (p.8), e.g. P1 upper right of cell 8, P16 lower right of cell 32, P28 lower right of cell 50. Printed paths 2-15, 7-27, 10-24, 32-19 and the Fig. S3 path 3-16 exist in the netlist |
| Leads | pass except F1, F2 | all 116 followed end to end on 5x overlays of the whole die; median offset +0.24 px (verticals), -0.37 px (horizontals) |
| Unit cell | pass except F3, F4, F7 | electrodes: centre 9.5-10 (d) px (drawn 10.8 um), side 8.5 px (9.6 um), slots 4.5-5 px (5.4 um) with the guide in the middle; arms 14 px apart (16.2 um); coupler 36 px long (43 um) |
| Physics of the drive | pass | the centre electrode is common to both arms; its dark tail runs from the contact near the east end to the gold strip; the outer electrodes each have a west contact and their own lead |
| Ground strips, cross bar, pads, test couplers | pass except F2 | strip edges 370-386 px (dark-edge centres; drawn width 14.8 px, inner edge to edge about 14-15); cross bar x 894.8-1440.5, y 124.4-138.4; 13 pads per side; 27 test couplers, one test pad, two test leads |
| Debris left out | pass | hook x 2560-2572, y 15-87; blob x 1775-1792, y 638-648; line x 1600, y 130-160: none follows the circuit |
| Wording | pass | no internal codes, local paths, emoji or agent words in `chip.yaml`, part names, manifest or schematic labels. `params.md` carries atlas row ids as source tags (internal sheet) |

## Doubts settled

| Doubt | Answer |
|---|---|
| Ground groups {1,2}, {6,7}, {8,9} | Correct. Fig. 1(c) shows a bar joining strips 1 and 2 and one joining 8 and 9 beyond the top edge of Fig. 1(e), and one joining 6 and 7 beyond the bottom edge; 3-4-5 by the drawn bar. The end bar of strip 6 passes below the end of strip 4 without touching. Four nets |
| Lead order at columns 7-8 | Correct. 14 leads of cells 39-45 nest without crossing; levels 5.6, 13.7, 21.5, 29.5, 37.5, 45.5, 53.5, 61.4, 80.6, 99.6, 117.8, 126.2, 133.3, 141.5 px match at both corners |
| Lower-arm lead of cell 50 | Correct. Corner at x about 2541, y 4-5 px, then into the first right pad |
| Top left pad | Has a lead: cell 0, lower arm (F2) |
| Coupler width 5.8 um | Inside the reading of 5.4-7.9 um; widen the range (F6) |
| Bend 10.5 um in the loop turns | Not resolvable (the turn covers about 5 px); overlays follow the band. Keep as estimate 10-20 um |
| Three metal levels and order | Leads, strips and electrodes cross without joining, so separate levels are needed at the crossings; number and order cannot be read. Keep [assumed] |
| 236 fill squares between leads | Sound: all but the three of F5 show a patch or a sliver |

## Electrical regions

| Region | State | Comment |
|---|---|---|
| Outer electrodes, 116, with west contacts | drawn | matches Fig. 1(d) |
| Centre electrodes, 58, with tail to the gold strip | drawn | common electrode of both arms |
| Leads, 116 | drawn to a pad or the panel edge | F1 |
| Die-edge pads, 26 | drawn; first of each side cut by the frame | F2 |
| Gold strips, 9, and the bar of columns 3-5 | drawn | |
| Bars of the other ground groups | withheld | outside Fig. 1(e); visible on Fig. 1(c) only, at 19 um/px |
| Rest of the leads that leave the panel, and their pads | withheld | same reason; 90 leads after F2, not 91 |
| Test pad and two test leads | drawn; the rest withheld | leaves the panel at the top |

No withheld electrical item lies inside Fig. 1(e). Optical items withheld: port couplers outside the panel (correct), taper
(F3).
