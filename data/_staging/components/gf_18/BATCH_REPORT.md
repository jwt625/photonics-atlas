# gf_18 registry back-fill report (D851), 2026-11-29

Input: `rows.csv`, 113 skipped values from 40 lit sources (wei2023 .. xu2021b). Every value was re-checked in the source
text and, for figure or table values, in the page renders. Metric ids below drop the `cmp_lit_<paper>_` prefix.

## Totals

- rows.csv: 113 rows; 109 entered, 4 skipped (rows 21, 22, 2971, 5196; reasons below).
- `patch.yaml`: 127 add_metrics on 59 copied components (components.csv / component_metrics.csv hold those 59 rows
  unchanged with all their current metrics) and 49 `components:` notes rewrites (only the sentences that called a
  now-entered value not entered / no parameter / a registry gap; org / fab / facility sentences unchanged).
- New components (written directly to components.csv / component_metrics.csv): 4, with 8 metrics (4 performance,
  4 geometry that define the new rows).
- Extra values found during back-fill (same paper, same D851 parameters): 14 metrics.
- Validation on a scratchpad copy: patch 176 changes (127 metrics + 49 notes), re-run 0 changes;
  `merge_component_staging.py --replace --dry-run`: 0 errors (two pre-existing duplicate warnings on guo2024a / ni2025b).

## New components

| component_id | why |
|---|---|
| cmp_lit_xiang2018_scissor_ttd_8ring_k0p56 | kappa 0.56 sibling design, measured max delay 3.4 ns (Fig. 12 inset; row 2764) |
| cmp_lit_xiang2018_scissor_ttd_8ring_k0p91 | kappa 0.91 sibling design, measured ~520 ps flat-top delay (Fig. 12 inset; row 2765) |
| cmp_lit_xiang2021a_sin_waveguide | SiN 90 nm x 2.8 um waveguide of the E-DBR chips: effective index ~1.46 and A_eff 5.3 um2 (rows 1889, 3703); no waveguide row existed |
| cmp_lit_xie2026a_fp_companion_1000um | companion 1000 um FP laser from the same wafer, Hakki-Paoli internal loss 2.9 /cm (row 3112); measured on a different device than the DFB array |

## Per paper (entered)

