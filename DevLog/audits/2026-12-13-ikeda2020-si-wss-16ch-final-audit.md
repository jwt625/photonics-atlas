---
title: "Final re-audit: ikeda2020-si-wss-16ch (fix pass of decision D1523)"
date: 2026-12-13
mode: read-only, fresh context (skill pic-layout-reconstruct steps f, g, h, j)
---

# Final re-audit: ikeda2020-si-wss-16ch

Chip `pic_layouts/chips/ikeda2020-si-wss-16ch/` (Ikeda et al., Opt. Express 28(18), 26861 (2020)) after the fix pass
recorded in DevLog-033 at 2026-12-13 20:40. Scope: the accepted findings F1-F7 (fidelity) and S1-S3 (structure),
plus anything the fix pass broke or introduced.

Read-only: builds, GDS copies, a scratch chip copy (config + netlist + references), scripts, figures and logs are in
the session scratchpad folder `ikeda_final/` (not committed; logs carry their timestamp). Builds used `--out`,
negative tests `--out`, the netlist generator a scratch chip copy, so `outputs/`, `netlist.yaml` and `.scratch/` were
never written. The chip folder was hashed before and after (32 files, `sha_chip_before.txt` = `sha_chip_after.txt`).
No git, no network.

Frame: px are Fig. 2 image px (`references/fig2.png`, 1117 x 423); um are GDS um, `x_um = 4.35 x_px`,
`y_um = 4.35 (423 - y_px)`. "G" = green channel level (the picture is blue-saturated); "red" on a guide = guide core
seen through metal (low B 55-65, R 105-140, G 16-19 on Fig. 2), the reading accepted in D1523.

## Verdict

**Accept after listed fixes** (N1, N2 required; N3, N4 quick; N5 joins the deferred harness list).

Accepted findings: 8 fixed (F2, F3, F4, F6, F7, S1, S2, S3), 2 partly fixed (F1, F5), 0 not fixed.
New findings: 1 high (N1), 1 medium (N2), 3 low (N3-N5).

The structure is clean and reproduced. The 29 drawn M2 lines are right where they are drawn. But 11 of the 13
withheld lead remainders can be followed on the picture, and their stated reasons ("no line leaves it there",
"no other line leaves the segment") are false (N1). That is the F1 failure class, on fewer leads.

## Structure (reproduced)

| Item | Command / evidence | Result |
|---|---|---|
| Build determinism | `python -m pic_layouts.chips.ikeda2020-si-wss-16ch.build --out build_{a,b}.gds` (logs `build_a/b_20261213-*.log`) | sha256 build_a = build_b = `outputs/layout.gds` (taken before any run) = `3ae89698...`. Plan: 120 devices, 99 waveguide pieces, 68 withheld, 123 electrical connections; 80 cells |
| Checks | `checks --chip <chip> build_a.gds` (`checks_20261213-204143.log`) | `CHECKS PASS` all 8 classes 0. Metal: 38 islands, 38 labels, 38 names, 0 unlabelled, floating 0, 32 heaters contact-checked. Conn 104 connections, 99 wires; nets 123 connections, 100 checked on labelled metal. Smooth: 20 cells incl. `polarizer_dc`, largest vertex turn 0.801 deg, smallest radius 2.952 um |
| Self-test | `checks --selftest` | `SELFTEST PASS (109 cases)` |
| LVS strict | `lvs_export --chip <chip> --check` | 0 findings, 0 errors; exact 220, none 68 (all withheld); stated counts 16 / 32 / 32 / 4 / 4 ok; nets 38 = 38. A fresh export from build_a into the scratch chip copy is byte-identical to `outputs/lvs/*.lvs.json` and `report.md` |
| lyp | `lyp --chip <chip> --check` | 7 layer entries in 4 groups, 7 sources resolved, NET_LABEL hidden |
| Atlas | `scripts/build_pic_layouts.py --check` | 11 chips valid |
| Chip negtests | `negtests --gds build_a.gds --out <scratch>` | 17 / 17 caught (incl. new v1 metal 1, l metal 1, m nets 1) |
| Generator | `netlist_gen.main()` with CHIP on the scratch copy | byte-equal to committed `netlist.yaml` (sha256 `7788e7bc...`): 287 instances (68 withheld) + 1 fill aggregate, 227 connections (104 optical, 123 electrical), 38 nets; bus walks I1 -> O1, I2 -> O2 pass cells 1-6, 12-7, 13-16 |
| Merged core | `core.py build_a.gds` | WG raw 722 polygons, merged 45 at 0 / 1 / 2 / 5 / 10 / 50 nm grow; isolated, notch and space checks under 100 nm: 0; 32 ring holes (by topology). FILL, VIA1 over the core: 0; HEATER 32 pieces, M2 245 pieces over the core (declared `over_core`) |
| Leads on their nets | `leadnets.py`: each `lead_*` instance's flattened M2, the merged M2 island(s) it touches, the NET_LABEL texts on them | 29 leads, each on exactly 1 island carrying exactly its own heater's label (`ch01_hu_w` ... `ch12_hl_e`, `lead_c2_top` on `strip_c2`). 38 islands, none with 2+ labels, none without. No lead touches a strip or another heater's net |
| Floating-metal allowlist | `config/checks.yaml` | There is none (`floating_metal_allow` absent, `floating_metal` default); floating 0 and 0 unlabelled islands, so nothing is admitted. The only metal allowlist is `ports.electrical_open_allow`, unused and stale (N4) |
| Fill | `fill.yaml`, build log | 89 nodes, 89 unique (71 whole + 18 clipped); FILL 89 polygons, 89 after merge; netlist `fill` count 89; smallest clearance 5.5 um to a core (square at 150.7, 242.9 px, beside the estimated input bundle), 10.0 um to metal |

