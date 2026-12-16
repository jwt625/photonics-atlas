# DevLog-039: doerr2015 silicon DQPSK receiver and rizzo2023 transmitter layout reconstructions

Created 2026-12-15. Decision range reserved: D1620-D1639 (above DevLog-038's D1600-D1619; the literature stream of
day 232 takes D1640-D1659).

## Request (2026-12-15, Wentao)

"follow the skills and run today's cache and ingestion and two new PIC reconstructions."

## Scope

Two chips through the `pic-layout-reconstruct` skill: steps a-i, two fresh-context audits per chip (step j), fix passes,
final re-audit, scorecard (step j2), publish (step k; a queue run is the owner's go to publish, owner 2026-12-13).

Queue state: 13 chips built. The two left in the queue of DevLog-024 / -031 / -036 are taken here; the candidate queue is
empty after this run.

| Chip | Slug | Source | Picture | Why |
|---|---|---|---|---|
| Dual-polarization DQPSK receiver (Bell Labs), shown in Doerr, "Silicon photonic integration in telecommunications", Front. Phys. 3:37 (2015), doi 10.3389/fphy.2015.00037 | `doerr2015-si-dqpsk-rx` | `references/doerr2015/` (16 p) | Fig. 18 p9, `img_p09_1.png` 2835 x 1837 (block schematic above, die photograph about 2523 x 1131 px below, 4.2 x 2.0 mm arrows, about 1.7 um/px; die text mirrored) | rank 11: 2D grating coupler, four-stage polarization controller, 2 delay interferometers, 8 photodiodes, 32 pads, all leads visible |
| Rizzo et al., "Massively scalable Kerr comb-driven silicon photonic link", Nat. Photonics 17, 781-790 (2023), transmitter die | `rizzo2023-kerr-dwdm-tx` | `references/rizzo2023/` (17 p) | Fig. 3d p5, `img_p05_4.png` 1524 x 420 (4.15 x 1.1 mm arrows, about 2.7 um/px); close-ups in the other Fig. 3 panels | second die of the CC BY paper whose receiver is built: 32 microdisk modulators in 4 banks, 2-stage (de)interleavers, 96 d.c. pads |

## Plan

- Stream V (agent): doerr2015, steps a-i.
- Stream W (agent): rizzo2023 transmitter, steps a-i (cell families and lessons of the built receiver reused).
- Coordinator: inspection of each step's outputs, then two fresh-context audits per chip (fidelity, structure), fix
  passes (budget two), final re-audit, scorecard, publish, DevLog close-out.
- Constraints for both agents: harness, CONVENTIONS.md, the skill and the other chips are not edited; `references/`, `data/`
  and the literature runs in tmux `lit_*_d232` are not touched; no commits, uploads or PRs; no servers, no `open`.

## Decisions

| id | decision | by |
|---|---|---|
| D1629 | rizzo2023 transmitter scorecard audit ([report](audits/2026-12-16-rizzo2023-kerr-dwdm-tx-scorecard-audit.md)): 7 of 7 agree with the rubric as written. The sentence on rejected values from D1626 was too broad (it would move the rizzo2023 receiver and liu2023 down); the auditor's wording replaces it: a conflict needs a value drawn or located on this picture, close-up bars do not count, two agreeing lines with one along the conflicting direction outweigh one statement. Result: transmitter scale 5 (overall 3.7 -> 4.0), other 14 chips unchanged; receiver note and one basis line added. Both readings are above the 3.0 gate | coordinator |
| D1628 | rizzo2023 transmitter accepted on the final re-audit ([report](audits/2026-12-16-rizzo2023-kerr-dwdm-tx-final-audit.md): 0 high, 0 medium, 4 low): 88 d.c. and 64 RF pads, 152 nets, 44 heaters and 32 lanes re-derived and right. N1-N4 fixed before publishing; the modulator lower metal that can be deleted unseen stays on the deferred harness list. Publication date 2026-12-16 | coordinator |
| D1627 | doerr2015 schematic: 30 of 58 electrical links were drawn solid like waveguides in gdsjam (marked optical in the drawing netlist to get left-to-right routing). Found when the gdsjam example was loaded, after the Hugging Face upload; the final audit had been asked and answered wrongly, and the coordinator did not look in gdsjam before uploading. Fix: harness hint that routes an electrical link left to right while it stays electrical, guard on link kinds, republished under 2026-12-16; the 2026-12-15 files stay on Hugging Face, superseded and unlinked. Skill: the local gdsjam look comes before the upload | coordinator |
| D1626 | doerr2015 scorecard audit ([report](audits/2026-12-16-doerr2015-si-dqpsk-rx-scorecard-audit.md)): 7 of 7 scores agree, overall 3.7, above the 3.0 gate. Four notes and six basis lines corrected. Rubric clarified: a rejected stated value still counts as a conflict; two one-sided bounds from one statement are one line; assumed contact dimensions are "a few widths assumed" (no other score changes). A mirrored region with a known offset left as is counts as placed by symmetry (3). The rounding dependence of the scale window is written into scale.yaml and params.md | coordinator |
| D1625 | doerr2015 accepted on the final re-audit ([report](audits/2026-12-15-doerr2015-si-dqpsk-rx-final-audit.md): 0 high, 1 medium, 5 low). N1 (the drawing netlist can drift from the netlist unseen) gets a build guard and a negative case; N3, N5, N6 text corrected, N4 label "PCF" spelled out; geometry frozen, no further audit. N2 (wire along a box edge) and the pad names struck by wires join the deferred router list | coordinator |
| D1624 | Owner 2026-12-15: "follow last night and go end to end. Update skill as needed." The queue run includes the gdsjam examples PR merge and the web release; written into the skill (step k). Added: "unless the rubric eval is below 3": scorecard audited before any upload; a chip with an overall score below 3.0 is held and reported | Wentao |
| D1623 | Harness: cut cores at seams become a finding (both structure audits: 1-9 nm cuts pass every class), negative-test shifts work for integer arguments, 1e-6 tolerance on the schematic view box test. One agent, self-test cases first; the other deferred items stay deferred | coordinator, from audits |
| D1622 | rizzo2023 transmitter fix pass from both audits ([fidelity](audits/2026-12-15-rizzo2023-kerr-dwdm-tx-fidelity-audit.md): 0 high, 4 medium, 6 low; [structure](audits/2026-12-15-rizzo2023-kerr-dwdm-tx-structure-audit.md): 0 high, 4 medium, 6 low). Topology, all 86 d.c. traces, 32 lanes and 12 phase shifters re-derived independently and right. 96 wirebonds stated against 88 pads on the picture: Fig. 3c shows the same die bonded at 88 positions, so 88 are drawn and the conflict is recorded | coordinator, from audits |
| D1621 | doerr2015 fix pass from both audits ([fidelity](audits/2026-12-15-doerr2015-si-dqpsk-rx-fidelity-audit.md): 1 high, 4 medium, 5 low; [structure](audits/2026-12-15-doerr2015-si-dqpsk-rx-structure-audit.md): 1 high, 3 medium, 4 low). Coordinator confirmed F1 on an 8x crop and on ECOC 2010 Fig. 4 ("Bias pad" = pad 1): the upper capacitor plate is one piece joining the probe ground pads 2, 4, 5, 7, the slot is in the lower metal, whose two plates are fed by pads 1 and 8. S1: eight 1 nm cuts in the core at 45 degree ports that every check passed. S2: photodiode pairs in series, so one contact plan is swapped. All other findings accepted. The harness has no check for cut cores at seams (deferred list); a scan of the other 12 chips with local outputs found no such cut | coordinator, from audits |
| D1620 | Last two of the queue: doerr2015 and the rizzo2023 transmitter, built in parallel; both figures CC BY as printed | coordinator |

## TODO

- [x] Stream V: doerr2015 steps a-i
- [x] Stream W: rizzo2023 transmitter steps a-i
- [x] Coordinator inspection of both
- [x] Audits (fidelity + structure) per chip; fix passes; final re-audit; acceptance
- [x] Scorecards (step j2): written, calibrated, audited
- [x] Hugging Face publish + verify, atlas commit + deploy, gdsjam PR merged + web-v0.3.22
- [x] Learnings recorded, skill wave-sizing table updated

## Progress log

- 2026-12-15 22:15: skills, DevLog-024 and DevLog-036 read; candidates picked (D1620); both pictures viewed.
- 2026-12-15 22:44: stream V done, slug `doerr2015-si-dqpsk-rx`: RUN PASS (53 cells, 137 components, checks 0 in 9 classes, LVS strict 135
  exact / 2 withheld, nets 27 / 27, negative tests 14 / 14, two builds XOR 0). Topology and stated values come from the original paper, Doerr
  and Chen, ECOC 2010 (cached as doerr2010a), which shows the same photograph. Scale 1.75 um/px [1.73-1.77]. Coordinator viewed the full-die
  compare and the photodiode region: outlines on the picture. Open for the audits: the lower capacitor plate runs under pads 2, 4, 5, 7 and
  is on a layer the checks do not treat as a conductor; second die text line withheld. Fidelity and structure audits launched.
- 2026-12-15 22:54: both audits of doerr2015 done: lanes, crossing, folds, heaters and scale confirmed; bias network wrong and core cut at eight
  seams; fix pass launched (D1621). Scan of the other 12 chips for gaps under 6 nm between separate core pieces: none.
- 2026-12-15 23:17: stream W done, slug `rizzo2023-kerr-dwdm-tx`: RUN PASS (222 cells, 422 components, 251 connections, checks 0 in 9 classes,
  LVS strict 421 exact / 1 withheld, nets 150 / 150, negative tests 22 / 22, two builds XOR 0). Scale 2.718 um/px [2.704-2.728]. 32
  modulators, 6 ring-assisted interferometers, 12 phase shifters, 8 edge couplers, 88 d.c. pads drawn against 96 stated wirebonds, 86 d.c.
  traces, three fill classes. Coordinator viewed the full die, the right-hand interleavers, the modulator and interleaver close-ups:
  all on the picture. The interleaver close-up shows the ring that the receiver chip withholds: the receiver's withheld ring can be drawn
  from it (follow-up, not this run). Audits launched.
- 2026-12-15 23:33: both audits of the transmitter done, no high finding; fix pass launched (D1622); harness agent launched (D1623).
- 2026-12-15 23:45: harness change in (D1623): core pieces facing each other across a gap up to 10 nm are a finding of the waveguide class;
  negative-test shifts work for integer arguments; view-box test tolerance 1e-6. Self-test 143 cases pass (was 135), 75 harness tests pass
  (was 72), 12 chips with local outputs 0 findings before and after; the detector finds exactly the eight cuts of the first doerr2015 build.
- 2026-12-15 23:48: doerr2015 fix pass 1 done (builder report): 57 cells, 142 components, 148 connections, LVS strict 141 exact / 1 withheld
  (neighbour die arc), nets 25 / 25, negative tests 17 / 17, two builds XOR 0. Coordinator viewed the capacitor and photodiode region: one
  upper plate, slot in the lower metal only, leads and pads on the picture. Final re-audit launched.
- 2026-12-15 23:58: final re-audit of doerr2015: accept (D1625); last small fixes and the scorecard dispatched.
- 2026-12-15 23:59: doerr2015 last fixes in, GDS byte-identical (sha256 3cc67e64...), build guard on the drawing netlist, negative tests 17 / 17 and 6 guards.
- 2026-12-16 00:05: doerr2015 scorecard 3.7, audited (D1626); run all PASS; published on Hugging Face (`jwt625/gdsii` commit cc14cab; GDS 3cc67e64...,
  LVS manifest 59e1b02f..., layer file 24752c97...), `publish verify` OK on all three.
- 2026-12-16 00:25: rizzo2023 transmitter fix pass 1 done (builder report): 223 cells, 422 components, 432 connections, nets 152 / 152, LVS strict 421
  exact / 1 withheld, negative tests 26 / 26, two builds equal. Coordinator viewed the bank-B hook, the modulator and the schematic views: geometry on
  the picture; in the pad views about 100 wires end beside their port box (harness limit), to be fixed before publishing with an opt-in port
  width, together with dashed electrical wires in the harness PNGs. Final re-audit of the geometry launched.
- 2026-12-16 00:38: harness: `route: flow` for electrical links, opt-in `fit_ports`, dashed electrical wires in PNGs, export warning for wire ends off their box;
  86 harness tests, self-test 143, manifests of the 13 other chips with a netlist unchanged. doerr2015 looked at in a local gdsjam build before the upload
  (root and 7 block views, 141 / 142, electrical wires dashed), then published as 20261216 (`jwt625/gdsii` commit 709c8f6; GDS 3cc67e64..., LVS manifest
  7e85aa35..., layer file 24752c97...), `publish verify` OK. The 20261215 files are superseded.
- 2026-12-16 00:44: rizzo2023 transmitter last fixes in (223 cells, 422 components, 432 connections, 152 nets, LVS strict 421 exact / 1 withheld,
  wire ends off their box 100 -> 0, negative tests 26 / 26, two builds equal); looked at in a local gdsjam (root and 5 views, 421 / 422);
  published as 20261216 (`jwt625/gdsii` commit 0da3205; GDS 3e8009e5..., LVS manifest 4eaea762..., layer file 01e2baf4...), `publish verify` OK.
  Scorecards 3.7 and 4.0. Atlas: 15 chips valid, harness self-test 143, 86 harness tests, app build ok, 728 app tests.
- 2026-12-16 00:57: live. Atlas commit fd9484b, deploy run 49756667712: 313 files compared with the deploy artifact, 300 equal, the 13 HTML pages +1481
  bytes each (Cloudflare script), none empty (this also covers the day-232 data); both chips load in the Chips tab (141 / 142, 421 / 422), 0
  console errors. gdsjam PR 102 merged (f225665), release web-v0.3.22, deploy run 49757445623: 133 files equal (index.html on the second fetch), both
  `?example=` pages load, 0 console errors. Branch and worktree removed.

## Deferred

- Schematic router: wires through boxes or along box edges (doerr2015 root, rizzo2023 de-interleaver stage 1), `at` hints ignored in nested views,
  pad names struck by bottom wires.
- Checks: deleted lower metal / ring contacts of a modulator pass unseen; passive conductor plates need a floating-metal exception; capacitor plates
  in the heater contact check; `stated_counts` has no field for a stated value that conflicts with the picture; `negtest.rewire` leaves an orphan top cell.
- The list of DevLog-036 stays open.
- The interleaver close-up of the rizzo2023 transmitter shows the ring that the published receiver withholds: the receiver can be completed from it.
- New candidate survey: the queue is empty.
- gdsjam: the gallery hover card prints the whole details text and runs off the bottom of a 1000 px high window for the longest texts (about 1800 characters).
