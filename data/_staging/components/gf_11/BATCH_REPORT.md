# gf_11 registry back-fill report (D851), 2026-11-29

Input: `rows.csv`, 100 skipped values from 40 lit sources (lorenzen2026 .. miller2011). Every value was re-checked in the
source text and, for figure or table values, in the page renders. Metric ids below drop the `cmp_lit_` prefix.

## Totals

- rows.csv: 100 rows; 98 entered, 1 folded into the notes of an entered row (6366), 1 skipped (997).
- `patch.yaml`: 112 add_metrics on 60 components; 43 `components` notes rewrites (sentences that said a now-entered value
  is not entered / has no parameter; 4 of them on marinins2022 rows with no new metric); 1 `metrics` notes rewrite
  (luo2015 fp_laser_3mm-m3). components.csv / component_metrics.csv hold the 64 touched existing rows unchanged with all
  their current metrics, plus 2 new components.
- New components (written directly to components.csv / component_metrics.csv, 8 metrics): 2.
- Extra values found during back-fill: 14 metrics (lu2017, lu2020, lu2021, luo2018 x4, ma2013, mason2025 x4, melus2025 x2).
- Validation on a scratchpad copy: patch 156 changes, re-run 0 changes; `merge_component_staging.py --replace --dry-run`:
  0 errors (two duplicate warnings on other sources, guo2024a / ni2025b, pre-existing).

## New components

| component_id | why |
|---|---|
| cmp_lit_ma2017_csbgw_gauss_apod | Gaussian-apodized 4 mm C-SBGW (dW0 60 nm): measured 31.2 ps / simulated 32 ps centre-wavelength group delay (rows 2755, 2756); m3-m7 geometry as on the uniform sibling |
| cmp_lit_luquegonzalez2019_swg_grin_ssc_dc_plus15 | +15 % duty-cycle GRIN lens of the grating-coupler feed experiment (p.6), back-reflection 8 % -> 10.97 dB (row 278); not part of the +/-10 % cutback set |

## Per paper

- lorenzen2026: mode areas 23 / 21 um2 (TE pump 1.61 um / signal ~1.85 um) and TM ~9 um2 on lma_tm_amp_10p7cm-m19..m21
  (3692-3694), basis author_estimate (origin of A_eff not stated); simulated TE 57 / TM 26 um2 on tunable_pdg-m5, m6
  (3695, 3696). PDG: 0 dB at the two tuned points (15 mW / 0.66 W, 1.5 mW / 0.86 W; m7, m8, row 4241), < 1 dB over
  8 uW-15 mW at > 0.8 W (m9, 4242), up to 8 dB (TM stronger, m10, 4243), < 0.1 dB after optimization within a ~6 dB range
  (m11, 4244). Correction: the p.7 < 1 dB and p.8 < 0.1 dB bounds refer to different signal ranges (not a conflict); the
  ~1.03 W / 10 uW point is extrapolated and not entered.
- lu1996: external slope efficiency > 90 % (16um_rt_design-m2, 1674), ~100 % and > 70 % (16um_linear-m10, m11; 1675, 1676,
  text vs Fig. 9 caption, both printed); Jth 540 A/cm2 (20um_biparabolic-m6, 6108), 350 A/cm2 (16um_subma-m4, 6109).
- lu2008: DQE <= 38 % (m13, 1686), OSNR <= 62 dB at 0.01 nm (m14, 4069), mode-beating linewidth < 20 kHz, resolution-limited
  (m15, 5124; measured with a delayed self-heterodyne setup and an RF analyzer, noted).
- lu2013: te_tm_splitter crosstalk 19.75 / 22.37 dB from 1.06 / 0.58 % (m5, m6; 1429, 1430); broadband splitter etch
  window -8..8 nm for > 70 % (m7, 2068).
