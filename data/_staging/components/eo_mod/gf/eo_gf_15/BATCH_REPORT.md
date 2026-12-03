# eo_gf_15 batch report (DevLog-021 gap-fill), 2026-12-02

Papers: celik2022, chen2024, deng2026a, hillier2025, liu2023, luan2026a, meng2023, ulrich2025, weckenmann2026, yang2022.
Patch: `patch.yaml` (17 component ops, 91 metric changes, 64 metrics added; no deletions, no attribute ops, no new
components). Check: `eo_gf_check.py patch.yaml --papers <10 ids>`: run 1 251 changes, run 2 0 changes, 0 errors.
Page-1 titles match the source rows for all ten papers. No basis_conflicts.csv rows for this batch.

## Per paper

### celik2022 (1 component op, 5 changed, 3 added)
- Facility SNSF + SNF on the modulator row (p.8 acknowledgments, as on the merged side rows); no fab sentence names an org.
- Wavelength stated with Vpi / VpiL / ER / loss (780 nm, p.5-6) and TE input (Fig. 4(b)); S21 conditions (8 dBm RF, 1 mW
  optical, span to about 10 GHz in Fig. 4(d)).
- Added: footprint 0.35 mm2 (350000 um2, derived), 0.75 um PECVD cladding (buffer_oxide_um), simulated VpiL about 1.3 V cm at the
  1 um gap (Fig. 4(a), simulated, reading +/-0.05).
- Not entered: 12 deg etch angle (reference axis not stated); 1e-4 dB/cm simulated metal absorption (a loss term, notes);
  "mW-level power handling" (no tested limit); 1 um electrode-to-waveguide gap (registry gap R1).

### chen2024 (no rows)
- SSB modulator paper (FC-SSB / CS-SSB with on-chip delay lines). No Vpi, EO bandwidth, ER, IL or data result is stated; the
  results are sideband suppression 22.1 dB (FC-SSB, 50 GHz device, p.6), 17.6 / 18.0 / 20.6 dB (25 GHz device, p.6), CS-SSB
  16.6 / 16.8 dB (p.9) and 22.5 / 16.9 dB (50 GHz device, p.10; abstract order), 3 dB working bandwidths 6.75 GHz at 27 GHz
  (p.7) and 5.75 GHz at 23 GHz (p.9). All are registry gap R4; no modulator row created (D1012 precedent). Waveguide crossing
  values are from the authors' earlier work (ref. 44, rule 3). Thermal phase shifters, delay lines: no stated values.

### deng2026a (2 component ops, 12 changed, 8 added)
- process_name "40nm SiPh, 300mm SiPh platform" (as printed, p.1-2); fab empty (no org named, D80b).
- VpiL 1.5 V cm: statistic median removed, basis measured -> author_estimate (origin not stated, p.1 Sec. 2).
- Dynamic ER 3.38 dB: statistic median removed (single eye). Bias -3 / -6 V on the two bandwidth rows.
- Energy 2.47 pJ/b: paper prints the stored unit; note corrected (831 mW / 336 Gb/s, driver included, derived kept).
- Geometry: 220 nm Si layer and 2 um BOX measured -> design_target; length notes (design).
- Added: NRZ ER 4.05 dB; data rates 112 / 224 / 280 Gb/s; TDECQ 1.25 dB (Fig. 4(c)); wafer-map median 38.0 GHz and range
  35.7-43.0 GHz over 12 dies (Fig. 2(d) inset, bias unlabelled); design Z0 65 ohm.
- Not entered: RLM 94.4 % (registry gap R5); 33 ohm MZM impedance (definition not stated); simulated overall E/O bandwidth > 70 GHz
  with the driver CTLE (driver + modulator); loading period Tp 50 um etc. (no parameter; stays in core_material).

### hillier2025 (7 component ops, 14 changed, 7 added)
- Fab org_smart_photonics + process_name "JePPIX PDK, SMART Photonics InP generic platform (MQW modulator-stack adaptation)"
  on the 7 fabricated rows (p.5); design row unchanged.
- TE polarization on Vpi / ER rows; 2 mm Q2 / Q3 bias stated as figure readings in notes; data-row conditions (2.7 Vpp, about
  13 V bias, 25 % OH HD-FEC); design row bias -10 V and 50 ohm conditions.
- Added: per-row VpiL derived = Vpi x design length (1.19, 0.31, 1.40, 0.80, 0.56 V cm; Fig. 2(d) plots the same values and the
  conclusion range 0.31-1.4 V cm spans them); PAM4 160 GBd symbol-rate row; OOK 192 Gb/s data row.
