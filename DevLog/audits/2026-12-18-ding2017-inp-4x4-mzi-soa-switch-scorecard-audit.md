---
title: "Scorecard audit: ding2017-inp-4x4-mzi-soa-switch"
date: 2026-12-18
mode: fresh-context, read-only (skill step j2, scorecard audit)
---

# Scorecard audit: ding2017-inp-4x4-mzi-soa-switch (2026-12-18)

**Verdict: 6 of 7 scores agree.** The one disagreement is placement: card 4, mine 3 (C1). Two notes and two basis lines are stale or loose (C2-C4).

| | Card | Mine |
|---|---|---|
| Overall | 4.0 (28/7) | 3.9 (27/7 = 3.86) |
| Above the 3.0 gate | yes | yes |

Read: `.claude/skills/pic-layout-reconstruct/SKILL.md` step j2, `pic_layouts/SCORECARD.md`, the format example
`DevLog/audits/2026-12-18-doerr2011b-si-mcf-diversity-rx-scorecard-audit.md`, the chip's `scorecard.yaml`, `params.md`, `config/scale.yaml`,
`config/placement.yaml`, `config/cells.yaml`, tag counts of `netlist.yaml`, `outputs/lvs/report.md`, `.scratch/run_checks_20261218-232808.log`,
the fidelity, structure and final audits of 2026-12-18, DevLog-042 (D1740-D1742, progress lines 22:58-23:29) and the 19 other scorecards. No paper,
picture or compare image opened (step j2: record only). Paths are relative to the chip folder unless they start with `DevLog` or `pic_layouts`.

## Per aspect

