# lit_444 batch report

Papers: lit:lee2018, lit:sun2016, lit:kieninger2018, lit:shi2017. verified_on 2026-12-04.
Totals: 12 components, 60 metric rows, 47 attribute rows (7 modulator rows). Validation:
`merge_component_staging.py data/_staging/components/lit_444 --dry-run` -> errors 0 (3 warnings, all on rows of
other batches already in `data/components`).

Page-1 titles checked against the source rows: all four match. kieninger2018 is the version of record with the
"Corrected 16 March 2021" mark on page 1 (the full article, not a correction notice).

`component_attributes.csv` is written in addition to the two requested files: the modulator rows need their
categorical attributes under the modulator rules; the merge script reads it as an optional table.

## lit:lee2018 (JLT 2019 invited tutorial, silicon photonic switch fabrics)

0 components / 0 metrics.

- A review: every device and fabric value (Tables I, III, IV; Sec. II-VI text) carries a reference to other work or
  to the authors' earlier IBM papers. Figs. 8-9 are reproduced from refs. [99], [100].
- Fig. 3 black triangles: extinction ratio of a generic EO MZ switch calculated with assumed L = 250 um,
  Gamma = 0.7, 1.31 um; a model illustration, not a device of the paper. Not entered.
- No fab / facility statements.

## lit:sun2016 (JSSC 2016, 45 nm CMOS-SOI monolithic platform with bit-statistical ring tuning)

5 components / 21 metrics / 13 attributes.

- `mod_spoked_ring` (modulator.ring): 5 Gb/s OOK, dynamic ER 6.5 dB, IL 3 dB (scope unspecified), 1.2 Vpp drive,
  driver energy 0.03 pJ/bit (Table prints pJ/bit: measured), Q about 11 600 (Table I), FSR 14.6 nm (Fig. 8(b) label),
  radius 5 um (design).
