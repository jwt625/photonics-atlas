# lit_382 batch report

Papers: lit:liang2010a, lit:sun2014, lit:lu2015b. Distilled 2026-12-02 (verified_on 2026-12-02).
Validation: `uv run --offline python scripts/merge_component_staging.py data/_staging/components/lit_382 --dry-run`
-> +12 components, +60 metrics, errors 0 (the 2 warnings name rows of other batches).
Page-1 title check: all three cached texts match their source rows (liang2010a "Hybrid Integrated Platforms for Silicon
Photonics", Materials 3, 1782; sun2014 "Large-Scale Silicon Photonic Circuits for Optical Phased Arrays", JSTQE 20(4);
lu2015b "Michelson Interferometer Thermo-Optic Switch on SOI With a 50-uW Power Consumption", PTL 27(22)). No
correction / erratum, no garbled text layer.

## lit:liang2010a (review, Materials 2010) - 0 components, 0 metrics

- Review of low-temperature III-V-to-Si wafer bonding (O2-plasma-assisted and SiO2 covalent direct bonding, DVS-BCB
  adhesive bonding) and of the UCSB-Intel hybrid silicon and Ghent heterogeneous III-V/SOI platforms. No component
  with a quantitative optical performance value of its own.
- Not entered:
  - Bonding / process values (VOC 8 x 8 um2 at 50 um spacing [26], plasma oxide about 15 nm [14], RMS roughness
    < 0.5 nm [15] and 0.6-0.7 nm [15,26], bonding energy > 2.5 J/m2 [18], > 98 % / > 99 % area transfer, wafer
    warpage 64.12 um and 17 MPa stress (p.7, Fig. 5), adhesive-stack stress up to 40 MPa (p.12, Fig. 9)): wafer-level
    process metrics, not component parameters (several also cited, rule 3).
  - DVS-BCB properties (Table 1, p.9-10: index 1.543 at 1.55 um, optical loss < 0.1 dB, etc.): cited from ref. [35].
  - Hybrid-waveguide mode profiles / confinement (Fig. 11, p.15, cites ref. [42]), inverted-taper coupling scheme
    (Fig. 12, ref. [44]), mesa widths 1-2 / 12-14 / 2-4 um (p.13, geometry only, general platform description): cited or
    geometry only, no performance value.
  - Device list in Sec. 4.2 (lasers, amplifiers, PDs, modulators, switches [39]-[57]): cited works, no values.
- Missing orgs: none (no component rows). Judgment calls: none. Registry gaps: none.

## lit:sun2014 (invited paper, JSTQE 2014) - 4 components, 23 metrics

- `cmp_lit_sun2014_dc_feed` splitter.directional_coupler (7): split_ratio_pct 0.04-68 % (3-D FDTD map, simulated),
  width 400 nm, gap 140-400 nm and coupling length 0.5-5.2 um (design ranges of the map), min_feature_rule_nm 100,
  core 220 nm, BOX 2 um.
- `cmp_lit_sun2014_doped_si_heater` phase_shifter.thermo_optic (2): p_pi_mw about 8.5 mW per unit cell (measured,
  8 x 8 active array), core 220 nm.
- `cmp_lit_sun2014_contact_bend` waveguide_platform.bend (4): insertion_loss_db 0.066 dB (printed 1.5 % loss from the
  Si lead at the optimal offset, -10 log10(1 - 0.015), simulated), width 800 nm at the bend center, 400 nm access
  width (Fig. 4(a) label), core 220 nm.
- `cmp_lit_sun2014_nanoantenna` free_space_emitter.grating_emitter (10): coupling_efficiency_pct 51 % up-emission
  (simulated), directionality_pct 59.3 % (51 / (51 + 35), simulated), period 720 nm, 5 periods, etch depths 220 / 110
  nm, grating width 2.8 um and length 3.5 um (SEM labels of the fabricated antenna), core 220 nm, BOX 2 um.
