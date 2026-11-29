# gf_12 registry back-fill report (D851), 2026-11-29

Input: `rows.csv`, 101 skipped values from 40 lit sources (miller2019 to pan2020). Every value was re-checked in
`references/<paper_id>/text.md`, and in the page renders where the text layer is garbled or the value sits in a figure
or table (mitsuhara1999 p.2, morenopozas2026 Fig. 8, nishi2017 Fig. 9, oishi1997 p.2, okai1990 scanned pages,
ong2018a Fig. 4(a), ozdemir2021 Figs. 5-6). Metric ids below drop the `cmp_lit_` prefix.

## Totals

- rows.csv: 101 rows; 98 entered, 3 skipped (1712, 35, 1455).
- `patch.yaml`: 116 add_metrics on 73 copied components, plus 54 notes rewrites on the touched components (only the
  sentences that called a now-entered value "not entered", "no parameter" or a registry gap). `components.csv` /
  `component_metrics.csv` hold those 73 rows unchanged with all their current metrics.
- One row can give several metrics: 6220 (mu2026, Y and Z for two couplers) -> 4, 4273 (okimoto2023, O- and C-band
  APD) -> 2, 2563 (ono2016, five fabricated converters) -> 5.
- New component: 1 (`nykolak1993_er_powa_7um`, 3 metrics, written directly to the CSVs).
- Extra values found during back-fill: 11 metrics (notaros2019 x2, nie2019 x1, nishiyama2005 x6, nozaki2016 x2).
- Validation on a scratchpad copy: patch 170 changes, re-run 0 changes; `merge_component_staging.py --replace
  --dry-run`: 0 errors (two pre-existing duplicate warnings: guo2024a_exc02 m11/m7, ni2025b_pimmwc m18/m4, both already
  in the merged tables).

## New component

| component_id | why |
|---|---|
| cmp_lit_nykolak1993_er_powa_7um | Table I gain polarization dependence 0.8 dB of the 7 um wide waveguide (row 4247), a sibling width of the 4.5 cm / 5 um amplifier; pdg_db + width 7000 nm + thickness 1500 nm; length and gain not stated |

## Per paper

- miller2019: OPA phase-shifter power 1.9 W, statistic mean over 14 converged beams, +/- 0.2 W (1 std) in condition
  (opa_512-m14, 4564).
- mitchell2026: J_th 963 A/cm2 from 0.963 kA/cm2, RT-CW, 3 mm FP (qcl_fp_3mm_epi_up-m6, 6088). Temperature column
  left empty: 'room temperature' has no number (the 15 C belongs to the maximum-power clause).
- mitsuhara1999: current tuning +2.5 pm/mA (15-45 C) and -2.0 pm/mA (55 C) (dfb_bh_4qw-m11, m12; 1486, 1487); signs
  confirmed on the p.2 render. Correction: printed in nm/mA, so basis derived (rows.csv said "already in pm/mA"). DQE
  22.5 / 23.9 / 17.9 / 12.8 % at 25 / 15 / 45 / 55 C (m13-m16; 1687-1690).
- moralesalvarado2026: Rq input face 1020 nm, output faces mean 440 nm (n 2), core top 6380 nm as
  surface_roughness_rms_nm; core side 9200 nm as sidewall_roughness_rms_nm (y_branch_5pct-m17-m20; 5223-5226). All
  printed in um, derived.
- morenopozas2026: emission rate 590.6 dB/cm (design 6.8 Np/mm) and 503.8 dB/cm (measured 5.8 Np/mm)
  (swg_grating_antenna-m11, m12; 1942, 1943). Fig. 8(b) legend fits the near-field intensity with 2 alpha = 11.6
  Np/mm, so alpha is the field constant: dB/cm = 2 alpha x 10/ln10. band unspecified (measurement wavelength not
  stated).
- morton2021: reflector group delay 1300 ps (three_ring_reflector-m6, 2752) and single-ring delay 409 ps (mrr1-m7,
  2761), both design simulations (simulated), 1550 nm inferred; gain-element length 2500 um as length_um with the
  section named in condition (ictl-m14, 5408).
- moser2011: D-factor 12.0 (vcsel_850_2um-m7, 1532); DQE 28.3 / 22.2 % (m8, m9; 1669, 1670); EDR 0.083 / 0.081 / 0.117
  pJ/bit (m10-m12; 1967-1969). The 117 fJ/bit is the EDR of the printed '99 fJ/bit and 117 fJ/bit, respectively' (HBR
  then EDR); HBR (heat only) is not this parameter.
- mu2026: tol_3db_lateral_um Y 0.55 / Z 0.20 um (inverse_taper_coupler-m7, m8) and Y 0.85 / Z 0.16 um (taper_coupler-m6,
  m7), simulated, 'width convention not stated' (6220). X (longitudinal) 1.87 / 1.23 um not entered: the key is
  transverse only.
