# Fidelity audit: rizzo2023-kerr-dwdm-rx (2026-12-11)

Read-only, fresh context. Build audited: `outputs/layout.gds` and `outputs/lvs/rizzo2023-kerr-dwdm-rx_layout_20261211.lvs.json` (built 21:54). Coordinates are image px of Fig. 6a (`img_p08_1.png`, 1904 x 644), x right, y down, unless an inset is named. Inset scales: filter inset 0.158 um/px, monitor inset 0.302 um/px, de-interleaver inset 0.88-0.89 um/px. All three are die-calibrated (see Scale). Figures are in `pic_layouts/chips/rizzo2023-kerr-dwdm-rx/.scratch/audit_fidelity/`.

## Findings

| id | sev | what | evidence | suggested fix |
|---|---|---|---|---|
| F1 | high | The monitor photodiodes are drawn with the wrong optical tree. This covers all five: four bus-end monitors and the coupler-2 monitor. Drawn: one 1x2 splitter, two arms into a 2-input bar. On the amon block the arms carry two "wide sections, identity not stated". Picture: a 1x2 MMI on the input, then a 1x2 MMI on each arm, so 4 waveguides enter a 4-segment Ge bar. | The monitor inset is of this die (dashed arrow from the bank-D monitor, see F2). There the input rectangle (inset x 153-188, about 10.5 x 3 um) feeds two closely spaced outputs that diverge at inset x about 280. Each arm has an identical rectangle (inset x 420-455) with two outputs. Four lines meet the bar, which has four segments (`monitor_inset_3x_clahe.png`, `monitor_inset_pdend_4x_clahe.png`). Fig. 3d p.5 names exactly this element "Three-port 3 dB splitter": a rectangle with one waveguide in and two out (`p5_three_port_splitter.png`). The die shows the same on every monitor: the input rectangle and two arm rectangles are visible on bank A (`cmp_busmonA_s5.png`), bank D (`cmp_busmonD_s4.png`) and the coupler-2 monitor (`cmp_amon_s6.png`). The drawn input splitter also sits too far right: amon body x 276-295 vs the picture rectangle at x about 260-270; bus monitors x 1694-1700 vs about 1672-1680. `config/cells.yaml` `splitter` (all [assumed]) and `amon_pd.wide_um` (3.0 um "wide section") describe this MMI. | Rebuild the monitor cell from the inset at 0.302 um/px. Use a 1x2 MMI (body about 10.5 x 3 um, [measured: monitor inset]) on the input and a 1x2 MMI on each arm. Bring four waveguides into a 4-segment bar with 2 contacts. Use one cell for all five monitors. Rename `amon_wide1/2` as splitters, add the missing arm splitters on banks A-D, and give the monitor photodiodes 4 optical ports. Place the input MMI at the measured rectangle. |
| F2 | medium | The paper's label "Analogue-monitor photodiode" is attributed to the wrong device. The netlist calls the coupler-2 device (block `amon`, top pads 1-2) "Analogue monitor photodiode", sourced to the Fig. 6a label. | PDF page 8 vector drawings: the dashed arrow to the "Analogue-monitor photodiode" inset starts at image px (1710.7, 514.1), with its marker square at (1711-1724, 503-515). That is the bank-D bus-end monitor (bus y 520, split x 1700). The "Bus monitor photodiodes" leader dot is at (1723, 461). The inset is therefore a bus monitor, and the label names the device type. The coupler-2 device is the same device type fed from an ancillary coupler; no label names it. | Name the coupler-2 device plainly, e.g. "Monitor photodiode on coupler 2 (same device as the bus monitors)", tagged [measured]. Cite the inset as the bus-monitor device. Fix the `amon` block desc and source, and the matching chip.yaml / params.md wording. |
| F3 | medium | The RMZI identity is unresolved and the netlist does not represent the ring. Each stage is a plain asymmetric MZI: two assumed point couplers, a straight arm, and a loop arm with "Loop heater". There is no ring component. Only a "Second heater ... RMZI" is withheld; its id `s*_ring_heater` implies the drawn loop is the bottom arm. That contradicts the open point in params.md ("not resolved"). | Paper p.4: "asymmetric ring-assisted MZIs (RMZIs)". p.12: heaters "in both the ring and bottom arm". Fig. 3a p.5 (receiver half) shows each RMZI as a red MZI (couplers as red bars, two arms), a hooked yellow racetrack on the top arm, and a yellow U on the bottom arm. Fig. 3d p.5 (same group, transmitter interleaver at 10 um bar, `img_p05_6.png`) shows two hooked heater-carrying loops per RMZI and long "Four-port 3 dB splitters". params.md cites neither Fig. 3a nor Fig. 3d. On the receiver, one hooked loop and one comb heater per stage are visible (`deint_inset_stage1_4x.png`, `deint_inset_stage2_4x.png`, `deint_inset_s1_top_7x_clahe.png`), and the 50-pad budget leaves 2 pads per stage. The one-heater reading is supported; the topology is not. Lane connectivity is unaffected. | Compare the receiver stages with Fig. 3a and Fig. 3d and record which element the hooked loop is. Then either add the ring as a component (drawn if it is the loop) or add it as withheld with the specific reason, and name the drawn heater ring or bottom arm accordingly. Replace the "second heater" entry by a plain statement that this die shows one heater per stage. State that the point couplers are [assumed] and differ from the transmitter's four-port splitters. |
| F4 | low | The right-edge loopback waveguide is placed 6 px (about 9.6 um) right of the picture band. | Column profile over y 100-560: the blue band spans x 1856-1865 and the dark core sits at x 1860-1861 (centre 1860.5 +-0.5 at y 150, 300 and 450). `placement.yaml` `loopback.right_x` is 1866.5, which lands on the bright fill edge (x 1866-1868). See `cmp_topright_s3.png` and `cmp_botright_s3.png`: the cyan outline sits right of the band. | Set `right_x: 1860.5 [measured: band and core centre, column profile y 100-560]` and recheck the corner radii. |
| F5 | low | The filters are named "Si microdisk" in user-facing text. The paper says microring (p.4 "microring filters", p.11 "add-drop microring filters"). | The netlist `filter` category desc "microdisk add-drop filters with internal heaters" and the cell docstring say microdisk; the instance source does note "the paper calls the filters microrings". The filter inset (`ring_inset_disk_4x.png`) shows a 37 px (5.9 um) disc outline with a C-shaped internal heater. A ring with an internal heater is not excluded at this resolution. | Name it "Add-drop microring filter (imaged as a disc with an internal heater)" in category desc, params.md and chip.yaml. Keep the drawn geometry. |
| F6 | low | The stage-1 tap position differs from the paper's words and the difference is not noted. Drawn: two X taps after the stage-1 output coupler (x1a, x1b at x 384), feeding couplers 4 and 6. | p.12: "The first de-interleaver stage has a 10% power tap in the bottom arm that is looped back to an output edge coupler" (one tap, in the arm). The picture shows the two X structures at x 384 (`cmp_taps_s4.png`), so the drawing follows the picture. | Add a line to params.md and the x1a / x1b sources: the paper places one tap in the bottom arm, while the picture shows two output taps; drawn as seen. |
| F7 | low | A value fixed by the inset is tagged [assumed]. | `cells.yaml` `loop_heater.wide_len_um: 60 [assumed]` and `taper_um: 17 [assumed]`, but its own comment says "the lens under the comb is 94 um long with its tapers [measured: inset]" (60 + 2 x 17 = 94). Fig. 3d p.5 "Thermo-optic phase shifter" inset (10 um bar) shows the same widened spindle. | Retag the total as [measured: de-interleaver inset 94 um] and the split between body and tapers as [assumed]. |
| F8 | low | A net name is an abbreviation that users see. | NET_LABEL texts `amon_pd_1` and `amon_pd_2` (113 nets on layer 90/0). The gdsjam nets list shows them. | Rename after F2, e.g. `monitor_ec2_1` / `monitor_ec2_2`, or another plain name. |
| F9 | low | Schematic legibility. | `sch.deint.png`: the bundle labels "x2" and "x3" overlap near the stage-2 heaters (about x 1590, y 520 of the view). | Offset the labels, or let the generator place them. |
| F10 | info | Fine metal fill is withheld as "below the picture's resolution". | At 1.594 um/px a 2.9 um pitch is 1.8 px, below Nyquist, so the die cannot fix it. The insets resolve the pitch: filter inset dots at 18.6 px x 0.158 = 2.94 um, monitor inset 9.7 px x 0.302 = 2.93 um. Their phase across the die cannot be fixed. | Keep withheld. Add "pitch 2.9 um resolved on the insets; phase across the die is not" to the reason. |

