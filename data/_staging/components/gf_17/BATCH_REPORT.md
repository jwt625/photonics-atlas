# gf_17 registry back-fill report (D851), 2026-11-29

Input: `rows.csv`, 120 skipped values from 40 `lit` sources (tsarev2011 ... watanabe2019). Every value was re-checked in
the source text and, for figure or table values, in the page renders. Metric ids below drop the `cmp_lit_` prefix.

## Totals

- rows.csv: 120 rows; 116 entered, 4 not entered (2665, 5682, 2750, 2785; reasons below).
- `patch.yaml`: 206 add_metrics on existing components (incl. 26 extra values found during back-fill), 67 notes
  rewrites (`components:`; only the sentences that said an entered value was not entered / had no parameter; org, fab
  and facility sentences unchanged, checked by script). components.csv / component_metrics.csv hold the 124 touched
  components unchanged with all 843 of their current metrics, plus the 5 new components below and their 20 metrics.
- Validation on a scratchpad copy: patch 273 changes, re-run 0 changes; `merge_component_staging.py --replace
  --dry-run`: +129 components, +1069 metrics, 0 errors (two duplicate warnings on guo2024a / ni2025b, not in this batch).

## New components (rule 9)

| component_id | why |
|---|---|
| cmp_lit_vogelbacher2019_b90_reff36_p0p2 / _b90_reff39_p0 / _b90_reff45_p1 | Reff meeting the 0.1 dB per-bend target (rows 1852-1854, p.7-8 Fig. 5(b)); design rows, m1 bend_loss_db_per_90 = the target (simulated, TM, 850 nm), m2 effective_bend_radius_um |
| cmp_lit_vogelbacher2019_b90_reff43_p0p2 / _b90_reff57_p1 | Reff meeting the 0.026 dB target (= 70 um circular bend loss; rows 1855-1856); same layout |

Judgment call: the lit_185 audit (Q5) and D632 left these target points out while Reff had no parameter; the D851
definition now asks for "any loss target in condition", so they are added. Drop the five components if D632 stands.

## Not entered

- 2665 (wang2014b Gout 1 um): separation of the output ports after the S-bend, not the coupled-section gap of gap_nm.
- 5682 (wang2016a imbalance +/-0.7 dB): D454 ruled the printed value a split deviation around -3 dB (D401), not a
  port ratio.
- 2750 / 2785 (wang2026j maximal group delay 1304 ps, GDR +/-14.70 ps): values of the 31-CMWG cascade (DTDC row,
  switch_fabric.other); group_delay_span_ps / group_delay_ripple_ps are reflector (/ wdm) only, and the single 4 mm
  CMWG row would misattribute them. Proposed: allow both on switch_fabric (the simulated 31-CMWG GDR +/-14.88 /
  +/-16.18 ps, p.5, would follow).

## Corrections vs the earlier reports

- 6101 (wang2026f): rows.csv had 1960 kA/cm2; printed 1.96 kA/cm2, entered 1960 A/cm2.
- 2595 (wang2026j): the 1.5 um gap holds for wg1 and wg3; one row.
- 3606 (watanabe2019): p.4 text layer shows "-40 nm" (extraction artefact); p.5 prints 40 nm. No page renders cached.
- 223 (tsarev2011) entered as the 16-crossing total; 2069 / 2070 as value..value_max windows.

## Per paper: tsarev2011 ... vocht2024

- tsarev2011: back_reflection_db about 50 dB, through pass (si_polymer_vertical_crossing-m12, row 222); 53 dB for 16
  cross wires, cross pass, entered as the 16-wire total (m13, row 223); tip-width tolerance -6..6 nm for loss < 0.2 dB
  (m14, row 2069) and -20..20 nm for loss < 0.4 dB (m15, row 2070), simulated, Fig. 4(b), entered as value..value_max.
- tsuchizawa2005: sidewall_roughness_rms_nm 1..2 nm, FIB-TEM (wire_400x200-m5, row 5254). The paper does not say which
  wire was imaged: entered once on the 2.8 dB/cm row; the wire_300x300 notes point there (notes-only touch).
