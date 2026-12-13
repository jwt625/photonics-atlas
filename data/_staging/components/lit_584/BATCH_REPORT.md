# lit_584 batch report

Distilled 2026-12-12. Papers: shi2003, hitaka2023, han2020a, tombez2017, chung2017a. Totals: 18 components,
58 metric rows, 14 attribute rows. `merge_component_staging.py data/_staging/components/lit_584 --dry-run`:
+18 / +58 / +14, 0 errors (the five warnings printed concern rows already merged from other papers).

Files: `components.csv`, `component_metrics.csv`, `BATCH_REPORT.md`, plus `component_attributes.csv` for the three
shi2003 modulator rows (modulator categorical facts go in the attributes table; the merge script treats it as an
optional table). Helper script: session scratchpad `lit_584/build.py`.

Page-1 checks: all five cached texts are the listed papers (titles match `sources.csv`); none is a correction or
erratum; none flagged garbled or low_text. tombez2017 refers to a Supplement 1 that is not in the cache: nothing from
it was entered. No component rows existed for these five source ids before this batch.

## shi2003 (JLT 2003, EO modulator characterization by optical spectrum analysis) - 3 components / 8 metrics / 14 attributes

Method paper; the devices under test are the components (Ti:LiNbO3-type integrated modulators are in scope, noe2016
precedent). Waveguide type is never stated, so platform is empty on all three rows.

- `mod_zcut_pm` (modulator.phase): Table I average Vpi 6.45 V at 10.66 GHz (`statistic` mean of the three methods,
  per-method 6.45 / 6.46 / 6.44 V and drive powers in the condition).
- `mod_dual_drive_mzm` (modulator.mzm, "experimental 40 Gb/s" device #0027, maker not stated): Fig. 10 dual-drive Vpi
  range 2.89-3.81 V over 2-20 GHz plus points at 2 / 10 / 16 / 20 GHz (`extracted_from_figure`, +/- 0.03 V); EO
  roll-off about 2.8 dBe at 20 GHz from the Fig. 11 LCA trace.
- `mod_sumitomo_mzm` (modulator.mzm): Sumitomo Osaka Cement T.MZH1.5-40 (footnote p.6), Vpi 5.03 V at 10 GHz. Fab
  `org_sumitomo_osaka_cement` (vendor of the purchased device under test).
- Attributes: eo_material lithium_niobate, eo_effect pockels, crystal_cut z-cut on all three; vpi_convention
  per_arm_phase_shifter (PM), mzm_differential (dual-drive, Vpi = (Vpi,1 + Vpi,2)/4 is the per-arm antiphase voltage),
  mzm_push_pull (Sumitomo); drive dual_drive / push_pull ("single-drive push-pull", p.6). integration and
  electrode_type not entered (not stated).
- Not entered: chirp parameter alpha = 0.79 at 10 GHz (registry gap below); Table II sideband / carrier powers
  (measurement data, not device metrics); 4.47 dB RF-power saving and the 4 dBm minimum drive (method results); the
  30 / 20 dB extinction-ratio error analysis (generic, not a device); single-arm Vpi values (not printed); dc Vpi of the
  Sumitomo device (bias step described, value not printed); Fig. 9 at 16 GHz (slope only, no printed Vpi).
- Optical wavelength: never stated in the text; all rows `band` c_band with `wavelength_inferred` true and the OSA scan
  centre (Fig. 6 / 8 / 12, about 1559 / 1559 / 1550 nm) in notes.
- Judgment calls: Table I taken as one device although p.5 says "several" phase modulators were measured (the table
  holds one comparison set). Dual-drive vpi_convention mzm_differential (an alternative is unspecified; the formula is
  printed, so the convention is determinable). Only the LCA roll-off is entered for Fig. 11; the Vpi-derived response
  repeats the Fig. 10 values.
- Orgs: authors at General Photonics and USC; no fabrication statement for the PM or the dual-drive device. No missing
  orgs.

## hitaka2023 (Optics Express 2023, 1.5 um NPN-type PCSEL > 100 mW) - 6 components / 17 metrics

- `npn_pcsel_a485` (laser.pcsel, inp): threshold 810 mA, 2000 A/cm2 (printed 2.0 kA/cm2, derived), 120 mW peak
  pulsed output (driver-limited), slope 0.056 W/A (printed 56 mW/A, derived), divergence < 1 deg at 1.5 A, lasing
  peak about 1558.4 nm (Fig. 4(b), +/- 0.5 nm), lattice constant 485 nm, series resistance 1.4 ohm (CW I-V),
  mesa footprint 250000 um2 (500 um x 500 um).
- `npn_pcsel_a480`, `npn_pcsel_a490`: lasing peaks 1543 / 1572 nm (ends of the printed 1543-1572 nm range, assigned
  by the Fig. 4(b) legend colours; figure peaks 1543.7 / 1572.8 nm) and lattice constants.
- `pn_pcsel` (p-InP substrate reference): 10 mW at 3.5 A.
- `npn_pcsel_ingaas150`: 40 mW at 3.5 A, series resistance 1.1 ohm. `npn_pcsel_alingaas150`: 73 mW at 3.5 A.
- Not entered: p-InP absorption constant 81.1 /cm and transparencies 0.15 / 0.99 (material values); InGaAs absorption
  about 1e4 /cm (cited, refs. [26,27]); 39 /cm p-InGaAs IVBA (cited, ref. [24]); turn-on voltage about 0.9 V (no stated
  current, forward_voltage_v needs one); 20 % air-hole filling factor (hole-area fraction; `fill_factor` is a grating
  tooth fraction; registry gap below); epitaxial layer thicknesses of Table 1 (kept in core_material; no single core
  layer to enter); lattice constants of the PN / contact-variant devices (not stated).
- Judgment calls: source conflict on the 150 nm p-InGaAs device: p.6 says the thicker contact "roughly reduced the
  output power to 80 mW", while Fig. 5(b) ends near 44 mW, the same paragraph prints 40 mW (Fig. 5(c)) and a
  one-third reduction from 120 mW; 40 mW entered (figure settles it), conflict in notes. Fab `org_hamamatsu_photonics`
  on all six rows: first-person "we also fabricated the PN-PCSEL" (p.2) with all four authors at Hamamatsu Photonics
  (rule applied to the NPN rows too, since the sentence says "also" after the NPN process description). The
  Fig. 4(a) device is taken to be the 50 nm curve of Fig. 5(b) (identical curves).
- Orgs: no missing orgs.

## han2020a (Optica 2020, bufferless 1.5 um III-V lasers on 220 nm SOI) - 2 components / 4 metrics

- `inp_nanoridge_laser_25um` (laser.other, iii_v_on_si_epi): dominant lasing peak 953 nm, cavity length 25 um.
- `inp_ingaas_nanoridge_laser_38um` (laser.other): lasing peak 1511 nm, cavity length 38 um.
- Fab `org_the_hong_kong_university_of_science_and_technology` ("we designed and fabricated", p.3, all authors at
  HKUST); facility `org_nanosystem_fabrication_facility` ("thank the MCPF and NFF of HKUST for technical support",
  p.5; xue2021 precedent maps NFF to this id; named facility thanked for support is the borderline-kept facility
  reading).
- Not entered: threshold pump fluences about 220 uJ/cm2 (InP) and about 16 uJ/cm2 (InP/InGaAs), Table 1 "around
  20 uJ/cm2" and "> 28 um" (registry gap below); linewidth narrowing 3.1 -> 0.7 nm (the paper says "linewidth", not
  FWHM / 3 dB; laser `linewidth_hz` is a coherence linewidth and a spectrometer-limited width converted to Hz would
  mislead); calculated confinement factors (Fig. 5(d) curves only); stacking-fault density 0.18 /um and the as-grown
  PL peak 1500 nm (material values); SOI wafer thicknesses (core_material only: no fabricated waveguide component
  of its own).
