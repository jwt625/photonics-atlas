# DevLog-031: gehl2017 1 GHz silicon AWG and chen2012a 8x8 switch-and-select layout reconstructions

Created 2026-12-12. Decision range reserved: D1460-D1479 (moved from D1420-D1439, which the literature stream took on 2026-12-12, DevLog-007).

## Request (2026-12-12, Wentao)

"read the pic layout reconstruction skill and work on the next two from the candidate list."

## Scope

Two chips through the `pic-layout-reconstruct` skill, steps a-i (build, checks, negative tests, LVS export, `.lyp`,
preview, chip.yaml), then fresh-context audits (step j) and one fix pass. Publish (step k: Hugging Face upload, gdsjam
examples PR, release) only after the coordinator's acceptance and the owner's go (as in DevLog-027 / 028).

Queue state: built so far infinera-1p6t, eo/liu2023, murakowski2024, rombouts2024, poet-800g-2xfr4-rx, hu2025a,
rizzo2023 receiver. Next two by the completeness re-review (DevLog-024, table "Candidate re-review"): gehl2017 (19/24,
rank 5) and chen2012a (18/24, rank 6). Both were passed over in DevLog-028 as OSA-restricted; the owner's rule of
2026-12-10 (public pictures and OA paper figures are fine for this educational gallery) covers them, so no license
question. After these: fandino2016 (17), ikeda2020 (15), catalalahoz2026 (15), rombouts2025 (14), doerr2015 (10),
rizzo2023 transmitter.

| Chip | Slug (final at intake) | Source | Picture | Why |
|---|---|---|---|---|
| Gehl et al., "Active phase correction of high resolution silicon photonic arrayed waveguide gratings", Opt. Express 25, 6320 (2017) | `gehl2017-si-awg-1ghz` | `references/gehl2017/` (15 p) | Fig. 1a p3, `img_p03_1.png` 1512 x 1156 (whole-chip panel about 1030 x 820, 2 mm bar, about 20 um/px); insets 1b phase shifter (10 um bar), 1c star coupler (50 um), 1d shortest switchback (50 um), 1e bend r = 6 um (10 um) | rank 5: 11 channels at 1 GHz, 35 arms with switchback delays (16 180-degree turns per switchback, 2 per arm), 35 thermo-optic phase shifters, 2 star couplers; topology fully stated, picture fixes only the floorplan; same group as murakowski2024 |
| Chen et al., "Compact, low-loss and low-power 8x8 broadband silicon optical switch", Opt. Express 20, 18977 (2012) | `chen2012a-si-8x8-switch` | `references/chen2012a/` (8 p) | Fig. 2a p4, `img_p04_1.png` 2546 x 2585 (8 x 8 mm die, about 3.1 um/px, no bar); zooms 2b-f p4 (300 / 50 / 80 um bars) | rank 6: highest native px of the queue; 16 1x8 units of 7 1x2 MZI cells (112 cells, 224 heaters), 64-path crossover network, two large bus fan-outs to pad rows on the top and right edges; Fig. 1 schematic |

## Plan

- Stream P (agent): gehl2017, steps a-i.
- Stream Q (agent): chen2012a, steps a-i.
- Coordinator: inspection of each step's outputs (die compare, zoomed region figures, inset-scale cell compare,
  schematic lane walk, electrical regions); then two fresh-context audits per chip (fidelity, structure); one fix pass;
  DevLog close-out; owner review before publish.
- Constraints for both agents: harness (`pic_layouts/harness/`), CONVENTIONS.md, the skill and the other chips are not
  edited (harness changes are requested from the coordinator); `references/`, `data/` and the literature runs in tmux
  `lit_ieee_d229` / `lit_optica_d229` are not touched; no commits, uploads or PRs; no servers, no `open`.

## Decisions

