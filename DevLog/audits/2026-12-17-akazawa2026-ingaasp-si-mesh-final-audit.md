---
title: "Final audit: akazawa2026-ingaasp-si-mesh"
date: 2026-12-17
mode: fresh-context, read-only (skill step j, last pass before publication)
---

# Final audit: akazawa2026-ingaasp-si-mesh (2026-12-17)

Chip `pic_layouts/chips/akazawa2026-ingaasp-si-mesh/`, build of 2026-12-17 00:26. Source: T. Akazawa et al., arXiv:2609.24611v1 (2026).
Everything that writes ran in a scratch copy; the 293 files of the chip, harness and web folders have the same hashes before and after.
"Original" = the embedded image of Fig. 3(a), 7310 x 1767 px. All positions are px on it, x and y from the top left.

## Verdict

**Publish.** No high or medium finding is open. Seven low findings, all wording, locators or a guard tolerance; none changes the GDS.
N3 and N4 touch published text. N3 is inside the manifest, which is never overwritten once uploaded, so
make these text edits before the upload. The scorecard (skill step j2) does not exist yet and is still due before the upload.

## Earlier findings

| Id | Status | Own evidence |
|---|---|---|
| F1 micrograph and comparison copy | fixed | The web JPEG against the original scaled to 4096 x 990 px: mean difference 1.8 of 255, maximum 41, worst 32 px block 3.8 (JPEG noise); against the comparison copy 5.3 and 225. The comparison copy is reproduced byte for byte by `picture.py`. Residuals: next section. The description of the lower right is incomplete, see N1 |
| F2 published text | fixed | Attribution complete; 8 + 24 + 12 = 44 phase shifters |
| F3 circuit drawings cited | fixed | Fig. 4(c) and 1(a) cited; counted again on p.6: 8, 4, 4, 4, 6, 4, 4, 4, 6 phase shifters and 8 + 20 couplers. `stated_counts` 44 and 28 pass |
| F4 port-name locator | partly | Inputs and outputs are right. The same locator also stands on the six edge couplers that have no arrow and no name, see N2 |
| F5 scale lines | fixed | 453.3 px, the Fig. 1(b) line and the 2.0 percent remark are in `scale.yaml` and `params.md` |
| F6 two membrane outlines | fixed | Recorded in `params.md`, wording of the scale bar corrected |
| F7 layer data | fixed | Thicknesses, silicon heights and the withheld entry "Contact layers" are in |
| F8 membrane end | fixed | Drawn outline on Fig. 2(a): taper start, 0.45 um step and all other edges within about 0.2 um |
| F9 outputs view | fixed | Split into "Outputs 1, 2" and "Outputs 3, 4", rows in die order, no shared line, wires reach the circles |
| F10 wording, dates | fixed | Role of the loop tagged `[assumed]`; `chip.yaml`, GDS, manifest and `.lyp` names and `generatedAt` all 2026-12-17 |
| S1 connection count | fixed | 97 cells, 397 components, 436 connections in `chip.yaml`, GDS and manifest |
| S2 wedge seams | fixed | Sum of the raw silicon shapes equals the merged area exactly (no overlap); closing by 5, 10 and 40 nm adds nothing; 125 pieces. Of the 160 steps of the band none is left (8 short edges remain, all in the letters of the circuit name) |
| S3 device layers unguarded | fixed | `guards.py`; own variants: membrane off by 0.1 um, contacts by 0.3 um, taper cut in the narrow cell only: all stop the build. Thin silicon only beyond its 1.1 um rim, see N6 |
| S4 wires through boxes | fixed | `--clashes`: 0 in 42 views, confirmed by eye in all 42 |
| S5 wording | partly | `build.py` fixed; the contact sentence in `layers.yaml` is now garbled, see N5 |
| S6 filter guide, gaps | fixed | `wg_flt_stub` is read by the smooth class (case f caught); a coupler gap 20 nm too wide stops the build |
| S7 netlist against generator | fixed | Regenerated file identical; cases u11, u12 caught |
| S8 remaining escapes | fixed as ruled | Pad areas and spare-pad labels guarded (pad area moved 6 um stops the build). A notched lead stays open by decision |

