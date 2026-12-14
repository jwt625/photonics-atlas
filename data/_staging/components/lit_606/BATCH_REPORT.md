# lit_606 batch report

Papers: lit:zhuang2009, lit:ballance2016, lit:huynh2013, lit:moser2014. verified_on 2026-12-13.
Totals: 9 components, 69 metric rows, 0 attribute rows (no modulator). Dry run of
`merge_component_staging.py data/_staging/components/lit_606 --dry-run`: 0 errors (+9 components, +69 metrics); the
5 warnings printed concern rows of other merged papers, none of this batch.
Page-1 titles of all four cached texts match their source rows; none is a correction or another paper.
zhuang2009 is printed in JLT vol. 28 no. 1 (2010-01-01), first published online 2009-09-15; moser2014 in JLT vol. 33
no. 4 (2015), published online 2014-10-27 (source-row years 2009 / 2014 match the online dates).

## zhuang2009 (JLT, ring-resonator beamformer Part II): 5 components / 26 metrics

- `cmp_lit_zhuang2009_obfn_8x1_orr_delays` (resonator.ring, sin): 8x1 binary-tree OBFN with 8 ORR delay elements and
  tunable MZI combiners, one row for the ring array (no delay-line class; roeloffzen2013 / burla2011 precedent).
  Group delay steps about 40 / 80 ps over a 1 GHz optical bandwidth (Fig. 10, measured), Input 8 maximum 0.56 ns
  (derived, ns -> ps), RF-to-RF delays 0.40 / 0.63 ns of branch 8 (Fig. 13, derived ns -> ps), ORR excess loss about
  7 dB at 0.56 ns (author_estimate), minimum chip insertion loss about 12 dB fiber_to_fiber (measured), FSR 13.8 GHz
  design and 14 GHz measurement span (both author_estimate), ring circumference 14 mm (derived 13 + 1 mm), whole-chip
  average heater power about 13 W (author_estimate, assumed phase distribution), chip footprint 66.0 x 12.8 mm.
- `cmp_lit_zhuang2009_osbf_mzi_ring` (wdm.interleaver, sin): MZI + one ring sideband filter. FSR 6.7 GHz and 25 dB
  stopband suppression (Fig. 11, measured), about 25 dB sideband suppression in the system test (Fig. 12), about 2 dB
  passband excess loss per_component (normalized to the no-filter path), design MZI path difference 28.9 mm and ring
  circumference 57.8 mm (derived, mm -> um).
- `cmp_lit_zhuang2009_box_waveguide` (waveguide_platform.straight, sin): loss about 0.6 dB/cm from ORR delay variation
  (derived, see judgment call 3), group index 1.55 at 1550 nm (author_estimate), minimum bend radius 700 um (design).
- `cmp_lit_zhuang2009_untapered_facet_pmf` (fiber_chip_coupler.edge, sin): about 5 dB per facet (author_estimate:
  estimated from simulations plus a straight-waveguide measurement), chip mode about 3 um (author_estimate).
- `cmp_lit_zhuang2009_cr_heater` (phase_shifter.thermo_optic, sin): 700 mW per 2 pi at 25 V (stored per 2 pi as
  printed, author_estimate), heater length 2.2 mm (design), switching time about 1 ms as rise_time_us (definition not
  stated, noted).
- Not entered: per-stage delay requirements 68 / 136 / 272 ps and 2.05 GHz design bandwidth (design requirements,
  p.3); phase error below pi/10 rad (p.10); combiner compensation range up to about 12 dB (p.9); filter passband /
  transition / stopband widths about 3 / 1 / 1.7 GHz (Fig. 11; the 3 GHz arrow sits near -5 dB); total excess loss
  14-21 dB of the modulated paths (sum of estimates); 6 dB RF gain per doubling in the four-input combining test
  (system level); minimum directional coupler length about 1 mm (geometry only); design ring power coupling 0.78 and
  ring FSR 3.35 GHz (design, in notes); future losses below 0.1 dB/cm and below 1 dB per facet (cited refs. [3], [5]).
  Carrier re-insertion MZI coupler, waveguide crossings and stray-light absorbers: no values, no rows.
- Fab / facility: fab `org_lionix` on all five rows (judgment call 1); process_name "TriPleX waveguide technology" as
  printed. No facility named. No missing orgs (LioniX B.V. maps to `org_lionix` by alias).

