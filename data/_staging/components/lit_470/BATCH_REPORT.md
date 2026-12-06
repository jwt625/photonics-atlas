# lit_470 batch report (distill, 2026-12-05)

Paper: lit:shang2027, "CMOS-compatible broadband silicon grating coupler using dual-etch nonlinearly inverse-apodized
subwavelength gratings" (Nanjing University of Science and Technology). Cached copy = SSRN preprint (abstract 6985763,
not peer reviewed, watermark on every page) of the listed Optics Communications paper; page-1 title matches. Text
layer clean (pages 1-9; pages 10-14 repeat the figure text); figure values read from page renders `page_04` - `page_07`.
Every component note says the values come from the preprint.

Validation: `merge_component_staging.py data/_staging/components/lit_470 --dry-run` -> +5 components, +40 metrics,
0 errors (the three warnings name rows of other papers already merged).

## Components / metric rows (5 / 40)

| component_id | kind | metrics | content |
|---|---|---|---|
| cmp_lit_shang2027_dnswg_gc | fabricated | 17 | measured: peak IL 0.97 dB at 1556 nm (loopback_half), center 1556 nm, 1-dB BW 65 nm, 3-dB BW > 95 nm, optimal fiber angle 14 / ~8 / 6 deg at 1530 / 1550 / 1570 nm, tooth-width tolerance +/-20 nm (peak CE varies ~0.4 dB), 700 pm/nm (derived); simulated: CE 80 %, 1-dB BW 97 nm, directionality 88 %; geometry: min feature 190 nm, footprint 750 um2 (derived from 30 x 25 um), Si 220 nm, BOX 3 um, full etch 220 nm |
| cmp_lit_shang2027_uniform_dual_etch_gc | fabricated | 10 | measured: peak IL 1.55 dB at 1554 nm, center 1554 nm, 3-dB BW 72 nm; simulated: CE 70 %, 1-dB BW 91 nm, directionality 77 %; period 875 nm (derived from 0.875 um); Si / BOX / full etch |
| cmp_lit_shang2027_single_etch_swg_gc | design | 3 | simulated comparison design: CE 40 %, directionality 41 %, full etch 220 nm |
| cmp_lit_shang2027_dnswg_gc_dd1_p20nm | fabricated | 5 | center 1569 nm (measured, assigned from Fig. 5(b)), peak IL ~0.95 dB (extracted_from_figure); Si / BOX / full etch |
| cmp_lit_shang2027_dnswg_gc_dd1_m20nm | fabricated | 5 | center 1541 nm (measured, assigned from Fig. 5(b)), peak IL ~1.1 dB (extracted_from_figure); Si / BOX / full etch |

All rows: `fiber_chip_coupler.grating`, platform `soi`, TE0, fab / facility empty, process_name "mature 180 nm CMOS
process via an MPW foundry service (200 mm SOI)" on the fabricated rows (empty on the design row).

## Values not entered and why

- Shallow-etch depth: the paper prints both "h2 = 90 nm, leaving a 130 nm high silicon ridge" (p.2 Sec. 2) and a
  "130 nm partial etch" / "partially etched trench (130 nm deep)" (abstract p.1, p.2 intro, p.5, conclusion p.7).
  Conflicting, not entered (noted on the etch_depth rows).
- Fill factors fx1 = 0.23, fx2 = 0.77 (p.3): defined as "duty cycles of the deep etched and shallow etched regions"
  (p.2) and called "top and bottom fill factors" (p.3); 0.23 + 0.77 = 1 while each period also has unetched Si (p.5).
  Which fraction is tooth vs trench is not fixed: not entered.
- Apodization slopes k_top = 1.5, k_bot = 2 (p.4): no registry parameter; in component notes.
- "Theoretical maximum approaching 90 %" directionality of the k sweep (p.4 Fig. 2(a)): sweep maximum, not the chosen
  design (88 % entered for that).
- Fig. 4(b) / 4(c) 3D-FDTD curves: no printed values (printed simulated values of Fig. 2 entered).
- Uniform coupler ripple FSR ~9 nm (Fig. 4(b)) and effective Fabry-Perot cavity length ~83.4 um (p.6): no parameter
  for fiber_chip_coupler (see registry gaps).
- ~6 nm simulation-to-measurement red shift; etch-depth deviation +/-5 nm and sidewall roughness ~3 nm rms (p.6:
  given as typical MPW tolerances explaining the mismatch, "estimated", not measured on the device); ~2 nm period
  deviation seen in the microscope image (p.5, no parameter, reference not stated).
