# eo_gf_20 batch report (2026-12-02)

Patch: `patch.yaml` (76 metric changes, 73 metrics added, 0 deleted, 10 component changes, 1 component added, 0 deleted).
Check: `eo_gf_check.py ... --papers datta2024,khalil2026,li2022b,li2026ba,multani2025,porto2026,rakowski2026,saxena2023,singer2025,yang2026`: run 1 313 changes, run 2 0 changes, errors 0.
Pending values: 3 of 3 resolved (khalil2026 drive_vpp_v; singer2025 VpiL and slot-waveguide loss). Basis conflicts: 1 (singer2025 m2), resolved.
D1024 (coordinator correction received mid-run) applied: two converted derived line-rate rows I had first deleted (li2026ba m8 552 Gb/s, saxena2023 m3 40 Gb/s) are kept, with conditions and the formula in notes.

## Per paper

| paper | metrics added | changed | deleted | components changed / added |
|---|---|---|---|---|
| datta2024 | 11 | 6 | 0 | 3 / 0 |
| khalil2026 | 5 | 5 | 0 | 1 / 0 |
| li2022b | 6 | 8 | 0 | 0 / 0 |
| li2026ba | 12 | 24 | 0 | 2 / 0 |
| multani2025 | 9 | 0 | 0 | 0 / 1 (side) |
| porto2026 | 4 | 2 | 0 | 1 / 0 |
| rakowski2026 | 6 | 13 | 0 | 0 / 0 |
| saxena2023 | 4 | 5 | 0 | 1 / 0 |
| singer2025 | 6 | 4 | 0 | 1 / 0 |
| yang2026 | 10 | 9 | 0 | 1 / 0 |

### datta2024 (Optica 2024, arXiv v2 text)
- Fab Columbia University (p.20 contributions: I.D., Columbia only, fabricated the device); facilities ASRC NanoFabrication Facility and Columbia Nano Initiative (p.19), as on the merged side ring.
- Added ring-bus gaps (350 / 450 nm), radius 50 um, SiN thickness 330 nm, delta n_eff 6.0e-4 at 30 V (device II, p.6), IL_pi/2 4.7 dB for device II (abstract, p.7; definition in the uncached supplement, noted).
- Probe / resonance wavelengths and biases stated: wavelength_inferred cleared, bias_v set. Row b Q 12000 basis derived -> measured (printed by the authors next to their measured 15.8 GHz linewidth).
- Not entered: phase change 0.46 / 0.50 pi (no modulator phase_shift_pi), V_pi/2 L_pi/2 0.045 V cm (half-wave product), delta k_eff -7.8e-4, breakdown 22 / 30 V (breakdown_voltage_v is photodetector-only), optical linewidth 15.8 GHz (no GHz linewidth for modulators), transmission variation 4.37 / 1.73 dB (see Q1).

### khalil2026 (arXiv 2602.17152v2)
- Fab imec (p.15 contributions; same as the merged side racetrack). Xplore cleanroom team thanked only (no facility).
- VpiL 0.874 V cm derived -> measured (printed own result from own shift / FSR / S11; Vp is calculated from S11-delivered power, noted). Dynamic ER condition corrected: 504 MHz sinusoidal modulation depth at the 3 dB point, not an eye.
- Added drive 0.47 Vpp (pending; 2 x 0.235 V peak, derived), resonance-dip extinction about 29 dB (Fig. 3(d), extracted_from_figure), radius 200 um, delta n_eff 2.084e-5 (Table S1), CSAR waveguide height 550 nm. Wavelength 1550.1 nm (Table S1) set.
- q_intrinsic 70k not added on the modulator row: already on the merged side row `cmp_khalil2026_racetrack` (basis measured there; D403 would say author_estimate, see Q4).

