# Batch lit_446 report

Distilled 2026-12-04. Papers: lit:dai2016a, lit:hughes2018, lit:chen2018d, lit:jouguet2013. Totals: 7 components /
50 metrics (hughes2018 2 / 14, chen2018d 5 / 36, dai2016a 0, jouguet2013 0). Dry run
(`merge_component_staging.py data/_staging/components/lit_446 --dry-run`): 0 errors, 0 warnings for this batch. Helper
script: scratchpad `lit_446/build.py` (writes both CSVs).

Page-1 title check: all four cached texts are their source rows' papers. dai2016a is the IEEE JLT version (printed
Vol. 35 No. 4, Feb. 2017; online 2016-07-06, invited paper). hughes2018 and jouguet2013 are arXiv v1 preprints of the
listed journal papers (1811.01255, 1210.6216). No garbled pages flagged; chen2018d Table I is an image, read from the
p.9 render.

## dai2016a (0 components / 0 metrics)

Invited review (abstract: "a review is given on our recent progresses"; conclusion p.12: "a review for our recent
work"). Every device result is attributed to the author's own earlier papers: AWGs and interleaver-AWG [34] (Figs.
1-2), bent-DC MRR filters [37] (Fig. 3), HPWG polarizers [49], [50], SWG polarizers [52], [55] (Fig. 4), bent-DC +
SWG PBS [84] (Figs. 5-7), cut-corner PR [92], [93], taper + ADC PSR [94], MMI-filter PSR [108] (Figs. 9-12; the
Fig. 9 caption has no citation but the p.6 text assigns the device to [108]), ADC mode demux [117], [118] (Fig. 13),
hybrid PDM-MDM [121], [122], PDM-WDM [123], MDM-WDM [10], [124], bent-DC MZS [145] (Figs. 19-21), AWG ROADM [160]
(Figs. 22-24), graphene nano-heater [174]. Nothing entered (values the authors restate from their own earlier papers
are cited values; invited-review precedent heck2010 / estevez2011). The p.2 sentence on "AWGs fabricated in our lab"
(crosstalk about -20 dB at 400 GHz, -12 dB at 200 GHz) carries the Fig. 1 caption citation [34]; not entered.

## hughes2018 (2 components / 14 metrics)

- `cmp_lit_hughes2018_kerr_switch_1to1` (`switch_fabric.other`, `row_kind: design`): 1-to-1 Kerr power switch.
  IL 0.079 dB (98.2 % low-power transmission), on/off extinction 15.0 dB (98.2 % vs 3.1 %), access waveguide width
  300 nm, design region length 10 um, footprint 16 um2 (10 x 1.6 um, derived).
- `cmp_lit_hughes2018_kerr_switch_1to2` (`switch_fabric.other`, design): 1-to-2 power-dependent router. IL 0.872 dB
  (right port, linear, 81.8 %) and 0.926 dB (bottom port, nonlinear, 80.8 %), crosstalk 11.4 dB (linear, 81.8 vs
  5.9 %) and 11.2 dB (nonlinear, 80.8 vs 6.1 %), 1 input / 2 outputs, width 300 nm, length 6 um, footprint 36 um2.
- All dB values are arithmetic on printed simulated percentages and stay `simulated` (formula in notes). Wavelength
  2000 nm as printed; polarization `tm` = the paper's 2D TM (out-of-plane E only), stated in condition.
- Platform `other` (chalcogenide in air; the paper prints "Al2S3" and calls it chalcogenide glass; material kept as
  printed in `core_material`). Fab / facility empty (simulation only).
- Not entered: switching powers (about 1e-3 and 2e-2 W/um) and design input powers (0.157 / 0.057 W/um; Table S1 prints
  157 / 57 mW/um), which are per-length powers of a 2D model with no registry parameter; maximum nonlinear index shifts
  4.0e-3 / 3.9e-3; 38 GHz FWHM of the 1-to-1 transmission resonance (see registry gaps); 1-to-2 "operational
  bandwidth approximately 90 GHz" (definition not printed; SI only shows the spectrum); optimization settings (grid
  40 nm, low-pass filter feature size 160 / 200 nm, projection strength) and the Supp. n2 / damage-threshold numbers
  (cited from refs. [30], [34], [35], [39]).

## chen2018d (5 components / 36 metrics)

- `cmp_lit_chen2018d_mdm_3mode_link` (`mode_converter.mdm_mux`, fabricated, `soi`): IL TE0 / TE2 / TE4 0.5 / 2.5 /
  4.8 dB (`de_embedded`, reference waveguide, Fig. 13 caption), crosstalk > 22 / 19 / 16 dB over 1525-1585 nm,
  TE0 crosstalk > 25 dB at the four test wavelengths 1530-1560 nm (Sec. V), calculated IL TE2 about 1.75 dB and TE4
  2.76 dB (`simulated`, `loss_breakdown`), Table I EL 2.3 dB (`author_estimate`, `unspecified` scope), geometry
  (about 160 um per MUX / DEMUX, 180 nm gaps, 500 nm I/O, 20 um taper, Si 220 nm, 2 um SiO2 cladding, 3 in / 3 out).
- `cmp_lit_chen2018d_bridged_coupler_te2` (`mode_converter.other`): width tolerance +/-20 nm for about 1 dB
  coupling-efficiency drop (Table I, Fig. 10(c), simulated), calculated coupling length 33.773 um, 3 x 1200 nm, gap
  180 nm.
