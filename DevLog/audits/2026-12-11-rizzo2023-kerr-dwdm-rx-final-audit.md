# Final pre-release audit: rizzo2023-kerr-dwdm-rx (2026-12-11)

Read-only, fresh context. Build audited: `outputs/layout.gds` (208 cells), built 23:36 and rebuilt by this audit (byte-identical).
Coordinates are Fig. 6a image px (1904 x 644, y down) unless an inset is named; inset px are native px of
`references/fig6a_*_inset.png`. Figures, scripts and logs: `pic_layouts/chips/rizzo2023-kerr-dwdm-rx/.scratch/audit_final/`.
Each inset figure stacks three panels: inset | layout at the inset scale (no grow) | 50 % overlay. They are made with
`cmp.py`, which calls `render.render(..., grow=False)`, the same path as `render --roi --no-grow`.

## Verdict

The rebuilt ring, ring electrodes, photodiode and monitor tree now match their insets object by object, apart from
the low items below. Two high findings remain. Both are the kind of thing the owner flagged before:

- the de-interleaver heater combs have no fingers;
- the logo windows contain fill.

There are also two medium findings: a dot texture on every pad that is not drawn, and the insets' locations on the die.
Build, checks, LVS, lanes and hygiene are all clean.

## Findings

| id | sev | what | evidence | suggested fix |
|---|---|---|---|---|
| H1 | high | The de-interleaver heaters (all 3 stages) are drawn as plain bars. The inset shows a comb. | De-interleaver inset at 0.89 um/px: each heater is a centre bar with 10 vertical fingers. The fingers cross the bar and point up and down. Measurements: finger x positions 116-167 inset px (stage 1, below the bar), pitch 5.6-5.8 px (5.0-5.2 um). Finger height inset y 260-273 (about 11.6 um). The bar between fingers is about 3 px (2.7 um). Stage 2a gives the same: 10 fingers at x 422-473. The grey-green lens under the comb spans 93-110 inset px (83-98 um). In the layout, `loop_heater` is a 49 x 2 um HEATER strip in an M2 frame, with VIA1 lines and 2 leads; it has no fingers. Its teal HEATER colour covers only 49 um, against the 83-98 um grey-green lens. The cells.yaml comment calls it a "comb heater". | Rebuild `loop_heater` from the inset at 0.89 um/px: the centre bar, 10 fingers at about 5.1 um pitch and about 11.6 um tall, and both leads as now. Tag it [measured: de-interleaver inset]. The finger-to-terminal assignment (which finger goes to which lead) is not resolved, so tag the contact stack [assumed]. Either draw the widened waveguide (the visible lens, 94 um) on the layer whose render colour is grey-green, or note that the lens is the waveguide. |
| H2 | high | The logo windows are filled. The picture shows the "Lightwave Research Laboratory" and "Columbia University" logos inside fill-free rectangles: plain blue, no fine fill and no large squares inside. The layout runs the fine fill (FILL_M / FILL_S) through both rectangles. Only the text gets the 1 um metal margin. | Visible at the die-compare scale. In the picture, the Columbia field (x 250-300, y 318-330) has grey-level std 1.7 (a clear window). In the layout render the same box shows the fine-fill texture. Approximate windows on the picture: Lightwave x 284-456, y 179-207; Columbia x 238-405, y 313-357. Both are blue rectangles bordered by rows of large squares. The de-interleaver inset shows the Columbia window clear at 0.89 um/px. `placement.yaml` `logos:` says "metal logos in fill-free windows", but cells.yaml `metal_margin_um` applies only 1.0 um around the text. The DARPA globe has no window: large squares continue under it on the picture, and that part is correct. | Add two rectangular exclusion windows, [measured: die picture], for the fine fill classes, and check that the large-square class has none inside. Re-render the logo region. |
| M1 | medium | Every d.c. and RF pad (114) carries a periodic dot array on the picture. The layout draws the pads plain. | Inside the pads the picture has grey-level std 20.5-26.7 (d.c. pads 6, 9, 13; RF pads A1 top and bottom). A clear window has 1.7. The 2D FFT of a d.c. pad has its peaks at a period of 6 die px (about 9.6 um) along x and y, which may be aliased. The texture resembles the openings in the triangular leads (rotated lattice, 2.67 um). params.md says "the pad squares carry none [assumed: beyond the inset]". The die picture contradicts this, and the owner's rule says a feature a human sees is drawn. | Measure the lattice (pitch, angle, phase), taking the moire into account. The triangle lattice of 2.67 um at 26.6 deg is the first candidate to test against the die texture. Draw it on SLOT in both pad types. If it cannot be pinned, withhold it with that specific reason. |
| M2 | medium | Two insets are attributed to the wrong place. (1) The ring inset best matches ring C1, not D4 and not "a shared cell". (2) The monitor inset best matches the coupler-2 monitor at its native orientation, not the mirrored bank-D bus monitor. This affects provenance text, and it also means the fine-fill phase can be fixed locally. | Normalized cross-correlation of each inset, downsampled to die scale, against the die picture, ±3 px search. **Ring inset** over all 32 cells (unmirrored, best of ±3 px): C1 0.86 at (0,-1), C5 0.82, other bank-C cells 0.65-0.70, D4 0.54, banks A/B 0.40-0.57; every mirrored placement is under 0.19. At C1 the large-square pattern matches square for square, including the light square at the right edge between the triangles (`ringC1_full.png`). At C4 and D4 a large lavender square sits between the triangles where the inset has none (`ring_full.png`, `ringD4_full.png`). **Monitor inset**: coupler-2 monitor 0.864 at (1,1); bus monitors mirrored 0.68-0.78, needing shifts of up to (-2,-3) px; bank D 0.737. In `mon2_full.png` every large square coincides. In `monD_full.png` the squares are offset by about 18 inset px (5.6 um) in y and 9 px in x. The orientation (contacts up, to the top pads) matches coupler 2; all four bus monitors face down. The PDF's dashed arrow does start at the bank-D monitor (params.md), so the label-to-device link is contradictory. The image content points to coupler 2. **Fine-fill phase at C1**: the drawn FILL_M overlaps the inset's pink squares at a normalized 0.44 (bottom rows) and 0.17 (top rows). Moving it by (0.48, -0.64) um or (0.48, 1.59) um raises this to 0.75-0.77 (`finephase.py`). Inside the drop U, the inset shows a row of pink squares where the layout at C1 has small dark squares. | Restate the provenance: ring inset = filter C1 [measured: NCC 0.86]; monitor inset = coupler-2 monitor [measured: NCC 0.864, orientation]. Keep the Fig. 6a arrow facts as a noted conflict. Fix the wording in params.md ("Ring inset", "Monitor label", "Bus monitors" rows), in `netlist_gen.py` (bus-monitor source, line 733: "the inset's dashed arrow starts at the bank-D bus monitor ... drawn mirrored against the inset") and in chip.yaml if needed. Then fit the fine-grid phase at C1 and at coupler 2. If one global phase fits both, draw it; if not, keep the estimate and state the residual. Note that the top and bottom rows of the ring inset disagree by about 0.5 pitch, so check the inset scale (0.159) or a local phase step first. |
| L1 | low | The ring interior shows a grey-green disc. The inset shows a grey-green annulus with a dark interior. | Radial colour on the inset's right half, centre (212.5, 206): r 2.23-2.54 um is dark (92, 72, 86); r 2.54-3.18 um is greyish (87-101, 94-98, 114-117); r below 2.2 um is metal. The layout's HEATER disc (r 2.4, [assumed]) renders grey-green in the gaps between the finger and the U arms and up to r 2.4. On the inset those areas are dark (`ring_electrodes_8x.png`). | Draw the heater as the annulus under the ring (the grey-green region), or under the metal only, keeping the [assumed] tag. Avoid a visible disc where the inset is dark. |
| L2 | low | Photodiode detail. (1) The square on the top contact strip is drawn as a solid dark SLOT. The inset shows a pink metal square inside a dark frame (inset x about 417-422, y about 97-108). (2) The Ge region extends about 0.6 um right of contact b. On the inset nothing light lies right of that finger. | `ring_pd_5x.png`: layout Ge to 34.07 um against an inset edge at about 33.4-33.5 um. | Draw the frame as an opening ring around a metal square, or withhold it. Trim Ge to the outer edge of contact b. |
| L3 | low | Monitor bar segments and separators. | Profile along the bar (inset x 638-643): segments 40 px (12.1 um), separators about 8 px (2.4 um) bounded by dark lines, period 50 px (15.1 um). Drawn: 13.3 um segments with 1.8 um gaps. The layout also draws a waveguide-blue frame around the Ge bar that the inset does not show (`mon2_pd_4x.png`). The two contact lines narrow at different heights on the inset (left lower than right); the layout narrows both at the same height. | Segment 12.1 um, gap 2.4 um [measured: monitor inset]. Drop or justify the frame. |
| L4 | low | Monitor "termination" dot. | On the monitor inset, the upper dot at about inset (605, 86) is a round pink dot about 2.3 um across. A faint taper line points into it from the left. The fine-fill grid puts two small dark squares there instead (`mon2_pd_4x.png`). The other two dots read as fill, as params.md says. | Either draw it as a termination taper with an end, [measured], or add it to the withheld list with the reason. |
| L5 | low | Large fill squares are clipped diagonally by waveguide windows. | Two examples. De-interleaver: a square at about die (489, 396), clipped on a diagonal; the inset shows it whole (`deint_stage2_taps_3x.png`). Ring D4 region: a partial square at the left edge (`ringD4_full.png`). | Drop or keep whole squares at window edges; do not clip them. |
| L6 | low | DARPA letters have inverted contrast. | `logos_cmp_4x.png`: the picture shows the letters as blue cut-outs with pink outlines inside a pink meridian globe. The layout draws them as solid pink metal inside an ellipse outline. | Draw the letters as outlines, or withhold the DARPA mark with the globe (it is already withheld as artwork). |

