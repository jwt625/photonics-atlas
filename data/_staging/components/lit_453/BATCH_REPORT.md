# Batch lit_453 report (2026-12-05)

Papers: lit:phillips2011, lit:yang2021a, lit:gajda2012, lit:patel2004. Page-1 titles match the source rows for all
four; none is a correction or erratum. No `garbled_text_layer` flag; yang2021a (arXiv two-column) and the gajda2012
Table 1 were checked against the page renders.
Validation: `merge_component_staging.py data/_staging/components/lit_453 --dry-run` -> +12 components, +39 metrics,
+0 attributes, 0 errors (the 3 warnings printed are on rows of other, already merged sources). No
component_attributes.csv (no modulator rows).

| paper | components | metric rows |
|---|---|---|
| phillips2011 | 2 | 7 |
| yang2021a | 2 | 4 |
| gajda2012 | 5 | 18 |
| patel2004 | 3 | 10 |

## lit:phillips2011 (Optics Express 2011, numerical study of QPM supercontinuum)

- Modelling paper: it simulates the RPE PPLN waveguide experiments of its ref. [1] (Langrock, Fejer, Hartl,
  Fermann, Opt. Lett. 2007: authors shared with this paper; not in the corpus). Experimental spectra (Fig. 1(a),
  Fig. 6(a)) are reproduced from ref. [1] and not entered (D259 / D408). QPM lengths (29 mm, 17.4 mm), periods
  (7-11 um linear chirp, 27.5 um / 26.2 um), pulse energies and durations, and the "approximately 0.1 dB/cm" loss are
  restated from ref. [1]: label / notes only, no metric rows (rule 3).
- 2 rows, `frequency_converter.other`, platform `other` (RPE LiNbO3 channel waveguide; kasture2016 / suntsov2021
  precedent): the only values new to this paper are its own estimated mode areas from the authors'
  proton-diffusion model (ref. [9]) with the mode area definition on p.4: 1043 nm TM00 16.30, 521.5 nm TM00 6.37 and
  TM10 9.80 um2 (p.6); 1580 nm TM00 28.48, 790 nm TM00 11.35, TM02 17.55, TM10 19.09 um2 (p.12), all `simulated`.
- Not entered: modal overlap integrals theta (no parameter; in notes), chi(2) / chi(3) / Raman material
  coefficients and the Table 1 Raman Lorentzian fit (material data, mostly cited), simulated spectra (no single-value
  span; supercontinuum spans are excluded from comb_span_nm), the empirical effective-index offset, OH absorption
  peak (model input), the 7-8 um weak-chirp comparison grating (no value of its own).
- Fab / facility: none stated (acknowledgment is AFOSR grants only). No missing orgs.

## lit:yang2021a (arXiv 2103.03380 v1 of the Nature Communications paper)

- 2 rows on one physical device (D396 cross-note): `resonator.disk` 3 mm silica wedge resonator on Si (q_intrinsic
  79e6 `author_estimate`, method not stated, D403; fsr_ghz 21.95258 at 1551.5 nm `measured`; radius 1500 um
  `derived`) and `frequency_converter.other` squeezed microcomb (pump_threshold_mw 135 at 1550.5 nm, `measured`,
  method and reference plane not stated). Scope: lithographic chip-scale wedge resonator, kept (D411).
- Not entered (registry gaps, values in notes): raw two-mode squeezing 1.6 +/- 0.2 dB, anti-squeezing 5.5 +/- 0.1 dB
  (qumodes -4 / 4, p.3) and 6.5 dB maximum (p.2), 3.1 dB inferred at the output waveguide (p.2), 40 qumodes / 20
  pairs within 1 THz (p.2), qumode equidistance within the 5 MHz resolution (p.4), field escape efficiency 83 % (p.2)
  and 77 % (p.4). Proposed definitions: `squeezing_db` (frequency_converter: measured quadrature-noise reduction
  below shot noise, raw vs loss-corrected in condition); `escape_efficiency_pct` (resonator: kappa_c / (kappa_c +
  kappa_0)). The 1 THz span is printed in THz only (not comb_span_nm).
- Inconsistency noted: pumped resonance printed at 1550.5 nm (p.2), cw laser and FSR wavelength at 1551.5 nm (p.3,
  p.5). Threshold row uses 1550.5 nm, FSR row 1551.5 nm, each as printed with its value.
- Fab / facility: none stated (ref. 34 cited for the wedge resonator type; author Hansuek Lee at KAIST, no
  fabrication sentence). Acknowledgment thanks UVA individuals for equipment access and calibration help (staff
  thanks, not a facility). No missing orgs.

## lit:gajda2012 (Optics Express 2012, CW FWM in p-i-n SOI nano-rib waveguides)

- 5 rows: p-i-n FWM converter 4 cm (`frequency_converter.other`, ayan2023 precedent; CE in % from dB, `derived`),
  no-p-i-n FWM converters 1 cm and 4 cm (one row per physical design), nano-rib waveguide (cut-back 2 dB/cm,
  `measured`), 1D grating coupler (5 dB per coupler, `author_estimate`, origin not stated).
