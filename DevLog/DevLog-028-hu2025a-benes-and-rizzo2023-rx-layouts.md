# DevLog-028: hu2025a 64x64 MEMS Benes switch and rizzo2023 Kerr-comb DWDM receiver layout reconstructions

Created 2026-12-11. Decision range reserved: D1380-D1399.

## Request (2026-12-11, Wentao)

"read the layout reconstruction skill, and work on two more PICs in the queue."

## Scope

Two chips through the `pic-layout-reconstruct` skill, steps a-i (build, checks, negative tests, LVS export, `.lyp`,
preview, chip.yaml), then fresh-context audits (step j) and one fix pass. Publish (step k: Hugging Face upload, gdsjam
examples PR, release) only after the coordinator's acceptance and the owner's go (as in DevLog-027).

Queue state: built so far infinera-1p6t, eo/liu2023, murakowski2024, rombouts2024, poet-800g-2xfr4-rx. Next two by the
completeness re-review (DevLog-024, table "Candidate re-review"): hu2025a (22/24, rank 2) and rizzo2023 (19/24, rank 4;
its receiver named a runner-up in D1275). gehl2017 (19) and chen2012a (18) are OSA-restricted; the remaining POET dies
(400G Tx, 100G CWDM4 Tx) are owner adds without a paper.

| Chip | Slug (final at intake) | Source | Picture | Why |
|---|---|---|---|---|
| Hu et al., "Silicon photonic MEMS switches based on split waveguide crossings", Nat. Commun. 2025 (arXiv 2305.17366) | `hu2025a-mems-benes-switch` | `references/hu2025a/` (52 p incl. supplement) | Fig. 4a p25, `img_p25_1.png` panel about 1440 x 770 of 1489 x 1655, about 7 um/px, 10 mm / 5.3 mm arrows + 500 um bar | rank 2: 352 switch cells in 11 stages x 32, 1824 waveguide crossings stated (Supp. p42), every route traceable; parametric |
| Rizzo et al., "Massively scalable Kerr comb-driven silicon photonic link", Nat. Photon. 2023, receiver die | `rizzo2023-kerr-dwdm-rx` | `references/rizzo2023/` (17 p) | Fig. 6a p8, `img_p08_1.png` 1904 x 644, about 1.65 um/px, 3.1 x 1.1 mm arrows | rank 4, CC-BY 4.0: 2-stage RMZI de-interleaver, 4 banks x 8 add-drop rings + Ge PDs, 50 d.c. pads at 100 um pitch, dummy fill |

## Plan

- Stream M (agent): hu2025a, steps a-i.
- Stream N (agent): rizzo2023 receiver, steps a-i.
- Coordinator: inspection of each step's outputs (die compare, zoomed region figures, schematic lane walk); then two
  fresh-context audits per chip (fidelity, structure); one fix pass; DevLog close-out; owner review before publish.
- Constraints for both agents: harness (`pic_layouts/harness/`), CONVENTIONS.md, the skill and the other chips are not
  edited (harness changes are requested from the coordinator); `references/`, `data/` and the literature run in tmux
  `lit_ieee_d228` are not touched; no commits, uploads or PRs; no servers, no `open`.

## Decisions