- lu2017: hole diameter 90 nm from radius 45 nm (star_4x4-m13, 2940). Extra: same on star_4x4_140nm_design-m4.
- lu2018: AlN film AFM 0.9 nm RMS on dbr_532-m8 (5203), the reported class; the film is shared by every component (noted).
- lu2019 / lu2020a: SH output 280 nW external (ppln_ring_shg-m9, ref_plane fiber, 4119); 55.6 nW on-chip (lu2020a m5, 4146).
- lu2020: SH output 2.2 mW at 15 mW (m13, 4113). Extra: 1.9 mW at 8.8 mW (m14, p.2). The 1.15 / ~1.2 mW tuning-method
  examples (p.4) have no stated pump power: not entered.
- lu2021: signal / idler 1529.7 / 1568.4 nm (m15, m16; 710, 711); ~32 uW on-chip at ~320 uW from Fig. 2(a) (m17, 4145);
  tuning 180 nm (m19, 6367). Row 6366 (1450-1650 nm, p.3) folded into the m19 notes (D417; Fig. 3 measured points read
  about 1459-1628 nm, closer to the printed 180 nm). Extra: printed on-chip 10.5 uW at 93 uW (m18).
- lu2024: MQW confinement ~3.8 % (pcw_dfb-m25, 970), author_estimate (design value, computation not stated).
- lu2024a: back-reflection > 44 dB measured (m14, 214) and > 50 dB simulated (m15, 215).
- luke2013: 93 % confinement of the 910 x 1800 nm ring waveguide (sin_ring_r115-m12, 998). Skipped row 997 (71 %): the
  400 x 1800 nm waveguide of Fig. 1(a) is an illustrative comparison, not a device of the paper.
- luo2014: gaps 200 nm (mux_te2_lc6um-m4, 2576) and 280 nm (mux_gap280_lc11um-m3, 2577), design.
- luo2015: alpha_i 8.2 /cm and eta_i 37.6 % on fp_laser_series-m3, m4 (3129, 3150), author_estimate (R = 0.35 assumed);
  100 C pulsed on fp_laser_3mm-m6 (373.15 K, 3419); Jth 718 / 336 A/cm2 on 0p8mm-m5 / 3mm-m7 (6125, 6126). The infinite-
  length 180.8 A/cm2 stays out (extrapolation, D851 definition).
- luo2017: SH ~6.0 nW from Fig. 3(b) (ln_microdisk_shg-m2, 4144). Correction: the top point sits at ~1.3 mW pump, not ~1.4.
- luo2018: phase-matching tuning ~60 nm, 1559 -> ~1619 nm over 18.7-90 C (m12, 6365; upper end read off Fig. 4(b)). Extra:
  phase-matched pump 1559.06 nm measured (m13), simulated 1540 nm at 20 C / 1574 nm at 70 C (m14, m15), simulated SHG
  A_eff 1.46 um2 (m16).
- luquegonzalez2019: back-reflection 14 % -> 8.54 dB on swg_grin_ssc_nominal-m10 (277); 8 % -> 10.97 dB on the new
  dc_plus15 row (278); MFSC ~80 nm min_feature_nm (m11, 3619; the 50 nm lens-edge tip noted).
- ma2013: worst-case simulated reflection 28 dB on crossing_1310-m18 (199). Extra: crossing_1550-m19 ~33.5 dB read off
  Fig. 2(a) (simulated, D454).
- ma2017: dispersion -11 ps/nm on csbgw_uniform-m7 (1765). Correction: the slope is measured only; no simulated slope is
  printed. Group delays 31.2 / 32 ps on the new gauss_apod row (2755, 2756).
- ma2019: air-clad PSR crosstalk > 18 / > 19 / > 25 dB simulated and > 20 dB measured (swg_psr_air_ebl-m18..m21;
  1409-1412); period 200 nm, ff 0.6, gap 100 nm (m22-m24; 5798, 2190, 2668). SiO2 PSR: bi-level-taper PCE 99.8 %
  simulated (swg_psr_sio2_ime-m19, 4530), period 300 nm, ff 0.5, gap 180 nm (m20-m22; 5799, 2191, 2669).
- ma2023: hole diameter 90 nm on 3ch (m16) and 4ch (m17) crossings (row 2901 covers both, p.3 / p.5).
- ma2024: facet reflectivity AR < 1 %, HR > 97 % (rec_dml_array-m17, m18; 4950, 4951), author_estimate (how obtained not
  stated), O band inferred.
