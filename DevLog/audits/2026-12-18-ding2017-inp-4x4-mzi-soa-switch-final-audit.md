---
title: "Final audit: ding2017-inp-4x4-mzi-soa-switch"
date: 2026-12-18
mode: fresh-context, read-only (skill step j, last pass before publication)
---

# Final audit: ding2017-inp-4x4-mzi-soa-switch (2026-12-18)

Chip `pic_layouts/chips/ding2017-inp-4x4-mzi-soa-switch/`, GDS sha256 dccf3958700d5f68... (as claimed by the fix pass). Source: M. Ding, A.
Wonfor, Q. Cheng, R. V. Penty and I. H. White, IEEE J. Sel. Topics Quantum Electron. 24(1), 3600108 (2018), Fig. 3 (`img_p03_1.png`: (a) layout
drawing, (b) photograph). Everything that writes ran in a copy of the harness and the chip folder in a scratch directory, with the repository
venv's Python, no network, no servers. The chip folder and its two web files hash the same before and after (35 files). Picture px are px of
`references/fig3b_work.png` (1850 x 1232, 3.448 um/px, panel (b) stretched vertically by 1.0862).

## Verdict

**PUBLISH AFTER N1.** No high finding. All fourteen earlier findings (F1-F8, S1-S6) are fixed as claimed, each checked on my own measurement
or probe. One new medium finding: the 64 modulator leads land about 18 um inside the electrode ends where the photograph shows about 45-55 um,
so the drawn leads are steeper than the picture's by about 28 deg and sit up to 10 px off at the electrode (N1, one config value). Two new low
findings, text and process only (N2, N3).

## Runs

| Item | Result |
|---|---|
| `run --chip ... all --date 2026-12-18` (copy) | RUN PASS: build, checks (9 classes 0), lvs, lyp, preview, negtests 25 / 25 (a-y), guards 10 / 10 (g0-g9) |
| Determinism | two builds byte-equal to each other and to the committed `outputs/layout.gds` (dccf3958...); lyp, manifest, `golden_paths.json`, `report.md` and `layout.png` byte-equal to the committed files |
| Generator | `netlist_gen` rerun: `netlist.yaml` byte-equal (446 instances, 256 connections) |
| `checks --selftest` | PASS (143 cases) |
| LVS strict `--check` | 444 exact + 2 withheld (die marks), strict findings 0, errors 0; stated counts 16 MZIs / 32 SOAs ok; nets 64 = 64; `clear_wires` 0 findings in 22 views |
| `schematic --clashes` | 0 in 22 views |
| `lyp --check` | 9 entries in 3 groups, 1 hidden (NET_LABEL); DIE and PADOPEN hollow (I1), metal hatched |
| `scripts/build_pic_layouts.py --check` | 22 chips valid |
| `ruff check` on the chip folder | all checks passed |
| Published names | lvs.yaml, lyp `output` / `hf_name`, manifest `design.gdsFile`, chip.yaml `files`: all `ding2017-inp-4x4-mzi-soa-switch_layout_20261218.*` |
| Micrograph web copy | 1850 x 1134 = the unstretched panel crop (mean difference 1.6 grey levels, JPEG), no EXIF: original published, not the working copy |

## Earlier findings

