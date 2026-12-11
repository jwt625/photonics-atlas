# lit_547 batch report

Distilled 2026-12-10. Papers: graham2022, zhang2014f, tang2021a, mehta2014a. Page-1 titles of all four cached texts
match their source rows (graham2022 and mehta2014a are the arXiv versions, 2112.14589 and 1406.3643v1, of the listed
Nature and APL papers). Totals: 16 components, 83 metric rows, no modulator attributes.
`merge_component_staging.py --dry-run`: 0 errors (the only warnings are duplicate-condition warnings on rows of other
batches already merged).

## graham2022 (arXiv preprint of Nature 2022, neutral-atom quantum computer) - 0 components / 0 metrics

- Every optical part is bulk or a setup instrument, out of scope (integrated / chip-scale and fiber-coupled passive
  parts only): crossed AODs and AOMs (15 ns rise / fall, p.2 Fig. 1 caption; 50 MHz centre, 1.2 MHz tone spacing,
  p.11-12), diffractive optical element and PBS of the trap module (p.11-12, Fig. SM-1), NA 0.7 objectives (theoretical
  collection 0.286, detection probability per photon about 0.08, p.11), ULE reference cavity (FSR 1.5 GHz, linewidth
  about 10 kHz, p.15-16), home-built LBO ring doubler, Ti:Sa / M-Squared lasers, EOM inside the laser cavity, 10 km
  fiber self-heterodyne delay line (setup), single-mode fibers used only for beam transport (no values).
- No integrated photonic chip, no fiber component with a reported own value. Zero rows by scope, not by omission.

## zhang2014f (Opt. Express 2014, Sagnac loop mirror + microring laser cavity on SOI) - 13 components / 65 metrics

- `si_strip_wg_500nm` (waveguide_platform.straight): 2 dB/cm (measured, C band inferred), 500 nm / 220 nm / 2 um BOX.
- `dc_gap200nm` (splitter.directional_coupler, calibration family): 100 % cross at 38 um, about 1.5 % at 0 um coupling
  length (bends), 1550 nm, measured; gap 200 nm, width 500 nm.
