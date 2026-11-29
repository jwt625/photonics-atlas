# gf_08 registry back-fill (D851), 2026-11-29

Input: `rows.csv` (108 skipped values, 40 `lit` papers). Every value re-read at its locator in `references/<id>/text.md`
(renders read: izumisawa2026 p.6, jeong2020 p.2, jiang2021 p.3, johnson2020 p.4, juodawlkis2009 p.1, kim2004 p.2).

Result: 106 of 108 rows entered, 2 skipped. 135 metric rows: 129 `add_metrics` on 79 existing components
(`patch.yaml`) + 6 metrics on 5 new components (`components.csv` / `component_metrics.csv`); 11 of the 135 found
during back-fill. Split rows: 6227 (X / Y), 1458 (one row per launched mode), 4927 / 4928 (one row per coating
value), 4507 / 4508 (mean / std), 4489 (two statements), 2961 (two printed radii), 2962 / 3597 / 1364 / 4502 (one
row per component). Unit conversions (kHz, mm, nm, nJ, kA/cm2, C, pW) are `derived` with the printed value in notes,
except where the number rests on a calculation or an unstated origin (`author_estimate`).

Validation on a scratch copy: patch 129 changes, re-run 0 changes; `merge_component_staging.py --replace --dry-run`
0 errors (+84 components, +874 metrics; one WARN: jiang2018b_arc90_r45 m9 / m10 both 5 dB, differ by launched mode).

## Per paper (metric ids without the `cmp_lit_` prefix)

- izumisawa2026: adc_mode_mux-m10 / m11 gap 210 / 190 nm (Fig. 8(a) labels at the two ends of the tapered coupler,
  `extracted_from_figure`); spl0_slotted_mmi-m25 slot 400 nm. Correction: ws = 0.4 um is printed on p.4 Sec. III
  (not p.3); slot medium is a high-index SWG region (in condition).
- jafarlou2026: cpmll-m11 / m12 (30 / 90 %), cmll2-m10 / m11 (10 / 90 %) facet coatings (`design_target`; which
  facet carries which value not stated); cpmll-m13 3.5 kHz (best), cmll2-m12 47 kHz RF linewidth. Correction: the
  report swapped figures (Fig. 5 is the CMLL-2 map, Fig. 6 the CPMLL map).
- javid2021: new row `javid2021_ppln_spdc_waveguide` (frequency_converter.other, lnoi_rib, facility CNF as on the
  facet row, fab empty) with m1 770.4 nm (pump giving the widest SPDC spectrum) and m2 1540.8 nm (spectrum centre).
- jeong2020: pd_demux_16ch_cband-m28 effective (printed 'equivalent') index 2.3343 (Table I, `author_estimate`),
  m29 TE / TM grid shift < 0.1 nm.
- ji2017: ring_10um_wide-m11 ring-down lifetime 25.6 ns (TM); ring_p2_new_etch-m8 0.38 nm (pre-CMP) and
  ring_p4_full-m11 0.08 nm (post-CMP) film AFM roughness (film-level, notes; p3 also CMP, not duplicated).
- ji2020: kerr_comb-m3 comb span 943 nm (2040 - 1097, level not stated).
- ji2022a: euler_p1-m9 34.9, partial_euler_p06-m7 32.0, circular_p0-m7 34.2 kHz (D2/2pi, Fig. 3(a)/(c)/(e)).
- ji2024: D2 w1p7-m4 45.86, w2p0-m4 25.26, w2p3-m4 -6.277, w2p6-m16 -43.47 kHz; kappa_abs on w2p3-m5..m9 (7.9 / 8 /
  6.2 / 4 / 3.6 MHz at the five printed probe wavelengths; the Supp. S3 ring is 720 x 2300 nm); roughness w2p6-m17
  0.3 nm. Extra: w2p3-m10 0.25 nm (AFM, p.18), w2p6-m18 / m19 SiO2 test-film 2.29 / 0.76 nm (p.16 Fig. S2(e)-(f)).
  Correction: Supp. pages are p.16-18; Fig. S3 values are on p.17.
- ji2026: edwl-m22 125 C -> 398.15 K (highest temperature shown, no qualifier: a higher limit is not reported),
  m23 slope about 24 % (on-chip pump and output).