- Not entered:
  - Far-field emission about 15 deg from the zenith (p.5): read from Fig. 6(b), which is reproduced from ref. [21]
    (D259a).
  - Everything in Figs. 1, 2, 6, 11(b), 13(a), 13(e) (reproduced from ref. [21] = lit:sun2013).
  - Antenna back-reflection 5 % (p.5): back_reflection_db not allowed for free_space_emitter (registry gap below).
  - Near-field emission spread of the 64 x 64 array, standard deviation about 10 % of the mean (p.9, Fig. 13(d)):
    no parameter (registry gap below).
  - Averaged temperature rise about 215 C across the about 20 um heated waveguide at pi (p.10): no parameter.
  - Doped-Si loss 3 dB/mm at 1e18 cm-3 (cited ref. [17]) and the < 0.5 % loss computed from it (rule 3).
  - Coupled / transmitted phase change vs L and g (Fig. 3(b), (c)): no parameter.
  - 50 % coupling of the last coupler in each row (p.3): a design rule from Eq. (3), not a component value.
  - Phased arrays (64 x 64 and 32 x 32 passive, 8 x 8 active, 8 x 8 apodized): no numeric performance value in this
    paper (no steering angle, side-lobe level or loss printed; only 4096 elements / 9 um pitch geometry and the 10 %
    spread above), so no free_space_emitter.other rows (rule 9; lit:sun2013 precedent for the passive arrays). The
    unit-cell heater value is on the phase-shifter row.
  - Simulated array-synthesis and noise-analysis results (Figs. 7-11): system simulations, no component values.
- Missing orgs: none stated. Foundry not named (300-mm SOI, CMOS foundry, customized process, 65-nm node immersion
  lithography, p.8-9 Sec. IV-A); no acknowledgment section. fab_org_ids empty, process_name as printed.
- Judgment calls:
  1. Invited paper restating ref. [21] (Nature 2013, lit:sun2013). Values entered only where the figure or sentence is
     not attributed to ref. [21] (D408); this includes 8.5 mW per pi (same number as lit:sun2013) and 51 % up-emission
     (lit:sun2013: 30 % down vs 35 % here, so Fig. 5(c) appears to be a new calculation). Auditor may prefer to drop the
     8.5 mW row as a restatement.
  2. directionality_pct 59.3 computed from the printed up (51 %) and down (35 %) fractions; the printed 51 % itself is
     input-referenced (up + down + reflected = 91 %) and stays in coupling_efficiency_pct.
  3. The contact-bend loss is a separate waveguide_platform.bend row (D396) rather than the phase shifter's
     insertion_loss_db, because it excludes the doped section and is not the phase-shifter IL.
  4. Wavelength 1550 nm entered as inferred for Fig. 3 / Fig. 4 simulations and the active-array P_pi (1.55 um stated
     for the antenna simulation and the array measurements only).
- Registry gaps:
  - `back_reflection_db` for free_space_emitter: skipped antenna back-reflection 5 % (p.5 Sec. II-C, Fig. 5(c));
    proposal: allow back_reflection_db for free_space_emitter (power reflected back into the feed waveguide, % converted
    -10 log10, derived).
  - Emission-uniformity spread of an emitter array: skipped standard deviation about 10 % of the mean near-field
    intensity over 4096 antennas (p.9 Fig. 13(d)); proposal `emission_uniformity_std_pct` (free_space_emitter: standard
    deviation of the per-element emitted intensity relative to the mean, n elements in n_samples).

## lit:lu2015b (PTL 2015) - 8 components, 37 metrics