- Missing org: "MCPF" of HKUST (Materials Characterization and Preparation Facility, expansion not printed), facility
  role, lit:han2020a p.5 Acknowledgment (already open from xue2021).

## tombez2017 (Optica 2017, on-chip CH4 absorption spectroscopy) - 2 components / 10 metrics

- `spwas_si_wg` (waveguide_platform.straight, soi): propagation loss 2 dB/cm (measured), air-cladding confinement
  factor 28.3 % (simulated), 25.4 % (derived: 1.6 % / 6.3 % peak-absorption ratio), 25.5 % (measured: correlation
  slope over 0.2-1.4 % CH4), effective index 1.66 (simulated, TM), width 430 nm, Si 250 nm, length 100000 um (10 cm),
  footprint 16000000 um2 (16 mm2).
- `facet_coupling` (fiber_chip_coupler.edge): 8 dB per facet, lensed fibers (method unspecified).
- Fab empty: "conventional deep-UV (DUV) photolithography within a 200 mm silicon photonics process flow" names no
  org, all authors at IBM T. J. Watson with no first-person fabrication sentence; process_name left empty (judgment
  call: the wording names a wafer size and lithography, not a node or a named flow; it is quoted in the notes).
- Not entered (no registry key): 772 ppmv per root Hz bandwidth-normalized sensitivity, 8.7e-4 per root Hz minimum
  fractional absorption, sub-100 ppmv after > 1 min, about 20 ppmv at 1000 s, R2 = 0.992 linearity; simulated sensing
  cross section 0.08 um2 and volume 8000 um3; the ~10 mW in / ~1 uW out power budget (the paper's arithmetic from
  the two loss values). DFB laser and InGaAs detectors are setup equipment.