- `sagnac_mirror_series` (reflector.loop_mirror, coupling-length series 0-36 um): reflectivity about 100 % at 18 um
  from Fig. 2(b) (figure read; R = 1 - T by the paper's negligible-excess-loss assumption); geometry.
- `amr_r2um` (resonator.ring, 2 um AMR, 31-reticle wafer map): FSR 54 nm (author_estimate, origin not stated), FWHM
  1.38 nm (measured), finesse 39 (author_estimate, uses the FSR), Q 1100 (derived, loaded), through-notch about 16 dB
  (Fig. 3(a) read), mean / median / min-max of the resonance (1528.76 / 1528.36 / 1522.57-1535.42 nm), std 3.32 nm,
  max-min 12.85 nm, 30 C chuck; geometry w1-w4, radius, 220 nm, 2 um BOX.
- `amr_dr15nm` ... `amr_dr65nm` (resonator.ring, six radius-series designs, Table 1): min-max range, std and max-min per
  design (n = 31), radius derived as 2 um + increment. The 2 um + 55 nm design is the laser's 2.055 um intracavity ring
  (cross-noted).
- `si_sin_transition` (waveguide_platform.transition): 0.3 dB measured, per_component, C band inferred; SiN 200 nm
  (printed 0.2 um, derived).
- `grating_coupler` (fiber_chip_coupler.grating): 8.5 dB per coupler, loopback, author_estimate (see (a)); pitch 127 um.
- `soa_sagnac_amr_laser` (laser.ecl): 1551.7 nm, SMSR 44 dB, linewidth about 1.2 MHz (author_estimate, see (c)),
  threshold about 60 mA, -5 dBm in fiber (measured), 6.8 dBm / 4.8 mW on chip (author_estimate: back-calculated with a
  cited Y-junction loss), 50 % Sagnac output mirror (design) and 90 % SOA rear facet reflectivity (origin not stated).
- Not entered: SiN-to-SOA coupling "expected to have around 3.5 dB" (by analogy with the authors' earlier coupler,
  ref. [21]; cited work); Y-junction 3 dB + 0.3 dB excess (ref. [11], authors' earlier work); the 3.6 nm average
  standard deviation and the 12.30-16.30 nm range across the seven radius designs (family statistics; in notes of
  every AMR row, the per-design values are entered); Fig. 2(a) spectra and inset (shape only); Fig. 4 slope of
  resonance vs radius (not printed); Fig. 6(b) beat FWHM 1.28 MHz (in notes of the linewidth row); conclusion's
  40 dB SMSR (conflict with the 44 dB printed three times, noted).
- Fab / facility: `org_astar_ime` + `org_optoelectronic_systems_integration_in_silicon` on all Si-chip rows (p.4 Sec. 2:
  MPW run offered by the OpSIS foundry, fabrication at the Institute of Microelectronics; both ids exist). No facility.
  Acknowledgments name AFOSR grants, Mentor Graphics, Lumerical and Portage Bay Photonics (support, not fabrication).

## tang2021a (IEEE PTL 2021, reflection tolerance via self-injection locking) - 3 components / 18 metrics

- `sin_ring_r500um` (resonator.ring, feedback ring inside the SIL cavity): FSR 0.40 nm (measured), design FSR about
  50 GHz (author_estimate), 310 MHz 3-dB width as `linewidth_mhz` (fit of own data, measured), Q 6.19e5 (loaded),
  through-notch about 12.5 dB (Fig. 3 fitted curve, figure read); radius 500 um, width 2.7 um, gap 1 um, 100 nm Si3N4.
- `sin_wg_2p7um` (waveguide_platform.straight): < 0.1 dB/cm "by calculation" (simulated), geometry.
- `dfb_mrr_sil` (laser.sil): SMSR 43.89 dB (locked, point C), 0.63 dBm locked / 2.21 dBm free-running (plane not
  stated), lasing peaks about 1550.52 nm locked / 1549.79 nm free-running (Fig. 5(b) reads), 8 deg chip facet polish.
- Not entered: critical reflection ratio -4.31 dB (37.13 %) locked vs -18.69 dB (1.35 %) free-running, the paper's
  headline (registry gap below); FDTD field coupling coefficient 0.1512 (field amplitude, no parameter); 1.58 dB output
  drop (difference of two printed powers, in notes); "cold cavity FWHM about 50 GHz" for the DFB (cited, ref. [10]);
  SSC (no values); linewidth / phase noise (authors' ECIO paper, ref. [14]).
- Fab empty on all rows: "fabricated on the same Si3N4 waveguide platform as ... our previous research [16]" names no
  org and no first-person fabrication statement; DFB is commercial with no vendor. No facility (grants only).

## mehta2014a (arXiv preprint of APL 2014, ion traps in a CMOS foundry) - 0 components / 0 metrics

- The device is a surface-electrode RF Paul trap in IBM's 90 nm 9LP CMOS process (Al pad-layer electrodes, Cu ground
  mesh); no photonic component is fabricated or characterized. Reported values (leakage < 10 pA at 200 V, heating rate
  81(9) quanta/s at 8.4 K, Al surface roughness 35 nm RMS by AFM, ion lifetime > 1 h, stray field about 500 V/m) are
  ion-trap / electrode properties, outside the component classes. Photonic integration is only mentioned as future
  work (refs. [16], [17]). Zero rows by scope.

## Judgment calls

- (a) zhang2014f grating coupler 8.5 dB: `per_coupler`, method `loopback`, basis `author_estimate`. The loop passes
  the Y-junction once; the paper does not say how it removed it, and the only Y-junction value is cited (0.3 dB excess).
  Alternative: `loopback_half` / `measured` if the auditor reads "characterized to be 8.5 dB" as a direct measurement.
- (b) zhang2014f laser row fab empty: the Si half-cavity is from the OpSIS / IME MPW run, but the laser is a
  stage-aligned SOA + chip assembly with an SOA of unstated origin; fab kept on the passive Si rows only.
- (c) zhang2014f linewidth 1.2 MHz `author_estimate` (rests on the reference laser's nominal 100 kHz); the 1.28 MHz
  beat-fit FWHM is in notes only.
- (d) zhang2014f AMR inset dimensions: w1 (0.3 um) entered as `bus_width_nm` and w4 (0.2 um) as `gap_nm` from the
  marker positions in the Fig. 3(a) inset; w2 / w3 as two `width_nm` rows (narrow coupling section / widest section).
  Geometry only on the 2 um row (the radius-series rows do not restate it).
- (e) zhang2014f Fig. 3(a) caption swaps drop / through relative to the legend; legend and trace shapes followed.
- (f) zhang2014f radius series as seven rows (one per design, Table 1 values per design) rather than one family row;
  the 3.6 nm average is not a metric row.
- (g) zhang2014f Sagnac mirror reflectivity about 100 % as `extracted_from_figure` although the paper derives R as
  1 - T under its negligible-excess-loss assumption (noted). The 50 % mirror of the laser is a reflectivity row on the
  laser row (design, `author_estimate`), not a separate reflector row.
- (h) tang2021a 310 MHz "3-dB bandwidth" entered as `linewidth_mhz` (printed unit kept) rather than `bw_3db_ghz` 0.31
  (derived); fit of own data -> `measured`; Q unqualified -> `q_loaded`.
- (i) tang2021a ring class `resonator.ring` (ring inside the self-injection-locked laser cavity, not a WDM filter).
- (j) tang2021a 8 deg chip-facet polish as `facet_angle_deg` on the laser row (the facet is the Si3N4 chip's, facing
  the DFB).

## Registry gaps

- Feedback (reflection) tolerance of a laser: tang2021a critical reflection ratio Rext,critical -4.31 dB locked vs
  -18.69 dB free-running (p.4 Sec. III, Fig. 5(a); also seen earlier in dong2025 notes). Proposed:
  `feedback_tolerance_db` (laser): highest external optical feedback (reflected power relative to the laser output, at
  the stated reference plane) before coherence collapse or the stated stability criterion (e.g. SMSR drop), negative
  dB as printed; criterion, reference plane and operating state in condition.
- Field (amplitude) coupling coefficient of a ring-bus coupler: tang2021a kappa = 0.1512 (FDTD, p.3). Proposed:
  `field_coupling_coefficient` (resonator, wdm), dimensionless amplitude coefficient as printed (power coefficient stays
  `power_coupling_pct`).

## Missing orgs

- None needed for fab / facility (OpSIS and IME are in the registry; tang2021a and the two zero-row papers have no fab
  or facility statement). mehta2014a names IBM's 9LP process (p.1-2) but has no in-scope component.
