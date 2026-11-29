# gf_07 registry back-fill report (D851), 2026-11-29

Scope: 95 rows of `rows.csv` over 40 `lit` papers (he2026 ... itoh2024). Every value was re-read at its locator in
`references/<paper_id>/text.md` (page renders for figure values: heermeier2025 p.19, heide2022 p.3, hoffman2019 p.8,
hu2022 p.6, hung2020 p.9, ikeda2020 p.3; her2022 has no cached renders and a garbled text layer, so its page 2 was
rendered from the cached PDF into the scratchpad for reading only).

Outputs: `components.csv` (89 copied rows unchanged + 2 new rows), `component_metrics.csv` (682 copied metric rows +
3 metrics of the new rows), `patch.yaml` (147 `add_metrics`). Validation on a scratchpad copy: patch 147 changes,
re-run 0 changes, `merge_component_staging.py --replace --dry-run` 0 errors (2 warnings from other batches).

Totals: 91 of 95 rows entered (150 new metric rows: 107 from rows, 43 marked "found during back-fill", incl. the
same value on sibling device rows); 4 rows not entered as separate rows (2 folded into another row, 2 skipped).

Metric ids below drop the `cmp_lit_` prefix; `*` = found during back-fill.

## Per paper

- he2026 (2254): wide_fov_metasurface-m7 focal length 1630 um (printed 1.63 mm design, derived). The 1.60 mm at 1575 nm is a
  set metasurface-reflector separation: not entered.
- heck2012 (293): taper_type1-m5, taper_type2-m4* back reflection > 41 dB (both types printed together).
- heermeier2025 (131, 6102, 6103): current aperture on all 15 MHCG design rows + population (1-9 um) + reference DBR group
  (2-5 um as printed; 6 um conflict kept in notes): double_dbr_reference-m4, p460_f68_phi5-m7, p490_f62_phi8-m9,
  p490_f62_phi9-m5, p490_f64_h313_phi5-m7, p490_f64_h322_phi3-m7, p520_f57_phi7-m6, p520_f58_phi6-m15, p520_f58_phi9-m5,
  p520_f59_phi6-m6, p520_f59_phi8-m6, p520_f59_phi9-m5, p520_f60_phi6-m7, p520_f61_phi4-m6, p520_f62_h329_phi9-m6,
  p520_f63_phi8-m6, mhcg_population-m11. Basis author_estimate: the per-row apertures are the authors' oxidation estimate
  (p.6 Sec. IV.A). J_th: p520_f59_phi8-m7 790 A/cm2 (Table I 0.79 kA/cm2, derived). 6103 (p.12 "as low as 0.78 kA/cm2",
  F = 58-59 % region, no device) folded into m7 as a conflict note (D417), not a separate row.
- heide2022 (3456, 3457): NEW component `cmp_lit_heide2022_photonic_lantern_6mode` (mode_converter.mdm_mux, platform empty
  per D422, fab empty) with m1 MDL 1.0-1.6 dB (Fig. 3(a), C band) and m2 1.05-1.1 dB at 1550.116 nm over ~2000 s
  (Fig. 3(b)), both extracted_from_figure with the p.2 lantern-vs-apparatus attribution caveat in notes. Note for the
  coordinator: the lit_188 audit (Q5) had recommended keeping this value out even after an mdl_db extension; entered
  because rows.csv marks it keep with the caveat.
- heim2025 (4419): ectl-m12 photon lifetime 2.3 ns, author_estimate (Supp. Note 5 formula), on the laser row as rows.csv says.
- helgason2021 (1511, 1512, 2816, 3943): device1_molecule-m10 D2 -3000 kHz, -m11 beta2 65 ps2/km, -m12 gamma 1.1;
  device2_molecule-m11 D2 -600 kHz, -m12* beta2 65, -m13* gamma 1.1. Correction vs report: the second D2 (-0.6 MHz) is
  device 2's Table S1 row, not a "second resonator".
- helgason2023 (2811, 2812, 3941): pm_device1-m14 beta2 -81, -m15 gamma 0.9; pm_device2-m14 beta2 -82, -m15* gamma 0.9.
- her2022 (5889, 5890): mems_tunable_dc-m4 25.8 pJ measured (0 -> 9 V), -m5 62 pJ author_estimate (14 V, V^2 scaling).
- herrerobermello2020 (1299-1303, 2198, 3862-3864, 4333, 5953): il_er_bw: tilt15_n400-m16 120 nm measured (ge, setup-limited),
  tilt7_n417-m7 130 nm simulated, tilt15_n400-m17* 130 nm simulated (air-gap design, Fig. 2(c)), tilt15_n400-m18 / -m19
  129 nm TE / 118 nm TM simulated (thickness +/-10 nm), tilt15_n395-m3 100 nm measured. Geometry on all four PBS rows
  (Table 1; the n395 / dc60 captions point to Table 1): n_periods N (400 / 395 / 417 / 400) and Nt 50*, fill factor 0.5
  (dc60: 0.6*), SWG period 220 nm, taper length 13 um. Ids: tilt15_n400-m20..m24, tilt15_n395-m4..m8, tilt7_n417-m8..m12,
  tilt15_n400_dc60-m4..m8.
