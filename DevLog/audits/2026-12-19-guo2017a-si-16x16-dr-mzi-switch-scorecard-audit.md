---
title: "Scorecard audit: guo2017a-si-16x16-dr-mzi-switch"
date: 2026-12-19
mode: fresh-context, read-only (skill step j2, scorecard audit)
---

# Scorecard audit: guo2017a-si-16x16-dr-mzi-switch (2026-12-19)

**Verdict: 7 of 7 scores agree** (scale 3, placement 3, geometry 2, optical 3, electrical 3, completeness 3, review 3; overall
20 / 7 = 2.86 -> 2.9, under the 3.0 publication gate). The three borderline calls (geometry 2, scale 3, optical and electrical 3)
hold on the rubric anchors and the calibration chips, in both directions. Five note-text changes (C1-C5), no score change; no
note breaks the rules (all 97-105 characters, no internal tokens).

| | Card | Mine |
|---|---|---|
| Overall | 2.9 (20/7) | 2.9 (20/7 = 2.857) |
| Above the 3.0 gate | no | no |

Read: `.claude/skills/pic-layout-reconstruct/SKILL.md` step j2, `pic_layouts/SCORECARD.md` in full, the chip's `scorecard.yaml`,
`params.md`, tag counts of every `config/*.yaml` and `netlist.yaml`, `config/cells.yaml` line by line, the 2026-12-18 fidelity (F3 in
full) and structure audits (verdicts), the 2026-12-19 final audit in full, DevLog-042 (D1740, D1747, D1749, progress lines 23:18-01:43),
the scorecards of all 21 other chips (rationale lines of ding2017, stabile2016, rombouts2025, doerr2015, murakowski2024,
jayatilleka2019, rizzo2023 rx, catalalahoz2026, ikeda2020, gehl2017) and the stabile2016 scorecard audit as format example. No paper,
picture or compare image opened (step j2: record only). Paths are relative to the chip folder unless they start with `DevLog` or
`pic_layouts`.

## Run

`uv run python -m pic_layouts.harness.run --chip pic_layouts/chips/guo2017a-si-16x16-dr-mzi-switch all` (2026-12-19 01:46:57, logs
`.scratch/run_*_20261219-014657.log`): RUN PASS. Build: 280 fan seams, 4 loop seams, 56 elements, 36 couplers, 232 pads, guards clean,
485 cells. Checks: 9 classes 0 (wg, optical, metal, ports, bends, conn, nets, etch, active); conn 1570 optical connections, findings 0,
432 drawn ends abutting a withheld end and 14 connections with no drawn end not checked; nets 896 electrical connections; smallest
centre-line radius 19.93 um. LVS strict: exact 2337, none 340, strict findings 0, errors 0, nets 281 = 281, 10 stated counts ok,
`clear_wires` 0 in 414 views. lyp 13 entries, preview, negtests 20 / 20 (a-t) and guards g0-g11 caught. `outputs/layout.gds` sha256
d9b421ce2b9b2d9b0a4d7574b6b1346ef9b9fe827238e1d0e959ecbe6de29cff, equal to the fix pass 3 line (DevLog-042 01:42).
`uv run python -m pic_layouts.harness.scorecard check`: 22 scorecards valid.

Withheld entries in the manifest (components with no layout path), my count: 280 lead runs (`se*_route_{hu,hc,hl,pn,pp}`), 32
coupler guides (`wi*`, `wo*`), 12 crossed MMIs between drawn guides (`x*_c*`), 10 hidden link pieces (`h*_a` 3, `h*_b` 3, `h*_m` 4,
the last carrying crossings), 2 link aggregates (`x*`, stages 1-2 and 4-5), and 4 single entries (`edge_band_drops`, `test_leads`,
`dark_band`, `dummy_fill`) = 340. Matches the basis ("10 hidden link-piece entries ... and the stage 1-2 and 4-5 links as aggregates"
= the "12 hidden link entries" of the LVS line).

Tag counts (own): `config/cells.yaml` paper 13 / measured 8 / estimate 2 / assumed 37; `config/placement.yaml` 3 / 30 / 4 / 3;
`config/scale.yaml` 4 / 8 / 2 / 0; `netlist.yaml` 3603 / 2896 / 345 / 4075; atlas 0 everywhere. All equal to the basis.

## Per aspect

