# eo_gf_19 gap-fill report (DevLog-021), 2026-12-02

Papers: behzadfar2026, hu2026a, lee2020a, li2025b, liu2026a, nenezic2026, pan2021, su2026, xie2024 (all texts read in
full; page-1 titles match the source rows). Check: `eo_gf_check.py eo_gf_19/patch.yaml --papers ...` run 1 296 changes,
run 2 0 changes, 0 errors.

Totals: metrics added 72, changed 80, deleted 4; components added 2, changed 15, deleted 0; attributes added 16,
changed 1. Pending values: 1 of 1 resolved. Basis conflicts: 1 of 1 resolved.

## Per paper

| paper | metrics added / changed / deleted | components added / changed | notes |
|---|---|---|---|
| behzadfar2026 | 15 / 4 / 0 | 0 / 0 | design study (simulated); RF loss at 10 GHz, RF index, Z0 design, corrugation widths added; group index basis |
| hu2026a | 32 / 16 / 0 | 0 / 8 | ER about 25 dB, simulated VpiL, cladding, group index per channel; process PLACE; 1550 nm stated |
| lee2020a | 3 / 10 / 0 | 0 / 0 | bandwidth std row, statistics fixed, energy basis, strip width / thickness |
| li2025b | 5 / 8 / 3 | 0 / 4 | fab Bristol; Vpi / tunability bases measured; 5.5 dB/cm and two computed slabs deleted |
| liu2026a | 7 / 20 / 0 | 0 / 2 | platform soi; bias per row; bandwidth operating points; eye ERs; 128 / 160 Gb/s results |
| nenezic2026 | 4 / 9 / 0 | 2 / 0 | 1310 nm stated; IL excludes fixed; designs A and B added (nominal Vpi) |
| pan2021 | 5 / 8 / 1 | 0 / 0 | pending sidewall resolved; conflict resolved; simulated VpiL / bandwidth, 25 Gb/s and 14 pJ/bit added |
| su2026 | 1 / 5 / 0 | 0 / 0 | 1550 nm stated; on-chip loss scope de_embedded; wafer / metal thickness bases |
| xie2024 | 0 / 0 / 0 | 0 / 1 | fab + facility NFF (stepper lithography at NFF, HKUST, p.6 Methods) |

### behzadfar2026 (simulation-only design study)
- Group index rows (a-m5, b-m3, c-m3, d-m4) design_target -> author_estimate: design-stated performance set by the
  pitch detuning of the cited grating design (ref. [8]), p.4-5 Sec. IV / Table 1.
- Added: RF loss 3.0 (a) and 4.2 dB/cm (d) at 10 GHz (p.6 Sec. V.B); RF index 4.3 at low frequency (a, d) and 4.47 at
  219 GHz (d); Z0 50 ohm design statement (a, d); grating corrugation widths 0.56 / 1.02 um on all four rows (p.5).
- Not entered: optical passband 3.3 / 5.1 / 3.3 nm, metal-induced optical loss 0.042 / 0.042 / 0.240 dB/cm (Table 1),
  overlap 0.74 (p.6) - registry gaps; d bandwidth stays empty (text "almost 100 GHz" vs Fig. 6(b) marker, existing
  note); 357 GHz / 3.36 V and 5.0 V / >200 GHz designs (p.7) have no stated length; quartz RF loss 5.1-7.1 dB/cm at
  300 GHz is a range over gaps without a per-gap value; Fig. 7(a) six-case values are plot-only; electrode period,
  unloaded gap, ground width, T-rail sizes and waveguide displacement 0.8 um stay in notes (no parameter, D1017).
- No fab (design only).

### hu2026a (8 channel rows)
- Vpi and bandwidth rows: wavelength stated (Table 1, p.11: measured at 1550 nm).
- Added per channel: extinction_db about 25 dB (static, stated once for the array, p.10 / Table 1); simulated VpiL
  about 3.0 V cm at the 6.5 um gap (p.6); SiO2 cladding 2.5 um (design, p.6); optical group index about 2.2
  (simulated, p.6).
- process_name "femtosecond-laser-assisted chemical mechanical polishing (PLACE)" (p.8); fab empty (passive voice,
  no org named), stated in notes.