- hiraki2017 (4231): awg-m13 PD wavelength shift < 0.1 nm.
- hoessbacher2014 (989, 5877, 5878): hybrid_wg-m6 confinement 39 % (field share in the 30 nm SiO2, simulated);
  memristor_l5-m12 6e7 pJ (60 uJ, 5 min at 2 V) and memristor_l20-m6 1000 pJ (1 nJ, 5 ms at 2 V), derived from the
  printed author values, statistic best ("as little as").
- hoffman2019 (226-228): lm_bfw100/200/300_design-m4 back reflection 44 / 35 / 42 dB (Table 1 worst case, simulated).
  Ref. [8] -41 dB in the same table is cited (rule 3): not entered.
- hosseini2009 (3792-3795): disk_r20-m18..m21 mode volume 352 / 470 / 515 / 670 (lambda/n)^3, TE1-TE4, simulated (FEM).
- hosseini2015 (1980): pzt_w30-m12 430000 pJ/bit (printed 430 nJ/bit, CV^2/2 author estimate, derived).
- hosseinnia2026 (5419): gfsm_apf_r340-m13 length 130 um (single-mode sections), -m14* 70 um (taper sections).
- hsu2025 (133): zn_sm_vcsel_850-m11 oxide aperture 5 um.
- hu2020 (1137, 1324, 2213): corrugation depth 50 nm and fill factor 0.5 on all five fabricated CDC rows (one p.2 design):
  p374-m21 / -m22, p370-m13* / -m14*, p376_filter-m8* / -m9*, p378-m13* / -m14*, p382-m13* / -m14*; switch_p376-m8
  extinction bandwidth 2.2 nm (> 15 dB both ports). Apodized design row not given corrugation depth (not stated for it).
