# gf_15 registry back-fill report (D851), 2026-11-29

Input: `rows.csv`, 101 skipped values from 42 `lit` sources (shi2013a to sun2013a). Every value was re-checked in the
source text and, for figure or table values, in the page renders. Metric ids below drop the `cmp_lit_` prefix.

## Totals

- rows.csv: 101 rows; 100 entered, 1 not entered (841). Row 5298 (range 0.019-0.061 dB) is split into 6 rows (3 rings x
  TE0 / TE1); rows 1110-1112 and 1113, 1135, 2212, 4941-4944 apply to several sibling rows of one design (one metric per row).
- `patch.yaml`: 140 add_metrics on 73 copied components (components.csv / component_metrics.csv hold those 73 rows
  unchanged with all their current metrics) and 44 notes rewrites (`components:`; only the sentences that said a value
  now entered was not entered / had no parameter / was a registry gap).
- New components (rows written directly to components.csv / component_metrics.csv): 6, with 14 metrics.
- Extra values found during back-fill: 15 metrics (listed per paper, "extra").
- Validation on a scratchpad copy: patch 184 changes, re-run 0 changes; `merge_component_staging.py --replace --dry-run`:
  0 errors (two pre-existing duplicate warnings on other sources: guo2024a, ni2025b).

## New components

| component_id | why |
|---|---|
| song2016a_sin_wg_1550_design | 1000 x 400 nm single-mode waveguide of the 1550 nm bend designs; confinement 0.586 (row 1010) has no straight row of its own (design, simulated) |
| song2025_fp_test_lasers | uncoated FP cavity-length series: eta_i 86 %, alpha_i 6.8 /cm (rows 3139, 3119); not the DFB device |
| souleiman2024_soa_booster | SOA booster Gamma_QWs 10.95 % (row 957); SOA had no row (geometry only) |
| stokowski2023_ppln_shg_10mm | device SHG section (10 mm), estimated SH power 3.4 mW (row 4133); the existing row is the 8.1 mm diagnostic waveguide |
| subramanian2012a_pecvd_sin_film | prism-coupler film index 2.043 (row 4982); film property, film-row precedent (frigg2019 / evans2015) instead of copying it onto 8 GC / wire rows |
| subramanian2013_pecvd_sin_film | ellipsometry indices 1.93 / 1.89 and AFM RMS 0.28 / 0.13 nm (rows 5000, 5001, 5252, 5253); test films, not the waveguides |

## Per paper

