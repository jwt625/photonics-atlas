# gf_03 registry back-fill (D851), 2026-11-29

Batch: `data/_staging/components/gf_03/`, 102 skipped-value rows (rows.csv) from 40 papers (chang2018c to cheung2015).
Every value was re-read at its locator in `references/<paper_id>/text.md` (page renders for figure values: chen2010 Figs. 2-4,
chen2021 Fig. 1(a), chen2021c Table 2, chen2025b Fig. 1(b) and Table II, cheng2022 Figs. 4-6, cheng2023b Fig. 8 / Table 1,
cheung2014 Fig. 2(b)).

Totals:

- rows.csv: 96 rows entered, 6 skipped.
- `patch.yaml`: 111 `add_metrics` on 62 existing components (14 of them extra values found during the back-fill).
- New components (rows written directly into `components.csv` / `component_metrics.csv`, 14 metric rows): 5.
  - `cmp_lit_chen2010_uniform_gc_f01`, `_f03`, `_f04`
  - `cmp_lit_chen2016c_si_lpin_gepd_14um`
  - `cmp_lit_cheung2015_iii_v_si_taper`
- Validation on a scratch copy:
  - `patch_component_staging.py`: 111 changes, re-run 0 changes.
  - `merge_component_staging.py --replace --dry-run`: 67 components / 748 metrics, 0 errors.
  - The 2 warnings (guo2024a, ni2025b) are not from this batch.
- Bases follow the brief: a unit conversion (MHz to kHz, fraction to %, C to K, um to nm, ps2/m to ps2/km, % to dB) makes the
  value `derived`, with the printed value and formula in notes. The notes also say when the converted number was simulated.

## Per paper

### chang2018c

- Skipped rows 1886 and 1887: effective indices 2.6 / 2.28 (p.3). These are the TE0 / TE1 modes in the stem waveguide of the
  adiabatic dual-mode converter design (`mode_converter.converter`). `effective_index` is not allowed for `mode_converter`.
  The values do not belong to the splitter.

### chang2020

- `metalens-m6` focal_length_um 90 (design_target, p.4; gap set to 90 um in the test, p.5). Row 2261.

### chang2020a

- `comb_1thz-m3` comb span > 250 nm at 300 uW. Row 932.
- `comb_450ghz-m5` comb span > 200 nm at 250 uW. Row 933.
- `ring_r100_gvd-m4` d2_khz 10800: printed D2/2pi 10.8 MHz (fit of own data), x1000, derived. Row 1513.

### chang2026a

- `nh_tops_mzi-m17` excess_prop_loss_db_per_cm ~1.95, measured, metal-induced. Row 4678.
- `nh_tops_mzi-m18` ~0.3, simulated final design (p.6). Row 4679.
- Skipped rows 4680 (~0.4, Au) and 4681 (~0.9, Cu). Both are points of the electrode-material comparison (Fig. 2(d)), made
  before the electrode was narrowed to 250 nm. The Cu design is not fabricated. The paper does not fix their geometry, so
  neither value belongs to the fabricated device. A design row is possible if the coordinator wants these values.

### chauhan2021

- `ring_674-m15` mode_area_um2 3.0 (simulated, 674 nm). Row 3707.
- `ring_698-m10` mode_area_um2 3.3 (simulated, 698 nm). Row 3708.
- Correction: p.20 prints the unit as "um"; p.22 uses um2 for the same quantity.
- `sbs_laser_674-m7` optical_slope_efficiency_pct 45, S1 vs on-chip pump (p.6, Fig. 4(a)). Row 5562.

### chauhan2022

- `ring_r8p9mm_674-m13` q_absorption ~3.4e8 at 674 nm. Row 4788.
- Basis `author_estimate`: the value rests on a COMSOL-simulated thermal impedance, as the absorption-loss row m6 does.

### chaw2025

- current_aperture_diameter_um rows 136-140 on the five aperture rows (6.8 / 4.5 / 2.9 / 2.5 / 1.8 um):
  - `vcsel_6p8um-m8`, `vcsel_4p5um-m8`, `vcsel_2p9um-m9`, `vcsel_2p5um-m6`, `vcsel_1p8um-m14`.
- Basis measured: the IR process-monitor method is described on p.2.

### che2024

- `er_sin_waveguide-m2` confinement_factor_pct ~50 (simulated, Fig. 1(c); C band inferred). Row 962.
- Fig. 1(c) is this paper's own figure; it is not marked as reproduced from ref. [12].

### cheben2006

