---
title: "Final audit: doerr2011b-si-mcf-diversity-rx"
date: 2026-12-18
mode: fresh-context, read-only (skill step j, last pass before publication)
---

# Final audit: doerr2011b-si-mcf-diversity-rx (2026-12-18)

Chip `pic_layouts/chips/doerr2011b-si-mcf-diversity-rx/`, GDS sha256 63b66022a55022d5... Source: C. R. Doerr and T. F. Taunay, IEEE Photon.
Technol. Lett. 23(9), 597 (2011), read in `references/doerr2011b/` (text, Fig. 2 schematic, Fig. 3 layout drawing, Fig. 4 photograph).
Everything that writes ran in a copy of the harness and chip folder in a scratch directory (the repository venv's Python, no network). The chip
folder and its web files hash the same before and after (91 files). Picture px are px of `references/fig4_deskew.png` (1025 x 464, 4.028 um/px);
drawing px (dpx) are px of `img_p02_2.png` (Fig. 3).

## Verdict

**Publish after N1-N3 (text only, no geometry change); N4 and N5 can go to the deferred harness / conventions round.** No high and no medium
finding. Every earlier finding F1-F8 and S1-S6 is fixed as claimed and checked on my own measurements. Five new low findings: two stale texts
(one of them user-facing in the manifest), one internal contradiction in the scale wording, a heater-centring guard whose share reads 113 % on the
built layout, and the HEATER layer number outside the convention for custom layers.

## Runs

| Item | Result |
|---|---|
| `run --chip ... all --date 2026-12-18` (copy) | RUN PASS: build, checks (9 classes 0), lvs, lyp, preview, negtests (24 cases) and guards g0-g13 |
| Determinism | two builds byte-equal to each other and to the committed `outputs/layout.gds`; lyp, manifest, `golden_paths.json`, `report.md`, `layout.png`, `netlist.yaml` byte-equal to the committed files |
| `checks --selftest` | PASS (143 cases) |
| LVS strict | 226 exact + 1 withheld (die text), strict findings 0, errors 0; stated counts 7 / 14 / 14 ok; nets 30 = 30 |
| `schematic --clashes` | 0 in 0 of 30 views |
| `lyp --check` | equal to the config, 10 layers in 3 groups |
| `scripts/build_pic_layouts.py --check` | 19 chips valid |
| `ruff check` on the chip folder | all checks passed (`ruff format --check` would reformat 9 files; geravand2025, akazawa2026 and doerr2015 show the same, so not a finding) |
| Published names | lvs.yaml `published_gds_name`, lyp `output` / `hf_name`, manifest `design.gdsFile`, chip.yaml `files`: all `doerr2011b-si-mcf-diversity-rx_layout_20261218.*` |
| Micrograph web copy | 1025 x 464, mean difference 1.0 grey levels from the original embedded image, 7.2 from the turned copy: original published |

## Earlier findings

| Id | Status | Own evidence |
|---|---|---|
| F1 path differences | fixed | See the section below: arithmetic, GDS lengths and both figures |
| F2 photodiode spots | fixed | Withheld line in params.md and in all 14 photodiode sources of the netlist, with place, size, count and why not drawn. My rows through all 14: west peak 110-155 at -3.6 to -5.1 px, east peak 100-153 at +4.4 to +6.0 px, against a field of 88-120 |
| F3 plate end frames | fixed | M1 outline vertices: left frame x 64.0-80.5, y 282.0-293.5; right x 957.4-974.0, y 283.0-294.5; under the bar only inside its outline. Intensity rows: the dark frame runs from the via square to the bar on both ends (left x 74-79 at 74-97 grey, right x 957-964 at 56-91, field 108) |
| F4 die height | fixed | die_note "4.09 x 1.54 mm ... both 2.3-2.7 percent over the caption"; DIE box 4093.7 x 1541.1 um; params.md Scale and the scale.yaml die_height note record the uniform ratio. Two leftover sentences, see N3 |
| F5 groove duty | fixed | My half-intensity read of the Fig. 3 close-up (rows 20-140, x 125-315): 15 white grooves 4.69-5.78 dpx, period 10.41 dpx, duty 0.520. `groove_width_um: 0.40` tagged `[measured]`. Two stale "assumed" texts, see N1 |
| F6 die text reason | fixed | netlist `withheld`, params.md and the manifest note carry the specific reason. 8x autocontrast crop: a serif I and a D-like outline, strokes about 1 px; "outlines, likely silicon or oxide" is a fair reading |
| F7 heater draw order | fixed | HEATER 39/0 below M1 41, VIA1 44, M2 45, so gdsjam (ascending layer order) paints the heater under the leads and bars; lyp lists HEATER first in the Metal group, render.yaml class order HEATER, M1, M2; preview re-rendered byte-equal. Convention note, see N5 |
| F8 spelling | fixed | chip.yaml name "fiber"; no "fibre" in the manifest |
| S1 bend floor | fixed | Floor 30 um; cell floors 40 um (`t[em]\d_(n|s)`, 28 placements) and 75 um (arms, 28 placements); negative tests u (fan 24 um), v (U-turn 26 um), w (U-turn 36 um) caught. The "exempts nothing (stale entry?)" warnings are harness observation H3, deferred |
| S2 heater centring | fixed | `device_guard` from build.py; g10 (TE 2 um north) and g11 (TM 2 um south) caught by the centring line itself. Calibration, see N4 |
| S3 heater-end vias | fixed | Tab runs 1 um past each via (`VIA_ENCLOSURE_UM`); on the GDS all 4 via cells lie inside HEATER with exactly 1.0 um margin; g12 caught |
| S4 germanium on body | fixed | Guard on the body box with 1 um margin; g13 (3 um along) caught |
| S5 VIA1 over_core | fixed | Key gone; `etch_info` lists GE, HEATER, M1, M2, DIE only; etch 0 |
| S6 smallest bend | fixed | params.md "30.0 um drawn (fan corners); the bend check reads 29.35 um" and the three floors listed |

### F1: interferometer path differences

- Arithmetic: two channels 20 nm apart need a 40 nm free spectral range; dL = lambda^2 / (n_g x 40 nm) = 1.501^2 / 0.040 / n_g = 56.33 um / n_g.
  TE n_g 3.78 gives 14.90 um; the drawn 14.96 um is n_g 3.765. TM n_g 4.15 gives 13.57 um; the drawn 13.59 um is n_g 4.145. The stated
  ranges (3.7-3.95, 4.0-4.2) give 14.26-15.22 and 13.41-14.08 um; at 1.15 um per um of offset that is 66.4-67.2 um (TE) and 64.9-65.5 um (TM),
  the intervals in `cells.yaml`. Correct.
- Drawn geometry: arm area / 1.3 um on the GDS: TE upper 354.69, lower 369.66, difference 14.96 um; TM 350.34 / 363.96, 13.62 um (area method,
  0.03 um above the build log's 13.59). Both arms are 1.3 um wide end to end; the 0.6 um tapers sit symmetrically in the couplers, so the arm
  difference is the path difference. Smallest arm radius 81.9 um.
- Photograph: darkness centroid of the heater against the drawn lower arm, column by column over +-20 px of the arm middle, columns within 10 px of
  the return bar skipped: TE rows 1-7 median -0.02 to -0.24 px (all rows -0.12 px, 0.5 um north of the drawing), TM -0.22 to -0.37 px (all
  -0.30 px, 1.2 um). The drawn arms are on the heater lines within a third of a pixel; the picture does not prefer the old 69.0 / 66.1 um.
- Fig. 3, at 6x and numerically (centroid of the upper and lower arm at the arm middle, scaled by the upper offset 49.0 / 48.7 um): TE rows 1-6
  read 65.5-69.8 um, row 7 72.8 um; TM rows 1-6 62.8-68.9 um, row 7 72.3 um. Row 7 reads the upper arm 0.6 dpx low and the lower 0.5 dpx high
  on both halves, so the fix report's "row 7 1-2 dpx off" holds. Means without regard to row 7: about 68.5 (TE) and 65.6 um (TM). The drawn 67.0 /
  65.1 um lie inside the row-to-row scatter (sd about 0.4 dpx = 1.6 um). The `[estimate]` tag and the params.md paragraph are right.
- Minor wording, no change asked: the cells.yaml comment computes 14.9 um at n_g 3.78 and draws 14.96 um (n_g 3.76); params.md states both.

## Electrical regions and lanes

| Region | Status |
|---|---|
| 29 lower GSG pads, 14 signal tapers, 15 ground leads | drawn |
| Capacitor: ground bar (M2) over the bias plate (M1), 14 dark tabs with vias, two end frames with via squares | drawn; frames as measured (F3) |
| 2 corner pads (PD Bias), 2 vertical bias lines, 2 diagonal return bars with via dots | drawn |
| 14 heater pads and leads, 14 heaters with their vias | drawn; TM half overlay at 3x: leads, tips, bar and heater arcs on the picture |
| Photodiode contacts | drawn, plan assumed; the spots beside each photodiode withheld with the reason (F2) |
| Die text | withheld with the reason (F6) |

Lanes: the merged core has 7 pieces; each holds 1 grating (15 grooves), 2 heater-tuned interferometers and exactly 2 germanium photodiodes,
with 4 loops (two interferometers, two lanes meeting at the two photodiodes). conn 0 over 84 optical connections, nets 0 over 75 electrical
connections. Schematic: 59 wires on trace components all dashed, 56 on waveguide components all solid; root, TE 1, PD 1-2 and TE heater
views looked at: electrical dashed, optical solid.

User-facing text: chip.yaml, manifest design name, provenance, credit, component names, descriptions and notes, schematic labels ("H TE1",
"PD Bias", "Return bar"): no decision ids, DevLog references, agent names, local paths, `cmp_` / `lit_` ids or emoji. Connection notes carry
port paths (`te1_split.o2 -> te1_comb.o1`), the harness format of every chip. Stale wording see N1, N3.

## New findings

### N1 (low) "Groove duty assumed" left in the manifest and the layer description

`config/lvs.yaml` `provenance.source` (published in the manifest): "coupler widths, groove duty, vias and photodiode contact plan are assumed".
`config/layers.yaml` GRATING `desc`: "groove width assumed half the pitch". The duty is now measured (0.52, drawn 0.40 um). The provenance also
says arm shapes come from the layout drawing, while the lower-arm offsets are now set from the stated 20 nm spacing.
Fix: provenance "... arm shapes, coupler lengths, grating positions, groove duty and photodiode tapers on the layout drawing, the lower-arm
offsets set from the stated 20 nm channel spacing; coupler widths, vias and photodiode contact plan are assumed."; GRATING desc "...;
groove width 0.40 um measured on the Fig. 3 close-up (duty 0.52)". Re-export LVS.

### N2 (low) scale.yaml `method` still calls the excess a dicing margin

`config/scale.yaml` `method`: "the die is taken as cut about 90 um wider than its nominal size". The die_height note in the same file, params.md
and die_note now say a uniform 2.3-2.7 percent in both directions, not a dicing margin. Fix: replace the sentence with "the die outline is
2.3-2.7 percent over the caption in both width and height (a uniform ratio, not a dicing margin)".

### N3 (low) chip.yaml scale_note says the height agrees

`chip.yaml` `scale_note`: "the stated 1.5 mm height (3.79-4.05) agree", beside a die_note that calls the height 2.7 percent over. Fix: "the
4.0 mm arrow of the layout drawing (3.99-4.09) agrees; the stated 1.5 mm height agrees only through its rounding (3.92 um/px at 1.5 mm); the
stated 4.0 mm width disagrees by 2.3 percent; neither die size is used."

### N4 (low) Heater-centring share reads 113 % on the built layout

`guards.device_guard` shrinks the merged HEATER (arc plus the two contact tabs) by 3.9 um and divides the strip inside the +-1 um band by
0.2 um x (heater length - 7.8 um). The shrink leaves extra area where the tabs join the arc ends, so the built layout reads 113 % (TE and TM, my
replication; the same 113 % at a 0.25 um band). The 95 % threshold is therefore about 84 % of the real length: a heater with about 15 % of its
length off the arm passes. Whole-heater shifts are still caught (g10, g11 read 0 %). Fix: build the strip from the arc only (subtract the two
tab boxes, or shrink `path_polygon(H, ...)` before the union), or require the share to be at least 0.95 of the as-built value; add a negative
case that moves one heater end 30 um off the arm. With N1-N3 or later; not a publication blocker.

### N5 (low) HEATER at 39/0 is outside the layer convention

CONVENTIONS.md (Layers): generic layers keep their number (HEATER 47/0); chip-specific layers take 80-99. The chip draws HEATER at 39/0 with
`src: custom` and a reason, to get the gdsjam paint order right (F7). 80-99 would paint it over M2 again, so the number is the right choice, but
it is undocumented as an exception. Fix (coordinator, conventions round): record it in DevLog-041 as a decision and add to CONVENTIONS.md that a
generic layer may be renumbered below the metal that covers it for gdsjam paint order, `src: custom`, reason in its `desc`. No chip change.

## Not findings (checked)

- Bend floors catch what S1 asked; the arm floor of 75 um accepts arms down to about 70.5 um after the 6 % tolerance, as the structure audit
  designed (the check reads the drawn arms 6.4 % low).
- A few small dark dots on the TM leads and the right bias line of the photograph (3x crop) read as blemishes; none sits at a heater end.
- The heater-end via margin is exactly 1.0 um (guard at 1.0 um passes, 1.5 um fails): by design.