| id | decision | by |
|---|---|---|
| D1467 | Harness: the withheld bridge also covers OPEN. A terminal that is the drawn end (at the port named in the connection) of an electrical connection with `net:` through a withheld part is not an OPEN terminal (its metal continues through the part). Self-test first: bridge_withheld 0 split / 0 OPEN, bridge_none 1 / 2, bridge_no_net 1 / 2, bridge_two_nets 1 / 0; selftest 109, layout tests 71, ruff clean. gehl2017 R1 rows 0 and 34: leads clipped short of the wedge base (assumed, with the reason), never run into a wedge (would join two nets) | coordinator |
| D1466 | chen2012a schematic: ground blocks top-level (each heater's ground end drawn to its own ground block); the short names hit a harness viewBox rounding bug (`schematic.py` rounds origin and size separately; a padded view group ends 0.1 outside), so the agent used the one clean plain-word pair ("Top ground pad and bus", "I1 unit pads"), which makes the I1 unit view one flat row at fit 0.20 (floors met: 9.0 / 7.2 px). Shipped as is; outward rounding deferred to the next harness release because it would change the regenerated manifests of the 7 published chips | coordinator |
| D1465 | Harness: metal split rule bridged by withheld netlist parts. The drawn end islands of electrical connections through one withheld instance with one `net:` value are one node for the split rule (`lvs_conn.withheld_bridges` in `checks.metal_shorts`); withheld-to-withheld connections of the same net chain; ends need a terminal; shorts, OPEN, FLOATING and nets unchanged. Self-test first: metal_bridge_withheld 0, bridge_none 1, bridge_two_nets 1; selftest 108 PASS, layout tests 71 pass, ruff clean; CONVENTIONS.md and skill updated. Needed for D1464 (the gehl2017 agent stopped rather than hack around the split rule) | coordinator |
| D1464 | gehl2017 fix pass accepted except the unresolved metal: the 35 assumed column-edge tracks (contradicted by inset (d) at the bottom-right corner), the two ground traces and the assumed second metal level are withheld as geometry (owner rule: a plan view the source does not fix is withheld); the chain stays connected in netlist, schematic and LVS through withheld line instances with the same nets; measured metal (pads, risers, wedges, shifters, row leads) stays drawn; published names `_20261213` | coordinator |
| D1463 | Owner go to release both chips overnight: "Carry both thru release and i want to wake up and be able to check them out live on gdsjam and photonics atlas." Hugging Face upload + verify, atlas commit and deploy, gdsjam examples PR merged and released as the next `web-v*`, live checks on both sites; after the coordinator's acceptance of both fix passes and a fresh final re-audit per chip (as D1387) | owner |
| D1462 | chen2012a fix pass: fidelity F1-F14 (measured lead widths and bus pitch, Fig. 2(c) side, Fig. 2(d) joints, 25 um concave transitions, film withheld, loop shape, plain names) and structure S1, S5, S7, S8; harness S2 seam test, S3 corridor test, S4 heater-over-core rule are coordinator work after both fix passes | coordinator, from audits |
| D1461 | gehl2017 fix pass: fidelity F1-F12 (metal reread as measured risers + wedges with assumed row-to-wedge paths, ground routes assumed, 0.47 deg tilt, inset (d) end condition, input lanes moved) and structure S1, S2, S4, S5; S3 no change; harness merged-core contact check is coordinator work after the chen2012a audits | coordinator, from audits |
| D1460 | Next two from the queue: gehl2017 and chen2012a (completeness ranks 5 and 6), built in parallel; OSA OA figures covered by the owner's picture rule of 2026-12-10 | coordinator |

## TODO

- [x] Stream P: gehl2017 steps a-i (2026-12-12)
- [ ] Harness: merged-core seam check per optical connection + self-test (gehl2017 S1, chen2012a S2); crossing corridor test (chen2012a S3); heater-over-core rule (chen2012a S4); schematic viewBox outward rounding (D1466); `rotation=0` render option (gehl2017 fix report)
- [x] Harness: metal split and OPEN bridged by withheld netlist parts (D1465, D1467) (2026-12-13)
- [x] Stream Q: chen2012a steps a-i (2026-12-13)
- [x] Coordinator inspection of both (die compare, region figures, insets at their scale, schematic lane walk, electrical regions) (2026-12-13)
- [x] Audits (fidelity + structure + final) per chip; fix passes; coordinator acceptance (2026-12-13)
- [x] Hugging Face publish + verify, both chips (2026-12-13)
- [x] Atlas commit + deploy; gdsjam PR merged + web-v0.3.14; live checks on both sites (2026-12-13)
- [ ] Owner review of the live chips
- [x] Learnings recorded, skill wave-sizing table and pitfalls updated (2026-12-13)

## Learnings

- Audits keep finding real errors after RUN PASS: gehl2017 passed every check with the metal misread; the fidelity
  audit and then the final audit (inset (b) leads) each found a high item. Final re-audits are worth their cost.
- A route the picture does not show is withheld, not drawn as an assumed path; the harness now keeps such nets
  connected through withheld parts (D1465, D1467), with self-tests showing the same geometry without the withheld part
  still fails.
- Assumed widths where the picture resolves them (chen2012a leads) and off-grid coordinates (1 nm seam gaps on both
  chips) are generic failure classes; both are in the skill pitfalls now.
- Decision-id ranges collide with the literature stream; check DevLog-007's latest range before reserving.

## Progress log

- 2026-12-12: skill and DevLog-023/024/028 read; candidates picked (D1460); pictures viewed (gehl2017 Fig. 1a:
  packaged die under red light, triangular delay array, both star couplers and the two pad rows visible, switchbacks
  unresolved; chen2012a Fig. 2a: 8 x 8 mm die, 16 crossover lines rising in 8 staircase groups, 1x8 trees at the
  bottom, wide bus fans to pad rows along the top and right edges, left and bottom optical I/O); streams P and Q
  launched.
- 2026-12-12: stream P done, slug `gehl2017-si-awg-1ghz`: RUN PASS (checks all 0, LVS strict 0 errors, negtests 16/16,
  selftest 105, lyp, preview), build_pic_layouts 8 chips; 292 cells, 348 instances (324 drawn, 24 withheld: 22 edge
  couplers and their I/O routes not visible on Fig. 1a, still connected in netlist and schematic; dashed pad-row
  outlines; fine stripe pattern by the top pads), 234 netlist connections, 37 nets; stated counts 35 / 70 / 2 / 22 / 11
  match. Scale 22.22 um/px [21.71-22.73] from the 17.4 cm longest path (p.5); the 2 mm bar reads 20.83 (6 % lower),
  rejected by an arm-pitch floor. dL 4654 um, FSR 15-18 GHz for n_g 3.6-4.2. Coordinator viewed die compare, insets b
  and c at their scale, top pad region x4: floorplan, phase shifter and star coupler on the picture; but the picture
  shows bright V-shaped metal wedges from each pad row to the column edges and bright rims down both column edges,
  while the build runs the 35 signal traces vertically through the column interior (no vertical lines visible there)
  and calls the rims ground traces. Sent with the scale conflict, inset (d) width and arm numbering to the fidelity
  audit; structure audit launched in parallel.
- 2026-12-13: gehl2017 structure audit (`DevLog/audits/2026-12-12-gehl2017-si-awg-1ghz-structure-audit.md`): two
  builds byte-identical, XOR 0; checks 0, selftest 105, LVS strict 0, lyp check, negtests 16/16; own negtests 15/16
  caught by checks (arm block-name swap caught only by the LVS export). Findings: S1 medium, 1-2 nm gaps at angled
  star-coupler seams that the checks miss (merged core 7 polygons, 13 of 70 seams; fix: extend routes 5 nm into the
  star ports; harness gap: merged-core contact per optical connection, with a self-test case); S2 low, route bend floor
  6 um although routes are drawn at 20 um (set 20, switchback exception 6 um with reason); S3 low, block-name swap
  (optional conn rule); S4 low, add single-via break, pass deletion and port-definition shift negtests; S5 low, negtest g
  loads the GDS twice (kfactory name-conflict message). All go into the fix pass; the harness check is coordinator work.
- 2026-12-13: stream Q done, slug `chen2012a-si-8x8-switch`: RUN PASS (build 1 s, checks 47 s all 0, LVS strict 0
  errors, negtests 12/12, selftest 105, lyp, preview), build_pic_layouts 9 chips; 382 cells, 3844 instances in 245
  blocks (2000 waveguide pieces, 784 crossings, 256 transitions, 226 pads, 226 traces, 224 heaters, 112 MZI cells, 16
  edge couplers), 0 withheld, 226 nets, 246 schematic views (root + 245; the builder's report said 218) all at or above the pane label targets. Stated counts 112 /
  224 / 2 / 8 / 8 match; crossings per path 0-49, sum 1568 = 2 x 784. Scale 3.1225 um/px [3.118-3.127] from 60
  network verticals at the stated 80 um pitch; die 8 mm a weak check; residual offsets up to about 30 um (no rigid
  fit). Trench windows and substrate-removal lobes drawn from Fig. 2(c). Coordinator viewed die compare, Fig. 2(c) cell
  compare and the top-right region x3: topology, crossover staircase, bus wedges, pad rows and the switch cell on the
  picture; but (1) the picture resolves the bus wires as bars about 5 px (about 15 um) wide while all wires are drawn
  2 um `[assumed]`; (2) large U-loops drawn left of the input units where the picture shows only faint dots; (3) a dense
  comb of vertical lines beside the Fig. 2(c) cell where the close-up shows one line. Sent with the builder's open
  points to the fidelity audit; structure audit launched with a whole-die merged-core seam count (gehl2017 S1) and the
  6 um crossing-to-bar gap the builder reported.
- 2026-12-13: gehl2017 fidelity audit (`DevLog/audits/2026-12-12-gehl2017-si-awg-1ghz-fidelity-audit.md`): 3 high, 3
  medium, 6 low. Scale 22.22 um/px upheld (bar is a 96.0 px raster rectangle, no vector overlay; pass grid 17 x 12.06 um
  = 9.229 px x 22.21; arm-pitch floor corrected to 21.02). F1 no vertical metal in the column interior or the dark
  triangles between the wedges; F2 column rims not resolved as metal; F3 pad-width risers and filled wedges to draw as
  measured, "fine comb" entry wrong; F4 picture tilted about 0.47 deg; F5 shortest switchback 126 um per inset (d); F6
  input lane band 8-10 px left of the drawn lanes; F7-F12 low (lead offsets, scale notes, numbering locators, curved
  star fans, schematic edge-coupler block, manifest text). Coordinator confirmed F1-F3 on `top_wedge_raw_6x.png` and
  F6 on `cmp_left_lanes_5x.png`; all accepted (D1461). Fix pass launched with F1-F12 and S1, S2, S4, S5.
- 2026-12-13: owner asked whether earlier reconstructions carry confidence scores per aspect ("Maybe we should start
  having such eval"). Answer from inspection: no aggregate score; the ingredients exist (evidence tags, conf L / I with
  bbox_px, scale intervals, stated counts, LVS match classes, audit findings in prose). Proposed a scorecard module
  (provenance mix, placement error, scale, electrical coverage, chain continuity, counts, audit status; pixel
  similarity per region as a second step); waiting for the owner's go.
- 2026-12-13: chen2012a structure audit (`DevLog/audits/2026-12-13-chen2012a-si-8x8-switch-structure-audit.md`): builds
  byte-identical, XOR 0; checks 0, selftest 105, LVS strict 0, negtests 12/12; 0 high, 2 medium, 6 low. S1 70 core
  gaps of 1 nm in the network (merged core 73 polygons, 3 expected; plan coordinates off the 1 nm grid), fix by
  snapping in `blocks/plan.py`; S2 harness: a gap under 10 nm at a port face passes conn, optical and ports (same class
  as gehl2017 S1), fix a per-node seam test on the merged core, self-test first; S3 the 6 um crossing-to-bar is not a
  real gap (a 6 um guide turning inside the 10.6 um crossing box is geometrically a plus), but a filled blob also
  passes; optional straight-through corridor test; S4 a heater moved 2.5 um off its arm passes (optional HEATER over
  core rule); S5 `bends.smooth.cells` misses `mzi_1x2`; S6 view count 246 not 218 (corrected above); S7 pad names cite
  heater ids (plain words); S8 add cut-line, bus-short and seam negtests. Chip items go into the chen2012a fix pass
  after its fidelity audit; harness items S2 (both chips), S3 corridor and S4 heater rule are coordinator work after the
  fix passes.
- 2026-12-13: chen2012a fidelity audit (`DevLog/audits/2026-12-13-chen2012a-si-8x8-switch-fidelity-audit.md`): 1 high,
  6 medium, rest low. Counts, 64 paths, 80 um pitch, W 6 um, heater separation, left wedge (0-3 px) and verticals
  (at most 6 px) pass. F1 pad leads about 30 um wide (bars at 20.08 px pitch, 9.0-9.7 px wide), drawn 2 um assumed;
  F2 unit heater leads 5.2-6.1 um on Fig. 2(c); F3 Fig. 2(c) is an output-unit cell, compared against the wrong side;
  F4 I6 / I7 to O8 joints are plain corners on Fig. 2(d), I1-I5 loops only an estimate; F5 transitions about 25 um,
  not 137 um; F6 transition profile concave; F7 bright film over the unit arrays without a withheld entry; F8-F14 low
  (ground route widths, bottom bus 6-11 px north, rotation vs mirror unresolvable, residuals accepted, loop shape,
  coined names, heater placement in unit views). Far-left U-loops supported (faint dots on the loop apexes within
  2-5 px; Fig. 2(b) shows them). Coordinator confirmed F1 on `c1_topright_pads.png` and looked at the Fig. 2(a) joint
  crops (not resolved; F4 rests on Fig. 2(d), the fix pass re-measures it). All accepted (D1462); fix pass launched
  with F1-F14 and S1, S5, S7, S8.
- 2026-12-13: chen2012a fix pass done: RUN PASS (logs `run_*_20261213-005526.log`: checks all 0, smooth check 123
  cells incl. `mzi_1x2`, LVS strict 0 with 3844 exact, negtests 14/14 incl. new bus cut and bus short), 385 cells,
  357 blocks / 358 schematic views, build_pic_layouts 9 chips valid. Merged core 3 polygons with no grow (also at 1-10
  nm grow), 0 edge pairs under 50 nm. Fixed: S1 grid snap at the source (wg snap tolerance 0.5 nm, raises off grid);
  F1 pad leads 28 um (duty 0.40-0.55 = 25-34 um), bus pitch 3.85 um from fits 3.74-3.92, bundle wire width 2 um stays
  assumed; F2 heater leads 5.5 um; F3 Fig. 2(c) compared against the output-unit cell; F4 I6 / I7 to O8 plain corners
  per Fig. 2(d), I1-I5 loops tagged estimate; F5 25 um row-start and vertical-end transitions; F6 concave exponential
  profile, but L = 200 um, not the audit's 40-50 um (fits 120-2000 um depending on reading; the audit's 60 % at 44 um
  not reproduced, read 0.38-0.45), recorded as poorly constrained; F7 film withheld with extents; F8 ground routes 25 um
  from measured points; F9 bottom bus north edge 2019.7 px (median of 27 columns, not 2022); F12 loop as two Euler
  turns fitted to Fig. 2(f) (radii 10.2 and 14.8 um, rms 1.7 um); F13 / S7 plain names; F14 heaters grouped with their
  cells; S5, S8. Published names moved to `_20261213` (nothing uploaded). Open, recorded in params.md: bundle-wire edge
  offset 5.5-7.6 px unresolved; Fig. 2(d) vertical ends about 54 um south of the drawn ones; transition L. Coordinator
  viewed top-right pads x4 (leads now match the bars), the Fig. 2(c) output cell and the Fig. 2(f) loop (close match):
  accepted for owner review pending the harness seam / corridor / heater checks.
- 2026-12-13: gehl2017 fix pass done: RUN PASS (`run_*_20261213-012210.log`: checks all 0, LVS strict 0 with 324
  exact / 23 withheld, negtests 19/19), 9 chips valid. rotation_deg 0.47 and everything re-measured in the aligned
  frame (rows rms 0.119 px); scale 22.19 um/px [21.69-22.70], bar kept as a 6.1 % conflict; dL 4636 um, FSR 17.5 GHz
  at n_g 3.7; shortest switchback 126.3 um per inset (d); input lanes and star at the measured band (x 285.4 px);
  curved Euler star fans match inset (c); merged core 1 polygon, all 70 star seams overlap 5 nm; route bend floor
  20 um with the 6 um switchback exception; negtests q / r / s added. Metal: column interior and dark triangles cleared,
  four wedges and pad-width risers drawn from measured edges; but the row-to-wedge tracks (35) were drawn as assumed
  column-edge paths, which inset (d) contradicts at the bottom-right corner, and the two ground traces on an assumed
  second metal level. Coordinator viewed die compare and top wedges x4 (measured metal matches); ruled D1464: withhold
  the unresolved route geometry, keep the nets connected; sent back to the same agent.
- 2026-12-13: owner go for release overnight (D1463). Literature stream had taken D1420-D1439 (DevLog-007); this
  DevLog moved to D1460-D1479. chen2012a final re-audit launched.
- 2026-12-13: gehl2017 agent stopped on D1464: the metal split rule had no way to keep a net across a withheld part
  (`net_joins` demands drawn metal, `parent_port` is optical only); publication names set to `_20261213`, geometry
  unchanged. Coordinator added the bridge rule (D1465) and sent the agent back to withhold the routes.
- 2026-12-13: chen2012a final re-audit (`DevLog/audits/2026-12-13-chen2012a-si-8x8-switch-final-audit.md`): verdict
  publish, no high or medium. Every fix verified on other instances than the fix pass used; checks 0, LVS strict 0
  (3844 exact, 226 nets), negtests 14/14, scratch rebuild byte-identical, core 3 polygons, metal 226 islands one per
  net, smallest metal gap 1.85 um, names `_20261213`, text clean. Low: R1 params text 24.8 um, R2 checks.yaml comment,
  R3 schematic views merge each heater's ground and signal ends into one wire to the pad block (ground blocks nested in
  the pad blocks). R3 changes the manifest, so done before staging with R1 and R2 (owner rule: schematic connected end
  to end); sent to the chen2012a agent.
