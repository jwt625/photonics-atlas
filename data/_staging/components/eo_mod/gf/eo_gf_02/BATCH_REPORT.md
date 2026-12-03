# eo_gf_02 batch report (EO modulator re-ingestion, DevLog-021)

Date: 2026-12-02. Papers (9): chelladurai2025, holzgrafe2020, horst2025, hu2023, kieninger2020, taki2024,
tatarczak2026, theurer2026, tiberi2026. Patch: `patch.yaml` (this folder). Check:
`eo_gf_check.py patch.yaml --papers <9 ids>` -> run 1 applies the patch, run 2 0 changes, errors 0 for these papers.

## Totals

| | count |
|---|---|
| metrics added | 34 |
| metrics changed | 84 |
| metrics deleted | 0 |
| components added | 1 (side: horst2025 grating coupler) |
| components changed (fab / process) | 27 |
| components deleted | 0 |
| attributes added / deleted | 0 / 0 |
| pending values resolved / left | 1 / 0 |
| basis_conflicts.csv rows decided | 17 (all kieninger2020; 0 changed) |

## Per paper

### chelladurai2025 (0 EO rows, 0 side components)
- Read main text (11 pp) and supplement (23 pp). Material-characterization paper: LN and BTO permittivity and Pockels
  coefficients from 25 um (BTO) and 50 um (LN) phase shifters. No device-level measured result: the only device number
  is an insertion loss of about 0.2 dB from mode simulation (p.2); Pockels coefficients are tensor-element fits over
  n = 15-20 devices (Fig. 4), not an in-device r_eff of one row; VpiL only as simulated curves (Supp. p.20-21).
- Nothing added (EO convention dd kept; modulator rule: a new row only when the paper reports its own performance).
  Coordinator question Q1.

### holzgrafe2020 (0 EO rows, 2 side components)
- Microwave-to-optical transducer (photonic molecule + NbN LC resonator). Side rows (GC 10 dB, coupled racetracks
  Qi / splitting / linewidth) checked at p.4: complete. No change.
- Not entered: transduction efficiency (2.7 +/- 0.3)e-5 and (1.9 +/- 0.4)e-6 per uW (p.8), g0 = 2pi x 650 Hz (p.8),
  transducer 3 dB bandwidth 13 MHz (p.6, Fig. 3(d) inset), microwave Qi > 1e3 at 1 K (p.4): no modulator row exists
  and no registry parameter fits (registry gaps R1). Coordinator question Q2 (modulator.cavity covers EO transducers,
  but EO convention dd excluded them).

### horst2025 (3 rows; +3 metrics, 5 changed, +1 component, 3 component edits)
- Pending vpil_dc_vcm 0.0234 resolved: p.2 prints Vpi,PM L = 234 V um for the 10 um phase modulator -> `vpi_l_v_cm`
  0.0234 on `_mod_pm` (derived, unit conversion; frequency and method not stated).