### Checked and correct

- **Counts (`outputs/lvs/report.md`, netlist):**

  | item | paper (p.4, p.12) | netlist | layout |
  |---|---|---|---|
  | filters | 32 | 32 | 32 |
  | photodiodes | 32 | 32 | 32 |
  | edge couplers | 8 (1 input + 7 ancillary) | 8 | 8 |
  | d.c. pads | 50 | 50 (25 per row) | 50 |
  | de-interleaver stages | two stages = 3 RMZIs | 3 | 3 |

  The couplers are tied to roles: 5 is the comb input; 1/8 the loopback, 2 the monitor, 4/6 the stage-1 taps, 3/7 the stage-2 taps (7 ancillary). Each photodiode has 2 RF probe pads (64 in all), matching p.5 and p.12: inner RF pads left exposed for wedge probes.
- **Pad and coupler pitch:** 127 um couplers, 100 um pads. Re-derived independently below.
- **Filter, photodiode and probe pads:** bank C column 4 at 6x (`cmp_bankC_col4_s6.png`) and its leads (`cmp_col4_leads_s5.png`) match within about 1 px: disc beside the bus, drop U-turn, photodiode, triangular RF leads, pads. The other 31 cells match at 1x (builder `die_compare.png`) and on the row crops below.
- **De-interleaver geometry:** loop outlines, hooks, comb heaters and X taps are aligned on the picture within 1-2 px (`cmp_deint_s3.png`, `cmp_taps_s4.png`).
- **Left-edge couplers:** band centres re-measured at x 20-80, 100-160 and 180-230. Means: 45.0, 124.7, 204.4, 284.1, 363.9, 443.4, 523.0, 602.2 px. They agree with `placement.yaml` within 0.6 px (`enh_left_edge_x0-300_y0-644_s3.png`).
- **Logos:** the logo text is drawn. The crowns and the DARPA globe are withheld as artwork, which is acceptable.
- **User-facing text:** chip.yaml, netlist.yaml, params.md and the manifest contain no DevLog references, absolute paths, user names, decision ids or characters above U+2000 (no emoji). `cmp_lit_*` appears only in params.md as atlas tags; `lit:rizzo2023` appears only as chip.yaml `paper_id`.