| Aspect | Given | Mine | Agree | Reason (deciding anchor) |
|---|---|---|---|---|
| Scale | 3 | 3 | yes | One stated line: the 127 um fibre-array pitch (Shen et al. 2019 p.6) located on the 34 coupler stems, 23.62 px, 5.377 um/px, +-0.33 % (fidelity audit F3 re-measured both sides of the seam, 23.55-23.81 / 23.58-23.61 px). The coupler pitch equals the array pitch because one array couples all couplers at once; I accept it as located (what it measures, the coupler pitch, is on the picture). Without a conflict this is anchor 4. The printed 12.1 mm and 4.6 mm arrows are drawn around the photograph (tips at the frame) and read 6.21-6.29 / 5.59-5.75 um/px, 4-17 % above the range used. Rubric: "an arrow drawn around the photograph counts", "a value printed in two places is judged where each copy is located: an arrow at its ends", "an audit's reasoned rejection does not remove the conflict". The coordinator ruling (D1747, F3: the arrows give the whole die, the photograph covers 0.84-0.89 of its length and is cropped at the bottom) is a reasoned explanation and correctly removed "conflict" from params, chip.yaml and layers.yaml, where it read as "the paper disagrees"; it does not change the rubric reading of the arrow copy. The Shen p.6 text copy is a die size judged at the die outline, which is not on this picture: neither line nor conflict. So one conflict, cap 3; the anchor-5 exception needs two agreeing lines, there is one (pad and element pitches are isotropy checks, no stated length). Same situation as doerr2015 (arrows span the photograph, not the chip, rejection audited, 3); unlike rizzo2023 rx / tx (arrows outweighed by two lines, 5). Not 4. Note wording: C1 |
| Placement | 3 | 3 | yes | Anchor 3 by the merged-region clause ("any part of the circuit placed by estimate where the picture does not resolve it (merged with a neighbour) is a region placed approximately, whatever its size; the note says how many"): the single fan leads between the measured outermost and innermost brackets are spread by even pitch (`params.md` Fans, `[estimate: the leads at 3-4 px pitch are not separated]`); one disc under the white label `[estimate]`. Every resolved feature within about 1 px (final audit: link legs, corners and 12 crossings on the picture ridges within 1 px at 4x; fan envelopes of B and F within about 1-3 px; element port separation and seam shift fixed). Not 4: the estimated leads are a region placed approximately. Not 2: nothing is drawn where the picture shows nothing; hidden pieces are withheld, not drawn. As rombouts2025, ikeda2020, ding2017, stabile2016 (3). Weak point: the pass 3 test leads (16 row leads, 32 disc leads) were placed by the builder only, no audit or coordinator overlay recorded (DevLog-042 01:42-01:43); does not change 3. The note does not give the count the clause asks for: C2 |
| Geometry | 2 | 2 | yes | Main devices (the dual-ring MZI element: MMIs, rings with heaters and PIN diode; crossings): ring radius 10 um, coupling length 4.2 um, gap 0.2 um, 500 nm and 2 um guide widths, grating period and etch stated; the 2 x 2 MMI is a gdsfactory default, so anchor 4 fails ("defining dimension of one of them assumed"). Anchor 3 "mostly measured on the picture" fails too: at 5.4 um/px the element is three dots; only the ring-centre spacing, port separation, middle-trench position and lead rows are read inside it. The heater and PIN diode, the two tuning devices, are wholly assumed (width, tabs, vias, landings, P+ band, cuts, contacts), as are taps (gap, length, offset), grating fill / periods / width / tapers and trenches: 37 of 60 tagged cell values assumed. Anchor 2 "many dimensions assumed (tool defaults, typical values)" holds. Not 1: the ring, the device that sets the switching response, and all guide widths are stated; pads, fans, link guides and pad openings are measured; netlist tags are 37 % assumed. Calibration: ding2017 kept 3 with the MMI assumed because both active devices had stated lengths and pads, feet, corners were measured (17 assumed of 43); here both active devices are assumed and 37 of 60. doerr2015 3 had its couplers, heaters and delay lines measured; jayatilleka2019 3 had a 0.12 um/px close-up. murakowski2024 2 is the nearer match. Note wording: C3 |
| Optical | 3 | 3 | yes | Topology established: the stated Benes network, 88 crossings as link inversions 28 / 12 / 4 / 4 / 12 / 28, 10 stated counts pass, the fidelity audit reached all 16 outputs from gc_in01 and gc_in16, the final audit reproduced the Fig. 3(a) path, and its own bend traces confirm the stage 2-3 and 5-6 maps. Parts inside the chains are withheld: all 88 crossed MMIs, the link pieces under the fans and in unresolved field parts, the stage 1-2 and 4-5 links whole (aggregates). Anchor 3 "parts inside the chains withheld" (as rizzo2023 rx, 3); coupler-to-port order `[assumed]` and stage order `[estimate]` also fit anchor 3 ("links assumed by convention"). Not 4: drawn chains are not continuous; anchor 4 allows only end parts withheld. Not 2: the netlist chains are not broken (aggregates carry the connections; conn 0 findings) and the topology is stated, not partly unknown; the stage order rests on guide bundles, mirror symmetry and the confirmed bend maps, an assignment, not an unknown topology. The amount withheld is large (of each 7-element path mostly element interiors and short visible runs are drawn), but anchor 3 sets no quantity. The note understates it: C4 |
| Electrical | 3 | 3 | yes | Drawn: 280 element leads to x +-97 um, 280 fans as nested brackets to their measured turn, 232 pads, the die-edge band, the long line and riser, 16 row leads and 32 disc leads (pass 3); 281 nets labelled, metal 0 short / 0 floating. Withheld: the 280 runs from fan ends to pads or band, one entry per lead, with a specific reason (lead-to-pad assignment not resolved: 0.61-0.68 pad per lead), band drop leads, test-lead pieces under the red dashes and the label. No element net reaches a pad, so not "a few short joints" (anchor 4 fails). Anchor 3 "partly drawn; the rest withheld with specific reasons". Not 2: element leads, fans, all pads and the band are drawn, so not "mostly withheld" by part count (no withheld-to-drawn length ratio is recorded); not netlist-only. As gehl2017 (pads and leads drawn, lines between withheld, 3), ikeda2020 and catalalahoz2026 (3) |
| Completeness | 3 | 3 | yes | My LVS run: 2337 exact, 0 alias, 0 geometry, 340 none, total 2677 = 87.30 %, inside 75-90 %. Entries counted as they are (rubric): one per lead run, and aggregates that stand for many link pieces and 76 crossings. As catalalahoz2026 (87 %, 3) and ikeda2020 (82 %, 3) |
| Review | 3 | 3 | yes | Fidelity (FAIL, 2 high / 3 medium / 5 low) and structure (0 / 3 / 9) audits; both highs fixed in passes 1-2 and verified by the final audit (0 high, 1 medium N1, 5 low), so "audits passed" holds. Pass 3 fixed N1, N2, N4, N5, N6 (N3 bend shape recorded, open); pass 3 not re-audited and no coordinator overlay of it recorded in DevLog-042. No owner review (DevLog-042 request is a queue run). Anchor 3 "audits passed; not yet reviewed by the owner, or known open defects". Not 4: no owner feedback. As ding2017, stabile2016, jayatilleka2019, rombouts2025 (3). The note omits the un-rechecked pass 3: C5 |

