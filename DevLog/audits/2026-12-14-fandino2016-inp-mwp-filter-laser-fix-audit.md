---
title: "Laser contact fix audit: fandino2016-inp-mwp-filter"
date: 2026-12-14
mode: read-only
---

# Laser contact fix audit: fandino2016-inp-mwp-filter (2026-12-14)

Scope: the fix for the owner's 2026-12-13 report that both DBR lasers' section electrodes sat 36-40 um north of the
laser waveguide. Covered: (1) the 8 laser sections, (2) every other electrode, heater and photodiode contact on the
die, (3) the two removed netlist entries and the withheld blue regions, (4) text, (5) the scorecard. Read-only. No
repo file was edited except this report. Scratch scripts and figures are in the session scratch folder
`fandino_audit4/` (not committed). Picture: `references/fig1d.png`, 780 x 520 px, 7.81 um/px. GDS: `outputs/layout.gds`.
It is byte-identical to `outputs/publish/*_20261213.gds`. The three Hugging Face files match the local build: GDS
sha256 98831493..., manifest and `.lyp` git blob hashes equal.

Measurement convention: half-level edges on luminance columns and rows of the raw picture, with the dark level about
45. Row and column numbers are pixel indices, the same convention as the builder's values in `config/placement.yaml`.
The chip-wide 0.5 px index offset in the compares is already recorded in DevLog-033 and is not a new item here.

## Verdict

**Accept.** Every laser section is now one metal island: pad box, contact strip across the bright bar on the ridge
and, for section 3, the lower link. The strips, gaps, link and guide all sit on the picture within 0.3 px (2.3 um).
The exception is laser 1's first narrow gap, which is about 1 px off and under the blur. Every other active device
(3 modulator electrodes, 7 heaters, 4 photodiodes) has its contact on its guide. No place on the die has metal that
should meet a waveguide and does not. Removing `tl1_strip` / `tl2_strip` was right. So was withholding the blue
regions while drawing the metal gaps. No high findings. One medium: the scorecard text is stale. Six lows.

Runs:
- `checks`: CHECKS PASS, all 9 classes 0 (wg, optical, metal, ports, bends, conn, nets, etch, active). `active` is
  checked only with the working-tree `config/checks.yaml` (see L1): 2 laser cells / 8 metal pieces, 3 phase, 7
  heater, 4 photodiode, 0 findings.
- `lvs_export --check`: exact 178, none 14 (all withheld), strict findings 0, errors 0, stated counts 7 / 7, nets
  29 = 29.
- Negative test `active` (laser 1 electrodes shifted 70.5 um north), run with `--out` into scratch: caught, 4
  findings.
- `lyp --check`: verified; M3 uses pattern I5 (light hatch).
- `scripts/build_pic_layouts.py --check`: 11 chips valid.
- `netlist_gen.py`, regenerated in memory: identical to the committed `netlist.yaml`.

## 1. Laser sections (8)

Figures: `fandino_audit4/enh_tl1.png` (6x enhanced), `fandino_audit4/cmp_tl1.png`, `fandino_audit4/cmp_tl2.png`
(6x, `--no-grow`). GDS islands: `fandino_audit4/islands.py` on M3 merged against WG, with NET_LABEL texts.

| Item | Drawn (px) | Picture (px) | Offset |
|---|---|---|---|
| TL 1 bar (strip y) | 70.4-77.6 | top 70.7 (x 240-370: 70.4-71.0), bottom 77.6 (77.4-77.7) | top 0.3 px north, bottom 0 |
| TL 1 guide | y 74.0 | bar centre 73.95-74.3; output guide 74.04-74.11 (x 404-420) | 0-0.1 px |
| TL 1 gap 1-2 | x 298.0-299.0 | R-B dip at x 296-297 (56 vs 74-82), no luminance dip | about 1 px east (L3) |
| TL 1 gap 2-3 | 316.3-317.3 | luminance dip x 316-317 (199 vs 220), R-B 12-26 | 0 |
| TL 1 gap 3-4 (blue) | 381.1-385.0 | half level 381.1 / 384.9 | 0 |
| TL 1 section 4 strip | 385.0-392.6 | 385.1-392.5 | 0 |
| TL 1 section 3 link | x 357.5-381.1, top y 66.2 | x 356-381 (rows 66-69), top 66.1 (x 370); no dark seam to box 3 (x 357-361 >= 117) | 0-0.1 px |
| TL 2 bar | 62.1-69.7 | 62.2 / 69.7 | 0.1 px |
| TL 2 guide | y 65.9 | bar centre 65.95; output guide 65.9-66.05 (x 594-600) | 0-0.1 px |
| TL 2 gap 1-2 | 488.3-489.3 | luminance dip x 488-489 (218 / 221 vs 236) | 0 |
| TL 2 gap 2-3 | 506.2-507.2 | dip x 506-507 (203 / 196) | 0 |
| TL 2 gap 3-4 (blue) | 571.1-575.3 | half level 571.1 / 575.3 | 0 |
| TL 2 section 4 strip | 575.3-582.5 | to 582.4 | 0 |
| TL 2 section 3 link | x 548.3-571.1, top 58.2 | top 58.1 (x 560), from the box 3 rim at x 546-547 | 0.1 px |

