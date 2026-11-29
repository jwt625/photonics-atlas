# gf_13 back-fill report (D851), 2026-11-29

Batch: registry back-fill of 98 skipped values (rows.csv) from 40 lit papers (papatryfonos2014 .. roelkens2006a).
Result: 97 rows entered, 1 skipped. 151 `add_metrics` on 90 existing components (incl. 12 values found during the
back-fill), 4 new component rows with 11 metric rows (in components.csv / component_metrics.csv), 87 component notes
rewritten in `patch.yaml` (only the sentences that said a now-entered value was not entered / had no parameter / was a
registry gap; a few rewritten sentences also point to the new sibling rows).
Validation (scratch copy): patch 238 changes, re-run 0 changes; `merge_component_staging.py --replace --dry-run` 0 errors
(+103 components, +969 metrics; the 2 duplicate warnings are on guo2024a / ni2025b rows, not in this batch).

## Per paper

**papatryfonos2014** - row 3124 (internal loss 18 cm-1) **skipped**: p.1 states it for 'the 1.9 and 2 um lasers' of
the study (100 um broad-area and 2.5 um ridge lasers both reported), device type and extraction method not stated;
D159 (sample identity). Notes left unchanged.

**paredes2021** - tapered_adc_two_mode_mdm_link-m16 gap_nm 100 (r2610; p.5 Sec. 3).

**park2007a** - iii_v_taper-m10 back_reflection_db 32.2 ge (r295; -10 log10 6e-4). r296 (~5e-3, non-tapered 7 deg tilted
junction): a separate fabricated design, **new component** `cmp_lit_park2007a_tilted_junction_7deg`
(waveguide_platform.transition, -m1 back_reflection_db 23.0 approx, derived). Band cl_band inferred (ASE band).

**park2007b** - hybrid_soa-m13 confinement_factor_pct 3.4 simulated (r966; p.1 / p.2); extra: -m14 73.8 % overlap with
the Si waveguide (p.1, found).

**pathak2012** - 2d_gc_focusing-m9 hole_diameter_nm 390 (r2904); -m10 misalignment_excess_loss_db 2 at 4 um offset,
per_coupler, 1550 nm (r3650; locator p.6 Sec. 4 / Fig. 5, report had none). poldiv_awg-m16 pd_wavelength_shift_nm
0.028-0.12 range over 16 channels (r4229 + r4230 as one range row, same convention as the PDL row m6).

**peng2024** - double_mrr_apd-m23 ionization_coefficient_ratio 0.28 (r3164); -m24 / -m25 data_rate_gbps 92 NRZ / 160 PAM4
(r1584 / r1585; p.8-9 Sec. Eye diagrams, Fig. 5(b)). 1.28 Tb/s aggregate not entered (aggregate, parameter definition).

**perezgalacho2017** - sidewall_corrugation_depth_nm W = 150 nm on all four filter rows (r1115; Fig. 2 shows W as the
per-side tooth height); extra: W1 = W + dW (155 / 155 / 160 / 165 nm, derived) on each row (found).

**pernice2012** - sspd_l20_w100-m11 absorbed_fraction_pct > 97 (r12; printed '>97%', cached text '497%' garbled);
nep_w_per_rthz best (derived, on_chip) and system (author_estimate, fiber) on the four Table 1 devices (r3894-r3901):
l40_w70-m10/m11, l30_w85-m10/m11, l30_w100-m10/m11, l20_w100-m12/m13.

**pernice2012a** - nir_ring_g1000-m9 surface_roughness_rms_nm 1.2 (mean) and -m10 sidewall_roughness_rms_nm 3.5 (r5217 /
r5218; p.6). Process-level AFM of 'the 1550 nm resonator' waveguide (ring not identified): entered once on the headline
ring, cross-note on the other 7 NIR ring rows (judgment call; alternative would be one row per ring).

**pfeiffer2018** - ring_w2um_wafer3_reflow-m5 sidewall_roughness_rms_nm 0.18 (r5243; recess sidewall after reflow, AFM;
rows.csv class waveguide_platform.straight, no waveguide row exists, resonator allowed). r3210 / r3211 (kappa_abs of the
1.5 um wide wafer-3 rings, which had no row): **new component** `cmp_lit_pfeiffer2018_ring_w1p5um_wafer3_reflow`
(-m1 kappa_absorption_mhz le 20 at 1500-1540 nm, -m2 ~9 at the range border, both author_estimate as they rest on
simulated thermal-resistance limits; -m3 width 1500, -m4 radius ~230, -m5 FSR 100).

