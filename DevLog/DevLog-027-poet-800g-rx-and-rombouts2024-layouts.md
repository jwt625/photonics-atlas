# DevLog-027: POET 800G 2xFR4 receiver and rombouts2024 InP switch layout reconstructions

Created 2026-12-10. Decision range reserved: D1360-D1379.

## Request (2026-12-10, Wentao)

After the review of the weekly OFS #32 item 1 assessment (DevLog-023, D1254 and the owner review below it):
"pictures are fine, they are public and this is for educational purpose, all open access. ... Build the 1st one first.
And also build another one from the existing queue."

## Scope

Two chips through the `pic-layout-reconstruct` skill, steps a-i (build, checks, negative tests, LVS export, `.lyp`,
preview, chip.yaml), then fresh-context audits (step j) and one fix pass. Publish (step k: Hugging Face upload, gdsjam
examples PR) only after the coordinator's acceptance and the owner's go.

| Chip | Slug | Source | Picture | Why |
|---|---|---|---|---|
| POET 800G 2x400G-FR4 receive optical engine (Super Photonics Xiamen) | `poet-800g-2xfr4-rx` | no paper: picture + owner reading (DevLog-023) + POET press (Lightwave 2023: octal TIA, 8 PDs, 2 demux, 15 x 5 mm) | blog OFS #32 item 1, 1181 x 464 px vendor picture, local copy `references/spx_800g_2xfr4_rx.jpg` | owner pick |
| Rombouts et al., O-band InP SOA broadcast-and-select space switch, JLT 43(7) 2025 | `rombouts2024-inp-sw` (final slug at intake) | paper `references/rombouts2024/` | Fig. 2 p3 (782 x 1452 px, about 3.2 um/px) | queue: named runner-up in DevLog-024 (D1275), CC-BY, best InP picture |

## Sourcing rule for the chip without a paper (D1361)

The harness tag set stays as is (`paper | atlas | measured | estimate | assumed`; harness and CONVENTIONS.md are being
edited by the DevLog-026 stream, so no harness change now):
- owner's reading of the picture: `[measured: owner reading 2026-12-10, <what>]`, cross-checked on the picture;
- vendor press values (die size, component counts): `[estimate: POET press 2023 (Lightwave), <value>]`;
- chip.yaml uses `source:` (label, url, note), as the Infinera entry does.
A dedicated vendor/press tag is a candidate harness change for later.

## Plan

- Stream K (agent): `poet-800g-2xfr4-rx`, steps a-i.
- Stream L (agent): rombouts2024, steps a-i.
- Coordinator: checks of each step's outputs at inspection points; then 2 audits per chip (fidelity, structure); fix
  pass; DevLog close-out; owner review before publish.
- Constraints for both agents: the harness (`pic_layouts/harness/`), the skill, CONVENTIONS.md and the murakowski2024
  chip are not touched (DevLog-026 stream in flight); no commits, no uploads, no PRs; rendering only at inspection
  points.

## Decisions

| id | decision | by |
|---|---|---|
| D1360 | Build `poet-800g-2xfr4-rx` (owner pick) and rombouts2024 (next in the queue: CC-BY InP runner-up of D1275) in parallel | owner + coordinator |
| D1361 | No-paper sourcing within the current tag set (above) | coordinator |
| D1368 | POET left edge is differential (G-S-S-G, shared grounds); on this picture dark = metal, so the wide dark metal regions (top-left band, around the top bumps, left-middle triangle) are drawn; middle pairs accepted as drawn; both chips release together; POET files named 20261211 | owner |
| D1369 | POET: the 8 PD-to-TIA differential pairs are drawn and every lane is connected end to end in the schematic (coupler -> demux -> PD -> pair -> TIA -> edge pads); hidden photodiodes placed as `[assumed]` components so the chain connects; rerelease as 20261211r2 | owner |
| D1370 | gdsjam gallery card `description` and `attribution` at most 15 words each (test enforced), no uppercase meta line; Chips tab chip list resizable and collapsible, persisted | owner |
| D1367 | Release both chips when done: Hugging Face upload + verify, atlas commit and deploy, gdsjam examples entries + README refresh with new screenshots, merged and released as the next `web-v*` | owner |
| D1366 | POET left edge: 8 high-speed channels, GSG each, traced on enhanced crops and drawn as coplanar lines from the left pad column to the TIA edge with labelled nets; blanket "traces not resolved" withheld entry replaced by specific entries | owner |
| D1365 | rombouts2024 fix pass: fidelity F1-F9 and structure S1, S3-S7; third 1x8 MMI routed in the netlist (drawn only if located); visible text and marks drawn; edge couplers stay withheld with their measured extent; stated die size kept out of the scale | coordinator, from audits |
| D1364 | Harness (coordinator): `bends.smooth` applies cell-only `bends.exceptions` floors per cell (turn limit and window follow the floor), so measured tight S-bends and loops are checked on their drawn shape; 2 new selftest cases (68 pass); CONVENTIONS.md and skill updated. Net-terminal check (rombouts2024 structure audit S2: swapped NET labels pass, all chips) deferred to a separate harness change | coordinator, from rombouts2024 structure audit S1/S2 |
| D1363 | POET fix pass: all high/medium audit findings fixed; AWG 1 dummies 1 per side (measured 6 lines beats the assumed 2 per side); illegible labels withheld; single press citation Lightwave 2023 | coordinator, from audits + owner |
| D1362 | Vendor product pictures that are public are publishable as micrographs for this educational gallery, with credit and locator (owner: "pictures are fine, they are public and this is for educational purpose, all open access") | owner |