## Scale (item 2)

**d.c. pad pitch.** I located all 25 pads per row by a 7 px box blur of the blue channel at three thresholds, then fitted a line:

| row | pitch (px) | um/px | fit rms (px) |
|---|---|---|---|
| top | 62.765-62.773 | 1.5931-1.5933 | 0.20-0.39 |
| bottom | 62.754-62.771 | 1.5931-1.5935 | 0.16-0.58 |

**Edge-coupler pitch.** Fitted on the 8 band centroids: 79.630 px, giving 1.5949 um/px (residuals at most 0.34 px, interval about 1.5944-1.5954).

The two lines differ by 0.1%. Their strict intervals just miss each other (pads at most 1.5935; couplers at least 1.5944). This could be a slight x/y anisotropy of the printed image, since pads measure x and couplers measure y. The builder's 1.594 (range 1.590-1.598) covers both. Result: scale confirmed.

**Inset scale bars.** `pdfscale` (page 8) shows that both bars are PDF vector lines, not raster:

| inset | bar length | bar label | implied scale |
|---|---|---|---|
| filter | 10.441 pt = 43.58 image px | "10 um" | 0.2295 um/px |
| monitor | 10.441 pt = 43.52 image px | "20 um" | 0.4596 um/px |

Both bars are the same length despite the different labels. The de-interleaver inset has no bar.

