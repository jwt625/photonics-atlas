---
title: "Fidelity audit: rizzo2023-kerr-dwdm-tx"
date: 2026-12-15
mode: fresh-context, read-only (skill step j, fidelity lens)
---

# Fidelity audit: rizzo2023-kerr-dwdm-tx (2026-12-15)

Chip `pic_layouts/chips/rizzo2023-kerr-dwdm-tx/`. Source: A. Rizzo et al., Nature Photonics 17, 781-790 (2023), text p.4-6 and
Methods p.11-12, Fig. 3a, 3c, 3d (p.5). Audited: the built `outputs/layout.gds`, `netlist.yaml`, `config/`, `params.md`,
`chip.yaml`. Nothing rebuilt or edited.

Frame: px of `references/fig3d_die.png` (1524 x 420), continuous (pixel centre = index + 0.5), 2.718 um/px. "Index" marks values
in the convention of `config/placement.yaml` (0.5 lower). Close-up px are native px of the `references/fig3d_*_inset.png` files.

Method: the metal and guide outlines of the GDS were drawn over 5-12x enhanced crops of the die; each close-up was stacked with the
GDS at the close-up's scale; pad, window and splitter positions were measured from intensity profiles.

## Verdict

Pass after F1-F4. No high finding. The optical topology, the orientation of all six (de)interleaver cells, the modulator
electrodes and all 86 d.c. traces are right. The open items are 2-5 um placement errors at the west ends of banks B and C, about 45
missing large fill squares, an unrecorded mismatch between a stated count and the die, and one assumed value that the close-up resolves.

| Id | Severity | Finding |
|---|---|---|
| F1 | medium | Bus-end splitters B and C and the guide hooks beside them sit 2-5 um too high; the bank-B hook runs under fill squares the picture shows, and six measured squares were deleted to make room |
| F2 | medium | About 45 large fill squares next to the d.c. and RF pads are missing |
| F3 | medium | The stated 96 d.c. wirebonds are not in the netlist's stated counts, and Fig. 3c, which shows 88 bonded pads, was not used |
| F4 | medium | Modulator: the bus bulge under the disk is 0.34 um too shallow; the gap of 0.2 um is assumed although the close-up resolves the bus |
| F5 | low | The picture has a keystone of up to 2 px along the bottom edge that is not recorded; single row values hide it |
| F6 | low | Lower metal of three traces is called "not resolved"; the picture proves two levels |
| F7 | low | Fine fill: one row missing at the modulator, extra rows at the three-port splitter and the phase shifter, a strip too many below bus B |
| F8 | low | Phase-shifter leads drawn straight; the close-up shows a sideways step in both |
| F9 | low | chip.yaml says every d.c. trace is followed but omits modulator C3 and the 88 / 96 pads |
| F10 | low | Shorthand in names shown to users ("modA2 ht1", "L1 ring 1") |

## Findings

### F1 (medium) West ends of banks B and C

| Item | Drawn (index) | Measured (index) | Error |
|---|---|---|---|
| Splitter body, bank A | y 95.37 | 95.31 | 0.1 px |
| Splitter body, bank B | 210.57 | 211.76 (bright rows 211 and 212) | 1.2 px, 3.2 um too high |
| Splitter body, bank C | 251.73 | 252.4 (bright rows 252 and 253) | 0.7 px, 1.8 um too high |
| Splitter body, bank D | 368.81 | 368.88 | 0.1 px |

Hooks west of the splitters (the two outputs of each bus-end splitter), window edges on the columns x 110-130 (A 128-142, D 93-124).
Guide positions assume the plain 5.6 um margin of the chip's own fill rule:

| Bank | Dark window (continuous y) | Guides from the window (index) | Drawn (index) |
|---|---|---|---|
| A | 91.7-100.0 | 93.4, 97.4 | 93.3, 98.0 |
| B | 208.5-216.6 | 210.2, 214.0 | 208.3, 213.0 |
| C | top edge under a trace, bottom 257.0 | not fixed, 254.4 | 249.2, 254.2 |
| D | 365.8-373.4 | 367.5, 370.8 | 366.3, 371.3 |

The upper bank-B guide therefore lies on the lower edge of the row of fill squares at y 206.8 (index), x 116-131. Those squares are plain on
the picture and are in `fill.yaml` (17334 entries), but the build drops six squares as too close to a guide (17328 drawn). Four of
them are this row. The drop hides the placement error.

The bus rows shift the same way by less: bus-B window centre 211.0-211.4 against 210.34 drawn (continuous), bus C 251.4-251.9 against
250.75.