- 2026-12-13: gehl2017 withholding done (D1464): 35 signal lines `sigline_aNN` and the two ground traces withheld with
  specific reasons; column-edge tracks, ground bus and the assumed second metal level (VIA2 / M3) removed; drawn:
  pads, risers, four wedges with per-pad sectors, shifter cells, row runs ending at the column edge with ports and
  labels. RUN PASS (`run_*_20261213-013626.log`): checks all 0, metal info "37 nets on 2+ islands bridged by 37
  withheld netlist parts", LVS strict 394 exact / 60 withheld / 0 errors, negtests 19/19 (cut run, deleted run, riser
  label swap retargeted), 454 instances, 37 nets, 516 manifest connections, 9 chips valid. Coordinator viewed the
  bottom wedges x4 (wedges and pads on the picture, nothing along the column edges). Final re-audit launched.
- 2026-12-13: chen2012a R1-R3 done: RUN PASS (`run_*_20261213-014012.log`, checks 0, LVS strict 0 with 3844 exact,
  negtests 14/14), 358 views, minimum pane fit 9.0 / 7.2 px; coordinator viewed the I1 unit pane (legible, flat) and
  ruled D1466. Staged (`publish stage --date 2026-12-13`); names absent on Hugging Face before upload (404). Hugging
  Face jwt625/gdsii commit 4f1ac586 (client read timeout after the push), `publish verify` OK: gds 847794 B 0a9ceb81...,
  lvs.json 6947583 B 38322917..., lyp 4316 B 503696d6....