### li2022b (Opt. Express 2022)
- VpiL 1.1 V cm derived -> measured (abstract prints it as the fabricated device's result, D1019). 532 nm stated with all measurements.
- Added simulated Vpi 2.73 V, simulated VpiL 0.90 V cm, simulated bandwidth > 66 GHz (Fig. 4(f)), simulated Z0 about 52 ohm and n_rf about 1.98 (Fig. 4(d), 4(b), D454), measured SiO2 cladding 315 nm.
- Electrode gap left empty (5.9 um text vs 5.5 um caption, single mentions each). Fab empty (lab not named; authors at SCNU and ZJU). Electrical S21 6.4 dB bandwidth > 67 GHz and S11 < -20 dB not entered (registry gaps). CLTW electrode design (simulated > 120 GHz) not added as a design row (Q3).

### li2026ba (arXiv 2604.14836v1)
- Facility CMi and IPHYS cleanroom (p.8 acknowledgements); fab empty (passive fabrication sentences).
- Wavelengths 1550 / 1300 nm stated: inferred cleared. RF loss 4.6 dB/cm and Z0 42 ohm derived -> measured (authors' extraction from own S-parameters), wavelength fields removed (RF quantities). Group index basis extracted_from_figure -> simulated (D454).
- Geometry basis corrected to design_target: film 600 nm (purchased LTOI), etch 440, slab 160, electrode 0.8 um (no measurement named).
- Added wafer VpiL statistics (C-band mean 2.86, range 2.76-3.20; O-band mean 2.42, range 2.19-3.65; n = 11 from Fig. 2(c) labels), PAM8 184 GBd / PAM6 192 GBd (25 % SD-FEC), PAM4 176 GBd (KP4), net rates 332.6 (PAM4 KP4), 409 (PAM6), 361 (PAM4) Gb/s, cladding 1.5 um. Net 440.6 Gb/s derived -> measured.
- Not entered: AIR 468.1 Gb/s, S11 < -18 dB, bias stability to 10 mHz, predicted 100 GHz with impedance match (model of an optimized design).

### multani2025 (arXiv 2504.01920v1) - no modulator row
- EO transducer: no Vpi / VpiL, EO bandwidth from dc, ER or data result; per D1012 (holzgrafe2020) no modulator row. Registry gaps: transduction efficiency 0.82e-6, g0/2pi 707 Hz (efficiency) / 685 Hz (sideband ratio), 3 dB conversion bandwidth about 210 MHz, cooperativity.
- Side component added `cmp_multani2025_racetrack` (resonator.ring, lnos_rib): linewidth and kappa_ext of the three optical modes (Extended Data Table 1 p.22), FSR 105.25 GHz, LN 500 nm, etch about 300 nm; fab Stanford University (first-person Methods, all authors Stanford), facility SNSF + SNF (p.21). host_device_ids empty (no EO device row), see Q5.

### porto2026 (OFC 2026 Th1C.4)
- Fab Nokia (p.3 "We have fabricated", all authors Nokia; as merged side rows). 212 Gb/s derived -> measured.
- Added outer ER 3.53 / 3.48 dB and TDECQ 2.98 / 3.01 dB at SOA 60 / 160 mA (Fig. 3 table). These are transmitter (MZM + SOA) values, noted.
- Kept: design Vpi < 1.5 V and ER > 25 dB (design_target); 53 GHz design bandwidth not entered (not defined as 3 dB).

### rakowski2026 (OFC 2026 M2A.3)
- 55 GHz derived -> measured (authors' trend inside the measured range, D435); 70 GHz derived -> author_estimate (above the 67 GHz LCA range, D435). IL 3 / 1.8 dB derived -> measured, condition corrected (relative to off-resonance transmission, not a reference waveguide; low optical power, the 6 dBm belongs to the eyes). Capacitance 50 fF derived -> measured (S11 fit), optical wavelength removed.
- Slab 55 / width 400 nm basis measured -> design_target. Added NRZ 120 Gb/s with eye ER 2.6 dB, rib height 160 nm, radius 7.5 um.
- Fab empty: all authors GlobalFoundries, no fabrication sentence (gong2026 precedent; the benchmark affiliation rule may place it). Not entered: rOMA 5.5 / 4.5 dB (registry gap), RC estimate about 80 GHz (D1017), FSR 1.6 THz (fsr_ghz not allowed for modulators).

### saxena2023 (arXiv 2311.16174v1)
- Fab AIM Photonics, process "AIM Photonics MPW, APSUNY PDK" (p.2), platform soi (220 nm SOI stated); as on the merged side heater.
- Cj0 143 fF derived -> measured (fit of own S11 and C-V; checked against the Table I render), bias 0 V, wavelength removed. Added PAM4 20 GBd (printed 20 GSps) and NRZ 20 / 25 / 28 Gb/s rows; 40 Gb/s line-rate row kept (D1024).
- Not entered: PDK reference values (8 GHz/V, 25 Gb/s, > 4 dB ER, cited ref. 20), tau_c / tau_l (amplitude decay times, D1017), Rs / Rsub / Cox (no registry parameters).

### singer2025 (Opt. Express 2025)
- Fab AMF (p.5 die through AMF service); authors' poling not a second fab (D1012). No process name printed.
- Pending resolved: VpiL 0.1 V cm (printed 1 Vmm, p.7; unit converted, derived), slot-waveguide loss 28 dB/cm (2.8 dB/mm, p.16, cutback on un-poled material, derived).
- Basis conflict m2 (4.2 dB on-chip excess): kept derived. It is the Table 2 sum of separately measured test-structure losses (2.8 + 0.7 + 0.5 + 0.2 dB), equal to 10.8 dB minus the two PWB losses that are themselves the remainder.
- Added vpi_l_alpha 2.8 V dB (Table 1, p.15), 54 GBd PAM4 below KP4 (Fig. 4(b) caption), slot width about 140 nm, rail height 220 nm. 1550 nm carrier stated for the transmission rows.

### yang2026 (OFC 2026 M2A.6)
- Fab Zhangjiang Laboratory (p.1 "we have designed and fabricated", all authors there); process_name "300 mm silicon photonic platform, 40 nm process node" (printed, no foundry named).
- VpiL 0.66 derived -> measured (printed own result). Median statistic + n = 12 on bandwidth and IL (wafer maps). Wafer thicknesses measured -> design_target.
- Added die ranges (89.8-100.1 GHz, 1.46-3.71 dB, from the map labels), single-device static IL 2.9 dB (scope unspecified), 112 GBd NRZ ER 3.2 dB, TDECQ 1.05 / 1.8 dB, 135 GBd PAM-8 and 112 GBd NRZ symbol rates, PhC period 245 nm, FSR 4.04 nm. 400 Gb/s kept over the single 405 Gb/s figure label (D1020).

## Coordinator questions (with recommendation)

1. datta2024 residual intensity change of the phase-modulator operating point (4.37 dB over 6-18 V, device I; 1.73 dB, device II): full-swing static transmission change, but the device is used as a phase modulator. Recommendation: not an extinction_db (it is unwanted amplitude modulation, not an on/off ER); keep it in notes.
2. khalil2026 VpiL basis: I set measured (printed own result, D1019), although the drive voltage is calculated from the S11-delivered power and the IDT impedance. Recommendation: keep measured with the note; author_estimate only if the coordinator counts the S11-based Vp as a model input.
3. li2022b CLTW electrode design (full geometry in the Fig. 4 caption, simulated 3 dB bandwidth "can well exceed 120 GHz"): add a `row_kind: design` modulator row? Recommendation: no (simulated bound only, no other performance).
4. Side component `cmp_khalil2026_racetrack-m1` q_intrinsic 70000 is basis measured, but the coupling regime is only stated (critical), so D403 gives author_estimate. Recommendation: coordinator fix on the merged side row (cannot be patched from eo_mod).
5. multani2025 side racetrack has empty host_device_ids because the paper has no EO device row. Recommendation: accept (the check passes); the row is the optical cavity of a transducer.
6. porto2026 outer ER / TDECQ are measured after the on-chip SOA (transmitter output). Recommendation: keep on the modulator row with the condition; the SOA is part of the measured path on the same PIC.

## Registry gaps (value, locator, proposed parameter)

- Phase shift of a modulator in pi: datta2024 0.46 / 0.50 pi (p.4-6) -> `phase_shift_pi` extended to modulator (already listed, D1018).
- Half-wave product V_pi/2 L_pi/2: datta2024 0.045 V cm (p.1, p.7) -> `vpi2_l_v_cm`, voltage-length product for a pi/2 phase change.
- Imaginary effective-index change: datta2024 -7.8e-4 at 30 V (p.6) -> `delta_keff`.
- Breakdown voltage of a modulator: datta2024 22 / 30 V (p.5) -> extend `breakdown_voltage_v` to modulator.
- Optical linewidth in frequency for modulators: datta2024 15.8 GHz (p.5), khalil2026 5.63 GHz (p.7) -> extend `linewidth_mhz` to modulator.
- FSR in frequency for modulators: rakowski2026 1.6 THz (p.1) -> extend `fsr_ghz` to modulator (already listed, D1019).
- Relative OMA (dB, OMA normalized to input power): rakowski2026 5.5 / 4.5 dB at ER 3.5 dB (Table 1) -> `roma_db`.
- Electrical S11 and electrical S21 bandwidth: li2022b S11 < -20 dB, 6.4 dB electrical bandwidth > 67 GHz (p.6); li2026ba S11 < -18 dB, S21 -8.2 dB at 120 GHz (p.4) -> `s11_db`, `bw_electrical_6db_ghz` (S11 already listed, D1019).
- Achievable information rate: li2026ba 468.1 Gb/s PAM8 at 180 GBd (p.6) -> `air_gbps`.
- Transducer figures: multani2025 eta_OE 0.82e-6, g0/2pi 707 Hz and 685 Hz, conversion bandwidth about 210 MHz, cooperativity 1e-5 (p.6, p.22) -> `transduction_efficiency`, `g0_hz`, `conversion_bw_mhz` (g0 already listed, D1018).
- Equivalent-circuit elements: saxena2023 Rs 79.28 ohm, Cox 65.3 fF, R_Si 1.4 kOhm, Cpad 20.3 fF, Vbi 1.328 V (Table I) -> `series_resistance_ohm` and others (low priority).

## Missing orgs
None. All fab / facility orgs used are in the registry (org_columbia_university, org_advanced_science_research_center_nanofabrication_facility, org_columbia_nano_initiative, org_imec, org_center_of_micronanotechnology, org_epfl_institute_of_physics_cleanroom, org_stanford_university, org_stanford_nano_shared_facilities, org_stanford_nanofabrication_facility, org_nokia, org_aim_photonics, org_amf, org_zhangjiang_laboratory).

## Judgment calls
- D1019 applied throughout: VpiL, line and net rates the paper prints as its own results moved to measured (khalil2026, li2022b, li2026ba, porto2026, yang2026). Values the authors extract with standard fits of their own data (S11 capacitance, S-parameter RF loss and Z0) also moved to measured (Contract v4).
- Geometry the paper states with no measurement named moved from measured to design_target (li2026ba, rakowski2026, yang2026).
- RF / electrical rows (RF loss, Z0, n_rf, capacitance) had the device's optical wavelength removed.
- No values were computed by me beyond unit or prefix conversions and the peak-to-peak doubling of khalil2026 (0.235 V peak -> 0.47 Vpp, derived).
