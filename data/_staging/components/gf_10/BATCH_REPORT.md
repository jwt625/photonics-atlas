# gf_10 registry back-fill report (D851), 2026-11-29

Input: `rows.csv`, 108 skipped values from 40 lit sources (li2022 ... loi2019). Every value was re-checked in the source
text and, for figure or table values, in the page renders (li2022a Fig. 6, li2023a Fig. 1(b), li2024b Fig. 7, li2026b
Table 1, liu2020c Fig. 1, lo2017 Fig. 6). Metric ids below drop the `cmp_lit_` prefix.

## Totals

- rows.csv: 108 rows; 106 entered on existing rows, 1 entered on a new component (2814), 1 not entered (2815). Row 19
  entered for its 86 % value only (the 'about 90 %' part not entered, see li2024b).
- `patch.yaml`: 133 add_metrics (116 for rows.csv rows, some rows map to several metrics; 17 found during back-fill) on 58
  copied components, plus 48 `components: <id>: {notes}` rewrites (only the sentences that called the now-entered values
  not entered / no parameter / a registry gap).
- New components (rows written directly to components.csv / component_metrics.csv, 4 metrics): 2.
- Validation on a scratchpad copy: patch 181 changes (133 + 48), re-run 0 changes; `merge_component_staging.py --replace
  --dry-run`: 0 errors (two pre-existing duplicate warnings on other sources, guo2024a / ni2025b).

## New components

| component_id | why |
|---|---|
| ling2024_racetrack_beta | GVD -0.01 ps2/m of the 1.5 um racetrack beta (row 2814); no resonator row existed for racetrack beta. resonator.ring, fabricated, fab / facility / platform copied from ling2024_racetrack_alpha_test; metrics gvd -10 ps2/km (derived) + width 1500 nm |
| liu2021b_metalens_rect_pillars_achromatic | achromatic rectangular-pillar metalens (constant 10 um focal distance over 1500-1600 nm, Fig. 1(h)); found during back-fill, had no row because focal length had no parameter. free_space_emitter.metasurface, design; metrics focal_length 10 um (simulated) + 700 nm pillar height |

## Per paper

- li2022: photon lifetime ~0.2 ns, author_estimate, wavelength 1581.12 nm inferred (pockels_laser-m9, 4413).
- li2022a: LN confinement 78 % (Fig. 1 caption, m14, 993), 86 / 89 / 83 % TE00 / TE01 / TE02 at the coupling section
  (Fig. 6 labels, m15-m17, 994-996). Extra: SiN field fractions 9 / 5 / 6 % from the same Fig. 6 labels (m18-m20). The
  15 / 88 / 57 % of Fig. 1 belong to the comparison designs, not entered.
- li2023a: corrugation depth 10-100 nm per sidewall, tanh apodization (cwbg_odl-m15, 1122; Fig. 1(b) checked); GD slope
  84-158 ps/nm measured (m16, 1755) and 88-161 simulated (m17, 1756); GD span 2864 / 2920 ps (m18, m19; 2748, 2749);
  ripple +/-30 -> 60 ps and +/-25 -> 50 ps peak-to-peak, derived, qualifier le (m20, m21; 2783, 2784); drop-DC gap 300 nm
  (drop_dc-m8, 2590). Correction: the simulated +/-25 ps is on p.5, not p.4.
- li2024b: absorbed fraction 86 %, simulated, 1550 nm read from Fig. 7(d) (ge_pd-m9, 19). Not entered: 'almost 90 %' at
  400 nm Ge (Fig. 7(c)) is a thickness-sweep point, not the 500 nm design.
- li2025c: current-induced red shift 0.07 / 0.04 nm/mA -> 70 / 40 pm/mA, derived (dfb150_dbr130-m13, dfb200_dbr130-m13;
  1478, 1479); DBR section length 130 um on both lasers (m14 each, 5406).
- li2025f: minimum trimming energy ~50 pJ, author_estimate (derivation only in the uncached Supplement) (fp2x1_nv_trim-m3, 5873).
- li2025h: Sb2S3 point radius 150 nm -> diameter 300 nm, derived (ysplit_sb2s3_r150-m8, 2968). Extra: 100 nm radius hole
  -> 200 nm (ysplit_hole_r100-m7).
- li2026: array crosstalk > 20 dB measured (agf_dense_array-m7, 1435) and > 30 dB simulated, band 1500-1600 nm inferred
  (m8, 1436).
