# gf_01 registry back-fill report (D851), 2026-11-29

Input: `rows.csv`, 99 skipped values from 40 sources (38 lit, eo:lin2026a, eo:song2026). Every value was re-checked in the
source text and, for figure or table values, in the page renders. Metric ids below drop the `cmp_lit_` prefix.

## Totals

- rows.csv: 99 rows; 95 entered, 4 not entered as separate rows (2583, 3587 folded into the condition / notes of an
  entered row; 1983, 1984 skipped).
- `patch.yaml`: 124 add_metrics on 70 copied components (components.csv / component_metrics.csv hold those 70 rows
  unchanged with all their current metrics).
- New components (rows written directly to components.csv / component_metrics.csv, 12 metrics): 8.
- Extra values found during back-fill: 8 metrics (a2017, agazzi2010, akhlaghi2015 x2, alboresmejia2010, ashida2018,
  bauters2013 x2), plus 3 `length_um` rows that define the new acoleyen2011 design rows.
- Validation on a scratchpad copy: patch 124 changes, re-run 0 changes; `merge_component_staging.py --replace
  --dry-run`: 0 errors (two pre-existing duplicate warnings on other sources).

## New components

| component_id | why |
|---|---|
| cmp_lit_abdulla2011_mems_racetrack_ring_60um | 60 um cantilever pull-in 4.8-4.9 V (row 4708) is a sibling cantilever length, not the 40 um row |
| cmp_lit_acoleyen2011_nems_slot_ps_15um_design / _20um_design / _25um_design | VpiL of the model lengths 15 / 20 / 25 um (rows 6455-6457); only the 9 um slot was fabricated; row_kind design |
| cmp_lit_babic1995_vcsel_20um, cmp_lit_babic1995_vcsel_60um | lowest CW (20 um) / pulsed (60 um) threshold current densities (rows 6110, 6111) |
| cmp_lit_babic1995_vcsel_12um | highest CW temperature 33 C on two 12 um devices (row 3411) |
| cmp_lit_barwicz2018_vgroove_fiber_selfalign_mc | fiber_interface.v_groove design row for the Fig. 1 Monte Carlo residual misalignment (rows 4500, 4501) |

## Per paper

- a2013: gap 0.3 um -> 300 nm (adc_mode_mux_4ch_tm-m15, row 2573).
- a2017: wig1 = wig2 120 nm (m63, 2582); wig0 900 nm stages #3-#5 from Table 1 (m64, 2584); wig3 1200 nm (m66, 2585;
  correction: Table 1 prints 1.2 um for every stage, not only #5). Row 2583 (0.5 um, p.4 text for stage #5) conflicts
  with Table 1 (0.9 um): kept in the m64 notes as printed (D417 precedent), no separate row. Extra: wig0 500 nm stages
  #1-#2 (m65).
- aamer2012: splitter gap 300 nm (dc_pol_splitter-m3, 2638); PCE > 82.2 % derived from > -0.85 dB, normalized to the
  total output per Eq. (1), 1545-1575 nm from the Fig. 5 axis (rotator_25um-m8, 4520).
- abdulla2011: pull-in 9.2 V on the 40 um row (mems_racetrack_ring-m16, 4707); 60 um cantilever 4.8-4.9 V on the new
  60 um row (4708).
- abediasl2015: sidewall roughness 7.5 nm, author_estimate (si_wg-m4, 5237); printed as a 'variance' in nm, entered as
  rms sigma (noted).
- acoleyen2011: pull-in >= 18 V, simulated, 9 um slot (nems_slot_ps_9um-m9, 4703); VpiL 96 / 68 / 52.5 V um ->
  0.0096 / 0.0068 / 0.00525 V cm on the three new design rows (6455-6457).
- acoleyen2012: Q_gas 7, simulated (m11, 3482; printed 'only 7', no approx); pull-in ~34 V fixed / ~15 V hinged,
  simulated (m12, m13; 4704, 4705).
- adya2024: switching energies nJ -> pJ: 10 nm GST RESET 108350 / SET 4.07e6 (gst_pin_8um_10nm-m3, m4; 5860, 5862);
  12.5 nm GST RESET 103000 / SET 3.38e6 (gst_pin_8um_12p5nm-m7, m8; 5861, 5863).
- agazzi2010: confinement > 80 %, simulated (amp_13p5mm-m12, 963); misalignment excess loss 0.2 dB at 0.5 um, simulated,
  per_component (inverse_taper-m11, 3658); signal enhancement 7.2 dB measured (m13, 5515) and Fig. 5 reads 5.3 / 2.45 /
  6.4 dB (m14-m16; 5516-5518). Corrections: figure reads entered at +/- 0.1 dB precision (report 5.28 / 6.39). Extra:
  10 uW signal 7.1 dB (m17, Fig. 5(b)).