- `swg_d_50um-m15/m16/m17` misalignment_excess_loss_db 0.07 / 0.47 / 0.24. Rows 3651-3653.
  - Misalignments: +/-1 um and +/-2 um transverse, +/-2 deg angular.
  - Simulated, scope per_facet (lit_335 convention), 1550 nm inferred from the structure-D design point.

### chee2012

- `hpw_pbs_design-m6` gap_nm 200 (spacing d, p.4). Row 2645.
- The fabricated 340 nm SOI device does not print its spacing, so nothing was entered on `hpw_pbs`.

### chen2002

- `bh_dfb-m21/m22` reflectivity_pct ~2 (front AR) and ~90 (rear HR). Rows 4959 and 4960.
- Printed as fractions ~0.02 / 0.90 (the text layer shows "-" for "~"); x100, derived. 1310 nm inferred.

### chen2006a

- `ddc_12ring-m7` group_delay_ripple_ps < 5, over the 20 GHz clear channel (p.1). Row 2790.
- `ddc_12ring-m8` < 4 (conclusion, p.3). Row 2791.
- Extra: `m9` dispersion_ps_per_nm -3000..+2000, the adjustable setting range (p.1, p.3).

### chen2010

- `apodized_gc_340nm-m17` directionality_pct ~90 (simulated with the substrate interface, p.2). Row 1718.
- `apodized_gc_340nm-m18` ~82 (Fig. 2(a) simulated curves at 200 nm etch, read). Row 1719.
- Both carry the Fig. 2(a) study grating (f = 0.5, period 610 nm) in condition. The denominator is the total out-coupled power
  (definition on p.1).
- Emission rates from the printed field decay alpha:
  - `uniform_gc_f02-m3` 6428 dB/cm. Row 1937.
  - New rows `uniform_gc_f01` (1129 dB/cm, row 1936), `uniform_gc_f03` (16503, row 1938) and `uniform_gc_f04` (26926,
    row 1939).
  - The paper prints P = P0 exp(-2 alpha z) (p.2), so dB/cm = 86859 x alpha (derived).
- The three new test-grating rows also carry fill_factor 1 - f (derived, D253). Fab is empty (passive sentence).

### chen2014a

- `si_ln_ring_r15-m14` effective_index 2.66 (BPM, TE, 1550 nm). Row 1885.
- `si_ln_ring_r15-m15` confinement_factor_pct 11, power fraction in the LiNbO3. Row 1003.

### chen2015

- `ubg_p444_wc60-m8` center_wavelength_nm 1549.3. Row 733.
- `cbg_wc60_4mm-m8` ~1548. Row 734.
- `cbg_wc60_4mm-m9` dispersion_ps_per_nm -11, measured (OVA, Fig. 12). Row 1762.
- `cbg_wc60_4mm-m10` -11, simulated (TMM design, p.8 Fig. 4). Row 1762.

### chen2015a

- `pbs_bent_dc-m10` coupling_length_um 5.39. Row 1204.
- `pbs_bent_dc-m11` gap_nm 205. Row 2671.
- `pr_cut_corner-m10` polarization_conversion_efficiency_pct ~85. Row 4531.
  - Basis derived: the authors computed it from the measured -8 dB residual TM.
- `pr_cut_corner-m11` taper_length_um 10. Row 5951.

### chen2016

- `qd_ba_laser-m8` max_operating_temperature_k >= 348.15 (CW 75 C, setup-limited). Row 3402.
- `qd_ba_laser-m9` 393.15 (pulsed 120 C; not stated as the limit, no qualifier). Row 3403.
- `qd_ba_laser-m10` threshold_current_density 62.5 A/cm2, total over the five layers, CW, 18 C. Row 6104.

### chen2016a

- `si_lpin_gepd_ge160-m39/m40` data_rate_gbps 56 at 1550 and 1310 nm, -1 V, NRZ, PPG-limited. Row 1582.
- One row per operating point. The 50 Gb/s eyes are not entered as separate rows.

### chen2016c

- `si_lpin_gepd_20um-m9..m12` data_rate_gbps 80 and 100 at -1 V and -2 V (Figs. 8-9). Rows 1587 and 1588.
- New row `cmp_lit_chen2016c_si_lpin_gepd_14um`:
  - Metrics: data_rate_gbps 80 / 100 at -1 / -2 V (Figs. 5-6, new data in this paper) and absorber_length_um 14.
  - Same design as lit:chen2016a. The Fig. 3 bandwidth is reproduced from that paper and is not entered (D259 / D408).
  - Fab org_imec, as the 20 um row.

### chen2018