- 2026-12-13: gehl2017 final re-audit (`DevLog/audits/2026-12-13-gehl2017-si-awg-1ghz-final-audit.md`): publish after
  fixes. Holds: checks 0 (37 bridged, 0 splits), selftest 108, LVS strict 0, negtests 19/19, rebuild byte-identical,
  core one piece, 35/35 arms and every heater end connected, no metal in the column, triangles or column edges, insets
  c-e match, risers on the edge pairs, text clean. R1 high: inset (b) shows both leads 12.6 um wide running 33 um south
  out of the window, layout draws 3.2 um stubs with the row runs leaving inside the window (coordinator confirmed on
  `inset_b_ps_a16.png`); R2 medium: two breaks pass every check (riser cut near the wedge inside the broad
  floating_metal_allow box; a sector deleted to its stub), fix by sector ports, a narrower allow box and two negtests;
  R3 medium: block text says which pad row each arm set reaches, wrong for 18 of 35 arms; R4-R7 low (top-left wedge
  base 2.3-2.5 px off, arm views merge signal and ground, stale params text, port jargon). All sent to the gehl2017
  agent before staging (R5 changes the manifest).
- 2026-12-13: gdsjam branch `feat/examples-chen2012a-gehl2017` (from main 0d8be9b), local commit 6180c01 with the
  chen2012a entry (examples.ts, EXAMPLES_README.md, exampleTree test id, preview = atlas layout.png, root README
  examples row); biome clean, pnpm check 0 / 0, 695 tests pass, build; headless vite preview `?example=` 3844/3844
  components matched, 11 layers styled, 0 console errors. Not pushed: gehl2017 added after its upload. Known: the
  published chen2012a manifest title reads "Chen et al. 2012" (two authors: L. Chen and Y.-K. Chen; chip.yaml and the
  gdsjam text say "Chen and Chen"); fix at the next republish, the file on Hugging Face is not overwritten.