- li2026b: set 2.6 uJ / reset 3.06 uJ -> 2.6e6 / 3.06e6 pJ, derived, method not stated (nv_ps_mzi_1mm-m9, m10; 5856,
  5857; Table 1 read from the page render).
- liang2017: breathing mode 1003 MHz (nanobeam_phc-m14, 3465), Qm 1465 (m16, 3489), mode volumes 1.03 / 1.80 (lambda/n)^3
  TE0 / TE1, simulated (m17, m18; 3779, 3780). Extra: simulated 1099 MHz of the same mode (m15).
- liang2021: taper reflection ~38 dB, author_estimate (iii_v_si_taper-m3, 297); active-region confinement 60 % (qd_dfb-m23,
  983); 12.5 Gb/s OOK eye (m24, 1576); CW to 70 C -> 343.15 K (m25, 3425); J_th 134 A/cm2 (m26, 6136).
- liang2025: SOA output-facet tilt 7 deg (soa_dfb-m10, 2100).
- liao2016: strip-slot gap 100 nm (strip_slot_dc_mode_splitter-m15, 2609).
- lihachev2022: chirp nonlinearity < 1 % (sil_190ghz-m8, 828) and 0.95 % PZT (sil_100ghz_pzt-m3, 829; entered on the
  laser row because the parameter is laser-only); frequency-noise floors 8 / 10 / 300 Hz2/Hz at 3 MHz (sil_2p45ghz-m5,
  sil_9p87ghz-m5, sil_190ghz-m10; 2358-2360). Extra: relative nonlinearity 5e-4 -> 0.05 % at 10 kHz (sil_190ghz-m9).
- lihachev2024: chirp nonlinearity 1.5 / 1 / 0.05 / 0.25 % (vernier_ecl-m8-m11; 834-837); white floor 127 Hz2/Hz at 6 MHz
  (m12, 2364); RSOA back-facet reflectivity 90 %, specification (m13, 4952).
- lin2021a: il_er_bw > 250 / > 210 nm for +/-5 / +/-10 nm width error, TM (pbs_cascaded_mzi-m6, m7; 1272, 1273);
  TE1 crosstalk > 30 dB of the Euler-bend filter (m10, 1408); Rmin 0.72 um (m11, 3551); N1 = 2 (m12, 3854), N2 = 5
  (m14, 3855); SWG period 210 nm (m13, 5796); filter period 400 nm, one row for Lambda2 = Lambda3 (m15, 5797). Extra:
  nominal il_er_bw > 310 nm (IL < 0.5 dB) and > 350 nm (IL < 1 dB) (m8, m9); N1 and the 210 nm SWG period on the
  no-filter sibling (pbs_no_filter-m6, m7; same DC per p.6). The 80 nm 'gap of the SWG structure' is the space between
  SWG segments (210 - 130 nm), not a coupling gap: not entered.
- lin2022: ADC coupling length 34 um (psr_mode_evolution-m7, 1189); taper sections 50 / 250 / 50 um (m8-m10, 5941).
- lin2022b: correction to row 2199: 0.4 / 0.6 are the duty cycles of the middle SWG (eta1) and side SWGs (eta2), the same
  in both designs, not one value per design; entered as two fill_factor rows on each design. N 23 / 26 (3865), SWG period
  200 nm (5803), ltaper 4 um (5955) on both rows (te_polarizer_air-m18-m22, te_polarizer_sio2_design-m9-m13).
- ling2024: comb span ~20 nm (ce_comb_laser_alpha-m12, 911) and ~50 nm feedback mode (m13, 912); RF beat SNR 79 dB
  (m14, 5079), 65 dB feedback mode (m15, 5080), 77 dB harmonic mode locking (fp_comb_laser-m4, 5081); RF 3-dB linewidth
  1.5 kHz -> 1500 Hz (m16, 5100); racetrack alpha GVD -0.02 ps2/m -> -20 ps2/km (racetrack_alpha_test-m7, 2813); racetrack
  beta -10 ps2/km on the new row (2814). Extra: RF phase noise -115 dBc/Hz at 500 kHz (best, RF-driven) and -90 dBc/Hz at
  60 kHz (feedback) (m17, m18). Not entered: row 2815 (-0.003 ps2/m): Supp. Fig. S.1(g) assigns it to the total FP laser
  cavity, not racetrack beta (report mislabel); gvd_ps2_per_km is not allowed for laser. The beta comb's '7 nm bandwidth'
  (sech2, width definition not stated) stays out.