- `star_10x10_design-m5` crossing_angle_deg 18 (minimum angle at the -30 dB criterion). Row 1362.
- Extra: `star_3x3_arbitrary-m4` 40 deg, the smallest included angle (40 / 80 / 60 deg).
- The equal-angle fabricated 3x3-6x6 angles are not printed, so nothing was entered for them.

### chen2019

- rf_output_power_dbm at the 1-dB compression point (Table 2). Rows 5145-5150.
  - d10 at 25 GHz: `-m15/m16/m17` -0.7 / 2.8 / 4.4 dBm.
  - d20 at 15 GHz: `-m12/m13/m14` 2.6 / 7.4 / 9.1 dBm.
  - Bias -2 / -3 / -4 V, 1.55 um source.
- Extra: `utc_pd_d10-m18` data_rate_gbps 30 at 2004 nm, -3 V (Fig. 11).

### chen2020b

- `2dgc_au_mirror-m13/m14` hole_diameter_nm 197.6 / 450: printed semi-axes RS 98.8 / RL 225 nm doubled, derived. Rows 2943
  and 2944.
- Extra: the same two values on `2dgc_no_mirror-m2/m3`, which has the same grating.

### chen2021

- `adiabatic_prs-m13` gap_nm 1000 (Step II top gap). Row 2640.
- `adiabatic_prs-m14` taper_length_um 4000 (Step I, Fig. 1(a) label, extracted_from_figure). Row 5938.
- `adiabatic_prs-m15` taper_length_um 3000 (Step II slow taper). Row 5939.
- `adiabatic_prs-m16` polarization_conversion_efficiency_pct 97.6 (TM0 to TE0, FDTD of a shortened device). Row 4522.
- Skipped row 4521 (99.6 %): this is the TE0-input "conversion efficiency" (TE0 stays TE0). It is not a polarization
  conversion under the definition.

### chen2021c

- `te10_dc_mux-m6` gap_nm 100 (Table 2, page render). Row 2615.

### chen2022c

- `switch_2x2-m25` switching_energy_pj 380000 (380 nJ amorphization pulse). Row 5891.
- `switch_2x2-m26` 6830000 (6.83 uJ crystallization pulse). Row 5892.
- Derived from the printed pulse energies; how the paper obtained the pulse energy is not stated.

### chen2023