- Not entered: measured VpiL 2.52-2.68 V cm (array range, not per channel; question 3); per-port IL bars of Fig. 8(b)
  (port numbering not mapped to the Fig. 7 panels); inter-channel Vpi deviation below 7 %; absorption loss about
  0.02 dB/cm (gap).

### lee2020a
- m1 bandwidth basis derived -> measured (mean of single-pole fits of own data inside the measured range, D435 /
  D1015), n_samples 32; added std row 0.53 GHz (Fig. 3(c) caption).
- m2 IL 7 dB and m3 ER 5 dB: statistic mean removed (single-device statement from the model curve that matches the
  data, p.7 Fig. 5(c)).
- m7 energy 1.6 pJ/bit derived -> author_estimate (printed in pJ/bit; capacitance about 180 fF of unstated origin).
- m9 length design_target (printed 100 um); m10 width design_target with strip-waveguide condition (Fig. 5(b) caption);
  core_thickness_nm 330 added on a and b; drive / data conditions (Vpp/2 at the device, BER < 3.8e-3 for 30 of 32).
- Not entered: dV3dB mean 4.50 V, std 0.57 V (Fig. 3(b), no parameter; gap); 94 % yield; eye Q-factor 3.12 +/- 0.39
  (Fig. S6); simulated yield curves; Table S1 material values. Fab empty: first-person "we fabricate" but authors at
  Columbia University and University of Campinas, no contribution statement (rule 12).

### li2025b
- Fab org_university_of_bristol on rows a-d (p.3 first-person "we also fabricate", all authors at Bristol); GaAs wafer
  supplier (UK national epitaxy facility, Sheffield, p.7) in notes; EPSRC equipment grant is not a facility.
- Vpi a (54.3 V), b (31.9 V), c (86 V), d (93 V): derived -> measured (fits / extraction of own data, Contract v4,
  D1019); b tunability 0.351 pm/V derived -> measured (printed in pm/V); b propagation loss 3.71 dB/cm -> measured,
  method ring_extraction (under-coupled regime determined from the data, App. C).
- Added: a tunability 0.139 pm/V (p.4); top oxide 2.2 um (buffer_oxide_um) and 2 um air gap (box_thickness_um) on a
  and b (Fig. 1 caption, App. A). Bandwidth conditions: 0.1-9 GHz span, APD de-embedded.
- Deleted: a-m4 5.5 dB/cm (self-contradiction: main text says from the racetrack Q, App. C and Fig. 14(b) give 3.71
  for the same racetrack; question 5); a-m8 and b-m10 slab 100 nm (340 - 240, not stated; question 4).
- Not entered: delta n_eff per volt (6.97e-7, 1.084e-6, 1.279e-6 simulated; gap); projected Vpi 9.0 / 5.5 V; contact
  resistance 7.34 ohm; fringe periods 0.38 / 0.19 nm; 1 mm x 3.1 mm footprint (area would be computed).

