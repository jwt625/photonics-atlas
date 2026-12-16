---
title: "Final audit: doerr2015-si-dqpsk-rx (fidelity and structure, after fix pass 1)"
date: 2026-12-15
mode: fresh-context, read-only
---

# Final audit: doerr2015-si-dqpsk-rx

Fresh context, read only, on the build of 2026-12-15 23:48 (`layout.gds` sha256 3cc67e64...). Everything that writes ran in a
scratch copy; the 142 files of the chip and web folders hash the same before and after.

## Verdict

**Accept.** 0 high, 1 medium, 5 low. The layout, the nets, the published manifest and the texts are right. N1 is a missing guard,
not a wrong output: the drawing netlist agrees with the netlist today, but nothing would stop it from drifting. Fix N1 before the
commit; it changes no output and needs no further audit. The low findings are text or readability.

## First-round findings

| Id | State | Own evidence |
|---|---|---|
| F1 capacitors and bias | closed | Second metal: one plate per half, x 593.1-1927.4, y 72.1-182.3 px, one polygon with pads 2, 4, 5, 7. First metal: two plates, x 590.3-1245.5 and 1261.5-1930.8, slot 28 um. Dark lines on the picture at x 1245.4 and 1261.4 |
| F2 hidden short | closed | Nets re-extracted from the polygons with own code, all metal layers as conductors (second metal, first metal, lowest plate): 27 nets = 25 named + 2 lowest plates, no net with two names. No via lies on a ground pad or on the lowest plate |
| F3 second text line | closed | "CDQ1" and "BB" drawn over the glyphs, same flip as "BELL LABS", tagged as an estimate |
| F4 free spectral range | closed | Path difference 7419.7 um, group index 3.776; stated as an open disagreement in `chip.yaml`, `scale.yaml` and `params.md` |
| F5 frames of the thermo-optic pads | closed | All 16 have the lower-metal frame and a via; pads 3 and 6 have none |
| F6 scale argument | closed | The two stated lengths lead; the pad pitch is a consistency check |
| F7 half-pixel offset | closed in x, see N3 for y | Pad centres, picture minus drawn, in x: -0.34, 0.01, -0.18, 0.02 px for the four rows |
| F8 sizes | closed except one lead | Plate and common lines redrawn, pad range stated. Western arm lead still 1.4 px (2.5 um) off at x 760 px; it was optional |
| F9 smudge | closed | In the withheld table |
| F10 names, citation | closed | Plain net names, coupler wording, "chip ECOC 2010" in the short citation |
| S1 cut core | closed | 3 core pieces, no gap up to 10 nm. With the 2 nm seam overlap set to 0 the build stops and lists the eight gaps (7 pieces) |
| S2 diode polarity | closed | See the trace below |
| S3 lowest plate unchecked | closed by the new reading | Now a conductor and an island of its own in both halves, two reasoned floating entries, each used once |
| S4 schematic views | closed except the root view (N2) and pad names (N4) | Wire-against-box and wire-on-wire test of all 9 views: one hit, in the root view |
| S5 bend exceptions | closed | The sharp corner is its own cell. Next corner drawn at 10 um: the build stops ("min radius 10.00 um under 39.80") |
| S6 germanium limit | closed | The reason text states what the limit does not find |
| S7 wording | closed | No reference to another project |
| S8 format | not changed | Repository practice; `ruff check` passes |

## Nets of the 32 pads, from the polygons

| Pads (each half) | Net | Metal under the pad |
|---|---|---|
| 1 | bias_west | first metal, same net |
| 2, 4, 5, 7 | ground (one piece with the upper plate) | first metal of the bias plates and the lowest plate, both isolated |
| 3 | signal_outer | none |
| 6 | signal_inner | none |
| 8 | bias_east | first metal, same net |
| Thermo-optic 1-7 | west arm, crossing arm, controller 1, delay, controller 2, 3, 4 | own frame |
| Thermo-optic 8 | heater return, one net for both halves | own frame |

All 14 heaters have one end on their own pad and the other on the return. Pads 2, 4, 5, 7 as ground and pads 1, 8 as bias are
inferred roles and are tagged so.

## Photodiode pairs

| Pair (both halves) | Path on the polygons |
|---|---|
| Outer, pad 3 | bias_west - germanium of diode 1 / silicon - signal_outer - germanium of diode 2 / silicon - bias_east |
| Inner, pad 6 | bias_west - germanium of diode 3 / silicon - signal_inner - germanium of diode 4 / silicon - bias_east |

