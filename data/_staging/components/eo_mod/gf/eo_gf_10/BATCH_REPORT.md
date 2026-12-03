# eo_gf_10 batch report (DevLog-021 re-ingestion), 2026-12-02

Papers: churaev2023, datta2020, lotkov2024, ogiso2016, ogiso2020, sayem2026, song2026, wu2023, zhang2022, zwickel2020.
Patch: `patch.yaml` (built by a scratchpad helper). Totals: 85 metrics added, 72 metrics changed, 0 deleted; 9 component
rows changed (fab / facility / platform / process), 0 components added or deleted; 0 attribute ops. Pending values:
3 / 3 resolved. Basis conflicts: 2 / 2 reviewed, both kept as stored (no op). Check: `eo_gf_check.py ... --papers <10 ids>`
0 errors (the 15 errors in "all papers" belong to other papers); patch run 1: 295 changes, run 2: 0 changes.

## Per paper

| paper | metrics added | metrics changed | components changed | pending |
|---|---|---|---|---|
| churaev2023 | 7 | 2 | 3 | - |
| datta2020 | 7 | 6 | 3 | - |
| lotkov2024 | 11 | 7 | 1 | - |
| ogiso2016 | 5 | 7 | 0 | 1 / 1 resolved |
| ogiso2020 | 2 | 6 | 1 | - |
| sayem2026 | 0 | 0 | 0 | - |
| song2026 | 2 | 3 | 1 | - |
| wu2023 | 37 | 24 | 0 | - |
| zhang2022 | 9 | 10 | 0 | 2 / 2 resolved |
| zwickel2020 | 5 | 7 | 0 | - |

## Pending values

- ogiso2016-a eo_rolloff_db 2.0: located at p.1 Fig. 4 (EO S21 at 67 GHz, reference 1.5 GHz, -5 V bias). Entered as
  a-m14, qualifier approx, extracted_from_figure; my reading was about 2.07 dB, consistent with the stored 2.0.
- zhang2022-a / -b rf_loss_db_per_cm 13: located at p.5 Sec. 3.B (printed 1.3 dB/mm at 250 GHz). Entered as a-m18 /
  b-m18, derived (unit conversion, D157).

## Basis conflicts

- cmp_ogiso2016_mod_a-m4 insertion_loss_db 10 (evidence measured, device row author_estimate): the staging row is
  already measured. p.1 says "The entire insertion loss was 10 dB", including fiber coupling, so it was measured. No op.
- cmp_zwickel2020_mod_design_0p5mm-m1 bw6db_ghz >100 (evidence simulated, device row "predicted"): "predicted" maps to
  simulated, and the row is simulated (model projection, Figs. 11-12). No op.

### churaev2023 (TFLN on SiN, wafer-scale heterogeneous integration)
- Components: fab `org_epfl;org_ibm_research_zurich` on a / b / c (p.8 author contributions); facility
  `org_center_of_micronanotechnology` (p.8 acknowledgements: SiN substrates fabricated at CMi; question 2). This matches the merged side rows.
- Changed: a-m2 VpiL 8.8 V cm derived -> measured (printed result); b-m1 VpiL 5.6 V cm extracted_from_figure -> measured
  (the value is printed as a figure label).
- Added: a-m6 VpiL 8.2 V cm simulated; interlayer buffer_oxide_um about 0.1 um and box_thickness_um 4 on each row
  (a-m7/m8, b-m5/m6, c-m3/m4), design_target.
- Not entered:
  - Si3N4 core thickness 600 / 950 nm (inferred, not stated per device; the side-row audit did the same).
  - mod_c Q (already on the merged side ring row).
  - FSR 21 GHz and phase-modulation amplitude 0.14 pi at 40 dBm (gaps 7, 8).

### datta2020 (ionic-liquid-gated graphene / Si3N4 phase modulators)
- Components: fab `org_columbia_university` on a / b / c (p.13 author contributions: I.D. fabricated). Facilities
  ASRC nanofabrication facility, CNF and CNI (p.13 acknowledgements), the same as the side ring row.
- Changed:
  - VpiL a-m1 / b-m1 / c-m1 derived -> measured (printed results).
  - a-m2: 1550 nm stated, bias 0 V, conditions added.
  - Length a-m3 / b-m2 -> design_target.
- Added:
  - delta_neff 7e-4 (a-m6), 1.35e-3 (b-m5) and 6.4e-4 (c-m4), band c_band with wavelength_inferred true. p.2 states the
    probe region only as "NIR ~1550 nm".
  - core_thickness_nm 360 on a / b / c.
  - SU-8 cladding 3.5 um on b (b-m7).
