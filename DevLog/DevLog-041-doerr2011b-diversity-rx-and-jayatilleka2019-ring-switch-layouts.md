# DevLog-041: doerr2011b diversity receiver and jayatilleka2019 16 x 16 ring switch layout reconstructions

Created 2026-12-17. Decision range reserved: D1700-D1719 (above DevLog-040's D1660-D1679; the literature stream of bench day 234 takes D1680-D1699).

## Request (2026-12-17, Wentao)

"read skill and run today's caching and ingestion and two PIC reconstructions like yesterday."

## Chips

The first two not built in the skill's candidate queue (survey of 2026-12-16, DevLog-040). Pictures checked at native resolution before dispatch.

| Chip | Slug | Source | Picture |
|---|---|---|---|
| Doerr et al., core-, wavelength- and polarization-diversity receiver for a seven-core fiber, IEEE Photonics Technology Letters 23(9), 597 (2011) | `doerr2011b-si-mcf-diversity-rx` | `references/doerr2011b/` (3 p) | Fig. 3 complete waveguide layout (p2, `img_p02_2.png`, 1025 x 557 px) and Fig. 4 photograph (p2, 1025 px); chip 4.0 x 1.5 mm stated, about 4 um/px; IEEE, restricted |
| Jayatilleka et al., "Photoconductive heaters enable control of large-scale silicon photonic ring resonator circuits", Optica 6, 84 (2019); arXiv:1812.09317 | `jayatilleka2019-si-16x16-ring-switch` | `references/jayatilleka2019/` (8 p) | Fig. 5 p5, `img_p05_1.png` 3250 x 1403 px composite: die about 1300 px wide for the stated side, about 2 um/px, one-cell close-up on the right; annotation arrows, paths and white boxes drawn over the die |

## Scope

Two chips through the `pic-layout-reconstruct` skill end to end, as DevLog-040: steps a-i, fidelity and structure audits per chip, fix passes, final
re-audit, audited scorecard (hold below 3.0), publish to Hugging Face, gdsjam examples PR, merge and release (owner 2026-12-13 and 2026-12-15).

## Plan

- Stream X (agent): doerr2011b, steps a-i. Stream Y (agent): jayatilleka2019, steps a-i.
- Coordinator: inspects each result, then audits, fix passes (budget two), final re-audit, scorecard, local gdsjam look, publish, close-out.
- Agents do not edit the harness, CONVENTIONS.md, the skill, other chips, `data/` or `references/`; no commits, uploads, servers or `open`.
- Runs beside bench day 234 (DevLog-007); subagents of both streams together at most 10.

## Decisions

| id | decision | by |
|---|---|---|
| D1700 | Chips taken from the queue in order: doerr2011b (printed waveguide layout + photograph) and jayatilleka2019 (16 x 16 ring switch, one-cell close-up); both pictures resolve guides and pads | coordinator |
| D1701 | jayatilleka2019 fidelity F1-F8 and structure S1-S11 accepted for one fix pass. S2 confirmed by the coordinator on the GDS: all 256 outer n++ contact regions and their contacts lie partly outside the drawn silicon (about 68 um2 each). S1: guard counting ring-bus coupling regions (512). S4 schematic clashes reduced best effort only: `clear_wires` does not finish on views this large, as on four earlier large chips. The two harness gaps (cut lead accepted as a device by the metal check; guide-in-block error message) go to the deferred harness round with D1665 | coordinator |
| D1702 | doerr2011b fidelity F1-F8 and structure S1-S6 accepted for one fix pass. F1: MZI path differences about 14.9 / 13.6 um ([estimate], lambda^2 / (40 nm x n_g)), within half a pixel of the picture; the coordinator checked the arithmetic. S1: the bend floor of 25 um with tolerance accepted 23.5 um while the smallest drawn bend is 30 um, a self-granted low floor; raised with per-cell floors. S2: heater-centring guard. Harness observations deferred with D1665 | coordinator |
| D1703 | doerr2011b final audit (0 high / 0 medium / 5 low; all F and S findings verified): N1-N3 text fixes and N4 (heater-centring guard measured on the heater arc, with a partial-offset negative test) applied before the upload. N5: HEATER stays on layer 39/0 so that both metals draw over it in gdsjam; CONVENTIONS.md lists 47 for generic heaters and 80-99 for custom layers, so the conventions amendment goes to the deferred harness round with D1665 | coordinator |
| D1704 | jayatilleka2019 final audit (0 high / 1 medium / 3 low; all earlier findings verified, S4 as ruled). N1 accepted: the lattice fitted to bright pad centroids put columns 12-16 up to 2.8 px (5.5 um) west of the picture (the coordinator saw it on the close-up cell's 6x compare); refit on the sharp cell features. N3 tile labels, N4 field edge accepted. N2: the two band views at 8.2 px (9 % under the pane target) are accepted; no further hierarchy level | coordinator |
| D1705 | doerr2011b scorecard 3.9 (scale 3, placement 4, geometry 3, optical 5, electrical 4, completeness 5, review 3), calibrated by the coordinator against doerr2015, geravand2025 and akazawa2026: same levels for the same situations | coordinator |
| D1706 | doerr2011b scorecard audit ([audit](audits/2026-12-18-doerr2011b-si-mcf-diversity-rx-scorecard-audit.md): 6 of 7 agree). C1 accepted: the 4.0 mm arrow of Fig. 3 spans the outer U-turns (coordinator checked the drawing), which are located on the photograph (990.2 px, 4.040 um/px, 3.99-4.09), so it is a second stated line along x with the pad pitch; the die-size caption is one conflict along x, outweighed (rubric exception): scale 3 -> 5, overall 3.9 -> 4.1. C2-C4 wording fixes applied. Rubric: R1 (dimension arrow on a companion drawing whose ends are located), R2 (one value printed twice, judged where each copy is located), R3 (regions placed by pitch or fit) and R4 (main devices in Geometry) added to pic_layouts/SCORECARD.md; no other chip's score changes (scorecard check: 18 valid) | coordinator |
| D1707 | jayatilleka2019 final-audit fixes accepted without a re-audit: N1 lattice refit on guide line, dark bar, light square and pad edges (origin 135.797 / 127.298 px, pitch 76.669 / 76.737 px; per-cell rms 1.63 -> 0.79 px in x, 1.20 -> 0.66 px in y); a U-shaped residual of up to about 1 px in column and row medians (columns 1, 2, 8; rows 1, 2, 16 above 0.7 px) is picture distortion, recorded in params.md, no comparison shift; N3 tile labels (bands b2 / b3 8.33 / 8.26 px, clashes 5665); N4 ring field edge 24.156 um. Coordinator checked 4x compares at row 8 column 15 (was +2.55 px off, now +0.66) and row 8 column 4: squares, bars, rings and guides on the picture. RUN PASS, 2369 exact / 48 withheld, GDS sha256 43b2792d... | coordinator |
| D1708 | jayatilleka2019 scorecard audit ([audit](audits/2026-12-18-jayatilleka2019-si-16x16-ring-switch-scorecard-audit.md): 7 of 7 agree, overall 3.9). The auditor measured the unaudited lattice refit itself (column-guide medians -0.55 to +0.64 px for columns 3-16, below the 4-5 px guide width) and ruled the 80 um pad a check (readings spread +-7 %), so scale 4 and placement 4 hold. C1-C5 wording applied; rubric R5 added (a stated length whose readings spread more than the anchor's interval is a check, and not a conflict). Both audit questions answered as the auditor recommends: keep scale 4 and completeness 5 | coordinator |
| D1709 | jayatilleka2019 schematic views accepted for publication: clear_wires on, 0 wire clashes in all 295 views (was 5665), cell labels R<r> C<c> with the full name in the tooltip; tile views remain a staircase (harness text 6.61-9.05 px, 22 of 32 tiles below 9 px; in gdsjam t4_3 reads 4.4-5.5 px) because the harness takes a view box's column from the longest optical path. Queued for the harness round with D1665: a placement hint for view boxes so a crossbar tile draws as a grid. GDS unchanged (43b2792d...), manifest 56703304... | coordinator |

## TODO

- [x] Stream X: doerr2011b steps a-i
- [x] Stream Y: jayatilleka2019 steps a-i
- [x] Coordinator inspection; audits (fidelity + structure) per chip; fix passes; final re-audit; acceptance
- [x] Scorecards written, calibrated, audited
- [x] Hugging Face publish + verify, atlas commit + deploy, gdsjam PR merged + web release
- [x] Learnings recorded, skill queue and wave-sizing table updated

## Progress log

- 2026-12-17 23:25: skill, DevLog-040 read; both pictures viewed at native resolution; builders dispatched.
- 2026-12-18 00:06: stream Y done, slug `jayatilleka2019-si-16x16-ring-switch`: RUN PASS (111 cells, 2417 components, 2624 connections, checks 0, LVS strict 2369 exact /
  48 withheld (port couplers off the photograph, type not stated), nets 257 / 257, negative tests 19 / 19, guards 8 / 8, two builds equal). Scale 1.934 um/px
  [1.928-1.940] from the stated 2.35 mm side. `clear_wires` did not finish in 300 s; `fit_ports` kept. Coordinator viewed the cell against the close-up and a corner
  region: topology on the picture; the solid dark bars along the cell's left and top edges and the heater contact position sent to the fidelity audit. Fidelity
  and structure audits launched.
- 2026-12-18 00:17: stream X done, slug `doerr2011b-si-mcf-diversity-rx`: RUN PASS (130 cells, 227 components, 274 manifest connections, checks 0, LVS strict 226 exact /
  1 withheld (die text glyphs), nets 30 / 30, `clear_wires` 0 clashes in 30 views, negative tests 20 / 20, guards g0-g8, two builds equal). Scale 4.028 um/px
  [4.01-4.05] from the stated 125 um pad pitch over 29 pads; the 4.0 mm arrow and 1.5 mm height agree. 14 photodiodes, each fed TE from the left and TM from the
  right, as the paper states (the coordinator's brief had said 28: brief wrong, builder right). Open: MZI path differences measured 17.27 / 14.72 um imply group
  index 3.26 / 3.83 for the 40 nm period; die outline 4.09 mm at the pitch scale vs 4.0 mm stated. Coordinator viewed the full-die compare: pads, heater leads,
  PD bias diagonals, capacitor bar and GSG row on the picture. Fidelity and structure audits launched.
- 2026-12-18 00:32: jayatilleka2019 fidelity audit back (0 high / 1 medium / 7 low): the solid metal bands and the heater contact are confirmed; F1 ring radius 7.3 um in params.md was a mis-measurement (circle fit 7.96 um, stated 8 um). doerr2011b fidelity audit back (0 high / 1 medium / 7 low): F1 MZI path differences drawn 17.27 / 14.72 um need group index 3.26 / 3.83 for the 40 nm period; with about 3.78 / 4.15 for a 1.3 x 0.22 um guide they are about 14.9 / 13.6 um, within half a pixel of the picture (coordinator checked the arithmetic). Fix passes wait for the structure audits.
- 2026-12-18 00:32: jayatilleka2019 structure audit back (0 high / 4 medium / 7 low, 2 harness gaps); fix pass 1 dispatched (D1701).
- 2026-12-18 00:41: doerr2011b structure audit back (0 high / 2 medium / 4 low); fix pass 1 dispatched (D1702).
- 2026-12-18 00:50: doerr2011b fix pass 1 done: F1-F8, S1-S6 and a ruff finding fixed (drawn MZI path differences TE 14.96 um, TM 13.59 um; HEATER moved to layer 39 so the leads draw over it; bend floors 30 / 40 / 75 um; device guard for heater centring, heater-end vias and germanium on the body, 4 negative cases; F2 bright spots withheld with the reason). RUN PASS, 226 exact + 1 withheld, clashes 0, two builds equal. Coordinator viewed an MZI pair and a photodiode with its pads at 6x: heater arcs on the dark arcs, pads and taper on the picture. Final audit launched. Harness observations H1-H4 (bend table prints the build-time radius; active rule without length coverage; a raising cell floor reported as stale; no via-enclosure check) deferred with D1665.
- 2026-12-18 00:52: jayatilleka2019 fix pass 1 done: F1-F8 and S1-S10 fixed (ring radius 7.96 um recorded; close-up origin re-measured, slab band 2.8 um; slab under the outer contact box; guards g9-g14 for ring-bus coupling, contacts on silicon, heater on the north axis, pad metal over the core; row-band schematic level, 2 x 4 cell tiles: root, ground and tiles at the pane target, two band views at 8.2 px); S4 clashes 7565 -> 5625 (the rest needs the harness). RUN PASS, 2369 exact / 48 withheld, two builds equal. Coordinator viewed the close-up cell region at 6x: pads, bands and rings on the picture; a possible 2-3 px offset of the ring against the white square sent to the final audit, which was launched. Bench day 234 deploy (commit 9b93191, run 50259727101) checked live: 318 files, 305 equal, the 13 HTML pages +1114 bytes each (Cloudflare challenge script before </body>).
- 2026-12-18 00:59: doerr2011b final audit back: publish after N1-N3 (0 high / 0 medium / 5 low); N1-N4 sent to the fix agent (D1703).
- 2026-12-18 01:02: doerr2011b N1-N4 in (GDS sha256 63b66022... unchanged; guard g14 partial heater offset caught; RUN PASS). Accepted; scorecard agent launched.
- 2026-12-18 01:10: doerr2011b scorecard 3.9 written and calibrated (D1705). jayatilleka2019 final audit back: hold for N1 (lattice refit); N1, N3, N4 sent to the fix agent (D1704).
- 2026-12-18 01:17: doerr2011b local gdsjam review passed: 30 views (root plus 29 blocks), 0 page errors, LVS 226 / 227 (the withheld die text), layer file applied, dashed wires match the manifest's electrical wires, no wire through a box. Coordinator viewed root, receivers and one TE MZI: optical solid, d.c. dashed. Weak spots, not defects: short dashes in the busy receiver view; 7 px port labels in the 14 MZI views. jayatilleka2019 review waits for its fix pass (sample of 12 of 294 views).
- 2026-12-18 01:23: doerr2011b scorecard audit back (6 of 7 agree); scale 3 -> 5 accepted after checking Fig. 3, overall 4.1; four rubric clarifications added (D1706). Publish files staged (GDS 63b66022..., manifest 42083d92..., lyp 063f6d0e...).
- 2026-12-18 01:24: jayatilleka2019 N1, N3, N4 in and checked by the coordinator at two cells (D1707); accepted. Scorecard agent and sampled local gdsjam review launched. doerr2011b uploaded to Hugging Face (commit 8b5d2e71); verify running.
- 2026-12-18 01:25: doerr2011b published on Hugging Face jwt625/gdsii commit 8b5d2e716b22b31a436847944d08eba6d0c88b33; verify OK on all three resolve URLs (GDS 480294 B sha256 63b66022a55022d59fe9971dedac452759c0ba79be9bbe5acb02e2c6c6d7b4a5; manifest 407346 B 42083d920d550d2cfa8a8e107c8b530b84fa1b15355eaaded5b27d5dae2c50e8; lyp 3857 B 063f6d0e7d2be85d91277f3b3ea04dd1b3f1b52d3504cdfefe33b172aaa6d83b).
- 2026-12-18 01:26: jayatilleka2019 local gdsjam review (12 of 294 views): 0 page errors, LVS 2369 / 2417 (48 withheld), layer file applied, wire kinds match the manifest; but band and tile views laid out as a diagonal staircase (text 5.4-7.5 px) with wires through boxes (b1 17, b2 23, b3 23, b4 4, t1_1 17, t4_3 19, t8_4 7; ground bundle across the rows). Coordinator viewed root, b1, t1_1: confirmed. Schematic-only fix sent to the fix agent (grid placement, ground bus along the bottom); upload waits.
- 2026-12-18 01:28: jayatilleka2019 scorecard 3.9 written (scale 4, placement 4, geometry 3, optical 4, electrical 4, completeness 5, review 3; scorecard check 19 valid); fresh-context scorecard audit launched. gdsjam examples branch started with doerr2011b (local commit only).
- 2026-12-18 01:33: gdsjam branch feat/examples-doerr2011b-jayatilleka2019 at a99147d (doerr2011b only, local): pnpm check 0 / 0, pnpm test 709 passed, build ok, headless ?example= load 0 console errors, LVS 226 / 227, scorecard 4.1 in the popover. doerr2011b chip.yaml gdsjam_example_id set; scorecards.ts regenerated (doerr entry identical).
- 2026-12-18 01:35: jayatilleka2019 scorecard audit back: 7 of 7 agree, 3.9 stands; C1-C5 applied, rubric R5 added (D1708).
- 2026-12-18 01:49: jayatilleka2019 schematic pass: clear_wires on, wire clashes 5665 -> 0 in all 295 views (ground view bundles separated); GDS unchanged (43b2792d...), manifest 0e08579d.... A grid placement of view boxes is not possible in the harness (boxes take their column from the longest optical path); queued for the harness round. Tile text fell to 5.95-9.06 px (22 of 32 below 9); ruling: keep 0 clashes, shorten cell labels to R1 C1.
- 2026-12-18 01:59: jayatilleka2019 labels shortened (tile min 5.95 -> 6.61 px); coordinator re-screened root, b2, t1_1, t4_3, ground in local gdsjam: 0 crossings, 0 errors, LVS 2369 / 2417; accepted (D1709). Publish staging.
- 2026-12-18 02:00: jayatilleka2019 published on Hugging Face jwt625/gdsii commit 1337084cad8e7c306fa58aa0612725cd724beda7; verify OK on all three resolve URLs (GDS 338742 B sha256 43b2792dbfce39f9ec01146edd110468edfc88a2f0703bc6f3668c99b4b86836; manifest 4891406 B 56703304024da3a6737e5b66a4d40fa9a306f6ce65c16236a6330c7921850761; lyp 5648 B 289b7ba925877171f72c4abb9abafbf2b4ff7216430c000428f3942b2f9f0048). Skill queue, wave sizing and four pitfalls updated.
- 2026-12-18 02:05: local build checked (vite preview, own port): both chips in the Chips tab, 0 console errors, scores 4.1 / 3.9, LVS 226 / 227 and 2369 / 2417 from Hugging Face. pytest 531 passed, 1 known failure (test_supply rebuild); app tests 728 / 728; ruff clean; 19 chips valid. Atlas commit f58da34 pushed (deploy 50272305942). gdsjam PR #104 merged (b7639ed, CI green, branch deleted); release web-v0.3.24 published (deploy 50272519821).
- 2026-12-18 02:09: gdsjam release deploy 50272519821 success; live size check gdsjam.com: 138 / 138 files equal to the artifact; the main bundle names both examples, both previews served.
- 2026-12-18 02:09: atlas deploy 50272305942 success; live size check 309 / 322 equal, the 13 HTML pages +1114 bytes each (Cloudflare challenge script), as on day 234. Local gdsjam review servers stopped. Done: both chips published (Hugging Face, Chips tab, gdsjam web-v0.3.24). Next in the queue: ding2017, stabile2016. Open for the harness round (D1665): view-box placement hint for crossbar tiles, plus H1-H5.