- wei2023: max_operating_temperature_k 358.15 K derived (qd_laser_si_wg_fib-m9; row 3405); max_operating_temperature_k 368.15 K derived (qd_laser_reference-m6; row 3406)
- weng2021: comb_span_nm ~40 nm extracted_from_figure (si3n4_soliton_comb-m5; row 926); d2_khz 15 kHz measured (si3n4_ring-m3; row 1507)
- wessling2022: focal_length_um 6 um simulated (lens1_d11-m5; row 2274); focal_length_um 4 um simulated (lens1_d11-m6; row 2271); focal_length_um 4.5 um measured (lens1_d11-m7; row 2268); focal_length_um 14 um simulated (lens1_d11-m8; row 2276); focal_length_um 3 um simulated (lens2_d7-m5; row 2275); focal_length_um 2 um simulated (lens2_d7-m6; row 2272); focal_length_um 2.0 um measured (lens2_d7-m7; row 2269); focal_length_um 7 um simulated (lens2_d7-m8; row 2277); focal_length_um 2 um simulated (lens3_d5p5-m5; extra); focal_length_um 1 um simulated (lens3_d5p5-m6; row 2273); focal_length_um 1.5 um measured (lens3_d5p5-m7; row 2270); focal_length_um 5 um simulated (lens3_d5p5-m8; row 2278); surface_roughness_rms_nm ~1.4 nm measured (lens1_d11-m9; row 5195)
- west2019: refractive_index 1.65 1 measured (film_slab-m2; row 4993); refractive_index 1.72 1 measured (film_slab-m3; row 4993); surface_roughness_rms_nm 0.34 nm measured (film_slab-m4; row 5240); sidewall_roughness_rms_nm 1.4 nm measured (wg_w400-m9; row 5239); sidewall_roughness_rms_nm 1.4 nm measured (wg_w500-m11; row 5239); sidewall_roughness_rms_nm 1.4 nm measured (wg_w600-m13; row 5239); sidewall_roughness_rms_nm 1.4 nm measured (ring_r90-m15; row 5239)
- wijk2020: bw_0p5db_nm 45 nm measured (primary_flattop_1x3-m27; row 508)
- winkler2024: rf_linewidth_hz 40000 Hz derived (visible_ml_hybrid_laser-m10; row 5103); rf_linewidth_hz 11000 Hz derived (visible_ml_hybrid_laser-m11; row 5104); rf_beat_snr_db 60 dB measured (visible_ml_hybrid_laser-m12; extra)
- wu2015: refractive_index ~2.1 1 measured (channel_wg-m7; row 4998)
- wu2017: gap_nm 257.5 nm design_target (cascaded_bent_dc_pbs-m11; row 2659); gap_nm 320 nm design_target (cascaded_bent_dc_pbs-m12; row 2660); coupling_length_um 6 um design_target (cascaded_bent_dc_pbs-m13; row 1197); min_bend_radius_um 4 um design_target (cascaded_bent_dc_pbs-m14; extra); extinction_bw_nm ~135 nm measured (cascaded_bent_dc_pbs-m15; row 1274); extinction_bw_nm ~95 nm measured (cascaded_bent_dc_pbs-m16; row 1275); extinction_bw_nm ~70 nm measured (cascaded_bent_dc_pbs-m17; row 1276); extinction_bw_nm 145 nm simulated (cascaded_bent_dc_pbs-m18; row 1279); extinction_bw_nm 110 nm simulated (cascaded_bent_dc_pbs-m19; row 1280); extinction_bw_nm ~70 nm simulated (cascaded_bent_dc_pbs-m20; extra)
- wu2018b: optical_slope_efficiency_pct 0.28 % measured (ln_microdisk_raman-m3; row 5564); optical_slope_efficiency_pct 0.22 % measured (ln_microdisk_raman-m4; row 5565)
- wu2020a: back_reflection_db > 13 dB simulated (swg_mmi_crossing-m21; row 216)
- wu2021: period_nm 361.8 nm design_target (tm_pass_cmc_bragg_polarizer-m17; row 4329); fill_factor 0.5 1 derived (tm_pass_cmc_bragg_polarizer-m18; row 2194); taper_length_um 5 um design_target (tm_pass_cmc_bragg_polarizer-m19; row 5952); n_periods 55 count design_target (tm_pass_cmc_bragg_polarizer-m20; extra); extinction_bw_nm ~61 nm simulated (tm_pass_cmc_bragg_polarizer-m21; extra)
- wu2022a: period_nm ~350 nm design_target (tm_pass_coupled_nanowire_polarizer-m17; row 4330); subwavelength_period_nm 200 nm design_target (tm_pass_coupled_nanowire_polarizer-m18; row 5802); fill_factor 0.5 1 design_target (tm_pass_coupled_nanowire_polarizer-m19; row 2195); fill_factor 0.5 1 design_target (tm_pass_coupled_nanowire_polarizer-m20; extra); n_periods 17 count design_target (tm_pass_coupled_nanowire_polarizer-m21; extra); n_periods 20 count design_target (tm_pass_coupled_nanowire_polarizer-m22; extra); extinction_bw_nm >= 300 nm measured (tm_pass_coupled_nanowire_polarizer-m23; extra)
- wu2023: q_absorption 8000000000 1 derived (wedge_6p5mm-m12; row 4780)
- wu2025b: current_aperture_diameter_um 5.0 um design_target (vcsel_5um_half_lambda-m22; row 145); photon_lifetime_ns 0.00089 ns derived (vcsel_5um_half_lambda-m23; row 4415)
- xia2024: output_power_mw 0.0113 mW derived (wopo_pulley_gap650-m3; row 4130); output_power_mw 0.308 mW derived (wopo_pulley_gap600-m2; row 4131)
- xiang2018: group_delay_ps 1800 ps measured (scissor_ttd_8ring_k0p715-m12; row 2762); group_delay_ps 1200 ps derived (scissor_ttd_8ring_k0p715-m13; row 2763); group_delay_ps 3400 ps derived (scissor_ttd_8ring_k0p56-m1; (new row)); group_delay_ps ~520 ps measured (scissor_ttd_8ring_k0p91-m1; (new row))
- xiang2019: center_wavelength_nm ~1546 nm extracted_from_figure (sin_spiral_dbr-m7; row 735)
- xiang2021: surface_roughness_rms_nm 0.27 nm measured (ring_100ghz_final-m5; row 5229)
- xiang2021a: threshold_current_density_a_per_cm2 580 A/cm2 measured (edbr_2p5mm_k075-m7; row 6081); threshold_current_density_a_per_cm2 680 A/cm2 measured (edbr_2p5mm_k025-m7; row 6082); threshold_current_density_a_per_cm2 700 A/cm2 measured (edbr_1p5mm_k0875-m8; row 6083); effective_index ~1.46 1 author_estimate (sin_waveguide-m1; (new row)); mode_area_um2 5.3 um2 author_estimate (sin_waveguide-m2; (new row)); width_nm 2800 nm derived (sin_waveguide-m3; (new row)); core_thickness_nm 90 nm design_target (sin_waveguide-m4; (new row))
- xiang2022: absorbed_fraction_pct ~93.3 % simulated (lateral_rt_ge_si_apd-m21; row 20)
- xiang2022a: confinement_factor_pct ~4.6 % simulated (dfb_8um_800um-m25; row 984); confinement_factor_pct ~3.8 % simulated (dfb_8um_800um-m26; row 985)
- xiao2008: comb_span_nm ~40 nm measured (ofcg_10ghz-m9; row 939); roundtrip_loss_db 0.208 dB derived (fp_cavity-m3; row 5307)
- xiao2022: hole_diameter_nm 270 nm derived (phc_w1_r135-m5; row 2969); hole_diameter_nm 280 nm derived (phc_w1_r140-m5; row 2969); hole_diameter_nm 244 nm derived (phc_w1_r135-m6; row 2970)
- xie2020: hole_diameter_nm 130 nm design_target (3mode_splitter-m18; row 2929)
- xie2022: min_bend_radius_um 50 um design_target (tm_filter_bend-m4; row 3548)
- xie2023: effective_index 2.7 1 simulated (awg_32x100g-m25; row 1898)
- xie2024a: min_feature_rule_nm 150 nm design_target (inverse_gc-m18; row 3603); min_feature_nm 157 nm design_target (inverse_gc-m19; extra)
- xie2026a: tuning_efficiency_pm_per_ma ~3.8 pm/mA measured (dfb_array_8ch-m48; row 1467); internal_loss_per_cm ~3.0 1/cm simulated (dfb_array_8ch-m49; row 3113); internal_loss_per_cm ~2.9 1/cm measured (fp_companion_1000um-m1; (new row)); length_um 1000 um design_target (fp_companion_1000um-m2; (new row))
- xin2024: tuning_range_nm 12.1 nm measured (shg737_wafer_b-m7; row 6353)
- xiong2011: nonlinear_gamma_per_w_m 14 1/W/m author_estimate (as2s3_rib_7p1cm-m10; row 3945); mode_area_um2 0.86 um2 author_estimate (as2s3_rib_7p1cm-m11; extra)
- xiong2014: gap_nm 200 nm design_target (psr_he110_design-m15; row 2666); min_bend_radius_um 50 um design_target (psr_he110_design-m16; row 3554); gap_nm 200 nm design_target (psr_he150_design-m12; row 2666); min_bend_radius_um 50 um design_target (psr_he150_design-m13; row 3554); gap_nm 200 nm design_target (psr_he70_design-m12; row 2666); min_bend_radius_um 50 um design_target (psr_he70_design-m13; row 3554)
- xu2008: back_reflection_db ~18 dB simulated (mmi_crossing_wm1p0_design-m5; row 229); back_reflection_db ~45 dB simulated (mmi_crossing_wm1p1_lm4p4_design-m8; row 230); back_reflection_db ~30 dB simulated (mmi_crossing_wm1p2_design-m5; row 231); back_reflection_db ~30 dB simulated (mmi_crossing_wm1p3_design-m5; extra)
- xu2013: bulk_sensitivity_nm_per_riu ~410 nm/RIU measured (slotted_nanobeam_cavity-m17; row 461); bulk_sensitivity_nm_per_riu 437 nm/RIU simulated (slotted_nanobeam_cavity-m18; row 462); bulk_sensitivity_nm_per_riu ~413 nm/RIU simulated (slotted_nanobeam_cavity-m19; row 463); mode_volume_lambda_n3 0.217 (lambda/n)^3 simulated (slotted_nanobeam_cavity-m20; row 3789)
- xu2016: gap_nm 300 nm design_target (dpbwa_16ch_mux-m10; row 2588)
- xu2017a: bw_0p5db_nm ~13 nm measured (cwdm_demux_bent_dc-m42; row 510); bw_0p5db_nm ~15 nm simulated (cwdm_demux_bent_dc-m43; row 511); wavelength_sensitivity_width_pm_per_nm < 500 pm/nm derived (cwdm_demux_bent_dc-m44; row 769); effective_index ~2.43 1 simulated (cwdm_demux_bent_dc-m45; row 1905)
- xu2017d: directionality_pct ~85 % simulated (apodized_sin_on_soi_gc-m10; row 1732)
- xu2019: extinction_bw_nm > 200 nm measured (swg_hetero_pbs-m18; row 1270); extinction_bw_nm ~215 nm simulated (swg_hetero_pbs-m19; row 1271); fill_factor 0.74 1 design_target (swg_hetero_pbs-m20; row 2187); fill_factor 0.70 1 design_target (swg_hetero_pbs-m21; row 2188); n_periods 10 count design_target (swg_hetero_pbs-m22; row 3850); n_periods 29 count design_target (swg_hetero_pbs-m23; row 3851); n_periods 5 count design_target (swg_hetero_pbs-m24; row 3852); subwavelength_period_nm 250 nm design_target (swg_hetero_pbs-m25; row 5794)
- xu2019a: extinction_bw_nm >= 130 nm extracted_from_figure (pc_mmi_pbs-m21; row 1281); extinction_bw_nm ~127 nm extracted_from_figure (pc_mmi_pbs-m22; row 1282); extinction_bw_nm 77 nm measured (pc_mmi_pbs-m23; row 1283); extinction_bw_nm ~32 nm extracted_from_figure (pc_mmi_pbs-m24; row 1284); extinction_bw_nm ~18 nm extracted_from_figure (pc_mmi_pbs-m25; row 1285); min_feature_nm ~150 nm design_target (pc_mmi_pbs-m26; row 3616); n_periods 11 count design_target (pc_mmi_pbs-m27; row 3856); n_periods 10 count design_target (pc_mmi_pbs-m28; row 3857); period_nm 390 nm design_target (pc_mmi_pbs-m29; row 4323); taper_length_um 10 um design_target (pc_mmi_pbs-m30; row 5948)
- xu2019c: surface_roughness_rms_nm 0.636 nm measured (gesn_mqw_pd_d20-m8; row 5202); surface_roughness_rms_nm 0.636 nm measured (gesn_mqw_pd_d40-m8; row 5202)
- xu2021b: absorption_loss_db_per_cm > 35 dB/cm measured (sin_reo_soi_wg_w1p08-m4; row 48); absorption_loss_db_per_cm ~2.84 dB/cm author_estimate (sin_reo_soi_wg_w1p08-m5; row 49); confinement_factor_pct ~18 % simulated (sin_reo_soi_wg_w1p08-m6; row 1016)