Joins:
- Pad box to strip: each box bottom equals the strip top (70.4 / 62.1 px). The picture has no dark seam there
  (luminance 87-136 over y 67-70). Pad, strip, link and lead merge into one island per section.
- GDS islands (M3 merged):

  | Laser | Section 1 | Section 2 | Section 3 | Section 4 |
  |---|---|---|---|---|
  | TL 1 label | `tl1_e1` | `tl1_e2` | `tl1_e3` | `tl1_e4` |
  | TL 1 over the core | 514 um | 135 um | 498 um | 59 um |
  | TL 2 label | `tl2_e1` | `tl2_e2` | `tl2_e3` | `tl2_e4` |
  | TL 2 over the core | 515 um | 132 um | 499 um | 56 um |

- Each section has one label. The pads run west to east: pads t07-t10 feed TL 1 sections 1-4 and pads t13-t16 feed
  TL 2 sections 1-4, matching the netlist `net:` entries. The nets check passes 29 / 29.
- Lead landings on the boxes match the picture on both compares.

## 2. Other active devices and metal on the die

Figures: `fandino_audit4/cmp_mzm_n.png`, `fandino_audit4/cmp_mzm_s.png`, `fandino_audit4/cmp_pd4.png`,
`fandino_audit4/cmp_pd123.png`, `fandino_audit4/cmp_h_ul.png`, `fandino_audit4/cmp_h_arm.png`,
`fandino_audit4/cmp_heaters_4.png` (upper-right, lower-left and lower-right racetracks, 2 x 3 MZI), and
`fandino_audit4/die_cmp.png` (full die).

| Device | Drawn | Picture | On its guide | Offset |
|---|---|---|---|---|
| MZM west electrode | x 713.5, y 197-290.6, 28 um | gold y 199-288, RF line y 288.65 | yes, 791 um over the core (incl. the RF line crossing) | under 0.5 px |
| MZM east electrode | x 727.0, y 150-245.6 | gold from y 149.7 to about 244 | yes, 777 um | under 0.5 px |
| Phase modulator | x 746.4, y 108-200.3 | gold to about y 199 | yes, 721 um | under 0.5 px |
| Heaters (6 RAMZI) | strips 4 um [assumed] between measured lead ends | lead ends on the guide, tinted heater section between them | yes, 208-219 um of HEATER over the core each | lead ends within about 0.5 px |
| Heater, 2 x 3 MZI | lead ends x 512 / 538 px, y 475.5 | west lead centre 511.8, east 539.7-540.1 (y 478-480); arm y 475.5 | yes, 203 um | east end 1.7-2.1 px (13-16 um) west (L4) |
| PD 1-3 contacts | x 303.2-307.8 on the stubs (y 401.3, 440.5, 3rd row) | gold spot x 303.3-308.3 on the stub | yes | under 0.5 px |
| PD 4 contact | x 747.9-751.5, y 330.5-335.5 on the stub at x 750.4 | stub x 750.0-750.5; bright spot x 750-757 merging into the lead to RF pad 1 | yes, 39 um | 0.7 px (contact centre vs stub) |

- M3 islands: 36 in total. 29 touch a waveguide: 8 laser sections, 3 modulator electrodes, 14 heater lead islands and
  4 photodiodes. The other 7 are the pads with no lead on the picture (t11, t12, b10-b14), as recorded.