## Residuals, measured on the original

Own script: all vertical metal edges of the GDS, one sample every 6 px, half-level edge, 14289 samples, every one found. Picture minus layout in px.

| Area | Samples | Before the shift, median | After: median | rms | 95 % | max |
|---|---|---|---|---|---|---|
| All | 14289 | -0.60 | -0.12 | 0.94 | 2.16 | 4.55 |
| y < 780 | 6511 | 0.00 | 0.00 | 0.27 | 0.54 | 1.37 |
| y > 1400 | 2757 | -5.40 | -0.36 | 0.48 | 0.81 | 3.76 |
| Leads x 700-2800, y 1200-1400 | 520 | -4.88 | -0.72 | 0.99 | 1.83 | 2.75 |
| Leads x 4900-6300, y 1300-1400 | 154 | -5.24 | -0.59 | 0.86 | 1.37 | 3.37 |
| Transition x 3400-4300, y 780-1400 | 900 | -5.08 | -1.02 | 1.96 | 3.97 | 4.55 |
| Filters at the left, y > 1200 | 8 | -2.6 | about 0.6 | | | 1.5 |
| Loops at the right, y < 900 (outermost loop) | | within 0.15 | same | | | |
| Loops at the right, y 1520-1550 (outermost loop) | | two images, at 0 and -5.9 | 4.5 and -1.4 | | | |

`params.md` states rms 0.84, 95 % below 2.0 and maximum 4.3 px on 20828 places; mine are slightly higher, also below y 1400 (rms 0.48 against 0.33) and for the leads at x 4900-6300 (median -0.59 against -0.3).
The edge level and the sampling differ; no area contradicts the statement. The filter rows are a weak correlation fit (about 0.45, height offset at the search limit): indicative only.
Apart from single samples, the large residuals sit in the stitching zone of the figure; outside it the layout lies on the picture.

## Regressions

| Item | Result |
|---|---|
| Two builds in the scratch copy | byte-identical to each other and to `outputs/layout.gds`; manifest, report, golden paths, `.lyp`, preview and `netlist.yaml` also identical |
| Checks, 9 classes | 0 each; self-test 143 cases pass |
| LVS strict | 0 findings, 0 errors; 395 exact, 2 withheld; nets 59 = 59 |
| Negative tests | 25 of 25 checks cases and 12 of 12 build guards caught |
| `build_pic_layouts.py --check`, `ruff` | valid, clean |

## New look

**Crops on the original, 1.6x and larger**: both ends of both pad rows, left filters (upper and lower rows), both halves of the right edge, column 1 (y 680-1140), columns 5 and 9
(y 560-1320), lower middle x 2700-3900, y 1160-1420. Guides, couplers, blind ends, electrodes, tabs, leads and pads lie on the picture; nothing is missing or extra.

**Electrical regions.** Metal of the original segmented and compared with the GDS in both directions: no drawn metal without bright metal under it; all bright
areas outside the layout metal are the circuit name, the two marks and specks. 59 islands on both sides, one to one. All are drawn: 2 x 34 pads, 44 gate leads, 9 common lines, 44 gate and 24 common electrodes
with their tabs. Withheld, each with its reason: contact layers on the membrane, dummy fill.

**Phase-shifter cell** on Fig. 2(a), whole end at 1x and electrode corner at 4x: silicon, strips, rim, membrane tip, two-step taper, step under the gate, contact lines and slot agree within about 0.2 um.

**Schematic.** All 42 views rendered with `--pane` and looked at. Light path: input, two filter couplers, upper port of the input interferometer, lower output, columns 2 to 9, outputs. On the
netlist each input reaches O1 to O4, the two free ports of column 9 and the free port of column 5 on its own side, which is what Fig. 4(c) draws. All guide wires are solid (125), all gate leads dashed (44), all common links dashed.

**Text.** No absolute path, internal id, decision number, e-mail, emoji or non-ASCII character in the files to be committed, the manifest, the `.lyp` or the GDS strings.

## New findings

