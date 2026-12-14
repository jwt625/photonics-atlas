# DevLog-033: fandino2016 InP microwave-photonic filter and ikeda2020 2x2 16-ch WSS layout reconstructions

Created 2026-12-13. Decision range reserved: D1520-D1539 (above DevLog-032's D1480-D1499; the literature stream of
day 230 takes D1438-D1439 and D1500-D1519).

## Request (2026-12-13, Wentao)

"run two more pic reconstruction from the queue following the corresponding skill. Use subagents as instructed.
Report global status on both tasks (how much has been done vs how much were scoped since last planning update)"

## Scope

Two chips through the `pic-layout-reconstruct` skill, steps a-i (build, checks, negative tests, LVS export, `.lyp`,
preview, chip.yaml), then fresh-context audits (step j, fidelity + structure), one fix pass, a final re-audit, and the
scorecard (step j2). Publish (step k: Hugging Face upload, gdsjam examples PR, release) only after the coordinator's
acceptance and the owner's go (as in DevLog-027 / 028 / 031).

Queue state: built so far infinera-1p6t, eo/liu2023, murakowski2024, rombouts2024, poet-800g-2xfr4-rx, hu2025a,
rizzo2023 receiver, gehl2017, chen2012a (9). Queue order from DevLog-031: fandino2016 (17/24), ikeda2020 (15),
catalalahoz2026 (15), rombouts2025 (14), doerr2015 (10), rizzo2023 transmitter. This run takes the next two.

| Chip | Slug (final at intake) | Source | Picture | Why |
|---|---|---|---|---|
| Fandino et al., "A monolithic integrated photonic microwave filter", Nat. Photonics (published 2016-12-05), doi 10.1038/nphoton.2016.233 (volume / page not in the cached arXiv copy) | `fandino2016-inp-mwp-filter` | `references/fandino2016/` (12 p, arXiv copy) | Fig. 1d p4, inside `img_p04_1.png` 2606 x 1357 (die panel about 760 x 510 px, 6 x 4 mm die, about 7.9 um/px, no bar); Fig. 1b block schematic, Fig. 1c 3D layout rendering | rank 7: InP generic MPW (PARADIGM, Oclaro platform), 2 tunable lasers, dual-drive MZM, phase modulator, 3 dB coupler, RAMZI ring filter (2 rings), 2x3 MZI, 3 output couplers, 4 PDs, RF and DC pads; mixed functions like Infinera |
| Ikeda et al., "2 x 2 16-ch silicon photonics wavelength-selective switch based on waveguide gratings", Opt. Express 28, 26861 (2020) | `ikeda2020-si-wss-16ch` | `references/ikeda2020/` (9 p) | Fig. 2 p3, `img_p03_2.png` 1117 x 423 (WSS circuit, 16 cells in 3 serpentine rows, 4 I/O + polarizers); Fig. 1 p2 `img_p02_1.png` 823 x 890 unit-cell inset with 70 um bar; packaged die in `img_p03_1.png` | rank 8: 16 MZ switches with contra-directional grating couplers (C-DC, Table 1 dimensions), AIST 300-mm line, routes clearly traceable; Optica OA |

## Plan

- Stream R (agent): fandino2016, steps a-i.
- Stream S (agent): ikeda2020, steps a-i.
- Coordinator: inspection of each step's outputs (die compare, zoomed region figures, insets at their scale,
  schematic lane walk, electrical regions); then two fresh-context audits per chip (fidelity, structure); one fix pass;
  final re-audit; scorecard; DevLog close-out; owner review before publish.
- Constraints for both agents: harness (`pic_layouts/harness/`), CONVENTIONS.md, the skill and the other chips are not
  edited (harness changes are requested from the coordinator); `references/`, `data/` and the literature runs in tmux
  `lit_*_d230` are not touched; no commits, uploads or PRs; no servers, no `open`.

## Decisions