- Not entered: ERs of 1 mm Q2 (text 17.0 vs Fig. 2(a) 15.4 dB) and 2 mm Q1 (text 15.4 vs Fig. 2(b) 16.1 dB) and 2 mm Q1 bias (text
  7 V vs figure 3.6 V): text-figure conflict, kept in notes (D159); joint VpiL 1.3 +/- 0.1 V cm (two-device mean); EE -6 dB
  bandwidth 80 +/- 8 GHz (p.7) and model 93 GHz at 10.6 V (Supplement, not cached) (registry gap R2); EO response inset
  about 90 GHz (adapted from ref. 25, rule 3); microwave index 4.5-3.0 (figure trend only); 1 mm data points (figure only).

### liu2023 (4 component ops, 24 changed, 19 added)
- Fab org_zhejiang_university and facility org_westlake_center_for_micro_nano_fabrication on the 4 modulator rows (p.9 author
  contributions, p.8 acknowledgments; same as the merged side rows).
- Tuning efficiency 9.6 pm/V: paper prints pm/V -> basis measured (D1008 restore). Length about 100 um printed in um -> design_target.
- width_nm 2000 condition corrected to the effective MWG width W (not a rib top width). Drive / symbol-rate / data-rate conditions.
- Added per channel: dynamic ER at 40 Gb/s (2.99 / 3.11 / 2.96 / 3.12 dB), 40 Gb/s and 80 Gb/s OOK data rows, 1.8 Vpp drive at
  40 Gb/s, sidewall angle 60 deg (pending value resolved: printed 30 deg from vertical, p.4 / p.5; 90 - 30, derived).
- Not entered: chip footprint 0.3 x 2.8 mm2 (four-channel chip, not one modulator); channel 4 PAM4 100 Gb/s (eye described as worse).

### luan2026a (2 component ops, 12 changed, 6 added)
- Fab org_technical_university_of_denmark (p.7 author contribution: first author led the fabrication; as on the side rows);
  DTU Nanolab staff thanked for training only (no facility).
- Device A bandwidth: 2000 nm stated (p.5), method and span in condition. IL 0.6 dB measured -> author_estimate (introduction only,
  origin and definition not stated). Length 6 um printed in um -> design_target; BOX 2 um measured -> design_target; width_nm
  condition = strip width of the slot waveguide.
- Added: slot width 50 nm, Si core 220 nm (both devices), 20 Gb/s eye (A, Fig. 3(e)), 40 Gb/s eye (B, Fig. 4(e)).
- Not entered: static modulation efficiency 0.22 / 0.2 dB/um (registry gap R3); about 10 fJ/bit (CV^2/4, band assignment
  ambiguous, p.5, Q5); calculated bandwidth "up to" / "over" 150 GHz (simulation, inconsistent qualifier); 700 nm
  electrode-to-waveguide distance (R1); 110 nm graphene overlap (no parameter); 50 nm design vs 35 nm Methods dielectric.

### meng2023 (0 component ops, 14 changed, 11 added)
- VpiL 1.02 measured -> derived (authors' 2.04 V x 0.5 cm, p.9). Design cross-section (h 260, s 240, w 2 um, ITO gap 3 um,
  Au 1.4 um) measured -> design_target (no measurement stated). Length notes (design). Eye / BER conditions.
- Added: IL 2.9 dB at 1310 nm (scope unspecified; grating-coupler inclusion not stated, p.8-9); dynamic ER 4.15 / 2.81 / 2.32 /
  1.98 dB (80 OOK, 112 OOK, 112 PAM4, 224 PAM4); data rates 56 / 80 / 112 OOK and 112 PAM4; 100 nm SiO2 buffer; Au gap 5 um.
- Fab / facility: no statement in the paper (fab empty). Not entered: 23 ohm termination (no Z0 statement); ITO film n, k and
  conductivity (material values); Table 1 rows of other works (rule 3).

### ulrich2025 (1 component op, 5 changed, 6 added)
- Fab org_imec (p.14 author contributions: A.U. fabricated the EO sample; all authors at imec; as on the side rows). E-beam
  lithography team thanks = staff (no facility).
- VpiL 1.04 and r_eff 345 pm/V derived -> author_estimate: both rest on the simulated 43 % confinement and the 0.81 meander
  correction computed for an assumed fully poled film (p.22 Eq. 20-22); same treatment as falcone2026 (eo_gf_06).
  Wavelength "around 1470 nm" stated (p.17 Supp. 4.1) on the performance rows. width_nm condition = PMMA strip width.
- Added: r_eff 140 pm/V at 1.6 V/um (p.6-7), 134 pm/V 1 kHz small signal (p.22 Supp. 4.3), 280 pm/V uncorrected (p.22);
  as-measured VpiL 1.29 V cm (derived: 0.084 V/um x 10 um x 1.537 cm, Q4); PMMA thickness 480 nm (core_thickness_nm);
  Cr/Pt electrode 0.17 um (derived).
