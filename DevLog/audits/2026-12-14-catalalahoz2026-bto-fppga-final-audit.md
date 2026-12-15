---
title: "Final audit: catalalahoz2026-bto-fppga (after the fix pass)"
date: 2026-12-14
mode: read-only, fresh context, both lenses (skill pic-layout-reconstruct steps f-j)
---

# Final audit: catalalahoz2026-bto-fppga

Chip `pic_layouts/chips/catalalahoz2026-bto-fppga/` (Catala-Lahoz et al., Nature Photonics 2026), after the fix pass on the
fidelity findings F1-F9 and the structure findings S1-S7 of 2026-12-14. All builds, broken copies, scripts and renders are
in the session scratch folder `audit_cat_final/` (not committed), run on a scratch copy of the chip and the harness. The
121 files of the chip and web folders were hashed before and after: identical.

Frames: "px" = deskewed Fig. 1(e), 3.77 um/px. "(d) px" = Fig. 1(d), 1.203 um/px.

## Verdict

**Accept.** No high or medium finding is open. Of 16 first-round findings 13 are fixed, 2 are partly fixed (S3, S7) and 1 is
unchanged (F9). What is left is low. One condition at publication: the files carry the date 2026-12-15 (N1).

## First-round findings

| Id | State | Measured now |
|---|---|---|
| F1 column 5 leads | fixed | 16 vertical runs of cells 25-32: offset picture minus drawn -0.35 to +0.45 px, 12 of 16 within 0.1 px (before: 1.0-2.0 px). Overlay at 14x agrees |
| F1, all other bundles | pass | All 122 measured vertical runs of the 116 leads: median 0.0 px, largest 0.8 px (cell 52 upper arm, x 2616, where the lead merges with a dark guide outline). Level runs: the upper leads cross the gold strips at 9.6-9.8 px from the cell centre line (drawn 9.85), the lower ones at 9.2 px (drawn 9.05). Away from the strips an outline at 7.2 px hides the lower leads, so those profiles do not count |
| F2 top left pad | fixed | Fig. 1(c), turned 180 deg: this pad's lead comes down at about x 262 px, the drawn lower-arm lead of cell 0. Pad and lead carry one net; the joint is listed as withheld. 26 pads drawn, 90 withheld; `params.md`, `chip.yaml` and the check exception follow |
| F3 transition in the window | fixed | See "Broad guide section" |
| F4 window height | fixed | 58 windows of 718 x 55 um; Fig. 1(d) reads 46 (d) px = 55 um |
| F5 fill | fixed | The three false squares at x 1467.5 px are gone. Added: one square (695, 141.6), four strip patches near y 124.5, nine partly hidden patches. The hidden (731, 42) is listed. 1275 squares, 24 strip patches, 9 partial: equal to the GDS |
| F6 ranges | fixed | Coupler 4-8 um. Lead: argument in `params.md` reproduced, see below |
| F7 notches | fixed | Listed under "Not drawn" with their (d) px positions |
| F8 pad levels | fixed | Tagged [assumed] with the reason |
| F9 dates | not changed | Still 2026-12-15 in `chip.yaml`, `lvs.yaml` and three file names (N1) |
| S1 wires through boxes | fixed | 101 views: 0 wire segments through an unrelated block or device symbol. Remaining track sharing: N3 |
| S2 guard for edge leads | fixed | The build stops when one lead is left out: "1 of 116 drive nets not led out: u25/n". The checks and strict LVS still pass a GDS without that lead (known harness gap H1) |
| S3 cut lines | partly | Cuts now lie under gold strips where one passes: about 73 % of the seam length of the visible band outline. About 0.7 mm in 19 seams stays visible, for example in the corridor at x 9654 um. Cosmetic |
| S4 check limits | fixed | Bend minimum 12.0 um with a 10.5 um exception on four link cells (each used); electrode gap limit 2.5 um. A 0.5 um electrode shift is now caught |
| S5 squares under leads | fixed | 174 stated, 174 in the GDS |
| S6 pad cells | fixed | One full pad cell and two cut ones |
| S7 format and dates | partly | `ruff format --check` clean (13 files); dates as F9 |

Lead width: on nine straight lead pieces of Fig. 1(d) the dark band is 11.0-12.3 um over all and its two dark edges are
7.2-8.4 um apart. `params.md` states 12.1 (10.9-12.5) and 7.2-8.4. The cell average over the gold strips of Fig. 1(e) gives
about 2.35 px = 8.9 um at half level. Nine um with the range 7-12 um is sound.

Nothing else moved: against the GDS of the first audit the cores, electrodes, contacts, strips, pads, pad openings, edge
lines and die box have XOR 0. Only leads, windows, fill and (by under 15 um2 of smoothing) the two band outlines changed.

## Broad guide section (layer GUIDE_WIDE, 81/0)

