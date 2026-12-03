# Batch lit_404 report

Papers: lit:patel2015, lit:sayyah2015, lit:franken2025a, lit:streshinsky2013a. verified_on 2026-12-02.
Result: 14 components, 65 metric rows. `merge_component_staging.py data/_staging/components/lit_404 --dry-run`:
+14 components, +65 metrics, 0 errors (the three WARN lines name merged rows of other batches: guo2024a, ni2025b,
yang2018c).
Identity: the page-1 titles of all four cached texts match their source rows; none is a correction or erratum.
franken2025a is the Nature Communications 2025 journal version (16:10294, CC BY); its Supplementary Information is
not in the cache, so values the main text defers to it are entered only as printed in the main text (bases below).
None of the four papers is in the EO atlas (`../eo-modulator-atlas/data/papers.csv`).

## streshinsky2013a (OE 2013, 50 Gb/s Si TW-MZM near 1300 nm, IME / UDel / NUS): 3 components / 9 metrics

| component | class | metrics |
|---|---|---|
| cmp_lit_streshinsky2013a_y_junction_1310 | splitter.y_branch | 1 |
| cmp_lit_streshinsky2013a_ridge_rib_taper | waveguide_platform.other | 1 |
| cmp_lit_streshinsky2013a_doped_si_heater | phase_shifter.thermo_optic | 7 |

- Entered: Y-junction excess loss 0.8 dB (printed 1.6 dB for two Y-junctions, halved, author_estimate, p.4); ridge-to-rib
  tapers 0.1 dB (scope unspecified: taper count not stated); thermal tuner P_pi 27 mW (measured), resistance ~42 ohm,
  IL 0.16 dB (loss-budget term, author_estimate), 250 um length, 220 / 90 nm rib, 2 um BOX.
- Not entered:
  - EO-atlas candidate (rule 2): 3 mm lateral pn TW-MZM near 1300 nm: VpiL 2.43 / 2.64 V cm and Vpi 8.1 / 8.8 V
    (0-1 V, top / bottom arm, p.4-5), IL 5.5 dB (phase shifter 3.34 dB of it), 50 Gb/s at 1.5 Vpp / 0 V: ER 3.4 dB,
    "1"-bit loss 1.6 dB, 450 fJ/bit; 2.0 Vpp: 4.6 dB, 1.3 dB, 800 fJ/bit; 3.0 Vpp / 1 V: 4.2 dB, 1.4 dB, 3.4 pJ/bit
    (p.7); EO bandwidth 30 GHz (Table 1, p.8), 33 ohm transmission line, 25 ohm termination.
  - OpSIS PDK grating couplers (p.2, p.4): no value; 60 nm GC etch is geometry only (no row).
  - Simulated sheet resistances 3.8 / 1.5 kohm/sq, 0.65 ohm cm series resistance (modulator junction, p.3).
  - Heater Fig. 3(a) 1.8 um label: spans the n-doped region between the N++ contacts (current path), not a heater
    width or rib width; in notes only.
  - Table 1 rows of other works (refs. [4]-[28]): rule 3.
