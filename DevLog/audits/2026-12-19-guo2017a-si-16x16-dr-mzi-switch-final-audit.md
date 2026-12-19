---
title: "Final audit: guo2017a-si-16x16-dr-mzi-switch"
date: 2026-12-19
mode: fresh-context, read-only on the chip (skill step j, last pass before publication)
---

# Final audit: guo2017a-si-16x16-dr-mzi-switch (2026-12-19)

Chip `pic_layouts/chips/guo2017a-si-16x16-dr-mzi-switch/`, GDS sha256
5a356887822cf17723650d94a686077e7e82fc6778ed541f39f88692bd9e0275 (as claimed by fix pass 2; measured on the committed file and after
both of my runs). Sources: Guo et al., J. Lightwave Technol. 36, 225 (2018), Fig. 4(a) (`references/fig4a.png`, 2050 x 940 px, 5.377
um/px) and Fig. 3(a) (`img_p03_1.png`); Shen et al., Opt. Express 27, 16945 (2019). The runner was run in place, as briefed; the 31 files
of the chip folder and its web folder outside `.scratch/` and `__pycache__/` hash the same before and after both runs. Probes ran on GDS
copies in the scratchpad. Picture px are px of `fig4a.png`. Profiles on the purple channel ((R + B) / 2 - G) minus a 13 px running mean
across the line, sub-px sampled.

## Verdict

**PUBLISH AFTER N1.** No high finding. All 22 earlier findings (F1-F10, S1-S12) are fixed or withheld for an accepted reason, with one
exception: F5, which is still only partly fixed (N1, medium). The fix pass 2 deviation holds. The reversed row numbering of C, D, F and G
follows from the picture. My own bend traces in both fields give the stage 2-3 map (levels 1, 5, 2, 6, 3, 7, 4, 8 of C counted from the
south) and the stage 5-6 map (levels 1, 3, 5, 7, 2, 4, 6, 8 of G counted from the east). The geometry argument is also right: with L-shaped
bundles in reading order, the identity bundle would carry 120 crossings and the stage 2-3 link 120 - 12 = 108. The drawn guides, bends
and 12 crossings sit on the picture lines within 1 px. Five low findings (N2-N6).

## Runs

| Item | Result |
|---|---|
| `run --chip pic_layouts/chips/guo2017a-si-16x16-dr-mzi-switch all`, twice | both RUN PASS (204 s, 207 s): build, checks, lvs, lyp, preview, negtests. The briefed `--chip guo2017a-si-16x16-dr-mzi-switch` (slug only) stops with "no config/lvs.yaml", so the runner needs the folder path |
| Determinism | GDS sha256 5a356887...0275 after run 1 and after run 2, equal to the committed file; manifest, lyp, `layout.png` and the rest of the 31 hashed files unchanged |
| Checks | wg 0, optical 0, metal 0 (281 labels = 281 nets, 0 short, 0 floating), ports 0, bends 0 (S-bends 20 um floor, ring exception 9.5 um on 112 placements), conn 0 (1572 optical connections, 432 drawn ends abutting a withheld end), nets 0 (896 electrical connections), etch 0, active 0 (112 heaters, 56 diodes) |
| Negative tests | 20 / 20 (a-t) caught, each by its intended class |
| Guards | 10 / 10 (g0-g9) |
| LVS strict | 2281 exact + 340 withheld, strict findings 0, errors 0; 10 stated counts ok (56, 112, 112, 112, 56, 88, 224, 36, 16, 16); nets 281 = 281; `clear_wires` 0 findings in 410 views |
| Counts | chip.yaml 429 cells / 2621 components / 2468 connections = GDS and manifest; `design.gdsFile` = published GDS name |
| `lyp --check` | 13 entries in 5 groups, 1 hidden |
| `scripts/build_pic_layouts.py --check` | 22 chips valid |
| Hygiene | chip text files and manifest: no absolute paths, decision ids, DevLog references, agent names or non-ASCII; `gdsjam_example_id` not set |

## Earlier findings

