# gf_09 registry back-fill (D851), 2026-11-29

Input: `rows.csv` (102 skipped values, 40 `lit` papers, kim2015 to li2021a). Every value re-read at its locator in
`references/<id>/text.md` (renders read: kobayashi2014 p.4, koos2007 p.3, koyaz2026 p.5, kudalippalliyalil2020 p.10,
kurczveil2013 p.10, lacava2016 p.3, li2018b p.8).

Result: 101 of 102 rows entered, 1 skipped (1428). 147 metric rows: 138 `add_metrics` on 72 existing components
(`patch.yaml`) + 9 metrics on 4 new components (`components.csv` / `component_metrics.csv`); 29 of the 147 found during
back-fill (same parameters, same pages). Two rows fold into another row: 2293 (design focus printed as 130 um is the
131 um design value rounded, one row) and 4497 (the printed 3-sigma < 0.3 um is the same spread as the printed std
0.1 um, kept in notes). One statement applied to every component it covers: koninck2025 etched-facet 5 % (5 rows with an
etched facet), kurczveil2013 simulated -55 dB (4 tapers) and QW confinement (4 hybrid waveguides), kumar2022b +/-25 nm
(WG1 and WG3), li2019 hole radius (e- and o-cavity), li2021a fill factor 0.76 (AB-CDG 1 and 2).

Notes: `components:` in `patch.yaml` rewrites, on 57 components, only the sentences that said a now-entered value was not
entered / had no parameter / was a registry gap; `metrics:` rewrites one metric note (koninck2025 etched_2mm-m11). Four
components are copied only for that rewrite, without new metrics (kobayashi2014 shrec_laser, kuznetsov2025
gap_opa_spiral_780nm / _790nm, lamont2008 as2s3_rib_opa_65mm): their notes pointed at values now entered on a sibling
row. `components.csv` holds 76 copied rows (unchanged) + 4 new rows.
Unit conversions (us, GHz, kA/cm2, C, nm, um, mm, %, MHz, radius) are `derived` with the printed value in notes, except
where the number rests on an assumed or unstated input (`author_estimate`).

Validation on a scratch copy: patch 196 changes, re-run 0 changes; `merge_component_staging.py --replace --dry-run`
0 errors (+80 components, +690 metrics; two WARNs on guo2024a / ni2025b rows, not in this batch).

## Per paper (metric ids without the `cmp_lit_` prefix)

- kim2015: silica_microsphere_d150-m6 / m7 group delay 1.1e8 ps (110 us slow light, 1 mW) / -3.5e7 ps (35 us
  advancement, 380 uW); m8-m10 acoustic modes 349.3 / 199.8 / 143.7 MHz.
- kim2017: slot_mt_mmi_intersection-m15 reflectance 30 dB (Table 3, FDTD), m16 > 29 dB over 1.5-1.6 um, m17 lS 2.05 um
  (length_um, section in condition).
- kim2019a: normal_gvd_comb-m6 comb span 88 nm (1495-1583 nm, lines > 50 uW).
- kim2021: adiabatic_3db_coupler-m17 imbalance < 0.18 dB (FDTD, 1485-1620 nm).
- kim2023: pmma_metalens_3layer-m6 focus 135 um (measured), m7 131 um (design), m8 target f 100 um (extra), m9
  layer alignment < 0.5 um (mean). Correction: Fig. 4 is on p.8; the 500 nm statement is p.7 text.
- kinsey2001: large_area_mesa-m4 k = 0.15 (excess noise, M up to 23).
- kittlaus2018: nibs_modulator_d5nm-m5 acoustic resonance 5700 MHz (Fig. 3(b) is the main device).
- klaus2012: mux_19ch-m11 / m12 lens focal lengths 2000 / 3000 um, `author_estimate` (both mentions are printed as
  assumptions of the loss model).
- kobayashi2014: gain_si_butt-m2 placement std 0.1 um (n 57), m3 mean -0.1 um (Fig. 7 label 'avg.').
- komatsu2021: opa_100ch-m9 average drive power about 2.4 W (total device, derived from 48 mW per shifter).
- komljenovic2015: ec_laser-m16 output facet angle 7 deg, m17 external-cavity round-trip loss about 5 dB
  (`author_estimate`). New row `komljenovic2015_iii_v_si_taper` (waveguide_platform.transition, platform other, fab
  empty, process_name as the sibling rows) with m1 taper reflection about 40 dB (`author_estimate`).