**piggott2020** - min_feature_rule_nm 90 (minimum-gap optimizer constraint) on mode_mux-m9, wdm_3ch-m15, dc_2x2-m6 (r3617).
Correction: rows.csv names splitter.other, but the 1x3 splitter has no minimum gap (only 100 nm curvature); the 90 nm gap
constraint is printed for the mode mux (p.5), the demux (p.8) and the directional coupler (p.8-9). The 40 nm process
capability (p.13) is cited (ref. 31): not entered.

**pintus2013** - nonreciprocal_shift_nm on all 12 circulator design rows (simulated cross-section property): TE Ce:YIG
0.292 (r3971; six rows), TM Ce:YIG 0.325 (r3972; three rows), TE BiCeIG > 0.8 (r3973; three rows; p.11 says 'as large as').

**pintus2017** - r3956 (0.302 nm at I1 = 200 mA) belongs to the 230 nm gap sibling, not the 200 nm row: **new component**
`cmp_lit_pintus2017_cascaded_ring_isolator_r20_g230` (-m1 nonreciprocal_shift_nm 0.302, derived, 1460.54 nm). Fig. 6
(0.32 nm at 140 mA) not entered: device not identified (single ring of Sec. II, possibly the authors' earlier [25]).

**pita2021** - dual_pol_2d_gc_mcf-m22 min_feature_rule_nm 100 (r3602; e-beam minimal feature p.3, PDK constraint p.2).

**porcel2017** - sin_shg_w0p9_l36-m6 output_power_mw 0.053 (r4138).

**pospischil2013** - bilayer_l24-m7 absorbed_fraction_pct ~44 simulated (r11).

**poulsen2025** - mmi_strip_slot-m5 slot_width_nm 200 (r2593); phc_slot_mems_tuner-m7 hole_diameter_nm 325 (r2917),
-m8 vpi_l_v_cm 0.002013 (r6453; 20.13 V um, MEMS, not EO).

**poulton2018** - opa_512-m8 / -m9 power_consumption_w < 0.001 total and < 2e-6 per phase shifter (r4571 / r4572).

**poulton2019** - opa_512-m7 power_consumption_w < 0.001 (r4566); -m8 directionality_pct > 90 author_estimate
(approximate, from fringe depth, r1737), -m9 > 93 simulated (r1738).

**poulton2022** - opa_8192-m13 power_consumption_w 2.5 (r4561; author_estimate, extrapolated from one die); extra:
-m14 0.3 W per die (measured), -m15 3e-4 W per DAC (found).

**poulvellarie2021** - ingap_type2_shg-m9 center_wavelength_nm 1536 measured (r709); extra -m10 1536 simulated
(predicted, p.3 Fig. 2, found); -m11 output_power_mw 0.0018 (r4136). Correction: Fig. 4 peak reads about 1.75-1.8 uW,
the report had ~2 uW.

**primiani2019** - bragg_11th_4mm-m11 center_wavelength_nm 1543.93 (r730, Fig. 3 read); extra: -m12 1543.22 at 20 C and
-m13 1544.70 at 120 C (Fig. 4 tuning law, found).

**priyadarshini2024** - dbr_mirror_n61_wm1p5-m15 center_wavelength_nm 1560.56 (r736), dbr_mirror_n61_wm1p0-m8 1553.34
(r737); effective_index 2.69 (wm1p0-m9) / 2.71 (wm1p5-m16) (r1880). Correction: r1880 was filed as resonator.bragg; the
printed average effective index belongs to the mirror (reflector) rows.

**prost2019** - ge_strip_wg-m5 effective_index 3.89 TM at 4.6 um (r1868; filed as grating emitter, value is the strip
waveguide's mode index).

**pruessner2016** - es_bridge_family-m10 delta_neff > 0.02 (r1646, derived from phase); extra -m11 ~0.1 simulated
(Fig. 1(c), found); es_bridge_l75-m10 mech_q 103 (r3484).

**pruessner2024** - gap_nm (vertical SiO2 spacer, Table 1): wafer_a_75um-m8 50 (r2641), wafer_d_225um-m5 and
wafer_d_300um-m6 100 (r2642). layer2_thickness_nm still not allowed for polarization (SN thickness stays in notes).

**puckett2021** - uhq_ring-m22 kappa_absorption_mhz 0.051 (r3208), -m23 q_absorption 3.4e9 (r4781; locator p.7, report
p.8), -m24 / -m25 photon_lifetime_ns 181 / 149 (r4423 / r4424); uhq_ring_control-m16 photon_lifetime_ns 44.4 (r4425).

**purnawirman2017** - dps_dfb_lps4mm-m11 confinement_factor_pct > 85 at 950-2000 nm (r973; shared waveguide design,
entered once on the best device); optical_slope_efficiency_pct (author_estimate, on-chip): qps_1536-m9 0.3 (r5555),
qps_1566-m10 and qps_1596-m9 0.6 (r5556; printed for both), lps4mm-m12 2.9 (r5557), lps2mm-m6 1.8 (r5558).

**qiu2017** - adf_te1_w1200-m11 sidewall_corrugation_depth_nm 100 (r1141; D on one sidewall, anti-symmetric), -m12
fill_factor 0.5 (r2219); adiabatic_coupler_pair-m5 gap_nm 200 (r2604).

**qiu2018** - sidewall_corrugation_depth_nm dWA / dWB on all seven contra-DC rows (r1138 / r1139 as per-device values):
cdc_a 20 / 35, cdc_b 20 / 40, cdc_c 20 / 40, design1 20 / 40, design2 30 / 50, design3 20 / 40, dual_stage 20 / 40
(dW drawn on one sidewall in Fig. 1(a)).

**qiu2026** - wbg_pair-m4 center_wavelength_nm ~1557 (r729; design statement, author_estimate); mamyshev_mll-m16
phase_noise_dbc_per_hz -134 at 10 kHz (r4371, confirmed p.5, scaled from the 6th harmonic: derived), -m17
rf_linewidth_hz 1.2e-5 (r5105), -m18..m21 pulse_energy_pj 1040 / 1050 / 397 / 347 on-chip (r4727-r4730).

**qu2024** - confinement_factor_pct (GO mode overlap) opa_go1_l1p4mm-m7 0.07 / opa_go2_l1p4mm-m7 0.15 (r3731 / r3732);
nonlinear_gamma_per_w_m opa_go0-m5 1.11 (r3934), go1-m8 16.1 and go2-m8 30.3 (r3935 / r3936; multiples x 1.11, derived).

**quack2019** - air_oxide_transition-m7 back_reflection_db ~37 at 1550 nm simulated (r287); -m8 33-45 dB over
1530-1565 nm (r288; Fig. 6(b) read, report had 33-46).

**radulaski2018** - hole_diameter_nm (radius x2): perturbed_cavity_bus-m9 140 (r2951), l3_cavity_heater_tuned-m7 110
(r2952; 'hole radius a = 55 nm' read as a radius, symbol misprint noted).

**ramirez2022** - sbg_dfb_laser-m24 threshold_current_density_a_per_cm2 1650 (r6089).

**reniers2019** - hole_diameter_nm x / y per Table I on the 7 fabricated 700 nm mirrors (270 / 180, r2921) and the 4
400 nm designs (173 / 248, r2922): 22 rows.

**riedhauser2025** - bto_ring_r100-m15 kappa_absorption_mhz median 55 (r3209), extra -m16 range 48-139 (Table S5, found),
-m17 q_absorption 3.8e6 (r4787); author_estimate (FEM dT/dP_abs and V_eff), as the existing absorption-loss row.

**riemensberger2012** - ring_r301_hfo2-m8 d2_khz 350 TM11 (r1517), -m9 490 TE11 (r1519). r1518 (340 kHz TE11) and r1520
(-180 kHz TM11) are uncoated values: **new component** `cmp_lit_riemensberger2012_ring_r301_uncoated` (-m1 340, -m2 -180,
-m3 radius 301, -m4 core 750). Whether the TE11 340 kHz ring is the same ring before coating is not stated (notes).

**riemensberger2020** - soliton_comb_99ghz-m6 chirp_nonlinearity_pct < 0.2 (r845); ring_99ghz-m8 d2_khz 1130 (r1497;
author_estimate, method not stated).

**roelkens2006a** - fp_laser_l500-m6 threshold_current_density_a_per_cm2 10400 (r6140).

## For the coordinator

- New component rows (4): cmp_lit_park2007a_tilted_junction_7deg, cmp_lit_pfeiffer2018_ring_w1p5um_wafer3_reflow,
  cmp_lit_pintus2017_cascaded_ring_isolator_r20_g230, cmp_lit_riemensberger2012_ring_r301_uncoated.
- Judgment calls: pernice2012a AFM roughness and purnawirman2017 confinement entered once on a headline row with
  cross-notes (process / shared-design values); pintus2013 split entered on every design row (cross-section property).
- Same D851 parameters seen in these papers on other pages (not entered, outside the same-page rule): riedhauser2025
  simulated TE00 confinement in BaTiO3 63 % and n_eff 1.67 (p.2, p.12); riemensberger2012 measured D2 of the 24 / 37 / 50
  um rings (Fig. 4(c) / (f), population rows); ramirez2022 simulated confinement factors (notes).
- Still registry gaps: layer2_thickness_nm on polarization (pruessner2024 SN 150 / 220 nm); internal_loss_per_cm needs a
  device row for papatryfonos2014 (D159, skipped).
- No orgs missing beyond those already reported for these papers.
