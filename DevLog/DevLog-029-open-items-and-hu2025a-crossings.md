# DevLog-029: DevLog-028 open items and hu2025a waveguide crossings

Created 2026-12-12. Decision range reserved: D1400-D1419.

## Request (2026-12-12, Wentao)

"fix the open problems. Also, the switch array chip's waveguide crossings are all missing. Ask the subagent to confirm
it, and fix them."

## Scope

Open items from DevLog-028, plus the owner's crossing report, carried to release (Hugging Face, atlas deploy, gdsjam
release) in the same way as D1387.

| # | Item | Where | Owner of the files |
|---|---|---|---|
| 1 | hu2025a waveguide crossings reported missing: confirm what the owner sees, then fix | `pic_layouts/chips/hu2025a-mems-benes-switch/` | agent A |
| 2 | Strict LVS: compare GDS port-to-port connectivity with netlist `connections` (D1383); net-terminal check, a structured `net:` on electrical connections checked against the label on each endpoint's island (D1364, rombouts2024 S2, rizzo2023 S3); all 7 chips re-pass | `pic_layouts/harness/` (lvs_export, checks, negtest, selftest, CONVENTIONS.md), chip netlists where a check needs `net:` | agent B |
| 3 | Schematic bundle-label overlap (x2 / x3 on shared trunks, rizzo2023, D1385) | `pic_layouts/harness/schematic.py` | agent C |
| 4 | gdsjam minimap draws a sparse subset of the rizzo2023 die (about 270k fill squares) | gdsjam repo | agent D |

Not in scope (owner decisions still open, recommendations from the 2026-12-12 report stand): hu2025a CC BY-NC-ND
source (kept, educational, D1362); rizzo2023 de-interleaver ring withheld (D1385).

Coordinator's pre-check on item 1 (2026-12-12): `outputs/layout.gds` holds 1824 `crossing_varied_width` instances
(1/0 core + 2/6 trench, arms 5.74 um, at 45 deg) and the merged WG region at the first three instances is one
connected polygon, so the cells are placed and joined. What makes them read as missing (shape against Fig. 4c /
S16 at inset scale, gdsjam or preview rendering, lattice position against the picture) is for agent A to establish.

## TODO

- [x] A: hu2025a crossings confirmed (finding written here) and fixed; chip `all` passes; inset-scale comparison
- [x] B: harness connectivity compare + net-terminal check, negtests (fo route swap, crossing pass-through, net swap),
      selftest pass, all 7 chips pass strict
- [x] C: schematic label placement fixed; rizzo2023 schematic views checked
- [x] D: gdsjam minimap complete on rizzo2023; tests pass; PR
- [x] Fresh-context audit of A (D1404, fixed) and B (D1406, fixed)
- [x] Release: HF republish of changed chips + verify; atlas commit / deploy; gdsjam PR merge + `web-v*` release;
      live checks on both sites
- [ ] Learnings recorded, skill updated where a workflow changed

## Decisions

