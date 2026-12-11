# lit_554 batch report

Distilled 2026-12-10. Papers: zeng2014, li2016a, pan2015. Page-1 titles match the source rows: li2016a is the Ghent
repository copy (accepted manuscript dated 2015-12-03, Laser & Photonics Reviews) of "Backscattering in Silicon
Microring Resonators: A Quantitative Analysis", same title and authors as the listed work; zeng2014 and pan2015 are the
Optics Express versions. None is a correction or erratum; no `garbled_text_layer` flag. Tables were checked on the page
renders (zeng2014 Table 2 on page_19.png; pan2015 Fig. 5 on page_06.png; li2016a Figs. 14-16 on page_10.png).

Validation: `merge_component_staging.py data/_staging/components/lit_554 --dry-run` -> +12 components, +56 metrics,
+0 attributes, 0 errors (the 5 WARN lines belong to already merged batches).

| paper | components | metrics |
|---|---|---|
| zeng2014 | 8 (all `row_kind: design`) | 28 |
| li2016a | 1 | 7 |
| pan2015 | 3 (all `row_kind: design`) | 21 |
| total | 12 | 56 |

No modulator rows, so no `component_attributes.csv`.

## zeng2014 (theory: optimum triply-resonant Kerr OPO design, Optics Express 2014)

- Rows: `frequency_converter.other` (OPO class as for merged OPO rows), `row_kind: design`, one per Table 2 single-ring
  example (c-Si 1.55 um, c-Si 2.3 um, a-Si:H 1.55 um, Si3N4 1.55 um) and one per Table 4 three-ring "photonic
  molecule" example (same four materials, each ring identical to the Table 2 ring). Per row: `pump_threshold_mw`
  (Table 2: 0.055 / 0.16 / 0.004 / 2.8 mW; Table 4: 0.29 / 0.65 / 0.015 / 11 mW), `width_nm` and `core_thickness_nm`
  `design_target`.
- `power_conversion_efficiency_pct` (signal output / pump input): c-Si 1.55 um about 0.1 % at 0.21 mW pump and 60 ps
  carrier lifetime (p.5, p.21); "can reach 2 %" as the carrier lifetime approaches zero (le, pump power not stated with
  the value, p.5); c-Si 2.3 um about 17 % at 1 mW (p.5); Si3N4 about 10 % at about 9 mW (p.5). No efficiency printed
  for a-Si:H or the three-ring designs.
- Basis `author_estimate` for all performance values: every number rests on the assumed linear-loss Q of 1e6 (Table 2
  footnote c) and Kerr / TPA coefficients taken from the literature (Table 1 cites refs. 29, 30, 10); Table 2 footnote b
  says the dimensions are illustrative, not actual designs (in component notes).
