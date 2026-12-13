# lit_599 batch report (2026-12-12)

Papers: melati2020, daveau2017, ren2019, wang2012d. Page-1 titles match the source rows. Totals: 23 components,
207 metric rows, 8 attribute rows. `merge_component_staging.py data/_staging/components/lit_599 --dry-run`: 0 errors,
no warnings on this batch. Generator: session scratchpad `lit_599/gen.py`.

## lit:melati2020 (5 components / 75 metrics)

Design-only paper (2D FDTD, adjoint optimization + PCA); all rows `row_kind design`, platform `soi`, class
`fiber_chip_coupler.grating` (perfectly vertical micro-antenna used as fiber coupler; the paper also targets phased
arrays, but every reported performance is fiber coupling). No fab.

- `periodic_n3`, `periodic_n4`, `periodic_n5`: eta 67.4 / 73.8 / 75.9 % at 1550 nm (N = 4 value from the Fig. 3(b)
  panel label), printed dB for N = 3 / 5 (1.71 / 1.20), directionality 98.0 / 93.9 / 94.7 %, N = 5: 1-dB bandwidth
  about 133 nm, back-reflection > 20 dB at 1550 nm. Geometry: Table I total length, N, period (sum of the five segment
  lengths, `derived`), minimum feature (printed 43 / 54 nm; N = 4 50 nm = smallest Table I segment), shared stack rows
  (300 nm Si, 150 nm partial etch, 2 um top oxide, 1 um BOX, 0 deg fiber, 3.2 um fiber MFD `specification`).
- `apod_a` (selected design), `apod_b` (highest eta): Table II eta 81.3 / 83.8 %, printed dB 0.9 / 0.77, directionality
  97.9 / 97.3 %, 1-dB bandwidth 157.9 / 128.9 nm, worst-case reflection over 1450-1650 nm 20.8 / 10.4 dB (hoffman2019
  worst-case pattern, no qualifier); A: WDL 0.06 dB (C band) and 1.3 dB (1460-1625 nm), 1-dB fiber offset about
  +/- 0.8 um, min feature rule 40 nm; B: 15 dB reflection at 1510 nm.

Not entered:
- Upward diffraction efficiency rho_up (fraction of the injected power): 0.792 / 0.844 / 0.876 (N = 3/4/5, p.3,
  Fig. 3), 0.919 / 0.910 (A / B, Table II). `directionality_pct` excludes input-referenced fractions. Registry gap:
  `upward_efficiency_pct` (fiber_chip_coupler, free_space_emitter): fraction of the guided input power radiated toward
  the fiber / superstrate side.
- Simulated fabrication yield (A 88 %, B 97 %, Table II; probability of eta >= 0.75 under stated variability) and the
  64 % probability of R <= -15 dB (p.7): in component notes. Registry gap: `simulated_yield_pct` with the criterion
  in condition.
- Design-space limits not tied to one listed design: highest directionality 0.98 at eta 0.77, widest bandwidth 178 nm
  at eta 0.753, lowest single-wavelength reflection -51.7 dB, Pareto front (Fig. 6), -23 dB reflection at eta 0.747
  (N = 5 family, note only). Reflection at 1550 nm of design A: the -21 dB sentence (p.5) belongs to "the lowest
  achievable in-band reflection" design, not explicitly design A; not entered.

Judgment calls: directionality conflict (Table II 0.979 / 0.973 vs p.6 text "0.973 and 0.978, respectively"; the
conclusion repeats 98 % for design A) -> Table II values entered, conflict in notes. The +/- 0.8 um tolerance is placed
on design A (stated in the design A paragraph) as `tol_1db_lateral_um` (the only in-plane axis of the 2D model).
Fiber MFD 3.2 um as `specification` (precedent: 58 design rows).

## lit:daveau2017 (4 components / 14 metrics)

Platform `suspended_gaas` (160 nm GaAs membrane, InAs QDs). All measurements at 4.6 K.