- 2026-12-13: gehl2017 R2-R7 done (sector neck ports, 35 narrow bridge allow boxes, negtests t / u for the two
  audit breaks, block text from the pad map, wedge bases re-measured, top-level ground block so arm views show two
  wires, params and plain text): RUN PASS (`run_*_20261213-015729.log`, negtests 21/21). R1 stopped on a second
  harness gap: the OPEN rule did not use the withheld bridge, so leads and runs ending at withheld joints would be OPEN
  (an allowlist would hide negtest l). Coordinator extended the rule (D1467) and sent the agent back for R1.
- 2026-12-13: regression run of the published chips on the changed harness: liu2023, murakowski2024, rombouts2024,
  poet-800g, hu2025a, rizzo2023 CHECKS PASS, all classes 0; the bridge rule fires on none of them (no withheld
  electrical connection with `net:`), so their results are unchanged; infinera-1p6t has no local GDS (built in its
  own project).
- 2026-12-13: gehl2017 R1 done: leads 12.6 um wide to 33 um from the core (inset (b)), signal left / ground right;
  row runs start 2 um beyond the inset window; 70 lead-to-run joints withheld (same nets); rows 0 and 34 leads 19 um,
  2 um short of the wedge base (assumed, D1467). Net labels moved to the top cell (a label held by the pad block on
  shifter metal read as an unlabelled short), so the nets are now `sig_aNN`, `gnd_lo`, `gnd_hi`. Ground schematic
  block split in four halves (pane fits 9.2-9.3 px). Negtest l (run deleted) now caught as a metal split. RUN PASS
  (`run_*_20261213-021329.log`): checks 0, metal info "37 nets bridged by 107 withheld parts; 210 terminals ending at a
  withheld part not counted as OPEN", LVS strict 394 exact / 130 withheld / 0 errors, negtests 21/21; 363 cells, 524
  components, 586 manifest connections. Coordinator viewed inset (b) at arm 16 (leads leave the window as on the
  inset; slab, contacts, bridge and U trace coincide) and the context crop (runs start outside the window); reran the
  full runner (RUN PASS `run_*_20261213-021525.log`); renamed two ambiguous names for ruff (`I`, `O`), GDS and netlist
  byte-identical after. Accepted.
