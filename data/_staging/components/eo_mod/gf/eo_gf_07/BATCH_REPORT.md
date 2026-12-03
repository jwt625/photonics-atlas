# eo_gf_07 batch report

Date: 2026-12-02. Papers (10): axline2026, hu2026, levy2026, li2020, mao2022, powell2024, qiu2026a, sayem2026a, wang2026a, yu2024.

Check: `scripts/eo_gf_check.py ... --papers <10 papers>`: run 1 304 changes, run 2 0 changes, errors 0 for this batch (15 errors in the full tree belong to other batches' papers).

## Counts

| paper | components changed | metrics changed | metrics added | metrics deleted | attributes del / add |
|---|---|---|---|---|---|
| axline2026 | 6 | 12 | 6 | 0 | 0 / 0 |
| hu2026 | 0 | 11 | 21 | 0 | 0 / 0 |
| levy2026 | 1 | 3 | 1 | 1 | 1 / 1 |
| li2020 | 3 | 14 | 3 | 0 | 0 / 0 |
| mao2022 | 1 | 9 | 9 | 0 | 0 / 0 |
| powell2024 | 1 | 11 | 1 | 0 | 0 / 0 |
| qiu2026a | 1 | 4 | 7 | 0 | 0 / 0 |
| sayem2026a | 6 | 6 | 0 | 0 | 0 / 0 |
| wang2026a | 2 | 12 | 4 | 0 | 0 / 0 |
| yu2024 | 4 | 6 | 3 | 0 | 0 / 0 |
| total | 25 | 88 | 55 | 1 | 1 / 1 |

## Pending and basis conflicts

- Pending resolved (1 of 1): levy2026 drive_vpp_v, added as m5 = 1.8 V approx, derived (2 x Vdd 0.9 V differential CMOS driver; p.1 Sec. A, p.2 Fig. 2); drive attribute not_applicable -> differential.
- Basis conflicts in this batch: none.

## Fab / facility (Contract v7)

- levy2026 mod_a: fab org_intel (acknowledgement: Intel's Fab11x for chip fabrication).
- qiu2026a: fab org_lumiphase, process "Lumiphase 200 mm BTO process" (p.1 Sec. 2).
- wang2026a mod_a: fab org_amf, process AMF High-Performance platform with LPCVD SiN, 200 mm SOI. mod_b: no org named for that device, left empty.
- powell2024: fab org_harvard_university ("we design and fabricate", single author org); facility org_center_for_nanoscale_systems.
- li2020: fab org_university_of_rochester (first-person process step, single author org).
- yu2024: fab org_zhejiang_university (Contributions: named authors fabricated the modulator); facility org_zju_micro_nano_fabrication_center (technical-support acknowledgement).
- sayem2026a: fab org_nokia_bell_labs on all 6 rows (Author contribution, all authors Nokia Bell Labs).
- Left empty: hu2026 (unnamed 12-inch CMOS foundry), mao2022 (passive voice; NANOLN is the wafer supplier), axline2026 (two author orgs, see Q8).

## Main changes per paper

- axline2026: 6 warm (room-temperature) tuning_efficiency rows m8 from Table B.1 GHz/V x lambda^2/c (5.28, 4.82, 4.31, 5.04, 5.45, 5.85 pm/V; conversion wavelength inferred = cryogenic operating wavelength). Cold rows m2: condition below 4 K plus per-device operating temperature (2.8 K / < 1 K), wavelength stated (Table B.1 operating condition, checked on the p.16 render). fsr_nm rows m1: wavelength stated; notes record that the FSR is a Table B.1 design property (basis of the stated value: design_target).
- hu2026: conditions and bias on 10 rows; tuning basis measured (24.5 pm/V printed); 21 added rows: bandwidth at the 5 dB / 4 dB operating points, wafer-map bandwidth / ER / tuning / VpiL (n 9), q_intrinsic range, linewidth, 32 / 80 Gb/s error-free, 200 NRZ / 360 PAM4 data rates, TDECQ 1.87 / 2.66 / 3.62 / 3.37 / 3.42 dB, energies 0.78 fJ/b, 16 fJ/b, 4.44 fJ/b.
- levy2026: energy 0.92 pJ/b deleted (CMOS driver energy including serialization and clock; excluded by the parameter definition); O band stated on m1-m3, bias -1.5 V.
- li2020: class modulator.ring -> modulator.cavity on mod_a/b/c (photonic-crystal nanobeam, D1000); geometry basis design_target; added injector period range 450-550 nm, q_loaded 30300 at 1604.13 nm, photon lifetime 0.011 ns derived.
- mao2022: 1550 nm stated on 6 rows; 100 GBd symbol rate basis derived -> measured (title prints 100-Gbaud); added dynamic ER 3.8 / 3.0 dB, data rates 100 OOK / 84 OOK / 168 PAM4, phase-shifter IL 0.9 dB author_estimate, simulated velocity-mismatch bandwidth 79.7 GHz, a-Si strip 70 nm and cladding 1.6 um design_target.
- powell2024: 737 nm stated on m1-m6; geometry basis design_target on m8-m11; cladding 0.8 um added.
- qiu2026a: wavelength stated, temperatures 303.15 K; added bw6db 25 GHz approx at 358.15 K, 105 GBd DP-64QAM and 120 GBd DP-16QAM symbol rates, net rates 837 / 871 / about 1000 Gb/s, tuning power < 5 mW author_estimate. The 0.4 V packaged Vpi stays out (includes the driver).
- sayem2026a: Vpi conditions (DC sweep, hot-plate temperature); bw3db > 50 GHz basis measured -> author_estimate (bound rests on an assumed 1 dB roll-off below the 3 GHz start).
- wang2026a: Table I band on VpiL / BW / IL / data-rate rows; drive 2.5 Vpp at the MZM input; mod_a z0 50 ohm design_target; mod_b TDECQ 2.6 dB, 100 GBd PAM-4, length 2500 um derived.
- yu2024: 1550 nm stated on Vpi / VpiL rows with state conditions; added VpiL 1.70 (S1) and 0.70 (S2) V cm derived; r_eff 101 pm/V (S3) author_estimate.

## Registry gaps (parameter not allowed for modulator)

| paper | value | locator | proposed parameter |
|---|---|---|---|
| mao2022 | confinement factor 73 % in LN, simulated | p.4 | confinement_factor_pct |
| mao2022 | effective mode area 0.49 um2, simulated | p.4 | mode_area_um2 |
| mao2022 | 200 um adiabatic tapers; 0.8 mm Y-branch length | p.4 | taper_length_um |
| li2020 | elliptical holes hx 270 nm, hy 490 nm | mod_a component notes | hole_diameter_nm |
| li2020 | EO modal volume 0.58 um3 = 1.52 (lambda/n)^3, simulated | mod_a component notes | mode_volume_lambda_n3 |
| hu2026 | series resistance about 31 / 32 ohm at 0 / -3 V, simulated | p.39 Supp. Note 1 | series_resistance_ohm |
| hu2026 | 1.5 K operating temperature range, 64 GBd NRZ, bias-free, 1313.56 nm | p.45 Fig. S6 | temperature_window_k |
| powell2024 | < 2 dB optical power drift over 16 min at quadrature, 4.3 dBm on-chip | p.1 abstract; p.2 Sec. III, Fig. 2(b) | bias_drift_db |
| axline2026 | cooperativity C_eo 6.2e-5 to 0.021 per device | p.16 Table B.1 | cooperativity |
| axline2026 | g0/2pi 54-1150 Hz per device | p.16 Table B.1 | g0_hz |
| axline2026 | microwave Q_int / Q_ext per device | p.16 Table B.1 | q_microwave |
| axline2026 | on-chip conversion efficiency about 0.04 % | p.2 | conversion_efficiency_pct |
| axline2026 | transduction 3 dB bandwidth 15 +/- 1 MHz (Device 1) | p.6 | transduction_bandwidth_mhz |

Values for mao2022, li2020, powell2024 and axline2026 are recorded in the component notes; the two hu2026 gaps are only in this report.

## Missing orgs

None. All fab and facility ids used exist in the registry. org_miraex exists (needed only if Q8 is accepted).

## Coordinator questions

1. levy2026 energy 0.92 pJ/b deleted because it includes serialization and clock. Recommendation: keep it deleted; reconsider if a system-energy parameter is added.
2. li2020 class ring -> cavity for the photonic-crystal nanobeam (D1000). Recommendation: accept.
3. li2020 fab from a first-person process step ("we used diluted HF to undercut") with a single author org. Recommendation: accept as first-person fabrication.
4. yu2024 r_eff: 101 pm/V (abstract, Fig. 4(d)) vs 69 pm/V (p.11 text) for the same state S3. Entered 101 as author_estimate with the conflict in notes. Recommendation: keep 101 (two locators); flag for an erratum check.
5. sayem2026a bw3db > 50 GHz changed measured -> author_estimate. Recommendation: accept (the bound rests on an assumed roll-off outside the measured span).
6. hu2026 q_intrinsic 1315-1600 is a wafer range the authors label intrinsic Q. Entered author_estimate. Recommendation: accept.
7. wang2026a mod_b fab left empty (AMF is named only for mod_a). Recommendation: keep empty.
8. axline2026 fab: "we fabricate" with authors at Miraex SA and EPFL; acknowledgements name Miraex' photonics platform. Recommendation: org_miraex if the coordinator reads the acknowledgement as a platform statement; otherwise keep empty (current).
9. axline2026 warm tunability rows use the cryogenic operating wavelength for conversion (room-temperature wavelength not stated), wavelength_inferred true; temperature_k empty (room temperature not given as a number). Recommendation: accept.