- jia2014: s6-m21 / m22 (X / Y, > +/-3.5 um), s5-m6 / m7 (1.3 / 1.1 um), ssc_si-m7 / m8 (about 3.5 / 3 um).
- jiang2018b: euler_sbend-m6 > 20 dB (measured bound), euler90-m6 > 25 dB (FDTD), arc90_r45-m9..m12 5 / 5 / 10 /
  12 dB (one per launched mode), euler90-m7 Reff 45 um. Extra: euler_sbend-m7 Reff 45 um.
- jiang2020: zipper_cryo-m3 / m4 Qm 18 (air) / about 1000 (5 mbar), zipper_l22_tether-m2 slot 210 nm,
  zipper_cryo-m5 slot about 100 nm. Extra: zipper_l15_tether-m10 Qm about 20 (p.5). App. D2 device taken as the
  App. D1 device (same cryostat, 'the bender-zipper cavity'); noted.
- jiang2021: twc_mode_mux_demux_link-m22 gap 200 nm. Extra: bswg_adc_mode_splitter-m12 gap 200 nm (Table I).
- jin2018: sin_ring_r580-m12 20 nm (SiO2 top surface after the PZT RIE), m13 / m14 round trip 0.11-0.12 (TE) /
  0.25-0.27 dB (TM, incl. coupling); pzt_actuator-m13 3.6 V cm (`derived`), design_dual_stripe_r80-m7 1 V cm and
  design_soi_r45-m6 0.57 V cm (`author_estimate`). Correction: the measured VpiL sentence is p.11 Sec. 5.
- jin2021: racetrack_5ghz-m8 -20.3, racetrack_10ghz-m7 -80.2 kHz; sil_racetrack_10ghz-m7 0.8, sil_racetrack_5ghz-m3
  0.5 Hz2/Hz; phase noise 10ghz-m8 / m9 (-100 / -129), 5ghz-m4 / m5 (-114 / -140 dBc/Hz) on the SIL rows (the comb
  rep-rate rows). Extra: ring_30ghz-m30 ring-down lifetime 124 ns.
- jin2024: min_feature_nm on all six optimized GC rows (60 / 100 / 130 / 160 / 180 / 180 nm, `design_target`; the
  value is both the layout MFS and the optimizer constraint, noted). The report's '60-180' was the family range.
- johnson2020: mmi_crossing-m18 55 dB (measured best, 1565 nm), m20 >= 35.7 dB and m21 46.6 dB (FDTD). Extra: m19
  >= 35 dB measured worst case (p.9 'no worse than -35 dB').
- jongebloed2026: nd_al2o3_spiral_amp_5p5cm-m21 about 75 % (design, simulated); al2o3nd_film_slab-m9 n 1.733
  (VASE, 1064 nm).
- joshi2008: photoreceiver-m3 9.9e-12, ddr_pin_30um-m12 1.36e-11 W/Hz^0.5 (calculated, `author_estimate`).
- jung2018: fmf2_collimator_pair-m12 focal length 2980 um.
- jung2025: tir_coupler-m12 0.5 dB bandwidth > 100 nm (packaged, span-limited; D163 placement as bw_1db_nm).
- jung2026: tir_coupler_strip-m9 and tir_coupler_rib-m9 placement < 0.2 um (`author_estimate`, verification not
  stated). Correction: printed 'sub 200 nm tolerance' is p.10 Sec. 4.1.
- juodawlkis2009: scowa_packaged-m11 Gamma 0.5 % (calculated), m12 PDG 17-18 dB (TE/TM gain ratio).
- juvert2018: fp_laser_dummy-m5..m8 (longitudinal mean 0.75 / std 0.13, lateral mean 0.42 / std 0.40 um). Extra:
  fp_laser_pic-m9 vertical < 0.1 um (FIB). Correction: Fig. 10 is on p.9.
- kandil2024: mmi3x3_120hybrid-m13 imbalance < 0.5 dB. Correction: the value belongs to the 120-degree hybrid
  (3x3 MMI), not the 90-degree hybrid. Extra: simulated about 0 dB (mmi3x3-m14) and 0.01 dB (mmi4x4_90hybrid-m11).
- kang2008: ge_si_sacm_apd_30um-m14 k about 0.1.
- kang2008a: ge_si_apd_30um-m13 0.09 (McIntyre), m14 0.08 (Emmons / GBP). Correction: 0.09 is printed without '~'.
- kang2019: opa_1x16-m12 0.0396 W (mean over beam-forming states).
- karunakaran2024: kerr_soliton_comb-m4 about 422 nm at -20 dB; ring_r158_gap700-m13 gamma 0.672 /W/m
  (`author_estimate`: computed with the cited n2, ji2017 precedent; the coordinator may prefer rule 3 removal).
