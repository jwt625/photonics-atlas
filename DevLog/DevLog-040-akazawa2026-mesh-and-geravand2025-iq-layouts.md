# DevLog-040: akazawa2026 InGaAsP/Si programmable mesh and geravand2025 microring I/Q transmitter layout reconstructions

Created 2026-12-16. Decision range reserved: D1660-D1679 (above the literature stream's D1640-D1659, which day 233 continues from D1649).

## Request (2026-12-16, Wentao)

"read skill and run today's paper caching & ingestion, as well as two PIC reconstructions."

## Candidate survey (2026-12-16)

The queue of DevLog-024 was empty. Caption scan repeated (`cache/pic_layout_survey/scan.py`, output `cands_20261216.jsonl`): 3394 cached
papers, 659 with a chip-picture caption, 95 of them cached since the first survey. The coordinator looked at the figure pages of 27 papers,
new ones and earlier ones the first survey had not inspected. um/px values are estimates from the stated die size or bar.

| Rank | Paper | Chip | Picture | License | Note |
|---|---|---|---|---|---|
| 1 | eo/akazawa2026 | 4 x 4 programmable mesh, InGaAsP/Si hybrid MOS phase shifters | Fig. 3(a) p4, 7310 x 1767 px, 500 um bar, about 0.75 um/px | arXiv nonexclusive | sharpest paper picture so far; every lead and most guides visible; taken here |
| 2 | eo/geravand2025 | coherent transmitter with four microring modulators (AMF) | Fig. 4(b) p8, about 2070 px wide, 100 um bar, about 1.9 um/px, three close-ups with bars | CC BY 4.0 | stated ring dimensions; annotation lines drawn over the picture; taken here |
| 3 | doerr2011b | core-, wavelength- and polarization-diversity receiver (Bell Labs), 4.0 x 1.5 mm | Fig. 3 complete waveguide layout + Fig. 4 photograph p2, 1025 px | IEEE, restricted | full waveguide layout printed in the paper |
| 4 | jayatilleka2019 | 16 x 16 ring switch, 2.35 mm | Fig. 5 p5, 3250 x 1403 px composite, cell close-up | arXiv nonexclusive | 256 equal cells |
| 5 | ding2017 | 4 x 4 InP MZI-SOA dilated Benes switch, 6 x 4 mm | Fig. 3 p3, 2000 px | IEEE, restricted | layout drawing beside the photograph |
| 6 | stabile2016 | 4 x 4 InP ring switch matrix | Fig. 2 p2, 1319 x 488 px, mask drawing and photograph | IEEE, restricted | mask drawing with names |
| 7 | guo2017a / shen2019a | 16 x 16 ring-assisted MZI Benes switch, 12.1 x 4.6 mm | Fig. 4(a), 2050 px | IEEE / Optica | metal covers most guides |
| 8 | chen2011a | 40-channel SiN AWG receiver, 6.5 x 5 mm | Fig. 1 p1, 1025 px | IEEE, restricted | layout drawing and photograph |
| 9 | ma2015 | 4-channel polarization-insensitive WDM receiver | Fig. 3 p7, 300 um bar | Optica OA | small raster |
| 10 | doerr2009 | silicon coherent receiver | Fig. p3, about 1000 px | IEEE, restricted | small circuit |

## Scope

Two chips through the `pic-layout-reconstruct` skill, end to end: steps a-i, two fresh-context audits per chip, fix passes, final re-audit,
audited scorecard (hold below 3.0), publish, gdsjam examples PR and release (owner 2026-12-13 and 2026-12-15).

| Chip | Slug | Source |
|---|---|---|
| Akazawa et al., "Ultralow-power, high-speed programmable Si photonic circuits with InGaAsP membrane", arXiv:2609.24611 (2026) | `akazawa2026-ingaasp-si-mesh` | `references/eo/akazawa2026/` (10 p) |
| Geravand et al., "Ultrafast coherent dynamics of microring modulators", Nature Photonics (2025), doi 10.1038/s41566-025-01686-1; arXiv:2412.17986 | `geravand2025-si-mrm-iq-tx` | `references/eo/geravand2025/` (34 p) |

## Plan

- Stream X (agent): akazawa2026, steps a-i. Stream Y (agent): geravand2025, steps a-i.
- Coordinator: inspects each result, then audits, fix passes (budget two), final re-audit, scorecard, local gdsjam look, publish, close-out.
- Agents do not edit the harness, CONVENTIONS.md, the skill, other chips, `data/` or `references/`; no commits, uploads, servers or `open`.

## Decisions

| id | decision | by |
|---|---|---|
| D1660 | Chips taken from the new survey: the two with the best native resolution and visible routes, both with stated dimensions | coordinator |
| D1661 | akazawa2026 fidelity audit F1 accepted: the original Fig. 3(a) is published unmodified; the 1,700-value shift table is replaced by a height-only shift with few nodes, used for comparison only; measured rms and maximum go into params.md | coordinator |
| D1662 | akazawa2026 fidelity F2-F10 and structure S1-S3, S5-S8 accepted for one fix pass. S8: pad contact guard and spare-pad nets; the lead notch stays open (no lead width is stated). F10: dates stay the publication day | coordinator |
| D1663 | Schematic wires through foreign boxes, two nets on one line, and wires that stop short of a terminator (akazawa2026 S4 / F9, geravand2025 F1): fixed in the harness as an opt-in netlist `schematic` setting with a check that reports such wires, so the 15 published chips stay byte-identical; both new chips switch it on | coordinator |
| D1664 | geravand2025 fidelity F1-F10 and structure S1-S10 accepted for one fix pass (F6 against S6: both trench columns re-measured first). S11: the date stays the publication day; S12: no reformatting | coordinator |
| D1665 | Harness gaps from the geravand2025 audit (terminals and leads in no connection, continuity of closed rings, centring of ring heaters, via enclosure, etch over metal) are deferred to a separate harness round; the chip carries its own build guards | coordinator |
| D1666 | akazawa2026 final audit (verdict publish, 0 high / 0 medium / 7 low): N1-N6 applied before the upload, N7 (blind port order in two views) only if the view reads better. "Outputs" stays split in two schematic blocks | coordinator |
| D1667 | geravand2025 final audit (0 high / 1 medium / 5 low): N1-N6 all applied before the upload; the auditor tested N1 and the N2 limits on a copy, so no further audit, only a coordinator check of the changed regions | coordinator |
| D1668 | Scorecards ([audit](audits/2026-12-17-akazawa2026-geravand2025-scorecard-audit.md): 13 of 14 scores agree). Accepted: akazawa2026 placement 3 -> 4, because the only offset is in the picture (overall 3.9 -> 4.0); geravand2025 4.0 unchanged, its scale 5 holds only because the two disagreeing close-up bars are not counted as conflicts, the reading used for the rizzo2023 transmitter (D1629), now written into the rubric. Four rubric clarifications added; no other chip's score changes. Both above the 3.0 gate | coordinator |
| D1669 | geravand2025 known difference left: one cut guide of the neighbouring circuit has a 6.24 um corner where the picture shows about 15 um. It is not part of the described transmitter; accepted | coordinator |

## TODO

- [x] Stream X: akazawa2026 steps a-i
- [x] Stream Y: geravand2025 steps a-i
- [x] Coordinator inspection; audits (fidelity + structure) per chip; fix passes; final re-audit; acceptance
- [x] Scorecards written, calibrated, audited
- [x] Hugging Face publish + verify, atlas commit + deploy, gdsjam PR merged + web release
- [x] Learnings recorded, skill queue and wave-sizing table updated

## Progress log

- 2026-12-16 22:56: skill and DevLogs 023, 024, 039 read; survey done; both pictures viewed at native resolution; builders dispatched.
- 2026-12-16 23:41: stream X done, slug `akazawa2026-ingaasp-si-mesh`: RUN PASS (96 cells, 396 components, 267 connections, checks 0, LVS strict 395 exact /
  1 withheld (dummy fill), nets 59 / 59, negative tests 24 / 24, two builds equal). Scale 1.324 um/px [1.314-1.328]. Coordinator viewed the full die, the input
  layer and columns 4-5: guides, electrodes and leads on the picture. Fidelity and structure audits launched. The picture is published hidden by default,
  as for the other arXiv and restricted figures (DevLog-024 D1273).
- 2026-12-16 23:45: stream Y done, slug `geravand2025-si-mrm-iq-tx`: RUN PASS (109 cells, 189 components, 174 connections, checks 0, LVS strict 189 exact, nets 30,
  negative tests 27 / 27, two builds equal). Scale 1.922 um/px [1.917-1.930]. The text names three micro-heaters, the picture shows one per arm plus the I/Q one: five
  drawn, conflict recorded. Coordinator viewed the full die, the right third at 3x, and the ring and tunable-coupler close-ups: on the picture; the thin fill
  strips of the tunable coupler show two rows where the close-up has one. Fidelity and structure audits launched.
- 2026-12-17 00:00: structure audits back, both without a high finding (akazawa2026 4 medium / 4 low; geravand2025 4 medium / 8 low). Fix pass 1 running on
  both chips; a harness agent adds the schematic wire setting (D1663).
- 2026-12-17 00:12: fix pass 1 done on both chips (checks 0, strict LVS 0 findings, negative tests all caught; akazawa2026 97 cells / 397 components / 436 connections,
  geravand2025 109 / 189 / 174). Coordinator viewed the comparison crops: akazawa2026 on the picture; geravand2025 thin fill strips at the tunable couplers two rows deep
  where the close-up shows one, sent back.
- 2026-12-17 00:26: harness setting `schematic: {views: true, clear_wires: true}` in (new `clear_wires.py`, `--clashes` count, strict finding per clash, tests). Clashes on
  scratch copies 104 -> 0 (akazawa2026) and 99 -> 0 (geravand2025); the exports of the 16 chips with a built GDS are byte-identical with the setting off. Meant for views of
  up to about 40 wires; four large chips did not finish with it. Both chip agents switch it on.
- 2026-12-17: akazawa2026 final audit back, GDS unchanged by its findings; low text fixes and scorecard running.
- 2026-12-17 00:51: akazawa2026 text fixes in (GDS unchanged, manifest 5a0e9c62...), looked at in a local gdsjam build: 42 views open, 395 / 397, no page error;
  scorecard 3.9 written. geravand2025 final audit back, last fix pass and scorecard running.
- 2026-12-17: both scorecards audited, 4.0 each. geravand2025 last corrections checked on the figures; all 19 of its schematic views and 30 of the 42 akazawa2026
  views looked at in a local gdsjam. Both uploaded to Hugging Face `jwt625/gdsii` and verified (HTTP 200, size and sha256 equal):

  | Chip | Commit | gds | lvs.json | lyp |
  |---|---|---|---|---|
  | `akazawa2026-ingaasp-si-mesh` | `3a13f1438edee500fb7ee8dcd16fbfe8ebf64507` | 3ca9ee3b1775c1ff... | 5a0e9c626ed0ea64... | 1e3d5c7b695e6d38... |
  | `geravand2025-si-mrm-iq-tx` | `b752421164bc469d4f196c87fd6eb4a65cb134ef` | 944ae039652aa7ea... | cf47cba499fc0e15... | e874765517a3f388... |
- 2026-12-17 01:18: live. Atlas commit `ed994f0`: 317 files checked against the deploy artifact, 304 equal, 13 HTML pages +1481 bytes each as on earlier
  deploys; both chips open in the Chips tab without console errors. gdsjam PR 103 merged (`a5079d0`), release `web-v0.3.23`: 136 files, 135 equal, index.html
  +367 bytes (Cloudflare analytics script); the bundle names all six new files and both `?example=` links load. Branch and worktree removed.

## Deferred

- Harness gaps of D1665.
- The lists of DevLog-036 and DevLog-039 stay open.