## 1. Insets at their own scale, object by object

Inset scales checked:
- **Ring**: fine pitch 18.4-18.5 inset px (bottom and top rows) gives 0.159 um/px at 2.93 um.
- **Monitor**: 0.302 um/px, which reproduces the 13.1 um large-square pitch.
- **De-interleaver**: the NCC-best scale against the die is 0.88-0.89 um/px (0.88: 0.677; 0.89: 0.673; 0.892: 0.655; 0.86 and 0.90 fall to 0.41 and 0.32). Top-left at die (220, 275).

### Ring inset (at C4 as built, and at C1 / D4)

Figures: `ring_full.png`, `ringC1_full.png`, `ringD4_full.png`, `ring_leads_4x.png`, `ring_electrodes_8x.png`, `ring_pd_5x.png`, `ring_triangles_3x.png`.

| object | result | evidence (inset px unless noted) |
|---|---|---|
| ring annulus | match | inset centre about (212.5, 206), outer radius 19.4 px horizontal (3.08 um); drawn 3.18 um |
| ring interior | mismatch, L1 | grey-green disc drawn; inset dark |
| through bus with bump under the ring | match | layout and inset coincide in the overlay |
| drop line over the ring, east tip | match | tip at x about 257 on both; the S-dip toward the ring is within 2-3 px |
| drop U (left side, top run, bend into the PD) | match | top run at inset y 79 in both; left side at x about 82 |
| upper lead: wide, then narrower, then finger to the centre | match | inset: x < 168 spans y 191-202; x 168-193 spans y 197-202; finger y 204-207 to x 212. Layout: 189-202.6 / 198-204.5 / 204.5-208 to x 215 |
| lower lead: wide, narrower, then the U (bottom arm, right side, top arm open to the west) | match | inset: x < 168 spans y 209-221, x 168-181 spans 209-218; U bottom 215-219, right x 218-222, top 193-197 from x 198. Layout: 210-222.6 / 210-219.5 / 216-220, right 220-224, top 194-198.5 |
| cross bar with 2 vias, 2 vias by the U's right side | match | VIA1 at (-0.06, -0.22 / 0.67) um and (1.94, -0.17 / 0.83) um; inset dots at (0, -0.37 / +0.92) um and x about +2.0 um |
| down-lead from the lower lead | match at the die position | die column profile: layout -9.0 px against picture -8.6 to -9.9 px (bank C); bank D layout -10.8 against -10.4 to -12.2 |
| PD body, two light regions | match, except the Ge right-edge overhang (L2) | top within 2 px; bottom 526 vs 528 |
| contact a (top strip and middle finger) to the upper triangle | match | finger at 27.06-28.33 um vs inset 27.3-28.2 |
| contact b (right finger) to the lower triangle | match | finger end at about 498 vs 496 (5x panel) |
| square on the top strip | mismatch, L2 | pink square in a dark frame vs solid dark |
| triangle leads and their opening lattice | match | most openings coincide in the overlay (`ring_triangles_3x.png`) |
| fine fill: class B pink squares, class C small squares, windows | pitch and windows match; phase off, M2 | window edges within about 1 square; U-interior row is the wrong class at C4 and C1 |
| outlined fine squares between the triangles | same pitch (18.0-18.2 px) as class B, an outlined variant | withheld ("outlined variant") is acceptable |
| large squares near the cell | match at C1; mismatch at C4 and D4 | M2 |