- Not entered: mode overlap, 0.64 nW DC power, passive fringe visibility 0.98, ionic-liquid material index change (no
  modulator parameter).

### lotkov2024 (Al2O3-gated MOS-type modulator)
- Components: fab and facility `org_fmn_laboratory` (p.5 acknowledgement names fabrication at FMN; D448).
- Changed:
  - m1 / m2 bandwidth rows derived -> measured (standard fit inside the measured 0-3 GHz span, D80a); 1550 nm stated.
  - m3 bias -7 V; m4 1550 nm stated, +-12 V swing.
  - m5 6400 dB/cm measured -> derived (unit conversion from 0.64 dB/um, method cutback).
  - m6 capacitance: wavelength cleared.
  - m7 length -> design_target.
- Added:
  - ER 0.85 dB at +-7 V (m10); simulated ER 3.7 / 1.9 dB (m11 / m12).
  - IL 6.3 dB (m13, cutback, scope not stated) and 14.6 dB (m14, labeled "on-chip IL", scope not stated); simulated IL
    9.4 dB (m15).
  - Simulated capacitance 162 fF (m16); simulated RC bandwidth 1.36 GHz (m17).
  - Al2O3 gate oxide 0.020 um as buffer_oxide_um (m18); core 300 nm (m19); BOX 2.8 um (m20).
- Not entered: series resistance 1140 ohm measured / 717 ohm calculated, and S11 (one-port above -5 dB, two-port
  -15 dB) (gaps 1, 2).

### ogiso2016 (InP n-i-p-n MZM, 67 GHz class)
- Changed:
  - m1 Vpi and m5 ER: measured 1530-1560 nm range stated.
  - m2 bias -5 V.
  - m6 / m7 / m8: 1550 nm stated, demo conditions added.
  - m9 length -> design_target.
- Added: static ER 27 dB at 1560 nm (m10); dynamic ER >10 dB at 100 Gb/s (m11) and >18 dB at 50 Gb/s (m12); 50 Gb/s
  data rate (m13); rolloff (m14, pending).
- Not entered: S21 6 dB electrical bandwidth >67 GHz and S11 < -10 dB (gaps 2, 3); excess absorption loss < 0.5 dB
  (not an IL). No fab statement.

### ogiso2020 (InP IQ modulator / driver sub-assembly)
- Components: mod_b fab `org_ntt`. Basis: p.2 "we fabricated a driver modulator sub-assembly", and all authors are at
  NTT. mod_a fab left empty: there is no fabrication statement for the bare modulator.
- Changed:
  - mod_a m1 / m5: 1550 nm stated (Fig. 6 / Fig. 7(b)).
  - mod_a m7 length -> design_target.
  - mod_b m1 / m2 / m3: 1550 nm stated, conditions added.
- Added: mod_b m4 120 GBd QPSK, error-free at OSNR 29.5 dB; mod_b m5 112 GBd 16QAM, BER 6.68e-3.
- Not entered:
  - S11 < -10 dB (gap 2). The "smooth roll-off over 100 GHz" (p.4) is the EO response, already covered by the
    stored 80 / 100 GHz bandwidth rows.
  - About 1 dB band-edge excess loss.
  - Bias-temperature stress and phase-stability results.
  - Driver IC values (not this row).

### sayem2026 (RF electrode test structures)
- Nothing entered. The paper reports RF electrode test structures only, with no EO device or modulation result. The
  RF loss coefficient of about 0.23 dB/cm/sqrt(GHz) has no class (gap 6). Fabrication was by the authors at Nokia Bell
  Labs (p.7 contributions), but there is no modulator row to carry it.

### song2026 (3D-stacked 7nm EIC / 65nm PIC microring transmitter)
- Components: platform soi; process_name "65nm SOI SiPh (photonic IC of a 3D-stacked 7nm EIC / 65nm PIC)". Fab left
  empty because no foundry is named.
- Changed: m1 statistic median, n_samples 9, O-band wavelength stated; m3 conditions; m4 Q design_target ->
  author_estimate.
- Added: ER range 15.0-18.7 dB over the channels (m5, extracted_from_figure, p.3 Fig. 23.1.5 inset); ring radius
  about 5 um (m6, design_target).
- Not entered: 2.78 pJ/b link energy, receiver sensitivity and 256 Gb/s aggregate (link-level); 200 GHz channel spacing
  and 9 channels (gap 4).

### wu2023 (300 mm wafer-scale graphene-Si MOS EAMs, four lengths)
- Changed, on each length a / b / c / d (25 / 50 / 75 / 100 um):
  - m1: n_samples (29 / 29 / 32 / 28), bias 1 V, conditions.
  - m2: notes.
  - m3: 6 Vpp condition.
  - m4 capacitance: derived -> measured, statistic mean, n_samples, wavelength cleared.
  - m5 length -> design_target.
  - m6 slab: measured -> design_target.