| Aspect | Given | Mine | Agree | Reason (deciding anchor) |
|---|---|---|---|---|
| Scale | 4 | 4 | yes | Anchor 4: one stated line located at both ends, the 6 mm arrow (ticks 1723.5 px, 3.481) and the die outline (1739.9 px, 3.448); used 3.44-3.49 = +-0.7 %. Not 5: the second candidate line, the 1000 / 900 um modulators, has its ends read only within 1-5 px of the pad columns (fidelity audit), +-2.1 % (3.40-3.55), above the 2 % of the level claimed, so a check (rubric: located within the interval of the level claimed). The 6 mm text ("4 mm x 6 mm sector") is the same value as the arrow, not an independent line (see R1). Round pads are not a stated value, so no conflict; vertical about +-4 % is within 5 %. Same level as jayatilleka2019 and poet (die size alone, 4) and akazawa2026 (second length with assumed extent, 4) |
| Placement | 4 | **3** | no | Anchor 3 "some regions placed approximately": 4 of the 16 shuffle tracks are `[estimate]` in `config/placement.yaml`, two verticals under the annotation box line (in34_d1 1572-1580, in34_d2 1564-1572 px) and two levels merged with a neighbouring guide (out34_a1 1029-1034, out34_b1 1139-1146 px). Part of the circuit is hidden or unresolved and placed by estimate, which geravand2025 (hidden combiners estimated to 2 px, 3) and fandino2016 (edge-guide runs by estimate, 3) score 3. See C1 |
| Geometry | 3 | 3 | yes | Anchor 4 fails by the main-device clause: the 2 x 2 MMI, which carries the MZI function, is wholly `[assumed]` (180 x 8 um, ports, fans; `config/cells.yaml` lines 15-18). Anchor 3 holds: modulator and SOA lengths stated, pads, L-pad feet, bars, transitions, SOA-row and shuffle corners measured, arm pitch, electrode, lead, foot width estimated. Same situation as rombouts2025 (MMI estimated, guide width and crossing assumed, 3) and jayatilleka2019 (crossing core assumed, 3). Doubt toward 2 as the card says (cells.yaml 17 assumed against 11 paper, 11 measured, 4 estimate); not 2 because most assumed values are markers, insets and windows, and netlist tags are 897 paper / 1105 measured against 296 assumed |
| Optical | 5 | 5 | yes | Anchor 5: lanes end to end (each of 8 input guides reaches all 8 outputs; a path passes 4 switches, 8 MMIs, 4 SOAs; final audit's own graph walk), shuffle mapping and 8 crossings as Fig. 3(a), in-block crossings as Fig. 2; checks 9 classes 0, conn 0 (log 23:28); only unmated ports are the 16 facet ends; facet guides drawn to the die edge as stubs (no converter stated), nothing on the optical path withheld. As akazawa2026 and doerr2011b (5); unlike rombouts2024 / 2025 (facet couplers withheld, 4) |
| Electrical | 4 | 4 | yes | Anchor 4 by the rubric's contact clause: 64 pads, 64 leads, 32 electrodes, 32 L pads all traced and drawn (nets 64 = 64, active 0), but SOA strip width and contact windows and the pad windows are `[assumed]` ("assumed contact dimensions inside a device count as a few widths assumed"). Substrate contact exempt. As doerr2011b, doerr2015, jayatilleka2019 (4); rombouts2025 (5) had no assumed contact |
| Completeness | 5 | 5 | yes | `outputs/lvs/report.md`: exact 444, none 2 (die marks), total 446 = 99.55 % |
| Review | 3 | 3 | yes | Anchor 3: fidelity (0 / 2 / 6) and structure (0 / 3 / 3) audits passed, fixes verified by the final audit (0 / 1 / 2); N1-N3 applied, accepted and the lead fix looked at by the coordinator on a 3x compare (DevLog-042 23:28, 23:29). No owner review, so not 4. Note and basis wording stale, see C2 |

## Basis lines checked

| Basis claim | Source | Result |
|---|---|---|
| 6000 / 1739.9 = 3.448, ticks 1723.5 px = 3.481; used 3.448 [3.44-3.49], +-0.7 % | `config/scale.yaml` die_width_arrow | true (3.4485, 3.4813; half range 0.72 %) |
| Height 1067.9 px, 3.746 / 3.824; stretch 1.0862 (1.086-1.099) | `config/scale.yaml` die_height_arrow | true (3.7457 / 3.4485 = 1.0862) |
| Modulator 287.5 px (3.478) and 259.7 px (3.466), ratio 1.107 vs 1.111 | `config/scale.yaml` | true (287.5 / 259.7 = 1.107) |
| Band ends within 1-5 px of the pad columns on 12 of 16 stages | fidelity audit, Stated values | true |
| Diagonals stretch 1.075-1.116; round pads 0.96-1.10, median 1.019 | `config/scale.yaml`, fidelity F1 | true |
| Pads median 0.84 px, max 2.28 px; overlays within 1-2 px; SOA feet 1.2 px west | fidelity audit Placement; final audit | true |
| N1 fixed: `pm.lead_land_um 45.0 [measured: range 40-55]`, rebuilt 23:26 | `config/cells.yaml` line 26; `outputs/layout.gds` 23:26, sha256 b321b262... | true |
| "no overlay of the fix in the record yet" | DevLog-042 23:29 | stale: the coordinator looked at the 3x compare of the input 1-2 stage A electrode after scoring (C2) |
| placement.yaml: paper 1, measured 12, estimate 4, no assumed | own tag count | true; the card's doubt names only the two verticals, the other two estimates are the merged levels out34_a1 / out34_b1 (C1) |
| cells.yaml: paper 11, measured 11, estimate 4, assumed 17; netlist: 897 / 1105 / 32 / 296, atlas 0 | own tag count | true |
| CHECKS PASS, 9 classes 0 (run 23:28) | `.scratch/run_checks_20261218-232808.log` | true |
| LVS exact 444, none 2, strict 0; manifest 644047 bytes 23:26 | `outputs/lvs/report.md`, `outputs/lvs/*.lvs.json` | true |
| Audit counts 0/2/6, 0/3/3, 0/1/2 | the three audit files | true |
| "none of the three re-audited or logged by the coordinator in DevLog-042 yet" | DevLog-042 23:28 ("N1-N3 in ... accepted"), 23:29 | stale (C2) |
| Calibrated against 19 other scorecards | `pic_layouts/chips/*/scorecard.yaml` | true (20 files with this one; stabile2016 and guo2017a have none yet) |

Notes: all seven are plain words, no internal ids, decision ids or DevLog references (grep for `D1\d{3}`, `DevLog`, `lit_`, `cmp_`, finding ids: 0).
Lengths 86-104 characters. `uv run python -m pic_layouts.harness.scorecard check`: "20 scorecards valid", this chip "overall 4.0 (4, 4, 3, 5, 4, 5, 3)".

## Findings

### C1 (medium) Placement: estimated shuffle tracks give 3, not 4

`config/placement.yaml` lines 49-50 and 57-59 tag four of the 16 shuffle positions `[estimate]`: the verticals of input 4 under the annotation
box line (row peaks move from 1570.2, box line alone, to 1573-1575 where the guides join it) and the levels of out34_a1 / out34_b1, where the
guide merges with the lower input. These parts of the circuit are not resolved on the picture and were not compared with it after placing (they
cannot be), so the rubric's "a region placed by pitch or a line fit ... compared with the picture and fitting counts as measured" does not apply.
Anchor 3 ("some regions placed approximately") holds; between 3 and 4 take the lower. Precedent: geravand2025 placement 3 rests on exactly this
("hidden combiners estimated to 2 px"; its doubt toward 4 says "there no part of the circuit itself was hidden"), fandino2016 3 (edge-guide runs by
estimate), rombouts2025 3 (bundles by pitch). The 4s (jayatilleka2019, doerr2011b) placed their covered parts by fits that were compared and fit.

- **Doubt toward 4:** four tracks of 16, ranges +-2.5-4 px, about one picture line width; every pad, lead, L pad, SOA row, modulator band and
  crossing is measured, and the offsets found (leads, L-pad feet) were fixed. The rubric does not say how large a region must be (R2).
- **Also:** the lead fix residual rests on the coordinator's look at one stage (input 1-2 stage A); a second compare of output 3-4 stage B
  exists in `.scratch/` but is not cited in the record. Not a score issue.
- **Effect:** overall 4.0 -> 3.9.

Edit `scorecard.yaml`, placement line:

```yaml
  placement:    {score: 3, note: "Pads, lanes, L pads within 1-2 px; leads 10 px off, fixed; 4 shuffle guides hidden or merged, estimated"}
```

Replace the basis line "Placement scored 4: ..." with:

```yaml
  - "Placement scored 3: anchor 3 'some regions placed approximately' holds: 4 of the 16 shuffle positions are estimates where the picture does not resolve the guide (placement.yaml: verticals in34_d1 / d2 under the annotation box line, 1572-1580 / 1564-1572 px; levels out34_a1 / b1 merged with the lower input, 1029-1034 / 1139-1146 px), as geravand2025 (hidden combiners estimated, 3) and fandino2016 (edge-guide runs by estimate, 3). Every pad, lead, L pad, SOA row, band and crossing is measured; offsets found (lead landing, L-pad feet) fixed, residuals 1-2 px. Doubt toward 4: four tracks of 16, within about one picture line width, as jayatilleka2019 and doerr2011b (covered parts on compared fits, 4); but those fits were compared with the picture, these estimates cannot be. Lowered from 4 by the scorecard audit (C1)"
```

and in the basis line "final audit N1 (medium): ..." replace "no overlay of the fix in the record yet" with
`the coordinator looked at the 3x compare of the input 1-2 stage A electrode: the leads follow the photograph's diagonals (DevLog-042 23:29)`.

### C2 (low) Review note and basis are stale

The note says the lead fix is "not re-audited", true but incomplete; the basis line "Open at scoring" says none of N1-N3 was "logged by the
coordinator in DevLog-042 yet", which DevLog-042 23:28 (N1-N3 accepted, run pass, sha256 b321b262) and 23:29 (lead compare looked at) now
contradict. Score unaffected (3: no owner review).

```yaml
  review:       {score: 3, note: "Three audits, no high finding; last medium (leads) fixed, checked on an overlay; not reviewed by owner"}
```

Basis "Open at scoring: ...": replace "none of the three re-audited or logged by the coordinator in DevLog-042 yet" with
`N1-N3 accepted by the coordinator (DevLog-042 23:28) and the lead fix looked at on the 3x compare of input 1-2 stage A (23:29); not re-audited`.

### C3 (low) Scale note: "sets a +-4 % stretch" misreads the record

The height arrow sets a 1.0862 stretch; the +-4 % is how well the vertical scale is known (arrow and diagonals for, round pads against). Score
unaffected (4).

```yaml
  scale:        {score: 4, note: "6 mm die arrow: 3.448 um/px (3.44-3.49); modulator lengths a check; 4 mm arrow sets stretch, +-4 %"}
```

### C4 (low) Scale basis: name why the 6 mm text is not a second line

The basis counts the die size as "one statement" for width and height but does not say why the 6 mm in the text ("4 mm x 6 mm sector", p.3)
is not a second line beside the 6 mm arrow, which the rubric's two-copies sentence could be read to allow (both copies reach 3.44-3.49: arrow
at its ticks 3.481, text at the outline 3.448). Add to the line "Scale scored 4: ...":
`The 6 mm sector in the text and the 6 mm arrow are one value printed twice; both copies reach the range, one line, not two independent ones (rubric anchor 5 'independent')`.