| id | decision | by |
|---|---|---|
| D1529 | Scorecard audit ([report](audits/2026-12-13-fandino2016-ikeda2020-scorecard-audit.md)): agrees with all 14 scores (fandino2016 3 / 3 / 3 / 4 / 4 / 4 / 3, ikeda2020 4 / 3 / 4 / 4 / 3 / 3 / 3, overall 3.4 each). Accepted: fandino scale and completeness notes reworded, scale basis reasoning corrected; ikeda geometry note (contra-directional coupler, not a grating coupler) and review note (a few dark lines unresolved) reworded, a basis line re-pointed to params.md, the unresolved dark lines recorded as an open item; D1527 reason restated (unresolved, possibly metal features withheld; not the chamfer analogy, not the RF pad naming); rombouts2024 scale basis reworded to the current anchor (score unchanged). Rubric clarified (`pic_layouts/SCORECARD.md`): no-lower-anchor rule, one-sided and transferred scale lines, feature width on the picture and decorative regions, electrical level 4 / 5 wording, geometry level 4 minor assumed parts. All 11 scorecards checked against the new wording: no score changes (electrical 5 only on rombouts2024 and hu2025a, nothing withheld on their metal); `scorecard check` 11 valid | coordinator |
| D1530 | Owner review (2026-12-13, local gdsjam): "the top two groups of electrodes are not even in touch with the waveguides". Confirmed on the 5x compare (picture y 72-77 / 62-70 px bright bar split at the pad gaps; layout pads end at y 69 / 60.5 px, guide at 73.6 / 65.6 px). Both audits and the coordinator missed it (fidelity audit marked the laser electrodes correct). Fixes go to subagents (owner: the coordinator does not do detailed fixes): fandino fix agent, ikeda electrode scan agent, harness agent for a new electrode-over-core check (selftest + negtest), then a fresh re-audit and a rescore | owner |
| D1531 | Post-fix audit of the fandino2016 laser fix ([report](audits/2026-12-14-fandino2016-inp-mwp-filter-laser-fix-audit.md)): accept; 8 sections one island each over the core, measurements within 0.3 px, removals of tl1_strip / tl2_strip and the withheld blue regions right; all other active devices on their guides; Hugging Face files byte-identical to the build. Rulings: M1 scorecard notes rewritten, review 3 -> 4 (owner finding fixed and checked by a post-fix audit, as hu2025a / rizzo2023 / poet), other aspects unchanged, overall 3.4 -> 3.6; L1 resolved by the `active` config commit; L2 / L5 text fixed; L3 (laser 1 gap 1 about 1 px east of a faint dip), L4 (2 x 3 MZI heater east lead end 13-16 um west) and L7 (laser 1 row drift up to 0.45 px) are geometry, kept for the next republish (published names are not overwritten); L6 no change | audit |
| D1528 | ikeda2020 scorecard calibration: all seven kept (scale 4, placement 3, geometry 4, optical 4, electrical 3, completeness 3, review 3; overall 3.4). Electrical 3, not 4: unlike fandino2016 (D1527, pads drawn), all 40 bond pads and the six strip lines to them (about 800 um) are off the picture, so no heater net reaches a drawn pad; the gehl2017 situation (lines to the pads withheld), rubric level 3. Scale 4: the 70 um bar is located on the Fig. 1 cell picture and carried to the die figure by the bus pitch and U-turn span measured on both, one located line (level 4), not two independent lines (level 5). Both scorecards go to one fresh scorecard audit (step j2 eval 2) | coordinator |
| D1527 | fandino2016 scorecard calibration: electrical 5 -> 4. The scorer matched rombouts2024 (5), but two strips between laser sections, the MZM gold segment and four lead dots are withheld short metal features and the RF pad 2 / 3 arm order is assumed: the liu2023 level-4 situation (withheld chamfers), rubric level 4 "drawn, with a few short joints withheld". Other six aspects kept (scale 3, placement 3, geometry 3, optical 4, completeness 4, review 3) | coordinator |
| D1526 | ikeda2020 final re-audit ([report](audits/2026-12-13-ikeda2020-si-wss-16ch-final-audit.md)): accept after fixes. Structure reproduced (two builds byte-identical, each drawn lead on its own heater island, own negtests caught). Second fix pass: N1 (11 of 13 withheld lead remainders are traceable: ch04 / ch10 / ch16 east inner guides red at x 631-675 px with a narrowing band beside strip 3, ch14 band at x 373-389 px, ch03 / ch09 band at x 567-584 px; coordinator confirmed on `col34_rgb3.png` and `c34_row1_cmp6.png`), N2 (draw the 80 um band at x 503-522 px as the column-2 strip line if the picture ties it to strip 2, the top-left block x 322-357 / y 43-64 px and the line at x 1082 px, or withhold each with a specific reason), N3 (channel 5 / 11 reason rewritten as the L the picture shows), N4 (stale `electrical_open_allow` entry deleted). F5 residual 0.5 px (2 um) left as is (below the blur). N5 (a deleted drawn lead passes every check class, only strict LVS catches it) joins the deferred harness list | coordinator |
| D1525 | fandino2016 final re-audit ([report](audits/2026-12-13-fandino2016-inp-mwp-filter-final-audit.md)): accept after fixes. Structure fully fixed and reproduced (byte-identical rebuild, own negtests caught). Disputes settled by the auditor's own measurements: coupler face y 267 px and laser 2 lead rows 39.3-40.5 px (builder right); corner fits about 156 and 160-162 um, drawn 150 um kept. Second fix pass: N1 (laser 2 line row drawn at y 21.6 px, picture about y 26 px, its upper corner resolved; coordinator confirmed on the 8x compare) with the north-east edge-bundle fan it touches (F7), N2 south-east fan start, N3 2x3 MZI loop bottom as measured (167-171 um), N4 params.md laser phase section (p.6-7, laser 1), N5 scale range clipped to the one-sided die bounds | coordinator |
| D1524 | fandino2016 fix pass accepted from both audits: fidelity F1 (DC leads about 30 um, drawn 10 um; confirmed by the coordinator on the 5x bus crop, leads about 4 px wide with rounded jogs), F2 (corners as measured circular arcs, 143-158 um fits; with D1521), F3 (DC pads 12 x 12 px), F4 (MZM west electrode y 197-290.6), F5 (Input coupler body y 261-309, its tight-bend exception removed), F6 (right-facet aux inputs as angled spot-size converters at 6.8 deg), F7 (die-edge bands are waveguide bundles: draw them where the corner fans resolve the count, else withhold with that identity and reason; never a guessed count), F8 (laser leads routed as seen: down, 45 deg jog, horizontal run, rounded corner) and the low items (scale lines as one-sided bounds, RF pad order tagged assumed for the MZM arms, phase section named on p.6, hollow logo letters, electrode widths); structure S1 (crossing x1 unrotated, grid-snapped arm ends, 10 nm notch guard), S3 (one bend floor per remaining cell, reductions logged), S4 (end stubs at least 10 nm), S5 (counts and wording); S2 and the harness gaps join the deferred harness list | coordinator, from audits |
| D1523 | ikeda2020 fix pass accepted from both audits: fidelity F1 (the 32 heater leads are on the picture: 17-24 um lines on a 112 um grid tied to the cell columns, west L-leads into the first cell of each row; draw them 24 um on M2 with each heater's net, bond pads stay withheld citing the packaged-die figure), F2 (red segments = leads over the west inner guides; draw on M2 with an `over_core` reason), F3 (strips 2, 5, 6 end at their row-1 pads on the top side), F4 (fill = one class of 104 um squares on a staggered grid, drawn from the grid on one layer: the magenta / violet split is a left-to-right colour gradient, so the skill's two-class minimum does not apply where the picture shows one class; never invent a class), F5-F7; structure S1 (`heater_contact_cluster_um` 10 + negtest), S2 (fill duplicates, moot after F4), S3 (`polarizer_dc` in smooth cells). Coordinator confirmed F1 and F2 on the audit crops (lead trace overlay at 2x, west leads at 8x). Harness gaps H1-H5 join the deferred harness list | coordinator, from audits |
| D1522 | Harness request from the fandino2016 build (`schematic._Hier.segments` drops a via-carrying segment whose two ends are the same instance, the 2x3 MZI delay loop): deferred to the next harness release with the other deferred schematic items (viewBox outward rounding, DevLog-031 D1466), because it also needs a loop drawing and changes the regenerated manifests of the published chips; the builder's workaround (the loop listed as a device with one connection at each end) stays, so the chain stays connected | coordinator |
| D1521 | fandino2016 bends: draw the corners as measured circular 150 um arcs where the picture fixes them (skill exception for a bend shape measured on the source; the paper states 150 um and the picture's corners fit 150 um circles), Euler elsewhere; the 33 under-floor exceptions are re-derived in the fix pass | coordinator |
| D1520 | Next two from the queue: fandino2016 and ikeda2020 (completeness ranks 7 and 8), built in parallel; arXiv / Optica OA figures covered by the owner's picture rule of 2026-12-10 | coordinator |

## TODO

- [x] Stream R: fandino2016 steps a-i
- [x] Stream S: ikeda2020 steps a-i
- [x] Coordinator inspection of both
- [x] Audits (fidelity + structure) per chip; fix passes; final re-audit; coordinator acceptance (both: two fix passes)
- [x] Scorecards (step j2): written, calibrated (D1527, D1528), scorecard audit and rulings (D1529)
- [ ] ikeda2020 open item: the unresolved dark lines in params.md "Not drawn" (x 797 px line, x 896-928 / y 43-50 px area, x 671-696 and 778-803 px bands) get netlist withheld entries or are resolved
- [ ] Deferred harness list (next harness release): self-loop schematic segment (D1522); 1-2 nm seams pass the check classes (H1); tangent breaks at cell seams (H2); heater off its arm (H3, done 2026-12-13: `active` class); contacts by distance cluster (H4); wrong grating period per channel (H5); a deleted drawn lead passes every check class (ikeda final N5); `electrical_open_allow` use counter misses FLOATING uses; off-grid / non-Manhattan ports not reported
- [ ] fandino2016 next republish (new date name): post-fix audit L3 (laser 1 gap 1), L4 (2 x 3 MZI heater east lead end 13-16 um west), L7 (laser 1 row drift), L5 wording in the manifest tl1 / tl2 descriptions and the cell docstring
- [x] Owner review 2026-12-13 23:05 (local gdsjam): fandino2016 laser section electrodes (both DBR lasers) sit 36-40 um north of the laser waveguide, touching nothing; the picture's bright segmented bar under the pads is the section contact metal over the ridge (D1530). Fix wave: fandino laser metal over the guide + scan of every active-device electrode on both chips; harness check electrode-over-core with negative tests, run report-only on all 11 chips; fresh re-audit; rescore
- [x] Owner go, then Hugging Face publish + verify, atlas commit + deploy, gdsjam PR + release
- [x] Learnings recorded, skill wave-sizing table updated

## Progress log

- 2026-12-13 18:45: skill and DevLog-031 read; candidates picked (D1520); pictures viewed (fandino2016 Fig. 1d:
  dark-field die, two RAMZI ring pairs centre, pad row top, edge couplers left, 2x3 MZI and PD block right;
  ikeda2020 Fig. 2: 16 MZ + C-DC cells in rows of 6 / 6 / 4, polarizers and 4 SSC ports left, dummy fill squares and
  metal strips in the background); streams R and S launched.
- 2026-12-13 19:41: stream S done, slug `ikeda2020-si-wss-16ch`: RUN PASS (checks all classes 0, LVS strict 0 errors,
  192 exact / 82 withheld, negtests 14/14, selftest 109, lyp, preview), build_pic_layouts 10 chips. Netlist 272
  instances (190 drawn, 82 withheld) + 2 fill aggregates, 212 connections, 38 nets; stated counts 16 MZ / 32 C-DC /
  32 heaters / 4 polarizers / 4 port couplers match; merged core 45 pieces. Scale 4.35 um/px [4.33-4.37] from the
  Fig. 1 70 um bar carried over by the bus pitch and the U-turn span; Table 1 C-DC length a weak check (about 4.5).
  Withheld: spot-size converters (off picture), 32 heater own-end leads and pads, column-strip lines and pads (each
  as a line instance with the same net). Fill: two colour classes (35 + 34 squares) on FILL_MAG / FILL_VIO, detection
  incomplete. Coordinator viewed die compare and the left region x3: floorplan, serpentine, cell pitch and ports on
  the picture; open: (1) faint wide light lines in the background (nested L-shapes from the left edge to the top,
  frames around the rows) may be the heater lead traces the build withholds as "not on the picture"; (2) red segments
  inside each cell (MZ to C-DC arms) not identified as a layer; (3) dark blocks around each MZ switch larger than the
  drawn contacts; (4) fill squares missed near the circuit and at the bottom right. Sent to the fidelity audit.
- 2026-12-13 19:42 (after the 19:41 run): ikeda2020 fidelity and structure audits launched (fresh context, read-only).
- 2026-12-13 19:52: stream R done, slug `fandino2016-inp-mwp-filter`: RUN PASS (checks all classes 0, LVS strict 0
  errors, 170 exact / 15 withheld, negtests 12/12, selftest 109, two builds identical), build_pic_layouts 11 chips.
  134 cells, 185 instances (170 drawn, 15 withheld), 90 connections (61 optical, 29 electrical), 29 nets, 8 crossings;
  pads 32 DC (7 without a lead on the picture) + 4 RF; stated counts (2 lasers, 4 PDs, 4 RF pads, 6 RAMZI heaters,
  2 couplers, 2 MZM arms, 3 PDs at the 2x3 MZI) match. Scale 7.81 um/px [7.74-7.88] from the die width and height
  (6 x 4 mm), bend circles of 150 um a check; ring perimeters 4.06-4.09 mm imply n_g 3.67-3.69 for the stated 20 GHz
  FSR (not stated). Withheld: five angled spot-size converters, two right-facet guide ends, coupler stub tip, two
  strips between laser sections 3 and 4 (would short two pads), two blue patches at the laser ends, substrate return,
  illegible text, die-edge bands. Builder doubts: Euler corners (minimum radius about 106 um) vs the paper's 150 um
  and the picture's 150 um circle fits (33 route cells excepted); RF pad order assumed south to north; laser section
  roles not stated. Coordinator viewed the die compare: floorplan, both ring pairs, pad rows, laser sections, MZM
  electrodes and PD block on the picture; leads look wider on the picture than drawn (to measure). Fidelity audit
  launched with these points.
- Harness request from stream R: `schematic._Hier.segments` drops a segment whose two ends are the same instance even
  when it carries a via (2x3 MZI delay loop x1.o3 -> x1.o2), so `lvs_export` failed; the builder listed the loop as a
  device as a workaround.
- 2026-12-13 19:57: ikeda2020 structure audit (`DevLog/audits/2026-12-13-ikeda2020-si-wss-16ch-structure-audit.md`):
  builder claims reproduced (two builds byte-identical, XOR 0 on 8 layers; checks 0, selftest 109, LVS strict 0,
  lyp, negtests 14/14; merged core 45 pieces, no gap under 100 nm; netlist equals generator output). 0 high, 2
  medium, 1 low: S1 a heater without vias at one end passes (`heater_contact_cluster_um` 2.0 below the 5 um via-bar
  gap; set 10.0 + negtest); S2 `measure.py` detects one square twice per fill class (35 / 34 -> 34 / 33, merged
  blobs); S3 `polarizer_dc` missing from `bends.smooth.cells`. Harness gaps H1 (1-2 nm seams / shifts and in-ring
  cuts pass; repeats chen2012a S2), H2 (tangent break at cell seams unchecked), H3 (heater off its arm passes;
  repeats chen2012a S4), H4 (contacts by distance cluster), H5 (wrong grating period per channel passes). Chip items
  go into the ikeda2020 fix pass; harness items join the deferred harness list. fandino2016 structure audit launched.
- 2026-12-13 20:05: ikeda2020 fidelity audit (`DevLog/audits/2026-12-13-ikeda2020-si-wss-16ch-fidelity-audit.md`): 2 high, 2 medium, 3 low.
  Scale bar re-measured 1.0159 um/px (build 1.0152), Table 1, both lanes end to end, Fig. 1 cell at inset scale and
  polarizers pass. F1 heater leads drawn as withheld though visible; F2 red segments are leads over the west guides;
  F3 three strips end at row 1; F4 fill is one 104 um class on a staggered grid (15 false, 19 missed); F5-F7 low
  (row offsets 0.3-1.3 px, dark band beside the upper C-DC only, user text repeats the withheld claims). Dark blocks
  = contact pads + heater taper, sizes right. Coordinator confirmed F1 / F2 (D1523); fix pass launched.
- 2026-12-13 20:10: fandino2016 structure audit (`DevLog/audits/2026-12-13-fandino2016-inp-mwp-filter-structure-audit.md`):
  builder claims reproduced (byte-identical builds, XOR 0 on 7 layers; checks 0, selftest 109, LVS strict 0, lyp,
  negtests 12/12; counts match; netlist equals generator output) except the split-route count (7, not 5). 0 high,
  1 medium, 4 low: S1 the 2x3 MZI crossing x1 (rotated 55 deg, ports off grid) leaves a 1 nm slit across the delay arm
  at both faces, invisible to every check and to the merged-piece count (draw unrotated, grid-snapped arm ends, 10 nm
  notch guard in build.py); S2 no heater check runs (one-metal chip, no VIA1 / M2); S3 bend exception floors per group
  far below drawn minima, silent corner reductions (fix in the arc pass: one floor per cell, log reductions); S4 0.25 nm
  end stubs tilt the racetrack end faces 0.153 deg (2 nm wedges; stub at least 10 nm); S5 split-route count and the
  GDSII limit wording. Harness gaps H1-H3 repeat ikeda2020; new: self-loop schematic segment (D1522), off-grid /
  non-Manhattan ports not reported, "break a via" wording for chips without vias. Fix pass waits for the fidelity audit.
- 2026-12-13 20:15: fandino2016 fidelity audit (`DevLog/audits/2026-12-13-fandino2016-inp-mwp-filter-fidelity-audit.md`): 1 high, 7 medium,
  8 low (F1 lead width, F2 bends, F3 pads, F4 MZM electrode extent, F5 Input coupler, F6 right-facet converters, F7 edge
  bundles, F8 laser lead routes). Ring turns R 244-257 um, perimeter 4.03-4.11 mm consistent. Coordinator confirmed F1 on
  `cmp_bus.png` (D1524); fix pass launched.
- 2026-12-13 20:40: ikeda2020 fix pass done (D1523; backup zip in the session scratchpad): RUN PASS (checks all
  classes 0, LVS strict 220 exact / 68 withheld / 0 findings, negtests 17/17 incl. new v1 heater without vias -> metal,
  lead bridge -> metal, lead cut -> nets; selftest 109; build_pic_layouts 11 chips; ruff clean). F1: 29 M2 lines on
  their heater nets (15 leads traced end to end on 6-8x crops, 13 drawn as their red segment over the inner guide,
  1 line above strip 2); withheld with reasons: 13 lead remainders, 4 leads of channels 5 / 11 (lost in the 21 px band
  at x 872-893 px), 32 heater pads (die-edge pad rows, Fig. 3 p.3), 6 strip lines, 7 strip pads. F2: red segments
  drawn as 10 um M2 over the cores (`over_core` reason). F3: strips 2 / 5 / 6 end at their row-1 pads. F4: fill one
  class (FILL 82/0), 105.1 um squares on a staggered grid fitted to 33 isolated squares (rms 0.47 px), 89 squares (71
  whole, 18 clipped at the picture edge). F5: row_y re-measured (shift 0.1-0.4 px). F6 band beside the upper C-DC
  left undrawn with its reason. F7 user text updated. S1 `heater_contact_cluster_um` 10.0; S2 fill nodes unique; S3
  `polarizer_dc` in the smooth cells. Counts: 287 instances (219 drawn, 68 withheld) + 1 fill aggregate (89), 227
  connections (104 optical, 123 electrical), 38 nets. Builder doubts: lower-arm leads of channels 2 / 3 stop 4 um
  short of the crossing line (assumed clearance); one fill square 5.5 um from the estimated input bundle; a new 80 um
  dark band at x 503-522 px (possibly strip 2 jogging east) listed as not drawn. Coordinator viewed the lead-fan and
  fill-region compares: leads with their red crossings and the staggered fill on the picture. Final re-audit launched.
- 2026-12-13 20:45: fandino2016 fix pass done (D1524): RUN PASS (checks 0 in every class, 61 optical connections,
  29 / 29 nets; LVS strict 178 exact / 16 withheld / 0 findings; stated counts 7 / 7; negtests 12 / 12; selftest 109;
  build_pic_layouts 11 chips; ruff clean). F1 / F3 / F4 / F8 / F10: leads 30 um (27-34 measured) with 20 um rounded
  corners (estimate 8-24), DC pads 12 x 12 px, MZM west electrode y 197-290.6 px, electrodes 28 um (25-33), laser leads
  t07-t09 / t13-t15 routed as the picture shows (down, 45 deg jog, row, rounded corner). F2 / S3 / S4: resolved
  corners as 150 um arcs (phase-modulator return 169 um), Euler elsewhere, the 100 um floor class removed, 31 route
  cells with their own floor (0.98 x drawn minimum, 47.4-137.8 um), 13 corner reductions logged and an unlisted one
  fails the build; route end faces from the port axis, ring stubs 10 nm. F5 / F6: 3 dB coupler body y 267-309 px, its
  tight-bend exception removed; right-facet aux inputs straight at 6.8 deg into withheld converters. F7: 4 guides per
  edge bundle from 9x crops, drawn north and south, unconnected. S1 / S5: crossing x1 unrotated, grid-snapped arm ends,
  10 nm notch / gap guard in build.py (0 hits); wording fixed. Counts: 143 cells, 194 components, 178 connections.
  Builder doubts: coupler face y 267 vs the audit's 261 (circle-fit tangent 265-268); laser 2 lead rows 39.3-40.5 px
  vs the audit's 46-47; edge-bundle runs estimated at 1 px pitch (saturated band); some circle fits differ from the
  audit's (122 vs 158 um, 132 vs 169 um), stated 150 um used on the corners the audit listed. Coordinator viewed the
  bottom-left lead bundle and laser-lead compares: lead widths, rounded jogs and pad rows on the picture. Final
  re-audit launched.
- 2026-12-13 20:57: fandino2016 final re-audit (`DevLog/audits/2026-12-13-fandino2016-inp-mwp-filter-final-audit.md`):
  accept after fixes; 20 fixed, 3 partly (F7 edge bundles, F9 scale range, F14 params wording), 0 not fixed; new 0
  high, 1 medium, 4 low. Coordinator confirmed N1 on the 8x compare (`cmp_tl2corner.png`: the drawn outer S turns
  about 5 px north of the picture's). Second fix pass launched (D1525).
- 2026-12-13 21:00: ikeda2020 final re-audit (`DevLog/audits/2026-12-13-ikeda2020-si-wss-16ch-final-audit.md`):
  accept after fixes; 8 fixed, 2 partly (F1 leads, F5 rows), 0 not fixed; new 1 high, 1 medium, 3 low (one harness).
  Coordinator confirmed N1 (red east inner guides of column 3 and the narrowing band beside strip 3 are on the
  picture, undrawn). Second fix pass launched (D1526).
- 2026-12-13 21:12: fandino2016 second fix pass done (D1525; backup zip in the session scratchpad): RUN PASS (checks
  0 in all 8 classes, LVS strict 178 exact / 16 withheld / 0 findings, negtests 12 / 12, selftest 109, two builds
  identical, the bend guard still fails on an unlisted reduction). N1: laser 2 row y 21.6 -> 26.6 px (lower edge 28.91
  +/- 0.03 px minus half the guide width), west upper corner a measured 154 um arc (fits 153-158 um), east corner a
  measured 150 um arc (fits 139-149 um), `wg_r_tl2` exception removed; north-east fan redrawn as four S-bends leaving
  the band at x 720-722 px outside the laser 2 east corner (no crossing; split of the envelope into four guides
  estimated). N2: south-east fan starts at x 715 px, run rows 509.9 / 511.6 / 513.4 / 515.1 px. N3: MZI loop bottom
  169 um (fits 165-178). N4: params.md laser and phase-modulator rows corrected (p.6-7, p.3, p.4). N5: scale range
  7.74-7.83 um/px. Counts unchanged (143 cells, 194 components, 178 connections). Residual (low, recorded, not fixed):
  south-east fan near the facet 1-1.8 px off at x 740-760 px; a chip-wide 0.5 px pixel-index vs pixel-centre
  convention offset in the compares. Coordinator viewed the laser 2 corner / row and north-east fan compares: on the
  picture. fandino2016 accepted; scorecard next.
- 2026-12-13 21:27: ikeda2020 second fix pass done (D1526; backup zip in the session scratchpad): RUN PASS (checks 0
  in all 8 classes, LVS strict 238 exact / 53 withheld / 0 findings, negtests 18 / 18 incl. new label-delete case on a
  new lead, selftest 109, build_pic_layouts 11 chips, rerun byte-identical). N1: the 11 lead remainders drawn on M2 on
  their heater nets (ch04 / ch10 / ch16 boundaries 631.0-664.2 px in the band beside strip 3, turning east on the
  column-3 east inner guides across the 3/4 gap; ch14 at 373.8-386.3 px; ch09 / ch03_hl at 568.2-582.4 px, 4 um off
  ch03's upper pad); positions inside bands tagged estimates (18-24 um widths, 4 um gaps). Only ch02_hl's remainder
  stays withheld (column 1/2 gap reads light, nothing rises at x 440-453 px). N2: band x 502.9-522.1 px drawn on the
  strip-2 net with its top pad withheld; block x 323.1-355.5 / y 43-62.4 px drawn on the strip-1 net (identities
  estimated); line at x 1081.9 px identified as ch12_hl and drawn. N3: the ch05 / ch11 leads drawn as the L the
  picture shows (leg 871.0-893.1 px, arm y 49.9-61.0 px to x 980.8, exits 950.9 / 977.7 px; order estimated). N4 not
  applied: the entry is used by the FLOATING check (32 findings without it) while its use counter counts only OPEN
  uses, so it read 0; pattern widened to the new leads, reason rewritten; counter gap joins the deferred harness list
  with N5. Counts: cells 98, components 291, connections 330; netlist 290 instances (53 withheld) + fill aggregate,
  127 electrical connections, 38 nets. Doubts: ch05_hl 8 um where it passes its upper pad; dark area x 896-928 /
  y 43-50 px listed as not drawn. Coordinator viewed the column 3/4 rows 1-3 and x 503-522 band compares and reran
  checks (0 in all classes) and `lvs_export --check` (38 / 38 nets, counts ok). ikeda2020 accepted; scorecard next.
- 2026-12-13 21:36: scorecards done: fandino2016 3.4 (3 / 3 / 3 / 4 / 4 / 4 / 3), ikeda2020 3.4 (4 / 3 / 4 / 4 / 3 /
  3 / 3); coordinator calibration D1527 / D1528, scorecard audit and rulings D1529, rubric clarified, `scorecard
  check` 11 valid. Both chips accepted by the coordinator; waiting for the owner's go to publish (Hugging Face, atlas
  commit and deploy, gdsjam PR). Layout files, this DevLog and the layout audits are not committed yet.

- 23:14 PST owner review (D1530): dispatched fandino fix agent (laser contacts), ikeda electrode scan agent, harness agent (new `active` check). Owner 23:16: metal layers to a light hatch instead of outline only (both chips; sent to both chip agents). Skill: coordinator does not do detailed fixes and does not ask before fixing confirmed findings; queue run = publish go; electrodes on their guide; hatched metal; local gdsjam review recipe.
- 23:22 PST ikeda scan: all 32 heaters, 64 VIA1 / pad pairs and the leads on their guides (GDS overlap about 99.6 of 128.5 um per heater; picture arm centres within 0.0-0.8 px); nothing rebuilt; M2 pattern I1 -> I5 (light left hatch), `lyp --check` passes; coordinator looked at the gdsjam zoom and the ch01 6x compare.
- 23:24 PST fandino fix: each laser section one M3 island (pad + contact strip over the ridge across the measured bar, tl1 y 70.4-77.6 px, tl2 62.1-69.7 px, + section 3 lower link), guide on the bar centre line (74.0 / 65.9 px), gaps at the measured dips; the audit's withheld "strip between sections 3 and 4" is section 3's own metal (tl1_strip / tl2_strip removed, components 194 -> 192); blue gap regions drawn as gaps, the blue layer stays withheld. Other active devices (MZM arms, phase modulator, 7 heaters, 4 photodiodes) on their guides. M3 I1 -> I5. run all: checks 0, LVS strict 178 exact / 14 withheld / 0 findings, negtests 12 / 12, lvs_export --check 29 / 29 nets, 11 chips valid; coordinator looked at cmp_tl1 and the gdsjam laser zoom.

- 23:29 PST owner: "meanwhile cmt merge and release the two new PIC reconstructions". Staged 2026-12-13 names (404 on Hugging Face before); Hugging Face jwt625/gdsii commits 07f9dbf2 (fandino2016) and 67a3b7de (ikeda2020); `publish verify` OK: fandino gds 941594 B 98831493..., lvs.json 292477 B 5621bc63..., lyp 2975 B 2e66e78b...; ikeda gds 2888030 B df06fd8d..., lvs.json 490272 B 69ca0e50..., lyp 3073 B 8361a1b5... (both lyp with the I5 metal hatch). gdsjam PR, merge and release delegated (worktree; the owner's local dev server stays on main).
- 23:31 PST harness `active` class done: selftest 109 -> 133, harness tests 72 pass, `shift_layer` negtest edit; discovery on all chips: 0 findings except rizzo2023 (32 ring heater discs 0.04 um inside the ring's inner edge, extent [assumed]); gehl2017 and liu2023 heaters / electrodes beside the guide by design (max_gap rules). Enabling it on every chip and one negtest each delegated; fresh audit of the fandino laser fix launched.
- 23:31 PST atlas commit b301c02 (68 files: both chips, previews, pic_layouts.json 11 chips, DevLog-033, 7 audits, skill, rubric, rombouts2024 scorecard); hygiene scan clean; chips vitest 5 pass; deploy run 49235929473.

- 23:33 PST atlas deploy run 49235929473 success; live pic_layouts.json lists both chips, fandino layout.png HTTP 200.
- 23:42 PST fandino scorecard (D1531): review 3 -> 4, overall 3.4 -> 3.6, notes rewritten (178 of 192, 14 withheld); L2 / L5 text in placement comments and params.md; published files sha256 unchanged. L5 wording in the manifest tl1 / tl2 descriptions and the cell docstring stays for the next republish.
- 23:43 PST gdsjam PR #99 merged (19d8680), release web-v0.3.19 (published 23:39), deploy run 49236996289 success; live: 130 artifact files HTTP 200, bundle names both files, both `?example=` pages 0 console errors (fandino 178 / 192, ikeda 238 / 291 matched); coordinator looked at the live fandino screenshot. #99 shipped the old fandino scorecard (merged before the update) and fandino chip.yaml lacked `gdsjam_example_id`: set it, pic_layouts.json rebuilt; follow-up PR + web-v0.3.20 for the scorecard delegated.

- 23:46 PST `active` enabled on 10 chips (checks.yaml `active:` + one `shift_layer` negtest each where devices exist): fandino laser / phase / heater / pd >= 1.0 um overlap; chen2012a and ikeda2020 heaters >= 0.3 um (core: chip; ikeda negtest catches the 16 lower-arm heaters, upper-arm shifts land on a guide); gehl2017 max gap 1.4 um and liu2023 1.0 um (beside the guide by design); rombouts2024 SOA >= 1.0; rizzo2023 ring heaters max gap 0.1 um (disc inside the ring, extent assumed), loop heaters and photodiodes >= 0.3; hu2025a, murakowski2024, poet declared none; infinera skipped (no config). All 10: `--only active` 0, full checks 0, negtests all caught, selftest 133, GDS byte-identical. Harness bug found: `_gap_um` reads 0 on zero-length edges (a curved piece far off passes `max_gap_um`); sent back to the harness agent with a negative selftest first.

- 23:49 PST harness `_gap_um` fixed: curved polygons give single-point edge pairs whose KLayout distance is 0; gaps now from point-to-segment distances; two negative selftests first (failed on the old code), selftest 135, harness tests 72 pass; the rizzo repro (ring heater 20 um west) caught as FAR 10.23 um; `--only active` 0 on all 10 local chips; rizzo negtest `active_ring` added, all caught.
- 23:50 PST gdsjam PR #100 (only the fandino card in scorecards.ts) merged as a2b620b, release web-v0.3.20, deploy run 49238180519 success; live bundle carries overall 3.6 and the new notes; `?example=fandino2016-inp-mwp-filter` 0 console errors, LVS "i" popover reads Confidence 3.6 / 5, Review 4.

## Learnings (2026-12-13)

- Run time: both chips took 1 build session + 2 fix passes + 3 audits + 1 scorecard each, plus one shared scorecard
  audit (about 13 agent runs for two chips, 18:45-21:36). The second fix pass was needed on both: budget it.
- Both builders under-drew metal: fandino2016 drew 10 um leads where the picture shows 30 um, ikeda2020 withheld 32
  visible heater leads, then 11 more lead remainders in shared bands. Leads in a band the picture does not separate
  are drawn at the measured band edges / pitch with an estimate tag (skill pitfall added).
- Audits disagree on measurements: the fandino2016 builder and first audit differed on four readings (coupler face,
  lead rows, two corner radii); the final audit settled each with its own calibrated fit. A final audit that
  re-measures disputed values is worth its run.
- "Used 0 times" is not proof an allowlist entry is stale: the `electrical_open_allow` counter misses FLOATING uses
  (skill pitfall added; harness item deferred).
- Coordinator log times must come from the clock (`date`) or file times: several progress entries were first written
  with wrong times and corrected from the audit-file and run-log times.
- Paper-figure wave sizing updated in the skill table (fandino2016, ikeda2020).