- tzu2019 (rf_output_power_dbm, p.4-8, Table I): single_pd-m9 2.5 (5136), -m10 -4.7 (5137); pd_array_2-m9 9 (5138),
  -m10 -0.4 (5144); pd_array_4-m9 13 (5139), -m10 8 (5140); pd_array_8-m8 14.3, maximum measured, not saturated (5141);
  pd_array_4_metal_line-m5 10 (5142); balanced_pd-m6 -7 (5143). Extra: single_pd_inductor-m5 -5 dBm at the 3-dB
  bandwidth (p.4, found during back-fill).
- ura2017: effective_index 1.769, TE0, calculated (crigic_center-m8, row 1869); emission_rate_db_per_cm 145.9 (m9, row
  1948) from alpha = 1.68 /mm: alpha sits in the amplitude coupled-mode equations (Eq. 3, A-4), so a field decay,
  converted x86.859 (derived).
- vaerenbergh2021: min_feature_nm 65 (vgc_ai_doe1-m6, row 3595) and 63 (vgc_ai_doe2-m6, row 3596). Extras: the 65 nm
  minimum feature imposed on the inverse designs as min_feature_rule_nm on vgc_dor-m13 and vgc_id_doe-m7 (p.3).
- vagionas2021: signal_enhancement_db on edwa_5p9cm-m7..m10 15 / 13.16 / 9.27 / 5.7 dB (rows 5508-5511; mean of 4
  channels at -3 / 2 / 7 / 12 dBm input) and -m11 11.8 dB at 4.3 dBm (row 5512); 1550 nm from the printed '1550 nm
  wavelength region' (p.5).
- veiga2026: sidewall_roughness_rms_nm = printed 3-sigma LER / 3 (derived): 0.72 nm on sin1_nom700-m8 (Table IV
  H2-cure row, row 5234), 0.78 nm on sin1_nocure_w0p63-m8 (row 5235). Extra: sin2_nom700-m7 0.70 nm (p.4, LER 2.1 nm
  for both SiN waveguides).
- vines2019: nep_w_per_rthz, derived from Eq. 1 with the paper's own SPDE and DCR, 1310 nm inferred:
  planar_spad_100um-m33 1.9e-16 at 78 K (3906), -m34 3e-16 at 100 K (3907), -m35 7e-16 at 125 K (3908);
  ingaas_inp_spad_reference-m5 7e-17 at 125 K (3909).
- virot2017 (row 991, confinement_factor_pct, simulated): 54.5 % on sigesi_pd_w0p3_l10-m13, 86 % on
  sigesi_pd_w1p0_l10-m14. Extras: P++ / N++ doped-region fractions 31.8 % (w0p3_l10-m14) and 8 % (w1p0_l10-m15).
- vissers2021: rf_linewidth_hz 31 Hz, Lorentzian fit of the SSB phase noise (mll_b_3cm-m9, row 5114).
- vocht2024: focal_length_um 9280, measured, mm -> um (derived) (dfwt_metalens-m11, row 2291). Extra: simulated 9560
  um on dfwt_metalens_design-m3.

## Per paper: wang2014c ... wang2023a

- wang2014c: Table 1 slopes as wavelength_sensitivity_width_pm_per_nm, nm/nm x1000 (derived): swg_gc_te-m16 670
  (748), -m17 2060 (749); swg_gc_tm-m16 350 (751), -m17 240 (752). Extras: simulated slopes te-m18 730, te-m19 2100,
  tm-m18 390, tm-m19 310 (basis simulated). Grating-period slopes not entered (a period is not a lateral width).
  directionality_pct about 69 % (2D FDTD, denominator not stated, 1550 nm design wavelength inferred) on te-m20 (1722);
  the same sentence covers the TM coupler: tm-m20 extra.
- wang2014d: effective_index, simulated, Fig. 2(e-g) labels: d28um-m12 1.53 (1882), -m13 1.63 (1883), -m14 1.42 (1884);
  wavelengths from the matching Fig. 2(b-d) panels.
- wang2015: absorbed_fraction_pct > 95 %, simulated (assumed 1000 cm-1 absorption, 150 um, 2.35 um) on t2qw_pd-m15 (23).
- wang2016a: n_periods 47 on swg_dc_50_50-m7 (3867). Extra: n_periods 47 on swg_dc_50_50_design-m8 (Fig. 5 caption).
  Not entered: row 5682 (imbalance_db +/-0.7 dB): D454 already ruled this printed value a split deviation around -3 dB
  (D401), not a port ratio.