## Proposed rubric clarifications

| Id | Topic | Proposed sentence | Effect on the other chips |
|---|---|---|---|
| R1 | Two copies of one value | After "a copy that reaches the range used is a line, a copy that does not is a conflict" add: "Copies of one value that both reach the range are one line, not two independent lines." | none: doerr2011b's 5 rests on the pad pitch plus the arrow (different quantities); jayatilleka2019 and poet already one line |
| R2 | Size of an approximately placed region | "Under Placement, any part of the circuit placed by estimate where the picture does not resolve it (hidden under an annotation, merged with a neighbour) is a region placed approximately, whatever its size; the note says how many." | ding2017 4 -> 3 (C1); geravand2025 and fandino2016 already 3; jayatilleka2019 and doerr2011b stay 4 (compared fits). Not judged on a full rescore |
| R3 | Anisotropic picture squeeze | "A stated length along the other axis that sets a vertical (or horizontal) stretch of a squeezed picture is a line for that axis; unstated shape cues (round pads, 45 deg diagonals) are checks for or against it, not conflicts." | none: records the card's reading for ding2017; no other chip has a stretched working copy in its scorecard |

## Questions

1. Placement 3 or 4? Recommendation: 3 (overall 3.9). Four shuffle tracks are estimates the picture cannot check, the situation geravand2025 and
   fandino2016 score 3; adopt R2 so the ruling is written down.

## Not checked

- No rerun of build, checks, negative tests or LVS beyond reading the 23:28 checks log, `outputs/lvs/report.md` and the GDS hash (b321b262...).
- The paper, the photograph and the `.scratch/cmp_leads_*.png` compares were not opened (step j2: record only).