### Own negative tests (scratch GDS copies, all 8 classes per case; `audit_neg_*.log`)

| Tag | Break | Result |
|---|---|---|
| A1 | M2 bridge between leads ch15_hl and ch15_hu between rows 1 and 2 (y 150 px) | metal 1: `SHORT row3/ch15_hl_w = row3/ch15_hu_w` |
| A2 | label `ch06_hl_e` deleted | metal 1 (NET missing), nets 2 |
| A3 | the 4 um gap between the ch02_hl guide segment and lead ch08_hu closed | metal 1: `SHORT row1/ch02_hl_w = row2/ch08_hu_w` |
| A4 | M2 bridge between lead ch02_hu and the line above strip 2 (y 60 px) | metal 2: SHORT `metal/strip_c2 = row1/ch02_hu_w`, SHORT across heater ch02_hu |
| A5 | drawn lead `lead_ch06_hu` deleted | all 8 classes 0, NOT CAUGHT by checks; LVS strict on a scratch copy: 1 error, "lead_ch06_hu: no layout (match none) and not withheld" (N5) |
| A6 | lead ch06_hu moved 40 um east off its pad | nets 2 |
| A7 | labels `ch07_hu_w` / `ch08_hu_w` swapped (consistent) | nets 4 |
| A8 | 1 um cut across the L run of lead ch13_hl at x 250 px | metal 1, nets 1 |

## Accepted findings

