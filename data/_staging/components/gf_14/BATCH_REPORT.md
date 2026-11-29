# gf_14 registry back-fill report (D851), 2026-11-29

Input: `rows.csv`, 116 skipped values from 40 lit sources (roeloffzen2013 ... shi2013). Every value was re-checked in
`references/<paper_id>/text.md` and, for figure / table values, in the page renders (serries2001 p.3 read from the
source PDF page because the text layer drops the math and no page_03 render is cached). Metric ids below drop the
`cmp_lit_<paper>_` prefix; row ids in parentheses.

## Totals

- rows.csv: 116 rows; 110 entered (107 as `add_metrics`, 3 on new component rows), 6 skipped (4078-4080, 1366, 3613,
  3614).
- `patch.yaml`: 189 add_metrics on 100 copied components (26 of them extra values found during back-fill) and 63
  `components.<id>.notes` rewrites (only the sentences that called an entered value not entered / no parameter /
  registry gap).
- New components: 2 (10 metrics), written directly to components.csv / component_metrics.csv.
- components.csv / component_metrics.csv hold the 102 touched components unchanged with all their current metrics, plus
  the 2 new rows (104 components, 862 metrics).
- Validation on a scratchpad copy: patch 252 changes, re-run 0 changes; `merge_component_staging.py --replace
  --dry-run`: 0 errors (two pre-existing duplicate warnings on guo2024a / ni2025b, other sources).

## New components

| component_id | why |
|---|---|
| cmp_lit_salamin2018_pd_l20_s200 | 72 Gbit/s OOK device (20 um long, 200 nm slot; p.15, p.17 Methods) had no row; data_rate_gbps 72 (row 1579) plus absorber length / width and slot width; fab / facility as the sibling rows |
| cmp_lit_samusenko2016_wg_fem_design_w1000 | FEM design of the 1 um x 300 nm SiON waveguide of Fig. 1 (row_kind design): confinement 59 / 46 % and n_eff 1.513 / 1.502 TE / TM (rows 1015, 1895); the fabricated waveguides have 285-350 nm cores, so the values were not put on them |

## Per paper

- roeloffzen2013: group delay 650 ps (6-RR, text) m5 (2768); figure reads 220 / 330 / 440 ps for 2- / 3- / 4-RR m6-m8
  (2769-2771, extracted_from_figure, +/-10 ps). No wavelength printed (band unspecified).
- rombouts2024: switch_4x4 OSNR 38 dB at -5 dBm (m10, 4076); path i3o1 37.9 dB at 50 mA and 39 dB at 100 mA as two
  operating points (m11, m12, 4077). test_1x8_path m5-m12 (4081-4088). Correction: the 47.5 dB "up to" value is the 1x8
  path, not the 4x4 switch (switch note fixed). Skipped 4078-4080 (PAM-4 path OSNRs 35.4 / 34.0 / 31.4 dB, p.7): the
  measurement point is not stated and the text attributes the drop to the added second (external) SOA, so it is not
  shown to be the device output (osnr_db excludes receiver-side values).
- rombouts2025: switch_8x8 OSNR 52 dB (Table I, best; m12, 4073) and 44 dB average at the chip output, 0 dBm input,
  1304.7 nm (m13, 4074); 34 dB at the receiver not entered.
- ropp2021: emission rate 608 dB/cm (m6, 1941): Gamma0 about 0.014 /um is a power coupling strength (Eq. 1), x 10/ln10.
- ros2022: 176 nJ amorphization (bowtie m11, 5854), 388 nJ bridge pulse (bridge_heater m3, 5855). Extra: 4-38 uJ
  partial-crystallization range (m12) and 38.4 uJ crystallization from Table 1 (m13).
- rouvie2008: k printed alpha/beta = 4.5 -> ionization_coefficient_ratio 0.222 (apd_sinx m13, 3165, derived).
- roy2026: pull-in about 40 V (mems_switch_cell m7, 4714).
- ruiz2021: min feature 100 nm (trimodal_fmf_coupler m13, 3604); the stated value is the fabricated-device minimum feature
  (abstract) and also printed in the process description; kept as min_feature_nm per the final_key.
- runge2015: PDL magnitude bound 0.25 dB (m12, 4272, derived from the printed -0.25 to +0.25 dB); RF output at 1-dB
  compression -2.1 / -5.3 / -8.3 dBm at 95 / 120 / 130 GHz (m13-m15, 5151-5153). Optical return loss stays not entered
  (back_reflection_db has no photodetector allowance).