| id | decision | by |
|---|---|---|
| D1387 | Owner go to release both chips overnight: "Carry both to release. I want to wake up and see them live on gdsjam and photonics atlas." Hugging Face upload + verify, atlas commit and deploy, gdsjam examples PR merged and released as the next `web-v*`, live checks; after the coordinator's inset-scale acceptance and fresh re-audits | owner |
| D1386 | rizzo2023 reopened (owner review): ring / photodiode and monitor cells rebuilt from the Fig. 6a insets at their own scales; dummy fill: at least two of the three fill classes drawn with their exclusion windows; acceptance D1385 withdrawn until then. Skill rule: insets compared at inset scale, fill classes drawn | owner |
| D1385 | rizzo2023 receiver accepted for owner review after the fix pass. De-interleaver reading kept: the hooked loop is the bottom MZI arm with its heater, the ring of each ring-assisted MZI is withheld (not visible; no second heater lead or pad), open question for the owner. Schematic bundle-label overlap (x2 / x3 on shared trunks) is a harness label-placement change, deferred | coordinator |
| D1384 | hu2025a fix pass: fidelity F1 (coupler-column loops + 4 outer couplers drawn) and F2 (ground field drawn from the Fig. 4d / 4b / S18b openings), both confirmed by the coordinator on the audit crops; F3-F11; structure S2-S5, S8-S11; Table 2 length fit (3 um straights, 600 nm fan sections) with per-path residuals | coordinator, from audits |
| D1383 | Harness gap from the hu2025a structure audit S1 (no check compares GDS port-to-port connectivity with netlist `connections`; a name swap of two fan routes or a crossing replaced by a pass-through passes LVS): deferred to one harness change together with the net-terminal check (D1364), applies to all chips; chip-level fixes S2-S11 go into the hu2025a fix pass | coordinator, from audit |
| D1382 | rizzo2023 fix pass: fidelity F1 (monitor tree: 1x2 MMI + 1x2 MMI per arm into a 4-segment Ge bar, all 5 monitors; confirmed by coordinator on the monitor inset and bank A crop), F2-F10, structure S1, S2, S4-S7; S3 deferred with the harness net-terminal check (D1364); S8 repo-level, not in scope | coordinator, from audits |
| D1381 | Harness (coordinator, from the rizzo2023 build): schematic `main()` skips views with an empty fit (crash on a block whose instances are all non-schematic); `render_preview.py` creates the output folder; selftest 68 pass, layout tests 69 pass | coordinator |
| D1380 | Next two from the queue: hu2025a and the rizzo2023 receiver (completeness ranks 2 and 4; the CC-BY receiver named in D1275); built in parallel | coordinator |

## TODO

- [x] Stream M: hu2025a steps a-i (2026-12-11)
- [x] Stream N: rizzo2023 receiver steps a-i (2026-12-11)
- [x] Coordinator inspection of both (die compare, 3-4x region figures, schematic lane walk, electrical regions)
- [x] Audits (fidelity + structure + final) per chip; fix passes; coordinator acceptance (2026-12-12)
- [ ] Harness: GDS port-connectivity compare in strict LVS + net-terminal check, all chips (deferred, D1383 / D1364)
- [x] Publish on owner go (D1387): HF, atlas deploy, gdsjam #92 / #93, web-v0.3.11 / v0.3.12 (2026-12-12)
- [ ] Owner review of the live chips

## Progress log

- 2026-12-11: skill and DevLog-023/024/027 read; candidates picked (D1380); pictures viewed (hu2025a Fig. 4a: 11
  stage columns x 32 cells, shuffles legible; rizzo2023 Fig. 6a: RMZI tree left, 4 bank rows x 8 rings with PD pad
  pairs, top and bottom pad rows, fill); streams M and N launched.

- 2026-12-11: stream N done, slug `rizzo2023-kerr-dwdm-rx`: RUN PASS (build, checks all 0, LVS strict 0 errors, negtests
  14/14, lyp, preview), build_pic_layouts --check 6 chips; 188 cells, 388 instances in 9 blocks (381 exact, 7 withheld:
  3 second de-interleaver heaters the picture does not show, fine metal fill, 3 logo emblems), 413 manifest
  connections, 113 nets labelled at both ends; stated counts 32 filters, 32 PDs, 8 couplers, 50 pads, 3 de-interleaver
  stages match; 1.594 um/px [1.590-1.598] from 100 um pad pitch and 127 um coupler pitch (die arrows only a cross-check,
  picture cropped inside the die); 32/32 lanes continuous; fill 11440 squares at measured centroids. Open from the
  build: inset scale bars disagree with the die by 1.44-1.53x; ring vs bottom arm of each stage; disk radius 3.0 um
  [2.7-4.2]. Coordinator viewed die compare, ring A3 x4, stage 2 x3: on the picture; bus-end structures and inset
  scales sent to the fidelity audit. Fidelity and structure audits launched. Harness fixes D1381.