- Fab / facility: fab org_astar_ime + org_optoelectronic_systems_integration_in_silicon on all three rows ("Fabrication
  occurred at the Institute of Microelectronics (IME), A*STAR ... in a multi-project wafer run through the OpSIS foundry
  service", p.4 Sec. 3). No facility. No missing orgs.

## patel2015 (OE 2015, 41 GHz SPP slow-wave Si TW-MZM, McGill): 1 component / 2 metrics

| component | class | metrics |
|---|---|---|
| cmp_lit_patel2015_gc_pair_1550 | fiber_chip_coupler.grating | 2 |

- Entered: GC pair fiber-to-fiber I/O loss 8.4 dB (measured, p.14) and its half 4.2 dB (loopback_half, derived);
  C band inferred (design for 1550 nm operation, spectra 1542-1552 nm).
- Not entered:
  - EO-atlas candidate (rule 2): 4 mm SPP TW-MZM with T-shaped slow-wave electrodes: EO bandwidth 37 / 38 / 41 GHz at
    1 / 2 / 4 V reverse bias, -3.2 dB at 50 GHz at 4 V (p.16); on-chip IL 3.8 dB (de-embedded with a cited 2.4 dB/cm
    routing loss, p.14); VpiL 2.8 V cm (diode 1, Vpi at 7 V, p.14) and average VpiLpi 3.2 V cm at 4 V, RF Vpi 11.4 V at
    50 GHz (p.16); EE -6.4 dB 38 GHz at 2 V (p.16); 1.6 dB/mm crossing at 44 GHz, microwave index 3.7 (p.17); eye / BER /
    PAM results (p.18-25).
  - Routing loss 2.8 dB and strip waveguide 2.4 dB/cm (cited ref. [26], rule 3).
  - On-chip termination (n++ Si resistor 35 x 50 um, 50 ohm design, 52 ohm at 2.7 V, S11 < -30 dB to 50 GHz, p.5,
    p.15-16): electrical part, no registry class (not a photonic component; no gap proposed).
  - Y-branches ("low-loss compact", p.4): no value. Simulated CPS / slow-wave electrode data (Figs. 3-9): modulator
    electrodes (EO scope).
- Fab / facility: fab org_astar_ime + org_optoelectronic_systems_integration_in_silicon (p.4 Sec. 2.1) + org_cmc_microsystems
  ("CMC Microsystems for enabling fabrication", p.25 Acknowledgments; MPW access provider, D83d / D398). No missing orgs.

## sayyah2015 (OE 2015, tandem injection-locked pseudo-random VCSEL OPA, HRL / Princeton Optronics): 2 components / 18 metrics

| component | class | metrics |
|---|---|---|
| cmp_lit_sayyah2015_low_q_vcsel_1064 | laser.vcsel | 10 |
| cmp_lit_sayyah2015_vcsel_opa_64 | free_space_emitter.other | 8 |

- VCSEL: single-mode output up to 4 mW (le), SMSR 35 dB and emission 1064.4 nm, forward / backward 2.43 / 0.52 mW at
  5.25 mA (measured) and backward 0.57 mW simulated, ~1 nm/mA current tuning (1000 pm/mA derived), ~1.2 nm free-running
  spread over the array (n = 60), R = 0.9888 effective mirror reflectivity and tau_p ~3.7 ps (author_estimate, D80i
  borderline: the sentence ends with ref. [10]).
- OPA: 64 elements, side-lobe suppression 7.0 dB measured / 7.7 dB simulated (50 VCSELs), beamwidth ~0.31 deg
  measured / 0.32 deg theoretical, example steering 2.2 deg (vertical) / 1.2 deg (horizontal) with 16 pairs,
  300 x 300 um2 array area.
- Not entered: locking bandwidth 4.0-5.3 GHz measured (5.1 GHz calculated), injection < 0.5 uW, phase control ~0.9 pi
  (single) / ~1.6 pi (tandem), phase drift < 7 % over 33 min, 24 % power in the formed beam (30 of 125 mW; 10 of 40 mW
  for the steered beam), > 30 phase levels: no registry parameter (gaps below). Mesa 19 um, 4 um "optical aperture"
  (not stated as a current aperture), 20 um back-contact apertures: geometry without a parameter, in notes. Fig. 2 /
  Fig. 9 / Sec. 4 large-array simulations and scaling projections (nominal inputs): not entered. Master DBR laser,
  isolator, CCDs: setup (rule 13). alpha = 4.1 carries ref. [10].
- Fab / facility: fab empty on both rows: the VCSEL fabrication steps are passive with no org named (p.5; D80b); authors
  at HRL Laboratories and Princeton Optronics. Acknowledgments: discussions and DARPA SWEEPER funding only. No missing
  orgs in a fab / facility role.

## franken2025a (Nat. Commun. 2025, violet Al2O3 / GaN Vernier ECDL, Twente / PHIX / LioniX / ETH): 8 components / 36 metrics

| component | class | metrics |
|---|---|---|
| cmp_lit_franken2025a_violet_vernier_ecl | laser.tunable | 12 |
| cmp_lit_franken2025a_al2o3_waveguide | waveguide_platform.straight | 5 |
| cmp_lit_franken2025a_vernier_rings | resonator.ring | 7 |
| cmp_lit_franken2025a_crpt_heater | phase_shifter.thermo_optic | 3 |
| cmp_lit_franken2025a_tunable_outcoupler | splitter.other | 1 |
| cmp_lit_franken2025a_gan_amplifier | amplifier.soa | 3 |
| cmp_lit_franken2025a_gan_al2o3_coupling | chip_chip_coupler.butt | 3 |
| cmp_lit_franken2025a_fiber_coupling | fiber_chip_coupler.edge | 2 |

- Laser: threshold 50 mA, slope 12 uW/mA (0.012 W/A derived, fiber), 0.74 mW fiber-coupled at 405.5 nm (measured) and
  ~3.5 mW on-chip (author_estimate: rests on the 6.7 dB term), SMSR 43 dB at 90 mA, coarse tuning 4.4 nm
  (408.1-403.7 nm), ~21 pm/mW vs R1 heater power (Fig. 2(d) inset read, +/- 2), intrinsic linewidth 313 kHz (measured),
  frequency-noise floor 1e5 Hz2/Hz (derived, unit conflict note), calculated 63 kHz (simulated), facet reflectivities
  > 95 % / < 0.1 % (specification, franken2021 precedent); temperature 20 C on the measured rows.
- Waveguide 2.8 dB/cm at 405 nm (spiral cutback) with 400 x 100 nm core, 8 um BOX, 8 um cladding; rings R 150 / 153 um,
  FSR 99 / 97 pm (author_estimate, origin not stated), Vernier FSR 4.9 nm (calculated); heater P_pi 175 mW (measured on
  test couplers), > 3.5 pi range, Cr/Pt 10/10 nm; outcoupler 10-90 %; amplifier MFD 1.87 x 0.6 um, 9.2 deg facet angle;
  chip-chip coupling 31 % (author_estimate) / 91 % calculated / < 0.35 dB at 100 nm misalignment (simulated); chip-to-fiber
  6.7 dB per facet (author_estimate) and 8 deg polished facet.
- Not entered: mode-hop-free tuning 16 GHz (p.3-4, Fig. 2(e)) and 21.5 GHz (Supplementary); drift ~1 MHz/min, mode-hop
  free >= 84 min, > 70 min at the Sr+ transition (p.4); Fig. 2(e) inset 22.1 MHz label (fine-tuning span, unclear
  definition); OSA-limited 90 GHz / 50 pm; amplifier 405 nm center wavelength (no amplifier parameter); cited values:
  Al2O3 0.6 dB/cm slab at 377 nm (ref. 49), 0.4-0.6 dB/cm films and 1.3 dB/cm at 379 nm (refs. 20, 49), roughness ~1.5 ->
  < 0.2 nm RMS (ref. 20), 10^-9 back reflection (ref. 62), AlN 60.4 dB/cm (ref. 19), other works' powers / linewidths
  (refs. 29-31); thermorefractive-noise calculation (curve only).
- Fab / facility: Al2O3 chip rows fab org_mesa_plus_institute_for_nanotechnology, facility org_mesa_nanolab ("carried out by
  the Integrated Optical Systems group in the Nanolab cleanroom of the MESA+ Institute (University of Twente)", p.6;
  bonneville2024 precedent); amplifier fab org_exalos (purchased "from Exalos AG", p.6); coupling rows and laser row add
  org_phix_photonics_assembly ("The hybrid integration was performed by A.R.d.N." = PHIX B.V., p.9 Author contributions;
  co-contributors R.D. (LioniX) and J.v.K. (PHIX) not added, D395). Missing orgs: none required ("Integrated Optical
  Systems group" is a sub-unit of the registered MESA+ institute; not proposed).

## Judgment calls for the auditor

1. patel2015 GC fab: the fabrication sentence names "the modulator"; IME / OpSIS / CMC put on the GC pair as the on-chip
   I/O of the same die. Alternative: fab empty on the GC row.
2. streshinsky2013a Y-junction: printed 1.6 dB for two junctions halved to 0.8 dB per_component (doerr2014a / D682).
   Alternative: 1.6 dB with scope unspecified (baehrjones2012a precedent, where the count was not stated; here it is).
3. sayyah2015 OPA in scope as free_space_emitter.other: chip-scale VCSEL arrays, but the tandem coupling uses bulk relay
   optics (D411 / D424). Alternative: OPA row out, its values to the VCSEL row notes. Steering 2.2 / 1.2 deg is an example
   steer, not a maximum range (condition says so).
4. sayyah2015 R = 0.9888 and tau_p ~3.7 ps: the sentence ends with ref. [10] (likely for alpha only); kept as
   author_estimate under D80i. Alternative: not entered.
5. franken2025a fab on assembled rows: laser, chip-chip and fiber coupling rows carry both MESA+ (chip) and PHIX
   (integration), facility MESA+ Nanolab. Alternative: PHIX only on the two coupling rows, laser fab empty (franken2025
   precedent had no named fabricator).
6. franken2025a frequency-noise floor: printed "100 +/- 8 kHz2/Hz" contradicts Fig. 2(f) (floor ~1e5 Hz2/Hz) and
   313 kHz = pi S0 if read literally (1e8 Hz2/Hz); stored 1e5 Hz2/Hz derived with the conflict note (D417).
7. franken2025a SMSR 43 dB entered without qualifier (abstract "better than 43-dB"); tuning range 4.4 nm without
   qualifier (caption "more than 4.4 nm", p.4 "amounts to 4.4 nm", 408.1-403.7 nm).
8. franken2025a 31 % chip-chip coupling and 6.7 dB chip-fiber loss: determination only in the uncached Supplementary,
   so author_estimate (D418 / D437 / D444); the 3.5 mW on-chip power follows (author_estimate, not D394 derived).
9. franken2025a tunable outcoupler as splitter.other (variable-ratio 2x2 MZI coupler) rather than switch_fabric.other
   (D158 is for switch elements).

## Registry gaps (skipped value + locator + proposed definition)

1. `mhf_tuning_range_ghz` (laser): franken2025a 16 GHz continuous mode-hop-free span (p.3 Fig. 2(e), p.4) and up to
   21.5 GHz (Supplementary, cited in the caption). Definition: continuous mode-hop-free optical frequency tuning span,
   actuator scheme in condition.
2. `frequency_drift_mhz_per_min` (laser): franken2025a ~1 MHz/min average drift (p.4). Definition: free-running optical
   frequency drift rate over the stated window.
3. `injection_locking_bw_ghz` (laser): sayyah2015 measured 4.0-5.3 GHz (calculated 5.1 GHz), p.8. Definition: full
   locking range of an optically injection-locked laser at the stated injection power.
4. `phase_shift_pi` widened to laser: sayyah2015 ~0.9 pi per locked VCSEL, ~1.6 pi tandem pair (p.8-9, Fig. 8).
5. `beam_power_fraction_pct` (free_space_emitter): sayyah2015 24 % of emitted power in the formed beam (p.9-10).
6. `center_wavelength_nm` widened to amplifier: franken2025a GaN SLED center 405 nm (p.6).