## TODO

- [x] Stream K: poet-800g-2xfr4-rx steps a-i (2026-12-10)
- [x] Stream L: rombouts2024 steps a-i (2026-12-10)
- [x] POET: audits + fix pass, coordinator accepted (2026-12-10)
- [x] rombouts2024: audits + fix pass, coordinator accepted (2026-12-10)
- [ ] Harness: net-terminal check (swapped NET labels), all chips (deferred, D1364)
- [ ] Coordinator inspection of both (die compare, region figures, schematic)
- [ ] Audits (fidelity + structure) per chip; fix pass
- [x] Owner review; then publish (HF, gdsjam examples) on go (2026-12-11)

## Owner and coordinator findings for the fix pass (poet-800g-2xfr4-rx)

- Owner (2026-12-10): "also alignment marks are missing" (e.g. the "+" crosses near the right edge, about (1067, 117)
  and (1067, 223) px; full list from the fidelity audit).
- Coordinator (die compare): the gold pad ring around the TIA (left column, top and bottom rows) is drawn only as
  small dots; lane routes in the fan region sit a few px off the picture's band centres.
- Build agent's questions to the owner: AWG 1 shows 6 lines in its output bundle vs 8 for AWG 2 (dummies per side);
  coupler kind at the bottom end of the inner loopback; purpose and coupler of the AWG 2 extra port; teardrops; built
  die 15.0 x 5.11 mm vs stated 15 x 5 (2 % aspect).

## Progress log

- 2026-12-10: stream K done (checks pass, LVS strict 0 errors, 68 components, 8 photodiodes withheld, 15.20 um/px
  [14.70-15.71]); coordinator viewed die compare, AWG, input-edge and fan figures; fidelity and structure audits
  launched; owner: alignment marks missing.
- 2026-12-10: structure audit (POET) done, no high: determinism XOR 0, checks/selftest/negtests/LVS strict pass;
  medium S1 AWG internals unchecked (star cells without ports, awg not in containers, arms not in smooth-bend cells),
  S2 chip.yaml connections 33 should be the manifest's 50, S3 no real kink / under-radius negtest; 6 low.
  Report `DevLog/audits/2026-12-10-poet-800g-2xfr4-rx-structure-audit.md`. Fix pass waits for the fidelity audit.
- 2026-12-10: fidelity audit (POET) done: owner observations all drawn within 1-3 px; high F1 two "+" alignment crosses
  missing (only two on the die), F2 lane fan off by up to 33 px (coordinator confirmed on fan_upper_x3.png), F3 TIA pad
  ring missing; medium F4-F8. Report `DevLog/audits/2026-12-10-poet-800g-2xfr4-rx-fidelity-audit.md`.
  Rulings (D1363): fix all high and medium; AWG 1 one dummy per side (6 lines measured), AWG 2 two; illegible text
  withheld; one press citation (Lightwave 2023). Fix pass sent to the stream K agent.