| Point | Result |
|---|---|
| Place | 116 pieces, two per window, centred on the arms at +-8.1 um; all inside the window; each holds its 0.5 um core over the full length |
| Length and ends | Drawn 680 um, 19.0 um from each window end. Fig. 1(d): the dark line runs from x 285 to 850 (d) px = 565 px = 680 um, window ends at 268.5 and 867.5, so 19.8 and 21 um. Within the reading error of about 1 px; same on both arms |
| Width | Drawn 2.7 um, tagged [estimate: 2-3.5]. My half-level reading is 2.7 (d) px = 3.2 um before removing the blur. Sound |
| Step at the ends | Abrupt on the picture too: from faint to full dark within about 4 (d) px. The taper in the last 19-20 um is withheld in `params.md` and `chip.yaml` because its widths are not resolved. Correct |
| Own layer or guide layer | Keep the own layer. The rule "one silicon film = one layer" holds for shapes known to be silicon. Here the paper names only a silicon taper into a Si-BTO waveguide (p.11) and measures a 512.6 nm core (p.23); it does not say which film is broad. On the guide layer the drawing would state a 2.7 um silicon core, which nothing supports. The [assumed] tag says so |
| Look in ascending draw order | Rendered both ways in KLayout with the published layer file: the section is a light hatch with a frame, the solid core stays visible inside it, it does not touch an electrode (1.35 um apart). Same colour as the core, so it reads as part of the guide |

## Structure

| Item | Result |
|---|---|
| Two builds | byte-equal to each other and to `outputs/layout.gds`; XOR 0 on 15 layers. Netlist, manifest, report, layer file and preview regenerate byte-equal |
| Checks | 9 classes, all 0; self-test passes (135 cases) |
| Strict LVS | 924 exact, 136 withheld, 0 findings, 0 errors; 122 nets match |
| Negative tests of the chip | 20 of 20 caught |
| Counts from polygons | 58 windows, 58 centre and 116 side electrodes, 116 broad sections, 34 guides across the bottom edge; 116 couplers (LVS) |
| Drive nets | 126 metal islands by my own union. 116 hold exactly one side electrode and no centre electrode: 91 reach the picture edge (69 top, 22 bottom), 25 a pad. The centre electrodes form 7 strip islands (8, 8, 8, 5, 5, 4, and 20 for columns 3-5). Three islands: the top left pad, the test pad, the test line |
| Other | `lyp --check`, `build_pic_layouts.py --check` (13 chips valid), `ruff check`, `ruff format --check`: pass |

Broken variants of this audit (all classes per case):

| Break | Result |
|---|---|
| Names of the two leads of cell 28 swapped | nets 2 |
| Link moved 5 nm | ports 2, conn 2 |
| 1 um cut in a lead to the picture edge, two places | metal 1, nets 1 each |
| Contact added where a lead crosses a ground strip | metal 1 |
| Strap between two neighbour leads of column 5 | metal 1 |
| Names of port guides 5 and 6 swapped | conn 2 |
| Names of unit cells 14 and 15 swapped | conn 16, nets 4 |
| Ground strip 4 deleted | nets 12 |
| Top left pad deleted | metal 1, strict LVS error |
| Side electrodes shifted 0.5 um off | active 41 |
| Lead of cell 25 deleted | not caught (H1); the build guard stops it |
| Side electrodes shifted 100 um along the guide | not caught (H2, known) |
| Broad section moved 20 um, or deleted | not caught (N2) |

## Schematic

All 101 views were compared with the netlist by program. In each view the wires with their multipliers equal the netlist
connections between the same two boxes or the boundary: 0 views differ in count, 0 in end pairs. So the regrouping into
three groups, nine columns, links, leads, ground and tests keeps the netlist. Looked at: 19 pane images (root, three groups,
four column views, links, leads, ground, tests, cells 1 and 8). Main labels meet 9 px in every view. Full names are in
plain words ("Lead, cell 25, upper arm"); the short labels (S1, G-A, 0u) rely on the viewer's hover title for the full name.

## Publish hygiene

`chip.yaml` agrees with the build: 214 cells, 1060 components, 1206 connections (797 plus 409 guides counted twice), scale
3.73-3.82 um/px, 34 couplers and 90 pads withheld, broad section measured with an estimated width, taper left out. The
atlas data file carries the same text. No absolute paths, names, decision ids, agent words, emoji or non-ASCII characters in
the sources, manifest, layer file or GDS strings. Atlas row ids occur only as source tags in `params.md` (allowed).

## New findings

| Id | Severity | Finding | Fix |
|---|---|---|---|
| N1 | low | `chip.yaml`, `lvs.yaml` and the published file names carry 2026-12-15; the build is from 2026-12-14 | Publish on 2026-12-15 with `--date 2026-12-15`, or align every date and file name first |
| N2 | low | No check covers the broad section: moved 20 um or deleted, every class and strict LVS pass. This build is right | Optional: in `build.py`, stop unless each section lies in its window and holds the core over its length |
| N3 | low | Different wires share one track over a stretch in 17 of 101 schematic views. Column 1: the lead and link wires of cell 1 and the link wire of cell 5 run on one vertical; cell 5's link wire and cell 7's lead wire on one level. They can be read as joined | Harness router: keep a track per wire. No change to this chip |
| N4 | low | The source note in `lvs.yaml`, shown with the manifest, lists measured and assumed items but not the broad section or the withheld taper | Add the sentence already in `chip.yaml`, then export again |

Not verified: the look in gdsjam itself (draw order judged in KLayout with the published layer file).