- The full-die overlay shows no electrode, heater lead or contact ending short of its guide. It also shows no drawn
  metal that the picture lacks.
- Still withheld, each with a specific reason: the orange tip of the 3 dB coupler stub (`fandino_audit4/cmp_c3stub.png`:
  orange tip, no metal), the west-arm gold segment and the heater lead dots (L6).

## 3. Removed entries, withheld blue regions, counts

- `tl1_strip` / `tl2_strip` removed: **right.** The previous audits withheld them because "drawing it on a conductor
  would short" sections 3 and 4. The picture answers that question:
  - The strip is continuous with box 3. At x 357-361 px, rows 66-69, luminance stays at or above 117 and there is no
    seam.
  - The strip ends at the blue gap. A shallow dip at x 381 px (luminance 99-114 against 113-150 on either side)
    separates it from the box 4 rim at x 382-383 px.
  - It is therefore section 3's own metal. Drawn that way it shorts nothing, and the checks report no SHORT.
- Gap between the link and box 4: drawn 0.9 px (7 um). It rests on that shallow dip plus physics: section 4 has its
  own pad, t10 / t16. It is not tagged as an estimate in the placement comment (L2).
- Blue regions withheld (`tl1_mark`, `tl2_mark`): **right.**
  - The metal gaps are drawn as gaps (blue x 381.1-385.0 and 392.6-401 px on TL 1, 571.1-575.3 and 582.5-591 px on
    TL 2), so the layout says "no metal here".
  - What the blue layer is (implant, passivation or bare semiconductor) is neither stated nor resolved.
  - Each withheld entry names the area, the reason and Fig. 1(c) p.4.
- Counts: `chip.yaml` gives cells 143, components 192 and connections 178. These equal the GDS (143 cells) and the
  manifest (192 components = 178 exact + 14 withheld; 178 connections). The 14 withheld are 7 spot-size converters,
  `term_c3`, `tl1_mark`, `tl2_mark`, `mzm_gold_w`, `heater_lead_dots`, `substrate_return` and `mark_text_green`.

## 4. Text

- `params.md` Lasers row: every new value carries its method and tag. That covers the bar edges, the guide lines, the
  pad boxes, the three gaps per laser with dip positions, the gap widths `[estimate: 0.6-1.3 px]`, the link extents,
  the section 4 strips and the bare ridge.
- Electrical regions: laser contacts drawn. Text and marks: blue layer withheld, gaps drawn.
- `config/placement.yaml` tl1 / tl2 comments carry the full readings. `config/cells.yaml` `laser` points to them.
- Manifest and chip.yaml text: no internal ids, decision ids or DevLog references. A grep of the manifest names,
  descriptions and sources for `DevLog`, `D1xxx`, `audit`, finding ids and config paths finds nothing.
- One wording item: L5.

## Findings

### M1 (medium): scorecard text contradicts the rebuilt chip

- Locator: `scorecard.yaml`, the `electrical` note, the `completeness` note and the `basis` lines on withheld laser
  strips and on the 194 / 16 counts.
- What is wrong:
  - The electrical note says "laser section strips, lead dots withheld". The strips are now drawn.
  - The completeness note says "178 of 194 components drawn (92 %); 16 withheld". The chip now has 178 of 192
    (92.7 %) with 14 withheld.
  - The basis still cites the pre-fix audit rulings ("Laser section electrodes ... correct").
- Why it matters: the notes are shown to users (Chips tab hover, gdsjam "i" popover).
- Fix: rescore per section 5 below; DevLog-033 TODO already lists the rescore.

### L1 (low): the `active` check is wired only in the working tree

- Locator: `config/checks.yaml` (`active:` section, +28 lines) and `negtests.py` (case `active`). Both are uncommitted;
  HEAD is b301c02.
- Measurement: the checks run before these lines landed printed "active: no active.devices in checks.yaml, not
  checked". A pass with an `active 0` count therefore proves nothing about the electrodes. With the working tree: 0
  findings, and the negative test is caught.
- Fix: commit with the harness change.

### L2 (low): link-to-box-4 gap not tagged