| # | Status | Evidence |
|---|---|---|
| F1 heater leads | **partly** | Drawn: 15 traced leads, 13 inner-guide segments and the line above strip 2. Top-band centres (G minima, y 47-70) against drawn x: 176.9 / 175.9, 202.7 / 203.0, 228.2 / 228.6, 254.7 / 254.6, 280.1 / 280.4, 305.7 / 306.1, 408.9 / 409.5, 435.4 / 435.5, 461.1 / 460.7, 487.1 / 487.5, 539.6 / 538.6, 1003.8 / 1004.0, 1029.7 / 1030.0, 1055.7 / 1056.0 px: within 0.1-1.0 px. ch13_hl reads 176.4-177.0 at four y bands, 0.9 px (3.9 um) east of the drawn line, the largest offset. Line FWHM 7-9 px against the 6.3 px blur, which deconvolves to 13-28 um; 24 um drawn. Bond pads withheld citing Fig. 3 p.3. Open: 11 of the 13 remainders are followable (N1) |
| F2 red segments | fixed | Red runs along all six inner-guide levels, x 170-1100 (`red runs vs M2` script): every west-side red run of columns 1-4 lies under drawn M2 (row 1: 306-318, 433-449, 562-578, 688-707 px; rows 2, 3 alike). 10 um M2 on the guides; `over_core` reason in layers.yaml. Red still without M2 is east-side (N1) |
| F3 strips 2, 5, 6 | fixed | Above row 1 (y 46-70, strip interior vs left flank, G): strip 2 135 / 144, strip 5 118 / 120, strip 6 90 / 83 = absent; strips 1, 3, 4 78 / 91, 82 / 140, 75 / 126 = present. Drawn: strips 2 / 5 / 6 y 85.5-419 px (north edge of the row-1 pads, under the bus band), strips 1 / 3 / 4 43-419 px. Half-level edges between rows within 0-2.3 px of the drawn edges (strip 2 west edge 483.7-485.5 vs 486.0). Reasons reworded (bottom edge for all, top edge for 1, 3, 4) |
| F4 fill | fixed | One layer (FILL 82/0), 105.1 um squares (24.17 px; the first audit read 102-107 um), staggered grid (odd columns +11.6 px), 89 squares. Independent node test (contrast of the central 15 x 15 px against the 92nd-percentile background, 319 nodes): every drawn square reads dark (min contrast 27 G). The only light pixels on a drawn square are 27 px under the white "13" label (x 325-332, y 258-264). Every undrawn node with contrast above 20 G lies inside an undrawn metal band (N1, N2), the "Polarizers" arrow or the top-left block, not on a square. Clearance 5.5 um minimum at one square (picture 8-10 um), next to an input bundle whose positions are estimates; recorded in params.md |
| F5 row offsets | **partly** (low) | G minima at cell centre +30 / 36 / 42 / 48 px, 3-px column average, all 16 cells, against drawn guide y: row 1 -0.75 / -0.38 / -0.34 / -0.53, row 2 -0.68 / -0.55 / -0.09 / -0.50, row 3 -0.97 / -0.64 / -0.29 / -0.22 px (measured minus drawn). The mean of the four is -0.50 / -0.46 / -0.53 px: rows are still about 0.5 px (2.2 um) south, worst on the upper buses (-0.7 to -1.0 px). The builder's minima in placement.yaml (80.06 / 88.98 / 110.62 / 119.15 for row 1) are 0.4-0.6 px south of mine (79.51 / 88.60 / 110.09 / 118.61) and of the first audit's. Below the 6.3 px blur. Optional: shift `row_y` by -0.5 px |
| F6 C-DC side band | fixed | params.md open doubts: north side of the upper C-DC only, cell x -47 to +279 um, 10 um, layer not identified, Fig. 1 p.2. The residual map shows it undrawn at y 70-75 / 178-183 px, as intended |
| F7 user text | fixed | chip.yaml, netlist categories, manifest: no "two classes", "colour class", "not on the micrograph" or "under one pixel". One sentence must follow N1: chip.yaml "the lead parts the micrograph does not resolve are listed but not drawn" |
| S1 heater contacts | fixed | `heater_contact_cluster_um: 10.0` with its reason; negtest v1 (VIA1 removed from one pad of ch01_hu) -> metal 1 |
| S2 fill duplicates | fixed | 89 unique nodes; 89 FILL polygons, none merged; netlist count 89 |
| S3 smooth cells | fixed | `smooth.cells: '^(rt_|mz_switch|polarizer_dc)'`, the comment on why `cdc_PN*` is out; log "1 cells at an exception floor", 2.952 um minimum radius at the 3 um floor |

## Electrical regions of Fig. 2 (after the fix)

| Region | Picture | Build | Verdict |
|---|---|---|---|
| Contact pads, heaters, VIA1 | 64 pads at the arm corners | drawn | ok |
| Column strips 1-6 | as F3 | drawn | ok |
| 15 traced leads + line above strip 2 | lines from the top edge, red dots on crossed guides | drawn, on their nets | ok |
| West inner-guide segments, cols 1-4 (12) + ch12_hl east segment | red | drawn 10 um | ok |
| Remainders of ch04, ch10, ch16 (both arms) | dark across the col 3/4 gap, red on the col-3 east inner guides, band beside strip 3 narrowing per row | withheld "no line leaves it there" | N1 |
| Remainders of ch14 (both arms) | dark across the col 1/2 gap on row 3, red on the ch13 east inner guides, band beside strip 1 to row 3 | withheld "no line leaves it there" | N1 |
| Remainders of ch03_hl, ch09 (both arms) | band between the drawn ch15_hu and ch03_hu leads, ending at row 2 | withheld "no other line leaves the segment" | N1 |
| Remainder of ch02_hl | segment ends at lead ch08_hu; the row-1 col 1/2 gap reads like the unmetallized gaps (G 108 vs 139) | withheld | ok as withheld |
| Remainder of ch12_hl | hidden under the row-1-to-2 turn guides; line at x 1082 above row 1 | withheld | ok; the visible line itself: N2 |
| Leads of ch05, ch11 (4) | L-shaped band, not separable into leads | withheld | ok; reason incomplete (N3) |
| Band x 503-522 above row 1; top-left block | dark metal colour | not drawn, not in the netlist | N2 |
| Bond pads | off the picture (Fig. 3) | withheld | ok |