- Wavelength: loss / coupling / simulation rows 1651 nm with `wavelength_inferred` true (setup DFB laser, not printed
  with the value); the two extracted overlap factors carry 1650.96 nm (the probed CH4 line, stated).
- Orgs: no missing orgs.

## chung2017a (ISSCC 2017 15.4, 1024-element OPA in 0.18 um SOI CMOS) - 5 components / 19 metrics

- `opa_1024` (free_space_emitter.other): 1024 antennas, 2.0 um pitch, beam width 0.03 deg (`author_estimate`:
  stated as achievable from pitch and element count, table value; no measured value printed), 54 mW per antenna
  (`author_estimate`, origin not stated; printed mW kept as author_estimate after the W conversion), chip footprint
  44160000 um2 from the Fig. 15.4.7 labels 6.9 mm x 6.4 mm.
- `opa_32_subarray` (free_space_emitter.other): 32 antennas, 45 deg two-sided steering, 1.2 deg beam width, average
  side-lobe suppression 10.3 dB (`statistic` mean).
- `si_wg` (waveguide_platform.straight): 12.7 dB/cm (printed 1.27 dB/mm, derived), 550 nm x 145 nm.
- `tops` (phase_shifter.thermo_optic): 2 pi at 14.5 mA (measured), P_pi about 24 mW read off Fig. 15.4.3
  (+/- 1.5 mW), thermal time constant about 50 us, 500 um2 cell (figure labels 50 um x 10 um).
- `voa` (phase_shifter.thermo_optic, no attenuator class; chung2017 / morichetti2021 precedent): 16 dB amplitude
  control with 10 mA, about 50 us, 475 um2 cell.
- Fab `org_globalfoundries;org_mosis`, process_name "GFUS 7RFSOI (commercial 180 nm SOI RF CMOS)": named foundry
  process ("GFUS 7RFSOI", p.1) plus MOSIS thanked "for supporting the chip fabrication" (MPW access provider as fab;
  same reading as the merged journal version chung2017).
- Not entered: Fig. 15.4.6 "9 dB" side-lobe suppression for "this work" (which array is not stated in this paper;
  ambiguous sample identity, notes on both OPA rows); the 1024-element steering range (the 45 deg table value is
  attributed in the text to the 32-element sub-array; no 1024 steering data shown); grating antenna (polysilicon
  teeth, 700 / 380 / 350 nm, 3.55 um x 1 um labels, simulated far field only: geometry-only item, no row); DAC and
  driver figures (20 mA, 330 ohm load, 8 V, 136 / 72 DACs: electronics); 24 + 24 calibration elements (notes);
  comparison-table entries of other works.
- Judgment calls: the 32-element far-field results are a separate component row (different element count and beam
  width; the paper does not say whether they come from a unit row of the 1024 chip or a separate die). The
  10.3 dB value is entered as `slsr_db` with `statistic` mean because this paper prints it as an "average side-lobe
  suppression"; the merged chung2017 (JSSC) rows left their "average side-lobe level" wording out. ISSCC prints
  550 nm waveguide width where the journal version prints 540 nm: entered as printed here (no cross-version values
  used).
- Orgs: no missing orgs.

## Registry gaps (skipped values, locator, proposed definition)

| Proposed parameter | Classes | Skipped value(s) | Locator | Definition |
|---|---|---|---|---|
| `chirp_parameter` (unit 1) | modulator | 0.79 (Sumitomo MZM, 10 GHz, quadrature) | lit:shi2003 p.6 Sec. IV-C; p.8 Table II | small-signal chirp (alpha) parameter of an intensity modulator at the stated bias and frequency, sign as printed, method in condition |
| `threshold_pump_fluence_uj_per_cm2` | laser | about 220 (InP, 25 um), about 16 (InP/InGaAs, 38 um), around 20 (Table 1) | lit:han2020a p.4 Sec. 3; p.5 Table 1 | lasing threshold of a pulsed optically pumped laser as pump pulse fluence; pump wavelength, pulse width and repetition rate in condition (pump_threshold_mw holds CW / average power) |
| `detection_limit_ppmv_per_rthz` or a gas-sensing group | waveguide_platform (sensor) | 772 ppmv/Hz^0.5; 8.7e-4 Hz^-0.5 minimum fractional absorption; about 20 ppmv at 1000 s | lit:tombez2017 p.4, Fig. 4 | bandwidth-normalized concentration noise / minimum detectable absorption of an integrated absorption sensor, species and line in condition |
| `hole_filling_factor_pct` | laser, resonator, reflector | 20 % air-hole area per unit cell | lit:hitaka2023 p.2 Sec. 2 | photonic-crystal hole area per unit-cell area (distinct from the grating `fill_factor`) |

## Privacy and rights

Facts and locators only; no quotes beyond short phrases; no e-mail or postal addresses (the cached headers carry
them; not copied); no network requests; ISO dates.