- 2026-12-10: stream L done, slug `rombouts2024-inp-bs-switch`: checks pass, LVS strict 0 errors (17/17 nets), negtests
  6/6; 204 cells, 301 components (29 withheld: 28 edge couplers, 1x8 middle MMI etc.), 342 manifest connections; all
  stated counts match (4 in, 4 out, 24 switch MMIs, 14 gate SOAs, 1x8: 3 SOAs + 3 MMIs, 5 crossings in wg c5);
  2.89 um/px [2.83-2.95] from SOA and device lengths, no scale bar; stated die 2 x 4.6 mm does not fit the picture
  (2.24 x 4.17 mm at 2.89), open; license printed p.1 CC BY 4.0 (publishable, D1362); paper_id `lit:rombouts2024`
  (registered id). Coordinator viewed die compare and shuffle-crossing region. Fidelity and structure audits launched.
- 2026-12-10: POET fix pass done: F1-F8 and S1-S3 fixed (alignment crosses on a new ALIGN layer, lanes on measured
  tracks, TIA gold pad ring on AU_PAD, 5 TIA bumps, stars and arm band resized, AWG 1 one dummy per side, "2XFR4" drawn
  and 6 illegible labels withheld, one Lightwave 2023 citation, AWG internals checked with cut / kink / overlap
  negtests, 1 deg kink and 60 um corner negtests). F5 note: builder's re-measure does not support the audit's
  "band centre 5-6 px higher" at x 945; left as built. Counts: 107 cells, 75 components (10 withheld), 48 connections.
  `RUN PASS build; checks; lvs; lyp; preview; negtests`, LVS strict 0 errors (65 exact), selftest 66 pass,
  build_pic_layouts --check 5 chips valid. Coordinator viewed die compare, upper fan x3, crosses/text x5: accepted for
  owner review.
- 2026-12-10: rombouts2024 structure audit done: determinism XOR 0, checks / selftest / negtests 6/6 / LVS strict pass,
  22 schematic views meet pane targets; high S1 smooth check skips the 69 fan_ / loop_ cells (kinks there pass), medium
  S2 swapped NET labels pass (net names compared as a set, harness-wide); 5 low. Report
  `DevLog/audits/2026-12-10-rombouts2024-inp-bs-switch-structure-audit.md`. Harness change D1364 for S1 made by the
  coordinator; selftest 68 pass; bend checks on the existing GDS of poet (71 smooth cells), rombouts2024 (82) and
  murakowski2024 (433) unchanged, all `CHECKS PASS {'bends': 0}`.
- 2026-12-10: rombouts2024 fidelity audit done, no high: scale 2.89 um/px confirmed independently (SOA end dips 2.88-2.93;
  Fig. 9a vs Fig. 11 confirms the 14 gate-SOA length assignment; crossing loss = 0.13 dB x built crossing counts); stated
  die 2 x 4.6 mm stays unexplained (whole die visible, PDF placement isotropic), kept out of the scale. Medium: F1 second
  MMI loop 35 px east, F2 1x8 chain lacks the third MMI, F3 edge-coupler extent measurable (keep withheld, state it),
  F4 bbox_px from anchors not measured, F5 etched / metal text, tick marks, frame line, round marks not drawn; 4 low.
  Report `DevLog/audits/2026-12-10-rombouts2024-inp-bs-switch-fidelity-audit.md`. Rulings D1365: fix all medium and low
  plus structure S1 (fan / loop cells into the smooth check with negtests) and cheap lows; fix pass sent to the stream L
  agent.
- 2026-12-10: rombouts2024 fix pass done: S1 (152 smooth cells, 70 at a floor, negtests g-i caught), S4-S7, F1-F8
  fixed; S3 (schematic wires through block boxes) not fixable by `at` hints, open in README; S2 deferred (D1364).
  Third 1x8 MMI drawn at band x 416-497; text, ticks, frame, rings in a marks block. Counts: 214 cells, 310 components
  (282 exact, 28 withheld), 344 manifest connections; bbox IoU measured MMIs 0.74-0.86, SOAs 0.96-0.98.
  `RUN PASS` all steps, LVS strict 0 errors, 7/7 stated counts, 17/17 nets, negtests 9/9, selftest 68.
  Coordinator viewed region_1x8, region_mmi_loop2, region_text_designed: accepted for owner review. Visible but not
  drawn: two hooked waveguide stubs near the bottom pads of the 1x8 region (possibly the withheld MMI termination stubs; not confirmed).