- `nwg_taper_outcoupler` (`fiber_chip_coupler.other`, test structure: nanobeam 300 -> 140 nm over 30 um with a 1D
  photonic-crystal mirror): eta_CF > 65 % near 920 nm (`measured`, uncorrected) and > 80 % after the tapered-fiber
  correction (`author_estimate`: the one-way fiber transmission sqrt(0.674) assumes a symmetric loss split). Scope
  `per_coupler` (square root of a reflection through the same coupler; mirror reflectivity taken as 1), method
  `indirect`. Geometry: tip 140 nm, start width 300 nm, 30 um, 160 nm membrane.
- `pcwg_taper_outcoupler` (`fiber_chip_coupler.other`, the single-photon-source device, taper to 160 nm): > 60 % near
  930 nm (corrected, `author_estimate`) and 49.6 % at 931 nm (printed in Sec. 4; which curve is not stated, the solid
  uncorrected curve is near 0.5 in Fig. 2(c); `measured`). Includes the photonic-crystal interfaces.
- `pcwg_nwg_interface` (`mode_converter.converter`): fast-light PCWG matching section, simulated 88 % one-way
  transmission at 940 nm (FEM); row `fabricated` because the section is on the measured chip.
- `nwg_phc_mirror` (`reflector.phc_mirror`): band gap 870-1060 nm -> stopband width 190 nm `author_estimate`
  (origin not stated, width computed).

Not entered / registry gaps:
- The QD single-photon source itself has no row (mnaymneh2018 precedent: not a laser, no parameters). Values: source
  efficiency 10.9 +/- 2.3 % (PCWG, Table 1) and 15.5 +/- 2.8 % (nanobeam QD, p.6); beta 0.91 +/- 0.01 (decay rate
  1.13 /ns); g2(0) 0.20 +/- 0.08 at 0.1 Psat, 0.46 at maximum intensity, 0.38 +/- 0.05 (nanobeam QD); single photons
  in the fiber 8.24 +/- 1.7 MHz and 11.67 MHz at 76 MHz repetition; preparation efficiency (1 - blinking) 55.8 +/- 4 %,
  saturation level 97.5 % (Table 1, p.5-6). Proposed: a single-photon-source subtype (e.g. `laser.single_photon` or a
  new class) with `source_efficiency_pct`, `beta_factor`, `g2_zero`, `photon_rate_mhz`.
- Slow-light PCWG (5 um, measured band edge 915 nm) and fast-light band edge 980 nm: no performance parameter
  (band edge of a waveguide); in notes.
- Tapered-fiber transmission 67.4 +/- 1.5 % (setup fiber, rule 13) and the 95 % simulated mode overlap at 140 nm
  (a design overlap, not an efficiency): notes only. Transmission drop below 10 % / extinction about 90 % when the
  fiber touches the device: notes only (not a coupling efficiency).
- Fab: "fabricated by means of electron-beam lithography and dry and wet etching [20]" (p.2), passive, no org; authors
  at four orgs -> fab empty. No facility statement. No missing orgs.

## lit:ren2019 (2 components / 19 metrics, 8 attributes)

- `mod_dual_pm` (`modulator.phase`, `lnoi_rib`): dual-channel (Y-split) traveling-wave phase modulator, one GSG line,
  Vpi per single optical path (`per_arm_phase_shifter`). RF Vpi 3.5 V (5 GHz) and 4.5 V (40 GHz) `measured`
  (sideband method), VpiL 7 / 9 V cm `derived` (x 2 cm), EO roll-off 2.1 dB (first sidebands, cable loss removed) and
  2.2 dB (from RF Vpi), fiber-to-fiber IL 16.9 dB (incl. 3 dB Y-splitter), on-chip about 4 dB `author_estimate`
  (16.9 - 2 x 6 = 4.9, printed "~4"), per-channel waveguide loss about 1 dB `author_estimate`; geometry (2 cm, 5 um
  gap, 30 um signal, 1.6 um Au, 700 nm rib, 600 nm film, 300 nm etch, 300 nm slab `derived`), Z0 50 ohm design.
  Attributes: lithium_niobate, pockels, monolithic, tw_gsg, push_pull (paper's own "push-pull phase modulator design";
  note explains), per_arm_phase_shifter, x-cut, Au evaporated 1.6 um.
