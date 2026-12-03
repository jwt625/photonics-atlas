# eo_gf_12 batch report (DevLog-021 re-ingestion), 2026-12-02

Papers: boynton2020, chiang2025, huang2026, huang2026a, kawahara2025, liu2025, thiele2022, valdez2023a, wang2024a,
xu2026b. Every text.md read in full; figure renders checked for boynton2020 (Fig. 7, 8), huang2026 (Fig. 1),
kawahara2025 (Fig. 4, 5). Check: `eo_gf_check.py ... --papers <10 ids>`: 0 errors, run 1 319 changes, run 2 0 changes.
Pending values: none for these papers. Rows with no performance metric: none for these papers.

## Counts

| paper | components changed | components added | metrics changed | metrics added | attributes added |
|---|---|---|---|---|---|
| boynton2020 | 1 | 1 | 5 | 6 | 2 |
| chiang2025 | 1 | 0 | 10 | 3 | 0 |
| huang2026 | 1 | 0 | 1 | 0 | 0 |
| huang2026a | 0 | 0 | 0 | 0 | 0 |
| kawahara2025 | 2 | 0 | 5 | 13 | 0 |
| liu2025 | 0 | 0 | 33 | 15 | 0 |
| thiele2022 | 6 | 0 | 6 | 14 | 0 |
| valdez2023a | 2 | 0 | 17 | 6 | 0 |
| wang2024a | 1 | 0 | 5 | 3 | 0 |
| xu2026b | 1 | 0 | 10 | 6 | 0 |

No deletions.

## Per paper

- boynton2020: fab Sandia (p.4 "fabricated using Sandia's MESA complex"; MESA is a registered alias of the host, not a
  facility); NanoLN wafer supplier in notes. Wavelength 1551.64 nm stated for Vpi / VpiL / bandwidth (p.11); IL at
  about 1550 nm (p.10), ER over 1500-1600 nm (Fig. 7(a)). Vpi 13.34 V is a printed Fig. 7(b) label (measured, kept).
  VpiL 6.67 V cm derived -> measured (Q1). Added: predicted VpiL 4.88 V cm (simulated, p.7), simulated loss budget
  9.77 dB (author_estimate: propagation term cited to ref. 21), hybrid SiN core 225 nm, SiO2 between SiN and TFLN
  0.123 um (SEM / ellipsometry, unit-converted). New row `cmp_boynton2020_mod_pm_test` (modulator.phase, test
  structure): measured 9.84 dB and simulated 8.18 dB (Table 2) (Q5). Not entered: SFDR, CPW electrical bandwidth,
  overlap 19.03 %, neff (registry gaps); Fig. 10 / Fig. 6 predictions for modified designs.
- chiang2025: band "operated in the C-band" stated (p.2) -> wavelength_inferred cleared on all performance rows.
  Added TDECQ 2.56 dB, MZM FSR 7.5 nm, TEM slot width about 125 nm (measured). Prop loss 6.5 dB/mm -> 65 dB/cm basis
  measured -> derived (unit conversion). In-device r33 derived -> author_estimate (rests on a MODE simulation, as in
  eo_gf_07). Length note corrected (1 mm is a layout length). Fab empty: unnamed commercial foundry MPW, FNLC loaded
  "in-house" with authors at two orgs. Component note corrected (25 MHz Vpi is a v_pi_v row, not vpi_rf).
- huang2026: v_pi_v condition "dc or <= 1 GHz" replaced by "measurement frequency not stated". S11 and the simulated
  interconnect values not entered. Fab empty (passive packaging steps, EOM maker not stated).
- huang2026a: nothing entered. Self-described review; the measured values (Z-shaped ring EO bandwidth 49 / 48 GHz,
  200 Gb/s PAM4 eye with ER 3.6 dB and TDECQ 0.2 dB, Fig. 16) are reproduced from ref. 12 (Yuan et al., the authors'
  earlier paper) and other groups' papers (D259 / D408); the rest are compact-model outputs.
- kawahara2025: fab AIST + process "AIST 300-mm Si-on-insulator process" (p.4 Sec. 4.A) on rows a and b; platform
  other -> soi (Si PCW in the SOI layer). Added: peaking-OFF and ng 40 bandwidths (38-46 GHz, all crossings on the
  co-simulated curve beyond the 40 GHz sweep, basis simulated), modulator-only co-simulated 39 GHz, phase-shifter loss
  about 8 dB (per_component), eye ER 4.0 dB (64 Gb/s, 260 mW), 1.5 / 4.6 dB (50 Gb/s, 50 / 260 mW), 50 Gb/s DSP-free
  data rate, energies 1.0 pJ/bit (50 Gb/s DSP-free) and 1.1 pJ/bit (64 Gb/s, 70 mW), modulator footprint 0.3 mm2.
  Restored bases: length 150 um design_target (printed in um), energy 0.78 pJ/bit measured (printed in pJ/bit).
  Not entered: 2.1 pJ/bit incl. laser at an assumed 20 % WPE; PCW optical bandwidth 5.9 nm and 2.6 nm thermal shift
  (no parameter); Fig. 5 eye labels for the intermediate power levels.
