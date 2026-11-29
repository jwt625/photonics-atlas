# gf_16 registry back-fill report (D851), 2026-11-29

Input: `rows.csv`, 108 skipped values from 40 `lit` sources (sun2017 ... trappen2020). Every value was re-checked in the
source text and, for figure or table values, in the page renders. Metric ids below drop the `cmp_lit_` prefix.

## Totals

- rows.csv: 108 rows; 103 entered, 5 not entered (1899, 5675, 5676, 5215, 5216; reasons below).
- `patch.yaml`: 107 add_metrics on existing components (incl. 10 extra values found during back-fill; 2 more extras
  are on the new sun2022 psr row), 53 notes
  rewrites (`components:`), 1 metric edit (`metrics:` sun2021 unapodized m1 moved from insertion_loss_db to
  roundtrip_loss_db, row 5291, as the row asked). components.csv / component_metrics.csv hold the 65 touched components
  unchanged with all 424 of their current metrics, plus the 7 new components below and their 16 metrics.
- Validation on a scratchpad copy: patch 165 changes, re-run 0 changes; `merge_component_staging.py --replace
  --dry-run`: 0 errors (two duplicate warnings on other sources, guo2024a / ni2025b, not in this batch).

## New components (rule 9: each has a performance metric)

| component_id | why |
|---|---|
| cmp_lit_sun2021_chirped_sbgw_apodized | apodized sibling: group delay ripple 12.83 ps (row 2782); fab / platform as the unapodized row |
| cmp_lit_sun2022_pmc_psr | polarization view of the PMC (D396 / D404): PCE 97.3 % simulated (row 4523) + measured 98.2 % best and > 94 % (found) |
| cmp_lit_tamura2026_sb2se3_pcm_phase_shifter | delta_neff is phase_shifter-only: array-level phase_shifter.phase_change row (D165) with 5 ring values + simulated (rows 1633-1638); the 5 ring rows cross-noted |
| cmp_lit_tanaka2009a_butt_joint_thick_core / _thin_core | waveguide_platform.transition rows for the < 1e-5 butt-joint reflectivity (row 290), printed for both test structures; > 50 dB each |
| cmp_lit_theurer2020_ring1 | ring#1 round-trip loss 0.27 dB (row 5294); ring#1 had no row |
| cmp_lit_tokushima2016_single_center_folded_gc_design | single-center folded GC (design only) beam divergences 5.8 / 12.6 / 11.6 deg (rows 339-341) |

## Per paper

- sun2017: gap 100 nm (alig_pbs-m17, 2657), Cross-port bend R 10 um (m18, 3550), design.
- sun2018: 1-dB RF saturation output power 2.6 dBm on dev_b_mutc_inp_d40-m3 (5154). The paper names no device; the
  device B (red) curve ends highest in Fig. 9 and Table 2 prints '2.6 @ 9 GHz', the MUTC (A / B) bandwidth. The four
  40 um rows' notes now point to the B row.
- sun2021: delay span 628 ps measured (unapodized-m8, 2746), 660 ps simulated (m9, 2747); dispersion -27.7 measured
  (m10, 1753), -28 simulated (m11, 1754; band 1544-1570 nm read off Fig. 3(a), inferred); ripple 17.23 ps (m12, 2781).
  Correction: Eq. (4) defines AGDR as sqrt(RSS/(n-1)), an rms deviation, so both ripples are entered as statistic std
  as printed, not doubled to 34.46 / 25.66 ps. m1 3.8 dB moved to roundtrip_loss_db (5291).
- sun2022: taper back-reflection 7e-6 -> 51.5 dB approx, derived (deep_etch_taper_50um-m3, 271); recess depth 0.6 um ->
  600 nm (swg_dfb_1200um-m9, 1101); redshift 0.020 nm/mA -> 20 pm/mA (m10, 1477); PCE on the new psr row (4523).
- sun2023: n0 2.18 / n1 2.61 (aphc_cdc_main-m16, m17; 1900, 1901). Skipped 1899 (2.49): it is the effective-medium
  index of the photonic-crystal region from Eq. (1); the D851 effective_index definition excludes effective-medium
  indices.
- sun2024: phase noise -115 dBc/Hz (optical domain, p.3) and -114 dBc/Hz (electrical mmFD, p.2) at 10 kHz offset, 100 GHz
  (soliton_comb_100ghz-m2, m3; 4366, 4365); RF output 9 dBm at 100 GHz, -2 V (cc_mutc_pd-m3, 5133). Locator fix: Fig. 4
  and its caption are on p.5 of text.md, not p.4 (the old PD note said p.4).