Fix: `loops.tap_split` B y 211.75 and C y 252.4; `loops.inner.B.y0` 210.2, `outer.B.y0` 214.0; `inner.D.y0` 367.5, `outer.D.y0` 370.8;
`inner.C.y0` about 250.5 `[estimate: window edge under the trace]`; `outer.A.y0` 97.4. Make the build report every measured square it
drops, with its position; after the fix none should be dropped in this row.

### F2 (medium) Large fill squares missing next to pads

Every one of the 17328 drawn squares is on the picture (lowest local contrast 47 grey levels; none false, including the 3616 that touch
metal). The reverse check finds these visible squares without a drawn one:

| Location (continuous px) | Count |
|---|---|
| Row y 405.5 under the bottom pads, x 1064, 1142, 1209, 1243, 1257 and x 1282-1445 | about 29 |
| Row y 325.5 above the RF pads of bank D, x 208-286 | about 10 |
| Column x 1238 between bottom pads 33 and 34, y 382-401 | 5 |
| (1228, 24), (208, 388), (208, 393) | 3 |

Cause: `fill_scan.py` skips every maximum within `HALF_PAD_PX` = 13.2 px of a pad centre. The pad edge is at 11.0 px and a square beside it
can have its centre at 12.5 px. The bottom row at the right is worst because the pads sit up to 1.4 px higher on the picture than
`bot_y` (F5).
Fix: mask with the measured pad edges (half size 11.1 px plus 1.0 px) about the local pad centre, then rerun the scan. Pad dots are
removed by the pad area itself, so no wider margin is needed.

### F3 (medium) 96 stated wirebonds, 88 pads

Recount on Fig. 3d: 40 top, 9 left, 39 bottom = 88. None on the right edge.

Fig. 3c (p.5) shows the same die packaged, with all four die edges in view. Counted there:

| Side | Bond balls on the die | PCB ends |
|---|---|---|
| Top | 40 (pitch 7.13 px over x 151-429) | 20 tracks + 10 + 10 via pads = 40 |
| Left | 9 | 4 tracks + 5 via pads = 9 |
| Bottom | 39 (x 151-421) | 19 tracks + 10 + 10 via pads = 39 |

So the package has 88 bonded positions as well; no pad is hidden outside the Fig. 3d crop. The paper has no further definition:
p.4 gives "96 and 50 direct current (d.c.) wirebonds around the periphery at 100-um pitch for heater control", and p.11-12 says all
periphery pads were bonded. The only other 96 is the 96-channel source measurement unit (p.12). That the 96 of p.4 comes from it is a
guess, not evidence. The die needs 32 x 2 + 12 x 2 = 88 heater ends, which equals the pad count.

Fix: add the d.c. wirebonds to `stated_counts` with the paper's 96 and the measured 88 and the mismatch stated (or the harness's way to
record a contradicted count); cite Fig. 3c in `params.md` as the second count; say it in one sentence in `chip.yaml`.
The open point "the remaining 8 of 96 have no pad on this picture" becomes "on either picture".

### F4 (medium) Bus bulge at the microdisk

Modulator close-up, lower dark edge of the bus line by column: y 183-183.5 px at x 100-114 and 210-240, 185.5 at x 126, 190 at x 132, 197.5 at
x 156-162. The bus centre moves from y 180 to 194.3 px, 14.3 px = 1.44 um. Drawn: 180.0 to 190.9 px, 1.10 um. The bulge is also wider
than drawn: 6-7 px of shift at 3.4 um from the disk axis, about 3 px drawn.

With the disk edge at 40-41 px (4.0-4.1 um) from the centre, the measured bus centre gives a gap of 0.4-0.5 um. `cells.yaml` states "bulges
to y 191-192 px ... fixes the gap to about 0.1-0.3 um". That reads the dark line between disk and bus (minimum at 191.5) as the bus.
A disk that reaches 4.3 um under the bar would give 0.2 um; the bar hides the disk edge there, so the gap stays an estimate.

Fix: bus centre 4.76 um below the disk centre at the axis `[measured]`, bulge half length about 6 um, gap 0.2-0.5 um `[estimate]`; correct the
note in `cells.yaml` and the two modulator rows in `params.md`.

### F5 (low) Keystone of the picture