## ballance2016 (PRL, trapped-ion logic gates; authors' accepted manuscript v10.2 dated 2016-06-21): 0 components / 0 metrics

- Cached file is the authors' accepted manuscript ("Dated: 21 June 2016, v10.2") of the listed PRL paper; title
  matches the source row. Distilled as is.
- No integrated or chip-scale photonic component: the laser system, acousto-optic modulators, beam-delivery fibres
  and the room-temperature ion trap are bench-top or non-photonic parts (out of scope). Gate fidelities and error
  budgets are atomic-physics results with no component parameter.

## huynh2013 (JLT, SGDBR phase noise): 1 component / 6 metrics

- `cmp_lit_huynh2013_sgdbr_laser` (laser.tunable, platform empty): four-section SGDBR. Intrinsic linewidth 300 kHz and
  E-field 3-dB linewidth 5.5 MHz with the gain section only at 100 mA; about 300 kHz and 19.3 MHz with all sections
  biased; white FM-noise floor S0 = 3 x 10^5 / pi Hz^2/Hz (95,493, evaluated) for both bias cases. All linewidths
  `derived` (kHz / MHz -> Hz unit conversion); band c_band inferred (tunable over the C band, no measurement
  wavelength printed).
- Not entered: DFB laser results (6 MHz intrinsic linewidth, K1 = 1.5e11 Hz^2, f1 = 78.5 kHz, Figs. 3-4): the text
  states the DFB measurements "have been reported in [9]" (the authors' own earlier paper) and re-analyzes them
  here, so they are values reproduced from earlier work; the DFB maker is also not stated. SGDBR flicker K1 = 4.5e12
  Hz^2 (f1 = 47.1 MHz), random-walk K2 = 3.5e21 Hz^3 (f2 = 191.5 MHz), break frequency near 50 MHz, phase-error
  variance about 0.04 rad^2 at 0.8 ns: no registry parameter. Relaxation oscillation near 6 GHz and the 1-6 GHz white
  FM band: cited from refs. [11]-[13]. Section V 16-QAM results: system simulations.
- Fab / facility: none stated (laser maker not named; whether purchased not stated). No missing orgs.

## moser2014 (JLT, 980 nm VCSELs vs oxide aperture): 3 components / 37 metrics

- `cmp_lit_moser2014_vcsel_5um`, `_6um`, `_7um` (laser.vcsel, gaas): aperture (~5 / 6 / 7 um, author_estimate),
  L-I threshold at 25 and 85 C, threshold current density ~1.6 kA/cm2 (printed for all three, entered on each,
  author_estimate), maximum output power at 25 C and output power at 10 kA/cm2 / 85 C, differential resistance at
  25 C (series_resistance_ohm, method in notes), maximum f3dB at 85 C (23.0 GHz, all three) and at 25 C (7 um 25.6
  GHz printed; 5 / 6 um read off Fig. 2(a) as about 22.7 / 24.8 GHz, extracted_from_figure), f3dB at the bias of
  equal 25 / 85 C bandwidth (21.8 / 22.1 / 21.9 GHz at 2.6 / 6.5 / 8.5 mA), energy-to-data ratio at 10 kA/cm2 / 85 C
  (96 / 129 / 184 fJ/bit, M = 2.0) and at the maximum calculated bit rate (210 fJ/bit at 45 Gb/s for 5 um, 580 fJ/bit
  at 46.4 Gb/s for 7 um), all energy rows author_estimate. 5 um row also carries the f3dB^2-intercept thresholds
  0.35 / 0.41 mA (author_estimate, extrapolated below the lowest measured bias).
- Not entered: MCEF 14.8 / 10.5 / 7.8 (25 C) and 17.6 / 14.5 / 10.5 GHz/sqrt(mA) (85 C) (no registry parameter, the
  D-factor parameter excludes MCEF; values in component notes); f3dB change +13 / +47 / +89 % from 25 to 85 C (no
  parameter); EDR 129 / 343 / 425 fJ/bit at the zero-change bias (M-factor and temperature of that calculation not
  restated); Fig. 5 M-factor sweeps and the required M-factors 2.0 / 2.2 / 2.7 (projections); calculated bit rates
  39.6 / 38 / 35 Gb/s (kept in conditions; data_rate_gbps needs a demonstrated eye / BER); about 63 Gb/s expectation
  for M = 2.46 (projection); design emission ~980 nm and PL peak ~964 nm (design statements, no spectrum); the
  50 / 46 Gb/s error-free results are cited from the authors' ref. [6]; 85 C maximum output power "drops by one third"
  (no printed values; in notes).
- Fab / facility: fab `org_tu_berlin` (judgment call 8). IQE plc grew the epitaxial wafers (p.2, Acknowledgment):
  wafer supplier, named in notes only (`org_iqe` exists in the registry). No facility named. No missing orgs.

## Judgment calls for the auditor

1. zhuang2009 fab `org_lionix`: "For the realization of the beamformer chip the TriPleX waveguide technology of LioniX
   B.V. was used" (p.5-6) names the org with the process, plus "technical assistance during the device fabrication" by
   LioniX staff (p.11). zhuang2011 / roeloffzen2013 left fab empty because their sentences named no org; zhuang2016
   (process "proprietary to LioniX") set `org_lionix`. Recommend keep.
2. zhuang2009 facet row carries fab `org_lionix` for the chip facet; who glued the PM fiber arrays is not stated
   (noted). Alternative: empty fab on this row only.
3. zhuang2009 0.6 dB/cm as `derived` (loss extracted from the delay-dependent ORR loss assuming proportionality to
   effective length, zhuang2011 precedent for an extraction with a stated assumption); the conclusion calls it
   "measured". Alternative: `measured`.
4. zhuang2009 ORR excess loss about 7 dB as `author_estimate` (follows from 0.6 dB/cm x about 11 cm; "confirmed by
   measurements" without a measured number).
5. zhuang2009 two FSR rows on the OBFN (13.8 GHz design, 14 GHz stated measurement span), both `author_estimate`
   (roeloffzen2013 precedent for an FSR of unstated origin).
6. zhuang2009 RF-to-RF delays (0.40 / 0.63 ns) placed on the OBFN row although measured through the full setup
   (MZM, sideband filter, carrier re-insertion); the delay is set by the branch-8 ORRs.
7. huynh2013 DFB values not entered as reproduced from the authors' ref. [9] (p.4 "the results have been reported in
   [9]"); the FM-noise model fit of the DFB may be new in this paper, but the measurement is not.
8. moser2014 fab `org_tu_berlin` from the first-person processing sentence "We perform selective oxidation ... using a
   proprietary home-built oxidation system" (p.3) with all authors at TU Berlin (Bimberg also at King Abdulaziz
   University). Alternative: empty fab (heermeier2025 precedent left it empty, but there the authors were at two
   institutions).
9. moser2014 energy_pj_per_bit rows rest on an assumed M-factor (bit rate = M x f3dB, no transmission experiment);
   entered as `author_estimate`. Alternative: drop them as the line rate is not demonstrated.
10. moser2014 f3dB^2-intercept thresholds 0.35 / 0.41 mA assigned to the 5 um device from paragraph context (p.4-5).

## Registry gaps (skipped value, locator, proposed definition)

- `delay_bandwidth_ghz` (resonator / wdm): optical bandwidth over which a tunable delay line holds its set delay
  (ripple criterion in condition). zhuang2009 1 GHz (p.8 Sec. IV-A, Fig. 10).
- `rf_phase_error_rad` (resonator / wdm): peak deviation of the RF-to-RF phase from the ideal linear-delay response.
  zhuang2009 below pi/10 rad (p.10 Sec. V-B, Fig. 13).
- `stopband_width_ghz` / `passband_width_ghz` (wdm): filter band widths at a criterion stated in condition.
  zhuang2009 1.7 / 3 GHz, transition 1 GHz (p.8 Fig. 11).
- `fm_noise_corner_mhz` (laser): corner frequency where flicker or random-walk FM noise meets the white floor (type in
  condition). huynh2013 47.1 MHz, 191.5 MHz (p.5-6), DFB 78.5 kHz (not entered for the D259 reason anyway).
- `mcef_ghz_per_sqrt_ma` (laser): modulation current efficiency factor, slope of f3dB vs sqrt(I - Ith). moser2014
  14.8 / 10.5 / 7.8 (25 C) and 17.6 / 14.5 / 10.5 (85 C) GHz/sqrt(mA) (p.3 Sec. IV-A, Fig. 2(c)); also chang2008
  16.7 (earlier batch).
- `bandwidth_temperature_change_pct` (laser): relative change of f3dB between two temperatures at fixed bias (maximum
  in condition). moser2014 +13 / +47 / +89 % (p.5 Sec. IV-C, Fig. 4(a)).