- Not entered: coercive field 0.6 V/um (registry gap R6); permittivity 2700 / 2500 (material); material loss < 5.5 dB/cm
  (material value, side rows hold the cutback); limited ER (no number).

### weckenmann2026 (0 component ops, 2 changed, 2 added)
- O-band stated (p.1): wavelength_inferred cleared on the band-only rows; drive and QPSK 110 GBd conditions.
- Added: 16-QAM per-subcarrier symbol rates 95 GBd (24 % SD-FEC) and 75 GBd (20 % SD-FEC, also after 20 km), derived from the
  two-chip totals 190 / 150 GBd split over two equal subcarriers (Q6).
- Not entered: Q 5300, 10.7 dB resonance depth, 54 GHz 6-dB bandwidth, 100 um footprint (cited from the authors' ref. 11, rule 3);
  net 612.9 Gb/s and 500 Gb/s and 3.06 Tb/s/mm (two-chip super-channel totals, hulyal2026 ruling D1015).

### yang2022 (0 component ops, 3 changed, 2 added)
- Transmission rows: 1549.93 nm stated (p.4), BER criteria in condition. Z0 "around 50 ohm" stated in text -> measured.
- Added: PAM-4 200 Gb/s (BER 3.2e-3); slab thickness 400 nm (pending value resolved: 600 - 200 nm, both main text p.1-2).
- Fab empty (passive fabrication sentences, no org); Keysight open-lab staff helped with S-parameters (measurement support, not
  a facility, D1012). Not entered: EE S21 roll-off 4.5 dB at 110 GHz and S11 < -15 dB (R2); 1 um over-cladding (not between
  waveguide and electrodes); design VpiL 2.37 from Fig. 3(d) (same number as the measured-derived row).

## Pending values
- liu2023 sidewall_angle_deg 60 (x4): entered, derived from the printed 30 deg to the vertical (p.4, p.5).
- yang2022 slab_thickness_nm 400: entered, derived from main-text film and etch depth (p.1-2).

## Registry gaps (value, locator, proposed parameter)
- R1 `electrode_waveguide_gap_um` (edge of electrode to edge of waveguide): celik2022 1 um (p.6); luan2026a 0.7 um (p.4);
  hillier2025 design 0.3 um (p.11).
- R2 `ee_bw6db_ghz` / `ee_rolloff_db` (electrical-electrical S21 of the drive line): hillier2025 80 +/- 8 GHz at 0 V (p.7);
  yang2022 4.5 dB at 110 GHz (p.3).
- R3 `eam_efficiency_db_per_um` (static absorption change per length over a stated voltage span): luan2026a 0.22 dB/um at
  2 um (p.4), 0.2 dB/um at 1.55 um (p.5).
- R4 `sideband_suppression_db`, `sideband_carrier_suppression_db`, SSB working bandwidth: chen2024 (values above, p.6-10).
- R5 `rlm_pct` (PAM4 ratio level mismatch): deng2026a 94.4 % (p.3, Fig. 4(c)).
- R6 `coercive_field_v_per_um`: ulrich2025 0.6 +/- 0.05 V/um at 4 K (p.6-7).

## Missing orgs
- None. All fab / facility orgs used exist in the registry (org_stanford_nano_shared_facilities,
  org_stanford_nanofabrication_facility, org_smart_photonics, org_zhejiang_university,
  org_westlake_center_for_micro_nano_fabrication, org_technical_university_of_denmark, org_imec).
- chen2024 thanks the HKUST Nanosystem Fabrication Facility for device fabrication (p.11); it exists as
  org_nanosystem_fabrication_facility but is unused because the paper has no modulator row.

## Coordinator questions (with recommendation)
1. chen2024: no modulator row (only SSB suppression metrics). Recommend: keep none; add R4 if SSB devices recur.
2. deng2026a VpiL 1.5 V cm basis measured -> author_estimate (no stated origin). Recommend: accept.
3. hillier2025 per-quadrature VpiL rows (derived Vpi x length, matching Fig. 2(d)). Recommend: accept; ER conflicts stay out.
4. ulrich2025 as-measured VpiL 1.29 V cm (derived from stated field per pi and dimensions) beside the quoted 1.04
   (author_estimate). Recommend: accept both; delete 1.29 if computed VpiL values are not wanted.
5. luan2026a about 10 fJ/bit (CV^2/4) for "this configuration" (p.5): band assignment ambiguous. Recommend: leave out.
6. weckenmann2026 16-QAM per-subcarrier symbol rates (95 / 75 GBd) derived from two-chip totals. Recommend: accept (the
   paper itself states 110 GBd per subcarrier for QPSK); delete if the hulyal2026 ruling is read to cover them.
7. meng2023 IL 2.9 dB entered with scope unspecified (EO row had left it out). Recommend: accept.