| Id | Status | Own evidence |
|---|---|---|
| F1 lead fans | fixed (fans); runs to pads withheld, accepted | 280 fans drawn as nested brackets up to their turn towards the pad rows. 3x compares of columns B (x 520-740, y 200-445) and F (x 1420-1660, y 590-800): the bracket envelopes sit on the picture (B outer west x 524 vs about 523-527, east 690.7 vs about 693; F outer west 1477 vs 1477). The triangle order is right: the leads nearest the pad side are innermost. The 280 runs to the pads and the edge band are withheld one per lead, with the reason that the lead-to-pad assignment is not resolved. The edge band is drawn |
| F2 stage-link guides | fixed | 88 pieces in four fields: 40 whole-guide pieces (16 guides cut at 12 crossings) and 48 stubs. Traces in the section below |
| F3 scale wording | fixed | "conflict" appears only for the one / two U-loop text conflict. Printed 12.1 x 4.6 mm described as the whole die in params, chip.yaml and layers.yaml |
| F4 port separation | fixed | 43 um `[measured]`; the destination legs of the stage 2-3 field pair up 7.6-8.1 px apart (750.8 / 742.8, 730.1 / 722.5, 710.6 / 702.5) |
| F5 test-structure leads | partly fixed (N1) | Long line 35 um and riser drawn. The 16 leads of the 17-pad row and the disc leads are still withheld |
| F6 dark rectangle | fixed | `marks: []`, reason in placement.yaml |
| F7 reference loops | fixed | east loop tagged Shen p.6, "under the authors' red box edge, not seen" |
| F8 pad count | fixed | 172 edge pads (25 + 24 + 36 + 37 + 12 + 12 + 13 + 13) + 60 test pads = 232, the same in params and placement |
| F9 PIN side | fixed | `[measured: column B input-side lead rows]` |
| F10 dummy fill | fixed | `dummy_fill` withheld with its reason |
| S1 bend floor | fixed | floor 20 um, `^ring_arm` 9.5 um; negtests r / s (12 and 15 um S-bends) caught |
| S2 floating allow | fixed | one box per pad row and test pad, each with a reason; negtest t (stray Al square) caught |
| S3 fan structure | fixed | `fans` block cell with 280 fan seams; fans with e1 / e2 and nets on both connections |
| S4 guards | fixed | build.py states that guards run at build time only; negtests rerun them with `--gds` |
| S5 cut lead | covered | negtest j caught by `nets` |
| S6 identity | recorded | now also covers the drawn link pieces (N2) |
| S7 heater width | fixed | 0.8 um |
| S8 coverage comment | fixed | "about 95 %" |
| S9 schematic labels | fixed | "Fan, upper", "To pad, common", ... |
| S10 input / output views | fixed | `lkin_a` / `lkin_b`, `lkout_a` / `lkout_b`, 8 guides each |
| S11 guide width text | fixed | "500 nm guides, widened to 2 um on the long runs" |
| S12 example id | fixed | not set |

## Fix pass 2 deviation: reversed numbering, bends and crossings

Geometry. In an L-shaped bundle from row A (south side) to column C (west side), guide a crosses guide b when a leaves A west of b and
turns north of b. A bundle without crossings therefore pairs A's westmost line with C's southmost level. Counting C from the north
reverses the order: the identity bundle would carry C(16, 2) = 120 crossings, and the stage 2-3 unshuffle 120 - 12 = 108, more than the 88
stated for the whole switch (p.3). The same holds for F (east side) to G (south side), where F's southmost line pairs with G's eastmost.
The C to D and D to F bundles are parallel horizontal runs with 4 crossings each, so D and F follow C (counted from the south). B to A and
G to E come out in reading order for B, A and E, and from the east for G. The netlist reproduces the Fig. 3(a) red path (SE11, SE52, SE73,
SE84, SE75, SE56, SE17). Fig. 3(a) is a schematic and fixes only the abstract numbering; the picture fixes where each row sits.

Picture, stage 2-3 field (bend = where the vertical ridge along a row-A line ends, and where the horizontal ridge at a column-C level
starts):

| Row A line (x px) | Vertical ends at (y px) | Map level (from the south) | Level y | Horizontal starts at (x px) |
|---|---|---|---|---|
| 1 (182.5) | 748 | 1 | 750.8 | 184 |
| 2 (190.8) | 708-712 | 5 | 710.6 | 190 |
| 3 (203.1) | 740 | 2 | 742.8 | 205 |
| 4 (211.4) | 700-704 | 6 | 702.5 | 211-214 |
| 5 (224.0) | 728-732 | 3 | 730.1 | 223-226 |
| 6 (230.9) | 684-688 | 7 | 688.4 | 232 |
| 7 (243.4) | 720 | 4 | 722.5 | 244-247 |
| 8 (251.7) | 680-684 | 8 | 680.4 | 250-253 |