- ahmmed2020: core separation D 4.70 / 3.58 um -> gap 4700 / 3580 nm (te2_pass_filter_3mode-m25,
  te3_pass_filter_4mode-m31; 2602, 2603). Read as edge-to-edge: centre-to-centre would overlap the printed core widths.
- akca2018: effective index 1.55, BPM, TE (wg_sin_rib_2um-m7, 1894), 1550 nm inferred.
- akhlaghi2015: absorbed fraction 92.8 % from the passive reference structure (tw_snspd_l57p2-m5, 18). Extra: linear-fit
  91.7 % (m6) and design 90 % simulated (m7).
- akin2024: SH output 0.08 mW on-chip (pm_meander_wg_1p6mm-m7, 4112); phase-matching tuning range 12.7 nm (m8, 6357).
- akiyama2005: facet angle 8 deg, design (qd_soa_6p15mm-m10, 2095).
- alboresmejia2010: OSNR 23.0 dB worst path I1 -> O2 and 39.5 dB best path I3 -> O1, RBW 0.06 nm (soa_crossbar_4x4-m19,
  m20; 4090). Extra: > 37 dB for five paths (m21).
- alloush2021: RF linewidth 70.75 kHz PML Lorentzian (mll_946mhz-m15, 5119); < 1 Hz HML, RF-source / 1 Hz RBW limited
  (m16, 5120).
- anthony2019: alpha_sum 0.03 /um -> 1303 dB/cm, 1900 nm (ge_pin_l50-m12, 36); fit over an L_DET series (noted);
  alpha_Ge 0.0017 /um not entered (material value of Ge alone).
- arafat2024: absorbed fraction ~25 %, author_estimate (attribution of the measured 28 % drop) (ingaas_qw_pd-m6, 7).
- arianfard2020: group delay ~18 ps, simulated, Fig. 10(b) read (zigzag_mcslr_bpf-m4, 2774); Fano SR 389 dB/nm on the
  parallel MC-SLR Fano row (parallel_mcslr_fano-m4, 5584; correction: that row is resonator.other, report said wdm.other).
- asano2017: hole diameter 220 nm (r 110 nm) (hetero_nanocavity-m20, 2960); mode volume 1.4 (lambda/n)^3 simulated (m21,
  3778); photon lifetime 9.2 ns (m22, 4422); Q_abs ~1.72e7 = 1 / 5.8e-8, author_estimate, mean of 8 (m23, 4779).
- ashida2017: hole diameter 210 nm on the heterostructure nanocavity only (hetero_nanocavity-m12, 2950); the radius is
  not stated for the L3 drop filter, so no row there (report said both rows).
- ashida2018: hole diameter ~226 nm, SEM (phc_dh_nanocavity-m17, 2953). Extra: Table II range 226.8-237.2 nm, 9 chips
  (m18).
- asch2025: 10 dB for 1 um extra vertical distance, simulated, per_interface (flipchip_taper-m10, 3647).
- atsumi2018: far-field FWHM ~14 deg and 1/e2 23 deg (elephant_coupler_7um-m3, m4; 331, 332); 0.5-dB bandwidth > 150 nm
  loopback (elephant_coupler_9um-m9, 499). Simulated 420 nm 0.5-dB bandwidth (p.2-3) belongs to the design coupler, not
  the 9 um device; no design row exists for it, not entered.
- auth2019: RF linewidth 400 Hz / 520 kHz / 4 kHz at the three Table 2 bias points (qd_mll_9p4ghz-m20-m22; 5125-5127);
  RF SNR 59 dB (m23, 5092).
- ayan2023: gamma 0.6-0.8 /W/m fitted (author_estimate, assumed 4 dB/m loss) and 0.75 /W/m calculated, entered on each
  of the four 2.5 um length-series rows (w2p5_l0p5m / l1m / l1p5m / l2m, m6 and m7; 3939, 3940).
- babic1995: J_th 2500 A/cm2 CW (new vcsel_20um, 6110), 1400 A/cm2 pulsed (new vcsel_60um, 6111); max CW temperature
  306.15 K (new vcsel_12um, 3411).
- babichev2025: alpha_i 8 / 6 / 10 /cm and eta_i 54 / 53 / 43 % (ba_sl1 / sl2 / sl3, m4 / m5; 3115-3117, 3136-3138);
  basis measured (standard cavity-length fit, D80a) with the assumed R = 0.32 in condition.
- badri2019: back-reflection > 12 dB C band (mfe_slot_crossing_3x3-m16, 219), >= 7 dB O-band worst case (m17, 220),
  13.0 dB simple intersection (simple_slot_intersection_3x3-m6, 221); min feature 18 nm (m18, 3588). Row 3587 (35 nm)
  is the inner-layer width, not the device's smallest feature: in the m18 condition, no row.