- `mod_dwdm_bank` (modulator.ring): 11-channel bank, 8 Gb/s per channel, eye ER about 2 dB.
- `ring_heater` (resonator.ring, same physical ring): tuning efficiency 1250 pm/mW (from 1.25 nm/mW, derived), range
  2.5 nm, 2 mW heater power, resonance width 21 700 MHz (from 21.7 GHz, derived), thermal time constant about
  14.7 us (derived: authors' first-order model on the measured 300 ns), FSR 3070 GHz (derived from 3.07 THz).
- `sige_pd` (photodetector.ge_waveguide): responsivity 0.023 A/W at 1180 nm (ref_plane unspecified), 10 Gb/s with
  the on-chip receiver at BER < 1e-12, capacitance 15-20 fF "PD + input cap" (author_estimate, origin not stated).
- `vgc` (fiber_chip_coupler.grating): about 4 dB per coupler (author_estimate, origin not stated), transmission peak
  about 1220 nm.

Not entered and why:
- 3.8 uW/GHz and 524 GHz (same quantities as the entered nm values); 1.02 / 0.12 GHz/LSB DAC resolution, 9x
  self-heating enhancement, lock time 6.7 ms / 2.5 ms, tuner power 0.72 mW, tuner frontend sensitivity: tuner
  circuit figures, no parameter.
- 500 ohm heater resistance: heater_resistance_ohm is allowed only for phase_shifter (design value; noted).
- Receiver 7 GHz TIA bandwidth, 9 uA / -4.06 dBm sensitivity, 3.48 mW frontend, deserializer and serializer power:
  receiver / circuit level, not the PD.
- 0.55 A/W resonant SiGe PD (ref. [37]) and 1.2 dB grating couplers (ref. [38]): cited work.
- Macro 1500 x 150 um, 391 Gb/s/mm2, 0.018 b/s/Hz, ring pitch 128 um (20 um possible), 1.0 nm nominal channel
  spacing, 10 nm radius step: no modulator parameter for channel count, spacing or pitch (see registry gaps); the
  footprint includes electronics.
- Fig. 8(c) bias-dependent resonance shift and dip depths, Fig. 10(a) dip depths: not printed, not read off.
- Fig. 9(b) PD cross-section labels (172 nm poly-Si, 700 nm, 2.1 um): role of each dimension in the absorber not
  stated.
- 5 Gb/s chip-to-chip link and 2.5 Gb/s stress test: system level; amplifier 8 dB gain is setup equipment.
- Fig. 3-6 simulations: generic model (assumed Q = 10 000, HT = 1 nm/mW), not this device.

Orgs: no foundry named ("commercial 45 nm CMOS-SOI process"); the authors post-process (substrate removal, first
person, p.6) but sit at three universities (UC Berkeley, MIT, University of Colorado Boulder): fab empty, process_name
kept as printed. No facility statement. Missing orgs: none to report.

## lit:kieninger2018 (Optica 2018, SOH MZM with JRD1)

5 components / 27 metrics / 34 attributes.

- `mod_static` (modulator.mzm): Vpi 0.21 V at 1550 nm (low-frequency triangular drive), UpiL 0.032 V cm (from
  0.32 V mm, derived), length 1500 um, slot-waveguide loss about 39 dB/cm (from 3.9 dB/mm, derived), aUpiL 1.2 V dB
  (printed product: measured), 6-dB bandwidth about 43 GHz at 0.09 V/nm gate field, rail 240 nm / 220 nm, slab 70 nm.
- `mod_s190`, `mod_s150` (modulator.mzm, device sets per slot width): lowest UpiL 0.032 V cm each (poling 370 and
  430 V/um), slot width; s190 also r33 = 390 pm/V (author_estimate, assumed n = 1.81).
- `mod_data` (modulator.mzm): Vpi 0.27 V, 40 Gb/s OOK, drive 0.14 and 0.26 Vpp, eye ER 5.0 and 8.2 dB, energy 0.0025
  and 0.0085 pJ/bit (author_estimate: computed from swing and 50 ohm termination), on-chip IL 8.2 dB (de_embedded,
  author_estimate), length.
- `gc` (fiber_chip_coupler.grating): 8.9 dB for input plus output coupler together (scope fiber_to_fiber with
  includes / excludes, following the hu2026 two-GC precedent; author_estimate).

Not entered and why:
- In-device EO figure of merit n3r33 = 2300 +/- 170 pm/V (190 nm slot) and 1700 +/- 170 pm/V (150 nm slot), p.5,
  p.1, Fig. 3(b): no parameter (r_eff_pm_per_v is r, not n3r); see registry gaps. Bulk JRD1 3850 pm/V is cited.
- About 4000 pm/V expected in the O-band, 320 um devices with < 2 dB total loss: projections.
- Q factors 5.8 / 7.0 / 8.2 / 11 and BER 1e-16 calculated from Q: no parameter (kept in condition).
- Static ER "typically 20-25 dB higher" than the eye ER and "in excess of 30 dB": general statements, not tied to a
  device. Chirp alpha <= 0.1: estimate from the general statement.
- Re-poling results 3.5 / 4.0 V mm and "about 1.7 V mm typically" at 200 V/um: damaged devices and a typical value
  (notes only).
- 5 % Vpi increase after one week: no parameter (note).
- Fig. 3(a)-(b) per-device UpiL and n3r33 vs poling field: figure readings, not entered beyond the printed extremes.
- Fig. 3(c)-(d) benchmark points of other modulator types: other work. Previous SOH values (0.5, 0.74 V mm, 2.8 V dB):
  cited.
- Values in Supplement 1 (setup, loss measurement, slot-width measurement): supplement not cached.

Orgs: "commercial silicon photonic foundry process" with 248 nm DUV, no foundry named; JRD1 post-processing written
in the passive voice; authors at KIT and the University of Washington: fab empty, process_name as printed. KNMF
(Karlsruhe Nano Micro Facility) appears only in the funding list: program acknowledgement, not a facility. Missing
orgs: none to report.

## lit:shi2017 (Optica 2017, optically pumped InGaAs/GaAs nano-ridge DFB laser on 300-mm Si)

2 components / 12 metrics.

- `dfb_tw100` (laser.dfb, iii_v_on_si_epi): pump threshold about 37 mW (author_estimate: normalized with the
  simulated 65 % absorption), SMSR > 28 dB, lasing at 1028 nm, QW confinement 9.33 % (simulated), DFB-grating
  reflectivity > 90 % for 300 periods (simulated; wavelength 1021 nm read off Fig. 2(b)), period 170 nm, fill factor
  0.25 (duty cycle 25 %, definition not stated), etch depth 110 nm, length 102 um, ridge width 0.458 um and height
  602 nm (TEM, Table 1).
- `dfb_array` (laser.dfb): wavelength span 60 nm across the trench-width x period array.

Not entered and why:
- Threshold intensity 33.6 kW/cm2: no parameter for an optical pump threshold intensity (registry gap).
- 1.5 nm line width at 250 mW (0.5 nm monochromator, carrier dispersion under pulsed pumping): definition (3 dB /
  FWHM) not stated and limited by pulsed operation; laser linewidth_hz is the coherent linewidth.
- Spontaneous emission factor beta about 0.008 (rate-equation fit), max QW carrier density 8.74e18 cm-3 (assumes
  100 % quantum efficiency), free carrier decay time 400 ps: no parameter.
- Leakage loss < 5 dB/cm (simulated) and kappa L = 3.3 (simulated): no laser parameter for leakage; kappa_per_cm
  would need my own division by an assumed grating length.
- n_eff of Table 1: effective_index not allowed for laser; Table 1 values of the 60 / 80 / 120 nm ridges belong to
  sibling designs without their own performance rows.
- n_periods 600 (300 per side): n_periods not allowed for laser (in notes).
- Grating sidewall angle 65 deg (simulation setting said to match the fabricated teeth): not entered as a metric
  (a tooth angle, not a waveguide sidewall); it appears in the reflectivity condition.
- Fig. 5(a) per-trench-width lasing wavelengths and Fig. 5(b) points: figure readings of sibling designs.
- Slope d(lambda)/d(period) 3.46-3.67 measured, 3.72 calculated: no parameter.
- 50-period second-order out-coupling grating (340 nm period): geometry only, no performance; not a row.
- PL peak 1010-1040 nm, 60 nm FWHM spontaneous spectrum below threshold: material / below-threshold emission.

Orgs: growth and processing in the passive voice with no org named; authors at Ghent University and imec: fab empty.
Acknowledgment names an imec R&D program and a university fund only. Missing orgs: none to report.

## Judgment calls (for the auditor)

1. kieninger2018 `mod_static`: the Fig. 2 Vpi = 0.21 V device is not tied to the 190 or 150 nm slot set; it gets its
   own row (slot width not stated) instead of dropping the headline Vpi. Its UpiL 0.032 V cm duplicates the "best"
   rows of both sets by construction. Alternative: drop the row and keep 0.21 V in the set notes only.
2. kieninger2018: the 6-dB bandwidth (43 GHz) and the 3.9 dB/mm slot loss are stated for "the 1.5-mm-long devices"
   in general and are placed on `mod_static`; aUpiL 1.2 V dB (printed product) is `measured`.
3. kieninger2018 GC: 8.9 dB "total fiber coupling losses" stored as one fiber_to_fiber row with both couplers in
   includes; both 8.9 dB and the 8.2 dB on-chip IL are `author_estimate` (split origin not stated).
4. kieninger2018 energy per bit 2.5 / 8.5 fJ/bit: `author_estimate` (computed by the authors, method not shown).
5. sun2016: the same spoked ring split into `modulator.ring` (data, ER, IL, Q, FSR) and `resonator.ring` (heater
   tuning, linewidth, thermal time constant), because tuning_efficiency_pm_per_mw, tuning_range_nm and
   thermal_time_constant_us are not allowed for modulators; cross-noted.
6. sun2016 IL 3 dB scope `unspecified`; Q, IL and linewidth carry the platform's 1180 nm band with
   wavelength_inferred (Table I band; measured resonance near 1187.5 nm).
7. sun2016 DWDM bank (Fig. 14) cites the authors' 2015 VLSI conference paper; kept because this article is its
   journal extension.
8. sun2016 SiGe PD classed `photodetector.ge_waveguide` (waveguide feed shown in Fig. 9(a),(c); "variant of" the
   waveguide-coupled detector of ref. [36]).
9. shi2017 `wavelength_spread_nm` 60 without qualifier: the abstract's "over 60 nm" read as the span covered, not a
   lower bound (Fig. 5(b) about 980-1042 nm).
10. shi2017 reflectivity > 90 % (simulated) entered as the DFB grating mirror reflectivity, wavelength read off
    Fig. 2(b).
11. shi2017 ridge width stored in um from the printed 458 nm (`derived`); ridge height 602 nm in core_thickness_nm
    (`measured`, TEM).

## Registry gaps

- Modulator in-device EO figure of merit n^3 r (pm/V): kieninger2018 2300 +/- 170 pm/V (190 nm slot, p.5) and
  1700 +/- 170 pm/V (150 nm slot, p.5). Proposed `eo_fom_n3r_pm_per_v` (modulator): "in-device n^3 r33 extracted from
  UpiL with simulated optical and RF fields (method in condition)".
- Optical pump threshold intensity (kW/cm2): shi2017 33.6 kW/cm2 (p.4). Proposed `pump_threshold_intensity_kw_per_cm2`
  (laser): "pump intensity at lasing threshold of an optically pumped laser; pump wavelength, pulse format, spot and
  absorption assumption in condition".
- Spontaneous emission factor beta (laser): shi2017 about 0.008 (p.4, rate-equation fit). Proposed
  `spontaneous_emission_factor` (unit 1, laser).
- Lasing-wavelength / grating-period slope (nm/nm): shi2017 3.46-3.67 measured (p.5). Proposed
  `wavelength_period_slope` (unit 1, laser, reflector): "d(lambda)/d(Lambda) across a period-swept array".
- Modulator channel count / channel spacing / pitch: sun2016 11 channels, 1.0 nm nominal spacing, 128 um pitch
  (p.10). Proposal: allow `n_channels`, `channel_spacing_nm`, `pitch_um` for modulator (banks of ring modulators).
- Heater resistance for resonator / modulator ring heaters: sun2016 500 ohm (p.6, design). Proposal: widen
  `heater_resistance_ohm` to resonator and modulator.
- Eye Q factor (linear): kieninger2018 5.8 / 7.0 / 8.2 / 11 at 40 Gb/s (p.7). Low priority (kept in condition).
