# Batch report gf_05 (D851 registry back-fill), 2026-11-29

Scope: 99 rows of `rows.csv` (38 papers, du2022 - ghosh2012a). Every value re-read at its locator in `text.md`, figure
values on the page renders (fahrenkopf2019 p.4, fard2016 p.12, fujita1999 p.5, gao2011 p.2, gao2022 p.4, gao2025b p.3,
garciarodriguez2017 p.4, gebregiorgis2023 p.2 / Fig. 2).

Result: 95 rows entered, 4 skipped. `patch.yaml` holds 142 `add_metrics` on 71 existing components (copied unchanged with
all their current metrics into `components.csv` / `component_metrics.csv`); 1 new component (2 metrics) is in the CSVs
directly. 13 extra values found during the back-fill. Validation on a scratch copy: patch 142 changes, re-run 0 changes,
`merge_component_staging.py --replace --dry-run` +72 components / +770 metrics, 0 errors (2 duplicate warnings belong to
other papers: guo2024a, ni2025b).

Conventions used: unit conversions (mm -> um, dB/um -> dB/cm, dB/m -> dB/cm, kA/cm2 -> A/cm2, C -> K, M -> 1, % -> fraction,
um -> nm, two-sided -> one-sided PSD) are `derived` with the printed value in notes; a value the authors compute
explicitly from their own measurements (DQE, J_th, Q_abs-based loss) is `derived`; design-stated values with no stated
calculation are `author_estimate` (Contract v4); printed calculations are `simulated`.

## Per paper (rows.csv id -> metric ids)

- du2022: 2249 / 2248 -> pic_connector-m14 (1.6 mm fiber-side lens array) / -m15 (0.49 mm PIC-side array); 2250 ->
  ld_connector-m9 (0.5 mm singlet). LD fiber-side lens "same lens design": not restated, not entered.
- duan2014: 1694 -> dbr_laser-m11 (13.3 %, derived); 1695 -> tunable_laser-m11 (about 8 %, author_estimate: rests on an
  order-of-magnitude slope "for this kind of laser"); 1696 -> awg_laser-m29 (about 5 %, derived from the measured coupler
  loss). Skipped 982 (5-12 % MQW confinement): Sec. II-B generic laser structure, not tied to one of the four lasers (D159).
- dumais2017: 746 -> gaussian_crossing-m13, 1500 pm/nm (printed +15 nm per +10 nm width bias).
- dumon2004a: 1013 -> wire_w500-m5, 76 % core confinement, author_estimate (method not printed), band unspecified.
- dutt2018: 908 -> dual_comb-m3, 400 nm, stated once for both combs.
- dutta2025: 4684 / 4685 -> lc_ps_sep1um-m14 / -m15 (800 / 3400 dB/cm at 0 / 7 V); 4686 / 4687 -> lc_ps_sep7um-m8 / -m9
  (200 / 1800 dB/cm); 6452 -> lc_ps_sep1um-m16 (VpiL 0.014 V cm, author_estimate like m2 Vpi 3.5 V).
- evans2015: 4997 -> tio2_planar_film-m9 / -m10 (2.33 at 633 nm, 2.23 at 1550 nm, ellipsometry of the bare film).
  Skipped 5249 (film 1.2 nm) and 5250 (waveguide 3.8 nm): the AFM image is of one rib waveguide after the secondary
  slab deposition whose mask width is not stated; the "film" is that sample's slab, not the unpatterned planar-film row
  (D159).
- eznaveh2018: 3449 -> oam_lantern_5mode-m5, 1.52 dB, back-to-back MUX + DEMUX pair (SVD of the channel matrix).
- fahrenkopf2019: 6225 -> te_edge_coupler-m2, +/-3.1 um horizontal (6.2 um full width halved, D460). Extra: -m3 vertical
  +/-2.3 um (printed 4.6 um, same convention).
- fan2020: 2094 -> covega_gain_chip-m4, 6 deg (specification, purchased chip); 2363 -> hybrid_laser-m10, 13 Hz2/Hz one-sided
  (printed double-sided 6.5 +/- 1.3; x 2).
- fan2021: 3944 -> ta2o5_channel_wg-m6, gamma 6.61 /W/m, simulated (TM10, 1500 nm width, 1056 nm).
- fan2021a: 4234 -> cyclic_awgr_16x16-m25, < 0.03 nm (C band inferred, as the pdl row).
- fang2006: 1668 -> hybrid_laser-m14 (12.7 %, derived); 3118 -> -m15 (15 /cm, Hakki-Paoli, measured); 3393 -> -m16
  (313.15 K, CW).