- maeda2024: TEM lateral misalignment ~0.15 um on inp_tfln_taper-m11 (4513).
- maesenovo2013: n_periods 122 / 53 (2d-m11, m12; 3874, 3876) and 94 / 51 (3d-m11, m12; 3875, 3877).
- mao2021: Lc 4.6 um, gap 100 nm, SWG period 156 nm (pbs_swg_slot-m21..m23; 1195, 2654, 5795).
- marchetti2017: simulated directionality 85 % ('denominator not stated', apodized_gc_260nm-m25, 1716); first-trench
  LE 60 nm (m26, 3592).
- margaria2025: radial alignment < 0.2 um, author_estimate (micropillar_fiber_pigtail-m6, 4498).
- marinins2022: placement x / y std 0.0847 / 0.0947 um (3 sigma / 3) and means 0.026 / 0.013 um, n 51 (dfb_flipchip-
  m12..m15; 4490-4493). Entered on the bonded laser die (the placed part) rather than on one of the three taper rows the
  51-LD statistic spans; the taper / GC notes now point there.
- martinez2016: NEP 2.1 / 3.8 / 7.2e-13 W/Hz^0.5 at M 10 / 20 / 40 (apd_t0_w1000-m10..m12; 3911-3913).
- mason2000: facet angle 7.125 deg (curved_output_guide-m6, 2098).
- mason2025: 100 nm minimum-feature optimizer rule on si_2ch_n300_fig2g-m14 (3620). Extra: the same p.6 rule on the other
  four fabricated EBL devices (si_2ch_n100_fig3a-m13, si_2ch_n300_fig3a-m13, sin_wdm2_n100-m18, sin_wdm2_n300-m24;
  bozzola2015 precedent). Simulated-only designs left without it.
- matsuo2012: hole diameter 220 nm (leap_laser_lci-m8, 2914), design_target (SEM-caption value, measurement not stated).
- matsuo2013: hole ~220 nm on leap_laser_a430-m7 (2910) only (the SEM device is not identified); 95 C CW on a440-m3
  (368.15 K, 3397); D-factor 42.4 (dynamic-m4, 1534); 14.0 fJ/b -> 0.014 pJ/bit at 1.6 V / 109 uA / 12.5 Gb/s (m5, 1970).
- mcnab2003: W1 hole diameter 329.3 nm from r = 0.37a, a = 445 nm, SEM (w1_phc_membrane-m6, 2972); 3-dB tolerance
  +/-1 um per axis (fs_ssc-m13 X, m14 Y; row 6226).
- melus2025: horizontal 3-dB half-widths 1.375 / 1.415 um TE / TM (m20, m21; 6232, 6233). Extra: vertical 1.585 / 1.61 um
  (m22, m23; Fig. 8(b) caption, asymmetric curve noted).
- meng2023: unit IL < 0.002 dB/um -> < 20 dB/cm (gsse_pram_4bit-m6, 4671); reference subtraction not stated (noted).
- michaels2018: 65 nm minimum-feature rule (pvgc_65nm-m10, 3611).
- mikkelsen2018: PD-lambda < 1.5 nm direct, < 1.6 nm Mueller (mzilf_demux_4ch_sd-m17, m18; 4226, 4227).
- miller2011: fiber offset mean 3.1 um and std 1.3 um, n 35 (self_aligned_fiber_tes_package-m3, m4; 4503).

## Values corrected vs the earlier reports

- luo2017 pump of the ~6 nW point: ~1.3 mW (report ~1.4 mW).
- ma2017 -11 ps/nm: measured only (report "measured and simulated").
- lorenzen2026 PDG p.7 / p.8 "conflict": different signal-power ranges, both entered as printed.
- lu2021 tuning: one row (180 nm printed), the 1450-1650 nm endpoints in notes.

## For the coordinator

- Judgment calls to confirm: marinins2022 placement on the laser row; mason2025 rule copied to four sibling devices;
  matsuo2013 hole diameter on the a = 430 nm row only; lu2018 film roughness on one row; lorenzen2026 first-design mode
  areas as author_estimate.
- No missing orgs; no fab / facility / platform / process fields changed.