- `lensed_fiber_facet` (`fiber_chip_coupler.edge`): 6 +/- 0.5 dB per facet by cut-back, `measured`.
- Wavelength: Vpi / roll-off rows 1570 nm inferred from the Fig. 2 spectra (~1569.8 nm); loss rows L band inferred
  (comb "in the telecom L-band"). Polarization not stated with the measurement: left empty.
- Fab `org_harvard_university` + facility `org_center_for_nanoscale_systems` ("We first fabricate", p.1; "Device
  fabrication was performed at the center for nanoscale systems (CNS) at Harvard University", p.4; he2019 / hu2021b
  pattern). Cladding material not stated.

Not entered / registry gaps:
- RF power handling 3.1 W at 30 GHz (about 4 Vpi; p.1, p.4): `power_handling_dbm` is optical. Proposed
  `rf_power_handling_w` (modulator).
- EO comb: > 40 sidebands over 10 nm in the L band with one modulator (p.4, Fig. 4): `comb_span_nm` not allowed for
  modulator. Proposed: allow `comb_span_nm` and a line count for modulator.
- Residual intensity modulation 6 % (facet Fabry-Perot, 100 kHz; p.3) and the 28 % Vpi rise: notes only.
- Intermediate Fig. 3 Vpi points (10-30 GHz) not read; the printed end points are entered. Commercial LN27S-FC
  comparison (cited datasheet) and the modelled 6 nm / 28-line comb: not entered (rule 3 / model of another device).

## lit:wang2012d (12 components / 99 metrics)

12 uniform sidewall-corrugated Bragg gratings (`reflector.bragg`, `soi_strip`): square / trapezoidal / triangular mask
corrugations x 10 / 20 / 30 / 40 nm, period 320 nm, 500 x 220 nm strip, 2 um BOX. Fab `org_imec;org_epixfab`
("fabricated via ePIXfab at IMEC", 193 nm DUV, ASML PAS5500/1100), process "ePIXfab at IMEC, 193 nm DUV lithography";
CMC thanked "for making this project possible": not fab (wang2011 precedent).

- Per grating: measured bandwidth (`extracted_from_figure`, Fig. 6, marker centres from a 300 dpi render, +/- 0.3 nm),
  design-FDTD and post-litho-FDTD bandwidths (`simulated`, read off Fig. 6; post-litho markers at 10 nm hidden behind
  the measured markers, not entered), designed corrugation width, period, width, thickness, BOX.
- Device A (square 40 nm): printed design about 25 nm and post-litho about 8 nm (Fig. 6 reads 8.9 nm, noted);
  measured Bragg centre about 1525 nm, extinction about 12 dB (Fig. 4), simulated post-litho dip about 40 dB.
  Square 20 nm: centre about 1525.5 nm, extinction about 13 dB, simulated dip about 44.5 dB (Fig. 5).
- Parameter `stopband_width_nm` (level not stated; wang2011 pattern). The Fig. 6 axis prints no unit; nm from the
  text. Band C inferred from the Bragg wavelengths near 1525 nm.

Not entered: lithography model parameters (NA 0.6, sigma 0.6, fitted; process, not a component); Fig. 7
photonic-crystal cavity layout vs litho-simulated hole sizes (simulation of a layout only, geometry without
performance, not a row); grating length / duty cycle not stated. The measurement method is credited to the authors'
earlier PTL 2011 paper (ref. [2], merged as lit:wang2011), but those are different devices (period 310 nm, 10-30 nm,
one shape), so the values here are this paper's own.

## Missing orgs

None (Harvard University, Center for Nanoscale Systems, imec, ePIXfab are in the registry; daveau2017 and melati2020
have no fab / facility statement).