## New findings

### N1 (high): 11 of the 13 withheld lead remainders can be followed on the picture; their reasons are false

Where the picture shows a lead bundle, its narrowing row by row gives the lead count at about 6 px (26 um) per lead.
The bundle ends where the drawn segments stop.

**Columns 4 (ch04, ch10, ch16, both arms, 6 leads).**

- The gap between the U-turns of columns 3 and 4 (x 681 px = 2962 um) is dark on all six inner-guide levels.
  - On those levels: G 82 / 83 (row 1), 79 / 72 (row 2), 66 / 63 (row 3), against 133 / 123 / 112 on the cell centre
    line.
  - The other row-1 gaps read G 104-121 against 104-142, the dark only 10-31 below background: col 1/2, 2/3,
    4/5, 5/6.
  - The G crops show the "+" necks grey in the col 3/4 gap and white in the col 4/5 gap (`gap34_r1_g8.png`,
    `gap45_r1_g8.png`).
- Red runs on all six col-3 east inner guides from the strip-3 edge to the east U-turn: x 631-675 px
  (2745-2936 um), y 89 / 111 / 197 / 219 / 304 / 326 px. Nothing drawn there.
- A band beside strip 3, dark runs (G below background - 15, fill masked) against drawn M2 at 613-630:
  - x 611-665 at y 48-70 (above row 1): 35 px beyond the strip;
  - x 611-654 at y 128-176 (rows 1-2): 24 px;
  - x 612-643 at y 236-284 (rows 2-3): 13 px;
  - x 612-635 at y 345-392 (below row 3): strip only.
- Steps of 35 / 24 / 13 / 0 px match 6 / 4 / 2 / 0 leads, two leaving at each row: the col-4 heaters of rows 1, 2, 3.
- Figures: `col34_rgb3.png`, `c34_row1_rgb8.png`, `c34_row1_cmp6.png`, `cmp_c14_top.png`.
- Withheld reason now: "the lead is seen only as the red segment on the inner guide up to the cell's west end
  (x 692 px); no line leaves it there".

**ch14 (both arms, 2 leads).**

- The col 1/2 gap (x 423 px = 1840 um) on row 3 reads G 68 / 61 against 112.
- The ch13 east inner guides are red over their whole length, x 374-415 px (1627-1805 um) at y 304 / 326 px. On rows
  1-2 only x 373-385 is red: the band crossing.
- A band beside strip 1, x 373-389 px (1623-1692 um, 15-16 px, about 2 leads), runs from the top edge to row 3:
  - half-level right edge 376.2-376.3 against strip-only 372.8 below row 3;
  - dark runs 353-387 / 389 at y 128-284; strip only at y 345-392.
- Figures: `c12_row3_rgb8.png`, `col12_rgb3.png`.

**ch03_hl, ch09_hu, ch09_hl (3 leads).**

- Bundle around the drawn leads ch15_hu (562-567) and ch03_hu (584-589):
  - x 560-591 at y 48-70 (31 px, 5 leads);
  - x 560-579 at y 128-176 (19 px, 3 leads);
  - x 560-568 at y 236-284 (ch15_hu only).
- The G level is flat at 89-95 across x 565-583 above row 1, so there is no gap between the two drawn leads. R shows
  a 5.2-5.5 px modulation only inside the band.
- The band x 567-584 px (2466-2540 um) ends at row 1. The band x 567-579 px (2466-2519 um) ends at row 2, where the
  ch09 segments start. Figures: `bundle_c3_cmp4.png`, `stripes_g8.png`.
