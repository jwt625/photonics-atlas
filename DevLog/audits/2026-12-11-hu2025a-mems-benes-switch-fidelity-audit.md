# Fidelity audit: hu2025a-mems-benes-switch (2026-12-11)

Fresh-context, read-only audit (skill `pic-layout-reconstruct` step j, fidelity lens) of
`pic_layouts/chips/hu2025a-mems-benes-switch/` (built GDS `outputs/layout.gds` of 2026-12-11 21:59, manifest
`outputs/lvs/hu2025a-mems-benes-switch.lvs.json`). Paper: `references/hu2025a/text.md` (arXiv v3 page numbers).
Picture px are panel px of `references/fig4a.png` (= embedded `img_p25_1.png` cut at (24, 33), offset verified exact,
mean abs difference 0). Crops cited below: `pic_layouts/chips/hu2025a-mems-benes-switch/.scratch/audit_fidelity/`
(abbreviated `af/`). No file outside the report and `af/` was changed.

Result: topology, counts, per-path crossing counts and the paper's single-ON table are reproduced exactly, all 64
paths are continuous; scale holds. Two high findings: the coupler-column loop and the ground metal field are withheld
under reasons the paper's own close-ups contradict. Three medium findings on routing widths, the missing actuator
ground terminal and the switch-cell electrode island.

## Findings