- koninck2025: etched_2mm-m16 13.6 pm/mA, m17 max lasing temperature 328.15 K (55 C, single-mode), m19 J_th 930 A/cm2;
  etched_1mm-m9 J_th 1200 A/cm2; cleaved facet 40 % (`author_estimate`) and 37 % (Supp. S1 FDTD, extra) on both cleaved
  rows; etched facet 5 % (simulated) on all five rows. Correction: Supp. S1 / S2 are on p.33.
- koos2007: cob_r1p5-m10 / m11 TM0-TM1 conversion > 20 dB (> 300 nm) / > 30 dB (> 100 nm, the parenthetical pairing),
  m12 TM0-TE0 conversion > 30 dB, m13 reflection > 30 dB.
- koscica2025: fp_laser_cleaved-m4 / m5 internal loss 2.82 /cm, injection efficiency 28.1 %; fp_laser_5qd_air-m4
  333.15 K; fp_laser_7qd_air-m4 >= 378.15 K (105 C is the top of the 20-105 C stage sweep, so qualifier ge);
  laser_sin_coupling_dualcore-m8 / m9 mode areas 1.63 / 3.23 um2. New row `koscica2025_fp_laser_7qd_bcb`
  (same FP design with BCB gap-fill, p.6) with m1 363.15 K (90 C).
- koyaz2026: bwdfg_w1p26-m8 signal phase matching about 1983.4 nm, m9 idler tuning 46 nm (1244-1290 nm);
  bwshg_w1p30-m7 about 1981.5 nm read off Fig. 5(b) (extra). New row `koyaz2026_bwshg_w1p26` (BWSHG use of the
  w 1.26 um waveguide, D396; fab / facility as the siblings) with m1 about 1980.4 nm.
- krasnokutska2019: rib_waveguide-m12 / m13 effective index TE 1.85 / TM 1.72 (`author_estimate`: model-to-data
  comparison, no fit shown).
- kudalippalliyalil2020: ammi_ps-m17-m20 measured crosstalk > 18 (TE port), > 19 (TM port), > 20 (abstract TM),
  > 16 dB (100 mW input); m21 / m22 simulated > 17 / > 18 dB (m22 extra); m23 tolerance > 15 dB (extra); m24 / m25
  Fig. 12(b) reads 18.5 / 21.5 dB (extra); tolerance devices dl_m1p0 / dl_m0p5 / dl_p0p5 / dl_p1p0 -m4 / -m5 Fig. 12(b)
  reads (extra; the earlier notes held them as not entered under D424); m26 TM-port taper 35 um. The `polarization`
  column carries the input polarization (CT_TE = P1(TM) / Pin(TM)).
- kumar2022b: cdc1-m11 / cascaded_cdc-m13 per-side corrugation 50 nm (2 x 25 nm, D851 conversion; the alternative
  reading 25 nm is in notes); cdc1-m12 fill factor 0.5, cascaded_cdc-m14 0.492 (duty-cycle part not defined).
- kumar2025: pic_pic_oxide_align-m14 lateral 0.26 um, m15 / m16 height mean 0.238 / std 0.0661 um (n 15). Fig. 7 is
  stated for the SiO2-structure assembly, so the oxide row.
- kumar2026: new row `kumar2026_concave_substrate_d45` (micro_optics.other, test_structure, fab
  org_brookhaven_national_laboratory, facility org_center_for_functional_nanomaterials) with m1 focus 222.2 um
  (measured), m2 lensmaker 231 um (extra, `author_estimate`), m3 / m4 ROC 106.13 / aperture radius 22.5 um, m5 / m6
  Table III Sq 0.56 / 0.83 nm (substrate-level reference, notes).
- kurczveil2013: taper_t1_si10 / t1_si15 / t2_si10 / t2_si15 -m9 Table 4 reflection >= 44.0 / 41.2 / 42.8 / 42.1 dB
  (noise-floor upper limits), -m10 simulated > 55 dB; hybrid_wg rows -m3 QW confinement 15.6 % (Si 1.0 um) / 14.4 %
  (Si 1.5 um); angled_si_facet-m6 facet angle 7 deg (extra; its note said no parameter).
- kuznetsov2025: gap_spiral_waveguide_790nm-m9 beta2 -124 ps2/km (Ext. Data Fig. 3 is the 790 nm spiral), m10 -16
  (simulated nominal, extra), m11 gamma 165 /W/m and m12 Aeff 0.26 um2 (extra; the OPA notes held them as a gap).