- fang2008a: 986 / 987 -> dfb_sel-m21 / -m22 (QW 5.2 %, Si 59.2 %; author_estimate, method not printed; 1600 nm
  inferred); 3426 -> -m23 (323.15 K, CW); 6139 -> -m24 (1400 A/cm2, CW 10 C, area basis not stated).
- fang2017: 3469-3471 -> omc_nanobeam_cavities-m11 to -m13 (M+ 5788.4, M- 5779.1, MW 5818.3 MHz, measured PSD).
- fang2021: 4673 -> NEW component `cmp_lit_fang2021_sbs20_patch` (phase_shifter.phase_change; the 20 nm Sb2S3 patch of
  the sbs20 ring series, D396 cross-note; fab / facility copied from the ring row): -m1 1600 dB/cm (printed 0.16 +/- 0.02
  dB/um, crystalline vs amorphous, slope over 0-20 um). Extra: -m2 1700 dB/cm simulated (Table 3). The ring row's notes
  still list the 0.16 dB/um as "not entered"; the coordinator may want to update them.
- fard2016: 1589 -> 30 Gb/s BER rows on PD-A pd01-m12 (4 V), PD-B pd02-m11 (4 V), PD-C pd08-m11 (2 V), PD-D pd09-m12
  (2 V). Extra: 45 Gb/s open eye (Fig. 12, eyes at 30 / 40 / 45 Gb/s) on pd01-m13 and pd09-m13.
- faugeron2011: 978 / 979 -> dfb_1mm-m20 / -m21 (QW 2.0 %, p-InP 6.2 %, simulated, effective index method); 3130 ->
  -m22 (3.5 /cm, simulated).
- faugeron2012: 980 / 981 -> dilute_dfb-m32 (about 2 %, QW design goal) / -m33 (0.75 %, grating layer); author_estimate.
- feldmann2021: 941 -> soliton_microcomb-m2, 150 nm (printed range; lines 1500-1650 nm, spectrum in the uncached
  supplement).
- feng2014: 1198 -> vdc_pbs_3d-m14 (16 um); 2662 -> -m15 (920 nm vertical gap, SEM: measured); 3553 -> -m16 (about 900
  um). Extra: -m17 / -m18 refractive index 1.95 (top Si3N4, assumed) and about 1.927 (bottom core, inferred), 1550 nm.
- ferrotti2016: 731 / 732 -> bragg_front-m9 / -m10 and bragg_back-m8 / -m9 (1303.3 / 1315.7 nm, Table 1, simulated;
  text Eq. 3 gives 1302.6 / 1316, noted); 972 -> dbr_laser_p195-m10 and dbr_laser_p197-m11 (about 16 %, shared design).
  Extra: si_thickness_transition-m11, 90 % confinement in waveguide B (simulated). Not added: the > 90 % Si confinement
  at the mode-transformer end, already held as coupling_efficiency_pct m1.
- feyisa2022: 1989 / 1990 -> switch_8x8-m11 / -m12 (9 / 2.25 pJ/bit, author_estimate like the power rows m9 / m10);
  4075 -> -m13 (> 40 dB OSNR, best path, 0.1 nm RBW).
- frigg2019: 4996 -> film_as_deposited-m4 (2.02 at 633 nm); 5246 -> -m5 (Rq 1.2 nm, AFM 5 x 5 um). Anneal state not
  stated for either; attached to the as-deposited film with a note.
- fu2026: 2591 / 2592 -> stirap_mode_converter-m11 / -m12 (Sde(0) 1450 nm, Sef(0) 0 nm).
- fujita1999: 1482 -> disk_laser_d3um-m9 (12000 pm/mA, red shift, CW); 6118 -> -m10 (2100 A/cm2, uniform-distribution
  assumption in condition); 3147 / 3149 -> disk_laser_d2um-m4 (50 %) / -m6 (95 %), simulated. Extra: -m5 80 % (N0
  reduced, same paragraph).
- fukuda2006: 1191 / 2646 / 3545 -> dc_pbs_single-m10 / -m11 / -m12 (10 um, 480 nm, 3 um; design). Not added to the
  two-stage row (its coupler geometry is not restated).
