# Final pre-release audit: hu2025a-mems-benes-switch (2026-12-11)

Fresh-context, read-only audit of `pic_layouts/chips/hu2025a-mems-benes-switch/` (GDS `outputs/layout.gds` sha256
`d63c6be1...`), read with MEMS and photonics device knowledge, object by object. Picture px are embedded px of
`references/hu2025a/figures/img_p25_1.png` (Fig. 4b: 0.2783 um/px; the builder's cell frame puts the SWX centre at
(250.5, 907)) unless stated. Figures and scripts: `pic_layouts/chips/hu2025a-mems-benes-switch/.scratch/audit_final/`
(below `af/`). No file outside this report and `af/` was edited. The runner rewrote the chip's outputs (byte-identical)
and its negative-test logs in `.scratch/negtests/`; its seven run logs were moved into `af/`.

Result: no high findings. Four medium: the spring-waveguide meander rows are drawn 2.2-2.5 um above the picture; the
paper's mechanical stoppers are neither drawn nor listed; a guessed probe-landing box is drawn beside every cell;
the SWX facet sits 1.25 um above the picture in the cell frame (medium together with the meander, since both double
up in the overlay). Rerun, LVS, path walks and text hygiene pass.

## Findings

| id | sev | what | evidence | suggested fix |
|---|---|---|---|---|
| A1 | medium | Spring-waveguide meander (Fig. S6a guide) and its mode-converter row drawn 8-9 px (2.2-2.5 um) above the picture. `meander_row0_y: -13.9` is "first row at embedded y 957 px", but 957 is the trench's top edge, not the core line. The lower ridge guide inherits the error (it starts at the converter row). | Vertical profiles at x 185 / 190 / 195 (`af/` commands below): trench 957-972, 979-986, 1001-1008 px; bright core peaks at 965, 987, 1009 px (pitch 22 px = 6.1 um = 2 R2). Drawn core rows: -13.9 / -19.9 / -25.9 um = 957 / 978.5 / 1000 px. `af/z_meander_w.png` and `af/e_meander.png` (6x, grid): picture rows sit below the layout rows. The builder's own `closeup_fig4b_switch_cell.png` overlay shows the doubled rows. | Measure the rows on the core peaks (965 / 987 / 1009 px), e.g. `meander_row0_y` = -16.1 um in the present frame (or -14.9 um from the facet once A2 is fixed). Re-check `ridge_vertical_y` and the converter wedge after the shift. Re-render the Fig. 4b close-up and confirm the rows overlay. |
| A2 | medium (with A1) / low alone | SWX facet, split crossing and aligners drawn 4.5 px (1.25 um) above the picture in the cell frame. Springs, trench ring and combs match, so the SWX-to-spring distance is 1.25 um too long. | x 250 profile: gap (dark) 910-913 px, halves bright 903-909 and 914-920 px: facet at 911.5 px, not 907. At y 880 / 890 the upper-arm centres (221 / 279 px, 230 / 270.5 px) converge at y about 913 px; the lower arms at y 930 converge near 910 px. Aligner window (x 232 profile) dark 898-925 px, centred at 911.5. Upper spring beams 1038 / 1044.5 / 1050.5 / 1057 px and ring 1080-1085 px match the drawn values (frame origin 907). `af/z_top.png`, `af/e_top.png`. | Put the SWX centre at the measured facet (cell-frame y -1.25 um relative to the springs), or move the frame origin to 911.5 px and re-express every Fig. 4b reading against it. |
| A3 | medium | Mechanical stoppers missing. Paper p.8: "a small bump is incorporated on both sides of the movable reflecting facet as a mechanical stopper"; p.9: design height 15 nm (measured about 15 nm, p.10); Fig. 1d (p.22) labels it at the facet end; Fig. S2a carries it. Not drawn, not withheld, not in params.md (no "stopper" anywhere in config, cells, params.md, netlist_gen.py). | `grep -ri stopper` over the chip: 0 hits. `_swx()` in `cells/switch.py` draws the two tooth facets and nothing at their ends. | Draw two 15 nm bumps at the two ends of the movable facet (height `[paper: p.9]`, width `[assumed]`, shape after Fig. 1d) in the SWX lower half, or list them as withheld with that reason in params.md. Add a params row. |
| A4 | medium | Guessed probe-landing boxes. Each of the 352 cells draws an M3 + PADOPEN "ground landing" box at x 85-125, y -122 to -100 um, `[assumed] ... position not stated`; nothing is there on Fig. 4a / 4b. PADOPEN also covers each signal pad although "no passivation is stated". The M3 part lies inside the ground field and changes nothing; the PADOPEN boxes render as a lighter extra rectangle beside every cell. Owner rule: a plan view the source does not fix is withheld, not drawn as a guess; the owner already flagged extra blocks. | `af/d_stage6.png`, `af/d_centre.png`: picture panel has no feature east of the cells; layout and overlay show one box per cell. `config/cells.yaml` `ground_landing`, `pad_opening_inset`. | Drop the PADOPEN boxes (no passivation stated, so there is no opening layer to draw); keep `e2` as a port on the ground field without its own geometry, with its `[assumed]` position in the port note only. |
| A5 | low | Aligner window drawn 6.2 um tall against 7.5 um on the picture (the beam offset `aligner_beam_y: 0.6` is assumed). Width matches (24.8 um drawn, about 24 um read). | x 232 profile dark 898-925 px (27 px = 7.5 um); window extent on `af/z_top.png`. | Set `aligner_beam_y` to about 1.3 um so the window fills the measured 7.5 um, tag `[measured: Fig. 4b window]`. |
| A6 | low | Shuttle head: the picture shows a triangular first perforation (apex up) where the shuttle meets the movable half; drawn as a flat start into square X cells. | `af/e_top.png` rows 925-945 px, x 240-262 px; `af/z_top.png`. | Optional: start the perforation with one triangular cell under the movable half's V. |
| A7 | low | Island gold strip and movable comb handle drawn 0.8-1.4 um high. | Gold strip on the picture 1092.5-1113.5 px (-51.4 to -57.3 um) against drawn -50.1 to -55.7 um; handle 1145-1156 px (centre 1150.5 px, -67.8 um) against drawn centre -67.0 um (x 150-200 profile). Ring (1080-1085 px), cavity top (1122.5 px, -59.9 um vs -59.3 drawn) and spring beams match. | Re-read on the half-intensity edges; move by the residuals. |
| A8 | low | The gold patch between the lower ridge guide and the upper spring box has a gold-free margin of about 2 um on all sides on the picture, including toward the trench ring; drawn, the gold runs up to the ring. | `af/z_comb_w.png` (picture panel x 120-270, y 100-260 vs layout). | Grow the trench ring by `opening_margin` in `cell_opening()`. |
| A9 | low | Fig. 4d rib-band widths disagree with the drawn band and with Fig. 4b. At the 0.235 um/px lattice scale: core about 5 px, each purple trench 14 px (3.3 um), core plus trenches 33 px (7.8 um), gold-free opening 56 px (13.2 um). Drawn: 7.0 um band, 10.9 um opening. Fig. 4b (y 1060 profile) gives a 26 px (7.2 um) band and 8 px (2.2 um) margin, which fits the drawn values. Fig. 4c overlays well. | Colour profiles at embedded x 1110 / 1120 / 1450, y 930-1180; the builder's `closeup_fig4d_crossing.png` shows the wider picture band. | Keep the Fig. 4b / 4c values; add a params.md line saying Fig. 4d reads about 10 % wide even at the lattice scale (its own 10 um bar gives a third, inconsistent scale). |
| A10 | low | Central fan jogs: on the picture some central lines rise gradually over about 12-15 px (90-110 um) before the cell, e.g. the line at y 352 px rises 1 px between x 153 and 168 px. Drawn as one short Euler S-bend near x 166-171 px. The rise is 1 px or less, so only the shape differs. | Centroid profiles of fan lines at y 352 / 363 / 374 px on `fig4a.png`; `af/d_fanjog.png` (12x). | Optional: note in params.md; a long S over the measured run would fit better. This may also be where the Table 2 600 nm sections of about 160 um run. |
| A11 | low | Sizes. GDS 9.47 MB (gzip 4.5 MB, 4.5x the earlier build); `ground_field` holds 599k of the 1.04M vertices, M3 449k and SI_FIELD 152k (SI_FIELD repeats the field outline). Manifest 11.09 MB (gzip 0.81 MB). Committed `netlist.yaml` 5.05 MB, generated, regenerates identically. | klayout vertex count per layer and cell. | Accept for this release, or draw SI_FIELD as the die box minus the cell openings only (it does not need the guide openings) to cut about 150k vertices. |