- 2026-12-11: stream M done, slug `hu2025a-mems-benes-switch`: RUN PASS (build 3 s, checks 56 s all 0, LVS strict 0
  errors, negtests 9/9 in 117 s, lyp, preview), build_pic_layouts --check 7 chips; 287 cells, 6727 components (352
  switch cells, 1824 crossings, 128 grating couplers, 4416 waveguide pieces drawn; 7 withheld: ground metal field,
  coupler-column loop and its 4 outer couplers), 352 nets, 191 blocks / 192 schematic views, manifest 10.1 MB. Stated
  counts 352 / 1824 / 64 / 64 match; crossings as odd-even transposition lattices, 912 per half, per-path counts equal
  Supp. Table 2 Nc for all 64 paths; all 64 paths i -> i in the all-OFF state through netlist and GDS.
  7.25 um/px [7.20-7.30] from 80 um coupler pitch (arrows agree; 500 um bar reads 7.326, not used). Open from the build:
  3 um and 600 nm routing sections of Table 2 not placed (all 1.2 um); ridge slab not drawn (width not stated).
  Coordinator viewed die compare (aligned across all stages and shuffles), cell vs Fig. 4b, input fan x3; sent to the
  fidelity audit: the visible vertical line with a hairpin along the input coupler column (withheld as unresolved),
  cell pads vs Fig. 4b. Fidelity and structure audits launched.
- 2026-12-11: rizzo2023 structure audit done, no high: determinism byte-identical (XOR 0), checks / selftest 68 /
  negtests 14/14 / LVS check / lyp / build_pic_layouts pass; own negtests caught (via, label swaps, 1 um port shifts,
  deleted lead, 3 deg kink). Medium S1 kinks up to 2 deg pass (turn limit 2.29 deg at 5 um; set
  `bends.smooth.max_turn_deg: 1.2` + 2 deg negtest), S2 dc schematic view crowded (split into child blocks); low S3
  both-end net rename passes (known harness gap), S4-S8. Report
  `DevLog/audits/2026-12-11-rizzo2023-kerr-dwdm-rx-structure-audit.md`. Fix pass waits for the fidelity audit.
- 2026-12-11: rizzo2023 fidelity audit done: high F1 monitor photodiodes drawn as one split into a 2-input bar, the
  inset shows 1x2 MMI + 1x2 MMI per arm into a 4-segment Ge bar (Fig. 3d p.5 "Three-port 3 dB splitter"), input MMI
  about 20 px east of the picture; medium F2 "Analogue-monitor photodiode" label belongs to the bank-D bus monitor, F3
  ring of the ring-assisted MZI not represented; 6 low. Confirmed: scale (pad 1.5933, coupler 1.5949), inset bars are
  vector lines of one length labelled 10 and 20 um (the 1.45-1.52x mismatch is in the figure), 97.5 % of pink metal
  within 3 px of drawn metal (rest = withheld logo art), 7 lanes walked without breaks. Report
  `DevLog/audits/2026-12-11-rizzo2023-kerr-dwdm-rx-fidelity-audit.md`. Coordinator confirmed F1 on
  monitor_inset_3x_clahe and cmp_busmonA_s5; fix pass sent to stream N (D1382).
- 2026-12-11: hu2025a structure audit done, no high: builds byte-identical, manifest re-export identical (10147163 B),
  netlist_gen regenerates identically; checks 55.6 s, selftest 68, LVS check, lyp, build_pic_layouts pass; 6720 exact
  paths unique, largest polygon 2021 vertices; permutation computed with assertions; drawn crossing counts equal Supp.
  Table 2 Nc on all 64 paths (parsed independently). Own negtests 9/11 caught. Medium S1 no GDS port-connectivity
  compare (fo_01 / fo_02 name swap and a crossing replaced by a pass-through pass LVS) -> harness, D1383; S2 all 6720
  bbox_px tagged conf L but computed from build geometry (should be conf I with source). Low S3 switch-cell waveguides
  outside the smooth check, S4 Table 2 match not committed, S5 single-layer shuffle views are wire tangles, S6
  manifest 10.1 MB (0.76 MB gzipped, 0.03 s parse), S7 netlist 3.9 MB, S8 values in plan.py not config, S9 route cache
  by name, S10 exact-name check keys, S11 ruff. Report
  `DevLog/audits/2026-12-11-hu2025a-mems-benes-switch-structure-audit.md`. Fix pass waits for the fidelity audit.
- 2026-12-11: hu2025a fidelity audit done: high F1 coupler-column loop resolved on Fig. 4a (continuous line at x
  42.44 / 1424.65 px, hairpins at the two extra array channels) and Fig. S18b p.48; high F2 ground field resolvable
  (Fig. 4d opening 9.6 um gold-to-gold, 5.1 um shallow band; Fig. 4b cell opening; Fig. 1c ground / signal pads);
  medium F3 no cell ground terminal, F4 Table 2: paths 1 / 64 are all 3 um guide, 600 nm sections in the fans, F5
  electrode island differs from Fig. 4b; 6 low. Verified independently: shuffles vs Fig. S16a / S18a, Table 2 N1 / N2
  / Nc on all 64 paths, Table 3 single-ON reroutes, all-OFF i -> i, placement within about 1 px. Report
  `DevLog/audits/2026-12-11-hu2025a-mems-benes-switch-fidelity-audit.md`. Coordinator confirmed F1 (left_top_raw_x8,
  figS18b_x3) and F2 (fig4d_x2); fix pass sent to stream M (D1384).
