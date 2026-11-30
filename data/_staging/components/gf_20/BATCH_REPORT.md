# gf_20 registry back-fill report (D851), 2026-11-29

Input: `rows.csv`, 88 skipped values from 40 `lit` sources (yu2023b ... zhang2025d). Every value was re-checked in the
source text and, for figure or table values, in the page renders (zhang2013b Fig. 2(b), zhang2014a Table I, zhang2015
Fig. 1(c), zhang2016a Fig. 1(b), zhang2019f p.6, zhang2022f Fig. 4). Metric ids below drop the `cmp_lit_` prefix.

## Totals

- rows.csv: 88 rows; 88 entered (none skipped). Some rows map to several metric rows: 1104 (two printed widths), 1449
  (worst entry of a 12-entry table; all 12 entered), 1946 (range over wavelength split into the 7 other printed per-
  wavelength Fig. 4 slopes), 3860 (N 40-90 split per sibling design, 8 rows), 3861 (Nt and N).
- `patch.yaml`: 148 add_metrics on 61 copied components, plus 47 `components:` notes rewrites (only the sentences that
  called a now-entered value not entered / no parameter / registry gap; org, fab and facility sentences unchanged).
  components.csv / component_metrics.csv hold the 62 touched merged rows (61 with new metrics, plus
  zhang2017b_vernier_ring_laser with a notes rewrite only) unchanged with all their current metrics, plus the new row
  below.
- New components: 1 (2 metrics), written directly to components.csv / component_metrics.csv.
- Extra values found during back-fill (same D851 parameters, same pages): 46 metric rows (incl. the 11 further Table I
  entries of zhang2014a).
- Validation on a scratchpad copy: patch 195 changes, re-run 0 changes; `merge_component_staging.py --replace
  --dry-run`: 0 errors (two pre-existing duplicate warnings on guo2024a / ni2025b, other sources).

## New components

| component_id | why |
|---|---|
| cmp_lit_zhang2017b_iii_v_si_taper | row 292: simulated tip reflectivity below -40 dB of the III-V-to-Si adiabatic taper (p.7); earlier geometry-only, no row. waveguide_platform.transition, platform other, fab org_ghent_university (as the laser). m1 back_reflection_db 40 gt (1560-1600 nm inferred), m2 tip_width_nm 500. |

## Per paper

- yu2023b: min feature > 130 nm per the fabrication process (bent_dc_1550-m15, 3618). Extra: same Sec. II rule on the
  2 um design (bent_dc_2000-m17). Note: the printed minimal gaps (~110 / ~100 nm) are below the 130 nm rule (conflict
  kept, D417).
- yu2025: hole diameter 100 nm (dual_pol_mode_splitter-m34, 2915).
- yuan2023: width tolerance -10..+10 nm, simulated, criterion IL increase < 1 dB for TE (swg_dpmoc-m18, 2083).
- yulaev2019: focal distance 75 um measured (+/-2.5 um in notes) and 72.7 um simulated (ms_focusing-m3, m4; 2287, 2288).
- zafar2018: Rmin 1 / 1.3 / 1.5 um (design_a-m13, design_b-m6, design_c-m13; 3558-3560). Extra: Rmin 1 um on the
  theta 30 / 45 / 90 deg siblings, constant |R| 2 / 3 um on the two comparison designs.
- zali2026: PDG on switch_8x8: < 3 dB C band (m7, 4251); 1-1.9 dB path 1I-5O (m8, 4252); 2I-8O 2.1 dB at +8.6 dBm
  (m10, 4253) and 3.4 dB at +4.6 dBm (m11, 4254). Correction: the report gave the two 2I-8O values without input
  power; the text ties 3.4 dB to the 4.6 dBm input. Extra: 1I-5O mean ~1.5 dB, per-path bounds (3I-2O, 4I-8O, 5I-4O,
  7I-8O, 8I-3O), current-sweep ranges (Fig. 6, 7), and OSNR (osnr_db, switch output: > 40 dB C band, 44-54 dB at 1530
  nm, 50-55 dB at 1570 nm, Fig. 6(e) 44-47 / 46-49 dB). The text cites Fig. 5(d) for the 4I-8O PDG; the panel is
  Fig. 4(d) (noted). No RBW printed.