## Close-ups, object by object (Fig. 4b at 0.2783 um/px; `af/z_top.png`, `af/z_meander_w.png`, `af/z_comb_w.png`, builder tether figures)

| Object | Verdict | Evidence |
|---|---|---|
| Split crossing (SWX), 2.68 x 19.54 um at 45 deg, 6 um tapers, teeth 290 / 300 nm, 0.9 um OFF gap | match in identity, size and angle (footprint 22.3 um projected, paper p.10 23 um); position mismatch A2 | `af/e_top.png`: X arms in their trenches, gap line 910-913 px |
| Upper arms (stationary half, "rigid triangle", p.7) with trenches; unreleased silicon between them | match | y 880 profile: trenches 207-216 / 228-237 / 262-273 / 285-293 px, pink between the arms |
| Mechanical stoppers (p.8-9, Fig. 1d) | missing (A3) | - |
| Aligners: pair of 0.1 um beams per side, 1 um truss, window | identity, trusses and width match; height A5 | trusses read as light squares at the window ends on `af/e_top.png` |
| Spring waveguides: R1 5 um, two R2 3 um 180 deg bends, L 15 um, 0.4 um core, through-etch trench | shape, row pitch (22 px = 6.1 um) and outer bend x (153-155 px) match; rows high (A1) | x 185-195 profiles |
| Mode converters (strip to rib wedge, x 26.7-35.9 um) | x extent matches (picture wedge 117-154 px); row high (A1) | `af/z_meander_w.png` |
| Lower ridge guide (rib, purple) with the Euler bend down | match within about 2 px except the start row (A1) | `af/z_comb_w.png` overlay |
| Shuttle, 6 um, perforated X truss, 5.8 um cells, trench each side | match (trench 232-239 / 261-268 px at y 940, cells in phase to about 1 um over 9 cells); head shape A6 | `af/z_comb_w.png` |
| Upper folded spring: 4 beams (inner Lb1 pair to the shuttle, outer Lb2 pair to the anchors), 1 um truss at the outer end, anchors into unreleased silicon | match | beams 1038 / 1044.5 / 1050.5 / 1057 px; `closeup_fig4b_tether_upper_2x.png` |
| Lower folded spring and its four anchor blocks inside the cavity | match | `closeup_fig4b_tether_lower_2x.png`; anchors grounded through the beams and shuttle, as p.8 requires |
| Comb: 40 units (20 per side), stationary tier from the island strip, movable tier on the 3 um handle, finger 3.2 / 0.5 um, gap 0.3, overlap 0.2 um | match: about 20 fingers per tier per side over x 114-231 px (-37.9 to -5.3 um; drawn -37.05 to -5.05 um), tier depth 22.5 px (6.3 um vs 6.2 um drawn); pitch reads 6.1-6.4 px against 5.75 px drawn, extent agrees within 2 % | row scans at y 1123-1144 px |
| Handle release holes, 16 per side, 2.02 um pitch | match | `af/z_comb_w.png` |
| Signal island, cavity (top -59.9 um read vs -59.3 drawn), shuttle slot, 1.8 um trench ring | match; gold strip high (A7) | ring 1080-1085 px |
| Island gold strip and arms down to the pad, signal pad | match in shape; A7 offset | `af/z_comb_w.png` |
| Ground probe landing | not on the picture (A4) | `af/d_stage6.png` |
| Fig. 4c lattice (0.644 um/px, 30 um bar): crossing columns, rows, Euler arcs | match (crossing columns within about 5 px at 2x of the builder's figure; layer pitch 35.7 um on 4c vs 35.41 um fit) | `closeup_fig4c_shuffle.png` |
| Fig. 4d crossing at 0.235 um/px | crossing identity, X core and gold notch match; band widths A9 | `closeup_fig4d_crossing.png` |
| Fig. S18b grating and loop | focusing grating, taper, tooth band, loop band and merged trenches match at the estimated 0.27 um/px | `closeup_figS18b_grating_loop.png` |

Anchoring and scale: shuttle centre 250 px (trench 240-260 px at y 940) agrees with the 250.5 px x anchor; the y
anchor 907 px is right for the springs and ring but not for the SWX (A2). Fig. 4b bar 0.2783 um/px agrees with the
earlier audit's 72.2-72.7 px reading within 1 %. Fig. 4c: 30 um bar and lattice agree. Fig. 4d: its bar and the
lattice disagree by 1.37x; the builder's lattice scale is the better one, but band widths still read about 10 % wide (A9).

## Die scale (Fig. 4a, 7.25 um/px)

`af/die_compare.png`; 6x crops `af/d_cin_top.png`, `af/d_cin_bot.png`, `af/d_cout_top.png`, `af/d_cout_bot.png`
(both coupler columns, all four hairpins and loop lines), `af/d_stage6.png` (stage 6 column), `af/d_shuf1.png`
(shuffle 1 lattice), `af/d_centre.png` (stages 5-8), `af/d_fanjog.png` (12x, central fan jogs). Coupler rows, the
grating triangles, loop lines (x 42.4 / 1424.7 px) and hairpins, lattice columns, stage columns, pads with their trench
rings, and the ground-field openings along guides and around cells all overlay within about 1 px. The only extra
drawn feature is the probe-landing box (A4); no visible feature on the picture is undrawn. The gold field reaches the
panel edges on both picture and layout.

## Rerun

| Step | Result |
|---|---|
| sha256 before / after the runner (GDS, lyp, manifest, golden_paths, report.md, netlist.yaml, layout.png, micrograph.jpg) | identical (`af/hashes_before.txt`, `af/hashes_after.txt`) |
| runner `all` | `RUN PASS build PASS; checks PASS; lvs PASS; lyp PASS; preview PASS; negtests PASS`, 4 min 3 s (`af/run_all_20261211-234054.txt`) |
| checks | `CHECKS PASS {'wg': 0, 'optical': 0, 'metal': 0, 'ports': 0, 'bends': 0}`; 353 nets, 353 labels, 704 terminals |
| LVS (strict) | match `{'exact': 6727}`, 0 withheld, strict findings 0, errors 0; stated counts 352 / 1824 / 64 / 64 ok; nets 353 / 353 |
| negtests | 10 / 10 caught (cases a-j) |
| `scripts/build_pic_layouts.py --check` | `7 chips valid` |
| Path walks, all-OFF, netlist (`af/walk.py`) | 1: sw01_01 ... sw11_01, 0 crossings, 12 pieces -> gco_01; 32: sw01_16 sw02_24 sw03_28 sw04_30 sw05_31 sw06_32 sw07_31 sw08_30 sw09_28 sw10_24 sw11_16, 62 crossings, 74 pieces -> gco_32; 33: sw01_17 sw02_09 sw03_05 sw04_03 sw05_02 sw06_01 sw07_02 sw08_03 sw09_05 sw10_09 sw11_17, 62 crossings -> gco_33; 64: sw01_32 ... sw11_32, 0 crossings -> gco_64. All match the earlier audit and Table 2. |

## Text hygiene and sizes

- 30 committable chip files (git untracked, not ignored) plus the published manifest and `.lyp`: no non-ASCII
  characters, absolute paths, personal data, DevLog references or decision ids; the only hit is the relative
  `.scratch/negtests/` path in the `negtests.py` docstring (code documentation, acceptable). Manifest: no provenance
  tags, atlas ids or paths; `design.gdsFile` = `hu2025a-mems-benes-switch_layout_20261211.gds`; 6727 components,
  8836 connections, 353 nets equal `chip.yaml` counts.
- Sizes: committed `netlist.yaml` 5.05 MB; published GDS 9.47 MB, manifest 11.09 MB, `.lyp` 4.2 KB; web
  `layout.png` 115 KB, `micrograph.jpg` 279 KB (A11).

## Commands

```sh
uv run python -m pic_layouts.harness.run --chip pic_layouts/chips/hu2025a-mems-benes-switch all
uv run python scripts/build_pic_layouts.py --check
uv run python -m pic_layouts.harness.render --chip <chip> <chip>/outputs/layout.gds --die-compare --out af/die_compare.png
uv run python -m pic_layouts.harness.render --chip <chip> <chip>/outputs/layout.gds --bbox X0 Y0 X1 Y1 --scale S --compare --no-grow --out af/d_<name>.png
PYTHONPATH=. uv run python af/zoom.py <name> x0 y0 x1 y1 up      # Fig. 4b sub-window | layout | overlay in the builder's cell frame
uv run python af/enh.py <out> references/hu2025a/figures/img_p25_1.png x0 y0 x1 y1 up   # stretched crop with a 10 px grid
uv run python af/walk.py 1 32 33 64
```