- sundaram2024: skipped 5675 / 5676 (TM input 0.42 / 1.68 dB). Fig. 1(b) plots the TM through / cross ports at about
  -3.5 / -4.7 dB for a 50/50 design, so the printed values are per-port deviations from the ideal 3 dB split (D401),
  not insertion losses. The rows.csv reason (audit lit_82) reads them as per-port IL; coordinator call.
- suntsov2021: QPM wavelength 1551.4 nm (rpe_ppln_ridge_10um-m11, 697); SH output 0.84 W -> 840 mW at 1.2 W coupled
  pump (m12, 4114). The rounded '1 W' headline is not entered.
- suzuki2021: PD wavelength shift ~0.3 nm (plc_awg_8ch_100ghz-m6, 4228).
- sysak2008: max CW temperature 30 C -> 303.15 K (sgdbr-m11, 3398), 45 C -> 318.15 K (sgdbr_eam_laser-m9, 3399); QW
  confinement 3 %, author_estimate, origin not stated (sgdbr-m12, 971).
- tabatabavakili2017: nominal hole diameter 2 x r/a x 130 nm: 72.8 / 75.4 / 78.0 / 80.6 nm on the four r/a rows (2964).
- taddei2019: group delay variation ~2 ns -> 2000 ps (crow8_bandpass-m11, 2788).
- tadokoro2009: D factor 3.3 / 2.5 / 2.1 at 25 / 85 / 100 C (rwg_dfb-m14-m16; 1542-1544); max temperature >= 378.15 K
  for > 5 mW (m17, 3421; 105 C is the top Fig. 2 curve, so ge). Extra: 25 Gb/s NRZ line rate (m18, data_rate_gbps).
- tahara2024: beam divergence 8.3 / 7.2 deg (meta_gc_high_eff-m16, m17; 336, 337); axis and full / half not stated.
- taillaert2003: hole diameter 300 nm (gc_2d_pol_splitter-m12, 2908); n_eff TE 2.83 / TM 1.89, author_estimate, method
  not stated (m13, m14; 1867).
- takata2023: mode volumes 0.72 (design_s2_20p5-m4, 3774), 0.66 (ref33_design-m4, 3775), 0.74 (s1_96p5-m10, 3776), 0.71
  (design_nm_s2_26-m4, 3777); hole diameters (radius x2): design 262 / 204 nm (design_s2_20p5-m5, m6; 2958, 2959),
  resist 205.6 / 260.8 and SEM 213.6 / 266.2 nm, typical, on series_a434 (m6-m9; 2956, 2957, 2954, 2955). Extra:
  ref33 218 / 200 nm, NM s2_26 231.84 / 180.516 nm, NM s2_23 250.36 / 194.842 nm.
- takenobu2008: PD wavelength shift < 0.15 nm (awg_8x8_pcy-m15, 4239).
- takiguchi1996: dispersion -681..+786 ps/nm measured (lattice_dge-m6, 1773), -857..+857 calculated (m7, 1774).
- tamura2026: delta_neff on the new phase-shifter row (1633-1638).
- tan2016: CT 17.92 / 38.79 / 18.97 / 19.77 dB (bend_psr_design-m11-m14; 1413-1416), each with the paper's ratio
  definition (referenced to the wanted output, within 0.1 dB of the input); gap 200 nm (m15, 2670), bend R 10 um
  (m16, 3555), taper 5 um (m17, 5950).
- tan2022: OPA power 7.1 mW -> 0.0071 W at 0 deg (opa_32ch-m12, 4578), < 0.0075 W at every angle (m13, 4579).
- tanaka2009: crossing angle 20 deg on the three 20 deg design rows (1365).
- tanaka2009a: PDG < 0.3 dB, 1490-1570 nm (soa_gate_800um-m10, 4250); butt joint rows (290).
- tanaka2012: placement mean 0.10 / std 0.37 um, n 17, horizontal (si_soa_flipchip_butt-m11, m12; 4487); vertical range
  -0.3..+0.2 um (m13, 4488). Locator fix: Fig. 4 is on p.7.
- tang2021: S0 15.87 Hz2/Hz on the SIL row (dfb_sin_mrr_sil-m10, 2368); 32520 Hz2/Hz on the free-running DFB row
  (dfb_free_running-m4, 2369), not the SIL row (pi x 32520 = its 102.16 kHz linewidth).
