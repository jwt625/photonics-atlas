---
title: "Final audit: rizzo2023-kerr-dwdm-tx (fidelity and structure, after fix pass 1)"
date: 2026-12-16
mode: fresh-context, read-only
---

# Final audit: rizzo2023-kerr-dwdm-tx

Fresh context, read only, on the build of 2026-12-16 00:17 (`layout.gds` sha256 7a46e9a0...). Everything that writes ran in a scratch
copy of the chip and harness; the 42 files of the chip and web folders hash the same before and after. Positions are px of the
die picture, counted from its corner (pixel centre = index + 0.5), at 2.718 um/px.

## Verdict

**Accept.** 0 high, 0 medium, 4 low. All first-round findings are closed except S4 (schematic views, fixed elsewhere and not judged
here) and S9 (accepted before). The fix pass added no error in the layout. N1, N2 and N4 are text; N3 is 13 fine fill squares. None
needs a further audit.

## First-round findings

| Id | State | Own evidence |
|---|---|---|
| F1 bus ends B and C | closed | Splitter body, brightness centroid against drawn: A 95.89 / 95.87, B 212.19 / 212.25, C 252.92 / 252.90, D 369.29 / 369.31. All hooks lie inside their dark windows; the row of squares at y 207 is complete and clear of the guide; the build reports no square left out |
| F2 missing large squares | closed | 17380 drawn. Own detection on the picture finds no clean square without a drawn one, and one damaged square (N2). No drawn square without a bright spot (lowest contrast 75 grey levels) |
| F3 96 against 88 | closed | `chip.yaml`, `params.md` (count table and open points) and the stated counts give 96 stated, 88 on both pictures; 40 + 9 + 39 pads counted from the polygons |
| F4 bus dip at the disk | closed | Dip 1.44 um, follows the line on the close-up over its full width; disk radius 4.03 um; gap 0.295 um drawn, stated as 0.29 with the range 0.2-0.5 and as an estimate |
| F5 keystone | closed | Stated in `scale.yaml`, `params.md`, `placement.yaml`. Own pad fit: bottom row -1.7 px per 1000 px (stated -1.54), top row +0.6 (stated +0.36, with a coarser method here) |
| F6 level of three traces | closed | Two levels measured, lower one tagged as an estimate. The solid orange block at x 1080-1140 is there. The close-up shows the same orange for both levels beside the device, so the estimate cannot be made firmer |
| F7 fine fill | closed | Row above the modulator lead drawn (two squares), three-port row starts at x 270 against 255 close-up px, extra row at the phase shifter gone, window below bus B right. See N3 for a small rest |
| F8 phase-shifter leads | closed | Step of 0.63 um to the west on both leads, on the close-up edges |
| F9 chip.yaml | closed | Modulator C3, the pad without metal and the 88 / 96 conflict are named |
| F10 names | closed | "d.c. trace, modulator A2, heater end 1"; "..., ring phase shifter, west lead" |
| S1 vias at modulator C3 | closed | Box deleted, two labelled stubs, both lead vias have a negative test that is caught |
| S2 missing heater | closed | Separate entries for heater and contacts; heater deleted: 31 findings |
| S3 connection count | closed | 432 in `chip.yaml` and in the manifest |
| S4 schematic views | not judged | Excluded from this audit. The unclear short names are gone |
| S5 curvature step | closed | Two Euler S-bends, smallest radius 3.76 um, cell in the smooth check |
| S6 large fill | closed | No square outside the die. Smallest centre distance 10.6 um, so the smallest gap is 2.7 um. Layer text says that the squares lie above the traces |
| S7 shorthand and raw tags | closed | No raw tag, code or abbreviation in the 29 distinct descriptions of the manifest; pad lists are right |
| S8 leftovers | closed | Unused functions gone, port names corrected |
| S9 repeated cells | accepted | Harness needs unique names |
| S10 thin reasons | closed | Coverage, not centring, is stated; fill is named as outside the spacing check |

## Changed regions against the picture

Crops at 6-16x of the die and the close-ups with the GDS outlines over them.

| Region | Result |
|---|---|
| Splitters B and C, bank-B hook | On the picture, including the small patch of fill between the two hooks of bank B |
| Fine fill above splitter C | Row gone; the picture is dark from the trace to the guide |
| Fine fill elsewhere | Median red level by row under each bus, at the couplers and in the top bundle: every window edge within one fill row (1.1 px). 23 px of the whole die have drawn fill on dark ground, mostly in the row at coupler 1 (y 47-48) |
| Squares beside pads | Bottom row at x 1060-1445, columns between bottom pads: complete |
| Modulator | Disk, dip, bar, riser, fingers, ring contact and lead steps within 1-2 close-up px (0.1-0.2 um). Heater course and vias are not visible and are tagged as assumed |
| Phase shifter | Comb, bars, six lower segments, tapers and leads within 1-2 close-up px |
| (De)interleaver cell | Every run, hook and splitter on the line of the close-up |
| Three-port and four-port splitters | Body sizes and tapers right |
| Facet | Coupler windows and the last column of squares right; the shift of up to 0.96 um is stated |
| Modulator C3 | One bright spot beside the disk, no trace beyond it; neighbours C2 and C4 show their traces |