- SEM labels 679 nm and 872 nm (p.5 Fig. 3(c)): the text does not say which dimensions they mark (872 nm looks like
  a local period but that is not stated). 190 nm label used only as a cross-check of the printed narrowest feature.
- Fig. 5(a) coupling efficiency vs fiber angle points (e.g. about -1.0 to -1.3 dB at 1550 nm over 6-14 deg): figure
  only; the printed optimal angles are entered.
- Fig. 2(a) single-etch directionality curve (about 37-41 %): no printed value; 30-50 % range of single-etch SWG
  gratings is cited (ref. 24).
- Introduction values (Chen 2017, Zhang 2020, Xu 2021, Wang 2024; p.2): cited work.
- Setup equipment (Santec TSL-570, Thorlabs PM400, SMF-28): not rows; SMF-28 in `condition`.

## Fab / facility orgs

- Fab: "fabricated via a MPW foundry service ... based on a mature 180 nm CMOS process" (p.5 Sec. 3): no foundry or
  MPW provider named -> fab empty, process wording kept as printed. No org to add.
- Facility: none stated. Acknowledgements are grants only (p.8).

## Judgment calls

- (a) Peak IL 0.97 dB entered once at 1556 nm (Sec. 3 "at a center wavelength of 1556 nm", Fig. 4(c)); the abstract
  and conclusion say "-0.97 dB at 1550 nm". Conflict noted on the row and on center_wavelength_nm.
- (b) Shallow-etch depth not entered (90 nm vs 130 nm conflict above); only the 220 nm full etch entered.
- (c) Measured coupling efficiencies (printed per coupler, in dB) scoped `loopback_half`, method `loopback`, basis
  `measured`: the test structure is a GC pair joined by a waveguide (Fig. 3(a), Fig. 4(a)); halving not shown
  (lorenzen2026 / park2013 precedents).
- (d) Simulated Fig. 2(b) peak CE rows: wavelength of the peak not stated -> `band c_band`, `wavelength_inferred`
  true, note with the approximate peak position. Directionality rows (Fig. 2(c)): 1550 nm inferred from the 1550 nm
  design sweep.
- (e) "Extends the bandwidth to 97 nm" (p.4) read as the simulated 1-dB bandwidth (same sentence gives the uniform
  grating's 1-dB bandwidth of 91 nm; consistent with Fig. 2(b)).
- (f) The fabricated uniform coupler is treated as the same design as the PSO-optimized uniform grating of Sec. 2
  (simulated values and period 875 nm on that row); the paper does not say this in so many words.
- (g) Tooth-width variants as separate fabricated rows (sibling designs). The printed centre range 1541-1569 nm is
  split between them from the Fig. 5(b) curve positions (basis measured, assignment noted); their peak IL values are
  figure reads (+/- 0.1 dB). The Fig. 5(b) peaks differ by about 0.2 dB while the text prints "approximately 0.4 dB"
  (conclusion: "below 0.4 dB"); noted on the width_tolerance row.
- (h) width_tolerance_nm -20..+20 nm on the nominal row with the printed ~0.4 dB criterion (measured, three samples);
  wavelength_sensitivity_width_pm_per_nm 700 derived as (1569 - 1541) / 40 nm from the two endpoint samples (not a fit).
- (i) Optimal fiber angles 14 deg (1530 nm) and 6 deg (1570 nm) sit at the ends of the 6-14 deg sweep; entered as
  printed ("measured to be") with that caveat in notes. Angle reference from Fig. 1(c) (theta from the normal).
- (j) Single-etch SWG coupler as a `design` row: simulated only (Fig. 2), not on the fabricated chip (Fig. 3(a) shows
  only the uniform and DNSWG couplers).
- (k) Wafer geometry (Si 220 nm, BOX 3 um, design_target) and the 220 nm full etch repeated on all four fabricated
  rows; footprint 30 x 25 um only on the nominal DNSWG row (the sentence refers to the device of Fig. 3(a)).
- (l) Cladding left empty: not stated in the text (Fig. 1(c) draws an SiO2 layer).

## Registry gaps

- Spectral ripple period / Fabry-Perot fringe FSR of a coupler response (uniform coupler: FSR ~9 nm, effective cavity
  length ~83.4 um; p.6 Fig. 4(b)). Proposed: `ripple_period_nm` for fiber_chip_coupler, "period of the spectral ripple
  of the coupling spectrum from internal back-reflection; derived cavity length in condition". Low priority.
- Dual-etch grating fill factors (two duty cycles per period): `fill_factor` has one definition (tooth / period);
  a second key such as `fill_factor_shallow` would be needed for dual-etch gratings, once a paper defines both
  fractions unambiguously. Not needed for this paper (values not entered for ambiguity).