| Id | Status | Own evidence |
|---|---|---|
| F1 scale record | fixed | scale.yaml carries `diagonals_45deg` (supports, 1.075-1.116) and `round_pads` (contrary, 0.96-1.10); "nothing else checks" is gone from scale.yaml, picture.py, params.md and chip.yaml; die_note and scale_note name both lines and the +-4 percent vertical |
| F2 plain-word names | fixed | manifest component names, descs, hierarchy names and descs grepped for `(in|out)\d\d`, `fin\d`, `fout\d`, `sh x`, `soa\d`, `mmi\d`, `_[a-d]`: 0 hits. Example: "Guide, crossing of the input block, inputs 1 and 2 to input coupler of the second switch, lower lane, input block, inputs 1 and 2". The 480 connection `note` fields carry port paths (`in12_a_mmi1.o3 -> in12_a_pm1.o1`), the harness format of every chip, not counted. Net names (`in12_a/pm1`) keep the identifier style of the other chips |
| F3 L-pad feet | fixed | My half-height lengths of (R + G) / 2 - B along each SOA row (4 rows at +-2-3 px): 230 um class 205 um median (198-216, 24 feet), drawn 208; 250 um class 240 um (228-256, 8 feet), drawn 241. cells.yaml `foot_230_um` / `foot_250_um` tagged [measured]; the contact strip follows the foot; the guard requires 85 percent gold cover of the SOA section (208 / 230 = 90 percent) |
| F4 facet pairs | fixed | params.md Stated values "Ports" row with p.3 Sec. III; open point rewritten |
| F5 pad-opening reason | fixed | cells.yaml `pad.open_inset_um`, layers.yaml PADOPEN desc and params.md: opening [measured: bare gold], inset [assumed] |
| F6 in-block corners | fixed | My circular-corner fits (row + arc + 45 deg line, ridge G - (R + B) / 2, sub-px column peaks, 35 and 45 px windows) of the 8 SOA-row corners: 115-220 um (115, 135, 150, 155, 165, 180, 210, 220; median about 160 um), each better than a sharp corner (rms 0.49-0.96 against 0.8-2.0 px). The drawn 145 um is inside. The 8 coupler-side corners: my fits 0-115 um with rms within 0.1 px of a sharp corner, the builder's "not measurable" holds. Their drawn horizontals after the 100 um arcs are 13.0-49.8 um, i.e. 54-91 um from the knee, which allows at most 131 um at the tightest (out34_r3b): the stated "at most 132 um" is right |
| F7 debris | fixed | params.md Picture findings row with the four positions |
| F8 two pads per electrode | fixed | params.md Electrodes and Round pads rows cite p.3 Sec. III (terminations omitted) |
| S1 bend floors | fixed | Floors: project 100 um (the assumed coupler-side corners, the smallest drawn), class floors 650 (facet), 1300 (lane S-bends), 125 (fans), 106 (shuffle), 140 (SOA-row corners); each below its drawn class, none below the project floor, none self-granted. Probe: a config copy with every floor raised just above its drawn class fails `bends` in every class (64 fans, 16 corner routes into the diagonals, 16 coupler-side corners, 8 facet, 3 lane, 12 shuffle cells), so each entry binds its cells. Negtests u (facet 130 um S-bend) and v (shuffle 98 um corners) caught |
| S2 tangent-break limit | fixed | `max_turn_deg` gone (harness default 0.51 deg at 100 um); negtest w (1 deg tent kink) caught |
| S3 SOA marker and transitions | fixed | `active` entries for SOA and TRANS (min_overlap 1.9 um); negtests x (SOA marker 3 um north) and y (transitions 6 um north) caught; guard g9 (stray transition: 65 pieces, expected 64) caught |
| S4 overlap | fixed | `min_overlap_um: 1.9` on all four active entries; negtests s (electrodes 12 um) and t (SOA strips 4 um) caught |
| S5 route ownership | fixed | stage descs say "holds the guides from its facets and from its SOAs to the next switch or the crossing" (first column) and "holds the guide from the crossing into its coupler" (second column) |
| S6 hard-coded dimensions | fixed | `soa()` reads `transition_width_um`, `strip_width_um`, `window_inset_um`, `window_side_inset_um`; pads read `pad.open_inset_um`; leads `pad_window_um`; all tagged in cells.yaml. Only the 1 um bar-into-foot join of the L pad is literal (a drawing join, not a dimension) |

## Placement, lanes and electrical regions

- Die compare and region overlays (enhanced copy): input block 1 west at 3x (facets, couplers, pads, leads), in-block crossing at 4x, L pads at
  4x, shuffle corners at 3x, shuffle crossings at 4x, output block 3-4 east at 3x, one lead at 8x `--no-grow`. Pads, L pads, transitions, bands,
  diagonals, crossings, verticals and corners within 1-2 px, except the leads (N1). The shuffle crossings at y 748, 854 and 875 px sit on the
  picture's horizontals (749.5, 854.5, 874.5 px) and on the dark crossing dots at (1645, 876) and (1700, 873).
- The 230 um SOA gold feet read 1.2 px (4 um) west of the drawn SOA centres on all 24 (median), below the blur; not a finding.
- Lanes, own walk of the netlist graph (couplers o1 / o2 to o3 / o4, crossings o1-o3 / o2-o4): each of the 8 input guides reaches all 8
  output guides; a path passes 4 switches, 8 MMIs and 4 SOAs, as the dilated Benes requires. The only unmated optical ports are the 16 facet
  ends (allowlisted).
- Electrical regions: 64 round pads, 64 leads (N1), 16 modulator bands (two electrodes each), 32 L pads with their SOA contact strips: all drawn,
  every modulator electrode and SOA strip on its guide (`active` 0). Common substrate contact not stated and not drawn. No high-speed line on the
  die (the drivers feed the pads from off chip, p.7 Sec. V-C). Die marks withheld with a specific reason.
- Schematic panes (gdsjam fit, 540 x 250 px) looked at: root, input block 1-2, stage in12_a, stage in12_c, output block 1-2, stage out12_a,
  shuffle. Optical solid, electrical dashed, pad-to-modulator and L-pad-to-SOA links dashed, 8 shuffle crossings, x2 / x4 wire counts; main text
  9.2-12.9 px. Reads correctly.
- User-facing text (chip.yaml, manifest design, provenance, credit, names, descs, notes, layer names): no decision ids, DevLog references, agent
  names, local paths, `cmp_` / `lit_` ids (`[atlas: cmp_...]` only in params.md source columns) or emoji; the only non-ASCII character is the
  copyright sign in the quoted license in params.md.

