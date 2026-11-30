# gf_19 registry back-fill report (D851), 2026-11-29

Input: `rows.csv`, 98 skipped values from 42 `lit` sources (xu2021c to yu2020). Every value was re-checked in the source
text and, for figure values, in the page / figure renders. Metric ids below drop the `cmp_lit_` prefix.

## Totals

- rows.csv: 98 rows; 98 entered, 0 skipped. Some rows apply to several rows of one design (yamaguchi2016 lenses on both
  WSS configurations, yin2007 PDL on detectors A and B, yu2014 SEM radii and mode volume on the five Fig. 1 rows) and
  row 4238 (three theoretical values) is split over the three AWGs.
- `patch.yaml`: 126 add_metrics on 64 copied components (113 for rows.csv values, 13 extra) and 52 notes rewrites
  (`components:`; only the sentences that said a value now entered was not entered / had no parameter / was a registry
  gap; every org / fab / facility sentence unchanged). `components.csv` / `component_metrics.csv` hold the 64 touched
  components unchanged with all their current metrics, plus 3 new components with 12 metrics.
- Validation on a scratchpad copy: patch 178 changes, re-run 0 changes; `merge_component_staging.py --replace
  --dry-run`: 0 errors (two pre-existing duplicate warnings on other sources: guo2024a, ni2025b). Non-ASCII / e-mail grep
  of the outputs clean.

## New components

| component_id | why |
|---|---|
| yan2016_er_gegase_amp_26mm | amplifier.rare_earth row for the 26 mm pumping test: signal enhancement about 9 dB at 1538 nm (row 5520; signal_enhancement_db is amplifier-only, the existing row is waveguide_platform.straight); m2 length 26 mm |
| yan2025_dual_layer_tfln_mir_series | population row (D165) of the waveguides phase-matched for 1.3 / 1.4 / 1.5 / 1.6 um pumps: MIR lines 3590 / 3930 / 4310 / 4600 nm (row 704); platform left empty (stack not stated, D422) |
| yen2020_mm800_mzi_cwdm_design | row_kind design: two-stage regular MZI CWDM with 800 nm arms (circuit solver, Fig. 8(a)), 150 pm/nm (row 772), with its printed geometry (800 nm, dL 15.556 um, 2 stages, 4 channels, 220 nm) |

## Per paper (entered metric ids; corrections vs the earlier report; extras)

- xu2021c: bbgc_w1_series-m6 1000 pm/nm (753; corrected basis: the 5 nm per 5 nm of W1 is the measured Fig. 9(a) series,
  not a simulation; x1000, derived), bbgc_t588-m16 width tolerance about 50 nm for CE > 60 % (2077, simulated). Extra:
  w1_series-m7 20 nm W1 window with IL < 4.64 dB (measured, abstract / p.9). The 20 nm per 10 nm of period T is a period,
  not a width: not entered.
- xu2021e: mrr_r592-m6 D2/2pi 70.83 kHz (1524, Fig. 3(c) fit label); soliton_crystal_comb-m3 comb span about 36 nm (947;
  the printed window 1540-1570 nm is 30 nm, both kept as printed in notes).
- xu2022a: opa_256_aperiodic-m26 5 W average TO power after phase alignment (4565, statistic mean).
- xu2025a: lwdm12_mzi_mux-m11 22 pm/nm (767, measured Ch. 5, dw +/-20 nm); bezier_mm_bend-m4 TE0 -> TE1 crosstalk
  > 20 dB over 1250-1350 nm (1446, simulated; band read from Fig. 4(d)).
- xu2025b: swg_crossing-m33 / m34 reflection > 7 dB TE0 / > 18 dB TM0 (217, 218). Extras: direct_crossing-m6 / m7
  reflection > 14 / 19 dB (same p.3 sentence); swg_crossing-m35-m37 +/-10 nm width tolerance windows (Ww, Wh, both;
  criteria IL and CT as printed, p.3-4 Fig. 4).
- xuan2016: resonator_a-m39 Aeff 1.5 um2 (3701, simulated; 1564.7 nm inferred from the threshold resonance), m40 / m41
  ring-down photon lifetimes 6.6 / 7.7 ns at 1553.697 / 1553.896 nm (4427, 4428).
- xue2015: ring_a_heater-m14 beta2 190.7 ps2/km (2817), m15 D2/2pi -10000 kHz (1521; printed -2pi x 10 MHz, derived);
  ring_b_drop-m10 beta2 186.9 ps2/km (2818). C band inferred (measurement wavelength not printed); +/- uncertainty in
  condition.