Reading order would send line 1 to the north end of C (600.1 px); the picture shows it at 750.8. The horizontal at 710.6 px dips at x
203 / 224 / 243 and continues, so it is a crossing, not an end. That gives 3 + 2 + 1 = 6 crossings (the inversions of 1, 5, 2, 6, 3, 7, 4, 8).

Picture, stage 5-6 field (horizontal ridge along each F line ends; vertical ridge at each G line ends):

| F line from the south (y px) | Horizontal ends at (x px) | Map level (from the east) | Level x | Vertical ends at (y px) |
|---|---|---|---|---|
| 1 (752.4) | 1765-1771 | 1 | 1768.8 | 748-752 |
| 2 (744.3) | 1747 | 3 | 1750.5 | 744 |
| 3 (734.6) | 1726 | 5 | 1728.7 | 728-732 |
| 4 (726.6) | 1708 | 7 | 1708.2 | 724 |
| 5 (712.3) | 1756-1762 | 2 | 1760.4 | 708 |
| 6 (704.3) | 1741 | 4 | 1742.4 | 700-704 |
| 7 (692.0) | 1717-1720 | 6 | 1720.4 | 688 |
| 8 (683.8) | 1699-1702 | 8 | 1700.0 | 680 |

The north half agrees too: G levels 9, 10 and 11 end at y 668, about 628 and 660 px, where F lines 9, 13 and 10 (counted from the south) lie.

Drawn against the picture: `render --compare --no-grow` at 4x on the ridge-filtered picture (x 170-340 / y 545-770, x 1630-1790 /
y 545-770). Every drawn leg lies on its picture ridge within 1 px. The 90-degree corners sit on the picture corners. All 12 crossings
(e.g. `x23_c1` at (203.1, 710.6)) sit where the two picture lines cross.

Stage 1-2 field (not drawn, reason checked): peaks counted across x 360-500 vary from 10 to 16. Two lines sit at y 335 and 352 against
port levels 339.1 and 347.1, so the bundle jogs or is not resolved there. Withholding it is fair.

## New findings

### N1 (medium) Test-structure leads still withheld though visible (earlier F5)

Locator: netlist `test_leads` (`netlist_gen.py` about line 630). Its withheld reason: "the band they land on is not aluminium and has no
stated layer, so it is not drawn, and the horizontal runs of the western leads lie under the authors' red dashed box; the disc leads were
not traced". The ruling on the first fix pass had these leads drawn.

Measurement:
- 4x grey crop x 1380-1600, y 500-620. Pads 1403.5, 1440.6, 1477.8 and 1514.9 px (row y 518) each drop a bright lead from the pad's
  south edge (y about 532) to y 567-577. The lead turns west for 6-30 px, then drops onto the top edge of the dark band (y 579.5).
- 4x crop x 770-1010, y 495-600. The vertical drops at x about 778, 827, 877, 926 and 975 px are clean from y 540 to 580. Only their
  horizontal run at y 535-540 lies under the red dashes, and it is visible between them (x 835-855, 900-925).
- 5x crop x 340-460, y 380-480. The L-shaped leads from the test pads onto the discs at (376.0, 459.5) and (428.2, 459.0) are bright,
  about 3-4 px wide, and fully separated.

A lead can end on the band edge without the band being drawn, just as the fans end where they are drawn. "Not traced" is not a reason.
Owner rule: a feature a human sees on the picture is drawn.

Fix:
- Draw each 17-pad-row lead as a measured M2 polyline (pad edge -> drop -> west run -> drop to y 579.5), width as measured (3 px FWHM,
  about 16 um with blur).
- Western leads: draw the vertical drops and the visible parts of the run. Withhold only the run pieces under the dashes, one entry
  with a px box.