- 2026-12-11: rizzo2023 fix pass done: monitor tree rebuilt for all 5 monitors (splitter 10.5 x 3.0 um measured on
  the monitor inset, 1x2 + 1x2 per arm into a 4-segment Ge bar, input MMIs at x 264.5 / 1677.5 px); coupler-2 device
  renamed, bus monitors cite the Fig. 6a labels; F3: loop = bottom MZI arm (Fig. 3a / 3d p.5, p.12), ring withheld per
  stage; F4-F8, F10; S1 max_turn 1.2 deg + 2 deg kink negtest, S2 dc view split (labels 9.2-11.9 px), S4-S7. 204 cells,
  414 components (407 exact, 7 withheld), 449 manifest connections, 113 nets; negtests 16/16; 32/32 lanes. Coordinator
  viewed monitor bank A and coupler-2 x5, stage 1 x4 (on the picture) and reran checks (all 0), LVS check (407 exact,
  0 errors), lyp check, build_pic_layouts (7 valid), hygiene grep of the 30 committable files (clean): accepted (D1385).
- 2026-12-11: owner: "rizzo2023's ring and PD does not match what the inset has?", "also does not match monitor
  inset", "Did you and the subagent not find the higher res inset???" (the chip's references/fig6a_*_inset.png are the
  PDF's embedded insets at native resolution, 524 x 318 and 748 x 317; they were used for dimensions, but no one
  compared the drawn cells with them at inset scale), "looks like there are three layers of dummies. You should
  implement at least two layers of them." Coordinator inset-scale comparisons: fine-fill exclusion windows and fine
  fill missing, photodiode a plain box, drop entry S-bend vs straight, heater leads differ, ring drawn solid, possibly
  a different ring than the inset; monitor terminations missing. Second fix pass sent to stream N (D1386); skill rule
  added.
- 2026-12-11: owner: "the shape of the electrodes near the ring also looks totally different, as well as on the
  detector. Are you blind." Coordinator read the ring inset at 3-4x: ring leads step narrower twice and end in nested
  U fingers with vias inside the ring outline, lower lead turns down (L); drop guide arcs over the ring; detector Ge
  body with two regions, two contacts (top strip + middle finger to the upper triangle; right-edge finger to the
  lower triangle), opening arrays on the triangle leads. Sent to stream N as part of the second fix pass.
- 2026-12-11: owner (hu2025a): "the mems structure should have a thru etch, and the waveguides have two types, thru
  etch near the mems to be able to move, and partial etch with transition taper to thru etch", visible in the Fig. 4b
  comparison; sent to stream M with the inset-scale comparison rule (full-etch layer for the MEMS, strip near the
  MEMS, rib elsewhere, transition tapers, both etch layers drawn).
- 2026-12-11: owner (hu2025a): "the tether is also wrong at both tether locations. There are parallel arms to enforce
  parallel motion, commonly used in mems structures. You are not aware??" Fig. 4b: two parallel beams per side at
  both tether locations (parallel-guided flexure); layout has one; extra square blocks beside the shuttle near the
  upper tether not on Fig. 4b. Sent to stream M with an object-by-object cell check.
- 2026-12-11: hu2025a fix pass done: runner PASS (build 8 s, checks 60 s, LVS 55 s exact 6727, 0 errors, 353 nets,
  negtests a-j), 7 chips valid; F1 alignment loops + 4 outer couplers drawn (loop core 2.4 um, S18b), grating period
  fitted to S18b; F2 ground field (band 4.85 um each side of each core, Fig. 4b; tiles under 4000 vertices); F3 cell
  ground terminals; F4 Table 2 fit (N1 / N2 / Nc equal, L1 rms 0.3 um, L2 rms 1.1, L3 rms 14.6 on 44 paths; paths
  23-42 about 1184 um of L3 not located); through-etch layer for MEMS and strip guides, rib elsewhere, rib-to-strip
  tapers; parallel-guided tethers (4 beams per side, p.35 dimensions); F5-F11, S2, S3, S5, S8-S10. GDS 2.1 -> 9.5 MB,
  manifest 10.1 -> 11.1 MB. Coordinator viewed the Fig. 4b, tether 2x, Fig. 4d and S18b close-ups at their scales:
  match; last fixes sent (trunk slot 7.6 -> about 5 um, comb-bar release holes).