- `cmp_lit_lu2015b_mi_switch_d1`-`d6` switch_fabric.other, one row per Table I device (N = 1 / 7 / 11 folded
  waveguides, with / without suspended arm):
  - d6 (N = 11, suspended; 9 metrics): p_pi_mw 0.05 (printed 50 uW, derived), extinction_db > 26 dB, insertion_loss_db
    3.3 dB (per_component, GC-pair calibration structure, measured), rise 780 us and fall 500 us (10-90 %), footprint
    52000 um2 (Fig. 4 labels 400 x 130 um), heater 249 x 8 um, core 220 nm.
  - d1-d5 (4-5 metrics each): p_pi_mw read off Fig. 6(a) (d1 17.5, d2 0.52, d3 3.1, d4 0.095, d5 1.75 mW;
    extracted_from_figure, marker positions taken from the vector figure, about +/-5 % on the log axis; the device-6
    marker reads 0.050 mW and the N = 11 ratio 35, matching the printed 50 uW and 35x), heater 249 x 8 um, core 220 nm;
    d5 also footprint 52000 um2.
- `cmp_lit_lu2015b_tin_heater` phase_shifter.thermo_optic (3): heater_resistance_ohm about 380 (all six devices),
  heater length 249 um, width 8 um.
- `cmp_lit_lu2015b_dissimilar_folded_wg` waveguide_platform.other (4): crosstalk_db > 30 dB (simulated maximum
  coupling < -30 dB for gaps > 400 nm, Fig. 3), min bend radius 5 um, widths 400-600 nm, core 220 nm.
- Not entered:
  - Response time per device from Fig. 6(b) (suspended about 1.20 / 1.13 / 1.28 ms for N = 1 / 7 / 11, not suspended
    about 0.17 ms) and the device-6 total 1.28 ms: the paper's response time is rise + fall (780 + 500 us); no registry
    parameter for a total response time (registry gap below). Device-6 rise / fall are entered.
  - Ratios 35x (power) and 6x (response time), suspended vs not (p.3): derived comparisons, no parameter.
  - Thermo-optic coefficient 1.86e-4 /K (Eq. (1)): material constant.
  - Fig. 7 heat-transfer simulation (temperature vs trench width): temperatures only, no parameter.
  - Fig. 3 coupling curves point by point: only the printed bound is entered.
  - 2 x 2 adiabatic coupler, Y-branch loop mirrors, grating couplers: cited designs (refs. [19], [20], [25]) with no
    value of their own.
  - Fig. 1 literature comparison of thermo-optic switches: other works (rule 3).
  - Trench geometry (five 8 x 45 um trenches, 12 um spacing): no registry parameter; in component notes.
- Orgs: fab org_astar_ime (fabricated with a 248 nm process at IME, Singapore, p.2 Sec. III) + org_cmc_microsystems
  (acknowledged for providing access to the fabrication, p.4; D83d / D398, anthony2019 precedent). No facility. No
  missing org.
- Judgment calls:
  1. p_pi_mw used for the switching power (maximum to minimum transmission of a Michelson = pi phase difference), as
     for the fang2011 / song2008 switch rows.
  2. Fig. 6(a) values for d1-d5 wavelength 1550 nm inferred (only device 6 is stated at 1550 nm); polarization left
     empty for d1-d5.
  3. Footprint 400 x 130 um from the Fig. 4 dimension labels: the 400 um arrow spans both image panels; entered on d5
     and d6 (the imaged devices) only.
  4. Heater row covers the same heater design on six devices (one resistance printed for all), cross-noted.
  5. Folded dissimilar-waveguide crosstalk entered as a fabricated waveguide_platform.other row with a simulated value
     (D80e).
- Registry gaps:
  - Total switching response time: skipped Fig. 6(b) values (p.3) and 1.28 ms (p.1 Abstract, p.3 Sec. III); proposal
    `response_time_us` (switch_fabric, phase_shifter: 10-90 % rise time plus 90-10 % fall time as printed, definition in
    condition) or allow the existing rise / fall rows only.

## Helper scripts

`build.py`, `render.py`, `draw*.py` in the session scratchpad folder `lit_382/` (figure crops and vector-marker
extraction for lu2015b Fig. 6).