- liu2025: wavelengths 1550 / 1310 nm stated -> wavelength_inferred cleared on the performance rows. Geometry bases
  measured -> design_target (film 600 nm, etch 200 nm, width 1 um, T-rail gap 2.7 um, signal 85 um, CPW 1.7 um, BOX
  2 um: no SEM / AFM stated). VpiL derived -> measured (Q1). n_rf 2.22 derived -> measured (extraction from own
  S-parameters, D80a). Added per row: extrapolated bandwidth 220 / 218 GHz (author_estimate, D435), simulated 240 /
  244 GHz, simulated VpiL 1.3 / 1.09 V cm, NRZ 130 / PAM4 260 / PAM6 336 Gb/s eyes (no BER stated), 100 nm SiO2
  buffer; row a: RF loss about 4.9 dB/cm at 110 GHz (3.4 dB / 0.7 cm, derived). Fab empty (no fabrication org stated).
- thiele2022: fab Paderborn University on all six rows ("we fabricate", p.2; "We fabricated", p.14; all authors at
  Paderborn University). Waveguide loss "below 0.15 dB/cm at 1550 nm" is a fabrication-section statement: wavelength
  set to 1550 nm (stated), temperature cleared on all six rows (the cryo rows carried 8.5 / 5 K). Added: 400 nm SiO2
  buffer, Ti stripe width (5 / 7 / 6 um), poling period 19.9 um (rows e, f). The paper's headline results (V_pi/2) have
  no registry parameter (Q4); the rows keep only loss and geometry.
- valdez2023a: basis conflict `cmp_valdez2023a_mod_b-m5` (fiber-to-fiber IL 20 dB; evidence measured, row
  author_estimate): kept measured ("measured to be about 20 dB", p.4). Facility SDNI on both rows (p.7, as on the
  merged side components). 784 nm stated -> wavelength_inferred cleared. Geometry bases measured -> design_target
  (film from purchased NanoLN LNOI, gap G, Au thickness). VpiL derived -> measured (Q1). Added: SiN width 0.9 um,
  SiN thickness 180 nm, bonding oxide about 40 nm (ellipsometry, unit-converted). IL 12 dB kept author_estimate
  (test-chip losses assumed for this chip). Fab empty (Q3).
- wang2024a: fab EPFL + facilities CMi and IPHYS cleanroom (p.6 acknowledgments, same as the merged facet row).
  Vpi / VpiL at 1550 nm stated; VpiL derived -> measured (Q1). Line rate 528 Gb/s extracted_from_figure -> measured
  (printed label). Net rate 405 Gb/s derived -> author_estimate (code rate from ref. 30). Added PAM4 400 Gb/s
  (200 GBd, 15 % SD-FEC) and PAM2 208 Gb/s (7 % HD-FEC), cladding 1.4 um. Not entered: RF loss coefficients, S11,
  bias drift (registry gaps), AIR 432 Gb/s.
- xu2026b: Vpi 1.35 V derived -> measured (printed average over 1 Hz-10 kHz, condition stated); 1550 nm stated for
  Vpi / IL / ER. Bandwidth qualifier set to gt (paper ">110 GHz", EO convention (c); Q6). On-chip IL 2.4 dB measured ->
  author_estimate (origin of the on-chip term not stated, as the merged edge-coupler row); 23 dBm launch power removed
  from the static rows' conditions (it belongs to the data experiment). Net 536.6 Gb/s derived -> author_estimate
  (cited code rate, ref. 11). Added PAM4 / PAM6 / PAM8 line rates (452 / 584 / 678 Gb/s) and net rates (420 / 494 / 504,
  author_estimate). Electrode thickness measured -> design_target. Fab empty.

## Registry gaps (value, locator, proposed parameter)

1. SFDR: boynton2020 94.162 dB Hz^(2/3) at 1 GHz measured (p.12-13 text), 96.65 (Table 3, p.14), 96.7 modelled
   (Table 4). Proposed `sfdr_db_hz23` (dB Hz^(2/3), two-tone frequency and noise floor in condition).
2. Electrode electrical bandwidth: boynton2020 CPW 3 dB 20 GHz, 6 dB above 40 GHz (Fig. 8(a) caption, p.12);
   liu2025 simulated 6.4-dB electrical bandwidth about 220 GHz (p.7). Proposed `electrode_bw3db_ghz` (electrical
   S21 of the drive line; dB level in condition).