- zanzi2019: rows sit on g2_switch (push-pull ams AG switch; rows.csv said mzi_mesh, merged class is switch_fabric.other):
  switching energy 3.5 / 0.856 pJ (m20, m21; 5894, 5895), energy per switched bit 0.117 / 0.018 pJ/bit from 117 / 18
  fJ/bit (m22, m23; 1991, 1992); all author_estimate (fitted capacitances, 25 % transition probability).
- zeng2019: 35 Gb/s open eye at -6 V (apd_3t_gap300-m18, 1583). Extra: 25 Gb/s BER 1e-12 (m19).
- zeng2023: 43.75 pm/nm measured and 50 pm/nm simulated vs WMMI (ammi_cwdm-m32, m33; 763, 764). Extra: 0.6 pm/nm vs
  WTaper1, simulated (m34).
- zeng2026: output pulse energy 5.3 nJ -> 5300 pJ on-chip (amp_55mm-m18, 4717). Extra: 4400 pJ on-chip at max peak
  power, 2600 pJ measured in fiber before the supercontinuum waveguides (m19, m20).
- zhan2021: PER > 30 dB bandwidth ~22 nm (pbs_pimmi_abg-m7, 1305).
- zhang2013b: simulated back-reflection 27..37.5 dB over 1500-1580 nm (pso_taper_crossing-m15, 232). Correction: Fig.
  2(b) read -26.8 to -37.5 dB (report 27-37).
- zhang2014a: Table I crosstalk, 6 neighbours x TE / TM (multicore_wg-m11 to m22; worst 40.7 dB TM L3-C2 = row 1449).
  Extra: simulated > 40 dB at 5 cm (m23). Crosstalk wavelength not stated: 1550 nm inferred.
- zhang2014b: confinement 88 % in Ge, simulated (floating_ge_pd-m22, 992). Extra: 40 Gb/s NRZ open eyes, -4 to -16 V
  (m23, data_rate_gbps; was listed as not entered in the notes).
- zhang2015: corrugation depth 75 nm per side, both sidewalls in phase (tbg_fpf-m24, 1129); confirmed by Fig. 1(c)
  labels 500 / 350 nm.
- zhang2015a: group-delay span 228 / 236 / 241 ps and dispersion 20.7 / 11.8 / 8.3 ps/nm measured on the three
  chirps; simulated 220 ps / 11 ps/nm (500-550 nm) (rows 1766-1769, 2757-2760). Dispersion basis derived (authors'
  delay / bandwidth). Extra: design delay 223 ps (500_550-m14).
- zhang2016: gap 140 nm (2653), PCE 96.9 % at 1564 nm (4527), bend radii R0 3 um and R3 14 um (4876, 4877) on
  psr_bent_dc-m12 to m15.
- zhang2016a: shared design on gacc_pbs_n80 (notes say shared geometry lives there): Delta W_A / Delta W_B 137 / 123 nm
  (1104), duty 0.52 as printed, part not defined (2196), gap 65 nm (2673), input bend 18 um (3561), period 344 nm
  (4331); N per sibling row 40 / 50 / 60 / 70 / 70 / 70 / 80 / 90 (3860).
- zhang2017a: ring-down photon lifetime 4.2 ns (racetrack_best-m10, 4420), 1590 nm inferred.
- zhang2017b: row 292 on the new component (above).
- zhang2018a: dark-mode lifetime 2 ns and cavity lifetime ~1.6 ns (photonic_molecule-m16, m17; 4430, 4431), 1604 nm
  inferred.
- zhang2019b: comb span > 80 nm (eo_comb_10ghz-m3, 914; level not stated); comb-line SNR > 40 dB near the pump, OSA
  20 pm (m4, 4062; Methods mention about 20 dB observed in Fig. 2b, D417); round-trip intrinsic loss -10 log10(0.95) =
  0.223 dB (racetrack_10ghz-m14, 5292).