- wang2017a: mode_area_um2 0.52 on tfln_wg_typical-m4 (3699), author_estimate (origin not stated), band unspecified;
  output_power_mw 1.38e-9 on mpm_w630-m9 (4139) and 3.34e-10 on pgln_w670-m12 (4140), pW -> mW, author_estimate like
  the efficiency rows they come from.
- wang2018: output_power_mw about 117 mW, statistic best, measured, on ppln_shg_w1440-m8 (4120); band unspecified as m3.
  Its notes never said the value was not entered: no rewrite.
- wang2018d: dfb_array-m9 sidewall_corrugation_depth_nm 100 design (1102); dfb_fig6-m6 tuning_efficiency_pm_per_ma 30,
  derived (1481); dfb_1mm-m7 threshold_current_density_a_per_cm2 550 measured (6107). Extra: dfb_array-m10
  reflectivity_pct about 1 % (FDTD, AR output coupler with taper); the about 10 % no-taper alternative not entered.
- wang2019a: comb_span_nm on kerr_comb-m4 TE about 700 (942; window 1400-2100 nm in condition) and -m5 TM about 300 (943).
- wang2021: comb_span_nm 400, derived from the 1300-1700 nm window, on sic_microdisk_kerr_comb-m5 (916).
- wang2022c: gap_nm 100 on counter_tapered_adc_four_mode_mdm_link-m44 (2611), one row for all three ADCs. Extra:
  conventional_adc_te1-m6 gap 100 nm.
- wang2023: signal_enhancement_db, statistic best, ASE-corrected, -45 dBm signal, on edwa_spiral_4p6cm-m11 21.22 dB at
  1533 nm (5506) and -m12 13.22 dB at 1550 nm (5507).
- wang2023a (qd_lcdfb): -m25 tuning_efficiency_pm_per_ma 8.7 at 85 C (1480); -m26 reflectivity_pct HR 93 % (4947) and
  -m27 AR < 0.1 % (4948), design_target, O band inferred; -m28 threshold_current_density_a_per_cm2 1243 measured (6105;
  Table 1 this-work row, equal to 39.14 mA over the 2.1 x 1500 um2 ridge).

## Per paper: vogelbacher2019 ... wang2014b

- vogelbacher2019: effective_bend_radius_um design_target on all 17 bend rows: 40 um on the six b45 / b90 reff40 design
  rows (row 1849; p.6 Sec. 3.2), 50 um on the nine fabricated euler90_reff50 rows (1850; p.10 Sec. 4.1), 70 um on
  b90_reff70_p0 / _p0p2 (1851; p.8 and Fig. 5(a); the p0p2 row notes the p.6 'larger than approximately 70 um' wording).
  Rows 1852-1856 (Reff meeting a loss target, p.7-8): new design components b90_reff36_p0p2, b90_reff39_p0,
  b90_reff45_p1 (0.1 dB target) and b90_reff43_p0p2, b90_reff57_p1 (0.026 dB target = 70 um circular bend loss), each
  m1 bend_loss_db_per_90 = the target (simulated, TM, 850 nm), m2 effective_bend_radius_um (simulated), m3 / m4 700 x 160
  nm. Judgment call: the lit_185 audit Q5 / D632 left these points out while Reff had no parameter (rows would carry only
  the target loss); the D851 definition now asks for "any loss target in condition", so they are added; drop the five
  components if the coordinator keeps D632. Notes of the nine fabricated rows: the Reff "not stored" sentence rewritten.
- vos2007: racetrack_sensor-m8 bulk_sensitivity_nm_per_riu 70 measured (464; p.4 Sec. 4, Fig. 2). Notes rewritten.
- wang1998: ba_w50_l1000-m4 threshold_current_density_a_per_cm2 900 (6121), -m5 differential_quantum_efficiency_pct 28
  (1684; printed "maximum external quantum efficiency", facet count not stated; read as external DQE per the D851 def).
  Notes rewritten.