### Monitor inset (coupler-2 and bank-D monitors)

Figures: `mon2_full.png`, `monD_full.png`, `mon2_pd_4x.png`.

| object | result | evidence (2x panel px) |
|---|---|---|
| input waveguide and window notch | match; the inset's notch at the left (x 90-200, y 200-245) holds layout fill | small; part of the fine-fill window detail |
| input splitter body and outputs side by side | match | 305-380 on both; arms diverge at 500-640 |
| arms (upper and lower) | match | y 173 / 370 against 170 / 365 |
| arm splitters | match | x 840-915 vs 845-915 |
| 4 lines into the bar | match | entries at panel y 128 / 228 / 328 / 428 vs 135 / 230 / 330 / 425 |
| Ge bar, 4 segments | close; L3 | separators 2.4 um vs 1.8 um |
| 2 contact lines up to the pads | match | x 644-648 / 656-660 inset |
| "termination" dots | 2 of 3 fill; upper one L4 | |
| large squares | match at coupler 2; offset at bank D | M2 |
| fine fill along window edges (grey dots) | withheld with reason | acceptable |

### De-interleaver inset (stages 1, 2a, 2b)

Figures: `deint_full.png`, `deint_s1_heater_6x.png`, `deint_stage2_taps_3x.png`.

| object | result |
|---|---|
| stage-1, 2a and 2b loops (hooked bottom arms), straight top arms, coupling points | match within 1-2 die px (overlay) |
| X taps at the right (x1a, x1b, x2a_u/l, x2b_u/l) | match in position and shape |
| heater combs | mismatch, H1 (no fingers; lens length) |
| heater leads (two lines 4.8 um apart; up for 2a, down for 1 and 2b) | match |
| common-return spine at the right edge of the inset | match |
| large squares and fine-fill field around the stages | match (large); fine fill phase not compared here |
| Columbia logo: text position | match; crown withheld; window H2 |