- 2026-12-10: owner review of the OFS #32 assessment recorded in DevLog-023; DevLog written; streams K and L launched.
- 2026-12-10: owner: "why are the high speed electrodes on the left edge of the POET chip missing?? they are one of the
  most critical ones." / "they are almost perfectly visible to me. Tell it to try harder. They are just 8 ch of GSG,
  matching the architecture. Identify and add them." Cause: the build withheld all pad traces as "not resolved at about
  15 um/px"; audits and coordinator did not check the pad-to-TIA region. Coordinator 4x compare confirms visible
  diagonal lines and a striped fan between the left pad column and the TIA edge. Fix sent to the stream K agent
  (D1366); skill owner rule added (electrical I/O traced on enhanced crops; no blanket withheld reasons).
- 2026-12-10: owner: "once they are done, release on both gdsjam and photonics atlas. Also ask the gdsjam subagent to
  update its readme, it's been outdated for a while. Take new screenshots and put them in etc." (D1367). gdsjam README
  agent launched (branch docs/readme-refresh). rombouts2024 staged and uploaded: Hugging Face jwt625/gdsii commit
  092378e3, `publish verify` OK for gds (550830 B, sha256 bdb6489c...), lvs.json (460357 B, 7eee4071...), lyp
  (3305 B, 8609a508...). POET waits for the GSG fix.
- 2026-12-10: gdsjam README refresh done: jwt625/gdsjam#88 (branch docs/readme-refresh, not merged); 5 new 1600 x 900
  screenshots in docs/images/ (coordinator viewed the AWG LVS root view and the Infinera layers view); pnpm check 0/0,
  667 tests pass. Agent's open item (server default 24 h vs README 7 days) resolved from gdsjam
  DevLog-001-08: production sets FILE_RETENTION_HOURS=168, so the README's 7 days stands. The agent left the main
  gdsjam worktree on the docs branch; back to main before the examples branch.
- 2026-12-10: owner: "merge the PR once ci is green". gdsjam#88 CI green (lint-and-typecheck), merged (f345ab9); local gdsjam worktree back on main.
- 2026-12-11: stream K GSG pass done: 23 left pads, 16 straight lines in 8 pairs on adjacent pads (1-2, 4-5, ... 22-23),
  single pads 3, 6, ... 21 between; read as differential G-S-S-G with shared grounds; 16 signal nets + 7 grounds;
  117 cells, 88 components, LVS strict 0 errors; known harness gap: both-end label swap of one channel passes.
  Coordinator: top and bottom pairs on clear lines, middle pairs not confirmable from the figures; asked the owner.
- 2026-12-11: owner: "1. differential. Darker region is metal, hence near top left and top right the wider metal is
  missing, as well as left middle. 2. all look right to me. 3. go together." (D1368). Agent resumed: wide dark metal
  regions (top-left band, around the top bumps, left-middle triangle, bottom mirrors if visible), publish names to
  20261211; rombouts2024 waits to release with POET.
- 2026-12-11: stream K metal pass done: dark metal polygons at the top-left corner (band + area around the corner bumps,
  net gnd_top), left middle around the side bumps (gnd4) and the bottom-left mirror (gnd_bottom); 119 cells, 90
  components, 25 nets, LVS strict 0 errors, all runs pass. Coordinator viewed left_edge_x4 and the TIA top edge.
  Still withheld: the short traces from the TIA top / bottom pad rows (inconsistent angles per the build).
- 2026-12-11: POET uploaded: Hugging Face jwt625/gdsii commit a5fe2551, `publish verify` OK (gds 437022 B 225219bb...,
  lvs.json 113512 B b6b497ea..., lyp 5583 B 39cb9c53...); rombouts2024 re-verified OK. gdsjam examples task sent.
- 2026-12-11: gdsjam examples PR jwt625/gdsjam#89 (both entries, previews, attribution, README table 14 entries; pnpm
  check 0/0, 667 tests, build; headless loads POET LVS 76/90, 7 blocks; rombouts 282/310, 21 blocks; 0 console errors).
  Atlas: both chip.yaml `gdsjam_example_id` set, pic_layouts.json rebuilt (5 chips), chips vitest 4 pass, layout tests
  69 pass, ruff clean, hygiene scan clean; committed and pushed for deploy (the Chips tab embeds gdsjam by file URL, so
  it does not wait for the gdsjam release).