- lacava2016: 2dgc-m17 hole diameter 358 nm (radius 179 nm, Table 1 render).
- laere2007a: gold_focusing_gc_f125-m9 / f250-m8 chosen effective index 2.7787 (`author_estimate`).
- lahijani2026: epcc_tapered_100nm-m9 > 18.54 dB (R < 1.4 %), epcc_curvefit_100nm-m5 > 19.21 dB (R < 1.2 %).
- lamont2008: as2s3_rib_waveguide-m6 Aeff 1.2 um2 (simulated), m7 gamma about 9.9 /W/m (`author_estimate`, n2 origin
  not stated). Dispersion in ps/nm/km stays out (not converted).
- lee2014a: sin_pecvd-m8 / m9 period 1017 (AFM) / 1006 nm (design), m10 / m11 fill factor 0.42 / 0.43;
  sin_sputtered-m8 / m9 period 1021 / 997 nm, m10 / m11 fill factor 0.45 / 0.45; tio2-m7 / m8 period 974 (SEM) /
  994 nm, m9 design fill factor 0.43; si_quartz-m7 design period 766 nm. Design values are extras.
- lenox1999: rc_sacm_apd_m200-m12 k about 0.18.
- leonsaval2014: ms_lantern_3x1-m9 MDL < 0.5 dB (single lantern + 30 m FMF, reflection mode).
- levy2011: sin_ring_shg-m2 SH output 0.1 mW at 315 mW pump (`author_estimate`, as m1: coupling corrections not printed).
- levy2012: kerr_comb_200ghz-m4 comb span 200 nm (printed '200 nm span', no qualifier).
- li2012: comb_33ghz-m5 span 500 nm (1320-1820 nm), comb_66ghz-m2 840 nm (1180-2020 nm), comb_22ghz-m3 phase noise
  -113 dBc/Hz at 10 kHz (21.953 GHz carrier).
- li2013: uniform_gc-m3 directionality about 65 % (simulated upper bound of uniform GCs on this stack, denominator not
  stated); nonuniform_gc-m16 minimum feature 180 nm.
- li2015: mrr_apd-m15 absorption 0.158 dB/cm at 7 V (`author_estimate`), m16 data rate 40 Gb/s (open eyes also at 20 /
  25 / 30 Gb/s, in condition).
- li2017: nanobeam_cavity-m22 mirror hole diameter 94 nm, m23 mode volume 0.48 (lambda/n)^3. Correction: 0.48 is on p.7.
- li2017b: ring_w1760-m8 D2/2pi 25000 kHz, ring_w1750-m9 53000 kHz.
- li2018b: er_vernier_laser_8p4cm-m4 optical slope 2.2 % (on-chip 980 nm pump; the 8.4 cm laser per the existing
  efficiency rows).
- li2019 (cov_04): e_cavity-m10 / o_cavity-m5 hole diameter 290 nm (radius 145 nm); e_cavity-m11-m13 mode volumes
  2.43 / 3.06 / 4.63 (lambda/n)^3.
- li2021: lpgadc_mode_filter-m8 LPG corrugation depth 1200 nm (inner sidewall only), m9 gap 4000 nm.
- li2021a: pb_cdg_design-m10 fill factor 0.34; ab_cdg1_design-m10 / ab_cdg2_design-m10 0.76.

## Skipped

- 1428 kudalippalliyalil2020 '-15 dB' (p.9): parenthetical rounded statement that the PS crosstalk is negligible in the
  cascaded PS-PC discussion, not a separate measurement; the measured crosstalk of the same device is entered from
  Fig. 11 / the text (m17-m20).

## For the coordinator

1. kumar2026 axicon / spiral rows still have empty fab / facility although org_brookhaven_national_laboratory and
   org_center_for_functional_nanomaterials are now registered (lit_66 audit missing-org note); the new concave row uses
   them. The spiral row note still says the concave elements are not rows (the fiber-facet ones are not; the substrate
   one now is).
2. li2017b comb rows say comb span has no registry parameter; no nm window is printed for those octave combs, so nothing
   was entered, but the sentence is now stale (not touched: no rows.csv value).
3. koscica2025 7qd_air: the qualifier ge on 105 C rests on the 20-105 C stage sweep (p.3); review if the coordinator
   prefers no qualifier.