- Fab: `org_polariton`, process "Polariton plasmonic PIC platform" on d1, d2, pm (p.2 "fabricated on polariton's
  plasmonic PIC platform").
- Bandwidth rows d1/d2: C-band carrier stated (p.2) -> `wavelength_inferred` cleared. Length rows (d1, d2, pm):
  printed 10 um -> basis restored to design_target (D1008).
- Side component added: `cmp_horst2025_gc` (TE grating coupler): 2.9 dB per coupler, 3 dB bandwidth about 45 nm for
  both GCs (p.2); basis author_estimate (origin not stated); platform empty (Si waveguides named, no SOI stack, D422).
- Not entered: Cpad about 2.2 / 1.8 fF (equivalent-circuit fit with simulation, p.3; not the device capacitance);
  2Cslot 1.6 fF (simulation-derived; text vs Fig. 2 caption differ); 117 V um MZM equivalent (authors' factor two);
  reference devices (140 nm slot, 42 x 50 um pad) shown only in Fig. 2(c).
- Facility: acknowledgments thank the "BRNC Cleanroom & OP team" (staff / team thanks, not entered, rule 12;
  `org_binnig_and_rohrer_nanotechnology_center` exists if the coordinator rules otherwise).

### hu2023 (2 rows; +1 metric, 5 changed)
- Added 300 Gb/s over 1 km SSMF (p.11, Fig. 7(b)).
- a-m2..m5: 1312.0 nm laser stated (Fig. 5 caption, Methods p.12) -> `wavelength_inferred` cleared; `bias_v` -0.9 V;
  conditions (format, BTB, FEC threshold 2e-2, Rx power 7 dBm). a-m6 FSR: wavelength 1312 -> 1310 nm (p.3 states
  about 1310 nm).
- Not entered: ER (discussed only qualitatively from Fig. 5(a)); 280 Gb/s preset BER comparison (Fig. 7(a));
  1.1 dB Bi-GRU gain (DSP). Fab: "standard CMOS process", no foundry or node -> fab and process empty (Contract v7).
- Registry gaps R2 (ring radius 8 um, coupling gap 280 nm, coupling length 5 um, doping 3e18 cm^-3, p.3).

### kieninger2020 (21 rows; +20 metrics, 61 changed, 21 component edits)
- Fab `org_astar_ime` on all 21 rows (p.2 "fabricated by UV lithography on 200 mm SOI wafers at A*Star IME").
  Process name not set (no named process). OEO dispensing (passive) and poling ("we heat ... we apply", p.3) are
  post-processing by the authors; authors' org not added (KIT + UW authors, the post-processing org is not named):
  coordinator question Q3.
- basis_conflicts.csv (17 rows: 16 Table 1 `-m2` and `system_loss_ungated-m2`, evidence measured vs row derived):
  decided **measured, unchanged** for all 17. Table 1 atot and the p.8 13.6 dB are fiber-to-fiber attenuations read
  directly from the measurement (uncertainty from three fiber alignments, p.9); no arithmetic. Each `-m2` also gets
  `wavelength_inferred` cleared (lambda_i printed in Table 1) and a note with the printed +/- value.
- Table 1 phase-shifter loss rows (`-m1`, 16): the value is the mean over constructive-interference wavelengths of
  the 1510-1580 nm sweep (p.5-6, p.9), not a value at lambda_i -> wavelength 1510-1580 nm, `method`
  reference_structure; basis derived kept (authors' de-embedding by subtraction, Eq. (1)).
- Added static ER around 30 dB (p.5 Sec. 4, Fig. 3(a), "consistent for all investigated devices") on each of the 16
  Table 1 devices (statistic typical, approx).
- open_ended: 1560 nm stated (p.6) -> inferred cleared on m1-m4; conditions added; added incident drive 0.72 Vpp
  (derived by the authors from 0.78 Vpp and 0.7 dB probe loss, p.7), gate-induced extra loss 0.8 dB
  (`insertion_loss_db`, scope on_chip_excess, p.8), OOK 100 Gb/s (derived, one bit per symbol; BER 1.2e-3 at -1.4 dBm).
- best_dc: 1550 nm carrier stated (p.4) -> inferred cleared; low-frequency triangular drive in condition; added
  `buffer_oxide_um` 2 (BOX). terminated: condition (gate 0.1 V/nm, 50-ohm termination). All 21 `length_um`: 280 um
  printed -> basis design_target restored (D1008).
- Not entered: population statistics of the 16-device histogram (mean 0.6 dB, std 0.5 dB, p.6), the gated estimate
  about (0.7 +/- 0.5) dB and the propagation loss 2.5 dB/mm (p.6) and aUpiL 1.0 V dB: they describe the device
  population, not one row (coordinator question Q4); the 0.14 dB gated phase-shifter increase (assumption-based
  split); slot width 130 nm, rail 240 x 220 nm (registry gap R3); system-device ungated phase loss + 0.14 dB (no sum
  printed).

### taki2024 (1 row; 1 changed, 1 component edit)
- Fab `org_the_university_of_tokyo`: first-person preparation and fabrication (p.4), author contributions name
  fabrication by two authors (p.16-17), all authors at The University of Tokyo (p.1). ARIM / MEXT is a funded program
  (grant number), not a facility.
- m1 propagation loss 6.1 dB/cm: 1550 nm stated (Extended Data Fig. 5(b)) -> inferred cleared, `method` cutback
  (350 and 7151 um straight waveguides).
- Not entered (registry gap R4): non-volatile delta n_eff about -1.5e-4 retained at 0 V after 210 V (p.7, Fig. 3(c));
  retention flat to 1e4 s after 120 V / 160 V (p.8, Fig. 3(d)); `delta_neff` and `retention_time_s` exist only for
  `phase_shifter` / `switch_fabric`. Remanent polarization about 20 uC/cm2 (MIS capacitor, material).
  Length 4.5 mm printed in mm, so the derived unit conversion stays.

### tatarczak2026 (1 row; +1 metric, 1 changed)
- m1 bandwidth: 1310 nm stated (p.2) -> inferred cleared. Added `drive_vpp_v` 2.0 (Vppd on 100 ohm, required swing at
  20 C, author_estimate, p.2).
- Not entered: simulated 426 Gb/s transmitter eye (ER 4.9 dB, OMA 8.6 dBm, TDECQ 1.5 dB; p.2, Fig. 1(c)) is a
  co-simulation of driver, PCB trace and modulator with 20 FFE taps, not a device result; link-budget assumptions
  (p.3). Fab empty: all authors at Coherent, acknowledgments thank Coherent teams "working on" the diff-EMLs (no
  fabrication statement; same ruling as the existing PD side row).

### theurer2026 (1 row; +4 metrics, 6 changed)
- Added static ER at the -2 V operating bias about 3.7 dB (extracted_from_figure, Fig. 2(b), reading 3.5-4 dB,
  +/-0.5 dB; value held in the EO notes); 140 GBd PAM4 after up to 11 km SSMF (50 C), uncooled 140 GBd at 85 C
  (VEAM -1.0 V) and 25 C (VEAM -2.6 V) (p.3, Fig. 4).
- bias_v and currents added from the figure legends: S21 at -2 V (Fig. 2(c)), max ER at -3.5 V (Fig. 2(b)), data at
  -1.9 V (Fig. 3). m6 length 80 um: stored basis measured -> design_target (stated device dimension, rule 4).
- Not entered: crosstalk below -32.2 dB / -40.9 dB (p.2, Fig. 2(d); `crosstalk_db` has no modulator class, R5);
  bandwidth density 770 Gb/s/mm (R5); output powers (on the DFB+SOA side row). Fig. 4 caption prints ISOA-20C for the
  25 C point (noted). Fab empty (passive "fabricated", no org named; same as the side row).

### tiberi2026 (2 rows; +5 metrics, 5 changed, 2 component edits)
- Fab `org_cornerstone` on c and d (p.1 "SOI platform fabricated at CORNERSTONE"); graphene / hBN / Al2O3 / contact
  steps are passive with no org named (noted in the why).
- c: static ER row 1310 nm stated -> inferred cleared; added eye ER 0.81 dB, 40 Gb/s and 40 GBd (Table 1, BER 4.4e-2),
  simulated maximum static ER 3.6 dB (Fig. 1(b)). d: added eye ER 0.81 dB (BER 4.1e-2, value held in the EO notes);
  Table 1 conditions on d-m1/m2. Lengths 40 / 100 um: stored basis measured -> design_target.
- Judgment: the EO import note says the O-band 40 Gb/s eye of the 40 um device looks like the authors' earlier
  tiberi2025 eye; this paper does not say it is reproduced, so the c data-rate rows are entered with a note (coordinator
  question Q5, D259).
- Not entered: C-band rows of Table 1 and the 67 GHz C-band S21 (EO paper ruling: re-report of tiberi2025, D259);
  about 3 Vpp and < 100 fJ/bit (p.2): estimate not tied to a device or band (D159); ideal bias about -6 V (no
  parameter); RC model C = 0.0015 F/m2, Rc about 400 ohm um, simulated 6 dB bandwidth about 100 GHz (C-band device).

## Pending values

| device | field | value | resolution |
|---|---|---|---|
| horst2025-pm | vpil_dc_vcm | 0.0234 | added `cmp_horst2025_mod_pm-m4` (p.2, 234 V um; derived unit conversion) |

## Missing orgs

None. All named orgs exist (`org_polariton`, `org_astar_ime`, `org_the_university_of_tokyo`, `org_cornerstone`,
`org_binnig_and_rohrer_nanotechnology_center` not used).

## Registry gaps

| id | value(s) | locator | proposed parameter |
|---|---|---|---|
| R1 | transduction efficiency (2.7 +/- 0.3)e-5; (1.9 +/- 0.4)e-6 per uW; g0 2pi x 650 Hz; transducer bandwidth 13 MHz | holzgrafe2020 p.6-8 | `transduction_efficiency` (1, on-chip photon-number efficiency), `g0_hz` (single-photon EO coupling rate / 2pi), transducer bandwidth as a condition-qualified `bw3db_ghz` or new `transduction_bw_mhz` (modulator.cavity) |
| R2 | ring radius 8 um, coupling gap 280 nm, coupling length 5 um | hu2023 p.3 | add `modulator` to the classes of `radius_um`, `gap_nm`; new `coupling_length_um` |
| R3 | slot width 130 nm, rail width 240 nm, rail height 220 nm (SOH) | kieninger2020 p.2-3 | add `modulator` to `slot_width_nm`; rail width via `width_nm` condition "rail width" |
| R4 | delta n_eff -1.5e-4 retained; retention 1e4 s | taki2024 p.7-8, Fig. 3(c),(d) | add `modulator` to the classes of `delta_neff` and `retention_time_s` |
| R5 | crosstalk -32.2 / -40.9 dB between array channels; 770 Gb/s/mm | theurer2026 p.2-3 | add `modulator` to `crosstalk_db` (array electrical-to-optical crosstalk, type in condition); new `bandwidth_density_gbps_per_mm` |
| R6 | loss-efficiency product aUpiL 1.0 V dB | kieninger2020 p.6 | `loss_efficiency_v_db` (modulator) |

## Coordinator questions

1. chelladurai2025: keep material-only (recommended), or add two `modulator.phase` rows (25 um BTO, 50 um LN) carrying
   the simulated 0.2 dB IL and the fitted Pockels coefficients as `r_eff_pm_per_v`? Recommendation: keep none; the
   coefficients are tensor-element fits over many devices.
2. holzgrafe2020: should EO transducers get `modulator.cavity` rows now that the subtype names them? Recommendation:
   only after R1 parameters exist; today the row would carry no fitting metric.
3. kieninger2020: add `org_karlsruhe_institute_of_technology` as a second fab for the OEO post-processing (first-person
   poling, p.3)? Recommendation: no (dispensing passive, org not named; KIT + UW authors).
4. kieninger2020: add a population row (16 devices, statistic mean, n_samples 16) for the 0.6 +/- 0.5 dB histogram and
   the 2.5 dB/mm loss? Recommendation: yes if the model allows a population row; otherwise leave in notes.
5. tiberi2026: keep the c 40 Gb/s rows (entered, flagged) or drop under D259? Recommendation: keep unless the
   audit confirms identity with tiberi2025 Fig. 9(c) from the paper text.

## Judgment calls

- Device dimensions whose stored EO basis was `measured` (theurer2026 80 um, tiberi2026 40 / 100 um) were restored
  to `design_target` rather than the stored basis (rule 4 beats the D1008 "restore X" wording; see Brief issues).
- kieninger2020 static ER (one statement for all devices) entered on each of the 16 Table 1 rows, not on the system
  rows (Sec. 5 device identity with Table 1 not stated).
- hu2023 / kieninger2020 bias on data rows: the papers state the optimum working point once (p.8 / p.7); applied to
  the data rows with a note.

## Brief issues (pilot feedback on eo-gapfill.md)

1. Papers with 0 EO rows (chelladurai2025, holzgrafe2020 in this batch): the brief does not say whether to create
   modulator rows for them; the modulator rule "new component only when the paper reports its own performance" and
   EO convention dd both apply. A one-line rule would help (and say whether transducers are in scope now that
   `modulator.cavity` mentions them).
2. D1008 "restore basis X" conflicts with rule 4 when the stored basis is wrong (lengths stored as `measured`): the
   brief should say a stated device dimension is design_target regardless of the stored basis.
3. No guidance for population statistics (histograms over N devices) that belong to no single EO row (kieninger2020).
4. Several common modulator results have no parameter or no modulator class (R1-R6): ring radius / gap, slot width,
   array crosstalk, bandwidth density, delta n_eff / retention for non-volatile phase modulators, loss-efficiency
   product.
5. `basis_conflicts.csv` arrived mid-task (task 6 update); the brief text should list it under Inputs.
6. `eo_gf_check.py` takes 3-5 min per run on this machine (copies and validates the whole eo_mod batch twice); worth
   noting in the brief so distillers run it in the background.
7. The brief's "Row wavelength" rule covers clearing `wavelength_inferred`; it does not say what to do with
   wavelength-averaged values (Table 1 of kieninger2020: mean over a 1510-1580 nm sweep). Used `wavelength_nm` +
   `wavelength_max_nm` for the averaging range.
8. Side-component dump: `data/components/components.csv` already holds the converted modulator rows for `eo:`
   sources, so "side components already merged" must be filtered by class.