- xue2017: ring1_comb-m6 comb span 73 nm (927, 1513-1586 nm, derived), m7 OSNR > 40 dB (4067; 'a significant number of
  comb lines', not all). Extra: m8 OSNR 50 dB, statistic best ('in some cases').
- xue2019: 2dgc_conventional-m14 hole 350 nm (2945, R1 175 nm doubled; Fig. 7(b) legend 150 nm conflict in notes);
  2dgc_elliptical-m20 / m21 280 / 286.4 nm (2946, 2947, 2 R2 design / SEM), m24 min_feature 310 nm (3605, wording quoted).
  Extras: m22 / m23 unit length along the long axis 310 / 320.7 nm (2 R2 + dL, design / SEM; equals the printed 310 nm
  'feature size'), m25 +/-10 nm R2 / dL tolerance with PDL < 0.9 dB (measured variants, Fig. 7(b)).
- xue2021: ingaas_pd_l2um-m9-m11 data rates 10 / 15 / 40 Gb/s (1595-1597, NRZ-OOK, 1550 nm, 2.0 um device only).
- xue2026: si_ge_sacm_apd-m25 effective k about 0.05 at 1310 nm (3162, F(M) at low gain).
- yamaguchi2016: focal lengths 12 / 150 / 100 mm (collimating / switching / dispersion lens) as 12000 / 150000 /
  100000 um on wss_4x4_mpmt-m7-m9 and wss_4x4_cgh-m7-m9 (2296-2298; same optics for both configurations; derived).
- yamaoka2024: dr_laser_sic-m14 / m15 energy cost 1.3 / 1.2 pJ/bit (1972, 1973; author_estimate, formula not printed).
  Extras: m16 224 Gb/s (112-GBaud PAM-4, printed in the abstract, BER below HD-FEC), m17 200 Gb/s (100-GBaud PAM-4,
  derived from GBaud x 2).
- yan2016: new amplifier row (row 5520). Extra: er_gegase_as2s3_rib_w2-m7 mode overlap with the Er-doped area about
  71 % (simulated, p.5; confinement_factor_pct; pump / signal wavelengths inferred).
- yan2017: phcw_semislow-m5 hole 193 nm (2930, design). yan2018: phcw_slow_light-m5 hole 202 nm (2973, r 101 nm doubled).
- yan2024: sin_to_mo_sin_taper_junction-m3 reflection > 40 dB (265, simulated; band and polarization as the m2 row).
- yan2025: dual_layer_tfln_cascaded_opg_dfg-m5 / m6 output 0.0094 / 0.0125 mW (4125 cascaded MIR, 4126 degenerate OPG at
  2.06 um; uW -> mW), m7 tuning range 1060 nm (6360, 2.06-3.12 um by pump energy; abstract 2.06-3.09 um in notes); new
  population row for row 704.
- yang2011: awg_100ghz_r100-m16 / m17 0.24 / 0.20 nm, awg_100ghz_r150-m19 / m20 0.72 / 0.77 nm, awg_400ghz_r1000-m22 /
  m23 0.02 / 0.08 nm (4235-4238; measured / theoretical from the calculated birefringence, simulated).
- yang2014: adc_mux-m20-m25 MUX DC gaps 500 / 450 / 400 nm design and 490 / 430 / 340 nm SEM (2566-2571).
- yang2018: pcf_metalens_na037-m7-m10 28.0 (1550 nm), 26.7-28.0 (1500-1630 nm), 28.5 (simulated), 30 um (design);
  pcf_metalens_na023-m7-m10 40.0, 40.0-41.3, 40.0-41.0 (simulated), 50 um (design) (2279-2286). The p.4 'observed focal
  lengths are 30 um and 40 um' (Fig. 4 field maps) is a coarser reading of the same lenses: not entered.
- yang2018a: ridge_ring_d4p3mm-m10 D2/2pi 6.4 kHz (1506, fundamental TE family).
- yang2024: sos_metasurface_pbs-m12 meta-atom lattice period 400 nm (5792).
- yang2024c: tisaoi_amp_straight_0p485mm-m5 pump Aeff 0.62 um2 (3697; author_estimate, method not stated, stated for the
  amplifier in general); tisaoi_amp_spiral_pulsed-m2 2300 pJ (4718, 2.3 nJ); tisaoi_ring_laser_gap425-m3 slope 2.9 %
  (5559; printed 'highest efficiency', the Fig. 3(b) red fit slope agrees).
- yang2025a: ring_r150-m20 279 nm/RIU (460). yao2012: stack_cavity-m13 269 nm/RIU measured, m14 273 nm/RIU FDTD
  (456, 457), m15 35 % of the field in the voids (999), m16 1.48 (lambda/n_Si)^3 (3788).
- yao2018: mmi_1x2_tilt8-m16 / m17 width tolerance 200 / 600 nm (2090 Wmmi +/-0.2 um, IL < 20 %; 2091 groove w2 +/-0.6
  um, IL < 0.65 dB; BPM, derived from um).
- ye2014: sn_pd_hs-m4 15 Gb/s NRZ eye (1593, 2 um band, Fig. 4 inset).
- ye2019: ring_normal_600x1850-m12 film RMS 0.18 nm (5208), m13 LER RMS 1 nm (5209); soliton_comb_0p9thz-m2 900 nm
  (921, 1300-2200 nm); soliton_comb_100ghz-m3 230 nm (922, 1470-1700 nm).
- yen2020: ft_mzi_cwdm_demux-m38 0.5-dB bandwidth > 10 nm (512), m39 6 pm/nm (771, simulated), m40 n_eff 2.35 (1906);
  regular_mzi_cwdm_demux-m30 750 pm/nm (770, simulated, x1000). Row 772 corrected: 0.15 nm/nm belongs to the 800 nm
  regular two-stage design only (the 900 / 800 nm tolerant variant has no number); entered on the new design row.
- yi2015: soliton_comb_22ghz-m9 D2/2pi 17 kHz (1498, placed on the comb row as rows.csv states; cross-note to the
  disk), m10 phase noise -100 dBc/Hz at 10 kHz scaled to 10 GHz (4377); wedge_disk_3mm-m4 Aeff about 60 um2 (3702,
  author_estimate).
- yi2024: bilevel_dualcore_transition-m6 reflection > 57.1 dB (285, simulated, O band); bilevel_dualcore_ec-m19
  min_feature 130 nm (3598). yi2024b: adc_mdm_4mode-m40 gap 100 nm (2607).
- yin2007: ge_a_7p4x50-m19 and ge_b_4p4x100-m18 PDL < 1 dB (4266; 'the detectors discussed in this paper'; C band
  inferred).
- yokokawa2022: soa_dfb-m10 AR reflectivity < 0.1 % (4949, design_target, O band inferred).
- yoon2023: tunable_radiator-m6 about 0.1 W max per channel (4575); opa_1x64-m11 / m12 3.6 / 6.5 W radiator power for
  2.3 / 4.6 deg steering (4576, 4577).
- yu2005: qpm_shg_5mm-m13 0.00061 mW external SH (4142, derived), m14 0.00085 mW internal SH (4141, author_estimate:
  rests on the estimated coupling and facet factors, as the 23 %/W row; ref_plane on_chip).
- yu2014: on each Fig. 1 row (sym_tb0 / tb0p2 / tb0p4 / tb0p6 / tb1) hole diameter 232 nm (SEM R 116 nm), cavity small
  hole 197.2 nm (Rc 0.85 R) and mode volume 0.44 (lambda/n)^3 (2965, 2966, 3787; n not named, band unspecified).
- yu2016: midir_soliton_comb-m6 comb span 1900 nm (907, 2.4-4.3 um).
- yu2020: mutc_pd_10x30-m8 40 Gbit/s (1598); mutc_pd_family-m13 / m14 PDL 0.67 / 0.26 dB at 1550 / 1064 nm (4274, 4275).

## Judgment calls for the coordinator

1. Basis of unit-converted design / simulated values: `derived` per the brief (conversion), with the origin
   (design, BPM, circuit simulation) in condition / notes (xue2019, yan2018, yamaguchi2016, yao2018, yen2020 row 770,
   yu2014). Exception: yu2005 internal SH kept `author_estimate` (origin dominates).
2. yi2015 D2 placed on the laser.comb row as rows.csv states; the resonator row (wedge_disk_3mm) would also fit.
3. Values of the same D851 parameters on other pages of these papers, not entered (outside the same-page scope):
   ye2019 ring_normal D2/2pi about -0.75 MHz and beta2 76 +/- 2 ps2/km (simulated 90), ring_anomalous beta2 -67 +/- 1
   ps2/km at 1570 nm (simulated -50) (p.4); yin2007 open 40 Gb/s eyes (Fig. 4); yang2024c microdisk surface roughness
   1.6 A RMS (p.3; which surface not stated); yu2014 blockade-hole radii RB = f R (Fig. 1(c) labels, not re-read);
   xu2022a Vernier ring n_eff about 1.61 (p.3).