- Locator: `config/placement.yaml` tl1 / tl2 comments.
- Measurement: drawn 0.9 px (7 um) at x 381.1-382.0 px (TL 1) and 571.1-572.5 px (TL 2). The picture shows only a
  shallow dip, 99-114 against 113-150.
- Fix: say that the gap rests on the dip and on section 4 having its own pad, tagged `[estimate]`.

### L3 (low): TL 1 gap 1-2 about 1 px east of the dip

- Locator: placement tl1 `strips`.
- Measurement: drawn 298.0-299.0 px, centre 298.5. The picture dip is R-B only, at x 296-297 (builder: 297.7), with
  no luminance dip, so it lies under the 4.6 px blur. The drawn gap is offset 0.8-1.5 px (6-12 um), held inside the
  box gap 298-300 px by choice.
- Fix: none needed; the reason is already recorded.
- Figure: `fandino_audit4/cmp_tl1.png`.

### L4 (low): 2 x 3 MZI heater east lead end

- Locator: placement `mzi_h` x [512.0, 538.0].
- Measurement:
  - East lead centre: picture 539.7 / 540.1 px at y 480 / 478, drawn 537.9 px, so 1.7-2.1 px (13-16 um) west.
  - West lead: picture 511.8, drawn 511.7.
  - Lead-end spacing: picture about 27.4 px, drawn 26 px.
- The heater stays on its guide.
- Figure: `fandino_audit4/cmp_heaters_4.png` (right panel).

### L5 (low): wording "runs east under the gap to section 4"

- Locator: netlist `tl1` / `tl2` desc (manifest) and the `params.md` Lasers row.
- Problem: "under the gap" reads as if the metal crosses the section gap. It runs below the pad-box gap and stops at
  the section gap.
- Suggested text: "section 3's pad also joins its strip through a lower link that ends at the gap before section 4".

### L6 (low): west-arm gold segment withheld, could be shown as a mark

- Locator: netlist `mzm_gold_w`.
- Measurement: orange tint on the west arm at about x 713, y 152-158 px. It has no lead and starts level with the east
  electrode (y 150).
- The withheld reason is specific and acceptable. Drawing it on a non-conducting mark layer would show it without
  inventing a net.
- Figure: `fandino_audit4/enh_mzm_gold.png`.

### L7 (low): laser 1 line row under laser 2 drawn flat

- Locator: placement `r_tl1`.
- Measurement: picture centre 74.05 px at x 410 down to 73.57 px at x 580 (luminance centroid). Drawn flat at 74.0
  px, so up to 0.45 px (3.5 um) off. This is below the band width.
- Fix: record only.

## 5. Scorecard recommendation

Rescore after this fix:

| Aspect | Was | Recommend | Reason |
|---|---|---|---|
| scale | 3 | 3 | unchanged |
| placement | 3 | 3 | Laser metal now sits within 0.3 px, but the edge-bundle runs are still placed by estimate (anchor 3) |
| geometry | 3 | 3 | Laser strips, gaps and links are measured, not stated, so geometry is still mostly measured |
| optical | 4 | 4 | unchanged; guide moves of 0.3-0.4 px, conn 0 |
| electrical | 4 | 4, note rewritten | See below |
| completeness | 4 | 4 | 178 of 192 = 92.7 %; note: "178 of 192 components drawn (93 %); 14 withheld: facet converters, marks, substrate return" |
| review | 3 | 4 | See below |

Electrical:
- The fix earns 4. The withheld west-arm gold segment and the four lead dots keep it below 5 ("small metal features
  withheld"), as does the assumed RF pad 2 / 3 arm order.
- In hindsight the published pre-fix 4 was too high: 8 of 29 nets did not reach their device, which is level 3 at
  most.
- Note: "29 of 29 nets traced pad to device; laser contacts on the ridge; 2 small gold marks withheld; RF arm order
  assumed".

Review:
- The owner reviewed the chip, his report (laser contacts) is fixed, and this post-fix audit accepts it. That is
  anchor 4: "audits passed; owner feedback addressed; minor open items".
- It is the same situation as hu2025a, rizzo2023, poet-800g and infinera ("reviewer's report fixed; live chip not
  re-reviewed").
- It is not 5, because the owner has not re-reviewed after the fix.

Overall 3.4 -> 3.6.