- 2026-12-11: released (D1367). Atlas be05727 deployed (build + deploy success); live pic_layouts.json names
  poet-800g-2xfr4-rx_layout_20261211 and rombouts2024-inp-bs-switch_layout_20261210 with gdsjam ids; new images HTTP
  200. gdsjam#89 merged (e65b623, CI green); release web-v0.3.9 (notes: two new examples; minimap docked; AWG r4 files;
  README refresh) deployed (run 48743033033 success); live bundle names all three file sets. Headless loads of the live
  pages (service workers blocked, 25 s wait): gdsjam.com ?example= for both chips render, footer v0.3.9 e65b623, gallery
  lists 5 reconstructions, 0 console errors; atlas Chips tab POET LVS 76/90 (7 blocks), rombouts 282/310, 0 console
  errors. Known, pre-existing: the embedded layout is not re-fitted when the LVS pane narrows it.
- 2026-12-11: owner review of the live pages: Chips tab left panel not resizable or collapsible; gdsjam gallery
  card credits too long and shown in caps. Fixed: Chips tab splitter + hide toggle (atlas 8133f6f); gdsjam #90 (cards
  at most 15 words, test, no uppercase; merged 54a85c9). Release held for the POET fix below.
- 2026-12-11: owner: the PD-to-TIA differential pairs on POET are missing and the schematic must be connected end to
  end. Layout agent sent (draw the 8 pairs, connect every lane, files 20261211r2). Skill rules added: end-to-end signal
  chain, die-to-die interconnects traced like edge pads, audit lists every electrical region; 15-word card limit.
- 2026-12-11: layout agent done: block `pdtia`, 16 strips (median 199 um wide) + 8 thin centre lines on AU_PAD, 16 pad
  marks on BUMP, 16 nets labelled at both ends; lanes continuous AWG -> PD -> pair -> TIA -> rf_out -> pads; hidden
  photodiodes placed as assumed schematic components. 129 cells, 102 components, 104 manifest connections, 41 nets,
  LVS 85 exact / 17 withheld, all runs pass. Coordinator viewed the 4x overlay and die compare: pairs on the picture.
  Fresh-context audit: continuity, geometry (edges within 0.3 px), manifest all pass; medium = chip.yaml not yet at r2
  (release step); lows fixed in params.md (dead crop pointer, ranges); open low: manifest edges under the dies
  duplicate per lane (netlist note replaces the port detail). Hugging Face r2 upload commit 4c3913d6, verify OK
  (gds 442742 B, lvs.json 149123 B, lyp 5595 B). gdsjam PR #91 (POET r2 files, preview).
- 2026-12-11: owner: extra text belongs behind an "i" icon with a hover popover (like the footer), not deleted. gdsjam
  #91 extended: optional `details` field (full credits restored), card info icon popover, side-panel Details row; memory
  (project + global) and skill updated. Atlas 2f254cc deployed (POET r2 live, LVS 85/102). gdsjam #91 merged 2cf08c4,
  release web-v0.3.10 deployed: live bundle names 20261211r2, footer v0.3.10 2cf08c4; headless: 5 card icons, popover
  shows the full credit, icon click does not load the example, meta line not uppercase, 0 page errors on gdsjam and
  both atlas chip pages (POET 85/102, rombouts 282/310).

## Learnings

- A blanket withheld reason ("traces not resolved") hid the most important electrical feature of the POET die; neither
  audit nor the coordinator checked the pad-to-die region. Skill rule added: trace electrical I/O, above all high-speed
  lines, on enhanced crops; withheld entries are specific.
- Owner reading of vendor pictures: dark = metal on the POET interposer picture; left edge = 8 differential outputs
  (G-S-S-G, shared grounds).
- Coordinator die checks at 1x missed offsets of up to 33 px (lane fan); audits at 3-4x caught them: look at zoomed
  region figures before accepting.
- Open: harness net-terminal check (a label swap of both ends of one channel passes); short traces of the TIA top and
  bottom pad rows still withheld on the POET chip.
- The schematic was never walked lane by lane: withholding the hidden photodiodes silently broke every receive chain
  and the PD-to-TIA traces went unnoticed. Physics fixes what must connect; place hidden parts as assumed components
  and trace what the picture shows.
- Shortening UI text must move the detail behind an info icon in the same change; dropping it from the UI is a
  regression the owner catches at once.