- fukuda2008: 1207 / 2675 / 3562 -> dc_pbs-m7 / -m8 / -m9. 1875 / 1876 / 4985 / 5956 entered on each of the seven
  rotator rows (30-60 um length series share the cross-section and tapers): effective indices 1.542 / 1.525
  (simulated), SiOxNy 1.60 (author_estimate, assumed), 10 um tapers (28 rows, -m6 to -m9 or -m7 to -m10).
- gaafar2024: 4719 -> tm_lma_amp_12cm-m11, 95 pJ on-chip (derived, as m1 / m2).
- gao2011: 1594 -> ingaas_pin_d20-m17 (10 Gb/s, -1 V) and ingaas_pin_d60-m14 (-5 V); 5201 -> d20-m18 and d60-m15 (3.5 nm
  rms, 1 x 1 um2, common epi). Correction: the earlier report's 0.636 nm (10 x 10 um2) is not in this paper; not entered.
- gao2017: 1903 -> channel_waveguide-m6, about 1.60 at 1302 nm (on the waveguide row next to group index m2, not on the
  demux rows).
- gao2019: 4933 -> siph_tunable_laser-m11, 30 % cleaved front facet (author_estimate, nominal).
- gao2022: 4783-4786 -> q_absorption and 44-47 -> absorption_loss_db_per_cm on all four resonators (sio2_microdisk-m4 /
  -m5, si3n4_ring-m3 / -m4, algaas_ring-m4 / -m5, ta2o5_ring-m3 / -m4). Material mapping checked on the p.4 render (text
  layer garbles the Table 1 columns).
- gao2025b: 5156 -> mutc_pd-m5, -18 dBm at 98 GHz, about 2 mA, -2 V (maximum over the bias sweep).
- gao2026: 1186 / 5937 / 2639 -> psr-m8 / -m9 / -m10 (Lc 180 um, L1 380 um, Wg 600 nm); 1395 / 1396 -> -m11 / -m12
  (> 30 dB TM0, > 24 dB TE1 at the through port, simulated, 1500-1620 nm).
- garciarodriguez2017: 2586 / 2587 -> adc_gap100-m14 (100 nm design) / -m15 (99.71 nm SEM, measured). Extra: gap200_design
  -m5 (200 nm), gap300_design-m4 (300 nm).
- gasse2019: 283 -> si_iiiv_taper-m10, > 40 dB taper-tip reflection, simulated. The grating couplers' < -40 dB is cited
  to ref. [17]: not entered.
- gebregiorgis2023: 1130 -> sdbr-m19 / cdbr-m20 (Delta W0 80 nm, per sidewall as drawn, fins on both sidewalls); 2208 ->
  sdbr-m20 / cdbr-m21 (fill factor 0.5).
- georgieva2022: 2905 -> asi_2dgc_m2-m12 (400 nm); 2906 -> design_o_tm1_bulk-m8 / design_o_tm1_metal3-m9 (280 nm); 4990 ->
  asi_2dgc_m2-m13 (3.57, simulation assumption); 4991 -> asi_rib_wg-m8 (3.6082, ellipsometry, 2 wafers). Extra: 400 nm on
  design_c_tm1_bulk-m8 and design_c_tm1_metal3-m8 (same geometry as Metal2, p.6, like their period rows). Skipped 4992 (3.63,
  p.11): a comparison figure with no method, conflicting with the paper's own ellipsometry mean 3.6082; not entered as a
  second, unexplained value.
- ghosh2012a: 3962 -> ceyig_mzi_isolator-m8 (1.1 nm, external field). Extra: -m9 about 0.6 nm at remanence (unchanged
  after three months).

## For the coordinator

1. fukuda2008 dc_pbs: the PER 10 / 13 dB and < 0.5 dB rows match fukuda2006 exactly and the section points to ref. [13]
   (= fukuda2006) for details; possible D259 / D408 reproduction of the existing row (geometry added here is printed in
   this paper's own sample section).
2. duan2014 is a summary of the group's earlier lasers ([11], [15], [16], [18]); the existing rows were accepted by the
   lit_288 audit, so the DQE rows were added on the same footing.
3. fang2021 sbs20_si_ring notes say the 0.16 dB/um loss is "not entered"; it now lives on the new patch row.
4. Missing org (unchanged from lit batches): Washington Nanofabrication Facility / Molecular Analysis Facility
   (fang2021 p.21, facility).