- Trace and draw the disc leads on all 16 discs on 5-8x crops.
- Give each lead and its pad one net label, or extend the test-pad floating allow boxes to cover the leads with the reason.
- Update the `test_leads` reason (only the hidden run pieces), params.md "Withheld" and the chip.yaml attribution ("some test-structure
  leads"). Rerun `run ... all`.

### N2 (low) Drawn stage-link pieces are not checked against the link map

Probe on GDS copies: names of `g23_s01` and `g23_s08` swapped, and `g23_s01` moved 20 um (3.7 px) east, off its picture line. Both pass
wg / optical / ports / conn 0 and all four build guards. Deleting `g23_s01` is caught (conn 1). Cause: all 432 piece and element ends abut
withheld ends, which `conn` does not check, and `core_guard` counts pieces only. The 12 drawn crossings and the bend levels, the evidence
for the reversed numbering, rest on the build alone (skill: what the shared checks do not see gets a chip guard with a negative test).
Fix: add a guard to `guards.py`. For each named `g<link>_s..` instance, compare its corner and end points with `plan.links` (src / dst
through `LINKS`) within 0.5 px (2.7 um), and check that the piece set of each guide is ordered along it. Add negtests: swap the names of
`g23_s01` / `g23_s08`, and move `g23_s01` by 20 um.

### N3 (low) Link-guide corners are circular arcs with an assumed radius

Locator: `blocks/plan.py` `_arc_poly` (90-degree circular arcs); `placement.yaml bend_radius_um: 20.0 # [assumed ... rounded over 3-4 px
(16-22 um)]`. The skill draws route corners as Euler bends (p 0.5, minimum radius the bend floor) unless a bend shape is measured on the
source. A 3-4 px rounding is a rough reading, not a circle fit, and the tag says assumed. Fix: either Euler corners with a 20 um minimum
radius (the overlay tolerance is 1 px, so it still fits), or a circle fit of three corners per field on 8x ridge crops, tagged
`[measured]`.

### N4 (low) px boxes of the unresolved middle entries cover the stubs, not the withheld guides

Locator: `netlist_gen.py` `multi(f"h{key}_m", ...)` uses `pbox(stub_px)`. Published boxes:

| Entry | Box in the text | Where the withheld guides and crossings lie |
|---|---|---|
| `h23_m` (6 crossings) | x 261-336, y 556-575 | x about 261-340, y 572-672 (bends at levels 600-669) |
| `h56_m` (6 crossings) | x 1616-1691, y 557-575 | x about 1616-1691, y 572-675 |
| `h67_m` (28 crossings) | x 1433-1445, y 277-434 | from x 1442 to row G, about x 1442-1790, y 277-450 |
| `h34_m` (4 crossings) | x 485-503, y 597-755 | on under the bottom fans to column D, about x 485-900 |

Fix: compute the box from the stub ends and the other stage's ports (`el_px(s + 1, False)` / `el_px(s, True)`), as `h<link>_a` / `_b` already do.

### N5 (low) Two more stage 2-3 lines are resolved to their bends

Positions 9 and 11 (row A lines at x 264.2 and 283.9 px) are drawn as stubs to y 572. Their vertical ridges end at y 664-668 and 656-660
px. The horizontal ridges at levels 669.0 and 662.4 px start at x 265 and 286-289 px. Those are the map levels 9 and 10. Neither guide
crosses another drawn or withheld line on that path. Lines 10 and 12-16 are blurred, as stated. Fix: draw lines 9 and 11 whole (leg,
bend, leg) and keep the rest as stubs. Or state in the `stubs` reason why the 8 px blocks rule out these two.

### N6 (low) Pad names carry row codes

Manifest names "Pad t1_01" ... "Pad r2_13" (`netlist_gen.py`, `"name": f"Pad {pd['id'][4:]}"`) show the internal row codes t1 / b2 / l1
in gdsjam. The block names are already plain ("Right edge, outer column"). Fix: "Pad 1, top edge, outer row". The short label can keep
the code.

## Not findings (checked)

- Fan columns B and F (not viewed by the builder) match the picture at 3x. The 8x crop of the south-west corner of fan F is below the
  picture's resolution and shows no contradiction.
- The 12 crossings are drawn with both guides stopping 5.4 um short of the centre, and the crossed MMIs are withheld with px boxes. That
  is right: the size is not stated.
- The netlist still carries 88 crossings (28 / 12 / 4 / 4 / 12 / 28; the LVS stated count is ok). The drawn crossings are 6 + 6, and
  the rest sit in the `h_m` / aggregate entries.
- The published names carry 20261218. If the files are staged on 2026-12-19, `publish stage --date` needs names with that date.
- gdsjam was not run, and Hugging Face was not checked (nothing is published yet).