## 3. Die scale

Figures: `die_compare.png`, `cmp_input_edge_3x.png`, `cmp_right_edge_3x.png`, `cmp_top_bankA_3x.png`, `logos_cmp_4x.png`.

- **Pad rows, RF pads, triangles and every d.c. trace** match the picture to about a pixel. The pad texture is not drawn (M1).
- **Input edge**: the 8 coupler bands and their windows match. The escalator mark on the picture is at x 243-247. The layout's darker taper section spans about x 225-285; this is acceptable at this resolution.
- **Right edge**: the loopback and its corners match. The four bus monitors and their traces to pads 22-25 match.
- **Logos**: the Lightwave and Columbia windows are missing (H2). DARPA contrast is inverted (L6).
- **Visible features not drawn**: the pad dot arrays (M1) and the logo windows (H2). I found nothing else.

## 4. Rerun

Commands:
- runner: `uv run python -m pic_layouts.harness.run --chip pic_layouts/chips/rizzo2023-kerr-dwdm-rx all` (66 s; log `run_all_audit.log`)
- `uv run python scripts/build_pic_layouts.py --check`
- `uv run python -m pic_layouts.harness.lvs_export --chip ... --check`

| step | result |
|---|---|
| runner `all` | RUN PASS: build (208 cells), checks, lvs, lyp, preview, negtests |
| checks | `CHECKS PASS {'wg': 0, 'optical': 0, 'metal': 0, 'ports': 0, 'bends': 0}`; smooth limit 1.20 deg, 124 cells; 113 nets, missing 0, extra 0 |
| LVS (strict) | `match {'exact': 409, 'none': 6} (6 withheld); mode strict; strict findings 0; errors 0`; nets 113 / 113 |
| negtests | 16 / 16 caught (a-p) |
| `build_pic_layouts.py --check` | 7 chips valid |
| determinism | sha256 of outputs/, the two app/static images, netlist.yaml and config/* before and after the run: identical (`sha_before.txt`, `sha_after.txt`) |
| chip.yaml counts | 208 cells / 415 components / 449 connections; the manifest has 409 exact + 6 withheld = 415 |

**Lane walk** (optical connections only): 32 / 32 lanes connected from ec5 to their photodiode. Four lanes walked in full:

- A3: ec5 - s1 - x1a - s2a - x2a_u - ringA1..A3 - pdA3
- B8: ec5 - s1 - x1a - s2a - x2a_l - ringB1..B8 - pdB8
- C1: ec5 - s1 - x1b - s2b - x2b_u - ringC1 - pdC1
- D6: ec5 - s1 - x1b - s2b - x2b_l - ringD1..D6 - pdD6

For each of the four, both photodiode-to-RF-pad connections are present, and the heater has one end on its d.c. pad and the other on the common return.

## 5. Text hygiene

I checked the 28 committable chip files, the manifest, report.md, golden_paths.json and the .lyp. None contain absolute paths, user names, DevLog references, decision ids, agent or wave names, or non-ASCII characters (emoji included). `cmp_lit_*` appears only in params.md, as atlas tags. Wording affected by M2: params.md (ring-inset and monitor rows) and `netlist_gen.py` line 733 (bus-monitor source).

## Not changed

No committed file was edited. The runner rewrote `outputs/` and `app/static/pic_layouts/rizzo2023-kerr-dwdm-rx/layout.png` with identical bytes. The tmux session `lit_ieee_d228` and `hu2025a-mems-benes-switch` were not touched.