- shi2013a: sidewall_corrugation_depth 20 (WIn) / 30 (WD) nm on ar_contra_dc m8-m9 and contra_dc_conventional m10-m11
  (row 1135; Fig. 2(a) arrows span one sidewall; shared Sec. 2 design as the conventional row's m4-m9); fill_factor 0.5
  on both rows (m10 / m12, row 2212); demux 30 / 40 / 50 nm on cwdm_demux_4ch m17-m19 (row 1136).
- shi2014: min_feature_nm 200 nm (gaps at the minimum, gc_nonuniform-m16, row 3610). Extra: min_feature_rule_nm 200 nm
  (DUV yield rule, m17).
- shi2023: crosstalk_db > 44 dB adjacent waveguide (polymer_waveguide-m8, row 1444); extra: about 60 dB at the centre of
  the adjacent waveguide (m9). Locator corrected to Sec. 4 (the earlier report gave p.6 only).
- shim2026: excess_prop_loss 0.001 / 0.0025 dB/cm (simulated 0.10 / 0.25 dB/m, TE0 / TM0, G_h 2 um; nicr_heater-m24-m25,
  rows 4669-4670); C band inferred.
- shindo2023: reflectivity < 1e-7 % (AR, printed < 1e-9) and 70 % (HR, about 0.7) on both AXEL rows (axel_1304-m8-m9,
  axel_1358-m8-m9; rows 4941-4942); estimated by the authors: author_estimate.
- shiran2021: n_periods 148 (N_MMI) and 37 (N_T per taper) on swg_mmi_2x2-m20-m21 (rows 3871-3872).
- shiue2015: absorption_loss 550 dB/cm (0.055 dB/um = 2.2 dB / 40 um, derived) and 430 dB/cm (0.043 dB/um simulated)
  on hbn_slg_pd-m10-m11 (rows 39-40).
- shoaa2025: delta_neff 0.017 (Eq. 3, derived; m13, row 1632); excess_prop_loss 1300 / 1500 dB/cm (cutback slope 0.13 /
  0.15 dB/um, amorphous / crystalline; m14-m15, rows 4674-4675; locator corrected: Fig. 3 is on p.8); switching_energy
  19,200,000 / 540,000 pJ (19.2 / 0.54 uJ, V x I x t measured; m16-m17, rows 5858-5859). Simulated 0.04 not entered
  (cited material contrast, rule 3).
- shtyrkova2019: confinement 83 % (pump 1614 nm) / 79 % (signal 1900 nm), simulated, gain_waveguide_test-m4-m5
  (rows 967-968).
- shui2026: optical_slope_efficiency 2.76 % (on-chip vs coupled pump, author_estimate as the threshold row;
  er_ta2o5_hybrid_laser-m18, row 5548).
- siddharth2024: chirp_nonlinearity 0.33 / 0.55 / 1.09 % (10 / 100 / 500 kHz) on edbr_8mm_piezo-m9-m11 (rows 838-840).
  Correction: rows.csv files them under laser.sil; the chirps are on the free-running piezo E-DBR row. Row 841 (abstract
  < 0.4 % up to 1 MHz) not entered: conflicts with the Fig. 3(f) labels and the Sec. IV 0.3-1 % (D417). White floor
  < 1.5 Hz2/Hz (single-sided) on edbr_sil_spiral-m8 (row 2367).
- siew2015: effective_index 1.902 (TM, 1600 nm, simulated; rib_ring_r50-m15) and 1.928 after the PMMA / top electrode
  (origin not stated, author_estimate; m16) (row 1881).
- simard2013: sidewall_corrugation_depth 30 nm (designed recess amplitude) on all four spiral-grating rows (row 1113).
- simard2015: group_delay_ripple std 2.0 ps (mzi_ibg_square-m7, row 2780).
- simpanen2017: current_aperture 4 um (m13, row 132); D-factor 17.6 (25 C) / 13.7 (85 C) (m14-m15, rows 1537-1538).
- skandalos2026: back_reflection 14.8 dB mean at 1300 nm (iii_v_sin_interface-m2, row 270); extra: > 14.9 dB across the
  O band (m3). max_operating_temperature 308.15 K CW / 343.15 K pulsed (qd_dbr_laser-m9-m10, rows 3395-3396; correction:
  rows.csv class laser.other, the row is laser.dbr); J_th 1015 (CW 25 C), 634 (CW 15 C, best), 428.6 A/cm2 (pulsed)
  (m11-m13, rows 6090-6092).
- skipper2025: J_th 1140 A/cm2 (1.14 kA/cm2, best laser, CW 20 C; qd_laser_selective-m6, row 6137).
- snigirev2023: chirp_nonlinearity 1 % (best, 100 kHz; sil_dfb_lnod-m12, row 833). Extra: white frequency-noise floor
  1e3 Hz2/Hz at 3 MHz (m13; sidedness not stated, the printed 3.14 kHz = pi S0 implies one-sided).
- soganc2013: misalignment_excess_loss (highest within +/-2 um, Tables 2-3) on flipchip_3seg-m17-m22 and flipchip_1seg
  m16-m21 (rows 3638-3646). Extra: the three 1570 nm cells the rows did not list (3-seg TE 0.6 / TM 0.3, 1-seg TM 2.0).
- song2016a: confinement 79.0 % (0.790, 638 nm) on sin_wg_638-m6 (row 1009); 58.6 % (0.586, 1550 nm) on the new design
  row (row 1010). Region not named by the paper (ruling 2).
- song2021b: gap 200 nm on bent_adc_filter-m4 (row 2579).
- song2025: reflectivity 0.01 % front / 99 % rear coatings (design_target; dfb_1p5mm-m39-m40, rows 4938-4939); internal
  loss / eta_i on the new FP row (rows 3119, 3139). Extra: confinement 2.73 % of the active area (simulated, m41); the
  4.41 % comparison structure not entered.
- souleiman2024: laser Gamma_QWs 13.5 % (tunable_laser_soa-m9, row 974); SOA 10.95 % on the new row (row 957). Both
  author_estimate (method not stated). Gamma_bragg 0.19 % (region not defined) and EAM 13.7 % (rule 2) not entered.
- spencer2012: roundtrip_loss 0.30 / 0.33 / 0.60 / 0.78 dB for gaps 2.6 / 2.4 / 1.8 / 1.6 um (ring rows m7; rows
  5303-5306), mapped by the Table 1 columns (page render).
- spencer2014: RTL per ring and mode from Table 1 (row 5298): straight_5um 0.026 / 0.061, straight_3p8um 0.047 / 0.038,
  taper_3p8um 0.019 / 0.055 dB (TE0 / TE1), author_estimate (gamma = 0 extraction).
- spencer2015: sidewall_corrugation_depth 200 / 250 / 300 nm on the 16 sampled / high-order rows (rows 1110-1112) and 1200 nm
  on qws_grating_2mm (row 1127): Fig. 1(a) draws Delta w on one sidewall; the text says 'difference in width' (conflict
  noted in each metric, D417). Extra: fitted average neff 1.5709 of the qws grating (m10).
- spiga2016: D-factor 12.5 (btj3-m7) / 10.1 (btj4-m15) GHz/mA^0.5 (rows 1535-1536); DQE 52 % (-10 C) / 37 % (65 C) on
  btj5-m5-m6 (row 1671 '52 to 37' split into the two printed end points); DBR reflectivity 99.4 / 99.9 % on all three
  VCSEL rows (rows 4943-4944, origin not stated). Fig. 4(a) internal loss / IQE not entered: plotted only, from test
  VCSELs with 99.38 / 99.79 % top DBRs (not the rows' devices, D159).
- stabile2013: OSNR > 30 dB / 0.1 nm (xconnect_8x8-m10, row 4089). Extra: Table I per-path OSNR 30.7-38.0 dB as a range (m11).
- stanfield2019: VpiL 24 V cm (mzm_arm-m15, row 6451; locator corrected to p.12 Sec. 3.2 text, Fig. 11(c) is the
  design curve); energy per bit 6600 pJ/bit (6.6 nJ, mzm_arm-m16, row 1982) and 0.52 pJ/bit (520 fJ,
  ring_nonundercut_ps-m9, row 1981), both author_estimate (estimated capacitance).
- starnault2024: PDG 7 dB on qd_soa-m8 (row 4240), author_estimate (measurement or datasheet not stated).
- stokowski2023: center_wavelength about 1545 nm (Fig. 2(c) read, +/- 1 nm; ppln_diag_shg_8p1mm-m8, row 706); SH power
  3.4 mW on the new 10 mm SHG-section row (row 4133). Extra: peak SH power about 1.3 uW at 400 uW FH (Fig. 2(c), m9).
- stone2022: OPO signal 5 mW / idler 4 mW best (uopo-m7-m8, rows 4116-4117). Extra: band bounds Pi > 1 mW (264-346 THz),
  Pi > 2 mW (275-346 THz), Ps > 1.9 mW (416-506 THz) (m9-m11). Table II per-spectrum powers not entered individually.
- stone2026: output power about 10 mW (895.8 nm), > 10 mW at Cs D1, > 5 mW over most of the tuning (opo_rw2p35-m3-m5,
  rows 4127-4129); tuning_range 1.4 nm (894.5-895.9, m6, row 6361).
- su2017: min_feature_rule 90 nm hole width (wdm_3ch_inverse-m27, row 3621). Extra: 40 nm minimum radius of curvature (m28).
- su2022: NEP < 1.1e-13 / < 2e-13 W/Hz^0.5 (long / short electrode m16, rows 3916-3917).
- subramanian2012a / subramanian2013: new film rows (see above).
- sugg2002: DQE 33 / 25 / 31 % (bw_dfb-m13-m15, rows 1691-1693); reflectivity 3 % front / 95 % rear coatings
  (design_target, m16-m17, rows 4964-4965); J_th 305 A/cm2 (pulsed, uncoated) on broad_area_fp-m2 (row 6132).
- suh2016: comb_span 60 nm (level not stated; dual_soliton_comb-m3, row 935). The dual-comb 1535-1567 nm / 'over 30 nm'
  window is the detection-limited interferogram span, not entered.
- sun2013a: fill_factor 0.5 (qwsbg_array_4ch-m16, row 2210).

## Not entered (for the coordinator)

- Row 841 (siddharth2024 abstract chirp nonlinearity), see above.
- simard2015 corrugation 'amplitude' 110 nm (uniform MZI-IBG) and 100 nm (square filter): no figure fixes per-side vs full
  width, so not entered as sidewall_corrugation_depth_nm.
- sun2013a 'sidewall gratings with a width of 0.5 um on both edges': lateral tooth depth or grating-region width not
  fixed by the text; not entered.
- stanfield2019 design row: Fig. 11(c) LVpi at 5 um width reads about 31 V cm on this pass (existing note says about 35);
  simulated with SiO2 stress-optic coefficients; not entered (reading conflict).
- stone2022 pulley coupler row (g135_lp3, not touched here): its note calls Lp 3 um a registry gap, but the D851
  coupling_length_um definition now covers bent couplers (arc length); a coordinator call for another batch.

No missing fab / facility orgs (new rows copy the template rows' orgs). Texts are not open licence: notes carry only
a few quoted words.
