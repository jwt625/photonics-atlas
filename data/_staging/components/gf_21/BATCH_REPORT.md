# gf_21 back-fill report (D851), 2026-11-29

Scope: 57 rows of `rows.csv` (28 sources: 26 `lit`, 2 `ofc2026`). Result: 54 rows entered (63 metric rows, incl. one row
per device where a rows.csv value covers several devices), 2 rows entered on new components, 1 row skipped; 3 new
components (6 metrics); 32 component notes rewritten (only the not-entered / no-parameter /
registry-gap sentences; org / fab / facility sentences unchanged). Extra values: 12 in `add_metrics` plus 4 on the new
components (16 in total).

Files: `components.csv` (42 touched merged rows unchanged + 3 new rows), `component_metrics.csv` (their current metrics +
6 new-component metrics), `patch.yaml` (`components:` notes, 75 `add_metrics`). Validation on a scratchpad copy: patch 107
changes, re-run 0 changes, `merge_component_staging.py --replace --dry-run` 0 errors (+45 components, +488 metrics; the
two WARN lines are guo2024a / ni2025b, outside this batch).

## Per paper

- zhang2026: amp_4mm-m9..m12 signal enhancement 13 / 10.89 dB (-15 dBm), 11 / 9.59 dB (-10 dBm), fiber-to-fiber, not loss
  corrected (5502-5505); m13 / m14 overlap with the TBY-Er film 70 % (1550 nm) / 75 % (980 nm), simulated, printed 0.70 /
  0.75 (954).
- zhang2026a: dfb4_soa_array-m38 6.2 pm/mA (DFB current, 100-300 mA), m39 1.6 pm/mA (SOA current, 50-200 mA); printed
  nm/mA x1000, derived (1475, 1476).
- zhang2026b: N = 40 on all three ASPDs (aspd_te0te1-m15, aspd_te2-m15, aspd_te3-m15; 3870). Extra (Table 1): N1 28 / 33 /
  14 (-m16), Nin 6 (te2-m17), Nin 8 (te3-m17), Nout 6 (te0te1-m17). Not entered: N2 (not defined in the text; for TE0/1
  N1 + N2 = 28 is not N = 40) and zero Nin / Nout sections. No notes change (notes do not call N a gap).
- zhang2026d: hex_mesh_7cell-m9 5.5 ps per gate, measured (linear regression over 4-46 gate delay lines) (2772).
- zhao2016a: mrr_fcw_fano-m18 101.3 dB/nm, measured, operating point not stated (5582); m19 226.5 dB/nm at V = 1.26 V,
  `simulated` (sentence starts 'numerical simulation shows'; Fig. 5(h) has no slope label) (5583).
- zhao2019: pbs_tapered_bent_dc-m17 gap 100 nm (2663), m18 coupling length 13.22 um as printed (1200), m19 R3 3 um (4880),
  m20 R4 7 um (4881). Note: R1 sin(theta_max) with the printed R1 20 um and theta_max 30 deg gives 10 um, not 13.22 um (in
  metric notes). Extra: m21 width_tolerance_nm -10..+20 nm (IL <= 1.5 dB, ER > 10 dB, simulated, p.5). R1 / R2 coupler
  radii not entered (coupler geometry, not the smallest bend).
- zhao2022: swg_mwc_3mode-m19 min feature 50 nm (lateral SWG gap and tip, design) (3586).
- zhao2025: sin_rib_opa_wg2_56cm-m6 beta2 -2.2 ps2/km fitted at 1551 nm, measured (D80a) (2804); m7 design -4 ps2/km,
  simulated, wavelength inferred (2805).
- zhao2025a: ppln_shg_7mm-m13 SH output 3.4 mW at 21.6 mW pump (4121).
- zhao2026a: no merged rows. NEW `cmp_lit_zhao2026a_fiber_tip_lens_85um` (micro_optics.facet_lens, polymer, fab empty)
  m1 focal length 300 um, design_target (2290). Extra, NEW `cmp_lit_zhao2026a_microlens_630um` (micro_optics.other, 630 um
  lens on fused silica) m1 effective focal length 2560 um (printed 2.56 mm, derived). Both rows had no performance
  parameter before (Strehl / RMS wavefront remain unregistered).
- zheng2017: fano_mrr_slm_fp-m7 SR ~252 dB/nm (0-0.9 mW), m8 179.4 dB/nm (1.8 mW) (5580, 5581). The metric notes of
  fano_mrr_slm_fp-m2 still say 'about 252 dB/nm (no parameter)'; left unchanged (component notes only in scope).
- zheng2023: pbs-m18 coupling length 25 um (1190), m19 gap 400 nm (2644), m20 arc radius 3 um (3544; same value already on
  bent_te_filter-m5, cross-noted). Width tolerance (+/-10, +/-20 nm, p.8) not entered: no criterion printed.
- zheng2026a: ta2o5_ring_r300-m9 surface rms roughness 0.46 nm (AFM, p.5; p.3 prints 0.47) (5204).
- zhou2020: hole_diameter_nm one row per photon-trapping device: pt_r500-m3 1000, pt_r600_d250-m5 1200, pt_r700_d250-m6
  1400, pt_r700_d60-m8 1400, pt_r800-m3 1600 nm (printed radii x2, derived) (2948, a 500-800 nm range in the report).
