# Back-fill batch gf_02 (D851), 2026-11-29

Registry back-fill of the values listed in `rows.csv` (80 rows, 33 papers, all `lit:`), each checked at its locator in
`references/<paper_id>/text.md` and, for figure values, on the page render or the vector drawing of the PDF.

Totals: 79 of 80 rows entered, 1 skipped. 112 new metric rows: 107 `add_metrics` in `patch.yaml` on 68 existing
components, plus 5 metric rows on 3 new components (in `components.csv` / `component_metrics.csv` directly). 15 of the
patch rows are extra values of the same D851 parameters found on the same pages (marked `found during back-fill`).
Validation on a scratch copy: patch 107 changes, re-run 0 changes; `merge_component_staging.py --replace --dry-run`:
+71 components, +675 metrics, 0 errors (2 duplicate warnings on guo2024a / ni2025b rows that are not in this batch).

`components.csv` / `component_metrics.csv` hold the 68 touched existing components (copied unchanged) with all their
current metric rows, plus the 3 new components and their 5 metric rows.

## Per paper

Metric ids are `cmp_lit_<paper>_<label>-mN`; only `<label>-mN` is listed.

| paper | entered (row) | notes / corrections |
|---|---|---|
| bayoumi2025 | mzi_bent_dc-m6 extinction_bw_nm 100 ge (1328); mzi_straight_dc-m6 36.7 (1329) | bent: printed 'at least 100 nm', qualifier ge, window 1490-1590 nm from the Fig. 3 axes as in m1; straight: window position not printed, band unspecified |
| beals2026 | spiral_16ghz-m7 gvd -40 (2809); spiral_20ghz-m7 -32.8 (2810) | printed fit labels Ext. Fig. 1(c) / (f) (p.9), TE00, measured (D702); the p.11 beta2 = -40 is a simulation input, not entered |
| beckerwerth2021 | apd_inalas-m15 rf_output_power -6 dBm (5134); apd_inp-m9 -12 dBm (5135); apd_inp-m10 -25.8 dBm (extra) | -12 dBm = top of the 30 dB dynamic range at 5 GHz (audit correction of the report confirmed; Fig. 8 26 V curve ends near -11 dBm); -25.8 dBm entered separately as the 22 V curve maximum |
| beeck2020 | sin_asi_taper_tip120-m11 back_reflection 50 (279), -m12 41 (280); asi_iiiv_taper-m6 47 (281), -m8 21 (282); extras asi_iiiv_taper-m7 60, -m9 36 | all 3D FDTD (simulated), printed negative dB stored as magnitudes; extras are the fundamental-TE parts of the 47 / 21 dB totals |
| belt2017 | ta2o5_spiral_10m-m12 confinement 15 % (1017), -m13 neff 1.474 (1896), -m14 sidewall Rq 3.0 nm (5256), -m15 top Rq 0.21 nm (5257) | Gamma 0.15 -> 15 % derived; Ra values not entered (D785); scan area not printed; values on the 10 m spiral row only (common cross-section noted) |
| benedikovic2015 | swg_apod_mirror_gc-m15 hole_diameter 104-194 nm (2903); extra swg_uniform_10deg_gc-m7 171 nm | rectangular SWG holes, size along the SWG pitch; 27 deg design G not restated (not entered) |
| benedikovic2016 | uniform_lin-m16 directionality 78 % (1725); contin_lin-m16 75 % approx (1727) | 1300 nm inferred (design wavelength); 75 % is for CD 100 / 120 / 150 nm, entered on the continuously apodized nominal row |
| bernabe2012 | gc_gc_flipchip-m5 placement_error < 0.1 um mean, n 10 (4486); -m7 tol_3db_lateral 5 um (6222); extra -m6 placement_error < 2 um author_estimate | 0.1 um is from Vernier test assemblies with a glass top chip (same bump process), noted; the 2 um bound rests on the estimated optimum offset |
| bi2011 | ceyig_racetrack_isolator-m8 0.0182 nm TM (3958), -m9 0.0035 nm TE (3959), -m10 0.0184-0.0217 nm over 1470-1550 nm (3960); extra -m11 0.0159 nm (simulated 15.9 pm); new component biyig_racetrack-m1 0.0148 nm (3961) | pm -> nm derived; 3960 entered as one range row (end-point wavelengths not printed individually) |
| bimberg2009 | qd_soa_pdoped_2mm-m9, qd_soa_pdoped_4mm-m8, qd_soa_undoped_3mm-m8 facet_angle 8 deg (2097) | stated once for all SOAs of the paper (p.1 Sec. 2), entered on each SOA row |
| blascosolvas2024 | rib_wg-m9 confinement 90.5 % (1011) | abstract and Table II (0.905); calculation method not printed, basis simulated |
| boerma2026 | sagnac_sgdbr_sil-m12 chirp_nonlinearity 2.61 % (830); mmi_dfb_sil-m5 0.12 % (831), -m6 0.23 % (832) | Fig. 10 / Fig. 11 plots appear swapped relative to their captions (noted); conclusion prints a 6.85 GHz chirp range vs 6.29 GHz in Sec. V.B (noted) |
| bogaerts2007a | gc_2d-m10 hole_diameter 390 nm (2902) | design |
| boller2019 | dual_gain_laser-m10 length_um 700 (5407) | condition says it is each gain section, not the laser |
| bonneville2024 | edwa_12p9cm-m10 confinement 79 % (3733); -m11 signal_enhancement ~63 dB (5501) | 79 % is the design cross-section common to all spirals; SE at launched -25.2 dBm, ASE subtracted |
| boust2020 | comb_a-m6 comb_span 113 nm at -30 dB (917); dfb_laser-m14 tuning_efficiency 5 pm/mA (1471) | sign of the 5 pm/mA not printed |
| bozzola2015 | gc_220_apod_constrained-m7, gc_220_chirp_constrained-m8, gc_340_apod_constrained-m5 min_feature_rule 100 nm (3600) | applies to every DUV-constrained design |
| brun2014 | xjunction_x1/x2/x3_7p4-m3 crossing_angle 70 / 80 / 90 deg (1358-1360); extras xjunction_x1_4p5-m3, x2_4p5-m2, x3_4p5-m2 90 deg | Table 3 |
| brunetta2026 | c_shg_wg_w1p25-m7 center_wavelength 1558.3 nm at 20 C (705); extra -m8 1561.6 nm at 83 C | resolved from the Fig. 8(a) vector drawing (axis calibrated on the 1545 / 1575 ticks): maxima 1558.26 / 1561.63 nm. Correction: the earlier report's 1558.8 nm is 0.5 nm high; audit 1558.3 nm confirmed |
| bucio2017 | ammi_oband_stoich-m15, ammi_oband_nrich-m14, ammi_cband_stoich-m15, ammi_cband_nrich-m14 ~100 pm/nm (768) | Fig. 7 shows stoichiometric and N-rich devices only; Si-rich rows not given the value |
| bucio2019 | sirich_wg_w700-m5 gamma 12.5 1/W/m (3946) | Re gamma from FWM; the 'close to 30 W-1 m-1' layer sweep (Fig. 6) has no component rows, not entered |
| buf2015 | spgc-m12, psgc-m8 min_feature_rule 80 nm (3607) | platform capability (sigma 1.9 nm in condition), author_estimate; only allowed classes (GCs) |
| burla2015 | mmwg_racetrack_r450-m13 neff 2.8328 (1878) | supermode indices 2.82976 / 2.82966 not entered: they belong to a 150 nm-gap design step, the fabricated gap is 140 nm |
| byun2009 | er_mll_394mhz-m10 length 50000 um (5409), -m11 200000 um (5410) | cm -> um derived; condition names the section |
| cabezon2012 | vgc_vgc-m8 tol_3db_lateral 3 um (6223); extra -m9 8 um longitudinal | printed '3 um' without a qualifier (the report's '~3' not used); 8 um: width convention not stated |
| cabo2024 | swg_yjunction_te0_te2-m19 il_er_bw 200 nm (1256), -m20 149 nm (1257); extras -m21 400 nm, -m22 150 nm (3D-FDTD) | both measured widths reach the 1620 nm edge of the measured window (noted) |
| cai2021 | er_lnoi_amp_2p58cm-m14 SE 27.94 dB (5499), -m15 10.61 dB (5500) | statistic best ('maximal'); p.3 / p.4 |
| cai2024 | pl_mux_3mode-m15 pitch 6.0 um (2581); -m16 mdl < 0.3 dB (3448) | pitch read as centre-to-centre (9.0 + 6.0 = 15.0 um); MDL bound conflicts with the 0.35 dB per-mode IL spread (noted) |
| caillaud2021 | utc_4x10-m9, utc_4x15-m17, utc_5x25-m9, utc_5x30-m6, utc_5x50-m6, utc_6x50-m7 pdl < 0.2 dB (4271) | stated once for all designs; not entered on the two *_biased rows (not part of the Fig. 2 measurements) |
| campenhout2010 | new components nisi_loss_s0p5-m1 25 dB/cm (4682), nisi_loss_s1-m1 < 1 dB/cm (4683), each with heater_gap_um (m2) | see "New components" |
| cao2014 | laser_a_rect_qw-m12..m19, laser_b_tri_qw-m12..m19: DQE 26.3 / 11.6 / 14.2 / 5.1 % (1682, 1683); alpha_i 16.7 / 14.4 1/cm (3127, 3128); eta_i ~40 / ~45 % (3145, 3146); T_max 310 / 330 K CW, 345 / 360 K pulsed (3415-3418); J_th 2580 / 1420 CW, 2440 / 1340 pulsed A/cm2 (6114-6117) | kA/cm2 -> A/cm2 derived (2580 consistent with 124 mA over 6 um x 0.8 mm). Not entered: J_th 1500 / 1120 A/cm2 at 2.0 mm (Fig. 5(a); 2.0 mm chips have no component rows) |
| cao2021 | bto_dso_ridge_wg-m5 confinement 92.0 % (1007) | COMSOL TE mode; 1550 nm inferred |
| cao2025 | qd_soa_3mm-m18 facet_angle 8 deg (2093) | |
| cardenas2009 | etchless_w1p5um-m6 surface Rq 0.3 nm (5244) | slab surface, AFM 1 x 1 um |
| carpenter2020 | zn_ppln_ridge_shg_4cm-m7 output_power 2500 mW (4115) | W -> mW derived; waveguide-output plane (ND / output-optics losses accounted for) |
| catalalahoz2026 | bto_nv_phase_shifter-m10 switching_energy 4.48e-5 pJ (5870) | correction: the Table 1 44.8 fJ cell spans both the volatile and non-volatile rows (not volatile only); derivation not printed, basis author_estimate |
| celo2017 | wgx_mmi_crossing-m7, wgxs_mmi_crossing_opc-m8 min_feature 150 nm (3589) | nominal mask gap, both designs |
| chang2016 | sin_tfln_ppln_shg-m10 mode_area ~2 um2 (3700); -m11 output_power 8e-5 mW (4143) | A_eff stated once for 1550 and 775 nm (one row, band unspecified, rule 7); SH wavelength 765 nm inferred (1530 nm pump) |
| chang2018a | gaasoi_shg_1p4mm-m9 surface Rq ~0.3 nm (5186); extra -m10 ~0.2 nm (bottom / pre-processing surface) | |
| chang2018b | sw_yjunction_mm_crossing-m17 hole_diameter 90 nm (2941); extra sw_yjunction_mdm-m7 90 nm | radius 45 nm doubled (derived); same pixel design in both rows |

## Skipped

- Row 1726 (benedikovic2016, directionality 45 % at 10 deg): a point of the Fig. 2(a) BOX / angle calculation with no
  10 deg design in the paper (all designs are at 33 deg); no component row and none created.

## New components

- `cmp_lit_bi2011_biyig_racetrack` (nonreciprocal.isolator, soi, fab org_mit as the Ce:YIG rows): the Bi:YIG/YIG-clad
  racetrack of p.2, with its only value (TM shift 14.8 pm at 1549.5 nm). Geometry not restated for this device; notes say so.
- `cmp_lit_campenhout2010_nisi_loss_s0p5` and `cmp_lit_campenhout2010_nisi_loss_s1` (phase_shifter.thermo_optic, soi_rib,
  test structures, fab org_ibm as the heater rows): the silicided-rib excess-loss test structures of p.2 (25 dB/cm at
  s = 0.5 um, < 1 dB/cm at s = 1 um). Coordinator ruling needed: the earlier audit kept these out under D159 because the
  heater width of the test structures is not stated; separate test-structure rows avoid attributing the value to one of
  the w = 1 / 2 / 3 um heater rows. If the ruling prefers D159, drop both new rows.

## For the coordinator

1. Copied component notes are unchanged, so several still say a value was not entered for lack of a parameter (bi2011
   ceyig isolator, campenhout2010 heaters, beckerwerth2021, blascosolvas2024 rib_wg, cao2014, others). A notes refresh
   would need a separate patch op.
2. Judgment calls to confirm: belt2017 / bonneville2024 / cao2021 cross-section values on one representative row;
   bimberg2009, bozzola2015, buf2015, bucio2017, caillaud2021, celo2017 values stated once for a family entered on each
   member row (the text ties them to every member, unlike D254 'typical' statements); cabezon2012 8 um longitudinal
   tolerance under `tol_3db_lateral_um` (in-plane, transverse to the beam).
3. No missing orgs; no privacy-sensitive text copied.