- hu2022 (909, 910): cr_eo_comb-m9 132 nm (-70 dBm level), -m10 161 nm (level not stated, 63 mW pump).
- hu2025a (1447, 5893): euler_sbend-m9 intermode crosstalk > 30 dB (simulated, 1500-1600 nm); swx_switch_2x2-m36
  0.542 pJ (printed 542 fJ; corrected from the report's 0.54).
- huang2013 (5601, 5942): slot width ~10 nm on polarizer_w144_l1-m8, polarizer_w71_l1-m7*, active_wg_w144-m6*; taper length
  1 um on polarizer_w144_l1-m9, polarizer_w71_l1-m8*.
- huang2016 (3964, 3965): 4port-m11 0.35 nm measured, -m12* 0.55 nm simulated maximum; 6port-m7 0.25 nm (top ring),
  -m8* 0.35 nm (bottom ring), -m9* 0.35 nm predicted.
- huang2016b (3168): apd_w4_l30-m9 k about 0.05, author_estimate (sensitivity-curve comparison, assumed QE 70 %).
- huang2016c (3967-3969): ring_isolator_r35-m11 0.16 nm (+/-80 mA), -m12 0.36 nm (saturated), -m13 0.52 nm (simulated).
- huang2018 (3439-3442): triple_clad_pl_10mode-m5 < 4.5 dB back-to-back pair (abstract prints 4 dB: conflict note), -m6
  2 dB per lantern (author_estimate); triple_clad_pl_sim-m3 0.03 dB, double_clad_pl_sim-m3 0.7 dB (BPM).
- huang2019 (2352, 2353): edbr_kl0p375-m9 < 350 Hz2/Hz, raedbr_kl1-m6 < 170 Hz2/Hz (bound at the 20 MHz analyzer limit).
- huh2016 (509, 2266, 2267): tff_dmux_rosa-m12 0.5-dB bandwidth > 3 nm (all four lanes); collimating_lens_receptacle-m6
  700 um and focusing_array_lens_apd-m5 600 um focal length (design, author_estimate per contract v4).
- hulme2013 (6138): vernier_ring_laser-m14 2350 A/cm2 (100 C, 1360 um gain length).
- hulme2015 (2295): NEW component `cmp_lit_hulme2015_grin_lens` (micro_optics.integrated_lens, soi, on the fabricated PIC,
  D80e) with m1 focal length 473 um (calculated, simulated); the lens-based measurement failed (p.12), in notes.
- hung2020 (721, 1105): strip_cladmod_bragg_760-m6 Bragg wavelength about 1538 nm; Wg 30 nm corrugation on
  strip_cladmod_bragg_760-m7, strip_cladmod_bragg_570-m5*, swg_cladmod_bragg_d850-m6* (Wg printed for both designs). The
  d200 / d1050 SWG sweep rows: Wg not restated, not entered.
- hwang2023 (4134, 4135, 5284, 6362, 6363): lnos_pump_enhanced_sro-m15 idler 29 mW on-chip (+/- 3 mW in condition);
  -m16 round-trip loss 0.56 dB (printed ~12 %, -10 log10(1-0.12)); -m17 tuning range 1800 nm (1.5-3.3 um window, derived);
  -m18 1300 nm (single temperature 80 C). 4135 (abstract "> 25 mW") is the same result as 4134: not a separate row (notes).
- ibrahimi2021 (918): mll-m7 comb span 2.8 nm at 30 dB (abstract).
- ikeda2008 (5002, 5003): pecvd_sin_wg-m6 n 1.99 (SiN), -m7 n 1.46 (SiO2 cladding film), approx, wavelength not printed.
- ikeda2010 (1873, 1874): mems_delay_ps-m11 n_eff 1.1 (extracted from the measured 3.0 pi shift), -m12 1.17 (BPM).
- ikeda2020 (1131, 1132): cdc-m8 / -m9 corrugation depth 40 / 60 nm (dW1 / dW2, Gaussian-apodized maximum, pi-shifted
  sidewall gratings; per-sidewall reading in notes).
- iseghem2022 (6448-6450): lc_wg400g250-m10 0.02198, lc_wg450g250-m10 0.04987, lc_wg400g350-m10 0.0571 V cm (printed
  V.mm, /10). Correction vs report: liquid-crystal side-rail phase shifters, not MEMS.
- ishii2003 (2262): optobump_design-m5 Microlens 2 focal length about 780 um (simulated ray-trace optimum).
- isti2025 (5241): bto_ridge_wg-m8 sidewall rms roughness <= 2.5 nm (SEM / AFM).
- ito2019 (1949, 1950, 2909): lspcw_antenna-m11 emission rate 50-100 dB/cm (measured from the NFP, ~1.53 um), -m12 about
  100 dB/cm (design target, author_estimate), -m13 hole diameter 192 nm (design 2r).
- ito2022 (4528, 5947): symmetric_prs-m13 TM0 -> TE1 conversion 95 % (EME, L 700 um), -m14 taper length 700 um.
- itoh2024 (4940; 2912, 2913 skipped): reflectivity about 40 % of the Au p-electrode back reflector on pcsel_l200-m12 and,
  same process statement, on l100-m12*, l150-m12*, l300-m12*, l200_clad_p0/p60/p120/p180-m4*.

## Rows not entered

- 6103 heermeier2025 0.78 kA/cm2 (p.12): same "lowest J_th" claim as 6102 with a different printed digit; conflict note on
  p520_f59_phi8-m7 (D417).
- 4135 hwang2023 "> 25 mW" (abstract): the abstract form of the 29 +/- 3 mW result; noted on -m15.
- 2912 / 2913 itoh2024 hole diameters 135 / 79 nm (p.2, Fig. 1(b)): measured on a regrowth test cross-section made before the
  devices were fabricated, not tied to any device row (D159); a geometry-only test sample cannot be a component row (rule 9).
  The large holes are elliptical and the printed "diameter" axis is not stated.

## Corrections vs the earlier reports

helgason2021 1512 (device 2, not second resonator); hu2025a 5893 0.542 pJ (not 0.54); iseghem2022 6448-6450 liquid-crystal
actuation (not MEMS); heermeier2025 apertures are author estimates per row (p.6), entered per device rather than as one range.

## Seen, not entered (outside the rows' parameters)

- hu2025a p.44: varied-width crossing tolerance, width deviation +/-40 nm keeps excess loss 3-31 mdB and crosstalk < -35 dB
  (simulated) -> candidate `width_tolerance_nm` on vw_mmi_crossing.
- ito2022 p.4: conversion "almost insensitive" for a 200 nm width variation (simulated) -> `width_tolerance_nm` candidate
  (criterion not quantified).
- helgason2021 Table S1 D3/2pi 89 / 3 kHz: no registry parameter.

## Orgs

No new fab / facility orgs. New rows: heide2022 lantern fab empty (no fabrication statement); hulme2015 GRIN lens fab empty
(as the paper's other rows, D80b).