- `ecl-m21` reflectivity_pct 0.01 (AR coupling facet). Row 4936.
- `ecl-m22` 10 (output facet). Row 4937.
- Basis specification: these are properties of the purchased gain chip (Thorlabs SAF1126C, as the row's m16).

### chen2023c

- `ring_ps_10um-m9` delta_neff ~0.018 (simulated, 1310 nm; same row as the simulated L_pi). Row 1644.

### chen2024

- `opa_64ch_half_lambda-m17` power_consumption_w ~4, worst case for the 190 phase shifters, author_estimate. Row 4560.

### chen2024c

- `chained_grating_antenna-m4` directionality_pct ~91 at 1560 nm (best). Row 1735.
- `chained_grating_antenna-m5` >= 82 over 1510-1630 nm (printed minimum). Row 1736.
- Method: P1 / (P1 + P2) from left and right input on the test structure.

### chen2025a

- `ppln_opa-m12` gvd_ps2_per_km ~280: printed beta2 ~0.28 ps2/m, simulated, x1000, derived. Row 2802.
- `ppln_opa-m13` osnr_db > 28 (20-200 GHz bandwidth settings). Row 4061.
- Extra: `m14` ~36 dB at the 20 GHz setting.

### chen2025b

- On `asbg_adf_wg195_lg300_ld2p5`:
  - `m19` sidewall_corrugation_depth_nm 50, design (we per sidewall, antisymmetric; Fig. 1(b)). Row 1142.
  - `m20` ~49, fabricated. Row 1143.
  - `m21` fill_factor 0.65, the duty cycle as printed. Row 2220.
  - These go on this row only, following the existing pattern that puts the design / fabricated w1 / w2 on it alone.
- `asbg_adf_fano_wg220_lg300_ld0-m8` fano_slope_rate_db_per_nm 34. Row 5585.
  - p.2 prints dB/nm; the Table II header prints "SR (dB)"; the paper does not define SR.

### cheng2022

- `crow_mzi_fano-m17` tuning_efficiency_pm_per_ma ~2.3. Row 1488.
  - Printed as about 0.23 pm per 0.1 mA near 6.5 mA; x10, derived.
- Skipped row 5572 (SR ~8.1e4 dB/nm). The paper obtains SR "by linear fitting in the linear region" of the OVNA edge, which is
  a local slope. The definition is peak-to-dip contrast over separation and excludes local slopes. For scale, the printed
  57 dB ER over the ~5.75 pm peak-to-dip spacing would give about 1e4 dB/nm. Question 2 below.

### cheng2023

- `camn_polarizer-m8` period_nm 354..433: printed 0.354 / 0.433 um, the fabricated chirp. Row 4318.
- `camn_polarizer-m9` n_periods 12. Row 3849.
- Extra: the same two values on `camn_pbs-m10/m11`. The PBS "includes the same CAMN" (p.12).
- Extra: the design CAMN chirp 289..408 nm (p.4) on `camn_polarizer_design-m5` and `camn_pbs_design-m4`.

### cheng2023a

- `masabg_pbs-m13/m14` extinction_bw_nm ~280 (ER > 20 dB) and ~240 (ER > 30 dB), simulated. Rows 1286 and 1287.
- Extra: measured ~240 / ~190 (`m15/m16`, p.6).
- `masabg_pbs-m17/m18` n_periods 30 (N) and 21 (Nt). Rows 3858 and 3859.
- `masabg_pbs-m19/m20` period_nm 400 (Lambda) and 200 (Lambda1). Rows 4324 and 4325.
- `te0_te1_mode_demux-m15/m16` gap_nm 1200 (Wg1) and 160 (Wg2), from um, derived. Rows 2605 and 2606.
- Extra: `m17` Wg3 1200.

### cheng2023b

- `subfreezing_vcsel_850-m39` photon_lifetime_ns 0.0055 at 25 C. Row 4416.
- `subfreezing_vcsel_850-m40` 0.0041 at -50 C. Row 4416.
- Correction: row 4416 recorded the two values as one "5.5 -> 4.1" range; they are entered as two operating points
  (gamma vs fR^2 fit, p.10). The -25 C value is not printed.

### cheng2024

- `ppln_shg_1cm-m9` center_wavelength_nm 774.33 at 293 K. Row 698.
- `ppln_shg_1cm-m10` 763.13 at 7 K. Row 699.
- Both are SH peaks.

### cherchi2013

- effective_bend_radius_um on the five fabricated bends, design_target. Rows 1842-1846.
  - U-bends: 1.27 / 5.4 / 28.8 um.
  - L-bends: 16.8 / 39 um.
- Extra: `euler_adiabatic_reff75-m5` 75 um (design).

### cheung2010

- `hml_1ghz-m17` rf_beat_snr_db 50 (CNR, RBW 10 MHz, Fig. 4). Row 5088.
- `hml_1ghz-m18` 55 (conclusion; RBW and operating point not stated). Row 5089.

### cheung2014

- `awgr_512x512-m22` effective_index 2.816148, simulated. Row 1907.
  - It is the arrayed-arm mode of Fig. 2(b), read from the page render.
  - 1550 nm is inferred from the Table II design center.

### cheung2015

- New row `cmp_lit_cheung2015_iii_v_si_taper` (`waveguide_platform.transition`, platform other, fab as the SOA rows).
  - back_reflection_db 67.7: printed 1.7E-5 % (3D-FDTD), -10 log10, derived. Row 286.
  - taper_length_um 100 and tip_width_nm 200 (design).
- The 7 deg facet reflection < 0.3 % is already on `si_facet_3um_lensed-m4`.

## Coordinator notes

1. The copied component rows keep their notes unchanged. Several notes still say that values entered here have "no registry
   parameter" or were "not entered":
   - chen2016 laser
   - chen2010 apodized GC
   - cheng2023a PBS and mode demux
   - chen2022c switch_2x2
   - chen2024c antenna
   - cheung2014 AWGR
   A notes refresh could follow in a fix batch.
2. cheng2022 SR (row 5572) was skipped as a local-slope definition. If a ruling accepts "SR as reported" regardless of method,
   enter 8.1e4 dB/nm with the method in notes.
3. chen2025b fill_factor 0.65: the paper does not say whether its duty cycle eta counts the tooth or the recess; it is entered
   as printed.
4. Registry gaps seen while in the papers. These are not entered.
   - effective_index on `mode_converter`: chang2018c stem indices.
   - hole_diameter_nm on `polarization`: cheng2023 CAMN nanohole d 215 nm (p.9).
5. Simulated values that needed a unit conversion are `derived` per the brief, with "(simulated)" in notes:
   - chen2010 directionality
   - chen2025a GVD
   - cheung2015 back reflection