- muthuganesan2023: absorbed fraction 40 / 62 / 94 %, simulated FDTD, TE 1550 nm (pd_butt-m8, pd_grating-m8,
  pd_evanescent-m8; 8, 9, 10).
- mutter2024: BWOPO backward 1514.6 nm and forward 1688.7 nm at twice threshold, center_wavelength_nm (pprktp_wg_bwopo-m5,
  m6; 700, 701).
- nader2025: current tuning 26.5 / 16.6 / 24.0 pm/mA from the p.5 main text (dfb_148nm-m15, dfb_150nm-m13,
  dfb_152nm-m14; 1472-1474). Supplement p.15 prints 26.6 and 24.6 pm/mA for the 975 / 998 nm lasers: kept in notes
  (D417). Frequency-noise white floor 4e5 Hz2/Hz (dfb_148nm-m16, 2357); sidedness not printed, one-sided implied by
  1.2 MHz = pi x S0 (noted in condition).
- nejadriahi2021: R_eff 4.1 um (euler_bend_90-m2, 1847) and 4.4 um (euler_bend_180-m3, 1848), design_target.
- nelan2022b: LN confinement 69.5 % approx, simulated, C band inferred (sin_loaded_wg-m7, 1008).
- ni2024: back reflection 13.1 / 35.4 / 31.2 dB at 1550 nm and > 11.9 / 30.2 / 31.2 dB over 1500-1600 nm, TE0 / TM0 /
  TM1, simulated (shmw_crossing_te0_tm0_tm1-m28-m33; 208-213). The design-only TE0/TE1/TM0 sibling has no printed
  reflection.
- ni2025: back reflection > 12 dB over 1700-2200 nm for TE0-TE2 (swhm_crossing-m18, 200); min_feature_nm 60 design
  (m19, 3585). The 60 nm is the device's own smallest feature (fb2 0.24 x 250 nm), so min_feature_nm, not the rule key.
- ni2025b: hole diameter C0 100 nm design (pimmwc-m33, 2900).
- nie2019: fill_factor 0.5 approx, derived from 'around 50 %' (gacdc_16stage-m10, 2214). Extra: same grating on the
  single-stage length series (gacdc_single_stage_series-m10).
- nie2024: 6.9 pm/mA vs total current of the eight lasers (mp_mwl-m17, 1470); AR facets < 0.1 %, author_estimate, C band
  inferred (m18, 4932).
- nielson2005: pull-in 24 V measured (mems_ring_switch-m8, 4715) and 15 V design, design_target (m9, 4716). Correction:
  the 15 V design value is printed on p.2 Sec. II (rows.csv locator p.3).
- nikolai2025: SH output 1065 mW on chip (author_estimate, calibration), > 500 mW measured off chip (derived from W),
  about 600 mW after dichroic-mirror correction (author_estimate) (pplt_shg_7mm-m9-m11; 4122-4124).
- nishi2017: DFB single-mode lasing up to 150 C -> 423.15 K, qualifier ge (dfb_qd-m7, 3420); J_th about 1000 (FP),
  about 1500 (DFB), < 800 A/cm2 per channel (13ch), all author_estimate (fp_qd_mass-m3, dfb_qd-m8, qd_13ch-m3;
  6129-6131). CW / pulsed not stated for Fig. 9.
- nishiyama2005: BTJ aperture 5 / 7 / 10 / 12 um on the 1.55 um rows (vcsel_1p55um_5um-m12, _7um-m3, _10um-m3, _12um-m3;
  141-144). Extra: 5 um on the zero-detuning row, 5 / 7 / 10 / 12 um on the 1.3 um rows (p.4 Fig. 8 text) and 5 um on
  the high-reflectivity-top-DBR row (p.7). DQE about 50 % (1p55um_family-m2, 1678) and about 43 % (1p3um_family-m2,
  1679). Max lasing temperature 378.15 / 388.15 / 398.15 K (1p55um_5um-m13, 1p3um_5um-m14, 1p3um_5um_high_r_top_dbr-m4;
  3412-3414). Correction: the 105 C value and Fig. 6 are on p.4.
- notaros2019: optical slope efficiency 0.01 % vs launched pump (er_dfb_laser-m9, 5547). Extra: simulated confinement
  in the gain film 96.9 % (pump, 980 nm) and 89.8 % (signal, 1599 nm) (m10, m11; listed as not entered in the notes).
- nozaki2013: photon lifetime 0.0024 ns (fano_h0_pair-m7, 4429); Q_abs 34700 author_estimate (m8, 4789).
- nozaki2016: PhC hole diameter 200 nm (phc_pd_l1p7-m14, 2919). Extra: same p.3 sentence on the 0.8 / 3.4 um absorber
  siblings (phc_pd_l0p8-m6, phc_pd_l3p4-m6).