### liu2026a
- Platform soi set on a and b (p.2: 300 mm SOI wafers, 220 nm Si, 2 um BOX); fab empty (no org named).
- VpiL 0.538 derived -> measured (printed as the authors' result, D1019); tunability 26.7 pm/V derived -> measured
  (printed in pm/V); Q, FSR, ER and the VpiL / tunability rows: wavelength stated (near 1313 nm).
- Bias set on every data and bandwidth row (0 V on a, -3 V on b) with operating point / format conditions.
- Added: a bandwidth 97 GHz (5 dB point) and >110 GHz (4 dB point) at 0 V; dynamic ER 1.94 (140 GBd NRZ), 2.40
  (64 GBd PAM4) on a and 1.98 (160 GBd NRZ) on b; data rate 128 Gb/s PAM4 (a) and 160 Gb/s NRZ (b).
- Film 220 nm and BOX 2 um measured -> design_target (wafer values).
- Not entered: 1.20 mW / 1.79 ps etc. in Fig. 3(b) are eye scale bars; Table 1 rows are other works.

### nenezic2026 (design study)
- All Table I rows: wavelength stated (p.3: analysis at 1310 nm). IL rows: excludes text fixed (the stated IL
  includes twice the taper loss, p.5).
- Added design A (nominal Vpi 1.79 V) and design B (1.73 V), 7 mm bottom-electrode designs of the Monte Carlo
  example (p.7), with attributes copied from case 1; IL and bandwidth of A / B are plot-only (Fig. 4).
- Table I "+/-" spreads stay in notes: the paper does not say whether they are std or range (statistic left empty).
- No fab (design only; pilot line named, no device fabricated).

### pan2021
- Pending sidewall_angle_deg 60 resolved: p.4 "about 30 deg", Fig. 1(b) draws theta from the vertical -> 60 deg to
  the film plane (angle-convention conversion, derived, approx; question 6).
- Basis conflict m5 (16 dB fiber-to-fiber, evidence measured vs row author_estimate): author_estimate (printed as the
  sum of 5 dB per facet and 6 dB on-chip, origin not stated).
- VpiL 3.67 derived -> measured (printed result, D1019); static rows: wavelength stated (1957 nm laser, p.6); energy
  11 pJ/bit -> author_estimate ("estimated"); group index wavelength 1950 nm (design calculations at 1.95 um).
- Added: simulated VpiL 4.06 V cm and simulated bandwidth >100 GHz (Fig. 2(c), Fig. 4(d)); 25 Gb/s OOK eye (SNR
  about 14 dB); 14 pJ/bit at 25 Gb/s (author_estimate).
- Deleted: m17 slab 300 nm (600 - 300, not stated; question 4).
- Not entered: electrode 6.4-dB electrical bandwidth > 40 GHz, predicted about 100 GHz (Fig. 6(b), gap); metal
  absorption 0.02 dB/cm (simulated, gap); MMI 6 x 22 um (geometry only, simulated transmission without numbers: not a
  side row); ground width 60 um (no parameter). Fab empty (no fabrication sentence naming an org; NANOLN wafer
  supplier already in notes).

### su2026
- Vpi-length, bandwidth and on-chip loss rows: wavelength stated (1550 nm, p.2 / p.3). On-chip loss 0.86 dB scope
  device_total -> de_embedded (gratings removed); arithmetic mismatch with 11.81 - 2 x 5.45 kept in notes.
- Film 400 nm and electrode 0.4 um measured -> design_target (wafer value / deposition thickness); drive attribute
  basis measured -> design_target. Added CaTiO3 cladding 0.3 um (derived, unit conversion from 300 nm).
- Not entered: S11 below -8 dB (gap, D1019); sidewall RMS roughness 0.595 nm (AFM, gap); simulated peak field 1.22 ->
  2.66 kV/cm. Fab empty (passive "Fabrication was performed").

### xie2024
- Fab and facility org_nanosystem_fabrication_facility (p.6 Methods: patterning with the ASML UV stepper at NFF, HKUST;
  D448). CityU staff thanks for device fabrication do not set fab (D1019 ruling).
- Checked, unchanged: Vpi about 3 V and bandwidth >67 GHz (both stated without shown data; kept measured as converted);
  carrier suppression 19.3 dB stays out (not an ER; legend / caption conflict in the existing note).
- Double-pass phase modulator (comb source): no device-level number of its own (PM Vpi 3 V is an assumption for the
  simulation, p.3); no row. Up / down-conversion results are system metrics.

## Coordinator questions (recommendation in brackets)

1. li2025b merged side rows `cmp_li2025b_gc_focusing`, `cmp_li2025b_y_splitter`, `cmp_li2025b_racetrack` have fab
   empty; the modulator rows now carry fab University of Bristol (p.3 first-person fabrication, single org).
   [Set fab org_university_of_bristol on the three side rows in a coordinator patch.]
2. xie2024 merged side row `cmp_xie2024_adddrop_ring` has fab City University of Hong Kong (from staff thanks) and
   facility NFF; under D1019 staff thanks do not set fab, and p.6 names NFF as the place of the stepper lithography.
   [Change its fab to org_nanosystem_fabrication_facility, matching the modulator row.]
3. hu2026a VpiL 2.52-2.68 V cm is printed only as the array range (Table 1: calculated from measured Vpi x 7 mm).
   [Leave per-channel VpiL empty (D1018); the range stays in notes.]
4. Converted slab thicknesses that are film minus etch depth (pan2021 m17, li2025b a-m8 / b-m10) were deleted under
   "do not compute values the paper does not state". [Confirm, and apply the same sweep to other batches' converted
   `slab_thickness_nm` rows with a "formula:" note.]
5. li2025b a-m4 5.5 dB/cm deleted as a text-vs-appendix contradiction settled by Fig. 14(b) for the racetrack. The
   5.5 also equals the MZM budget 13.8 dB / 2.5 cm (p.6). [Keep deleted; alternative: re-add on the MZM row as
   author_estimate from the loss budget.]
6. pan2021 sidewall 60 deg is the paper's about-30 deg converted from the vertical (Fig. 1(b) theta) to the registry's
   film-plane convention. [Accept as derived; rule 5 "angles as printed" yields to the parameter definition.]
7. hu2026a ER about 25 dB entered on all eight channel rows (array-level statement). [Accept; alternative: one row on
   ch1 only.]
8. hu2026a merged side rows (`cmp_hu2026a_mmi_1x2`, `cmp_hu2026a_mmi_tree_1x8`, `cmp_hu2026a_ssc_sion`) carry tag
   PLACE but no process_name. [Add the same process_name in a coordinator patch.]
9. xie2024 Vpi about 3 V and bandwidth >67 GHz are stated without data or method. [Keep measured; switch to
   author_estimate only if the coordinator reads "no stated origin" strictly.]

## Registry gaps (value, locator, proposed parameter)

- Voltage for 3 dB modulation: lee2020a mean 4.50 V, std 0.57 V, n = 32 (p.5, Fig. 3(b)) -> `v_3db_mod_v` (V; drive
  voltage change for 3 dB transmission change of an EAM).
- Effective-index change per volt: li2025b 6.97e-7 V^-1 (MZM), 1.084e-6 / 1.086e-6 V^-1 (racetrack), 1.279e-6 V^-1
  simulated (p.4, Table II p.10) -> `dneff_per_v` (1/V).
- Metal-induced optical absorption loss: behzadfar2026 0.042 / 0.042 / 0.240 dB/cm (Table 1, p.9); pan2021 0.02 dB/cm
  (p.3, simulated); hu2026a about 0.02 dB/cm (p.6, simulated) -> `metal_absorption_db_per_cm`.
- Optical passband of a slow-light modulator: behzadfar2026 3.3 / 5.1 / 3.3 nm (Table 1) -> `optical_bandwidth_nm`.
- EO overlap factor: behzadfar2026 0.74 (p.6) -> `eo_overlap` (1).
- Electrode (RF line) 6.4-dB electrical bandwidth: pan2021 > 40 GHz, predicted about 100 GHz (p.6, Fig. 6(b)) ->
  `electrode_bw_ghz`.
- Carrier suppression ratio: xie2024 19.3 dB (p.3, Fig. 2(c); legend / caption conflict) -> `carrier_suppression_db`.
- Sidewall RMS roughness: su2026 0.595 nm (AFM, p.2) -> `sidewall_roughness_nm`.
- Gate dielectric thickness: lee2020a 30 nm Al2O3 (29.1 +/- 2.0 nm ellipsometry, Table S1), 45 nm HfO2 design (p.7)
  -> `gate_dielectric_nm`.
- Ground electrode width: pan2021 60 um (p.3), behzadfar2026 100 um (p.6) -> `ground_width_um`.
- Already listed (D1018 / D1019): S11 (su2026 below -8 dB), waveguide-electrode gap (lee2020a 1.2 / 1.0 um,
  behzadfar2026 displacement 0.8 um).

## Missing orgs

None: all fab / facility orgs used exist in the registry (org_university_of_bristol,
org_nanosystem_fabrication_facility). The UK national epitaxy facility (Sheffield) is a wafer supplier (note only).

## Judgment calls

- Fit-based Vpi / tunability of own data and VpiL printed as the paper's result -> measured (Contract v4, D1019).
- Unit conversions um -> nm and nm -> um (corrugation widths, CaTiO3 cladding) entered as derived with the stated basis.
- New nenezic2026 design rows point their host_device_ids to the case-1 EO row (eo_gf_04 precedent for added siblings).
- Attribute bases of crystal_cut / electrode_metal / substrate left for the D1017 sweep.