- zhang2019c: nonreciprocal shift 15 pm -> 0.015 nm (sin_te_ring_isolator-m6, 3966); length_um 150 (ring straight,
  m7, 5413), 968 (si_te_mzi_isolator-m7, 5414), 830 (si_tm_mzi_isolator-m8, 5415).
- zhang2019e: switching energies 10 / 8.2 nJ -> 10000 / 8200 pJ, author_estimate (gst_mmi_switching_demo-m12, m13;
  5871, 5872).
- zhang2019f: emission rate 23 dB/cm on the SiN-assisted grating test structure (opa_24el-m15, 1951).
- zhang2021a: 1.23 W mean phase-shifter power per steering state (opa_64ch-m13, 4563).
- zhang2021c: il_er_bw > 80 nm as printed in the abstract / Table 2 (am_pbs-m20, 1306), conflict with the Sec. 3
  window kept in notes (D417); gap 500 nm (2674), N 4 (3866), strip period 120 nm (4334) as m22-m24. Extra: PER > 20 dB
  window 1520-1595 nm = 75 nm (extinction_bw_nm, m21), f 0.5 (m25); starting design t100: period 100 nm, N 5, f 0.5.
- zhang2021d: f 0.675 (2197), Nt 25 and N 20 (3861), period 318 nm (4332) on the polarizer (m15-m18). The paper's f
  is the bar fraction (larger f narrows the gaps).
- zhang2022: LP02 excess loss ~0.25 dB at 2 um radial offset at both splices, simulated, scope device_total
  (msi_bf_fifo-m21, 3654).
- zhang2022a: ADC gap 95 nm on the design demux (te2_filter_adc_demux_design-m5, 2589).
- zhang2022b: ER > 15 dB bandwidths 82 / 56 nm (tmi_diplexer-m24, m25; 1330, 1331), ff 0.37 (paper defines ff as the
  Si ridge fraction; 2209), slot width 60 nm (5609). Extra: simulated 65 / 50 nm ER bandwidths; min_feature_rule 60 nm
  (planned process minimum feature, p.2-3).
- zhang2022c: residual sweep nonlinearity 0.026 % up / 0.02 % down (dbr_soa_laser-m18, m19; 843, 844); SOA tilt 7 deg
  (m20, 2101).
- zhang2022e: bonded III-V surface RMS 1.39 nm, AFM (ingaas_apd-m11, 5200).
- zhang2022f: Fig. 4 cutback slopes per wavelength 1500-1620 nm (sin_assisted_grating-m9 to m16; 1944 at 1550 nm, 1946
  range); mean ~15.1 dB/cm (m17, 1945); simulated ~15 dB/cm (m18, 1947).
- zhang2023b: 3-dB lateral tolerance +/-3.53 um (interchip_coupler-m16, 6224). The existing m15 (tol_1db) notes still
  say 'no 3-dB parameter'; metric notes were not in scope of this patch.
- zhang2023d: threshold current density < 2360 A/cm2 (dfb_pa-m17, 6087); qualifier lt follows 'threshold below 80
  mA'.
- zhang2023f: lasing up to 110 C -> 383.15 K, qualifier ge (fp_laser-m4, 3407).
- zhang2024b: write energy 5.05 nJ -> 5050 pJ, Table 1 'This work', method not stated (fe_ring_ps-m12, 5867).
- zhang2024c: OSNR > 70 dB of the injection-locked DFB amplifier output (il_dfb_amplifier-m4, 4063).
- zhang2025d: Wg 100 nm on the ADC (adiabatic_adc-m4, 2594) and the PBS (mcbg_adc_pbs-m26, 2656); Lambda0 390 nm and
  chirp-start Lambda1 120 nm (m27, m28; 4321, 4322). N1 / N2 not entered (text 30 / 20 vs Table 1 20 / 30).

## For the coordinator

- Not entered although D851 now allows them (judgment, no rows.csv entry): zhang2025d N1 / N2 (printed conflict),
  zhang2021d minimum feature > 100 nm (min_feature_nm, not a rows.csv parameter), yu2023b width tolerance +/-10 nm
  (generic, D49 per the lit_261 audit).
- New metric rows of new components carry no `why` column; row 292 is cited in the component notes and here.