## Skipped rows

- 21, 22 (xiang2022): simulated absorption 97.7 % (TE) and 89.8 % (TM0) are at L_Ge = 8.6 um, a sweep point of another Ge
  length; the fabricated APD row has L_Ge = 5 um (its 93.3 % is entered, row 20). No row for the 8.6 um sweep point.
- 2971 (xiao2022): chiplet II radii 150 / 155 nm have no component row (fiber-to-fiber spectra without labels, no
  performance value); geometry alone does not make a row (rule 9).
- 5196 (wessling2022): the 0.4 nm r.m.s. mesa-underside roughness (p.3; Fig. B.3 '3 x 1.7 um2') was measured on a
  separate flipped flat membrane device, not on any of the three lens rows.

## Corrections vs the earlier reports

- xiang2019 (row 735): the Fig. 2(d) inset reflection peak sits near 1546 nm (axis 1530-1560 nm), not 1551 nm; entered
  ~1546 nm extracted_from_figure, the text's 'near 1550 nm' in notes.
- xu2019c (row 5202): only 0.636 nm (10 x 10 um2) is printed (text p.7, Fig. 4(b) label); the '3.5 nm (1 x 1 um2)' of
  the report is not in the text or the figure (the figure's z-scale reads 2.5 nm).
- west2019 (row 4993): 1.65-1.72 is a dispersion (1.65 at 633 nm, 1.72 at 260 nm), entered as two rows per wavelength.
- xiao2022 (row 2969): the 135-170 nm design range is the array; each row gets its own design diameter (270 / 280 nm).
- xu2008 (rows 229-231): Table 1 has four designs; the Wm 1.3 um back-reflection ~ -30 dB is added (extra).
- wessling2022 (rows 2274-2275): Table 1 also prints the GO value for lens 3 (2 um), added (extra).
- xie2026a (row 3112): the 2.9 /cm Hakki-Paoli value is on the companion FP laser (new row), not on the DFB array; the
  calculated 3.0 /cm design value (row 3113) is on the array row (simulated).
- xu2017a (row 769): '< +/-5 nm for < 10 nm width error' entered as < 500 pm/nm (5 / 10 x 1000, derived, bound).
- xiang2018 (rows 2764, 2765): kappa 0.56 / 0.91 values went to new sibling rows, not to the kappa 0.715 row.

## Judgment calls

- west2019: the Fig. 2(c) sidewall roughness (1.4 nm, example waveguide of unstated width) entered on the three width
  rows and the ring, as the same-figure sidewall angle already is.
- xiong2014: Dgap 200 nm and RS 50 um are shared simulation settings (p.3) and go on all three He design rows.
- xu2019c: the wafer-level epi roughness goes on the d20 and d40 device rows (both carry the stack geometry), not on the
  diameter-series row.
- xiang2021a, xiong2011: effective index / mode area / gamma with no stated method: author_estimate; wavelength inferred
  from the operating wavelength (noted).
- wu2023: Q_abs 8e9 'as high as' -> statistic best, basis derived (the paper's conversion of its measured absorption).

## Not entered (found while checking, no change)

- xiang2021a: 'the lasers can lase at up to 75 C stage temperature' (p.4) does not say which of the Fig. 2 lasers; left
  in notes (D159).
- xin2024: cladding trimming > 100 nm (p.4) was shown on a separate wafer; not a tuning range of the Wafer B row.
- wu2015: AFM roughness 0.13 nm with no statistic printed (surface_roughness_rms_nm needs rms).
- wu2023: AFM sigma 2 nm (lower surface) / < 0.5 nm (upper, wedge) carry refs. 1, 22 (p.3; rule 3).
- wu2020a: the 100 nm SWG taper tip is not the device's smallest feature (80 % duty on a 222 nm pitch leaves ~44 nm gaps).

## For the coordinator

- wu2023 m5 / m6 ('absorption-only loss' from photothermal spectroscopy) are keyed prop_loss_db_per_cm; D851
  absorption_loss_db_per_cm now fits them (re-key not done here, out of scope).
- il_er_bw_nm candidates seen but outside this batch's parameter set: wu2022a simulated ~362 nm (ER > 21 dB, IL < 1 dB,
  p.7) and ~449 nm (ER > 19 dB, IL < 3 dB, Table 1); xu2019a simulated 154 nm (ER > 20 dB, IL < 3 dB, p.7);
  wu2017 measured EL < 1 / < 0.5 dB widths are loss-only (no parameter).