- nykolak1993: gain polarization dependence 0.3 dB (er_powa_4p5cm-m8, 4246); 0.8 dB on the new 7 um row (4247).
- obrzud2018: comb span about 170 nm at the 20 dB envelope (soliton_comb-m3, 946).
- oishi1997: 4 pm/mA (dfb_bh_4qw-m11, 1483); AR R = 10 % both facets (m12, 4958; the text layer drops the '=' sign, read
  on the p.2 render).
- okai1990: SiNx facet coating < 1.0 % (cpm_mqw_dfb-m11, 4963); phase-arranging region 360 um as length_um with the
  section in condition (m12, 5412); both read from the scanned p.1 image.
- okimoto2023: PDL < 0.05 dB at 1310 nm (bj_apd_oband-m2) and 1550 nm (bj_apd_cband-m3) (4273).
- oldenbeuving2012: HHI gain chip back facet 85 % typical and front facet <= 0.1 %, specification (hhi_gain_chip-m9,
  m10; 4953, 4954).
- olivares2021: delta_neff 0.0015 written and > 0.0011 after 10 years (sahas_ps-m4, m5; 1648, 1649); write / erase
  energy 1.25 / 5.7 pJ, simulated (m6, m7; 5875, 5876).
- ono2016: w_gap 40 nm design on the five fabricated converter rows (conv_l0_w70_t40-m4, conv_l200_w70_series-m5,
  conv_l400_w50_t20-m9, conv_l600_w50_t20-m6, conv_l600_w70_series-m5; 2563) and 20 nm on the simulated-optimum row
  (conv_l600_gap20_sim-m5, 2564). Fabricated gaps span 40-90 nm (p.4, in condition).
- orcutt2011: end-of-line poly top roughness 6-8 nm rms (TEM), value..value_max, approx (wg_670nm-m5, 5245).
- ortegamonux2013: N = 96 SWG periods (swg_slot_mmi-m14, 3869).
- ou2021: slot width 180 nm design and 172 nm SEM (strip_slot_mmi_w350-m13, m14; 5594, 5595).
- oz2023: heater excess loss ~15 dB/cm from ~1.5e-3 dB/um, author_estimate (method not stated) (mos2_heater-m11, 4672).
- ozdemir2021: alpha 0.124 / 0.21 / 0.272 1/um -> 5385 / 9120 / 11813 dB/cm on the 1.5 / 0.6 / 0.3 um pitch rows
  (pitch_1p5um-m6, pitch_0p6um-m6, pitch_0p3um-m7; 32-34), mapping read on the Fig. 6 inset. Gamma_QW 8.2 % approx on
  the 4.8 um pitch row that holds the nano-ridge cross-section (pitch_4p8um-m10, 990).
- pan2020: TE0 -> TM0 inter-mode crosstalk 53 dB at 1550 nm and > 20 dB over 1520-1580 nm at |dtheta| <= 3 deg
  (euler_bend_180-m5, m6; 1452, 1454); 60 dB at R0 9.7 um (arc_bend_r9p7-m5, 1453).

## Skipped

- 1712 ong2018a 72.4 % 'upwards directionality': Fig. 4(a) plots Up / Down / Through / Back, which add up to about 100 %
  of the guided input (Up about 0.72, Down about 0.2, Through and Back a few %). The D851 directionality_pct definition
  excludes such input-referenced upward fractions. Not entered (differs from the coordinator ruling 1 in rows.csv).
- 35 ozdemir2021 alpha 0.088 1/um 'for the nano-ridges without p-contact plugs': an extrapolation over the fitted
  plug-density series, with no fabricated device and no component row. The simulated alpha_MQW 0.072 1/um (same page)
  is skipped for the same reason.
- 1455 pan2020 '< -25 dB for R > 45 um' (90 deg arc bends, Fig. 4(a)): a design criterion over a radius range, with no
  device row. The R 9.7 um 180 deg arc bend is a different design. Kept in the arc-bend notes.

## For the coordinator

- Values in touched components' notes that now fit a D851 key but have no rows.csv entry, so they were not entered:
  moser2011 error-free 17 / 25 Gb/s NRZ (data_rate_gbps); oldenbeuving2012 calculated WECSL photon lifetime 13.5 ps
  (wecsl row, not touched) and the 5 deg gain-stripe angle (facet_angle_deg); ortegamonux2013 50 nm square SWG holes
  and ni2024 hole widths 60-90 nm (hole_diameter_nm).
- Notes left unchanged on components this batch did not touch, which still call a D851 parameter missing:
  ou2021_strip_slot_mmi_w360 (slot width; its own slot is not printed); ong2018a_unif_ellip_box232 ('no parameter' for
  directionality; the value is now out by definition, see 1712); ono2016_mim_slot_50x20 (shared w_gap sentence).