- 2026-12-11: rizzo2023 second fix pass done: runner PASS (208 cells, 415 components, 409 exact + 6 withheld, LVS 0
  errors, negtests 16/16), 7 chips valid, GDS 1.4 -> 3.1 MB; ring cell from the ring inset (annulus 2.54-3.18 um,
  internal heater, two stepped leads ending in a U with vias, drop arc over the ring), detector (Ge 10.5 x 12.4 um, two
  contacts each to its triangle), triangle openings (SLOT), monitor splitter as imaged; fill classes A large squares
  (6.2 um, measured centroids), B fine pink squares (1.8 um, 2.93 um pitch, 6.0 um waveguide windows), C small dark
  squares (0.9 um, half-pitch offset), B / C phase estimated; inset ring identified as the shared filter cell (the
  arrow's ring has a passing trace the inset lacks). Coordinator viewed inset_ring, inset_ring_electrodes,
  inset_detector at inset scale: match, except the opening lattice is rotated about 26.6 deg on the inset; last fix
  sent.
- 2026-12-11: rizzo2023 triangle openings: lattice was already rotated; a bounds filter dropped the visible openings;
  fixed (rotated 26.6 deg square lattice, 2.67 um, margin 2.0 um measured); runner PASS, LVS 409 exact / 6 withheld,
  0 errors. Coordinator viewed inset_detector: openings on the imaged ones. Final fresh-context audit launched.
- 2026-12-11: hu2025a last cell fixes: trunk slot 5.15 um half-width (measured 2.2 um etch each side of the 6 um
  shuttle), comb order and island gold start measured, 16 release holes per side on the comb handle (1.0 um, 2.02 um
  pitch); the 1.25 um shuttle offset was a close-up anchoring error. Runner PASS (LVS exact 6727, 0 errors), 7 chips
  valid. Coordinator viewed the re-anchored Fig. 4b close-up: overlays cleanly. Final fresh-context audit launched.
- 2026-12-11: hu2025a final audit: no high; medium A1 meander rows 2.2-2.5 um high (row read on the trench edge),
  A2 split crossing and aligners 1.25 um high, A3 stoppers (p.8-10, Fig. 1d) not drawn or withheld, A4 assumed
  probe-landing box beside every cell (nothing on the figures); 7 low. Rerun byte-identical, LVS 6727 exact / 0
  errors, paths 1 / 32 / 33 / 64 continuous, hygiene clean. Report
  `DevLog/audits/2026-12-11-hu2025a-mems-benes-switch-final-audit.md`. Coordinator confirmed A1 (z_meander_w) and A4
  (d_stage6); fixes sent to stream M.
- 2026-12-11: rizzo2023 final audit: high H1 de-interleaver heater combs drawn as plain strips (inset: centre bar with
  about 10 fingers at about 5.1 um pitch), H2 logo windows filled (picture: fill-free rectangles); medium M1 dot texture
  on all 114 pads not drawn, M2 ring inset matches ring C1 (not D4) and the monitor inset the coupler-2 monitor (fill
  phase can be fitted there); 6 low. Rerun byte-identical, LVS 409 exact / 0 errors, 32 lanes. Report
  `DevLog/audits/2026-12-11-rizzo2023-kerr-dwdm-rx-final-audit.md`. Coordinator confirmed H1 and H2; fixes sent to
  stream N.
- 2026-12-12: hu2025a final fixes: A1 spring-guide rows on the cores (residuals 0.1 / 0.2 um), A2 crossing and aligners
  at the measured facet, A3 stoppers drawn (15 nm, p.9-10; width assumed one tooth period), A4 probe boxes removed
  (one die-wide pad-opening box remains so the harness counts pads as contacted: no passivation stated, p.12-13; hidden
  by default), A5, A7, A8; runner PASS, LVS exact 6727, 0 withheld, 0 errors, 353 nets. Coordinator viewed the Fig. 4b
  close-up: single features, accepted. Published files keep the 20261211 build date (staged with --date 2026-12-11).
  Hugging Face jwt625/gdsii commit 771e3690, `publish verify` OK: gds 9332550 B b3b7ee1a..., lvs.json 11094269 B
  7a372f61..., lyp 4203 B 92428a5a....
- 2026-12-12: rizzo2023 final fixes: H1 comb heaters (bar 49 x 3.0 um, 10 fingers 1.8 x 10.7 um at 5.0 um pitch, own
  resistor layer; stage-1 runs and stage-2 heater re-measured), H2 logo windows (Lightwave x 283-457 / y 168-193 px,
  Columbia x 238-395 / y 299.5-347 px), M1 pad dot array (45 deg square lattice, 6.33 um, 3.2 um dots, phase-locked
  to the pads; a finer aliasing lattice not excluded, stated), M2 ring inset = ring C1, monitor inset = coupler-2
  monitor (correlation), fine-fill phase fitted in both zones; L1-L3, L5, L6 fixed, L4 withheld. Runner PASS, LVS 409
  exact / 6 withheld / 0 errors, 113 nets. Coordinator viewed de-interleaver stage 1, logo region and ring inset at
  C1: match; accepted. Hugging Face jwt625/gdsii commit 29d37aa0 (client reported a read timeout after the push),
  `publish verify` OK: gds 3174350 B 4687bbfa..., lvs.json 584878 B 44297b23..., lyp 6458 B bae7e66e....
- 2026-12-12: atlas: chip.yaml `gdsjam_example_id` set for both, pic_layouts.json rebuilt (7 chips), layout tests 69
  pass, chips vitest 4 pass, ruff clean, hygiene scan of the 67 committed files clean; gdsjam examples PR and release
  web-v0.3.11 delegated.
- 2026-12-12: atlas 845c872 deployed (run 48951708781 success); live pic_layouts.json lists both chips with gdsjam ids,
  new images HTTP 200. Headless loads of the live Chips tab (service workers blocked, 60 s): hu2025a LVS 6727/6727,
  7 blocks, 0 console errors; rizzo2023 LVS 409/415, 10 blocks, 0 console errors.
- 2026-12-12: gdsjam PR jwt625/gdsjam#92 (both examples, previews, details, README 16 rows; biome, pnpm check 0/0, 683
  tests, build, headless vite preview 0 errors) merged 431322a, release web-v0.3.11, deploy run 48952447416 success;
  live: version.json v0.3.11 431322a, bundle names all six files, hu2025a 6727/6727 matched, 8836/8836 connections
  (LVS view about 49 s for the 11 MB manifest), rizzo2023 409/415, 449/449, 0 console errors, footer v0.3.11.
  Follow-up: sourceUrl and README "Atlas page:" set to the atlas chip pages as for the earlier entries (the brief had
  asked for the DOI); release web-v0.3.12.