- Added, on each length:
  - Bandwidth std and median (median 15.3 / 14.3 / 12.4 / 11.3 GHz).
  - IL std; ER std; ER median at 1550 nm (1.3 / 2.5 / 3.8 / 5.0 dB).
  - Final estimated bandwidth 16.8 / 17.2 / 14.5 / 12.2 GHz (author_estimate, method indirect).
  - core_thickness_nm 220, box_thickness_um 2, gate oxide 0.005 um as buffer_oxide_um.
  - On 'a' only: representative bandwidth 16.1 GHz (statistic typical).
- Components: fab left empty. The 300 mm pilot line is not named as an organization, and Graphenea grew and transferred
  the graphene (question 4).
- Not entered:
  - Wafer-level modulation depth 50 +- 4 dB/mm and normalized IL 87 dB/mm (gap 5).
  - Graphene-oxide-Si resistance Rgos (gap 1).
  - Intrinsic bandwidth estimates.
  - Per-wafer (A-C) breakdowns.

### zhang2022 (TFLN MZM, 250 GHz class)
- Changed:
  - a / b m1, m3, m4: wavelength_inferred cleared (L-band stated, p.5).
  - m2: condition "at DC".
  - m5 Z0: wavelength cleared, condition "at 250 GHz".
- Added:
  - On a and b: VpiL 2.67 V cm at 1 GHz (m16, measured); simulated Z0 40.5 ohm (m17); rf_loss (m18, pending); cladding
    0.6 um (m19).
  - On b only: v_pi_rf 3.8 V at 100 GHz (m20). The text does not name the device; Fig. 5(a) vs 5(b) places it on the
    10.8 mm device.
- Components: fab left empty (multi-org authors, no fabrication statement). NANOLN appears only as the wafer supplier
  (note only).
- Not entered: alpha_c 0.42 dB/cm/GHz^0.5 and alpha_d 0.025 dB/cm/GHz (gap 6).

### zwickel2020 (SOH MZM equivalent-circuit model, arXiv v1)
- Changed:
  - gate0 / gate300 m1 / m2 (3 dB / 6 dB EOE bandwidth): conditions now carry gate voltage 0 / 300 V (substrate to
    slabs), 50 ohm termination and photodiode / probe de-embedding (p.12-13, Fig. 5 caption).
  - m6 length 750 um -> design_target (stated in um, p.12-13).
  - gate300-m4 Z0 about 50 ohm derived -> measured. p.9 says Z0 was extracted from de-embedded S-parameters over
    0-300 V (Fig. 3, measured in blue) and is "rather insensitive to the gate voltage".
- Added: core_thickness_nm 220 and slot_width_nm 120 on gate0 / gate300 (m8 / m9, p.7 Sec. 3, design_target);
  slot_width_nm 200 on design_1mm (m5, p.19 Sec. 5.2).
- Not entered:
  - Intermediate gate-voltage bandwidths of Fig. 5(b) (only the two extremes are rows, per the existing row rule).
  - Table 1 circuit parameters and slab conductance (gap 1).
  - Doping-related excess-loss values (not an IL or propagation loss).
  - The <1 V Vpi projection (rests on an external material assumption).
  - Rail height 240 nm (p.19 text) vs 220 nm (p.20 Fig. 10 caption) on design_1mm: inconsistent, so not entered.
- Fab left empty. AMO GmbH appears only as an affiliation; KNMF appears only in the funding list, not as the place of
  fabrication.
- Existing gate0 / gate300 m7 stores the 3 um BOX as buffer_oxide_um. The registry definition allows a layer "below the
  film", so it was left as is (question 7).

## Registry gaps (value, locator, proposed parameter)

1. Series / contact resistance for modulator (series_resistance_ohm is not allowed for modulator):
   - lotkov2024: 1140 ohm measured, 717 ohm calculated (p.4).
   - wu2023: Rgos per device.
   - zwickel2020: Table 1, R'TL 13 ohm/mm and slab conductance G'S 2.8 / 46.4 S/m (p.9-11).

   Proposal: extend `series_resistance_ohm` to `modulator`; add `slab_conductivity_s_per_m`.
2. `rf_return_loss_db` (S11):
   - lotkov2024: one-port above -5 dB, two-port -15 dB (p.4, Fig. 4(c)).
   - ogiso2016: S11 < -10 dB (p.1 Fig. 4).
   - ogiso2020: S11 < -10 dB (p.4, Fig. 10).