| id | sev | what | evidence | suggested fix |
|---|---|---|---|---|
| F1 | high | Coupler-column loop (and its 4 outer couplers) withheld as "where it passes the 64 gratings is not resolved"; it is resolved. | Fig. 4a: a continuous line at x 42.44 px (sd 0.53, 66 samples between coupler lines) on the input side and x 1424.65 px (sd 0.72) on the output side, contrast 70-90 grey levels from y 16.5 to 742 px on both sides, ending at both ends in a hairpin: input side top hairpin y 16.5-21.5 px, x 42.5-57.5 px; bottom y 736.5-742.5 px, x 42.5-57.5 px; output side mirrored (x 1410.5-1425.5 px, same y) (`af/left_top_raw_x8.png`, `left_bot_raw_x8.png`, `right_top_raw_x8.png`, `right_bot_raw_x8.png`, `cmp_die_left.png`, `cmp_die_right.png`). The inner hairpin legs sit at the two extra fiber-array channels: channel 0 at y 32.12 - 11.03 = 21.09 px and channel 65 at 738.07 px (p.17 66-channel array, 80 um). Fig. S18b (p.48, `img_p48_1.png`, `af/figS18b_x3.png`) shows the course past a grating at high magnification: a vertical ridge guide runs immediately outboard of the focusing grating, the grating's metal opening merging into the loop's opening; its core reads about 9 px against about 11 px trenches (the adjacent routing guide: 2-3 px core, 11 px trenches), i.e. a wider guide than the routing. | Draw `loop_in` / `loop_out` and `gci_top`, `gci_bottom`, `gco_top`, `gco_bottom`: outer couplers at channel 0 and 65 (y 21.09 / 738.07 px), hairpins as measured, the vertical run outboard of the 64 gratings at x 42.4 / 1424.7 px (shifted outboard only as far as needed to clear the drawn grating, gap as on Fig. S18b), width `[estimate: Fig. S18b core/trench ratio]`. Update chip.yaml attribution, params.md "Withheld" and LOOP_REASON. |
| F2 | high | Die-wide ground metal (the gold surface of Fig. 4a) withheld because "openings are 1-2 px at 7.25 um/px and their widths are not stated"; the close-ups resolve them. | Fig. 4d (p.25, 10 um bar = 58 px, 0.172 um/px; core check 6 px = 1.03 um against the stated 1.2 um): across the straight guide at embedded x 1115-1125 the gold ends at y 1090 and resumes at y 1145.5: opening 55.5 px = 9.6 um; purple (shallow-etched) band 29.5 px = 5.1 um; grey gold-free silicon 1.9 um each side (`af/fig4d_x2.png`). Fig. 4b (0.278 um/px) resolves the opening around the cell (pink region, `af/fig4b_x3.png`); Fig. 1c (p.22) labels "Ground pad" and "Signal pad"; p.8: all silicon except the stationary comb is grounded; p.12-13: cells driven with a pair of DC probes. | Draw the ground field (M3) as the die box minus: a 9.6 um band along every routed guide `[measured: Fig. 4d]`, the cell opening outline of Fig. 4b, the grating / loop openings of Fig. S18b, and the signal-pad island with its isolation gap. Label it (one GND net). Only the exact opening outline at the I/O edges stays `[estimate]`. |
| F3 | medium | No actuator ground terminal: each switch has only `e1` (signal) and net `sig`; `ground_metal` is withheld with no connections, so no cell has its second terminal. | netlist.yaml line 6931 (`ground_metal`, ports e1, no connection); `.e1` appears in 0 connections; nets: 352 `.../sig` only. Paper p.8 (movable structures grounded through the silicon layer), Fig. 1c ground pad. | With F2: give each cell a ground port (anchors / silicon field to the ground metal) and one shared GND net; connect each cell's ground to the field in netlist and LVS nets. |
| F4 | medium | Routing width: "1.2 um everywhere drawn" contradicts Supplementary Table 2, and Table 2 does place two of its sections. | Table 2 (p.45-46): paths 1 and 64 have L2 (1.2 um) = 0 and L3 (3 um) = 6428 um, so their tracks are 3 um wide, not 1.2 um. L1 (600 nm) is non-zero only for paths 23-42 and equals 2 x (160.0 +- 0.2 um + abs(k - 32.5) x 3.333 um) for every one of the 20 paths (audit script; 3.333 um = track pitch 83.33 - coupler pitch 80 um, the per-fan lateral rise): the 600 nm sections are in the two fans of the central 20 channels, about 160 um plus the rise per fan. Where the 1.2 / 3 um boundary runs inside the shuffles is not resolved (Fig. S18c-g magnifications unknown; the builder's 2e + f = 21.3 um of straight per crossing segment against path 2's L2 = 320 um over 62 crossings, 5.2 um each, also suggests the paper counts lattice straights differently). | Record both inferences in params.md (replace "not located"). Draw the fan jogs of channels 23-42 at 0.6 um over 160 um + rise `[estimate: Table 2 L1]` and the straight track runs of crossing-free lines at 3 um with tapers `[estimate: Table 2 L2/L3]`, or keep 1.2 um but state in params.md / chip.yaml that Table 2 gives 3 um for paths 1 and 64. |
| F5 | medium | Switch-cell electrode island differs from Fig. 4b, which resolves it. | Fig. 4b (`af/fig4b_x3.png`, the builder's `.scratch/region_cell_vs_fig4b.png`, `af/fig4b_leftedge_x5.png`): the isolation trench (dark L-line) runs at x -49.8..-48.0 / +50.3..+52.1 um and y -48.1..-49.5 um about the SWX centre; the island inside it carries gold (orange) on a strip at y -51 to -58 um and down both arms at x -45 to -40 um to the panel bottom (y -88 um), i.e. the stationary comb is contacted by metal running to the pad below (also Fig. 1c "Signal pad" inside a trench ring). Drawn: MEMS U-frame outer edge x +-43.6 um, top -53.3 um; M3 only on the pad block (y -132 to -89 um); no trench ring. The comb cavity top (-59.2 um measured) matches the drawn stationary-handle bottom (-59.3 um). | Redraw the island to the Fig. 4b outline, add M3 on the island strip and arms joined to the pad (same `sig` net), and the trench ring as the island boundary; tag `[measured: Fig. 4b]`. |
| F6 | low | Anchors and smaller cell details differ from Fig. 4b. | Lower spring pair: Fig. 4b shows 4 pink anchor squares, about 6 um, at x -10..-4 / +7..+12 um, above and below the spring (y about -74 and -85 um); Fig. 1c also shows paired anchors. Drawn: one 4 um anchor per side at x 8-12 um (`anchor_size` `[estimate: Fig. 1c]`). Movable comb handle is perforated on Fig. 4b (dot row), drawn solid. Lower ridge guide vertical at abs(x) 57.4 um on Fig. 4b (purple band centres -56.2 / +58.6 um at embedded y 1060-1080) against 60.5 um drawn. | Adjust from Fig. 4b where cheap (anchor count / size, x of the vertical); others note in params.md. |
| F7 | low | Scale-bar conflict overstated. | 500 um bar, half-intensity ends on rows 775-779 of the embedded image: x 1357.38 and 1425.94 px, 68.56 px, 7.293 um/px (7.24-7.35 for +-0.5 px); the builder read 68.25 px (7.326). The bar overlaps the 7.20-7.30 interval. Other lines re-measured and confirmed: coupler pitch 11.0306 / 11.0299 px (7.253 um/px), 10 mm arrow 1384.46 px (7.223), 5.3 mm arrow 735.97 px (7.201). No vector lines over the image (pdfscale: 0). Fig. 4b bar reads 72.2-72.7 px (0.275-0.277 um/px) against 0.2783 used (1 %, immaterial). | Keep 7.25 [7.20-7.30]; reword chip.yaml `scale_note` and scale.yaml (bar consistent within its reading error, 7.29 um/px), or list it as a medium line. |
| F8 | low | Image size misstated. | scale.yaml and params.md: embedded image "1488 x 1240 px"; `img_p25_1.png` is 1489 x 1655 px (panel a crop offset (24, 33) verified). | Correct the text. |
| F9 | low | Locator error. | params.md and netlist gc source: "p.50 Fig. S18b focusing gratings"; Fig. S18 (image and caption) is on p.48 (`img_p48_1.png`); p.50 holds Fig. S19. | Change to p.48. |
| F10 | low | Coupler row centre. | Line-profile fit of the 64 coupler lines (x 60-130 / 1340-1410 px): first line y 31.66 (left) / 31.26 (right) px, rms 0.15 / 0.10; placement uses 32.12 px. 0.5-0.9 px (3-6 um); within the picture's blur. | Optional re-check of the coupler y anchor. |
| F11 | low | License record. | text.md (arXiv v3) prints no license; `source.json`: `publisher_license: cc-by-nc-nd` (version not given), arXiv non-exclusive 1.0. chip.yaml records both, correctly labelled as from the record. The ND clause allows the verbatim web copy with credit; note it for the coordinator. | Say "from the publisher record" in chip.yaml `micrograph.license` if the published PDF is not checked. |

## Verified (no finding)

- Benes topology, independently re-modelled (audit script, not the builder's): 11 stages x 32 cells, shuffles 1-5
  block unshuffles B = 64, 32, 16, 8, 4 and 6-10 the inverse shuffles B = 4 ... 64, matching Fig. S16a (p.44) and the
  numbered schematic Fig. S18a (p.48). Minimum crossings sum to 3648 = 2 x 1824 (p.42). For all 64 paths N1, N2 and
  Nc of Table 2 (p.45-46) match exactly (Nb = Nc in every row), as do the netlist walks.
- Table 3 (p.49, single-ON): turning on netlist cell `sw06_k` routes input i to output i + 32 for all 32 rows
  (e.g. 6-1: 1 -> 33, 6-2: 17 -> 49, 6-28: 28 -> 60): cell numbering and the ON (cross) mapping agree with the paper.
- Stated counts: 352 switch cells, 1824 crossings, 64 + 64 couplers; 4416 drawn waveguide pieces each used once as a
  connection via; no port in two connections.
- Dimension locators opened: SWX 2.68 x 19.54 um, SWT 290 / 300 nm (p.8); OFF gap 900 nm (p.9); handles 6 / 3 um
  (p.9); overlap 200 nm, gap 300 nm (p.10, p.36); shuttle 6 um, aligner 7 / 0.1 / 1 um, springs 30 / 22 / 0.2 / 1.5 /
  1 um (p.35); fingers 3.2 x 0.5 um, 40 units (p.36-37); Euler Rmin 20 um (p.42), S-bend 62.8 um = 2 Rmin pi/4 x 2
  (p.47, full Euler); crossing L 5.74 um and w1..w13 (p.43); 66-channel array, 80 um, 8 deg (p.17); all-OFF i -> i
  (p.12, p.45).
- Placement at 3-6x (`af/cmp_die_left.png`, `cmp_die_right.png`, `cmp_shuffle1_mid.png`, `cmp_centre.png`,
  `cmp_cell_s6.png`, `cmp_fan_centre.png`): stage columns, shuffle lattices (extent and layer columns), fan jogs and
  both coupler columns sit on the picture within about 1 px; pad boxes under each cell match the light rectangle of
  Fig. 4a (about 97 x 48 um read, 100 x 43 um drawn).
- Plain-word text: manifest has no `[paper` / `[measured` / `[assumed` tags, decision ids, DevLog references, absolute
  paths or emoji; chip.yaml likewise (the `cmp_lit_...` ids appear only in params.md, which is internal).

## Electrical regions

| Region | Picture / paper | Drawn | Withheld reason valid? |
|---|---|---|---|
| Signal pad per cell (352) | light rectangle under each cell, Fig. 4a; Fig. 1c "Signal pad" | yes, M3 + PADOPEN, net `sig` | - |
| Stationary-comb island with gold strip and arms to the pad | Fig. 4b, Fig. 1c | island as MEMS U-frame (outline off by 4-6 um); island metal not drawn | no (F5) |
| Isolation trench ring around the island | Fig. 4b dark L-line, Fig. 1c | not drawn | no (F5) |
| Ground metal field with openings (guides, cells, couplers, loop) | whole gold surface, Fig. 4a; widths on Fig. 4b, 4d, S18b; Fig. 1c "Ground pad" | withheld | no (F2) |
| Grounded silicon (anchors, shuttle, springs, field) and per-cell ground terminal | p.8; Fig. 1c anchors | anchors drawn as isolated MEMS shapes; no ground port or net | no (F3) |
| Global electrical routing / probe structures | none: pads probed one pair at a time (p.12-13, p.15) | none | yes |

## Path walks (all-OFF, netlist; GDS walk re-run with the builder's script: all 64 reach their own output)

| Path | End | Cells (stage 1 ... 11) | N1 / N2 | Crossings | Pieces | Table 2 |
|---|---|---|---|---|---|---|
| 1 | gco_01 | sw01_01 ... sw11_01, centre sw06_01 | 11 / 0 | 0 | 12 | 11 / 0 / 0 match |
| 17 | gco_17 | sw01_09 sw02_05 sw03_03 sw04_02 sw05_01 sw06_02 sw07_01 sw08_02 sw09_03 sw10_05 sw11_09 | 9 / 2 | 32 | 44 | match |
| 32 | gco_32 | sw01_16 sw02_24 sw03_28 sw04_30 sw05_31 sw06_32 sw07_31 sw08_30 sw09_28 sw10_24 sw11_16 | 1 / 10 | 62 | 74 | match |
| 33 | gco_33 | sw01_17 sw02_09 sw03_05 sw04_03 sw05_02 sw06_01 sw07_02 sw08_03 sw09_05 sw10_09 sw11_17 | 10 / 1 | 62 | 74 | match |
| 48 | gco_48 | sw01_24 sw02_28 sw03_30 sw04_31 sw05_32 sw06_31 sw07_32 sw08_31 sw09_30 sw10_28 sw11_24 | 2 / 9 | 32 | 44 | match |
| 64 | gco_64 | sw01_32 ... sw11_32, centre sw06_32 | 0 / 11 | 0 | 12 | match |

No breaks. The only open optical chain is the withheld coupler-column loop (F1).