- kaspar2015: hybrid_soa_packaged-m12 about 10 % (QW overlap, origin not stated).
- katsumi2018: nanobeam_on_glass-m6 / m7 hole diameter 106 / 119.6 nm (printed radii 53 nm p.19 and 59.8 nm p.21
  for the same design; both kept with the conflict in notes); sps_wg_coupling_d300-m7 (< 0.1 um, y, this sample,
  p.7) and m8 (< 0.1 um mean over several printed cavities, p.18).
- katsura2023: phc_nanocavity_bm-m10 / pm-m10 holes about 230 nm (radius about 115 nm p.2, diameter 230 nm p.8;
  design vs SEM not stated); bm-m11 lifetime 5.54 ns (cavity #13).
- keyvaninia2013: ring_tunable_laser-m15 cleaved output facet about 30 %.
- kharas2020: scowecl_single-m16 900 A/cm2 (Device A).
- khope2019: switch_8x4-m9 / m10 0.8125 / 0.325 pJ/bit (calculated, heater only).
- kiani2023: tm_disk_laser_r20-m6 / m7 (5.9 / 11.3 %), r30-m6 / m7 (6.7 / 12.2 %), r30-m8 13.4 % bidirectional
  (= 2 x 6.7 %, assigned to the R 30 um laser; `derived`).
- kiewiet2025: mll_3p2ghz-m6 0.16 pJ, mll_7p5ghz-m3 0.27 pJ, mll_3p2ghz-m7 about 50 dB RF tone ('extinction ratio',
  noise-floor limited), m8 519 Hz Lorentzian; fp_coupon-m9 2400 A/cm2. The p.5 '48 mA or 2.4 kA/cm2' sentence for
  the extended-cavity laser is not entered (which MLL row is not clear; it repeats the coupon values).
- kim2004: four new rows (0 before, D706): `kim2004_ibtsoa_3mm` (amplifier.soa, m1 154000 pJ),
  `kim2004_baa_4mm` (amplifier.soa, m1 238000 pJ), `kim2004_cfbg_2000psnm` and `kim2004_cfbg_4000psnm`
  (reflector.bragg, platform other, m1 2000 / 4000 ps/nm, `author_estimate`, origin not stated). One CFBG row per
  printed dispersion (whether one grating is used twice is not stated). Wavelength near 975 nm inferred from spectra.
- kim2005: tapered_amp_3mm-m4 10500 pJ (10.5 nJ per 9.6 ns pulse).
- kim2014: te_te-m15 110 deg, tm_tm-m7 105 deg, te_tm-m6 105 deg (the TE-TM crossing optimum is also 105 deg).

## Skipped

- 2354 jin2021 1 Hz2/Hz: the Fig. 2(b) caption assigns it to a '20 GHz' resonator while the plot labels a 30 GHz
  resonator and the paper has no 20 GHz device; sample identity ambiguous (D159), no SIL row for that resonator.
- 4737 kim2005 CPMLL 39 pJ: bench-top free-space external-cavity laser, out of scope (D706 / D411, lit_298 audit).

## For the coordinator

1. Missing org (fab role on the new kim2004 SOA rows): "Sarnoff" (kim2004 p.2 acknowledgment, vendor of the SOAs);
   already listed in D706. kim2004 CFBG maker not stated; Naval Research Laboratory supplied the SA only (no row).
2. Judgment calls: karunakaran2024 gamma from a cited n2 (author_estimate vs rule 3); katsumi2018 two conflicting
   radii both entered; jiang2020 App. D2 device identity; jin2024 MFS as min_feature_nm (not min_feature_rule_nm).
3. Same-paper values of other D851 parameters seen but not entered (outside the brief's 'same parameters'): ji2024
   sidewall LER upper limit 1-1.5 nm (SEM, p.18, `sidewall_roughness_rms_nm`); ji2026 Er-mode overlap about 30 %
   (SRIM-weighted, p.3; not a region confinement factor); kim2005 CFBG about 1600 ps/nm (p.4, would need a new
   reflector row); jiang2020 design zipper gap 94 nm (p.18, mapping to a device row unclear).