3. `ee_bw6db_ghz`: ogiso2016 electrical S21 6 dB bandwidth >67 GHz (p.1, Fig. 4).
4. `channel_spacing_ghz` and `n_channels` not allowed for modulator: song2026 200 GHz spacing, 9 channels (p.1).
5. `modulation_depth_db_per_mm` (wafer-level EAM figure): wu2023 50 +- 4 dB/mm (abstract; p.7) and normalized IL about
   87 dB/mm (wafer means 85-89, p.6).
6. `rf_loss_coeff_db_per_cm_sqrt_ghz` (and a dielectric term in dB/cm/GHz):
   - zhang2022: alpha_c 0.42, alpha_d 0.025 (p.5 Sec. 3.B).
   - sayem2026: about 0.23 dB/cm/sqrt(GHz) on RF electrode test structures. There is no class for a bare electrode.
7. `fsr_ghz` not allowed for modulator: churaev2023 ring modulator FSR 21 GHz.
8. Phase-modulation amplitude in units of pi (`phase_shift_pi` not allowed for modulator): churaev2023 0.14 pi at
   40 dBm RF drive.

## Missing orgs

None found for fab / facility use: EPFL, IBM Research Zurich, CMi, Columbia University, ASRC nanofabrication facility,
CNF, CNI, FMN laboratory and NTT are all in `organizations.csv`. The following were not looked up because they are not
fab or facility orgs here: Graphenea (wu2023 graphene supplier), NANOLN (zhang2022 wafer supplier), AMO GmbH and KNMF
(zwickel2020 affiliation / funding).

## Coordinator questions

1. lotkov2024 side rows (facet, junction, SiN waveguide in data/components) carry FMN as facility only. Under D448
   (facility named as the place of fabrication) they should also have FMN as fab, as I set on mod_a. This batch may not
   patch data/components. Recommendation: apply fab `org_fmn_laboratory` to the side rows in a coordinator sweep.
2. churaev2023 CMi: is it fab as well as facility under D448? p.8 acknowledgements: "Silicon nitride substrates were
   fabricated in the EPFL center of MicroNanoTechnology (CMi)". The contributions name EPFL / IBM authors for the
   bonding and device fabrication. The patch keeps CMi as facility only, matching the merged side rows. Recommendation:
   if D448 is applied literally (CMi is named as the place where part of the device was fabricated), add
   `org_center_of_micronanotechnology` to fab on mod_a/b/c and on the side rows in one coordinator sweep. Otherwise keep
   it as is.
3. ogiso2020 mod_b fab `org_ntt` rests on a first-person "we fabricated" sub-assembly statement, with all authors at
   NTT. Recommendation: keep. Leave mod_a empty unless the coordinator accepts all-NTT authorship as enough for the
   bare chip.
4. wu2023 fab: the 300 mm pilot line is not named, and Graphenea supplied and transferred the graphene. Recommendation:
   leave fab empty; record Graphenea in notes only (a material supplier is not fab).
5. lotkov2024 bandwidth m1 / m2 derived -> measured: the fit uses the authors' own EO response and stays inside the
   measured 0-3 GHz span (D80a). Recommendation: keep measured.
6. VpiL printed as a result or figure label: derived / extracted_from_figure -> measured (churaev2023 a-m2 / b-m1,
   datta2020 a/b/c-m1). This follows the tobing2026 precedent. Recommendation: confirm as a batch-wide rule.
7. zwickel2020 gate0 / gate300 m7: the 3 um BOX is stored as buffer_oxide_um, while other batches use box_thickness_um
   for BOX. Recommendation: move it to box_thickness_um in a coordinator sweep. I did not change it here (a parameter
   change, not a gap fill).
8. lotkov2024 IL 14.6 dB is labeled "on-chip IL" (p.3), but the scope is not stated beyond that label. It was entered
   as measured, scope unspecified, beside the 6.3 dB cutback value. Recommendation: keep both, with the label in
   notes.

## Judgment calls

- Wavelength made "stated" (wavelength_inferred cleared) only where the paper gives the wavelength or band for that
  measurement. datta2020 delta_neff stays inferred (c_band) because p.2 gives only "NIR ~1550 nm".
- Geometry rows: every stated dimension without a stated measurement is design_target (ogiso2016 / ogiso2020 /
  datta2020 / wu2023 / zwickel2020 lengths, wu2023 slab, song2026 radius).
- ogiso2016 rolloff kept at the stored 2.0 dB (approx) rather than my 2.07 dB figure reading.
- zhang2022 v_pi_rf 3.8 V placed on the 10.8 mm device (b) from the Fig. 5(a) / 5(b) layout, because the text does not
  name the device.
- Gate oxides entered as buffer_oxide_um with the layer named in notes: lotkov2024 Al2O3 20 nm, wu2023 5 nm.