- sacher2014: prs crosstalk > 13 dB (1530-1580 nm) and about 10 dB (1500-1530 nm) m13 / m14 (1400, 1401); gap 200 nm,
  coupler 300 um, bend 450 um, taper halves 50 + 50 um m15-m19 (2649, 1193, 3546, 5943). psr_cleanup crosstalk > 22 dB m5
  (1402), DC coupling 10 um / gap 400 nm / bend radius 10 um m6-m8 (1194, 2650, 5944). Correction: rows 1194 / 2650 / 5944
  belong to the PSR clean-up DCs (polarization.psr row), not a compensator; 5944 is a bend radius (p.6), as the
  coordinator's final_key says. Extra: controller 3-dB DCs 13.5 um / 200 nm / 20 um S-bends (controller m10-m12).
- sacher2014a: prs crosstalk > 19 dB m14 (1403), gap 200 nm m15 (2651), bend 500 um m16 (3547); row 5945 split: first
  200 um = TM0-TE1 converter taper (m17), second 200 um = adiabatic coupler (coupling_length_um m18). Extra: Fig. 2(a)
  tapers 20 / 30 / 15 um (m19-m21) and the nominal 50 nm Si3N4-Si vertical spacing as gap_nm (m22; XTEM about 10 nm on a
  generic waveguide noted).
- sacher2014b: directionality 80 % uniform design (uniform_gc_design m4, 1720) and > 80 % apodized design near dL = 0
  (dual_level_gc m21, 1721); band c_band inferred (wavelength not stated). Extra: layer-misalignment excess loss 0.2 dB
  (+/-50 nm along z, 2D-FDTD) and < 0.1 dB (+/-100 nm along x, 3D-FDTD) as misalignment_excess_loss_db (m22, m23,
  per_coupler).
- sacher2015: trans_scl misalignment < 0.03 dB (perpendicular) / < 0.001 dB (along), simulated (m12, m13; 3659, 3660).
- sacher2017: misalignment excess about 10 mdB (trans_si_sin1 m18, 3656) and 14 mdB (trans_sin1_sin2 m18, 3657), derived
  mdB -> dB, 1550 nm, +/-60 nm lithographic offsets.
- salamin2018: row 1579 on the new pd_l20_s200 row. Extra: slot_width_nm on pd_l3_s160 (160), pd_l20_s120 (120),
  pd_l10_s160 (160).
- samusenko2016: bulk sensitivity about 80 nm/RIU (ring_bs2_water m9, n = 3, 458) and 68 nm/RIU (ring_bs3_water m9, 459);
  round-trip loss 0.1 dB (Eq. 5 alpha) and 0.4 dB (Table II bends) on ring_bs3_teos m11 / m12 (5301, 5302); rows 1015 /
  1895 on the new design row.
- sanchis2007: crossing angles 40 / 60 / 90 / 120 / 140 deg on the five crossing rows (1370-1374).
- santini2017: PDL < 0.7 dB on utc_pd_5x25 m10 (4265), band c_band inferred.
- sapra2019: 100 nm minimum-feature constraint on all 20 series rows (e40-e100 x t40-t120; 3608); 40 nm on the four ref23
  comparison rows (3609).
- sato2007: 5 pm/mA (bh_dfb_2p1um m11, 1484). sato2008: Jth 1490 / 1580 A/cm2 (inas3nm m8, inas5nm m9; 6123, 6124).
  sato2008a: 368.15 K max operating temperature (m11, 3423), +7 pm/mA (m12, 1485), AR < 1 % / HR 80 % (m13, m14; 4961,
  4962; design_target, coating values as stated, wavelength inferred 2337 nm).
- schall2016: excess loss 5.8 dB/cm simulated graphene absorption (graphene_heater m8, 4693), band o_band inferred.
- schuck2013: Table 1 back-filled per device: atot (author_estimate; consistent with 1 - 10^(-(Da/Dl) l / 10), origin of
  the attenuation not stated) and NEPmin on all six nanowire rows, 9 operating points each (rows 13, 3902). w75_l40 NEPoc
  2.1e-20 (58 % Ic, 768 nm) and 7.1e-20 (94 % Ic, 1542 nm) as derived (computed from its own measured DEoc and dark
  counts; 3903, 3904); the other geometries are worst-case values (author_estimate).
- schuler2016: slot 80 nm on pd_sample_a / pd_sample_b (2634); RF output -31 dBm at 1 GHz, 19.4 dBm optical, 1.2 V
  (pd_sample_b m8, 5155).