- wang2008: qd_soa_2p4mm-m11 facet_angle_deg 6 design_target (2096; p.1 Sec. 2, Fig. 1). Notes: facet angle moved out of
  the "Not entered" list.
- wang2012: sidewall_corrugation_depth_nm (1114) one row per device: 40 / 60 on ridge, 40 / 60 / 80 on slab, 10 / 40
  strip (design, per side, symmetric). center_wavelength_nm about 1515 nm measured on the four Fig. 6 ridge devices
  (725; die -2, 25 C); Table 1 means 1501.69 (strip_c40, 726), 1508.82 (ridge_c60, 727), 1508.42 (slab_c80, 728).
  Extras: Table 1 std 17.28 / 5.65 / 5.69 nm (statistic std) and design Bragg wavelength about 1526 nm on all seven
  rows (author_estimate, computation not stated; p.5 / p.6). Notes: the Bragg-wavelength and corrugation "no parameter"
  sentences rewritten on all seven rows (strip_c10 says only the design value is entered).
- wang2013: sidewall_corrugation_depth_nm on all 30 grating rows (1126; Table 1 10-40 nm; phase-shifted rows use the
  largest Table 1 width, p.10). effective_index 1.85 / 1.80 (1877; calculated at 1550 nm, simulated) on slot_wg1 and the
  14 uniform-grating rows (there is no WG2 waveguide row). center_wavelength_nm about 1550 nm measured on ubg_wg1_out10
  (738; Fig. 7 device). No component notes said these were not entered (values sat in core_material / labels). For the
  coordinator: metric note of ubg_wg1_out10-m2 still says "no reflector centre-wavelength parameter" (metric notes are
  outside this part's `components:` scope).
- wang2014: grating_polarizer_te / _tm fill_factor 0.5 (2185), period_nm 630 / 1000 (4316 / 4317; printed 0.63 / 1.0
  um), taper_length_um 300 (5936; both polarizers, p.6). Notes rewritten (grating width and incidence angle still not
  entered).
- wang2014b: rib_dc_psr_design coupling_length_um 9 (1201), gap_nm 150 (2664); cascaded_psr_design coupling_length_um
  11 / 7 (1202 / 1203), gap_nm 150 (found, Fig. 5 caption). Skipped 2665 (Gout 1 um): the separation at the output
  ports after the S-bend, not the coupled-section gap the gap_nm definition covers. Notes rewritten on both rows.

No values corrected vs the earlier reports.

## Per paper: wang2023c ... watanabe2019

- wang2023c: measured focal distance 149.7 um (metasurface_on_ld-m8, row 2263); design F 37.5 um on the 50 um design
  lens (metalens_design_50um-m6, row 2264). Medium of the 149.7 um distance not stated (condition).
- wang2024c: calculated effective index 1.75158 at 1550 nm (awg_8ch-m21, row 1902), basis simulated, method not stated.
- wang2025: proton-implant injection apertures 60 um (pcsel_a376_phi60-m5, row 129) and 40 um (pcsel_a381_phi40-m5,
  row 130), design; Jth 1.77 kA/cm2 -> 1770 A/cm2 at 10 C CW (pcsel_a386-m20, row 6096, derived), 221.23 A/cm2 per QD
  layer in condition; area basis not printed (139 mA / 1.77 kA/cm2 matches the 100 um circular mesa, noted).
- wang2025d: 8 deg angle-polished facet (trident_grating_ec-m20, row 2099), design_target.
- wang2026c: SFG ~678 nm, about -35 dBm on chip -> 3.16e-4 mW (sic_ring_opo_r120_w5-m5, row 4118), author_estimate
  (on-chip value rests on an unprinted fiber coupling loss; gf_12 precedent for estimate + unit conversion); OPO signal
  tuning 1205-1378 nm -> 173 nm (m6, row 6358, derived hi - lo). Idler range and tuning slopes stay unentered.
- wang2026e: transfer-printing lateral misalignment < 500 nm -> 0.5 um, qualifier lt, statistic single (eband_tl-m16,
  row 4509, derived).
- wang2026f: Jth 589 A/cm2 RT (qd_fp_15x3000-m10, row 6097), 1960 A/cm2 at 50 C (m11, row 6101), alpha_i ~6.7 /cm
  (m12, row 3120), eta_i 60 % (m13, row 3140), max operating temperature 50 C -> 323.15 K (m14, row 3400, derived);
  Jth 993 / 760 / 664 A/cm2 on qd_fp_15x1000-m4 / 15x1500-m4 / 15x2000-m4 (rows 6098-6100). alpha_i / eta_i come from
  the cavity-length fit over the 1-3 mm devices and are entered on the 3 mm row whose notes held them. Correction: row
  6101 had value 1960 with unit kA/cm2; the printed value is 1.96 kA/cm2 = 1960 A/cm2.
- wang2026j: corrugation depth 250 nm (cmwg_4mm-m8, row 1124; Fig. 1(b) shows teeth on both sidewalls, asymmetric);
  dispersion 1.60 ps/nm measured mean per CMWG (m9, row 1757) and 1.74 simulated (m10, row 1759); group delay 42.06 ps
  per CMWG as group_delay_span_ps mean (m11, row 2751); simulated GDR +/-0.48 -> 0.96 ps (m12, row 2786) and +/-1.02
  -> 2.04 ps with random errors (m13, row 2787), derived peak-to-peak; DTDC dispersion tuning 0-49.72 measured
  (dtdc_5stage-m4, row 1758) and 0-53.94 simulated (m5, row 1760); mode (de)multiplexer gaps 1500 nm (wg1 = wg3, one
  row; mode_demux-m3, row 2595) and 250 nm (wg2; m4, row 2596). Simulated rows use the design centre 'around 1550 nm'
  with wavelength_inferred (band edges not printed).
  Not entered: row 2750 (maximal group delay 1304 ps) and row 2785 (GDR +/-14.70 ps), both for the 31-CMWG cascade =
  the DTDC row (switch_fabric.other); group_delay_span_ps / group_delay_ripple_ps are reflector (/ wdm) only, and
  putting a 31-grating cascade value on the single 4 mm CMWG row would misattribute it. Proposed: allow both on
  switch_fabric (the simulated 31-CMWG GDR +/-14.88 / +/-16.18 ps, p.5, would follow).
- watanabe2019: minimum trench width 40 nm imposed in the optimization (2dgc_vertical-m22, row 3606),
  min_feature_rule_nm, design_target; the p.4 text layer shows a leading minus (artefact), p.5 prints 40 nm. Notes
  only mention the 40 nm (no not-entered sentence), so no notes rewrite.

Notes rewrites (13): wang2023c metalens_design_50um, metasurface_on_ld; wang2024c awg_8ch; wang2025 pcsel_a386;
wang2026c sic_ring_opo_r120_w5; wang2026e eband_tl; wang2026f qd_fp_15x1000 / 15x1500 / 15x2000 / 15x3000; wang2026j
cmwg_4mm, dtdc_5stage, mode_demux. Org / fab / facility sentences unchanged.

## For the coordinator (outside rows.csv, not entered)

- wang2013 ubg_wg1_out10-m2 metric notes still say "no reflector centre-wavelength parameter" (metric notes outside
  this batch's `components:` scope); center_wavelength_nm is now m8 on that row.
- D851-parameter values seen on the same papers, left out (outside the rows or doubtful): wang2014d sidewall roughness
  < 5 nm (p.4, measured on "similarly etched samples", D159 sample identity); wang2023 simulated Er-layer overlap
  30.2 / 30.9 % (p.2, confinement_factor_pct now allows amplifier); wang2018d 13 deg tilted facet (p.4,
  facet_angle_deg); wang2022c +/-10 / +/-20 nm width / gap variation (p.6, width_tolerance_nm).
- Still registry gaps: vissers2021 -10 dB RF linewidth 940 kHz (laser A) and -10 dB comb bandwidth 8.3 nm (bw_10db_nm
  not on laser); vissers2021 butt-coupler facet angle 15.2 deg (facet_angle_deg not on chip_chip_coupler); tsarev2011
  tip width d = 160 nm (tip_width_nm not on crossing).
- Basis calls: wang2026c SFG about -35 dBm on chip -> 3.16e-4 mW author_estimate (rests on an unprinted fiber coupling
  loss; gf_12 precedent); vines2019 NEP derived from Eq. 1; wang2017a SH powers author_estimate.