- lira2012: rail separation d 500 nm as slot_width_nm (interband_transition_isolator-m7, 5596).
- liu2010a: gamma 110 /W/m at 2170 nm, quasi-TM, simulated (si_midir_opa_4mm-m12, 3937); caption locator p.17.
- liu2011: wire gap 100 nm (psr_dual_wire-m7, 2648).
- liu2017: SWG strip width ws 60 nm as slot_width_nm (swg_mmi_diplexer-m15, 5844).
- liu2019b: RF SNR 64 / 66 dB (qd_mll_20ghz-m17, m18; 5086, 5087); RF 3-dB linewidth 1800 / 2700 Hz (m19, m20; 5116,
  5117).
- liu2019d: inter-mode crosstalk > 20 dB measured (3mode_meta_bend-m13, 1459); crossing minimum feature 130 nm
  (3mode_meta_crossing-m14, 3590). Extra: simulated bend crosstalk > 20 dB (m14), bend minimum feature 130 nm (m15).
- liu2020b: SSB phase noise ~-80 / -110 / -130 dBc/Hz at 1 / 10 / 100 kHz (soliton_comb_19p6ghz-m10-m12; 4373, 4372,
  4374), < -105 dBc/Hz at 10 kHz and < -140 dBc/Hz at 1 MHz (abstract; m13, m14; 4375, 4376). Correction: 'below'
  applies to both abstract values (-140 entered with qualifier lt).
- liu2020c: corrugation depth 170 nm per sidewall (cwdm_mwg_4ch-m22, 1140), duty cycle 0.5 (m23, 2218); demux gaps
  wg1 / wg2 / wg3 1200 / 200 / 500 nm (adiabatic_mode_demux-m10-m12; 2598-2600).
- liu2021a: kappa_abs/2pi ~0.2 MHz mean and ~0.4 MHz near 1520 nm (ring_40ghz-m18, m19; 3199, 3200), basis
  author_estimate (measured response ratio with simulated Veff and dT/dPabs). Extra: < 0.2 MHz at 1600 nm (m20).
- liu2021b: focal distance 10 um design (metalens_square_pillars-m7, 2258) and 9.8-11.0 um over 1500-1600 nm, simulated
  (m8, 2259). New component for the achromatic design (above).
- liu2022: implant-boundary return loss > 45 dB, simulated (implant_boundary_transition-m2, 264).
- liu2022a: mode volume 0.32 (lambda/n)^3, simulated (nanobeam_cavity-m11, 3773).
- liu2022d: effective index 1.74, author_estimate, C band inferred (sin_wg-m5, 1892); white frequency noise 900 Hz2/Hz
  (ecl-m10, 2371); Si3N4 cavity round-trip loss ~0.96 dB, author_estimate (ecl-m11, 5286).
- liu2022e: TE0 conversion 99 % (pol_stabilizer-m4, 4529). Extra: > 90 % after the feed-forward stage (m5).
- liu2023b: back-to-back PSR crosstalk > 12 dB (psr_b2b_reference-m3, 1417).
- liu2024c: on-chip optical slope efficiency 6.7 % (er_sin_vernier_laser-m19, 5560).
- liu2025: taper-tip feedback > 40 dB (qd_si_taper-m2, 267), author_estimate: the paper does not say how it was
  obtained, and the taper design comes from the authors' ref. [40].
- liu2025a: crossing angles 36.8 / 33.5 deg (gap_crossing_angled-m7, m8; 1356, 1357). Extra: 90 deg ('perpendicular') on
  gap_crossing_perp-m8.
- lo2017: RF SNR 35 dB (cpmll_21p5ghz-m14, 5084; caption 35 dB, text 'about'); RF -3 dB width 450 kHz -> 450000 Hz
  (m15, 5112; Fig. 6(b) label Delta f3dB checked).
- logan2018: mode volume ~30 (lambda/n)^3, abstract statement for both ring devices, author_estimate (shg01-m8,
  shg02-m9; 3766).
- loi2019: front-facet reflectivity ~32 % in air and ~15.5 % with SU-8, author_estimate (inp_fp_laser_utp-m11, m12; 4934,
  4935).

## For the coordinator

1. liu2021a 3199: the mean kappa_abs pools the four 40-GHz samples with 10- / 100-GHz samples from other wafers; entered
   on ring_40ghz with the pooling in the condition.
2. liang2017: the mechanical values come from 'a device', as do the other rows of this nominal-design component (same
   handling as before).
3. liu2025 267: if the -40 dB feedback level is read as taken from the authors' earlier taper paper [40] (rule 3), delete
   qd_si_taper-m2.
4. ling2024 2815: the FP laser cavity beta2 has no allowed class (laser). Not entered.