The insets are of this die, and the bars disagree with it. Evidence:
- **Fill pitch.** The fill-square pitch is 8.26 px on the die, which is 13.16 um. On the monitor inset it is 43.57 px. At the bar scale that would be 20.0 um; at 0.302 um/px it is 13.16 um. The 20 um bar spans exactly one fill period.
- **Dot-to-fill ratio.** The ratio of fine-dot pitch to fill pitch is 4.49 on the monitor inset. Applied to the filter inset's dot pitch of 18.6 px, it gives 0.158 um/px, against 0.2295 from the bar.
- **Monitor bar length.** The monitor bar is 47 px on the die, which is 75 um. On the inset it is about 260 px: 78 um at 0.302 um/px, but 120 um at the bar scale.

The builder's claim that the bars disagree with the die by 1.44-1.53x is confirmed: 0.2295 / 0.158 = 1.45 and 0.4596 / 0.302 = 1.52. params.md should say "two vector bars of identical length" rather than "printed bars".

## Electrical regions (item 4)

Method:
- Row crops at 3x against a CLAHE-enhanced picture: top x 280-1380 and 1640-1904; bottom x 280-1020 and 1580-1904.
- An automatic check over the whole die: of 35197 pink metal pixels in the picture, 34303 (97.5%) lie within 3 px of drawn metal (M3, M2, heater, logo). The other 894 form 8 clusters, all inside the logo windows: the DARPA globe and letter strokes at x 300-420, y 215-270; the crowns at (290-303, 173-186) and (248-261, 310-322). These are withheld as artwork.
- The common-return horizontal is confirmed in the picture at y 322-323 (17-24% of row pixels pink, against under 1% on neighbouring rows).

| region | drawn / withheld | follows the picture | evidence |
|---|---|---|---|
| Top pad row, 25 pads (y 30.1) | drawn | yes, pad centroids within about 0.5 px | `cmp_top_x280_s3.png`, `cmp_top_x640_s3.png`, `cmp_top_x1000_s3.png`, `cmp_topright_s3.png` |
| Bottom pad row, 25 pads (y 610.0) | drawn | yes | `cmp_bot_x280_s3.png`, `cmp_bot_x640_s3.png`, `cmp_botright_s3.png` |
| Top pads 1-2 to the coupler-2 monitor contacts (two parallel verticals at x about 354-357) | drawn | yes, stubs to y 77, jogs, verticals | `cmp_top_x280_s3.png` |
| Top pads 3-4 to the stage-2a heater (x 467 / 470) | drawn | yes | `cmp_top_x280_s3.png`, `cmp_deint_s3.png` |
| Top pad 5 and bottom pad 5: common heater return (spine x 573.5, horizontal y 322.2, column verticals 2-8) | drawn | yes; horizontal confirmed at y 322-323 | `cmp_col4_leads_s5.png`, pixel count above |
| Top pads 6-21: bank A (even) and B (odd) filter heaters, pad to filter route by route | drawn | yes in every window viewed (stub, left jog, vertical, bank-B jog at y 152) | top row crops |
| Bottom pads 6-21: bank D (even) and C (odd) filter heaters | drawn | yes (bank-C jog at y 450) | bottom row crops |
| Bottom pads 1-2 to the stage-1 heater (x 298.5 / 301.5) | drawn | yes | `cmp_bot_x280_s3.png` |
| Bottom pads 3-4 to the stage-2b heater (x 467 / 470) | drawn | yes | `cmp_bot_x280_s3.png` |
| Top pads 22-23 to the bank-A monitor; 24-25 to bank B | drawn | yes: pad 22 vertical at x 1641; pad 23 to y 108 then x 1785; pad 24 to y 70 then x 1799; pad 25 vertical at x 1830 | `cmp_topright_s3.png` |
| Bottom pads 22-23 to bank D; 24-25 to bank C | drawn | yes | `cmp_botright_s3.png`, `cmp_busmonD_s4.png` |
| Per-filter heater leads (2 per filter, from the west; one to its pad, one to the common return) | drawn | yes (C4 at 6x; the rest at 1x and on the row crops) | `cmp_bankC_col4_s6.png` |
| Photodiode RF probe pads (64) with triangular leads | drawn | yes | `cmp_bankC_col4_s6.png` |
| De-interleaver comb heaters (3) | drawn | yes; positions and lengths within 1-2 px | `cmp_deint_s3.png` |
| Second de-interleaver heater (3) | withheld | consistent: no second heater, lead or pad on the picture, and the pad budget closes. See F3 for naming. | `deint_inset_stage*_4x.png` |
| Monitor photodiode contacts (5 bars, 2 lines each) | drawn | yes; the optical side is wrong (F1) | `cmp_amon_s6.png`, `cmp_busmonA_s5.png`, `cmp_busmonD_s4.png` |
| Photodiode bias line | withheld (none on the die) | consistent: bias goes through the probe pads (p.11, p.12) | none |
| Fine metal fill dots | withheld | consistent (F10) | none |
| Logo metal (text) | drawn | yes; emblems withheld as artwork | `cmp_deint_s3.png` |