## New findings

### N1 (medium) Modulator leads land too close to the electrode ends

Locator: `config/cells.yaml` `pm.lead_land_um: 20.0  # [estimate: 15-30] ... (diagonal leads 5-7 px long across)`; params.md Drawn values
"Leads ... landing 20 um inside the electrode end"; all 64 `lead_<stage>_<k>` cells. Visible on the 3x overlays of input block 1 west and output
block 3-4 east and on the 8x `--no-grow` crop of in12_a (x 490-540, y 125-195 px): the brown lead leaves the pad and runs diagonally into the
band well inside the pad column; the drawn lead is nearly vertical and lies on the outer side of the brown lead.

Measurement: centroid of (R + G) / 2 - B above the local background in a +-22 px window around each pad column, rows 12-22 px from the lane
(clear of the band blur below 11 px and of the pad halo above 22 px), all 64 leads, inward = toward the modulator centre:

| Rows from the lane (px) | 22 | 21 | 20 | 18 | 16 | 14 | 12 |
|---|---|---|---|---|---|---|---|
| Picture, inward of the pad centre (px, median) | 2.4 | 2.6 | 3.3 | 5.2 | 6.7 | 8.3 | 9.8 |
| Drawn (px) | 2.0 | 2.3 | 2.4 | 2.8 | 3.1 | 3.5 | 3.9 |

The picture's lead is a straight line with 0.8 px of inward travel per px of height (about 51 deg from horizontal, IQR at 12 px 8.5-10.9 px),
leaving the pad edge (23.4 px from the lane) near the pad's x; extrapolated to the arm (4.35 px from the lane) it lands 13-16 px = 45-55 um
inside the pad column. The drawn leads run from the pad centre to 18-20 um inside (about 79 deg). The two agree at the pad edge and part by
6 px at 12 px from the lane and by about 10 px at the electrode. The earlier fidelity audit read 6.1 px at mid-run and inferred about 30 um by
assuming the lead starts at the pad centre; the row profile shows it does not.

Fix: `pm.lead_land_um: 45.0  # [measured: 64 leads, lead centroids on rows 12-22 px from the lane, 0.8 px inward per px, extrapolated to the
arm 13-16 px = 45-55 um inside the pad column; about 51 deg from horizontal]`, range [40, 55]; params.md Leads row to match. Optional, for a
closer fit near the pad: draw each lead as pad centre -> pad edge point on the pad's column (under the gold) -> landing, so the visible part
leaves the pad edge where the picture shows it. The pad windows stay at the pad centres; the scale evidence (pad span = electrode span) is
unaffected, because the electrodes keep their stated lengths and only the landing moves inward. Rebuild and rerun `run ... all` (the pm cell's
e1 / e2 ports and the lead ends move together), then look at the 3x overlays of input block 1 west and output block 3-4 east.

### N2 (low) "[measured: build]" used for drawn values

Locator: `config/checks.yaml` `bends.exceptions` reasons of the facet, lane and fan floors ("[measured: build, one Euler S-bend ...]"); params.md
Drawn values "S-bends ... [measured: build]". The `[measured]` tag means measured on the picture (CONVENTIONS.md); these are radii the build
produces from measured end points. Fix: write them as "drawn at ... (build log; one Euler S-bend over the measured run)" without a `[measured]`
tag. Text only.

### N3 (low) `gdsjam_example_id` set before the examples PR exists

Locator: `chip.yaml` `gdsjam_example_id: ding2017-inp-4x4-mzi-soa-switch`. The skill sets it after the gdsjam examples PR is merged and the
release is live ("Then set `gdsjam_example_id` in `chip.yaml`"); stabile2016, built in the same run, does not carry it yet. If the atlas deploys
before the gdsjam release, the Chips tab links to an example that does not exist. Fix: remove it until the release is live, or make sure the
atlas commit that carries it lands after the gdsjam release. Process only.

## Not findings (checked)

- Coupler-side in-block corners: the picture leans below the drawn 100 um on 6 of 8 (fits 0-90 um, no better than a sharp corner); 100 um
  stays an assumption at the project floor, correctly tagged.
- Round-pad positions and the modulator length classes (pad columns of out34_b at 1000 um) as in the fidelity audit; shuffle verticals at 1694.6
  / 1703 and 1751 / 1760 px against the picture's paired lines.
- Strongest ridge peaks in the shuffle field are the die rim (x 1779 px) and the annotation box line (x 1573 px), not guides.
- DIE box at 64/0 paints over the core in gdsjam order but is hollow in the `.lyp`; SOA and TRANS markers paint over the gold foot (intended,
  they are the devices). Not checked in gdsjam itself (no servers).
- Hugging Face files not checked (not yet published).