- baghban2017: Delta w 50 / 75 / 100 / 125 nm as sidewall corrugation depth on all 12 grating rows (rect L_B 252.5,
  sin L_B 252.5 and 505; 1106-1109). w(x) = w0 + Delta w f(x), |f| <= 1, symmetric sidewalls: Delta w per sidewall,
  as Fig. 5 draws it.
- baghdadi2021: mechanical Q 0.72 from the step response (dual_slot_noem_ps-m13, 3479).
- bai2023: simulated crosstalk ranges over 1500-1600 nm read off Fig. 4(e)/(f): parabolic TE 34.7-35.3 dB, TM
  29.9-32.3 dB (parabolic_wedge_taper-m4, m5; 1440, 1441); linear TE 28.0-28.7 dB, TM 25.5-26.0 dB
  (linear_wedge_taper-m3, m4; 1442, 1443). Correction: parabolic TM is not flat at ~32 dB but falls to ~30 dB at 1600 nm.
- bakonyi2003: PDG >= 20 dB (qd_soa_2p4mm-m6, 4245).
- barazani2023: pull-in 68 V wafer A, 62-64 V wafer B (mems_switch_1x4-m21, m22; 4712, 4713).
- barbarin2006: confinement 28 % author_estimate (origin not stated) (ring_mll_sa40-m20, 977); facet angle 7 deg (m21,
  2103); RF peak 50 dB over the noise floor, RBW 200 kHz (m22, 5090); RF linewidth < 400 kHz at -3 dB, RBW 16 kHz (m23,
  5121).
- barwicz2017: Fig. 3 labelled design widths, extracted_from_figure: coupler rod 120 nm on metamaterial_coupler-m5;
  tapered-up rod 210, hybrid rod 160, hybrid bridge 120, solid waveguide 400 nm on the four design-feature-size converters
  (mm_converter_62p5um / 125um / 250um / 500um; 5836, 5837, 5838, 5840). Not on the reduced-feature-size rows (their
  widths are not printed). The 400 nm rod period (Fig. 3(a)-(b)) is not entered: subwavelength_period_nm is not
  allowed for mode_converter / chip_chip_coupler.
- barwicz2018: 3 sigma < 1.3 um and < 1 um -> std < 0.433 / < 0.333 um, derived (parameter rule: 3 sigma / 3), on the
  new V-groove design row (4500, 4501). Note for the coordinator: rows.csv ruling said basis simulated; the D851
  definition makes the /3 conversion derived, so the Monte Carlo origin is in notes.
- bauters2013: IL-ER bandwidth ~180 nm simulated (sn100_sbend_2p8um-m6, 1264); min bend radius 9800 um on
  sn40_8sbend_4um-m6, sn40_8sbend_5um-m6, sn40_spiral_1m-m5 (4871) and 28000 um on sn40_sbend28_3p5um-m7 (4872).
  Extra: 1000 um on sn100_thinclad_sbend-m2 and (approx) sn100_sbend_2p8um-m7 (p.7).
- eo:lin2026a: surface roughness 0.2 nm RMS, AFM 5 x 5 um2 (cmp_lin2026a_lt_waveguide-m2, 5228).
- eo:song2026: rows 1983, 1984 skipped. The 0.76 | 0.49 pJ/b 'Thermal' values are in the Fig. 23.1.6 comparison table
  (p.3; text p.2), not Fig. 23.1.5, and they are the TX + RX ring-heater total of the link (0.76 measured with the bench
  laser; 0.49 estimated from the heater efficiency, 3 sigma ring and modelled laser variation). A sum over two ring
  types per link, with the TX rings being modulators (EO atlas), is a link-level total that the energy_pj_per_bit
  definition excludes; there is no single-device value. Coordinator may overrule (rows.csv ruling 3 said keep).

## Judgment calls for the coordinator

1. eo:song2026 1983 / 1984 skipped (see above).
2. barwicz2018 placement_error basis derived (definition) vs the rows.csv 'simulated' ruling; inputs of Fig. 1(b)
   re-use the authors' ref. [11] tolerance assumptions (fiber datasheet specifications), Fig. 1(c) is this paper's own
   halving. If D259 / rule 3 is read strictly, m1 (Fig. 1(b)) could be dropped.
3. babichev2025 alpha_i / eta_i basis measured although the mirror loss uses an assumed R = 0.32 (definition puts the
   assumed reflectivity in condition); author_estimate is the alternative.
4. ayan2023 gamma entered on all four length-series rows (one printed value for the series; asch2025 precedent).
5. asano2017 q_absorption author_estimate rather than derived: the 1/x conversion is exact, but the input rests on the
   stated no-absorption-fluctuation assumption.
6. New component rows for sibling devices (abdulla2011 60 um, babic1995 12 / 20 / 60 um, acoleyen2011 design lengths,
   barwicz2018 V-groove Monte Carlo).

No missing orgs (new rows copy the fab / facility of their sibling rows or leave them empty for design rows).