| Id | Severity | Finding |
|---|---|---|
| N1 | low | The lower right of Fig. 3(a) is a double image, not a shifted one |
| N2 | low | Six edge couplers cite arrows and port names that do not exist for them |
| N3 | low | Manifest wording: filter gap left out, "T02" against "T2" |
| N4 | low | `chip.yaml`: one sentence fragment, "line" for "wafer" |
| N5 | low | Garbled sentence in `layers.yaml` |
| N6 | low | Thin silicon 1 um off its place passes every guard |
| N7 | low | Upper outer modules of columns 4 and 8: blind port drawn below instead of above |

**N1.** At x 7090-7130, y 1520-1550 the outermost loop shows twice, at 0.2 to 0.4 px (weight 0.3 to 0.35) and at -5.9 px (0.55); a fit with one image leaves 14 levels (red plus green), with two images 1.
At y 1260-1340 the second image is there too (-6.2 px, weight 0.45 to 0.48); at y 1440 the two-image fit is not stable. The pads of the
lower row show the same: one clean left edge at pad 1, a softened one at pads 6 and 12, two steps about 5 px apart at pads 18, 24, 30 and 34. So the -4.5 px in `config/picture.yaml` for the right loops lies between two images, and "right loops 0.5 or
less" in `params.md` holds for neither image below y 1420. The layout is right: the upper half has one image and the lower half is its mirror.
Fix: in `params.md` ("Comparison copy") replace "right loops 0.5 or less" by "right loops, lower part: the figure shows them twice, 5.9 px apart, the copy follows a value between the two", and add "towards the right the lower half is a
blend of two exposures" to the same cell and to the header of `picture.yaml`.

**N2.** `netlist_gen.py` writes "[paper: p.4 Fig. 3(a), arrows; Fig. 3(d), port names; p.5 fiber array]" on all 14 edge couplers. The two loop ends and the four free ports have neither.
Fix: use that text only where `use[:2]` is `in` or `ou` and `use` does not end in `b`; for the others "[paper: p.5 fiber array] [measured: ...]". Regenerate `netlist.yaml`.

**N3.** `config/lvs.yaml` `source` says "the gap of the directional couplers is assumed"; that of the 24 filter couplers is assumed as well. Fix: "the gap of the directional and filter couplers is assumed".
Leads are named "Gate lead from T02", the pads "Pad 2, top row" with the label "T2". Fix in `netlist_gen.py`: `f"Gate lead from pad {ld.pad[4:5].upper()}{int(ld.pad[5:])}"`.
The description of the category Filter coupler says "on each guide"; the alignment loop has none. Fix: "on each input, output and free guide".

**N4.** `scale_note`: "Likely 1.314-1.328." is not a sentence. Fix: "The likely range is 1.314 to 1.328 um/px." `platform`: "from a 300 mm silicon-on-insulator line"; the paper says wafer (p.8).
Fix: "on a 300 mm silicon-on-insulator wafer".

**N5.** `layers.yaml` CONTACT `over_core`: "...and, on the common side, 0.95 um beyond their outer edge of the phase shifter, not above the rib". Fix: "contacts above the full-height silicon contact strips of
the phase shifter and, on the common side, up to 0.95 um beyond their outer edge; not above the rib".

**N6.** `guards.slab` tests only that the thin silicon covers the strips, so a shift up to the 1.1 um rim passes (tried: 1 um). The drawing is right. Fix: compare with a box of +-`si_half` between the electrode ends, as `membrane` does.

**N7.** Views "Column 4 / 8, outer guide, upper": on the die the blind guide is above the phase shifter, in the view the symbol "end" is below it. The connection is right. Fix: list the stub before the phase shifter for the
modules that are not mirrored, then look at the two views and at `--clashes`; leave it if the router adds a crossing.

## Not checked

- The viewer itself (gdsjam), the Chips tab, and any link: nothing was served and no network was used. `gdsjam_example_id` and the three file links are valid only after the upload and the gallery release.
- Pad pitch on Fig. 1(b), rib width and silicon heights on Fig. 2(b), and the fill lattice were not measured again.
- The size of the couplers' 0.2 um gap and the taper tips: not resolved on any picture.
- The effect of the changed harness on the other chips, and the harness test suite.