| ID | Decision | Who |
|---|---|---|
| D1408 | Harness speed fix postponed to the next release; profile and fix outline in DevLog-030 | owner |
| D1407 | Owner: profile the full harness run and make it at least 10x faster ("Try hard"); same verdicts and byte-identical outputs, no weakened checks, bounded parallelism; agent E | owner |
| D1406 | Fresh audit of the harness change (DevLog/audits/2026-12-12-harness-conn-nets-etch-audit.md): conditional pass, no false failures; goal not met in A1 (KIND votes among members only: a shared crossing cell redrawn as a bar passes) and A3 (nets fallback accepts any label on any touching island: poet intra-pair swaps pass); A2, A4-A12 medium / low. All sent back to agent B, incl. poet electrical ports, rizzo2023 ring_filter_BH8 keyhole redraw, explicit layer roles per chip | coordinator, from audit |
| D1405 | Agent B harness change accepted for audit: strict classes `conn` (new lvs_conn.py: optical core minus device cores split into pieces; PORT / OPEN / VIA / JOIN / KIND), `nets` (`net:` on connections equals the NET_LABEL on each end's island; WRONG / NAME / MISSING / OPEN), `etch` (role: etch or *ETCH layers off the core, allowlist + 0.01 um sliver tolerance; keyholes warn). Selftest 87 pass; 5 editable chips pass `all` with new negtests caught; `net:` emitted by each generator (liu 8, rombouts 17, rizzo 146, poet 64). hu2025a needs etch allowlist for grating teeth + 4 negtests (sent to agent A). Known limits, not fixed here: POET line cells have no electrical ports (intra-pair swap not caught); hu2025a has no electrical connections in its netlist (353 nets, gap 2 not exercised); keyhole warnings on 7 cells in other chips (rendered correctly once gdsjam PR #94 ships). infinera-1p6t has no lvs.yaml (not runnable) | coordinator, from agent B |
| D1404 | Fresh audit of the hu2025a fix (DevLog/audits/2026-12-12-hu2025a-mems-benes-switch-fix-audit.md): both owner reports fixed, standing requirements met. F1 high (lower-spring anchors abut the signal island: shuttle and island one silicon piece, hidden before on separate layers), F2 medium (unetched silicon not on any layer, so gdsjam shows canvas), F3-F8, F10 low/info: all to agent A for a second fix pass. F9 (gdsjam Solid mode fills the DIE box) and F11 (sub-0.2 um trench wedges): no action | coordinator, from audit |
| D1403 | Agent A finding confirmed (coordinator looked at the gdsjam screenshots): the 1824 crossings were placed, correct in shape / count / position, but hidden in gdsjam: the SHALLOW_ETCH trench was a ring stored as a keyhole polygon (filled solid by gdsjam's triangulator) and grown 2.9 um past each port over the route cores (7296 pieces, 25,390 um2), and gdsjam draws 2/6 over 1/0. Fix: trench clipped to the port planes, hole-free polygons on every layer, MEMS / isolation ring moved onto WG / FULL_ETCH (one silicon film), stoppers withheld (assumed 0.29 um squares below 0.28 um/px; 15 nm step, length not given). Follow-ups: etch-over-core and keyhole check to agent B; keyhole fill bug to agent D; republish needs a new dated name. Skill: layer model follows the process; inspect in gdsjam draw order | coordinator, from agent A |
| D1402 | Agent C label rule accepted (greedy free-spot placement along the own wire, 0 overlaps on 6 chips, was 392); follow-up in the same file: bank lanes routed through Bank B / D boxes in the rizzo2023 root view, lanes to run below every box they cross | coordinator, from agent C |
| D1401 | Owner review of the hu2025a switch cell in gdsjam (2026-12-12): "the tether and the waveguides should be on the same layer, and there are two additional small square that should be removed" (two squares at the inner edge of the lower comb tooth row); forwarded to agent A, same fix pass | owner |
| D1400 | Owner go: fix the DevLog-028 open items and the hu2025a crossings, carried to release as in D1387; four agents with disjoint files (A chip, B harness LVS, C schematic, D gdsjam) | owner |

## Progress

- 2026-12-12: plan written; agents A-D launched.
- 2026-12-12: owner feedback D1401 (switch cell layers, two extra squares) sent to agent A.
- 2026-12-12: agent C done (label overlaps 392 -> 0; poet, rizzo2023, rombouts2024 re-exported), routing follow-up sent. Agent A done: RUN PASS, 6727 exact, 353/353 nets, 1824 crossings, GDS 9,352,822 B; evidence in the chip's .scratch/xing/. Skill updated (layer model, gdsjam draw order).
- 2026-12-12: agent C lanes follow-up: electrical lanes below every crossed node (rizzo2023 lane crossings 211 -> 20; remaining 20 + rombouts2024 6 are nodes directly under the target), overlaps 0, tests 51/51. Coordinator review of root view: x6 label crossed by risers, Coupler-2 monitor riser through the De-interleaver box; sent back (labels avoid other wires, source risers routed outside boxes). Fresh audit of hu2025a launched.
- 2026-12-12: agent C follow-up 2: labels clear other wires (label-on-wire hits 0 on all chips; rizzo2023 710/201 -> 0), source risers routed past boxes (rizzo2023 box crossings 406 -> 51), tests 51/51. Coordinator review of root and dc: no overlaps but labels ambiguous (shared riser trunk; x8 / x10 / x18 floating off their wires); sent back: stagger risers per wire, every label nearest its own wire, hu2025a schematic time back near 11 s (now 34 s).
- 2026-12-12: agent C follow-up 3: one riser and one lane line per electrical wire, labels at their own riser corner (nearest-wire-not-own: rizzo2023 50 -> 1, poet 35 -> 0, hu2025a 504 -> 13), hu2025a schematic 12.9 s, 4 chips re-exported strict PASS. Coordinator looked at rizzo2023 root and dc at full resolution: every label reads on its own wire; accepted. Trade-off: rizzo2023 wire-wire crossings 504 -> 589. Open (schematic): bank views at 3-unit lane pitch merge lanes into one band (pitch kept as asked); deint d.c. lanes cross 10 extents (port directly under the target).
- 2026-12-12: agent D done: gdsjam PR #94 (CI green, not merged). Minimap cap was 20k items vs 400k in the main view; rizzo2023's 29k fill proxies overflowed into solid 4 px blocks that hid every layer below. Fix: same cap, small proxies painted as per-pixel coverage masks (thumbnail 253-270 ms vs 233-243). Keyhole: earcut over-filled the hu2025a trench outline (232.6 um2 of triangles for a 153.6 um2 ring); new keyhole splitter retried only on an area mismatch. Load times unchanged on 5 examples; vitest 692 pass. Coordinator looked at the rizzo2023 minimap and the hu2025a crossing after-screenshots: correct.
- 2026-12-12: agent A second fix pass (audit F1-F10 + agent B's hu2025a needs): RUN PASS with conn / nets / etch 0, negtests a-k, p2, p4-p6, l1, l2 caught. F1: cavity bottom 2 um below the lower anchors [assumed], build-time island and SWX-gap checks (localchecks.py). F2: SI_UNETCHED 1/1 (role other) in openings and rib bands. F3 teeth kept [assumed] (Fig. 3b flat run >= 0.81 um, out of frame). F5 gold clipped at blade tips. F8 grating 25 teeth / 26 lines (S18b FFT, 25.0 periods). GDS grew 9.35 -> 21.7 MB from die-wide flat SI_UNETCHED bands; sent back to draw them hierarchically (target within ~15% of 9.35 MB) with a gdsjam load-time measurement.
- 2026-12-12: agent A size pass: SI_UNETCHED drawn per cell (routes, crossings, gratings, switch cells; 625 shapes), field SI_FIELD = die minus ring boxes; GDS 8,765,492 B (published 20261211: 9,332,550 B); local gdsjam load (parse + lyp) 2-3 s, as before; RUN PASS with agent B's current checks. Coordinator compared cell_vs_fig4b_2x.png (gdsjam draw order, M3 filled) with Fig. 4b: silicon, trenches, rib / strip, tethers, comb, island and gold read as in the paper; accepted. Final hu2025a re-run after agent B's last harness change.
- 2026-12-12: agent B audit fix pass (A1-A13): conn kinds (absolute per-kind rules, built-in crossing rule), nets AMBIGUOUS, poet electrical ports e1-e4 on line cells + parent_port, conn MISSING / TOP / VIA, KEYHOLE fails on core layers (rizzo ring_filter now two half rings), config validation, explicit role on every layer with over_core reasons, overlap_allow layers / max_area_um2; conn+nets+etch 1-5 s per chip (murakowski 19 -> 4.9 s); selftest 105 pass; pytest harness + frame 71 pass; 5 chips RUN PASS. Audit reproductions now caught except the by-design ones (sub-tolerance slivers, allowlisted cells, optional net:). over_core reasons traced from the picture, for owner review: poet bottom-row pad over the demux2 extra-port route, poet 9 white squares over routes, rombouts ETCH_MARK over a 2x2 MMI, rizzo loopback under the d.c. pad rows. hu2025a final items (roles, conn kinds for switches, GC allow bounds, negtest p7) sent to agent A.
- 2026-12-12: release prep: poet, rizzo2023, rombouts2024 outputs differ from Hugging Face (liu2023, murakowski2024 identical); names bumped to `_layout_20261212` (lvs.yaml, lyp.yaml, chip.yaml), lvs + lyp re-run PASS, staged. hu2025a waits for its final run.
- 2026-12-12: owner request: "why is the full harness run taking so long? Profile it, and improve the speed at least 10x. Try hard." (D1407). Baseline from the run logs: hu2025a ~310 s (negtests 173, checks 69, lvs 55, build 12), murakowski2024 ~350 s (negtests 178, checks 157). Agent E launched: profile read-only now, edits after the coordinator commits the current state; regression harness of verdicts and output hashes on all 6 chips first.
- 2026-12-12: hu2025a final items applied (roles, conn kinds for 352 switches, GC allow 95 um2 / placement, negtest p7): RUN PASS, all 8 classes 0, 18 harness negtests + l1 / l2 caught. Names bumped to 20261212, staged.
- 2026-12-12: release. Hugging Face (all 12 files verify OK: HTTP 200, size, sha256): hu2025a 0714b40c (gds 8765492 B f4acd8da, lvs 11094731 B b217f069, lyp 3934 B f9028c0d), poet 11346c5b (gds 457262 B d93b8198, lvs 150239 B 5faddd99, lyp 5595 B 3e7fd7e4), rizzo2023 6f0652d2 (gds 3174390 B 76887ae9, lvs 586453 B bb227ec7, lyp 6458 B bae7e66e), rombouts2024 d886d166 (gds 550830 B bdb6489c, lvs 460501 B ebd56b52, lyp 3305 B 8609a508). Atlas 40803db pushed, Pages deploy success. gdsjam PR #94 (minimap coverage, keyhole triangulation, example URLs and sizes, hu2025a preview) merged 0d8be9b, release web-v0.3.13, deploy success, version.json v0.3.13.
- 2026-12-12: live checks (headless, one context per page): gdsjam.com hu2025a 6727/6727, 8836/8836 connections, LVS shown 62 s; rizzo2023 409/415, 449/449; poet 85/102, 80/104; rombouts2024 282/310, 316/344 (both as before); 0 console errors on all. Atlas Chips tab: hu2025a 6727/6727, rizzo2023 409/415, 0 errors.
- 2026-12-12 09:0x: owner: "pause it". Agent E stopped after phase 1 (profile, regression baseline) and early phase-2 experiments; all its edits were in scratch copies (scratchpad speed/dev), repo unchanged. Profile summary in scratchpad speed/PROFILE.md: small chips (liu 10 s, rombouts 20 s, poet 26 s) are dominated by about 1.5 s process start per negtest case (gdsfactory import + GDS read), run serially; the large chips are slow from code that scales badly (hu2025a ports O(n^2) Python pair loop 48 s x3, pure-Python YAML parse of the 5 MB netlist 9x in lvs and in metal, schematic O(views x connections); murakowski2024 wg class 78 row-pair ANDs on 150-185 k point regions, 120 s x2) plus chip builds 12-29 s.
- 2026-12-12: owner: "sum up the bad scaling and profile/fix outline into a devlog there, and postpone the fix to next release" (D1408). Written by agent E as DevLog-030-harness-speed-profile.md (baseline per chip and step, generic vs size-scaling causes, bench results, 10-item fix checklist for the next release). No harness code changed.