- 2026-12-13: gehl2017 staged; names absent on Hugging Face before upload (404). Hugging Face jwt625/gdsii commit
  d0ab7d5a, `publish verify` OK: gds 2763382 B 4d48ef97..., lvs.json 950042 B d86a8772..., lyp 3096 B e63baea1....
  chen2012a verify re-run OK after the harness changes.
- 2026-12-13: atlas: `gdsjam_example_id` set for both chips, pic_layouts.json rebuilt (9 chips, `--check` valid), chips
  vitest 4 pass, layout tests 71 pass, ruff clean on pic_layouts, hygiene scan of the 60 text files to commit clean (no
  local paths, personal data or emoji). gdsjam phase 2 (gehl2017 entry, PR, merge, release web-v0.3.14, live checks)
  delegated.
- 2026-12-13: atlas commit 45d9c8c pushed to main (64 files); GitHub Pages deploy run 49097629503 success. Live
  checks: pic_layouts.json lists 9 chips with both gdsjam ids and the `_20261213` Hugging Face URLs; layout.png and
  micrograph.jpg 200 for both; headless Chips tab (service workers blocked) gehl2017 LVS 394/524, chen2012a 3844/3844,
  0 console errors each; coordinator viewed both screenshots (tree, schematic, layout, layer panel and minimap render).
- 2026-12-13: gdsjam PR #95 (`feat/examples-chen2012a-gehl2017`, commits 6180c01 chen2012a, 7162149 gehl2017; CI
  lint-and-typecheck pass; pnpm check 0/0, 696 tests pass, build ok) merged as cc7f13b; release web-v0.3.14
  (New: the two reconstructions; Changes / Fixes: none); deploy run 49098030189 success 2026-12-13T10:26:13Z. Live:
  version.json v0.3.14 cc7f13b; bundle names the six files; previews 200; headless `?example=` chen2012a 3844/3844
  components, 4448/4448 connections, gehl2017 394/524 (130 schematic-only = withheld), 317/586 connections, 0
  warnings, 0 console errors, footer v0.3.14; coordinator viewed both screenshots. Emoji attribution line removed from
  the PR description (no-emoji rule). Known for the next republish: the chen2012a manifest title reads "Chen et al.
  2012" (two authors; chip.yaml and the gdsjam text say "Chen and Chen").