- Withheld reason now: "ends at the lead of channel 15 that crosses it there (x 568 px) ... no other line leaves the
  segment".

**Not followable (keep withheld).** ch02_hl: the row-1 col 1/2 gap reads like the unmetallized gaps. ch12_hl: hidden
under the turn guides.

**Recommendation:**

- Draw these 11 leads, each on its heater's net.
  - **Measured:** the band edges per y band, the rows where each pair leaves, the gap crossings, the runs on the
    neighbouring cell's east inner guides (10 um, as for the west segments).
  - **Estimate:** the in-band positions, equal pitch inside the measured band. Order the leads so they do not cross:
    the pair that leaves first lies nearest its turn.
- Make `lead_chNN_*_rest` drawn instances where traced, keep pads withheld, and update the chip.yaml sentence (F7).
- If the coordinator rules in-band positions an invention, keep them withheld but replace each reason with what the
  picture shows: "in the band beside strip 3 (x 631-665 px), leaves it at row N; leads inside the band not separated".
  Then apply the same rule to channels 5 / 11 (N3) for consistency.
- Recheck after drawing: the col-3 east band must leave no fill node; none is drawn there now.

### N2 (medium): visible metal neither drawn nor in the netlist

params.md (internal) lists these under "Other dark lines and bands ... their ends and connections are not resolved".
They have no netlist entry, so the manifest and the Chips tab do not mention them. The owner rule is that a feature
a human sees is drawn, or withheld with a specific reason.

- **Band x 503-522 px (2188-2271 um).** The "new 80 um dark band" the coordinator asked about.
  - Extent: runs from the top edge (y 43 px, 1653 um) across the row-1 upper bus. It ends on the row-1 upper inner
    guide: red x 503-520 at y 89 px (1453 um), nothing on the lower inner guide.
  - Contrast and width: G minimum 79 against 144; 18-19 px (78-83 um), equal to the strip width (73-80 um).
  - Neighbours: it abuts strip 2's east edge (502.7 px) at strip 2's top end, beside the line above strip 2
    (487 px, drawn) on channel 2's upper east contact pad.
  - No continuation east: the row-1 col 2/3 gap reads G 121 / 110 against 142.
  - Identity (estimate): the column-2 strip net leaving for the top pad row, jogged one strip width east of the
    column. Strips 1, 3, 4 leave at the top in their own column.
  - Recommendation: draw it as M2 on `metal/strip_c2`, measured extents, identity tagged estimate. Or add it as a
    withheld netlist entry with this identity and location.
- **Top-left block, x 322-357 px (1401-1553 um), y 43-64 px (1562-1653 um).**
  - Reading: G 76 against 140 at y 48-70. It joins strip 1 at the top edge.
  - Not a fill square: the nearest node (328.3, 40.8) would span x 316-340, y 43-53.
  - Recommendation: draw it on the strip-1 net (estimate) or withhold it as a netlist entry with its location.
- **Line at x 1082 px (4707 um), from the top edge to the row-1 upper bus (y 43-80 px).**
  - Reading: FWHM 7 px, depth 29 G, the same as the drawn leads.
  - Currently it appears only inside the ch12_hl_rest reason ("may be its continuation").
  - F1's fix rule: a lead whose cell cannot be identified is drawn up to where it disappears, with its end stated.
  - Recommendation: draw the visible run on the ch12_hl net, its join under the turn guides tagged estimate. Or keep
    it withheld as a named entry.

### N3 (low): the channel 5 / 11 band reason describes a straight band; the picture shows an L

- Reason text: "a band about 21 px wide (x 872-893 px) runs from the photograph top edge onto the east contact pads".
- Measured (G, `topband_e1_rgb8.png`, `topband_e1_g8.png`):
  - vertical leg x 872-893 px (3793-3885 um) from row 1 (y 75) up to the top edge;
  - horizontal arm y 53-61 px (1575-1609 um) from x 872 to 980 px (4263 um), G about 70 against 100-107;
  - exits at the top edge: dark x 871-928 px (3789-4037 um), single lines at x 951 and 978 px (4137 / 4254 um) from
    the edge to the arm;
  - between rows 1 and 2: x 881-893 px (12 px, about 2 leads, those of channel 11), G 65-67 against 111-113.