- Platform: `sin` for the Si3N4 rows; left empty for c-Si and a-Si:H (the paper says "silicon microring ... surrounded
  by silica" but never names SOI or a wafer stack); core and cladding in `core_material` / `cladding`.
- Fab / facility: none (nothing fabricated). Acknowledgments: none in the text. No missing orgs.
- Not entered (in notes where useful): bending-loss Q 1.7e7 of the Si 1.55 um ring (radiation-only Q, no parameter);
  linear minimum threshold 21 uW (TPA neglected, not the design's threshold); effective volumes (2.1 / 10 / 2.1 / 84
  um3; Table 4: 8.3 / 40 / 8.3 / 337 um3) and FWM coefficients (absolute um3 volumes are not converted to
  (lambda/n)^3); Table 1 n2 / beta_TPA / NFOM values (cited literature material data); normalized design curves
  (Figs. 2-5, unitless); Fig. 7(b) threshold versus carrier lifetime for a Veff 8.4 um3 cavity (figure only, a cavity
  not tied to a table row); the "10-20 dB" pump rejection expected for the three-ring design (an expectation, and
  `crosstalk_db` does not cover this class); abstract "a few percent when pumped at 10 times of the threshold" (no
  design named).

## li2016a (backscattering in Si microrings, Laser & Photonics Reviews 2016; repository copy)

- Row: one `resonator.ring` row for the measured gap series (6 coupling gaps 150-400 nm x 7 total ring lengths
  150-1000 um, rounded-rectangle add-drop rings with 4.5 um bend radius and 6.5 um couplers, 450 x 220 nm Si wire in
  oxide, TE), `test_structure` true, platform `soi` (etch depth not stated, so not `soi_strip`).
- Metrics: `linewidth_pm` 10-40 approx `measured` (p.4, "measured to be around 10-40 pm"), wavelength 1520-1560 nm
  marked inferred (range of the analyzed resonances, p.7); geometry `design_target`: width 450 nm, thickness 220 nm,
  bend radius 4.5 um, coupling length 6.5 um, gap 150-400 nm (n 6), length 150-1000 um (n 7).
- Fab: `org_imec` ("fabricated at IMEC in a passive silicon photonics technology", p.7, ref. 28). `process_name` empty
  (no PDK / process name printed; "passive silicon photonics technology" is generic). No facility statement, no
  acknowledgments section in this copy. No missing orgs.
- Not entered: Table 1 fitted split-mode widths (BW1 / BW2 14.1-22.5 pm, p.5) of three resonances of one ring the
  paper does not identify; power-coupling ratio "in the order of 1e-3" fitted vs 3.6e-3 simulated and backcoupling
  "in the order of 1e-5" (p.10): the sentence follows Figs. 14 and 15 (75 um and 100 um rings, neither in the measured
  sets) and does not say which ring; FSRs readable from Figs. 14-16 (not printed); the coupling-length series (gap
  200 nm, Lc 5-15 um, p.9) has trend plots only (Figs. 12-13), geometry-only, so no row; split statistics (1080
  resonances in 6 sets, Fig. 3; > 550 split resonances in 252 rings, Fig. 4); propagation loss "< 2 dB/cm" (cites ref.
  [8]); Lumerical mode-profile simulations (Fig. 7, gaps 200 / 300 nm, no numbers).

## pan2015 (STA-designed silicon mode (de)multiplexers, Optics Express 2015; simulation only)

- Rows: three `mode_converter.mdm_mux` `row_kind: design` rows (access TM0 to bus TM1, TM2, TM3), platform `soi`
  (340 nm SOI, air cladding), fab empty.
- Per row, all `simulated` (FIMMPROP eigenmode expansion): `coupling_efficiency_pct` > 90 over 1450-1600 nm
  (scope `per_component`, p.5, Fig. 6); `crosstalk_db` > 40 over 1450-1600 nm (p.6, Fig. 7); two `width_tolerance_nm`
  rows at 1550 nm, >= 40 nm (+/-), one with the criterion CE > 80 % (Fig. 8) and one with crosstalk < -30 dB (Fig. 9)
  (qualifier ge because the sweep ends at +/-40 nm); geometry `design_target`: length 50 um, access width W1 300 nm,
  Si 340 nm.
- The paper prints each performance statement once for all three devices; entered on each device row (each device is
  a separate design; the statement covers it).
- Not entered: bus width W2 and gap D profiles (only plotted in Fig. 5, no labelled values); coupling efficiency at
  1550 nm (only plotted; the paper notes it is not the maximum); effective-index curves (Fig. 2); Si / SiO2 indices
  (3.5 / 1.45, simulation inputs, textbook values).
- Acknowledgment: MOST of Taiwan grants (program funding, not a facility). No missing orgs.

## Judgment calls

- (a) zeng2014 rows created at all: the paper's example cavities are illustrative (Table 2 footnote b) and every value
  rests on an assumed Q = 1e6; entered as `design` rows with `author_estimate` (assumed and cited inputs) rather than
  `simulated` (the paper calls Table 2 "predicted performance" and says the Table 1 parameters "are used in
  simulation"; merged lin2016a design rows with an assumed chi2 used `simulated`). Alternative: 0 rows as for
  analytical theory papers.
- (b) zeng2014 c-Si / a-Si:H platform left empty (silicon core in silica, SOI never named) instead of `soi`.
- (c) li2016a 10-40 pm linewidth attached to the gap-series row although the paper states it for "a ring resonance"
  of its measured rings without naming which; the gap series is the main measured set (p.7). Alternative: delete
  (ambiguous sample identity) and leave the row with geometry only, which would drop the row.
- (d) zeng2014 three-ring rows as separate design rows (Table 4) with geometry restated from Table 2 per the Table 4
  footnote.
- (e) pan2015 width tolerance entered as `width_tolerance_nm` (two criteria) rather than as `crosstalk_db` 30 with the
  width range in the condition.

## Registry gaps

- `radius_um` for `frequency_converter` (zeng2014 ring outer radii 3 / 7 / 15 um, p.19 Table 2; also merged OPO rows
  such as bose2024 carry the radius only in the label). Proposed: allow `radius_um` for frequency_converter (ring /
  disk radius of a resonant converter).
- Resonator backscattering (li2016a): power backscattering per round trip Rbs (up to about 0.01, Fig. 10, p.8),
  distributed backscattering coefficient H0 per unit length (about 6-8 1/m, p.9 Fig. 11), coupler backcoupling factor
  |f| (0-0.4, p.7 Fig. 9). Proposed: `backscatter_reflectivity_per_roundtrip` (unitless power fraction, resonator) and
  `backscatter_per_length_per_m` (1/m, waveguide_platform / resonator; length-normalized power reflectivity), with the
  method (t-CMT fit) in the condition.
- Absolute nonlinear mode volume (um3) for frequency_converter / resonator (zeng2014 Veff 2.1-337 um3, p.19 Table 2,
  p.25 Table 4): `mode_volume_lambda_n3` excludes absolute volumes. Proposed: `mode_volume_um3` with the definition
  (Kerr effective volume, Purcell volume) in the condition.