- `cmp_lit_chen2018d_bridged_coupler_te4` (`mode_converter.other`): calculated coupling loss 0.1 dB (TE4 transfer)
  and 0.5 dB (TE2 passing), calculated coupling length 50.378 um, 3 x 2000 nm, gap 180 nm.
- `cmp_lit_chen2018d_oval_converter_te2` / `_te4` (`mode_converter.converter`): 3D-simulated conversion loss
  0.19 / 0.67 dB (forward to TE0) and 0.49 / 1.89 dB (reverse), TE2 converter tolerance +/-50 nm for < 0.1 dB
  change (Fig. 11), length A1 + A2 = 6.045 / 8.792 um and width 2B = 2696 / 3966 nm (derived from printed A1, A2, B).
- Fab `org_peking_university`: abstract "we design and fabricate", all six authors at Peking University (State Key
  Laboratory of Advanced Optical Communication Systems and Networks). No facility named. Process name none printed
  ("standard SOI technology" is generic). Platform `soi` (etch depth not stated).
- Not entered: 16QAM link results (OSNR penalties, BER, 10.68 Tb/s aggregate); simulated supermode indices (no
  effective-index parameter for `mode_converter`); coupling lengths of the non-target modes (TE0 911.76 / 4558.8 um, TE2 350.3 um;
  design analysis, not device properties); the 2D-EIM optimum -0.16 dB of the TE2 converter (the 3D
  value is entered; the paper's loss budget uses the 2D value); bend radius R1 = R2 = 20 um (`min_bend_radius_um` not
  allowed for `mode_converter`); conventional-ADC comparison (Wn 374 nm, about 3 dB worse at 20 nm); Table I rows of
  other works; fabrication error estimate 20-30 nm (an explanation, not a measurement).

## jouguet2013 (0 components / 0 metrics)

Fiber CV-QKD system (GG02, 1550 nm pulsed laser diode, unbalanced coupler, amplitude / phase modulators, variable
attenuators, 20 m delay lines with Faraday mirrors, PBSs, dynamic polarization controller, balanced pulsed homodyne
detector, 25 / 53 / 80.5 km standard fiber). No part is identified by maker or structure and none is characterized as a
component. Not entered:
- homodyne detection efficiency eta = 0.552 (uncertainty 0.025) and electronic noise 0.015 shot-noise units (p.3
  Fig. 2 caption, calibration): the paper does not say whether eta is the photodiode efficiency or Bob's whole
  detection path (PBS, delay line, polarization controller); a discrete active receiver of unknown build; electronic
  noise in SNU has no parameter;
- fiber channel losses 5.0 / 10.6 / 16.1 dB at 25 / 53 / 80.5 km (transmission link, not a component);
- key rates, SNR, excess noise, error-correction efficiency (system metrics).

## Judgment calls for the auditor

1. hughes2018 entered as two `design` rows although the model is 2D (infinite out of plane), unlike christiansen2020
   (0 rows). Reason: waveguide-fed devices with modal-overlap port powers (the manolatou1999-type case), not
   plane-wave model problems. Alternative: 0 rows.
2. hughes2018 classes: both switches `switch_fabric.other` (single switch elements). The 1-to-1 device could instead
   be an optical limiter / `resonator.other` (the paper says it resembles a Bragg-mirror resonator).
3. hughes2018 platform `other` and material "Al2S3" as printed (chalcogenide glass); polarization `tm` from the 2D TM
   definition.
4. chen2018d IL conflict: Fig. 13 caption 0.5 / 2.5 / 4.8 dB entered; Sec. IV text "about 0.5 / 3.0 / 5.0 dB" in
   notes.
5. chen2018d Table I EL 2.3 dB entered as `author_estimate` with scope `unspecified` (origin not stated; it does not
   follow from the per-channel IL). Alternative: not entered.
6. chen2018d calculated TE2 link IL "approximately 1.75 dB" kept as printed (`approx`) although its printed terms
   sum to 1.65 dB (noted).
7. chen2018d Table I fabrication tolerance (+/-20 nm for about 1 dB) put on the TE2 bridged-coupler row (the Fig. 10
   sweep behind it), not on the link row.
8. chen2018d coupling lengths 33.773 / 50.378 um entered as `simulated` calculated lengths (the drawn lengths chosen
   from the Fig. 4 sweep are not printed), not `design_target`.
9. chen2018d fab `org_peking_university` from the first-person "we design and fabricate" with all authors at one
   university.
10. chen2018d sub-components (bridged couplers, oval converters) are `fabricated` rows (they exist on the measured chip)
    with only simulated / calculated values.
11. jouguet2013 0 rows (homodyne detector efficiency not entered, reference plane not stated).

## Missing fab / facility orgs

None (Peking University is `org_peking_university`; no other fab or facility statement in the batch).

## Registry gaps

- `bw_fwhm_ghz` (or a 3-dB-width-equivalent) for `switch_fabric`: hughes2018 1-to-1 switch transmission resonance
  FWHM 38 GHz (p.4 Sec. Inverse design of optical switches). Proposed definition: "full width at half maximum of the
  switch's transmission passband in frequency, as stated" (single value; low priority).
- `effective_index` for `mode_converter`: chen2018d simulated supermode indices 2.1639 / 2.1407 / 2.118 of the TE2
  bridged coupler (p.3 Sec. II-A). Low priority (design analysis values).
- `min_bend_radius_um` for `mode_converter`: chen2018d R1 = R2 = 20 um bends of both stages (p.2 Fig. 2 caption).