## Basis lines checked

| Basis claim | Source | Result |
|---|---|---|
| 23.62 px coupler pitch, 5.377 [5.359-5.395], +-0.33 % | `params.md` Picture and scale, fidelity audit F3 | true |
| Arrows imply 6.21-6.29 and 5.59-5.75 um/px; switch 0.84-0.89 of die length; bottom cropped | fidelity audit F3 | true |
| Placement tags paper 3 / measured 30 / estimate 4 / assumed 3 | own count | true |
| Final audit F1 compares (B outer west 524 vs 523-527, east 690.7 vs about 693; F outer west 1477) | final audit Earlier findings | true |
| Cell tags 13 / 8 / 2 / 37 / 0; netlist 3603 / 2896 / 345 / 4075 / 0 | own count | true |
| conn 1570, findings 0, 432 drawn ends abutting withheld ends | my run | true |
| Checks 9 classes 0, metal 281 / 281, nets 896 | my run | true |
| LVS 2337 / 340 = 87.30 %, strict 0, 10 counts | my run | true |
| GDS d9b421ce... equal to the pass 3 line | my sha256 | true |
| Audit counts 2 / 3 / 5, 0 / 3 / 9, final 0 / 1 / 5 | audit files | true |
| "pass 3 not re-audited, no coordinator overlay recorded" | DevLog-042 01:42-01:43 (last lines) | true |
| Scale basis cites doerr2015 / rombouts2024 / gehl2017 at 3 | their scorecards | true |