- The 4-lead reading is consistent (21 px = 4 leads at about 5.5 px).
- Recommendation: reword the reason with the L and the exits. Or draw with the N1 rule if the coordinator accepts
  in-band estimates.

### N4 (low): stale `electrical_open_allow` entry with a broad pattern

- The entry `'^row[1-3]/(lead_ch\d\d_h[ul]\.e[12]|ch(0[1-4]|0[7-9]|10|1[3-6])_h[ul]\.e1|ch(0[56]|1[12])_h[ul]\.e2)$'`
  is used 0 times. Every check run warns: "matched nothing (stale entry?)".
- The 6 open-class terminals are all bridged through withheld netlist parts, which already exempts them.
- What it admits: every lead port (e1, e2 of all `lead_*`) and the own-end port of all 32 heaters. If a withheld
  remainder or pad were dropped from the netlist, a real OPEN at any of them would pass silently.
- Recommendation: delete the entry.

### N5 (low, harness): a deleted drawn lead passes every check class

- A5: `lead_ch06_hu` removed from a GDS copy gives 0 in all 8 classes. The checks count its connections as "not drawn
  once" and skip them.
- Only `lvs_export` strict catches it (1 error).
- Recommendation: add to the deferred harness list (next to H1-H5). A netlist electrical connection whose drawn,
  non-withheld end instance is absent from the GDS should be a `nets MISSING` finding, as `conn` already does for
  optical connections. Self-test: delete one line instance -> nets 1.

## Netlist against the paper, lanes

- Stated counts pass in the netlist and the LVS: 16 MZ switches, 32 C-DCs, 32 heaters, 4 port polarizers (+ 1 on
  the reference guide), 4 port couplers (withheld, off the picture).
- Optical lanes: the generator's bus walks pass I1 -> cells 1-6, 12-7, 13-16 -> O1 and I2 -> O2. Drop and switch walks
  reach both outputs from both inputs.
- Electrical lanes (own walk over `netlist.yaml`):
  - all 32 own heater ends reach a bond pad through one net (lead or segment, remainder, pad);
  - all 32 shared ends reach their column strip (strip -> line -> pad).
- Schematic views rendered into scratch (`schem/s.png` root, `schem/s.ch04.png`): chain closed, labels plain
  (H, L, P, CDC, SW, Strips).

## User-facing text

- chip.yaml, netlist names and categories, and the manifest (288 components, 326 connections, 38 nets) contain no
  absolute paths, user names, decision ids, DevLog references, `cmp_` ids, agent or wave words, or emoji.
- The only non-ASCII character is the copyright sign in `micrograph.license`, as printed in the paper.
- `cmp_` tags appear only in params.md (internal, allowed).
- chip.yaml counts (80 cells, 288 components, 326 connections) equal the build and the manifest.
- The web preview `app/static/.../layout.png` (20:37) shows the current GDS.
- One sentence to update with N1 (see F7).

## Figures and scripts (session scratchpad `ikeda_final/`, all looked at)

- `fig/die_compare.png`, `fig/cmp_west.png`, `fig/cmp_c14_top.png`, `fig/col12_rgb3.png`, `fig/col34_rgb3.png`,
  `fig/col56_rgb3.png`, `fig/c34_row1_rgb8.png`, `fig/c34_row1_cmp6.png`, `fig/c12_row3_rgb8.png`,
  `fig/bundle_c3_cmp4.png`, `fig/stripes_g8.png`, `fig/gap34_r1_g8.png`, `fig/gap45_r1_g8.png`,
  `fig/topband_e1_g8.png`, `fig/topband_e1_rgb8.png`, `fig/top_a_rgb4.png`, `fig/top_b_rgb4.png`, `fig/east_g4.png`,
  `fig/col6_cmp5.png`, `fig/left_edge_cmp6.png`, `fig/topleft_cmp6.png`, `fig/res_resid.png` (undrawn dark features
  in yellow), `schem/s.png`, `schem/s.ch04.png`.
- Scripts: `scripts/leadnets.py`, `scripts/audit_neg.py`, `scripts/core.py`, `scripts/prof.py`,
  `scripts/residual.py`, `scripts/crop.py`.