- 2026-12-12: gdsjam#93 (atlas page links) CI green, merged dcb9132, release web-v0.3.12, deploy run 48953241934
  success. Live: version.json v0.3.12 dcb9132, bundle names both atlas chip URLs; headless loads of gdsjam.com
  ?example= (service workers blocked): hu2025a layout 1.9 s, LVS 38 s, 6727/6727 matched, 8836/8836 connections;
  rizzo2023 LVS 6.2 s, 409/415 (6 withheld), 449/449; 0 console errors, footer v0.3.12. Released (D1387).
- Open: gdsjam minimap draws only a sparse subset of the rizzo2023 die (about 270k fill squares; main view complete);
  harness port-connectivity compare and net-terminal check (D1383 / D1364); schematic bundle-label overlap (D1385);
  hu2025a source figure license CC BY-NC-ND recorded as printed, derived reconstruction published for education
  (owner's earlier ruling D1362), flagged for owner review; rizzo2023 de-interleaver ring withheld (open question).

## Learnings

- Cell-level fidelity needs the paper's insets compared at their own scale; die-scale crops (1.6 um/px) passed the
  ring and monitor cells that the insets show to be wrong. Coordinator and both audits missed it.
- When reporting a mismatch, read the shapes object by object (each lead, finger, contact) instead of naming generic
  differences; the owner had to point out the electrode shapes after a generic list.
- Read MEMS close-ups with device knowledge: parallel-guided flexures (two beams per tether), through vs partial
  etch, release regions. A single-beam tether and one etch type passed the coordinator and both audits.