- thai2018: max lasing temperature 230 K (gesn_microdisk_10um-m7, 3404); confinement 63 %, simulated (m8, 975).
- theurer2019: SiN facet far field 15.7 / 14.9 deg FWHM (sin_facet-m4, m5; 333, 334).
- theurer2020: ring#2 round-trip loss 0.19 dB (ring2-m2, 5293); ring#1 0.27 dB on the new row (5294).
- thomson2010: PDG ~0.6 dB at 1533 nm (er_bg_uli_amp_87mm-m13, 4248); signal enhancement ~63.0 dB (m14, 5519).
- tian2019: crosstalk ~20 dB measured (slot_adc_pbs-m18, 1404), ~18 dB simulated (m19, 1405), > 25 dB simulated (m20,
  1406); gap 250 nm (m22, 2655); slot width 180 nm (m23, 5603). Extra: > 30 dB simulated rotated powers (m21);
  TE-filter design row 25 dB and > 30 dB (pbs_te_filter_design-m4, m5).
- tian2020: mech frequency 2041 MHz Disk (disk_actuator-m6, 3463) and 2125 MHz Donut (donut_actuator-m3, 3464), COMSOL,
  derived (GHz -> MHz); mech Q ~1000 (disk_actuator-m7, 3485).
- tian2021: photon lifetime ~1.5 ns, derived by the paper from the 680 MHz linewidth (1 / 680 MHz). Placed on the
  resonator row sin_microring_r118-m5 that holds the 680 MHz linewidth (rows.csv said nonreciprocal.isolator; both
  classes allow it) (4417).
- tien2011: round-trip loss ~1 % -> 0.044 dB (adddrop_ring_r2mm_t80-m10, 5300). Skipped 5215 / 5216 (sidewall 4.75 nm,
  surface 0.175 nm rms): the Fig. 1 caption attributes these roughness values to ref. [15], the authors' earlier
  waveguide paper (rule 3, D259); the p.3 text says only that they 'are measured' by AFM / SEM without saying in this
  work. Coordinator call.
- tien2011a: nonreciprocal shift 0.1 nm, maximum with the magnet on the garnet (ceyig_ring_isolator-m7, 3970); the
  reference state of the shift (field off vs reversed) is not stated, recorded in the condition.
- tokushima2016: dual-center GC divergence 5.8 / 21.8 / 22.8 deg (dual_center_folded_gc_r11-m15-m17; 339, 342, 343);
  0.5-dB bandwidth 68 nm (m18, 502); directionality -1.47 dB -> 71.3 % (m19, 1730). Single-center values on the new
  design row (339-341).
- tossoun2018a: 10 Gb/s open eye at -8 V, 2 um wavelength (sample_c_10x50-m8, 1591); rows.csv '2 um device' is the
  wavelength.
- tossoun2024: switching energy SET 0.15 / RESET 0.36 pJ, mean of 4 devices (memresonator_ps-m7, m8; 5864, 5865).
- tran2019: white floor 650 Hz2/Hz, Fig. 12 label (gen1_dual_ring_laser-m13, 2365; text 65, pi x 650 = 2.04 kHz matches
  2.1 kHz); upper bound <= 70 Hz2/Hz (gen2_triple_ring_laser-m8, 2366).
- tran2022: CW lasing up to 185 C -> >= 458.15 K (fp_laser_hightemp-m6, 3392; top of the 25-185 C sweep).
- trappen2020: SiP facet 1/e2 half-angle 22 deg, author_estimate (imec_sip_edge_coupler-m2, 335). Locator p.5 (not p.6).

## For the coordinator

1. sundaram2024 5675 / 5676 skipped (split deviation, D401) against the audit reading; tien2011 5215 / 5216 skipped
   (ref. [15] attribution); sun2023 1899 skipped (effective-medium index).
2. Stale notes on untouched rows: sun2018 30 um rows still list '1-dB RF saturation output power' as not entered;
   tien2011 sin_wg_5p3um_t50 says 'RMS roughness: no registry parameter'; tahara2024 meta_gc_high_eff and tokushima2016
   uniform_gc_35nm_design still say there is no directionality parameter (the tahara 92.7 / 6.3 % split is
   input-referenced, not entered); tian2019 height_step_design reflection 'around -30 dBm' (unit as printed) not
   entered.
3. tanaka2009a soa_gate_switch-m7 holds a per-channel polarization-dependent gain (0.2-2.5 dB) as pdl_db; pdg_db now
   allows switch_fabric (SOA-gated path). Not changed here.
4. tian2020 HBAR resonances (4.13 / 8.7 GHz on damped_actuator, 4 GHz on disk_actuator) sit in mech_resonance_khz,
   while D851 mech_frequency_mhz names HBAR modes; not changed here.
