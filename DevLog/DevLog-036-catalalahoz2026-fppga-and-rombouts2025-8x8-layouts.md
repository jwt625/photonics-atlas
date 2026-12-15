# DevLog-036: catalalahoz2026 BTO programmable gate array and rombouts2025 InP 8x8 switch layout reconstructions

Created 2026-12-14. Decision range reserved: D1580-D1599 (above DevLog-035's D1556-D1561; the literature stream of
day 231 takes D1504-D1519).

## Request (2026-12-14, Wentao)

"read skills and run today's caching and ingestion, as well as the next two PIC reconstructions."

## Scope

Two chips through the `pic-layout-reconstruct` skill: steps a-i, two fresh-context audits per chip (step j), fix passes,
final re-audit, scorecard (step j2), publish (step k; a queue run is the owner's go to publish, owner 2026-12-13).

Queue state: built so far infinera-1p6t, eo/liu2023, murakowski2024, rombouts2024, poet-800g-2xfr4-rx, hu2025a,
rizzo2023 receiver, gehl2017, chen2012a, fandino2016, ikeda2020 (11). Queue order from DevLog-031 / -033:
catalalahoz2026 (15/24), rombouts2025 (14), doerr2015 (10), rizzo2023 transmitter. This run takes the next two.

| Chip | Slug (final at intake) | Source | Picture | Why |
|---|---|---|---|---|
| Catala-Lahoz et al., "High-speed non-volatile barium titanate field-programmable photonic gate array", Nat. Photonics (2026), doi 10.1038/s41566-026-01934-y | `catalalahoz2026-bto-fppga` | `references/catalalahoz2026/` (24 p with supplement, arXiv 2601.07456) | Fig. 1(e) p3, panel of `img_p03_1.png` 4724 x 1914 (panel about 2744 x 690 px, 3-3.6 um/px, no bar, stitched, blue-tinted); close-up Fig. 1(d) of one unit cell; PCB photograph Fig. 1(c) of the whole die; mesh graph Fig. S3 `img_p19_1.png` | rank 9: flattened hexagonal mesh, 58 unit cells (MZI of two MMIs and two BTO phase shifters), 116 phase shifters, 34 optical ports, buses and pads |
| Rombouts et al., "Densely Integrated Photonic 8x8 Broadcast & Select Space Switch for High-Capacity Interconnects", J. Lightwave Technol. 43(22), 10079 (2025), doi 10.1109/jlt.2025.3608833 | `rombouts2025-inp-8x8-bs-switch` | `references/rombouts2025/` (7 p) | Fig. 2 p2, `img_p02_1.png` 1149 x 1008 (4 x 4.6 mm die, about 4 um/px, no bar; a white block frame is drawn over the photograph) | rank 10: 8 booster SOAs, 8 1x8 MMI trees, 64 gate SOAs (340-700 um) in groups by input, waveguide shuffle with crossings, 8 8x1 combiners, two pad rows; same group and platform as the built rombouts2024 |

## Plan

- Stream T (agent): catalalahoz2026, steps a-i.
- Stream U (agent): rombouts2025, steps a-i.
- Coordinator: inspection of each step's outputs, then two fresh-context audits per chip (fidelity, structure), fix
  passes (budget two), final re-audit, scorecard, publish, DevLog close-out.
- Constraints for both agents: harness, CONVENTIONS.md, the skill and the other chips are not edited (harness changes
  are requested from the coordinator); `references/`, `data/` and the literature runs in tmux `lit_*_d231` are not
  touched; no commits, uploads or PRs; no servers, no `open`.

## Decisions

| id | decision | by |
|---|---|---|
| D1588 | rombouts2025 scorecard audit ([report](audits/2026-12-15-rombouts2025-inp-8x8-bs-switch-scorecard-audit.md)): 7 of 7 scores agree, overall 3.9. Scale interval restated from the evidence lines as 3.90-4.03 um/px (was 3.95-4.05), SOA spacing mean 15.19 px / 3.95; drawn scale 4.00 and the published files unchanged. Electrical stays 5; rubric exemption extended to a contact neither stated nor visible | coordinator |
| D1587 | rombouts2025 accepted: N1, N2, N4-N7 fixed in the 02:01 build; coordinator checked the two regions on 8x crops (five guides on the five lines of the picture, stubs end at the combiner, the turn about 2 px from the ridge). No second full re-audit, as the final auditor recommended | coordinator |
| D1586 | rombouts2025 final audit ([report](audits/2026-12-15-rombouts2025-inp-8x8-bs-switch-final-audit.md)): not accepted yet. N1 (three open guides drawn across the die that end at the combiner; coordinator confirmed five lines, not eight, on a 10x crop), N2 (turn of path 8 to 3), N4-N7 go to a short fix pass; after it only those two regions and the counts are checked again. N3 (wires over crossing symbols in the shuffle views) is a router limit and joins the deferred harness list | coordinator |
| D1585 | catalalahoz2026 scorecard audit ([report](audits/2026-12-15-catalalahoz2026-bto-fppga-scorecard-audit.md): 6 of 7 agree). Accepted: scale 4 -> 5; the rubric now defines the scale interval as half the range over the value (the only reading that fits every existing score) and counts an unresolved width detail of a guide drawn continuous under geometry. No other chip changes. Notes of scale, placement, electrical and review reworded; basis line on the 23:36 build closed. Overall 3.6 |
| D1584 | catalalahoz2026 accepted on the final re-audit ([report](audits/2026-12-14-catalalahoz2026-bto-fppga-final-audit.md)): 0 high, 0 medium open; 13 of 16 first-round findings fixed, the rest cosmetic (band cut lines) or the publication date (2026-12-15 kept). The broad guide section stays on its own layer (the paper does not say which film is broad). N2 (build guard for the broad section) and N4 (source note) fixed before publishing; N3 (wires sharing a track in 17 views) joins the deferred harness list | coordinator |
| D1583 | rombouts2025 fix pass accepted from both audits ([fidelity](audits/2026-12-14-rombouts2025-inp-8x8-bs-switch-fidelity-audit.md): 1 high, 5 medium, 6 low; [structure](audits/2026-12-14-rombouts2025-inp-8x8-bs-switch-structure-audit.md): 0 high, 3 medium, 5 low). F1 (S-bends drawn at 42-68 um where the picture shows 90-125 um; all 179 pieces re-fitted on the picture, only measured tight bends keep an exception), F2 combiner MMI places, F3 shuffle columns, F4 rounded lead corners, F5 booster 1 contact, F6 path lists, F7-F12; S1 0.56 um guide spacing, S2 self-granting bend floor, S3 unreadable shuffle views, S4-S8; plus a build guard on guide spacing and leads. Harness gaps (guide spacing, kinks at ports, swapped lead names, short or missing SOA contact) join the deferred harness list | coordinator, from audits |
| D1582 | rombouts2025 picture: the publisher PDF prints "2025 IEEE. All rights reserved"; OpenAlex lists the TU/e Research Portal copy of the published version as CC BY (is_oa true; landing page answered HTTP 403, so the licence line there is not confirmed). Covered by the owner's rule for open-access figures; chip.yaml `micrograph.license` states both lines | coordinator |
| D1581 | catalalahoz2026 fix pass accepted from both audits ([fidelity](audits/2026-12-14-catalalahoz2026-bto-fppga-fidelity-audit.md): 0 high, 3 medium, 6 low; [structure](audits/2026-12-14-catalalahoz2026-bto-fppga-structure-audit.md): 0 high, 2 medium, 5 low). F1 column 5 leads 1-2 px left of the picture (coordinator confirmed on an 8x crop, together with the F5 false fill squares at x 1467.5 px), F2 top left pad is cell 0 lower arm (26 leads on drawn pads, 90 leave the picture), F3 guide transition inside the BTO window is visible and gets drawn, F4-F8, S1 schematic wires through boxes, S2 build guard for missing leads, S3-S7; plus a coordinator question on the lead width (dark band wider than drawn). Harness gaps H1-H5 (nets ignores undrawn instances, active ignores the length along the guide, 1 nm shifts, no wire-through-box check, LVS matches emptied cells) join the deferred harness list | coordinator, from audits |
| D1580 | Next two from the queue: catalalahoz2026 and rombouts2025 (completeness ranks 9 and 10), built in parallel; pictures covered by the owner's rule of 2026-12-10 (public and OA paper figures); the licence line is recorded as printed (D1276: the cached rombouts2025 PDF prints IEEE all rights reserved) | coordinator |

## TODO

- [x] Stream T: catalalahoz2026 steps a-i
- [x] Stream U: rombouts2025 steps a-i
- [x] Coordinator inspection of both
- [x] Audits (fidelity + structure) per chip; fix passes; final re-audit; acceptance
- [x] Scorecards (step j2): written, calibrated, audited
- [x] Hugging Face publish + verify, atlas commit + deploy, gdsjam PR
- [x] Learnings recorded, skill wave-sizing table updated

## Deferred harness items (from the audits of both chips)

- Checks: no guide-to-guide spacing class (rombouts2025 carries a build guard); kinks at cell seams not seen; shifts of 1-2 nm pass; `active` does
  not check the length or centring along the guide; swapped lead names and deleted free pads not caught; `nets` ignores instances that are
  not drawn; the use counter of the electrical allowlist does not count FLOATING uses.
- LVS: an instance whose cell was emptied still matches by name.
- Schematic router: wires pass over boxes and crossing symbols they do not connect to (rombouts2025: 45 views) and share tracks
  (catalalahoz2026: 17 views); a wire that skips a column is drawn straight through; nested views ignore `at` hints.

## Progress log

- 2026-12-14 22:00: skill, DevLog-031 and DevLog-033 read; candidates picked (D1580); pictures viewed (catalalahoz2026
  Fig. 1(e): nine columns of unit cells, vertical gold strips, blue waveguide bundles along the edges, wire-bonded pads
  on both sides; rombouts2025 Fig. 2: inputs on the right, boosters, gate SOA stacks, vertical shuffle bundles, output
  combiners on the left, pad rows top and bottom); streams T and U launched.
- 2026-12-14 22:47: stream T done, slug `catalalahoz2026-bto-fppga`: RUN PASS (checks all 9 classes 0, LVS strict 924
  exact / 136 withheld / 0 findings, 122 of 122 nets, negtests 20 / 20, two builds XOR 0). Stated counts match: 58 unit
  cells in columns 8-5-8-4-8-5-8-4-8, 116 phase shifters, 34 ports (4 x 58 = 2 x 99 links + 34). Scale 3.77 um/px
  [3.73-3.82] (350 um phase shifter, 10 mm die width, pad pitch). Drawn: 116 leads, 26 pads, 9 ground strips and a
  cross bar, 27 test couplers, 1277 fill squares. Withheld: 34 port couplers (under the fibre array), 91 pads and 4
  ground joins outside the picture, 7 remainders of test structures. Coordinator viewed the die compare, regions 1 and
  3 and the unit cell against Fig. 1(d): mesh, leads, strips, bundles and pads on the picture, electrodes and via
  positions as in the close-up. Fidelity and structure audits launched. Harness requests: FLOATING uses not counted in
  the allowlist (known), a deleted guide not reported by `ports` (caught by `optical` / `conn`), long schematic wires
  drawn across device boxes.
- 2026-12-14 23:01: catalalahoz2026 fidelity and structure audits done (0 high); topology (58 cells, 99 links, 34 ports),
  scale, 116 leads and ground nets re-derived independently; fix pass launched (D1581).
- 2026-12-14 23:10: stream U done, slug `rombouts2025-inp-8x8-bs-switch`: RUN PASS (checks 0 in 9 classes, LVS strict
  2084 exact / 39 withheld of 2123, 54 of 54 nets, negtests 17 / 17). The die is a sparse 8x8: the paper (p.6) says
  "sparse layout" and that not all ports could be connected; the build finds 48 of 64 paths (42 with a gate SOA, 6
  without), 46 gate SOAs (4 with pad and lead but no path), 42 splitter and 56 combiner MMIs, 531 crossings, 59 pads, 54
  leads. Scale 4.00 um/px [3.95-4.05] (4 x 4.6 mm cell, 60 um SOA spacing). Coordinator viewed the die compare and two
  shuffle regions: floorplan, gate stacks, shuffle bundles, splitters and pad rows on the picture; lead corners drawn
  square where the picture rounds them. Fidelity and structure audits launched.
- 2026-12-14 23:22: rombouts2025 fidelity audit
  ([report](audits/2026-12-14-rombouts2025-inp-8x8-bs-switch-fidelity-audit.md)): 1 high, 5 medium, 6 low; all 48
  paths confirmed (0 wrong, no gate missed). F1 high: S-bends drawn steeper (42-68 um minimum) than on the picture
  (90-125 um); coordinator agrees from the shuffle crop. Fix pass waits for the structure audit.
- 2026-12-14 23:25: catalalahoz2026 fix pass done (D1581): RUN PASS (LVS strict 924 exact / 136 withheld, negtests 20 /
  20, two builds XOR 0). Column 5 leads and every bundle re-measured (median 0.0 px), top left pad on cell 0, broad
  guide section 680 um drawn in the window, window 55 um, lead width kept at 9 um with the evidence (edge shadow
  explains the wider dark band), 101 schematic views with no wire through a box. Coordinator viewed the unit cell
  against Fig. 1(d) and four schematic panes: good. Final re-audit launched.
- 2026-12-14 23:30: rombouts2025 structure audit done (0 high; all 48 paths and 54 leads traced on the polygons); fix pass
  launched (D1583).
- 2026-12-14 23:35: catalalahoz2026 final re-audit: accept (D1584); last two small items and the scorecard dispatched.
- 2026-12-15 00:17: catalalahoz2026 published on Hugging Face (`jwt625/gdsii` commit dd71187; GDS sha256 a199786f..., LVS
  manifest d318e7df..., layer file 5cffc2c8...); `publish verify` OK on all three.
- 2026-12-15 00:28: catalalahoz2026 scorecard audited and ruled (D1585), 12 scorecards valid. rombouts2025 fix pass still running.
- 2026-12-15 01:38: rombouts2025 fix pass done (D1583): run all PASS, 9 check classes 0, strict LVS 2087 exact / 44 withheld, 54 / 54 nets, 18
  negative cases and 2 build guards, two-build XOR 0. Two targets missed: shuffle residuals (columns median 0.45 px, max 3.56; rows
  median 0.81, max 3.91; the bundles at 4-8 px pitch are not resolved) and 20 schematic wires in 16 views still crossing a box.
  Coordinator look at the full-die compare, shuffle and fan figures: no visible mismatch. Final audit launched.
- 2026-12-15 00:32: catalalahoz2026 gdsjam example prepared on a local branch (headless load: 924 / 1060 matched, the other 136 withheld).
- 2026-12-15 01:50: final audit of rombouts2025: 1 high, 2 medium, 4 low; last fix pass launched (D1586).
- 2026-12-15 02:08: rombouts2025 accepted (D1587): 1364 cells, 2095 components, 2628 connections, 519 crossings, strict LVS 2051 exact / 44
  withheld, nets 54 / 54, checks 9 classes 0, negative tests pass, two-build XOR 0.
- 2026-12-15 02:09: published on Hugging Face (`jwt625/gdsii` commit ef0d248; GDS sha256 7b8a2146..., LVS manifest b61464e4..., layer file
  6e9ac46e...); `publish verify` OK on all three. Scorecard being written.
- 2026-12-15 02:16: rombouts2025 scorecard audited and corrected (D1588), overall 3.9; `scorecard check` 13 valid, `publish verify` still OK. gdsjam PR 101
  merged, release web-v0.3.21 published. Atlas: 13 chips valid, harness tests 72 passed, app tests 728 passed, build ok, both chips load in the
  local build with 0 console errors; committed for deploy.
- 2026-12-15 02:26: live. gdsjam.com v0.3.21: 132 files compared with the deploy artifact, all equal on the last fetch (index.html was 367 bytes
  longer in the first one, 5 min after the deploy; added content not captured); both examples load, 0 console errors. Atlas: 295 of 308 files equal, the 13 HTML pages +1481 bytes each
  (Cloudflare script), none empty; both chips load in the Chips tab (924 / 1060 and 2051 / 2095), 0 console errors. Branch and worktree removed.