- sciancalepore2014: fill factor 0.56 on tpsg_eg m15 (2217). Extra: same DBR facets on pcg_mmi_eg m11.
- seidler2013: hole diameter 372.3 nm (2 x 0.365 x 510) and slot width 40 nm on all six nanobeam rows (2967, 5606);
  sigma_Si 72 % (n8) / 68 % (n9) from the measured thermal shift (derived; rests on literature dn/dT) and 78 % FDTD on both
  (1000-1002); mode volume 0.0096 (lambda/n)^3 on opt_sim m9 (3791).
- selvaraja2014: slot width 100 nm (si_slot m5, 5608).
- seok2016: pull-in 42 V (mems_switch_cell m11, 4710).
- serries2001: DQE 25 / 5.9 % (device A, 300 / 320 K) and 33 / 19 % (device B, 300 / 330 K) as one row per temperature;
  IQE 72 / 71.5 % at 280 K (1680, 1681, 3143, 3144).
- shahin2025: k_eff about 0.1 (vsacm_apd m32, 3163). Extra: 50 / 70 Gbps NRZ-OOK line rates at -10 V (m33, m34).
- shamsansari2022: kappa_abs/2pi 8.4 / 1.8 / 1.1 MHz (samples A-C, 3196-3198, measured, Kerr-calibrated; Eq. 1 uses a
  simulated dnu/dP_abs, noted) and Q_abs 1.8e8 on sample C (4777, derived from kappa_abs).
- shang2015: crossing angle 60 deg on the three 60 deg rows (1367) and 90 deg on the two 90 deg rows (1368); AFM RMS 1 nm
  of the planarized LTO on waveguide m6 (5242). Skipped 1366 (30 deg): the 30 deg crossings have no component row (no
  per-crossing value printed; geometry-only, rule 9).
- shang2017: back-reflection > 33.5 dB simulated (nonneighbor_crossing m4, 198). Extra: crossing angle 90 deg (m5).
- shang2023: 200 nm min-feature rule on te0_te1_mode_mux m12 (3612). Skipped 3613 (0.5 um, crossing) and 3614 (0.4 um,
  waveguide_platform bend): min_feature_rule_nm has no crossing / waveguide_platform allowance and the values are imposed
  constraints, not min_feature_nm.
- sharma2022: pull-in 170 V (switching) / 80 V (gap closer) measured (m17, m18; 57, 58). Extra: simulated 130 / 62 V
  (m19, m20).
- shen2016: 40 / 54 Gb/s open eyes at -4 V (utc_pd_3x10 m19, m20; 1580, 1581); 54 Gb/s is the setup limit (noted).
- shen2019: HBC back-reflection 9.2 % -> 10.4 dB (gesbs_si_hbc m10, 266).
- shi2010: D-factor 9.5 (device_b m4, 1540) and 6 (control_shallow_zn m2, 1541); DQE about 90 % at about 1.2 mA
  (device_a m7, 1677). Extra: error-free 12.5 (RT, 85 C) / 25 (85 C) / 32 (RT) Gb/s on device_b m5-m8.
- shi2013: corrugation 50 / 30 nm on cdc_uniform m19 / m20 (1133, 1134), fill factor 0.5 m21 (2211); tuning -730 pm/mA on
  cdc_phase_shifted m18 (1489). Extra: the same corrugation on cdc_phase_shifted m16 / m17 (same Sec. 4 design).

## Values corrected vs the report

- rombouts2024 4077: one range in the report, two operating points in the text (37.9 dB at 50 mA, 39 dB at 100 mA).
- rombouts2024 switch_4x4 note: "up to 47.5 dB" is the 1x8 test path value.
- rouvie2008 3165: stored as beta/alpha 0.222 (printed alpha/beta 4.5).
- sacher2014 1194 / 2650 / 5944: PSR clean-up DCs (psr row), 5944 a bend radius.
- sacher2014a 5945: second 200 um is the coupler length (coupling_length_um), not a taper.

## For the coordinator

- shang2023 crossing (0.5 um) and bend (0.4 um) min-feature constraints: class gap for min_feature_rule_nm (crossing,
  waveguide_platform); not entered.
- shang2023 mode-mux note still says gap_nm is not allowed for mode_converter; D851 now allows it, but the 2 um value is
  the separation of the two output arms, not a coupled-section gap, so it stays out (note sentence left unchanged).
- runge2015 optical return loss < -30 dB: back_reflection_db has no photodetector allowance (left in notes).
- salamin2018 NEP 1-5 pW/Hz^0.5 (p.12): device not named (D159), not entered.
- serries2001 threshold current densities (Fig. 4, log axis only) not read; the note now says so instead of "no
  parameter".
- No missing orgs: the two new rows reuse the fab / facility orgs of their sibling rows (salamin2018) or none (design row).