- p-i-n converter: peak "better than -1 dB" -> 79.43 % `gt` `derived` at 1542 nm, 3 nm detuning, 26 dBm in-coupled,
  -20 V (bias from Table 1; the Fig. 7 caption gives none), 35 C stage. Figure reads (`extracted_from_figure`,
  +/- 0.2-0.3 dB): Fig. 7 best points at 1552.5 nm (-2.3 dB, 58.9 %) and 1562 nm (-3.3 dB, 46.8 %); Fig. 6(b) top
  points at 20 V (-2.3 dB) and 0 V (-8.2 dB) at about 26.5 dBm.
- No-p-i-n rows: "saturation of efficiency around -24 dB" stated once for both lengths -> 0.398 % `approx` on each.
- Not entered: "starts to decrease at about 6-nm detuning" (no defined bandwidth level); +4.5 dB / +7 dB
  improvements (relative to other groups, refs. [6], [3]); Table 1 rows of other works; Fig. 2 / Fig. 8 simulations
  (model with assumed losses and cited gamma / TPA; Fig. 8 predicts net conversion gain only for a hypothetical
  0.5 dB/cm waveguide, no design row made); fit dispersion -1000 ps/(nm km); companion-paper loss data (ref. [20]).
- Fab empty: first-person "we fabricated" (p.4) but the authors are at TU Berlin, IHP and Fraunhofer HHI (not one
  org) and the BiCMOS line is not named. process_name "BiCMOS line, 248-nm lithography" (printed flow wording without
  a foundry, D536 style). No facility statement; acknowledgment is DFG funding only. No missing orgs.

## lit:patel2004 (IEEE PTL 2004, Agilent Er-Yb phosphate-glass waveguide amplifier)

- 3 rows, `amplifier.rare_earth`, platform `glass` (Ag+ diffused glass; brusberg2025 IOX precedent): 8/12 wt.%
  3 mm (4.1 dB peak net gain at 1534 nm, 150 mW incident pump, `measured`; coupling loss "approximately 3-5 dB" per
  facet `author_estimate`, origin and wavelength not stated), 8/12 wt.% 4.5 mm and 4/3 wt.% 5 mm (Fig. 3 top points
  about 2.4 dB at about 158 mW and 1.4 dB at about 178 mW, `extracted_from_figure`). Lengths and 4 um width
  `derived` (unit conversion).
- Not entered: 0.5 dB/cm scatter loss (other groups' measurement, ref. [9], assumed comparable); Fig. 1 theoretical
  maximum gain (full-inversion formula); 200 kW/cm2 saturation intensity and Fig. 2 gain vs mode radius (simulation
  of Gaussian modes, no fabricated design); zero-pump net gain -9.6 / -5.4 dB (absorption; in notes); gain per unit
  length (not printed; 4.1 dB / 3 mm not computed since gain_db_per_cm is "as stated").
- Fab empty: passive "Waveguides were fabricated" (p.1) with no org; all authors were at Agilent Technologies at the
  time, but D80b does not infer the authors' org. Schott Glass Technologies melted the doped glass (material
  supplier, note only). No missing orgs.

## Judgment calls for the auditor

1. phillips2011: 2 rows kept only for this paper's own simulated mode areas of the ref. [1] devices (row_kind
   `fabricated`, since the waveguides exist, with a note that fabrication and measurement are in ref. [1]).
   Alternative: 0 rows, as for reviews that only restate earlier results (lee2009 / vazimali2022 style).
2. yang2021a: second row `frequency_converter.other` for the squeezed microcomb (to carry the 135 mW parametric
   threshold, not allowed on `resonator`), cross-noted to the `resonator.disk` row (D396). The threshold is
   `measured` with "method not stated"; could be `author_estimate`.
3. gajda2012: geometry 500 / 220 / 50 nm entered as `design_target` although printed in the SEM figure caption with
   H / s / w labels (could be `measured`). Peak CE bias -20 V taken from Table 1 (Fig. 7 caption silent).
4. gajda2012 and patel2004: coupling losses (5 dB per GC; 3-5 dB per facet) `author_estimate` as loss-budget terms
   of unstated origin; either could be argued `measured`.
5. patel2004: net gain `measured` although the paper does not say how coupling loss was removed (ref_plane
   `unspecified`); 4 um width from the Fig. 1 caption versus the "3-um aperture" in the text (both in notes).
6. gajda2012 no-p-i-n rows: wavelength 1550 nm `wavelength_inferred` from the abstract's "around 1550 nm" (D393 treats
   that wording as stated; the Fig. 5 pump wavelength itself is not printed).

## Registry gaps

- `squeezing_db` (frequency_converter / quantum source): yang2021a 1.6 +/- 0.2 dB raw, 3.1 dB loss-corrected,
  anti-squeezing 5.5 / 6.5 dB (p.2-3). Same gap as the lit_136 audit (stokowski2023) and kao2026.
- `escape_efficiency_pct` (resonator): yang2021a 83 % (p.2), 77 % (p.4).
- FWM conversion bandwidth with a stated criterion: gajda2012 has none (only "starts to decrease at about 6 nm").