- zhou2022: polysi_overlay_gc-m23 groove width tolerance -60..+60 nm (CE > 80 %, simulated) (2075). Correction: 181 nm (Si)
  / 171 nm (poly-Si) are the minimum feature sizes imposed on the GA optimization by the PDK rule ('subject to ... to
  satisfy the design rule constraints imposed by the PDK', p.2), so they are entered as `min_feature_rule_nm` (m24, m25),
  not `min_feature_nm` (3593, 3594).
- zhou2022a: adc_te0_te1_mux-m7 gap 200 nm (2565; the sentence's ref. [17] is for the ADC scheme, the gap is this chip's).
- zhou2022c: metasurface_fourier_lens_steerer-m8 focal length 10 um, design_target (2260). No notes change.
- zhou2023: wbgc-m16 min_feature_nm 181 nm without qualifier (Sec. II and conclusion print 181 nm, present in periods 1 / 8 /
  11; the abstract says 'above 181 nm') (3591). Extra: m17 min_feature_rule_nm 181 nm (foundry rule set in the design).
- zhou2023a: triridge_wg_loss-m8 intermode crosstalk ~20 dB at 1539 nm, sym -> anti-sym over the whole device-2 spiral
  (1448). Locator corrected to text.md p.23-24 Supp. (the report's p.15 is the printed supplement page).
  mode_mux-m7 gap 300 nm (Fig. S2(a) label 0.3 um, checked on the render) (2601). multipass_aom-m5 3130 MHz (3461), m7 Q
  ~200, author_estimate (method not stated) (3478). Extra: aom-m6 simulated eigenfrequency 3240 MHz.
  SKIPPED 3462 (3.02 GHz): it is device 3, the isolator row `nonreciprocal.isolator`; mech_frequency_mhz is not allowed for
  nonreciprocal and there is no mode_converter row for device 3 (Table S1 only). Candidate for a class allowance.
- zhou2023b: opa_1x32-m17 power consumption < 0.33 W, author_estimate (arithmetic from 5.3 mW per pi not shown) (4574).
- zhou2024: NEW `cmp_lit_zhou2024_chirped_ppln_ipdfg` (frequency_converter.sfg_dfg, platform empty, fab empty) m1 MIR
  output 0.7 mW after the 2.4 um long-pass filter (4132); extra m2 comb span 1800 nm (2.4-4.2 um, lower edge set by the
  filter, derived), m3 length 25000 um, m4 width 15000 nm. The input-facet row (unchanged metrics) is copied only for its
  notes rewrite (the converter row now exists).
- zhu2025: swgsw_crossing-m12 RL > 20 dB (1500-1600 nm), m13 > 40 dB at 1552 nm; side_gratings-m14 > 18 dB, m15 ~35 dB at
  1560 nm; all simulated, TE (201-204). Slot G1 100 nm on both crossings (crossing-m14, side_gratings-m16; 5592); extra on
  slot_swgsw_converter-m7 (converter input slot). Converter notes unchanged (back_reflection_db still not allowed on
  mode_converter).
- zhuang2025: sil_laser-m8 13.4 Hz2/Hz (2361), dfb_free_running-m6 27273 Hz2/Hz (2362); white floors, one-sided (pi f0).
- zirngibl1996: mfl-m13 1.24 Gb/s (1575), mfl-m14 OSNR 30 dB, RBW not printed (4068), mfl-m15 amplifier section length
  1000 um (5411); amp_fp_bar-m3 DQE 26 % (1685). Not entered: threshold current density printed '1200 kA/cm2'
  (implausible as printed; kept in notes).
- zou2014: lcbg-m9 group-delay ripple ~15 ps peak to peak, simulated (2789).
- zou2015: uniform_si_gr-m11 200 pm/nm, apodized_si_gr890-m11 350 pm/nm (4 / 7 nm per 20 nm, derived) (755);
  uniform_si_substrate-m2 box_thickness_um 1.62 um (H_SiO2 optimum) (2538).
- ofc2026:M1G.3: qd_dfb_memristor-m11 22.5 pm/mA (1468), m12 234 A/cm2 at 25 C (6084). Extra: m13 QD confinement factor
  13 %, simulated; active_passive_transition-m2 residual reflection ~38 dB, simulated (back_reflection_db now allows
  waveguide_platform).
- ofc2026:Th1D.6: gesilica_ring_d1p5mm-m14 photon lifetime 227 ns, ring-down (4418). No notes change.

## For the coordinator

1. Key change: zhou2022 3593 / 3594 entered as `min_feature_rule_nm` (imposed PDK rule), not `min_feature_nm`.
2. 3462 skipped (device 3 isolator, class not allowed); a `mech_frequency_mhz` allowance for nonreciprocal would take it.
3. New components: cmp_lit_zhao2026a_fiber_tip_lens_85um, cmp_lit_zhao2026a_microlens_630um,
   cmp_lit_zhou2024_chirped_ppln_ipdfg (fab empty; no missing orgs).