No electrical line visible on the picture is undrawn, apart from the logo artwork.

## Lane walk (item 5)

Breadth-first walk over the netlist connections. Each lane goes from `ec5` through the de-interleaver to the filter, its drop waveguide and photodiode, then to the two RF pads, and the filter heater to its d.c. pad and the common return. The schematic is generated from the same netlist (`sch.deint.png` viewed: both stage outputs reach the four bank ports).

| lane | optical path (abridged) | photodiode pads | heater pad / return | result |
|---|---|---|---|---|
| A1 | ec5 - s1 arm - x1a - s2a arm - x2a_u - feedA - ringA1 - dropA1 - pdA1 | rfA1_top, rfA1_bot | top pad 6 / tr_gnd (top and bottom pad 5) | connected |
| A8 | as A1, then busA1..busA7 - ringA8 - pdA8; bus end to monA (pads t22, t23) | rfA8_top, rfA8_bot | top pad 20 / tr_gnd | connected |
| B5 | ec5 - s1 - x1a - s2a - x2a_l - feedB - ringB1..B5 - pdB5 | rfB5_top, rfB5_bot | top pad 15 / tr_gnd | connected |
| C4 | ec5 - s1 - x1b - s2b - x2b_u - feedC - ringC1..C4 - pdC4 | rfC4_top, rfC4_bot | bottom pad 13 / tr_gnd | connected |
| C8 | as C4 through ringC8 - pdC8 | rfC8_top, rfC8_bot | bottom pad 21 / tr_gnd | connected |
| D1 | ec5 - s1 - x1b - s2b - x2b_l - feedD - ringD1 - pdD1 | rfD1_top, rfD1_bot | bottom pad 6 / tr_gnd | connected |
| D8 | as D1 through ringD8 - pdD8 | rfD8_top, rfD8_bot | bottom pad 20 / tr_gnd | connected |

No breaks and no mislabeled links in the signal lanes. The monitor branches connect end to end, but with the wrong splitter topology (F1).

## Withheld items (item 6)

| item | reason | verdict |
|---|---|---|
| Second RMZI heaters (3) | Specific, and not drawn. | Reason holds; naming per F3. |
| Logo emblems (3) | Artwork; not drawn. | Acceptable. |
| Fine metal fill | Below die resolution. | Acceptable; the reason could add the inset pitch (F10). |
| Photodiode bias line | Absent on the die. | Correct. |

Nothing withheld is resolved by the picture as a device. The monitor MMIs, which the picture does resolve, are not withheld but misdrawn (F1).

## Verdict

Topology of the 32 signal lanes, all d.c. and RF metal, the counts and the scale are correct and well traced. F1 needs a fix before publishing. F2 and F3 are text and netlist changes to make in the same pass. F4-F9 are small.