Notes: no internal ids, decision ids, DevLog references, finding ids or `cmp_` / `lit_` tokens (grep: 0). Lengths 97-105
characters, none over 110.

## Changes

No score changes. Text only; each new note checked at 102-108 characters, no internal tokens.

### C1 (low) Scale note: "arrows conflict" contradicts the coordinator ruling in plain reading

The rubric term is right (the arrow copy is a conflict for scoring), but in the gallery popover "arrows conflict" reads as "the paper's
size disagrees with the layout", which the ruling (D1747, F3) says is not so: the arrows give the whole die, larger than the
photograph. State the reading, as doerr2015 and rizzo2023 do ("the width arrow of the review gives 1.66", "size arrows read 2-7 % high").

```yaml
  scale:        {score: 3, note: "127 um fibre pitch on the couplers: 5.377 um/px (+-0.33 %); 12.1 x 4.6 mm whole-die arrows read 4-17 % high"}
```

(6.21-6.29 / 5.377 = 1.155-1.170; 5.59-5.75 / 5.377 = 1.040-1.069.) Basis "Scale, conflict: ..." stays; add at its end: `The note
names the reading, not the word conflict, after the coordinator ruling; the rubric conflict stands`.

### C2 (low) Placement note: the merged-region clause asks for the count

Per column side the innermost bracket (at the lead end) and the outermost (band edge) are measured; the leads between are spread by
pitch: 7 columns x (24 - 2 output-side + 16 - 2 input-side) = 252 of 280 (my derivation from `params.md` Fans; the builder should
confirm the count if the innermost and outermost are not measured on every side).

```yaml
  placement:    {score: 3, note: "Element dots, pads, fan edges, link guides within about 1 px; 252 inner fan leads spread by even pitch"}
```

Basis "Placement scored 3: ...": add `Not checked by an audit or overlay: the pass 3 test leads (builder's measurements only)`.

### C3 (low) Geometry note: the grating period and etch are stated

"MMI and gratings tool defaults" overstates: the grating period 0.63 um and etch 70 nm are stated (Shen p.6); fill, periods, width and
tapers are defaults.

```yaml
  geometry:     {score: 2, note: "Ring radius, gap, guide widths, grating period stated; MMI a tool default; taps, heaters, diodes assumed"}
```

Basis "Geometry scored 2: ...": add `Both tuning devices (heater, PIN diode) are wholly assumed, where ding2017 (3) had both active device lengths stated`.

### C4 (low) Optical note: understates what is withheld inside the chains

"Link pieces under fans" omits the stage 1-2 and 4-5 links withheld whole and the unresolved field parts.

```yaml
  optical:      {score: 3, note: "Benes topology complete in the netlist; most link guides, all 88 crossings and the coupler guides withheld"}
```

### C5 (low) Review note: the last fix pass is not re-checked

The note says "fixed and checked" for the high findings, which is true, but omits that the final audit's medium (test leads) was fixed
in a pass that no audit or overlay checked, a known open item the basis records.

```yaml
  review:       {score: 3, note: "Three audits; both high findings fixed and checked; last medium fixed, not re-checked; not reviewed by owner"}
```

Last basis line: replace "no scorecard audit yet" with `scorecard audit 2026-12-19: 7 of 7 agree, notes C1-C5`.

## Doubts recorded (no change proposed)

- Geometry 2 vs 3: the case for 3 is the stated ring (radius, coupling length, gap) and guide widths; it fails "mostly measured" because
  the element is not resolved, and both tuning devices and the MMI are assumed. Between two anchors the lower; 2.
- Scale 3 vs 4: if the coordinator wants a whole-die arrow that is explained by a second picture (Fig. 4(b) die proportions) to be a
  check rather than a conflict, that needs a rubric change, not a scorecard edit; today's wording ("an arrow drawn around the
  photograph counts", "an audit's reasoned rejection does not remove the conflict") and doerr2015 (3) decide it. Changing the rubric
  would also reopen doerr2015.
- Optical 3 vs 2: the withheld share is large, but the anchors set no quantity and the netlist chains are complete; 3.
- Electrical 3 vs 2: "mostly withheld" is not met on the record (leads, fans, all pads drawn); no length ratio of withheld to drawn
  metal is recorded, so this rests on the per-lead structure, not a measurement.

## Not checked

- The paper, the pictures and the compare images were not opened (step j2: record only).
- Pass 3 drawings (test leads, lines 9 and 11) were not compared with the picture by anyone in the record.
- Negative tests reviewed only by their PASS lines.