Same junction direction along all four paths, so each pair is in series. Hybrid outputs, outer to inner side of the chip, feed
diodes 1, 3, 4, 2: outputs 1 and 4 the outer pair, 2 and 3 the inner pair.
The silicon contact on one side only (diodes 2 and 4) agrees with the picture as far as it goes: the signal strip ends north of the
diode, the bias line arrives from the east on the diode axis, and the dark block covers the whole contact area. The picture does
not show the split inside the block; `params.md` says so.

## Reruns

| Item | Result |
|---|---|
| Two builds | both byte-identical to the file on disk |
| `netlist.yaml`, `netlist_schematic.yaml`, manifest, layer file, preview | regenerated, byte-identical |
| Checks | 9 classes, 0 findings, with the new cut-core test; harness self-test 143 cases pass |
| LVS, strict | 141 exact, 1 withheld, 0 findings; nets 25 / 25; all 8 stated counts equal |
| Chip negative tests | 17 of 17, and 3 of 3 of the build guard |
| Own negative tests | 1 nm cut in the bus, second metal from pad 1 to pad 2, bias line of diode 3 onto its signal, diode 1 with the other contact plan, extra piece of lowest plate: all caught by the expected class. Neck of pad 1 cut: not seen by `metal`, caught by `nets` (4) |
| `chip.yaml` | 57 cells, 142 components, 148 connections: equal to GDS and manifest; citation and CC BY as printed; 15 chips valid |
| Hygiene | no local paths, decision ids, names, emoji or non-ASCII in the source files |

## Figures after the 0.5 px offset

New crops of the full die, grating, both ends of the delay lines, the lower photodiode bank and the text were made from the GDS on disk.

| Region | Picture against drawn |
|---|---|
| Grating | arms cross at (330.0, 585.0) against (329.95, 585.1) |
| Delay, west end | vertical x 1398.8 against 1399.0; rows y 485.5 and 543 against 485.1 and 542.4 |
| Delay, east end | bus x 2463.7 against 2463.0; row y 408.7 against 408.4 |
| Full die | no guide, lead or pad off its feature at this scale |
| Lower half | all shapes present; metal of the photodiode bank 1.5-2 px higher on the picture (N3) |

## Drawing netlist

`netlist_schematic.yaml` has the same 142 components and the same 94 connected pairs, leads and sources as `netlist.yaml`. It differs
in order, direction, 24 box symbols, 30 electrical wires written as `optical`, and their port names left out.
What a user sees is right: the manifest takes its connections from `netlist.yaml` and carries no wire kind, and the wire colour comes
from the lead. Guides are teal, metal leads are orange, wires without a lead part are grey. No electrical wire is drawn as a waveguide.

## New findings

| Id | Severity | Finding | Fix |
|---|---|---|---|
| N1 | medium | The drawing netlist can drift from the netlist without any error. Scratch tests: a deleted connection or component fails the strict LVS, but diodes 1 and 2 swapped in all wires, or a heater lead moved from pad 3 to pad 1, pass build, checks and LVS, and the wrong schematic goes into the manifest | In `netlist_gen.py` let `write_display` return its text from a function `display_text()`; in `build.py` raise when `netlist_schematic.yaml` differs from `display_text()` of the `netlist.yaml` on disk. Add a negative test with the swapped diodes |
| N2 | low | Root view: the wire bundle "x11" from "Heater wiring" to "Pol. control" runs along the top edge of the "Coupler" box (0.4 units inside it), so it looks connected to it | No order or side hint removes it (about 800 combinations tried). Put it on the harness list: keep wires at least 4 units from box edges |
| N3 | low | `params.md` understates the vertical offset. Lower photodiode bank: pads 1.6 px (2.8 um), outer plate edge 1.5 px higher on the picture than drawn. The text says mirrored offsets are below 0.7 px and the metal lies about 0.7 px higher | Text: "up to 2 px (3.5 um) in the lower photodiode bank, because one mirror axis is used". No redraw |
| N4 | low | Heater wiring view: wires strike the names of 7 of 16 pads (L1, L2, L4, L6, L7, U2, U4). The clean-up filter is called "PCF", which reads as photonic crystal fiber | Draw these pads as boxes with the name inside, as in the photodiode views; short name "Clean-up" |
| N5 | low | Diodes 2 and 4: the first-metal signal tab crosses 140 um2 of the silicon body that the bias contacts on the other side. No contact layer tells a crossing from a contact | One sentence in the "Photodiode contacts" row: the tab passes over the silicon, contact only on the germanium |
| N6 | low | `checks.yaml` gives 4.5 um as the smallest intended metal gap; it is 4.0 um, equal to the limit, at diodes 2 and 4 (bias bar to signal finger) | Correct the comment |

## Not checked

The look in gdsjam itself (the manifest drawing and the harness rendering were used). Assumed values (guide width, lattice, vias)
cannot be verified on the picture.