## Electrical, from the polygons

Own extraction with the upper metal, lower metal and large fill as conductors.

| Item | Result |
|---|---|
| Islands | 153 of traces and pads: 152 named, 1 unnamed (bottom pad 27). 303 labels, no island with two names, no name on two islands |
| d.c. pads | 88: every pad carries the net of the device its trace reaches; top pads 28 and 29 share one net; pad 27 alone |
| RF pads | 64 pads, 64 nets |
| Heaters | 44, each on exactly two nets of its own device (32 modulators, 12 phase shifters) |
| Modulator contacts | 4 separate lower-metal pieces: ring contact 8 contacts, centre 1, heater ends 1 each, one via to the upper metal each |
| Vias | 329 between the metals, all on both; 532 silicon contacts, all under lower metal |
| Large fill as a metal level | 17380 islands, none joined to a trace; 3568 lie over the upper metal, 96 over the lower. The reading is supported: on the interleaver close-up whole cream squares cover the traces, which go on at both sides. A square joined to two traces is caught by the checks |

## Optical, from the polygons

Device boxes cut out of the merged core, wire pieces followed from box to box.

| Path | Result |
|---|---|
| Lanes | 32 of 32 from coupler 7 to coupler 3, eight modulators on each of the four buses; banks A and D through one crossing each |
| Bus taps | D to coupler 1, C to 2, B to 5, A to 6 |
| 10 % taps | De-interleaver to coupler 8, interleaver to coupler 4 |
| Ends | 82 wire pieces between devices, two ends each; 6 terminated ports; no open port |
| Core pieces | 41 = 1 network + 2 tap lines + 6 rings + 32 disks; still 41 after closing gaps up to 40 nm |

## Reruns

| Item | Result |
|---|---|
| Two builds | Both byte-identical to the file on disk |
| `netlist.yaml`, manifest, LVS report, layer file, preview | Regenerated, byte-identical |
| Checks | 9 classes, 0 findings; harness self-test 143 cases pass |
| LVS, strict | 421 exact, 1 withheld, 0 findings; nets 152 / 152; 5 of 5 counts equal |
| Chip negative tests | 26 of 26 |
| Own negative tests | 1 nm cut at a bus seam, bridge between RF fingers, two RF names swapped, arm and ring lead names swapped: caught. Lower metal of all 31 modulators deleted: not caught. This is the known harness gap H3 of the structure audit; the layout itself is right |
| Counts | 223 cells, 422 components, 432 connections: equal to GDS and manifest |
| Connection kinds | 251 connections: 151 electrical, all between electrical ports and with a net name; 100 optical, all between optical ports |
| Text | Citation, DOI, CC BY 4.0 and the trademark sentence right; no local path, decision id, name of a person outside the citation, emoji or non-ASCII character in the 28 source files. Atlas row ids only in `params.md`, as in 10 other chips. `ruff check` passes; 15 chips valid |

## New findings

| Id | Severity | Finding | Fix |
|---|---|---|---|
| N1 | low | The paper says that all thermal biases were addressable, with 100 % yield of the d.c. wirebonds (p.5). On the picture modulator C3 has no heater trace. `params.md` names the missing trace but not this conflict | Open points in `params.md`: "The paper states that all thermal biases were addressable (p.5); on the pictured die modulator 3 of the third bank has no trace. Not resolved." |
| N2 | low | One large square is seen but not drawn and not listed: (276.5, 285.5), between two RF pads of bank C, dimmer than its neighbours and partly covered. The squares cut by the bottom and left picture edges are also not drawn, without a note | Add the square, or one line in the withheld table; add "squares cut by the picture edge are not drawn" |
| N3 | low | 13 fine squares lie in the dark window under the taper ends of two four-port splitters: 8 in the lower stage-2 de-interleaver cell, 5 in the lower stage-1 interleaver cell, 8.2-8.4 um from the axis. On the four-port close-up the first row is 12 um from the axis along the whole splitter | Add a window box about the four-port splitter for the four cells without one: 66 um to each side along the axis, 8.0 um above and below it (this removes the 13 squares and keeps the rows at 9.2 um and beyond) |
| N4 | low | The text at the top of `cells/devices.py` says "five lower bar segments"; six are drawn and measured | "six lower bar segments, five with short fingers" |

## Not checked

How the schematic views are drawn, and the look in gdsjam. `schematic.py` and `lvs_export.py` changed in the repository after the scratch
copy was taken, so the LVS export has to be run again when that work is finished. Assumed values (gap under the metal bar, heater
course, tap couplers, coupler tapers, vias) cannot be verified on the picture.