3. Electrical reflection: huang2026 S11 below -10 dB to 100 GHz (p.2); liu2025 below -10 dB to 110 GHz (p.10);
   wang2024a below -18 dB to 110 GHz (p.4). Proposed `s11_db` (worst-case reflection over the stated span, negative
   as printed or magnitude by convention).
4. Switching / conversion voltage: thiele2022 V_pi/2 23.3 / 40 V (phase modulator, Senarmont min-to-max), 18 / 35 V
   (directional coupler), 11.1 / 16.1 V (polarisation converter), Table 3 p.14 and p.9, p.11, p.13; normalised
   V_pi/2/(lambda L) 12.4 / 21.5, 10.2 / 18.8, 5 / 6.73 V/(um cm). Proposed `switching_voltage_v` (voltage for full
   transfer / the paper's stated switching criterion, definition in condition).
5. Overlap / confinement factor for modulators: boynton2020 19.03 % simulated (p.7); valdez2023a Gamma_LN 0.69 (Fig.
   1(e), simulated). Proposed: allow `confinement_factor_pct` for class modulator.
6. RF loss coefficient: wang2024a 0.58 (Ag) / 0.77 (Au) dB cm^-1 GHz^-1/2 on test CPWs (p.3, Fig. 1(c)). Proposed
   `rf_loss_coeff_db_per_cm_sqrtghz`.
7. Bias drift: wang2024a about 3 dB (SiO2 / Ag) and 1 dB (air / Au) power shift over 60 min at quadrature (p.4).
   Proposed `bias_drift_db` (duration and bias point in condition).
8. Optical operating bandwidth of a modulator: kawahara2025 PCW 3-dB operating bandwidth 5.9 nm (p.4). Proposed
   allow `il_er_bw_nm` or a new `optical_bw_nm` for modulator.

## Missing orgs

None. All orgs used exist (org_sandia_national_laboratories, org_national_institute_of_advanced_industrial_science_and_technology,
org_paderborn_university, org_san_diego_nanotechnology_infrastructure, org_epfl, org_center_of_micronanotechnology,
org_epfl_institute_of_physics_cleanroom).

## Coordinator questions

1. Printed products / averages of the paper's own measurements (VpiL = Vpi x L printed as the measured value, Vpi
   averaged over drive frequencies, energy = P / bit rate printed): set to measured here (boynton2020, liu2025 a/b,
   valdez2023a a/b, wang2024a, xu2026b, kawahara2025 energy), following the brief's task-6 wording ("a value the paper
   prints from its own measurement is measured"). Converted rows elsewhere keep derived. Recommendation: rule it
   batch-wide one way (measured for printed products of own measurements) so the benchmark basis is uniform.
2. kawahara2025 energy_pj_per_bit (0.78 / 1.0 / 1.1 pJ/bit) counts driver plus MZM DC power. The parameter excludes
   totals incl. control electronics (eo_gf_07 deleted a driver-only value). Recommendation: keep; the driver is the
   modulator's drive stage, the condition states what is counted, and laser / bias control are excluded.
3. valdez2023a fab: SiN made "on a 200 mm wafer using a Si-photonics foundry process" (unnamed, p.3); Sandia staff
   thanked "for discussions and fabrication assistance" (p.7). Contract v7 allows a borderline staff-thanks fab with
   a note; the merged side components leave fab empty. Recommendation: leave empty (unnamed foundry; thanks mix
   discussions and assistance), consistent with the side components.
4. thiele2022: the six rows hold only waveguide loss and geometry; their results are V_pi/2 switching voltages with
   no parameter (gap 4). Recommendation: add `switching_voltage_v` for modulator and enter the six Table 3 values in
   a follow-up; do not enter the phase-modulator value as v_pi_v (the paper defines V_pi/2 as a pi/2 shift but
   measures a min-to-max Senarmont swing).
5. boynton2020: new row `cmp_boynton2020_mod_pm_test` (phase-modulator loss test structure, no EO result) with the
   Table 2 measured 9.84 dB. Recommendation: keep (loss is a performance metric of a fabricated part); alternative is
   a note on the MZM row.
6. xu2026b bandwidth: qualifier gt set from the paper's ">110 GHz" (EO convention (c)), although the trace touches
   -3 dB near 103-104 GHz (EO note). Recommendation: keep gt (authors' stated bound at the instrument limit).

## Judgment calls

- Figure labels that print a number (boynton2020 13.34 V, kawahara2025 ER 4.0 dB and 1.1 pJ/bit, wang2024a
  528 / 400 / 208 Gb/s, xu2026b line and net rates) are entered as measured (or author_estimate for net rates), not
  extracted_from_figure: they are printed values, not plot readings.
- kawahara2025 ng 40 operating point entered on row a (same device, another wavelength), no new component.
- thiele2022 waveguide loss kept on all six rows (EO conversion) but with the stated 1550 nm and no temperature.
- liu2025 data-rate rows only for the highest rate per format (130 GBd); the 112 GBd eyes are in notes.