Pad rows are straight on a die. On the picture the bottom d.c. row runs from y 393.5 at the left to 391.5 at the right (slope
-1.6 px per 1000 px); the top row is level within 0.4 px; RF rows B, C and D slope by -0.9 to -1.0 px per 1000. Left pad pitch 36.98 px
(2.704 um/px) against edge-coupler pitch at the right 46.5-46.6 px (2.724-2.730 um/px) is the same effect: it is not scatter
between scale lines. Drawing straight rows is right; but fill, traces and couplers are taken at local picture positions, so they
miss the straight rows by up to 1.4 px (3.8 um) at the bottom right. Coupler 8 is drawn at y 370.4, its window is at 369.1-369.4.
Fix: state the keystone in `scale.yaml` and `params.md`, or correct the y positions with a linear term in x before building.

### F6 (low) Level of the three crossing traces

`placement.yaml` and `params.md` say the crossings are measured and the level is not resolved. The picture gives more:
- At x 1080-1140, y 369-377 the ring traces of the lower stage-2 cell (rows 370.9 and 374.6, index) and the traces of the upper cell (369.8, 372.7,
  376.1) overlap in parallel and fill to one solid orange block. The block narrows at x 1104 and again at x 1140, where the two ring traces
  turn down to bottom pads 30 and 31. Two nets that overlap side by side must be on two levels.
- The row y 363.4 of the third trace is darker than the lines it crosses, and the line at x 1067 stays bright over it.

Fix: two levels `[measured: parallel overlap x 1080-1140]`; which is the lower one `[estimate: the darker rows]`.

### F7 (low) Fine fill at the close-ups

| Place | Picture | Drawn |
|---|---|---|
| Modulator close-up, row y 81-97 px | two full squares at x 5 and 36 | none; the grid is about 1.5 px low, the squares touch the lead (top edge y 99) and are dropped. Raise the grid anchor by 0.15 um |
| Three-port close-up, lower side | orange squares only from x 255 px on; broken bars and smallest squares west of it | full row from x 20 to 318 |
| Phase-shifter close-up, lower left and right | first row at y 107 px | extra row at y 92, 3.6 um too close |
| Below bus B, x 206-760, y 212-215 | dark window | fine fill drawn; follows from F1 |
| Upper row of the L1 patch, crossings, four-port splitter, strips inside the (de)interleaver cells | as drawn | within one row |

### F8 (low) Phase-shifter leads

On the phase-shifter close-up both leads step sideways by 3-4 px (0.8-0.9 um) toward the west at y 95-105, where a wider piece overlaps the
finger. The interleaver close-up shows the same step on the delay-arm leads. Drawn straight. Fix: offset the 2.5 um lead by -0.85 um from
the finger axis with a short overlap, in the cell frame.

### F9 (low) chip.yaml

"every d.c. trace followed pad to heater" is true for the 86 drawn. Add: "modulator 3 of the third bank has no heater trace on the pictured
die; one bottom pad has no metal; the paper states 96 wirebonds, both pictures show 88 pads".

### F10 (low) Names

Trace components are named "d.c. trace, modA2 ht1", "d.c. trace, L1 ring 1", with the short label "t". Write "d.c. trace, modulator A2,
heater end 1" and "d.c. trace, de-interleaver stage 1, ring heater, west lead". Net names may stay.

## Optical topology

Coupler roles: the paper's wording is "a single fibre in and a single fibre out" plus "six ancillary optical input/output (I/O) ports"
(p.4): 1 + 1 + 6 = 8. In the builder's summary "7 in, 3 out" are coupler numbers, not counts. Netlist and labels have it right.

| Coupler (from the top) | Role | Followed on the picture |
|---|---|---|
| 1 | bank D bus tap | outermost line under the top pad row, down at x 1183 |
| 2 | bank C bus tap | through crossing 1, down at x 1313 |
| 3 | modulated output | from the last interleaver stage |
| 4 | tap before the last interleaver stage | from the lower arm, down at x 1163 |
| 5 | bank B bus tap | through crossing 2 |
| 6 | bank A bus tap | innermost loop, down at x 816 |
| 7 | comb input | to the three-port splitter of de-interleaver stage 1 |
| 8 | 10 % tap of stage 1 | from the lower arm, down at x 1078 |

All six ancillary ports are outputs. The lower group is the de-interleaver: the bus taps the paper puts "at the end of each bus" are at the west
ends, so light enters from the east, where the lower group feeds the buses; both 10 % taps branch off in that light direction.

Guides counted where the bundles spread:

| Cut | Picture | Drawn |
|---|---|---|
| Top bundle, y 56-80, x 830 | 4 windows (57, 64, 71, 78), plus 42, 50, 34 and 27 seen between traces and pads | 8 |
| Columns x 808-910, y 100 | 809, 816, 823, 849, 864, 872, 908 | 7, same |
| Left side, y 180-195 | 3 windows right of the traces (93, 100, 107) | 3, same |
| Left side, y 260-300 | 2 (71, 78) | 2, same |
| Columns x 795-817, y 240-270 | 3 (801, 809, 816), bus C joins at 795 | same |

Two crossings, two 10 % taps and four bus-end splitters on the picture and in the GDS. The silicon merges to 41 pieces = one main network + 2 tap
lines + 6 rings + 32 disks.

## Cells against their close-ups

| Cell | Result |
|---|---|
| (De)interleaver | Upper path open (delay arm with heater); lower loop closed = the ring, coupled to the second arm at x 496-585 px, its west hook partly under metal. Four-port splitter west, three-port splitter east. All runs, hooks and bodies within 2 close-up px (0.9 um). On the die L1, L2 upper and L2 lower are upright and U1, U2 upper and U2 lower mirrored top to bottom: the three large squares and the wide fill strip lie on the delay-arm side in all six. The mirrored copies match Fig. 3a (ring on the top arm, heater on the bottom arm), which supports reading the paper's "bottom arm" as the delay arm |
| Microdisk modulator | A disk: crescents of one filled shape, ring contact and centre contact inside. Radius 4.0-4.1 um (drawn 3.98). A radius of 4 um also fits the stated free spectral range of 25.6 nm. Two RF fingers, broken ring contact, bar, riser, via dot, both heater lines and d.c. leads as on the close-up. Left finger to the ring contact, right finger to the centre; which is signal or ground is not stated and the netlist says so. Banks A and C are rotated by 180 deg, not mirrored: their d.c. leads leave to the east. Right |
| Phase shifter | Ten fingers alternating, upper bar continuous, lower bar in six segments, 20 um tapers: right; see F8 |
| Four-port and three-port splitters, crossing | Within 1 close-up px |

## Electrical regions

| Region | State |
|---|---|
| 88 d.c. pads (40 top, 9 left, 39 bottom) | drawn; centres within 0.2 px, except the keystone of the bottom row (F5) |
| 64 RF pads with triangular leads | drawn; within 0.3 px |
| Bank A traces (16) | drawn, all followed pad to device |
| Bank B traces (16), left column bundle and ten lines between banks B and C | drawn, all followed |
| Bank C traces (14) | drawn, all followed |
| Modulator C3 d.c. traces | none on the picture: one bright spot at (387.5, 252.5), nothing beyond it; withheld, right |
| Bank D traces (16) | drawn, all followed |
| Interleaver traces, upper group (12) | drawn, all followed; nested order of both leads right |
| De-interleaver traces, lower group (12, three on the lower metal) | drawn, all followed; pads 28-39 to devices as drawn |
| Pad 27, bottom row | no metal leaves it on the picture; left free, right |
| Strap between top pads 28 and 29 | x 1042-1056, y 14-26.5; drawn the same. No trace from pad 28. Both pads are one net |
| Dots along the wide traces | withheld with a reason; right |
| Right edge | no pads on either picture |

304 trace segments were checked against the local intensity peak within +-1.5 px: median offset 0.0 px, rms 0.45 px, no interrupted segment. Four
segments reach the +-1.5 px limit, all in bundles where fill squares sit between the lines; the outline overlay shows them on their lines.

## Confirmed

- Scale: top row 36.790 px and bottom row 36.791 px per 100 um give 2.718 um/px. Couplers 46.5-46.6 px per 127 um give 2.724-2.730. The stated range should end at 2.730.
- Die: the field of 4131 x 1142 um agrees with the 4.15 mm x 1.1 mm of p.4 within the rounding of the second figure.
- Printed close-up bars against the die scale: modulator 1.15, phase shifter 0.91, four-port about 0.82, three-port about 0.63 (the last two read
  from the page image). The statement "0.63-1.14x" holds. The fine-fill pitch is the right anchor.
- Fill squares over traces: the picture shows them on top of the metal (close-up at the right-hand trace and die-wide); the
  layout does the same. Where the picture shows a clean trace no square is drawn.
- Logo text: the two lines at y 239-244 and 246-249 are on the die; the crown is withheld with a reason; the trademark sentence is plain and adequate.
- Nothing is drawn that the sources exclude. The assumed parts (gap, heater course, tap couplers, coupler tapers, vias, strap under the comb)
  are tagged.
- Visible and not listed: two or three dark specks (1403, 8), (1243, 97), (1258, 360), read as dust. One line in `params.md` is enough.
